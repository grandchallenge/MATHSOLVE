"""Exact arithmetic controls for CURVE-148--151.
No modular source cup oracle; controls are finite-field elliptic curves.
"""
from functools import lru_cache
from math import isqrt,gcd,prod

def prime(n):return n>1 and all(n%i for i in range(2,isqrt(n)+1))
def add(P,Q,A,p):
    if P is None:return Q
    if Q is None:return P
    x,y=P;z,w=Q
    if x==z and (y+w)%p==0:return None
    s=((3*x*x+A)*pow(2*y,-1,p) if P==Q else (w-y)*pow(z-x,-1,p))%p
    X=(s*s-x-z)%p
    return X,(s*(x-X)-y)%p
def mul(n,P,A,p):
    R=None
    while n:
        if n&1:R=add(R,P,A,p)
        P=add(P,P,A,p);n//=2
    return R
def psi(n,P,A,B,p):
    x,y=P
    assert y%p
    d=2*y%p
    @lru_cache(None)
    def f(n):
        if n==0:return 0
        if n==1:return 1
        if n==2:return d
        if n==3:return (3*x**4+6*A*x*x+12*B*x-A*A)%p
        if n==4:return (4*y*(x**6+5*A*x**4+20*B*x**3-5*A*A*x*x-4*A*B*x-8*B*B-A**3))%p
        m=n//2
        if n%2:return (f(m+2)*f(m)**3-f(m-1)*f(m+1)**3)%p
        return (f(m)*pow(d,-1,p)*(f(m+2)*f(m-1)**2-f(m-2)*f(m+1)**2))%p
    return f(n)
def theta(c,P,A,B,p):
    assert gcd(c,6*p)==1
    delta=-16*(4*A**3+27*B**2)%p
    assert delta
    return (-1)**((c-1)//2)*pow(delta,(c*c-1)//12,p)*pow(psi(c,P,A,B,p),-1,p)%p
def velu(P,H,A,B,p):
    assert P is not None and P not in H
    aa=(A-5*sum(3*T[0]**2+A for T in H if T is not None))%p
    bb=(B-7*sum(5*T[0]**3+3*A*T[0]+2*B for T in H if T is not None))%p
    x,y=P
    for T in H:
        if T is None:continue
        U=add(P,T,A,p);assert U is not None
        x=(x+U[0]-T[0])%p;y=(y+U[1]-T[1])%p
    assert (y*y-x**3-aa*x-bb)%p==0
    return (x,y),aa,bb

p=59;A=-1;B=0;P=(7,10);Q=mul(2,P,A,p)
assert Q==(21,53)
tors=[None,(0,0),(1,0),(p-1,0)]
for c,want in zip([5,7,37,77,133,229,397],[55,43,15,2,35,28,22]):
    v=theta(c,Q,A,B,p)
    vv=prod(theta(c,add(P,T,A,p),A,B,p) for T in tors)%p
    assert vv==v==want
    u=3;scaled=(u*u*Q[0]%p,u**3*Q[1]%p)
    assert theta(c,scaled,u**4*A%p,u**6*B%p,p)==v
    if c==7:assert vv != -v%p
    else:
        assert c%4==1 and (c*c-1)%24==0
        assert pow(v,(p-1)//2,p)==pow(psi(c,Q,A,B,p),(p-1)//2,p)
print("PASS normalized theta [2] norms, scaling, squareclass and sign-negative control")

def norm_check(P,H,A,B,p,d):
    R,aa,bb=velu(P,H,A,B,p)
    left=prod(theta(d,add(P,T,A,p),A,B,p) for T in H[1:])%p
    right=theta(d,R,aa,bb,p)*pow(theta(d,P,A,B,p),-1,p)%p
    assert left==right
    return R,aa,bb,left

for N,A0,c,d,p,Q,T,wantN,wantA in [
    (431,11,133,397,606847,(75527,392357),(84258,14988),166851,542569),
    (1439,19,77,229,12248767,(11427009,7418330),(10644933,6368006),3653731,11286253)]:
    M=32*A0;L=M*N;A=-1;B=0
    assert prime(p) and p%4==3 and (p+1)%(2*L)==0
    for R,n in [(Q,M),(T,N)]:
        assert (R[1]**2-R[0]**3-A*R[0]-B)%p==0
        assert mul(n,R,A,p) is None
        assert all(mul(n//ell,R,A,p) is not None for ell in range(2,n+1) if n%ell==0 and prime(ell))
    H=[mul(i,T,A,p) for i in range(N)]
    assert len(set(H))==N
    R,aa,bb,left=norm_check(Q,H,A,B,p,d)
    assert left==wantN and mul(M,R,aa,p) is None
    reduced=psi(d,R,aa,bb,p)*pow(psi(d,Q,A,B,p),-1,p)%p
    assert pow(reduced,(p-1)//2,p)==pow(left,(p-1)//2,p)
    S=mul(32,Q,A,p);P0=mul(A0,Q,A,p)
    H0=[mul(i,S,A,p) for i in range(A0)]
    assert len(set(H0))==A0
    R0,a0,b0,left0=norm_check(P0,H0,A,B,p,c)
    assert left0==wantA
    reduced=psi(c,R0,a0,b0,p)*pow(psi(c,P0,A,B,p),-1,p)%p
    assert pow(reduced,(p-1)//2,p)==pow(left0,(p-1)//2,p)
    print("PASS exact Velu controls",N,A0,p,"N norm",left,"A norm",left0)

p=19;A=1;B=0;N=5;T=(5,4);Q=(8,8);d=7
H=[mul(i,T,A,p) for i in range(N)]
R,aa,bb,left=norm_check(Q,H,A,B,p,d)
assert (R,aa,bb,left)==((7,2),12,14,15)
assert pow(left,(p-1)//2,p)==p-1
print("PASS even-degree norm is nonsquare, not zero")

def order(a,m):
    assert gcd(a,m)==1
    k=1
    while pow(a,k,m)!=1:k+=1
    return k
def sl(m):
    z=m**3
    for ell in range(2,m+1):
        if m%ell==0 and prime(ell):z=z//(ell*ell)*(ell*ell-1)
    return z
for N,A0,want,ratio in [(431,11,7007109120,4300),(1439,19,121031884800,25884)]:
    M=32*A0
    original=(A0-1)*sl(M)*(N*N-1)//2
    reduced=sl(32)*A0*(A0*A0-1)*(N+1)//2
    assert reduced==want and original==ratio*reduced
    print("PASS generic sheet count",N,original,reduced,ratio)
assert order(289,1024)==32 and order(289,352)==5 and order(289,608)==9
assert order(289,32)==1 and order(449,32)==1
for N,A0,p,roots,vals,signs in [
    (431,32,37889,[17136,27125,31516],[5037,5971,26880],[-1,-1,1]),
    (431,11,1409,[210,361,837],[814,130,464],[1,-1,-1]),
    (1439,19,19457,[11254,12515,15140],[16705,7604,14676],[1,-1,-1])]:
    assert prime(p) and p%(32*A0)==1
    if N==431:
        assert all((x**3+x*x-64)%p==0 for x in roots)
        zz=[(-57*x*x+191*x+72)*pow(32,-1,p)%p for x in roots]
    else:
        assert all((x**3+5*x*x+32*x-64)%p==0 for x in roots)
        zz=[(21*x*x+137*x+880)*pow(16,-1,p)%p for x in roots]
    assert len(set(roots))==3 and zz==vals
    assert [1 if pow(z,(p-1)//2,p)==1 else -1 for z in zz]==signs
    print("PASS detecting prime, target only",N,A0,p,signs)
print("CERTIFICATE_COMPLETE")
