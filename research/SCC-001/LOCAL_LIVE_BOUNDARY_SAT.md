# SCC-001 — local live-boundary elimination

Continuation of #1639, protected c20fc1e4c1ccd8a5c577e636b55d1ee85fc9392d,
and #1628. Author-derived exploratory mathematics; no independent
certification, historical novelty, general fixed-c SAT or determinant claim.
The implementation reuses the protected conditional character compiler and
does not change any predecessor or default solver.

## 1. Exact forgetting

Partition the actual triangular history by depth, with one additional final
stage containing only the affine output readout. Gates in each ordinary stage
have no internal dependencies. Let P_i be the span of the raw linear parts of
the stage's operands (output form at the final stage). Write A_i=sum_{j<=i}P_j,
C_i=sum_{j>i}P_j, B_i=A_i intersect C_i. Empty spans at the endpoints are zero.

At stage i let H_i be a complement selected from P_i to B_(i-1) in
B_(i-1)+P_i. Since P_i lies in C_(i-1),
P_i intersect A_(i-1)=P_i intersect B_(i-1). Consequently H_i adds precisely
dim(A_i)-dim(A_(i-1)) new independent raw forms; its basis is independent of
ALL earlier acquired raw forms. The concatenation K of these bases is a basis
of A_final, not merely pairwise independent. The next boundary B_i lies in
B_(i-1)+P_i: for w in B_i decompose w=a+p, a in A_(i-1), p in P_i.
Then a=w+p lies in A_(i-1) intersect C_(i-1). Thus new boundary values
are linear functions of the old boundary and the fresh H_i values.

Let M_i be the mask of all gate coordinates computed through stage i.
For every operand or output readout in future stages project its gate mask
onto M_i, and take their span U_i. A basis of U_i is the complete live affine
gate-summary interface (constants stay with the actual operands).
Every current operand's past gate mask lies in U_(i-1). Every u in U_i has
past part u restricted to M_(i-1) lying in U_(i-1), because projection
commutes with XOR. Its remaining part is a linear combination of current
gate outputs. Nonadjacent references and readouts of earlier layers are
therefore permitted, without pretending that past gate variables are free.

The exact state after stage i is the joint values of B_i and U_i.
For any fixed previous state, each current operand is affine in the
independent fresh H_i values; current products are quadratic. The new
state is a vector of quadratic polynomials (including linear components)
in these fresh variables. The final stage instead emits the one-bit output.
The protected conditional character compiler gives its exact response
histogram by signed Gauss sums and inverse Walsh transform. A state
transition carries the number of fresh assignments for each new state,
not an assumption that the state bits or gates are independent.

## 2. Counting, reconstruction and resource law

Inductively the state mass equals the number of assignments to A_i that
evaluate the past history and induce that state. Initially there is one
assignment to zero space. Each previous assignment extends uniquely for
each H_i assignment, and all future observations of earlier raw forms or
gates factor through the retained joint state. Hence multiply by the
conditional histogram, sum over old states, and do not double count.
The final output-one mass times 2^(N-dim A_final) is exact #SAT.

Store one predecessor per positive next key. Backtrack from a positive
output-one state. In each region, use the protected pinned quadratic
character method to reconstruct one fresh assignment realizing the chosen
transition. Starting from the zero state, their concatenation realizes the
same trace; K is an actual raw basis, so a single linear preimage solve
returns an original assignment, checked on the literal circuit.
Zero output mass returns UNSAT; cap failure raises Unsupported, not UNSAT.

Let w_i=dim B_i+dim U_i, with w_0=0 at the initial empty state and the final
artificial output state width one (indexing here refers to successive cuts).
Let w=max w_i, j=max_i(w_(i-1)+w_i).
All preprocessing is polynomial binary linear algebra on explicit masks.
Counting compiles sum_i 2^w_i signed characters and evaluates at most
sum_i 2^w_(i-1) rows, each with at most 2^w_i entries. Reconstruction of one
witness adds at most sum_i dim(H_i) 2^w_i character compilations.
Thus deterministic O*(2^j) time, O*(2^w) space, including rank calculations,
integer arithmetic, retained predecessors and witness descent. O* suppresses
polynomial factors in circuit size. The cap bounds combined raw-plus-gate
width, not each component separately. No assertion of a small width for
all circuits or of optimality of depth ordering.

## 3. Scalable class and independent count

