# Round 10 C: general-parameter compensated entropy analysis

Date: 2026-10-19. All logarithms are base 2 unless `ln` is written. Status: all-parameter analytic results and explicit actual-channel method obstructions, not an all-code effective tight-rate converse. No positivity seed or special numerical value of p is assumed.

## 1. Model, quantities, and scope

Let

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad 0\le p\le\tfrac14,
\qquad \eta_p=1-\tfrac43p.
\]

The parameter p is total nonidentity Pauli error probability. Set

\[
h_4(p)=h_2(p)+p\log 3,
\quad f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.
\]

The genuine four-dimensional Pauli environment, identified with two qubits by the Pauli/Bell basis, contains a marginal equal to \(\mathcal N_{f(p)}\). On [0,1/4], \(f(p)\ge p\), \(f(f(p))=p\), \(f(p)\in[1/4,3/4]\). This is established asymmetric Pauli-cloning mathematics, not a new priority claim.

For an input \(\tau\) on L physical qubits purified by R, let B_q,E_q be complete receiver/environment outputs at q and define

\[
S=S(\tau),\quad
\delta_q=I(R:E_q),\quad
 t_q=2I_c(\tau,\mathcal N_q^{\otimes L})-S=S-2\delta_q.
\]

The actual singlet channel is \(K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}\), with input \(A_n=M_{n,0}\), n even, and \(d_n=\dim A_n=\mathrm{Cat}_{n/2}\). Joint inputs lie in \(A_n\otimes A_n\), not all of \(A_{2n}\).

For two actual halves set \(a_n(p)=\max_\tau t_{K_{n,p}}(\tau)\), and local reoptimization slacks \(s_i=a_n(p)-t_{K_{n,p}}(\tau_i)\ge0\). The difficult expression is

\[
\mathcal G_n(p)=\max_\tau\bigl[I(A_1:A_2)+D_M-D_A-D_J-s_1-s_2\bigr].
\]

This round proves that two tempting routes to bounding that expression fail uniformly at every positive noise parameter, using actual singlet codes. It also exhibits a class in which the missing compensation is explicit. It does not prove a sublinear bound for the full expression.

## 2. Primary-source checks before derivation

The following sources were checked directly. An abstract-only check does not import a theorem constant.

1. Li Gao and Long Zhao, *Tight Entropy Contraction of Generalized Quantum Depolarization*, arXiv:2608.19685v1, https://arxiv.org/html/2608.19685v1 . Read Sections 1 and 3, especially the complete-index hypothesis, fixed-point reference, and tensorization scope. These results retain arbitrary passive ancillas but concern a positive relative-entropy contraction functional, not the mixed-sign score t.
2. I. Bardet et al., *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146, https://arxiv.org/abs/2102.04146 . Primary abstract checked: complete MLSI and approximate tensorization. No unverified constant is used below.
3. Omar Fawzi and Renato Renner, *Quantum conditional mutual information and approximate Markov chains*, arXiv:1410.0664v3, https://arxiv.org/pdf/1410.0664 . Read Introduction and theorem statement: small conditional mutual information ensures fidelity recovery, not closeness to a product state, and recovered states need not be exact Markov chains.
4. Marius Junge, Renato Renner, David Sutter, Mark M. Wilde, Andreas Winter, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, arXiv:1509.07127v3, https://arxiv.org/pdf/1509.07127 . Read Theorem 2.1, Remark 2.2 and Petz formula (5). This is the precise nontrivial external theorem used in Section 4.
5. Mario Berta, David Sutter, Michael Walter, *Quantum Brascamp–Lieb Dualities*, arXiv:1909.02383, https://arxiv.org/pdf/1909.02383 . Primary full PDF opened. Its entropy/matrix-exponential duality is relevant to formulating a future mixed-sign inequality, but no tensorization conclusion for the present t is imported.
6. Kais Abdelkhalek et al., *Optimality of entropic uncertainty relations*, arXiv:1509.00398, https://arxiv.org/pdf/1509.00398 . Primary full PDF opened. Equality in Fourier entropic uncertainty motivates the strict-gap calculation below, but the proof uses the explicit recovery theorem, not an unquoted classification.
7. F. Brandão et al., *Quantum Conditional Mutual Information, Reconstructed States, and State Redistribution*, arXiv:1411.4921, https://arxiv.org/abs/1411.4921 . Primary abstract checked: the relative-entropy recovery statement is regularized. It is not a single-copy legal-product-preimage result.
8. Search located arXiv:2606.17729, *Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups*, and arXiv:2609.23298, *Static classical-quantum-entanglement trade-offs*. Their full text could not be retrieved in this branch; no technical theorem is used from them.
9. C. Zhu, H. Mao, K. Fang, X. Wang, *Geometric optimization for quantum communication*, arXiv:2509.15106v2, https://arxiv.org/html/2509.15106v2 . The parameter agent checked Section 4.5: its unstabilized channel-divergence amortization definition uses alternative input states and is explicitly distinguished from physical pre-existing-memory amortization. The collapse theorem does not imply the mixed-sign local-reoptimization bound here.

