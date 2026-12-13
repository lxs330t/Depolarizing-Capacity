# Independent entropy and complementary-clone audit

This audit was derived independently of the entropy branch's proposed proof and then compared against it. Status: the finite-dimensional all-input entropy-slope theorem, Bell complementary marginal, folded bound, exact slack decomposition, and the stated super/subadditivity signs are valid. These are mathematical proof checks, not a formal verification or an external priority determination. No claim about a record capacity upper bound is made.

## 1. Generic projective group proof; no commuting-state hypothesis

Let G be a finite group, and let U_g U_h = omega(g,h) U_(gh) be a projective unitary representation, with |omega|=1. A passive reference can be included by replacing U_g by I_R tensor U_g. Fix any density matrix sigma, possibly mixed. For a distribution q define

  rho_q = sum_g q_g U_g sigma U_g^dagger,
  Omega_q = sum_g q_g |g><g| tensor U_g sigma U_g^dagger.

Every conditional state has entropy S(sigma), so

  C(q) := S(G|RB)_(Omega_q) = H(q)+S(sigma)-S(rho_q).

This formula is the cq block-entropy formula, valid when the conditional states fail to commute. Conditional entropy is concave. Under the left translate (L_z q)_g=q_(z^{-1}g), Omega_(L_z q) is obtained from Omega_q by a permutation of the classical label and conjugation by U_z on the quantum output. Projective phases cancel. Hence C(L_z q)=C(q).

For convolution r*q=sum_z r_z L_z q, concavity gives

  C(r*q)>=sum_z r_z C(L_z q)=C(q).

Consequently

  S(rho_(r*q))-S(rho_q)<=H(r*q)-H(q).                 (A1)

Moreover rho_(r*q)=sum_z r_z U_z rho_q U_z^dagger, whence the left side is nonnegative by entropy concavity. This last inequality is not needed to justify the upper bound. It also confirms that no dephasing of the physical environment was used.

## 2. Depolarizing and genuine environment leakage

Use total Pauli-error probability p, so N_p=(1-p)id+(p/3)(Ad_X+Ad_Y+Ad_Z), h4(p)=h2(p)+p log_2 3, eta_p=1-4p/3. For 0<=p<=q<=3/4 and p<3/4, N_q=N_r N_p with r=(q-p)/(1-4p/3), and its L-site Pauli distribution is the group convolution of the two product distributions.

Take a pure reference/input state |psi>_(RA^L), and let E_p be the genuine coherent complementary output. Then S(E_p)=S(RB_p). Apply (A1):

  S(E_q)-S(E_p)<=L[h4(q)-h4(p)].

For S=S(A^L), delta_p=I(R:E_p)=S+S(E_p)-S(B_p). Thus

  0<=delta_q-delta_p
    <=L[h4(q)-h4(p)]-[S(B_q)-S(B_p)]
    <=L[h4(q)-h4(p)].                                (A2)

The lower bound follows from I(R:B_q)<=I(R:B_p), since delta_p=2S-I(R:B_p). Bob entropy production is nonnegative because the extra channel is random unitary. Arbitrary code subspaces and arbitrary ranks are admitted. At q=3/4, continuity supplies the endpoint.

## 3. Complementary Bell identification

Choose Kraus K_a=sqrt(q_a) sigma_a with sigma_0=I and q=(1-p,p/3,p/3,p/3). The complementary matrix is

  (N_p^c(rho))_(a,b)=sqrt(q_a q_b) Tr(sigma_b sigma_a rho).

Identify the environment basis |a> with |e_a>=(sigma_a tensor I)|Phi_2> in C tensor D. Partial tracing D yields

  Tr_D |e_a><e_b| = sigma_a sigma_b/2.

For rho=(I+v dot sigma)/2, the identity/triplet off-diagonal terms contribute 2 sqrt(p(1-p)/3) to the Bloch contraction, while distinct triplet terms contribute +2p/3. The positive sign follows from

  Tr(sigma_b sigma_a rho)=-i epsilon_(abk) v_k,
  sigma_a sigma_b=+i epsilon_(abk) sigma_k.

