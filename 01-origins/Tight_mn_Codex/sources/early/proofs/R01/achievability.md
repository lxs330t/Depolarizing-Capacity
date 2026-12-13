# Achievability audit and explicit certificate at total Pauli noise q=1/5

Status: both the bosonic sign and the M=1000 finite-spin calculation have
completed exact integer/rational verification. The finite-spin calculation
gives an explicit positive qubit rate without using a worst-case Gaussian
approximation error. It does **not** close the quantum-capacity problem or
improve the reported numerical threshold 0.2029161.

## Conventions and result

Use

\[
\mathcal D_q(X)=(1-q)X+\frac q3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad \eta=1-4q/3.
\]

At \(q=1/5\), \(\eta=11/15\). The Gaussian limit in Ahmed et al.,
[arXiv:2609.39747v2](https://arxiv.org/abs/2609.39747v2), is

\[
\mathcal G=\mathcal A_{13/11}\circ\mathcal L_{121/195}.
\]

The exact dyadic rank-two witness in `cv_comb_dyadic_witness.json`, supported
on photon numbers 0 through 90, obeys

\[
 I_c(\omega,\mathcal G)\ge I_c(\omega,\mathcal T_{135}\circ\mathcal G)
 >\frac{3}{200000000}=1.5\times10^{-8}\ \text{bits},
\]

where \(\mathcal T_{135}\) preserves levels 0,...,134 and collapses every
higher level to one orthogonal flag. The certificate encloses the latter
coherent information in

\[
[1.5283087644343518\times10^{-8},\ 1.6284838352998755\times10^{-8}].
\]

The decimal enclosure is for display. The final comparison is exact rational
arithmetic; the script never accepts a floating sign as proof.

The stronger finite-block result obtained afterward is

\[
\boxed{I_c(\omega_{1000},\mathcal D_{1/5}^{\otimes1000})>
2\times10^{-9}\quad\Longrightarrow\quad
Q(\mathcal D_{1/5})>2\times10^{-12}\ \text{qubits/use}.}
\]

The full finite-output, spin-sector-averaged certificate gives the interval
[2.6797820273569414e-9,4.636280242812087e-9] bits. Its lower endpoint is the
exact rational

\[
\frac{1739277975275442209264745}{649037107316853453566312041152512}.
\]

This interval describes the photon-truncated channel, whose coherent
information lower-bounds that of the original 1000-qubit channel. The upper
endpoint is not a converse bound on the original channel. The certificate
uses 156 spin sectors N=876,874,...,566 and explicitly bounds the total
discarded sector mass by 2.388e-13. See `finite_spin_derivation.md` and
`finite_spin_certificate.json`; the independent rerun output is separately
written to `finite_spin_certificate_audit.json` when completed.

The following much weaker M=10^52 bound is retained as an independent
bosonic-to-qubit transfer check, not as the main rate result.

For the corresponding Dicke-basis input on
\(M=10^{52}\) qubits, the explicit published convergence bounds give

\[
I_c(\omega_M,\mathcal D_{1/5}^{\otimes M})>1.1\times10^{-8},
\qquad
\boxed{Q(\mathcal D_{1/5})>10^{-60}\ \text{qubits/use}.}
\]

The deliberately conservative, astronomical fallback block length makes this a proof
of positivity with an explicit rate, not a useful engineering code or an
estimate of the capacity. Repeating this finite block and then using the
usual coherent-information coding theorem produces the strictly positive
asymptotic rate; taking a single symmetric block to infinite length would
instead give a zero rate.

## Reproduce the certificate

From the workspace root:

```bash
OPENBLAS_NUM_THREADS=1 python research_round/certify_cv_comb.py --input research_round/cv_comb_dyadic_witness.json
```

Files:

- `cv_comb_dyadic_witness.json`: complete exact input, with integer amplitudes.
- `certify_cv_comb.py`: construction, spectrum checks, logarithm bounds.
- `cv_comb_certificate.json`: final exact rational lower endpoint, displayed
  enclosure, and per-block verification errors.
- `cv_comb_search.py`: floating exploratory optimizer; not used for the sign
  certificate once the witness is fixed.

NumPy object-array products perform exact Python integer arithmetic.
SciPy's eigensolver supplies untrusted hints. The accepted bounds are checked
afterward using exact integer/rational operations. A different eigensolver
may supply worse hints and cause rejection; it cannot cause a false positive
through the acceptance condition below.

## Exact witness and channel matrices

If the payload contains nonnegative integers \(a_{r,n}\), set

\[
Z_r=\sum_n a_{r,n}^2,\quad Z=Z_0+Z_1,\quad
|\Psi\rangle=Z^{-1/2}\sum_{r=0}^1\sum_n a_{r,n}|r\rangle_R|n\rangle_A.
\]

The program explicitly rejects payloads unless the rows have length 91,
both norms are positive, all amplitudes are nonnegative integers, and row
\(r\) is supported on \(n\equiv r\pmod3\). The optimizer's parameters only
explain discovery: mean envelope center about 32.9588, width about 7.63475,
mixing probability about 0.50835. These numbers are not needed by the verifier.

For loss of \(l\) photons followed by amplifier addition of \(h\) photons,
the squared Kraus coefficient on \(|n\rangle\) is the exact rational

\[
w_{n,l,h}=
\binom nl\frac{74^l121^{n-l}}{195^n}
\binom{n-l+h}{h}\frac{2^h11^{n-l+1}}{13^{n-l+h+1}}.
\]

Only paths with \(n\ge l\) and \(n-l+h<135\) enter the kept output. No
uncontrolled tail is discarded: the lost trace is restored as the orthogonal
flag by trace preservation. The joint flag is diagonal on \(R\), because
the two codewords occupy distinct photon residues, and phase covariance
preserves this distinction. Consequently the joint flag has eigenvalues
\(t_0,t_1\), whereas the Bob flag has the single eigenvalue \(t_0+t_1\).

With \(R_0=2^{110}\), compute

\[
b=\left\lfloor R_0\sqrt{w_{n,l,h}}\right\rfloor
=\operatorname{isqrt}\!\left(
\left\lfloor R_0^2\operatorname{num}(w)/\operatorname{den}(w)\right\rfloor
\right).
\]

Then \(b/R_0\le\sqrt w\le(b+1)/R_0\). Because every input amplitude is
nonnegative, rank-one outer products of the lower and upper Kraus vectors
give entrywise integer bounds \(L/(R_0^2Z)\le H\le U/(R_0^2Z)\) for each
kept output matrix. This use of entrywise bounds is why checking amplitude
signs is essential. There are three 90-dimensional joint blocks and three
45-dimensional Bob blocks.

## Accepted eigenvalue bounds

Write \(d_0=R_0^2Z\), \(H_0=(L+U)/(2d_0)\). Round approximate eigenvectors
and eigenvalues to a \(2^{-60}\) grid to obtain exact dyadic \(Q,\Lambda\).
All the following are then exact rational upper bounds:

\[
\delta\ge\|Q^TQ-I\|,\qquad
r\ge\|H_0Q-Q\Lambda\|,\qquad
w\ge\|H-H_0\|.
\]

They are obtained using maximum absolute row and column sums. With
\(\delta<1\), the polar factor \(V\) of \(Q\) is orthogonal and
\(\|V-Q\|\le\delta/(1-\delta)\). Since the true kept block is positive
semidefinite with trace at most one, and the program checks the interval
width and eigenvalue-hint norm, both \(\|H_0\|\) and \(\|\Lambda\|\) are
less than two. Therefore

\[
\|V^THV-\Lambda\|
\le r+\frac{4\delta}{1-\delta}+w
<2^{-44}.
\]

Weyl's inequality gives one interval of radius \(2^{-44}\) for each sorted
eigenvalue hint, intersected with [0,1]. Each bound is verified by rational
comparison. The largest actual checked right-hand side in this run is
\(3.80\times10^{-14}\), less than \(2^{-44}\simeq5.6844\times10^{-14}\).

Entropy is bounded with the convergent identity

\[
\ln x=2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1}+\mathcal R_N,
\quad z=\frac{x-1}{x+1},\quad
0\le\mathcal R_N\le
\frac{2z^{2N+1}}{(2N+1)(1-z^2)},
\]

