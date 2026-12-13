# B22 — actual rare-event support geometry and a logarithmic-cost birth filtration

All logarithms are base 2. The physical channel and complete singlet are exactly those in `../TARGET.md`. This branch does **not** prove an effective vanishing gain tail. The positive result is an explicit history representation that resums support births at logarithmic entropy cost. The obstruction is an actual two-event kernel which is first order, rather than second order, in a rare-event probability, including on an interval of exact local optimizing inputs.

## B22.1. The exact two-event object

For actual commuting swaps let
\[
 M_e(q)=(1-q)\operatorname{id}+q\operatorname{Ad}_{S_e},\quad
 M_f(q)=(1-q)\operatorname{id}+q\operatorname{Ad}_{S_f}.
\tag{B22.1}
\]
Each preserves the full singlet. Let `H_e,H_f` be independent Bernoulli(q) flags, and let `X=A,B,E` denote the input, actual receiver, and entire true complement, respectively. No physical quantum boundary is measured. Actual covariance and the conditional entropy chain rule give
\[
 Q_X(q):=I(H_e:H_f\mid X)
 =S(M_e(q)\rho_X)+S(M_f(q)\rho_X)
 -S(M_e(q)M_f(q)\rho_X)-S(\rho_X).
\tag{B22.2}
\]
Consequently
\[
 \Gamma_{ef}(q;\rho):=t(M_e(q)M_f(q)\rho)
 -t(M_e(q)\rho)-t(M_f(q)\rho)+t(\rho)
 =Q_A(q)+2Q_E(q)-2Q_B(q).
\tag{B22.3}
\]
The identities also hold with any fixed quantum boundary retained in the conditional entropy score. They do not imply that a strict contraction is valid for every possible boundary.

## B22.2. A self-contained support-birth expansion

Let `rho>=0`, `Tr rho=1`, `P=supp rho`, `Q=I-P`, and let `sigma` be another density matrix. Put
\[
 C=Q\sigma Q,\qquad H(C)=-\operatorname{Tr}C\log_2 C.
\tag{B22.4}
\]
The unnormalized entropy convention is intentional. For `rho(q)=(1-q)rho+q sigma`, finite-dimensional Hermitian analytic perturbation theory yields
\[
 \begin{aligned}
 S(\rho(q))=S(\rho)
 &+q\operatorname{Tr}C\log_2(1/q)\\
 &+q\left[H(C)-\operatorname{Tr}P(\sigma-\rho)P
      (\log_2\rho_P+I_P/\ln2)\right]+o(q).
 \end{aligned}
\tag{B22.5}
\]
Here `rho_P` is faithful on its support. A direct eigenvalue proof is as follows. Eigenvalues initially in the positive spectrum have the usual differentiable entropy expansion; their total derivative is the displayed `P` term. The eigenvalues emerging from zero are `q c_i+O(q^2)`, where `c_i` are eigenvalues of `C`. Each positive `c_i` contributes `q c_i log_2(1/q)-q c_i log_2 c_i+o(q)`. A zero first-order eigenvalue is `O(q^2)` and contributes `O(q^2 log(1/q))=o(q)`. Degenerate eigenvalues can be analytically relabeled; only their sums are used. The same expansion applies to a positive analytic path whose first derivative is `sigma-rho`; an `O(q^2)` perturbation changes entropy by `o(q)` by finite-dimensional entropy continuity.

For two arbitrary unitary events (commutativity is not needed for this asymptotic), let `sigma_e=U_e rho U_e^dag`, `sigma_f=U_f rho U_f^dag` and use ordered composition in (B22.3). Define
\[
 C_{X,e}=\Pi_X^\perp K_X(\sigma_e)\Pi_X^\perp,\quad
 C_{X,f}=\Pi_X^\perp K_X(\sigma_f)\Pi_X^\perp,
 \quad \Pi_X=\operatorname{supp}K_X(\rho).
\tag{B22.6}
\]
Thus `Pi_X^perp` is the kernel projector; `Q_X(q)` continues to denote the conditional mutual information. Set
\[
 \Omega(C,D)=H(C)+H(D)-H(C+D).
\tag{B22.7}
\]
The `q log q` and linear positive-support derivative terms cancel in the mixed difference, so
\[
 \boxed{\lim_{q\downarrow0}\frac{\Gamma_{ef}(q;\rho)}q
 =\Omega(C_{A,e},C_{A,f})+2\Omega(C_{E,e},C_{E,f})
 -2\Omega(C_{B,e},C_{B,f}).}
\tag{B22.8}
\]
This general formula was also obtained independently by the root branch. All statements here are fixed finite blocklength statements; no uniform remainder in growing blocklength is being inferred.

The sign of `Omega` has a useful exact interpretation. Let `m=Tr(C+D)>0` and
\[
 \xi_{JZ}=m^{-1}\bigl(|e\rangle\langle e|\otimes C+
                       |f\rangle\langle f|\otimes D\bigr).
\tag{B22.9}
\]
A direct entropy calculation gives
\[
 \boxed{\Omega(C,D)=m H(J\mid Z)_\xi\ge0.}
\tag{B22.10}
\]
Thus it measures ambiguity of the event label inside newly occupied support. It vanishes exactly when the two positive supports are orthogonal (with the evident convention for a zero matrix). For the actual depolarizing channel at every fixed `p>0`, Bob's output is faithful because
\[
 K_{n,p}(\rho)\succeq (4p/3)^n I_B/2^n.
\tag{B22.11}
\]
The Bob term in (B22.8) is therefore zero. The actual initial mixed-event coefficient is nonnegative for every actual input. This is a statement about a rare-event expansion, not a sign assertion for the finite-strength kernel (B22.3), nor an upper bound on it.

## B22.3. An actual disjoint pair example, including exact local optimizers

