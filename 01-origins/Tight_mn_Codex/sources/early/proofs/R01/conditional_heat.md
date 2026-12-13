# Exact continuous-time conditional entropy production

This is an independent reconstruction in this round. No priority claim is made.
It gives an exact all-input continuous representation, not a capacity bound by
itself. Let logarithms inside relative entropy be natural.

Set t=-ln(eta), q(t)=3(1-exp(-t))/4 and
sigma_RB(t)=(id_R tensor D_q(t)^{tensor n})(psi_omega).
The reference R purifies the arbitrary n-qubit input. Let P_i be the conditional
expectation that replaces B_i by I_2/2 and leaves all other systems unchanged.
Then

\[
\dot\sigma=\sum_i(P_i\sigma-\sigma).
\]

For t>0, restrict to the support of the R marginal; the state is strictly positive
there because the product depolarizing channel has a positive replacement
component. Differentiating the entropy gives

\[
\frac{d}{dt}S(\sigma)
=\frac1{\ln2}\sum_i\operatorname{Tr}(\sigma-P_i\sigma)\ln\sigma.
\]

Since ln(P_i sigma) is an operator on the complement of B_i plus the constant
-ln2 on B_i, its expectation agrees on sigma and P_i sigma. Consequently

\[
\frac{d}{dt}S(\sigma)
=\frac1{\ln2}\sum_i J(\sigma,P_i\sigma),\qquad
J(X,Y)=D(X\Vert Y)+D(Y\Vert X).
\]

Apply this identity both to RB and to B. Data processing under Tr_R gives
J(sigma_RB,P_i sigma_RB)>=J(sigma_B,P_i sigma_B). Thus the exact conditional
entropy production is

\[
-\frac{d}{dt}I_c(\omega,\mathcal D_{q(t)}^{\otimes n})
=\frac1{\ln2}\sum_i\bigl[
J(\sigma_{RB},P_i\sigma_{RB})-J(\sigma_B,P_i\sigma_B)\bigr]\ge0.
\]

The antidegradable anchor t_a=ln(3/2) corresponds to q=1/4. Therefore, exactly,

\[
I_c(\omega,\mathcal D_q^{\otimes n})
=I_c(\omega,\mathcal D_{1/4}^{\otimes n})
+\frac1{\ln2}\int_{-\ln(1-4q/3)}^{\ln(3/2)}
\sum_i[J_{RB,i}(t)-J_{B,i}(t)]\,dt.
\]

Under the product-sphere operator dictionary, this is a heat-flow identity using
the noncommutative star logarithm. It holds for all inputs and all n, with zero
approximation error. R can be retained as a matrix-valued coefficient algebra.

The central inequality is still missing: one must jointly control the positive
integral and the nonpositive anchor. Dropping the anchor loses an extensive
amount for the maximally mixed input, for which Ic(q)=n[1-H_4(q)] and
Ic(1/4)=n[1-H_4(1/4)]<0. Pure inputs instead have Ic(t)=0 for all t, so their
conditional production is identically zero. Thus separate scalar bounds on the
flow or the endpoint do not automatically give a tight tradeoff.

The error-label entropy transport identity provides one explicit, nonoptimal
control. Write F_n(q,omega)=H(X|RB) for the classical Pauli error label. Then
F_n is nondecreasing along noise convolution by concavity of conditional entropy
and Pauli-translation invariance. Bob's output entropy is also nondecreasing.
Hence

\[
I_c(q)=n[H_4(1/4)-H_4(q)]
-\{ -I_c(1/4)+S(B_{1/4})-S(B_q)+F_n(1/4)-F_n(q)\},
\]

where every term in braces is nonnegative. In the original loss convention,

\[
\mathcal L_n(\omega)\ge n[1-4q-H_4(1/4)+H_4(q)].
\]

At q=1/5 this coefficient is approximately 0.03140184539217. It is weaker than
the existing flagged-extension bounds and than the extension-based certificate
investigated in this round. Its value here is to expose the exact entropy tradeoff,
not to claim a record converse.