Take L disjoint connected bipartite graph banks, each with h independent
raw vertices, plus L+1 shared bits s_0,...,s_L. At layer i let p and q be
the previous two bank summaries (zero initially). Orient every edge from
black to white. Compute actual products (x_u+p+q)(x_v+p) on all edges,
and (s_i+p)s_(i+1). The XOR of these products is the next summary.
For the adjacent-only variant omit q. Output the last summary. Arbitrary
invertible linear changes of raw basis preserve every span dimension.

All bank coordinates occur; the only raw intersection at an interior cut
is the shared bit s_(i+1), since different banks are independent and the
shared bits form a path. At most two summary directions from completed
layers occur in any future projected gate mask. Hence combined width <=3
(or <=2 without q). The discovery algorithm finds these cuts without
being given the raw basis or bank memberships. In the adjacent-only variant
the global shared space of #1639 contains every one of the L-1 interior
shared bits. That solver enumerates 2^(L-1) shared assignments, even though
the local algorithm is polynomial. In the skip variant #1639 rejects the
layout. This separates these particular algorithms; other semantic
simplifications may also solve the family efficiently.

For any connected constant-degree regular bipartite expander bank after
the first, all edge factors depend on past summaries. #1628 eliminates
only raw-only banks, leaving these actual edge factors. At any balanced
partition of the edges of this bank, each vertex touched by both colors
contributes a common operand form x_u+p+q (black) or x_v+p (white).
These forms are independent by their distinct raw coordinates (all the
raw bank coordinates are retained by the #1628 reduction). The balanced
edge-cut expansion proof in #1568 therefore gives linear width in h for
every unchanged reduced factor tree of #1628 on such banks. Our fixed-width
algorithm has polynomial cost on this family. This is an asymptotic
separation from the stated implementations, not from arbitrary SAT
algorithms; the finite grid tests below do not establish the expander assertion.

Independent reference recurrence: for fixed p,q, translations of black
and white raw coordinates preserve the parity distribution of edge products.
If M is the black-white adjacency matrix, the signed sum of x^T M y
over all h coordinates is 2^(h-rank M), by summing over y first.
Thus the two bank-parity masses are explicit. Propagate integer mass
on (p,q,s_i), summing over the two possible fresh shared bits and the two
bank parities. The new summary is parity XOR ((s_i+p)*s_(i+1)).
This reference uses the known unmasked construction, not discovered cuts
or the conditional character compiler. It also demonstrates why the
family is semantically tractable, not a hard SAT benchmark.

## 4. Replay

PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/local_live_boundary_sat_replay.py

168 arbitrary small triangular histories compared to exhaustive raw
enumeration, 146 positive original witnesses, 30 also compared to #1628.
Explicit three-way raw-span dependence, late readout, cap rejection.
Eight scaled dense-basis chain cases, all matched independent recurrence
and original witnesses. Small cases compared to raw enumeration when
N<=18; four matched #1628 chain controls, two also #1639. Largest
411 raw bits,600 actual ANDs,24 layers, raw width 1, gate width 2,
combined width 3, join width 6,184 counting characters,183 response rows,
1400 transitions,3098 witness characters. Adjacent-only 321-bit/416-AND
control: global shared rank 31, local width 2,496 transitions; #1639 cap
rejected. Larger #1628 baseline not executed. Operation units differ,
no wall-time superiority assertion. Initial broad random test with cap20
timed out; bounded replay reduced to at most six gates per small fixture
and cap8, with separate cap rejection. No failed comparison observed.

Capture 2d8ab5cf93be4086b85bdef0a0ab4c89, receipt
40a5cb74a2ddcb9217e197b4a916e5aa19f3dddf05cc35d9cad2da54dcb35d75.
Solver SHA256 9807a2aeb2ddb416914f6e69e9fc62886666df75ac6bb15473522a4cd2ab663f;
replay f8748cfb532298b2e27f54a4733578b6de706af77f080be9818145643d89be76;
log 78ec05891bdd6afe4cc07d9a5b6843069344e5c177e9c9a5e8f51c4fc0298ffe.

## 5. Next material target

Remove the imposed depth ordering as a bottleneck by discovering a
costed region decomposition with live shared-form obligations, or a
scalable falsifier of a proposed scheduling guarantee. Distinguish
semantic response cost from necessary acquisition and charge discovery,
conditioning, transitions, and original witness recovery. General
fixed-c SAT speedup and determinant M3 remain open.
