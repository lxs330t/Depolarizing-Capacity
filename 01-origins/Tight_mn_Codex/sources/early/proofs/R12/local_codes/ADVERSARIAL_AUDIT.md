# Independent B audit of the D all-partition obstruction

Audited source: `../adversarial/PROOFS.md`, SHA256
`0072f50a50a7b139d5d5f82790e60df871a57fd880111a6f66f31ec105fef3bf`.

Date: 2026-10-20. **Status: PASS on the mathematical argument**, with the
stated restriction to marginal-driven and coarsened product-reference
certificates. This is not a counterexample to M.

1. Independently derived the Haar-twirl coefficients by the two traces
   `Tr F_R=s`, `Tr(F_R F_A)=s^2` before the `(D/s)^2` factor. The coefficients
   in (D3.1) and both terms in (D3.2) are correct. The first variance
   coefficient is nonpositive and the second is at most one for `s<=D`.
2. The typical vector may be subnormalized. The two output projections
   commute, their loss is at most the sum of marginal losses, and the
   trace-distance estimate in (D3.6) holds for this subnormalized vector.
   Partial tracing the `E` projection gives an operator no larger than the
   unprojected `B` marginal; after the `B` projection this proves (D3.7).
   No simultaneous-diagonalization assumption on the two marginals is used.
3. Expected trace-norm contraction (D3.4) is valid for Hermitian operators
   on the full `AE` system, because `E(V^dagger V)=I` on `A`. It pays the
   two approximation errors without changing or renormalizing the actual
   encoder. The maximally mixed original input makes every unprojected
   encoded state normalized exactly.
4. Recomputed the exponents with `J>1/3`, `delta=1/32`: global exponent
   `5L/48` at rate `1/16`, local exponent `7L/96` at rate `1/8`. Markov's
   square-root choice is legitimate and yields positive intersection
   probability with the independent high-entanglement event.
5. Opened Hayden–Leung–Winter, arXiv:quant-ph/0407049, Theorem IV.1,
   equations (7)–(9), and the notation paragraph on page 1. The source
   explicitly takes both log and exp in base two. Conversion to natural
   exponential gives denominator `32 pi^2`; replacing it by 320 weakens
   the bound in the safe direction. For equal local dimensions and
   `alpha=1`, its entropy guarantee is greater than `m-3`.
6. Complete-reference entropy continuity in (D3.10) has correct support:
   the true complementary output is supported in the `32^L` dimensional
   seed support because every encoded input is bounded by `2^L/s` times
   the full maximally mixed input. The use of `eta` instead of half that
   trace norm is conservative; it yields the displayed `11L eta+2h(eta)`.
7. Near-score KL extraction selects a subspace and hence preserves the
   all-vector minimum marginal-entropy event. Concavity extends it to all
   mixed states on every nonzero subprojection. Irreducibility under
   `S_4^m` on the product seed space is exact, so the inherited relative
   entropy identity gives both negative local marginal scores.
8. Checked the conservative finite cutoff `m>=2^24`: the KL loss bound
   `3sqrt(m)+15/2<=m/1024`, `eta<=1/4096`, and
   `h2(eta)<=27/8192` suffice for both the joint `m/16` lower bound and
   the external local pair `m/8` lower bound. Smaller physical noise is
   handled by exact physical depolarizing postprocessing at a fixed code.
9. The all-partition obstruction is an exact algebraic identity once
   `u_j^mar=0`. It includes pure one-dimensional pieces and signed block
   residuals. No optimization of the partition can change its budget.
   Arbitrary external code scores are explicitly excluded from the gap
   claim, and the external local construction proves M with zero remainder
   on this same family.

B's independent `PROOFS.md` supplies the all-parameter actual four-spin
spectra and strict continuum seed window used in (D2.1), together with a
separate (weaker) finite stabilizer construction of external local codes.
These corroborate the physical mechanism rather than a capacity record.
