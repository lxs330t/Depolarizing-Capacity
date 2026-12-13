# Round 6 entropy lead: proved results and boundaries

## Main positive results

1. **All-even conditional information expansion** (`EVEN_DERIVATIVE_DEFICITS.md`, Sections 1-2). For a binary involutive dephasing family F(t)=I(R:Delta_t(A)|M), arbitrary quantum R,M, F(t)=F(0)+sum_{k>=1}c_k t^{2k}, c_k>=0. Every positive partial sum gives an exact lower bound on the quadratic interpolation deficit.
2. **Dimension-free nonlinear dephasing stability** (joint root/audit/entropy derivation; same note Section 5; final sharper function owned by root). With C=F(1)-F(0) in [0,1] and J_t=t²F(1)+(1-t²)F(0)-F(t), J_t>=(ln2)² t²(1-t²) C³/3. Exact negative-trace gap integral and bathtub argument; J_t=0 iff C=0. Weighted aggregation requires the actual hybrid memories; no entropy-relative lower bound for sum C_i is inferred.
3. **Exact conditional tensorization correction** (`CONDITIONAL_TENSORIZATION_CORRECTION.md`). Trace-preserving commuting-square expectations satisfy L1+L2-L0=k_RM-k_M, where both k's are nonnegative ordinary tensorization/relative-entropy DPI gaps. Each k has a recovery distance bound k>=||rho-Recovery(rho)||1²/(4ln2). The subtractive marginal k_M cannot be removed.
4. **Pure-state all-three-Pauli nonlinear modulus** (`THREE_PAULI_RARE_PRIOR_OBSTRUCTION.md`, final section). For pure RMA and qubit A, Ctot>=2/[3ln2] [f^{-1}(I(R:A|M))]² with f(e)=2e+(1+e)h2(e/(1+e)). Pauli tomography, Pinsker and Winter conditional entropy continuity prove it, uniformly in dim R,M. Does not directly apply to mixed receiver hybrids.
5. **Self-complementary middle flags** (`SELF_COMPLEMENTARY_FLAG_PAIRING.md`). Rank-one classical flags can be replaced by arbitrary self-complementary branches in the scalar pairing theorem. A specified AD map gives such a physical enhancement. The stronger classical-conditional Singleton refinement is not automatically inherited.

## Rigorous obstructions

- Pure three-qubit GHZ-in-Y state has both complementary X/Z conditional losses zero while I(R:A|M)=1. Tensor powers make the missed marginal correction extensive.
- Full-rank two-qubit weak cq states have J_t=Theta(r^4) but dephasing coherence information C=Theta(r²). Uniform LINEAR J>=kappa C is impossible, even with a positive spectral floor.
- Three-Pauli tomography does NOT restore linear coercivity: a rare-prior pure three-qubit family with u=(2,3,6)/7 has sum_j C_j / I(R:A|M) <32/[7 log2(1/p)] ->0.
- The dimension/factor amplification obstruction for QUADRATIC stability applies to SUMS of product/hybrid deficits, not to one binary-involution family. Scope corrected after audit.

## Strict certificate

`certify_conditional_corrections.py`, requires sympy, uses exact arithmetic and symbolic eigenvalues only. PASS. Verifies all three-qubit spectra, exact CMI, commuting-square maps, marginal correction, entropy Taylor coefficients, rational series envelope factors, and three-Pauli rare-prior rational probabilities/log bounds.

Independent audit has passed the exact correction, all-even analytic expansion, weak cq barrier, and three-Pauli linear obstruction. Pure nonlinear modulus and its sixth-power combined-deficit constant also independently passed audit.

## Discovery-only files

`explore_conditional_complementarity.py` and its npz are numerical discovery only; the final GHZ counterexample is independently exact. `explore_simple_symmetric_extension.py` only rejects one elementary extension ansatz in floating screening. It does not establish non-AD. No numerical output is a proof of all-state positivity.

## Scope / original target

No all-block H, complete K8 tilted-zero, or new original-capacity endpoint is claimed by the entropy lead. A next valid proof must connect these actual conditional deficits to optimized marginal slack, while retaining quantum environments and the marginal tensorization correction. The rare-prior obstruction shows why a linear shortcut cannot supply that connection.

## Primary sources actually opened

- Frenkel 2208.12194v4, Theorem 7 (from Round 5, used precisely at every even order).
- Bardet--Capel--Rouze 2001.07981v3, conditional expectations and approximate tensorization constants.
- Junge--Renner--Sutter--Wilde--Winter 1509.07127v3, Theorem 2.1, Remark 2.2, Corollary 4.1.
- Fawzi--Renner 1410.0664, local recovery for specified conditioning system.
- Berta et al. 0909.0950, quantum-memory uncertainty (context, self-contained commuting-square proof used).
- Winter 1507.07775v6, Lemma 2, dimension-A-only conditional entropy continuity.
- Myhr--Lutkenhaus 0812.3667, output symmetric extension versus antidegradability (context, no channel AD inference).
- Hirche--Reeb 1706.09752 (abstract inspected), quantum information-combining bounds: a sharp quantum Mrs Gerber statement must not be silently treated as established.

Root-citable web refs available from this agent: 202view0 (2001.07981 PDF), 202view1 (1509.07127 PDF), 202view2 (1410.0664 PDF), 211academia17 (0909.0950), 221view0 (1507.07775 PDF), 219academia19 (0812.3667), 216academia22 (1706.09752). Root must open sources before final citations under tool instructions.
