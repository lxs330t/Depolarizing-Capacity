# B20 primary-source reading and transfer limits

Read on 2026-10-22. This is a branch-specific primary-source list, not a claim of exhaustive coverage. The mathematical propositions in PROOFS.md are independently derived; no literature priority is asserted. Search-discovered abstracts are separated from the full statements used.

## 1. Frenkel: the integral used in the proof

P. E. Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum **7**, 1102 (2023), https://doi.org/10.22331/q-2023-09-07-1102 ; arXiv:2208.12194v4, https://arxiv.org/pdf/2208.12194 .

Actually read: the PDF introduction, Section 4/Theorem 6 integral formula and its normalized-state version, and the positive-map monotonicity discussion. Browser retrieval `turn972view0` supplies the complete 16-page primary PDF; `turn972view1` is the journal's official page.

Used content: the exact negative-part integral for relative entropy, applicable to normalized states, and positivity of the trace-negative-part defect for a trace-preserving positive map. These give a positive scalar measure for the whole DPI defect, rather than an invalid subtraction of independently bounded BKM terms. Every bit conversion carries `1/ln2`.

Limit: the reference pair and the linear pencil must be shared across the noise levels. Changing a quantum conditioning system changes the pair, so this source alone gives no comparison between two such measures.

## 2. Belzig--Gao--Smith--Wu: relative expansion and its complete-memory caveat

P. Belzig, L. Gao, G. Smith, P. Wu, *Reverse-type Data Processing Inequality*, arXiv:2411.19890v2, https://arxiv.org/html/2411.19890v2 ; subsequently Communications in Mathematical Physics **406**, 295 (2025).

Actually read: Sections 2.2, 4.1 (BKM comparison), 5.1 (Propositions 5.1--5.2 for depolarizing channels), and Section 7's discussion of complete relative expansion. Primary HTML `turn934view0`, targeted retrievals `turn936view2`, `turn936view3`, `turn936view4`.

Used insight: a reverse comparison can be useful after a positive noise buffer, even though an unbuffered expansion coefficient may vanish. The ordinary qubit formulas do not silently apply to arbitrary quantum reference or conditioning systems. The complete question identified in this 2024 version is not described as still unresolved in October 2026 without checking later work.

Limit: BKM order for each of two relative entropies does not imply order for their difference. B20 uses Frenkel's nonnegative defect kernel to avoid this gap.

## 3. Hirche--George--Nuradha--Wilde: current conditional coefficient framework

C. Hirche, I. George, T. Nuradha, M. M. Wilde, *Conditional contraction coefficients and their applications to quantum networks*, arXiv:2608.27171v1 (27 August 2026), https://arxiv.org/html/2608.27171v1 .

Actually read: Section 2.2's subtract-reference divergence coefficients; Definition 5, Eqs. (2.46)--(2.49) for complete and conditional relative expansion; Theorem 1, Eqs. (3.14)--(3.24) and its rare-ensemble proof; Corollary 1 identifying the conditional relative-entropy and quantum-CMI coefficients; Section 3.6's relative coefficients; Section 4's distinctions between tensorization constants. Primary full HTML `turn968view0`; exact theorem retrieval `turn970view3` and relative-coefficient retrieval `turn969view5`.

Used insight: the correct objects subtract the distinguishability stored in an untouched quantum reference. This is exactly the kind of distinction needed between ordinary, complete and conditional information comparisons. Their Theorem 1 shows how a family of binary ensembles at one fixed mean encodes relative-entropy comparison on that mean's support.

Limit: its conditioning reference is not processed by the channel being compared. It does not permit replacing `C` by `C_p` while keeping the same contraction constant; B20.6 demonstrates the failure explicitly. The theorem also does not change an optimizing center to an independently chosen local optimizer for free. The general framework alone does not evaluate the coefficient for the actual `K_n` or control `G_n`.

## 4. Gao--Zhao: tight fixed-point entropy contraction, not a signed-gap theorem

L. Gao, L. Zhao, *Tight Entropy Contraction of Generalized Quantum Depolarization*, arXiv:2608.19685v1 (20 August 2026), https://arxiv.org/html/2608.19685v1 .

Actually read: Proposition 1.1; Section 2, including Proposition 2.3's entropy ratio bounds and its hockey-stick/BKM proofs; Theorem 1.2 and the complete-index/tensor-stability discussion. Primary full HTML `turn968view1`, detailed Section 2 retrieval `turn970view2`.

