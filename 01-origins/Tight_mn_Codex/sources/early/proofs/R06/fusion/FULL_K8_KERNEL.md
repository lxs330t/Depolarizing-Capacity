# Complete eight-qubit singlet channel: exact kernel, spectra, and a rank-one branch

All entropies have base two. The physical channel is
\[
 N(X)=\frac45X+\frac1{15}\sum_{a=x,y,z}\sigma_aX\sigma_a
     =\eta X+(1-\eta)\operatorname{Tr}(X)I_2/2,
 \qquad\eta=11/15.
\]
No twirl, pinching of an input fusion label, rank restriction, or assumption of convexity of coherent information is made below.

## 1. Complete input and reference-safe Schur reduction

For even b, Schur--Weyl decomposition is
\[
 (\mathbb C^2)^{\otimes b}=\bigoplus_{j=0}^{b/2}V_j\otimes M_{b,j},
 \quad \dim V_j=2j+1,
 \quad d_{b,j}=\binom b{b/2-j}-\binom b{b/2-j-1}.
\]
Let V_b:M_{b,0}\to(\mathbb C^2)^{\otimes b} be an isometric singlet encoding, and U_b a unitary Schur transform. For every operator X on M_{b,0}, V_b X V_b† commutes with every U^{\otimes b}, U in SU(2). The depolarizing channel is covariant, so Schur's lemma gives the **operator identity**
\[
 U_bN^{\otimes b}(V_bXV_b^\dagger)U_b^\dagger
 =\bigoplus_j\pi_j\otimes F_{b,j}(X),\qquad
 \pi_j=I_{2j+1}/(2j+1).                                      \tag{1}
\]
The statement is linear and therefore applies also to all matrix coefficients of an arbitrary external reference. This is not a restriction to unreferenced input states.

Choose a highest-weight isometry W_{b,j}:M_{b,j}\to(\mathbb C^2)^{\otimes b} with magnetic number m=j. Then
\[
 F_{b,j}(X)=(2j+1)W_{b,j}^\dagger N^{\otimes b}(V_bXV_b^\dagger)W_{b,j}. \tag{2}
\]
For Pauli strings P, put w_P=(4/5)^{b-|P|}(1/15)^{|P|}. Equation (2) has explicit Kraus operators
\[
 A_{j,P}=\sqrt{(2j+1)w_P}\,W_{b,j}^\dagger PV_b,
 \qquad F_{b,j}(X)=\sum_P A_{j,P}XA_{j,P}^\dagger.             \tag{3}
\]
Thus every branch is CP. Equation (1), followed by a trace, gives
\(\sum_j\operatorname{Tr}F_{b,j}(X)=\operatorname{Tr}X\), so
\(K_b=\bigoplus_jF_{b,j}\) is a channel. The map which discards the spin carriers in (1), and the map which appends pi_j in flag j, are CPTP and inverse on this channel's complete image. Consequently this output compression preserves coherent information for every reference.

More explicitly, if |psi>_RA purifies tau, then
\[
 I_c(\tau,K_b)=S\!\left(\bigoplus_jF_{b,j}(\tau)\right)
 -S\!\left(\bigoplus_j(\operatorname{id}_R\otimes F_{b,j})(\psi)\right). \tag{4}
\]
The spin terms sum_j p_j log(2j+1) cancel. Formula (4) uses a true purification and hence the genuine complementary entropy S(E)=S(RB), without constructing a huge complementary matrix. It does not replace the complement by a measurement record.

For b=8, input dimension is14, output multiplicities are(14,28,20,7,1), total70. A rank-r input needs reference-output blocks of size at most28r, hence392 at full rank.

## 2. Input-independent spin flags for every even blocklength

Let P_j project onto output spin j. Its Heisenberg pullback
\[
 E_j=V_b^\dagger(N^{\otimes b})^\dagger(P_j)V_b
\]
commutes with S_b, because the physical channel is permutation covariant and P_j is permutation invariant. The S_b representation M_{b,0} is the irreducible Specht module [b/2,b/2]. Schur's lemma gives E_j=p_{b,j}I. Thus
\[
 \operatorname{Tr}F_{b,j}(X)=p_{b,j}\operatorname{Tr}X           \tag{5}
\]
for every operator X. This includes the stronger complete identity that the spin flag is independent of every reference; it does not say conditional multiplicity outputs are independent.

