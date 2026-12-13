# Why optimizing this dephasing comparison cannot close the sixtieth use

This is a method-optimality statement, not a quantum-capacity formula.
The comparison family permits extracting a completely depolarizing
replacer from the Pauli branch, then mixing arbitrary partial qubit
dephasings (including unitary changes of basis), and applying the proved
quadratic conditional-information bound to each. The trine comparison
is kept at its already sharp quadratic coefficient. Finer entropy
constraints are not excluded.

Let the Pauli branch have Bloch matrix $T=\operatorname{diag}(t,u,t)$,
with $t=20933/22285$, $u=19965/22285$. Write

$$t_0={\|T\|_* -1\over2}={19773\over22285}.$$

If $\gamma\mathcal R$ is removed, positivity of the Pauli Choi matrix
requires $0\le\gamma\le4\min_jw_j=384/22285$. The residual can be
written as unnormalised weights $r_j$ of partial dephasings, with
$\sum_jr_j=1-\gamma$. A partial dephaser with parameter $t_j$ has
singular values $(1,|t_j|,|t_j|)$. Nuclear-norm subadditivity gives

$$1+2t_0=\|T\|_*\le\sum_jr_j(1+2|t_j|),\qquad
\sum_jr_j|t_j|\ge t_0+\gamma/2.$$

The quadratic conditional comparison turns each into a quantum branch
of weight $r_jt_j^2$. Cauchy--Schwarz therefore proves

$$\sum_jr_jt_j^2\ge A(\gamma):=
{(t_0+\gamma/2)^2\over1-\gamma}. \tag{1}$$

Equality is attainable for every allowed $\gamma$: the residual Pauli
weights are $w_j-\gamma/4\ge0$, and choosing all normalised dephasers
with the same nonnegative parameter
$(t_0+\gamma/2)/(1-\gamma)$ reconstructs them. Selector probabilities
are proportional to those remaining nonidentity Pauli weights.

Put $p_0=22285/50625$ and
$e_b=p_2+p_1(1-s^2)=562601/2025000$. The least quantum weight at fixed
$\gamma$ yields the symmetric statistical experiment

$$a(\gamma)=p_0A(\gamma),\quad
e(\gamma)=e_b+p_0\gamma,\quad c(\gamma)=1-a(\gamma)-e(\gamma).$$

Increasing quantum weight beyond (1), at fixed erasure weight, only
increases both the difference $\mu=a-e$ and confidence
$v=(a-e)/(a+e)$. For the minimum (1), direct differentiation gives

$$A''(\gamma)={2(t_0+1/2)^2\over(1-\gamma)^3}>0,$$
$$A'(0)-1={334991609\over496621225}>0,$$
$$A'(0)e_b-p_0A(0)={6630788392813\over55869887812500}>0.$$

Consequently $\mu'=p_0(A'-1)>0$. The sign of $v'$ is the sign of
$A'e-a$, and

$$\frac d{d\gamma}(A'e-a)=A''e>0.$$

Thus both $\mu$ and $v$ are minimised at $\gamma=0$. The constructive
statistical garbling in OPTIMAL_FLAG_COMPARISON.md now proves that
every member of this family has product total variation at least the
canonical final comparison. In particular no adjustment of these
weights can lower its sixtieth-use coefficient below one half.

The canonical probabilities are

$$a={4826809\over13928125},\quad
c={3390140111\over9025425000},\quad e={562601\over2025000}.$$

Its exact rational random-walk computation gives
$g_{59}=0.4964063895698035\ldots<1/2$ and
$g_{60}=0.5000095884925678\ldots>1/2$.
This failure says nothing about the sign of the actual optimized
sixtieth-use tilted objective. It directs the next proof toward the
conditional interpolation deficits, physical fine-flag loss, or
fusion/multiplicity structure that this statistical coefficient drops.

The new comparison includes $Y$-axis measurements, so the old $Y$-GHZ
exact saturator applies only to the earlier planar comparison. A
rare-prior construction still proves that the two-use coefficient is
sharp as an entropy ratio: take a mixture of two orthogonal product
states whose local vectors avoid the finitely many POVM kernels. Each
local classical record has only $O(p)$ information about the rare
label, whereas the input entropy is $h_2(p)\sim p\log_2(1/p)$. The exact
two-use formula then implies $I_c/S\to g_2>0$ for the comparison
channel. Actual $K_4$ still requires its additional information loss.
