# Coding saturation tests in the Schur multiplicity structure

All claims use total Pauli error \(q=1/5\), Bloch multiplier \(\eta=11/15\),
and the channel \(N(X)=\frac45X+\frac1{15}\sum_{P=x,y,z}\sigma_PX\sigma_P\).
Logarithms and coherent information use bits. The new structural tests do
not change the already certified global interval
\(7/187500000000<Q(N)<0.09719\).

## 1. Exact input-entropy window

For an arbitrary \(n\)-qubit input \(\rho\), let

\[
\pi_A=I/2^n,\qquad
\tau_E=\operatorname{diag}(4/5,1/15,1/15,1/15)^{\otimes n},
\qquad H_4=H(4/5,1/15,1/15,1/15).
\]

In the Pauli Kraus environment, \(N^{c\otimes n}(\pi_A)=\tau_E\).
For every input, the diagonal of \(N^{c\otimes n}(\rho)\) is exactly
the same Pauli probability vector. Hence

\[
\boxed{
I_c(\rho,N^{\otimes n})
=n(1-H_4)
 +D(N^{c\otimes n}(\rho)\Vert\tau_E)
 -D(N^{\otimes n}(\rho)\Vert I/2^n).
}                                                        \tag{1}
\]

This is an equality, not an approximation or an average over inputs.
Data processing for the complementary channel gives

\[
D(N^{c\otimes n}(\rho)\Vert\tau_E)
\le D(\rho\Vert\pi_A)=n-S(\rho).
\]

Together with \(I_c\le S(\rho)\), it follows that

\[
\boxed{I_c(\rho,N^{\otimes n})
\le\min\{S(\rho),\,n(2-H_4)-S(\rho)\}.}                   \tag{2}
\]

Here \(H_4\in[1.03892059503159358416,1.03892059503159358417]\).
Thus retaining almost all input entropy, \(S(\rho)=n-o(n)\), implies
\(I_c/n\le1-H_4+o(1)<0\). Merely retaining an exponentially large
Hilbert space does not produce a positive-rate code: enough redundancy
or a suitable nonuniform logical state is necessary.

For the full even-\(n\) spin-zero multiplicity space,

\[
d_0=\frac{1}{n/2+1}\binom n{n/2},\qquad
\rho_{\mathrm{full},0}=P_{j=0}/d_0,
\]

the input-entropy deficit is only \(O(\log n)\). In particular, the exact
rational-log certificate gives

| physical qubits | upper bound on coherent information of \(P_0/d_0\), bits |
|---:|---:|
| 500 | \(<-6.6793924\) |
| 750 | \(<-15.5342550\) |
| 1000 | \(<-24.6429273\) |

This failure concerns the *maximally mixed full multiplicity input*.
It does not constrain arbitrary states or exponentially redundant code
subspaces within that multiplicity space.

For a candidate with \(I_c\ge nr\), write
\(\delta=n-S(\rho)\). Equation (2) requires

\[
\delta\ge n[H_4-1+r].                                    \tag{3}
\]

If \(\rho=I_{V_j}/d_j\otimes\tau_{M_j}\), the required multiplicity
entropy deficit is correspondingly

\[
\log_2\dim M_j-S(\tau_{M_j})
\ge n[H_4-1+r]-\{n-\log_2[d_j\dim M_j]\}.                 \tag{4}
\]

In the spin-zero sector the term in braces is \(O(\log n)\), so any
positive-rate family requires an extensive deficit in its multiplicity
state. For reliable code inputs one also has \(S(\rho)=nr+o(n)\);
(3) then reduces to the weaker entanglement-assisted ceiling
\(r\le(2-H_4)/2\). It should not be confused with an extra rate-specific
constraint stronger than that ceiling.

## 2. Collective rotation twirling and permutation twirling are different

Let
\(T_{\mathrm{rot}}(\rho)=\int_{SU(2)}U^{\otimes n}\rho U^{\dagger\otimes n}\,dU\).
For the ensemble of rotated inputs, covariance and Holevo data processing
give

\[
I_c(T_{\mathrm{rot}}\rho,N^n)-I_c(\rho,N^n)
=\chi(U:B)-\chi(U:E)
\ge-\chi(U:A)=-[S(T_{\mathrm{rot}}\rho)-S(\rho)].
\]

The twirling map has Kraus rank

\[
K_n=\sum_j(2j+1)^2=\binom{n+3}{3}.
\]