Scope conclusion: no checked source supplies the all-code effective local-reoptimization inequality for actual K_(n,p). The explicit use of universal recovery below instead proves a strict barrier against dropping the compensation terms.

## 3. All-parameter slope and exact three-loss identities

These are inherited Round 9 arguments audited with their parameter domains retained. They are not advertised as a new theorem merely by replacing 1/5 with p.

For a Pauli distribution q on \(G=\mathbb F_2^{2L}\), arbitrary finite reference R and state \(\sigma_{RA^L}\), let

\[
\Omega(q)=\sum_x q_x|x\rangle\langle x|\otimes U_x\sigma U_x^\dagger,
\quad C(q)=S(X|RB)_{\Omega(q)}=H(q)+S(\sigma)-S(\rho(q)).
\]

Conditional-entropy concavity and Pauli-translation invariance give \(C(r*q)\ge C(q)\). If \(0\le p_1\le p_2<3/4\), then \(\mathcal N_{p_2}=\mathcal N_r\circ\mathcal N_{p_1}\) with \(r=(p_2-p_1)/(1-4p_1/3)\), hence

\[
0\le\delta_{p_2}-\delta_{p_1}
\le L[h_4(p_2)-h_4(p_1)]-[S(B_{p_2})-S(B_{p_1})].
\tag{3.1}
\]

For p in [0,1/4], the clone yields \(\delta_p+\delta_f\ge2S\). Define

\[
A=S(B_f)-S(B_p)\ge0,
\quad J=[Lh_4(f)-S(E_f)]-[Lh_4(p)-S(E_p)]\ge0,
\]

\[
M=I(R:D|C)=\delta_p+\delta_f-2S\ge0,
\qquad E_p\simeq CD,\quad C=\mathcal N_f^{\otimes L}(\tau).
\]

Solving the sum and difference relations gives the exact equalities

\[
\boxed{t_p=L\Delta h(p)-S-A-J-M,\qquad
I_c=\tfrac12[L\Delta h(p)-A-J-M],}
\quad\Delta h(p)=h_4(f(p))-h_4(p).
\tag{3.2}
\]

For two halves and full actual outputs, write \(I_{B_q}=I(B_{q,1}:B_{q,2})\), similarly E. Then

\[
D_A=A_{12}-A_1-A_2=I_{B_p}-I_{B_f}\ge0,
\]

\[
D_J=J_{12}-J_1-J_2=I_{E_f}-I_{E_p}\ge0,
\]

\[
D_M=M_1+M_2-M_{12}=I_{E_p}+I_{E_f}-I_{B_p}-I_{B_f}\ge0.
\tag{3.3}
\]

The signs follow from genuine channel postprocessings: N_f is a degradation of N_p; E_p is a degradation of E_f; E_p contains the f clone and E_f contains the p clone. Consequently

\[
\boxed{t_{12}-2a_n(p)
=I(A_1:A_2)+D_M-D_A-D_J-s_1-s_2.}
\tag{3.4}
\]

All four nonnegative defects are needed. Bounding individual terms by dimensions gives extensive errors and does not close (3.4).

The coarse all-input screen is

\[
t_p(\tau)\le\min\{S(\tau),L\Delta h(p)-S(\tau)-A\}.
\tag{3.5}
\]

For a flat two-half code of rank D, any witness exceeding \(2b_n(p)+h\) must satisfy

\[
2b_n(p)+h<\log D<2n\Delta h(p)-2b_n(p)-h.
\tag{3.6}
\]

This is a genuine interval-valid statement but it need not make the window empty.

## 4. A quantitative Fourier uncertainty gap from universal recovery

This section gives an explicit positive function for every p in (0,1/4], without relying on a numerical sign test at one point.