The scalar can be evaluated on a tensor product of b/2 two-qubit singlets. Each noisy pair is
\[
 (N\otimes N)(\psi^-)=w_0P_0+w_1P_1,
 \quad w_0=\frac{1+3\eta^2}{4}=\frac{49}{75},
 \quad w_1=\frac{1-\eta^2}{4}=\frac{26}{225}.
\]
Here P_1 has trace3: w_1 is the weight **per triplet basis state**, not the total triplet probability.
Writing SU(2) characters chi_j,
\[
 (w_0+w_1\chi_1)^k=\sum_{j=0}^kc_{k,j}\chi_j,
 \qquad p_{2k,j}=(2j+1)c_{k,j}.                              \tag{6}
\]
The exact recurrence, c_(0,0)=1, is
\[
 c_{k+1,0}=w_0c_{k,0}+w_1c_{k,1},\quad
 c_{k+1,j}=w_0c_{k,j}+w_1(c_{k,j-1}+c_{k,j}+c_{k,j+1}),\ j\ge1, \tag{7}
\]
with missing terms zero. This follows from chi_0 chi_1=chi_1 and
chi_r chi_1=chi_(r-1)+chi_r+chi_(r+1) for r>=1.
For b=8:
\[
 (p_{8,0},p_{8,1},p_{8,2},p_{8,3},p_{8,4})
 =\frac1{284765625}(62922289,150583472,61698520,9104368,456976). \tag{8}
\]
All positive and sum exactly1.

## 3. Complete 4+9+1 fusion input and surviving coherence

For each four-qubit half, j=0,1,2 have multiplicities2,3,1. A full singlet basis for two halves is
\[
 |j;\alpha\beta\rangle
 =\frac1{\sqrt{2j+1}}\sum_{m=-j}^j(-1)^{j-m}
 |j,m,\alpha\rangle\otimes|j,-m,\beta\rangle.                 \tag{9}
\]
It gives M_(8,0)=(C2 tensor C2) directsum(C3 tensor C3) directsum C.
The file k8_full_kernel.npz orders input vectors by j,alpha,beta, so the first4 are exactly the local-singlet product subspace. All14x14 input matrix units, including the cross-sector offdiagonals, enter the kernel.

There is a useful rigorous obstruction to deleting those offdiagonals. In the Pauli basis, N^tensor b has eigenvalues eta^w, 0<=w<=b. Therefore every logical operator X obeys
\[
 \eta^{2b}\|X\|_2^2\le
 \sum_j\frac{\|F_{b,j}(X)\|_2^2}{2j+1}
 \le\|X\|_2^2.                                             \tag{10}
\]
The middle expression is the squared Hilbert--Schmidt norm of the physical output by(1); the embedding V_b preserves input norm. In particular **every nonzero input fusion coherence survives in the full output**, even though it can be redistributed between output spin branches. For traceless X, SU(2) invariance eliminates weight0 and weight1 Pauli coefficients, yielding the stronger upper bound eta^4||X||_2^2. Equation(10) concerns Hilbert--Schmidt norms; by itself it does not prove an entropy stability bound or H.

## 4. Exact rational Choi spectra: all five complete branches

Use unnormalized Choi convention J(F)=sum_ab F(|a><b|) tensor |a><b|. All eigenvalues below have denominator
\[
 D=3\cdot15^8=7688671875.
\]
The exact numerator/multiplicity pairs are:

| j | eigenvalue numerators in increasing order | multiplicities in same order |
|---|---|---|
|0|110592,668160,3382432,5345536,24225408,217851544,18276486138|14,56,56,14,35,20,1|
|1|1168128,1772160,8416512,9020544,66158196,74709024,561086916,5323803732|70,42,90,70,64,28,21,7|
|2|1946880,8490560,11762400,18306080,84151860,813608588|56,56,70,14,64,20|
|3|9596496,98917728|70,28|
|4|12338352|14|

