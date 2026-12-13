# R23 — actual conjugacy-class randomization with an arbitrary quantum boundary

This is an all-even-block theorem for the actual complete singlet
representation. It is an endpoint randomization theorem, **not** an upper
bound on the root joint gain. All diamonds use the full norm, not half of
it. All logarithms in entropic statements are base two.

The representation-theoretic input is the known rectangular Kronecker
square formula, explicitly used and checked in Round17, from Manivel,
arXiv:0809.3710, and Bessenrodt–Bowman, arXiv:1609.03596v1,
Proposition3.3(ii). Its use is not claimed as a new representation theorem.
The diamond comparison and the elementary effective reciprocal-degree
estimate below are derived here from that input. A independently checked
both arguments. No priority claim is made.

## R23.1. The exact object and its multiplicity-free modes

Let n be even, A=A_n the COMPLETE n-spin singlet, d=dim A, and U the
irreducible S_n representation of shape (n/2,n/2) on A. For a permutation
g, write C(g) for its conjugacy class and define
\[
 P_{[g]}(X)=\frac1{|C(g)|}\sum_{h\in C(g)}U_hXU_h^\dagger,
 \qquad T(X)=\operatorname{Tr}(X)I_A/d.
 \tag{R23.1}
\]
The cited Kronecker theorem gives
\[
 \operatorname{End}(A)=\bigoplus_{\Lambda\in\mathscr L_n}V_\Lambda,
 \qquad
 \mathscr L_n=\{\Lambda\vdash n:\ell(\Lambda)\le4,
      \text{all parts even}\}
 \cup\{\Lambda\vdash n:\ell(\Lambda)=4,
      \text{all parts odd}\}.
 \tag{R23.2}
\]
Every summand has multiplicity one. Zero-padded parts in the first set
are even. Let f^Lambda=dim V_Lambda, and Pi_Lambda its HS-orthogonal
projector. Schur's lemma and a class-character trace give
\[
 P_{[g]}=\sum_{\Lambda\in\mathscr L_n}
      \frac{\chi_\Lambda(g)}{f^\Lambda}\Pi_\Lambda,
 \qquad T=\Pi_{(n)}.
 \tag{R23.3}
\]
The number of labels is polynomial but the projector ranks need not be.
Nothing in (R23.3) asserts that a quantum input becomes classical.

## R23.2. Covariance removes the usual input-dimension loss in the diamond norm

Let D=P_[g]-T, a Hermiticity-preserving covariant map on this irreducible
input. Use the UNNORMALIZED Choi matrix
\[
 J_D=(\mathrm{id}\otimes D)(|\Omega\rangle\langle\Omega|),
 \quad |\Omega\rangle=\sum_{a=1}^d|a a\rangle.
 \tag{R23.4}
\]
Covariance implies J_D and |J_D| commute with every
bar U_h tensor U_h. Therefore Schur's lemma on the input factor gives
\[
 \operatorname{Tr}_{\rm out}|J_D|
 =\frac{\|J_D\|_1}{d}I_A.
 \tag{R23.5}
\]
For any pure normalized input on an arbitrary reference and A, write
|psi>=(M tensor I)|Omega>, with Tr M^dagger M=1. Its output under id tensor D
is H=(M tensor I)J_D(M^dagger tensor I). Since
-|J_D| <= J_D <= |J_D|, one has -Y<=H<=Y with Y>=0 the corresponding
congruence of |J_D|. The elementary trace bound ||H||_1<=Tr Y follows by
testing the positive and negative spectral projectors of H. Equation
(R23.5) then gives
\[
 \|H\|_1\le\operatorname{Tr}Y=\|J_D\|_1/d.
 \tag{R23.6}
\]
Mixed density inputs follow by convexity. For completeness, this also
bounds the full diamond norm: an arbitrary operator X can be embedded as
the off-diagonal block of a Hermitian operator of the same trace norm;
Jordan decomposition reduces the Hermitian case to positive inputs.
The reference may grow in this argument, and (R23.6) is independent of it.
The maximally entangled input attains ||J_D||_1/d. Thus
\[
 \boxed{\|D\|_\diamond=\|J_D\|_1/d
        \le\|J_D\|_2=\|D\|_{\rm HS,super}.}
 \tag{R23.7}
\]
The last equality is the entry-reshuffling isometry between Choi and
superoperator matrices. The inequality uses rank J_D<=d^2. This special
covariance argument is what prevents an exponential factor d from
appearing in the final bound.

## R23.3. Average over a uniform permutation, not uniform partition labels

Let g be uniform on S_n. Its cycle type has probability |C(g)|/n!;
partition labels are NOT assigned equal probability. From (R23.3),
\[
 \|P_{[g]}-T\|_{\rm HS,super}^2
 =\sum_{\Lambda\ne(n)}
   \frac{|\chi_\Lambda(g)|^2}{f^\Lambda}.
 \tag{R23.8}
\]
Character orthogonality gives E_g|chi_Lambda(g)|^2=1. Jensen and (R23.7)
prove the fully effective finite-block theorem
\[
 \boxed{\mathbb E_{g\sim\mathrm{Unif}(S_n)}
       \|P_{[g]}-T\|_\diamond
       \le q_n:=\sqrt{Q_n},\qquad
       Q_n:=\sum_{\substack{\Lambda\in\mathscr L_n\\\Lambda\ne(n)}}
                  \frac1{f^\Lambda}.}
 \tag{R23.9}
\]
One may cap the right side by 2. The sum is explicitly computable using
O(n^3) hook-length evaluations, without optimizing over an input or
knowing a capacity. Because the norm is diamond, arbitrary quantum
boundary systems and even an input selected as a function of the class
are covered. Within each class, however, the random permutation must be
independent of that selected input. A state correlated with the precise
unobserved permutation is not licensed by this statement.

