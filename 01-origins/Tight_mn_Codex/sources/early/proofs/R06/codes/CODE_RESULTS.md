# Round6 coding/variational results and proof status

## Strict results

1. `COMPLETE_FUSION_BOUNDARY.md` and
   `certify_complete_fusion_boundary.py`: complete singlet K_n has exact
   replacement component `beta_n=(4/15)^n+n(11/15)(4/15)^(n-1)`, giving
   `Ic<=k epsilon-beta S`. Complete K8 has `k=19`; all nonpure input with
   `epsilon<=2^-38` has negative T2. The full 196-input K8^2 domain has the
   corresponding radius `2^-76`. Fusion pinching can strictly lower T2.
2. `MAXMIXED_EXACT_ENTROPY.md` and
   `certify_k8_maxmixed_entropy.py`: complete I14/14 has strictly certified
   `Ic=-.21324864779692740215...`, `T2=-4.23385221765145891174...`.
3. `NON_AD_PRIVATE_ACTIVATION.md`, `certify_j1_nonconvex.py`, and
   `j1_nonconvex_input.json`: exact rational rank2 family proves normalized
   spin1 branch Ic nonconvex, so that branch is NOT antidegradable. Binary
   mixed-ensemble private information exceeds `.00228516` bits. Explicit
   external 4-dimensional 50% erasure assistance yields Ic above `.00114258`
   bits. Neither conclusion is a lower bound for the original physical model.
   Any physical flagged identity/selfcomplementary/replacer enhancement of
   this branch needs net identity-minus-erasure weight `q-e>.0398`.
4. `GAIN_LOSS_MECHANISM.md` and
   `certify_branch_private_compensation.py`: on the SAME exact ensemble,
   full K8 private gap is strictly negative, in
   `[-.002196788749189,-.002196581623360]`, because spin2/3/4 losses
   overcompensate spin0/1 gains. Normalized spin0 T2 is itself nonconvex.
   These are one-ensemble results; no universal compensation is proved.

The strict scripts use integer link kernels from the fusion workstream.
Exact interval certificates separate floating eigensystem PROPOSALS from
exact residual/Gram/logarithm arithmetic. The independent audit workstream
reviewed the proofs and independently reran the sign certificates.

## Numerical discovery only

- `search_full_k8.py`: full 14-input complex factor parameterization, ranks
  2,3,4,7,14, both Ic and T2. Twenty starts reached pure inputs. Roundoff
  positives below `2e-11` have vanishing input entropy and are not witnesses.
- `search_k8_ratio.py`: thirty Ic/S searches. Best fullrank solution is the
  maximally mixed state, ratio `-.056009658191...`. Best rank2 returned
  ratio approximately `-.05927232`, with substantial fusion-sector coherence.
- `search_k8_branches.py`: fifteen starts for each normalized spin1/spin2
  branch. No positive ordinary Ic witness found; some spin1 runs converge
  to a negative rank2 interior local maximum. This nonconvexity led to the
  strict finite-ensemble theorem above. Negative searches do not prove AD.
- `search_full_private_gap.py`: thirty binary mixed-ensemble private-gap
  searches on FULL K8 found no positive nontrivial witness. Near-collinear
  pure components give roundoff positive gaps at `1e-12`; these are discarded.
- `search_j1_privacy_ratio.py`: thirty normalized spin1 private/input-Holevo
  ratio searches return a frontier near `.04973583`, larger than the strict
  witness lower bound `.0398`. This improved numerical value is NOT certified
  and is not used in any theorem.
- `probe_actual_joint_activation.py`: explicit rank2 input in the actual
  196-dimensional K8^2 domain, with second block restricted to V4 tensor V4,
  gives Ic about `-.06211711`, T2 about `-1.12423422`; unoptimized Gamma is
  about `+2.21432620`, while the optimized net contribution remains negative.
  No auxiliary channel is present in this probe.

Independent replacement-form physical checks at ranks1/2/3 agree with the
Schur evaluator to `5.4e-15`. The full complex objective gradient agrees with
a finite directional derivative to `1.3e-10`. Both are consistency checks,
not all-input sign certificates.

## What remains open

`a8=0`, ordinary maxIc(K8)=0, tilted two-use a8=tilde a8=0, all-block H,
and original tight one-way LOCC rate remain unproved. Original rate endpoints
are unchanged. The new obstruction shows that treating every nonzero-spin
branch as antidegradable is invalid; exact weighted compensation or a richer
comparison is required.
