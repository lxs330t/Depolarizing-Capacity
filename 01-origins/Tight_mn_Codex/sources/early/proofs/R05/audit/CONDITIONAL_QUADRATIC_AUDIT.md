# Independent audit: conditional interpolation and the 59-use plateau

Sections 1--5 retain the first conditional improvement, which certified
twenty-five uses. Section 6 independently audits the subsequent dephasing
comparison, which strengthens the final theorem to fifty-nine uses and the
restricted physical rate upper bound to \(24810383/1444068000\).

This note strengthens the all-state memory theorem in
MEMORY_QUADRATIC_PROOF_AUDIT.md by retaining an arbitrary conditioning system.
The new input from the literature is P. E. Frenkel,
*Integral formula for quantum relative entropy implies data processing
inequality*, arXiv:2208.12194, Theorem 7 and Lemma 8,
https://arxiv.org/pdf/2208.12194. Theorem 7 explicitly permits positive
semidefinite matrices of arbitrary trace and Hermitian directions of arbitrary
trace; the direction only needs to lie in the base matrix's support.

## 1. A fourth derivative contracts under partial trace

Use natural logarithms and let \(G(A)=\operatorname{Tr}(A\ln A)\).
The cited formula, specialized to the fourth derivative, is

\[
 G^{(4)}(A)[D]
 =24\int_{-\infty}^{\infty}
       \frac{\operatorname{Tr}(A+tD)_{-}}{|t|^5}\,dt .
 \tag{1}
\]

Here \(X_-\) is the negative part of a Hermitian matrix. For a positive
trace-preserving map \(\Phi\), its adjoint is positive and unital. Thus

\[
 \begin{aligned}
 \operatorname{Tr}(\Phi X)_-
 &=\max_{0\preceq P\preceq I}-\operatorname{Tr}(P\Phi X)\\
 &=\max_{0\preceq P\preceq I}-\operatorname{Tr}(\Phi^\dagger(P)X)\\
 &\le\max_{0\preceq Q\preceq I}-\operatorname{Tr}(QX)
 =\operatorname{Tr}X_-.
 \end{aligned}
\]

Since the integration weight in (1) is positive, it follows that

\[
 G^{(4)}(A)[D]\ge
 G^{(4)}(\Phi A)[\Phi D].
 \tag{2}
\]

All support conditions are preserved: \(A\pm\epsilon D\succeq0\) implies
\(\Phi A\pm\epsilon\Phi D\succeq0\). For
\(f(A)=G(A)-a\ln a\), the scalar fourth-derivative term is the same before
and after a trace-preserving map. It cancels in the difference, so (2) also
holds with \(f\).

## 2. Conditional mutual information has the required derivative sign

Let \(\rho_{RMA}\) be any state, and use the balanced POVM
\(F_i(s)=p_i(I+sH_i)\), with \(\|H_i\|\le1\) and \(\sum_i p_iH_i=0\).
Its unnormalized reference blocks on \(RM\) are

\[
 \omega_i(s)=p_i(\rho_{RM}+sD_i),\qquad
 \omega_i^M(s)=\operatorname{Tr}_R\omega_i(s).
\]

The reduced matrices have the same traces. Put

\[
 E(s)=\sum_i[f(\omega_i(s))-f(\omega_i^M(s))]
      -f(\rho_{RM})+f(\rho_M).
 \tag{3}
\]

