# A19 primary literature notes: renewal, stopping, instruments

The first pass of this branch searched and read primary sources on quantum renewal, efficient instruments, information gain, and stopping trajectories before developing the stopped ledger. The searches were not restricted to coding theory. The mathematical claims in `PROOFS.md` are proved there directly. No unrelated steady-state entropy-production theorem is used.

## 1. Efficient quantum instruments and information gain

Francesco Buscemi, Siddhartha Das, Mark M. Wilde, **Approximate reversibility in the context of entropy gain, information gain, and complete positivity**, arXiv:1601.01207v3 (2016).

Primary full text: <https://arxiv.org/pdf/1601.01207v3>.

Actually read: §III, especially the efficient-instrument definition near Eq. (54), the entropy-reduction/information-gain discussion through Eq. (67), Theorem 4 and Eqs. (68)–(69), and Theorem 5 with Eqs. (73)–(79) and its Uhlmann-based proof.

Relevance: an efficient instrument has one Kraus operator for each retained outcome. For a complete input purification its entropy reduction equals the reference/outcome mutual information. The fully recorded stopped instrument here remains efficient, so this established identity applies after our independent normalization and truncation proof. Its recovery results explain why keeping the correct reference and actual quantum side information matters.

Transfer limitation: the coarse stopping time is not the complete instrument outcome. Its reference independence does not by itself establish reversibility, bound the CMI conditioned on the *altered final Bob output*, or compare joint and local capacity maxima. The stated recoverability maps and hypotheses cannot be replaced by uniform polynomial reference-stability claims. No such replacement is used here.

Web verification in this run: `turn884view0`, `turn885view0`–`turn885view2`. Root should open the primary URL itself before using a source citation.

## 2. Operator-valued renewal constructions

Bassano Vacchini, **Quantum renewal processes**, arXiv:1906.00693; Scientific Reports 10, 5592 (2020).

Primary full text: <https://arxiv.org/pdf/1906.00693>.

Actually read: §II–III, in particular the operator construction and the positive renewal-series normalization in Eqs. (4)–(10); also the operator-ordering discussion immediately following it.

Relevance: the paper builds quantum evolutions from positive waiting-time weights and ordered CP transformations. It usefully separates scalar renewal normalization from the quantum maps and emphasizes that operator order is substantive. The stopped deletion proof follows this discipline: it retains ordered products of physical failure projectors and proves its own scalar effect identity before summing the resulting CP maps.

Transfer limitation: the present process is a discrete input-comparison instrument, with a terminal reduction of input dimension, not the particular continuous-time master equation considered there. Its geometric law follows from the singlet pair effect identity. Neither a continuous semigroup nor an existing renewal result gives a bound on the true-channel joint gain. Constant mean stopping time is not constant-time mixing of all quantum modes.

Web verification: `turn884view1`, `turn885view3`.

## 3. Why a thermodynamic optional-stopping theorem is not imported

Gonzalo Manzano, Rosario Fazio, Édgar Roldán, **Quantum Martingale Theory and Entropy Production**, arXiv:1903.02925v2 (2019).

Primary full text: <https://arxiv.org/pdf/1903.02925>.

Actually read: main-text setup and Eqs. (2)–(8), including the assumptions on the initial steady-state ensemble, the two-point measurement protocol, and the distinction between the corrected martingale quantity and the full trajectory entropy production.

Relevance: the paper provides a precise example where a quantum stopping argument needs a particular martingale and particular trajectory assumptions. This prevents an unjustified substitution of our information score for thermodynamic entropy production.

Transfer limitation: none of its stopping or fluctuation theorems is applied. Our input projections, arbitrary maximizing input, full reference, and score $2I(R:B)-3S(R)$ do not satisfy that steady-state setting. Finite scalar telescoping, a bounded signed reward, and an exact geometric tail prove all stopping limits needed here; no stationarity premise is added.

Web verification: `turn884view2`, `turn885view4`.

## 4. Resetting literature: abstract-level context only

Andreu Riera-Campeny, Jan Ollé, Axel Masó-Puigdellosas, **Measurement-induced resetting in open quantum systems**, arXiv:2011.04403v2 (2021).

Primary abstract: <https://arxiv.org/abs/2011.04403>.

Actually read: primary abstract and bibliographic metadata only. It places renewal equations and quantum first-return behavior in a broader open-system setting. No theorem from this paper is cited as support for the singlet deletion analysis, because its hypotheses and proofs were not inspected. Its presence in the search results is not evidence for a transfer.

Web verification: `turn884view3`.

## Scope of the literature contribution

The sources helped select a rigorously normalizable instrument and identify the correct complete-reference bookkeeping. They do not supply the missing joint-versus-local compensation inequality. The new finite results are exact consequences of physical singlet geometry, IID permutation covariance, classical flag identities, and efficient-instrument entropy accounting. A separate physical estimate remains necessary for an effective gain tail or a tight capacity formula.
