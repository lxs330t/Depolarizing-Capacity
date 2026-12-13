# Round 9: actual-noise common-code bridge

## Frozen model
Even n>=4. N(X)=4/5 X+(1/15)sum_{a=x,y,z} sigma_a X sigma_a.
A_n=M_{n,0}, d_n=Cat_{n/2}; K_n=N^{tensor n} Ad_{V_n}. All logs base 2.
For a purified input, delta=I(R:E); t_K=S(input)-2 delta=2 I_c-S(input).
a_n=max all input t; b_n=max all nonzero flat-code projectors t.
Joint input is A_n tensor A_n, NOT full A_{2n}.
F_n=max_P t_{K_n^2}(P/rank P)-2 b_n.
G_n=max_tau t_{K_n^2}(tau)-2 a_n.
Original objective: uniform effective sublinear G_n bound with summable normalized geometric tail, ideally O(sqrt(n log(n+1))).

## Round 8 dependencies, not new discoveries
See research_round8/report/round8.tex and branch proof files.
central k0=round(n/5), K_n^0=exact-k0 error channel, b_n^0 its flat optimum, F_n^0 its two-copy flat deficit.
|G_n-F_n^0| <=96 sqrt(n)+6 log(n+1).
Code generation benchmark C_n(p) <= b_n+A_s(n) for p=n^{-s}, fixed integer s, A_s explicit O_s(sqrt(n)log^2(n+1)).
Positive flat t gives generation log M>=t-16 and squared fidelity>=15/64.
This is entanglement GENERATION with arbitrary pure reference/input state, not assumed flat transmission.
No independently reproducible positive-rate seed for this precise noise was supplied in Round 8. All padding relying on one is conditional.

## Single common target, still OPEN
For every nonzero P subset A_n^2 with D=rank P, find L_P<=I(R:E0F0), and legal local flat Q1,Q2, such that
2 L_P+t_{K_n^0}(pi_Q1)+t_{K_n^0}(pi_Q2)>=log D-h(n),
with explicit effectively geometrically summable h(n)/n.
Equivalent sufficient split via an explicit structural quantity u(P):
 log D-2 L_P<=u(P)+r_B(n),
 t(Q1)+t(Q2)>=u(P)-r_C(n).
u(P) must not just rename unknown leakage, capacity, or the same optimization.

## Operational sufficient alternative
For every actual joint flat P construct two local GENERATION schemes with squared F_i>=n^{-s} and sum log M_i>=t_{K_n^2}(pi_P)-ell(n).
Then F_n<=ell(n)+2A_s(n).
Substate generates ONE joint code, not this half-block comparison.
Legal Bob test Q_RB>=0 has Tr_R Q=I_B/M. Arbitrary RE spectral tests are not decoders.

## Research requirements
Search primary literature broadly first. Verify hypotheses, resource models, withdrawn/corrected status. Cite exact theorem/section and URL in branch notes.
Deliver complete mathematical derivations, distinguish inherited/known, new adaptation, proved here, conjectural, and counterexample-to-method.
No fixed low-order evidence, covariance-only arguments, illegal averaging of P, or hypothetical positive seed as established fact.
Counterexample to H needs joint lower versus true local upper. Fixed-n positive gain does not refute existence of a constant at the desired scale.
Investigate stronger obstruction if no bound: do not spend round merely renaming target or making another exact dictionary.
Each branch owns its directory; do not modify Round 8. Record assumptions, errors, and a strict validation script if useful.
Root will audit dependencies, assemble final report, and classify what remains open.
