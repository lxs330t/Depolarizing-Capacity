# 第二十六轮：量子边界的可支付变化、完整提升障碍与真实 G_n 的剩余缺口

日期：2026-10-23。研究对象：原始单向任务中，完整 singlet 输入、实际独立退极化噪声及其完整互补环境。

**状态声明。** 本轮没有证明真实 \(G_n\) 的有效消失尾界，没有得到最终 tight \(m/n\) 的新数值区间或闭式。新闭合的项目内结构结果是：

1. 任意量子记忆处理对条件得分的影响，有一个保留符号、保留完整环境、没有深度因子的精确累计公式；其普适上下常数 \(-1,3\) 均最优。
2. 如果信道的 Choi 矩阵严格正，则完整环境对“稀有相干量子记忆”的互信息收缩系数等于一。由此，任何非平凡混态单块最优输入，都不能把其最优性不等式无损提升到任意量子记忆。这是全块长障碍，不依赖 \(p=1/5\)，反例可取可分态。
3. 将上述公式接入实际两块过程，得到包含量子记忆损失、交叉条件互信息及合法条件局部亏损的精确等式。这个等式明确了尚需证明的共同补偿；没有把等价改写计作新的 \(G_n\) 上界。

一般熵恒等式、BKM/RLD 几何、矩阵放大思想均有文献基础。本报告不主张文献优先性。下面逐项区分继承结果、这里独立推导的命题、数值诊断和条件性结论。

## 1. 冻结模型与目标

所有熵与相对熵用 \(\log_2\)，仅在明确写 \(\ln\) 时使用自然对数。对偶数 \(n\)，
\[
A_n=M_{n,0}=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),
\qquad d_n=\frac1{n/2+1}\binom n{n/2}.
\tag{1}
\]
\(V_n:A_n\to(\mathbb C^2)^{\otimes n}\) 是物理等距嵌入。噪声参数 \(p\) 是非恒等 Pauli 的总概率：
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad 0<p<\frac14,
\quad K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{2}
\]
环境始终是完整真实互补信道 \(K^c\)。允许固定环境等距换坐标，不允许免费删除 Pauli 相干或向 Bob 免费提供旗标。

对一般有限维信道 \(K:A\to B\)，取 Stinespring 等距 \(W:A\to BE\)，并定义
\[
\ell_K(\rho)=I(R:E),\qquad
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho)
=S(\rho)-2\ell_K(\rho).
\tag{3}
\]
这里 \(R\) 完全纯化相应输入。不同边缘的 \(\ell\) 必须各用其完整纯化，不能只使用原联合输入的部分参考。

记
\[
a(K)=\max_{\rho\in\mathcal D(A)}t_K(\rho),\quad
\delta_K(\rho)=a(K)-t_K(\rho)\ge0.
\tag{4}
\]
最大值存在，由有限维紧性与熵连续性保证。纯输入使 Bob 与环境熵相等，故 \(t_K=0\)，于是 \(a(K)\ge0\)。对实际 \(K=K_{n,p}\)，
\[
a_n=a(K),\quad b_n=a(K\otimes K),\quad
G_n=b_n-2a_n\ge0,\quad f_n=a_{2n}-b_n\ge0.
\tag{5}
\]
\(A_n\otimes A_n\) 是完整 \(A_{2n}\) 中的合法子空间；一般不是全部 \(A_{2n}\)。

沿用先前操作归约与融合误差控制，作为本轮显式依赖而非新证明：
\[
R(p)=\lim_n\frac{a_n(p)}n,
\quad R(p)-\frac{a_n(p)}n=T_f(n,p)+T_G(n,p),
\quad T_G(n,p)=\sum_{j\ge0}\frac{G_{2^jn}(p)}{2^{j+1}n}.
\tag{6}
\]
\(T_f\) 有已有显式趋零包络 \(E_f\)。若要将 \(R\) 识别为原任务的单向操作率或 \(Q(\mathcal N_p)\)，仍需要先前的物理 singlet 编码归约；单纯维数计数不构成该操作证明。本轮所有有限维新命题独立于这个操作识别。

为使已知项可直接使用，第十八轮的常数删除与融合给所有偶数 \(n\ge2\)
\[
\frac{f_n}{2n}\le72\sqrt{\frac{\log_2(n+1)}n}.
\]
令 \(A=\log_2(n+1),r=2^{-1/2}\)，可取
\[
E_f(n)=72\sqrt{A/n}\left[\frac1{1-r}+\frac{r}{2A(1-r)^2}\right].
\tag{6a}
\]
证明：\(\log_2(2^jn+1)\le A+j\)，用 \(\sqrt{A+j}\le\sqrt A+j/(2\sqrt A)\)，再对 \(r^j\) 与 \(jr^j\) 求和。这是继承误差的显式写法，不计作本轮新的物理估计。

目标是证明一个不包含未知 \(R\) 的显式函数 \(\varepsilon_G(n,p)\to0\)，使 \(T_G\le\varepsilon_G\)。定性 \(G_n/n\to0\) 与 \(T_G\to0\) 已由继承的极限结构给出，不能再算本轮突破。

## 2. 文献检索：可借用的内容与不能省略的假设

本轮先跨量子信息、非交换泛函不等式、算子代数、统计估计及信息论检索，再核对下列原文的指定部分。没有声称完整阅读每篇的所有章节。

