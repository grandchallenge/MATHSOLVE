# NS-CI-R014-A2-L5-72 — Perimeter-normalized circulation inheritance and material selector occupancy

## Scope and source locks

Tracker MATHSOLVE#59. Integration base cdf78c73cbd394c14c3d2cf302e1957914faf9cb. L5-71 protected merge 5399ececc1b18aa81546f977253bd4435a7d5f6b, proof blob aa19303d62cc689a99e7cab8d524ff7aaa7cdcbd. L5-68 proof blob 0904a9ce907ea89ad1d058dcfce62abbacaf43d4. Work on the actual full Navier–Stokes trajectory, with no change of material velocity and no assumption of strong vorticity or tube alignment. Strengthen the circulation detector by normalizing by perimeter, bound the TOTAL absolute viscous circulation change on a growing record window, and derive a selector-occupancy lower bound weighted by the actual material perimeter. The result removes positive viscous flux production as a substantial source on these terminal windows, not on the entire history. No universal flux budget, A2 closure, threshold change or independent certification.

## 1. A growing backward window and a uniform second-derivative bound

Use the first gradient records M_n=||grad u(t_n)||inf tending to infinity of a hypothetical classical-before-breakdown finite-energy A2 trajectory, with viscosity nu>0 and E=sup||u||2. Choose dyadic K_n with sqrt(M_n/nu)<=K_n<2sqrt(M_n/nu). Put

    v_n(s,y)=u(t_n+s/(nu K_n²),y/K_n)/(nu K_n),
    D_n=nu K_n²(t_n-t_base),
    L_n(s)=Lambda(t_n+s/(nu K_n²))/K_n.

Then the normalized viscosity is one, the gradient is <=1 throughout [-D_n,0], and its terminal norm is >1/4. The initial regular time t_base is fixed, and D_n is comparable to M_n with fixed physical constants. Set B_n^*=sqrt(D_n), for all sufficiently large n so B_n^*+1<D_n. The physical enlarged window has length (B_n^*+1)/(nu K_n²)->0 and tends to T. Consequently

    delta_n^*=int_(-B_n^*-1)^0 L_n(s)² ds ->0.

The L5-68 occupancy proof (4)--(7) applies on [-B_n^*,0] with the same constants: its good-time argument needs only the preceding unit time margin, the geometric occupancy sum is independent of slab length, and the initial heat term uses D_n-B_n^*. Choose dyadic r_n with

    r_n² comparable to C2 delta_n^*+D_n^-1/2,

rounding upward, where the fixed C2 is sufficiently large for the desired small tail tolerance. Then r_n->0, r_n²(D_n-B_n^*)->infinity, and k_n=K_n r_n->infinity. The physical cutoff stays above the original inhomogeneous bottom. Equations (5)--(7) of L5-68 bound the sum of block gradients above r_n (including a fixed LP overlap) on this entire window by C sqrt(c0)+epsilon+o(1). The locked c0 is unchanged. Under the sufficient smallness comparison of L5-68 and small fixed epsilon, the inner low field S_(log2 r_n) v_n(0) carries a positive absolute fraction of the normalized terminal gradient.

Independently of A2 and c0, on this growing slab we have

    sup ||Delta v_n||inf <= C.                                (1)

Indeed set a_q(s)=||grad Delta_q v_n(s)||inf. The gradient record bound gives a_q<=C on all q; the L5-66 moving-frame annular heat estimate gives a_q<=C exp(-c2^(2q)(D_n-B_n^*))+C2^(-2q). Therefore sum_q 2^q a_q<=C by using the first bound for q<0 and the heat bound for q>=0 (elapsed time >=1). Bernstein and the absolutely convergent differentiated homogeneous reconstruction give ||grad² v_n||inf<=C. The individual smooth finite-energy velocity has no polynomial contribution in this reconstruction. This bound does not require control of the absolute rescaled velocity or of the pressure amplitude. In physical units (1) is a bound C nu K_n³ on ||Delta u||inf over the stated window.

## 2. Perimeter-normalized round-circle detection

For any smooth solenoidal finite-energy f, let C_f(rho) be its maximum absolute round-circle circulation at radius rho, as in L5-71. The locked disk-average inverse gives

    ||grad Delta_q f||inf <= C lambda_q² C_f(alpha/lambda_q).

Apply this at the terminal time to actual u and the inner low filter at k_n. The latter retains >=c M_n gradient. Finite energy removes the physical low cutoff d_n comparable to eta(M_n/E)^(2/5), for small fixed eta, as in L5-71. Thus in a finite intermediate annular band with lambda_q between fixed multiples of d_n and k_n,

    c M_n <= C sum_q lambda_q² C_u(alpha/lambda_q)
           <= C k_n max_q [lambda_q C_u(alpha/lambda_q)].   (2)

