# HC-R021 L112 — Exact generic intersection quotient and full-section residue rank

Status: internal Solve result, not independently certified.
Parent: f4978f5ff90be74e8b8dd6d46ed9b59fe28066bf. Date: 2026-12-16.
Scope: actual L109–L111 coupled first monad on the genuine RM fourfold, at the T=47 fixture and every common integral scale thereof. General choices of x0,x1,x2,x3, for any fixed smooth transverse defining surfaces of that fixture. No assertion about exceptional x choices or existence of smooth second support.

## 1. Point restriction duality and a uniform support bound

Use L109 notation, at (m,y,z,d0)=(11480,1736,40,28). Thus J1=1708D+40H, J2=1764D+40H, A=6608D+20H, A1=A+56D, A2=A-56D; B0 is the reduced intersection cut by J1,J1,J2,J2. All formulas below hold after multiplying the line classes by an integer n>0 sufficient for generation; every dimension and intersection length scales by n^4. Let N=length(B0), let L=4J-A=336D+140H, and let L_i=4J-A_i=L∓56D. Write E(U) for the image of restriction H0(X,U)→H0(B0,U).

The four-section Koszul resolution with cuts (J1,J1,J2,J2) has p=-k terms U minus each k-subset of these cuts. For U=A,A1,A2 the terms at k=0,1,2 are ample, at k=3 mixed index two, at k=4 antiample. On total degree zero, only (p,q)=(0,0),(-4,4) can contribute. The (-4,4) term survives: all outgoing higher targets are zero, including d2 into (-2,3), d3 into (-1,2), d4 into (0,1); no incoming. Therefore the actual four-step residue boundary delta_{B0,U}:H0(B0,U)→H4(X,U-4J) is surjective with kernel E(U). This statement permits a kernel in the ambient restriction itself; no injectivity of H0(X,A_i) is assumed. Duality for the regular embedding, K_X=O and K_B0=4J|B0, identifies the transpose of delta with restriction H0(X,4J-U)→H0(B0,4J-U), using the nondegenerate point trace pairing. It follows that E(U)^perp=E(4J-U). In particular H0(X,L) and H0(X,L_i) inject into their point restriction spaces. This also follows from the Koszul support table for these three lines: k=1 mixed, k>=2 antiample.

Put h=h0(X,L)=5,491,411,077,376 at n=1. We prove the actual point evaluation spaces E(L),E(L1),E(L2) all have minimum nonzero support strictly greater than 4h+1. No random matrix assumption. Use the auxiliary ample line F=1320D+50H. For G=F+L or F+L_i, at k=1 every cut difference is mixed, except G=F+L2 and either of the two J1 cuts, where G-J1=4D+150H is ample. At k=2 all differences mixed, at k=3,4 antiample. These signs use 0<a<1/46 and 46<b<47. The kernel of H0(X,G)→H0(B0,G) is the sum of incoming boundaries to (0,0) in the Koszul spectral sequence. Only d1 from (-1,0) can be nonzero: (-2,1),(-3,2),(-4,3) all vanish. Thus its dimension is at most 2h0(X,4D+150H), also for the other two G.

For any nonzero g in H0(X,L or L_i), multiplication by g is injective on H0(X,F), since X is integral. Its evaluation products at B0 are supported on the nonzero coordinates of g. The rank of that map is at least h0(F)-dim ker restriction of G. Consequently, uniformly for all nonzero g,
    support(g|B0) >= h0(F)-2h0(4D+150H)
                  = 23,487,295,384,688 > 4h+1.
This is an actual support bound, not a bound for generic sections or a claim of unstructured interpolation. All dimensions use the principal D polarization and abelian index theorem: h0(uD+vH)=(u²+Tuv+v²)^2 for ample classes. Exact replay verifies the signs and integers, including scaling.

## 2. Four disjoint information sets and realizable section choices

A finite point evaluation space of dimension h has an information set of h distinct points (choose independent rows of its restriction matrix, after choosing frames). Since any nonzero member of E(L) has support greater than 4h+1, deleting up to 3h points preserves injectivity. Choose in succession four disjoint information sets B_ab (a,b=0,1) for E(L). Their union B' has 4h points.