Let \(q=(1-p,p/3,p/3,p/3)\), \(a_x=\sqrt{q_x}\), \(\rho=|a\rangle\langle a|\), and \(\sigma=\operatorname{diag}q\) on the four-dimensional Pauli-label Hilbert space. Let H be the normalized real symplectic Fourier matrix on \(\mathbb F_2^2\), so all entries have modulus 1/2 and its first column is \(u=(1,1,1,1)^T/2\). Let \(\Delta_F\) be dephasing in the Fourier basis. Then

\[
\Delta_F(\sigma)=I/4,
\quad H a=(\sqrt{1-f},\sqrt{f/3},\sqrt{f/3},\sqrt{f/3})^T,
\]

where all square roots can be chosen nonnegative on the stated p domain. Therefore

\[
x:=\Delta_F(\rho)=\frac f3 I+\left(1-\frac{4f}3\right)|u\rangle\langle u|,
\quad x\ge\frac f3 I.
\tag{4.1}
\]

Relative entropies are

\[
D(\rho\Vert\sigma)=h_4(p),
\quad D(x\Vert I/4)=2-h_4(f).
\]

Their data-processing loss is the Fourier entropic-uncertainty gap

\[
c(p):=h_4(p)+h_4(f(p))-2.
\tag{4.2}
\]

We now use the following established theorem. For a state \(\rho\), faithful \(\sigma\), and channel \(\mathcal T\), Junge–Renner–Sutter–Wilde–Winter, arXiv:1509.07127v3, Theorem 2.1 and Remark 2.2, give

\[
D(\rho\Vert\sigma)-D(\mathcal T\rho\Vert\mathcal T\sigma)
\ge-2\log F(\rho,\mathcal R_{\sigma,\mathcal T}(\mathcal T\rho)),
\tag{4.3}
\]

where \(F(\rho,\omega)=\|\sqrt\rho\sqrt\omega\|_1\) is ROOT fidelity, and \(\mathcal R\) is a probability mixture of rotated Petz maps. The theorem is invariant under converting natural logarithms to base 2.

Here \(\mathcal T=\Delta_F\), \(\mathcal T\sigma=I/4\). Every rotated Petz recovered state has the form

\[
r_t=4\sigma^{1/2-it}x\sigma^{1/2+it}.
\tag{4.4}
\]

The precise t/2 convention is immaterial: all real rotations are included. Equation (4.1) implies

\[
r_t\ge\frac{4f}3\sigma,
\qquad \operatorname{Tr}r_t
=4\operatorname{Tr}(x\sigma)
=4\operatorname{Tr}[x\Delta_F(\sigma)]=1.
\tag{4.5}
\]

Because rho is pure,

\[
\begin{aligned}
F(\rho,r_t)^2
&=\operatorname{Tr}(\rho r_t)\\
&=1-\operatorname{Tr}[(I-\rho)r_t]\\
&\le1-\frac{4f}3\operatorname{Tr}[(I-\rho)\sigma]\\
&=1-\frac{4f}3\left(1-\sum_xq_x^2\right)\\
&=1-f(p)(1-\eta_p^2)=:F_0(p).
\end{aligned}
\tag{4.6}
\]

The same upper bound holds for the probability mixture in (4.3), since the squared fidelity against a pure rho is linear. At t=0 it is attained: \(r_0=(4f/3)\sigma+(1-4f/3)\rho\). Therefore (4.3) yields

\[
\boxed{c(p)\ge-\log_2[1-f(p)(1-\eta_p^2)].}
\tag{4.7}
\]

This is strictly positive for 0<p<=1/4. For an elementary uniform lower bound, note

\[
f(p)\ge\frac14,
\quad1-\eta_p^2=\frac{8p}3\left(1-\frac{2p}3\right)\ge\frac{20p}9.
\]

Consequently

\[
\boxed{c(p)\ge-\log_2(1-5p/9)\ge\frac{5p}{9\ln2}>0.}
\tag{4.8}
\]

In particular, on ANY compact \(I=[p_-,p_+]\subset(0,1/4]\),

\[
c(p)\ge c_I:=-\log_2(1-5p_-/9)>0.
\tag{4.9}
\]

These are computable elementary functions of interval endpoints. No unknown capacity, positivity threshold, or p=1/5 certificate enters the proof. The use of a known recovery theorem and Fourier uncertainty is explicit; no publication-priority claim is made for this elementary specialization.

