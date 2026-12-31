# HC-R021 L107 — Exact Gaussian T1/T2 incompatibility on both controls

Status: internal Solve result, not independently certified.
Parent: 544e9ed9d35727d37a26b1691e109845eef34446. Date: 2026-12-14.
Scope: L103/L104 original Gaussian affine families and L105 asymmetric ones, with U=U_(0,t0)+U_(1,t1)+g, g∈G, allowing linear combinations of derivative symbols. All notation of L096 and L106. This evaluates the necessary full transfer system negatively; no residual primitive can restore a solution when T1/T2 are inconsistent.

## Actual evaluation of s theta

On Z, set r_i^(j)=D'_i x_i/x_i for derivative choice j=0,1, locally. Differences a_kl^(j)=r_l^(j)-r_k^(j) are global regular functions on the respective x-chart intersections, since all scalar defects agree. They are Cech 1-cocycles; their classes are the negatives of the common line Atiyah defects p_j restricted to Z (normalize the local operators on chart i by subtracting r_i, making their defect r_i-r_l). The surface derivative section ubar has boundary pair (p0,p1) in H¹(O_X)^2, up to ambient J sections. For the sign convention of L106 the product boundary of two sections with pairs p and v is
    delta_Z(ubar v)= -(p0 wedge v1 - p1 wedge v0).
Indeed in the total Cech-Koszul model delta+(-1)^q d_K, a total-degree-zero section with local lifts a0 satisfies delta a0 = d_K a1 with a1 in bidegree (Cech1,internal-1). Its boundary pair is [a1]. Choose the top (-2,2) component zero by ample H¹(J) and antiample H²(-J) as L104. Total product sign (-1)^(internal degree of first times Cech degree of second) contributes minus to the exterior Koszul pair; projection to the lowest term K_(2J) is delta_Z. This fixes the earlier common ± without changing any rank conclusions.

On Z the cross coefficient of the two Gaussian lifts is represented in Q tensor Q* by the matrix sum e_xj⊗xi^(j), with xi^(j) in ker x. In the 3 by 3 presentation its trace is xi^0_0+xi^1_1, and its induced determinant on the rank-two Q is xi^0_0 xi^1_1-xi^0_1 xi^1_0, because the matrix kills x and is a sum of two rank-one terms. The scalar trace is removed by the primitive projection, i.e. take the trace-free endomorphism of Q. The yy terms pair only with xx terms (zero for the Gaussian lifts), so the quadratic for their sum is
    s0|Z = (xi^0_0-xi^1_1)^2/4 + xi^0_1 xi^1_0.
This is tr(Phi²)/4 with Phi acting by the trace-free 2 by 2 matrix and its transpose, in the L106 normalization. Here
    xi^j_0=x1 x2 a_12^j, xi^j_1=-x0 x2 a_02^j,
    xi^j_2=x0 x1 a_01^j.
Divide by the denominator x0 x1 x2² in L106. The two squared terms yield (x1/x0)(a_12^0)^2 and (x0/x1)(a_02^1)^2. They represent zero classes: expand a_12=a_02-a_01; the first and last squares extend to respective double overlaps, and x1 a_01 is regular on U0 since D'x1-x1 r0 is regular and defect-free there. Thus the mixed product extends to U0∩U2. The second square is the exchanged-index proof. These arguments are identities of line-valued sections; A0=A1 makes x1/x0 scalar. The remaining cocycle is
    (1/2)a_12^0 a_02^1 - a_02^0 a_12^1.
Modulo double-overlap cochains its class is -(3/2) p0|Z wedge p1|Z: expand a_02=a_01+a_12 and use antisymmetry of degree-one cup products. The factor -2 in theta now gives +3.

This class is unchanged by every g in the actual generating subsystem G. On Z a lift of g is contraction by (0,x) of a global three-vector, hence each coefficient is a sum of x_l times global coefficients. Products of two such factors, and products with the Gaussian yy entries (normal derivatives times x_i), divided by x0 x1 x2² extend to double overlaps: the denominator loses at least one distinct index. For products with xi_i use
    x_l xi_i/(x0 x1 x2²) = ± x_l a_jk/(x_i x2),
