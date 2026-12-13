# D21: exact response regularity, a full-singlet comparison channel, and a delayed scalar relaxation

All logarithms are base 2; `ln` denotes the natural logarithm. This branch does **not** prove an effective tail for the actual Pauli gain. The three mathematical conclusions below have different scopes:

1. D21.1 is an actual theorem for the inherited full-memory one-qubit depolarizing response.
2. D21.2 is a globally optimized finite-block witness on the **same complete singlet space**, under a **different, flagged-erasure channel**. It shows that full-singlet erasure compatibility and very strong scalar response constraints can coexist with positive joint gain.
3. D21.3 is a precisely defined scalar necessary-constraint relaxation with arbitrary delayed gain, qualitative normalized-gain convergence and finite dyadic gain sum. It omits physical multiqubit realization. It also fails one new regularity constraint proved in D21.1; that failure is stated explicitly.

No result below is an actual physical Pauli lower bound for G_n, a counterexample to the desired tail, or an improvement of the capacity interval. No priority claim is made.

## D21.1. Actual response measures are positive potential differences of two probability measures

Use the exact notation of R20.1. Let Q be one physical qubit, V an arbitrary retained reference, and C arbitrary fixed quantum conditioning. Write

\[
\sigma=I_Q/2\otimes\rho_{VC},\qquad
\Delta=\rho_{VCQ}-\sigma,\qquad T=\operatorname{Tr}_V.
\]

Work on the support of sigma. Both sigma and T sigma have trace one and are positive definite on their respective supports. The unitary Pauli twirl gives rho <= 4 sigma. The inherited response theorem is

\[
F(\lambda):=I(V:Q\mid C)_{\sigma+\lambda\Delta}
=\lambda^2\int_{-3}^1\frac{d\nu(x)}{1-\lambda x}.
\tag{D21.1}
\]

The inherited Frenkel pushforward has

\[
h(u)=\operatorname{Tr}(\sigma+u\Delta)_-
-\operatorname{Tr}T(\sigma+u\Delta)_-\ge0,
\qquad
d\nu=(x=1/u)_*\frac{h(u)\,du}{\ln2\,|u|^3}.
\tag{D21.2}
\]

Here Tr X_- is the sum of the absolute values of negative eigenvalues, rather than a scalar negative part of the trace.

**Theorem D21.1 (continuous density and a convex-order representation).** Define

\[
m(x)=\operatorname{Tr}(\Delta+x\sigma)_-,\qquad
\widetilde m(x)=\operatorname{Tr}T(\Delta+x\sigma)_-.
\]

Then the actual measure in (D21.1) is absolutely continuous with the globally continuous density

\[
\boxed{\quad
\phi(x)=\frac{m(x)-\widetilde m(x)}{\ln2},\qquad d\nu(x)=\phi(x)\,dx.
\quad}
\tag{D21.3}
\]

In particular

\[
\begin{gathered}
\phi\ge0,\qquad \operatorname{supp}\phi\subseteq[-3,1],\qquad
\phi(-3)=\phi(1)=0,\\
\boxed{\ |\phi(y)-\phi(x)|\le |y-x|/\ln2\ },\qquad
0\le\phi(x)\le\frac{\min\{x+3,1-x\}}{\ln2}\quad(-3\le x\le1).
\tag{D21.4}
\end{gathered}
\]

More strongly, the distributional second derivatives

\[
\xi=m'',\qquad\zeta=\widetilde m''
\]

are probability measures on [-3,1], both with mean zero, and

\[
\boxed{
\begin{aligned}
m(x)&=\int(y-x)_+\,d\xi(y),\\
\widetilde m(x)&=\int(y-x)_+\,d\zeta(y),\\
\zeta&\preceq_{\rm cx}\xi,\\
\phi''&=(\xi-\zeta)/\ln2,\qquad
\|\phi''\|_{\rm TV}\le2/\ln2.
\end{aligned}}
\tag{D21.5}
\]

Thus a finite-matrix response has substantially more structure than an arbitrary positive measure with the same support and mass.

**Proof of the density formula.** The Jacobian in (D21.2) gives, for x != 0,

\[
\frac{d\nu}{dx}=\frac{|x|h(1/x)}{\ln2}.
\]

