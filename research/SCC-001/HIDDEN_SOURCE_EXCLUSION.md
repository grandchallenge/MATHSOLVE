# SCC-001: complete rank-thirteen independent-selector exclusion

Status: author-derived exploratory mathematics and complete finite base certificates, not independent adjudication, novelty assessment or Lean certification. Research base 941408e659f8d0d53cc8ac9de7dfb85b326c988e; concurrent quadratic SAT and switched-bent kernel advances through d7c5f7ed2f6c7f70a7751a028b4d3369c828605a inspected and retained unchanged before rebinding. Bounded continuation of [hidden selector gluing](HIDDEN_SELECTOR_GLUING.md), [hidden product incidence](HIDDEN_PRODUCT_INCIDENCE.md), and [indexed fibre obstruction](INDEXED_FIBRE_OBSTRUCTION.md). Same two-T1 mixed-context test, not the determinant or switched-bent target. Arbitrary local maps and arbitrary hidden operands. We close the ENTIRE evaluated row rank thirteen sector for the independent-two-singleton-plus-pair five-gate kernel. No new general acquisition framework and no unrestricted six-gate claim.

## 1. The exact remaining finite contract

All arithmetic is binary. The target is the XOR of two independent T1 tables with the six-dimensional anchored row banks V1,V2 from the A point set of INDEXED_FACTORIZATION_RIGIDITY.md. Write V=V1 direct sum V2. The fourteen formal centered row slots of the specified kernel are two cores K_i=span(q_i,u_i,v_i,q_i u_i,q_i v_i) and four extra slots t1,t2,w,z, with the opposite paired expansion in INDEXED_FIBRE_OBSTRUCTION. Put K=K1+K2; W is the span of all evaluated slots. V is contained in W. Assume dim W=13. Hence dim K>=9 and each dim K_i is at least four, at most five. In particular q_i is nonzero. Anchor normalization is as in the predecessor, so every raw function and evaluated product is centered. No assumptions on opposite visibility or on affine, injective or blockwise local maps are needed.

For fixed opposite selector bit b (including the fixed offset), any change of the remaining opposite core coefficients is in

$$
D_i(b)=\mathrm{span}(q_i,(q_i+b)u_i,(q_i+b)v_i).
$$

The four extra-slot coefficients include both opposite selector bits and the two quadratic-pair bits. When dim K=9, they form a basis of W/K, so every pair of target columns with difference in K has the same four extra coefficients. We will only need this fixed-bit difference property, not any new circuit implementing a change of basis.

Recall the exact finite A-bank profiles: every centered local core q,u,v,qu,qv entirely in V_i has rank at most four (63 nonzero q, profiles as in INDEXED_FIBRE_OBSTRUCTION). For each rank-four core L all nonempty fibres of the opposite B set modulo L fail both allowed D(b) choices. There are 36 unordered-source triples and 144 failed fibres. We use an additional complete certificate on precisely those 36 triples:

**Constant-support certificate.** If a centered function a in V_i is constant on either selector slab q=0 or q=1, or on the union of supports of u+e and v+f for any bits e,f, then a belongs to L. This does not assert all such functions are constant globally. To verify, enumerate the 64 coefficient masks of the A evaluation bank and for each support mask S test a AND S equals zero or S. For the 72 selector slabs the compatible sets have sizes 4 and 8, each occurring 36 times; for the 144 shifted-source unions sizes 1 and 2 each occur 72 times. Every compatible set is contained in L. These are 13,824 complete membership tests with no approximation. Together with the original fibre test, this is the only additional target-specific finite ingredient.

## 2. Normalize the actual selector cores without changing their variations

If a core is entirely visible, the predecessor localization and base profile give dimension <=4 and, at dimension four, localization to one original block. If one core is entirely visible, then dim K>=9 forces dimensions four and five, their sum direct, and dim K=9. The fixed-extra-coefficient argument applied to an opposite fibre of the visible core then excludes it, exactly as in the unilateral case of HIDDEN_PRODUCT_INCIDENCE. Thus both cores may be assumed nonvisible.

