# B18 primary literature and exact transfer scopes

Read and checked 2026-10-21. Only primary papers or author-hosted mathematical derivations are used for technical transfers. Known imported results are separated below from model-specific proofs in PROOFS.md. Sources about a related entropy production are not silently identified with the Umegaki leakage objective.

## 1. Retrodiction and compositional recovery

**Arthur J. Parzygnat and Francesco Buscemi**, *Axioms for retrodiction: achieving time-reversal symmetry with a prior*, Quantum **7**, 1013 (2023), [arXiv:2210.13531v2](https://arxiv.org/html/2210.13531v2).

Read Sec.3, Sec.4/Proposition4.7 and AppendixC in the full paper. Ordinary state-relative Petz reverses compose when the intermediate reference is the propagated reference. This supplies the known background for B18.4–5. It does not make a state-dependent return a homogeneous semigroup. Their counterexamples for averaged rotated recovery prevent assigning exact cocycles or unrestricted tensor factorization to that average. Pointwise product recovery at one **shared** modular time remains valid and is what B18 uses.

**Marius Junge, Renato Renner, David Sutter, Mark M. Wilde and Andreas Winter**, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, Annales Henri Poincaré **19**, 2955–2978 (2018), [arXiv:1509.07127v3](https://arxiv.org/html/1509.07127v3).

Read full theorem statements, Theorem2.1 Eq.(17)–(18), and Remarks2.2/2.4. The strong form bounds an average of minus log fidelity for a universal rotated-Petz family. The weaker averaged-channel bound follows by convexity. B18 uses the same modular time on two factors and keeps the full external reference in the DPI deficit. A single witness admits an existential single-time choice; a finite universal diamond grid solves a different, simultaneous approximation problem. Neither form removes internal correlation loss from the entropy deficit.

**David Sutter, Marco Tomamichel and Aram W. Harrow**, *Strengthened Monotonicity of Relative Entropy via Pinched Petz Recovery Map*, IEEE Transactions on Information Theory **62**, 2907–2913 (2016), [arXiv:1507.00303v3](https://arxiv.org/html/1507.00303v3).

Read the introduction, recovery theorem and Sec.2.1 type pinching. Relevant mechanisms are measured-relative-entropy remainder and polynomial type labels at fixed physical dimension. We do not apply a fixed-input-dimension asymptotic type count with the singlet dimension growing exponentially. B18.44–56 instead construct the actual physical **total Pauli count** directly: exactly N+1 labels at every N, while preserving all within-shell quantum structure. This proof needs no asymptotic pinched-recovery theorem.

## 2. Entropy production: the divergence must match the objective

**Ge Bai, Francesco Buscemi and Valerio Scarani**, *A quantum entropy production operator*, [arXiv:2412.12489v3](https://arxiv.org/html/2412.12489v3) (2026 version; v4 abstract metadata also checked).

Read Sec.III, especially Eqs.(15)–(27), the average production formula and the discussion of the BS–Umegaki difference. The operator formulation provides a broad state-relative viewpoint, but its average uses Belavkin–Staszewski divergence. Our objective uses Umegaki mutual information. B18.26–31 gives actual absolute-nearmax singlet inputs on which their difference is at least linear, or arbitrarily large at fixed N. Thus this source is conceptual input plus an exact transfer restriction; it does not give the missing leakage comparison for free. The obstruction concerns the divergence conversion, not all entropy-production methods.

**Franco Fagnola and Rolando Rebolledo**, *Entropy production for quantum Markov semigroups*, [arXiv:1212.1366](https://arxiv.org/abs/1212.1366).

Only the primary abstract was obtained in this branch. Its stationary faithful entropy-production index concerns a different object. No theorem from this paper is invoked in PROOFS.md. A stationary detailed-balance result does not automatically control the nonstationary, input-dependent, conditional quantum leakage here.

**Álvaro M. Alhambra and Mischa P. Woods**, *Dynamical maps, quantum detailed balance and Petz recovery map*, Physical Review A **96**, 022118 (2017), [arXiv:1609.07496v4](https://arxiv.org/abs/1609.07496v4).

Primary abstract metadata were checked; repeated full-text retrieval failed. No theorem transfer is claimed. In particular, B18 does not cite this paper as proof that the actual nonuniform-reference return is a semigroup.

## 3. Probability and the rigorous continuous-variable interface

**Nathan Ross**, *Fundamentals of Stein's method*, Probability Surveys **8**, 210–293 (2011), [arXiv:1109.1880](https://arxiv.org/pdf/1109.1880).

Read the full PDF through Sec.3.1; Lemma2.5 gives the normal Stein solution derivative bound ||f''||≤2 for Lipschitz tests, and Theorem3.1 gives its Wasserstein interface. Using independence and one Taylor remainder, this yields W1(ΣXi,Z)≤3ΣE|Xi|³ for centered independent summands of total variance1. For a binomial count it gives the unscaled bound 3[p²+(1−p)²]. The parent branch supplies the complete derivation and adjacent-shell information Lipschitz proof; clipping and rounding add at most1/2 to W1. This functional Gaussian reduction does not assume unknown leakage profiles are smooth or that the full quantum state becomes Gaussian.

**Sourav Chatterjee**, *Stein's method and applications*, Berkeley STATC206A/MATHC223A author-hosted [lecture notes](https://souravchatterjee.su.domains/AllLectures.pdf), 2007.

Read the author-hosted probability metric setup and independent-sum derivation. The lecture derivation independently gives the same coarse constant3. It is corroborating material for the explicit calculation; the main external analytic input is the Stein solution derivative bound above.

**Irina Shevtsova**, *On the absolute constants in the Berry–Esseen type inequalities for identically distributed summands*, [arXiv:1111.6554](https://arxiv.org/pdf/1111.6554), 2011.

Read Theorems1–2 and Corollary1 in the full seven-page PDF. The explicit Kolmogorov constant0.4748 can support a direct lattice-Gaussian TV route. That route gives only O(sqrt N) absolute information error from bounded profiles. It was superseded here by the parent's proved adjacent-shell Lipschitz estimate plus Wasserstein Stein bound, giving O(log N) functional error. We therefore do not use a local CLT or assert a density approximation without proof.

## 4. Source-independent finite identities proved in this branch

The actual complete-environment shell representation, O(log N) full-reference pinching cost, cross-p equality to N times Bernoulli divergence, and signed conditional debt bookkeeping are proved directly in B18.44–56. They use elementary Stinespring algebra, data processing, pinching entropy bounds and direct-sum relative entropy. B18.57–59 transfers compatible quantum information transport to the actual complete environments by purification duality. B18.60–64 applies the classical monotone-likelihood/NP mechanism to the same nonnegative quantum leakage profile: its finite threshold optimization, chi-square bound and transition-width consequence are all proved explicitly. These are model-specific applications, not a claim that type pinching, purification duality or NP optimality are new general theorems.

Exact physical certificates reconstruct nonuniform actual four-qubit singlet inputs. The shell certificate retains a two-dimensional full reference, tests85144 exact rational full-reference matrix entries at p=3/19 and12/61, retains within-shell coherences, and independently detects the original canonical-environment support rotation. It does not extrapolate finite matrices into an all-N theorem.

## 5. What the literature does not settle here

No read theorem proves the buffered gain bound with an effective summable remainder. Universal recovery pays the actual DPI deficit including internal correlation loss; scalar reverse spin autonomy fails on the actual nonuniform nearmax family; the BS-to-Umegaki conversion has a rare-event obstruction. Full Pauli-count pinching removes a support pathology within the correct information accuracy, and the Gaussian count surrogate retains the complete quantum shell profiles. A further inequality must control those profiles jointly with lawful local reoptimization. The high-rank, strongly quantum correlated sector remains present.