In the complete four-spin singlet choose
\[
 |0_L\rangle=|s_{12}s_{34}\rangle,\quad
 |1_L\rangle=(|t_+t_-\rangle-|t_0t_0\rangle+|t_-t_+\rangle)/\sqrt3.
\tag{B22.12}
\]
Here the triplets are those of pairs `12` and `34`. The two physically disjoint swaps obey
\[
 S_{12}|_{A_4}=S_{34}|_{A_4}=\operatorname{diag}(-1,+1).
\tag{B22.13}
\]
Let `psi_+=(0_L+1_L)/sqrt2`, `psi_-=(0_L-1_L)/sqrt2`, `rho_+=|psi_+><psi_+|`, `rho_-=|psi_-><psi_-|`, and
\[
 \rho(x)=(1-x)\rho_++x\rho_-.
\tag{B22.14}
\]
Either rare swap sends `rho_+` to `rho(q)`, and the composition sends it to `rho(2q(1-q))`. In particular
\[
 Q_A(q)=2h_2(q)-h_2(2q(1-q))=2q+o(q).
\tag{B22.15}
\]
Write `epsilon_+=K^c(rho_+)`, `epsilon_-=K^c(rho_-)`, and
\[
 c_E=\operatorname{Tr}(I-\operatorname{supp}\epsilon_+)\epsilon_-.
\tag{B22.16}
\]
Then `C_E,e=C_E,f` and `Tr C_E,e=c_E`, so (B22.8) gives
\[
 \boxed{\lim_{q\downarrow0}\frac{\Gamma_{12,34}(q;\rho_+)}q
        =2+4c_E.}
\tag{B22.17}
\]
This coefficient is strictly greater than 2 throughout the physical interior. To see an explicit lower bound, the full Choi matrix of `K=K_(4,p)` satisfies
\[
 J_K\succeq c I_B\otimes I_{A_4}/16,
 \qquad c=(4p/3)^4.
\tag{B22.18}
\]
On a minimal environment, use the exact complement representation `K^c(X)=T^dag(I_B tensor X)T`, with `T` invertible and `TT^dag=bar J_K`. The complement of a pure input has rank 16, and the minimal environment has dimension 32. The kernel projector of `epsilon_+` therefore has rank 16. Since `epsilon_++epsilon_-=K^c(I)=T^dag T>=cI/16`,
\[
 \boxed{c_E\ge16(c/16)=c=(4p/3)^4.}
\tag{B22.19}
\]
Minimal-environment coordinates are an isometry of the whole actual Pauli bath common support, not a deletion of bath coherences.

For reproducible evaluation the same coefficient has the Bob-only inverse-output expression
\[
 c_E=1-\operatorname{Tr}\left[
 K(|\psi_-\rangle\langle\psi_+|)
 [K(\rho_+)]^{-1}
 K(|\psi_+\rangle\langle\psi_-|)\right].
\tag{B22.20}
\]
To prove it, put `A_i(P,b)=sqrt(w_P)(PV psi_i)_b`, so `epsilon_i=A_i A_i^dag`. The support projector of `epsilon_+` is `A_+(A_+^dag A_+)^-1 A_+^dag`; substitute it in `Tr epsilon_-` and use `A_+^dag A_+=(K rho_+)^T`, `A_+^dag A_-=[K(|psi_-><psi_+|)]^T`. This gives the displayed trace with its indicated order.

The older, separately proved Round19 erasure comparison gives
\[
 a_4(p)=0,\quad t_{K_4}(I/2)\le-307/32768,
 \qquad p\in[63/256,1/4).
\tag{B22.21}
\]
Every pure legal input, including `rho_+`, has score zero, so it is an **exact global local optimizer** on this whole interval. At `q=1/2`,
\[
 \Gamma_{12,34}(1/2;\rho_+)=-t_{K_4}(I/2)\ge307/32768.
\tag{B22.22}
\]
Equations (B22.17) and (B22.22) rule out both of the following universal interfaces: a nonpositive disjoint motif at every optimizer, and an `O(q^2)` disjoint motif based only on the probability that both rare events occur. They do not refute the large-block gain tail or a boundary/deficit-sensitive estimate. No fixed-noise numerical criterion is used in these proofs.

## B22.4. A finite-alphabet continuity interface

For two cq states `rho_HZ,sigma_HZ` with the same classical alphabet of size `d`, write `delta=||rho-sigma||_1/2` and `g(delta)=(1+delta)h_2(delta/(1+delta))`. Then
\[
 |H(H|Z)_\rho-H(H|Z)_\sigma|\le\delta\log_2d+g(\delta).
\tag{B22.23}
\]
For completeness, write the Jordan parts as `rho-sigma=delta(tau_+-tau_-)`. They remain cq, and `gamma=(rho+delta tau_-)/(1+delta)=(sigma+delta tau_+)/(1+delta)`. Conditional entropy concavity and its binary mixing bound place each mixing error in `[0,g(delta)]`. The remaining term is bounded by `delta log d` because cq conditional entropy lies in `[0,log d]`. This is the Alicki–Fannes–Winter proof with the cq range; it is not claimed as a new general continuity theorem.

Applying (B22.23) twice to `Q_X=H(H_e|X)-H(H_e|H_f X)` gives, for a binary root,
\[
 |Q_X(\rho)-Q_X(\sigma)|\le2[\delta+g(\delta)],
\quad
 |\Gamma(\rho)-\Gamma(\sigma)|\le10[\delta+g(\delta)].
\tag{B22.24}
\]
The conditioning quantum system, true bath, reference, and blocklength do not occur in these constants. This interface requires closeness of the full indicated flag experiment, not merely closeness of its small physical marginals. The history branch develops recovery versions of the same principle.

## B22.5. The actual support-birth filtration