## 5. Uniform actual-singlet no-go for controlling D_M alone

Let \(\pi_n=I_{A_n}/d_n\), with its physical embedding understood. The relative entropy to the full maximally mixed physical input is

\[
D(\pi_n\Vert I/2^n)=n-\log d_n=:r_n.
\]

The genuine complementary channel maps the full maximally mixed state to \(q_q^{\otimes n}\). Every environment diagonal is the same error probability independently of the input, so

\[
D(E_q(\pi_n)\Vert q_q^{\otimes n})
=nh_4(q)-S(E_q(\pi_n))\le r_n.
\tag{5.1}
\]

Also S(B_q)<=n. Hence

\[
I_c(\pi_n,\mathcal N_q^{\otimes n})
\le n[2-h_4(q)]-\log d_n.
\tag{5.2}
\]

The local conditional environment quantity satisfies \(M(\pi_n)=-I_{c,p}-I_{c,f}\), so

\[
M(\pi_n)\ge n c(p)-2r_n.
\tag{5.3}
\]

For even n=2m, Catalan counting gives

\[
d_n=\frac{\binom{2m}m}{m+1}
\ge\frac{2^n}{(n+1)(n/2+1)}
\ge\frac{2^n}{(n+1)^2},
\quad r_n\le2\log(n+1).
\tag{5.4}
\]

Take the actual pure maximally entangled logical-singlet input \( |\Phi_{d_n}\rangle\in A_n\otimes A_n\). Its joint reference is trivial, its score is zero, and \(M_{12}=0\), while both marginals are pi_n. Thus

\[
\boxed{
D_M\ge2n c(p)-8\log(n+1)
\ge2n c_I-8\log(n+1),\qquad p\in I.
}
\tag{5.5}
\]

This is a strict actual-channel obstruction to every proposed all-input bound \(D_M\le o(n)\) uniformly on I, for every compact positive-noise interval. It does not refute the desired compensated inequality: t_joint=0 and a_n>=0. It proves that a compensation argument must retain s_1+s_2 and/or the other defects; it cannot bound the sharing defect in isolation. No positive capacity assumption is needed, including when I crosses an unknown positivity threshold.

## 6. Actual high-rank codes with extensive correlations and negligible entropy-production defects

This second construction shows why a strict block mutual-information contraction coefficient, or a bound D_A+D_J>=kappa I_A with fixed kappa>0, cannot supply the converse either.

### 6.1 Four-spin legal alphabet and a uniform physical measurement

Use the orthogonal spin-zero states

\[
|0_L\rangle=|s\rangle_{12}|s\rangle_{34},
\quad
|1_L\rangle=\frac{|t_+t_-\rangle-|t_0t_0\rangle+|t_-t_+\rangle}{\sqrt3},
\]

where \(s=(01-10)/\sqrt2\), \(t_+=00,t_0=(01+10)/\sqrt2,t_-=11\). The second vector has total z-spin zero, and the action of total raising cancels as \(\sqrt2|t_+t_0\rangle-\sqrt2(|t_+t_0\rangle+|t_0t_+\rangle)+\sqrt2|t_0t_+\rangle=0\); lowering cancels identically. Thus both vectors are total-spin-zero. The first has singlet first pair and the second a triplet first pair, hence they are orthogonal. Measuring whether the first physical pair is a singlet uses \(\Pi_s=(I-\sum_a\sigma_a\otimes\sigma_a)/4\). After actual noise q, the success probabilities are

\[
u_0(q)=\frac{1+3\eta_q^2}4,
\quad u_1(q)=\frac{1-\eta_q^2}4,
\quad u_0-u_1=\eta_q^2.
\tag{6.1}
\]

Fix any compact I=[p_-,p_+] subset (0,1/4]. Both q=p and q=f(p) have contractions bounded below by

\[
\eta_*:=\min\{\eta_{p_+},\eta_{f(p_-)}\}>0.
\tag{6.2}
\]

An entirely elementary choice is

\[
\eta_{f(p)}=2\sqrt{p(1-p)/3}+2p/3\ge\sqrt p,\quad
\eta_p\ge2/3,\qquad
m_I=\left\lceil\frac8{p_-^2}\right\rceil.
\tag{6.2a}
\]

