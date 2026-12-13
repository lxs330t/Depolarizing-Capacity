# Independent B audit of the root weighted-injectivity proof

Audited file: `../root/EXACT_ALGEBRA_AND_WEIGHTED_INJECTIVITY.md`.
Audit date: 2026-10-20. Status: **PASS**, with the scope stated in that file.

1. Full-span identity (1) follows from the physical Pauli expansion with
   normalization `Tr(U_mu U_nu)=2^L delta_mu,nu`. Compression by an isometry
   gives every logical matrix, including non-Hermitian matrices. Thus the
   generated algebra and its center are exactly `M_D` and `C I_D`.
2. Parseval identity (2) has the correct factor `N=2^L`, since
   `||W X W^dagger||_2=||X||_2`. It is a statement about the complete,
   unweighted Pauli frame, and does not imply a weighted leakage estimate.
3. For the environment convention in (3),
   `Tr(sigma_l sigma_k sigma_j)=-2 i epsilon_(jkl)`, so the triplet term
   `2 b^2 T_j` in (4) has the stated sign. Orthogonality gives
   `||M(I/sqrt2)||_2^2=2(a^4+3b^4)` and
   `||M(sigma_j/sqrt2)||_2^2=4 b^2(a^2+b^2)`.
4. Their difference is `2(a^2-b^2)^2`; therefore the tensor minimum
   singular value is indeed `s_1^L`, and adding an arbitrary finite
   reference preserves this Hilbert--Schmidt inequality by expansion in
   orthonormal matrix units. No reference dimension factor is needed.
5. For the flat-code purification, the three traces in (8) are
   `1`, `D^{-2}`, and `D^{-2}`, respectively, giving
   `||X_RA||_2^2=1-D^{-2}`. Pinsker in bits contributes `1/(2 ln2)`;
   replacing the trace norm by the Hilbert--Schmidt norm gives exactly (9).
6. The binary-measurement derivation of Pinsker is consistent: the
   probability difference is half the trace norm and the scalar relative
   entropy has second derivative at least four in natural-log units.

The positive lower bound in (9) is exponentially small and is not an
effective all-code compensation theorem. The root correctly retains that
limitation. No all-parameter capacity improvement follows from injectivity.

Minor explanatory note: the statement that the complement has no CPTP
left inverse is standard information-disturbance reversibility: a channel
with a CPTP left inverse has a constant complementary channel. Here the
complementary Bob channel has nonzero Bloch multiplier `1-4p/3` on the
specified interval, so it is not constant. This note is not needed for any
inequality in the file.
