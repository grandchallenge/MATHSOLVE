# SCC finite calibration: smaller common intersections and the unique-low maximal-feedback obstruction

2026-12-14. Direct continuation of #1649 (protected 08eaa34249373e8f75142a56bf2e57c0e99b0fba). Inspection base 544e9ed9d35727d37a26b1691e109845eef34446. Concurrent #1653 (protected 422a8986bbc440f3b104ed57f0ea1120a5d97994) already admits the transverse rank-six exclusion and a stronger rank-five transverse classification; reuse it, do not duplicate it. Fixed binary 3-by-3 determinant, unrestricted triangular XOR-AND histories with free affine operations. Non-reserved internal research.

**Theorem.** At seven gates, common feedback rank six and common intersection dimension two, the eligible label cosets cannot each contain precisely one potential exponent-two packet and no exponent-one packet. This is a complete subclass exclusion, not the whole (6,2) sector. In addition the exact lower-residue carry identities and constant-one common-normal rank-gap lemma below hold for every d=2 sector. The unrestricted interval remains [7,8].

## 1. Current common lift and the transverse endpoint

Use #1599, #1624 and #1631. The formal frequency space E has fourteen coordinates in seven operand pairs, with the nondegenerate alternating pair polar B. M has rank nine, K=ker M has dimension five, D has rank kappa, K0=K intersect ker D has dimension d, and R=rowspace D lies in V=ann(K0). The common syndrome-cell direction space W identifies with ker D/K0, of dimension 14-kappa-d, with dual V/R. The eligible inactive labels lie in the first six pairs, because the terminal gate must be active by minimality. Each cell is one coset of J=D(K), of dimension 5-d. The target scaled signed spectrum Z is 44,12,-4,4 at frequency matrix ranks 0,1,2,3, up to common affine shift and global sign. It is 4 modulo 8 everywhere; bit three (zero indexed) is 1+det3 after removing the common shift/sign. Its cubic symbol is unchanged by these adjustments.

For an eligible label I of weight w, let Z_I be the annihilator on K0 of the inactive pair coordinates, of dimension n, with polar radical dimension r. Its potential packet exponent is a=w+(n+r)/2. The ambient normal space N_I is the sum of the consistency relations on the zero pairs and the corrected residual radical forms (polar of a radical vector plus an inactive-coordinate form cancelling its restriction to K0). As proved in #1624, dim N_I=2a-d; the support normal space of a nonempty packet is its image in V/R. If the image has full ambient normal rank, the affine equations are independent and the support is necessarily nonempty. The sign is quadratic on support and its polar is B restricted to tangent lifts ann(R+A_I+B(Z_I,-)), where A_I consists of inactive coordinate forms. These identities include all affine offsets.

At d=0, kappa=6 the all-active label exists and projects injectively, producing an odd scaled coefficient. All other labels have even amplitude; contradiction. This is already protected by #1653, which also leaves just two rank-five d=0 types (equal nonempty singleton supports of normal rank zero or one). No new claim on those types here.

## 2. Exact d=2 lower-residue carry law

Now d=2. Every exponent is at least one. Exponent-one packets have zero ambient normal dimension, so every eligible such packet is nonempty and full on its cell (there are no consistency or residual phase equations after eliminating the K0 variables). Let n1 count these packets in a cell and p_i be their Boolean negative-sign functions. Exponent-two packets have normal dimension two; let s_j denote their support indicators and q_j the quadratic negative-sign function on each support, extended quadratically off support. Exponent-three packets have normal dimension four and support indicators t_k. Higher exponents do not contribute modulo 16.

Bit one of Z vanishes, so n1 is even in every cell. With c=n1/2, the following integer expression holds modulo four:

$$
Z/4=c-\sum_i p_i+\sum_j s_j-2\sum_j s_jq_j+2\sum_k t_k .
$$

Indeed each full packet is 2(1-2p_i); each magnitude-four packet is 4s_j(1-2q_j); each magnitude-eight packet contributes 8t_k modulo 16. This accounts for actual signed carries. Let b_l be the combined list of p_i and s_j, all of Boolean degree at most two. Bit zero of Z/4 is one. Thus over F2:

$$
c+\sum_l b_l=1.
$$

The next bit is exactly

$$
\operatorname{bit}_1(Z/4)=
\binom c2+c\sum_l b_l+\sum_{l<m}b_lb_m+\sum_i p_i+\sum_j s_jq_j+\sum_k t_k .
$$

Here each s_jq_j is the negative-sign indicator extended by zero. This follows by replacing -p_i by p_i-2p_i before taking bit one of the integer sum. It is not a parity-only replacement of signed amplitudes.

