# Uniform pure-boundary exclusion for the complete fusion channel

Status: analytic theorem with standard-library exact rational certificate. The
result applies to the entire complete singlet input, including all fusion
sectors and coherences. It is a boundary theorem; no global sign or capacity
claim follows. The technique is a quantitative version of the entropic
singularity / perturbative coherent-information literature, not a claim of
bibliographic novelty.

## 1. Objects and exact replacement component

Let `n` be an even positive number, `V_n` an isometry from the COMPLETE
spin-zero multiplicity into `n` qubits, and
\[
 \mathcal N(X)=aX+b\operatorname{Tr}(X)I_2/2,
 \qquad a=11/15,\ b=4/15,
 \qquad K_n=\mathcal N^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\]
All entropy logarithms below are base two. `K_n` denotes the full physical
receiver channel; Schur-factor compression preserves coherent information as
proved separately in the fusion workstream.

For every operator `X` on the logical input, spin zero implies
\[
 U^{\otimes n}V_nX V_n^\dagger U^{\dagger\otimes n}
 =V_nX V_n^\dagger \quad(U\in SU(2)).
\]
Taking the one-site marginal and invoking irreducibility of the spin-1/2
representation gives
\[
 \operatorname{Tr}_{\bar i}(V_nXV_n^\dagger)
 =\operatorname{Tr}(X)I_2/2.                                      \tag{1}
\]
This is an operator identity, including non-Hermitian and offdiagonal `X`;
one can either use Schur's lemma directly or extend the Hermitian statement
by linearity.

Expand the tensor product using the replacement map `R_2`:
\[
 K_n(X)=\sum_{T\subseteq[n]}a^{|T|}b^{n-|T|}
 \left[\operatorname{Tr}_{\bar T}(V_nXV_n^\dagger)
 \otimes(I_2/2)_{\bar T}^{\otimes(n-|T|)}\right].                  \tag{2}
\]
Site order in each summand is restored by the corresponding permutation.
For `|T|=0,1`, (1) makes the summand exactly the full replacement channel
\(\mathcal R_d(X)=\operatorname{Tr}(X)I_d/d\), `d=2^n`. Consequently
\[
 \boxed{K_n=\beta_n\mathcal R_{2^n}+(1-\beta_n)M_n,\qquad
 \beta_n=b^n+na b^{n-1},}                                       \tag{3}
\]
where `M_n` is CPTP: it is the normalized sum of the remaining explicitly CP,
trace-preserving summands in (2). In particular
\[
 K_n(\rho)\succeq\beta_n I_d/d.                                \tag{4}
\]
No input fusion measurement was made, and no coherence was discarded.

## 2. General replacement-minorization lemma

Let `K=beta R_d+(1-beta)M` be any channel from an arbitrary finite input
space, with `0<beta<1`. For every input density matrix `rho`, set
\(\epsilon=1-\lambda_{\max}(\rho)\). If `beta/d>=2^{-k}` for an integer `k`,
then
\[
 \boxed{I_c(\rho,K)\le k\epsilon-\beta S(\rho).}                 \tag{5}
\]
The complement is a genuine Stinespring complement throughout.

Proof. Use a pure spectral ensemble
\(\rho=\sum_j\lambda_j\psi_j\), with `lambda_0=1-epsilon`. For pure input,
receiver and environment entropies agree, so
\[
 I_c(\rho,K)=\chi(\{\lambda_j,K(\psi_j)\})
             -\chi(\{\lambda_j,K^c(\psi_j)\})=\chi_B-\chi_E.   \tag{6}
\]
Construct a Stinespring isometry for the mixture (3), placing its two Kraus
families in orthogonal environment flag spaces. Measuring that environment
flag is a valid CPTP map on the actual complement. Its output channel is
\[
 \beta\mathcal R_d^c\ \oplus\ (1-\beta)M^c.
\]
The mixture weights are input-independent; hence Holevo monotonicity gives
\[
 \chi_E\ge\beta\chi_{\mathcal R_d^c}+(1-\beta)\chi_{M^c}
 \ge\beta S(\rho).                                            \tag{7}
\]
For completeness, a replacement dilation can send `X` unchanged into an
environment tensor factor and prepare a maximally entangled state on receiver
and a second environment factor. Thus its complement is isometrically
`X -> X tensor I_d/d`; for a pure spectral ensemble its Holevo quantity is
exactly `S(rho)`. Equation (7) does NOT give Bob an artificial branch flag.

Let `B_j=K(psi_j)`. Donald's identity for relative entropy with reference
`B_0` yields
\[
 \chi_B=\sum_j\lambda_jD(B_j\Vert B_0)-D(K(\rho)\Vert B_0)
 \le\sum_{j>0}\lambda_jD(B_j\Vert B_0).                       \tag{8}
\]
By (4), `B_0>=2^{-k}I`, and therefore
\[
 D(B_j\Vert B_0)=-S(B_j)-\operatorname{Tr}B_j\log_2B_0\le k.
\]
It follows that `chi_B<=k epsilon`. Combining this with (6),(7) proves (5).
The proof handles every input rank, spectral degeneracy and coherent
perturbation direction.

