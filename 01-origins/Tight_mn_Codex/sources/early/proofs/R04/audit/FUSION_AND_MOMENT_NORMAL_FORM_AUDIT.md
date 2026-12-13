# Independent audit of the fusion and moment normal forms

Status: PASS, within the stated scopes.

## Fusion and balanced cut

The auditor independently checked `fusion/fusion_reduction.md` through
the exact recoupling dictionary, balanced-cut rank identity, the
coherent truncation extension, carrier-completion comparison, and strict
pointwise obstruction. The standalone `verify_fusion_structure.py` was
freshly rerun and passed.

The normalized invariant-tensor overlap defining the recoupling
coefficient fixes its dimension factors without adding an extra
\(2j+1\) factor. Cross-sector input matrix blocks must be retained in
the CP kernel. Local collective twirling removes their contribution at
logarithmic objective cost but preserves unrestricted correlations in
the multiplicity state.

The singlet representation is an irreducible symmetric-group module, so
averaging the high-half-spin projector gives its rank fraction times
the identity. Selecting a single physical permutation incurs zero
entropy cost. The exact rank tail and its Gaussian bound are correct.
The two different reductions have different scopes:

* Coherent support truncation to \(j\le O(\sqrt{n\log n})\) can have
  objective error \(O_\lambda(1/n)\), because the selected tail has
  probability at most \((n+1)^{-4}\). This retains every low-sector
  coherence. Its displayed entropy-continuity formula requires
  \(\sqrt\beta\le1/2\), satisfied by the selected cutoff.
* Selecting one spin sector costs \(O_\lambda(\log n)\), retains
  arbitrary multiplicity correlations, and changes the carrier state
  only by controlled logarithmic terms.

The true complement of a channel preparing a mixed spin carrier includes
that carrier's purifier. The stated conditional-entropy correction and
both signs in its bounds are correct. Completing the two carriers by
adding \(4j\) physical qubits gives the stated
\(O_\lambda(\sqrt{n\log n})\) reduction to two exact singlet channels
at a slightly larger half length. Replacing their optimized joint value
by twice their optimized individual value is a remaining theorem,
not a consequence of this reduction.

For the independent stronger pointwise obstruction, the reference
relative-entropy identity gives
\(I_c(P_0/d_n,N^n)\le-hn+(n-\log d_n)\). The resulting
\(\Delta T_2>n\) for every even \(n\ge64\) follows from the stated
integer entropy inequality and Catalan-ratio induction. This is a valid
pointwise obstruction, and is correctly distinguished from the
optimized dyadic target.

## Higher moments and the improved full-input reduction

The auditor independently checked
`root/IMPROVED_SINGLET_NORMAL_FORM.md` and reran
`root/certify_moment_normal_form.py`. All 356 moment/Schur checks,
96 dimension identities, 1536 integral checks, and 2048 integer parameter
choices passed.

The exact \(2r\)-wise Pauli mask uses \(2r\) coefficients over
\(\mathbb F_{4^u}\), hence \(4ru\) uniform seed bits. Evaluation at
distinct field points is exactly independent by the Vandermonde
determinant, and field trace to \(\mathbb F_4\) preserves uniformity
and independence. Every relevant local marginal becomes maximally mixed.
The mask and collective twirl each have the stated
\((2\lambda-1)\) entropy-cost factor.

The Rademacher-to-Gaussian even-moment comparison is termwise
nonnegative. The spin integral gives exactly the tail prefactor
\(3(2r+1)/2\). For \(r\sim\log_2n\) and
\(J\sim\sqrt{nr}\), the upper tail contribution \(nw\) is
\(O(\log n)\), while the seed costs \(O(\log^2n)\). Physical completion
then proves the finite explicit bound and the improved
\(O_\lambda(\sqrt{n\log n}+\log^2n)\) length/objective overhead.

This is a quantitative comparison between finite optimizations at
different lengths. It is not a capacity convergence modulus or a
Gaussian extremality theorem for the logical input.