For x > 0, homogeneity of Tr X_- gives exactly m(x)-m_tilde(x). For x < 0, multiplying a Hermitian operator by a negative scalar interchanges its positive and negative parts. Set Y=Delta+x sigma. Then

\[
|x|h(1/x)=\operatorname{Tr}(-Y)_--\operatorname{Tr}(-TY)_-.
\]

For every Hermitian Y,

\[
\operatorname{Tr}(-Y)_-=\operatorname{Tr}Y_-+\operatorname{Tr}Y.
\]

Trace preservation of T cancels the last terms, giving m(x)-m_tilde(x) again. The original pushforward has no atom at x=0: its inverse image is empty in finite u. Both negative traces are continuous, so (D21.3) extends continuously through x=0.

Positivity is negative-trace contraction under T. For x>=1, Y=rho+(x-1)sigma>=0. For x<=-3, rho<=4sigma gives Y<=0; both negative traces equal minus the common trace, so their difference vanishes. This proves support and endpoint statements.

For y=x+d, d>=0, positivity and the variational characterization of negative trace give

\[
0\le m(x)-m(y)\le d\operatorname{Tr}\sigma=d,
\qquad
0\le\widetilde m(x)-\widetilde m(y)\le d.
\]

Subtracting two numbers in [0,d] yields the Lipschitz bound d/ln2. Applying it from each zero endpoint proves the pointwise tent bound.

**Proof of the curvature representation.** Negative trace is a convex function of its Hermitian argument, so m and m_tilde are convex in x. They equal -x for x<=-3, because Tr Delta=0 and Tr sigma=1, and equal zero for x>=1. Their distributional derivatives therefore rise from -1 to 0. Each second derivative is a positive probability measure supported in [-3,1]. Recovering each convex function from its second derivative and its vanishing right tail gives the two integral formulas in (D21.5). For x<-3,

\[
-x=m(x)=\int(y-x)\,d\xi(y)=\int y\,d\xi(y)-x,
\]

so xi has mean zero; similarly zeta does. Positivity m>=m_tilde says that the integrals of every hinge (y-x)_+ under xi dominate those under zeta. A continuous convex function on a compact interval is uniformly approximable by convex piecewise-linear functions, each an affine function plus a nonnegative linear combination of hinges. Equal mass and mean cancel the affine term. Thus zeta <=_cx xi by the definition of convex order, without importing a coupling theorem. Finally phi''=(xi-zeta)/ln2 and its variation is at most (xi(R)+zeta(R))/ln2=2/ln2. QED.

**Mass as a variance difference.** Integration by parts in the distributional sense, or direct integration of the compactly supported potential difference, yields

\[
\int\phi(x)\,dx
=\frac{\int y^2\,d\xi(y)-\int y^2\,d\zeta(y)}{2\ln2}.
\tag{D21.6}
\]

On [-3,1], y^2<=3-2y. Since xi has mean zero, its second moment is at most 3. Thus the inherited sharp mass bound 3/(2 ln2) follows again. This makes explicit why mass alone loses the two-probability-measure realization.

For the actual Bell-input response,

\[
\phi_{\rm Bell}(x)=\begin{cases}
(x+3)/(4\ln2),&-3\le x\le0,\\
3(1-x)/(4\ln2),&0\le x\le1,
\end{cases}
\]

one has xi=(delta_-3+3 delta_1)/4, zeta=delta_0. The second-variation bound is saturated. The new description does not compare the response measures of different optimizing inputs and does not itself bound G_n.

## D21.2. A different global channel can satisfy all these scalar tests and full-singlet erasure compatibility

### The comparison family and exact scalar realizability

Let

\[
H_4(p)=h_2(p)+p\log3,\qquad
z(p)=1-H_4(p)/2,\qquad 0\le p\le3/4,
\]

and define a flagged-erasure qubit channel

\[
\mathcal E_p(X)=z(p)X\ \oplus\ [1-z(p)]\operatorname{Tr}(X)|e\rangle\langle e|.
\tag{D21.7}
\]

It has qutrit output with a visible erasure flag. This is **not** N_p. With lambda=1-4p/3, the Bell-input actual depolarizing response is F_Bell(lambda)=2-H_4(p), so z=F_Bell/2.

For any fixed quantum V,C and any state rho_VCQ, the independent erasure flag gives

