# 量子凸分裂和随机码的熵指数

2026-12-13 独立研究稿。研究目标是判定实际无辅助量子编码的正增益何时出现。下述凸分裂比较也适用于任意有限维状态，所有熵及散度用 nat，最后转为 bit。全文对数为自然底。本附录尚需外部复核，未作首创性判断。

## 1　任意权重的一步比较

设 \(\rho_{AB}\) 为一态，\(\tau_A\) 为参考态，限制到 \(S=\tau_A\otimes\rho_B\) 的支撑并假设 \(\operatorname{supp}\rho\subseteq\operatorname{supp}S\)。令 \(t_i\ge0,\ \sum_{i=1}^M t_i=1\)，并定义
\[
\Omega=\sum_i t_i \rho_{A_i B}\otimes\tau_{A_{\ne i}}^{\otimes(M-1)},\qquad
\Sigma=\tau_A^{\otimes M}\otimes\rho_B,\qquad
G(t)=D((1-t)S+t\rho\Vert S).
\]
上式 \(\tau_{A_{\ne i}}^{\otimes(M-1)}\) 表示每个未选位置各放一份 \(\tau_A\)。

**命题 1。** 对任意这样的数据，
\[
\boxed{\qquad
\sum_i G(t_i)\le D(\Omega\Vert\Sigma)\le 2\sum_i G(t_i).\qquad}
\tag{1}
\]

**下界。** \(\Omega_{A_iB}=(1-t_i)S+t_i\rho\)。直接展开，相对熵与各边缘相对熵之和的差为
\[
\sum_i S_{\rm vN}(A_i|B)_\Omega-S_{\rm vN}(A_1\ldots A_M|B)_\Omega\ge0
\]
即强次可加性。

