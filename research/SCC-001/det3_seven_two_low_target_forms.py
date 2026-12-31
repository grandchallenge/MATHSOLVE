#!/usr/bin/env python3
"""Generate exact target joint polar forms from the five surviving local geometries."""
from itertools import combinations

def basis(xs):
    B={}
    for x in xs:
        while x:
            p=x.bit_length()-1
            if p in B:x^=B[p]
            else:B[p]=x;break
    return tuple(B[k] for k in sorted(B,reverse=True))

def span(B):
    E=[0]
    for b in B:E += [x^b for x in E]
    return E

def par(x):return x.bit_count()%2

def deg(t,n):
    A=list(t)
    for i in range(n):
        for x in range(1<<n):
            if x>>i&1:A[x]^=A[x^(1<<i)]
    return max((x.bit_count() for x,v in enumerate(A) if v),default=-1)

def subspaces(n,k):
    for piv in combinations(range(n),k):
        free=[(i,j) for i,p in enumerate(piv) for j in range(p) if j not in piv]
        for a in range(1<<len(free)):
            B=[1<<i for i in piv]
            for h,(i,j) in enumerate(free):
                if a>>h&1:B[i]|=1<<j
            yield tuple(B)

def pol(f,x,y):return f(x)^f(y)^f(x^y)^f(0)
def form(B,f):return sum(pol(f,x,y)<<k for k,(x,y) in enumerate(combinations(B,2)))
def pr(B,f):return len(basis(sum(pol(f,x,y)<<i for i,y in enumerate(B)) for x in B))

def main():
    Sigs=set();Ranks=set();num=0
    # Exhaustive predecessor det3_seven_rank5_packet_replay.py leaves just these orbits.
    for S in [(1,10,68),(1,10,84),(10,68,161),(10,84,163),(84,163,286)]:
        B=basis(x for x in range(512) if not any(par(x&a) for a in S))
        rs=[len(basis((x>>(3*i))&7 for i in range(3))) for x in span(B)]
        L=basis(i for i,v in enumerate(rs) if v==1);LS=set(span(L))
        for k in range(max(3,len(L)),7):
            for F in subspaces(6,k):
                FF=set(span(F))
                if not LS<=FF or deg([int(rs[x]==2) for x in span(F)],k)>2:continue
                s=lambda x:int(rs[x]==2)^int(x in FF and rs[x]>=2)
                for a in range(1,64):
                    j=a.bit_length()-1;t=1<<j
                    H=[(1<<i)^(((a>>i)&1)<<j) for i in range(6) if i!=j];E=span(H)
                    if any(deg([s(x^b) for x in E],5)>2 for b in (0,t)):continue
                    num+=1;I=basis(x for x in FF if not par(a&x));G=list(I)
                    for x in H:
                        if len(basis(G+[x]))>len(G):G.append(x)
                    U=list(I)
                    for x in F:
                        if len(basis(U+[x]))>len(U):U.append(x)
                    f=lambda x:s(x);g=lambda x:s(x^t);m=lambda x:int(rs[x]==2)
                    for u,v in [(f,g),(g,f)]:
                        Sigs.add((len(F),len(I),form(G,u),form(G,v),form(U,m)))
                        fs=[u,v,m]
                        Ranks.add((len(F),len(I),pr(H,u),pr(H,v),pr(H,lambda x:u(x)^v(x)),pr(F,m),
                            *(pr(I,lambda x,k=k:sum(f(x) for j,f in enumerate(fs) if k>>j&1)%2)
                              for k in range(1,8))))
    assert num==155 and len(Sigs)==276 and len(Ranks)==17
    print(len(Ranks))
    print('\n'.join(' '.join(map(str,s)) for s in sorted(Ranks)))
    print(len(Sigs))
    print('\n'.join(' '.join(map(str,s)) for s in sorted(Sigs)))

if __name__=='__main__':main()
