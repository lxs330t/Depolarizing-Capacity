# R28 root: exact physical-support versus logical-effect rank

Status: analytic reconstruction from the full SU(2) decomposition; no literature-priority claim. All multiplicities are retained. This is a task-realizability restriction, not a bound on G_n.

## 1. Model and theorem

Let n>=4 be even, A_n=Inv_SU(2)((C^2)^{tensor n}), and let V_n embed this COMPLETE singlet. Split the physical spins into X,C with |C|=k, |X|=m=n-k. For 0<=D<=I on C define the compressed input effect

\[
M_D=V_n^\dagger(I_X\otimes D)V_n.
\tag{R28.1}
\]

Write H_l=directsum_s M_{l,s}\otimes V_s, r_s=2s+1, and

\[
\mu_{l,s}=\dim M_{l,s}
=\binom l{l/2-s}-\binom l{l/2-s-1}.
\tag{R28.2}
\]

Only allowed half-integer s with l/2-s integer occur. Use binomial(l,-1)=0. The common spins form J_{m,k}={s: s occurs in H_m and H_k}. Then

\[
A_n\simeq\bigoplus_{s\in J_{m,k}}M_{m,s}\otimes M_{k,s},
\qquad
M_D=\bigoplus_{s\in J_{m,k}} I_{M_{m,s}}\otimes D_s,
\tag{R28.3}
\]

where

\[
D_s=\frac1{2s+1}\operatorname{Tr}_{V_s}
 [\Pi_{k,s}D\Pi_{k,s}].
\tag{R28.4}
\]

In particular

\[
\operatorname{rank}M_D
=\sum_{s\in J_{m,k}}\mu_{m,s}\operatorname{rank}D_s.
\tag{R28.5}
\]

For every effect with nonzero compressed logical effect M_D (a nonzero physical D alone is insufficient when k>n/2),

\[
\operatorname{rank}M_D\ge r_{\min}(n,k)
:=\min_{s\in J_{m,k}}\mu_{m,s}.
\tag{R28.6}
\]

Consequently no physical effect supported on k<n/2 spins can produce a nonzero rank-one logical effect. This n/2 threshold is sharp for the existence of an individual rank-one effect.

## 2. Proof retaining the carriers

An invariant vector in V_s\otimes V_t exists only if s=t and then is the unique normalized carrier singlet Omega_s. The isometry in (R28.3) maps u\otimes v to u\otimes v\otimes Omega_s. The identity on X makes different s and different M_{m,s} indices orthogonal. Also Tr_{V_s^X}|Omega_s><Omega_s|=I_{V_s^C}/r_s. Taking matrix elements of I_X\otimes D therefore gives (R28.3)-(R28.4), including all multiplicity coherences within M_{k,s}. A direct sum and tensor product with identities give (R28.5), then (R28.6).

It remains to justify the strict rank obstruction. For m>=3 every nonmaximal-spin multiplicity mu_{m,s}, s<m/2, is at least 2. For s>0 and s<m/2 both terms of the spin-1/2 branching relation

\[
\mu_{m,s}=\mu_{m-1,s-1/2}+\mu_{m-1,s+1/2}
\tag{R28.7}
\]

are positive, so their sum is at least 2. For s=0, m is even and m>=4; mu_{m,0}=mu_{m-1,1/2}, to which the previous argument applies (including mu_{3,1/2}=2). If k<n/2, then m>k, m>=3 and every common s obeys s<=k/2<m/2. All nonzero terms in (R28.5) thus have rank at least 2.

For sharpness take k=m=n/2. Put D=Pi_{k,k/2}, the projector onto the fully symmetric local spin. It is a legal effect. Only s=k/2 survives in (R28.3); both multiplicities are 1, so rank M_D=1. This constructs an individual effect, not a complete rank-one measurement with this support.

## 3. Actual bath consequence

For K_{n,p}=N_p^{tensor n} Ad_{V_n}, a bath POVM supported on E_C has an induced physical effect

\[
D=(N_p^{c\,\otimes k})^\dagger(E),\quad0\le D\le I,
\tag{R28.8}
\]

and its logical effect is exactly (R28.1). Thus the support/rank obstruction applies to every such true bath POVM, coherent or diagonal, independently of its number of outcomes. It needs no lower bound on input eigenvalues and no hypothesis about capacity.

Conversely the already-known replacer decomposition N_p=lambda_p id+(4p/3) R_2 allows exact recovery of these k physical input spins from the actual bath, with state-independent probability (4p/3)^k. Following success by the sharpness projector above realizes a nonzero scalar multiple of that rank-one effect. Thus the individual-effect threshold is also sharp for actual bath realizability when p>0, but its success probability need not be useful.

## 4. Fixed-support asymptotics and limitations

For fixed k and each allowed s, the central-binomial asymptotic gives

\[
\mu_{n-k,s}/d_n\longrightarrow (2s+1)2^{-k}.
\tag{R28.9}
\]

There are finitely many common s, so

\[
\frac{r_{\min}(n,k)}{d_n}
\longrightarrow
\begin{cases}2^{-k},&k\text{ even},\\2^{1-k},&k\text{ odd}.\end{cases}
\tag{R28.10}
\]

The k=0,1 limits equal 1, as they must; a single physical spin acts as a scalar effect on the full singlet. A fixed-support measurement is necessarily coarse on the exponentially large logical space. Coarse, high-rank effects can still destroy substantial input mutual information (parity calibration), and need not be weak. The theorem does not bound the fraction of net joint gain that such effects can extract. A measurement that only becomes rank-one AFTER restriction to a small chosen code is not rank-one on A_n and is not excluded. If support changes adaptively, apply the theorem to the UNION support of each actual leaf effect; do not replace that size by record bits.
