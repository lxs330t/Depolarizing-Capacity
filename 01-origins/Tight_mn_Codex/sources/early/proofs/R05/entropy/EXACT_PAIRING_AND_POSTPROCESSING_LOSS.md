# The exact slack behind the finite-use entropy bound

This note gives exact identities for the physical Q/C/E enhancement.
Status update: the stronger conditional information order in
`CONDITIONAL_QUADRATIC_DOMINATION.md` proves tilted-zero first through
25 uses. The final dephasing interpolation in
`DEPHASING_QUADRATIC_59.md` extends it to 59 uses. Its upper channel has different weights and a different
information-order loss; it is not silently substituted into these
physical postprocessing identities.
All logarithms are base two. Let \(\widehat K\) be the refined Q/C/E
extension in `LAZY_WALK_ENTROPY_BOUND.md`, with

\[
 (a,c,e)=(19965,20812,9848)/50625,\qquad \mu=a-e.
\]

The exact receiver channel \(K_4\) is obtained by a fixed postprocessing
\(\mathcal P\): \(K_4=\mathcal P\circ\widehat K\). For an arbitrary
input \(\tau\) to \(\ell\) logical uses, set \(S=S(\tau)\), and purify it
by \(|\psi\rangle_{RA_1\cdots A_\ell}\).

## 1. Pairing slack is a sum of ordinary mutual informations

For a set of measured positions \(C\), perform the rank-one POVM on
\(A_C\) and record the outcome vector in \(X_C\). Put \(J=C^c\).
For each \(Q\subseteq J\), let \(E=J\setminus Q\). The conditional
state on \(RA_QA_E\), for every nonzero-probability outcome \(x\), is
pure. Define

\[
 f_{C,Q}=S(A_Q|X_C)-S(A_E|X_C).
\]

These conditional entropies are averages over the same measurement
outcome distribution. Entropy identities for the conditional pure
states give an exact identity stronger than the upper bound
\(f_{C,Q}\le S\):

\[
\begin{split}
 S-f_{C,Q}
 &=S(R)-S(R|X_C)
   +S(R|X_C)-S(A_Q|X_C)+S(A_E|X_C)\\
 &=I(R:X_C)+I(R:A_E|X_C)\\
 &=\boxed{I(R:A_EX_C).}                                      \tag{1}
\end{split}
\]

The first equality only inserts and subtracts \(S(R|X_C)\). The second
uses \(S(A_Q)^x=S(RA_E)^x\) from conditional purity. The last equality
is the mutual-information chain rule. All systems in (1) are formed by
measuring \(C\) in the input purification and leaving \(R,Q,E\) alone;
no output of the original noisy channel is silently substituted for
\(A_E\).

Let \(g_\ell\) be the lazy-walk sign coefficient. Pairing each flag
pattern with its quantum/erasure swap yields

\[
\begin{split}
 I_c(\tau,\widehat K^{\otimes\ell})
 &=\sum_{C\subseteq[\ell]}c^{|C|}
   \sum_{\substack{Q\subseteq J\\|Q|>|E|}}
       (a^{|Q|}e^{|E|}-a^{|E|}e^{|Q|})f_{C,Q},\\
 g_\ell
 &=\sum_{C\subseteq[\ell]}c^{|C|}
   \sum_{\substack{Q\subseteq J\\|Q|>|E|}}
       (a^{|Q|}e^{|E|}-a^{|E|}e^{|Q|}).                       \tag{2}
\end{split}
\]

Every coefficient in (2) is nonnegative because \(a\ge e\). Therefore,
if

\[
 \mathcal D_\ell(\tau)=
 \sum_{C\subseteq[\ell]}c^{|C|}
 \sum_{\substack{Q\subseteq J\\|Q|>|E|}}
 (a^{|Q|}e^{|E|}-a^{|E|}e^{|Q|})I(R:A_EX_C),                  \tag{3}
\]

then \(\mathcal D_\ell(\tau)\ge0\), and

\[
 \boxed{I_c(\tau,\widehat K^{\otimes\ell})
         =g_\ell S(\tau)-\mathcal D_\ell(\tau).}              \tag{4}
\]

Thus the Araki--Lieb/entropy-concavity slack is exactly a weighted sum
of information leaked to the less numerous erased inputs and the
classical outcomes. It is not an error term whose smallness is assumed.
Equation (3) remains valid when some measurement outcome has zero
probability; its conditional contribution is defined to be zero.

## 2. The information lost by the receiver's coarse graining

Take a Stinespring isometry \(V:\widehat B\to BZ\) of
\(\mathcal P^{\otimes\ell}\). Let \(\omega_{RBZ}\) be the resulting
state after applying \(\widehat K^{\otimes\ell}\) followed by \(V\).
Isometry invariance and the chain rule give

