#!/usr/bin/env python3
"""Complete one-low no-middle and two-middle local signed-packet envelope."""
from det3_seven_rank4_exceptional_replay import basis,rank,span,annihilator,mrank,subspaces,par
from itertools import combinations
from collections import defaultdict,Counter
import subprocess,sys,json

MASK=[sum(1<<x for x in range(64) if not(x>>i&1)) for i in range(6)]
HIGH=sum(1<<x for x in range(64) if x.bit_count()>2)
def anf(t):
    for i,L in enumerate(MASK):t^=(t&L)<<(1<<i)
    return t
def support(B):return sum(1<<x for x in span(B))
def qm(n):return [m for m in range(1<<n) if m.bit_count()<=2]
def eval_rows(B):
    return {x:sum(1<<j for j,m in enumerate(qm(len(B))) if a&m==m)
            for a,x in enumerate(span(B))}
def solutions(rows,n1,n2):
    P={}
    for a,b in rows:
        while a:
            k=a.bit_length()-1
            if k in P:
                u,v=P[k];a^=u;b^=v
            else:P[k]=(a,b);break
        if not a and b:return
    free=[i for i in list(range(n1))+list(range(22,22+n2)) if i not in P]
    for q in range(1<<len(free)):
        x=sum(((q>>j)&1)<<i for j,i in enumerate(free))
        for k,(a,b) in sorted(P.items()):
            if par(a&x)!=b:x^=1<<k
        assert all(par(a&x)==b for a,b in rows)
        yield x
def solve_signs(T,F,G,H,hi):
    rows=[];L=0
    for x,t in enumerate(T):
        a=F.get(x,0);b=G.get(x,0)<<22
        neg=((t>>1)&1)^bool(a)^bool(b);L|=neg<<x
        lo=1-2*neg;s=(t-lo-hi*bool(H>>x&1))//2
        assert (t-lo-hi*bool(H>>x&1))%2==0
        if a and b:
            if s==0:rows.append((a^b,1))
            elif abs(s)==2:rows.extend(((a,int(s<0)),(b,int(s<0))))
            else:return
        elif a or b:
            if abs(s)!=1:return
            rows.append((a^b,int(s<0)))
        elif s:return
    assert not(anf(L)&HIGH)
    n1=len(qm(len(F).bit_length()-1));n2=len(qm(len(G).bit_length()-1))
    for x in solutions(rows,n1,n2):
        for i,t in enumerate(T):
            assert (1-2*((L>>i)&1)
                    +(2-4*par(x&F[i]) if i in F else 0)
                    +(2-4*par((x>>22)&G[i]) if i in G else 0)
                    +hi*bool(H>>i&1))==t
        yield x,L
def no_middle(linear,affine):
    W=span(annihilator((1,2,4)));R=sum(1<<i for i,x in enumerate(W) if mrank(x)<=1)
    assert R.bit_count()==22 and R not in affine
    assert not any((R^f) in affine for f in affine)
    Y=sorted(linear);sol=[]
    for i,f in enumerate(Y):
        for g in Y[i:]:
            h=R^f^g
            if h>=g and h in linear:sol.append((f,g,h))
    assert len(sol)==1
    fs=sol[0]
    assert all(f.bit_count()==8 for f in fs)
    assert all((f&g)==1 for f,g in combinations(fs,2))
    for x in range(64):
        assert sum((f>>x)&1 for f in fs)==(3 if x==0 else int(R>>x&1))
    return {"affine_supports":len(affine),"linear_supports":len(linear),
            "rank_at_most_one_weight":22,"triple":[linear[f] for f in fs]}

