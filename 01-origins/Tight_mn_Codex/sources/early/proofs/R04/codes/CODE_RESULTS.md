# Round 4 coding / finite-block certificates

## Closed result

At total Pauli error \(q=1/5\), the exact four-qubit singlet
multiplicity channel \(K_4\) satisfies the full-input theorem

\[
 I_c(\rho,K_4)\le-S(\rho)/50.
\]

Therefore its ordinary one-shot coherent-information maximum is exactly
zero, and its maximizers are exactly pure states. For every fixed
\(\lambda\ge1\), the main project's leakage-penalized optimum obeys
\(a_{4,\lambda}=0\); for \(\lambda=2\), there is the strict bound
\(T_{4,2}\le-26S/25\).

This closes the Round-3 statement that had only numerical support.

## Proof architecture

1. Reverify the exact Pauli / noisy-trine / constant instrument from the
   16-dimensional physical integer channel kernel, with 56 exact matrix
   element checks in \(\mathbb Q(\sqrt3)\).
2. Prove a qubit filtering entropy inequality using convexity of
   \(\mathcal E(c)=h_2((1+\sqrt{1-c^2})/2)\).
3. Bound the Pauli complementary entropy by concavity between the
   maximally mixed input and each pure input. Its Bloch multipliers
   give a direction-independent scalar bound depending only on
   \(r=|\mathbf r|\).
4. Cover \(0\le r\le0.99\) by 990 rational intervals, certifying the
   whole interval each time using monotonicity and outward entropy
   intervals. The worst upper bound for \(U(r)+H(r)/50\) is below
   \(-0.0025599\).
5. Treat \(0.99\le r<1\) analytically using a decreasing atanh ratio;
   certify \(I_c/S<-0.05527\). Pure inputs give exact zero.

All verification uses Python's standard library. No optimizer, numerical
eigensolver, or interpretation of point samples as a global bound occurs.

## Files and reproduction

Run:

```
python research_round4/codes/certify_k4_tilt.py
python research_round4/codes/certify_k4_zero_ic.py
```

The first proof note, `K4_TILT_ZERO.md`, gives a short direct tilted-zero
theorem and the general filtering lemma. Its weaker coefficient was
then superseded for \(K_4\) by `K4_ZERO_COHERENT_INFORMATION.md` and the
second certificate. Both proofs remain independently valid.

The files `explore_k4_convexity.py`, `explore_k4_bkm_kernel.py`, and
`k4_convexity_exploration.json` are discovery-only numerical work. In
particular their apparent positive Hessians do **not** establish global
convexity, zero private information, or a relative-entropy comparison.
They are unnecessary for verification of the theorem.

## Implication and remaining gap

The exact small-block data are now
\(a_{2,\lambda}=a_{4,\lambda}=0\) for all \(\lambda\ge1\), while their
regularized density is the strictly positive physical capacity. Thus
the regularized optimization necessarily leaves the first two
finite-block zero values. The new theorem supplies a genuine finite
upper endpoint for testing candidate optimized fusion bounds.

Neither \(Q(K_4)=0\) nor additivity is established. Entangled inputs
over several blocks are outside the one-block proof. A proof of the
dyadic fusion modulus still needs uniform control over those states.
The previously certified interval
\(7/187500000000<Q(\mathcal D_{1/5})<0.09719\) is unchanged.
