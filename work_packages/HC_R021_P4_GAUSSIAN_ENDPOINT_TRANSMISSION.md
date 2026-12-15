# HC-R021 L103 — Actual lifts of both surface normal derivatives

Status: internal Solve result subject to exact-head logical review; not independently certified.
Parent: 84e84f7f9c7eeb2118617413f7d44116adbfe38b. Date: 2026-12-14.
Scope: different weighted charge-one monad on the genuine RM fourfold. Actual global Clifford sections lifting intrinsic surface normal derivatives. L104 evaluates the full scalar cup, smooth support and characteristic. No T1/T2 sufficiency, exact secant ray or certification.

## 1. Geometry with two distinct ample polarization lines

Use actual ample lines A=xD and J=yD+zH, with J independent of A and 0<r_i(J)<r_i(A)=x for both RM weights. Choose integral tensor powers so C=(A+J)/2 and R=(A-J)/2 are actual lines; common scaling makes the positive lines below globally generated/very ample. Such choices exist on every prescribed genuine RM X, e.g. A=8T D, J=6T D+2H for T=a+b>=47 (then r_i(J)<8T since a,b<T). Set M=2A, S=4A, B=A, so M=B² and O(S)=M² in multiplicative notation. Elsewhere line sums denote tensor products; S is the divisor class.

Choose two sections y0,y1 of J with smooth connected common surface Z (Bertini and ample restriction); put y2=0. Choose three sections x0,x1,x2 of A without common zero on Z by the dimension-two evaluation incidence. Thus the five sections have no common zero on X. Write W_x=R^3, W_y=(R^-1)^3, these being direct sums of three copies, and W=W_x direct_sum W_y with the standard symplectic pairing between opposite lines. The actual monad
    C^-1 --u_first=(x,y)--> W --b_first=(-y^t,x^t)--> C
is regular everywhere, alternating, and has rank-four symplectic cohomology V. P=primitive wedge² V is the orthogonal rank-five bundle. On Z it splits as in L102: V|Z=Q direct_sum Q*, Q=coker(C^-1→W_x), det Q=3R+C=2A-J. There is an actual projection
    rho:P M→j_* (J|Z)
onto det Q* twisted by M. No change of the fourfold to a split product is used.

The proof of L102 by restriction of graded exterior-square complexes gives H²(rho) an isomorphism here as well. All terms of the exterior-square complex twisted by M are sums of ample lines: at p=-2, A-J; p=-1, 2A-J and A; p=0, 3A-J,A+J,M; p=1, 3A and 2A+J; p=2, 3A+J. Therefore H²(P M) is the outgoing cokernel, with domain H⁰(3A)^3 plus H⁰(2A+J)^3, target H⁰(3A+J). On Z the exterior square of W_y→C represents det Q*, and its twisted terms in degrees 0,1,2 have classes A+J,2A+J,3A+J, multiplicities 3,3,1. Restriction of sections of these lines is surjective and they have no higher cohomology on Z, since their Koszul twists by -J and -2J are ample (use A-J ample). The kernel of target restriction is y0 H⁰(3A)+y1 H⁰(3A), precisely the W_x part of the outgoing map. Hence actual projection/restriction induces
    H²(X,P M) ≅ H²(Z,J|Z).
The trace summand O(M) is acyclic in degree two.

## 2. Explicit global Gaussian lifts

For an invariant vector t in either RM eigenplane let lambda=r_i(J)/x. The contracted line Atiyah classes obey t contraction c1(J)=lambda t contraction c1(A). Choose local holomorphic differential operators D_A,D_J along t on the two line bundles whose scalar gluing defects are alpha and lambda alpha. These exist: choose arbitrary local operators, their defects represent those Atiyah classes, and the difference of the two Cech cocycles is a coboundary, removable by changing one set by scalar local functions. Equivalently use constant-curvature Chern connections whose proportional contracted curvatures give the same holomorphic formulas. The local holomorphic formulation tracks gluing.

In a local frame, let e_{y,i} denote the three coordinate vectors in W_y and put
    eta = x0 e_{y,1} wedge e_{y,2} - x1 e_{y,0} wedge e_{y,2}
          + x2 e_{y,0} wedge e_{y,1}.
Its coefficients are sections of A; it is the canonical determinant two-vector of the kernel of x when x!=0, with i_x eta=0 (i denotes exterior contraction). Set
    xi = i_(D_A x) eta.
Its coefficients are global holomorphic sections of 2A: the derivative frame defect adds alpha i_x eta=0. Also i_x xi=0 by anticommutation of contractions.

For j=0,1 form the local two-vector
    w_yy = (D_J y_j) eta - lambda y_j D_A eta,
    w_xy = lambda e_{x,j} wedge xi,
    w = w_yy+w_xy.
The yy coefficient line is A+J=M-2R, the xy coefficient line is 2A=M. Gluing defects in w_yy cancel by the proportionality choice; w_xy is global by the preceding xi identity. Thus w is an actual global holomorphic section of wedge² W tensor M, not just a section on Z. Differentiate i_x eta=0 to obtain i_x D_A eta=-xi. Hence i_b w_yy=lambda y_j xi, and i_b w_xy=-lambda y_j xi, since b_first(e_{x,j})=-y_j and i_x xi=0. This proves i_b w=0 identically on X. For a surjective row b this kernel in wedge² W is wedge² ker b, as seen by splitting off a vector with b-value one. Project to wedge² V and its primitive summand to obtain an actual section U_{j,t} of P M.

On Z the yy term is eta times the intrinsic normal derivative n_j(t) of y_j, while the cross term belongs to Q tensor Q* and has zero projection onto det Q*. Removing the symplectic trace also does not change that projection. Thus
    rho(U_{j,t}) = n_j(t) in H⁰(Z,J|Z).
Here eta identifies the determinant line (J-2A)|Z with the kernel determinant and is nowhere zero on Z. The construction is non-circular: the global section is the displayed polynomial/first-derivative formula; no prior existence of a partial connection on V, P or F is used. L104 establishes the rank-five endpoint image, regular smooth spinors and actual ordinary lifts. The finite replay verifies the coefficient/contraction identities only, not the continuum geometry.
