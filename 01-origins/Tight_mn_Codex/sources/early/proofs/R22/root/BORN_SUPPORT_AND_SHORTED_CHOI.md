# R22 — rare histories, source ambiguity, and the actual shorted Choi kernel

All logarithms are base 2. This chapter gives fixed finite-dimensional
identities and boundary asymptotics, not an effective upper bound on the
actual gain tail. The finite-block remainder is not asserted uniform in
blocklength, input spectrum, or noise approaching zero.

## R22.1. Entropy at a boundary of the positive cone

Let rho be a density matrix, P its support projector, and Q=I-P. Consider a
positive analytic path

\[
 Z(q)=\rho+qD+O(q^2),\qquad \operatorname{Tr}Z(q)=1,\quad q\ge0,
 \qquad C=QDQ\succeq0.
 \tag{R22.1}
\]

For every fixed path in finite dimension, put
\[
 H(C)=-\operatorname{Tr}C\log_2 C,\qquad 0\log 0=0.
\]
The required expansion is
\[
\begin{aligned}
 S(Z(q))=S(\rho)
 &+q\,\operatorname{Tr}C\,\log_2(1/q)\\
 &+q\left\{
 H(C)-\operatorname{Tr}PDP
       \left(\log_2\rho_P+\frac{I_P}{\ln2}\right)
 \right\}+o(q).
\end{aligned}
\tag{R22.2}
\]

Here rho_P is strictly positive on P, even when rho is singular in its
ambient space. To prove the formula, separate the positive eigenvalues
from the zero eigenspace. The first-order derivatives of the initially
positive eigenvalues give the displayed P term, by differentiating
minus x log_2 x. The eigenvalues leaving zero have first derivatives the
eigenvalues c_i of QDQ. A positive c_i contributes
\[
 -[qc_i+O(q^2)]\log_2[qc_i+O(q^2)]
 =qc_i\log_2(1/q)-qc_i\log_2 c_i+o(q).
\]
If c_i=0, its contribution is O(q^2 log(1/q))=o(q). Hermitian analytic
eigenvalues may be labeled analytically within a degenerate group;
only their sums enter this argument. Alternatively, a first-order
unitary change of basis removes the P-Q off-diagonal block, after
which the same first-order eigenvalue conclusion follows. An additional
O(q^2) trace-norm perturbation changes entropy by
O(q^2 log(1/q)) at fixed dimension, so it does not change (R22.2).

This is a direct reconstruction of standard support-sensitive entropy
perturbation theory. Wu–Ma–Fullwood, arXiv:2507.16920v2, studies related
first/second entropy derivatives for coherent information. We retain the
extra negative input entropy in the present score and make no claim of a
new general perturbation theorem.

## R22.2. The first mixed-history coefficient

Let U_e,U_f be two actual physical permutation events preserving the
chosen full-singlet input domain. They need not commute. Define
\[
 M_e(q)=(1-q)\mathrm{id}+q\,\operatorname{Ad}_{U_e},
 \qquad M_f(q)=(1-q)\mathrm{id}+q\,\operatorname{Ad}_{U_f},
\]
and keep the stated order in their composition. For X=A,B,E let
\[
 \rho_X=K_X(\rho),\quad
 \sigma_{X,e}=K_X(U_e\rho U_e^\dagger),\quad
 P_X=\operatorname{supp}\rho_X,\quad Q_X=I-P_X,
\]
where K_A=id and E is the complete actual complement. Put
\[
 C_{X,e}=Q_X\sigma_{X,e}Q_X,\qquad
 C_{X,f}=Q_X\sigma_{X,f}Q_X.
 \tag{R22.3}
\]
The mixed score difference is
\[
\begin{aligned}
 \Gamma_{ef}(q;\rho)
 ={}&t(M_e(q)M_f(q)\rho)
       -t(M_e(q)\rho)-t(M_f(q)\rho)+t(\rho).
\end{aligned}
\tag{R22.4}
\]
The first derivative of the twice-averaged state is the sum of the
two single-event derivatives. Therefore all terms proportional to
q log(1/q), and all positive-support linear terms in (R22.2), cancel
in the mixed difference. Define
\[
 \Omega(C,D)=H(C)+H(D)-H(C+D).
 \tag{R22.5}
\]
Substitution in t=2S(B)-2S(E)-S(A) gives the exact boundary coefficient
\[
\boxed{
 \lim_{q\downarrow0}\frac{\Gamma_{ef}(q;\rho)}q
 =\Omega(C_{A,e},C_{A,f})
 +2\Omega(C_{E,e},C_{E,f})
 -2\Omega(C_{B,e},C_{B,f}).
}
\tag{R22.6}
\]
The event order affects the state only at O(q^2), hence does not affect
this first-order formula. No claim of an exact finite-q CMI formula
for noncommuting individual events is made.