| 原始文献 | 实际核对内容 | 本问题中的作用与限制 |
|---|---|---|
| Hirche–Rouzé–Stilck França, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, [2011.05949](https://arxiv.org/abs/2011.05949) | complete less-noisy 定义、Lemma 3.1 的逐块替换证明 | 解释为什么需要保留量子参考；单块固定参考最优性不是其统一 complete 信道序 |
| Fang–Fawzi–Renner–Sutter, *A chain rule for the quantum relative entropy*, [1909.05826](https://arxiv.org/abs/1909.05826) | 导论、失效的未正则化链式法则及正确正则化版本 | 量子条件分布不能免费换成单块常数；引入正则化信道相对熵可能搬移原困难 |
| Berta–Sutter–Walter, *Quantum Brascamp–Lieb Dualities*, [1909.02383](https://arxiv.org/abs/1909.02383) | Theorem II.1 与 II.3 tensorization 讨论 | 熵—矩阵指数对偶可提供证书语言；对偶本身不保证量子张量化，且本题有混合符号 |
| Gao–Rouzé, *Complete entropic inequalities for quantum Markov chains*, [2102.04146](https://arxiv.org/abs/2102.04146) | Theorems 1.1–1.3 及 conditional expectations 的设定 | 给带任意记忆的熵衰减与近似张量化工具；须先构造实际条件期望并估计常数，不能直接用于 \(K/K^c\) 的带符号差 |
| Fawzi–Kochanowski–Rouzé–Van Himbeeck, *Additivity and chain rules for quantum entropies via multi-index Schatten norms*, [2502.01611](https://arxiv.org/abs/2502.01611) | 原始 PDF v3 的 Corollary 4.9、Theorems 4.11、4.13、4.16 | CP 映射的 CB 多指标范数可处理条件熵；其优化方向和参考系统位置不能与 \(2I_c-S\) 混用 |
| Hirche–George–Nuradha–Wilde, *Conditional contraction coefficients and their applications to quantum networks*, [2608.27171](https://arxiv.org/abs/2608.27171) | 定义、参考边缘限制、CMI 联系及 tensorization 章节的设定 | 区分普通、product-reference、complete、conditional 收缩系数；本轮直接计算完整互补的一个固定边缘系数 |
| Gao–Guo, *Relative Entropy Decay via BKM coercivity for Quantum Markov Semigroups*, [2609.15902](https://arxiv.org/abs/2609.15902) | Theorem 1.2、§4.3 的谱比端点及 qubit 放大 | 启发用偏斜二维记忆检验完整提升；其 QMS 定理不直接给本题的容量估计 |
| Zhu–Wang, *Quantum Incapacity beyond No-Cloning and PPT Mechanisms*, [2607.24693](https://arxiv.org/abs/2607.24693) | Theorem 3.3、CP defect、放大与 BKM 比较证明 | 提供“代数重构加方差缺陷证书”的范例；必须确认证书，不能仅因能线性重构就导出熵序 |
| Hirche, *Quantum estimation, channel orders, and private capacity*, [2610.03706](https://arxiv.org/abs/2610.03706) | measured \(\chi^2\)、量子扩张与 complete order 的桥梁 | 说明二元估计族可能成为 complete 比较证书；未在实际 \(K_n\) 上获得所需加权缺陷证书 |
| Mandal–Gökduman–Pfister, *Area Theorems for Quantum Error Correction*, [2610.22710](https://arxiv.org/abs/2610.22710) | stabilizer/coset 设定、面积约束与退极化 folding 的适用域 | 面积守恒不决定响应出现在哪个噪声区间；其码类条件不自动覆盖任意完整 singlet 输入 |

过去轮次已核对的 maximal-divergence/RLD 与普通 Umegaki/BKM 区别，参见 Hiai–Mosonyi [1604.03089](https://arxiv.org/abs/1604.03089)、Matsumoto [1311.4722](https://arxiv.org/abs/1311.4722)。本轮下面重证实际所需有限矩阵恒等式，不依赖未经核查的可恢复性推论。

**没有重复计作成果的内容。** 第十八轮已证明固定重量 Pauli 壳层耦合、canonical/microcanonical 比较和 Gaussian 计数误差；第二十三轮已控制低信息经典 Pauli 旗标的外部重优化代价。第十六、十七轮已区分经典与量子条件变量，并给出因果测量的补偿公式。第二十五轮已证明有限检验带定位、完整互补的 RLD 保留及外部局部亏损恒等式。本轮在这些基础上核查“任意量子记忆提升”这个更强候选，并给出全块长障碍。

## 3. 先保留真正需要控制的净收益

对任意两块合法输入 \(\tau_{A_1A_2}\)，定义
\[
c=I(A_1:A_2),\quad \delta_i=a_n-t_K(\tau_i),\quad
\Delta\ell=\ell_K(\tau_1)+\ell_K(\tau_2)-\ell_{K\otimes K}(\tau).
\tag{7}
\]
由 \(\ell=S(A)+S(E)-S(B)\)，
\[
\Delta\ell=c+I(E_1:E_2)-I(B_1:B_2).
\tag{8}
\]
展开 \(S(\tau)=S(\tau_1)+S(\tau_2)-c\) 给
\[
g(\tau):=t_{K\otimes K}(\tau)-2a_n
=2\Delta\ell-c-\delta_1-\delta_2,
\qquad G_n=\max_\tau g(\tau).
\tag{9}
\]
独立局部信道的 DPI 给 \(0\le I(B_1:B_2),I(E_1:E_2)\le c\)，故
\[
0\le\Delta\ell\le2c,\qquad g(\tau)\le3c-\delta_1-\delta_2.
\tag{10}
\]
这不要求边缘分别近最优。边缘亏损可以是线性的，并被联合收益补偿；不能从联合近最优性自动推断 \(\delta_i=o(n)\)。

## 4. 条件得分与量子记忆处理：一个无深度损失的定理

### 4.1 对象与精确单步公式

对任意 \(\rho_{CA}\)，让 \(K\) 只作用在 \(A\)，定义
\[
T_K(A\mid C)_\rho=2S(B\mid C)-2S(E\mid C)-S(A\mid C).
\tag{11}
\]
这些边缘由同一输入与同一 Stinespring 得到，\(C\) 不经处理。直接展开条件熵，
\[
T_K(A\mid C)=t_K(\rho_A)+\Phi_K(C:A),
\quad \Phi_K(C:A)=I(C:A)+2I(C:E)-2I(C:B).
\tag{12}
\]
若 \(C=J\) 经典，\(\rho_{JA}=\sum_jp_j|j\rangle\langle j|\otimes\rho_j\)，则
\[
T_K(A\mid J)=\sum_jp_jt_K(\rho_j)\le a(K).
\tag{13}
\]
这是完整全局最优值的直接应用，不是驻点或局部 Hessian 的推论。

现在令 \(\Lambda:C\to C'\) 为任意量子信道，取其 Stinespring 等距 \(U:C\to C'D\)。\(A\) 与 \(K\) 保持固定。令
\[
L_X=I(X:D\mid C')=I(X:C)-I(X:C'),\qquad X=A,B,E.
\tag{14}
\]
第二个等式由 \(C\simeq C'D\) 的等距不变性及链式法则给出。条件熵满足
\(S(X\mid C)=S(X\mid C'D)=S(X\mid C')-I(X:D\mid C')\)，所以
\[
\boxed{T_K(A\mid C)-T_K(A\mid C')=L_A+2L_E-2L_B.}
\tag{15}
\]
由于 \(B,E\) 分别由 \(A\) 经实际局部信道产生，CMI 的 DPI 给
\[
0\le L_B,L_E\le L_A,
\quad
\boxed{-L_A\le T_K(A\mid C)-T_K(A\mid C')\le3L_A.}
\tag{16}
\]
这允许任意维数、任意秩和完整量子记忆，不要求原态是经典或 Markov 态。

### 4.2 连续记忆处理的真正望远镜求和

若只对记忆连续作用
\(C_0\to C_1\to\cdots\to C_L\)，每步保持同一 \(A\) 与同一 \(K\)，定义每一步的 \(L_{X,j}\)。则
\[
\sum_{j=1}^L L_{X,j}=I(X:C_0)-I(X:C_L).
\tag{17}
\]
因此
\[
\begin{aligned}
T_K(A\mid C_0)-T_K(A\mid C_L)
={}&[I(A:C_0)-I(A:C_L)]\\
&+2[I(E:C_0)-I(E:C_L)]\\
&-2[I(B:C_0)-I(B:C_L)],
\end{aligned}
\tag{18}
\]
而其上界只付
\[
3[I(A:C_0)-I(A:C_L)],
\tag{19}
\]
不出现步骤数 \(L\) 的乘因子。

**适用边界。** 这不是“任意物理历史都自动无深度成本”：如果同时改变 \(A\)、真实信道或归一化条件输入，则必须重新建立共同状态与边界项。不同块长各自重新优化产生的状态，也不能直接代入同一条望远镜链。

### 4.3 常数最优性与记忆熵界

式 (16) 的常数两端均最优。恒等信道满足 \(L_B=L_A,L_E=0\)，得下端 \(-L_A\)。完全擦除到固定 Bob 输出的信道满足 \(L_E=L_A,L_B=0\)，得上端 \(3L_A\)。这两个例子都保留其完整互补环境。

对一般 \(\rho_{CA}\)，选择 \(\rho_C\) 的一个本征基，在 \(C\) 上完全 dephase，记 \(\bar\rho=(\Delta_C\otimes\operatorname{id})\rho\)。记忆边缘不变，且
\[
q_X=S(\bar\rho_{CX})-S(\rho_{CX})
=D(\rho_{CX}\Vert\bar\rho_{CX}),\quad X=A,B,E.
\tag{20}
\]
相对熵等式来自 pinching：\(\log\bar\rho\) 在 pinching 代数内，故 \(\operatorname{Tr}\rho\log\bar\rho=\operatorname{Tr}\bar\rho\log\bar\rho\)。DPI 给 \(0\le q_B,q_E\le q_A\)。同时
\[
T_K(A\mid C)_\rho-T_K(A\mid C)_{\bar\rho}=q_A+2q_E-2q_B.
\tag{21}
\]
\(\bar\rho\) 在记忆端经典，由 (13) 得其条件得分不超过 \(a(K)\)。将 pinching 等距实现为 \(|j\rangle_C\mapsto|j\rangle_{C'}|j\rangle_D\)，则 \(S(D)=S(\rho_C)\)。由 \(S(AC')\le S(AC'D)+S(D)\)，
\[
q_A\le S(\rho_C).
\]
于是
\[
\boxed{T_K(A\mid C)_\rho\le a(K)+3q_A\le a(K)+3S(C).}
\tag{22}
\]
系数 3 在此也最优：取完全擦除信道以及 \(CA\) 上的最大纠缠纯态，\(a(K)=0\)，而 \(T_K(A\mid C)=3\log_2d=3S(C)\)。

这是一个可支付的量子边界定理。但实际边界 \(C=A_1\) 的熵可以随 \(n\) 线性增长；(22) 本身不是所需的次线性 \(G_n\) 界。一般应保留 (15) 的带符号组合，而不是分别对正项取绝对值。

## 5. 实际完整环境的结构：全 Choi 正性与 RLD 精确保留

### 5.1 真实 \(K_n\) 在每个合法支撑 face 上都是 full-Choi

令 \(\lambda=1-4p/3>0\)，则
\[
\mathcal N_p=\lambda\operatorname{id}+(1-\lambda)\mathcal R_{I_2/2}.
\tag{23}
\]
其 \(n\) 次 tensor product 中，全 replacement 分支权重为
\[
q_{n,p}=(4p/3)^n>0.
\tag{24}
\]
因此对任意等距输入嵌入，包括完整 singlet 的任何支撑子空间，\(K\) 的 Choi 矩阵满足
\[
J_K\succeq q_{n,p}\,I_A\otimes I_B/2^n.
\tag{25}
\]
full-Choi 正性不随码空间简并而失效。

### 5.2 完整互补的固定合同坐标

取 Kraus \(A_u:A\to B\)。令
\[
R_{u,(b,i)}=(A_u)_{bi},\qquad C=R^\dagger R.
\tag{26}
\]
逐项计算
\[
K^c(H)=R(I_B\otimes H)R^\dagger,\qquad
\operatorname{Tr}_B C=I_A.
\tag{27}
\]
\(C\) 是通常 Choi 矩阵在相应顺序下的复共轭，故由 (25)，
\[
C\succeq(2p/3)^nI>0.
\tag{28}
\]
极分解 \(R=UC^{1/2}\)，其中 \(U\) 为固定等距，给出完整环境的最小共同支撑坐标
\[
\widetilde K^c(H)=C^{1/2}(I_B\otimes H)C^{1/2}.
\tag{29}
\]
没有丢掉任何环境相干。

### 5.3 对复杂方向也成立的 RLD 恒等式

对忠实态 \(\alpha\) 与任意算符 \(X\)，定义自然单位二次型
\[
\mathfrak r_\alpha(X)=\operatorname{Tr}X^\dagger\alpha^{-1}X.
\tag{30}
\]
设 \(\sigma_E=K^c\alpha\)、\(Y_E=K^cX\)，所有逆取共同支撑。由 (29)，
\[
\begin{aligned}
\mathfrak r_{\sigma_E}(Y_E)
&=\operatorname{Tr}C^{1/2}(I\otimes X^\dagger\alpha^{-1}X)C^{1/2}\\
&=\operatorname{Tr}(\operatorname{Tr}_BC)X^\dagger\alpha^{-1}X
=\mathfrak r_\alpha(X).
\end{aligned}
\tag{31}
\]
另一方面，正块矩阵
\[
\begin{pmatrix}\alpha&X\\X^\dagger&X^\dagger\alpha^{-1}X\end{pmatrix}\succeq0
\]
经 \(\operatorname{id}_2\otimes K\) 后仍正。Schur complement 与 trace preservation 给
\[
\boxed{\mathfrak r_{K\alpha}(KX)\le\mathfrak r_\alpha(X).}
\tag{32}
\]
若 \(\operatorname{Tr}X=0\)，还可利用 (24) 的 replacement 分支。先保留该分支旗标，再遗忘旗标并用 (32)：
\[
\boxed{\mathfrak r_{K\alpha}(KX)\le(1-q_{n,p})\mathfrak r_\alpha(X).}
\tag{33}
\]
replacement 分支的方向为零，另一分支的 RLD 由 (32) 不超过输入 RLD。式 (31) 是继承几何在复杂方向上的直接重证；不能由此推断普通相对熵或输入可确定恢复。

## 6. 稀有相干量子记忆：全块长的完整提升障碍

### 6.1 一个保持两个边缘不变的有限态族

先固定任意秩至少二的输入 \(\alpha\)，在其支撑 \(P\) 上工作，所以 \(\alpha\succ0\)。选非零、无迹 \(X\)，满足
\[
\|\alpha^{-1/2}X\alpha^{-1/2}\|_\infty<1.
\tag{34}
\]
令 \(C\) 是 qubit，\(0<\epsilon<1\)、\(c=1-\epsilon\)，定义
\[
\boxed{\rho_{CA}^{(\epsilon)}=
\begin{pmatrix}
c\alpha&\sqrt{c\epsilon}\,X\\
\sqrt{c\epsilon}\,X^\dagger&\epsilon\alpha
\end{pmatrix}.}
\tag{35}
\]
Schur complement 给正性：下方 Schur complement 为
\(\epsilon(\alpha-X^\dagger\alpha^{-1}X)\succ0\)。其 trace 为一，且
\[
\rho_A^{(\epsilon)}=\alpha,
\quad \rho_C^{(\epsilon)}=\operatorname{diag}(c,\epsilon),
\quad (\Delta_C\otimes\operatorname{id})\rho_{CA}^{(\epsilon)}
=\rho_C^{(\epsilon)}\otimes\alpha.
\tag{36}
\]
因此记忆本征基 dephasing 完全删除相关，但不改变任一边缘。

反例甚至无需纠缠。取 \(\alpha=\sum_i a_i|i\rangle\langle i|\)，令 \(X=\sum_i x_i|i\rangle\langle i|\) 为实对角、\(\sum_i x_i=0\)、\(|x_i|<a_i\)。则
\[
\rho_{CA}^{(\epsilon)}=
\sum_i a_i\begin{pmatrix}
c&\sqrt{c\epsilon}\,x_i/a_i\\
\sqrt{c\epsilon}\,x_i/a_i&\epsilon
\end{pmatrix}_{C}\otimes|i\rangle\langle i|_A.
\tag{37}
\]
每个 \(C\) 块是态，故整体可分。其量子性来自记忆端的非正交、一般不对易条件态；并非把 \(C\) 当作免费的经典标签。

### 6.2 块矩阵熵的关键渐进式及证明

**引理 1。** 对忠实态 \(\sigma\)、无迹 \(Y\)，若
\(\|\sigma^{-1/2}Y\sigma^{-1/2}\|<1\)，设
\[
M_\epsilon(\sigma,Y)=
\begin{pmatrix}c\sigma&\sqrt{c\epsilon}Y\\
\sqrt{c\epsilon}Y^\dagger&\epsilon\sigma\end{pmatrix},
\quad r=\operatorname{Tr}Y^\dagger\sigma^{-1}Y.
\]
则对固定 \(\sigma,Y\)，
\[
\boxed{S(M_\epsilon)=S(\sigma)+(1-r)\epsilon\log_2(1/\epsilon)+O(\epsilon).}
\tag{38}
\]
常数允许依赖 \(\sigma,Y\) 的谱；本报告不把它声明为对 \(n\) 一致的误差。

**证明。** 设 \(\delta=\sqrt\epsilon\)。矩阵展开为
\[
M_\epsilon=M_0+\delta M_1+\delta^2M_2+O(\delta^3),
\quad M_0=\begin{pmatrix}\sigma&0\\0&0\end{pmatrix},
\quad M_1=\begin{pmatrix}0&Y\\Y^\dagger&0\end{pmatrix},
\quad M_2=\begin{pmatrix}-\sigma&0\\0&\sigma\end{pmatrix}.
\]
取反 Hermitian
\[
S_0=\begin{pmatrix}0&-\sigma^{-1}Y\\Y^\dagger\sigma^{-1}&0\end{pmatrix}.
\]
则 \([M_0,S_0]=-M_1\)。酉变换 \(e^{-\delta S_0}M_\epsilon e^{\delta S_0}\) 消掉一次项，二次项为 \(M_2+\tfrac12[M_1,S_0]\)，其右下角是
\[
Q=\sigma-Y^\dagger\sigma^{-1}Y\succ0.
\]
故大特征值是 \(\sigma\) 的特征值加 \(O(\epsilon)\)；小特征值是 \(\epsilon\) 乘 \(Q\) 的特征值，加 \(O(\epsilon^{3/2})\)。这是对上述酉变换后的块对角矩阵应用 Weyl 特征值界；大块正谱与零谱间有固定正间隔。大特征值对熵的贡献为 \(S(\sigma)+O(\epsilon)\)。小特征值贡献为
\(-\epsilon\operatorname{Tr}Q\log_2\epsilon+O(\epsilon)\)，因为 \(Q\succ0\) 且 \(\epsilon^{3/2}|\log\epsilon|=O(\epsilon)\)。最后 \(\operatorname{Tr}Q=1-r\)，得到 (38)。证毕。

### 6.3 完整环境的量子互信息收缩系数恰为一

对 \(Z=A,B,E\)，令 \(M_A=\operatorname{id},M_B=K,M_E=K^c\)，
\(\sigma_Z=M_Z\alpha,Y_Z=M_ZX\)，并记
\[
r_Z=\operatorname{Tr}Y_Z^\dagger\sigma_Z^{-1}Y_Z.
\tag{39}
\]
式 (34) 的严格正块不等式经 CP 映射保持，故引理 1 同时适用于三个输出的共同支撑。由 \(S(C)=h_2(\epsilon)=\epsilon\log_2(1/\epsilon)+O(\epsilon)\)，
\[
\boxed{I(C:Z)_{\rho^{(\epsilon)}}
=r_Z\epsilon\log_2(1/\epsilon)+O(\epsilon).}
\tag{40}
\]
由 (31)–(32)，
\[
r_E=r_A>0,\quad 0\le r_B\le r_A.
\tag{41}
\]
因此
\[
\boxed{\lim_{\epsilon\downarrow0}\frac{I(C:E)}{I(C:A)}=1,}
\qquad
\boxed{\lim_{\epsilon\downarrow0}\frac{\Phi_K(C:A)}{I(C:A)}
=3-2r_B/r_A\ge1.}
\tag{42}
\]
对实际 \(K_n\)，(33) 将后一极限加强到 \(\ge1+2(4p/3)^n\)。

定义固定输入边缘的量子相关收缩系数
\[
\eta_\alpha^{\rm q}(K^c)
=\sup_{\substack{\omega_{CA}:\omega_A=\alpha\\I(C:A)>0}}
\frac{I(C:E)}{I(C:A)}.
\tag{43}
\]
普通 DPI 给上界一，(42) 给可逼近的一，故
\[
\boxed{\eta_\alpha^{\rm q}(K^c)=1.}
\tag{44}
\]
只用二维记忆就可逼近该系数；上述对角 \(X\) 还使态可分。这不是“记忆自身携带了两参考态的区别”造成的平凡反例：两个被比较态的 \(C\) 边缘相同，\(A\) 边缘也相同，分母和分子是实际互信息。

**解释范围。** 所有互信息本身随 \(\epsilon\to0\) 趋零。因此 (44) 不声称环境能以大速率恢复输入，不是量子容量结论，也不否定普通、经典标签或受限记忆下的严格收缩。它否定用一个小于一的统一量子记忆系数替代实际带符号信息几何。

一个必要的边界检验是 \(p=0\)。此时 \(K\) 是等距，完整环境恒定，full-Choi 假设不成立；\(r_E=0,r_B=r_A\)，不出现上述正的完整提升缺陷。对于固定 \(n,\alpha,X\)，两种极限不交换：
\[
\lim_{p\downarrow0}\lim_{\epsilon\downarrow0}\frac{I(C:E_p)}{I(C:A)}=1,
\qquad
\lim_{\epsilon\downarrow0}\lim_{p\downarrow0}\frac{I(C:E_p)}{I(C:A)}=0.
\tag{44a}
\]
第一式用每个固定 \(p>0\) 的 (42)；第二式用每个固定 \(\epsilon>0\) 下有限维信道与熵的连续性。所谓“几乎全部保留”是相对于极小量子相关的比值，并不是低噪声环境突然获得大量信息。

### 6.4 混态最优输入的无损 complete 提升必定失败

**定理 2。** 设 \(K\) 的 Choi 矩阵严格正，\(\alpha\) 是秩至少二的全局最优输入。则存在二维量子记忆 \(C\) 及可分扩张 \(\rho_{CA}\)，满足
\[
\rho_A=\alpha,\qquad
\boxed{T_K(A\mid C)_\rho>a(K).}
\tag{45}
\]
\(C\) 的边缘熵可任意小，扩张可任意接近 \(\rho_C\otimes\alpha\)。

**证明。** 将 \(K\) 限制到 \(P=\operatorname{supp}\alpha\)。Choi 正性在该输入压缩后仍严格正，且完整互补只需在共同支撑作固定等距换坐标。选 (37) 的无迹非零对角 \(X\)，用 (42) 得充分小 \(\epsilon\) 下 \(\Phi_K(C:A)>0\)。由 (12) 及 \(t_K(\alpha)=a(K)\)，得到 (45)。同时 \(S(C)=h_2(\epsilon)\to0\)，并且相对于产品态的差只有非对角块，trace distance 不超过 \(\sqrt{c\epsilon}\|X\|_1\to0\)。证毕。

该定理覆盖实际 \(K_{n,p}\) 的每个非平凡混态最优支撑。若 \(a_n>0\)，则所有最优输入都非纯，故自动适用。一个不依赖未知容量的充分范围是
\[
t_K(I/d_n)\ge\log_2d_n-2nH_4(p),\qquad H_4(p)=h_2(p)+p\log_2 3.
\tag{46}
\]
证明：随机酉噪声使 \(S(B)\ge\log d_n\)；完整 Pauli 环境 dephasing 后的熵为 \(nH_4(p)\)，故 \(S(E)\le nH_4(p)\)，代入 (3)。因此 \(\log d_n>2nH_4(p)\) 时 \(a_n>0\)。例如 \(H_4(1/100)<1/8\)，使 \(a_4>0\)；纯 singlet padding 又给所有偶数 \(n\ge4\) 的 \(a_n>0\)。更一般地 \(H_4(p)<1/2\) 时，用 \(\log d_n\ge n-2\log_2(n+1)\) 可显式寻找满足条件的偶数 \(n\)。

**这没有反驳目标 \(G_n\) 尾界。** 将 qubit \(C\) 合法嵌入第一块 \(A_n\)，(35) 给真实两块输入，第二边缘仍精确最优。但当 \(\epsilon\to0\) 时，第一边缘趋纯，其局部亏损趋 \(a_n\)，整体得分趋 \(a_n\)，所以
\[
g(\rho^{(\epsilon)})\longrightarrow-a_n<0\quad(a_n>0).
\tag{47}
\]
障碍针对的是不收费的单块量子记忆提升，而非已经带有全部局部亏损和两侧物理信息流的主不等式。

此外，(36) 说明任何只依赖两个边缘态的势函数，在这次 dephasing 前后都不变；条件得分却变化 \(\Phi_K>0\)。这样的势函数不能单独支付该变化。必要的边界量必须保留实际联合相关或明确支付相关丢失。

## 7. 与单块全局最优性不等式的关系

这一节将新障碍直接接回此前的最优支持信息不等式，避免只讨论一个无关的辅助量。

设 \(\alpha\) 是全局最大点，\(P=\operatorname{supp}\alpha\)。对 \(\rho\) 支持在 \(P\) 内，三个相对熵均有限：\(\rho\preceq c\alpha\) 蕴含两个输出也有同样的支撑包含。定义
\[
H_\alpha=P[\log_2\alpha+2K^{c\dagger}\log_2(K^c\alpha)
-2K^\dagger\log_2(K\alpha)]P.
\tag{48}
\]
逐项用 \(S(\rho)-S(\alpha)=-\operatorname{Tr}(\rho-\alpha)\log_2\alpha-D(\rho\Vert\alpha)\)，得到
\[
\begin{aligned}
t_K(\rho)-t_K(\alpha)-\operatorname{Tr}(\rho-\alpha)H_\alpha
={}&D(\rho\Vert\alpha)+2D(K^c\rho\Vert K^c\alpha)\\
&-2D(K\rho\Vert K\alpha).
\end{aligned}
\tag{49}
\]
\(\alpha\) 在 \(P\) 内正定，所有无迹 Hermitian 小扰动的正负方向都合法。最优性使一阶导数为零，所以 \(H_\alpha\) 在 \(P\) 上为 scalar；取 \(\alpha\) 的期望得到
\(H_\alpha=a(K)P\)。由全局最大性，
\[
\boxed{D(\rho\Vert\alpha)+2D(K^c\rho\Vert K^c\alpha)
\le2D(K\rho\Vert K\alpha),\quad\rho\in\mathcal D(P).}
\tag{50}
\]
这是第十六轮已有的固定参考、全局支持内结论，这里重证其符号与适用域。

若试图在 (50) 中加入任意量子记忆，并把比较参考换成 \(\rho_C\otimes\alpha\)，则对 (35) 的三个相对熵恰好分别是 \(I(C:A),I(C:E),I(C:B)\)。左减右为 \(\Phi_K(C:A)>0\)。所以
\[
\boxed{\text{(50) 的普通固定参考形式成立，但任意量子记忆 complete 形式一般不成立。}}
\tag{51}
\]
这里两边输入参考边缘完全相同，且 \(A\) 边缘正是最优 \(\alpha\)。因而不能通过“统一加入一个参考系统”来绕过真实边界的代价。

更具体地，若一个无误差 complete BKM/方差证书试图证明该提升，第 8 节的偏斜记忆极限会要求 \(r_A+2r_E\le2r_B\)。实际 \(r_E=r_A\)、\(r_B\le r_A\)，于是要求 \(3r_A\le2r_B\le2r_A\)，与 \(r_A>0\) 矛盾。因此这一特定无误差证书路线的失败有解析原因。此结论不排除带有亏损偏置、只针对实际可达边界、或将两侧过程共同比较的证书。

对于经典标签，加入记忆后的比较则确实逐块分解为各 \(\rho_j\) 的 (50)，或直接由 (13) 给出。新障碍准确位于经典标签到量子记忆的提升，不是单块最优性本身失效。

## 8. 不只依赖渐进符号：显式有限参数的反例证书

本节给出构造充分小 \(\epsilon\) 与扰动幅度的公式。其常数可计算，但依赖固定 \(\alpha\) 与输出的谱，不能充当统一块长尾界。

bit 规范 BKM 二次型为
\[
J_\sigma(Y)=\frac1{\ln2}\int_0^\infty
\operatorname{Tr}Y(\sigma+uI)^{-1}Y(\sigma+uI)^{-1}\,du
\tag{52}
\]
对 Hermitian \(Y\)。令
\[
\omega=\operatorname{diag}(c\alpha,\epsilon\alpha),\qquad
Y=\begin{pmatrix}0&X\\X^\dagger&0\end{pmatrix},\qquad\operatorname{Tr}X=0.
\tag{53}
\]
记 \(\sigma_Z=M_Z\alpha,X_Z=M_ZX\)，并令 \(a_i\) 是 \(\sigma_Z\) 的本征值。在该本征基中直接计算 (52)：
\[
J_{\operatorname{diag}(c\sigma_Z,\epsilon\sigma_Z)}
\begin{pmatrix}0&X_Z\\X_Z^\dagger&0\end{pmatrix}
=\frac2{\ln2}\sum_{ij}|(X_Z)_{ij}|^2
\frac{\ln(ca_i)-\ln(\epsilon a_j)}{ca_i-\epsilon a_j}.
\tag{54}
\]
相等本征值处取连续延拓。定义 \(\kappa\ge1\) 为三个 \(\sigma_Z\) 的最大谱条件数，置
\[
r=(8\kappa)^{-8},\quad \epsilon=\frac r{1+r},\quad
L=\ln(1/r)=8\ln(8\kappa),\quad l=\ln\kappa.
\tag{55}
\]
因为 \(r\kappa\le1/8\)，(54) 中每一核满足
\[
\frac1c\frac{L-l}{a_i}
\le\frac{\ln(ca_i)-\ln(\epsilon a_j)}{ca_i-\epsilon a_j}
\le\frac1c\frac{L+l}{(1-r\kappa)a_i}.
\tag{56}
\]
由 \(r_E=r_A\)、\(r_B\le r_A\)，若把三个 (54) 记为 \(J_A,J_B,J_E\)，则
\[
\begin{aligned}
q_0:=J_A+2J_E-2J_B
&\ge\frac{2r_A}{c\ln2}
\left[3(L-l)-\frac{2(L+l)}{1-r\kappa}\right]\\
&\ge\frac{2r_A}{7c\ln2}(5L-37l)>0.
\end{aligned}
\tag{57}
\]
最后严格正性由 \(5L-37l=40\ln8+3l>0\) 保证。

下面将正 Hessian 变为有限态的不等式。记
\[
P_0=J_A+2J_E,\quad N_0=2J_B,\quad
u_0=\frac{q_0}{2(P_0+N_0)}\in(0,1/2],
\quad M=\|\omega^{-1/2}Y\omega^{-1/2}\|_\infty.
\tag{58}
\]
取 \(0<z\le u_0/M\)，则 \(\rho(z)=\omega+zY\) 是态且两个边缘不变。

需要的 BKM 基态比较可直接验证。若 \((1-u)\sigma\preceq\theta\preceq(1+u)\sigma\)，则
\[
\frac1{1+u}J_\sigma(Z)\le J_\theta(Z)\le\frac1{1-u}J_\sigma(Z).
\tag{59}
\]
证明：在 resolvent 积分中用逆矩阵反序。其二次型的向量化矩阵为 \((\theta+tI)^{-T}\otimes(\theta+tI)^{-1}\)，两个正因子的 tensor order 保持；最后用 \(J_{c\sigma}(Z)=J_\sigma(Z)/c\)。CP 映射保持相同的基态乘法序，所以 (59) 同时适用于三个输出。

沿 \(0\le s\le z\)，取 \(u=sM\le u_0\)，得到
\[
q(s)\ge\frac{P_0}{1+u}-\frac{N_0}{1-u}
=\frac{q_0-u(P_0+N_0)}{1-u^2}\ge q_0/2.
\tag{60}
\]
三个固定产品参考的相对熵在 \(z=0\) 的值和一阶导数均为零。二阶积分因此给
\[
\boxed{\Phi_K(C:A)_{\rho(z)}
=\int_0^z(z-s)q(s)\,ds\ge q_0z^2/4>0.}
\tag{61}
\]
这给出无需非显式“充分小”的有限构造。若令 \(\alpha\) 为全局最优输入，即得到 (45) 的可计算存在证书。

实际 \(K_n\) 上可以进一步把谱条件数粗界为
\[
\kappa\le r_\alpha\,\kappa(\alpha)(3/(2p))^n,
\quad r_\alpha=\operatorname{rank}\alpha,
\tag{62}
\]
因为 \(C\preceq r_\alpha I\)、\(C\succeq(2p/3)^nI\)，\(K\alpha\succeq(2p/3)^nI\)。这个粗界随 \(n\) 很差；(61) 的意义是严格构造反例，而不是提供 \(G_n\) 的渐进下界或上界。

## 9. 回到实际两块：必须共同支付的精确组合

### 9.1 三个不同条件系统的拆分

仍取同一 \(\tau_{A_1A_2}\) 与两个真实 \(K\)。链式法则给
\[
t_{K\otimes K}(\tau)=t_K(\tau_1)+\Theta_K(\tau),
\]
\[
\Theta_K(\tau)=2S(B_2\mid B_1)-2S(E_2\mid E_1)-S(A_2\mid A_1).
\tag{63}
\]
先只处理块 2，把未处理的 \(A_1\) 当作共同量子记忆。再对块 1 作真实等距 \(A_1\simeq B_1E_1\)。定义
\[
U=I(B_2:E_1\mid B_1),\qquad V=I(E_2:B_1\mid E_1).
\tag{64}
\]
两个量来自同一真实 \(B_1E_1B_2E_2\) 状态。由于
\(S(B_2\mid B_1)-S(B_2\mid B_1E_1)=U\)，以及环境的相同链式法则，
\[
\boxed{\Theta_K(\tau)=T_K(A_2\mid A_1)+2U-2V.}
\tag{65}
\]
因此
\[
\boxed{g(\tau)=T_K(A_2\mid A_1)-a_n+2U-2V-\delta_1.}
\tag{66}
\]
本轮定理 2 说明，单独把第一项上界为零的路线普遍不合法。实际第一块如何处理记忆，以及 \(\delta_1\)，必须留在同一比较中。

### 9.2 允许合法条件局部重新优化的精确式

选择任意记忆处理 \(\Lambda:A_1\to J\)，其中 \(J\) 为经典输出，保留其 Stinespring 剩余 \(D\)。只在这个比较支路上处理记忆，不把 \(J\) 免费发送给实际 Bob。记由该比较支路诱导的合法块 2 条件输入为 \(\rho_{2|j}\)，概率 \(p_j\)，并置
\[
\bar\delta_2^{\Lambda}=\sum_jp_j[a_n-t_K(\rho_{2|j})]\ge0,
\quad
L_X^{\Lambda}=I(X:D\mid J),\quad X=A_2,B_2,E_2,
\]
\[
\Gamma_\Lambda=L_{A_2}^{\Lambda}+2L_{E_2}^{\Lambda}-2L_{B_2}^{\Lambda}.
\tag{67}
\]
由 (15) 及 (13)，
\[
T_K(A_2\mid A_1)-a_n=\Gamma_\Lambda-\bar\delta_2^{\Lambda}.
\]
代入 (66)，得到
\[
\boxed{g(\tau)=\Gamma_\Lambda+2U-2V-\delta_1-\bar\delta_2^{\Lambda}.}
\tag{68}
\]
此式对每个合法输入、每个这样的 \(\Lambda\)、全部边界秩成立。不同 \(j\) 的比较输入可以不同，故它确实允许外部局部重新优化；没有假设原边缘本身最优。

\(\Gamma_\Lambda\) 的三个量在比较支路中定义；\(U,V\) 在真实未测量过程定义。它们是同一输入的兼容数学比较，不意味着可在一个状态里同时保留未测量的 \(A_1\)、真实输出 \(B_1E_1\) 与任意测量旗标 \(J\)。不需要也没有使用这种非法复制。

若分多步处理同一量子边界，(18) 说明 \(\Gamma\) 精确累计，不重复支付历史深度。但要把 (68) 用到跨块长的优化序列，仍需额外的统一可比较性。

**式 (68) 不是已降低难度的 \(G_n\) 上界。** 它是精确等式，价值在于明确哪几项必须共同估计。真正尚需利用实际权重与完整 singlet 结构证明的，是某种可验证机制使这些项的净和有有效的小上界。

### 9.3 一个有用的充分条件及其局限

如果对每个真实输入 \(\tau\) 可以选 \(\Lambda\)，并独立证明
\[
\Gamma_\Lambda+2U\le2V+\delta_1+\bar\delta_2^{\Lambda}+h_n(p),
\tag{69}
\]
则 (68) 给 \(G_n\le h_n\)。但 (69) 本身与主目标同等强度，不能因为写成若干项就称其已经成为“小引理”。

若有具体结构类满足 \(L_{A_2}^\Lambda\le r_n\) 且
\(2U-2V-\delta_1-\bar\delta_2^\Lambda\le v_n\)，则 (16) 给
\[
G_n\le3r_n+v_n
\tag{70}
\]
在该结构类覆盖所有相关近最优输入的条件下成立。这是一个充分接口，不是本轮已建立的覆盖定理。

也不能要求这些正项分别对所有输入都小。例如恒等信道下，(68) 中的 \(\Gamma=-L_A\) 可以是大负数；用 \(3L_A\) 替代会丢掉必要抵消。因而后续应优先保留 \(\Gamma\)、\(-2V\) 与局部亏损，而非将它们全部变成正范数预算。

## 10. 数值诊断与严格区间证书

### 10.1 实际完整 \(K_4\) 的矩阵诊断

`code/verify_boundary.py` 从实际四-spin singlet 的两个正交向量构造 \(16\times2\) 嵌入，生成全部 256 个物理 Pauli Kraus，并保留完整最小 32 维环境。

核验参数为 \(p=0.01,0.03,0.07,0.11,0.15,0.19,0.23\)，不是以某个指定点代替参数证明。它检查：

- 复杂方向上的完整环境 RLD 等号与 Bob 的 RLD 收缩；
- (54) 的偏斜 qubit BKM 放大，以及 (57) 的显式正下界；
- 在实际 \(K_4\) 中，记忆 pinching 的三个相对熵损失及 (21) 的符号；
- 可分稀有记忆输入的互信息渐进趋势。

这些为浮点诊断，不是区间算术或全输入最优值证书。代码没有宣称诊断输入是 \(a_4\) 的最优态；也没有用两个数值优化下界相减来上界 \(G_4\)。

例如复杂方向诊断中的 \(r_B/r_A\) 与理论极限 \(3-2r_B/r_A\) 为：

| \(p\) | \(r_B/r_A\) | \(\Phi_K/I(C:A)\) 的预测极限 |
|---:|---:|---:|
| 0.01 | 0.96812377 | 1.06375245 |
| 0.03 | 0.90493459 | 1.19013082 |
| 0.07 | 0.78146066 | 1.43707867 |
| 0.11 | 0.66311465 | 1.67377071 |
| 0.15 | 0.55141852 | 1.89716296 |
| 0.19 | 0.44788661 | 2.10422678 |
| 0.23 | 0.35396773 | 2.29206454 |

这些是具体输入与方向的值，不是对方向优化后的常数。全参数结论来自 (31)、(40)–(42)，不是这张表的外推。

### 10.2 一个可完全写出的物理 qubit 例子

这一例子用于独立核对有限态熵公式，不替代完整 singlet 定理。令输入 \(\alpha=I_2/2\)、\(X=sZ/2\)，其中 \(0<s<1\)。输入态 (35) 可分，两个输入边缘固定。令
\[
q_s(\epsilon)=\frac{1-\sqrt{1-4\epsilon(1-\epsilon)(1-s^2)}}2,
\quad \lambda=1-4p/3.
\]
直接对两个 \(2\times2\) 条件记忆态对角化，得到
\[
I(C:A)=h_2(\epsilon)-h_2(q_s(\epsilon)),
\quad I(C:B)=h_2(\epsilon)-h_2(q_{\lambda s}(\epsilon)).
\tag{71}
\]
完整 Pauli 环境的参考为 \(\operatorname{diag}(w_0,w_1,w_2,w_3)\)，其中 \(w=(1-p,p/3,p/3,p/3)\)。\(K^c(X)\) 只连接 \(I,Z\) 与 \(X,Y\) 两对 Pauli 标签。带记忆的环境态分成四个 \(2\times2\) 块，索引有序对
\[
(i,j)\in\{(0,3),(3,0),(1,2),(2,1)\}.
\]
各块两个本征值为
\[
\mu_{ij}^{\pm}=\frac{cw_i+\epsilon w_j
\pm\sqrt{(cw_i-\epsilon w_j)^2+4c\epsilon s^2w_iw_j}}2.
\tag{72}
\]
由此
\[
I(C:E)=h_2(\epsilon)+H_4(p)+\sum_{ij,\pm}\mu_{ij}^{\pm}\log_2\mu_{ij}^{\pm}.
\tag{73}
\]
式 (40) 的系数在此为 \(r_A=r_E=s^2,r_B=\lambda^2s^2\)，故
\[
\frac{\Phi_K}{I(C:A)}\to3-2\lambda^2.
\tag{74}
\]

`code/certify_qubit_entropy.py` 用有向区间运算计算 (71)–(73)。为避免相消，小本征值使用行列式除以大本征值。取精确有理数 \(s=2/5,\epsilon=10^{-20}\)，得到：

| 精确 \(p\) | \(I(C:E)/I(C:A)\) 的显示值 | \(\Phi_K/I(C:A)\) 的显示值 | 严格结论 |
|---|---:|---:|---|
| \(1/100\) | 0.8782344913 | 0.8095468797 | 区间下端严格正 |
| \(7/100\) | 0.9275768370 | 1.2116275367 | 区间下端严格正 |
| \(19/100\) | 0.9587533131 | 1.8034186210 | 区间下端严格正 |
| \(23/100\) | 0.9653317379 | 1.9701823740 | 区间下端严格正 |

完整上下端保存在 `certificates/qubit_entropy_intervals.json`，以精确二进制区间端点向外取整到有理十进制网格，并保留整数分子及共同分母；显示表只作四舍五入。同一文件还认证了 (46) 中 \(H_4(1/100)<1/8\) 及正的 \(a_4\) 基准下界。这里 \(\Phi_K>0\) 是对同一固定输入边缘的条件得分增益；没有数值认证该 \(\alpha\) 是任意给定参数下的单块最优点。定理 2 对真正最优 \(\alpha\) 的结论来自解析证明。

## 11. 从单步到最终尾界：哪些逻辑接口仍未闭合

定义已扣除融合项的有限块速率
\[
s_n(p)=\frac{a_n(p)}n+T_f(n,p).
\]
由 \(a_{2n}-2a_n=f_n+G_n\) 及 \(T_f(n)=f_n/(2n)+T_f(2n)\)，
\[
\boxed{s_{2n}-s_n=\frac{G_n}{2n},\qquad R-s_n=T_G(n).}
\tag{75}
\]
所以必须控制的是各尺度独立重新优化后的增量总预算。

### 11.1 显式次线性上界仍需足够可求和

若 \(G_N\le C N^{1-\eta}\)、\(\eta>0\)，则
\[
T_G(n)\le\frac{C}{2(1-2^{-\eta})}n^{-\eta}.
\tag{76}
\]
若只有 \(G_N\le CN/\log N\)，逐项代入会给出调和级数式的发散上界，尚不能认证真实尾部。若 \(G_N\le CN/(\log_2N)^{1+\eta}\)，则令 \(x=\log_2n\)，
\[
T_G(n)\le\frac C2\left[x^{-1-\eta}+\frac{x^{-\eta}}\eta\right].
\tag{77}
\]
这里用递减函数的积分比较求和。固定有限前缀之后的正确剩余项是
\[
T_G(n)=\sum_{j=0}^{J-1}\frac{G_{2^jn}}{2^{j+1}n}+T_G(2^Jn),
\tag{78}
\]
后项不再额外乘 \(2^{-J}\)。

### 11.2 一个允许直接控制累计量的充分定理

若能构造独立于未知 \(R\) 的可计算非负 \(P(n,p)\to0\)，以及非负 \(r_n(p)\)，使对所有合法偶数 \(n\)
\[
\boxed{\frac{G_n(p)}{2n}\le P(n,p)-P(2n,p)+\frac{r_n(p)}{2n},}
\tag{79}
\]
并有显式可消失尾 \(E_r(n,p)\ge\sum_jr_{2^jn}/(2^{j+1}n)\)，那么有限求和再令长度趋无穷给
\[
\boxed{T_G(n,p)\le P(n,p)+E_r(n,p).}
\tag{80}
\]
这不必先给每个 \(G_n\) 一个最优逐点渐进式。证明只是望远镜求和；**(79) 的实际物理证书尚未构造**。不能把 \(P\) 定义为未知 \(T_G\) 后称作解决。

### 11.3 取上确界后的统一性仍是独立负担

对有限尺度集合，总有
\[
\sup_{\text{相容状态历史}}\sum_jF_j(\tau_j)
\le\sum_j\sup_{\tau_j}F_j(\tau_j).
\tag{81}
\]
一个只控制左侧的历史定理，不能自动控制右侧的独立最优值。第 4 节的精确记忆累计公式保持同一 \(A,K\)，尚不解决跨尺度相容性。后续需要一个在任意输入上统一成立、允许比较态重新选取的物理不等式，或者需要另证近最优输入的相容化及其显式代价。

## 12. 本轮结论对研究路线的具体影响

| 路线 | 本轮结论 | 后续处理 |
|---|---|---|
| 将单块全局最优性直接提升到任意量子记忆，误差为零 | 定理 2、(51) 给全块长障碍，甚至可分记忆扩张即可失败 | 停止将此作为无条件主桥梁 |
| 对完整环境使用小于一的固定边缘量子互信息收缩系数 | (44) 给系数恰为一 | 不能用普通经典 SDPI 常数替换它 |
| 用记忆维数或记忆边缘熵的下降单独支付历史 | 记忆边缘可保持完全不变，条件得分仍发生变化 | 势函数必须看联合相关或显式支付其丢失 |
| 对同一量子边界作连续处理并保留符号 | (15)、(18) 严格成立，且可控为无深度因子的总信息损失 | 可作为实际 reduction 的技术接口 |
| 真实双侧噪声、量子边界、局部重优化共同补偿 | 精确组合是 (68)，但尚无有效小上界 | 这是下一轮应保留的主攻对象 |

最具体的剩余问题是：实际加权 \(K_n\) 的两个输出如何迫使
\[
\Gamma_\Lambda+2U-2V-\delta_1-\bar\delta_2^\Lambda
\tag{82}
\]
在所有困难输入与各尺度重新优化后，满足一个有可计算消失尾的上界。这个量与 \(g\) 精确相同；(82) 的分解帮助暴露可抵消的物理来源，尚未降低其普适证明难度。

因此下一步不应单独要求 \(\Gamma\)、\(U\) 或某个正范数都小。应研究至少一项真正来自实际 \(K_n\) 的共同约束，使量子记忆增加的得分与另一侧噪声造成的损失、局部重新优化信用联系起来；证明应在取最大值之前保留合法比较，或在取最大值之后给明确的值函数证书。

如果未来得到 (76)、(77) 或 (79) 之一的实际物理版本，才可结合已有融合误差与有限块认证优化，形成
\[
0\le R(p)-a_n(p)/n\le E_f(n,p)+\varepsilon_G(n,p).
\tag{83}
\]
这将给原操作率可认证的紧逼近；闭式容量公式是更强的额外目标。本轮尚未达到 (83) 中未知部分的有效控制。

## 13. 复现与审查说明

在包根目录执行：

```bash
python code/verify_boundary.py
python code/certify_qubit_entropy.py
```

依赖：Python 3、NumPy、SciPy、mpmath。解析证明不依赖软件的随机输出。

- `certificates/boundary_diagnostics.json`：实际完整 \(K_4\) 的浮点诊断与固定随机种子；不标作严格区间证书。
- `certificates/qubit_entropy_intervals.json`：显式物理 qubit 例子的有向区间上下端；各输入参数均为精确有理数。
- 全块长正性、互补 RLD 恒等式、稀有记忆熵渐近、完整提升障碍、量子记忆处理恒等式和尾界条件性转移，均在本文给出解析证明。

本轮没有进行新的码族全局搜索，没有认证新的 \(a_n,b_n,G_n\) 数值，也没有把同源模型的一致意见当作外部数学验证。

