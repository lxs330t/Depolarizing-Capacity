# Actual singlet structure: environmental synergy and a strict negative cross term

Date: 2026-10-19. All statements below are analytic theorems about the actual product depolarizer, except the explicitly open final bridge. This does not prove or refute H.

## 1. Complete single-site privacy, with arbitrary quantum references

Let \(V_L\) encode the complete singlet multiplicity \(M_{L,0}\), for even \(L\), and let \(R\) be arbitrary. The singlet representation is trivial under collective rotations. Each single-site Pauli is a vector under the same rotations, so averaging rotations gives
\[
V_L^\dagger\sigma_i^a V_L=0,
\qquad i=1,\ldots,L,\quad a=x,y,z.
\tag{1.1}
\]
Equivalently, expand the reduced single-site operator in \(I,X,Y,Z\). For every logical matrix \(X\),
\[
\operatorname{Tr}_{\widehat i}(V_L X V_L^\dagger)
=\operatorname{Tr}(X)I_i/2.
\tag{1.2}
\]
Equation (1.2) is an equality of linear channels. Tensoring the identity on any reference is therefore valid:
\[
\rho_{R S_i}=\rho_R\otimes I_i/2.
\tag{1.3}
\]
In the physical Pauli dilation each local environment is four-dimensional. Its channel \(\mathcal N^c\) satisfies
\[
\mathcal N^c(I_2/2)=\gamma
=\operatorname{diag}(4/5,1/15,1/15,1/15).
\]
After arbitrary independent noise on the other physical sites, tracing their outputs cannot change (1.3). Hence
\[
\boxed{\omega_{R E_i}=\rho_R\otimes\gamma,
\qquad I(R:E_i)=0.}
\tag{1.4}
\]
In particular, noise acting on only one known physical site has zero true leakage for every complete-singlet input. The same conclusion follows directly from the KL products of \(I,X_i,Y_i,Z_i\), since every nonidentity product is a single-site Pauli whose compression vanishes.

This gives a structural obstruction to proving a strictly positive leakage increment separately at every site. It does not imply that conditional increments remain zero once other environments are present.

## 2. Nonnegative, genuinely multivariate leakage decomposition

Define unconditional and quantum-conditioned total correlations
\[
\operatorname{TC}(E_1:\cdots:E_L)
=\sum_i S(E_i)-S(E_1\cdots E_L),
\]
\[
\operatorname{TC}(E_1:\cdots:E_L\mid R)
=\sum_i S(E_i\mid R)-S(E_1\cdots E_L\mid R).
\tag{2.1}
\]
Both admit nonnegative chain expansions in mutual informations or conditional mutual informations. By (1.4), \(S(E_i\mid R)=S(E_i)=H(\gamma)\). Therefore
\[
\boxed{
\delta_L=I(R:E_1\cdots E_L)
=\operatorname{TC}(E_1:\cdots:E_L\mid R)
-\operatorname{TC}(E_1:\cdots:E_L).
}
\tag{2.2}
\]
The elementary interaction-information identity gives, for every \(i\),
\[
I(E_i:E_{<i}\mid R)-I(E_i:E_{<i})
=I(R:E_i\mid E_{<i})-I(R:E_i).
\]
The last term vanishes by (1.4), so
\[
\boxed{
\delta_L
=\sum_i\left[I(E_i:E_{<i}\mid R)-I(E_i:E_{<i})\right]
=\sum_i I(R:E_i\mid E_{<i}).
}
\tag{2.3}
\]
Every summand is nonnegative, even though it is written as a difference of two correlations. All leakage is stored in environmental correlations that become informative jointly; no local environment by itself contains reference information.

This is the precise sense of “synergy” used in this note. No assumption of classical environments or of commuting quantum conditional states is made.

## 3. Stronger block-local privacy, and the cross term's sign

For a joint logical input in \(M_{n,0}\otimes M_{n,0}\), denote the full first environment by \(E=E_1\cdots E_n\), the second by \(F\), and the purification by \(R\). Equation (1.2), applied to the first encoding while keeping both \(R\) and the entire second logical input as reference, gives
\[
\boxed{\omega_{R E_i F}=\omega_{RF}\otimes\gamma,
\qquad \omega_{R E F_j}=\omega_{RE}\otimes\gamma.}
\tag{3.1}
\]
Thus correlations between one local environment and the full other environment vanish even with the global reference retained. This conclusion is specific to complete local-singlet encodings; it is not a general consequence of a product noise channel.

Nevertheless the cross quantity
\[
\kappa=I(E:F\mid R)-I(E:F)
\tag{3.2}
\]
need not be nonnegative. The exact identity is
\[
\boxed{I(R:EF)=I(R:E)+I(R:F)+\kappa.}
\tag{3.3}
\]
In particular, positivity of every single-site contribution in (2.3) does not imply supermodularity with respect to two large environmental blocks. The single-site Markov properties in (3.1) do not impose a sign on (3.2).

## 4. A strict negative example within the actual \(K_n\) model

We construct a finite example with \(n=256\) physical qubits per half, entirely analytically. Its rank is two, so it is a method counterexample, not a candidate asymptotic H obstruction.

