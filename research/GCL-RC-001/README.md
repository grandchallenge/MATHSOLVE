# A signal can find a path without making that path favourable

GCL-RC-001 · WP01 and WP02 · 1 January 2027 · Working mathematics for scrutiny

[Council proposal](https://github.com/grandchallenge/INTELLECT/blob/5dd46485bf0d4449906007e4d749296b7afe0045/governance/council_matters/GI-COUNCIL-RELATIONAL-COSMOLOGY-001/proposal.md) · [Steward activation](https://github.com/grandchallenge/INTELLECT/issues/149) · [Replay](pilot.py)

Imagine a walker who never sees beyond the next junction. In one world she can visit every site. In the other she walks around one of two separate rings. In both worlds she can turn left or right at each step. Can she tell which world she inhabits by recording when she gets home?

**Yes.** The earliest distinguishing walk goes all the way around the smaller ring. But a physical process that can detect a split may actually make the split more favourable. That is what happens in our first field model.

## 1 · The first distinguishing walk

Compare two cycles of length $m$ with one of length $2m$. The graph Laplacian is $L=2I-A$ for adjacency matrix $A$. Supply a clock with rate one per incident edge. A uniform random starting site gives mean return probability $P_k(t)$ on a cycle of size $k$. By Fourier modes,

$$
P_k(t)=\frac{1}{k}\sum_{j=0}^{k-1}\exp[-4t\sin^2(\pi j/k)].
$$

Write $D=P_m-P_{2m}$. Couple both walks to the same integer displacement. The difference is the probability of displacement equal to an odd multiple of $m$. Before $m$ jumps this cannot occur. At exactly $m$ jumps two directed walks qualify. The jump count has Poisson mean $2t$, so

$$
D(t)=2t^m/m!+O(t^{m+1}),\qquad
0\le D(t)\le (2t)^m/m!.
$$

The bound uses the expected number of subsets of $m$ jumps. For fixed $t$ even the best detector of this particular probability difference faces a rapidly shrinking signal.

| Small ring size | Absolute difference at time 1 | Absolute difference at time $m^2$ |
|---:|---:|---:|
| 5 | 0.00265952 | 0.09998575 |
| 8 | 0.0000074974 | 0.06249267 |
| 16 | $1.372\times10^{-14}$ | 0.03124666 |
| 32 | $1.060\times10^{-36}$ | 0.01562337 |

At $t=cm^2$ for fixed $c>0$, subtracting the odd frequencies from the even ones gives

$$
mD(cm^2)\longrightarrow \frac12\sum_{j\in\mathbb Z}(-1)^j e^{-\pi^2 c j^2}.
$$

Center frequencies around zero. The inequality $\sin x\ge 2x/\pi$ on the first quadrant bounds each exponential by $e^{-4cj^2}$, justifying the limit and giving $D\le (1+2\sum_{j\ge1}e^{-4cj^2})/(2m)$. At $c=1$ the zero term alone gives $1/(2m)$ with error at most $e^{-4}/[m(1-e^{-4})]$. Waiting for diffusion changes the scale of the signal. The absolute difference still vanishes.

## 2 · Does the same local coupling favour one world?

Restrict the test to the degree-two ground states. Introduce a real variable at each site. Penalize disagreement across a link plus local amplitude, with dimensionless action

$$
Q=\frac12\sum_{ij\in E}(\phi_i-\phi_j)^2+\frac{\mu^2}{2}\sum_i\phi_i^2.
$$

Use $\mu^2=1/2$ for the replay. This is a new exploratory choice after WP01 was specified. The local restoring term makes the Gaussian integral finite. It supplies a scale. This is a statistical test on a fixed family of graphs, with no spacetime interpretation assumed.

Integrating the field gives a factor proportional to $\det(L+\mu^2 I)^{-1/2}$. Define $0<r<1$ by $r+r^{-1}=2+\mu^2$. Factor each eigenvalue as $r^{-1}|1-r e^{2\pi i j/k}|^2$. Multiplication over roots of unity gives $r^{-k}(1-r^k)^2$. Drop factors common at fixed total size. The component weight is

$$
f_s(k)=(1-r^k)^s.
$$

The real Gaussian has $s=-1$. Use $s=0$ as the original uniform control and $s=1$ as a diagnostic reciprocal weight. We have supplied no physical field for the reciprocal sign.

For all admissible lengths $a,b$, the difference $1-r^{a+b}-(1-r^a)(1-r^b)=r^a(1-r^b)+r^b(1-r^a)$ is positive. Thus the Gaussian rewards splitting any component that can split. The reciprocal rewards every merger. If we minimize minus log weight, the reciprocal picks a connected cycle uniquely up to labels. This is an effective score after integrating fluctuations, not a claim about the microscopic zero-temperature ground state.

## 3 · Why the winner still loses

A single ring can beat every rival individually and still be outnumbered. For each smaller length $3\le k<n/2$, the ratio of the total weight of that two-ring type to all connected rings is

$$
\frac{n}{2k(n-k)}\frac{f_s(k)f_s(n-k)}{f_s(n)}.
$$

At fixed positive mass and fixed finite exponent, component weights are bounded above and away from zero uniformly in length. Summing this lower bound times a positive constant over $1/k$ forces the connected probability to zero. This argument applies to any positive bounded component weight with a uniform lower bound under the same labeled measure.

| Sites | Gaussian | Uniform | Reciprocal |
|---:|---:|---:|---:|
| 6 | 82.35% | 85.71% | 88.52% |
| 12 | 54.65% | 57.12% | 59.44% |
| 30 | 33.61% | 34.98% | 36.27% |
| 100 | 18.17% | 18.88% | 19.55% |

For total labeled weight divided by $n!$, choose the component of a distinguished site. Then $Z_0=1$, $Z_1=Z_2=0$ and $Z_n=\sum_{k=3}^n f_s(k)Z_{n-k}/(2n)$. Connected probability is $f_s(n)/(2nZ_n)$.

## Audit and continuation

Run Python 3.12 with mpmath 1.3.0 and assertions enabled. [Recorded output](results.txt) comes from local CPU execution. Exact walk counts test the first distinct coefficient. The spectrum and a direct random walk summed over Poisson jump counts agree to absolute tolerance $10^{-80}$ at both clocks. The omitted tail is bounded by twice its first term once successive ratios are below one half. Numerical comparisons are checks, not interval proofs.

The first implementation used $2k$ in place of $2n$ in the distinguished-site recurrence and returned 75% for the uniform six-site case. Discard that run. The corrected calculation restores 60/70, checks direct unordered cycle partitions through size 20 and tests every binary split through 100. No claim of priority, physical discovery, or certification.

**WP03 question.** Can a justified gapless local process escape the bounded-weight obstruction? Keep the constant mode explicit. Compare a common small mass taken to zero before and after increasing size. Report the normalization per component and reject any connected preference that comes solely from deleting one zero mode per component. No change of ensemble without a separate control. Space, gravitation and both cosmological sectors remain open.

**[WP03 result and replay](WP03.md)** · With all constant modes retained, no positive mass schedule selects typical connectivity. The proof extends to positive semidefinite transfer operators.

**[WP04 · Dynamic selection](WP04.md)** · A ring can persist through many clock ticks and survive only one successful rewire before it breaks. Compare strictly local moves, unrestricted contacts and four catalytic sites.
