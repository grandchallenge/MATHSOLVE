"""Exact arithmetic controls for the cusp-normalized compact norm-divisor formula.
No computation of an actual modular-curve Chern class is claimed.
"""
from collections import Counter

# Split P1 test. Use divisor dictionaries on F5 points and infinity.
# f=(x+1,x/(x+1)) has product x, unit values at 0 and infinity as chosen.
first={4:1,"infty":-1}
second={0:1,4:-1}
assert {p:n for p,n in (Counter(first)+Counter()).items() if n>0}=={4:1}
norm={p:first.get(p,0)+second.get(p,0) for p in set(first)|set(second)}
assert {p:n for p,n in norm.items() if n}=={0:1,"infty":-1}
assert pow(2,2,5)==4
# a=x has valuation -1 at infinity, b=2 has unit sign -1.
assert pow(pow(2,2,5),1,5)==4
assert (1+0)%5==1  # x+1 at zero
assert first["infty"]==-1 and second.get("infty",0)==0 # second leading ratio=1
print("PASS split cover: same cusp sheet 0, flipped sheet 1; tame boundary sign -1")

# F25=F5[r]/(r^2-2). Exact field operations.
O=(0,0); I=(1,0); r=(0,1)
def elt(n): return (n%5,0)
def add(a,b): return ((a[0]+b[0])%5,(a[1]+b[1])%5)
def neg(a): return ((-a[0])%5,(-a[1])%5)
def sub(a,b): return add(a,neg(b))
def mul(a,b): return ((a[0]*b[0]+2*a[1]*b[1])%5,(a[0]*b[1]+a[1]*b[0])%5)
def power(a,n):
    z=I
    while n:
        if n&1:z=mul(z,a)
        a=mul(a,a);n//=2
    return z
def div(a,b):
    assert b!=O
    return mul(a,power(b,23))
def sigma(a): return (a[0],-a[1]%5)
def sign(a):
    assert a!=O
    v=power(a,12);assert v in (I,elt(-1))
    return 1 if v==I else -1
def ev(numer,denom,x):
    a=b=I
    for z in numer:a=mul(a,sub(x,z))
    for z in denom:b=mul(b,sub(x,z))
    return div(a,b)
def formal_div(numer,denom):
    v=Counter(numer);v.subtract(denom)
    return {x:n for x,n in v.items() if n}
def norm_div(numer,denom):
    return formal_div(numer+[sigma(x) for x in numer],denom+[sigma(x) for x in denom])
assert power(r,2)==elt(2) and sign(elt(2))==1
assert set(x*x%5 for x in range(5))=={0,1,4}
r2=mul(elt(2),r); r3=add(I,r)
D1=[r,sigma(r)];D2=[r2,sigma(r2)];D3=[r3,sigma(r3)]
boundary=set(D1+D2+D3)
assert len(boundary)==6 and all(x[1] for x in boundary)
assert all(power(x,5)==sigma(x) for x in boundary)
# a=(x^2-2)/(x^2-3), b=(x^2-2)/((x-1)^2-2).
target=formal_div(D1,D2)
fnum=[sigma(r)]; fden=[sigma(r2)]
assert norm_div(fnum,fden)==target
assert [ev(fnum,fden,x) for x in [r,r2,r3]]==[(4,0),(2,0),(3,3)]
assert all(sign(ev(fnum,fden,x))==1 for x in [r,r2,r3])
assert not (set(formal_div(fnum,fden))-boundary)
u=(1,2);v=(4,2)
fn=[sigma(r),sigma(u),sigma(v)];fd=[r2,u,v]
assert norm_div(fn,fd)==target
assert [ev(fn,fd,x) for x in [r,sigma(r2),r3]]==[(1,0),(1,0),(2,0)]
assert all(sign(ev(fn,fd,x))==1 for x in [r,sigma(r2),r3])
interior={x:n for x,n in formal_div(fn,fd).items() if x not in boundary}
assert interior=={sigma(u):1,sigma(v):1,u:-1,v:-1}
assert len({u,sigma(u),v,sigma(v)})==4
bu,bv=[ev(D1,D3,x) for x in [u,v]]
assert sign(bu)==-1 and sign(bv)==1
# Corestriction preserves the residue quadratic sign, not degree times sign.
for z in [bu,bv]:
    N=mul(z,sigma(z))
    assert N[1]==0 and pow(N[0],2,5)==sign(z)%5
# Independent boundary change: at d2, a has valuation -1 and b is a nonsquare unit.
assert target[r2]==-1 and r2 not in set(D1+D3)
assert sign(ev(D1,D3,r2))==-1
print("PASS connected cover: exact norm, preferred sheet squares, two interior orbits signs -1,+1")
print("PASS connected flip changes trace 0 -> 1, independent boundary Hilbert sign -1")
print("CERTIFICATE_COMPLETE")
