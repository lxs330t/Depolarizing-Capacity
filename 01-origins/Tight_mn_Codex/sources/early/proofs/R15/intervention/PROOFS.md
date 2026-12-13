# C: same second-moment noise response, different reference leakage

All information quantities are in bits. We study the original iid Pauli channel, not a flagged replacement. The finite parameter used for an exact existence certificate is p0=1/16, not p=1/5. Analytical structural statements hold over their stated full parameter ranges. No final tight-rate improvement is claimed.

## C1. Definitions and exact physical singlet states

For one physical qubit,
\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_a X\sigma_a,
\qquad \lambda=1-\frac{4p}{3}.
\tag{C1}
\]
Thus N_p(I)=I and N_p(sigma_a)=lambda sigma_a. A Pauli string of weight w is an eigenoperator of N_p tensor n with eigenvalue lambda^w.

Let a,b be the following orthonormal total-spin-zero four-qubit states:
\[
\begin{aligned}
|a\rangle&=\frac{|0101\rangle-|0110\rangle-|1001\rangle+|1010\rangle}{2},\\
|b\rangle&=\frac{2|0011\rangle+2|1100\rangle-|0101\rangle-|0110\rangle-|1001\rangle-|1010\rangle}{\sqrt{12}}.
\end{aligned}
\tag{C2}
\]
The first is the product of two singlets; the second couples two spin-one triplets to total spin zero. Direct normalization gives <a|a>=<b|b>=1, <a|b>=0. Equivalently sum_j sigma_j^mu annihilates both for mu=x,y,z. Set V_4|0>=a, V_4|1>=b. This is the complete A_4=M_(4,0), of dimension two.

For alpha=x,y,z and 0<r<1 define
\[
\tau_\alpha(r)=\frac{I_2+r\sigma_\alpha}{2},\qquad
\rho_\alpha(r)=V_4\tau_\alpha(r)V_4^\dagger
=\frac{\Pi_0}{2}+\frac r2 O_\alpha,
\quad O_\alpha=V_4\sigma_\alpha V_4^\dagger.
\tag{C3}
\]
All three have the same nonzero spectrum {(1+r)/2,(1-r)/2}; they differ only by a lawful logical unitary. All one-physical-qubit marginals are I_2/2 because the entire input support is a singlet. We do not claim all two-site marginals agree.

The score and genuine leakage are
\[
t(\tau)=2S(B)-2S(E)-S(\tau),\qquad
I(R:E)=S(\tau)+S(E)-S(B),
\tag{C4}
\]
where R is a full purification. In the certificate E entropy is computed as S(RB), exactly, using purity of the complete RBE dilation. No environment degree of freedom is discarded.

## C2. The physical distinction between logical directions

Write
\[
h_{ij}=\sum_{a=x,y,z}\sigma_i^a\sigma_j^a,
\quad
D_{ijk}=\sum_{a,b,c}\epsilon_{abc}\sigma_i^a\sigma_j^b\sigma_k^c,
\quad
T=h_{12}h_{34}+h_{13}h_{24}+h_{14}h_{23}.
\tag{C5}
\]
All products in T act on disjoint pairs. The complete singlet projector is
\[
\Pi_0=\frac{3I-\sum_{i<j}h_{ij}+T}{24}.
\tag{C6}
\]
One verification uses the three dimer projectors: P_(ij)=(I-h_ij)/4 and
sum_(three pairings) P_(ij)P_(kl)=3Pi_0/2. Expanding this equality gives C6. Alternatively C6 equals (J^2-2I)(J^2-6I)/12 and is an orthogonal rank-two projector annihilated by the total spin.

Direct substitution of C2 gives
\[
\begin{aligned}
O_x^{(2)}&=\frac{-h_{13}+h_{14}+h_{23}-h_{24}}{8\sqrt3},\\
O_x^{(4)}&=\frac{h_{13}h_{24}-h_{14}h_{23}}{8\sqrt3},\\
O_z^{(2)}&=\frac{-2(h_{12}+h_{34})+h_{13}+h_{14}+h_{23}+h_{24}}{24},\\
O_z^{(4)}&=\frac{2h_{12}h_{34}-h_{13}h_{24}-h_{14}h_{23}}{24},\\
O_y&=\frac{D_{123}-D_{124}+D_{134}-D_{234}}{8\sqrt3}.
\end{aligned}
\tag{C7}
\]
Here O_x=O_x^(2)+O_x^(4), O_z=O_z^(2)+O_z^(4); the superscript denotes exact Pauli weight. Hilbert–Schmidt orthogonality of different Pauli words gives
\[
\operatorname{Tr}(O_x^{(2)})^2=\operatorname{Tr}(O_z^{(2)})^2
=\operatorname{Tr}(O_x^{(4)})^2=\operatorname{Tr}(O_z^{(4)})^2=1,
\quad\operatorname{Tr}O_y^2=2.
\tag{C8}
\]
The baseline Pi_0/2 is orthogonal, weight by weight, to each O_alpha. For example its weight-two component is -(sum h_ij)/48, whose pairing with O_z^(2) vanishes because -2-2+1+1+1+1=0. The corresponding sum for O_x^(2) is -1+1+1-1=0. The weight-four statement follows by the same Pauli expansion, or permutation symmetry within the real two-dimensional exchange representation.

