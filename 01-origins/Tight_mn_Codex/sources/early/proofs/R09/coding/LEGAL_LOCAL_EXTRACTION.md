# Round 9 C: legal local extraction, exact decoder tensorization, and its limit

All logarithms are base two. Status: complete finite-dimensional mathematical proofs below; no unconditional all-code bound for the actual singlet channels is claimed. The decoder tensorization is a standard consequence of conditional min-entropy SDP duality, reproved here to make the resource model explicit. Its use as a structural sufficient condition for the present regularization problem is this round's adaptation.

## Main interface and precise scope

The principal interface is the RELATIVE-ENTROPY theorem C2, especially its DECODER-AWARE form (3.10), with the original max-relative ordered domination C1 retained as a sufficient special certificate. Let D be the same legal joint decoder that achieves constant success. If its decoded output is within relative entropy u of an explicit point obtained by passing a convex mixture of PRODUCT LEGAL local channel outputs through this same D, two legal local generation codes have product success at least 2^[-(u+1)/f0]. No decoder-factorization assumption is needed. A raw pre-decoder output or input comparison is sufficient but stronger.

For a joint flat score t, f0=15/128 after target shortening, v=(u+1)/f0, and the root's explicit discrete projector polynomial gives

    t<=2b_n+35+v+4B_n^*(2^(-v))+8log(2n)+2c_(d_n).

Every prescribed class with u<=C n^alpha, fixed alpha<1, thus has an effective summable converse. The actual missing statement is coverage after permitted input/decoder reoptimization. Raw input entropy and robustness, and even raw pre-decoder output relative entropy to the legal hull, cannot be made universally sublinear, as the actual pure singlet spectator examples prove. Merely defining the decoder-aware cone is not a proof of coverage or a reduction of the problem's difficulty. The root polynomial dependency is `research_round9/root/DISCRETE_PROJECTOR_POLYNOMIAL.md`.

## 1. Objects, operation model, and inherited dependencies

Let K_i: L(A_i)->L(B_i) be arbitrary finite-dimensional channels. A generation input is an arbitrary normalized pure state on R_i A_i. A receiver may apply any CPTP map D_i:B_i->C_i, where dim R_i=dim C_i=M_i. There is no shared entanglement initially between Alice and Bob. A mixed R_i A_i state can be replaced by one of its pure preparation components whenever the objective is fidelity to a fixed pure target.

The normalized target is Phi_M=|Phi_M><Phi_M|, |Phi_M>=M^(-1/2) sum_j |j,j>. All F in this note mean squared fidelity, equivalently overlap with this pure target. The pulled-back receiver test is

    Q_RB=(id_R tensor D^dagger)(Phi_M).

It satisfies Q>=0 and Tr_R Q=I_B/M. Conversely those two conditions are exactly the normalized Choi conditions for a decoder adjoint. In particular Q<=I, because D^dagger is unital and Phi_M<=I. A general positive R E test is not such a decoder.

For the project, A_i=A_n=M_(n,0), K_i=K_n, n even. Inherited Round 8 facts, not proved anew here:

1. A flat joint input with score t generates a pure-input joint scheme with log M>=t-16 and F>=p0=15/64.
2. Any actual local generation scheme of target M and squared success F>=p has

   b_n >= log M+log F-2 B_n(p)-4 log(2n)-9-c_(d_n).       (1.1)

   Here c_(d_n)<=log(n+1), and for all n>=4

   d(n,p)=ceil[(sqrt(n)/2) ln(4n/sqrt(p))],

   B_n(p)=3d(n,p)+n h2(d(n,p)/n) if d(n,p)<=n/2,
          2n otherwise.

3. For fixed integer s, F>=n^(-s) gives log M<=b_n+A_s(n), with explicit A_s(n)=O_s(sqrt(n) log^2(n+1)) and effectively summable normalized geometric tail.

The input space for the joint problem is A_n tensor A_n, not the full A_(2n).

## 2. Exact receiver SDP and multiplicativity on product states

