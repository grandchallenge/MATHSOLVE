# SCC finite calibration: mixed-trilinear obstruction for six unique-low and two double-low cells

2026-12-15. Direct continuation of #1660 (protected a70a8d065a33d7004f6c0fe254386f0ba15ee8e8); #1665 (protected c50b07f7a5322ba65afbf9e2bf957e64c93f90a3) already closes d=0. Inspection base 732195e6fa6345c4eeb1ee8933b198d032839528. Fixed exact binary 3-by-3 determinant, unrestricted triangular XOR-AND histories with free affine operations. Internal research under current GCL functional separation policy.

**Theorem.** At seven gates with common feedback rank six and common intersection dimension two, no realization has six syndrome cells with one potential exponent-two Gauss packet each, two syndrome cells with two potential exponent-two packets each, and no exponent-one packets in any cell. This excludes the complete multiplicity pattern (1,1,1,1,1,1,2,2). The whole (6,2) sector is not excluded.

## 1. Exact structural reduction

Use the actual common lift, corrected normal and tangent laws of #1624, #1631 and #1660. E has fourteen formal operand frequencies, paired alternating form B, rank-nine raw projection M, rank-six triangular feedback D, two-dimensional common kernel K0=ker M intersect ker D, R=rowspace D, V=ann(K0). The common cell direction W=ker D/K0 has dimension six. All 64 inactive labels are eligible, J=D(ker M) has dimension three, with eight cosets. The last gate is active by minimality. The potential packet exponent is a=w+(n+r)/2, where w is inactive label weight, n is the dimension of the zero-pair kernel in K0, r its polar radical dimension. Its ambient support normal N_I has dimension 2a-2; nonempty support normal is the image modulo R. If that image has full ambient rank, the support is necessarily nonempty. The sign polar is the common pair polar on tangent lifts with inactive coordinates zero and orthogonal to the zero-pair kernel. The target scaled spectrum Z is 44,12,-4,4 according to matrix rank, up to a common translation and sign, and Z=4 modulo 8. Bit one of Z/4 has determinant cubic symbol.

No exponent-one label means every nonterminal operand-pair restriction on the dual of K0 has rank <=1 (a rank-two singleton would have a=1). The terminal restriction also has rank <=1 because full feedback rank forces a nonzero terminal-only row in R. Thus the two-dimensional K0 is isotropic for B. Its restriction profile consists of zero spaces and the three lines in a two-dimensional binary dual. By independent invertible pair changes we use canonical coordinate restrictions (0,0), (1,0), (2,0), (3,0), with the integers encoding the three nonzero covectors. Changes preserve the polar and zero-pair conditions, permitting arbitrary affine phase corrections.

The exponent-two labels are exactly the empty label, each singleton at a nonzero restriction, and each double with two distinct nonzero line restrictions. If the multiplicities of the nonterminal lines are a,b,c (including zero multiplicities), put h=a+b+c<=6. Their number is 1+h+ab+ac+bc=10. By elementary enumeration of partitions of h<=6, the only possibilities up to permutation of the three lines are (2,1,1) and (4,1,0), with two and one zero positions respectively. The terminal may have zero or any line restriction. A nonzero common kernel vector supported in one operand pair is impossible: it is an exact raw-plus-feedback linear relation between the two actual affine operands of that gate, modulo constants. Their product then belongs to the previously available affine span, so substituting removes the gate and contradicts the protected six-gate exclusion. In the (4,1,0) profile this rules out a terminal zero or majority-line restriction, since the kernel direction annihilating the majority would then be supported solely on the minority pair.

We may change basis of K0, permute the first six pairs (forgetting chronology until necessary source/terminal conditions), and preserve the distinguished terminal pair. Exactly five representatives remain:
    001123 | 0
    001123 | 1
    001123 | 2
    011112 | 2
    011112 | 3
The minority line alternatives in the first profile are equivalent. The first six pair permutations fixing the representative restrictions preserve every normal, polar, cell and rank condition. It suffices to enumerate the 1395 three-spaces J modulo those permutations. The code scans all 296 sorted rank-two line profiles, selects these five representatives, and selects the lexicographically least sorted J in its orbit under the within-identical-line pair permutations. This reduction does not assert that reordering actual gates preserves a triangular circuit; it uses necessary conditions invariant under that reordering, including existence of some source pair. It may leave duplicate equivalent profiles, which cannot invalidate an exclusion.

## 2. Common low-support geometry

