# SCC-001: rank-three saturated five-edge partitions cannot share a history

Status: author-derived exploratory result, not independent certification or novelty assessment. Continues protected #1630, merge d7c5f7ed2f6c7f70a7751a028b4d3369c828605a, and #1627. Pinned input main 3a24620646e75776203c594e30fb478cd1990560. Same sixteen-input switched-bent target at ten charged ANDs, feedback rank three, zero absent from affine inactive flag family, unrestricted triangular reuse.

Result: all remaining edge-only k=1 envelopes are excluded; another 432 edge-only k=2 envelopes are excluded. No improvement to [10,16], no change to the canonical constructive SCC obligation.

## 1. Normal intersection identity

Let E be the twenty-dimensional raw pair space, D:E->V the common feedback map of rank three, U=ker D, R=row D, K0=U intersect ker M of dimension k. For a set I of inactive gate pairs, W_I is the coordinate covector space supported on those raw pairs, C_I is the span of all feedback columns outside I and d_I=3-dim C_I. The restrictions of W_I to U form H_I=(W_I+R)/R in U*. Since R intersect W_I corresponds to the functionals on V annihilating C_I, dim H_I=2|I|-d_I. For any I,J,
    dim(H_I intersect H_J)=2|I intersect J|+d_(I union J)-d_I-d_J.
Indeed H_I+H_J=H_(I union J); subtract its dimension from the sum.

A nonempty edge stratum has direction U intersect ann W_I. For residue modulo eight to be nonzero, the restriction of K0 to the raw coordinates of I must be injective: otherwise its fibre has even cardinality and its contribution multiplied by four is zero modulo eight. When injective, every projected point has one raw preimage in the stratum. Its projected support is the full affine space with direction M(U intersect ann W_I) within its frequency cell, and its normal space is
    N_I=H_I intersect ann(K0) subset (U/K0)*,
of dimension 4-d_I-k. Translation of an affine support does not affect this normal space. Two nonempty disjoint affine supports in one cell must have intersecting nonzero normal spaces: otherwise their combined affine equations have independent normals and are consistent. For an affine support contained in a complementary half-cell, the nonzero half-cell normal must lie in its normal space.

## 2. Five-edge k=1 exclusion

The exact predecessor #1630 excludes the three-edge loss (2,1,1) and #1627 excludes one/two edges and three edges with two loss-two flags. The present census retains exactly 432 extensions with no attainable singleton, all with five attainable edge flags and masses (4,1,1,1,1), hence losses (2,0,0,0,0). It also verifies in every extension a matching of three edges containing the unique loss-two edge I and two loss-zero edges J,K. The sets I,J,K are pairwise disjoint. These are checks of all normalized necessary envelopes from the predecessor, not a search over sampled histories.

At k=1 the common cell is all sixteen frequency dimensions; the target requires eight units. Every packet must saturate its upper bound and the projected supports must partition the cell (each edge contributes four modulo eight on its support; overlap cannot supply the required odd bit with saturated total volume). The I support has volume one half; all four smaller supports lie in its complementary half. In particular the nonzero half-cell normal n lies in N_I intersect N_J intersect N_K. Thus both H_I intersect H_J and H_I intersect H_K have positive dimension.

By the identity of section 1 and disjointness,
    0 < dim(H_I intersect H_J) = d_(I union J)-2.
Since rank D=3, d_(I union J)=3. Likewise d_(I union K)=3. Equivalently all feedback columns outside I union J vanish, and all outside I union K vanish. Since J,K are disjoint from each other and I, every nonzero receiving pair belongs to I. This contradicts the three-receiver theorem of #1627. No choice of common kernel, signs or translations can repair this conflict. All 432 remaining k=1 edge-only envelopes are excluded.

## 3. Two-cell k=2 exclusion

At k=2 each cell requires four mass units. The exact census finds 2928 extensions with no attainable singleton. All have total raw mass bound eight, and the mass in each cell is exactly four. The possible unordered cell patterns and counts are:
    (4),(4):          1824
    (4),(2,2):         672
    (4),(1,1,1,1):     432
Every contributing packet must again saturate its upper bound and every cell must be partitioned. For each pair I,J of attainable edges lying in the same cell, require dim(H_I intersect H_J)>=1 by section 1. Every one of the 432 extensions in the last pattern violates this condition for at least one pair. None of the other 2496 edge-only extensions is rejected by this particular condition; no feasibility claim is made about them. The filter is necessary and deliberately does not yet impose the simultaneous common K0 restrictions on all other cells.

## 4. Replay and exact frontier

Run the retained C++ census rank_three_small_kernel_replay.cpp in its new opt-in edgeonly mode:
    g++ -O3 -std=c++17 -Wall -Wextra -Werror rank_three_small_kernel_replay.cpp -o replay
    ./replay 1 edgeonly
    ./replay 2 edgeonly
The earlier modes remain unchanged. The complete enumeration checks the preceding mass/chronology/affine-offset/unit and partition tests, and asserts the exact edge-only patterns and matching/intersection exclusions. Initial separate inspection captures 2254ce2f7b6b4df795f4ae48863349f8, 9cb41f4b2d374069b028d0618ac8b89d, 3408d74fc5ed4f498b13d7d977c38f5e. Final exact candidate replay required separately.
    k  preceding envelopes  new excluded  remaining
    1             15096           432        14664
    2             19344           432        18912
All counts are necessary relaxed envelopes; surviving envelopes do not establish circuit existence. k=1 requires at least one attainable singleton. k=2 still permits the two edge-only patterns above, as well as singleton cases. The numerical interval [10,16] and ranks four/five remain open. No protected claim promotion or independent certification.

Next target: impose actual K0 projection ranks and common quadratic sign on attainable singleton packets at k=1. At k=2 examine the shared kernel and attainable offset geometry of the (4),(4) and (4),(2,2) cells; no independent-packet construction.

Boundary: RANK_THREE_K1_EDGE_ONLY_EXCLUDED__K2_FIVE_EDGE_CELL_PARTITION_EXCLUDED__SINGLETON_AND_SMALLER_K2_EDGE_CASES_OPEN.
