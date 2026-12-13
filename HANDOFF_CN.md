# 单向 noisy-EPR 蒸馏与退极化信道容量

**总报告与独立接续说明 · 2026-12-13**　[GitHub 项目](https://github.com/lxs330t/Depolarizing-Capacity) · [逐篇索引](INDEX_CN.md) · [原稿直达](CATALOG_CN.md) · [来源与复算](VERIFY_CN.md)

**目标**　对每个总 Pauli 错误率 $0\le p\le 1/4$，确定任意单向编码可达的最优渐近比率 $\mathsf R_\to(p)$。项目也追求一个稍弱但可检验的目标，即给定 $p$ 和误差预算，能证明收敛并实际输出任意窄的上下界。端点、正性、临界渐近和逐点精确值是四个不同的问题。

> **结论的可信范围**　下文“项目证明”指仓库有相应解析推导，仍待独立同行复核。标准结果、外部报告、有限检验和猜想分开记录。全区间函数尚未解出。以下正文给出贯穿全项目的推导，各节链接指向逐行证明、常数与计算。历史文件保持原貌，其中“最新”“已证”“下一步”等措辞只描述当时的研究状态。

## 1　从物理任务到正则化的量

取 $\Phi_2=|\Phi^+\rangle\langle\Phi^+|$，$|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$。每一对独立受噪声

$$
\mathcal N_p(\rho)=(1-p)\rho+\frac p3\sum_{P=X,Y,Z}P\rho P,\qquad
\omega_p=(\operatorname{id}\otimes\mathcal N_p)(\Phi_2).
$$

$\omega_p$ 的 Bell 本征值为 $(1-p,p/3,p/3,p/3)$。Alice 和 Bob 各持一半。只允许 Alice 向 Bob 传经典信息，双方允许任意局域量子操作和本地辅助系统。协议的所有分支都要计入输出误差。以 ebit/输入对计，

$$
\mathsf R_\to(p)=
\sup_{\{\Lambda_N^\to,m_N\}}\left\{
 \liminf_{N\to\infty}\frac{m_N}{N}\ \middle|\
 \frac12\left\|\Lambda_N^\to(\omega_p^{\otimes N})-\Phi_2^{\otimes m_N}\right\|_1\to0
\right\}.
$$

这是整体输出的迹距离条件。单个成功分支的保真度、逐对保真度、有限长度能否改善一个 Bell 对都不能替代它。每次信道可以产生一对 $\omega_p$，每对 $\omega_p$ 又能通过标准传态和正向消息模拟一次信道，因为 Bell 标签恰好给出 Pauli 误差。正向经典通信不提高量子容量。由量子编码定理，记 $R=\mathsf R_\to$，

$$
R(p)=D_\to(\omega_p)=Q(\mathcal N_p)
=\sup_{n\ge1}\frac{1}{n}\max_{\rho\in\mathcal S((\mathbb C^2)^{\otimes n})}
 I_c(\rho,\mathcal N_p^{\otimes n}).
$$

此处允许任意全局本征基、任意谱及秩。取 bit 为速率单位，$I_c=(S(B)-S(E))/\ln 2$，本报告无下标的 $S,D$ 均以 nat 计，$h_2$ 以 bit 计。早期 singlet 原文的熵通常全以 bit 计。参见[原模型与编号](01-origins/Tight_mn_Codex/notes/01_model.md)、[标准文献与近期来源](04-double-bkt/09_Research_CN.md)。

### 1.1　统一参数与两个相反的单调性

$$
q=p/3,\quad w=1-p,\quad \eta=1-4q,\quad
\nu=2\sqrt{wq}+2q,\quad H(p)=1-h_2(p)-p\log_2 3.
$$

$\eta$ 是 Bloch 收缩，完全替换为 $I/2$ 的概率是 $4p/3$。$\nu$ 是单个非零 Pauli 平移前后错误分布的 Bhattacharyya 系数。$\pi_n=I/2^n$。取等距 $V|\psi\rangle=\sum_e\sqrt{w_e}P_e|\psi\rangle|e\rangle$，其中 $e$ 遍历 $n$ 位 Pauli 标签，$w_e$ 是独立的四元概率，$P_e$ 取 Hermitian 相位。令 $B=\mathcal N_p^{\otimes n}(\rho)$，$E=(\mathcal N_p^c)^{\otimes n}(\rho)$，

$$
E_{ef}=\sqrt{w_e w_f}\operatorname{Tr}(P_fP_e\rho),\qquad
\operatorname{diag}E=W_n=\operatorname{diag}(w,q,q,q)^{\otimes n}.
$$

全混输入的两端输出为 $\pi_n,W_n$。环境对角固定，故 $D_E=D(E\Vert W_n)=S(W_n)-S(E)$，$D_B=D(B\Vert\pi_n)=n\ln2-S(B)$。相减给出最常用的等式

$$
\boxed{(I_c-nH)\ln 2=D_E-D_B},\qquad
\Delta(p):=R(p)-H(p)=\sup_{n,\rho}\frac{D_E-D_B}{n\ln2}. \tag{A}
$$

全混态给零超额，纯态给零相干信息，故 $R\ge\max(0,H)$。编码令环境错误标签之间产生相干，可以降低环境熵，同时往往也降低 Bob 的熵。两者之差决定收益。只有 $D_E>D_B$ 才超过 hashing。

若 $p_2>p_1$，可在 Bob 输出后串联收缩 $\eta_2/\eta_1$。新环境保留旧环境的边缘，对全混参考态亦然，非最小等距只改变支撑嵌入。数据处理给 $D_B(p_2)\le D_B(p_1)$ 和 $D_E(p_2)\ge D_E(p_1)$。因此**同一输入的超额及其上确界 $\Delta$ 不减，容量 $R$ 不增**。对 $u<v$ 有

$$
0\le R(u)-R(v)\le H(u)-H(v),\qquad
0\le\Delta(v)-\Delta(u)\le H(u)-H(v).
$$

这也直接证明连续性。定义

$$
p_{\rm on}=\max\{p:\Delta(p)=0\},\qquad
p_0=\min\{p:R(p)=0\}
$$

时把集合限制在 $[0,1/4]$。故等号集恰为 $[0,p_{\rm on}]$，正容量集恰为 $[0,p_0)$。端点 $p_0$ 未必等于反可降解边界 $p_{\rm AD}$。一次有限块严格反例会移动整个阈值。一处数值极小或一列小块均失败，给不出阈值。

### 1.2　经典容量差的精确含义

这里 $C$ 是不预共享纠缠的经典容量，允许块编码和联合接收。记 $b=2p/3$ 和 $H_4=h_2(p)+p\log_2 3$。有

$$
 C(\mathcal N_p)=1-h_2(b),\qquad
 C(\mathcal N_p^c)=H_4-h_2(b),\qquad C_B-C_E=H.
$$

理由是任意纯输入的两端约化谱除零外相同。对任意块长，最小输出熵可取纯态，故两信道的最小输出熵相同。由 [King 的退极化信道最小输出熵可加性](https://arxiv.org/abs/quant-ph/0204172)，此值为 $nh_2(b)$ bit。两端的平均输出熵上界由维数与环境固定对角分别为 $n$ 和 $nH_4$ bit。取最小熵纯态的均匀 Pauli 轨道，协变性保持每个分量的两端熵，平均输入为全混，两个 Holevo 上界均达到。逐块除以 $n$ 即得。因而 $Q=C_B-C_E$ 与 $Q=H$ 完全等价。$C_E$ 比较不同消息的最优经典传输，不能直接判定某个量子码的相位是否泄露。

## 2　全区间结论与各个端点

| 范围 | 对任意物理编码的结论 | 尚未确定 |
|---|---|---|
| $0\le p\le p_L$ | 项目证明 $R=H=C_B-C_E$，每个有限块的相干信息唯一最大输入为全混态 | 低噪声证明需独立复核，充分端点能否提高 |
| $p_L<p\le p_\times$ | $R\ge H>0$，若干输入族已排除严格超额 | 对所有输入能否取等，包括 $p=0.10,p_\times$ |
| $p_\times<p<p_h$ | 项目证明 $R>H>0$，有真实码定量下界 | 最佳增益与最优编码 |
| $p=p_h$ | $R>0=H$，同一严格超额见证即可 | 具体速率 |
| $p_h<p<1/4$ | $H<0$，紧邻 $p_h$ 的正容量区由连续性保证，外部构造继续向右推进。接近 $1/4$ 有一般指数上界 | 正容量实际终点、右端匹配下界与中间速率 |
| $p=1/4$ | 标准反可降解性给 $R=0$ | 无 |

$p_L=0.0315832758935584\ldots$ 来自第 3 节的充分不等式。$p_\times=0.1838417503149804\ldots$ 来自 $\nu=\eta^2$。代入 $q=(1-\eta)/4$，移项得 $\sqrt{(1+3\eta)(1-\eta)}=2\eta^2+\eta-1$，在所需区间右边非负，平方化简为 $\eta^3+\eta^2=1$。$p_h=0.1892896249\ldots$ 解 $H=0$，由 $H'=\log_2[p/(3(1-p))]<0$ 得唯一性。$p_{\rm AD}=1/4$ 即 $\eta=2/3$。该点有对称的 $1\to2$ 通用克隆等距，其两个克隆边缘恰是此收缩。环境可产生 Bob 的副本，故数据处理给 $I_c\le0$，纯输入取等。这个论证只钉住零容量一侧。

目前 $p_L\le p_{\rm on}\le p_\times$，$p_h<p_0\le1/4$。采用[文献表](04-double-bkt/09_Research_CN.md)列出的 45 位有限证书可写 $p_0>0.194868$。项目还记录约 $0.2029$ 的数值研究和 $0.2072$ 的外部报告。后者的极小正数指极限信道相干信息，未在本次整理中独立重跑。详见第 8 节。

## 3　精确低噪声段的证明

[完整中文证明](02-hashing/main/Hashing_Exact_CN.md) · [英文 LaTeX](02-hashing/main/Hashing_Unital_Qubits.tex) · [私密通信与文献](02-hashing/lit/literature_CN.md)

设 $a=1-2q,\ b=2q,\ C=a^{2/3}+b^{2/3}$。在 $[0,1/4]$ 上，$\nu$ 与 $C$ 都递增。定义唯一根

$$
(1+3\nu) C^3=2,\qquad 0.0315832758935583<p_L<0.0315832758935585.
$$

对于所有 $0\le p\le p_L$、正整数 $n$ 和任意输入，项目证明

$$
\boxed{D_E\le \tfrac12 D_B,\qquad I_c\le nH(p)-D_B/(2\ln2).} \tag{B}
$$

由于 $\eta>0$，所有 Pauli 乘子非零，$B=\pi_n$ 必有 $\rho=\pi_n$。全混输入取等，正则化得 $R(p)=H(p)$。$p=0$ 时直接用恒等信道。证明的关键是控制同一输入的两端熵，而环境的二阶散度先在一个未归一化的截断输入上估计。

### 3.1　逐坐标调和平均

令 $T_t$ 是均匀二元立方体的噪声算子，翻转概率 $(1-t)/2$。$r=\sqrt{3\nu}$，$J_\eta h=1/T_\eta(1/h)$。若 $(1+r^2)C^3\le2$，则对任意正函数 $f$ 都有正 $h$ 满足 $T_rf\le J_\eta h$ 且 $\|h\|_2\le\|f\|_2$，范数取均匀平均。

一位时写 $f_\pm=1\pm s,\ z=rs$，经交换令 $0\le s<1$。分界 $z_0=\eta\tanh(\operatorname{atanh}(\eta)/3)$。若 $z\ge z_0$，取 $h=(1+z)C(a^{1/3},b^{1/3})$，两点约束分别取等和满足，且 $\|h\|_2^2=C^3(1+rs)^2/2\le1+s^2$。若 $z\le z_0$，取 $h_\pm=(1-z^2)/(1\mp z/\eta)$。两点都取等，置 $x=z^2/\eta^2$，则 $(\|h\|_2^2-1)/x$ 的导数为

$$
(1-\eta^2)\frac{5-\eta^2-(3\eta^2+1)x}{(1-x)^3}\ge0.
$$

只须检验交点，那里两个解一致。多位时，调和平均是非负线性函数族的下确界，因为 $(\sum_i w_i/x_i)^{-1}=\inf_{\sum_iw_i u_i=1}\sum_i w_i u_i^2x_i$。故 $T_jJ_i\le J_iT_j$ 对不同坐标成立。逐切片迭代即得结论。Hölder 作用于第一个约束再取 $s=r$，说明一位引理本身已经用尽这个判据。

### 3.2　非对易振幅与典型谱投影

在 $m$ 位上写 $d=2^m,\ \tau=\operatorname{Tr}/d$，取同尺寸任意矩阵 $L_e$，令

$$
A=\sum_e\sqrt{w_e}P_eL_e,\quad Z=AA^\dagger,\quad V_0=\sum_e L_eL_e^\dagger.
$$

任一 Pauli 乘积基下，$P_e$ 只平移行指标并给相位。对第 $x$ 行用权 $h(x\oplus b_e)$ 的 Cauchy 不等式，第一因子是 $T_\eta(1/h)(x)$，第二因子是 $\sum_e h(x\oplus b_e)\|L_e(x\oplus b_e,:)\|^2$。乘 $T_rf(x)$ 并平均，第一因子被抵消，第二因子换元。记 $Z,V_0$ 对角为 $z,v$，便得 $\langle T_rz,f\rangle\le\langle v,h\rangle$。取对偶后对每位独立均匀选三条 Pauli 轴。重量 $j$ 的字以 $3^{-j}$ 概率留在对角，故

$$
\sum_P\nu^{|P|}|\tau(PZ)|^2
\le \sum_P3^{-|P|}|\tau(PV_0)|^2
\le(\tau V_0^{4/3})^{3/2}.
$$

最后用量子比特超收缩。把环境矩阵按标签差 $e-f$ 分组，左边恰为 $\operatorname{Tr}(W_m^{-1/4}\Phi_m(Z/d)W_m^{-1/4})^2$，$\Phi_m=(\mathcal N_p^c)^{\otimes m}$。矩阵之间没有对易假设。

固定原来的 $n,\rho$，仅把这个块复制 $l$ 份。令 $m=nl,\ X=d\rho^{\otimes l},\ Y=dB^{\otimes l}$，$s_l=\exp[l(D_B+\delta)]$，$\Pi=\mathbf 1_{\{Y\le s_l I\}}$。按 $B$ 谱概率的大数律，$\alpha_l=\tau Y(I-\Pi)\to0$。关键是选

$$
L_e=\sqrt{w_e}\Pi P_e\sqrt X,\qquad
V_0=\Pi Y\Pi,\quad A=M\sqrt X,\quad M=\mathcal N_p^{\otimes m}(\Pi).
$$

于是 $\tau V_0\le1,\ V_0\le s_lI$，二阶量至多 $s_l^{1/2}$。$0\le M\le I$ 和自伴性给 $\tau X(I-M)^2\le\alpha_l$。因而 $u_l=\tau Z\to1$，$Z/(du_l)$ 与原复制输入的迹距离趋零。其环境输出 $E'$ 满足

$$
D(E'\Vert W_m)\le D_2^*(E'\Vert W_m)
\le\tfrac l2(D_B+\delta)-2\ln u_l.
$$

$E'$ 和 $E^{\otimes l}$ 的对角相同，替换相对熵只须付熵差，以维数 $4^{nl}$ 的熵连续性估计是 $o(l)$。先除以 $l$ 取极限，再令 $\delta\downarrow0$，得到 (B)。仅用 $\tau V_0^2\le s_l$ 而不用超收缩已足以得容量等号。加强式取 $c=3\nu C^3/(2-C^3)$，再做一次超收缩与插值得 $D_E\le cD_B/(1+c)$，系数在 $p\downarrow0$ 时等价于 $2\sqrt{3p}$。详见原稿式 (5)–(8a)。

### 3.3　由此产生的三个结论

1. $0<p\le p_L$ 上有收敛表达式

$$
R=1-p\log_2(3e/p)+(\log_2 e)\sum_{j=2}^{\infty}\frac{p^j}{j(j-1)} .
$$

截到 $j=m$ 后余项介于 $(\log_2e)p^{m+1}/[m(m+1)]$ 与该数除以 $1-p$ 之间。$p\ln p$ 仍导致原点非解析。先前“小于任何幂次”的误差已被项目等号在此段消去。

2. 只要 $Q=H$，无辅助私密经典容量满足 $P_{\rm priv}(\mathcal N_p)=H+Q(\mathcal N_p^c)$。系综私密信息等于平均输入相干信息减分量相干信息的均值。前项至多 $nH$，后项的负值至多互补信道单块最优值。对使互补量最大的态取均匀 Pauli 轨道，两侧同时取等。故 $0<p\le p_L$ 有严格 $P_{\rm priv}>Q$。单次私密增益的 $p\ln(P^{(1)}-Q)/\ln(1/p)$ 极限为 $-1/2$，见[互补信道附录](02-hashing/lit/literature_CN.md)。正则化增益的精确渐近需另证。

3. [主稿第 7 节](02-hashing/main/Hashing_Exact_CN.md)把方法推广到归一化 Choi 态最大本征值至少为 $1-p_L$ 的单比特保幺信道。经输入输出酉化为 Pauli 形式，按三条轴分别分配比较参数，给 $Q=1-S(J)/\ln2$，并对满足条件的有限个因子可加。不能直接外推到一般非保幺或更高维信道。

另有几项容易混淆的[单次优化结果](02-hashing/prev/lit.md)。在低噪声极限，项目稿给出

$$
\begin{aligned}
Q^{(1)}(\mathcal N_p^c)&\sim
\frac{3e^{1/3}}{2^{2/3}\ln 2}
\left(\frac3{2p}\right)^{2/9}\left(\frac{2p}3\right)^{1/(2p)},\\
P^{(1)}(\mathcal N_p^c)&=\frac{16x(1-x)}{3\ln 2}p^3
\left[1+\left(\frac{26}9+\frac{4x}3\right)p+O(p^2|\ln p|)\right],
\qquad \ln x=2(x-1),\quad 0<x<1/2 .
\end{aligned}
$$

主信道单次私密信息在 $p_\star\simeq.211678130942563$ 附近从左按二次律消失。单次量不决定正则化私密容量，更不能用来定位 $p_0$。

## 4　为什么原始尾界仍然重要

[逐轮账本](01-origins/Tight_mn_Codex/notes/02_ledger.md) · [原式 (4a)](01-origins/Tight_mn_Codex/continuation/cmi_next.md) · [有符号支付](01-origins/Tight_mn_Codex/continuation/sector_payment.md) · [速率桥](01-origins/Tight_mn_Codex/continuation/rate_bridge.md)

### 4.1　完整 singlet 空间与两个尾

偶数 $n$，令 $A_n=\mathrm{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n})$，$d_n=\binom n{n/2}/(n/2+1)$，$V_n$ 为包含映射，$K_n=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}$。对任意输入 $\xi$ 及其纯化参考 $R'$，以 bit 定义 $\ell=I(R':E)/\ln2=S(\xi)/\ln2-I_c$，其中 $I$ 以 nat 算。原优化分数为 $t=2I_c-S(\xi)/\ln2=S(\xi)/\ln2-2\ell$。$a_n,b_n$ 分别是 $K_n,K_n^{\otimes2}$ 上的最大 $t$。由乘积可行性和 $A_n^{\otimes2}\subseteq A_{2n}$，

