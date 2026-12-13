# A: two real noise directions, positive measures, and the signed reference response

All logarithms and information quantities are in bits. Every assertion below is finite dimensional. Statements labelled A1--A12 are derived here; no novelty or priority claim is made. The proofs use only Stinespring dilations, entropy identities, data processing, strong subadditivity, and the explicitly inherited Round15 physical response theorem. The final effective tensorization target remains open.

## A0. Model, references, and notation

Let \(\tau_{A_1A_2}\) be any input and \(\psi_{RA_1A_2}\) its FULL pure purification. In the actual problem \(A_i=M_{n,0}\), with physical singlet isometries \(V_i\), and each physical block has \(n\) qubits. The statements A1--A9 in fact apply more generally to arbitrary bipartite physical inputs.

Write
\[
\mathcal D_s=e^{-s}\mathrm{id}+(1-e^{-s})\mathcal T,
\qquad \mathcal T(X)=\tfrac12 I\operatorname{Tr}X,
\qquad p(s)=\tfrac34(1-e^{-s}),
\tag{A0.1}
\]
and apply \(\mathcal D_s^{\otimes n}\) and \(\mathcal D_t^{\otimes n}\) to blocks 1 and 2. The outputs are \(B_1(s),B_2(t)\), the genuine full complementary outputs are \(E_1(s),E_2(t)\), and the joint state on \(RB_1E_1B_2E_2\) is pure. Minimal complementary representations may change with the parameter; all information quantities are invariant under their output isometries.

Set
\[
\begin{split}
M(s,t)&=I(B_1(s):B_2(t)),\\
M_R(s,t)&=I(B_1(s):B_2(t)\mid R),\\
H(s,t)&=I(E_1(s):E_2(t)),\\
F(s,t)&=I(R:B_1(s)B_2(t)),\\
c&=I(A_1:A_2)_\tau.
\end{split}
\tag{A0.2}
\]
Input isometries do not alter \(c\). Use a subscript \(p,q\) instead of \(s,t\) when probability parameters are more readable. Environment block subscripts 1,2 MUST NOT be confused with the two Bell coordinates within each environment; the latter will be called \(Y_i,Z_i\).

## A1. Exact score interaction

For a channel with full complement, \(I_c=S(B)-S(E)\), and \(t=2I_c-S(A)\). Hence
\[
\begin{split}
\Xi_{p_1,p_2}(\tau)
&=t_{12}(\tau)-t_1(\tau_1)-t_2(\tau_2)\\
&=2[S(B_1B_2)-S(B_1)-S(B_2)]\\
&\quad-2[S(E_1E_2)-S(E_1)-S(E_2)]\\
&\quad-[S(A_1A_2)-S(A_1)-S(A_2)]\\
&=c-2I(B_1:B_2)+2I(E_1:E_2).
\end{split}
\tag{A1}
\]
For equal blocks and equal noise, defining \(\delta_i=a_n-t(\tau_i)\ge0\),
\[
\mathcal G_n=\max_\tau[\Xi_p(\tau)-\delta_1-\delta_2].
\tag{A2}
\]
This is an exact identity, not a bound. It does not assert that joint nearoptimality implies marginal nearoptimality.

## A2. A nonnegative rectangle for unconditional and conditional cross-block information

Let \(\rho_{X_1X_2C}\) be arbitrary, with \(C\) an arbitrary quantum conditioning system. Let independent channels have Stinespring isometries \(W_i:X_i\to B_iF_i\). Then
\[
\begin{split}
&I(X_1:X_2\mid C)-I(B_1:X_2\mid C)
-I(X_1:B_2\mid C)+I(B_1:B_2\mid C)\\
&\hspace{30mm}=I(F_1:F_2\mid CB_1B_2)\ge0.
\end{split}
\tag{A3}
\]
**Proof.** Replace \(X_i\) by \(B_iF_i\), using invariance under local isometries. Apply the chain rule twice:
\[
\begin{split}
I(B_1F_1:B_2F_2\mid C)
&=I(B_1:B_2\mid C)+I(F_1:B_2\mid CB_1)\\
&\quad+I(B_1:F_2\mid CB_2)+I(F_1:F_2\mid CB_1B_2),\\
I(B_1:B_2F_2\mid C)
&=I(B_1:B_2\mid C)+I(B_1:F_2\mid CB_2),\\
I(B_1F_1:B_2\mid C)
&=I(B_1:B_2\mid C)+I(F_1:B_2\mid CB_1).
\end{split}
\]
Substitution leaves precisely the final CMI. Strong subadditivity supplies its nonnegativity. No purity, rank, small-memory, or classical-conditioning assumption is used. \(\square\)

