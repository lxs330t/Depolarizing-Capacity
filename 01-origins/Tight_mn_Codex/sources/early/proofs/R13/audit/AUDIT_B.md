# Independent audit of B: real-complement spectral geometry and constructive purge

Auditor: D branch. Status: PASS for the statements below, independently derived from the actual physical channel. This does not certify the open compensation inequality or effective capacity tail.

## 1. CP order and Kraus factorization, with conventions fixed

For physical length `L`, output dimension `b=2^L`, logical input dimension `d`, and `beta=(2p/3)^L`, the all-reset component proves

\[
K-\beta\operatorname{Tr}(\cdot)I_b\succeq_{\rm CP}0.
\]

Use unnormalized Choi convention

\[
J_K=\sum_{a,c}|a\rangle\langle c|\otimes K(|a\rangle\langle c|).
\]

Then `J_K>=beta I_{db}`. For Kraus matrices `F_e`, define `M_{e,(a,b0)}=F_e(b0,a)`. Direct entry expansion, without a convention-dependent guess, gives

\[
K^c(\tau)=M(\tau\otimes I_b)M^\dagger,\qquad
M^\dagger M=J_K^{\mathsf T}.
\tag{AB1}
\]

Full transpose preserves positivity, hence `M` is injective. For a rank-r state `tau=W s W^dagger`, the environment has rank exactly `rb`, and its nonzero spectrum equals that of

\[
(\sqrt s W^\dagger\otimes I_b)M^\dagger M
 (W\sqrt s\otimes I_b)\succeq\beta(s\otimes I_b).
\]

Thus `lambda_min^+(E)>=beta lambda_min^+(tau)`. For a fixed support `S`, `supp E=M(S tensor B)` is fixed. The environment need not be full rank on its ambient Pauli-label space.

## 2. Spectral floor at a support-stationary nonnegative-score input

On the fixed support the actual derivative operator is

\[
G=\log\tau-2K^*(\log B)+2(K^c)^*(\log_E E).
\]

Support stationarity makes `PGP` scalar, and `Tr tau G=t(tau)` identifies that scalar. For any normalized eigenvector `v` of `tau` in its support, with eigenvalue `lambda`,

\[
t(\tau)=\log\lambda
-2\operatorname{Tr}K(v)\log B
+2\operatorname{Tr}K^c(v)\log_E E
\le\log\lambda+2\log(1/\beta).
\]

Here `B>=beta I`, while `log_E E<=0` on its support, and `K^c(v)` is supported there. Therefore

\[
\lambda_{\min}^+(\tau)\ge2^{t(\tau)}\beta^2,
\quad
\lambda_{\min}^+(E)\ge2^{t(\tau)}\beta^3.
\tag{AB2}
\]

Every actual global optimizer is support stationary and has `t>=0` because pure inputs give zero. The conclusion applies to rank-deficient optima on their supports; no unjustified full-rank assumption is needed.

## 3. Constructive deletion is stronger than stationary necessity

Let `v` be an eigenvector of a mixed input with eigenvalue `lambda`, and write

\[
\tau=(1-\lambda)\sigma+\lambda v,
\qquad \sigma v=0.
\]

Since `t(v)=0`, the exact unflagged mixture identity yields

\[
(1-\lambda)[t(\sigma)-t(\tau)]
=h_2(\lambda)+\lambda t(\tau)-2\chi_B+2\chi_E.
\]

Using Donald's identity relative to `K(sigma)>=beta I` gives `chi_B<=lambda log(1/beta)`, and `chi_E>=0`. Consequently

\[
(1-\lambda)[t(\sigma)-t(\tau)]
\ge h_2(\lambda)+\lambda t(\tau)-2\lambda\log(1/\beta).
\tag{AB3}
\]

For `0<lambda<1`, `h_2(lambda)>lambda log(1/lambda)`. Hence any

\[
\lambda\le2^{t(\tau)}\beta^2
\]

can be deleted with a strict score increase. In particular, when `t(tau)>=0`, repeatedly deleting an eigenvalue at most `beta^2` terminates after at most `d-1` deletions and produces a state whose positive eigenvalues all exceed `beta^2`, without lowering the score. If the initial score is negative, a fixed pure input pays it. These are actual legal new mixed inputs, not a claim that every input already satisfies the floor.

The K6 example supplied by B is also valid: at `p in [1/8192,1/4096]`, a flat two-dimensional singlet head plus an orthogonal `lambda=2^-200` tail has entropy above 1. Since `H4(p)<1/256`, its score exceeds `1-12/256=61/64>15/16`. Also `beta^2=(2p/3)^12>(2^-14)^12=2^-168`, so the tail is removable; `log(1/beta)<84` makes the score improvement strictly above `32 lambda` by (AB3).

## 4. Limits

The floor gives effective `O(L)` bounds on logarithms of positive eigenvalues on any compact positive-noise interval. It is useful for rigorous finite-block variations. It does not bound the orientation or rank of the surviving code, and it does not pay the all-nearoptimizer joint/local optimization gap. In particular, a flat rank-D input already has `lambda_min^+=1/D>=2^-L>beta^2` in this regime, so the purge leaves the central flat-code difficulty intact.
