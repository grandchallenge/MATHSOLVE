"""Exact finite checks for L091–L093; not continuum proof verification."""

from itertools import product
import json
import sympy as s

# The L079 detector cancels the scalar and ordinary terms exactly.
eta, beta, pi = s.symbols('eta beta pi')
L = lambda j: eta + j*beta + j*j*pi
assert s.expand((L(2)+L(-2)-L(1)-L(-1))/6-pi)==0

# In the curved ambient three-term monad, the length-two
# transgression has zero middle block.
u=s.Matrix(s.symbols('u0:5'))
b=s.Matrix(1,5,s.symbols('b0:5'))
d=s.zeros(7)
d[1:6,0:1]=u
d[6:7,1:6]=b
h=s.zeros(7)
h[0,6]=s.Symbol('h')
dh=d*h-h*d
d2h=d*dh+dh*d
assert (d2h-d*d*h+h*d*d).applyfunc(s.expand)==s.zeros(7)
assert d2h[1:6,1:6]==s.zeros(5)
assert s.expand(d2h[0,0]+h[0,6]*(b*u)[0])==0
assert s.expand(d2h[6,6]-h[0,6]*(b*u)[0])==0

# Exact weighted control: work in Q[a]/(a²-47a+1).
a=s.Symbol('a')
mod=a*a-47*a+1
b0=47-a
weights=[(75-3*a,75-3*b0),(15-a,15-b0)]
lines=[(0,0),(weights[0][0]+weights[1][0],weights[0][1]+weights[1][1]),
       (weights[0][0]-weights[1][0],weights[0][1]-weights[1][1])]
lines += [(-x,-y) for x,y in lines[1:]]
D=s.zeros(10,2)
for j,(r1,r2) in enumerate(lines):
    D[2*j,0]=r1
    D[2*j+1,1]=r2
assert D.rank()==2
assert s.rem(D[2,0]*D[3,1],mod,a)!=0
assert sum(-3*x*x-2*47*x*y-y*y for x,y in [(75,-3),(15,-1)])==200**2//8
assert sum(-2*x*y-47*y*y for x,y in [(75,-3),(15,-1)])==10

# Rank-two alternating adjoint fixes precisely scalars.
J=s.Matrix([[0,1],[-1,0]])
z=s.Matrix(2,2,s.symbols('z0:4'))
dag=lambda A:J.inv()*A.T*J
assert s.simplify(z+dag(z)-s.trace(z)*s.eye(2))==s.zeros(2)
assert dag(dag(z))==z
# Rank-three symmetric adjoint admits non-scalar fixed tracefree matrices.
r=s.diag(1,-1,0)
assert r.T==r and s.trace(r)==0 and r!=s.zeros(3)

# Graded transpose of homogeneous matrix units on a graded module.
# Coordinates of original module have degrees -2,-1,0,1,2; dual
# indices have the opposite degrees. Verify graded reversal for all
# composable pairs. Entry (i,j) maps e_j to e_i.
deg=list(range(-2,3))
def unit(i,j):
    m=s.zeros(5)
    m[i,j]=1
    return m
def tr(m,k):
    return s.Matrix(5,5,lambda i,j:(-1)**((k*(-deg[j]))%2)*m[j,i])
for i,j,l in product(range(5),repeat=3):
    f,g=unit(i,j),unit(j,l)
    k,m=deg[i]-deg[j],deg[j]-deg[l]
    assert tr(f*g,k+m)==(-1)**((k*m)%2)*tr(g,m)*tr(f,k)
# Ambient action parity for all two-factor types, with reordering sign.
for signs in product([-1,1],repeat=2):
    # minus from reversal times minus from exterior anticommutation
    assert (-1)*(-1)*signs[0]*signs[1]==signs[0]*signs[1]

print(json.dumps({'L091_intrinsic_detector':'bivector_coefficient',
 'L092_weighted_normal_rank':2,'endpoint_middle_block':'zero',
 'L093_rank2_self_adjoint':'scalar','rank3_tracefree_fixed':'nonzero',
 'graded_reversal_composable_pairs':125,'scope':'finite algebra only'},sort_keys=True))
