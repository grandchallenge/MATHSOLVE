# HC-R021 L093 — Rank-two symplectic cancellation of the intrinsic mixed defect

Status: internal Solve candidate, subject to exact-head adjudication; not independently certified.
Parent: 458426540b9ffef17a6409bfb8e717e33c6e5c9b. Date: 2026-12-14.
Scope: X abelian fourfold, smooth ample divisor Y, normal line L=K_Y, actual square root M of L, actual rank-two bundle F with det F=O. E=i_*(F M). No simplicity or split-presentation hypothesis. No exact-target bundle with both operators is asserted.

## 1. Shifted transpose and parity

Use D_X(E)=RHom_X(E,O_X)[1]. Divisor duality gives D_X(E)=i_*(J^* L) with J=F M. The determinant trivialization of F identifies J with J^* L by its alternating pairing into L. Thus D_X(E) is identified with E. Denote the induced graded transpose on self-Ext by tau.

Check parity on a locally free resolution in the Dolbeault DG model, without assuming E locally free on X. For unshifted duality the graded transpose of a homogeneous map f of degree k on a homogeneous dual element lambda is (-1)^(k deg lambda) lambda f, with Koszul signs for form coefficients. It reverses compositions with factor (-1)^(k l) in degrees k,l. The dual differential is minus the transpose of the original differential, so transpose commutes with the endomorphism differential. The dual connection differentiates the evaluation pairing. For an invariant vector t the contracted Atiyah class is the degree-one commutator of the total differential with the termwise (1,0) connection along t. Differentiating the pairing with respect to differential and connection gives
    tau(a_t(E)) = -a_t(D(E))
for the unshifted dual D: the dual connection has the opposite transpose connection matrix, including the derivative of the evaluation pairing. More explicitly, over the Dolbeault coefficient DG algebra with differential d_A, the two dual operators on lambda are d_A lambda-(-1)^deg(lambda) lambda D and partial_t lambda-lambda nabla_t. Their commutator is -(-1)^deg(lambda) lambda [D,nabla_t], since the scalar partial_t commutes with d_A in invariant coordinates. This is minus the graded transpose. Multiplication by a scalar Dolbeault form y instead transposes to multiplication by y, by graded linearity. This includes the internal derivative-of-differential part of the Atiyah representative. For shifted duality transport the resulting degree-two identity through [1]; the even-degree action commutes with shift.

For alpha=gamma+pi, gamma in H²(O_X) and pi invariant bivector, L007 expresses the bivector action as products of two odd a_t. Under transpose two minus signs from dual Atiyah classes cancel; graded reversal contributes a minus and reordering the two ambient degree-one classes contributes a minus by the exterior Hochschild algebra. Thus both the bivector action and the scalar degree-two action are preserved. Via the alternating identification,
    tau(ev_E(gamma+pi))=ev_E(gamma+pi).
No anticommutation of arbitrary Ext¹ classes is assumed. Ordinary scalar-vector actions have the opposite parity.

On intrinsic extensions,
    tau(i_* z)=i_*(z^dagger), z in Ext²_Y(J,J).
Indeed RHom_X(i_* -,O_X)[1] identifies naturally with i_* RHom_Y(-,L) by divisor duality, including morphisms and shifts. On a bundle the DG transpose of a Dolbeault degree-two form transposes its endomorphism coefficient; the alternating identification makes this the symplectic adjoint dagger. The shift comparison has even sign. This is compatibility on the image of i_*, not a splitting of the normal-edge triangle.

## 2. Cancellation

Let alpha=gamma+pi annihilate ch(E) by cohomological contraction. If p(ev_E(alpha))=0, L090 gives z in Ext²_Y(J,J) with i_* z=ev_E(alpha). No uniqueness required. Parity and intrinsic compatibility imply
    ev_E(alpha)=i_* ((z+z^dagger)/2).
For rank two with an alternating pairing, A^dagger=(tr A) I-A for every endomorphism. Hence (z+z^dagger)/2=(tr z)/2 I in H²(Y,End J), not merely numerical Chern data. The trace class belongs to H²(Y,O_Y), entirely restricted from H²(X,O_X) by ample restriction. Naturality of scalar multiplication and i_* identifies the averaged class with the action on E of this ambient scalar h. Since ev_E(alpha) is in the semiregularity kernel, so is ev_E(h). The H^(1,3) component of h contraction ch(E) is h wedge 2S, injective by Lefschetz (or L074's polarization calculation). Hence h=0 and ev_E(alpha)=0.

Conversely full vanishing implies normal vanishing. With L091,
    ev_E(alpha)=0  iff  v_pi contraction At(F)=0
for every scalar-adjusted bivector in the cohomological annihilator of ch(E).
The right side is equivalent to an actual global partial operator along v_pi, trace-normalized using det F=O. On the exact target ray with the six ordinary directions already lifted, the two actual RM partial operators are NECESSARY AND SUFFICIENT for rank20. There is no additional intrinsic quotient-probe equation in rank two. This is symmetry cancellation of any normal-zero intrinsic defect, not normal cancellation for the weighted family.

## 3. Controls and next construction

On E_+ the partial operators exist, so this recovers full own-ray cancellation, consistent with L074. On E3 all six own adjusted mixed directions have normal edge zero but six intrinsic quotient probes survive by L091: orthogonal rank-three self-adjoint endomorphisms include non-scalar symmetric trace-free matrices. The rank-two symplectic averaging does not transfer to Sym² or arbitrary rank. On E_w both excess directions already have nonzero independent normal edges by L092; intrinsic duality alone cannot cure them.

Focus construction on normalized rank two, the independent H³ correction, and TWO actual Hamiltonian operators. In the weighted curved monad the ambient split middle curvature survives endpoint transgression. A different middle geometry or monad must cancel it at the normal edge; thereafter intrinsic mixed Ext² vanishes automatically at first order. Prescribed q, exact-character paired-operator geometry, six ordinary lifts on that object, L021, Route G, all-orders and family coverage remain open.

Related external comparison (not a premise): rStation paper 50, "Rank-two weak secant bundles on abelian fourfolds", https://rstation.ai/problems/hodge_conjecture/papers/50, Section 3, uses the scalar square of the Atiyah class of a determinant-trivial rank-two ambient bundle. Here the argument concerns divisor-supported sheaves, shifted duality, and the intrinsic normal-edge kernel. No priority claim.
