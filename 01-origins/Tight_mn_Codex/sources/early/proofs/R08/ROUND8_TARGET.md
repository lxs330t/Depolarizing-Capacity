# Round 8 frozen target, 2026-10-19

Physical channel N(X)=4X/5+(1/15)sum_a sigma_a X sigma_a, eta=11/15,
replacement beta=4/15, total nonidentity Pauli error q=1/5.
Alice->Bob one-way LOCC, vanishing global error. K_n is the COMPLETE
singlet encoder V_n followed by N^tensor n. No K4 tensor plateau project.
All entropies are base2, ln is natural log. Genuine Stinespring environment.

For any input, delta=I(R:E), T2=2Ic-S=S-2delta.
a_n=max_allinputs T2, b_n=max_nonzero_projectors Q T2(Q/TrQ,K_n).
Round7 PROVED 0<=a_n-b_n<=c_d<=log2(1+ln d), d=Cat_(n/2).
F_n=max_joint_flat T2-2b_n obeys
F_n-2c_d <= G_n <= F_n+c_(d^2), G_n=max_alljoint T2-2a_n.
R*=sup m/n=Q(N)=lim a_n/n=lim b_n/n is inherited, not reproved.
No numerical endpoint improvement last round. H and tight numeric rate open.

Main all-code target, even n:
for every nonzero joint code projector P<=P_n0 tensor P_n0, D=rank P,
delta_P >= [log2 D-2b_n-h_0(n)]/2.
h_0 should be EXPLICIT, capacity-independent, and Dini-summable after
honest fusion-length shifts; sqrt(n log(n+1)) is sufficient, not necessary.
Round7 conditional theorem also accepts Cn^alpha(alpha<1) or
Cn/log^p(n+1)(p>1). Qualitative G_n=o(n) ALREADY KNOWN, not progress.

Joint reference Gram Omega_P=Omega_REF, sigma_P=I_R/D tensor Omega_EF.
For Hermitian H on supp sigma define
W_P(H)=Tr Omega_P H-log2 Tr exp(ln sigma_P+(ln2)H)<=delta_P.
Shared constructive sufficient goal:
2 W_P(H_P)+T2(pi_Q1,K_n)+T2(pi_Q2,K_n)>=log2D-h_0(n)
for two LEGAL local flat code projectors Q1,Q2.
Need explicit witness/partition estimates, not H=logOmega-logsigma
followed by an unproved bound. All blocks must come from SAME P.

Actual Pauli dilation: W=sum_P sqrt(w_P) P U tensor |P>,
w_P=(4/5)^(L-|P|)(1/15)^|P|. Full reference Gram uses
U^dag Q^dag P U, not just scalar traces. Full Pauli dephase kills ALL leakage.
Single-site singlet privacy I(R:E_i)=0. delta=TC(E|R)-TC(E).
Highrank singlet codes can hide from every |S|<=L/200 environment.
Actual highrank codes have kappa=I(E:F|R)-I(E:F)<-3n/1024, with
NEGATIVE T2; not H counterexamples. Unwhitened weighted KL epsilon is
automatically exponential small on all T2>=0 candidates; cannot use as entropy.
Conditional eta^2-CMI contraction fails with arbitrary quantum memory.
Erasure-copy postprocessing alone has a method-rate barrier 787/7500
(NOT actual depolarizing achievability).

Actual memory dictionary (Round7):
delta=beta(2S-M)+Z, Z>=0,
T2=-S/15+(8/15)M-2Z,
Gamma=I(A:C)/15+(8/15)Delta M-2Delta Z.
Local purifiers include opposite logical block; joint purifier is R.
Each Z>=0 does not fix sign of Delta Z.

Root candidate to investigate: coarse pinching of environment by Pauli
weight k (L+1 projections), unlike full error-label dephasing, costs
<=log2(L+1) in delta; rank- and reference-independent. After pinching
the weight flag has input-independent Bin(L,1/5) law and each conditional
channel is the uniform exactly-k Pauli-error channel. For joint halves
pinch separately (n+1)^2 blocks. Prove all constants and benchmark
effects; this may permit microcanonical variational witnesses while retaining
exponential within-weight coherences. Do not call a Gaussian law of k an
all-code Gaussian-channel approximation.

Tasks begin with broad PRIMARY literature search, including outside QIT.
Deliver detailed formula proofs, explicit quantifiers/constants, actual-vs-model
separation, reproducible strict checks. Keep proved/conditional/numeric/open
status. Proofs are research drafts until independently audited.
Directories: witness (A), entropy (B), comparison (C), adversarial (D);
root owns root/literature/report/package. Do not edit old rounds.
