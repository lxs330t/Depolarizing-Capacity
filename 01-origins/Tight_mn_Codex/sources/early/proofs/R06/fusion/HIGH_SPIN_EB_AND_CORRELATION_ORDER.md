# A uniform high-spin branch theorem and exact correlation-order hierarchy

This note contains all-even-blocklength theorems, not extrapolations from K8. They identify exact finite-order structure at the high-spin edge. Their weights are exponentially small at fixed nonzero noise, so these theorems alone do not prove a capacity converse or H.

## 1. Definitions

Let n=2k>=4, and let N_eta be the physical depolarizing channel
\[
 N_\eta(X)=\eta X+(1-\eta)\operatorname{Tr}(X)I_2/2,
 \qquad -1/3\le\eta\le1.
\]
The input is an arbitrary density operator on the complete singlet multiplicity M_(n,0), of dimension d=Catalan(k). Let V encode it into n physical qubits. Write the output as
\[
 N_\eta^{\otimes n}(V\rho V^\dagger)
 =\bigoplus_j\frac{I_{2j+1}}{2j+1}\otimes F_j(\rho).
\]
Every p_j=Tr F_j(rho) is independent of rho, by permutation irreducibility (proof in FULL_K8_KERNEL.md). Put
\[
 w=\frac{1-\eta^2}{4},\qquad w_0=\eta^2+w.
\]
If eta=1, all high-spin branches discussed below have probability zero; normalized branch statements are understood only when their probability is positive.

## 2. Uniform theorem: the highest nonconstant-spin branch is rank-one EB

Let S range over the M=(1/2)binom(2k,k) unordered balanced partitions S|S^c. Let phi_S be the unique singlet obtained by coupling the symmetric spin k/2 spaces on the halves. In a computational basis string x having k downspins, write a=|x intersect S|. Then
\[
 \langle x|\phi_S\rangle=
 \frac{(-1)^a}{\sqrt{k+1}\binom{k}{a}}.                       \tag{1}
\]
Indeed the normalized symmetric spin state with a downspins has amplitude1/sqrt(binom(k,a)); the singlet coupling has coefficient(-1)^a/sqrt(k+1), and binom(k,k-a)=binom(k,a).

Let v_S in C^n be the standard-representation vector with entries+1/sqrt(n) on S and-1/sqrt(n) on S^c. Its sum is zero and norm is1. The following are a rank-one POVM and a measure-and-prepare channel:
\[
 E_S=\frac{2}{k+1}|\phi_S\rangle\langle\phi_S|,
 \qquad \mathcal E_{\rm bal}(X)=\sum_S\operatorname{Tr}(E_SX)
                                      |v_S\rangle\langle v_S|. \tag{2}
\]
The output standard space has dimension n-1=2k-1. Put R_(n-1)(X)=Tr(X)I_(n-1)/(n-1).

**Theorem.** The spin j=k-1 probability is
\[
 \boxed{p_{k-1}=(2k-1)w^{k-1}[kw_0+(k-1)w].}               \tag{3}
\]
When p_(k-1)>0, its normalized channel satisfies the exact, full-input identity
\[
 \boxed{\frac{F_{k-1}}{p_{k-1}}
 =t_k\mathcal E_{\rm bal}+(1-t_k)R_{2k-1},\quad
 t_k=\frac{k\eta^2}{k\eta^2+(2k-1)w}\in[0,1].}             \tag{4}
\]
Thus this branch is entanglement breaking for every n and every physical eta. All fusion-sector coherences are included. The finer rank-one POVM outcome record is a legitimate self-complementary classical enhancement, followed by state preparation.

### 2.1 POVM normalization

The S_n orbit of the projectors |phi_S><phi_S| commutes with the irreducible S_n action on M_(n,0). Therefore its sum is(M/d)I. Since
\[
 \frac Md=\frac{\binom{2k}k/2}{\binom{2k}k/(k+1)}=\frac{k+1}{2},
\]
equation(2) sums to identity. No projective-design assumption is used.

### 2.2 Two-site commutant controls the full one-downspin matrix