$$
G_n=b_n-2a_n\ge0,\quad\lambda_n=a_{2n}-b_n\ge0,\qquad
R=\frac{a_n}n+T_G(n)+T_\lambda(n),\quad
T_f(n)=\sum_{j\ge0}\frac{f(2^jn)}{2^{j+1}n}. \tag{C}
$$

有限式只用 $a_{2n}-2a_n=G_n+\lambda_n$ 望远镜求和。无限式另需 [R03、R46 与同长度转移证明](01-origins/Tight_mn_Codex/notes/01_model.md)。完整 singlet 的维数估计本身不够。具体地，物理全域最大 $t$ 与 $a_n$ 的差至多

$$
E_n=\min\{n,\ 14\min(n/2,\lceil\sqrt{2n\ln(n+1)}\rceil)+6+12\log_2(n+1)\}.
$$

两块的差至多 $2E_n$，故 $\lambda_n\le 2E_n$，$T_\lambda=O(\sqrt{\ln n/n})$。调和平坦化另付 $\log_2\sum_{i\le d_n^2}1/i$，其尾也可显式求和。核心是 $T_G$ 的有效控制。单纯知道每个固定 $p$ 的尾趋零，不能提供目标精度需要的 $n$。

### 4.2　保留真实分支的式 (4a)

