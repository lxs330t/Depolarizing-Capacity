# Rate-focused code construction, round 2

Conventions: total Pauli error q=1/5, eta=11/15. The operational target is
one-way distillable entanglement of the depolarizing Choi state, equivalently
unassisted depolarizing quantum capacity. Every numerical number below is
labelled until an integer-interval certificate finishes.

## Completed primary exact certificate

The primary fresh integer-interval run completed successfully at M=750:

    Ic_cut >= 36919749912123740968715049 / 1298074214633706907132624082305024
           = 2.8441940758018852e-8 bits (display),
    Ic_cut > 28/1000000000 bits,
    Q(D_1/5) > 7/187500000000 = 3.7333333333333334e-11 qubits/use.

The full postprocessed-channel enclosure is
[2.8441940758018852e-8,3.058662853527129e-8]. The excluded spin mass is
2.0721453260022997e-13, and all 135 retained sectors pass. The fresh run
took about 374 seconds with three worker processes. This improves the
previous displayed strict guarantee 2e-12 by a factor 18 2/3; comparing
the actual rational lower endpoints per physical qubit gives a factor
about 14.15. These are improvements of certified lower bounds, not a
claim of capacity growth or global code optimality. The separate no-cache fresh audit also completed successfully, in about
560 seconds with two workers; its exact rational lower endpoint is identical.
See finite_spin_free_750_certificate_audit.json and
../audit/finite_spin_fresh_comparison.json.

## New exact input and finite-block construction

`comb_witness_free_CV_frozen.json` contains an explicit rank-two input
purification with nonnegative integer amplitudes. Row 0 occupies Dicke
numbers n=0 mod 3; row 1 occupies n=1 mod 3. Let a[r,n] be those integers,
Z=sum a[r,n]^2, and

    |Psi_M> = Z^(-1/2) sum_{r,n} a[r,n] |r>_R |D_n^M>.

The input is omega_M=Tr_R |Psi_M><Psi_M|. K=90 and the CPTP output photon
cutoff is D=135. The integer payload, not any optimizer parameter, defines
this exact state. The finite input is explicit; the asymptotic rate then uses
the coherent-information coding theorem. We do not provide an efficient
asymptotic decoder or a finite-error end-to-end distillation circuit.

The input was discovered by replacing the four-parameter Gaussian envelope
with 61 separately optimized positive amplitudes. The floating search and
its analytic gradient are discovery aids, not accepted proof steps. Its CV
limit candidate is Ic about 4.8054e-8 bits, versus 1.5944e-8 for the earlier
Gaussian-envelope input.

Direct numerical finite-spin calculations for this fixed exact input are:

| M | Ic, numerical bits | Ic/M, numerical qubits/use |
|---:|---:|---:|
| 400 | 1.3187939e-8 | 3.2969848e-11 |
| 500 | 2.0357678e-8 | 4.0715356e-11 |
| 600 | 2.5082028e-8 | 4.1803380e-11 |
| 750 | 2.9762727e-8 | 3.9683635e-11 |
| 1500 | 3.8993992e-8 | 2.5995995e-11 |
| 3000 | 4.3545192e-8 | 1.4515064e-11 |

These values come from the direct finite-spin multipole engine; they are not
Gaussian-limit rates. They show why the rate optimum and positivity-threshold
optimum differ. The tested rate peak moved from about M=1500 to M=600 after
amplitude optimization; this does not establish the global best block size.

The completed primary fresh exact run is `finite_spin_free_750_certificate.json`.
A short fresh-run entry point fixes the exact input hash and all audited
parameters (and exposes no checkpoint-read option):

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python research_round2/codes/verify_rate_750.py --jobs 3
```

The equivalent full-parameter command follows. The command
is, from the archive/workspace root:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python research_round2/codes/certify_finite_spin_rate.py --M 750 --P 500 --kmax 350 --jobs 3 --input research_round2/codes/comb_witness_free_CV_frozen.json --target 28/1000000000 --out research_round2/codes/finite_spin_free_750_certificate.json
```

