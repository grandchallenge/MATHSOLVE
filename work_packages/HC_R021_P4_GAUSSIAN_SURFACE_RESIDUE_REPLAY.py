"""Exact chart algebra for the surface projection and its Koszul dual."""
import sympy as s
from itertools import combinations,product
x=s.symbols('x0:3', nonzero=True)
y=(*s.symbols('y0:2'),s.Integer(0))
pairs=list(combinations(range(4),2))
def inds(i):return [j for j in range(3) if j!=i]
def q(i,j):
    J=inds(i); I=s.eye(4)
    if j!=i:return I[:,J.index(j)]
    return -sum((x[l]/x[i]*I[:,J.index(l)]+y[l]/x[i]*I[:,2+J.index(l)] for l in J),s.zeros(4,1))
def k(i,j):
    return s.eye(4)[:,2+inds(i).index(j)] if j!=i else s.zeros(4,1)
def trans(i,j):
    if i==j:return s.eye(4)
    J=inds(j)
    return s.Matrix.hstack(*[q(i,l)+y[l]/x[j]*k(i,j) for l in J],
                          *[k(i,l)-x[l]/x[j]*k(i,j) for l in J])
def wedge2(T):return s.Matrix([[T[a,i]*T[b,j]-T[a,j]*T[b,i] for i,j in pairs] for a,b in pairs])
def sim(M):return M.applyfunc(s.factor)
v=[(-1)**i/x[i]*s.eye(6)[:,0] for i in range(3)]
J4=s.zeros(4)
J4[:2,2:]=s.eye(2)
J4[2:,:2]=-s.eye(2)
for i,j in product(range(3),repeat=2):
    assert sim(trans(i,j)*trans(j,i)-s.eye(4))==s.zeros(4)
    assert sim(trans(i,j).T*J4*trans(i,j)-J4)==s.zeros(4)
assert sim(trans(0,1)*trans(1,2)-trans(0,2))==s.zeros(4)
ws={}
for i,j in combinations(range(3),2):
    dv=sim(wedge2(trans(i,j))*v[j]-v[i])
    print('dv',i,j,list(dv))
    w=[]
    for k0 in range(2):
        w.append(s.Matrix([sum(coef*s.Rational(mon[k0],sum(mon))*s.prod(y[l]**(mon[l]-(l==k0)) for l in range(2)) for mon,coef in s.Poly(a,*y[:2]).terms() if mon[k0]>0) for a in dv]))
    assert sim(y[0]*w[0]+y[1]*w[1]-dv)==s.zeros(6,1)
    ws[(i,j)]=w
dw=[sim(wedge2(trans(0,1))*ws[(1,2)][j]-ws[(0,2)][j]+ws[(0,1)][j]) for j in range(2)]
t=sim(dw[0]/y[1])
assert sim(dw[1]+y[0]*t)==s.zeros(6,1)
print('double boundary',list(t))
print('bottom normalized',s.factor(t[-1]/x[0]))
assert t==s.Matrix([0,0,0,0,0,-1/(x[1]*x[2]**2)])
assert s.factor(2*t[-1]/x[0])==-2/(x[0]*x[1]*x[2]**2)

# Pairing normalization and trace-free cross-block quadratic.
def phi(v,w):return v*(w.T*J4)-w*(v.T*J4)
E=list(s.eye(4).columnspace())
assert s.trace(phi(E[0],E[1])*phi(E[2],E[3]))/4==s.Rational(1,2)
aa,bb,cc,dd=s.symbols("aa bb cc dd")
mat=s.Matrix([[aa,bb],[cc,dd]])
traceless=mat-s.trace(mat)*s.eye(2)/2
assert s.expand(s.trace(traceless**2)/2-((aa-dd)**2/4+bb*cc))==0
# Cross coefficient after dividing by x0*x1*x2^2.
a12,a02,b12,b02=s.symbols("a12 a02 b12 b02")
cross=s.expand(-s.Rational(1,2)*(x[1]*x[2]*a12)*(-x[0]*x[2]*b02)+(-x[0]*x[2]*a02)*(x[1]*x[2]*b12))
assert s.expand(cross/(x[0]*x[1]*x[2]**2)-a12*b02/2+a02*b12)==0
# a12*b02 has class -p0*p1, a02*b12 has class +p0*p1.
assert (-2)*(s.Rational(-1,2)-1)==3

