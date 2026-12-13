# 环空间增益的常数倍双侧界

本篇加强第 05、06 篇。特别地，给完整量子容量的可达下界中可以保留一个与噪声无关的正常数前因子。暂不主张前因子有极限。

## 1　离散色散关系

使用第 05 篇的图和环境消息。令
\[
 h=\ln(z\nu)>0,\qquad
 \theta=\arccos\frac{1/z-2q}{2\sqrt{wq}},\qquad
 T_*=\frac{\pi\ell}{2\theta}.
\]
取 \(p,z\) 在 \(p_\times,z_\times\) 的固定小邻域。小 h 时 \(\theta>0\)，且
\[
 T_*=\frac{\pi\sigma_p}{\sqrt{8h}}+O(\sqrt h).
\]
**定理 B。** 存在与这两个参数无关的 \(0<c<C<\infty\)，使
\[
 c e^{-T_*}\le \liminf_n \mathbb E D_E/n
 \le \limsup_n\mathbb E D_E/n\le C e^{-T_*} . \tag{34}
\]
这个式子单独讨论环境熵，允许 \(z\eta^2>1\)。对 \(z=\eta^{-2}\)，以及第 06 篇规定的那一整个局部分支数优化，实际相干信息每位超额满足
\[
 \boxed{\quad \Delta_{\rm graph}(p)=
 \Theta\!\left(\exp[-B_L/\sqrt{p-p_\times}]\right),\qquad
 B_L=\pi\sigma_\times/\sqrt{8g'(p_\times)}.\quad} \tag{35}
\]
这里 \(\Theta\) 在指数外。进而无条件有某个 \(c'>0\) 使
\[
 Q(N_p)-H(p)\ge c'\exp[-B_L/\sqrt{p-p_\times}]
 \qquad(0<p-p_\times\text{ 充分小}).\tag{36}
\]
这是本轮最强的左端结果。

## 2　上界第一步，控制每个对数似然窗口

记 \(K(x)=e^{-|x|/2}\)，对 BMS 观测 a 令 \(M_a=K*\tilde a\)，其中 \(\tilde a\) 是有限 L 上按 \(e^{-L/2}\) 重加权的偶测度，此处星号是实轴普通卷积。两个事实为
\[
 0\le M_a(x)\le e^{-|x|/2},\qquad
 M_{a\boxast b}(x)\le M_a(x)+M_b(x). \tag{37}
\]
第一条对 \(x\ge0\) 用 \(K(x-L)\le e^{-x/2} e^{L/2}\)，负侧由对称性。为证第二条，记 \(t=|\tanh(L/2)|\)。给定其大小后，将正负两项合起来，\(M_a(x)\) 是如下函数在 t 上的期望（取 \(x\ge0\)）
\[
 f_x(t)=
 \begin{cases}
 e^{-x/2},&t\le\tanh(x/2),\\
 (1-t)\cosh(x/2),&t\ge\tanh(x/2).
 \end{cases}
\]
两式在接点一致，函数是常数与仿射函数的最小值。于是 \(f_x\) 非负凹递减，\(f_x(1)=0\)，\(f_x(tu)\le f_x(t)+f_x(u)\)。在校验处 t 相乘便得 (37)。

现在独立地以概率 \(\alpha\) 将每一位真实值额外告知解码者。变量信道 \(\mathcal W_\alpha\) 的有限倾斜测度成为 \((1-\alpha)\tilde{\mathcal W}\)。令 \(a_j,b_j\) 为使用它的变量、校验树消息，\(M(x)=\limsup_j M_{a_j}(x)\)。由 (37) 和变量更新，
\[
 M(x)\le z(1-\alpha)
  [\,2q M(x)+\sqrt{wq}(M(x-\ell)+M(x+\ell))\,].\tag{38}
\]
当 \(z(1-\alpha)\nu\le1\)，第 05 篇的临界论证仍适用，或者直接在取到最大值的格点上使用 (38) 并向外传播。由两侧指数尾，这时 \(M=0\)。

若 \(h_\alpha=h+\ln(1-\alpha)>0\)，用 \(z(1-\alpha)\) 代替 z，得到 \(\theta_\alpha,T_\alpha\)。式 (38) 正好是
\[
 2\cos(\theta_\alpha)M(x)\le M(x-\ell)+M(x+\ell).
\]
在每条步长为 \(\ell\) 的格上对 \(|x|\le T_\alpha-2\ell\) 使用
\(b(x)=\cos(\theta_\alpha x/\ell)\) 作正比较函数。它在内部满足等式，在两侧第一个外部格点仍至少为 \(c/T_\alpha\)。因此 \(M(x)/b(x)\) 在内部不超过两个相邻值的加权平均，最大值在边界上由 (37) 控制。得到
\[
 M(x)\le C T_\alpha e^{-T_\alpha/2}
 \quad (|x|\le T_\alpha-2\ell),\qquad
 \int_{\mathbb R} M(x)^2dx\le C T_\alpha^3 e^{-T_\alpha} .\tag{39}
\]
这一步使用的是正实函数的离散最大值原理，无需假设 BP 密度极限存在。

## 3　上界第二步，积分消去三次因子

倾斜熵核 \(\kappa(x)=e^{x/2}\ln(1+e^{-x})\) 满足
\[
 \kappa(x)\le C(2+|x|)e^{-|x|/2}=C(K*K)(x).
\]
所以未被揭示的根位条件熵，用树给出的上界为
\[
 \mathcal H(\mathcal W*b_j*b_j)
 \le C\int M_{\mathcal W*b_j}(x) M_{b_j}(x)dx
 \le C\nu\int M_{b_j}(x)^2dx .
\]
末步用卷积的二范数界。根位自身只经过 \(\mathcal W\)，其余变量经过 \(\mathcal W_\alpha\)。由 (37)、(39) 和指数可积上界，深度趋无穷的上极限至多 \(C T_\alpha^3 e^{-T_\alpha}\)，在 \(h_\alpha\le0\) 时为零。

固定 n、图及原通道数据模型，独立地以概率 \(\alpha\) 揭示真实比特。令 \(H_n(\alpha)\) 为给定这些信息后整字的平均条件熵。逐项微分关于 \(\alpha\) 的多项式，或每次单独改变一位的揭示概率，给出
\[
 -H_n'(\alpha)=\sum_i H_{\rm nat}(U_i\mid\text{原观测、图、其余位的随机揭示}).
\]
右边对揭示位置及观测取平均。\(H_n(1)=0\)，故从 0 积到 1 恰为 \(D_E\)。将每个根位的上界先在固定深度取 \(n\to\infty\)，再取深度极限。各项用 \(\ln 2\) 支配，可以用反向 Fatou 处理上极限。得到
\[
 \limsup_n\mathbb E D_E/n
 \le C\int_{h_\alpha>0} T_\alpha^3 e^{-T_\alpha}\,d\alpha
 \le C' e^{-T_*}. \tag{40}
\]
最后一个换元完全由色散式给出
\[
 1-\alpha=\frac{1}{z[2q+2\sqrt{wq}\cos(\pi\ell/(2T_\alpha))]}.
\]
因此 \(0<d\alpha/dT_\alpha\le C T_\alpha^{-3}\)，积分从 \(T_*\) 到无穷。这一步在指数以外没有留下额外的 h 的幂。其物理含义是平均逐比特不确定性只在很窄的一段揭示概率内有贡献。相关面积法背景见 [Area Theorems for Quantum Error Correction](https://arxiv.org/abs/2610.22710)。这里直接使用的是经典的随机揭示恒等式。

## 4　下界第一步，保留检查项的方向

仍使用第 05 篇的 (28)。记 \(v_l=\mathbb E\tanh^{2l}(L_V/2)\)，\(c_l=[2l(2l-1)]^{-1}\)。除了变量项 \(\mathcal H(\mathcal W*U*U)\)，其余项等于
\[
 -\sum_{r=2,4}\omega_r\sum_{l\ge1}c_l[1-r v_l^{r-1}+(r-1)v_l^r],\qquad
 \omega_r=\lim m_r/n .
\]
这是第 05 篇的替换增量，亦可直接由异或熵级数代入。因
\[
 1-rv^{r-1}+(r-1)v^r=\int_v^1 r(r-1)t^{r-2}(1-t)\,dt\le\tbinom r2(1-v)^2,
\]
且 \(\sum c_l(1-v_l)^2=\mathcal H(V*V)\)，故得到精确单侧界
\[
 \liminf_n\mathbb E D_E/n\ \ge\
 \mathcal H(\mathcal W*U*U)-z\,\mathcal H(V*V).\tag{41}
\]

## 5　下界第二步，取满归一化的格点余弦

取整数 \(m\) 充分大。以下 m 表示半宽，与图顶点数无关。令
\[
 \vartheta_m=\frac{\pi}{2(m+1)},\qquad
 f_i=\cos(i\vartheta_m){\bf1}_{|i|\le m},\qquad
 A_m=\sum_i e^{i\ell/2} f_i .
\]
此处 i 是整数。试探消息 V 在 \(L=i\ell\) 的实际概率为 \(e^{i\ell/2}f_i/A_m\)，全部质量都在有限点上。记 \(\nu_m=2q+2\sqrt{wq}\cos\vartheta_m\)。在整数格上
\[
 \tilde{\mathcal W}*f\ge\nu_m f
\]
逐点成立，内部由余弦加法公式，外部由非负性。于是
\[
 \mathcal H(\mathcal W*V*V)\ge\nu_m\mathcal H(V*V),\qquad
 \mathcal H(V*V)\ge(\ln2)\frac{m+1}{A_m^2}. \tag{42}
\]
第二式只计总似然为零的项，用 \(\sum f_i^2=m+1\)。在根的固定小邻域内，以下比较常数统一
\[
 A_m\asymp e^{m\ell/2}/m,\quad
 f_i/A_m\le C(1+r_i)e^{-m\ell/2},\quad
 \Pr(|L_V|\le |i|\ell)\le C(1+r_i)e^{-r_i\ell/2},\qquad r_i=m-|i|.
\]
确实 \(f_i=\sin((r_i+1)\vartheta_m)\) 在支撑内与 \((r_i+1)/m\) 同阶，余下只需几何级数求和。

**校验合并的损失。** 现在证明
\[
 \mathcal H(\mathcal W*U*U)
 \ge z^2 \mathcal H(\mathcal W*V*V)-C e^{-m\ell}. \tag{43}
\]
在两个独立的校验分支上分别有 \(j,k\in\{1,3\}\) 个独立 V。先条件于各消息的绝对 L 大小，即每个消息都是已知可靠度的二元对称观测。异或消息的可靠度是乘积，故它弱于其中任意一个输入可靠度。两条分支各自挑出一个绝对 L 最小的输入（并列则确定地打破），用这两个可靠度替换输出只会降低根熵。这是因为低可靠度的二元对称信道可由高可靠度的串联得到。对所有 \(jk\) 种选择分开计数，若不要求它们被选中，贡献是 \(jk\mathcal H(\mathcal W*V*V)\)。给定候选绝对值 \(|i|\ell, |i'|\ell\)，未被选中的概率用并集界，至多
\[
 2\Pr(|L_V|\le |i|\ell)+2\Pr(|L_V|\le |i'|\ell).
\]
其中各事件只依赖绝对值，与条件符号独立。因而损失可在倾斜求和中按同一权重扣除。对称后它至多为
\[
 C\sum_{i,i'}\frac{f_i f_{i'}}{A_m^2}
 (1+r_i)e^{-r_i\ell/2}\,(1+|i+i'|)e^{-|i+i'|\ell/2}.
\]
这里用到 \(\kappa\) 的尾界及 \(\mathcal W\) 的有限步长。代入上一段的上界，再用 \(r_{i'}\le r_i+|i+i'|\)。对 \(r_i\ge0,\ i+i'\in\mathbb Z\) 求和只有多项式乘指数衰减的可和常数，且每个 \(r_i\) 至多对应两个 i。这给出 \(Ce^{-m\ell}\)。最后对 j,k 平均，\(\mathbb E jk=z^2\)，得到 (43)。

## 6　配平

将 (41)–(43) 合并，有
\[
 \liminf_n\mathbb E D_E/n
 \ge z(z\nu_m-1)\mathcal H(V*V)-C e^{-m\ell}.
\]
取 \(m=\lceil T_*/\ell\rceil+K_1\)，其中 \(K_1\) 为充分大但固定的正整数。由余弦差和 \(\theta=\pi/(2T_*/\ell)\) 可知，当 \(T_*/\ell\) 大于 \(2K_1+4\) 时，\(z\nu_m-1\ge c K_1/m^3\)，c 可取与 \(K_1\) 无关。由 (42)，\(\mathcal H(V*V)\ge c'm^3 e^{-m\ell}\)。先选 \(K_1\) 抵掉 (43) 的固定常数，再取临界极限，便得到 \(c'' e^{-T_*}\)。连同 (40) 证毕 (34)。

对于 \(z=\eta^{-2}\)，有 \(h=g\) 和 \(T_*=B_L/\sqrt{p-p_\times}+O(\sqrt{p-p_\times})\)，由 (22) 得 (36)。对于第 06 篇的优化，若 \(y=\ln(z\eta^2)>0\) 且有正收益，那里已经证明 \(y\le C e^{-b_0/(3\sqrt{2g})}\)。此时 \(T_*(g+y)=T_*(g)+o(1)\)，因为导数为 \(O(g^{-3/2})\)。若 \(y\le0\)，则相应 T 只会更大。故同样得到 (35)。在这个族的最优指数常数处，额外乘 \((p-p_\times)^\xi\) 且固定 \(\xi\ne0\) 与双侧常数倍界不相容。完整容量若有更小的指数常数或更早的开启点，则不受这一前因子排除的约束。

