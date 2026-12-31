# SCC finite calibration: complete transverse seven-gate exclusion

2026-12-15. Direct SPS continuation of protected #1653, DET3_SEVEN_GATE_TRANSVERSE_COVER_RIGIDITY.md (merge 422a8986bbc440f3b104ed57f0ea1120a5d97994). Inspection base b2ffe017a927491e0939188008f1018860976c73. Fixed exact Boolean order-three determinant with free affine operations and unrestricted triangular AND histories. Internal mathematical research; no certification promotion.

**Theorem.** No seven-AND realization of det3 has common frequency/feedback kernel intersection dimension zero. In conjunction with the protected d>=3 exclusion, every seven-gate realization has d=1 or d=2. The unrestricted interval remains [7,8].

## 1. Shared coordinates and phase

Use the actual common signed lift and the protected classification of #1653. The formal frequency space has fourteen coordinates in seven pairs. M has rank nine, K=ker M has dimension five, D is the strictly triangular feedback map into the six nonterminal output coordinates, and Q=ker D. The intersection dimension d=dim(K intersect Q) is assumed zero. The target scaled signed spectrum Z=2^7 W_det is 44,12,-4,4 on matrix ranks zero through three, up to a common affine frequency translation and overall sign. Thus Z=4 modulo 8, and bit three has determinant cubic symbol. The lower feedback-rank theorem requires kappa>=3; dimension gives kappa>=5 when d=0. Rank six is already excluded by the odd all-active packet in #1653. At rank five, #1653 forces the unique nonzero left relation f=e_i+e_j among feedback rows, neither position a source. Put A={i,j}. The eligible labels I satisfy f dot I=1, so each contains exactly one member of A. The two singleton packets have identical nonempty support S, with common pair-coordinate normal space E_i=E_j of dimension zero or one. The pair-coordinate spaces E_k are images of their two raw coordinate forms in Q^*. Their sum is Q^* of dimension nine. The terminal loss delta_7>=1, so dim E_7<=1. At least one noneligible nonterminal source s has D_s=0; E_s is an independent full two-plane.

Since d=0, M restricts to an isomorphism from Q onto frequency directions; all flag fibres are translates of Q by fixed vectors in K, and project bijectively. Choose an affine section z(x) on one reference flag. For each eligible I there is a unique h_I in K satisfying the flag difference, and its lift is z(x)+h_I. D restricted to K is an isomorphism onto im D. Consequently h_I+h_(I+f) is a single fixed vector h, independent of I. The flag-dependent zero-pair conditions determine the packet support. On its support the contribution is 2^|I| times the common quadratic sign. Gauge the entire signed spectrum by the reference sign (-1)^q(z(x)), where q is the common quadratic phase, with alternating polar B the direct sum of the seven standard pair forms. In this gauge each packet has affine negative-sign bit

$$
p_I(x)=q(z(x)+h_I)+q(z(x)).
$$

The difference p_I+p_(I+f) has linear part B(z(x),h), common to all paired labels. Affine phase terms do not alter that linear part. The gauge preserves the lower residue Z=4 modulo 8. Because Z/4 is odd, negating it complements its bit one (zero-indexed), hence the gauge changes bit one of Z/4 only by a quadratic function. Its degree-three symbol is still the determinant cubic H, in common frequency coordinates. All claims below about this cubic may therefore be made in the gauge.

## 2. Full singleton support: two impossible short codes

Suppose dim E_i=dim E_j=0. Let delta_k=2-dim E_k as in #1653. The common relation budget is sum delta_k<=5. The two eligible losses are two each, and the terminal loss is at least one, so the losses saturate rank five. By the direct-sum lemma of DET3_FEEDBACK_RANK_EXCLUSION.md, D has only three nonzero pair images U_i,U_j,U_7 of dimensions two, two, one, respectively, in direct sum. For clarity: each pair image has an independent complement to its intersection with the sum of the others, of dimension delta_k. At saturation these complements span the entire image and each pair image equals its own complement, since any component in another summand would violate the independence of that summand from the other pair images. Thus the four noneligible nonterminal pairs have D_k=0, and their four two-plane coordinate spaces and the terminal line are independent in Q^*. The two eligible pair coordinates vanish on Q.

Relabel i<j in the actual chronology (no gate reordering). Since row i equals row j by f, all pair columns at positions <=j have both of these entries zero. Their other nonzero entries have row index <j. The four-dimensional sum U_i+U_j therefore lies in a space of dimension j-2, forcing j=6. Its dimension then equals the dimension of the coordinate subspace W spanned by e_k for the four noneligible nonterminal positions. In particular

$$
U_i\oplus U_j=W.
$$

