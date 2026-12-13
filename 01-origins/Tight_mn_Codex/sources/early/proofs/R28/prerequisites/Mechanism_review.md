# 真实 Gn 机制研究的已有结论与证明接口复核

日期：2026 年 10 月 23 日。本文用于下一轮研究前的复核，不启动新的尾界猜想。

主要结论：新近提出的“误差相干、泄漏节省、局部代价与累计预算”并非从零开始。第7轮已给出参考敏感相干的精确泄漏表示；第19轮已构造真实 bath 的非负信用；第20轮已有同输入联合与边缘的正响应测度序；第23轮已有环境切割的逻辑价格、低信息旗标共同支付及价格曲率分解；第25轮已把未支付收益定位在有限检验带，并给出实际带权核的检验损失。第26轮则排除了任意量子记忆的无损提升。需要接通的是这些已知对象之间的物理比较，而不是再猜一个关于 n 的包络。

证据范围：本次按保存的第1—23、25、26轮报告、截至第19轮的总回顾及独立随机化报告定位结论，回读与本方向有关的原始中间证明，重推关键符号和接口。没有逐行重证全部历史附录，也没有重跑全部数值证书。以下“历史已证”表示原包有推导及其声明范围内的核查，不表示外部同行评审或证明助手验证。本次发现的摘要错误单列，不能用一个摘要错误否定其余原证明。

未找到单独保存的第24轮报告，故保留编号空缺，不推测其内容或是否并入相邻报告。第3轮的证明采用第4轮及总回顾保存的原始来源副本核对。

## 1 统一定义与原始任务

所有熵用 bit。噪声参数 p 是非恒等 Pauli 的总概率：
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad \lambda_p=1-\frac{4p}{3}.
\tag{R1}
\]
资源为 \(\rho_p=(\operatorname{id}\otimes\mathcal N_p)(\Phi_2)\)。单向任务允许 Alice 向 Bob 发送经典消息，要求整个输出与 \(\Phi_2^{\otimes m_n}\) 的迹距离趋零，最大化 \(\liminf m_n/n\)。Choi 生成、前向 teleportation 模拟及前向辅助不提高量子容量，给出历史操作接口
\[
R_\to(p)=D_\to(\rho_p)=Q(\mathcal N_p).
\tag{R2}
\]
双向蒸馏是另一任务。主研究区间为固定 p 或预先声明的 \(I\Subset(0,1/4)\)；\(p=1/5\) 仅保留历史数值基准的含义。

偶数 n 下，完整 singlet 输入空间为
\[
A_n=M_{n,0},\qquad d_n=\frac1{n/2+1}\binom n{n/2},\qquad
K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{R3}
\]
\(R\) 完全纯化相应输入，\(E\) 是完整真实互补环境。局部边缘的完整纯化一般包含另一块输入，不能沿用较小的全局参考。允许固定环境等距换坐标，不允许免费删除 Pauli 相干或给 Bob 免费旗标。

定义
\[
\ell_K(\rho)=I(R:E),\qquad
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho)=S(\rho)-2\ell_K(\rho),
\tag{R4}
\]
\[
a_n=\max_\rho t_{K_{n,p}}(\rho),\quad
b_n=\max_\tau t_{K_{n,p}\otimes K_{n,p}}(\tau),\quad
G_n=b_n-2a_n,\quad f_n=a_{2n}-b_n.
\tag{R5}
\]
其中联合域是 \(A_n\otimes A_n\)，它是 \(A_{2n}\) 的真子空间。两者不等同。纯输入得分为零，故 \(a_n,G_n,f_n\ge0\)。记局部外部亏损
\[
\delta_K(\rho)=a_n-t_K(\rho)\ge0.
\tag{R6}
\]
历史上有些章节用 \(\delta\) 表示泄漏、用 \(b_n\) 表示平坦码最优值；本复核统一用 \(\ell\) 表示泄漏、\(\delta\) 表示外部亏损，\(b_n\) 只表示两块联合最优值。

历史 singlet 编码归约与固定泄漏惩罚归约给
\[
R_\to(p)=\lim_{n\to\infty}\frac{a_n(p)}n,
\qquad
R_\to(p)-\frac{a_n(p)}n
=\sum_{j\ge0}\frac{f_{2^jn}(p)+G_{2^jn}(p)}{2^{j+1}n}.
\tag{R7}
\]
它的逆向操作证明需要真实受噪的 singlet 编码，不能只用维数接近 \(2^n\)。融合尾已有显式消失上界；真实 G 尾仍无有效消失上界。定性收敛不等于有效收敛，幂次收敛也不是已有结论。

## 2 本次需要更正与固定的事项

### 2.1 旧总回顾的一处联合收益符号错误

截至第19轮的总回顾 `full_review.md` 第9节，将联合相关修正写成了其相反数。按本文目标定义，直接展开联合熵：
\[
\begin{aligned}
t_{K\otimes K}(\tau)-t_K(\tau_1)-t_K(\tau_2)
&=I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2)\\
&=: \Xi(\tau).
\end{aligned}
\tag{R8}
\]
所以
\[
G_n=\max_\tau[\Xi(\tau)-\delta_K(\tau_1)-\delta_K(\tau_2)].
\tag{R9}
\]
核对方法：在恒等信道和最大纠缠两块输入上，联合输入纯、两个边缘最大混合，左侧为 \(-2\log d\)，故修正必须为 \(-I(A_1:A_2)\)。第20、21、22、23、25、26轮的相关展开与上式一致。本次不沿用旧总回顾的错误显示式，也不据此自动改判其他原始证明。

另一种同样正确的表达为
\[
\Delta\ell=\ell_K(\tau_1)+\ell_K(\tau_2)-\ell_{K\otimes K}(\tau)
=c+I(E_1:E_2)-I(B_1:B_2),\qquad c=I(A_1:A_2),
\]
\[
g_n(\tau)=2\Delta\ell-c-\delta_1-\delta_2.
\tag{R10}
\]
\(\Delta\ell\) 使用局部完整参考，不能把它改成 \(I(R:E_1)+I(R:E_2)-I(R:E_1E_2)\)。这两个量具有不同参考。