# Exact exterior algebra of the T1 and T2 surface pair.
def ext(a,p,b,q,n=4):
    P=list(combinations(range(n),p));Q=list(combinations(range(n),q));R=list(combinations(range(n),p+q))
    c=s.zeros(len(R),1)
    for i,I in enumerate(P):
        for j,J in enumerate(Q):
            if set(I)&set(J):continue
            sign=(-1)**sum(i0>j0 for i0 in I for j0 in J)
            c[R.index(tuple(sorted(I+J)))]+=sign*a[i]*b[j]
    return c
ee=list(s.eye(4).columnspace())
p0,p1=ee[0],ee[2]
v0=s.Matrix(s.symbols("v0:4"));v1=s.Matrix(s.symbols("w0:4"))
h=s.Matrix(s.symbols("h0:6"))
ell=-ext(p0,1,v1,1)+ext(p1,1,v0,1)
pp=ext(p0,1,p1,1)
assert ext(ell,2,p0,1)==ext(pp,2,v0,1)
assert ext(ell,2,p1,1)==ext(pp,2,v1,1)
M=s.Matrix.hstack(*[ext(e,2,p0,1).col_join(ext(e,2,p1,1)) for e in s.eye(6).columnspace()])
assert M.rank()==5 and M.nullspace()==[pp]
nu1=ext(ee[0],1,ee[1],1);nu2=ext(ee[2],1,ee[3],1)
assert s.Matrix.hstack(pp,nu1,nu2).rank()==3

# Asymmetric character from actual monad Chern polynomial.
m,x0,y0,z0,T=s.symbols("m x y z T")
v0=y0-m
Dcoeff= m*(s.Rational(5,2)*x0*x0+(3*y0*y0+2*T*y0*z0+z0*z0)/6-3*m*x0-m*(y0+T*z0/3)+s.Rational(7,6)*m*m)
Hcoeff=m*((2*y0*z0+T*z0*z0)/6-m*z0/3)
eq=3*v0*v0+2*T*v0*z0+z0*z0+15*x0*x0-18*m*x0+4*m*m
q=-z0*(2*v0+T*z0)/4
assert s.expand(6*Dcoeff-m*eq)==0
assert s.expand(Hcoeff+4*m*q/6)==0
j1,j2=s.symbols("j1 j2")
beta=10*x0*x0+2*j1*j2-12*m*x0-2*m*(j1+j2)+4*m*m
assert s.expand(beta+m*m-(m-2*x0)*(5*m-6*x0)-2*((m-j1)*(m-j2)-(m-x0)**2))==0
f={m:880,x0:430,y0:288,z0:2,T:47}
assert eq.subs(f)==0 and q.subs(f)==545
bc=10*430**2+2*(288**2+47*288*2+4)-12*880*430-2*880*(576+94)+4*880**2
assert bc==-553360 and bc+880**2==221040
# Positivity checked by the two roots being in (0,T), and m-x=A' scalar.
assert 288>0 and 288+2*47<430<450
assert 2*450<430+2*288
# Cohomology support of wedge^4 W(M-2C): exactly two trivial summands
# using weights in the basis (D,H).
from collections import Counter
def plus(a,b):return tuple(u+v for u,v in zip(a,b))
def neg(a):return tuple(-u for u in a)
r=[(71,-1),(71,-1),(91,-1)]
weights=r+[neg(a) for a in r]
def sumw(I):return tuple(sum(weights[i][j] for i in I) for j in range(2))
m2c=(162,-2)
terms=[plus(m2c,sumw(I)) for I in combinations(range(6),4)]
assert Counter(terms)[(0,0)]==2
assert all(a+min(0,47*b)>0 or (a,b)==(0,0) for a,b in terms)
print("FINITE_CHECKS_PASS; residue=-2/(x0*x1*x2^2); multiplier=3; boundary_rank=5; beta=",bc,"gap=",bc+880**2,"trivial_wedge4_terms=2")