Let |i> be the physical state with a unique downspin at site i, all other spins up. For i!=j, define the logical pulled-back operator
\[
 O_{ij}=V^\dagger(N_\eta^{\otimes n})^\dagger(|j\rangle\langle i|)V.
\]
It commutes with permutations of all sites except i,j. Decompose the singlet using this pair versus the remaining n-2 sites:
\[
 M_{n,0}\cong M_{2,0}\otimes M_{n-2,0}
          \oplus M_{2,1}\otimes M_{n-2,1}.                  \tag{5}
\]
The first factors have dimension1; the second factors carry inequivalent irreducible S_(n-2) modules. Therefore the commutant is two-dimensional. Its basis can be chosen as I and the logical swap S_ij=V†SWAP_ij V, whose eigenvalues on the pair-spin0,1 sectors are-1,+1. Consequently O_ij=A I+B S_ij. Similarly O_ii is scalar, because restricting[k,k] to S_(n-1) gives the single irreducible[k,k-1].

Evaluate these two scalars on a tensor product of k physical singlet pairs. Its output is a tensor product of pair states w0 P0+w P1. In the pair computational basis, the00 diagonal is w; the01 diagonal is(w0+w)/2; the01,10 offdiagonal is(w-w0)/2=-eta^2/2. Thus the physical one-downspin output Y has
\[
 Y_{ii}=\frac{w_0+w}{2}w^{k-1},\quad
 Y_{ij}=\begin{cases}-\frac{\eta^2}{2}w^{k-1},&i,j\text{ paired},\\0,&i,j\text{ from different pairs}.\end{cases}
\]
The corresponding swap expectations are-1 and1/2. Solving A-B=-eta^2 w^(k-1)/2 and A+B/2=0 yields the universal operator formula
\[
 Y_{ij}=\frac{\eta^2}{3}w^{k-1}
       [\operatorname{Tr}(S_{ij}\rho)-1/2],\quad i\ne j.     \tag{6}
\]
This proves the formula for all inputs by the two-dimensional commutant, not by assuming pair-product inputs are general.

Only total spins k and k-1 occur at magnetic number m=k-1. The spin-k component is w^k|u><u|, where u=(1,...,1)/sqrt(n): the all-up diagonal gives p_k=(2k+1)w^k, and SU(2) invariance fixes its other magnetic weights. Removing it gives Y_std=Y-w^k|u><u|. Its trace is
\[
 \operatorname{Tr}Y_{\rm std}=w^{k-1}[kw_0+(k-1)w].          \tag{7}
\]
Multiplication by the spin-carrier dimension2k-1 proves(3). The coefficient of Tr(S_ij rho) in the offdiagonal matrix of the normalized standard-space output is
\[
 \frac{\eta^2}{3[kw_0+(k-1)w]}.                             \tag{8}
\]

### 2.3 The balanced-frame coefficient

By the same two-site commutant, the offdiagonal pulled-back operator of E_bal is A_E I+B_E S_ij. Set
\[
 h=\frac1d\operatorname{Tr}S_{ij}=\frac{k-2}{2k-1}.          \tag{9}
\]
To derive this, the singlet identity J_tot^2=0 gives
sum_(i<j) S_ij=k(k-2)I, and all transpositions have equal trace.

For a balanced partition S, the seed swap expectation is1 if i,j lie in the same half. If they lie in opposite halves it is-1/k: writing J_S+J_(S^c)=0 and J_S^2=k(k+2)/4 gives
\(\langle\sigma_i\cdot\sigma_j\rangle=-(k+2)/k\) for cross pairs, hence swap=(1+sigma dot)/2=-1/k. Uniform balanced partitions put i,j in the same half with probability(k-1)/(2k-1), and in opposite halves with probability k/(2k-1). Since(v_S)_i(v_S)_j is+1/n or-1/n, taking the trace of the pulled-back operator and its product with S_ij gives
\[
 A_E+B_Eh=-\frac1{n(n-1)},\qquad
 A_Eh+B_E=\frac1{2(n-1)}.                                  \tag{10}
\]
Solving, for k>=2,
\[
 B_E=\frac1{3k}.                                           \tag{11}
\]
Both E_bal and R_(n-1) have diagonal1/n in the n-dimensional standard embedding; all their row sums vanish. Thus matching the swap coefficient matches every entry. The ratio of(8) to(11) is exactly t_k in(4); the remaining constant term is fixed by trace and row sums. This completes the theorem.

For eta=11/15,k=4, t_4=242/333, recovering the exact35-outcome certificate. For k=2,t_2=121/160: the balanced frame has3 states and is the earlier trine measurement channel, up to input/output basis choices. Thus this theorem unifies the trine and35-outcome branches.

## 3. Exact high-spin correlation-order hierarchy

**Theorem.** Let r=0,...,k. The full spin j=k-r multiplicity channel F_(k-r) is determined exactly by all input physical marginals on subsets of size at most2r. This is a statement about the frozen singlet input and the permutation-covariant physical channel. It remains true with an arbitrary external quantum reference if one retains the corresponding reference-plus-subset operators.