**上界。** 写 \(\rho_i=\rho_{A_i B}\otimes\tau_{A_{\ne i}}^{\otimes(M-1)}\)。由相对熵恒等式及迹掉其他位置的数据处理，
\[
\begin{aligned}
D(\Omega\Vert\Sigma)
&=\sum_i t_i[D(\rho_i\Vert\Sigma)-D(\rho_i\Vert\Omega)]\\
&\le\sum_i t_i[D(\rho\Vert S)-D(\rho\Vert S+t_i(\rho-S))]\\
&=\sum_i t_i[G(t_i)+(1-t_i)G'(t_i)] .
\end{aligned}
\tag{2}
\]
可去掉零权重，若有权重为 1 则命题平凡。令 \(S_t=S+tD_0,\ D_0=\rho-S\)，\(0<t<1\)。则
\[
G''(t)=\operatorname{Tr} D_0\,D\!\ln_{S_t}[D_0],\qquad
D\!\ln_X[Y]=\int_0^\infty(X+zI)^{-1}Y(X+zI)^{-1}\,dz .
\]
若 \(0\le v\le u<1\)，有 \(S_u\ge(1-u)S_v/(1-v)\)。二次型 \(Y\mapsto\operatorname{Tr}Y D\!\ln_X[Y]\) 随正矩阵 \(X\) 反序，且在 \(X\) 扩大 \(a\) 倍时缩小 \(a\) 倍。反序性来自矩阵向量化后对 \((X+zI)^{-\mathsf T}\otimes(X+zI)^{-1}\) 分别比较两个因子。因此 \(h(u)=(1-u)G''(u)\) 非增且非负。

因 \(G(0)=G'(0)=0\)，在 \([0,t]\) 按 \(du/(1-u)\) 作测度，\(t-u\) 与 \(h(u)\) 同向单调，Chebyshev 积分不等式给
\[
G(t)=\int_0^t(t-u)h(u)\frac{du}{1-u}
\ge\frac{t+(1-t)\ln(1-t)}{-\ln(1-t)}G'(t).
\]
令 \(L(t)=t+(1-t)\ln(1-t)\ge t^2/2\)，得
\[
 t[G(t)+(1-t)G'(t)]\le\frac{t^2}{L(t)}G(t)\le2G(t).
\]
与 (2) 合并证毕。此证明没有出现维数因子或生成元个数。保留 \(t^2/L(t)\) 可改善有限权重常数。

**经典标签的特例。** 若 \(\rho_{AB}=\sum_x p_x|x\rangle\langle x|\otimes\sigma_x,\ \tau_A=\rho_A,\ T=\sum_xp_x\sigma_x\)，则
\[
D(\Omega\Vert\Sigma)=\mathbb E_{\{X_i\}}\ D\left(\sum_i t_i\sigma_{X_i}\Big\Vert T\right),\qquad
G(t)=\sum_xp_xD((1-t)T+t\sigma_x\Vert T)
\]
其中 \(X_i\) 独立同分布。因而完全量子的一步比较立刻给出独立码本下的期望熵误差。

## 2　任意有限维状态的精确 i.i.d. 指数

设 \(\rho\ne S\)，令
\[
 \psi(s)=\ln\operatorname{Tr}\Big(S^{(1-s)/(2s)}\rho S^{(1-s)/(2s)}\Big)^s,\qquad \psi(1)=0 .
\]
令 \(\Omega_k\) 和 \(\Sigma_k\) 为第 1 节中把 \(\rho,S,\tau_A,\rho_B\) 都替换为 \(k\) 重张量，权重 \(1/M_k\)，且 \(k^{-1}\ln M_k\to R\ge0\) 时的两态。

**命题 2。** 有精确指数
\[
\boxed{
\lim_{k\to\infty}-\frac1k\ln D(\Omega_k\Vert\Sigma_k)
=\max_{1\le s\le2}\{(s-1)R-\psi(s)\}.}
\tag{3}
\]
若 \(\rho=S\)，散度恒为零，故排除。经典标签情形是独立码本、平均信号固定、以普通相对熵计量的 soft covering 误差。这里不优化参考边缘，也不把期望值换成最优码本。第 1 节比较表明只需计算 \(M_k G_k(1/M_k)\) 的指数。

**上界。** 首先 \(D(\Omega_k\Vert\Sigma_k)\le kD(\rho\Vert S)\)，给出 \(s=1\) 的界。若 \(R=0\)，这一上界足够处理该侧。设 \(R>0\)。对任意态 \(A,T\)，写
\[
F(u)=\operatorname{Tr}(T+uA)[\ln(T+uA)-\ln T]-u.
\]
由广义相对熵的 [Frenkel 积分式](https://arxiv.org/abs/2208.12194)，
\[
 F(u)=u^2\int_0^\infty\frac{\operatorname{Tr}(A-zT)_+}{1+uz}\,dz .
\]
若 \(P\) 是 \(A-zT\) 的正谱投影，用 Schatten Hölder 及 \(s'=s/(s-1)\) 得
\[
 \operatorname{Tr}PA
 \le Z_s(A\Vert T)^{1/s}\|T^{1/(2s')}P T^{1/(2s')}\|_{s'}
 \le Z_s(A\Vert T)^{1/s}(\operatorname{Tr}PT)^{1/s'}.
\]
最后一步可将非零谱移到 \(P T^{1/s'}P\) 上，再在其特征向量上用标量 Jensen。由 \(\operatorname{Tr}PA\ge z\operatorname{Tr}PT\) 得 \(\operatorname{Tr}(A-zT)_+\le z^{1-s} Z_s(A\Vert T)\)。代入给 \(1<s<2\) 时
\[
 F(u)\le C_s u^s Z_s(A\Vert T),\qquad C_s=\int_0^\infty\frac{x^{1-s}}{1+x}\,dx<\infty.
\]
令 \(A=\rho^{\otimes k},T=S^{\otimes k}, t=1/M_k,\ u=t/(1-t)\)，则
\[
 G_k(t)=(1-t)F(u)+t+\ln(1-t)\le (1-t)F(u).
\]
与 (1) 合并，得 (3) 左侧的下极限至少为右侧，对 \(s=2\) 用连续性即可。

**下界。** 记 \(\bar A\) 为 \(A\) 按 \(T\) 的谱块做 pinching 后的矩阵，令 \(X=T^{-1}\bar A\)。由于本征值数 \(v_k\) 至多为 \(k\) 的固定次多项式，对任意固定 \(s>1\)，
\[
\frac1k\ln\operatorname{Tr}T X^s\longrightarrow\psi(s).
\tag{4}
\]
事实上，pinching 收缩 Schatten \(s\) 范数，且 \(T^{(1-s)/(2s)}A T^{(1-s)/(2s)}\) 受其压缩的 \(v_k\) 倍支配，取 \(s\) 次幂的迹进行比较。因而 \(\psi\) 在 \(s>1\) 凸，且由固定支撑、非零谱的光滑性可微，有 \(\psi'(s)\ge\psi'(1)=D(\rho\Vert S)>0\)。

以 \(T\) 为标量谱测度，按 \(X^s/\operatorname{Tr}TX^s\) 重加权。对任何 \(\epsilon>0\)，此时 \(k^{-1}\ln X\) 在 \([\psi'(s)-\epsilon,\psi'(s)+\epsilon]\) 外的概率趋零。这可直接由 (4) 对 \(s\pm\delta>1\) 用 Markov 不等式，先以可微性选择充分小的固定 \(\delta\)。零特征值不带权重。

记 \(f(x)=x\ln x-x+1\)。对 \(x\ge2\)，由 \(f(1+z)\ge z^2/[2(1+z)]\) 有
\[
 M f(1+(x-1)/M)\ge \tfrac1{16}\min(x^2/M,x).
\]
按 \(T\) 做 pinching 不增相对熵，将 \(M_kG_k(1/M_k)\) 的积分限制于上述典型区间，除以 \(X^s\) 换成重加权测度并令 \(\epsilon\downarrow0\)，从而
\[
\liminf_k\frac1k\ln[M_kG_k(1/M_k)]
\ge\psi(s)-(s-1)\psi'(s)-(R-\psi'(s))_+ .
\tag{5}
\]
若 (3) 右侧在内部取最大，取 \(\psi'(s)=R\)。若最大值在 2，取 \(s=2\)，此时 \(R\ge\psi'(2)\)。若最大值在 1，则 \(R\le\psi'(1)\)，由 \(s\downarrow1\) 得零。至此得 (3)。

## 3　如何利用轨道来推翻 hashing 等号

记号见同目录 [Rényi 提升](renyi_lift_CN.md)。在 \(\ell\) 位任意种子 \(\rho\) 的 Pauli 共轭轨道上均匀取样，Bob 平均态为 \(\pi\)，环境平均态为 \(W\)。各轨道输出与种子输出分别相差保留基准的酉共轭。Bob 由 Pauli 协变性可知，环境端作用仅为错误标签上的对角符号。故第 2 节的 \(\psi\) 恰好对应于种子输出及原基准。取 \(M_k\) 个独立的 \(k\) 重轨道样本，均匀混合成单一真实输入。其平均超额恰为两端期望相对熵之差。码本索引没有免费传送给 Bob。

若存在某个 \(1<s<2\) 满足 \(\psi_E(s)>\psi_B(s)\)，取 \(R=\psi'_E(s)\)。此时环境的熵误差衰减指数恰为 \((s-1)R-\psi_E(s)\)，而 Bob 衰减指数至少是 \((s-1)R-\psi_B(s)\)，后者严格更大。因此存在真实物理输入产生严格正超额。反向，若所有 \(1\le s\le2\) 都有 \(\psi_E(s)\le\psi_B(s)\)，则对于此固定种子的任何 \(R\)，用比较两个严格不同的指数的方法都得不到正增益。两侧指数相同时仍需考察更低阶行为。

## 4　任意种子的临界系数

下文允许 \(p\downarrow p_\times\)，令 \(g=\ln(\nu/\eta^2)\)，记 \(\chi>0\) 为在根处按种子的二阶 Fourier 质量加权的平均重量
\[
 \chi=\frac{\sum_P |P|\eta_\times^{2|P|}c_P^2}{\sum_P\eta_\times^{2|P|}c_P^2},\qquad
 c_P=\operatorname{Tr}\rho P.
\]
排除完全混合输入。由 (4) 式的二阶权重公式（见 [Rényi 提升](renyi_lift_CN.md)），任意固定种子都有
\[
\psi_E(2)-\psi_B(2)=(\chi+o(1))g.
\]
记 \(\psi_\times\) 代表在根处计算环境 \(\psi_E\)。则
\[
\boxed{\displaystyle
 \liminf_{p\downarrow p_\times}\frac{g\ln[Q(N_p)-R_h(p)]}{\ln(1/g)}
 \ \ge\
 -\frac{\psi_\times'(2)-\psi_\times(2)}{2\chi}.}
\tag{6}
\]

**证明。** 为保持对临界点的一致性，以下不直接套用固定 \(p\) 的指数极限。取
\[
 k=\left\lceil\frac{(1+\epsilon)\ln(1/g)}{2\chi g}\right\rceil,\qquad
 M=\lceil e^{kR}\rceil,\qquad R>\psi_\times'(2)
\]
其中 \(\epsilon>0\) 和 \(R\) 独立于噪声。在 Bob 端以二阶熵亏为上界，独立性消去非对角项，得
\[
 \mathbb E D_B\le[Z_2(B\Vert\pi)^k-1]/M.
\]
在环境端按 \(W^{\otimes k}\) 的谱块压缩。令 \(T=W^{\otimes k}, A=E^{\otimes k}, X=T^{-1}\bar A\)。写 \(W_e\) 为 \(\ell\) 位错误 \(e\) 的概率，定义整数随机变量 \(J\) 的概率
\[
 \Pr(J=j)=\frac1{Z_2(E\Vert W)}\sum_{|e|-|f|=j}
 \frac{|E_{ef}|^2}{\sqrt{W_e W_f}}.
\]
其分布对称，且 \(J=0\) 的概率一致离零，方差有界。二阶和只保留两边总重量相等的矩阵元，故
\[
 \operatorname{Tr}T X^2=Z_2(E\Vert W)^k\Pr(J_1+\cdots+J_k=0)
 \ge c k^{-1/2}Z_2(E\Vert W)^k .
\tag{7}
\]
最后一步不需中心极限定理。偶数步分成两个等长相反游走。由 Chebyshev，半程有常数概率落到 \(O(\sqrt k)\) 个格点中，Cauchy 不等式给碰撞概率下界。奇数步再固定一步为零。

对充分小而固定的 \(h>0\)，有
\[
 \operatorname{Tr}T X^2{\bf1}_{X>M}\le M^{-h}e^{k\psi_E(2+h)}
 \le e^{k(\psi_E(2)-c')}
\]
其中 \(c'>0\) 在根附近统一存在，这是因 \(R>\psi_\times'(2)\)。而 \(X<2\) 的二阶贡献至多 2，可由 \(\psi_\times(2)>0\) 忽略。结合 (1) 下界及式 (5) 前的标量估计，
\[
 \mathbb E D_E\ge c'' k^{-1/2}Z_2(E\Vert W)^k/M .
\]
因此 \(\mathbb E D_E/\mathbb E D_B\to\infty\)。对差取对数，除以 \(\ell k\ln2\) 的速率换算只贡献 \(O(\ln k)\) 的对数。先令 \(p\downarrow p_\times\)，再令 \(\epsilon\downarrow0\)、\(R\downarrow\psi'_\times(2)\)，即得 (6)。

**最简单的核验。** 单量子比特纯种子给 \(\chi=\eta_\times^2/(1+\eta_\times^2)\) 和 \(\psi_\times(s)=\ln[(w^{1/s}+q^{1/s})^s+2^s q]\)。代入 (6) 的系数为 \(0.1330285008\ldots\)，与上一轮多条随机二元校验得到的常数相同。本方法允许把单字母替换为任意纠缠或混合种子。若为任意固定块长的种子证明更小的系数，便能强化全体输入的临界下界。若严格逆转某个 \(1<s<2\) 的比较，则会把增益区间推进至根左侧。

## 5　文献关系

- [Frenkel](https://arxiv.org/abs/2208.12194) 提供广义相对熵积分。[Hirche–Tomamichel](https://arxiv.org/abs/2306.12343) 的量子 \(f\) 散度以二元检验曲线积分为核心。
- [He–Pradhan，arXiv:2402.11112](https://arxiv.org/abs/2402.11112) 研究相对熵准则下的 soft covering。第 2 节是固定独立码本的期望值，未解决任意优化输出态的可靠性函数。
- [Cheng、Gao、Li、Qiu，arXiv:2611.34468](https://arxiv.org/abs/2611.34468) 考察迹距离准则的精确指数。该准则的最优 Rényi 参数、优化边缘和系数均可能不同。
- [Li、Qiu、Zhang，arXiv:2607.27015](https://arxiv.org/abs/2607.27015) 研究其他 Rényi 阶数下的可靠性函数。[arXiv:2608.16452](https://arxiv.org/abs/2608.16452) 考察强逆方向。本文 (3) 直接从 Umegaki 散度和原参考态出发。
