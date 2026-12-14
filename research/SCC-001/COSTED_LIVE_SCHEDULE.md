# SCC-001 — costed discovery of live-boundary schedules

Continues protected #1641 (merge 955a07972f36435a7a497ee63aa3b474ce3fb346)
and #1639, within #1309. Inspection base fa087b5d6e0f1821b88eb1928c8f1cadeb0e8074.
Author-side exploratory mathematics; no MATHCERT certification, historical
novelty, unrestricted SAT speedup, determinant lower bound or verification of
the deeper arithmetic tensor geometry spectral theorems.

## 1. Schedule-independent exactness

A legal schedule partitions all actual chronological AND gates into nonempty
stages such that every gate reference points to a strictly earlier stage.
Gates within each stage thus form an antichain. The final affine output is a
separate last stage. Gates outside the output cone are also included; there is
no semantic rewriting or deletion. The original literal history and raw input
coordinate space remain unchanged.

For any such schedule the #1641 proof applies verbatim: write P_i for the
raw span used by stage i, A_i and C_i for the cumulative prefix and suffix
spans, B_i=A_i intersect C_i, and U_i for the span of every future gate-mask
projection onto the set of gates already computed. Since every current raw
form lies in C_(i-1), its intersection with previously acquired raw directions
is exactly its intersection with B_(i-1). The new complement H_i is globally
independent of all preceding acquisitions. Current gate operands are affine
in H_i and the old (B,U) values; the next (B,U) and final output are quadratic
in H_i. The exact conditional character response, nonnegative mass transport
and witness descent are consequently unchanged. No gate-summary independence
is assumed. All original dependency and output-mask constraints are checked.

The default depth schedule remains unchanged. The opt-in solve_local(c,cap,
stages) now accepts verified schedules. Invalid partitions, missing or
duplicate gates, forward dependencies or same-stage dependencies raise
ValueError. Excessive live width raises Unsupported, not false UNSAT.

## 2. Acquisition schedule selection

Discover up to five legal candidates from the actual gate history:
global depth order; iterative dependency-first DFS from the literal output
in both index directions; weak gate-component order in both directions, with
depth order within each component. Include any remaining dead gates in DFS.
Group consecutive gates of equal original depth into stages; these gates
cannot depend on one another. Deduplicate identical stage sequences.

For each candidate calculate exact cut ranks using binary linear algebra
only, before compiling a numerical response. Let w_i=dim(B_i)+dim(U_i),
with zero initial state and one-bit final output. Let m_i=dim(H_i).
Use the integer proxy

    C = sum_i [2^(w_(i-1)+w_i) + (1+m_i) 2^w_i].

The first term bounds the total number of response entries traversed at stage
i; the second counts character compilations including worst-case one-witness
self-reduction. With polynomial arithmetic/preprocessing factors, this gives
an upper-work estimate for the implemented exact solver, not elapsed time
or an intrinsic lower bound. The rank-only profiling and fixed candidate
portfolio are polynomial in explicit circuit size; large powers of two in
the profile are represented as binary integers of polynomial bit length.
Select minimum C subject to maximum combined width <= cap, with width and
name tie breaks. If the old depth schedule is feasible, selected C <= its C.
This does not guarantee actual wall-time improvement or optimal ordering.
All selected actual compiler widths and ranks are checked against the profile.

## 3. Growing connected class: exponential versus polynomial schedule proxy

Let h=2^k disjoint branches each contain r>=2 quadratic banks. Each branch
has raw bits s_0,...,s_r and independent pairs (a_i,b_i). Starting p_0=0, its
two actual gates at bank i give the XOR summary

    p_i = (a_i+p_(i-1))*b_i + (s_(i-1)+p_(i-1))*s_i.

Combine the h terminal summaries by a balanced AND tree. Thus the gate graph
is connected, not a union of weak components. Allow any invertible linear
change of raw input coordinates.

In global depth order, after the first bank of all branches, the h raw bits
s_1 (one per branch) belong to both prefix and suffix spans; the h distinct
first-bank gate summaries are required separately by future operands.
They have disjoint supports in the gate coordinate space, so the combined
width is 2h at that cut. The depth solver's explicit character compilation
contains at least 2^(2h) terms; its work proxy grows exponentially in h.
This is a limitation of that solver representation, not a necessary cost
for SAT, #SAT or for all orders of the same history.