Consequently \(M\) and \(M_R\) are nonincreasing in each noise time, with nonnegative mixed rectangles. At \(s,t>0\),
\[
\partial_s\partial_t M(s,t)\ge0,
\qquad \partial_s\partial_t M_R(s,t)\ge0.
\tag{A4}
\]
This is a generic local-channel property, not singlet-specific. It is the full-reference information \(F\), rather than \(M\), whose mixed sign is not fixed.

## A3. The full-reference rectangle is a difference of two nonnegative CMIs

For the same local dilations and an arbitrary reference \(R\),
\[
\begin{split}
&I(R:X_1X_2)-I(R:B_1X_2)-I(R:X_1B_2)+I(R:B_1B_2)\\
&=I(F_1:F_2\mid RB_1B_2)-I(F_1:F_2\mid B_1B_2).
\end{split}
\tag{A5}
\]
**Proof.** The exact identity
\[
I(R:X_1X_2)=I(R:X_1)+I(R:X_2)
+I(X_1:X_2\mid R)-I(X_1:X_2)
\tag{A6}
\]
follows by expanding the four entropies. Its two one-block terms have zero mixed rectangle; apply A3 to the remaining terms. \(\square\)

At positive times this gives
\[
\partial_s\partial_t F
=\partial_s\partial_t M_R-\partial_s\partial_t M.
\tag{A7}
\]
Neither positive summand can be discarded in a proposed response inequality.

## A4. Three positive measures with the SAME input-correlation mass

There are finite positive measures \(\mu_B,\mu_{B\mid R},\mu_E\) on \((0,\infty)^2\), with total mass \(c\), such that
\[
\begin{split}
M(s,t)&=\mu_B((s,\infty)\times(t,\infty)),\\
M_R(s,t)&=\mu_{B\mid R}((s,\infty)\times(t,\infty)),\\
H(s,t)&=\mu_E((0,s]\times(0,t]).
\end{split}
\tag{A8}
\]
On the interior their densities are respectively \(\partial_s\partial_t M\), \(\partial_s\partial_t M_R\), \(\partial_s\partial_t H\).

**Proof, Bob measures.** For a finite rectangle define its mass using the nonnegative mixed difference in A3. Mutual information is continuous at every finite endpoint. Complete replacement of either block makes it independent of all other systems, including \(R\), so both \(M(s,\infty)\) and \(M_R(s,\infty)\) vanish, uniformly in the other parameter in finite dimension. This gives A8 by taking the upper rectangle endpoints to infinity. The total mass of the first measure is \(M(0,0)=c\). Since the initial \(RA_1A_2\) state is pure,
\[
I(A_1:A_2\mid R)
=S(A_1)+S(A_2)-S(A_1A_2)=c,
\tag{A9}
\]
so the second has the same mass.

One may formalize the measure by the usual finite Lebesgue--Stieltjes rectangle construction. No boundary atoms are missing: continuity as either noise time decreases to zero, followed by monotone convergence, recovers the entire mass on \((0,\infty)^2\). On the interior, complete replacement with positive coefficient makes the Bob states strictly positive on \(\operatorname{supp}\rho_R\otimes B_1\otimes B_2\); ordinary differentiation is justified. Thus these measures have the displayed smooth densities in the interior. Singular entropy derivatives at zero are handled only by monotone improper limits.

**Proof, environment measure.** For \(s'\ge s\), \(\mathcal D_{s'}=\mathcal D_{s'-s}\circ\mathcal D_s\). A Stinespring dilation of the composition has environment \(E_sF\). By uniqueness of minimal dilations, the canonical complement at \(s'\) can be isometrically embedded into this environment. Tracing \(F\) therefore supplies an actual channel
\[
\mathcal L_{s'\to s}:E_{s'}\to E_s,
\qquad \mathcal N_s^c=\mathcal L_{s'\to s}\circ\mathcal N_{s'}^c.
\tag{A10}
\]
Apply A3 to the two local degradation channels from higher to lower noise environments. The mixed rectangle of \(H\) is nonnegative, and \(H\) is nondecreasing in each coordinate. An environment at zero noise is constant, so \(H(0,t)=H(s,0)=0\). A full complement of the replacement channel is unitarily equivalent to
\[
\rho\longmapsto \rho\otimes I_d/d,
\tag{A11}
\]
as witnessed by the isometry \(|\psi\rangle\mapsto|\Omega_d\rangle_{BE_1}\otimes|\psi\rangle_{E_2}\). Thus \(H(\infty,\infty)=c\). The positive rectangle construction yields the third measure and its cumulative representation.

