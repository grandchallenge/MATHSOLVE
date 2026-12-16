# SCC finite calibration: twelve potential low packets, five-plus-one line exclusion

2026-12-16. Direct continuation of protected #1660 and #1670, in the fixed binary three-by-three determinant problem with unrestricted triangular XOR-AND histories and free affine operations. The d=0 exclusion of #1665 and d>=3 exclusion of #1649 remain in force. Author-derived internal research, not certification promotion.

**Theorem.** At seven gates, feedback rank six, intersection dimension two, and no exponent-one packets, the six nonterminal pair restrictions on the dual of K0 cannot consist of five copies of one nonzero line and one copy of another nonzero line. This excludes the entire five-plus-one profile with twelve potential magnitude-four labels, including the two-triple and four-double multiplicity patterns. The distinct three-plus-two distribution remains open.

## 1. Common geometry and normalized profiles

Use the common lift, corrected normals, tangent law, and joint mixed-trilinear invariant of DET3_SEVEN_GATE_D2_MIXED_TWO_LOW.md (protected 96f4a7f64d2d3c5b12a5a3110443a84c7a13c983). Assume feedback rank six, common intersection dimension two, and no exponent-one packets. The eligible labels are all 64 subsets of the first six pairs; their cosets modulo a three-space J define eight parallel six-dimensional cells. The terminal pair stays active. With K0 the common intersection, the ambient normals are in V=ann(K0); projected normals are their images modulo the common feedback rowspace R. An exponent-two label has a two-dimensional ambient normal. Source and terminal necessary conditions are exactly as in #1670.

The absence of exponent-one labels and the nonzero terminal-only row imply every operand-pair restriction on K0 has rank at most one. Thus K0 is isotropic. Let a,b,c be counts of the three nonzero line restrictions among the six nonterminal pairs and h=a+b+c. Exactly the empty label, singletons with nonzero restriction, and doubletons with distinct nonzero restrictions have exponent two. Their number is 1+h+ab+ac+bc. For twelve, the only partitions, up to permuting the lines, are (5,1,0) and (3,2,0), with h=6 and h=5 respectively: h<=4 gives at most ten, and the partitions of 5 and 6 can be directly substituted. In the first profile the terminal restriction must be the minority or third line; otherwise a nonzero common-kernel direction lives in a single pair and the corresponding AND can be eliminated, contradicting #1593. In the second profile all four terminal values are granted. This gives two representatives for the scope of this theorem, 111112/2 and 111112/3 (0 means zero restriction, 1,2,3 the three nonzero covectors). The three-plus-two profile, 011122 with any terminal value, is outside the completed scope. Pair permutations preserving each restriction and the terminal pair need not preserve chronology; we use only necessary conditions invariant under those permutations.

## 2. Exact low-support covers and signed carry

Enumerate all 1395 three-spaces J. Any cell without a low label fails the required odd residue. For each of the two representatives, 520 label subspaces have coverage of all eight cells. Each such partition has either six unique and two triple cells, or four unique and four double cells; the executable checks this dichotomy without assuming it. Under the within-identical-line pair permutations there are 20 canonical J orbits per representative. These orbits are the exact finite search domain.

For each cell, parity of the scaled determinant spectrum requires the XOR of all exponent-two support indicators to be one. The all-cell rank gap of #1660 bounds the joint projected normal rank by m-1, where m counts all potential exponent-two labels in that cell, even empty supports. A unique label has full support and its entire ambient normal lies in R. For a cell with m>=2 let H be the sum of the m ambient normals. The required intersection is dim(H intersect R)>=dim H-(m-1).

The replay begins with the forced sum of all singleton-cell normals, imposes each possible source by restricting the admissible rowspace to V0, and adjoins each nonzero terminal-only row in V0. To enforce a multiple-low cell with current forced space S, if the projected H rank exceeds m-1, branch on every nonzero quotient class represented by a vector of H intersect V0 outside S. Adjoin it and repeat. Every feasible final R containing S contains such a vector until the rank bound holds. Once all cells satisfy the bound, extend by all nonzero classes in V0 modulo S to dimension six. Conditions already satisfied remain satisfied under enlargement. Canonical row reduction removes duplicate R for each profile/J. This is complete for the necessary normal conditions; it may include banks incompatible with actual chronology.

For every bank, project each exponent-two normal space onto one common direction basis W. All affine cosets of the projected normal space are possible support choices in the relaxation; allow empty support whenever its rank is below two. A rank-two projection is necessarily nonempty. For a nonempty support, the tangent lift from W to the formal frequency space, with inactive coordinates zero and orthogonal to the surviving K0 radical, fixes the quadratic sign polar. On the support use one arbitrary affine origin, choose the pure quadratic with that polar in a tangent basis, and allow every affine perturbation. This generates exactly every quadratic sign with the specified polar on that support; it deliberately ignores coupling of offsets across different labels.

Write the resulting support indicators as s_i, and sign bits on support as q_i. Since the sum of supports is odd pointwise, taking the next bit of Z/4 gives, in binary arithmetic,

$$
\mathrm{bit}_1(Z/4)=
\sum_{i<j}s_i s_j+\sum_i s_i q_i+\sum_k t_k ,
$$