\[
\boxed{ I(V:B\mid C)_{\mathcal E_p}=z(p)I(V:Q\mid C)_\rho. }
\tag{D21.8}
\]

Indeed the unerased branch contributes the original CMI, the erased branch contributes zero, and the classical flag is independent of VC. Put c=I(V:Q|C), so 0<=c<=2. Its response measure is exactly

\[
d\nu_c=(c/2)\phi_{\rm Bell}(x)\,dx.
\tag{D21.9}
\]

This satisfies all orders of moment, support-localizer and Loewner positivity, the dimension-free mass bound, reciprocal-response concavity, continuity, and all the stronger regularity constraints of D21.1. More than formal measure feasibility is true: every individual scalar curve cF_Bell/2 is realizable as an actual one-qubit depolarizing CMI. Put a flag in C, use a Bell VQ state with probability c/2, and an independent VQ state with the remaining probability. Conditional CMI averages over the flag and equals this curve. The different flags/realizations for separate curves need not glue to one actual Pauli tensor input.

The actual own-marginal chain identity remains valid with this different global channel. For a common input and fixed other outputs, write c_L,c_J,c_B2,c_E2 for the coefficients in the four CMIs of R20.12. Entropy chain rule gives c_L=c_J+c_B2+c_E2. Multiplying by the common positive measure phi_Bell/2 gives the full measure order, rather than only its pointwise scalar version.

The actual parameter modulus is also respected. Since

\[
|z'(p)|=\tfrac12\log\frac{3(1-p)}p\le\tfrac12\log\frac3p,
\]

changing one physical erasure parameter changes I(R:B) at rate at most 2|z'|; changing all n does so at rate at most 2n|z'|. Input entropy is fixed, hence

\[
|t_p-t_q|\le2n|p-q|\log\frac3{\min(p,q)}.
\tag{D21.10}
\]

This is stronger than the inherited 4n bound. Taking maxima and comparing b_n-2a_n gives the inherited 8n gain modulus. At p>=1/4 the retention is below 1/2; the erasure channel is antidegradable, and the optimized score is zero. Thus the zero high-noise endpoint also agrees. These facts do not identify the two channels.

### Complete four-spin singlet, with the entire logical qubit retained

Let s=(01-10)/sqrt(2), t_+=00, t_-=11, t_0=(01+10)/sqrt(2). An orthonormal basis for the **complete** A_4 is

\[
|0_L\rangle=|s\rangle_{12}|s\rangle_{34},\qquad
|1_L\rangle=(|t_+t_-\rangle+|t_-t_+\rangle-|t_0t_0\rangle)/\sqrt3.
\tag{D21.11}
\]

Dimension A_4=2. Direct exact compression verifies V^dag sigma_i^a V=0 for every site and Pauli axis. Therefore a single retained physical qubit is a constant channel from the logical input and has zero correlation with any full input reference. Conversely, any three retained spins recover the logical input exactly: the complementary one-site channel is constant, equivalently the known-erasure Knill-Laflamme condition holds on the whole A_4.

For a retained physical pair ij, rotational invariance gives a direct sum of a singlet scalar and a maximally mixed spin-one state. Its logical POVM is {P_ij,I-P_ij}, where P_ij=V^dag |s><s|_ij V. Exact matrices are

\[
P_{12}=P_{34}=\begin{pmatrix}1&0\\0&0\end{pmatrix},
\]

\[
P_{13}=P_{24}=\begin{pmatrix}1/4&\sqrt3/4\\\sqrt3/4&3/4\end{pmatrix},\qquad
P_{14}=P_{23}=\begin{pmatrix}1/4&-\sqrt3/4\\-\sqrt3/4&3/4\end{pmatrix},
\tag{D21.12}
\]

up to the sign of the chosen |1_L> basis vector; the exact verifier records its own convention. All are rank-one projectors. The corresponding three logical Bloch axes have Z components 1,-1/2,-1/2. Any rank-one measurement on a purified logical input leaves pure conditional reference states. Thus for **every** logical density matrix rho and its full purifier R:

\[
I(R:Q_S)=\begin{cases}
0,&|S|=0,1,\\
S(\rho),&|S|=2,\\
2S(\rho),&|S|=3,4.
\end{cases}
\tag{D21.13}
\]

