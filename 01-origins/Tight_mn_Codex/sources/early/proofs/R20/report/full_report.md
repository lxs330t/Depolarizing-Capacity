# 第二十轮：正响应核、局部比较态修复与真实条件信息输运

本轮围绕实际 \(G_n\) 的可求和尾界完成四路推导、主控独立推导和交叉审查。最终尾界仍未证明，也没有新的容量数值区间。新增的主要内容是：带任意量子记忆的正响应核及同输入联合／边缘测度序；具有可求和得分成本的外部比较态支撑修复；正噪声区间上的线性参数输运；以及完整 singlet、完整参考下变化条件信息的严格反例和正确累计修复。

“本轮推导”表示相对上一轮记录新增，不声称文献优先性。正积分工具来自 Frenkel，软支撑正则化属于 skew/telescopic relative entropy。下文明确区分已证、条件性和未闭合结论；后附完整分支推导、文献适用条件与独立审查。

## 1. 原始任务与共同符号

退极化参数 \(p\) 是总非恒等 Pauli 概率：
\[
\mathcal N_p=(1-p)\operatorname{id}
+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad \eta_p=1-\frac{4p}3.
\tag{O20.1}
\]
资源态为 \(\rho_p=(\operatorname{id}\otimes\mathcal N_p)(\Phi_2)\)。只允许 Alice 到 Bob 的单向 LOCC；误差趋零时的最优 EPR 产出率沿用已有操作归约，为 \(R(p)=Q(\mathcal N_p)\)。本轮没有研究双向 LOCC，也没有把已有操作等价当作新证明。

对偶数 \(n\)，\(A_n=M_{n,0}\) 是完整物理 singlet 空间，\(K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}\)。参考 \(R\) 始终是完整输入纯化，\(E\) 始终是整个实际互补输出。定义
\[
\begin{aligned}
t_K(\tau)&=2I_c(\tau,K)-S(\tau)=S(\tau)-2I(R:E),\\
a_n&=\max_{\mathcal S(A_n)}t_{K_{n,p}},\\
b_n&=\max_{\mathcal S(A_n\otimes A_n)}t_{K_{n,p}\otimes K_{n,p}},\\
G_n&=b_n-2a_n,\qquad f_n=a_{2n}-b_n.
\end{aligned}
\tag{O20.2}
\]
\(A_n\otimes A_n\) 是 \(A_{2n}\) 的真子空间。已有精确结构为
\[
R-\frac{a_n}{n}
=\sum_{j\ge0}\frac{G_{2^jn}+f_{2^jn}}{2^{j+1}n}.
\tag{O20.3}
\]
融合尾已有显式 \(O(\sqrt{\log n/n})\) 上界。定性结论 \(G_n/n\to0\) 以及非负级数收敛也已知道；目标是有效误差模数。

令 \(\delta_n(\rho)=a_n-t_K(\rho)\)。直接熵展开给出
\[
\begin{aligned}
\Xi_n(\tau)&=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2),\\
t_{12}(\tau)&=t_1(\tau_1)+t_2(\tau_2)+\Xi_n(\tau),\\
G_n&=\max_\tau\left[\Xi_n(\tau)-\delta_n(\tau_1)-\delta_n(\tau_2)\right].
\end{aligned}
\tag{O20.4}
\]
主问题是相关性在支付局部重优化损失之后还能兑现多少收益；原始相关很大，并不意味着 \(G_n\) 很大。

## 2. 支撑修复的得分成本可以显式求和

设 \(\alpha\) 是实际局部精确优化器，\(\rho\) 是任意合法局部均值。选择
\[
\beta_q=(1-q)\alpha+q\rho,\qquad0<q<1.
\tag{O20.5}
\]
令 \(\chi_A,\chi_B,\chi_E\) 是这个二元集合的输入、Bob、完整环境 Holevo 信息。严格展开得分：
\[
t(\beta_q)=(1-q)a_n+qt(\rho)+2\chi_B-2\chi_E-\chi_A.
\]
由 \(0\le\chi_B,\chi_E\le\chi_A\le h_2(q)\)，
\[
\boxed{\delta_n(\beta_q)\le q\delta_n(\rho)+3h_2(q),\qquad
D_{\max}(\rho\Vert\beta_q)\le\log_2(1/q).}
\tag{O20.6}
\]
不需要 \(t\) 的凹性。对有限或可数保持均值的分支集合 \(\rho=\sum_hp_h\eta_h\)，Donald 恒等式给出
\[
\boxed{\sum_hp_hD(\eta_h\Vert\beta_q)
=\chi_A+D(\rho\Vert\beta_q)
\le\chi_A+\log_2(1/q).}
\tag{O20.7}
\]
Bob 和完整真实环境的版本同样成立，没有逐分支 \(1/p_h\) 代价。

取 \(q_k=(k+1)^{-3}\)，由 \(\log_2\dim A_k\le k\) 和 \(\delta_k(\rho)\le4k\)，
\[
\delta_k(\beta_k)\le e_k:=
\frac4{(k+1)^2}
+\frac{9\log_2(k+1)+3\log_2e}{(k+1)^3}.
\]
积分比较得到
\[
\boxed{\sum_{k\ge n}e_k
\le\frac4n+
\frac{\frac92\log_2n+\frac{15}4\log_2e}{n^2}.}
\tag{O20.8}
\]
其中
\[
\int_n^\infty\frac{\log_2x}{x^3}\,dx
=\frac{\log_2n}{2n^2}+\frac1{4n^2\ln2}.
\]
因此支撑修复的得分成本已可在全部长度上累计。每次中心变换的对数散度成本本身还不能独立重复收费。

## 3. 必须区分单态漂移与共同均值的集合消去

定义
\[
\Psi_\beta(\rho)=2D(K\rho\Vert K\beta)
-2D(K^c\rho\Vert K^c\beta)-D(\rho\Vert\beta),
\]
以及
\[
H_\beta=\log_2\beta+
2(K^c)^\dagger\log_2K^c\beta-2K^\dagger\log_2K\beta.
\]
在共同支撑内，严格熵展开为
\[
\boxed{t(\rho)=t(\beta)-\Psi_\beta(\rho)
+\operatorname{Tr}[(\rho-\beta)H_\beta].}
\tag{O20.9}
\]
精确优化器的驻点条件只能在其优化支撑内使最后一项为零。近最优不等于近似驻点。

本轮证明这个误用会产生实际线性错误。对 \(n=4m\)、固定 \(0<p\le1/1024\)，完整 \(A_4\) 的均匀态 \(\omega_4\) 满足 \(t(\omega_4)>57/64\)，从而
\[
a_n(p)\ge\frac{57}{256}n.
\tag{O20.10}
\]
证明使用 \(S(B)\ge1\)、\(S(E)\le4h_4(p)\)，故 \(t(\omega_4)\ge1-8h_4(p)\)。任取合法纯态 \(\rho\)，其得分为零。将其以 \(q=(n+1)^{-3}\) 混入精确优化器，得到上述软中心 \(\beta\)。它的缺口为 \(O(n^{-2})\)，但令 \(L=3\log_2(n+1)\)，数据处理只给出 \(-3L\le\Psi_\beta(\rho)\le L\)。所以
\[
\operatorname{Tr}[(\rho-\beta)H_\beta]
\le-\frac{57}{256}n+e_n+3\log_2(n+1).
\tag{O20.11}
\]
这是实际 singlet 域上的一阶漂移障碍，不否定软支撑修复本身。

另一方面，两个真实集合若确实具有同一个均值 \(\mu\)，则在任意固定兼容中心下，一阶漂移的集合平均完全相同。因此
\[
\boxed{\mathbb E_Wt-\mathbb E_Jt
=-\mathbb E_W\Psi_\beta+\mathbb E_J\Psi_\beta.}
\tag{O20.12}
\]
对乘积软局部中心，剩余项仍精确包含 \(\mathbb E_W\Xi-\mathbb E_J\Xi\)。它是有符号的输入、Bob 与完整环境相关响应。真实 \(J\) 投影可以 steering 第二块，不能删除第二块条件得分。共同均值消去修复了合法性，但没有给剩余量的大小或方向。

## 4. 同一正测度控制整条固定条件噪声响应

取任意量子态 \(\rho_{VCQ}\)，物理 qubit 为 \(Q\)，量子记忆 \(V,C\) 任意。只改变 \(Q\) 的噪声，保持其他操作和 \(C\) 不变：
\[
\sigma=\frac{I_Q}2\otimes\rho_{VC},\qquad
\rho_\lambda=\sigma+\lambda(\rho-\sigma),\qquad
F(\lambda)=I(V:Q\mid C)_{\rho_\lambda}.
\tag{O20.13}
\]
保留率 \(\lambda=1-4p/3\)。存在与 \(\lambda\) 无关的有限正测度 \(\nu\)，支撑在 \([-3,1]\)，使
\[
\boxed{F(\lambda)=\lambda^2\int_{-3}^{1}
\frac{d\nu(x)}{1-\lambda x}.}
\tag{O20.14}
\]
它把同一输入在不同噪声点的响应关联起来。

证明的关键是保留非负数据处理缺口。令 \(T=\operatorname{Tr}_V\)、\(\Delta=\rho-\sigma\)，则
\[
F(\lambda)=D(\rho_\lambda\Vert\sigma)
-D(T\rho_\lambda\Vert T\sigma).
\]
定义
\[
h(u)=\operatorname{Tr}(\sigma+u\Delta)_-
-\operatorname{Tr}T(\sigma+u\Delta)_-\ge0.
\]
Pauli twirl 给出 \(\rho\preceq4\sigma\)，所以 \(h(u)=0\) 于 \([-1/3,1]\)。Frenkel 积分公式作 \(u=(1-t)\lambda\) 替换后，
\[
F(\lambda)=\frac{\lambda^2}{\ln2}
\int_{\mathbb R}\frac{h(u)}{|u|^3(1-\lambda/u)}\,du.
\tag{O20.15}
\]
把正测度 \(h(u)du/(\ln2|u|^3)\) 经 \(x=1/u\) 推前，即得(O20.14)。这并非把两个独立的 BKM 界相减。

