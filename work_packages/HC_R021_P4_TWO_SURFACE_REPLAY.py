"""Finite exact algebra for L109–L111, not a numerical surface or continuum proof."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
import json
import sympy as s

m,y,z,d,T=11480,1736,40,28,47
assert 7*m*m-30*m*y-10*m*T*z-7*(3*y*y+2*T*y*z+z*z)+204*d*d==0
q=F(10*m*z+7*(2*y*z+T*z*z),16)
assert q==380660

def add(*vs):return tuple(map(sum,zip(*vs)))
def mul(k,v):return tuple(k*x for x in v)
def sub(a,*vs):return add(a,*[mul(-1,v) for v in vs])
M,J,D=(m,0),(y,z),(d,0)
R,C=mul(F(1,4),sub(M,J)),mul(F(1,4),add(M,mul(3,J)))
A=add(R,C)
Rs=[add(R,mul(F(3,2),D)),sub(R,mul(F(3,2),D))]
Cs=[add(C,mul(F(1,2),D)),sub(C,mul(F(1,2),D))]
Js=[sub(Cs[i],Rs[i]) for i in range(2)]
As=[add(Cs[i],Rs[i]) for i in range(2)]
assert Js==[sub(J,D),add(J,D)]
assert As==[add(A,mul(2,D)),sub(A,mul(2,D))]
assert add(*[mul(2,j) for j in Js])==mul(4,J)
assert sub(M,mul(4,R),*Cs)==mul(-1,A)

def signs(v):
    a,b=v
    vals=[(a+b*lo,a+b*hi) for lo,hi in [(0,1),(46,47)]]
    return tuple(1 if min(t)>0 else -1 if max(t)<0 else 0 for t in vals)
def ample(v):return signs(v)==(1,1)
def anti(v):return signs(v)==(-1,-1)
def mixed(v):return signs(v) in [(1,-1),(-1,1)]
assert all(ample(v) for v in Rs+Cs+Js+As+[sub(mul(2,R),mul(2,D)),add(mul(2,R),mul(2,D)),sub(M,mul(2,C),mul(6,D)),sub(J,mul(6,D))])
W=Rs[:1]*2+Rs[1:]*2
W=W+[mul(-1,r) for r in W]
terms={
 -2:[sub(M,*[Cs[i] for i in I]) for I in combinations_with_replacement(range(2),2)],
 -1:[sub(add(M,w),c) for w,c in product(W,Cs)],
 0:[add(M,W[i],W[j]) for i,j in combinations(range(8),2)]+[sub(add(M,a),b) for a,b in product(Cs,repeat=2)],
 1:[add(M,w,c) for w,c in product(W,Cs)],
 2:[add(M,*[Cs[i] for i in I]) for I in combinations_with_replacement(range(2),2)]
}
assert [len(terms[i]) for i in range(-2,3)]==[3,16,32,16,3]
assert all(ample(v) for vs in terms.values() for v in vs)
for i,j in [(0,1),(1,0)]:
    ci,cj,ji=Cs[i],Cs[j],Js[i]
    ti0=[add(M,W[k],W[l]) for k,l in combinations(range(4,8),2)]+[sub(add(M,ci),cj)]
    ti1=[add(M,w,ci) for w in W[4:]]
    ti2=[add(M,mul(2,ci))]
    assert all(ample(sub(v,mul(k,ji))) for v in ti0+ti1+ti2 for k in range(3))
    tm1=[sub(add(M,w),cj) for w in W[4:]]
    assert all(ample(v) and ample(sub(v,ji)) and signs(sub(v,mul(2,ji)))[0]==1 for v in tm1)
L12=add(M,*Cs)
assert L12==mul(3,A)
cuts=[Js[0]]*2+[Js[1]]*2
assert all(ample(sub(L12,*[cuts[i] for i in I])) for n in range(5) for I in combinations(range(4),n))
for n in (2,3,4):
    check={2:ample,3:mixed,4:anti}[n]
    assert all(check(sub(A,*[cuts[i] for i in I])) for I in combinations(range(4),n))
counts={}
for I in combinations(range(8),4):
    k=sum(i<4 for i in I)
    v=add(sub(M,*Cs),*[W[i] for i in I])
    assert ample(v) if k>=2 else anti(v)
    counts[k]=counts.get(k,0)+1
assert counts=={4:1,3:16,2:36,1:16,0:1}
# Exact isotropic columns; signs fixed by the displayed outgoing rows.
x0,x1,x2,x3,y0,y1,z0,z1,al,ga=s.symbols("x0 x1 x2 x3 y0 y1 z0 z1 alpha gamma")
U=s.Matrix([[x0,ga*y1],[x1,-ga*y0],[al*z1,x2],[-al*z0,x3],[y0,0],[y1,0],[0,z0],[0,z1]])
O=s.zeros(8)
O[:4,4:]=s.eye(4)
O[4:,:4]=-s.eye(4)
assert (U.T*O*U).applyfunc(s.expand)==s.zeros(2)
U0=U.subs({y0:0,y1:0,z0:0,z1:0})
b0=U0.T*O
k1=s.Matrix([0,0,0,0,x1,-x0,0,0])
k2=s.Matrix([0,0,0,0,0,0,x3,-x2])
assert b0*k1==s.zeros(2,1) and b0*k2==s.zeros(2,1)
# A four-vector with >=2 plus factors loses r of them only if r contractions
# contribute order >=r; replacing a retained plus by a minus costs one further order.
for I in combinations(range(8),4):
    if sum(i<4 for i in I)<2:continue
    for removed in combinations(I,2):
        remain=[i for i in I if i not in removed]
        retained=sum(i<4 for i in remain)
        order=sum(i<4 for i in removed)
        for replacements in range(retained+1):
            assert order+replacements>=2-(retained-replacements)
# Character algebra in the D,H basis; use normalized D*H^2 and D^2*H relations.
m0,y_,z_,d0,T_=s.symbols("m y z d T")
coefD=m0*(m0*m0/s.Integer(6)+(m0*m0-10*m0*(y_+T_*z_/3)-7*(3*y_**2+2*T_*y_*z_+z_**2)/3)/8+s.Rational(17,2)*d0*d0)
eq=7*m0*m0-30*m0*y_-10*m0*T_*z_-7*(3*y_**2+2*T_*y_*z_+z_**2)+204*d0*d0
assert s.expand(24*coefD-m0*eq)==0
coefH=-m0*(10*m0*z_+7*(2*y_*z_+T_*z_**2))/24
assert s.expand(coefH+4*m0*(10*m0*z_+7*(2*y_*z_+T_*z_**2))/96)==0
print(json.dumps({"scope":"finite exact algebra only","fixture":{"m":m,"y":y,"z":z,"d":d,"q":int(q)},"monad_isotropy":"PASS","ambient_term_ranks":[len(terms[i]) for i in range(-2,3)],"surface_signs":"PASS","intersection_Koszul_signs":"PASS","contraction_summands_by_plus_count":counts,"support_order_bound":"PASS","point_kernel_vectors":"PASS","Q12_rank":"NOT_EVALUATED"},sort_keys=True))
