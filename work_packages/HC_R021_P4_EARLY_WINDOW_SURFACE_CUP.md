# HC-R021 L102 — Earlier mixed window: exact scalar cup on a complete-intersection surface

Status: internal Solve result subject to logical review; not independently certified.
Parent: 84e84f7f9c7eeb2118617413f7d44116adbfe38b. Date: 2026-12-14.
Scope: the charge-two monad of L099, but different numerical branch. Actual cohomology and endpoint map, not an assertion of regular Clifford sections or rank20 on this branch.

## Earlier-window arithmetic and actual first monad

Use the same C=xD+yH, S=kD, M=(k/2)D, T>=47, 0<a<b, ab=1, H=aD1+bD2, and the regular polynomial-shift monad on P^4 of L099. The exact auxiliary secant equation remains
    k²=16(3x²+2Txy+y²),  q=2xy+Ty².
There is a rational open branch with M-C ample, M-2C,M-3C,M-4C mixed, M-5C antiample. Indeed in real weights r1=x+ay, r2=x+by put r2/r1=5/2. The L099 conic gives (m/r1)²=4[2(r2/r1)+(b-a(r2/r1)²)/(b-a)], where m=k/2. Since b-a>45 and 0<a<1, this is strictly between 23 and 24. Thus 4<m/r1<5 and 1<m/r2<2. Positive x,y exist at this ratio and q>0. The rational conic has its known smooth rational point and rational points dense; clear denominators, scale and preserve strict inequalities. At T=47 a witness is
    (x,y,k,q)=(2184,71,21500,547055).
It is obtained from l=y+d x with d=17/7 and k=4l. These are exact arithmetic parameters, not explicit equations for a numerical Jacobian.

Choose y0,y1 general sections of C with smooth common surface Z (after global generation/very ampleness by scaling). Choose three further sections x0,x1,x2 of C with no common zero on Z by the dimension-two evaluation incidence. Then f:X→P^4 is finite flat and Z=f^-1(Pi), Pi=(y0=y1=0) is the coordinate P^2. This is an actual regular first monad. The prior product generating subsystem using M-2C cannot be used: that line has index two, hence no sections.

## The actual projection onto a surface line

On Z the charge-two monad of L099 splits into the two complexes
    (C^-1)^2 --F(x)--> O_Z^4,  and  O_Z^4 --F(x)^t J4--> C^2,
where J4 reverses coordinates and one harmless sign may be absorbed in a symplectic frame. The first has rank-two quotient Q, the second has kernel Q*, by regularity and symplectic pairing. Thus V|Z=Q direct_sum Q*, det Q=C², and
    P|Z = C² direct_sum End0(Q) direct_sum C^-2
as an actual bundle, with additive tensor notation for powers of the line C. In this display C² and C^-2 mean line powers, not two copies of C. The primitive exterior-square projector removes the trace line in the middle. Projection onto det Q* after restriction defines a sheaf map
    rho:P M → j_* L_Z,       L_Z=(M-2C)|Z, j:Z→X.

We prove H²(rho) is an isomorphism for the specified earlier-window branch. Use the graded exterior square of the first monad (L099), with degrees p=-2..2 and ranks 3,16,32,16,3, twist M+pC at p. In the hypercohomology E1 page, q=0 is the only row for p>=-1; at p=-2 there is only q=2. Hence the sole total-degree-two term is p=2,q=0. The possible incoming differential other than d1 would have source (p,q)=(2-r,r-1), r>=2, all zero (in particular p=-1,q=2 and p=-2,q=3). There are no outgoing differentials. The trace summand O(M) has H²=0. Therefore
    H²(P M)=coker[H⁰(M+C)^16 → H⁰(M+2C)^3].
The actual map is contraction by the outgoing two rows, with symmetric endpoint square in degree two.

