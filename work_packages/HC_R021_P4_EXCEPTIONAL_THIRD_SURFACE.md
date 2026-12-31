# HC-R021 L115 — Third surface identifies exceptional quotient; full scalar action still zero

Status: internal Solve result, not independently certified.
Parent: 66c239b4081706d51187443c14f6480fc18d763a. Date: 2026-12-16.
Scope: L114 specialized first monad, L109 fixture and common integral scales. All full sections, including the surviving Q12. No claim about other exceptional monads.

## 1. Third determinant projection

On Z*=(y0=z0=0), x1=z0 p and x3=y0 p' vanish. In the L109 symplectic frame (a0,a1,a2,a3;b0,b1,b2,b3), both incoming columns belong to the alternate Lagrangian block
    W'_+ = span(a0,a2,b1,b3), W'_- = span(b0,b2,a1,a3).
These are actual sums of line summands. The monad restriction splits: Q is the quotient of W'_+ by the incoming rank-two bundle; Q* is the kernel of W'_-→C1 plus C2. Both locally free by regularity, with V|Z*=Q plus Q*. Since det W'_+=O and det incoming=C1^-1 tensor C2^-1, det Q=C1+C2=2C in additive notation. The determinant projection gives an actual sheaf map
    rho_*: P M → i_*(D_*|Z*), D_*=M-2C=A-2J.
Here i is the inclusion and D_* a line, not the principal polarization D. The trace line projects to zero.

By adjunction K_Z*=(J1+J2)|Z*=2J|Z*; the complement of D_* is 2J-D_*=4J-A=L. At the fixture D_*=(3136,-60), L=(336,140) in the (D,H) basis. For each U=D_*,L the Koszul restriction complex has:
    degree 0: U ample;
    degree -1: U-J1,U-J2 mixed index two;
    degree -2: U-J1-J2 antiample.
The sole total-degree-zero term is H0(X,U); incoming sources H1(U-J1-J2), H0(U-Ji) are zero. More precisely the d1 source to (0,0) is H0(U-Ji) and d2 source is H1(U-J1-J2). Hence restriction is an isomorphism H0(X,U)→H0(Z*,U|Z*). Thus H²(Z*,D_*) has dimension h0(X,L)=h by Serre duality. Every projected section of D_* lifts to X, so for every full u and hbar in H²(O_X), H²(rho_*)(u cup hbar)=0 by H²(X,D_*)=0. This evaluates the actual product.

## 2. The third surface sees ALL of Q12

The alternate bottom row matrix on Z*, ordered (b0,b2,a1,a3), is
    [[x0, alpha z1, -y1, 0],
     [gamma y1, x2, 0, -z1]].
Surjectivity follows from regularity. The two-term complex W'_-→C1 plus C2, degrees 0,1, represents Q*. Its graded exterior square twisted by M has degrees 0,1,2:
    wedge² W'_- M,
    W'_- tensor (C1 plus C2) M,
    Sym²(C1 plus C2) M.
It represents D_*|Z* and is a quotient chain projection of the restricted ambient graded exterior-square monad. Every line term in degrees 0,1,2 and its subtractions by J1,J2,J1+J2 is ample (replay). Thus the restricted terms have no higher cohomology, and H²(Z*,D_*) is the outgoing global-section cokernel. The chain projection is identity on endpoint squares followed by restriction; its H² map is H²(rho_*). The trace summand projects to zero.

In this cokernel mixed endpoint sections alone span the target. Quotient provisionally by all mixed sections and examine each diagonal independently. The first diagonal line M+2C1 has row entries x0,alpha z1,-y1 with classes A+2d,A-d,J1. The second M+2C2 has entries gamma y1,x2,-z1 of classes A+d,A-2d,J2. Neither triple has a common zero, since each row is nonvanishing by regularity. The unit-ideal Koszul complex of each triple resolves its target. Pairwise-subtracted lines are A,M,M+3d for the first and A,M,M-3d for the second. Each and all its restriction Koszul twists are ample. The triple-subtracted line is 2R+d or 2R-d; the line and both single-cut subtractions are ample, the double-cut subtraction mixed index two. Thus pair terms have H1 zero and triple term H² zero on Z* (no total-degree-two contribution in its restriction spectral sequence). The two short exact sequences of the three-section Koszul complex prove surjectivity of the diagonal outgoing global-section maps modulo mixed sections.

Hence H²(Z*,D_*) is represented entirely by mixed endpoint sections. Those lift from X since L12 and its restriction Koszul twists are ample. In the ambient outgoing cokernel they have zero projection to the two L110 diagonal surface channels, so belong to Q12. Therefore H²(rho_*)|Q12 surjects onto H²(Z*,D_*). By L114 and section 1 both dimensions equal h, so it is an isomorphism. Together with L110 this gives an actual isomorphism
    H²(P M) → H²(Z1,J1) plus H²(Z2,J2) plus H²(Z*,D_*).
This is an isomorphism of cohomology, not a claimed splitting of P or the sheaf maps.

## 3. Full scalar action and disposition

For every u in H0(X,P M) and hbar in H²(O_X), the first two projected products vanish by L110 and the third by section 1. The three-projection isomorphism proves u cup hbar=0 in H²(X,P M) for ALL full sections of L114. The large nonzero Q12 supplies no scalar endpoint value. Unlike L112, the reason is not exhaustion of Q12 but its identification with a third surface whose projected sections all extend from ambient line sections.

The exact auxiliary characteristic and beta=-109656960 are unchanged. The L096/L098 trace test therefore excludes both independent mixed normal cancellations on any smooth regular second support, if one exists. Conditional actual rank >=22, not necessarily exactly 22; regular second support and six ordinary lifts for arbitrary full sections are not established. Only this deliberately aligned exceptional branch is closed, not every rank-drop choice of x. No prescribed q, rank20, new Hodge case or independent certification.

## Next constructive constraint

To use the achieved nonzero exceptional Q12, prevent ambient lifting in the third projection, or obtain a residual map not accounted for by ambient-lifting surfaces. In L114 the relevant target and complementary lines are D_*=A-2J and L=4J-A, and cuts J1,J2. Change their index regime so both complementary lines have nonambient surface sections, and evaluate the actual product boundary; this requires fresh characteristic, regularity and acyclicity checks. Alternatively engineer exceptional point relations not arising from aligned cuts. First obtain actual nonzero joint scalar transmission, then T1/T2 and residual primitives. Rank20, prescribed q, L021/Route G and all orders remain open.