Therefore the C marginal equals N_(f(p))(rho), where

  f(p)=[3-2p-2 sqrt(3p(1-p))]/4.                      (A3)

This is an equality of linear channels, and therefore remains true on entangled reference inputs and under tensor products. For 0<=p<=1/4, p<=f(p)<=3/4. The construction is the standard asymmetric Pauli-cloning mechanism; no originality claim is attached to (A3). Primary attribution anchors: Cerf, arXiv:quant-ph/9805024; arXiv:quant-ph/9803058; Phys. Rev. Lett. 84, 4497 (2000), DOI 10.1103/PhysRevLett.84.4497.

## 4. Exact three-slack decomposition

Let f=f(p), 0<=p<=1/4, Delta h=h4(f)-h4(p). Use independent product complementary channels at both noise levels. Define

  Delta B=S(B_f)-S(B_p)>=0,
  C_p=L h4(p)-S(E_p),
  kappa=C_f-C_p>=0,
  mu=I(R:D^L|C^L)>=0,

where E_p has been unitarily identified with C^L D^L, and its C^L marginal is B_f. The first inequality follows from receiver postprocessing, the second from Section 1, and the third from strong subadditivity.

Exactly,

  delta_f-delta_p=L Delta h-Delta B-kappa,
  delta_p+delta_f=2S+mu.

Subtracting gives the identities

  2 delta_p=2S-L Delta h+Delta B+kappa+mu,
  I_c(p)=[L Delta h-Delta B-kappa-mu]/2,
  t_p=L Delta h-S-Delta B-kappa-mu.                  (A4)

Discarding three nonnegative terms and using delta_p>=0 gives

  t_p<=min{S,L Delta h-S},
  I_c(p)<=L Delta h/2.                               (A5)

At p=1/5, f=(13-4 sqrt(3))/20. The entropy agent supplies an independent rational numerical certificate. The proof above uses exact algebra and entropy inequalities, and does not rely on those decimals.

## 5. Tensor signs; what they do and do not imply

For a correlated two-block input, write I(B_p1:B_p2)=J_Bp, and similarly for E and f. Direct entropy subtraction shows

  Delta B_12-Delta B_1-Delta B_2=J_Bp-J_Bf>=0.         (A6)

Because N_f is a receiver postprocessing of N_p, N_p^c is an environment postprocessing of N_f^c: apply Stinespring uniqueness to the composed dilation and discard the second-stage environment. Thus

  kappa_12-kappa_1-kappa_2=J_Ef-J_Ep>=0.             (A7)

The map f is involutive on [0,3/4]. A branch-safe check sets a=sqrt(1-p), b=sqrt(p/3), so a>=b>=0. Then f=3(a-b)^2/4 and 1-f=(a+3b)^2/4. Therefore sqrt(1-f)=(a+3b)/2, sqrt(f/3)=(a-b)/2, and f(f)=3b^2=p. Consequently E_p can be postprocessed to B_f, and E_f to B_p. As

  mu=S(E_p)+S(E_f)-S(B_p)-S(B_f),

one gets

  mu_12-mu_1-mu_2
  =J_Bp+J_Bf-J_Ep-J_Ef
  =-[(J_Ep-J_Bf)+(J_Ef-J_Bp)]<=0.                  (A8)

The input entropy term is also subadditive. Substituting (A6)-(A8) into (A4) gives precisely

  t_12-t_1-t_2=I(A_1:A_2)+2J_Ep-2J_Bp.             (A9)

Therefore these signs alone do not bound the regularization deficit. They identify where positive cross-block advantage can survive; they do not compare the correlated input with reoptimized local input codes. Any future claim to H must supply that missing comparison explicitly.

## 6. Scope checks