For any normalized state sigma_RB with dim R=M, define

    f_M(sigma)=max_D Tr[Phi_M (id tensor D)(sigma)]
              =max {Tr Q sigma: Q>=0, Tr_R Q=I_B/M}.      (2.1)

No assumption on sigma_R is imposed. Its SDP dual is

    f_M(sigma)=min {Tr Y/M: I_R tensor Y>=sigma},          (2.2)

where Y may equivalently be required PSD. Indeed, taking an R basis expectation of I_R tensor Y>=sigma>=0 implies Y>=0. Strong duality follows from the strictly feasible dual Y=c I_B, with c>||sigma||_infty. The primal is nonempty and compact: Q=I_RB/M^2 is feasible and Tr Q=dim(B)/M is fixed.

For normalized sigma_i on R_i B_i, their normalized targets tensorize:

    Phi_(M1 M2)=Phi_M1 tensor Phi_M2

after the fixed identification R=R1 tensor R2 and C=C1 tensor C2. Product primal optimizers give

    f_(M1 M2)(sigma_1 tensor sigma_2)>=f_M1(sigma_1)f_M2(sigma_2).

For positive dual-feasible Y_i, the order

    sigma_1 tensor sigma_2
    <=(I_R1 tensor Y_1) tensor (I_R2 tensor Y_2)

shows product dual feasibility. The dual objective is the product of the local objectives. Therefore

    BOX: f_(M1 M2)(sigma_1 tensor sigma_2)
         =f_M1(sigma_1) f_M2(sigma_2).                   (2.3)

Arbitrary entangling joint decoders are included in the left side. They do not improve this fixed product-state objective. Equation (2.3) is conditional min-entropy additivity in operational normalization; it is NOT multiplicativity after optimizing arbitrary joint encoder states.

## 3. Legal extraction from ordered separable domination

Fix R=R1 tensor R2, M=M1M2, and a legal joint input xi on R1 R2 A1 A2. It may be pure or mixed. Suppose a normalized approximation xi_tilde obeys

    (1/2)||xi-xi_tilde||_1<=epsilon,

    xi_tilde<=kappa sum_y q_y rho_1^y tensor rho_2^y,     (3.1)

where q_y is a probability distribution, each rho_i^y is a normalized state on R_i A_i, and kappa>=1. All A_i supports must stay in the declared channel input spaces. A decoder for xi succeeds with squared fidelity F. Its Q from Section 1 is an effect, so contractivity and the variational trace-distance bound give

    Tr Q (id_R tensor K_1 tensor K_2)(xi_tilde)
    >=F-epsilon.                                       (3.2)

Complete positivity preserves (3.1). Applying Q and (2.3) gives

    F-epsilon
    <=kappa sum_y q_y Tr Q[sigma_1^y tensor sigma_2^y]
    <=kappa sum_y q_y f_M1(sigma_1^y) f_M2(sigma_2^y),   (3.3)

where sigma_i^y=(id tensor K_i)(rho_i^y). Hence some y satisfies

    f_M1(sigma_1^y) f_M2(sigma_2^y)>=(F-epsilon)/kappa.  (3.4)

Choose the local maximizing CPTP decoders from (2.1). Each local fidelity lies in [0,1], so both individually are at least the right side of (3.4). Finally decompose rho_i^y into normalized pure states. Target overlap is linear; some pure preparation component has at least the same fidelity under the already selected decoder. Preparing that component before the channel is allowed. No channel-output postselection, environment access, side entanglement, or extra communication is used.

**Theorem C1 (proved).** Equations (3.1) and epsilon<F imply two legal pure-input local generation schemes, of the exact target dimensions M1 and M2, with

    F1 F2>=(F-epsilon)/kappa,
    F_i>=(F-epsilon)/kappa.                             (3.5)

The product fidelity bound remains true after choosing pure components separately, since neither fidelity decreases. The decomposition into product input states is a proof certificate for two newly selected inputs. It is not an instruction to measure or split the original joint state in the lab.