For |S|=2 the output spin junk is independent of the reference conditional on the measurement flag, so it does not change the CMI. This identity preserves the complete logical space and full R; it is not a scalar bath approximation.

Independent erasure retention z on the four spins now gives

\[
I(R:B)=L(z)S(\rho),\qquad L(z)=6z^2-4z^3.
\]

Consequently the global optimization on the full A_4 is explicit:

\[
\boxed{
t_{\mathcal E^{\otimes4}}(\rho)=[2L(z)-3]S(\rho),\qquad
a_4^{\rm era}(z)=\max\{0,2L(z)-3\}.
}
\tag{D21.14}
\]

This is an exact local optimality certificate, not an assumed numerical optimizer.

### An exact joint witness on two complete singlet blocks

Take

\[
\tau_{12}=\tfrac12(|0_L0_L\rangle\langle0_L0_L|
+|1_L1_L\rangle\langle1_L1_L|),
\tag{D21.15}
\]

purified by (|000>+|111>)/sqrt(2) on R and the two logical blocks. Its entropy is one and both marginals are maximally mixed.

For each four-spin block define the erasure-pattern classes

\[
A=4z^3(1-z)+z^4,\qquad B=6z^2(1-z)^2,\qquad C=1-A-B.
\tag{D21.16}
\]

A means at least three retained spins and hence the full logical qubit; B means exactly two and hence one of the three rank-one measurement bases; C means at most one and hence a constant channel. The random pair basis is uniform among the three, each occurring twice. When measuring one logical part of the GHZ purification while the other is absent, the average correlation with R is

\[
m=\frac{1+2[1-h_2(1/4)]}{3}
=\frac{\log3}{2}-\frac13.
\tag{D21.17}
\]

The first basis perfectly reads the classical bit. Each other basis is a binary symmetric readout with crossover 1/4, giving 1-h_2(1/4).

The exact reference/output mutual information table is

| First block | Second block | I(R:outputs), with pair bases averaged |
|---|---|---:|
| A | A | 2 |
| A | C | 1 |
| B | C | m |
| A | B | 2-m |
| B | B | 1 |
| C | C | 0 |

The symmetric entries have the same values. For A,B, the conditional joint RA state after the rank-one measurement is pure, so the CMI is 1 plus its average entanglement entropy, namely 1+(1-m). For B,B the product of two rank-one measurements leaves a pure conditional R, so the correlation is S(R)=1, irrespective of the two bases. These arguments establish the whole table without discarding any reference.

Since 2A+B=L and A-C=L-1, the resulting joint MI is

\[
\begin{aligned}
I_J&=2A^2+2AC+2AB(2-m)+B^2+2BCm\\
&=L+B(L-1)(1-2m).
\end{aligned}
\]

Therefore

\[
\boxed{
t_J=2L-3+2B(L-1)\left(\frac53-\log3\right).
}
\tag{D21.18}
\]

Take the rational retention z=1681/2500. Then

\[
L=\frac{5846499509}{3906250000},\qquad
2L-3=-\frac{12875491}{1953125000}<0,
\]

\[
B=\frac{5686230822363}{19531250000000}.
\]

The integer inequality 3^17<2^27 proves log3<27/17, so 5/3-log3>4/51. Substituting into (D21.18), with L-1>0, gives the exact certificate

\[
\boxed{
a_4^{\rm era}=0,\qquad
b_4^{\rm era}\ge t_J>
\frac{2608802510943388156589}{162124633789062500000000}
>0.01609.
}
\tag{D21.19}
\]

There is a unique p in (0,1/4) with z(p)=1681/2500, because H_4 is strictly increasing there. Rational logarithm bounds in the verifier isolate it to approximately 0.10588468410125. Its numerical value is a diagnostic, not the positivity proof.

**Interpretation.** Even full singlet input compatibility, exact one-site erasure recovery, full R, all-order positive response constraints, the new probability-potential regularity, pointwise individual actual-response realizability, own-marginal order, physical parameter continuity and correct zero endpoints do not force one-block score additivity for every global channel sharing them. The different global error geometry of N_p is indispensable. D21.19 is only a four-spin comparison-channel obstruction: it does not prove a linear-in-n gain, arbitrary delayed gain, or a failure of an effective tail for N_p.

## D21.3. A weaker, all-scale scalar relaxation permits arbitrary late gain