On each cell the XOR of all magnitude-four support indicators equals one, by the target residue and absence of exponent-one labels. With one label its support is full, so its entire ambient normal two-space belongs to R. With two potential labels their supports are complementary, allowing empty/full. Since both are affine flats if nonempty, the possibilities are exactly one full and one empty, or two complementary hyperplanes. Indeed two nonempty proper affine flats covering a cell must both have half its size. An empty support cannot have full ambient normal rank; for a full support its image has rank zero, and its partner must have image rank zero or one if empty.

**Important refinement for the empty/full possibility.** The rank gap of #1660 bounds the joint projected normal span by one even if one packet is empty. Consequently an empty packet may have rank one while the other is full. This possibility must be included in the common rowspace enumeration and in the affine coefficient envelope. A rank-zero packet can be full or empty according to its affine constants. A rank-one image can be empty if its two ambient equations become inconsistent. The corrected implementation grants all such cases rather than inferring equality of both projected ranks solely from complementary supports. For two zero-image normal spaces both entire spaces belong to R. For one zero and one rank-one image, adjoin the full normal two-space and each possible nonzero intersection line of the other normal two-space. For two rank-one images, choose one nonzero intersection vector in each normal two-space and adjoin their representatives' sum to force the images equal. These branches exhaust the joint rank-at-most-one possibilities, also allowing overlaps between the relaxed branches. Together with all unique-low normals, each possible source condition and each nonzero terminal-only row, extend the forced span to dimension six inside the permitted source-annihilating subspace of V by all nonzero quotient classes recursively. Check the joint rank gap again at completion. Canonical row reduction deduplicates the rowspaces for each normalized profile/J. No actual chronological ordering is assumed.

## 3. Mixed trilinear invariant

Let H be the degree-three symbol of the determinant and T its symmetric alternating mixed third difference over F2. For any nonzero matrix direction a, the kernel of the map b -> T(a,b,-) on all nine matrix coordinates has dimension 5,3,1 when matrix rank is 1,2,3 respectively, by protected mixed kernel geometry. Therefore on every six-dimensional subspace W, no nonzero a in W can satisfy T(a,b,c)=0 for every b in W and every ambient c. This is stronger than requiring a nonzero local cubic or a particular compression geometry: it applies to every six-space. If h is the common cubic restricted to W and q_s the quadratic coefficient form on cell s, then q_s=q0+s1 q1+s2 q2+s3 q3. The mixed contractions with the three complementary syndrome directions are precisely the polars q1,q2,q3. The common radical of h and these three polars must be zero.

An even stronger invariant records, for every nonzero a in W, the pair of ranks
    ( rank T(a,W,W), rank T(a,W,ambient) ).
Take their joint histogram, not the two marginals. The first rank is that of the alternating contraction on W; the second is rank of the six-input map to the full nine-dimensional dual. These values are independent of the common basis, complementary directions and affine translations. The Python target generator reuses the protected complete 788035 three-dimensional dual constraint spaces, 68 determinant-preserving row/column/transpose orbits. For every representative, compute the exact trilinear contractions by the mixed third derivative and Gaussian elimination. The histogram has 49 slots (ranks zero through six each), counts 63 nonzero directions, and the full set has 48 distinct histograms. This is a necessary test; matching a histogram alone is not sufficient for actual realization.

## 4. Replay scope

The executable builds generous affine coefficient envelopes, granting arbitrary affine supports and affine additions to the fixed quadratic sign on the support, and magnitude-eight indicators with empty support allowed unless full ambient normal rank forces nonemptiness. It imposes vanishing quartic coefficients and one common cubic plus a single affine family of quadratic coefficients across eight cells, with eighty binary variables (twenty cubic, fifteen quadratic base, three fifteen-dimensional quadratic derivatives). For each consistent family, a common radical across its entire affine solution space excludes it if positive-dimensional. Otherwise enumerate its entire finite affine solution set and check the exact target joint histogram. The target kernel bound also excludes any individual solution with nonzero mixed radical.

The full/empty case uses the fixed tangent quadratic of whichever projected rank-zero label is full; if both ranks are zero either may be full. The rank-one/rank-one case uses complementary halfspaces in both orientations, granting arbitrary affine changes to the signs. In all these cases the two supports are disjoint and exactly one is active at each point, so there is no carry among the magnitude-four packets. Higher exponent-three indicators supply the other bit-one terms. Affine hulls of their exact Boolean coefficients of degrees two through four deliberately enlarge the actual envelope. In particular empty rank-one companions are allowed even if actual offsets would prohibit them.

