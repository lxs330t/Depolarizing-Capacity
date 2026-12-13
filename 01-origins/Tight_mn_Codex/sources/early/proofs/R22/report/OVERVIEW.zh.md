# 第二十二轮：结论、推导主线与未闭合的命题

**本轮没有闭合固定正噪声下的实际 $G_n$ 有效尾界，因此没有得到最终 tight $\sup m/n$，也没有产生新的已认证最优容量区间。** 本轮完成的是三项相互连接的结构性推进：真实历史核的支撑奇异性分析；保留真实加权噪声的共同边界表示；将一个明确的局部物理估计转成全尾界的定量定理。同时得到了针对若干候选证明接口的实际信道反例。以下所有“条件闭合”都明确保留尚未证明的条件。

## O22.1 问题约定及必须完成的任务

所有熵与相对熵用 bit，只有 `ln` 表示自然对数。物理噪声参数 $p$ 是非恒等 Pauli 的总概率：
\[
 \mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}
 \operatorname{Ad}_{\sigma_a},\qquad \eta_p=1-\frac{4p}{3}.
 \tag{O22.1}
\]
主任务在预先指定的紧区间 $I\Subset(0,1/4)$ 上讨论；个别更窄区间上的结果会注明。单点数值不充当参数一致证明。

偶数 $n$ 的输入是完整物理 singlet 空间
\[
 A_n=M_{n,0},\qquad
 d_n=\frac{1}{n/2+1}\binom n{n/2},\qquad
 K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
 \tag{O22.2}
\]
$R$ 是输入的完整纯化参考；$E$ 是实际完整噪声环境，包含 Pauli 标签之间的相干、相位与全部重数。最小环境坐标只允许通过同一个固定支撑等距变换使用，不能删除信息。$A_n\otimes A_n$ 与 $A_{2n}$ 严格区分。

沿用单向 Alice 到 Bob LOCC、渐近消失误差的操作归约，定义
\[
 \begin{aligned}
 t_K(\rho)&=2S(K\rho)-2S(K^c\rho)-S(\rho)\\
 &=S(\rho)-2I(R:E),\\
 a_n&=\max_{\rho\text{ on }A_n}t_K(\rho),\\
 b_n&=\max_{\tau\text{ on }A_n\otimes A_n}t_{K\otimes K}(\tau),\\
 G_n&=b_n-2a_n\ge0,\qquad f_n=a_{2n}-b_n\ge0.
 \end{aligned}
 \tag{O22.3}
\]
此前的操作识别及尾恒等式作为继承接口：
\[
 R_\to(p)=Q(\mathcal N_p)=\lim_{n\to\infty}a_n/n,
 \qquad R_\to-a_n/n=T_G(n,p)+T_f(n,p),
 \tag{O22.4}
\]
\[
 T_G(n,p)=\sum_{j\ge0}\frac{G_{2^jn}(p)}{2^{j+1}n},\qquad
 T_f(n,p)=\sum_{j\ge0}\frac{f_{2^jn}(p)}{2^{j+1}n}.
 \tag{O22.5}
\]
$T_f$ 已有显式 $O(\sqrt{\log n/n})$ 上界；$T_G\to0$ 已定性成立。我们要补的是有效且实际适用的 $\epsilon_G(n,p)\to0$，不是再证明一个形式上等价的表示。此前的常数成本 reduction、融合误差和 Gaussian 误差不重计为本轮新结论。

## O22.2 文献迁移的实际收获与边界

本轮围绕五组原始文献工作：Deng–Hani–Ma 的长时间硬球历史切割及 Deng–Hani 的波动动力学部分展开；Gao–Rouze 的 complete 熵衰减；Kato–Kuwahara 的 quantum belief-propagation；Fawzi–Renner、通用恢复映射与 Winter 的维数受控连续性；短接正算子的 Schur 补结构及熵在秩边界的扰动。

可迁移的核心操作是：保留边界变量再分组，先用真实权重重求和，再估计局部误差；把辅助晚时间交给熵衰减，集中研究早时间的带符号比较。硬球中的稀薄参数、小 cumulant 初值及可积碰撞增益，并不是我们量子优化器自动具备的性质。因此没有把其 cutting algorithm 的成功本身当成量子 converse。