Let `rho` be any legal input to one block or the two-block domain, and `X=A,E`. Set `rho_X=K_X(rho)` with `K_A=id`. Work on the common canonical support of `K_X(omega)`; all actual states are supported there because `rho<=d omega`. For one block `G=S_n`; for two blocks `G=S_n times S_n`. Let `ell(g)` be minimal word length in actual within-block physical transpositions. Its diameter is
\[
 D=n-1\quad\text{or}\quad D=2(n-1),
\tag{B22.25}
\]
respectively. Define nested subspaces
\[
 \mathcal S_j^X=\operatorname{span}\{U_g^X\operatorname{ran}\rho_X:\ell(g)\le j\},
 \quad 0\le j\le D,
\tag{B22.26}
\]
and orthogonal increments `P_j^X=proj S_j^X-proj S_(j-1)^X`, with `S_-1=0`. There are at most `r=D+1` nonzero increments.

The group twirl of a legal input is `omega` by singlet irreducibility; in the two-block case use irreducibility for the product group. True channel covariance gives
\[
 |G|^{-1}\sum_gU_g^X\rho_X(U_g^X)^\dagger=K_X(\omega).
\tag{B22.27}
\]
The range of a positive sum is the span of the summand ranges, so `S_D^X` is exactly the full common canonical support. This includes the whole actual bath support; no multiplicity or Pauli-label coherence has been omitted.

For the real shuffle `rho_X(t)`, put
\[
 q_j^X(t)=\operatorname{Tr}P_j^X\rho_X(t),\quad
 \rho_{X,j}(t)=P_j^X\rho_X(t)P_j^X/q_j^X(t),
\tag{B22.28}
\]
with zero-weight terms omitted. The entropy of the pinched state is `H(q)+sum q_j S(rho_j)`. If
\[
 C_X(t)=D\left(\rho_X(t)\middle\|\sum_jP_j^X\rho_X(t)P_j^X\right),
\tag{B22.29}
\]
then **exactly**
\[
 S(\rho_X(t))=H(q^X(t))+\sum_jq_j^X(t)S(\rho_{X,j}(t))-C_X(t).
\tag{B22.30}
\]
Moreover
\[
 0\le H(q^X(t))-C_X(t)\le H(q^X(t))\le\log_2r.
\tag{B22.31}
\]
One proof of the first inequality purifies `rho_X(t)` to `R_X X`: selective projective outcomes have `S(rho_X,j)=S(rho_R_X,j)`, so the left-hand difference is `I(J_X:R_X)>=0`. The upper bound is ordinary Holevo information bounded by the outcome entropy. This auxiliary purifier need not be identified with the old input reference alone.

The point of the filtration is that the normalized within-layer blocks are regular at zero time. Write the generator as `sum_e r_e Ad_Ue -lambda id`, `lambda=sum_e r_e`, where `r_e=1/binom(n,2)` for each permitted pair. The single-block rate is `lambda=1`, and the two-block rate is `lambda=2`. The exact Poisson series is
\[
 \rho_X(t)=e^{-\lambda t}\sum_{k\ge0}\frac{t^k}{k!}
 \sum_{e_1,\ldots,e_k}r_{e_1}\cdots r_{e_k}
 U_{e_k}\cdots U_{e_1}\rho_X(U_{e_k}\cdots U_{e_1})^\dagger.
\tag{B22.32}
\]
Every term with `k<j` is killed by `P_j`. Define
\[
 A_{X,j}=\frac1{j!}\sum_{e_1,\ldots,e_j}r_{e_1}\cdots r_{e_j}
 P_jU_{e_j}\cdots U_{e_1}\rho_X(U_{e_j}\cdots U_{e_1})^\dagger P_j.
\tag{B22.33}
\]
Its range spans `P_j`, by the definition of the filtration, hence `A_X,j` is faithful on every nonzero `P_j`. Positivity of each Poisson term gives the all-time bound
\[
 P_j\rho_X(t)P_j\succeq e^{-\lambda t}t^j A_{X,j},
\quad q_j(t)\ge e^{-\lambda t}t^j\operatorname{Tr}A_{X,j}.
\tag{B22.34}
\]
Near zero,
\[
 P_j\rho_X(t)P_j=e^{-\lambda t}t^j[A_{X,j}+O(t)],\quad
 \rho_{X,j}(t)\longrightarrow A_{X,j}/\operatorname{Tr}A_{X,j}.
\tag{B22.35}
\]
The normalized block is an analytic faithful matrix near zero, so its entropy is analytic there. All support-birth logarithms have been moved into the classical weights and the explicitly retained coherence term of (B22.30). The finite-dimensional analyticity radius can be tiny; no blocklength-uniform derivative bound is claimed.

## B22.6. Logarithmic-cost relative-score representation

Bob is faithful at positive noise, so its filtration has one increment. Define the within-birth-block entropy
\[
 \widehat S_X(t)=\sum_jq_j^X(t)S(\rho_{X,j}(t)),\quad X=A,E,
\quad
 \widehat t_\rho(t)=2S(\rho_B(t))-2\widehat S_E(t)-\widehat S_A(t).
\tag{B22.36}
\]
Equations (B22.30)–(B22.31) give
\[
 0\le\widehat t_\rho(t)-t(\rho(t))\le3\log_2r.
\tag{B22.37}
\]
Initially `rho_X` lies entirely in `P_0`, so `hat t_rho(0)=t(rho)`. The displayed functional is an entropy representation with explicit error; it is **not** asserted to be the output of a common legal input channel after pinching A and E separately.

For exact local and joint optimizers `alpha,tau`, use each one's indicated actual filtration, and define
\[
 \widehat L_L(t)=a_n-\widehat t_\alpha(t),\quad
 \widehat L_J(t)=b_n-\widehat t_\tau(t),\quad
 \widehat W_n(t)=\widehat L_J(t)-2\widehat L_L(t).
\tag{B22.38}
\]
Let `W_n=L_J-2L_L` be the actual relative loss. Then
\[
 -6\log_2n\le W_n(t)-\widehat W_n(t)
 \le3\log_2(2n-1).
\tag{B22.39}
\]
This follows by writing `widehat t-t=d_X>=0`: `W-hat W=d_J-2d_L`, `d_L<=3log n`, `d_J<=3log(2n-1)`. Nonnegativity is not asserted for either hat loss.