This section isolates the logical difference between qualitative convergence and an effective modulus. It is a scalar relaxation; its data are not claimed to be joint density matrices, physical singlet channels, or actual Pauli optimizers. In particular the complete-singlet one-site erasure constraints and the new curvature-probability constraint are not imposed.

### Precisely defined relaxation

For even n set

\[
s_n=\log\dim A_n=\log C_{n/2},\qquad C_m=\frac1{m+1}\binom{2m}{m}.
\]

Define two normalized response functions

\[
J(\lambda)=\tfrac12F_{\rm Bell}(\lambda),\qquad
W(\lambda)=1-h_2((1-\lambda)/2).
\]

Their respective response measures have densities phi_Bell/2 and

\[
\phi_W(x)=\frac{1-|x|}{2\ln2}\mathbf1_{[-1,1]}(x).
\tag{D21.20}
\]

The latter follows by differentiating W twice, or by the classical perfectly correlated binary input through qubit depolarization. Put

\[
\ell=-3+2(J+W),\quad g=3-4W,\quad
T_h=s_n[\ell+(h/2)g],\quad 0\le h\le1.
\tag{D21.21}
\]

Assign the branch input entropy and reference/output MI

\[
S_h=s_n(1-h/2),\qquad
I_h=s_n[J+(1-h)W],
\tag{D21.22}
\]

so T_h=2I_h-3S_h exactly. The per-site scalar measure is

\[
d\nu_{n,h}=\frac{s_n}{n}
\left[\frac12\phi_{\rm Bell}+(1-h)\phi_W\right]dx.
\tag{D21.23}
\]

This positive measure is absolutely continuous, supported in [-3,1], and has mass at most

\[
\frac{s_n}{n}\left[\frac{3}{4\ln2}+\frac{1-h}{2\ln2}\right]
\le\frac{5}{4\ln2}<\frac{3}{2\ln2}.
\]

Consequently **all orders** of the inherited moment/Hankel/localizer/Loewner tests and reciprocal-response concavity hold analytically. This assertion does not rely on checking a finite moment truncation. The density is continuous, zero at the support endpoints, and 1/ln2-Lipschitz: its three slopes, in units 1/ln2, are 1/8, 1/8+(1-h)/2, and -3/8-(1-h)/2. All have magnitude at most 7/8.

Let H_n be any nondecreasing sequence in [0,1]. Define the available branch envelope

\[
\mathcal A(H)=\max\{0,\ell,\ell+(H/2)g\},\quad
a_n^{\rm sc}=s_n\mathcal A(H_n),\quad
b_n^{\rm sc}=2s_n\mathcal A(H_{2n}).
\tag{D21.24}
\]

Including h=0 ensures that A is nondecreasing in H even when g<0. Product branches are included because H_2n>=H_n. Thus

\[
\begin{aligned}
G_n^{\rm sc}&=2s_n[\mathcal A(H_{2n})-\mathcal A(H_n)]\ge0,\\
f_n^{\rm sc}&=(s_{2n}-2s_n)\mathcal A(H_{2n})\ge0,\\
a_{2n}^{\rm sc}&=b_n^{\rm sc}+f_n^{\rm sc}.
\end{aligned}
\tag{D21.25}
\]

Catalan supermultiplicativity proves the second inequality. Also 0<=A<=1 because I_h<=2S_h, so T_h<=S_h<=s_n. The elementary central-binomial bound gives

\[
0\le s_{2n}-2s_n\le2\log[(n+1)(n/2+1)],
\tag{D21.26}
\]

an explicit O(log n) fusion envelope.

The joint branch labelled h_J=H_2n may be assigned its OWN local branches h_L=H_n, with input entropy 2s_n(1-h_J/2) and each marginal entropy s_n(1-h_L/2). Their input mutual information is s_n(h_J-h_L)>=0. Their per-site measures satisfy

\[
\nu_{n,h_L}-\nu_{n,h_J}
=\frac{s_n}{n}(h_J-h_L)\phi_W(x)dx\ge0.
\tag{D21.27}
\]

One can split this positive difference equally between the two nonnegative scalar terms in the own-marginal chain identity. For global entropy bookkeeping set I_A=s_n(h_J-h_L), I_B=I_A W and I_E=I_A(1-W). They obey 0<=I_B,I_E<=I_A and

