# Round 9 D: positive-seed and noise-entropy-slope independent audit

Date: 19 October 2026. Status: **PASS**, within the explicit primary-source and inherited-capacity dependencies below. This is internal independent mathematical review and exact arithmetic replay, not a proof-assistant or external peer review.

## 1. Positive Gaussian coherent-information certificate

Audited files: `../seed/certify_seed.py`, `../seed/exact_seed.json`, `../seed/seed_certificate.json`, and `../seed/POSITIVE_SEED_PROOF_CN.md`. The exact input and original certificate were copied to `independent_seed/` before replay, so the source branch was not overwritten.

The source is an explicit pure reference/input vector

\[
|\Psi\rangle_{RA}=Z^{-1/2}\sum_{m=0}^{90}a_m|m\bmod3\rangle_R|m\rangle_A,
\quad a_m=0\ (m\equiv2\bmod3),\quad Z=\sum_m a_m^2.
\]

The two nonzero congruence sectors give a rank-two input. The stored exact amplitudes satisfy the required support condition and

\[
Z=1329227995784915781030361928808234741>0.
\]

The exact channel is

\[
\mathcal G=\mathcal A_{13/11}\circ\mathcal L_{121/195},
\]

whose attenuation transmissivity is 11/15, matching total Pauli error 1/5 under the primary paper's correspondence.

### 1.1 Channel coefficients and the tail flag

The pure-loss map sends |m><m+d| to |r><r+d|, 0<=r<=m, with squared coefficient

\[
\binom mr\binom{m+d}{r+d}
\frac{74^{2(m-r)}121^{2r+d}}{195^{2m+d}}.
\]

The amplifier sends |m><m+d| to |r><r+d|, r>=m, with squared coefficient

\[
\binom rm\binom{r+d}{m+d}
\frac{2^{2(r-m)}11^{2m+d+2}}{13^{2r+d+2}}.
\]

These follow directly from the standard Fock Kraus coefficients; both exponents and both denominators were checked independently. The script encloses every square root and every signed amplitude product using directed integer arithmetic. It includes all paths contributing below output cutoff 140.

The operation that keeps levels 0 through 140 and maps the remainder to an orthogonal flag is CPTP. Phase covariance preserves the Fock-number difference. The reference offdiagonal sector has nonzero difference modulo 3, so its diagonal output matrix elements vanish. Therefore the reference state in the tail flag is exactly diagonal, with entries equal to input reference probabilities minus their retained output traces. The script's two tail entropies in RB and single summed tail entropy in B are correct.

The three B blocks are indexed by r mod3; the three RB blocks by (r-j) mod3. There are no missing cross-block entries.

### 1.2 Candidate eigenbases are verified, not trusted

At scale S=2^180, the exact rounded candidate Q has denominator 2^60, as does its candidate diagonal Lambda. Thus Q Lambda Q^T has denominator exactly S. The integer Frobenius residual encloses the difference from every matrix in the entrywise interval.

Let theta bound ||Q^TQ-I||_F<1/2, let rho bound ||A-Q Lambda Q^T||_F, and let L=||Lambda||. If U is the orthogonal polar factor, then

\[
\|Q-U\|\le\theta,\quad \|Q\|\le\sqrt{1+\theta},
\]

\[
\|A-U\Lambda U^T\|\le\rho+(1+\sqrt{1+\theta})\theta L
\le\rho+3\theta L.
\]

Every term in the script's scaled error has the same denominator S. Weyl therefore supplies a valid interval for every eigenvalue. No assumed LAPACK precision enters the proof.

The atanh expansion for logarithms uses a rigorous positive remainder and directed products. The zero-eigenvalue branches use exact entropy continuity, not an arbitrary logarithm cutoff. The finite matrices are known PSD with trace at most one because they are blocks of a CPTP output; clipping their eigenvalue intervals to [0,1] is therefore legal.

### 1.3 Replayed exact conclusion and its scope

The independent replay reproduced