The second step uses the geometric sum of lambda_q, not lambda_q²; fixed smooth low filters commute and have bounded annular convolution norms. This is a stronger choice of detector than maximizing absolute circulation alone. Choose a near-maximizing actual round circle of radius rho_n=alpha/lambda_q in this band, orient it positively, and let Gamma_n(b) be its physical circulation at b=t_n. We obtain simultaneously

    c/k_n <= rho_n <= C(E/M_n)^(2/5),
    Gamma_n(b)/(2 pi rho_n) >= c M_n/k_n,
    Gamma_n(b) >= c M_n/k_n².                               (3)

In normalized coordinates at s=0 denote its radius by h_n=K_n rho_n, perimeter by l_n(0)=2 pi h_n, and signed circulation by g_n(0)=Gamma_n(b)/nu. Then

    h_n>=c/r_n,       g_n(0)/l_n(0)>=c/r_n,
    g_n(0)>=c/r_n².                                          (4)

No lower bound on the circle's average vorticity density is inferred; in particular a strain-dominated record is allowed. The crucial quantity is circulation per unit length, invariant under constant translations of velocity. Both the physical radius and terminal physical perimeter tend to zero.

## 3. Total viscous circulation production is negligible on a diverging record window

Follow the same actual circle backwards by the full actual normalized velocity v_n, with no spatial filtering of the material velocity. Let C_n(s) be that material loop, l_n(s) its perimeter, and g_n(s) its signed normalized circulation. Exact Kelvin differentiation on every classical compact subinterval gives

    g_n'(s)=oint_C_n(s) Delta v_n(s) dot dy.

The material curve derivative yields l_n(-tau)<=l_n(0) exp(tau), since the actual gradient is <=1. This follows by integrating the tangent variational equation; it does not assume the loop stays round. The second derivative bound (1) therefore implies, for 0<=tau<=B_n^*,

    int_(-tau)^0 |g_n'(s)| ds <= C l_n(0)(exp(tau)-1).        (5)

In contrast to L5-71's area integral of Delta omega, this bound uses the PERIMETER and only two velocity derivatives. It controls the absolute variation, hence also the accumulated positive part of the signed viscous flux, not merely its net change.

Define the logarithmically growing backward window

    B_n=(1/2) log(1/r_n).

It tends to infinity and B_n<=B_n^* for large n because r_n>=cD_n^-1/4. Its physical length B_n/(nu K_n²) tends to zero. Equations (4),(5) prove

    int_(-B_n)^0 |g_n'(s)| ds / g_n(0) <= C sqrt(r_n) ->0.    (6)

The same bound holds for the full physical circulation variation divided by terminal physical circulation, since both scale by nu. Uniformly for 0<=tau<=B_n,

    g_n(-tau)>= (1-C sqrt(r_n))g_n(0)>0,
    g_n(-tau)/l_n(-tau)>= c r_n^-1 exp(-tau)>=c r_n^-1/2.     (7)

Thus asymptotically ALL of the selected large flux is inherited over a growing number of normalized deformation times. No local vorticity-alignment condition and no small filtered Euler defect were needed in the Kelvin estimate. Threshold smallness was used solely to locate the initial detector. These are actual transported loops within a single solution; no nesting across records is assumed.

Moreover their entire physical perimeters on this window tend uniformly to zero:

    length_phys(C_n(-tau)) <= C (E/M_n)^(2/5) r_n^-1/2
                             <= C' M_n^(-11/40).

Here r_n>=cD_n^-1/4 and D_n comparable to M_n give the exponent -2/5+1/8=-11/40. Their diameters are no larger than their perimeters. Their spanning material disks also have vanishing area on this window: volume preservation bounds backward area distortion by exp(tau), so area<=pi rho_n² exp(B_n). Hence the growing terminal window does not allow a large physical initial surface or perimeter to supply the large circulation by ordinary bounded flux density. Rather, the predecessor loop at its earlier terminal time already has divergent circulation on a shrinking physical loop. This does NOT transport the divergence all the way to a common regular time. The earlier times still approach T.

## 4. Direct selector occupancy along the same material loops