Dependency-first DFS of the balanced tree completes each leaf branch before
continuing to the next. Within a branch, the ascending dependency order
visits the previous bank's two gates together before advancing; the two
same-depth gates are grouped into a stage. Only s_i crosses a raw cut inside
the active branch, so raw width <=1; at branch boundaries raw width is zero.
At most k completed left-subtree summaries can await a right subtree, and at
most one current bank summary is live in addition. Thus gate width <=k+1
and combined width <=k+2. Merging consecutive equal-depth groups only
removes cut endpoints, never adds a larger endpoint. Since each ordinary
bank acquires at most four new raw directions and the tree acquires none,
the proxy is O(hr*2^(2(k+2))) = O(h^3 r). Polynomial profiling included.
The portfolio contains this order, so for cap >= k+2 its selected proxy is
no larger. Invertible dense raw basis changes preserve the rank proof.

For independent verification on this family, propagate the branch count
on (p,s) by enumerating just the three fresh bits (a,b,t=s_i) at each bank:
new p=((a+old p)*b)+((old s+old p)*t). Start with both s_0 values,
p_0=0. The sum of p_r=1 masses, raised to the h-th power, is the exact
root-one count by branch independence. This recurrence uses the construction,
not discovered ranks or character compiler. The family has an easy semantic
solution; it is deliberately a discriminating ordering test, not a hard SAT
benchmark.

## 4. Exact CHAD replay

Run from research/SCC-001:

    PYTHONDONTWRITEBYTECODE=1 python3 scheduled_live_sat_replay.py
    PYTHONDONTWRITEBYTECODE=1 python3 local_live_boundary_sat_replay.py

Executable source head 89fdf69522ff107702f21792c88feec1f75cc62b.
Modified local_live_boundary_sat.py blob
01644d6ad2ec3e90c0fe5e9e8193cd7ce07cdf12; scheduler blob
c44d7e554fd19c63e52332742802ea8a958e732a; new replay blob
d4690c5bcf1c591bb7fb8bc40dbb54925122a1c7. Exact source readback matched all
eight blobs. Python 3.10.12. Main execution capture
db46786bb39b446c81133538db51e119, receipt
95ea04d2329b99ce544cbeef8a35fdcfc93122687842786ff1a35afcc989e900,
stdout SHA256 7588095cf0fb94422594dea244c5f8c31791e822cba317e969a1c4713873f239.
Local OS execution capture, not independently attested. 112 exhaustive
arbitrary histories; 97 positive witnesses; 159 all-candidate plan solves
matched the exact count and predicted width; four invalid schedules rejected.
All six dense tree cases matched the independent recurrence and original
witness. For 1 and 2 branches also raw enumeration. Three matched depth
runs including full solve and witness; remaining depth profiles rejected
by the pre-existing cap 12, not executed exponentially.

| Branches | Banks/branch | Inputs | ANDs | Depth width | Selected width | Depth proxy | Selected proxy |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 10 | 6 | 2 | 2 | 78 | 78 |
| 2 | 2 | 14 | 9 | 4 | 3 | 268 | 160 |
| 4 | 2 | 28 | 19 | 8 | 4 | 8996 | 614 |
| 8 | 2 | 56 | 39 | 16 | 5 | 19016036 | 2536 |
| 16 | 3 | 160 | 111 | 32 | 6 | 18447026042627494244 | 22398 |
| 32 | 3 | 320 | 223 | 64 | 7 | 340282367000166630165050131648985764196 | 104688 |

Observed full-solver seconds, including schedule discovery and witness,
selected versus depth: (0.001378,0.000982), (0.002269,0.011223),
(0.010973,0.777927). For 32 branches selected 1.604335s, 2674 character
compilations, 2673 response rows, 93752 transitions, 8262 witness character
compilations and 320 pinned rows. No actual large-depth runtime comparison;
single observed timings only. Proxy not a measurement of actual work.
Exact 320-bit root-one count equals 360^32. Predecessor regression passed
with unchanged exact stdout SHA256
78ec05891bdd6afe4cc07d9a5b6843069344e5c177e9c9a5e8f51c4fc0298ffe;
capture b435ce509203449cb1d06fb7de5ae1d2 and receipt
f48950605ac943e191c865bf57de0093542930e1315458fc0b83fb4e85ea47ad.

## 5. Disposition

Opt-in, exact, costed scheduling rather than a general schedule theorem.
The current candidates depend on index order and simple dependency structure;
they need not find any low-width schedule that exists. Dense raw basis changes
are harmless, but cross-component raw relations and DAGs with highly shared
descendants can defeat the heuristic. Do not infer that small width is
necessary for easy inference, or that these examples establish novelty,
an unrestricted SAT speedup, or the ATG spectral theorem. Next obligation:
a costed adaptive scheduler that can split or fuse independent ready banks
based on joint live rank and conditional response cost, tested on a
discriminating connected family not solved well by this fixed portfolio;
or a scalable counterexample to the proposed acquisition guarantee.