At `t_n=(n-1)ln n`, the inherited actual shuffle estimate `|G_n-W_n(t_n)|<=8` gives the finite-scale bounds
\[
 \widehat W_n(t_n)-8-6\log_2n
 \le G_n\le\widehat W_n(t_n)+8+3\log_2(2n-1).
\tag{B22.40}
\]
Use `m_j=2^j n`. The dyadic sums of the explicit logarithmic errors are elementary:
\[
 \sum_{j\ge0}\frac{3\log_2(2m_j-1)}{2m_j}
 \le\frac{3\log_2n+6}{n},\quad
 \sum_{j\ge0}\frac{6\log_2m_j}{2m_j}
 =\frac{6\log_2n+6}{n}.
\tag{B22.41}
\]
Consequently, first for finite sums and then by the inherited gain summability,
\[
 \boxed{
 -\frac{6\log_2n+14}{n}\le
 T_G(n,p)-\sum_{j\ge0}\frac{\widehat W_{m_j}(t_{m_j})}{2m_j}
 \le\frac{3\log_2n+14}{n}.}
\tag{B22.42}
\]
The new series is absolutely convergent because `|hat W_m|<=G_m+8+6log m`. This is a controlled structural reduction, **not** a computable gain-tail upper bound: the signed within-birth-block sum still needs a new estimate. In particular the two optimizers' filtrations can differ, and nothing here pays their external local reoptimization mismatch or bounds their within-layer quantum entropies.

## B22.7. What has and has not advanced

Established: a precise support-ambiguity explanation for first-order rare-history kernels; an actual full-parameter two-event counterexample to naive probability power counting; an exact support-birth resummation on the real physical permutation process with a total `O(log n/n)` tail cost; finite-alphabet continuity that retains complete quantum conditioning.

Still required: an explicit bound on the **relative** within-birth-block quantum information, with compatible external comparison states and cumulative errors. The filtration count is polynomial, but the blocks and their retained quantum boundary can have exponential dimension. No effective actual vanishing `T_G`, new capacity interval, or final tight rate is claimed.

## B22.8. The input and environment birth filtrations share an exact weighted triangular kernel

For the actual channel at positive noise, the Choi matrix is faithful. On a minimal environment retain the full-Choi representation
\[
 K^c(X)=T^\dagger(I_B\otimes X)T,\quad
 H:=TT^\dagger=\overline{J_K},\quad
 \operatorname{Tr}_B H=I_A.
\tag{B22.43}
\]
The bar reflects the fixed Kraus-vectorization convention. Physical site permutations are real on the receiver. Kraus covariance gives
\[
 U_g^E T^\dagger=T^\dagger(\overline{U_g^B}\otimes U_g^A).
\tag{B22.44}
\]
In particular, since `T` is invertible,
\[
 \operatorname{ran}K^c(\rho)=T^\dagger(B\otimes\operatorname{ran}\rho),\quad
 \boxed{\mathcal S_j^E=T^\dagger(B\otimes\mathcal S_j^A).}
\tag{B22.45}
\]
Consequently
\[
 \dim P_j^E=(\dim B)\dim P_j^A.
\tag{B22.46}
\]
This statement concerns subspaces, not an orthogonal tensor factorization of the actual bath.

Use bases adapted to the orthogonal birth increments on input and environment. If `i<j`, every `v` in `P_j^E` is perpendicular to `T^dagger(B tensor S_(j-1)^A)`, so
\[
 (I_B\otimes P_i^A)T P_j^E=0.
\tag{B22.47}
\]
Thus `T` is block lower triangular in these two adapted bases. Its diagonal block
\[
 T_j=(I_B\otimes P_j^A)T P_j^E
\tag{B22.48}
\]
is square by (B22.46) and invertible because `T` is invertible and block triangular. The positive leading matrices in (B22.33) therefore satisfy the exact relation
\[
 \boxed{A_{E,j}=T_j^\dagger(I_B\otimes A_{A,j})T_j.}
\tag{B22.49}
\]
Indeed the coefficient of order `j` of the input Poisson series is supported in `S_j^A`, and all components in `S_(j-1)^A` are annihilated after projecting onto `P_j^E`. Only the diagonal input increment remains.

The positive squared diagonal block has a basis-free weighted Schur-complement description. Let `H_<j,<j` be the compression to `B tensor S_(j-1)^A` and let `H_jj` be the compression to `B tensor P_j^A`. Block Cholesky elimination gives
\[
 \boxed{T_jT_j^\dagger
 =H_{jj}-H_{j,<j}(H_{<j,<j})^{-1}H_{<j,j}.}
\tag{B22.50}
\]
All entries are those of the actual weighted Choi matrix, including its coherences. This is the same shorted-Choi structure independently developed in the root branch for one support cut.

Let `c=(4p/3)^n` for one block (and the corresponding total-physical-spin power for the joint channel). The Choi lower bound and the Schur-complement variational principle imply
\[
 \frac{c}{\dim B}I\preceq T_jT_j^\dagger\preceq H_{jj},\quad
 c I_{P_j^A}\preceq\operatorname{Tr}_B(T_jT_j^\dagger)
 \preceq I_{P_j^A}.
\tag{B22.51}
\]
For the lower bound, the Schur complement of `H>=aI` is at least `aI`: minimize the quadratic form over the eliminated coordinates. For the upper bound use positivity of the subtracted term, then `Tr_B H_jj=P_j^A` from (B22.43). Taking the trace in (B22.49) yields
\[
 \boxed{c\operatorname{Tr}A_{A,j}\le
        \operatorname{Tr}A_{E,j}\le\operatorname{Tr}A_{A,j}.}
\tag{B22.52}
\]
The finite-time environment block still receives higher-birth input blocks and their coherences. In the adapted bases the exact formula is
\[
 P_j^E K^c(\rho(t))P_j^E
 =\sum_{i,k\ge j}T_{ij}^\dagger
       (I_B\otimes P_i^A\rho(t)P_k^A)T_{kj},
\tag{B22.53}
\]
where `T_ij=(I_B tensor P_i^A)T P_j^E`. Only at the leading birth order does this reduce to (B22.49). Discarding the higher terms or renormalizing (B22.49) as though it were a trace-preserving channel would be false.

