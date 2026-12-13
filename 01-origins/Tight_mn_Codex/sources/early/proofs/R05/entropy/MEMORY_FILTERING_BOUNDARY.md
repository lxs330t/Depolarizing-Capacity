# Independent boundary analysis and literature behind the global memory theorem

All logarithms are base two. The distinction between an input qubit and
an input qubit accompanied by quantum memory matters in this note.
Nothing below assumes that the Round-4 qubit-concurrence argument is
valid after adding memory. The full global coefficient is now proved
in `GLOBAL_QUADRATIC_MEMORY_FILTERING.md`; this note preserves the
independent boundary derivation and the literature distinctions.

## 1. The exact quantity that must be controlled

Let \(\rho_{AM}\) be a state on a measured system \(A\) and arbitrary
finite-dimensional quantum memory \(M\). Let \(R\) purify it. For an
efficient instrument with one Kraus operator \(\sqrt{F_i}\) per outcome,
\(F_i\ge0\), \(\sum_iF_i=I_A\), write

\[
 u_i=\operatorname{Tr}[(F_i\otimes I_M)\rho],\qquad
 \rho_{AM}^i=(\sqrt{F_i}\otimes I_M)\rho
                (\sqrt{F_i}\otimes I_M)/u_i.
\]

Conditioned on outcome \(i\), the state on \(RAM\) is pure, hence
\(S(\rho_{AM}^i)=S(\rho_R^i)\). The nonselective measurement leaves
\(\rho_R\) invariant. Therefore,

\[
 \boxed{S(\rho_{AM})-\sum_i u_iS(\rho_{AM}^i)=I(R:X).}        \tag{1}
\]

This is the finite-dimensional entropy-reduction identity; Shirokov's
paper [1] develops the general information-theoretic formulation. The
bound with coefficient \(1-s^2\) is precisely
\(I(R:X)\le s^2S(R)\). A bound of the form
\(I(R:X)\le s^2 I(R:A)\) would only imply
\(I(R:X)\le2s^2S(R)\), and is a different statement.

## 2. A fully proved bound for every state and memory

Set \(f_i=\lambda_{\min}(F_i)\). The unnormalised reference output
\(\omega_R^i=u_i\rho_R^i\) satisfies

\[
 \omega_R^i\ge f_i\rho_R.                                    \tag{2}
\]

Indeed, for every vector \(r\), the quadratic form of their difference
is \(\langle\psi|(|r\rangle\langle r|\otimes
 (F_i-f_iI_A)\otimes I_M)|\psi\rangle\ge0\). If \(u_i>f_i\), write

\[
 \rho_R^i={f_i\over u_i}\rho_R+
           {u_i-f_i\over u_i}\sigma_i,
 \qquad \sigma_i={\omega_R^i-f_i\rho_R\over u_i-f_i}.
\]

Entropy concavity and nonnegativity give
\(u_iS(\rho_R^i)\ge f_i S(\rho_R)\). Cases \(u_i=f_i\) and
\(u_i=0\) follow directly or by continuity. Summing proves

\[
 \boxed{\sum_i u_iS(\rho_{AM}^i)
          \ge\left(\sum_i\lambda_{\min}(F_i)\right)S(\rho_{AM}).}
                                                                    \tag{3}
\]

No dimension bound on \(M\), commutation condition on \(\rho\), or
rank assumption is required. The inverse-filter proof in the coding
notes is an independent operational proof of the same bound.
For the normalised unsharp trine,
\(F_i=(I+s\mathbf n_i\cdot\boldsymbol\sigma)/3\), equation (3) gives

\[
 \sum_i u_iS(\rho_{AM}^i)\ge(1-s)S(\rho_{AM}).                \tag{4}
\]

Equation (4) is a direct fallback global memory bound. The stronger
coefficient \(1-s^2\), first proved for a qubit without memory in Round 4,
is now proved for arbitrary \(\rho_{AM}\) in the separate global theorem.
The next section independently explains its sharp boundary behavior.

## 3. A quadratic coefficient is valid at every pure-state boundary

The following theorem applies more generally than a trine. Suppose