Hence a precise full-p response prediction is
\[
\Phi_p(O_y)=\lambda^3O_y,\qquad
\Phi_p(O_{x,z})=\lambda^2O_{x,z}^{(2)}+\lambda^4O_{x,z}^{(4)},
\quad \Phi_p=\mathcal N_p^{\otimes4}.
\tag{C9}
\]
For all 0<p<3/4 and 0<r<1,
\[
\operatorname{Tr}B_z^2-\operatorname{Tr}B_y^2
=\frac{r^2}{4}\lambda^4(1-\lambda^2)^2>0.
\tag{C10}
\]
This distinction is physical Pauli degree (exchange versus chirality), not an input-spectrum effect. It does not by itself fix the sign of a von Neumann leakage difference, since Bob and the complete environment both change.

## C3. A stronger discrimination: x and z have all ordinary quadratic enumerators equal

For any n-qubit density matrix rho define the ordinary weight enumerator
\[
A_w(\rho)=\sum_{|P|=w}|\operatorname{Tr}(\rho P)|^2,
\qquad A_\rho(z)=\sum_{w=0}^n A_w(\rho)z^w.
\tag{C11}
\]
This is the unnormalized Rains/Shor–Laflamme A enumerator, evaluated at the operator pair (rho,rho). C6–C8 give the exact profiles
\[
\begin{array}{c|ccccc}
 &A_0&A_1&A_2&A_3&A_4\\\hline
\rho_x(r),\rho_z(r)&1&0&2+4r^2&0&5+4r^2\\
\rho_y(r)&1&0&2&8r^2&5.
\end{array}
\tag{C12}
\]
For example A_w=16 Tr[(rho^(w))^2]; the baseline squared norms are 1/16,1/8,5/16 at weights 0,2,4. Adding rO_x/2 or rO_z/2 adds r^2/4 at both weights 2 and 4 and has no cross term. At r=1/2,
\[
\boxed{A_{\rho_x}(z)=A_{\rho_z}(z)=1+3z^2+6z^4.}
\tag{C13}
\]

The other ordinary quadratic enumerator is
\[
B_w(\rho)=\sum_{|P|=w}\operatorname{Tr}(\rho P\rho P).
\tag{C14}
\]
It also agrees for x,z. A self-contained proof is useful. Expand rho=2^(-n)sum_Q r_Q Q. Conjugating Q by P contributes a sign s(P,Q). Orthogonality gives
\[
\operatorname{Tr}(\rho P\rho P)=2^{-n}\sum_Q r_Q^2s(P,Q).
\]
At a site with Q=I, summing P weighted by x for identity and y otherwise gives x+3y; at a nonidentity site it gives x-y. Consequently
\[
B_\rho(x,y)=2^{-n}A_\rho(x+3y,x-y).
\tag{C15}
\]
Thus equality of A implies equality of B. This is the ordinary MacWilliams relation for arbitrary operators; it does not require a flat code projector. Position/axis-resolved complete enumerators, higher traces and the full compressed error matrices are not asserted equal.

## C4. The entire Bob and environment purity curves coincide

First Pauli orthogonality and C1 imply, for any input rho,
\[
\operatorname{Tr}[\mathcal N_p^{\otimes n}(\rho)]^2
=2^{-n}\sum_w A_w(\rho)\lambda^{2w}.
\tag{C16}
\]
For x,z this is the same function of p:
\[
\boxed{\operatorname{Tr}B_x^2=\operatorname{Tr}B_z^2
=\frac{1+(2+4r^2)\lambda^4+(5+4r^2)\lambda^8}{16}.}
\tag{C17}
\]