Write beta_i for the quadratic exterior symbol of p_i, omega_j for that of s_j, gamma_j for the quadratic sign polar of q_j, and nu_k for the degree-four symbol of t_k. If the projected support normal rank of s_j is two then omega_j is its exterior volume; otherwise it is zero. Likewise nu_k is the volume if projected rank four, otherwise zero. The degree-two identity is sum beta_i + sum omega_j=0. In the exterior algebra over F2 the divided square of a two-form beta is the four-form with coefficients Pfaffians of its four-index principal submatrices; it obeys (alpha+beta)^[2]=alpha^[2]+beta^[2]+alpha wedge beta. Every decomposable two-form has divided square zero. Hence the degree-four part of the carry sum is the sum of the divided squares of the beta_i, since the sum of all quadratic symbols is zero. The determinant bit is cubic, so we obtain the exact quartic cancellation requirement

$$
\sum_i\beta_i^{[2]}+\sum_j\omega_j\wedge\gamma_j+\sum_k\nu_k=0 .
$$

If a sign extension is changed, omega_j wedge gamma_j is unchanged: for codimension two, two extensions agree on the support, so their top quadratic difference contains a normal factor. At lower codimension the corresponding degree-four term is zero. All forms are on the SAME W. These two equations eliminate the arbitrary affine sign offsets at top degree and are useful for all remaining d=2 sectors. They are necessary constraints, not a full signed solution or proof that passing them is sufficient.

### Constant-one rank gap

On a cell with no exponent-one packet, let m be the number of potential exponent-two packets, including packets whose support may turn out empty. Odd residue requires the XOR of all their support indicators to be one. Each indicator is a product of two affine forms with linear parts the images of a basis of its ambient normal space (also valid when equations become dependent or inconsistent). Let L be the span of all these projected normal spaces. Then

$$
\dim L\le m-1.
$$

Proof: the simultaneous affine map to F2^(2m) defined by those affine forms has image an affine flat of dimension dim L on which the split quadratic q(u,v)=sum u_i v_i is constantly one. Its direction is totally isotropic, so has dimension <=m. Equality would give a Lagrangian direction. On its cosets there is exactly one on which q is constant (nondegeneracy of the polar and affine restriction of q on the direction). Every other coset has balanced sign, and the global signed Gauss sum is +2^m. Consequently the constant coset has q=0, not q=1. This contradiction proves the strict rank gap. It is stronger than vanishing of the summed quadratic symbols alone. In ambient terms, the sum of the m normal spaces must intersect the common R in dimension at least dim(sum N_I)-(m-1). The bound is sharp for an arbitrary affine map (one pair fixed to (1,1) and one coordinate fixed to zero in each remaining pair). It applies regardless of offsets and actual signs.

## 3. Complete maximal-feedback unique-low subclass

Specialize kappa=6,d=2. Then every inactive label in F2^6 is eligible, J has dimension three, and there are eight cells of common dimension six. Consider the subclass in which each J-coset contains exactly one exponent-two label and no exponent-one labels. The unique magnitude-four packet must have full support in every cell by the constant-one residue, so its ambient normal two-space lies in R. Thus S, the sum of these eight normal spaces, is contained in R.

For each of the seven pairs the restrictions on the two-dimensional K0 dual span one of five spaces: zero, three lines, or the whole plane. Invertible binary changes of pair basis preserve the common polar and zero-pair equation, modifying only affine phase. Choose a canonical ordered basis of each space with zero padding. Permute the first six pair restriction spaces into sorted order; the terminal pair remains distinguished. This is a relaxation of chronology, not an assumption that the reordered pairs form a valid circuit. Rank six forces a nonzero terminal-only row in R: the sixth gate-output coordinate of D can occur only at the seventh pair, and must be nonzero. Therefore the terminal restriction space has rank at most one. The seven spaces jointly span the two-dimensional dual. There are 800 sorted profiles under these conditions (we do not quotient by a common GL2; duplicate profiles harmless). Enumerate all 1395 three-spaces J, their eight cosets, and all exponents by the exact Gauss formula. The normalized profile/label count is 1116000; 3072 meet the stated subclass.

A source pair must be zero on all rows of R, so choose each of the six possible nonterminal source positions with S zero there. Define V0 to be ann(K0) with its two source coordinates zero. Adjoin each nonzero terminal-only form in V0 to S. The exact replay checks that all resulting candidate common spans have rank five or six. Enumerate all rank-six extensions inside V0 (rank-five extensions by every nonzero class in V0/S; a rank-six span is already complete). This is exhaustive and imposes no additional chronological restriction. The 285696 profile/J/source/terminal-labelled rowspaces include duplicates; they are not counts of actual circuits.

## 4. Shared cubic and quadratic coefficient obstruction

On each cell in this subclass bit one of Z/4 is the quadratic low sign XOR the magnitude-eight support indicators, with no carry. All higher packets vanish in this bit. Use a common linear section of ker D/K0 as six coordinate directions. For each exponent-three label compute its projected normal space and every affine coset indicator in the common coordinates. If projected rank is four, a nonempty support is mandatory, its quartic symbol is fixed, and its possible cubic symbols lie in the affine hull of the cubic coefficients of those cosets. If projected rank is three, grant both empty and nonempty support, hence the span of its cubic volume. At lower rank its cubic symbol vanishes. These relaxations include arbitrary offset choices independently; no actual common phase is discarded in an exclusion.