For any subset L of the four noneligible positions, compare the label {i}+L with the full singleton {i}. Its change in flag is v=sum_(k in L)e_k, in W. The eligible i-pair coordinates are forced by the projection of the flag on the indispensable summand U_i. They vanish for the singleton by hypothesis, so the packet is viable exactly when the projection of v to U_i vanishes, equivalently v in U_j. The noneligible coordinates impose no further consistency conditions since their full two-bit spaces are independent. Likewise {j}+L is viable exactly when v in U_i. For nonempty L both cannot be viable; if one is viable, its support is the affine point condition in each of the |L| independent two-bit groups, of codimension 2|L|. These viability statements use the same actual flag and direct summands; no independent affine choices of the eligible zero coordinates are made.

Write a,b for the two full singleton affine sign bits after the common gauge. In units of Z/4 their combined contribution is 1-a-b as an integer. Each viable double contributes a signed unit, and each viable triple contributes a signed two. Larger weights do not affect the first two bits of Z/4. Its parity must be one. Thus the sum modulo two of double indicators equals a+b. For each noneligible k, at most one of its two double labels is viable, by the preceding membership criterion with v=e_k. Its quadratic leading symbol, if viable, is the volume of its full two-plane. The four such volumes are independent on Q. Hence the affine right-hand side forces no viable doubles, equivalently neither U_i nor U_j contains any weight-one vector in the four-coordinate W. It also forces a=b.

Now bit one of Z/4 is a plus the XOR of the viable triple support indicators. For each pair k,l of the four noneligible positions, at most one such triple is viable, by the criterion with v=e_k+e_l. Its quartic leading symbol is the product of the two independent two-plane volumes. The six quartic symbols for the six choices are independent. Since bit one has degree three, none can be present. Therefore neither U_i nor U_j contains any weight-two vector.

This is impossible: a two-dimensional subspace of a four-coordinate binary space has three nonzero vectors. If every nonzero vector had weight at least three, the sum of two distinct ones would be nonzero of weight at most two. Equivalently a binary linear [4,2,>=3] code cannot exist. This excludes the full-support type. The proof only needs lower residues and the absence of quartic target terms, not any assumed cofactor materialization or exhaustive circuit enumeration.

## 3. Common hyperplane: a terminal-only direction is forced

Now dim E_i=dim E_j=1. Write L for their common line in Q^*. The common singleton support S is one affine hyperplane, and S' its complementary parallel hyperplane. Work on S' first, where both singletons are absent. The eight-dimensional direction space T is the annihilator of L in Q. Denote the images of the coordinate spaces in T^*=Q^*/L by bars. The four noneligible nonterminal groups include the independent source, a full two-plane independent of every other projected group, because its raw coordinate pair is an independent summand already in Q^*. Let P be the span of the three other noneligible nonterminal projected spaces. Then dim P<=6. Since the terminal projected space has dimension <=1 and the source contributes two,

$$
8\le 2+\dim P+1.
$$

Thus dim P is five or six. If six, the three spaces are independent full two-planes; together with the source they span T^*. On S', every double packet fixes the coordinates of one noneligible group, since its eligible pair conditions are constant on S'. Each group has at most two double labels, so its sum of indicators is an XOR of at most two point indicators on four points. No such function is constant one. The target parity requires the sum of these four group functions to be constant one, impossible on independent groups: each must be constant, and none can be one. Therefore dim P=5. Equality in the dimension bound implies that the terminal projected line is nonzero and independent of all nonterminal spaces. There exists a nonzero t in T annihilating every nonterminal coordinate form, with nonzero terminal coordinate value. In formal coordinates t is supported solely in pair seven. It is a genuine direction in Q (and M(t) is nonzero by d=0).

All packet indicators on the whole frequency space are invariant along t, not just on S', since all inactive coordinates are nonterminal and every label uses a fixed affine translation of Q. This invariance includes empty packets. The three non-source group spaces on S' have dimensions summing to at most six and spanning dimension five; their total relation defect is at most one. The independent source adds no defect.

## 4. The common phase forces an impossible contraction radical

Return to S, where both singletons are full on that hyperplane. Let a,b be their affine sign bits in the common gauge. In units of Z/4 the combined singleton contribution is 1-a-b. Modulo two, all other contributions are the sum of double indicators. These indicators are invariant along t. The parity requirement therefore forces a+b invariant along t on S. Since the linear part of their difference is B(z(x),h), this gives

$$
B(t,h)=0.
$$

This is a constraint on the actual COMMON translation h, not only on the singleton sign pair. For every group k, the two affine double sign bits p_(i,k),p_(j,k) have the same directional coefficient along t. They may otherwise differ, and either support may be empty. This equality holds on S' too, because affine sign functions have constant derivatives.

