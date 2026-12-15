# HC-R021 L104 — Rank-five endpoint cup, smooth support, ordinary lifts and character

Status: internal Solve positive control subject to logical review; not independently certified.
Parent: 84e84f7f9c7eeb2118617413f7d44116adbfe38b. Date: 2026-12-14.
Scope: actual weighted charge-one monad and Gaussian sections of L103. Resolves joint endpoint transmission L098 on a different characteristic ray, not full mixed normal obstructions.

## 1. Exact surface product boundary and scalar cup

The Koszul sequence 0→-J→O_X²→J→j_*J|Z→0 gives a surjective boundary d:H⁰(Z,J|Z)→Wbar², Wbar=H¹(O_X), since antiample H¹,H² and ample H¹ vanish. Normal derivatives n0(t),n1(t) have boundary pairs (t contraction c1(J),0),(0,t contraction c1(J)), up to signs, by differentiating the frame changes of y_j. For sections a,b with pairs p=(p0,p1), q=(q0,q1), the two-step canonical boundary delta:H⁰(Z,2J|Z)→H²(O_X) satisfies
    delta(a b) = ±(p0 wedge q1 - p1 wedge q0).
Choose closed Cech representatives of the two boundary pairs; in the Koszul complex twisted by J their images under the Koszul differential are exact in Cech degree one because H¹(J)=0. Thus lift each section to a total-degree-zero cocycle with degree(-2,2) component zero, adjusting by a global section of J (the kernel of d is precisely restrictions of H⁰(J)). In the multiplicative Cech-Koszul total complex the top (-2,2) component of the product is precisely the exterior Koszul wedge of the two degree(-1,1) components, with the common totalization sign. The two terms above are ordinary cup products in H*(O_X), with the relative minus from exterior Koszul generators. This proves the formula for all sections.

Choose t1 in plane 1 and t2 in plane 2 so the two normal derivatives have boundary pairs (e1,0),(0,e3), with e1,...,e4 the fixed RM anti-holomorphic basis. This is possible by nondegeneracy of J on each plane. Set U0=U_{0,t1}+U_{1,t2} using L103. Then rho(U0) has pair (e1,e3). The duality formula L102 applied to H²(rho) in L103 identifies the dual endpoint cup image EXACTLY as
    e1 wedge Wbar + e3 wedge Wbar,
of dimension 5 (intersection dimension 1). Indeed K_Z-J=J and its two boundary components range independently over Wbar; the product formula computes the whole image. This contains BOTH pure RM wedge directions e1 wedge e2 and e3 wedge e4. Scalar cup rank is exactly five; its kernel under the wedge pairing is span(e1 wedge e3).

## 2. Actual smooth rank-two support

Use the generating subsystem G from contraction b_first on wedge³ W, projection onto P and twist M-C. Its domain has line classes J,A,2A-J,3A-2J (according to number of W_x vectors), all ample and globally generated after scaling. The map is fiberwise onto: wedge a vector with b-value one with any two-vector in ker b, then contract. Every section in G is a sum factoring through ample scalar lines, so its scalar cup vanishes by L098. Consequently EVERY U in U0+G has the same rank-five scalar cup and dual image. Evaluation from this affine family at each point is onto P M. As in L072, the zero-value incidence has codimension five > dim X=4; nonzero isotropic values form a smooth hypersurface in each fiber. Generic smoothness of the projection of this smooth incidence gives smooth quadratic divisors Y=(q_P(U)=0) for general U, with U nowhere zero. They are nonempty and connected by ampleness and restriction. L073/L076 give actual normalized rank-two F on Y and supported E with half-normal twist. No inference of full mixed normal vanishing.

## 3. Six ordinary first-order lifts

The six block-symmetric ordinary directions of L007 preserve D,H and are tangent to the marked polarized RM deformation domain: the complex structure varies within the two real-quadratic eigenspaces, with symmetric period variation in each. For each direction choose a local analytic one-parameter family with that tangent, preserving the RM action and integral alternating polarization forms. The lines A,J,C,R,M,B extend (relative Picard locally smooth, or the line obstruction formula L019, with the same tensor identities); the ample scalar sections defining x,y and G lift by H¹=0. Extend invariant t_i within its relative eigenplane. Contraction of the fixed alternating forms representing c1(J),c1(A) with t_i has ratio lambda_i on that plane, throughout the family. Hence the relative line Atiyah-contraction cocycle classes obey the same proportionality on every fiber. On a small Stein disk, relative H¹(O) is locally free by smooth abelian base change, so their difference is zero in H¹ of the total space (Leray and Stein vanishing). Choose relative local holomorphic differential operators with proportional gluing defects as in L103. The identities there are identities of local holomorphic line-valued sections and contractions, hence produce relative Gaussian sections.

Special-fiber operators may differ from the original choices. Any two choices satisfying proportional gluing differ by local scalar corrections a_alpha,b_alpha with b_alpha-lambda a_alpha globally defined, hence constant. The xi correction vanishes by i_x eta=0; the yy correction is that constant times y_j eta, a section in G (contraction of three W_y vectors with scalar section y_j of J). Lift the original G perturbation adjusted by this difference. The relative Clifford resolution has flat cokernel over the dual numbers by injectivity of the special-fiber map, reducing to the original E. This proves all six ordinary relations for these regular controls, not arbitrary full sections of L102.

## 4. Character and exact numerical boundary

The monad gives ch2(V)=3R²-C²=(A²+J²)/2-2AJ. Thus the rank-two supported spinor has
    ch(E)=2S+S³/48+(S/2)[(A²+J²)/2-2AJ],
by the actual two-term resolution and S=4A. With A=xD and J=yD+zH, the desired exact secant equation is equivalent to
    3v²+2T v z+z²=5x²,   q=-z(2v+Tz)/4,  v=y-2x.
For the uniform control A=8T D, J=6T D+2H before common scaling, k=32T and the H³ coefficient corresponds to q=9T>0, but the D³ coefficient is -160T³+(32/3)T, nonzero. This is a genuine independent negative H³ correction, not the prescribed secant character.

This ansatz cannot be tuned to exact secant character when T is odd (including T=47). Clear denominators and take primitive integers (x,v,z). Modulo 8, for odd T, if v,z are both odd the left side is 2 or 6; if v odd,z even it is 3; if v even,z odd it is 1; if both even it is 0 or 4. Thus x odd gives impossible right side 5; x even forces v,z even, contradicting primitivity. This excludes rational exact-character solutions in this ansatz at odd T, not all Gaussian sections or weighted monads. No assertion at even T or prescribed q.

Next carry the actual two-direction Gaussian mechanism into exact-character geometry, then solve T1/T2 and residual primitive equations. Rank-five endpoint transmission is necessary evidence, not full normal cancellation. No rank20, higher-order transport, Hodge or independent certification claim.
