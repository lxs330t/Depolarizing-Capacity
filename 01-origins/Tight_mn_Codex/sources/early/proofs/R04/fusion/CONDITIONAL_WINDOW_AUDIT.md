# Independent audit of the conditional finite-window converse

This audits the root's proposed closure of the physical-length shift.
The additional correlation hypothesis below is **not proved** here.

Let `Q` denote the fixed depolarizing channel's quantum capacity.
Let `phi(x)=sqrt(x log2(x+1))`, fix `lambda>=1`, and suppose the single
remaining hypothesis holds with a known constant `G>=0`:

\[
 \widetilde a^{(2)}_{m,\lambda}-2a_{m,\lambda}
 \le G\phi(m)\qquad\text{for all even }m.             \tag{H}
\]

For the rank-tail choice `J` in (14) of `fusion_reduction.md`, its
unconditional completion bound (21) gives

\[
 a_{2n,\lambda}\le2a_{m,\lambda}+b\phi(n),\quad
 m=n+2J\le\min\{2n,n+4\phi(n)\},\quad
 b=20\lambda-4+2G.                                    \tag{1}
\]

Here `J<=2phi(n)`, `phi(m)<=2phi(n)` and
`E+4lambda J<=(20lambda-4)phi(n)`. All constants are explicit.
For arbitrary even `L`, put `n=2ceil(L/4)`. Padding by a pure physical
singlet gives `a_L<=a_(2n)`, and the resulting even `m` obeys

\[
 L/2\le m\le L/2+5\phi(L),\quad
 2m-L\le10\phi(L),\quad
 a_{L,\lambda}\le2a_{m,\lambda}+b\phi(L).             \tag{2}
\]

Set

\[
 K=5(20+b)=100\lambda+80+10G,
 \quad R_N=\max_{\substack{N\le r\le2N\\r\ {\rm even}}}
                  a_{r,\lambda}/r,
 \quad\varepsilon=K\phi(N)/N.
\]

The proposed conclusion is valid, in fact for **every** even `N>=16`:

\[
 \boxed{R_N\le Q\le R_N+
              K\sqrt{\log_2(N+1)/N}.}                \tag{3}
\]

To see this without an implicit length-Lipschitz assumption:

1. If `epsilon>=1`, the upper bound is immediate from `Q<=1` and
   `R_N>=0`. Thus only `epsilon<=1` needs an induction.
2. `phi(x)/x` is decreasing for `x>0`. Since `K>=180>10`,
   `epsilon<=1` implies `10phi(2N)<2N`. Thus whenever `L>2N`, the
   `m` in (2) satisfies `N<m<L`, as required by strong induction.
3. Prove
   `a_L <= (R_N+epsilon)L-Kphi(L)` for all even `L>=N`.
   On the base window `[N,2N]`, use `a_L<=R_N L` and the decreasing
   ratio `phi(L)/L`.
4. In the induction step, `R_N+epsilon<=2`. Therefore (2) gives

   `a_L <= (R_N+epsilon)L + (20+b)phi(L)-2Kphi(m)`.

   Since `m>=L/2` and `L>=16`,

   `2phi(m)/phi(L) >= 2phi(L/2)/phi(L) >= sqrt(3/2) > 6/5`.

   The middle inequality follows from
   `log2(L/2+1)>=log2(L+1)-1` and `log2(L+1)>=4`.
   Thus the last display is at most
   `(R_N+epsilon)L-Kphi(L)`, exactly because `K=5(20+b)`.
5. Divide by `L` and use the already proved capacity limit. The lower
   bound `R_N<=Q` follows from superadditivity and Fekete's lemma.

No monotonicity of `a_L/L`, no bound on adjacent optimized singlet
blocks, and no unproved equivalence of different spin sectors was used.
The larger physical length in local singlet completion has been handled
by a contracting recursion and a finite base window.

One optional constant improvement is valid:
`log binom(n+3,3)<=3log(n+1)<=3phi(n)` instead of `6phi(n)`.
This changes `b` to `14lambda-1+2G` and `K` to
`70lambda+95+10G`; the same proof works. Keeping the larger original
constants is also correct.

If finite-window certificates give `L_r<=a_r<=U_r`, one may replace the
left endpoint in (3) by `max_r L_r/r` and the upper `R_N` by
`max_r U_r/r` (or its clipping at one). Proving (H) with an explicit
`G`, and certifying those finite optimizations, remain necessary.