## 3. Complete K8 conclusions

For `n=8`,
\[
 \beta_8={1507328\over2562890625}=0.0005881359061118732\ldots,
 \qquad {\beta_8\over256}>2^{-19}.
\]
Consequently, for every `rho` on the FULL 14-dimensional singlet input,
\[
 \boxed{I_c(\rho,K_8)\le19\epsilon-\beta_8S(\rho),}
 \quad
 \boxed{T_2(\rho,K_8)\le38\epsilon-(1+2\beta_8)S(\rho).}       \tag{9}
\]
For `epsilon>0`, the spectrum gives
\[
 S(\rho)=h_2(\epsilon)+\epsilon H(\lambda_{>0}/\epsilon)
 \ge\epsilon\log_2(1/\epsilon).                              \tag{10}
\]
Hence
\[
 0<\epsilon\le2^{-38}
 \Longrightarrow T_2(\rho,K_8)\le-2\beta_8S(\rho)<0,           \tag{11}
\]
and the slightly smaller neighborhood gives the stronger convenient bound
\[
 0<\epsilon\le2^{-39}
 \Longrightarrow T_2(\rho,K_8)
 \le-\left({1\over39}+2\beta_8\right)S(\rho)<0.               \tag{12}
\]
For ordinary coherent information,
\[
 0<\epsilon\le2^{-32306}
 \Longrightarrow I_c(\rho,K_8)
 \le-{816493\over82796744531250}S(\rho)<0.                    \tag{13}
\]
This last radius is extremely small. It gives a uniform analytic treatment
of the complete pure boundary, not an effective description of the interior.
For a simpler exponent and larger normalized margin one can use
`epsilon<=2^{-32768}` and coefficient
`697202029/83980800000000`.

## 4. The b=8 two-channel H domain

Equation (3) tensorized gives
\[
 K_8\otimes K_8=\beta_8^2\mathcal R_{65536}
                       +(1-\beta_8^2)M_{8,8},               \tag{14}
\]
with `M_{8,8}` CPTP. Its input is the entire 196-dimensional product of the
complete singlet inputs, including arbitrary entanglement. Since
`beta_8^2/65536>2^{-38}`, for every joint input `tau`, with
`epsilon=1-lambda_max(tau)`,
\[
 I_c(\tau,K_8^{\otimes2})\le38\epsilon-\beta_8^2S(\tau),
\]
\[
 0<\epsilon\le2^{-76}
 \Longrightarrow T_2(\tau,K_8^{\otimes2})
 \le-2\beta_8^2S(\tau)<0.                                    \tag{15}
\]
The radius `2^{-77}` gives normalized margin `1/77+2 beta_8^2`.
For a pure input both objectives are exactly zero.

Equations (11)--(15) provide an explicit compact-interior reduction for a
future global certificate: any strictly positive `T2` witness must lie outside
these neighborhoods. They do not control the remaining input interior, prove
`a_8=0`, establish the full-block H, or improve the original physical rate.

## 5. Literature and applicability

- Siddhu, *Entropic singularities give rise to quantum transmission*, Nature
  Communications 12, 5750 (2021), DOI 10.1038/s41467-021-25954-0. Its mechanism
  is the mismatch of entropy log-singularities at rank-deficient boundary
  outputs. Here the full receiver floor prevents a positive Bob log-singularity,
  while the actual environment has guaranteed information from (7).
- Wu, Ma, Fullwood, *On small perturbations of coherent information*,
  arXiv:2507.16920v2, §§III and supplement. Their general local criteria motivate
  checking the entire rank boundary. Our (5) is derived above independently,
  with a uniform finite radius and without assuming positivity of a local
  perturbative coefficient.

All constants in (3),(9),(11)--(15) are checked exactly by
`certify_complete_fusion_boundary.py`.

## 6. Exact obstruction to discarding fusion coherence

Let `u` be any unit vector in the `j=0` fusion summand of the 4+4 split,
and `v` any unit vector in its `j=2` summand. Set `p=2^{-39}` and
\[
 |\psi_p\rangle=\sqrt{1-p}|u\rangle+\sqrt p|v\rangle,
 \qquad\rho_p=|\psi_p\rangle\langle\psi_p|.
\]
Let `P` pinch away offdiagonal terms between fusion sectors. Then
\[
 \mathcal P(\rho_p)=(1-p)|u\rangle\langle u|+p|v\rangle\langle v|,
 \quad S(\mathcal P\rho_p)=h_2(p)>0.
\]
Purity gives `T2(rho_p,K8)=0`, while (12) gives
\[
 T_2(\mathcal P\rho_p,K_8)
 \le-\left({1\over39}+2\beta_8\right)h_2(p)<0.                \tag{16}
\]
Therefore fusion pinching can strictly DECREASE the objective. In particular
it cannot be assumed without loss of generality that all inputs are fusion
block-diagonal merely by asserting that pinching increases `T2`. This is not
an example of positive `T2`, nor does it disprove that some global maximizer
might separately admit a block-diagonal representative.
