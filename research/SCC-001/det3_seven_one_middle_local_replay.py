#!/usr/bin/env python3
"""Complete one-middle local envelope at seven gates, rank five, d=3."""
from det3_seven_one_low_local_replay import (basis,span,annihilator,mrank,subspaces,par,
    anf,HIGH,support,qm,eval_rows,solutions)
from itertools import combinations,permutations
from collections import defaultdict,Counter
import json,subprocess,sys
ALL=(1<<64)-1
def bits(x):
    while x:
        b=x&-x;yield b.bit_length()-1;x^=b
def compress(x,P):return sum(((x>>v)&1)<<i for i,v in enumerate(P))
def degree(x,n):
    for i in range(n):
        m=sum(1<<j for j in range(1<<n) if not(j>>i&1))
        x^=(x&m)<<(1<<i)
    return max((i.bit_count() for i in bits(x)),default=-1)
def comp_orbits(Fs,W):
    # Row 1 is zero. GL(2,2) on the two remaining rows and GL(3,2) on columns.
    coord={x:i for i,x in enumerate(W)}
    G=[]
    for i,j in permutations((1,2),2):
        G.append([coord[x^(((x>>(3*i))&7)<<(3*j))] for x in W])
    for i,j in permutations(range(3),2):
        G.append([coord[x^sum(((x>>(3*k+i))&1)<<(3*k+j) for k in range(3))] for x in W])
    assert all(mrank(W[i])==mrank(W[g[i]]) for g in G for i in range(64))
    unseen=set(Fs);out=[]
    while unseen:
        f=min(unseen);Q=[f];unseen.remove(f)
        for x in Q:
            for g in G:
                y=sum(1<<g[i] for i in bits(x))
                assert y in Fs
                if y in unseen:unseen.remove(y);Q.append(y)
        out.append((f,len(Q)))
    assert sum(n for _,n in out)==len(Fs)
    return out
def solve_high_pair(T,lo,mid,G,H,rows):
    E=rows[G];J=rows[H];eq=[]
    for x,t in enumerate(T):
        r=(t-lo[x]-mid[x])//4
        a=E.get(x,0);b=J.get(x,0)<<22
        if a and b:
            if r==0:eq.append((a^b,1))
            elif abs(r)==2:eq.extend(((a,int(r<0)),(b,int(r<0))))
            else:return None
        elif a or b:
            if abs(r)!=1:return None
            eq.append((a^b,int(r<0)))
        elif r:return None
    for q in solutions(eq,len(qm(len(E).bit_length()-1)),len(qm(len(J).bit_length()-1))):
        s=sum(par(q&a)<<x for x,a in E.items())
        t=sum(par((q>>22)&a)<<x for x,a in J.items())
        yield s,t
