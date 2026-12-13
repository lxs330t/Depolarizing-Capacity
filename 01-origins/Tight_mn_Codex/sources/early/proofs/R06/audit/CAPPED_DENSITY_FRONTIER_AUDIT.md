# Independent audit of the root's capped-density improvement

The elementary cubic stability in DEPHASING_CUBIC_STABILITY.md is valid.
The root proposed the following stronger result, independently checked here.
Let C=F(1)-F(0) in [0,1], A=t²(1-t²), x=2^C-1, and

    Phi_t(C)=t² C-(1-t)/2 log2(1-tx)-(1+t)/2 log2(1+tx).

Then for one binary dephasing family with arbitrary quantum conditioning,

    J_t >= Phi_t(C)
        >= A (2^C-1)^3/[3 (ln2) 2^C]
        >= A (ln2)^2 C^3/3.                                (1)

All definitions of F,C,J and the exact negative-trace integral are as in
the companion note. The proof below checks the extra rearrangement step.

Combine the positive and negative u axes by v=|u|. The positive measure
in the exact C integral has density

    m(v)=[g(v)+g(-v)]/[ln2 v(v²-1)],  v>=1.

It obeys 0<=m(v)<=h(v):=1/[ln2 v(v+1)] and total mass C. The cost for
J is r(v)=A/(v²-t²), a decreasing nonnegative function. The tail capacity
is integral_T^infinity h(v)dv=log2(1+1/T). Thus the unique T>=1 with tail
capacity C is T=1/(2^C-1), with T=infinity when C=0.

For C>0, compare m with m_*(v)=h(v)1_{v>=T}. Both have mass C and

    integral (r(v)-r(T))(m(v)-m_*(v))dv >=0:

below T both factors are nonnegative; above T both are nonpositive.
Subtracting r(T) times the zero total mass difference proves

    J>= A/ln2 integral_T^infinity dv/[v(v+1)(v²-t²)].

Substitute z=1/v. The integral becomes

    integral_0^x z²/[(1+z)(1-t²z²)]dz.

Partial fractions are

    z²/[(1+z)(1-t²z²)]
      =1/[(1-t²)(1+z)]
       +1/[2t(1+t)(1-tz)]
       -1/[2t(1-t)(1+tz)].

Integrating gives the displayed Phi_t. Replacing (1+z) by (1+x) and
(1-t²z²) by1 lower-bounds the integral by x³/[3(1+x)]. For y=C ln2,

    x³/(1+x)=e^(y/2)[2sinh(y/2)]³>=y³,

which proves the last line of(1). Endpoints C=0 and C=1 follow by continuity.
The threshold T>=1 is essential and follows from C<=1.

The frontier is convex: its derivative with respect to mass C equals
r(T(C))=A/[T(C)²-t²], which increases with C. Therefore common-strength
weighted deficits satisfy

    sum_h q_h J_h >= W Phi_t(V/W),
    W=sum_h q_h, V=sum_h q_h C_h,

by weighted Jensen. The cubic consequence is

    sum_h q_h J_h >= A(ln2)² V³/(3W²).

Near C=0, Phi_t(C)=A(ln2)² C³/3+O(C⁴). Thus the cubic constant1/3 is
asymptotically sharp for the enlarged capped-density minimization. The
minimizing density need not correspond to a physical finite-dimensional
state, so no physical optimality claim follows. At C=1 the frontier is
attained by a maximally entangled qubit input: F1=2,F0=1,
F(t)=2-h2((1+t)/2), J=t²-1+h2((1+t)/2).

Verdict: PASS. This is a strict strengthening of the baseline4/27constant,
not a proof of uniform H or physical capacity tightness.