一项必要的文献更正：arXiv:2504.02235v2 的现标题为 *Clustering of Conditional Mutual Information via Quantum Belief-Propagation Channels*；一般 CMI 绝对展开不收敛的论述是 **Conjecture 3**。相关 BP 定理还要求相应 Gibbs/局域更新假设。我们的实际优化态没有被证明满足这些假设。本轮使用其恢复思路，另行证明适用于二值真实历史旗标的界。

文献中“存在高保真恢复”和“给定一个准确恢复可上界 CMI”也分别处理：前者来自恢复定理，后者可直接由数据处理与条件熵连续性证明。不能倒置一个单向不等式。每篇文献的读取位置、使用的命题与未满足假设见后附索引与各分支文献表。

## O22.3 为什么两个稀有事件仍能产生一阶历史核

令真实物理 swap 的稀有混合为
\[
 M_e(q)=(1-q)\mathrm{id}+q\operatorname{Ad}_{S_e}.
\]
对两个事件定义有序混合差
\[
 \Gamma_{ef}(q;\rho)=t(M_e(q)M_f(q)\rho)
 -t(M_e(q)\rho)-t(M_f(q)\rho)+t(\rho).
 \tag{O22.6}
\]
若两 swap 交换，则它恰好是实际历史 CMI 的带符号组合
\[
 \Gamma_{ef}=Q_A+2Q_E-2Q_B,\qquad Q_X=I(H_e:H_f\mid X).
 \tag{O22.7}
\]
不能由两事件共同出现的概率 $q^2$ 推断 $\Gamma=O(q^2)$。

精确原因如下。对任意固定有限维正解析路径
\[
 Z(q)=\rho+qD+O(q^2),\quad P=\operatorname{supp}\rho,\quad
 C=(I-P)D(I-P)\succeq0,
\]
零特征值首先变成 $qc_i+O(q^2)$，贡献
$qc_i\log_2(1/q)-qc_i\log_2c_i+o(q)$。原正特征值则按通常导数变化。因此
\[
 \begin{aligned}
 S(Z(q))=S(\rho)&+q\operatorname{Tr}C\log_2(1/q)\\
 &+q\left[-\operatorname{Tr}C\log_2C
 -\operatorname{Tr}PDP(\log_2\rho_P+I/\ln2)\right]+o(q).
 \end{aligned}
 \tag{O22.8}
\]
记 $C_{X,e}$、$C_{X,f}$ 为事件分别送入 $K_X(\rho)$ 原零支撑的正矩阵，$H(C)=-\operatorname{Tr}C\log_2C$，并定义
\[
 \Omega(C,D)=H(C)+H(D)-H(C+D).
\]
代入 (O22.6)，$q\log q$ 项与正支撑上的线性项消去，留下
\[
 \boxed{\lim_{q\downarrow0}\Gamma_{ef}(q;\rho)/q
 =\Omega_A+2\Omega_E-2\Omega_B.}
 \tag{O22.9}
\]
其物理意义并非抽象类比。若 $m=\operatorname{Tr}(C+D)$，则
\[
 \Omega(C,D)=mH(J|Z)_{(|e\rangle\langle e|\otimes C+
 |f\rangle\langle f|\otimes D)/m}\ge0.
 \tag{O22.10}
\]
它是新占据支撑中“究竟是哪一个事件造成”的来源模糊。实际 Bob 输出在 $p>0$ 时总满秩，故 $\Omega_B=0$。完整 $A_4$ 中两个不相交的 swap $S_{12},S_{34}$ 在逻辑基下都是 $\operatorname{diag}(-1,1)$。取 $\psi_\pm=(0_L\pm1_L)/\sqrt2$，便得到
\[
 \lim_{q\downarrow0}\Gamma_{12,34}(q;\psi_+)/q
 =2+4c_E,\qquad c_E\ge(4p/3)^4>0.
 \tag{O22.11}
\]
在此前已证的 $p\in[63/256,1/4)$ 上，$a_4=0$，所以起始纯态还是精确局部全局最优态。本轮另证：实际均匀 Poisson shuffle 的两层核也有正的一阶项，不只是特选历史的现象。完整推导见 B22.1–3、R22.1–4、D22.6。