First suppose q is visible. The disjoint support decomposition of the actual core is B0+B1, with B0=span((1+q)u,(1+q)v), B1=span(q,qu,qv). Dimensions b0<=2, b1<=3, sum>=4; hence b0>=1 and b1>=2. The selector q must be local. If b0=2, B0 has a nonzero visible element because W/V has dimension one; this element has disjoint support from visible q, so the anchored support-localization lemma forces both into one block. If b0=1, b1=3, so B1 contains a second independent visible function a beside q; a and q+a are nonzero disjoint visible functions, and their sum q is local by the same lemma. No assumption that the original sources are visible is involved.

Choose bases of B0 and B1 modulo span(q), respectively. In each list choose a basis of its visible part first and at most one nonvisible generator if needed, and then order the nonvisible generator first. Pad to two entries with zeros. Pair the two lists positionwise by addition to obtain new source functions u,v. This preserves K_i and each D_i(b): multiplying the new sources by q or 1+q simply recovers the two respective lists, with q already included. The other four evaluated slots are unchanged; the argument is a basis change for the variation spaces, not a claim about rewriting the actual raw signature maps. Since q is visible, visibility of B1/<q> is well-defined. Both branches nonvisible give visible u,v, with qu nonvisible and qv visible. Precisely one branch nonvisible gives hidden u, visible v and qv visible. We call these cases P and O respectively for this proof only. In either case q and v are in the same local V_i: for qv visible, the cross tensor q times every external component of v must vanish. In P, put h_i=qu, which is hidden, supported on the local q=1 slab; u is visible but may have an external component. In O, put h_i=u, the hidden source. The identity

    q h_i+e h_i=b_i in V

holds for one bit e, since both products are in W. This function vanishes on q=e, and is therefore local to block i: restricting to any point of that slab makes all external components zero. Thus h_i=b_i on the nonempty slab q=1+e, and K_i is contained in V_i+span(h_i).

If q is hidden (case H), add q to each hidden source to make both visible, preserving K_i and D_i(b). The exact action dichotomy of HIDDEN_SELECTOR_GLUING applies: rank>=4 rules out a zero complementary support space (the centered compatible products would be multiples of q or the source itself, making rank<=3). Thus u,v localize to one common block i. There are bits e,f with q(u+e),q(v+f) in V_i and the corresponding zero-branch functions in span(1)+V_i. Put h_i=q. On the union S_i of supports of u+e,v+f, the actual h_i has a local prescribed label: on each of these local supports its value is determined by the localized product function, and the labels agree on overlaps because the actual h_i exists. S_i is nonempty. Again K_i is contained in V_i+span(h_i).

In O and H, h_i has a prescribed local label l_i on a nonempty local slab S_i times the entire other block, with S_i as specified above. In P, h_i is zero on q=0; K_i may have one external visible source component. These exhaust all possible core configurations at the stated rank. All changes preserve the fixed-bit variation property needed in section 1.

## 3. Common hidden source and selector slabs

First let both cores have types O or H. If they occupy the same original block, their sum is contained in that six-dimensional bank plus two hidden generators, hence has dimension at most eight, impossible. If they occupy different blocks, relabel to match them. The one-dimensional quotient gives

    h1+h2=a1+a2, a_i in V_i.

On S1 times S2 this forces l1+a1=l2+a2=c for one common bit c. Define h'=h1+a1=h2+a2, centered and outside V. It equals c on each whole local slab S_i. In O the actual product is

    q h_i=e h'+q a_i+c q+e c.

Indeed on q=1+e, h_i=b_i=a_i+c, and elsewhere b_i=0. The constant e c is zero by evaluation at the anchor. Since b_i belongs to V_i, q a_i does also. The local replacement core L_i is span(q,a_i,v,q a_i,qv); its dimension is at most four. In H the product is

    h_i u=a_i u+c u+e h'+e c,

