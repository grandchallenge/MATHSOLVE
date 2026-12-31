# SCC-001: rank-five k=2 excluded by joint signed-cell conservation

Status: internal author-derived mathematical result, symbolic proof plus complete finite necessary-condition replay. Not independent certification, novelty assessment or external promotion. Protected starting main 3075c2a7583c26c3ec35ab082fd8c63bfbe9ef1a. Continues RANK_FOUR_ISOLATED_CELL (#1662, 37899ee13533533b5e9de25cafc5a06cd3690d15), RANK_THREE_TWO_CELL_PHASE, RANK_THREE_COMMON_PHASE, FEEDBACK_SUPPORT_DIMENSION and SPECTRAL_STRATA. Same sixteen-input switched-bent XOR target at ten charged binary ANDs with arbitrary triangular reuse and free affine operations.

**Result:** no ten-AND realization has feedback rank five and common kernel dimension two. Rank five with smaller kernels and rank four with k=0,1,2 are not excluded here. The unrestricted interval [10,16] is unchanged. The canonical constructive SCC lane and separate seven-gate calibration are preserved.

## 1. Exact carry identity, packet support and common cells

Write E=F2^20, D:E->V of rank five, U=ker D (dimension 15), M:E->F2^16 surjective, K=ker M (dimension four), K0=K intersect U (dimension two). L=D(K) is a plane in V. The affine inactive flags have 32 labels, each of eight cells (cosets of M(U), dimension 13) corresponding to a coset of L. The output affine shift merely translates the common cells. The exact raw stratum for label u and inactive coordinate set I has Db=u+b, with one common offset b and raw pair coordinates on I zero. Its direction is U intersect ann W_I, W_I the coordinate covector space on I. With R=row D, d_I=dim(R intersect W_I)=5-rank(columns outside I), its dimension if nonempty is 15-2w+d_I, w=|I|.

By SPECTRAL_STRATA each nonempty signed packet has dyadic magnitude 2^e, affine support, quadratic sign, e=w+f-p, where f=dim(K0 intersect ann W_I) and 2p is the fibre polar rank. Its support codimension within its cell is at most 2e-d_I-2: projection loses f dimensions, and radical phase agreement imposes at most f-2p further affine constraints. Consequently an exponent-three correction with d_I>=2 is at most quadratic as a Boolean indicator. For weight three, exponent three requires an injective stratum projection, and the exact support codimension is 4-d_I. For an edge, exponent two requires injection, hence d_I<=2. An edge with d_I>2 contributes zero modulo eight, and any exponent-three contribution has degree <=1; it can be absorbed into a quadratic when studying the fourth bit.

Let A,B,C denote the families of affine support indicator bits at exponents 1,2,3; q denotes the corresponding phase bits. There is no exponent zero because the zero flag has two-dimensional fibres and all other flags have positive weight. Higher exponents vanish mod 16. At fixed frequency a, the target is Z=+/-4. The integer identity modulo eight for Z/2 is

    Z/2 = sum A_i(1-2q_i) + 2 sum B_j(1-2q_j) + 4 sum C_l  (mod 8).

Write E_j for the elementary symmetric polynomial of degree j over F2. Evenness of sum A gives E_1(A)=0. Dividing the integer sum by two, the two bits of (sum A_i)/2 modulo four are E_2(A),E_4(A) (the elementary binomial parity identity). The two bits of -A_i q_i are both A_i q_i. Thus for the list T=(E_2(A),(A_i q_i)_i,(B_j)_j),

$$
\begin{aligned}
E_1(A)&=0,\qquad E_1(T)=1,\\
g&=E_4(A)+E_2(T)+\sum_i A_iq_i+\sum_j B_jq_j+\sum_l C_l ,
\end{aligned}
$$

where g is bit one of Z/4 modulo four, equivalently the target Boolean sign. This is an exact signed-carry identity, including negative contributions. It follows from bit addition, and does not independently fit packet phases.

Call a cell good if g is a quadratic plus a single affine-subspace indicator. Call it simple if good or if its degree is at most three and its cubic exterior symbol has a linear divisor. By #1662 g is never quadratic on any cell. Some immediate consequences of the carry identity:

* One potential low flag (weight <=2) must contribute magnitude four with full support; all other packets affect the fourth bit only through exponent-three indicators. Zero nonlinear corrections is impossible, exactly one makes the cell good.
* Two potential low flags and no nonlinear weight-three correction make a cell simple. If either contributes magnitude two, both must by mod-four parity, their supports must coincide and be full by mod-eight coverage, and their signs must agree; their low sign is quadratic. Otherwise one or two magnitude-four packets have XOR of supports one. If two are nonempty they are complementary affine hyperplanes; their sign is a piecewise quadratic with affine selector, so the cubic symbol is divisible by that selector. If one is full the other can contribute an exponent-three indicator, yielding a good cell (or impossible quadratic). These possibilities exhaust the actual nonzero low packets.
* If two potential low flags have circular-mass caps with one <2 and the other <=4, the two magnitude-two or two complementary magnitude-four possibilities cannot occur. The larger must be full magnitude four. The smaller can only be absent at the fourth bit or contribute an exponent-three indicator. With no potentially nonlinear correction the cell is impossible; with only one it is good.

In these statements all other degree-at-most-two indicator corrections can be absorbed in the quadratic or ignored for the cubic symbol. Flags with zero mass cap because they are unattainable, or edges with d>2 as above, do not create an unaccounted nonlinear correction.

## 2. Common-direction good/simple conservation

**Lemma.** For the eight codimension-three parallel cells of the primal or dual target, if any cell is good, at most four are simple.

Use the two original block covector spaces A_1,A_2 (dimension eight), and the common three-dimensional constraint space S. Let Abar_i be the images in A/S, l_i=dim(A_i intersect S); their intersection has dimension d=3-l_1-l_2. The two quartic symbols are H_i=s_i wedge (X_i+Y_i), each essential dimension seven, and their only nonzero linear divisor is s_i. A sole local restriction killing H_i must fix s_i and leaves a nonzero simple cubic (one rest-triple volume) for either switch value; see RANK_FOUR_ISOLATED_CELL. Intersections of exterior powers are exterior powers of intersections, by an adapted basis.

A good cell has either nonzero decomposable quartic (essential dimension four) or zero quartic and a nonzero decomposable cubic (essential dimension three): its single indicator must have codimension four or three respectively, because g has degree at most four and at least three. For a nonzero exterior form with essential space T, its contraction map is injective on T*, by the definition/proof in FEEDBACK_SUPPORT_DIMENSION.

If one l_i=0 and the total quartic is zero, both block quartics would have to vanish (their intersection wedge^4 is zero), impossible. If one l_i=0 and the other >=1, contraction of the total quartic along covectors' dual directions annihilating the other block has rank at least 7-d>=5: the unaffected block's contraction is injective on its essential space, and annihilating the other removes at most d directions. If both l_i=0, each such restricted contraction has rank >=4, and the images intersect in wedge^3 of the common block space, dimension at most one. Their combined rank is >=7. Thus a good cell must have l_1,l_2>=1 and d<=1.

If both restricted quartics are nonzero, each has essential dimension >=4. Contracting along directions annihilating the other block gives ranks >=3 each, with disjoint images since wedge^3 of the shared space is zero. This contradicts a good quartic's rank four. If one quartic is nonzero, the other block must be quadratic, not cubic: the single quartic indicator's four slopes span precisely the essential space of the nonzero quartic and lie in that block's covector image. Subtracting it from that block leaves a degree-at-most-three function of that image. A cubic in the zero-quartic block could not cancel it, since the intersection wedge^3 is zero. In particular the zero-quartic block cannot have l=1 (sole switch leaves cubic). If both quartics vanish and l_1=l_2=1, both residual cubics are nonzero simple forms, and the two restricted contraction images (directions annihilating the other block) have rank >=2 each with intersection zero in wedge^2 of the shared space. Their combined rank >=4 forbids a good cubic. If l_1=2,l_2=1 (or reversed), d=0, and both cubics nonzero, their contraction ranks add, again greater than three.

In all cases a good cell therefore forces the common constraint space to split as a direct sum of two local equations on one block and one on the other, and the block with two equations is quadratic on the good cell. Fix this split for the entire common family. The two-equation block's quartic vanishes on all four of its parallel local restrictions since the direction is fixed. Its cubic symbol varies affine-linearly in the two offset bits (write the degree-at-most-four polynomial in coordinates containing these bits). The zero set of the cubic symbol is affine, and cannot be all four: if all four restrictions were quadratic, every global quartic monomial would contain both offset coordinates, forcing two independent linear divisors of H_i, whereas there is only one. Thus at most two of the four local offsets are quadratic. The one-equation block either has nonzero quartic everywhere or has its switch fixed and a nonzero cubic on both local offsets.

For any other simple cell, the two-equation block must likewise be quadratic. If the total quartic is nonzero, simplicity requires goodness, so the conclusion follows by the same fixed split. If the total quartic vanishes and the two-equation block is not quadratic, both blocks have nonzero cubics on disjoint covector spaces. Their sum has no nonzero linear exterior divisor: decompose a candidate slope into the two blocks and wedge; the cross terms have distinct bidegrees (1,3) and (3,1), forcing both components zero. This excludes both a good cubic and a cubic with a linear divisor. Therefore every simple cell is in one of at most 2*2=4 offsets. This proves the lemma for arbitrary parallel directions and offsets, not just coordinate slices.

## 3. Common isotropic phase improvement

Suppose K0 is isotropic for the common quadratic polar B, and let h be the rank of the pairing K0 x U -> F2. On a fixed cell choose a common affine section b(a) in one raw coset. For another stratum in the cell, choose a constant translation delta in K sending the label to it and an affine K0-valued correction z(a) on its projected support. Its representative is b(a)+delta+z(a). Isotropy means Q restricted to K0 is affine, and a nonzero fibre sum has the representative sign. Consequently all such phases are the same quadratic Q(b(a)) plus affine terms and sums of products of h shared linear slopes with affine terms from z(a). This follows by expanding Q on the representative; slopes of B(b(a),K0) span a space of dimension at most h, and when h=1 a single common slope suffices (when h=0 the difference is affine). The phases extend affinely/quadratically from their supports as appropriate.

In particular for h=0, complementary magnitude-four packets combine to a quadratic sign, since their phase difference is affine. For h=1, their sign differs from a quadratic by at most a product of three affine forms (selector times shared slope times affine correction). That product is an affine indicator (possibly zero or lower degree). Thus in the two-low/no nonlinear triple case, h<=1 makes the cell good rather than just simple; for h=0 a nonlinear exponent-three correction from one of the low flags is necessary.

In the isotropic case exponent three has f=3-w. Projection removes f dimensions, and radical equations on the cell have rank <=h, because all their slopes come from B(K0,U). Hence its support codimension is <=w+1+h-d. A low flag can then supply a nonlinear fourth-bit correction only if d<=w+h-2. For h=0 this requires an edge with d=0; no singleton can do so.

If the zero flag is present and its cell has only that one low flag, its full magnitude four forces isotropy and h=0: the two radical constraints must hold throughout the cell, so B(K0,U)=0 (the pairing vanishes on K0 itself by isotropy).

More generally suppose the zero cell has at most one other low flag (after discarding unattainable flags and degree-at-most-two corrections). In the symplectic case the zero packet has full magnitude two, requiring a singleton of magnitude two with identical full support and signs by the carry parity equations. Its combined low sign is quadratic. In the isotropic case the zero packet has magnitude four on an affine support of codimension h if nonempty. At h=2 the support is necessarily nonempty (two independent affine equations on the cell); a quarter-cell cannot have an affine complementary support. A single magnitude-two other packet is impossible by parity, and a high packet cannot fill the complement. Thus h<=1. With h=1 and nonempty zero packet, the other magnitude-four support is the complementary half; the affine selector is the common radical slope up to a constant. Multiplying that selector by the same slope lowers the product to an affine form by Boolean idempotence. The common-phase formula therefore gives a quadratic combined low sign. If the zero packet is empty the other alone must be full magnitude four, also quadratic. For h=0, the zero packet is empty or full; the only possible nonlinear correction from the other low flag is an exponent-three edge with d=0. These cases exhaust the zero cell. If it has no such nonlinear correction and no nonlinear triple, it is impossible; if there is just one candidate it must be good. All conclusions are necessary, allowing impossible supports and signs rather than asserting their realization.

## 4. Exact normalized flag and common pivot census

FEEDBACK_SUPPORT_DIMENSION forces at least five emitting positions at rank five (14<=2r+5); strict chronology gives at most nine. Choose five independent row coordinates as first five flag coordinates, types 2,4,8,16,32. The remaining five coordinate affine types over five bits lie in 0..63 (constant in low bit, slope in upper five), sorted to remove irrelevant permutation. Every actual history is represented for ANY choice of row basis, because the values of those five actual flag coordinates parametrize the full affine family. Enumerate all 155 planes L in F2^5 once by triples x<y<x+y; each produces eight quotient cells of four flags. Require at least eight low flags and at least one in each cell.

Apply #1662's isolated-cell exclusion, then section 2's good/simple bound (one low plus one triple good; two low no triple simple). If the sole low flag in a cell is an edge and its only triple contains it, the full edge requires d=2, so d_triple>=2 and cannot supply a nonlinear correction; reject.

Use a column information set of five raw coordinates on which R restricts injectively. If p_i is the number of pivots in pair i, then d_I<=dbar_I=sum_{i in I} p_i. Enumerate p_i in {0,1,2}, sum five. There is at least one pivot on a nonemitting position: the last emitting row is nonzero and supported only on later, nonemitting pairs; injectivity must detect it. This includes the usual requirement of a pivot outside the first five rows. The circular-mass cap in a cell, measured as mean circular norm modulo eight, is min(4,2^(2-w+dbar_I)): raw stratum size times 2^w divided by 2^13, and pointwise cap four. Every cell requires four units. Require sum of its low caps >=4. This is a necessary bound for the same pivot basis and the same plane, not independently selected deletion losses.

For each flag with cap m_I in a cell with total cap T, actual circular mass must be at least 4-T+m_I when positive. If this forces deletion loss >=dbar_I, equality follows. In the dual row basis of R corresponding to the five pivot coordinates (identity on pivots), each row with pivot in I must then be supported wholly in I: restriction of R intersect W_I onto the dbar_I selected coordinates there is an isomorphism by dimensions. Thus for each of the five dual rows maintain a support upper set of raw pairs, initially all ten, intersect it with every such forced I containing its pivot. For any flag J, the number of these independent rows whose upper support lies within J is a rigorous lower bound on d_J. This uses one actual common row space; no row orientations or packet phases are guessed.

With these lower bounds, delete from the nonlinear triple list any flag with d_J>=2. Apply section 1's one/two low tests and good/simple count. If two low caps include one <2, a nonlinear low correction is possible only if its lower loss bound <=1; zero nonlinear candidates impossible and one candidate good. When the zero flag is the sole low flag of its cell, also apply section 3 at h=0 (only edge d=0 low corrections potentially nonlinear). A cell with two low and no nonlinear triples must be good, and if neither low is a potential nonlinear correction it is impossible; with one nonlinear triple and no nonlinear low correction it is good. Other cases are retained generously. These tests do not require the potentially nonlinear packets to be actually attainable. They also do not require actual choices of the dual basis beyond necessary support constraints.

Exact integrated replay counts:
    normalized profiles                  1487200
    with at least eight low flags          2715
    profile-plane cell-coverage passes    21620
    isolated-cell exclusions              17675
    mass-passing profile-planes           1275
    pivot extensions after mass           48700
    forced-loss/phase exclusions          39150
    remaining pivot extensions             9550
    residual profile-planes                  90

Every remaining profile is exactly (2,4,8,16,32,0,0,0,0,0). Thus zero is present and the feedback image is the full coordinate subspace on exactly five emitting positions. No zero-absent or six-through-nine-emitter history survives. The 90 common planes are retained by exact index. These are necessary envelopes, not actual circuits. Preliminary exploration also tested pivot chronology, offset transversal and finer good-cell shape filters; none is required by the final proof.

## 5. Actual triangular column banks: all residual planes excluded

In the residual coordinate family, label the five emitting positions in their chronological order. They themselves form a valid row information set, so the preceding census applies in this labeling. All other flags coordinates are constant zero. For emitter i=0..4, its pair's feedback column span P_i has dimension <=2 and lies in the span of coordinate vectors strictly earlier than i. There are respectively 1,2,5,15,51 such subspaces. Aggregate all nonemitter pair columns into W; W is nonzero since the last emitter row must have some later receiver. Allow any nonzero subspace W of F2^5, ignoring its actual chronology/individual pair structure (safe enlargement). Inactive flags never touch nonemitters.

Enumerate all 374 subspaces of F2^5 by adjoining every vector successively to all previously generated spaces; deduplicate by 32-bit membership masks. Precompute exact subspace joins. Retain every bank with rank five. For every inactive flag I (now a subset of five emitter positions), compute the actual common complementary column span

$$
C_I=W+\sum_{i\notin I}P_i,\qquad d_I=5-\dim C_I.
$$

Use exact loss in the mass cap (set edge cap zero for d_I>2). Require total mass >=32, then for each of the 90 residual planes require each cell mass >=4. Enumerate all 32 common affine offsets b; the stratum of flag u=I is nonempty exactly when u+b lies in C_I. Set unattainable caps to zero, require cell mass again. This retains the common actual bank, plane and offset throughout, not independent choices per flag.

For each surviving bank/plane/offset the zero cell has at most two potential low flags, verified by the replay. Construct actual attainable nonlinear triple lists using d<=1. Apply section 3's zero-cell cases and common isotropic pairing test (h=0,1 or symplectic, each tried when permitted). Every one-low cell with zero nonlinear triple is impossible, with one is good. For a two-low cell, in the zero cell the only potential nonlinear low correction is an h=0 edge with d=0; otherwise the low sign is quadratic. For other cells at h<=1, no nonlinear triples makes the cell good, and at h=0 no eligible high low flag then makes it impossible. At h=0 one nonlinear triple and no eligible high low flag makes the cell good. If one low mass cap <2, use the full-packet alternative of section 1 and the isotropic d<=w+h-2 bound on the smaller's possible nonlinear correction. In the symplectic case two lows/no nonlinear triples only forces simplicity outside the zero cell. All three-or-more-low cases retain generous freedom. Reject if any cell is impossible, or if there is a good cell and more than four simple cells. All polar cases must be rejected for an exclusion. In particular the final test never assumes the unknown actual K0 projection ranks, signs or phase orientation can be chosen independently; it allows all possibilities satisfying the proven necessary common-phase laws.

Exact final counts:
    full-rank triangular span banks       1809426
    banks with enough aggregate mass       777088
    bank/plane cell-mass passes           4073728
    common-offset attainability passes       8576
    signed survivors                            0

This establishes the entire rank-five k=2 exclusion, not just a sampled search failure. The remaining abstract span banks are an enlargement of actual triangular histories, and every allowable history would have survived each necessary test.

## 6. Replay and scope

Compile and run:

    g++ -O3 -std=c++17 -Wall -Wextra -Werror rank_five_k2_carries_replay.cpp -o replay
    ./replay

The single self-contained replay checks the signed bit identity on all four-term residues in {0,+/-2,+/-4,+/-8} with target mod-eight residue four, enumerates all normalized profiles and pivot supports, then all residual common banks, planes and offsets. It asserts the counts above and zero final survivors. The analytic common-direction and phase lemmas are symbolic; the finite test supplies their universal application to the remaining discrete profiles, not a sampled test of their truth. Exact committed replay and protected readback recorded separately. No independent mathematical adjudication or certification claimed. The signed conservation lemma is reusable on other targets with the same parallel restriction obstruction, but no general circuit lower bound or asymptotic transfer is established here.

Boundary: RANK_FIVE_K2_JOINT_SIGNED_CARRY_EXCLUDED__RANK_FIVE_SMALLER_KERNELS_AND_RANK_FOUR_K0_K1_K2_OPEN. Next investigate rank five k=1 with the same common carry/phase laws and rank four k=2; retain full ten-gate objective, no new framework or work package.
