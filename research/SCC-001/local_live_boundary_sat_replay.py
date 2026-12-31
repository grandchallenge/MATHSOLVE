"""Actual histories, independent chain count, matched protected baselines."""
from random import Random
from collections import defaultdict
from affine_continuation_sat import Circuit,basis
from conditional_layer_sat import solve_conditional, discover as global_discover
from hybrid_quadratic_sat import solve_hybrid
from local_live_boundary_sat import solve_local, Unsupported
import json

def brute(c):
    return sum(c.evaluate(x) for x in range(1<<c.n))

def chain(side,L,dense=True,skip=True,unused=0):
    h=side*side
    n=L*h+L+1+unused
    X=[1<<(i+1) for i in range(n)]
    if dense:
        rng=Random(7721+n)
        for _ in range(8*n):
            i,j=rng.sample(range(n),2);X[i]^=X[j]
    # Orient every grid edge from black to white.
    black={i for i in range(h) if (i//side+i%side)%2==0}
    edges=[(i*side+j,i*side+j+1) for i in range(side) for j in range(side-1)]
    edges += [(i*side+j,(i+1)*side+j) for i in range(side-1) for j in range(side)]
    edges=[(u,v) if u in black else (v,u) for u,v in edges]
    M=[sum(1<<v for a,v in edges if a==u) for u in sorted(black)]
    r=len(basis(M))
    mass1=((1<<h)-(1<<(h-r)))//2
    mass=( (1<<h)-mass1, mass1 )
    c=Circuit(n);p=q=0
    for i in range(L):
        s=0
        for u,v in edges:
            s^=c.AND(X[i*h+u]^p^(q if skip else 0),X[i*h+v]^p)
        s^=c.AND(X[L*h+i]^p,X[L*h+i+1])
        q,p=p,s
    c.out=p
    # Independent recurrence in the unmasked raw basis. Translating black
    # and white coordinates by fixed bits preserves the bank distribution.
    D={(0,0,0):1,(0,0,1):1}
    for _ in range(L):
        E=defaultdict(int)
        for (p,q,s),m in D.items():
            for t in (0,1):
                for z,w in enumerate(mass):
                    E[(z^((s^p)&t),p,t)]+=m*w
        D=E
    assert sum(D.values())==1<<(n-unused)
    ref=sum(v for (p,q,s),v in D.items() if p)<<unused
    return c,ref

def main():
    rng=Random(1639);cases=positive=matched=0
    for n in range(7):
        for _ in range(24):
            c=Circuit(n)
            for j in range(rng.randrange(7)):
                lim=1<<(n+1+j);c.AND(rng.randrange(lim),rng.randrange(lim))
            c.out=rng.randrange(1<<(n+1+len(c.gates)))
            z,x,s=solve_local(c,8)
            assert z==brute(c) and (x is None)==(z==0)
            if z:assert c.evaluate(x);positive+=1
            if cases<30:
                a,w,_=solve_hybrid(c);assert a==z
                if a:assert c.evaluate(w)
                matched+=1
            cases+=1
    print(json.dumps(dict(random=cases,positive=positive,hybrid_matches=matched)),flush=True)
    # Pairwise disjoint spans with a three-way dependency.
    c=Circuit(2);a=c.AND(2,1);b=c.AND(4,a);c.out=c.AND(6,b)
    z,x,s=solve_local(c);assert z==0 and x is None and s['raw_width']==1
    # A late read of a nonadjacent gate and a raw output coordinate.
    c=Circuit(3);a=c.AND(2,4);b=c.AND(8,a);d=c.AND(a^b,2);c.out=d^a^8
    z,x,s=solve_local(c);assert z==brute(c) and c.evaluate(x)
    try:solve_local(c,0)
    except Unsupported:pass
    else:raise AssertionError("cap did not reject")
    print("PASS three-way dependency, nonadjacent readout, cap rejection",flush=True)
    for side,L,skip in [(2,2,False),(2,3,False),(2,3,True),(3,3,True),(3,12,True),(3,32,True),(4,24,True)]:
        c,ref=chain(side,L,True,skip,2)
        z,x,s=solve_local(c,8)
        assert z==ref and c.evaluate(x)
        assert s['raw_width']==1 and s['gate_width']<=2 and s['width']<=3
        assert s['unused']==2
        if c.n<=18:assert z==brute(c)
        old=None;gl=None
        if L<=3:
            zz,w,old=solve_hybrid(c);assert zz==z and c.evaluate(w)
        if not skip:
            zz,w,gl=solve_conditional(c);assert zz==z and c.evaluate(w)
            assert gl['shared']==L-1
        elif L>2:
            try:global_discover(c)
            except Unsupported:pass
            else:raise AssertionError("nonadjacent layout accepted")
        print(json.dumps(dict(side=side,layers=L,skip=skip,inputs=c.n,gates=len(c.gates),
                              count=str(z),local=s,global_prior=gl,hybrid=old)),flush=True)
    # Adjacent-only global L scales even though the local interface stays 2.
    c,ref=chain(3,32,True,False)
    z,x,s=solve_local(c,8);assert z==ref and c.evaluate(x) and s['width']==2
    try:global_discover(c,10)
    except Unsupported as e:assert str(e)=="interface cap"
    else:raise AssertionError("global cap should reject")
    print(json.dumps(dict(adjacent_global_cap_control=True,inputs=c.n,gates=len(c.gates),
                          count=str(z),local=s,global_shared_rank=31)),flush=True)
    print("PASS local live boundary replay",flush=True)
if __name__=='__main__':main()
