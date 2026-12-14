# SCC-001 — Conditional layer response: automatic joint-independence discovery

Status: exploratory mathematical result and opt-in executable candidate. Continues
the constructive obligation in [#1309](https://github.com/grandchallenge/MATHSOLVE/issues/1309)
and the conditional-character lemma recorded in
[comment 7697709842](https://github.com/grandchallenge/MATHSOLVE/issues/1309#issuecomment-7697709842).
It does not reopen the parked spectral lower-bound route, and does not rely on an
unverified arithmetic tensor geometry theorem.

## 1. Input model and discovery criterion

Take an actual chronological AND/XOR circuit. Assign each AND gate depth one plus
the largest depth of any preceding AND used by either operand (zero if no such
dependency exists). Require that every gate reference crosses exactly one depth
boundary and that the output reads only the final layer and raw inputs.
Unsupported layouts or excessive interface rank fail closed and may use the
existing hybrid solver. No unsupported layout is declared UNSAT.

Write E for the raw linear-form space, P_i for the span of the raw parts of the
operands in layer i, and O for the span of the raw output form. Define

    L = O + sum_i [P_i intersect (O + sum_{j != i} P_j)].

For every i, extend a basis of L by a selected list of original P_i forms.
Write V_i for the span of that selected list. Then P_i is contained in L+V_i
and V_i intersects L trivially.

**Joint-independence lemma.** The sum L + sum_i V_i is direct and equals
O + sum_i P_i.

Proof. Suppose sum_i v_i is in L, with v_i in V_i. By the definition of L,
write sum_i v_i = o + sum_i w_i, where o belongs to O and w_i belongs to
P_i intersect (O + sum_{j != i} P_j). Then for each i,

    v_i + w_i = o + sum_{j != i} (v_j + w_j)

belongs both to P_i and to O + sum_{j != i} P_j, hence to L. Consequently
v_i belongs to L, so v_i=0. The sum is direct. Equality of the full spans
follows from P_i contained in L+V_i and L,V_i contained in O+sum_i P_i.
The implementation separately verifies both the full rank and directness.

This is a whole-complement test, not a pairwise-intersection test. It captures
relations such as P_1=<x>, P_2=<y>, P_3=<x+y>, even though every pair intersects
trivially. Conditional on the values of the basis of L, values of the bases
of all V_i can be assigned independently. Every such joint assignment has
exactly 2^(N-dim(L+sum_i V_i)) raw-input preimages.

## 2. Exact response and composition

For layer i, form a basis U_i of the gate-linear combinations actually used
by the next layer (or final readout). This is a syntactic sufficient interface,
not a claim of optimality. After rewriting the actual operands in the discovered
coordinates, the U_i outputs are jointly quadratic in the private coordinates
of V_i, the shared coordinates of L, and the previous interface U_(i-1).

For each output character, compile its private polar form once into hyperbolic
pairs and radical directions. The radical conditions on the boundary are affine;
the phase is quadratic and the magnitude on the support is 2^(m-s), where m
is private rank and 2s is polar rank. This is the exact finite-field Gauss sum
lemma from the predecessor. Inverse Walsh transform recovers the nonnegative
integer joint response, including correlations among outputs.

For each shared assignment, compose successive responses by nonnegative
weighted sums over the previous interface. Sum the accepted final masses
and multiply by the number of unused raw directions. Directness proved above
ensures that the product of region multiplicities counts distinct original
assignments, without an assumption of independence of gate outputs. Witness
recovery uses positive predecessor entries, then private-coordinate self-reduction
using pinned exact character sums, then the protected linear preimage solver.
The resulting original input is checked on the original circuit.

For fixed shared rank b and maximum interface rank r, compilation, composition
and witness recovery are polynomial in the explicit circuit size. The counting
path evaluates at most 2^b sum_i 2^(r_(i-1)) reached response rows and at most
2^b sum_i 2^(r_(i-1)+r_i) transitions, where r_0=0. It compiles sum_i 2^r_i
characters, with polynomial work per character. Witness self-reduction adds
at most sum_i m_i 2^r_i character compilations. Rank discovery is polynomial.
This is a restricted-class bound, not a class-wide fixed-c SAT speedup. The
global retained L may be large even when more local separators would suffice.
The cap checks b and each r separately; combined boundary rank may be b+r.

## 3. Exact replay

Files: conditional_layer_sat.py and conditional_layer_sat_replay.py.
Uses protected affine_continuation_sat.py, relational_separator_sat.py and
hybrid_quadratic_sat.py unchanged. Candidate implements an opt-in solve_auto
dispatcher, not a change to the default protected solver.

Exact source head 8fd8f077a1d7d1f8affe6e1eaf93fa80fb6e9fc0. Solver blob
770f8f823ac94010504b8adf2383ab114731121e; replay blob
460b4146529f7e6621f1f72565c041a1ac88ca6f. CHAD Python 3.10.12, execution capture
c0dffb832f984eb1a02c642ee79c64b4; stdout SHA256
ec12c8bffbc82740386f41bd68cd3fd75c28e9e0b288953002a624ee858eb1c2.
Local authenticated execution, not independent provider attestation.

Replay: 72 exhaustive original-circuit count matches and 72 original-input
witnesses; 18 of these also matched the protected hybrid solver. Explicit
shared-input control returns one satisfying input; three-way correlation
control returns zero with all two raw directions retained; nonadjacent
dependency triggers hybrid fallback and matches enumeration. The constant
zero output control returns zero without a witness.

Matched larger generated circuits (dense invertible input changes, shared
raw inputs, adjacent depth dependencies), one observed whole-solver time
including discovery and witness per route:

| Raw bits | ANDs | Count | Conditional sec | Protected hybrid sec |
|---:|---:|---:|---:|---:|
| 13 | 24 | 5248 | 0.001720 | 0.016830 |
| 26 | 48 | 33554432 | 0.007566 | 0.193568 |
| 34 | 64 | 8594128896 | 0.015787 | 0.458661 |

Conditional transition counts 56,176,176; hybrid 1234,10874,8594, but their
transition units differ. Timings are matched observations, not statistically
established speedups. No comparison against mature SAT/#SAT systems.

Large generated control: 197 raw bits, 384 ANDs, 12 automatically identified
regions, 192 private directions, 2 shared directions, 3 unused directions;
11 two-bit interfaces and a final one-bit interface. Count

    100433633752497598728750983733615737463532935622124248236032

and original-input witness

    4444395376727602346979154207367166704002634651393946586464

verified. 46 counting character compilations, 180 reached rows, 688
transitions; 736 witness character compilations and 192 pinned response
rows. Whole conditional solve 0.469493 seconds. A second counting path using
the protected quadratic elimination separately at each reached boundary
agrees exactly (688 character sums, count-only 0.098358 seconds). That path
shares region discovery, not the new character compilation; it is not a
comparison with the complete protected hybrid solver on this large case,
nor a full independent audit of discovery. No exhaustive enumeration of
197 bits attempted. The reference count-only path being faster than the
whole new solve is not evidence for or against character compilation speed.

## 4. Disposition and next obligation

Exact executable candidate, narrow compositional class, no novelty or
certification claim. The result is a constructive example of preserving all
joint consequences necessary at a boundary while omitting private histories.
The next discriminating extension is to replace the global L by local
shared-form separators and support nonadjacent dependencies with explicit
live-state obligations; compare the full cost against both current exact
routes and independent counting tools. Do not count pairwise-disjoint raw
spans as independent without the whole-family condition. Do not infer a
general SAT speedup, complexity lower bound, or validation of the deeper
arithmetic tensor geometry spectral machinery.