\[
 F_i(s)=p_i(I_A+sH_i),\quad p_i>0,\quad \sum_i p_i=1,\quad
 H_i=H_i^\dagger,\quad\|H_i\|\le1,\quad\sum_i p_iH_i=0,       \tag{5}
\]

with fixed \(0<s<1\). Both endpoint families \(F_i(1)\) and \(F_i(-1)\)
are POVMs. Let \(\psi,\phi\) be any two orthogonal unit vectors on
\(AM\), and define

\[
 \rho_\varepsilon=(1-\varepsilon)|\psi\rangle\langle\psi|
                        +\varepsilon|\phi\rangle\langle\phi|.
\]

Then

\[
 \lim_{\varepsilon\downarrow0}
 {S(\rho_\varepsilon)-\sum_i u_iS(\rho_\varepsilon^i)
      \over h_2(\varepsilon)}\le s^2.                        \tag{6}
\]

Equivalently,

\[
 \liminf_{\varepsilon\downarrow0}
 {\sum_i u_iS(\rho_\varepsilon^i)\over h_2(\varepsilon)}
 \ge1-s^2.                                                   \tag{7}
\]

The result allows arbitrary memory entanglement in \(\psi\) and
\(\phi\). It is a local entropy asymptotic for a fixed orthogonal pair;
it does not assert a finite-\(\varepsilon\) inequality or a uniform
remainder over growing memory dimensions.

### Proof of the entropy asymptotic

Use the two-dimensional purifier

\[
 |\Psi_\varepsilon\rangle
 =\sqrt{1-\varepsilon}|0\rangle_R|\psi\rangle
       +\sqrt\varepsilon|1\rangle_R|\phi\rangle.
\]

Suppress tensor factors \(I_M\), and set

\[
 u_i^0=\langle\psi|F_i(s)|\psi\rangle>0,\quad
 v_i^0=\langle\phi|F_i(s)|\phi\rangle,\quad
 z_i=\langle\psi|F_i(s)|\phi\rangle.
\]

The unnormalised reference state at outcome \(i\) is

\[
 \omega_i(\varepsilon)=
 \begin{pmatrix}
 (1-\varepsilon)u_i^0&\sqrt{\varepsilon(1-\varepsilon)}z_i\\
 \sqrt{\varepsilon(1-\varepsilon)}\overline z_i&\varepsilon v_i^0
 \end{pmatrix}.                                             \tag{8}
\]

Its determinant is
\(\varepsilon(1-\varepsilon)(u_i^0v_i^0-|z_i|^2)\).
Its trace equals \(u_i^0+O(\varepsilon)\), and its smaller eigenvalue is

\[
 \lambda_i^-(\varepsilon)
 =\varepsilon\left(v_i^0-{|z_i|^2\over u_i^0}\right)
       +O(\varepsilon^2).                                   \tag{9}
\]

The coefficient is nonnegative by Cauchy--Schwarz for the positive
operator \(F_i(s)\). If the coefficient vanishes, the determinant is
identically zero, so that outcome has zero conditional entropy.
Otherwise, inserting (9) in the binary entropy gives

\[
 u_iS(\rho_R^i)
 =\varepsilon\left(v_i^0-{|z_i|^2\over u_i^0}\right)
        \log_2(1/\varepsilon)+O(\varepsilon).                \tag{10}
\]

As \(\sum_i v_i^0=1\) and
\(h_2(\varepsilon)=\varepsilon\log_2(1/\varepsilon)+O(\varepsilon)\),
the limit in (6) exists and is exactly

\[
 J_s=\sum_i{|z_i|^2\over u_i^0}.                             \tag{11}
\]

### Proof that \(J_s\le s^2\)

Orthogonality \(\langle\psi|\phi\rangle=0\) yields
\(z_i=p_i s\langle\psi|H_i|\phi\rangle\). Put
\(h_i=\langle\psi|H_i|\psi\rangle\), so \(-1\le h_i\le1\), and

\[
 J_s=s^2 f(s),\qquad
 f(t)=\sum_i{p_i|\langle\psi|H_i|\phi\rangle|^2\over1+t h_i}.
                                                                    \tag{12}
\]

