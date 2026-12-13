# Independent audit: discrete-grid image polynomial and legal-output extraction

Status: mathematical audit PASS for the conditional theorem. The theorem does not establish that every actual code is covered. This note checks the new polynomial independently, gives an explicit effective-tail envelope, and verifies the relative-entropy decoding interface.

## 1. Integer-grid polynomial proof

Let n>=4, 0<p<=1, epsilon=sqrt(p)/(2n), L=ln(4n/sqrt(p)). For 0<=m<=n-2 put

  A_m(k)=product_(i=1)^m(1-k/i),
  x_m(k)=(n+m+1-2k)/(n-m-1),
  d=ceil{sqrt(n)/(2sqrt(m+1)) [m ln(en/m)+L]},
  nu=m+d,
  q(k)=A_m(k) T_d(x_m(k))/T_d(x_m(0)).

Use m ln(en/m)=0 for m=0. Then q(0)=1 and q(k)=0 at integers 1<=k<=m. At the remaining integers, x_m(k) lies in [-1,1], and

  |A_m(k)|=binom(k-1,m)<=binom(n-1,m)<=(en/m)^m.

With r=(m+1)/n<1,

  x_m(0)=(1+r)/(1-r),
  arcosh x_m(0)=2 artanh(sqrt(r))>=2sqrt(r).

Thus T_d(x_m(0))>=exp(2d sqrt(r))/2 and

  |q(k)|<=2 exp[m ln(en/m)-2d sqrt((m+1)/n)]
        <=2 exp(-L)=epsilon.                         (P1)

No assertion about points between integers is needed or made. In particular, the large magnitude of A_m or q between low-weight zeros does not invalidate (P1).

## 2. Finite differences control the relevant norm

For commuting projections Delta_i, sum_i Delta_i has integer spectrum 0,...,n. The Newton polynomial expansion is exact:

  q(k)=sum_(j=0)^nu a_j binom(k,j),
  a_j=sum_(i=0)^j (-1)^(j-i) binom(j,i) q(i).

When nu<=n, only the already controlled integer values occur. Since |q(i)|<=1, |a_j|<=2^j. Simultaneous diagonalization of the commuting projections proves

  binom(sum_i Delta_i,j)=sum_(|S|=j) product_(i in S)Delta_i.

Every product on the right has operator norm <=1 and acts on only j receiver/environment pairs. Expanding in matrix units of the receiver's 2^j-dimensional space bounds its B:E projective tensor norm by 4^j. Therefore

  ||q(sum_i Delta_i)||_pi
  <=sum_(j=0)^nu binom(n,j)8^j
  <=2^[3nu+n h2(nu/n)]                               (P2)

for nu<=n/2. This proves the proposed candidate norm budget. The approximation is exact on the physical image and has operator error <=epsilon on its orthogonal complement. Multiplication by the commuting singlet Haar projection preserves interpolation/error and has projective norm at most one, by the inherited Round 8 proof.

The true image projector always supplies the fallback cost 2n. Taking the minimum over admissible candidates, the older polynomial and this fallback is valid for every n. An inadmissible candidate need not be used. For monotonicity under decreasing p, each degree increases stepwise; c(nu)=3nu+n h2(nu/n) increases for nu<=n/2, and c(floor(n/2))>=2n for n>=4. Capping by 2n therefore prevents a boundary decrease. This verifies the monotonic budget used in local amplification.

## 3. Relative-entropy output comparison is a legal extraction theorem

For a fixed normalized state sigma_RB, dim R=M, the best decoder overlap is

  f_M(sigma)=max{Tr(Q sigma):Q>=0,Tr_R Q=I_B/M}
            =min{Tr Y/M:I_R tensor Y>=sigma}.          (P3)

The dual variable can be positive. Strong duality follows from strict dual feasibility. The cone constraint is precisely the normalized Choi constraint for a CPTP receiver decoder; Q<=I follows from unitality of its adjoint.

For fixed product states, product primal points give one multiplicativity direction. Positive product dual points give the other, because A_i>=sigma_i>=0 implies A_1 tensor A_2>=sigma_1 tensor sigma_2. Hence

  f_(M1 M2)(sigma_1 tensor sigma_2)
  =f_M1(sigma_1) f_M2(sigma_2).                       (P4)