def main(exe):
    # Store all affine supports. A magnitude-four packet has dimension >=1.
    data={};L={};Fmap=defaultdict(list);rows={}
    for k in range(7):
        for B in subspaces(6,k):
            P=span(B);F=support(B);L[F]=B
            seen=set()
            for t in range(64):
                if t in seen:continue
                X=[t^v for v in P];seen.update(X);G=sum(1<<x for x in X)
                data[G]=(B,t,X)
                if k>=3:Fmap[anf(G)&HIGH].append(G)
    linear=[g for g in L if g!=1]
    affine=[g for g,(b,_,_) in data.items() if b]
    assert len(linear)==2824 and len(affine)==26323
    stats=Counter();result=[];examples=[]
    orbits=sorted(tuple(map(int,l.split())) for l in subprocess.check_output([exe],text=True).splitlines())
    assert len(orbits)==68 and sum(x[-1] for x in orbits)==788035
    for *p,size in orbits:
        W=span(annihilator(p));rs=[mrank(x) for x in W];T=[[11,3,-1,1][r] for r in rs]
        tt=sum(((t>>1)&1)<<x for x,t in enumerate(T));Fs=Fmap[anf(tt)&HIGH]
        if not Fs:continue
        reps=comp_orbits(Fs,W) if p==[1,2,4] else [(f,1) for f in Fs]
        stats["middle_supports"]+=len(Fs);stats["middle_representatives"]+=len(reps)
        R1=sum(1<<x for x,r in enumerate(rs) if r==1)
        for F,orbit in reps:
            B,off,P=data[F];n=len(B);lo=[1-2*((tt^F)>>x&1) for x in range(64)]
            assert not(anf(tt^F)&HIGH)
            base=[(t-lo[x]-2*((F>>x)&1))//4 for x,t in enumerate(T)]
            assert all((t-lo[x]-2*((F>>x)&1))%4==0 for x,t in enumerate(T))
            pm=sum((r&1)<<x for x,r in enumerate(base))
            # No magnitude-four packet: parity forces the middle sign.
            if not(pm&~F):
                stats["no_four_parity"]+=orbit
                assert degree(compress(pm,P),n)>2
            # Signature for XOR of magnitude-four indicators: fixed outside F,
            # and a quadratic difference from pm on F.
            masks=[sum(1<<x for x in range(1<<n) if not(x>>i&1)) for i in range(n)]
            hi=sum(1<<x for x in range(1<<n) if x.bit_count()>2)
            def sig(G):
                v=compress(G,P)
                for i,m in enumerate(masks):v^=(v&m)<<(1<<i)
                return (G&~F)|(v&hi)<<64
            want=sig(pm)
            counts=Counter()
            def record(kind,G,H,q,s,t,A):
                counts[kind]+=1;stats[kind+"_fits"]+=orbit
                for x in range(64):
                    val=lo[x]+(2-4*((q>>x)&1) if F>>x&1 else 0)
                    val+=(4-8*((s>>x)&1) if G>>x&1 else 0)
                    val+=(A-2*A*((t>>x)&1) if H>>x&1 else 0)
                    assert val==T[x]
                examples.append(dict(constraints=p,F=F,G=G,H=H,A=A,middle_negative=q,first_high_negative=s,second_high_negative=t,low_negative=tt^F))
            # Both high amplitudes four; both supports through zero.
            if F&1:
                bucket=defaultdict(list)
                for G in linear:bucket[sig(G)].append(G)
                for s0,gs in bucket.items():
                    s1=s0^want
                    if s1<s0:continue
                    for G in gs:
                        for H in bucket.get(s1,()):
                            if s0==s1 and H<G:continue
                            stats["four_four_candidates"]+=1
                            q=(pm^G^H)&F
                            mid=[(2-4*((q>>x)&1)) if F>>x&1 else 0 for x in range(64)]
                            if T[0]-lo[0]-mid[0]!=8:continue
                            for g in (G,H):
                                if g not in rows:rows[g]=eval_rows(data[g][0])
                            st=list(solve_high_pair(T,lo,mid,G,H,rows))
                            if st:
                                stats["four_four_supports"]+=orbit
                                for z in st:record("four_four",G,H,q,*z,4)
            # Exactly one magnitude-four packet G. Other high must be >=8,
            # and present at zero. At zero the residual is 8 or 12. Thus
            # high magnitude eight or sixteen, latter with G present and negative.
            for G in affine:
                if (G&~F)!=(pm&~F):continue
                if sig(G)!=want:continue
                stats["single_four_candidates"]+=1
                q=(pm^G)&F
                r=[b+((q>>x)&1) for x,b in enumerate(base)]
                if r[0] not in (2,3):continue
                assert all(r[x] in (-1,0,1) and bool(r[x])==bool(G>>x&1) for x in range(1,64))
                # high 16 only singleton; high4 must be negative at zero.
                if r[0]==3:
                    s=sum(1<<x for x in range(1,64) if r[x]<0)|1
                    if degree(compress(s,data[G][2]),len(data[G][0]))<=2:
                        record("four_sixteen",G,1,q,s,0,16)
                # high 8. Nonzero support points must belong to G. If G
                # misses zero, H has dimension <=1.
                if G&1:
                    Hs=[h for h in L if not h&~G]
                else:Hs=[1]+[1|(1<<x) for x in bits(G)]
                for H in Hs:
                    stats["four_eight_candidates"]+=1
                    neg=sum(1<<x for x in range(1,64) if r[x]<0)
                    s=neg^(H&~1);t=neg&H
                    if degree(compress(s,data[G][2]),len(data[G][0]))>2:continue
                    if degree(compress(t,data[H][2]),len(data[H][0]))>2:continue
                    record("four_eight",G,H,q,s,t,8)
            if counts:result.append(dict(constraints=p,middle=F,middle_orbit=orbit,counts=dict(counts)))
        print("orbit",p,"middle",len(Fs),"reps",len(reps),"cumulative",dict(stats),file=sys.stderr,flush=True)
    assert stats["middle_supports"]==2779 and stats["middle_representatives"]==70
    assert stats["four_four_supports"]==stats["four_four_fits"]==46 and len(examples)==6 and not stats["single_four_candidates"]
    print(json.dumps(dict(status="PASS",stats=dict(stats),representative_fits=result,examples=examples),indent=2))
if __name__=="__main__":main(sys.argv[1])