Indeed p<=1/4 implies 1-p>=3/4 and sqrt(p_-)<=1/2, so \(m_I\eta_*^4\ge8\). Repeat a logical bit m_I times in physically disjoint four-spin blocks, and threshold the empirical singlet-measurement mean halfway between u_0(q),u_1(q). Hoeffding's inequality gives, for either bit,

\[
\Pr(\text{inner error})\le\exp[-m_I\eta_q^4/2]
\le e^{-4}<1/16.
\tag{6.3}
\]

This uses the appropriate known q-dependent measurement threshold; m_I is uniform on I. For completeness, the Hoeffding constant follows by noting that the second derivative of the log moment-generating function of a tilted Bernoulli variable is a variance at most 1/4. Integrating twice gives \(\log\mathbb E e^{t(X-\mathbb EX)}\le t^2/8\). Independence and optimizing the exponential Markov bound give \(\Pr(\overline X-\mathbb E\overline X\ge a)\le e^{-2ma^2}\), and the same lower-tail bound. Here \(a=\eta_q^2/2\).

### 6.2 Outer code and actual flat singlet projector

Let g>=128 be divisible by 4. A greedy Gilbert binary code \(\mathcal C_g\subseteq\{0,1\}^g\) with minimum distance at least g/4 has

\[
D:=|\mathcal C_g|\ge
\frac{2^g}{\sum_{j=0}^{g/4-1}\binom gj}
\ge2^{g[1-h_2(1/4)]}.
\tag{6.4}
\]

The last inequality follows directly by taking t=1/3: for j<=g/4, \(t^j\ge t^{g/4}\), hence \(\sum_{j\le g/4}\binom gj\le t^{-g/4}(1+t)^g=2^{g h_2(1/4)}\). The greedy construction removes at most the displayed ball volume each time and exhausts all binary words, proving the first inequality. This is an elementary counting bound, not an optimal-code claim. Repeating each outer bit m_I times gives orthogonal pure singlet codewords \( |\psi_x\rangle\in A_n\), \(n=4m_Ig\). Define the actual joint projector

\[
P=\sum_{x\in\mathcal C_g}
|\psi_x\rangle\langle\psi_x|\otimes
|\psi_x\rangle\langle\psi_x|,
\quad\operatorname{rank}P=D.
\tag{6.5}
\]

Thus pi_P is a legitimate high-rank flat code on the declared input space, with

\[
I(A_1:A_2)_{\pi_P}=\log D
\ge\frac{1-h_2(1/4)}{4m_I}n.
\tag{6.6}
\]

Conditional on x, inner errors on different bits are independent and each has probability at most 1/16. Nearest-codeword decoding succeeds whenever fewer than g/8 inner errors occur. Hoeffding again gives

\[
\Pr(\text{message error})\le\delta_g:=e^{-g/128}.
\tag{6.7}
\]

Receiver outputs at p and f(p) both admit this decoder. The true environments at p and f(p) do as well, since they contain the respective opposite clones.

### 6.3 Holevo bookkeeping and the exact source of compensation

Define

\[
e_g=h_2(\delta_g)+g\delta_g
\le\left[\left(1+\frac1{128\ln2}\right)g+\frac1{\ln2}\right]e^{-g/128}.
\tag{6.8}
\]

Since delta_g<1/2 for g>=128 and log D<=g, Fano and data processing imply, for each one-half output Y among B_p,B_f,E_p,E_f,

\[
\log D-e_g\le\chi(X:Y)\le\log D.
\tag{6.9}
\]

The same holds for the corresponding two-half output Y_1Y_2, because one half already decodes X. Conditional outputs are products across halves, so

\[
I(Y_1:Y_2)=2\chi(X:Y)-\chi(X:Y_1Y_2)
\in[\log D-2e_g,\log D].
\tag{6.10}
\]

The upper endpoint also follows directly from input data processing. Apply (3.3):

\[
\boxed{0\le D_A,D_J\le2e_g,\qquad0\le D_M\le4e_g.}
\tag{6.11}
\]

Meanwhile each conditional codeword is pure, so receiver and environment conditional entropies are equal. Therefore, locally and jointly,

\[
I_{c,q}=\chi(X:B_q)-\chi(X:E_q),
\qquad |I_{c,q}|\le e_g.
\tag{6.12}
\]

Input entropies are log D, giving

\[
-\log D-2e_g\le t_i,t_{12}\le-\log D+2e_g.
\tag{6.13}
\]

Since a_n(p)>=0,

