# Round 6 fusion results

## Proven and exactly certified

1. Complete K8 channel: input dimension14 with full4+9+1 fusion coherences; output spin multiplicities14,28,20,7,1, compressed total70. Explicit CP Kraus construction, TP, complete-reference spin-carrier removal, and true RB-entropy evaluation. Input-independent spin probabilities are exact rational scalars. Every input matrix unit is retained.
2. Exact all-five-branch Choi spectra, using rational link bases and bounded integer CRT annihilators/trace moments. No floating eigenvalues enter the certificate. Strict negative2x2 principal minors also certify that j=0,1,2 are NPT.
3. Explicit rank-one35-outcome EB decomposition for K8 spin3, Phi3=(242/333)E35+(91/333)R7. The exact matrix certificate checks9604 entries.
4. **All even blocklength theorem:** for n=2k>=4, the highest nonconstant spin branch j=k-1 is EB. The normalized channel is t_k E_bal+(1-t_k)R_(2k-1), t_k=k eta²/[k eta²+(2k-1)(1-eta²)/4]. E_bal is the balanced-partition rank-one POVM followed by preparation of balanced standard vectors. Its exact flag is(2k-1)w^(k-1)[k w0+(k-1)w]. Direct integer physical-channel checks n4,6,8 and separate frame checks n4,6,8,10 pass.
5. **All even blocklength hierarchy:** output spin k-r is determined exactly by physical input marginals of order at most2r. This follows from the outside-site permutation commutant and global singlet fusion; it is reference-safe coefficientwise. It is not a simultaneous physical marginal-extraction channel.
6. Uniform bulk limitation: E[j(j+1)]=3n(1-eta²)/4 and Markov tail bound imply r=k-j is linear in n on asymptotically full output probability. The EB edge has exponentially small probability at frozen noise. Thus the fixed-r structure does not solve the bulk problem.
7. Uniform unreferenced tangent geometry: E_bal only transmits the[n-2,2] pair-swap operator component, dimension n(n-3)/2, with BKM/SLD contraction2(k²-1)/[3k²(2k-3)] at I_d/d. This is local, not global or complete SDPI. Exact finite frame certificates n4,6,8,10 pass.

## Main proof sources

- FULL_K8_KERNEL.md: complete channel, true-reference entropy formula, exact spectra, NPT/EB certificates, surviving fusion coherence.
- HIGH_SPIN_EB_AND_CORRELATION_ORDER.md: all-block theorems, detailed proofs, uniform tangent geometry, rigorous limitations.

## Strict certificate entrypoints

- certify_k8_full.py: about20 seconds, NumPy only.
- certify_j3_eb.py: about2 seconds, NumPy only.
- certify_high_spin_structure.py: below1 second, NumPy only.
- certify_high_spin_direct.py: about2 seconds, NumPy only.
- certify_pair_frame_geometry.py: below1 second, NumPy only.

## Still open

No claim of a8=0, H, additivity, new original-capacity endpoint, or a complete CV reduction. The all-input kernel is now available to optimization and entropy analyses, including the strict j1 non-antidegradability witness constructed by the codes agent. The uniform high-spin EB theorem supplies a real structural family but leaves the bulk spin/multiplicity channels uncontrolled.

## Primary literature read

Bacon--Chuang--Harrow quant-ph/0407082; Bartlett--Rudolph--Spekkens quant-ph/0610030; Brannan--Collins--Lee--Youn1810.08001 (fullHTML); Peccati--Pycke0904.3086 (fullPDF, Proposition2 gives subset module decomposition, Theorem1 Hoeffding/Specht bridge). No asymptotic/free-quantum-group capacity estimate or generic PPT=EB implication has been imported to the present channel.