This is a concrete input/environment compatibility beyond an arbitrary pair of entropy decompositions. Schur complements compose associatively along nested cuts, so the weighted boundary can be propagated without changing its algebraic type. It remains unknown whether the resulting **signed Umegaki entropy** can be cumulatively bounded: determinant identities for triangular kernels do not imply the required entropy comparison.

## B22.9. A normalized birth channel and the nearest-layer covariance recurrence

Write
\[
 \Psi_j(X)=T_j^\dagger(I_B\otimes X)T_j,
 \qquad R_j=\operatorname{Tr}_B(T_jT_j^\dagger).
\tag{B22.54}
\]
This is completely positive with effect `R_j`: `Tr Psi_j(X)=Tr R_j X`.
The all-replacer bound (B22.51) makes `R_j` strictly positive, although its
smallest eigenvalue can be exponentially small. Define
\[
 \widetilde\Psi_j(X)
 =\Psi_j(R_j^{-1/2}XR_j^{-1/2}),\qquad
 \widetilde T_j=(I_B\otimes R_j^{-1/2})T_j.
\tag{B22.55}
\]
Then `Tr_B tilde T_j tilde T_j^dag=I`, so `tilde Psi_j` is CPTP. Since
`tilde T_j` is square invertible, it is an order embedding:
`tilde Psi_j(X)>=0` if and only if `X>=0`. More explicitly,
`tilde T_j tilde T_j^dag` is positive definite and has partial trace `I`.
With the same fixed conjugate-vectorization convention as (B22.43), it is
the Choi matrix of an auxiliary full-Choi channel whose complement is
`tilde Psi_j`, up to a fixed bath isometry.

For `A=A_(A,j)>0`, put `m_j=Tr R_j A`. The exact leading normalized birth
relation is
\[
 \frac{A_{E,j}}{\operatorname{Tr}A_{E,j}}
 =\widetilde\Psi_j\left(
 \frac{R_j^{1/2}A_{A,j}R_j^{1/2}}{m_j}\right),
 \qquad m_j=\operatorname{Tr}A_{E,j}.
\tag{B22.56}
\]
Thus normalization produces a Bayes-type spectral tilt of the input birth
state, with its actual probability `m_j`. It is not the same input block
`A/Tr A` unless the effect acts as a scalar there.

There is a further exact recurrence containing the physical generator.
For a physical transposition `e`, one more word gives
`U_e^X S_j^X subset S_(j+1)^X`. Since the transposition representation is
Hermitian and involutive, its block matrix in the birth increments is
tridiagonal:
\[
 P_i^XU_e^XP_j^X=0\quad\text{if }|i-j|>1,\qquad X=A,E.
\tag{B22.57}
\]
Taking the adjoint of (B22.44) for a transposition gives
`T U_e^E=(bar U_e^B tensor U_e^A)T`. Let
\[
 D_{ij}^e=(I_B\otimes P_i^A)
     (\overline{U_e^B}\otimes U_e^A)(I_B\otimes P_j^A).
\tag{B22.58}
\]
The upper-neighbor block of this identity is particularly simple:
\[
 \boxed{D_{j,j+1}^eT_{j+1}
        =T_j(P_j^EU_e^EP_{j+1}^E).}
\tag{B22.59}
\]
To check that no term was silently dropped, in `(TU_e^E)_(j,j+1)`
triangularity forces the summation index at most `j`, while tridiagonality
forces it at least `j`; in `((bar U_B tensor U_A)T)_(j,j+1)` the two
restrictions force it to equal `j+1`.

Equations (B22.53), (B22.56), and (B22.59) together are a closed algebraic
representation of the actual compatible birth boundary. Replacing each
block merely by an arbitrary normalized full-Choi channel would forget the
physical weighted Pauli and recurrence constraints. The generic bound
`R_j>= (4p/3)^n I` alone also permits exponential normalization costs. The
next proposition shows that this is a genuine issue for actual physical
swaps, even very close to the optimum in score per spin.

## B22.10. A two-site root can have exponentially small actual first-birth effect

This proposition concerns a normalization effect, not a violation of a
properly probability-weighted information budget.

Use the physical four-spin states (B22.12). On `k` modules let
\[
 |u\rangle=|0_L\rangle^{\otimes k},\quad
 |v\rangle=|1_L\rangle^{\otimes k},\quad
 |\psi_\pm^{(k)}\rangle=(|u\rangle\pm|v\rangle)/\sqrt2.
\tag{B22.60}
\]
These are legal vectors of the complete singlet `A_(4k)`. The physical
swap of sites `1,2` in just the first module sends `psi_+` to `-psi_-`.
Let `rho_+=|psi_+><psi_+|`, `rho_-=|psi_-><psi_-|`, use the actual
`K_(4k,p)`, and define the entire-bath newborn mass
\[
 c_E^{(k)}=\operatorname{Tr}
   (I-\operatorname{supp}K^c(\rho_+))K^c(\rho_-).
\tag{B22.61}
\]
Then for every `0<p<1/4`,
\[
 \boxed{
 0<c_E^{(k)}\le \zeta_p^k\le(\sqrt{65}/9)^k,
 \quad
 \zeta_p=\sqrt{ab}+\sqrt{(1-a)(1-b)},
 \quad a=\frac{1+3\eta^2}{4},\ b=\frac{1-\eta^2}{4},\
 \eta=1-4p/3.
 }
\tag{B22.62}
\]
The strict lower inequality follows, for instance, from the actual full
Choi lower bound and `rho_+ rho_-=0`; only the upper bound is needed below.

