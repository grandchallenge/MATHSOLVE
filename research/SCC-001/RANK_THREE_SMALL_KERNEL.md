# SCC-001: feedback consumer rigidity and common edge normals

Status: author-derived exploratory proof and exact necessary-envelope census; not certification, novelty assessment or independent mathematical adjudication. Continues RANK_THREE_AFFINE_SUPPORT (#1619, protected 9b36fac2103276f4df64503efe53492e69b556f7). Same sixteen-input switched-bent target, ten charged ANDs, unrestricted triangular reuse and free affine operations. Predecessor essential dimension 14, feedback rank three requires at least six emitting positions, zero absent, k=1 or 2.

## 1. Two feedback receivers cannot realize the target

Write P_i for the two-column span of the feedback masks at pair i. A receiving gate has P_i nonzero; distinguish this from an emitting gate in the row support of V. We prove that any minimal rank-three realization of the target has at least three receiving gates. The hereditary quartic nondivisibility and rank-preserving deletion of rank-at-most-one pairs from PRIMAL_HYPERPLANE_FEEDBACK are used. If only two pairs i<j receive feedback, their spans must both have dimension two: otherwise deleting the rank-at-most-one pair loses rank, since the other pair has dimension at most two.

All gates except i,j are affine-input products. Every feedback combination supported before j is a quadratic function of x plus a bit times g_i. The masks at i are supported strictly before i, so the two independent features there are quadratic or lower.

If no operand at j depends on g_i, all feedback features are quadratic or lower on x. Their span modulo affine polynomials has dimension at most three. The quartic symbol of the output is a linear combination of wedges of their quadratic symbols. Every alternating two-vector on a three-dimensional feature space is decomposable (a nonzero alternating matrix has rank two). Its image is therefore a single wedge of quadratic symbols. This contradicts global nondivisibility.

Otherwise make a binary invertible operand basis change at j so only one operand depends on g_i. The correction to the product is an affine combination of the old operands, by (u+v)v=uv+v. Absorb it into a quadratic polynomial P and a bit c multiplying g_i; no actual feedback matrix is changed in this argument. Since j is the last receiver, its output must be used in the terminal readout by minimality. We obtain
    F=P+c g_i+(A+u+g_i)(B+v),
with A,B affine and u,v quadratic or lower from combinations of affine-input gates. The mask of the second operand is in V intersect {mask_i=0}, which equals the plane P_i, because V has dimension three and some mask at j has nonzero i coordinate.

If that mask is zero, v can be taken zero. Restrict to B+c=0 if the affine control is nonconstant; the restricted output then has degree at most three. If B+c is a constant, F has quartic symbol zero or the quartic symbol of g_i, itself a quadratic wedge. Both violate the target's hereditary obstruction.

Otherwise choose the nonzero mask of v as the first basis vector of P_i, and denote its actual feature by q=v and the other by r. An invertible change of operand basis at i gives
    g_i=(q+a)(r+b)+C,
where a,b are affine and C is affine in x,q,r (hence quadratic or lower on x). Restrict to B+c+a=0 if nonconstant; if constant retain the whole space. In either case B+c=a+e for a bit e. Substitute and use Boolean idempotence:
    F=P+(A+u)(B+q)+(B+q+c)C+(1+e)(q+a)(r+b).
Every quartic term of this expression belongs to the wedge of the quadratic symbol of q with one quadratic form: all other factors have degree at most two and the parts carrying only affine factors cannot have degree four. This contradicts hereditary quartic nondivisibility also on the restricted space. No assumption about independent materialization of features is used.

Consequently deleting any two raw pairs cannot remove the entire feedback rank: for every two-inactive flag I the deletion loss d_I is at most two. This is a new primal constraint on the spectral mass of an edge (at most four units, down from eight).

## 2. Geometry of two attainable loss-two edges

Let I,J be distinct weight-two flags whose raw strata are nonempty and have deletion loss two. Thus the common complementary column spans C_I,C_J are lines in V. If I,J are disjoint, every pair is outside at least one edge; all columns lie in the sum of two lines, impossible. Write I={c,i}, J={c,j}. All pairs outside their union lie in C_I intersect C_J. Also P_i subset C_J and P_j subset C_I.

Suppose the lines are distinct. The outside span is zero. P_i,P_j must both be nonzero: if either is zero, the other is a line whose deletion would lower rank from three to at most two, violating the rank-preserving affine-control lemma. Thus they equal the corresponding lines. Attainability with one common affine offset b implies the difference of the two flag labels lies in C_I+C_J. As full gate masks this difference is e_i+e_j. But neither P_i nor P_j can have any nonzero component at max(i,j), by strict chronology. Contradiction.

The lines therefore coincide, and attainability forces the common line to be span(e_i+e_j). Both P_i and P_j vanish, by the same chronology argument. All feedback outside c is along that line, so P_c is a plane complementary to it. In particular U=ker D has zero raw coordinates at c and contains the full independent raw coordinate planes at i and j. There cannot be three attainable loss-two edges: any three pairwise intersecting distinct edges form a triangle or star. The triangle's three flags sum to zero, which would put zero in the affine flag space. In the star, the preceding equality of complementary lines would identify two distinct leaf-difference vectors with the same nonzero line, impossible.

## 3. One common kernel direction

At k=1 there is one frequency cell, dimension sixteen. Every contributing edge has coefficient 4 modulo 8 on its projected support, and is zero outside. Nonzero residue requires injection on K0, since otherwise each fibre has an even number of signs. For the two loss-two edges of section 2, each projected support, if contributing, is an affine hyperplane. Indeed the raw directions are U intersect {b_i=0} and U intersect {b_j=0}; they have dimension fifteen because the raw pair c vanishes on U. The common one-dimensional K0 must touch both pairs i,j. In the dual of U/K0 each hyperplane normal is the unique nonzero local covector on its raw pair annihilating K0. They are distinct by independence of the two raw coordinate planes. Hence their projected hyperplanes cannot be complementary; their symmetric difference occupies exactly half the cell, independently of translations or signs.

If at most three attainable flags occur, all edges, two loss-two edges cannot supply the required constant odd bit after division by four. Without both contributions the total mass is at most six; with both, the missing half of the cell cannot be filled by the remaining edge of loss at most one (at most one quarter of the cell). All other packets are multiples of eight. Thus k=1 with just one or two attainable edges and no attainable singleton is excluded. With three attainable edges and no singleton only the loss pattern (2,1,1) can remain.

## 4. Exact necessary-envelope census

Use the flag enumeration and information-set relaxation of RANK_THREE_AFFINE_SUPPORT. All 39407 affine profiles, 87297 mass extensions, common spans, offsets and quotient subspaces are treated as in that predecessor, except the cell cap is 16/2^k. Singleton raw mass <= min(cap,2*2^d); edge mass <= min(cap,2^d) and d<=4-k by injectivity. These are deliberately generous caps, not a characterization of common kernel or quadratic phase. A unit direction given by a difference of low flags requires its pair rank two and deletion loss zero by SPECTRAL_PRIMAL_NORMAL_FORM. Reject d=3 by section 1, and use sections 2-3 for attainable loss-two edges. The quotient condition is tested on the same actual offset and common span tuple. Every forgotten position vanishes on low flags, so low differences remain exact even after compression.

    k   profile/quotient extensions   keys   common span tuples   remaining
    1                       87297     846              842626       15432
    2                      129186     614              668756       19344

The section 2 line constraint already holds for every tested offset; section 3 excludes 456 further quotient extensions at k=1. No k=1 envelope with zero singleton flags and one/two edge flags survives. Counts are necessary relaxed envelopes, not actual circuits. In particular other singleton phase and k=2 common polar constraints remain untested. Compare predecessor k=3,4 exclusion; no rank-three total exclusion or change to [10,16].

Compile with g++ -O3 -std=c++17 -Wall -Wextra -Werror rank_three_small_kernel_replay.cpp and run with arguments 1 and 2. Replay predecessor rank_three_affine_support_replay.cpp as well. Initial research capture 59b04726a68b441fbfb4b2fc7ecdc7a2; exact committed replay required separately. The initial exploratory baseline used loose mass caps and had a stale output label, corrected before staging. No mathematical promotion.

Boundary: RANK_THREE_AT_LEAST_THREE_RECEIVING_GATES__EDGE_LOSS_AT_MOST_TWO__COMMON_LOSS_TWO_EDGE_LINE__K1_TWO_EDGE_SECTOR_EXCLUDED__SMALL_KERNEL_REMAINDER_OPEN.