after reducing \(x\) to [1,2] by powers of two; \(N=32\). The same series
bounds \(\ln2\). Bounds on \(-x\log_2x\) are propagated over each spectral
interval, including the nonmonotone maximum near \(1/e\), and rounded
outward to a common dyadic grid. The final lower endpoint for \(S(B)-S(RB)\)
is checked to exceed the exact rational \(3/200000000\).

## Explicit finite-M transfer

This step uses equations IV.32, IV.43, and IV.48 of the uploaded paper,
not a claim that a Gaussian rate is itself a qubit rate. In IV.32 the spin
ratio is already uniformly eliminated over the typical window. Its two
errors can be written

\[
\begin{split}
\epsilon_{M,K}^{\rm clone}
&=2\sqrt{\frac{A}{M}+B\left[
\sqrt{\frac{2\log((1+\eta)M/2)}{(3\eta-1)M}}
+\frac{1-\eta}{1+\eta}\frac{2}{(3\eta-1)M}\right]},\\
\epsilon_{M,K}^{\rm loss}
&=2\sqrt{\frac{K^2}{2(M-1)(M-K+1)}+
\frac{(1+\eta)K\log((1+\eta)M/2)}{2\eta(1-\eta)M}},\\
A&=\frac{2(K+2)^2(1+\eta)}{(3\eta-1)\eta},\qquad
B=\frac{(1+\eta)(3-\eta)(K+1)}{2\eta(1-\eta)}.
\end{split}
\]