Every summand is convex on \((-1,1)\), because

\[
 {d^2\over dt^2}{b\over1+t h}={2b h^2\over(1+t h)^3}\ge0.
\]

At \(t=1\) and \(t=-1\), positivity of the corresponding POVM gives

\[
 \sum_i{ |\langle\psi|F_i(\pm1)|\phi\rangle|^2
                   \over\langle\psi|F_i(\pm1)|\psi\rangle}
 \le\sum_i\langle\phi|F_i(\pm1)|\phi\rangle=1.               \tag{13}
\]

If an endpoint denominator vanishes, positivity forces its numerator
to vanish as well; that term is assigned its continuous value zero.
Equation (13) is precisely \(f(\pm1)\le1\). Convexity now gives
\(f(s)\le[(1+s)f(1)+(1-s)f(-1)]/2\le1\). Combining with (12)
proves \(J_s\le s^2\), and hence (6)--(7).

For an unsharp trine, the coefficient is sharp: take a pure product
\(\psi=|+y\rangle_A|m\rangle_M\),
\(\phi=|-y\rangle_A|m\rangle_M\). Since every trine direction is
perpendicular to \(y\), all denominators in (12) equal one and all
\(|\langle+y|\mathbf n_i\cdot\boldsymbol\sigma|-y\rangle|^2=1\).
Thus \(J_s=s^2\).

## 4. The formerly open memory question and its closure

For the trine \(s=121/160\), the full extension of the Round-4 filtering
lemma is

\[
 I(R:X)\le {14641\over25600}S(R)
\]

for every state \(\rho_{RA}\) with qubit \(A\), with arbitrary finite
\(R\). Equations (6)--(7) show that no larger entropy-retention
coefficient can hold uniformly, and give its pure-boundary behavior
with memory. The proof in `GLOBAL_QUADRATIC_MEMORY_FILTERING.md`
additionally controls the entire mixed-state interior: a homogeneous
entropy's fourth derivative is nonnegative, making entropy reduction
divided by \(s^2\) convex in the sharpness parameter. Interpolation
between the two physical endpoint POVMs closes the global bound.
The unassisted concurrence calculation alone would have been insufficient.

## Literature relevant to this distinction

[1] M. E. Shirokov, *Entropy reduction of quantum measurements*,
arXiv:1011.3127. The efficient-measurement entropy reduction is a mutual
information and is nonnegative and concave. This validates the
information-theoretic object in (1), but does not supply the quadratic
memory coefficient.

[2] L. Gao and C. Rouzé, *Complete entropic inequalities for quantum
Markov chains*, arXiv:2102.04146, Theorem 1.2 and Corollary 4.3. Their
complete contraction is relative to the channel's decoherence-free
conditional expectation, under detailed balance hypotheses. It is a
source of methods for a memory-stable inequality, not a theorem about
this unsharp measurement or about the signed coherent-information
functional.

[3] C. Hirche, I. George, T. Nuradha, M. M. Wilde, *Conditional
contraction coefficients and their applications to quantum networks*,
arXiv:2608.27171, Theorem 1 and Section 4. The new conditional
relative-entropy coefficient equals a conditional-mutual-information
contraction coefficient. Its tensorization theorems keep a specified
product reference marginal; they do not permit arbitrary correlated
inputs without verifying those marginal conditions. The natural use
here is to formulate a conditional loss inequality for the explicitly
specified postprocessing environment in (5) of
`EXACT_PAIRING_AND_POSTPROCESSING_LOSS.md`.

[4] Y. Cao, *Counter-examples for Tensorization Property of Strong Data
Processing Inequality for Quantum Divergences*, arXiv:2608.13204,
Proposition 4. Ordinary quantum relative-entropy SDPI constants can
fail to tensorize even at product full-rank reference states. It would
therefore be invalid to infer the needed tensorization from a
one-use, reference-dependent estimate alone.

