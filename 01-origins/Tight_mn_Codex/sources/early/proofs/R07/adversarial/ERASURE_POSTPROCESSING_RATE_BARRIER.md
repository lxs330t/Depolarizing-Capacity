# A quantitative barrier for the actual environment's erasure-copy postprocessing

Date: 2026-10-19. This is a **method barrier**, not an achievable rate for the actual depolarizing channel and not an H counterexample.

## 1. The physical postprocessing being tested

Agent C proves that the actual one-qubit complementary channel admits a fixed CPTP postprocessing
\[
\mathcal N^c\longrightarrow\mathcal Y,
\qquad
\mathcal Y(\rho)=\eta\operatorname{Tr}(\rho)|\perp\rangle\langle\perp|
\oplus\beta\rho,
\quad\beta=4/15,\quad\eta=11/15.
\]
Thus Y contains a flagged perfect input copy with probability \(\beta\). The channel \(\mathcal Y\) is the complement of the physical quantum erasure receiver channel \(\mathcal E_\beta\), which erases with probability \(\beta\). For a code with purification R,
\[
I(R:E_{\rm actual})\ge I(R:Y^L).
\]
The question addressed here is whether a converse based only on \(I(R:Y^L)\) could suffice at a tight rate near the inherited actual upper bound.

## 2. An exact four-site singlet reduction for the erasure receiver

The complete four-site singlet code \(V_4:\mathbb C^2\to M_{4,0}\) corrects erasure of any one known physical site. A direct proof is
\[
V_4^\dagger O_iV_4=\frac{\operatorname{Tr}O_i}{2}I,
\]
so the erased one-site channel is constant coefficientwise, with every logical reference retained. Knill–Laflamme then yields an exact recovery from its three-site complement. Equivalently, one may build that recovery from the Schmidt decomposition of the encoding against site i.

Use this encoding inside four independent copies of \(\mathcal E_\beta\). Its receiver knows every erasure position. If zero or one position is erased, recover the logical qubit exactly. If two or more are erased, deliberately discard the whole block and output one common erasure symbol. This deterministic receiver postprocessing produces **exactly** a logical erasure channel of erasure probability
\[
\begin{aligned}
p&=1-(1-\beta)^4-4\beta(1-\beta)^3\\
 &=1-\eta^4-4\beta\eta^3
 =\frac{544}{1875}<\frac12.
\end{aligned}
\]
The success/failure flag probabilities are independent of the logical input. The receiver is free to forget the detailed physical pattern, so no extra flag resource is assumed.

## 3. A positive-rate complete-singlet code family hides from Y

The unassisted quantum capacity of a qubit erasure channel of erasure probability p is \(1-2p\) for \(p<1/2\). A primary reference is Bennett–DiVincenzo–Smolin, *Capacities of Quantum Erasure Channels*, quant-ph/9701015, Eq. (2): https://arxiv.org/pdf/quant-ph/9701015 . Its random stabilizer erasure coding argument provides isometric subspace encoders, which are sufficient here.

Consequently for each fixed
\[
0<r<\frac{1-2p}{4}=\boxed{\frac{787}{7500}}
=0.1049333333\ldots,
\]
there are outer subspace codes encoding \(k_m\) logical qubits into m inner logical qubits with \(k_m/(4m)\to r\) and vanishing entanglement-transmission error over the logical erasure channel. Concatenate the outer encoder with \(V_4^{\otimes m}\). Its physical code lies in
\[
\mathcal C_m\subseteq(M_{4,0})^{\otimes m}\subseteq M_{4m,0},
\quad\dim\mathcal C_m=2^{k_m}.
\]
Thus these are legal exponentially high-rank complete-singlet code projectors.

To make the environmental statement explicit, let the decoded entanglement output have half trace distance \(\epsilon_m\to0\) from \(\Phi_{2^{k_m}}\). Winter continuity with finite reference dimension \(2^{k_m}\) gives
\[
I(R:B_{\rm decoded})\ge2k_m-2\epsilon_m k_m
-(1+\epsilon_m)h_2\!\left(\frac{\epsilon_m}{1+\epsilon_m}\right).
\]
Data processing implies the same lower bound for the original erasure receiver. Purity of its Stinespring state then yields
\[
\begin{aligned}
I(R:Y^{4m})
&=2k_m-I(R:B_{\rm receiver})\\
&\le2\epsilon_m k_m
 +(1+\epsilon_m)h_2\!\left(\frac{\epsilon_m}{1+\epsilon_m}\right)
=o(m).
\end{aligned}
\]
The error \(\epsilon_m\) here is trace distance; vanishing entanglement infidelity implies it by Fuchs–van de Graaf. No dimension-free implication from fidelity to unnormalized leakage is asserted: only \(I(R:Y)/L\to0\) is needed and proved.

## 4. Exact consequence and limitation

For every \(r_0<787/7500\), choose \(r\in(r_0,787/7500)\). The displayed code family has
\[
S(\pi_{\mathcal C_m})=rL+o(L),\qquad I(R:Y^L)=o(L),
\quad L=4m.
\]
Therefore a proposed all-code lower bound of the form
\[
I(R:Y^L)\ge\tfrac12\bigl[S(\pi_{\mathcal C_m})-r_0L-o(L)\bigr]
\]
is false. The same is true for any putative converse that replaces the actual leakage by this postprocessed leakage and requires it to supply that lower bound.

This does **not** mean that no useful upper bound can ever be derived from Y, nor that the actual channel has rate \(787/7500\). It means that this particular environment reduction, on its own, admits legal complete-singlet code families at rates above that value's strict lower approximations. A tighter actual-channel converse must quantitatively retain the information discarded in \(E\to Y\), or impose an additional actual-channel constraint not already present in the erasure problem.

If one additionally invokes the inherited actual upper bound \(R_*<0.09719\) and its singlet normal form, the same family shows that the information discarded by the global postprocessing is extensive for any chosen \(r\in(0.09719,787/7500)\). Indeed
\[
\delta_{\rm actual}\ge\tfrac12[k_m-a_L],\qquad a_L/L\to R_*,
\]
so
\[
\liminf_m\frac{\delta_{\rm actual}-I(R:Y^L)}L
\ge\frac{r-R_*}{2}>\frac{r-0.09719}{2}>0.
\]
That conditional comparison uses the old actual upper bound; it is not a new capacity endpoint or a new proof of that bound.
