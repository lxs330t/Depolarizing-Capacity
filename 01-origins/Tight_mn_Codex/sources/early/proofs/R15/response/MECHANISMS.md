# B independently submitted mechanisms, before reading A

All logarithms base2; physical N_p is the frozen total-nonidentity Pauli channel. Submission stage: candidate explanations and predictions, not accepted universal bounds.

## M1: Loss is created when a physical intervention converts previously useful correlations into inaccessible conditional correlations

Given a fixed encoded purification, increasing physical noise from p to q (p<q<3/4) is actual output postprocessing. Its Stinespring fresh environment F obeys exactly

    t_p(tau)-t_q(tau)=2 I(R:F|B_q).

This permits arbitrarily large quantum side information; no finite memory ansatz is needed for the identity. A continuous depolarizing semigroup should give a conditional entropy-production density, and its integral is the actual lost tilted score. This is not yet an explanation sufficient for tightness: one must predict which physical correlations make this density small, and compare local reoptimization responses.

Predictions registered before new computations:
1. On a complete singlet input, applying noise to only one fixed physical site loses no logical information at any p, because one-site reduced states are maximally mixed completely with R. Two-site noise can first reveal only a classical exchange-sector observable; three-site noise can first access a noncommuting multiplicity algebra.
2. The entire marginal input entropy and local environment mutual information cannot determine the next physical response. A discriminating test should compare legal inputs with equal such data but different exchange-sector/multiplicity organization under the same next noisy site.
3. A derivative inequality uniform over arbitrary auxiliaries is preferable to trying to store every conditional state, but standard entropy production of B alone will generally miss the R-conditional subtraction.

Failure tests: a genuine nonclassical R:E state from noise restricted to two fixed sites would refute the predicted abelian onset; a general PSD contraction bound giving the required signed derivative without input-dependent terms would make the proposed extra structure unnecessary. This statement concerns NOISY SUPPORT size, not weight of errors distributed over all sites: a weight-two shell can involve unions of supports of two Kraus branches and need not be abelian.

## M2: Physical complementarity closes the CHANNEL FAMILY but not necessarily the input response

Recent primary work gives a real channel identity: choose Bell basis for Pauli labels F=F1F2, then discarding F2 from N_p^c gives N_f(p),

    f(p)=[3-2p-2 sqrt(3p(1-p))]/4.

It follows for every input, including singlet and complete references, that Ic_p(tau)+Ic_f(p)(tau)<=0. This is a same-input relation between a channel and a physical degradation of its true complement. It predicts the antidegradable fixed point f(1/4)=1/4, and gives a concrete noise-pair intervention independent of code classification.

Competing interpretation: perhaps this channel-family closure plus a sharp entropy-response bound suffices for a rate converse; alternatively the discarded F2 contains an extensive conditional information defect that prevents tightness. Need derive and measure that defect rather than assume it small.

Predictions registered: f is an involution on [0,3/4] (to verify algebraically), and equality/strictness in Ic_p+Ic_f<=0 is precisely recoverability of the discarded complementary half given the kept half. For globally flat physical input the discard defect can be computed from single-qubit entropy and remains extensive except at special endpoints. If so, channel-family closure alone is not a universal tight bound.

Failure tests: check the exact Bell-environment channel identity and f involution; compute original complete-singlet flat input asymptotic defect using entropy-deficit bounds. Compare whether the defect is determined by the same variables as M1 response.

## Sources first read/search before submission

- Gao–Rouzé, Complete entropic inequalities for quantum Markov chains, arxiv2102.04146, 2021 / ARMA2022: complete entropic inequalities permit arbitrary ancillary dimension. This supplies a viable framework, not automatically a bound for a DIFFERENCE of R B and B productions.
- Mandal–Gökduman–Pfister, Area Theorems for Quantum Error Correction, arxiv2610.22710v1, 2026-10-15, fullHTML §§1,5.2 read. Their Lemma21 is an actual map identity; their Theorem23 is stated for stabilizer codes and slope arguments require audit before transfer.
- Quantum Entropy Contraction and Factorization from Hypercontractivity, arxiv2609.20753, primaryHTML located; applicability still to inspect.
- Strong converse for stabilizer codes over Pauli channels via blowing-up lemma, arxiv2607.23450v1, primaryHTML located; stabilizer restriction cannot be erased.

This document freezes predictions only. No final tight-rate claim or priority claim.