For the actual full Pauli complement, with w_P the physical iid error probabilities,
\[
(E_\rho)_{PQ}=\sqrt{w_Pw_Q}\operatorname{Tr}(\rho Q^\dagger P),
\]
and therefore
\[
\operatorname{Tr}E_\rho^2
=\sum_{P,Q}w_Pw_Q|\operatorname{Tr}(\rho Q^\dagger P)|^2.
\tag{C18}
\]
Ignore only irrelevant Pauli phases in labeling Q^dagger P. On one site the difference error is identity with probability
\[
a=(1-p)^2+p^2/3,
\]
and each specified nonidentity Pauli with probability
\[
b=2p(1-p)/3+2p^2/9.
\tag{C19}
\]
The differences remain iid. Equation C18 becomes
\[
\operatorname{Tr}E_\rho^2=\sum_w A_w(\rho)a^{n-w}b^w.
\tag{C20}
\]
Thus the genuine environment, retaining the full reference purification, has
\[
\boxed{\operatorname{Tr}E_x^2=\operatorname{Tr}E_z^2
=a^4+(2+4r^2)a^2b^2+(5+4r^2)b^4.}
\tag{C21}
\]
In particular the two whole receiver/environment Rényi-two noise-response curves agree for every physical p, not only at the finite certification point. Their equality does not determine the von Neumann entropy difference.

## C5. Output total-spin probabilities contain no input-orientation information

For general even n, let Pi_J be the projector onto total output spin J, and let U_pi denote a physical permutation. The actual iid channel commutes with every permutation, and Pi_J commutes with every permutation. Hence
\[
X_J=V_n^\dagger(\mathcal N_p^{\otimes n})^\dagger(\Pi_J)V_n
\]
commutes with the irreducible S_n representation (n/2,n/2) on the entire A_n. Schur's lemma gives X_J=q_J(n,p) I_(A_n). It follows that
\[
\boxed{\Pr_\tau(J)=\operatorname{Tr}[\Pi_J K_{n,p}(\tau)]=q_J(n,p)
\quad\text{for every lawful }\tau.}
\tag{C22}
\]
This does not say conditional multiplicity states are equal. On the contrary, the conditional multiplicity states carry the input dependence. In the four-spin p0=1/16 certificate,
\[
(q_0,q_1,q_2)=\frac1{331776}(257578,71553,2645).
\tag{C23}
\]
The carrier distributions match not as an accidental feature of two chosen inputs, but for the entire singlet input domain.

## C6. Exact physical entropy calculation and finite certificate

Take r=1/2 and p0=1/16. The reference has dimension two. Convenient full purifications are
\[
\begin{aligned}
|\psi_z\rangle&=\frac{\sqrt3}{2}|0\rangle_R|a\rangle+\frac12|1\rangle_R|b\rangle,\\
|\psi_x\rangle&=\frac{\sqrt3}{2}|0\rangle_R\frac{|a\rangle+|b\rangle}{\sqrt2}
+\frac12|1\rangle_R\frac{|a\rangle-|b\rangle}{\sqrt2},\\
|\psi_y\rangle&=\frac{\sqrt3}{2}|0\rangle_R\frac{|a\rangle+i|b\rangle}{\sqrt2}
+\frac12|1\rangle_R\frac{|a\rangle-i|b\rangle}{\sqrt2}.
\end{aligned}
\tag{C24}
\]
Apply the real physical N_p on each of the four B sites, leaving R unchanged. With q=2p/3 the exact entry update at a bit position j is
\[
M'_{uv}=\begin{cases}
(1-q)M_{uv}+qM_{u\oplus2^j,v\oplus2^j},&u_j=v_j,\\
(1-2q)M_{uv},&u_j\ne v_j.
\end{cases}
\tag{C25}
\]
It works for both B and RB because the reference bit is never flipped. All entries lie in Q(sqrt3,i); no square root of two remains after the outer product.

SU(2) invariance block diagonalizes the receiver as spin 0/1/2 carriers with multiplicities 2,3,1. The RB state is invariant only on B, so the corresponding multiplicity block sizes are 4,6,2. One can recover each block from the physical magnetization-zero basis of six bit strings (Hamming weight two), without an irrational Clebsch–Gordan basis. Let J_+ map that basis to weight-one strings, with a unit entry exactly when one bit is flipped. Then
\[
J^2=J_+^TJ_+,\quad
P_0=(J^2-2I)(J^2-6I)/12,\quad
P_1=-J^2(J^2-6I)/8,\quad
P_2=J^2(J^2-2I)/24.
\tag{C26}
\]
Take rational independent columns C_J of P_J and L_J=(C_J^TC_J)^(-1)C_J^T. For an invariant block M, L_J M C_J is similar to its true orthonormal-basis block; C_J(L_J M C_J)=M C_J certifies the invariant range. For RB replace C_J by I_R tensor C_J. Every eigenvalue from the J block occurs with carrier multiplicity 2J+1 in the physical matrix.

