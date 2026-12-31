# SCC-001: saturated signed cells exclude rank-three k=2

Internal mathematical result: symbolic proof and exhaustive finite necessary-profile census, not certification or novelty assessment. Starting protected base 36523cafff211c8f77e0bf3ad15ffb57ff01ac21. Continues #1654 (84e84f7f9c7eeb2118617413f7d44116adbfe38b), RANK_THREE_COMMON_PHASE, RANK_THREE_EDGE_PARTITIONS, RANK_THREE_SMALL_KERNEL, RANK_THREE_AFFINE_SUPPORT, SPECTRAL_STRATA and PRIMAL_HYPERPLANE_FEEDBACK. Same sixteen-input switched-bent XOR target, ten ANDs, arbitrary triangular reuse, free affine operations.

**Result.** Rank-three zero-absent common-kernel-dimension-two is empty. With prior exclusions, no ten-gate realization has feedback rank three. Interval [10,16] unchanged; higher ranks open. The argument covers either polar rank without enumerating individual kernel matrices.

## 1. Frequency cells and mass

Use E=F2^20, rank-three D:E->V, U=ker D of dimension seventeen, surjective M:E->F2^16, K=ker M, K0=U intersect K of dimension two. L=D(K) is a plane in V. M(U) has dimension fifteen, so its two cosets are affine hyperplanes partitioning the spectrum. An inactive flag label u maps to the cell indexed by its coset modulo L, up to common translation. Zero is absent by FEEDBACK_SUPPORT_DIMENSION.

An attainable stratum of inactive set I, weight w, is a coset of U intersect {raw coordinates on I zero}, dimension 17-2w+d_I with column deletion loss d_I. Its scaled Walsh contribution sums the common quadratic signs times 2^w over each fibre. By SPECTRAL_STRATA every nonzero packet has fixed dyadic amplitude on an affine support, with quadratic sign there, including both isotropic and symplectic fibres. The target scaled by 2^10 is +/-4 everywhere.

For residues modulo eight put c(x)=min(x mod 8,-x mod 8). In a cell take mass units as the mean of c. Target mass is four. Prior census caps use these units (N=2^17 raw points, cell size N/4). A singleton or edge has cap min(4,2^d times 2 or 1 respectively), from raw cardinality times raw coefficient size divided by cell size and pointwise bound four. Predecessor constraints force d<=2 for low flags. In the k=2 census every attainable weight-one/two flag has positive cap, every unattainable flag zero. Higher weights vanish modulo eight.

## 2. Saturated one/two-packet cell lemma

Suppose a cell has one or two attainable low flags with caps (4) or (2,2). For actual signed packets F_i, circular triangle inequality and the caps yield

$$
4=c\left(\sum_i F_i(a)\right)\le\sum_i c(F_i(a)),\qquad
4\le\sum_i\mathbb E c(F_i)\le4.
$$

Equality holds everywhere; each packet attains its cap. Nonzero amplitude is a fixed power of two, at least two; amplitude >=8 has zero circular mass, so positive mass requires actual amplitude 2 or 4, not merely a residue representative.

One packet: amplitude four everywhere, quadratic sign. Two packets: modulo four, amplitude-two support indicators must cancel. If one has amplitude two both must, with identical supports; mean mass two forces full supports. Modulo eight requires equal signs pointwise, so the actual sum is +/-4 with quadratic sign. Otherwise both have amplitude four on affine half-cells. Their indicators XOR to one, so the half-cells are complementary. Extend the quadratic signs to the cell; with affine selector t the sum's sign bit is q_0+t(q_0+q_1), of degree at most three. These are necessary conditions on actual common-phase packets, not independent phase assignments. In every case the low sum is exactly 4*(-1)^q(a) with deg(q)<=3.

## 3. Single fourth-bit correction

A weight-three contribution modulo sixteen vanishes unless the raw stratum projects injectively: any nontrivial binary fibre has even cardinality and hence even sign sum. If injective it contributes eight times its affine support indicator irrespective of sign. Its support dimension is 11+d_I inside a fifteen-dimensional cell, codimension 4-d_I at most four. All weights >=4 vanish modulo sixteen.

If the saturated cell has at most one weight-three flag, whether attainable or not, its target sign satisfies

$$
g=q+\mathbf 1_A\quad\text{over }\mathbb F_2,
$$

where A is empty or affine of codimension <=4. The indicator is a product of affine Boolean linear factors. Its quartic exterior symbol is zero for codimension <4 or a decomposable four-form for codimension four, hence a product of two exterior quadratics.

The dual target equals the primal under invertible blockwise x/y swap, proved in RANK_THREE_COMMON_PHASE and verified here on all 65536 frequencies. PRIMAL_HYPERPLANE_FEEDBACK proves that on every affine hyperplane the target quartic is nonzero and not a product of two exterior quadratics. This transports through the swap and any common affine frequency shift. It holds on either frequency cell, contradicting the necessary sign form. Both polar ranks are covered by the same fibre law.

## 4. Complete restored-profile census

The opt-in C++ mode 2 k2-envelopes preserves prior modes and emits all 18912 remaining envelopes from 2 edgeonly with the actual plane L. Every envelope has at least one saturated one/two-packet cell with caps (4) or (2,2): 7488 have one such cell and 11424 two.

Restore omitted positions before counting weight-three flags. Choose three independent row coordinates, fixed types 2,4,8; seven other affine types sorted over 0..15, as in RANK_THREE_COMMON_PHASE. Retain six through nine nonzero slopes, zero absent, matching sorted retained types and low labels. Every compatible actual history appears because the preceding census used this parametrization and key. Information-set, chronology and offset restrictions on omitted positions are deliberately relaxed. The same L partitions restored labels into the two cells. Extra impossible profiles cannot weaken this universal contradiction.

The replay covers 108 keys, 1008 full profiles, 71808 envelope/profile extensions. Minimum weight-three count among saturated one/two-packet cells is zero for 68064 extensions, one for 3744, never more. Worst over restorations per envelope: zero for 16752, one for 2160. All satisfy section 3 and are impossible. This is exhaustive finite proof of a necessary-condition contradiction, not sampled circuit search.

Run python3 research/SCC-001/rank_three_two_cell_replay.py. It compiles the C++ census in a temporary directory, regenerates envelopes and restorations, verifies literal Walsh/dual identity and circular-mass equality cases. Initial capture 99dd6fb469e8480fb478f5d46e5cbdce. The hereditary theorem and ten exterior certificates are admitted inputs. Exact committed replay and protected admission separate.

Boundary: RANK_THREE_ALL_KERNEL_SECTORS_EXCLUDED__TEN_GATE_HIGHER_FEEDBACK_RANKS_OPEN. Separate determinant calibration and canonical constructive SCC lane unchanged.