The total error in IV.32 is the sum of these two errors and
\(8c(1+\eta)/[\eta(3\eta-1)M]\), with
\(c=e^{4(1-\eta)/(1+\eta)}\). The attenuation variation in IV.43 is
\(\epsilon^{\rm att}_{M,K}=4\sqrt K(2\log M/M)^{1/4}\).

Take \(K=90,\eta=11/15,M=10^{52}\). The concentration logarithms are natural;
for robustness the following inequalities use the larger bound
\(\log_2M<200\), which also bounds the natural logarithm. All prerequisites
of IV.32/IV.43 hold: for example \(M>225\ln225\),
\(\delta_M=\sqrt{2\ln M/M}<20/\sqrt M\), and \(K\delta_M<1/2\).
The elementary constants satisfy

\[
A<34000,\quad B<1000,\quad
c=e^{8/13}<2,\quad
\sqrt{\frac{400}{(3\eta-1)M}}<\frac{19}{\sqrt M},\quad
\frac{1-\eta}{1+\eta}\frac2{3\eta-1}<1.
\]

Hence

\[
\epsilon^{\rm clone}<2\sqrt{35000/M+19000/\sqrt M}<3\times10^{-11}.
\]

The loss square-root interior is less than \(81000/M\); thus
\(\epsilon^{\rm loss}<\tfrac12\times10^{-11}\). The remaining term is less
than \(32/M<\tfrac12\times10^{-11}\). Therefore

\[
\epsilon_{M,K}<4\times10^{-11},\qquad
\epsilon^{\rm att}_{M,K}<2\times10^{-11}.
\]

The second inequality follows even with the coarse bound
\(\epsilon_{M,K}^{{\rm att}\,4}<256\cdot8100\cdot400/M
< (2\times10^{-11})^4\).

Write the conditional-entropy continuity expression from IV.48 as

\[
F_d(x)=2x\log_2d+(1+x)\log_2(1+x)-x\log_2x,
\quad d=K+1=91.
\]

Because \(2\log_2 91<14\) and
\((1+x)\log_2(1+x)<2x\) in the relevant range,
\(F_{91}(x)<16x+x\log_2(1/x)\). Monotonicity in this small range gives

\[
F_{91}(\epsilon_{M,K})<51\cdot4\times10^{-11}=2.04\times10^{-9},
\quad
F_{91}(\epsilon^{\rm att}_{M,K})<52\cdot2\times10^{-11}=1.04\times10^{-9}.
\]