The exact resulting factor polynomials, with all multiplicities, are in `exact_four_spectra.json`. For clarity, the x/z spin-zero and spin-two RB factors agree; their distinction lies in the spin-one multiplicity spectrum. The x spin-one receiver block has factors
\[
(995328x-23851)
(990677827584x^2-47479136256x+475929133),
\tag{C27}
\]
whereas the z block has
\[
(995328x-12719)(995328x-29417)^2.
\tag{C28}
\]
These expressions denote products; overall leading constants do not affect roots. The x spin-one RB block has the factors
\[
\begin{aligned}
&1761205026816x^2-42203676672x+24394835,\\
&3101843146481947279097856x^4-148658655009687107272704x^3\\
&\qquad+1576077556856748244992x^2-2059103457613578240x+595107974677225.
\end{aligned}
\tag{C29}
\]
The z spin-one RB factors are
\[
\begin{aligned}
&(442368x-529)(3981312x-46115)\\
&\quad\times(1761205026816x^2-52052557824x+24394835)^2.
\end{aligned}
\tag{C30}
\]
Each of these spin-one roots has an additional physical carrier multiplicity three. The data file supplies the remaining factors rather than omitting them from the entropy.

There are two independent exact replays, both using only the Python standard library:

1. `verify_exact_four.py` rebuilds C24–C26 using an explicit Q(sqrt3,i) field, applies C25, verifies carrier invariant ranges, computes all 18 characteristic polynomials by the Faddeev recurrence, and compares them with the factors. It also recomputes all Pauli A_w coefficients exactly. PASS.
2. `certify_four_entropy.py` isolates every root with rational square-root brackets or a rational Sturm chain. It then bounds logarithms using, for 1<=z<=2 and u=(z-1)/(z+1),
\[
\ln z=2\sum_{j=0}^{N-1}\frac{u^{2j+1}}{2j+1}+R_N,
\qquad0\le R_N\le\frac{2u^{2N+1}}{(2N+1)(1-u^2)}.
\tag{C31}
\]
Scaling a rational argument by an exact power of two reduces it to [1,2]; ln2 is bounded by the same formula. The implementation uses N=48, interval arithmetic, and outward rational rounding. No floating logarithm or numerical eigensolver enters a certificate assertion. PASS.

The exact score intervals are
\[
\begin{array}{c|cc}
&\text{lower}&\text{upper}\\\hline
t_x&0.303591124247&0.303591124248\\
t_y&0.304052894204&0.304052894205\\
t_z&0.302873341368&0.302873341369
\end{array}
\tag{C32}
\]
Every displayed decimal endpoint is a terminating rational bound. Most importantly, direct interval evaluation of the differences gives
\[
\boxed{0.000717782879<t_x-t_z<0.000717782880,}
\tag{C33}
\]
\[
0.001179552836<t_y-t_z<0.001179552837.
\tag{C34}
\]
By the equal input entropies in C3,
\[
I(R:E)_z-I(R:E)_x=(t_x-t_z)/2>0.
\tag{C35}
\]
All three inputs have strictly positive score greater than 3/10. This avoids pure-input zero-score trivialities, but does not prove any is near optimal. The optional SymPy 1.14 generator `exact_four.py` is convenience only; it is not needed by either exact replay.

## C7. A finite difference becomes a universal all-blocklength obstruction

For a positive integer ell, tensor products of singlets give a lawful isometry
\[
J_\ell:A_4^{\otimes\ell}\hookrightarrow A_{4\ell}.
\tag{C36}
\]
Define sigma_alpha,ell=J_ell tau_alpha(1/2)^(tensor ell) J_ell^dagger. These two inputs occupy the same lawful subspace, have the same full spectrum including zeros, and have nonzero eigenvalues that are products of ell factors 3/4 or 1/4. Their physical states are exactly rho_alpha^(tensor ell), not an arbitrary state outside A_(4ell).