这些都是固定块长的边界渐近；没有对增长块长声称统一的 $o(q)$。用微小满秩混合消除零特征值，会改变先取哪个极限，不能据此直接获得统一 Taylor 界。

## O22.4 真实环境的新支撑由 shorted Choi 核精确决定

满 Choi 秩信道的完整补信道，在最小公共支撑坐标中可写为
\[
 K^c(X)=T^\dagger(I_B\otimes X)T,\qquad
 H=TT^\dagger=\overline{J_K}>0,
 \qquad\operatorname{Tr}_BH=I_A.
 \tag{O22.12}
\]
设输入已占据 $P$，未占据 $Q=I-P$。矩阵
\[
 S_Q=(\iota_Q^\dagger H^{-1}\iota_Q)^{-1}
 =H_{QQ}-H_{QP}H_{PP}^{-1}H_{PQ}
 \tag{O22.13}
\]
就是实际加权 Choi 的 Schur 补。取
$J_Q=T^{-1}\iota_QS_Q^{1/2}$，直接算得 $J_Q^\dagger J_Q=I$，其像正是 $K^c(\rho)$ 的零支撑，并且
\[
 \boxed{J_Q^\dagger K^c(\sigma)J_Q
 =S_Q^{1/2}(I_B\otimes Q\sigma Q)S_Q^{1/2}.}
 \tag{O22.14}
\]
所以 (O22.9) 的完整环境项可由同一个实际支撑映射 $\Psi_Q$ 计算，未丢掉任何 Pauli 相干。这是将真实噪声权重带进新支撑熵核的精确字典。

还证明了多步物理 word-length 分层的相容性：
\[
 \mathcal S_j^E=T^\dagger(B\otimes\mathcal S_j^A),\qquad
 \dim P_j^E=(\dim B)\dim P_j^A.
 \tag{O22.15}
\]
在正交层基下 $T$ 为下三角。每个对角块 $T_j$ 可逆，其平方是嵌套 Schur 补；每个物理 swap 在两套层基下都是三对角，并满足
\[
 D_{j,j+1}^eT_{j+1}=T_j(U_e^E)_{j,j+1}.
 \tag{O22.16}
\]
有限时间的环境层还包含更高输入层与其相干的贡献，不能只保留对角块。归一化对角 CP 映射还会引入真实 effect
$R_j=\operatorname{Tr}_B T_jT_j^\dagger$ 和谱倾斜
$R_j^{1/2}A_jR_j^{1/2}$，不能将它们当成同一个原输入。

这种归一化确实可能很差：用 $k$ 个实际四 spin 模块的 cat 态，可使一个仅作用于两个物理 spin 的根事件满足
\[
 0<c_E^{(k)}=\langle\psi_-|R_1|\psi_-\rangle
 \le\zeta_p^k\le(\sqrt{65}/9)^k.
 \tag{O22.17}
\]
将其拼接到精确优化 core，绝对得分缺口至多 $64k$。但小概率本身没有造成大信息：保持非归一化权重时，
$\Omega(\Psi C,\Psi D)\le\operatorname{Tr}\Psi(C+D)$。
因此需要控制累计真实曝光质量，不能依靠逆概率归一化，也不能把小概率误判为不可处理。

## O22.5 共同边界表示给出对整个尾的显式 $O(\log n/n)$ 残差

取真正联合优化态 $\tau$ 与外部局部优化态 $\alpha$，令 $\sigma=\alpha\otimes\alpha$。从共同支撑 $\operatorname{supp}(\tau+\sigma)$ 出发，以真实 $S_n\times S_n$ 的 word length 建立共同分层。层数至多 $r=2n-1$。

