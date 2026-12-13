# A branch: actual singlet structure, sharp erased-subsystem leakage, and a full-length one-error comparison

This branch does not prove the fixed-positive-noise tight rate or target (F). It proves an actual-singlet, all-input comparison for small error weight, a sharp obstruction to improving one of its ingredients, an exact multiplicity-channel decomposition, and a precise limit of the global-Pauli alias mechanism. All references and all quantum systems are retained. The results are self-contained reconstructions; no priority claim is made.

Throughout, information is in bits. Let \(n\) be even, \(A_n=M_{n,0}\), \(d_n=\operatorname{Cat}_{n/2}\), and \(V_n:A_n\to(\mathbb C^2)^{\otimes n}\) the complete singlet embedding. The actual joint domain remains \(A_n\otimes A_n\). A reference \(R\) purifies the complete logical input. A partial trace of an environment below is only an entropy calculation, not a free resource in the protocol.

## A1. Audit of the weight-flag reduction

For \(N_{n,k}=\binom nk3^k\), define
\[
\mathcal C_{n,k}(X)=N_{n,k}^{-1}\sum_{|P|=k}PV_nXV_n^\dagger P^\dagger,
\qquad
q_k=\binom nkp^k(1-p)^{n-k}.
\tag{A1}
\]
Each summand is an isometric channel and therefore \(\mathcal C_{n,k}\) is CPTP. Since a Pauli word of weight \(k\) has probability \((1-p)^{n-k}(p/3)^k\),
\[
K_{n,p}=\sum_kq_k\mathcal C_{n,k}.
\tag{A2}
\]
Introduce the auxiliary classical output
\[
\overline K_{n,p}(X)=\sum_kq_k\mathcal C_{n,k}(X)\otimes|k\rangle\langle k|_Z.
\tag{A3}
\]
For the actual full-reference output \(\omega_{RBZ}\), erasing \(Z\) gives the original output. Hence
\[
\begin{aligned}
t_{\overline K}(\tau)-t_K(\tau)
&=2[-S(R|BZ)_\omega+S(R|B)_\omega]\\
&=2I(R:Z|B)_\omega.
\end{aligned}
\tag{A4}
\]
Strong subadditivity gives nonnegativity. Because \(Z\) is classical, \(S(Z|RB)\ge0\), and
\[
I(R:Z|B)=S(Z|B)-S(Z|RB)\le S(Z|B)\le H(q).
\]
Thus
\[
0\le t_{\overline K}(\tau)-t_K(\tau)\le2H(q)\le2\log(n+1).
\tag{A5}
\]
The two entropies \(S(BZ)\) and \(S(RBZ)\) both contain the same direct-sum term \(H(q)\). It cancels, proving
\[
t_{\overline K}(\tau)=\sum_kq_kt_{\mathcal C_{n,k}}(\tau).
\tag{A6}
\]
For two blocks the tag law is \(q_kq_\ell\) for every, possibly entangled, input; its entropy is \(2H(q)\). If \(\overline a_n\) and \(\overline b_n^{(2)}\) are the tagged local and joint maxima, then
\[
0\le\overline a_n-a_n\le2H(q),\qquad
0\le\overline b_n^{(2)}-b_n^{(2)}\le4H(q),
\]
and therefore
\[
|\overline{\mathcal G}_n-\mathcal G_n|\le4H(q).
\tag{A7}
\]
No one of these statements equates the corresponding maximizers or gives shellwise positive Choi floors.

## A2. A zero-cost total-spin reduction which retains the logical multiplicities

The physical Schur--Weyl decomposition is
\[
(\mathbb C^2)^{\otimes n}
\cong\bigoplus_{j=0}^{n/2}\mathcal H_j\otimes M_{n,j},
\quad
\dim\mathcal H_j=2j+1,
\quad
m_{n,j}:=\dim M_{n,j}
=\binom n{n/2-j}-\binom n{n/2-j-1}.
\tag{A8}
\]
Collective \(SU(2)\) acts on \(\mathcal H_j\), and physical permutations act irreducibly on \(M_{n,j}\). In particular, \(A_n=M_{n,0}\) is the irreducible Specht representation of shape \((n/2,n/2)\).

The fixed-weight Stinespring isometry may be taken as
\[
W_k=N_{n,k}^{-1/2}\sum_{|P|=k}PV_n\otimes|P\rangle_E.
\tag{A9}
\]
Under a collective rotation each nonidentity Pauli transforms in the spin-one representation, with its support unchanged. Give \(E\) the contragredient error-word representation. Then \(W_k\) intertwines the trivial collective input action with the joint output action. The error representation decomposes under \(SU(2)\) as
\[
E_k\cong\bigoplus_{j=0}^{k}\mathcal H_j^*\otimes N_{k,j}.
\tag{A10}
\]
The spaces \(N_{k,j}\) retain every support and every representation multiplicity. For example their dimensions in this nonminimal environment are
\[
\dim N_{k,j}=\binom nk(c_{k,j}-c_{k,j+1}),
\qquad
c_{k,r}=[z^r](z^{-1}+1+z)^k.
\tag{A11}
\]
Some of these directions can be unused by \(W_k\); they are not discarded without an isometric identification of the actual support.