For U=A1 or A2, restriction H0(X,U)→H0(B',U) is onto, and remains onto after adjoining any one more point of B0. Indeed a functional annihilating the image, extended by zero to B0, belongs to E(U)^perp=E(4J-U). But the latter has minimum support greater than 4h+1. Thus no nonzero such functional exists. This uses actual point Serre duality, with arbitrary nonzero local line frames (rescaling coordinates does not affect support).

Choose x0,x1 (sections of A1) and x2,x3 (sections of A2) with values on B_ab given in local frames by
    x_i = 1 if i=a, 0 otherwise (i=0,1);
    x_(2+j) = 1 if j=b, 0 otherwise (j=0,1).
The interpolation surjections above realize these prescriptions. Within the affine spaces of these choices ensure neither pair has a common zero anywhere on B0: on B' this is automatic, and for each other point the one-extra-point surjection permits avoiding its proper closed simultaneous-zero condition. A finite union of proper closed sets does not exhaust an irreducible affine space. These choices are only used to prove nonempty rank-open loci; no assertion that the prescribed pattern is general or that it already satisfies regularity away from B0.

## 3. L112: Q12=0 for general sections

On Z1 the bottom row is (x0,x1,alpha z1,-alpha z0). For each first-pair index i and second-pair index j, its elementary Koszul syzygy between these two positions, multiplied by any t in H0(X,A), defines a member of S1=H0(Z1,K1(M+C1)). The twists are exactly M-R1-R2=A. Evaluating by b2 on B0 gives plus or minus x_i x_j t|B0. Thus the image defining Q12 in L110 contains the span of these four product subspaces of H0(B0,L12), L12=3A.

For the interpolating choices above, the map (t2,t3)↦x2 t2+x3 t3 from H0(X,A)^2 to H0(B0,A+A2) is surjective. To see this, let lambda be an annihilator in H0(B0,4J-A-A2). Then x2 lambda and x3 lambda both belong to E(L), by the duality of section restriction. Each vanishes on one entire information set where its x vanishes, so each is zero on all B0. The pair has no common zero on B0, hence lambda=0. Multiplication by x0,x1 from H0(B0,A+A2)^2 onto H0(B0,L12) is surjective, since they have no common zero there and B0 is reduced finite (solve pointwise). Therefore the four product subspaces span the entire mixed endpoint target at these choices. This rank-surjectivity is Zariski open and nonempty in the irreducible ambient section parameter space, so holds for general sections, simultaneously with the regular first-monad choices of L109. The construction did not replace the given surfaces by arbitrary points. It works for every fixed reduced transverse B0 with the stated classes.

Consequently Q12=0 on that open locus. The exact sequence L110 now identifies H²(P M) with the two surface channels, and both projected scalar actions were proved zero for ALL full sections. The full scalar action is therefore zero for every u in H0(X,P M) on this general branch, not just G. This is a genuine evaluation of the actual quotient (I), by a subspace of its actual defining map that already surjects.

For completeness, write beta for the D1 D2 coefficient of ch2(P)=2ch2(V) in L109. Here
    beta=(m²-5m(2y+Tz)-7(y²+Tyz+z²))/2+34d0²
is nonzero. In fact it is negative at the fixture (see replay). If a smooth regular second Clifford section exists, the L096 T2 trace against At(P) must vanish when both endpoint cup maps vanish (naturality on u,b, as in L098/L107). But for a pure skew RM direction the trace equals a nonzero multiple of beta nu_i D_(3-i), where nu_i is the pure antiholomorphic two-form in its block; D_i² has zero such contraction. The two traces are independent. Hence no nonzero combination of the mixed normal defects vanishes on any such section. A target rank20 representative is impossible on this general branch; conditional actual rank >=22, not necessarily exactly 22 because six ordinary lifts are not established for arbitrary full sections. Exceptional rank-drop choices of x are not excluded by this argument.