\[
\begin{split}
 \mathcal L_\ell(\tau)
 &:=I_c(\tau,\widehat K^{\otimes\ell})
       -I_c(\tau,K_4^{\otimes\ell})\\
 &=I(R:BZ)_\omega-I(R:B)_\omega\\
 &=\boxed{I(R:Z|B)_\omega\ge0.}                              \tag{5}
\end{split}
\]

The nonnegativity in (5) is strong subadditivity. The system \(Z\)
contains the full postprocessing environment. It cannot in general be
replaced by a classical fine-flag register: preparing nonorthogonal
receiver states can discard quantum information in addition to the
fine classical flag.

Combining (4)--(5) gives the exact decomposition

\[
 \boxed{I_c(\tau,K_4^{\otimes\ell})
  =g_\ell S(\tau)-\mathcal D_\ell(\tau)-\mathcal L_\ell(\tau).}
                                                                    \tag{6}
\]

For the tilted objective,

\[
 T_\lambda(\tau,K_4^{\otimes\ell})
 =[\lambda g_\ell-(\lambda-1)]S(\tau)
    -\lambda[\mathcal D_\ell(\tau)+\mathcal L_\ell(\tau)].     \tag{7}
\]

This identity retains the cancellations at pure inputs: when
\(S(\tau)=0\), both nonnegative losses vanish, and coherent information
is exactly zero.

## 3. The two-use and seven-use targets

For two uses, the branch with no classical measurement and two quantum
outputs has \(f=S(\tau)\) and contributes no pairing slack. The
one-quantum/one-erasure branches cancel. Only patterns with one
classical outcome contribute to (3). Hence

\[
 \boxed{\mathcal D_2(\tau)=c\mu
   [I(R:X_1)+I(R:X_2)],}                                    \tag{8}
\]

where the first (respectively second) rank-one measurement is performed
on the first (respectively second) input in the common purification.
Here \(g_2=\mu(1+c)\), and (6) becomes

\[
 I_c(\tau,K_4^{\otimes2})
  =\mu(1+c)S(\tau)
   -c\mu[I(R:X_1)+I(R:X_2)]-I(R:Z|B).                       \tag{9}
\]

The stronger ordinary-coherent-information conjecture
\(\max_\tau I_c(\tau,K_4^{\otimes2})=0\) is therefore equivalent to

\[
 \boxed{c\mu[I(R:X_1)+I(R:X_2)]+I(R:Z|B)
           \ge\mu(1+c)S(\tau)\quad\text{for every }\tau.}     \tag{10}
\]

Equation (10) is not proved here. It is substantially stronger than the
already proved two-use tilted-zero theorem.

The first tilted test not closed by this physical lazy-walk coefficient
alone is seven uses. It is now closed by the stronger conditional
information-order theorem, but the exact physical loss identity remains
useful. Its exact scalar coefficient satisfies

\[
 g_7-\tfrac12
 =\frac{23764238206034252344036508399681}
        {1704453859847858548164367675781250}
 \approx0.0139424356187356.                                  \tag{11}
\]

By (7), the seven-use tilted-zero statement is equivalent to

\[
 \boxed{\mathcal D_7(\tau)+\mathcal L_7(\tau)
       \ge(g_7-\tfrac12)S(\tau)\quad\text{for every }\tau.}    \tag{12}
\]

The right side in (12) is small relative to the two-use ordinary-Ic
requirement in (10), but (12) concerns a much larger input space. A direct proof in this physical-loss formulation would control the two
losses jointly or retain a sufficient strict part of one of them. Dropping both losses is exactly what makes
the physical coefficient stop after six uses. The stronger conditional
information-order theorem now proves the actual tilted value is zero
through 59 uses, and therefore also proves (12) indirectly. Its next
unclosed scalar loss test is at 60 uses, with the final entropic
extension weights and loss described in `DEPHASING_QUADRATIC_59.md`.

For arbitrary \(\ell\), equation (7) similarly specifies an exact
next lemma. It is not the global optimized multiplicity hypothesis H:
it treats the product-of-four-qubit-singlets input, whereas H concerns
all states on \(M_{m,0}\otimes M_{m,0}\), uniformly in \(m\).

## 4. Why this formulation is useful

Each term in (6) has a defined operational meaning and a nonnegative
sign. A finer argument can now target lost information rather than a
raw environment--receiver correlation difference. In particular,
\(\mathcal D\) keeps the same reference across each complementary
pattern pair, and \(\mathcal L\) is a conditional mutual information
for a specified physical postprocessing. This supplies an exact
operator/entropy problem that can be attacked with recovery,
conditional-information, or measurement inequalities. No such
inequality is inferred merely from covariance or from an analogy with
continuous variables.
