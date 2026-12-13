# A linear pointwise fusion obstruction entirely inside the singlet product sector

Fix the physical qubit channel \(N=\mathcal D_{1/5}\), with total Pauli
error probability \(1/5\), and a fixed finite \(\lambda\ge1\). For any
physical input state, write

\[
T_\lambda(\rho)=\lambda I_c(\rho,N^{\otimes n})-(\lambda-1)S(\rho).
\]

The optimized quantity under investigation is
\(a_{n,\lambda}=\max_{\rho\in\mathscr D(\mathcal S_n)}T_\lambda(\rho)\),
where \(\mathcal S_n\) is the full physical total-spin-zero subspace.
The result below does **not** falsify an inequality for the optimized
\(a_n\). It falsifies several tempting all-input routes to that inequality.

## 1. Exact correlation identity

For a bipartite input \(\rho_{AC}\), with local physical channel outputs
\(A\to BE\) and \(C\to DF\), entropy identities give

\[
\boxed{
T_\lambda(\rho_{AC})-T_\lambda(\rho_A)-T_\lambda(\rho_C)
=\lambda[I(E:F)-I(B:D)]+(\lambda-1)I(A:C).
} \tag{1}
\]

In particular, the number of spin labels does not control the right-hand
side: the multiplicity systems can carry extensive correlations even
when both halves have the single spin label \(j=0\).

## 2. Explicit all-singlet counterexample

Let \(u_0,u_1\) be an orthonormal basis for the two-dimensional four-qubit
singlet space. Put

\[
|\beta\rangle_{AC}
=\frac{|u_0\rangle_A|u_0\rangle_C+|u_1\rangle_A|u_1\rangle_C}{\sqrt2}.
\]

This is an eight-qubit physical singlet supported entirely in
\(\mathcal S_4\otimes\mathcal S_4\). It has no coherence between different
half-block spin labels. Its marginals are \(\pi_4=P_{\mathcal S_4}/2\).
For \(k\) copies, each half contains \(n=4k\) physical qubits and is
supported in \(\mathcal S_n\). The full input is pure, so

\[
T_\lambda(\beta^{\otimes k})=0,
\quad
T_\lambda(\pi_4^{\otimes k})
=k[\lambda f_4-(\lambda-1)],
\]

where the exact physical coherent information is

\[
\begin{aligned}
f_4={}&\frac{22285}{50625}
\left[1-H\!\left(\frac{21029,580,96,580}{22285}\right)\right]\\
&-\frac{24960}{50625}h_2\!\left(\frac{39}{320}\right)
-\frac{3380}{50625}\\
={}&-0.060489741108981665\ldots .
\end{aligned} \tag{2}
\]

The preceding round certified this number by exact integer physical
channel spectra. The new verifier independently evaluates the exact
instrument formula (2) with rational logarithm intervals and checks the
physical singlet and marginal identities using integer vectors.

Define \(\alpha_\lambda=(\lambda-1)-\lambda f_4>0\). Then

\[
\boxed{
T_\lambda(\beta^{\otimes k})
-T_\lambda(\pi_4^{\otimes k})
-T_\lambda(\pi_4^{\otimes k})
=2k\alpha_\lambda=\frac{\alpha_\lambda}{2}n.
} \tag{3}
\]

At \(\lambda=2\), the coefficient per half-block qubit is
\(\alpha_2/2=0.560489741108981665\ldots\). Consequently, an all-input
inequality of the form

\[
T_\lambda(\rho_{AC})
\le T_\lambda(\rho_A)+T_\lambda(\rho_C)+c_\lambda\log(n+1)
\]

is false for every finite \(c_\lambda\), already within the
\(j_A=j_C=0\) product summand. Pinching away the fusion label does not fix
it.

## 3. Taking positive parts does not rescue the all-input route

The previous certified positive capacity and the fixed-\(\lambda\)
singlet variational theorem imply that there exists an even length
\(\ell\) and a singlet state \(\omega\) with
\(t=T_\lambda(\omega)>0\). Choose
\(k=\lceil t/\alpha_\lambda\rceil\), and let

\[
\rho_{AC}=\omega_A\otimes\omega_C\otimes\beta_{A'C'}^{\otimes k}.
\]

Each half has \(n_0=\ell+4k\) physical qubits, is a physical singlet, and
has marginal functional \(t-k\alpha_\lambda\le0\). The whole input has
\(T_\lambda=2t>0\), since the padding is pure. Repeating this construction
\(r\) times gives

\[
T_\lambda(\rho^{\otimes r})=2rt,
\qquad
[T_\lambda(\rho_A^{\otimes r})]_+
=[T_\lambda(\rho_C^{\otimes r})]_+=0.
\]

Thus even the replacement

\[
T_\lambda(\rho_{AC})
\le[T_\lambda(\rho_A)]_++[T_\lambda(\rho_C)]_++O(\log n)
\]

fails linearly. The argument is existential in \(\omega\), relying only
on the already established \(Q(N)>0\) and the fixed-\(\lambda\) capacity
equivalence. It does not claim an identified numerical \(\omega\).

Pure padding can also be appended to a reliable code without changing
its decoding error, because the decoder may ignore it. A restriction
described only as “the terminal block is a reliable code” cannot remove
the general phenomenon. Additional restrictions require a theorem that
they preserve the optimal capacity.

## 4. Why this is not a counterexample to the optimized target

For the pure state in Section 2, \(T_{2n}=0\le2a_n\), because \(a_n\ge0\).
In Section 3 the marginals are deliberately poor inputs; their negative
functional values say nothing about the optimized \(a_n\). Any valid
proof of an optimized fusion bound must exploit optimality, change the
half-block states, or bound the optimized residual directly. Applying a
pointwise estimate to the literal marginals cannot be the missing step.