The entropy gain of any channel of Kraus rank \(K_n\) is at most
\(\log_2K_n\), by an isometric dilation and Araki--Lieb. Thus

\[
I_c(T_{\mathrm{rot}}\rho,N^n)
\ge I_c(\rho,N^n)-\log_2\binom{n+3}{3}.                    \tag{5}
\]

Write the twirled state in Schur form

\[
T_{\mathrm{rot}}\rho
=\bigoplus_j p_j\frac{I_{V_j}}{2j+1}\otimes\tau_{M_j}.
\]

For this finite sector mixture,
\(I_c(T_{\mathrm{rot}}\rho)\le\sum_jp_j I_c(\sigma_j)+H(p_j)\).
Therefore some \(j\) obeys

\[
I_c(\sigma_j,N^n)
\ge I_c(\rho,N^n)-\log_2\binom{n+3}{3}
                  -\log_2(\lfloor n/2\rfloor+1),
\quad
\sigma_j=I_{V_j}/(2j+1)\otimes\tau_{M_j}.                 \tag{6}
\]

This reduction retains the arbitrary, generally noncommutative state on
\(M_j\). The polynomial spin space is disposable at the rate level;
the multiplicity space is not.

In contrast, permutation twirling depolarizes \(M_j\) and can decrease
coherent information even on the smallest examples. For \(n=2\),
\(|01\rangle\) is pure, so its coherent information is zero. Its
permutation twirl is

\[
\frac12(|01\rangle\langle01|+|10\rangle\langle10|),
\]

whose coherent information is rigorously
\(-0.04473229027413384515\ldots<0\).

An example wholly within one multiplicity space is even cleaner.
Let \(|s\rangle=(|01\rangle-|10\rangle)/\sqrt2\) and
\(|\psi\rangle=|s\rangle_{12}|s\rangle_{34}\). Then
\(T_{\mathrm{rot}}(\psi)=\psi\), whereas permutation twirling gives
\(P_{j=0}/2\). The former has coherent information zero; the latter has

\[
I_c(P_{j=0}/2,N^{\otimes4})
=-0.060489741108981664\ldots<0.                             \tag{7}
\]

For independent verification, the Bob eigenvalues have common
denominator \(1215000\) and integer numerators

\[
(267420)_{\times2},\quad(66560)_{\times9},\quad(16224)_{\times5}.
\]

The reference--Bob eigenvalues, with the same denominator, have numerators

\[
(504696)_{\times1},\quad(58448)_{\times9},\quad(13920)_{\times2},
\quad(8112)_{\times19},\quad(2304)_{\times1}.
\]

The verifier checks exact annihilating polynomials and trace moments,
then encloses the entropy with rational logarithm series. No floating
eigenvalue is trusted.

## 3. The certified CV code can be placed into a Schur multiplicity family

This is a finite, quantitative application of (6), not a new capacity
lower bound. Take \(b=2^{40}\) independent copies of the frozen
750-qubit input from round 2. Its total coherent information is strictly
larger than \(b\cdot28/10^9\) bits. The total length is \(n=750b\).
Because \(n+3<2^{50}\), the combined cost in (6) is strictly less than
200 bits. Consequently there is a spin sector and an explicitly defined
projected multiplicity state with

\[
\frac{I_c(\sigma_j,N^n)}n
>\frac{b\cdot28/10^9-200}{750b}
>\frac{37}{10^{12}}.                                     \tag{8}
\]

The finite family is defined by taking the global Schur projections of
the tensor power of the frozen code input; the proof does not identify
which sector attains (8). The construction is global: twirling each
750-qubit block separately would incur a cost per block and is not
justified by the rate argument.

The root/operator derivation further completes the spin representation
with sublinear extra physical qubits and obtains an exact total-spin-zero
capacity formula. The max-mixed obstruction above is fully consistent
with that reduction: useful quantum information remains in a highly
nonuniform or redundantly encoded multiplicity state.

## 4. Reproducibility and status

Run `python research_round3/codes/certify_schur_tests.py`. It uses only
the Python standard library and writes `schur_tests_certificate.json`.
The theorem (1)--(6) is analytic; the finite numerical inequalities in
this note are checked by exact integer/rational computations.

The related method-family obstruction, including its scalar entropy
correction floor \((2-H_4)/(2+H_4)>0.3162568\), is proved in
`EXACT_TYPE_PURIFIER_OBSTRUCTION.md`.
