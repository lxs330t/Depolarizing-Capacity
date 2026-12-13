# A quantum-only fixed-reference gap target and its exact local diagnostics

This is a precise *conditional* converse route on the singlet multiplicity
channel. No global gap inequality with the required constant is proved here.
The K4 local diagnostics and the all-reference obstruction in Sections 5--6
are rigorous consequences of the independently certified exact instrument.

Use q=1/5 and write

    h=H(4/5,1/15,1/15,1/15)-1=0.0389205950315936... .

Let K_n be the exact complementary singlet channel on the Catalan input
space M_{n,0}, n even. Set d_n=dim M_{n,0}, Pi_n=I/d_n, and

    f_n(tau)=Ic(tau,K_n), f_{0,n}=f_n(Pi_n).

## 1. An exact reference identity

Both receiver and complement of K_n are S_n-covariant, and M_{n,0} is an
irreducible S_n representation. Hence the pullbacks

    K_n^dagger(log K_n(Pi_n)),
    (K_n^c)^dagger(log K_n^c(Pi_n))

are scalar operators on the input. Output logarithms are taken on their
faithful effective supports, which contain every output from an input
state. The two cross-entropy linear terms therefore cancel exactly:

    f_n(tau)-f_{0,n}
       =D(K_n^c(tau)||K_n^c(Pi_n))
                      -D(K_n(tau)||K_n(Pi_n)).              (1)

This uses a single fixed reference Pi_n, not all pairs of arbitrary states.

## 2. The reference coherent information is known to logarithmic accuracy

For the original n-qubit channel, with pi_A=I/2^n,

    Ic(rho,N^n)+hn
      =D(Nc^n(rho)||Nc^n(pi_A))
                        -D(N^n(rho)||pi_B),                (2)

for every rho. The receiver reference is pi_B=I/2^n. The complementary
reference is diagonal in the Pauli-word basis with product Pauli weights;
every complementary output has exactly that same diagonal. Thus its cross
entropy against the reference is independent of rho, proving (2).

The physical input associated to Pi_n is the normalized singlet projector.
Its relative entropy to pi_A is

    delta_n=n-log d_n=O(log n).

Data processing bounds both relative entropies on the right of (2) between
zero and delta_n. Therefore

    |f_{0,n}+hn|<=delta_n.                                 (3)

No spectral approximation of the complementary output is needed.

## 3. A concrete global sufficient condition

Suppose there are kappa>=0 and numbers r_n=o(n), uniform over all input
states, such that

    D(K_n^c(tau)||K_n^c(Pi_n))
        -D(K_n(tau)||K_n(Pi_n))
              <=kappa D(tau||Pi_n)+r_n                    (4)

for every even n and every tau. Since

    D(tau||Pi_n)=log d_n-S(tau),
    f_n(tau)<=S(tau),

(1),(4) yield

    (1+kappa)f_n(tau)<=f_{0,n}+kappa log d_n+r_n.

Divide by n, apply (3), and use the singlet capacity theorem. This proves

    Q(N)<=(kappa-h)/(1+kappa).                             (5)

Pure inputs already require kappa>=h asymptotically. To improve the displayed
rounded endpoint U_display=0.09719, a sufficient target is

    kappa<(U_display+h)/(1-U_display)
                         =0.150763278022611... .           (6)

To improve the actual prior certified cost
`U_cert<0.097184391141471`, use the slightly stronger target
`kappa<0.150756128757175...`. The independently exact-log-certified value is
in `../entropy/entropy_method_floors_certificate.json`. The two decimal
thresholds refer to two different U values and are not a formula conflict.

The useful research task is therefore not an unspecified tradeoff curve:
it is the fixed-reference entropy gap (4), on exact known complementary
kernels, with an explicit target constant and a uniform remainder.

Condition (4) does not bound the private ensemble expression by the same
number. Private information contains a subtraction of coherent information
at mixed signals, which can be negative. Thus the previously proved
complete-order private floor does not immediately rule out (4).

However this affine entropy-gap family has a nonzero independently proved
method floor. The audit and entropy workstreams constructed uniform mixtures
of a common classical code reliably decoded at both Bob and environment,
with entropy density approaching C_Z=1-h2(2/15) and coherent-information
density zero. Their insertion into the global affine gap forces

    kappa>=h/(1-C_Z),
    (kappa-h)/(1+kappa)>=0.027867309374516... .

The same floor survives the singlet normal form by transferring the
objective Ic+kappa S. See `../audit/FIXED_REFERENCE_METHOD_AUDIT.md` for the
full proof. This is a method-cost lower bound, not a capacity lower bound.
Thus (4) is a useful intermediate target potentially improving the existing
upper bound, not an automatically tight final framework.

## 4. An integrated kernel is the actual target

Put T=tau-Pi_n and sigma_t=Pi_n+tT. Relative entropy is an integrated BKM
Hessian. In natural-log BKM notation,

    gap_n(tau)
       =(1/ln2) integral_0^1 (1-t)
          [<Kc(T),Omega_{Kc(sigma_t)}^-1 Kc(T)>
                -<K(T),Omega_{K(sigma_t)}^-1 K(T)>] dt.     (7)

Similarly `D(tau||Pi_n)` is the same integral of
`<T,Omega_{sigma_t}^-1 T>/ln2`.

Consequently a useful SOS/comparison proof may control the *integrated*
quadratic form along this fixed-reference ray. It may use cancellation
between curvature at different t. Requiring pointwise domination for every
base state and every direction is a much stronger condition; Section 6
shows that the latter loses the desired constant entirely.

