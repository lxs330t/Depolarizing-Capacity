# Singlet normal form with vanishing leakage density and a quantum-specific functional

Fix \(N=\mathcal D_{1/5}\), with the total Pauli-error convention.
Let \(f_n(\rho)=I_c(\rho,N^{\otimes n})\), and define the environment
leakage

\[
\delta_n(\rho)=S(\rho)-f_n(\rho)=I(R:E^n)\ge0, \tag{1}
\]

where \(R\) purifies the full input. The condition
\(\delta_n=o(n)\) means only that leakage **density** tends to zero.
The total mutual information may diverge, so this condition alone
does not assert vanishing global trace error or the existence of a
high-fidelity decoder for this particular block.

## 1. Normal form preserving both coherent-information rate and leakage density

Suppose an input sequence satisfies

\[
f_n(\rho_n)/n\longrightarrow R,\qquad
\delta_n(\rho_n)=o(n). \tag{2}
\]

There is a sequence of physical inputs \(\widehat\rho_N\) supported
in exact total spin zero, with \(N=n+o(n)\), such that

\[
f_N(\widehat\rho_N)\ge nR-o(n),\qquad
\delta_N(\widehat\rho_N)=o(n). \tag{3}
\]

### Step 1: pairwise flattening and collective twirling

The pairwise Pauli mask uses at most
\(2\lceil\log_2(n+1)\rceil\) seed bits. Its input entropy increases
by at most this seed entropy and its coherent information falls by
at most the same amount. The collective \(SU(2)\) input twirl has
entropy increase at most \(\log K_A\), with
\(K_A=\binom{n+3}{3}\), and coherent-information loss at most
\(\log K_E\), with \(K_E=\binom{2n+3}{3}\). Both changes are
\(O(\log n)\). Hence the resulting pairwise-flat, invariant state
\(\sigma_n\) still has coherent information \(\ge nR-o(n)\) and
leakage \(o(n)\).

Write its Schur decomposition as

\[
\sigma_n=\bigoplus_j p_j\rho_j,\qquad
\rho_j=\frac{I_{V_j}}{d_j}\otimes\tau_j,\quad d_j=2j+1.
\]

Pairwise flatness gives
\(\sum_jp_jj(j+1)=3n/4\). Thus the total probability of
\(j>n^{2/3}\) is \(O(n^{-1/3})\).

### Step 2: simultaneously select high information and low leakage

The mixture identities give

\[
\begin{aligned}
f_n(\sigma_n)&=\sum_jp_jf_n(\rho_j)+\chi(J:B)-\chi(J:E),\\
\delta_n(\sigma_n)&=\sum_jp_j\delta_n(\rho_j)
+H(p)-\chi(J:B)+\chi(J:E).
\end{aligned}
\]

Since \(\chi(J:B)\le H(p)\) and \(\chi(J:E)\ge0\),

\[
\sum_jp_j\delta_n(\rho_j)\le\delta_n(\sigma_n)=o(n),\qquad
\sum_jp_jf_n(\rho_j)\ge f_n(\sigma_n)-H(p).
\tag{4}
\]

Let \(e_n=\delta_n(\sigma_n)/n\to0\), and choose
\(\varepsilon_n=\sqrt{e_n}+n^{-1/4}\). The probability of sectors
with \(\delta_n(\rho_j)>\varepsilon_n n\) is at most
\(e_n/\varepsilon_n=o(1)\). Removing these sectors and the high-spin
tail discards only \(o(1)\) probability. Since \(f_n(\rho_j)\le n\),
there is a remaining sector with

\[
j\le n^{2/3},\quad \delta_n(\rho_j)=o(n),\quad
f_n(\rho_j)\ge nR-o(n). \tag{5}
\]

The lower bound \(f_n\ge-n\) ensures all discarded contributions are
uniformly controlled as well.

### Step 3: complete the carrier to a physical singlet

Adjoin \(2j\) physical qubits in their symmetric spin-\(j\) sector,
and purify \(I_{V_j}/d_j\) with the unique spin-zero vector in
\(V_j\otimes V_j\). Keep \(\tau_j\) on the old multiplicity system.
The final input is exactly supported in total spin zero; its old
marginal is precisely \(\rho_j\).

The dimension-free two-sided extension inequality gives
\(f_{n+2j}\ge f_n(\rho_j)-2j\). Its input entropy is
\(S(\tau_j)=S(\rho_j)-\log d_j\). Therefore

\[
\begin{aligned}
f_{n+2j}&\ge nR-o(n),\\
\delta_{n+2j}&\le\delta_n(\rho_j)+2j-\log d_j=o(n).
\end{aligned}
\]

This proves (3). If a reliable quantum code is the starting point,
\(S(\rho_n)=\log K_n\) and \(\delta_n=o(n)\) follow from the usual
conditional-entropy continuity bound. The resulting singlet inputs
preserve the entropy rate; an outer quantum code can convert their
coherent information into reliable communication.

