# SCC-001: common radical phase excludes rank-three k=1

Internal author-derived result: symbolic reduction and exhaustive finite relaxed-profile census, not certification or novelty claim. Starting base fa5a0d4ea93b73f2399fe87409d1a104a82ebe4d. Continues #1643 (1d920d3b58c39aa3afd51022d6e9b6bace16febc), RANK_THREE_EXCESS_OVERLAP, RANK_THREE_EDGE_PARTITIONS, RANK_THREE_AFFINE_SUPPORT, RANK_THREE_SMALL_KERNEL and SPECTRAL_STRATA. Same sixteen-input switched-bent XOR target, ten ANDs, arbitrary triangular reuse, free affine operations. Excludes rank-three common-kernel-dimension-one, not rank three entirely. Numerical [10,16] unchanged.

## 1. Common phase of residual envelopes

Use E=F2^20, D:E->V of rank three, U=ker D of dimension seventeen, M:E->F2^16 surjective, K0=U intersect ker M=span(z). Thus M(U) is the whole frequency space. Inactive flags form an affine three-space, zero absent. For label u the raw stratum consists of b with Db=u+b0 (V coordinates, b0 common offset) and zero pair coordinates on inactive set I. The sign is the common quadratic Q(b)=sum_i p_i q_i plus affine terms; polar B is the nondegenerate sum of pair forms. At scale 2^10 the raw preimage contributes (-1)^Q(b) 2^|I|. The target is +/-4 everywhere. These are the exact SPECTRAL_STRATA formulas.

Regenerate the preceding 3936 envelopes. Each has exactly one attainable singleton {j} of deletion loss two; its column span P_j is a plane, omitted-pair columns aggregate to a complementary line L, and every other retained pair has zero column span. All other attainable low flags have deletion loss zero; at most three others, at most two singleton others. Retained means in the union of ALL weight-one and weight-two flags, including unattainable ones. These properties are checked on every emitted envelope. U has zero coordinates at j since P_j is disjoint from the sum L of all other column spans. All other retained coordinate planes lie independently in U; z_j=0.

A touched smaller singleton (z nonzero at its pair) has one preimage per projected point and residue +/-2 on a hyperplane. Its nonzero normal is the local covector annihilating z on that pair. Distinct such normals remain independent on U/z because U contains their independent coordinate planes. Modulo four the touched singleton indicators must XOR to zero (all other packets are multiples of four). At most two can be touched; one cannot cancel, and two have different normals and cannot have equal supports. Thus z vanishes on every attainable singleton.

Put h=B(z,.) restricted to U. If h is nonzero, the distinguished singleton (a whole coset of U) has fibre agreement on exactly half the projected space. Every smaller untouched singleton has projected raw support a quarter. Its entire coordinate plane is a direct summand of U; since z vanishes there, h vanishes there. A nonzero h remains nonzero on the zero-coordinate complement, so agreement halves its support to one eighth. Each edge contributes modulo eight only when touched by z, then its loss-zero projected support has measure one eighth. At most three other packets occur. Their union with the distinguished half has measure at most seven eighths, insufficient for the required nonzero residue. Thus h=0.

By nondegeneracy of B and rank D, B(z,.)=fD for a unique nonzero functional f on V. Since z_j=0, f is the unique nonzero functional annihilating P_j, and takes value one on the generator of L. Therefore z touches precisely the nonzero receiving pairs outside j; it vanishes on every retained pair. On each stratum Q(b+z)+Q(b)=Q(z)+Q(0)+f(Db) is constant, with label difference f(u+v). All low edges vanish modulo eight. Smaller singletons, if signs agree, are distinct quarter-flats with independent local normal planes; at most two, their XOR cannot cover the space or be identically zero unless absent. The distinguished singleton must supply the whole residue four and every other attainable singleton must have disagreement, hence vanishes exactly. The necessary f(u+u_j)=1 test passes all 3936 envelopes. Progress is the radical and signed-spectrum constraint, not a modulo-eight exclusion.

## 2. Fourth spectral bit

The distinguished stratum gives full-support 4*(-1)^q(a) for a quadratic q (choose an affine section of its projection). Other singletons vanish exactly or are unattainable. An edge I has z zero on it, so contributes modulo sixteen only if its two signs agree, requiring f(u+u_j)=0. Then it contributes eight times its projected raw support indicator, sign immaterial. A weight-three stratum contributes eight times its projected indicator if touched by z, zero otherwise (untouched fibres have two signs). Higher weights vanish; zero absent. Let T be the XOR of these eligible edge and weight-three support indicators, omitting empty strata. The target sign g obeys

