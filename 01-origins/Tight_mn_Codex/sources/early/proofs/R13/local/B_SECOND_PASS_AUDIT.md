# Independent C audit of B/SECOND_PASS.md

Scope: actual complement preservation theorem, canonical-purification calculation with fixed actual marginals, extensive defect on all positive-score nearoptimizers, and signed stationary-face remainder. This is an independent mathematical check, not external peer review.

## 1. Preservation theorem

PASS. The displayed complement Φ(X)=M(X⊗I_B)M† is correctly indexed. Strict Choi positivity gives injective M. Restricting to supp σ⊗B preserves injectivity and Tr_B M†M=I on the compressed support. The two spaces in the definition V=(Φσ)^{-1/2}M(√σ⊗I) have the same dimension; VV†=I on supp Φσ therefore also gives V†V=I on its domain. Functional calculus then gives f(V(X⊗I)V†)=V(f(X)⊗I)V†.

The trace reduction does not assume H=M†M commutes with σ or X. Cyclicity first produces Tr H[(√σ f(X)√σ)⊗I]; partial trace gives Tr √σ f(X)√σ=Tr σ f(X). Thus the maximal-f equality is exact even for noncommuting pairs. For arbitrary quantum reference R, the same argument applies to I_R⊗M, with any support subspace of RA and its compression, not just a product RA support.

The D_max equality also passes: positivity of MZM† is equivalent to positivity of Z on the domain because M has a left inverse. None of these equalities entails physical recovery or preservation of the Umegaki divergence. The text makes that distinction.

## 2. Fixed-marginal canonical-purification value

PASS. The reference product is explicitly τ^T⊗τ before the map and τ^T⊗Φτ afterward. It is not optimized over another environmental state. For ψ_τ=Σ_i√λ_i|ii⟩,

\[
\langle\psi_\tau|(\tau^T\otimes\tau)^{-1}|\psi_\tau\rangle
=\sum_i\lambda_i/(\lambda_i\lambda_i)=\sum_i\lambda_i^{-1}.
\]

The rank-one relative operator has that sole eigenvalue κ; Xlog X=(logκ)X, and Tr σX=1. Therefore its maximal BS divergence is logκ. The same κ is the D_max value. For a flat rank-D state this is 2logD. These formulas use the full true reference and actual output marginals; their p-independence for p>0 is an algebraic fact about this divergence, not a capacity assertion.

## 3. All-positive-score defect and actual interval

PASS. Jensen gives logΣλ_i^{-1}=logΣλ_i2^{2log(1/λ_i)}≥2S(τ). Subtracting δ=(S−t)/2 gives at least (3S+t)/2≥2t, since S≥t. Therefore an ε-nearoptimizer with a_L≥cL has defect at least 2cL−2ε. This applies to every such nearoptimizer, including any that satisfy the spectral cleanup and all actual stationarity conditions.

The concrete source bound was checked against B24–B25 in entropy/PROOFS.md: for a rank-two flat physical singlet input at L=6, random-unitary entropy concavity and environment dephasing give t≥1−12h_4(p). On p≤1/4096, h_4(p)≤p log(3e/p)≤log(9·4096)/4096<1/256. Hence t>61/64. Product singlets embed in the full 6m-site singlet space, so a_{6m}>61m/64 and the defect exceeds 61m/32−2ε uniformly on the stated compact interval.

## 4. Signed remainder and limitations

PASS. With c=hatD−D and exact preservation hatD_E=hatD_A, one obtains D_A−D_E=c_E−c_A. If the input pair commutes, c_A=0. For a flat input reference this gives D_E=D_A−c_E and the support-stationary score remainder becomes 3D_A−2D_B−2c_E, with the displayed signs.

The face-optimality inequality is explicitly a necessary and sufficient condition after inserting support stationarity, not a new comparison theorem. The branch rules out replacing the Umegaki quantity by the **specified fixed-marginal maximal divergence with sublinear additive error** on positive-rate nearoptimizers. It does not rule out estimating an extensive discrepancy and paying it with local optimization slack, nor all BKM/logarithmic methods.

Overall verdict: PASS for the audited claims and quantifiers. No effective bound on G_n or new final capacity interval follows from this obstruction alone.
