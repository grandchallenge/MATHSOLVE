# HC-R021 L109 — Coupled two-endpoint monad with two actual surface projections

Status: internal Solve construction; not independent certification.
Parent: 732195e6fa6345c4eeb1ee8933b198d032839528. Date: 2026-12-15.
Scope: change the geometry of L105–L108 rather than resample the saturated Gaussian branch. Actual regular first monad, exact auxiliary characteristic and two surface projections. Regularity of the SECOND (Clifford support) section is not assumed.

Use the prescribed genuine RM fourfold X with D=D1+D2, H=aD1+bD2, ab=1, T=a+b. Use additive line notation. Set M=mD, J=yD+zH and d=d0 D (positive scalar in this fixture). Put
    R=(M-J)/4, C=(M+3J)/4, A=R+C=(M+J)/2,
    R1=R+3d/2, R2=R-3d/2,
    C1=C+d/2, C2=C-d/2,
    J1=C1-R1=J-d, J2=C2-R2=J+d,
    A1=C1+R1=A+2d, A2=C2+R2=A-2d.
All indicated integral tensor powers are understood after common scaling. Work in the open regime where all R_i,C_i,J_i,A_i,2R±2d are ample, M-2C-6d ample, J-6d ample, and the line classes in L110 have the indicated index signs. The fixture below satisfies them.

Let W_plus=R1^2 direct_sum R2^2 (two copies of each line), W_minus=W_plus*, W=W_plus direct_sum W_minus, with standard symplectic form. Choose y0,y1 in H0(J1), z0,z1 in H0(J2), defining smooth surfaces Z1,Z2 meeting transversely in a nonempty reduced finite scheme B0. Existence follows from general very ample sections and Bertini, after further common scaling; nonemptiness from positive intersection number. Choose x0,x1 in H0(A1), x2,x3 in H0(A2), such that each pair is nonzero at every point of B0 and the common zeros of y0,y1,x0,x1 and of z0,z1,x2,x3 are finite. General choices suffice by incidence and Bertini. Choose alpha in H0(2R-2d) and gamma in H0(2R+2d), nonzero at the respective finite schemes. These ample lines are globally generated after scaling.

Take the two actual columns of U:C1^-1 plus C2^-1→W:
    U1=(x0,x1,alpha z1,-alpha z0 ; y0,y1,0,0),
    U2=(gamma y1,-gamma y0,x2,x3 ; 0,0,z0,z1).
Their line weights agree: e.g. alpha z1 has C1+R2, gamma y1 has C2+R1. The outgoing map b=U^t Omega, with rows (-y0,-y1,0,0 ; x0,x1,alpha z1,-alpha z0) and (0,0,-z0,-z1 ; gamma y1,-gamma y0,x2,x3) up to the common alternating sign convention, satisfies bU=0: both cross products vanish separately by the two displayed Koszul pairs. Outside Z1 union Z2 the two bottom columns are independent. On Z1 minus Z2 the first top column is nonzero by the choices of x and alpha, and the second has nonzero bottom column; similarly on Z2 minus Z1. On B0 the two top columns are independent by disjoint supports and the x choices. Thus U has rank two everywhere; b is surjective everywhere. This gives the actual symplectic rank-four bundle V=ker b/im U, and rank-five orthogonal P=primitive wedge² V.

## Exact auxiliary characteristic

The monad gives
    ch2(V)=2R1²+2R2²-C1²-C2²
          =(M²-10MJ-7J²)/8+(17/2)d².
Let S=2M, B=M/2 (distinct from the finite scheme B0). For any nowhere-zero regular Clifford section u in H0(P M) with smooth support Y=(q_P(u)=0), the L073/L076 matrix factorization gives the actual supported normalized rank-two object E, with
    ch(E)=2S+S³/48+(S/2)ch2(V).
Odd ch of V vanishes by symplectic self-duality; terms beyond degree eight on X vanish. Using D²H=(T D³+H³)/3 and DH²=(D³+T H³)/3, the exact secant character 4m(D-qH³/6) is equivalent to
    7m²-30my-10mTz-7(3y²+2Tyz+z²)+204d0²=0,
    q=(10mz+7(2yz+Tz²))/16.
At T=47, the arithmetic witness before integral scaling is (m,y,z,d0)=(2870,434,10,7), q=95165/4. After scale four:
    (m,y,z,d0,q)=(11480,1736,40,28,380660).
Then R=2436D-10H, C=4172D+30H, R1=2478D-10H, R2=2394D-10H, C1=4186D+30H, C2=4158D+30H. All strict positivity and index conditions below hold using 0<a<1 and 46<b<47. This is an exact auxiliary ray at T=47, not a prescribed q or a rational-density assertion for every T. Common scaling for generation preserves the equation and multiplies q by the square. The characteristic calculation is conditional on a regular second section, not an existence proof of that section.

## Two actual determinant projections and their intersection

On Zi use j=3-i. The bottom component of U_i is zero, and its top component is nowhere zero. Write x_i^row for the restriction of row b_i to W_minus; this row is everywhere onto C_i on Zi by regularity and absence of its W_plus component there. Write K_i=ker(x_i^row:W_minus|Zi→C_i|Zi), rank three. The bottom component Y_j of U_j belongs to K_i by bU=0. Its only zeros on Zi are the transverse finite B0. Projection of a kernel vector to W_minus induces an actual map
    V|Zi→K_i/im(Y_j:C_j^-1→K_i).
Away from B0 this is a surjection onto a rank-two quotient: solve the other outgoing row using its nonzero W_plus component. Its kernel is Lagrangian (the image of the corresponding kernel in W_plus). Over all Zi take determinant projection by wedging the two bottom vectors with Y_j, obtaining a map wedge² V|Zi→det K_i tensor C_j. This is well defined since altering a representative by U_i changes no bottom vector, and altering by U_j changes it by a multiple of Y_j. Its restriction to the symplectic trace line is zero on the dense open Zi minus B0, hence zero everywhere. Since det K_i tensor C_j=-4R-C_i+C_j, twisting by M gives exactly Ji. Thus there are actual sheaf maps
    rho_i:P M→(i_i)_*(Ji|Zi), i_i:Zi→X.
They vanish fiberwise at every point of B0 because the determinant formula contains Y_j. This is not a numerical statement about a hypothetical splitting of V on the surface. L110 evaluates their actual scalar action and the remaining mixed channel. L111 tests regularity of the standard generating subsystem. No rank20, regular second section, ordinary lifts for arbitrary full sections, prescribed q, higher-order transport or independent certification is asserted.