The atypical-spin-sector term satisfies
\(4(1+\eta)\log_2(K+1)/(\eta M)<67/M\). Consequently

\[
\Delta_{M,90}<3.08\times10^{-9}+67/M<4\times10^{-9}.
\]

Thus the exact bosonic certificate transfers to
\(I_c(\omega_M,\mathcal D_{1/5}^{\otimes M})>
1.5\times10^{-8}-4\times10^{-9}=1.1\times10^{-8}\), proving the rate
claimed above. One could replace the reference dimension \(K+1\) by the
purification rank two in parts of the continuity argument, but that
improvement is not used here.

## Literature baseline and scope

The Sept. 30 paper reports a **numerical** threshold 0.2029161 using a
220-photon rank-two code and bosonic coherent information around 10^-12.
It proves a finite-cutoff convergence theorem, but the printed numerical
sign is not accompanied by an exact sign certificate in that PDF. Its
reported threshold is higher than our certified point 0.2; we make no claim
to improve its threshold.

[Krohn-Grimberghe, arXiv:2608.15870v2](https://arxiv.org/abs/2608.15870)
reports an independently checkable exact-arithmetic certificate at total
noise 0.194868 on 45 qubits, with published Ic interval
[8.38952e-8,8.70755e-8] bits. That is a prior *reported* certified point,
not independently rerun here; its threshold is smaller but its block length
and rate are vastly more practical. The original symmetry paper
[Agarwal et al., arXiv:2605.09138](https://arxiv.org/abs/2605.09138) reports
0.19397 in total-error convention, while later public states improve it.

The present result principally closes a reproducibility and quantifier gap:
an explicit exact input, a verified positive finite-output entropy
difference, a displayed finite M, and a qubit-per-use rate. It does not
match the converse and therefore is not the requested tight supremum.
For the main loss-functional target it implies only
\(g(1/5)<1/5-2\times10^{-12}\), far too weak to close that gap.

The independent converse audit in this round also proves
\(C_1(\mathcal D_{1/5})=0\). Combined with the exact finite-M positivity
above, this gives a strict optimized superadditivity example at the exact
rational test point: \(0=C_1<C_M\). Equivalently, the optimized loss
functional cannot satisfy \(\ell_M\ge M\ell_1\). This cross-result uses the
separate single-use proof; it is not inferred from a numerical one-use search.

## Subsequent finite-block numerical exploration

The separate `finite_spin_comb.py` engine computes the finite-M spin-sector
average directly using the exact multipole transfer dictionary, with
numerical spectral and sector cutoffs. For the same exact witness and q=1/5:

| M | Numerical Ic in bits | Numerical Ic/M |
|---:|---:|---:|
| 750 | -1.09854e-10 | -1.46473e-13 |
| 1000 | 3.97161e-9 | 3.97161e-12 |
| 1500 | 8.00767e-9 | 5.33844e-12 |
| 2000 | 1.00086e-8 | 5.00428e-12 |
| 4000 | 1.29888e-8 | 3.24719e-12 |

These values are numerical candidates, not additional certified rate bounds.
For M=1000, raising the multipole cutoff from 283 to 400 changes Ic by about
1.7e-14, and raising the output cutoff from 135 to 160 changes it by about
1.2e-13. A four-qubit case was checked independently against direct
enumeration of all 4^4 physical Pauli Kraus operators, with coherent
information agreeing to displayed precision.

The data suggest, without proving, a state-specific expansion
\(I_{c,M}=I_{c,\infty}-c/M+O(M^{-2})\), with c about 1.18e-5.
Consequently the best rate of this fixed family occurs near
\(M\simeq2c/I_{c,\infty}\simeq1500\), whereas its threshold improves toward
the Gaussian limit. This is a concrete reason to optimize the rate at finite
M instead of using positivity thresholds as the sole objective.

The integer-interval verification of M=1000 has now completed successfully in
`certify_finite_spin.py`, proving the stronger rate at the start of this note.
The independent audit accepted the multipole normalization and interval
propagation chain; its separate fresh full execution is the final replication
check. The other M values in the table remain numerical candidates.
