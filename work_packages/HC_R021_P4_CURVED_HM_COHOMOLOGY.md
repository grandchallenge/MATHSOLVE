# HC-R021 L095 — Incoming cohomology of the Horrocks–Mumford middle vanishes

Status: Solve result subject to role-scoped review; not independently certified.
Parent: 428b9eac4d1c5774808fbb6169954a35c6533d9a. Date: 2026-12-14.

## Finite pushforward: an actual decomposition, not a K-class

Retain L094 and its three strict sign conditions: M-28C ample, M-30C mixed, M-32C antiample. Let R=f_*M(-15) on P^4, where (-15) is a projective-space twist. Finite flatness makes R a vector bundle. By the projection formula,
    H^i(P^4,R(t))=H^i(X,M+(2t-30)C).
The index theorem for nondegenerate line bundles on abelian varieties applies (the two distinct RM weights occur with multiplicity two). For t>=1 the line is ample, for t<=-1 antiample, and at t=0 its index is two. Thus the only intermediate cohomology in all twists is H²(R) of dimension n>0. Moreover H^0(R)=H^4(R)=0.

Prove the splitting
    R = (Omega²)^n direct sum O(-1)^m1 direct sum ... direct sum O(-4)^m4.
Use the exterior Euler sequences 0→Omega¹→O(-1)^5→O→0 and 0→Omega²→O(-2)^10→Omega¹→0. Applying Hom(-,R), the two successive connecting maps from Hom(Omega²,R) surject onto H²(R), because H¹(R(2))=H²(R(1))=0. The composed map sends a morphism to its induced map on the canonical generator of H²(Omega²), by the Euler two-extension. Choose i: (Omega²)^n→R inducing an isomorphism on H². By Serre duality R^*(-5) has the same pattern of intermediate cohomology; the same construction, then duality with K_P^4, gives p:R→(Omega²)^n inducing the inverse map on H². Here (Omega²)^*(-5)=Omega². The bundle Omega² on P^4 is simple (the standard slope-stability of exterior powers of the cotangent bundle on projective space, or the exterior Euler sequence), and its H² is one-dimensional. Hence p i is the identity, not just identity in cohomology. Bott cohomology shows Omega²(t) has no other intermediate cohomology in all twists. The complement of i thus has none and splits as lines by Horrocks' splitting criterion. H^0(R)=H^4(R)=0 forces their degrees to lie in [-4,-1]. This proves the actual bundle decomposition; no claim about the algebra/module structure of the decomposition.

For a line A D+B H, its Euler characteristic on the principally polarized fourfold is (A²+T A B+B²)^2. In particular n=chi(M-30C)>0. The multiplicities m_r are determined successively from H^0(R(t)) at t=1,2,3,4 by subtraction of n h^0(Omega²(t)) and the earlier line contributions (the four Omega² dimensions are 0,0,10,45). The rank check is 6n+sum m_r=deg f=(2C)^4. The replay checks this at the arithmetic fixture; the splitting proof does not rely on that fixture.

Since P=Sym⁴ G=f^*Sym⁴ Hm(-10) (projective-space twist -10), the projection formula now reduces H²(X,P M) to the direct sum of H²(Sym⁴ Hm(j)), j=1,2,3,4, with multiplicities m4,m3,m2,m1, and H²(Sym⁴ Hm tensor Omega²(5)) with multiplicity n. Only five fixed projective-space cohomology groups occur even when deg f is enormous.

## Evaluate ALL five groups by the smooth abelian surface of Hm

Choose a regular section of the classical Hm with smooth abelian surface zero scheme A in P^4 (the classical Horrocks–Mumford surface theorem). Denote its ideal I and normal bundle N=Hm|A. Then det N=O_A(5), K_A=O_A, and E_A=N(-1) is globally generated, since T_P^4(-1)|A→N(-1) is onto by the tangent sequence and the Euler sequence. det E_A=O_A(3).

For every j>=0 and integer t>3,
    H^i(A,Sym^j E_A(t))=0 for i>0.                         (*)
Indeed use the rank-two quotient projective bundle p:P(E_A)→A, with p_*O(j)=Sym^j E_A, higher direct images zero, and K_P(E_A)=O(-2) tensor p^*O_A(3). The line O(j+2) tensor p^*O_A(t-3) is ample: the globally generated E_A gives a closed relative embedding P(E_A) into A×P^N with O(1) pulled back from the second factor. Kodaira proves (*).

For each m>=1, multiplication by the fixed section gives an exact sequence
    0→Sym^(m-1) Hm→Sym^m Hm→I^m(5m)→0.
Locally this is the symmetric algebra of the quotient by a regular section: the two-generator regular-sequence ideal is of linear type, so its symmetric powers are its ordinary powers. The thickening O/I^m has filtration pieces I^j/I^(j+1)=Sym^j N^* (0<=j<m), since A is a regular embedding. For t>=1, twisting these pieces by 5m+t gives
    Sym^j E_A(5m+t-4j),
whose twist is at least m+t+4>3. By (*) all H¹ of the pieces vanish, hence H¹(O/I^m(5m+t))=0. Using the ideal sequence and H²(O(5m+t))=0 gives H²(I^m(5m+t))=0. The symmetric-power exact sequences, starting at m=0, now imply H²(Sym^m Hm(t))=0 for every m>=0,t>=1.

For the Omega²(5) tensor test, tensor those sequences by Omega²(5). The corresponding thickening filtration pieces are
    Omega²(3)|A tensor Sym^j E_A(5m+2-4j).
The sheaf Sym^j E_A(5m+2-4j) pushed forward to P^4 is 0-regular: in degrees 1 and 2 the required twisted vanishings are (*) with twists at least m+5 and m+4 respectively; degrees above two vanish by support dimension. Omega²(3) is a locally free 0-regular bundle by the Euler sequences/Bott. Its tensor product with a 0-regular sheaf is 0-regular by the standard regularity tensor lemma (or use its linear locally free resolution and the 0-regular vanishings). Thus H¹ of each displayed thickening piece vanishes. The ideal sequence tensored by Omega²(5m+5) gives H²(I^m tensor Omega²(5m+5))=0, since H²(Omega²(5m+5))=0. Induct from H²(Omega²(5))=0 through the symmetric-power sequences. In particular H²(Sym⁴ Hm tensor Omega²(5))=0.

Consequently for EVERY L094 object with the three sign conditions,
    H²(X,P M)=0,   H²(X,P M^-1)=0.
The second equality follows by Serre duality on X with trivial canonical bundle and P=P*. This is actual cohomology vanishing, not a positivity-of-Euler-characteristic inference. There is no need to enumerate enormous dimensions or construct a numerical Jacobian. L096 applies these equalities to the normal defect; the HM construction on this open arithmetic branch cannot supply the desired nonambient middle correction. The argument does not cover other twists outside the three sign conditions.

Classical inputs: Euler and Bott, simple Omega², Horrocks splitting, abelian index theorem, projective-bundle canonical formula, Kodaira, Serre duality, CM regularity, and the smooth abelian surface zero locus theorem cited in L094. See also Hulek–Kahn–Weintraub, The Geometry of Siegel Modular Varieties, Prop. V.1.1. Finite replay checks only arithmetic and twist bounds, not independent verification of these continuum arguments.