Here is a direct proof that retains the whole true bath. The pure-state
inverse-output identity (B22.20), valid for any two orthogonal pure inputs,
gives
\[
 1-c_E^{(k)}
 =\operatorname{Tr}X\beta^{-1}X^\dagger,\qquad
 \beta=K(\rho_+)>0,\quad
 X=K(|\psi_-\rangle\langle\psi_+|).
\tag{B22.63}
\]
This is an identity for the original complement, not for a measured bath.
Bob now performs the following legitimate measurement solely to obtain an
upper bound on `c_E`. In each module measure whether physical pair `12` is
in its singlet. For its projector `P_s`, local depolarization satisfies
\[
 (\mathcal N_p\otimes\mathcal N_p)^\dagger(P_s)
 =\eta^2P_s+(1-\eta^2)I/4.
\tag{B22.64}
\]
Indeed `P_s=(I-sum_a sigma_a tensor sigma_a)/4` and each Pauli is multiplied
by `eta` by the physical channel. The other two sites are traced. Restricted
to the logical pair `0_L,1_L`, this effect is diagonal with the two
probabilities `a,b`. Consequently every off-diagonal `u,v` matrix element
of this product measurement vanishes. With
`P_0=Bern(a)^(tensor k)`, `P_1=Bern(b)^(tensor k)`, its classical output obeys
\[
 \mathcal M(\beta)(z)=\frac{P_0(z)+P_1(z)}2,\qquad
 \mathcal M(X)(z)=\frac{P_0(z)-P_1(z)}2.
\tag{B22.65}
\]

For completeness, the required quadratic data processing also holds for
the possibly non-Hermitian `X`. The positive block matrix
\[
 \begin{pmatrix}X\beta^{-1}X^\dagger&X\\X^\dagger&\beta\end{pmatrix}
 =\begin{pmatrix}X\beta^{-1/2}\\\beta^{1/2}\end{pmatrix}
  \begin{pmatrix}\beta^{-1/2}X^\dagger&\beta^{1/2}\end{pmatrix}
 \succeq0
\tag{B22.66}
\]
remains positive under `id_2 tensor M`. Taking its Schur complement in
each classical output block and summing proves
\[
 \operatorname{Tr}X\beta^{-1}X^\dagger
 \ge\sum_z\frac{|\mathcal M(X)(z)|^2}{\mathcal M(\beta)(z)}.
\tag{B22.67}
\]
Equations (B22.63)--(B22.67) therefore imply
\[
 \begin{aligned}
 c_E^{(k)}
 &\le1-\frac12\sum_z\frac{(P_0(z)-P_1(z))^2}{P_0(z)+P_1(z)}\\
 &=2\sum_z\frac{P_0(z)P_1(z)}{P_0(z)+P_1(z)}\\
 &\le\sum_z\sqrt{P_0(z)P_1(z)}=\zeta_p^k.
 \end{aligned}
\tag{B22.68}
\]
The middle inequality is `2xy/(x+y)<=sqrt(xy)`. Finally the classical
fidelity/total-variation inequality is elementary by Cauchy--Schwarz:
\[
 \tfrac12\sum_z|P(z)-Q(z)|
 \le\sqrt{1-\left(\sum_z\sqrt{P(z)Q(z)}\right)^2}.
\tag{B22.69}
\]
For single Bernoulli laws its left side is `a-b=eta^2>=4/9`; hence
`zeta_p<=sqrt(1-eta^4)<=sqrt(65)/9`. This proves the uniform bound.

Connect the statement to the actual first birth effect in (B22.54).
The initial input support is `span psi_+`, and `psi_-` is a unit vector in
the first physical-word increment `P_1^A`: it is orthogonal to `psi_+` and
is produced by a single physical transposition. The output `K^c(rho_-)`
is supported in `S_1^E`, so its compression to the complement of `S_0^E`
equals its compression to `P_1^E`. Triangularity (B22.47) then gives
\[
 \boxed{\langle\psi_-|R_1|\psi_-\rangle=c_E^{(k)},
 \qquad\lambda_{\min}(R_1)\le(\sqrt{65}/9)^k.}
\tag{B22.70}
\]
Although the root acts on only two physical spins, no uniform or
inverse-polynomial lower bound for all normalized first-birth effects can
follow just from this local support. A bound weighted by the actual birth
probability is not excluded.

### The same small effect persists for rate-near-optimal inputs

Let `N` be even, `4k<=N-2`, and choose an exact optimizer
`alpha_(N-4k)` in the complete smaller singlet. The legal global input
\[
 \rho_N=\alpha_{N-4k}\otimes\rho_+,
 \quad \sigma_N=\alpha_{N-4k}\otimes\rho_-
\tag{B22.71}
\]
uses the core on the first `N-4k` spins and the cat on the remaining spins;
the root is the physical pair in its first module. A pure input has
`S(B)=S(E)` and score zero. Actual noise and the whole complement factor
over these disjoint modules, so the score is additive:
\[
 t(\rho_N)=a_{N-4k},\qquad
 \boxed{0\le a_N-t(\rho_N)\le64k.}
\tag{B22.72}
\]
The last inequality is the inherited constant-cost length reduction.
Writing the core bath as `epsilon_0`, its support projector is `P_0` and
`Tr P_0 epsilon_0=1`. Consequently
\[
 \begin{aligned}
 &\operatorname{Tr}(I-P_0\otimes\operatorname{supp}\epsilon_+)
        (\epsilon_0\otimes\epsilon_-)\\
 &\hspace{35mm}=1-\operatorname{Tr}(\operatorname{supp}\epsilon_+)\epsilon_-
  =c_E^{(k)}.
 \end{aligned}
\tag{B22.73}
\]
Thus the first-birth Rayleigh quotient in the full `N`-spin filtration has
the same upper bound: if `Q=supp alpha_(N-4k) tensor rho_-` then `Q` lies
in `P_1^A`, and the density `sigma_N` satisfies
`Tr R_1 sigma_N=c_E^(k)`. In particular `lambda_min R_1<=c_E^(k)`.
Taking `k=ceil((ln N)^2)` when permitted yields an `O((ln N)^2)` score
deficit and a first-birth effect smaller than every inverse power of `N`,
uniformly for all `0<p<1/4`. The family is rate-near-optimal; this alone
does not assert that the chosen core optimizer is mixed or high rank.

