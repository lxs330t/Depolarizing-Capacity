# Exact all-weight singlet constraints as a function--operator dictionary

This is an auxiliary exact algebraic dictionary, not an entropy-converse theorem. It keeps all Pauli degrees and arbitrary code-projector geometry. It can supply constraints to a full moment or relative-Gram analysis; no approximation to H is claimed.

## 1. Multiaffine physical-site polynomial

At every physical site introduce three commuting indeterminates \(z_{i,x},z_{i,y},z_{i,z}\), but allow at most one of them in each monomial. Thus the local function space is
\[
\mathcal F_i=\operatorname{span}\{1,z_{i,x},z_{i,y},z_{i,z}\},
\quad\mathcal F=\bigotimes_{i=1}^L\mathcal F_i.
\]
For a Pauli word \(P\), write \(z^P=\prod_{i:P_i\ne I}z_{i,P_i}\). The linear quantization map
\[
\mathscr Q(z^P)=P
\]
is an exact vector-space isomorphism from \(\mathcal F\) to the full physical operator algebra. For a rank-\(D\) code projector \(\Pi\), use
\[
F_\Pi(z)=\sum_P c_P z^P,
\qquad c_P=2^{-L}\operatorname{Tr}(\Pi P),
\quad\mathscr Q(F_\Pi)=\Pi.
\tag{1.1}
\]
All \(c_P\) are real; \(c_I=D/2^L\). This retains \(4^L\) coefficients and makes no claim of efficient compression.

## 2. Exact finite-occupation creation, annihilation, and rotations

Define the local degree operator
\[
\mathsf E_i=\sum_{b=x,y,z}z_{i,b}\partial_{i,b}.
\]
It has eigenvalue zero on the local constant and one on each local vector. The operations of multiplying a physical operator on the left or right by \(\sigma_i^a\) correspond to
\[
\mathsf L_{i,a}
=z_{i,a}(1-\mathsf E_i)+\partial_{i,a}
+i\sum_{b,c}\epsilon_{abc}z_{i,c}\partial_{i,b},
\]
\[
\mathsf R_{i,a}
=z_{i,a}(1-\mathsf E_i)+\partial_{i,a}
-i\sum_{b,c}\epsilon_{abc}z_{i,c}\partial_{i,b}.
\tag{2.1}
\]
To verify these, apply either side to \(1\) and to every \(z_{i,b}\), then use
\(\sigma_a\sigma_b=\delta_{ab}I+i\sum_c\epsilon_{abc}\sigma_c\). These four local basis checks prove the identities on the whole tensor-product space.

The finite-occupation factor \(1-\mathsf E_i\) is essential. Replacing it by one introduces quadratic local monomials outside \(\mathcal F_i\), and ceases to represent the physical Pauli algebra. The displayed operators resemble oscillator operations only at the level of an exact restricted function space; unrestricted bosonic CCR are not being assumed.

## 3. Complete singlet support is an all-weight differential constraint

For a Hermitian projection, \(\Pi\le P_{L,0}\) is equivalent to
\(J_a\Pi=\Pi J_a=0\) for all \(a\), where \(J_a=\frac12\sum_i\sigma_i^a\). Indeed, common annihilation by the three collective spin operators is exactly the total-spin-zero subspace. Through (2.1), this becomes
\[
\sum_i\mathsf L_{i,a}F_\Pi=0,
\quad \sum_i\mathsf R_{i,a}F_\Pi=0.
\]
Adding and subtracting yields the equivalent **full-degree** constraints
\[
\boxed{\sum_i\left[\partial_{i,a}+z_{i,a}(1-\mathsf E_i)\right]F_\Pi=0,}
\tag{3.1}
\]
\[
\boxed{\sum_{i,b,c}\epsilon_{abc}z_{i,c}\partial_{i,b}F_\Pi=0.}
\tag{3.2}
\]
Equation (3.2) is infinitesimal rotation invariance. Equation (3.1) is stronger: a rotation-invariant operator can have nonzero-spin support, while singlet support requires this additional left/right annihilation balance.

