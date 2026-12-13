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

本轮围绕五组原始文献工作：Deng-Hani-Ma 的长时间硬球历史切割及 Deng-Hani 的波动动力学部分展开；Gao-Rouze 的 complete 熵衰减；Kato-Kuwahara 的 quantum belief-propagation；Fawzi-Renner、通用恢复映射与 Winter 的维数受控连续性；短接正算子的 Schur 补结构及熵在秩边界的扰动。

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
在此前已证的 $p\in[63/256,1/4)$ 上，$a_4=0$，所以起始纯态还是精确局部全局最优态。本轮另证：实际均匀 Poisson shuffle 的两层核也有正的一阶项，不只是特选历史的现象。完整推导见 B22.1-3、R22.1-4、D22.6。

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
完整根-未来历史核精确等于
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


\clearpage

# A22 - central future histories, binary coherence and explicit recovery witnesses

All logarithms are base 2. The physical channel and optimization domains are
those frozen in `../TARGET.md`. This file proves all-block **interfaces** for
the actual histories, including arbitrary retained quantum memory. It does
not prove an effective upper bound for `G_n` or its tail.

## A22.1. The actual central convolution removes noncommutative order corrections

Let `G=S_n` (or `S_n x S_n` on two blocks), and let `U_g^X` be its actual
physical representation on `X=A,B,E`. The full true complement is included:
permuting physical sites permutes the entire Pauli error-label bath and
preserves the physical weights. Tensor an untouched quantum memory `C` into
`X` if needed; then every unitary below is `U_g^X tensor I_C`.

Let `mu` be a conjugation-invariant probability distribution on `G` and set

\[
P_X(Z)=\sum_g\mu(g)U_g^X ZU_g^{X\dagger}.
 \tag{A22.1}
\]

For each `h`, substitution `g -> h^-1 g h` gives

\[
P_X\operatorname{Ad}_{U_h^X}
 =\operatorname{Ad}_{U_h^X}P_X.
 \tag{A22.2}
\]

Fix one actual transposition `e`, write `U=U_e^X` with `U^2=I`, and define the
binary pinching

\[
M_e(Z)=\tfrac12(Z+UZU^\dagger),\qquad \sigma=M_e\rho.
 \tag{A22.3}
\]

Introduce a fair bit `F` and an independent future history `Y~mu`, preserving
the full output `X`:

\[
\Omega_{FYX}=
 \frac12\sum_{f,g}\mu(g)|fg\rangle\langle fg|
 \otimes U_gU^f\rho U^{f\dagger}U_g^\dagger.
 \tag{A22.4}
\]

No requirement is made that `U_g` commute with `U` for a particular history.
Evaluate the four entropies in `I(F:Y|X)`. Conditional on `Y=g`, undo `U_g`,
so `S(YX)=H(Y)+S(M_e rho)`. Conditional on `F=f`, averaging `Y` gives
`P(U^f rho U^f dagger)=U^f P(rho)U^f dagger` by (A22.2), and hence
`S(FX)=H(F)+S(P rho)`. Finally,
`S(FYX)=H(F)+H(Y)+S(rho)` and `S(X)=S(P M_e rho)`. Therefore

\[
\boxed{
 Q_X(\rho;e,P):=I(F:Y|X)_\Omega
 =S(M_e\rho)+S(P\rho)-S(PM_e\rho)-S(\rho).
 }
 \tag{A22.5}
\]

This holds even with the complete additional quantum memory included in `X`.
It does not measure that memory or invoke a Markov approximation.

For the actual score `t=2S(B)-2S(E)-S(A)`, substitution yields

\[
\boxed{
 t(PM_e\rho)-t(P\rho)-t(M_e\rho)+t(\rho)
 =Q_A+2Q_E-2Q_B.
 }
 \tag{A22.6}
\]

Thus a binary root event can be retained while the whole noncommuting future
is resummed into the actual central channel. The full quantum boundary state
still appears in (A22.5); only the explicit future history list has been
eliminated from the calculation.

### Why this applies to the real shuffle and its legal topology cutoff

The uniform-transposition walk has a conjugation-invariant one-step law.
Every convolution power, its Poisson mixture, and thus `P_(n,t)` are central.
For the short-slab cutoff in the root plan, the bad event "support graph has
a component of size >=k" is invariant under relabeling physical sites.
Mapping each bad word to the identity consequently preserves conjugation
invariance of the resulting permutation law. This does not make the
conditioned good histories independent; it only establishes (A22.2).

### Failure if centrality is dropped

For a general random-unitary future `P`, direct cq entropy evaluation gives

\[
Q_X=S(M_e\rho)+\tfrac12\sum_{f=0}^1S(P(U^f\rho U^{f\dagger}))
 -S(PM_e\rho)-S(\rho).
 \tag{A22.7}
\]

The difference between the average middle entropy and `S(P rho)` is the
order correction. It can have either sign. One cannot drop it after
conditioning on a selected graph component or an adaptive history unless
the remaining law still satisfies the required covariance. The finite
verifier below gives an actual noncentral K4-input correction of about
`-0.327129792` bit.

## A22.2. A one-bit rooted relative-entropy ledger, including singular states

For any binary pinching, `rho <= 2 sigma`. Its entropy identity is

\[
D(\rho\Vert\sigma)=S(\sigma)-S(\rho)=:C_e(\rho),
 \qquad 0\le C_e(\rho)\le1.
 \tag{A22.8}
\]

The first equality follows from `M_e(log sigma)=log sigma`; the upper bound
is the binary Holevo bound. All inverses and logarithms are restricted to the
actual support. No full-rank repair or lower eigenvalue is required.

Because `P M_e=M_e P`, the same identity after the future channel converts
(A22.5) into

\[
\boxed{
 Q_X=D(\rho\Vert\sigma)-D(P\rho\Vert P\sigma)
 =C_e(\rho)-C_e(P\rho),\qquad 0\le Q_X\le1.
 }
 \tag{A22.9}
\]

For a genuine sequence of central future channels `P_1,...,P_L`, let
`rho_l=P_l ... P_1 rho_0` and `sigma_l=M_e rho_l`. Then the nonnegative
increments

\[
q_l=D(\rho_{l-1}\Vert\sigma_{l-1})-
 D(\rho_l\Vert\sigma_l)
 \tag{A22.10}
\]

obey the exact depth-free identity

\[
\sum_{l=1}^Lq_l=C_e(\rho_0)-C_e(\rho_L)\le1.
 \tag{A22.11}
\]

This is one retained root bit, read through an actual channel prefix at fixed
physical block length. It is not a license to charge one bit only for an
arbitrary number of newly created roots or for changing-length channel
readouts. The latter obstruction from Round21 remains in force.

For continuous future `P_t`, `C_e(P_t rho)` is nonincreasing and defines a
positive Stieltjes measure

\[
\nu_{X,e}((s,t])=C_e(P_s\rho_X)-C_e(P_t\rho_X).
 \tag{A22.12}
\]

Its total mass is at most one, including possible singular behavior at time
zero. The actual score kernel is the signed measure
`nu_A+2nu_E-2nu_B`, of total variation at most five. This is a bounded
root-coherence representation of the rank boundary, not an entropy Taylor
expansion. It does not bound the number or common realizability of roots in
the optimized joint-minus-local comparison.

## A22.3. Uniform continuity of binary coherence needs no boundary dimension

For states `rho,rho'` on any finite-dimensional system, let
`delta=||rho-rho'||_1/2` and

\[
g(\delta)=\delta+(1+\delta)h_2\!\left(\frac{\delta}{1+\delta}\right).
 \tag{A22.13}
\]

Then

