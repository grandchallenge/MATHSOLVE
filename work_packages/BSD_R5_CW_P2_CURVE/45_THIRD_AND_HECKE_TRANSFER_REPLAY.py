"""Exact arithmetic controls of CURVE-152--154. No modular cup-bit oracle."""
import contextlib
import io
import runpy
from pathlib import Path
from math import prod

# Reuse the exact protected arithmetic implementation; its small controls are also run.
with contextlib.redirect_stdout(io.StringIO()):
    D=runpy.run_path(str(Path(__file__).with_name("44_SOURCE_UNIT_TRANSFER_REPLAY.py")))
add,mul,theta,velu,prime,sl=(D[k] for k in ("add","mul","theta","velu","prime","sl"))

def subgroup(P,n,E,p):
    H=[mul(i,P,E[0],p) for i in range(n)]
    assert len(set(H))==n and mul(n,P,E[0],p) is None
    return H

def project(P,H,E,p):
    if P in H:
        return None
    return velu(P,H,*E,p)[0]

def diamond(P,H,K,E,p):
    """Two normalized Vélu quotients, in both orders."""
    assert set(H).intersection(K)=={None}
    r,a,b=velu(P,H,*E,p)
    EH=(a,b)
    kh=[project(T,H,E,p) for T in K]
    assert len(set(kh))==len(K)
    w,c,d=velu(r,kh,*EH,p)
    s,a2,b2=velu(P,K,*E,p)
    EK=(a2,b2)
    hk=[project(T,K,E,p) for T in H]
    assert len(set(hk))==len(H)
    w2,c2,d2=velu(s,hk,*EK,p)
    assert (w,c,d)==(w2,c2,d2)
    return r,EH,s,EK,w,(c,d)

for N,A,c,d,p,Q,T in [
    (431,11,133,397,606847,(75527,392357),(84258,14988)),
    (1439,19,77,229,12248767,(11427009,7418330),(10644933,6368006)),
]:
    E=(-1,0);m=32
    assert prime(p) and p%4==3
    Qm=mul(A,Q,E[0],p);Qa=mul(m,Q,E[0],p)
    Hm=subgroup(Qm,m,E,p);Ha=subgroup(Qa,A,E,p);Hn=subgroup(T,N,E,p)
    # Norm of the first theta ratio along the full cyclic m-fiber.
    r,Em,s,Ea,w,Ema=diamond(T,Hm,Ha,E,p)
    left=prod(theta(c,project(add(T,V,E[0],p),Ha,E,p),*Ea,p)*
              pow(theta(c,add(T,V,E[0],p),*E,p),-1,p)%p for V in Hm)%p
    right=theta(c,w,*Ema,p)*pow(theta(c,r,*Em,p),-1,p)%p
    assert left==right
    # Norm of the surviving second theta numerator along the full A-fiber.
    r,Ea,s,En,w,Ean=diamond(Qm,Ha,Hn,E,p)
    left2=prod(theta(d,project(add(Qm,V,E[0],p),Hn,E,p),*En,p) for V in Ha)%p
    right2=theta(d,w,*Ean,p)
    assert left2==right2
    print("PASS exact commuting normalized isogenies and two full-fiber norms",N,left,left2)
    previous=sl(m)*A*(A*A-1)*(N+1)//2
    flat=sl(m)//m*(A*A-1)*(N+1)//2
    assert previous==m*A*flat
    assert flat=={431:19906560,1439:199065600}[N]
    print("PASS actual flat sheet count",N,previous,flat,"factor",m*A)

m=32
S={x%m for i in range(4) for x in (pow(5,i,m),-pow(5,i,m))}
assert len(S)==8
# Formal transfer-sum control. For sign-paired determinants A=-1 works,
# but A=11 or 19 does not allow deletion of both I terms.
for A in (97,31,11,19):
    shift={A*x%m for x in S}
    diff=S.symmetric_difference(shift)
    assert (not diff)==(A%m in (1,m-1))
    if diff:
        k=min(diff)
        assert (int(k in S)+int(k in shift))%2==1
    else:
        assert all(sum((int(x==k)+int(A*x%m==k)) for x in S)%2==0 for k in range(m))
    print("PASS determinant shift",A,sorted(diff))
print("CERTIFICATE_COMPLETE")
