"""L100–L104 finite exact checks; not independent continuum verification."""
import contextlib
import io
import itertools
import json
from pathlib import Path
import runpy
import sympy as s

# Exact inherited universal graded exterior-square monad, with y2=0.
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(Path(__file__).with_name("HC_R021_P4_HM_NULL_CORRELATION_REPLAY.py")))
rank = g["rank_rat"]
B = g["B"]
mat = g["mat_cols"]
mon = g["monomials"]
omega = g["omega_gen"]
h0 = {}
for t in (0,1):
    n = len(B[0])*len(mon(t))
    r0 = rank(mat(0,t,"O"))
    rm = rank(mat(-1,t,"O"))
    h0[t] = n-r0-rm-len(mon(t))  # remove symplectic trace
assert h0 == {0:0,1:4}
n = len(B[2])*rank(omega(4))
r = rank(mat(1,2,"omega"))
assert (n,r)==(135,134)
assert len(B[2])*len(mon(2))-rank(mat(1,0,"O"))==0

# Degree-support bookkeeping for Beilinson/Serre/Euler screen.
support = {0:{0},1:{0},2:{0},3:{2},4:{2},5:{4}}
for j,a in enumerate([0,0,0,2,2]):
    b=2+j-a
    q=4-b
    if j==0:
        assert q==2 and q not in support[5]
    else:
        # Euler resolution of Omega^(4-j)(-j) begins at O(-4)
        assert all(q-p not in support[4-p] for p in range(5-j))

# Exact earlier-window fixture, check line indices using quadratic norm.
T=47
x,y,k,q=2184,71,21500,547055
m=k//2
assert k*k==16*(3*x*x+2*T*x*y+y*y)
assert q==2*x*y+T*y*y
norm=lambda a,b:a*a+T*a*b+b*b
assert m>x+T*y and m<5*x
assert [j for j in range(6) if norm(m-j*x,-j*y)<0]==[2,3,4]

# L102 outgoing y-block kills all six degree-one monomials times endpoint squares.
y0,y1,e0,e1=s.symbols("y0 y1 e0 e1")
basis=[z*w for z in (y0,y1) for w in (e0**2,e0*e1,e1**2)]
rels=[s.expand(a*b) for a in (y0*e0,y1*e0+y0*e1,y1*e1) for b in (e0,e1)]
relmat=s.Matrix([[s.Poly(r,y0,y1,e0,e1).coeff_monomial(b) for r in rels] for b in basis])
assert relmat.rank()==6

# General exact exterior operations on 6-dimensional coefficient space.
def basis(k,n=6):return list(itertools.combinations(range(n),k))
def contract(c,w,k,n=6):
    out=s.zeros(len(basis(k-1,n)),1); I=basis(k-1,n)
    for coeff,tup in zip(w,basis(k,n)):
        for j,a in enumerate(tup):
            out[I.index(tup[:j]+tup[j+1:])]+=(-1)**j*c[a]*coeff
    return out.applyfunc(s.expand)
def wedge_vec(a,b):
    return s.Matrix([s.expand(a[i]*b[j]-a[j]*b[i]) for i,j in basis(2,len(a))])
X=s.symbols("x0:3"); dX=s.symbols("dx0:3")
Y=s.symbols("y0:2")+(s.Integer(0),); dY=s.symbols("dy0:2")
lam,alpha=s.symbols("lambda alpha")
xrow=s.Matrix([0,0,0,*X])
dxrow=s.Matrix([0,0,0,*dX])
b=s.Matrix([-v for v in Y]+list(X))
eta=s.zeros(15,1)
eta[basis(2).index((4,5))]=X[0]
eta[basis(2).index((3,5))]=-X[1]
eta[basis(2).index((3,4))]=X[2]
deta=eta.xreplace(dict(zip(X,dX)))
xi=contract(dxrow,eta,2)
assert contract(xrow,eta,2)==s.zeros(6,1)
assert contract(xrow,deta,2)==-xi
assert contract(xrow,xi,1)==s.zeros(1,1)
assert contract(dxrow+alpha*xrow,eta,2)==xi
for j in range(2):
    wyy=dY[j]*eta-lam*Y[j]*deta
    wxy=lam*wedge_vec(s.eye(6)[:,j],xi)
    assert contract(b,wyy+wxy,2)==s.zeros(6,1)
    assert ((dY[j]+lam*alpha*Y[j])*eta-lam*Y[j]*(deta+alpha*eta)-wyy).applyfunc(s.expand)==s.zeros(15,1)

# Exact boundary multiplication map: both pure directions, rank five, isotropic kernel.
E=list(s.eye(4).columnspace())
z0=E[0];z1=E[2]
G=s.Matrix.hstack(*[-wedge_vec(z1,w) for w in E],*[wedge_vec(z0,w) for w in E])
assert G.rank()==5
for pure in (wedge_vec(E[0],E[1]),wedge_vec(E[2],E[3])):
    assert G.row_join(pure).rank()==5
pairs=basis(2,4)
gram=s.Matrix(6,6,lambda i,j: s.LeviCivita(*(pairs[i]+pairs[j])))
K=(G.T*gram).nullspace()
assert len(K)==1 and K[0]==wedge_vec(E[0],E[2])

# Weighted positive-control arithmetic and odd-trace rational obstruction.
x,y,z,t=s.symbols("x y z T")
dD=(x*x)/2+(3*y*y+2*t*y*z+z*z)/6-2*x*(y+t*z/3)
dH=(2*y*z+t*z*z)/6-2*x*z/3
coefD=s.expand((4*x)**3/48+2*x*dD)
coefH=s.expand(2*x*dH)
assert s.expand(3*coefD/x-(3*(y-2*x)**2+2*t*(y-2*x)*z+z*z-5*x*x))==0
assert s.expand(coefD.subs({x:8*t,y:6*t,z:2})+160*t**3-32*t/3)==0
assert s.expand(coefH.subs({x:8*t,y:6*t,z:2})+96*t*t)==0
for Tmod,v,z0,x0 in itertools.product((1,3,5,7),range(8),range(8),range(8)):
    if (3*v*v+2*Tmod*v*z0+z0*z0-5*x0*x0)%8==0:
        assert v%2==z0%2==x0%2==0
print(json.dumps({"scope":"finite exact algebra only","diagonal_degree_table":"PASS",
 "P0_h0":h0,"omega2_2_outgoing_rank":r,"omega2_2_h2":n-r,
 "early_mixed_windows":[2,3,4],"y_endpoint_span_rank":relmat.rank(),
 "gaussian_contractions":"PASS","dual_scalar_cup_rank":G.rank(),
 "both_pure_RM_directions":True,"odd_trace_ansatz_mod8":"NO_PRIMITIVE_SOLUTION"},sort_keys=True))
