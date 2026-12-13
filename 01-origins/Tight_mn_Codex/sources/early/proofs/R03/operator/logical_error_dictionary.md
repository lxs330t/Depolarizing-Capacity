# A precise low-order logical-error dictionary on the singlet cone

This is a finite operator identity, not a stochastic-capacity bound. Let
P0 project onto the total-spin-zero subspace of an even number of physical
qubits. Let R((ij)) be the transposition representation on its full
singlet multiplicity space.

For every physical site i and Pauli direction a,

\[
P_0\sigma_i^aP_0=0.
\]

The vector of these three compressed operators would have to be invariant
under all collective rotations; the spin-one representation has no
invariant vector. For distinct sites i,j, collective invariance similarly
projects a two-index tensor onto its scalar component:

\[
P_0\sigma_i^a\sigma_j^bP_0
=\frac{\delta_{ab}}3 P_0\Big(\sum_c\sigma_i^c\sigma_j^c\Big)P_0
=\frac{\delta_{ab}}3\,[2R((ij))-I].
\]

The last equality is the qubit identity
`Swap_ij=(I+sum_c sigma_i^c sigma_j^c)/2` restricted to the singlet.
For the same site, the Pauli multiplication identity gives
`P0 sigma_i^a sigma_i^b P0 = delta_ab P0`, since its vector term vanishes.

Consequently, for a subcode projector P supported in the singlet space,
the exact Knill–Laflamme conditions for the error set consisting of
identity and every single-site Pauli are equivalent to

\[
P R((ij))P=c_{ij}P \quad \text{for all distinct }i,j.
\]

Necessity follows by choosing the two errors sigma_i^a and sigma_j^a.
Sufficiency follows from the three displayed compression identities for
every pair of errors. The constants depend on the pair of sites.

This turns a low-order code test into an explicit compressed-operator
problem in the same multiplicity algebra used by the capacity reduction.
Higher Pauli-error pairs correspond to higher contraction tensors. At
fixed independent error probability q=1/5, proving a capacity statement
requires a noise-weighted approximate correction/decoupling theorem for
the full error ensemble. Exact correction of one adversarial error alone
does not supply such a theorem.
