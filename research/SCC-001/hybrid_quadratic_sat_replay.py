"""Exhaustive checks, independent local counts and growing mixed circuits."""
from random import Random
from affine_continuation_sat import Circuit
from affine_continuation_sat_replay import brute,dense_basis
from relational_separator_sat import factors,greedy_tree,contract
from relational_separator_sat_replay import quadratic_count
from hybrid_quadratic_sat import *

def evalp(P,x):return sum((x&v)==v for v in P)&1

def grid_edges(k):
    return [(i*k+j,v) for i in range(k) for j in range(k)
            for v in ([i*k+j+1] if j+1<k else [])+([i*k+j+k] if i+1<k else [])]

def mixed(h,k,rng,dense=True):
    n=h*k*k; c=Circuit(n)
    X=dense_basis(n,rng) if dense else [1<<(i+1) for i in range(n)]
    P=[];R=[];edges=grid_edges(k)
    for i in range(h):
        g=[c.AND(X[i*k*k+u],X[i*k*k+v]) for u,v in edges]
        p=0
        for v in g:p^=v
        P.append(p);R.append(g[0])
    g=[];q={}
    for i in range(h):
        g.append(c.AND(P[i]^(g[(i-1)//2] if i else 0),R[i]))
    for i in reversed(range(h)):
        q[i]=c.AND(P[i]^g[i]^1,R[i]^q.get(2*i+1,0)^q.get(2*i+2,0))
    c.out=q[0]
    return c

def mixed_count(h,k):
    n=k*k; E=grid_edges(k)
    a=quadratic_count(n,E);b=1<<(n-2)
    z=quadratic_count(n,E[1:])
    both=(a+b-z)//2
    W={(0,0):(1<<n)-a-b+both,(1,0):a-both,(0,1):b-both,(1,1):both}
    assert sum(W.values())==1<<n and min(W.values())>=0
    memo={}
    for i in reversed(range(h)):
        for p in (0,1):
            ans=[0,0]
            for (a,b),m in W.items():
                g=(a^p)&b
                L=memo.get((2*i+1,g),(1,0));R=memo.get((2*i+2,g),(1,0))
                for u in (0,1):
                    for v in (0,1):
                        ans[(a^g^1)&(b^u^v)]+=m*L[u]*R[v]
            memo[i,p]=ans
    return memo[0,0][1]

def boundary_fixture(h,rng):
    # Each private pair shares one input y; the two quadratic output
    # forms have actual correlations conditional on y.
    n=1+2*h;c=Circuit(n);X=dense_basis(n,rng);y=X[0]
    P=[];R=[]
    for i in range(h):
        a,b=X[1+2*i:3+2*i]
        P.append(c.AND(a^y,b)^c.AND(y,a))
        R.append(c.AND(a,b^y))
    state=y
    for p,r in zip(P,R):
        state=c.AND(state^p,r^y)
    c.out=state
    return c

def boundary_count(h):
    total=0
    for y in (0,1):
        D=[int(y==0),int(y==1)]
        for _ in range(h):
            E=[0,0]
            for s in (0,1):
                for a in (0,1):
                    for b in (0,1):
                        p=((a^y)&b)^(y&a);r=a&(b^y)
                        E[(s^p)&(r^y)]+=D[s]
            D=E
        total+=D[1]
    return total

def main():
    rng=Random(20261214);tests=0; cells=0
    for n in range(9):
        for b in range(4):
            for _ in range(12):
                P=[{v for v in range(1<<n) if v.bit_count()<=2 and rng.randrange(2)}
                   for j in range(b)]
                mask=rng.getrandbits(n);val=rng.getrandbits(n)&mask
                ref=[0]*(1<<b)
                for x in range(1<<n):
                    if x&mask!=val:continue
                    ref[sum(evalp(p,x)<<i for i,p in enumerate(P))]+=1
                assert inverse(walsh(P,n,mask,val))==ref
                tests+=1;cells+=len(ref)
    print("PASS conditional joint quadratic distributions",tests,"cells",cells,flush=True)
    cases=0
    for n in range(9):
        for t in (0,1,4,8):
            for _ in range(8):
                c=Circuit(n)
                for j in range(t):c.AND(rng.getrandbits(n+j+1),rng.getrandbits(n+j+1))
                c.out=rng.getrandbits(n+t+1)
                z,x,s=solve_hybrid(c)
                assert z==brute(c) and (x is None)==(z==0)
                cases+=1
    print("PASS random/degenerate circuit counts and witnesses",cases,flush=True)
    for h,k in ((1,2),(3,2),(1,3),(3,3),(7,3),(7,4),(7,5),(15,5)):
        c=mixed(h,k,rng)
        z,x,s=solve_hybrid(c)
        assert z==mixed_count(h,k) and s["groups"]==h and s["max_response"]==2
        assert s["private_rank"]==c.n
        if c.n<=12:assert z==brute(c)
        if h<=3 and k<=3:
            tr,work=greedy_tree(factors(c));zz,y,ss=contract(c,tr,cap=12)
            assert zz==z
            print("UNREDUCED",h,k,ss,"rank tests",work,flush=True)
        print("MIXED",h,k,c.n,len(c.gates),s,flush=True)
    for h in (1,2,4,8,16,32):
        c=boundary_fixture(h,rng);z,x,s=solve_hybrid(c)
        assert z==boundary_count(h) and s["max_response"]<=3
        if c.n<=12:assert z==brute(c)
        print("SHARED",h,c.n,s,flush=True)
    from determinant_rank_one_cancellation_replay import gaussian
    from math import prod
    for m in (2,3,4):
        old=gaussian(m);c=Circuit(m*m)
        for a,b in old.gates:c.AND(a,b)
        c.out=old.out
        z,x,s=solve_hybrid(c,response_cap=16,separator_cap=20)
        assert z==prod((1<<m)-(1<<i) for i in range(m))
        print("DET",m,s,flush=True)
    try:solve_hybrid(mixed(1,2,rng),response_cap=1)
    except OverflowError:pass
    else:raise AssertionError("response cap")
    print("PASS hybrid replay",flush=True)
if __name__=="__main__":main()