\[
I_c(\rho,\mathcal T_{140}\circ\mathcal G)
\in[52771105661749919951996835864411288285796127548,
53282501706351855358254627818504820959536742879]/2^{180}.
\]

In particular the lower endpoint exceeds 17*2^-29. The displayed interval is for the **output-truncated** channel. For the full Gaussian channel the certified conclusion is only

\[
I_c(\rho,\mathcal G)>17\,2^{-29}=2^{-25}+2^{-29}.
\]

Its full-channel upper coherent information is not certified by the truncated upper endpoint.

## 2. Finite-qubit transfer at M=2^192

Primary source independently read and page 22 visually inspected: Ahmed et al., arXiv:2609.39747v2, Supplemental Theorem IV.2, equations IV.25, IV.32, IV.43, IV.48, and Theorem IV.6. The source PDF is `literature/2609_39747v2.pdf`.

Put eta=11/15, K=90, M=2^192. All occurrences of natural or base-two logarithms in the scalar convergence bounds are bounded above by log2 M=192<256.

### 2.1 Every sufficiently-large hypothesis is explicit

The primary typical-sector half-width obeys

\[
\delta=\sqrt{2\log M/M}<2^{-91}.
\]

Thus delta<min{eta,1-eta,1/2} and K delta<2^-84<1/2. Uniformly over every typical allowed spin N,

\[
\frac{3\eta-1}{2}<\frac NM<\frac{1+\eta}{2},\qquad N>M/2=2^{191}.
\]

The primary Theorem-5 threshold satisfies

\[
\frac{16}{(1-\eta)^2}\log\frac{16}{(1-\eta)^2}<2^{11}<M.
\]

Equation IV.25 uses

\[
N_0=\frac83\left(\frac{1+\eta}{\eta}\right)^2
\log\frac{2+2\eta}{\eta}<72<128,
\quad
\frac{1+\eta}{\eta}K<3\cdot128<512<N.
\]

These ensure K<=s in the typical cloning sum. The loss lemma also requires K<=M-s. Since s<=N and N<(1+eta)M/2,

\[
M-s\ge M-N>\frac{1-\eta}{2}M>M/8>K.
\]

The binomial concentration lemma's secondary window has delta_N=sqrt(log N/N)<=1 and delta_N N>(1-eta)/(1+eta), because N>2^191. Thus its shifted Hoeffding interval is nonempty. All conditions hold uniformly in N, not only along a chosen fixed-ratio subsequence.

### 2.2 Scalar bounds, independently checked

Use eta>1/2, 3eta-1>1, 1-eta>1/4, 1+eta<2, K+2<128, and c=exp(8/13)<3. In IV.32 the first cloning radicand term is below 2^17/M=2^-175. The coefficient of the second term is below 2^12, and its bracket is below

\[
\sqrt{512/M}+2/M<2^{-91}.
\]

Therefore the entire cloning radicand is below 2^-78 and the outer factor 2 yields cloning error below 2^-38. The loss radicand is below

\[
2^{15}/M^2+2^{18}/M<2^{-173},
\]

so its error is below 2^-85. The remaining IV.32 tail is below 2^7/M=2^-185. Thus epsilon_M,K<2^-37. Equation IV.43 gives

\[
\varepsilon^{\rm att}_{M,K}
\le4\sqrt K(2\log M/M)^{1/4}<2^{-39}.
\]

Define f(x)=2x log2(91)+(1+x)h2(x/(1+x)), which is increasing. For x<=2^-37,

\[
f(x)\le(14+3+37)2^{-37}<2^{-31}.
\]

This uses (1+x)log2(1+x)<3x and monotonicity of -x log2 x in this interval. The two continuity costs plus the IV.48 atypical cost are therefore below 2^-30+2^-185<2^-29. The primary statements use full trace/diamond norm as a continuity parameter; that is conservative relative to half trace distance and causes no missing factor of two.

The exact finite-qubit Dicke embedding of this input consequently satisfies

\[
\boxed{I_c(\rho_M,\mathcal N^{\otimes M})>2^{-25},\quad
M=2^{192},\quad Q(\mathcal N)>2^{-217}.}
\]