$$
4(-1)^{g(a)}\equiv4(-1)^{q(a)}+8T(a)\pmod {16},\qquad g=q+T\quad\text{over }\mathbb F_2.
$$

Any projected raw support is affine in the common quotient U/z, with homogeneous normal space contained in the restrictions of coordinate covectors on I to U, intersected with ann(z): take the annihilator of M(U intersect ann W_I), where W_I is the raw coordinate-row span. Coordinates at j vanish on U regardless of the offset. If J is the union of all potentially contributing flags, T depends on at most 2|J minus {j}| linear directions. This generous bound ignores attainability, quotient normal losses and offset correlations, but uses one actual U/z. Since q is quadratic, the quartic symbol of g equals that of T. A polynomial depending on r linear forms has degree-four exterior contraction rank <=r, by extending a basis of their span. Affine frequency shifts preserve this rank.

The literal block is f(x,y)=x dot y+(1+y_1)prod_(i=2)^4(1+y_i)+y_1 prod_(i=2)^4(1+x_i), two independent blocks XORed. Summing over x_1 gives dual sign block g(a,b)=a dot b+(1+a_1)prod_(i=2)^4(1+a_i)+a_1 prod_(i=2)^4(1+b_i). Each block's leading form is its switch wedged with the sum of two disjoint rest-triple volumes. Its seven contractions are independent; two blocks give rank fourteen. Replay independently evaluates all 65536 integer Walsh coefficients of the literal target, checks magnitude 256 and dual formula, performs binary Mobius inversion and computes contraction rank fourteen. The correction requires at least fourteen linear directions.

## 3. Restoring all high flags and necessary chronology

The previous census compressed positions absent from all low flags. Restore all compatible full affine flag profiles. Parameterize by three independent row coordinates, fixed types 2,4,8; each other gate has one of sixteen affine Boolean types (constant in low bit, slope in upper three), seven types sorted. This relabels positions without imposing chronology. Keep six through nine nonzero slopes, zero absent, nonempty low family; match sorted retained types and low labels to the preceding key. We enumerate even profiles that fail the old information-set test, a safe enlargement. The distinguished singleton label identifies its unique full pair j, all others in the low union have zero receiving span, and omitted aggregate is L. Duplicated types cannot cause ambiguity at a unique singleton. The old common offset is carried but not needed for the upper bound.

Let lambda generate L, S_P be positions whose row slope is nonzero on P_j, S_L positions whose slope takes value one on lambda. Strict triangularity forces all S_P before j; reject j in S_P. Every other receiver i is outside the retained union and not in S_L (no self-dependency). If j is in S_L and i is in S_P, then i<j<i, impossible. Remove these candidates too. Call the remaining set A. The three-receiver theorem requires at least two outside j; discard |A|<2. No assumption that any particular subset is realizable: the actual z support is contained in A. Include every weight-two flag with f(u+u_j)=0 and every weight-three flag meeting A. Their union J contains every actual correction support. Bound the essential dimension by twice the size of J excluding j. Only necessary chronology is used; no arbitrary ordering or new choice of feedback history.

## 4. Exact exclusion

Run `python3 research/SCC-001/rank_three_common_phase_replay.py`. It compiles the pinned C++ census in an isolated temporary directory, emits all 3936 envelopes in opt-in `1 overlap-envelopes` mode, asserts the common structure, and restores 10166 full profiles across 406 distinct keys. The 157856 envelope/profile extensions yield:

| Bound on correction dimension | Extensions |
| --- | ---: |
| Impossible receiver chronology | 48232 |
| 0 | 84784 |
| 4 | 22032 |
| 6 | 1368 |
| 8 | 1440 |

The maximum across nonrejected extensions per envelope is zero for 3880 and eight for 56. Without the receiver-chronology filter, 80 envelopes could reach fourteen or more directions (24 at fourteen, 56 at sixteen). With it none can. Since the target requires fourteen, all 3936 envelopes are impossible. Combined with earlier rank-three zero-present, zero-absent k=3,4 and k=1 exclusions, only k=2 remains at rank three. The k=2 census and ranks four/five remain open; no improvement to the numerical gate interval. This is a finite exhaustive necessary-condition proof, not sampled failure, actual circuit enumeration, a Lean certificate or an unrestricted ten-gate exclusion. The nine predecessor modes are preserved. Initial exploratory capture baa23e579afe4e10a0dcb7f6a30cb0f0; exact committed replay required separately. No change to canonical constructive SCC work.

Boundary: RANK_THREE_ZERO_ABSENT_K1_COMMON_RADICAL_FOURTH_BIT_CHRONOLOGY_EXCLUDED__K2_AND_HIGHER_RANKS_OPEN.