The quartic sum must vanish and the cubic symbol must be the SAME on all eight cells because the target has global degree three. Intersect the eight affine cubic envelopes by exact binary equations in twenty coefficients. In every one of the 285696 candidate banks the quartic is zero and the intersection is exactly the zero cubic. This forces the target's common six-space to be cubic-free. The protected complete 788035 constraint-space, 68-orbit census used in #1637 verifies precisely the row/column compression orbit (representative (1,2,4), orbit size 14). The new Python regression checks this fact directly against the pinned orbit generator.

In row-compression coordinates W consists of two free rows, with the missing row supplied by the three syndrome coordinates. For fixed syndrome s, determinant is the bilinear pairing of the two rows with s via the cross product. The corresponding quadratic polar has rank zero at the single zero syndrome, rank four at every other syndrome. The three derivative polars in independent syndrome directions have common radical zero: a pair of row directions annihilating all their mixed pairings must have both rows zero. Equivalently the exact three-dimensional pencil of cross-product alternating forms has no common kernel. These properties are invariant under row/column changes, common coordinate basis change and affine syndrome translation.

Compute the actual low sign polar in each candidate cell using the tangent-lift law, choosing for each basis vector of W a lift differing by K0 that has inactive coordinates zero and is orthogonal to Z_I. Evaluate B on the lifts. Add the affine hull of the degree-two through degree-four coefficients of all magnitude-eight indicators (all offsets, and also empty support if projected rank is below four). Impose zero degree-three/four part by exact elimination, retaining an affine envelope for quadratic coefficients. This step handles Boolean reductions from overlapping linear forms directly by ANF, rather than assuming that lower-degree coefficients of affine flats are exterior volumes. The resulting envelopes contain every actual quadratic symbol even though the offsets may not be jointly realizable.

The local rank demand (one rank-zero cell and seven rank-four cells) leaves 258048 banks. For each, impose one affine family in the three syndrome coordinates, q(s)=q0+s1 q1+s2 q2+s3 q3, on all eight cell envelopes simultaneously. There are sixty binary coefficients; the least representatives of J-cosets are checked to form a common linearly indexed complement, and any common affine translation is absorbed by q0. Compute a particular solution and all homogeneous directions of this exact affine system. Contract the three derivative forms over the entire solution space. Every one of the 258048 banks has a common radical of dimension two for these derivatives, even allowing ALL solutions. This contradicts the zero common radical of the target compression pencil. All banks are therefore excluded. It is the comparison of one affine family across cells, not the local possibility of four-rank polars, that yields the contradiction.

| Exhaustive stage | Count |
|---|---:|
| Sorted pair profiles | 800 |
| Profile/J tests | 1116000 |
| Unique-low-per-cell profiles | 3072 |
| Source choices | 6144 |
| Terminal-line choices | 9216 |
| Common rank-six extensions | 285696 |
| Common cubic forced zero | 285696 |
| Local quadratic rank compatible | 258048 |
| Affine quadratic families | 258048 |
| Common radical zero | 0 |

## 5. Reproduction and boundary

From research/SCC-001:
    g++ -O3 -std=c++17 det3_six_cell_orbits.cpp -o /tmp/det3_six_cell_orbits
    PYTHONDONTWRITEBYTECODE=1 python3 det3_seven_d2_carry_replay.py /tmp/det3_six_cell_orbits
    g++ -O3 -std=c++17 det3_seven_d2_unique_low_replay.cpp -o /tmp/det3_seven_d2_unique_low
    /tmp/det3_seven_d2_unique_low

The Python stage reuses exact predecessor binary arithmetic, tests the signed carry identity on actual triangular feedback lifts with d=2, the divided-square law on quadratic controls, all half-dimension affine flats in up to six split-quadratic coordinates, sharp lower-dimensional positive controls, and the compression geometry. These are regressions for symbolic universal laws, not exhaustive circuit enumeration. The C++ stage is the full finite necessary-envelope exclusion of the stated subclass. Exploratory quadratic/low-rank tests on broader d=2 profiles had survivors and do not establish an exclusion; they are not needed by this proof. No timeout or failed solver used.

The transverse maximal rank is already excluded by #1653; both rank-five transverse types remain. The new result removes the unique-low-per-cell subclass at (6,2), not other (6,2) profiles. Eight feasible full sectors remain: (3,2), (4,1),(4,2), (5,0),(5,1),(5,2), (6,1),(6,2). The next bounded target is all-cell use of the d=2 quadratic/quartic carry constraints and constant-one rank gap, including multiple low packets and their actual shared phases; do not enumerate independent local sign fits. No new framework, external claim promotion or asymptotic result.

Boundary: DET3_SEVEN_D2_EXACT_SIGNED_CARRY_LAW__CONSTANT_ONE_NORMAL_RANK_GAP__KAPPA6_D2_UNIQUE_LOW_PER_CELL_EXCLUDED__OTHER_SMALL_D_SECTORS_OPEN__SEVEN_OR_EIGHT_OPEN.