This is a constructive positivity certificate, not a useful numerical rate and not a new threshold record. Under the inherited identity Q(N)=lim b_n/n, it proves unconditional existence of some positive actual flat singlet seed. It does not supply an explicit positive flat singlet projector or positive t for this rank-two input.

## 3. All-input Pauli-convolution entropy slope

The following is root's proposed extension, independently checked here. No counterexample was found because the underlying conditional-entropy proof is valid for every finite-dimensional input and reference.

Let G be a finite group represented projectively by unitaries U_x. For a state sigma and a probability vector q define

\[
Y_q=\sum_xq_xU_x\sigma U_x^\dagger,\qquad
\Theta(q)=\sum_xq_x|x\rangle\langle x|\otimes U_x\sigma U_x^\dagger.
\]

For q_2=r*q_1, Theta(q2) is a convex mixture of translated copies of Theta(q1). A group translation acts on X by a permutation and on Y by a unitary; projective phases disappear in conjugation. Thus every copy has the same H(X|Y). Conditional entropy concavity gives

\[
H(X|Y)_{\Theta(q_2)}\ge H(X|Y)_{\Theta(q_1)}.
\]

Since H(XY)=H(q)+S(sigma),

\[
\boxed{0\le S(Y_{q_2})-S(Y_{q_1})\le H(q_2)-H(q_1).}
\tag{A1}
\]

The lower bound follows independently because Y_q2 is a random-unitary postprocessing of Y_q1. Arbitrary passive reference systems can be included by replacing every U_x with I_R tensor U_x.

For the qubit depolarizing family with 0<=p1<=p2<=3/4, product Pauli distributions satisfy this convolution ordering (when p1=3/4 the two endpoints coincide). Write

\[
h_4(p)=h_2(p)+p\log_2 3,
\quad\delta_p=S(\rho)+S(RB_p)-S(B_p).
\]

Equation (A1) on RB and the nonnegative entropy gain on B imply

\[
\boxed{0\le\delta_{p_2}-\delta_{p_1}
\le n[h_4(p_2)-h_4(p_1)].}
\tag{A2}
\]

The first inequality uses coherent-information data processing under channel degradation, not an invalid difference of two entropy inequalities.

## 4. Combining the slope with a genuine complementary-output depolarizer

Primary source: Mandal–Gokduman–Pfister, *Area Theorems for Quantum Error Correction*, arXiv:2610.22710v1, https://arxiv.org/html/2610.22710v1, Lemma 21. With its Bell-basis dilation of the complement, tracing one environment qubit gives exactly another depolarizer with

\[
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.
\]

The Pauli phases cancel in the channel coefficients; the identity holds on all input operators and hence with arbitrary entangled references. No stabilizer hypothesis is used in this lemma. For a pure total RBE state, coherent information to E is minus coherent information to B. Data processing after discarding part of E therefore implies, for every input,

\[
I_c(\rho,N_{f(p)}^{\otimes n})\le-I_c(\rho,N_p^{\otimes n}),
\qquad\delta_p+\delta_{f(p)}\ge2S(\rho).
\tag{A3}
\]

For p<=1/4 one has f(p)>=p. Combining (A2) and (A3) gives, with Delta_h=h4(f(p))-h4(p),

\[
\boxed{\delta_p\ge S(\rho)-\frac n2\Delta_h,\qquad
t_p(\rho)\le\min\{S(\rho),n\Delta_h-S(\rho)\},
\quad I_c(\rho,N_p^{\otimes n})\le\frac n2\Delta_h.}
\tag{A4}
\]

This extends the primary paper's scalar slope/folding converse route from stabilizer inputs to arbitrary inputs. It is not a new best numerical quantum-capacity bound: the primary Remark 24 already warns that its stabilizer bound is weaker than the best known upper bounds. At p=1/5 it gives approximately 0.16394642. It gives neither a sublinear optimized two-block deficit nor H. In particular subtracting twice a local **upper** bound from a joint upper bound would be an invalid way to infer such a deficit.
