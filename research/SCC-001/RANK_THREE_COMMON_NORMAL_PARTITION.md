# SCC-001: common normal partition excludes the saturated three-edge sector

Status: author-derived exploratory mathematics and exact necessary-envelope replay, not independent certification or novelty. Continues RANK_THREE_SMALL_KERNEL, protected b7d55bb7ae67c2bda2b1a86a10a48c007fd972fd (#1627). Same sixteen-input switched-bent target and ten-AND budget. Rank-three, zero absent, common kernel dimension one, exactly three attainable low flags, all edges, deletion losses (2,1,1). This is the residual three-edge-only case in predecessor section 3. No expansion of the retired orbit-dimension route.

## 1. A common-family invariant from RH-A26

RH-A26 core argument and orbital validation (MATHFORGE #735, protected b1505b9d6105001268e09a732c7f907bd4647296) compare upper and lower constraints on the same selected family. Here the independent ingredients are the target's constant odd bit modulo eight, the raw deletion-loss capacities, and the chronological constraint on one actual feedback matrix. We transfer the same-family discipline, not the number-theoretic theorem or a charge for orbit dimension.

Let E be the 20-dimensional raw pair space, D the actual rank-three feedback map, U=ker D, R=row D in E*, M the common surjective frequency map, and K0=U intersect ker M a line. Thus M(U) is the whole sixteen-dimensional frequency space. For a flag I let W_I in E* be the coordinate covector span on its raw pairs. Let C_I be the span of feedback columns outside I and d_I=3-dim C_I=dim(R intersect W_I), as in the predecessor. The common normal space of the raw zero-coordinate directions on U, before quotienting by K0, is

$$
A_I=(W_I+R)/R\subset U^*.
$$

The normal space of the projected affine support in the dual of U/K0 is N_I=A_I intersect K0^perp. All these spaces are in the SAME quotient of the SAME raw dual. In particular

$$
\dim(A_I\cap A_J)=2|I\cap J|+d_{I\cup J}-d_I-d_J.
$$

Indeed dim A_I=2|I|-d_I and A_I+A_J=A_(I union J), so this is the dimension formula. No new spectral representation or independent local normal choices are involved.

## 2. Saturation forces a common normal partition

In the stated sector, an edge packet contributes modulo eight only if K0 projects injectively onto its two pairs; otherwise every fibre has two signs and the signed multiple of four vanishes modulo eight. With injectivity, every point in the affine projected support contributes four modulo eight, irrespective of its sign. The support has codimension 3-d_I: the raw directions have dimension 17-4+d_I and the projection is injective there. Hence the high-loss edge H has support of measure 1/2; the two low-loss edges B,C have supports of measure 1/4 each. The target's odd bit after division by four is identically one, as used in the predecessor. All other packets are multiples of eight or empty. The sum of the three support measures is exactly one. Their XOR is identically one, so at every frequency exactly one support occurs (the integer multiplicity is odd and its mean is one). These supports partition the frequency space.

The two low supports partition the affine hyperplane complementary to the high support. Inside that hyperplane they are disjoint affine hyperplanes; their linear directions must coincide, since two distinct linear normals give a nonempty intersection for any affine offsets. Their ambient normal spaces therefore coincide and contain the high normal line:

$$
N_B=N_C,\qquad \dim N_B=2,\qquad N_H\subset N_B.
$$

Since N_I is contained in A_I, the intersection dimension identity forces B and C to meet: if disjoint, the dimension is at most 3-1-1=1. The same argument forces H to meet each low edge: if disjoint, the dimension is at most 3-2-1=0. For B,C meeting at one vertex, dim(A_B intersect A_C)=d_(B union C), so d_(B union C)>=2.

## 3. Strict chronology makes this partition impossible

Three distinct pairwise-intersecting edges form a triangle or a star. A triangle is impossible because the sum of its three flags is zero, and an affine space is closed under sums of three of its points, whereas zero is absent. Write the star as H={c,a}, B={c,b}, C={c,d}, with distinct leaves. Write P_i for the feedback column span at pair i, and O for the aggregate span outside these four vertices.

Since d_H=2, C_H is a line L; P_b,P_d and O lie in L. Since d_(B union C)>=2, the span P_a+O has dimension at most one. But C_B=P_a+P_d+O has dimension two. Thus P_a is a line L' different from L; O=0 and P_d=L. Likewise C_C=P_a+P_b+O has dimension two, so P_b=L. In particular C_B=C_C=L+L'.

All three raw strata are nonempty for one common affine offset. Their flag differences belong to the corresponding sums of complementary spans. Therefore e_a+e_b lies in C_H+C_B=L+L', and e_b+e_d lies in C_B+C_C=L+L'. These two full gate masks are independent, so the plane L+L' is exactly the even-parity plane supported on the three leaf indices a,b,d. In particular every nonzero vector of L has weight two on those three leaves and vanishes at every other gate. But P_b=P_d=L and every column at a gate is supported strictly BEFORE that gate. A common vector in P_b and P_d can be supported only strictly before min(b,d). Among the three leaves only a could lie there. No nonzero weight-two vector can have such support. Contradiction.

The proof is symbolic and depends on predecessor target and rank-three mass hypotheses; no search over actual circuits is required. The entire previously remaining three-attainable-edge-only k=1 sector is empty. Cases with four or five attainable edges, singleton packets, k=2, or ranks four and five are not excluded by this argument. Numerical AND interval [10,16] unchanged. In particular this is not the unrestricted superlinear determinant milestone and not a new general spectral-price law.

## 4. Exact replay

The predecessor replay is extended with an optional partition mode, preserving both original baseline modes. Compile rank_three_small_kernel_replay.cpp with g++ -O3 -std=c++17 -Wall -Wextra -Werror. Run with arguments 1, 2, and 1 partition. For the saturated case the additional necessary test checks pairwise edge intersection and rank of columns outside the union of the low edges at most one; the same common span tuples, affine offsets and retained-endpoint chronology are used. Every one of the 336 newly tested envelopes violates this test. Original k=1 count 15432, k=2 count 19344, enhanced k=1 count 15096; no three-edge-only profile remains. These are relaxed necessary-envelope counts, not actual circuits. The proof above, rather than the census, establishes the exclusion. Initial replay capture ee70bdee81ae434ea38f058a746b7beb; final exact committed replay required separately.

Boundary: RANK_THREE_K1_SATURATED_THREE_EDGE_COMMON_NORMAL_PARTITION_EXCLUDED__FOUR_OR_FIVE_EDGE_AND_SINGLETON_SECTORS_OPEN. No claim promotion or new work package.