在同一 $kt$ 位输入上，以 $k$ 位为块，令 $c_k^{\mathscr D}$ 为指定单块域的最大相干信息，$\mathscr D$ 取物理全域或完整 singlet。这里 $t$ 表示块数。总相关 $\mathrm{TC}$ 按 bit 计。展开熵有

$$
\mathcal A_{\mathscr D}=I_c(\rho)-tc_k^{\mathscr D}
=\mathrm{TC}_E-\mathrm{TC}_B
-\sum_j(c_k^{\mathscr D}-I_c(\rho_j)).
$$

对各块作合法局部读出，令 $L_V$ 为 $V=B,E$ 的总相关损失，$\delta_{V,i}$ 为当前块与块外记录的相关损失，$H_i$ 为原单块最优值减去条件竞争输入的平均得分。按[原量词与符号](01-origins/Tight_mn_Codex/continuation/sector_payment.md)，足以沿逼近 $Q(K_k)$ 的一列输入和同一切割的读出证明

$$
\limsup_{t\to\infty}
\frac{L_E-L_B+\sum_i(\delta_{B,i}-\delta_{E,i}-H_i)}{kt}
\le r_{\rm s}(k),\qquad r_{\rm s}(k)\to0 .
$$

使用旧有限偏置上包络每位再加 $4/(k^2\ln2)$。局部非交换因子对数维数的加权块平均若有 $h(k)=o(k)$，已有 $r_{\rm s}(k)=[9\log_2(k+1)+h(k)]/k+2/(k+1)^3$。一般近容量序列还缺此类控制。R52 控制码内替换，典型参考环境自身的跨块相关仍需支付。保持实际概率、负项和块内竞争，不能逐枝另选切割。

在 (B) 区间内，物理单块最优值为 $kH$。原域取 $I_{A_k}/d_k$ 竞争，Bob 的散度按数据处理至多 $(k-\log_2d_k)\ln2$。由 (A) 和 (B) 得

$$
\frac{\mathcal A_{\mathscr D}}{kt}\le
\mathbf 1_{\{\mathscr D=\mathrm{s}\}}\frac{k-\log_2d_k}{k}
-\frac{D_B}{2kt\ln2},\qquad k-\log_2d_k\le2\log_2(k+1).
$$

这给原有符号余量一个趋零模量，见[主稿式 (11)](02-hashing/main/Hashing_Exact_CN.md)。不能由此断言有限 $n$ 的 $G_n$ 或 $\lambda_n$ 恒为零。举例，$p=.10$ 时 $K_4$ 和 $K_4^{\otimes2}$ 的最大相干信息恰可加，全混态唯一最优，但原分数有 $a_4=0$，$0.212530150318<G_4<0.713519055934$，双块最优平坦根全为秩二。七偏置读出后相干信息竞争余量至少 $0.02398978685576$ bit，见[有限块报告](01-origins/Tight_mn_Codex/continuation/sector_round.md)。

## 5　内点 $p=0.10$ 与全区间可算界

### 5.1　同一问题历次上界的替换关系

| 推导 | 对 $R(.10)$ 的严格上端 | 证据 |
|---|---:|---|
| 96 维可降解扩展 | 0.410917907119177 | [原试点](01-origins/Tight_mn_Codex/continuation/sector_pilot/REPORT.md) |
| 谱筛选与纯化 | 0.374559468631865 | [证明](02-hashing/history/main/proof_CN.md) · [核心尾](02-hashing/history/02_TAIL_CN.md) |
| 更换参数与失败分支估计 | 0.374554996286 | [全区间曲线附录](05-bounds/00_START_HERE_CN.md) |
| 保留迹对数余项与谱交叠对称性 | **0.372718934084078** | [全域证明](02-hashing/prev/p10.md) · [整数证书](02-hashing/prev/verify_p10.js) |

下端为 $H(.10)=1+0.9\log_2(0.9)+0.1\log_2(1/30)=\frac{17}{10}\log_2 3-\log_2 5$。因此

$$
0.372508156338603160 < H(.10)\le R(.10)<0.372718934084078 .
$$

左边严格小于来自十进制截断。至今没有 $R(.10)>H(.10)$ 的证书。局部有恒等式 $H(p)=H(.10)-\log_2(27)(p-.10)+D_{\rm bit}(\mathrm{Bern}(p)\Vert\mathrm{Bern}(.10))$，这里是以 2 为底的 KL 散度。不能据此赋予 $R$ 相同的导数。

以 $n=2^{48}$ 代入 (C)，[旧证书](01-origins/Tight_mn_Codex/continuation/cmi_next.md)给 $a_n/n>0.372508088486227$。结合最新上端，直接相减可更新为

$$
0\le T_G(n)\le T_G(n)+T_\lambda(n)<0.000210845597851,\qquad
T_\lambda(n)<2.66\times10^{-11}.
$$

这比旧的 $0.038409818632950$ 和 $0.002051380145638$ 更紧。不能从总尾的上界再减 $\lambda$ 尾的上界。单个尺度的常数依旧没有给出一般 $r(k)\to0$。

