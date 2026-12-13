# Root independent audit and finite-verification boundary

This record distinguishes analytic checks from numerical implementation diagnostics. The actual effective gain tail remains OPEN.

## Analytic cross-checks

- A21.1: verified direct-sum logarithms and cancellation on a common instrument tree. The budget cannot be reused for each changing-length physical noise channel. A21.19--23: verified the inverse-q weighting, Holevo sign, and endpoint support-face stationarity; they do not construct the missing comparator.
- B21.1--23: independently derived the exact parity entropy/correlation identities, supported inverse-state metric contraction from a replacer branch, and the noncommuting entropy-versus-chi-square bound. Verified the absence of any inference from a specified flat module to a global optimizer.
- B21.47--67: independently checked the moved marginal, input entropy expansion, fixed-support derivative, exact KKT cancellation, nontraceless replacement contribution, chi-square normalization and constant repetition rounding. The general mixed-state gradient bound follows from order domination and weighted output entropies. Positive finite gap does not prove G_m>0.
- C21.9: read Gao--Rouze primary Prop.7.3/Example7.4 and checked the random-transposition normalization. Rechecked the signed entropy identity and the 8/n dyadic boundary. The separate positive entropy productions are not bounded by their relative difference.
- C low-noise fallback: read both original approximate-degradability sources and checked the polynomial cancellation, error convention and conditional-entropy concavity argument. The result is an application of existing capacity theory and has a nonzero fixed-p residual.
- D21.1: checked the negative-x sign change, continuous density, two probability curvature measures, mean-zero condition and variation bound. This is a stronger actual scalar constraint, not an optimizer comparison.
- D21.2: checked the all-input local erasure formula from complete-singlet one-erasure correction and pair rank-one measurements, plus the trine joint formula. It is a different global channel. D21.3 omits actual realization and fails the new curvature constraint; its scope remains explicitly weaker.
- R21.1--23 received independent A and D audits, both PASS. No deterministic recovery or Umegaki isometry is asserted.

## Independent actual calculations

The root verifier uses a separate physical Pauli-channel implementation and exact spin decomposition, rather than calling agent B's formulas to construct outputs.

1. `verify_complement.py`: four actual K4 noise values, minimal complete bath, extra quantum reference. Complete Dmax and RLD equalities, Kraus convention, heralded recovery and trace-nonincreasing condition pass. Largest observed Dmax residual is about3.1e-12; the analytic theorem is all-dimensional.
2. `verify_parity_full_reference.py`: actual sixteen-spin input, rank-four full reference, all81 spin sectors, all multiplicities retained. All one-module reference marginals are exactly product analytically; diagnostics are below8e-17. Full score and chi-square identities match the independent weighted Gram calculation. No global finite optimizer is certified.
3. `verify_erasure_independent.py`: a different flagged-erasure channel, same complete A4. Enumerates all256 two-module erasure flags using full-reference Schmidt entropies. Joint MI1.508518941463105 agrees with analytic1.508518941463106. Joint legal score0.01703788292621; D's exact rational certificate supplies the rigorous lower bound. Eight arbitrary mixed local states verify the all-state local formula to below4.5e-16.

## An additional independent soft perturbation check

The hard-parity theorem also has a weaker same-marginal corroboration. For any mixed alpha, choose a spectral projector Lambda with u=Tr(alpha Lambda) in(0,1), C=Lambda-uP and X=alpha C. Then v=Tr(alpha C^2)=u(1-u)>0. For k>=2,

\[
\tau_k=\alpha^{\otimes k}+\tfrac12X^{\otimes k}\succeq\tfrac12\alpha^{\otimes k},
\qquad (\tau_k)_i=\alpha.
\]

The scalar inequality (1+x)ln(1+x)-x>=x^2/3 for |x|<=1/2 gives

\[
C_A=D(\tau_k\|\alpha^{\otimes k})\ge v^k/(12\ln2).
\]

The actual replacement coefficient c gives chi-square_B<=(1/4)[(1-c)v]^k and C_B<=chi-square_B/ln2. Thus

\[
t(\tau_k)-kt(\alpha)=C_A-2C_B+2C_E
\ge\frac{v^k}{4\ln2}\left[\frac13-2(1-c)^k\right].
\]

For large finite k this is strictly positive. B independently audited these constants. The hard-parity theorem is stronger: its gain approaches at least one and it has an explicit constant-gain length at an optimizer. Neither construction supplies an effective upper tail.