The classical-quantum entropy formula gives
\(E(s)=I_{\rm nat}(R:X_s\mid M)\). In particular \(E(0)=E'(0)=0\):
the zero-strength output is independent, and the linear terms cancel using
\(\sum_i p_iD_i=0\). Equation (2), applied separately to every outcome block,
gives \(E^{(4)}(s)\ge0\) for \(-1<s<1\).

There is no subtraction of two unrelated upper bounds here. The sign comes
from contraction of the *same fourth derivative* under the actual partial
trace. Restricting to the support of \(\rho_{RM}\) makes every interior
block positive definite; endpoint entropy continuity handles singular blocks.

The integral Taylor argument from the preceding audit now applies verbatim:
\(E(s)/s^2\) is convex. Therefore, in bits,

\[
 \boxed{
 I(R:X_s\mid M)\le
 \frac{s^2(1+s)}2 I(R:X_1\mid M)+
 \frac{s^2(1-s)}2 I(R:X_{-1}\mid M)
 \le s^2 I(R:A\mid M).}
 \tag{4}
\]

The final bound is conditional-mutual-information data processing at each
endpoint. This theorem is exact for every finite reference and conditioning
dimension, arbitrary ranks, and arbitrary coherences.

## 3. A genuine tensor-stable comparison, without physical simulation

Define a physical comparison channel \(\mathcal C_s\) which independently
selects the following receiver branches and retains the selection flag:

\[
 \begin{array}{c|c}
 \text{branch}&\text{probability}\\ \hline
 X_1&s^2(1+s)/2\\
 X_{-1}&s^2(1-s)/2\\
 \text{constant}&1-s^2.
 \end{array}
\]

Its conditional mutual information is exactly the right side of the first
inequality in (4). Hence the original noisy measurement is dominated by
\(\mathcal C_s\) in conditional mutual information. A physical postprocessing
from this comparison channel to the original measurement is not asserted.

For a product of channels, replace one local noisy measurement at a time.
Let \(B_{\rm other}\) denote every other output at that step. The chain rule
reads

\[
 I(R:B_{\rm other}B_i)
 =I(R:B_{\rm other})+I(R:B_i\mid B_{\rm other}).
\]

The first term is unchanged by a trace-preserving replacement on input \(i\).
Equation (4), with conditioning system \(M=B_{\rm other}\), increases the
second term. Iterating proves the product comparison for every correlated
input and every external reference. Coarse mixture flags of the original
\(K_4\) are input independent, so the same argument applies inside those
flags. The physical Pauli decomposition from the earlier audit remains
unchanged.

## 4. Exact new flag probabilities and consequences

For the planar trine, both endpoint POVMs have rank-one effects. Thus all
nonconstant measurement records in the comparison are again exactly
self-complementary. Combining them with
\(19965\,\operatorname{id}+968\Delta_x+968\Delta_z+384\mathcal R\)
in the Pauli branch gives a Q/C/E comparison with

\[
 (a,d,e)=\frac{(798600,648439,577961)}{2025000}.
 \tag{5}
\]

The newly retained classical weight is
\(d=p_0(1936/22285)+p_1s^2\), and
\(e=p_0(384/22285)+p_1(1-s^2)+p_2\). These are entropic comparison
weights; \(1-s^2\) is not a claimed physical replacer fraction of the
original trine.

The same flag-pairing proof now yields

\[
 I_c(\tau,K_4^{\otimes\ell})\le g_\ell S(\tau),
 \qquad
 g_\ell=\operatorname{TV}\bigl[(a,d,e)^{\otimes\ell},
                              (e,d,a)^{\otimes\ell}\bigr].
 \tag{6}
\]

An independent exact rational recurrence gives

\[
 g_{25}=0.4925454433137605\ldots<\tfrac12,\qquad
 g_{26}=0.5009547212814670\ldots>\tfrac12 .
\]

The coefficients are nondecreasing by total-variation data processing.
Consequently

\[
 \boxed{\max_\tau[2I_c(\tau,K_4^{\otimes\ell})-S(\tau)]=0
        \quad(1\le\ell\le25).}
 \tag{7}
\]

All maximizers in this range are exactly the pure logical inputs. At two
uses the explicit stronger entropy gap is

\[
 I_c(\tau,K_4^{\otimes2})
 \le\frac{589864907521}{4100625000000}S(\tau),
 \quad
 T_2(\tau,K_4^{\otimes2})
 \le-\frac{1460447592479}{2050312500000}S(\tau).
 \tag{8}
\]

Since \(a>e\), the comparison Q/C/E channel is degradable and has capacity
\(a-e=220639/2025000\). The tensor comparison, applied to purifiers in the
coherent-information formula, proves

\[
 Q(K_4)\le\frac{220639}{2025000}.
 \tag{9}
\]

The corresponding restricted physical-qubit rate is
\(220639/8100000=0.0272393827\ldots\). Equation (7) covers the entire
\(2^{25}\)-dimensional product of four-qubit singlet inputs at its last
certified point: one hundred physical qubits. It does not cover the full
one-hundred-qubit singlet space, and (9) is not a capacity upper bound for
unrestricted physical depolarizing inputs. The failure of the sufficient
coefficient at use 26 is not a positive-code construction.

## 5. Audit verdict

The unnormalized derivative formula's scope, trace-term cancellation,
conditioning argument, hybrid comparison, and flag weights all pass
independent audit. The sharp all-state memory theorem is upgraded to a
conditional theorem, and hence to a true tensor-stable channel comparison.
The all-growing-kernel hypothesis H and the tight physical capacity remain
unproved. This improvement lies outside the older class of physical
id/EB/replacer comparisons, so it is consistent with that class's previously
proved six-use limitation.

## 6. A dephasing comparison strengthens the final plateau to 59 uses

Let \(\Delta_{j,t}=(1+t)\operatorname{id}/2+
(1-t)\operatorname{Ad}_{\sigma_j}/2\), for \(-1\le t\le1\).
Its middle point \(\Delta_{j,0}\) is complete dephasing in the \(j\)-basis.
For any joint state, put

\[
 H(t)=I_{\rm nat}(R:\Delta_{j,t}(A)\mid M).
\]

The output state is affine in \(t\). Its interior support is the span of
the supports of the two unitary endpoint states. The same fourth-derivative
contraction under partial trace that proved (4) gives \(H^{(4)}(t)\ge0\).
Moreover
\(\Delta_{j,-t}=\operatorname{Ad}_{\sigma_j}\circ\Delta_{j,t}\);
conditional mutual information is unchanged by this output unitary.
Consequently \(H\) is even and \(H'(0)=0\).

Apply the convex-quotient argument to \(H(t)-H(0)\). Its endpoint values
are both \(I_{\rm nat}(R:A\mid M)-H(0)\). It follows that

\[
 \boxed{
 I(R:\Delta_{j,t}(A)\mid M)
 \le t^2 I(R:A\mid M)
       +(1-t^2)I(R:\Delta_{j,0}(A)\mid M).}
 \tag{10}
\]

Thus the dephasing channel is dominated, in the complete conditional
information sense, by independently flagged identity with probability
\(t^2\) and projective measurement with probability \(1-t^2\).
The ordinary noisy measurement argument could not be substituted here
without subtracting the nonzero baseline \(H(0)\); evenness supplies the
vanishing first derivative.

The original Pauli channel has the exact mixture

\[
 L_0=\sum_{j=x,y,z}r_j\Delta_{j,t_0},\qquad
 t_0=\frac{19773}{22285},\qquad
 (r_x,r_y,r_z)=\frac{(580,96,580)}{1256}.
 \tag{11}
\]

Indeed its identity Pauli coefficient is \((1+t_0)/2=21029/22285\);
its three error coefficients are \(r_j(1-t_0)/2\), exactly the frozen
weights. Reveal the axis coin, apply (10), and merge input-independent
identity subflags. The trine step continues to use (4).
The final comparison has

\[
 a=p_0t_0^2=\frac{4826809}{13928125},\quad
 d=\frac{3390140111}{9025425000},\quad
 e=p_2+p_1(1-s^2)=\frac{562601}{2025000},
 \quad a-e=\frac{24810383}{361017000}.
 \tag{12}
\]

All fine classical outputs remain rank one, including the \(Y\)-basis
measurement now present. The hybrid tensor comparison and the pairing
theorem therefore remain valid. The independent exact recurrence gives

\[
 g_{59}=0.49640638956980354\ldots<\tfrac12,\qquad
 g_{60}=0.5000095884925678\ldots>\tfrac12 .
\]

The final strengthened conclusions are

\[
 \boxed{\max_\tau T_2(\tau,K_4^{\otimes\ell})=0
        \quad(1\le\ell\le59),}
 \qquad
 \boxed{Q(K_4)\le\frac{24810383}{361017000}.}
 \tag{13}
\]

The last certified input space has dimension \(2^{59}\) and uses 236
physical qubits in the restricted product-of-singlets subspace.
Its rate upper bound per physical qubit is
\(24810383/1444068000=0.017180896605977\ldots\).
The complete 236-qubit singlet channel and the original physical capacity
are not bounded by this restricted-strategy result.

For clarity, the older two-use sharpness example \(\tau_Y\) pertains to
the preceding comparison, whose fine classical directions all lay in the
\(xz\)-plane. The new comparison includes \(Y\)-projectors; that sharpness
argument does not transfer. No positive objective at use 60 follows.

### Optimality inside this dephasing/replacer comparison class

For fixed Pauli error probabilities \(w_j\), mixtures of axis dephasings
obey \(r_j(1-t_j)/2=w_j\). Their total comparison identity weight is

\[
 \sum_j r_jt_j^2
 =1-4W+4\sum_j\frac{w_j^2}{r_j}
 \ge (1-2W)^2,\qquad W=\sum_jw_j,
\]

by Cauchy--Schwarz. Equality holds at \(r_j=w_j/W\), giving (11).

If one first removes a normalized replacer fraction \(\gamma\), the
remaining Pauli channel's optimal comparison identity weight, before
the physical \(p_0\) factor, is

\[
 A(\gamma)=\frac{(t_0+\gamma/2)^2}{1-\gamma},\qquad
 0\le\gamma\le 4\min_jw_j.
\]

The total quantum and erasure weights are
\(a(\gamma)=p_0A(\gamma)\),
\(e(\gamma)=e_b+p_0\gamma\), where
\(e_b=p_2+p_1(1-s^2)\). Direct differentiation gives

\[
 A'(0)-1=\frac{334991609}{496621225}>0,\qquad
 A''(\gamma)=\frac{2(t_0+1/2)^2}{(1-\gamma)^3}>0,
\]

\[
 A'(0)e_b-p_0t_0^2
 =\frac{6630788392813}{55869887812500}>0.
\]

Thus \(\mu=a-e\) increases with \(\gamma\). For
\(v=(a-e)/(a+e)\), its derivative has the sign of
\(A'e-a\); this expression has derivative \(A''e>0\) and is positive at
zero. Hence \(v\) also increases. The explicit binary-experiment
garbling from the earlier optimality note shows that all such alternatives
have product flag-TV coefficients at least as large as (12).

This proves a limitation of the stated weight-only certificate: tuning
these dephaser/replacer weights cannot make its 60-use coefficient at most
one half. It does not exclude finer POVM-dependent tradeoffs, retained
unflagging losses, another comparison family, or positive quantum capacity.
