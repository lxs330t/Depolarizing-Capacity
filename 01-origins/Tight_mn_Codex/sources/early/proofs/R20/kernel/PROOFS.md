# B20: a common positive noise-response measure, and the cost of changing quantum conditioning

Date: 2026-10-22. All information quantities are in bits, and `ln` denotes the natural logarithm. The physical depolarizing parameter in the project is the TOTAL nonidentity Pauli probability, not the replacement probability. No single numerical value of that parameter is used as a proof criterion.

This branch proves a finite-dimensional structural theorem for a local depolarizing channel with arbitrary quantum side information. Its two-point comparison was already implied by the differential inequality in Round15; the common positive measure, its moment/Loewner constraints, and the explicit moving-conditioning obstruction are the stronger structures developed in Round20. The root independently derived the compact measure and Loewner version, and D independently checked the exact moving-conditioning witness. No claim of literature priority is made. These statements do not prove an effective tail for the actual optimized `G_n`.

## B20.1. A conditional mutual information is a DPI defect

Let `V,C,Q` be arbitrary finite quantum systems, with `dim Q=d>=2` and an arbitrary state `rho=rho_VCQ`. There is no bound on the dimensions of `V` and `C`; neither is assumed classical. Define the actual replacer on `Q`, its complementing conditional expectation, and the attenuated state by

\[
T_Q(X)=\frac{I_Q}{d}\otimes\operatorname{Tr}_QX,\qquad
\sigma=T_Q\rho=\rho_{VC}\otimes I_Q/d,\qquad
\Delta=\rho-\sigma,
\]
\[
\rho_\lambda=\sigma+\lambda\Delta,
\qquad 0\le\lambda\le1,
\qquad F(\lambda)=I(V:Q\mid C)_{\rho_\lambda}.
\tag{B20.1}
\]

The channels in (B20.1) act only on `Q`. In particular the conditioning marginal `rho_VC` remains fixed as `lambda` changes. Let `M=Tr_V`. Direct entropy expansion gives

\[
\begin{aligned}
D(\rho_\lambda\Vert\sigma)
&=\log_2d-S(Q\mid VC)_{\rho_\lambda},\\
D(M\rho_\lambda\Vert M\sigma)
&=\log_2d-S(Q\mid C)_{\rho_\lambda},\\
F(\lambda)
&=D(\rho_\lambda\Vert\sigma)
-D(M\rho_\lambda\Vert M\sigma).
\end{aligned}
\tag{B20.2}
\]

Thus `F` is a difference of two relative entropies, but it is a single nonnegative data-processing defect for the channel `M`. One must not infer inequalities for this difference by subtracting separately ordered BKM metrics.

All supports below can be restricted to `supp(rho_VC) tensor Q`. The following complete order inequality holds:

\[
0\preceq\rho\preceq d\,\rho_{VC}\otimes I_Q=d^2\sigma.
\tag{B20.3}
\]

Here is a short proof which keeps arbitrary quantum `VC`. Pinch `rho` in any orthonormal basis of `Q`. The pinching inequality gives `rho <= d sum_i rho_ii tensor |i><i|`. Each positive diagonal block `rho_ii` is at most `sum_j rho_jj=rho_VC`, yielding (B20.3). Equivalently this is the familiar complete index `d^2` of a `d`-dimensional replacer. For every `lambda<1`, `rho_lambda >=(1-lambda)sigma`, so every displayed relative entropy is finite on the declared support.

## B20.2. A compact positive measure common to all local noise levels

We use Frenkel's relative-entropy integral formula (Quantum 7, 1102 (2023), arXiv:2208.12194v4, Theorem 6). For normalized states `a,b`, in natural units,

\[
D(a\Vert b)=\int_{\mathbb R}
\frac{\operatorname{Tr}[(1-t)a+tb]_-}{|t|(t-1)^2}\,dt.
\tag{B20.4}
\]

For a Hermitian `X`, `Tr X_-=(||X||_1-Tr X)/2`. A positive trace-preserving map contracts the trace norm of Hermitian matrices; hence

\[
h(u):=\operatorname{Tr}(\sigma+u\Delta)_-
-\operatorname{Tr}(M\sigma+uM\Delta)_-\ge0.
\tag{B20.5}
\]