\[
\boxed{|C_e(\rho)-C_e(\rho')|\le\min\{1,g(\delta)\}.}
 \tag{A22.14}
\]

Here is a direct proof, including the cq/coherent support issue. If
`omega=p rho+(1-p)eta`, the mixing correction is exactly

\[
pC_e(\rho)+(1-p)C_e(\eta)-C_e(\omega)
 =\chi(\{p,\rho;1-p,\eta\})-
 \chi(\{p,M_e\rho;1-p,M_e\eta\})\in[0,h_2(p)].
 \tag{A22.15}
\]

The lower inequality is data processing; the upper uses `chi<=h2(p)`.
For `delta>0`, let
`rho-rho'=delta(tau_+-tau_-)` be the Jordan decomposition into normalized
positive parts. The common state

\[
\omega=\frac{\rho+\delta\tau_-}{1+\delta}
 =\frac{\rho'+\delta\tau_+}{1+\delta}
 \tag{A22.16}
\]

has two decompositions. Apply (A22.15) to each. Since the two convexity defects
each belong to `[0,h2(delta/(1+delta))]` and every `C_e(tau)` belongs to
`[0,1]`, subtraction gives (A22.14). The case `delta=0` is immediate.

An equivalent coherent-sector description uses
`W=Pi_+ tensor |0>+Pi_- tensor |1>`. Its marginal on the old system is
`M_e rho`, and `H(flag|old)_(W rho Wdagger)=-C_e(rho)`. The Jordan parts
remain in the isometric image of `W`, on which this conditional entropy lies
in `[-1,0]`, explaining the coefficient one rather than the generic quantum
conditional-entropy coefficient two. This is an analytical isometry, not a
measurement of the boundary.

More generally an `r`-outcome pinching replaces the first term of `g` by
`delta log r`. No dimension of the retained quantum boundary appears.

## A22.4. An explicit ordinary-Petz witness for the resummed actual future

Continue with `sigma=M_e rho` and a central physical future `P`. Put
`bar_sigma=P sigma`. On its support define

\[
R_{\sigma,P}(Z)=\sigma^{1/2}P^\dagger(
 \bar\sigma^{-1/2}Z\bar\sigma^{-1/2})\sigma^{1/2}.
 \tag{A22.17}
\]

It is completely positive, trace preserving on the relevant support, and
`R(P sigma)=sigma`. Extend it arbitrarily to a CPTP map outside that support,
using an output state commuting with the root involution. Since `sigma`
and `bar_sigma` commute with `U`, and `Pdagger` is also covariant, `R`
intertwines the root involution. Therefore for

\[
\rho'=R(P\rho),\qquad
 \delta_X=\tfrac12\|\rho-R(P\rho)\|_1,
 \tag{A22.18}
\]

we have

\[
M_e\rho'=R(P M_e\rho)=R(P\sigma)=\sigma.
 \tag{A22.19}
\]

Data processing under `R` supplies

\[
\begin{aligned}
 Q_X
 &=D(\rho\Vert\sigma)-D(P\rho\Vert P\sigma)\\
 &\le D(\rho\Vert\sigma)-D(\rho'\Vert\sigma)\\
 &=C_e(\rho)-C_e(\rho')
 \le\min\{1,g(\delta_X)\}.
 \end{aligned}
 \tag{A22.20}
\]

This is a rigorous upper bound on the actual full-memory history CMI from
the error of an explicit, state-dependent recovery map. It avoids listing the
entire future flag register, does not require a Gibbs-state ansatz, and is
well defined at rank-deficient inputs.

It does **not** claim that ordinary Petz recovery is always accurate whenever
CMI is small, nor that these recovery maps act only on a small spatial
boundary. If an untouched memory is included in `X`, the map may depend on
and act on that full conditioning system. Thus a dimension-free continuity
constant is not a compression/locality theorem.

### Genuine depth-free composition of compatible recovery witnesses

For (A22.10), let `R_l` be (A22.17) for `(sigma_(l-1),P_l)` and let
`delta_l=||rho_(l-1)-R_l rho_l||_1/2`. The composition

\[
R_{1:L}=R_1R_2\cdots R_L
 \tag{A22.21}
\]

fixes the comparator path backwards and is root-covariant. Contractivity and
a telescoping sum give

\[
\tfrac12\|\rho_0-R_{1:L}\rho_L\|_1\le\sum_{l=1}^L\delta_l.
 \tag{A22.22}
\]

Because `rho_l<=2sigma_l`, every recovered intermediate state remains on
the correct support: positivity and `R_l(sigma_l)=sigma_(l-1)` preserve that
domination. Apply (A22.20) to the composite recovery to obtain

\[
\boxed{
 \sum_l q_l\le
 \min\!\left\{1,
 g\!\left(\min\{1,\sum_l\delta_l\}\right)\right\}.
 }
 \tag{A22.23}
\]

Thus it is unnecessary to sum a separate continuity logarithm for every
future revisit of one root. Small total witness error still has to be proved
from the actual physical structure; deriving it only from the already
unknown CMI would be circular.

## A22.5. Direct full-cq recovery and an optional semidefinite lower certificate

For any state `Omega_FYX` with `F` a classical binary register, take any CPTP
map `R:X->XY`, set `zeta=(id_F tensor R)(Omega_FX)`, and write
`delta=||Omega-zeta||_1/2`. The `F` marginals agree exactly. Data processing
gives `I(F:XY)_zeta<=I(F:X)_Omega`, so

\[
I(F:Y|X)_\Omega
 \le I(F:XY)_\Omega-I(F:XY)_\zeta
 =H(F|XY)_\zeta-H(F|XY)_\Omega
 \le\min\{1,g(\delta)\}.
 \tag{A22.24}
\]

The last step is the same Jordan proof as above, now using
`0<=H(classical F|quantum XY)<=1`. This is the precise dimension-free
recoverability-to-history-CMI implication underlying the use of BP channels
in Kato-Kuwahara; their Gibbs/locality hypotheses are needed to construct
the recovery, not for this continuity implication.

Conversely, the Fawzi-Renner existence theorem gives

\[
Q_X\ge r_X^2/\ln2,\qquad
 r_X=\inf_R\tfrac12\|\Omega-(id_F\otimes R)\Omega_{FX}\|_1.
 \tag{A22.25}
\]

For proof, their recovery has fidelity at least `2^(-Q_X/2)`, hence its trace
distance squared is at most `1-2^(-Q_X)<=ln2 Q_X`; the infimum only reduces
that distance. Minimizing this trace norm over a Choi matrix `J_R>=0` with
`Tr_out J_R=I_X` is an SDP, so a feasible dual point certifies a lower bound
on `r_X`. A particular recovery error is an **upper**, never a lower, bound
on `r_X`.

Consequently explicit witnesses for A and E plus a certified lower recovery
distance for B produce the finite-kernel upper certificate

\[
\Gamma\le
 \min\{1,g(\delta_A)\}+2\min\{1,g(\delta_E)\}
 -\frac{2r_B^2}{\ln2}.
 \tag{A22.26}
\]

The ordinary-Petz witnesses in A22.4 can replace the positive terms, using
their directly proved upper bound. This does not establish a uniform
optimizer recovery budget. It is a concrete witness-based relaxation, not an
effective `G_n` converse.

### A22.5a. Biased/rare roots: an exact mean-compatible recovery balance

The fair pinching comparator is convenient but not necessary. This variant
handles the rare-root probabilities of a Poisson/subset expansion without
an unjustified analytic Taylor expansion. Let

\[
\rho_0=\rho,\quad\rho_1=U\rho U^\dagger,\quad
 \sigma_q=(1-q)\rho_0+q\rho_1,\quad0<q\le\tfrac12.
 \tag{A22.30}
\]

For an arbitrary CPTP channel `Phi`, take any shared recovery `R` satisfying
`R Phi(sigma_q)=sigma_q`; ordinary Petz supplies an explicit such map. Put
`rho'_f=R Phi(rho_f)` and `d_f=||rho_f-rho'_f||_1/2`. Linearity gives the
operator identity

\[
(1-q)(\rho'_0-\rho_0)=-q(\rho'_1-\rho_1).
 \tag{A22.31}
\]

Therefore the trace distance of the original and recovered cq ensembles is
exactly

\[
\delta_{\rm ens}=(1-q)d_0+qd_1=2qd_1.
 \tag{A22.32}
\]

Their classical root marginals are the same. Holevo data processing through
`R` and the binary classical-side conditional-entropy continuity give

\[
\boxed{
 Q_{q,\Phi}:=\chi_q(\{\rho_f\})-\chi_q(\{\Phi\rho_f\})
 \le\min\{h_2(q),g(2qd_1)\}.
 }
 \tag{A22.33}
\]

Indeed `chi_output>=chi_recovered`, so the loss is at most
`chi_original-chi_recovered`; that difference is a single conditional-entropy
change at trace distance `delta_ens`. The bound `Q<=h2(q)` is the direct
root-entropy bound. This proof neither assumes that `sigma_q` is invariant
under `U` nor that recovered members remain a unitary orbit.

For a root-covariant random-unitary future `P`, the direct cq calculation
in A22.1 works with biased probabilities as well. It identifies `Q_(q,P)`
with `I(root:future|output)`, and the corresponding rare-map score mixed
difference is still `Q_A+2Q_E-2Q_B`.

The compatible-map composition proof applies to this shared ensemble mean:
all members satisfy `rho_f<=p_f^-1 sigma_q`, so their support remains legal
through the backward recovery maps. If the total ensemble recovery error
along a genuine future prefix is at most `epsilon`, the whole root loss is
at most `min{h2(q),g(epsilon)}`, paying one continuity term after resummation.

This is a proper mean-compatible comparison **within one root ensemble**.
It does not identify the external optimizer input with the mean of a joint
optimizer ensemble. In particular `d_1` can remain of order one as `q` tends
to zero at a rank boundary. Equation (A22.33) does not imply a `q^2` gain;
the nonuniform rare-event rank effects found by the root branch are allowed.

## A22.6. External optimization remains a separate, precise burden

For the exact joint optimizer `tau` and external local optimizer `alpha`,
the same central future can be used for `tau` and `alpha tensor alpha`.
Their initial states, root coherences, Petz maps and recovery errors need
not be close. At the initial cut,

\[
t_{K\otimes K}(\tau)-2a_n
 =I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2)-\delta_1-\delta_2,
 \tag{A22.27}
\]

where `delta_i=a_n-t_K(tau_i)>=0`. Every further cut must retain those
initial correlations and the external reoptimization deficits.

A22.11/A22.23 control revisits of **one common root**. They do not prove that
the total number/weight of newly exposed roots is sublinear, or that the
positive root measures for the joint optimizer cancel those of the external
local optimizers at a controlled rate. The actual counterexamples in
`../audit/PROOFS.md` demonstrate why qualitative nearoptimality or bounded
history components alone cannot supply that claim.

The remaining possible closure is now more operational: construct, for the
actual reachable optimizer boundary family, compatible recovery witnesses
whose **signed joint-minus-local** aggregate errors or root-coherence costs
admit an explicitly sublinear budget after initial correlations and actual
regret are charged. That statement has not been proved in this branch.

### A22.6a. Actual nearoptimality does not make every recovery cut accurate

The certified actual gadget D22.2 has, for `p in [1/8,1/4)`,
`Gamma_(e,f)(rho_r)>1/8`, with two disjoint commuting physical lazy swaps.
Apply A22.4 to its root `e` and future `M_f`. Since `Q_B>=0`,

\[
1/8<\Gamma\le g(\delta_A)+2g(\delta_E).
 \tag{A22.34}
\]

For `0<delta<=1/512`, the elementary binary-entropy bound gives

\[
g(\delta)\le g(1/512)
 \le\frac{1+\log(513e)}{512}<13/512.
 \tag{A22.35}
\]

For the last strict bound it suffices that `e<4` and `4*513<4096`.
Consequently both `delta_A,delta_E<=1/512` would imply
`Gamma<39/512<1/8`, a contradiction. Thus every such gadget satisfies

\[
\boxed{\max\{\delta_A,\delta_E\}>1/512.}
 \tag{A22.36}
\]

These are errors of the explicit mean-compatible ordinary-Petz witnesses;
the same argument applies to any valid mean-fixing root-covariant witnesses
used in A22.4. The independent full-cq recovery witnesses in A22.5 obey the
same lower obstruction when substituted in the positive terms.

D22.2 pads `m` such independent actual gadgets beside an exact core
optimizer, giving score deficit below `65m`. With a product future acting on
the gadget pairs, the individual rooted quantities and witnesses factor from
the other modules, so there are `m` cuts of this kind. One may choose any
`m=o(N)`, or choose `m=O(log N)` for an explicit logarithmic global deficit.
Thus a theorem that every cut becomes accurate merely because the input is
rate-nearoptimal is false. An allowed proof must use an actual weighted or
amortized error budget, or genuinely stronger optimizer restrictions.

The selected gadget future is not the uniform all-pair Poisson future. This
result does not lower-bound its probability in that process and does not
refute a correctly physically weighted gain-tail estimate.

## A22.7. Finite actual-channel check and scope

`verify_central_petz.py` independently constructs the actual K4 channel from
the physical Pauli noise. Its full Choi rank is 32; the complete bath is
represented by its minimal 32-dimensional isometric copy, retaining every
environment coherence. It builds all 24 physical S4 permutations, the actual
uniform-transposition heat-kernel distribution, and corresponding A/B/E
representations. No optimizer search is performed.

The script checks 18 cases: `p=1/8,1/5,6/25`, future times `0.2,1.3`, pure
input with no extra memory, pure input with an additional quantum memory
qubit, and a rank-four input on input+memory. It verifies the central cq
identity, Petz support/marginal identities and upper bounds for all A/B/E
outputs. The maximum reported identity error is below `4.3e-10`.

It separately exhibits a nonzero order correction when the future is a
single genuinely noncommuting lazy physical swap. These are floating-point
convention checks over their stated finite instances. The all-n conclusions
are the analytic proofs A22.1-A22.5, not an extrapolation of these tests.

### A22.7a. Additional actual-noise order constraint for one retained root

For a fixed input and root involution, define `C_B,e(p)` and `C_E,e(p)` as
the binary flag Holevo informations through the actual receiver and full
complement. If `0<=p_1<=p_2<3/4`, put

\[
r=\frac{p_2-p_1}{1-4p_1/3}.
 \tag{A22.28}
\]

Then `N_(p2)=N_r N_(p1)`. Receiver postprocessing and data processing give
`C_B,e(p2)<=C_B,e(p1)`. Dilate that postprocessing after the first physical
Stinespring isometry. Its full environment consists of the old environment
and the newly generated one; tracing the new part gives the old complementary
channel. Complementary-channel uniqueness up to isometry therefore gives
`C_E,e(p2)>=C_E,e(p1)`, with no Pauli-label dephasing. Consequently

\[
\ell_e(p):=t_p(\rho)-t_p(M_e\rho)
 =C_A+2C_{E,e}(p)-2C_{B,e}(p)
 \quad\text{is nondecreasing in }p.
 \tag{A22.29}
\]

At zero noise its value is `-C_A`; at full depolarization `p=3/4`, the
receiver is constant and its complementary channel preserves the whole
input up to an independent factor, so its value is `3C_A`. At an exact
optimizer for the specified `p`, global optimality imposes `ell_e(p)>=0`.
This is a root-level cross-noise order constraint. It does not assert that
`Q_X`, their signed combination, or the difference between responses of
different optimizing inputs is monotone in `p`.

## A22.8. Cross-audit of D22.3-D22.4

The specified unweighted subset expansion in `../audit/PROOFS.md` has been
checked analytically. Any nonempty chosen lazy-swap subset kills the retained
parity tensor, hence all nonempty set-function values equal one amplitude.
The binomial identity gives exactly alternating Mobius coefficients and an
absolute sum `(2^m-1)c`.

The amplitude formula `c=d+2D_E-2D_B` is valid because all proper module
marginals equal their canonical comparison states. The upper bound
`D_B<=log Tr rho_B^2 sigma_B^-1` follows directly from concavity of logarithm
in the spectral double sum, and its tensor-product evaluation gives
`D_B<=log(1+delta^2 q_X^m)`. The RLD quadratic form decreases under extra
physical depolarization by a positive-block Schur-complement argument. The
constant-length-reduction padding has no hidden unknown `G` contribution.

Two scope boundaries are essential: the parity state is full rank in the
embedded module code `A4 tensor ... tensor A4`, not in the complete physical
singlet `A_(4m)`; and the absolute expansion is a specified unweighted subset
expansion, not the whole actual Poisson-shuffle expansion. For illustration,
if that commuting submodel independently applies each `M_i` with probability
`q`, the signed expansion is `c[1-(1-q)^m]`, while its absolute mass is
`c[(1+q)^m-1]`. The physical weights can change summability, and the central
future resummation proved above is not ruled out by this obstruction.

## A22.9. Closing audit: a common birth filtration and its exact comparison budget

This section audits the root/B22 integration and makes explicit what exact
global optimality does, and does not, add. It uses the **same** physical
two-block domain throughout. Write

\[
F=A_n\otimes A_n,\quad K=K_{n,p}\otimes K_{n,p},\quad
 \sigma=\alpha\otimes\alpha,\quad
 P_0=\operatorname{supp}(\tau+\sigma),\quad
 \beta_q=(1-q)\sigma+q\tau\quad(0<q<1).
 \tag{A22.37}
\]

Here `alpha` and `tau` are exact local and joint optimizers. In particular
`supp beta_q=P_0`; this support does not depend on `q`.

### A22.9a. The improved common-filter tail representation is valid

Let `G=S_n x S_n`, and let word length count actual within-block physical
transpositions. Its diameter is `D=2(n-1)`. Define

\[
\mathcal S_j^A=\operatorname{span}_{\ell(g)\le j}U_g^A P_0F,
 \qquad P_j^A=\Pi_{\mathcal S_j^A}-\Pi_{\mathcal S_{j-1}^A}.
 \tag{A22.38}
\]

Discard empty increments and let their number be `r<=2n-1`. Use the whole
minimal isometric copy of the physical bath, with the actual full-Choi
representation

\[
K^c(X)=T^\dagger(I_B\otimes X)T,\qquad
 H=TT^\dagger>0,\qquad \operatorname{Tr}_B H=I_F.
 \tag{A22.39}
\]

Since the range of a positive sum is the span of its ranges, actual
covariance gives

\[
\mathcal S_j^E=T^\dagger(B\otimes\mathcal S_j^A).
 \tag{A22.40}
\]

Thus the A/E filtrations are fixed jointly by `tau,sigma`, with the same
triangular `T` and actual weighted Schur blocks as in B22.8. In particular
this construction does not demand equal codes or equal marginal states.

For either `rho=tau` or `rho=sigma`, set `rho_t=P_t rho`, where `P_t`
denotes the actual two-block physical shuffle. For `X=A,E`, define

\[
q_{X,j}^\rho(t)=\operatorname{Tr}P_j^X\rho_{X,t},\qquad
 \widehat S_X(\rho_t)=\sum_jq_{X,j}^\rho(t)
  S\!\left(P_j^X\rho_{X,t}P_j^X/q_{X,j}^\rho(t)\right).
 \tag{A22.41}
\]

Terms of zero probability are zero. Projective entropy decomposition gives

\[
S(\rho_{X,t})-\widehat S_X(\rho_t)
 =H(q_X^\rho)-D\!\left(\rho_{X,t}\middle\|
                 \sum_jP_j^X\rho_{X,t}P_j^X\right)
 \in[0,\log r].
 \tag{A22.42}
\]

For completeness, purify `rho_(X,t)` by `Z`. After measuring these
projectors, each conditional `XZ` state is pure; therefore the right side
is `S(Z)-sum_j q_j S(Z_j)=I(J:Z)`. Its bounds are `0` and `H(J)<=log r`.
The purifying system here is the purifier of the shuffled state; the old
unshuffled reference alone is not incorrectly declared to purify it.

Bob's actual output is faithful for positive `p` and needs no birth
filtration. Define

\[
\widehat t(\rho_t)=2S(B_t)-2\widehat S_E(\rho_t)
                         -\widehat S_A(\rho_t),\qquad
 d_\rho(t)=\widehat t(\rho_t)-t(\rho_t).
 \tag{A22.43}
\]

Both initial states lie wholly in common level zero on A and E. Hence

\[
d_\rho(0)=0,\qquad 0\le d_\rho(t)\le3\log r.
 \tag{A22.44}
\]

The comparison uses two states in the **same joint domain**, rather than
one joint compensation minus two separately filtered local compensations.
Consequently, for

\[
\begin{split}
 W_n(t)&=[t(\tau)-t(\tau_t)]-[t(\sigma)-t(\sigma_t)],\\
 \widehat W_n(t)&=[t(\tau)-\widehat t(\tau_t)]
                  -[t(\sigma)-\widehat t(\sigma_t)],
 \end{split}
 \tag{A22.45}
\]

one has the sharper symmetric bound

\[
W_n(t)-\widehat W_n(t)=d_\tau(t)-d_\sigma(t)
                  \in[-3\log r,3\log r].
 \tag{A22.46}
\]

At `t_n=(n-1) ln n`, combine this with `|G_n-W_n(t_n)|<=8`.
Since `sum_j 2^(-j-1)=sum_j j 2^(-j-1)=1`, it follows that

\[
\boxed{\left|T_G(n,p)-\sum_{j\ge0}
 \frac{\widehat W_{2^jn}(t_{2^jn})}{2^{j+1}n}\right|
 \le\frac{3\log n+14}{n}.}
 \tag{A22.47}
\]

Indeed `log(2m-1)<=log m+1`; the entropy compensation contributes
`3(log n+2)/n`, and the old endpoint contributes `8/n`.
The signed series is absolutely convergent: its summands are bounded in
absolute value by `[G_m+8+3 log(2m-1)]/(2m)`. Equation (A22.47) is an
improved representation error, not an upper bound for the remaining sum.

The later refinement B22.13 has also been independently checked: the
common compensation is continuous with modulus
`3[delta log r+(1+delta)h2(delta/(1+delta))]`. Reading the endpoint at
`t'_m=3(m-1) ln m` therefore improves the explicit dyadic representation
error in (A22.47) to `O(log n/n^2)`, with the constants in (B22.91).
That improvement uses cancellation of the two common compensators and
needs no separate A/E physical-dimension continuity cost. It still leaves
the signed comparison sum unbounded.

**Regularity limitation.** `beta_q` is faithful on the common `P_0`, so its
leading matrix at each nonempty common birth increment is faithful. Neither
`tau` nor `sigma` need fill `P_0`. Their corresponding leading matrices can
be singular or zero, and additional rank birth can occur **inside** a
common increment, including level zero. Thus the state-specific assertion
that all normalized birth blocks have analytic faithful limits at zero
cannot be imported for both states into this common construction. The
entropy identities and bound (A22.47) do not require that assertion.

### A22.9b. A complete physical birth POVM and its Bayes transport

The entire bath projectors give an actual POVM on the legal input:

\[
E_j=K^{c\dagger}(P_j^E)
     =\operatorname{Tr}_B(TP_j^ET^\dagger),\qquad
 E_j\succeq0,\qquad \sum_jE_j=I_F.
 \tag{A22.48}
\]

It is the **full** bath column, rather than only the leading diagonal
Schur block. For `v in S_(j-1)^A`, relation (A22.40) gives
`P_j^E T^dagger(B tensor v)=0`. Positivity then implies

\[
E_j\mathcal S_{j-1}^A=0,\qquad
 P_j^A E_jP_j^A=R_j
 =\operatorname{Tr}_B(T_jT_j^\dagger).
 \tag{A22.49}
\]

In particular, with `Q_(>=j)^A=I-Pi_(S_(j-1)^A)`,

\[
0\preceq\sum_{k\ge j}E_k\preceq Q_{\ge j}^A.
 \tag{A22.50}
\]

The first inequality is positivity; the second follows because the sum is
an effect, bounded by `I`, whose support is in `Q_(>=j)^A`. Therefore for
every input, including all coherences,

\[
\Pr_\rho\{J_E\ge j\}\le\Pr_\rho\{J_A\ge j\}.
 \tag{A22.51}
\]

This is stochastic domination of two output distributions. It does not
assert a physical joint measurement of the noncommuting A and E birth
instruments.

The efficient input instrument
`L_j(rho)=sqrt(E_j) rho sqrt(E_j)` has the same bath-birth probabilities
and legal input posteriors. On `supp E_j` define the CPTP map

\[
\widetilde\Psi_j(X)=P_j^E K^c(E_j^{-1/2}XE_j^{-1/2})P_j^E.
 \tag{A22.52}
\]

Inverses are supported inverses. Complete positivity is immediate and
`Tr tildePsi_j(X)=Tr X` on this support by (A22.48).
Moreover

\[
\boxed{P_j^EK^c(\rho)P_j^E
   =\widetilde\Psi_j(\sqrt{E_j}\rho\sqrt{E_j}).}
 \tag{A22.53}
\]

To check this also for inputs with coherence against `ker E_j`, write
the left CP map with Kraus operators `C_(j,b)`. Their squared sum is
`E_j`, hence each `C_(j,b)` annihilates `ker E_j`, proving (A22.53).
This is an exact finite-time version of the leading Bayes tilt. It includes
all higher input birth layers and their coherences. The residual channel
`tildePsi_j` generally differs from the actual original complement `K^c`.
Consequently the entropy of the actual conditional E branch is not the
original `K^c` entropy of the legal tilted input posterior.

### A22.9c. What a common instrument really amortizes

Set `tau_t=P_t tau`, `beta_t=P_t beta_q`. Root domination and DPI give

\[
\tau\preceq q^{-1}\beta_q,\qquad
 D(\tau\|\beta_q)\le\log(1/q),\qquad
 D(\tau_t\|\beta_t)\le D(\tau\|\beta_q).
 \tag{A22.54}
\]

For the common instrument (A22.48), let `p_j,r_j` be its probabilities
under `tau_t,beta_t`; let `eta_j,zeta_j` be its normalized **input**
Luders posteriors. Let `epsilon_j,xi_j` be the corresponding normalized
actual bath outputs in (A22.53). The direct-sum logarithm identity and DPI
prove the complete, noncommutative ledger

\[
\begin{split}
 \log(1/q)&\ge D(\tau_t\|\beta_t)\\
 &\ge D(p\|r)+\sum_jp_jD(\eta_j\|\zeta_j)\\
 &\ge D(p\|r)+\sum_jp_jD(\epsilon_j\|\xi_j).
 \end{split}
 \tag{A22.55}
\]

No marginal optimizer hypothesis or equal-code assumption is used.
There is a separate valid ledger for the common projective A birth
instrument. The two ledgers are not a license to identify their branch
states or to skip the residual channels in (A22.53).

A genuinely specified sequential instrument tree also has the Round21
root-budget telescope. Merely evaluating the fixed endpoint birth
measurement at several times does not make those measurements the
successive nondisturbing observations of one tree. Repeated use requires
declaring the actual sequential instruments and retaining their changes
to subsequent states.

### A22.9d. The soft comparator's joint regret still contains the unknown gain

For a binary mixture of legal inputs, put
`Delta=2 chi_B-2 chi_E-chi_A`. Input/output DPI gives

\[
-3h_2(q)\le\Delta\le h_2(q),\qquad
 t(\beta_q)=(1-q)2a_n+qb_n+\Delta_q.
 \tag{A22.56}
\]

Thus the exact comparator joint deficit is

\[
\boxed{b_n-t(\beta_q)=(1-q)G_n-\Delta_q.}
 \tag{A22.57}
\]

Although its local marginal deficits obey

\[
a_n-t_K((\beta_q)_i)\le q[a_n-t_K(\tau_i)]+3h_2(q),
 \tag{A22.58}
\]

and `I(A1:A2)_(beta_q)<=h2(q)+2q log dim A_n`, its joint deficit need
not be small independently of `G_n`. Taking a polynomially small `q`
gives small local marginal deficits and logarithmic root divergence but
leaves almost the whole unknown joint gain in (A22.57).

For any compatible terminal instrument and declared legal terminal
channel, the valid Round21 transfer inequality is

\[
\mathbb E_{P}\,[a_h-t_h(\rho_h)]
 \le q^{-1}\mathbb E_R\,[a_h-t_h(\beta_h)]
       +q^{-1}h_2(q).
 \tag{A22.59}
\]

At the initial joint cut, substituting (A22.57) into such a bound returns
the unknown `G_n`; it does not estimate it. At later cuts the comparator
posteriors need not be optimizers. A small root divergence proves neither
that their weighted terminal score deficit is small nor that the Bayes
residual channel in (A22.53) has the original channel's optimum.

### A22.9e. Exact joint optimality: the usable face theorem and its boundary

Let `rho_*` be any exact optimizer of the declared actual score, and let
`eta` have support inside `supp rho_*`. Stationarity on that face and exact
entropy expansion yield

\[
\begin{split}
 t(\eta)-t(\rho_*)={}&D(\eta\|\rho_*)
   +2D(K^c\eta\|K^c\rho_*)-2D(K\eta\|K\rho_*),\\
 0\le t(\rho_*)-t(\eta)&\le D(\eta\|\rho_*).
 \end{split}
 \tag{A22.60}
\]

The last inequality uses `D(K eta||K rho_*)<=D(eta||rho_*)`.
This theorem applies if the **terminal** reference is an exact optimizer
and the tested posterior lies in its support. It cannot be applied with
the soft `beta_q` substituted for that optimizer.

There is a useful precise special case. If an efficient terminal input
instrument has nonselective channel `Lambda` with
`Lambda(rho_*)=rho_*`, then positivity implies that every posterior is
supported in `supp rho_*`, and

\[
\sum_jp_j[t(\rho_*)-t(\eta_j)]
 \le\sum_jp_jD(\eta_j\|\rho_*)
 =S(\rho_*)-\sum_jp_jS(\eta_j)
 \le H(p)\le\log r.
 \tag{A22.61}
\]

The last bound follows from efficient-instrument information gain, by
purifying the input and retaining the classical outcome. This is an
actual sufficient condition for logarithmic regret. The common birth
dictionary does not prove nondisturbance at later flowed cuts, nor that
their reference states are exact optimizers. At the initial level-zero
cut the instrument is indeed trivial, making (A22.61) true but conveying
no control of the joint-versus-product initial score difference.

There is no missing outward first-order KKT inequality. If `eta` leaves
the optimizer's support, the actual receiver is faithful, and direct
support-birth expansion gives

\[
t((1-s)\rho_*+s\eta)=t(\rho_*)
 -s\log(1/s)\,[\operatorname{Tr}Q_A\eta
            +2\operatorname{Tr}Q_EK^c(\eta)]+O(s).
 \tag{A22.62}
\]

Here `Q_A=ker rho_*`, `Q_E=ker K^c(rho_*)`. The coefficient is strictly
positive when the input support increases. Thus the outward directional
derivative is already minus infinity from the rank boundary. Exact
optimality alone supplies no finite linear estimate for these new
directions, while ordinary face stationarity applies only inside the old
support. This identifies precisely why adding `sigma` to a common support
does not make the soft comparator stationary.

### A22.9f. A full-rank diagnosis, with a sharper explicit error

The scale branch's regularization test is correct and admits a particularly
short mixture proof. Write `omega=I_(A_n)/dim A_n` and set

\[
\alpha_\epsilon=(1-\epsilon)\alpha+\epsilon\omega,
 \qquad
 \tau_\epsilon=(1-\epsilon)\tau+\epsilon\omega\otimes\omega.
 \tag{A22.63}
\]

Both `tau_epsilon` and `sigma_epsilon=alpha_epsilon tensor alpha_epsilon`
are faithful on the whole complete two-block domain. Their common birth
filtration has only `j=0`, `r=1`, and compensation `d=0`. Nevertheless,
with `h=h2(epsilon)`, (A22.56) gives corrections
`Delta_J,Delta_L in [-3h,h]` and the exact cancellation

\[
t(\tau_\epsilon)-2t(\alpha_\epsilon)
 =(1-\epsilon)G_n+\Delta_J-2\Delta_L.
 \tag{A22.64}
\]

The canonical terms cancel since
`t(omega tensor omega)=2t(omega)`. Since `a_n>=0` (every pure input
has score zero) and `b_n<=S(tau)<=2n`,

\[
\boxed{\left|t(\tau_\epsilon)-2t(\alpha_\epsilon)-G_n\right|
 \le\epsilon G_n+7h_2(\epsilon)
 \le2n\epsilon+7h_2(\epsilon).}
 \tag{A22.65}
\]

For `epsilon=n^-3` this is `O(log n/n^3+1/n^2)`. The separate regularized
optimizer deficits are also small: the mixture identity and
`-3S(rho)<=t(rho)<=S(rho)` give

\[
a_n-t(\alpha_\epsilon)\le4n\epsilon+3h_2(\epsilon),\qquad
 b_n-t(\tau_\epsilon)\le8n\epsilon+3h_2(\epsilon).
 \tag{A22.66}
\]

Thus the birth dictionary can become vacuous on states within vanishing
absolute score deficit of the exact optima, while retaining nearly the
entire unknown gain. This is not a counterexample to an exact-optimizer
physical inequality: it proves that counting birth layers and controlling
their classical entropy cannot by themselves supply that inequality.

### A22.9g. The first remaining estimate

Established by this common construction: a single support/filter for both
optimizer inputs, exact physical Bayes instruments, a once-paid root
relative-entropy comparison, and an improved `O(log n/n)` representation
error. The first unproved step is a bound on the **signed within-block
score/regret flux** after applying the actual normalized residual channels
and performing the external local reoptimization. A proof must control
that flux for the actual reachable exact-optimizer family; neither
(A22.55), the triangular recurrence, nor the root's global stationarity
does it alone. In particular, replacing the true residual channel by the
original `K^c`, treating all conditional comparator states as optimizers,
or declaring the level-zero initial joint information free would omit an
unpaid term.

The full-rank test locates this remaining content in the within-level
spectrum and quantum correlations, rather than in the number of birth
labels. Effective vanishing `T_G`, and hence the requested final tight
rate, remain open at exactly this physical entropy/regret estimate.


\clearpage

# B22 - actual rare-event support geometry and a logarithmic-cost birth filtration

All logarithms are base 2. The physical channel and complete singlet are exactly those in `../TARGET.md`. This branch does **not** prove an effective vanishing gain tail. The positive result is an explicit history representation that resums support births at logarithmic entropy cost. The obstruction is an actual two-event kernel which is first order, rather than second order, in a rare-event probability, including on an interval of exact local optimizing inputs.

## B22.1. The exact two-event object

For actual commuting swaps let
\[
M_e(q)=(1-q)\operatorname{id}+q\operatorname{Ad}_{S_e},\quad
 M_f(q)=(1-q)\operatorname{id}+q\operatorname{Ad}_{S_f}.
\tag{B22.1}
\]
Each preserves the full singlet. Let `H_e,H_f` be independent Bernoulli(q) flags, and let `X=A,B,E` denote the input, actual receiver, and entire true complement, respectively. No physical quantum boundary is measured. Actual covariance and the conditional entropy chain rule give
\[
Q_X(q):=I(H_e:H_f\mid X)
 =S(M_e(q)\rho_X)+S(M_f(q)\rho_X)
 -S(M_e(q)M_f(q)\rho_X)-S(\rho_X).
\tag{B22.2}
\]
Consequently
\[
\Gamma_{ef}(q;\rho):=t(M_e(q)M_f(q)\rho)
 -t(M_e(q)\rho)-t(M_f(q)\rho)+t(\rho)
 =Q_A(q)+2Q_E(q)-2Q_B(q).
\tag{B22.3}
\]
The identities also hold with any fixed quantum boundary retained in the conditional entropy score. They do not imply that a strict contraction is valid for every possible boundary.

## B22.2. A self-contained support-birth expansion

Let `rho>=0`, `Tr rho=1`, `P=supp rho`, `Q=I-P`, and let `sigma` be another density matrix. Put
\[
C=Q\sigma Q,\qquad H(C)=-\operatorname{Tr}C\log_2 C.
\tag{B22.4}
\]
The unnormalized entropy convention is intentional. For `rho(q)=(1-q)rho+q sigma`, finite-dimensional Hermitian analytic perturbation theory yields
\[
\begin{aligned}
 S(\rho(q))=S(\rho)
 &+q\operatorname{Tr}C\log_2(1/q)\\
 &+q\left[H(C)-\operatorname{Tr}P(\sigma-\rho)P
      (\log_2\rho_P+I_P/\ln2)\right]+o(q).
 \end{aligned}
\tag{B22.5}
\]
Here `rho_P` is faithful on its support. A direct eigenvalue proof is as follows. Eigenvalues initially in the positive spectrum have the usual differentiable entropy expansion; their total derivative is the displayed `P` term. The eigenvalues emerging from zero are `q c_i+O(q^2)`, where `c_i` are eigenvalues of `C`. Each positive `c_i` contributes `q c_i log_2(1/q)-q c_i log_2 c_i+o(q)`. A zero first-order eigenvalue is `O(q^2)` and contributes `O(q^2 log(1/q))=o(q)`. Degenerate eigenvalues can be analytically relabeled; only their sums are used. The same expansion applies to a positive analytic path whose first derivative is `sigma-rho`; an `O(q^2)` perturbation changes entropy by `o(q)` by finite-dimensional entropy continuity.

For two arbitrary unitary events (commutativity is not needed for this asymptotic), let `sigma_e=U_e rho U_e^dag`, `sigma_f=U_f rho U_f^dag` and use ordered composition in (B22.3). Define
\[
C_{X,e}=\Pi_X^\perp K_X(\sigma_e)\Pi_X^\perp,\quad
 C_{X,f}=\Pi_X^\perp K_X(\sigma_f)\Pi_X^\perp,
 \quad \Pi_X=\operatorname{supp}K_X(\rho).
\tag{B22.6}
\]
Thus `Pi_X^perp` is the kernel projector; `Q_X(q)` continues to denote the conditional mutual information. Set
\[
\Omega(C,D)=H(C)+H(D)-H(C+D).
\tag{B22.7}
\]
The `q log q` and linear positive-support derivative terms cancel in the mixed difference, so
\[
\boxed{\lim_{q\downarrow0}\frac{\Gamma_{ef}(q;\rho)}q
 =\Omega(C_{A,e},C_{A,f})+2\Omega(C_{E,e},C_{E,f})
 -2\Omega(C_{B,e},C_{B,f}).}
\tag{B22.8}
\]
This general formula was also obtained independently by the root branch. All statements here are fixed finite blocklength statements; no uniform remainder in growing blocklength is being inferred.

The sign of `Omega` has a useful exact interpretation. Let `m=Tr(C+D)>0` and
\[
\xi_{JZ}=m^{-1}\bigl(|e\rangle\langle e|\otimes C+
                       |f\rangle\langle f|\otimes D\bigr).
\tag{B22.9}
\]
A direct entropy calculation gives
\[
\boxed{\Omega(C,D)=m H(J\mid Z)_\xi\ge0.}
\tag{B22.10}
\]
Thus it measures ambiguity of the event label inside newly occupied support. It vanishes exactly when the two positive supports are orthogonal (with the evident convention for a zero matrix). For the actual depolarizing channel at every fixed `p>0`, Bob's output is faithful because
\[
K_{n,p}(\rho)\succeq (4p/3)^n I_B/2^n.
\tag{B22.11}
\]
The Bob term in (B22.8) is therefore zero. The actual initial mixed-event coefficient is nonnegative for every actual input. This is a statement about a rare-event expansion, not a sign assertion for the finite-strength kernel (B22.3), nor an upper bound on it.

## B22.3. An actual disjoint pair example, including exact local optimizers

In the complete four-spin singlet choose
\[
|0_L\rangle=|s_{12}s_{34}\rangle,\quad
 |1_L\rangle=(|t_+t_-\rangle-|t_0t_0\rangle+|t_-t_+\rangle)/\sqrt3.
\tag{B22.12}
\]
Here the triplets are those of pairs `12` and `34`. The two physically disjoint swaps obey
\[
S_{12}|_{A_4}=S_{34}|_{A_4}=\operatorname{diag}(-1,+1).
\tag{B22.13}
\]
Let `psi_+=(0_L+1_L)/sqrt2`, `psi_-=(0_L-1_L)/sqrt2`, `rho_+=|psi_+><psi_+|`, `rho_-=|psi_-><psi_-|`, and
\[
\rho(x)=(1-x)\rho_++x\rho_-.
\tag{B22.14}
\]
Either rare swap sends `rho_+` to `rho(q)`, and the composition sends it to `rho(2q(1-q))`. In particular
\[
Q_A(q)=2h_2(q)-h_2(2q(1-q))=2q+o(q).
\tag{B22.15}
\]
Write `epsilon_+=K^c(rho_+)`, `epsilon_-=K^c(rho_-)`, and
\[
c_E=\operatorname{Tr}(I-\operatorname{supp}\epsilon_+)\epsilon_-.
\tag{B22.16}
\]
Then `C_E,e=C_E,f` and `Tr C_E,e=c_E`, so (B22.8) gives
\[
\boxed{\lim_{q\downarrow0}\frac{\Gamma_{12,34}(q;\rho_+)}q
        =2+4c_E.}
\tag{B22.17}
\]
This coefficient is strictly greater than 2 throughout the physical interior. To see an explicit lower bound, the full Choi matrix of `K=K_(4,p)` satisfies
\[
J_K\succeq c I_B\otimes I_{A_4}/16,
 \qquad c=(4p/3)^4.
\tag{B22.18}
\]
On a minimal environment, use the exact complement representation `K^c(X)=T^dag(I_B tensor X)T`, with `T` invertible and `TT^dag=bar J_K`. The complement of a pure input has rank 16, and the minimal environment has dimension 32. The kernel projector of `epsilon_+` therefore has rank 16. Since `epsilon_++epsilon_-=K^c(I)=T^dag T>=cI/16`,
\[
\boxed{c_E\ge16(c/16)=c=(4p/3)^4.}
\tag{B22.19}
\]
Minimal-environment coordinates are an isometry of the whole actual Pauli bath common support, not a deletion of bath coherences.

For reproducible evaluation the same coefficient has the Bob-only inverse-output expression
\[
c_E=1-\operatorname{Tr}\left[
 K(|\psi_-\rangle\langle\psi_+|)
 [K(\rho_+)]^{-1}
 K(|\psi_+\rangle\langle\psi_-|)\right].
\tag{B22.20}
\]
To prove it, put `A_i(P,b)=sqrt(w_P)(PV psi_i)_b`, so `epsilon_i=A_i A_i^dag`. The support projector of `epsilon_+` is `A_+(A_+^dag A_+)^-1 A_+^dag`; substitute it in `Tr epsilon_-` and use `A_+^dag A_+=(K rho_+)^T`, `A_+^dag A_-=[K(|psi_-><psi_+|)]^T`. This gives the displayed trace with its indicated order.

The older, separately proved Round19 erasure comparison gives
\[
a_4(p)=0,\quad t_{K_4}(I/2)\le-307/32768,
 \qquad p\in[63/256,1/4).
\tag{B22.21}
\]
Every pure legal input, including `rho_+`, has score zero, so it is an **exact global local optimizer** on this whole interval. At `q=1/2`,
\[
\Gamma_{12,34}(1/2;\rho_+)=-t_{K_4}(I/2)\ge307/32768.
\tag{B22.22}
\]
Equations (B22.17) and (B22.22) rule out both of the following universal interfaces: a nonpositive disjoint motif at every optimizer, and an `O(q^2)` disjoint motif based only on the probability that both rare events occur. They do not refute the large-block gain tail or a boundary/deficit-sensitive estimate. No fixed-noise numerical criterion is used in these proofs.

## B22.4. A finite-alphabet continuity interface

For two cq states `rho_HZ,sigma_HZ` with the same classical alphabet of size `d`, write `delta=||rho-sigma||_1/2` and `g(delta)=(1+delta)h_2(delta/(1+delta))`. Then
\[
|H(H|Z)_\rho-H(H|Z)_\sigma|\le\delta\log_2d+g(\delta).
\tag{B22.23}
\]
For completeness, write the Jordan parts as `rho-sigma=delta(tau_+-tau_-)`. They remain cq, and `gamma=(rho+delta tau_-)/(1+delta)=(sigma+delta tau_+)/(1+delta)`. Conditional entropy concavity and its binary mixing bound place each mixing error in `[0,g(delta)]`. The remaining term is bounded by `delta log d` because cq conditional entropy lies in `[0,log d]`. This is the Alicki-Fannes-Winter proof with the cq range; it is not claimed as a new general continuity theorem.

Applying (B22.23) twice to `Q_X=H(H_e|X)-H(H_e|H_f X)` gives, for a binary root,
\[
|Q_X(\rho)-Q_X(\sigma)|\le2[\delta+g(\delta)],
\quad
 |\Gamma(\rho)-\Gamma(\sigma)|\le10[\delta+g(\delta)].
\tag{B22.24}
\]
The conditioning quantum system, true bath, reference, and blocklength do not occur in these constants. This interface requires closeness of the full indicated flag experiment, not merely closeness of its small physical marginals. The history branch develops recovery versions of the same principle.

## B22.5. The actual support-birth filtration

Let `rho` be any legal input to one block or the two-block domain, and `X=A,E`. Set `rho_X=K_X(rho)` with `K_A=id`. Work on the common canonical support of `K_X(omega)`; all actual states are supported there because `rho<=d omega`. For one block `G=S_n`; for two blocks `G=S_n times S_n`. Let `ell(g)` be minimal word length in actual within-block physical transpositions. Its diameter is
\[
D=n-1\quad\text{or}\quad D=2(n-1),
\tag{B22.25}
\]
respectively. Define nested subspaces
\[
\mathcal S_j^X=\operatorname{span}\{U_g^X\operatorname{ran}\rho_X:\ell(g)\le j\},
 \quad 0\le j\le D,
\tag{B22.26}
\]
and orthogonal increments `P_j^X=proj S_j^X-proj S_(j-1)^X`, with `S_-1=0`. There are at most `r=D+1` nonzero increments.

The group twirl of a legal input is `omega` by singlet irreducibility; in the two-block case use irreducibility for the product group. True channel covariance gives
\[
|G|^{-1}\sum_gU_g^X\rho_X(U_g^X)^\dagger=K_X(\omega).
\tag{B22.27}
\]
The range of a positive sum is the span of the summand ranges, so `S_D^X` is exactly the full common canonical support. This includes the whole actual bath support; no multiplicity or Pauli-label coherence has been omitted.

For the real shuffle `rho_X(t)`, put
\[
q_j^X(t)=\operatorname{Tr}P_j^X\rho_X(t),\quad
 \rho_{X,j}(t)=P_j^X\rho_X(t)P_j^X/q_j^X(t),
\tag{B22.28}
\]
with zero-weight terms omitted. The entropy of the pinched state is `H(q)+sum q_j S(rho_j)`. If
\[
C_X(t)=D\left(\rho_X(t)\middle\|\sum_jP_j^X\rho_X(t)P_j^X\right),
\tag{B22.29}
\]
then **exactly**
\[
S(\rho_X(t))=H(q^X(t))+\sum_jq_j^X(t)S(\rho_{X,j}(t))-C_X(t).
\tag{B22.30}
\]
Moreover
\[
0\le H(q^X(t))-C_X(t)\le H(q^X(t))\le\log_2r.
\tag{B22.31}
\]
One proof of the first inequality purifies `rho_X(t)` to `R_X X`: selective projective outcomes have `S(rho_X,j)=S(rho_R_X,j)`, so the left-hand difference is `I(J_X:R_X)>=0`. The upper bound is ordinary Holevo information bounded by the outcome entropy. This auxiliary purifier need not be identified with the old input reference alone.

The point of the filtration is that the normalized within-layer blocks are regular at zero time. Write the generator as `sum_e r_e Ad_Ue -lambda id`, `lambda=sum_e r_e`, where `r_e=1/binom(n,2)` for each permitted pair. The single-block rate is `lambda=1`, and the two-block rate is `lambda=2`. The exact Poisson series is
\[
\rho_X(t)=e^{-\lambda t}\sum_{k\ge0}\frac{t^k}{k!}
 \sum_{e_1,\ldots,e_k}r_{e_1}\cdots r_{e_k}
 U_{e_k}\cdots U_{e_1}\rho_X(U_{e_k}\cdots U_{e_1})^\dagger.
\tag{B22.32}
\]
Every term with `k<j` is killed by `P_j`. Define
\[
A_{X,j}=\frac1{j!}\sum_{e_1,\ldots,e_j}r_{e_1}\cdots r_{e_j}
 P_jU_{e_j}\cdots U_{e_1}\rho_X(U_{e_j}\cdots U_{e_1})^\dagger P_j.
\tag{B22.33}
\]
Its range spans `P_j`, by the definition of the filtration, hence `A_X,j` is faithful on every nonzero `P_j`. Positivity of each Poisson term gives the all-time bound
\[
P_j\rho_X(t)P_j\succeq e^{-\lambda t}t^j A_{X,j},
\quad q_j(t)\ge e^{-\lambda t}t^j\operatorname{Tr}A_{X,j}.
\tag{B22.34}
\]
Near zero,
\[
P_j\rho_X(t)P_j=e^{-\lambda t}t^j[A_{X,j}+O(t)],\quad
 \rho_{X,j}(t)\longrightarrow A_{X,j}/\operatorname{Tr}A_{X,j}.
\tag{B22.35}
\]
The normalized block is an analytic faithful matrix near zero, so its entropy is analytic there. All support-birth logarithms have been moved into the classical weights and the explicitly retained coherence term of (B22.30). The finite-dimensional analyticity radius can be tiny; no blocklength-uniform derivative bound is claimed.

## B22.6. Logarithmic-cost relative-score representation

Bob is faithful at positive noise, so its filtration has one increment. Define the within-birth-block entropy
\[
\widehat S_X(t)=\sum_jq_j^X(t)S(\rho_{X,j}(t)),\quad X=A,E,
\quad
 \widehat t_\rho(t)=2S(\rho_B(t))-2\widehat S_E(t)-\widehat S_A(t).
\tag{B22.36}
\]
Equations (B22.30)-(B22.31) give
\[
0\le\widehat t_\rho(t)-t(\rho(t))\le3\log_2r.
\tag{B22.37}
\]
Initially `rho_X` lies entirely in `P_0`, so `hat t_rho(0)=t(rho)`. The displayed functional is an entropy representation with explicit error; it is **not** asserted to be the output of a common legal input channel after pinching A and E separately.

For exact local and joint optimizers `alpha,tau`, use each one's indicated actual filtration, and define
\[
\widehat L_L(t)=a_n-\widehat t_\alpha(t),\quad
 \widehat L_J(t)=b_n-\widehat t_\tau(t),\quad
 \widehat W_n(t)=\widehat L_J(t)-2\widehat L_L(t).
\tag{B22.38}
\]
Let `W_n=L_J-2L_L` be the actual relative loss. Then
\[
-6\log_2n\le W_n(t)-\widehat W_n(t)
 \le3\log_2(2n-1).
\tag{B22.39}
\]
This follows by writing `widehat t-t=d_X>=0`: `W-hat W=d_J-2d_L`, `d_L<=3log n`, `d_J<=3log(2n-1)`. Nonnegativity is not asserted for either hat loss.

At `t_n=(n-1)ln n`, the inherited actual shuffle estimate `|G_n-W_n(t_n)|<=8` gives the finite-scale bounds
\[
\widehat W_n(t_n)-8-6\log_2n
 \le G_n\le\widehat W_n(t_n)+8+3\log_2(2n-1).
\tag{B22.40}
\]
Use `m_j=2^j n`. The dyadic sums of the explicit logarithmic errors are elementary:
\[
\sum_{j\ge0}\frac{3\log_2(2m_j-1)}{2m_j}
 \le\frac{3\log_2n+6}{n},\quad
 \sum_{j\ge0}\frac{6\log_2m_j}{2m_j}
 =\frac{6\log_2n+6}{n}.
\tag{B22.41}
\]
Consequently, first for finite sums and then by the inherited gain summability,
\[
\boxed{
 -\frac{6\log_2n+14}{n}\le
 T_G(n,p)-\sum_{j\ge0}\frac{\widehat W_{m_j}(t_{m_j})}{2m_j}
 \le\frac{3\log_2n+14}{n}.}
\tag{B22.42}
\]
The new series is absolutely convergent because `|hat W_m|<=G_m+8+6log m`. This is a controlled structural reduction, **not** a computable gain-tail upper bound: the signed within-birth-block sum still needs a new estimate. In particular the two optimizers' filtrations can differ, and nothing here pays their external local reoptimization mismatch or bounds their within-layer quantum entropies.

## B22.7. What has and has not advanced

Established: a precise support-ambiguity explanation for first-order rare-history kernels; an actual full-parameter two-event counterexample to naive probability power counting; an exact support-birth resummation on the real physical permutation process with a total `O(log n/n)` tail cost; finite-alphabet continuity that retains complete quantum conditioning.

Still required: an explicit bound on the **relative** within-birth-block quantum information, with compatible external comparison states and cumulative errors. The filtration count is polynomial, but the blocks and their retained quantum boundary can have exponential dimension. No effective actual vanishing `T_G`, new capacity interval, or final tight rate is claimed.

## B22.8. The input and environment birth filtrations share an exact weighted triangular kernel

For the actual channel at positive noise, the Choi matrix is faithful. On a minimal environment retain the full-Choi representation
\[
K^c(X)=T^\dagger(I_B\otimes X)T,\quad
 H:=TT^\dagger=\overline{J_K},\quad
 \operatorname{Tr}_B H=I_A.
\tag{B22.43}
\]
The bar reflects the fixed Kraus-vectorization convention. Physical site permutations are real on the receiver. Kraus covariance gives
\[
U_g^E T^\dagger=T^\dagger(\overline{U_g^B}\otimes U_g^A).
\tag{B22.44}
\]
In particular, since `T` is invertible,
\[
\operatorname{ran}K^c(\rho)=T^\dagger(B\otimes\operatorname{ran}\rho),\quad
 \boxed{\mathcal S_j^E=T^\dagger(B\otimes\mathcal S_j^A).}
\tag{B22.45}
\]
Consequently
\[
\dim P_j^E=(\dim B)\dim P_j^A.
\tag{B22.46}
\]
This statement concerns subspaces, not an orthogonal tensor factorization of the actual bath.

Use bases adapted to the orthogonal birth increments on input and environment. If `i<j`, every `v` in `P_j^E` is perpendicular to `T^dagger(B tensor S_(j-1)^A)`, so
\[
(I_B\otimes P_i^A)T P_j^E=0.
\tag{B22.47}
\]
Thus `T` is block lower triangular in these two adapted bases. Its diagonal block
\[
T_j=(I_B\otimes P_j^A)T P_j^E
\tag{B22.48}
\]
is square by (B22.46) and invertible because `T` is invertible and block triangular. The positive leading matrices in (B22.33) therefore satisfy the exact relation
\[
\boxed{A_{E,j}=T_j^\dagger(I_B\otimes A_{A,j})T_j.}
\tag{B22.49}
\]
Indeed the coefficient of order `j` of the input Poisson series is supported in `S_j^A`, and all components in `S_(j-1)^A` are annihilated after projecting onto `P_j^E`. Only the diagonal input increment remains.

The positive squared diagonal block has a basis-free weighted Schur-complement description. Let `H_<j,<j` be the compression to `B tensor S_(j-1)^A` and let `H_jj` be the compression to `B tensor P_j^A`. Block Cholesky elimination gives
\[
\boxed{T_jT_j^\dagger
 =H_{jj}-H_{j,<j}(H_{<j,<j})^{-1}H_{<j,j}.}
\tag{B22.50}
\]
All entries are those of the actual weighted Choi matrix, including its coherences. This is the same shorted-Choi structure independently developed in the root branch for one support cut.

Let `c=(4p/3)^n` for one block (and the corresponding total-physical-spin power for the joint channel). The Choi lower bound and the Schur-complement variational principle imply
\[
\frac{c}{\dim B}I\preceq T_jT_j^\dagger\preceq H_{jj},\quad
 c I_{P_j^A}\preceq\operatorname{Tr}_B(T_jT_j^\dagger)
 \preceq I_{P_j^A}.
\tag{B22.51}
\]
For the lower bound, the Schur complement of `H>=aI` is at least `aI`: minimize the quadratic form over the eliminated coordinates. For the upper bound use positivity of the subtracted term, then `Tr_B H_jj=P_j^A` from (B22.43). Taking the trace in (B22.49) yields
\[
\boxed{c\operatorname{Tr}A_{A,j}\le
        \operatorname{Tr}A_{E,j}\le\operatorname{Tr}A_{A,j}.}
\tag{B22.52}
\]
The finite-time environment block still receives higher-birth input blocks and their coherences. In the adapted bases the exact formula is
\[
P_j^E K^c(\rho(t))P_j^E
 =\sum_{i,k\ge j}T_{ij}^\dagger
       (I_B\otimes P_i^A\rho(t)P_k^A)T_{kj},
\tag{B22.53}
\]
where `T_ij=(I_B tensor P_i^A)T P_j^E`. Only at the leading birth order does this reduce to (B22.49). Discarding the higher terms or renormalizing (B22.49) as though it were a trace-preserving channel would be false.

This is a concrete input/environment compatibility beyond an arbitrary pair of entropy decompositions. Schur complements compose associatively along nested cuts, so the weighted boundary can be propagated without changing its algebraic type. It remains unknown whether the resulting **signed Umegaki entropy** can be cumulatively bounded: determinant identities for triangular kernels do not imply the required entropy comparison.

## B22.9. A normalized birth channel and the nearest-layer covariance recurrence

Write
\[
\Psi_j(X)=T_j^\dagger(I_B\otimes X)T_j,
 \qquad R_j=\operatorname{Tr}_B(T_jT_j^\dagger).
\tag{B22.54}
\]
This is completely positive with effect `R_j`: `Tr Psi_j(X)=Tr R_j X`.
The all-replacer bound (B22.51) makes `R_j` strictly positive, although its
smallest eigenvalue can be exponentially small. Define
\[
\widetilde\Psi_j(X)
 =\Psi_j(R_j^{-1/2}XR_j^{-1/2}),\qquad
 \widetilde T_j=(I_B\otimes R_j^{-1/2})T_j.
\tag{B22.55}
\]
Then `Tr_B tilde T_j tilde T_j^dag=I`, so `tilde Psi_j` is CPTP. Since
`tilde T_j` is square invertible, it is an order embedding:
`tilde Psi_j(X)>=0` if and only if `X>=0`. More explicitly,
`tilde T_j tilde T_j^dag` is positive definite and has partial trace `I`.
With the same fixed conjugate-vectorization convention as (B22.43), it is
the Choi matrix of an auxiliary full-Choi channel whose complement is
`tilde Psi_j`, up to a fixed bath isometry.

For `A=A_(A,j)>0`, put `m_j=Tr R_j A`. The exact leading normalized birth
relation is
\[
\frac{A_{E,j}}{\operatorname{Tr}A_{E,j}}
 =\widetilde\Psi_j\left(
 \frac{R_j^{1/2}A_{A,j}R_j^{1/2}}{m_j}\right),
 \qquad m_j=\operatorname{Tr}A_{E,j}.
\tag{B22.56}
\]
Thus normalization produces a Bayes-type spectral tilt of the input birth
state, with its actual probability `m_j`. It is not the same input block
`A/Tr A` unless the effect acts as a scalar there.

There is a further exact recurrence containing the physical generator.
For a physical transposition `e`, one more word gives
`U_e^X S_j^X subset S_(j+1)^X`. Since the transposition representation is
Hermitian and involutive, its block matrix in the birth increments is
tridiagonal:
\[
P_i^XU_e^XP_j^X=0\quad\text{if }|i-j|>1,\qquad X=A,E.
\tag{B22.57}
\]
Taking the adjoint of (B22.44) for a transposition gives
`T U_e^E=(bar U_e^B tensor U_e^A)T`. Let
\[
D_{ij}^e=(I_B\otimes P_i^A)
     (\overline{U_e^B}\otimes U_e^A)(I_B\otimes P_j^A).
\tag{B22.58}
\]
The upper-neighbor block of this identity is particularly simple:
\[
\boxed{D_{j,j+1}^eT_{j+1}
        =T_j(P_j^EU_e^EP_{j+1}^E).}
\tag{B22.59}
\]
To check that no term was silently dropped, in `(TU_e^E)_(j,j+1)`
triangularity forces the summation index at most `j`, while tridiagonality
forces it at least `j`; in `((bar U_B tensor U_A)T)_(j,j+1)` the two
restrictions force it to equal `j+1`.

Equations (B22.53), (B22.56), and (B22.59) together are a closed algebraic
representation of the actual compatible birth boundary. Replacing each
block merely by an arbitrary normalized full-Choi channel would forget the
physical weighted Pauli and recurrence constraints. The generic bound
`R_j>= (4p/3)^n I` alone also permits exponential normalization costs. The
next proposition shows that this is a genuine issue for actual physical
swaps, even very close to the optimum in score per spin.

## B22.10. A two-site root can have exponentially small actual first-birth effect

This proposition concerns a normalization effect, not a violation of a
properly probability-weighted information budget.

Use the physical four-spin states (B22.12). On `k` modules let
\[
|u\rangle=|0_L\rangle^{\otimes k},\quad
 |v\rangle=|1_L\rangle^{\otimes k},\quad
 |\psi_\pm^{(k)}\rangle=(|u\rangle\pm|v\rangle)/\sqrt2.
\tag{B22.60}
\]
These are legal vectors of the complete singlet `A_(4k)`. The physical
swap of sites `1,2` in just the first module sends `psi_+` to `-psi_-`.
Let `rho_+=|psi_+><psi_+|`, `rho_-=|psi_-><psi_-|`, use the actual
`K_(4k,p)`, and define the entire-bath newborn mass
\[
c_E^{(k)}=\operatorname{Tr}
   (I-\operatorname{supp}K^c(\rho_+))K^c(\rho_-).
\tag{B22.61}
\]
Then for every `0<p<1/4`,
\[
\boxed{
 0<c_E^{(k)}\le \zeta_p^k\le(\sqrt{65}/9)^k,
 \quad
 \zeta_p=\sqrt{ab}+\sqrt{(1-a)(1-b)},
 \quad a=\frac{1+3\eta^2}{4},\ b=\frac{1-\eta^2}{4},\
 \eta=1-4p/3.
 }
\tag{B22.62}
\]
The strict lower inequality follows, for instance, from the actual full
Choi lower bound and `rho_+ rho_-=0`; only the upper bound is needed below.

Here is a direct proof that retains the whole true bath. The pure-state
inverse-output identity (B22.20), valid for any two orthogonal pure inputs,
gives
\[
1-c_E^{(k)}
 =\operatorname{Tr}X\beta^{-1}X^\dagger,\qquad
 \beta=K(\rho_+)>0,\quad
 X=K(|\psi_-\rangle\langle\psi_+|).
\tag{B22.63}
\]
This is an identity for the original complement, not for a measured bath.
Bob now performs the following legitimate measurement solely to obtain an
upper bound on `c_E`. In each module measure whether physical pair `12` is
in its singlet. For its projector `P_s`, local depolarization satisfies
\[
(\mathcal N_p\otimes\mathcal N_p)^\dagger(P_s)
 =\eta^2P_s+(1-\eta^2)I/4.
\tag{B22.64}
\]
Indeed `P_s=(I-sum_a sigma_a tensor sigma_a)/4` and each Pauli is multiplied
by `eta` by the physical channel. The other two sites are traced. Restricted
to the logical pair `0_L,1_L`, this effect is diagonal with the two
probabilities `a,b`. Consequently every off-diagonal `u,v` matrix element
of this product measurement vanishes. With
`P_0=Bern(a)^(tensor k)`, `P_1=Bern(b)^(tensor k)`, its classical output obeys
\[
\mathcal M(\beta)(z)=\frac{P_0(z)+P_1(z)}2,\qquad
 \mathcal M(X)(z)=\frac{P_0(z)-P_1(z)}2.
\tag{B22.65}
\]

For completeness, the required quadratic data processing also holds for
the possibly non-Hermitian `X`. The positive block matrix
\[
\begin{pmatrix}X\beta^{-1}X^\dagger&X\\X^\dagger&\beta\end{pmatrix}
 =\begin{pmatrix}X\beta^{-1/2}\\\beta^{1/2}\end{pmatrix}
  \begin{pmatrix}\beta^{-1/2}X^\dagger&\beta^{1/2}\end{pmatrix}
 \succeq0
\tag{B22.66}
\]
remains positive under `id_2 tensor M`. Taking its Schur complement in
each classical output block and summing proves
\[
\operatorname{Tr}X\beta^{-1}X^\dagger
 \ge\sum_z\frac{|\mathcal M(X)(z)|^2}{\mathcal M(\beta)(z)}.
\tag{B22.67}
\]
Equations (B22.63)-(B22.67) therefore imply
\[
\begin{aligned}
 c_E^{(k)}
 &\le1-\frac12\sum_z\frac{(P_0(z)-P_1(z))^2}{P_0(z)+P_1(z)}\\
 &=2\sum_z\frac{P_0(z)P_1(z)}{P_0(z)+P_1(z)}\\
 &\le\sum_z\sqrt{P_0(z)P_1(z)}=\zeta_p^k.
 \end{aligned}
\tag{B22.68}
\]
The middle inequality is `2xy/(x+y)<=sqrt(xy)`. Finally the classical
fidelity/total-variation inequality is elementary by Cauchy-Schwarz:
\[
\tfrac12\sum_z|P(z)-Q(z)|
 \le\sqrt{1-\left(\sum_z\sqrt{P(z)Q(z)}\right)^2}.
\tag{B22.69}
\]
For single Bernoulli laws its left side is `a-b=eta^2>=4/9`; hence
`zeta_p<=sqrt(1-eta^4)<=sqrt(65)/9`. This proves the uniform bound.

Connect the statement to the actual first birth effect in (B22.54).
The initial input support is `span psi_+`, and `psi_-` is a unit vector in
the first physical-word increment `P_1^A`: it is orthogonal to `psi_+` and
is produced by a single physical transposition. The output `K^c(rho_-)`
is supported in `S_1^E`, so its compression to the complement of `S_0^E`
equals its compression to `P_1^E`. Triangularity (B22.47) then gives
\[
\boxed{\langle\psi_-|R_1|\psi_-\rangle=c_E^{(k)},
 \qquad\lambda_{\min}(R_1)\le(\sqrt{65}/9)^k.}
\tag{B22.70}
\]
Although the root acts on only two physical spins, no uniform or
inverse-polynomial lower bound for all normalized first-birth effects can
follow just from this local support. A bound weighted by the actual birth
probability is not excluded.

### The same small effect persists for rate-near-optimal inputs

Let `N` be even, `4k<=N-2`, and choose an exact optimizer
`alpha_(N-4k)` in the complete smaller singlet. The legal global input
\[
\rho_N=\alpha_{N-4k}\otimes\rho_+,
 \quad \sigma_N=\alpha_{N-4k}\otimes\rho_-
\tag{B22.71}
\]
uses the core on the first `N-4k` spins and the cat on the remaining spins;
the root is the physical pair in its first module. A pure input has
`S(B)=S(E)` and score zero. Actual noise and the whole complement factor
over these disjoint modules, so the score is additive:
\[
t(\rho_N)=a_{N-4k},\qquad
 \boxed{0\le a_N-t(\rho_N)\le64k.}
\tag{B22.72}
\]
The last inequality is the inherited constant-cost length reduction.
Writing the core bath as `epsilon_0`, its support projector is `P_0` and
`Tr P_0 epsilon_0=1`. Consequently
\[
\begin{aligned}
 &\operatorname{Tr}(I-P_0\otimes\operatorname{supp}\epsilon_+)
        (\epsilon_0\otimes\epsilon_-)\\
 &\hspace{35mm}=1-\operatorname{Tr}(\operatorname{supp}\epsilon_+)\epsilon_-
  =c_E^{(k)}.
 \end{aligned}
\tag{B22.73}
\]
Thus the first-birth Rayleigh quotient in the full `N`-spin filtration has
the same upper bound: if `Q=supp alpha_(N-4k) tensor rho_-` then `Q` lies
in `P_1^A`, and the density `sigma_N` satisfies
`Tr R_1 sigma_N=c_E^(k)`. In particular `lambda_min R_1<=c_E^(k)`.
Taking `k=ceil((ln N)^2)` when permitted yields an `O((ln N)^2)` score
deficit and a first-birth effect smaller than every inverse power of `N`,
uniformly for all `0<p<1/4`. The family is rate-near-optimal; this alone
does not assert that the chosen core optimizer is mixed or high rank.

An optional explicit high-rank strengthening holds in a low-noise interval.
For `0<p<=1/256`, write `h_4(p)=h_2(p)+p log_2 3`. Physical unitality gives
`S(K_4(omega_4))>=S(omega_4)=1`; dephasing the true bath to its physical
Pauli label can only increase entropy and has entropy `4h_4(p)`. Hence
\[
t_{K_4}(\omega_4)\ge1-8h_4(p)>5/8,
\tag{B22.74}
\]
where `h_4(p)<=p log_2(3e/p)<12/256=3/64`; the last bound follows from
monotonicity of `p log(3e/p)` here and `768e<4096`. Product four-spin inputs
and a pure two-spin singlet if needed therefore imply, for any even `m`,
\[
a_m\ge\tfrac58\lfloor m/4\rfloor.
\tag{B22.75}
\]
Since `t(alpha)<=S(alpha)<=log_2 rank alpha`, every exact optimizer on
this core has rank at least `2^((5/8) floor(m/4))`. On this explicit
parameter interval, (B22.71) is consequently an exponentially high-rank,
polylogarithmic-deficit family with a superpolynomially small birth effect.
No numerical observation or preferred isolated noise parameter enters
any of these statements.

## B22.11. The probability-weighted born kernel is stable without normalization

The small-effect example does not obstruct working directly with the
unnormalized physical kernel. If `C,D>=0`, `m=Tr(C+D)`, and `m>0`, the cq
identity (B22.10) gives
\[
0\le\Omega(C,D)
 \le m h_2\!\left(\frac{\operatorname{Tr}C}{m}\right)\le m.
\tag{B22.76}
\]
Apply this to the actual birth map `Psi_j` with effect `R_j`. Its exact
weighted version is
\[
\boxed{
 \begin{aligned}
 0&\le\Omega(\Psi_j(C),\Psi_j(D))\\
 &\le m_j h_2\!\left(\frac{\operatorname{Tr}R_jC}{m_j}\right)
 \le m_j,\qquad
 m_j=\operatorname{Tr}R_j(C+D).
 \end{aligned}}
\tag{B22.77}
\]
There is no inverse of `R_j` and no division cost when `m_j` tends to zero.
For example the identical newborn matrices in the cat root have
`Omega(C_E,C_E)=2c_E^(k)`, exponentially small rather than large.

For the general rare two-event kernel, the root branch's one-cut
shorted-Choi map has the same effect bound `R<=I`, so its newborn input
matrices obey
`C_(E,e)=Psi(C_(A,e))`, `C_(E,f)=Psi(C_(A,f))`, up to a fixed bath isometry.
With
`m_A=Tr(C_(A,e)+C_(A,f))<=2`, (B22.8) and the faithful Bob output imply
the all-block coefficient bound
\[
\boxed{0\le\lim_{q\downarrow0}\Gamma_{ef}(q;\rho)/q
 \le3m_A\le6.}
\tag{B22.78}
\]
All constants are independent of the physical block size, bath dimension,
and the positive noise parameter. The limit is still taken at fixed block
size and fixed positive noise; this does not assert a uniform error term
or continuity of that coefficient at `p=0`.

Thus the normalization obstruction has a precise scope. It rules out
claiming that every normalized birth channel is uniformly well-conditioned,
even for rate-near-optimal actual inputs. It does not rule out an estimate
that charges the genuine branch probability. The remaining task is to
control the **signed joint-minus-external-local sum** of such probabilities
and conditional label uncertainties, including repeated exposure of roots
and all within-birth coherences. Neither the bound (B22.77) nor the
one-retained-root budget alone gives that cumulative estimate.

## B22.12. The whole environment-birth record is an actual input POVM

The normalization effects `R_j` are only diagonal compressions of a
complete physical instrument. For the same actual filtration define
\[
\mathsf E_j=\operatorname{Tr}_B(TP_j^ET^\dagger),\qquad
 \mathcal I_j(X)=P_j^ET^\dagger(I_B\otimes X)TP_j^E.
\tag{B22.79}
\]
Each `mathsf E_j>=0`, and the trace-preserving complement gives
\[
\boxed{\sum_j\mathsf E_j=I_A,\qquad
 \operatorname{Tr}\mathcal I_j(X)=\operatorname{Tr}\mathsf E_jX.}
\tag{B22.80}
\]
Indeed the environment increments sum to the identity on the whole common
actual bath support, and `Tr_B TT^dag=I_A`. The triangle (B22.47) also gives
\[
\boxed{\mathsf E_j\mathcal S_{j-1}^A=0,\qquad
 P_j^A\mathsf E_jP_j^A=R_j.}
\tag{B22.81}
\]
The first follows because every input row of `TP_j^E` in `S_(j-1)^A`
vanishes. The second follows by selecting its diagonal input block.
Thus the actual probability of environment birth label `j` is
`Tr mathsf E_j rho(t)`, and not in general `Tr R_j P_j^A rho(t)P_j^A`:
higher layers and their coherences in (B22.53) remain relevant.

The map `X -> sum_j |j><j| tensor I_j(X)` is CPTP. It can therefore be
used as one common legal comparison instrument for two actual inputs,
retaining the output block and its record. Its unflagged output is the
pinched true bath, so it cannot replace the original complement without
paying the coherence entropy from (B22.30). It does not identify
independently normalized birth blocks as the outputs of a common input
channel.

The same geometry holds for a common comparison filtration initialized by
`P_0=supp(tau+alpha tensor alpha)`: `T`, its triangular decomposition,
the common birth POVM, the Schur effects and all finite-time block identities
remain valid for both states. A strict soft mixture of those initial states
is faithful on that common `P_0`, and its leading nonzero birth matrices are
faithful. For either individual initial state, however, the leading matrix
in a common block can have smaller support or even vanish. The individual
normalized block entropy need not be analytic at zero on this common
filtration. No such analyticity assertion is used in the entropy bound or
the common instrument representation.

## B22.13. Common-compensator continuity improves the endpoint representation error

This last refinement changes only the explicit error of the representation;
it does not bound its unknown signed within-birth sum.

For any projective decomposition with at most `r` outcomes define its
efficient measurement entropy reduction
\[
F_{\mathcal P}(\rho)=S(\rho)-\sum_jq_jS(\rho_j),\qquad
 0\le F_{\mathcal P}(\rho)\le\log_2r.
\tag{B22.82}
\]
It has a dimension-independent continuity modulus. If
`delta=||rho-sigma||_1/2`, then
\[
\boxed{|F_{\mathcal P}(\rho)-F_{\mathcal P}(\sigma)|
 \le f_r(\delta):=\delta\log_2r+
 (1+\delta)h_2\!\left(\frac{\delta}{1+\delta}\right).}
\tag{B22.83}
\]
To prove it without two separate entropy continuity costs, consider a binary
mixture `omega=p rho_0+(1-p)rho_1`. Denote the mixture label by `L`, and
let the projective instrument produce the retained block `Z` and outcome
`J`. Directly expanding the conditional entropy of `Z` gives the exact
mixing defect
\[
\begin{aligned}
 \kappa
 &:=F_{\mathcal P}(\omega)-pF_{\mathcal P}(\rho_0)
          -(1-p)F_{\mathcal P}(\rho_1)\\
 &=\chi(\{p,\rho_0;1-p,\rho_1\})-I(L:Z\mid J).
 \end{aligned}
\tag{B22.84}
\]
Data processing through the common instrument implies
`I(L:JZ)<=chi`, while `I(L:Z|J)>=0`. Hence
`0<=I(L:J)<=kappa<=chi<=h2(p)`. In particular `F_P` is concave with a
binary mixing defect in `[0,h2(p)]`. Use the Jordan common-state
construction used to prove (B22.23), now with range `[0,log r]`, to obtain (B22.83).
This proof applies to singular states and does not need within-block
analyticity. The right side is increasing for `0<=delta<=1`.

For exact optimizers `tau` and `alpha` at blocklength `m`, set
`sigma=alpha tensor alpha`, and use one common birth filtration starting
from `supp(tau+sigma)`, on the actual two-block input and entire bath.
It has at most `r_m=2m-1` layers. Define
\[
d(\rho)=F_{\mathcal P_A}(\rho)+2F_{\mathcal P_E}(K^c\rho),
 \qquad\widehat t(\rho)=t(\rho)+d(\rho),
\tag{B22.85}
\]
where `K` here means the actual two-block channel. Its common signed
within-birth loss is
\[
\widehat W_m(t)
 =[b_m-\widehat t(\tau_t)]
  -[2a_m-\widehat t(\sigma_t)],\quad
 \tau_t=(P_{m,t}\otimes P_{m,t})\tau,
 \quad\sigma_t=(P_{m,t}\otimes P_{m,t})\sigma.
\tag{B22.86}
\]
At time zero both compensators vanish because the two initial supports
are contained in the common zeroth layer. Contractivity of the true
complement and (B22.83) give, with
`delta_t=||tau_t-sigma_t||_1/2`,
\[
|d(\tau_t)-d(\sigma_t)|\le3f_{r_m}(\delta_t).
\tag{B22.87}
\]

Use the inherited actual central-shuffle entropy contraction from C21.10:
each of `tau_t,sigma_t` has relative entropy to `omega_m tensor omega_m`
at most `2 log_2 d_m exp[-t/(m-1)]`. Pinsker and a triangle inequality
therefore yield
\[
\delta_t\le2\sqrt{\ln2\,\log_2d_m\,e^{-t/(m-1)}}.
\tag{B22.88}
\]
Read the endpoint at the still explicit, slightly longer time
\[
t'_m=3(m-1)\ln m,\qquad x=2\sqrt{\ln2},\qquad
 C=1+\log_2(2e/x).
\tag{B22.89}
\]
For all even `m>=2`, `delta_(t'_m)<=x/m<=1`. The original exact score
endpoint estimate is at most `8/m^2`. Since `log r_m<=log(2m)` and
`(1+delta)h2(delta/(1+delta))<=delta log2(2e/delta)` for `delta<=1`,
(B22.87) proves
\[
\boxed{
 |G_m-\widehat W_m(t'_m)|
 \le\frac8{m^2}+\frac{3x}{m}(2\log_2m+C).
 }
\tag{B22.90}
\]
Finally, sum finite dyadic differences and then pass to the convergent
series. The identities `sum_j 4^-j=4/3`, `sum_j j4^-j=4/9`, and
`sum_j8^-j=8/7` give the explicit error
\[
\boxed{
 \left|T_G(n)-\sum_{j\ge0}
 \frac{\widehat W_{2^jn}(t'_{2^jn})}{2^{j+1}n}\right|
 \le\frac{32}{7n^3}
 +\frac{2x}{n^2}(2\log_2n+C+2/3).
 }
\tag{B22.91}
\]
The comparison sum is absolutely convergent because its difference from
the nonnegative convergent gain series is absolutely summable by
(B22.90). This improves the common-filtration representation error to
`O(log n/n^2)` by endpoint cancellation and a longer legal shuffle.
The new right side is **not** an upper bound for `T_G`: the signed sum
inside the absolute value remains to be controlled.


\clearpage

# C22 - scale-adapted shuffle horizons, complete history truncation, and cumulative obstructions

All logarithms are base 2 unless written `ln`. The channel, full singlet domain, full reference, and complete true environment are those frozen in `../TARGET.md`. The effective actual gain tail remains **open**. This chapter proves legal reductions with explicit errors, strengthens a cumulative-cost obstruction, and states a quantitative conditional closure interface without pretending its missing hypotheses have been established.

## C22.1. Frozen quantities and the imported all-time estimate

For even n let A_n=M_(n,0), d_n=dim A_n, K=K_(n,p), and
\[
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho),\quad
 a_n=\max_\rho t_K(\rho),\quad
 b_n=\max_\tau t_{K\otimes K}(\tau),\quad G_n=b_n-2a_n.
\tag{C22.1}
\]
The joint input domain is A_n tensor A_n. Fix any exact local optimizer alpha and exact joint optimizer tau. Define
\[
\mathcal T_n=\binom n2^{-1}\sum_{i<j}\operatorname{Ad}_{S_{ij}},\qquad
 \mathcal P_{n,t}=\exp[t(\mathcal T_n-\mathrm{id})],
\tag{C22.2}
\]
and
\[
W_n(t)=\{b_n-t_{K\otimes K}[(\mathcal P_{n,t}\otimes\mathcal P_{n,t})\tau]\}
 -2\{a_n-t_K(\mathcal P_{n,t}\alpha)\}.
\tag{C22.3}
\]
Round21 Theorem C21.1 proves, for every t>=0,
\[
|G_n-W_n(t)|\le 8\log_2d_n\,e^{-t/(n-1)}\le8n e^{-t/(n-1)}.
\tag{C22.4}
\]
Its physical inputs are the irreducibility of the singlet permutation representation, actual covariance of both K and Kc, and the complete random-transposition MLSI of Gao-Rouze, arXiv:2102.04146v3, Proposition 7.3 and Example 7.4. The normalization is total event rate 1 in (C22.2), hence entropy decay exp[-t/(n-1)]. No fixed-p test or approximate singlet is used.

## C22.2. An effective scale-adapted time reduction

Let psi(m)>=0 be any explicitly specified function and choose
\[
u_m=(m-1)\psi(m),\qquad q_m=e^{-\psi(m)}.
\tag{C22.5}
\]
Write m_j=2^j n. Applying (C22.4) to a finite number of scales gives
\[
\left|\sum_{j=0}^{J-1}\frac{G_{m_j}}{2m_j}
 -\sum_{j=0}^{J-1}\frac{W_{m_j}(u_{m_j})}{2m_j}\right|
 \le4\sum_{j=0}^{J-1}q_{m_j}.
\tag{C22.6}
\]
If the right-hand series has an explicit convergent bound, the inherited absolute convergence of the nonnegative G-tail and |W_m|<=G_m+8m q_m show that the W-series is also absolutely convergent. Taking the limit of these finite sums yields
\[
\boxed{\left|T_G(n,p)-\sum_{j\ge0}\frac{W_{2^jn}(u_{2^jn})}{2^{j+1}n}\right|
 \le B_\psi(n):=4\sum_{j\ge0}e^{-\psi(2^jn)}.}
\tag{C22.7}
\]
This is a reduction of the unknown signed quantity with a controlled outer boundary. It is not an upper bound on that unknown signed sum.

### A simple O(log log n)-layer horizon

Set x_m=1+ln m and, for any fixed gamma>1,
\[
\psi_\gamma(m)=\gamma\ln x_m,\qquad q_m=x_m^{-\gamma}.
\tag{C22.8}
\]
Since x_(2^jn)=x_n+j ln2, the decreasing-function integral test gives
\[
\begin{aligned}
 B_\gamma(n)
 &\le4\left[x_n^{-\gamma}+\int_0^\infty(x_n+s\ln2)^{-\gamma}ds\right]\\
 &=\boxed{4\left[x_n^{-\gamma}+\frac{x_n^{1-\gamma}}{(\gamma-1)\ln2}\right]}\longrightarrow0.
 \end{aligned}
\tag{C22.9}
\]
Thus one can stop the same actual auxiliary shuffle at u_n=gamma(n-1)ln(1+ln n), instead of (n-1)ln n, while retaining an effective vanishing dyadic boundary. With slabs of length theta n the number of slabs is O(log log n), not O(log n). This reduces a real growing-time burden. It trades the original 8/n outer error for the slower explicit error (C22.9).

### Near-borderline horizon

For delta>0 put y_m=ln(e x_m)=1+ln x_m and
\[
\psi_\delta(m)=\ln x_m+(1+\delta)\ln y_m,
 \qquad q_m=\frac1{x_m y_m^{1+\delta}}.
\tag{C22.10}
\]
Again the integral test, now using dy/dx=1/x, gives
\[
\boxed{B_\delta(n)\le4\left[\frac1{x_n y_n^{1+\delta}}
 +\frac{y_n^{-\delta}}{\delta\ln2}\right]}\longrightarrow0.
\tag{C22.11}
\]
The horizon has leading growth (n-1)ln ln n, with an extra (1+delta)(n-1)ln ln ln n needed in this summability estimate. An additive constant c>=0 in either psi simply multiplies B by e^(-c), at an extra O(c) slabs.

### A sharp boundary for this particular budgeting method

Suppose, along a dyadic ray m_j=2^jn, that
\[
\psi(m_j)\le\ln(1+\ln m_j)+C
\tag{C22.12}
\]
for all sufficiently large j. Then
\[
q_{m_j}\ge\frac{e^{-C}}{1+\ln n+j\ln2},
\tag{C22.13}
\]
whose sum diverges. Therefore a nonnegative per-scale budget based only on the upper estimate (C22.4) cannot stop this early and still obtain a summable outer error. This does not prove divergence of the true signed residuals, nor rule out additional cancellations beyond (C22.4).

## C22.3. The same late-flow reduction retains arbitrary quantum memory

For an arbitrary finite quantum memory C and rho_AC, keep C untouched by physical permutations and K. Define the helper score
\[
t_{K|C}(\rho)=2S(B|C)-2S(E|C)-S(A|C).
\tag{C22.14}
\]
This is a boundary helper; it is not a replacement for the operational full-purifier score (C22.1).

Let omega=I_A/d_n and sigma_X=K_X(omega), where K_A=id, K_B=K, K_E=Kc. The complete physical twirl maps rho_XC to sigma_X tensor rho_C. Since log sigma_X is fixed by this twirl, on the support of rho_C we have
\[
D_X^C:=D(\rho_{XC}\|\sigma_X\otimes\rho_C)
 =S(\sigma_X)-S(X|C)_\rho.
\tag{C22.15}
\]
Consequently
\[
F_{K|C}:=t_{K|C}(\rho)-t_K(\omega)
 =D_A^C+2D_E^C-2D_B^C,
 \qquad -D_A^C\le F_{K|C}\le3D_A^C.
\tag{C22.16}
\]
Here data processing gives D_B^C,D_E^C<=D_A^C. Also
\[
D_A^C=\log_2d_n-S(A|C)\le2\log_2d_n.
\tag{C22.17}
\]
Complete MLSI therefore gives, with q=e^(-t/(n-1)),
\[
D_A^C[(\mathcal P_{n,t}\otimes\mathrm{id}_C)\rho]
 \le2q\log_2d_n,
 \qquad |F_{K|C}(\rho_t)|\le6q\log_2d_n.
\tag{C22.18}
\]
For a joint domain A_n tensor A_n, the corresponding initial bound is 4log d_n. Comparing a joint helper with twice a local helper, the two-sided range in (C22.16) yields the dimension-free-in-C bound
\[
|F_{K\otimes K|C_J}(\tau_t)-2F_{K|C_L}(\rho_t)|
 \le16q\log_2d_n.
\tag{C22.19}
\]
This allows late shuffle evolution to be discarded without measuring or bounding the dimension of a carried quantum boundary. It does not bound the earlier signed contributions.

## C22.4. Poisson history and a complete short-slab truncation

Let theta=1/(8e). A slab has length Delta<=theta n. The actual shuffle has the Poisson expansion
\[
\mathcal P_{n,\Delta}=e^{-\Delta}\sum_{r\ge0}\frac{\Delta^r}{r!}\mathcal T_n^r.
\tag{C22.20}
\]
It is the mean of the ordered word U_H=S_(e_r)...S_(e_1), where r is Poisson(Delta) and the e_i are independent uniform unordered pairs. Poisson thinning makes the event counts on all pairs independent Poisson(Delta/M), M=binom(n,2). Its support graph is therefore exactly G(n,q), with
\[
q=1-e^{-\Delta/M}\le\frac{\Delta}{M}\le\frac{2\theta}{n-1}.
\tag{C22.21}
\]
For k>=2 and k<=n, any connected component of at least k vertices contains a connected k-set and hence a spanning tree. Union-bound over a distinguished vertex, its k-1 partners and Cayley trees gives
\[
\begin{aligned}
 \Pr\{\max|\mathrm{component}|\ge k\}
 &\le n\binom{n-1}{k-1}k^{k-2}q^{k-1}\\
 &\le n\frac{k^{k-2}(2\theta)^{k-1}}{(k-1)!}\\
 &\le en(2e\theta)^{k-1}=en4^{1-k}.
 \end{aligned}
\tag{C22.22}
\]
The last inequality follows from (k-1)!>=((k-1)/e)^(k-1) and (k/(k-1))^(k-1)<=e. For k>n the probability is exactly zero.

Divide any chosen horizon u_n>0 into L_n=ceil[u_n/(theta n)] slabs, all of length <=theta n. For each slab replace its word by the identity if its support graph has a component >=k. This is an actual random physical permutation channel, denoted \(\widetilde P_n\) after all slabs. The bad event is permutation invariant; the modified word law remains invariant under relabeling the n physical sites. It preserves A_n and intertwines with both K and Kc. No trace over the true bath or its coherences is involved.

Couple the original and modified words by using the same underlying Poisson events. They agree unless a bad slab occurs. For one block the failure probability is <=L_n en4^(1-k). For two independent blocks it is <=
\[
\epsilon_n^{\rm graph}=\min\{1,2L_nen4^{1-k}\}.
\tag{C22.23}
\]
For every input with an arbitrary untouched memory C,
\[
\frac12\left\|[(\mathcal P_{n,u_n}\otimes\mathcal P_{n,u_n})\otimes\mathrm{id}_C](\rho)
 -[(\widetilde P_n\otimes\widetilde P_n)\otimes\mathrm{id}_C](\rho)\right\|_1
 \le\epsilon_n^{\rm graph}.
\tag{C22.24}
\]
Indeed the two output states are convex mixtures of coupled histories; on agreement they are identical and on disagreement trace distance is at most 1. The argument is dimension independent in C. Equivalently the diamond-norm channel difference is at most 2epsilon. It does not compare old purifiers of different means.

### A cutoff with particularly simple global constants

Choose
\[
k_n=1+\left\lceil\log_4(2eL_n n^5)\right\rceil.
\tag{C22.25}
\]
Then (C22.23) is <=n^(-4), or zero if k_n>n. For the coarse horizons above, k_n=O(log n) and L_n=O(log log n). The extra log L_n compared with the preliminary cutoff in TARGET.md buys a simpler uniform error bound.

## C22.5. Score and dyadic errors of the graph truncation

At trace distance epsilon, the entropy continuity estimate on a d-dimensional system is
\[
|S(\rho)-S(\sigma)|\le\epsilon\log_2d+\bar h_2(\epsilon),\quad
 \bar h_2(x)=h_2(\min\{x,1/2\}).
\tag{C22.26}
\]
This slightly loose form is valid for every 0<=epsilon<=1 and d>=1. It follows from the sharp finite-dimensional entropy continuity bound, or the elementary mixture proof with the same loose dimension factor. Since dim A_n<=2^n, dim B=2^n and the actual Pauli bath has dim E=4^n, data processing and (C22.26) give
\[
|t_K(\rho)-t_K(\sigma)|\le7n\epsilon+5\bar h_2(\epsilon).
\tag{C22.27}
\]
On the joint domain the first term is 14n epsilon. Thus if \(\widetilde W_n\) is (C22.3) with the truncated endpoint shuffles,
\[
|W_n(u_n)-\widetilde W_n|
 \le28n\epsilon_n+15\bar h_2(\epsilon_n).
\tag{C22.28}
\]
For (C22.25), epsilon_n<=n^(-4)<=1/16, hence
\[
\eta_n:=28n^{-3}+15h_2(n^{-4})
 \le28n^{-3}+15n^{-4}(4\log_2n+\log_2e).
\tag{C22.29}
\]
The scalar inequality h_2(x)<=x log_2(e/x) follows from -(1-x)ln(1-x)<=x. Summing the geometric and arithmetico-geometric series exactly gives
\[
\boxed{
 \sum_{j\ge0}\frac{\eta_{2^jn}}{2^{j+1}n}
 \le E_{\rm graph}(n):=
 \frac{224}{15n^4}
 +\frac{240(4\log_2n+\log_2e)}{31n^5}
 +\frac{960}{961n^5}.}
\tag{C22.30}
\]
For example, the first term is 14n^(-4)/(1-2^(-4)); the last term uses sum_j j r^j=r/(1-r)^2 with r=2^(-5). Combining finite sums first, then passing to the absolutely convergent limit, proves
\[
\boxed{
 \left|T_G(n,p)-\sum_{j\ge0}\frac{\widetilde W_{2^jn}}{2^{j+1}n}\right|
 \le B_\psi(n)+E_{\rm graph}(n).}
\tag{C22.31}
\]
This is an explicit, all-block, all-p reduction to O(log log n) short layers with O(log n) support components. Its remaining relative signed sum is still unknown.

If a boundary helper t_(K|C) is required, Winter's conditional-entropy continuity bound (arXiv:1507.07775, Lemma 2) gives
\[
|t_{K|C}(\rho)-t_{K|C}(\sigma)|
 \le14n\epsilon+5g(\epsilon),\quad
 g(x)=(1+x)h_2(x/(1+x)).
\tag{C22.32}
\]
The analogous relative joint-minus-two-local error is <=56n epsilon+15g(epsilon), independent of dim C. This variant does not discard quantum boundary memory.

## C22.6. An event-count cutoff for future cut-error budgets

Graph component size does not bound repeated events within that component. If a diagram expansion introduces a term per event, a separate event-count cutoff is needed.

For one block across the whole horizon u_n, the total event count R is Poisson(mu), mu=u_n. Its generating function at 2 is E 2^R=e^mu. Hence for any a>=0,
\[
\Pr\{R\ge2\mu+a\}
 \le e^\mu 2^{-2\mu-a}
 =e^{-(2\ln2-1)\mu}2^{-a}\le2^{-a}.
\tag{C22.33}
\]
Taking
\[
R_{\max}(n)=\left\lceil2u_n+7\log_2n\right\rceil
\tag{C22.34}
\]
makes the failure probability for one block <=n^(-7), and for either of the two blocks <=2n^(-7)<=n^(-6). Apply this replacement separately in each block, so the two endpoint shuffles remain independent channels and the baseline alpha tensor alpha remains a product of their local means. Relabel replaced words by the empty word when counting effective events. Merging these records does not change any Holevo information because all their conditional output states are identical for every input. Replacing such full histories by identity is again a legal covariant random permutation. It can be coupled after the graph truncation with additional trace-distance error <=n^(-6). The extra relative score error is <=28n^(-5)+15h_2(n^(-6)); its dyadic tail is explicitly bounded by
\[
E_{\rm event}(n)=\frac{896}{63n^6}
 +\frac{960(6\log_2n+\log_2e)}{127n^7}
 +\frac{5760}{16129n^7}.
\tag{C22.35}
\]
The calculation is the same as (C22.30), with powers 6 and 7. On the good histories a proposed expansion with at most c cuts per event has at most
\[
N_n\le2cR_{\max}(n)=O(n\log\log n)
\tag{C22.36}
\]
cuts for the horizons (C22.8)/(C22.10). It remains a proof obligation to show a particular expansion uses O(R) cuts: enumerating all pairs of events would instead introduce O(R^2) terms and can destroy a sublinear error budget.

## C22.7. Extensive optimizer loss already occurs at a linear horizon

The prior obstruction can be strengthened from t~n ln n to a fixed number of macroscopic slabs. For p in [1/8,1/4), Round21 gives
\[
t_K(\omega_n)\le-n/4+6\log_2(n+1),\qquad a_n,b_n\ge0.
\tag{C22.37}
\]
The canonical score estimate and MLSI imply, for q=e^(-t/(n-1)),
\[
\begin{aligned}
 L_J(n,p,t)&\ge n/2-12\log_2(n+1)-6nq,\\
 L_L(n,p,t)&\ge n/4-6\log_2(n+1)-3nq.
 \end{aligned}
\tag{C22.38}
\]
Choose s_n=(n-1)ln64, so q=1/64. For n>=1024, log_2(n+1)/n is decreasing and log_2(1025)<11. Therefore
\[
\begin{aligned}
 L_J(n,p,s_n)/n
 &\ge1/2-132/1024-6/64=71/256>1/4,\\
 L_L(n,p,s_n)/n
 &\ge1/4-66/1024-3/64=71/512>1/8.
 \end{aligned}
\tag{C22.39}
\]
Thus
\[
\boxed{L_J(n,p,s_n)\ge n/4,\qquad L_L(n,p,s_n)\ge n/8}
\tag{C22.40}
\]
for every exact joint/local optimizer, every p in that interval and every even n>=1024. There are only O(1) short slabs of length <=theta n up to s_n; small history components do not make either optimizer's individual loss sublinear, even over that early interval. Any argument paying these two positive costs separately therefore misses an essential cancellation already at a linear time horizon.

For completeness the same extensive bounds hold at the coarse gamma=2 horizon u_n=2(n-1)ln(1+ln n), n>=1024. Indeed ln2>2/3 gives q<9/529; the required rational comparisons are 33/256+54/529<1/4 and 33/512+27/529<1/8. Both sides of (C22.40) consequently remain extensive after replacing n ln n by n ln ln n.

## C22.8. Small slab components do not stay small across layers

The cumulative support graph through horizon t has independent edge absence probability exp[-t/M]. At t_n=(n-1)ln n it is exactly
\[
G\big(n,1-e^{-2\ln n/n}\big).
\tag{C22.41}
\]
For a set S of k<=n/2 vertices, the probability it has no edge to its complement is exp[-2k(n-k)ln n/n]. A disconnected graph has such an S. Split the union bound at k=n/4. For k<=n/4,
\[
\binom nk e^{-2k(n-k)\ln n/n}
 \le\frac{n^k}{k!}n^{-3k/2}=\frac{n^{-k/2}}{k!}.
\tag{C22.42}
\]
For n/4<k<=n/2, k(n-k)>=3n^2/16. Summing binomial coefficients by 2^n proves
\[
\Pr\{G\text{ disconnected}\}
 \le e^{n^{-1/2}}-1+e^{n\ln2-(3/8)n\ln n}
 \le2n^{-1/2}\quad(n\ge64).
\tag{C22.43}
\]
The last step follows from e^x-1<= (8/7)x for 0<=x<=1/8, and the second term <=(6/7)n^(-1/2) for n>=64; the exponential term is decreasing faster thereafter (these elementary monotonicities can also be checked by differentiation).

There is a stronger separator obstruction that also applies to the shorter coarse horizons. At t=(n-1)psi(n), any partition A,B,C with |A|,|B|>=n/4 has no A-B edge with probability at most exp[-psi(n)n/8]. There are at most 3^n such labeled partitions, so
\[
\boxed{\Pr\{\exists A,B,C:\ |A|,|B|\ge n/4,\ E(A,B)=\emptyset\}
 \le\min\{1,\exp[n\ln3-n\psi(n)/8]\}.}
\tag{C22.44}
\]
If C has size <n/4 and every component of \(G\setminus C\) has size <=n/2, its components can be grouped into two sets A,B of size >=n/4: choose a component of size in [n/4,n/2] if one exists; otherwise accumulate components until first reaching n/4, giving total <n/2. The remaining vertices have size >=n/4. Therefore (C22.44) also bounds the probability of a 1/2-balanced vertex separator of size <n/4. Whenever psi(n)->infinity, that probability tends to zero. In particular this holds at the O(n ln ln n) and near-borderline horizons above.

Coupling with graph/event truncation only adds the corresponding bad-history probability to (C22.43)/(C22.44). Thus bounding component size within each slab does not supply a persistent small component representation of the whole history. These are statements about the literal support graph, not lower bounds on every possible representation or on the actual signed gain. The special permutation algebra, quantum recovery, or signed cancellation may allow a different compression; this proof does not rule it out.

## C22.9. A quantified, genuinely conditional error aggregation interface

This subsection connects the dimension-free binary-flag estimates developed by A/B to the event count. It is a conditional theorem; its common-tree divergence and comparison hypotheses are not proved here for the actual optimizers.

Let c indexed cut states live on a common probability space (possibly a recorded tree). Suppose each cut has a nonnegative relative-entropy charge d_i, in bits, and a comparison trace distance
\[
\delta_i\le\min\{1,\sqrt{(\ln2)d_i/2}\}.
\tag{C22.45}
\]
This is quantum Pinsker, provided d_i is the relative entropy of the two actual states being compared at that cut. Assume the total expected charge is <=D and the total expected cut count is <=N. By Cauchy-Schwarz on the measure space of all cuts, followed by Jensen for the concave increasing function g(x)=(1+x)h_2(x/(1+x)),
\[
\sum_i\mathbb E\delta_i\le\sqrt{(\ln2)ND/2},\qquad
 \sum_i\mathbb E[\delta_i+g(\delta_i)]
 \le N[x+g(x)],\quad x=\min\{1,\sqrt{(\ln2)D/(2N)}\}.
\tag{C22.46}
\]
For random cut count <N one may pad with zero-cost cuts; or directly use a measure of mass N. The bound also follows when a deterministic cutoff N is available. The formulas are interpreted as zero when N=0.

If each signed two-flag kernel error is <=10[delta_i+g(delta_i)], their cumulative error is <=10N[x+g(x)]. This count-free-in-boundary-dimension estimate remains meaningful for complete quantum side information. Since
\[
g(x)\le x\log_2(2e/x)\quad(0<x\le1),
\tag{C22.47}
\]
the error is O(sqrt(ND)[1+log(N/D)]) when D<=N. In particular N=O(n ln ln n) and D=O(log n) would give O(sqrt(n ln n ln ln n) ln n), which is sublinear and yields a summable dyadic tail. A bounded initial boundary potential and separately summable comparison-state regret would have to be added.

Three cautions are mathematical hypotheses, not bookkeeping preferences:

1. A root relative-entropy budget cannot be charged afresh at every cut. The d_i must form an actual nonnegative common-tree information ledger.
2. A recovery/DPI decrement is not automatically D(rho_i||sigma_i) for the desired physical comparison. This connection must be proved, for example by a compatible recovery construction and the correct trace/fidelity bound.
3. Comparison states must retain the actual K/Kc output relation and external local reoptimization costs. Independent recoveries on A,B,E need not come from one physical input.

This isolates a sufficient scale of error without assuming the missing physical estimate. It does not establish the D=O(log n) or comparator hypotheses.

## C22.10. Coarse stopping tolerates fixed amplification per time layer

There is a useful consequence of the shortened horizon beyond reducing an event count. A physically proved layer estimate need not have a stability constant uniform over all layers: any fixed amplification per layer becomes only polylogarithmic in n.

Here is a precise conditional closure theorem. Suppose an actual boundary-complete expansion of the graph/event-truncated process at the gamma>1 horizon gives nonnegative, independently defined defects E_(n,l) such that
\[
\widetilde W_n\le E_{n,L_n},\qquad
 E_{n,0}\le C_0n^\beta,\qquad
 E_{n,\ell}\le A E_{n,\ell-1}+C_1n^\beta,
\tag{C22.48}
\]
where 0<=beta<1, A>1, C_0,C_1 are explicit and uniform on a declared p-interval. The defects must come from the actual boundary/comparator estimate, not be defined as the unestimated future signed gain.

The recurrence gives
\[
E_{n,L_n}\le A^{L_n}\left(C_0+\frac{C_1}{A-1}\right)n^\beta.
\tag{C22.49}
\]
Since L_n<=1+(gamma/theta)ln x_n, put
\[
r=\left\lceil\frac{\gamma\ln A}{\theta}\right\rceil,
 \qquad C_*=A\left(C_0+\frac{C_1}{A-1}\right).
\tag{C22.50}
\]
Then \(A^{L_n}\le A x_n^r\) and hence \(\widetilde W_n\le C_* n^\beta x_n^r\). Let rho=2^(beta-1), which is strictly less than 1. The dyadic sum is explicitly
\[
\begin{aligned}
 \sum_{j\ge0}\frac{C_* (2^jn)^\beta(x_n+j\ln2)^r}{2^{j+1}n}
 &=\frac{C_*n^{\beta-1}}2
 \sum_{k=0}^{r}\binom rk x_n^{r-k}(\ln2)^k M_k(\rho),\\
 M_k(\rho)&=\left(\rho\frac d{d\rho}\right)^k\frac1{1-\rho}.
 \end{aligned}
\tag{C22.51}
\]
Every M_k is a specified rational function of rho; the displayed finite expression is computable and tends to zero after multiplication by n^(beta-1). Therefore (C22.48) would imply the genuine effective tail
\[
\boxed{T_G(n,p)\le
 \frac{C_*n^{\beta-1}}2\sum_{k=0}^{r}\binom rk x_n^{r-k}(\ln2)^k M_k(2^{\beta-1})
 +B_\gamma(n)+E_{\rm graph}(n)+E_{\rm event}(n).}
\tag{C22.52}
\]
Unlike a requirement of uniform stability as L grows, this permits an arbitrary fixed A on each compact p-interval. At the older L~ln n horizon the same A^L can become a power of n and consume the entire sublinear gain. The price here is a slower but explicit logarithmic outer error B_gamma.

Two limitations are essential. First, (C22.48) is still a missing physical estimate, not a theorem about the actual optimizer established by this branch. Second, A is allowed per **whole slab**, not per elementary event; amplification A^(number of events) would still be exponentially large and is not rescued by coarse stopping. Cancellation or a local gain must control the O(n) events inside a slab before this lemma applies.

### Optimizing the prefactor of n ln n gives a stronger polynomial conclusion

The root agent proposed the following sharper tradeoff, independently checked here. Assume the actual recurrence (C22.48) is valid for all slabs of duration <=theta n, with explicit C0,C1 and a fixed nonnegative amplification A (not necessarily >1). Put
\[
A_*:=\max\{2,A\},\quad
 \kappa:=\frac{\ln A_*}{\theta},\quad
 C':=A_*\left(C_0+\frac{C_1}{A_*-1}\right),\quad
 c:=\frac{1-\beta}{1+\kappa}>0.
\tag{C22.53}
\]
Choose the horizon
\[
v_n=c(n-1)\ln n,\qquad L_n\le1+(c/\theta)\ln n.
\tag{C22.54}
\]
Replacing A by the larger A_* is harmless for nonnegative defects. The recurrence and layer count give
\[
\widetilde W_n\le C'n^{\beta+\kappa c},
 \qquad |G_n-W_n(v_n)|\le8n^{1-c}.
\tag{C22.55}
\]
The chosen c solves beta+kappa c=1-c, so both terms have the same sublinear exponent. Graph/event cutoffs can be selected as in (C22.25)/(C22.34) at this horizon. Therefore the conditional theorem strengthens to
\[
\boxed{T_G(n,p)\le
 \frac{(C'+8)n^{-c}}{2-2^{1-c}}
 +E_{\rm graph}(n)+E_{\rm event}(n).}
\tag{C22.56}
\]
If C0=C1=C then C'=C A_*^2/(A_*-1). This makes explicit that any fixed per-layer amplification is compatible with a polynomial effective tail once a genuine n^beta, beta<1, physical defect recurrence is available: shorten the prefactor of n ln n rather than insist on the full mixing horizon. The exponent c may be small; it is nevertheless explicit and positive.

This conclusion is stronger than (C22.52) under its power-law recurrence hypothesis. The O(n ln ln n) horizon remains useful as an unconditional representation reduction and when only a slower sublinear defect estimate is available. Neither result proves that the actual recurrence (C22.48) holds. In particular (C22.56) must never be cited as an established actual G-tail bound.

## C22.11. An actual-singlet obstruction to substituting root divergence for the missing per-cut comparison

There is a fully explicit reason the common-tree hypothesis in (C22.45) cannot be dropped. This construction concerns legal physical histories and arbitrary legal inputs; no optimizer claim is made.

Use n=4m physical spins, grouped into m four-spin singlet modules. In each module let
\[
|0_L\rangle=|s_{12}s_{34}\rangle,\quad
 |1_L\rangle=|(t_{12},t_{34})_{J=0}\rangle,\quad
 |\pm_L\rangle=(|0_L\rangle\pm|1_L\rangle)/\sqrt2.
\tag{C22.57}
\]
The physical swap S12=diag(-1,+1) maps |+_L> to -|-_L> and conversely. Independent fair bits h_1,...,h_m control these disjoint physical swaps. Starting from rho=|+_L><+_L|^tensor m, their conditional states |h><h| form an orthonormal basis of a D=2^m-dimensional code subspace of the COMPLETE A_n. All support-graph components have only two physical sites. Write omega_code=I_code/D and
\[
\beta=(1-q)\omega_{\rm code}+q\rho,\qquad0<q<1.
\tag{C22.58}
\]
Both input history means equal omega_code, while
\[
D(\rho\|\beta)=-\log_2[q+(1-q)2^{-m}]\le\log_2(1/q).
\tag{C22.59}
\]
If only k of the history bits are retained, the rho conditional input is uniform on the D/2^k matching basis states. The beta conditional input is (1-q)omega_code plus q times that state, so the relative entropy of the partially recorded cq states is exactly
\[
D_k=-\log_2[q+(1-q)2^{-k}],\qquad D_0=0.
\tag{C22.60}
\]
The increments D_k-D_(k-1) are nonnegative and sum to <=log2(1/q). Nevertheless
\[
\chi_A(\rho)-\chi_A(\beta)=S(\beta)\ge(1-q)\log_2D=(1-q)m.
\tag{C22.61}
\]
The inequality is ordinary entropy concavity applied to (C22.58). Every reverse-chain bit contribution for rho is 1, whereas every beta contribution lies in [0,1]. Hence the sum of absolute bitwise differences also equals S(beta), not a sublinear quantity. With q=n^(-3), there are N=m flags and total root divergence <=3log2 n, but their actual-reference flag-information difference is Theta(n). This disproves the universal inference that a root divergence ledger itself provides the comparisons required in (C22.45).

The same construction can produce an extensive difference of actual signed score losses, uniformly on an interior interval of physical p. To see this without numerical bath diagonalization, first consider p=1/4. The symmetric cloner
\[
\mathcal C(\zeta)=\frac23 P_{\rm sym}(\zeta\otimes I_2)P_{\rm sym}
\tag{C22.62}
\]
is CPTP: Tr[P_sym(zeta tensor I)]=3/2, and both marginals equal (2/3)zeta+I_2/6=N_(1/4)(zeta). Thus N_(1/4) is antidegradable, since the complement of one clone can recover the other by tracing out the cloner ancilla. Products and input restrictions preserve antidegradability. For every rho, I(R:B)<=I(R:E), while purity gives their sum 2S(rho); hence Ic<=0 and t<=-S(rho). In particular, for omega_4=I_(A4)/2,
\[
t_{K_{4,1/4}}(\omega_4)\le-1.
\tag{C22.63}
\]
For p within delta of 1/4, couple each Pauli error distribution. The four-use Bob output, including a rank-two input purifier R, has trace distance <=4delta. Since dim B=16 and dim RB=32, entropy continuity in t=2I(R:B)-3S(R) gives, for epsilon=4delta,
\[
|t_{K_{4,p}}(\omega_4)-t_{K_{4,1/4}}(\omega_4)|
 \le18\epsilon+4h_2(\epsilon).
\tag{C22.64}
\]
For 0<=delta<=1/1024, epsilon<=1/256 and h_2(epsilon)<=epsilon log2(e/epsilon)<10/256. Therefore the right side is <=29/128, and
\[
t_{K_{4,p}}(\omega_4)\le-99/128
 \quad\text{for }p\in[1/4-1/1024,1/4].
\tag{C22.65}
\]
The endpoint was used only to prove an inequality; every compact subinterval below 1/4 satisfies the same bound. The actual n-spin omega_code is the product omega_4^tensor m, so its score is at most -(99/128)m. The rho in (C22.57) is pure, hence its score is exactly zero for every p. The actual input scores of beta and omega_code differ by at most 7nq+5h_2(q), from (C22.27), because their trace distance is <=q. Both physical history means are omega_code. Thus their actual score losses satisfy
\[
\boxed{L_K(\rho,H)-L_K(\beta,H)
 =-t_K(\beta)
 \ge(99/128)m-7nq-5h_2(q).}
\tag{C22.66}
\]
For q=n^(-3), this lower bound is >=n/8 for every n=4m>=8. Indeed the subtracted terms are decreasing with n and at n=8 are at most 7/64+55/512=111/512, using log2(e)<2 and h2(1/512)<11/512; whereas the gap between (99/512)n and n/8 is at least 280/512. Thus the signed loss difference is extensive despite the logarithmic root divergence, disjoint binary history flags, complete singlet legality, and actual noisy K/Kc. What fails is nearoptimal comparison: the product center omega_4^tensor m has an extensive score deficit relative to a_n>=0. This construction does not refute an inequality that explicitly pays external local regret, and is not a G_n counterexample. Nor does this disjoint-pair history law equal the full uniform random-transposition law; it refutes a universal cut/comparator inference that would be applied to arbitrary such physical histories.

The recovery interpretation is also precise: a beta-based recovery acting on a coarse rho marginal need not generate the actual beta history state. Rare beta branches can be typical under rho. The recovered comparison can retain strong correlations even when beta is close to a product center. A proof must bound the recovered state's external score regret, rather than infer it from the reference beta's trace closeness alone.

## C22.12. What has and has not advanced

The branch establishes an effective early stopping of the actual shuffle at O(n ln ln n), with complete-memory versions; a legal O(log n)-component history truncation and explicit dyadic error; an event cutoff supporting O(n ln ln n) cut budgets; earlier extensive optimizer losses; and a rigorous cumulative support-graph/separator obstruction. None depends on p=1/5. The potential flag-error aggregation theorem explains precisely why a once-paid small common-tree divergence budget would be powerful. The conditional layer theorem shows that a fixed per-layer stability loss is compatible with an effective tail at the coarse horizon, provided the missing actual sublinear defect estimate can be proved.

The actual signed early-history sum in (C22.31), or an equivalent external-reoptimized boundary inequality, remains uncontrolled. The branch does not claim a new capacity interval or a vanishing upper bound for T_G.


\clearpage

# D22 - actual high-rank history obstructions and exact resummation tests

All logarithms are base 2; `ln` is natural. The input is the complete physical
singlet, the channel is the actual product depolarizing channel, and its
**whole** true complement is retained. This file does not prove an effective
upper bound for `G_n` or its dyadic tail.

The new results are D22.1-D22.4. D22.5 audits an imported literature claim and
identifies a proposed “new” pure-state trap as already proved in older rounds.

## D22.1. A certified negative four-spin canonical score on an interval

Write `K=K_(4,p)`, `omega=I_(A4)/2` and `lambda=1-4p/3`. The orthonormal
physical singlets are

\[
\begin{aligned}
|0_L\rangle&=|s\rangle_{12}|s\rangle_{34},\\
|1_L\rangle&=(|t_+t_-\rangle-|t_0t_0\rangle+|t_-t_+\rangle)/\sqrt3,
\end{aligned}
\tag{D22.1}
\]

where `s=(01-10)/sqrt2`, `t_+=00`, `t_0=(01+10)/sqrt2`, `t_-=11`.
Both physical exchanges `S12,S34` restrict to `diag(-1,+1)` on `A4`.

At `p=1/8`, direct exact evaluation of the real product channel gives the
following spectra (eigenvalue, multiplicity):

\[
\operatorname{spec}(K\omega)=
\left\{(121/20736,5),(2563/62208,9),(6221/20736,2)\right\};
\tag{D22.2}
\]

\[
\begin{aligned}
\operatorname{spec}(K^c\omega)=\{& (121/41472,19), (4763/124416,9),\\
& (7/13824,1),(24421/41472,1),(221/41472,2)\}.
\end{aligned}
\tag{D22.3}
\]

Zeros of the nonminimal physical bath are omitted. These are not spectra of a
dephased Pauli-label environment. To obtain (D22.3), purify `omega` by a full
reference qubit, apply the actual noise to the four physical spins and use the
pure `RBE` output identity `spec_nonzero(E)=spec_nonzero(RB)`.

### Exact certificate, rather than a floating-point sign test

The script `verify_history_obstruction.py` reconstructs a rational `16x16` Bob
matrix and a rational matrix **similar** to the true `32x32` reference-Bob
matrix. If `a=|0_L>`, `c=sqrt3 |1_L>`, the latter before noise is

\[
\frac12\begin{pmatrix}
aa^T&ac^T/3\\ ca^T&cc^T/3
\end{pmatrix}.
\tag{D22.4}
\]

It is `D rho_RB D^-1`, `D=I16 direct_sum sqrt3 I16`, and therefore has exactly
the physical spectrum. Every matrix entry is rational. The exact one-site
noise rule at physical bit `b` is

\[
A'_{xy}=\begin{cases}
(1-2p/3)A_{xy}+(2p/3)A_{x\oplus b,y\oplus b},&x_b=y_b,\\
(1-4p/3)A_{xy},&x_b\ne y_b.
\end{cases}
\tag{D22.5}
\]

The verifier checks the distinct-root annihilating polynomial and trace
moments for each proposed spectrum, all with `fractions.Fraction`. The
annihilating polynomial gives the set of possible eigenvalues. The trace
moments through degree `r-1`, for `r` distinct roots, determine their
multiplicities by Vandermonde uniqueness. This is an exact finite algebra
certificate, not an optimizer certificate.

For the logarithms, normalize each rational eigenvalue as `2^k y`,
`1<=y<=2`, and use

\[
\ln y=2\sum_{j=0}^{J-1}\frac{z^{2j+1}}{2j+1}+r_J,
\qquad z=\frac{y-1}{y+1},\quad
0\le r_J\le\frac{2z^{2J+1}}{(2J+1)(1-z^2)}.
\tag{D22.6}
\]

The same formula bounds `ln2`. Rational interval division therefore bounds
every `log2` and the entropy combination. With `J=18` the exact result is

\[
-0.319455915538\le t_{4,1/8}(\omega)
\le-0.319455915537<-1/4.
\tag{D22.7}
\]

These terminating decimals denote exact rational endpoints.

For `p2>=p1`, both below `3/4`, set

\[
r=\frac{p_2-p_1}{1-4p_1/3}.
\]

Then `N_(p2)=N_r N_(p1)`. Coherent information of the same input cannot
increase under receiver postprocessing: apply strong subadditivity after a
Stinespring isometry for the extra channel. Since input entropy is fixed,
`t_(4,p2)(omega)<=t_(4,p1)(omega)`. Consequently

\[
\boxed{t_{4,p}(\omega)<-1/4,\qquad 1/8\le p<1/4.}
\tag{D22.8}
\]

The endpoint computation is a rational certificate; parameter monotonicity is
the analytic all-parameter step. No fixed `p=1/5` test is used as a criterion.

## D22.2. High-rank, rate-nearoptimal inputs can have large disconnected-history kernels

Let

\[
\rho_r=(1-r)|+_L\rangle\langle+_L|+r|-_L\rangle\langle-_L|,
\qquad r=2^{-18}.
\tag{D22.9}
\]

Its rank is two. Define the two legal commuting physical maps

\[
M_e=(id+Ad_{S12})/2,\qquad M_f=(id+Ad_{S34})/2.
\]

Because both swaps are logical `-Z`,

\[
M_e\rho_r=M_f\rho_r=M_eM_f\rho_r=\omega.
\tag{D22.10}
\]

The trace distance between `rho_r` and the pure `|+_L>` is `r`. Channels do not
increase it. Audenaert's finite-dimensional entropy continuity inequality,
with `dimA=2,dimB=16,dimE=256`, gives

\[
|t(\rho_r)|\le
2r\log15+2r\log255+5h_2(r)
<24r+5h_2(r)<124r=31/65536.
\tag{D22.11}
\]

Here `t(|+>)=0`, and `h2(r)<=r log(e/r)<20r` because `e<4`.
For `p>=1/8`, (D22.8) gives

\[
\begin{aligned}
\Gamma_{ef}(\rho_r)
&=t(M_eM_f\rho_r)-t(M_e\rho_r)-t(M_f\rho_r)+t(\rho_r)\\
&=t(\rho_r)-t(\omega)>1/4-124r>1/8.
\end{aligned}
\tag{D22.12}
\]

This is the full signed combination `Q_A+2Q_E-2Q_B`, not only an input Holevo
term. All physical errors and full-environment coherences are retained.

### Padded actual nearoptimizers

Let `N` be even, `1<=m<=(N-2)/4`, and choose an exact local optimizer
`alpha_(N-4m)` on the core complete singlet. The inherited constant-cost
length reduction `a_k-a_(k-2)<=32` implies

\[
0\le a_N-a_{N-4m}\le64m.
\tag{D22.13}
\]

Prepare the legal actual state

\[
\rho_N=\alpha_{N-4m}\otimes\rho_r^{\otimes m}
\quad\text{in}\quad
A_{N-4m}\otimes A_4^{\otimes m}\subset A_N.
\tag{D22.14}
\]

The real physical channel factors on these actual disjoint spin groups, as
does its full physical complement. Entropies add, hence

\[
\operatorname{rank}\rho_N\ge2^m,
\qquad
0\le a_N-t(\rho_N)
\le64m+124rm<65m.
\tag{D22.15}
\]

Let `E` be the product of all first-pair lazy swaps on the gadgets and `F` the
product of all second-pair lazy swaps, acting trivially on the core. Then

\[
\boxed{\Gamma_{EF}(\rho_N)>m/8.}
\tag{D22.16}
\]

Every history, even the union of both layers, consists of disjoint physical
pairs: its largest graph component has size at most **two**. Nevertheless its
signed entropy kernel can grow with arbitrary `m=o(N)` on inputs whose
normalized optimization deficit tends to zero.

For example, `m=floor[N/ln N]` gives an actual rate-nearoptimal family with
kernel of order `N/lnN`, larger than every fixed `N^beta`, `beta<1`.
Qualitative rate-nearoptimality plus small history components therefore cannot
by itself supply a polynomial remainder estimate uniformly over all such
inputs. It must be quantitatively charged to retained initial correlations or
the actual optimization deficit.

### A dominated, rate-nearoptimal external comparator does not repair this automatically

Set

\[
\beta_N^0=\alpha_{N-4m}\otimes(|0_L\rangle\langle0_L|)^{\otimes m},
\qquad
\beta_N=(1-q)\beta_N^0+q\rho_N,\quad q=N^{-3}.
\tag{D22.17}
\]

Both physical history layers fix `beta_N^0`. Thus `Gamma_EF(beta_N^0)=0`.
The soft comparator has

\[
\rho_N\preceq q^{-1}\beta_N,
\qquad D_{max}(\rho_N\Vert\beta_N)\le3\log N.
\tag{D22.18}
\]

For any binary mixture, the exact entropy-score correction is
`2chi_B-2chi_E-chi_A>=-3h2(q)`. Using (D22.15) and the pure-gadget comparison,

\[
a_N-t(\beta_N)\le65m+3h_2(q).
\tag{D22.19}
\]

On the whole `N`-spin domain entropy continuity gives the convenient bound
`|t(x)-t(y)|<=7N d+5h2(d)`, where `d` is their trace distance, when the
displayed distances are at most `1/2`. All four maps in `Gamma` are CPTP, so

\[
|\Gamma_{EF}(\beta_N)|\le28Nq+20h_2(q).
\tag{D22.20}
\]

For `N>=32`, use `h2(q)<=q(3logN+2)` to check

\[
28/N^2+20(3\log N+2)/N^3<1/16.
\]

The left side decreases for `N>=32`, and its value at `N=32` is less than
`1/16` by direct rational arithmetic. Equations (D22.16),(D22.20) prove

\[
\boxed{
\Gamma_{EF}(\rho_N)-\Gamma_{EF}(\beta_N)>m/16,
\quad D_{max}(\rho_N\Vert\beta_N)\le3\log N.
}
\tag{D22.21}
\]

This does not contradict the compatible instrument-tree relative-entropy
ledger: that ledger controls a specific common tree and its terminal readout,
not unweighted nonlinear entropy differences of all different coarse-grained
history readouts. Nor does (D22.21) remove the inverse-mixture-weight regret
cost established in Round21.

**Exact scope.** These are legal actual-channel physical-permutation ensembles.
They disprove universal per-history/cut bounds that assume only graph
disconnection, qualitative nearoptimality and logarithmic root domination.
They do **not** establish that the selected history ensembles have substantial
weight in the uniform Poisson shuffle. Their starting states are not certified
exact global optimizers, and their unnormalized deficits grow as `O(m)`.
They are not counterexamples to a bound using explicit regret costs, to an
exact-optimizer-specific lemma, or to the actual `G_N` tail.

## D22.3. Exact exponential cancellation in a full-rank soft-parity history expansion

Here a different family makes the need for resummation explicit at every
order. Let `X_L` be the logical Pauli X on (D22.1), fix `delta=1/2`, and for
`m>=2` set

\[
\zeta_m=2^{-m}\big(I+\delta X_L^{\otimes m}\big),
\qquad \Omega_m=\omega^{\otimes m}.
\tag{D22.22}
\]

The eigenvalues are `2^-m(1+delta)` and `2^-m(1-delta)`, each with
multiplicity `2^(m-1)`. Thus `zeta_m` is full rank on `A4^tensor m`, has rank
`2^m`, and every proper module marginal is exactly canonical. Define

\[
d(\delta)=1-h_2((1+\delta)/2)
=\tfrac{1+\delta}{2}\log(1+\delta)
 +\tfrac{1-\delta}{2}\log(1-\delta).
\tag{D22.23}
\]

Then

\[
D(\zeta_m\Vert\Omega_m)=d(\delta),\qquad
D_{max}(\zeta_m\Vert\Omega_m)=\log(1+\delta)<1,
\quad S(\zeta_m)=m-d(\delta).
\tag{D22.24}
\]

In module `i`, use only the actual physical lazy swap
`M_i=(id+Ad_(S_(4i-3,4i-2)))/2`, `i=1,...,m`. It kills the factor `X_i`. Therefore

\[
M_T\zeta_m=\Omega_m\qquad\text{for every nonempty }T\subseteq[m].
\tag{D22.25}
\]

Let the exact score-loss set function be

\[
F(T)=t(\zeta_m)-t(M_T\zeta_m),\qquad F(\varnothing)=0.
\tag{D22.26}
\]

All nonempty values equal

\[
c_{m,p}:=t(\zeta_m)-m t(\omega).
\tag{D22.27}
\]

### The actual noisy amplitude stays bounded away from zero

Put `sigma=K omega`, `A=K(X_L/2)`, `epsilon=Kc omega` and

\[
q_X(p)=\operatorname{Tr}A\sigma^{-1}A.
\tag{D22.28}
\]

Both Bob and environment marginals of `zeta_m` are the corresponding
canonical one-module outputs, because all proper input marginals are flat.
Consequently the cross-entropy terms against the product comparison states
cancel **exactly**, giving

\[
c_{m,p}=d(\delta)+2D_E-2D_B,
\tag{D22.29}
\]

where `D_B=D(K^tensor m zeta_m || sigma^tensor m)` and
`D_E=D((Kc)^tensor m zeta_m || epsilon^tensor m)`. No complement coordinate
has been measured or omitted. By data processing, `0<=D_E<=d(delta)`.

Linearity gives the real Bob output

\[
K^{\otimes m}\zeta_m=\sigma^{\otimes m}+\delta A^{\otimes m},
\qquad
\chi_B^2=\delta^2 q_X(p)^m.
\tag{D22.30}
\]

For clarity, the noncommuting inequality used here has an elementary proof.
For spectral decompositions `rho=sum_i r_i|i><i|`,
`sigma=sum_j s_j|j><j|`, Jensen's inequality with probabilities
`r_i |<i|j>|^2` gives

\[
D(\rho\Vert\sigma)
\le\log\sum_{ij}r_i|\langle i|j\rangle|^2\frac{r_i}{s_j}
=\log\operatorname{Tr}\rho^2\sigma^{-1}.
\tag{D22.31}
\]

Thus

\[
D_B\le\log(1+\delta^2q_X(p)^m),
\qquad
c_{m,p}\ge d(\delta)-2\log(1+\delta^2q_X(p)^m).
\tag{D22.32}
\]

An independent exact finite calculation in the verifier yields

\[
q_X(1/8)=335089375/469635732<3/4.
\tag{D22.33}
\]

This is checked by exact spectral inversion of the rational matrix (D22.2),
not only by importing the earlier symbolic Gram formula. For larger `p`, the
same receiver postprocessing sends both `sigma` and `A` to their new values.
The RLD quadratic form contracts under CPTP maps, so

\[
q_X(p)\le q_X(1/8)<3/4,\qquad p\ge1/8.
\tag{D22.34}
\]

One direct proof of this contraction is to apply `Phi tensor id_2` to the
positive block matrix `[sigma,A;A^dag,A^dag sigma^-1 A]`, take its Schur
complement and trace the lower-right inequality. The same argument works with
supported inverses and arbitrary untouched memory.

Since `(3/4)^8=6561/65536<1/8`, for `m>=8` we have

\[
2\log(1+\delta^2q_X^m)
\le\frac{2\delta^2q_X^m}{\ln2}
<\frac{\delta^2}{4\ln2}\le\frac{d(\delta)}2.
\tag{D22.35}
\]

The last inequality follows by integrating
`d''(delta)=1/[(1-delta^2)ln2]>=1/ln2`, with `d(0)=d'(0)=0`.
Therefore the complete actual noisy score obeys

\[
\boxed{1/16<c_{m,p}\le3d(1/2)<3,
\quad m\ge8,\quad1/8\le p<1/4.}
\tag{D22.36}
\]

For an arbitrary compact interval with `p_->0`, the weaker all-replacement
bound `q_X(p)<=1-(4p_-/3)^4` supplies a computable onset
`m>=ceil[3/(4p_-/3)^4]`. Thus the effect does not rely on the particular
lower endpoint `1/8`; that endpoint makes the finite onset short.

### The full discrete expansion has exponentially large absolute mass

Define the unique subset-Mobius coefficients of the actual set function

\[
c_T=\sum_{U\subseteq T}(-1)^{|T|-|U|}F(U).
\tag{D22.37}
\]

For `T nonempty`, use (D22.25)-(D22.27) and the binomial identity to obtain

\[
c_T=(-1)^{|T|+1}c_{m,p}.
\tag{D22.38}
\]

It follows that

\[
\boxed{
\sum_{\varnothing\ne T\subseteq[m]}c_T=c_{m,p},
\qquad
\sum_{\varnothing\ne T\subseteq[m]}|c_T|
=(2^m-1)c_{m,p}>(2^m-1)/16.
}
\tag{D22.39}
\]

Every history support graph still consists of disjoint pairs, all proper
module marginals of the input are canonical, and the entire root relative
entropy is the constant `d(1/2)`. Thus no bound polynomial in `m` times that
root divergence can control the absolute mass in (D22.39).

This is an exact actual-channel test of a **specified discrete, unweighted
subset expansion**. It does not prove divergence of every quantum diagram
expansion, does not assign these subsets their true Poisson-shuffle weights,
and does not preclude a convergent physically weighted/grouped expansion.
The cancellation can in fact be performed exactly by retaining the one
initial parity tensor. It is evidence for the need to resum that boundary
correlation, not a no-go theorem for DHM-style partial expansion.

## D22.4. The absolute-expansion obstruction persists with logarithmic global score deficit

Pad the parity state beside an exact core optimizer:

\[
\widehat\rho_N=\alpha_{N-4m}\otimes\zeta_m\in A_N.
\tag{D22.40}
\]

For every channel and input `t=S(A)-2I(R:E)>=-3S(A)`. Since the parity
module input space has dimension `2^m`, `t(zeta_m)>=-3m`. Using the same
constant-cost reduction as (D22.13),

\[
0\le a_N-t(\widehat\rho_N)\le67m.
\tag{D22.41}
\]

The lazy swaps act only on the parity gadget, so the complete global score
set function has the same coefficients (D22.38). Choose, for any fixed `c>0`,

\[
m=\lceil c\log_2N\rceil,
\]

for all sufficiently large even `N` that `m>=8` and `4m<=N-2`. Then

\[
\boxed{
a_N-t(\widehat\rho_N)\le67\lceil c\log_2N\rceil,
\qquad
\sum_T|c_T|>\frac{N^c-1}{16}.
}
\tag{D22.42}
\]

The gadget rank is at least `N^c`. In particular `c=1` rules out charging this
raw absolute sum by `C*(deficit+logN)` uniformly in `N`: the absolute mass is
at least `(N-1)/16`, whereas the specified deficit is at most `67ceil(logN)`.

Again, this does not refute an estimate of the **signed**, correctly weighted
uniform-Poisson process, or a theorem that chooses a compatible exact
optimizer. It isolates a precise way in which estimating terms before
resumming an initial cumulant can lose the desired sublinear budget.

## D22.5. Independent audit of two imported claims

### The pure-state trap is inherited, not a new Round22 result

The proposed argument with pure `psi`, an orthogonal mixing direction and
`K psi >= (2p/3)^N I` is valid. Its stronger spectral-neighborhood version
already appears in `research_round18/root/PURE_STATE_LOCAL_PLATEAU.md` and
its earlier rank-expansion form in `research_round13/audit/PROOFS.md`.

For any mixed input choose its top eigenvector and write
`tau=(1-epsilon)psi+epsilon sigma`, `psi sigma=0`. Entropy concavity and
`B_psi>=mu I` give

\[
t_K(\tau)\le2\epsilon\log(1/\mu)-h_2(\epsilon)-\epsilon S(\sigma),
\quad\mu=(2p/3)^N.
\tag{D22.43}
\]

Thus `0<1-lambda_max(tau)<mu^2` implies a negative score. This already
establishes a full neighborhood of each pure input: if its trace distance
from a pure `psi0` is below `mu^2`, then
`1-lambda_max(tau)<=1-<psi0|tau|psi0><mu^2`. Nearby other pure inputs have
equal score zero, so this is a non-strict pure-state plateau, not an isolated
strict maximum. The radius is exponentially small. It is neither new nor a
capacity converse and should not be reported as Round22 progress.

### Current primary BP-channel paper: conjecture versus theorem

In Kato-Kuwahara `arXiv:2504.02235v2`, Theorems1-3 establish recovery/CMI
results under quasi-local BP-channel, rapid-mixing or clustering assumptions
for Gibbs states. These hypotheses are unproved for our optimizing inputs.
The general nonabsolute-convergence assertion is explicitly **Conjecture3**;
SectionVII supplies the BCH mechanism and numerical evidence, not its full
proof. D22.39 instead proves an obstruction for its specified actual-channel
discrete expansion, with the narrower scope stated above.

## Outstanding target

The actual effective `T_G(n,p)` upper bound remains open. The new audit
forces a useful next representation to retain or resum initial high-order
correlations, to keep signed terms together, and to account for true history
weights and lawful external reoptimization. It does not rule out such a
representation.

## D22.6. A linear two-layer kernel on the actual uniform Poisson process

The preceding selected lazy-swap ensembles have an explicitly stated
weighting limitation. This result uses the **actual uniform-transposition
Poisson shuffle itself**, with no selected-history conditioning.

Let `n>=4` be even, `rho=|psi><psi|` any pure legal input, and

\[
P_t=e^{t(T_n-id)},\qquad
T_n=\binom n2^{-1}\sum_e Ad_{S_e}.
\tag{D22.44}
\]

On each output `X=A,B,E`, actual covariance supplies the corresponding
`T_X,P_t^X`. Let `rho_X=K_X rho`, `Q_X=I-supp rho_X`, and set

\[
a_X=\operatorname{Tr}Q_X T_X(\rho_X)\ge0.
\tag{D22.45}
\]

For this section only, `Q_X` denotes a kernel projector, not a CMI.
Hermitian analytic perturbation of the positive path
`P_t^X rho_X=rho_X+t(T_X rho_X-rho_X)+O(t^2)` gives

\[
S(P_t^X\rho_X)=S(\rho_X)+a_X t\log_2(1/t)+b_Xt+o(t).
\tag{D22.46}
\]

For completeness, initially positive eigenvalues have ordinary analytic
entropy derivatives. Eigenvalues initially zero and with first-order slopes
`c_i>0` contribute `c_i t log2(1/t)-c_i t log2 c_i+o(t)`;
zero-slope eigenvalues contribute `O(t^2 log(1/t))=o(t)`. Their slope sum is
the trace in (D22.45). This is a fixed finite-length asymptotic; no growing-
`n` remainder or uniform analyticity radius is assumed.

At every positive physical noise, Bob is faithful by the actual
all-replacement branch, hence `a_B=0`. Since `t(rho)=0`,

\[
t_K(P_t\rho)=-(a_A+2a_E)t\log_2(1/t)+b t+o(t).
\tag{D22.47}
\]

Define the true two-layer mixed difference

\[
\Gamma_{\rm sh}(t;\rho)
=t_K(P_tP_t\rho)-2t_K(P_t\rho)+t_K(\rho).
\tag{D22.48}
\]

The exact semigroup property `P_tP_t=P_(2t)` and cancellation of the linear
`b` term give

\[
\boxed{\lim_{t\downarrow0}\Gamma_{\rm sh}(t;\rho)/t
=2a_A+4a_E.}
\tag{D22.49}
\]

### A lower bound from the true complete bath

Put `c_n=(4p/3)^n`. For any pure `phi` orthogonal to `psi`, the actual
channel restricted to their two-dimensional span has Choi matrix

\[
J_{K|\operatorname{span}\{\psi,\phi\}}
\succeq c_n I_B\otimes I_2/2^n.
\tag{D22.50}
\]

It has a `2*2^n`-dimensional minimal complementary support. The complementary
outputs `epsilon_psi,epsilon_phi` sum to a matrix bounded below by
`c_n I/2^n`: use the standard invertible Kraus-vectorization matrix, whose
two Gram matrices are the Choi matrix and `Kc(I_2)`. The pure output
`epsilon_psi` has rank `2^n`, because the actual Bob output is faithful.
Its kernel inside this common support has rank `2^n`. Consequently

\[
\operatorname{Tr}(I-\operatorname{supp}\epsilon_\psi)
\epsilon_\phi\ge c_n.
\tag{D22.51}
\]

Passing from the minimal complement of the restricted channel to the true
physical bath is an isometric embedding of its whole common support. It
preserves this trace and does not dephase or discard the bath.

In a Kraus representation the kernel projector of `epsilon_psi` annihilates
every Kraus image of `psi`. Thus kernel compression removes all cross terms
`Kc(|psi><phi|)` as well as the `psi` component. Spectrally resolve
`C_A=Q_A T_n(rho)Q_A` into positive multiples of orthogonal `phi` states and
apply (D22.51). Covariance then gives

\[
\boxed{a_E\ge c_n a_A.}
\tag{D22.52}
\]

### Explicit four-spin coefficient, including exact optimizing inputs

On the basis (D22.1), the six swaps form two copies of three trine reflections
in the real logical Bloch plane. Up to relabeling their axes are
`(0,0,-1)`, `(sqrt3/2,0,1/2)`, `(-sqrt3/2,0,1/2)`.
For a pure state with Bloch vector `(r_x,r_y,r_z)`, therefore

\[
T_4(\rho)=\tfrac12(I-r_yY),\qquad
a_A=1-\operatorname{Tr}\rho T_4(\rho)
=\frac{1+r_y^2}{2}\ge\frac12.
\tag{D22.53}
\]

Combining (D22.49),(D22.52),(D22.53),

\[
\boxed{
\lim_{t\downarrow0}\frac{\Gamma_{\rm sh}(t;\rho)}t
\ge1+2(4p/3)^4>1,
\qquad n=4,\ p>0.
}
\tag{D22.54}
\]

The older erasure-comparison proof establishes `a4=0` on
`p in [63/256,1/4)`. Every pure input here is therefore an exact local global
optimizer on that whole interval. Thus even at an exact optimizer, the
**actual uniformly weighted Poisson two-layer kernel** need not be `O(t^2)`.
The reason is support creation in the input and true bath, not a rare
selected graph or omitted environment information.

### A conservative all-length version from the inherited complete MLSI

The independently audited C21 entropy decay rate is `1/(n-1)`. Expanding
relative entropy at the faithful canonical state `omega_n=I/d_n` gives
`||P_t X||_2^2<=exp[-t/(n-1)]||X||_2^2` for trace-zero Hermitian `X`.
Differentiation yields the safe Poincare estimate

\[
\langle X,(I-T_n)X\rangle\ge
\frac{\|X\|_2^2}{2(n-1)}.
\tag{D22.55}
\]

Set `X=rho-omega_n`. Since `T_n omega_n=omega_n`,

\[
a_A=\langle\rho-\omega_n,(I-T_n)(\rho-\omega_n)\rangle
\ge\frac{1-1/d_n}{2(n-1)}.
\tag{D22.56}
\]

Therefore

\[
\boxed{
\lim_{t\downarrow0}\frac{\Gamma_{\rm sh}(t;\rho)}t
\ge\frac{1+2(4p/3)^n}{n-1}(1-1/d_n)>0,
\quad n\ge4.
}
\tag{D22.57}
\]

The conservative normalization follows directly from the inherited MLSI; no
unproved sharper singlet-adjoint spectral-gap claim is used.

### Exact flag interpretation and limits

The Poisson random-transposition law is central on the physical permutation
group. Thus its channel commutes with every `Ad_(U_g)`. In the two independent
layer flag experiment, conditioning either layer leaves a unitary conjugate
of `P_t^X rho_X` after the other has been averaged. Consequently

\[
I(H_1:H_2\mid X)
=2S(P_t^X\rho_X)-S(P_{2t}^X\rho_X)-S(\rho_X).
\tag{D22.58}
\]

Substitution gives the same complete signed-CMI kernel as the finite-swap
identity. Centrality is important: arbitrary noncommuting layer laws would
not permit this symmetric two-entropy formula.

At exactly zero noise `B=A` and the bath is trivial; the analogous coefficient
is `-2a_A`, with the opposite sign. There is no contradiction: Bob's initial
support changes at `p=0`, and the small-time expansion is not uniform in
noise approaching zero. This is one reason to keep support births explicit.

The theorem invalidates naive quadratic rare-event counting. It does not
bound `G_n`, since a large-block joint-versus-external-local subtraction can
still cancel these first-order births. B22's support-birth resummation is a
positive way of accounting for this mechanism, not ruled out by the example.


\clearpage

# R22 - rare histories, source ambiguity, and the actual shorted Choi kernel

All logarithms are base 2. This chapter gives fixed finite-dimensional
identities and boundary asymptotics, not an effective upper bound on the
actual gain tail. The finite-block remainder is not asserted uniform in
blocklength, input spectrum, or noise approaching zero.

## R22.1. Entropy at a boundary of the positive cone

Let rho be a density matrix, P its support projector, and Q=I-P. Consider a
positive analytic path

\[
Z(q)=\rho+qD+O(q^2),\qquad \operatorname{Tr}Z(q)=1,\quad q\ge0,
 \qquad C=QDQ\succeq0.
 \tag{R22.1}
\]

For every fixed path in finite dimension, put
\[
H(C)=-\operatorname{Tr}C\log_2 C,\qquad 0\log 0=0.
\]
The required expansion is
\[
\begin{aligned}
 S(Z(q))=S(\rho)
 &+q\,\operatorname{Tr}C\,\log_2(1/q)\\
 &+q\left\{
 H(C)-\operatorname{Tr}PDP
       \left(\log_2\rho_P+\frac{I_P}{\ln2}\right)
 \right\}+o(q).
\end{aligned}
\tag{R22.2}
\]

Here rho_P is strictly positive on P, even when rho is singular in its
ambient space. To prove the formula, separate the positive eigenvalues
from the zero eigenspace. The first-order derivatives of the initially
positive eigenvalues give the displayed P term, by differentiating
minus x log_2 x. The eigenvalues leaving zero have first derivatives the
eigenvalues c_i of QDQ. A positive c_i contributes
\[
-[qc_i+O(q^2)]\log_2[qc_i+O(q^2)]
 =qc_i\log_2(1/q)-qc_i\log_2 c_i+o(q).
\]
If c_i=0, its contribution is O(q^2 log(1/q))=o(q). Hermitian analytic
eigenvalues may be labeled analytically within a degenerate group;
only their sums enter this argument. Alternatively, a first-order
unitary change of basis removes the P-Q off-diagonal block, after
which the same first-order eigenvalue conclusion follows. An additional
O(q^2) trace-norm perturbation changes entropy by
O(q^2 log(1/q)) at fixed dimension, so it does not change (R22.2).

This is a direct reconstruction of standard support-sensitive entropy
perturbation theory. Wu-Ma-Fullwood, arXiv:2507.16920v2, studies related
first/second entropy derivatives for coherent information. We retain the
extra negative input entropy in the present score and make no claim of a
new general perturbation theorem.

## R22.2. The first mixed-history coefficient

Let U_e,U_f be two actual physical permutation events preserving the
chosen full-singlet input domain. They need not commute. Define
\[
M_e(q)=(1-q)\mathrm{id}+q\,\operatorname{Ad}_{U_e},
 \qquad M_f(q)=(1-q)\mathrm{id}+q\,\operatorname{Ad}_{U_f},
\]
and keep the stated order in their composition. For X=A,B,E let
\[
\rho_X=K_X(\rho),\quad
 \sigma_{X,e}=K_X(U_e\rho U_e^\dagger),\quad
 P_X=\operatorname{supp}\rho_X,\quad Q_X=I-P_X,
\]
where K_A=id and E is the complete actual complement. Put
\[
C_{X,e}=Q_X\sigma_{X,e}Q_X,\qquad
 C_{X,f}=Q_X\sigma_{X,f}Q_X.
 \tag{R22.3}
\]
The mixed score difference is
\[
\begin{aligned}
 \Gamma_{ef}(q;\rho)
 ={}&t(M_e(q)M_f(q)\rho)
       -t(M_e(q)\rho)-t(M_f(q)\rho)+t(\rho).
\end{aligned}
\tag{R22.4}
\]
The first derivative of the twice-averaged state is the sum of the
two single-event derivatives. Therefore all terms proportional to
q log(1/q), and all positive-support linear terms in (R22.2), cancel
in the mixed difference. Define
\[
\Omega(C,D)=H(C)+H(D)-H(C+D).
 \tag{R22.5}
\]
Substitution in t=2S(B)-2S(E)-S(A) gives the exact boundary coefficient
\[
\boxed{
 \lim_{q\downarrow0}\frac{\Gamma_{ef}(q;\rho)}q
 =\Omega(C_{A,e},C_{A,f})
 +2\Omega(C_{E,e},C_{E,f})
 -2\Omega(C_{B,e},C_{B,f}).
}
\tag{R22.6}
\]
The event order affects the state only at O(q^2), hence does not affect
this first-order formula. No claim of an exact finite-q CMI formula
for noncommuting individual events is made.

For the meaning and sign of Omega, set m=Tr(C+D). If m>0, introduce
the normalized cq state
\[
\xi_{JZ}=\frac{|e\rangle\langle e|\otimes C+
                     |f\rangle\langle f|\otimes D}{m}.
\]
Direct evaluation yields
\[
\Omega(C,D)=m\,H(J|Z)_\xi\ge0,
 \qquad \Omega(C,C)=2\operatorname{Tr}C.
 \tag{R22.7}
\]
If C or D vanishes the formula has its continuous interpretation.
The first-order interaction records the ambiguity of which event
populated a previously empty support. It is not controlled just by
the probability q^2 that both events occurred.

For the actual positive-noise channel,
\[
K_{n,p}(\rho)\succeq (2p/3)^n I_{B_n}>0.
 \tag{R22.8}
\]
Thus C_{B,e}=C_{B,f}=0, and the right side of (R22.6) is nonnegative
for every actual input at fixed p>0. This positivity concerns a
boundary derivative, not the sign of every finite-strength kernel,
nor the difference of kernels at two different optimizers.

For the four-spin pure state in B22.3, the disjoint swaps 12 and 34
both send psi_+ to psi_-. Consequently
\[
\lim_{q\downarrow0}\Gamma_{12,34}(q;\psi_+)/q
 =2+4c_E,\qquad c_E\ge(4p/3)^4.
 \tag{R22.9}
\]
The proof, including the exact-optimizer interval, is in B22.3.

## R22.3. A closed actual formula for the environment's newly occupied support

Let Phi:A_r->B_d be CPTP with full Choi rank dr. On its minimal
environment, choose the Kraus vectorization T from R21:
\[
\Phi^c(X)=T^\dagger(I_B\otimes X)T,\qquad
 H=TT^\dagger=\overline{J_\Phi}>0,\qquad
 \operatorname{Tr}_B H=I_A.
 \tag{R22.10}
\]
A nonminimal true environment differs by a fixed support isometry;
all formulas below extend through that isometry without deleting
coherences or reference information.

Fix a nonzero density matrix rho with support P, let Q=I-P, and work
on B tensor Q in the following inverses. Define
\[
\begin{aligned}
 M_Q&=\left.(I_B\otimes Q)H^{-1}(I_B\otimes Q)\right|_{B\otimes Q},\\
 S_Q&=M_Q^{-1},\\
 W_Q&=T^{-1}\iota_Q,\qquad
 J_Q=W_Q M_Q^{-1/2},
 \end{aligned}
 \tag{R22.11}
\]
where iota_Q is the natural isometric embedding of B tensor Q into
B tensor A. Then
\[
W_Q^\dagger W_Q=M_Q,\qquad J_Q^\dagger J_Q=I_{B\otimes Q}.
\]
Also
\[
v\in\ker\Phi^c(\rho)
 \ \Longleftrightarrow\
 (I_B\otimes P)Tv=0
 \ \Longleftrightarrow\
 v\in T^{-1}(B\otimes Q).
 \tag{R22.12}
\]
Thus J_Q is an isometry onto that exact environment kernel. For
every input matrix sigma,
\[
\begin{aligned}
 J_Q^\dagger\Phi^c(\sigma)J_Q
 &=M_Q^{-1/2}\iota_Q^\dagger
     T^{-\dagger}T^\dagger(I_B\otimes\sigma)TT^{-1}
       \iota_Q M_Q^{-1/2}\\
 &=\boxed{S_Q^{1/2}(I_B\otimes Q\sigma Q)S_Q^{1/2}}.
\end{aligned}
\tag{R22.13}
\]
In particular, the new environment support depends on rho only through
its support P, not through its nonzero eigenvalues.

The matrix S_Q is the Schur complement of the already occupied input
support in the actual Choi matrix:
\[
\boxed{S_Q=H_{QQ}-H_{QP}H_{PP}^{-1}H_{PQ}.}
 \tag{R22.14}
\]
Here the blocks use B tensor P and B tensor Q, and the inverse exists
because H>0. The elementary block-inverse formula proves (R22.14).
The same construction is called a shorted positive operator in
operator/electrical-network theory; see Anderson (1971) and
Anderson-Trapp (1975). We use the finite-dimensional algebra directly,
without importing an entropy estimate from that literature.

Define the completely positive support map
\[
\Psi_Q(X)=S_Q^{1/2}(I_B\otimes X)S_Q^{1/2},
 \qquad X\in\mathcal B(Q).
 \tag{R22.15}
\]
It is trace-nonincreasing: for X>=0, (R22.13) is the compression of the
trace-preserving Phi^c(X), so Tr Psi_Q(X)<=Tr X. Equivalently
\[
0<\operatorname{Tr}_B S_Q\preceq I_Q.
 \tag{R22.16}
\]
If J_Phi>=c I_B tensor I_A/d, then H^{-1}<=d I/c,
M_Q<=d I/c and S_Q>=c I/d. Therefore
\[
cI_Q\preceq\operatorname{Tr}_B S_Q\preceq I_Q.
 \tag{R22.17}
\]
For the actual K_(n,p), one can take c=(4p/3)^n. It follows that
\[
c\,\operatorname{Tr}C
 \le\operatorname{Tr}\Psi_Q(C)\le\operatorname{Tr}C
 \quad(C\succeq0).
 \tag{R22.18}
\]

Apply this to the two inputs in (R22.3). The exact environment
coefficient in (R22.6) becomes
\[
\Omega(C_{E,e},C_{E,f})
 =\Omega(\Psi_Q(C_{A,e}),\Psi_Q(C_{A,f})).
 \tag{R22.19}
\]
This is a genuine actual weighted operator dictionary: the entire
environment birth kernel is determined by the true Choi matrix and
the retained input support. It is not merely covariance or an
unweighted error-algebra reduction.

No dimension-free entropy domination follows from (R22.17): its
explicit lower coefficient deteriorates exponentially with n, and
trace bounds alone do not order the conditional entropies in (R22.19).
The remaining proof burden is a quantitative signed comparison across
the two actual optimizing supports, including their reoptimization
deficits. Substituting the trace coefficient for that missing entropy
comparison would be invalid.

## R22.4. Why rank repair does not justify a uniform Taylor expansion

For every fixed full-rank input rho_delta, all three output states are
faithful on their fixed canonical supports. Accordingly all C in
(R22.3) vanish and
\[
\lim_{q\downarrow0}\Gamma_{ef}(q;\rho_\delta)/q=0.
 \tag{R22.20}
\]
Now take rho_delta=(1-delta)psi_+ +delta I_(A4)/2 and let
delta decrease to zero. Entropy continuity at each fixed q gives
Gamma(q;rho_delta)->Gamma(q;psi_+). Therefore
\[
\begin{aligned}
 \lim_{\delta\downarrow0}\lim_{q\downarrow0}
   \Gamma(q;\rho_\delta)/q&=0,\\
 \lim_{q\downarrow0}\lim_{\delta\downarrow0}
   \Gamma(q;\rho_\delta)/q&=2+4c_E>2.
\end{aligned}
\tag{R22.21}
\]
The limits do not commute. Making an input full rank at small score
cost is lawful, but a Taylor constant uniform in that rank repair
requires an additional proof.

## R22.5. What this changes for the large problem

The support map and the entropy asymptotic identify exactly what a
naive event-probability estimate misses. B22's word-length birth
filtration resums such support changes with a logarithmic entropy
correction. A22's central-future/Petz representation keeps a binary
root flag while resumming the noncommuting future. These operations
are compatible descriptions of retained boundary information.

They do not yet show that the remaining weighted within-birth-layer
entropies, compared between a joint optimizer and an external product
of local optimizers, have a sublinear cumulative cost. That is the
remaining actual gain-tail bridge.


\clearpage

# R22.6-8 - a common physical boundary, the improved residual, and the unresolved quantum block

All logarithms are base 2 unless written `ln`. The channel is the actual
`F=K_(n,p) tensor K_(n,p)` on the complete two-block input `A_n tensor A_n`.
This chapter does not replace that domain by the larger complete `A_(2n)`.
The operational identification of the regularized score with the requested
one-way rate is inherited from the earlier reduction, not reproved here.

## R22.6. Align the joint optimizer and the external local optimizer before cutting

Fix exact optimizing states
\[
t_F(\tau)=b_n,\qquad t_{K_n}(\alpha)=a_n,\qquad
 \sigma=\alpha\otimes\alpha,\qquad t_F(\sigma)=2a_n.
 \tag{R22.22}
\]
Neither factor of `sigma` is defined to be a marginal of `tau`. Let
\[
P_0=\operatorname{supp}(\tau+\sigma).
 \tag{R22.23}
\]
Starting from this common subspace, form the physical-word filtration
\[
\mathcal S_j^A=
 \operatorname{span}\{U_g\operatorname{ran}P_0:\ell(g)\le j\},
 \qquad 0\le j\le2(n-1),
 \tag{R22.24}
\]
where words use actual within-block transpositions in `S_n times S_n`.
Let `P_j^A` be its orthogonal increments. For the full true complement,
use the common initial environment support of `F^c(tau+sigma)` and the
same physical words to define `P_j^E`. B22.45 proves the exact relation
\[
\mathcal S_j^E=T^\dagger(B\otimes\mathcal S_j^A).
 \tag{R22.25}
\]
Thus both inputs use the same projectors, the same lower-triangular `T`,
and the same shorted-Choi diagonal blocks. There are at most
\[
r_n=2n-1
 \tag{R22.26}
\]
nonzero increments. Bob is faithful for every legal input at `p>0` and
needs no support filtration.

For `rho=tau,sigma`, let
\[
\rho(t)=(\mathcal P_{n,t}\otimes\mathcal P_{n,t})(\rho),\quad
 q_{\rho,X,j}=\operatorname{Tr}P_j^X F_X(\rho(t)),\quad
 \rho_{X,j}(t)=\frac{P_j^XF_X(\rho(t))P_j^X}{q_{\rho,X,j}}.
 \tag{R22.27}
\]
Zero-weight terms are omitted. Define
\[
\widehat S_X^\rho(t)=\sum_jq_{\rho,X,j}S(\rho_{X,j}(t)),\qquad
 \widehat t_\rho(t)=2S(F(\rho(t)))
                       -2\widehat S_E^\rho(t)-\widehat S_A^\rho(t).
 \tag{R22.28}
\]
For any state `zeta_X`, a purification `R_X X` and the selective projective
instrument with label `J_X` give the exact identity
\[
S(\zeta_X)-\sum_jq_jS(\zeta_{X,j})
 =I(J_X:R_X)\in[0,H(q)]\subseteq[0,\log_2r_n].
 \tag{R22.29}
\]
Indeed every conditional purified branch is pure, so its two reduced
entropies agree; the nonselective reference state remains the initial
reference state. The Holevo formula then proves the equality and bounds.
Consequently
\[
d_\rho(t):=\widehat t_\rho(t)-t_F(\rho(t))
 \in[0,3\log_2r_n],\qquad d_\rho(0)=0.
 \tag{R22.30}
\]
The factor 3 comes from one input entropy and twice the environment
entropy. These two projective instruments are entropy descriptions; no
claim that separately pinching A and E is one legal input operation is made.

The true relative loss and its aligned representation are
\[
\begin{aligned}
 W_n(t)&=[t_F(\tau)-t_F(\tau(t))]
          -[t_F(\sigma)-t_F(\sigma(t))],\\
 \widehat W_n(t)&=[t_F(\tau)-\widehat t_\tau(t)]
          -[t_F(\sigma)-\widehat t_\sigma(t)].
 \end{aligned}
 \tag{R22.31}
\]
The unpinched product mean factorizes exactly, so its second bracket is
`2 L_L`, without any marginal-optimizer assumption. Subtracting gives
\[
\boxed{|W_n(t)-\widehat W_n(t)|
       =|d_\tau(t)-d_\sigma(t)|\le3\log_2(2n-1).}
 \tag{R22.32}
\]
This improves the asymmetric residual from using independent filtrations.

The inherited actual-shuffle estimate, with the rate-one random
transposition normalization, is
\[
|G_n-W_n(t)|\le8n e^{-t/(n-1)}.
 \tag{R22.33}
\]
Therefore for `m_j=2^j n` and any nonnegative stopping function `psi`,
put `u_m=(m-1)psi(m)` and
\[
B_\psi(n)=4\sum_{j\ge0}e^{-\psi(2^jn)}.
\]
Whenever the explicit series is finite, summing (R22.32)-(R22.33) gives
\[
\boxed{\left|T_G(n,p)-
 \sum_{j\ge0}\frac{\widehat W_{m_j}(u_{m_j})}{2m_j}\right|
 \le B_\psi(n)+\frac{3\log_2n+6}{n}.}
 \tag{R22.34}
\]
For the logarithmic term use
\[
\sum_{j\ge0}\frac{3\log_2(2^{j+1}n-1)}{2^{j+1}n}
 \le\frac{3}{2n}\sum_{j\ge0}\frac{\log_2n+j+1}{2^j}
 =\frac{3\log_2n+6}{n}.
\]
At `u_m=(m-1)ln m`, the mixing residual is `8/n`, so
\[
\boxed{\left|T_G(n,p)-
 \sum_{j\ge0}\frac{\widehat W_{m_j}((m_j-1)\ln m_j)}{2m_j}\right|
 \le\frac{3\log_2n+14}{n}.}
 \tag{R22.35}
\]
The equality is first established for finite sums. Absolute convergence
of the new signed series follows from that of the known nonnegative
`G` series and the displayed summable residuals. No effective convergence
rate for `G` is used or concluded.

### A common filtration does not regularize each endpoint for free

The initial state `tau` need not be faithful on the larger common `P_0`,
and neither need `sigma`. Each one's leading coefficient within a
common birth block may therefore be singular. Their sum, and every
positive mixture `(1-q)sigma+q tau`, is faithful at the corresponding
leading order. At every positive time each endpoint is faithful on the
entire canonical support, because the Poisson walk gives positive weight
to every group element and the twirl is faithful. These facts do not
give a uniform analytic entropy expansion at zero time for each
individual common block. The individual-filtration analyticity assertion
in B22.35 must not be transplanted to (R22.24) without this qualification.

## R22.7. Full-rank near-exact optimizers can retain the entire problem in one block

There is a rigorous test of what the birth representation alone achieves.
Let `omega=I_(A_n)/d_n` and `epsilon=n^(-3)`, and set
\[
\alpha_\epsilon=(1-\epsilon)\alpha+\epsilon\omega,\qquad
 \tau_\epsilon=(1-\epsilon)\tau+\epsilon\omega\otimes\omega.
 \tag{R22.36}
\]
Both are faithful. The inherited entropy-continuity bounds for the actual
scores, whose Bob dimensions are `2^n` and `2^(2n)`, give
\[
\begin{aligned}
 |t_K(\alpha_\epsilon)-a_n|
     &\le7n\epsilon+5h_2(\epsilon),\\
 |t_F(\tau_\epsilon)-b_n|
     &\le14n\epsilon+5h_2(\epsilon).
 \end{aligned}
 \tag{R22.37}
\]
They follow from trace-distance contraction, a purifier of rank at most
the input dimension, and entropy continuity in the two output entropies
and input entropy. Their precise constants are conservative.
Score additivity on the product input then yields
\[
\boxed{\left|
 [t_F(\tau_\epsilon)-2t_K(\alpha_\epsilon)]-G_n
 \right|\le28n\epsilon+15h_2(\epsilon)
 =O(n^{-2}).}
 \tag{R22.38}
\]
There is a sharper independent check using the exact binary mixture
identity proved below. With `h=h_2(epsilon)`, its two mixture corrections
`Delta_L,Delta_J` lie in `[-3h,h]`. Additivity of the flat product score gives
\[
t_F(\tau_\epsilon)-2t_K(\alpha_\epsilon)
 =(1-\epsilon)G_n+\Delta_J-2\Delta_L.
\]
Since `0<=G_n<=b_n<=2 log_2 d_n<=2n`, this improves (R22.38) to
\[
\boxed{\left|[t_F(\tau_\epsilon)-2t_K(\alpha_\epsilon)]-G_n\right|
 \le2n\epsilon+7h_2(\epsilon).}
 \tag{R22.38a}
\]
Yet their common starting support is already all of `A_n tensor A_n`.
The birth filtration therefore has only `j=0`, `r=1`, `d_rho=0`, and no
off-diagonal birth-neighbor restrictions. The same is true in the complete
canonical environment support. Nearly the whole original optimization
gap can thus remain in the only quantum block, even at vanishing absolute
score deficit, not merely a vanishing per-spin deficit.

This is not a counterexample to a small `G_n`. It proves that the small
number of birth labels, their entropy bound, and the birth-neighbor
algebra do not alone constitute the missing gain-tail estimate. A new
inequality for the real within-block quantum states is still necessary.
Rank repair remains useful only with a separately controlled spectral
or weighted comparison estimate.

## R22.8. A near-product soft reference can hide the very gain being bounded

For `sigma` and `tau` in (R22.22), take
\[
\beta_q=(1-q)\sigma+q\tau,\qquad0<q<1.
 \tag{R22.39}
\]
For the binary input ensemble let `chi_X=I(J:X)`, `X=A,B,E`, after the
actual corresponding map. Direct entropy mixing gives
\[
t_F(\beta_q)=(1-q)2a_n+qb_n+\Delta_q,\qquad
 \Delta_q=2\chi_B-2\chi_E-\chi_A.
 \tag{R22.40}
\]
Each `chi_X` is in `[0,h_2(q)]` and data processing gives `chi_B<=chi_A`.
Hence
\[
-3h_2(q)\le\Delta_q\le h_2(q).
 \tag{R22.41}
\]
In particular the exact joint regret is
\[
\boxed{b_n-t_F(\beta_q)=(1-q)G_n-\Delta_q.}
 \tag{R22.42}
\]
Although `beta_q` is trace-close to the external product `sigma` and
`D_max(tau||beta_q)<=log_2(1/q)`, its joint regret can be essentially the
unknown `G_n`. A proposed proof which pays that joint regret without
an independent estimate is circular. Its marginals may still be close to
the locally optimizing `alpha`; that is a different statement.

At time `t`, write the analogous mixture term as `Delta_q(t)` and let
`L_rho=t_F(rho)-t_F(rho(t))`. An exact additional ledger is
\[
L_{\beta_q}=(1-q)L_\sigma+qL_\tau
                 +\Delta_q(0)-\Delta_q(t).
 \tag{R22.43}
\]
Dividing by a small `q` to solve this identity for the desired relative
loss incurs `1/q`; the binary entropy bound alone does not rescue it.
Together with R22.38, this identifies a precise failure test for the next
bridge: it must control the weighted quantum comparison within a common
physical block and charge actual external local regret, without
substituting a joint deficit which already contains `G_n`.

The common-filtration residual and its constants were independently
checked by both the history and scale branches. The full-rank diagnostic
was proposed independently in the scale audit and checked again here.


\clearpage

# Root integration and audit disposition

Date: 2026-10-22. All mathematical assertions use the frozen actual
Pauli/depolarizing noise, full physical singlet, full input purifier and
whole true environment unless explicitly called a generic convention
diagnostic. No finite search certifies an optimizing input here.

## What was independently checked

| Claim | Independent check | Disposition |
|--|--|--|
| R22.1-9 / B22.5-19, entropy at a rank boundary and the newborn source-ambiguity coefficient | Root and B derived the same expansion separately; D's actual uniform-Poisson calculation gives a distinct check | Analytic fixed-path result; no blocklength-uniform remainder |
| R22.10-19, the full bath vectorization and shorted-Choi map | C independently multiplies genuinely complex matrices and proves the inverse identities; root actual-K4 script also checks them | PASS; canonical-support convention essential |
| B22.43-59, weighted triangular geometry and the upper-neighbor recurrence | C supplies an analytic audit plus a separate complex-basis verifier | PASS; finite-time higher blocks/coherences must remain |
| B22.25-42, individual birth filtration and entropy residual | D independently proves range closure, leading faithfulness and the one-sided tail constants | PASS with fixed-state/fixed-block regularity scope |
| Common-root R22.22-35 | A and C independently verify the entropy compensator and dyadic constants | PASS; common individual leading matrices may be singular |
| B22.82 onward, dimension-free entropy-reduction continuity and improved endpoint | A, D and root independently verify the mixing-defect proof and geometric sums | PASS; representation error only |
| B22.60-77, actual cat birth effect and probability weighting | D checks the physical measurement, non-Hermitian quadratic DPI, Rayleigh quotient and core padding | PASS; no inverse-probability bound and no unqualified high-rank claim |
| C22.8-36, stopping, subcritical slab truncation and event cutoffs | Root reviews the true event rate, independent-edge support graph and factorized two-block cutoff | PASS; topology truncation is not quantum decoupling |
| C22.53-56, optimized horizon under a sublinear physical recurrence | Root proposed the balancing exponent; C independently proved the full formula | Conditional theorem only: actual beta<1 is OPEN |
| D22 actual flat-state spectra and parity absolute expansion | Rational annihilating polynomials, trace moments and rational logarithm bounds; A and B audit parity grouping | PASS for the stated actual finite object and selected unweighted expansion |
| A22.1-5, central-future one-root recovery | B and root verify centrality, covariance, singular-support Petz placement and the Jordan constant | PASS; one retained root does not bound all roots |
| A22.9, common POVM, residual channels and soft comparator | Root and B derive the POVM independently; actual support/order relations checked by C | PASS; residual channel generally differs from original Kc |
| R22.36-43, full-rank repair and comparator circularity | C proposed the one-block test; A independently sharpens it by exact mixture accounting | PASS; almost the whole gap can remain in one quantum block |

## Corrections retained in the final report

1. Kato-Kuwahara 2504.02235v2 has the BP-channel title and calls the general
CMI absolute-expansion nonconvergence assertion Conjecture 3. The initial
lead was corrected; it is not a universal theorem available for use here.
2. Common filtration and individually faithful zero-time leading blocks
cannot both be assumed without proof. The positive soft mixture is
faithful at leading order; each endpoint may not be.
3. An ordinary Petz map is used as a constructed upper-error witness, not
as an automatically robust optimal recovery. The valid specified-recovery
CMI upper direction is separately proved.
4. Complete random-transposition decay is normalized to total event rate
one. A factor of binom(n,2) is not dropped.
5. The graph and event cutoffs act separately on each block, preserving
the product comparison mean. A common joint event cutoff would spoil it.
6. The parity state is full rank in its embedded module code, not in the
whole larger singlet. The selected absolute subset expansion is not all
possible weighted or grouped Poisson expansions.
7. The cat's small conditional probability obstructs unweighted
normalization, not a genuine subnormalized information budget.
8. Pure-state local plateaux and pair-replacement swap contractions are
inherited from earlier rounds, not rediscovered new theorems.
9. A recurrence for the common hat score pays its extra representation
residual. A recurrence for the true score does not. The improved late
endpoint representation uses a longer time and does not silently reuse
the shorter-time truncation constants.
10. The previous operational identification with Q, the explicit fusion
tail and physical length reduction remain inherited interfaces. This
round does not claim to have independently reaudited every older proof.

## What the certificates mean

`verification/ALL_CERTIFICATES.json` records exact script hashes, exit
codes, elapsed times and logs for seven Round22 checks. The audit script
contains exact rational matrix/spectrum/logarithm certificates. Other
scripts include floating diagnostics of actual channels or of explicitly
declared generic complex matrices. These tests corroborate conventions
and finite identities; the all-n arguments are the written proofs.

The archive preserves the old actual-K4 construction imported by current
scripts. It also contains selected inherited proof chapters to make the
interfaces reviewable. No numerical point p=1/5 is a proof criterion.

## Final disposition

The actual effective gain tail T_G, a certified new tight capacity interval,
and an analytic final rate formula remain OPEN. The remaining first
unproved estimate is an amortized signed within-block/coherence entropy
flux bound, on the actual Poisson-weighted trajectories of a joint exact
optimizer and an external product of local exact optimizers, paying
compatible external local regret. The operator and history identities now
specify that estimate more precisely; they do not establish it.

Independent derivations by multiple agents reduce convention errors but
are not independent external peer review, and do not convert a conditional
physical estimate into an unconditional theorem.


\clearpage

# Independent C22 audit of the actual born kernel and common filtration

This is an independent algebraic and entropy audit of root R22.1-21 and
kernel B22.25-75, with the common-filtration improvement communicated by
root. It does **not** prove an effective actual `G` tail. All logarithms in
entropies are base two. All claims below are finite dimensional unless an
explicit all-`n` bound is given.

## CA22.1. Vectorization, the true bath, and the Schur complement

Let `A_mu:A_r -> B_d` be a minimal set of `dr` Kraus operators of a
full-Choi-rank channel. Fix the row index `(b,a)` and the convention

\[
T_{(b,a),\mu}=\overline{(A_\mu)_{b,a}}.
\]

For an arbitrary matrix `X`, direct multiplication, with no assumption
that `X` is real, gives

\[
[T^\dagger(I_B\otimes X)T]_{\mu\nu}
 =\sum_{b,a,c}(A_\mu)_{ba}X_{ac}
                \overline{(A_\nu)_{bc}}
 =\operatorname{Tr}A_\mu X A_\nu^\dagger.
 \tag{CA22.1}
\]

Consequently `H=TT^dagger=bar J`, in this fixed ordering, and
`Tr_B H=I_A`. The conjugation in root R22.10 and kernel B22.43 is correct.
It cannot be dropped by assuming the density matrix is real.

For a true, possibly nonminimal bath, Stinespring uniqueness supplies a
fixed isometry `J:E_min -> E_true`, independent of the input and of its
purification. For every joint input `rho_RA`,

\[
(\mathrm{id}_R\otimes K^c_{\rm true})(\rho_{RA})
 =(I_R\otimes J)(\mathrm{id}_R\otimes K^c_{\min})(\rho_{RA})
                  (I_R\otimes J^\dagger).
 \tag{CA22.2}
\]

Thus this minimal representation preserves all reference correlations,
coherences and nonzero bath spectra. It is not Pauli-label dephasing.
Kernel projectors must be interpreted on the **common canonical bath
support**. Permanently unused directions in an oversized true bath never
get populated and are excluded from inverses.

Take `P=supp rho`, `Q=I-P`, and let `iota_Q:B tensor Q -> B tensor A`
be the inclusion. When `Q=0` all newborn terms are zero and the following
construction has its empty-space interpretation. Otherwise

\[
M_Q=\iota_Q^\dagger H^{-1}\iota_Q,\quad
 S_Q=M_Q^{-1},\quad
 W_Q=T^{-1}\iota_Q,\quad
 J_Q=W_QM_Q^{-1/2}.
\]

Then `W_Q^dagger W_Q=M_Q` and `J_Q` is an isometry. Since `rho_P>0`,

\[
\ker K^c(\rho)=\{v:(I_B\otimes P)Tv=0\}
               =T^{-1}(B\otimes Q).
\]

For every matrix `sigma`,

\[
J_Q^\dagger K^c(\sigma)J_Q
 =S_Q^{1/2}(I_B\otimes Q\sigma Q)S_Q^{1/2}.
 \tag{CA22.3}
\]

Block inversion of `H` proves

\[
S_Q=H_{QQ}-H_{QP}H_{PP}^{-1}H_{PQ}.
 \tag{CA22.4}
\]

The signs, inverse placements and side on which the square roots occur in
R22.11-19 are therefore correct. The map
`Psi_Q(X)=S_Q^(1/2)(I_B tensor X)S_Q^(1/2)` is CP and trace
nonincreasing, because (CA22.3) is a compression of a CPTP complement.
Equivalently `Tr_B S_Q<=I_Q`. If `H>=c I/d_B`, the inverse order gives
`S_Q>=c I/d_B`, hence `c I_Q<=Tr_B S_Q<=I_Q`. For the actual physical
channel `c=(4p/3)^n` is valid. The exponentially small lower bound is not
a dimension-independent information inequality.

For the newborn source ambiguity
`Omega(C,D)=H(C)+H(D)-H(C+D)`, the two actual bath matrices are fixed
isometric copies of `Psi_Q(C_A,e)` and `Psi_Q(C_A,f)`. Therefore R22.19
is an exact identity. Trace bounds or Schur-complement associativity do
not by themselves compare the resulting conditional entropies at two
different supports.

## CA22.2. The triangle direction and the finite-time terms

From Stinespring covariance `W U_A=(U_B tensor U_E)W`, coefficient
comparison in the convention (CA22.1) yields

\[
U_E T^\dagger=T^\dagger(\overline{U_B}\otimes U_A).
 \tag{CA22.5}
\]

No conjugation belongs on `U_A` in this formula. The receiver's physical
permutation matrices happen to be real; the singlet's adapted input basis
need not be real.

For the actual word-birth subspaces,

\[
\mathcal S_j^E=T^\dagger(B\otimes\mathcal S_j^A),\qquad
 \dim P_j^E=d_B\dim P_j^A.
 \tag{CA22.6}
\]

If `i<j`, vectors in `P_j^E` are orthogonal to
`T^dagger(B tensor S_(j-1)^A)`, so

\[
(I_B\otimes P_i^A)TP_j^E=0.
\]

Thus `T`, with input-birth rows and environment-birth columns, is **lower
triangular**; `T^dagger` is upper triangular. Its square diagonal blocks
`T_j` are invertible. Cholesky elimination on the prefix through `j`
gives

\[
T_jT_j^\dagger
 =H_{jj}-H_{j,<j}H_{<j,<j}^{-1}H_{<j,j}.
 \tag{CA22.7}
\]

An empty eliminated prefix for `j=0` contributes zero. This verifies
B22.47-52 analytically, independent of the finite diagnostic scripts.

Let `A_A,j` be the leading input birth matrix on an individual's own
filtration. Projection of the Poisson series gives

\[
A_{E,j}=T_j^\dagger(I_B\otimes A_{A,j})T_j.
 \tag{CA22.8}
\]

This is a leading-order formula only. With
`T_ij=(I_B tensor P_i^A)TP_j^E`, the exact positive-time formula is

\[
P_j^E K^c(\rho(t))P_j^E
 =\sum_{i,k\ge j}T_{ij}^\dagger
 (I_B\otimes P_i^A\rho(t)P_k^A)T_{kj}.
 \tag{CA22.9}
\]

Both higher diagonal blocks and higher off-diagonal coherences matter.
They are not generally positive summands separately. Deleting them is
not a channel approximation justified by positivity. In particular the
nearest-neighbor property below is a property of the physical generators,
not of `T`: the latter may have every lower block nonzero.

The normalized map of B22.55 is also correct. If
`R_j=Tr_B(T_jT_j^dagger)>0`, then

\[
\widetilde\Psi_j(X)
 =T_j^\dagger[I_B\otimes(R_j^{-1/2}XR_j^{-1/2})]T_j
\]

is CPTP, and the normalized birth input is tilted to
`R_j^(1/2) A_A,j R_j^(1/2)/Tr(R_j A_A,j)`. It is not generally
`A_A,j/Tr A_A,j`. Its positive inverse on its image does not assert a
trace-preserving physical recovery on the whole environment.

The actual cat construction in B22.60-75 gives the appropriate warning:
the first-birth effect can be superpolynomially small even for inputs
whose score deficit is only polylogarithmic. Its quadratic data-processing
step is valid for the displayed possibly non-Hermitian cross operator:
apply the measurement to the full positive `2 by 2` operator block and
take its Schur complement. Probability weighting must remain present.
This does not contradict a properly weighted amortized bound.

## CA22.3. Faithfulness and exactly what the entropy residual proves

For an individual's own filtration, every nonzero birth increment is
spanned by actual words of length exactly `j` after projection. All
permitted physical rates are strictly positive. Therefore the positive
sum defining `A_X,j` is faithful on `P_j^X`. For every `t>0`, the Poisson
series gives

\[
P_j\rho_X(t)P_j\succeq e^{-\lambda t}t^j A_{X,j}>0.
\]

The normalized block has a faithful analytic limit at zero on that
individual filtration. The entropy expansion is a fixed-dimensional
statement. There is no uniform bound on its derivatives, inverse minimum
eigenvalue, radius, or dependence on a rank-repair parameter.

For **any** projectors summing to the full support, put
`q_j=Tr P_j rho`, `rho_j=P_j rho P_j/q_j`. Pinching gives

\[
S(\rho)-\sum_jq_jS(\rho_j)
 =H(q)-D(\rho\|\sum_jP_j\rho P_j)
 =I(J:R_\rho)\in[0,\log_2r].
 \tag{CA22.10}
\]

The last equality uses an auxiliary full purifier of `rho`; after the
projective outcome each conditional bipartite pure state has equal
entropies. An original reference before an unrecorded shuffle need not be
that purifier. This representation does not implement a simultaneous
legal input pinching for both the channel and its complement.

For the score, Bob is faithful at positive physical noise and no Bob birth
decomposition is needed. With `hat S_X=sum q_j S(rho_j)`,

\[
d_\rho(t):=\widehat t_\rho(t)-t(\rho(t))
 =[S(\rho_A)-\widehat S_A]
   +2[S(\rho_E)-\widehat S_E]\in[0,3\log_2r].
 \tag{CA22.11}
\]

This proves the claimed error estimate but provides no sign for the
resulting hat loss or hat joint-minus-product comparison.

## CA22.4. Common filtration: the sharper bound and its limitation

Use the joint channel `F=K_n tensor K_n`, exact optimizers `tau,alpha`,
and the external legal product `sigma=alpha tensor alpha`. Construct one
filtration from

\[
P_0^A=\operatorname{supp}(\tau+\sigma),\qquad
 \mathcal S_j^A=\operatorname{span}_{\ell(g)\le j}U_gP_0^A,
 \quad \mathcal S_j^E=T^\dagger(B\otimes\mathcal S_j^A).
 \tag{CA22.12}
\]

No marginal condition relating `alpha` and `tau` is required. There are
at most `r=2n-1` nonzero increments. Initially both states are entirely in
the same `j=0` layer. Define

\[
\widehat L_\rho(t)=t_F(\rho)-\widehat t_\rho(t),\quad
 \widehat W_n=\widehat L_\tau-\widehat L_\sigma.
\]

The physical product shuffle obeys
`t_F(sigma(t))=2t_K(P_t alpha)`, so these are the same actual comparison
and external local optimizer as before. From (CA22.11),

\[
W_n(t)-\widehat W_n(t)=d_\tau(t)-d_\sigma(t),\quad
 |W_n(t)-\widehat W_n(t)|\le3\log_2(2n-1).
 \tag{CA22.13}
\]

For any modified horizon `u_m=(m-1)psi(m)` with
`B_psi(n)=4 sum_j exp[-psi(2^j n)]<infinity`,

\[
\boxed{\left|T_G(n)-\sum_{j\ge0}
 \frac{\widehat W_{2^jn}(u_{2^jn})}{2^{j+1}n}\right|
 \le B_\psi(n)+\frac{3\log_2n+6}{n}.}
 \tag{CA22.14}
\]

Indeed `log(2m-1)<=log m+1`, `sum 2^-j=2`, and `sum j2^-j=2`.
At `psi(m)=ln m`, `B_psi=8/n`, giving
`(3log_2 n+14)/n`. Finite sums first, then the inherited actual gain
summability and the summable displayed errors, justify convergence. In
particular the hat series is absolutely convergent. These constants and
the symmetry of the error were independently checked.

**The common-filtration tradeoff:** individually `A_tau,j` or
`A_sigma,j` need not be faithful on a common `P_j`. Only their sum, or a
positive soft mixture's leading matrix, is automatically faithful there.
Already on the two-dimensional actual `A_4`, a common `P_0=I` may contain
two different pure starting states. Each one's `j=0` block is initially
rank one and gains an internal eigenvalue under a physical swap. Its
entropy can contain a `t log(1/t)` term *within the common block*.
Thus common alignment does not preserve the individual's zero-time
analytic entropy conclusion of B22.35. At strictly positive time all
states are faithful on their full canonical supports, so the finite-time
block formulas remain valid. The common residual theorem (CA22.14)
uses no zero-time analyticity assumption and is unaffected.

## CA22.5. The exact nearest-neighbor dynamics retain quantum blocks

For an actual transposition, `U_e=U_e^dagger=U_e^-1` and
`U_e S_j subset S_(j+1)`. Taking adjoints proves

\[
P_i^XU_e^XP_j^X=0\quad(|i-j|>1),\qquad X=A,E.
 \tag{CA22.15}
\]

Taking the adjoint of (CA22.5), and using that the transpositions are
Hermitian, gives `TU_e^E=(bar U_e^B tensor U_e^A)T`. Let the latter
operator's birth blocks be `D_ij^e`. In its `(j,j+1)` block, lower
triangularity and tridiagonality leave exactly one term on each side:

\[
D_{j,j+1}^eT_{j+1}
 =T_j(P_j^EU_e^EP_{j+1}^E).
 \tag{CA22.16}
\]

B22.59 has the correct upper-neighbor direction. General other blocks
of the identity have more terms and cannot be simplified in this way.

To see the actual dynamic burden, define every operator block
`X_jk=P_j rho_X(t)P_k` and `U_e,ji=P_j U_e P_i`. The exact generator is

\[
\dot X_{jk}
 =\sum_e r_e\!\sum_{\substack{|i-j|\le1\\|l-k|\le1}}
 U_{e,ji}X_{il}U_{e,kl}^{\dagger}-\lambda X_{jk}.
 \tag{CA22.17}
\]

This is nearest-neighbor evolution on the **two indices** of a block
matrix. The diagonal equations depend on the off-diagonal blocks
`X_il`; the numbers `q_j=Tr X_jj` do not form a closed classical birth
chain. The within-block dimensions can still be exponential.

For `t>0`, differentiation of the entropy perspective gives

\[
\widehat{\mathcal E}_X(\rho(t))
 :=\frac{d}{dt}\widehat S_X(t)
 =-\sum_j\operatorname{Tr}\dot X_{jj}
                      \log_2(X_{jj}/q_j).
 \tag{CA22.18}
\]

The `1/ln 2` and `dot q_j` contributions cancel inside each normalized
block; (CA22.17) is to be substituted without dropping its coherences.
The exact common-filtration signed flux is

\[
\widehat{\mathcal J}_F(\rho(t))
 =\widehat{\mathcal E}_A+2\widehat{\mathcal E}_E
                         -2\mathcal E_B,
\]
\[
\widehat W_n(v)-\widehat W_n(u)
 =\int_u^v[\widehat{\mathcal J}_F(\tau(t))
           -\widehat{\mathcal J}_F(\sigma(t))]dt.
 \tag{CA22.19}
\]

Use improper limits if `u=0`; finite entropy and the exact endpoint
representation ensure the limit exists. The individual hat productions
are not asserted nonnegative or nonincreasing: pinching generally does
not commute with the shuffle. For the unpinched entropy, in contrast,
centrality and DPI give the valid shape constraint

\[
\mathcal E_X(\rho_s)
 =\sum_er_eD(U_e\rho_sU_e^\dagger\|\rho_s)\ge0,
 \qquad \mathcal E_X(\rho_{s+t})\le\mathcal E_X(\rho_s).
 \tag{CA22.20}
\]

This also holds with arbitrary quantum memory. It does not order the
signed combination, or its differences at two independently optimized
inputs.

## CA22.6. A strict diagnosis: almost the whole gain can remain in one block

The inability of birth counts alone to close the converse can be made
quantitative within the actual complete-singlet model. Set

\[
\alpha_\epsilon=(1-\epsilon)\alpha+\epsilon\omega_n,\quad
 \tau_\epsilon=(1-\epsilon)\tau
                   +\epsilon(\omega_n\otimes\omega_n),\quad
 \sigma_\epsilon=\alpha_\epsilon\otimes\alpha_\epsilon.
 \tag{CA22.21}
\]

All three states are full rank on their legal domains. The common root
span of `tau_epsilon,sigma_epsilon` is the entire joint input, so the
word-birth filtration has exactly **one** layer, `P_0=I`, at A and E.
The entropy residual is zero, and all nearest-neighbor statements become
vacuous. No state has been replaced outside the legal complete singlet.

The actual dimension bounds are `log dim A<=n`, `log dim B=n`,
`log dim E<=2n` for one block, giving the score continuity bound
`|t(rho)-t(eta)|<=7n delta+5h_2(delta)`. For the joint channel replace
`n` by `2n`. Therefore

\[
\boxed{\left|[t_F(\tau_\epsilon)-2t_K(\alpha_\epsilon)]-G_n\right|
 \le28n\epsilon+15h_2(\epsilon).}
 \tag{CA22.22}
\]

For `epsilon=n^-3` the right side is `O(n^-2)` (the binary entropy term
is smaller, `O(log n/n^3)`). Thus almost the entire original optimizing
gap can reside in the unique within-birth block of legal almost
optimizers. This is not a counterexample to a vanishing `G` tail. It
proves that counting birth layers, or imposing only their adjacency,
does not remove the substantive signed within-block entropy problem.

## CA22.7. First missing inequality and the horizon consequence

A once-paid binary-root information budget is useful only for comparisons
of the **same full** terminal cq experiment on a common tree. It does not
automatically compare the actual two-state flux (CA22.19). C22.57-66
already provide a legal actual-noise example where root divergence is
`O(log n)` but the accumulated difference of actual flag information and
signed score loss is extensive. That example has extensive comparator
regret and a selected disjoint-pair law, so it does not refute a correctly
regret-sensitive, physically weighted uniform-shuffle inequality.

For clarity, the first missing layer estimate can now be stated on
explicit operators, rather than only on a scalar `G`. For common birth
blocks of the actual joint and external product trajectories, substitute
the exact block generator (CA22.17), including its coherences, in

\[
\begin{aligned}
 \mathcal F_n(s,\Delta)
 &:=\int_s^{s+\Delta}
 [\widehat{\mathcal J}_F(\tau_t)
  -\widehat{\mathcal J}_F(\sigma_t)]\,dt,\\
 \widehat{\mathcal J}_F(\rho_t)
 &:=-\sum_{X=A,E}c_X\sum_j
 \operatorname{Tr}\dot X^{\rho}_{jj}
                  \log_2(X^{\rho}_{jj}/q^{\rho}_j)
       -2\mathcal E_B(\rho_t),\\
 c_A&=1,\qquad c_E=2.
 \end{aligned}
 \tag{CA22.23}
\]

The environment blocks in this expression must satisfy the actual
triangular relation (CA22.9), its tilted leading map, and (CA22.16).
What is **not known** is a sublinear, compatible amortized bound on the
positive signed flux in (CA22.23), including external local
reoptimization regret. Neither tridiagonality nor a trace bound on
`R_j` supplies it. Replacing (CA22.23) by its absolute summands incurs
extensive costs already before the long mixing time.

An acceptable closure would construct an independently defined,
nonnegative retained-boundary defect `V_l` on this common physical cut
tree, and prove, for each whole slab of duration at most `theta n`,

\[
V_l\le A V_{l-1}+C_1n^\beta,\quad
 V_0\le C_0n^\beta,\quad
 \widehat W_n(u_n)\le V_{L_n},\qquad \beta<1.
 \tag{CA22.24}
\]

`V_l` cannot be defined as an unknown future gain or obtained by charging
the same root divergence afresh at each cut. It must pay the actual
within-block log terms and comparator regret in (CA22.23). Equation
(CA22.24) is the **missing** operator/entropy bridge, not a theorem proved
by this audit. No `beta<1` has been established for the actual optimizer.

Once such a physical defect theorem exists, the earlier scale calculation
has a sharp explicit consequence. Put `theta=1/(8e)`,

\[
A_*:=\max\{2,A\},\quad
 \kappa=\ln A_*/\theta,\quad
 c=\frac{1-\beta}{1+\kappa},\quad
 C'=A_*\left(C_0+\frac{C_1}{A_*-1}\right).
\]

At `u_n=c(n-1)ln n`, `L_n<=1+(c/theta)ln n`, so
`V_L<=C'n^(1-c)` and the true-shuffle mixing error is at most
`8n^(1-c)`. Consequently, **conditionally** on the actual defect
theorem, the explicit effective bound is

\[
T_G(n)\le
 \frac{(C'+8)n^{-c}}{2-2^{1-c}}
 +E_{\rm graph}(n)+E_{\rm event}(n)
 +\frac{3\log_2n+6}{n}.
 \tag{CA22.25}
\]

The last term is needed when the recurrence bounds the common-filtration
hat score rather than the true score; it is absent if it directly bounds
the true score. Every fixed finite per-**slab** amplification `A` is
allowed. An amplification per elementary event is not covered. This
conditional implication has been checked independently; the actual
sublinear forcing hypothesis has not been proved.

## Audit disposition

* Pass: actual newborn Schur complement, the full-reference minimal-bath
  representation, vectorization conjugations, lower triangle, leading
  and finite-time environment formulas, normalized spectral tilt, and
  upper-neighbor covariance recurrence.
* Pass with the stated scope: individual-filtration leading faithfulness,
  fixed-path support entropy asymptotics, logarithmic entropy residual,
  and the common-filtration symmetric error improvement.
* Required limitation: common alignment can reintroduce internal support
  births in an individual block; positive-time validity does not imply
  uniform zero-time analytic control.
* Still open: actual signed within-block/coherence flux and compatible
  external reoptimization. The new algebra is a precise representation
  of this missing mechanism, not a converse by itself.

`verify_cross_audit.py` supplies an independent finite convention check
using genuinely complex Kraus operators, density matrices and adapted
bases: 12 generic full-Choi cases, three complex-basis covariant qutrit
cases, and the actual `A_4` common-root singularity example. The maximum
generic algebra error was below `2.1e-14`; all checks passed. These are
convention diagnostics, not physical all-`n` certificates. In particular
the generic channels are not claimed to be singlet depolarizing channels.
The all-`n` content is the analytic argument above.



# B22 independent cross-audit

Auditor: kernel branch B. Date: 2026-10-22. These checks are independent
algebraic derivations of the indicated interfaces, not global-optimizer
certificates from floating calculations.

## A22 central-future and Petz interface - PASS

Read `../history/PROOFS.md`, A22.1-A22.5a. Conjugation invariance of the
actual future law implies `P Ad_U=Ad_U P`, although an individual future
word need not commute with the root. Evaluation of the four cq entropies
therefore gives `Q=I(root:future|X)` exactly, with no order correction.
For fair root pinching, `sigma=M_e rho` and

`Q=D(rho||sigma)-D(P rho||P sigma)=C_e(rho)-C_e(P rho)`.

The support bound `rho<=2sigma` makes the relative entropies finite at
singular input. One fixed root's losses telescope to at most one bit along
a true central prefix. That conclusion does not charge an arbitrary
number of newly created roots.

The ordinary Petz map at `(sigma,P)` is root covariant: `sigma`, `P sigma`
and their supported inverses commute with `U`, and `P^dagger` intertwines
it. The map is trace preserving on `supp P sigma`; extending its complement
to a root-invariant state gives a root-covariant CPTP extension. Thus
`M_e R(P rho)=sigma`, and relative-entropy data processing followed by
binary-coherence continuity proves the explicit upper witness.

The sharpened continuity constant

`g(delta)=delta+(1+delta) h2(delta/(1+delta))`

is correct. The convexity defect of binary coherence belongs to the
single interval `[0,h2(mixing probability)]`, so subtraction pays one,
not two, binary mixing terms. Earlier drafts with `2delta` can be improved
to `delta` as in A22's final proof. The Jordan parts need not be cq in the
coherent-sector realization, but they stay within the isometric image
where conditional entropy lies in `[-1,0]`; the convex-defect proof avoids
this potential orientation issue altogether.

For biased roots the shared recovered mean gives
`(1-q)(rho'_0-rho_0)=-q(rho'_1-rho_1)`, hence the full cq trace distance is
exactly `2q d_1`. The loss is at most `min(h2(q),g(2q d_1))`. This need not
be quadratic at a rank boundary.

`verify_birth_geometry.py` independently builds the whole actual minimal
32-dimensional bath for the physical K4 channel and checks A's sharpened
bound on A/B/E at five noise parameters and four positive times. For this
example the root center is the canonical state, so the Petz map for the
self-adjoint central shuffle is exactly `P_t` and the recovered state is
`P_(2t) rho`. These are floating diagnostic confirmations only.

## D22.3 soft-parity all-orders obstruction - PASS

Read `../audit/PROOFS.md`, D22.3, and the exact verifier.
For `zeta_m=2^-m(I+delta X_L^(tensor m))`, every nonempty chosen lazy swap
subset maps to the product canonical input. Thus every nonempty-subset
score loss equals one common physical value `F`. Inclusion-exclusion gives
the exact coefficient `(-1)^(|T|+1)F`, so the raw absolute sum is
`(2^m-1)F`. This is an algebraic identity, independent of any bath
measurement.

The score identity `F=d(delta)+2D_E-2D_B` has the correct signs. With
`delta=1/2`, the actual RLD-mode bound
`D_B<=log2(1+delta^2 q_X(p)^m)` and the exact
`q_X(1/8)=335089375/469635732<3/4` imply `F>1/16` for `m>=8` over
`p in [1/8,1/4)`. Monotonicity of this physical quadratic coefficient in
`p` follows from channel composition and quadratic data processing, with
the same canonical center; it is not an unproved covariance inference.
Padding an exact core by `m=O(log N)` modules gives only an `O(log N)`
score deficit while retaining a polynomially large raw absolute subset
sum. This does not contradict a typical-history average or prove that
`G_n` is large. The physical swap site labels should be read with module
index starting at zero, or shifted to `4i-3,4i-2` with index starting at
one; D was informed of this minor convention.

## D22.6 full uniform-Poisson rare-time obstruction - PASS

Read the complete two-layer statement and rederived it. For a pure actual
input and `a_X=Tr Q_X T_X rho_X`, entropy perturbation gives

`t(P_t rho)=-(a_A+2a_E)t log2(1/t)+b t+o(t)`.

Bob is faithful for every fixed positive noise, so has no newborn term.
Using `P_t P_t=P_(2t)` cancels the logarithm and leaves
`Gamma_sh(t)/t -> 2a_A+4a_E`. Centrality is needed to identify this
mixed entropy difference with the two full-history flag CMI experiment;
it cannot be freely removed for a selected noncentral future.

The lower estimate `a_E>=(4p/3)^n a_A` follows from the restricted full
Choi lower bound on the actual two-dimensional input subspace and the
newborn complement compression. Its cross terms vanish by the support
cut. For n=4, the actual uniform transposition channel acts on the logical
Bloch vector as `diag(0,-1,0)`, so
`a_A=(1+r_y^2)/2>=1/2`. The displayed bound
`lim Gamma_sh/t >=1+2(4p/3)^4` is correct and includes the separately
certified exact-local-optimizer interval. The conservative general
spectral-gap consequence has the stated factor `1/[2(n-1)]`.

All limits take time to zero at fixed n and fixed positive p. At p=0 Bob
itself has support births; the order of the positive-noise and rare-time
limits cannot be exchanged.

## Incoming independent checks of B

Scale branch C independently passed B22.43-B22.59: the Choi
vectorization, lower-triangular orientation, Schur-complement square
diagonal and upper-neighbor covariance recurrence. Both C and A noted an
essential common-filtration qualification: initializing with
`supp(tau+alpha tensor alpha)` makes a strict soft mixture faithful on the
initial support, but individual leading blocks need not be faithful. The
proof file now states this explicitly. D was asked to audit the birth
filtration, logarithmic tail error, and the local-root cat effect theorem;
its final independent review passed all of those claims. D additionally
passed B22.82-B22.91: the efficient-measurement entropy reduction has a
single binary mixing-defect term, the common comparison need not factor
into two local pinchings, the Pinsker endpoint constant `2 sqrt(ln2)/m`
is correct, and the explicit `O(log n/n^2)` dyadic representation error
has the stated coefficients. These checks do not provide an upper bound
for the unknown signed comparison series.


# D22 independent cross-audit

This audit checks proofs and scopes, not global capacity closure. Logarithms
are base 2.

## B22.5-6 birth-word filtration: PASS

I independently checked the current `kernel/PROOFS.md`, not only a summary.

1. **Orbit support.** On one complete singlet `A_n`, the physical permutation
   representation is the irreducible Specht module `(n/2,n/2)`. On two input
   blocks, it is irreducible for the product group. Thus its uniform group
   twirl maps any input state to the canonical center. Actual output and
   complete-bath covariance intertwine the same statement on outputs.
   The support of a positive sum is the span of its summand supports, so the
   orbit of the original support spans the whole canonical output support.
   All within-block permutations have transposition word length at most
   `n-1`; the product group has diameter at most `2n-2`. Consequently there
   are at most `n` or `2n-1` nonzero increments. This count does not reduce
   each increment's dimension.

2. **Faithful leading coefficient.** The projection `P_j` kills every orbit
   word shorter than `j`. Projected supports of words of length exactly `j`
   span `P_j` by the definition `S_j span = S_(j-1) + new words`. Every
   coefficient in the Poisson expansion is positive. Therefore the matrix
   `A_(X,j)` in B22.33 is faithful on every nonzero increment. Factoring
   `t^j` gives an analytic normalized faithful block near zero time. This
   proves fixed-dimensional analyticity, not a uniform radius or inverse
   eigenvalue bound in `n`.

3. **Entropy gain has the useful sign.** For the projectors onto increments,
   define `rho_j=P_j rho P_j/q_j` and pinch `rho` to `rhohat`. Purify `rho`
   by a full auxiliary reference `R`. Each normalized conditional `R X`
   state is pure, hence `S(R|j)=S(rho_j)` and the mean `R` is unchanged.
   Thus

   \[
S(\rho)-\sum_jq_jS(\rho_j)=I(J:R)\in[0,H(q)].
\]

   Also `D(rho||rhohat)=S(rhohat)-S(rho)`, giving precisely
   `H(q)-C=I(J:R)`. The auxiliary reference does not have to coincide with
   the original input purifier after shuffle.

4. **Score signs.** Bob is faithful for actual positive depolarizing noise,
   so no Bob support birth is needed. Define the above information gains
   `J_A,J_E>=0`. Then

   \[
\widehat t-t=J_A+2J_E\in[0,3\log r].
\]

   For local and joint states let their corrections be `d_L,d_J`. Direct
   subtraction gives `W-hatW=d_J-2d_L`, so

   \[
-6\log n\le W-\widehat W\le3\log(2n-1).
\]

   The two sides are not to be added when taking an absolute value. Since
   `2n-1<=n^2`, the convenient absolute bound is `6logn` for `n>=2`.

5. **Dyadic constants.** Write `m_j=2^j n`. Direct geometric sums yield

   \[
\sum_j\frac{6\log m_j}{2m_j}=\frac{6\log n+6}{n},\quad
   \sum_j\frac{3\log(2m_j-1)}{2m_j}\le\frac{3\log n+6}{n}.
\]

   Adding the inherited `8/n` actual-shuffle boundary proves B22.42 with
   lower error `-(6logn+14)/n` and upper error `(3logn+14)/n`.
   Absolute convergence follows from
   `|hatW_m|<=G_m+8+6logm` and the inherited gain summability. No new
   unknown tail estimate has been assumed in that convergence argument.

6. **Scope checks.** The A and E projectors are different, state-dependent
   descriptions. Their simultaneous use is exact entropy bookkeeping; it
   does not assert that both pinches are outputs of one lawful input map.
   Different optimizers may have different filtrations. Their within-shell
   quantum information, compatibility with external local optima and all
   effective tail control remain open. The manuscript states these limits.

## D22.3 cross-audit by B

The kernel agent independently checked the proper-marginal cross-entropy
cancellation, RLD contraction, `m>=8` onset, subset-Mobius sign and absolute
sum, and padding regret. Its audit passed. The indexing ambiguity of the
module swap has been corrected to `S_(4i-3,4i-2)`, `i=1,...,m`.

## D22.6 cross-audit by B

The kernel agent independently checked the compression identity
`a_E=Tr Q_E Kc(C_A)`, including vanishing cross terms; the restricted
two-dimensional Choi lower bound; the complete-bath lower bound
`a_E>=c_n a_A`; the factor `1/2` in the conservative MLSI-to-Poincare
conversion; and the central-layer conditional-MI identity. All passed.
Its separate actual K4 numerical construction agrees with the exact
uniform-swap Bloch map `diag(0,-1,0)`. These checks do not turn fixed-block
small-time asymptotics into a blocklength-uniform remainder bound.

## Proposed pure-state trap: inherited result

The proof is valid but already present, in stronger spectral-neighborhood
form, in Round18 and earlier Round13. It must not be counted as a new result
of Round22. The scope does not certify an exact optimizer or a capacity
bound from local stationarity.

## B22.10 actual cat first-birth effect: PASS

Independently read B22.60-B22.75 in the final kernel draft.

- The two codewords are products of physical four-spin singlets. A physical
  swap on just one pair exchanges the plus/minus cats up to a global sign.
  The pair-singlet effect after actual depolarization is exactly
  `eta^2 P_s+(1-eta^2)I/4`. On logical `0,1` it has diagonal values
  `a=(1+3eta^2)/4`, `b=(1-eta^2)/4`. Its off-diagonal matrix element is
  zero. Thus the product Bob measurement has precisely the asserted two
  Bernoulli-product laws, and all `u,v` off-diagonal terms vanish.
- The inverse-output expression uses the correct order
  `Tr X beta^-1 X^dagger`. The positive `2x2` block factorization in
  B22.66 proves its monotonicity under measurement for non-Hermitian `X`
  as well. Therefore `c_E` is bounded **above** by the harmonic overlap.
  The scalar inequality `2xy/(x+y)<=sqrt(xy)` yields the stated fidelity
  power. For Bernoulli distributions the total variation is `eta^2`, so
  `zeta<=sqrt(1-eta^4)<=sqrt65/9` on the full physical interval.
- `psi_-` is orthogonal to the root support and obtained by one generator,
  so it is a true input first-birth vector. The actual environment output
  of that vector is in the first orbit support. Kernel compression is
  consequently compression onto `P_1^E`. The diagonal-block identity gives
  the Rayleigh quotient of the actual `R_1` without an artificial
  normalized channel substitution.
- With a mixed optimizing core, the padded test is a density operator in
  `P_1^A`. Its expected effect is `c_E`, which suffices to infer
  `lambda_min(R_1)<=c_E`; a pure core is unnecessary. The global score
  deficit is at most `64k` by the inherited constant-cost reduction.
  Choosing `k=ceil((ln N)^2)` gives a superpolynomially small effect with
  polylogarithmic deficit whenever the padding fits.
- The optional exponential-rank statement is justified independently:
  `H4(p)<3/64` for `p<=1/256`, hence `t(omega4)>5/8` using real unitality
  and the full-bath entropy upper bound. Product module inputs give the
  stated lower score, and `a<=S(alpha)<=log rank(alpha)` forces every
  exact core optimizer to have the claimed rank.

This is an obstruction to a uniform conditioning claim for normalized
birth blocks. A tiny actual effect is **not** an obstruction to a properly
probability-weighted entropy budget, and the draft preserves that scope.

## B22.13 common-compensator continuity and refined endpoint: PASS

Independently read B22.82-B22.91.

For an efficient projective instrument the binary mixing defect of
`F_P=S(rho)-sum_j q_j S(rho_j)` is exactly
`kappa=chi_input-I(L:Z|J)`. Data processing through the **same** instrument
gives `kappa>=I(L:J)>=0`; positivity gives `kappa<=chi_input<=h2(p)`.
The Jordan common-state construction and range `[0,logr]` therefore yield
`|F_P(rho)-F_P(sigma)|<=delta logr+g0(delta)` with one `g0`, as claimed.
No output-dimension entropy continuity cost is hidden in this step.

The common filtration starts from `supp(tau+alpha tensor alpha)` and is
used for **both** joint-domain states. Its compensator on the product input
need not split into two independent local pinches, but the definition of
`hatW` does not require that split. The correct difference is
`W-hatW=d(tau_t)-d(sigma_t)`, bounded by `3 f_r(delta_t)`.

The inherited entropy decay plus Pinsker gives
`delta_t<=2sqrt(ln2 logd_m exp[-t/(m-1)])`. At
`t'=3(m-1)lnm`, this is `x/m`, `x=2sqrt(ln2)`, while the original score
endpoint error is at most `8/m^2`. Both finite-scale constants in B22.90
are correct. Explicit dyadic summation yields

\[
\frac{32}{7n^3}+\frac{2x}{n^2}(2\log_2n+C+2/3),
\qquad C=1+\log_2(2e/x),
\]

exactly as stated. This is a vanishing error for a representation of the
unknown tail, not an upper bound on that tail. The draft keeps the remaining
signed sum and states this limitation correctly.


# Primary sources and the exact scope imported in Round22

Access checked on 2026-10-22. This is a compact index; the branch research
notes record the passages read and hypothesis audits. A bibliographic
connection does not claim a new theorem, and analogy does not replace a
physical estimate for the actual capacity optimizer.

## Kinetic histories and grouped expansions

1. Yu Deng, Zaher Hani and Xiao Ma, **Long time derivation of the Boltzmann
equation from hard sphere dynamics**, arXiv:2408.07818v3 (18 July 2025),
https://arxiv.org/pdf/2408.07818v3 . Read the history/cumulant architecture,
partial time expansion, cutting, and the simplified model in Section 11;
earlier notes identify Propositions 3.25, 5.16, 8.14 and 9.7. The idea used
here is to retain identified boundary variables and gain before summation.
Diluteness, the controlled initial hierarchy and kinetic estimates are not
available assumptions for arbitrary quantum optimizing states. Its
fixed-macroscopic-endpoint constants do not establish uniformity in our
growing auxiliary time.

2. Yu Deng and Zaher Hani, **Long time justification of wave turbulence
theory**, arXiv:2311.10082v2 (7 April 2024),
https://arxiv.org/pdf/2311.10082v2 . Read the partial expansion and twist
regrouping (including Definition 7.14, Remark 7.16 and Proposition 9.5).
Used as guidance to preserve signed cancellations rather than sum every
diagram's absolute value. No wave-kinetic bound is transplanted as an
information inequality.

## Entropic decay, recovery and continuity

3. Li Gao and Cambyse Rouze, **Complete entropic inequalities for quantum
Markov chains**, arXiv:2102.04146v3 (14 June 2021),
https://arxiv.org/pdf/2102.04146v3 . Sections 6.2 and 7, especially
Proposition 7.3/Example 7.4, give the transposition complete-MLSI interface.
With our total-event rate one, the entropy decay is at least
`exp[-t/(n-1)]`. This is a bound on each divergence, not on the signed
receiver/environment/input comparison.

4. Kohtaro Kato and Tomotaka Kuwahara, **Clustering of Conditional Mutual
Information via Quantum Belief-Propagation Channels**,
arXiv:2504.02235v2 (19 September 2025),
https://arxiv.org/pdf/2504.02235v2 . Read the BP-channel hypotheses,
recovery/localization arguments and Section VII. Gibbs/local-update
assumptions are not established for our optimizer. The general
nonabsolute CMI-expansion assertion is **Conjecture 3**, not a universal
proved obstruction. The current title replaces the earlier indexed
dissipative-dynamics wording.

5. Omar Fawzi and Renato Renner, **Quantum conditional mutual information
and approximate Markov chains**, arXiv:1410.0664v3 (21 January 2015),
https://arxiv.org/pdf/1410.0664v3 . Main recovery existence bound and the
separate Tightness argument, Eqs. (7)-(10). Existence of a good recovery
from small CMI is distinguished from upper-bounding CMI using a specified
accurate recovery. The latter uses DPI and conditional entropy continuity.

6. Marius Junge, Renato Renner, David Sutter, Mark M. Wilde and Andreas
Winter, **Universal recovery maps and approximate sufficiency of quantum
relative entropy**, arXiv:1509.07127v3,
https://arxiv.org/pdf/1509.07127v3 . Read Theorem 2.1 and its SSA
application. Its robust recovery is a rotated-Petz mixture; it does not
assert the same robust lower-fidelity estimate for every ordinary Petz map.
Our ordinary-Petz construction is only an explicit upper-error witness.

7. Andreas Winter, **Tight uniform continuity bounds for quantum entropies:
conditional entropy, relative entropy distance and energy constraints**,
arXiv:1507.07775v6 (12 January 2016),
https://arxiv.org/pdf/1507.07775v6 . Lemma 2 and the Jordan mixing proof
motivate our binary-root modulus. The conditioning quantum dimension is
absent, but constructing a small actual trace error remains necessary.

8. Ivan Bardet, Angela Capel and Cambyse Rouze, **Approximate tensorization
of the relative entropy for noncommuting conditional expectations**,
arXiv:2001.07981v3, https://arxiv.org/pdf/2001.07981v3 . Read the
sigma-preserving conditional-expectation assumptions and overlap constants.
No uniform overlap constant is supplied merely by the physical covariance
or by a small literal support graph.

## Support-sensitive entropy and positive-operator boundaries

9. Zhen Wu, Zhihao Ma and James Fullwood, **On small perturbations of
coherent information**, arXiv:2507.16920v2 (28 December 2025),
https://arxiv.org/pdf/2507.16920v2 . Read the support/derivative criteria.
Support-sensitive perturbation was already a previous-round input; it is
not newly discovered here. R22 reconstructs the needed entropy expansion
and applies it to the additional negative input entropy of our score.

10. Duncan MacIntyre and Gordon W. Semenoff, **Entropy from scattering in
weakly interacting systems**, arXiv:2506.19127v3 (4 September 2025),
https://arxiv.org/pdf/2506.19127v3 . Read the perturbative support caveats.
Zero eigenvalues explain nonanalytic entropy production in a different
physical setting. Our rare-event probability `q` is not its coupling
parameter; all quantitative formulas used here are proved directly.

11. William N. Anderson Jr., **Shorted Operators** (1971),
https://doi.org/10.1137/0120053 ; William N. Anderson Jr. and George E.
Trapp, **Shorted Operators. II** (1975),
https://doi.org/10.1137/0128007 . The primary abstracts establish the
positive-operator/electrical-network connection. We do not claim a
full-paper reading or import an entropy theorem. The finite-dimensional
inverse and Schur-complement identities needed in R22 are independently
derived in full.

## Physical permutation histories and coefficient cautions

12. Nathanael Berestycki and Rick Durrett, **A phase transition in the random
transposition random walk**, arXiv:math/0403259v2,
https://arxiv.org/pdf/math/0403259v2 ; Oded Schramm, **Compositions of
random transpositions**, arXiv:math/0404356v3,
https://arxiv.org/pdf/math/0404356v3 . Read the Poisson support graph and
its distinction from endpoint permutation cycles. Our distinct-unordered-
pair normalization and explicit component/separator estimates are
recomputed directly; graph smallness is not quantum information smallness.

13. Ian George, Christoph Hirche, Theshani Nuradha and Mark M. Wilde,
**Quantum Doeblin Coefficients: Interpretations and Applications**,
arXiv:2503.22823v3, https://arxiv.org/pdf/2503.22823v3 ;
Christoph Hirche, **Quantum Doeblin coefficients: A simple upper bound
on contraction coefficients**, arXiv:2405.00105v2,
https://arxiv.org/pdf/2405.00105v2 . Full primary texts were checked to
distinguish CP-positive replacement coefficients from quasistate versions,
and classical-auxiliary statements from fully quantum complete ones.
They do not close the actual signed optimizing comparison. These are
further audited leads, not the basis of a new universal SDPI claim.

## Imported interfaces versus this round's claims

The operational reduction, constant-cost physical length reduction,
explicit fusion tail, and all-time shuffle-score comparison are inherited.
The archive contains selected earlier proof chapters and the exact
finite-channel construction used by the current verifiers. It does not
claim a fresh audit of the entire prior conversation. Every Round22
conditional closure still requires a new physical signed-entropy/regret
estimate. No citation in this index establishes that missing hypothesis.
