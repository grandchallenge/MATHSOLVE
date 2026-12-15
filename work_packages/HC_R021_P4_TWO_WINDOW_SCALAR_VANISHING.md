# HC-R021 L100–L101 — Exact two-window scalar action and late-window factorization

Status: internal Solve result subject to exact-head logical review; not independently certified.
Parent: 84e84f7f9c7eeb2118617413f7d44116adbfe38b. Date: 2026-12-14.
Scope: evaluate the ACTUAL scalar action requested in L099, not its dimension or an abstract replacement module. Retain L091, L093, L096–L099. All vector spaces are over C unless a rational arithmetic fixture is specified.

## L100. Every two-window pushforward has zero self-Ext²

Let f:X→P^4 be the finite flat map from five generating sections of an ample RM-scalar line C on the genuine abelian fourfold, and R=f_*M. Here M is a line whose twists by C are nondegenerate RM-scalar, with two consecutive integer mixed-index twists. For L099 they are M-3C and M-4C; all M-jC for 0<=j<=2 are ample, M-5C is antiample. The abelian index theorem and finite projection formula give

    H^a(R(-j)) concentrated at a=0 for j=0,1,2,
    H^a(R(-j)) concentrated at a=2 for j=3,4,
    H^2(R(-5))=0.                                      (W)

No assumptions about multiplication ranks between mixed-window cohomology spaces.

Use the classical locally free resolution of the diagonal on P^4×P^4, with terms O(-j) exterior tensor E_j=Omega^j(j) in degree -j, j=0,...,4. Apply its integral transform to R and filter by the columns. The resulting finite filtration of R in the derived category has successive pieces RΓ(R(-j)) tensor E_j[j], starting with the degree-zero evaluation map A0=H^0(R) tensor O→R. The cone K of this evaluation has the four remaining pieces (j=1,...,4). This follows by applying the derived pushforward to the subcomplex filtration of the diagonal resolution, not by assuming that its E1 page splits or that the intermediate-cohomology module is free.

Apply RHom(R,-). For a piece with H^a(R(-j)) the only possible contribution to total degree two is
    H^a(R(-j)) tensor Ext^(2+j-a)(R,E_j).
Serre duality on P^4 identifies the dual of the second factor with
    H^(2-j+a)(R tensor Omega^(4-j)(-j)),
using E_j^* tensor K=Omega^(4-j)(-j). We evaluate EACH possibility:

j=0,a=0: H²(R(-5))=0 by (W).
j=1,a=0: H¹(R tensor Omega³(-1))=0. The exterior Euler resolution of Omega³(-1), in degrees 0..3, has O(-4)^10, O(-3)^10, O(-2)^5, O(-1). After tensoring by R, the only possible E1 terms of total degree one are H¹(R(-4))^10 and H⁰(R(-3))^10. Both vanish by (W).
j=2,a=0: H⁰(R tensor Omega²(-2))=0, by its Euler inclusion into R(-4)^10.
j=3,a=2: H¹(R tensor Omega¹(-3))=0, by 0→R tensor Omega¹(-3)→R(-4)^5→R(-3)→0 and H⁰(R(-3))=H¹(R(-4))=0.
j=4,a=2: H⁰(R(-4))=0.

Thus Hom(R,piece[2])=0 for every piece, so induction along the finite filtration gives Ext²(R,R)=0. No unknown differential can create a class when all its associated filtration groups vanish. This is an exact continuum evaluation; no dense computation on a huge Jacobian is required.

More generally, if the two mixed twists occur at j0,j0+1, replace R by R(3-j0). Conditions (W) then hold, and self-Ext is unchanged by a line twist. Consequently EVERY two-window finite pushforward of this RM type has zero self-Ext², irrespective of its cohomology multiplication. Together with L098 this closes all zero-, one- and two-window pullback cases of this form.

The actual scalar-action map H²(O_X)→Ext²(R,R), induced by f_* on multiplication morphisms M→M[2], is therefore identically zero. For P=f^*P0 the derived projection formula transfers that vanishing to P M. For every u:O_X→P M, naturality gives u cup h=0 in H²(P M) for every h∈H²(O_X). This is true for ALL full sections, not merely the product subsystem. By L098 and the independent two middle traces of L096, both mixed normal defects of every regular L099 two-window Clifford section are independent. The ordinary-lifting product subsystem has exact rank22 by L007; for arbitrary regular full sections rank>=22 (ordinary lifts not established in general). Thus the entire two-window candidate fails, not just some selected equations. There is no target rank20 representative on this branch.

## L101. Merely adding later windows does not cure this particular endpoint mechanism

Remove only the last condition H²(R(-5))=0 from (W); retain the specified pattern for j=0..4. The four computations for j>=1 are unchanged. Since K has precisely those four filtered pieces, Ext²(R,K)=0. The triangle A0→R→K then gives the surjection
    Ext²(R,A0) → Ext²(R,R).
Every degree-two morphism R→R[2] therefore factors through A0[2]=H⁰(R) tensor O[2], via the actual evaluation morphism. If H²(P0)=0, the induced map H⁰(P0 tensor R)→H²(P0 tensor R) is zero: factor it through H⁰(R) tensor H²(P0)=0. This is a factorization of the morphism in the derived category, not an inference from an associated-graded map.

The charge-two P0 of L099 has H²(P0)=0 by the exact rational outgoing rank in its primitive exterior-square monad (line twist zero in the L099 replay). Hence merely extending its mixed window to -5 or beyond, while j=0..4 have the same pattern, cannot give a nonzero endpoint action. No self-Ext² vanishing is asserted in that extended pattern. The next meaningful escape is earlier mixed index (L102), or a genuinely different weighted middle (L103); no need to resample the late-window family.

Classical input: Beilinson resolution of the diagonal (e.g. https://partiallyordered.com/posts/beilinson/; the orientation O(-j) exterior tensor Omega^j(j) may be obtained by interchanging the two factors), exterior Euler sequences, Serre duality, finite projection formula and abelian index theorem. The accompanying replay checks the degree-support table and exact universal ranks only. No independent continuum certification, no prescribed-q or higher-order result.
