# SCC-001: the last independent two-singleton five-gate sector

Status: author-derived exploratory mathematics with a complete finite base certificate; not independent adjudication, novelty assessment or Lean certification. Base 955a07972f36435a7a497ee63aa3b474ce3fb346. Continues [hidden source exclusion](HIDDEN_SOURCE_EXCLUSION.md) and [indexed fibre obstruction](INDEXED_FIBRE_OBSTRUCTION.md). Same two-T1 mixed-context test, not the determinant, switched-bent or constructive SAT tracks. We exclude the last (14,12) evaluated rank pair in the independent-two-singleton-plus-pair kernel, completing that exact five-gate class. The unrestricted optimum remains in [5,6].

## 1. Work from the fully visible side

Use the two-T1 target and anchored coefficient sets A,B of INDEXED_FACTORIZATION_RIGIDITY.md. One copy is the dot-product table with row points

    a(i,j,delta,gamma)=(i,gamma,delta,i+j)

and column points b(w,q,r)=(w,q,r,qw), with the prescribed nine-plus-six-plus-one A points and all sixteen B points. Coordinates i,j,w are two bits. In particular the nine points with delta=0 also have gamma=0, and independently range over i,j in {0,1,2}. Both A and B span six dimensions and contain zero. The two-block target has anchored feature spaces of dimension twelve.

The independent-two-singleton-plus-pair formal kernel is

$$
H=\sum_{j=1}^2[(p_j+u_jv_j)q_j+c_ju_jv_j]+wz.
$$

We use the same centered expansion and normalized local raw signatures as the predecessors, but interchange row and column sides. This is allowed because the shared kernel is evaluated on the sum of the two signature vectors. The list of fourteen column-side factors, after swapping paired slots and removing offset multiples of source slots, consists of the two cores

$$
K_j=\mathrm{span}(q_j,u_j,v_j,q_ju_j,q_jv_j)
$$

and four extra slots t1,t2,w,z with t_j=p_j+u_jv_j. All factors are actual functions of the column input; the same names as the formal kernel now denote their evaluated functions. The span of the centered factors contains the intrinsic target column bank V=V_B direct_sum V_B. Assume evaluated column rank twelve, so the whole evaluated span is exactly V. In particular all five functions of each core are visible. No assumption on the rank or local form of the opposite side is needed.

Let K=K1+K2 and k=dim K. Since four extra slots complete the twelve-dimensional bank, k>=8. Each core has rank at most five, and therefore rank at least three. The linear map from the four extra coefficients to V/K is surjective, so its rank is 12-k. In any fixed quotient fibre of target row coefficient vectors modulo K there are at most

$$
2^{4-(12-k)}=2^{k-8}
$$

possible tuples of those extra coefficients. This is a bound on their joint assignments, not a separate bound on each bit.

Two of these coefficients are the opposite selector bits, one for each core. Once a whole extra tuple is fixed, the difference of any two opposite row coefficient vectors lies in D1(b1)+D2(b2), where

$$
D_j(b)=\mathrm{span}(q_j,q_ju_j+b u_j,q_jv_j+b v_j).
$$

The fixed offset c_j is absorbed in the bit b. This follows directly by subtracting the actual paired centered expansions. No change to any local maps is made and no multiplicative projection is assumed.

## 2. Rank-four and rank-five core geometry on B

A visible core of rank at least four localizes to one original block. Indeed q is nonzero (otherwise the core has rank at most two). The zero-selector branch span((1+q)u,(1+q)v) is nonzero, because the other branch span(q,qu,qv) has dimension at most three. A nonzero visible function in the zero branch is disjoint in support from visible q. The predecessor anchored disjoint-support localization lemma puts q in one local block. Equivalently, vanishing cross-block products force two disjoint nonzero centered functions to be local to the same block: a nonlocal first function would force the second proportional to it, which cannot be disjoint. Since qu and qv are visible, their cross-block components q tensor the external parts of u and v vanish; thus u,v are local to that same block. Consequently two cores of rank at least four must occupy different blocks, since otherwise k<=6. If the ranks are five and three, k>=8 forces their sum direct regardless of whether the rank-three core localizes. In all feasible rank patterns K is a direct sum of the two cores.

On one B bank, enumerate the 63 nonzero selector coefficient vectors, evaluating each function on its sixteen prescribed points. The complete multiplication compatibility profile, with ker and im referring to multiplication by q on U_q={u in V_B:qu in V_B}, is

| dim ker | dim im | selectors |
|---:|---:|---:|
| 0 | 1 | 32 |
| 0 | 4 | 3 |
| 1 | 2 | 18 |
| 2 | 3 | 1 |
| 3 | 1 | 9 |

Rank five requires two zero-branch and three one-branch dimensions, hence only the unique (2,3) selector is possible. It is exactly the raw coordinate q of b(w,q,r). The full core must be the five-dimensional bank

$$
L=\mathrm{span}(q,w_1,w_2,qw_1,qw_2).
$$

Indeed this is U_q: the r coefficient of a compatible u must vanish since qr is not in V_B (on q=0, all w,r vary independently, and on q=1 they again vary independently). The two branch spaces fill the entire two- and three-dimensional components. For every rank-five triple of functions the fixed-bit difference spaces are thus