The real channel and a product full purification factor across the ell four-spin blocks. Entropy additivity yields
\[
t_{K_{4\ell,p_0}}(\sigma_{x,\ell})-
t_{K_{4\ell,p_0}}(\sigma_{z,\ell})
=\ell\Delta,\qquad\Delta=t_x-t_z>0.
\tag{C37}
\]
Their ordinary Pauli enumerator is also exactly equal:
\[
A_{\rho_x^{\otimes\ell}}(z)=A_{\rho_z^{\otimes\ell}}(z)
=(1+3z^2+6z^4)^\ell.
\tag{C38}
\]
This follows by factoring Tr[(rho tensor eta)(P tensor Q)] and convolving weights. B enumerators agree by C15. The entire Bob and environment purity curves agree by C16 and C20; the total output-spin probabilities agree by C22. Each single-site physical/environment marginal agrees as well.

Let M_n(rho) contain any selection or all of the following retained data: the input spectrum, all ordinary A_w,B_w, all one-site marginals, all total-spin probabilities, and the whole pair of receiver/environment purity-versus-p curves. Let F_n be any deterministic function of this data. Then
\[
M_{4\ell}(\rho_x^{\otimes\ell})=M_{4\ell}(\rho_z^{\otimes\ell}).
\]
If F has uniform score reconstruction error epsilon_n, the triangle inequality gives
\[
\ell\Delta
\le |t_x^{(\ell)}-F_{4\ell}(M)|+|F_{4\ell}(M)-t_z^{(\ell)}|
\le2\epsilon_{4\ell}.
\]
Therefore
\[
\boxed{\sup_{\rho\text{ lawful}}|t_{K_{4\ell,p_0}}(\rho)-F_{4\ell}(M_{4\ell}(\rho))|
\ge\frac{\ell\Delta}{2},\qquad
\frac{\epsilon_{4\ell}}{4\ell}\ge\frac\Delta8>0.}
\tag{C39}
\]
The analogous leakage reconstruction error is at least ell Delta/4. If an interval based only on M is required to enclose every input score, its width must be at least ell Delta. This is a certified extensive failure of universal o(n) reconstruction from these data.

Scope is essential. C39 does not rule out a conservative upper bound depending on M, a proof restricted to certified nearmaximizers, or an inequality with extra nonquadratic structure/large quantum memory. The paired inputs are positive-score high-rank examples (rank 2^ell), not certified near optimal. No quantitative barrier for the optimized a_n or G_n follows from C39 alone. In a two-block application one may take two lawful A_(4ell) blocks; C36 concerns a single admissible singlet block and never replaces A_n tensor A_n by all A_(2n).

In fact the inherited operational limit and the standard hashing lower bound prove these particular product families are asymptotically linearly suboptimal. At p0=1/16, h_4(p0)<1/2, so R(p0)>1/2, whereas C32 gives t(sigma_alpha,ell)/(4ell)<0.077. Thus the asymptotic optimized deficit exceeds (1/2-0.077)n. This uses the inherited limit and gives no effective singlet blocklength threshold. It further clarifies why the global reconstruction counterexample is not an attack on a nearmax-only hypothesis.

## C8. Independent audit of the three-fragment multiplicity mechanism

The mechanism and response branches proposed the following general filter. We independently verify it here.

For a k-qubit physical subsystem Q, dimension d=2^k, let rho_RQ be arbitrary, with R of any dimension and not necessarily a purification of Q. For a full positive Pauli law w on d^2 Pauli strings, the canonical complement state satisfies
\[
[\rho_{RE}(w)]_{PQ}=\sqrt{w_Pw_Q}\operatorname{Tr}_Q[(I_R\otimes Q^\dagger P)\rho_{RQ}].
\tag{C40}
\]
For the uniform law u_P=1/d^2, define D_w=diag(d sqrt(w_P)). Then
\[
\rho_{RE}(w)=(I_R\otimes D_w)\rho_{RE}(u)(I_R\otimes D_w).
\tag{C41}
\]
At the uniform law Bob is completely depolarized. There exists a fixed environment unitary U, independent of rho, that identifies its Stinespring complement with
\[
\rho_{RE}(u)\simeq \rho_{RQ}\otimes I_d/d.
\tag{C42}
\]
For completeness, a dilation of the completely depolarizing channel is |psi>_Q -> |Phi_d>_(B,F) tensor |psi>_G. Its d^2 Kraus operators are matrix units divided by sqrt(d), while the uniform-Pauli dilation uses the Hilbert–Schmidt-orthonormal Pauli basis divided by d. A unitary basis change of these Kraus families gives C42. It is a change of environment coordinates, not disposal of an environment.

Because D_w is invertible and local on E, separability and PPT are equivalent before and after C41: positive congruence preserves positivity of the R partial transpose; applying a rescaled D_w^(-1) gives the converse. Both congruences can be scaled to CP trace-nonincreasing local filters. Thus
\[
\rho_{RE}(w)\text{ is separable/PPT/NPT}
\Longleftrightarrow
\rho_{RQ}\text{ has the same respective property}.
\tag{C43}
\]
This includes full reference correlations, not only the environment marginal.

