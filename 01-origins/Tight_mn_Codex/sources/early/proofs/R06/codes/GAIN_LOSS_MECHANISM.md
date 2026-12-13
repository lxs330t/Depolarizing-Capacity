# Concrete gain/loss compensation in the complete fusion kernel

Status: rigorous for ONE specified ensemble. This is not an all-input
compensation theorem and not a proof of H.

Use the exact orthonormal `u,v` and binary mixed ensemble from
`NON_AD_PRIVATE_ACTIVATION.md`. Let `L_j=F_j/p_j` be every normalized complete
K8 spin branch (`j=0,...,4`), and set
\[
 \delta_j=I_c(\rho_{1/2},L_j)
 -\tfrac12I_c(\rho_{9/25},L_j)-\tfrac12I_c(\rho_{16/25},L_j).
\]
The input-independent flags satisfy
\[
 I_c(\rho,K_8)=\sum_jp_jI_c(\rho,L_j),
 \qquad\delta_{\rm phys}=\sum_jp_j\delta_j.                    \tag{1}
\]
The genuine complement has the same spin flags: choose Kraus operators with
orthogonal output ranges for different j. In the complement, all cross-j
matrix entries vanish because those output ranges are orthogonal. Fixed
magnetic-factor entropies cancel between Bob and reference--Bob. Thus (1)
is an exact physical statement, not an independently assigned environment.

The exact input and rational link kernels give the following strict intervals:

| spin j | weighted private-information gap `p_j delta_j` |
|---|---|
| 0 | `[+.006764527522670,+.006764595831585]` |
| 1 | `[+.001208388697230,+.001208509068375]` |
| 2 | `[-.008268701919523,-.008268683918885]` |
| 3 | `[-.001809024226959,-.001809023781825]` |
| 4 | `[-.000091978822609,-.000091978822608]` |

Summing the unrounded certified rational endpoints gives
\[
 \boxed{\delta_{\rm phys}\in
 [-.002196788749189,-.002196581623360]<0.}                       \tag{2}
\]
The single spin1 branch has private information, but the other actual branches
overcompensate that advantage for this ensemble. This is precisely the kind
of cancellation a global proof must preserve, while (2) alone does not imply
that every ensemble has the same sign.

There is a second obstruction to a per-branch convexity strategy. The input
Holevo information is
\(\chi_{\rm in}=1-h_2(9/25)\). For the spin0 branch,
\[
 \Delta T_2^{[0]}=2\delta_0-\chi_{\rm in}>.0039.               \tag{3}
\]
Thus `T2` is not convex on that normalized branch. The physical weighted
`T2` ensemble gap, however, is `2 delta_phys-chi_in<0`. A proof cannot force
every branch to satisfy the same convexity statement; it must compare their
weighted advantages and losses on the SAME input.

## One specified joint input in the actual 196-dimensional H domain

To test whether the auxiliary erasure-assisted activation can be implemented
using only the actual resources, take `Omega` from Eq(8) of
`NON_AD_PRIVATE_ACTIVATION.md`. Encode its four-dimensional `C` factor into
the physical product of two four-qubit singlet codes `V4 tensor V4` in the
second complete K8 input. This is a legitimate rank2 input in the full
196-dimensional `M_(8,0) tensor M_(8,0)` domain, with effective support
dimension 8. No external erasure channel is supplied.

`probe_actual_joint_activation.py` evaluates this actual input using the full
first K8 kernel and the exact Round4/Round5 local-K4 branch dictionary on the
second block. The computation keeps the rank2 purification and all first-block
fusion coherences. These are NUMERICAL finite-point values:
\[
 S(\Omega)=1,\quad I_c\simeq-.0621171080065,
 \quad T_2\simeq-1.124234216013.
\]
The two marginal objectives are
\[
 T_2(\Omega_A,K_8)\simeq-1.157011374202,
 \quad T_2(\Omega_C,K_8)\simeq-2.181549044986.
\]
Consequently the exact entropy identity, evaluated numerically, gives a LARGE
positive unoptimized correlation term
\[
 \Gamma\simeq2.214326203175.
\]
But with `a8>=0` (pure input), the optimized net gain at this same point obeys
\[
 \Gamma-s_8(\Omega_A)-s_8(\Omega_C)
 =T_2(\Omega,K_8^{\otimes2})-2a_8
 \le T_2(\Omega,K_8^{\otimes2})\simeq-1.124234216013.
\]
This finite probe illustrates why the unoptimized `Gamma` is not the target.
Its floating values are not included among the strict sign certificates.