Both primary and independent audit JSON files now have status=complete and
verified=true, establishing Ic>28e-9 and hence Q>28e-9/750. The reported enclosure upper endpoint
is for the postprocessed channel only; it is not an upper bound on the
untruncated depolarizing coherent information. Do not use --resume for an
independent audit. The separate audit output must have a separate --out
filename. Checkpoints are optimization conveniences, not external evidence.

The verifier is a parameterized copy of the previously reviewed exact
finite-spin verifier. Changes are input and target parameters, output
metadata, and a hash-separated checkpoint directory. Square-root,
multipole-recurrence, omitted-order, spectrum, entropy, and omitted-sector
bounds are unchanged. The first P=400 attempt correctly rejected low-spin-sector
intervals as too wide; P=500 resolves this without enlarging the spectral
radius or changing the acceptance logic. `certify_cv_comb.py` supplies exactly the prior checked
spectral and rational-log routines; its standalone main is not needed.
The earlier fixed-input M=1500 certification was paused once a much stronger
input was discovered. Its running JSON/checkpoints do not constitute a result.

## Exact position in the extension slack tradeoff

Let hatN:A->BF be the exact degradable extension, u=Q(hatN), and define

    A_M = M u - Ic(omega_M,hatN^tensor M),
    Z_M = Ic(omega_M,hatN^tensor M) - Ic(omega_M,N^tensor M).

These are the same quantities as the full slack decomposition: A_M is the
sum of marginal optimization losses and the total-correlation degradation
loss; Z_M=I(R:F^M|B^M). For every rank-r input,

    0 <= Ic(omega_M,hatN^tensor M) <= S(omega_M) <= log2 r.

The first inequality follows from concavity of coherent information for a
degradable channel and its value zero on pure inputs; the second is
Araki-Lieb/data processing. Consequently,

    u-log2(r)/M <= A_M/M <= u,
    0 <= Z_M/M <= 2 log2(r)/M.

For a positive-Ic input, the last upper bound improves to log2(r)/M.
Our rank-two M=750 code therefore lies near the endpoint alpha=u:

    alpha in [u-1/750,u].

No numerical many-body extension entropy calculation is required for this
location. The single-marginal diagnostic in `code_tradeoff_marginals.json`
is valid but substantially weaker.

More generally, any growing single symmetric block has input dimension M+1,
so Ic/M <= log2(M+1)/M -> 0. A fixed-rank or polynomial-rank bosonic limit
converges to (alpha,Z/M)=(u,0), not to an interior rate-maximizing tradeoff
point. This does not invalidate finite-block coding: repeating a good fixed
block and applying the coherent-information coding theorem gives positive
asymptotic rate. The sharper condition is entropy: any input family with S(omega_M)=o(M)
has the same endpoint limit, even without a rank bound. A rate-preserving
CV embedding at extensive block size must retain extensive logical entropy
and consequently exponentially many logical dimensions (for example appropriate
multiplicity spaces or a growing number of modes).

Conversely a good asymptotic quantum code of rate r has input entropy
about Mr and both Ic values about Mr, so its leakage Z_M/M vanishes at
alpha=u-r. The zero-leakage-axis characterization is proved independently
in `../entropy/zero_leakage_axis.md`. A universal leakage contraction
Z_M >= lambda Ic_hat with lambda>0 is therefore impossible once Q>0.

## Other explorations and limits

`residue_scan.json` records Gaussian shared-envelope tests for mod-2 through
mod-6 encodings, including rank 3 and rank 4. Within that restricted ansatz,
none improved the mod-3 rank-two code. This is not a rank-reduction theorem.
`free_amplitudes_M1500.json` records direct finite-spin amplitude optimization;
it improved that block's numerical Ic slightly but did not outperform the
shorter fixed new input on per-qubit rate.

The analytic-gradient optimizers regularize floating tiny eigenvalues and
can have inaccurate gradients in nearly null spaces; this may hurt their
search but cannot certify a false sign, because no optimizer gradient is
used in the exact verifier. Global optimality of any of these searches is
not established.