On Z, wedge² of the complex O_Z^4→C^2 representing Q* has terms O_Z^6, C^8, (C²)^3 in degrees 0,1,2, all twisted by M. It represents L_Z. All three terms have no higher cohomology on Z: the Koszul restriction resolution of (M+pC)|Z has line terms M+(p-2)C,M+(p-1)C,M+pC in degrees -2,-1,0. For p>=1 all are ample; for p=0 only the first has q=2, which contributes total degree zero. For p=1,2 restriction of ambient sections is surjective, and its kernel consists precisely of y0,y1 times sections of M+(p-1)C. Thus
    H²(L_Z)=coker[H⁰(Z,M+C)^8 → H⁰(Z,M+2C)^3].
The map H²(rho) is induced by actual restriction and projection of the exterior-square complex onto the wedge² of the second summand. At p=2 it is the identity on endpoint squares followed by restriction, so it is surjective.

For injectivity, lift any outgoing preimage on Z by surjectivity in degree one, subtract its actual outgoing differential on X, and reduce to an element of the kernel of restriction in degree two. That kernel is killed in the ambient cokernel: with endpoint basis e1,e2, the y-block rows of the outgoing map give pairs (y0,0),(y1,y0),(0,y1),(0,0), up to reversal/sign. Their products by e1,e2 span every y0,y1 times e1²,e1 e2,e2², with coefficients in H⁰(M+C): four products are immediate, the remaining two follow by subtracting the known terms from (y1 e1+y0 e2)e1 and (y1 e1+y0 e2)e2. The finite replay checks all six spans exactly. Hence H²(rho) is an isomorphism. No assertion of a splitting of P on X is needed.

## Endpoint action reduced to actual multiplication on Z

For every u in H⁰(X,P M), set ubar=rho(u) in H⁰(Z,L_Z). Naturality and the proved isomorphism identify the full scalar cup with
    H²(O_X) → H²(L_Z), h ↦ h|Z cup ubar.
Since K_Z=2C|Z by adjunction, its Serre-dual endpoint image in H²(O_X) (via fixed volume forms and wedge pairing) is exactly
    delta_Z(ubar · H⁰(Z,(4C-M)|Z)),
where delta_Z:H⁰(K_Z)→H²(O_X) is the two-step boundary of
    0→O_X→C⊕C→2C→j_*K_Z→0.
This boundary is the trace/Gysin of the regular embedding, Serre-dual to H²(O_X)→H²(O_Z), by Koszul duality. It is onto by ample cohomology, but surjectivity on the indicated PRODUCT subspace is not automatic. The surface line groups themselves are
    H⁰(L_Z)=ker[H²(M-4C)→H²(M-3C)^2],
    H²(L_Z)=coker[H²(M-3C)^2→H²(M-2C)],
from the actual y0,y1 Koszul resolution, all three lines of index two. These are smaller, explicit maps; no generic rank of those maps is asserted. The two pure RM directions must both be in the product-boundary image for an actual ubar arising from an actual global u.

The exact rational universal matrices additionally give h²(P0 tensor Omega²(2))=1 (outgoing rank 134 of 135; the sole potential incoming higher differential vanishes by Bott as above). They give h⁰(P0)=0 and h⁰(P0(1))=4. The latter follows from degree-zero cycles modulo degree-minus-one boundaries, subtracting the five trace sections. Consequently the natural product subsystem H⁰(P0(1)) times H⁰(M-C) cannot even provide a nowhere-zero u on this earlier-window branch: write any such u using four scalar sections of the same ample M-C. Their common zero scheme is nonempty, since a nowhere-zero section of (M-C)^4 as a direct sum of four lines would force its nonzero top Chern class to vanish. At u=0 the quadratic support s has vanishing derivative. This requires full sections outside that subsystem, not further product sampling. Existence of a regular Clifford section on this branch, its ordinary lifts and joint cup action are open. L103 constructs a different weighted charge-one positive endpoint control.

No prescribed-q, rank20, all-orders or independent certification claim. Classical inputs: regular symplectic monads, exterior Koszul powers, finite flatness, ample restriction, Serre/Koszul duality. Exact finite ranks in replay do not certify the continuum argument.
