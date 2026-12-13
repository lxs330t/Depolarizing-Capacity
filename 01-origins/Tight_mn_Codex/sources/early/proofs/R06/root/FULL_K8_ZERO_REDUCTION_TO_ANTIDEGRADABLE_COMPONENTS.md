# A concrete sufficient SDP route to full K8 tilted-zero

This is a proved CONDITIONAL reduction. The required SDP components have
not been constructed, so neither a8=0 nor tilde a8^(2)=0 is claimed.
The strict spin-1 nonconvexity witness already excludes the zero-residue
version of this route.

## 1. Frozen exact full channel

Use the complete input dimension14, not the local four-singlet product.
The full channel has independent spin flags
\[
 K_8=\bigoplus_{j=0}^4p_j\Phi_j,\qquad
 (p_0,\ldots,p_4)=
 \frac{(62922289,150583472,61698520,9104368,456976)}
      {284765625}.
\]
The j=3 map is exactly EB, and j=4 is a constant receiver channel.
No assumption is made that the j=0,1,2 maps are EB, AD, or individually
convex. In fact j=1 is strictly not AD and j=0 has nonconvex T2.

Suppose for j=1,2 there exist CPTP maps M_j,A_j with A_j antidegradable,
\[
 \Phi_j=\theta_j M_j+(1-\theta_j)A_j,\quad0\le\theta_j\le1. \tag{1}
\]
The parameters theta_j measure the quantum residual in this specific
decomposition class, not the channel's capacity.

## 2. Self-complementary enhancement

If A is antidegradable with genuine complement A^c and anti-degrading
map D, the flagged channel C=(A directsum A^c)/2 is self-complementary
up to exchanging its output flags. Its receiver can recover A by using
the identity on the A branch and D on the A^c branch. For an EB map,
refine every effect to rank one and give the receiver the measurement
label; this rank-one measurement is self-complementary and simulates
the EB map by preparing its output state.

On the remaining M_j branch, an identity input channel followed by M_j
simulates it. The entire j=0 branch is likewise simulated by identity.
Consequently K8 is a physical receiver postprocessing of an enhancement
with Q/C/E probabilities
\[
 a=p_0+p_1\theta_1+p_2\theta_2,\qquad
 e=p_4,\qquad c=1-a-e,                                    \tag{2}
\]
where Q transmits the full14-dimensional input, C is self-complementary
(not necessarily classical), and E is constant.

For arbitrary joint input to ell uses, the self-complementary pairing
theorem gives
\[
 I_c(\tau,K_8^{\otimes\ell})\le g_\ell(a,c,e)S(\tau).
\]
The proof retains arbitrary references: for a fixed C-set, swapping
Q/E and the equal C/C^c marginal maps changes the pattern coherent
information to its negative. Every positive pattern is at most S(tau)
by Araki--Lieb. No conditional rank-one purity is required for this
version, unlike the separate Singleton refinement.

In particular \(g_1=a-e\) and
\[
 g_2=(a-e)(1+c)=(a-e)(2-a-e).                             \tag{3}
\]
Thus a sufficient condition for full one- and two-use tilted-zero is
\[
 \boxed{(a-e)(2-a-e)\le1/2.}                              \tag{4}
\]
Since a>=p0>e and a<=1-e, this is equivalently
\[
 p_1\theta_1+p_2\theta_2
 \le 1-\sqrt{(1-e)^2-1/2}-p_0.                          \tag{5}
\]
The condition also implies g1<=1/2 because g2>=g1.

One explicit rational feasible budget (not an achieved decomposition)
is
\[
 \boxed{\theta_1\le1/10,\quad\theta_2\le9/100.}             \tag{6}
\]
Substitution of the exact p_j in (3) gives a strict margin 1-2g2>0,
recorded in the accompanying exact Fraction certificate. If (6) is
proved by actual channel decompositions, both a8 and tilde a8^(2)
would be exactly zero for ALL inputs of dimensions14 and196.

## 3. The exact finite SDP to be certified

Use the unnormalized Choi convention Tr_B J(Phi)=I_A. For each
Phi=Phi_j let t=1-theta and solve
\[
 \begin{array}{ll}
 \text{maximize}&t\\
 \text{subject to}& X_{ABB'}\succeq0,\quad
             S_{BB'}XS_{BB'}^\dagger=X,\\
 &J(\Phi)-\operatorname{Tr}_{B'}X\succeq0,\\
 &\operatorname{Tr}_{BB'}X=tI_A .
 \end{array}                                             \tag{7}
\]
For t>0, the marginal Choi \(J_A=\operatorname{Tr}_{B'}X/t\)
is a CPTP antidegradable map. To prove this, view X/t as the Choi
of a broadcast channel with equal B and B' marginals. A Stinespring
environment of its B marginal includes B' and an ancillary F; tracing
out F reproduces the B' marginal, hence supplies an antidegrading map.
Conversely, any AD map admits such a symmetric broadcast extension
by applying its anti-degrading map to the environment and symmetrizing.
The remaining positive Choi has partial trace (1-t)I, so it defines M.
Thus (7) exactly optimizes (1), without a statewise relaxation.

The raw dimensions of X are14*28^2=10976 and14*20^2=5600. Averaging
X over the common S8 representation on A,B,B' preserves all constraints
and t. Symmetry reduction of this MAP optimization is legitimate; it
does not twirl or restrict the capacity-optimizing input. Multiplicities
in the triple representation must be retained; no multiplicity-free
claim for this SDP is made.

## 4. A strict lower bound prevents assuming theta1=0

The explicit binary mixed-state ensemble in codes/NON_AD_PRIVATE_ACTIVATION.md
has
\[
 \delta_1=\chi(X:\Phi_1(A))-\chi(X:\Phi_1^c(A))
 >0.002285161565472089,
\]
and input Holevo information
\(\chi_A=1-h_2(9/25)=0.0573168107445\ldots\).
Any Q/C enhancement of Phi1 has private information theta1*chi_A,
and private information cannot increase under receiver postprocessing.
Therefore (1) necessarily obeys
\[
 \boxed{\theta_1\ge\delta_1/\chi_A>0.0398.}                \tag{8}
\]
This does not rule out budget (6), but rules out the earlier tempting
claim that all nonzero-spin branches can be treated as AD.

## 5. Scope of a success

A valid primal feasible X with rational/interval PSD and equality
certificates could close the complete K8 finite target through (4).
A dual certificate exceeding that budget would rule out this particular
enhancement proof, not the actual zero theorem or original capacity.
Even exact full K8 two-use zero would supply one finite case of H,
not a uniform G over all b. A positive finite net gain likewise cannot
refute the existence of an unspecified uniform G; an asymptotic
unbounded ratio would be required.
