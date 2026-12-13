# An explicit interior gap for two-way-valid converse hierarchies

Status: proved below using the standard recurrence and hashing protocols. This quantifies a known one-way/two-way distinction; it is **not** a new unassisted-capacity bound or an optimal two-way rate. The compact interval lies strictly inside the parameter regime of the main project. All logarithms are base two.

## 1. The precise theorem and its limitation

Let

\[
\rho_p=(\operatorname{id}\otimes\mathcal N_p)(\Phi_2)
=(1-p)\Phi_{00}+\frac p3(\Phi_{01}+\Phi_{10}+\Phi_{11}),
\]

where `Phi_ab` is the Bell projector for `(I tensor X^a Z^b)|Phi_2>`. Let `D_<->(rho)` denote two-way LOCC distillable entanglement; the project's target is the different quantity `R(p)=D_->(rho_p)=Q(N_p)`.

### Theorem C12.4 (explicit relaxation gap)

For every `0<=p<=1/4`,

\[
D_{\leftrightarrow}(\rho_p)>\frac1{400}.
\tag{P1}
\]

For every

\[
p\in I_*:=\left[\frac{1999}{8000},\frac{19999}{80000}\right]
\Subset(0,1/4),
\]

the inherited no-cloning upper bound gives

\[
R(p)\le1-4p\le\frac1{2000}.
\tag{P2}
\]

Consequently any hierarchy whose every level satisfies

\[
U_s(p)\ge D_{\leftrightarrow}(\rho_p)
\]

obeys

\[
\boxed{\inf_s U_s(p)-R(p)>\frac1{500}
\quad\hbox{for every }p\in I_*.}
\tag{P3}
\]

This applies to a proposed hierarchy **only after checking that it upper-bounds two-way Choi-state distillation**—for example a distillation relaxation allowing all PPT operations. It does not rule out a hierarchy which retains one-way causality and has a separate convergence theorem. It is not correct to infer (P3) merely from the use of an SDP somewhere in a method.

## 2. Primary sources and exact imported protocol facts

The original BBPSSW paper, Bennett, Brassard, Popescu, Schumacher, Smolin and Wootters, *Purification of Noisy Entanglement and Faithful Teleportation via Noisy Channels*, arXiv:quant-ph/9511027v2, Eq. (7) and protocol A1–A3, gives the two-to-one recurrence. Its Eq. (8) and subsequent paragraph identify the hashing yield. https://arxiv.org/pdf/quant-ph/9511027

The full hashing/error-correction treatment is Bennett, DiVincenzo, Smolin and Wootters, *Mixed-state entanglement and quantum error correction*, arXiv:quant-ph/9604024v2. https://arxiv.org/pdf/quant-ph/9604024

Below the recurrence map and all constants are reconstructed directly; the operational hashing theorem `D_->(rho_Bell)>=1-H(Bellweights)` is the standard coding theorem, also used in earlier project rounds. This new note does not import an unverified numerical distillation threshold.

## 3. Reconstructing the recurrence by Bell-error labels

Write a Werner/isotropic Bell distribution as

\[
q_{00}=F,\quad q_{01}=q_{10}=q_{11}=u=(1-F)/3.
\]

Alice and Bob each apply a CNOT from their half of the first pair to their half of the second pair. Up to irrelevant phases, the two Bell labels transform as

\[
(a_1,b_1),(a_2,b_2)
\longmapsto (a_1,b_1\oplus b_2),(a_1\oplus a_2,b_2).
\tag{P4}
\]

They measure both qubits of the second pair in the computational basis and retain the first pair exactly when their results agree, which is the condition `a_1=a_2`. Both parties must know which pairs survived, so this recurrence stage uses two-way communication. Its success probability is

\[
s(F)=(F+u)^2+(2u)^2=F^2+2Fu+5u^2.
\tag{P5}
\]

The retained pair has label `(0,0)` precisely when `a_1=a_2=0` and `b_1=b_2`; this event has unconditioned probability `F^2+u^2`. A bilateral twirl makes the other three Bell weights equal while preserving `F`. Thus

\[
F' =\frac{F^2+u^2}{s(F)}.
\tag{P6}
\]

Each round consumes two input pairs, so its asymptotic survivor fraction is `s(F)/2`. Applying the protocol independently to many groups and retaining a number slightly below its expectation converts the stochastic yield into a deterministic asymptotic rate with abort probability tending to zero by the law of large numbers.