\[
\Xi=I_A-2I_B+2I_E=I_A g.
\]

At lambda=1, J=W=1, A=1 independently of H, so a_n=s_n and b_n=2s_n as required by the noiseless dimensions. At lambda=0, A=0. For p>=1/4, J<3/4 and J+W<3/2, so both endpoint branch scores are negative and A=0. The zero endpoints hold.

The inherited parameter moduli also hold on (0,1/4). With L_p=log(3/p),

\[
|J'(p)|\le L_p/2,\qquad |W'(p)|\le2L_p/3.
\]

Because the h-branch is the convex combination (1-h)ell+h(-3/2+2J), its derivative has magnitude at most 7L_p/3. This is below the 4L_p score constant. For G, it vanishes where g<=0. Where g>0 and both active envelopes are positive, G=s_n(H_2n-H_n)g and |G'|<=8nL_p/3. If only the upper envelope is positive, G=2s_n T_H/s_n and |G'|<=14nL_p/3. Thus the inherited 8nL_p gain constant is respected. Maxima are locally Lipschitz, and these piecewise derivative estimates integrate across switches.

### Arbitrary delayed ramps, while preserving the known qualitative limits

Choose an arbitrary even N>=10, and put

\[
H_n=\operatorname{clip}((n-N)/N,0,1).
\tag{D21.28}
\]

At the fixed comparison parameter lambda_*=91/100, p_*=27/400, certified rational logarithm bounds give

\[
\ell_* >0.00696>0,\qquad g_*>0.05906>1/20.
\tag{D21.29}
\]

Hence A(H)=ell_*+Hg_*/2, so

\[
G_n^{\rm sc}=s_n g_*(H_{2n}-H_n).
\tag{D21.30}
\]

For every fixed N, H_n=1 once n>=2N. Therefore G_n is **eventually exactly zero**, G_n/n tends to zero, and every dyadic gain series is finite. These qualitative inherited facts are not violated.

However H_N=0 and H_2N=1. Since C_m>=2^m for m>=5 (start at C_5=42 and use C_(m+1)/C_m>=2),

\[
\frac{G_N^{\rm sc}}N=\frac{s_N}N g_*\ge g_*/2>1/40,
\]

and

\[
\boxed{
T_G^{\rm sc}(N)=\sum_{j\ge0}\frac{G_{2^jN}^{\rm sc}}{2^{j+1}N}
=\frac{G_N^{\rm sc}}{2N}>1/80.
}
\tag{D21.31}
\]

The delay N can be arbitrarily large. Thus no **uniform** effective modulus tending to zero can be inferred from this precisely stated scalar package alone, across this class. The exact dyadic identity is retained: a_n/n tends to A(1), and telescoping a_2n-2a_n=G_n+f_n gives

\[
\mathcal A(1)-a_n/n
=\sum_{j\ge0}\frac{G_{2^jn}+f_{2^jn}}{2^{j+1}n}.
\tag{D21.32}
\]

This does not put an unknown tail into an error term; all artificial quantities are explicitly defined.

Loose constant deletion bounds are also retained. Catalan ratios give 0<=s_n-s_(n-2)<=2, and A is 3/2-Lipschitz in H. In the active ramp, n<=2N and H_n-H_(n-2)<=2/N. Therefore

\[
0\le a_n-a_{n-2}\le2+6=8.
\]

For b_n, H_2n-H_(2n-4)<=4/N and an active change implies n<=N+2; using the previous length n-2<=N gives

\[
0\le b_n-b_{n-2}\le4+12=16.
\tag{D21.33}
\]

These are loose length Lipschitz inequalities, not the actual kappa_(n,p) conditional-credit identity.

### Exact boundary of the negative conclusion

The delayed model does not satisfy the new probability-curvature condition of D21.1 at the maximal entropy h=0: for the unscaled density phi_Bell/2+phi_W, the total variation of its distributional second derivative is 3/ln2, above 2/ln2. Since s_n/n tends to one, the per-site factor does not repair it asymptotically. Therefore D21.31 is **not** a no-go theorem for a relaxation strengthened by all of D21.1.

