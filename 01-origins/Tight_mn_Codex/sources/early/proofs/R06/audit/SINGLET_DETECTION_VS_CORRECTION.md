# Spin-syndrome detection does not correct all logical multiplicity errors

This is an elementary structural observation and a cross-field literature
connection. It is not a capacity converse.

Let P be the projector onto the complete n-qubit spin-zero subspace, n even.
Every matrix element between singlets is invariant under collective SU(2).
A one-site Pauli vector has no scalar component, so

    P sigma_i^a P=0,  a=x,y,z.                              (1)

Thus every single-site nonidentity Pauli is detected: it takes the entire
code out of the singlet subspace. But exact quantum error correction for
an unknown single-site error requires the stronger Knill--Laflamme condition
P E_alpha^dagger E_beta P=c_(alpha,beta)P for every pair of errors.

For i not equal j, the rank-two Cartesian tensor sigma_i^a sigma_j^b has
only its rotational scalar component between singlets. Hence

    P sigma_i^a sigma_j^b P
      =(delta_ab/3) P (sigma_i dot sigma_j) P
      =(delta_ab/3) (2 S_ij-I) P,                          (2)

where S_ij is physical SWAP compressed to the singlet multiplicity. For
n>=4, both pair-spin-zero and pair-spin-one sectors occur in the complete
singlet space. S_ij has eigenvalues -1 and +1 on them. In particular

    P sigma_i^a sigma_j^a P has eigenvalues -1 and +1/3.     (3)

This is not scalar. Therefore the COMPLETE singlet space cannot exactly
correct the full set of unknown single-qubit Pauli errors with one recovery.
Equation (1) gives detection, while (2) describes the nontrivial logical
multiplicity overlap that the spin label does not resolve.

Nothing here excludes correcting an individual known-location error,
selecting a smaller code subspace, approximate recovery, or coding over
many uses. In particular it does not imply zero capacity for K_n.

The same four-spin obstruction is explicitly exhibited in a different
setting by Z. P. Bradshaw, *Approximate error correction for quantum
simulations of SU(2) lattice gauge theories*, arXiv:2603.26819v3,
20 May 2026, https://arxiv.org/pdf/2603.26819, Section5.3, Eq39.
The displayed matrix there is diag(-1,1/3) for two same-syndrome edge
errors. The paper studies gauge-cooling recovery, rather than our optimized
one-way distillation rate. The connection is the surviving multiplicity
operator, not an imported recovery or capacity theorem.

This gives a concrete physical interpretation of the full-fusion analysis:
resolving total spin records only a coarse syndrome. The logical overlap
operators still depend on error locations through permutations; those are
precisely the operators that a loss-compensation theorem must control.