对任意一端点、$X=A,E$，令 $q_j$ 是层权重，$\rho_{X,j}$ 是条件层内态。对该态的完整辅助纯化，投影分支仍为纯态，所以
\[
 0\le S(\rho_X)-\sum_jq_jS(\rho_{X,j})
 =I(J_X:R_X)\le\log_2r.
 \tag{O22.18}
\]
定义 $\widehat t=2S(B)-2\sum_jq_{E,j}S(E_j)-\sum_jq_{A,j}S(A_j)$。于是每一端点都满足
\[
 0\le\widehat t-t\le3\log_2r.
\]
设真实相对损失为
\[
 W_n(t)=[t(\tau)-t(\tau(t))]-[t(\sigma)-t(\sigma(t))].
\]
用同样的端点差定义 $\widehat W_n$，便得到
\[
 |W_n(t)-\widehat W_n(t)|\le3\log_2(2n-1).
 \tag{O22.19}
\]
此前实际 shuffle 定理给出
$|G_n-W_n(t)|\le8n e^{-t/(n-1)}$。取 $t_m=(m-1)\ln m$ 并累计真实 dyadic 权重，有
\[
 \boxed{\left|T_G(n,p)-\sum_{j\ge0}
 \frac{\widehat W_{2^jn}(t_{2^jn})}{2^{j+1}n}\right|
 \le\frac{3\log_2n+14}{n}.}
 \tag{O22.20}
\]
常数来自 $8/n$ 的混合残差及
$\sum_j3\log_2(2^{j+1}n-1)/(2^{j+1}n)\le(3\log_2n+6)/n$。

终审还给出更小的表示误差：共同补偿函数
$F_{\mathcal P}(\rho)=S(\rho)-\sum_jq_jS(\rho_j)$ 的二元混合缺陷在
$[0,h_2]$ 内，故其连续性只付
$\delta\log_2r+(1+\delta)h_2[\delta/(1+\delta)]$，不付量子块维数。
延长读取到 $t'_m=3(m-1)\ln m$，complete MLSI 使两端点 trace distance
至多 $x/m$，其中 $x=2\sqrt{\ln2}$。于是 (O22.20) 右侧可改为
\[
 \epsilon_{\rm rep}'(n)=\frac{32}{7n^3}
 +\frac{2x}{n^2}\left(2\log_2n+C_x+\frac23\right),
 \qquad C_x=1+\log_2(2e/x),
 \tag{O22.20a}
\]
同时将中间未知和的时间改成 $t'_m$。证明见 B22.13，A 已独立核验。
这是表示精度 $O(\log n/n^2)$，不是 $T_G$ 本身的上界；也不直接沿用较短时间的图截断常数。

这里比较的是同一组实际物理层、同一个真实加权核、两个正确的外部优化端点。它改进了不同分层造成的误差不对称，仍然只是有效表示。$\widehat W$ 的层内态可有指数维数；分别 pinching A 与 E 也没有被视作同一个合法输入通道。

还有必须保留的边界：共同起始层对每个端点不一定满秩，故各态在共同层内还可能出现零时支撑奇异。共同 soft mixture 的 leading blocks 满秩，不等于每个端点都满秩。独立审查已修正这一点。

## O22.6 将“固定层放大”转成有效尾界：真正需要的局部增益有多强

这一部分先给无条件时间约化，再给**条件闭合定理**。

令 $u_m=(m-1)\psi(m)$。实际晚时间边界为
\[
 B_\psi(n)=4\sum_{j\ge0}e^{-\psi(2^jn)}.
 \tag{O22.21}
\]
取 $x=1+\ln n$、$\psi(m)=\gamma\ln(1+\ln m)$，$\gamma>1$，则积分比较给
\[
 B_\gamma(n)\le4\left[x^{-\gamma}
 +\frac{x^{1-\gamma}}{(\gamma-1)\ln2}\right]\longrightarrow0.
 \tag{O22.22}
\]
所以实际历史只需展开到 $O(n\ln\ln n)$；用每层时长至多 $\theta n$、$\theta=1/(8e)$，只需 $O(\ln\ln n)$ 层。每层保留 $O(\log n)$ 支撑图分量和 $O(n\ln\ln n)$ 总事件，也有完整耦合及显式可和误差 $E_{\rm graph}=O(n^{-4})$、$E_{\rm event}=O(n^{-6})$。两块必须分别截断以保留比较态均值的乘积性。

