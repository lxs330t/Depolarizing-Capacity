# Quadratic dephasing domination: the final 59-use plateau

This note strengthens the 25-use conditional-measurement baseline.
All information quantities are in bits. The operator derivative
argument uses natural logarithms without changing any coefficient.
Frenkel's higher-derivative formula (Theorem 7 of arXiv:2208.12194v4)
is used exactly as in `CONDITIONAL_QUADRATIC_DOMINATION.md`.
No physical degrading map is claimed for the information order below.

## 1. A dephasing channel has a quadratic information upper channel

For a Hermitian unitary \(Z\), put

\[
 \Delta_t(\rho)={1+t\over2}\rho+{1-t\over2}Z\rho Z,
 \qquad-1\le t\le1.
\]

Let \(G(t)=I_{\rm nat}(R:B_t|M)\), where
\(B_t=\Delta_t(A)\), for any input \(\rho_{RMA}\).
The joint output is affine in \(t\). Its fourth derivative is

\[
 G''''(t)=F_4(\omega_{RMB}(t),\dot\omega_{RMB})
                  -F_4(\omega_{MB}(t),\dot\omega_{MB})\ge0.   \tag{1}
\]

The inequality follows from monotonicity of the fourth derivative of
\(\operatorname{Tr}A\ln A\) under partial trace, itself a consequence
of Frenkel's even-derivative formula with a positive integral kernel.
The interior joint support is fixed: the span of the supports of
\(\rho_{RMA}\) and \((I_{RM}\otimes Z)\rho_{RMA}(I_{RM}\otimes Z)\).
Both mixture weights are positive when \(|t|<1\), so the derivative
calculation is valid there; endpoints follow by entropy continuity.

The identity \(\Delta_{-t}=\mathcal Z\circ\Delta_t\), where
\(\mathcal Z(X)=ZXZ\), gives \(G(-t)=G(t)\), hence \(G'(0)=0\).
Apply the integral-remainder argument to \(G(t)-G(0)\).
The function \([G(t)-G(0)]/t^2\) is convex, with equal endpoint values.
Therefore,

\[
 \boxed{I(R:\Delta_t(A)|M)
 \le t^2 I(R:A|M)+(1-t^2)I(R:\Delta_0(A)|M).}                 \tag{2}
\]

For a qubit, \(\Delta_0\) is projective dephasing, whose output is
equivalently its recorded eigenbasis outcome. Thus \(\Delta_t\) is
dominated in complete conditional information by the independently
flagged channel

\[
 t^2\,\mathrm{id}\ \oplus\ (1-t^2)\Delta_0.                  \tag{3}
\]

This comparison persists inside arbitrary product channels: condition
on all other receiver outputs, apply (2), and telescope. It is an
information-order statement rather than a physical simulation.

## 2. Exact Pauli mixture at one common dephasing strength

The Pauli weights of \(L_0\) are
\((w_I,w_x,w_y,w_z)=(21029,580,96,580)/22285\). Set

\[
 t=2w_I-1={19773\over22285},\qquad
 (r_x,r_y,r_z)={(580,96,580)\over1256}.
\]

For the three axes, let
\(\Delta_t^j=(1+t)\mathrm{id}/2+(1-t)\mathcal\sigma_j/2\).
Then exactly

\[
 \boxed{L_0=\sum_{j=x,y,z}r_j\Delta_t^j.}                    \tag{4}
\]

Indeed, \((1+t)/2=21029/22285\) and
\((1-t)/2=1256/22285\); multiplication by \(r_j\) gives each Pauli
error weight. Reveal the input-independent axis choice, apply (2),
and retain its projective outcome in the classical branch. The result
has identity weight \(t^2\) and rank-one classical weight \(1-t^2\).
The identical identity branches can be merged: their selector remains
independent of the input conditionally on that flag.

## 3. The final entropic Q/C/E weights

Combine (4) with the trine comparison

\[
 M_s\preceq_{\rm CMI}
 {s^2(1+s)\over2}M_1\oplus {s^2(1-s)\over2}M_{-1}
                   \oplus(1-s^2)\operatorname{Tr},
 \qquad s={121\over160}.
\]

For \(p_0=22285/50625\), \(p_1=24960/50625\),
\(p_2=3380/50625\), define

\[
 a=p_0t^2,\qquad c=p_0(1-t^2)+p_1s^2,\qquad
 e=p_2+p_1(1-s^2).
\]

The exact weights and bias are

\[
 \boxed{a={4826809\over13928125},\qquad
 c={3390140111\over9025425000},\qquad e={562601\over2025000},
 \qquad \mu=a-e={24810383\over361017000}>0.}                  \tag{5}
\]

The resulting genuine channel \(K_{\rm quad}\) has identity branch
\(a\), rank-one POVM branch \(c\), and constant branch \(e\).
Its classical outcome records a Pauli axis/eigenvalue or a sharp-trine
sign/outcome. The order from \(K_4\) to this channel is informational.

For every joint input and reference, branchwise conditional comparisons
and the hybrid argument give
\(I(R:B_{K_4^{\otimes\ell}})\le
I(R:B_{K_{\rm quad}^{\otimes\ell}})\). Thus, for every density matrix
\(\tau\) on \((\mathbb C^2)^{\otimes\ell}\), of any rank and coherence,

\[
 \boxed{I_c(\tau,K_4^{\otimes\ell})
 \le I_c(\tau,K_{\rm quad}^{\otimes\ell})\le g_\ell S(\tau).} \tag{6}
\]

Here \(g_\ell\) is the sign bias of the independent lazy walk with
step probabilities \((a,c,e)\) for \((1,0,-1)\). The last inequality
is the exact rank-one Q/C/E pairing theorem already proved in
`LAZY_WALK_ENTROPY_BOUND.md`; only its probabilities change.

The recurrence
\(g_{n+1}-g_n=(a-e)\Pr(\sum_{j=1}^n Z_j=0)\ge0\)
and exact rational arithmetic give

\[
 g_{59}\approx0.49640638956980354<\tfrac12,\qquad
 g_{60}\approx0.5000095884925678>\tfrac12.                   \tag{7}
\]

The rational certificate also proves the clean uniform margin
\(1-2g_\ell>1/140\) for all \(1\le\ell\le59\). In particular,

\[
 T_2(\tau,K_4^{\otimes\ell})\le-S(\tau)/140
          \qquad(1\le\ell\le59).
\]

Consequently,

\[
 \boxed{\max_\tau[2I_c(\tau,K_4^{\otimes\ell})-S(\tau)]=0
                     \quad(1\le\ell\le59).}                \tag{8}
\]

For each stated use number, every mixed input has strictly negative
tilted value. Pure inputs give value zero and are exactly the
maximizers. This closes the approved two-use target \(B_4=0\) over its
entire logical input space, and extends it to the product-of-four-
qubit-singlets subspace up to \(236\) physical qubits.

Neither 59 nor 60 is claimed as the actual onset of positive tilted
information. The 60-use failure concerns only this scalar sufficient
upper bound. A stronger proof must retain part of the nonnegative
pairing or information-order loss.

## 4. Capacity of the upper channel and the exact scope

As \(a>e\), \(K_{\rm quad}\) is degradable: route a fraction \(e/a\)
of its identity output to the complement's quantum branch, copy the
classical outcome, and fill the remaining constant branch.
Its one-use coherent information is \((a-e)S(\rho)\), and degradability
makes its maximum additive. Therefore,

\[
 \boxed{Q(K_4)\le Q(K_{\rm quad})={24810383\over361017000}
                        \approx0.06872358642390801.}         \tag{9}
\]

The corresponding product-subspace upper rate per physical qubit is
\(24810383/1444068000\). This is not an upper bound on the unrestricted
capacity of \(\mathcal D_{1/5}\), whose complete singlet spaces contain
other fusion sectors and their coherences.

The theorem does not prove \(\max I_c(K_4^{\otimes2})=0\), nor the
all-block optimized correlation hypothesis H.

## 5. The remaining exact loss target

Let \(\mathcal D_\ell\ge0\) be the Q/C/E pairing slack for (5), and put

\[
 \mathcal J_\ell(\tau)=I(R:B_{K_{\rm quad}^{\otimes\ell}})
                           -I(R:B_{K_4^{\otimes\ell}})\ge0.
\]

This is a telescoping sum of physical fine-flag enhancement losses
and nonnegative conditional interpolation deficits, each with its
specified hybrid receiver memory. It is not identified with a single
postprocessing Stinespring CMI. Exactly,

\[
 I_c(\tau,K_4^{\otimes\ell})
       =g_\ell S(\tau)-\mathcal D_\ell(\tau)-\mathcal J_\ell(\tau).
\]

At 60 uses, tilted-zero is equivalent to

\[
 \mathcal D_{60}(\tau)+\mathcal J_{60}(\tau)
     \ge(g_{60}-1/2)S(\tau)
     \approx0.0000095884925678\,S(\tau).
\]

The small coefficient does not remove the need for a full-input proof.
This inequality is not established here.

## Reproduction

Run `python research_round5/entropy/certify_dephasing_plateau.py`.
All weight identities, walk recurrences, threshold comparisons, and
capacity constants use Python `fractions.Fraction`. No floating-point
number enters an assertion. The JSON certificate retains exact values;
decimals above are for reading only.