Also omitted are: a common physical density-matrix realization; complete-singlet one-site erasure compatibility; the identical actual Pauli tensors across block lengths; the actual stopped-deletion branch credits and optimization deficits; and problem-specific operational capacity/achievability anchors beyond the formal regularized identity and endpoints. In particular the artificial limit A(1) is not asserted to equal Q(N_p). One must not describe this model as satisfying *all current physical information*.

This narrower result is useful: all-order positive kernels, own-marginal order, the qualitative normalized-gain limit, the qualitative dyadic summability, elementary length bounds and parameter continuity do not by themselves supply a uniform effective modulus. The stronger finite-block full-singlet example D21.2 survives the additional scalar regularity, but has no all-scale delay claim.

## D21.4. Independent audit of A21

The independently read target was selection/PROOFS.md, sections A21.1-A21.5. The following claims pass on their stated scope.

1. The one-root compatible instrument-tree relative-entropy budget is an exact direct-sum/DPI telescope. It pays the initial divergence once. It does not assume a quantum conditional-relative-entropy chain rule.
2. If rho<=2^L beta, complete positivity gives P_h rho_h<=2^L R_h beta_h. First-crossing prefixes with conditional Dmax>L+t obey P_h<2^-t R_h; the first-crossing antichain is prefix-free, hence its R probabilities sum to at most one. This proves the time-uniform bound 2^-t without a depth union bound. Integrating the tail yields \(\mathbb E Z\le L+1/\ln2\) and \(\mathbb E\,2^{\gamma(Z-L)_+}\le1/(1-\gamma)\). These are valid even though the likelihood operators need not commute.
3. The correlated lift beta_hat=(1-q)rho_Q tensor alpha_A+q rho_QA has logarithmic Dmax domination, the inherited small marginal score deficit, and I(Q:A)<=q I(Q:A)_rho by joint convexity. It is a comparison state, not free operational creation of correlation.
4. A21.3's **actual Pauli, actual complete-singlet** obstruction is valid. For an exact local optimizer alpha, its Schmidt purification tau in A_n tensor A_n has the same marginals alpha. The mixture beta=(1-q)alpha tensor alpha+q tau keeps those optimizing marginals exactly. Convexity gives I_beta<=2qS(alpha); the signed score identity and local DPI give score deviation in [-I_beta,3I_beta]. Domination gives Dmax<=log(1/q), while

\[
\operatorname{Tr}\tau[\log\beta-\log(\alpha\otimes\alpha)]
=2S(\alpha)-D(\tau\Vert\beta)
\ge2S(\alpha)-\log(1/q).
\]

The low-noise estimate a_n>=57n/256 for n divisible by4, p<=1/1024, follows from the true four-spin singlet input and the true Pauli environment. Thus S(alpha)>=a_n. For n>=256, log(n+1)/n<=9/256, giving 87n/256>=n/4 for the cross term. All steps use actual domains and certified optimizing marginals, not a guessed optimizer.

5. The quantifier caveat in A21.3 is essential and correct: the tested tau is pure, so its joint score is zero and its deficit is extensive in that low-noise range. Beta is near the product benchmark 2a_n, while its gap to b_n can still contain the unknown G_n. This does not refute a bridge restricted to actual joint near optimizers.

6. A21.4's one-root score ledger follows by conditional expectation telescoping and the inherited exact per-state stopped-cost formula C=kappa-F. In the joint tree each k step comprises two sequential actual deletions, so its common background is 2kappa. The resulting signed scale identity retains the terminal local deficit. No bound on that endpoint deficit follows from the input-tree Dmax/KL budget alone, and no changing-length noisy-channel divergence is being silently telescoped.

7. The new external-regret transfer A21.19-A21.23 passes. For beta_h=q_h rho_h+(1-q_h)eta_h, the exact binary Holevo correction is at most h_2(q_h), so q_h d_h(rho_h)<=d_h(beta_h)+h_2(q_h). Complete positivity gives q_h=qP_h/R_h<=1. Multiplying by R_h/q and using sum R_h q_h=q proves the stated comparator-path expectation bound by entropy concavity. For exact optimizing endpoint beta_h with supp rho_h contained in supp beta_h, beta_h is interior to its support face. Both positive and negative sufficiently small trace-zero variations in that face are legal, so the score gradient vanishes; the exact entropy expansion gives d_h(rho_h)=2D_B-D_A-2D_E<=D_A. Tree DPI then bounds the endpoint average once. The arbitrary-test eigenvector soft-mixture example has comparator deficit between q a_n-h_2(q) and q a_n+3h_2(q), while the test deficit is a_n. It correctly shows that inverse-q amplification cannot generally be discarded; it is not a reachable-nearoptimizer counterexample. The sufficient physical comparator property is its own weighted endpoint regret o(q_n n), not merely a small root deficit.

