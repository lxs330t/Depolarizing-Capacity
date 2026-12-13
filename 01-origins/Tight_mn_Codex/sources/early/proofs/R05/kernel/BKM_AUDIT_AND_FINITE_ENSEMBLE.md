# Independent BKM certificate audit and a finite ensemble consequence

The codes agent's strict certificate is in
research_round5/codes/certify_complete_bkm_counterexample.py. It is
independent of our exact measured-$\chi^2$ obstruction and rules out the
weaker complete BKM / relative-entropy / less-noisy comparison.

## Independent audit

We independently constructed all Kraus operators at 60 decimal digits using
mpmath, with analytic square roots of each effect, without importing the
codes agent's channel tensors or eigenvalue routine. For the exact rational
state and direction

\[
 \sigma={973\over1000}
 \left[{27\over100}\Phi_-+{73\over100}|+Y,-Y\rangle\langle+Y,-Y|\right]
       +{27\over4000}I_4,
\]

\[
 H={315IY-415YI+694YY-351XX+351ZZ\over2000},
\]

the direct high-precision calculation gives

\[
 q^{\rm BKM}_{(\operatorname{id}_R\otimes K_4^c)(\sigma)}
                  ((\operatorname{id}_R\otimes K_4^c)(H))
 -
 q^{\rm BKM}_{(\operatorname{id}_R\otimes K_4)(\sigma)}
                  ((\operatorname{id}_R\otimes K_4)(H))
 =
 -0.021631180150957935770533477600656271891886600322120719950788505.
\]

This numerical check is not used as an interval sign proof. It is contained
strictly within the codes agent's independently certified interval.

The rigorous certificate's error formula was checked directly. For
$A,\widetilde A\succeq\mu I$ and $\|A-\widetilde A\|_{\rm op}\le\delta$,
the resolvent identity and Hilbert--Schmidt Cauchy--Schwarz give

\[
 |q_A^{\rm BKM}(Z)-q_{\widetilde A}^{\rm BKM}(Z)|
 \le {\delta\|Z\|_F^2\over\ln2\,\mu^2}.
                                                               \tag{1}
\]

Indeed the two resolvent-difference terms are bounded in absolute value by
$2\delta\|Z\|_F^2/(\mu+t)^3$ inside the integral, and
$\int_0^\infty2(\mu+t)^{-3}dt=\mu^{-2}$.
The certificate uses $\mu=\lambda_{\min}D-\delta$, where the exact
rational Cayley transform is unitary and $\widetilde A=UDU^\dagger$.
It encloses every matrix entry, divided difference, residual norm, and
logarithm outward. Approximate eigenvectors propose $U,D$ only.

The trine reduction is exact. Both $\sigma$ and $H$ commute with
$Y_R\otimes I-I\otimes Y_A$. Simultaneous opposite rotations on $R,A$
therefore rotate each trine effect to the chosen $-Z$ effect without
changing either relevant BKM form. Three copies of that one effect give
the full trine contribution. This also removes $\sqrt3$ from the strict
certificate.

## An explicit finite ensemble, rather than only a tangent statement

The exact input eigenvalues are

\[
 \left\{{71704\over100000},{26946\over100000},
                 {27\over4000},{27\over4000}\right\},
\]

and $\|H\|_F^2=999488/10^6<1$. Choose

\[
 \varepsilon=10^{-14},\qquad \sigma_\pm=\sigma\pm\varepsilon H.
                                                               \tag{2}
\]

Both are rational matrices over $\mathbb Q(i)$, have trace one, and are
strictly positive: $\|H\|_{\rm op}<1$ whereas
$\lambda_{\min}\sigma=27/4000$.

The spectral residual certificates give a common lower bound
$1/20000$ for all six conditional branch output matrices in the
calculation. Each Pauli or constant branch map is CPTP; its tangent
$Z$ has $\|Z\|_1\le\|H\|_1<2$. For the representative trine contribution,
use the normalized filter $3F=I-sZ_A$. Its filter norm squared is
$1+s<2$. Consequently the filtered tangent and its receiver partial
trace obey $\|Z\|_1\le(1+s)\|H\|_1<4$.
This yields the common conservative bounds

\[
 \|Z\|_{\rm op}\le\|Z\|_1<4,\qquad \|Z\|_F^2<16.
\]

Using (1) along the line segment (2), and summing the two output sides,
the change of their BKM difference is bounded by

\[
 {128\varepsilon\over
     \ln2\,(1/20000-4\varepsilon)^2}<10^{-3}.                 \tag{3}
\]

For the one-effect trine restriction, the matrices and tangents under
$3F$ are three times the one-effect matrices. Its BKM form is therefore
also three times the one-effect form, matching the threefold sum in the
original calculation. Its minimum eigenvalue is at least three times
the certificate's one-effect lower bound, so the weaker common lower
bound $1/20000$ remains valid.

The strict base-point interval is below $-0.02163$. Equation (3) therefore
keeps the environment-minus-receiver BKM difference below $-0.02$
throughout the segment.

For a channel $\Phi$, write $\chi_\Phi$ for the Holevo information of the
equiprobable ensemble $\{\sigma_+,\sigma_-\}$. Twice integrating
$S''(\Phi(\sigma+tH))=-q^{\rm BKM}_{\Phi(\sigma+tH)}(\Phi(H))$ gives

\[
 \chi_\Phi={\varepsilon^2\over2}
 \int_{-1}^1(1-|t|)
 q^{\rm BKM}_{\Phi(\sigma+t\varepsilon H)}(\Phi(H))\,dt.
                                                               \tag{4}
\]

The weight integrates to one. Consequently the receiver has a strictly
larger Holevo information, including the reference:

\[
 I(U:RB)-I(U:RE)\ge0.01\varepsilon^2=10^{-30}>0.               \tag{5}
\]

This is a concrete complete-less-noisy counterensemble. It does not give
unassisted private information for $K_4$: the reference is an additional
system, and $RB$ and $RE$ are not complementary outputs of a channel
acting on the entire $RA$ input. It therefore does not imply positive
unassisted capacity, and does not contradict the finite-use tilted
plateau.
