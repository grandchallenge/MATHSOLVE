# HC-R021 L110 — Surface intersection forces scalar cup to the residual point channel

Status: internal Solve result; not independently certified.
Parent: 732195e6fa6345c4eeb1ee8933b198d032839528. Date: 2026-12-15.
Scope: actual L109 coupled monad; compute both projected scalar cup actions for ALL full sections, and identify the remaining exact quotient. No claim of vanishing on that quotient.

## 1. A geometric restriction theorem, independent of the monad

Let Z1,Z2 be smooth transverse complete intersections of two sections of ample lines J1,J2 on the abelian fourfold X; B0=Z1 intersect Z2. Write i,j for distinct indices. Then restriction
    H0(X,I_Zj tensor Ji) → H0(Zi,I_(B0/Zi) tensor Ji)
is surjective. This holds for arbitrary ample Ji,Jj, not only RM scalar classes.

Proof: tensor the regular two-section Koszul resolution of I_Zj by Ji. Its restriction to Zi is exact by transversality, so compare
    0→Ji-2Jj→(Ji-Jj)^2→I_Zj(Ji)→0
and the same sequence on Zi for I_(B0/Zi). For L=Ji-Jj and L=Ji-2Jj the Koszul resolution of L|Zi has other two terms L-Ji and L-2Ji, all antiample. Their H^q for q<4 vanish by Serre duality and Kodaira. In total degrees 0 and 1 the restriction is thus an isomorphism H^r(X,L)→H^r(Zi,L|Zi): the negative two terms contribute only in degrees 2 or 3 and there is no differential into or out of the degree 0/1 column (equivalently split the restriction resolution into two short exact sequences). Given a section of the surface ideal, lift its boundary in H1(Ji-2Jj) by this isomorphism. Its image in H1(Ji-Jj)^2 is zero, by injectivity of restriction there. Hence it is the boundary of an ambient ideal section. The difference on Zi comes from a pair in H0((Ji-Jj)|Zi), which also lifts. This proves surjectivity, including the resonant case of isomorphic lines.

For every u∈H0(X,P M), L109 gives ubar_i=rho_i(u) with ubar_i|B0=0. The theorem lifts ubar_i to an actual section of Ji on X. Naturality now gives
    H²(rho_i)(u cup h) = ubar_i cup h|Zi = 0
for every h∈H²(O_X), since multiplication by the ambient lift factors through H²(X,Ji)=0. Thus BOTH projected scalar actions vanish for EVERY full section, not just the generating subsystem. The balanced lines Ji=K_Zi/2 are precisely the ones on which the single-surface Gaussian mechanism operated. Here the unavoidable intersection condition destroys that mechanism.

## 2. Actual H² map onto the two surface channels

Let T_i be the three-term complex on Zi
    C_j^-1 --Y_j--> W_minus|Zi --x_i^row--> C_i
in degrees -1,0,1. The projection of the first monad to T_i is a chain map (in degrees -1 and 1 take columns j and i respectively). It has sole cohomology Q_i in degree0: the row is onto, and Y_j injective as a sheaf because it is nowhere zero off B0. Q_i is locally free of rank two off B0. The determinant map wedge² Q_i→det K_i tensor C_j is an isomorphism off B0, with kernel and cokernel supported at the finite B0. Derived exterior square of T_i is concentrated in nonpositive cohomology degrees (locally free resolution of Q_i), with all negative sheaf cohomology supported at B0. Its H² after twist M is therefore isomorphic to H²(Zi,Ji) by the cohomology-sheaf spectral sequence and determinant map: terms of total degree two from negative cohomology would require sheaf cohomology above dim Zi=2; the finite kernel/cokernel of the degree-zero map do not affect H². The chain projection induces exactly H²(rho_i), including its determinant normalization. The primitive trace line has zero projection and H²(M)=0.

For the exact L109 fixture, all terms of the ambient graded exterior-square monad after M are sums of ample lines; hence H²(P M) is the outgoing global-section cokernel, with source H0(W tensor (C1 plus C2) tensor M) and target
    H0(M+2C1) plus H0(M+C1+C2) plus H0(M+2C2).
