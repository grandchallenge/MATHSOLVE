# HC-R021 L097 — Exact-character rank two with genuinely nonzero incoming middle cohomology

Status: Solve result subject to role-scoped review; not independently certified.
Parent: 428b9eac4d1c5774808fbb6169954a35c6533d9a. Date: 2026-12-14.

L094-L096 show that replacing split lines by a genuine Horrocks-Mumford middle is insufficient: the required H² still vanishes. We now construct a different actual middle in which that exact group is provably nonzero. No rank20 claim. In this file u0,b0 denote the first monad, and u,b the subsequent Clifford section and quadratic transpose.

## First symplectic monad on the prescribed X

Use C=xD+yH ample with x,y positive integers after scaling. Fix a trivial six-dimensional symplectic space W. Choose five globally generating sections of C and insert a zero sixth coordinate to give a nowhere-zero vector u0 in W tensor C. (After ample global generation, five general sections on the fourfold have no common zero.) Its symplectic transpose b0 is onto C; b0 u0=0 identically by alternation. Take the genuine rank-four symplectic bundle
    V=ker(b0:W tensor O_X→C) / image(u0:C^-1→W tensor O_X).
This is the usual null-correlation monad pulled back along the five-section morphism to the hyperplane P^4 inside P^5. The redundant coordinate does not compromise regularity: the subline is everywhere a direct summand locally, the kernel rank five everywhere. c(V)=(1-C²)^-1, c2(V)=C², det V=O. In particular ch2(V)=-C² has negative D1² and D2² coefficients, so this is outside the RM-slope semihomogeneous-filtered class of L088. This is not merely a new presentation of the HM V.

Put S=kD, B=(k/4)D, M=B². Require both M-2C and 3C-M ample. The bundle V(C) is globally generated: twisting ker b0 by C, the Koszul map wedge² W→ker b0(C) is fiberwise surjective, and projection onto V(C) is surjective. P=primitive wedge² V=trace-free symplectic self-adjoint endomorphisms is a rank-five orthogonal summand of wedge² V; hence P(2C) is globally generated. Its ch2 is -2C², by the symplectic weights. After scaling the positive line M-2C is globally generated. As in L094 take the product subsystem of sections of P M from the exterior products of the Koszul generators and the scalar sections of M-2C. A general u=Phi in this subsystem is nowhere zero, s=q_P(Phi)=b u gives a smooth connected ample Y, and the Clifford identity gives the actual normalized F of rank two on Y with det F=O. Its supported half-normal twist E has the resolution V B^-1→V B, and
    ch(E)=2S+S³/48-(S/2) C².
All six ordinary deformations preserve D and H, so all lines, five generating sections and product section factors lift by ample H¹=0 and the explicit formulas for the monad, form and Koszul maps. Thus they preserve this E by a relative resolution, as in L094. No need for H¹(P M)=0.

## Exact arithmetic and regularity simultaneously

The desired character is equivalent to
    k²=8(3x²+2Txy+y²),   q=(2xy+Ty²)/2.
The genuine RM source has T+2=(t0²-2)² by L012, with t0 the integral trace of the norm-one automorphism. Set x=1 temporarily and k=4l. The smooth conic 2l²=3+2Ty+y² has rational point (y,l)=(1,t0²-2). Its rational points are dense in the real locus (rational projection from this smooth point). On the positive-l branch near y=0, l tends to sqrt(3/2), so 2<2l<3 and both C weights tend to 1. For all sufficiently small y>0, M-2C and 3C-M are strictly ample and q>0. Choose a rational point there and clear denominators, with k divisible by four. Further common scaling makes the section lines globally generated and q integral. This works for every genuine RM trace in the source. As always the constructed q is auxiliary, not a prescribed square class.

At T=47 use the line l=7+(75/13)(y-1), giving its other intersection y=5/11081, l=13667/11081. Before the common scale two, the integral data are x=11081,y=5,k=54668,q=111985/2. M-2C=5172D-10H is ample since 5172>10*47; 3C-M=5909D+15H is ample. After scale two the actual integral fixture is (22162,10,109336,223970). This is arithmetic on the source type, not supplied numerical equations for a particular Jacobian.