The concrete physical filter
\[
F_w=\operatorname{diag}\sqrt{w_{\min}/w_P},\qquad F_w^\dagger F_w\le I,
\]
succeeds with input-independent probability
\[
s=d^2w_{\min},\qquad
(I_R\otimes F_w)\rho_{RE}(w)(I_R\otimes F_w)
=s\rho_{RE}(u).
\tag{C44}
\]
For iid N_p with 0<p<1/4, w_min=(p/3)^k, so s=(4p/3)^k. Let N denote negativity, N(X)=(||X^(T_R)||_1-TrX)/2 for a positive possibly subnormalized X. Completing F_w to a trace-preserving flagged local instrument and using trace-norm contractivity on the partial transpose gives
\[
\boxed{N(\rho_{RE}(w))\ge(4p/3)^kN(\rho_{RQ}).}
\tag{C45}
\]
No conditional success normalization is mistaken for unconditional gain: the probability s is explicitly paid. The exponential cost in k is precisely why this does not solve a fixed-density capacity converse.

## C9. Exact quantum onset and the complete-singlet three-site coefficient

For a global singlet input with full reference, the physical state on a k-site subset S obeys
\[
\rho_{RQ_S}=\bigoplus_j \frac{I_{2j+1}}{2j+1}\otimes X^{(j)}_{R M_{k,j}},
\tag{C46}
\]
because collective SU(2) acts trivially on the global singlet and hence its reduced joint reference state commutes with each local representation. For k=1 only j=1/2 with multiplicity one occurs; rho_RQ1=rho_R tensor I/2, giving I(R:E_1)=0. For k=2, j=0 and j=1 both have multiplicity one, so C46 is a classical j mixture of product R/carrier states and is separable. Applying the actual local complementary maps gives separable R:E_S for |S|<=2 at every lawful input.

For k=3 the j=1/2 multiplicity is two. With n=4 and Omega_4=I_(A4)/2, a local change of the three-spin Schur basis identifies
\[
\rho_{RQ_{123}}\simeq |\Phi_2\rangle\langle\Phi_2|_{R,M}\otimes I_2/2,
\qquad N(\rho_{RQ_{123}})=1/2.
\tag{C47}
\]
This follows directly by coupling the three-spin carrier to the fourth spin into the unique singlet, while the two-dimensional multiplicity remains perfectly entangled with R. C45 yields actual NPT at all p>0, even for the reduced physical environment on only three sites:
\[
N(R:E_{123})_{\Omega_4}\ge\tfrac12(4p/3)^3.
\tag{C48}
\]
The rest of the environment may be traced out in this test; local operations on the complementary physical sites do not change the RQ_S marginal. Thus three sites is the first possible entanglement-carrying environment fragment, not simply the first classical information-carrying fragment.

For the complete uniform Omega_n=I_(A_n)/d_n, d_n=Cat_(n/2), the exact physical three-site negativity can also be computed. Across the bipartition 3 | n-3,
\[
A_n\cong\bigoplus_{j=1/2,3/2}M_{3,j}\otimes M_{n-3,j},\quad
m_{3,1/2}=2,\quad m_{3,3/2}=1.
\]
The reference purification has orthogonal j and remaining-multiplicity sectors. In the j=1/2 branch it is maximally entangled with the local two-dimensional multiplicity, while the j=3/2 branch is separable. The branch probability is 2m_(n-3,1/2)/d_n, and a normalized two-dimensional maximally entangled pair has negativity 1/2. Therefore
\[
\boxed{N(\rho_{RQ_{123}})_{\Omega_n}
=\frac{m_{n-3,1/2}}{d_n}
=\frac{n+2}{4(n-1)}\longrightarrow\frac14.}
\tag{C49}
\]
To verify the last equality, write n=2m:
\[
m_{2m-3,1/2}=\binom{2m-3}{m-2}-\binom{2m-3}{m-3}
=\frac2m\binom{2m-3}{m-2},\quad
d_n=\frac1{m+1}\binom{2m}{m},
\]
whose ratio is (m+1)/(2(2m-1)). Thus for all even n>=4,
\[
\boxed{N(R:E_{123})_{\Omega_n}\ge (4p/3)^3\frac{n+2}{4(n-1)}
\ge\frac14(4p/3)^3.}
\tag{C50}
\]
This remains a fixed-fragment entanglement statement. It does not bound I(R:E^n) from below extensively on unknown nearoptimal inputs, and does not prove a complement quantum capacity or an optimized additivity gap.

