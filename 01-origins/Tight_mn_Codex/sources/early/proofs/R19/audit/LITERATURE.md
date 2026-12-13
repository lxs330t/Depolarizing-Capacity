# Round19 independent primary-literature audit

Date: 2026-10-21. The primary sources below were searched and read before developing the audit proofs. This file records the portions actually inspected and the exact limits of transferring their results. It is not a claim to have read every page of each paper. No secondary summary is used to justify a theorem.

## 1. Quantum stopping and martingales

**Gonzalo Manzano, Rosario Fazio, Édgar Roldán.** *Quantum Martingale Theory and Entropy Production*. Physical Review Letters **122**, 220602 (2019). Primary preprint: <https://arxiv.org/abs/1903.02925>; full text inspected: <https://arxiv.org/pdf/1903.02925>.

Read: the main-text stopped entropy-production relation, equations (9)–(10), and Supplement S2 on stopping and martingale conditions. The preprint page and PDF were retrieved through the web tool; relevant retrieval references in this agent's research session: `turn876view0`, `turn877view0`.

The paper studies exponential entropy-production martingales for monitored quantum-jump trajectories under its stationary open-system assumptions. Its optional-stopping conclusions depend on a true martingale and appropriate stopping/integrability hypotheses. Those hypotheses cannot be inferred merely because our deletion procedure has a geometric stopping time.

**Transfer used here.** It motivates checking the stopped object and integrability explicitly. We construct a classical instrument-tree score martingale from an exact conditional expectation identity, prove `ET<=4`, and dominate the stopped variables by `3log d+3T`. This directly proves the needed limit. We do **not** identify our signed score credit with thermodynamic entropy production, invoke stationary dynamics, or import its fluctuation theorem.

## 2. Amortization and the regularization barrier

**Kun Fang, Hamza Fawzi, Renato Renner, David Sutter.** *A Chain Rule for the Quantum Relative Entropy*. Communications in Mathematical Physics **385**, 1393–1405 (2021). Primary preprint: <https://arxiv.org/abs/1909.05826>; full text inspected: <https://arxiv.org/pdf/1909.05826>.

Read: Proposition 3.1, Theorem 3.5, Corollary 3.7, and Remarks 3.8–3.9 in the retrieved preprint. Retrieval references: `turn876view1`, `turn877view1`, `turn877view2`.

The key distinction is between ordinary and regularized Umegaki channel relative entropy. The general chain rule uses the **regularized** channel quantity; the corresponding amortized channel divergence collapses to the regularized divergence. Proposition 3.1 demonstrates why the naive one-letter replacement is invalid in general. The finite-support/finite-Dmax qualifications in the theorem must also be checked rather than omitted. Replacer, cq, or sufficiently symmetric special cases do not automatically include the actual restricted singlet channels and the adaptive conditional states in this project.

**Transfer used here.** This is a rigorous warning against declaring a local reoptimization or a channel-relative-entropy term one-letter without a proved structural theorem. The stopped-instrument and transcript results in `PROOFS.md` use elementary mutual-information chain rules and do not invoke a false channel chain rule. This source does not close our physical joint-local gain gap. Replacing Umegaki by a different divergence would change the target and would need an independently paid comparison error.

## 3. Efficient measurement and full-reference entropy reduction

**Mario Berta, Joseph M. Renes, Mark M. Wilde.** *Identifying the Information Gain of a Quantum Measurement*. IEEE Transactions on Information Theory **60**(12), 7987–8006 (2014). Primary preprint: <https://arxiv.org/abs/1301.1594>; full text inspected: <https://arxiv.org/pdf/1301.1594>.

Read: introduction, equations (1)–(5), the efficient/single-Kraus instrument condition, the purification interpretation of measurement information, and the framework around Theorem 5. Retrieval references: `turn876view2`, `turn877view3`.

The relevant structural point is that an efficient instrument, conditioned on its complete outcome, maps a pure full-reference input to a pure full-reference branch. Then the entropy reduction equals the mutual information between the purifier and the complete record. Losing the full record or replacing the purifier by a marginal invalidates the simple equality.

**Transfer used here.** Our terminal Kraus operators are explicitly single operators and the complete terminal record is retained. The exact identity `E S(tau_out)=S(tau_in)-I(R:H)` is also derived directly in D19.6, so no measurement-compression rate theorem is needed. The source does not justify free communication of the record, a bound on its information conditioned on history-dependent Bob output, or our capacity converse.

## 4. Sharp entropy continuity for faithful nearmax witnesses

**Koenraad M. R. Audenaert.** *A Sharp Fannes-type Inequality for the von Neumann Entropy* (published as *A sharp continuity estimate for the von Neumann entropy*), Journal of Physics A **40**, 8127–8136 (2007). Primary full text: <https://arxiv.org/pdf/quant-ph/0610146>.

Read: trace-distance convention (3), Theorem 1 and equation (6), and its reduction to the classical eigenvalue problem. Retrieval reference: `turn903view0`.

The theorem gives `|S(rho)-S(sigma)|<=T log_2(d-1)+h_2(T)`, with `T=||rho-sigma||_1/2`. Our faithful padding construction uses the weaker `delta log_2 d+h_2(delta)` form for `T<=delta<=1/2`, separately on the actual input, Bob and whole environment. The resulting finite score-gap and correlation errors are explicit; no unknown nearmax convergence rate is used.

## 5. Final targeted source audit: complete quantum statistical comparison

**Francesco Buscemi.** *Degradable channels, less noisy channels, and quantum statistical morphisms: an equivalence relation*. Primary: <https://arxiv.org/pdf/1511.08893>, version 2. Independently read Corollary 4 and the invertible-CPTP-ancilla remark following Lemma 2. Retrieval references: `turn919view0`, `turn919view1`, `turn919view2`. The CPTP characterization requires the complete guessing-probability/conditional-min-entropy comparison with the specified ancilla. A support-centered ordinary Umegaki or Holevo inequality does not supply that hypothesis. The remark's invertibility means full operator range; injectivity of a singlet-restricted subspace channel is insufficient.

**Eran Shmaya.** *Comparison of Information Structures and Completely Positive Maps*. Primary: <https://arxiv.org/pdf/quant-ph/0410233>, version 2. Independently read Theorem 2 and Section 6. Retrieval references: `turn920view0`, `turn920view1`, `turn920view2`. Section 6 constructs a transpose-based obstruction showing why trivial-environment decision games alone do not give the complete order. This confirms the limited source transfer in C19.11. It does not prove that full Blackwell dominance is necessary for our narrower physical gain theorem.

## 6. Cross-domain synthesis and actual conclusions

The three sources concern monitored trajectories, relative-entropy amortization, and quantum measurement information. They lead to a coherent audit rule: preserve the full reference, construct the stopped object exactly, and distinguish a finite transcript-information bound from a missing regularization theorem.

The actual positive estimates established here are stronger than mere bookkeeping: a lawful trace-preserving stopped comparison instrument, improved constant-cost reduction, constant full-reference entropy loss, and constant whole-environment leakage growth for a single deletion. Their proofs use the actual physical pair projections and the actual channel. None supplies the new inequality comparing joint signed costs with **externally reoptimized** local inputs. That remains the central missing transfer.

## 7. Source and citation handling

These URLs are primary author preprints of the identified research papers. Any root final answer using a child retrieval reference must independently reopen the corresponding URL, according to the tool's citation rules. The literature facts above should not be cited as proof of our new propositions; the latter are fully derived in `PROOFS.md` and independently finite-certified where indicated.
