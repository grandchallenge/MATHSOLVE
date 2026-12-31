#!/usr/bin/env python3
"""Transverse seven-gate determinant exclusion: finite geometry and residue checks."""
from itertools import combinations, product
from collections import Counter
from random import Random
import json

def basis(xs):
    B={}
    for x in xs:
        while x:
            p=x.bit_length()-1
            if p in B:x^=B[p]
            else:B[p]=x;break
    return tuple(B[p] for p in sorted(B,reverse=True))
def rank(xs):return len(basis(xs))
def span(B):
    E=[0]
    for b in B:E += [x^b for x in E]
    return E
def par(x):return x.bit_count()&1
def full(stats):
    P={tuple(sorted(span([a,b]))) for a,b in combinations(range(1,16),2)}
    assert len(P)==35
    for A,B in product(P,repeat=2):
        if set(A)&set(B)!={0}:continue
        stats["ordered_complementary_planes"]+=1
        # Each outside-eligible vector belongs to at most one summand.
        assert all(not(x in A and x in B) for x in range(1,16))
        if any(x in A or x in B for x in (1,2,4,8)):continue
        stats["weight_one_free_splits"]+=1
        assert any(x.bit_count()==2 for x in (*A,*B))
    assert stats["ordered_complementary_planes"]==560
    # On four independent pairs, verify independent degree-two and degree-four
    # leading volumes with all possible support offsets.
    for k in range(4):
        for a in range(4):
            vals=[int((x>>(2*k)&3)==a) for x in range(256)]
            assert anf(vals,8)==({(3<<(2*k))}|{m for m in (0,1<<(2*k),2<<(2*k)) if m in anf(vals,8)})
            stats["single_pair_offsets"]+=1
    for k,l in combinations(range(4),2):
        for a,b in product(range(4),repeat=2):
            vals=[int((x>>(2*k)&3)==a and (x>>(2*l)&3)==b) for x in range(256)]
            assert {m for m in anf(vals,8) if m.bit_count()>=4}=={(3<<(2*k))|(3<<(2*l))}
            stats["two_pair_offsets"]+=1

def anf(v,n):
    a=list(v)
    for i in range(n):
        for x in range(1<<n):
            if x>>i&1:a[x]^=a[x^(1<<i)]
    return {m for m,c in enumerate(a) if c}

def cover(dims,relation,c,stats,rng):
    N=sum(dims);sh=[sum(dims[:i]) for i in range(3)]
    if relation:
        p=relation.bit_length()-1
        B=[(1<<i)^(((relation>>i)&1)<<p) for i in range(N) if i!=p]
        X=[x^(c<<p) for x in span(B)]
    else:X=list(range(1<<N))
    n=(len(X)-1).bit_length();mask=(1<<len(X))-1
    # Every pair's two eligible point supports, allowing empty supports.
    opts=[]
    for d,j in zip(dims,sh):
        S=[0]+[sum(1<<i for i,x in enumerate(X) if (x>>j)&((1<<d)-1)==a) for a in range(1<<d)]
        opts.append([(a,b,a^b) for a,b in product(S,repeat=2)])
    for F in product(*opts):
        stats["group_support_configurations"]+=1
        if F[0][2]^F[1][2]^F[2][2]!=mask:continue
        assert n==5
        for a,b,g in F:assert max((m.bit_count() for m in anf([(g>>i)&1 for i in range(len(X))],n)),default=0)<=1
        stats["constant_one_covers"]+=1
        # Exact signed bit-one derivative in a terminal-only direction.
        # Grant arbitrary affine signs on each of the two paired packets,
        # with equal terminal coefficients, and arbitrary t-independent
        # signed high contributions (invisible except as bit-one offset).
        if stats["constant_one_covers"]%7==1:
            lam=[rng.randrange(2) for _ in range(3)]
            phase=[[rng.randrange(1<<(n+1)) for _ in range(2)] for _ in range(3)]
            high=[2*rng.randrange(-5,6) for _ in X]
            def bit1(x,t):
                v=high[x]
                for j,(a,b,_) in enumerate(F):
                    for k,g in enumerate((a,b)):
                        if g>>x&1:
                            sign=par(phase[j][k]&(x|(1<<n)))^(lam[j]&t)
                            v+=1-2*sign
                assert v%2==1
                return (v>>1)&1
            der=[bit1(x,0)^bit1(x,1) for x in range(len(X))]
            assert der==[sum(lam[j]*((F[j][2]>>x)&1) for j in range(3))%2 for x in range(len(X))]
            assert max((m.bit_count() for m in anf(der,n)),default=0)<=1
            stats["signed_terminal_derivative_checks"]+=1

def hyperplane(stats):
    rng=Random(20261215)
    cover((1,2,2),0,0,stats,rng)
    cover((2,2,2),0,0,stats,rng)
    # Normalize the single cross-group relation by separate pair bases;
    # it meets exactly two or three groups. Offsets both included.
    for r in (1|4,1|4|16):
        for c in (0,1):cover((2,2,2),r,c,stats,rng)
    assert stats["constant_one_covers"]>0
    # On the singleton support, paired phase difference along terminal
    # must vanish, because all other bit-zero contributions are invariant.
    for a,b,da,db,s in product(range(2),repeat=5):
        if (1-a-b+s)%2==1 and (1-(a^da)-(b^db)+s)%2==1:
            assert da==db
            stats["singleton_parity_checks"]+=1

def target(stats):
    D=[int(rank((x>>(3*i))&7 for i in range(3))==3) for x in range(512)]
    def T(a,b,c):
        return D[0]^D[a]^D[b]^D[c]^D[a^b]^D[a^c]^D[b^c]^D[a^b^c]
    for a in range(1,512):
        p=a.bit_length()-1
        B=[(1<<i)^(((a>>i)&1)<<p) for i in range(9) if i!=p]
        P=list(combinations(B,2))
        C=[sum(T(x,y,z)<<j for j,(y,z) in enumerate(P)) for x in B]
        assert rank(C)==8
        stats["zero_radical_hyperplanes"]+=1

if __name__=="__main__":
    stats=Counter();full(stats);hyperplane(stats);target(stats)
    print(json.dumps(dict(status="PASS",scope="finite geometry and signed residue regression; not circuit enumeration",stats=dict(stats)),indent=2))