This theorem removes a false extra obstacle: a factorization or small robustness of the joint Bob decoder is NOT necessary. Exact decoder SDP tensorization already handles it.

### Relative-entropy version: a weaker hypothesis than max-relative domination

Let omega=(id_R tensor K_1 tensor K_2)(xi). Define the explicit legal product-output hull

    P_K=conv{sigma_1 tensor sigma_2:
             sigma_i=(id_Ri tensor K_i)(rho_i),
             rho_i a normalized state on R_i A_i}.      (3.6)

The requirement that each local factor is an ACTUALLY ACHIEVABLE channel output is essential. An arbitrary separable state on R1B1:R2B2 need not have such a decomposition.

Suppose an explicit sigma in P_K obeys D2(omega||sigma)<=u. Apply the binary channel with effects Q,I-Q, using the original legal joint decoder. Write F=Tr Q omega and q=Tr Q sigma. Relative entropy data processing yields

    u>=d2(F||q)
      =-h2(F)-F log q-(1-F)log(1-q)
      >=F log(1/q)-h2(F).

Consequently

    q>=2^[-(u+h2(F))/F].                               (3.7)

For F>=f0>0 this is at least 2^[-(u+1)/f0]. Decompose sigma as in (3.6), and apply (2.3) term by term. Some pair of legal local schemes therefore satisfies

    BOX: F1F2>=2^[-(u+h2(F))/F],
         F_i>=2^[-(u+h2(F))/F].                         (3.8)

Pure initial states may again be selected separately without lowering either local fidelity. This is a complete proof of the following useful alternative.

**Theorem C2 (proved).** A bounded relative-entropy comparison to the legal product-output hull gives local extraction with the explicit success (3.8), despite an arbitrarily entangling joint Bob decoder. This follows from binary data processing and the exact receiver SDP, without an additional substate invocation.

A sufficient input-side certificate is a normalized separable sigma_in with D2(xi||sigma_in)<=u, since complete positivity and relative-entropy data processing place its output in P_K and do not increase u. For pure xi, write its Schmidt decomposition across (R1A1):(R2A2) as

    |xi>=sum_j sqrt(lambda_j)|a_j>|b_j>.

The explicit separable Schmidt-diagonal state

    sigma_in=sum_j lambda_j |a_j,b_j><a_j,b_j|

has

    D2(xi||sigma_in)=-sum_j lambda_j log lambda_j
                    =S(xi_(R1A1)).                    (3.9)

Thus small ordinary entanglement entropy of the chosen code input is already sufficient. This is weaker than requiring its max-relative separable domination to be small: a small probability weight on a very large Schmidt tail can make the latter much larger. No claim is made that actual positive-score inputs always have small entropy after reference reorganization.

### Decoder-aware comparison: harmless spectator outputs may be discarded

The raw output comparison can still charge code-independent entangled spectators; the adversarial branch gives an actual-noise extensive-cost example. There is a legitimate weaker variant of C2. Let D be the SAME legal joint receiver decoder that achieves F, and define

    omega_dec=(id_R tensor D)(omega),
    P_(K,D)=(id_R tensor D)(P_K).                      (3.10)

If an explicit sigma_dec in P_(K,D) satisfies D2(omega_dec||sigma_dec)<=u, apply binary data processing to the actual target effect Phi_M. This gives the same bound (3.7). A decomposition of sigma_dec through (3.10) comes from explicit product local inputs. For every such term, its joint target overlap is at most the product of the two optimal legal local decoder overlaps, by (2.3). Thus (3.8) and every consequence of C2 remain valid.

P_(K,D) need NOT consist of separable states after D: D can be entangling across the two receiver halves. Its defining property is its origin in actual product local channel inputs, which is retained in the proof certificate. Substituting an arbitrary separable post-decoder state would again be invalid.

