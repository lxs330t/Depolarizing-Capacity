# Root integration: the actual leakage, coherent error paths, and a quantitative CV interface

Date: 2026-10-19. All logarithms are base 2 unless explicitly written ln.
The identities and reductions proved below do not establish H or a new capacity endpoint.

## 1. The exact physical quantity is already an AQEC relative entropy

For any code isometry U:C^D -> (C^2)^tensor L, let pi_C=UU^dagger/D.
Use the actual Pauli probabilities w_I=4/5, w_X=w_Y=w_Z=1/15 and their products.
The reference-environment state of its maximally entangled purification is

\[
\Omega_{RE}=\frac1D\sum_{P,Q}\sqrt{w_Pw_Q}
(U^\dagger Q^\dagger PU)^{\mathsf T}\otimes|P\rangle\langle Q|.
\]

Its reference marginal is I_R/D. Consequently

\[
\delta_C=I(R:E)=D_{\rm rel}(\Omega_{RE}\Vert I_R/D\otimes\Omega_E)
=\log D-I_c(\pi_C).
\tag{1}
\]

This exact quantity is not a new QEC measure: Zhao and Liu,
*Extracting error thresholds through the framework of approximate quantum error correction condition*,
Phys. Rev. Research 6, 043258 (2024), arXiv:2312.16991v2, Eq. (2)--(3), Lemma 1,
write the same normalized error-overlap matrix as Lambda+B and its scalar-overlap part
as Lambda. Their orientation of error/code indices differs by a full transpose and
index permutation; both preserve relative entropy. Our (1) agrees with their
S(Lambda+B || Lambda)=log D-I_c exactly.

Their Theorem 1 distinguishes two limits:
delta -> 0 is sufficient for asymptotic entanglement fidelity -> 1;
when D grows, fidelity -> 1 forces delta/log D -> 0, and does not in general force
the unnormalized delta -> 0. These statements must not be confused with the
finite-block objective

\[
T_2(\pi_C)=\log D-2\delta_C,
\tag{2}
\]

which can be positive even when delta_C grows proportionally to log D.
Nor does a fidelity theorem supply the target uniform lower bound on delta_C.

## 2. Pauli error labels erase all leakage; coherent path correlations carry it

The diagonal P=Q blocks of Omega_RE equal w_P I_R/D. Therefore, with Delta_E
dephasing in this particular Pauli-error basis,

\[
(\operatorname{id}_R\otimes\Delta_E)(\Omega_{RE})
=I_R/D\otimes W,\qquad W=\sum_Pw_P|P\rangle\langle P|.
\tag{3}
\]

The same identity holds for an arbitrary input tau and purification, with I_R/D
replaced by tau_R. Write h=H(4/5,1/15,1/15,1/15). For the genuine Stinespring
output omega_RBE, purity implies S(RE)=S(B), and H(w)=Lh.
Relative entropy to the dephased state is exactly its entropy increase:

\[
\begin{aligned}
C_E(\omega_{RE})
&:=D_{\rm rel}(\omega_{RE}\Vert(\operatorname{id}_R\otimes\Delta_E)\omega_{RE})
=S(\tau)+Lh-S(B),\\
C_E(\omega_E)&:=D_{\rm rel}(\omega_E\Vert\Delta_E\omega_E)
=Lh-S(E).
\end{aligned}
\tag{4}
\]

To verify the first equality directly, log(tau_R tensor W) separates into two
terms, whose expectations are -S(tau) and -Lh. Subtract S(RE)=S(B).
The second equality follows in the same way. Support causes no divergence:
on supp(tau_R), W is full rank and omega_RE has no mass outside that support.
Subtracting the two lines proves

\[
\boxed{\delta(\tau)=C_E(\omega_{RE})-C_E(\omega_E).}
\tag{5}
\]

This is a basis-dependent representation of a basis-independent mutual
information, not an additional resource monotone. Measuring the error label
discards both coherent terms in precisely the way (3) shows.

For flat codes, S(B)<=L in (4) gives the necessary coherence budget

\[
\boxed{C_E(\omega_E)\ge L(h-1)+\log D-\delta_C.}
\tag{6}
\]

