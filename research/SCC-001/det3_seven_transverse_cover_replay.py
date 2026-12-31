#!/usr/bin/env python3
"""Exact finite checks for the transverse seven-gate label/cover lemmas."""
from itertools import product, combinations
from collections import Counter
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
def normal_spaces(n,k):
    return sorted({tuple(sorted(span(B))) for B in combinations(range(1,1<<n),k)
                   if rank(B)==k})
def affine_indicators(S,n):
    return sorted({sum(1<<x for x in range(1<<n)
                       if all(not par(a&(x^y)) for a in S))
                   for y in range(1<<n)})
def loss_profiles(stats):
    for w in range(2,7):
        for ds in product(range(3),repeat=7):
            if ds[6]<1 or sum(ds)>5:continue
            q=sum(d==0 for d in ds[:w])
            if q>5-sum(ds):continue
            stats[f"w{w}_loss_profiles"]+=1
            assert w<=4
            if w==4:
                assert ds[6]==1 and ds[4:6]==(0,0)
                assert all(d<=1 for d in ds[:4])
                assert 5-sum(ds)==q
def eligible_three(stats):
    spaces=normal_spaces(3,1)+normal_spaces(3,2)
    for S in product(spaces,repeat=3):
        if rank(a for s in S for a in s)!=3:continue
        dims=[len(s).bit_length()-1 for s in S];q=dims.count(2)
        P=[affine_indicators(s,3) for s in S]
        A=[p if d==2 else [0]+p for p,d in zip(P,dims)]
        # Every double label fixes one of these affine coordinate fibres.
        max_pairs=max(( (a&b)|(a&c)|(b&c) ).bit_count()
                      for a,b,c in product(*P))
        for a,b,c in product(*A):
            if a^b^c:continue
            outside=8-(a|b|c).bit_count()
            assert q in (0,2,3)
            assert outside>max_pairs
            # Pair-intersection upper bound used in symbolic argument.
            bound=sum(1<<(3-rank((*S[i],*S[j]))) for i,j in combinations(range(3),2))
            assert outside>bound>=max_pairs
            stats[f"w3_q{q}_signed_support_patterns"]+=1
            stats[f"w3_q{q}_min_outside"] = min(stats.get(f"w3_q{q}_min_outside",8),outside)
            stats[f"w3_q{q}_max_pair_bound"] = max(stats[f"w3_q{q}_max_pair_bound"],bound)
def coupled_groups(stats):
    # A single relation coupling first bits of 2 or 3 independent two-bit groups.
    # Any sum equal to one forces all participating functions nonconstant, weight two.
    for n in (2,3):
        for c in (0,1):
            pts=[x for x in product(range(4),repeat=n) if sum(z&1 for z in x)%2==c]
            for fs in product(range(15),repeat=n): # no group can supply all four points
                stats[f"coupled_{n}_checks"]+=1
                if all(sum(f>>z&1 for f,z in zip(fs,x))%2==1 for x in pts):
                    assert all(f in (0b0101,0b1010) for f in fs)
                    stats[f"coupled_{n}_constant"]+=1
    # On dimensions (1,2,2), at most one cross-group linear relation.
    # A single point indicator per group cannot XOR to the constant one.
    blocks=[(0,1),(1,2),(3,2)]
    fs=[[0]+[1<<x for x in range(1<<d)] for _,d in blocks]
    for a in range(32):
        if a and sum(bool(a&(((1<<d)-1)<<i)) for i,d in blocks)<2:continue
        for b in ((0,1) if a else (0,)):
            pts=[x for x in range(32) if par(x&a)==b]
            for f in product(*fs):
                stats["one_relation_122_checks"]+=1
                assert not all(sum((z>>((x>>i)&((1<<d)-1)))&1 for z,(i,d) in zip(f,blocks))%2 for x in pts)
def coverage(stats):
    # w=2, same rank-two normal plane: three other nonterminal groups after source.
    # Units are quarters of one eligible fibre.
    for r in product(range(3),repeat=3):
        if sum(r)<4:continue
        cap=2*sum(4>>x for x in r)
        stats["w2_rank2_loss_cases"]+=1
        if cap>=12:assert sorted(r)==[0,2,2] and cap==12
    # Two half-covers on disjoint pairs must overlap, hence cannot partition.
    for a,b in combinations(range(4),2):
        for c,d in combinations(range(4),2):
            pts={(x,y) for x in (a,b) for y in range(4)}
            qts={(x,y) for y in (c,d) for x in range(4)}
            assert len(pts&qts)==4
            stats["independent_half_pairs"]+=1
    # w=2, empty rank-one singletons, eligible dimension two:
    # at most one loss or relation at rank sum five; rank sum six uses coverage.
    patterns={tuple(sorted(r)) for r in product(range(3),repeat=3) if sum(r)>=4}
    assert patterns=={(0,2,2),(1,1,2),(1,2,2),(2,2,2)}
    for r in patterns:
        if r==(2,2,2):assert sum(1<<(2-x) for x in r)<4
    # Two independent eligible line equations: any two active conditions
    # force a unique point; union of both individual conditions misses one.
    for a,b in product(range(2),repeat=2):
        A={x for x in range(4) if (x&1)==a}
        B={x for x in range(4) if (x>>1)==b}
        assert len(A&B)==1 and len(A|B)==3
        stats["independent_eligible_lines"]+=1
def main():
    stats=Counter();loss_profiles(stats);eligible_three(stats);coupled_groups(stats);coverage(stats)
    print(json.dumps({"status":"PASS","scope":"finite cover lemmas, not circuit enumeration","stats":dict(stats)},indent=2))
if __name__=="__main__":main()