If D discards a fixed pure entangled spectator's noisy output, replacing that spectator by a pure product input leaves omega_dec unchanged; the decoder-aware cost can then be zero even when the raw output relative-entropy cost is extensive. Thus the variant passes the spectator countercheck. This is a sharper possible structural target, not a proof of uniform coverage and not evidence that the target is easy. If no actual channel property bounds this cost or explicitly constructs sigma_dec, introducing the cone alone is only a reformulation.

## 4. Reference-dimension shortening with a constant fidelity cost

There is no assumption that an inherited generation target M is composite. Let rho_RC be the decoded state of a pure generation input, with dim R=dim C=M and success F. In the target basis set

    C_ij=<i,i|rho|j,j>.

The matrix C is PSD and sum_ij C_ij=M F. Fix 2<=L<=M. For an L-element coordinate subset S, let P_S be its projector, and prepare the normalized input obtained by projecting R onto S BEFORE channel use. Its normalization is

    p_S=Tr(P_S rho_R).

On output C, the decoder is followed by compression onto S, with the failure subspace mapped to any fixed output vector. This is CPTP. Its nonnegative success contribution is

    g_S=(1/L) sum_(i,j in S) C_ij,

so its total normalized success is at least g_S/p_S for p_S>0. For uniformly random S,

    E p_S=L/M,

    E g_S=(L-1)/(M-1) F
          +(M-L)/(M(M-1)) Tr C.                        (4.1)

The last term is nonnegative. A weighted averaging argument therefore finds some S with

    g_S/p_S >= M(L-1)/(L(M-1)) F >=F/2.                (4.2)

Terms with p_S=0 have g_S=0 and do not affect the argument. This is a generation-code shortening; it does not assert a flat reference marginal. Importantly, there is no inverse p_S penalty in the final fidelity: the new pure state is selected as an initial state, not prepared by a post-channel heralded protocol.

Choose L=2^floor(log M). It loses less than one bit and admits R=R1 tensor R2 with

    M1=2^floor(log L/2), M2=2^ceil(log L/2).

Thus log(M1 M2)>=log M-1 and M2/M1<=2. The case L=1 is the trivial one-dimensional code.

## 5. Explicit restricted-domain score converse

Take an arbitrary actual joint flat P, and put t=t_(K_n^2)(pi_P). Round 8 yields a joint scheme log M>=t-16, F>=15/64. Section 4 yields a target with factored dimension M1M2 and

    log M1+log M2>=t-17,
    F>=f0:=15/128.                                    (5.1)

Suppose at least one such scheme has an input approximation satisfying (3.1) with

    epsilon<=15/256,
    kappa<=n^c                                           (5.2)

for a fixed c>=0, uniformly for the declared class of P. Theorem C1 then gives

    F_i>= (15/256)n^(-c)>=n^(-s),
    s=ceil(c)+3, n>=4.                                 (5.3)

The local amplification/flat return from Round 8 proves, for every P in this class,

    BOX: t_(K_n^2)(pi_P)<=2b_n+17+2A_s(n).              (5.4)

This is an explicit all-blocklength, effectively summable converse for a specified STRUCTURAL class. It is a genuine legal extraction theorem, but the structural coverage of all P is OPEN and cannot be assumed from covariance or the actual noise.

The epsilon condition can be replaced by any explicit epsilon<f0, with the corresponding constant included in the polynomial success threshold. No smoothing of the actual target reference marginal to flatness was used.

### A larger sufficient cost scale

The general Round 8 bound (1.1) permits a non-polynomial kappa as well. Put

    kappa<=2^u, u>=0,
    p_*:=15/256,
    p=p_* 2^(-u).

The two local codes have F_i>=p and, more sharply, F1F2>=p. Summing (1.1) and using (5.1) yields

    t<=2b_n+H_n(u),

    BOX: H_n(u)=35+u-log p_*+4B_n(p_*2^(-u))
                +8log(2n)+2c_(d_n).                   (5.5)

This formula is explicit for every even n>=4. The occurrence of u only ONCE outside B is due to the product bound F1F2>=p, rather than multiplying two separate lower bounds p.