For canonical Pauli complements at positive time, the output is an invertible positive diagonal congruence of the uniform-Pauli complement. The rank is constant on the interior (equal to input rank times the output-system dimension). Nonzero eigenvalues remain bounded away from zero on compact positive-time rectangles, so the entropy is smooth there. The same continuity/monotone-limit argument excludes endpoint atoms. \(\square\)

**Meaning and limitation.** The first two measures are correlation SURVIVAL distributions; the third is a correlation ACQUISITION distribution. The full-reference mixed response is a signed difference of two equal-mass positive measures. This is an exact representation of a physical process, not a small-state compression or a characterization of all realizable distributions.

The score interaction is
\[
\Xi(s,t)=c-2\mu_B((s,\infty)\times(t,\infty))
+2\mu_E((0,s]\times(0,t]).
\tag{A12}
\]
It is nondecreasing in EACH noise coordinate and lies between \(-c\) and \(3c\). The endpoints are \(\Xi(0,0)=-c\) and \(\Xi(\infty,\infty)=3c\). Monotonicity concerns a FIXED input; it does not establish optimal-score subadditivity.

## A5. Dimension-free actual local response for both Bob measures

Fix block 1 site \(j\), set \(T_j(X)=I_j/2\otimes\operatorname{Tr}_jX\), and define
\[
J_j(X)=D(X\Vert T_jX)+D(T_jX\Vert X).
\]
For either \(C\) trivial or \(C=R\), define
\[
\kappa_{j;2\mid C}
=J_j(\omega_{CB_1B_2})-J_j(\omega_{CB_1}).
\tag{A13}
\]
The Round15 complete CP-order argument applies with trace map \(\operatorname{Tr}_{B_2}\). Its forward defect is exactly
\[
D(\omega_{CB_1B_2}\Vert T_j\omega_{CB_1B_2})
-D(\omega_{CB_1}\Vert T_j\omega_{CB_1})
=I(B_2:B_{1j}\mid CB_{1\setminus j}).
\tag{A14}
\]
The same true operator comparison \((4p_1/3)T_j\omega\preceq\omega\preceq4(1-p_1)T_j\omega\) holds for arbitrary \(C\). Therefore
\[
\left(1+\frac1{4(1-p_1)}\right)I(B_2:B_{1j}\mid CB_{1\setminus j})
\le\kappa_{j;2\mid C}
\le\left(1+\frac3{4p_1}\right)I(B_2:B_{1j}\mid CB_{1\setminus j}).
\tag{A15}
\]
Entropy differentiation gives
\[
-\partial_s I(B_1:B_2\mid C)=\sum_{j\in B_1}\kappa_{j;2\mid C}.
\tag{A16}
\]
Combining A16 with A8 yields a response-tail identity
\[
\sum_j\kappa_{j;2\mid C}(s,t)
=\int_t^\infty\!\partial_s\partial_v I(B_1(s):B_2(v)\mid C)\,dv.
\tag{A17}
\]
In particular the block-1 cross-response decreases as block 2 becomes noisier. Constants in A15 are explicit and uniform over compact positive-noise intervals, all blocklengths and quantum memory dimensions. They alone do not distinguish actual singlet inputs from arbitrary physical inputs.

For completeness, the endpoint in A17 needs no assumed derivative convergence: at fixed \(s>0\), A15 bounds the total cross-response by an explicit constant times the finite sum of site CMIs. Complete replacement of block 2 makes every such CMI zero; finite-dimensional entropy continuity implies their sum tends to zero as \(t\to\infty\). Integrating the nonnegative mixed derivative over finite \([t,T]\) and then taking \(T\to\infty\) proves A17 by monotone convergence.

## A6. Bell folding couples the acquisition and survival measures

Let
\[
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4,
\quad g(s)=s(f(p(s))).
\tag{A18}
\]
On the full interval \(p\in(0,3/4)\), \(f\) is a decreasing involution; hence \(g\) is a decreasing involution of \((0,\infty)\). The actual Bell-coordinate complement is \(E_i=Y_iZ_i\), with \(Y_i\) exactly a Bob output at folded noise \(f(p_i)\).