with j,k complementary to i. If l=i or 2, cancel that denominator and split a_jk via the remaining chart index. Otherwise l is one of j,k, and x_l a_jk extends to the chart of the other index (D'x_l-x_l r_k or its negative), so the term extends to a double overlap. The primitive quadratic is a global polynomial of degree two in the wedge² W coefficients using its symplectic pairing and trace projection; these checks apply termwise. Thus on the entire affine family, EXACTLY
    s|Z theta = 3 (p0 wedge p1)|Z in H²(O_Z).               (G1)
No generic rank or approximate cup-product assumption. In particular L104 has p0=e1,p1=e3.

## Reduce and evaluate the full necessary transfer system

The actual middle curvature K=boundary(a_0)=xi_ord contraction At(P) is skew for the orthogonal form. Denote a=boundary(a_+)=xi_ord contraction c1(M), boundary(a_-)=-a. Here xi_ord is the common ordinary skew direction from the normal connecting identity L096, with the same normalization in all three terms. T1/T2 are linear in h,z1,z2. Transposing the equations shows (h,-z2^t,-z1^t) is also a solution whenever (h,z1,z2) is, since b=u^t, K^t=-K. Average to set z2=z,z1=-z^t. The necessary system is then
    K=u z^t-z b,   h=a+ell,   ell=bz,   s z=u h.            (G2)
In fact the last equation follows from the middle and endpoint equations by composing with u: naturality K u=-u a and b u=s yield s z=u(a+ell). Thus failure of the last plus the scalar trace rules out the actual middle equation.

Write z=z_v via L106, and let (v0,v1) be the surface boundary pair of v∈H⁰(Z,J). By L106 and the fixed product sign,
    ell=-p0 wedge v1+p1 wedge v0.
The endpoint scalar cup has the exact dual image p0∧Wbar+p1∧Wbar (L104). In particular when p0=e1,p1=e3, the two needed scalar values below are realizable separately and jointly by choices of v: the trace screen itself succeeds. However T1 imposes another relation. Under H²(rho), T1 is the actual surface equation
    3(p0 wedge p1)|Z v = ubar h|Z.
Pair with an arbitrary surface section w in H⁰(J) by Serre duality. Its two boundary components (w0,w1) range independently over Wbar; projection formula and the product-boundary sign give
    3 p0∧p1∧v0=h∧p0,     3 p0∧p1∧v1=h∧p1.
Equivalence holds, not just necessity: boundary-zero ambient sections pair to zero on both sides by the product formula, and all w are tested. Equivalently 3ell∧p_j=h∧p_j for j=0,1. If p0,p1 independent, this says
    a-2ell = h-3ell ∈ span(p0 wedge p1).                   (G3)

Independently the trace of the middle equation against At(P), by naturality on the maps u:M^-1→P and b:P→M, is
    xi_ord contraction ch2(P)=tr(At(P) K)=-2 c1(M) ell.
Use the Atiyah normalization ch2=tr(At²)/2; xi_ord is a total-degree-zero exterior derivation, so the trace identity has the displayed coefficient (common sign of xi_ord is immaterial). Write beta for the coefficient of D1 D2 in ch2(P), m=c1(M)/D. For the two RM skew directions, put nu_i=xi_ord,i contraction D_i, a nonzero pure within-block two-form in H²(O_X). Contraction of D_i² is zero because its antiholomorphic block has dimension two. Hence the two trace equations force
    ell_i= -beta/(2m) nu_i,   h_i=(m-beta/(2m)) nu_i,
using injectivity of wedge by M. Linear combinations obey the same formula. Combining with (G3) yields the ACTUAL incompatibility condition
    (m+beta/m) nu ∈ span(p0 wedge p1).                     (G4)
This evaluates the T1 restriction on the trace-prescribed scalar endpoints, not an assumption that the trace equations are sufficient. With (p0,p1)=(e1,e3), the line on the right is cross-block, disjoint from the two-plane of pure RM nu. Unless beta=-m², NO nonzero RM mixed combination can satisfy T1/T2. For arbitrary independent p0,p1 satisfying the joint endpoint screen, their span intersects each RM two-plane nontrivially (project each pure bivector to wedge²(Wbar/span(p0,p1))); thus it is the sum of one line in each block and the same disjointness holds. The residual primitive equations cannot fix an inconsistent necessary system. L108 evaluates beta and the scope of the complete section space. No independent certification.
