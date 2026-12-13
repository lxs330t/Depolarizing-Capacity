# Two-use achievability search: findings and strict limits

## Frozen model

All logarithms are base two. The physical channel is
\[
 N(X)={11\over15}X+{4\over15}\operatorname{Tr}(X){I\over2},
\]
so total Pauli error is \(q=1/5\). The logical channel \(K_4\) is the exact full
four-qubit spin-zero channel, with logical input dimension two. The present
joint input has dimension four and corresponds to eight physical qubits. It
occupies only the local-singlet tensor-product subspace; the complete eight-qubit
singlet space has dimension fourteen.

Write \(\tau\) for an arbitrary two-logical-qubit density matrix,
\[
 I_c(\tau)=S(K_4^{\otimes2}(\tau))-S((K_4^c)^{\otimes2}(\tau)),
 \qquad T_2(\tau)=2I_c(\tau)-S(\tau).
\]
The fixed branch probabilities are
\(p=(22285,24960,3380)/50625\). With normalized Pauli/trine/constant branches
\(L_0,L_1,L_2\), respectively,
\[
 I_c(\tau)=\sum_{i,j=0}^2p_ip_j I_c(\tau,L_i\otimes L_j).       \tag{1}
\]
The same state \(\tau\) appears in all nine summands. The Kraus complement is
computed independently in each normalized branch; no environment has been
replaced by its measurement probabilities.

## Literature used to choose the search

1. Leditzky, Leung and Smith, *Dephrasure channel and superadditivity of coherent
information*, PRL 121, 160501 (2018),
https://arxiv.org/html/1806.08327v3.
Its flagged-channel calculation and weighted repetition inputs motivate searching
rank-two states with arbitrary priors, rather than inferring capacity from the
single-use maximum. In the present work the branch splitting (1) is derived
from the actual Kraus instrument, not transferred from the dephrasure model.
2. Bausch and Leditzky, *Quantum Codes from Neural Networks*,
https://arxiv.org/abs/1806.08781.
This variational-code work motivates retaining unrestricted phases and entangled
code vectors. Here the input dimension is only four, so a complete matrix-factor
parameterization is simpler and includes all density matrices of each rank.
3. Siddhu, *Entropic singularities give rise to quantum transmission*, Nature
Communications 12, 5750 (2021),
https://www.nature.com/articles/s41467-021-25954-0.
The sign of entropy singularities motivates a separate near-pure analysis. Our
explicit bound is derived in `PURE_BOUNDARY.md`, without assuming that paper's
positivity hypotheses hold for this channel.

## Exact formula and optimization parameterization

For a branch with Kraus operators \(A_u\), define receiver and environment
superoperators by
\[
 B_{ij,ab}=\sum_u(A_u)_{ia}\overline{(A_u)_{jb}},\qquad
 E_{uv,ab}=\sum_i(A_u)_{ia}\overline{(A_v)_{ib}}.                \tag{2}
\]
Then \(B(\rho)_{ij}=\sum_{ab}B_{ij,ab}\rho_{ab}\), and analogously for \(E\).
For the normalized trine branch the Kraus operators are
\[
 A_{i,a}=|i\rangle\langle a|\sqrt{F_i},\quad
 F_i={I+(121/160)\mathbf n_i\cdot\boldsymbol\sigma\over3},
\]
which retain \(\sqrt{F_i}\rho\sqrt{F_i}\) in the environment. The Pauli Kraus
operators are \(\sqrt{w_u}\sigma_u\), with
\(w=(21029,580,96,580)/22285\). The constant branch uses
\(A_0=\langle0|,A_1=\langle1|\) and thus has identity complement.

For each rank \(r=2,3,4\), optimize
\[
 \tau(Z)={ZZ^\dagger\over\operatorname{Tr}ZZ^\dagger},\qquad
 Z\in\mathbb C^{4\times r}.
\]
This covers every density matrix of rank at most \(r\), including all phases
and entangled eigenvectors. For \(F_\lambda=\lambda I_c-(\lambda-1)S\),
\[
 G_\lambda=\lambda\sum_{ij}p_ip_j
 [-B_{ij}^*(\log B_{ij}(\tau))+E_{ij}^*(\log E_{ij}(\tau))]
 +(\lambda-1)(\log\tau+I/\ln2),
\]
\[
 \nabla_Z F_\lambda={2\over\operatorname{Tr}ZZ^\dagger}
 [G_\lambda-\operatorname{Tr}(G_\lambda\tau)I]Z.                \tag{3}
\]
The additive identity term in the coherent-information gradient cancels because
both branch maps preserve trace. `k4_numeric.py` implements (1)--(3). A finite
central-difference check at a generic positive input gives maximum gradient
error below \(6\times10^{-10}\).

## Results of the numerical searches

These are floating-point discovery results, not upper certificates.

| Search | Number of starts | Result |
|---|---:|---|
| \(I_c\), ranks 2/3/4 | 360 | All runs approach a pure input; largest returned value \(<7\times10^{-14}\) |
| \(T_2\), ranks 2/3/4 | 360 | All runs approach a pure input; largest returned value \(<7\times10^{-14}\) |
| \(I_c/S\), ranks 2/3/4 with \(10^{-6}\) identity floor | 300 | Best returned ratio approximately \(-0.05927716826\) |

