# A small Kraus representation suffices for every fixed-state degradation cost

This observation corrects a possible interpretation of the K32 to K64
continuation. A general channel from dimension eight to dimension eight can
have Choi rank sixty-four. Nevertheless, K32 is already sufficient for every
cost attainable in the present fixed-state degradation optimization.

**Proposition.** Let \(\sigma_{AX}\) be fixed, with finite dimensions
\(a=|A|\), \(x=|X|\), and let \(D:X\to E\), \(e=|E|\), be any CPTP map.
There is another CPTP map \(D'\) with at most
\[
\boxed{\left\lfloor\sqrt{x^2+a^2e^2}\right\rfloor}
\]
Kraus operators, such that
\[
(\operatorname{id}_A\otimes D')(\sigma_{AX})
=(\operatorname{id}_A\otimes D)(\sigma_{AX}).\tag{1}
\]
The bound can be reduced by accounting for linearly dependent constraints;
the displayed bound already suffices here.

**Proof.** Fix the right side \(Y_{AE}\) of (1). Use an input-first
unnormalized Choi matrix \(J\) for maps \(X\to E\). Consider the set
\[
\mathcal F_Y=\{J\succeq0:
\operatorname{Tr}_EJ=I_X,
(\operatorname{id}_A\otimes D_J)(\sigma_{AX})=Y_{AE}\}.
\]
It is nonempty, convex and compact: positivity and TP imply
\(\operatorname{Tr}J=x\), hence boundedness. It therefore has an extreme
point \(J_*\). The TP and output-matching equalities impose at most
\(m=x^2+a^2e^2\) real linear equations, since the matrices constrained are
Hermitian of sizes \(x\) and \(ae\), respectively.

Suppose \(r=\operatorname{rank}J_*\) and \(r^2>m\). Let \(Q\) be an
isometry onto the support of \(J_*\). The real vector space of Hermitian
\(r\times r\) matrices has dimension \(r^2\), so there is a nonzero
Hermitian \(H\) such that \(QHQ^\dagger\) has zero TP constraint and zero
output-matching constraint. Since \(J_*\) is positive definite on its
support, both
\[
J_*+tQHQ^\dagger,\qquad J_*-tQHQ^\dagger
\]
are positive for sufficiently small \(t>0\). They are distinct points of
\(\mathcal F_Y\) with average \(J_*\), contradicting extremality. Thus
\(r^2\le m\). The Choi rank equals the minimum number of Kraus operators,
which proves the claim. \(\square\)

For the present parent, \(a=2\), \(x=e=8\), giving
\[
r\le\lfloor\sqrt{64+256}\rfloor=17.
\]
The fixed-state approximate-degradation cost is
\[
C(D)=S(\sigma_X)-S(D(\sigma_X))
+\epsilon_D\log_2(e^2-1)+h_2(\epsilon_D),
\]
\[
\epsilon_D=\tfrac12\|\sigma_{AE}-
(\operatorname{id}_A\otimes D)(\sigma_{AX})\|_1.
\]
Both \(\epsilon_D\) and \(D(\sigma_X)=\operatorname{Tr}_A Y\) depend only
on \(Y\). Therefore \(C(D')=C(D)\) exactly. This preserves every point in
the attainable cost set, not merely an optimizer of the trace-distance
subproblem. The same argument applies to any objective or constraint that
depends only on this composed Choi image.

Thus a degrading Stinespring parameterization with K32 contains a
representation of every attainable cost at fixed \(\sigma\). Increasing K
to sixty-four can still change numerical conditioning and the optimization
landscape, but it does not enlarge the global cost set. In contrast,
increasing the **parent purification rank** R from four to eight changes
\(\sigma\) itself and genuinely enlarges the feasible extension set.

Since the same bound seventeen holds uniformly for every admissible
\(\sigma\) in these dimensions, taking the joint infimum over parent
states does not alter this conclusion. The full F4/R8 state-degradation
optimization already has a cost-equivalent representation with K17.
Finding it constructively is a separate numerical rank-reduction problem;
merely truncating small eigenvalues of an arbitrary degrading Choi matrix
need not preserve the required image \(Y\).

The argument is the standard support-perturbation/extreme-point rank
reduction principle applied directly to this problem; no novelty claim for
the general SDP rank principle is made. The target-specific consequence is
that the newly observed capacity improvement should be attributed to R,
not to a presumed need for all sixty-four degrading Kraus operators.

Background sources: M.-D. Choi, *Completely positive linear maps on complex
matrices*, Linear Algebra and its Applications 10 (1975), 285--290,
https://doi.org/10.1016/0024-3795(75)90075-0; G. Pataki, *On the Rank of
Extreme Matrices in Semidefinite Programs and the Multiplicity of Optimal
Eigenvalues*, Mathematics of Operations Research 23 (1998), 339--358,
https://doi.org/10.1287/moor.23.2.339. The complex-Hermitian dimension count
\(r^2\) needed here has been proved explicitly above, rather than borrowing
the real-symmetric \(r(r+1)/2\) count.
