# B20 independent checks of common interfaces

## Root: same-input joint/marginal positive-measure order

The identity sent by root is correct. In a pure full-reference actual two-block experiment, varying only one physical qubit `Q` in block1 while all other noise is fixed, let `C1=B1 without Q`. The full purifier for the local marginal is `R A2`, which after the actual isometry of block2 is `R B2 E2`. Thus

`F_L(lambda)=I(R B2 E2:Q_lambda|C1)` and
`F_J(lambda)=I(R:Q_lambda|C1 B2)`.

The chain rule first on `B2`, then on `R`, then on `E2` gives

`F_L-F_J=I(B2:Q_lambda|C1)+I(E2:Q_lambda|R C1 B2)`.

Each term is a local attenuation with its own fixed, fully quantum conditioning system, so each has a positive common measure supported in `[-3,1]`. Compact moment determinacy implies `nu_L=nu_J+nu_cross`, with `nu_cross>=0`. The score expansion gives `Xi(lambda)-Xi(0)=2(F_J-F_L)`, with the correct negative sign. This agrees independently with B20.29's monotonicity under increasing actual noise.

Exact scope: the local comparator is the marginal of the SAME input and its full purifier includes the other input; it is not a separately optimized external local code. This order cannot be transferred to an external optimizer without a new center/deficit argument.

## C20.1a: actual positive-noise conditional modular bound

Read `research_round20/scale/PROOFS.md`, Section C20.2a. The proof is valid as stated. Its order bounds share the reference `I_Q tensor rho_C`; commutation is unnecessary because the operator logarithm is monotone. Restriction to `Q tensor supp rho_C` is faithful for positive noise. The derivative of the actual Pauli mixture is a difference of two channel outputs, so its half trace norm is at most one. The bound on conditional log oscillation is `log2(3/u)`.

The resulting `4n delta log2(3/r)` score modulus is correct. The `8n` (rather than a triangle-inequality `16n`) modulus for `G_n` correctly uses that both optimized `a_n` and `b_n` are monotone decreasing under noise. The proof does not invoke rotating canonical bath supports or a reference-dimension continuity bound.

The derivative bound also yields B20.28b for a changing quantum conditioning system. It does not imply a multiplicative CMI relation, nor a block-length gain tail.

## D20 independent checks received

D independently verified B20.11's integrated constants; B20.21--24's full-rank interior-zero witness, including its exact `47/64` input positivity and Pinsker factor; B20.19's sharp mass bound; and B20.25--28's true-fresh-bath signed identity. These are checks of specified formulas, not an audit of an unproved gain-tail claim. Effective actual `G_n` tail remains OPEN.

## Common-bath chain and target-block transport

Root proposed the full target-chain cancellation, independently derived in B20.28c--f. D audited the chain identity, the once-only `2S(F)` bound, the interior `4|C| delta log2(3/r)` bound with no target-chain multiplier, and the target-block lower factor `c_minus^m`. D specifically checked that the strict one-site UPPER factor must not be multiplied: the unchanged part `I(V:Q_-j|C)` prevents this. The two-block order (target block first, conditioning block second) preserves one actual compatible dilation. The theorem does not compare different optimizing inputs and does not prove the physical buffered `b_n` premise.

The executable now also verifies a noncommuting full-rank `2x2x2x2` common-chain example and the target-block lower factor. All floating checks pass; the universal statements rest on the displayed analytic chain-rule proofs.