An optional explicit high-rank strengthening holds in a low-noise interval.
For `0<p<=1/256`, write `h_4(p)=h_2(p)+p log_2 3`. Physical unitality gives
`S(K_4(omega_4))>=S(omega_4)=1`; dephasing the true bath to its physical
Pauli label can only increase entropy and has entropy `4h_4(p)`. Hence
\[
 t_{K_4}(\omega_4)\ge1-8h_4(p)>5/8,
\tag{B22.74}
\]
where `h_4(p)<=p log_2(3e/p)<12/256=3/64`; the last bound follows from
monotonicity of `p log(3e/p)` here and `768e<4096`. Product four-spin inputs
and a pure two-spin singlet if needed therefore imply, for any even `m`,
\[
 a_m\ge\tfrac58\lfloor m/4\rfloor.
\tag{B22.75}
\]
Since `t(alpha)<=S(alpha)<=log_2 rank alpha`, every exact optimizer on
this core has rank at least `2^((5/8) floor(m/4))`. On this explicit
parameter interval, (B22.71) is consequently an exponentially high-rank,
polylogarithmic-deficit family with a superpolynomially small birth effect.
No numerical observation or preferred isolated noise parameter enters
any of these statements.

## B22.11. The probability-weighted born kernel is stable without normalization

The small-effect example does not obstruct working directly with the
unnormalized physical kernel. If `C,D>=0`, `m=Tr(C+D)`, and `m>0`, the cq
identity (B22.10) gives
\[
 0\le\Omega(C,D)
 \le m h_2\!\left(\frac{\operatorname{Tr}C}{m}\right)\le m.
\tag{B22.76}
\]
Apply this to the actual birth map `Psi_j` with effect `R_j`. Its exact
weighted version is
\[
 \boxed{
 \begin{aligned}
 0&\le\Omega(\Psi_j(C),\Psi_j(D))\\
 &\le m_j h_2\!\left(\frac{\operatorname{Tr}R_jC}{m_j}\right)
 \le m_j,\qquad
 m_j=\operatorname{Tr}R_j(C+D).
 \end{aligned}}
\tag{B22.77}
\]
There is no inverse of `R_j` and no division cost when `m_j` tends to zero.
For example the identical newborn matrices in the cat root have
`Omega(C_E,C_E)=2c_E^(k)`, exponentially small rather than large.

For the general rare two-event kernel, the root branch's one-cut
shorted-Choi map has the same effect bound `R<=I`, so its newborn input
matrices obey
`C_(E,e)=Psi(C_(A,e))`, `C_(E,f)=Psi(C_(A,f))`, up to a fixed bath isometry.
With
`m_A=Tr(C_(A,e)+C_(A,f))<=2`, (B22.8) and the faithful Bob output imply
the all-block coefficient bound
\[
 \boxed{0\le\lim_{q\downarrow0}\Gamma_{ef}(q;\rho)/q
 \le3m_A\le6.}
\tag{B22.78}
\]
All constants are independent of the physical block size, bath dimension,
and the positive noise parameter. The limit is still taken at fixed block
size and fixed positive noise; this does not assert a uniform error term
or continuity of that coefficient at `p=0`.

Thus the normalization obstruction has a precise scope. It rules out
claiming that every normalized birth channel is uniformly well-conditioned,
even for rate-near-optimal actual inputs. It does not rule out an estimate
that charges the genuine branch probability. The remaining task is to
control the **signed joint-minus-external-local sum** of such probabilities
and conditional label uncertainties, including repeated exposure of roots
and all within-birth coherences. Neither the bound (B22.77) nor the
one-retained-root budget alone gives that cumulative estimate.

## B22.12. The whole environment-birth record is an actual input POVM

The normalization effects `R_j` are only diagonal compressions of a
complete physical instrument. For the same actual filtration define
\[
 \mathsf E_j=\operatorname{Tr}_B(TP_j^ET^\dagger),\qquad
 \mathcal I_j(X)=P_j^ET^\dagger(I_B\otimes X)TP_j^E.
\tag{B22.79}
\]
Each `mathsf E_j>=0`, and the trace-preserving complement gives
\[
 \boxed{\sum_j\mathsf E_j=I_A,\qquad
 \operatorname{Tr}\mathcal I_j(X)=\operatorname{Tr}\mathsf E_jX.}
\tag{B22.80}
\]
Indeed the environment increments sum to the identity on the whole common
actual bath support, and `Tr_B TT^dag=I_A`. The triangle (B22.47) also gives
\[
 \boxed{\mathsf E_j\mathcal S_{j-1}^A=0,\qquad
 P_j^A\mathsf E_jP_j^A=R_j.}
\tag{B22.81}
\]
The first follows because every input row of `TP_j^E` in `S_(j-1)^A`
vanishes. The second follows by selecting its diagonal input block.
Thus the actual probability of environment birth label `j` is
`Tr mathsf E_j rho(t)`, and not in general `Tr R_j P_j^A rho(t)P_j^A`:
higher layers and their coherences in (B22.53) remain relevant.

The map `X -> sum_j |j><j| tensor I_j(X)` is CPTP. It can therefore be
used as one common legal comparison instrument for two actual inputs,
retaining the output block and its record. Its unflagged output is the
pinched true bath, so it cannot replace the original complement without
paying the coherence entropy from (B22.30). It does not identify
independently normalized birth blocks as the outputs of a common input
channel.

