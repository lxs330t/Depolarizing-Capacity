# Optimality of the branchwise flag comparison, and its precise limit

All logarithms used in entropies are base two. This note concerns only
the exact logical channel $K_4$ and its tensor powers. It does not bound
the full physical channel on its unrestricted input space.

## 1. The comparison class

Set $D=50625$, $p_0=22285/D$, $p_1=24960/D$, $p_2=3380/D$,
$s=121/160$. The Pauli part $L_0$ has Bloch multipliers

$$t=20933/22285,\qquad u=19965/22285,\qquad (t,u,t). \tag{1}$$

Consider branchwise receiver enhancements obtained as follows:

* decompose $L_0=\alpha\operatorname{id}+\beta\mathcal E+\gamma\mathcal R$,
  where $\mathcal E$ is entanglement breaking (EB), $\mathcal R$ is a
  replacer, and $\alpha,\beta,\gamma\ge0$ sum to one;
* reveal a rank-one Kraus record of the EB part, giving a rank-one
  measurement channel at the enhanced receiver;
* split the noisy trine into a sharp rank-one measurement of weight $s$
  and a uniform replacer of weight $1-s$;
* retain the original constant branch and all branch labels.

Giving a complete rank-one Kraus record is a receiver enhancement even
when the EB channel prepares nonorthogonal output states: those states
can be prepared again from the record. Pauli twirling preserves the
identity part and the weights, maps a replacer to $\mathcal R(\rho)=I/2$,
and preserves EB. It therefore suffices, for necessary constraints on
the three weights, to consider a unital diagonal EB residual.

For a unital diagonal qubit map with Bloch multipliers
$(\lambda_x,\lambda_y,\lambda_z)$, EB is equivalent to
$|\lambda_x|+|\lambda_y|+|\lambda_z|\le1$. Here the residual multipliers
before normalization are $(t-\alpha,u-\alpha,t-\alpha)$, so

$$\beta\ge f(\alpha):=2|t-\alpha|+|u-\alpha|,\quad
\gamma=1-\alpha-\beta\ge0. \tag{2}$$

Here is an elementary proof of this criterion. An EB measure-and-prepare
map has a Bloch matrix $M=\sum_x c_x r_x n_x^{\mathsf T}$, with
effects $F_x=c_x(I+n_x\cdot\sigma)$, $\sum_x c_x=1$, and
$|r_x|,|n_x|\le1$. Its nuclear norm obeys
$\|M\|_*\le\sum_x c_x|r_x||n_x|\le1$. For a diagonal matrix this
is the stated sum of absolute multipliers. Conversely each signed
coordinate vertex is a projective measurement followed by preparation
along that coordinate (with or without a bit flip). Their convex hull,
including the zero matrix, is exactly the octahedron. This proves
necessity and sufficiency without a separability classification theorem.

Write

$$e_b=p_2+p_1(1-s)=9464/D. \tag{3}$$

The probabilities of enhanced quantum transmission $Q$, rank-one
classical measurement $C$, and erasure $E$ are

$$a=p_0\alpha,\quad d=p_1s+p_0\beta,\quad
e=e_b+p_0\gamma. \tag{4}$$

The competing binary experiments have laws $P=(a,d,e)$ and
$P^{\leftrightarrow}=(e,d,a)$. Their product total variation gives the
entropy coefficient

$$g_\ell(P)=\tfrac12\|P^{\otimes\ell}-(P^{\leftrightarrow})^{\otimes\ell}\|_1.
\tag{5}$$

## 2. A constructive binary-experiment comparison