Thus a good positive-rate code with log D>=rL and delta_C=o(L) must retain at
least (h-1+r)L-o(L) bits of environment coherence in this error basis.
Here h-1=0.03892059503159... is positive. Counting all likely errors as distinct
orthogonal syndromes would miss exactly this degeneracy mechanism.
Equation (6) is a necessary condition, not a tight converse.

## 3. Why complete singlets convert coherence into conditional multipartite correlation

For a code supported inside the complete singlet space, collective SU(2) acts
trivially on every code vector. Each physical sigma_i^a transforms as a vector.
If M_a=U^dagger sigma_i^a U, rotational covariance says M_a=sum_b R_ab M_b for
every R in SO(3). The only invariant vector is zero, so M_a=0.

The one-site complementary channel has entries proportional to
Tr(X sigma_b^dagger sigma_a). Compression makes its off-diagonal entries zero
and fixes its diagonal to w. This proves, as a completely positive map on the
whole code algebra,

\[
K_{i}^{c}|_{\mathcal C}:X\longmapsto\operatorname{Tr}(X)\,W_i.
\tag{7}
\]

Hence omega_RE_i=omega_R tensor W_i for every site, including with a logical
reference. This is stronger than merely saying each input one-qubit marginal
is maximally mixed.

Define the quantum total correlations

\[
\mathrm{TC}(E)=\sum_iS(E_i)-S(E),\qquad
\mathrm{TC}(E|R)=\sum_iS(E_i|R)-S(E|R).
\]

Each S(E_i|R)=S(E_i)=h by (7). It follows that

\[
\boxed{\delta=\mathrm{TC}(E|R)-\mathrm{TC}(E).}
\tag{8}
\]

Moreover

\[
\begin{aligned}
\delta
&=\sum_i I(R:E_i|E_{<i})\\
&=\sum_i\{I(E_i:E_{<i}|R)-I(E_i:E_{<i})\}.
\end{aligned}
\tag{9}
\]

The equality of the summands in (9) uses I(R:E_i)=0. Each summand is
nonnegative by strong subadditivity, even though there is no uniform positive
lower bound on it. Agent A constructs exponential-rank complete-singlet codes
for which the first floor(L/200) summands vanish for every ordering.

For two half-block environments E,F, separately set

\[
\kappa=I(E:F|R)-I(E:F).
\]

The exact chain identity is

\[
I(R:EF)=I(R:E)+I(R:F)+\kappa.
\tag{10}
\]

This kappa need not be nonnegative: agent B gives a strict actual-channel
counterexample. It must not be confused with any individual nonnegative term
in (9), because I(R:F) need not vanish.

Equations (5) and (8) are the same identity in two useful representations:
the reference-dependent coherence equals conditional total correlation, and
environment-only coherence equals unconditional total correlation.
They identify the genuinely global object that an operator or CV proof must
bound, rather than introducing a low-order surrogate.

## 4. A reference-safe quantitative requirement for a CV approximation

Let omega_RE be a genuine finite-dimensional state, and let sigma_RE' be a CV
model state. Assume the environment spaces have first been isometrically
embedded into a common Hilbert space. Assume the reference marginals agree
and dim R=D<infinity. If

\[
\tfrac12\|\omega_{RE}-\sigma_{RE}\|_1\le\epsilon\le1,
\]

then Winter's conditional-entropy bound (arXiv:1507.07775v6, Lemma 2) gives

\[
\boxed{|I(R:E)_\omega-I(R:E)_\sigma|
\le2\epsilon\log D+f(\epsilon),\quad
f(\epsilon)=(1+\epsilon)h_2\!\left(\frac{\epsilon}{1+\epsilon}\right).}
\tag{11}
\]

Indeed equal reference marginals cancel S(R), leaving only the difference of
S(R|E), to which that lemma applies. Its dimension factor is D, independently
of whether E is finite-dimensional or bosonic. This is the useful direction
of the continuity theorem for our problem.

For two complete n-qubit blocks, D<=d_n^2<=2^(2n). Thus the induced objective
error for the same input obeys

\[
|T_2^\mathrm{DV}-T_2^\mathrm{CV}|
\le8n\epsilon_n+2f(\epsilon_n).
\tag{12}
\]