where t_k ranges over exponent-three (magnitude-eight) support indicators. This follows from the integer expression Z/4=sum s_i(1-2q_i)+2 sum t_k modulo four. In particular the carry term must NOT be dropped when three supports overlap. The code evaluates the exact bitwise truth tables of every support tuple whose XOR is one, including empty/full cases and overlapping covers. It computes the pairwise intersection truth table, XORs the supported quadratic signs, and takes Boolean ANF. For each valid tuple, every supported affine change adds a vector to its degree-two through degree-four envelope. Take the affine hull of the union of these tuples, then add the exact affine envelopes of the exponent-three indicators (empty permitted only below full projected ambient rank). Lower degrees can be discarded because they do not enter the trilinear constraint. All actual sign patterns are inside the relaxation; no claim is made that every affine combination is physically realizable.

The quartic terms must vanish. The cubic symbol h is the same across all eight cells, while the quadratic symbols are q_s=q_0+s_1 q_1+s_2 q_2+s_3 q_3 in common linear syndrome coordinates. Solve the full affine system of eighty coefficients. As in #1670, any family with a nonzero radical common to every solution is impossible; otherwise enumerate all individual solutions and compare their joint mixed-trilinear rank histogram with all 48 exact determinant histograms. No nonzero mixed radical is allowed by the target. The target generator and Gaussian elimination are unchanged from the protected predecessor. The joint histogram is necessary, not sufficient.

## 3. Complete bounded replay

| Stage | Per representative | Total |
|---|---:|---:|
| Covered label subspaces | 520 | 1040 |
| Canonical J orbits | 20 | 40 |
| Common rank-six banks | 528 | 1056 |
| Quartic-compatible affine systems | 528 | 1056 |
| Entire-family zero-common-radical pass | 264 | 528 |
| Exact individual affine assignments | 207360 | 414720 |
| Individual zero-mixed-radical pass | 45552 | 91104 |
| Target histogram matches | 0 | 0 |

Each representative has 168 surviving families of affine dimension six and 96 of dimension eleven. Every solution in these families is tested; the other 264 banks have a common radical of dimension one (240), two (12), or four (12). The support-tuple counter is 6972 per representative (13944 total; it counts tuples over banks and cells, not circuits). There are no cover failures among the enumerated banks. No target match is possible, proving the stated exclusion.

For exact replay from research/SCC-001:

```bash
g++ -O3 -std=c++17 det3_six_cell_orbits.cpp -o /tmp/det3_six_cell_orbits
PYTHONDONTWRITEBYTECODE=1 python3 det3_seven_d2_mixed_targets.py /tmp/det3_six_cell_orbits > /tmp/det3_mixed_targets.txt
g++ -O3 -std=c++17 det3_seven_d2_twelve_low_replay.cpp -o /tmp/det3_twelve_low
/tmp/det3_twelve_low 0 < /tmp/det3_mixed_targets.txt
/tmp/det3_twelve_low 1 < /tmp/det3_mixed_targets.txt
```

Compare both outputs with det3_seven_d2_twelve_low_replay.txt (whose REP lines identify the two selectors). The compiler can warn about the renamed, uncalled predecessor main. The exact bounded candidate at 50ebe0f1bc28db0b6a652a54eeedb041e9d140a3 executed on CHAD in capture 5959e3b9382544ff81b756e2557c0b0f, exit zero, 8.085 seconds including staging and compilation. The prior exact target histograms were reused by SHA256 verification. Executed C++ SHA256 0c118df3b922f2d91208663b341c305803ac06d08706136c44f7b73b07f330f6; included predecessor dcfa1758022925960de2976fe2875b3211ef57b8f6612e1bd57db44faab45c50; target generator 7646242b36157e99c5d005ec6b2b3caee654a0450035467915f213b3bd8e5d1c; mixed target input 6951e3f04070b1a90176bb3a942ca6ef5ee7f7e6583d850c6e183f2f023280a0; final replay b2e65349bd14b4c08692a9a149b25666c8622b7fef1f03d14f0fd8b2392cdedd. Counts are repeated by explicit assertions on both selectors.

A prototype restricted to six unique and two triple cells completed first (capture b064eaf944ba45f69cb54fd5717f4dbc). An attempted expanded run covering both distributions exceeded the connector execution window after completing the two five-plus-one representatives; their readback is capture 90ee287eb5e14bf282b4d6bdc531998c. The broader attempt supplies no exclusion of the three-plus-two profile. The completed scope was then isolated in the exact final source, replayed to normal completion, and both bounded outputs compared byte-for-byte to the earlier completed outputs. No timeout-based inference.

## 4. Boundary

Relative to #1670, this is the first exclusion in the twelve-low regime and handles genuine overlaps among low packets, not just disjoint supports. Still open: the 011122 profile with twelve potential lows, larger multiplicities, exponent-one packet regimes, all other unclosed d=2 sectors, and d=1. The seven full sectors are unchanged and the unrestricted interval remains [7,8]. Next shard the four three-plus-two representatives by canonical J orbit and use the same exact signed support envelope, preserving the common phase and histogram; then return to the one-dimensional common kernel. No claim promotion or novelty assertion.

Boundary: DET3_SEVEN_D2_RANK6_TWELVE_LOW_FIVE_PLUS_ONE_EXCLUDED__EXACT_OVERLAP_CARRY__THREE_PLUS_TWO_OPEN__SEVEN_OR_EIGHT_OPEN.