更强的结论需要下面**尚未证实的物理假设**：对实际保留量子边界和外部比较态，能建立独立定义的非负缺陷 $E_{n,\ell}$，满足
\[
 \widetilde W_n\le E_{n,L},\qquad E_{n,0}\le C_0n^\beta,\qquad
 E_{n,\ell}\le A E_{n,\ell-1}+C_1n^\beta,
 \qquad0\le\beta<1.
 \tag{O22.23}
\]
$A$ 是每个完整时间层的有限放大，不能是每个 elementary event 的放大；常数必须在声明的噪声区间上一致，$E$ 不能定义为未知未来 $G$ 本身。

设
\[
 A_* =\max\{2,A\},\quad \kappa=\frac{\ln A_*}{\theta},\quad
 c=\frac{1-\beta}{1+\kappa}>0,\quad
 C'=A_*\left(C_0+\frac{C_1}{A_*-1}\right).
 \tag{O22.24}
\]
停止在 $v_n=c(n-1)\ln n$，层数至多 $1+(c/\theta)\ln n$。递推给出
$\widetilde W_n\le C'n^{\beta+\kappa c}$；晚时间误差为 $8n^{1-c}$。由于 $\beta+\kappa c=1-c$，若 (O22.23) 成立，则
\[
 \boxed{T_G(n,p)\le
 \frac{(C'+8)n^{-c}}{2-2^{1-c}}
 +E_{\rm graph}(n)+E_{\rm event}(n).}
 \tag{O22.25}
\]
几何级数的分母来自 $\sum_j(2^jn)^{-c}/2$。这给出了下一条物理命题一旦成功，对大目标的精确贡献：**不必证明每层不放大；任意固定 $A$ 都可接受，只要真实单层新增缺陷具有严格次线性幂次。** 当前未证的是 (O22.23)，不是求和运算。

## O22.7 四组实际障碍：哪些接口应停止使用

第一，实际精确优化态的单独正损失已经在线性辅助时间 $s_n=(n-1)\ln64$ 广延增长。对 $p\in[1/8,1/4)$、偶数 $n\ge1024$，
\[
 L_J(s_n)\ge n/4,\qquad L_L(s_n)\ge n/8.
 \tag{O22.26}
\]
所以不能分别累计两项正损失来控制它们的相对差，带符号抵消必须从一开始保留。

第二，小历史图不能消除输入已有的高阶相关。实际 soft parity 态
\[
 \zeta_m=2^{-m}(I+\tfrac12X_L^{\otimes m})
\]
在 $A_4^{\otimes m}$ 子空间满秩；任何非空选择的 lazy-swap 子集都将其送到 $\omega_4^{\otimes m}$。指定的裸 subset-Möbius 展开精确满足
\[
 c_T=(-1)^{|T|+1}c_{m,p},\quad
 \sum_{T\ne\varnothing}c_T=c_{m,p},\quad
 \sum_{T\ne\varnothing}|c_T|=(2^m-1)c_{m,p},
 \quad c_{m,p}>1/16
 \tag{O22.27}
\]
当 $m\ge8$、$p\in[1/8,1/4)$。拼接精确 core、取 $m=\lceil\log_2N\rceil$，只付 $O(\log N)$ 得分缺口，裸绝对和已为 $\Omega(N)$。这严格针对指定无权绝对展开，不反驳保留真实 Poisson 权重的正确分组，也不是 $G_N$ 的反例。

第三，廉价 root divergence 不能代替所需的逐 cut 物理比较。实际 singlet 例子可满足 $D(\rho\|\beta)\le3\log_2n$，甚至有精确 telescoping 的非负散度增量账本，但完整输入历史信息差仍为 $\Theta(n)$；有明确区间上的真实带符号得分版本。因此需另证散度下降如何生成我们正在比较的完整状态及其外部 regret，不能只调用 Pinsker。

第四，也是最直接的结构检验：令精确优化器以 $\epsilon=n^{-3}$ 掺入 flat state，得到满秩 $\alpha_\epsilon,\tau_\epsilon$。二元混合的准确账本给
\[
 \boxed{|[t(\tau_\epsilon)-2t(\alpha_\epsilon)]-G_n|
 \le2n\epsilon+7h_2(\epsilon)=O(n^{-2}).}
 \tag{O22.28}
\]
但它们的共同支撑分层只有一层，所有层标签熵补偿都为零。几乎整个 $G_n$ 可留在同一个 quantum block。这不是小尾界的反例，而是严格排除了“只凭层数小或出生递推就已解决问题”的误读。

## O22.8 恢复路线完成到哪一步

对一个真实 fair swap 根，$M_e=(\mathrm{id}+\operatorname{Ad}_{U_e})/2$。只要完整未来的置换分布是 central，其平均通道 $\mathcal P$ 就与根共轭交换，即使具体未来 word 不交换。定义二值 coherence
\[
 C_e(\rho)=D(\rho\|M_e\rho)=S(M_e\rho)-S(\rho)\in[0,1].
\]
完整根–未来历史核精确等于
\[
 \boxed{Q_X=I(F:Y|X)=C_e(\rho_X)-C_e(\mathcal P\rho_X).}
 \tag{O22.29}
\]
同一根沿全部 central future prefixes 的损失 telescopes，总预算至多一 bit；没有未来深度因子。对任意额外量子记忆也成立。

普通 Petz 映射只作为明确恢复 witness 使用。它相对于 $\sigma=M_e\rho$ 定义并固定 $\sigma$，central 协变性保证恢复后仍有相同的 $M_e$ 均值。数据处理与 Jordan 混合证明给
\[
 Q_X\le\min\{1,g(\delta_X)\},\qquad
 g(\delta)=\delta+(1+\delta)h_2\!\left(\frac{\delta}{1+\delta}\right),\quad
 \delta_X=\tfrac12\|\rho_X-\mathcal R\mathcal P\rho_X\|_1.
 \tag{O22.30}
\]
界不含量子边界维数或最小特征值；仍需实际证明恢复误差小。它也不保证 A、B、E 各自选择的恢复来自同一个物理输入。一个根的一 bit 预算不能自动限制不断出现的新根数目或累计曝光质量。

共同 soft 参考 $\beta_q=(1-q)(\alpha\otimes\alpha)+q\tau$ 还有严格防循环检验。二元 ensemble 的得分修正 $\Delta_q=2\chi_B-2\chi_E-\chi_A\in[-3h_2(q),h_2(q)]$，故
\[
 \boxed{b_n-t(\beta_q)=(1-q)G_n-\Delta_q.}
 \tag{O22.31}
\]
它虽然接近局部最优态的乘积，joint regret 却可直接含有未知 $G_n$。把这个缺口重新作为误差支付，不能形成证明。

## O22.9 对最终大命题的实际含义与下一条必须攻克的命题

本轮把“历史树也许可以切”推进成有真实权重、完整环境、共同端点和显式残差的表示，并把几种错误的局部化和概率计数排除。**最终关键困难仍是新的物理熵不等式，而非把有限块矩阵算得更精确。**

下一条应主攻的是：在共同真实边界中，针对联合精确优化态与外部局部精确优化态的乘积，保留层内高阶相关与层间相干，证明短时间层的带符号信息变化具有可累计的外部 regret 补偿，足以构造 (O22.23) 的 $\beta<1$ 缺陷递推。也可以直接给出 dyadic annulus 的有效估计；不强求幂次形式。

其最低验收条件为：满秩单层例子不使命题变空；实际一阶 newborn 核得到解释或补偿；不对裸 parity 项逐项绝对求和；不以未知 $G_n$ 充当比较态 joint regret；严格保持同一真实 $K/K^c$ 与共同参考。编码构造继续承担反例和饱和性检验，不转为遍历全部编码。

如果这一物理命题成功，则 (O22.25) 与既有 $T_f$ 立即给出
\[
 a_n/n\le R_\to(p)\le a_n/n+
 E_{\rm fus}(n,p)+\epsilon_G(n,p),
 \tag{O22.32}
\]
再接有限块认证求解即可获得任意精度的严格 rate 区间。它仍不自动给出一个单字母闭式公式。若只能得到较慢但有效的 $\epsilon_G\to0$，对 tight 的可认证逼近同样足够。

本轮完整数学推导、反例范围、交叉审查和 exact/floating 证书在后续章节。证书用于核验约定和特定有限对象；全块长结论来自列明的分析证明。四个 agent 的一致结论不替代独立外部同行审查。