For $a>e\ge0$ put $r=a+e$, $\mu=a-e$, and $v=\mu/r$.
Suppose a second symmetric ternary experiment has parameters
$(r',\mu',v')$ satisfying

$$\mu'\ge\mu,\qquad v'\ge v. \tag{6}$$

Then it can be converted into the first experiment by a stochastic map
which is the same under both hypotheses.

If $r'\ge r$, erase each nonzero output with probability $1-r/r'$.
The resulting nonzero mass is $r$ and its difference is $rv'\ge rv=\mu$.
Flip the two nonzero labels symmetrically with probability
$[1-\mu/(rv')]/2$. This gives exactly the target difference $\mu$.

If $r'<r$, convert a fraction $(r-r')/(1-r')$ of zero outcomes into
an unbiased pair of nonzero outputs. The new nonzero mass is $r$ and
its difference is still $\mu'\ge\mu$. Symmetric flipping with
probability $[1-\mu/\mu']/2$ finishes the construction. The limiting
cases $r'=1$ or zero flipping follow by continuity.

Applying this common stochastic map independently on each coordinate
and using the elementary $\ell_1$ contraction of stochastic matrices
proves

$$g_\ell(P')\ge g_\ell(P),\qquad \ell\ge1. \tag{7}$$

This is a constructive instance of binary statistical comparison; no
quantum SDPI tensorization is assumed.

## 3. The canonical enhancement minimizes every flag-TV coefficient

For fixed $\alpha$, increasing $\beta$ decreases $e$, increases $\mu$,
and decreases $r$, hence increases $v$. It is enough to minimize with
$\beta=f(\alpha)$, i.e. to take the largest feasible replacer weight.

On the three intervals separated by $u<t$,

$$f(\alpha)=\begin{cases}
2t+u-3\alpha,&\alpha\le u,\\
2t-u-\alpha,&u\le\alpha\le t,\\
3\alpha-2t-u,&t\le\alpha.
\end{cases} \tag{8}$$

For these minimal-$\beta$ points the derivatives are

$$\begin{array}{c|ccc}
 &\alpha<u&u<\alpha<t&\alpha>t\\ \hline
\mu'/p_0&-1&1&5\\
r'/p_0&3&1&-3\\
v' r^2/p_0&-(r+3\mu)&r-\mu&5r+3\mu.
\end{array} \tag{9}$$

The global minimum of $\mu$ is at $\alpha=u$ and is strictly positive,
as computed below. Consequently $\mu>0$ on every feasible point of
this class. Since $r-\mu=2e\ge0$, equation (9) proves that $v$ is also
minimized at $\alpha=u$. Equations (6)--(7) therefore imply

$$g_\ell(P)\ge g_\ell(P_*),\qquad\ell\ge1, \tag{10}$$

where the canonical point is

$$\alpha_*=19965/22285,\quad\beta_*=1936/22285,\quad
\gamma_*=384/22285, \tag{11}$$

$$P_*=(a_*,d_*,e_*)=(19965,20812,9848)/50625. \tag{12}$$

This point is feasible through the exact identity

$$L_0={19965\operatorname{id}+968\Delta_x+968\Delta_z+384\mathcal R\over22285},
\quad\Delta_j(\rho)={\rho+\sigma_j\rho\sigma_j\over2}. \tag{13}$$

Indeed its Pauli weights are respectively
$19965+484+484+96=21029$, $484+96=580$, $96$, $484+96=580$.

The sharp-trine/replacer split also uses the maximum possible replacer
weight within that classical branch. If $F_i=(I+s n_i\cdot\sigma)/3$
and $\gamma r_i I$ is any replacer part of its $i$th effect, positivity
requires $\gamma r_i\le(1-s)/3$. Summing yields $\gamma\le1-s$;
the uniform replacer attains this. Decreasing this erasure contribution
at fixed $a$ increases both $\mu$ and $v$, so cannot improve (5).

At the canonical point $a_*-e_*=10117/50625$. In the degradable
enhancement the single-letter coherent information equals
$(a-e)S(\rho)$, so this also minimizes its capacity upper cost within
the indicated comparison class.

## 4. What optimality says, and what it does not say

The exact canonical values satisfy

$$g_6(P_*)=0.4801467207788849\ldots<1/2,
\qquad g_7(P_*)=0.5139424356187356\ldots>1/2. \tag{14}$$

Thus optimizing these branchwise decomposition weights cannot make the
**flag-TV sufficient certificate** prove zero tilted objective at seven
uses. This does not prove a positive objective at seven uses. It does
not exclude sharper POVM-dependent entropy inequalities, keeping the
physical channel's postprocessing loss, different enhancement classes,
or a proof for the full singlet channel.

The two-use coefficient is already sharp for the enhanced channel.
For

$$\tau_Y={I\otimes I+Y\otimes Y\over4}
 =\tfrac12|+Y,+Y\rangle\langle+Y,+Y|
 +\tfrac12|-Y,-Y\rangle\langle-Y,-Y|, \tag{15}$$

all fine classical measurement vectors lie in the $xz$ plane and are
unbiased on $|\pm Y\rangle$. A GHZ purification shows that each
single-site classical record is independent of the reference.
The exact two-use identity in the kernel note therefore gives

$$I_c(\tau_Y,\widehat K_4^{\otimes2})
=g_2(P_*)S(\tau_Y)=722728129/2562890625>0. \tag{16}$$

It follows that a proof of ordinary two-use $I_c\le0$ for the physical
$K_4$ cannot result from replacing it by this enhancement alone.
The discarded information is quantitatively necessary.

The algebraic certificate is `certify_comparison_optimality.py`.
