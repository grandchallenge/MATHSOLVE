# HC-R021 L096 — Nonambient middle transfer equation and HM rank-22 evaluation

Status: Solve result subject to role-scoped review; not independently certified.
Parent: 428b9eac4d1c5774808fbb6169954a35c6533d9a. Date: 2026-12-14.

## General necessary transfer equation

Let P be any orthogonal rank-five ambient bundle from a symplectic rank-four V as in L076, with regular nowhere-zero u=Phi in P M, b=u^t, s=b u, Y=(s=0) smooth ample. Use the orthogonal monad C=(M^-1 --u--> P --b--> M) in internal degrees -1,0,1, over Y. Its cohomology is End0(F). On X the curved arrows d satisfy d²=s e, where e connects the two endpoints after twisting by -S. Let L=O_X(S)=M² (also its restriction). Use Cech cochains on an affine cover of X trivializing these bundles with affine intersections; restriction to the closed divisor has surjective cochain maps, kernel multiplication by s. The Cech differential is denoted partial_c and the internal differential delta=[d,-] is the graded commutator. Totalize with differential partial_c+(-1)^q delta on Cech degree q. On Y this is a complex; we only use the curvature identity on X.

The contracted Atiyah class of the monad has a representative with nonnegative internal degrees: local termwise connections give the diagonal Cech degree-one class a=(a_-,a_0,a_+) and their commutators with d give internal degree one. This is the usual local-connection construction of the Atiyah class of a locally free complex. Each diagonal a_j represents v_pi contraction At(C^j). If the contraction is zero, a total-degree-zero primitive has components h of bidegree (-2,2), r=(-1,1), t=(0,0). They obey
    partial_c h=0,  partial_c r=-delta h,  a= -delta r + partial_c t.
The class of h in H²(O_Y) lifts from H²(O_X) by the ample divisor restriction sequence. Subtract the differential of a degree-minus-one cochain to take h to the restriction of a closed ambient cocycle h_X. Lift r and t as ambient cochains, not necessarily closed. Since partial_c r+delta h vanishes on Y, write
    partial_c r_X+delta h_X=s z,
where z is an ambient Cech degree-two cochain in the internal -1 coefficient bundle twisted by L-S, namely P*M^-1 plus P M^-1. It is closed by applying partial_c and using the ambient holomorphic d and injectivity of multiplication by s. Let z1,z2 denote its two components, with z1:P→M^-1 and z2:M→P in cohomological degree two. All compositions below are cup compositions with actual maps; h_X denotes its degree-two class also. In H²(X,(P*+P)M) one has
    s z1=-h_X b,   s z2=u h_X.                              (T1)
The boundary of the diagonal of a in the divisor restriction sequence is represented by (partial_c(-delta r_X+partial_c t_X))/s. This is [e,h_X]-delta z, because delta² h_X=[d²,h_X]=s[e,h_X]. In particular the middle block of [e,h_X] is zero. The equations in the three degree-two groups on X are
    boundary(a_-)=-h_X-z1 u,
    boundary(a_0)=-(u z1+z2 b),
    boundary(a_+)=h_X-b z2.                                  (T2)
The signs correspond to the specified totalization and the choice that a is the differential of the primitive. A simultaneous sign change of the Atiyah representative and its primitive leaves the test equivalent. These equations use the actual cohomology maps for s,u,b, not merely characteristic classes. They are NECESSARY, not sufficient: equality of connecting boundaries does not dispose of the part of the diagonal coming from X or the residual internal +1 equation. In particular if H²(P M^-1)=0 (P=P*), every vanishing contracted operator forces boundary(a_0)=0. If the two boundary(a_0) classes are independent, the incoming transfer map (z1,z2)↦u z1+z2 b must have an image containing a two-plane for simultaneous vanishing. The nonzero-group test alone is not sufficient.

## Evaluate the HM middle, not just its characteristic numbers

For the L094 HM P, L095 proves H²(P M^-1)=0 for every object on the specified arithmetic branch, regardless of the choices of f and regular Phi. Compute the middle boundary itself. On X write At(P)=sum_j x_j A_j in the invariant D-normalized basis, A_j in H¹(End P). If n_j is the normal derivative of s along t_j, then boundary(n_j)=k y_j up to the common normal-symbol sign: differentiating the local equation under line transitions gives the Cech representative of c1(O_X(S)). Cup naturality (L028/L041) gives, for pi_i=t_(2i-1) wedge t_(2i),
    boundary(v_pi_i contraction At(P|Y))
        = k(y_(2i-1) A_(2i) - y_(2i) A_(2i-1))
up to the same sign. This is the ordinary Atiyah action on P of the skew plane direction xi_i=k(y_(2i-1)t_(2i)-y_(2i)t_(2i-1)). If a linear combination of the two boundary classes vanished, its product with At(P) followed by trace would vanish. By the Atiyah Chern-character identity this product is, with common nonzero normalization, xi contraction ch2(P).

Here ch2(P)=-300C² and C=r1 D1+r2 D2, r1,r2>0. The derivation xi_1 contraction C is a nonzero multiple of k r1 y1 wedge y2, and xi_2 contraction C a nonzero multiple of k r2 y3 wedge y4. Hence contraction of C² yields two nonzero vectors with disjoint holomorphic block supports: the first is a multiple of r1 r2 (y1 wedge y2) D2 and the second a multiple of r1 r2 (y3 wedge y4) D1. They are independent. Therefore the two actual middle boundary classes are independent; no nonzero linear combination can be removed by a primitive. This applies to any two-plane mixture, not just its pure generators.

By naturality of the adjoint Atiyah class, vanishing on F implies vanishing on End0(F). The rank of the mixed normal edge on the two cohomological annihilators is consequently exactly two on the entire HM branch, by L091. With the six actual ordinary lifts from L094 and L007, the full Hochschild action has rank exactly 22. This excludes this genuine non-line middle on its own exact auxiliary ray; there is no rank20 claim or fixed-q realization.

The key actionable test for a different middle is now (T1)-(T2) with nonzero incoming H²(P M^-1), followed by the remaining diagonal/internal equations. L097 supplies actual nonzero incoming cohomology on a different exact-character family rather than changing only HM section parameters.

Classical inputs: local connections for the Atiyah class of a complex, L028 and L041 normal connecting identity, Atiyah Chern-character identity, L091/L093. Replay verifies finite curved block algebra, not independently the continuum obstruction.