For Theorem C2 one can instead use the unsmoothed shortened code with F>=f0=15/128. If D2(omega||sigma)<=u for some sigma in the legal hull (3.6), set

    v=(u+1)/f0, p=2^(-v).

The same summation of (1.1) gives the different explicit bound

    BOX: t<=2b_n+35+v+4B_n(2^(-v))
                    +8log(2n)+2c_(d_n).               (5.7)

The entropy u here is not log kappa and should not be identified with it. A polynomial success threshold follows whenever u=O(log n).

For u(n)<=C n^alpha with fixed C and 0<=alpha<1/2, the displayed degree formula gives

    d(n,p)=O_C(sqrt(n)log(n+1)+n^(1/2+alpha)).

Using h2(x)<=x log(e/x) in its applicable range proves

    H_n(u(n))=O_C(sqrt(n)log^2(n+1)
                         +n^(1/2+alpha)log(n+1)).      (5.6)

The normalized dyadic or fixed-ratio geometric tails converge effectively: each term is a constant times j^k 2^(-epsilon j), with epsilon>0. Formula (5.5), not a hidden asymptotic constant, is the default finite-n certificate. A fully uniform structural theorem at such a cost scale would already suffice for effective tight regularization.

The main original sqrt(n log n) target is stronger than (5.4)-(5.6). These restricted results should not be presented as that sharp bound.

### Improved discrete projector polynomial supplied by the root branch

The root branch subsequently supplies a completely explicit improvement B_n^*(p), the minimum of the old B_n(p), the exact-projector cost 2n, and the following candidate for each 1<=m<=n-2. Put

    L=ln(4n/sqrt(p)),
    d_m=ceil{sqrt(n)/(2sqrt(m+1)) [m ln(en/m)+L]},
    v_m=m+d_m.

When v_m<=n/2, the candidate cost is 3v_m+n h2(v_m/n). The projector polynomial is

    A_m(k)=product_(i=1)^m (1-k/i),

    R_d(k)=T_d((n+m+1-2k)/(n-m-1))
            /T_d((n+m+1)/(n-m-1)),
    q(k)=A_m(k) R_d(k).                                (5.8)

Checks: q(0)=1; it vanishes exactly at integers 1,...,m. At the remaining integer grid points |A_m(k)|=binom(k-1,m)<=(en/m)^m. The Chebyshev numerator has modulus <=1, and with r=(m+1)/n,

    arcosh((1+r)/(1-r))=2atanh(sqrt(r))>=2sqrt(r).

The denominator is at least (1/2)exp(2d sqrt(r)), so |q(k)|<=sqrt(p)/(2n). Every grid value has modulus <=1. Newton finite differences therefore have modulus <=2^j even if q is large BETWEEN grid points, and the inherited projective-norm expansion gives exactly the stated cost. This is an independently checked adaptation of the root construction; its standalone all-n proof and strict polynomial certificate are owned by the root branch.

All bounds (5.5) and (5.7) remain valid after replacing B_n by B_n^*. Taking m=ceil L when feasible gives

    v_m=O(sqrt(nL) log(n+1)+L),
    B_n^*(p)=O(sqrt(nL) log^2(n+1)+L log(n+1)).         (5.9)

Consequently either a log-domination cost or the C2 relative-entropy cost bounded by C n^alpha, for ANY fixed alpha<1, now gives a sublinear effectively summable score converse for that structural class. The concrete B_n^* formula remains the finite-n guarantee; asymptotic notation is only interpretation. This improves the restricted cost threshold of (5.6), without establishing coverage of all actual codes.

## 6. What kappa is, and why raw kappa cannot be uniformly small

For a fixed cut C1:C2, define the separable domination number

    kappa_sep(omega)=inf{kappa: omega<=kappa sigma,
                       sigma normalized separable on C1:C2}.  (6.1)

It is one plus generalized robustness of entanglement. This definition involves an explicit finite-dimensional cone, not a capacity or a coding optimization. A finite decomposition plus a PSD domination check is a certificate. Computing the optimum can be hard.