The first two maxima are indistinguishable from the exact identity
\(I_c(\psi)=T_2(\psi)=0\) for a pure input. The tiny positive roundoff values
are not positive coherent-information witnesses. No achievable rate greater
than the previously frozen lower bound was found.

The best ratio state is close to the simple family
\[
 \tau_w=w|\Phi^-\rangle\langle\Phi^-|
 +(1-w)|{+Y},{-Y}\rangle\langle{+Y},{-Y}|,\qquad w\approx0.48534,
\]
where \(|\Phi^-\rangle=(|00\rangle-|11\rangle)/\sqrt2\). These two vectors are
orthogonal. The optimized returned state has entropy about \(0.99942\) and
\(I_c\approx-0.05924\), so it gives no positive rate. The unrestricted search
may have local maxima that it missed; no global sign claim follows.

## Independent physical consistency check

`check_physical_model.py` directly encodes random rank-one, rank-two and
rank-four states into eight physical qubits using the valence-bond singlet
isometry. It then applies \((11\,\mathrm{id}+4\mathcal R)/15\) to each physical
qubit and evaluates the receiver and reference--receiver entropies, without
using the compressed branch channel or its complement. The differences from
(1) are at most \(2.2\times10^{-15}\). This is a numerical consistency check;
the exact physical dictionary is still the frozen Round-4 56-element rational
certificate.

## Strict new conclusion of this workstream

For every two-input state, with \(\varepsilon=1-\lambda_{\max}(\tau)\),
\[
 I_c(\tau,K_4^{\otimes2})
 \le {803748638\over102515625}\varepsilon
       -{89567296\over2562890625}S(\tau).                     \tag{4}
\]
In particular every non-pure state with \(\varepsilon\le2^{-225}\) has strictly
negative coherent information, uniformly in the perturbation direction and
rank. `PURE_BOUNDARY.md` gives the full proof; `certify_pure_boundary.py` checks
all rational constants. Independent adversarial audit passed.

This closes the extremely near-pure region for the ordinary two-use coherent
information problem, but does not close its remaining interior or prove
\(C^{(2)}(K_4)=0\). The stronger all-input \(T_2\) theorem is owned by the kernel
workstream and does not by itself imply this ordinary coherent-information
claim. Neither finite statement proves the all-block hypothesis H or a tight
physical capacity.

## Subsequent strict advances from the coordinated continuation

The entropy workstream proved the sharp memory-safe coefficient
\(1-s^2\) globally, improving the conservative inverse-filter coefficient
\(1-s\) used above. Substituting that independently proved theorem into the
same branch calculation upgrades (4) to
\[
 I_c(\tau,K_4^{\otimes2})\le C\varepsilon-
 {316519885201\over4100625000000}S(\tau).
\]
Thus every non-pure input with \(\varepsilon\le2^{-102}\) has strictly negative
coherent information. The new proof and exact rational verification are
`../entropy/QUADRATIC_PURE_BOUNDARY.md` and
`../entropy/certify_quadratic_pure_boundary.py`. The older certificate remains
valid as an independent baseline.

The conditional version of the entropy theorem also yields the sharper
curvature corollary in `QUADRATIC_FILTER_CURVATURE.md`:
\(g_s-(1-s^2)S\) is concave for every efficient filter family and arbitrary
finite quantum memory. Equivalently the BKM Fisher information retained in the
posteriors, after subtracting the scalar-outcome Fisher information, is at least
\((1-s^2)\) times the input BKM information. The trine coefficient is sharp.
Both the entropy and adversarial workstreams independently audited the proof.
The ordinary two-use coherent-information convexity problem still has signed
Pauli-containing terms not controlled by this corollary alone.

A different, rigorous negative result closes a tempting stronger route.
`COMPLETE_BKM.md` and `certify_complete_bkm_counterexample.py` exhibit a qubit
reference and entirely rational \(\sigma,X_0\) for which
\[
 q_{(\mathrm{id}_R\otimes K_4^c)(\sigma)}
   ((\mathrm{id}_R\otimes K_4^c)(X_0))-
 q_{(\mathrm{id}_R\otimes K_4)(\sigma)}
   ((\mathrm{id}_R\otimes K_4)(X_0))
 \in[-.021631219780,-.021631140522].
\]
The certificate uses exact rational Cayley unitaries, outward interval
arithmetic, and an analytic resolvent perturbation remainder. Consequently the
complement fails complete relative-entropy dominance, with an explicit pair
\(\rho=\sigma+10^{-14}X_0\). This is an obstruction to the stronger
complete-order approach, not a capacity lower bound or a counterexample to H.

This distinction explains why the positive unreferenced BKM samples cannot
justify inserting an arbitrary noiseless quantum reference into a tensorization
argument. A second noisy channel use and an untouched reference are different
resources. The proof and its direct-Kraus high-precision check were independently
reviewed by the kernel workstream.

## Reproduction

```
OPENBLAS_NUM_THREADS=1 python k4_numeric.py
OPENBLAS_NUM_THREADS=1 python check_physical_model.py
python certify_pure_boundary.py
OPENBLAS_NUM_THREADS=1 python search_k4_two.py
OPENBLAS_NUM_THREADS=1 python search_ratio.py
```

Searches require NumPy and SciPy. The strict rational boundary certificate uses
only the Python standard library. Raw floating results are retained, including
all returned spectra and matrices. `explore_joint_bkm.py` is an additional
uncertified convexity probe and is explicitly outside the proof.