For the meaning and sign of Omega, set m=Tr(C+D). If m>0, introduce
the normalized cq state
\[
 \xi_{JZ}=\frac{|e\rangle\langle e|\otimes C+
                     |f\rangle\langle f|\otimes D}{m}.
\]
Direct evaluation yields
\[
 \Omega(C,D)=m\,H(J|Z)_\xi\ge0,
 \qquad \Omega(C,C)=2\operatorname{Tr}C.
 \tag{R22.7}
\]
If C or D vanishes the formula has its continuous interpretation.
The first-order interaction records the ambiguity of which event
populated a previously empty support. It is not controlled just by
the probability q^2 that both events occurred.

For the actual positive-noise channel,
\[
 K_{n,p}(\rho)\succeq (2p/3)^n I_{B_n}>0.
 \tag{R22.8}
\]
Thus C_{B,e}=C_{B,f}=0, and the right side of (R22.6) is nonnegative
for every actual input at fixed p>0. This positivity concerns a
boundary derivative, not the sign of every finite-strength kernel,
nor the difference of kernels at two different optimizers.

For the four-spin pure state in B22.3, the disjoint swaps 12 and 34
both send psi_+ to psi_-. Consequently
\[
 \lim_{q\downarrow0}\Gamma_{12,34}(q;\psi_+)/q
 =2+4c_E,\qquad c_E\ge(4p/3)^4.
 \tag{R22.9}
\]
The proof, including the exact-optimizer interval, is in B22.3.

## R22.3. A closed actual formula for the environment's newly occupied support

Let Phi:A_r->B_d be CPTP with full Choi rank dr. On its minimal
environment, choose the Kraus vectorization T from R21:
\[
 \Phi^c(X)=T^\dagger(I_B\otimes X)T,\qquad
 H=TT^\dagger=\overline{J_\Phi}>0,\qquad
 \operatorname{Tr}_B H=I_A.
 \tag{R22.10}
\]
A nonminimal true environment differs by a fixed support isometry;
all formulas below extend through that isometry without deleting
coherences or reference information.

Fix a nonzero density matrix rho with support P, let Q=I-P, and work
on B tensor Q in the following inverses. Define
\[
 \begin{aligned}
 M_Q&=\left.(I_B\otimes Q)H^{-1}(I_B\otimes Q)\right|_{B\otimes Q},\\
 S_Q&=M_Q^{-1},\\
 W_Q&=T^{-1}\iota_Q,\qquad
 J_Q=W_Q M_Q^{-1/2},
 \end{aligned}
 \tag{R22.11}
\]
where iota_Q is the natural isometric embedding of B tensor Q into
B tensor A. Then
\[
 W_Q^\dagger W_Q=M_Q,\qquad J_Q^\dagger J_Q=I_{B\otimes Q}.
\]
Also
\[
 v\in\ker\Phi^c(\rho)
 \ \Longleftrightarrow\
 (I_B\otimes P)Tv=0
 \ \Longleftrightarrow\
 v\in T^{-1}(B\otimes Q).
 \tag{R22.12}
\]
Thus J_Q is an isometry onto that exact environment kernel. For
every input matrix sigma,
\[
\begin{aligned}
 J_Q^\dagger\Phi^c(\sigma)J_Q
 &=M_Q^{-1/2}\iota_Q^\dagger
     T^{-\dagger}T^\dagger(I_B\otimes\sigma)TT^{-1}
       \iota_Q M_Q^{-1/2}\\
 &=\boxed{S_Q^{1/2}(I_B\otimes Q\sigma Q)S_Q^{1/2}}.
\end{aligned}
\tag{R22.13}
\]
In particular, the new environment support depends on rho only through
its support P, not through its nonzero eigenvalues.