\[
s_i=a_n(p)-t_i\ge a_n(p)+\log D-2e_g.
\tag{6.14}
\]

This is the compensation in a fully explicit actual high-rank class: I_A is extensive, D_A,D_J,D_M vanish exponentially in g up to a polynomial factor, and s_1+s_2 is extensive. The joint score is negative extensive, so the family is harmless for capacity. It nevertheless rules out:

- any fixed all-block contraction coefficient strictly below 1 for I(B_1:B_2)/I(A_1:A_2);
- any claim D_A+D_J>=kappa I_A-o(n) with kappa>0;
- the argument that complete single-site entropy decay alone forces block correlations to disappear;
- treating input correlation as synonymous with useful quantum rate.

The construction works uniformly on every compact I subset (0,1/4], with explicit m_I; it relies on no positive quantum rate. Common classical messages are deliberately public to both Bob and environment. This is a useful-class theorem and method barrier, not a near-optimal coverage theorem.

## 7. Why complete MLSI and recovery do not presently close the bridge

Complete entropy contraction retains a passive quantum memory in a quantity of the form

\[
D[(\mathcal P_t\otimes\mathrm{id})(\rho_{AR})\Vert(I_A/d)\otimes\rho_R].
\]

This is stronger than an unassisted contraction statement. But the reference is fixed by the conditional expectation. The target score combines input, receiver and genuine-environment entropies with opposite signs. Subtracting separately valid upper contraction bounds does not produce an inequality for that mixed-sign combination. Section 6 supplies actual high-rank codes showing why a dimension-free strict correlation coefficient cannot simply be transferred from single sites to block optimized product-marginal references.

Small M=I(R:D|C) implies approximate recovery of the discarded environment from C, by Fawzi–Renner. It does not imply a product input, small common-code complexity, or an actual legal product-channel preimage for the decoded state. Conversely, Section 5 proves that large M-sharing defects can be harmless after local reoptimization. Thus neither 'all M are small' nor 'small M implies local product structure' has been established as the required coverage theorem.

A useful future structural dichotomy would have to prove that a candidate's nonlocal correlation is either:

(a) removable by legal reference/decoder/input reoptimization at explicit sublinear score cost; or

(b) paid by D_A+D_J+s_1+s_2 relative to I_A+D_M.

At present (b) is exactly the remaining inequality, not a consequence of cited functional inequalities.

## 8. Parameter finite variation does not provide an effective n-modulus

This is an elementary logical barrier, not a statement that the following scalar family is realizable by an actual quantum channel.

Let I=[a,b] be a compact interval. Choose a nonnegative C^1 bump r supported strictly inside I with max r=1, and a positive decreasing function g whose derivative satisfies \(g'\le-2\epsilon\|r'\|_\infty\). Choose epsilon small enough that g and g+epsilon r stay in a prescribed positive bounded range. For any arbitrarily large integer N define

\[
f_n(p)=g(p)+\epsilon r(p)\mathbf1_{n\ge N},
\qquad A_n(p)=nf_n(p).
\tag{8.1}
\]

Each f_n is decreasing in p, has an explicit n-independent Lipschitz/total-variation bound, and f_n is nondecreasing in n. The latter property implies superadditivity:

\[
A_{m+n}=(m+n)f_{m+n}\ge mf_m+nf_n=A_m+A_n.
\tag{8.2}
\]

The normalized sequence converges uniformly to g+epsilon r, but at p maximizing r its error is epsilon for every n<N. Because N is arbitrary, these properties alone imply no universal effective convergence modulus. Smoothness in p and a finite variation budget do not exclude an arbitrarily delayed regularization gain. The actual-channel bridge therefore needs more than parameter continuity, monotonicity and ordinary superadditivity.

## 9. Exact remaining statement

For every compact I subset (0,1/4), the unresolved compensated converse is a capacity-independent explicit envelope e_I(n) with effective summable normalized tail such that

\[
\boxed{\forall p\in I,\ \forall\tau\in\mathcal D(A_n\otimes A_n),\quad
I_A+D_M-D_A-D_J-s_1-s_2\le e_I(n).}
\tag{9.1}
\]

Equivalent optimization/near-optimal-coverage formulations are handled by the parameter/coding branches. Sections 5 and 6 explain why the compensation must keep both the true quantum environment and reselected local inputs. No all-code bridge or final tight R_*(p) curve is proved here.