No actual effective gain-tail conclusion follows from A21 alone. The precise remaining burden is an actual physical comparison of the signed conditional noise credits and the endpoint lawful local reoptimization deficit for a joint-nearoptimal reachable family.

### Final independent scope audit: root complement geometry and B hard parity

Root's COMPLEMENT_GEOMETRY.md R21.1-R21.23 passes direct algebraic audit. With T_(b,a),i=conjugate(K_i(b,a)), the complement is T^dag(I_B tensor X)T and Tr_B TT^dag=I_A. Invertible T therefore preserves the entire positivity order, including arbitrary references, and exactly preserves Dmax. Substitution of the inverse complement state proves the RLD identity. For the heralded recovery SDP, the rank-one Choi matrix of q id forces every R_l M_b to be scalar times identity; the stated trace-nonincreasing congruence condition is equivalent to Z_B tensor I_A<=TT^dag. It is the positive-state replacer weight alpha_+, rather than the quasi-state variant. The unitary U in R21.19 proves every continuous maximal-g congruence identity; the preparation-channel proof of BS>=Umegaki and the gap identity are sound. Recovery success has probability q for every input operator, so its flag is independent of R; this validates I(R:E)>=2qS with a complete flagged success/failure channel. None of these statements is deterministic recovery or a useful uniform Umegaki contraction. The all-replacement lower q>=(4p/3)^n remains exponentially weak.

B's HARD_PARITY.md also passes. The optimizer support is a legitimate differentiable face, and all supported variations have fixed Bob/environment supports; therefore the stated gradient is scalar on that face. The moving marginal term in the hard parity entropy formula is kept until that stationarity is used, rather than incorrectly assuming fixed marginals. In the actual replacement branch the nontraceless alpha Z contributes z I/d, yielding q<=1-c(1-z^2); omitting z would be wrong. Tensor expansion gives precisely (q^k-z^(2k))/(1+z^k)^2, and the scalar Jensen inequality \(D\le\log_2(1+\chi^2)\) supplies the Umegaki upper bound. The even k_* rounding ensures u^k<=1/16, and the integer inequality 17^6<2*16^6 proves the strict gain exceeds one half. The eigenvalue-entropy scalar inverse and greedy two-bin partition also correctly make k_0 independent of the unknown optimizer spectrum when a positive score L is certified. This establishes a legal constant increase over repeated-module score and a strictly positive finite-block gap lower bound. It does not assert G_m>0 or an upper bound on any optimized gain tail.

## Reproducibility and status

Run:

    python research_round21/audit/verify_erasure_singlet.py
    python research_round21/audit/verify_scalar_delay.py
    python research_round21/audit/verify_density_curvature.py

The first script checks the whole A4 isometry, all one-site compressed Pauli operators, total spin, all six pair-projector matrices, exact local global-optimality coefficient, the exact rational joint lower bound, and a certified rational parameter interval. The second certifies the fixed interior signs by rational logarithm bounds and the delayed-ramp arithmetic; its all-order measure and all-block statements rely on the analytic proof, not finite sampling. Floating point numbers in the JSON files are explicitly diagnostic.

Root independently checked all 256 pairs of four-spin erasure flags via Schmidt entropy with the full reference, obtaining I_J approximately 1.508518941463105 and t_J approximately 0.01703788292621, and checked eight arbitrary mixed local inputs to floating-point error below 4.5e-16. Its separate root/verify_erasure_independent.py is a convention and formula audit, not a substitute for D21.19's exact rational proof.

Actual target: T_G(n,p)<=epsilon_G(n,p) with all constants and onset explicit remains **OPEN**. The new actual positive theorem is D21.1; the sharp repaired finite-block method boundary is D21.2; the narrower all-scale scalar nonuniformity theorem is D21.3. The most useful next physical task is a **joint compatibility theorem across actual Pauli bath cuts and lawful external optimizer transport**, beyond individual scalar response realizability.