### 5.2　从实际切割到任意旁信息的代价

定义完全相干信息 $I_{\rm cc}=\sup_{\xi_{AZ}}[S(BZ)-S(EZ)]/\ln2$，$Z$ 遍历任意有限维量子系统。对 $n$ 次真实输入，依次用 $B_i$ 替换 $E_i$，取 $Z_i=B_{<i}E_{>i}$，则 $I_c$ 正好是这 $n$ 项条件熵差的和。允许对称侧信道的 $Q_{\rm ss}$ 也受同一比较约束，

$$
R\le Q_{\rm ss}\le I_{\rm cc}.
$$

任意 $\xi_{AZ}$ 上取上确界放松了不同位置必须来自同一输入的条件。令 $X=2\xi_{AZ},\ T=I\otimes\xi_Z$，在支撑上 $0\le X\le4T$。若 $r_i,\lambda_j$ 是 $T,X$ 谱，$U$ 是两本征基交叠，取概率 $\mu_{ij}=r_i|U_{ij}|^2/2$ 和比值 $y=\lambda_j/r_i$。则 $\mathbb E y=1,\ \mathbb E(y-1)^2\le3$。用行列式引理、迹对数余项和 Bob 相对熵积分，化为加权标量不等式。具体核含

$$
\varphi(y)=\frac{y\ln y-y+1}{(y-1)^2},\qquad
J(y)=\int_0^1\frac{(1-s)\ln(1+26s)}{s[1+(y-1)s]}\,ds .
$$

在 $.10$，按[附录第 2 至 4 节](02-hashing/prev/p10.md)保留本征向量对称性项及 $y\ge2601$ 时至少 $0.029/y$ 的可减项。整数区间验证剩余核上端 $487/10^7$，乘二阶矩界 3，得超额不超过 $0.0001461/\ln2<0.000210777745474$ bit。若一项为正，则必须有 $y>1500$ 的交叠，旁信息边缘谱条件数至多 375 足以排除。旧式中 $31$ 是更粗的安全分界，不能作为真实物理阈值。核心困难在于小质量的大谱比是否能在整条真实切割中支付其余负项。

### 5.3　保留全区间的上界，避免把拟合当数据

[曲线附录及有理节点](05-bounds/00_START_HERE_CN.md)给 $0\le p\le1/8$ 时 $\Delta\le (10p)^{11}/480$，$1/8\le p\le1/4$ 时 $R\le(14/25)(1-4p)$。前者在小参数用指数估计，中间在各有理节点控制标量核，用 $I_{\rm cc}-H$ 单调性覆盖间隔。后者用 $Q_{\rm ss}$ 的凸性在 $1/8$ 和反可降解点之间取弦。这里不假设 $Q$ 凸。把 $\Delta$ 单调性和最新证书也并入，得到可直接复用的一组外界

$$
\begin{aligned}
L(p)&=\max\{0,H(p)\},\\
U(p)&=\begin{cases}
H(p),&0\le p\le p_L,\\
H(p)+\min\{(10p)^{11}/480,\ 0.000210777745474\},&p_L<p\le .10,\\
H(p)+(10p)^{11}/480,&.10<p<1/8,\\
(14/25)(1-4p),&1/8\le p\le1/4.
\end{cases}
\end{aligned}
$$

还可用 $\inf_{u\le p}U(u)$ 收紧，右端再取第 7 节显式上界的最小值。下端可用第 6 节的任一真实块提高。取 $(U+L)/2$ 仅是最坏绝对误差至多 $(U-L)/2$ 的估计。十一阶幂是包络选择。它没有描述真实超额的首项。历史上还有[三阶对数和指数界](02-hashing/history/00_START_HERE_CN.md)，对 $0<p\le .10$ 给出 $0.01000344(10p)^3[(1-\ln(4p/3))/(1-\ln(2/15))]^2$ 的超额上界。

低噪声辅助量有另一条研究线。令 $\ell=\ln(w/q)$，$v=(1,1,1+3\eta)/(3(1+\eta))$，$H_{\rm nat}$ 是 Shannon 熵。项目的[谱局部化主稿](02-hashing/prev/main.md)推导

$$
I_{\rm cc}-H\sim Q_{\rm ss}-H\sim A(p),\qquad
A(p)=\frac{\exp[H_{\rm nat}(v)-\eta\ell/(1-\eta^2)]}{\ln2},\qquad p\downarrow0 .
$$

详见[上篇](02-hashing/prev/upper1.md)、[下篇](02-hashing/prev/upper2.md)、[全阶余项](02-hashing/prev/upper3.md)、[更强的平滑分谱草稿](02-hashing/prev/upper4.md)。后两篇额外的维数一致性待复核。结合 (B)，辅助系统允许的非微扰增益在无辅助初始段为零。另有[可降解扩展下限](02-hashing/history/00_START_HERE_CN.md)，有限维可降解扩展容量的下确界 $U_{\rm deg}(.10)>.382347095222419$。[严格比较](02-hashing/history/extension/comparison_CN.md)在 $0<p\le .10$ 给出 $I_{\rm cc}<U_{\rm deg}$。结合新上端，试点两种上界相差超过 $.009628161138341$ bit，连同[扩展可加性](02-hashing/history/extension/extension_additivity_CN.md)可控制联合扩展。这是对该方法精度的限制，不能用作 $Q$ 的下界。

## 6　左端的机制与逆命题

### 6.1　真正等价的比较和仅仅充分的比较

对 $1<\alpha\le2$ 定义

$$
Z_\alpha(F\Vert T)=\operatorname{Tr}\!\left[(T^{(1-\alpha)/(2\alpha)} F T^{(1-\alpha)/(2\alpha)})^\alpha\right],\quad
D_\alpha^*=\ln Z_\alpha/(\alpha-1).
$$

设 $c_P=\operatorname{Tr}(P\rho)$。从错误标签作差和 Bob 的 Pauli 对角作用直接得到

$$
Z_2(E\Vert W_n)=\sum_P\nu^{|P|}c_P^2,\qquad
Z_2(B\Vert\pi_n)=\sum_P\eta^{2|P|}c_P^2.
$$

在 $p_\times$ 对**每一个输入**二阶量完全相同。它解释了三次根的普遍性，但二阶相等不能决定 von Neumann 熵的次序。

[夹心 Rényi 放大引理](02-hashing/lit/renyi_lift_CN.md)给出 $0<p<1/4$ 的精确等价

$$
R=H\quad\Longleftrightarrow\quad
\forall n,\rho,\ 1<\alpha<2:\quad
D_\alpha^*(E\Vert W_n)\le D_\alpha^*(B\Vert\pi_n). \tag{D}
$$

一向令 $\alpha\downarrow1$ 即得。反向若某个 $n,\rho,\alpha$ 环境严格胜出 $\gamma>0$，取 $k\gamma>\ln(nk+1)$，按 $W_n^{\otimes k}$ 的至多 $nk+1$ 个谱块 pinching 环境。因 $x^{\alpha-1}$ 算子单调，夹心矩损失倍数至多 $(nk+1)^{\alpha-1}$，仍保持严格优势。写 $X$ 为压块后的环境相对密度，$Y$ 为 Bob 相对密度，$F(x)=(1+x)\ln(1+x)-x$。对 $x\ge0$，

$$
\int_0^\infty t^{-1-\alpha}F(tx)\,dt
=\frac{\pi x^\alpha}{\alpha(\alpha-1)\sin(\pi(\alpha-1))}.
$$

故存在 $t>0$ 使加权的 $F(tX)$ 与 $F(tY)$ 之迹差为正。由 pinching 数据处理，真实输入 $(\pi_n^{\otimes k}+t\rho^{\otimes k})/(1+t)$ 严格超过 hashing。**因此在根处找任意一次严格违反就足以否定强猜想。** 可从 $\alpha=2$ 向左看 $\ln Z_{\alpha,E}-\ln Z_{\alpha,B}$ 的导数，若该导数在 2 严格为负，立刻得到反例。反向的导数符号只提供局部检验。

在 $.10$ 可先攻[正交投影充分判据](02-hashing/main/projectors_CN.md)，$\mathcal D_t$ 是 Bloch 乘子 $t$ 的单比特信道。对所有 $n$ 和非零投影 $\Pi$ 证明

$$
\ln\operatorname{Tr}[\Pi\mathcal D_\nu^{\otimes n}(\Pi)]
\le\max_{\rho\ll\Pi}\{2S(\rho)-S(\mathcal N_p^{\otimes n}\rho)\}. \tag{E}
$$