For a pure Schmidt state |psi>=sum_i s_i |i,i>, s_i>=0, sum s_i^2=1, one has the standard exact formula

    kappa_sep(psi)=(sum_i s_i)^2.                       (6.2)

A self-contained proof is included. Put L=sum_i s_i, and average the product pure states

    |a_theta>=L^(-1/2) sum_i sqrt(s_i)e^(i theta_i)|i>,
    |b_theta>=L^(-1/2) sum_i sqrt(s_i)e^(-i theta_i)|i>

over independent uniform phases. Their separable mixture sigma equals

    L^(-2)[|psi><psi|+sum_(i!=j)s_i s_j |i,j><i,j|],

so L^2 sigma>=psi. Conversely the positive witness |v><v|, |v>=sum_i |i,i>, has expectation at most one on every product density operator, by Cauchy-Schwarz. Its expectation on psi is L^2. This proves the matching lower bound.

### Actual-channel spectator obstruction, invariant under reference gauges

Let n=m+q, with m,q even. Product singlets give a physical inclusion A_m tensor A_q -> A_n. Let Q_1,Q_2 be any flat active input codes on A_m, of ranks D_1,D_2. Choose an r-dimensional subspace in A_q, and let |Phi_r> be maximally entangled across its two copies. The allowed joint flat code is

    P=(Q_1 tensor Q_2) tensor |Phi_r><Phi_r|,
    rank P=D_1D_2.                                    (6.3)

The physical memoryless channel factorizes across active and spectator sites. The spectator input is PURE and has no reference system; every channel has t(pure input)=0. Thus

    t_(K_n^2)(pi_P)
      =t_(K_m)(pi_Q1)+t_(K_m)(pi_Q2).                  (6.4)

Replacing the entangled spectator by a product of pure local singlets leaves both terms unchanged. Consequently local n-site comparison inputs already attain the right side in (6.4), with no error.

Nevertheless every purification of pi_P factors |Phi_r> on the spectator, independently of the reference basis and its factorization R=R1R2. Across

    (R1 A_n^(1)) : (R2 A_n^(2)),

its largest squared Schmidt coefficient is at most 1/r. The maximal overlap with any separable state is therefore <=1/r. The positive witness W=r|xi><xi| satisfies Tr W sigma_sep<=1. If xi_tilde is within trace distance epsilon of xi, then

    Tr W xi_tilde>=r(1-epsilon),

so

    BOX: kappa_sep(xi_tilde)>=r(1-epsilon).             (6.5)

Take r=dim A_q=Cat_(q/2), with q a fixed fraction of n. Then kappa is exponential in n even at constant smoothing, while (6.4) is exactly compared by local flat codes. Arbitrarily high-rank examples follow by taking high-rank active Q_i. No verified positive-rate seed is needed for this method obstruction. If positivity of the score is additionally required, a positive active seed is an additional assumption; it is not supplied here.

Therefore the universal statement "all relevant code purifications have polynomial separable domination after a reference change" is false as a raw all-code normal form. A successful theorem must permit score-preserving replacement of inputs or removal of code-independent pure entangled factors. This is consistent with the original problem, which permits arbitrary local reoptimization.

### Exact pure-spectator stripping

More generally, suppose an input factors into an active state (possibly mixed) and a pure state on a physically disjoint collection of singlet blocks, with an arbitrary entanglement pattern across the two channel halves. Its t score is the active t score. Replacing the pure factor by any product of normalized pure local singlets gives exactly the same t. This is a proved actual-channel normalization for this factorized class, not a theorem that every code has such a physical factorization.

### Stronger actual OUTPUT obstruction, independently proved by Agent D

The full proof and strict physical Pauli certificate are in `research_round9/adversarial/ACTUAL_RECEIVER_ENTANGLEMENT_OBSTRUCTION.md` and `certify_receiver_entanglement_obstruction.py`. They do not assume positive quantum capacity. For a logical EPR pair encoded in each complete four-spin singlet space, let theta be its actual noisy two-half receiver output. The local spin-zero filter has input-independent success

    p0=22285/50625>2/5,