* No stabilizer, flat-spectrum, singlet, or positive-rate assumption enters Sections 1-5.
* An arbitrary passive quantum reference is retained; no memory SDPI is subtracted from a product-state inequality.
* The cq variable in Section 1 is a proof device, not a grant of the physical coherent environment to Bob.
* The all-input entropy screen has extensive slack in general. Its existence is not an all-block sublinear bound for G_n.
* A single exact-weight shell need not have a noise semigroup; shell conclusions require the already proved transport errors.

## 7. Additional cyclic-sector and shell-Fourier audit

The companion cyclic normal form also passes. For a covariant orbit average, the exact score change is 2 chi_B-2 chi_E-chi_A, so loss is at most 3 chi_A<=3log|G|. The inherited layered flattening can stay inside the invariant algebra: every spectral cut of positive layer weight separates distinct eigenvalues and hence includes entire eigenspaces. For an Abelian group, splitting an invariant flat code into its character sectors costs at most their label entropy <=log|G|. Consequently a cyclic group C_n gives local cost 4log n+c_(d_n), and independent cycles on two halves give joint cost 8log n+c_(d_n^2). This is a valid domain restriction but does not bound the remaining sector deficit.

The exact sector character formula follows by subtracting the trace of a site permutation on weight n/2-1 from its trace on weight n/2. For a permutation with cycle type ell^(n/ell), those two traces are the corresponding coefficients of (1+x^ell)^(n/ell). Grouping the character Fourier sum by cycle length gives the stated Ramanujan-sum formula. The bound |d_(n,q)-d_n/n|<=(n-1)2^(n/2)/n is valid, so the restriction retains exponential dimensions.

The general correlated-Pauli Bell marginal is also correct. With Hermitian representatives, the phase in Tr(P_f P_e P_g) cancels the phase in P_e P_f whenever f=e+g. Thus its Pauli eigenvalues are theta_g=sum_e sqrt(q_e q_(e+g)), and its probability vector is the squared normalized symplectic Fourier transform of sqrt(q). The exact-weight dual has Krawtchouk weights

  q'_t=K_k^(4)(|t|)^2/[4^L binom(L,k)3^k].

The weight-one and weight-two autocorrelations are respectively

  theta_1=2k/(3L),
  theta_2=(4/9)k(k-1)/(L(L-1))+(2/3)k(L-k)/(L(L-1)).

The first term counts two occupied sites each changing to another nonzero Pauli, while the second counts the two choices of one occupied and one empty site exchanging support. From the character formula for a nonzero-label indicator, direct covariance summation gives

  E R=3L/4-k/2,
  Var R=3L/16+3k(L-k)/8.

At k/L->1/5 the variance is (3/50)L^2+O(L), so importing canonical product-noise sqrt(L) fluctuations into this shell-dual representation would be wrong. The formula and its interpretation are not a claim that full-environment leakage transport fails.

Finally, the actual extensive mu-deficit example is valid. The canonical complement of I/2^n is the diagonal Pauli probability, while every other input has the same environment diagonal. Relative-entropy data processing therefore gives S(E_q)>=n h4(q)-(n-log d_n), which yields the stated lower bound

  mu(I_(A_n)/d_n)>=n[h4(p)+h4(f)-2]-4log(n+1).

A maximally entangled pure input across two singlet halves has joint mu=0. This disproves a universal sublinear bound on that raw mu deficit; its joint t is zero, so it does not refute the net-gain target.

The entropy branch's exact certificate was independently replayed with output redirected to this audit directory. It passed all even cyclic dimensions through n=256, direct binary-necklace checks through n=16, four exact complementary-clone Pauli-basis cases, twenty shell Fourier cases, and rational entropy intervals. The resulting JSON is `cyclic_entropy_certificate.json` here. In particular it encloses Delta h in [0.32789283877351,0.32789283877352] and the mu coefficient in [0.40573402883670,0.40573402883671]. These finite checks complement the preceding all-n proofs rather than replace them.

