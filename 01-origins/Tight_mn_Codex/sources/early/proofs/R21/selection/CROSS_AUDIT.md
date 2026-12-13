# A21 independent cross-audit

Date: 2026-10-22. This record concerns analytic verification, not a numerical capacity certificate.

## Incoming independent audit of A

Agent D independently checked the whole-tree direct-sum relative-entropy identity, first-crossing antichain proof for the time-uniform Dmax bound, and its fractional moment. D confirmed that no changing-length noisy-channel-prefix telescope is silently assumed.

D also checked A21.3: both comparator marginals are exactly optimizing local inputs; the score correction lies between minus one and three times the input mutual information; the refactorization logarithm identity is exact; and the actual low-noise singlet lower bound implies the displayed linear cross term. For n>=256, the constants give 87n/256>=n/4. The test input is pure and not jointly nearoptimal. The comparison input is near 2a_n, not certified near b_n. These limitations are part of the result.

## Outgoing analytic audit of C

Independently read `research_round21/scale/PROOFS.md` and checked the following deductions.

1. The canonical entropy formula is t(rho)-t(omega)=D_A+2D_E-2D_B. Data processing bounds this between -D_A and 3D_A. The resulting optimizer shuffle-loss comparison has absolute remainder at most 8 log_2(d_n) exp[-t/(n-1)]. No monotonicity of the signed score is inferred from separate entropy contractions.
2. The mixing time t_n=(n-1) ln n leaves remainder at most 8 per block, hence the dyadic sum of these remainders is at most 8/n. This is a regularization identity with an explicit boundary, not a bound on the unknown relative-loss sum.
3. The all-optimizer extensive-loss proof uses I(R:B^m)<=m[2-h_4(p)]. The one-use objective is concave as S(B)+S(B|E), Pauli averaging gives the maximally mixed input, and the standard conditional-information chain bounds the product-channel objective. For p>=1/8 and p<1/4, h_4(p)>5/8; the exact check 7^7<2^20 proves the endpoint inequality. The stated even-n>=1024 constants pass. It follows that individual local/joint shuffle losses can be extensive, although their difference is the target.

## Primary-source normalization check for C's imported cMLSI

Li Gao and Cambyse Rouze, *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146v3, primary full PDF:

https://arxiv.org/pdf/2102.04146

Actually checked Eq. (2), Proposition 7.3 and Example 7.4, including their generator normalization. Their entropy-decay convention is exp(-alpha t), without an extra factor of two. Example 7.4 uses

\[
 L^{RT}=\frac12\sum_{i\ne j}(\operatorname{Ad}_{S_{ij}}-\mathrm{id})
 =\sum_{i<j}(\operatorname{Ad}_{S_{ij}}-\mathrm{id}),
\]

and supplies complete MLSI at least n/2. C's normalized generator divides this by binom(n,2), giving at least 1/(n-1), exactly as used. Proposition 7.3 transfers the group inequality through an arbitrary unitary representation, with an untouched quantum memory. Thus restriction to the irreducible complete singlet representation does not require the full tensor power to contain every group irreducible representation. The complete inequality tensorizes as required for two independent block shuffles.

The primary-source normalization and all preceding algebra pass. This audit does not supply the missing signed entropy-production comparison or external reoptimization estimate.

## Outgoing independent audit of B hard-parity amplification

Read `research_round21/kernel/HARD_PARITY.md`, B21.47-B21.64. The entire proof passes independently. In particular:

- The hard parity projector is normalized by 1+z^k; its single-module marginal moves by the stated delta_k. The input entropy identity retains the correct positive k Tr delta log(alpha) correction.
- Exact face stationarity is valid on the optimizer support, including for a singular ambient whole-bath state, because all supported perturbations remain dominated above and below by alpha and their output supports are fixed.
- The actual replacement component of K(alpha Z) is cz I/d, since alpha Z need not be traceless. Keeping it gives the correct bound q<=1-c(1-z^2)<1. The exact noncommuting Bob chi-square is (q^k-z^(2k))/(1+z^k)^2.
- The explicit even repetition length makes |z|^k and q^k at most 1/16; 17^6<2 times 16^6 gives strict gain greater than 1/2. The legal module-product singlet embedding and strict finite-size rate gap follow.
- The optional entropy-envelope inverse and greedy two-bin eigenvalue partition correctly remove the unknown optimizing spectrum from the sufficient repetition count, provided a certified positive score lower bound L is given.

The proof does not imply G_m>0 at k=2 or an effective upper gain tail. Qualitative nonattainment of positive regularized rate at finite block length also follows by other known capacity arguments; the valuable explicit content here is a legal same-score parity amplifier.

## Outgoing independent audit of C low-noise fallback

Read `research_round21/scale/LOW_NOISE_FALLBACK.md`, especially F5-F13 and the later preferred F13a-F13d. Reexpanded the degrading-error polynomial directly: its coefficients, positivity lower bound 44/9, rationalization bound 16p^(5/2)/3, and the final 12p^2 constant for p<=1/64 are correct. The rank-one trace/Pauli functional diamond estimates and all Holevo signs pass.

Primary sources independently opened and checked:

- Leditzky, Leung and Smith, arXiv:1705.04335v3, Theorem 6: the displayed four-dimensional-environment capacity error uses the full diamond-distance parameter, with its required half-distance entropy arguments. https://arxiv.org/pdf/1705.04335
- Sutter, Scholz, Winter and Renner, arXiv:1412.0980v3, Eq. (5), Lemma 3.3 and Theorem 3.4(ii): the preferred U_M is a concave conditional-entropy optimization. Pauli invariance gives its optimizer I/2, hence U_M=1-H_4(s), and the remaining error is C_0(e)=2e+(1+e/2)h_2(e/(2+e)). https://arxiv.org/pdf/1412.0980

The specialization is valid but does not solve the fixed-positive-noise tail. Its elementary finite-singlet lower benchmark retains an H_4(p) residual. An O(p^2 log(1/p)) residual with explicit finite n requires the separately stated effective hashing/singlet achievability input.
