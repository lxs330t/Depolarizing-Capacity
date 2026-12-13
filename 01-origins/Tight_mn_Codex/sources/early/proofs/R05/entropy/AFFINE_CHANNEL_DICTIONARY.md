# A reusable channel--operator criterion behind the conditional interpolation

This is a proved abstract reduction. It does not assert that the
complete multiplicity kernels \(K_m\) satisfy the criterion with a
useful constant uniformly in \(m\).

Let \(\Phi_+,\Phi_-:A\to B\) be channels with

\[
 {\Phi_++\Phi_-\over2}=\mathcal R_\sigma,
 \qquad\mathcal R_\sigma(X)=\operatorname{Tr}(X)\sigma_B.
\]

For \(-1\le s\le1\), define
\(\Phi_s=(1+s)\Phi_+/2+(1-s)\Phi_-/2\). Then for every
\(\rho_{RMA}\),

\[
 \boxed{I(R:\Phi_s(A)|M)
 \le{s^2\over2}[(1+s)I(R:\Phi_+(A)|M)
                       +(1-s)I(R:\Phi_-(A)|M)].}             \tag{1}
\]

To prove this, let \(\omega(s)=(\mathrm{id}_{RM}\otimes\Phi_s)(\rho)\),
which is affine in \(s\), and put \(E(s)=I_{\rm nat}(R:B_s|M)\).
Its fourth derivative is the difference of the fourth derivatives of
\(\operatorname{Tr}\omega\ln\omega\) and
\(\operatorname{Tr}\omega_{BM}\ln\omega_{BM}\). Frenkel's even-
derivative formula, applied to the partial trace over \(R\), makes
this difference nonnegative. At zero, the replacer is independent of
\(RM\), so \(E(0)=0\). Nonnegativity of conditional mutual information
on the whole interval makes its derivative zero at that interior
minimum. Hence \(E(s)/s^2\) is convex exactly as in the measurement
proof, and endpoint interpolation gives (1). Fixed support restriction
or a limit from full-rank replacers handles singular output states.

Equivalently, \(\Phi_s\) is dominated in complete conditional
information by the flagged channel

\[
 \Psi_s={s^2(1+s)\over2}\Phi_+
      \ \oplus\ {s^2(1-s)\over2}\Phi_-
      \ \oplus\ (1-s^2)\mathcal R_\sigma.                    \tag{2}
\]

This information order is tensor stable by the explicit hybrid
conditional-mutual-information argument; no physical degrading map
from \(\Psi_s\) to \(\Phi_s\) is asserted.

## Exact finite-dimensional operator test

Suppose an exact channel \(\Phi\) and a proposed replacer \(\mathcal R_\sigma\)
are given. Use one fixed Choi normalization, with \(J(\Phi)\) denoting
the Choi matrix. On the support of \(J(\mathcal R_\sigma)\), form

\[
 W=J(\mathcal R_\sigma)^{-1/2}
          [J(\Phi)-J(\mathcal R_\sigma)]
               J(\mathcal R_\sigma)^{-1/2}.
\]

If the support of \(J(\Phi)\) is contained in that of the replacer and
\(\|W\|_\infty\le s\le1\), define

\[
 \Phi_\pm=\mathcal R_\sigma
                   \pm{\Phi-\mathcal R_\sigma\over s}.
\]

Their Choi matrices are positive because \(-sI\le W\le sI\).
They are trace preserving because both \(\Phi\) and the replacer are.
They have mean \(\mathcal R_\sigma\), and
\(\Phi=\Phi_s\). Thus the operator sandwich provides an exact,
checkable sufficient certificate for applying (1)--(2).
If \(s=0\), then \(\Phi=\mathcal R_\sigma\), and the conclusion is
immediate without division by zero.

For a trine measurement, the Choi blocks are its effects, the replacer
has outcome weights \(p_i\), and \(W\) has blocks \(sH_i\). The same
operator criterion reduces exactly to \(\|H_i\|\le1\), which is why
both endpoint POVMs are physical.

For large singlet multiplicity channels, this makes a specific
function--representation--operator task available: calculate the exact
conditional Choi kernels, exhibit a replacer or a state-independent
flag decomposition, and certify the normalized operator sandwich on
each branch. A continuous-variable approximation would need to control
that sandwich and its entropy error uniformly over logical states and
quantum reference systems. A limiting spin-label density alone does
not provide such control.

Even successful branchwise certificates do not by themselves prove
the optimized all-block correlation hypothesis H. One must additionally
bound the resulting optimized two-use entropy expression relative to
twice the original one-use optimum, retaining its marginal
suboptimality. The criterion identifies a concrete operator theorem
that can enter that proof chain; it does not remove the remaining
optimization gap by changing notation.
