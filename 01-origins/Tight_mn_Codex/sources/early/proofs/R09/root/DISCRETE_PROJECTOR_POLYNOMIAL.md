# A fully explicit small-error image polynomial

This is an elementary construction for the Round 8 image-projector amplification method. It is not a claim to improve the known optimal approximate degree of OR/NOR. The new-to-program payoff is that a separable-domination cost log2(kappa)<=C n^alpha for ANY alpha<1 is sufficient for an effectively summable regularization converse on that structural class. An all-code cost bound remains open.

## 1. Polynomial with exact low-weight zeros

Let n>=4 and 0<p<=1. Put epsilon=sqrt(p)/(2n), L=ln(4n/sqrt(p)). Choose integer 0<=m<=n-2, with 0 ln(en/0)=0, and define

 A_m(k)=prod_{i=1}^m (1-k/i),
 x_m(k)=(n+m+1-2k)/(n-m-1),
 d=ceil{ sqrt(n)/(2sqrt(m+1)) [m ln(en/m)+L] },
 v=m+d,
 q_m(k)=A_m(k) T_d(x_m(k))/T_d(x_m(0)).

Here T_d is the degree-d Chebyshev polynomial. q_m(0)=1. For integer 1<=k<=m, q_m(k)=0. For m+1<=k<=n, x_m(k) is in [-1,1] and

 |A_m(k)|=binom(k-1,m)<=binom(n-1,m)<=(en/m)^m.

Writing r=(m+1)/n<1 gives x_m(0)=(1+r)/(1-r), hence

 arcosh x_m(0)=2 artanh(sqrt(r))>=2sqrt(r).

Consequently T_d(x_m(0))=cosh(d arcosh x_m(0))>=(1/2)exp(2d sqrt((m+1)/n)). Therefore at every integer 1<=k<=n,

 |q_m(k)|<=2 exp[m ln(en/m)-2d sqrt((m+1)/n)]<=epsilon.

There is no claim about |q_m(k)| BETWEEN integer spectral points. Such a claim is unnecessary.

## 2. Projective tensor norm

Let Pi_i be the commuting local physical Stinespring-image projections and Delta_i=I-Pi_i. On their joint spectrum sum_i Delta_i has values 0,...,n. Thus Z=q_m(sum_i Delta_i) equals the identity on the physical image and approximates its projection with operator error<=epsilon.

The Newton expansion q_m(k)=sum_{j=0}^v a_j binom(k,j) has a_j=Delta^j q_m(0). If v<=n, all values used are among 0,...,n and have absolute value<=1, so |a_j|<=2^j. Furthermore,

 binom(sum_i Delta_i,j)=sum_{|S|=j}prod_{i in S}Delta_i.

A norm-one operator supported on j physical B_i E_i pairs has B:E projective norm<=4^j, by expansion in the matrix units of the 2^j-dimensional B space. Hence

 ||Z||_pi<=sum_{j=0}^v binom(n,j)8^j.

For v<=n/2 this is <=2^{3v+n h2(v/n)}. Multiplication by the one- or two-half singlet Haar projection has projective norm<=1 and does not increase the approximation error, as proved in Round 8.

Define the FULLY EXPLICIT bound

 B*_n(p)=min{2n, B_old_n(p), all 3v_m+n h2(v_m/n) with v_m<=n/2}.

B_old includes the exact fallback 2n. The minimum over m is finite; just m=0 and m=ceil L (when admissible) suffice for the stated consequences. The exact fallback uses the true physical image projector, with norm<=4^n. Therefore 2^{B*_n(p)} is always a valid image norm budget at error epsilon, including all small n. Rounding at branch boundaries is safe because all costs are capped by 2n. Each candidate is nondecreasing as p decreases; the cost is monotone in v on v<=n/2. Thus B* is nonincreasing as p increases.

## 3. Larger structural regime

For the legal extraction theorem take p=p_* 2^{-u}, p_*=15/256. Then

 L=ln(4n/sqrt(p_*))+(ln 2)u/2.

For large n, choose m=ceil L. Since L<=m and m>=1,

 v<=m+1+(sqrt(nm)/2)[ln(en/m)+1]
  <=m+1+(sqrt(nm)/2)[ln(en)+1].

If u<=C n^alpha with fixed C>=0, 0<=alpha<1, then m=O_{C,alpha}(n^alpha+ln(n+1)) and

 v=O_{C,alpha}(sqrt(n(n^alpha+ln(n+1))) ln(n+1)+n^alpha).

In particular v/n->0 effectively. From h2(x)<=x log2(e/x), the finite formula implies

 B*_n(p_*2^{-u})
 =O_{C,alpha}(n^{(1+alpha)/2} log^3(n+1)).

For alpha=0 the old m=0 polynomial gives the sharper O(sqrt(n)log^2(n+1)); the looser displayed envelope is valid uniformly. Constants and cutoffs can be recovered explicitly from the displayed v bound, using ln n<=n^beta/(e beta). No unknown capacity enters them.

The extraction theorem thus gives, for the covered class of input codes,

 t_joint<=2b_n+H*_n(u),
 H*_n(u)=35+u-log2(p_*)+4B*_n(p_*2^{-u})+8log2(2n)+2c_(d_n).

This is an all-n explicit expression. Since (1+alpha)/2<1, its normalized geometric tail is effectively summable; powers of log can be bounded by geometric powers or summed via differentiated geometric series. For example the dyadic envelope has terms O(j^3 2^{-(1-alpha)j/2}). Thus one does not need polynomial kappa: stretched-exponential kappa<=2^{C n^alpha} for ANY fixed alpha<1 is already sufficient on a structurally covered family.

## 4. Scope

This does not establish such a structural coverage theorem. Unused pure entangled singlet factors can make raw kappa exponential even on exactly additive inputs. Input replacement or a successful normalization is still essential. The construction only enlarges the range of costs which a future normalization theorem may tolerate.

Validation uses exact rational Chebyshev recurrences and every integer spectral value. The certificate does not infer an all-n theorem from finite tests; the argument above supplies that theorem.