Put `b=d^2`. The matrix in the first negative part is positive whenever

\[
-\frac1{b-1}\le u\le1.
\tag{B20.6}
\]

For `0<=u<=1` this is convexity. For negative `u`, use
`sigma+u(rho-sigma)=(1+|u|)sigma-|u|rho >=[1-(b-1)|u|]sigma`.
Therefore `h(u)=0` on the whole interval (B20.6).

Applying (B20.4) to the two terms in (B20.2), converting to bits, and making the change of variables `u=(1-t)lambda` gives

\[
\frac{F(\lambda)}{\lambda^2}
=\frac1{\ln2}\int_{\mathbb R}
\frac{h(u)}{|\lambda-u|u^2}\,du.
\tag{B20.7}
\]

The two relative-entropy integrals are finite, and their integrand difference is nonnegative, so subtraction and the variable change are justified without cancellation of divergent signed terms. On the support of `h`, either `u>1` or `u<-1/(b-1)`; for `0<lambda<1`,

\[
|\lambda-u|=|u|\left(1-\frac\lambda u\right).
\]

Let `nu` be the pushforward of the positive measure

\[
\frac{h(u)}{\ln2\,|u|^3}\,du
\quad\text{under}\quad x=1/u.
\tag{B20.8}
\]

It is finite. Indeed `Tr Delta=0`, `||Delta||_1<=2`, and adding a positive matrix cannot increase its negative trace; therefore
`h(u)<=Tr(sigma+uDelta)_-<=|u| Tr Delta_{+/-}<=|u|` on each half-line, and the resulting `|u|^{-2}` tails are integrable. Its support lies in `[-(b-1),1]`. We have proved:

**Theorem B20.1 (common positive response measure).** For every finite state in (B20.1), there is a finite nonnegative measure `nu`, depending on the actual state and its fixed quantum conditioning system, such that

\[
\boxed{
F(\lambda)=\lambda^2\int_{[-(d^2-1),1]}
\frac{d\nu(x)}{1-\lambda x},\qquad 0<\lambda<1.
}
\tag{B20.9}
\]

The same measure works at every `lambda`. The expression extends analytically to `-1/(d^2-1)<lambda<1`. In particular, it is not a collection of independently chosen pointwise entropy bounds. The interval is the completely positive attenuation range for a `d`-dimensional depolarizing channel, with endpoints interpreted by limits when finite.

This theorem retains all quantum side information. Applied to a physical qubit of the actual `K_(n,p)` output, `C` may contain an exponentially large quantum system, provided that this system is held fixed while that qubit's noise is varied.

## B20.3. Finite buffered comparisons and exact zero structure

Take `0<lambda_1<lambda_0<1`. The ratio of the kernels at the two noise levels is

\[
\left(\frac{\lambda_1}{\lambda_0}\right)^2
\frac{1-\lambda_0x}{1-\lambda_1x}.
\]

The last factor decreases with `x`. Evaluating its extremal values at `x=1` and `x=-(d^2-1)` and integrating the nonnegative common measure proves

\[
\boxed{
\left(\frac{\lambda_1}{\lambda_0}\right)^2
\frac{1-\lambda_0}{1-\lambda_1}F(\lambda_0)
\le F(\lambda_1)
\le
\left(\frac{\lambda_1}{\lambda_0}\right)^2
\frac{1+(d^2-1)\lambda_0}{1+(d^2-1)\lambda_1}F(\lambda_0).
}
\tag{B20.10}
\]

For a physical qubit `d=2`, write

\[
\lambda_i=\eta_{p_i}=1-4p_i/3,
\qquad 0<p_0<p_1<3/4.
\]

The bounds become

\[
\boxed{
\left(\frac{\eta_{p_1}}{\eta_{p_0}}\right)^2
\frac{p_0}{p_1}F(p_0)
\le F(p_1)
\le
\left(\frac{\eta_{p_1}}{\eta_{p_0}}\right)^2
\frac{1-p_0}{1-p_1}F(p_0).
}
\tag{B20.11}
\]

Both constants are independent of the dimensions and ranks of the quantum memories. This is also obtained by integrating Round15's already-proved conditional production bound