There is a further necessary bound that directly couples the material reconstruction to the A2 resource. Set E_n=sqrt(K_n)E/nu, the uniform bound on ||v_n(s)||2. At any time in the record history, split into the actual original selector-low part and the strict-high annuli (with their indices shifted by log2 K_n). The low part has supremum <=C E_n L_n(s)^(3/2) by the low L2 kernel bound; fixed offsets in the cutoff only change C. For each strict-high annulus q the amplitude is <=c0 2^q and, by the annular inverse derivative and gradient record bound, also <=C2^-q. Summing this minimum over all integers gives <=C sqrt(c0). Thus

    ||v_n(s)||inf <= C E_n L_n(s)^(3/2)+C sqrt(c0).           (8)

For c0=0 the high contribution is zero. The bottom is treated by the original inhomogeneous low cutoff, whose rescaled kernel satisfies the same L2 estimate. The strict-high expansion above it is absolutely summable. Equation (8) uses the locked actual selector, not a new one.

Since circulation is bounded by the loop perimeter times velocity supremum (or by the perimeter times the velocity oscillation on the loop), (8) gives at every classical time where the selector condition is defined,

    L_n(s)² >= c E_n^(-4/3)
                  [g_n(s)/l_n(s)-C sqrt(c0)]_+^(4/3).       (9)

On the selected growing window the bracket is >=c g_n(0)/l_n(s) for all large n by (6),(7). Therefore the actual A2 expenditure has the geometric lower bound

    int_(-B_n)^0 L_n(s)² ds
        >= c E_n^(-4/3) g_n(0)^(4/3)
                              int_(-B_n)^0 l_n(s)^(-4/3) ds. (10)

This is a necessary material-perimeter-weighted occupancy, independent of the vortex orientation. In physical variables the same relation reads

    int_(t_n-B_n/(nu K_n²))^t_n nu Lambda(t)² dt
        >= c nu E^(-4/3) Gamma_n(t_n)^(4/3)
                              int length(C_n(t))^(-4/3) dt,

with the time integral on the same interval. Scaling follows from g=Gamma/nu, l=K_n length_phys, ds=nu K_n² dt, E_n=sqrt(K_n)E/nu. The perimeter and signed circulation must refer to the SAME transported loop. There is no assumption of disjointness across n and no sum of charges across different loops.

In particular (7),(9) yield the pointwise necessary occupancy envelope

    L_n(-tau)² >= c E_n^(-4/3) r_n^(-4/3) exp(-4 tau/3),
                      0<=tau<=B_n.                         (11)

Integrating recovers delta_n^* r_n^(4/3)>=c E_n^(-4/3). Since delta_n^*<=C r_n², this implies r_n²>=c E_n^(-4/5). The heat floor D_n^-1/2 is negligible compared with E_n^-4/5 (D_n comparable to K_n², E_n proportional to sqrt K_n). Consequently delta_n^*>=c nu E^(-4/5)M_n^-1/5, recovering the L5-68 exponent. No nonvanishing charge follows merely from (11); the exponential allowance for backward perimeter growth makes its integral finite as B_n->infinity. If the actual geometry gives a better perimeter estimate, (10) preserves its quantitative effect instead of replacing it by the worst exponential. For example bounded relative perimeter on this window would multiply the preceding bound by B_n, still insufficient by itself to prove A2.

## 5. Exact remaining boundary

L5-71 left large initial material flux or positive viscous flux production as a dichotomy. The perimeter detector and the actual full Kelvin equation now exclude substantial viscous acquisition on a logarithmically diverging number of normalized terminal deformation times, including its total positive variation. The same enormous circulation must already exist on a predecessor loop of vanishing physical perimeter, and the actual selector pays the perimeter-weighted price (10). These statements are stronger than net approximate low-field Kelvin conservation on fixed slabs, and require no coherent-vorticity premise.

They do not rule out acquisition earlier than the selected growing window, do not control the perimeter along the whole backward history to a fixed regular time, and do not guarantee that the circles selected at different records belong to the same material family. The exact missing estimate is a long-history upper bound on the circulation of these actual shrinking-loop ancestors, or a lower bound on their inverse-perimeter occupation in (10) strong enough to force a nonsummable selector expenditure. The worst-case exponential material length distortion is not sufficient. It would be incorrect to infer absence of viscous production over the whole lifetime, or that all such material loops remain small back to t_base. Locked threshold calibration and A2 remain open; no independent certification.

Disposition:
PERIMETER_NORMALIZED_ACTUAL_CIRCULATION_DETECTOR__TOTAL_VISCOUS_FLUX_VARIATION_NEGLIGIBLE_ON_DIVERGING_DEFORMATION_WINDOWS__SHRINKING_MATERIAL_LOOP_FLUX_INHERITANCE__DIRECT_PERIMETER_WEIGHTED_A2_OCCUPANCY__LONG_HISTORY_RECRUITMENT_OPEN.