These are spectra of unnormalized CP branches F_(8,j), not of normalized Phi_j=F_(8,j)/p_(8,j). Their traces are14p_(8,j). At maximally mixed input, the normalized RB state has eigenvalues lambda/(14p_j), and Bob output is I_(d_j)/d_j by permutation irreducibility. Thus
\[
 I_c(I_{14}/14,K_8)=\sum_jp_j\left[\log_2d_j+
 \sum_r m_{jr}\frac{\lambda_{jr}}{14p_j}
          \log_2\frac{\lambda_{jr}}{14p_j}\right].            \tag{11}
\]
The numerical value is approximately -0.213248647796929; this one input is not a global converse.

### Exact certificate construction

Integer link bases B_j are defined by ballot paths ending at height2j: pair each down step with the latest unmatched up step, put an unnormalized singlet |01>-|10> on every pair, and spin-up on each unmatched site. For b=8 these bases have dimensions14,28,20,7,1. Put G_j=B_j^T B_j. Their inverse matrices have common denominators60,20,42,8,1. The certificate verifies the inverses and J_+ B_j=0 exactly; dimensions then identify the complete highest-weight spaces.

The local channel acts on matrix coordinates by
\[
 15N_i(Y)_{rs}=(12+z_iz'_i)Y_{rs}
 +(1+z_iz'_i)Y_{r\oplus i,s\oplus i},\quad z_i,z'_i\in\{\pm1\}. \tag{12}
\]
Thus applying15^8 N^tensor8 to B_(0,a)B_(0,b)^T uses integers only. Denote
\[
 L_{j;\alpha\beta,ab}
 =(2j+1)[B_j^T\,15^8 N^{\otimes8}(B_{0,a}B_{0,b}^T)\,B_j]_{\alpha\beta}.
\]
After reshuffling (alpha,a;beta,b), the rational coordinate Choi matrix is
\[
 C_j=\frac1{15^8}(G_j^{-1}\otimes G_0^{-1})L_j.              \tag{13}
\]
Why the input Gram inverse is correct: the physical Choi vector of the code is vec(P_code), P_code=B_0G_0^{-1}B_0^T. Contracting its input leg with any B_(0,a) returns B_(0,a). Thus the bilinear Choi matrix is exactly the reshuffled L_j/15^8. Equation(13) is similar to the orthonormal-basis Hermitian Choi matrix through the positive Gram metric G_j tensor G_0.

For each j the certificate multiplies C_j by an integer scale so it has integer entries. It checks an annihilating polynomial with the listed distinct roots and the first s trace moments. These determine all multiplicities through a nonsingular Vandermonde system. Matrix products are evaluated modulo independently checked primes. An explicit bound on every integer residual is computed, and the product of moduli exceeds twice the bound; hence zero residues imply exact zero over the integers. Positive Gram self-adjointness is checked exactly. Floating eigenvalues do not enter this certificate. All integer stages use explicit no-overflow bounds.

## 5. New structural branch: an explicit 35-outcome rank-one EB channel

The normalized j=3 branch Phi_3=F_(8,3)/p_(8,3) is entanglement breaking, with the following exact decomposition.

Let S run over the35 unordered balanced4+4 partitions of8 sites. For each S, let phi_S be the unique total singlet obtained by coupling the symmetric spin2 spaces on S and S^c. In a computational basis string x with four down spins, put k=|x intersect S|. Then
\[
 \langle x|\phi_S\rangle=\frac{(-1)^k}{\sqrt5\binom4k}.
\]
Equivalently r_S=sqrt(720)phi_S has integer coefficients12,-3,2,-3,12 as k=0,1,2,3,4, and ||r_S||^2=720. Symmetry irreducibility and the trace prove
\[
 \sum_S|\phi_S\rangle\langle\phi_S|=\frac{35}{14}I_{14},
 \qquad E_S=\frac25|\phi_S\rangle\langle\phi_S|               \tag{14}
\]
is a rank-one POVM.

Identify the j=3 highest-weight multiplicity with the subspace of C8 perpendicular to the all-ones vector. Prepare
\[
 |v_S\rangle=\frac1{\sqrt8}\left(\sum_{i\in S}|i\rangle-
                           \sum_{i\notin S}|i\rangle\right).
\]
Define the channel
\[
 \mathcal E_{35}(X)=\sum_S\operatorname{Tr}(E_SX)|v_S\rangle\langle v_S|,
 \quad \mathcal R_7(X)=\operatorname{Tr}(X)I_7/7.
\]
Then the exact full-input identity is
\[
 \boxed{\Phi_3=\frac{242}{333}\mathcal E_{35}
                  +\frac{91}{333}\mathcal R_7.}             \tag{15}
\]
The certificate verifies all9604 bilinear matrix entries in integer link bases, as well as POVM normalization. It therefore retains cross-fusion coherences. Both terms are measure-and-prepare channels, so Phi_3 is EB. The rank-one POVM may be retained as a finer receiver record to obtain a self-complementary classical enhancement. The j=4 branch is already constant. No EB/AD assertion is made for j=0,1,2; j=0,1,2 are exactly NPT (the main certificate includes negative2x2 principal minors of their partially transposed Choi matrices), while NPT alone does not rule out antidegradability.

### Exact NPT obstructions to extending the EB edge claim

In integer link coordinates the input partial transpose simply interchanges the two input matrix-unit indices of L_j. Restricting the resulting symmetric bilinear matrix to the following two coordinate vectors gives these exact2x2 principal matrices (the common positive denominator is15^8):

- j=0, indices(1,14): [[32689403712,114726157056],[114726157056,32689403712]].
- j=1, indices(1,116): [[18661878144,-12874942080],[-12874942080,8484014448]].
- j=2, indices(2,206): [[2750616960,-1897667200],[-1897667200,1250478320]].

Their determinants are respectively -12093493997791859208192, -7436489762843301888, -161553926851532800. Hence all three branches are rigorously NPT and cannot be EB. Partial transpose in these real nonorthogonal bases is a congruence of the physical partial transpose, so nonpositivity is preserved. This does not exclude antidegradability. In particular the uniform EB theorem for spin j=k-1 cannot simply be extended to j=k-2 at the frozen noise: n=8,j=2 is already a strict counterexample.

## 6. Primary literature and applicability

- Bacon, Chuang, Harrow, *Efficient Quantum Circuits for Schur and Clebsch--Gordan Transforms*, PRL97,170502(2006), arXiv:quant-ph/0407082. Provides the Schur/CG basis language. Equations(1)--(15) are derived here for the frozen channel rather than imported capacity claims.
- Bartlett, Rudolph, Spekkens, *Reference frames, superselection rules, and quantum information*, RMP79,555(2007), arXiv:quant-ph/0610030. Relational multiplicity encodings and invariant spin carriers. Our reduction is exact on arbitrary operator/reference inputs, and does not impose a physical superselection rule on the coding task.
- Brannan, Collins, Lee, Youn, *Temperley--Lieb quantum channels*, CMP376,795--839(2020), arXiv:1810.08001. Shows that recoupling intertwiners naturally define CP channels and complementary channels. Their quantum-group asymptotic estimates do not automatically apply to the present fixed SU(2), growing multiplicity setting. The integer link basis is useful here as an exact certificate representation, not as an asserted capacity equivalence to their channel family.

## Files and exact scope

- k8_kernel.py / k8_full_kernel.npz: convenient orthonormal-CG floating kernel, with all14 input dimensions and every offdiagonal.
- exact_link_basis.py, build_exact_choi.py: rational/integer construction underlying the strict proof.
- certify_k8_full.py / k8_full_exact_certificate.json: exact CP/TP probabilities and spectra certificate, PASS.
- certify_j3_eb.py / j3_eb_certificate.json: exact rank-one35-outcome decomposition, PASS.

The results construct and certify the complete K8 and identify an explicit EB branch. They do not prove a8=0, H, additivity, or a new numerical bound on the original physical capacity.
