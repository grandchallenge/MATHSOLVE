# SCC finite calibration: complete rank-five intersection-three exclusion

2026-12-14. Direct SPS continuation of #1637 (protected d7313c6cdaac0702d1b955fa85c679846ff81b62) and #1645 (protected d9930586cb61eb4552c14cdc71573fd3a0c6002e). Inspection base fa5a0d4ea93b73f2399fe87409d1a104a82ebe4d. Fixed single-output binary 3-by-3 determinant, unrestricted triangular XOR-AND histories with free affine operations. Non-reserved internal mathematical research under GI-STEWARD-0003 and GCL-AGENT-STAFFING-001.

**Theorem.** No seven-AND circuit for det3 has common feedback rank five and common frequency/feedback kernel intersection dimension three. In combination with #1599, #1605 and #1612, every seven-gate realization has intersection dimension at most two. The seven-gate budget remains open.

## 1. Complete reduction to two middles

Use the actual common Gauss lift and the exact ambient normal dimension of #1624 and tangent-polar law of #1631. The formal frequency space E has fourteen coordinates, with the nondegenerate alternating operand-pair form B. The common kernel K0 has dimension three; the feedback rowspace R has dimension five and belongs to V=ann(K0), of dimension eleven. The common syndrome-cell direction space W has dimension six, with dual V/R. Each of eight cells has four eligible labels, forming a coset of the same two-dimensional label space J. The entire eligible label set is an affine five-flat in the six nonterminal inactive-label coordinates. The last gate is active by minimality and #1593. The normalized signed target T takes values 11,3,-1,1 on matrix ranks 0,1,2,3; the exceptional cell contains zero after removal of the common output affine shift and sign.