令 \(J=F/\lambda^2\)、\(H=\lambda J\)。任意有限内点集合的矩阵
\[
\boxed{\left(
\frac{H(\lambda_i)-H(\lambda_j)}{\lambda_i-\lambda_j}
\right)_{ij}\succeq0}
\tag{O20.16}
\]
对角项取导数。因为 \(L_{ij}=\int d\nu(x)/[(1-\lambda_ix)(1-\lambda_jx)]\)，它是 Gram 矩阵。矩 \(m_k=\int x^kd\nu\) 的 Hankel 矩阵及支撑局部化矩阵同样半正定。Cauchy-Schwarz 进一步给出
\[
JJ''\ge2(J')^2,\qquad
\boxed{\frac{d^2}{d\lambda^2}\frac{\lambda^2}{F(\lambda)}\le0}
\quad(F>0).
\tag{O20.17}
\]
正测度总质量有尖锐的记忆维数无关界
\[
\boxed{\nu([-3,1])\le\frac3{2\ln2}.}
\tag{O20.18}
\]
其证明将 \(F''(0)\) 写成 BKM 数据处理缺口，并用
\(g_\sigma(\Delta)\le\operatorname{Tr}\Delta\sigma^{-1}\Delta\le3\)。
最大纠缠 \(VQ\)、平凡 \(C\) 取等。Bell 例子的密度为
\((x+3)/(4\ln2)\) 于 \([-3,0]\)，以及 \(3(1-x)/(4\ln2)\) 于 \([0,1]\)。
前三矩为 \(3/(2\ln2),-1/\ln2,7/(4\ln2)\)。精确有理数矩阵验证和非交换积分诊断均已完成。

## 5. 实际同输入的联合／边缘响应具有正测度序

在合法两块输入的完整纯化 \(RA_1A_2\) 中，\(Q\) 属于第一块，\(C_1\) 是其余 Bob 输出，第二块实际扩张为 \(A_2\to B_2E_2\)。定义
\[
F_L=I(RA_2:Q_\lambda\mid C_1),\qquad
F_J=I(R:Q_\lambda\mid C_1B_2).
\]
局部参考包含另一块原输入。合法链式法则给出
\[
\boxed{F_L-F_J=
I(B_2:Q_\lambda\mid C_1)
+I(E_2:Q_\lambda\mid RC_1B_2).}
\tag{O20.19}
\]
四项来自同一个实际算子 pencil 的边缘，负部分积分之前即逐点相消，故
\[
\boxed{\nu_L=\nu_J+\nu_{B_2}+\nu_{E_2},
\qquad\nu_L-\nu_J\ge0.}
\tag{O20.20}
\]
相应的固定输入相关得分满足
\[
\Xi(\lambda)-\Xi(0)
=-2\lambda^2\int\frac{d(\nu_L-\nu_J)(x)}{1-\lambda x}.
\tag{O20.21}
\]
这是真实量子记忆下的共同可实现性结构。不过这里比较的是联合输入自己的边缘；定义 \(a_n\) 的外部局部优化器可以具有不同输入与不同响应测度。本定理没有提供跨不同优化输入的测度序。

## 6. 变化条件系统的真实修正有正有负

若条件系统经过真实增量 \(C\to C'F\)，则
\[
\begin{aligned}
&I(V:Q\mid C')-I(V:Q\mid C'F)\\
&\quad=I(V:F\mid C')-I(V:F\mid C'Q)=:\Gamma.
\end{aligned}
\tag{O20.22}
\]
\(\Gamma\) 不能直接当作非负信用。

本轮先给出全秩、实际 IID Pauli 噪声下的经典三比特反例：CMI 可在指定正噪声内点严格为零，其他噪声点严格正。该例不属于 singlet 域，范围单列。

更强的独立证书直接位于完整 \(A_4\)。取
\(\omega_4=I_{A_4}/2\) 的完整参考 \(R\)，\(Q=B_1,C=B_{234}\)，所有 qubit 同时噪声 \(p\) 时记
\(F_R(p)=I(R:B_1\mid B_{234})\)。精确谱与有理对数区间给出
\[
\begin{aligned}
F_R(1/1000)&\in
[0.01460359142331330605,\;0.01460359142331330610],\\
F_R(1/100)&\in
[0.09844719922109553967,\;0.09844719922109553972].
\end{aligned}
\tag{O20.23}
\]
它增长超过六倍，否定将固定条件收缩因子直接搬到全部输出同步噪声的路线。

同一实际完整参考中，\(\Gamma\) 也有两种符号。固定 \(Q\) 噪声 \(1/1000\)，条件三粒子从 \(1/1000\) 变至 \(1/100\)，
\[
\Gamma\in
[0.09738063446538001122,\;0.09738063446538001131].
\]
固定 \(Q\) 噪声 \(11/50\)，条件三粒子从 \(11/50\) 变至 \(49/200\)，
\[
\Gamma\in
[-0.00266755493872088692,\;-0.00266755493872088683].
\tag{O20.24}
\]
证书使用有理矩阵的特征多项式、Sturm 隔离与带误差界对数级数；不是浮点符号猜测。

把固定 \(A_4\) 模块放在精确 \(A_{n-4}\) 优化器旁，合法输入相对 \(a_n\) 的缺口至多19；联合最优核心的版本缺口至多35。因此不能对所有常数缺口输入无条件套用固定条件收缩。此结论没有精确优化器声明，也不反驳带缺口、概率权重或选择规则的补偿定理。缺口只在起点均匀噪声处认证；固定模块贡献为 \(O(1)\)，不反驳允许 \(o(n)\) 累计误差或选择特殊精确优化器的定理。

## 7. 一个共同新环境可以在整条链中只收费一次

整条链若共享同一个 \(C\to C'F\)，则
\[
\begin{aligned}
\Gamma_j
&=I(V:Q_j\mid Q_{<j}C')-I(V:Q_j\mid Q_{<j}C'F)\\
&=I(V:F\mid C'Q_{<j})-I(V:F\mid C'Q_{\le j}).
\end{aligned}
\]
所以
\[
\boxed{\sum_{j=1}^m\Gamma_j
=I(V:F\mid C')-I(V:F\mid C'Q^m),\qquad
\left|\sum_j\Gamma_j\right|\le2S(F).}
\tag{O20.25}
\]
不再额外乘目标粒子数 \(m\)。这要求共同状态、共同扩张与共同条件链；换成各自独立优化的条件态后不能形式相消。正噪声区间还能用下节线性模数，支付条件块 \(k\) 个 qubit 的 \(O(k\delta)\) 位移成本。

## 8. 实际正噪声上的线性参数输运与条件性尾界

对任意 qubit 与任意量子记忆，在 \(0<p<3/4\) 内真实退极化输出满足
\[
\frac{2p}{3}I_Q\otimes\rho_C
\preceq\rho_{QC}(p)\preceq2I_Q\otimes\rho_C.
\tag{O20.26}
\]
下界来自实际替换分量，上界来自 qubit pinching。因此在共同正支撑上
\[
\log_2(2p/3)I\preceq
\log_2\rho_{QC}(p)-I_Q\otimes\log_2\rho_C
\preceq I.
\]
无需对易假设。条件模对数的谱振幅至多 \(\log_2(3/p)\)，半个导数迹范数至多1，故
\[
\left|\frac d{dp}S(Q\mid C)\right|
\le\log_2(3/p).
\tag{O20.27}
\]
固定完整参考的输出 hybrid 每次改变一个物理 qubit；\(I_c\) 的变化是两个小维数条件熵之差。积分得
\[
\boxed{|t_{n,p}(\tau)-t_{n,q}(\tau)|
\le4n|p-q|\log_2\frac3{\min(p,q)}}.
\tag{O20.28}
\]
对全部合法输入、\(0<p,q<3/4\) 成立。最大化并使用噪声单调性，
\[
\boxed{|G_n(p)-G_n(q)|
\le8n|p-q|\log_2\frac3{\min(p,q)}}.
\tag{O20.29}
\]
零噪声端另用 Winter 的一般模数，不延伸这个发散常数。

因此，若未来证明实际缓冲比较
\[
\boxed{b_n(p)\le2a_n(p-\kappa/n)+Cn^\beta,\qquad\beta<1,}
\tag{O20.30}
\]
在紧区间 \(I=[p_-,p_+]\Subset(0,1/4)\) 上有显式常数与起始块长，那么对
\(n\ge\max(n_0,2\kappa/p_-)\)，
\[
\boxed{\mathcal T_G(n,p)\le
\frac{8\kappa\log_2(6/p_-)}n+
\frac{Cn^{\beta-1}}{2-2^\beta}.}
\tag{O20.31}
\]
证明先得
\(G_m(p)\le8\kappa\log_2(6/p_-)+Cm^\beta\)，再做二进尺度求和。这是条件性推论；式(O20.30)仍是未证明的物理命题。技术噪声缓冲成本已降到 \(O(1/n)\)，并未由此证明联合优化收益受控。

## 9. 文献迁移与最后缺口

查阅覆盖信道比较与 reverse DPI、完整／条件收缩系数、非交换近似张量化与统计力学条件期望、熵累积、信息组合与熵幂、低噪声展开、相对熵凸优化和容量认证。没有把只读到摘要的来源作为定理前提。

近期条件收缩文献明确区分 ordinary、complete、conditional、product-reference 与 stabilized conditional 系数。局部优化器支撑上的普通比较，不自动满足更强量子旁信息假设。固定点相对熵的两条收缩不等式也不能直接相减成为 receiver-minus-bath 定理。

实际 \(A_4\) 的两个正交 singlet 编码还能满足每个单环境均不含逻辑比特信息，却有
\[
I(X:E_1E_2)\ge p(1-p)h_2(1/3)>0.
\tag{O20.32}
\]
独立复制使整个环境信息线性增长；信息来自同一 one-error 扇区的误差位置相干。单站点盲性因此不能替代熵累积所需的条件非信号性。这个模块没有全局近最优声明。

| 层次 | 本轮状态 | 对容量目标的作用 |
|--|--|--|
| 外部比较态支撑 | 已修复，得分成本可求和 | 消除独立技术障碍 |
| 真正共同均值的中心漂移 | 精确相消 | 避免逐分支谱和稀有概率代价 |
| 同输入局部响应 | 正测度、矩与 Loewner 约束 | 给出共同可实现性结构 |
| 同输入联合／边缘响应 | 正测度序 | 保留完整量子记忆与局部参考 |
| 变化条件系统 | 有符号真实环境修复，共同链只收费一次 | 控制兼容的小噪声输运 |
| 外部局部重优化后的跨尺度收益 | 仍缺物理补偿 | 实际 \(G\) 尾界开放 |
| 新容量区间／解析 tight 公式 | 未得到 | 不宣称数值端点改善 |

现在更准确的缺口是：同一真实输入的噪声响应已有可检查的正核约束，但外部局部优化器可能改变输入、支撑和条件相关。如何由局部缺口与有符号环境响应支付这种改变的净收益，并在尺度上累计，仍需新约束。

下一步可主攻(O20.30)或足以推出它的局部引理。必须保留共同源和局部重优化缺口，不把各正测度独立优化；必须用同一个真实新环境累计变化条件项。任何声称 \(G_n\) 已受控的结论，都应实际代入(O20.3)得到显式趋零误差，不得用未知 \(nR-a_n\) 充当可计算误差。

## 10. 验证范围

全块长结论由解析证明承担。有限维浮点计算只核对公式；严格反例由有理矩阵、特征多项式、Sturm 根隔离和对数区间承担。完整源文件保留脚本、证书、原始文献定理位置、未闭合状态和分支推导。

反例只否定明确候选引理，不证明最终 tight 目标不可能。有效正则化尾、解析容量公式和匹配可达构造，仍是不同完成标准。


\clearpage

# A20: external local centers with summable score cost

All logarithms and entropies are base 2. The results below hold for every finite-dimensional channel, hence in particular for the actual complete-singlet channels at every `0<p<1/4`. They repair support and averaged center change. They do **not** prove quantum-memory amplification, an effective gain tail, or an analytic capacity formula.

## A20.1. Score and mixing identities

Let `N:A->B` be a channel, let `N^c:A->E` be its entire complement, and put

\[
t_N(\rho)=2S(N\rho)-2S(N^c\rho)-S(\rho),\qquad
a(N)=\max_{\rho\in\mathcal S(A)}t_N(\rho),\qquad
\delta_N(\rho)=a(N)-t_N(\rho).
\tag{A20.1}
\]

The legal density-operator domain is the full state space of the declared input subspace. Let `alpha` be an exact maximizer (existence follows from finite-dimensional compactness and entropy continuity). For arbitrary legal `rho` and `0<q<1`, define a different lawful local comparison state

\[
\beta_q=(1-q)\alpha+q\rho.
\tag{A20.2}
\]

It is allowed to depend on `rho`: it is still one state on the same local input space, not a correlated two-block comparator or an operation on an inaccessible purifier.

For `X=A,B,E`, let `chi_X` denote the Holevo information of the binary ensemble `{1-q,alpha;q,rho}` after the identity, `N`, or `N^c`. Expanding each entropy gives the exact equality

\[
t_N(\beta_q)
=(1-q)t_N(\alpha)+qt_N(\rho)
+2\chi_B-2\chi_E-\chi_A.
\tag{A20.3}
\]

Data processing gives `0<=chi_B,chi_E<=chi_A<=h_2(q)`. Consequently

\[
\boxed{0\le\delta_N(\beta_q)
\le q\delta_N(\rho)+3h_2(q).}
\tag{A20.4}
\]

The lower bound uses optimizing alpha, not concavity of `t`. In fact `t` need not be concave.

For any input state, `-S(rho)<=I_c(rho,N)<=S(rho)`. The upper inequality follows from `I(R:B)<=2S(R)` on a purification, and the lower from `I(R:B)>=0`. Hence

\[
-3S(\rho)\le t_N(\rho)\le S(\rho),\quad
0\le a(N)\le\log\dim A,\quad
0\le\delta_N(\rho)\le4\log\dim A.
\tag{A20.5}
\]

The lower bound on `a` uses any pure input, whose Bob and entire-environment entropies agree and whose score is zero.

## A20.2. Support repair and aggregate branch comparison

**Theorem A20.1.** For the center (A20.2),

\[
\rho\preceq q^{-1}\beta_q,\qquad
D_{\max}(\rho\Vert\beta_q)\le\log(1/q),\qquad
D(\rho\Vert\beta_q)\le\log(1/q).
\tag{A20.6}
\]

Let `rho=sum_h p_h eta_h` be any finite or countable preserving ensemble of legal input states. Then all displayed relative entropies below are finite and

\[
\boxed{\sum_hp_hD(\eta_h\Vert\beta_q)
=\chi_A+D(\rho\Vert\beta_q)
\le\chi_A+\log(1/q),}
\tag{A20.7}
\]

where `chi_A=S(rho)-sum_h p_h S(eta_h)`. For each channel `M` (in particular `N` and the true `N^c`),

\[
\sum_hp_hD(M\eta_h\Vert M\beta_q)
=\chi_M+D(M\rho\Vert M\beta_q)
\le\chi_A+\log(1/q).
\tag{A20.8}
\]

**Proof.** Positivity of `(1-q)alpha` proves the operator inequality in (A20.6), so support(rho) is contained in support(beta_q). Every positive-probability branch obeys `p_h eta_h<=rho<=beta_q/q`; thus its support is contained too. Operator monotonicity of logarithm on the common containing support gives `D(rho||beta_q)<=log(1/q)`; alternatively use `D<=Dmax`. Expanding all finite-dimensional logarithms proves

\[
\begin{aligned}
\sum_hp_hD(\eta_h\Vert\beta_q)
&=-\sum_hp_hS(\eta_h)-\operatorname{Tr}\rho\log\beta_q\\
&=S(\rho)-\sum_hp_hS(\eta_h)+D(\rho\Vert\beta_q).
\end{aligned}
\]

For countable ensembles, entropy is bounded by `log dim A`, and `log beta_q` is bounded on its finite-dimensional positive support. The series therefore converge without assuming finite `H(H)`. The same expansion after `M` proves the output equality, and relative-entropy/Holevo data processing proves its final bound. No factor `1/p_h` enters the averaged result. The per-branch domination bound `Dmax(eta_h||beta_q)<=log(1/(q p_h))` remains true but is not used to sum errors. QED.

This is the familiar skew/telescopic relative-entropy support regularization, combined here with the tilted-score optimum and actual branch ensembles. No priority claim is made for the divergence bound itself; see LITERATURE.md.

Define the signed centered functional

\[
F_\beta(\omega)=D(\omega\Vert\beta)
+2D(N^c\omega\Vert N^c\beta)-2D(N\omega\Vert N\beta).
\tag{A20.9}
\]

Writing `D_A,D_B,D_E` for the three divergences, DPI gives `0<=D_B,D_E<=D_A`, and hence

\[
-D_A\le F_\beta(\omega)\le3D_A.
\tag{A20.10}
\]

The external mean-center term that could be infinite at alpha is now explicitly bounded:

\[
-\log(1/q)\le F_{\beta_q}(\rho)\le3\log(1/q).
\tag{A20.11}
\]

For the preserving ensemble,

\[
\boxed{\sum_hp_hF_{\beta_q}(\eta_h)
=F_{\beta_q}(\rho)+\mathcal B,\qquad
\mathcal B=\chi_A+2\chi_E-2\chi_B.}
\tag{A20.12}
\]

Thus `-chi_A<=B<=3chi_A`, and independently

\[
-(\chi_A+\log(1/q))
\le\sum_hp_hF_{\beta_q}(\eta_h)
\le3(\chi_A+\log(1/q)).
\tag{A20.13}
\]

All occurrences of `E` in this proof are the entire actual complement. No error-count measurement or environment pinching is inserted.

## A20.3. A score-accurate center schedule with a summable total cost

Apply the theorem to `N=K_(k,p)` on the complete physical singlet `A_k`, where `log dim A_k<=k`. This elementary dimension bound is sufficient; no Catalan asymptotics are needed. Choose

\[
q_k=(k+1)^{-3},\qquad k\ge2.
\tag{A20.14}
\]

For arbitrary local mean `rho_k` and any exact external local optimizer `alpha_k`, the corresponding beta has

\[
\boxed{\begin{aligned}
\delta_k(\beta_k)&\le e_k,\\
D_{\max}(\rho_k\Vert\beta_k)&\le3\log(k+1),\\
\sum_hp_hD(\eta_{k,h}\Vert\beta_k)
&\le\chi_{A,k}+3\log(k+1),
\end{aligned}}
\tag{A20.15}
\]

where the explicit uniform bound is

\[
e_k=\frac4{(k+1)^2}
+\frac{9\log(k+1)+3\log e}{(k+1)^3}.
\tag{A20.16}
\]

Indeed, `q_k delta(rho_k)<=4k/(k+1)^3<=4/(k+1)^2`, and

\[
h_2(q)\le q\log(1/q)+q\log e
\tag{A20.17}
\]

follows from `-(1-q)ln(1-q)<=q`. Combining (A20.4) with (A20.17) gives (A20.16).

For every integer `n>=2`,

\[
\boxed{\sum_{k=n}^{\infty}e_k
\le\frac4n+
\frac{\frac92\log n+\frac{15}4\log e}{n^2}.}
\tag{A20.18}
\]

The same bound certainly controls the smaller sum over even pair-deletion lengths. To verify it, the two summands of (A20.16), as functions of `k+1>=3`, are decreasing. Bound each series by an integral from `n` to infinity and use

\[
\int_n^\infty\frac{dx}{x^2}=\frac1n,\qquad
\int_n^\infty\frac{\log_2x}{x^3}\,dx
=\frac{\log_2n}{2n^2}+\frac1{4n^2\ln2},\qquad
\int_n^\infty\frac{dx}{x^3}=\frac1{2n^2}.
\]

The logarithmic constant is `9/(4ln2)+3/(2ln2)=15/(4ln2)`, as stated.

If one needs a prescribed pointwise score deficit `epsilon in(0,1]`, a simpler explicit alternative is available. Put `M=4log dim A` and choose

\[
q=\left(\frac{\epsilon}{M+6}\right)^2.
\tag{A20.19}
\]

Using `h_2(q)<=2sqrt(q(1-q))<=2sqrt q`,

\[
qM+3h_2(q)
\le\frac{M\epsilon^2}{(M+6)^2}
+\frac{6\epsilon}{M+6}\le\epsilon,
\]

because `M+6(M+6)<= (M+6)^2`. The corresponding domination constant is

\[
D_{\max}(\rho\Vert\beta_q)
\le2\log\frac{M+6}{\epsilon}.
\tag{A20.20}
\]

Formula (A20.14) is preferable when all length reductions are concatenated: its scalar score cost is already summable. Formula (A20.19) states the pointwise tradeoff directly.

For actual stopped Bayesian ensembles, the previously proved `chi_A<=g_k` (one block) or `<=2g_k` (two blocks) can now be inserted into (A20.15). For a physical shortened ensemble, apply the theorem to its legitimate average on `A_(k-2)`; no Bayes averaging identity on the old input is then assumed.

## A20.4. What this does not permit

1. The logarithmic divergence costs (A20.11), (A20.15) are not summable if one charges them independently at every physical deletion. Only the *nearoptimal-center approximation cost* (A20.16) has been made summable. The actual center-change credit must still cancel, telescope, or be coupled to local deficits.

2. A nearoptimal beta need not satisfy the exact optimizer-support stationarity identity. For any positive-on-its-support beta and supported rho, exact entropy expansion gives

\[
\delta_N(\rho)=\delta_N(\beta)-F_\beta(\rho)
-\operatorname{Tr}[(\rho-\beta)H_\beta],
\tag{A20.21}
\]

where

\[
H_\beta=\log\beta+2(N^c)^\dagger\log N^c\beta
-2N^\dagger\log N\beta
\tag{A20.22}
\]

is restricted to the declared positive input and output supports. The final first-variation term vanishes at an exact optimizer only on its optimizing support. Small `delta(beta)` and finite `Dmax(rho||beta)` do not justify deleting it. Audit branch D supplies an actual fixed-noise family where it is extensive despite the summable beta deficit.

3. BKM order is one-sided. Since `rho<=beta/q`, monotonicity of inverse BKM weights gives `g_beta(X)<=q^{-1}g_rho(X)` for supported X. This polynomial comparison does not give the reverse bound needed to transplant an exact alpha-centered Hessian inequality. Complete positivity of maps is not the same as positive semidefinite order of their Hilbert-Schmidt quadratic forms; see Belzig et al., Section4.2.

4. Adding quantum memory preserves support but not a small information budget. For arbitrary joint `rho_QA`,

\[
D(\rho_{QA}\Vert\rho_Q\otimes\beta)
=I(Q:A)_\rho+D(\rho_A\Vert\beta).
\tag{A20.23}
\]

The second term is logarithmic after buffering; the first can remain extensive. Its receiver/bath analogue is exactly the missing quantum conditional comparison, not eliminated by the center choice.

## A20.5. Exact scope of progress

The external local comparator can be made simultaneously (i) legal, (ii) arbitrarily score-accurate with a summable per-length schedule, and (iii) large enough to contain the full actual marginal and every preserving branch, at logarithmic averaged divergence cost. This removes support infinities as an independent obstruction and avoids rare-probability division in the averaged center bookkeeping.

The remaining burden is quantitative first variation / conditional quantum-memory transport and its signed cumulative compensation. The theorem does not prove `G_n<=o(n)` with an effective modulus, the recurrence in TARGET.md, or any new numerical capacity interval.

## A20.6. Two common-mean ensembles: the drift cancels exactly

The single-test warning in A20.4 has a precise boundary. It must not be used to dismiss comparisons of two ensembles with the *same actual mean*.

**Theorem A20.2.** Let `N_i:A_i->B_i` have entire complements `E_i`. Let `E^W={p_w,rho_w}` and `E^J={q_j,sigma_j}` be two finite or countable ensembles on `A_1 tensor A_2`, both with average `mu`. Choose exact lawful local optimizers `alpha_i`, set

\[
\beta_i=(1-r_i)\alpha_i+r_i\mu_i,\quad 0<r_i<1,\qquad
\beta_{12}=\beta_1\otimes\beta_2.
\tag{A20.24}
\]

The means and every branch are supported on `supp beta_12`; all corresponding full-input, full-Bob and full-environment relative entropies are finite. With `F` as in A20.9 for the relevant product or local channel,

\[
\boxed{\mathbb E_Wt_{12}-\mathbb E_Jt_{12}
=\mathbb E_WF_{\beta_{12}}-\mathbb E_JF_{\beta_{12}}.}
\tag{A20.25}
\]

There is no optimizing-center gradient term in (A20.25), and no requirement that beta_12 be a joint optimizer. The same equality holds separately on each local marginal, with center beta_i. Each beta_i has the score accuracy from A20.4, or the summable accuracy A20.16 when the schedule is used.

**Proof.** A positive bipartite state is supported on the tensor product of its marginal supports; this follows by testing its nonnegative diagonal quadratic form on a marginal kernel and using positivity to eliminate the off-diagonal blocks. Thus `supp mu subset supp mu_1 tensor supp mu_2 subset supp beta_12`. Every positive-weight branch is dominated by its mean divided by its branch probability. Applying channels preserves the required support containments. Expanding relative entropy gives for either `H=W,J`

\[
\mathbb E_HF_{\beta_{12}}=F_{\beta_{12}}(\mu)
+\chi_A^H+2\chi_E^H-2\chi_B^H
=F_{\beta_{12}}(\mu)+\mathbb E_Ht_{12}-t_{12}(\mu).
\]

Subtract W and J. This proves the equality directly; equivalently the first-variation terms in A20.21 cancel because both ensembles have average mu. QED.

The explicit residual is best retained rather than absorbed into a center-change error. Define

\[
\Xi(\omega)=I(A_1:A_2)_\omega
+2I(E_1:E_2)_{(N_1^c\otimes N_2^c)\omega}
-2I(B_1:B_2)_{(N_1\otimes N_2)\omega}.
\tag{A20.26}
\]

The product-reference relative-entropy chain identities give for every supported branch

\[
F_{\beta_{12}}(\omega)
=F_{\beta_1}(\omega_1)+F_{\beta_2}(\omega_2)+\Xi(\omega).
\tag{A20.27}
\]

Consequently

\[
\boxed{\begin{aligned}
\mathbb E_Wt_{12}-\mathbb E_Jt_{12}
&=\sum_{i=1}^2(\mathbb E_Wt_i-\mathbb E_Jt_i)\\
&\quad+\mathbb E_W\Xi-\mathbb E_J\Xi.
\end{aligned}}
\tag{A20.28}
\]

For `X=A,B,E`, put

\[
\Omega_X^H=I(X_1:X_2)_{\mu_X}
-\mathbb E_HI(X_1:X_2)
=\chi_{X_1}^H+\chi_{X_2}^H-\chi_{X_1X_2}^H.
\]

Then the last line of A20.28 is exactly

\[
\boxed{\mathbb E_W\Xi-\mathbb E_J\Xi
=(\Omega_A^J-\Omega_A^W)
+2(\Omega_E^J-\Omega_E^W)
-2(\Omega_B^J-\Omega_B^W).}
\tag{A20.29}
\]

Each `Omega` is signed. This is the same quantum correlation balance isolated in R19; buffering removes support infinities and does not prove an ordering of this signed expression.

For the actual physical pair SWAP on block1, the W ensemble `{tau,U tau U}` and projector J ensemble have the common mean `mu=(tau+U tau U)/2`. Actual IID-noise permutation covariance makes each W branch score equal to the original one, both globally and locally. Writing `Lambda_i=t_i(tau_i)-E_Jt_i` and `Lambda_12=t_12(tau)-E_Jt_12`, equation A20.28 becomes

\[
\Lambda_{12}-\Lambda_1-\Lambda_2
=\mathbb E_W\Xi-\mathbb E_J\Xi.
\tag{A20.30}
\]

The untouched block2 has constant W marginal but not generally constant J marginal; its `Lambda_2` must not be dropped. No simultaneous classical W,J state is asserted. Each ensemble is a separate compatible extension of mu.

Thus two distinct issues are now separated rigorously. The actual extensive-drift counterexample applies to replacing a nearoptimal center by an exact stationary center in a *single test*. For two genuine common-mean ensembles, drift cancels exactly, but the entire signed conditional quantum correlation response remains. A new physical inequality controlling A20.29, together with lawful local reoptimization, is still required for the gain tail.


\clearpage

# R20.1 Positive conditional response kernels and lawful joint/local comparison

All entropies use base 2; \(\ln\) denotes the natural logarithm. These results concern actual finite-dimensional states/channels. The integral identity imported below is Frenkel's Theorem 6 (arXiv:2208.12194v4, Quantum 7, 1102, 2023). The application, compact moment kernel and joint/local comparison are derived here and independently checked by branches B and D. No literature priority is claimed.

## 1. A fixed-condition response is one positive Cauchy transform

Let \(\rho_{VCQ}\) be any finite-dimensional density matrix, \(d=\dim Q\ge2\), and let

\[
\sigma=\frac{I_Q}{d}\otimes\rho_{VC},\qquad
\Delta=\rho-\sigma,\qquad
\rho_\lambda=\sigma+\lambda\Delta.
\tag{R20.1}
\]

All other operations and the quantum systems \(V,C\) stay fixed while \(\lambda\) varies. The physical depolarizing interval is \(-1/(d^2-1)\le\lambda\le1\). Define \(F(\lambda)=I(V:Q\mid C)_{\rho_\lambda}\). There exists a finite positive Borel measure \(\nu\) on \([-(d^2-1),1]\), independent of \(\lambda\), such that

\[
\boxed{F(\lambda)=\lambda^2\int_{-(d^2-1)}^1
\frac{d\nu(x)}{1-\lambda x}.}
\tag{R20.2}
\]

The formula holds throughout the open physical interval, including the continuous value at \(0\); endpoints are obtained by entropy continuity and one-sided limits. If monotone convergence is used, split the positive and negative parts of the support first; the opposite part has a bounded denominator and uses dominated convergence.

**Proof.** A \(d^2\)-element unitary error basis on \(Q\) has twirl \(\sigma\). The identity summand proves \(\rho\preceq d^2\sigma\); thus every state is supported on \(\operatorname{supp}\sigma=Q\otimes\operatorname{supp}\rho_{VC}\). Work on this support. With \(T=\operatorname{Tr}_V\),

\[
\begin{aligned}
D(\rho_\lambda\|\sigma)
&=-S(VCQ)_{\rho_\lambda}+\log_2 d+S(VC)_\rho,\\
D(T\rho_\lambda\|T\sigma)
&=-S(CQ)_{\rho_\lambda}+\log_2 d+S(C)_\rho.
\end{aligned}
\]

Consequently \(F(\lambda)=D(\rho_\lambda\Vert\sigma)-D(T\rho_\lambda\Vert T\sigma)\). For any Hermitian \(Y\), trace preservation and positivity imply \(\operatorname{Tr}(TY)_-\le\operatorname{Tr}Y_-\). Put

\[
h(u)=\operatorname{Tr}(\sigma+u\Delta)_-
-\operatorname{Tr}T(\sigma+u\Delta)_-\ge0.
\tag{R20.3}
\]

The pencil is positive for \(-1/(d^2-1)\le u\le1\): for nonnegative \(u\) this is convexity, while \(u=-r\) gives \((1+r)\sigma-r\rho\succeq(1-r(d^2-1))\sigma\). Hence \(h\) vanishes on that entire interval. Frenkel's relative-entropy formula, subtracted before integration and changed to bits, gives

\[
F(\lambda)=\frac1{\ln2}\int_{\mathbb R}
\frac{h((1-t)\lambda)}{|t|(t-1)^2}\,dt
=\frac{\lambda^2}{\ln2}\int_{\mathbb R}
\frac{h(u)}{|u|^3(1-\lambda/u)}\,du.
\tag{R20.4}
\]

For negative \(\lambda\), the absolute Jacobian gives the same expression. On the support of \(h\), \(1-\lambda/u>0\). Push forward \(h(u)du/(\ln2\,|u|^3)\) under \(x=1/u\). Its support is contained in \([-(d^2-1),1]\). The measure is finite because \(h(u)=O(1+|u|)\), and its support in \(u\) stays away from \(0\). This proves (R20.2). All states and images are strictly positive on their common supports for interior \(\lambda\), so the subtracted relative entropies are finite; endpoints follow from continuity. QED.

## 2. Finite-noise compatibility, moments and an exact dimension-free mass

Write \(J(\lambda)=F(\lambda)/\lambda^2\), extended continuously at \(0\), and \(H(\lambda)=\lambda J(\lambda)\). Differentiation under the finite positive measure is justified on compact interior intervals. For any finite set \(\lambda_1,\ldots,\lambda_m\) in that interval, the Loewner matrix

\[
\boxed{L_{ij}=\begin{cases}
\dfrac{H(\lambda_i)-H(\lambda_j)}{\lambda_i-\lambda_j},&i\ne j,\\
H'(\lambda_i),&i=j
\end{cases}\succeq0}
\tag{R20.5}
\]

is a Gram matrix, because

\[
L_{ij}=\int\frac{d\nu(x)}{(1-\lambda_i x)(1-\lambda_j x)}.
\tag{R20.6}
\]

Equivalently \(H\) is operator monotone on the open interval, by the Loewner characterization; the explicit positive-kernel statement itself is all that is needed here. At \(0\), \(m_k=J^{(k)}(0)/k!=\int x^k\,d\nu\). Thus all finite Hankel matrices \((m_{i+j})\) and the support-localizing matrices

\[
\bigl(m_{i+j+1}+(d^2-1)m_{i+j}\bigr)_{i,j},\qquad
\bigl(m_{i+j}-m_{i+j+1}\bigr)_{i,j}
\tag{R20.7}
\]

are positive semidefinite. The same holds around any interior \(\lambda\) with the tilted variable \(x/(1-\lambda x)\) and positive measure \(d\nu/(1-\lambda x)\).

In particular

\[
J J''\ge2(J')^2,\qquad
\boxed{(1/J)''\le0\quad\text{where }J>0.}
\tag{R20.8}
\]

To prove it, use Cauchy-Schwarz on \(1/\sqrt{1-\lambda x}\) and \(x/(1-\lambda x)^{3/2}\), giving \(J(J''/2)\ge(J')^2\). If \(F\) is nonzero, the positive measure shows it is strictly positive for every nonzero interior \(\lambda\). This claim requires the conditioning system \(C\) to stay fixed.

The total mass is also controlled without any reference-memory dimension:

\[
\boxed{\nu(\mathbb R)=\frac{F''(0)}2\le\frac{d^2-1}{2\ln2}.}
\tag{R20.9}
\]

Indeed define the natural-unit BKM quadratic form

\[
g_\sigma(X)=\operatorname{Tr}X\int_0^\infty
(\sigma+sI)^{-1}X(\sigma+sI)^{-1}\,ds.
\]

Taylor differentiation and data processing give
\(\nu(\mathbb R)=[g_\sigma(\Delta)-g_{T\sigma}(T\Delta)]/(2\ln2)\ge0\).
In an eigenbasis of \(\sigma\), the divided-difference coefficient is at most \((1/a+1/b)/2\), by convexity of \(z\mapsto1/z\), so

\[
g_\sigma(\Delta)\le\operatorname{Tr}\Delta\sigma^{-1}\Delta
=\operatorname{Tr}\rho\sigma^{-1}\rho-1\le d^2-1.
\]

For the last inequality, \(A=\sigma^{-1/2}\rho\sigma^{-1/2}\preceq d^2I\) implies \(\operatorname{Tr}\sigma A^2\le d^2\operatorname{Tr}\sigma A=d^2\). This proves (R20.9). A maximally entangled \(VQ\) input with trivial \(C\) attains equality.

For a Bell input and \(d=2\), the measure is explicit:

\[
\frac{d\nu}{dx}=\begin{cases}
(x+3)/(4\ln2),&-3\le x\le0,\\
3(1-x)/(4\ln2),&0\le x\le1.
\end{cases}
\tag{R20.10}
\]

It gives \(m_0=3/(2\ln2),\ m_1=-1/\ln2,\ m_2=7/(4\ln2)\), consistent with
\[
F(\lambda)=2-S\!\left(\frac{1+3\lambda}4,\frac{1-\lambda}4,
\frac{1-\lambda}4,\frac{1-\lambda}4\right).
\]
The exact verifier checks moment/localizer matrices by rational LDL and compares the integral with this entropy formula diagnostically.

## 3. A positive measure ORDER for the actual joint versus marginal input

Take an arbitrary legal full-singlet joint input \(\tau_{A_1A_2}\) and its full purifier \(R\). Let \(Q\) be one actual physical qubit in block 1. All noise except on \(Q\) stays fixed; \(C_1\) denotes the other Bob outputs of block 1. Apply the actual block 2 isometry \(A_2\to B_2E_2\), keeping the whole environment \(E_2\). For the input marginals and the joint input define

\[
F_L(\lambda)=I(RA_2:Q_\lambda\mid C_1),\qquad
F_J(\lambda)=I(R:Q_\lambda\mid C_1B_2).
\tag{R20.11}
\]

All systems in these expressions belong to the same legitimate dilation, with \(A_2\) identified isometrically as \(B_2E_2\) where appropriate. Chain rule gives

\[
\boxed{F_L-F_J
=I(B_2:Q_\lambda\mid C_1)
+I(E_2:Q_\lambda\mid RC_1B_2)\ge0.}
\tag{R20.12}
\]

Each term on the right is a fixed-conditioning response of the form proved in Section 1. In fact their pencil defects telescope POINTWISE before integration. For the common pencil \(Y(u)=\sigma+u\Delta\) on \(RQC_1B_2E_2\), write
\[
N_S(u)=\operatorname{Tr}\left[
  \bigl(\operatorname{Tr}_{\bar S}Y(u)\bigr)_-
\right].
\]
Then

\[
\begin{aligned}
h_L&=N_{RQC_1B_2E_2}-N_{QC_1},\\
h_J&=N_{RQC_1B_2}-N_{QC_1B_2},\\
h_{B_2}&=N_{QC_1B_2}-N_{QC_1},\\
h_{E_2}&=N_{RQC_1B_2E_2}-N_{RQC_1B_2}.
\end{aligned}
\]

Thus \(h_L=h_J+h_{B_2}+h_{E_2}\) with every summand nonnegative. The common pushforward proves the positive Borel measure identity

\[
\boxed{\nu_L=\nu_J+\nu_{B_2}+\nu_{E_2},\qquad\nu_L-\nu_J\ge0.}
\tag{R20.13}
\]

Equivalently, uniqueness follows because equality of the analytic transforms gives all moments around \(0\), and polynomials are dense among continuous functions on the compact support. Thus positivity is a common-noise, multi-point constraint, stronger than the separate inequality \(F_J(\lambda)\le F_L(\lambda)\).

For the fixed-input correlation contribution
\[
\Xi(\lambda)=t_{\mathrm{joint}}(\tau;\lambda)
-t_{\mathrm{local}}(\tau_1;\lambda)-t_{\mathrm{local}}(\tau_2),
\]
entropy chain rule gives

\[
\boxed{\Xi(\lambda)-\Xi(0)
=-2\lambda^2\int\frac{d(\nu_L-\nu_J)(x)}{1-\lambda x}.}
\tag{R20.14}
\]

This proves actual joint/marginal response compatibility while retaining full quantum memory and true noise. It works for complete singlet inputs but does not rely on replacing the singlet by a low-order marginal.

## 4. Exact position of the remaining gap

Let \(\delta_i(\lambda)=a_i(\lambda)-t_{\mathrm{local}}(\tau_i;\lambda)\), allowing different physical-site noise parameters in the two blocks for bookkeeping. Then the fixed-input net gain is

\[
g_\tau(\lambda)=\Xi(\lambda)-\delta_1(\lambda)-\delta_2.
\tag{R20.15}
\]

Section 3 compares the joint input with its OWN marginal. The external optimizer defining \(a_i(\lambda)\) may have another response measure and another support. There is no positive-measure ordering between that optimizer and \(\nu_J\) in this proof. Optimizer changes as \(\lambda\) varies also cannot be replaced by differentiation of a fixed state without proof.

Consequently (R20.13) is a new-in-round local compatibility theorem, not an effective \(G\)-tail bound. It does not permit replacing all conditioning systems by their noisy versions at once. B and D supply explicit actual-noise examples showing why that step fails, including full-singlet inputs with a full reference. To close the tight target one must control the difference between marginal-response credit and LAWFULLY REOPTIMIZED external local credit, with a summable scale budget.

The Stieltjes constraints can be used as necessary constraints in future variational/semidefinite relaxations, but feasibility for an abstract positive measure does not guarantee realization by one actual code. No optimized relaxation value or capacity improvement is claimed.


\clearpage

# B20: a common positive noise-response measure, and the cost of changing quantum conditioning

Date: 2026-10-22. All information quantities are in bits, and `ln` denotes the natural logarithm. The physical depolarizing parameter in the project is the TOTAL nonidentity Pauli probability, not the replacement probability. No single numerical value of that parameter is used as a proof criterion.

This branch proves a finite-dimensional structural theorem for a local depolarizing channel with arbitrary quantum side information. Its two-point comparison was already implied by the differential inequality in Round15; the common positive measure, its moment/Loewner constraints, and the explicit moving-conditioning obstruction are the stronger structures developed in Round20. The root independently derived the compact measure and Loewner version, and D independently checked the exact moving-conditioning witness. No claim of literature priority is made. These statements do not prove an effective tail for the actual optimized `G_n`.

## B20.1. A conditional mutual information is a DPI defect

Let `V,C,Q` be arbitrary finite quantum systems, with `dim Q=d>=2` and an arbitrary state `rho=rho_VCQ`. There is no bound on the dimensions of `V` and `C`; neither is assumed classical. Define the actual replacer on `Q`, its complementing conditional expectation, and the attenuated state by

\[
T_Q(X)=\frac{I_Q}{d}\otimes\operatorname{Tr}_QX,\qquad
\sigma=T_Q\rho=\rho_{VC}\otimes I_Q/d,\qquad
\Delta=\rho-\sigma,
\]
\[
\rho_\lambda=\sigma+\lambda\Delta,
\qquad 0\le\lambda\le1,
\qquad F(\lambda)=I(V:Q\mid C)_{\rho_\lambda}.
\tag{B20.1}
\]

The channels in (B20.1) act only on `Q`. In particular the conditioning marginal `rho_VC` remains fixed as `lambda` changes. Let `M=Tr_V`. Direct entropy expansion gives

\[
\begin{aligned}
D(\rho_\lambda\Vert\sigma)
&=\log_2d-S(Q\mid VC)_{\rho_\lambda},\\
D(M\rho_\lambda\Vert M\sigma)
&=\log_2d-S(Q\mid C)_{\rho_\lambda},\\
F(\lambda)
&=D(\rho_\lambda\Vert\sigma)
-D(M\rho_\lambda\Vert M\sigma).
\end{aligned}
\tag{B20.2}
\]

Thus `F` is a difference of two relative entropies, but it is a single nonnegative data-processing defect for the channel `M`. One must not infer inequalities for this difference by subtracting separately ordered BKM metrics.

All supports below can be restricted to `supp(rho_VC) tensor Q`. The following complete order inequality holds:

\[
0\preceq\rho\preceq d\,\rho_{VC}\otimes I_Q=d^2\sigma.
\tag{B20.3}
\]

Here is a short proof which keeps arbitrary quantum `VC`. Pinch `rho` in any orthonormal basis of `Q`. The pinching inequality gives `rho <= d sum_i rho_ii tensor |i><i|`. Each positive diagonal block `rho_ii` is at most `sum_j rho_jj=rho_VC`, yielding (B20.3). Equivalently this is the familiar complete index `d^2` of a `d`-dimensional replacer. For every `lambda<1`, `rho_lambda >=(1-lambda)sigma`, so every displayed relative entropy is finite on the declared support.

## B20.2. A compact positive measure common to all local noise levels

We use Frenkel's relative-entropy integral formula (Quantum 7, 1102 (2023), arXiv:2208.12194v4, Theorem 6). For normalized states `a,b`, in natural units,

\[
D(a\Vert b)=\int_{\mathbb R}
\frac{\operatorname{Tr}[(1-t)a+tb]_-}{|t|(t-1)^2}\,dt.
\tag{B20.4}
\]

For a Hermitian `X`, `Tr X_-=(||X||_1-Tr X)/2`. A positive trace-preserving map contracts the trace norm of Hermitian matrices; hence

\[
h(u):=\operatorname{Tr}(\sigma+u\Delta)_-
-\operatorname{Tr}(M\sigma+uM\Delta)_-\ge0.
\tag{B20.5}
\]

Put `b=d^2`. The matrix in the first negative part is positive whenever

\[
-\frac1{b-1}\le u\le1.
\tag{B20.6}
\]

For `0<=u<=1` this is convexity. For negative `u`, use
`sigma+u(rho-sigma)=(1+|u|)sigma-|u|rho >=[1-(b-1)|u|]sigma`.
Therefore `h(u)=0` on the whole interval (B20.6).

Applying (B20.4) to the two terms in (B20.2), converting to bits, and making the change of variables `u=(1-t)lambda` gives

\[
\frac{F(\lambda)}{\lambda^2}
=\frac1{\ln2}\int_{\mathbb R}
\frac{h(u)}{|\lambda-u|u^2}\,du.
\tag{B20.7}
\]

The two relative-entropy integrals are finite, and their integrand difference is nonnegative, so subtraction and the variable change are justified without cancellation of divergent signed terms. On the support of `h`, either `u>1` or `u<-1/(b-1)`; for `0<lambda<1`,

\[
|\lambda-u|=|u|\left(1-\frac\lambda u\right).
\]

Let `nu` be the pushforward of the positive measure

\[
\frac{h(u)}{\ln2\,|u|^3}\,du
\quad\text{under}\quad x=1/u.
\tag{B20.8}
\]

It is finite. Indeed `Tr Delta=0`, `||Delta||_1<=2`, and adding a positive matrix cannot increase its negative trace; therefore
`h(u)<=Tr(sigma+uDelta)_-<=|u| Tr Delta_{+/-}<=|u|` on each half-line, and the resulting `|u|^{-2}` tails are integrable. Its support lies in `[-(b-1),1]`. We have proved:

**Theorem B20.1 (common positive response measure).** For every finite state in (B20.1), there is a finite nonnegative measure `nu`, depending on the actual state and its fixed quantum conditioning system, such that

\[
\boxed{
F(\lambda)=\lambda^2\int_{[-(d^2-1),1]}
\frac{d\nu(x)}{1-\lambda x},\qquad 0<\lambda<1.
}
\tag{B20.9}
\]

The same measure works at every `lambda`. The expression extends analytically to `-1/(d^2-1)<lambda<1`. In particular, it is not a collection of independently chosen pointwise entropy bounds. The interval is the completely positive attenuation range for a `d`-dimensional depolarizing channel, with endpoints interpreted by limits when finite.

This theorem retains all quantum side information. Applied to a physical qubit of the actual `K_(n,p)` output, `C` may contain an exponentially large quantum system, provided that this system is held fixed while that qubit's noise is varied.

## B20.3. Finite buffered comparisons and exact zero structure

Take `0<lambda_1<lambda_0<1`. The ratio of the kernels at the two noise levels is

\[
\left(\frac{\lambda_1}{\lambda_0}\right)^2
\frac{1-\lambda_0x}{1-\lambda_1x}.
\]

The last factor decreases with `x`. Evaluating its extremal values at `x=1` and `x=-(d^2-1)` and integrating the nonnegative common measure proves

\[
\boxed{
\left(\frac{\lambda_1}{\lambda_0}\right)^2
\frac{1-\lambda_0}{1-\lambda_1}F(\lambda_0)
\le F(\lambda_1)
\le
\left(\frac{\lambda_1}{\lambda_0}\right)^2
\frac{1+(d^2-1)\lambda_0}{1+(d^2-1)\lambda_1}F(\lambda_0).
}
\tag{B20.10}
\]

For a physical qubit `d=2`, write

\[
\lambda_i=\eta_{p_i}=1-4p_i/3,
\qquad 0<p_0<p_1<3/4.
\]

The bounds become

\[
\boxed{
\left(\frac{\eta_{p_1}}{\eta_{p_0}}\right)^2
\frac{p_0}{p_1}F(p_0)
\le F(p_1)
\le
\left(\frac{\eta_{p_1}}{\eta_{p_0}}\right)^2
\frac{1-p_0}{1-p_1}F(p_0).
}
\tag{B20.11}
\]

Both constants are independent of the dimensions and ranks of the quantum memories. This is also obtained by integrating Round15's already-proved conditional production bound

\[
\left(1+\frac1{4(1-p)}\right)F
\le-\frac{dF}{ds}
\le\left(1+\frac3{4p}\right)F,
\qquad s=-\ln\eta_p.
\tag{B20.12}
\]

Thus (B20.11) is a finite corollary of existing R15 results, independently rederived here. In contrast, (B20.9) places all noise levels in one common positive-measure family.

For a fixed state and fixed conditioning system, either `nu=0` and `F` is identically zero throughout the interior, or `nu!=0` and `F(lambda)>0` at every interior positive `lambda`. An isolated interior zero is impossible in this fixed-conditioning setting. The lower factor in (B20.11) degenerates as `p_0` tends to zero, consistent with information-fragility examples; no uniform noiseless lower ratio is claimed.

## B20.4. Moment, curvature, and finite-point compatibility

Define `J(lambda)=F(lambda)/lambda^2`, and `m_k=int x^k dnu(x)`. For `|lambda|<1/(d^2-1)` (or the entire analytic domain using local expansions),

\[
J(\lambda)=\sum_{k\ge0}m_k\lambda^k.
\tag{B20.13}
\]

Every finite Hankel and support-localizing matrix is positive semidefinite:

\[
[m_{i+j}]_{i,j=0}^r\succeq0,\qquad
[(d^2-1)m_{i+j}+m_{i+j+1}]_{i,j=0}^r\succeq0,
\]
\[
[m_{i+j}-m_{i+j+1}]_{i,j=0}^r\succeq0.
\tag{B20.14}
\]

These are simply the integrals of `|sum_i c_i x^i|^2`, multiplied respectively by `1`, `x+d^2-1`, and `1-x`. Individual odd moments need not be positive.

For the curvature constraint, differentiate under the finite measure on any compact subinterval of the analytic domain:

\[
J'=\int\frac{x\,d\nu(x)}{(1-\lambda x)^2},\qquad
J''=2\int\frac{x^2\,d\nu(x)}{(1-\lambda x)^3}.
\]

Weighted Cauchy-Schwarz gives

\[
\boxed{J J''\ge2(J')^2.}
\tag{B20.15}
\]

Indeed use the two square-integrable functions `(1-lambda x)^(-1/2)` and `x(1-lambda x)^(-3/2)`. Wherever `F>0`, (B20.15) is equivalent to concavity of

\[
\boxed{\frac{\lambda^2}{F(\lambda)}=\frac1{J(\lambda)}.}
\tag{B20.16}
\]

There is also a genuinely finite multi-point constraint. Put `h_0(lambda)=F(lambda)/lambda`. For arbitrary points `lambda_i` in the analytic interval, define the Loewner matrix by divided differences, with diagonal entries `h_0'(lambda_i)`. Then

\[
L_{ij}=\int
\frac{d\nu(x)}{(1-\lambda_ix)(1-\lambda_jx)}\succeq0.
\tag{B20.17}
\]

This is a Gram matrix in `L^2(nu)`. Thus `h_0` is operator monotone on `(-1/(d^2-1),1)`. This common-measure compatibility, rather than separate values of a scalar error count, is the structural consequence of keeping the quantum conditional information intact.

## B20.5. A sharp uniform bound on the quadratic coefficient

The measure mass is the high-noise quadratic coefficient:

\[
m_0=\lim_{\lambda\to0}\frac{F(\lambda)}{\lambda^2}
=\frac{g_\sigma(\Delta)-g_{M\sigma}(M\Delta)}{2\ln2},
\tag{B20.18}
\]

where the BKM metric `g` is in natural units. Monotonicity makes the numerator nonnegative. To bound it above, work in an eigenbasis of `sigma`; the scalar inequality

\[
\frac{\ln a-\ln b}{a-b}
=\int_0^1\frac{dt}{(1-t)a+tb}
\le\frac12\left(\frac1a+\frac1b\right)
\]

gives `g_sigma(Delta)<=Tr Delta sigma^{-1}Delta` for Hermitian `Delta`. Because `rho<=d^2 sigma`,

\[
\operatorname{Tr}\Delta\sigma^{-1}\Delta
=\operatorname{Tr}\rho\sigma^{-1}\rho-1
\le d^2-1.
\]

The last inequality follows by sandwiching `sigma^{-1/2}rho sigma^{-1/2}<=d^2I` with `rho^{1/2}`. Consequently

\[
\boxed{0\le m_0\le\frac{d^2-1}{2\ln2}.}
\tag{B20.19}
\]

The bound is tight: take `C` trivial and `rho_VQ` a maximally entangled state of Schmidt rank `d`. Then `sigma=I/d^2`, `MDelta=0`, and `g_sigma(Delta)=d^2-1`.

The support of the measure also gives the explicit uniform estimate

\[
\boxed{
\frac{m_0\lambda^2}{1+(d^2-1)\lambda}
\le F(\lambda)
\le\frac{m_0\lambda^2}{1-\lambda}
\le\frac{(d^2-1)\lambda^2}{2\ln2(1-\lambda)}.
}
\tag{B20.20}
\]

This is a local response estimate with arbitrary quantum memory, not a bound on the whole channel's optimized gain. Along simultaneous noise on all sites the state and the conditioning system that determine `nu` themselves change.

## B20.6. Why simultaneous noise cannot use the same measure: a full-rank exact witness

The following counterexample uses the actual physical qubit depolarizing map, but its input is a classical full-rank two-qubit state with a classical auxiliary reference. It is NOT a complete-singlet input, and it is NOT asserted to be near an optimizer. Its role is to exclude a general tensorization shortcut from (B20.11).

Fix any `q in (0,1/4)` and let `L=eta_q=1-4q/3`. Let `X` be an untouched classical reference and `Z,Y` the computational-basis variables of two actual physical input qubits, with values `+/-1`. Define

\[
P(x,z,y)=\frac18\left[
1+\frac L8xz+\frac18yz+\frac{L^3}{64}xy
\right].
\tag{B20.21}
\]

Every probability is strictly positive because the bracket is at least
`1-L/8-1/8-L^3/64 >=47/64`. The distribution is normalized since every displayed nonconstant Walsh character has zero uniform mean. It therefore defines an actual full-rank diagonal state; there are no singular-support or rare-branch limits.

Apply the same actual `N_p` to `Z,Y`, leaving `X` untouched. A computational-basis bit is attenuated by `eta_p`, and a two-bit Walsh character by `eta_p^2`. Thus the output is

\[
P_p(x,z,y)=\frac18[1+A xz+B yz+Cxy],
\]
\[
A=\frac{L\eta_p}{8},\qquad
B=\frac{\eta_p^2}{8},\qquad
C=\frac{L^3\eta_p}{64}.
\tag{B20.22}
\]

The conditional means at fixed `Z=z` are `E[X|z]=Az`, `E[Y|z]=Bz`, `E[XY|z]=C`. Since all probabilities are positive, conditional independence is equivalent to

\[
C=AB.
\]

It holds exactly when `p=q` in the target interval. More explicitly,

\[
C-AB=\frac{L\eta_p(L^2-\eta_p^2)}{64}.
\tag{B20.23}
\]

The conditional joint distribution differs from its product of marginals by `(C-AB)xy/4`, whose `l1` norm is `|C-AB|`. Pinsker's inequality in bits gives

\[
\boxed{
I(X:Y_p\mid Z_p)\ge
\frac{L^2\eta_p^2(L^2-\eta_p^2)^2}{8192\ln2}>0
\quad(p\ne q),
}
\tag{B20.24}
\]

whereas `I(X:Y_q|Z_q)=0` exactly. By choosing two noise levels on either side of, or with one endpoint at, `q`, this rules out any all-input positive multiplicative lower comparison or finite multiplicative upper comparison under SIMULTANEOUS noise on the conditioned and conditioning systems, even on a compact interval bounded away from zero.

There is no contradiction with (B20.9): in (B20.21)-(B20.24), the conditioning system `Z_p` changes with `p`. No common measure is asserted across such experiments. D independently verified the probability coefficients, the interior zero, the `47/64` positivity bracket and the Pinsker constant.

## B20.7. The correct additive repair keeps the true fresh bath

The failure just shown has a precise information-flow remainder. Start with any state of `VQC`. First add a local depolarizing increment to `Q`, giving `Q'` while retaining `C`. Next apply any physical channel `C->C'` with a genuine Stinespring environment `F_C`. Define

\[
F_{\rm mid}=I(V:Q'\mid C),\qquad
F_{\rm new}=I(V:Q'\mid C').
\]

Isometric invariance gives `F_mid=I(V:Q'|C'F_C)`. Expanding `I(V:Q'F_C|C')` in two orders proves the exact signed identity

\[
\boxed{
F_{\rm new}-F_{\rm mid}
=I(V:F_C\mid C')-I(V:F_C\mid Q'C').
}
\tag{B20.25}
\]

Both terms on the right are genuine conditional mutual informations in the SAME actual extension. Dropping one sign is not an equality. In particular, combining the fixed-conditioning comparison `c_- F_old <= F_mid <= c_+ F_old` with (B20.25) yields

\[
c_-F_{\rm old}-I(V:F_C\mid Q'C')
\le F_{\rm new}
\le c_+F_{\rm old}+I(V:F_C\mid C').
\tag{B20.26}
\]

If `C` consists of `m` physical qubits and the channel on it is the actual depolarizing increment taking `p_0` to `p_1`, its TOTAL Pauli probability is

\[
u=\frac{p_1-p_0}{\eta_{p_0}},\qquad
\eta_u\eta_{p_0}=\eta_{p_1}.
\tag{B20.27}
\]

Dephasing its canonical fresh Pauli bath gives the fixed product error distribution, so

\[
S(F_C)\le m h_4(u),\qquad
h_4(u)=h_2(u)+u\log_23.
\]

Every term on the right of (B20.25) is at most `2S(F_C)`. Therefore

\[
\boxed{|F_{\rm new}-F_{\rm mid}|\le2m h_4(u).}
\tag{B20.28}
\]

The bath-information version (B20.26) is stronger because it can preserve cancellations or conditional budget credits. The scalar estimate (B20.28) alone is too expensive if applied independently to each of `n` conditional responses: with `m~n` and `p_1-p_0~1/n`, it can cost `O(n log n)` after summation. A new argument must count the fresh-bath information with an actual chain rule or optimization deficit, rather than repeatedly charging the same bath to many sites.

### A sharper additive comparison inside a positive-noise interval

C's independently derived actual conditional-modular estimate improves the scalar continuity cost away from the noiseless endpoint. We checked that proof directly. If a physical qubit `D` has actual noise probability `u>0`, then with any untouched quantum memory `W`,

\[
\left|\frac d{du}S(D\mid W)\right|\le\log_2(3/u).
\tag{B20.28a}
\]

Indeed `rho_DW >=(2u/3) I_D tensor rho_W` by the physical replacement component, while pinching gives `rho_DW <=2 I_D tensor rho_W`. Operator monotonicity of the logarithm then places `log_2 rho_DW-I_D tensor log_2 rho_W` between `log_2(2u/3) I` and `I`. Its spectral oscillation is at most `log_2(3/u)`. The physical derivative is a difference of two channel outputs, with half trace norm at most one and zero trace. Entropy differentiation and the Jordan decomposition prove (B20.28a).

For a change in one of the conditioning qubits `D`, use

\[
I(V:Q\mid C_0D)
=I(V:QD\mid C_0)-I(V:D\mid C_0).
\]

Upon differentiating the right side, four conditional entropies of the small system `D` appear; all their conditioning systems are fixed while `D` changes. Hence, if `m` conditioning qubits change noise from `p_0` to `p_1` inside `[r,3/4)`,

\[
\boxed{|F_{\rm new}-F_{\rm mid}|
\le4m|p_1-p_0|\log_2(3/r).}
\tag{B20.28b}
\]

This is uniform in all other quantum dimensions. It improves the scalar bound at positive noise but remains additive, as the interior-zero witness requires. Independent per-site use across `n` conditionals can still multiply it by another `n`; that uncontrolled repeated charge is not removed by improving continuity constants.

### One common conditioning bath is charged only once along a complete chain

The previous warning concerns independently charged local responses. There is an important exact cancellation whenever a whole chain shares ONE state and ONE external conditioning channel. It was proposed by root and independently derived here and checked by D.

**Theorem B20.2 (common-bath chain cancellation).** Let `rho_(V Q_1...Q_m C)` be any state. Keep `V,Q_1,...,Q_m` fixed and apply one channel `C -> C'` with an actual Stinespring environment `F`. All old conditional informations are identified with their isometric versions on `C'F`. Write `Q_<j=Q_1...Q_(j-1)` and define

\[
\Gamma_j=I(V:Q_j\mid Q_{<j}C')-I(V:Q_j\mid Q_{<j}C).
\]

Then the same-dilation chain rule gives, for EVERY `j`,

\[
\Gamma_j=I(V:F\mid C'Q_{<j})-I(V:F\mid C'Q_{\le j}),
\]

and consequently

\[
\boxed{
\sum_{j=1}^m\Gamma_j
=I(V:F\mid C')-I(V:F\mid C'Q^m),
\qquad
\left|\sum_j\Gamma_j\right|\le2S(F).
}
\tag{B20.28c}
\]

**Proof.** Isometric invariance identifies the second term defining `Gamma_j` with `I(V:Q_j|Q_<j C'F)`. Expand `I(V:Q_jF|Q_<j C')` in two orders to obtain the difference of the two bath CMIs. Summing telescopes. Each remaining endpoint CMI is in `[0,2S(F)]`, so their difference has absolute value at most `2S(F)`. QED.

If `C` is an actual block of `k` physical qubits whose noise changes from `p_0` to `p_1`, one may use either

\[
\left|\sum_j\Gamma_j\right|\le2k h_4((p_1-p_0)/\eta_{p_0})
\]

or, inside a positive-noise interval `[r,3/4)`, the sharper bound

\[
\boxed{\left|\sum_j\Gamma_j\right|
\le4k|p_1-p_0|\log_2(3/r).}
\tag{B20.28d}
\]

For the latter, first sum `Gamma_j` into the whole-block CMI difference `I(V:Q^m|C')-I(V:Q^m|C)`, and then apply the four-small-conditional-entropies proof of (B20.28b) to each changed qubit of `C`. The dimension of `Q^m` is irrelevant. There is NO additional factor `m`.

This closes that particular technical accumulation cost. It does not cover independently reoptimized states at different lengths, different histories with incompatible center choices, or a collection in which every `Gamma_j` was defined in a different state. Per-history use is legitimate if each history keeps its own common dilation and all histories are averaged with their true probabilities.

### A buffered reverse comparison for a whole target block

There is a second distinction between a local conditional response and the whole-block CMI. Suppose `Q^m` consists of `m` actual target qubits, while an external quantum `C` stays fixed. All target qubits are changed from `p_0` to `p_1`. Let `c_-` be the lower factor in (B20.11). Then

\[
\boxed{
c_-^m I(V:Q^m_{p_0}\mid C)
\le I(V:Q^m_{p_1}\mid C)
\le I(V:Q^m_{p_0}\mid C).
}
\tag{B20.28e}
\]

**Proof.** Change the `m` target qubits one at a time. At the step for `Q_j`, all other target outputs are held fixed. The chain rule writes the whole CMI as `A+q_j`, where `A=I(V:Q_-j|C)>=0` is unchanged and `q_j=I(V:Q_j|C Q_-j)` obeys (B20.11). Thus `A+q_j_after >=A+c_- q_j_before >=c_-(A+q_j_before)`. Iterate the lower bound. The upper bound is ordinary DPI on the whole target block. Multiplying the STRICT one-site upper factor would be invalid because it would incorrectly contract the unchanged term `A`. QED.

For `p_0,p_1 in[r,p_+]`, with `eta_min=1-4p_+/3>0`,

\[
-\ln c_-\le(p_1-p_0)\left[\frac8{3\eta_{\min}}+\frac1r\right].
\]

Hence a buffer `p_1-p_0=kappa/m` has a block lower factor at least `exp[-kappa(8/(3eta_min)+1/r)]`, independently of `m`. The upper comparison remains `1` rather than a fixed strict contraction. This is a same-input noise-transport result, not a capacity or gain-tail theorem.

### Actual two-block application with compatible hybrid noise levels

Let `R` be the full purifier of any legal `A_n tensor A_n` input, and choose one common physical dilation of the two noise increments. First increase the noise on block1, keeping `B_2(p_0)` fixed. This is the target-block situation (B20.28e). Then increase the noise on block2, holding `B_1(p_1)` fixed. This is the common-conditioning situation (B20.28c). The hybrid states are actual physical output states, and

\[
\boxed{
\begin{aligned}
I(R:B_1(p_1)\mid B_2(p_1))
&\ge c_-^n I(R:B_1(p_0)\mid B_2(p_0))+\Gamma,\\
I(R:B_1(p_1)\mid B_2(p_1))
&\le I(R:B_1(p_0)\mid B_2(p_0))+\Gamma,
\end{aligned}}
\]

\[
\Gamma=I(R:F_2\mid B_2(p_1))
-I(R:F_2\mid B_1(p_1)B_2(p_1)),
\quad |\Gamma|\le4n(p_1-p_0)\log_2(3/p_0).
\tag{B20.28f}
\]

The score/whole-block information can also be transported directly by C's interior modular bound, giving an `O(n delta)` additive cost. At `delta=kappa/n`, the common-conditioning scalar cost in (B20.28f) is `O(1)`, and its rate cost is `O(1/n)`. A compatible dyadic use therefore has an explicit summable technical cost. The physical comparison between JOINT optimizing inputs and EXTERNALLY reoptimized local inputs is not supplied by (B20.28f). In particular, no buffered inequality for `b_n` is deduced merely from this transport theorem.

These chain identities are elementary consequences of the same true-dilation bookkeeping already used in Round16's two-direction response. The newly explicit content here is the once-only bath budget for a common conditional chain, its combination with the complete buffered local comparison, and its precise separation from the still-open external-optimizer comparison. They are not counted as a new fundamental entropy inequality.

## B20.8. A physical monotonicity for the raw correlation advantage

For a fixed legal two-block input and two noise levels `p_0<p_1`, choose actual Stinespring dilations coherently by retaining the old baths `E_1,E_2` and the fresh increment baths `F_1,F_2`. Receiver postprocessing sends `B_i` to `B_i'`; the new whole bath is `E_iF_i`. Define the fixed-input correlation contribution

\[
\Xi_p=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2).
\]

Local DPI for the receiver and monotonicity under enlarging each bath imply (also as a direct corollary of Round16's two-direction identities)

\[
\boxed{
\Xi_{p_1}-\Xi_{p_0}
=2\big[I(B_1:B_2)-I(B_1':B_2')\big]
+2\big[I(E_1F_1:E_2F_2)-I(E_1:E_2)\big]\ge0.
}
\tag{B20.29}
\]

The nonnegative increments have exact CMI decompositions. For example, by the physical isometry `B_i -> B_i' F_i`,

\[
\begin{aligned}
I(B_1:B_2)-I(B_1':B_2')
&=I(F_1:B_2'F_2\mid B_1')+I(B_1':F_2\mid B_2'),\\
I(E_1F_1:E_2F_2)-I(E_1:E_2)
&=I(F_1:E_2\mid E_1)+I(E_1F_1:F_2\mid E_2).
\end{aligned}
\tag{B20.30}
\]

This holds in particular on the complete physical singlet domain with the whole true environment; it is not a statement about a classical error count. Noise increases the RAW cross-block entropy contribution. The optimized net gain remains

\[
G_n(p)=\max_\tau\{\Xi_p(\tau)-\delta_{n,p}(\tau_1)-\delta_{n,p}(\tau_2)\}.
\]

Thus (B20.29) does not make `G_n` monotone: the lawful local deficits and their optimizing centers also change. An effective tail would require a comparison paying those deficits or a common multiscale budget. (B20.29) clarifies why requiring raw cross-block correlations themselves to disappear is not the correct mechanism.

## B20.9. What remains open

The new common-measure constraints rigorously control a local noisy response with an arbitrary FIXED quantum conditioning system. The exact interior-zero witness proves that they cannot be multiplied or subtracted as though all the conditioning systems stayed fixed. The true-bath identity (B20.25) is the lawful repair, but no sublinear scale budget for its signed accumulation relative to independently optimized local inputs has been proved.

In particular, neither the effective actual `G_n` tail nor a new certified capacity interval is established by this branch. The physical target remains a deficit-paid bound for joint versus external-local credit, not another representation of the same unknown maximization.


\clearpage

# C20: noise transport, a buffered tail interface, and a conditional-information obstruction

All logarithms are base 2, except the constant `e`. The physical Pauli parameter is the total nonidentity probability. This branch proves actual all-input parameter-transport estimates and an actual full-singlet bath-synergy theorem. It does **not** prove the missing physical buffered comparison, an effective actual gain tail, or an analytic capacity formula.

## C20.1. Frozen objects and the fixed-reference score

Let
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\tag{C20.1}
\]
For even `n`, let `A_n=M_(n,0)` be the full singlet input space and let `K_(n,p)` be its physical isometric embedding followed by `N_p^tensor n`. For a full purifier `R` of a legal input `tau`,
\[
I_c(\tau,K)=S(B)-S(E)=-S(R\mid B),\qquad
 t_K(\tau)=2I_c(\tau,K)-S(\tau).
\tag{C20.2}
\]
The entire true complement `E` is used in the first expression. The second expression is the exact entropy-duality identity on the full pure `RBE` output. It does not discard or measure the environment.

Write
\[
a_n(p)=\max_{\mathcal S(A_n)}t_{K_{n,p}},\quad
b_n(p)=\max_{\mathcal S(A_n\otimes A_n)}t_{K_{n,p}\otimes K_{n,p}},\quad
G_n(p)=b_n(p)-2a_n(p).
\tag{C20.3}
\]
These are the inherited objects; no identification of `A_n tensor A_n` with `A_(2n)` is made.

## C20.2. Actual noise-parameter transport with no reference-dimension cost

For `0<=x<=1`, define
\[
 g(x)=(1+x)h_2\!\left(\frac{x}{1+x}\right),\qquad
 F_2(x)=2x+g(x),\qquad
 \omega(x)=4F_2(x).
\tag{C20.4}
\]
Set all three functions to zero at `x=0`. Winter's conditional-entropy continuity theorem [C-L1, Lemma 2] says
\[
\frac12\|\rho_{QC}-\sigma_{QC}\|_1\le x
\quad\Longrightarrow\quad
|S(Q\mid C)_\rho-S(Q\mid C)_\sigma|
\le2x\log\dim Q+g(x).
\tag{C20.5}
\]
The conditioning system `C` is arbitrary quantum, with no dimension factor.

**Theorem C20.1.** For every even `n`, every legal input `tau`, and any `p,q in [0,1]`,
\[
\boxed{|t_{K_{n,p}}(\tau)-t_{K_{n,q}}(\tau)|
\le n\omega(|p-q|).}
\tag{C20.6}
\]
Consequently,
\[
\boxed{|a_n(p)-a_n(q)|\le n\omega(|p-q|),\qquad
|b_n(p)-b_n(q)|\le2n\omega(|p-q|).}
\tag{C20.7}
\]
For `0<=p,q<3/4`, monotonicity under receiver degradation additionally gives
\[
\boxed{|G_n(p)-G_n(q)|\le2n\omega(|p-q|).}
\tag{C20.8}
\]
The estimates hold for arbitrary isometrically embedded input subspaces, not only singlets. Their role here is a technical, uniform transport theorem, not a new singlet converse.

**Proof.** First,
\[
\mathcal N_p-\mathcal N_q
=(p-q)\left[\frac13\sum_a\operatorname{Ad}_{\sigma_a}-\operatorname{id}\right]
\]
and the diamond distance of two channels is at most 2, so
\[
\frac12\|\mathcal N_p-\mathcal N_q\|_\diamond\le|p-q|.
\tag{C20.9}
\]
Equality also holds by using half of a maximally entangled input, since the four Pauli Choi states are orthogonal; only the upper bound is needed.

Fix the full purification `|psi_tau>_(R A_n)` once and embed it into the `n` physical input qubits. Interpolate by applying `N_q` on sites `1,...,j` and `N_p` on the other sites. Let `rho^j_(R B^n)` be the corresponding output. Consecutive states have trace distance at most `d=|p-q|`. Because channels are trace preserving, their common marginal on `R B_barj` is exactly the same. Thus
\[
\begin{aligned}
I_c(\rho^j)-I_c(\rho^{j-1})
={}&S(B_j\mid B_{\bar j})_{\rho^j}
-S(B_j\mid B_{\bar j})_{\rho^{j-1}}\\
&-S(B_j\mid RB_{\bar j})_{\rho^j}
+S(B_j\mid RB_{\bar j})_{\rho^{j-1}}.
\end{aligned}
\tag{C20.10}
\]
Each conditional system being scored is only the physical Bob qubit `B_j`. Two applications of (C20.5) give an absolute bound `2 F_2(d)` for this coherent-information increment. Summing `n` increments and multiplying by 2 for the tilted score proves (C20.6); the input entropy has not changed. Maximizing the same pointwise estimate over the same input domains gives (C20.7), using `2n` physical sites for `b_n`.

For the improvement (C20.8), assume `p<=q<3/4`. The Bloch contraction factors satisfy `eta_r=eta_q/eta_p in[0,1]` for a valid depolarizing parameter `r in[0,3/4]`; hence `N_q=N_r circle N_p`. Coherent information is monotone under receiver postprocessing, so both `a_n` and `b_n` are nonincreasing in `p`. Put
\[
 A=a_n(p)-a_n(q)\in[0,n\omega(d)],\qquad
 B=b_n(p)-b_n(q)\in[0,2n\omega(d)].
\]
Then `G_n(p)-G_n(q)=B-2A` lies in `[-2n omega,2n omega]`. QED.

This is the Leung-Smith hybrid argument [C-L2, Theorem 11] with Winter's sharper conditional-entropy modulus, specialized to the actual Pauli parameter and the tilted score. No claim of literature priority is made.

For later use, the elementary bound
\[
 g(x)=(1+x)\log(1+x)-x\log x
\le x\log\frac{2e}{x}\quad(0<x\le1)
\tag{C20.11}
\]
follows from `(1+x)ln(1+x)<=x(1+ln(1+x))` and `1+x<=2`. In particular,
\[
\omega(x)\le4x\left[2+\log\frac{2e}{x}\right].
\tag{C20.12}
\]
There is no inverse smallest eigenvalue, rare-branch division, or `p`-dependent singular constant.

### C20.2a. A stronger linear modulus on every positive-noise interval

The actual depolarizing channel supplies more than generic trace-distance continuity. The following sharpened theorem is the preferred parameter transport in the target compact interval.

**Theorem C20.1a (actual conditional modular bound).** Let \(0<p,q<3/4\), \(d=|p-q|\), and \(r=\min(p,q)\). For every legal full-reference input,
\[
\boxed{|t_{K_{n,p}}(\tau)-t_{K_{n,q}}(\tau)|
\le4nd\log(3/r).}
\tag{C20.6a}
\]
The same maximum argument and monotonicity give
\[
\boxed{\begin{aligned}
|a_n(p)-a_n(q)|&\le4nd\log(3/r),\\
|b_n(p)-b_n(q)|&\le8nd\log(3/r),\\
|G_n(p)-G_n(q)|&\le8nd\log(3/r).
\end{aligned}}
\tag{C20.6b}
\]
The full-reference leakage for a fixed input satisfies
\[
0\le\ell_q(\tau)-\ell_p(\tau)
\le2n(q-p)\log(3/p)\quad(0<p<q<3/4).
\tag{C20.6c}
\]

**Proof.** Consider one physical qubit \(Q\) with any quantum system \(C\) and a fixed input \(\omega_{QC}\). Let \(\rho_{QC}(u)=(\mathcal N_u\otimes\operatorname{id}_C)(\omega)\). The marginal \(\rho_C=\omega_C\) is independent of \(u\). Since
\[
\mathcal N_u=(1-4u/3)\operatorname{id}
+(4u/3)\mathcal R,\qquad
\mathcal R(\omega_{QC})=I_Q/2\otimes\omega_C,
\]
and \(u<3/4\),
\[
\frac{2u}{3}I_Q\otimes\rho_C
\preceq\rho_{QC}(u)
\preceq2I_Q\otimes\rho_C.
\tag{C20.6d}
\]
For the universal upper bound, pinch an arbitrary positive bipartite state in a two-element basis of \(Q\). The pinching inequality gives
\[
\rho\preceq2\sum_i|i\rangle\langle i|\otimes\rho_{ii},
\]
and each positive diagonal block \(\rho_{ii}\) is at most \(\rho_C=\sum_i\rho_{ii}\). This proves the upper bound without any commutativity assumption.

Restrict to \(Q\otimes\operatorname{supp}\rho_C\), on which all states at \(u>0\) are strictly positive. Operator monotonicity of the logarithm gives, on this same support,
\[
\log(2u/3)I
\preceq L_u:=\log\rho_{QC}(u)-I_Q\otimes\log\rho_C
\preceq I.
\tag{C20.6e}
\]
Both bounding operators in (C20.6d) contain the same \(I_Q\otimes\rho_C\); no assertion that it commutes with \(\rho_{QC}\) is made or needed. The spectral oscillation of the Hermitian \(L_u\) is at most \(\log(3/u)\).

The derivative is
\[
\dot\rho=[(\mathcal P-\operatorname{id}_Q)\otimes\operatorname{id}_C](\omega),
\qquad
\mathcal P=\frac13\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\]
It has trace zero and \(\|\dot\rho\|_1/2\le1\), since \(\mathcal P\) and \(\operatorname{id}\) are channels. Exact entropy differentiation gives
\[
\frac{d}{du}S(Q\mid C)_{\rho(u)}
=-\operatorname{Tr}\dot\rho\,L_u.
\]
For a trace-zero Hermitian \(X\) and a Hermitian \(L\) with spectrum in \([a,b]\), the Jordan decomposition gives \(|\operatorname{Tr}XL|\le(b-a)\|X\|_1/2\). Thus
\[
\left|\frac{d}{du}S(Q\mid C)\right|\le\log(3/u).
\tag{C20.6f}
\]
Integrate from \(p\) to \(q\). Apply this bound to both conditional entropies in the exact one-site identity (C20.10), then sum the physical sites and multiply by 2 for \(t\). This proves (C20.6a). The same proof also yields the slightly stronger integral modulus
\[
4n\int_r^{\max(p,q)}\log(3/u)\,du.
\]
Equation (C20.6b) follows as in Theorem C20.1. Finally \(\ell=S-I_c\) for fixed input, so its variation is half that of \(t\) in magnitude and is nonnegative under receiver degradation. QED.

This bound is independent of the amount and dimension of the quantum conditioning system. It uses an actual physical output-qubit replacement component, not a hypothesized quantum-memory order. Its constant diverges as \(r\to0\); the generic modulus (C20.6) remains available at the endpoint. There is no claim that noise continuity alone proves a block-length convergence modulus.

## C20.3. A fully explicit interface for a possible noise-buffered physical theorem

The following theorem is explicitly conditional on its displayed physical premise. Its premise is not proved in this branch.

**Theorem C20.2 (conditional buffered tail).** Fix a compact target interval `I=[p_-,p_+] subset (0,1/4)`, constants `kappa>0`, `C>=0`, `beta<1`, and an explicit even onset `n_0`. Suppose that for all even `m>=n_0`, all `p in I`, and `q_m=p-kappa/m>=0`, the actual optimized channels satisfy
\[
\boxed{b_m(p)\le2a_m(q_m)+Cm^\beta.}
\tag{C20.13}
\]
Then for every even `n>=max(n_0,kappa/p_-)`,
\[
\boxed{\begin{aligned}
\mathcal T_G(n,p)
:=\sum_{j\ge0}\frac{G_{2^jn}(p)}{2^{j+1}n}
\le{}&\frac{8\kappa}{n}
\left[\log\frac{2en}{\kappa}+3\right]\\
&+\frac{Cn^{\beta-1}}{2-2^\beta}.
\end{aligned}}
\tag{C20.14}
\]
More sharply, for `n>=max(n_0,2kappa/p_-)`, the actual interior modulus gives
\[
\boxed{\mathcal T_G(n,p)
\le\frac{8\kappa\log(6/p_-)}n
+\frac{Cn^{\beta-1}}{2-2^\beta}.}
\tag{C20.14a}
\]
For `kappa=0`, the first term is interpreted as zero by continuity. A more general premise with an explicit remainder `r_m` gives
\[
\mathcal T_G(n,p)
\le\sum_{j\ge0}\omega\!\left(\frac{\kappa}{2^jn}\right)
+\sum_{j\ge0}\frac{r_{2^jn}}{2^{j+1}n}.
\tag{C20.15}
\]

**Proof.** From (C20.13),
\[
\begin{aligned}
G_m(p)&\le2[a_m(q_m)-a_m(p)]+Cm^\beta\\
&\le2m\omega(\kappa/m)+Cm^\beta,
\end{aligned}
\tag{C20.16}
\]
using the same legal input domain at both noise parameters. Divide by `2m`, then sum over `m=2^j n`. By (C20.12),
\[
\begin{aligned}
\sum_{j\ge0}\omega\left(\frac\kappa{2^jn}\right)
&\le\frac{4\kappa}{n}
\sum_{j\ge0}2^{-j}
\left[2+\log\frac{2en}{\kappa}+j\right]\\
&=\frac{8\kappa}{n}
\left[\log\frac{2en}{\kappa}+3\right],
\end{aligned}
\]
because both `sum 2^-j` and `sum j2^-j` equal 2. The remainder sum is
\[
\sum_{j\ge0}\frac{C(2^jn)^\beta}{2^{j+1}n}
=\frac{Cn^{\beta-1}}{2-2^\beta}.
\]
All errors are explicit, including the finite onset. No unknown `R`, `nR-a_n`, or leakage convergence rate enters. QED.

For the strengthened result (C20.14a), note that `q_m>=p_-/2`. Equation (C20.6b) gives `a_m(q_m)-a_m(p)<=4kappa log(6/p_-)`. Hence `G_m(p)<=8kappa log(6/p_-)+Cm^beta`. Summing its constant term with `sum_j1/(2^(j+1)n)=1/n` proves the sharper formula. The additional hypothesis is only the explicit positive-noise onset; the physical buffered premise is unchanged and remains unproved.

A recurrence with a buffered smaller-scale gain can likewise be converted to an unbuffered one: if
\[
G_{2m}(p)\le\theta G_m(p-\delta_m)+r_m,
\]
then (C20.8) gives
\[
G_{2m}(p)\le\theta G_m(p)+2\theta m\omega(\delta_m)+r_m.
\tag{C20.17}
\]
This is useful only after a genuine physical recurrence is proved. It is not obtained from the one-site response comparison or from continuity alone.

## C20.4. Single-site bath blindness can coexist with extensive true-bath information

We now give an actual physical theorem that sharply limits a direct non-signaling or unrestricted leakage-budget shortcut.

Let
\[
|s\rangle=(|01\rangle-|10\rangle)/\sqrt2,\quad
|t_+\rangle=|00\rangle,\quad
|t_0\rangle=(|01\rangle+|10\rangle)/\sqrt2,\quad
|t_-\rangle=|11\rangle.
\]
Inside the complete four-spin singlet space define orthogonal vectors
\[
\begin{aligned}
|0_L\rangle&=|s\rangle_{12}|s\rangle_{34},\\
|1_L\rangle&=\frac{|t_+\rangle_{12}|t_-\rangle_{34}
+|t_-\rangle_{12}|t_+\rangle_{34}
-|t_0\rangle_{12}|t_0\rangle_{34}}{\sqrt3}.
\end{aligned}
\tag{C20.18}
\]
Their total spin vanishes, and their pair-12 marginals are respectively `P=|s><s|` and `Q/3=(I-P)/3`. Every single physical qubit of both vectors is maximally mixed.

Let a fair classical bit `X` select these two vectors. Use the actual Stinespring isometry
\[
V_p|v\rangle=\sqrt{1-p}|v\rangle|0\rangle
+\sqrt{p/3}\sum_{a=x,y,z}\sigma_a|v\rangle|a\rangle.
\tag{C20.19}
\]
Write `E_i` for its true environment at physical site `i`.

**Theorem C20.3 (actual conditional bath synergy).** For every `0<p<1/4`,
\[
\boxed{I(X:E_i)=0\quad\text{for each single site }i,\qquad
I(X:E_1E_2)\ge p(1-p)h_2(1/3)>0.}
\tag{C20.20}
\]
Consequently,
\[
I(X:E_2\mid E_1)\ge p(1-p)h_2(1/3),
\tag{C20.21}
\]
even though neither single environment carries any information about `X`.

For every even `n>=4`, there is a lawful cq input on the complete `A_n` such that
\[
\boxed{I(X^{\lfloor n/4\rfloor}:E^n)
\ge\lfloor n/4\rfloor p(1-p)h_2(1/3).}
\tag{C20.22}
\]
The same lower bound holds for `I(R:E^n)` with the full input purifier `R`. On any declared compact `I=[p_-,p_+] subset(0,1/4)`, the coefficient is uniformly at least `p_-(1-p_-)h_2(1/3)>0`.

**Proof.** For either codeword, a one-site input is `I_2/2`. Directly tracing Bob in (C20.19),
\[
\mathcal N_p^c(I_2/2)
=\operatorname{diag}(1-p,p/3,p/3,p/3),
\]
independent of `X`; thus the first assertion follows exactly.

For the true pair bath, retain the one-error subspace spanned by `|a0>,|0a>` for `a=x,y,z`. Let `r=p(1-p)`. On each two-dimensional subspace the environment Gram block is
\[
\frac r3\begin{pmatrix}1&c_x\\c_x&1\end{pmatrix},
\qquad c_0=-1,\quad c_1=1/3.
\tag{C20.23}
\]
Indeed the off-diagonal entry is `(r/3)Tr[rho_x sigma_a tensor sigma_a]`, and the singlet/triplet isotropic correlations are `-1` and `1/3`. The entire one-error event has probability `2r` for either input, hence itself reveals no bit information.

Measure symmetric/antisymmetric position parity in each of these subspaces, merge the three Pauli labels, and merge all other bath outcomes into a third outcome. This is a physical projective measurement of the true bath; off-block coherences are not assumed absent. Its conditional probabilities, ordered as `(+,-,outside)`, are
\[
P(Y\mid X=0)=(0,2r,1-2r),\qquad
P(Y\mid X=1)=(4r/3,2r/3,1-2r).
\tag{C20.24}
\]
Conditional on the one-error event, the antisymmetric probability is 1 or `1/3`, with average `2/3`. Therefore
\[
\begin{aligned}
I(X:Y)&=2r\left[h_2(2/3)-\tfrac12h_2(1/3)\right]\\
&=r h_2(1/3).
\end{aligned}
\tag{C20.25}
\]
Quantum data processing gives `I(X:E1E2)>=I(X:Y)`. Equation (C20.21) follows by the MI chain rule and `I(X:E1)=0`.

For `n=4m`, choose independent fair bits and take the tensor product of the corresponding `A4` codewords. This is a legal subspace of the complete `A_(4m)`. The physical channel and the resulting cq state factor by four-spin blocks, so mutual information is additive. Discarding environments 3 and 4 within each block can only decrease it. This proves `m r h2(1/3)`. For `n=4m+2`, append one pure physical singlet in `A2`, which carries no bit information. Finally purify the input mixture as
\[
|\Psi\rangle_{R A_n}=2^{-m/2}\sum_{x^m}|x^m\rangle_R
\bigotimes_j|x_j{}_L\rangle.
\]
Dephasing `R` to `X^m` is a local channel, so `I(R:E^n)>=I(X^m:E^n)`. Since `p(1-p)` is increasing for `0<p<1/2`, the uniform compact-interval bound follows. QED.

The mechanism is exactly the actual same-count position coherence. The scalar classical noise count is independent of the encoded bit. The theorem therefore addresses the conditional rather than merely marginal content of the environment.

### Exact scope for entropy accumulation

The generalised EAT [C-L3, Lemma 3.6 and Theorem 4.1] requires a map on retained memory `M` and past environment `E_old` to satisfy
\[
\operatorname{Tr}_{\rm outputs,new\ memory}\mathcal M
=\mathcal R\circ\operatorname{Tr}_{M}
\tag{C20.26}
\]
for a fixed channel `R` on the old environment. For the natural two-step physical-noise allocation, this would imply `X -> E1 -> E1E2` is a data-processing chain whenever the only possible new source of `X` is the retained physical memory. But (C20.20) has `I(X:E1)=0` and `I(X:E1E2)>0`; no such map can exist on the declared actual family.

A leakage version that charges the unrestricted maximum correlation exported from a macroscopic input to its entire true bath has a penalty at least the linear lower bound (C20.22). Thus that generic maximum-leakage estimate cannot supply an `o(n)` remainder. This statement concerns that natural allocation and that unrestricted penalty. It does **not** exclude another allocation with a proved trusted-input constraint, an optimizer-restricted leakage estimate, or a signed receiver/bath cancellation.

The recent chain-rule analysis [C-L4, Sections 3.3-3.6 and Eq. (18)] makes the missing hypotheses explicit. Product marginal constraints in its stated marginal-constrained corollary are not implied by each physical singlet site's marginal being `I/2`. Nor does any theorem there directly control the signed combination of three entropies defining `t`. In particular the fresh side-information system in its new Section4 chain rule is classical, whereas the actual `E_i` and their same-count coherences here are quantum.

This is not a near-optimizer counterexample: no statement that the input in (C20.22) is optimal or near optimal is made. It is a rigorous obstruction to importing an all-input conditional-independence or zero-marginal-leakage shortcut.

## C20.5. Exact residual after soft external local-center repair

Agent A proves that for a local mean `tau_i`, an exact local optimizer `alpha_i`, and a small `q`, the lawful center `beta_i=(1-q)alpha_i+q tau_i` has small score deficit and
\[
D(\tau_i\Vert\beta_i)\le\log(1/q).
\tag{C20.27}
\]
The following identity specifies exactly what this repair does not remove. For `X=A,B,E`, write `tau_X` for the joint state in the corresponding experiment and `beta_X=beta_X1 tensor beta_X2`. Then
\[
\boxed{D(\tau_{X_1X_2}\Vert\beta_{X_1}\otimes\beta_{X_2})
=I(X_1:X_2)_\tau
+D(\tau_{X_1}\Vert\beta_{X_1})
+D(\tau_{X_2}\Vert\beta_{X_2}).}
\tag{C20.28}
\]
All quantities are finite: the buffered centers contain the input marginal supports, the joint input is supported on their product, and positivity of the channels preserves this support inclusion. Equation (C20.28) follows by `log(beta1 tensor beta2)=log beta1 tensor I+I tensor log beta2` and adding/subtracting the marginal entropies.

Define the signed centered functional
\[
F_\beta(\tau)=D_A+2D_E-2D_B.
\]
Then (C20.28) gives
\[
\boxed{F_{\beta_1\otimes\beta_2}(\tau)
=F_{\beta_1}(\tau_1)+F_{\beta_2}(\tau_2)+\Xi_n(\tau),}
\tag{C20.29}
\]
where
\[
\Xi_n(\tau)=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2).
\]
Thus logarithmic marginal center-change costs do not remove the potentially extensive conditional-correlation combination. This exact residual is consistent with A's first-variation identity; a nearoptimal buffered center cannot be treated as an exact stationary optimizer.

## C20.6. What is actually new and what remains open

1. Proven actual parameter-transport inequalities (C20.6)-(C20.8) and the stronger positive-noise conditional modular bound (C20.6a)-(C20.6f) close the finite-reference/noise-change technical cost, without canonical-complement support assumptions. The generic estimate uses established continuity tools; the sharpened proof explicitly uses actual depolarizing output domination. Neither is a physical gain converse.
2. The noise-buffered-tail interfaces (C20.14) and (C20.14a) give all constants once the actual physical premise (C20.13) is proved. On a compact positive-noise interval the buffer cost is `O(1/n)`, rather than `O(log n/n)`. The premise is OPEN; no capacity or gain-tail result is claimed from the conditional theorem alone.
3. The actual whole-singlet bath theorem (C20.20)-(C20.22) proves zero single-site bath information can coexist with extensive accumulated conditional bath information, at every declared noise parameter. It pinpoints a concrete limit of unrestricted entropy-accumulation imports. The pair credit itself was already derived in Round19; its independent-block synergy and the EAT-scope consequence are the use made here.
4. Soft external support repair leaves the exact conditional residual (C20.29). Paying or controlling that residual through actual noise and local reoptimization remains the central missing mechanism.

The script `verify_scale_interfaces.py` uses only Python's standard library and exact Fraction arithmetic. Its 27 checks verify the actual A4 states, all-parameter probability coefficients, and dyadic constants. It does not substitute for any full-block analytic proof. Effective actual G tail, a new numerical capacity interval, and analytic tight capacity are all OPEN.


\clearpage

# D20: independent audit, actual full-reference obstructions, and positive-kernel checks

All entropies use base 2. The physical parameter \(p\) is the total nonidentity Pauli probability. The actual channel is
\[
\mathcal N_p=(1-p)\operatorname{id}
+(p/3)\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\]
not a replacement-probability convention. All physical witnesses below are legal in the complete singlet space. Every information identity uses the full purifier when \(R\) is written, and the whole true environment when \(E\) is written.

The new finite witnesses below do not prove a gain-tail bound. They distinguish technical support repair, cancellation of first variation, and signed changing-conditioning effects. In particular, the counterexamples do not refute selection of a favorable exact optimizer.

## D20.1. Independent check of the soft-center theorem

Let \(N\) be any finite-dimensional channel, let \(t=2I_c-S\), let \(a=\max t\), and let \(\alpha\) be an exact maximizer. For arbitrary \(\rho\) and \(0<q<1\), put \(\beta=(1-q)\alpha+q\rho\). For the binary ensemble and \(X=A,B,E\), write \(\chi_X\) for its Holevo information. Entropy expansion gives
\[
t(\beta)=(1-q)a+qt(\rho)+2\chi_B-2\chi_E-\chi_A.
\tag{D20.1}
\]
Since \(0\le\chi_B,\chi_E\le\chi_A\le h_2(q)\),
\[
0\le\delta(\beta):=a-t(\beta)
\le q\delta(\rho)+3h_2(q).
\tag{D20.2}
\]
Also \(\rho\preceq\beta/q\), so \(D_{\max}(\rho\Vert\beta)\le\log(1/q)\). For a preserving finite or countable ensemble \(\rho=\sum_hp_h\eta_h\), direct logarithm expansion yields
\[
\sum_h p_hD(\eta_h\Vert\beta)
=\chi_A+D(\rho\Vert\beta)
\le\chi_A+\log(1/q).
\tag{D20.3}
\]
All branches are supported because \(p_h\eta_h\preceq\rho\preceq\beta/q\). No branch-probability division is used in the average.

On \(A_k\), \(\log\dim A_k\le k\) and \(\delta(\rho)\le4k\). For \(q_k=(k+1)^{-3}\), the inequality \(h_2(q)\le q\log(1/q)+q\log e\) gives
\[
\delta_k(\beta_k)\le e_k:=
\frac4{(k+1)^2}+
\frac{9\log(k+1)+3\log e}{(k+1)^3}.
\tag{D20.4}
\]
Both summands decrease, and integration from \(n\) to infinity gives
\[
\sum_{k=n}^{\infty}e_k
\le\frac4n+
\frac{\frac92\log n+\frac{15}4\log e}{n^2}.
\tag{D20.5}
\]
The coefficient \(15/4\) is the sum \(9/4+3/2\) from the logarithmic and constant integrals. This independently verifies A20.1 including its summable score cost. It does not make the logarithmic divergence costs summable.

## D20.2. A summably nearoptimal, support-compatible center can have extensive first variation

For any \(\beta\) positive on its declared support define
\[
\begin{aligned}
\mathcal D_\beta(\rho)
&=2D(N\rho\Vert N\beta)
-2D(N^c\rho\Vert N^c\beta)-D(\rho\Vert\beta),\\
H_\beta&=\log\beta+2(N^c)^\dagger\log N^c\beta
-2N^\dagger\log N\beta.
\end{aligned}
\tag{D20.6}
\]
All logarithms are restricted to the containing positive supports. Direct entropy expansion, with no stationarity assumption, gives
\[
\boxed{\delta(\rho)=\delta(\beta)+\mathcal D_\beta(\rho)
-\operatorname{Tr}(\rho-\beta)H_\beta.}
\tag{D20.7}
\]
By data processing \(D_B,D_E\le D_A\),
\[
\mathcal D_\beta(\rho)\le D(\rho\Vert\beta).
\tag{D20.8}
\]
Thus soft support repair does not itself turn (D20.7) into an optimizer-centered gap identity.

Here is an actual full-singlet, fixed-noise demonstration with all block lengths explicit. Let \(\omega_4=I_{A_4}/2\). Its entropy is one bit. The physical channel is random unitary, so \(S(B)\ge S(\omega_4)=1\). Dephasing the true Pauli environment gives diagonal distribution \(w_P\) and therefore
\[
S(E)\le H(w_P)=4h_4(p),\quad
\ell=S(\omega_4)+S(E)-S(B)\le4h_4(p).
\]
Consequently
\[
t_{K_4}(\omega_4)\ge1-8h_4(p),\qquad
h_4(p)=h_2(p)+p\log 3.
\tag{D20.9}
\]
For \(0<p\le1/1024\), \(h_4\) is increasing and
\[
h_4(1/1024)
\le\frac{\log_2(3072)+\log_2e}{1024}
<\frac{14}{1024}.
\]
The last strict inequality follows from \(3072<2^{12}\) and \(e<4\); no decimal entropy evaluation is used. Hence \(t(\omega_4)>57/64\). For \(n=4m\), the product \(\omega_4^{\otimes m}\) lies in the complete \(A_n\), and \(t\) is additive on this product, so
\[
\boxed{a_n(p)\ge57n/256\qquad
(n=4m,\ 0<p\le1/1024).}
\tag{D20.10}
\]

Let \(\alpha_n\) be an exact maximizer, and choose any legal pure \(\rho_n\in A_n\). Pure-input score is zero, so \(\delta(\rho_n)=a_n\). Set
\[
q_n=(n+1)^{-3},\qquad
\beta_n=(1-q_n)\alpha_n+q_n\rho_n.
\]
Then
\[
\delta(\beta_n)\le nq_n+3h_2(q_n)=O(n^{-2}),\qquad
D_{\max}(\rho_n\Vert\beta_n)\le3\log(n+1).
\tag{D20.11}
\]
Combining (D20.7)-(D20.11),
\[
\boxed{
-\operatorname{Tr}(\rho_n-\beta_n)H_{\beta_n}
\ge\frac{57n}{256}
-\delta(\beta_n)-3\log(n+1).
}
\tag{D20.12}
\]
In particular it is at least \(n/16\) for \(n\ge256\), \(4\mid n\). Indeed, \(\log(n+1)/n\) decreases, and \(\log257<9\), hence \(3\log(n+1)\le27n/256\). Also \(\delta(\beta_n)<1\) from \(h_2(q)\le2\sqrt q\) and \(n\ge256\). Thus the right side is at least \(30n/256-1\ge n/16\).

This is not a numerical counterexample and not a claim that \(\rho_n\) is nearoptimal. The CENTER \(\beta_n\) is summably nearoptimal and contains the TEST \(\rho_n\) with only logarithmic \(D_{\max}\), yet the missing first variation is linear. Therefore any argument that treats \(\beta_n\) as an exactly stationary center on individual tests must retain a drift term or prove an additional cancellation.

The actual soft ensemble \(\{(1-q_n,\alpha_n),(q_n,\rho_n)\}\) is mean preserving. The bad test has rare weight \(q_n\), so its weighted contribution is small. This does not contradict averaged deficit budgets or the next theorem.

## D20.3. Two common-mean ensembles cancel that drift exactly

Let two ensembles \(\mathcal E^W\) and \(\mathcal E^J\) have the same mean \(\mu\). For any fixed supported center \(\beta\), put \(F_\beta=-\mathcal D_\beta\). Donald expansion gives
\[
\mathbb E_HF_\beta(\rho_H)
=F_\beta(\mu)+\mathbb E_Ht(\rho_H)-t(\mu)
\quad(H=W,J).
\]
Subtracting gives
\[
\boxed{\mathbb E_Wt-\mathbb E_Jt
=\mathbb E_WF_\beta-\mathbb E_JF_\beta.}
\tag{D20.13}
\]
No stationarity of \(\beta\) is used. Equivalently the two linear terms in (D20.7) cancel because the means agree.

For a product local center \(\beta_1\otimes\beta_2\),
\[
F_{\beta_1\otimes\beta_2}(\rho_{12})
=F_{\beta_1}(\rho_1)+F_{\beta_2}(\rho_2)+\Xi(\rho_{12}),
\tag{D20.14}
\]
where \(\Xi=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2)\). It follows from the product-reference relative-entropy chain rule separately at \(A,B,E\).

For the actual pair-SWAP \(W\) ensemble and physical \(P/Q\) ensemble \(J\), both means are \(\mu=(\tau+U\tau U)/2\). Thus the drift cancels, but the remaining expression is exactly the signed difference \(\mathbb E_W\Xi-\mathbb E_J\Xi\). The untouched block has a fixed \(W\) marginal but generally a steered \(J\) marginal; its local score difference \(\Lambda_2\) must be retained:
\[
\Lambda_{12}-\Lambda_1-\Lambda_2
=\mathbb E_W\Xi-\mathbb E_J\Xi.
\tag{D20.15}
\]
This independently verifies A20.24-A20.30. Support repair is a genuine positive result, and (D20.12) is a genuine limit on its use. Their scopes are compatible.

## D20.4. Independent derivation of the positive response measure and its joint/marginal order

Let \(\rho_{VCQ}\) be arbitrary, \(d=\dim Q\), \(\sigma=(I_Q/d)\otimes\rho_{VC}\), \(\Delta=\rho-\sigma\), and \(\rho_\lambda=\sigma+\lambda\Delta\). All systems except \(Q\) stay fixed. A \(d^2\)-unitary twirl gives \(\rho\preceq d^2\sigma\). Therefore the pencil \(\sigma+u\Delta\) is positive on \([-1/(d^2-1),1]\).

For \(T=\operatorname{Tr}_V\), define
\[
h(u)=\operatorname{Tr}(\sigma+u\Delta)_-
-\operatorname{Tr}T(\sigma+u\Delta)_-\ge0.
\]
Positivity and trace preservation of \(T\) prove the inequality; \(h\) vanishes on the indicated interval. Frenkel's Theorem 6, applied before subtracting the two relative entropies, gives
\[
\begin{aligned}
F(\lambda)&:=I(V:Q\mid C)_{\rho_\lambda}\\
&=\frac1{\ln2}\int_{\mathbb R}
\frac{h((1-t)\lambda)}{|t|(t-1)^2}\,dt\\
&=\frac{\lambda^2}{\ln2}\int_{\mathbb R}
\frac{h(u)}{|u|^3(1-\lambda/u)}\,du.
\end{aligned}
\tag{D20.16}
\]
The absolute Jacobian gives the same expression for negative interior \(\lambda\). On the nonzero support of \(h\), the denominator \(1-\lambda/u\) is positive.

Push forward \(h(u)du/(\ln2\,|u|^3)\) under \(x=1/u\). This is a finite positive measure \(\nu\) on \([-(d^2-1),1]\): its \(u\) support stays away from zero and \(h(u)=O(1+|u|)\) at infinity. Thus
\[
\boxed{F(\lambda)=\lambda^2\int\frac{d\nu(x)}{1-\lambda x}.}
\tag{D20.17}
\]
For \(J=F/\lambda^2\) and \(H=\lambda J\), the divided difference of \(H\) is the Gram kernel
\[
\frac{H(\lambda_i)-H(\lambda_j)}{\lambda_i-\lambda_j}
=\int\frac{d\nu(x)}
{(1-\lambda_i x)(1-\lambda_j x)}.
\tag{D20.18}
\]
All Loewner matrices are positive semidefinite. The Taylor coefficients of \(J\) at zero are moments of \(\nu\), and around any interior \(\lambda\) they are moments of \(x/(1-\lambda x)\) under \(d\nu/(1-\lambda x)\). Hankel and support-localizing matrices are therefore positive semidefinite.

Cauchy-Schwarz gives
\[
JJ''\ge2(J')^2,\qquad (1/J)''\le0
\quad(J>0).
\tag{D20.19}
\]
The total mass is
\[
\nu(\mathbb R)
=\frac{g_\sigma(\Delta)-g_{T\sigma}(T\Delta)}{2\ln2}
\le\frac{d^2-1}{2\ln2},
\tag{D20.20}
\]
Here \(g\) is the natural-unit BKM quadratic form. The proof is
\[
g_\sigma(\Delta)\le\operatorname{Tr}\Delta\sigma^{-1}\Delta
=\operatorname{Tr}\rho\sigma^{-1}\rho-1\le d^2-1.
\]
The first inequality follows from the scalar divided-difference bound for \(\log\); the last follows from \(0\preceq\sigma^{-1/2}\rho\sigma^{-1/2}\preceq d^2I\). A maximally entangled \(VQ\) state saturates it.

For the actual joint input with full purifier \(R\), let \(Q\) be one physical qubit of block 1, \(C_1\) its other fixed outputs, and keep the entire block 2 dilation \(B_2E_2\). Define
\[
F_L=I(RB_2E_2:Q_\lambda\mid C_1),\qquad
F_J=I(R:Q_\lambda\mid C_1B_2).
\]
Chain expansion gives
\[
F_L-F_J=I(B_2:Q_\lambda\mid C_1)
+I(E_2:Q_\lambda\mid RC_1B_2).
\tag{D20.21}
\]
More strongly, all four h functions telescope pointwise on one common pencil:
\[
h_L=h_J+h_{B_2}+h_{E_2}.
\]
Hence the pushforward measures obey
\[
\boxed{\nu_L=\nu_J+\nu_{B_2}+\nu_{E_2}.}
\tag{D20.22}
\]
This independently verifies root Section3. It compares the joint input with its OWN actual marginal, not with a different optimizing local input.

Endpoint limits in (D20.17) can be taken separately on positive and negative \(x\) support. The entire integral need not be monotone when both signs occur. No endpoint monotonicity is needed in the compact-interior applications.

## D20.5. Actual complete-singlet, full-reference CMI can increase under IID noise

Inside the complete \(A_4\), define
\[
\begin{aligned}
|\psi_0\rangle&=|s\rangle_{12}|s\rangle_{34},\\
|\psi_1\rangle&=\frac{|t_+\rangle_{12}|t_-\rangle_{34}
+|t_-\rangle_{12}|t_+\rangle_{34}
-|t_0\rangle_{12}|t_0\rangle_{34}}{\sqrt3}.
\end{aligned}
\tag{D20.23}
\]
Both have total spin zero and are orthonormal. Let
\(\omega_4=(|\psi_0\rangle\langle\psi_0|+|\psi_1\rangle\langle\psi_1|)/2\),
with the FULL purifier
\[
|\Psi\rangle_{RA_4}
=\frac{|0\rangle_R|\psi_0\rangle+|1\rangle_R|\psi_1\rangle}{\sqrt2}.
\tag{D20.24}
\]
Set \(Q=B_1\), \(C=B_{234}\), and
\[
F_R(p)=I(R:B_1\mid B_{234})_
{(\operatorname{id}_R\otimes\mathcal N_p^{\otimes4})(\Psi)}.
\tag{D20.25}
\]
The reference is not dephased in this definition.

Here are exact spectra sufficient to evaluate \(F_R\). Write \(\lambda=1-4p/3\) and \(u=\lambda^2\). The two conditioned physical outputs \(\mathcal N_p^{\otimes4}(\psi_x)\) commute. Define
\[
\begin{aligned}
a&=(1+3u)^2/16,\quad b=(1-u)(1+3u)/16,\quad c=(1-u)^2/16,\\
d&=(1-u)(u+3)/48,\quad e=(1-u)(13u+3)/48.
\end{aligned}
\]

| Pair-spin sector \((j_{12},j_{34},J)\) | Multiplicity | Output \(\psi_0\) | Output \(\psi_1\) |
|--|--:|--:|--:|
| (0,0,0) | 1 | a | c |
| (0,1,1) | 3 | b | d |
| (1,0,1) | 3 | b | d |
| (1,1,0) | 1 | c | a |
| (1,1,1) | 3 | c | e |
| (1,1,2) | 5 | c | c |

The averaged \(B_{1234}\) output has the arithmetic mean of the last two columns. After tracing \(B_1\), let \(A=(1+3u)/8\) and \(B=(1-u)/8\). The corresponding \(B_{234}\) spectra are \((A,B,B)\) and \((B,A,B)\), with multiplicities \((2,2,4)\).

For the full state \(RB_{1234}\), the eigenvalues and multiplicities are
\[
\begin{array}{c|c}
\text{eigenvalue}&\text{multiplicity}\\ \hline
(1-\lambda^2)^2/32&19\\
(1-\lambda^2)(13\lambda^2+3)/96&9\\
(13\lambda^4+8\lambda^3+10\lambda^2+1)/32&1\\
(1-\lambda)^3(3\lambda+1)/32&1\\
(1-\lambda)^2(5\lambda^2+2\lambda+1)/32&2
\end{array}
\tag{D20.26}
\]
For \(RB_{234}\), they are
\[
\begin{array}{c|c}
(1-\lambda^2)/16&8\\
(2\lambda^3+5\lambda^2+1)/16&2\\
(1-\lambda)^2(2\lambda+1)/16&2\\
(1-\lambda)(2\lambda^2+\lambda+1)/16&4.
\end{array}
\tag{D20.27}
\]

Derivation and verification of these spectra do not use a numerical diagonalization. The physical channel on site \(j\) is applied as \(\lambda\rho+(1-\lambda)T_j\rho\), with \(T_j=(I_j/2)\otimes\operatorname{Tr}_j\). For the physical outputs, total-spin and pair-spin projectors verify \(\Pi\rho(\lambda)=e(\lambda)\Pi\) coefficient by coefficient. For the full-\(R\) output, the fixed similarity \(\operatorname{diag}(I_{16},\sqrt3 I_{16})\) makes the whole matrix rational. At \(\lambda=1/2\), its exact rational spectral projectors are obtained by Lagrange interpolation. Each projector is then verified to be an eigenspace for EVERY coefficient of the degree-four matrix polynomial. The ranks in (D20.26)-(D20.27) sum to 32 and 16, respectively. Scripts and JSON certificates retain every formula.

Finally
\[
F_R(p)=S(B_{1234})-S(RB_{1234})
-S(B_{234})+S(RB_{234}).
\tag{D20.28}
\]
Every eigenvalue is rational at rational \(p\). To certify logarithms, scale \(x\) by powers of 2 into \([1,2]\) and use \(z=(x-1)/(x+1)\), \(|z|\le1/3\):
\[
\begin{aligned}
\ln x&=2\sum_{k=0}^{M-1}\frac{z^{2k+1}}{2k+1}+R_M,\\
0\le R_M&\le\frac{2z^{2M+1}}{(2M+1)(1-z^2)}.
\end{aligned}
\tag{D20.29}
\]
The same series bounds \(\ln2\). Exact Fraction interval arithmetic with \(M=28\) proves
\[
\begin{aligned}
F_R(1/1000)&\in
[0.01460359142331330605,\ 0.01460359142331330610],\\
F_R(1/100)&\in
[0.09844719922109553967,\ 0.09844719922109553972].
\end{aligned}
\tag{D20.30}
\]
In particular \(F_R(1/100)>6F_R(1/1000)>0\). The fixed-conditioning one-site upper contraction cannot be carried over to simultaneously noisy conditioning, even for a complete-singlet input and a full purifier. This does not contradict (D20.17), whose \(C\) is fixed.

## D20.6. Changing ONLY the conditioning system has both signs in the actual full-R singlet model

Define more generally
\[
F_R(q,c)=I(R:B_1\mid B_{234})
\]
with physical noise \(q\) on site 1 and \(c\) on sites 2, 3, 4, for the SAME input (D20.24). For \(q\) fixed, define \(\Gamma=F_R(q,c_1)-F_R(q,c_0)\).

For \(q=c_0=1/1000\) and \(c_1=1/100\), exact certification gives
\[
\Gamma\in
[0.09738063446538001122,\ 0.09738063446538001131].
\tag{D20.31}
\]
For \(q=c_0=11/50\) and \(c_1=49/200\), all strictly inside \((0,1/4)\), it gives
\[
\boxed{\Gamma\in
[-0.00266755493872088692,\ -0.00266755493872088683].}
\tag{D20.32}
\]
Thus full purification and the actual singlet constraint do not impose a sign.

For these nonuniform parameters the same physical matrices have rational entries after the fixed similarity above. The verifier computes their exact characteristic polynomials, factors them over \(\mathbb Q\), isolates all real roots with Sturm intervals of width at most \(10^{-25}\), checks positive eigenvalues and their full multiplicities, and then applies (D20.29). This is an exact algebraic-interval certificate, not a floating-point entropy observation.

The sign persists on explicit open parameter sets. If all changed physical probabilities are at least \(r>0\), the interior conditional-entropy derivative bound independently audited in D20.8 below gives
\[
|F_R(q,c)-F_R(q',c')|
\le2|q-q'|\log(3/r)+12|c-c'|\log(3/r).
\tag{D20.33}
\]
For the negative witness, perturb each of \(q,c_0,c_1\) by at most \(10^{-6}\). All probabilities remain in \((1/8,1/4)\), so \(\log(3/r)\le\log24<5\), and the change of \(\Gamma\) is at most \(140\cdot10^{-6}\). Since (D20.32) is less than \(-1/500\), \(\Gamma\) remains strictly negative throughout this box. No special noise point is a proof criterion.

### Constant-deficit embedding

These witnesses are not restricted to a fixed far-suboptimal four-spin input. At either starting uniform \(p_0\), let \(\alpha_{n-4,p_0}\) be an exact optimizer on the complete \(A_{n-4}\). Place \(\omega_4\) beside it as a physical tensor factor. This is a legal \(A_n\) input, with full purifier a tensor product. The inherited deletion bound gives \(a_n-a_{n-4}\le16\), while \(t(\omega_4)\ge-3\). Hence its global deficit is at most
\[
a_n-\bigl[a_{n-4}+t(\omega_4)\bigr]\le19.
\tag{D20.34}
\]
All core systems cancel in the CMI because the core and the gadget are independent. The same values (D20.30)-(D20.32) persist at every even \(n\ge6\), even if all other conditioning sites' noise is changed too.

For a joint input on \(A_n\otimes A_n\), start with an exact \(b_{n-4}\) optimizer on the two cores, add \(\omega_4\) on block 1 and any pure \(A_4\) singlet on block 2. Now \(b_n-b_{n-4}\le32\), so the global joint deficit is at most 35. The full-reference gadget CMI again factors exactly. These are constant-deficit-at-the-START families, not exact joint optimizers or states certified nearoptimal at both noise endpoints. They refute a universal sign/contraction claim on all such nearoptimal starting states. The gadget contribution is \(O(1)\), so these results do not refute an \(o(n)\) cumulative-error theorem, an existence theorem selecting a special optimizer, or a signed gain-tail cancellation.

## D20.7. The changing-conditioning correction must be retained, but it can be paid once

For one legitimate dilation \(C\to C'F\), chain rule gives
\[
\Gamma=I(V:Q'\mid C')-I(V:Q'\mid C'F)
=I(V:F\mid C')-I(V:F\mid Q'C').
\tag{D20.35}
\]
Both terms lie between zero and \(2S(F)\); hence \(|\Gamma|\le2S(F)\). For an actual fresh Pauli increment from \(p_0\) to \(p_1\), the increment parameter is \(r=(p_1-p_0)/(1-4p_0/3)\), and the full fresh bath has entropy at most \(m h_4(r)\) for \(m\) conditioning qubits. Its diagonal Pauli weights are input independent, so the dephasing entropy bound uses the whole bath, not a replacement environment.

For many target systems \(Q_1,\ldots,Q_m\) and the SAME \(C\) map, use the prefix chain. Define
\[
\Gamma_j=I(V:Q_j\mid Q_{<j}C')-I(V:Q_j\mid Q_{<j}C).
\]
Then
\[
\Gamma_j=I(V:F\mid C'Q_{<j})-I(V:F\mid C'Q_{\le j}),
\]
so
\[
\boxed{\sum_j\Gamma_j
=I(V:F\mid C')-I(V:F\mid C'Q^m),\qquad
\left|\sum_j\Gamma_j\right|\le2S(F).}
\tag{D20.36}
\]
The bath is charged once, not once per target. This independently verifies B's aggregate repair. The signed term still needs a physical comparison to external local optimization to control G.

## D20.8. Independent checks of the scale branch's interior noise modulus and tail constants

For a physical qubit \(Q\) and fixed arbitrary \(C\), let \(\rho(p)=(\mathcal N_p\otimes\operatorname{id}_C)(\omega_{QC})\), with \(0<p<3/4\). With \(a=2p/3\) and \(\rho_C\) fixed,
\[
a\,I_Q\otimes\rho_C\preceq\rho(p)
\preceq2I_Q\otimes\rho_C.
\]
Both bounds use the SAME operator \(I_Q\otimes\rho_C\). Thus log monotonicity legitimately gives
\[
\log a\,I
\preceq\log\rho(p)-I_Q\otimes\log\rho_C
\preceq I.
\]
No commutation of \(\rho\) and \(I_Q\otimes\rho_C\) is assumed. The spectral oscillation is at most \(\log(3/p)\). The derivative has trace zero and half trace norm at most 1 because \(\mathcal N'_p=\frac13\sum_a\operatorname{Ad}_{\sigma_a}-\operatorname{id}\) is a difference of two channels. Therefore Jordan decomposition gives
\[
\left|\frac{d}{dp}S(Q\mid C)\right|
\le\log(3/p).
\tag{D20.37}
\]
Two conditional entropies per coherent-information hybrid increment, and the factor two in \(t\), imply
\[
|t_p(\tau)-t_q(\tau)|
\le4n|p-q|\log\frac3{\min(p,q)}
\quad(0<p,q<3/4).
\tag{D20.38}
\]
It is independent of purifier dimension and canonical complement support.

For \(p\in[p_-,p_+]\) and \(q_m=p-\kappa/m\ge p_-/2\), a hypothetical physical bound \(b_m(p)\le2a_m(q_m)+Cm^\beta\) would give
\[
G_m(p)\le8\kappa\log(6/p_-)+C m^\beta.
\]
Thus its explicitly conditional gain tail would be
\[
\boxed{\mathcal T_G(n,p)
\le\frac{8\kappa\log(6/p_-)}n
+\frac{C n^{\beta-1}}{2-2^\beta}.}
\tag{D20.39}
\]
The onset includes \(n\ge2\kappa/p_-\). The physical premise is OPEN. This audits constants; it is not a new \(G\) converse.

## D20.9. Audit of the true-bath synergy and entropy-accumulation scope

The actual pair-12 marginals of the states (D20.23) are \(P\) and \(Q/3\). In the true pair environment, the one-error sector has probability \(2p(1-p)\), independently of the logical bit. Within each \(\{|a0\rangle,|0a\rangle\}\) block the normalized coherence is \(c_0=-1\) or \(c_1=1/3\). The symmetric/antisymmetric measurement therefore has conditional distributions
\[
P(Y|0)=(0,2r,1-2r),\quad
P(Y|1)=(4r/3,2r/3,1-2r),\quad r=p(1-p).
\]
Its accessible bit information is exactly \(r h_2(1/3)\). Each single environment has zero bit information, because every single physical input marginal is \(I/2\). Independent four-spin blocks give at least \(\lfloor n/4\rfloor r h_2(1/3)\) bits in the full true bath, and dephasing the full purifier to the bit label proves the same lower bound for \(I(R:E)\).

This independently verifies C20.3. An unrestricted entropy-accumulation penalty equal to maximal exported bath information is therefore linear for this natural allocation. This is an arbitrary-input statement, not a nearoptimal leakage lower bound. The generalised EAT non-signalling hypothesis must be checked on the actual retained-memory/environment allocation; it is not implied by single-site bath blindness.

## D20.10. Final audit status

Passed: A support repair and summable score schedule; A common-mean drift cancellation with the steered local term retained; B/root positive conditional response measure, total mass, moment/Loewner constraints and joint/marginal measure order; B one-site transport and signed aggregate changing-C repair; C Bob-only and interior continuity constants, conditional buffered tail, actual bath-synergy scope.

New actual negative results: (i) the soft nearoptimal center can have a linear single-test drift, despite logarithmic support cost; (ii) full-R complete-singlet conditional MI grows under IID noise at two interior parameters; (iii) changing only the conditioning block has either sign even on the actual singlet/full-R family, with explicit open parameter neighborhoods and constant-deficit padding.

Not established: an inequality comparing the joint response with an EXTERNALLY reoptimized local response, an effective actual G tail, a new certified capacity interval, or analytic tight R(p). The conditional recurrence/buffer premise remains OPEN.


\clearpage

# Round20 独立审查最终结论

本轮通过的结论包括软局部比较态的支撑修复、共同均值集合的精确漂移消去、固定条件量子响应的正测度表示与联合/自身边缘测度序，以及正噪声区间上的线性输运。完整实际 \(G\) 尾界和最终 tight 单向速率仍未证明。本轮没有新的容量数值端点。

## 1. 已独立核对通过

| 来源 | 已核对结论 | 核查的关键点 |
|--|--|--|
| A20.1 | 软中心缺口、平均散度支撑修复、可求和得分日程 | 不需要得分凹性；可数集合没有逐分支概率除法；尾常数 \(15/4\) 正确 |
| A20.2 | 两个共同均值集合的漂移严格相消 | 不要求软中心驻点；乘积中心留下 \(\Xi\)；第二块被 \(J\) steering 的局部得分必须保留 |
| B与主控 | 正有限响应测度、矩/Hankel/Loewner约束、倒数凹性 | 从同一个非负DPI缺口积分推导，未非法相减两个BKM界 |
| B与主控 | 测度总质量至多 \(3/(2\ln2)\)，Bell 输入取等 | BKM 不超过 RLD，且 \(\rho\preceq4\sigma\)，给出量子记忆维数无关常数 |
| 主控 Section 3 | \(\nu_L=\nu_J+\nu_{B_2}+\nu_{E_2}\) | 同一实际 pencil 的负部分缺口逐点相消；比较的是联合输入自己的边缘 |
| B | 固定条件单站点有限噪声比较 | \(\eta^2/p\) 及 \(\eta^2/(1-p)\) 积分因子正确；不能搬到变化条件系统 |
| B | 变化条件 \(\Gamma\) 的符号账目与整条共同链修复 | 条件互信息链式法则精确望远镜相消；真实新环境只收费一次 |
| C20.1及加强版 | Bob-only hybrid 与内点线性噪声模数 | 只对物理 qubit 条件熵收费；共同 \(I\otimes\rho_C\) 使算子对数比较合法，无需对易 |
| C20.2 | 条件性缓冲尾界 | 内点成本、幂余项分母与起点均正确，见(D20.39)；物理前提仍 OPEN |
| C20.3 | 实际singlet浴协同与EAT范围障碍 | 单浴盲性不推出条件非信号性；所得线性浴信息例子没有近最优声明 |
| 主控中文总述 | O20.9-O20.12与O20.23-O20.31 | 漂移符号、严格区间、padding19/35与尾常数全部通过 |

## 2. 本轮新得到的实际反例

### 2.1 近最优软中心不能当作精确驻点

对所有 \(n=4m\ge256\) 和所有固定 \(0<p\le1/1024\)，实际完整 singlet 存在软中心 \(\beta\)，满足缺口 \(O(n^{-2})\)、\(D_{\max}(\rho\Vert\beta)\le3\log_2(n+1)\)，但单态一阶项满足
\[
-\operatorname{Tr}[(\rho-\beta)H_\beta]\ge n/16.
\]
这里 \(\rho\) 是合法纯态，\(\beta\) 是与真实优化器的混合。全参数解析证明见 D20.2。不需要数值优化器证书。该结果只否定删除单态漂移；共同均值集合中的精确消去仍完全成立。

### 2.2 完整参考、实际A4中的同步噪声CMI增长

对 \(\omega_4=I_{A_4}/2\) 及其完整 purifier \(R\)，令 \(F_R(p)=I(R:B_1\mid B_{234})\)。真实 Pauli 通道下严格认证为
\[
F_R(1/1000)\in
[0.01460359142331330605,0.01460359142331330610],
\]
\[
F_R(1/100)\in
[0.09844719922109553967,0.09844719922109553972].
\]
故后者大于前者六倍。这是两个严格内点的实际完整 singlet 反例，不仅是 \(p=0\) 端点或经典参考类比。

### 2.3 只改变条件系统，实际完整参考下Gamma也有两种符号

同一 \(\omega_4\) 输入中固定 \(Q=B_1\) 的噪声 \(q\)，令其余三粒子噪声从 \(c_0\) 增加至 \(c_1\)，定义 \(\Gamma=F_R(q,c_1)-F_R(q,c_0)\)。

当 \(q=c_0=1/1000,\ c_1=1/100\) 时，
\[
\Gamma\in[0.09738063446538001122,\;0.09738063446538001131].
\]
当 \(q=c_0=11/50,\ c_1=49/200\) 时，
\[
\Gamma\in[-0.00266755493872088692,\;-0.00266755493872088683].
\]

负号在三个参数各自变化小于 \(10^{-6}\) 的显式开邻域内保持。证明使用内点模数给出的 \(140\cdot10^{-6}\) 误差，远小于认证负间隙。未用 \(p=1/5\) 作为任何一般性判据。

### 2.4 近最优范围

上述固定 \(A_4\) 模块可置于精确 \(n-4\) 优化核心旁。由常数删除界，局部全块得分缺口至多19；两块联合版本至多35。完整 purifier 仍保留，独立核心在该 CMI 中严格相消。

缺口只在起点均匀噪声处认证；不是精确优化器，也不保证两个噪声端点都近最优。固定模块贡献 \(O(1)\)，不反驳允许 \(o(n)\) 累计误差、坏分支缺口支付或选择特殊优化器的定理。

## 3. 严格证书与复现

1. derive_singlet_cmi.py：16维实际物理输出、总自旋和pair-spin投影，逐项验证完整谱。
2. derive_full_reference_cmi.py：32维完整R输出的固定有理相似变换，精确谱投影并验证所有噪声多项式系数。
3. certify_singlet_cmi.py：使用显式余项的atanh对数级数及Fraction区间，认证同步噪声增长。
4. certify_conditioning_signs.py：实际有理密度矩阵的特征多项式与Sturm根隔离，再用同样的对数区间认证两种Gamma符号。

四份JSON均all_passed:true。脚本需要numpy和sympy；不依赖浮点优化器。浮点发现阶段的随机探针未作为最终证据或反例保留。

## 4. 尚未通过的决定性桥梁

同输入的局部/联合测度序已经成立；不同外部局部优化器之间没有得到相应测度序。可求和支撑修复、共同均值漂移相消和共同环境只收费一次，都没有自动给出那条外部比较不等式。

因此实际 \(G\) 尾的有效模数仍 OPEN。任何缓冲尾、递推尾和解析 tight 容量声明，都必须明确保留其未证物理前提。本轮反例只否定具体捷径，不否定最终 tight 目标。


# A20 cross-audit record

- Agent D independently checked the score-mixing signs, support/domination bounds, aggregate Donald identity and the `15/4 log_2 e` coefficient in the summable center-cost tail: PASS.
- Agent D independently audited TheoremA20.2 and equationsA20.24-30: PASS. The first-variation terms cancel at a common mean, and the product-center residual has the stated Xi signs. The second local steering credit must be retained.
- A independently checked D's fixed-noise extensive-drift construction: `t(omega_4)>=1-8h_4(p)>=57/64` for `0<p<=1/1024`, hence `a_(4m)>=57(4m)/256`. Pure tests have score zero. A noted the sharper one-sided bound `Psi<=D_A<=3log(n+1)` for the drift lower bound.
- A checked B's raw-Xi noise monotonicity and C's hybrid conditional-entropy/noise-transport signs against the actual Stinespring/receiver degradation identities: consistent. These checks do not supply the unproved gain-tail comparison.
- `verify_soft_center.py` and `verify_common_mean.py` both PASS. The former uses the actual K4 and a parameter in the inherited analytically certified `a4=0` interval; the latter is a generic noncommuting identity check. Neither numerical diagnostic is a full-block proof or a new capacity bound.

OPEN: conditioned quantum-memory comparison, signed cumulative center transport and effective actual G tail.


# B20 independent checks of common interfaces

## Root: same-input joint/marginal positive-measure order

The identity sent by root is correct. In a pure full-reference actual two-block experiment, varying only one physical qubit `Q` in block1 while all other noise is fixed, let `C1=B1 without Q`. The full purifier for the local marginal is `R A2`, which after the actual isometry of block2 is `R B2 E2`. Thus

`F_L(lambda)=I(R B2 E2:Q_lambda|C1)` and
`F_J(lambda)=I(R:Q_lambda|C1 B2)`.

The chain rule first on `B2`, then on `R`, then on `E2` gives

`F_L-F_J=I(B2:Q_lambda|C1)+I(E2:Q_lambda|R C1 B2)`.

Each term is a local attenuation with its own fixed, fully quantum conditioning system, so each has a positive common measure supported in `[-3,1]`. Compact moment determinacy implies `nu_L=nu_J+nu_cross`, with `nu_cross>=0`. The score expansion gives `Xi(lambda)-Xi(0)=2(F_J-F_L)`, with the correct negative sign. This agrees independently with B20.29's monotonicity under increasing actual noise.

Exact scope: the local comparator is the marginal of the SAME input and its full purifier includes the other input; it is not a separately optimized external local code. This order cannot be transferred to an external optimizer without a new center/deficit argument.

## C20.1a: actual positive-noise conditional modular bound

Read `research_round20/scale/PROOFS.md`, Section C20.2a. The proof is valid as stated. Its order bounds share the reference `I_Q tensor rho_C`; commutation is unnecessary because the operator logarithm is monotone. Restriction to `Q tensor supp rho_C` is faithful for positive noise. The derivative of the actual Pauli mixture is a difference of two channel outputs, so its half trace norm is at most one. The bound on conditional log oscillation is `log2(3/u)`.

The resulting `4n delta log2(3/r)` score modulus is correct. The `8n` (rather than a triangle-inequality `16n`) modulus for `G_n` correctly uses that both optimized `a_n` and `b_n` are monotone decreasing under noise. The proof does not invoke rotating canonical bath supports or a reference-dimension continuity bound.

The derivative bound also yields B20.28b for a changing quantum conditioning system. It does not imply a multiplicative CMI relation, nor a block-length gain tail.

## D20 independent checks received

D independently verified B20.11's integrated constants; B20.21-24's full-rank interior-zero witness, including its exact `47/64` input positivity and Pinsker factor; B20.19's sharp mass bound; and B20.25-28's true-fresh-bath signed identity. These are checks of specified formulas, not an audit of an unproved gain-tail claim. Effective actual `G_n` tail remains OPEN.

## Common-bath chain and target-block transport

Root proposed the full target-chain cancellation, independently derived in B20.28c-f. D audited the chain identity, the once-only `2S(F)` bound, the interior `4|C| delta log2(3/r)` bound with no target-chain multiplier, and the target-block lower factor `c_minus^m`. D specifically checked that the strict one-site UPPER factor must not be multiplied: the unchanged part `I(V:Q_-j|C)` prevents this. The two-block order (target block first, conditioning block second) preserves one actual compatible dilation. The theorem does not compare different optimizing inputs and does not prove the physical buffered `b_n` premise.

The executable now also verifies a noncommuting full-rank `2x2x2x2` common-chain example and the target-block lower factor. All floating checks pass; the universal statements rest on the displayed analytic chain-rule proofs.


# Root primary-source index and transfer audit

Read date: 2026-10-22. Searches covered channel comparison/regularization, entropy accumulation, information combining/polarization, noncommutative statistical mechanics, entropy production and mathematical optimization. This is a focused cross-field search, not an exhaustive bibliometric survey. Sources discovered only by abstract are not used as theorem premises. Applications proved in the Round20 notes do not assert literature priority.

## R-L1: positive integral for relative entropy

Péter E. Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum7,1102(2023), arXiv:2208.12194v4.
https://arxiv.org/html/2208.12194v4

Actually opened the primary full HTML and the normalized-state formula in the introduction and Section4/Theorem6. Root retrieval . The input pair's common support and normalization are essential. The integral is applied to a nonnegative trace-negative-part DATA-PROCESSING DEFECT; it is not obtained by subtracting unrelated one-sided metric estimates. Root and B independently derived the compact response measure; D independently checked it.

## R-L2: skew/telescopic support regularization

Koenraad M. R. Audenaert, *Quantum Skew Divergence*, arXiv:1304.5935v2.
https://arxiv.org/html/1304.5935v2

Primary full text opened (), including the normalized skew center and bounded divergence. This is the known source of the elementary support regularization. Round20 combines it with the optimized tilted score, actual countable branch ensembles and a summable per-length schedule. It does not imply nearoptimal stationarity; D's actual example excludes that inference.

## R-L3: latest conditional/reference coefficient distinctions checked

Christoph Hirche, Ian George, Theshani Nuradha, Mark M. Wilde, *Conditional contraction coefficients and their applications to quantum networks*, arXiv:2608.27171v1.
https://arxiv.org/html/2608.27171v1

Root opened full2604-line primary HTML (); A/B additionally read the definitions, Theorem1/Corollary1 and Section4 tensorization hypotheses. The source distinguishes complete and conditional coefficients and product-reference/stabilized tensorization. Its quantum reference is not processed in the channel comparison. It does not evaluate the actual conditional coefficient of K_n or control independently reoptimized centers.

## R-L4: generalized depolarization and complete index

Li Gao and Long Zhao, *Tight Entropy Contraction of Generalized Quantum Depolarization*, arXiv:2608.19685v1.
https://arxiv.org/html/2608.19685v1

Root opened full896-line primary HTML (), Proposition1.1 and the fixed-point formulation; B read the detailed ratio/index/tensor-stability theorems. The complete index is consistent with the local qubit constant4. A bound for D(rho||E rho) cannot simply be subtracted from another bound to control conditional mutual information or our signed score.

## R-L5: single-letter relative-entropy chain and state-dependent partitions

Giulio Gasbarri and Matt Hoogsteder-Riera, *Single-letter Chain Rule for Quantum Relative Entropy*, arXiv:2510.16918v1.
https://arxiv.org/html/2510.16918v1

Root read Theorem1 and proof, Eqs19-31 and the stated limitations (, ). Its state-dependent POVM partitions resemble actual Bayesian partners. For our purposes the relevant bound also follows directly from a flagged-state relative-entropy data-processing argument. It upper bounds one output divergence by an input/classical term plus average branch divergence. It supplies no order for the signed difference of receiver and complement divergences. Several introductory recovery formulas appear typographically inconsistent; no such formula is imported. The theorem is not used as an essential premise.

## R-L6: entropy accumulation, current limitations

Tony Metger, Omar Fawzi, David Sutter, Renato Renner, *Generalised entropy accumulation*, arXiv:2203.04989v2.
https://arxiv.org/html/2203.04989v2

Lewis Wooltorton, Peter Brown, Omar Fawzi, *Chain rules for conditional entropies in quantum cryptography: limitations and improvements*, arXiv:2605.29787v1.
https://arxiv.org/html/2605.29787v1

Root read the second source's setup, survey and failure of a natural strengthened chain rule (, ); C read exact EAT non-signaling/trusted-product-marginal assumptions. The references concern specific channel/side-information allocations. The actual A4 same-error-shell environment witness demonstrates why single-site blindness is insufficient to establish these assumptions. We do not claim EAT can never be adapted to the optimized family.

## R-L7: mathematical optimization beyond the original field

Kerry He, James Saunderson, Hamza Fawzi, *Interior Point Methods for Structured Quantum Relative Entropy Optimization Problems*, arXiv:2407.00241v3.
https://arxiv.org/html/2407.00241v3

Root read the primary full text's Corollary1.3, compatibility definitions/lemmas in Section3.1, and conditional-entropy Hessian example (, ). This is a useful source for rigorous convex optimization of genuine conditional-entropy/relative-entropy primitives, including singular images and facial reduction. The target tilted-score optimization is a signed, generally nonconcave entropy combination; a convex primitive solver does not automatically certify it globally. No barrier theorem is promoted to a G-tail inequality.

## R-L8: quantum Blackwell order, exact hypothesis boundary

Francesco Buscemi, *Degradable channels, less noisy channels, and quantum statistical morphisms: an equivalence relation*, arXiv:1511.08893v2.
https://arxiv.org/html/1511.08893v2

Root had read Corollary4's complete guessing/conditional-min-entropy condition before this round (retrieval ). It is stronger than an optimized-mean Umegaki inequality. This scope distinction is retained in Round20. No new claim is made that the actual channel is degradable.

## Additional triage, no imported theorem

Searches also identified quantum polar coding/alignment (1201.2906,1411.7925), low-noise capacity(1705.04335), max-Rains amortization(1709.04907), capacity extensions(1912.00931,1911.01977), and the complementary capacity of depolarization(1510.01366). These are known-achievability/upper-bound or structural directions, not established closure of our optimized gain. The polar schemes' symmetric coherent-information rate is not the unknown all-input regularized capacity. Existing extension or entanglement measures may have a method gap; their computability does not imply tightness for G.

The branch-specific LITERATURE.md files provide further theorem locations, versions, and applicability checks, including Winter, Leung-Smith, BKM/recovery, information combining, noncommutative tensorization and quantum Blahut-Arimoto. Failed full-text retrievals are expressly marked as discovery only. None is cited as evidence of a theorem not read.


# A20 primary literature and transfer checks

Read on 2026-10-22. Every source below is primary. All novel-to-this-round applications are proved directly in PROOFS.md; no literature priority claim is made.

## 1. Audenaert: skew/telescopic regularization

- Koenraad M. R. Audenaert, *Quantum Skew Divergence*, J. Math. Phys.55,112202(2014), arXiv:1304.5935v2.
- Full primary text: https://arxiv.org/html/1304.5935v2 ; retrieved as ``. Read Section3, Definition1 and Theorem1, and the operator-log/BKM definitions in Section4. Earlier related source: *Telescopic Relative Entropy*, arXiv:1102.3040v2, https://arxiv.org/html/1102.3040v2 (``).
- The skew center is `q rho+(1-q)alpha`; its rho-relative entropy is bounded by `-log q` even for incompatible original supports. This is a standard support-regularization device. Our additional use is its combination with an external tilted-score optimizer, weighted actual branch ensembles, and a summable choice of q across lengths. The source alone does not tensorize a receiver-minus-environment inequality or supply a gain-tail theorem.

## 2. Belzig, Gao, Smith, Wu: relative BKM comparison

- *Reverse-type Data Processing Inequality*, Commun.Math.Phys.406,295(2025), arXiv:2411.19890v3.
- Primary full text https://arxiv.org/html/2411.19890v3 ; ``, ``, ``. Read Section4.1, Lemmas4.1-4.2, Section4.2, Lemma4.3 and its warning, and the depolarizing formulas in Section5.1.
- Lemma4.1 compares relative-entropy inequalities with their BKM quadratic forms only when the inequalities hold along every relevant center/direction. Lemma4.2 gives the inverse metric order under state domination. Section4.2 explicitly warns that CP map order alone does not imply positive semidefinite order of the corresponding quadratic-form operators. Those facts explain why our polynomial domination of rho by beta does not automatically transplant exact optimizer-centered inequalities. Their qubit formulas also do not directly treat a full singlet code with conditional quantum memory.

## 3. Schumacher-Westmoreland / inherited optimizer dictionary

- *Relative entropy in quantum information theory*, arXiv:quant-ph/0004045, https://arxiv.org/abs/quant-ph/0004045 . Inherited R19 bridge/LITERATURE.md identifies Section6 equations70-77 as the coherent-information relative-entropy optimizer analysis.
- We do not claim a new optimization principle: A20.21 is a direct entropy expansion. Our task is to keep the drift when the comparator is merely nearoptimal, rather than replacing it by exact stationarity. The actual-domain failure of such a replacement is proved independently by audit branch D.

## 4. Recent discovery, not an imported theorem

- Search found Christoph Hirche, *Quantum estimation, channel orders, and private capacity*, arXiv:2610.03706 (2026-10-02), abstract retrieved in ``.
- Abstract suggests complete measured-chi-square / relative-entropy comparisons and activation obstructions, potentially relevant to quantum-memory amplification. Full PDF/HTML requests were disabled (``, ``, ``); no theorem from this paper is used. Root was notified of this discovery and access limitation.

## 5. Conditional contraction and tensorization: exact hypothesis distinction

- Hirche, George, Nuradha, Wilde, *Conditional contraction coefficients and their applications to quantum networks*, arXiv:2608.27171v1, https://arxiv.org/html/2608.27171v1 . Read Sections3.5 and4.1-4.2, Proposition6, Theorems4-5, and the stated counterexample scopes in Corollary11/AppendixC. Retrieved as ``, ``–``.
- Ordinary fixed-center SDPI needs an extra mutual-information correlation coefficient for tensorization. Product-reference contraction tensorizes (Theorem4). Stabilized conditional/CMI contraction tensorizes for fixed product full reference/input means (Theorem5). The optimizer-support dictionary provides neither stronger hypothesis automatically. These distinctions identify the missing amplification, rather than establish it for K_n.
- Search also discovered Cao, arXiv:2608.13204, and Gao-Zhao, arXiv:2608.19685. Their full requested pages were disabled; no theorem is imported directly from those papers. The Hirche et al. full primary text itself states the relevant ordinary tensorization failure and contrasts the coefficient definitions.

## Transfer summary

Support repair: standard skew divergence plus our explicit tilted-score and aggregate-ensemble proof.

Nearoptimality accuracy: explicit and summable, all actual p without a numerical criterion.

Remaining transfer gap: a controlled first-variation/conditional quantum-memory inequality. Neither skew regularization nor ordinary BKM map comparison proves it.


# B20 primary-source reading and transfer limits

Read on 2026-10-22. This is a branch-specific primary-source list, not a claim of exhaustive coverage. The mathematical propositions in PROOFS.md are independently derived; no literature priority is asserted. Search-discovered abstracts are separated from the full statements used.

## 1. Frenkel: the integral used in the proof

P. E. Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum **7**, 1102 (2023), https://doi.org/10.22331/q-2023-09-07-1102 ; arXiv:2208.12194v4, https://arxiv.org/pdf/2208.12194 .

Actually read: the PDF introduction, Section 4/Theorem 6 integral formula and its normalized-state version, and the positive-map monotonicity discussion. Browser retrieval `` supplies the complete 16-page primary PDF; `` is the journal's official page.

Used content: the exact negative-part integral for relative entropy, applicable to normalized states, and positivity of the trace-negative-part defect for a trace-preserving positive map. These give a positive scalar measure for the whole DPI defect, rather than an invalid subtraction of independently bounded BKM terms. Every bit conversion carries `1/ln2`.

Limit: the reference pair and the linear pencil must be shared across the noise levels. Changing a quantum conditioning system changes the pair, so this source alone gives no comparison between two such measures.

## 2. Belzig-Gao-Smith-Wu: relative expansion and its complete-memory caveat

P. Belzig, L. Gao, G. Smith, P. Wu, *Reverse-type Data Processing Inequality*, arXiv:2411.19890v2, https://arxiv.org/html/2411.19890v2 ; subsequently Communications in Mathematical Physics **406**, 295 (2025).

Actually read: Sections 2.2, 4.1 (BKM comparison), 5.1 (Propositions 5.1-5.2 for depolarizing channels), and Section 7's discussion of complete relative expansion. Primary HTML ``, targeted retrievals ``, ``, ``.

Used insight: a reverse comparison can be useful after a positive noise buffer, even though an unbuffered expansion coefficient may vanish. The ordinary qubit formulas do not silently apply to arbitrary quantum reference or conditioning systems. The complete question identified in this 2024 version is not described as still unresolved in October 2026 without checking later work.

Limit: BKM order for each of two relative entropies does not imply order for their difference. B20 uses Frenkel's nonnegative defect kernel to avoid this gap.

## 3. Hirche-George-Nuradha-Wilde: current conditional coefficient framework

C. Hirche, I. George, T. Nuradha, M. M. Wilde, *Conditional contraction coefficients and their applications to quantum networks*, arXiv:2608.27171v1 (27 August 2026), https://arxiv.org/html/2608.27171v1 .

Actually read: Section 2.2's subtract-reference divergence coefficients; Definition 5, Eqs. (2.46)-(2.49) for complete and conditional relative expansion; Theorem 1, Eqs. (3.14)-(3.24) and its rare-ensemble proof; Corollary 1 identifying the conditional relative-entropy and quantum-CMI coefficients; Section 3.6's relative coefficients; Section 4's distinctions between tensorization constants. Primary full HTML ``; exact theorem retrieval `` and relative-coefficient retrieval ``.

Used insight: the correct objects subtract the distinguishability stored in an untouched quantum reference. This is exactly the kind of distinction needed between ordinary, complete and conditional information comparisons. Their Theorem 1 shows how a family of binary ensembles at one fixed mean encodes relative-entropy comparison on that mean's support.

Limit: its conditioning reference is not processed by the channel being compared. It does not permit replacing `C` by `C_p` while keeping the same contraction constant; B20.6 demonstrates the failure explicitly. The theorem also does not change an optimizing center to an independently chosen local optimizer for free. The general framework alone does not evaluate the coefficient for the actual `K_n` or control `G_n`.

## 4. Gao-Zhao: tight fixed-point entropy contraction, not a signed-gap theorem

L. Gao, L. Zhao, *Tight Entropy Contraction of Generalized Quantum Depolarization*, arXiv:2608.19685v1 (20 August 2026), https://arxiv.org/html/2608.19685v1 .

Actually read: Proposition 1.1; Section 2, including Proposition 2.3's entropy ratio bounds and its hockey-stick/BKM proofs; Theorem 1.2 and the complete-index/tensor-stability discussion. Primary full HTML ``, detailed Section 2 retrieval ``.

Used insight: the complete index is the natural dimension parameter for a local conditional expectation. For a qubit replacer it is `4`, independently of the external quantum memory. This matches the support `[-3,1]` of B20's common response measure. Hockey-stick representations allow preserving nonnegative defect structure, while direct scalar or BKM comparisons may not.

Limit: the source compares `D(rho||E rho)` and its noisy version. Two such entropy-contraction inequalities cannot be subtracted to establish a CMI or the joint/local gain comparison. The scalar complete-index estimates alone are not a capacity converse.

## 5. Beigi-Hirche-Tomamichel: change of reference in the new f-divergences

S. Beigi, C. Hirche, M. Tomamichel, *Some properties and applications of the new quantum f-divergences*, arXiv:2501.03799v1, https://arxiv.org/pdf/2501.03799 .

Actually read: Sections 2.2-2.3, including the hockey-stick definition (2.1), relative entropy special case (2.3), derivative Theorems 2.1-2.2, and the change-of-reference expression (2.16). Full primary PDF ``.

Used insight: a single linear interpolation admits compatible integral kernels for all interpolation parameters and their derivatives. This supports seeking multi-point response constraints rather than independently optimizing scalar values at different noise strengths.

Limit: these are the new hockey-stick divergences, not arbitrary Petz or Belavkin-Staszewski divergences. No exchange of definitions is made. A response representation does not itself compare optimized code spaces.

## 6. LaRacuente-Smith: why the zero-noise endpoint is exceptional

N. LaRacuente, G. Smith, *Information Fragility or Robustness Under Quantum Channels*, arXiv:2312.17450v1, https://arxiv.org/pdf/2312.17450 ; current journal version: Communications in Mathematical Physics **407**, 237 (27 September 2026), https://doi.org/10.1007/s00220-026-05754-7 .

Actually read: the primary v1 PDF introduction and Theorems 1.1-1.2; the journal primary page's updated statement of the fragility theorem. Primary PDF ``, current official journal retrieval ``.

Used insight: arbitrarily weak noise can destroy an unbounded fraction of mutual information for some states. Hence one must not extrapolate a positive buffered reverse coefficient to a uniform noiseless coefficient. B20.11 explicitly degenerates as the initial noise goes to zero.

Limit: fragility of all input states does not refute a theorem restricted to actual optimized singlet states. Our interior-zero witness is a separate, elementary conditioned-information obstruction, with its own declared domain.

## 7. Gao-Li-Marvian-Rouze: metric recovery and its limits

L. Gao, H. Li, I. Marvian, C. Rouze, *Sufficient statistic and recoverability via Quantum Fisher Information metrics*, arXiv:2302.02341v1, https://arxiv.org/pdf/2302.02341 .

Actually read: the primary PDF's abstract, Sections 1.1-1.3, the distinction between SLD and regular metrics, and the stated approximate recovery program; primary PDF ``.

Used insight: equality or approximate preservation in a suitable monotone metric can have recovery content, whereas SLD preservation alone need not. This suggests examining the kernel of a true DPI defect rather than just a small unweighted commutator.

Limit: no dimension-free support/center-change estimate for our optimized conditional family is obtained simply by invoking this source. The present B20 theorems use no unproved recovery upgrade.

## 8. Exploratory leads not used as proof premises

Hirche-Reeb, *Bounds on Information Combining With Quantum Side Information*, arXiv:1706.09752; Koenig-Smith, *Limits on classical communication from quantum entropy power inequalities*, arXiv:1205.3407; Leditzky-Leung-Smith, *Quantum and private capacities of low-noise channels*, arXiv:1705.04335. Primary abstract/results were searched and read at the scope needed to identify these directions. They motivate quantum information combining, entropy production/Fisher information and noise-buffer analysis. We do not assert that the bosonic EPI, binary classical-quantum combining, or a low-noise leading-order capacity statement applies to arbitrary complete singlet inputs at a fixed nonzero depolarizing probability.

## Cross-round relation

The differential inequality (B20.12) is inherited from `research_round15/response/PROOFS.md`, B1-B3, which already used Frenkel's positive DPI-defect kernel. The finite factor comparison is not counted twice as a new mechanism. The genuinely stronger structure retained here is one common nonnegative measure and its multi-point/moment restrictions, together with a sharp diagnosis of which change of conditioning destroys it and an exact true-bath repair.


# C20 primary literature: statements actually checked and transfer limits

The following are primary research sources inspected during this branch. Search results and abstracts were used only to triage; the stated theorem locations below were opened in the full HTML. Date: 2026-10-22. No literature-priority claim is made for the C20 continuity application.

| Key | Source and exact version read | Material checked | Actual use and limitation |
|--|--|--|--|
| C-L1 | Andreas Winter, *Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints*, [arXiv:1507.07775v6](https://arxiv.org/html/1507.07775v6) | Section II, Lemma2, including its trace-distance convention and proof | Supplies `2 eps log d+(1+eps)h2(eps/(1+eps))`, independent of conditioning dimension. We apply it twice per Bob qubit. This is continuity, not a quantum-memory receiver/bath ordering. |
| C-L2 | Debbie Leung and Graeme Smith, *Continuity of quantum channel capacities*, [arXiv:0810.4931v2](https://arxiv.org/html/0810.4931v2) | Section III, Theorem11 and hybrid proof; capacity discussion | Supplies the structural hybrid idea: consecutive states have a common marginal after tracing the one changed output. Our sharper constants use C-L1. Continuity in noise does not imply effective convergence in block length. |
| C-L3 | Tony Metger, Omar Fawzi, David Sutter, Renato Renner, *Generalised entropy accumulation*, [arXiv:2203.04989v2](https://arxiv.org/html/2203.04989v2) | Theorem3.1, Lemmas3.5-3.6, Theorem4.1 and stated non-signaling factorization | Entropy accumulation requires that updated side information be obtainable from the old side information without retained memory. C20's actual pair witness violates the natural bath/memory allocation. Removing channel-divergence regularization in Lemma3.5 uses a replacer-map structure; it is not a theorem for arbitrary signed entropy combinations. |
| C-L4 | Lewis Wooltorton, Peter Brown, Omar Fawzi, *Chain rules for conditional entropies in quantum cryptography: limitations and improvements*, [arXiv:2605.29787v1](https://arxiv.org/html/2605.29787v1) | Sections2.2-2.4, 3.3-3.6, Eq18, Section4.1 counterexample and Section4.2 setup | Recent structured comparison of chain-rule hypotheses. Eq18's trusted marginal is a specified product state, not just two fixed separate marginals. Its strengthened DI chain rule has a classical fresh side-information restriction. Neither directly controls `2Ic-S` on arbitrary full-singlet inputs. Its classical counterexample warns against replacing an unoptimized rightmost Rényi entropy by an optimized one. |
| C-L5 | Graeme Smith and Peixue Wu, *Additivity of quantum capacities in simple non-degradable quantum channels*, [arXiv:2409.03927v2](https://arxiv.org/html/2409.03927v2) | DefinitionII.1, PropositionII.2 and proof, SectionIV.2-IV.3 scope | Provides exact distinctions among informational degradability, complete conditional ordering and less-noisy conditions. Additivity of ordinary coherent information under these hypotheses does not automatically imply additivity of the tilted score. Part of the mixture-family analysis is explicitly contingent on a reverse-DPI conjecture; it was not imported as a proved fact. |
| C-L6 | Navneeth Ramakrishnan, Raban Iten, Volkher B. Scholz, Mario Berta, *Computing Quantum Channel Capacities*, [arXiv:1905.01286v4](https://arxiv.org/html/1905.01286v4) | PropositionIII.5 termination criterion; SectionVI, Eqs65-72 | Rigorous Blahut-Arimoto certification uses a global divergence-order hypothesis. An optimizer-centered first-variation identity at one support is insufficient. This branch therefore does not claim a global BA certificate for actual `a_n` from stationarity alone. |
| C-L7 | Ivan Bardet, Angela Capel, Cambyse Rouze, *Approximate tensorization of the relative entropy for noncommuting conditional expectations*, [arXiv:2001.07981v3](https://arxiv.org/html/2001.07981v3) | Abstract; Theorem3 and discussion immediately following it, and Section6 summary | Statistical-mechanics route controls relative entropy to algebraic conditional expectations, with overlap/clustering constants. The actual full bath and a buffered optimizing center do not automatically provide that conditional-expectation structure. A large enough support does not establish modular invariance or clustering. No theorem from this source is used in a C20 proof. |

Additional triage: Leditzky-Leung-Smith, [arXiv:1705.04335v3](https://arxiv.org/html/1705.04335v3), *Quantum and private capacities of low-noise channels*. Abstract and introduction were checked; this establishes leading small-noise behavior, not a fixed-positive-noise block-length convergence modulus. It is not used as an all-block theorem in this branch.

## Portable distinction between established tools and present deductions

- Established tools: Winter continuity, the Leung-Smith hybrid method, and the exact hypotheses of the cited EAT/less-noisy results.
- Present application: the tilted-score noise modulus, monotonicity-improved G modulus, and all constants in the conditional buffered-tail interface. The sharper positive-noise linear modulus is proved directly using actual depolarizing output domination and a bounded conditional modular logarithm; it does not require importing a quantitative stationarity theorem.
- Actual physical calibration: the two orthogonal A4 singlets and one-error position-parity bath measurement, building on Round19's true pair bath formula. The independent-block extensive conditional-information consequence is proved explicitly in C20.
- OPEN physical premise: a comparison such as `b_n(p)<=2a_n(p-kappa/n)+C n^beta`, or another noncircular cumulative actual-G budget. None of these sources establishes that premise for the full actual K_n family.


# D20 primary literature and exact applicability

This is a scope audit, not a priority claim. Primary texts were opened during this round. Broad searches covered channel amortization, squashed entanglement, relative expansion coefficients, conditional information, and recoverability. Abstract-only sources are identified explicitly below.

## 1. Frenkel: integral formulas and positive-map data processing

Péter E. Frenkel, Integral formula for quantum relative entropy implies data processing inequality, Quantum 7, 1102 (2023), arXiv:2208.12194v4.

Primary full text: https://arxiv.org/html/2208.12194v4 .

Actually read: Theorem 6 and its support argument (HTML lines 220-234); Lemma 8 on negative-part contraction (295-317); Theorem 7 on higher entropy derivatives (239 onward).

Used: the exact integral with kernel 1/(|t|(t-1)^2), together with negativity contraction under a positive trace-preserving map. The positive compact measure and common-pencil order in D20.4 are derived applications. The theorem does not compare changing quantum conditioning systems or optimizing centers. No entropy approximation replaces the true bath.

Root citation handles if needed after reopening: , , . A failed HTML attempt is not evidence.

## 2. Iyer-Wu-Belzig-Smith: relative expansion coefficients

Shreyas Iyer, Peixue Wu, Paula Belzig, Graeme Smith, Quantum f-divergences and Their Local Behaviour: An Analysis via Relative Expansion Coefficients, arXiv:2510.06183v2 (2025).

Primary full text: https://arxiv.org/html/2510.06183v2 .

Actually read: Section 3, especially Theorem 3.3 and its support construction (266-293); Section 4.2, Eq. (13) and Theorem 4.2 (368-421).

Relevant lesson: unrestricted reverse-DPI expansion can vanish for nonunitary channels, while restricted image classes and appropriate integral metric relations can be meaningful. Their pair-of-channel expansion statements do not automatically control a DIFFERENCE of conditional entropy metrics, a state-dependent new center, or the physically generated full-reference family. Our soft-center drift theorem is an independent actual-channel demonstration of one such missing step.

The HTML Eq. (15) displays a kappa_max label while the following definition says kappa_BKM; the audit does not rely on that label. It uses only the unambiguous integral identity and theorem scope. Abstract findings alone are not used as a new converse.

Retrieved handles: , , , .

## 3. Kaur-Wilde: amortization and a genuine telescoping architecture

Eneet Kaur and Mark M. Wilde, Amortized entanglement of a quantum channel and approximately teleportation-simulable channels, J. Phys. A 51, 035303 (2018), arXiv:1707.07721v3.

Primary full text: https://arxiv.org/html/1707.07721v3 .

Actually read: Definition 1 (Eqs. 2.1 onward), Proposition 6 and its intermediate-state proof (179-196), and Theorem 12 on continuity (273-292).

Useful structure: adding and subtracting ONE compatible intermediate resource term gives amortized subadditivity; its continuity proof separates unchanged memory from a finite output. This motivates auditing whether a proposed G potential truly telescopes. Their entanglement measures are LOCC monotones and have their own optimizations. The tilted score t=2Ic-S is not an entanglement measure, so Proposition 6 cannot simply be applied to it.

Retrieved handles: , , .

## 4. Takeoka-Guha-Wilde: squashed channel entanglement

Masahiro Takeoka, Saikat Guha, Mark M. Wilde, The squashed entanglement of a quantum channel, IEEE Trans. Inf. Theory 60, 4987-4998 (2014), arXiv:1310.0129v3.

Resolved primary page: https://arxiv.org/abs/1310.0129 . Only its abstract was available in this audit; attempted HTML full text failed. The additivity and two-way-capacity application are therefore used only to identify a possible literature direction, not as an imported theorem in a new derivation. The later Kaur-Wilde full text explicitly explains the squashed-entanglement amortization collapse in its Section 2.1.

Scope: a two-way entanglement upper bound does not identify our one-way tight rate or make the t-score additive.

Retrieved handle: .

## 5. Historical results actually rechecked locally

R19 audit/FINAL_AUDIT.md and bridge/PROOFS.md: full-reference stopped instrument, constant deletion 8/16, product correlation identity, rare-branch and optimizing-support qualifications. Their previous no-gos are used as inherited results, not relabeled as R20 discoveries.

R15 response/PROOFS.md B1-B3: the exact forward/reverse DPI-defect comparison, complete physical Pauli sandwich, and conditional production constants. D20 independently integrates the constants and verifies the newer positive-measure approach.

## 6. What the search did not establish

No source found or read here provides the missing externally reoptimized physical conditional comparison with a summable scale budget. This is not a claim of absence from the entire literature. No new literature result is claimed to solve depolarizing quantum capacity.
