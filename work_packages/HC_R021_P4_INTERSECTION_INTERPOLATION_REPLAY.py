"""Exact numerical prerequisites of the L112–L113 proof, not a numerical Jacobian."""
from fractions import Fraction as F
from itertools import combinations
import json

T,m,y,z,d=47,11480,1736,40,28
J=(y,z)
J1=(y-d,z)
J2=(y+d,z)
A=((m+y)//2,z//2)
A1=(A[0]+2*d,A[1])
A2=(A[0]-2*d,A[1])
cuts=[J1,J1,J2,J2]
def add(*xs):return tuple(map(sum,zip(*xs)))
def mul(k,x):return tuple(k*v for v in x)
def sub(a,*xs):return add(a,*[mul(-1,x) for x in xs])
def norm(x):
    a,b=x
    return a*a+T*a*b+b*b
def chi(x):return norm(x)**2
def signs(x):
    a,b=x
    vals=[(a+b*lo,a+b*hi) for lo,hi in [(F(0),F(1,46)),(F(46),F(47))]]
    return tuple(1 if min(t)>0 else -1 if max(t)<0 else 0 for t in vals)
def idx(x):
    v=signs(x)
    assert 0 not in v,(x,v)
    return 2*sum(a<0 for a in v)
def twists(x,k):
    return [sub(x,*[cuts[i] for i in I]) for I in combinations(range(4),k)]
L=sub(mul(4,J),A)
L1=sub(mul(4,J),A1)
L2=sub(mul(4,J),A2)
assert [L,L1,L2]==[(336,140),(280,140),(392,140)]
for U in (A,A1,A2):
    for k,q in enumerate([0,0,0,2,4]):
        assert all(idx(v)==q for v in twists(U,k)),(U,k)
    # No incoming to (-4,4), all outgoing d_r targets zero.
    for r in range(1,5):
        assert all(idx(v)!=5-r for v in twists(U,4-r)),(U,r)
for U in (L,L1,L2):
    for k,q in enumerate([0,2,4,4,4]):
        assert all(idx(v)==q for v in twists(U,k)),(U,k)
    assert all(idx(v)!=r-1 for r in range(1,5) for v in twists(U,r))
assert all(idx(v)==4 for k in range(5) for v in twists(mul(-1,A),k))
aux=(1320,50)
assert idx(aux)==0
loss=[]
for U in (L,L1,L2):
    G=add(U,aux)
    first=twists(G,1)
    assert all(idx(v) in (0,2) for v in first)
    assert all(idx(v)==2 for v in twists(G,2))
    assert all(idx(v)==4 for k in (3,4) for v in twists(G,k))
    loss.append(sum(chi(v) for v in first if idx(v)==0))
assert loss==[0,0,2*chi((4,150))]
h=chi(L)
bound=chi(aux)-max(loss)
assert h==5491411077376
assert bound==23487295384688
assert bound>4*h+1
# Scaling n preserves every strict inequality, and all RR numbers scale n^4.
P=norm(J)
S=2*y+T*z
N=24*P*P-8*d*d*(S*S+2*P)+24*d**4
assert N==945954547316736
rank=4*h
ker=N-rank
assert rank==21965644309504
assert ker==923988903007232
# ch2(P) cross coefficient and original exact auxiliary characteristic.
beta=F(m*m-5*m*S-7*P,2)+34*d*d
assert beta==-109656960
assert 7*m*m-30*m*y-10*m*T*z-7*(3*y*y+2*T*y*z+z*z)+204*d*d==0
q=F(10*m*z+7*(2*y*z+T*z*z),16)
assert q==380660
print(json.dumps(dict(scope="exact numerical prerequisites; continuum interpolation proof separate",
    koszul_signs="PASS",h_L=h,h_L1=chi(L1),h_L2=chi(L2),auxiliary_sections=chi(aux),
    maximum_restriction_kernel=max(loss),support_lower_bound=bound,support_gap_over_4h=bound-4*h,
    intersection_length=N,generic_residue_rank=rank,generic_residue_kernel=ker,
    beta=int(beta),auxiliary_q=int(q),generic_Q12="ZERO_BY_L112_PROOF",
    exceptional_Q12="NOT_EVALUATED",regular_full_second_support="NOT_ESTABLISHED"),sort_keys=True))
