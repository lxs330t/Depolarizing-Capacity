# Conditional quadratic domination and its tensor-stable Q/C/E consequence

All information quantities are in bits. Status update: this note proves the conditional-measurement 25-use
baseline. `DEPHASING_QUADRATIC_59.md` further improves the Pauli branch
and gives the final 59-use plateau and smaller restricted capacity
upper bound. All conditional-information statements here remain valid.

This note strengthens the
unconditioned theorem in `GLOBAL_QUADRATIC_MEMORY_FILTERING.md` by
using a primary literature result about higher entropy derivatives.
It provides an information order; it does **not** assert a physical
postprocessing simulation of the unsharp POVM with the new weights.

## 1. The higher-derivative input from the literature

P. E. Frenkel, *Integral formula for quantum relative entropy implies
data processing inequality*, Quantum **7**, 1102 (2023),
arXiv:2208.12194v4, Theorem 7, proves that for positive \(A\), Hermitian
\(D\) supported on \(\operatorname{supp}A\), and even \(m\ge2\),

\[
 {1\over m!}{d^m\over dt^m}
 \operatorname{Tr}[(A+tD)\ln(A+tD)]\big|_{t=0}
 =\int_{-\infty}^{\infty}
      {\operatorname{Tr}(A+uD)_-\over |u|u^m}\,du.            \tag{1}
\]

Here \(X_-\) is the negative part of the Hermitian matrix \(X\).
For even \(m\), the integration weight is nonnegative. If \(\Phi\) is
positive and trace preserving, then
\(\operatorname{Tr}(\Phi X)_-\le\operatorname{Tr}X_-\): write
\(X=X_+-X_-\), use positivity, and the variational formula for the
negative part. Consequently (1), with \(m=4\), gives

\[
 F_4(\Phi A,\Phi D)\le F_4(A,D),
 \quad F_4(A,D)=\frac{d^4}{dt^4}
          \operatorname{Tr}[(A+tD)\ln(A+tD)]\big|_0.          \tag{2}
\]

This exact support condition will hold below because the unsharp
reference blocks dominate a positive multiple of their common
reference marginal for every \(|s|<1\).

Primary source: https://arxiv.org/pdf/2208.12194, Theorem 7, pp. 7--8.

## 2. The quadratic inequality holds with quantum conditioning

Let \(F_i(s)=p_i(I+sH_i)\), \(\|H_i\|\le1\),
\(\sum_ip_iH_i=0\), as in the global filtering theorem.
For any state \(\rho_{RMA}\), let \(X_s\) be the outcome of the POVM on
\(A\). Define

\[
 E(s)=I_{\rm nat}(R:X_s|M).
\]

Let \(\omega_i(s)=p_i(\rho_{RM}+sD_i)\) be the unnormalised conditional
state on \(RM\), and \(\nu_i(s)=\operatorname{Tr}_R\omega_i(s)\).
Both are affine in \(s\), and \(\sum_ip_iD_i=0\). Put

\[
 f_{R|M}(A)=\operatorname{Tr}A\ln A
                    -\operatorname{Tr}(\operatorname{Tr}_R A)
                                \ln(\operatorname{Tr}_R A).
\]

The trace normalisations in conditional entropy cancel, so exactly

\[
 E(s)=\sum_i f_{R|M}(\omega_i(s))-f_{R|M}(\rho_{RM}).         \tag{3}
\]

Restriction to the fixed supports of \(\rho_{RM}\) and \(\rho_M\)
removes singularities for \(|s|<1\). By (2), applied to the partial
trace,

\[
 \frac{d^4}{ds^4}f_{R|M}(\omega_i(s))\ge0,
 \qquad E''''(s)\ge0.                                       \tag{4}
\]

At \(s=0\), all outcomes are independent of \(RM\), so \(E(0)=0\).
Differentiating (3), the terms containing \(D_i\) sum to zero on both
\(RM\) and \(M\), giving \(E'(0)=0\). Therefore

\[
 q(s):={E(s)\over s^2}
       =\int_0^1(1-v)E''(vs)dv,
 \qquad q''(s)=\int_0^1v^2(1-v)E''''(vs)dv\ge0.              \tag{5}
\]

Extend continuously at zero and at the two physical endpoint POVMs.
Convex interpolation proves the exact conditional theorem

\[
\boxed{
 I(R:X_s|M)\le {s^2\over2}
 [(1+s)I(R:X_1|M)+(1-s)I(R:X_{-1}|M)]
 \le s^2 I(R:A|M).}                                        \tag{6}
\]