On S' write s_(i,k),s_(j,k) for the two double support indicators. Each is zero or the indicator of one affine point in the projected pair-coordinate values, of dimension <=2. Define g_k=s_(i,k)+s_(j,k) over F2. Their total XOR must be one on S'. We claim every g_k has degree <=1. For rank at most one this is immediate. For rank two its degree-two symbol is either zero or the volume of that two-plane (an odd number of nonempty point indicators). A nonempty sum of these volumes cannot vanish: one volume is nonzero; for q>=2 chosen planes their formal disjoint-pair alternating sum has rank 2q, and pulling back along their common coordinate map loses at most two ranks since the relation defect is at most one. The resulting rank is at least 2q-2>0. The source space is independent and does not increase the defect. This proves the claim from the constant parity. The estimate follows by restricting a bilinear form to a codimension-one space, which removes at most one row and one column of its matrix in an adapted basis.

On S' there are no singleton contributions. Modulo four, the gauged integer Z/4 is the sum of signed units for double packets and twice the triple indicators; the sign of the latter is irrelevant modulo four. All support indicators and their ordinary carry terms are invariant along t. In the next bit the only possible variation along t is the negative-sign contribution of the doubles. If lambda_k is the common directional coefficient of the paired affine sign functions at group k, the directional derivative of bit one along t is therefore exactly

$$
\sum_k\lambda_k g_k.
$$

One can also obtain the formula by subtracting the signed sums at the two points: a flipped signed unit changes by two modulo four on its support; the total remains odd, so its bit-one change is the resulting difference divided by two modulo two. The expression has degree at most one by the preceding claim. Thus the cubic symbol of the restricted target on S' has a nonzero contraction radical (the direction t). The quadratic common gauge changes this derivative by at most an affine function and cannot affect the contradiction.

But the determinant cubic restricted to EVERY affine hyperplane has zero contraction radical, by the exact protected hyperplane geometry in DET3_FOUR_SOURCE_NESTED_EXCLUSION.md. This statement is invariant under frequency translation, choice of coordinates and affine hyperplane offsets. The new replay independently rechecks it by constructing the third Boolean difference from the 512 determinant truth values and testing the injectivity of each restricted contraction map on all 511 hyperplane direction spaces. Therefore S' cannot have the required restricted cubic. The common-hyperplane type is excluded.

This argument uses the parity on one hyperplane to force phase compatibility on its parallel complement. Matching the two cells independently could miss the constraint entirely.

## 5. Verification and disposition

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/det3_seven_transverse_complete_replay.py. Exact finite checks cover all 560 ordered complementary two-plane splits of the four-coordinate space (54 avoid weight one, none avoids weight two as well), all 16 individual and 96 paired support offsets for the independent two-bit volumes, all 83750 abstract group support configurations for independent ranks (1,2,2), independent ranks (2,2,2), and the one-relation ranks (2,2,2) geometry (both affine offsets), including all 194 constant-one covers. The latter have affine group XORs, as proved symbolically. There are 28 seeded signed derivative regressions, eight singleton parity checks and 511 complete target hyperplane radical checks. The finite group test omits the independent source, whose XOR must be constant zero on S' since it cannot give constant one; its paired sign derivative is then zero. The symbolic proof covers arbitrary signs obeying the common phase and all supports, not just the seeded regressions. No solver timeout or circuit sampling used as an impossibility inference.

CHAD capture f9865d12a0dd440ba21452cd495d92c1 PASS. Python SHA256 a0979fcd0d745749f1c165bd1ed4a32bd0175a752f993d9b6c61a1e4328ed019, JSON 236dcd8aad23e9a5745fe0055c35e80d09c44f4e80179ca7af46fd5e2b7ec9a6.

Together with #1653, no d=0 sector remains. With #1649 and the preceding d>=3 exclusions, every seven-gate history requires d in {1,2}. The remaining full sectors are (3,2), (4,1), (4,2), (5,1), (5,2), (6,1), (6,2); the last already has the unique-low-per-cell subclass excluded by DET3_SEVEN_GATE_D2_CARRY_UNIQUE_LOW.md. The seven-gate budget remains open. Next seek analogous paired-phase constraints with nontrivial lift kernels, especially d=1 where the Gauss sum is controlled by a single common direction. The proof here relies on injectivity on each flag and must not be transferred unchanged. No general framework or public exposition.

Boundary: DET3_SEVEN_ALL_TRANSVERSE_EXCLUDED__FULL_SUPPORT_SHORT_CODE_OBSTRUCTION__HYPERPLANE_COMMON_PHASE_TERMINAL_RADICAL__D_ONE_OR_TWO_NECESSARY__SEVEN_OR_EIGHT_OPEN.
