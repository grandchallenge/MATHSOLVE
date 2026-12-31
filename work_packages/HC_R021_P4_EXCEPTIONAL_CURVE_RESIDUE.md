# HC-R021 L114 — Actual exceptional coupled monad with nonzero residual intersection quotient

Status: internal Solve result, not independently certified.
Parent: 66c239b4081706d51187443c14f6480fc18d763a. Date: 2026-12-16.
Scope: L109 fixture T=47 and common integral scales, L110 quotient (I), L112 restriction duality. Constructs a regular first monad and computes the entire exceptional Q12, not only its product-syzygy screen. L115 tests its scalar action. No regular second section assumed.

Use additive line notation from L109–L113, including A1=A+2d, A2=A-2d, J1=J-d, J2=J+d, L=4J-A and L12=3A. Choose the defining sections y0,y1,z0,z1 generally so Z1,Z2 and the additional mixed surface Z*=(y0=z0=0) are smooth, the two curves G1=(y0=y1=z0=0), G2=(y0=z0=z1=0) smooth, and B0=(y0=y1=z0=z1=0) a reduced finite scheme. These are simultaneous open Bertini conditions for sufficiently scaled very ample lines. All are nonempty by positivity. The computations apply on the genuine prescribed RM X.

## 1. Deliberate exceptional section pairs, actual regularity

Set
    x1=z0 p,   p in H0(X,A1-J2),
    x3=y0 p',  p' in H0(X,A2-J1).
Both coefficient lines are ample at the L109 fixture, as checked in replay. Choose p,p' generally after global generation. Choose x0,x2 general sections of A1,A2 nonzero on every point of B0. On Z1 the common zero locus of x0,x1 is finite: x0 avoids the finitely many curve components of the zero divisor of z0 p on Z1. Analogously x2,x3 have finite common zeros on Z2. The general p,p' do not vanish identically on the corresponding surfaces. Choose alpha and gamma exactly as in L109, nonzero on those respective finite schemes. Thus all rank-two regularity conditions of L109 hold despite the specialized x1,x3. Its actual symplectic cohomology V and P are unchanged in ranks and numerical characters. In particular the exact auxiliary q=380660 at the integral fixture is preserved, conditional on a regular second support. The chosen common scales preserve all sign conditions. There is no claim that x0 or x2 are nonvanishing on the entire surfaces.

On B0, x1=x3=0 and x0,x2 are invertible in their line fibers. For g in H0(X,L), put
    lambda_g = g|B0/(x0 x2)|B0 in H0(B0,4J-L12).
The denominator is a nowhere-zero section of A1+A2=2A on the reduced finite scheme, so this expression is a genuine section of the indicated line there. It need not extend to X. Use the point trace pairing between H0(B0,L12) and H0(B0,4J-L12), fixing the trivialization of K_X and the Koszul adjunction K_B0=4J|B0. L112 gives injectivity of restriction H0(X,L) and E(A)^perp=E(L). Consequently the lambda_g form a subspace of dimension h=h0(X,L), and they exhibit the necessary pair rank-drop relation of L113: the annihilator for the second-pair map alone is x0 lambda_g=g|B0/x2 in H0(B0,L-A2), with x2(x0 lambda_g)=g|B0 and x3(x0 lambda_g)=0.

## 2. Full S1 and S2 image annihilation by curve residues

Use L110 notation S_i=H0(Z_i,K_i(M+Ci)). For w in S1 write its four bottom coordinates (a0,a1,c0,c1), with a entries in M+C1-R1 and c entries in M+C1-R2. Its actual equation on Z1 is
    x0 a0 + z0 p a1 + alpha z1 c0 - alpha z0 c1 = 0.
On G1 the equation reduces to x0 a0+alpha z1 c0=0. The two sections x0 and alpha z1 have no common zero on G1: the other two entries of row b1 vanish there and regularity of that row on Z1 was established above. At every zero of x0 on G1, alpha z1 is therefore invertible, and the equation gives c0/x0=-a0/(alpha z1) as a regular local section. These expressions agree on overlaps, hence c0/x0 extends to a global section of A on G1; the line is M+C1-R2-A1=M-R1-R2=A. This argument works scheme-theoretically at zeros, not just pointwise. Since b2(w)|B0=x2 c0|B0, its pairing with lambda_g is the trace on B0 of (g c0/x0)|B0.

Now G1 is the complete-intersection curve with cuts J1,J1,J2; K_G1=(2J1+J2)|G1. Its divisor B0 is cut by z1 of J2, so K_G1(B0)=4J|G1. The product g c0/x0 is a global section of K_G1(B0). Its restriction to B0 has zero trace: in the exact sequence 0→K_G1→K_G1(B0)→K_B0→0 the connecting boundary annihilates restrictions of global sections, and its pairing against the constant 1 is the trace of B0 by adjunction. This applies equally if the curve has multiple connected components; the constant 1 on all of them suffices. Orienting the Koszul cuts in a different order may multiply the trace by a common sign, which does not affect zero. Therefore lambda_g annihilates the entire S1 image.

For S2 use coordinates in the same order; its row on Z2 is (gamma y1,-gamma y0,x2,y0 p'). On G2 the equation is gamma y1 a0+x2 c0=0. Again these two row entries have no common zero, so a0/x2 is a global section of A on G2. The actual mixed evaluation b1(w)|B0=x0 a0|B0 and lambda_g give the trace of g a0/x2. Here K_G2(B0)=4J|G2 because G2 has cuts J1,J2,J2 and B0 adds y1. The same residue argument proves zero. Thus every lambda_g annihilates all S1+S2, including non-Koszul syzygies.

Conversely, the elementary cross syzygy of positions 0 and 2 of b1, multiplied by each ambient section t of A, gives mixed evaluation plus or minus x0 x2 t on B0 (L112). Hence the actual image contains x0 x2 E(A). Its annihilator is exactly (x0 x2)^-1 E(L) by L112. Together with the preceding full annihilation this proves
    Q12^* = (x0 x2)^-1 E(L),     dim Q12 = h0(X,L).
At the fixture h=5,491,411,077,376 (multiply by n^4 under common scale n). This is a nonzero exact quotient, not a generic-rank argument or lower bound on the cokernel of a restricted product map. It is compatible with regularity of the actual first monad. No exceptional full scalar action or regular second section follows from the quotient alone; L115 evaluates that action.

Classical inputs: regular embedding residue duality, curve adjunction, exact Koszul syzygies, ample generation/Bertini, L109–L113. Finite replay tests arithmetic and the concrete row identities only; the continuum proof is separate. No target rank20, prescribed q or independent certification.