For a fixed Pauli word \(S\), the coefficient of \(z^S\) in (3.1) reads
\[
\sum_{i:S_i=I}c_{S^{i\to a}}
+\sum_{i:S_i=a}c_{S^{i\to I}}=0.
\tag{3.3}
\]
It couples weights \(|S|+1\) and \(|S|-1\). There are constraints for **every** \(S\); retaining only the first few weights would discard most of this system. For example \(S=\sigma_j^a\) gives
\(\sum_{i\ne j}\operatorname{Tr}(\Pi\sigma_i^a\sigma_j^a)/D=-1\),
but this low-order consequence is not a replacement for (3.1).

For the two-block input space \(M_{n,0}\otimes M_{n,0}\), impose (3.1)--(3.2) separately on each block's physical sites. This does not force \(F_\Pi\) to factor and therefore keeps arbitrary joint code entanglement.

## 4. Projector idempotency must remain in the same dictionary

Transport physical multiplication to functions:
\[
f\star g=\mathscr Q^{-1}(\mathscr Q(f)\mathscr Q(g)).
\]
At one site, if \(f=f_0+\mathbf u\cdot\mathbf z\) and \(g=g_0+\mathbf v\cdot\mathbf z\),
\[
f\star g=f_0g_0+\mathbf u\cdot\mathbf v
+(f_0\mathbf v+g_0\mathbf u+i\mathbf u\times\mathbf v)\cdot\mathbf z.
\tag{4.1}
\]
Different sites tensor. Associativity follows from matrix multiplication. Exact code projectors are characterized by
\[
\boxed{F_\Pi\star F_\Pi=F_\Pi,
\quad c_P\in\mathbb R,
\quad c_I=D/2^L,}
\tag{4.2}
\]
together with the singlet equations. Hermitian idempotency already ensures positivity. Dropping idempotency and optimizing unconstrained function components would lose the common-code geometry that the converse needs.

## 5. The actual noise weight becomes an exact rescaling

The pair-product error distribution relevant to the complete KL variance is
\(v_I=49/75\), \(v_X=v_Y=v_Z=26/225\). Set
\[
\lambda^2=\frac{v_X}{v_I}=\frac{26}{147},
\qquad
F_v(z)=v_I^{L/2}F_\Pi(\lambda z).
\tag{5.1}
\]
The coefficient of \(z^P\) is \(\sqrt{v_P}\,c_P\). Equation (3.1) transforms exactly into
\[
\boxed{\sum_i\left[\partial_{i,a}
+\frac{26}{147}z_{i,a}(1-\mathsf E_i)\right]F_v=0,}
\tag{5.2}
\]
while (3.2) is unchanged. To see the scaling, differentiate \(F_\Pi(\lambda z)\), substitute \(\partial_x=\lambda^{-1}\partial_z\) and \(x=\lambda z\), then multiply the original equation by \(\lambda\).

This is an exact way to keep both singlet geometry and actual product-noise weights in one function representation. It does not prove a Gaussian approximation or justify throwing away high degree.

## 6. What the dictionary does and does not settle

The entire coefficient vector determines \(\Pi\) exactly, hence determines the code channel and its full reference Gram up to a reference basis change. Its **linear** environment image is the scalar Gram
\[
\Gamma_{PQ}=\sqrt{w_Pw_Q}\,
\operatorname{Tr}(\Pi Q^\dagger P)/D.
\]
The true reference Gram additionally uses compressed operators
\(U^\dagger Q^\dagger P U\); it is not reconstructed merely from weight aggregates \(A_j,B_j\) or from a bounded degree truncation. Recovering it from the complete \(F_\Pi\) uses the full projector and its multiplication geometry, not just an orthogonal-component norm.

Thus the exact algebraic system (3.1), (3.2), (4.2), (5.2) is a valid starting point for a complete positive-moment/relative-entropy analysis. Proving that this system constrains \(I(R:E)\) at the scale needed for H is still open. The global Frobenius theorem in the main geometry note demonstrates that the weighted coefficient \(L_2\) norm alone is not sufficient for that step.
