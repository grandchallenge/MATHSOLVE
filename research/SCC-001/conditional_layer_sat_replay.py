"""Exact controls and matched protected hybrid comparator."""
from random import Random
from time import perf_counter
from affine_continuation_sat import Circuit
from hybrid_quadratic_sat import solve_hybrid, walsh, inverse
from conditional_layer_sat import solve_conditional, solve_auto, discover, Unsupported


def fixture(ns,b,rng,dense=True,unused=0):
    n=sum(ns)+b+unused
    X=[1<<(i+1) for i in range(n)]
    if dense:
        for _ in range(8*n):
            i,j=rng.sample(range(n),2)
            X[i]^=X[j]
    c=Circuit(n)
    prev=[0,0]
    off=b
    for i,m in enumerate(ns):
        nxt=[0,0]
        for j in range(max(4,2*m)):
            a=X[off+j%m]
            v=X[off+(j+1+rng.randrange(max(1,m-1)))%m]
            if b:
                a^=X[j%b]
                if j%2:
                    v^=X[(j+1)%b]
            a^=prev[j%2] ^ rng.randrange(2)
            v^=(prev[1-j%2] if i and j%3==0 else 0) ^ rng.randrange(2)
            nxt[j%2]^=c.AND(a,v)
        prev=nxt
        off+=m
    c.out=prev[0]^prev[1]^(X[0] if b else 0)^rng.randrange(2)
    return c


def brute(c):
    return sum(c.evaluate(x) for x in range(1<<c.n))


def reference_count(c):
    """Second counting path: protected quadratic elimination at each boundary.
    Shares discovered region coordinates, not the new character compiler."""
    L,K,regions,unused,oraw,ogate,oc=discover(c)
    b=len(L);total=0;calls=0
    for s in range(1<<b):
        d=[1]
        for n,k,Q,_ in regions:
            e=[0]*(1<<len(Q))
            for y,mass in enumerate(d):
                if not mass:
                    continue
                fixed=((1<<k)-1)<<n
                value=(s|(y<<b))<<n
                W=inverse(walsh(Q,n+k,fixed,value))
                calls+=1<<len(Q)
                assert sum(W)==1<<n
                for z,w in enumerate(W):
                    e[z]+=mass*w
            d=e
        total+=sum(m for z,m in enumerate(d)
                   if oc ^ ((oraw&s).bit_count()&1) ^ ((ogate&z).bit_count()&1))
    return total<<unused,calls


def main():
    rng=Random(3821214)
    cases=matched=positive=0
    for i in range(72):
        b=i%3
        ns=[2+rng.randrange(2) for _ in range(3)]
        c=fixture(ns,b,rng,i%2==0,int(i%5==0))
        z,x,s=solve_conditional(c)
        assert z==brute(c) and (x is None)==(z==0)
        if x is not None:
            assert c.evaluate(x)
            positive+=1
        # Independently recompute with the unmodified protected hybrid solver.
        if i<18:
            zz,xx,t=solve_hybrid(c)
            assert zz==z and (xx is None)==(z==0)
            matched+=1
        cases+=1
    print("EXHAUSTIVE",cases,"witnesses",positive,"matched_hybrid",matched,flush=True)
    c=Circuit(1)
    g=c.AND(2,1)
    c.out=c.AND(2,g)
    z,x,s=solve_conditional(c)
    assert z==1 and s["shared"]==1 and s["private_rank"]==0
    print("SHARED_INPUT_NEGATIVE_CONTROL",z,s,flush=True)
    c.out=0
    z,x,s=solve_conditional(c)
    assert z==0 and x is None
    # Every pair of raw spans is disjoint, but their three-way sum is dependent.
    c=Circuit(2)
    a=c.AND(2,1)
    b=c.AND(4,a)
    c.out=c.AND(2^4,b)
    z,x,s=solve_conditional(c)
    assert z==brute(c)==0 and x is None and s["shared"]==2
    assert s["private_rank"]==0
    print("THREE_WAY_CORRELATION",z,s,flush=True)
    c=Circuit(2)
    a=c.AND(2,4)
    b=c.AND(2,a)
    c.out=c.AND(a^b,4)
    try:
        discover(c)
    except Unsupported:
        pass
    else:
        raise AssertionError("nonadjacent layout accepted")
    z,x,s=solve_auto(c)
    assert z==brute(c) and s["route"]=="hybrid"
    print("NONADJACENT_FALLBACK",s,flush=True)
    for ns,b in (([4]*3,1),([6]*4,2),([8]*4,2)):
        c=fixture(ns,b,rng)
        t=perf_counter();z,x,s=solve_conditional(c);dt=perf_counter()-t
        t=perf_counter();zz,xx,old=solve_hybrid(c,response_cap=12,separator_cap=12);do=perf_counter()-t
        assert z==zz and (x is None)==(xx is None)
        print("MATCHED",c.n,len(c.gates),"count",z,"new_sec",round(dt,6),
              "old_sec",round(do,6),"new",s,"old",old,flush=True)
    c=fixture([16]*12,2,rng,True,3)
    t=perf_counter();z,x,s=solve_conditional(c);dt=perf_counter()-t
    assert z>0 and c.evaluate(x) and z<=1<<c.n
    assert s["shared"]==2 and s["private_rank"]==192 and s["unused"]==3
    t=perf_counter();zz,calls=reference_count(c);refdt=perf_counter()-t
    assert zz==z
    print("LARGE_SECOND_EXACT_PATH", "count",zz,"characters",calls,
          "count_only_sec",round(refdt,6),flush=True)
    print("LARGE",c.n,len(c.gates),"count",z,"witness",x,"sec",round(dt,6),s,flush=True)
    print("PASS conditional layer replay",flush=True)


if __name__=="__main__":
    main()
