# HC-R021 L094 — Genuine non-line middle: Horrocks–Mumford spinors

Status: Solve result subject to role-scoped review; not independently certified.
Parent: 428b9eac4d1c5774808fbb6169954a35c6533d9a. Date: 2026-12-14.

## Actual objects on the prescribed RM fourfold

Use L006, L073, L076 and L093. Write D=D1+D2, H=aD1+bD2, ab=1, T=a+b>=47, with 0<a<b and D_i^3=0. The actual polarization line bundles and integral tensor powers are understood. Let C=xD+yH be ample, with x,y positive integers (after common scaling), and choose five sections of 2C with no common zero. This is possible after scaling by global generation and the rank-five evaluation incidence over the fourfold. They define a finite surjective morphism f:X→P^4, f^*O(1)=2C: a positive-dimensional fiber would contradict ampleness. It is flat by miracle flatness since X and P^4 are smooth of the same dimension.

Take the classical Horrocks–Mumford bundle Hm of rank two, determinant O(5), c2=10h². Define G=f^*Hm tensor O_X(-5C). It has an actual determinant trivialization and c2(G)=15C². In characteristic zero V=Sym³ G has its invariant nondegenerate alternating form, rank four, c2(V)=10c2(G)=150C². Its trace-free symplectic self-adjoint endomorphism bundle P is the primitive exterior square and is isomorphic to Sym⁴ G, by the SL2 decomposition wedge² Sym³ = Sym⁴ plus the trivial representation. P is rank five with invariant nondegenerate quadratic form q_P(Phi)=tr(Phi²)/4. Its ch2 is -20c2(G)=-300C².

Set S=kD, B=(k/4)D, M=B²=(k/2)D in additive line notation, with k divisible by four. Thus M²=O_X(S) as line bundles. Require M-28C ample. Sumihiro's global generation of Hm(1) gives global generation of G(7C), hence of P(28C). After further common scaling M-28C is globally generated. Use the generating linear subsystem of H^0(P M) obtained by multiplying symmetric fourth products of the pullbacks of sections of Hm(1) by sections of M-28C. It is globally generating by evaluation, independently of whether the full section space has higher cohomology.

As in L072/L076, a general Phi in this subsystem is nowhere zero (rank five on a fourfold), and s=q_P(Phi) cuts a smooth nonempty connected divisor Y: the universal incidence over X is smooth on its nonzero isotropic part, since differentiation in the section parameter surjects onto P M and the quadratic form is nondegenerate. Generic smoothness and ampleness give the assertion; the nowhere-zero locus for sections is open. Phi²=sI on V, by the pointwise L073 Clifford identity. On Y its image U has rank two, is Lagrangian, and det U=M^-1 by the equivariant L073 isotropic identification. F=U tensor B|Y is a normalized rank-two bundle with det F=O. With i:Y→X the inclusion, E=i_*(F M|Y) has the actual exact resolution
    0 → V B^-1 --Phi--> V B → E → 0.
This uses the fiberwise image/kernel identity and symplectic quotient V/U=U*, exactly as L076; the ambient map is injective because invertible off Y. The orthogonal rank-three quotient of M^-1→P→M on Y is End0(F), by the same equivariant construction. Do not transfer L072 flat-middle operators to this nonflat P.

## Exact characteristic and rational family

Use ch(V)=4-150C² plus a degree-eight term (odd terms vanish). Since X has dimension four,
    ch(E)=2S+S³/48-75SC².
GRR also gives i_*c2(F)=S³/16+75SC². From D²H=(TD³+H³)/3 and DH²=(D³+TH³)/3, equality with 2k(D-qH³/6) is equivalent to
    k² = 1200(3x²+2Txy+y²),   q=75(2xy+Ty²).
Take x=1 temporarily and k=60 l. The first equation becomes l²=1+(2T/3)y+y²/3. On the line l=1+t y through the rational point (y,l)=(0,1), the second intersection is
    y=(2T/3-2t)/(t²-1/3),   l=1+t y.
Take rational t<T/3 sufficiently close to T/3. Then y>0, arbitrarily small, and k/2=30l. At y=0 both C weights equal 1 and M=30D, so M-28C is strictly ample, and M-32C strictly antiample. For small positive y the weights of M-30C have opposite signs, since l-1=t y and a<t<b (T>=47). These strict inequalities persist. Clear denominators and arrange k divisible by four; common scaling multiplies q by its square. Further scaling gives the required global generation. Thus all three sign conditions used below hold on actual auxiliary exact-character objects on every prescribed X of this type. This does not match a preassigned q or its square class.

For T=47, t=31/2 gives y=4/2879, l=2941/2879. Clear denominators: x=2879,y=4,k=176460,q=1783800. M=88230D, M-28C=7618D-112H; positivity is the exact inequality 88230>28*(2879+4*47). M-32C is antiample since 88230<32*2879. M-30C=1860D-120H is mixed since its norm 1860²-47*1860*120+120²=-7016400. This is a fixture of the arithmetic, not explicit equations for a specific X. Scale by two for the ample line global-generation theorem.

## Ordinary lifts and novelty relative to L088

Each of the six ordinary generators of L007 preserves D,H and hence C,B,M,M-28C. All ample scalar section lines lift sections by H¹=0, and the relative morphism to fixed P^4 and pullback of fixed Hm then lift G,V,P with their forms. Every Phi in the specified product subsystem lifts by lifting its scalar coefficients and section factors; no H¹(P M) vanishing is assumed. The relative matrix factorization produces a flat first-order cokernel by injectivity on the special fiber. Thus all six ordinary actions vanish. By L007 the full action has rank between 20 and 22; the mixed normal edges are not inferred from these lifts.

V is outside the RM-slope semihomogeneous-filtered class of L088: for such a filtration ch2 is a sum of positive multiples of squared real RM slopes, with nonnegative D1² and D2² coefficients. The class ch2(V)=-150C² has strictly negative coefficients on both. Thus this is an actual new non-line middle, not a re-presentation of a weighted-line case. L095 evaluates its own incoming cohomology and mixed normal obstruction.

Classical inputs: Horrocks–Mumford bundle and smooth abelian surface zero locus of a general section (Hulek, Kahn, Weintraub, The Geometry of Siegel Modular Varieties, Prop. V.1.1; https://www.researchgate.net/publication/2860706_The_Geometry_of_Siegel_Modular_Varieties); Sumihiro global generation of Hm(t) for t>=1, as cited in Dimension two holomorphic distributions on four-dimensional projective space, https://www.sciencedirect.com/science/article/abs/pii/S0007449724001350. The standard pullback construction is not claimed novel. Distinct external comparison: rStation paper 50, https://rstation.ai/problems/hodge_conjecture/papers/50, uses a normalized HM ambient rank-two pullback, not this supported Sym³ construction or its normal evaluation. No priority claim.