## C10. Implications and explicit remaining gap

The finite singlet calculation becomes a full-size method obstruction because its product embedding preserves exactly the proposed retained data while the target separates linearly. Therefore a successful reduction needs either information beyond ordinary quadratic error geometry, a mechanism that quantitatively excludes these states from the class it studies, or an inequality that remains valid with the unresolved quantum multiplicity/reference structure still present.

The fragment result explains why scalar spin labels suffice at one and two physical sites and cease to describe all quantum correlations at three. It does not require that a future proof compress all quantum memory to a small classical history. A complete inequality uniform over an arbitrary auxiliary quantum system is still a possible route.

Neither C39 nor C50 is the missing final converse. The next missing bridge remains a relation, on the actual maximizing or rigorously containing class, between the lawful noise-response structure and a common-local comparison or a directly integrable entropy bound, with an effective sublinear/fusion budget. No such quantitative bridge is proved in this branch.

## C11. The obstruction persists on an explicit noise interval

The finite exact point is not an assertion that only one exceptional noise value fails. Use the all-input response inequality independently proved in D3 (and audited in `CROSS_AUDIT.md`): for every fixed physical L-qubit input,
\[
|t_p(\rho)-t_q(\rho)|\le2L|h_4(p)-h_4(q)|.
\tag{C51}
\]
It follows by the exact identity ell_p=H_p-c-D_E(p)+D_B(p), Bob's relative-entropy contraction, and the reverse environmental contraction supplied by a real sequential dilation. In this application L=4.

Let
\[
J=\left[\frac1{16}-2^{-18},\frac1{16}+2^{-18}\right].
\tag{C52}
\]
This interval is contained in [1/20,1/8]. On that larger interval,
\[
0<h_4'(p)=\log_2\frac{3(1-p)}p\le\log_2 57<6.
\tag{C53}
\]
For every p in J, equation C51 bounds the variation of the x/z difference by
\[
|\Delta(p)-\Delta(p_0)|\le16|h_4(p)-h_4(p_0)|
\le96\cdot2^{-18}=\frac3{8192}.
\tag{C54}
\]
Together with C33 this yields the rational bound
\[
\boxed{\Delta(p)>\frac{35}{100000}\quad\text{for every }p\in J.}
\tag{C55}
\]
Indeed 0.000717782879-3/8192>0.00035. Each score varies by at most 48*2^(-18)=3/16384, so C32 also gives t_x(p),t_z(p)>3/10 throughout J. All equality-of-retained-data claims hold for every p already. Consequently the product family and the extensive reconstruction obstruction C39 are uniform on this explicit compact interval, with Delta replaced by 35/100000. This is not a universal capacity statement over the whole project's noise range; it is an effective open-interval method obstruction.

## C12. The same paid filter gives actual mutual-information lower bounds

