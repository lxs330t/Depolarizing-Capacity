# Exact random-walk reduction and its continuous asymptotic

This is an exact classical reduction of the coefficient in the flag
comparison, not a Gaussian approximation to the logical quantum
channel. Set

$$a=19965/50625,\quad d=20812/50625,\quad e=9848/50625,
\quad\mu=a-e=10117/50625. \tag{1}$$

Let independent $Z_i$ have probabilities $a,d,e$ at $+1,0,-1$, and
write $S_n=\sum_{i=1}^n Z_i$, $S_0=0$. The exact entropy coefficient is

$$g_n=\mathbb P(S_n>0)-\mathbb P(S_n<0). \tag{2}$$

The likelihood ratio of a flag word against its $Q/E$-swapped word is
$(a/e)^{\#Q-\#E}$. Thus (2) is exactly the total variation distance
between the two product flag laws. No limiting approximation is used.

## Return probabilities and an exact generating function

Let $u_n=\mathbb P(S_n=0)$. Only $S_n=-1,0,1$ affect the change of its
sign after one step, so

$$g_{n+1}-g_n=\mu u_n+a\mathbb P(S_n=-1)-e\mathbb P(S_n=1).
\tag{3}$$

Swapping every positive and negative step gives
$\mathbb P(S_n=1)=(a/e)\mathbb P(S_n=-1)$, hence

$$g_{n+1}-g_n=\mu u_n,\qquad g_n=\mu\sum_{k=0}^{n-1}u_k.
\tag{4}$$

The return probability and its generating function are

$$u_n=\sum_{j=0}^{\lfloor n/2\rfloor}
{n!\over j!j!(n-2j)!}(ae)^j d^{n-2j}, \tag{5}$$

$$U(z)=\sum_{n\ge0}u_nz^n
={1\over\sqrt{(1-dz)^2-4ae z^2}}. \tag{6}$$

To prove (6), first expand
$u_n=[w^0](aw+d+ew^{-1})^n$. Changing variables
$w=\sqrt{e/a}\exp(i\theta)$ yields the exact integral

$$u_n={1\over2\pi}\int_{-\pi}^{\pi}
(d+2\sqrt{ae}\cos\theta)^n\,d\theta. \tag{7}$$

For small $z$, sum the geometric series inside (7). The elementary
substitution $x=\tan(\theta/2)$ evaluates
$\int(A-B\cos\theta)^{-1}d\theta=2\pi/\sqrt{A^2-B^2}$
for $A>|B|$, giving (6). Absolute convergence extends it to $z=1$,
because

$$\zeta=d+2\sqrt{ae}=1-(\sqrt a-\sqrt e)^2<1. \tag{8}$$

Since $(1-d)^2-4ae=(a-e)^2$, $U(1)=1/\mu$. Therefore

$$g_n\uparrow1,\qquad 1-g_n=\mu\sum_{k=n}^{\infty}u_k. \tag{9}$$

The tilted zero certificate requires $g_n\le1-1/\lambda$. For every
fixed finite $\lambda>1$ this condition eventually fails. This is a
limitation of the comparison certificate, not proof of a positive
objective for the original channel.

## A genuine Gaussian limit, in the correct variable

Put $b=\sqrt{ae}$ and $\zeta=d+2b$. Under the exponentially tilted
symmetric law with probabilities $b/\zeta,d/\zeta,b/\zeta$,
$u_n=\zeta^n\mathbb P_{\mathrm{sym}}(S_n=0)$. Equivalently use (7).
For $|\theta|$ small,

$$\log{d+2b\cos\theta\over\zeta}
=-{b\over\zeta}\theta^2+O(\theta^4). \tag{10}$$

The only point on $[-\pi,\pi]$ at which
$|d+2b\cos\theta|=\zeta$ is $\theta=0$: $d>0$ excludes a second
point of equal absolute modulus at $\pi$. Split (7) into a small
neighborhood of zero and its complement. On the complement the
absolute value is at most $\zeta(1-c)$ for some $c>0$. Near zero,
$|\log[(d+2b\cos\theta)/\zeta]|$ has a quadratic lower bound,
so the substitution $x=\sqrt n\theta$, Taylor expansion (10), and
dominated convergence by a Gaussian prove

$$u_n\sim\zeta^n\sqrt{\zeta\over4\pi b n}. \tag{11}$$

For the tail in (9), the same local argument gives a uniform bound
$u_k\le C\zeta^k/\sqrt{k}$ for sufficiently large $k$. Write $k=n+j$;
after division by $\zeta^n/\sqrt n$, dominated convergence in the sum
over $j$ is valid with a geometric dominating sequence. Consequently

$$1-g_n\sim{\mu\over1-\zeta}\,
\zeta^n\sqrt{\zeta\over4\pi b n}. \tag{12}$$

In particular, the critical coefficient for this certificate grows as

$$\lambda_n^{\mathrm{crit}}={1\over1-g_n}
\sim{1-\zeta\over\mu}
\sqrt{4\pi b n\over\zeta}\,\zeta^{-n}. \tag{13}$$

Here $\zeta=0.9650551503697395\ldots$ and
$\mu=0.1998419753086419\ldots$. For finite computations one should use
the exact rational sum (5), rather than this asymptotic. A simple
all-$n$ tail bound is also available:

$$1-g_n=\sum_w\min\{P^n(w),P_{\mathrm{swap}}^n(w)\}
\le\sum_w\sqrt{P^n(w)P_{\mathrm{swap}}^n(w)}=\zeta^n. \tag{14}$$

This is the useful discrete-to-continuous lesson here: first derive an
exact operator-to-flag dictionary; then use exponential tilting and a
Gaussian local limit to analyze its coefficient. A central limit for
representation ranks alone would not control channel entropies or
arbitrary multiplicity coherences. Conditional bosonic entropy-power
inequalities, in particular, have additional conditional-independence
assumptions that are absent in this problem.

`certify_walk_generating.py` checks (4)--(6) at finite orders, the
exact $g_6,g_7$ inequalities, and a rational outward bracket for $\zeta$.
