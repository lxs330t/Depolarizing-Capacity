# Independent audit of the four-qubit tilted zero theorem

Status: PASS, for the stated one-block objective.

The independent auditor checked the full proof in
`codes/K4_TILT_ZERO.md` and reran `codes/certify_k4_tilt.py` from its
standalone source. The exact physical channel dictionary checks all 56
matrix elements over \(\mathbb Q(\sqrt3)\), and the rational constants
recompute without trusting a numerical optimization.

The decisive analytic steps are valid:

1. Coherent information is convex as a function of the channel for fixed
   input: retaining the channel-choice flag at Bob produces the average
   coherent information; discarding that flag is receiver processing.
2. The spin-zero Pauli branch is exactly an identity channel of numerator
   19773 plus complete dephasing channels with numerators 1160,192,1160,
   all over 22285. Every complete qubit dephasing channel has coherent
   information zero on every input.
3. For qubit filters, the determinant/concurrence relation is exact.
   The function \(\mathcal E(c)=h_2((1+\sqrt{1-c^2})/2)\) is convex;
   \(\mathcal E(\sqrt z)\) is concave. The displayed derivative signs
   hold on the full open interval and extend by continuity to endpoints.
   Jensen plus concavity therefore proves the uniform entropy-fraction
   lower bound, including rank-deficient and arbitrarily low-entropy
   inputs.
4. The resulting constants are

   \[
   I_c(\rho,K_4)\le\frac{228319}{2025000}S(\rho),\quad
   T_{4,2}(\rho)\le-\frac{784181}{1012500}S(\rho).
   \]

   Pure input values are zero; mixed input values are strictly negative.
   Thus \(a_{4,2}=0\), with pure inputs exactly the maximizers.

A simple independent benchmark proof dispenses with the filtering lemma:
the exact instrument gives
\(I_c\le(p_0-p_2)S\), after dropping the nonpositive trine contribution,
because every branch obeys \(I_c\le S\). Therefore

\[
T_{4,2}\le-\frac{12815}{50625}S,
\]

already sufficient for \(a_{4,2}=0\). The filtering argument adds a
stronger entropy gap and lowers the general penalty threshold to
\(\lambda_4=2025000/1796681\).

Neither proof establishes \(\max I_c(\rho,K_4)=0\), tensor stability
under entangled inputs to \(K_4^{\otimes r}\), or vanishing quantum
capacity of \(K_4\). No global numerical endpoint for \(Q(N)\) changes
from this one-block zero theorem.