On Zi the corresponding graded exterior square of T_i has terms p=0,1,2 acyclic in positive cohomological degrees, since their ambient line twists by -Ji and -2Ji are ample (see exact sign replay). At p=-1 the lines L=M-C_j-R_l are ample, L-Ji ample, and L-2Ji has a positive first RM weight, hence H⁴(L-2Ji)=0. The Koszul restriction sequence gives H²(Zi,L|Zi)=0. These facts exclude all possible higher incoming differentials into total degree two (d2 from p0,q1, d3 from p-1,q2), so H²(Zi,Ji) is the outgoing cokernel
    H0(Zi,W_minus tensor (M+Ci)) → H0(Zi,M+2Ci).
In both degrees restriction of the ambient sections is onto because the Koszul twists by -Ji,-2Ji are ample. The chain map in degree two is the restriction of the i-th diagonal endpoint component, and in degree one the i-th bottom-row component. In particular H²(rho1,rho2) is surjective. Both target spaces are genuinely nonzero by Serre duality, K_Zi=2Ji and H0(Zi,Ji)≠0.

## 3. Exact remaining finite-intersection quotient

Write L12=M+C1+C2 and let
    S_i = H0(Zi,K_i tensor (M+Ci)).
There is an exact sequence of vector spaces
    0→Q12→H²(X,P M) --H²(rho1,rho2)--> H²(Z1,J1) plus H²(Z2,J2)→0,
where the actual residual quotient is
    Q12 = coker[ S_1 plus S_2 → H0(B0,L12|B0) ],
    (w1,w2) ↦ b2(w1)|B0 + b1(w2)|B0.                 (I)
Here the b rows on the bottom block are those of L109. The weights are correct: w_i has twist M+Ci and evaluation by the other row supplies C_j. The plus sign is the symmetric endpoint convention; changing the sign or common invertible normalization of a symmetric generator leaves the quotient unchanged.

Proof: in the ambient outgoing cokernel let the two diagonal surface classes vanish. Lift their respective outgoing preimages on Zi to ambient bottom-block source sections by the restriction surjectivity just proved. Subtract their actual ambient differential. The diagonal components now vanish on their surfaces, so are multiples of the respective y or z sections by the twisted Koszul ideal sequence and H¹ of its first (ample) term zero. These multiples are killed by the W_plus part of the outgoing map, by multiplying the row entries by the matching endpoint generator; this changes only that diagonal. Thus a representative of every kernel class has just the mixed endpoint component. The W_plus mixed terms kill all y,z multiples in this component. Their quotient of H0(X,L12) is H0(B0,L12|B0), by the four-section Koszul sequence (all twists of L12 by any of the four J1,J1,J2,J2 are ample). Any further outgoing relation whose two diagonals can be killed in this manner must have bottom-block parts with zero diagonal on Zi, exactly restrictions in S_i. Its mixed component modulo the y,z terms is (I). Conversely every pair in S_i lifts by surjectivity of restriction on the ambient bottom-block degree-one line terms; its two diagonals can be killed by W_plus multiples, so it supplies exactly such a relation. This proves the actual kernel presentation, not just a dimension estimate.

Consequences: for every full u, the actual scalar cup H²(O_X)→H²(P M) lands in Q12. Dual incoming classes from either surface alone cannot supply even one nonzero scalar endpoint value; any successful joint transmission must use the residual intersection quotient and its actual map. Q12 may be zero, nonzero with zero scalar action, or nonzero with useful scalar action. No one of those alternatives follows merely from B0 being finite: Q12 is a quotient of sections, not H² of a skyscraper sheaf, and the scalar map into it need not be the naive restriction of H²(O_X) to B0. Do not conclude full scalar vanishing without evaluating (I) and the induced action. This isolates the remaining computation in the actual coupled first monad.

The finite exact replay checks line indices and rank-two row algebra, not the continuum arguments or unknown multiplication matrices. No regular second section, full T1/T2, prescribed q, rank20 or independent certification claim.