### 2.2 长度常数与目标归一化

第18轮的 \(32/64\) 常数删除已被第19轮的 \(8/16\) 停止删除加强。第19轮物理证明 B19.46—48 还有更精细的 \(\kappa_{n,p}\) 表达，见第6节。旧总回顾索引中另有“4/8”字样，本次未从所定位的 t 目标原证明得到对应声明，故不把它作为当前 t 定理使用。相干信息增量、t 增量和除以2的归一化必须分开。

### 2.3 本次研究状态的修正

先前“寻找真实误差相干机制”的提议遗漏了第7轮更强的参考敏感相干恒等式，也遗漏了第19、23、25轮已经存在的支付和正性结构。下一轮不应把这些结构再次当作待发现命题。

## 3 已经完成的任务归约和输入正规形

### 3.1 完整 singlet 保持广延信息

Schur—Weyl 分解保留全部 \(M_{n,j}\)，singlet 维数满足
\[
\log_2d_n=n-\tfrac32\log_2n+O(1).
\]
原归约采用低熵 Pauli 随机化、集体 SU(2) twirl、低自旋选择及添加实际受噪 spins 完成 singlet。twirl 只去掉载体方向，不能把重数矩阵经典化。后续长度误差为显式 \(O(\sqrt{n\log n}+\log^2n)\)。

固定有限 \(\mu\ge1\) 的目标 \(T_\mu=S-\mu\ell\) 具有同一渐近容量：上方由 \(T_\mu\le I_c\)，下方用可靠码的 \(\ell=o(n)\) 及 singlet 正规形。不能令 \(\mu\) 随 n 增长而不支付乘积误差。

来源：第3轮 `operator/schur_rate_reduction.md`、`operator/singlet_multiplicity_channel.md`，第4、16、18轮融合改进；截至19轮总回顾第5、6、12节。

### 3.2 任意谱可以低信息成本化为全局平坦投影

对递减谱 \(\lambda_k\)，令 \(q_k=k(\lambda_k-\lambda_{k+1})\)，则
\[
\rho=\sum_kq_kP_k/k,\qquad
\chi_A\le\log_2 Z_d,\quad Z_d\le1+\ln d.
\tag{R11}
\]
任意真准备分解满足
\[
\sum_kq_kt(\rho_k)-t(\rho)=\chi_A+2\chi_E-2\chi_B.
\tag{R12}
\]
所以一般最优值与任意平坦投影最优值之差至多 \(\log_2Z_d=O(\log n)\)。投影可以高秩、跨块纠缠；其边缘未必平坦。它不授权限制为稳定子码、乘积码或完整 singlet 最大混合态。

来源：第7轮 `normal_form/EXACT_LAYERED_NORMAL_FORM.md`；第25轮附录D的全局平坦态转移。

### 3.3 增长 exact KL 是近最优正规形，不是码枚举

第10轮用低权算子系统的标量压缩和熵控制子码分解，将近最优输入归约到纠正增长数量错误的 exact-KL 码，代价为显式 \(O(k_n\log(n/k_n))\)，例如可取
\[
k_n=\left\lfloor\frac{\sqrt n}{8\lceil\log_2(6n)\rceil}\right\rfloor.
\]
它给小物理子集相对完整参考的精确隐私，但没有纠正典型线性重量 \(pn\) 错误。该结论能排除低阶边界干扰，不能代替全权重核的熵控制。

来源：第10轮 `geometry/PROOFS.md`、`parameter/ERROR_CORRECTING_NORMAL_FORM_AUDIT.md`。

### 3.4 支撑与谱的小量已能付费处理

第13轮对非负得分输入删除足够小的谱分量，可不降分地得到
\[
\lambda_{\min}^+(\rho)>\beta^2,
\quad \lambda_{\min}^+(K^c\rho)>\beta^3,
\qquad \beta=(2p/3)^n.
\]
这些地板显式但指数小，不排除高秩平坦码。

第20轮的软比较中心
\[
\beta_q=(1-q)\alpha+q\rho
\]
满足
\[
\delta_K(\beta_q)\le q\delta_K(\rho)+3h_2(q),\qquad
D_{\max}(\rho\Vert\beta_q)\le\log_2(1/q).
\tag{R13}
\]
可选择得分修复成本在全部长度上可求和。但近最优软中心不等于近似驻点；对数散度不能在每层重新收费。

## 4 第7轮已经给出的真实泄漏机制

### 4.1 完整算子值 Gram 核

记 \(L_{QP}=V_n^\dagger Q^\dagger PV_n\)。对规范纯化，
\[
{}_E\langle P|\omega_{RE}|Q\rangle_E
=\sqrt{w_Pw_Q}(\sqrt\rho L_{QP}\sqrt\rho)^T.
\tag{R14}
\]
它保留整个参考矩阵、全部误差对、实际权重与所有 singlet 重数。标量 weight enumerator 或只看 \(\operatorname{Tr}(\rho L_{QP})\) 均不包含完整逻辑泄漏。

### 4.2 泄漏是参考敏感相干的差

令 \(W=\sum_Pw_P|P\rangle\langle P|\)，\(\Delta_E\) 为 Pauli 标签基退相干。每个 \(A_P^\dagger A_P=w_PI\)，因此
\[
(\operatorname{id}_R\otimes\Delta_E)\omega_{RE}=\rho_R\otimes W.
\tag{R15}
\]
定义 \(C_E(\omega)=D(\omega\Vert\Delta_E\omega)\)，在含参考时仅对 E 退相干。由全局纯性，
\[
C_E(\omega_{RE})=S(\rho)+H(w)-S(B),\qquad
C_E(\omega_E)=H(w)-S(E).
\]
相减得到
\[
\boxed{\ell_K(\rho)=C_E(\omega_{RE})-C_E(\omega_E).}
\tag{R16}
\]
这一恒等式第7轮已经写出，且当时已指出相干的基底依赖性。对一般 p，只需把当时固定的正权重换成实际 \(w_P(p)\)，上面推导逐式不变。

关键含义：环境可以拥有大量码空间或错误简并相干，而对逻辑参考泄漏很小。不能把所有 bath 相干当作坏编码，也不能免费测量错误标签——这样会把目标本身删掉。

