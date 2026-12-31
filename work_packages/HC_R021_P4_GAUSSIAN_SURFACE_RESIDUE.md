# HC-R021 L106 — Actual surface self-pairing: the double Koszul residue

Status: internal Solve result, not independently certified.
Parent: 544e9ed9d35727d37a26b1691e109845eef34446. Date: 2026-12-14.
Scope: L103 and L105 (including equal A_i), with Z=(y0=y1=0), y2=0, M=A+A', Dq=M-J, actual projection rho:P M→j_*J. Evaluate the self-pairing which determines multiplication by s in T1, including its normalization. No assumption that T2 holds.

Use the Koszul resolution K_J of j_*J with terms -J,O²,J in degrees -2,-1,0 and arrows (-y1,y0)^t,(y0,y1). Its duality orientation fixes the Gysin delta_Z:H⁰(Z,2J)→H²(O_X) by projection K_(2J)→O_X[2] onto lowest degree. Choose the symplectic convention omega(a_i,b_j)=delta_ij on W, where a_i=e_xi, b_i=e_yi. Identify primitive wedge² V with trace-free symplectic self-adjoint endomorphisms by v∧w acting as v omega(w,-)-w omega(v,-); either common sign gives the same quadratic form. The Clifford quadratic is q_P(U)=tr(Phi_U²)/4 and its polar bilinear B(U,V)=tr(Phi_U Phi_V)/4. In a symplectic frame q_1,q_2,k_1,k_2, B(q_1∧q_2,k_1∧k_2)=1/2. Thus the B-dual of the coefficient projection rho onto det Q* is TWICE the normalized determinant vector of Q on Z. This factor is essential.

Regular embedding duality, with the chosen determinant orientation, gives
    lambda = RHom_X(rho,O_X)[2] : j_*J → P M^-1[2],
using the B identification P*=P and K_X=O, det N_Z/X=2J. Its local sheaf-Ext² component is the B-dual of rho; this determines the morphism since Hom into a locally free target has no other sheaf Ext for this regular codim-two embedding. On global cohomology H⁰(lambda) is the dual of H²(rho), hence an isomorphism H⁰(Z,J) ≅ H²(X,P M^-1). Write z_v=lambda(v). Twisting rho by -2M and composing defines
    theta = rho(-2M)[2] lambda : j_*J → j_*(J-2M)[2].
Hom(K_J,j_*(J-2M)) has zero sheaf differential and terms -2M,J-2M twice,2J-2M on Z in degrees 0,1,2. Since J<M, the last H⁰ and the middle H¹ vanish by negativity, Serre and Kodaira on Z. Thus theta is a unique intrinsic class in H²(Z,-2M), via i_*. We compute it below; not a formal claim of isotropic self-composition zero.

## Actual local comparison of the two complexes

Work on the three opens U_i=(x_i!=0), covering a neighborhood of Z since x has no zero there. They are affine and intersections affine by ampleness. All formulas are in compatible line frames and are homogeneous with their indicated line twists; they therefore define line-valued cochains also for unequal A_i. On U_i use the following symplectic frame of V, indexed by l!=i:
    q_l^i=a_l+(y_l/x_i)b_i,
    k_l^i=b_l-(x_l/x_i)b_i.
They belong to ker b_first, their classes form a symplectic basis, and q_i^i in the quotient equals
    -sum_(l!=i) (x_l q_l^i+y_l k_l^i)/x_i.
For change from chart j to i, j!=i and l!=j, the basis transforms by
    q_l^j=q_l^i+(y_l/x_j)k_j^i,
    k_l^j=k_l^i-(x_l/x_j)k_j^i,
with k_i^i=0. These formulas follow by substitution and the single relation u_first=0 in V. The determinant lift v_i=(-1)^i q_l^i∧q_h^i/x_i for l<h complementary to i is a section of P Dq^-1 on U_i. On Z these agree and are dual to rho up to the factor 2 above. The factor 1/x_i is the determinant quotient normalization from wedging the first column x with a_l,a_h. On chart 0 the projection of k_1^0∧k_2^0 onto det Q* in determinant frames is 1/x0.

We construct a Cech cocycle of Hom(K_J,P M^-1) representing lambda. First do it with v_i, multiply all components by 2 at the end. Denote the exterior-square transition by T_ij. Write v_j-v_i in chart i as y0 w'_ij,0+y1 w'_ij,1, using the homogeneous radial polynomial splitting in the two y variables: a degree d monomial contributes its partial derivative divided by d. Its constant term is zero; these are regular on overlaps and primitive, since the symplectic transitions preserve the primitive summand. Let dw'=(T_01 w'_12 -w'_02+w'_01) on triple overlap. Direct substitution gives
    dw'_0=y1 t,    dw'_1=-y0 t,
    t= - (k_1^0∧k_2^0)/(x1 x2²).
For transparency, the three differences in the respective local basis (q_l,q_h,k_l,k_h) of chart i, exterior order 01,02,03,12,13,23, are
    01: (0,0,0,(x0 y0-x1 y1)/(x0 x1²),0,0)
    02: (0,y1/(x0 x2),-(x0 y0+x1 y1)/(x0 x2²),0,-y1/(x0 x2),-y1²/(x0 x2²))
    12: (0,-y0/(x1 x2),(x0 y0+x1 y1)/(x1 x2²),0,y0/(x1 x2),y0²/(x1 x2²)).
Use the radial splitting and the displayed transition for the first row of the triple difference; the exact symbolic replay verifies every transition, splitting and t equality over Q(x0,x1,x2,y0,y1), not a numerical point.

Sign check: total differential is Cech delta+(-1)^q d_Hom, d_Hom f=-(-1)^p f d_K. Thus the (q,p)=(0,2),(1,1),(2,0) components v,w,t form a cocycle with w=(-w'_1,w'_0): delta v=d_Hom w, delta w=-d_Hom t=(y0 t,y1 t). Multiplying by 2 gives the unique lambda with the correct local component. After applying rho(-2M), the intrinsic (2,0) component is projection of 2t restricted to Z. The other local cohomology components are irrelevant by the vanishing already proved; indeed their Cech groups vanish in the respective total degrees. Consequently, as an ACTUAL cohomology class on Z,
    theta = [-2/(x0 x1 x2²)] in H²(Z,-2M).
The line degree is -A-A-2A'=-2M. The class is represented on the three x opens of Z; it is not a rational function on all of Z or an abstract residue pairing. This computation uses the actual monad rather than substituting an arbitrary finite pushforward. Excision to the open neighborhood of Z is legitimate for derived Hom of two sheaves supported on Z (all sheaf Ext supported there).

For every U and s=q_P(U), composition with multiplication by s and rho identifies
    H²(P M) ∋ s z_v ↔ s|Z theta v ∈ H²(Z,J).
Similarly b= B(U,-) as a map P→M satisfies b lambda=Gysin composed with multiplication by ubar=rho(U): its local Ext² coefficient is ubar by the normalization of the B-dual, and Hom into O_X again has only this sheaf Ext. Hence
    b z_v = delta_Z(ubar v) ∈ H²(O_X).
These are the actual two scalar maps in T1/T2. L107 evaluates their compatibility, not only their dimensions. No continuum independent verification or target rank20 claim.
