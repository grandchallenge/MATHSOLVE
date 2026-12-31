"""Finite exact prerequisites for L114-L115; not independent continuum verification."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
import json
import sympy as s

T,m,y,z,d0=47,11480,1736,40,28
M,J,d=(m,0),(y,z),(d0,0)
def add(*vs): return tuple(map(sum,zip(*vs)))
def mul(k,v): return tuple(k*x for x in v)
def sub(a,*vs): return add(a,*[mul(-1,v) for v in vs])
def index(v):
    a,b=v
    vals=[(a+b*l,a+b*r) for l,r in [(F(0),F(1,46)),(F(46),F(47))]]
    signs=[1 if min(w)>0 else -1 if max(w)<0 else 0 for w in vals]
    assert 0 not in signs,(v,signs)
    return 2*sum(x<0 for x in signs)
def norm(v):
    a,b=v
    return a*a+T*a*b+b*b
def chi(v): return norm(v)**2
R=mul(F(1,4),sub(M,J))
C=mul(F(1,4),add(M,mul(3,J)))
A=add(R,C)
R1,R2=add(R,mul(F(3,2),d)),sub(R,mul(F(3,2),d))
C1,C2=add(C,mul(F(1,2),d)),sub(C,mul(F(1,2),d))
J1,J2=sub(J,d),add(J,d)
A1,A2=add(A,mul(2,d)),sub(A,mul(2,d))
Dstar=sub(M,C1,C2)
L=sub(mul(4,J),A)
L12=add(M,C1,C2)
assert Dstar==(3136,-60) and L==(336,140)
assert add(Dstar,L)==add(J1,J2) and L12==mul(3,A)
assert all(index(v)==0 for v in [sub(A1,J2),sub(A2,J1),sub(mul(2,R),mul(2,d)),add(mul(2,R),mul(2,d))])
assert sub(add(M,C1),R2,A1)==A
assert sub(add(M,C2),R1,A2)==A
assert sub(L,A1,A2)==sub(mul(4,J),L12)
cuts=[J1,J2]
def twists(v,k): return [sub(v,*ss) for ss in combinations(cuts,k)]
for U in (Dstar,L):
    for k,q in enumerate([0,2,4]):
        assert all(index(v)==q for v in twists(U,k)),(U,k)
    # H0 from ambient only; no incoming spectral-sequence differential.
    assert all(index(v)!=r-1 for r in (1,2) for v in twists(U,r))
Wminus=[mul(-1,R1),mul(-1,R2),R1,R2]
assert add(*Wminus)==(0,0)
terms={0:[add(M,*p) for p in combinations(Wminus,2)],
       1:[add(M,w,c) for w,c in product(Wminus,[C1,C2])],
       2:[add(M,*p) for p in combinations_with_replacement([C1,C2],2)]}
assert [len(terms[i]) for i in (0,1,2)]==[6,8,3]
assert all(index(v)==0 for vs in terms.values() for u in vs for k in range(3) for v in twists(u,k))
for i,ci,diagonal_cuts,sgn in [
    (1,C1,[A1,sub(A,d),J1],1),(2,C2,[add(A,d),A2,J2],-1)]:
    target=add(M,mul(2,ci))
    pairs=[sub(target,*p) for p in combinations(diagonal_cuts,2)]
    assert set(pairs)=={A,M,add(M,mul(3*sgn,d))}
    assert all(index(v)==0 for p in pairs for k in range(3) for v in twists(p,k))
    triple=sub(target,*diagonal_cuts)
    assert triple==add(mul(2,R),mul(sgn,d))
    assert all(index(v)==0 for k in (0,1) for v in twists(triple,k))
    assert index(twists(triple,2)[0])==2
# Monadic isotropy, actual alternate Lagrangian split and row matrix.
x0,x2,p,pp,y0,y1,z0,z1,al,ga=s.symbols("x0 x2 p pp y0 y1 z0 z1 alpha gamma")
U=s.Matrix([[x0,ga*y1],[z0*p,-ga*y0],[al*z1,x2],[-al*z0,y0*pp],[y0,0],[y1,0],[0,z0],[0,z1]])
O=s.zeros(8);O[:4,4:]=s.eye(4);O[4:,:4]=-s.eye(4)
assert (U.T*O*U).applyfunc(s.expand)==s.zeros(2)
Zstar=U.subs({y0:0,z0:0})
plus=[0,2,5,7];minus=[4,6,1,3]
assert O.extract(plus,plus)==s.zeros(4)
assert O.extract(minus,minus)==s.zeros(4)
assert Zstar.extract(minus,[0,1])==s.zeros(4,2)
assert (Zstar.T*O).extract([0,1],minus)==s.Matrix([[x0,al*z1,-y1,0],[ga*y1,x2,0,-z1]])
B=U.subs({y0:0,y1:0,z0:0,z1:0})
assert B.extract([0,2],[0,1])==s.diag(x0,x2)
# Cross syzygy at Z1, and the two exact curve equations.
r1=(U.T*O)[0,4:8].subs({y0:0,y1:0})
w=s.Matrix([al*z1,0,-x0,0])
assert (r1*w).applyfunc(s.expand)==s.zeros(1,1)
assert ((U.T*O)[1,4:8]*w).subs({y0:0,y1:0,z0:0,z1:0})==s.Matrix([[-x0*x2]])
assert r1.subs(z0,0)==s.Matrix([[x0,0,al*z1,0]])
assert (U.T*O)[1,4:8].subs({z0:0,z1:0,y0:0})==s.Matrix([[ga*y1,0,x2,0]])
h=chi(L)
assert h==5491411077376
Pj=norm(J);Sj=2*y+T*z
beta=F(m*m-5*m*Sj-7*Pj,2)+34*d0*d0
assert beta==-109656960
assert 7*m*m-30*m*y-10*m*T*z-7*(3*y*y+2*T*y*z+z*z)+204*d0*d0==0
q=F(10*m*z+7*(2*y*z+T*z*z),16)
assert q==380660
print(json.dumps(dict(scope="finite exact prerequisites; continuum proof separate",
    isotropy="PASS",alternate_split="PASS",curve_rows="PASS",cross_syzygy="PASS",
    surface_koszul_indices="PASS",diagonal_elimination_indices="PASS",
    exceptional_Q12_dimension=int(h),third_surface_H2_dimension=int(h),
    scalar_cup="ZERO_BY_L115_PROOF",beta=int(beta),auxiliary_q=int(q),
    regular_full_second_support="NOT_ESTABLISHED",other_exceptional_choices="OPEN"),sort_keys=True))