### 4.3 singlet 将其写成条件多体相关的差

完整 singlet 满足 \(V_n^\dagger\sigma_i^aV_n=0\)，所以每个单点环境与任意完整参考独立。于是
\[
\ell=\operatorname{TC}(E_1:\cdots:E_n\mid R)
-\operatorname{TC}(E_1:\cdots:E_n)
=\sum_i I(R:E_i\mid E_{<i}).
\tag{R17}
\]
单点泄漏为零不说明大块泄漏小。跨两个大环境块的 \(I(E_1:E_2\mid R)-I(E_1:E_2)\) 也没有统一正号；第7轮已有实际指数秩反例，且该反例得分严格负，不是 G 尾反例。

来源：第7轮 `root/LEAKAGE_COHERENCE_AND_CV_BRIDGE.md` 第1—3节、`geometry/SINGLET_ENVIRONMENT_SYNERGY_AND_NEGATIVE_CROSS_TERM.md`。这是新方向必须首先继承的物理解释。

## 5 真实噪声增量和共同可实现性已经推进到哪里

### 5.1 任意量子记忆的真实条件信息生产

第15轮对真实逐位退极化半群证明：
\[
\ell_{p_1}-\ell_{p_0}=\int_{s(p_0)}^{s(p_1)}\sum_j\kappa_j(s)ds,
\quad s(p)=-\ln(1-4p/3),\quad \int_0^\infty\sum_j\kappa_jds=2S(\rho).
\tag{R18}
\]
并将非负生产率与 \(q_j=I(R:B_j\mid B_{\bar j})\) 双侧比较：
\[
\left(1+\frac1{4(1-p)}\right)q_j\le\kappa_j
\le\left(1+\frac3{4p}\right)q_j.
\tag{R19}
\]
这是对同一个 DPI 缺陷直接估计，不是相减两个无关熵界。

### 5.2 近最优窗口是必要结构，误差仍非有效

完整环境的一边缘是参数
\[
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4
\]
的真实退极化输出。\(\ell_p=I(R:B_{f(p)})+C_p\)，\(C_p\ge0\)。若 \(t_p(\rho_n)\ge a_n-o(n)\)，由历史操作极限和 \(I_c\le nQ\)，得到
\[
\ell_p=o(n),\qquad S(\rho_n)=nQ+o(n).
\]
因此广延响应面积集中在 \([p,f(p)]\)。这排除了在这类输入上猜 \(C_p\) 广延，但误差含未知 \(nQ-a_n\)，不可当作有效尾界。

### 5.3 第16轮已有完整重数 CPTP 增量

真实噪声在 Schur 分解后形成输入无关的自旋 birth–death 概率和完整非交换重数跃迁通道。对合法分支结构中的任意外部量子系统，
\[
I(Y:B_s\mid C)-I(Y:B_{s+h}\mid C)
=\mathcal L_h(Y\mid C)+\mathcal M_h(Y\mid C),
\]
\[
\mathcal L_h\ge0,\qquad0\le\mathcal M_h\le\log_2(n/2+1).
\tag{R20}
\]
整个窗口可一次处理。Gaussian 自旋标签近似只近似经典标签，不近似重数条件态。

### 5.4 第20轮已有同输入的正测度序

固定其余操作和量子条件 C，只改变一个物理 qubit Q 的保留率 \(\lambda\)，则
\[
I(V:Q_\lambda\mid C)
=\lambda^2\int_{-3}^{1}\frac{d\nu(x)}{1-\lambda x},\qquad\nu\ge0.
\tag{R21}
\]
测度质量至多 \(3/(2\ln2)\)，给 Loewner、Hankel 和凸序相容约束。对同一联合输入的局部完整参考与联合参考，
\[
F_L=I(RA_2:Q_\lambda\mid C_1),\quad
F_J=I(R:Q_\lambda\mid C_1B_2),
\]
\[
F_L-F_J=I(B_2:Q_\lambda\mid C_1)
+I(E_2:Q_\lambda\mid RC_1B_2),
\]
并且在同一算子 pencil 上有测度等式
\[
\boxed{\nu_L=\nu_J+\nu_{B_2}+\nu_{E_2}.}
\tag{R22}
\]
因此“真实共同可实现性完全没有约束”是不准确的。已有的是同输入的序；尚缺的是它与外部局部重新优化后的比较之间的关系。同步改变条件系统时，不能沿用固定条件的收缩式。

来源：第15轮 `response/PROOFS.md`、`root/NEAROPTIMAL_RESPONSE_WINDOW.md`；第16轮 `operator/PROOFS.md`；第20轮 `root/POSITIVE_KERNEL_AND_GAIN_INTERFACE.md`。第21轮还给响应密度的凸序表示，但抽象标量曲线可实现不等于同一个真实码可实现。

## 6 第19轮已经构造的真实相干信用

### 6.1 常数成本的停止删除

对粒子对 C，取 \(P_C=(I-\operatorname{Swap}_C)/2\)、\(Q_C=I-P_C\)。完整 singlet 上
\[
\binom n2^{-1}\sum_CP_C=\pi_n I,
\qquad \pi_n=\frac{n+2}{4(n-1)}.
\tag{R23}
\]
均匀选对，成功时删除纯 pair singlet；失败保留状态继续。停止时间为参数 \(\pi_n\) 的几何分布，平均不超过4。每条详细历史是保留完整参考的高效 instrument。

公平随机交换旗标 W 与投影旗标 J 是同一相干 qubit 的互补基扩张，不能同时当作两个免费经典结果。单步得分有精确分解
\[
t(\tau)=\sum_jp_jt(\tau_j)+\Lambda_C,
\quad
\Lambda_C=2I(R:W\mid B)-I(R:J)-2I(R:J\mid B).
\tag{R24}
\]
停止平均给已证 \(0\le a_n-a_{n-2}\le8\)、\(0\le b_n-b_{n-2}\le16\)。

### 6.2 小 bath 相干如何成为非负信用