**Proof.** At magnetic number m=k-r, choose the computational basis |I> indexed by r-element subsets I of downspin sites. The pulled-back matrix element
\[
 V^\dagger(N_\eta^{\otimes n})^\dagger(|J\rangle\langle I|)V
\]
commutes with all permutations outside S=I union J, and |S|<=2r. Split s=|S| sites from the rest. The global singlet fusion decomposition is
\[
 M_{n,0}\cong\bigoplus_t M_{s,t}\otimes M_{n-s,t}.           \tag{12}
\]
Under permutations of the rest, each M_(n-s,t) is an inequivalent irreducible Specht module. Its commutant on(12) is
\[
 \bigoplus_t\operatorname{End}(M_{s,t})\otimes I.            \tag{13}
\]
Every element of(13) is the compression of an SU(2)-invariant observable supported on the s selected sites: decompose those sites as directsum_t V_t tensor M_(s,t), and choose an arbitrary I_(V_t) tensor A_t. The unique spin-t singlet contraction between the two sides then acts as A_t tensor I on(12). Therefore every pulled-back matrix element is determined by the input marginal on S. Projecting the weight-r output matrix onto its highest-weight spin k-r subspace is linear, and hence retains this dependence. The argument applies coefficientwise in an external reference, proving the complete assertion. QED.

For fixed r, output multiplicity d_(n,k-r)=binom(n,r)-binom(n,r-1)=O(n^r), while the list of required marginals has O(n^(2r)) elements. This is an exact correlation-order/operator-embedding connection. It is not a CPTP map that simultaneously produces all overlapping marginals without disturbance.

## 4. Why the uniform theorem does not close the capacity problem

The two highest-spin probabilities are
\[
 p_k=(2k+1)w^k,\qquad
 p_{k-1}=(2k-1)w^{k-1}[kw_0+(k-1)w].
\]
For the frozen noise w=26/225<1, these are exponentially small in k up to polynomial factors. Most probability resides far from the high-spin edge; the exact high-spin correlation-order theorem then requires r proportional to n. Thus neither finite-order marginals nor a Gaussian approximation to the spin-label law can be assumed to capture the rate-carrying multiplicity operators.

A reference-independent bulk estimate follows directly from the physical total-spin operator:
\[
 J_{\rm tot}^2=\frac{3n}{4}I+\frac12\sum_{i<j}\boldsymbol\sigma_i\cdot\boldsymbol\sigma_j.
\]
Every pair term is attenuated by eta^2 under the Heisenberg channel, while the input has J_tot^2=0. Hence
\[
 \boxed{\sum_jp_jj(j+1)=\frac{3n}{4}(1-\eta^2)=3nw,\qquad
 \Pr(j\ge J)\le\frac{3nw}{J(J+1)}.}                    \tag{15}
\]
For every fixed delta>0, j=O(sqrt(n/delta)) with probability at least1-delta; for a fixed linear cutoff epsilon*n, its tail probability isO(1/n). At the frozen noise the mean is26n/75. Therefore r=k-j is linear in n on a set carrying asymptotically all probability. This is a rigorous limitation of the fixed-r correlation-order edge theorem, independent of any Gaussian approximation.

Theorems(3)--(4) provide a rigorous all-length family of EB branches and explicit rank-one enhancements, usable in loss decompositions. To prove H, one still needs control of the bulk branches and their coupling to marginal suboptimality. No all-length zero-capacity or T2-zero statement follows.

## 5. K8 balanced POVM: exact local information geometry and blind directions

The35 seed projectors P_S=|phi_S><phi_S| have Gram matrix G_(ST)=Tr(P_SP_T). Their overlap is1 for S=T,1/16 when the selected halves meet in1 or3 sites, and1/36 when they meet in2 sites. Thus144G is an integer35x35 matrix. Direct exact multiplication verifies
\[
 (144G-120I)(144G-150I)(144G-360I)=0,
\]
and the first two trace moments give multiplicities14,20,1. Consequently the projector Gram spectrum is
\[
 5/6\ (14),\qquad25/24\ (20),\qquad5/2\ (1).                \tag{14}
\]
The1-dimensional eigenvector is the identity component. The rank-one POVM effects are E_S=(2/5)P_S, so its Hilbert--Schmidt frame map
\(\mathcal A(X)=\sum_S\operatorname{Tr}(E_SX)E_S\)
has nonzero spectrum(4/25) times(14). Its remaining161 traceless directions are invisible to this POVM.