Data processing on both environment blocks gives
\[
H(s,t)\ge M(g(s),g(t)).
\tag{A19}
\]
The discarded quantity is explicitly
\[
\begin{split}
H(s,t)-M(g(s),g(t))
&=I(Z_1:Y_2\mid Y_1)+I(Y_1:Z_2\mid Y_2)\\
&\quad+I(Z_1:Z_2\mid Y_1Y_2)\ge0.
\end{split}
\tag{A20}
\]
This follows from the same chain-rule expansion used in A3, with no reference-system approximation.

Equivalently, if \(\nu_B=(g,g)_*\mu_B\), then
\[
\mu_E((0,s]\times(0,t])\ge\nu_B((0,s]\times(0,t]).
\tag{A21}
\]
Both measures have total mass \(c\). This is LOWER-ORTHANT cumulative domination, not pointwise density domination and not by itself a coupling with coordinatewise almost-sure order. No stronger stochastic order is claimed.

## A7. A folded-square constraint on the signed full-reference response

For any probability pair \((u,v)\), define the ACTUAL discarded-half CMI
\[
C_{u,v}=I(R:Z_1Z_2\mid Y_1Y_2),
\tag{A22}
\]
where each Bell split is chosen for the corresponding operating channel. The environment chain rule and pure-state complementarity give
\[
F(u,v)+F(f(u),f(v))=2S(\tau)-C_{u,v}.
\tag{A23}
\]
Indeed \(I(R:E_1E_2)=I(R:Y_1Y_2)+C_{u,v}\), while
\(I(R:E_1E_2)+F(u,v)=2S(\tau)\).

Set \(0<p<1/4\), \(q=f(p)>p\). Since \(f(q)=p\),
\[
\begin{split}
&F(p,p)-F(q,p)-F(p,q)+F(q,q)\\
&\hspace{25mm}=C_{p,q}-C_{p,p}.
\end{split}
\tag{A24}
\]
By A7--A8, the same quantity is
\[
\bigl[\mu_{B\mid R}-\mu_B\bigr]
\bigl((s(p),s(q)]\times(s(p),s(q)]\bigr).
\tag{A25}
\]
Because \(0\le C_{p,p}\le\ell_{p,p}=I(R:E_1E_2)\),
\[
\boxed{
\bigl[\mu_{B\mid R}-\mu_B\bigr](\text{folded square})
\ge-\ell_{p,p}.
}
\tag{A26}
\]
This is finite-block and exact. For ORIGINAL joint nearoptimizers, the inherited Round15 theorem implies \(\ell_{p,p}=o(n)\), so the signed full-window square mass is asymptotically nonnegative per physical blocklength. No pointwise curvature sign follows. The other mixed-noise discarded-half term \(C_{p,q}\) need not be \(o(n)\), because that mixed channel is not assumed nearoptimal.

Using actual fresh baths \(F_1,F_2\) for the increments \(p\to q\), A5 and A24 also give
\[
I(F_1:F_2\mid RB_1(q)B_2(q))
-I(F_1:F_2\mid B_1(q)B_2(q))
=C_{p,q}-C_{p,p}.
\tag{A27}
\]
The original nearoptimality forces a rate-level comparison of these two bath CMIs over the WHOLE folded window, rather than every infinitesimal subrectangle.

## A8. Exact audit of local reference leakage

At any noise pair, let \(\ell_i=I(R_i:E_i)\) for a full pure reference \(R_i\) of the local marginal \(\tau_i\). Since \(RA_{3-i}\) is such a purification, the other block's Stinespring isometry gives
\[
\ell_1=I(RB_2E_2:E_1).
\]
Chain rule and pure-state CMI duality in \(RB_1E_1B_2E_2\) give
\[
\begin{split}
\ell_1
&=I(E_2:E_1)+I(R:E_1\mid E_2)+I(B_2:E_1\mid RE_2)\\
&=I(E_1:E_2)+I(E_1:B_2\mid B_1)+I(R:E_1\mid E_2).
\end{split}
\tag{A28}
\]
The second line uses \(I(B_2:E_1\mid RE_2)=I(B_2:E_1\mid B_1)\); the complementary conditioning system is EXACTLY \(B_1\), not \(B_1R\). Swapping indices yields the other identity. Therefore
\[
\boxed{
0\le\ell_i-I(E_1:E_2)-I(E_i:B_{3-i}\mid B_i)
\le\ell_{12}.
}
\tag{A29}
\]
For a joint original nearoptimizer this becomes
\[
\ell_i=I(E_1:E_2)+I(E_i:B_{3-i}\mid B_i)+o(n).
\tag{A30}
\]
This explains precisely why a small global logical-reference leakage does not imply small leakage for the local marginals. It isolates the internal block information that a lawful local reoptimization must deal with. The finite inequality A29 uses the actual measured \(\ell_{12}\), not an unknown convergence modulus; using A30 as a quantitative fusion tail would nonetheless be circular.