The preliminary equal-projected-rank census omitted the rank-one empty companion. This was caught in the logical audit, corrected as above, and fully replayed; the corrected branches did not change the distinct rowspace counts. An earlier unquotiented run exceeded its execution window and supplies no proof evidence. The final exact staged sources at 7ccff1bcabf40029f39ba6d9f39d977c9526b084 completed all five representatives.

| Representative | J orbits | Common banks | Entire-family zero-radical pass | Individual affine assignments | Individual zero-radical pass | Target histogram match |
|---|---:|---:|---:|---:|---:|---:|
| 001123 / 0 | 72 | 11736 | 0 | 0 | 0 | 0 |
| 001123 / 1 | 72 | 3960 | 0 | 0 | 0 | 0 |
| 001123 / 2 | 72 | 3960 | 0 | 0 | 0 | 0 |
| 011112 / 2 | 34 | 1438 | 736 | 1028096 | 96768 | 0 |
| 011112 / 3 | 34 | 1438 | 736 | 1028096 | 96768 | 0 |
| Total | 284 | 22532 | 1472 | 2056192 | 193536 | 0 |

All 22532 common banks admit a relaxed common cubic/quadratic affine family after the quartic check. The first three representatives fail the common radical requirement over the entire affine family. For each of the remaining types, the nonexcluded families have affine dimensions 7 (224), 9 (224), 10 (96), 12 (192), so their solution sets are completely enumerated. Every individual assignment with zero mixed radical has a joint histogram outside the 48 exact target histograms. This proves the stated exclusion.

## 5. Replay, material evidence and boundary

From research/SCC-001:
    g++ -O3 -std=c++17 det3_six_cell_orbits.cpp -o /tmp/det3_six_cell_orbits
    PYTHONDONTWRITEBYTECODE=1 python3 det3_seven_d2_mixed_targets.py /tmp/det3_six_cell_orbits > /tmp/det3_mixed_targets.txt
    g++ -O3 -std=c++17 det3_seven_d2_two_low_replay.cpp -o /tmp/det3_two_low
    /tmp/det3_two_low 0 < /tmp/det3_mixed_targets.txt
    /tmp/det3_two_low 1 < /tmp/det3_mixed_targets.txt
    /tmp/det3_two_low 2 < /tmp/det3_mixed_targets.txt
    /tmp/det3_two_low 3 < /tmp/det3_mixed_targets.txt
    /tmp/det3_two_low 4 < /tmp/det3_mixed_targets.txt

Compare the last output with det3_seven_d2_two_low_replay.txt. The included predecessor main is renamed and never called; the compiler may warn about its implicit return. The final executed C++ SHA256 is f42a1520929a62113b6b94411056d7147a39102efe6b64c348d157baf1a5394c; target generator 7646242b36157e99c5d005ec6b2b3caee654a0450035467915f213b3bd8e5d1c; target input 6951e3f04070b1a90176bb3a942ca6ef5ee7f7e6583d850c6e183f2f023280a0; final concatenated replay f4febc0429ee4e936d0a902d8f9b8bb3406fed17ce00e7b547920b6d13125c95. Complete corrected executable captures e61d2fe69ab245f1a6a3ba6990dd2747 (0..2), 85252e52a71845fa9e05c38aee581027 (3..4). Target generation e582f9b3b29f4854925df64771561004. Predecessor source bytes reconciled at 5c533bdbac684fdb88e167b4595215e4. Both runs completed normally. Only the corrected evidence supports the full exclusion.

This advances the common-cell argument from a forced-zero cubic to the actual nonzero cubic regime. It does not exclude other packet multiplicities at (6,2), exponent-one packets, other d=2 ranks, or d=1. Seven full sectors remain open, and the unrestricted interval remains [7,8]. Next apply the same mixed-trilinear histogram, with correct signed carry equations and full/empty possibilities, to larger multiplicities and the d=1 common radical phase. No new general framework or public claim promotion.

Boundary: DET3_SEVEN_D2_SIX_SINGLE_TWO_DOUBLE_PATTERN_EXCLUDED__CORRECTED_EMPTY_COMPANION_COVERAGE__JOINT_MIXED_TRILINEAR_HISTOGRAM__D_ONE_OR_TWO_REMAIN__SEVEN_OR_EIGHT_OPEN.