The final inequality is conditional data processing for either
endpoint measurement. No Markov, product, or separability condition on
\(\rho_{RMA}\) is imposed.

The unconditioned proof remains useful as a self-contained derivation
of the optimal \(S(R)\) filtering coefficient; the conditional upgrade
(6) additionally uses Frenkel's monotonicity formula. It is not
obtained by subtracting two separate upper bounds.

## 3. An explicitly defined information order

Let \(M_s\) denote the measurement channel with effects \(F_i(s)\).
Define \(J_s\) as the input-independently flagged channel

\[
 J_s(\rho)=
 {s^2(1+s)\over2}M_1(\rho)
 \ \oplus\ {s^2(1-s)\over2}M_{-1}(\rho)
 \ \oplus\ (1-s^2)\operatorname{Tr}(\rho).                  \tag{7}
\]

Every branch is trace preserving before its stated coefficient. Since
its branch flag is independent of the input, (6) says precisely that

\[
 I(R:M_s(A)|M)\le I(R:J_s(A)|M)                              \tag{8}
\]

for every \(\rho_{RMA}\). This is complete conditional-information
domination. It need not arise from a physical degrading channel.

This order is stable under replacing one factor inside any product
channel. Indeed, if another channel \(T\) has output \(B_2\), compare
\(M_s\otimes T\) and \(J_s\otimes T\) on the same arbitrary input.
Their \(RB_2\) marginals agree. Using the chain rule,

\[
 I(R:B_1B_2)=I(R:B_2)+I(R:B_1|B_2),
\]

and applying (8) with \(B_2\) as quantum memory gives the desired
comparison. Replacing the factors successively proves the same order
for every tensor power and every entangled input. This is a hybrid
proof using the full conditional statement, rather than an imported
unrestricted tensorization claim about ordinary SDPI constants.

## 4. Refined entropic Q/C/E channel for the genuine \(K_4\)

For the trine of \(K_4\), \(p_i=1/3\) and
\(H_i=\mathbf n_i\cdot\boldsymbol\sigma\). Both \(M_1\) and \(M_{-1}\)
are rank-one POVMs. Decompose its Pauli branch exactly as

\[
 22285L_0=19965\,\mathrm{id}+968\Delta_x+968\Delta_z+384\mathcal R.
\]

Revealing the Pauli mixture and rank-one measurement outcomes is a
physical enhancement, as proved in the earlier Q/C/E note. For its
unsharp trine branch, replace \(M_s\) by \(J_s\) using (8), rather than
using the physical mixture \(sM_1+(1-s)U\). The resulting channel has
only quantum, rank-one classical, and erasure branches, with

\[
 \boxed{
 a={798600\over2025000}={19965\over50625},\qquad
 c={648439\over2025000},\qquad
 e={577961\over2025000},\qquad
 \mu=a-e={220639\over2025000}.}                              \tag{9}
\]

The classical weight is
\([1936+24960s^2]/50625\), and the erasure weight is
\([384+3380+24960(1-s^2)]/50625\). The classical channel contains the
\(x\)- and \(z\)-projectors and both sharp trines, with their mixture
choices included in the outcome label. It is a rank-one POVM and hence
self-complementary. The three branch probabilities are independent of
the input.

Write this entropic upper-bound channel as \(K_{\rm ent}\). By the
physical enhancement, (8), and the hybrid argument, for every
\(\ell\), every quantum reference, and every input,

\[
 I(R:B_{K_4^{\otimes\ell}})
 \le I(R:B_{K_{\rm ent}^{\otimes\ell}}).
\]

For a purification of \(\tau\), subtracting the same \(S(R)\) gives

\[
 \boxed{I_c(\tau,K_4^{\otimes\ell})
              \le I_c(\tau,K_{\rm ent}^{\otimes\ell}).}       \tag{10}
\]

Equation (10) holds for arbitrary input ranks and coherences. It does
not identify the environments of the two channels.

The rank-one Q/C/E pairing theorem therefore applies with the new
weights (9): if \(Z_i\) has probabilities \((a,c,e)\) for \((1,0,-1)\),
and \(g_\ell=\Pr(\sum_iZ_i>0)-\Pr(\sum_iZ_i<0)\), then

\[
 \boxed{I_c(\tau,K_4^{\otimes\ell})\le g_\ell S(\tau).}       \tag{11}
\]

The exact rational walk gives