## A9. Global decoupling controls conditioning effects in the environments, but not their correlations

For any tripartite state \(RE_1E_2\),
\[
I(E_1:E_2\mid R)-I(E_1:E_2)
=I(R:E_1E_2)-I(R:E_1)-I(R:E_2).
\tag{A31}
\]
Every term on the right is between zero and \(\ell_{12}=I(R:E_1E_2)\). Hence
\[
\left|I(E_1:E_2\mid R)-I(E_1:E_2)\right|\le\ell_{12}.
\tag{A32}
\]
Actual complementary degradation then bounds this difference by \(\ell_{p,p}\) at every coordinate pair \(u,v\le p\). On original joint nearoptimizers, conditioning on the logical reference changes these environment correlations only by \(o(n)\). It does NOT force \(I(E_1:E_2)=o(n)\).

## A10. Counterfactual and failure boundary

If the input is a product, then \(c=0\); all three positive measures vanish, A1 has \(\Xi=0\), and the cross-block response is identically zero. This is an exact check.

If the input on \(A_n\otimes A_n\) is a pure maximally entangled state of dimension \(d_n\), then \(R\) is trivial, \(S(\tau)=0\), \(t_{12}=0\), but
\[
c=2\log_2d_n=2n-O(\log n).
\tag{A33}
\]
The Bob measures \(\mu_B\) and \(\mu_{B\mid R}\) agree exactly and can each have extensive total mass, cancelling in the full-reference mixed response. This is a lawful full-singlet example. It refutes any claim that \(\ell_{12}=0\) alone forces sublinear cross-block correlation mass. At positive capacity it is not an original nearoptimizer; the additional entropy-rate constraint cannot be omitted.

## A11. Abstract boundary marginals and folding do not determine the diagonal credit

This paragraph is an ABSTRACT measure example, not a physical input or a capacity counterexample. It isolates which information a proof based only on one-dimensional boundary marginals and A21 would lose.

Choose a monotone noise coordinate \(x\in(0,1)\) in which folding becomes \(x\mapsto1-x\); such a coordinate exists because \(g\) is a decreasing involution. For example, in probability variables,
\[
x(p)=\frac{p+3/4-f(p)}{3/2},\qquad x(f(p))=1-x(p).
\tag{A34}
\]
Partition \((0,1)\) into four quarter intervals \(J_i\). For a permutation \(\pi\) of four letters define a positive probability measure with density
\[
\frac{d\mu_\pi}{dx\,dy}=4\sum_{i=1}^4\mathbf1_{J_i}(x)\mathbf1_{J_{\pi(i)}}(y).
\tag{A35}
\]
Every \(\mu_\pi\) has EXACTLY uniform one-dimensional marginals. Define \(\mu_E=(1-x,1-y)_*\mu_\pi\); then A21 holds with equality, and all acquisition marginals are also uniform.

Take first \(\pi_0=(1,2,3,4)\) and second \(\pi_1=(1,3,4,2)\), in one-line notation. At the abstract operating coordinate \(x=y=1/4\), both survival tails equal \(3/4\). Their reflected acquisition CDFs differ:
\[
\begin{array}{c|c|c|c}
&\mu_B((1/4,1]^2)&\mu_E((0,1/4]^2)&1-2M+2H\\\hline
\pi_0&3/4&1/4&0\\
\pi_1&3/4&0&-1/2.
\end{array}
\tag{A36}
\]
At \(x=y=3/8\), the first measure has \(M=9/16,H=5/16,\Xi=1/2\), whereas the second has \(M=1/2,H=1/8,\Xi=1/4\). Thus even a positive diagonal credit is not fixed by these same boundary marginals and saturated generic folding.

The difference survives smooth marginal-preserving approximation: convolve both cell densities on the unit torus with a positive smooth approximate identity in each coordinate. Uniform marginals and normalization are preserved exactly. Choose reflected acquisition measures as before, so A21 remains equality. The densities converge in \(L^1\), hence every displayed quadrant probability converges and the strictly separated credits persist. Therefore the cell discontinuity is not the source of ambiguity.