Used insight: the complete index is the natural dimension parameter for a local conditional expectation. For a qubit replacer it is `4`, independently of the external quantum memory. This matches the support `[-3,1]` of B20's common response measure. Hockey-stick representations allow preserving nonnegative defect structure, while direct scalar or BKM comparisons may not.

Limit: the source compares `D(rho||E rho)` and its noisy version. Two such entropy-contraction inequalities cannot be subtracted to establish a CMI or the joint/local gain comparison. The scalar complete-index estimates alone are not a capacity converse.

## 5. Beigi--Hirche--Tomamichel: change of reference in the new f-divergences

S. Beigi, C. Hirche, M. Tomamichel, *Some properties and applications of the new quantum f-divergences*, arXiv:2501.03799v1, https://arxiv.org/pdf/2501.03799 .

Actually read: Sections 2.2--2.3, including the hockey-stick definition (2.1), relative entropy special case (2.3), derivative Theorems 2.1--2.2, and the change-of-reference expression (2.16). Full primary PDF `turn971view1`.

Used insight: a single linear interpolation admits compatible integral kernels for all interpolation parameters and their derivatives. This supports seeking multi-point response constraints rather than independently optimizing scalar values at different noise strengths.

Limit: these are the new hockey-stick divergences, not arbitrary Petz or Belavkin--Staszewski divergences. No exchange of definitions is made. A response representation does not itself compare optimized code spaces.

## 6. LaRacuente--Smith: why the zero-noise endpoint is exceptional

N. LaRacuente, G. Smith, *Information Fragility or Robustness Under Quantum Channels*, arXiv:2312.17450v1, https://arxiv.org/pdf/2312.17450 ; current journal version: Communications in Mathematical Physics **407**, 237 (27 September 2026), https://doi.org/10.1007/s00220-026-05754-7 .

Actually read: the primary v1 PDF introduction and Theorems 1.1--1.2; the journal primary page's updated statement of the fragility theorem. Primary PDF `turn957view0`, current official journal retrieval `turn954search0`.

Used insight: arbitrarily weak noise can destroy an unbounded fraction of mutual information for some states. Hence one must not extrapolate a positive buffered reverse coefficient to a uniform noiseless coefficient. B20.11 explicitly degenerates as the initial noise goes to zero.

Limit: fragility of all input states does not refute a theorem restricted to actual optimized singlet states. Our interior-zero witness is a separate, elementary conditioned-information obstruction, with its own declared domain.

## 7. Gao--Li--Marvian--Rouze: metric recovery and its limits

L. Gao, H. Li, I. Marvian, C. Rouze, *Sufficient statistic and recoverability via Quantum Fisher Information metrics*, arXiv:2302.02341v1, https://arxiv.org/pdf/2302.02341 .

Actually read: the primary PDF's abstract, Sections 1.1--1.3, the distinction between SLD and regular metrics, and the stated approximate recovery program; primary PDF `turn957view1`.

Used insight: equality or approximate preservation in a suitable monotone metric can have recovery content, whereas SLD preservation alone need not. This suggests examining the kernel of a true DPI defect rather than just a small unweighted commutator.

Limit: no dimension-free support/center-change estimate for our optimized conditional family is obtained simply by invoking this source. The present B20 theorems use no unproved recovery upgrade.

## 8. Exploratory leads not used as proof premises

Hirche--Reeb, *Bounds on Information Combining With Quantum Side Information*, arXiv:1706.09752; Koenig--Smith, *Limits on classical communication from quantum entropy power inequalities*, arXiv:1205.3407; Leditzky--Leung--Smith, *Quantum and private capacities of low-noise channels*, arXiv:1705.04335. Primary abstract/results were searched and read at the scope needed to identify these directions. They motivate quantum information combining, entropy production/Fisher information and noise-buffer analysis. We do not assert that the bosonic EPI, binary classical-quantum combining, or a low-noise leading-order capacity statement applies to arbitrary complete singlet inputs at a fixed nonzero depolarizing probability.

## Cross-round relation

The differential inequality (B20.12) is inherited from `research_round15/response/PROOFS.md`, B1--B3, which already used Frenkel's positive DPI-defect kernel. The finite factor comparison is not counted twice as a new mechanism. The genuinely stronger structure retained here is one common nonnegative measure and its multi-point/moment restrictions, together with a sharp diagnosis of which change of conditioning destroys it and an exact true-bath repair.
