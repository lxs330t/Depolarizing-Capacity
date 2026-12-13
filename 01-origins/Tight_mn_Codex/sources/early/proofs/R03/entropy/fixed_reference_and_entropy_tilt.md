# Fixed-reference formulations and limitations of entropy tilts

This is a continuation of `increment_and_potential_no_go.md`. All
entropies are in bits, and \(N=\mathcal D_{q}\), \(q=1/5\) is the
total-Pauli-error convention.

## 1. The entropy-tilted tensorization candidate

For an arbitrary \(n\)-qubit input \(\rho\), let

\[
T_A=\sum_iS(\rho_i)-S(\rho),\quad
T_B=\sum_iS(B_i)-S(B^n),\quad
T_E=\sum_iS(E_i)-S(E^n).
\]

For \(\kappa\ge0\), define
\(F_{\kappa,n}(\rho)=I_c(\rho,N^{\otimes n})+\kappa S(\rho)\).
The exact identity is

\[
F_{\kappa,n}(\rho)=\sum_iF_{\kappa,1}(\rho_i)
+T_E-T_B-\kappa T_A. \tag{1}
\]

Thus the proposed inequality

\[
T_E-T_B\le\kappa T_A \qquad\text{for all }n,\rho \tag{2}
\]

would imply the capacity upper bound

\[
Q(N)\le \frac{\max_{\tau}F_{\kappa,1}(\tau)}{1+\kappa}. \tag{3}
\]

The denominator comes from applying (1) to maximally mixed logical
inputs of reliable quantum codes: both input entropy and coherent
information approach the logical entropy.

Even if (2) can be proved, its possible constants are too weak to
improve the current \(0.09719\) bound. Namely,

\[
\boxed{\kappa\ge\frac{74}{195}} \tag{4}
\]

is necessary. To see this, take a pure biased GHZ input

\[
|\psi_{n,p}\rangle=\sqrt{1-p}|0^n\rangle+\sqrt p|1^n\rangle,
\qquad n\ge2.
\]

Each single-site marginal is \(\rho_p=\operatorname{diag}(1-p,p)\),
the full input has entropy zero, and its coherent information is
exactly zero. Therefore (2), or its equivalent subadditivity of
\(F_\kappa\), forces

\[
0\le n\left[I_c(\rho_p,N)+\kappa h_2(p)\right]. \tag{5}
\]

The complementary output at \(p=0\) has rank two. Mixing in
\(|1\rangle\) introduces total new eigenvalue weight
\(c_1p+O(p^2)\), where \(c_1=1-121/195=74/195\). Bob's output at
\(p=0\) is full rank, so its entropy changes by \(O(p)\). It follows
that

\[
I_c(\rho_p,N)=-\frac{74}{195}\,p\log_2(1/p)+O(p),\quad
h_2(p)=p\log_2(1/p)+O(p). \tag{6}
\]

Dividing (5) by \(nh_2(p)\), then sending \(p\downarrow0\), proves
(4). The finite Z-channel bound in the companion note gives an
alternative proof without eigenvalue perturbation.

For the maximally mixed single-site input,

\[
F_{\kappa,1}(\mathds1/2)=\kappa-h,
\quad h=h_2(1/5)+\frac15\log_2 3-1
=0.038920595031593\ldots.
\]

The right side of (3) is consequently at least

\[
\boxed{\frac{74/195-h}{1+74/195}
=0.246879122560740\ldots.} \tag{7}
\]

This is a lower bound on the cost of this proof method, not a lower
bound on the channel's quantum capacity.

If (2) is additionally required to hold with the same \(\kappa\)
after grouping arbitrary \(m\) physical qubits into each local block,
the pure GHZ construction on the logical basis
\(|0^m\rangle,|1^m\rangle\) instead gives
\(\kappa\ge1-(121/195)^m\). Allowing all \(m\) forces
\(\kappa\ge1\). This extra grouping requirement is stronger than
single-site (2); it must not be silently inferred from it.

## 2. A genuinely fixed logical reference

Let \(V:K\to A^n\) be an isometric encoder and let
\(|\psi\rangle_{RA^n}\) be its action on a maximally entangled
\(RK\) state. Keep the logical reference \(R\) fixed throughout.
After the first \(j\) physical channel uses, define

\[
G_j=I(R\rangle B^jA_{j+1:n}). \tag{8}
\]

Initially \(G_0=S(R)=\log_2|K|\), and finally
\(G_n=I_c(V\pi_KV^\dagger,N^{\otimes n})\). If the \(j\)-th
isometry is \(A_j\to B_jE_j\), conditional-entropy chain rules give

\[
\boxed{G_{j-1}-G_j
=I(R:E_j\mid B^jA_{j+1:n})\ge0.} \tag{9}
\]

All future input systems occur in the conditioning register. This is
different from the marginal-prefix construction, whose reference
changes each time.

Summing (9) gives the exact identity

\[
S(R)-G_n=I(R:E^n). \tag{10}
\]

For a reliable quantum code, \(G_n=\log|K|-o(n)\), hence the total
in (9) is \(o(n)\). Thus no positive, code-independent lower loss per
step is possible on reliable codes. A useful converse needs an
additional relation between the logical entropy \(S(R)\), the number
of physical systems, and the possible low-leakage correlations. Merely
restating (10) is not such a relation.

The exact-type obstruction can also be tensored with an independent
reliable code and its decoder can ignore the extra pure ancilla. The
enlarged protocol remains reliable. Therefore merely changing the
scope to terminally reliable protocols does not eliminate the
marginal-prefix obstruction; redundant ancillas must be charged or
removed by a separately proved normal form.

## 3. What Geometry Theorem 2 actually amortizes

Primary source:
[Zhu, Mao, Fang, Wang, *Geometric optimization for quantum communication*,
arXiv:2509.15106v2, Section 4.5](https://arxiv.org/html/2509.15106v2).
The relevant definitions are Eqs. (137)-(143), Theorem 2 is proved in
Eqs. (148)-(151), and Remark 4 explicitly distinguishes a different
entanglement-style amortization.

The theorem concerns the **unstabilized divergence amortization** of
the channel pair \(\mathrm{id}_E\otimes N\) and
\(\mathcal R_E^{\mathds1}\otimes N\), with \(E\cong A\):

\[
\sup_{\rho,\sigma\in\mathscr D(EA)}
\left[
D\left((\mathrm{id}_E\otimes N)(\rho)
\middle\|\mathds1_E\otimes N(\sigma_A)\right)
-D(\rho\|\sigma)
\right]. \tag{11}
\]

Writing the output corresponding to \(\rho\) as \(\rho_{EB}\),
the bracket is exactly

\[
-S(E|B)_{\rho_{EB}}
+D(N(\rho_A)\|N(\sigma_A))-D(\rho\|\sigma). \tag{12}
\]

The last two terms have nonpositive sum by data processing. The first
term is at most the single-letter channel coherent information; its
maximum may be attained on pure \(EA\) inputs by convexity of negative
conditional entropy. Choosing \(\rho=\sigma\) gives the reverse
inequality. This proves the theorem in its stated model.

It is **not** a theorem about the coherent-information increment with
an arbitrary pre-existing Bob memory, and it does not justify replacing
the memory terms in (1) of the companion note by zero. In particular,
single-letter \(C_1(N)=0\) is entirely consistent with the certified
strictly positive regularized capacity.

No current capacity upper/lower endpoint is improved by the results
in this note. Their role is to identify exactly which entropy and
amortization formulations cannot close the remaining gap.