pair 边缘必为 \(sP+(1-s)Q/3\)。实际 pair bath 对 spin 分支的信息为 \(\chi_p(s)=I(J:E_C)\)，令 \(e_p(s)=h_2(s)-\chi_p(s)\)。真实 one-error 扇区中，\(|a0\rangle\) 与 \(|0a\rangle\) 的相干产生严格信息下界；不是错误次数本身携带这项信息。

第19轮已经证明
\[
\boxed{\Lambda_C=2e_p(s_C)-\mathcal Q_C,\qquad\mathcal Q_C\ge0,}
\tag{R25}
\]
其中
\[
\mathcal Q_C=2I(W:B)+I(R:J)+2I(R:J\mid B)
+2I(J:E_{\bar C}\mid E_C)+2\delta_C^{\rm unc}.
\tag{R26}
\]
最后一项为互补信息不确定性余项，并非局部外部亏损。它保留非局部 bath 记录和全部参考。

利用 \(e_p\) 的凹性与几何停止，得到
\[
\mathcal C(\tau)=\kappa_{n,p}-\mathcal F_{n,p}(\tau),
\quad \kappa_{n,p}=\frac{2e_p(\pi_n)}{\pi_n},\quad \mathcal F_{n,p}\ge0.
\tag{R27}
\]
因此可用 \(a_n-a_{n-2}\le\kappa_{n,p}\)、\(b_n-b_{n-2}\le2\kappa_{n,p}\)，且 \(\kappa_{n,p}\le8h_2(1/4)<6.491\)。

### 6.3 共同背景已经精确消去，缺的是不同优化器之间的信用比较

对局部、联合精确最优根态，终端短块亏损为 \(D_L,D_J\ge0\)，
\[
\boxed{G_n-G_{n-2}=2(\mathcal F_L+D_L)-(\mathcal F_J+D_J).}
\tag{R28}
\]
它说明，只改进 pair bath 的 \(\chi_p\) 下界，不会自动控制 G：共同的 \(\kappa\) 已消去。局部和联合的 \(\mathcal F\) 各自非负，也不比较它们。

第19轮 B19.59—62 还给实际 transverse 条件项，说明合法局部后验集合只能支付无条件部分，不能免费支付以 \(B_1,E_1\) 为条件的量子项。第21轮把整段相容删除历史的内部重新优化改为终端亏损，但两个根优化器的历史仍然不同。

来源：第19轮 `physical/PROOFS.md` B19.21—48、B19.59—62，`renewal/PROOFS.md`；第21轮 selection 分支。

## 7 第23轮已有的共同支付和收益曲率

### 7.1 实际环境切割的逻辑价格

对同一真实 Stinespring 的环境投影切割，必须使用匹配的后验输入和匹配的分支互补信道。已有精确恒等式
\[
t_F(\rho)=\sum_jq_jt_{F_j}(\eta_j)-\mathcal P_F(\rho),
\quad
\boxed{\mathcal P_F=I(J:R)+2I(J:R\mid B)\ge0.}
\tag{R29}
\]
环境切割与同一固定信道的输入准备分解不同，不能混用两个 ensemble 公式。带内部量子条件时会出现两个价格之差，没有统一正号。

### 7.2 对一类真实记录，共同支付已经是定理

若 J 是实际 Pauli 字 P 的经典随机记录，令 \(\mathcal I=I(P:J)\)。第23轮通过乘积概率输运证明
\[
\mathbb E_j\sup_\rho|t_{\nu_j}(\rho)-t_w(\rho)|
\le C_{\rm flag}(n,\mathcal I),
\]
\[
C_{\rm flag}=2n\phi\!\left(\sqrt{\frac{\ln2\,\mathcal I}{2n}}\right),
\quad \phi(x)=h_2(\min(x,3/4))+\min(x,3/4)\log_2 3.
\tag{R30}
\]
连同分支局部重优化，
\[
\boxed{\mathbb E_j[a_j-t_{\nu_j}(\rho)]+\mathcal P_F(\rho)
\le\delta_F(\rho)+C_{\rm flag}(n,\mathcal I).}
\tag{R31}
\]
整个披露树只收一次 \(I(P:J)\)，不乘深度。\(\mathcal I=O(\log n)\) 时成本为 \(O(\sqrt n(\log n)^{3/2})\)，归一化后的 dyadic 尾有效可和。

这已实现“部分真实噪声记录的价格与外部重优化共同支付”。困难剩在量子相干切割及其余主体，不应重新把所有条件化成本笼统列为未解。

### 7.3 价格的正梯度和树预算已存在

\(\mathcal P\) 是非负凹函数。齐次延拓在忠实中心 \(\beta\) 的梯度满足
\[
\mathcal L_\beta\ge0,\qquad
\mathcal P(\rho)\le\operatorname{Tr}\rho\mathcal L_\beta,
\quad\operatorname{Tr}\beta\mathcal L_\beta=\mathcal P(\beta).
\tag{R32}
\]
真正相容的 instrument 树有
\[
\mathcal L_{{\rm tree},\beta}
=\sum_hK_h^\dagger\mathcal L_{h,\beta_h}K_h\ge0.
\tag{R33}
\]
因此正算子预算、无深度付费不是全新的待证思路。预算数值仍需物理控制，不能以未知容量亏损作为价格。

### 7.4 Gn 来自价格的联合曲率，而线性预算已能消去