Complete C44 to a trace-preserving local instrument by adjoining the failure Kraus operator sqrt(I-F_w^dagger F_w), and retain its classical outcome Z. On success, change environment coordinates as in C42. The success R marginal is s rho_R, and the failure R marginal is (1-s)rho_R, because C44 is input independent as a completely positive map on the joint reference. Hence I(R:Z)=0. Mutual information for a classical flag and data processing give
\[
\begin{aligned}
I(R:E(w))&\ge I(R:ZE')\\
&=I(R:Z)+sI(R:E'\mid Z=\mathrm{success})
+(1-s)I(R:E'\mid Z=\mathrm{failure})\\
&\ge sI(R:Q).
\end{aligned}
\tag{C56}
\]
Thus for an actual k-site reduced environment and any global input,
\[
\boxed{I(R:E_S)\ge (4p/3)^k I(R:Q_S).}
\tag{C57}
\]
No success normalization is omitted and no environment is freely removed. This bound, like C45, becomes exponentially small with a growing subset size.

For the complete uniform Omega_n, let m_(k,j) denote the spin multiplicity of k physical sites. In the Schur decomposition across S|S^c, the classical sector probabilities are
\[
q_j=\frac{m_{k,j}m_{n-k,j}}{d_n}.
\]
The Q_S marginal has entropy H(q)+sum_j q_j[log(2j+1)+log m_(k,j)], and the complementary physical marginal has the analogous formula with m_(n-k,j). Since RQ_S has the latter entropy by global purity,
\[
\begin{aligned}
I(R:Q_S)&=\log d_n+\sum_jq_j\log\frac{m_{k,j}}{m_{n-k,j}}\\
&=H(q)+2\sum_jq_j\log m_{k,j}.
\end{aligned}
\tag{C58}
\]
The last equality follows from log q_j=log m_(k,j)+log m_(n-k,j)-log d_n; zero-probability sectors are omitted.

Set c_n=(n+2)/(4(n-1)) for even n>=4. For k=2, the two local multiplicities are both one and the j=0 probability is Cat_(n/2-1)/Cat_(n/2)=c_n. Thus
\[
I(R:Q_{12})=h_2(c_n),\qquad
\boxed{I(R:E_{12})\ge(4p/3)^2 h_2(c_n)>0.}
\tag{C59}
\]
The same actual two-site joint state is separable by C9, so this is a classical-information onset, not an entanglement onset.

For k=3, q_(1/2)=2c_n and the corresponding local multiplicity is two, while the other is one. Therefore
\[
I(R:Q_{123})=h_2(2c_n)+4c_n\ge2,
\qquad
\boxed{I(R:E_{123})\ge2(4p/3)^3.}
\tag{C60}
\]
The inequality uses 2c_n in [1/2,1], and the concavity of h_2(x)+2x, whose values at both endpoints are two. Alongside C50, this gives a quantitative progression on the actual full-singlet sequence: each one-site environment is decoupled, two-site environments already have nonzero separable correlations, and three-site environments admit NPT reference correlations. Overlapping fragments cannot simply have their information or negativities added. These exact fragment facts do not supply an extensive bound on unknown nearoptimal inputs.

## C13. Where the missing spectral information first appears

The x/z distinction can be located analytically, rather than attributed only to a certified entropy number. Define, for the same lambda=1-4p/3 and 0<r<1,
\[
a_0=\frac{1+2\lambda^2+5\lambda^4}{16},\quad
a_1=\frac{3+2\lambda^2-5\lambda^4}{48},\quad
a_2=\frac{(1-\lambda^2)^2}{16},\quad
d=\frac{r\lambda^2(1-\lambda^2)}{12}.
\tag{C61}
\]
The receiver spectra for every 0<p<3/4 are
\[
\begin{array}{c|c|c|c}
\text{sector}&x&z&\text{physical repetition}\\\hline
J=0&a_0\pm r(\lambda^2+\lambda^4)/4&a_0\pm r(\lambda^2+\lambda^4)/4&1\\
J=1&a_1,\ a_1\pm\sqrt3d&a_1-2d,\ a_1+d,\ a_1+d&3\\
J=2&a_2&a_2&5
\end{array}
\tag{C62}
\]
To derive this, C6 makes the baseline Pi_0/2 equal I/16-H/48+T/48 with H=sum h_ij. On J=0,1,2 the eigenvalues of H are -6,-2,6, and the corresponding T values are 15,-5,3, respectively. Applying the Pauli-degree multipliers gives a_0,a_1,a_2. The weight-two operators obey on J=0 the exact identities O_(x,z)^(2)=O_(x,z)/2, so their degree-four components have the same restriction. On J=1 their characteristic polynomials are
\[
\chi_{O_x^{(2)}|J=1}(u)=u^3-u/12,
\qquad
\chi_{O_z^{(2)}|J=1}(u)=u^3-u/12+1/108.
\tag{C63}
\]
These follow directly by restricting C7 to the rational J=1 basis in C26. `verify_exact_four.py` independently checks both characteristic polynomials and both J=0 identities in exact Q(sqrt3,i) arithmetic. Since O_(x,z) has zero restriction on J=1, its degree-four component there is the negative of its degree-two component. Scaling by r(lambda^2-lambda^4)/2 yields C62. All other sectors give the stated scalar baseline.

The two spin-one eigenvalue triples have equal sum and sum of squares. Their sum of cubes differs:
\[
\begin{aligned}
&[a_1^3+(a_1+\sqrt3d)^3+(a_1-\sqrt3d)^3]\\
&\quad-[(a_1-2d)^3+2(a_1+d)^3]=6d^3.
\end{aligned}
\]
Including the physical carrier factor three,
\[
\boxed{\operatorname{Tr}B_x^3-\operatorname{Tr}B_z^3=18d^3>0
\quad(0<p<3/4,\ 0<r<1).}
\tag{C64}
\]
Thus a precise missing degree of freedom is visible in the cubic multiplicity spectrum even though all quadratic noise responses coincide. C64 is a spectral diagnostic, not a statement that one cubic moment suffices universally. The full-reference entropy separation still uses the genuine environment spectrum and C33; a receiver-only third moment cannot replace that proof.