这里 $\rho\ll\Pi$ 表示支撑包含。右侧严格凹，因为 Jensen 差为 $2\chi_{\rm in}-\chi_B\ge\chi_{\rm in}$。一般阶用 $F_\alpha(\Pi)=\max_{\rho\ll\Pi}\{(\alpha-1)D(B\Vert\pi_n)-\alpha D(\rho\Vert\Pi)\}$，则 $[\,\ln Z_\alpha(\Phi_n(\Pi)\Vert W_n)-F_\alpha(\Pi)\,]/[n(\alpha-1)]$ 对块长和投影的上确界控制 $\Delta\ln2$。代入二阶即得 (E)。其失败只是否定充分条件。更强的任意振幅轴无损推广在 $.10$ 已失败，对真实谱投影拉回的推广从约 $.100071$ 有障碍，不平滑二阶量从约 $.1247366$ 有纯态障碍，详见[反例与量词](02-hashing/global/obstruction_CN.md)。

### 6.2　已排除哪些候选反例

下表给出的端点是各自输入族的保证值，均指 $I_c/n\le H$。不允许借未证明的相干信息凹性任意混合不同族。

| 输入限制 | 保证到至少 | 原始推导 |
|---|---:|---|
| 任意五次及以下，另有 Bob 谱判据 | .10 | [全谱分析](02-hashing/prev/n5.md) |
| 每个物理约化态在支撑上全混、若干带私有支撑非稳定子族 | .103 或文中细分条件 | [光锥、支撑与反例](02-hashing/prev/light.md) |
| 同一稳定子共同本征基的任意概率混合及局域酉像 | .12473663331 | [四元桥](02-hashing/abupper/FOUR_CN.md) · [基础](02-hashing/abupper/AB_CN.md) |
| 稳定子码空间归一化投影及局域酉像 | .133771911029 | [Arimoto 熵](02-hashing/stabs/arimoto_CN.md) · [直线掩码](02-hashing/stabs/line_masks_CN.md) |
| 同一乘积基内任意相关分布 | .13777856457022 | [二元矩阵比较](02-hashing/abupper/ARIMOTO_CN.md) |
| 至多三个独立稳定子生成元的投影 | $p_\times$ | [有限型归约](02-hashing/stabs/rank3_CN.md) |
| 两两反对易 Pauli 字的允许叠加及文中收缩 | $p_\times$ | [非交换比较](02-hashing/nonstab/anti_check.md) |
| 根处 Bob 谱上端不超过均匀值两倍且重量 1–15 的系数为零 | $p_\times$ | [第 4 节](02-hashing/stabs/rank3_CN.md) |
| $2^n\lVert\rho\rVert_\infty\le1+\tau_*$，某个与块长无关的正 $\tau_*$ | $p_\times$ | [邻域定理](03-endpoints/04_Left_CN.md) |

特别地，$.10$ 反例至少要六位并有 Bob 最大本征值超过均匀值八倍。[谱尾必要条件](02-hashing/prev/block.md)给早期 $n_{\min}$ 的低噪声下界，(B) 已把充分小噪声下的 $n_{\min}$ 提高为无穷。受限族端点不能按数值大小排成一般定理的递进链。

若所有坐标上的稳定子投影均为零或单条局域直线，[Arimoto 估计](02-hashing/stabs/arimoto_CN.md)本身保证到 $.136409621151$，更广的同一乘积基结论继续推进至 $.13777856457022$。在 $p\le .133771911029$ 上，对于稳定子编码空间投影配任意解码，反向由相干信息数据处理、正向由稳定子 hashing 给出受限渐近率的等号。对将 $k$ 个全混逻辑位和 $r=M-k>0$ 个纯辅助位酉编码的电路，正超额还要求辅助位平均前向光锥满足 $\bar d>\ln(1-p_h)/\ln(1-p)$，见[支撑分析](02-hashing/prev/light.md)。这个条件约束给定输入的编码器。

### 6.3　从一条长校验到许多相互重叠的校验

取 $\rho=(I+Z^{\otimes k})/2^k$，Bob 的成本 $D_B\le\eta^{2k}$。环境误差分成两两相差 $Z^{\otimes k}$ 的陪集，每块秩一，$D_E$ 是给定陪集的错误条件熵。按一对错误概率的几何平均重加权，对数似然每步是 $0,\pm\ell$ 的对称游走，归一化因子 $\nu$。只计回到零的路径，偶数非零步的概率有正下界，中央二项系数给出回返概率至少常数乘 $(k+1)^{-1/2}$。于是

$$
D_E\ge c_p\nu^k/\sqrt{k+1}.
$$

$\nu>\eta^2$ 时取充分长的有限块即严格超过 hashing，适用于整个 $p_\times<p\le1/4$。在 $H<0$ 时仅有超额并不证明正容量。

令 $g=\ln(\nu/\eta^2)$。在任意固定 $0<\tau_0\le\tau_*$ 的全混态上侧谱邻域，令 $G_{\tau_0}$ 为所有块中最大的每位超额上确界。项目证明在根及左侧全混态唯一最大，根右侧

$$
\ln G_{\tau_0}=\frac{\ln\nu_\times}{2g}
[\ln(1/g)+\ln\ln(1/g)+O(1)].
$$

此邻域对张量幂不封闭。它的最佳超额远小于下面的真实编码族。参见[单校验](02-hashing/prev/one.md)、[随机多校验](02-hashing/prev/rnd.md)、[两层](02-hashing/random/two_level_CN.md)、[逐层子空间](02-hashing/main/multilevel_CN.md)、[去掉对数损失](02-hashing/random/multilevel_nolog_CN.md)、[显式常数 950](02-hashing/random/constant950_CN.md)。这些构造已推出 $\limsup_{g\downarrow0}(-\sqrt g\ln\Delta)\le950$，由此排除所有 $\ln\Delta\sim-a\ln(1/g)/g$ 且 $a>0$ 的全容量拟合。下一步随机图把指数常数和前因子的阶也确定下来。

### 6.4　随机环空间码的精确临界律

[图模型、插值和对数极限](04-double-bkt/05_Cycle_CN.md) · [允许 Bob 正成本的优化](04-double-bkt/06_Optimize_CN.md) · [常数倍双侧界](04-double-bkt/07_Sharp_Cycle_CN.md) · [有限长度、误差和证书](04-double-bkt/08_Finite_CN.md)

取 $n$ 条边，每条边放一个 qubit。$m_2,m_4$ 个顶点的度分别为 2 和 4，$2m_2+4m_4=2n$。半边均匀配对，允许自环、重边。对关联矩阵 $\partial_G$ 取模二核

$$
C=\ker_{\mathbb F_2}\partial_G,\qquad
\rho_C=2^{-n}\sum_{c\in C} Z^c,\qquad
z_n=1+4m_4/n\to z .
$$

$C$ 是环空间，$C^\perp$ 是割空间。共同正本征投影经归一化给出 $\rho_C$，在计算基等价于均匀割空间字。$z$ 是沿一条随机边到达顶点后剩余可选的平均边数。**两端使用同一张图**。

- Bob 看到均匀割空间字 $X$ 加独立翻转率 $2q$ 的噪声 $e$。Walsh 展开得 $D_B=n\ln2-H_{\rm nat}(X+e)\le\ln\sum_{c\in C}\eta^{2|c|}$。
- 环境按 Pauli 误差模 $Z^C$ 分块，每块是秩一。$D_E$ 是真实错误给定陪集的条件熵。等价地，取均匀 $U\in C$，令 $\mathcal W(x)$ 输出独立 Pauli 错误乘 $Z^x$ 的标签，则 $D_E=H_{\rm nat}(U\mid\mathcal W^{\otimes n}(U),G)$，固定图时取相应条件值。使用二阶量亦有 $D_E\le\ln\sum_{c\in C}\nu^{|c|}$。

两条上界用同一枚举式。固定 $j$ 条边的 $2j$ 个插口从 $2n$ 个位置均匀抽取，每个顶点必须选偶数个，因此

$$
\mathbb E_G\sum_{c\in C}t^{|c|}
=\sum_{j=0}^n\frac{\binom nj t^j}{\binom{2n}{2j}}
 \left[x^{2j}\right]\,(1+x^2)^{m_2}(1+6x^2+x^4)^{m_4}.
$$

[第 05 篇第 2 节](04-double-bkt/05_Cycle_CN.md)的系数估计在 $zt\le1$ 给次指数增长，取对数除以 $n$ 即为零。因此 $z\eta^2\le1$ 时 Bob 成本密度消失，$z\nu\le1$ 时环境收益密度消失。这只给一侧。另一侧必须用条件熵下界。