There is exactly one normalized invariant vector \(|\Omega_j\rangle\) in \(\mathcal H_j\otimes\mathcal H_j^*\). Its two marginals are \(I/(2j+1)\). Thus
\[
W_k=\bigoplus_j|\Omega_j\rangle\otimes T'_{k,j},
\qquad
T'_{k,j}:A_n\longrightarrow M_{n,j}\otimes N_{k,j}.
\tag{A12}
\]
Permutation covariance says that \((T'_{k,j})^\dagger T'_{k,j}\) commutes with the irreducible input action. Schur's lemma therefore gives
\[
(T'_{k,j})^\dagger T'_{k,j}=\gamma_{k,j}I_{A_n},
\qquad
\gamma_{k,j}\ge0,
\quad\sum_j\gamma_{k,j}=1.
\tag{A13}
\]
Consequently the total-spin outcome is independent of the input, including its reference. For \(\gamma_{k,j}>0\), let \(T_{k,j}=T'_{k,j}/\sqrt{\gamma_{k,j}}\), and define the complementary multiplicity channels
\[
\Phi_{k,j}=\operatorname{Tr}_{N_{k,j}}\operatorname{Ad}_{T_{k,j}},
\qquad
\Psi_{k,j}=\operatorname{Tr}_{M_{n,j}}\operatorname{Ad}_{T_{k,j}}.
\tag{A14}
\]
The two physical output states, with full reference untouched, have the respective forms
\[
\bigoplus_j\gamma_{k,j}\frac{I_{\mathcal H_j}}{2j+1}
\otimes(\operatorname{id}_R\otimes\Phi_{k,j})(\psi_{RA}),
\]
and the same expression with \(\Psi_{k,j}\). The carrier entropies and the classical sector entropy cancel exactly. Hence
\[
\boxed{t_{\mathcal C_{n,k}}(\tau)=\sum_j\gamma_{k,j}t_{\Phi_{k,j}}(\tau).}
\tag{A15}
\]
For two channels the sector law is \(\gamma_{k,j}\gamma_{\ell,h}\) even on a joint entangled input, so
\[
t_{\mathcal C_{n,k}\otimes\mathcal C_{n,\ell}}(\tau)
=\sum_{j,h}\gamma_{k,j}\gamma_{\ell,h}
t_{\Phi_{k,j}\otimes\Phi_{\ell,h}}(\tau).
\tag{A16}
\]
This is a lossless score identity, not an independent optimization over sectors. The logical multiplicities remain exponentially large. The semiclassical theorems for channels *between irreducible SU(2) carriers* do not directly evaluate the \(\Phi_{k,j}\), which act on these multiplicities.

## A3. Sharp reference leakage from a physical subset of a singlet

Let \(S\) be any physical subset of size \(k\), with complement \(T\). Write the local spin decompositions
\[
B_S=\bigoplus_j\mathcal H_j\otimes M_{k,j},\qquad
B_T=\bigoplus_j\mathcal H_j^*\otimes M_{n-k,j}.
\]
A total singlet can use only matched spins. Therefore the complete logical input has the unitary decomposition
\[
A_n\cong\bigoplus_j M_{k,j}\otimes M_{n-k,j}.
\tag{A17}
\]
The physical embedding pairs the two carriers into \(|\Omega_j\rangle\). For any purification of any input, tracing \(T\) gives
\[
\rho_{RB_S}
=\bigoplus_j q_j\frac{I_{\mathcal H_j}}{2j+1}\otimes\rho^{(j)}_{R M_{k,j}},
\tag{A18}
\]
where \(q_j\) may depend on the input. This form follows either from (A17), tracing the orthogonal carrier and multiplicity sectors of \(T\), or from collective invariance of \(RB_S\).

Introduce the sector label \(J\). The carrier is independent of \(R\) conditioned on \(J\), so the mutual-information chain rule gives
\[
\begin{aligned}
I(R:B_S)
&=I(R:J)+\sum_jq_j I(R:M_{k,j})_{\rho^{(j)}}\\
&\le H(q)+2\sum_jq_j\log m_{k,j}\\
&\le\log\sum_jm_{k,j}^2.
\end{aligned}
\tag{A19}
\]
The first bound uses classicality of \(J\), and the dimension bound \(I(R:M)\le2\log\dim M\). For the second, put \(z=\sum_jm_{k,j}^2\), \(r_j=m_{k,j}^2/z\); then its difference from \(\log z\) is exactly \(-D(q\Vert r)\).

The multiplicity identity is
\[
\sum_jm_{k,j}^2=\operatorname{Cat}_{k}=\frac1{k+1}\binom{2k}{k}.
\tag{A20}
\]
One proof is to count singlets in \(k+k\) spins using the matched-spin decomposition. An elementary check uses \(u_a=\binom ka-\binom k{a-1}\). The sequence is antisymmetric around \((k+1)/2\), and Vandermonde gives
\[
\begin{aligned}
2\sum_jm_{k,j}^2
&=\sum_{a=0}^{k+1}u_a^2\\
&=2\binom{2k}{k}-2\binom{2k}{k-1}
=\frac2{k+1}\binom{2k}{k}.
\end{aligned}
\]
Combining (A19)--(A20),
\[
\boxed{I(R:B_S)\le\log\operatorname{Cat}_k.}
\tag{A21}
\]
For \(k=1\), the right side is zero: every individual physical qubit is exactly decoupled from the complete logical reference. This also follows from \(V_n^\dagger\sigma_a^{(i)}V_n=0\).

### Sharpness, including a high-rank input construction

Assume \(n\ge2k\). Then \(M_{n-k,j}\ne0\) for every spin present in \(k\) sites. Choose a unit vector \(|v_j\rangle\) in each of these complementary multiplicity spaces, set
\[
q_j=m_{k,j}^2/\operatorname{Cat}_k,
\qquad
\tau_{\mathrm{er}}=\bigoplus_jq_j\frac{I_{M_{k,j}}}{m_{k,j}}\otimes|v_j\rangle\langle v_j|.
\tag{A22}
\]
A full purification consists of an orthogonal reference label \(j\), a maximally entangled pair between \(R_j\) and \(M_{k,j}\), the fixed complementary multiplicity vector, and the physical singlet carrier \(|\Omega_j\rangle\). Both inequalities in (A19) are equalities. Explicitly,
\[
\begin{aligned}
S(R)&=H(q)+\sum_jq_j\log m_{k,j},\\
S(B_S)&=H(q)+\sum_jq_j[\log(2j+1)+\log m_{k,j}],\\
S(B_T)&=H(q)+\sum_jq_j\log(2j+1),
\end{aligned}
\]
so
\[
I(R:B_S)=H(q)+2\sum_jq_j\log m_{k,j}=\log\operatorname{Cat}_k.
\tag{A23}
\]
The input rank is \(\sum_jm_{k,j}=\binom k{\lfloor k/2\rfloor}\), which is exponential when \(k\) grows linearly. Stirling's formula gives
\[
\log\operatorname{Cat}_k=2k-\tfrac32\log k-\tfrac12\log\pi+O(k^{-1}).
\tag{A24}
\]
Thus the singlet constraint alone does not make an erased positive-fraction subset have sublinear reference leakage. This family is not asserted to be a nearoptimizer of the main noisy channel and does not refute target (F).

## A4. A finite, explicit, all-input local comparison for fixed error weight

Let \(\mathcal T=(\operatorname{Ad}_X+\operatorname{Ad}_Y+\operatorname{Ad}_Z)/3\). For a known subset \(S\), apply \(\mathcal T\) on those \(k\) sites and the identity on the others; call the resulting input-restricted channel \(\mathcal D_S\). The average of \(\mathcal D_S\) over all size-\(k\) subsets is exactly \(\mathcal C_{n,k}\).

Discarding the noisy output sites of \(\mathcal D_S\) gives the erasure-to-complement channel \(\mathcal E_S=\operatorname{Tr}_S\operatorname{Ad}_{V_n}\), since each \(\mathcal T\) is trace preserving. By coherent-information data processing,
\[
I_c(\tau,\mathcal D_S)\ge I_c(\tau,\mathcal E_S)
=S(\tau)-I(R:B_S).
\tag{A25}
\]
The equality uses purity of \(RB_SB_T\). Hence (A21) gives
\[
t_{\mathcal D_S}(\tau)\ge S(\tau)-2\log\operatorname{Cat}_k.
\tag{A26}
\]
Reveal the error-location set as a classical tag \(L\), of entropy \(\log\binom nk\). The tagged score is the average of (A26); forgetting this tag costs at most \(2H(L)\) by (A4). Therefore, for every input,
\[
\boxed{
S(\tau)-2\log\left[\binom nk\operatorname{Cat}_k\right]
\le t_{\mathcal C_{n,k}}(\tau)\le S(\tau).
}
\tag{A27}
\]
Equivalently, the true complete-reference environment leakage obeys
\[
I(R:E_k)\le\log\left[\binom nk\operatorname{Cat}_k\right].
\tag{A28}
\]
The location tag is only a comparison tool; its entire entropy cost was paid. No individual Pauli-axis tag was provided for free.

Let \(\Omega_n=I_{A_n}/d_n\). Applying (A27) to this explicit lawful input and using \(t_{\mathcal C_{n,k}^{\otimes2}}(\tau)\le S(\tau)\le2\log d_n\), we obtain the all-input finite comparison
\[
\boxed{
t_{\mathcal C_{n,k}^{\otimes2}}(\tau)
\le2t_{\mathcal C_{n,k}}(\Omega_n)
 +4\log\left[\binom nk\operatorname{Cat}_k\right].
}
\tag{A29}
\]
This supplies actual local comparison inputs, not an unknown local optimum. It holds on all mixed inputs and hence on all relevant maximal or high-rank inputs.

For \(k=1\), it gives the effective residual \(4\log n\). More generally,
\[
4\log\left[\binom nk\operatorname{Cat}_k\right]
\le4k\log(en/k)+8k.
\tag{A30}
\]
Thus \(k=O(n^{1-\alpha}/\log n)\) yields an explicit power-small normalized residual. This is a vanishing-noise scaling, not the original fixed-positive-\(p\) task.

If \(k/n\to p\in(0,1/4)\), then
\[
\frac4n\log\left[\binom nk\operatorname{Cat}_k\right]
\longrightarrow4[h_2(p)+2p]>0.
\tag{A31}
\]
Consequently (A29) does not close the actual central shell \(k\simeq np\). The sharpness of (A21) prevents a universal replacement of its erased-subset leakage by \(o(n)\); it does not exclude a more refined signed comparison or a restriction to unpaid maximizers.

## A5. The one-error shell: exact environment, a sharper all-input comparison, and PPT structure

Write \(U_{ij}=V_n^\dagger\operatorname{SWAP}_{ij}V_n\). The Kraus operators of \(\mathcal C_{n,1}\) are \(\sigma_a^{(i)}V_n/\sqrt{3n}\). On a singlet, rank-one rotation tensors have zero compression, and rank-two tensors have only the scalar part. Thus
\[
V_n^\dagger\sigma_a^{(i)}\sigma_b^{(j)}V_n
=\begin{cases}
\delta_{ab}I,&i=j,\\
\delta_{ab}(2U_{ij}-I)/3,&i\ne j.
\end{cases}
\tag{A32}
\]
For the second line, the scalar is identified by summing over \(a=b\) and using \(\boldsymbol\sigma_i\cdot\boldsymbol\sigma_j=2\operatorname{SWAP}_{ij}-I\).

After permuting the environment factors, the actual complement is
\[
\mathcal C_{n,1}^c(\tau)=\frac{I_3}{3}\otimes e_n(\tau),
\quad
[e_n(\tau)]_{ii}=1/n,
\quad
[e_n(\tau)]_{ij}=\frac{2\operatorname{Tr}(\tau U_{ij})-1}{3n}
\ (i\ne j).
\tag{A33}
\]
The formula extends linearly, replacing constants by \(\operatorname{Tr}X\) for an arbitrary operator \(X\). Because \(\sum_i\sigma_a^{(i)}V_n=0\), the all-ones site vector lies in the kernel of \(e_n(X)\) for every \(X\). Its support lies in the standard \(S_n\) representation of dimension \(n-1\).

At \(\Omega_n\), permutation covariance makes this state scalar on the standard representation, and its trace is one. Therefore
\[
e_n(\Omega_n)=P_{\mathrm{std}}/(n-1).
\tag{A34}
\]
Only total spin one occurs at Bob. At \(\Omega_n\), covariance makes Bob uniform on the entire spin-one subspace of dimension \(3m_{n,1}\). Hence
\[
\begin{aligned}
I_c(\Omega_n,\mathcal C_{n,1})
&=\log[m_{n,1}/(n-1)],\\
\delta_1(\Omega_n):=I(R:E)_{\Omega_n}
&=\log[d_n(n-1)/m_{n,1}].
\end{aligned}
\tag{A35}
\]
The exact multiplicity ratio is
\[
m_{n,1}/d_n=3n/(n+4),
\quad
\delta_1(\Omega_n)=\log\frac{(n-1)(n+4)}{3n}.
\tag{A36}
\]

For completeness, channel mutual information \(\delta_K(\tau)=S(\tau)+S(K^c\tau)-S(K\tau)\) is concave in \(\tau\). For a mixture, its Jensen difference is
\[
\chi_A+\chi_E-\chi_B\ge0,
\tag{A37}
\]
because \(\chi_B\le\chi_A\). Its covariance and irreducible input orbit then imply \(\delta_1(\tau)\le\delta_1(\Omega_n)\). We obtain
\[
\boxed{
t_{\mathcal C_{n,1}^{\otimes2}}(\tau)
\le2t_{\mathcal C_{n,1}}(\Omega_n)
 +4\log\frac{(n-1)(n+4)}{3n}.
}
\tag{A38}
\]
This sharpens the \(4\log n\) budget of (A29). The leakage maximum at \(\Omega_n\) does not say that its tilted score is maximal.

There is also an exact PPT property. Equation (A33) has equal \((i,j)\) and \((j,i)\) output entries as a linear map, so
\[
\mathsf T\circ e_n=e_n.
\tag{A39}
\]
Since \(e_n\) is CPTP on its support, it is completely copositive as well. Every reference/output state of this complement is PPT. To see directly why its coherent information is nonpositive, let \(\rho_{RE}\) be PPT and apply the reduction map on \(R\). The composition of reduction with transpose is CP, having Choi matrix \(I-F\ge0\). Thus
\[
\rho_{RE}\le I_R\otimes\rho_E.
\]
Operator monotonicity of the logarithm, restricted to supports or obtained by a positive regularization, implies
\[
S(RE)\ge S(E).
\]
Complementarity therefore gives
\[
I_c(\tau,\mathcal C_{n,1})\ge0
\tag{A40}
\]
for every input. This is not a degradability or tilted-additivity theorem. The same PPT argument is stable under tensor products, but does not bound the positive tilted superadditivity by itself.

### Exact four-spin calibration

For \(n=4\), the input is the \((2,2)\) irrep of \(S_4\), and both Bob's multiplicity and the active site environment are the standard \((3,1)\) irrep of dimension three. The standard tensor square contains one copy of \((2,2)\), lying in its symmetric square:
\[
\operatorname{Sym}^2(3,1)=(4)\oplus(3,1)\oplus(2,2).
\tag{A41}
\]
For the five conjugacy classes of sizes \((1,6,3,8,6)\), the standard character is \((3,1,-1,0,-1)\), and the \((2,2)\) character is \((2,0,2,-1,0)\). The symmetric-square character \((\chi(g)^2+\chi(g^2))/2\) is \((6,2,2,0,0)\), verifying (A41) and uniqueness. Accordingly the multiplicity Stinespring image is symmetric under swapping Bob and environment. Their channels are unitarily equivalent, so
\[
I_c(\tau,\mathcal C_{4,1})=0,
\qquad
t_{\mathcal C_{4,1}}(\tau)=-S(\tau),
\qquad
\max_\tau t_{\mathcal C_{4,1}^{\otimes r}}(\tau)=0
\tag{A42}
\]
for every \(r\). This calibrates one shell and explains why its four-spin geometry should not be mistaken for the large-\(n\), fixed-positive-noise central shell.

## A6. Global-Pauli aliases: exact compression and a low-weight limitation

For \(a=x,y,z\), the collective rotation \((-i\sigma_a)^{\otimes n}\) acts trivially on the complete singlet. Thus
\[
\sigma_a^{\otimes n}V_n=(-1)^{n/2}V_n.
\tag{A43}
\]
Modulo scalar Pauli phases, the group generated by these three words has four elements. For every Pauli word \(P\), the four words in its global orbit act proportionally on the singlet. Write \(U_{Pg}V_n=c_{P,g}U_PV_n\), \(|c_{P,g}|=1\). In the complete actual Stinespring isometry, its orbit contribution is
\[
U_PV_n\otimes\sum_g\sqrt{w_{Pg}}c_{P,g}|Pg\rangle
=\sqrt{\widetilde w_{[P]}}U_PV_n\otimes|v_{[P]}\rangle,
\tag{A44}
\]
where
\[
\widetilde w_{[P]}=\sum_gw_{Pg}.
\]
Different orbits have orthogonal environment supports. This is an exact isometric environment compression retaining every reference correlation. If \(N_a(P)\) counts the appearances of Pauli letter \(a\),
\[
\widetilde w_{[P]}
=\sum_{a=I,X,Y,Z}(1-p)^{N_a(P)}(p/3)^{n-N_a(P)}.
\tag{A45}
\]
For the classical error-word distribution, the entropy reduction under this four-to-one quotient is at most \(\log4=2\). The quantum leakage is preserved exactly by the support isometry in (A44); it is not approximated by that classical entropy.

There are no two distinct global aliases inside a shell of weight \(k<n/2\). Indeed,
\[
|Pg|=n-N_g(P),\qquad |P|=n-N_I(P)=k.
\]
Equality of these weights for a nonidentity \(g\) would require
\[
N_g(P)=N_I(P)=n-k>k,
\]
whereas \(N_g(P)\le k\). This is impossible. Thus the relevant shell \(k\simeq np\), \(p<1/4\), receives no within-shell Kraus duplication from this particular symmetry. Other collective-rotation linear relations remain, but cannot be inferred solely from the four-element quotient.

## A7. Why the one-error PPT mechanism fails in every central shell

The PPT property in (A39) is special to one error. In fact, for every even \(n\ge4\) and every \(2\le k\le n-2\), the actual shell complement \(\mathcal C_{n,k}^c\) is not PPT. This failure has a nonvanishing, explicitly bounded entanglement witness at fixed positive error density, including on inputs of asymptotically full exponential rank. It still does not imply a positive normalized fusion defect.

### A four-spin, two-error seed

Consider \(\mathcal C_{4,2}\), with 54 equiprobable Pauli words. By (A13), the Bob spin probabilities are input independent. Evaluate them on the product of singlets on pairs \(12\) and \(34\). Of the six possible error-support pairs, two are contained in one singlet and four meet both singlets.

For a same-pair support, the nine equally likely axis pairs preserve spin zero for the three equal-axis choices and produce spin one for the six distinct-axis choices. For a cross-pair support, the state is a uniform mixture of two independent spin-one triplets. Its total-spin probabilities are the normalized irrep dimensions \((1,3,5)/9\). Consequently,
\[
\begin{aligned}
\gamma_{2,0}&=\tfrac13\tfrac13+\tfrac23\tfrac19=\tfrac5{27},\\
\gamma_{2,1}&=\tfrac13\tfrac23+\tfrac23\tfrac39=\tfrac49,\\
\gamma_{2,2}&=\tfrac23\tfrac59=\tfrac{10}{27}.
\end{aligned}
\tag{A46}
\]
Bob's spin-two multiplicity has dimension one. Thus the normalized multiplicity Stinespring map in that sector is simply an isometry \(T:A_4\to N_{2,2}\) into the environment. The spin-two block of the complement on any input is
\[
\gamma_{2,2}\frac{I_5}{5}\otimes T\tau T^\dagger.
\tag{A47}
\]
Let \(|\Phi_2\rangle\) purify \(\Omega_4=I_2/2\), and let \(\rho^{(4)}_{R_4E_4}\) be its full complementary-channel output. The partial transpose of its spin-two block has five negative eigenvalues
\[
-\frac{\gamma_{2,2}}{2\cdot5}=-\frac1{27},
\tag{A48}
\]
because a normalized maximally entangled qubit has one partial-transpose eigenvalue \(-1/2\). The other spin blocks are orthogonal. With the negativity convention
\[
\mathfrak N(\rho):=\frac{\|\rho^{T_R}\|_1-1}{2},
\]
this proves
\[
\mathfrak N(\rho^{(4)})\ge\gamma_{2,2}/2=5/27.
\tag{A49}
\]
No numerical eigenvalue calculation enters this conclusion.

### Embedding the seed into an arbitrary actual fixed-weight shell

There is a lawful singlet isometry \(\iota:A_4\otimes A_{n-4}\to A_n\), obtained by taking a four-spin singlet and an \((n-4)\)-spin singlet. Use
\[
\tau^{(n)}=\iota(\Omega_4\otimes\Omega_{n-4})\iota^\dagger,
\tag{A50}
\]
where \(A_0=\mathbb C\). Purify both tensor factors and retain the full reference \(R_4R_{n-4}\).

In the actual Pauli-word environment, let \(\Pi\) project onto words having exactly two nonidentity letters in the first four positions. Its success probability is input independent and equals
\[
\begin{aligned}
\eta_{n,k}
&=\frac{N_{4,2}N_{n-4,k-2}}{N_{n,k}}
=\frac{6\binom{n-4}{k-2}}{\binom nk}\\
&=\frac{6k(k-1)(n-k)(n-k-1)}{n(n-1)(n-2)(n-3)}>0.
\end{aligned}
\tag{A51}
\]
After reordering the retained error-word labels, the unnormalized success block of the complete reference/environment state factors exactly as
\[
\Pi\rho^{(n)}\Pi
=\eta_{n,k}\,\rho^{(4)}_{R_4E_4}\otimes
\rho^{(n-4,k-2)}_{R_{n-4}E_{n-4}}.
\tag{A52}
\]
This identity follows by factoring each selected error word as a weight-two word on four sites times a weight-\((k-2)\) word on the remaining sites; the embedding and purification are also products. No cross terms inside either factor are deleted. Cross terms between success and failure are present in the original state and are handled by the next inequality.

Pinching the environment into \(\Pi\) and \(I-\Pi\) contracts the trace norm of the Hermitian partial transpose, and commutes with transposition on the reference. Moreover \(\|\sigma^{T_R}\|_1\ge\operatorname{Tr}\sigma=1\) for every normalized state. Thus
\[
\begin{aligned}
\| (\rho^{(n)})^{T_R}\|_1
&\ge \eta_{n,k}\| (\rho^{(4)})^{T_{R_4}}\|_1
\| (\rho^{(n-4,k-2)})^{T_{R_{n-4}}}\|_1+(1-\eta_{n,k})\\
&\ge\eta_{n,k}(1+\gamma_{2,2})+(1-\eta_{n,k})
=1+\eta_{n,k}\gamma_{2,2}.
\end{aligned}
\tag{A53}
\]
In particular,
\[
\boxed{\mathfrak N(\rho^{(n)})\ge\frac5{27}\eta_{n,k}>0.}
\tag{A54}
\]
If \(k/n\to p\in(0,1/4)\), its explicit lower bound tends to
\[
\frac{10}{9}p^2(1-p)^2>0.
\tag{A55}
\]
For \(n=2m\), the input rank satisfies
\[
\frac{\operatorname{rank}\tau^{(n)}}{d_n}
=\frac{2\operatorname{Cat}_{m-2}}{\operatorname{Cat}_m}
=\frac{m(m+1)}{2(2m-1)(2m-3)}\longrightarrow\frac18.
\tag{A56}
\]
Hence the obstruction is not confined to low-rank logical inputs or exponentially rare selected locations. It obstructs a PPT-based simplification of the actual leakage, rather than giving a counterexample to target (F). Neither a constant negativity lower bound nor asymptotically full exponential rank proves that this input is unpaid, nearoptimal, or has an extensive signed fusion defect. NPT also does not, by itself, prove positive quantum capacity of the complement or exclude other zero-capacity mechanisms.

### A dimension-independent distance from PPT, including the normalized Choi input

The witness can also be bounded in operator norm, so the obstruction is stronger than positivity failure of a possibly tiny eigenvalue. On the four-spin spin-two sector set
\[
W_0=I_5\otimes(|\psi^-\rangle\langle\psi^-|)^{T_{R_4}},
\]
using the isometric logical-qubit identification in (A47), and extend it by zero on the other sectors. Here \(|\psi^-\rangle\) is the antisymmetric two-qubit vector in the reference/logical-environment factors. Then
\[
\|W_0\|_\infty=\tfrac12,\qquad
\operatorname{Tr}(W_0\rho^{(4)})=-\gamma_{2,2}/2,
\tag{A57}
\]
and \(\operatorname{Tr}(W_0\sigma)\ge0\) for every PPT \(\sigma\). Indeed \(W_0\) is the partial transpose of a positive operator. Apply the success filter in (A52), trace the remaining reference/environment pair, and pull \(W_0\) back through the resulting CP trace-nonincreasing local map. Its adjoint is subunital and hence contracts the operator norm on Hermitian operators. The resulting full-system witness \(W\) satisfies
\[
\|W\|_\infty\le\tfrac12,\qquad
\operatorname{Tr}(W\rho^{(n)})=-\eta_{n,k}\gamma_{2,2}/2,
\quad
\operatorname{Tr}(W\sigma)\ge0\quad(\sigma\text{ PPT}).
\]
Trace-norm duality gives the explicit distance bound
\[
\boxed{\inf_{\sigma\,\mathrm{PPT}}\|\rho^{(n)}-\sigma\|_1
\ge\eta_{n,k}\gamma_{2,2}=\tfrac{10}{27}\eta_{n,k}.}
\tag{A58}
\]
All \(\sigma\) here are normalized states on the same full reference/environment space.

Finally, let \(\zeta^{(n)}\) denote the normalized Choi output of the actual shell complement, obtained by purifying \(\Omega_n\). Filter its reference onto the transpose of the logical subcode in (A50). The success probability is
\[
\lambda_n=\frac{2\operatorname{Cat}_{n/2-2}}{\operatorname{Cat}_{n/2}}\longrightarrow\tfrac18,
\]
and the normalized success state is exactly \(\rho^{(n)}\), up to a reference isometry. The same local pinching and bounded-witness arguments give
\[
\mathfrak N(\zeta^{(n)})\ge\tfrac5{27}\lambda_n\eta_{n,k},
\qquad
\inf_{\sigma\,\mathrm{PPT}}\|\zeta^{(n)}-\sigma\|_1
\ge\tfrac{10}{27}\lambda_n\eta_{n,k}.
\tag{A59}
\]
In particular, for \(k/n\to p\in(0,1/4)\),
\[
\liminf_n\mathfrak N(\zeta^{(n)})\ge\frac5{36}p^2(1-p)^2>0.
\tag{A60}
\]
Thus neither exact PPT nor a uniformly vanishing trace-norm PPT approximation of the actual shell Choi outputs can follow from singlet symmetry. This is still a fixed entanglement obstruction, not an extensive rate comparison or a no-go theorem for nearoptimizer compensation.

## A8. Exact calibration of the maximally mixed singlet input by relative-entropy data processing

This is a stronger fixed-density calibration than the small-block leakage lower bounds. It determines the normalized leakage and score of the explicit input \(\Omega_n\), with errors of order \(\log n/n\), for both the actual iid channel and a central fixed-weight shell. It does not optimize the tilted score over all inputs.

### General flat-subspace lemma for an orthogonal random-unitary channel

Let the physical Hilbert space have dimension \(D\), and let
\[
\mathcal P(X)=\sum_{\alpha}w_\alpha U_\alpha XU_\alpha^\dagger,
\qquad
\operatorname{Tr}(U_\beta^\dagger U_\alpha)=D\delta_{\alpha\beta},
\quad w_\alpha>0,\quad\sum_\alpha w_\alpha=1.
\tag{A61}
\]
Take any rank-\(r\) physical projector \(\Pi\), let \(\rho=\Pi/r\), \(\upsilon=I_D/D\), and set
\[
c=\log D-\log r,
\qquad H(w)=-\sum_\alpha w_\alpha\log w_\alpha.
\]
Use the actual word-label Stinespring isometry
\[
W=\sum_\alpha\sqrt{w_\alpha}U_\alpha\otimes|\alpha\rangle_E.
\]
Write \(B=\mathcal P(\rho)\), \(E=\mathcal P^c(\rho)\), and retain the complete reference that purifies \(\rho\). Unitality and orthogonality give
\[
\mathcal P(\upsilon)=\upsilon,
\qquad
\mathcal P^c(\upsilon)=\sum_\alpha w_\alpha|\alpha\rangle\langle\alpha|.
\tag{A62}
\]
For the second identity, its \((\alpha,\beta)\) entry is
\(\sqrt{w_\alpha w_\beta}\operatorname{Tr}(\upsilon U_\beta^\dagger U_\alpha)\).
For \(\rho\), the diagonal entries of the actual complementary output remain exactly \(w_\alpha\), since every \(U_\alpha\) is unitary. Therefore
\[
\begin{aligned}
D(\rho\Vert\upsilon)&=c,\\
D_B:=D(B\Vert\upsilon)&=\log D-S(B),\\
D_E:=D\!\left(E\middle\Vert\sum_\alpha w_\alpha|\alpha\rangle\langle\alpha|\right)
&=H(w)-S(E).
\end{aligned}
\tag{A63}
\]
These formulas do not replace the quantum environment by a classical random variable: every off-diagonal entry of \(E\) remains in \(S(E)\). Only the cross-entropy with its known diagonal reference is evaluated. Data processing under the physical channel and under its physical complement gives independently
\[
0\le D_B\le c,\qquad 0\le D_E\le c.
\tag{A64}
\]
The actual full-reference leakage is consequently
\[
\boxed{
\delta_{\mathcal P}(\rho):=I(R:E)
=H(w)-c-D_E+D_B,
\qquad
\max\{0,H(w)-2c\}\le\delta_{\mathcal P}(\rho)\le H(w).
}
\tag{A65}
\]
The equality uses \(I(R:E)=S(\rho)+S(E)-S(B)\), valid because \(RBE\) is pure. The interval follows from (A64) and nonnegativity of mutual information. The corresponding tilted score satisfies
\[
\boxed{
\log D-c-2H(w)
\le t_{\mathcal P}(\rho)
\le\min\{\log D-c,\ \log D+3c-2H(w)\}.
}
\tag{A66}
\]
The lemma is valid for every flat physical subspace. It does not need an unproved shellwise spectral floor, a distance property of the code, or any removal of operator multiplicities.

### Applying the lemma to the complete singlet

For \(\rho=V_n\Omega_nV_n^\dagger\), \(D=2^n\), \(r=d_n\), put
\[
c_n=n-\log d_n.
\]
The elementary central-binomial estimate
\(\binom n{n/2}\ge2^n/(n+1)\), obtained because this coefficient is the largest of the \(n+1\) coefficients summing to \(2^n\), gives
\[
0\le c_n\le\log[(n+1)(n/2+1)]\le2\log(n+1).
\tag{A67}
\]
Every actual Pauli word is Hilbert--Schmidt orthogonal on the full physical input space. In a fixed shell, \(H(w)=\log N_{n,k}\), so (A65) becomes
\[
\boxed{
\max\{0,\log N_{n,k}-2c_n\}
\le I(R:E_k)_{\Omega_n}
\le\log N_{n,k}.
}
\tag{A68}
\]
For the actual iid Pauli channel, the genuine word entropy is
\[
H(w)=n h_4(p),\qquad h_4(p)=h_2(p)+p\log3,
\]
and exactly the same argument gives
\[
\boxed{
\max\{0,nh_4(p)-2c_n\}
\le I(R:E)_{\Omega_n,K_{n,p}}
\le nh_4(p).
}
\tag{A69}
\]
No weight flag is introduced in (A69); \(E\) is the entire actual iid environment. In both cases, the relative entropy in (A63) is taken for the full physical channel before restricting its input to the singlet. Thus the comparison with the maximally mixed physical input is legitimate even though that comparison input is not a lawful logical code state. It is used only to bound the entropy of the actual lawful input.

For completeness, the leakage maximum is attained at \(\Omega_n\) for each shell and for the iid channel. For an arbitrary mixture, the Jensen difference of \(\delta\) is \(\chi_A+\chi_E-\chi_B\ge0\), as in (A37); hence \(\delta\) is concave. Permutation covariance makes it invariant under the logical \(S_n\) action. Averaging any input over this irreducible representation produces \(\Omega_n\). Therefore
\[
\delta_{\mathcal C_{n,k}}(\tau)\le\delta_{\mathcal C_{n,k}}(\Omega_n),
\qquad
\delta_{K_{n,p}}(\tau)\le\delta_{K_{n,p}}(\Omega_n).
\tag{A70}
\]
This is an optimization statement about leakage, not about \(t=S-2\delta\).

### Explicit errors, fixed-density limits, and the limitation of the dimension-only comparison

Let \(u=k/n\). The elementary type bounds
\[
nh_2(u)-\log(n+1)\le\log\binom nk\le nh_2(u)
\tag{A71}
\]
follow by writing the binomial probability at parameter \(u\): the probability at \(k\) is a mode and is therefore at least \(1/(n+1)\), while every probability is at most one. Equations (A67)--(A68) consequently imply the explicit all-\(n,k\) bounds
\[
0\le h_4(u)-\frac1n I(R:E_k)_{\Omega_n}
\le\frac{\log(n+1)+2c_n}{n}
\le\frac{5\log(n+1)}n,
\tag{A72}
\]
and (A66) implies
\[
\left|\frac1n t_{\mathcal C_{n,k}}(\Omega_n)-[1-2h_4(u)]\right|
\le\frac{3c_n+2\log(n+1)}n
\le\frac{8\log(n+1)}n.
\tag{A73}
\]
For iid noise, the corresponding estimates are
\[
0\le h_4(p)-\frac1n I(R:E)_{\Omega_n,K_{n,p}}
\le\frac{2c_n}{n},
\qquad
\left|\frac1n t_{K_{n,p}}(\Omega_n)-[1-2h_4(p)]\right|
\le\frac{3c_n}{n}.
\tag{A74}
\]
They are uniform in \(p\). In a central shell with \(k/n\to p\), continuity of \(h_4\) now proves
\[
\frac1n I(R:E_k)_{\Omega_n}\longrightarrow h_4(p),
\qquad
\frac1n t_{\mathcal C_{n,k}}(\Omega_n)\longrightarrow1-2h_4(p),
\tag{A75}
\]
and the same two limits hold directly for the actual iid channel. If \(I=[p_-,p_+]\Subset(0,1/4)\) and \(|k/n-p|\le1/n\), the derivative \(h_4'(x)=\log[3(1-x)/x]\) adds at most \(\log(6/p_-)/n\) to the first normalized estimate, and twice that to the second, for \(n\ge2/p_-\). This supplies an explicit uniform central-shell calibration.

For any single channel, the dimension-only local comparison with \(\Omega_n\) reads
\[
t_{\mathcal C_{n,k}^{\otimes2}}(\tau)
\le2\log d_n
=2t_{\mathcal C_{n,k}}(\Omega_n)+4\delta_{\mathcal C_{n,k}}(\Omega_n).
\tag{A76}
\]
Equations (A68) and (A75) prove that this particular residual has normalized limit \(4h_4(p)>0\) at fixed positive density. Thus this proof route cannot give an effectively sublinear residual. Equation (A76) may be loose because it discarded the joint leakage: nothing here proves that the pair \((\Omega_n,\Omega_n)\) itself fails target (F), or that the optimized global gain is extensive. Recovering a signed joint/local cancellation remains essential.

### Independent small-block consistency check

There is a separate actual-singlet derivation of a weaker extensive lower bound. Embed \(m=\lfloor n/4\rfloor\) independent \(\Omega_4\) inputs, with a pure two-spin singlet when \(n\equiv2\pmod4\). Dephase the actual error environment by the vector of within-block error weights, preserving every coherence inside each selected shell. The tag law is independent of the full reference; conditional complement states factor into the local shell outputs. Data processing and additivity of mutual information for those product states give
\[
\delta_{\mathcal C_{n,k}}(\Omega_n)
\ge m\left[\frac{4\binom{n-4}{k-1}}{\binom nk}
+\frac{20}{27}\frac{6\binom{n-4}{k-2}}{\binom nk}\right].
\tag{A77}
\]
Here (A70) pays the change from the product input to \(\Omega_n\); (A42) gives \(\delta_{\mathcal C_{4,1}}(\Omega_4)=1\); and the independent spin-two identity sector in (A47) gives \(\delta_{\mathcal C_{4,2}}(\Omega_4)\ge2\gamma_{2,2}=20/27\). Its normalized lower limit is \(p(1-p)^3+(10/9)p^2(1-p)^2\). This check is subsumed quantitatively by (A68); it illustrates that actual local quantum leakage can be propagated to a fixed-density shell without treating the weight tag as a free protocol resource.

### A finite comparison on a specified high-entropy region, and why it does not cover the remaining maximum

The algebra of (A63)--(A65) does not actually require flatness when the input-dependent deficit is retained. For an arbitrary physical input \(\rho\), replace \(c\) by
\[
c(\rho)=\log D-S(\rho)=D(\rho\Vert I_D/D).
\]
The same diagonal identity and two applications of data processing give
\[
t_{\mathcal P}(\rho)\le
\min\{S(\rho),\ 4\log D-3S(\rho)-2H(w)\}.
\tag{A78}
\]
Now let \(\tau\) be any input on the actual two-block domain \(A_n\otimes A_n\), and define its logical entropy deficit
\[
\varepsilon(\tau)=2\log d_n-S(\tau)\ge0.
\]
The physical dimension in (A78) is \(2^{2n}\). For two actual shell channels, write \(H_k=\log N_{n,k}\), \(H_\ell=\log N_{n,\ell}\). Their product word distribution has entropy \(H_k+H_\ell\). Substituting \(S(\tau)=2n-2c_n-\varepsilon\) in (A78) gives
\[
t_{\mathcal C_{n,k}\otimes\mathcal C_{n,\ell}}(\tau)
\le2n+6c_n+3\varepsilon(\tau)-2(H_k+H_\ell).
\tag{A79}
\]
By the lower bound in (A66), the sum of the two lawful explicit local scores obeys
\[
t_{\mathcal C_{n,k}}(\Omega_n)+t_{\mathcal C_{n,\ell}}(\Omega_n)
\ge2n-2c_n-2(H_k+H_\ell).
\]
Therefore
\[
\boxed{
t_{\mathcal C_{n,k}\otimes\mathcal C_{n,\ell}}(\tau)
\le t_{\mathcal C_{n,k}}(\Omega_n)+t_{\mathcal C_{n,\ell}}(\Omega_n)
+8c_n+3\varepsilon(\tau).
}
\tag{A80}
\]
The same inequality holds for the actual iid channel, directly using its orthogonal Pauli word law, and for the weight-flagged channel, by averaging (A80) on the same \(\tau\). Thus the class with an explicit bound \(\varepsilon(\tau)\le Cn^{1-\alpha}\) has a lawful common local comparison with residual
\(8c_n+3Cn^{1-\alpha}\le16\log(n+1)+3Cn^{1-\alpha}\). Existing fusion estimates make this residual effective on that specified class.

This is **not** coverage of the original nearoptimal inputs. The root's independently audited entropy-deficit result, using the inherited rate identity \(R(p)=Q(\mathcal N_p)\) and the existing coherent-information hashing lower bound, proves that whenever \(0<h_4(p)<1\), original nearoptimal single-block inputs satisfy
\[
\liminf_n\frac{n-S(\tau_n)}n\ge\frac{h_4(p)}3>0.
\tag{A81}
\]
Indeed (A78) gives \(t/n\le1-2h_4(p)+3[n-S(\tau_n)]/n\), while the inherited nearoptimal limit and hashing lower bound give \(t/n\to R(p)\ge1-h_4(p)\); rearranging proves (A81).
For original two-block nearoptimizers the same statement holds per \(2n\) physical qubits. Since \(c_n=O(\log n)\), it forces a linear logical deficit \(\varepsilon\), rather than the sublinear deficit required to make (A80) effective. Hence this region theorem locates a class which can be paid; it does not close the remaining physical maximum or establish additional coverage of its asymptotic core. High rank remains compatible with a linear entropy deficit.

## A9. What this branch does and does not connect to the main theorem

Equations (A29) and (A38) are explicit lawful comparisons on every input, including high-rank inputs. Their residuals give effective tails in small-weight regimes. Equations (A15)--(A16) identify the exact multiplicity channels carrying all of the remaining reference correlations. Equations (A21)--(A24) provide a sharp full-reference subsystem-leak bound and show where its extension to the main fixed-positive-noise regime fails. Equation (A44) is a true actual-singlet compression, with a quantified constant-size gain.

The calibration (A65)--(A75) also computes the normalized leakage and score of the explicit \(\Omega_n\) baseline, uniformly and with logarithmic finite-length errors. For \(k\simeq np\) with fixed positive \(p\), however, no inequality of this branch makes the residual in target (F) effectively sublinear. In particular, neither the polynomial number of spin labels nor small SU(2) carriers makes the exponentially large multiplicity channels classical or freely optimizable. A successful next bridge must control their signed quantum correlations together with an actual local reoptimization gain, or must prove a paid restriction on the relevant maximizing supports.

The sharp erased-subsystem family need not be unpaid by the known local baselines. A counterexample to a uniform erasure-leak improvement is not a counterexample to the proposed nearoptimizer compensation. The exact \(k=1\) results are all-length structural calibrations, not a claim about a fixed noise interval in the original problem.

The second-pass construction (A46)--(A60) also explains why the all-length one-error PPT result cannot be promoted, even by a uniform vanishing PPT approximation of the actual shell Choi outputs, to the relevant central shell: actual environment coherence transmits an embedded logical qubit with constant selected probability. This argument keeps the true error environment and full high-rank reference. The quantitative entanglement witness does not replace the Umegaki signed-correlation comparison needed in (F).

## A10. Finite certificate scope

The companion standard-library rational certificate checks the Catalan multiplicity identity, the exact rational extremal sector weights, the four-spin character decomposition, physical singlet projectors/Pauli compressions at \(n=4,6\), the actual \((4,2)\) shell spin weights in (A46), and the exact filtering probability in (A51). It is independent of floating-point eigenvalues. These finite identities support the conventions and displayed algebra; the analytic proofs above carry the all-\(n\), full-reference statements and do not certify the still-open main comparison.