\[
 g_{25}\approx0.4925454433137605<\tfrac12,
 \qquad g_{26}\approx0.500954721281467>\tfrac12.
\]

The identity \(g_{n+1}-g_n=(a-e)\Pr(\sum_{i=1}^nZ_i=0)\ge0\)
shows \(g_\ell\le g_{25}<1/2\) for every \(1\le\ell\le25\).
Hence

\[
 \boxed{\max_\tau[2I_c(\tau,K_4^{\otimes\ell})-S(\tau)]=0
                 \quad(1\le\ell\le25).}                    \tag{12}
\]

Every mixed input has strictly negative tilted value, and the
maximizers are exactly pure inputs. The new endpoint is an analytic
all-input theorem, with exact-rational arithmetic verifying its scalar
threshold. The failure at 26 is only a limit of this sufficient upper
bound, not a positive tilted witness.

Since \(a>e\), the entropic upper-bound channel is degradable, and its
quantum capacity is \(a-e\) per logical use. Equation (10) for all
\(\ell\) consequently gives the restricted-strategy bound

\[
 \boxed{Q(K_4)\le{220639\over2025000}\approx0.1089575308642,}
 \qquad {Q(K_4)\over4}\le{220639\over8100000}.                \tag{13}
\]

This remains an upper bound on the product-of-four-qubit-singlets
strategy. It is not an upper bound on \(Q(\mathcal D_{1/5})\), because
that physical channel permits the other complete singlet fusion
sectors as well.

## 5. What changes in the exact-loss formulation

The earlier physical Q/C/E extension still has the exact loss
\(I(R:Z|B)\) from its postprocessing Stinespring isometry. For the
stronger entropic extension, define instead

\[
 \mathcal J_\ell(\tau)=
 I(R:B_{K_{\rm ent}^{\otimes\ell}})
       -I(R:B_{K_4^{\otimes\ell}})\ge0.
\]

For precision, let \(G\) be the physical fine-flag enhancement that
retains the Pauli mixture choices and projective outcomes, leaves its
unsharp-trine branch \(M_s\) intact, and replaces each constant output
by a fixed erasure flag. There is a physical postprocessing
\(K_4=\mathcal P\circ G\). Define hybrid product channels

\[
 N^{(r)}=K_{\rm ent}^{\otimes r}\otimes G^{\otimes(\ell-r)},
 \qquad 0\le r\le\ell.
\]

For the replacement at position \(r\), let \(M_r\) denote all other
receiver outputs of that hybrid. Its marginal is unchanged by the
local replacement. Define on the resulting state of \(RA_rM_r\)

\[
 \delta_r={s^2\over2}[(1+s)I(R:X_1|M_r)
                         +(1-s)I(R:X_{-1}|M_r)]
                       -I(R:X_s|M_r)\ge0.
\]

Because the local fine flag is independent of the input and only its
trine branch changes, the hybrid difference is exactly \(p_1\delta_r\),
where \(p_1=24960/50625\). The physical enhancement loss has a
Stinespring representation \(\mathcal L^{\rm phys}_\ell=I(R:Z|B)\ge0\).
Telescoping the hybrid mutual informations therefore gives the exact
formula

\[
 \boxed{\mathcal J_\ell(\tau)
   =\mathcal L^{\rm phys}_\ell(\tau)+p_1\sum_{r=1}^{\ell}\delta_r.}
\]

Different \(\delta_r\) use the states supplied by their respective
hybrids, as specified above; they are not evaluated on silently
identified receiver memories. Merging input-independent constant
subflags at the end changes no mutual information. Thus the entropic
loss is a sum of one physical postprocessing loss and nonnegative
conditional-interpolation deficits. It need not itself be a single
physical Stinespring conditional mutual information. With \(\mathcal D_\ell\)
the nonnegative pairing slack for the new weights, the identity is

\[
 I_c(\tau,K_4^{\otimes\ell})
       =g_\ell S(\tau)-\mathcal D_\ell(\tau)-\mathcal J_\ell(\tau).
\]

For this intermediate upper channel, the first coefficient failure is
\(\ell=26\): its exact loss target is
\(\mathcal D_{26}+\mathcal J_{26}\ge(g_{26}-1/2)S\), where the
coefficient is approximately \(0.000954721281467\). The final dephasing
improvement proves actual tilted-zero through 59 uses, so this
26-use loss inequality follows indirectly. The first remaining scalar
failure for the final upper channel is 60 uses. Neither finite plateau
closes the all-block optimized multiplicity hypothesis H.
