# SCC-001: rank-four k=2 excluded by common projected kernel geometry

Internal author-derived mathematical result, symbolic necessary-condition proof with exhaustive finite replay. Not independent certification, novelty assessment or external claim promotion. Exact starting protected main ecf135b035eb435b26ecd4ae69298c0d3fe6ac2c. Continues RANK_FOUR_SOLE_LOW_CELL (#1666, 2a472526b0b278a978048df14dcbc7b6b540cfc2), RANK_FIVE_K2_SIGNED_CARRIES (#1667, 732195e6fa6345c4eeb1ee8933b198d032839528), RANK_FOUR_ISOLATED_CELL, RANK_THREE_EDGE_PARTITIONS and SPECTRAL_STRATA. Same sixteen-input two-block switched-bent XOR target F, ten charged ANDs, free affine operations and unrestricted triangular reuse.

Result: the entire feedback-rank-four/common-kernel-dimension-two sector is impossible. Rank four k=0,1 and smaller rank-five kernels remain open. The unrestricted interval [10,16] is unchanged. Separate seven-gate and canonical constructive lanes preserved.

## 1. Cell signs and nonlinear corrections

Write E=F2^20, D:E->V of rank four, U=ker D of dimension sixteen, M:E->F2^16 surjective, K=ker M (dimension four), K0=K intersect U (dimension two), and L=D(K) of dimension two. Four frequency cells of dimension fourteen correspond to cosets of L in the flag label space V, up to the common affine translation. For inactive flag I of weight w and one common offset b, its raw stratum has equations Db=u+b and zero coordinates on I. The raw direction is U intersect ann W_I where W_I is the raw pair covector space on I. Let R=row D, d_I=dim(R intersect W_I)=4-rank(columns outside I). Its raw dimension if attainable is 16-2w+d_I. Every actual packet has affine support, quadratic sign and magnitude 2^e, with e=w+f-p, f=dim(K0 intersect ann W_I), 2p the polar rank on this fibre. Its support codimension in the cell is at most 2e-d_I-2 (the raw dimension, projection loss f and at most f-2p radical equations). The integer spectrum is +/-4 everywhere, so mean circular mass modulo eight in each cell must be four. A low flag (w<=2) has mass cap min(4,2^(2-w+d_I)), zero if unattainable. Edges with d_I>2 cannot project injectively, thus have zero circular mass; their exponent-three indicators have degree <=1. All exponent-three corrections with d_I>=2 have degree <=2, so may be absorbed in a quadratic. For weight three, exponent three requires injection on K0 and the actual affine indicator has codimension 4-d_I. Higher weights vanish modulo sixteen. These claims follow from the exact spectral strata law and the signed bit identity of #1667.

By RANK_FOUR_SOLE_LOW_CELL, on every codimension-two slice the target and its dual have codim R2>=5, where R2 consists of directions with affine derivative. In particular its sign on a cell is never a quadratic plus at most one affine indicator: any such indicator must have degree <=4 (else its top symbol cannot cancel), hence depends on at most four slopes, contrary to the R2 bound.

There is another restriction on a codimension-two slice: if its sign has degree at most three, its cubic symbol has NO nonzero linear exterior divisor. Indeed the two block quartics must vanish individually because their covector images intersect in dimension <=2 and the intersection of their fourth exterior powers is zero. Each block then requires a nonzero local constraint. The two available equations split into one in each block, each necessarily fixing its unique quartic linear divisor (the switch). Each resulting block has a nonzero cubic volume on its independent remaining coordinates. The sum of these disjoint nonzero cubics cannot have a nonzero linear divisor: wedge a putative divisor with their sum, decompose the slope into the two blocks, and the cross terms have distinct bidegrees (1,3) and (3,1), forcing both components zero. Arbitrary affine offsets covered. The dual has the same property by the admitted blockwise swap identity.

Call a weight-three flag with d<=1 potentially nonlinear; include unattainable flags or underestimate d where indicated in a relaxed test. Necessary low-packet rules:
* A sole low packet must have amplitude four on the full cell. Its sign is quadratic. It needs at least two potentially nonlinear triples.
* Two low packets with no potentially nonlinear triple are impossible. If one has magnitude two, mod-four parity forces both to have magnitude two on identical full supports with identical signs (mod eight). Their sum has quadratic sign. Otherwise the magnitude-four supports must XOR to the full cell. Two nonempty supports must be complementary affine hyperplanes, giving a piecewise quadratic sign with cubic symbol divisible by their common selector. Neither alternative is allowed. If only one magnitude-four packet fills the cell, the other contributes at most one nonlinear exponent-three indicator, also impossible. All remaining quadratic indicators are harmless.
* If two low caps include a cap strictly below two, the two magnitude-two or complementary magnitude-four alternatives are impossible. The other packet must be full magnitude four. The smaller flag and the triples must supply at least two potentially nonlinear exponent-three corrections. Each small flag can supply at most one, only if its deletion loss is <=1.

These are necessary consequences of the joint arithmetic carries, not an assumption that low packets independently attain their caps.

## 2. Common phase, including the zero cell

Use the common isotropic phase lemma of #1667. If K0 is isotropic, put h=rank B(K0,U) in {0,1,2}. In one cell all nonzero packet signs differ from a common quadratic by affine terms and products of h shared linear slopes with affine terms. For h=0 all differences are affine, so a complementary pair of magnitude-four supports has quadratic combined sign. The support codimension of an exponent-three indicator is at most w+1+h-d: projection removes f=3-w dimensions and radical constraints have at most h independent slopes. A low flag can thus supply a nonlinear exponent-three indicator only if d<=w+h-2. In particular at h=0 only an edge with d=0 can do so. With two low flags and h=0, at least two potentially nonlinear corrections are necessary, with at most one supplied by the two low flags (one must contribute modulo eight). If one cap <2, use the sharper small-flag test above with this isotropic bound. For a symplectic K0 retain the general d<=1 bound.

If the zero flag is present, its stratum is always nonempty. If it is the only low flag in its cell, its full magnitude-four support forces isotropy and h=0. If it has one other potential low flag:
* For a symplectic K0 it has full magnitude two; the other must be a singleton of magnitude two, with equal signs by mod-eight parity. Their sum is quadratic in sign, so at least two nonlinear triples needed.
* For isotropic h=2 its support is a nonempty affine quarter (two independent radical equations); an affine support cannot fill exactly its complement. No magnitude-two second packet can contribute by parity. Thus impossible.
* For isotropic h=1 it is empty or a half-cell. If nonempty, complementary magnitude-four supports are required. Their phase difference has at most the one common slope times an affine term plus affine terms; the complementary selector is the same radical slope up to a constant. Boolean idempotence reduces the combined sign to a quadratic. If empty, the other packet alone must fill the cell at magnitude four. Again at least two nonlinear triples needed.
* For isotropic h=0 the general two-low test just given applies.

The replay tries every common polar type, keeping cases with three or more low flags generously. It does not assign the unknown actual sign coefficients independently or assert sufficient feasibility.

## 3. Shared row-loss envelope

Normalize four independent row coordinates to types 2,4,8,16 and sort six other affine coordinate types in 0..31, as in #1666. With 5<=number of emitting positions<=9 there are exactly 701617 profiles. Enumerate all 35 planes L, retaining predecessor coverage and sole-low tests: 2355 profile-plane candidates.

Take one column information set of four raw coordinates (restriction of R injective), with p_i in {0,1,2} pivots in pair i and sum p_i=4. There must be a pivot outside the first four chosen row coordinates by the last of those rows and strict triangularity; indeed at least one pivot on a nonemitting pair since the last emitting row is supported only on later nonemitters. Enumerate every such p. Deletion loss satisfies d_I<=dbar_I=sum_{i in I}p_i. Test all four cell masses using these upper caps. For a flag with cap m in a cell of total cap T, it must supply at least 4-T+m whenever positive. If that forces d_I=dbar_I, then every dual row of R with its unique pivot in I is supported wholly in I (restriction on those selected coordinates is an isomorphism from R intersect W_I by equal dimensions). Intersect each dual row's permissible pair support over all such forced flags. For another flag J, the number of independent dual rows whose upper support lies in J is a valid lower bound on d_J. This is the shared-pivot support law from #1667. It can remove triples or small low flags from the potentially nonlinear list when the lower loss bound is >=2. Apply section 1's low-packet rules with all potential low flags and these enlarged correction lists.

The exact envelope census:
    mass-passing profile-planes     1733
    mass-passing pivot extensions 108987
    surviving pivot extensions     27730
    surviving profile-planes         306
    unique residual profiles          28

Every survivor has types (2,4,8,16,0,0,0,0,0,a), a nonconstant type. Hence precisely five emitting positions; the other five flag coordinates vanish identically. There are 136 zero-present and 170 zero-absent residual profile-plane combinations. No actual column spans or phases are asserted realizable at this stage.

## 4. Complete common column banks

Use the compressed five emitting coordinates (four independent rows and the remaining type a). For each of the 120 possible chronological permutations of these five positions enumerate the pair span P_i, rank <=2, contained in the annihilator of all row slopes at that position or later. This is exactly the necessary strict triangularity on emitter pair columns. Deduplicate the five-span tuples across orders. Aggregate the five nonemitter pairs into one nonzero subspace W in V; allow every nonzero W (a safe enlargement, not enforcing individual chronology on nonemitters). It must be nonzero because the last emitting row has nonzero later columns. All 67 subspaces of F2^4 are enumerated by membership masks and closure under addition. Joins are computed exactly. Keep rank-four banks and compute for each flag I

    C_I = W + sum_(i notin I) P_i,
    d_I = 4 - dim C_I.

For each surviving plane and each common offset b, use actual attainability u+b in C_I, with deletion-loss mass caps including the zero mass edge rule. Apply section 1 and 2 tests. Counts:

    full-rank chronological emitter banks     8356528
    bank/plane mass passes                    6955472
    common-offset mass passes                 8984224
    common phase passes                       1147680

These are counts of enlarged span banks, planes, offsets, not circuits or independent equivalence classes. Preliminary canonical inspection identified odd-triple geometry; the final exclusion does not assume that symmetry reduction. It enumerates all 28 profiles and 306 planes and tests the actual offsets.

## 5. Saturated projected normal geometry

For raw pair covectors W_I and R=row D, put H_I=(W_I+R)/R in U*. Then

    dim(H_I intersect H_J) = 2|I intersect J| + d_(I union J) - d_I - d_J.

Proof: H_I+H_J=H_(I union J) and dim H_I=2|I|-d_I. If a cell has exactly three edges with caps (2,1,1), total mass is saturated. Each must inject on K0, contribute +/-4 on its projected affine support, and their supports partition the cell, with one half and two quarters. The half's normal belongs to each quarter's normal plane, and the two quarter normal planes coincide: the quarters partition the complementary half into two complementary affine hyperplanes. The projected normal of I is H_I intersect ann K0; thus the two quarter H spaces must intersect in dimension >=2, and each must meet the half H in dimension >=1. This is a necessary common pre-quotient test, independent of affine translations. It excludes 1106208 of the phase-passing bank/plane/offset combinations.

Every one of the remaining 41472 combinations has the following four-cell pattern (asserted for each by the final kernel replay):
* two cells, each containing exactly three attainable low flags, all edges, with d=1,0,0;
* a cell with two attainable low flags, both singletons with d=0;
* a cell with exactly one attainable low flag, a singleton with d=1, and exactly two attainable weight-three flags.

For the third cell its mass caps (2,2) saturate. Each singleton either projects injectively on K0 (f=0, magnitude two full support) or has f=1 (magnitude four, half support); f=2 cannot reach mass two since even symplectic amplitude four occupies at most a quarter. Their projection ranks on K0 therefore coincide (two or one); rank-one projections need complementary half supports and identical tangent spaces. For the fourth cell, full magnitude four at d=1 requires f=1: f=0 gives two, f=2 projects into a proper subspace even if symplectic. Both triple corrections must be nonlinear (otherwise a quadratic plus at most one indicator), and hence must inject on K0. The two edge partitions require injection on all six edges. These requirements must be realized by one K0, not separate kernels for each cell.

## 6. Exact projected-kernel contradiction

Let E_em=F2^10 be the raw coordinate space of the five emitters, E_other=F2^10 the other raw pairs. Let D_em be the emitter column map and T=projection_em(U). Exactly

    T = {x in E_em : D_em x in W}.

Every element of this right-hand side can be extended to U by choosing other coordinates whose D-image cancels D_em x. On each pair, choose any canonical map onto P_i (zero, one independent nonzero column and zero, or two independent columns). Every actual rank-identical ordered pair map with the given span differs by an invertible pair coordinate change, which preserves all pair-zero constraints and projection ranks. This is a change of coordinates for the necessary linear test, not a replacement of the actual history or quadratic phase.

Since at least one emitter edge must inject on K0, its projection S=projection_em(K0) has dimension exactly two. Enumerate every two-dimensional subspace of T, by x,y with 0<x<y<x+y in the integer encoding (the three nonzero vectors are unique). Compute the restriction rank of S to raw pair coordinates I by the span of masked x,y. Apply all requirements in section 5: rank one on the sole singleton, rank two on the six edges and both triple corrections, and equal nonzero ranks on the two d=0 singletons.

For each inactive set I define Z_I=T intersect ann W_I (here W_I acts on emitter coordinates only). Projection_em sends U intersect ann W_I ONTO Z_I because I lies entirely on emitters. The map U/K0 -> T/S is well-defined and surjective; the image of the true projected stratum tangent is (Z_I+S)/S. Therefore any true tangent equality or containment implies the corresponding equality or containment of the lifted spaces Z_I+S. For rank-one singleton-pair projections require equality. For each three-edge cell require

    Z_quarter1 + S = Z_quarter2 + S subset Z_half + S.

We retain all S passing the rank and tangent tests, regardless of whether they lift to a kernel of an actual M, satisfy phases, or realize affine offsets. The test is therefore a safe enlargement of the true common-kernel requirements. Exact binary elimination in ten coordinates computes every span inclusion. None of the 41472 remaining bank/plane/offset combinations has any such S. This closes rank-four k=2 without enumerating the full projection M or independently fitting signs.

## 7. Reproduction and scope

Run in an isolated temporary directory with the exact two source files:
    g++ -O3 -std=c++17 -Wall -Wextra -Werror rank_four_k2_envelope_replay.cpp -o envelope
    g++ -O3 -std=c++17 -Wall -Wextra -Werror rank_four_k2_kernel_replay.cpp -o kernel
    ./envelope > residual.txt
    ./kernel

Both programs assert the complete expected counts; the second validates the residual stream and asserts zero survivors. The proof uses predecessor exact symbolic lemmas and exhaustive discrete necessary-condition tests, not sampled failure. Exploratory captures 9c5bfa37ca534cacb0ee755f618ff917 (envelope), 61af8422f5654cafa18f57a56f5ff2b6 (bank phase), bddf5286995f4a1f8ef478cd23fa6276 (normal), 8087a9acbd0548cc8fb56a12fadf35bb (kernel). Exploratory phase and normal filters retained survivors; no exclusion inferred from them alone. Exact committed replay and protected admission separate. No independent certification or novelty claim.

Boundary: RANK_FOUR_K2_COMMON_PROJECTED_KERNEL_CONTRADICTION__RANK_FOUR_K0_K1_AND_RANK_FIVE_SMALLER_KERNELS_OPEN. [10,16] unchanged. Next prioritize rank-five k=1 and rank-four k=1, exploiting simultaneous projection/tangent constraints and common signed carries; no reopening closed sectors or new framework.