def main(exe):
    S=[];D=defaultdict(list);A=defaultdict(list);all_supports=[];linear={};affine=set()
    for k in range(7):
        for B in subspaces(6,k):
            F=support(B);all_supports.append(F)
            if k==0:continue
            linear[F]=B
            fr=eval_rows(B);seen=set()
            for t in range(64):
                if t in seen:continue
                R={x^t:v for x,v in fr.items()};seen.update(R)
                G=sum(1<<x for x in R);affine.add(G)
                if k>=3 and t:
                    A[anf(G)&HIGH].append((B,G,R,t))
            if k>=3:
                D[anf(F)&HIGH].append(len(S));S.append((B,F,fr))
    assert len(S)==2110 and len(D)==1396 and sum(map(len,A.values()))==11781
    assert len(linear)==2824 and len(affine)==26323
    zero=no_middle(linear,affine)
    orbits=sorted(tuple(map(int,line.split())) for line in subprocess.check_output([exe],text=True).splitlines())
    assert len(orbits)==68 and sum(s[-1] for s in orbits)==788035
    stats=Counter();fits=[];no_mid=[];one_mid=[]
    def fit(p,B,C,offset,T,fr,gr,H,hi,kind):
        sol=list(solve_signs(T,fr,gr,H,hi))
        if sol:
            stats[kind+"_fits"]+=1;stats[kind+"_sign_assignments"]+=len(sol)
            fits.append({"constraints":p,"first_direction_basis":B,"second_direction_basis":C,
                         "second_offset":offset,"high_support_mask":H,"high_magnitude":hi,
                         "sign_assignments":[{"first_coefficients":x&((1<<22)-1),
                         "second_coefficients":x>>22,"low_negative_truth_mask":L} for x,L in sol]})
    for *p,size in orbits:
        W=span(annihilator(p));rs=[mrank(x) for x in W]
        T=[[11,3,-1,1][r] for r in rs]
        R1=sum(1<<x for x,r in enumerate(rs) if r==1);Rt=R1|1
        target=anf(sum(((t>>1)&1)<<x for x,t in enumerate(T)))&HIGH
        if not target:no_mid.append(p)
        if target in D:one_mid.append(p)
        Gs=[f for f in all_supports if f&~Rt==0]
        for v,L in D.items():
            for i in L:
                B,F,fr=S[i]
                for j in D.get(target^v,[]):
                    if j<i:continue
                    C,G,gr=S[j];stats["both_cubic_pairs"]+=1
                    if R1&~(F|G):continue
                    stats["both_rank1_cover"]+=1
                    for hi,H in [(8,h) for h in Gs if not h&~(F&G)]+[(16,1)]:
                        kind=f"both_high{hi}";stats[kind+"_tests"]+=1
                        fit(p,B,C,0,T,fr,gr,H,hi,kind)
                # One middle absent at zero: retain every nonzero affine offset.
                # High=8 and any nonzero point on its linear support lies in both middles.
                # A linear space whose nonzero points lie in a fixed affine coset missing
                # zero has dimension <=1.
                for C,G,gr,off in A.get(target^v,[]):
                    stats["absent_cubic_pairs"]+=1
                    if R1&~(F|G):continue
                    stats["absent_rank1_cover"]+=1
                    for H in [1]+[1|(1<<j) for j in range(1,64) if (R1&F&G)>>j&1]:
                        stats["absent_tests"]+=1
                        fit(p,B,C,off,T,fr,gr,H,8,"absent")
    assert stats=={"both_cubic_pairs":262094,"both_rank1_cover":731,
                   "both_high8_tests":6181,"both_high16_tests":731,
                   "both_high8_fits":8,"both_high8_sign_assignments":8,
                   "both_high16_fits":2,"both_high16_sign_assignments":2,
                   "absent_cubic_pairs":1499477,"absent_rank1_cover":2241,
                   "absent_tests":13427,"absent_fits":43,"absent_sign_assignments":47}
    assert len(fits)==53 and sum(len(f["sign_assignments"]) for f in fits)==57
    assert no_mid==[[1,2,4]] and len(one_mid)==7
    print(json.dumps({"status":"PASS","constraint_spaces":788035,"orbits":68,
                      "no_middle":zero,"no_middle_orbits":no_mid,
                      "at_most_one_middle_orbits":one_mid,"two_middle_stats":dict(stats),
                      "two_middle_fits":fits},indent=2))
if __name__=="__main__":
    assert __debug__
    main(sys.argv[1])