\[
\left(1+\frac1{4(1-p)}\right)F
\le-\frac{dF}{ds}
\le\left(1+\frac3{4p}\right)F,
\qquad s=-\ln\eta_p.
\tag{B20.12}
\]

Thus (B20.11) is a finite corollary of existing R15 results, independently rederived here. In contrast, (B20.9) places all noise levels in one common positive-measure family.

For a fixed state and fixed conditioning system, either `nu=0` and `F` is identically zero throughout the interior, or `nu!=0` and `F(lambda)>0` at every interior positive `lambda`. An isolated interior zero is impossible in this fixed-conditioning setting. The lower factor in (B20.11) degenerates as `p_0` tends to zero, consistent with information-fragility examples; no uniform noiseless lower ratio is claimed.

## B20.4. Moment, curvature, and finite-point compatibility

Define `J(lambda)=F(lambda)/lambda^2`, and `m_k=int x^k dnu(x)`. For `|lambda|<1/(d^2-1)` (or the entire analytic domain using local expansions),

\[
J(\lambda)=\sum_{k\ge0}m_k\lambda^k.
\tag{B20.13}
\]

Every finite Hankel and support-localizing matrix is positive semidefinite:

\[
[m_{i+j}]_{i,j=0}^r\succeq0,\qquad
[(d^2-1)m_{i+j}+m_{i+j+1}]_{i,j=0}^r\succeq0,
\]
\[
[m_{i+j}-m_{i+j+1}]_{i,j=0}^r\succeq0.
\tag{B20.14}
\]

These are simply the integrals of `|sum_i c_i x^i|^2`, multiplied respectively by `1`, `x+d^2-1`, and `1-x`. Individual odd moments need not be positive.

For the curvature constraint, differentiate under the finite measure on any compact subinterval of the analytic domain:

\[
J'=\int\frac{x\,d\nu(x)}{(1-\lambda x)^2},\qquad
J''=2\int\frac{x^2\,d\nu(x)}{(1-\lambda x)^3}.
\]

Weighted Cauchy--Schwarz gives

