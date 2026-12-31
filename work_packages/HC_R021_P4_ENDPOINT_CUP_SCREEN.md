# HC-R021 L098 — Endpoint cup screen; single-window pushforwards cannot transmit curvature

Status: Solve result subject to role-scoped review; not independently certified.
Parent: 428b9eac4d1c5774808fbb6169954a35c6533d9a. Date: 2026-12-14.

## Necessary endpoint map, stronger than incoming dimension

Retain the actual quadratic support of L096. Write A_P=At(P), and let K_i=boundary(a_0,i) be the actual middle boundary of a pure RM symbol. The trace of A_P K_i is the contraction of ch2(P) by the corresponding ordinary skew class, with the common nonzero Atiyah normalization of L096. The same identity holds for linear combinations. By functoriality of Atiyah classes for the actual maps u:M^-1→P and b:P→M,
    A_P u = -u c1(M),   b A_P = c1(M) b
in the appropriate degree-one coherent cohomology groups. Therefore the trace of A_P times the right-hand side of (T2) in L096 is
    c1(M) (z1 u - b z2),
with the common sign conventions (z1,z2 have cohomological degree two). In particular if every endpoint product is zero, every transferred middle class has zero trace against A_P. This is a necessary screen for actual operator vanishing, independent of the dimensions of H²(P M) and H²(P M^-1).

For ch2(P) a nonzero multiple of C² with C ample RM-scalar, the two traces of K_i are independent by L096. They have disjoint holomorphic block supports and are nonzero multiples of c1(M) times y1 wedge y2 and y3 wedge y4, respectively. The wedge map by c1(M) on H²(O_X) is injective (in the invariant exterior basis). Thus simultaneous normal vanishing requires that the scalar cup image of H²(P M^-1) against u and b contain both pure within-block anti-holomorphic wedge directions. Because b is the quadratic transpose of u, the two scalar product maps have the same image. In particular the map
    H²(O_X) --u--> H²(P M)
dual to the endpoint cup by Serre and the orthogonal form cannot be zero, and its dual image must contain the required two-plane. The condition is not simply that its rank be >=2. This is a necessary screen; (T1)-(T2) and all residual conditions must still hold. No sufficiency is asserted.

## Split or single-window finite pushforward criterion

Suppose now P=f^*P0 for a finite flat f:X→P^4 with f^*O(1)=C_f, and let R=f_*M. If Ext²(R,R)=0, the pushforward of any degree-two scalar action on M is zero in Ext²(R,R). By the derived projection formula its tensor with P0 is the pushforward of the same scalar action on P M. Naturality and exactness of finite pushforward imply that multiplication by every u in H^0(P M) from H²(O_X) into H²(P M) is zero: first apply the scalar action on O_X to u, equivalently apply the same action on P M after u. Its latter image under f_* is zero, and H²(P M)=H²(P0 tensor R) identifies those maps. Consequently the endpoint products vanish for all sections, even outside a chosen generating subsystem. For the nonzero RM C² trace case, L096 then forces both mixed normal defects to be independent. With the six ordinary lifts, full rank is exactly 22.

In particular Ext²(R,R)=0 in either of the following cases.

(A) R splits into line bundles: intermediate line cohomology on P^4 vanishes.

(B) After an integer twist R'=R(-r), all intermediate cohomology is H²(R') at twist zero, and H^0(R')=H^4(R')=0. By L095's actual decomposition proof,
    R'=Omega²^n direct sum O(-1)^m1 direct sum ... direct sum O(-4)^m4.
Every Ext² between these summands is zero. For line pairs this is intermediate line cohomology. For O(-j)→Omega² it is H²(Omega²(j))=0 (1<=j<=4); for Omega²→O(-j) it is H²(Omega²(5-j))=0 by Bott, since (Omega²)^*=Omega²(5). For Omega²→Omega² use the exceptional property of Omega²(2) in the standard Beilinson exceptional collection; twisting both arguments does not change Ext. Hence self-Ext² vanishes. This excludes a whole class of pullback constructions with a single mixed-index twist, even if they possess nonzero incoming groups and even if the particular sections are not products of ample scalar factors.

For any P, independently of a finite pullback, if u is a sum of maps O→A→P M through ample line bundles A, its induced map H²(O_X)→H²(P M) is zero by H²(A)=0. The same holds for b under the quadratic form. Thus ordinary global-generation product sections from ample factors do not transmit the required endpoint cup.

## Actual L097 evaluation, including arbitrary sections

In the charge-one null-correlation construction take f defined by the five generating C sections, so f^*O(1)=C (not 2C as in the HM construction). The first monad and P are pulled back from P^4 with one redundant coordinate. M-2C ample and M-3C antiample imply M+tC is nondegenerate, of index 0 or 4 for every integer t. The index theorem and Horrocks imply f_*M splits into lines. Case (A) therefore applies to ALL regular Clifford sections of L097, notwithstanding the actual nonzero H²(P M^-1)=H^0(3C-M). The trace obstruction proves rank 22 whenever the six ordinary lifts hold (in particular the specified product subsystem). For arbitrary sections without ordinary lift verification, the two mixed normal defects are still independent. The large incoming group did not remove either.

This is a more selective obstruction than L092 or L095, not a claim that nonzero incoming groups are useless in general. For a pullback strategy a necessary escape is a pushforward whose actual scalar-action map H²(O_X)→Ext²(f_*M,f_*M) is nonzero on the appropriate classes; nonzero self-Ext² alone does not suffice. With RM line signs, at least two distinct mixed-index twists are needed to escape (A)-(B). Moreover one must use a section not expressible entirely through ample scalar factors.

Classical inputs: Atiyah naturality and trace, Serre duality, derived projection formula for a finite flat morphism, Horrocks and Bott, the Beilinson exceptional collection. L099 provides an explicit two-window geometry for subsequent actual cup-map evaluation; no rank20 object, fixed q, all-orders or certification.