### 4.1 Two inner singlet states

Let \(|s\rangle=(|01\rangle-|10\rangle)/\sqrt2\) and take the orthonormal four-site singlets
\[
|u\rangle=|s\rangle_{12}|s\rangle_{34},
\]
\[
|v\rangle=\frac1{\sqrt3}\left(
|t_+\rangle_{12}|t_-\rangle_{34}
-|t_0\rangle_{12}|t_0\rangle_{34}
+|t_-\rangle_{12}|t_+\rangle_{34}\right),
\tag{4.1}
\]
where \(t_+=00\), \(t_0=(01+10)/\sqrt2\), \(t_-=11\). The effect \(Q=|s\rangle\langle s|_{12}\otimes I_{34}\) has expectations one and zero on these states.

Write \(\rho_u=K_4(u)\), \(\rho_v=K_4(v)\) for the uncompressed physical Bob outputs, and use root fidelity \(F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1\). Because
\[
\mathcal N_\eta^{\otimes2,*}(|s\rangle\langle s|)
=\eta^2|s\rangle\langle s|+(1-\eta^2)I_4/4,
\]
the two output expectations differ by \(\eta^2\). Hence
\[
T(\rho_u,\rho_v)=\tfrac12\|\rho_u-\rho_v\|_1\ge\eta^2,
\]
and the Fuchs--van de Graaf inequality gives
\[
\boxed{F(\rho_u,\rho_v)\le\sqrt{1-\eta^4}.}
\tag{4.2}
\]

### 4.2 Redundant logical label in the two large environments

Let \(\ell\) be a positive integer, \(n=4\ell\), and define
\[
|U\rangle=|u\rangle^{\otimes\ell},\qquad
|V\rangle=|v\rangle^{\otimes\ell}.
\]
Both are in \(M_{n,0}\). Take the flat joint code state
\[
\tau_{AC}=\tfrac12|UU\rangle\langle UU|
+\tfrac12|VV\rangle\langle VV|,
\]
purified by
\[
|\Psi\rangle_{RAC}
=2^{-1/2}(|0\rangle_R|UU\rangle+|1\rangle_R|VV\rangle).
\tag{4.3}
\]

As proved independently in `COMPLETE_CODE_GEOMETRY_AND_FROBENIUS_BARRIER.md`, the actual inner channel has a constant branch of probability
\[
\beta=(1-\eta)^4+4\eta(1-\eta)^3=1024/16875.
\tag{4.4}
\]
The complement of this constant branch contains the complete logical input. Measuring its branch flag and then distinguishing \(u\) from \(v\) gives the label with certainty on that branch and can report an erasure on the others. On \(\ell\) product inner blocks this is a binary erasure observation with success probability \(1-(1-\beta)^\ell\).

After tracing the other half, \(RE\) is a cq state: the off-diagonal reference block vanishes because \(\langle U|V\rangle=0\) and the complementary channel is trace preserving. Data processing therefore yields
\[
\boxed{I(R:E)\ge1-(1-\beta)^\ell,
\qquad I(R:F)\ge1-(1-\beta)^\ell.}
\tag{4.5}
\]
The alternative branch dilation is related to the Pauli complement by Stinespring uniqueness on the support, so these are inequalities for the actual leakage, not an additional resource.

### 4.3 The full environment has only about one bit of label information

Let \(|\phi_u\rangle_{BE}\), \(|\phi_v\rangle_{BE}\) be inner Stinespring outputs and put
\[
X_E=\operatorname{Tr}_B|\phi_u\rangle\langle\phi_v|.
\]
Uhlmann's theorem, or the trace-norm variational formula, gives exactly
\[
\|X_E\|_1=F(\rho_u,\rho_v).
\tag{4.6}
\]
The two-by-two reference-block form of the final \(\omega_{REF}\) has off-diagonal block
\(X_E^{\otimes\ell}\otimes X_F^{\otimes\ell}/2\). If \(\bar\omega\) is obtained by dephasing \(R\) in \(0,1\), then
\[
t:=\tfrac12\|\omega-\bar\omega\|_1
=\tfrac12\|X_E\|_1^{2\ell}
\le\tfrac12(1-\eta^4)^\ell.
\tag{4.7}
\]
The trace-norm equality follows from the singular values of a Hermitian block matrix \(\left(\begin{smallmatrix}0&A\\A^\dagger&0\end{smallmatrix}\right)\), and tensor-product multiplicativity of the trace norm.

The reference is a qubit, and both states have \(\omega_R=\bar\omega_R=I_2/2\). Winter's conditional-entropy continuity bound therefore gives
\[
\begin{aligned}
I(R:EF)_\omega
&\le I(R:EF)_{\bar\omega}
+2t+(1+t)h_2(t/(1+t))\\
&\le1+f(t),
\qquad f(t)=2t+(1+t)h_2(t/(1+t)).
\end{aligned}
\tag{4.8}
\]
The second step uses that \(R\) is classical in \(\bar\omega\). The bound depends only on \(\dim R=2\), not on exponentially large environmental dimensions.