At Pi_n, Manivel's multiplicity-free decomposition of End(M_(m,m)) gives
only polynomially many scalar Young-mode Hessian tests. Those are
necessary for an exact finite-n inequality `gap_n<=kappa D` with zero
remainder, or for a remainder vanishing to second order at Pi_n. A merely
uniform additive r_n=o(n) need not vanish near Pi_n; in that version the
finite-n Hessian tests are diagnostics, not logical necessary conditions.

## 5. Exact K4 curvature and a concrete failure of local-only testing

The coding workstream independently certified the physical K4 instrument
in `../codes/certify_k4_instrument.py`. Up to Bob output unitaries it is
the direct sum of the following subchannels, all with denominator D=50625:

1. A qubit Pauli block with weights
   `(w0,wx,wy,wz)=(21029,580,96,580)` and sum s=22285.
2. Three scalar measurement outcomes with effects
   `E_i=(a I+b n_i dot sigma)/D`, a=8320,b=6292, with trine unit vectors
   `n=(0,0,-1),(sqrt(3)/2,0,1/2),(-sqrt(3)/2,0,1/2)`.
3. A scalar replacement block of probability p2=3380/D.

For `tau(t)=(I+t sigma_e)/2`, differentiate coherent information at t=0.
Define

    F(x,y)=xy ln(x/y)/(x-y),  F(x,x)=x,
    c=(a^2-b^2)/a,
    ell=(a^2-b^2)/(2b) ln[(a+b)/(a-b)].

The Pauli-block numerator for direction e is

    G_e=2[F(w0,we)+F(wb,wc)]-b_e^2/s,
    b_x=b_z=20933, b_y=19965,

where b,c are the other two Pauli directions. This follows from the two
off-diagonal environment eigenvalue pairs `(0,e)` and `(b,c)`, each giving
twice its logarithmic-mean factor. The receiver entropy gives `-b_e^2/s`.

For a trine effect and r_i=n_i dot e, its Hessian numerator is

    c r_i^2+ell(1-r_i^2).

One direct derivation diagonalizes E_i. The tangent's diagonal entries
contribute `a r_i^2`, its off-diagonal entries contribute
`ell(1-r_i^2)`, and the classical receiver contributes
`-(b^2/a)r_i^2`. Since the trine lies in the xz plane,

    sum_i r_i^2=3/2 for e in that plane, and 0 for e=y.

The scalar replacement block contributes 3380 to every direction. Therefore

    f_4''(0)|_{xz}=[G_x+(3/2)(c+ell)+3380]/(D ln2),
    f_4''(0)|_y  =[G_y+3ell+3380]/(D ln2).                 (8)

The exact rational-log certificate `certify_k4_bkm.py` proves

    0.02086152 < f_4''(0)|_{xz} < 0.02086153,
    0.04684595 < f_4''(0)|_y   < 0.04684597.                (9)

The maximally mixed logical input is stationary by S_4 covariance, so it
is a strict local minimum of coherent information. Its value is certified
as

    f_4(Pi_4)=-0.0604897411089816650460925736... .           (10)

The Young modes are `(2,2)` for the real plane and `(1,1,1,1)` for the
imaginary axis. Because `D(tau(t)||I/2)''=1/ln2`, an exact finite K4 gap
bound requires local constants at least

    kappa_real>0.01446010446,
    kappa_imag>0.03247114397.

But every pure input has f_4=0 and D(pure||I/2)=1. The same global gap
bound must therefore satisfy the stronger endpoint requirement

    kappa>=-f_4(Pi_4)>0.06048974110.                        (11)

Thus even this smallest nontrivial multiplicity channel gives a concrete
separation between local Young-mode curvature tests and a global entropy
gap. Neither the positive Hessian nor numerical searches prove C1(K4)=0,
global convexity, or any statement about Q(K4).

## 6. Why extending the reference to all states forces kappa>=1

Consider a purported stronger inequality, for every pair rho,sigma and
every product block of K4,

    D(Kc(rho)||Kc(sigma))-D(K(rho)||K(sigma))
                                         <=kappa D(rho||sigma).   (12)

The scalar replacement branch of K4 has probability p2=3380/50625>0,
independent of the input. Its isometric complementary branch contains the
entire logical qubit, because its Bob output is one dimensional. The
branch flag is available at both complementary outputs.

Use the orthogonal input words |0>^tensor l and |1>^tensor l. On the event
that at least one block takes the replacement branch, the environment can
distinguish the two words perfectly. That event has probability

    a_l=1-(1-p2)^l.

For a rare binary ensemble of priors (1-e,e), data processing to that
environment measurement therefore gives

    chi_E>=a_l h2(e).                                     (13)

Bob's output from |0> and from |1> is full rank six, as is immediate from
the exact instrument (the Pauli block is strictly positive, all unsharp
trine probabilities are positive, and p2>0). Hence the radius identity
gives a finite bound

    chi_B<=e l D(K4(|1>)||K4(|0>))=O(e).                  (14)

Applying (12) to the two ensemble letters against their average and
summing gives

    chi_E-chi_B<=kappa h2(e).

Let e->0 in (13),(14), then l->infinity. Necessarily

    kappa>=sup_l a_l=1.                                   (15)

This is already an unamplified all-pair obstruction: no arbitrary external
quantum reference is needed. Pointwise BKM domination for every base state
and every tangent implies (12) by integration and is therefore subject to
the same obstruction.

Products of singlet inputs form a subspace of the larger singlet sector.
The exact receiver equivalences show that the same obstruction applies if
one phrases the stronger condition on the full K_{4l} family instead of
K4^tensor l. It remains a different condition from the single fixed-Pi_n
ray inequality (4). The latter is not disproved by varying-prior witnesses.

This distinction is actionable: retain the fixed reference and the
integrated curvature cancellation in (7). Promoting a convenient local
Young-mode calculation to a reference-uniform BKM certificate would rule
out the useful kappa range in (6) before any sharp capacity result is found.