## 4. Two exact rounds at the antidegradability boundary

At `p=1/4`, the initial Bell fidelity is `F_0=3/4`. Substitute in (P5)–(P6):

\[
s_0=\frac{13}{18},\qquad F_1=\frac{41}{52},
\]

\[
s_1=\frac{2305}{3042},\qquad F_2=\frac{1525}{1844},
\qquad e_2:=1-F_2=\frac{319}{1844}<\frac7{40}.
\tag{P7}
\]

The total pair yield after both rounds is

\[
Y=\frac{s_0s_1}{4}=\frac{2305}{16848}
=\frac18+\frac{199}{16848}>\frac18.
\tag{P8}
\]

No irrational numerical entropy has been evaluated in these formulae.

## 5. An elementary certified hashing margin

For `0<x<1`, the inequality `-(1-x)ln(1-x)<=x` yields

\[
h_2(x)\le x\log_2(e/x).
\tag{P9}
\]

The function `x -> h_2(x)+x log_2 3` increases on `[0,3/4]`, since its derivative is `log_2[3(1-x)/x]>=0`. At `x_0=7/40`,

\[
\frac e{x_0}<16,\qquad \log_2 3<\frac85.
\tag{P10}
\]

The second inequality is exactly `3^5=243<256=2^8`. For the first, the exponential series gives

\[
e=1+1+\frac12+\sum_{k\ge3}\frac1{k!}
\le\frac52+\frac16\sum_{j\ge0}4^{-j}
=\frac{49}{18}<\frac{14}{5}=16x_0.
\tag{P11}
\]

Using `e_2<x_0` and (P9)–(P11),

\[
h_2(e_2)+e_2\log_2 3
\le h_2(x_0)+x_0\log_2 3
<\frac7{40}\left(4+\frac85\right)
=\frac{49}{50}.
\tag{P12}
\]

The one-way hashing theorem applied **after** the two-way recurrence consequently yields more than `1/50` ebits per surviving pair. Equations (P8), (P12) imply

\[
D_{\leftrightarrow}(\rho_{1/4})
\ge Y\,[1-h_2(e_2)-e_2\log_2 3]
>\frac18\cdot\frac1{50}=\frac1{400}.
\tag{P13}
\]

The initial two-way communication remains part of this protocol. Its final hashing stage being one-way does not convert the entire protocol into one-way LOCC.

## 6. Transfer to the whole compact interior interval

For `p<=1/4`, the semigroup law gives a legitimate local degradation

\[
\mathcal N_{1/4}=\mathcal N_r\circ\mathcal N_p,
\qquad r=\frac{1/4-p}{1-4p/3}\in[0,1/4].
\tag{P14}
\]

Bob can apply `N_r` to his half of every Choi pair. Two-way distillable entanglement cannot increase under this local operation, so (P13) implies (P1).

For completeness, the known no-cloning line can be reconstructed from

\[
\mathcal N_p=(1-4p)\operatorname{id}+4p\,\mathcal N_{1/4},
\quad 0\le p\le1/4,
\]

where `N_(1/4)` is antidegradable. Grant Bob a classical branch flag, which can only help in an upper bound. On `L` uses let `G` be the noiseless subset. For any input `tau_(A_G A_barG)`,

\[
I_c(\tau,\operatorname{id}_G\otimes\mathcal N_{1/4}^{\otimes\bar G})
=S(A_G)+I_c(\tau_{\bar G},\mathcal N_{1/4}^{\otimes\bar G})
 -I(A_G:B_{\bar G})\le |G|.
\tag{P15}
\]

The inequality uses nonpositive coherent information for an antidegradable channel and nonnegative mutual information. Averaging over the independent branch flags gives `I_c<=L(1-4p)` for every block input. The regularized capacity theorem yields `R(p)<=1-4p`, namely (P2). Combining `1/400-1/2000=1/500` proves (P3).

## 7. Practical implication for the alternate hierarchy route

The semiconverse equivalence in `PROOFS.md` allows an upper hierarchy to replace the scalar M ansatz, but it does not make every upper hierarchy complete. Equation (P3) is an explicit actual-channel certificate of this failure for a broad, precisely specified class of relaxations. A promising independent upper hierarchy must retain the one-way operational restriction or prove a collapse of the additional assistance on the same noise interval. The latter collapse is false on `I_*` by (P1)–(P2).