## 2. A fixed penalty functional has exactly the same regularized capacity

For any fixed finite \(\lambda\ge1\), define

\[
\boxed{T_{n,\lambda}(\rho)
=S(\rho)-\lambda\delta_n(\rho)
=\lambda f_n(\rho)-(\lambda-1)S(\rho).} \tag{6}
\]

It is quantum-specific in the following precise sense. Reliable
quantum codes have \(\delta=o(n)\), so the functional approaches
their logical entropy. Common classical codes decodable by both Bob
and the environment instead have \(f=o(n)\), \(S=\Theta(n)\), and

\[
T_{n,\lambda}=(1-\lambda)S+o(n)\le o(n).
\]

Thus those common classical codes do not force the positive
\(0.027867\ldots\) method floor of the different positive-entropy
affine ansatz.

For even \(n\), let

\[
t_{n,\lambda}=\max_{\rho\in\mathscr D(\mathcal S_n)}
T_{n,\lambda}(\rho),
\]

where \(\mathcal S_n\) is the full singlet/multiplicity input space.
Then

\[
\boxed{
Q(N)=\lim_{\substack{n\to\infty\\n\text{ even}}}
\frac{t_{n,\lambda}}n
=\sup_{\substack{n\ge2\\n\text{ even}}}
\frac{t_{n,\lambda}}n.
} \tag{7}
\]

Proof:

1. Since \(\delta\ge0\), \(T_{n,\lambda}=f_n-(\lambda-1)\delta\le f_n\).
   Hence \(t_{n,\lambda}/n\le Q(N)\) for every block length.
2. Entropy and coherent information are additive on product inputs.
   The product of two singlets is a singlet. Thus
   \(t_{n+m,\lambda}\ge t_{n,\lambda}+t_{m,\lambda}\) for even
   \(n,m\). Pure singlet inputs have \(T=0\), so
   \(0\le t_{n,\lambda}\le n\). Fekete's lemma gives the limit and
   the supremum in (7).
3. Take reliable quantum codes with rates tending to \(Q(N)\), and
   apply the normal form from Section 1. Their singlet inputs obey
   \(f_N/N\to Q(N)\), \(\delta_N/N\to0\), and therefore
   \(T_{N,\lambda}/N\to Q(N)\). This gives the reverse inequality.

The proof requires \(\lambda\) fixed while block size tends to
infinity. No statement about growing \(\lambda_n\) follows without
quantitative control of \(\lambda_n\delta_n/n\).

### Direct functional version of the normal form

There is also a short route that does not separately select low
leakage. A Pauli orbit mixture loses at most
\((2\lambda-1)H(\text{seed})\) in \(T\). The collective twirl loses
at most \(\lambda\log K_E+(\lambda-1)\log K_A\). For the Schur
sector mixture, the exact entropy and Holevo identities give

\[
T_{n,\lambda}(\sigma_n)
\le\sum_jp_jT_{n,\lambda}(\rho_j)+H(p). \tag{8}
\]

The flag penalty in this upper bound is independent of \(\lambda\).
Since \(T_{n,\lambda}(\rho_j)\le f_n(\rho_j)\le n\), a high-value
low-spin sector exists. Singlet completion satisfies

\[
T_{n+2j,\lambda}\ge T_{n,\lambda}(\rho_j)
-2\lambda j+(\lambda-1)\log(2j+1), \tag{9}
\]

an \(o(n)\) cost for fixed \(\lambda\).

## 3. What (7) accomplishes, and what remains unproved

Equation (7) is a rigorous variational equivalence to the original
capacity. It is not a new numerical converse and does not by itself
remove the regularization. Its use is to provide one global quantum
functional on the exact multiplicity cone whose finite certificates
and coding saturation can be compared.

In particular, a certificate
\(T_{n,\lambda}(\rho)\le nR+o(n)\) uniformly for singlet inputs
and all even block sizes would prove \(Q(N)\le R\). A matching
family with \(T/n\to R\) would prove tightness. Unlike the failed
marginal-prefix template, this target is a statement about a full
physical block with a fixed final reference; it does not assert a
bounded increment along arbitrary changing-purifier prefixes.

There is a practical coding limitation. The current 750-qubit
rank-two witness has input entropy approximately
\(0.99989848\) bits and tiny positive coherent information. For
\(\lambda=2\), substituting its certified tiny \(I_c\) lower bound
in \(T=2I_c-S\) gives a negative lower bound and therefore supplies
no positive \(T\) certificate. The available upper endpoint concerns
the CPTP-postprocessed channel, so it must not be silently used as
an upper bound on the full channel's \(T\).
The equivalence (7) relies on further reliable outer coding, not on
that finite witness directly saturating the new functional. The next
encoding search therefore needs multiple logical degrees of freedom
and control of \(S-I_c\), in addition to a positive inner-block
coherent information.
