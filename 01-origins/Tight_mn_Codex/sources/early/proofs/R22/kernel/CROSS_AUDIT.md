# B22 independent cross-audit

Auditor: kernel branch B. Date: 2026-10-22. These checks are independent
algebraic derivations of the indicated interfaces, not global-optimizer
certificates from floating calculations.

## A22 central-future and Petz interface — PASS

Read `../history/PROOFS.md`, A22.1--A22.5a. Conjugation invariance of the
actual future law implies `P Ad_U=Ad_U P`, although an individual future
word need not commute with the root. Evaluation of the four cq entropies
therefore gives `Q=I(root:future|X)` exactly, with no order correction.
For fair root pinching, `sigma=M_e rho` and

`Q=D(rho||sigma)-D(P rho||P sigma)=C_e(rho)-C_e(P rho)`.

The support bound `rho<=2sigma` makes the relative entropies finite at
singular input. One fixed root's losses telescope to at most one bit along
a true central prefix. That conclusion does not charge an arbitrary
number of newly created roots.

The ordinary Petz map at `(sigma,P)` is root covariant: `sigma`, `P sigma`
and their supported inverses commute with `U`, and `P^dagger` intertwines
it. The map is trace preserving on `supp P sigma`; extending its complement
to a root-invariant state gives a root-covariant CPTP extension. Thus
`M_e R(P rho)=sigma`, and relative-entropy data processing followed by
binary-coherence continuity proves the explicit upper witness.

The sharpened continuity constant

`g(delta)=delta+(1+delta) h2(delta/(1+delta))`

is correct. The convexity defect of binary coherence belongs to the
single interval `[0,h2(mixing probability)]`, so subtraction pays one,
not two, binary mixing terms. Earlier drafts with `2delta` can be improved
to `delta` as in A22's final proof. The Jordan parts need not be cq in the
coherent-sector realization, but they stay within the isometric image
where conditional entropy lies in `[-1,0]`; the convex-defect proof avoids
this potential orientation issue altogether.

For biased roots the shared recovered mean gives
`(1-q)(rho'_0-rho_0)=-q(rho'_1-rho_1)`, hence the full cq trace distance is
exactly `2q d_1`. The loss is at most `min(h2(q),g(2q d_1))`. This need not
be quadratic at a rank boundary.

`verify_birth_geometry.py` independently builds the whole actual minimal
32-dimensional bath for the physical K4 channel and checks A's sharpened
bound on A/B/E at five noise parameters and four positive times. For this
example the root center is the canonical state, so the Petz map for the
self-adjoint central shuffle is exactly `P_t` and the recovered state is
`P_(2t) rho`. These are floating diagnostic confirmations only.

## D22.3 soft-parity all-orders obstruction — PASS

Read `../audit/PROOFS.md`, D22.3, and the exact verifier.
For `zeta_m=2^-m(I+delta X_L^(tensor m))`, every nonempty chosen lazy swap
subset maps to the product canonical input. Thus every nonempty-subset
score loss equals one common physical value `F`. Inclusion-exclusion gives
the exact coefficient `(-1)^(|T|+1)F`, so the raw absolute sum is
`(2^m-1)F`. This is an algebraic identity, independent of any bath
measurement.

The score identity `F=d(delta)+2D_E-2D_B` has the correct signs. With
`delta=1/2`, the actual RLD-mode bound
`D_B<=log2(1+delta^2 q_X(p)^m)` and the exact
`q_X(1/8)=335089375/469635732<3/4` imply `F>1/16` for `m>=8` over
`p in [1/8,1/4)`. Monotonicity of this physical quadratic coefficient in
`p` follows from channel composition and quadratic data processing, with
the same canonical center; it is not an unproved covariance inference.
Padding an exact core by `m=O(log N)` modules gives only an `O(log N)`
score deficit while retaining a polynomially large raw absolute subset
sum. This does not contradict a typical-history average or prove that
`G_n` is large. The physical swap site labels should be read with module
index starting at zero, or shifted to `4i-3,4i-2` with index starting at
one; D was informed of this minor convention.

## D22.6 full uniform-Poisson rare-time obstruction — PASS

Read the complete two-layer statement and rederived it. For a pure actual
input and `a_X=Tr Q_X T_X rho_X`, entropy perturbation gives

`t(P_t rho)=-(a_A+2a_E)t log2(1/t)+b t+o(t)`.

Bob is faithful for every fixed positive noise, so has no newborn term.
Using `P_t P_t=P_(2t)` cancels the logarithm and leaves
`Gamma_sh(t)/t -> 2a_A+4a_E`. Centrality is needed to identify this
mixed entropy difference with the two full-history flag CMI experiment;
it cannot be freely removed for a selected noncentral future.

The lower estimate `a_E>=(4p/3)^n a_A` follows from the restricted full
Choi lower bound on the actual two-dimensional input subspace and the
newborn complement compression. Its cross terms vanish by the support
cut. For n=4, the actual uniform transposition channel acts on the logical
Bloch vector as `diag(0,-1,0)`, so
`a_A=(1+r_y^2)/2>=1/2`. The displayed bound
`lim Gamma_sh/t >=1+2(4p/3)^4` is correct and includes the separately
certified exact-local-optimizer interval. The conservative general
spectral-gap consequence has the stated factor `1/[2(n-1)]`.

All limits take time to zero at fixed n and fixed positive p. At p=0 Bob
itself has support births; the order of the positive-noise and rare-time
limits cannot be exchanged.

## Incoming independent checks of B

Scale branch C independently passed B22.43--B22.59: the Choi
vectorization, lower-triangular orientation, Schur-complement square
diagonal and upper-neighbor covariance recurrence. Both C and A noted an
essential common-filtration qualification: initializing with
`supp(tau+alpha tensor alpha)` makes a strict soft mixture faithful on the
initial support, but individual leading blocks need not be faithful. The
proof file now states this explicitly. D was asked to audit the birth
filtration, logarithmic tail error, and the local-root cat effect theorem;
its final independent review passed all of those claims. D additionally
passed B22.82--B22.91: the efficient-measurement entropy reduction has a
single binary mixing-defect term, the common comparison need not factor
into two local pinchings, the Pinsker endpoint constant `2 sqrt(ln2)/m`
is correct, and the explicit `O(log n/n^2)` dyadic representation error
has the stated coefficients. These checks do not provide an upper bound
for the unknown signed comparison series.