[5] G. De Palma and D. Trevisan, *The conditional Entropy Power
Inequality for bosonic quantum systems*, arXiv:1706.00440. The theorem
requires \(I(A:B|M)=0\). The correlated logical inputs in this project
do not satisfy that condition by default; using its Gaussian extremal
structure would require a separate approximate-Markov or reduction
error theorem.

[6] S. Asoodeh and H. Zhang, *Contraction of Locally Differentially
Private Mechanisms*, arXiv:2210.13386, Theorem 1. Classical local
privacy gives a sharp quadratic contraction coefficient
\(((e^\epsilon-1)/(e^\epsilon+1))^2\). The unsharp POVM obeys classical
output likelihood-ratio bounds with
\(\epsilon=\ln[(1+s)/(1-s)]\), making \(s^2\) a natural candidate.
The theorem is classical and does not itself prove a mutual-information
bound with an arbitrary quantum reference. The separate fourth-derivative
argument in our global theorem supplies that passage directly.

## 5. Extension of the boundary theorem to a fixed arbitrary-rank direction

Let \(\sigma\) be any fixed finite-dimensional state with support
orthogonal to \(\psi\), and put
\(\rho_\varepsilon=(1-\varepsilon)|\psi\rangle\langle\psi|+
\varepsilon\sigma\). Write its spectral decomposition as
\(\sigma=\sum_{b=1}^r q_b|\phi_b\rangle\langle\phi_b|\), with
\(\phi_b\perp\psi\). The input entropy is exactly

\[
 S(\rho_\varepsilon)=h_2(\varepsilon)+\varepsilon S(\sigma),
 \qquad {S(\rho_\varepsilon)\over h_2(\varepsilon)}\longrightarrow1.
\]

Purify with the reference basis \(0,1,\ldots,r\). At outcome \(i\), the
reference matrix has the block form

\[
 \omega_i(\varepsilon)=
 \begin{pmatrix}
 (1-\varepsilon)u_i^0&\sqrt{\varepsilon(1-\varepsilon)}z_i^\dagger\\
 \sqrt{\varepsilon(1-\varepsilon)}z_i&\varepsilon V_i
 \end{pmatrix},
\]

where
\((z_i)_b=\sqrt{q_b}\langle\phi_b|F_i(s)|\psi\rangle\),
\((V_i)_{bc}=\sqrt{q_bq_c}\langle\phi_b|F_i(s)|\phi_c\rangle\).
Up to a transpose induced by the purification convention, which has
no spectral effect, these are the matrix entries directly obtained by
tracing the filtered purification. Its small eigenvalues, to first
order in \(\varepsilon\), are the eigenvalues of

\[
 \varepsilon W_i,\qquad
 W_i=V_i-{z_i z_i^\dagger\over u_i^0}>0.
\]

Strict positivity follows from the Schur complement of the positive
definite Gram matrix of \(F_i(s)\) (zero weights \(q_b\) are omitted) on
\(\operatorname{span}\{\psi,\phi_1,\ldots,\phi_r\}\).
For fixed matrices, standard eigenvalue perturbation at the isolated
large eigenvalue \(u_i^0>0\) gives the stated first-order small spectrum.
Since all \(q_b>0\) and \(F_i(s)\ge p_i(1-s)I>0\), all the
first-order small eigenvalue coefficients are positive. Thus

\[
 u_iS(\rho_R^i)
 =\varepsilon\operatorname{Tr}(W_i)\log_2(1/\varepsilon)
     +O(\varepsilon).
\]

Summing its trace coefficients yields

\[
 \lim_{\varepsilon\downarrow0}
 {S(\rho_\varepsilon)-\sum_i u_iS(\rho_\varepsilon^i)
      \over S(\rho_\varepsilon)}
 =\sum_{b=1}^r q_b J_s(\psi,\phi_b)\le s^2.                 \tag{14}
\]

Therefore the local coefficient \(1-s^2\) is valid in every fixed
mixed perturbation direction as well. This covers all fixed finite
ranks and arbitrary fixed finite memory. This boundary expansion itself does not control
how its remainder behaves when the direction, rank, or dimension
changes with \(\varepsilon\). The separate global theorem supplies
an exact finite-state inequality without needing that remainder.