$$
D(0)=\mathrm{span}(q,qw_1,qw_2),\quad D(1)=\mathrm{span}(q,w_1+qw_1,w_2+qw_2).
$$

The replay enumerates all 72 unordered-source rank-five triples and independently checks these equalities. In the six coefficient coordinates, the core L is the hyperplane with r coefficient zero, dual to delta=0 in A. Its distinguished nine-point fibre C consists exactly of the points with delta=gamma=0. Under translation by D(0) the i coordinate is fixed; under translation by D(1) the j coordinate is fixed (the i and i+j coordinates change by the same increment). Since i,j each take three values in C, every nonempty affine slice of C by either D(b) has exactly three points. In particular each fixed-bit slice can contain at most three points, not the whole nine. This is a statement about the prescribed A points, not the size of an arbitrary affine hyperplane.

For rank four we recheck the complete reverse-side certificate of INDEXED_FIBRE_OBSTRUCTION: all 216 rank-four unordered-source triples on B, and all 828 nonempty A fibres modulo their local core. Every triple has at least one fibre for which neither fixed-bit space contains the differences. The three exact profiles of allowed-bit masks are unchanged: 108 triples have (0,0,2,2), 72 have (0,1,1,1), 36 have (0,0,1). These complete finite certificates are independent of the actual opposite signature maps.

## 3. Exhaustion of the visible-column rank patterns

Since each rank is at most five and k>=8, the possible unordered core ranks are (4,4), (5,3), (5,4), (5,5). By section 2 the sum is direct, so k is their sum. Consider the actual prescribed opposite row coefficient set A times A, as a subset of the visible column bank's coefficient space. The extra coefficient tuple and the remaining core coefficients for each point are supplied by its actual local signature; we do not choose them independently.

- Ranks (4,4): k=8, so the extra tuple is unique on each quotient fibre. Both cores are in distinct blocks. Fix the opposite point of one block and vary the other over a bad A fibre modulo its rank-four core. All differences lie in that core, and with the extra tuple fixed, the direct sum K1+K2 forces them into its D_j(b_j). The reverse-side certificate excludes both possible bits.
- Ranks (5,3): k=8, so again the extra tuple is unique. Fix the opposite point of the other block and vary the rank-five block over its nine-point fibre C. All points are in the same coset modulo K. For a fixed extra tuple their differences must be in the rank-five core's D_j(b_j), because the two cores have zero intersection. At most three points can coexist, fewer than nine. The rank-three core need not localize for this argument.
- Ranks (5,4): k=9. Use the same nine-point fibre, with the other block fixed. At most two extra tuples are possible; each admits at most three points. At most six can coexist, fewer than nine.
- Ranks (5,5): k=10, with the cores localized to distinct blocks. Choose C times C, containing 81 points all in the same quotient fibre. There are at most four extra tuples. For each tuple the differences lie in D1(b1)+D2(b2). Since the blocks are distinct, each coordinate must lie in a fixed affine slice of its respective C. This allows at most 3 times 3=9 points for the tuple. Altogether at most 36 can coexist, fewer than 81.

Thus a visible column bank of dimension twelve is impossible for this kernel, with arbitrary actual opposite factor rank and arbitrary local signature maps. In particular (14,12) is excluded.

**Consequence.** By the previously protected HIDDEN_SOURCE_EXCLUSION.md and its prerequisites, evaluated row ranks twelve and thirteen are impossible and the only remaining rank pair was (14,12). The argument above closes that remaining pair. No five-gate kernel consisting of two independent singleton selectors and one extra quadratic pair computes the two-T1 target. Six mixed gates suffice via the rank-pair construction of the two separate six-dimensional dot-product tables. This is an exclusion of the specified five-gate kernel, not a proof of an unrestricted six-gate lower bound. Other rank-two kernel shapes and interacting feedback histories remain outside this exclusion.

## 4. Exact evidence and boundary

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/visible_column_exclusion_replay.py (standard library; seed 2026121403). The complete base certificate enumerates all 63 selector profiles, 216 rank-four triples and 828 reverse fibres, 72 rank-five triples and 9,216 affine translations of their fixed-bit spaces (5,760 empty and 3,456 with exactly three points). The 16,384 tensor affine slices have exact occupancies zero or nine, with counts 14,080 and 2,304. The four-extra-bit kernel census exhausts all 51 subspaces of dimension zero, one or two in F2^4 and 276 quotient fibres, verifying the assignment multiplicity used in section 1. Independently evaluates 4,096 centered kernel identities covering every offset pair. The mathematical argument uses exact finite base certificates and the dimension/occupancy deductions above, not statistical inference from the seeded expansion checks. Initial replay PASS capture b7b45c34fa6a4f5cb64fa304f992bf4e; SHA-256 efd7f59dfe276e56fc02863f252a412c6daba39b8f8680fdfb4cbc36d8b5d451. No independent verification.

Boundary: INDEPENDENT_TWO_SINGLETON_PLUS_PAIR_FIVE_GATE_CLASS_EXHAUSTED__VISIBLE_COLUMN_FIBRE_OCCUPANCY_CONTRADICTION__GENERAL_FIVE_GATE_HISTORY_OPEN.
