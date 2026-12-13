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
|---|---|---|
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