and conditional logical Pauli weights

    w=(21029,580,96,580)/22285.

Conditioned on both flags, the receiver Bell-diagonal state has weights w*w and target probability at least w0^2>7/8. The entropy inequality H(w*w)<3/4 gives its coherent information >1/4. For any separable comparison sigma_AB, sigma_AB<=I_A tensor sigma_B and log operator monotonicity imply D2(rho||sigma)>=I_c(rho). Apply local flag data processing, the classical-quantum relative-entropy chain rule, and discard all nongood pairs separately in each branch. This proves for every integer k>=1

    inf_(sigma separable) D2(theta^tensor k||sigma)
    >k p0^2/4>k/25.                                   (6.6)

Pad arbitrary active product flat codes by k PURE copies of this encoded logical EPR pair. Their input t remains exactly additive and they have exact local pure-padding comparison codes. Yet tracing away the reference and the active output coordinates in any legal product-output comparator leaves a separable spectator comparison, so the raw C2 cost is >k/25 for every reference factorization. If m=4k active sites per half, n=8k and this is >n/200. Thus the full receiver-output relative entropy is not a universally sublinear normal form, even after changing reference bases.

The local flag operations in this argument are ONLY an auxiliary certificate of relative-entropy distance across receiver halves. They do not establish a one-way capacity lower bound or authorize environmental operations. Conditional positive-score examples become an existence corollary once the root's new positive-capacity certificate and the inherited singlet regularization identity are accepted; the example does not provide an explicit positive flat projector.

This obstruction is precisely why the decoder-aware version (3.10), explicit pure-factor stripping, or another proved input/decoder reoptimization is necessary before asking for a universal cost theorem. C1/C2 remain valid sufficient class theorems.

## 7. A separate class with a direct entropic comparison

The following elementary result is useful for comparison and must not be oversold as an actual-noise special theorem. Let

    tau=sum_x p_x alpha_x tensor beta_x.

For any channel K, define chi_A=S(tau)-sum_xp_x S(alpha_x tensor beta_x), and define chi_B,chi_E for the corresponding output ensemble and complementary output ensemble. The entropy identity gives exactly

    t_(K1 tensor K2)(tau)
      =sum_x p_x[t_K1(alpha_x)+t_K2(beta_x)]
        +2chi_B-2chi_E-chi_A.                          (7.1)

Data processing gives chi_B<=chi_A and chi_E>=0, so

    t_joint(tau)<=sum_xp_x[t_1(alpha_x)+t_2(beta_x)]+H(p).  (7.2)

If alpha_x,beta_x are local flat codes, each local score<=b_n. In particular, if P is an orthogonal direct sum of r product flat subspaces, then

    t_joint(pi_P)<=2b_n+H(p)<=2b_n+log r.               (7.3)

Here p_x is the relative rank of each summand. This handles arbitrary-rank classically correlated product-code unions when their label entropy has a summable scale. A spectral decomposition into arbitrary entangled pure vectors does not meet the product-flat hypothesis, so (7.3) cannot be applied to all P.

If tau is within trace distance epsilon of such a state, the unconditional finite-dimensional entropy continuity estimate gives a stable extension. In the actual n+n singlet problem, input dimension<=2^(2n), output dimension=2^(2n), and complementary dimension<=4^(2n)=2^(4n). Therefore, using |S(rho)-S(sigma)|<=epsilon log d+h2(epsilon) separately,

    |t_joint(tau)-t_joint(sigma)|
      <=14 epsilon n+5 h2(epsilon).                   (7.4)

The constants are deliberately loose but valid (input coefficient 1, receiver coefficient 2, environment coefficient 2). Thus approximate product-code unions with small label entropy and small trace error have an explicit comparison bound. No assumption that arbitrary high-rank codes have this form is made.

