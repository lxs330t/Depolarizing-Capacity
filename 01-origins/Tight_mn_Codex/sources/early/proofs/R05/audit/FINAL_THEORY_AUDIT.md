# Round 5 final independent theory audit

Verdict: the principal finite-block and entropy statements pass mathematical
audit and independent certificate reproduction. The original tight capacity
claim remains open. The final Chinese report also passes the mathematical,
notation, and scope audit after the corrections recorded in
FINAL_REPORT_AUDIT.md. The parent owns the separate visual and layout check.

## Frozen problem

The physical channel has total Pauli error \(q=1/5\), replacement probability
\(4/15\), and Bloch multiplier \(11/15\). The target is Alice-to-Bob one-way
LOCC with vanishing global error, equivalently the regularized quantum capacity.
The symbol \(K_4\) denotes the complete four-physical-qubit singlet multiplicity
channel with a logical qubit input. Its tensor powers are restricted product
subspaces of the full singlet channels.

## Accepted mathematical chain

1. Frenkel's positive-kernel formula applies to unnormalized positive matrices
   and nontraceless Hermitian directions. Negative-part trace contracts under
   partial trace, so the fourth derivative of
   \(\operatorname{Tr}A\ln A-\operatorname{Tr}(\operatorname{Tr}_R A)
   \ln(\operatorname{Tr}_R A)\) is nonnegative.
2. Balanced noisy POVMs have zero mutual-information baseline and first
   derivative. Convexity of the information quotient by squared strength
   gives the exact conditional quadratic interpolation with arbitrary quantum
   conditioning. Dephasing has a nonzero baseline but is even in its strength,
   so subtraction of the baseline gives the corresponding quadratic dephasing
   comparison.
3. Conditional interpolation allows hybrid replacement inside arbitrary
   product channels. This is an information order and does not assert physical
   channel simulation. Both noisy-measurement and dephasing comparisons use
   real, explicitly defined flagged upper channels.
4. The exact \(K_4\) instrument and the exact common-strength Pauli dephasing
   mixture yield the final Q/C/E comparison probabilities
   \[
    a=4826809/13928125,\quad
    c=3390140111/9025425000,\quad
    e=562601/2025000.
   \]
   Fine classical outcomes are rank-one POVM records and are exactly
   self-complementary.
5. For any input and every flag word, conditioning its classical positions
   leaves a pure reference/quantum/erasure state. Swapping the quantum and
   erasure positions changes its coherent information's sign. Araki--Lieb
   bounds its absolute magnitude by the input entropy. Pairing gives
   \(I_c(\tau,K_4^{\otimes\ell})\le g_\ell S(\tau)\), with \(g_\ell\) the
   exact product flag total-variation distance.
6. Exact rational recurrence proves \(g_{59}<1/2<g_{60}\) and
   \(1-2g_\ell>1/140\) for \(1\le\ell\le59\). Therefore
   \[
    2I_c(\tau,K_4^{\otimes\ell})-S(\tau)\le-S(\tau)/140
    \quad(1\le\ell\le59).
   \]
   The maximum is exactly zero and its maximizers are exactly pure inputs.
7. The final comparison channel is degradable. Its exact quantum capacity is
   \(a-e=24810383/361017000\), giving this upper bound on \(Q(K_4)\).
   The corresponding rate \(24810383/1444068000\) per physical qubit is only
   for the restricted product-of-singlets strategy.
8. Cauchy--Schwarz minimizes the comparator's quantum weight among mixtures
   of axis dephasings. The derivative calculation and binary-experiment
   garbling show that extracting a replacer cannot improve the final flag-TV
   coefficients in that stated class. The first scalar-certificate failure
   at use 60 is not a positive-code construction.

## Other accepted statements

The global memory-safe filtering coefficient \(1-s^2\) has an independent
self-contained resolvent proof. It is sharp for the planar trine. The
conditional result also yields concavity of
\(g_s-(1-s^2)S\), and hence a sharp posterior-filter BKM curvature lower
bound. Its subtracted term is the scalar outcome Fisher information, not a
receiver output retaining arbitrary quantum reference.

The sharpened ordinary two-use pure-boundary theorem is valid:
\[
 I_c(\tau,K_4^{\otimes2})
 \le\frac{803748638}{102515625}\varepsilon
 -\frac{316519885201}{4100625000000}S(\tau),
 \quad\varepsilon=1-\lambda_{\max}(\tau).
\]
It excludes positive coherent information uniformly for
\(0<\varepsilon\le2^{-102}\), but leaves the mixed-state interior open.

Two distinct stronger channel-order routes fail for this actual kernel:
the ordinary SLD/measured-\(\chi^2\) receiver advantage excludes all
variance-dominating unbiased signed lifts; a separately certified
qubit-reference BKM gap is strictly negative. The latter certificate correctly
uses \(\operatorname{id}_R\otimes K_4\) and
\(\operatorname{id}_R\otimes K_4^c\), which are not a complementary pair on
\(RA\). Its exact rational Cayley unitary, matrix residual, divided-difference
intervals, resolvent remainder, rotation symmetry, and explicit finite
relative-entropy perturbation all pass audit. Thus complete relative-entropy
dominance fails. Unreferenced regularized dominance and zero capacity are not
refuted by this witness.

## Reproduction and unresolved scope

The independent agent freshly ran fifteen certificate scripts, including
the separate physical kernel dictionary, two-use sign/entropy certificates,
conditional plateau certificates, both comparison optimality certificates,
the finite-ensemble certificate, ordinary SLD obstruction, and complete BKM
interval certificate. All passed. The parent independently reproduced all
fifteen scripts in separate isolated copies. The BKM
certificate additionally uses NumPy, SymPy, and mpmath interval arithmetic;
its floating eigensystem only proposes exact spectral data and does not
determine an unverified sign. Script hashes and status are in AUDIT_STATUS.json.

The original strict physical-capacity interval is unchanged:
\[
 7/187500000000<Q(\mathcal D_{1/5})<0.09719.
\]
No global growing-kernel hypothesis H is proved. Ordinary two-use
\(\max I_c(K_4^{\otimes2})=0\), \(Q(K_4)=0\), the full 236-qubit singlet
optimization, and a matching unrestricted physical converse/coding pair
remain open. The existing conditional finite-window theorem still requires
an explicit uniform all-even-block optimized slack bound. The results of
this round provide rigorous entropy tools and a sharply specified comparison
loss, rather than closure of that final asymptotic claim.

## Final report verdict

PASS for the final report's theory, definitions, units, and explicitly stated
scope. All main and included TeX source was read. The final reviewed source
correctly states the 59-use product-subspace theorem and uniform negative
entropy margin, marks the 6- and 25-use results as valid earlier baselines,
distinguishes conditional information order from physical simulation, and
retains the open status of the unrestricted tight capacity problem. The
complete-BKM decimal interval is outward from the exact certificate.

The final corrections were present when checked: the constant-channel
subscript, the two missing TeX backslashes, the bit units in the Green-kernel
formula, the independent-memory obstruction for a stronger filtering
inequality, and the window-length notation L. No additional mathematical
change was required. Source hashes and the limited meaning of this PDF audit
are recorded in AUDIT_STATUS.json. A page-count change from the table of
contents does not alter this verdict.
