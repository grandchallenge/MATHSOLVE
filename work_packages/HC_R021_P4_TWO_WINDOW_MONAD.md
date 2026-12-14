# HC-R021 L099 — Charge-two symplectic monad: actual two-window candidate

Status: Solve result subject to role-scoped review; not independently certified.
Parent: 428b9eac4d1c5774808fbb6169954a35c6533d9a. Date: 2026-12-14.

This constructs a non-line middle on the exact auxiliary character, with two mixed-index windows (rather than one), and a smooth rank-two spinor for a generating family. It is a targeted change of geometry after L098, not a claimed successful scalar action or normal cancellation.

## An explicit regular symplectic monad

On P^4 use coordinates (x0,x1,x2,y0,y1), and put y2=0. For a triple a=(a0,a1,a2) write
    F(a) = [[a0,0],[a1,a0],[a2,a1],[0,a2]].
On W=C^4 plus C^4 use the symplectic matrix with off-diagonal blocks J4 and -J4, where J4 reverses four coordinates. The eight-by-two matrix U=(F(x);F(y)) has U^t J U=0, since F(x)^t J4 F(y) has entries depending only on the sum of column indices (convolution) and is symmetric. At every projective point at least one triple is nonzero; its two shifted polynomial columns are independent by the integral-domain property of multiplication of polynomials. Thus U has rank two everywhere and the symplectic transpose has rank two everywhere. The monad
    O(-1)^2 --U--> O^8 --U^t J--> O(1)^2
has genuine symplectic rank-four cohomology V0, c2(V0)=2h².

Let f:X→P^4 be the finite morphism from five generating sections of C=xD+yH ample, after scaling. Pull back the monad, so c2(V)=2C². The bundle P0=primitive wedge² V0 and P=f^*P0 satisfy ch2(P)=-4C². For the kernel of the two-row outgoing map on X, contraction of constant four-vectors by its two independent covectors gives fiberwise all exterior two-vectors of the kernel after twist 2C (choose two complement vectors dual to the rows). Projection onto wedge² V, then onto its primitive summand, gives global generation of P(2C). Thus M-2C ample and globally generated suffices for smooth spinor supports, as in L094 and L097. The product subsystem again provides the six ordinary lifts.

Its exact-character equation is
    k²=16(3x²+2Txy+y²),   q=2xy+Ty².
With x=1 and k=4l, the conic l²=3+2Ty+y² has a smooth rational point (x,y,l)=(0,1,1) in projective coordinates. Hence rational points are dense on its real positive branch. Let r1,r2 be the two positive weights of C, r2>r1. On the conic with M=mD, one has
    (m/r1)^2 = 4[2t+(b-a t²)/(b-a)],  t=r2/r1.
For T>=47 and t=4/3 this lies strictly between 9 and 16, and m>2r2. Therefore the strict sign pattern M-2C ample, M-3C mixed, M-4C antiample is achievable. More importantly for t=7/4 the squared ratio lies strictly between 16 and 25; m>2r2, m<3r2, m>4r1. Thus both M-3C and M-4C are mixed, M-2C ample, M-5C antiample. These bounds follow directly from 0<a<1, b=T-a and the exact ratio expression; the rational approximations preserve the strict inequalities. The positive y and hence q persist; scaling clears denominators and gives global generation of C and M-2C.

Exact T=47 fixtures use l=y+d, x=1, y=(d²-3)/(2T-2d). For d=19/10 the integral witness after clearing denominators is (x,y,k,q)=(9020,61,68796,1275327) with the single mixed twist -3. For d=21/10 it is (8980,141,75996,3466767) with the two mixed twists -3,-4. Common scaling may be used for global generation. These are arithmetic fixtures, not numerical equations for a particular Jacobian.

## Single-window charge-two check

On the single-window branch R=f_*M has, by L095, decomposition into Omega²(3) copies and lines O(j), -1<=j<=2. The actual incoming groups can be evaluated on P^4. The graded exterior square of the regular monad has ranks 3,16,32,16,3 in degrees -2..2; the trace summand is O. For line twists j=-1,0,1,2, all terms are acyclic in positive cohomology, so the outgoing global-section multiplication in degree 1→2 computes H². The exact rational replay gives dimensions 1,0,0,0 respectively. For Omega²(3) tensor this complex, the twists of Omega² range from 1 to 5; Bott gives acyclicity in positive degrees. The global-section dimensions at degrees 0,1,2 are 320,720,378, and exact ranks of the two maps are 310,378. Hence H²(P0 tensor Omega²(3))=0 and H^0(P0 tensor Omega²(3))=0 (the ten-dimensional kernel is the trace summand). The multiplicity of O(-1) in R is h⁴(M-4C)>0, by taking H⁴ of R(-4). Thus incoming H² is nonzero even in the single-window branch. Nevertheless L098 applies to R and proves the endpoint cup vanishes for every section. For the ordinary-lifting subsystem rank=22. This calculation is over Q for a universal matrix on P^4; it does not sample the huge matrices on X.

## Two-window frontier

In the two-window branch R=f_*M has genuine H² in two distinct twists, -3 and -4, both of positive dimension by the abelian index theorem. It is not a direct sum of lines and the single-window Ext² screen no longer applies. The actual module multiplication between these two degrees by the five sections of C must be retained. The new candidate has exact auxiliary character and the full section space of P M generates (the product subsystem suffices for generation). General sections have smooth supports, but the product subsystem factors through ample scalar line bundles and therefore fails the endpoint cup by L098. To seek success we must use actual sections outside that subsystem and check all six ordinary lifts for them separately; no lifting assertion for arbitrary sections is made.

Next bounded mathematical target:
    H²(O_X) → Ext²(R,R) → H²(P0 tensor R)
where the last map applies the pushed-forward scalar action tensored with P0 to a section of P0 tensor R. Compute this map for the two pure RM classes on actual full sections using the two-degree intermediate cohomology module and its multiplication, not an arbitrary abstract R or the dimension of Ext². If the resulting endpoint image contains the required two-plane, test (T1)-(T2) of L096 and then the residual primitive equations. This two-window geometry is a legitimate new search space, not a successful rank20 witness; nonzero incoming group and nonzero self-Ext² are NOT claimed on the two-window branch without calculation. The fixed q, L021, Route G, all-orders transport, family coverage and certification remain open.