\[
\boxed{J J''\ge2(J')^2.}
\tag{B20.15}
\]

Indeed use the two square-integrable functions `(1-lambda x)^(-1/2)` and `x(1-lambda x)^(-3/2)`. Wherever `F>0`, (B20.15) is equivalent to concavity of

\[
\boxed{\frac{\lambda^2}{F(\lambda)}=\frac1{J(\lambda)}.}
\tag{B20.16}
\]

There is also a genuinely finite multi-point constraint. Put `h_0(lambda)=F(lambda)/lambda`. For arbitrary points `lambda_i` in the analytic interval, define the Loewner matrix by divided differences, with diagonal entries `h_0'(lambda_i)`. Then

\[
L_{ij}=\int
\frac{d\nu(x)}{(1-\lambda_ix)(1-\lambda_jx)}\succeq0.
\tag{B20.17}
\]

This is a Gram matrix in `L^2(nu)`. Thus `h_0` is operator monotone on `(-1/(d^2-1),1)`. This common-measure compatibility, rather than separate values of a scalar error count, is the structural consequence of keeping the quantum conditional information intact.

## B20.5. A sharp uniform bound on the quadratic coefficient

The measure mass is the high-noise quadratic coefficient:

\[
m_0=\lim_{\lambda\to0}\frac{F(\lambda)}{\lambda^2}
=\frac{g_\sigma(\Delta)-g_{M\sigma}(M\Delta)}{2\ln2},
\tag{B20.18}
\]

where the BKM metric `g` is in natural units. Monotonicity makes the numerator nonnegative. To bound it above, work in an eigenbasis of `sigma`; the scalar inequality

\[
\frac{\ln a-\ln b}{a-b}
=\int_0^1\frac{dt}{(1-t)a+tb}
\le\frac12\left(\frac1a+\frac1b\right)
\]

gives `g_sigma(Delta)<=Tr Delta sigma^{-1}Delta` for Hermitian `Delta`. Because `rho<=d^2 sigma`,

\[
\operatorname{Tr}\Delta\sigma^{-1}\Delta
=\operatorname{Tr}\rho\sigma^{-1}\rho-1
\le d^2-1.
\]

The last inequality follows by sandwiching `sigma^{-1/2}rho sigma^{-1/2}<=d^2I` with `rho^{1/2}`. Consequently

\[
\boxed{0\le m_0\le\frac{d^2-1}{2\ln2}.}
\tag{B20.19}
\]

The bound is tight: take `C` trivial and `rho_VQ` a maximally entangled state of Schmidt rank `d`. Then `sigma=I/d^2`, `MDelta=0`, and `g_sigma(Delta)=d^2-1`.

The support of the measure also gives the explicit uniform estimate

\[
\boxed{
\frac{m_0\lambda^2}{1+(d^2-1)\lambda}
\le F(\lambda)
\le\frac{m_0\lambda^2}{1-\lambda}
\le\frac{(d^2-1)\lambda^2}{2\ln2(1-\lambda)}.
}
\tag{B20.20}
\]

This is a local response estimate with arbitrary quantum memory, not a bound on the whole channel's optimized gain. Along simultaneous noise on all sites the state and the conditioning system that determine `nu` themselves change.

## B20.6. Why simultaneous noise cannot use the same measure: a full-rank exact witness

The following counterexample uses the actual physical qubit depolarizing map, but its input is a classical full-rank two-qubit state with a classical auxiliary reference. It is NOT a complete-singlet input, and it is NOT asserted to be near an optimizer. Its role is to exclude a general tensorization shortcut from (B20.11).

Fix any `q in (0,1/4)` and let `L=eta_q=1-4q/3`. Let `X` be an untouched classical reference and `Z,Y` the computational-basis variables of two actual physical input qubits, with values `+/-1`. Define

\[
P(x,z,y)=\frac18\left[
1+\frac L8xz+\frac18yz+\frac{L^3}{64}xy
\right].
\tag{B20.21}
\]

Every probability is strictly positive because the bracket is at least
`1-L/8-1/8-L^3/64 >=47/64`. The distribution is normalized since every displayed nonconstant Walsh character has zero uniform mean. It therefore defines an actual full-rank diagonal state; there are no singular-support or rare-branch limits.

Apply the same actual `N_p` to `Z,Y`, leaving `X` untouched. A computational-basis bit is attenuated by `eta_p`, and a two-bit Walsh character by `eta_p^2`. Thus the output is

\[
P_p(x,z,y)=\frac18[1+A xz+B yz+Cxy],
\]
\[
A=\frac{L\eta_p}{8},\qquad
B=\frac{\eta_p^2}{8},\qquad
C=\frac{L^3\eta_p}{64}.
\tag{B20.22}
\]

The conditional means at fixed `Z=z` are `E[X|z]=Az`, `E[Y|z]=Bz`, `E[XY|z]=C`. Since all probabilities are positive, conditional independence is equivalent to

\[
C=AB.
\]

It holds exactly when `p=q` in the target interval. More explicitly,

\[
C-AB=\frac{L\eta_p(L^2-\eta_p^2)}{64}.
\tag{B20.23}
\]

The conditional joint distribution differs from its product of marginals by `(C-AB)xy/4`, whose `l1` norm is `|C-AB|`. Pinsker's inequality in bits gives

\[
\boxed{
I(X:Y_p\mid Z_p)\ge
\frac{L^2\eta_p^2(L^2-\eta_p^2)^2}{8192\ln2}>0
\quad(p\ne q),
}
\tag{B20.24}
\]

whereas `I(X:Y_q|Z_q)=0` exactly. By choosing two noise levels on either side of, or with one endpoint at, `q`, this rules out any all-input positive multiplicative lower comparison or finite multiplicative upper comparison under SIMULTANEOUS noise on the conditioned and conditioning systems, even on a compact interval bounded away from zero.

There is no contradiction with (B20.9): in (B20.21)--(B20.24), the conditioning system `Z_p` changes with `p`. No common measure is asserted across such experiments. D independently verified the probability coefficients, the interior zero, the `47/64` positivity bracket and the Pinsker constant.

## B20.7. The correct additive repair keeps the true fresh bath

The failure just shown has a precise information-flow remainder. Start with any state of `VQC`. First add a local depolarizing increment to `Q`, giving `Q'` while retaining `C`. Next apply any physical channel `C->C'` with a genuine Stinespring environment `F_C`. Define

\[
F_{\rm mid}=I(V:Q'\mid C),\qquad
F_{\rm new}=I(V:Q'\mid C').
\]

Isometric invariance gives `F_mid=I(V:Q'|C'F_C)`. Expanding `I(V:Q'F_C|C')` in two orders proves the exact signed identity

\[
\boxed{
F_{\rm new}-F_{\rm mid}
=I(V:F_C\mid C')-I(V:F_C\mid Q'C').
}
\tag{B20.25}
\]

Both terms on the right are genuine conditional mutual informations in the SAME actual extension. Dropping one sign is not an equality. In particular, combining the fixed-conditioning comparison `c_- F_old <= F_mid <= c_+ F_old` with (B20.25) yields

\[
c_-F_{\rm old}-I(V:F_C\mid Q'C')
\le F_{\rm new}
\le c_+F_{\rm old}+I(V:F_C\mid C').
\tag{B20.26}
\]

If `C` consists of `m` physical qubits and the channel on it is the actual depolarizing increment taking `p_0` to `p_1`, its TOTAL Pauli probability is

\[
u=\frac{p_1-p_0}{\eta_{p_0}},\qquad
\eta_u\eta_{p_0}=\eta_{p_1}.
\tag{B20.27}
\]

Dephasing its canonical fresh Pauli bath gives the fixed product error distribution, so

\[
S(F_C)\le m h_4(u),\qquad
h_4(u)=h_2(u)+u\log_23.
\]

Every term on the right of (B20.25) is at most `2S(F_C)`. Therefore

\[
\boxed{|F_{\rm new}-F_{\rm mid}|\le2m h_4(u).}
\tag{B20.28}
\]

The bath-information version (B20.26) is stronger because it can preserve cancellations or conditional budget credits. The scalar estimate (B20.28) alone is too expensive if applied independently to each of `n` conditional responses: with `m~n` and `p_1-p_0~1/n`, it can cost `O(n log n)` after summation. A new argument must count the fresh-bath information with an actual chain rule or optimization deficit, rather than repeatedly charging the same bath to many sites.

### A sharper additive comparison inside a positive-noise interval

C's independently derived actual conditional-modular estimate improves the scalar continuity cost away from the noiseless endpoint. We checked that proof directly. If a physical qubit `D` has actual noise probability `u>0`, then with any untouched quantum memory `W`,

\[
\left|\frac d{du}S(D\mid W)\right|\le\log_2(3/u).
\tag{B20.28a}
\]

Indeed `rho_DW >=(2u/3) I_D tensor rho_W` by the physical replacement component, while pinching gives `rho_DW <=2 I_D tensor rho_W`. Operator monotonicity of the logarithm then places `log_2 rho_DW-I_D tensor log_2 rho_W` between `log_2(2u/3) I` and `I`. Its spectral oscillation is at most `log_2(3/u)`. The physical derivative is a difference of two channel outputs, with half trace norm at most one and zero trace. Entropy differentiation and the Jordan decomposition prove (B20.28a).

For a change in one of the conditioning qubits `D`, use

\[
I(V:Q\mid C_0D)
=I(V:QD\mid C_0)-I(V:D\mid C_0).
\]

Upon differentiating the right side, four conditional entropies of the small system `D` appear; all their conditioning systems are fixed while `D` changes. Hence, if `m` conditioning qubits change noise from `p_0` to `p_1` inside `[r,3/4)`,

\[
\boxed{|F_{\rm new}-F_{\rm mid}|
\le4m|p_1-p_0|\log_2(3/r).}
\tag{B20.28b}
\]

This is uniform in all other quantum dimensions. It improves the scalar bound at positive noise but remains additive, as the interior-zero witness requires. Independent per-site use across `n` conditionals can still multiply it by another `n`; that uncontrolled repeated charge is not removed by improving continuity constants.

### One common conditioning bath is charged only once along a complete chain

The previous warning concerns independently charged local responses. There is an important exact cancellation whenever a whole chain shares ONE state and ONE external conditioning channel. It was proposed by root and independently derived here and checked by D.

**Theorem B20.2 (common-bath chain cancellation).** Let `rho_(V Q_1...Q_m C)` be any state. Keep `V,Q_1,...,Q_m` fixed and apply one channel `C -> C'` with an actual Stinespring environment `F`. All old conditional informations are identified with their isometric versions on `C'F`. Write `Q_<j=Q_1...Q_(j-1)` and define

\[
\Gamma_j=I(V:Q_j\mid Q_{<j}C')-I(V:Q_j\mid Q_{<j}C).
\]

Then the same-dilation chain rule gives, for EVERY `j`,

\[
\Gamma_j=I(V:F\mid C'Q_{<j})-I(V:F\mid C'Q_{\le j}),
\]

and consequently

\[
\boxed{
\sum_{j=1}^m\Gamma_j
=I(V:F\mid C')-I(V:F\mid C'Q^m),
\qquad
\left|\sum_j\Gamma_j\right|\le2S(F).
}
\tag{B20.28c}
\]

**Proof.** Isometric invariance identifies the second term defining `Gamma_j` with `I(V:Q_j|Q_<j C'F)`. Expand `I(V:Q_jF|Q_<j C')` in two orders to obtain the difference of the two bath CMIs. Summing telescopes. Each remaining endpoint CMI is in `[0,2S(F)]`, so their difference has absolute value at most `2S(F)`. QED.

If `C` is an actual block of `k` physical qubits whose noise changes from `p_0` to `p_1`, one may use either

\[
\left|\sum_j\Gamma_j\right|\le2k h_4((p_1-p_0)/\eta_{p_0})
\]

or, inside a positive-noise interval `[r,3/4)`, the sharper bound

\[
\boxed{\left|\sum_j\Gamma_j\right|
\le4k|p_1-p_0|\log_2(3/r).}
\tag{B20.28d}
\]

For the latter, first sum `Gamma_j` into the whole-block CMI difference `I(V:Q^m|C')-I(V:Q^m|C)`, and then apply the four-small-conditional-entropies proof of (B20.28b) to each changed qubit of `C`. The dimension of `Q^m` is irrelevant. There is NO additional factor `m`.

This closes that particular technical accumulation cost. It does not cover independently reoptimized states at different lengths, different histories with incompatible center choices, or a collection in which every `Gamma_j` was defined in a different state. Per-history use is legitimate if each history keeps its own common dilation and all histories are averaged with their true probabilities.

### A buffered reverse comparison for a whole target block

There is a second distinction between a local conditional response and the whole-block CMI. Suppose `Q^m` consists of `m` actual target qubits, while an external quantum `C` stays fixed. All target qubits are changed from `p_0` to `p_1`. Let `c_-` be the lower factor in (B20.11). Then

\[
\boxed{
c_-^m I(V:Q^m_{p_0}\mid C)
\le I(V:Q^m_{p_1}\mid C)
\le I(V:Q^m_{p_0}\mid C).
}
\tag{B20.28e}
\]

**Proof.** Change the `m` target qubits one at a time. At the step for `Q_j`, all other target outputs are held fixed. The chain rule writes the whole CMI as `A+q_j`, where `A=I(V:Q_-j|C)>=0` is unchanged and `q_j=I(V:Q_j|C Q_-j)` obeys (B20.11). Thus `A+q_j_after >=A+c_- q_j_before >=c_-(A+q_j_before)`. Iterate the lower bound. The upper bound is ordinary DPI on the whole target block. Multiplying the STRICT one-site upper factor would be invalid because it would incorrectly contract the unchanged term `A`. QED.

For `p_0,p_1 in[r,p_+]`, with `eta_min=1-4p_+/3>0`,

\[
-\ln c_-\le(p_1-p_0)\left[\frac8{3\eta_{\min}}+\frac1r\right].
\]

Hence a buffer `p_1-p_0=kappa/m` has a block lower factor at least `exp[-kappa(8/(3eta_min)+1/r)]`, independently of `m`. The upper comparison remains `1` rather than a fixed strict contraction. This is a same-input noise-transport result, not a capacity or gain-tail theorem.

### Actual two-block application with compatible hybrid noise levels

Let `R` be the full purifier of any legal `A_n tensor A_n` input, and choose one common physical dilation of the two noise increments. First increase the noise on block1, keeping `B_2(p_0)` fixed. This is the target-block situation (B20.28e). Then increase the noise on block2, holding `B_1(p_1)` fixed. This is the common-conditioning situation (B20.28c). The hybrid states are actual physical output states, and

\[
\boxed{
\begin{aligned}
I(R:B_1(p_1)\mid B_2(p_1))
&\ge c_-^n I(R:B_1(p_0)\mid B_2(p_0))+\Gamma,\\
I(R:B_1(p_1)\mid B_2(p_1))
&\le I(R:B_1(p_0)\mid B_2(p_0))+\Gamma,
\end{aligned}}
\]

\[
\Gamma=I(R:F_2\mid B_2(p_1))
-I(R:F_2\mid B_1(p_1)B_2(p_1)),
\quad |\Gamma|\le4n(p_1-p_0)\log_2(3/p_0).
\tag{B20.28f}
\]

The score/whole-block information can also be transported directly by C's interior modular bound, giving an `O(n delta)` additive cost. At `delta=kappa/n`, the common-conditioning scalar cost in (B20.28f) is `O(1)`, and its rate cost is `O(1/n)`. A compatible dyadic use therefore has an explicit summable technical cost. The physical comparison between JOINT optimizing inputs and EXTERNALLY reoptimized local inputs is not supplied by (B20.28f). In particular, no buffered inequality for `b_n` is deduced merely from this transport theorem.

These chain identities are elementary consequences of the same true-dilation bookkeeping already used in Round16's two-direction response. The newly explicit content here is the once-only bath budget for a common conditional chain, its combination with the complete buffered local comparison, and its precise separation from the still-open external-optimizer comparison. They are not counted as a new fundamental entropy inequality.

## B20.8. A physical monotonicity for the raw correlation advantage

For a fixed legal two-block input and two noise levels `p_0<p_1`, choose actual Stinespring dilations coherently by retaining the old baths `E_1,E_2` and the fresh increment baths `F_1,F_2`. Receiver postprocessing sends `B_i` to `B_i'`; the new whole bath is `E_iF_i`. Define the fixed-input correlation contribution

\[
\Xi_p=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2).
\]

Local DPI for the receiver and monotonicity under enlarging each bath imply (also as a direct corollary of Round16's two-direction identities)

\[
\boxed{
\Xi_{p_1}-\Xi_{p_0}
=2\big[I(B_1:B_2)-I(B_1':B_2')\big]
+2\big[I(E_1F_1:E_2F_2)-I(E_1:E_2)\big]\ge0.
}
\tag{B20.29}
\]

The nonnegative increments have exact CMI decompositions. For example, by the physical isometry `B_i -> B_i' F_i`,

\[
\begin{aligned}
I(B_1:B_2)-I(B_1':B_2')
&=I(F_1:B_2'F_2\mid B_1')+I(B_1':F_2\mid B_2'),\\
I(E_1F_1:E_2F_2)-I(E_1:E_2)
&=I(F_1:E_2\mid E_1)+I(E_1F_1:F_2\mid E_2).
\end{aligned}
\tag{B20.30}
\]

This holds in particular on the complete physical singlet domain with the whole true environment; it is not a statement about a classical error count. Noise increases the RAW cross-block entropy contribution. The optimized net gain remains

\[
G_n(p)=\max_\tau\{\Xi_p(\tau)-\delta_{n,p}(\tau_1)-\delta_{n,p}(\tau_2)\}.
\]

Thus (B20.29) does not make `G_n` monotone: the lawful local deficits and their optimizing centers also change. An effective tail would require a comparison paying those deficits or a common multiscale budget. (B20.29) clarifies why requiring raw cross-block correlations themselves to disappear is not the correct mechanism.

## B20.9. What remains open

The new common-measure constraints rigorously control a local noisy response with an arbitrary FIXED quantum conditioning system. The exact interior-zero witness proves that they cannot be multiplied or subtracted as though all the conditioning systems stayed fixed. The true-bath identity (B20.25) is the lawful repair, but no sublinear scale budget for its signed accumulation relative to independently optimized local inputs has been proved.

In particular, neither the effective actual `G_n` tail nor a new certified capacity interval is established by this branch. The physical target remains a deficit-paid bound for joint versus external-local credit, not another representation of the same unknown maximization.
