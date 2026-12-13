# Final independent audit of the Round 4 report and proof architecture

Final status: **PASS WITH EXPLICIT OPEN HYPOTHESES**. The audited final
versions are identified by SHA256 in
`FINAL_REPORT_AUDIT_MANIFEST.json`. This review concerns mathematical
claims, quantifiers, and source scope; PDF rendering is checked by the
root separately.

## Conditional finite-window converse

The proof in `root/WINDOW_CONVERSE_REDUCTION.md` is correct, including
its constants and its resolution of the shifted block lengths. It is
conditional on the explicitly unproved hypothesis

\[
\widetilde a_m^{(2)}-2a_m
\le G\sqrt{m\log_2(m+1)}
\quad\text{for every even }m\ge2,
\]

with one explicit constant independent of the unknown capacity.

The structural error is bounded by \((14\lambda-1)\phi(n)\), and
\(\phi(m_n)\le2\phi(n)\), so the shifted recursion has
\(b=14\lambda-1+2G\). Rounding an arbitrary even length \(L\) by
\(n=2\lceil L/4\rceil\) preserves all parity requirements and gives
an even child with
\(L/2\le m\le L/2+5\phi(L)\). No adjacent-length Lipschitz
estimate is used.

For \(K=5(20+b)=70\lambda+95+10G\) and
\(\varepsilon=K\phi(N_0)/N_0<1\), monotonicity of \(\phi(x)/x\)
puts the child strictly between \(N_0\) and \(L\) outside the base
window. The potential induction is therefore well founded. The base
window follows from its rate maximum. In the induction step,
\(R+\varepsilon<2\), the length overhead costs at most
\(20\phi(L)\), and
\(2\phi(m)\ge(6/5)\phi(L)\). The coefficient is exactly
\(20+b-6K/5=-K\). The known capacity-density limit then proves

\[
R_{N_0}\le Q(N)\le R_{N_0}
+(70\lambda+95+10G)\sqrt{\log_2(N_0+1)/N_0}.
\]

Replacing the finite-window rate by certified upper endpoints clipped
at one is valid, since the clipped quantity remains above the true
window maximum. The correction by the two marginal suboptimalities is
an exact entropy identity, and its equivalence to (H) is correct. Neither
(H) nor an unconditional convergence modulus is asserted as proved.

## Rank-measure Gaussian limit and the CV comparison

The exact rank distribution
\(\mu_n(j)=m_{n,j}^2/\operatorname{Cat}_n\) and its interpretation
as the physical-permutation average are correct. It is distinguished
from the distribution of an arbitrary state at a particular cut.

The asymptotic constants check directly:

\[
m_{n,j}\sim\frac{2^n}{n}\frac{4\sqrt2}{\sqrt\pi}
x e^{-2x^2},\qquad
\sqrt n\mu_n(j)\to\frac{32}{\sqrt\pi}x^2e^{-4x^2}.
\]

The density integrates to one and its second moment is \(3/8\),
consistent with the exact finite identity
\(\mathbb E[j(j+1)]=3n^2/[4(2n-1)]\). Stirling's estimate is uniform
on compact positive-coordinate intervals; the displayed moment gives
tightness. The weak-convergence conclusion is therefore valid.

This is explicitly a classical rank-measure limit. The notes and report
do not claim a uniform channel approximation on arbitrary multiplicity
operators or a Gaussian extremality theorem for coherent information.

The auditor independently opened the primary source
`https://arxiv.org/html/2609.39747v2` and checked Theorems 5 and 6. Their
fixed-excitation-cutoff channel approximation and coherent-information
convergence agree with the descriptions in the note and report. The
dimension argument \(I_c\le\log_2(M+1)\) for one symmetric carrier,
and its distinction from fixed-inner-block positive-rate coding, are
correct. No unsupported claim that the paper solves an extensive rate
is made.

## Report consistency and corrections

The final `report/round4.tex` preserves all material scope distinctions:

* The exact \(K_4\) theorem is a one-shot singlet-restricted result,
  with full logical Bloch-ball coverage. It is not an unrestricted
  four-use theorem or a regularized zero-capacity theorem.
* The erasure channel is a separate comparison model. Its full-input
  two-bit sandwich and square-root coefficient are not transferred to
  the singlet second-order asymptotics or to the depolarizing channel.
* The input-side normal form compares finite problems at different
  lengths; it is not a bound on the capacity regularization error.
* The generic logarithmic theorem is refuted, while the fixed
  depolarizing logarithmic theorem and (H) remain open.
* Raw pointwise correlation obstructions do not refute optimized (H),
  because the marginal suboptimalities are retained in the exact
  reformulation.
* The numerical capacity endpoints remain inherited and unchanged.
  Finite samples are not presented as an all-block proof.

Two minor errors found during final review were corrected and verified:
the boundary ratio is explicitly restricted to \(0.99\le r<1\),
with the pure endpoint treated separately, and the Haar display uses
the intended spacing command rather than the literal text `quad`.
The CV note also states compact-uniform Stirling asymptotics explicitly.

## Final verification provenance

The root's final reproduction record reports all eight strict new
verifiers passing in fresh temporary trees, with source certificates
untouched. The auditor inspected every task status and checked the
reported script hashes against the final sources. The earlier nine
Round-3 strict verifiers were independently recomputed in an isolated
copy and all passed. The endpoint calculations are inherited, as stated.

The adjacent final manifest records hashes for the three requested
final mathematical sources, this final audit, and the eight strict
verifier sources. `AUDIT_STATUS.json` records the manifest's own SHA256.
No mathematical blocker remains in the claims presented as proved;
the fixed-channel tight capacity and (H) remain substantive open
research targets.