The matrix S_Q is the Schur complement of the already occupied input
support in the actual Choi matrix:
\[
 \boxed{S_Q=H_{QQ}-H_{QP}H_{PP}^{-1}H_{PQ}.}
 \tag{R22.14}
\]
Here the blocks use B tensor P and B tensor Q, and the inverse exists
because H>0. The elementary block-inverse formula proves (R22.14).
The same construction is called a shorted positive operator in
operator/electrical-network theory; see Anderson (1971) and
Anderson–Trapp (1975). We use the finite-dimensional algebra directly,
without importing an entropy estimate from that literature.

Define the completely positive support map
\[
 \Psi_Q(X)=S_Q^{1/2}(I_B\otimes X)S_Q^{1/2},
 \qquad X\in\mathcal B(Q).
 \tag{R22.15}
\]
It is trace-nonincreasing: for X>=0, (R22.13) is the compression of the
trace-preserving Phi^c(X), so Tr Psi_Q(X)<=Tr X. Equivalently
\[
 0<\operatorname{Tr}_B S_Q\preceq I_Q.
 \tag{R22.16}
\]
If J_Phi>=c I_B tensor I_A/d, then H^{-1}<=d I/c,
M_Q<=d I/c and S_Q>=c I/d. Therefore
\[
 cI_Q\preceq\operatorname{Tr}_B S_Q\preceq I_Q.
 \tag{R22.17}
\]
For the actual K_(n,p), one can take c=(4p/3)^n. It follows that
\[
 c\,\operatorname{Tr}C
 \le\operatorname{Tr}\Psi_Q(C)\le\operatorname{Tr}C
 \quad(C\succeq0).
 \tag{R22.18}
\]

Apply this to the two inputs in (R22.3). The exact environment
coefficient in (R22.6) becomes
\[
 \Omega(C_{E,e},C_{E,f})
 =\Omega(\Psi_Q(C_{A,e}),\Psi_Q(C_{A,f})).
 \tag{R22.19}
\]
This is a genuine actual weighted operator dictionary: the entire
environment birth kernel is determined by the true Choi matrix and
the retained input support. It is not merely covariance or an
unweighted error-algebra reduction.

No dimension-free entropy domination follows from (R22.17): its
explicit lower coefficient deteriorates exponentially with n, and
trace bounds alone do not order the conditional entropies in (R22.19).
The remaining proof burden is a quantitative signed comparison across
the two actual optimizing supports, including their reoptimization
deficits. Substituting the trace coefficient for that missing entropy
comparison would be invalid.

## R22.4. Why rank repair does not justify a uniform Taylor expansion

For every fixed full-rank input rho_delta, all three output states are
faithful on their fixed canonical supports. Accordingly all C in
(R22.3) vanish and
\[
 \lim_{q\downarrow0}\Gamma_{ef}(q;\rho_\delta)/q=0.
 \tag{R22.20}
\]
Now take rho_delta=(1-delta)psi_+ +delta I_(A4)/2 and let
delta decrease to zero. Entropy continuity at each fixed q gives
Gamma(q;rho_delta)->Gamma(q;psi_+). Therefore
\[
\begin{aligned}
 \lim_{\delta\downarrow0}\lim_{q\downarrow0}
   \Gamma(q;\rho_\delta)/q&=0,\\
 \lim_{q\downarrow0}\lim_{\delta\downarrow0}
   \Gamma(q;\rho_\delta)/q&=2+4c_E>2.
\end{aligned}
\tag{R22.21}
\]
The limits do not commute. Making an input full rank at small score
cost is lawful, but a Taylor constant uniform in that rank repair
requires an additional proof.

## R22.5. What this changes for the large problem

The support map and the entropy asymptotic identify exactly what a
naive event-probability estimate misses. B22's word-length birth
filtration resums such support changes with a logarithmic entropy
correction. A22's central-future/Petz representation keeps a binary
root flag while resumming the noncommuting future. These operations
are compatible descriptions of retained boundary information.

They do not yet show that the remaining weighted within-birth-layer
entropies, compared between a joint optimizer and an external product
of local optimizers, have a sublinear cumulative cost. That is the
remaining actual gain-tail bridge.
