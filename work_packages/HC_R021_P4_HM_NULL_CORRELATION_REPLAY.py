"""Exact rational arithmetic and finite universal charge-two matrices; not continuum verification."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb
import json

T = 47

def norm(a, b):
    return a*a+T*a*b+b*b

def check(x,y,k,q,c):
    assert k%4==0
    assert k*k==8*c*(3*x*x+2*T*x*y+y*y)
    assert q==Q(c,2)*(2*x*y+T*y*y)
    assert q>0
    return k//2

x,y,k,q=2879,4,176460,1783800
m=check(x,y,k,q,150)
assert m>28*(x+T*y) and m<32*x
assert norm(m-30*x,-30*y)==-7016400
n=norm(m-30*x,-30*y)**2
ms={}
for t in range(1,5):
    h0=norm(m+(2*t-30)*x,(2*t-30)*y)**2
    o2=[0,0,10,45][t-1]
    ms[t]=h0-n*o2-sum(ms[r]*comb(t-r+4,4) for r in ms)
    assert ms[t]>=0
assert 6*n+sum(ms.values())==24*16*norm(x,y)**2
for m0 in range(1,5):
    for j in range(m0):
        assert 5*m0+1-4*j>3
        assert 5*m0+2-4*j-2>3
hm={"n":n,"line_multiplicities":ms,"rank":6*n+sum(ms.values())}
x,y,k,q=22162,10,109336,223970
m=check(x,y,k,q,1)
assert m>2*(x+T*y) and 3*x>m
incoming=norm(3*x-m,3*y)**2
assert incoming==24438882554995216
fixtures=[]
for x,y,k,q,windows in [(9020,61,68796,1275327,[3]),(8980,141,75996,3466767,[3,4])]:
    m=check(x,y,k,q,2)
    assert m>2*(x+T*y)
    assert m<(max(windows)+1)*x
    assert [i for i in range(3,max(windows)+2) if norm(m-i*x,-i*y)<0]==windows
    fixtures.append({"x":x,"y":y,"k":k,"q":q,"mixed_twists":windows})

# Finite curved block algebra: use an arbitrary small matrix example,
# exact rational arithmetic and formal graded degrees.
import sympy as sp
u=sp.Matrix([2,-1,3]); b=u.T; s=(b*u)[0]
d=sp.zeros(5); d[1:4,0:1]=u; d[4:5,1:4]=b
e=sp.zeros(5); e[4,0]=1
h=sp.zeros(5); h[0,4]=7
assert d*d==s*e
delta_h=d*h-h*d
assert d*delta_h+delta_h*d==s*(e*h-h*e)
assert (e*h-h*e)[1:4,1:4]==sp.zeros(3)
z1=sp.Matrix([[3,4,-1]]);z2=sp.Matrix([1,2,3]);z=sp.zeros(5)
z[0:1,1:4]=z1;z[1:4,4:5]=z2
dz=d*z+z*d
assert dz[0,0]==(z1*u)[0]
assert dz[1:4,1:4]==u*z1+z2*b
assert dz[4,4]==(b*z2)[0]

def add(c,k,v):
    if v:
        c[k]=c.get(k,0)+v
        if c[k]==0:del c[k]

def monomials(n):
    if n<0:return []
    return [tuple(sum(i==j for i in I) for j in range(5)) for I in combinations_with_replacement(range(5),n)]

# Charge-two monad on P4, with y2=0. Basis U,W_x,W_y,U*.
K=2; n0=K+2; N=2*n0+2*K
deg=[-1]*K+[0]*(2*n0)+[1]*K
d=[[] for _ in range(N)]
for j in range(K):
    for i in range(3):
        d[j].append((K+j+i,i,1))
        if i<2:d[j].append((K+n0+j+i,3+i,1))
for j in range(K):
    for r,v,s in d[j]:
        if r<K+n0:d[K+n0+(n0-1-(r-K))].append((K+2*n0+j,v,s))
        else:d[K+(n0-1-(r-K-n0))].append((K+2*n0+j,v,-s))
for a in range(N):
    out={}
    for b,v,s in d[a]:
        for c,w,t in d[b]:add(out,(c,tuple(sorted((v,w)))),s*t)
    assert not out

def pair(i,j):
    if i==j and deg[i]%2==0:return None,0
    if i<=j:return (i,j),1
    return (j,i),-(-1)**(deg[i]*deg[j]%2)

B={p:[(i,j) for i in range(N) for j in range(i,N) if deg[i]+deg[j]==p and (i!=j or deg[i]%2)] for p in range(-2,3)}
assert [len(B[p]) for p in range(-2,3)]==[3,16,32,16,3]
D={}
for p in range(-2,2):
    D[p]=[]
    for i,j in B[p]:
        r={}
        for a,v,s in d[i]:
            ij,sgn=pair(a,j)
            if ij:add(r,(ij,v),s*sgn)
        for a,v,s in d[j]:
            ij,sgn=pair(i,a)
            if ij:add(r,(ij,v),s*sgn*(-1)**(deg[i]%2))
        D[p].append(r)
for p in range(-2,1):
    for c in D[p]:
        r={}
        for (ij,v),s in c.items():
            for (kl,w),t in D[p+1][B[p+1].index(ij)].items():add(r,(kl,tuple(sorted((v,w)))),s*t)
        assert not r

def O_basis(t):return [{((),mon):1} for mon in monomials(t)]

def omega_gen(t):
    if t<3:return []
    out=[]
    for abc in combinations(range(5),3):
        for m in monomials(t-3):
            col={}
            for i,v in enumerate(abc):
                pr=tuple(x for x in abc if x!=v)
                mon=list(m);mon[v]+=1
                col[pr,tuple(mon)]=(-1)**i
            out.append(col)
    return out

def mat_cols(p,t,kind):
    gen=omega_gen(t+p) if kind=='omega' else O_basis(t+p)
    cols=[]
    for c in D[p]:
        for w in gen:
            col={}
            for (ij,v),s in c.items():
                for (pr,mon),a in w.items():
                    mm=list(mon);mm[v]+=1
                    add(col,(ij,pr,tuple(mm)),s*a)
            cols.append(col)
    return cols

def rank_rat(cols):
    basis={}
    for col0 in cols:
        col={k:Q(v) for k,v in col0.items() if v}
        while col:
            pivot=min(col);a=col[pivot]
            if pivot not in basis:
                basis[pivot]={k:v/a for k,v in col.items()};break
            for k,v in basis[pivot].items():add(col,k,-a*v)
    return len(basis)

line_h2=[]
for t in [-1,0,1,2]:
    line_h2.append(3*len(monomials(t+2))-rank_rat(mat_cols(1,t,'O')))
assert line_h2==[1,0,0,0]
dims=[len(B[p])*rank_rat(omega_gen(3+p)) for p in range(-2,3)]
assert dims==[0,0,320,720,378]
r0=rank_rat(mat_cols(0,3,'omega')); r1=rank_rat(mat_cols(1,3,'omega'))
assert (r0,r1)==(310,378)
assert dims[2]-r0==10 and dims[4]-r1==0
print(json.dumps({"scope":"finite arithmetic and rational universal matrices only","HM":hm,"charge_one_incoming":incoming,"charge_two_fixtures":fixtures,"charge_two_line_h2":line_h2,"omega_dims":dims,"omega_exact_ranks":[r0,r1],"all_finite_checks":"PASS"},sort_keys=True))
