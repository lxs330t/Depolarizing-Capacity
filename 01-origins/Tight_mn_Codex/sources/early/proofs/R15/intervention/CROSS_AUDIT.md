# C independent audit of other branches

This is a mathematical scope audit, not evidence from agreement between models.

## D Bell complement and folding: PASS within stated scope

Read `audit/PROOFS.md` D1–D11 and executed `python3 research_round15/audit/verify_bell_stdlib.py`: every operator-basis and polynomial identity passed. Also reconstructed the two Bell partial traces by hand:

For |psi_e>=(sigma_e tensor I)|Phi>,
Tr_2 |psi_e><psi_f|=sigma_e sigma_f/2, while Tr_1 gives (sigma_f sigma_e)^T/2. The complement coefficient is Tr(sigma_f sigma_e X). The two identity/Pauli pairs contribute +2 alpha beta in both marginals. The two ordered nonidentity pairs have the phases cancel in the first marginal (+2 beta^2) and square to minus in the second (-2 beta^2). This independently fixes the possibly delicate sign of the conjugate clone. The first marginal is actual N_(f(p)) as a linear map on the complete Pauli basis; the second is kappa X^T+(1-kappa)Tr(X)I/2 with kappa=2beta(alpha-beta).

The amplitude transformation ((alpha+3beta)/2,(alpha-beta)/2) squares exactly to identity on the normalized positive quadrant, proving the involution without inverse-square-root ambiguity. At p=1/4 the channels coincide, so the fixed point is physically antidegradable. D does not replace the whole complement by this one clone: the positive CMI term is retained in D21–D25.

The six-outcome POVM formula in D43 is trace preserving: sum_(a,s) (I+s sigma_a)/6=I. Its output on the Bloch basis gives (X^T+Tr(X)I)/3. Thus the EB claim for 0<=kappa<=1/3 is constructive, not based on an unproved PPT implication. Its EB marginal may have extensive conditional information with the retained clone; no contradiction with its absence of quantum capacity is inferred.

## D opposite distinguishability defects and area law: PASS within stated scope

For q>=p coordinatewise in [0,3/4], the sequential dilation makes the old whole environment a channel output from the new whole environment, with the same reference input I/2^L transported. Consequently D_E(q)>=D_E(p), while Bob data processing gives D_B(q)<=D_B(p). Subtraction of the exact full-reference entropy identity gives 0<=ell_q-ell_p<=Delta H. The entropy-coordinate Lipschitz property gives an a.e. derivative, and the noiseless/replacer endpoint values fix its area. This is all-input, but does not fix where the area lies or classify realizable curves. No standalone tightness claim follows.

## B/D shared signed-defect comparison: PASS after checking primary input

Read Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum7:1102(2023), full primary PDF, especially Theorem6 on PDF pages6–7, https://quantum-journal.org/papers/q-2023-09-07-1102/pdf/ . Branch web ref turn720view0. It supplies the positive real-line integral with kernel w(t)=1/(|t|(t-1)^2), in natural-log convention. The trace corrections cancel in a TP defect; converting to bits introduces the common factor1/ln2.

Under a sigma<=rho<=b sigma, the pencil X_t=(1-t)rho+t sigma is positive on [-a/(1-a),b/(b-1)]. Off that interval the kernel ratio on swapping rho,sigma is

    w(1-t)/w(t)=|t-1|/|t| in [1/b,1/a].

The same nonnegative trace-norm contraction defect v(t) is used in both integrals. This proves (1/b)G(rho,sigma)<=G(sigma,rho)<=(1/a)G(rho,sigma), and crucially avoids subtracting unrelated lower bounds. Endpoint a=1 or b=1 forces equality of the trace-one states.

The CP-order bounds for one actual depolarizing site follow by subtracting the four Pauli coefficients:

    N_p-(4p/3)T=(1-4p/3)id,
    4(1-p)T-N_p=(1-4p/3)sum_(a=1)^3 Ad_sigma_a.

They hold with arbitrary ancillas. For sigma=T_j omega and T=Tr_R, the forward relative-entropy defect is precisely I(R:B_j|B_neqj). Adding the reverse defect yields D39 with constants 1+1/[4(1-p)] and 1+3/(4p). Supports coincide at p>0 by the CP sandwich, even if the passive marginal is singular. The constants are uniform on any fixed compact p interval inside (0,1/4), and independent of n or reference dimension. This is a sound full-reference local response inequality; summing it still leaves the nontrivial global conditional-information comparison OPEN.

No errors requiring a correction were found in these stated claims. This audit does not independently certify every earlier historical operational reduction, every paper theorem, or the missing final capacity comparison.

## A fixed-error memory lower bound and exact memory cost: PASS with scope distinction

Read A8 in `mechanism/PROOFS.md`. Its product Omega4 family is lawful inside A_(4M); after the actual paid three-site filters, success Bell-pair count for the TRUE state is binomial Bin(M,s), s=(4p/3)^3. A cq state with quantum dimension D has Schmidt number at most D, and every local-instrument branch preserves that upper bound. The maximum overlap with a d-dimensional maximally entangled pair is at most D/d, from |Tr A|<=sqrt(rank A)||A||_2. Thus the candidate's acceptance probability after selecting K>=k0 is at most D/2^k0 without assuming its flag law is binomial. The true acceptance is at least 1-exp(-alpha^2 sM/2), giving the stated half-trace-distance lower bound. The final entangled test need not be LOCC; any test is permitted to witness trace distance. This is a universal full-state-simulation obstruction, not a one-way communication protocol or nearmax converse counterexample.

A also proposed the exact channel-generation cost D_min=max_{j:m_(n-k,j)>0}m_(k,j). The scope is an encoder starting from the original lawful logical input, followed by a decoder generating E_S, with arbitrary classical memory and a D-dimensional quantum memory. It is NOT an upper bound on deterministic compression of an already-given noisy environment E_S.

The lower bound is sound: for the full Omega_n purification, R:Q_S has sector probabilities m_(k,j)m_(n-k,j)/d_n. Locally selecting j and measuring the R-side remaining multiplicity leaves a maximally entangled pair of dimension m_(k,j), tensor an independent carrier. Hence its Schmidt number is at least every allowed m_(k,j); the explicit sector decomposition attains the maximum as an upper bound. The actual full-positive Pauli complement has the same Schmidt number by an invertible local congruence and tensoring an independent mixed carrier. A D-dimensional cq memory followed by a local decoder cannot exceed Schmidt number D.

For the matching upper bound on channel generation, first trace the original physical complement of S, Schur-transform S, retain j classically and M_(k,j) in a common D-dimensional register, then let the decoder restore the maximally mixed SU(2) carrier and apply the genuine N_p^c on S. This reconstructs the joint reference/environment map, not merely its marginal. The distinction about where the encoder begins is necessary; the probabilistic inverse filter does not imply a deterministic E_S-to-small-memory compression.
