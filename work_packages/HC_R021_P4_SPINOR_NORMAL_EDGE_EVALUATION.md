# HC-R021 L091 — Actual normal edge and intrinsic probes of the unweighted spinors

Status: Solve result subject to role-scoped review; not independently certified.
Parent: 458426540b9ffef17a6409bfb8e717e33c6e5c9b. Date: 2026-12-14.
Scope: actual smooth supports of L072–L079. No target rank20 object.

## Mixed normal edge

For any locally free F on the smooth divisor, J=F M, M²=L=O_Y(S)=K_Y, E=i_*J, and scalar-adjusted invariant bivector alpha=gamma+pi, the normal edge of ev_E(alpha) is, up to the common obstruction sign,
    p(ev_E(alpha)) = v_pi contraction At(F) in H¹(Y,End F tensor L).
Use the normalization of L007/L016; a different common nonzero bivector normalization multiplies both sides. The scalar gamma has zero normal edge.

Use the first-order twisted-category obstruction of L016. On sufficiently small affine or Stein charts the local Ext² of the divisor bundle vanishes (its local resolution has length one), so choose local flat module lifts in the deformed rings. No global lift is assumed. The local-to-global obstruction cocycle consists of overlap differences in local Ext¹ and a triple-overlap defect in local Ext⁰; a scalar gerbe modifies only the latter. For a regular divisor, the sheaf Ext¹ is End J tensor L. Its identification sends a first-order extension to the map induced by multiplication by the defining equation from quotient to submodule, by the local resolution with differential s I. Thus the obstruction's (1,1) edge is the overlap-difference class under this identification, as in L090. Equivalently local degree-one null-cochains of the obstruction differ by degree-one cocycles, whose sheaf Ext¹ images give the edge. It measures matching the affine normal operators T_s, not the triple-overlap gluing defect.

For each local lift L016 gives [T_s,f]=v_s(f) I and T_(g s)=g T_s+v_s(g) I/2. A local frame of M corresponding to s changes by g^(-1/2) when s changes to g s. Acting by g v_s on a coefficient in the new frame contributes v_s(g)/2 on the old coefficient. Hence stripping off M turns the affine rule into homogeneous descent for a partial operator on F. Local choices of such operators differ by zero-order endomorphisms valued in L; their overlap obstruction is exactly the contraction of the Atiyah extension of F. This gives the formula even when the full mixed class does not vanish. Frame square roots belong to the given actual M. No sufficiency for full annihilation follows.

The normalized spinor F of L073 has actual partial operators along every invariant pi by L072. Symmetric powers inherit them by Leibniz. Thus p(ev_E(alpha))=0 for every scalar-adjusted pi for both E_+ and E3. The six own adjusted bivectors of E3 have independent nonzero full actions by L079. ALL six defects are in A=ker p and the L090 injection into (B/p(U))* has rank six (use the own-ray radical of dimension sixteen in L089 rather than the target eight). E_+ has no defect for its own ray.

## Evaluate six independent intrinsic probes on E3

The actual detector of L079 gives a linear recipe, not just dimension counting. Use its four-term complex K and finite f:X→P⁴, R0=f_*O_X. For each linear functional ell on H²(O_X), choose a sheaf map psi:R0→Omega²_P⁴ with H²(psi)=ell under a fixed generator of H²(Omega²)=C. Existence for all ell follows from the Euler-sequence surjection and Serre pairing in L079 (the proof gives surjectivity of the map on functionals, not only separation of each nonzero vector).

The internal-degree filtration gives F^0 of Ext²(E3,E3), the classes represented by cocycles of nonnegative internal degree. On its degree-zero associated graded, apply the spectral-sequence map given by psi, then the SO(5)-invariant projection (complete reducibility). In the target no incoming differential can hit an invariant vector at (0,2), by L079: the first two sources vanish and the third has no invariant constituent. Therefore the invariant part of E_infinity^(0,2) identifies with a subspace of the invariant part at E1, without an incoming ambiguity. Outgoing kernels simply restrict this subspace. Read the normalized trace on each diagonal term of K0 at exponent j=-2,-1,1,2. This defines four linear measurements on F^0, by composition with the quotient to its associated graded. For any ambient alpha=(eta,beta,pi), the measurements are ell(L_j) with
    L_j=eta+j m_M(beta)+j² Lambda² phi_M(pi)
as in L079. The ambient classes belong to F^0. Take the combination (L_2+L_-2-L_1-L_-1)/6: its measured value is ell(Lambda² phi_M(pi)), independently of eta and beta. This reads precisely the bivector component, including each of the six adjusted mixed directions.

Choose six ell dual to the images of the exterior bivector basis under Lambda² phi_M (an isomorphism). Each measurement on F^0 extends linearly to Ext²(E3,E3), and the nondegenerate Serre pairing represents the extension by a class w_ell. The normal projection p(w_ell) has well-defined pairing against every residual in A, since A is isotropic. Modulo p(U) the pairing is unchanged, since the residuals are the ambient radical. Thus the six quotient probes in B/p(U) pair by the identity matrix with the six own adjusted bivectors. They are independent. This is an exact construction by linear lifting and duality, not explicit numerical Čech representatives; no choice of lift is claimed canonical. It supplies a concrete calibrated detector in which the entire missing normal-cube action survives. Varying the unweighted quadratic sections or merely improving the partial operators does not change this outcome.

Classical inputs: L016 twisted-module obstruction, L090 divisor edge/duality, L079 Euler detector and equivariance. Finite replay checks coefficient extraction; the continuum argument is not independently certified.
