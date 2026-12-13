# A20 cross-audit record

- Agent D independently checked the score-mixing signs, support/domination bounds, aggregate Donald identity and the `15/4 log_2 e` coefficient in the summable center-cost tail: PASS.
- Agent D independently audited TheoremA20.2 and equationsA20.24–30: PASS. The first-variation terms cancel at a common mean, and the product-center residual has the stated Xi signs. The second local steering credit must be retained.
- A independently checked D's fixed-noise extensive-drift construction: `t(omega_4)>=1-8h_4(p)>=57/64` for `0<p<=1/1024`, hence `a_(4m)>=57(4m)/256`. Pure tests have score zero. A noted the sharper one-sided bound `Psi<=D_A<=3log(n+1)` for the drift lower bound.
- A checked B's raw-Xi noise monotonicity and C's hybrid conditional-entropy/noise-transport signs against the actual Stinespring/receiver degradation identities: consistent. These checks do not supply the unproved gain-tail comparison.
- `verify_soft_center.py` and `verify_common_mean.py` both PASS. The former uses the actual K4 and a parameter in the inherited analytically certified `a4=0` interval; the latter is a generic noncommuting identity check. Neither numerical diagnostic is a full-block proof or a new capacity bound.

OPEN: conditioned quantum-memory comparison, signed cumulative center transport and effective actual G tail.