The prior exact internal results excluded two and three lows (#1631, #1624), one low and no middle (#1637), and one low and one middle (#1645). Four lows cannot supply the exceptional amplitude. The sole remaining alternative has one full magnitude-one low, two nonempty magnitude-two middles and one high, of positive magnitude eight or sixteen on its support. Section 4 of #1637 and its exact local replay establish the complete local envelope: 53 support configurations and 57 signed assignments across the fixed 68 six-space orbit representatives. In 43 configurations one middle misses zero, giving 47 signed assignments; the other ten assignments have both middles containing zero. Both high amplitudes are retained. The exact local equation is satisfied on all 64 points in each fit, and these are not circuit witnesses.

## 2. Translate the affine fits, retain the joint polars

For each local fit, retain the direction spaces of both middle supports F,G and the high support H, and four quadratic sign polars, the first on W and the others on F,G,H respectively. The high sign is constant positive. The target code reads the complete #1637 replay JSON and asserts all 53 configurations, 57 assignments and 43 missing-zero offsets are present. If a middle support is the coset x0+G, its recorded quadratic coefficient vector is in the parametrization x0+sum z_i b_i. Evaluate that same sign polynomial on the direction coordinates sum z_i b_i; this gives its translation to G. Its alternating polar is independent of the origin of the affine coset, because the translated difference of a quadratic polynomial is affine. Thus this procedure does not mistake a missing-zero affine support for an empty support or evaluate its original sign at the wrong points. The comparison intentionally forgets affine offsets and retains their direction spaces and true polars. Granting arbitrary compatible offsets only enlarges the necessary envelope.

Take both orders of F,G and their signs. Retain the amplitude exponent of H, a=5 or a=6 (normalized amplitudes eight and sixteen). This produces 114 distinct ordered support/form records and 20 distinct joint rank signatures. The rank signature consists of the low polar rank, and for every nonempty subset of the three nonlow direction spaces the intersection dimension and all ranks of nonempty sums of the available restricted polars, including the low polar. There are 53 integer entries, followed by the high exponent for exact matching. The code reuses #1645's rank-signature function and simultaneous isomorphism test. Each of the 114 records is checked against itself as a positive control. Comparing forms without a common linear map is not sufficient.

## 3. Exact common-bank enumeration

The same normalized K0 profile space, with 5159 combined rank-three representatives covering all 581400 multisets, is used as in #1631/#1645. Each operand pair has one of fifteen possible restriction subspaces of the three-dimensional K0 dual. Independent invertible binary pair basis changes preserve B and the zero condition, and the common GL(3,2) action and arbitrary permutation of the first six pairs preserve the necessary conditions; the terminal pair stays distinguished. Chronology is not imposed until the final source/prefix test, so every actual chronological order is covered.

For each profile and potential inactive label I, calculate the Gauss exponent a=w+(n+r0)/2, with w the label weight, n the dimension of the inactive-pair annihilator Z_I in K0 and r0 the radical dimension of B on it. Retain the exact ambient normal spaces N_I of dimensions 2a-3 and tangent constraints A_I+B(Z_I,-) for exponents 2,3,5,6. Here A_I is the coordinate-dual space on the inactive positions. This is the corrected normal formula of #1605/#1624: the consistency relations and residual polar normals corrected on the inactive coordinates. No possible label is skipped, since all six nonterminal positions can be inactive, and the exponent is at least the weight.

The exceptional four labels have exponents 2,3,3,5 or 2,3,3,6. Choose the low and two distinct middles, unordered, and derive the high by XOR (the four labels are an affine two-flat). Its exponent is explicitly checked. All twenty target signatures with the correct high exponent are tested. For each nonempty subset I of the three nonlow labels, denote the sum of their ambient normal spaces by N_I. If the target intersection dimension is d_I, the actual common rowspace must satisfy

$$
\dim(R\cap N_I)=\dim N_I-6+d_I.
$$

Start the forced rowspace S with the full low normal and the intersections of any N_I,N_J whose images must be disjoint modulo R. In particular the disjointness test uses the same projected normal dimensions for the union I union J and both operands, not separate choices of R. Require the intersection dimensions possible for a rank-five extension of S and all four tangent-polar rank intervals: the rank of B on ann(S+A_P+B(Z_P,-)) can only decrease, by at most twice 5-dim S, when S is extended to R. For the actual sign polar on its support direction the tangent law of #1631 gives exactly B restricted to ann(R+A_P+B(Z_P,-)), passing to the quotient by the appropriate residual radical. The rank is unchanged by this quotient.

Enumerate all fifteen hyperplanes of eligible labels containing the exceptional coset (their normals annihilate its J). For each of their eight cosets require a potential low and adjoin to S the sum of its potential low normal lines. This parity obligation includes potential low packets whose affine supports turn out empty, because in that event the normal image must vanish. Recheck the seven common intersection constraints and the four rank intervals. For each possible actual source pair take V0 to be the subspace of V with its two source coordinates zero; require S subset V0 and the intersection dimensions possible there.

Use #1645's exact intersection-conditioned rowspace enumeration, rather than enumerating the whole Grassmannian V0/S. For each target, the algorithm chooses the cheapest one of the seven prescribed intersection dimensions; the construction by an intersection A, complementary projection C and graph of a map C to L/A is a bijection onto all extensions with that dimension. Therefore no candidate rowspace is lost in the pruning. Check all seven exact dimensions afterward. The necessary prefix chronology test tries every possible pair order beginning at the source and ending at the terminal, by the same subset recursion. None of these filters asserts that a surviving bank realizes a triangular D.

Finally construct the three actual support directions and all four polar forms from the SAME rowspace and tangent lifts. Check all 53 rank-signature entries plus high exponent. For each survivor apply the complete simultaneous isomorphism test of #1645, restricted to target records of that high exponent. The test maps an ordered basis of W to independent target vectors, verifies support membership for the full partial span at each stage, and checks all basis pairings on the intersections with each support. At full dimension it is exactly a linear isomorphism preserving all three supports and four polars. Every such map occurs. The two middle orders of the target are included, so the unordered enumeration of the actual labels is legitimate. The target high is included even when its direction space is zero. No affine sign constraints beyond these necessary polar data are imposed.

## 4. Exact completed census

All five bounded inclusive profile ranges 1..400, 401..2000, 2001..3450, 3451..4400, 4401..5159 completed with exit zero, using one pinned executable and target input. Aggregation checked that the ranges covered 1..5159 without gaps or overlaps, each had full normalization count 5159, and every simultaneous-isomorphism count was zero.

| Necessary-envelope stage | Count |
|---|---:|
| Exceptional label quadruples | 1853218 |
| Local common normal and polar interval pass | 1687591 |
| Eligible label flats tested | 25313865 |
| All-cell potential low coverage | 1565838 |
| Common-row intersection-bound pass (target-labelled) | 22793 |
| Source-labelled hypotheses | 34706 |
| Unconditioned extension envelope | 337031318 |
| Prescribed-intersection extensions constructed | 43821971 |
| Exact seven intersection dimensions | 12005388 |
| Necessary chronology condition | 2811802 |
| All joint rank signatures | 63540 |
| Full simultaneous four-form isomorphism | 0 |

Counts are profile-, label-, flag-, target- and source-labelled, not distinct circuits or necessarily distinct rowspaces. The rank-compatible hypotheses again show why it is necessary to compare the full forms jointly rather than just their ranks. Zero simultaneous maps excludes every actual common lift of the remaining two-middle alternative. Together with the earlier alternatives, this closes (feedback rank, intersection dimension)=(5,3).

## 5. Reproduction and material evidence closure

From research/SCC-001:
    g++ -O3 -std=c++17 det3_six_cell_orbits.cpp -o /tmp/det3_six_cell_orbits
    PYTHONDONTWRITEBYTECODE=1 python3 det3_seven_one_low_local_replay.py /tmp/det3_six_cell_orbits > /tmp/det3_two_middle_local.json
    PYTHONDONTWRITEBYTECODE=1 python3 det3_seven_two_middle_targets.py < /tmp/det3_two_middle_local.json > /tmp/det3_two_middle_targets.txt
    g++ -O3 -std=c++17 det3_seven_two_middle_common_replay.cpp -o /tmp/det3_two_middle_common

Run the executable with each of the five above inclusive ranges and redirect standard input from the target file. Concatenate the outputs in that order and compare det3_seven_two_middle_common_replay.txt. The target generator uses the protected one-middle signature helper; the C++ stage retains the predecessor linear algebra by inclusion (renamed predecessor main is unused and may produce its documented implicit-return warning). The exact executed source candidate was 2324e613ec0f262adbeb86243b78188c4178ed42. The new source files and all six directly consumed dependency files were preserved byte-identically. No repeat of a completed expensive replay is required solely because the evidence record or unrelated main changed (MP-STREAMLINED-EXECUTION-001). The exact staged captures are 2b94f781891e42f1b9ce40e67c0aa401 (local, targets, 1..400), ce88eb27497345a9b60e0f57459a5b38 (401..2000), dab9a4d24e7a40568cef05672f04bb18 (2001..3450), f649eaf13ba94e8ba197a09f496af9fa (3451..4400), c30ce1bc6d8e47f2b77e9973bb0cca73 (4401..5159 and complete aggregation). Protected predecessor dependency readback f1c967986c1a48a3843c5e3f46c3d4d2.

SHA256: common C++ 05ec7754633f363643f918d8f2d9173a703d3c678014dcbb18c52a91e8cbc36f; target Python 6e6694d39c589a98fd56d97524f486804d1d20ca24dc30674830a1bd9d7c6c9f; local JSON d7252b4b00e237a46a86addf850e906ea9fd7361bca66596b168c9f6b9a15e85 (identical to #1637); target input d684fb0ca98ce7949599d9d5533873786745404d7d8773b31f6da74d2321b8b3; concatenated replay c1101e9218b6f97a64a2542ab45508e522e5641493dd00d4d615e129797762c1. All five ranges completed on the first bounded run; no timeout or incomplete shard supplies evidence. The omitted-affine-offset flaw in the older exploratory test is not present here. The target envelope still deliberately grants independent affine shifts and sign constants, so exclusion does not require reconstructing those.

## 6. Disposition and next mathematical target

Rank-five d=3 closes for internal research under the current functional separation policy, using exact material evidence and role-scoped logical passes. This is not a certification or external novelty assertion. #1599 excludes d>=4 and rank-three d=3; #1612 excludes rank-four d=3, #1605 excludes rank-six d=3. Together they force d<=2 for a seven-gate determinant. The rank lower bound three and e=kappa-5+d>=0 leave (kappa,d)=(3,2), (4,1),(4,2), (5,0),(5,1),(5,2), (6,0),(6,1),(6,2). All nine remain open here. The next concrete target is the lower intersection dimension sector, where each cell has 2^(5-d) eligible packets (8, 16 or 32 for d=2, 1 or 0 respectively) and the residue bits may have nontrivial carries. The exact ambient normal law 2a-d and common tangent-polar method remain valid, but the d=3 four-packet amplitude reduction must not be used unchanged. Prior unrestricted interval [7,8] retained. No general framework expansion.

Boundary: DET3_SEVEN_RANK5_D3_COMPLETELY_EXCLUDED__ALL_D_GE3_EXCLUDED__COMPLETE_CORRECTED_LOCAL_TWO_MIDDLE_ENVELOPE__SAME_COMMON_ROWSPACE_FOUR_POLAR_ZERO__NINE_SMALL_INTERSECTION_SECTORS_OPEN.