设 $h=\ln(z\nu)>0$，$\ell=\ln(w/q)$。对发送零时的全对数似然 $L$，三个步长 $\ell,-\ell,0$ 分别有概率 $w,q,2q$。用 $e^{-L/2}/\nu$ 倾斜后步长对称，方差 $\sigma_p^2=2\sqrt{wq}\ell^2/\nu$。在有限窗口的最低余弦模中，步长算子乘子是 $2q+2\sqrt{wq}\cos\theta$，临界方程为 $z(2q+2\sqrt{wq}\cos\theta)=1$，故

$$
T_*=\frac{\pi\ell}{2\arccos[(1/z-2q)/(2\sqrt{wq})]}
=\frac{\pi\sigma_p}{\sqrt{8h}}+O(\sqrt h).
$$

从色散关系到熵的双侧界还要三步。上界删去远端观测，固定深度后取局部树极限，根位仅使用两侧独立分支。对其他坐标按揭示概率积分恢复全条件熵，积分尺度 $T_*^{-3}$ 抵消单根估计的 $T_*^3$。下界把同一余弦模转成二元输入对称观测的试探消息，筛选只能依赖绝对值，符号保持后验规律。校验插值把局部试探量转成随机图的真条件熵，有限版先连续删减一元观测，再平移空位数。不能直接把联合互信息拆成单项和。详见第 07 篇式 (34)–(43) 和第 08 篇。得到对根附近的统一常数 $c,C>0$，

$$
c e^{-T_*}\le\liminf_n\mathbb E_G D_E/n
\le\limsup_n\mathbb E_G D_E/n\le C e^{-T_*}.
$$

取 $z=\eta^{-2}$，$h=g$，此时 $z_\times=1+\eta_\times$。写 $s=p-p_\times$。先固定 $p$ 取块极限，再取 $s\downarrow0$。以图的平均每位超额的上、下极限分别解释 $\Delta_{\rm graph}$，有

