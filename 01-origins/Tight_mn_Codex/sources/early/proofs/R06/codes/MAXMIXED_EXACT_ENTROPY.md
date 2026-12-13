# A strict full-fusion entropy benchmark

Status: exact one-input benchmark, NOT a global capacity or objective theorem.
The proof uses the exact spectral certificate produced by the fusion agent;
`certify_k8_maxmixed_entropy.py` then bounds every logarithm by rational series
with a rigorous tail. No floating eigensystem enters this certificate.

Let `rho_*=I14/14` be the maximally mixed state on the COMPLETE spin-zero
multiplicity for eight qubits. Its encoded physical state is `P_{8,0}/14`.
It is invariant under both global SU(2) and all site permutations. The physical
channel commutes with these actions. Schur-Weyl decomposition has the form
\[
 (\mathbb C^2)^{\otimes8}
 =\bigoplus_{j=0}^{4}\mathcal S_j\otimes\mathcal M_j,
 \qquad \dim\mathcal S_j=2j+1,
 \quad(d_0,d_1,d_2,d_3,d_4)=(14,28,20,7,1).
\]
Because the two group actions commute and their joint summands are irreducible,
receiver invariance forces the multiplicity block to be
\[
 B_j=p_j I_{d_j}/d_j.
\]
The reference--receiver state in the same block is `J(F_j)/14`, where `F_j`
is the unnormalized spin-j multiplicity map, and `J` uses the ordinary
unnormalized maximally entangled vector. The fusion certificate proves
\[
 \operatorname{spec}(J(F_j))=
 \{n_{j,k}/D\text{ with multiplicity }m_{j,k}\},
 \qquad D=3\cdot15^8=7688671875.
\]
All `p_j,n_{j,k},m_{j,k}` appear in
`../fusion/k8_full_exact_certificate.json` and are checked there by exact
integer link-basis polynomial identities, traces and bounded CRT.

The magnetic factors `I/(2j+1)` are the SAME on Bob and reference--Bob. Their
entropy contributions `sum_j p_j log2(2j+1)` cancel. Therefore the physical
coherent information is exactly
\[
 I_c(\rho_*,K_8)
 =-\sum_j p_j\log_2(p_j/d_j)
   +\sum_{j,k}m_{j,k}{n_{j,k}\over14D}
                         \log_2{n_{j,k}\over14D}.              \tag{1}
\]
Also `S(rho_*)=log2(14)` and `T2=2Ic-log2(14)`.

For an explicitly rational logarithm certificate, scale a positive rational
`x=2^e y` with `1<=y<2`, set `z=(y-1)/(y+1)`, and use
\[
 L_N(y)=2\sum_{k=0}^{N-1}{z^{2k+1}\over2k+1},
 \qquad 0\le\ln y-L_N(y)
 \le {2z^{2N+1}\over(2N+1)(1-z^2)}.                           \tag{2}
\]
Use (2) also at `y=2` to bracket `ln2`, divide positive rational intervals,
and add `e`. Since `0<=z<=1/3`, sixty terms suffice by a wide margin.
Multiplication by the exact eigenvalue weights in (1) and outward rounding give
\[
 -0.21324864779692740215043042742139760
 < I_c(\rho_*,K_8)
 < -0.21324864779692740215043042742139759,
\]
\[
 -4.23385221765145891174283017207462601
 < T_2(\rho_*,K_8)
 < -4.23385221765145891174283017207462600.
\]
The entropy-normalized ratio lies in
\[
 -0.05600965819117323041684058364017927
 < I_c/S
 < -0.05600965819117323041684058364017926.
\]
This provides a strong precision/normalization check for the complete fusion
kernel and entropy evaluation. It is not a positive-rate witness, does not
optimize `Ic/S`, and cannot exclude a different positive input.