Combining (3.3), (4.5), and (4.8),
\[
\boxed{\kappa\le-1+2(1-\beta)^\ell
+f\bigl(\tfrac12(1-\eta^4)^\ell\bigr).}
\tag{4.9}
\]
In particular \(\kappa\to-1\) as \(\ell\to\infty\).

### 4.4 Explicit finite certificate, no entropy eigensolver

Take \(\ell=64\), so \(n=256\) per half. Exact rational arithmetic verifies
\[
(1-\beta)^{64}<1/16,
\qquad \tfrac12(1-\eta^4)^{64}<1/1024.
\tag{4.10}
\]
For \(t\le t_0=1/1024\), monotonicity of binary entropy below \(1/2\), \(-\ln(1-x)\le x/(1-x)\), and \(\ln2>1/2\) give
\[
h_2(t/(1+t))\le h_2(t_0)
\le\frac{10}{1024}+\frac{1}{1024\ln2}
<\frac{12}{1024}.
\]
Thus
\[
f(t)\le\frac2{1024}
+\left(1+\frac1{1024}\right)\frac{12}{1024}<1/8.
\]
The final conclusion is the strict actual-channel inequality
\[
\boxed{\kappa<-1+2/16+1/8=-3/4\ \text{bit}.}
\tag{4.11}
\]

This example obeys all the single-site Markov properties (3.1). Therefore those exact local privacy conditions do not imply large-block leakage supermodularity.

### 4.5 Exponential-rank amplification: the negative cross term is extensive

Take \(t\) independent copies of the rank-two joint code (4.3) with \(\ell=64\), grouping all first halves together and all second halves together. Then
\[
n=256t,\quad \tau_t=\tau_0^{\otimes t},\quad
\operatorname{rank}\tau_t=2^t=2^{n/256},\quad S(\tau_t)=t.
\]
Every half is still a legal complete-singlet input, since a tensor product of singlets is a global singlet. The actual physical channels, purifications, and environments factor over the \(t\) copies. All mutual informations in (3.2) add, so
\[
\boxed{\kappa(\tau_t)=t\kappa(\tau_0)<-\frac{3t}{4}
=-\frac{3n}{1024}.}
\tag{4.12}
\]
Thus even a proposed all-code lower bound \(\kappa\ge-o(n)\) is false on the actual \(K_n^{\otimes2}\) model, including inputs of rank exponential in block length.

This amplification still does not challenge H. By (4.5), data processing under tracing \(F\), and additivity,
\[
I(R:EF)_{\tau_t}\ge I(R:E)_{\tau_t}>15t/16,
\]
so
\[
\boxed{T_2(\tau_t,K_n^{\otimes2})
=t-2I(R:EF)<-7t/8<0.}
\tag{4.13}
\]
One must not add the two bounds in (4.5) to lower-bound \(I(R:EF)\): the negative \(\kappa\) is exactly the obstruction to that step. Equations (4.12)--(4.13) simultaneously show an extensive false-route obstruction and a strictly losing code family for the target objective.

## 5. Consequence for the main converse mechanism

The global problem cannot be solved by adding independent positive leakage terms assigned to individual sites: each local environment is exactly private. Nor can one assume the two environmental blocks contribute supermodularly: (4.11) is a strict counterexample.

What remains viable is a comparison that keeps **all block synergies and the marginal optimization slack**. On a joint input, \(I(R:E)\) is not the same as the local leakage used to optimize \(a_n\), whose purifying reference includes the other logical block. Dropping that distinction would incorrectly turn (4.11) into a statement about H.

The state in (4.3) has entropy one bit, and its tensor amplification has entropy linear in length; both have strictly negative score by the same data-processing argument used in (4.13). Neither is an H counterexample or supplies an original-capacity lower-bound improvement. Their role is to rule out a tempting but false global leakage inequality on the actual model, even when weakened to allow a sublinear correction.

A correct remaining bridge must control the **conditional synergy gained by a high-dimensional code, relative to optimally chosen local codes**, using the actual weights and common-code operator constraints. The complete error Gram, the exact layered input normal form, and the failure of unnormalized Frobenius tests identify precisely where new entropy geometry is needed.

## 6. References used

* A. Winter, **Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints**, arXiv:1507.07775v6, Lemma 2, https://arxiv.org/pdf/1507.07775 . Only its finite-dimensional \(\dim R=2\) conditional-entropy bound is used in (4.8).
* The root-fidelity/trace-distance inequality and Uhlmann identity in (4.2), (4.6) are standard finite-dimensional identities; explicit formulas and normalization conventions were supplied above.
* Y. Zhao and D. E. Liu, arXiv:2312.16991v2, https://arxiv.org/pdf/2312.16991 , relates the full reference-Gram relative entropy to coherent-information loss. The present note does not claim that relation is new.

## 7. Certificate

`python research_round7/geometry/certify_negative_cross_synergy.py` uses only `Fraction`, checks all rational inequalities in (4.4), (4.10), (4.11), and writes `negative_cross_synergy_certificate.json`. The analytic structure is proved above; the script is not a floating entropy calculation.