To transfer a CV upper bound with remainder h_CV(n), and locally reoptimized
comparison inputs, one must also pay the corresponding local approximation
budgets. A uniform one-state approximation of the joint leakage alone costs
the right side of (12). In particular the sufficient joint approximation
scale for a square-root target is

\[
\epsilon_n=O\!\left(\sqrt{\frac{\log(n+1)}n}\right).
\tag{13}
\]

Merely proving epsilon_n -> 0, pointwise convergence for a chosen low-rank
family, convergence of the spin distribution, or convergence without a
reference does not imply a uniform square-root H. Equation (13) is a
sufficient accuracy budget for this continuity argument, not a necessary
condition on every conceivable proof.

If a single CV channel is defined on exactly the same logical inputs, its
two-use model is its tensor product, and the above state approximation holds
uniformly on all legal inputs, maxima can also be compared. Let epsilon_j be
the joint error and epsilon_l a common bound for the two local errors.
Each local reference has log dimension at most n, so each local score costs
at most 4n epsilon_l+2f(epsilon_l). Taking maxima preserves a uniform bound.
The actual optimized defects therefore satisfy

\[
|\mathcal G_n^{\rm DV}-\mathcal G_n^{\rm CV}|
\le8n\epsilon_j+8n\epsilon_l+2f(\epsilon_j)+4f(\epsilon_l).
\tag{12a}
\]

For a common epsilon this is 16n epsilon+6f(epsilon). This stronger statement
does not apply to unrelated CV models fitted separately to selected states:
the product-channel consistency and uniform-input assumptions are essential.

## 5. Few low-energy bosonic modes cannot hold an extensive logical code

Suppose an isometric CV encoding retains a uniform D-dimensional code using
k oscillator modes. Let their total mean photon number be E. Set x=E/k.
The k-mode product thermal state with each mean x has entropy k g(x), where

\[
g(x)=(x+1)\log(x+1)-x\log x.
\]

For x>0, positivity of relative entropy against this thermal reference,
whose logarithm is affine in total photon number, gives

\[
\log D=S(\pi_C^\mathrm{CV})\le k g(E/k).
\tag{14}
\]

If E=0 the CV state is vacuum and D=1, so the boundary is also handled.
Since x ln(1+1/x)<=1,

\[
g(x)=\log(x+1)+x\log(1+1/x)\le\log(e(x+1)).
\]

Consequently

\[
\boxed{E\ge k\left(e^{-1}D^{1/k}-1\right).}
\tag{15}
\]

Fixed k and polynomial E permit only O(log L) logical entropy, not log D=Omega(L).
A fixed-cutoff, finite-mode Gaussian limit can therefore describe carriers or
specific inner codes, but cannot uniformly retain arbitrary positive-rate
flat codes without an extensive number of modes or an appropriately growing
energy/cutoff regime. This is a dimension/energy constraint, not a prohibition
of CV methods. A hybrid description may leave the exponential multiplicity
algebra discrete while converting only a controlled carrier to CV.

The older September 30 paper's fixed-excitation approximation was examined
in Round 4; this round adds a quantitative reference-entropy transfer budget
and the explicit mode-energy requirement. We do not claim an all-code DV/CV
embedding or a Gaussian optimizer theorem for the actual K_n.

## 6. Exact remaining bridge after all these reductions

Let b_n be the best T_2 among uniform arbitrary subspaces of M_(n,0).
For each nonzero joint projection Pi<=P_(n,0) tensor P_(n,0), rank D, the
remaining target can be stated without arbitrary-spectrum ambiguity:

\[
\boxed{
D_{\rm rel}(\Omega^\Pi_{REF}\Vert I_R/D\otimes\Omega^\Pi_{EF})
\ge\frac{\log D-2b_n-h_0(n)}2.
}
\tag{16}
\]

Its optimized form is F_n<=h_0(n). By agent A's theorem this is equivalent,
up to O(log n), to the original optimized defect bound. By agent C's theorem,
an explicit Dini-summable h_0 suffices for an effective finite-window converse.
Equation (16) remains unproved for the actual complete family.
All successful future claims must simultaneously retain the actual product
weights, the common projection, full coherent error products, and locally
reoptimized comparison values. No result in this note closes that bridge.
