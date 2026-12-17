# SCC finite calibration: complete twelve-low exclusion through identity-bound shards

2026-12-17. Direct continuation of #1677 (protected a862af6e9bf8014279bf0032ca7f3e7de1211f7c) and issue #1309. Fixed binary three-by-three determinant with unrestricted triangular XOR-AND histories and free affine operations. Internal mathematical research; no certification or external claim promotion.

**Theorem.** No seven-gate realization of the binary determinant has feedback rank six, common intersection dimension two, no potential exponent-one packet, and exactly twelve potential exponent-two packets. This is a complete twelve-low subclass exclusion, not a complete exclusion of the rank-six intersection-two sector.

## 1. Exact coverage of the mathematical domain

The common packet normal and tangent laws, signed carry including overlap, constant-one rank gap, and mixed-trilinear histogram obstruction are those of #1660, #1670 and #1677. With no exponent-one packet, all pair restrictions on the dual of the common kernel K0 have rank at most one. Its dimension is two and it is isotropic. Among the six nonterminal pairs let a,b,c count the three nonzero lines and h=a+b+c. The number of potential exponent-two labels is 1+h+ab+ac+bc. At total twelve, the only partitions up to permutation of the lines are (5,1,0) and (3,2,0), as established in #1677. The former is already excluded for both terminal alternatives. The latter is represented by the restriction profile 011122, with the distinguished terminal restriction 0, 1, 2 or 3 (zero or any of the three nonzero line restrictions). All four are granted, without stronger chronology restrictions.

The selector numbering in the new executable is 0 and 1 for the #1677 controls, 2 through 5 for these four remaining representatives. For each of 2 through 5 enumerate all 1395 three-spaces J on the six nonterminal label coordinates. Odd residue requires every one of the eight cosets to contain a potential exponent-two label. Exactly 264 choices give full coverage. Each partition satisfies the one/two/three-low multiplicity check inherited from #1677. Within-identical-line pair permutations fixing the terminal give 45 canonical J orbits. List mode emits the complete ordered canonical domain. Thus the unprocessed portion of the previous attempt was exactly 180 profile/orbit configurations.

For each configuration the same normal constraints, repeated rank extension, affine support and signed transient carry enumeration, and eighty-variable common cubic/quadratic system are used, not an independent local fit for each cell. No change to the proof's relaxation is needed. The bounds on support choices include empty rank-deficient supports. The same 48 exact determinant joint histograms are identified by the protected target input hash.

## 2. Lossless computational quotient

The preceding implementation enumerated all solutions of the common affine system, often recomputing identical signatures because the base quadratic q0 is irrelevant to the third derivative. Write its coordinates in order (q0,q1,q2,q3,h), where q0 and the three quadratic derivatives each have fifteen coefficients and h has twenty. The signature procedure uses only (q1,q2,q3,h); removing q0 is a linear projection to 65 coordinates. For the exact affine solution set x0+U, project x0 and every basis vector of U, and row-reduce the projected directions over F2. If U has dimension d and its projected span has dimension p, rank-nullity gives precisely 2^(d-p) preimages for every projected point. The common-family radical test is unchanged. The code enumerates every projected point once by binary reflected Gray code, makes the same signature test as #1677, and weights each result by its exact preimage multiplicity. In particular an affine family with no matching projected signature has no matching full assignment. These counts are not circuit counts.

The full prior five-plus-one controls reproduce all protected numerical counts, including 207360 full assignments and 45552 individual mixed-radical passes per representative. The compressed test evaluates only 109056 projected assignments in each. The new source was initially executed in 180 atomic shards and then fully replayed with every receipt explicitly identifying the requested representative and half-open orbit interval. All numerical fields of both replays are byte-identical after removing that new identity line. No timeout is used as evidence.

## 3. Machine-checked completion

The exact shard selectors are every pair (p,i) with p=2,3,4,5 and i=0,...,44. Each invocation executes only the half-open interval from i through i+1; it asserts that exactly one orbit was processed. Output is moved atomically from a temporary file only on normal completion. The reconciliation program checks the exact expected filename set, domain uniqueness and subgroup structure, explicit receipt identity, profile and orbit counts, nonnegative stage counts, family-radical counts, and the full assignment count from the affine dimension histogram. For every shard it records its identity, J, all counters and a SHA256 digest of the raw receipt. A missing shard cannot produce a completed ledger; neither can a replacement by another shard's otherwise valid output. Both failure controls were executed. The check therefore distinguishes completeness of the replay from a mere zero-survivor result on a subset.

