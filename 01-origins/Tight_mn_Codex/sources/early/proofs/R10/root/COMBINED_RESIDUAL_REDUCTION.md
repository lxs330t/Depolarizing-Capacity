# Exact residual problem after general-parameter subcode expurgation and typical-spin truncation

All information logarithms are base 2. No proof uses a fixed internal value of p. Let n>=4 be even, p in [0,1/4], A_n=M_(n,0), and K_(n,p)=N_p^n Ad_(V_n). Complete references, true complements and both full multiplicity spaces are retained.

## 1. Constrained code classes

For L physical sites, let C_(L,k) be the set of physical code projections Q that obey

 Q E^dagger F Q = c_(E,F) Q for all Pauli E,F of weight <=k.

This is the exact Knill--Laflamme condition for correcting the specified error set. Scalar coefficients may be nonzero, so degenerate codes are included. The class is independent of physical noise p. It is a property of the prepared code subspace, not an assertion that only weight<=k errors occur.

Let B_(L,k)=sum_(w=0)^min(2k,L) 3^w binom(L,w), g(1)=0 and g(s)=s^2 h2(1/s^2) for s>=2. Define g_l=g(B_(n,k)) and g_j=g(B_(2n,k)). For k=1 the actual singlet compression improves these to g_l=g((n-1)(n-2)/2), g_j=g(n^2-3n+1).

For any finite channel with the indicated input space, write b^k for its local flat optimum restricted to C_(n,k), T^k for the two-half flat optimum restricted to C_(2n,k), and F^k=T^k-2b^k. Product local codes belong to the joint class because each local factor corrects every weight<=k error; hence F^k>=0.

The geometry branch's entropy-expurgation theorem gives

 0<=b-b^k<=g_l, 0<=T-T^k<=g_j.

The selected near-score piece need NOT have rank>=rank(P)/s^2. That rank bound belongs to each first greedy extraction; the near-score piece may occur later. It does have rank at least 2^(t(P)-g(s)) whenever that lower bound exceeds one, because t(Q)<=log rank Q.

Subtracting local optima proves the exact two-sided relation

 -2g_l <= F-F^k <= g_j.

Combining the inherited general-channel flat normal form gives

 F^k-2g_l-2c_(d_n) <= G_n <= F^k+g_j+c_(d_n^2),
 c_d<=log(1+ln d).

## 2. Add the actual typical-spin comparison

Let J<=n/2+1 retain output spin flags j<J, retaining their entire conditional multiplicity channels and normalizing the input-independent total good probability. Denote the resulting mathematical comparison channel by K^good_(n,p,J). Its physical implementation would require conditioning, so it is not silently substituted for the original resource. The geometry branch proves the actual optimized-score comparison explicitly.

Let epsilon(p) be the true discarded flag probability and epsilon_bar a uniform upper bound. The actual singlet spin law gives epsilon(p)<=(n+1)exp(-J^2/n) when J<=n/2, and zero at J=n/2+1.

Every normalized conditional flag has the same reference marginal. Therefore |t_K(tau)-t_Kgood(tau)|<=4epsilon S(tau), local optimized scores differ by <=4n epsilon, and joint optimized scores by <=16n epsilon. Thus |G_n-G_n^good|<=24n epsilon.

Define F_(n,k,J)^good(p) using BOTH local and joint constrained flat optimizations of this same good comparison channel, with the SAME physical exact-k correction condition. The expurgation theorem is channel-independent, so it applies to Kgood without pretending its Kraus operators are the physical Pauli errors. It is the subspace condition which is imposed, regardless of the channel being scored.

Consequently the fully general-parameter reduction is

 F_(n,k,J)^good(p)-2g_l-2c_(d_n)-24n epsilon_bar
 <=G_n(p)
 <=F_(n,k,J)^good(p)+g_j+c_(d_n^2)+24n epsilon_bar.

This holds for every p in [0,1/4], n>=4 even, every integer k>=0 and every legal cut J with the displayed tail bound. No capacity positivity, special seed, numerical rate or parameter sampling is a premise.

## 3. Explicit sublinear costs

For 1<=2k<=L,

 g(B_(L,k)) <=4k log(3L)+2log(2k+1)+log e.

Choose k_n=floor(sqrt(n)/(8ceil(log(6n)))). This integer is computed exactly as isqrt(n)//(8ceil(log2(6n))). If k_n=0, g=0 exactly. Otherwise the joint cost is at most sqrt(n)/2+2log(2k_n+1)+log e, and the local cost is no larger. Thus expurgation costs O(sqrt n) with an explicit all-n formula.

Choose J_n=min{n/2+1,ceil(sqrt(5n ceil(log2(n+1))))}. This is also an integer-only formula. Since ceil(log2(n+1))>=ln(n+1), epsilon_bar<=(n+1)^(-4), so the extra net-gain error is <=24n/(n+1)^4. Its normalized dyadic tail is <=128/(5N^4).

More generally k=floor(n^alpha) for fixed alpha<1 costs O(n^alpha log n). These are explicit power/logarithm envelopes and can be accumulated effectively on fusion's geometric scales. A sharper counting bound is available when 2k/L<=3/4:

 B_(L,k) <=2^(L h4(2k/L)).

Indeed under the Pauli distribution with total error q=2k/L, each individual string of weight<=2k has probability at least 2^(-L h4(q)); their total probability is <=1. Therefore g(B_(L,k))<=2L h4(2k/L)+log e. In particular every k=o(L) imposes only o(L) score loss, although a specific effective sequence must be chosen for a quantitative tail.

## 4. What is now the single unresolved quantity?

It is F_(n,k_n,J_n)^good(p): joint-versus-local optimized score on exact growing-distance codes, with typical spin flags and complete multiplicities. Proving a uniform effective upper envelope for this quantity closes the structural remainder through Section2. This quantity is NOT proved small merely because its codes correct k_n errors. For every fixed positive p, typical Pauli weight is linear in n whereas k_n is sublinear.

For a constrained code W:C^D->A_n^2, let V=V_n tensor V_n and L_(nu,mu)=W^dagger V^dagger U_nu^dagger U_mu V W. Then

 Xi_(mu,nu)=L_(nu,mu)^T - (Tr L_(nu,mu)/D) I_D

vanishes whenever the Pauli difference U_nu^dagger U_mu has weight<=2k_n. The full canonical correlation matrix remains

 rho_RE - (I_D/D) tensor rho_E
 = (1/D) sum_(mu,nu) sqrt(w_mu(p)w_nu(p)) Xi_(mu,nu) tensor |mu><nu|.

Its remaining high-weight and cross-weight blocks must obey the actual common-W constraints. No entropy or local-product bound on those blocks has been proved. The good-spin version is obtained by the exact channel flag decomposition, not by deleting arbitrary Pauli rows. This is a concrete remaining operator problem rather than a completed converse.

## 5. Honest closure statement

The reduction imposes an actual p-independent algebraic property on near-optimal codes at a controlled summable loss. It is more than a parameter relabeling and does not rely on a low-rank test code. It does not prove all-code low-product-preimage cost, a uniform effective regularization modulus, a matching numerical bound or an analytic formula for R_*(p).