This includes arbitrary entangling joint decoders but does not optimize entangled encoders.

Let omega be an actual joint generation output of success F>=f0, and sigma be a normalized mixture of products of ACTUALLY ACHIEVABLE local reference/receiver outputs. If D2(omega||sigma)<=u, apply the legal decoder test Q as a binary measurement. For q=Tr Q sigma, data processing gives

  u>=d2(F||q)>=F log_2(1/q)-h2(F).

Therefore q>=2^[-(u+h2(F))/F]>=2^[-(u+1)/f0]. Decompose sigma into legal product outputs and apply (P4) termwise. Some pair of local generation schemes has

  F1 F2>=2^[-(u+1)/f0],
  F_i>=2^[-(u+1)/f0].                               (P5)

Mixed preparation states can each be replaced by one pure preparation component without lowering overlap with a fixed pure target. No environment access, post-channel heralding, initial shared entanglement or extra classical communication has been introduced.

The shortening argument of the coding branch gives f0=15/128 and sum log M_i>=t_joint-17. For v=(u+1)/f0, p=2^(-v), the inherited local amplification inequalities sum to

  t_joint<=2b_n+35+v+4B*_n(2^(-v))
                     +8log_2(2n)+2c_(d_n).           (P6)

The constant 35 is 17 from generation/shortening plus 2*9 from the two local amplification returns. Only one v occurs outside B*, because (P5) is a product-fidelity bound.

## 4. Every fixed sublinear power cost gives an effective tail

The root's sharper asymptotic envelope B*=O_(C,alpha)(n^((1+alpha)/2) log^3(n+1)) is valid when u<=C n^alpha, fixed 0<=alpha<1. Its constants and cutoff can depend on alpha; omitting that dependence is only a notation issue, not a theorem failure.

Here is a deliberately weaker fully explicit power envelope proving effective geometric summability without hidden constants. Suppose

  L<=a+ln n+b n^alpha, a,b>=0.

For the relative-entropy interface one can take

  a=ln4+(ln2)/(2f0), b=(ln2)C/(2f0).

Define

  theta=(1+alpha)/2,
  beta=(1-alpha)/8,
  gamma=(7+alpha)/8,
  beta2=(1-alpha)/16,
  zeta=(15+alpha)/16<1,
  M=a+b+1+1/(e theta),
  J=2+1/(e beta),
  V=M+1+(sqrt(M)/2)J.

The elementary inequality ln n<=n^s/(e s), s>0, gives m=ceil L<=M n^theta. For this m,

  nu<=m+1+(sqrt(nm)/2)[ln(en/m)+1]
     <=m+1+(sqrt(nm)/2)[ln n+2]
     <=V n^gamma.                                    (P7)

Whenever n>=N:=ceil(max{4,(2V)^(1/(1-gamma))}), this upper bound is <=n/2. It also ensures m<=n/2<=n-2, so the construction is admissible. Put

  J2=3+1/ln2+1/(e beta2 ln2).

Using h2(x)<=x log_2(e/x) and nu>=1,

  B*_n(p)<=nu[3+log_2(en/nu)]
           <=V J2 n^(gamma+beta2)=V J2 n^zeta.        (P8)

In (P6), c_(d_n)<=log_2(n+1), so for n>=N the entire remainder is at most W n^zeta, where one valid constant is

  W=45+1/f0+C/f0+4V J2+10/(e zeta ln2).

Indeed alpha<=zeta and log_2(n+1)<=1+log_2 n. Consequently, for any fixed growth ratio lambda>1, the explicit tail starting at any N0>=N is bounded by

  sum_(j>=0) W (N0 lambda^j)^(zeta-1)
  =W N0^(zeta-1)/(1-lambda^(zeta-1)).                (P9)

Integer-rounding of blocklengths only changes a fixed explicit factor and can be absorbed by starting at the next even length. Finite lengths below N use the finite B* formula directly. This proves the effective-tail claim, not merely qualitative o(n).

## 5. Missing hypothesis is unchanged

Nothing in this audit bounds the legal-product-output relative-entropy comparison cost u for arbitrary actual positive-score inputs. An input-side separable certificate is sufficient but may be unnecessarily expensive, as pure entangled spectators show. The results enlarge the tolerable cost regime and remove a decoder-factorization obstacle; they do not establish universal structural coverage.

