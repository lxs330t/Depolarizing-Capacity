# Round 27: localized coherent cuts

Read `REPORT.zh.md` for all definitions and proofs. Main new conclusion:
arbitrary efficient coherent bath cuts on k actual noise sites have a
common price/external-reoptimization budget

    average branch regret + price <= original regret + 3 k + 11 log2(k+1).

The proof constructs legal full-singlet comparison inputs. It uses a sharper
carrier-completion lemma whose loss is log2(2s+1), including the actual noise
on all appended spins. Same-experiment histories are charged by the union of
their actual physical supports rather than tree depth.

The effective vanishing tail of the full optimized G_n is **not proved**.
The remaining joint branch curvature and the existence of sufficiently
effective low-cost cuts are explicit in equations (27.44)-(27.45).

Reproduce floating diagnostics from this directory:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verification/verify_localized_cuts.py
```

Numerical checks are not interval certificates and do not optimize a_n, b_n,
G_n, or the capacity. Analytic all-block results are established in the report.
No claim of literature priority is made.