## Evaluate the incoming group on the ACTUAL middle

Let K=(C^-1→O_X^6→C) in internal degrees -1,0,1, the first regular monad. The exterior square of its locally free complex in characteristic zero represents wedge² V (use the alternating idempotent on K tensor K with graded symmetry). Its terms in degrees -2,-1,0,1,2 are
    C^-2, (C^-1)^6, O^16, C^6, C².
The odd endpoint exterior square is the ordinary symmetric square of the endpoint line, and the middle has 15+1 dimensions. The last map is b0 on the middle factor, up to a common invertible sign or normalization. Twisting by M makes every term ample by M-2C ample and C ample. Hence hypercohomology is computed by the global-section complex, and
    H²(X,wedge² V tensor M)
      = coker[H^0(M+C)^6 --b0--> H^0(M+2C)].
Here and below additive notation for line bundles is used. Because b0 is an invertible constant linear transform of the five generating sections with a zero sixth coordinate, this cokernel is the same as that for five generators.

The exact Koszul complex of the five basepoint-free sections, tensored by M+2C, is
    0→M-3C→(M-2C)^5→(M-C)^10→M^10
       →(M+C)^5→M+2C→0.
Every term except M-3C has no positive cohomology, while M-3C is antiample. Splitting into short exact kernel-image sequences or the hypercohomology spectral sequence for this exact complex gives
    coker[H^0(M+C)^5→H^0(M+2C)] = H⁴(M-3C).
For example the obstruction to lifting a global section through the final map is H¹ of its kernel, identified in succession with H² and H³ of the preceding kernels and finally H⁴(M-3C) by the intervening vanishings. The trace line summand of wedge² V is O, with H²(M)=0. Thus
    H²(X,P M) = H⁴(X,M-3C) = H^0(X,3C-M)^*,
    H²(X,P M^-1) = H²(X,P M)^*.
Both are nonzero for every regular first monad with the specified five-generator pattern. These are actual cohomology groups, not virtual dimensions or an assumed generic nonvanishing. Their dimension is chi(3C-M); at the scaled fixture it is 24438882554995216. The point of the formula is to identify the space as the dual of a single positive line section space, not to build a dense matrix of that size.

## Precise new frontier, and claim boundary

The L096 middle transfer equation now has a genuine nonzero domain, dual to the above explicit section space. The two ambient middle boundary classes still are independent by the L096 proof with ch2(P)=-2C². For a general chosen Clifford section u, the actual maps s,u,b on H² must be evaluated: the necessary transfer of BOTH skew classes through (T1)-(T2) is not proved by nonzero dimension. In particular we do not assert a nonzero kernel of multiplication by s, nor that any required boundary lies in the image of the transfer map. If the equations succeed, the remaining diagonal and internal +1 primitive conditions must still be solved; L093 then removes the intrinsic mixed defect. Until then the full rank is in [20,22], not determined. The second support Y is new and smooth, and all six ordinary directions lift, so this is a concrete improvement in the constructive search rather than a relaxation to a different Hodge locus or a numerical Ext model.

Next: compute these multiplication maps using the two nested monads, in particular the Koszul identification of H²(P M^-1), before choosing further section parameters. Prescribed q, L021/Route G, all-orders transport, family coverage and independent certification remain open.

Classical inputs: exact Koszul complex for a basepoint-free tuple, regular monads, graded exterior idempotent, Kodaira/Serre and the previous Clifford construction. No external priority claim.

**Subsequent evaluation in this tranche (L098):** the finite pushforward f_*M splits into lines, so the scalar endpoint cup map vanishes identically. The two mixed normal edges are independent, despite the exact nonzero incoming cohomology. Full rank 22 for the ordinary-lifting subsystem. The earlier group-level frontier is superseded by the stronger endpoint screen; do not resample this family.