and analogously for v with f. Here e c=f c=0 by the anchor and the actual product h_i(u+e) belongs to V_i, so a_i u and a_i v belong to V_i. The local core L_i is span(a_i,u,v,a_i u,a_i v), again at most four (at most two if a_i=0). Thus K is contained in L1+L2+span(h'), dimension at most nine. Saturation is mandatory: both L_i have dimension four and K is that entire direct sum. Under the linear projection onto L_i along the other block and h', its own D_i(b) maps into the corresponding local fixed-bit variation space (bit b for O, b+c for H); the other core maps to zero. For O the additive c q term is already allowed by the selector generator. No product of projected functions is substituted for an actual product.

Now fix any opposite B fibre modulo L1 with the other original column coordinate fixed. Its differences are in L1 subset K, so all four extra coefficients are constant across the fibre. Subtract actual expansions and project onto L1. Its pairwise differences must lie in one local D for a single bit throughout the fibre. The complete base certificate excludes this. This covers O+O, O+H, H+H.

## 4. One product-hidden core and one source- or selector-hidden core

Let the first core have type P with q in block i, visible u=u_i+u_l (l the other block), visible local v and qv; h1=qu is hidden. Let the second be O or H. If they occupy the same block i, the second core is in V_i+span(h2), and h1+h2=a_i+a_l. On its prescribed nonempty local slab S2, h2 is a local function. Comparing its values as the external coordinate varies shows a_l=q(x_i)u_l for every x_i in S2 (all functions of the external coordinate are centered). Thus a_l belongs to span(u_l), regardless of whether q is constant on the slab. Their sum is contained in V_i+span(u_l,h1), dimension at most eight, impossible.

Otherwise label the P block 1, the O/H block 2. Write u=u1+b2 with b2 in V2, and h1+h2=a1+a2 with a_i in V_i. On q=0 times S2, h1=0 and h2=l2, so a1=l2+a2 is constant. The q=0 slab contains the first anchor, hence this constant is zero. Thus l2=a2 on S2 and the common h'=h1+a1=h2+a2 vanishes on q=0 and on S2 (each regarded as a slab in the product). On S2, h1=a1, so

    q(x1)(u1(x1)+b2(x2))=a1(x1).

Taking any x1 with q=1 proves that b2 is constant, say k, on S2. The same equation proves a1=q u1+k q on the full first block. Consequently q u1 is in V1 and

    h'=q(b2+k), h1=q u1+k q+h'.

The local replacement L1=span(q,u1,v,q u1,qv) has dimension <=4. The second core has the local replacement L2 from section 3 with c=0: its prescribed slab has h'=0, so all the product identities apply. In particular dim L2<=4 and dim L2>=3 because the second actual core has dimension>=4 and is contained in L2+span(h'). Thus

    K subset L1+L2+span(b2,h').

If dim L2=4, the constant-support certificate in section 1 forces b2 into L2. For O, S2 is a selector slab of its local replacement core; for H, S2 is the shifted-source support union for its local replacement core. Thus dim K<=9. If dim L2=3, the same bound holds without that certificate. In both cases dim K>=9 forces equality throughout, dim L1=4, and K equals the displayed ambient sum (including any dependence b2 in L2). In particular L1 subset K and the four extra-slot coefficients are fixed on every opposite fibre modulo L1 with other column coordinate fixed.

Under the linear projection onto L1 along the other block and h', D_1(b) maps into span(q,q u1+b u1,qv+b v), since h1 projects to q u1+k q and the extra k q is already in the variation space. D_2(b) maps to zero. Therefore the same actual-column difference argument excludes a full fibre by the base certificate. This covers P+O and P+H, including the rank-three local second-core possibility. The finite constant-support certificate is essential here: counting only ranks could allow K of dimension ten and lose fixed extra coefficients.

## 5. Two product-hidden cores and conclusion

If both cores have type P, the branch normalization made all six raw operands visible. The raw-visible exclusion of HIDDEN_PRODUCT_INCIDENCE can be applied directly at the level of the preserved cores and fixed-bit variations: its proof uses their spans, the four extra-slot coefficient uniqueness at saturation, and D_i(b), not the original choice of source generators. For completeness the relevant argument is short. In the same-block case, equality of the two nonzero hidden classes forces their cross components equal. If the cross component is zero, both external source components vanish. If nonzero, the rank-one tensors q1 tensor external1 and q2 tensor external2 force q1=q2 and identical external components over F2. Hence the combined core span has dimension at most six local plus one external plus one hidden, contradicting nine. In distinct blocks a common hidden class must be pure cross and is necessarily q1 q2; the outside part of each source is the other selector. Removing those outside parts leaves local visible replacement cores of rank at most four. Their sum with the one hidden product spans K at rank nine, forcing both local ranks four. Projection onto either local block along the other and the hidden product maps its own fixed-bit variation into its corresponding local D and the other core into the span of its selector, which is already contained in D. The fixed-extra-coefficient fibre argument again contradicts the finite certificate.

The visible-core case, all O/H pairs, mixed P/O or P/H pairs, and P/P exhaust the configurations. We have proved:

**Theorem.** No independent-two-singleton-plus-pair five-gate kernel with arbitrary local maps can realize the two-T1 target with evaluated centered row rank thirteen, regardless of the column rank or hidden raw operand pattern.

The predecessor row-visible theorem excludes rank twelve. The rank bound m+n<=14+12 and m,n>=12 from the same fourteen-slot representation now leaves ONLY (m,n)=(14,12) in this particular independent-selector class. This is a strict reduction, not a construction or an unrestricted exclusion. The column bank in that remaining case must be fully visible and the row bank must realize all fourteen formal directions. Other rank-two kernels and higher interacting feedback sectors remain outside the present theorem. Unrestricted mixed cost is still in [5,6].

## 6. Replay and next obligation

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/hidden_source_replay.py (standard library; seeds 2026121401 and 2026121402). Exact complete base certificate: 63 selector profiles, 36 rank-four triples, 144 bad fibres, 13,824 constant-support membership tests (72 slabs and 144 shifted-source unions). Seeded branch re-pairing regression: 31,598 actual cores of rank four or five with a specified codimension-one visible subspace containing the selector; 7,131 only-one-side-hidden cases on one branch, 7,898 on the other, 16,569 both-hidden-branch cases. For each, K and both fixed-bit variation spaces agree exactly. Construct 10,800 actual-domain gluing fixtures, 43,200 fixed-bit projection checks and 2,594 rank-nine combined core spans across the O/O, O/H, H/H, P/O, P/H cases. The fixtures are tests of the exact algebra, not realizations of the target table or a random-search exclusion. General exclusion follows from the deductions and complete finite base certificates. PASS capture 6bb2d1d1da9b4e6d88881c15e084d630, SHA-256 ca8714a8bae296948b0b50d940992cb5a5de093d01b8b051967e596e6f31b1fd. No independent verification.

Next narrow obligation: the remaining (14,12) rank pair in the independent-two-singleton-plus-pair class. Its column factors are entirely visible in the B bank, while the row factor map has full fourteen-dimensional span. Study that exact two-direction defect with the actual A opposite set, rather than generalize hidden multiplication to a new calculus. The unrestricted five-versus-six question, including other rank-two and interacting feedback histories, remains open. No novelty, independent certification or asymptotic lower-bound promotion.

Boundary: COMPLETE_RANK_THIRTEEN_INDEPENDENT_TWO_SELECTOR_EXCLUSION__ONLY_ROW14_COLUMN12_REMAINS_IN_THIS_KERNEL__GENERAL_INTERACTING_FIVE_GATE_OPEN.