The same geometry holds for a common comparison filtration initialized by
`P_0=supp(tau+alpha tensor alpha)`: `T`, its triangular decomposition,
the common birth POVM, the Schur effects and all finite-time block identities
remain valid for both states. A strict soft mixture of those initial states
is faithful on that common `P_0`, and its leading nonzero birth matrices are
faithful. For either individual initial state, however, the leading matrix
in a common block can have smaller support or even vanish. The individual
normalized block entropy need not be analytic at zero on this common
filtration. No such analyticity assertion is used in the entropy bound or
the common instrument representation.

## B22.13. Common-compensator continuity improves the endpoint representation error

This last refinement changes only the explicit error of the representation;
it does not bound its unknown signed within-birth sum.

For any projective decomposition with at most `r` outcomes define its
efficient measurement entropy reduction
\[
 F_{\mathcal P}(\rho)=S(\rho)-\sum_jq_jS(\rho_j),\qquad
 0\le F_{\mathcal P}(\rho)\le\log_2r.
\tag{B22.82}
\]
It has a dimension-independent continuity modulus. If
`delta=||rho-sigma||_1/2`, then
\[
 \boxed{|F_{\mathcal P}(\rho)-F_{\mathcal P}(\sigma)|
 \le f_r(\delta):=\delta\log_2r+
 (1+\delta)h_2\!\left(\frac{\delta}{1+\delta}\right).}
\tag{B22.83}
\]
To prove it without two separate entropy continuity costs, consider a binary
mixture `omega=p rho_0+(1-p)rho_1`. Denote the mixture label by `L`, and
let the projective instrument produce the retained block `Z` and outcome
`J`. Directly expanding the conditional entropy of `Z` gives the exact
mixing defect
\[
 \begin{aligned}
 \kappa
 &:=F_{\mathcal P}(\omega)-pF_{\mathcal P}(\rho_0)
          -(1-p)F_{\mathcal P}(\rho_1)\\
 &=\chi(\{p,\rho_0;1-p,\rho_1\})-I(L:Z\mid J).
 \end{aligned}
\tag{B22.84}
\]
Data processing through the common instrument implies
`I(L:JZ)<=chi`, while `I(L:Z|J)>=0`. Hence
`0<=I(L:J)<=kappa<=chi<=h2(p)`. In particular `F_P` is concave with a
binary mixing defect in `[0,h2(p)]`. Use the Jordan common-state
construction used to prove (B22.23), now with range `[0,log r]`, to obtain (B22.83).
This proof applies to singular states and does not need within-block
analyticity. The right side is increasing for `0<=delta<=1`.

For exact optimizers `tau` and `alpha` at blocklength `m`, set
`sigma=alpha tensor alpha`, and use one common birth filtration starting
from `supp(tau+sigma)`, on the actual two-block input and entire bath.
It has at most `r_m=2m-1` layers. Define
\[
 d(\rho)=F_{\mathcal P_A}(\rho)+2F_{\mathcal P_E}(K^c\rho),
 \qquad\widehat t(\rho)=t(\rho)+d(\rho),
\tag{B22.85}
\]
where `K` here means the actual two-block channel. Its common signed
within-birth loss is
\[
 \widehat W_m(t)
 =[b_m-\widehat t(\tau_t)]
  -[2a_m-\widehat t(\sigma_t)],\quad
 \tau_t=(P_{m,t}\otimes P_{m,t})\tau,
 \quad\sigma_t=(P_{m,t}\otimes P_{m,t})\sigma.
\tag{B22.86}
\]
At time zero both compensators vanish because the two initial supports
are contained in the common zeroth layer. Contractivity of the true
complement and (B22.83) give, with
`delta_t=||tau_t-sigma_t||_1/2`,
\[
 |d(\tau_t)-d(\sigma_t)|\le3f_{r_m}(\delta_t).
\tag{B22.87}
\]

Use the inherited actual central-shuffle entropy contraction from C21.10:
each of `tau_t,sigma_t` has relative entropy to `omega_m tensor omega_m`
at most `2 log_2 d_m exp[-t/(m-1)]`. Pinsker and a triangle inequality
therefore yield
\[
 \delta_t\le2\sqrt{\ln2\,\log_2d_m\,e^{-t/(m-1)}}.
\tag{B22.88}
\]
Read the endpoint at the still explicit, slightly longer time
\[
 t'_m=3(m-1)\ln m,\qquad x=2\sqrt{\ln2},\qquad
 C=1+\log_2(2e/x).
\tag{B22.89}
\]
For all even `m>=2`, `delta_(t'_m)<=x/m<=1`. The original exact score
endpoint estimate is at most `8/m^2`. Since `log r_m<=log(2m)` and
`(1+delta)h2(delta/(1+delta))<=delta log2(2e/delta)` for `delta<=1`,
(B22.87) proves
\[
 \boxed{
 |G_m-\widehat W_m(t'_m)|
 \le\frac8{m^2}+\frac{3x}{m}(2\log_2m+C).
 }
\tag{B22.90}
\]
Finally, sum finite dyadic differences and then pass to the convergent
series. The identities `sum_j 4^-j=4/3`, `sum_j j4^-j=4/9`, and
`sum_j8^-j=8/7` give the explicit error
\[
 \boxed{
 \left|T_G(n)-\sum_{j\ge0}
 \frac{\widehat W_{2^jn}(t'_{2^jn})}{2^{j+1}n}\right|
 \le\frac{32}{7n^3}
 +\frac{2x}{n^2}(2\log_2n+C+2/3).
 }
\tag{B22.91}
\]
The comparison sum is absolutely convergent because its difference from
the nonnegative convergent gain series is absolutely summable by
(B22.90). This improves the common-filtration representation error to
`O(log n/n^2)` by endpoint cancellation and a longer legal shuffle.
The new right side is **not** an upper bound for `T_G`: the signed sum
inside the absolute value remains to be controlled.
