# Round 6: full fusion, exact entropy losses, and optimized net gain

Frozen model: total nonidentity Pauli probability q=1/5,
N(X)=(4/5)X+(1/15)sum_j sigma_j X sigma_j
=(11/15)X+(4/15)Tr(X) I/2. Alice-to-Bob one-way LOCC;
vanishing global error. Original R*=sup m/n remains open, and the
inherited strict endpoints 7/187500000000 < R* < 0.09719 did not improve.

Let V_b encode the COMPLETE spin-zero multiplicity M_(b,0), dim Catalan(b/2),
into b physical qubits. K_b=N^tensor b composed with Ad_(V_b), up to
input-independent spin factors which must be explicitly justified.
For a genuine Stinespring complement, Ic=S(B)-S(E)=I(R:B)-S(input).
T2=2 Ic-S. Pure input always gives Ic=T2=0.

a_b=max_{M_(b,0)} T2; tilde a_b^(2)=max_{M_(b,0)^2} T2(K_b tensor K_b).
Inherited normal form: R*=sup_even_b a_b/b.
For tau_AC and real complementary outputs BD/EF,
Gamma_b=2[I(E:F)-I(B:D)]+I(A:C),
s_b(rho)=a_b-T2(rho,K_b)>=0, and exactly
tilde a_b^(2)-2a_b=max_tau[Gamma_b-s_b(tau_A)-s_b(tau_C)].
Uniform H (unproved): this is <= G sqrt(b log2(b+1)) for explicit G
independent of b and unknown capacity. H implies an explicit finite-window
capacity converse, not a closed-form capacity by itself.

Round-5 facts: arbitrary quantum-memory quadratic efficient-filter bound;
conditional-MI interpolation via fourth-derivative integral; comparison
channel pairing proves T2(tau,K4^ell)<=-S(tau)/140 for 1<=ell<=59.
This is NOT a theorem for complete K_(4ell). Full M_(8,0)=4+9+1 has dim14;
K4^2 covers only its four-dimensional first summand. H at b=8 has
196-dimensional joint input. Complete-RE environment dominance and
variance-dominating signed lifts are ruled out by strict counterexamples.
Ordinary max Ic(K4^2)=0 and Q(K4)=0 remain open.

Focus: construct full K8 and its cross-sector kernels, then develop an
explicit nonnegative information-loss decomposition and saturation/stability
mechanism that controls optimized net gain. Do not silently discard fusion
coherence or assume entropy objectives are concave/convex. Do not infer
all-block H from a finite example. Search primary literature first, including
other areas, and track every applicability condition. Prove detailed formulas;
numeric discoveries are not all-state certificates.

Agent-owned output directories: fusion/, entropy/, codes/, audit/.
Root owns root/, report/, final packaging. Preserve all older rounds.