定义凹价格的切平面余量
\[
\mathcal B_{\mathcal P}(\rho\Vert\beta)
=\operatorname{Tr}\rho\mathcal L_\beta-\mathcal P(\rho)\ge0.
\]
已有一个保留符号的 DPI 分解：
\[
\mathcal B_{\mathcal P}
=D_A+D_J-D_{BE'}+2(D_{BJ}-D_B)+2(D_{JE'}-D_{E'})\ge0.
\tag{R34}
\]
所有散度来自同一个相干切割等距。联合价格的曲率可以大于两个局部价格曲率之和；它能贡献联合收益，不能把它当成自动补偿的负项。

完整揭出 Pauli 字时，叶信道是等距，\(\mathcal P=2\ell\)。对 \(\beta=\tau_1\otimes\tau_2\)，边缘相同使仿射项消去，
\[
\mathcal B_{2\ell}(\tau\Vert\beta)=2\Delta\ell,
\quad
\boxed{g_n(\tau)=\mathcal B_{2\ell}(\tau\Vert\beta)-c-\delta_1-\delta_2.}
\tag{R35}
\]
这是第23轮已经对准主目标的结构：需要控制的是联合泄漏价格的额外曲率。写出该式本身不是新的上界。

来源：第23轮 `root/INTEGRATED_RESULTS.zh.md` O23.6—26b，conditioning、compensation、regret 分支原证明。

## 8 外部比较态与重优化哪些步骤已经有了

### 8.1 真输入准备只付一次输入 Holevo 信息

对同一固定 F 的 \(\beta=\sum_jq_j\sigma_j\)，第25轮再次完整核对
\[
\sum_jq_j\delta_F(\sigma_j)=\delta_F(\beta)+2\chi_B-2\chi_E-\chi_A,
\]
\[
\delta_F(\beta)-3\chi_A\le\sum_jq_j\delta_F(\sigma_j)
\le\delta_F(\beta)+\chi_A.
\tag{R36}
\]
联合净得分还满足
\[
g(\tau)=\sum_jq_jg(\sigma_j)+2\chi_B-2\chi_E-\chi_A
\le\max_jg(\sigma_j)+H(J).
\tag{R37}
\]
因而全局平坦化可以保留外部亏损，不必重新证明这个接口。

### 8.2 明确合法的改善操作已经存在

定义
\[
M_\beta=\log_2\beta+2K^{c\dagger}\log_2K^c\beta-2K^\dagger\log_2K\beta,
\qquad
\beta^+=\frac{2^{\log_2\beta+M_\beta}}{\operatorname{Tr}2^{\log_2\beta+M_\beta}}.
\]
相对熵展开与 Gibbs 变分给
\[
\boxed{0\le D(\beta\Vert\beta^+)\le t_K(\beta^+)-t_K(\beta)\le\delta_K(\beta).}
\tag{R38}
\]
多步改善之和可累计。第13轮还处理了支持取向的合法酉改善，第14轮给任意联合混态的规范纯化局部有限候选列表。

但这些改善不保证提取全部外部亏损。实际最大混合 singlet \(\omega_n=I/d_n\) 满足 \(M_{\omega_n}=t(\omega_n)I\)，所有确定性置换协变更新都固定它；其真实亏损却可线性大。第25轮证明，对 \(p\in[1/8,1/4)\)、偶数 \(n\ge128\)，
\[
\delta_K(\omega_n)>n/8.
\tag{R39}
\]
因此今后应研究有限谱变化或真正的比较态选择，不应再用驻定性残差小推出全局亏损小。

### 8.3 相容比较树的缺口传输已经有定理

第21轮对两根态经同一高效 instrument 树，证明相对熵的经典分支损失、量子 DPI 损失及终端散度精确求和。若 \(\rho\preceq q^{-1}\beta\)，外部亏损满足
\[
\mathbb E_Pd_h(\rho_h)\le q^{-1}\mathbb E_Rd_h(\beta_h)+q^{-1}h_2(q).
\tag{R40}
\]
这里 P、R 是两根态自己的真实路径分布。\(q^{-1}\) 不能免费删去；存在所需小终端亏损的实际比较树，仍未证明。

## 9 第25轮已经把剩余机制定位到有限检验带

### 9.1 全输入统一的有限带

取 \(F=K\otimes K\)、\(\beta=\tau_1\otimes\tau_2\)，定义
\[
E_\gamma(\rho\Vert\sigma)=\operatorname{Tr}(\rho-\gamma\sigma)_+,
\quad
H_\gamma=E_\gamma(\tau\Vert\beta)+2E_\gamma(F^c\tau\Vert F^c\beta)-2E_\gamma(F\tau\Vert F\beta),
\]
\[
\mathcal B_{n,\Gamma}(\tau)=\frac1{\ln2}\int_\Gamma^{\Gamma d_n^2}\frac{H_\gamma}{\gamma}d\gamma.
\tag{R41}
\]
第25轮证明，无需最小输入谱假设，
\[
\boxed{|\Xi(\tau)-\mathcal B_{n,\Gamma}(\tau)|
\le3\log_2\Gamma+\frac3{\ln2}+\frac3{2\Gamma\ln2}.}
\tag{R42}
\]
其中关键是乘积边缘的锐秩预算
\(J_\beta(\tau-\beta)\le(r_1r_2-1)/\ln2\)。\(\Gamma=n^c\) 时，表示误差到整个 dyadic 尾为显式 \(O(\log n/n)\)。

这定位了尚需控制的主体，未给出主体的消失上界。\(x=\log_2\gamma/n\) 将区间写到渐近 \([0,2]\)，只是精确坐标变换，不能宣称量子条件态 Gaussian 化。

### 9.2 实际加权核已给出非零的检验损失

令 \(R_{P,(b,i)}=(\sqrt{w_P}PV_n)_{bi}\)、\(C_n=R^\dagger R\)。则
\[
\operatorname{Tr}_BC_n=I_A,\quad C_n\succeq(2p/3)^nI,
\quad K^c(H)\simeq C_n^{1/2}(I_B\otimes H)C_n^{1/2}.
\tag{R43}
\]
同一真实输入铅笔 \(h_\gamma=\tau-\gamma\beta\) 的环境检验锥为 \(0\le M\le C_n\otimes C_n\)，Bob 检验锥为 \((K\otimes K)^\dagger[0,I]\)。必须比较这两族在同一正负似然子空间上的行为。

对单块 \(H=H_+-H_-\)，实际环境检验损失已有
\[
\boxed{\operatorname{Tr}H_+-\operatorname{Tr}[K^c(H)]_+
\ge\frac{\lVert(I\otimes\sqrt{H_+})C_n(I\otimes\sqrt{H_-})\rVert_1^2}
{\operatorname{Tr}H_++\operatorname{Tr}H_-}.}
\tag{R44}
\]
其 HS 质量恰由实际 \(\lambda_p^{2|P|}\) 和 \(V_n^\dagger PV_n\) 给出。这里已经有“权重相干导致信息损失”的物理定理；缺的是与同一联合输入的 Bob 收益、外部局部亏损之间的支付比较。

### 9.3 对数权重必须保留，先取差再估计

定义 bit 规范 RLD 与 BKM 之差
\[
\mathsf C_\omega(Y)=\frac1{\ln2}\operatorname{Tr}Y\omega^{-1}Y-J_\omega(Y)
=\frac1{2\ln2}\int_0^\infty\lVert[(\omega+uI)^{-1},Y]\rVert_2^2du.
\tag{R45}
\]
完整互补精确保留 RLD，所以
\[
\boxed{J_\omega(Y)-J_{K^c\omega}(K^cY)
=\mathsf C_{K^c\omega}(K^cY)-\mathsf C_\omega(Y)\ge0.}
\tag{R46}
\]
沿相关路径 \(\rho_s=\beta+s(\tau-\beta)\)，
\[
\Xi=\int_0^1(1-s)q_sds,
\quad q_s=3J_A-2J_B-2(\mathsf C_E-\mathsf C_A).
\tag{R47}
\]
这与第13轮的加权对数核、第23轮的价格曲率，是同一困难的相容表示。分别估计两个 \(\mathsf C\) 会丢掉真实消去；它们各自可发散，而差的积分可趋零。近最优输入也可以有指数大的单点曲率，因此不应要求逐点 Hessian 小。

来源：第25轮正文第2—9节、附录A、B.2、C、D；实际损失 (30)、模差 (26)、外部准备 (37)。

## 10 已求到尖锐的辅助界及其用途边界

### 10.1 singlet 支持算符的最优 HS 缩率

对 \(\lambda=1-4p/3\)，第25轮给精确值
\[
\inf_{0\ne X=\Pi_0X\Pi_0}
\frac{\lVert\mathcal N_p^{\otimes n}(X)\rVert_2^2}{\lVert X\rVert_2^2}
=\begin{cases}
(1+3\lambda^4)/4,&n=2,\\
\lambda^{6k},&n=4k,\ k\ge1,\\
\lambda^{6k+2}(3+\lambda^4)/4,&n=4k+2,\ k\ge1.
\end{cases}
\tag{R48}
\]
上下界由 Pauli 四元素轨道和明确4、6-spin witness 达到。该标量已经最优，仍指数弱。继续优化这一个全输入最坏标量，不会产生缺少的熵支付。

### 10.2 完整输入精确恢复的最优成功质量

第25轮将输入无关、带成功标记的完整互补精确恢复化为强对偶 SDP；它乘法且对子空间限制单调。实际四-spin 公式为
\[
\alpha_*(K_{4,p})=\frac{8p^2(16p^2-72p+63)}{81}.
\tag{R49}
\]
全偶数 n 有
\[
(4p/3)^n\le\alpha_*(K_{n,p})
\le[\alpha_*(K_{4,p})]^{\lfloor n/4\rfloor}.
\tag{R50}
\]
它排除常数或逆多项式成功率的完整精确恢复捷径，不排除近似或状态依赖恢复。最大似然阈值精确保留，也不意味着普通相对熵可恢复。

### 10.3 终端随机化已经有任意量子参考的精确工具

独立随机化报告研究完整 singlet 的共轭类平均，保留任意量子记忆。已给：均匀置换诱导的平均 diamond 误差首项 \(c_{\rm av}/n\)，\(c_{\rm av}=0.741489762309813\ldots\)；长循环类精确有限式及 \(\sqrt{8/\pi}\,n^{-3/2}\) 首项；\((n-3,3)\) 类有 \((6+o(1))/n^2\) 上界。后一项不宣称全共轭类最优。

第23轮还证明实际 rate-one Poisson swap walk 的全群混合界。它们已足够处理相应终端量子边界，不能用终端混合倒推之前累计的 signed 熵流很小。

来源：`Singlet_Class_Randomization_Sharp_20261023.md` 定理A—C；第23轮 O23.27—30。精细渐近是该独立报告的历史证明声明，本次未重跑其全部渐近数值检查。

## 11 第26轮对新机制提出的硬限制

### 11.1 记忆处理的无深度累计已闭合

对 \(C\to C'D\)，固定同一 A、K，令 \(L_X=I(X:D\mid C')\)。
\[
\boxed{T_K(A\mid C)-T_K(A\mid C')=L_A+2L_E-2L_B,}
\quad -L_A\le\Delta T\le3L_A.
\tag{R51}
\]
两端普适常数都最优。连续处理同一记忆，三个 L 分别望远镜求和；不自动覆盖变化块长、变化信道或独立最优态历史。

### 11.2 无损任意量子记忆提升被排除

full-Choi 信道的完整互补精确保留 RLD。稀有相干 qubit 记忆构造因此给固定混态边缘 \(\alpha\) 下
\[
\sup_{\substack{\omega_A=\alpha\\I(C:A)>0}}\frac{I(C:E)}{I(C:A)}=1.
\tag{R52}
\]
若 \(\alpha\) 是混态全局最优点，可取可分扩张使 \(T_K(A\mid C)>a(K)\)。这否定将单块最优性无损提升到任意量子记忆；不否定带第一块真实噪声和全部局部亏损的 G 目标。构造中互信息趋零，不能解释成环境获得宏观恢复速率。

### 11.3 双侧物理过程的精确剩余量

记真实过程中的 \(U=I(B_2:E_1\mid B_1)\)、\(V=I(E_2:B_1\mid E_1)\)。比较支路 \(\Lambda:A_1\to J\) 产生合法第二块条件输入，令 \(\bar\delta_2^\Lambda\) 为其平均外部亏损，\(\Gamma_\Lambda=L_A+2L_E-2L_B\)。已有
\[
\boxed{g_n(\tau)=\Gamma_\Lambda+2U-2V-\delta_1-\bar\delta_2^\Lambda.}
\tag{R53}
\]
它与 (R35)、(R41)—(R47) 描述同一净收益，分别突出条件过程、价格曲率和真实检验几何。三者不是三个独立待优化目标。

## 12 新方向的可复用链条与精确缺口

| 所需内容 | 已有结果 | 下一轮不应重复做的事 |
|---|---|---|
| 识别真实泄漏 | 第7轮参考敏感相干差与完整算子 Gram | 不再把环境总相干当泄漏 |
| 解释真实噪声继续作用 | 第15、16轮信息生产与重数 CPTP 增量 | 不再只求经典 spin 概率 |
| 同输入共同约束 | 第20轮正测度序 | 不把各曲线独立优化 |
| 一个真实相干变量的局部价格 | 第19轮 \(\Lambda_C=2e_p-\mathcal Q_C\) | 不只改善共同标量背景 |
| 部分记录加外部重优化共同支付 | 第23轮低信息 Pauli 记录定理 | 不把所有条件化支付都列为未解 |
| 合法局部比较与准备传输 | 第13、14、20、21、25轮 | 不以驻定性替代全局改善 |
| 核的实际损失 | 第25轮 trace-norm 检验损失、模修正差 | 不再压成最坏 HS 标量 |
| 只保留会贡献主导收益的部分 | 第25轮有限检验带及可和转移误差 | 不再处理无限阈值和无关端帽 |
| 量子边界终端 | 第23轮及独立随机化定理 | 不把主要算力继续投向终端混合 |
| 跨尺度主体 | 尚缺外部优化后的共同物理比较 | 不预设幂次、不把等价改写当上界 |

最值得继承的完整研究链是：

参考敏感误差相干决定泄漏；泄漏价格的联合曲率产生 G；真实带权核控制同一似然切口的信息损失；外部局部比较提取可用信用；最后才讨论这些净信用如何在不同尺度累计。

真正尚未建立的是：同一实际似然子空间上的跨块相干，如何同时约束环境检验损失、Bob 检验收益与可构造的局部外部改善。已有正性分别约束了这些对象，但没有建立它们在不同优化器之间的足够比较。若只是把这句话写成 \(\Xi\le\delta_1+\delta_2+h_n\)，仍是主问题本身；只有新增实际算子关系、比较操作或正余项分解，才算机制推进。

下一轮应先选定 (R35)、(R44)、(R46) 中同一个实际输入对与同一个带权核，检验是否能从一个产生联合收益的方向构造合法局部改善，或证明这类构造的明确障碍。其代价规模应从该构造推出，不预设为 \(n^\beta\)、对数或数值包络。

## 13 已证障碍的保留范围

| 已排除的桥梁 | 证据对象 | 不应扩大成的结论 |
|---|---|---|
| 改变纯化参考的全输入前缀次线性势 | 第3轮模板最佳常数为1 | 不排除固定完整参考、付费约化 |
| 单个对称 CV 块承载正线性率 | 维数、能量熵界 | 不排除固定内块重复和保留重数的 CV 工具 |
| 只由边缘得分覆盖全部子码 | 第12轮实际高秩 exact-KL 族 | 不否定合法外部局部比较 |
| 无权 HS/KL 缺陷直接替代熵 | 第7—9轮指数弱缺陷族 | 不排除保留白化与对数权重 |
| 精确误差代数中心分解全部困难 | 全压缩 Pauli 代数为全矩阵代数 | 不排除带权近似结构 |
| 固定边缘 BS 以次线性误差替换泄漏 | 第13轮所有正率近最优输入上广延差 | 不排除全部 Rényi/BKM 工具 |
| 近最优即小最坏滤波或小单点曲率 | 第17、25轮实际近最优构造 | 不排除积分、平滑和概率加权比较 |
| 分别累计局部与联合正 shuffle 损失 | 第21、22轮实际精确优化器上两者均广延 | 必须保留两者相对差 |
| 小出生层数消除高阶量子主体 | 第22轮满秩单层近原 G 的构造 | 不否定层内新的物理不等式 |
| 裸历史 Möbius 项绝对求和 | 第22轮实际 parity 指数绝对和 | 不排除真实权重先重求和 |
| 低信息旗标免费使实际信道可降解 | 第23轮明确 error-controlled 扩张有线性信息成本 | 不排除任意其他相干扩张 |
| 一个经典位就是简单量子切口 | 第23轮非局部二值切割诱导广延相关 | 必须保留 effect 几何与局部性 |
| 完整环境有统一小于1的量子 MI 收缩 | 第26轮固定混态边缘系数为1 | 不否定双侧亏损补偿 |

## 14 关键数值与有限证书的状态

### 14.1 真正改变原操作率区间的历史结果

均为总 Pauli 噪声 \(p=1/5\)：

| 阶段 | 严格下界 | 严格上界 |
|---|---:|---:|
| 第1轮 | \(2\times10^{-12}\) | \(0.10698\) |
| 第2轮以后保留 | \(7/187500000000\) | \(0.09719\) |

第2轮750-qubit 指定输入的后处理相干信息证书为
\[
I_c^{\rm cut}\in[2.8441940758018852,3.058662853527129]\times10^{-8}.
\]
其正下端经数据处理及外层编码给容量下界；其上端不是原信道相干信息的上界。上界由冻结的近似降解扩展见证认证，保守成本小于 \(0.097184391141471\)。这是历史严格证书，本次未重跑135个自旋扇区或扩展态区间计算。

### 14.2 小块与类定理

在 \(p=1/5\)，第4轮给 \(I_c(\rho,K_4)\le-S(\rho)/50\)；第5轮对 \(1\le k\le59\) 给 \(t(\rho,K_4^{\otimes k})\le-S(\rho)/140\)。第6轮60块最优 t 仅认证小于 \(1/50000\)，没有证明恰零。这些域是 \(A_4^{\otimes k}\)，不是完整 \(A_{4k}\)。完整 \(a_8=0\) 没有闭合。

第19轮全参数子区间结果为 \(a_4(p)=0\) 对 \(p\in[63/256,1/4)\)。不能将该区间外推为所有 p。

### 14.3 一个重要的实际增益检验来自第21轮

对任意固定混态模块 \(\alpha\)，hard parity 输入可使
\[
\liminf_{k\to\infty,\ k\text{ 偶数}}
[t_{K^{\otimes k}}(\widehat\tau_k)-kt_K(\alpha)]\ge1.
\tag{R54}
\]
若 \(\alpha\) 是正的 \(a_m\) 的精确最优态，存在显式偶数 \(k_*\)，满足
\[
a_{k_*m}>k_*a_m+1/2.
\tag{R55}
\]
所以正的最终率不会恰等于某个固定有限正块的 \(a_m/m\)。它不是指定 \(G_m>0\) 的证明，中间长度仍有完整 singlet 融合域差别；也没有给尾上界。这个真实构造应作为下一轮机制的正面饱和性检验，而不是继续只用抽象坏例子。

### 14.4 信息响应与第26轮核验

第20轮实际 \(K_4\) 完整参考证书给
\(I(R:B_1\mid B_{234})\) 从 \(p=1/1000\) 的约 \(0.0146035914\) 增至 \(p=1/100\) 的约 \(0.0984471992\)。它严格反驳将固定条件收缩用于同步噪声全部输出。

第26轮实际完整 \(K_4\) 七点计算是浮点诊断；独立物理 qubit 四个精确 p 的稀有记忆例子有有向区间正性证书。它们不认证新的 \(a_n,b_n,G_n\) 全局最优值。该轮全块长提升障碍由解析证明承担。

原始浮点扫描、整数 payload、严格区间上下端、验证脚本保留在各轮证书目录；没有完成的全局优化不升级为严格最优值。

## 15 逐轮中坚结论索引

| 轮次 | 保留的主要正面结果 | 当轮尚未闭合或范围限制 |
|---|---|---|
| 1 | 扩展态上界、CV comb 有限qubit下界、单次零与严格超加性 | 未 tight，扫描峰不是最优块长 |
| 2 | 八维环境上界、750-qubit下界、parent tradeoff 与方法成本界 | 零泄漏轴仍编码未知容量 |
| 3 | 无速率损失 singlet、真正互补重数核、固定泄漏惩罚 | 全输入前缀势有严格障碍 |
| 4 | 全输入 K4 零值、改进 singlet 正规形与融合 | 通用对数融合误差不成立 |
| 5 | 量子记忆二次滤波、K4 重复至59块零值 | 不覆盖完整大 singlet |
| 6 | 完整14维 K8 核、自旋 walk、高自旋结构 | 完整 a8 零值未证 |
| 7 | 全局谱平坦化、完整参考 Gram、相干差与多体泄漏 | 低阶隐私与范数小不控制完整熵 |
| 8 | Pauli 壳运输、中心壳归约、投影放大与谱见证 | 全码低成本覆盖未证 |
| 9 | 合法 decoder-aware 局部抽取、共同码几何、独立正性种子 | 边缘和 receiver-only 条件不足 |
| 10 | 一般p的增长 exact-KL 与熵控制正规形 | 不控制典型线性重量错误 |
| 11 | 真实环境 shadow/clone 曲线、实际码类局部支付 | 随机小子集证书可指数弱 |
| 12 | 外部局部支付例子、完整参考秩熵证书 | 边缘驱动全覆盖与精确中心捷径失败 |
| 13 | 谱清理、Gibbs与支持取向改善、完整对数权重核 | 一阶驻定不等于全局最优；BS 替换广延失真 |
| 14 | 权重熵运输、Gaussian count、普适有限局部候选 | 候选表示覆盖不等于得分覆盖 |
| 15 | 条件生产率、折叠 converse、近最优响应窗口 | 窗口内共同可实现性未闭合 |
| 16 | 重数 CPTP 噪声增量、旧自旋历史合并成本 | 内部高阶量子项仍待支付 |
| 17 | 外部量子条件泄漏界、Petz交换生成元、固定见证面积接口 | 内部因果条件和面积预算未闭合 |
| 18 | 32/64常数删除、同长度融合、信息量一致 Gaussian count | G 主体未知 |
| 19 | 8/16停止删除、真实 bath 信用、共同背景消去、Bayes 同谱桥 | 两个优化器的相对信用未比较 |
| 20 | 软中心修复、正响应核、同输入测度序、共同条件链累计 | 外部重优化后的测度比较未证 |
| 21 | 真比较树的亏损传输、实际 shuffle 积分、hard parity 增益 | 正损失分别广延，必须保留相对差 |
| 22 | newborn支撑核、shorted Choi、共同边界和历史分组 | 小图/少层不消除层内量子主体 |
| 23 | 切割价格、低信息记录共同支付、正梯度树、价格曲率、终端随机化 | 双块额外曲率支付仍开放 |
| 24 | 未找到单独保存的报告 | 不填入推测结果 |
| 25 | 有限检验带、真实测试锥、模交换子差、最优HS与精确恢复SDP | 真正 signed 带面积与外部局部信用未比较 |
| 26 | 无深度量子记忆处理公式、完整提升障碍、双侧条件净收益 | 仍无实际 G 有效消失尾 |

## 16 下一轮开始前应冻结的研究要求

第一，沿用真实算子值 Gram 和参考敏感相干差，不回到无参考相干、低阶枚举器或全输入最坏范数。

第二，将已知价格曲率、模修正差和有限检验带视为同一净收益的三种表示，选择其中能产生新比较操作的一种；不并行优化彼此不相容的辅助量。

第三，局部比较必须给实际输入构造或同源正性证书。Gibbs改善、平坦化与低信息旗标传输已有，不能再用它们的存在性代替“改善足够大”的新证明。

第四，保留完整量子边界、稀有分支权重和支撑面外项。任意量子记忆无损提升已被排除；近最优性也不保证最坏条件数、单点曲率或原始跨块相关都小。

第五，跨尺度必须在取最优之后仍合法。一条相容历史的预算不自动上界各尺度独立最大值的和。不能以未知 \(T_G\)、\(nQ-a_n\) 或比较态中重新包含的 G 作为显式代价。

第六，新机制的验收是：解释实际噪声中某种产生联合收益的误差关系，并证明同一关系迫使一个可核查的代价或可回收信用出现。尾部形式应从这个关系及其累计推导出来。若只得到精确重写、数值包络或某一特殊码族的经验规律，仍不能记为有效尾界的闭合。

本次复核的结论是：已有研究已经提供了相当完整的物理对象、合法操作和若干真正的支付定理。下一轮的任务是接通其中缺失的比较，而不是重新命名这些对象，也不是先决定它们应该以多快的速度趋零。
