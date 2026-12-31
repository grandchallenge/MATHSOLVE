#!/usr/bin/env python3
"""Exact carry identity, rank-gap and compression geometry regressions."""
from det3_seven_gauss_replay import basis,rank,span,lin,extend,red,polar,degree
from det3_seven_rank4_exceptional_replay import subspaces,annihilator,mrank
from collections import Counter
from itertools import combinations,product
from random import Random
import subprocess,sys,json

def parity(x):return x.bit_count()&1
def anf(t):
    a=list(t);n=(len(a)-1).bit_length()
    for i in range(n):
        for x in range(1<<n):
            if x>>i&1:a[x]^=a[x^(1<<i)]
    return a
def check_carries(P,S,Q,T,stats):
    # P: full exponent-one negative signs, S: exponent-two indicators,
    # Q: their supported negative signs, T: exponent-three indicators.
    assert len(P)%2==0
    n=len((P+S+T)[0]);c=len(P)//2;g=[];b=[]
    for x in range(n):
        p=[f[x] for f in P];s=[f[x] for f in S];a=p+s
        z=c-sum(p)+sum(s)-2*sum(f[x] for f in Q)+2*sum(f[x] for f in T)
        bit=(c*(c-1)//2+(c&1)*sum(a)+sum(u*v for u,v in combinations(a,2))
             +sum(p)+sum(f[x] for f in Q)+sum(f[x] for f in T))&1
        assert bit==(z>>1)&1 and (c+sum(a))&1==z&1
        b.append(z&1);g.append(bit);stats['pointwise_carries']+=1
    assert degree(g)<=4
    if degree(b)<=1:
        # Divided-square (Pfaffian) law for the degree-four coefficients.
        N=(n-1).bit_length();As=[anf(f) for f in P];Qs=[anf(f) for f in Q];Ts=[anf(f) for f in T]
        G=anf(g)
        for i,j,k,l in combinations(range(N),4):
            def pf(a):return (a[1<<i|1<<j]*a[1<<k|1<<l]^a[1<<i|1<<k]*a[1<<j|1<<l]^a[1<<i|1<<l]*a[1<<j|1<<k])
            m=1<<i|1<<j|1<<k|1<<l
            assert G[m]==(sum(map(pf,As))+sum(a[m] for a in Qs+Ts))%2
            stats['quartic_coefficients']+=1

def actual(k,rng,stats):
    while True:
        D=[rng.randrange(1<<min(j,k)) for j in range(7) for _ in range(2)]
        if rank(D)==k:break
    U=basis(D);KD=basis(x for x in range(1<<14) if lin(D,x)==0)
    while True:
        K0=basis(rng.sample(span(KD)[1:],2))
        if len(K0)==2:break
    K=list(K0)
    while len(K)<5:
        v=rng.randrange(1<<14)
        if red(basis(lin(D,x) for x in K),lin(D,v)):K.append(v)
    J=basis(lin(D,x) for x in K);C=extend(J,U);B=extend(K0,KD)
    assert len(J)==3 and len(C)==k-3 and len(B)==12-k
    A=rng.randrange(64);phase=rng.randrange(1<<14);const=rng.randrange(2)
    def q(x):return const^parity(phase&x)^parity(x&(x>>1)&0x1555)
    flags={lin(D,z):z for z in range(1<<14)};trans={lin(D,h):h for h in span(K)}
    for c in span(C):
        Z=[flags[c]^v for v in span(B)];cell=[I^A for I in span(U) if red(J,I)==red(J,c)]
        P=[];S=[];Q=[];T=[];total=[0]*len(Z)
        for I in cell:
            mask=sum(3<<(2*i) for i in range(6) if I>>i&1)
            L=[x for x in span(K0) if not(x&mask)]
            rad=[x for x in L if all(not polar(x,y) for y in L)]
            a=I.bit_count()+((len(L).bit_length()-1)+(len(rad).bit_length()-1))//2
            h=trans[I^A^c];values=[(1<<I.bit_count())*sum(1-2*q(z^h^v) for v in span(K0) if not((z^h^v)&mask)) for z in Z]
            assert all(v==0 or abs(v)==1<<a for v in values)
            for j,v in enumerate(values):total[j]+=v
            if a==1:assert all(values);P.append([int(v<0) for v in values])
            if a==2:S.append([int(bool(v)) for v in values]);Q.append([int(v<0) for v in values])
            if a==3:T.append([int(bool(v)) for v in values])
            stats['actual_packets']+=1
        if len(P)%2==0:
            assert all(v%4==0 for v in total)
            if P+S+T:check_carries(P,S,Q,T,stats)
            else:assert all(v%16==0 for v in total)
            for i,v in enumerate(total):
                z=len(P)//2-sum(f[i] for f in P)+sum(f[i] for f in S)-2*sum(f[i] for f in Q)+2*sum(f[i] for f in T)
                assert z%4==v//4%4
            stats['even_actual_cells']+=1
        stats['actual_cells']+=1

def synthetic(rng,stats):
    # Force the quadratic bit-zero cancellation but allow nontrivial quartic carry.
    for _ in range(128):
        n=6
        def randomq():
            c=rng.getrandbits(22);ms=[x for x in range(64) if x.bit_count()<=2]
            return [parity(sum(((c>>j)&1)<<j for j,m in enumerate(ms) if x&m==m)) for x in range(64)]
        P=[randomq() for _ in range(3)]
        P.append([1^P[0][x]^P[1][x]^P[2][x] for x in range(64)])
        check_carries(P,[],[],[],stats)

def rank_gap(stats):
    for m in range(1,4):
        def q(x):return parity(x&(x>>1)&0x1555)
        for B in subspaces(2*m,m):
            W=span(B);seen=set()
            for x in range(1<<(2*m)):
                if x in seen:continue
                C=[x^v for v in W];seen.update(C)
                assert not all(q(v) for v in C)
                stats['half_dimension_affine_flats']+=1
        W=[3|sum(((a>>(j-1))&1)<<(2*j) for j in range(1,m)) for a in range(1<<(m-1))]
        assert all(q(x) for x in W)

def geometry(exe,stats):
    orbits=sorted(tuple(map(int,l.split())) for l in subprocess.check_output([exe],text=True).splitlines())
    assert len(orbits)==68 and sum(x[-1] for x in orbits)==788035
    zero=[]
    for *p,size in orbits:
        W=span(annihilator(p))
        if degree(int(mrank(x)==3) for x in W)<3:zero.append((p,size))
    assert zero==[([1,2,4],14)]
    # First row fixed: rank-four alternating cross-product for each nonzero row.
    polars=[]
    for s in range(8):
        f=[int(mrank(s|(x<<3))==3) for x in range(64)]
        assert degree(f)<=2
        R=[sum((f[0]^f[1<<i]^f[1<<j]^f[(1<<i)^(1<<j)])<<j for j in range(6)) for i in range(6)]
        assert rank(R)==(4 if s else 0);polars.extend(R)
    assert rank(polars)==6
    stats['compression_orbits']=68

if __name__=='__main__':
    stats=Counter();rng=Random(2026121402)
    for k in range(3,7):
        for _ in range(8):actual(k,rng,stats)
    synthetic(rng,stats);rank_gap(stats);geometry(sys.argv[1],stats)
    assert stats['quartic_coefficients']>=128*15 and stats['even_actual_cells']>0
    print(json.dumps({'status':'PASS','stats':dict(stats)},sort_keys=True))