$$
\boxed{
\Delta_{\rm graph}=0\ (0\le p\le p_\times),\qquad
\Delta_{\rm graph}=\Theta(e^{-B_L/\sqrt{s}})\ (s\downarrow0^+),\quad
B_L=\frac{\pi\sigma_\times}{\sqrt{8g'(p_\times)}}=1.010574044895\ldots .} \tag{F}
$$

这里 $\Theta$ 在指数外，不断言前因子有极限。允许在第 06 篇限定的 $1\le z\le z_\times+\delta_0$ 优化也保留该律。事实上 $y=\ln(z\eta^2)$ 为正时，Bob 成本至少为常数乘 $[y]_+^3$，而环境在 $h=g+y$ 很小时为指数小。若 $y\ge g>0$ 则收益无法支付成本，$0<y<g$ 的正收益又要求 $y$ 指数小。取 $y=0$ 给反向界。任意确定性图、全部 $z\le3$、一般输入的逆命题均未得到。

平均下界保证至少有一个真实码达到该下界。因而**一般容量**满足

$$
\Delta(p)\ge c' e^{-B_L/\sqrt{s}}\qquad(0<s\text{ 充分小}).
$$

有限插值余量可取 $100/\sqrt n$ bit/次，存在 $n=O(e^{2B_L/\sqrt{s}})$ 的内块达到此量级。[单点证书表](04-double-bkt/08_Finite_CN.md)给 $\Delta(.184)>5.49622\times10^{-47}$，继早期 $10^{-469}$、两层构造 $10^{-108}$ 后再次提高。这是可达下界，不能把这个极小量当成容量与 hashing 的实际差。若全容量指数常数恰为 $B_L$，正幂 $s^\alpha$ 乘同一指数且其余因子有界的形式已被下界排除。

## 7　右端的机制、物理限制与尚缺的方向

令 $\epsilon=1/4-p,\ d=\sqrt\epsilon$。以下明确区分 $R$、辅助容量 $Q_{\rm ss}$ 和固定块最优值。参见[初版上界](03-endpoints/01_Upper_CN.md)、[初版辅助构造](03-endpoints/02_Assisted_CN.md)、[初版固定块](03-endpoints/03_Physical_blocks_CN.md)、[改进上界](04-double-bkt/01_Upper_CN.md)、[改进辅助构造](04-double-bkt/02_Lower_CN.md)。

### 7.1　一般上界与旧闭式的反例

Smith–Smolin–Winter 的对称侧信道单字母公式为

$$
Q_{\rm ss}=\sup_{\rho_{UFA}}\frac{I(U:BF)-I(U:EF)}{2\ln2}.
$$

其中 $A$ 过一个物理信道，$F,U$ 是变分中允许的辅助系统，互信息以 nat 计。旧稿先得到显式式子

$$
0\le R\le Q_{\rm ss}\le48000\epsilon\exp[-1/(1024\sqrt\epsilon)]
\qquad(0<\epsilon\le512^{-2}).
$$

这已经排除了趋近反可降解点时的任何正系数幂律。旧式（★）曾设 $a=H(p_\times), b=-H(1/4), r=a/b, x=(a-H(p))/(a+b)$，在中段取

$$
R_\star=H+b x\exp[-2r(x^{-1/2}-1)] .
$$

令 $x\uparrow1$，常数和一次项消去，二次系数为 $b(r/4+r^2/2)>0$。在 $p=.2499999999$ 该式大于 $10^{-20}$，显式上界小于 $2\times10^{-48}$，见[有理区间脚本](03-endpoints/verify_point.py)。旧闭式已被项目上界排除。

### 7.2　为什么会出现平方根指数

固定一对输出态 $P,Q$，$t=e^u$。令 $K(Y)=PY+tYQ$，取 Hilbert–Schmidt 内积。配平方给

$$
f_{P,Q}=\max_Y\{2\Re\langle P,Y\rangle-\langle Y,K(Y)\rangle\},
\qquad Y_*=K^{-1}(P).
$$

在谱基上 $Y_{*,ab}=p_a\langle a|b\rangle/(p_a+tq_b)$。逐项积分得 $D(P\Vert Q)=\int_{\mathbb R}[f_{P,Q}-(1+t)^{-1}]\,du$。非最优候选的损失正好是偏差的 $K$ 范数平方。用环境观测量提升保持 Bob 一次矩，对二次代价作频率依赖校正。条带解析性控制大频率，低频用反自伴乘子与 Riccati 比较，必须对旁信息维数一致。第 01 篇还对相对亲和度用参考态的最优解消去不可积尾项。这一步不能用简单减恒等矩阵代替。

上界常数来自 $a_*=2/3,\ j_*=7/9,\ C=224/27$。对每个固定 $0<b<b_-$，存在依赖 $b$ 的充分小邻域满足

$$
R\le Q_{\rm ss}\le \exp[-b/\sqrt\epsilon],\qquad
b_-=\pi^2\sqrt{\frac{a_*^2}{4j_*C}}=\pi^2\sqrt{27/1568}=1.295115789953\ldots . \tag{G}
$$

不能把 $b=b_-$ 直接代入，或把充分小邻域改成具体数值范围。第 02 篇在一个参考 qubit 和物理 qubit 上取 $\omega=(I+Z\otimes Z/2)/4$，扰动 $D=|00\rangle\langle11|+|11\rangle\langle00|$。在 $\omega$ 输出本征基中比较二次响应 $\sum_{ij}|D_{ij}^{\rm out}|^2/[(1-s)w_i+s w_j]$。记 $u=\ln(s/(1-s))$，Bob 减环境为

$$
F_p(s)=\tfrac{56}3 d^2-\tfrac{31}{96}u^2+O(d^4+d^2u^2+u^4).
$$

因此正响应只在宽度约 $d$ 的窗口出现。带宽为 $\Omega$ 的余弦试探 $\cos(\pi\xi/2)$，$|\xi|\le1$，经缩放后的二阶矩为 $\pi^2/(4\Omega^2)$。使主阶平均为正需要 $\Omega d>(\pi/2)\sqrt{31/1792}$。条带反演与带符号行列式筛选给指数代价，对应 $b_+=\pi^2\sqrt{31/1792}=1.298110281326\ldots$。由此得到

$$
b_-\le\liminf_{\epsilon\downarrow0}\sqrt\epsilon\ln(1/Q_{\rm ss})
\le\limsup_{\epsilon\downarrow0}\sqrt\epsilon\ln(1/Q_{\rm ss})\le b_+,\qquad
b_+^2/b_-^2=217/216 .
$$

相差约 $0.2312\%$ 的是对数指数常数，尚未证明极限存在。对真实 $R$ 只能沿用上界 (G)，允许它提前为零。单侧辅助构造的额外参考态必须由同一物理编码生成，才能给 $R$ 的下界。

### 7.3　固定块限制和真正的正性判据

第 01 篇以删除一位后的散度损失控制总散度，权范数代价因子趋于 $7/3$。故任意 $a<b_-/\ln(7/3)=1.52852\ldots$，充分小 $\epsilon$ 时所有 $n\le a/\sqrt\epsilon$ 都有 $\max I_c=P^{(1)}=0$。初版另给 $\epsilon\le(16384 n)^{-2}$ 的显式版本。若要求以纠缠保真度至少 $.9$ 传一逻辑 qubit，输出 twirl 后再 hashing 给 $nR\ge H(.1)$，从而 $\liminf\sqrt\epsilon\ln n_{.9}\ge b_-$。出现任意微小正相干信息和实际发送一个高保真 qubit 所需的块长不能混用。

[真实码判据和三类计算](04-double-bkt/03_Physical_CN.md)令 $N=\mathcal N_p^{\otimes n}$，取归一化纯码字 $|u\rangle,|v\rangle$，

$$
P=N(|u\rangle\langle u|),\quad Q_v=N(|v\rangle\langle v|),\quad C=N(|u\rangle\langle v|).
$$

量子亲和度 $A(\rho,\sigma)=\operatorname{Tr}\sqrt\rho\sqrt\sigma$，通常不同于 Uhlmann 保真度。把两条 Stinespring 输出写成系数矩阵 $M_u,M_v$，有 $P=M_uM_u^\dagger,\ C=M_uM_v^\dagger$，环境边缘为 $M_u^\dagger M_u$ 的转置等。奇异值分解给 $M_u^\dagger P^{-1/2}M_u=(M_u^\dagger M_u)^{1/2}$，故

$$
A_B=\operatorname{Tr}\sqrt P\sqrt{Q_v},\qquad
A_E=\|P^{-1/4}C Q_v^{-1/4}\|_{\rm HS}^2,\qquad
\boxed{R(p)>0\iff\exists n,u,v:\ A_E>A_B.} \tag{H}
$$

逆幂只在支撑上取，HS 范数不归一化。必要性取高保真逻辑码的正交字，Bob 判错趋零，环境解耦，故 $A_B\to0,A_E\to1$。充分性取等概的 $(u\otimes v)^{\otimes m}$ 和 $(v\otimes u)^{\otimes m}$。Bob 判错至多 $A_B^{2m}/2$。将两环境谱 $p_i,q_j$ 的重叠按 $\sqrt{p_iq_j}|\langle i|j\rangle|^2/A_E$ 倾斜，记 $\ln(p_i/q_j)$ 方差为 $V$。交换后两条独立的对数似然和之差居中。切比雪夫加单位分箱给环境判错至少 $c_m A_E^{2m}/4$，$c_m=9e^{-1/2}/[16(4\sqrt{mV}+2)]$。用条件最小熵下界和 Fano 上界，

$$
R\ge\frac{c_m A_E^{2m}/4-h_{\rm nat}(A_B^{2m}/2)}{2mn\ln2}.
$$

若 $A_E>A_B$，充分大 $m$ 时右端正。此式是可达率，$\Gamma(p)=\sup_{n,u,v}n^{-1}\ln(A_E/A_B)$ 只提供正性等价。可取相同码字故 $\Gamma\ge0$，又由上界稿的相对亲和度比较 $A_E\le(1+e^{-b/d})^n A_B$ 得 $\Gamma\le e^{-b/d}$。数值搜索应控制相对误差，尤其两个亲和度都很小时。

纯乘积码字对在且仅在 $p<.1819182569824\ldots$ 可通过此测试，根由 $\eta^2/(1-2p/3)=\sqrt{1-\eta^2}$ 给出。更一般地，[共同局域平面定理](04-double-bkt/04_Plane_CN.md)给出 $p_{\rm pl}=.243651847075015\ldots$，满足 $32p^3-144p^2+144p-27=0$。若每一位置都能对整族选同一遗漏轴 $Y_i$，使 $\operatorname{Tr}_i[(Y_i\otimes I)\rho]=0$ 作为其余全部系统上的矩阵恒等式成立，则在 $p_{\rm pl}\le p\le1/4$，态对有 $D_B(\rho\Vert\sigma)\le D_E(\rho\Vert\sigma)$ 和 $A_{\alpha,B}\ge A_{\alpha,E}$，$0<\alpha<1$。相应系综私密信息非正。对有这种纯乘积系综分解的输入也有 $I_c\le0$。单个混态的平面条件不保证任一纯分解都在该平面。寻找逼近 $1/4$ 的码字应保留三轴相关。

另有三项可直接用于搜索的简化与限制，见[第 03 篇第 3–4 节](04-double-bkt/03_Physical_CN.md)。

- 同一极大稳定子基内两字相差 $P_v$ 时，按极大各向同性空间的陪集 $s$ 定义 $W_s=\sum_{e\in s}w_e$ 和 $Z_s=\sum_{e\in s}w_e(-1)^{[v,e]}$。由块对角与相位字符，$A_B=\sum_s\sqrt{W_sW_{s+v}}$，$A_E=\sum_s Z_s^2/W_s$。
- 对置换不变纯码字，三个算符 $P,Q_v,C$ 可按 Schur–Weyl 分块。令 $K(x,y)=\mathcal N_p[(|0\rangle+x|1\rangle)(\langle0|+y\langle1|)]$。总自旋 $j$ 上的 Dicke 矩阵单位 $|D_r^n\rangle\langle D_t^n|$ 的输出由 $\left[x^ry^t\right]\,(\det K)^{n/2-j}\operatorname{Sym}^{2j}(K)/\sqrt{\binom nr\binom nt}$ 给出，各块按重数求和。这将 (H) 的一类检验降到多项式规模，但必须控制小本征值。
- 两字若共享同一分块且跨块均为纯乘积，每块大小至多 $a/\sqrt\epsilon$，其中 $a<b_-/\ln(7/3)$，则充分靠近右端时，无论总长度多大都不能满足严格亲和度优势。理由是逐块比较后亲和度相乘。分割对两字必须相同。

## 8　物理图像、可证伪猜想和外部证据

![两端的余弦模与尺度](04-double-bkt/Double_BKT_Modes.png)

图为两项推导的机制示意。左端对应图码，右端对应对称侧信道辅助模型。

### 8.1　物理上最值得区分的三个转变

1. **相干信息超额首次出现。** $p_{\rm on}$ 比较的是同一物理输入的两端熵亏。$p_\times$ 将 Bob 的二阶收缩和环境的错误平移重叠相等。在环空间系综里，两端增殖条件同时取等，给出具体的集体编码机制。一般量子态是否也必须服从这一竞争仍未知。
2. **经典信息优势反转。** $p_h$ 给 $C_B=C_E$。在 $p_h$ 右侧的一小段，$C_E>C_B$ 与 $Q>0$ 可以同时成立。由 (A) 和长校验先在 $p_h$ 得严格正值，再用连续性就能看出这件事，无须假设正容量一直持续至 $1/4$。不同经典通信任务中的最优信号和量子纠错码对环境的解耦条件彼此不同。
3. **不可克隆边界。** $p_{\rm AD}$ 表示环境可以完全再造 Bob。此时任何可恢复逻辑 qubit 都将产生另一份同样可恢复的拷贝。此前环境无法完整模拟 Bob，并不单独保证 $Q>0$。故应把 $p_0=p_{\rm AD}$ 单独列为猜想。

两端的数学联系是一个宽度和一个最低本征值的平衡。环空间将有偏似然倾斜为对称随机游走，有限窗口损失随宽度平方的倒数变化。辅助右端在对数谱坐标中只有宽度 $O(\sqrt\epsilon)$ 的局部优势，解析性使分辨这个窗口的代价随所需带宽指数增大。两处都出现最低 Dirichlet 余弦模。这里“BKT 型”只指逆平方根的指数尺度。尚无 XY 模型、涡旋解缚、刚度跳跃或相同普适类的推导。仅靠函数值的指数估计也不能断言所有阶导数都存在。

### 8.2　从弱到强可单独检验的猜想

| 编号 | 假设 | 怎样推进或证伪 |
|---|---|---|
| L0 | $p_{\rm on}=p_\times$ | 只需根处对全部 $n,\rho$ 证 $D_E\le D_B$。一个违反 (D) 的有限块即可否定 |
| L1 | $\Delta=\exp[-\Theta(1/\sqrt{p-p_\times})]$ | 真码下界已有，缺一般编码的指数上界。若 L0 失败则本陈述同时失效 |
| L2 | $\sqrt{s}\ln(1/\Delta)\to B_L$ | (F) 只给上极限不超过 $B_L$。更快增长的可达超额可推翻此常数 |
| R0 | $p_0=1/4$ | 构造 $p_j\uparrow1/4$ 的一列严格 (H) 见证即够。在某个更小 $p$ 证明 $\Gamma=0$ 即否定 |
| R1 | $R=\exp[-\Theta(1/\sqrt\epsilon)]$ | (G) 已给一侧。需用真实编码给匹配量级，R0 单独不够 |
| R2 | 真实与辅助的右端对数指数常数相同，且极限存在 | 若成立，该常数属于 $[b_-,b_+]$。目前这个窄区间只对辅助量的上下极限成立 |

即使六个命题全成立，中间仍缺速率函数。一个具体理由是，如果某候选曲线在一段紧子区间上严格落在上下界之间，且 $H'<R'<0$ 有一致余量，就能在这段内部加足够小的光滑紧支撑扰动。所有端点、单调性和临界律都不变。全区间精确性必须再给全域最优性、可收敛的上界层级或等价的可解变分问题。

### 8.3　原始资料与外部进展怎样使用

以下是本研究已有文献笔记的整理，未重做独立优先权审查。总概率和单种错误概率相差三倍。查阅时以所引版本的信道定义和量词为准。

- [Bennett 等](https://arxiv.org/abs/quant-ph/9604024)、[Devetak](https://arxiv.org/abs/quant-ph/0304127)、[Devetak–Winter](https://arxiv.org/abs/quant-ph/0306078) 供单向蒸馏、编码定理和 hashing 基线核对。[低噪声近似可降解性](https://arxiv.org/abs/1705.04335)与本项目 (B) 的精确等号须分开引用。
- [Smith–Smolin–Winter](https://arxiv.org/abs/quant-ph/0607039)、[Cross–Li–Smith](https://arxiv.org/abs/1601.05434) 给辅助量的框架。[Leung–Watrous](https://arxiv.org/abs/1510.01366) 和[互补容量关系](https://arxiv.org/abs/2202.11688)用于私密性分离。
- [Montanari](https://arxiv.org/abs/cs/0407060)、[面积定理](https://arxiv.org/abs/2610.22710)、[植入匹配](https://arxiv.org/abs/2103.09383)分别启发校验插值、坐标揭示积分和 Bhattacharyya 阈值附近的本质奇点。证明仍需核对本题的观测结构。
- [Krohn-Grimberghe](https://arxiv.org/abs/2608.15870)的 45 位证书按 $3\times0.064956$ 换算成 $p=.194868$。[Ahmed 等](https://arxiv.org/abs/2609.39747)的对称子空间极限报告约 $.2029$。[Henry 的 Zenodo 条目](https://zenodo.org/records/24990550)另报 $n=90,p=.19675$ 以及极限通道 $p=.2072$ 的结果，后者的正量级约为 $10^{-96}$。这些资料的独立验证程度不同。一次极限模式的正值只有在证明某个有限内块保留正性后，才给出原信道的正容量，且要除以实际使用次数。
- 上轮[固定激发极限分析](03-endpoints/05_Literature_CN.md)指出相应热衰减极限在 $p\ge(3/4)(1-1/\sqrt2)\approx.2196699$ 反可降解。若沿此思路逼近 $1/4$，需要控制非一致截断或更换输入极限。[项目日志](https://www.gokhanmergen.com/agentic-information-theory/problems/quantum-capacity-depolarizing.html)中的中点测试和辅助参考扩张是研究启发。项目第 01、02 篇中的维数一致上界与滤波下界须分别审查。

## 9　独立 Codex Work 的接续任务

**可直接转交以下指令。**

> 在本项目继续求解总 Pauli 错误率 $0\le p\le1/4$ 上的单向 noisy-EPR 渐近蒸馏率。先读根目录 HANDOFF_CN.md、INDEX_CN.md 和 VERIFY_CN.md，核实当前可用原稿和有限证书。以 (A) 为准，固定真输入及两个全混参考，逐步核查低噪声 (B)、Rényi 放大 (D)、图族 (F)、辅助上界 (G) 和物理判据 (H)。第一目标是在 $p_\times$ 证明全态比较或给出严格有限反例，第二目标是用纯码字对的亲和度在 $1/4$ 左侧给出正性序列或一般零容量点。独立推进能给中间段任意精度保证的原式 (4a)。保留全部测量分支、非稳定子态、同一切割的符号和误差。每次给出量词、方程编号、证明、可执行证书、失败反例及对当前上下界的实际改变。不要把任何辅助、有限块或特定码族的结果升级为一般容量。最终目标是逐点匹配的全区间容量定理。

### 9.1　具体优先级与停止条件

1. **审计已写出的关键蕴含。** 先逐项检查第 3 节中 $T_jJ_i\le J_iT_j$、任意矩阵行振幅、投影回拉及固定 $n$ 后复制的顺序。再查环空间有限版中的随机空位平移、根位在面积积分中不自揭示、试探消息符号无偏，和右端 Fourier 乘子的对易子符号、带符号矩阵和的消去。任何失败都记下最早失效的式子及其影响范围。
2. **根处全态比较。** 用 $D_\alpha^*$ 在 $\alpha\uparrow2$ 的一侧导数优先筛选不在已排除集合内的态。若有负导数，选有理 $p$ 在根左侧、$\alpha<2$，给出带误差界的矩阵谱证书，按第 6 节放大。若只得非负导数，继续证明整个 $1<\alpha<2$ 区间，或直接证明熵比较。在 $.10$ 并行思路是 (E)，保留投影和实际输出谱间约束。
3. **左端逆界。** 从任意二元线性子空间的割空间与陪集熵同时作随机揭示。目标是联合控制两个积分的差。树化单独上界环境会失去 Bob 的成本。转到非交换输入时必须保留不同错误标签间的相干项。
4. **右端可达性。** 用 (H) 做真码搜索，先验证 $P,Q_v,C$ 来自同一物理信道同一对输入。对候选输出严格的 $A_E-A_B$ 符号、$m$ 和速率。若只找到正性，记录 $n$、亲和度和方差怎样随 $\epsilon$ 变化。不能把辅助滤波器的自由参考作为第三方预共享资源。
5. **整个中段。** 沿 (C) 求对实际近容量序列统一有效的 $r_{\rm s}(k)$。与同长转换误差一起取偶数 $k\to\infty,\ k=o(n)$，同时夹住有限 $a_n$。也可以换新的全域变分方法，但需明确证明上确界可交换、收敛模量及真实可达的下界。单纯获得新的光滑拟合不足以结束。

后续研究记录建议固定包含假设域、熵单位、固定参数与极限顺序、直接依赖的原文编号、证明或反例、有限检验及剩余命题。历史原稿保留原结论和旧数据，新增修订应在总报告的状态表与对应原文旁同时注明。


### 9.2　把新证书接入全区间

运行 `python3 -B envelope.py 0.10 0.184 0.18928962491524 1/4`。程序直接读取十进制或分数，输出 $p$、下界与上界，显示 18 位小数并向外取整。脚本只使用仓库内的解析结论与有限证书，不把外部报告的正率点当作已复算的输入。参见[计算器源码](envelope.py)、[单点整数界](02-hashing/prev/p10.md)、[十个图码下界](04-double-bkt/08_Finite_CN.md)、[曲线包络](05-bounds/00_START_HERE_CN.md)及[右端有限界](03-endpoints/01_Upper_CN.md)。

任一新证书 $l_i\le R(p_i)\le u_i$ 均可用同一规则传播。记 $[t]_+=\max(t,0)$。由 $R$ 不增和 $\Delta$ 不减分别在 $p_i$ 的两侧使用可得

$$
\max_i \{l_i-[H(p_i)-H(p)]_+\}\le R(p)
\le\min_i \{u_i+[H(p)-H(p_i)]_+\}.
$$

例如图码证书 $\Delta(x)>d$ 给 $R(p)>H(\max\{p,x\})+d$。在 $x=0.1892896249$ 取 $d=1.24925\times10^{-13}$，代入 $p=0.18928962491524$，得到 $R(p)\ge 9.4582\times10^{-14}$。这只是同一证书的传播示例。更大的正性范围见 §8.3。若所有节点宽度至多 $\delta$，相邻节点的 $H$ 值间隔至多 $\gamma$，且含两端点，则任意 $p$ 选最近的 $H$ 节点，上下界宽度至多 $\delta+\gamma/2$。因此能给出有效收敛的单点算法就足以产生全区间一致误差保证。

脚本以正确舍入的十进制整数对数的两个邻数作外界，其余比较都用有理数。右端指数上界中的 $e^{-x}$ 用 $1/\sum_{j=0}^{256}t^j/j!$ 上界，其中 $t=\lfloor10^{12}x\rfloor/10^{12}$。小于显示精度的量请直接调用 `bounds('0.2499999999')` 读取分数。网格检验只验证数值相容性。解析假设仍以各篇证明为准。