The example does not assert that either measure triple satisfies all physical full-reference conditions or is realizable by actual \(K_n\). Any physical conclusion must use those missing constraints. The standard-library script `certify_response_rectangles.py` checks all displayed probabilities by rational cell integration.

## A11b. Actual full-purification mixed rectangles have both signs

This is a finite TWO-PHYSICAL-QUBIT example, not a singlet-nearoptimal counterexample. Let
\[
\tau_{12}=\tfrac12(|00\rangle\langle00|+|11\rangle\langle11|),
\qquad |\psi\rangle_{R12}=\tfrac1{\sqrt2}(|000\rangle+|111\rangle).
\tag{A37}
\]
The reference is a full purification. Write \(x=e^{-s},y=e^{-t}\). After local depolarizing channels, the \(RB_1B_2\) matrix has diagonal entries
\[
\rho_{r,b_1,b_2;r,b_1,b_2}
=\tfrac18[1+(-1)^{r+b_1}x][1+(-1)^{r+b_2}y],
\]
and its only off-diagonal pair is between \(000\) and \(111\), with entry \(xy/2\). Its eigenvalues are
\[
\left\{
a+xy/2,\ a-xy/2,\ b,b,\ c,c,\ d,d
\right\},
\quad
\begin{cases}
a=(1+x)(1+y)/8,\\
b=(1+x)(1-y)/8,\\
c=(1-x)(1+y)/8,\\
d=(1-x)(1-y)/8.
\end{cases}
\tag{A38}
\]
The Bob marginal has entropy \(1+h_2((1+xy)/2)\); \(S(R)=1\). Therefore its exact full-reference mutual information is
\[
F(x,y)=2+h_2((1+xy)/2)-H(a+xy/2,a-xy/2,b,b,c,c,d,d).
\tag{A39}
\]
For retention endpoints \(x_0>x_1\), define the increasing-noise mixed rectangle
\[
\mathcal R(x_0,x_1)=F(x_0,x_0)-2F(x_0,x_1)+F(x_1,x_1).
\tag{A40}
\]
Exact rational log intervals certify
\[
-0.007233782560<\mathcal R(9/10,4/5)<-0.007233782559,
\tag{A41}
\]
\[
0.000010441751<\mathcal R(7/10,17/25)<0.000010441752.
\tag{A42}
\]
All four operating probabilities are inside \((0,1/4)\): the first rectangle uses \(p=3/40,3/20\), and the second uses \(p=9/40,6/25\). This rules out a universal sign for the full-reference mixed response even with a full pure reference and the actual qubit depolarizing family. It does not rule out extra sign statements for actual singlet nearoptimizers.

Certificate: `certify_response_rectangles.py` uses only `fractions.Fraction`. For a rational \(u\in[1,2]\), it bounds
\[
\ln u=2\sum_{k=0}^{N-1}\frac{z^{2k+1}}{2k+1}+r_N,
\quad z=\frac{u-1}{u+1},
\quad0\le r_N\le\frac{2z^{2N+1}}{(2N+1)(1-z^2)}.
\]
Every positive rational eigenvalue is first scaled by a power of two into this range, and interval arithmetic also encloses the division by \(\ln2\). With \(N=64\), the script verifies A41--A42 using rational comparisons; displayed decimal rounding is not the proof.

Independent D subsequently produced the stronger-domain full-reference certificate on actual \(A_4\otimes A_4\): `../audit/certify_reference_rectangle.py`, with proof and scope in D's branch. The generic two-qubit certificate here remains a separate simple analytic check, not the strongest actual-domain result and not a capacity or nearoptimality certificate.

## A12. What these results do and do not close

A3--A17 turn a vague two-parameter response into positive finite measures with physical bath-CMI rectangle masses and fixed normalization. A19--A27 give exact complementary folding constraints. A28--A30 isolate the local-reference enlargement cost, retaining all quantum conditioning. Together these are a mechanism and a sharply specified comparison problem.

They do NOT bound the optimum over all such physical measures, and A21 alone is not a complete characterization of which measures actual singlet inputs realize. No explicit sublinear \(r_I(n,\eta)\) for buffered tensorization is proved here. In particular, a proof must still use more actual singlet weighted-operator structure to connect the internal terms in A29 to lawful externally reoptimized local inputs, and must separately control the larger \(A_{2n}\) fusion domain. The final tight rate stays OPEN.