| Representative | Canonical orbits | Common banks | Projected signature assignments | Full affine assignments represented | Individual zero-mixed-radical full assignments | Target matches |
|---|---:|---:|---:|---:|---:|---:|
| 011122 / 0 | 45 | 3519 | 25036928 | 358350080 | 16572416 | 0 |
| 011122 / 1 | 45 | 1191 | 8516992 | 121839360 | 5696768 | 0 |
| 011122 / 2 | 45 | 1191 | 8516992 | 121839360 | 5696768 | 0 |
| 011122 / 3 | 45 | 1191 | 8516992 | 121839360 | 5696768 | 0 |
| Total | 180 | 7092 | 50587904 | 723868160 | 33662720 | 0 |

All 7092 common banks pass the relaxed quartic/affine-system test. The entire-family zero-common-radical pass count is 5862; all their individual projected points were checked. The maximum projected dimension is fifteen. There are 85104 support tuple instances over the banks and cells; no cover failure. All 180 shards completed, with zero target histogram matches. Therefore none of the four remaining profiles can occur. Together with #1677 this excludes the complete twelve-low subclass, without excluding the other possible low-amplitude packet counts.

## 4. Replay

From research/SCC-001, compile the source and regenerate the protected target input as before. One reproducible launch, in short batches if required, is:

```bash
g++ -O3 -std=c++17 det3_six_cell_orbits.cpp -o /tmp/det3_six_cell_orbits
PYTHONDONTWRITEBYTECODE=1 python3 det3_seven_d2_mixed_targets.py /tmp/det3_six_cell_orbits > targets.txt
g++ -O3 -std=c++17 det3_seven_d2_twelve_low_shard_replay.cpp -o replay
mkdir -p shards
for p in 2 3 4 5; do
  ./replay "$p" list < targets.txt > "domain$p.txt"
  for i in $(seq 0 44); do
    f="shards/$p-$i.txt"
    ./replay "$p" "$i" "$((i+1))" < targets.txt > "$f.tmp" && mv "$f.tmp" "$f" || exit 1
  done
done
python3 det3_seven_d2_three_two_reconcile.py . reproduced.tsv
cmp reproduced.tsv det3_seven_d2_three_two_ledger.tsv
```

Use an isolated evidence directory for those runtime files. Bounded parallel launch is equivalent because each shard writes only its own temporary/receipt file and reads immutable inputs. Resume only missing shards with the same exact executable and target bytes, never interpret an interrupted temporary file as complete. The full domain must be reconciled before issuing the mathematical exclusion.

## 5. Evidence and boundary

Exact final executable/reconciler source revision c667ee70383e857c0f23b27ebae3f7975a924ed4. C++ SHA256 654955c205284a0c9792f1818de1c8de2f2403953426a9974dabf115c4cf8922; Python reconciler 9a7879d300f722494d296c55c01c7e186d1b11e5d368a0447e661a98a26ade83; included predecessor dcfa1758022925960de2976fe2875b3211ef57b8f6612e1bd57db44faab45c50; target input 6951e3f04070b1a90176bb3a942ca6ef5ee7f7e6583d850c6e183f2f023280a0. The initial optimized domain/control capture is 80eb4be15070424eacca2463aa332433. Initial shard captures b220503177e9447caa9971e1fba295b5, af2445d2454143288610125332d7f76b, c3f2bf74feec4d8cb5d4b68818a36bec completed 16,64,100 distinct shards respectively. Initial reconciliation d6c475dab98340b8b38e385b823a9afd. Exact identity-bound final replay capture a88d1745fa52431a841ca1ce4bab82c9 completed 80 shards plus all prior controls; capture aebe607f46d842eea8ebbf6b0c1c5929 completed the remaining 100, reconciled 180/180, and passed missing and misbound negative controls. Both exit zero. Final ledger SHA256 401f2bd5ecbf7fa41bb0c52588f35147713df392a8edfeaad6358d4a710989d5. Raw per-shard receipts retained on CHAD in the exact-revision evidence directory; ledger records all per-shard hashes.

The timeout during the original #1677 attempt was a tooling limitation, not a legitimate mathematical stopping condition. This tranche recovers the complete omitted domain. The coverage manifest and strict identity-bound reconciliation are required for the next finite expensive replay: no unresolved shard may be silently dropped or reclassified as an exclusion, and no partial outcome may be reported as complete. A genuine substantive survivor must be recorded and pursued under its own exact scope.

The remaining full sectors, including d=1, other d=2 packet multiplicities and exponent-one regimes, remain unresolved. The unrestricted multiplicative complexity interval remains [7,8]. No exact optimum, certification, or novelty assertion. The next research task may use the same bounded replay protocol for greater multiplicities or the single common radical direction; no new independent approval requirement for internal research integration.

Boundary: DET3_SEVEN_D2_RANK6_TWELVE_LOW_ALL_PROFILES_EXCLUDED__180_OF_180_IDENTITY_BOUND_REPLAY__OTHER_PACKET_REGIMES_OPEN__SEVEN_OR_EIGHT_OPEN.
