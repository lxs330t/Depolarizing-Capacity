# A low-cost Pauli-flat capacity normal form

All logarithms are base two. Let \(N=\mathcal D_{1/5}\), in the total
Pauli-error convention. Define

\[
C_n=\max_\rho I_c(\rho,N^{\otimes n}),\qquad
C_n^{[k]}=\max_{\rho:\ \rho_S=\mathds1/2^{|S|}\ \forall |S|\le k}
I_c(\rho,N^{\otimes n}).
\]

The superscript denotes locally maximally mixed inputs, with all
global correlations retained.

## 1. Mixing a covariant orbit costs at most the seed entropy

For a Pauli \(P\), covariance gives
\(N(P\rho P^\dagger)=P N(\rho)P^\dagger\). A Pauli Kraus
Stinespring representation gives complementary covariance by a
diagonal sign unitary. These facts tensorize. Therefore every Pauli
translate of an input has exactly the same coherent information.

For a finite Pauli ensemble \(\{p_s,P_s\}\), set
\(\bar\rho=\sum_sp_sP_s\rho P_s^\dagger\). The exact mixture
identity is

\[
I_c(\bar\rho,N^{\otimes n})
=I_c(\rho,N^{\otimes n})+\chi(S:B^n)-\chi(S:E^n).
\]

Since \(0\le\chi\le H(S)\),

\[
I_c(\bar\rho,N^{\otimes n})
\ge I_c(\rho,N^{\otimes n})-H(S). \tag{1}
\]

The seed may include duplicates of the same mask; this only makes the
entropy bound weaker and remains valid.

## 2. General \(k\)-wise masks

Let \(q=4^r\ge n\), where \(r\ge1\), and choose \(n\) distinct
points \(\alpha_i\in\mathbb F_q\). Draw a polynomial
\(p(x)=\sum_{j=0}^{k-1}a_jx^j\), with its \(k\) coefficients
independent and uniform in \(\mathbb F_q\). For \(1\le k\le n\),
any \(k\) evaluations are jointly uniform, by the nonzero Vandermonde
determinant. Apply the field trace \(\operatorname{Tr}_{q/4}\) to
each value, identify \(\mathbb F_4\) with the four Pauli labels, and
apply the corresponding tensor-product Pauli.

The field trace is a surjective \(\mathbb F_4\)-linear map. This
remains true when \(r\) is even and the trace of the identity happens
to vanish. Thus any set of at most \(k\) local masks is independent
and uniform. Their twirl makes every such input marginal maximally
mixed. The seed entropy is \(2rk\). By (1),

\[
\boxed{C_n-2rk\le C_n^{[k]}\le C_n.} \tag{2}
\]

In particular, for every sequence \(k_n\le n\) with
\(k_n\log n=o(n)\),

\[
\lim_{n\to\infty}\frac{C_n^{[k_n]}}n=Q(N). \tag{3}
\]

The conclusion remains valid with \(k_n\to\infty\), for example
\(k_n=\lfloor\sqrt n\rfloor\). This is a capacity normal form,
not a statement that an arbitrary particular encoding is preserved
isometrically by the twirl. Achievability follows from the coherent
information of the resulting physical input and subsequent coding.

### Exact low-order indistinguishability versus a macroscopic rate gap

Choose any such diverging \(k_n\). There exist inputs \(\rho_n\) with
every at-most-\(k_n\)-site reduced density matrix equal to that of
\(\pi_n=\mathds1/2^n\), and

\[
\frac1nI_c(\rho_n,N^{\otimes n})\longrightarrow Q(N),\qquad
\frac1nI_c(\pi_n,N^{\otimes n})=-h,
\]

where \(h=h_2(1/5)+(1/5)\log_2 3-1>0\). Consequently the coherent
information densities differ asymptotically by \(Q(N)+h\), despite
exact agreement of all these reduced states. Their expectations of
every polynomial of total degree at most \(k_n\) in the collective
spin operators also agree exactly: expanding each polynomial gives
only Pauli words of support at most its degree.

Any estimator using only these reduced states therefore has uniform
worst-case error at least \((Q(N)+h)/2-o(1)\) in coherent-information
density. A moment-based Gaussian limit by itself cannot determine the
capacity density. A valid CV reduction must additionally retain or
bound the global operator information, including multiplicity
systems. This does not rule out a rigorous inequality that optimizes
over the missing high-order information, nor a CV construction of
good codes. The obstruction concerns evaluation or truncation that
discards that information without a separate bound.

## 3. A simpler exact pairwise construction

For \(k=2\), finite extension fields are unnecessary. Let
\(r=\lceil\log_2(n+1)\rceil\), and choose distinct nonzero columns
\(v_i\in\mathbb F_2^r\), for instance the binary expansions of
\(1,\ldots,n\). Draw independent uniform \(a,b\in\mathbb F_2^r\)
and apply

\[
P_{a,b}=\bigotimes_{i=1}^n X_i^{a\cdot v_i} Z_i^{b\cdot v_i}. \tag{4}
\]

Any two distinct nonzero vectors over \(\mathbb F_2\) are linearly
independent. Therefore
\((a\cdot v_i,a\cdot v_j)\) is uniform on \(\mathbb F_2^2\),
and independently so is the corresponding \(b\) pair. Every two-site
Pauli mask is uniform on its 16 possible values. The seed entropy is
exactly \(2r\), and

\[
\boxed{C_n-2\lceil\log_2(n+1)\rceil
\le C_n^{[2]}\le C_n.} \tag{5}
\]

### Function--group--operator dictionary

Let \(G\) be the matrix with columns \(v_i\). On the Pauli basis the
twirl is the exact Fourier multiplier

\[
\mathcal T_G(X^uZ^v)
=\mathbf1\{Gu=0,\ Gv=0\}\,X^uZ^v. \tag{6}
\]

Indeed conjugation contributes the character
\((-1)^{a\cdot Gv+b\cdot Gu}\), whose average is the indicator in
(6). The code \(\ker G\) has no nonzero word of weight one or two,
because the columns are distinct and nonzero. Equation (6) therefore
removes every nonidentity Pauli operator of support at most two while
retaining the entire surviving high-order operator algebra.

## 4. Combining with collective \(SU(2)\) covariance

The channel is also collectively \(SU(2)\)-covariant. The receiver
representation is \(U^{\otimes n}\); the environment representation
is \((1\oplus\operatorname{Ad}U)^{\otimes n}\). Their largest spins
are respectively \(n/2\) and \(n\). A collective twirl has Kraus rank

\[
K_B=\binom{n+3}{3},\qquad K_E=\binom{2n+3}{3},
\]

since its Kraus rank is \(\sum_j(2j+1)^2\) and multiplicities do not
enter. Its entropy increase on any state lies between zero and
\(\log K\). Consequently the collective input twirl changes coherent
information by at most these \(O(\log n)\) one-sided costs.

Collective rotations preserve every maximally mixed local marginal,
so pairwise flatness and collective invariance can be imposed
simultaneously with \(O(\log n)\) coherent-information loss. The input
then has the full Schur form

\[
\bigoplus_j p_j\,\frac{\mathds1_{V_j}}{2j+1}\otimes\tau_{M_j}.
\]

Every multiplicity system \(M_j\) must be retained. Selecting one
sector costs at most \(\log(n+1)\) in coherent information, but
generally destroys local flatness. In particular pairwise flatness
fixes \(\langle\mathbf J^2\rangle=3n/4\), whereas a fixed sector
has \(\mathbf J^2=j(j+1)\). A further singlet-completion argument,
rather than silent simultaneous conditioning, is needed to obtain a
single-sector capacity normal form.
