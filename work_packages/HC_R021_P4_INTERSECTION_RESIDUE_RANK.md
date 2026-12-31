# HC-R021 L113 — Exact rank of the four necessary bottom-residue tests

Status: internal Solve result, not independently certified.
Parent: f4978f5ff90be74e8b8dd6d46ed9b59fe28066bf. Date: 2026-12-16.
Scope: L111 residue equations for the general L109 fixture, with the exact interpolation argument of L112. Not a sufficiency theorem for global Clifford section lifting.

## Actual joint rank

Use L112 notation and the same four information sets B_ab. For a prospective bottom coefficient f in H0(B0,-A), the L111 necessary equations are
    x_i x_j delta_{B0,-A}(f)=0 in H4(X,A-4J), i=0,1 and j=2,3.
Here delta_{B0,-A} is injective, by the all-antiample Koszul resolution. Multiplication commutes with the actual Koszul boundary (the line twist changes by A1+A2=2A). Let R be the joint linear map in these four equations, with domain H0(B0,-A). Point trace duality on B0 and Serre duality on X identify its transpose with
    H0(X,L)^4 → H0(B0,4J+A),
    (g_ij) ↦ sum x_i x_j g_ij|B0,
where L=4J-A, exactly as in L112. This is the transpose of the actual residue maps, not a model of independent constraints.

At the interpolating choices of L112, restriction of the output to B_ab is the restriction of g_(a,2+b), up to the chosen invertible local line frames. Each B_ab is an information set for H0(X,L). Thus the transpose is injective. This is a nonempty open rank condition, and hence holds for general x simultaneously with Q12=0 and the regular first-monad choices. It gives rank R=4h (the maximum possible rank), where h=h0(L).

The scheme length is
    N=integral J1² J2²
     =24 Pj²-8d0²(Sj²+2Pj)+24d0⁴,
    Pj=y²+Tyz+z², Sj=2y+Tz,
using integral D1² D2²=4 and D1³=D2³=0. At the L109 fixture before further common scale,
    N = 945,954,547,316,736,
    h = 5,491,411,077,376,
    rank R = 21,965,644,309,504,
    dim ker R = 923,988,903,007,232.
All dimensions scale by n⁴ under the common line-class scaling. These huge integers are dimensions for an algebraic family on the given abelian fourfold, not a claim of materializing matrices or a numerical list of B0 points. They follow from exact duality, interpolation and intersection theory.

The necessary residue tests therefore allow a large nonzero space of bottom coefficients. They do NOT prove the existence of a full global Clifford cycle realizing any of those coefficients: the matrix endpoint cross block and all degree-zero cycle equations still need to be satisfied, and smoothness at B0 is separate. The natural contraction subsystem remains singular by L111.

## Decisive disposition

L112 simultaneously proves Q12=0 on the general parameter locus, so no full section there can have nonzero scalar cup. This eliminates simultaneous normal cancellation even if a full regular second section can be constructed. The L111 residue tests have now been evaluated jointly; completing full-section lifting on the general locus would not produce a target rank20 object. Do not spend on that merely to recover smoothness.

Any exceptional coupled geometry must violate the interpolation rank condition: in particular, for the x2,x3 pair the subspace x2 H0(A)|B0 + x3 H0(A)|B0 must fail to surject onto H0(B0,A+A2), provided the first pair has no common zero on B0. Equivalently there must be a nonzero lambda in H0(B0,4J-A-A2) such that both x2 lambda and x3 lambda belong to E(L). This is a necessary condition for a surviving Q12, not a sufficient condition, and no genericity assumption can exclude the exceptional locus by itself. The next constructive direction is either to produce exceptional point data satisfying this actual dual relation plus all global cycle/smoothness and T1/T2 tests, or to change the projection-line/intersection geometry so an actual nonambient scalar product-boundary mechanism survives. Exact characteristic and ordinary lifts must be retained; rank20, prescribed q, L021/Route G and all-orders remain open. No new Hodge case or independent certification.
