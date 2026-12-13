# C22 primary literature actually consulted

These are theorem/hypothesis notes, not an originality claim. The new estimates in PROOFS.md are direct consequences or elementary derivations specialized to our normalization. No general kinetic, Gibbs, or random-graph theorem is silently substituted for an actual quantum-channel inequality.

## 1. Gao–Rouze: complete entropy decay of the actual auxiliary shuffle

- Li Gao and Cambyse Rouze, *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146v3 (14 Jun 2021), https://arxiv.org/pdf/2102.04146.
- Read: Section 1 conventions for MLSI/complete MLSI; Section 6.2 transference; Proposition 7.3 and Example 7.4, PDF pp.45–46.
- Exact result used: for the unnormalized sum of all unordered transposition conjugations minus identity, the CMLSI constant is at least n/2. Dividing the generator by binom(n,2) yields rate at least 1/(n-1). Complete transference applies to the irreducible physical singlet representation, so untouched quantum memory is retained.
- The paper uses exp(-alpha t) in the entropy decay convention. We have checked the factor of two.
- Scope: controls each relative entropy to its physical fixed-point state. It does not contract a signed combination of receiver/environment/input divergences, and it does not compare different global optimizers.
- Use in C22: all-time estimate inherited from Round21; scale-adapted O(n ln ln n) horizons; arbitrary-memory helper residuals. These are consequences, not new MLSI theorems.
- Web refs seen by this agent: turn1088view0, turn1094view3.

## 2. Berestycki–Durrett: Poisson transpositions and independent-edge support graph

- Nathanael Berestycki and Rick Durrett, *A phase transition in the random transposition random walk*, arXiv:math/0403259v2, https://arxiv.org/pdf/math/0403259.
- Read: Section 2, PDF pp.4–5, and the subcritical result in Section 3.1.
- Exact operation: a rate-one Poisson sequence of random pair transpositions induces an independent-edge Erdos–Renyi support graph after ignoring multiple appearances. Their convention samples two sites with replacement, permitting null events; its graph parameter is 1-exp(-2t/n^2).
- Our convention samples distinct unordered pairs, so the exact parameter is 1-exp[-t/binom(n,2)]. This difference is explicitly recomputed, not ignored asymptotically.
- The paper distinguishes support components and final permutation cycles: later fragmentation can produce several cycles in one support component, and ordering matters.
- Use in C22: guide to the correct representation and its phase structure. Our small-component, separator, and connectivity bounds are elementary union bounds with explicit constants, independent of importing asymptotic giant-component thresholds.
- Scope: no quantum-state factorization, reference-information estimate, or G_n estimate follows from the support graph alone.
- Web refs: turn1088academia36, turn1094view1.

## 3. Schramm: why many subcritical layers cannot be treated as one small-cluster process

- Oded Schramm, *Compositions of random transpositions*, arXiv:math/0404356v3 (4 Jul 2007), https://arxiv.org/pdf/math/0404356.
- Read: Introduction, Theorem 1.1 and its coupling formulation, the support-graph definition and discussion of subcritical O(log n) components.
- Result: for fixed c>1/2 and t>=cn, normalized large permutation cycles converge to Poisson–Dirichlet, with normalization by the giant support component. In the subcritical regime t<=cn, c<1/2, support components are O(log n) with high probability.
- Scope: an asymptotic, fixed-parameter random-permutation theorem. We do not use it as a quantitative bound uniform in a growing t/n, or as an estimate of global quantum entropy.
- Insight retained: graph size and endpoint permutation cycle size are separate objects; cumulative history has large components even when each short slab is subcritical. C22 proves its own explicit growing-horizon separator bound.
- Web refs: turn1088academia37, turn1094view0.

## 4. Winter: memory-safe error conversion

- Andreas Winter, *Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints*, arXiv:1507.07775v6 (12 Jan 2016), https://arxiv.org/pdf/1507.07775.
- Read: Lemma 2 and its proof, PDF pp.2–3.
- Exact theorem: if trace distance is <=epsilon, then conditional entropy changes by at most 2epsilon log dim A + (1+epsilon)h2[epsilon/(1+epsilon)], independently of the conditioning dimension. For cq/qc states a sharper coefficient applies.
- Use in C22: conditional score truncation error independent of the size of the carried quantum boundary. The ordinary score uses the smaller unconditioned entropy continuity constants.
- Scope: converts trace error into information error. It does not itself construct a small trace error, compatible comparison state, or recovery map.
- Web ref: turn1094view2.