## 8. What remains and how this changes the target

The exact decoder multiplicativity and extraction theorem prove that once a success-preserving low-cost product-input replacement exists, receiver decoder nonlocality need not be controlled separately. This is narrower and more operational than assuming an arbitrary relative-entropy spectral test is an implementable decoder.

The actual missing question is now concrete:

    Can every positive-score actual joint flat code be replaced, with an
    effectively summable score loss, by a code whose reference-active
    input admits (3.1) at a cost u(n) covered by (5.5)?

There is NO proof of that statement here. Equations (6.3)-(6.5) explain why a proof based solely on the raw purification is too strong. Successful actual Pauli/singlet geometry must control the reference-active degrees of freedom after harmless entanglement is removed or reoptimized.

The obtained class can be combined with another class proved by an entropy lower bound. It is not legitimate to omit or assume control over the remaining class. A finite-n numerical violation of a chosen normal form is a method counterexample unless one also certifies a joint lower bound against the true local optimum upper bound.

## 9. Primary literature, hypotheses, and status

Records and primary full text checked on 2026-10-19. None of the listed arXiv records carries a withdrawal notice in the checked versions. This is a version/status observation, not a proof-validity endorsement.

- R. Koenig, R. Renner, C. Schaffner, *The operational meaning of min- and max-entropy*, IEEE TIT55(9) (2009), arXiv:0807.1338v2 (2015 correction of typos/fidelity convention). Theorem 2, equation (32), page 9, gives the exact decoder-overlap/min-entropy relation. Sections 2-3 above are independently derived in the squared-overlap normalization. https://arxiv.org/abs/0807.1338 ; https://arxiv.org/pdf/0807.1338
- M. Steiner, *Generalized robustness of entanglement*, PRA67,054305 (2003), arXiv:quant-ph/0304009v2. Theorem 3 proves the pure-state generalized robustness formula coincides with Vidal-Tarrach robustness. Section 6 above supplies a self-contained phase-average and witness proof. https://arxiv.org/abs/quant-ph/0304009
- G. Vidal, R. Tarrach, *Robustness of entanglement*, PRA59,141 (1999), arXiv:quant-ph/9806094. Primary origin of the pure-state robustness calculation. https://arxiv.org/abs/quant-ph/9806094
- R. Jain, P. Sen, J. Radhakrishnan, *Optimal Direct Sum and Privacy Trade-off Results for Quantum and Classical Communication Complexity*, arXiv:0807.1267. Theorem 1 explicitly concerns one-way ENTANGLEMENT-ASSISTED communication; its pre-shared resource cannot be imported free into unassisted generation. https://arxiv.org/abs/0807.1267 ; https://arxiv.org/pdf/0807.1267
- A. Anshu, V. K. Devabathini, R. Jain, *Quantum message compression with applications*, PRL119,120506 (2017), arXiv:1410.3031v4. Convex split/state redistribution protocols are explicitly entanglement assisted. They motivate examining ordered domination but do not supply the missing actual-input replacement. https://arxiv.org/abs/1410.3031
- S. Beigi, M. Tomamichel, *Strong Converses for Quantum Channel Capacities from Blowing-Up Lemmata*, arXiv:2609.11771v2, revised 2026-09-30. Checked current record remains v2. The one-shot image-projector method is inherited through the audited Round 8 singlet adaptation, not an effective regularization modulus from the paper's strong converse statement. https://arxiv.org/abs/2609.11771
- A. Agarwal et al., *Enhanced quantum capacity thresholds from symmetry*, arXiv:2605.09138v2. Its symmetric-subspace degeneracy mechanism is constructive lower-bound evidence, not a proof of an all-code singlet converse or a verified positive seed at the precise present noise. https://arxiv.org/abs/2605.09138

Independent mathematical cross-review by Round 9 Agent D checked Section 2 dual normalization and product dual feasibility, Section 3 pure-component replacement, and the spectator witness argument. This is internal cross-review, not external peer review or proof-assistant verification.
