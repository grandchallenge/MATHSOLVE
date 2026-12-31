# SCC finite calibration: rank-five intersection-three, two-low alternative excluded

2026-12-14. Direct SPS continuation of the protected DET3_SEVEN_GATE_RANK5_PACKET_ENVELOPE.md (#1620), DET3_SEVEN_GATE_RANK5_THREE_LOW_EXCLUSION.md, and prior seven-gate Gauss rigidity. Inspection base 941408e659f8d0d53cc8ac9de7dfb85b326c988e. Bounded internal mathematical research. The seven-gate budget remains unresolved.

**Theorem.** In a hypothetical seven-AND realization of the binary determinant of order three with feedback rank five and common frequency/feedback kernel intersection dimension three, the exceptional syndrome cell cannot have two nonempty low-amplitude Gauss packets. The preceding proof already excludes three lows. Only the one-low alternative remains in this sector.

## 1. The actual common polar and the local counterexample

Let E be the fourteen-dimensional formal operand frequency space. Use the common frequency projection M of rank nine and feedback map D of rank five. Let K0 be their common kernel, dimension three, R the rowspace of D, and V the annihilator of K0, dimension eleven. The common syndrome-cell direction space identifies with ker D / K0, dimension six, through M. The actual common quadratic phase Q has alternating polar B, a direct sum of seven nondegenerate two-dimensional alternating pair forms. Its affine terms do not affect B.

As in #1620, remove the common affine output translation and overall sign, and divide the scaled spectrum by four. The exceptional cell contains zero. The signed target T is 11 at zero, 3 at rank one, -1 at rank two, 1 at rank three. Exactly two nonempty unit-amplitude packets must be complementary halfspaces. The only remaining magnitude pair is (2,8); the pairs (4,8),(4,16) were excluded in #1620. The magnitude-eight packet is supported at zero alone. The magnitude-two packet has a linear support F containing all rank-one points, and the two unit packets have common direction hyperplane H. Write I=F intersect H.

The local envelope of #1620 gives precisely 155 (F,H) choices in the five surviving determinant-preserving symmetry orbits. On F the negative-sign bit of the middle packet must equal the rank-two indicator. On each low halfspace it equals the restriction of r2+1_F r_ge2. Thus the two low signs and the middle sign have fixed quadratic polars on their direction spaces. The supports of the low packets have different affine offsets; their directions coincide. We permit both orders of the low packets. The earlier local counterexample fits the signed target perfectly, but did not supply a common B and one rowspace R.

## 2. Exact Gauss tangent-lift polar law

For a label L let A_L be the coordinate covector space supported on its inactive pairs. Let Z_L be its annihilator in K0. The previous exact normal formula constructs N_L in V from consistency relations in A_L intersect V and the corrected B(k,-) forms for k in the radical of B restricted to Z_L. If the scaled (before division by four) packet magnitude is 2^a, then dim N_L=2a-3. For a nonempty support its direction-space codimension is dim N_L-dim(N_L intersect R).

We need more than this codimension. Define the actual tangent lift space

$$
G_L=\ker D\cap\mathrm{ann}(A_L)\cap Z_L^\perp
$$

where the last orthogonal complement is for the common alternating B on E. Then the support direction of the packet is exactly the image of G_L in ker D/K0. On that image the packet's negative-sign quadratic polar is

$$
\beta_L([z],[z'])=B(z,z'),\qquad z,z'\in G_L.
$$

Proof. Translate one supported frequency within its cell. A displacement lifts to a vector in ker D. It is a displacement of the zero-pair support iff it has a representative z annihilating A_L. The affine radical equations for the Gauss sum remain satisfied exactly when B(z,k)=0 for every k in the radical of B restricted to Z_L. In that case the linear functional B(z,-) on Z_L belongs to the image of the polar map of Z_L (the image is the annihilator of its radical). Thus adding a member of Z_L to z makes z orthogonal to ALL of Z_L. Conversely such a representative satisfies every support equation. This proves the image claim. Two such representatives differ by a vector of Z_L intersect Z_L^perp, which is orthogonal to G_L. Hence the displayed bilinear form is well defined.

For the sign formula, choose a supported base lift x and translate by such a representative z. The valid affine lift fibre x+Z_L becomes x+z+Z_L. Since B(z,Z_L)=0, the signed sum changes by the common sign of Q(x+z)+Q(x), with no dependence on the individual residual lift. On choosing a linear section of the tangent lift image, this exponent has quadratic polar B(z,z'). This proves the assertion without choosing independent phases for different packets. Affine shifts of the cells, zero-pair offsets, and affine corrections to Q do not affect the polar. The proof works even when the residual polar is degenerate.

This law lets us compute the exact three sign polars from K0 and R, without enumerating affine phase constants. It imposes only a necessary condition, since offsets, label translations, and the actual row values of D must also be compatible.

## 3. Exhaustive common-rowspace enumeration

Enumerate the seven pair restriction spaces on K0, each of dimension zero, one or two in its three-dimensional dual. There are fifteen possibilities per pair. A common GL(3,2) change of basis and separate invertible coordinate changes within each pair preserve the ambient alternating form, zero-pair equations, and all dimensions and sign polars. The six nonterminal pair positions may be sorted for enumeration if their original order is not assumed. The seventh pair is distinguished. There are binom(20,6)*15=581400 multisets with distinguished terminal pair. The program marks entire GL(3,2) orbits of these multisets; exactly 5159 representatives have rank-three combined restrictions. This includes every possible K0 up to admitted changes of basis and label permutation. No chronology is asserted after sorting.

For each representative compute the residual kernel, radical, potential exponent and ambient normal space for every label of weight at most five. Higher weights cannot contribute the exceptional required magnitudes. For each two distinct exponent-two labels l1,l2 and exponent-three label m, the fourth label of the exceptional four-label coset must be h=l1+l2+m, of exponent five. This defines J=span(l1+l2,l1+m). Enumerate every nonzero six-coordinate normal f annihilating J: each possible affine five-flat is f(x+h)=0 and contains the exceptional coset. There are fifteen possibilities per such label choice, with no separate choices of labels in different cells.

For each of the eight J-cosets compute the sum of the ambient normals of its potential exponent-two labels. A potential low has exactly a one-dimensional N before quotienting. Its indicator has linear part that normal modulo R, including the case of an empty support. Odd parity throughout a cell requires at least one such label and the sum of their normals in R. Write S for the span of all eight sums. We require S subset R, dim S<=5.

At the exceptional cell, h has singleton support and N_h has dimension seven, so dim(R intersect N_h)=1. The local target enumeration requires dim F to be three or four; N_m has dimension three, so dim(R intersect N_m)<=1. Both low normals must be nonzero modulo R since their supports are complementary halfspaces. Their sum belongs to S. These conditions first prune using S in place of R, then with the full R.

The original first gate has no feedback. There must be some nonterminal pair on which every feedback row vanishes. For each possible source pair enumerate the ambient allowed V' subset V annihilating that coordinate pair (covector coordinates are zero there). Require S subset V', dim V'>=5, and dim V'-dim(V' intersect N_h)>=4; the latter is necessary because R has four dimensions outside N_h. Every rank-five extension of S in V' is enumerated by reduced-echelon bases of V'/S. The extension dimensions here are at most three. Check the exact exceptional intersections and both low normals again. The sorted six pairs must admit an ordering beginning at the chosen source and ending before the distinguished terminal pair in which the rank of the restriction of R to a prefix of j pairs is at most j-1. This holds for actual triangular feedback by inspecting its strictly earlier row dependencies. The program tests every prefix subset by dynamic programming; it does not assume sorting respects chronology. We do not impose the full actual map D, which only enlarges the necessary envelope.

## 4. The joint isomorphism obstruction

Using section 2, compute the two actual low polars on the common hyperplane direction H and the middle polar on F. The first inexpensive test compares their ranks, the rank of the sum of the two low polars, dim F and dim I, and the ranks of all seven nonzero linear combinations of the three polars restricted to I. The target form helper recomputes all 155 local fits in the five prior orbits, allows both low orders, and outputs the complete 17 possible rank signatures and 276 basis-labelled triples of polar forms. These numbers are not orbit counts of actual circuits. The previous complete 68-orbit replay is the prerequisite proving that the other local geometries are excluded.

Rank signatures are not sufficient. We then test simultaneous equivalence of the full three polar forms, on H and F with the SAME linear map on I. Choose bases of H and F beginning with the same basis of I; H has dimension five, and F has either dimension dim I or dim I+1. A possible equivalence maps the first dim I basis vectors of H to an ordered independent basis of target I. Extend to an ordered independent five-vector basis of target H. At each choice check both low pairings with every prior vector and, within I, the middle pairing as well. If F is not contained in H, try every image of its last basis vector in target F outside I and check every middle pairing with I. These checks exhaust all linear maps H+F to target H+F carrying both subspaces and all three polars; if H+F is proper, any such isomorphism extends to the full six-space. Affine translations do not affect a polar. Thus the test grants every possible map consistent with the sign polars, even ones incompatible with actual offsets and the determinant outside this cell. Both target low orders are included. The code checks every target form against itself as a positive control.

The exact calculation is as follows. Counts after sorting and normalization are profile-, label-, flat- and source-labelled; duplicate rowspaces across different choices are permitted and do not weaken an exclusion.

| Necessary-envelope stage | Count |
|---|---:|
| Rank-three restriction profiles modulo admitted normalization | 5159 |
| Exceptional label triples | 759360 |
| Affine flag flats | 11390400 |
| All eight cells covered by potential lows | 913881 |
| Required row span dimension at most five | 250253 |
| Required rows pass isolated-high intersection bound | 5256 |
| Required rows pass middle intersection bound | 5236 |
| Both low normals survive quotient by required rows | 2329 |
| A possible source pair exists | 1233 |
| Source-labelled combinations | 1501 |
| Rank-five rowspace extensions | 5788021 |
| Exact high and middle intersection ranks permitted | 2414311 |
| Low normals nonzero modulo full rowspace | 2405495 |
| Prefix chronology condition | 471477 |
| Target joint rank signature | 9464 |
| Distinct basis-labelled polar triples among these | 75 |
| Simultaneous polar isomorphism to any target triple | 0 |

All survivors before the rowspace extension have high label weight four or five; weights two and three were already excluded by the common row requirements. The final zero uses a full simultaneous linear-equivalence test, NOT just the rank count. Since every actual realization must have one of these common banks and one of the 155 local fits, this excludes the two-low case. In particular the previous explicit local counterexample cannot be embedded in any such actual shared-polar bank.

## 5. Replay and disposition

Run from research/SCC-001:
    g++ -O3 -std=c++17 det3_seven_two_low_polar_replay.cpp -o /tmp/det3_seven_two_low_polar_replay
    python3 det3_seven_two_low_target_forms.py > /tmp/det3_seven_two_low_targets.txt
    /tmp/det3_seven_two_low_polar_replay < /tmp/det3_seven_two_low_targets.txt

The C++17 census and standard-library Python target generator use exact binary arithmetic. First reproduce the 68-orbit predecessor census if checking the complete dependency chain. CHAD replay capture 9a7c08a12479427b9d351e4489b6b056 at candidate 1869a3bafa54406ba380ab7cfda98900efc9cf1c: PASS; C++ SHA256 3177a0ca3186688fddecda11596b4c69522e44b0a5c212cb83079e903213dc0e, Python f45d49963b339f384ab62a917299bfc5a821e75fd2d307ba31ad8d47d90c5b6e, targets 9b9c5534b5dfdb34e0500d2e8924011bbbeec29bc8e4a9e1f4a0d9e37543468d, output f0c00e497a62458cec8bf3493892057d0488ff0ed585232566da5fe2e0922dd8. A preliminary rank-only test retained 9464 banks; the full isomorphism test was necessary. The enumeration is a finite necessary-envelope exclusion, not a search of actual circuit coefficients or a claim that intermediate survivors are realizable.

At rank five and intersection three, the preceding three-low exclusion and this two-low exclusion leave exactly the one-low alternative (odd parity requires at least one; the exceptional value prevents four). Next attack the one-full-low case: derive the exact possible amplitudes at zero and the common sign-polar constraints for all contributing middle/high packets; do not repeat the resolved two-low fit. The seven-gate interval remains [7,8], and smaller intersection dimensions remain open. No new general framework, public exposition, or claim promotion.

Boundary: DET3_SEVEN_RANK5_D3_TWO_LOW_EXCLUDED__EXACT_GAUSS_TANGENT_LIFT_POLAR__JOINT_THREE_FORM_ISOMORPHISM_ZERO__ONE_LOW_AND_SMALL_D_OPEN.