## R23.4. An elementary all-n estimate Q_n=O(n^-2)

For n>=48 write k=n-Lambda_1. Nontrivial allowed shapes have k>=2; the
standard shape (n-1,1) is absent. Also k<=3n/4 because there are at most
four rows.

First consider 2<=k<=11, and write Lambda=(n-k,mu), where mu has k boxes
in at most three rows. Hooks below the first row are exactly those of
mu. Let mu'_j be the column lengths of mu. The hook formula therefore
gives the exact identity
\[
 f^{(n-k,\mu)}
 =\binom nk f^\mu
 \prod_{j=1}^{\mu_1}
 \frac{n-k-j+1}{n-k-j+1+\mu'_j}.
 \tag{R23.10}
\]
Using log(1+x)<=x in natural logarithms and sum_j mu'_j=k yields
\[
 \prod_j\frac{n-k-j+1}{n-k-j+1+\mu'_j}
 \ge\exp\left[-\frac{k}{n-2k+1}\right]\ge e^{-1},
 \tag{R23.11}
\]
since n>=3k. As f^mu>=1, the low-k reciprocal sum is bounded by
\[
 e\sum_{k=2}^{11}\frac{p_{\le3}(k)}{\binom nk}.
 \tag{R23.12}
\]
Here p_<=3(k) is the explicit number of partitions of k into at most
three parts; using all these partitions only enlarges the allowed set.

For k>=12 pad Lambda to four rows. The four-row dimension formula is
\[
 f^\Lambda=
 n!\frac{\prod_{1\le i<j\le4}(\Lambda_i-\Lambda_j+j-i)}
             {\prod_{i=1}^4(\Lambda_i+4-i)!}.
 \tag{R23.13}
\]
Its Vandermonde numerator is at least one. Comparing the shifted
factorials with the unshifted ones incurs at most six factors n+3. Thus
\[
 f^\Lambda\ge\frac{\binom n{\Lambda_1,\Lambda_2,\Lambda_3,\Lambda_4}}
                        {(n+3)^6}
 \ge\frac{\binom nk}{(n+3)^6}
 \ge\frac{\binom n{12}}{(n+3)^6}.
 \tag{R23.14}
\]
For the last inequality use 12<=k<=3n/4<=n-12 and binomial unimodality.
There are at most (n+1)^3 four-row shapes. Hence
\[
 \boxed{Q_n\le
 e\sum_{k=2}^{11}\frac{p_{\le3}(k)}{\binom nk}
 +\frac{(n+1)^3(n+3)^6}{\binom n{12}},\qquad n\ge48.}
 \tag{R23.15}
\]
The first term is O(n^-2), the second O(n^-3), proving q_n=O(1/n).
This estimate is deliberately conservative. The exact finite sum Q_n
is normally much sharper. Even its coarse constants can be made entirely
elementary: binom(n,12)>=(n/12)^12, and, for 2<=k<=11 and n>=48,
binom(n,k)>=binom(n,2). Neither the proof nor the exact formula uses a
single numerical noise parameter.

## R23.5. Transfer to the actual heat law and entropic endpoint scores

For any central law mu on S_n let
eta(mu)=TV(mu,Unif(S_n)). Since every channel difference has full diamond
norm at most two, (R23.9) immediately implies
\[
 \mathbb E_{g\sim\mu}\frac12\|P_{[g]}-T\|_\diamond
 \le z_n(\mu):=\min\{1,q_n/2+\eta(\mu)\}.
 \tag{R23.16}
\]
For a central law, the endpoint conditioned on its type is exactly uniform
on its conjugacy class. This applies to the actual Poisson transposition
walk, but its full-group total variation must be bounded separately;
the old spectral gap on End(A_n) alone is not such a full-group bound.

Here is a direct endpoint consequence which retains the original
fresh-input functional. Let omega=I_A/d, K=K_(n,p), and
u(x)=(1+x)h2(x/(1+x)). If z=z_n(mu), entropy continuity and Jensen give
\[
 \begin{aligned}
 \mathbb E_{g\sim\mu}\sup_\rho
 |t_K(P_{[g]}\rho)-t_K(\omega)|
 &\le7nz+5u(z),\\
 \mathbb E_{g\sim\mu}\sup_{\rho_{CA}}
 |t_{K|C}(P_{[g]}\rho_{CA})
     -t_{K|C}(\rho_C\otimes\omega)|
 &\le14nz+5u(z).
 \end{aligned}
 \tag{R23.17}
\]
The coefficients use log dim A<=n, log dim B=n, log dim E<=2n;
the entropy coefficients in t are 1,2,2. The helper uses conditional
entropy continuity in those small systems, so its bound is independent
of dim C. With uniform mu these bounds are O(1); with eta(mu)<=n^-2
they remain O(1). Whole true Pauli complements are used throughout.

These statements use t_K(P rho). They do NOT replace it by
t_(K composed with P)(rho), which has a different input entropy and an
extra shuffle bath.

## R23.6. Why this is still not the gain-tail converse

For the actual root optimizers tau and sigma=alpha tensor alpha,
the existing signed history identity reads
\[
 W_n(t)=[t(\tau)-t(\tau_t)]-[t(\sigma)-t(\sigma_t)].
 \tag{R23.18}
\]
Proving both shuffled endpoints nearly equal only proves
W_n(t)=t(tau)-t(sigma)+small=G_n+small, which was already the purpose
of terminal mixing. It provides no upper bound on the initial difference.
Likewise, revealing a class at small cost cannot be used to discard the
entropy flux accumulated before that endpoint. The new theorem is a
complete quantum-boundary randomization tool and a potential way to
justify terminal closure inside a future argument; the needed signed
bulk estimate still has to be proved.