At the maximally mixed input pi=I14/14 every outcome has probability1/35. For a Hermitian traceless perturbation X,
\[
 b_{\pi}(X)=\frac{14}{\ln2}\operatorname{Tr}X^2,
 \qquad b_{M(\pi)}(M(X))=\frac{35}{\ln2}\sum_S[\operatorname{Tr}(E_SX)]^2.
\]
Therefore the **unreferenced tangent** contraction eigenvalues are1/3 on14 directions,5/12 on20 directions, and0 on161 directions. This does not assert a global relative-entropy contraction coefficient, nor a complete quantum-memory coefficient. It shows quantitatively why this one EB branch cannot, by itself, detect all logical directions or supply the missing loss compensation.

### 5.1 Uniform tangent coefficient of the prepared EB branch

The pair-swap component can be described for every n=2k. Let d=Catalan(k), h=(k-2)/(2k-1), and T_ij=S_ij-hI. The singlet identities give
\[
 \sum_{j\ne i}T_{ij}=0.
\]
The permutation representation on unordered pairs decomposes as the trivial representation, the(n-1)-dimensional standard representation, and the irreducible[n-2,2] of dimension D=n(n-3)/2. The row-sum identities remove the first two components. Since Tr(T_ij^2)=d(1-h^2)>0, the equivariant map from the pair module to logical operators is nonzero and has exactly the irreducible[n-2,2] image. Thus the centered-swap frame map is scalar on its image and zero on its orthogonal complement:
\[
 \sum_{i<j}|T_{ij})(T_{ij}|=\gamma_k\,P_{[n-2,2]},\quad
 \gamma_k=\frac{\binom n2d(1-h^2)}{D}
 =\frac{3d(k^2-1)}{(2k-1)(2k-3)}.                          \tag{16}
\]
Here(X|Y)=Tr(X†Y) and P is the Hilbert--Schmidt orthogonal projector.
For any traceless input tangent X, the output E_bal(X) has zero diagonal and offdiagonal Tr(T_ijX)/(3k). Therefore
\[
 \|\mathcal E_{\rm bal}(X)\|_2^2
 =\frac{2\gamma_k}{9k^2}\|P_{[n-2,2]}X\|_2^2.              \tag{17}
\]
At pi=I_d/d the output is I_(n-1)/(n-1). The input BKM metric is d||X||_2^2/ln2; the output metric is(n-1)||E_bal(X)||_2^2/ln2. The exact contraction eigenvalue is consequently
\[
 \boxed{\kappa_k=\frac{2(k^2-1)}{3k^2(2k-3)}
 \quad\text{on }[n-2,2],\qquad0\text{ on all other traceless directions}.} \tag{18}
\]
The normalized noisy branch Phi_(k-1)=t_k E_bal+(1-t_k)R has coefficient t_k^2 kappa_k. This is an exact local unreferenced metric statement. It does not assert a global entropy inequality or a quantum-memory SDPI.

The exact rational script certify_pair_frame_geometry.py checks the centered swap Gram polynomial, row identities, dimension, and coefficient for n=4,6,8,10. It gives kappa=1/2,16/81,1/8,16/175, respectively. The all-block proof is(16)--(18), not extrapolation of those checks.

## Primary representation-theoretic bridge

Peccati and Pycke, *Hoeffding spaces and Specht modules*, arXiv:0904.3086, Proposition2 gives the multiplicity-free decomposition of the r-subset permutation module into Specht shapes[n-l,l], l=0,...,r; their Theorem1 identifies these components with symmetric Hoeffding orders for sampling without replacement. The r=2 case is the pair-module decomposition used in(16). This is a precise function-to-representation dictionary supporting the present pair-correlation calculation. It supplies no quantum entropy extremality or input-optimization theorem. The quantum statements(3)--(4),(12)--(18) are derived above from the physical channel and singlet compression.

There is also a simple phase interpretation of(6). In a real singlet basis every swap S_ij is real symmetric. A Hermitian logical perturbation X which is purely imaginary is orthogonal to I and all S_ij; hence F_(k-1)(X)=0 exactly. The full physical depolarizing channel is injective for eta!=0, so such information survives in other output spin sectors. The input-independent spin label, the pair-correlation EB edge, and the remaining multiplicity operators therefore describe different parts of the information. No conclusion that higher-order or imaginary coherence alone guarantees a positive rate is implied.
