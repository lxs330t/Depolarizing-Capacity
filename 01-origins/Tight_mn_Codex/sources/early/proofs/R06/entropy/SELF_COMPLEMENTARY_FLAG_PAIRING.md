# Pairing extends to a self-complementary middle branch

This note supports the proposed full-fusion antidegradable-branch route. The pairing theorem below is proved. Antidegradability of the K8 j=1,2 branches is NOT established here.

## 1. A self-complementary flag can replace a classical rank-one flag

Let the input A have arbitrary finite dimension. Let C:A->B_C have a Stinespring isometry W:A->B_C E_C and suppose its complement is isometrically equivalent to C. Identify the two output supports using that isometry. No classicality, entanglement-breaking, or rank-one Kraus assumption is made.

Define an input-independently flagged channel Khat with:

- probability a: identity Q to receiver and constant environment;
- probability c: C to receiver and C^c to environment;
- probability e: constant receiver E and identity to environment.

Assume a>=e and a+c+e=1. For a tensor input tau on l copies, purify it with R. Fix middle-branch positions C (now a set, distinct from the channel notation), and let Q,E partition the remaining positions. The state of R A_Q A_E B_C E_C after applying the middle isometries is pure. Put

\[
f_{C,Q}=S(A_Q B_C)-S(A_E E_C).
\]

Because the product middle channels are self-complementary, exchanging all their B_C and E_C outputs leaves the relevant marginal entropies unchanged. Thus swapping Q and E sends f to -f. More explicitly,

\[
f_{C,E}=S(A_E B_C)-S(A_Q E_C)
       =S(A_E E_C)-S(A_Q B_C)=-f_{C,Q}.                    \tag{1}
\]

Global purity gives S(A_E E_C)=S(R A_Q B_C), and Araki--Lieb gives

\[
f_{C,Q}=S(A_Q B_C)-S(R A_Q B_C)\le S(R)=S(\tau).             \tag{2}
\]

The usual Q/E flag pairing now uses only (1),(2). For Z_i in {+1,0,-1} with probabilities (a,c,e), let g_l=Pr(sum Z_i>0)-Pr(sum Z_i<0). Then, for every entangled tensor input,

\[
\boxed{I_c(\tau,\widehat K^{\otimes l})\le g_l S(\tau).}     \tag{3}
\]

For fixed Q,E the stronger exact pairing loss is

\[
S(\tau)-f_{C,Q}=I(R:A_E E_C),                              \tag{4}
\]

obtained by conditional-entropy duality in the pure global state. The full pairing slack is the positive weighted sum of (4). Unlike the rank-one-classical case, E_C is quantum and no outcome conditioning purifies R A_Q A_E. Therefore the Singleton refinement in audit/SINGLETON_PAIRING_LOSS.md cannot be imported without an additional proof.

## 2. An antidegradable channel has a self-complementary physical enhancement

Let M:A->B be antidegradable, with genuine complement M^c:A->E and a specified CPTP antidegrading map D:E->B satisfying M=D composed with M^c. Define

\[
C(\rho)=\frac12 M(\rho)\oplus\frac12 M^c(\rho).
\]

A Stinespring dilation coherently copies a fair branch flag to receiver and environment, placing the original B,E outputs on opposite sides in the two branches. Its complement is

\[
C^c(\rho)=\frac12 M^c(\rho)\oplus\frac12 M(\rho),
\]

which is isometrically equivalent to C by swapping the branch labels. Receiver postprocessing acts as the identity on the M branch and D on the M^c branch; both produce M. Thus M is a physical postprocessing of the self-complementary C, and (3) may be used after replacing normalized AD branches by these enhancements.

An NPT Choi matrix does not preclude antidegradability. Negative coherent information for one input does not prove antidegradability. A CPTP D or, equivalently, an output-symmetric positive Choi extension is required.

## 3. K8 branch screening and its limited meaning

From the exact normalized Choi spectra, maxmixed input gives floating values

    Ic(Phi_1,I_14/14) = -0.23864228613963867,
    Ic(Phi_2,I_14/14) = -1.7260117214577457.

The largest uniformly extractable completely depolarizing branch, determined by d_B lambda_min(J_unormalized), has weights approximately 0.00804465446248 and 0.0233738723933. These are far below 1/2, so the simple erasure/replacer sufficient AD construction does not apply.

For normalized J_RB with rho_R=I/14 and rho_B=I/d_B the elementary symmetric extension ansatz

\[
\Omega_{RBB'}=J_{RB}\otimes I_{B'}/d_B
             +J_{RB'}\otimes I_B/d_B
             -I_R\otimes I_B\otimes I_{B'}/(14d_B^2)
\]

has the correct two marginals but is not positive for these kernels in floating screening: minimum eigenvalues are approximately -8.9642e-5 (j1) and -1.7022e-4 (j2). This only rejects this particular ansatz. It is not a certificate of nonextendibility or non-AD. The exploratory script is explicitly labeled nonproof.

A covariance-reduced extension should preserve the full S8 representation and output-swap symmetry. Qubit-output AD characterizations do not apply because the branch output dimensions are 28 and 20.

## Primary reference

Myhr and Lutkenhaus, Spectrum conditions for symmetric extendible states, arXiv:0812.3667 (2009), Lemma 5, identifies antidegradability with output symmetric extension of the Choi state. https://arxiv.org/abs/0812.3667