## 5. Deng–Hani–Ma: cutting and the growing-horizon caveat

- Yu Deng, Zaher Hani, Xiao Ma, *Long time derivation of the Boltzmann equation from hard sphere dynamics*, arXiv:2408.07818v3, https://arxiv.org/pdf/2408.07818.
- Read this branch: Section 2.2–2.3 and Proposition 8.14/Remark 8.15, referring to the prior detailed reading notes retained under research_next_plan/.
- Exact operation: cut bonds keep identified boundary variables. The associated local integrals compose in a prescribed order; the operators do not generally commute. The graph-complexity and local-gain ledgers must match.
- Scope: dilute hard-sphere dynamics with suitable initial data and regular macroscopic solution. It supplies no quantum CMI estimate. The theorem's fixed macroscopic terminal time does not justify uniformity for our t/n growing with n; C22's scale-adapted horizon reduces that growth but does not erase it.
- Web refs: turn1078view0, turn1094view4.

## 6. Kato–Kuwahara v2: an important current-version correction

- Kohtaro Kato and Tomotaka Kuwahara, *Clustering of Conditional Mutual Information via Quantum Belief-Propagation Channels*, arXiv:2504.02235v2 (19 Sep 2025), https://arxiv.org/pdf/2504.02235.
- Read: current abstract, introduction hypotheses and Section VII discussion of logarithmic expansion/BCH divergence. The history/kernel agents independently examine its recovery machinery in greater detail.
- Current version differs from earlier indexed title/abstract mentioning dissipative dynamics. It establishes conditional all-temperature CMI decay from uniform rapid mixing or uniform clustering, and unconditional high-temperature results when those hypotheses are available.
- The BCH/noncommutative reduced-logarithm divergence warns that absolute termwise cluster estimates may fail even in regimes with true correlation decay. It does not prove our actual expansion diverges, since our state family and generator differ.
- Recovery-direction audit: its Lemma 1 invokes a recovery-error-to-CMI bound. This direction is valid, although it is different from the main existence direction of Fawzi–Renner. A self-contained justification for any constructed recovery R_B is: sigma=R_B(rho_AB) retains rho_A, DPI gives I_sigma(A:BC)<=I_rho(A:B), and therefore I_rho(A:C|B)<=S(A|BC)_sigma-S(A|BC)_rho. Winter continuity then bounds it by 2delta log dim A+g(delta), or delta log dim A+g(delta) when A is a classical flag. Thus one must not dismiss this lemma merely by recalling the opposite direction of the main Fawzi–Renner theorem. We do not use a minimum-of-two-dimensions coefficient for an arbitrary fixed recovery direction.
- Scope: Gibbs/BP structure is an assumption. Complete random-transposition mixing toward a canonical singlet state does not make an arbitrary capacity-optimizing state a local Gibbs state with the required uniform perturbation properties.
- Web ref: turn1078view1.

## 7. Fawzi–Renner: both directions must be distinguished

- Omar Fawzi and Renato Renner, *Quantum conditional mutual information and approximate Markov chains*, arXiv:1410.0664v3, https://arxiv.org/pdf/1410.0664.
- Read: main result Eq.(3), and the `Tightness` discussion Eq.(7)–(10), PDF pp.2–3.
- Main direction: small CMI gives the existence of a high-fidelity recovery. The separate converse Eq.(7), for any recovered state, follows from DPI and bounds CMI above by a conditional-entropy difference. Combining that difference with Winter's later cq continuity bound yields the improved binary-flag estimate used by the other branches.
- Scope: a successful approximate recovery can upper-bound the corresponding flag CMI, but an arbitrary recovered state's score/regret and simultaneous physical K/Kc compatibility still require separate proofs. In particular this does not defeat the actual root-divergence obstruction C22.57–66.
- Web ref: turn1103view0.

## Literature-based decision

Retain a complete quantum boundary and signed sums. Use random-graph estimates only to truncate literal histories; use entropy decay only to discard late auxiliary time with a separately summable boundary. The outstanding quantum input is an actual common-tree, external-reoptimized signed estimate. Neither classical subcriticality nor generic rapid mixing supplies it.
