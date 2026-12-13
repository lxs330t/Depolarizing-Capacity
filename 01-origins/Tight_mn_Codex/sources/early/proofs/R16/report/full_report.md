# 本轮结论与符号导航

**最终 tight sup(m/n) 尚未闭合。本轮得到的主要正面结果，是一条保留完整量子参考的真实信息 reduction：一次完整物理噪声增量的信息损失，等于实际非交换重数通道的平均损失，加上至多 log_2(n/2+1) 的旧自旋历史合并成本。** 这一结论已经接回上一轮的近最优响应窗口；不依赖重建指数大条件态，也没有将重数当成经典标签。

本报告包含四路完整推导、主控连续近似证明、精确有理区间证书与独立交叉审查。所有结论均按适用范围陈述；没有新容量数值、最终有效联合增益尾或最强上界纪录的主张。

本轮冻结的操作接口为单向 LOCC：Alice 可以向 Bob 发送经典消息，协议从 n 份噪声 EPR 状态提取 m_n 份近似理想 EPR，误差随 n 趋零，比较渐近速率。对应 Pauli 模型的资源态为
\[
\rho_p=(\mathrm{id}\otimes\mathcal N_p)(|\Phi_2\rangle\langle\Phi_2|).
\]
R(p)=D_to(rho_p)=Q(N_p)=lim a_n/n 是本项目继承的容量／singlet 归约接口；其中 singlet 特定极限没有在本轮重证。下述有限信息恒等式和实际量子通道构造本身不依赖该极限，只有将近最优序列和最终操作速率联系时才使用它。

## 统一对象

| 符号 | 定义 |
|--|--|
| p | 总非恒等 Pauli 概率，任意紧区间 I 严格包含于(0,1/4) |
| N_p | (1-p)id+(p/3)sum_a Ad_sigma_a |
| A_n,V_n,K_(n,p) | 完整 singlet 重数空间 M_(n,0)、物理嵌入、真实退极化信道 |
| R,B,E | 完整输入纯化、接收端、真实完整互补 |
| t | 2Ic-S=S-2I(R:E) |
| a_n,b_n,G_n | 单块最优、A_n tensor A_n 联合最优、b_n-2a_n |
| s,q | s=-ln(1-4p/3)，q=f(p) 为真实 Bell 折叠噪声 |
| gamma_j,beta_(k|j),Lambda_(k<-j) | 自旋分布、独立于输入的跃迁概率、条件重数 CPTP 通道 |
| L_h,M_h | 重数内部条件信息损失、合并旧标签的条件信息损失 |

各分支保留自己的局部符号，进入章节时重新定义。例如 A 的 H(s,t) 是环境跨块互信息，B 的 H_p 是互补约化缺陷，均不与生成元混用。所有 entropy/log 以 bit 计；ln 和指数时间用自然对数。

## 最值得先读的四个结果

第一，真实噪声在 Schur 分解后闭合为一个 quantum instrument：自旋标签服从精确 birth-death 链，全部非交换重数由 CPTP 跃迁通道承载。每一步概率与逻辑输入及其参考无关。它比静态精确表示更强，因为能够预测“继续增加真实噪声”时发生什么。

第二，对满足实际分支结构的任意外部量子 Y,C，
\[
I(Y:B_s|C)-I(Y:B_{s+h}|C)=\mathcal L_h(Y|C)+\mathcal M_h(Y|C),
\]
\[
\mathcal L_h\ge0,\qquad0\le\mathcal M_h\le\log_2(n/2+1).
\]
两项都有完整数学定义和证明。一个整个窗口可以一次处理，无需无限分步付费。历史标签只是辅助记账，其遗忘成本明确保留。

第三，上述结果将上一轮的近最优窗口转为实际重数核上的精确比较：对 q=f(p)，
\[
2S-2\ell_p+C_p-\log_2(n/2+1)
\le\mathcal L_{p\to q}(R)
\le2S-2\ell_p+C_p.
\]
沿原近最优序列，该内部损失除以 n 趋于2Q。这是必要结构的加强，不是独立求出了未知 Q。

第四，自旋标签的连续化有了显式有限误差：其精确随机游走公式推出，满足指定正则性的平滑标量观测在 J/sqrt(n) 上可由三维 Gaussian 半径替代，误差为显式 O(n^-1/2)。平方半径生成元也有包括零边界的显式误差。此定理未近似重数算子核或条件熵。

## 跨块机制与真实剩余缺口

两块分别加噪时，Bob 互信息和完整 R 条件下的 Bob 互信息各自产生一个正二维响应测度；环境相关产生第三个正测度。三者总质量都等于输入跨块相关。完整参考信息的响应是其中两个正测度的差，实际 A4 tensor A4 的精确证书证实其混合符号没有统一正负。

真正联合近最优不推出边缘分别近最优。局部泄漏的精确分解把差额定位为环境间相关及跨块条件相关。最后需要证明：实际非交换重数通道怎样限制这些内部信息，并让合法外部局部重优化支付联合收益。当前没有得到所需的有效次线性 r_I(n,eta)。

完整融合域的技术接口已经重新证明：显式 shifted length 下，融合余项常数从继承的27降至9，长度偏移常数从5降至3，归一化技术尾系数从37降至15。这改善已知技术误差，不控制未知的物理联合增益。

## 不能误用的结论

* 原近最优输入可具有零泄漏率而整体 R:E 迹距离趋于1；D 给出真实模型内的解析家族。
* coherent information 的 Hadamard 强可加性不能推出本目标 t 的可加性；C 给出五 qubit、完整参考、有限有理区间证书。
* 任何对所有 singlet 输入统一成立的完整块 replacement 比较，都有指数小系数的严格上限；它不能提供所需的块长统一常数。
* 自旋标签的 Gaussian 极限不意味着重数通道是 Gaussian；普通 ensemble 最优性条件也不意味着量子参考下的 complete 信道序。

## 阅读路线

主控 M1-M13 给出完整逻辑接口；V1-V10 给受控 CV 证明；R1-R10 明确有限最优性与量子条件缺口。A 给三种二维测度和局部参考变化；B 给实际 quantum instrument、信息损失约化和全输入比较障碍；C 给有效技术归约和方法反例；D 给独立证明与真实模型证书。最后列明一手文献的实际阅读范围，并附继承的局部响应基础证明。


\clearpage

# 主控整合：从响应窗口到真实重数量子过程

## M1. 原始目标和本轮状态

令 p 为总非恒等 Pauli 概率，p 位于任意声明的紧区间 I 内，I 严格包含于(0,1/4)。偶数 n，完整 singlet 空间 A_n=M_(n,0)，实际信道 K_(n,p)=N_p^tensor n Ad_Vn。始终使用完整输入纯化 R 与真实完整互补 E。定义
\[
t_{n,p}(\tau)=2I_c(\tau,K_{n,p})-S(\tau)=S(\tau)-2I(R:E),
\quad a_n=\max_\tau t_{n,p},
\]
\[
b_n=\max_{\tau\in\mathcal S(A_n\otimes A_n)}t_{K_{n,p}^{\otimes2}}(\tau),
\quad\mathcal G_n=b_n-2a_n.
\tag{M1}
\]
最终 tight sup(m/n) 仍 OPEN。继承的操作归约 R(p)=Q(N_p)=lim a_n/n 不是本轮新证明；未知误差 nQ-a_n=o(n) 没有被当成有效尾。所有新有限恒等式先在合法实际状态上证明，再说明其极限用途。

## M2. 三种二维正信息响应

对固定输入 tau_12 和完整纯化 R，让两块分别经历真实噪声时间 s,t。定义 M=I(B1:B2)、M_R=I(B1:B2|R)、H=I(E1:E2)，c=I(A1:A2)。A 的全量词证明给出三个正有限测度，三者总质量均为 c：
\[
M(s,t)=\mu_B((s,\infty)\times(t,\infty)),\quad
M_R(s,t)=\mu_{B|R}((s,\infty)\times(t,\infty)),
\]
\[
H(s,t)=\mu_E((0,s]\times(0,t]).
\tag{M2}
\]
正矩形质量恰是新噪声 bath 的 CMI：Delta1Delta2 I(X1:X2|C)=I(F1:F2|CB1B2)。完整参考 F(s,t)=I(R:B1B2) 的混合响应则为 mu_(B|R)-mu_B。它不是正测度；D 的实际 A4 tensor A4 例子严格证实两种符号都出现。

设 q=f(p)，s_p=s(p)，s_q=s(q)，C_(u,v)=I(R:discarded Bell halves|kept halves)。真实互补折叠给精确限制
\[
[\mu_{B|R}-\mu_B]((s_p,s_q]^2)=C_{p,q}-C_{p,p}\ge-\ell_{p,p}.
\tag{M3}
\]
所以原联合近最优输入在整个折叠方窗上满足渐近非负的有符号面积约束；没有得到逐点正号。

## M3. 真实 K_n 的闭合对象是带量子重数的自旋过程

输出 Schur 分支满足
\[
K_{n,p}(\tau)=\bigoplus_j\gamma_j(p)\frac{I_{H_j}}{2j+1}\otimes\Phi_{j,p}(\tau),
\tag{M4}
\]
gamma_j 与输入、其参考完全无关。但所有 Phi_j 使用同一个输入 tau，不能分别优化。

B 证明了比静态 M4 更强的动态结构：一个实际噪声增量 h 作用在分支 j 时，进入 k 的概率 beta_(k|j)(h) 与逻辑输入无关，且条件重数变换 Lambda^h_(k<-j) 是 CPTP。它们满足精确 quantum-instrument composition；beta 为自主 birth-death semigroup，而不是给归一化 Phi_j(s) 强加 semigroup。

对 j>=1，其速率为
\[
r_+(j)=\frac{(n/2-j)(2j+3)}{2(2j+1)},\quad
r_-(j)=\frac{(n/2+j+1)(2j-1)}{2(2j+1)};
\tag{M5}
\]
r_-(0)=0，r_+(0)=3n/4。全部指数大、非交换重数均保留。

这给“函数-表示-算子”一个直接物理对象：矩阵值函数 X_j(s)=gamma_j(s)Phi_(j,s)(tau)，在 direct-sum 重数代数上按实际 CP transition 演化。其 trace 部分闭合为经典自旋过程，量子信息位于矩阵内容中。

## M4. 任意量子条件系统下，一次完整噪声增量只需对标签历史付对数成本

设 \(Y,C\) 是任意外部量子系统，且 \(\rho_{CYB}\) 是实际 singlet 信道的联合输出，因而具有 B 的 O43 中的完整 direct-sum 形状：carrier 已与 \(CY\)、重数解耦，旧 spin 旗标 \(J\) 与 \(CY\) 精确独立。仅对任意抽象态假设标签独立还不够。对上述实际输出，B 的精确分解为
\[
I(Y:B_s|C)-I(Y:B_{s+h}|C)=\mathcal L_h(Y|C)+\mathcal M_h(Y|C),
\tag{M6}
\]
\[
\mathcal L_h=\sum_{j,k}\gamma_j\beta_{k|j}
[I(Y:M_j|C)-I(Y:M_k|C)_{\Lambda_{k\leftarrow j}}]\ge0,
\]
\[
\mathcal M_h=I(Y:J|CKM_k),\qquad
0\le\mathcal M_h\le H(J|K)\le\log_2(n/2+1).
\tag{M7}
\]
M6/M7 对完整参考和任意大条件记忆一致。辅助旧旗标仅用于计算，丢弃它的真实代价由 M7 明确支付，不作为免费 LOCC 资源。

因此有已证明的有限比较
\[
\boxed{\mathcal L_h\le I(Y:B_s|C)-I(Y:B_{s+h}|C)
\le\mathcal L_h+\log_2(n/2+1).}
\tag{M8}
\]
这是一条真正有用的信息 reduction：把完整物理噪声区间的条件信息差，转为实际重数 transition channels 的平均损失，误差对参考维数无关且仅为 O(log n)。它仍保留完整量子重数，不是低维态模拟。

## M5. 上一轮近最优响应窗口现在可接到明确的量子核上

对一个固定 singlet 输入 \(\tau\)，令 \(q=f(p)\)、\(h=s(q)-s(p)\)，并在 M6 取 \(Y=R\)、\(C\) 为空。上一轮精确恒等式是
\[
I(R:B_p)-I(R:B_q)=2S(\tau)-2\ell_p+C_p.
\]
结合 M8，得到无需极限的
\[
\boxed{
2S-2\ell_p+C_p-\log_2(n/2+1)
\le\mathcal L_{p\to q}(R)
\le2S-2\ell_p+C_p.
}
\tag{M9}
\]
若 \(\tau_n\) 是原问题的 \(o(n)\)-近最优序列，则 \(S/n\to Q\)、\(\ell_p/n\to0\)、\(C_p/n\to0\)，所以
\[
\boxed{\mathcal L_{p\to f(p)}(R)/n\longrightarrow2Q(N_p).}
\tag{M10}
\]
于是上一轮的宏观响应窗口不再只描述一个标量曲线：其主导信息流，精确到零 rate 的 O(log n) 历史成本，发生在已定义的非交换重数 transition kernels 上。这仍是必要结构，不是独立求出了右端 Q。

## M6. 两参数折叠限制也可转入实际重数比较

对 \(\tau_{12}\)，先固定第二块的噪声 \(v\)。在第一块从 \(p\) 增至 \(q\) 时，
\[
F(p,v)-F(q,v)
=I(R:B_1(p)|B_2(v))-I(R:B_1(q)|B_2(v)).
\]
M6 可取 \(Y=R\)、\(C=B_2(v)\)。记其内部损失为 \(L(v)\)、历史项为 \(M(v)\)。则
\[
F(p,p)-F(q,p)-F(p,q)+F(q,q)
=L(p)-L(q)+M(p)-M(q).
\]
两项 \(M(v)\) 均在同一个区间 \([0,\log_2(n/2+1)]\)，故
\[
\boxed{|[L(p)-L(q)]-[C_{p,q}-C_{p,p}]|
\le\log_2(n/2+1).}
\tag{M11}
\]
尤其 \(L(p)-L(q)\ge-\ell_{p,p}-\log_2(n/2+1)\)。这将有符号二维窗口约束连接到明确的实际 CPTP 重数核，而不是未经定义的连续类比。它没有证明 \(L(v)\) 的逐点单调或最优化增益有次线性尾。

## M7. CV 化的正面结果与其边界

D 给出实际全输入统一标签分布：若 W 为 n/2 个独立 ternary 变量之和，Pr(Z=+-1)=(1-e^-2s)/4，则 gamma_j=(2j+1)[Pr(W=j)-Pr(W=j+1)]。主控由离散分部求和与 Lindeberg 替换证明，对满足指定 C4 正则性的平滑标量 phi，
\[
|E\phi(J_n/\sqrt n)-E\phi(\|G_v\|)|\le C_\phi(v)/\sqrt n,
\quad v=(1-e^{-2s})/4,
\tag{M12}
\]
其中 G_v 为三维每坐标方差 v 的 Gaussian，常数全部显式，见 CONTROLLED_SPIN_CV.md V8。平方半径 generator 逼近也给出包括零边界的显式误差。

CV 化目前严格覆盖标签的平滑观测；没有证明重数量子核或条件熵对缩放标签具有统一正则性。M8 则直接保留这些量子核，并以任意量子条件系统成立的熵恒等式处理它们。两条工具互补，不能将标签的 Gaussian 结构误报为全信道 Gaussian 最优性。

## M8. 对最终 tight bound 的准确影响

已闭合的技术接口是 C 的完整 shifted fusion：对偶数 L>=8192，存在显式 m(L)，
\[
a_L\le2a_{m(L)}+\mathcal G_{m(L)}+9\sqrt{L\log_2(L+1)},
\quad L/2\le m(L)\le L/2+3\sqrt{L\log_2(L+1)}<3L/4.
\tag{M13}
\]
因此完整融合域没有被忽略；已知归一化技术尾系数由37降至15。这是技术误差改进，不是容量上界的新纪录。

新建立的信息 reduction M8/M11 将实际多体噪声响应精确地定位到 quantum multiplicity transitions。尚缺的是：利用有限近最优性，证明这些量子条件损失与合法局部重新优化之间的有效比较。C 的噪声平均到逐点定理和缓冲噪声推论表明，只要得到相应实际物理估计，就可以进入显式 fusion 尾；该估计本轮未得到。

因此本轮没有数值缩小最终容量上下界，也没有证明候选 r_I(n,eta) 次线性。它新增的是：真实闭合的量子-经典动力学对象、有限 O(log n) 条件信息约化、与先前窗口相接的实际算子核，以及有显式误差的标签 CV 极限。

## M9. 下一条可检验的核心命题

下一阶段应直接针对 M6 中真实 Lambda_(k<-j)，在全部原近最优输入和完整量子条件系统上，证明一种能支付外部局部重优化的比较。允许一次有限噪声缓冲；误差必须显式且可累计。不能以 I(R:E)=o(n) 推出整体 trace decoupling（D 已给原近最优类内的严格障碍），也不能仅凭 Hadamard/Ic 可加性推 t 可加性（C 已给五 qubit 严格有限反例）。

研究重点因此是实际 noncommuting transition kernel 的条件信息不等式，而不是继续细化标签分布或给一般响应曲线再加抽象参数。


\clearpage

# 主控：真实自旋过程的受控连续结构

本节只把实际总自旋标签连续化。所有非交换重数通道仍保留，未证明它们可替换成 Gaussian bosonic 通道，也未给出最终有效联合增益尾。生成元速率由 B 的 shared-rest-spin 推导并由 D 独立核查；精确标签分布由 D 的集体 character 推导。

## V1. 实际有限链与精确矩

偶数 \(n\)，初始完整 singlet，真实噪声时间 \(s=-\ln(1-4p/3)\)。令 \(J_n(s)\) 为 Bob 输出的总 spin 标签。该分布与全部逻辑输入及其参考无关。其跳跃速率为
\[
r_+(j)=\frac{(n/2-j)(2j+3)}{2(2j+1)},\qquad
r_-(j)=\frac{(n/2+j+1)(2j-1)}{2(2j+1)}\ (j\ge1),
\tag{V1}
\]
其中 r_-(0)=0，r_+(0)=3n/4，r_+(n/2)=0。置
\[
Y_n=J_n(J_n+1)/n.
\]
正跳与负跳的 Y 增量分别为 2(j+1)/n 和 -2j/n。直接代入 V1（包括 j=0 单独验证）给
\[
\sum_{\pm}r_\pm\Delta_\pm=\frac32-2Y_n,
\quad
\sum_{\pm}r_\pm\Delta_\pm^2=2(1-3/n)Y_n+3/n.
\tag{V2}
\]
故
\[
\mathbb E Y_n(s)=\frac34(1-e^{-2s}),
\tag{V3}
\]
\[
\mathbb E Y_n(s)^2=
\left(\frac{15}{16}-\frac9{8n}\right)(1-e^{-2s})^2
+\frac3{4n}(1-e^{-4s}).
\tag{V4}
\]
证明 V4：对 f(y)=y^2，有限链生成元为
\(\mathscr L_nf=-4y^2+(5-6/n)y+3/n\)。代入 V3 解线性 ODE，初值为0。

## V2. 包括零边界的显式 generator 误差

对 f 三次连续可微，考察网格点 y=j(j+1)/n<=M，Taylor 的积分余项给
\[
\mathscr L_nf(y)
=\left(\frac32-2y\right)f'(y)
+\left[(1-3/n)y+\frac3{2n}\right]f''(y)+\mathcal R_n.
\]
因为 |Delta|<=2sqrt(M/n)+2/n，
\[
|\mathcal R_n|\le\frac{\|f'''\|}{6}
\left(2\sqrt{M/n}+2/n\right)(2M+3/n).
\]
因此对极限形式
\[
\mathscr L f(y)=\left(\frac32-2y\right)f'(y)+y f''(y),
\tag{V5}
\]
有可计算的局部一致误差
\[
\boxed{
|\mathscr L_nf-\mathscr L f|
\le\frac{3M+3/2}{n}\|f''\|
+\frac{(2\sqrt{M/n}+2/n)(2M+3/n)}6\|f'''\|.
}
\tag{V6}
\]
范数取在包含相关网格跃迁的区间上。V6 包括 j=0，不把径向坐标的奇异漂移错误地代入零边界。它是 generator 层面的定理，不单独宣称全路径或熵流已近似。

V5 正是三个独立 OU 坐标
\(dG_a=-G_a ds+2^{-1/2}dW_a\) 的平方半径 Y=sum_a G_a^2 的 generator；Ito 公式直接给漂移3/2-2Y与二次变差2Y。这是精确的极限算子识别。

## V3. 精确标签分布的随机游走表达

令 \(\lambda=e^{-s}\)、\(v=(1-\lambda^2)/4\)、\(m=n/2\)。取独立同分布变量
\[
\Pr(Z_i=1)=\Pr(Z_i=-1)=v,\qquad\Pr(Z_i=0)=1-2v,
\]
令 \(W=\sum_{i=1}^m Z_i\)、\(P_j=\Pr(W=j)\)。D 的全输入 character 证明给
\[
\boxed{\gamma_j(s)=(2j+1)(P_j-P_{j+1}),\quad 0\le j\le m.}
\tag{V7}
\]
具体证明见 D：singlet 上全部 computational amplitudes 的 \(J_z\) 为0，故集体 character 的实际期望为
\((\cos^2\theta+\lambda^2\sin^2\theta)^{n/2}\)；比较 SU(2) character 的 Fourier 系数可得 V7。不能将此公式解释成整个量子输出是经典随机游走。

## V4. 一个具有显式误差的真正 Gaussian/CV 近似

设 \(\phi:[0,\infty)\to\mathbb R\) 四次连续可微，\(\phi'(0)=\phi'''(0)=0\)，并令
\[
\psi(x)=\phi(|x|)+|x|\phi'(|x|).
\]
以下范数均为一致范数。要求 \(\|\phi'\|\)、\(\|\phi''\|\) 与 \(\|\psi'''\|\) 有限，例如满足上述零点条件的平滑紧支撑函数。\(\psi\) 在整个实轴上三次连续可微。

令 \(G_v\) 是三维独立中心 Gaussian 向量，每坐标方差 \(v\)。则对每个 \(n\)、\(s>0\)，
\[
\boxed{
\begin{aligned}
\left|\mathbb E\phi(J_n(s)/\sqrt n)-\mathbb E\phi(\|G_v\|)\right|
\le{}&\frac{\|\phi'\|+\sqrt v\|\phi''\|}{2\sqrt n}\\
&+\frac{v+4v^{3/2}/\sqrt\pi}{6\sqrt n}\|\psi'''\|.
\end{aligned}}
\tag{V8}
\]

证明分三步。

第一步：离散分部求和。取 \(h=1/\sqrt n\)，V7 与 \(P_j=P_{-j}\) 给
\[
\mathbb E\phi(Jh)=P_0\phi(0)+\sum_{j\ge1}P_j[(2j+1)\phi(jh)-(2j-1)\phi((j-1)h)].
\]
而
\[
\mathbb E\psi(Wh)=P_0\phi(0)+2\sum_{j\ge1}P_j[\phi(jh)+jh\phi'(jh)].
\]
Taylor 界
\(|\phi(x)-\phi(x-h)-h\phi'(x)|\le h^2||\phi''||/2\)
给两者差的绝对值至多
\[
h\sum_{j\ge1}P_j[\|\phi'\|+jh\|\phi''\|]
\le\frac h2[\|\phi'\|+\sqrt v\|\phi''\|],
\tag{V9}
\]
这里 \(\operatorname{Var}(Wh)=v\)，使用 Cauchy-Schwarz。

第二步：自包含 Lindeberg 替换。以独立 Gaussian \(G_i\sim\mathcal N(0,2v)\) 逐个替换 \(Z_i\)。两个变量均值0、方差 \(2v\)，在任意固定其余和的三阶 Taylor 展开中，0、1、2阶项完全抵消。故
\[
|E\psi(Wh)-E\psi(Z)|
\le\frac{\|\psi'''\|}{6n^{3/2}}\sum_{i=1}^{n/2}(E|Z_i|^3+E|G_i|^3),
\]
其中 \(Z\sim\mathcal N(0,v)\)。因为
\(\mathbb E|Z_i|^3=2v\)、\(\mathbb E|G_i|^3=8v^{3/2}/\sqrt\pi\)，右侧正是 V8 第二项。

第三步：Gaussian 分部积分。对 \(Z\sim\mathcal N(0,v)\)，
\[
E[|Z|\phi'(|Z|)]=E[(Z^2/v-1)\phi(|Z|)],
\]
故 \(\mathbb E\psi(Z)=\mathbb E[(Z^2/v)\phi(|Z|)]\)，恰为三维 Gaussian 半径的期望。边界项由 Gaussian 衰减和上述有界导数条件消失；也可先对紧支撑函数证明再截断。结合 V9 得 V8。

三维半径的密度为
\[
f_v(x)=\sqrt{2/\pi}\,x^2v^{-3/2}e^{-x^2/(2v)},\qquad x\ge0.
\tag{V10}
\]
这给出真实 singlet 输出 spin 标签的、全部输入一致的 O(n^-1/2) 平滑标量观测近似，非仅中心极限定理类比。

![真实自旋标签的离散概率除以网格宽度，与三维 Gaussian 半径密度的比较。图中仅作浮点可视化；全量词误差由 V8 的解析证明承担。不表示容量、最优码曲线或重数信道的 Gaussian 近似。](assets/actual_spin_cv.png){width=95%}

## V5. CV 方法仍需跨越的量子桥梁

V8 控制的是指定平滑标量测试 phi；它没有控制重数分支随 j 改变的量子核，也不保证条件熵作为 j 的函数具有一致导数界。实际增噪具有 B 的 CPTP transition instrument，信息差为“重数通道内部损失 + 合并旧历史损失”两项非负量。要推进 tight bound，需在完整量子参考下估计这些量或其与局部重新优化的组合。

若将来证明相应 operator-valued/conditional observable 对缩放标签具有所需的一致平滑性，V8 的技术可以成为带误差的连续转换；当前不能把这项未证明正则性藏进 Gaussian 最优性假设中。由此本轮 CV 化有了一个严格可用的底座，同时准确指出仍须保留的指数大非交换结构。


\clearpage

# 主控：有限近最优性、可区分性平衡与量子条件缺口

本文给出可核查的有限块条件，供本轮二维响应机制使用。它重用第十三轮的相对熵余项和混合恒等式，不把旧公式重新计为突破。新接口在于把有限近最优输入必须通过的全部经典 ensemble 检验，与跨块 reduction 所要求的量子条件比较明确区分。最终有效联合增益界仍未证明。

## R1. 对象与支持

设有限维信道 \(K:A\to B\)，真实互补 \(K^c:A\to E\)，所有熵以 bit 计。
\[
t_K(\tau)=2S(K\tau)-2S(K^c\tau)-S(\tau),\qquad a(K)=\max_\tau t_K(\tau).
\tag{R1}
\]
物理对象为 \(K_{n,p}\) 或 \(K_{n,p}^{\otimes2}\)，使用相应的完整合法输入域。令 \(P=\operatorname{supp}\tau\)。若 \(\sigma\in\mathcal S(P)\)，则有限维正定性给 \(\sigma\preceq c\tau\) 对某个有限 \(c\)，故 \(K\sigma\preceq cK\tau\)、互补亦然。因此所有下述相对熵有限；对数仅在其支撑上取值。

## R2. 任意 ensemble 的精确平衡

取任意有限 ensemble \(\tau=\sum_xr_x\sigma_x\)，令 \(X\) 为数学上的经典标签，不向物理协议发送它。记
\[
\chi_A=I(X:A),\qquad \chi_B=I(X:B),\qquad \chi_E=I(X:E).
\]
从 \(S(\tau)=\sum_xr_xS(\sigma_x)+\chi_A\)，及两个输出的同一恒等式，逐项相减得到
\[
\boxed{t_K(\tau)-\sum_xr_xt_K(\sigma_x)=2\chi_B-2\chi_E-\chi_A.}
\tag{R2}
\]
若 \(a(K)-t_K(\tau)\le\varepsilon\)，则每个 \(t_K(\sigma_x)\le a(K)\)，所以
\[
\boxed{\chi_A+2\chi_E\le2\chi_B+\varepsilon.}
\tag{R3}
\]
这对任何秩、任何 ensemble 都成立，没有最小特征值或未知容量误差。注意方向：它只给一个特定 ensemble 的平均得分不能超过当前得分太多，不能据此自动控制外部单块最优值。

## R3. 精确最大点的单态相对熵检验

定义在 \(P\) 上的梯度
\[
H_\tau=P\{\log\tau-2K^*(\log K\tau)+2(K^c)^*(\log K^c\tau)\}P.
\tag{R4}
\]
利用 \(S(\sigma)-S(\tau)=-\operatorname{Tr}(\sigma-\tau)\log\tau-D(\sigma\Vert\tau)\)，分别展开三个熵，得
\[
\begin{aligned}
t_K(\sigma)-t_K(\tau)
={}&\operatorname{Tr}(\sigma-\tau)H_\tau+D(\sigma\Vert\tau)\\
&-2D(K\sigma\Vert K\tau)+2D(K^c\sigma\Vert K^c\tau).
\end{aligned}
\tag{R5}
\]
若 \(\tau\) 是全局最大点，则在 \(P\) 上正定。任意无迹 Hermitian 方向 \(X=PXP\) 的正负充分小扰动均合法，所以一阶导数为零，\(H_\tau=\lambda P\)。又
\(\operatorname{Tr}\tau H_\tau=t_K(\tau)\)，故 \(\lambda=t_K(\tau)\)。将其代入 R5 并用最大性，得
\[
\boxed{D(\sigma\Vert\tau)+2D(K^c\sigma\Vert K^c\tau)\le2D(K\sigma\Vert K\tau),\quad\sigma\in\mathcal S(P).}
\tag{R6}
\]
由输入到 Bob 的 DPI，还得到
\[
D(K^c\sigma\Vert K^c\tau)\le\tfrac12D(\sigma\Vert\tau),\qquad
D(K\sigma\Vert K\tau)\ge\tfrac12D(\sigma\Vert\tau)+D(K^c\sigma\Vert K^c\tau).
\tag{R7}
\]
其意义是：在一个实际最优输入的支持内，所有相对于该输入的可区分性方向，都必须由 Bob 保留至少一半，同时扣除环境取得的部分。R6 只针对固定参考 \(\tau\)；不能把它提升为任意参考态对的全局信道序，更不能把参考系统自动量子化。

## R4. 加权 BKM 算子形式

定义自然对数 BKM 二次型
\[
g_\omega(Y)=\operatorname{Tr}Y\int_0^\infty(\omega+zI)^{-1}Y(\omega+zI)^{-1}\,dz.
\]
固定支撑上，\(S''(\omega;Y)=-g_\omega(Y)/\ln2\)。因此最大点的二阶必要条件为
\[
\boxed{2g_{K\tau}(KX)-2g_{K^c\tau}(K^cX)\ge g_\tau(X),\quad X=X^*,\ \operatorname{Tr}X=0,\ X=PXP.}
\tag{R8}
\]
真实 Pauli 互补的每个矩阵元为
\[
[K_{n,p}^c(X)]_{P,Q}=\sqrt{w_P(p)w_Q(p)}\operatorname{Tr}[X V_n^*Q^*PV_n].
\tag{R9}
\]
故 R8 的环境 BKM 项保留全部加权误差算子的相干和重数，并非二阶 Pauli enumerator。R8 是局部必要条件，既不是充分最大性证书，也尚未给出支持秩或 \(\mathcal G_n\) 的有效界。第十三轮已给一阶固定点可为严格局部最小的实际反例。

## R5. 经典标签与量子条件变量的精确差别

对任意扩张 \(\omega_{UA}\)（\(U\) 可以是量子），定义
\[
t_K(A|U)_\omega=2S(B|U)-2S(E|U)-S(A|U).
\]
由条件熵定义有
\[
\boxed{t_K(\tau_A)-t_K(A|U)=2I(U:B)-2I(U:E)-I(U:A).}
\tag{R10}
\]
当 \(U=X\) 经典时，\(t_K(A|X)=\sum_xr_xt_K(\sigma_x)\)，于是 R3 成立。但量子 \(U\) 没有这种合法输入 ensemble 的解释；R3 未证明 R10 右端对任意量子 \(U\) 都有同样下界。

跨块问题还更细：分解目标时分别出现 \(S(B_2|B_1)\)、\(S(E_2|E_1)\)、\(S(A_2|A_1)\)，条件系统并不相同。必须利用这些条件系统由同一真实 Stinespring 演化产生的关系，不能用一个任意辅助态上确界直接代替。

Hirche-Rouze-Stilck Franca, arXiv:2011.05949v4, Section2.1 区分普通、complete 和 fully quantum less-noisy 序；Lemma3.1 证明其 complete 版本的 tensorization。这里只借用其正确的量词区分。R3/R6 不是该论文所需的统一 complete 信道序，不能直接套其容量结论。

## R6. 本轮剩余证明负担

需要证明真实加权 \(K_n\) 如何把 R3/R6 这类有限近最优约束，扩展到 reduction 中实际出现的量子条件系统，并以局部重优化支付差额。若通过噪声缓冲实现，误差必须对 \(n,p,\eta\) 显式，不能由未知 \(nQ-a_n\) 提供。上述必要条件与三种二维正响应测度是可组合的接口，尚未构成有效联合增益定理。


\clearpage

# A: two real noise directions, positive measures, and the signed reference response

All logarithms and information quantities are in bits. Every assertion below is finite dimensional. Statements labelled A1-A12 are derived here; no novelty or priority claim is made. The proofs use only Stinespring dilations, entropy identities, data processing, strong subadditivity, and the explicitly inherited Round15 physical response theorem. The final effective tensorization target remains open.

## A0. Model, references, and notation

Let \(\tau_{A_1A_2}\) be any input and \(\psi_{RA_1A_2}\) its FULL pure purification. In the actual problem \(A_i=M_{n,0}\), with physical singlet isometries \(V_i\), and each physical block has \(n\) qubits. The statements A1-A9 in fact apply more generally to arbitrary bipartite physical inputs.

Write
\[
\mathcal D_s=e^{-s}\mathrm{id}+(1-e^{-s})\mathcal T,
\qquad \mathcal T(X)=\tfrac12 I\operatorname{Tr}X,
\qquad p(s)=\tfrac34(1-e^{-s}),
\tag{A0.1}
\]
and apply \(\mathcal D_s^{\otimes n}\) and \(\mathcal D_t^{\otimes n}\) to blocks 1 and 2. The outputs are \(B_1(s),B_2(t)\), the genuine full complementary outputs are \(E_1(s),E_2(t)\), and the joint state on \(RB_1E_1B_2E_2\) is pure. Minimal complementary representations may change with the parameter; all information quantities are invariant under their output isometries.

Set
\[
\begin{split}
M(s,t)&=I(B_1(s):B_2(t)),\\
M_R(s,t)&=I(B_1(s):B_2(t)\mid R),\\
H(s,t)&=I(E_1(s):E_2(t)),\\
F(s,t)&=I(R:B_1(s)B_2(t)),\\
c&=I(A_1:A_2)_\tau.
\end{split}
\tag{A0.2}
\]
Input isometries do not alter \(c\). Use a subscript \(p,q\) instead of \(s,t\) when probability parameters are more readable. Environment block subscripts 1,2 MUST NOT be confused with the two Bell coordinates within each environment; the latter will be called \(Y_i,Z_i\).

## A1. Exact score interaction

For a channel with full complement, \(I_c=S(B)-S(E)\), and \(t=2I_c-S(A)\). Hence
\[
\begin{split}
\Xi_{p_1,p_2}(\tau)
&=t_{12}(\tau)-t_1(\tau_1)-t_2(\tau_2)\\
&=2[S(B_1B_2)-S(B_1)-S(B_2)]\\
&\quad-2[S(E_1E_2)-S(E_1)-S(E_2)]\\
&\quad-[S(A_1A_2)-S(A_1)-S(A_2)]\\
&=c-2I(B_1:B_2)+2I(E_1:E_2).
\end{split}
\tag{A1}
\]
For equal blocks and equal noise, defining \(\delta_i=a_n-t(\tau_i)\ge0\),
\[
\mathcal G_n=\max_\tau[\Xi_p(\tau)-\delta_1-\delta_2].
\tag{A2}
\]
This is an exact identity, not a bound. It does not assert that joint nearoptimality implies marginal nearoptimality.

## A2. A nonnegative rectangle for unconditional and conditional cross-block information

Let \(\rho_{X_1X_2C}\) be arbitrary, with \(C\) an arbitrary quantum conditioning system. Let independent channels have Stinespring isometries \(W_i:X_i\to B_iF_i\). Then
\[
\begin{split}
&I(X_1:X_2\mid C)-I(B_1:X_2\mid C)
-I(X_1:B_2\mid C)+I(B_1:B_2\mid C)\\
&\hspace{30mm}=I(F_1:F_2\mid CB_1B_2)\ge0.
\end{split}
\tag{A3}
\]
**Proof.** Replace \(X_i\) by \(B_iF_i\), using invariance under local isometries. Apply the chain rule twice:
\[
\begin{split}
I(B_1F_1:B_2F_2\mid C)
&=I(B_1:B_2\mid C)+I(F_1:B_2\mid CB_1)\\
&\quad+I(B_1:F_2\mid CB_2)+I(F_1:F_2\mid CB_1B_2),\\
I(B_1:B_2F_2\mid C)
&=I(B_1:B_2\mid C)+I(B_1:F_2\mid CB_2),\\
I(B_1F_1:B_2\mid C)
&=I(B_1:B_2\mid C)+I(F_1:B_2\mid CB_1).
\end{split}
\]
Substitution leaves precisely the final CMI. Strong subadditivity supplies its nonnegativity. No purity, rank, small-memory, or classical-conditioning assumption is used. \(\square\)

Consequently \(M\) and \(M_R\) are nonincreasing in each noise time, with nonnegative mixed rectangles. At \(s,t>0\),
\[
\partial_s\partial_t M(s,t)\ge0,
\qquad \partial_s\partial_t M_R(s,t)\ge0.
\tag{A4}
\]
This is a generic local-channel property, not singlet-specific. It is the full-reference information \(F\), rather than \(M\), whose mixed sign is not fixed.

## A3. The full-reference rectangle is a difference of two nonnegative CMIs

For the same local dilations and an arbitrary reference \(R\),
\[
\begin{split}
&I(R:X_1X_2)-I(R:B_1X_2)-I(R:X_1B_2)+I(R:B_1B_2)\\
&=I(F_1:F_2\mid RB_1B_2)-I(F_1:F_2\mid B_1B_2).
\end{split}
\tag{A5}
\]
**Proof.** The exact identity
\[
I(R:X_1X_2)=I(R:X_1)+I(R:X_2)
+I(X_1:X_2\mid R)-I(X_1:X_2)
\tag{A6}
\]
follows by expanding the four entropies. Its two one-block terms have zero mixed rectangle; apply A3 to the remaining terms. \(\square\)

At positive times this gives
\[
\partial_s\partial_t F
=\partial_s\partial_t M_R-\partial_s\partial_t M.
\tag{A7}
\]
Neither positive summand can be discarded in a proposed response inequality.

## A4. Three positive measures with the SAME input-correlation mass

There are finite positive measures \(\mu_B,\mu_{B\mid R},\mu_E\) on \((0,\infty)^2\), with total mass \(c\), such that
\[
\begin{split}
M(s,t)&=\mu_B((s,\infty)\times(t,\infty)),\\
M_R(s,t)&=\mu_{B\mid R}((s,\infty)\times(t,\infty)),\\
H(s,t)&=\mu_E((0,s]\times(0,t]).
\end{split}
\tag{A8}
\]
On the interior their densities are respectively \(\partial_s\partial_t M\), \(\partial_s\partial_t M_R\), \(\partial_s\partial_t H\).

**Proof, Bob measures.** For a finite rectangle define its mass using the nonnegative mixed difference in A3. Mutual information is continuous at every finite endpoint. Complete replacement of either block makes it independent of all other systems, including \(R\), so both \(M(s,\infty)\) and \(M_R(s,\infty)\) vanish, uniformly in the other parameter in finite dimension. This gives A8 by taking the upper rectangle endpoints to infinity. The total mass of the first measure is \(M(0,0)=c\). Since the initial \(RA_1A_2\) state is pure,
\[
I(A_1:A_2\mid R)
=S(A_1)+S(A_2)-S(A_1A_2)=c,
\tag{A9}
\]
so the second has the same mass.

One may formalize the measure by the usual finite Lebesgue-Stieltjes rectangle construction. No boundary atoms are missing: continuity as either noise time decreases to zero, followed by monotone convergence, recovers the entire mass on \((0,\infty)^2\). On the interior, complete replacement with positive coefficient makes the Bob states strictly positive on \(\operatorname{supp}\rho_R\otimes B_1\otimes B_2\); ordinary differentiation is justified. Thus these measures have the displayed smooth densities in the interior. Singular entropy derivatives at zero are handled only by monotone improper limits.

**Proof, environment measure.** For \(s'\ge s\), \(\mathcal D_{s'}=\mathcal D_{s'-s}\circ\mathcal D_s\). A Stinespring dilation of the composition has environment \(E_sF\). By uniqueness of minimal dilations, the canonical complement at \(s'\) can be isometrically embedded into this environment. Tracing \(F\) therefore supplies an actual channel
\[
\mathcal L_{s'\to s}:E_{s'}\to E_s,
\qquad \mathcal N_s^c=\mathcal L_{s'\to s}\circ\mathcal N_{s'}^c.
\tag{A10}
\]
Apply A3 to the two local degradation channels from higher to lower noise environments. The mixed rectangle of \(H\) is nonnegative, and \(H\) is nondecreasing in each coordinate. An environment at zero noise is constant, so \(H(0,t)=H(s,0)=0\). A full complement of the replacement channel is unitarily equivalent to
\[
\rho\longmapsto \rho\otimes I_d/d,
\tag{A11}
\]
as witnessed by the isometry \(|\psi\rangle\mapsto|\Omega_d\rangle_{BE_1}\otimes|\psi\rangle_{E_2}\). Thus \(H(\infty,\infty)=c\). The positive rectangle construction yields the third measure and its cumulative representation.

For canonical Pauli complements at positive time, the output is an invertible positive diagonal congruence of the uniform-Pauli complement. The rank is constant on the interior (equal to input rank times the output-system dimension). Nonzero eigenvalues remain bounded away from zero on compact positive-time rectangles, so the entropy is smooth there. The same continuity/monotone-limit argument excludes endpoint atoms. \(\square\)

**Meaning and limitation.** The first two measures are correlation SURVIVAL distributions; the third is a correlation ACQUISITION distribution. The full-reference mixed response is a signed difference of two equal-mass positive measures. This is an exact representation of a physical process, not a small-state compression or a characterization of all realizable distributions.

The score interaction is
\[
\Xi(s,t)=c-2\mu_B((s,\infty)\times(t,\infty))
+2\mu_E((0,s]\times(0,t]).
\tag{A12}
\]
It is nondecreasing in EACH noise coordinate and lies between \(-c\) and \(3c\). The endpoints are \(\Xi(0,0)=-c\) and \(\Xi(\infty,\infty)=3c\). Monotonicity concerns a FIXED input; it does not establish optimal-score subadditivity.

## A5. Dimension-free actual local response for both Bob measures

Fix block 1 site \(j\), set \(T_j(X)=I_j/2\otimes\operatorname{Tr}_jX\), and define
\[
J_j(X)=D(X\Vert T_jX)+D(T_jX\Vert X).
\]
For either \(C\) trivial or \(C=R\), define
\[
\kappa_{j;2\mid C}
=J_j(\omega_{CB_1B_2})-J_j(\omega_{CB_1}).
\tag{A13}
\]
The Round15 complete CP-order argument applies with trace map \(\operatorname{Tr}_{B_2}\). Its forward defect is exactly
\[
D(\omega_{CB_1B_2}\Vert T_j\omega_{CB_1B_2})
-D(\omega_{CB_1}\Vert T_j\omega_{CB_1})
=I(B_2:B_{1j}\mid CB_{1\setminus j}).
\tag{A14}
\]
The same true operator comparison \((4p_1/3)T_j\omega\preceq\omega\preceq4(1-p_1)T_j\omega\) holds for arbitrary \(C\). Therefore
\[
\left(1+\frac1{4(1-p_1)}\right)I(B_2:B_{1j}\mid CB_{1\setminus j})
\le\kappa_{j;2\mid C}
\le\left(1+\frac3{4p_1}\right)I(B_2:B_{1j}\mid CB_{1\setminus j}).
\tag{A15}
\]
Entropy differentiation gives
\[
-\partial_s I(B_1:B_2\mid C)=\sum_{j\in B_1}\kappa_{j;2\mid C}.
\tag{A16}
\]
Combining A16 with A8 yields a response-tail identity
\[
\sum_j\kappa_{j;2\mid C}(s,t)
=\int_t^\infty\!\partial_s\partial_v I(B_1(s):B_2(v)\mid C)\,dv.
\tag{A17}
\]
In particular the block-1 cross-response decreases as block 2 becomes noisier. Constants in A15 are explicit and uniform over compact positive-noise intervals, all blocklengths and quantum memory dimensions. They alone do not distinguish actual singlet inputs from arbitrary physical inputs.

For completeness, the endpoint in A17 needs no assumed derivative convergence: at fixed \(s>0\), A15 bounds the total cross-response by an explicit constant times the finite sum of site CMIs. Complete replacement of block 2 makes every such CMI zero; finite-dimensional entropy continuity implies their sum tends to zero as \(t\to\infty\). Integrating the nonnegative mixed derivative over finite \([t,T]\) and then taking \(T\to\infty\) proves A17 by monotone convergence.

## A6. Bell folding couples the acquisition and survival measures

Let
\[
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4,
\quad g(s)=s(f(p(s))).
\tag{A18}
\]
On the full interval \(p\in(0,3/4)\), \(f\) is a decreasing involution; hence \(g\) is a decreasing involution of \((0,\infty)\). The actual Bell-coordinate complement is \(E_i=Y_iZ_i\), with \(Y_i\) exactly a Bob output at folded noise \(f(p_i)\).

Data processing on both environment blocks gives
\[
H(s,t)\ge M(g(s),g(t)).
\tag{A19}
\]
The discarded quantity is explicitly
\[
\begin{split}
H(s,t)-M(g(s),g(t))
&=I(Z_1:Y_2\mid Y_1)+I(Y_1:Z_2\mid Y_2)\\
&\quad+I(Z_1:Z_2\mid Y_1Y_2)\ge0.
\end{split}
\tag{A20}
\]
This follows from the same chain-rule expansion used in A3, with no reference-system approximation.

Equivalently, if \(\nu_B=(g,g)_*\mu_B\), then
\[
\mu_E((0,s]\times(0,t])\ge\nu_B((0,s]\times(0,t]).
\tag{A21}
\]
Both measures have total mass \(c\). This is LOWER-ORTHANT cumulative domination, not pointwise density domination and not by itself a coupling with coordinatewise almost-sure order. No stronger stochastic order is claimed.

## A7. A folded-square constraint on the signed full-reference response

For any probability pair \((u,v)\), define the ACTUAL discarded-half CMI
\[
C_{u,v}=I(R:Z_1Z_2\mid Y_1Y_2),
\tag{A22}
\]
where each Bell split is chosen for the corresponding operating channel. The environment chain rule and pure-state complementarity give
\[
F(u,v)+F(f(u),f(v))=2S(\tau)-C_{u,v}.
\tag{A23}
\]
Indeed \(I(R:E_1E_2)=I(R:Y_1Y_2)+C_{u,v}\), while
\(I(R:E_1E_2)+F(u,v)=2S(\tau)\).

Set \(0<p<1/4\), \(q=f(p)>p\). Since \(f(q)=p\),
\[
\begin{split}
&F(p,p)-F(q,p)-F(p,q)+F(q,q)\\
&\hspace{25mm}=C_{p,q}-C_{p,p}.
\end{split}
\tag{A24}
\]
By A7-A8, the same quantity is
\[
\bigl[\mu_{B\mid R}-\mu_B\bigr]
\bigl((s(p),s(q)]\times(s(p),s(q)]\bigr).
\tag{A25}
\]
Because \(0\le C_{p,p}\le\ell_{p,p}=I(R:E_1E_2)\),
\[
\boxed{
\bigl[\mu_{B\mid R}-\mu_B\bigr](\text{folded square})
\ge-\ell_{p,p}.
}
\tag{A26}
\]
This is finite-block and exact. For ORIGINAL joint nearoptimizers, the inherited Round15 theorem implies \(\ell_{p,p}=o(n)\), so the signed full-window square mass is asymptotically nonnegative per physical blocklength. No pointwise curvature sign follows. The other mixed-noise discarded-half term \(C_{p,q}\) need not be \(o(n)\), because that mixed channel is not assumed nearoptimal.

Using actual fresh baths \(F_1,F_2\) for the increments \(p\to q\), A5 and A24 also give
\[
I(F_1:F_2\mid RB_1(q)B_2(q))
-I(F_1:F_2\mid B_1(q)B_2(q))
=C_{p,q}-C_{p,p}.
\tag{A27}
\]
The original nearoptimality forces a rate-level comparison of these two bath CMIs over the WHOLE folded window, rather than every infinitesimal subrectangle.

## A8. Exact audit of local reference leakage

At any noise pair, let \(\ell_i=I(R_i:E_i)\) for a full pure reference \(R_i\) of the local marginal \(\tau_i\). Since \(RA_{3-i}\) is such a purification, the other block's Stinespring isometry gives
\[
\ell_1=I(RB_2E_2:E_1).
\]
Chain rule and pure-state CMI duality in \(RB_1E_1B_2E_2\) give
\[
\begin{split}
\ell_1
&=I(E_2:E_1)+I(R:E_1\mid E_2)+I(B_2:E_1\mid RE_2)\\
&=I(E_1:E_2)+I(E_1:B_2\mid B_1)+I(R:E_1\mid E_2).
\end{split}
\tag{A28}
\]
The second line uses \(I(B_2:E_1\mid RE_2)=I(B_2:E_1\mid B_1)\); the complementary conditioning system is EXACTLY \(B_1\), not \(B_1R\). Swapping indices yields the other identity. Therefore
\[
\boxed{
0\le\ell_i-I(E_1:E_2)-I(E_i:B_{3-i}\mid B_i)
\le\ell_{12}.
}
\tag{A29}
\]
For a joint original nearoptimizer this becomes
\[
\ell_i=I(E_1:E_2)+I(E_i:B_{3-i}\mid B_i)+o(n).
\tag{A30}
\]
This explains precisely why a small global logical-reference leakage does not imply small leakage for the local marginals. It isolates the internal block information that a lawful local reoptimization must deal with. The finite inequality A29 uses the actual measured \(\ell_{12}\), not an unknown convergence modulus; using A30 as a quantitative fusion tail would nonetheless be circular.

## A9. Global decoupling controls conditioning effects in the environments, but not their correlations

For any tripartite state \(RE_1E_2\),
\[
I(E_1:E_2\mid R)-I(E_1:E_2)
=I(R:E_1E_2)-I(R:E_1)-I(R:E_2).
\tag{A31}
\]
Every term on the right is between zero and \(\ell_{12}=I(R:E_1E_2)\). Hence
\[
\left|I(E_1:E_2\mid R)-I(E_1:E_2)\right|\le\ell_{12}.
\tag{A32}
\]
Actual complementary degradation then bounds this difference by \(\ell_{p,p}\) at every coordinate pair \(u,v\le p\). On original joint nearoptimizers, conditioning on the logical reference changes these environment correlations only by \(o(n)\). It does NOT force \(I(E_1:E_2)=o(n)\).

## A10. Counterfactual and failure boundary

If the input is a product, then \(c=0\); all three positive measures vanish, A1 has \(\Xi=0\), and the cross-block response is identically zero. This is an exact check.

If the input on \(A_n\otimes A_n\) is a pure maximally entangled state of dimension \(d_n\), then \(R\) is trivial, \(S(\tau)=0\), \(t_{12}=0\), but
\[
c=2\log_2d_n=2n-O(\log n).
\tag{A33}
\]
The Bob measures \(\mu_B\) and \(\mu_{B\mid R}\) agree exactly and can each have extensive total mass, cancelling in the full-reference mixed response. This is a lawful full-singlet example. It refutes any claim that \(\ell_{12}=0\) alone forces sublinear cross-block correlation mass. At positive capacity it is not an original nearoptimizer; the additional entropy-rate constraint cannot be omitted.

## A11. Abstract boundary marginals and folding do not determine the diagonal credit

This paragraph is an ABSTRACT measure example, not a physical input or a capacity counterexample. It isolates which information a proof based only on one-dimensional boundary marginals and A21 would lose.

Choose a monotone noise coordinate \(x\in(0,1)\) in which folding becomes \(x\mapsto1-x\); such a coordinate exists because \(g\) is a decreasing involution. For example, in probability variables,
\[
x(p)=\frac{p+3/4-f(p)}{3/2},\qquad x(f(p))=1-x(p).
\tag{A34}
\]
Partition \((0,1)\) into four quarter intervals \(J_i\). For a permutation \(\pi\) of four letters define a positive probability measure with density
\[
\frac{d\mu_\pi}{dx\,dy}=4\sum_{i=1}^4\mathbf1_{J_i}(x)\mathbf1_{J_{\pi(i)}}(y).
\tag{A35}
\]
Every \(\mu_\pi\) has EXACTLY uniform one-dimensional marginals. Define \(\mu_E=(1-x,1-y)_*\mu_\pi\); then A21 holds with equality, and all acquisition marginals are also uniform.

Take first \(\pi_0=(1,2,3,4)\) and second \(\pi_1=(1,3,4,2)\), in one-line notation. At the abstract operating coordinate \(x=y=1/4\), both survival tails equal \(3/4\). Their reflected acquisition CDFs differ:
\[
\begin{array}{c|c|c|c}
&\mu_B((1/4,1]^2)&\mu_E((0,1/4]^2)&1-2M+2H\\\hline
\pi_0&3/4&1/4&0\\
\pi_1&3/4&0&-1/2.
\end{array}
\tag{A36}
\]
At \(x=y=3/8\), the first measure has \(M=9/16,H=5/16,\Xi=1/2\), whereas the second has \(M=1/2,H=1/8,\Xi=1/4\). Thus even a positive diagonal credit is not fixed by these same boundary marginals and saturated generic folding.

The difference survives smooth marginal-preserving approximation: convolve both cell densities on the unit torus with a positive smooth approximate identity in each coordinate. Uniform marginals and normalization are preserved exactly. Choose reflected acquisition measures as before, so A21 remains equality. The densities converge in \(L^1\), hence every displayed quadrant probability converges and the strictly separated credits persist. Therefore the cell discontinuity is not the source of ambiguity.

The example does not assert that either measure triple satisfies all physical full-reference conditions or is realizable by actual \(K_n\). Any physical conclusion must use those missing constraints. The standard-library script `certify_response_rectangles.py` checks all displayed probabilities by rational cell integration.

## A11b. Actual full-purification mixed rectangles have both signs

This is a finite TWO-PHYSICAL-QUBIT example, not a singlet-nearoptimal counterexample. Let
\[
\tau_{12}=\tfrac12(|00\rangle\langle00|+|11\rangle\langle11|),
\qquad |\psi\rangle_{R12}=\tfrac1{\sqrt2}(|000\rangle+|111\rangle).
\tag{A37}
\]
The reference is a full purification. Write \(x=e^{-s},y=e^{-t}\). After local depolarizing channels, the \(RB_1B_2\) matrix has diagonal entries
\[
\rho_{r,b_1,b_2;r,b_1,b_2}
=\tfrac18[1+(-1)^{r+b_1}x][1+(-1)^{r+b_2}y],
\]
and its only off-diagonal pair is between \(000\) and \(111\), with entry \(xy/2\). Its eigenvalues are
\[
\left\{
a+xy/2,\ a-xy/2,\ b,b,\ c,c,\ d,d
\right\},
\quad
\begin{cases}
a=(1+x)(1+y)/8,\\
b=(1+x)(1-y)/8,\\
c=(1-x)(1+y)/8,\\
d=(1-x)(1-y)/8.
\end{cases}
\tag{A38}
\]
The Bob marginal has entropy \(1+h_2((1+xy)/2)\); \(S(R)=1\). Therefore its exact full-reference mutual information is
\[
F(x,y)=2+h_2((1+xy)/2)-H(a+xy/2,a-xy/2,b,b,c,c,d,d).
\tag{A39}
\]
For retention endpoints \(x_0>x_1\), define the increasing-noise mixed rectangle
\[
\mathcal R(x_0,x_1)=F(x_0,x_0)-2F(x_0,x_1)+F(x_1,x_1).
\tag{A40}
\]
Exact rational log intervals certify
\[
-0.007233782560<\mathcal R(9/10,4/5)<-0.007233782559,
\tag{A41}
\]
\[
0.000010441751<\mathcal R(7/10,17/25)<0.000010441752.
\tag{A42}
\]
All four operating probabilities are inside \((0,1/4)\): the first rectangle uses \(p=3/40,3/20\), and the second uses \(p=9/40,6/25\). This rules out a universal sign for the full-reference mixed response even with a full pure reference and the actual qubit depolarizing family. It does not rule out extra sign statements for actual singlet nearoptimizers.

Certificate: `certify_response_rectangles.py` uses only `fractions.Fraction`. For a rational \(u\in[1,2]\), it bounds
\[
\ln u=2\sum_{k=0}^{N-1}\frac{z^{2k+1}}{2k+1}+r_N,
\quad z=\frac{u-1}{u+1},
\quad0\le r_N\le\frac{2z^{2N+1}}{(2N+1)(1-z^2)}.
\]
Every positive rational eigenvalue is first scaled by a power of two into this range, and interval arithmetic also encloses the division by \(\ln2\). With \(N=64\), the script verifies A41-A42 using rational comparisons; displayed decimal rounding is not the proof.

Independent D subsequently produced the stronger-domain full-reference certificate on actual \(A_4\otimes A_4\): `../audit/certify_reference_rectangle.py`, with proof and scope in D's branch. The generic two-qubit certificate here remains a separate simple analytic check, not the strongest actual-domain result and not a capacity or nearoptimality certificate.

## A12. What these results do and do not close

A3-A17 turn a vague two-parameter response into positive finite measures with physical bath-CMI rectangle masses and fixed normalization. A19-A27 give exact complementary folding constraints. A28-A30 isolate the local-reference enlargement cost, retaining all quantum conditioning. Together these are a mechanism and a sharply specified comparison problem.

They do NOT bound the optimum over all such physical measures, and A21 alone is not a complete characterization of which measures actual singlet inputs realize. No explicit sublinear \(r_I(n,\eta)\) for buffered tensorization is proved here. In particular, a proof must still use more actual singlet weighted-operator structure to connect the internal terms in A29 to lawful externally reoptimized local inputs, and must separately control the larger \(A_{2n}\) fusion domain. The final tight rate stays OPEN.


\clearpage

# B：真实 singlet 权重、跨块熵流与完全指数

本分支不证明最终 tight rate 或有效 fusion 尾。结论分为：已有表示结构的严格延伸、此次独立导出的恒等式／有限块界、以及仍未闭合的桥梁。所有 log 为 base 2。n 为正偶数，0<p<1/4；若扩展到 0<p<3/4 会另行说明。完整参考、完整 singlet 空间与真实完整互补始终保留。没有优先权主张。

## O1. 真实噪声窗口 slack 的跨块超可加性

物理信道为 N_p=(1-p)id+(p/3)sum_a Ad_sigma_a，A_n=M_(n,0)，K_p=N_p^tensor n Ad_V。暂取任意 tau_12 on A_n tensor A_n，其边缘为 tau_i。用相同物理最大混合参考 upsilon=I/2^n 定义
\[
D_B^i(u)=D(K_u(\tau_i)\Vert\upsilon),\quad
D_E^i(u)=D(K_u^c(\tau_i)\Vert\zeta_u),\quad
\zeta_u=\operatorname{diag}(w_u^{\otimes n}).
\]
joint 版本用参考 upsilon tensor upsilon 和 zeta_u tensor zeta_u。令
\[
\chi_u=I(B_1(u):B_2(u)),\qquad z_u=I(E_1(u):E_2(u)).
\]
**恒等式。** 对 u<=v，
\[
\begin{aligned}
D_B^{12}(u)&=D_B^1(u)+D_B^2(u)+\chi_u,\\
D_E^{12}(u)&=D_E^1(u)+D_E^2(u)+z_u.
\end{aligned}\tag{O1}
\]
证明：对任意 rho_XY 与产品 sigma_X tensor sigma_Y，直接展开对数：
\[
D(\rho_{XY}\Vert\sigma_X\otimes\sigma_Y)
=D(\rho_X\Vert\sigma_X)+D(\rho_Y\Vert\sigma_Y)+I(X:Y)_\rho.
\]
当参考奇异时限制于共同支撑；本节 p>0 时 Pauli 参考全秩，故无需额外假设。

定义实际窗口 slack
\[
\mathfrak D^i_{u,v}=D_E^i(v)-D_E^i(u)+D_B^i(u)-D_B^i(v),
\]
则
\[
\boxed{\mathfrak D^{12}_{u,v}-\mathfrak D^1_{u,v}-\mathfrak D^2_{u,v}
=(z_v-z_u)+(\chi_u-\chi_v)=:\Gamma_{u,v}\ge0.}\tag{O2}
\]
非负性的证明使用真实可降级关系，而非将两个未知符号项相减。Bob 增噪是局部 CPTP 后处理，所以 chi_v<=chi_u。若 v>=u，串接 Stinespring 可取 E_v 包含早期环境 E_u；规范互补与串接互补只差支撑上的等距嵌入，故存在真实 CPTP map E_v->E_u。因此 z_v>=z_u。跨块两侧分别应用这些局部处理即可。

适用范围：任意混态、任意跨块纠缠、所有 n；本结论本身不使用 singlet，仅在本项目实际域上应用。它准确表明输入相关不会减少这项窗口可区分性耗散。

## O2. 对偶窗口中的两个非负缺陷与留下的共同部分

置 q=f(p)=[3-2p-2sqrt(3p(1-p))]/4。Round15 已验证实际 Bell 环境的 CPTP 边缘满足 Tr_F K_p^c=K_q，且 f(q)=p。于是
\[
H_p:=z_p-\chi_q\ge0,\qquad H_q:=z_q-\chi_p\ge0.\tag{O3}
\]
这两个量都有逐项非负的 CMI 展开。写 E_i=X_iF_i，X_i 对应 Bob(q)；链式法则给
\[
\begin{aligned}
H_p&=I(X_1F_1:X_2F_2)-I(X_1:X_2)\\
&=I(F_1:X_2\mid X_1)+I(X_1:F_2\mid X_2)
+I(F_1:F_2\mid X_1X_2).
\end{aligned}\tag{O4}
\]
右侧三项都由 SSA 非负；不存在对量子条件系统作经典化。H_q 同理，采用 q 的实际 Bell 环境。

对每个输入用 C_p=-I_c(p)-I_c(q)，得到
\[
\boxed{C_p(\tau_1)+C_p(\tau_2)-C_p^{12}(\tau_{12})=H_p+H_q.}\tag{O5}
\]
证明：I_c^{12}(u)-I_c^1(u)-I_c^2(u)=z_u-chi_u。两参数 u=p,q 相加并取负号即可。

若记 c=I(A_1:A_2)，则 score interaction 为
\[
\Xi_p=c-2\chi_p+2z_p
=c-\Gamma_{p,q}+H_p+H_q.\tag{O6}
\]
置 x=z_q-z_p>=0,y=chi_p-chi_q>=0，则
\[
\Gamma=x+y,\quad H_q-H_p=x-y,
\quad\boxed{\Gamma\ge|H_q-H_p|}.\tag{O7}
\]
因此
\[
\Xi_p\le c+2\min(H_p,H_q).\tag{O8}
\]
O8 是正确但不足以闭合的上界。非负耗散能够控制两个缺陷的差，尚不能控制它们共同较大的部分。特别地，联合近最优时 C_p^{12}=o(n) 并不推出边缘 C_p(tau_i)=o(n)；O5 定位了其差额。任何以边缘 C_p=o(n) 为起点的证明都需要额外论证。

## O3. 实际 iid singlet 信道的完整 spin-branch 结构

本节重建 Round14 的 fixed-weight 结构并直接用于实际 iid 信道；不引入可免费获得的误差权重旗标。

Bob 的 Schur 分解是
\[
Q^n=\bigoplus_{j=0}^{n/2}\mathcal H_j\otimes M_{n,j},\quad d_j=2j+1.
\]
规范 Pauli Stinespring W_p 在集体 SU(2) 下 intertwine。完整环境因此可分解为
\[
E_p\cong\bigoplus_j\mathcal H_j^*\otimes N_{n,p,j},
\qquad
W_p=\bigoplus_j|\Omega_j\rangle\otimes T'_j.
\tag{O9}
\]
Omega_j 是载体的归一化唯一 singlet，所有环境重数均在 N_(n,p,j) 中，不能被替换成只含 j 的经典态。

由于 iid Pauli 权重在物理置换下不变，T'_j dagger T'_j 与输入 A_n 的不可约 S_n 作用对易。因此
\[
T_j'^\dagger T_j'=\gamma_j(p)I_{A_n},\quad
\gamma_j\ge0,\quad\sum_j\gamma_j=1.\tag{O10}
\]
对于 gamma_j>0，令 T_j=T'_j/sqrt(gamma_j)，定义互补 multiplicity channels
\[
\Phi_j=\operatorname{Tr}_{N_j}\operatorname{Ad}_{T_j},\qquad
\Psi_j=\operatorname{Tr}_{M_{n,j}}\operatorname{Ad}_{T_j}.
\]
则对任意 rho_RA（混态也可）完整输出精确为
\[
\omega_{RB}=\bigoplus_j\gamma_j\frac{I_{\mathcal H_j}}{d_j}\otimes(\mathrm{id}_R\otimes\Phi_j)(\rho),
\]
\[
\omega_{RE}=\bigoplus_j\gamma_j\frac{I_{\mathcal H_j^*}}{d_j}\otimes(\mathrm{id}_R\otimes\Psi_j)(\rho).
\tag{O11}
\]
追踪 B 时不同 j 块正交而消除环境 j 交叉项；追踪 E 同理。载体边缘是 I/d_j。由于各归一化分支均 CPTP，spin 旗标与所有外部参考精确独立。

两块输入即使纠缠，其旗标概率仍精确为 gamma_j(p)gamma_k(p)，且 J_1 与整块 B_2、E_2 的边缘分别独立。直接展开 direct-sum 熵可得
\[
\boxed{\chi_p=\sum_{j,k}\gamma_j\gamma_k
I(M_1:M_2)_{(\Phi_j\otimes\Phi_k)(\tau_{12})},}\tag{O12}
\]
\[
\boxed{z_p=\sum_{j,k}\gamma_j\gamma_k
I(N_1:N_2)_{(\Psi_j\otimes\Psi_k)(\tau_{12})}.}\tag{O13}
\]
证明中 marginals 满足 sum_k gamma_k S(Phi_j(tau_1))=S(Phi_j(tau_1))，旗标和载体熵在互信息中逐项抵消。完整参考的 I(R:B)、I(R:E) 也分别为对应分支互信息的平均，且 t_K=sum_j gamma_j t_Phi_j。

研究含义：O6-O8 中真正尚难控制的相关在非交换重数内，不可能仅通过更精确的 spin 旗标概率解决。O12/O13 不允许对每个分支独立选择输入；同一个 tau 必须同时实现全部分支。

## O4. 两种群平均的完全指数差异

**自包含一般引理。** 对 Hilbert 空间 direct sum_j H_j tensor M_j，定义
\[
\mathcal E(X)=\bigoplus_j\frac{I_{H_j}}{d_j}\otimes\operatorname{Tr}_{H_j}(P_jXP_j).
\]
则对任意参考 R 及任意 rho_RQ，
\[
\rho\preceq C(\mathrm{id}_R\otimes\mathcal E)(\rho),
\quad C=\sum_jd_j^2.\tag{O14}
\]
常数 C 最优，且
\[
\sup_{R,\rho}D(\rho\Vert\mathrm{id}\otimes\mathcal E(\rho))=\log C.\tag{O15}
\]
证明上界：只需纯态 |psi>=sum_j|psi_j>。在单个 j，按 H_j:RM_j Schmidt 分解，Schmidt rank<=d_j，故
\[
|\psi_j\rangle\langle\psi_j|
\preceq d_j I_{H_j}\otimes\operatorname{Tr}_{H_j}|\psi_j\rangle\langle\psi_j|
=d_j^2\mathcal E_j(|\psi_j\rangle\langle\psi_j|).
\]
对任意 x=sum_jx_j，用加权 Cauchy-Schwarz，
\[
|\langle x|\psi\rangle|^2
\le(\sum_jd_j^2)\sum_j |\langle x_j|\psi_j\rangle|^2/d_j^2
\le C\langle x|(\mathrm{id}\otimes\mathcal E)(\psi)|x\rangle.
\]
混态由线性和凸组合得到。D<=D_max<=log C。

下界及饱和：为每个 j 选 M_j 中固定向量并取 R_j 与 H_j 最大纠缠，构造
\[
|\psi\rangle=\sum_j\sqrt{w_j}|\Phi_{d_j}\rangle_{R_jH_j}|m_j\rangle,
\quad w_j=d_j^2/C.
\]
rho=psi 纯态，E(rho) 的第 j 块为 w_j I_Rj/d_j tensor I_Hj/d_j tensor |m_j><m_j|，故
\[
D(\psi\Vert E\psi)=H(w)+2\sum_jw_j\log d_j=\log C.
\]
这同时证明完全正序常数的最优性。

应用一：SU(2) twirl 只平均载体，保留 M_(n,j)，有
\[
\boxed{C_{\rm SU(2)}(n)=\sum_j(2j+1)^2=\binom{n+3}{3}.}\tag{O16}
\]
应用二：S_n twirl 平均重数 M_(n,j)，保留载体 H_j，有
\[
\boxed{C_{S_n}(n)=\sum_jm_{n,j}^2=\operatorname{Cat}_n.}\tag{O17}
\]
后一重数恒等式也等于 SU(2) commutant 的维数。完整计算如下：令 b_r=binom(n,r)，在区间外 b_r=0，并置 d_r=b_r-b_(r-1)，r=0,...,n+1。对称性给 d_(n+1-r)=-d_r，所以 sum_j m_(n,j)^2 是 sum_(r=0)^(n+1) d_r^2 的一半。Vandermonde 给 sum b_r^2=binom(2n,n)、sum b_r b_(r-1)=binom(2n,n-1)，故
\[
\tfrac12\sum_{r=0}^{n+1}d_r^2
=\binom{2n}{n}-\binom{2n}{n-1}
=\frac1{n+1}\binom{2n}{n}=\operatorname{Cat}_n.
\]

这与 Gao-Rouze (2022), Eq.(14) 的 complete Pimsner-Popa index 一致，但上述证明独立给出本项目需要的全参考特例。特别在 singlet A_n 上，S_n twirl 就是完整逻辑替换，完全指数为 d_n^2，最大熵损失为 2log d_n=2n-O(log n)。因此只保留 carrier 的群表示近似不能无代价消去逻辑重数。另一方面，对 singlet 输入 SU(2) twirl 本来就不改变态，其多项式指数本身没有控制尚余的逻辑优化。

## O5. 用真实全局 Pauli aliases 改善完全正序下界

此节是对 Round14 全局 Pauli alias 恒等式的定量延伸。没有声称下面常数是 K_p 的最优 replacement 成分。

令 D=2^n。四个全局 Pauli 项组成 projective 群 G={I^n,X^n,Y^n,Z^n}。在完整 singlet 上，每个 G 元素只作用一个标量相位，因此同一 orbit O 的四个 Pauli word 在逻辑嵌入后作用相同的 isometry（差相位）。于是
\[
K_p=\sum_O q_O(p)\operatorname{Ad}_{P_O V},\quad
q_O=\sum_{P\in O}(1-p)^{N_I(P)}(p/3)^{n-N_I(P)}.
\tag{O18}
\]
乘全局 Pauli 依次将四种 letter 变成 identity，因此若 a=3(1-p)/p>1，
\[
q_O=(p/3)^n\sum_{a'=0}^3 a^{N_{a'}(P)},\qquad\sum_{a'}N_{a'}=n.
\tag{O19}
\]
在均匀 Pauli 权重下，同一 orbit 的系数是 4/D^2，且均匀 twirl 限制输入后正是完整物理替换 T_phys(X)=Tr(X)I_D/D。因此
\[
\boxed{K_p\succeq_{\rm CP}c_n(p)\mathcal T_{\rm phys},\quad
c_n(p)=\frac{D^2}{4}\min_O q_O(p).}\tag{O20}
\]
证明：逐 orbit 相减，所有 Kraus 系数 q_O-c_n 4/D^2 非负。

若两个 letter 计数 x>=y+2，将 (x,y) 改成 (x-1,y+1) 会令 sum a^N 减少，因为
\[
a^x+a^y-a^{x-1}-a^{y+1}=(a-1)(a^{x-1}-a^y)>0.
\]
故最小值在四计数尽量平衡处达到。写 n=4k+r，r=0 或2，则
\[
\boxed{c_n(p)=4^{n-1}(p/3)^n a^k[(4-r)+ra].}\tag{O21}
\]
特别当 4|n，
\[
\boxed{c_n(p)=[4(p/3)^{3/4}(1-p)^{1/4}]^n.}\tag{O22}
\]
相较于未使用 singlet 的原始下界 (4p/3)^n，改进因子在 r=0 时是 a^(n/4)>1。AM-GM 给 4(p/3)^(3/4)(1-p)^(1/4)<=1，等号仅在 p=3/4；本项目 0<p<1/4 时仍严格指数小。

O20 对任意参考成立，且给出
\[
I(R:B)_p\le(1-c_n)I(R:A),\qquad
\boxed{I(R:E)_p\ge2c_n S(\tau)}
\tag{O23}
\]
（后一式 R 纯化 tau）。第一式证明：把 K_p 写为 c_n T_phys+(1-c_n)Lambda，给混合分支一个输入独立经典旗标，使用 DPI 与参考互信息的 direct-sum 表达，得 I(R:B)<= (1-c_n)I(R:Lambda(A)) <=(1-c_n)I(R:A)。纯态互补给后一式。

等价的操作解释：在上述 channel mixture 的 Stinespring 中，替换分支的环境完整携带输入 A；环境可测量分支并在概率 c_n 下精确恢复 A，含完整参考。所有 Stinespring 仅在实际支撑上差等距嵌入，因此这是原真实环境上的合法 CPTNI 后处理，而非额外拥有 classical error label。无需声称该 herald 成功率最优。

O23 的一个严格有限块推论是：任意 rank>1 输入 S>0 都有严格正泄漏，因此全正噪声下不存在完整误差集上的非平凡 exact decoupling。它与渐近近最优 ell=o(n) 完全相容，且 c_n 指数小，尚不足以产生有效 fusion 尾。

## O6. 一个实际最大 spin 分支的显式概率

完整对称输出 j=n/2 的重数为一，因而该分支 Bob 是输入独立替换，环境完整携带逻辑输入。其概率可精确求出：
\[
\boxed{\gamma_{n/2}(p)=(n+1)[(1-2p/3)(2p/3)]^{n/2}.}\tag{O24}
\]
证明：Pi_sym=(n+1)int dg |g0>^(tensor n)<g0|^(tensor n)。对任意 singlet tau，输出亦集体 invariant，故
\[
\gamma_{n/2}=(n+1)\operatorname{Tr}[\tau\,N_p(|0\rangle\langle0|)^{\otimes n}].
\]
N_p(|0><0|)=diag(a_0,b_0)，a_0=1-2p/3,b_0=2p/3。singlet 支撑于总 J_z=0，每个 computational basis 分量正有 n/2 个零和一，所以该乘积对 singlet 子空间作用为 (a_0 b_0)^(n/2) I。得 O24。

因此另有 ell>=2 gamma_(n/2) S。此界也是指数小；有时弱于 O23。其意义是用全部实际 spin 分支而非粗 Kraus 支撑得到直接、全块长的完整参考恢复支。

## O7. 与主控最大点条件的接口及尚缺步骤

主控在本轮重新核对第十三轮的变分公式：若 tau 为 t_K 的精确最大点，在其支撑 P 内的任意 sigma 满足
\[
D(\sigma\Vert\tau)+2D(K^c\sigma\Vert K^c\tau)
\le2D(K\sigma\Vert K\tau).
\tag{O25}
\]
本分支没有独立承担主控的变分证明；其数学接口在此明确。由 DPI，立即有
\[
D_E\le\tfrac12D_A,\qquad D_B\ge\tfrac12D_A+D_E.
\tag{O26}
\]
对于每个 traceless Hermitian supported tangent X，实际补道的方向矩阵为
\[
[K_p^c(X)]_{PQ}=\sqrt{w_Pw_Q}\operatorname{Tr}[X V^\dagger Q^\dagger P V].
\tag{O27}
\]
若 Omega_rho(Y)=int_0^1 rho^s Y rho^(1-s) ds，则 BKM 条件是
\[
2\langle KX,\Omega_B^{-1}KX\rangle
-2\langle K^cX,\Omega_E^{-1}K^cX\rangle
\ge\langle X,\Omega_\tau^{-1}X\rangle.
\tag{O28}
\]
此处 inverse 和 trace 都在相应固定支撑内。O27 保留所有实际权重和全部非交换压缩算子；它给了一个 Q-free 的完整高阶测试。要导出有效跨块比较，还须证明这个 weighted BKM 限制怎样约束 maximizing support 及其跨块条件相关。不能仅从熵率或 O28 直接宣布 rank 控制，也不能只保留低阶 Pauli 矩阵。

当前结论：O2/O5/O7 精确定位了有利共同部分；O12/O13 把它留在必须研究的重数通道；O16/O17 解释群平均常数的真实规模；O20-O24 给出利用 actual singlet 权重的显式严格有限块界。但尚未把 O25-O28 的最大点结构与 O6 的剩余共同缺陷接成次线性有效误差。本分支不声称最终 tight bound 闭合。

## O8. 真正的总 spin 闭合：autonomous birth-death chain 与量子重数传输

本节是比 O3 的静态表示更强的动态结论。仅微分 gamma_j(s) 的静态平均会出现未定号的 gamma'_j 项；下面用实际噪声 semigroup 给出精确的 transition instrument，并为合并历史支付显式非负 CMI。没有把逻辑重数经典化。

定义 physical SU(2)-invariant 输入的一般块
\[
\iota_j(X)=\frac{I_{H_j}}{d_j}\otimes X,
\qquad
\mathcal Q^h_{k\leftarrow j}(X)
=\operatorname{Tr}_{H_k}\bigl[\Pi_k\mathcal D_h^{\otimes n}(\iota_j(X))\Pi_k\bigr].
\tag{O29}
\]
这是 M_(n,j)->M_(n,k) 的 CP map。它的 trace effect 与 S_n 在 M_(n,j) 上的不可约表示对易：因为 Pi_k 与 physical permutations 对易，D_h^n 与它们协变，I_Hj/d_j 不变。Schur 引理给
\[
\operatorname{Tr}\mathcal Q^h_{k\leftarrow j}(X)
=\beta_{k|j}(h)\operatorname{Tr}X,
\quad \beta_{k|j}\ge0,\quad\sum_k\beta_{k|j}=1.
\tag{O30}
\]
故非零概率时
\[
\Lambda^h_{k\leftarrow j}:=\mathcal Q^h_{k\leftarrow j}/\beta_{k|j}(h)
\tag{O31}
\]
是归一化 CPTP map。分支概率与 X、其混合性及所有外部参考均无关。

由于 D_h^n 保持 SU(2)-invariant algebra，各 intermediate k 块恰有 I_Hk/d_k tensor Q_k 的形状。所以真正 semigroup composition 给出 quantum-instrument law
\[
\boxed{\mathcal Q^{h+t}_{l\leftarrow j}
=\sum_k\mathcal Q^h_{l\leftarrow k}\circ\mathcal Q^t_{k\leftarrow j}.}\tag{O32}
\]
取 trace，得到真正 autonomous stochastic semigroup
\[
\boxed{\beta(h+t)=\beta(h)\beta(t),\quad
\gamma_j(s)=\beta_{j|0}(s).}\tag{O33}
\]
这不是仅对 permutation-invariant 输入成立：sigma on M_(n,j) 可以是任意矩阵，与任意大参考纠缠。只有 SU(2) carrier 形状被平均；所有非交换逻辑重数均保留。

### O8a. 生成元的解析推导

设 m=n/2，总 spin j=0,...,m。噪声时间生成元为 L=sum_i(T_i-id)。一次 T_i 只改变一个 qubit，余下 n-1 个 spin 的 l 保持。角动量耦合只能有 l=j-1/2 或 j+1/2，并且 j'=l+-1/2，因此 spin chain 只允许相邻跳跃。

因为概率独立于重数输入，可以在 normalized isotypic state Pi_j/(d_j m_(n,j)) 上计算。对余下 n-1 系统的 spin l，其先验权重是
\[
\frac{m_{n-1,l}}{m_{n,j}},
\qquad m_{n,j}=m_{n-1,j-1/2}+m_{n-1,j+1/2}.
\tag{O34}
\]
在一个固定 l copy，partial trace of Pi_j 为 d_j I_l/d_l；所以 T_i 后 qubit 为 I_2/2，rest carrier 为 I_l/d_l。新耦合 spin j' 的概率精确为 d_(j')/(2d_l)。于是
\[
P^{(T_i)}_{j'|j}
=\sum_{l:\ j,j'\in\{l-1/2,l+1/2\}}
\frac{m_{n-1,l}}{m_{n,j}}\frac{2j'+1}{2(2l+1)}.
\tag{O35}
\]
所有 n 个 site 的贡献相同。故 offdiagonal rates 为
\[
\begin{aligned}
r_{j+1,j}
&=n\frac{m_{n-1,j+1/2}}{m_{n,j}}\frac{2j+3}{4(j+1)},\\
r_{j-1,j}
&=n\frac{m_{n-1,j-1/2}}{m_{n,j}}\frac{2j-1}{4j}\quad(j>0).
\end{aligned}\tag{O36}
\]
由 binomial multiplicity formula 得
\[
\frac{m_{n-1,j+1/2}}{m_{n,j}}
=\frac{2j+2}{2j+1}\frac{n/2-j}{n},
\quad
\frac{m_{n-1,j-1/2}}{m_{n,j}}
=\frac{2j}{2j+1}\frac{n/2+j+1}{n}.
\]
代入得到全 n 精确 rates：
\[
\boxed{r_{j+1,j}=\frac{(n/2-j)(2j+3)}{2(2j+1)},}\tag{O37}
\]
\[
\boxed{r_{j-1,j}=\frac{(n/2+j+1)(2j-1)}{2(2j+1)}\quad(j\ge1).}\tag{O38}
\]
边界 r_(-1,0)=r_(m+1,m)=0，r_jj=-(r_(j+1,j)+r_(j-1,j))。j=0 不能把 O38 的有理表达式直接外推；正确 r_(1,0)=3n/4。

stationary law 是
\[
\pi_j=\frac{(2j+1)m_{n,j}}{2^n},\quad
\pi_j r_{j+1,j}=\pi_{j+1}r_{j,j+1}.
\tag{O39}
\]
第一式来自 physical maximally mixed fixed point；第二式也可从 O36 的同一 shared l 直接验证，因此 chain reversible 且 irreducible。

### O8b. 精确二阶宏观量与作用域

对 j>0，
\[
r_++r_-=(n-1)/2,\quad
r_+-r_-=-j-1/2+\frac{n+1}{2j+1}.
\tag{O40}
\]
设 z(j)=j(j+1)，由 z(j+1)-z(j)=2(j+1)、z(j-1)-z(j)=-2j，O37/O38 给
\[
(\mathscr L z)(j)=-2z(j)+3n/2,
\tag{O41}
\]
边界 j=0 直接由 2r_(1,0)=3n/2 验证。初始 singlet z(0)=0，因此
\[
\boxed{\mathbb E_s[J(J+1)]=\frac{3n}{4}(1-e^{-2s}).}\tag{O42}
\]
这是真实全部输入都相同的宏观响应，非数值拟合。它确定总 spin 典型尺度为 sqrt(n)，但绝不确定重数上的参考互信息或目标 t。

## O9. 真实 transition instrument 的信息损失分解

令 C,Y 为任意量子系统。实际 singlet 输出可以写为
\[
\rho_{CYB}=\bigoplus_j\gamma_j\frac{I_{H_j}}{d_j}\otimes\rho^j_{CYM_j},
\quad \rho^j_{CY}=\rho_{CY}\text{ 对全部 }j.
\tag{O43}
\]
第二条是 normalized spin branch CPTP 的直接结果；例如 Y=另一块 Bob、C=完整 R 时成立。

对增量 h，暂在数学上保留旧旗标 J，新的旗标 K 与重数输出 M_K 由 O29-O31 产生：
\[
\sigma_{CYJKM_K}
=\sum_{j,k}\gamma_j\beta_{k|j}(h)|j,k\rangle\langle j,k|
\otimes(\mathrm{id}_{CY}\otimes\Lambda^h_{k\leftarrow j})(\rho^j).
\tag{O44}
\]
J,K 的联合概率与 CY 完全独立。忘掉旧 J、补上新的 carrier I_Hk/d_k 后就是实际 D_h^n(rho)，没有改动物理信道。对旗标 independent CY 的 direct-sum 信息公式给
\[
I(Y:B|C)_\rho=\sum_j\gamma_j I(Y:M_j|C)_{\rho^j},
\]
\[
I(Y:JKM_K|C)_\sigma
=\sum_{j,k}\gamma_j\beta_{k|j}I(Y:M_K|C)_{\Lambda_{k\leftarrow j}\rho^j}.
\]
再用 I(Y:JKM|C)-I(Y:KM|C)=I(Y:J|CKM)，精确得到
\[
\boxed{\begin{aligned}
I(Y:B_s|C)-I(Y:B_{s+h}|C)
={}&\sum_{j,k}\gamma_j\beta_{k|j}
\bigl[I(Y:M_j|C)_{\rho^j}
-I(Y:M_K|C)_{\Lambda_{k\leftarrow j}\rho^j}\bigr]\\
&+I(Y:J|CKM_K)_\sigma.
\end{aligned}}\tag{O45}
\]
所有右端项非负：每个 Lambda 是局部 CPTP，作用于 Y,C 之外；最后一项由 SSA。C 可以是完整大参考，无需与 Y 经典或可分。

O45 的物理含义是：真实增噪的跨块条件信息损失分为重数通道内部的不可恢复损失，以及合并不同旧 spin 历史后失去的信息。单独对 gamma_j 加导数的未定号项因此有了精确非负记账；不需要假设每个归一化 Phi_j(s) 自身为 semigroup。

该历史旗标只是计算辅助对象，不能作为原 LOCC 协议的免费资源。O45 是原信道信息差的恒等式，最后 CMI 完整支付忘掉它的代价。下一小节给出该经典历史项的显式对数界；有效局部重优化仍须控制 multiplicity channel 内部的量子条件相关。

### O9a. 一个完整有限增噪步骤只需支付显式对数历史成本

O45 的最后一项事实上有直接有效上界。设 sigma 的 classical J,K 联合分布为 gamma_j beta_(k|j)，则
\[
\boxed{0\le I(Y:J|CKM_K)_\sigma
\le H(J|K)_\sigma\le H(J)\le\log(n/2+1).}\tag{O46}
\]
证明：J 是 classical，故任意量子 Z 下 S(J|Z)>=0（cq Holevo 上界）。所以
\[
I(Y:J|CKM)=S(J|CKM)-S(J|YCKM)
\le S(J|CKM)\le S(J|K)=H(J|K),
\]
第二个不等式为 SSA。K 亦为 classical，故最后使用 classical entropy bound。

因此，对单个实际增噪步骤 s->s+h，无须逐步细化为指数大的条件态历史，就可得到
\[
\begin{aligned}
0\le{}&I(Y:B_s|C)-I(Y:B_{s+h}|C)\\
&-\sum_{j,k}\gamma_j\beta_{k|j}
\{I(Y:M_j|C)_{\rho^j}-I(Y:M_K|C)_{\Lambda\rho^j}\}
\le{}&H(J|K)\le\log(n/2+1).
\end{aligned}\tag{O47}
\]
这是一个显式、全参考、有限块的信息 reduction。它仍保留全部大的 quantum multiplicity register；不声称其中的量子损失可由 spin 随机过程计算。

对两块分别施行一个有限增噪步骤并保留各自旧旗标，可依次忘掉两个旧旗标。对 I(B_1:B_2|C) 的额外差额每次都是一个 classical-quantum CMI，分别不超过 H(J_1)、H(J_2)，总成本至多 2log(n/2+1)。这给出 cross-block 条件信息的相同有限误差 reduction。反复保留整个路径的成本不能自动以单步 O(log n) 代替；如要做多尺度累计，仍需控制步骤数和所有保留条件。

### O9b. 可以允许旧 spin 与外部量子条件系统相关

O45/O46 实际只要求初始 joint state 对 B 单独的 collective SU(2) 旋转不变，不必要求 O43 中各 rho_CY^j 相同。一般 invariant state 仍有
\[
\rho_{CYB}=\bigoplus_j\gamma_j I_{H_j}/d_j\otimes\rho^j_{CYM_j},
\]
但 CY 边缘可依赖 j。此时 direct-sum chain rule 给
\[
I(Y:B|C)=I(Y:J|C)+\sum_j\gamma_j I(Y:M_j|C)_{\rho^j}.
\]
transition beta_(k|j) 与 conditional quantum state 无关，故在 O44 的 sigma 中
\[
I(Y:K|CJ)=0,\quad I(Y:JK|C)=I(Y:J|C).
\]
因此前后保留历史旗标时，这些额外的 I(Y:J|C) 完全抵消，O45 的相同公式仍成立；随后忘掉 J 的成本仍由 O46 控制。这个推广不需要任何小维数或经典化的 C。

作用域边界：若 C/Y 包含本块自己的完整过去环境，joint state 未必在只旋转 B 时不变（它一般只在 Bob 和环境共同旋转时 invariant，且可有跨 spin 相干），因此不能自动调用本小节。原问题 C=完整输入参考 R、Y=另一块 Bob 或其完整环境时满足所需不变性。

## O10. 全 singlet 域上的任意 replacement 成分都至多指数小

O20 给出一个指数小但改进的实际 CP 下界。本节证明：只要要求 CP 比较覆盖整个完整 singlet 输入域，任何 input-independent replacement component 都不可能具有多项式大小。这个障碍不适用于只在最优支持或近最优输入类上的非线性比较。

设 n>=4 偶数，0<p<3/4，lambda=1-4p/3>0。令 sigma_B 是任意固定输出态，c>=0，且
\[
K_{n,p}\succeq_{\rm CP}c\mathcal R_{\sigma_B},
\qquad\mathcal R_\sigma(X)=\operatorname{Tr}(X)\sigma_B.
\tag{O48}
\]
由 trace preservation，c<=1，若 c<1 可写 K=cR_sigma+(1-c)Lambda，Lambda CPTP。c=1 将使 K 为常数信道，与下面 O50 的两个不同输出测量概率矛盾，因此不影响后续比较。

取两个四-spin singlet：v_0=singlet_(12) tensor singlet_(34)，v_1 为两个 triplet spin1 carrier 耦合为总 spin0，即
\[
|v_1\rangle=\frac1{\sqrt3}
\bigl(|00\rangle|11\rangle+|11\rangle|00\rangle
-|t_0\rangle|t_0\rangle\bigr),
\quad |t_0\rangle=(|01\rangle+|10\rangle)/\sqrt2.
\tag{O49}
\]
它们均属于 A_4，且 pair12 的 SWAP 本征值分别为 -1,+1，故正交。物理观测 singlet-projector P_s=(I-SWAP_12)/2 只作用 Bob 的两个 qubit。由于
\[
\mathcal N_p^{*\otimes2}(\mathrm{SWAP})
=\lambda^2\mathrm{SWAP}+(1-\lambda^2)I/2,
\]
测量 P_s 的概率分别为
\[
a=\frac{1+3\lambda^2}{4},\qquad
b=\frac{1-\lambda^2}{4},\quad a-b=\lambda^2>0.
\tag{O50}
\]
这是实际 Bob 测量，不需要知道错误标签或访问环境。

令 M=floor(n/4)，取输入 |v_0>^(tensor M) 与 |v_1>^(tensor M)，n mod4=2 时再 tensor 同一个固定 singlet pair。这两个输入都合法嵌入完整 A_n。每个四-spin 块独立测量 P_s，所得分布为 Bernoulli(a) 与 Bernoulli(b) 的 M 次乘积。

定义其单块 Bhattacharyya coefficient
\[
\mathcal B(p)=\sqrt{ab}+\sqrt{(1-a)(1-b)}<1.
\tag{O51}
\]
等先验 classical Bayes error 满足 min(x,y)<=sqrt(xy)，所以
\[
P_e^{\rm classical}
=\tfrac12\sum_z\min(P_a^{\otimes M}(z),P_b^{\otimes M}(z))
\le\tfrac12\mathcal B(p)^M.
\tag{O52}
\]
另一方面，O48 对两输出差给
\[
\tfrac12\|K(\rho_0)-K(\rho_1)\|_1\le1-c.
\]
于是其 optimal Helstrom error P_e^H=[1-||outputdifference||_1/2]/2 满足 c<=2P_e^H；再用 P_e^H<=P_e^classical 得
\[
\boxed{c\le\mathcal B(p)^{\lfloor n/4\rfloor}.}\tag{O53}
\]
甚至有简单指数形式。对两个 classical distributions P,Q，Cauchy-Schwarz 给
\[
\tfrac12\sum|P-Q|
\le\sqrt{1-(\sum\sqrt{PQ})^2}.
\]
在 O50 的 Bernoulli 分布中 TV=a-b=lambda^2，因此 B(p)<=sqrt(1-lambda^4)<=exp(-lambda^4/2)，从而
\[
\boxed{c\le\exp[-\tfrac12\lfloor n/4\rfloor(1-4p/3)^4].}\tag{O54}
\]
若 p 在本项目任意紧区间 I subset(0,1/4)，lambda>=2/3，指数可对 I 一致。故以覆盖所有合法输入的全块 replacement/Doeblin 成分作为唯一主桥梁，会内在地付出指数小系数；仅改善 O20 的 orbit 估计不能将其变成次线性有效 fusion 尾。

O53/O54 是全输入 CP map 比较的严格 no-go，不是最终容量 lower/upper bound，也不否定保留所有量子条件系统的局部响应不等式、最大点支持条件或合法外部重优化。这两个输入不被宣称近最优。



\clearpage

# C: lawful local comparison, averaged noise control, and complete shifted fusion

All entropies and logarithms are base two unless `ln` is written. The physical channel is the frozen total-Pauli-probability channel. Statements below are classified. No final tight capacity is claimed.

## C1. Exact finite-block regularity in entropy coordinates [rederived]

Let `h(p)=h_4(p)=h_2(p)+p log_2 3`. For any fixed physical L-qubit input rho, use the same canonical Pauli Stinespring and the same physical maximally mixed reference. Define

\[
D_B(p)=D(N_p^{\otimes L}(\rho)\Vert I/2^L),\quad
D_E(p)=D(N_p^{c\otimes L}(\rho)\Vert \operatorname{diag}(w_p^{\otimes L})).
\]

The diagonals of the environment state are the actual Pauli weights, independent of rho. Consequently

\[
D_E=Lh(p)-S(E_p),\quad D_B=L-S(B_p),\quad
\ell_p=S(\rho)+Lh(p)-L-D_E(p)+D_B(p). \tag{C1}
\]

For `p<q<3/4`, the real composition `N_q=N_r N_p` gives Bob degradation, so D_B(q)<=D_B(p). A concatenated Stinespring shows that the complete complement at q can be degraded to the complete complement at p. This same map sends the environment output of the maximally mixed input to the corresponding earlier reference, so D_E(q)>=D_E(p). Also I(R:E_q)>=I(R:E_p) by Bob degradation and pure-state complementarity. Hence

\[
0\le\ell_q-\ell_p\le L[h(q)-h(p)],\qquad
0\le t_p(\rho)-t_q(\rho)\le2L[h(q)-h(p)]. \tag{C2}
\]

Taking maxima over any FIXED lawful input domain preserves these inequalities. In particular

\[
0\le a_n(p)-a_n(q)\le2n[h(q)-h(p)],\quad
0\le b_n(p)-b_n(q)\le4n[h(q)-h(p)]. \tag{C3}
\]

Both differences `b_n(p)-b_n(q)` and `2a_n(p)-2a_n(q)` belong to the SAME interval `[0,4n(h(q)-h(p))]`. Subtract them, rather than adding their absolute bounds:

\[
\boxed{|G_n(p)-G_n(q)|\le4n|h(p)-h(q)|.} \tag{C4}
\]

Thus `g_n(x)=G_n(h^{-1}(x))/n` is nonnegative and 4-Lipschitz on every compact subinterval of `(0,3/4)`. Nonnegativity follows from lawful product inputs. No Q or asymptotic convergence is used.

## C2. An effective NOISE-AVERAGED bridge implies a pointwise all-p bridge [conditional theorem]

Let `I` be a compact interval strictly inside a larger compact `J` inside `(0,1/4)`. Write

\[
d=\operatorname{dist}(h(I),\partial h(J))>0.
\]

Suppose an independently proved physical estimate gives a known epsilon_n>=0 with

\[
\int_J G_n(p)h'(p)\,dp\le n\varepsilon_n. \tag{C5}
\]

For any `x in h(I)` and `0<r<=d`, C4 implies `g_n(y)>=g_n(x)-4|y-x|`. Integrate over `[x-r,x+r]`:

\[
\varepsilon_n\ge\int_{x-r}^{x+r}g_n(y)dy
\ge2r g_n(x)-4r^2.
\]

Therefore

\[
\boxed{\sup_{p\in I}\frac{G_n(p)}n
\le\frac{\varepsilon_n}{2r}+2r.} \tag{C6}
\]

If `epsilon_n<=4d^2`, choose `r=sqrt(epsilon_n)/2`, obtaining

\[
\boxed{\sup_{p\in I}G_n(p)\le2n\sqrt{\varepsilon_n}.} \tag{C7}
\]

For epsilon_n=0, continuity gives G_n=0 on I directly. In particular, an explicit averaged bound `epsilon_n<=C n^{-alpha}`, `alpha>0`, gives the pointwise bound `G_n<=2 sqrt(C) n^{1-alpha/2}` beyond the COMPUTABLE threshold at which `C n^{-alpha}<=4d^2`.

This is a rigorous alternative bridge from physical area estimates to uniform pointwise bounds. C5 has NOT been proved for the actual optimized G_n. Its optimization order must be retained: `integral max_tau` cannot be replaced by `max_tau integral`. Fixed-input area constraints alone do not prove C5 when the maximizer varies with p.

## C3. Noise-buffer comparison and its explicit payoff [conditional theorem]

Suppose, independently, that for `0<eta<eta_0` and p in I,

\[
b_n(p)\le2a_n(p-\eta)+r_I(n,\eta). \tag{C8}
\]

By C3,

\[
G_n(p)\le4n[h(p)-h(p-\eta)]+r_I(n,\eta). \tag{C9}
\]

On an extended compact interval containing all `p-eta`, set `L_h=sup |h'|`, an explicit finite constant since `h'(u)=log_2[3(1-u)/u]`. If

\[
r_I(n,\eta)\le C_I n^{1-\alpha_0}\eta^{-\beta},
\quad0<\alpha_0\le1,\quad\beta\ge0,
\]

then for `eta=n^{-alpha_0/(beta+1)}` once this is below eta_0,

\[
\boxed{G_n(p)\le(4L_h+C_I)n^{1-\alpha},\quad
\alpha=\frac{\alpha_0}{\beta+1}>0.} \tag{C10}
\]

This calculation is effective and independent of unknown Q. The physical estimate C8 with such r remains OPEN. A comparison valid only for a fixed nonvanishing eta is insufficient to close the original same-p target.

## C4. Appending an input costs at most its log dimension in the NEEDED direction [proved]

Let rho_XY be arbitrary, let N act on X and M on Y, and let k=log dim Y. Purify rho_XY by R. After N alone, RY is a full purifier of rho_X and

\[
I_c(\rho_X,N)=-S(RY\mid B_X),\qquad
I_c(\rho_{XY},N\otimes M)=-S(R\mid B_XB_Y).
\]

Processing Y by M does not change the RB_X marginal. Strong subadditivity and the dimension bound yield

\[
\begin{aligned}
I_c(\rho_{XY},N\otimes M)-I_c(\rho_X,N)
&\ge-S(R\mid B_X)+S(RY\mid B_X)\\
&=S(Y\mid RB_X)\ge-k.
\end{aligned}
\]

Thus

\[
\boxed{I_c(\rho_{XY},N\otimes M)\ge I_c(\rho_X,N)-\log\dim Y.} \tag{C11}
\]

This is the one-sided bound required for singlet completion. The proof does NOT establish the stronger absolute-value statement sometimes used in inherited shorthand. We do not need or import its upper sign.

## C5. Complete fusion, including all spin-label coherences [independently rederived]

First let parent length be `2n` with n even. Schur-Weyl decomposition gives

\[
H_n=\bigoplus_{j=0}^{n/2}V_j\otimes M_{n,j},\quad
d_j=2j+1,\quad m_{n,j}=\binom n{n/2-j}-\binom n{n/2-j-1}.
\]

The COMPLETE parent singlet space is `directsum_j M_(n,j) tensor M_(n,j)`, with physical fusion `|Omega_j>_(V_jV_j) tensor I`. All j,j' coherences are initially present. Let Q_>J denote its high-half-spin projector. The physical permutation action on the complete singlet is the irreducible S_(2n) representation [n,n], hence

\[
\frac1{(2n)!}\sum_\pi U_\pi^\dagger Q_{>J}U_\pi
=\beta_{n,J}I,\quad
\beta_{n,J}=\frac{\sum_{j>J}m_{n,j}^2}{\mathrm{Cat}_n}. \tag{C12}
\]

For each input, one SINGLE permutation has tail mass <=beta. It preserves the score exactly because iid depolarizing noise is permutation covariant; no permutation-mixture cost is charged or presumed harmless. The elementary binomial bounds give

\[
\beta_{n,J}\le2(n+1)^3e^{-4(J+1)^2/n}. \tag{C13}
\]

Define the computable integer J_n as the smallest `J in {0,...,n/2}` for which the exact rational beta_(n,J)<=1/(n+1)^2. The estimate implies

\[
J_n\le\min\left\{\frac n2,
\left\lceil\sqrt{\frac n4\ln(2(n+1)^5)}\right\rceil\right\}. \tag{C14}
\]

Twirl only the first half collectively by SU(2), after the selected permutation. This gives the exact state

\[
\sigma=\bigoplus_j p_j\,\pi_{V_j}\otimes\pi_{V_j}\otimes\tau_j.
\]

Its input orbit Holevo entropy obeys

\[
\chi_A=S(\Delta_j\tau)-S(\tau)+2\sum_jp_j\log d_j
\le H(p)+2\sum_jp_j\log d_j
\le\log K_n,\quad K_n=\sum_jd_j^2=\binom{n+3}3. \tag{C15}
\]

True complement covariance and DPI give `0<=chi_B,chi_E<=chi_A`. For t=2Ic-S,

\[
t(\sigma)-t(\rho)=2\chi_B-2\chi_E-\chi_A,
\quad t(\rho)\le t(\sigma)+3\log K_n. \tag{C16}
\]

For the orthogonal input-sector mixture, with no assumption that outputs carry perfect sector flags,

\[
t(\sigma)=\sum_jp_jt(\sigma_j)+2\chi_B(j)-2\chi_E(j)-H(p)
\le\sum_jp_jt(\sigma_j)+H(p). \tag{C17}
\]

Each high-spin term has t<=2n. Take the maximum over the actual positive-weight low-spin candidates AND an external j=0 pure input of score zero. This maximum is >=0, so replacing the low-spin weighted average by it is valid even when all actual candidates have negative scores. Therefore some lawful low-spin multiplicity state (not necessarily one of the actual conditional tau_j of the original input), with j<=J_n, has

\[
t(\rho)\le t(\pi_j\otimes\pi_j\otimes\tau_j)
+3\log K_n+\log(n/2+1)+2n\beta_{n,J_n}. \tag{C18}
\]

Purify each old spin-j carrier by 2j added physical spins in their symmetric spin-j irrep, coupling each pair into a singlet. This extends the old physical state: tracing the added spins gives the two independent maximally mixed old carriers and the unchanged logical tau_j. There are k=4j appended physical qubits in total. C11 gives the coherent-information loss <=4j. The input entropy falls by exactly 2log d_j, so

\[
t(\text{completed})\ge t(\text{old})-8j+2\log d_j
\ge t(\text{old})-8J_n. \tag{C19}
\]

The new halves are physical singlets of size n+2j. Pad each half to m=n+2J_n with pure two-qubit singlets. A product pure input has Ic=0 even after its noisy channel (Bob and environment entropies agree), so this padding preserves t exactly. Consequently the UNCONDITIONAL complete-domain reduction is

\[
\boxed{a_{2n}(p)\le b_{n+2J_n}(p)+F_n,}\quad
F_n=3\log\binom{n+3}3+\log(n/2+1)+2n\beta_{n,J_n}+8J_n. \tag{C20}
\]

All multiplicities and the true carrier purifiers are retained. The right-hand b has a SHIFTED half-length; C20 is not a same-length identity involving b_n.

## C6. Explicit large-length improvement of the shifted fusion constants [proved]

For arbitrary even parent L, pad by at most one pure singlet to `L'=4 ceil(L/4)`, and set n=L'/2 (even), m(L)=n+2J_n. Then a_L<=a_L' and C20 applies. Let

\[
\phi(L)=\sqrt{L\log_2(L+1)}.
\]

For L>=8192, n<=0.501L, `ln[2(n+1)^5]<=6ln(L+1)`, and ln2<0.7, so C14 gives

\[
J_n\le\tfrac12\sqrt{6\cdot0.501\cdot0.7}\,\phi(L)+1
<0.726\phi(L)+1\le\phi(L). \tag{C21}
\]

The last inequality uses phi(L)>=4. Moreover x->log_2(x+1)/x decreases and

\[
\frac{\log_2(L+1)}L\le\frac{\log_2(8193)}{8192}
<\frac{14}{8192}<\frac1{400},
\quad\log_2(L+1)\le\phi(L)/20. \tag{C22}
\]

Since binom(n+3,3)<=(n+3)^3, n+3<=L+3<=(L+1)^2, and 2n beta<=1/2,

\[
F_n\le19\log_2(L+1)+\tfrac12+8\phi(L)
\le9\phi(L), \tag{C23}
\]

where 1/2<=phi(L)/20 follows from phi(L)>=10. Also

\[
L/2\le m(L)\le L/2+1+2\phi(L)\le L/2+3\phi(L),
\quad2m(L)-L\le6\phi(L). \tag{C24}
\]

Thus, for every even L>=8192 and every actual p,

\[
\boxed{a_L(p)\le2a_{m(L)}(p)+G_{m(L)}(p)+9\phi(L),
\quad L/2\le m(L)\le L/2+3\phi(L)<3L/4.} \tag{C25}
\]

This independently audits the complete-domain shift and sharpens inherited loose constants 27/5 to 9/3 in the regime needed by N>=4096 descent. It does NOT bound G. With a_m/m<=1, normalize C25 to obtain

\[
\frac{a_L}L\le\frac{a_m}m+
15\sqrt{\frac{\log_2(L+1)}L}+\frac{G_m}L. \tag{C26}
\]

If a certified rate upper bound U<=1 is available, 15 can be replaced by 9+6U. This is a technical fusion improvement, not a new physical capacity converse.

## C7. Effective tail once a physical gain estimate exists [conditional theorem]

Let N>=4096 be even. Follow the actual m(L) descent until the child lies in [N,2N]. Every nonterminal parent is >2N and each child lies between L/2 and 3L/4. Put gamma=4/3, x=2N, A=log_2(x+1). The standard reversed-path integral estimate, applied to C26, gives the known fusion tail

\[
\boxed{E_{\rm fus}^{(16)}(N)=15\sqrt{\frac Ax}
\left[1+\frac2{\ln\gamma}\left(1+\frac1{\ln(x+1)}\right)\right].} \tag{C27}
\]

To verify: for t=xe^u, log_2(t+1)<=A+u/ln2, square-root concavity bounds the integral by `x^-1/2[2sqrt A+2/(ln2 sqrt A)]`; adding the first geometric term yields C27.

If G_n<=C_G n^(1-delta), 0<delta<=1, for n>=a COMPUTABLE n0 and all p in I, choose N>=max(4096,n0). Since m<=L and the power is nonnegative,

\[
\sum_{\rm path}\frac{G_{m(L)}}L
\le\frac{C_G(2N)^{-\delta}}{1-(3/4)^\delta}. \tag{C28}
\]

Using the inherited operational limit only at this final step, for `R_N=max_(N<=r<=2N, r even) a_r/r`,

\[
R_N(p)\le R(p)\le R_N(p)+E_{\rm fus}^{(16)}(N)
+\frac{C_G(2N)^{-\delta}}{1-(3/4)^\delta}. \tag{C29}
\]

Thus C5 with epsilon_n<=C n^-alpha and 0<alpha<=2 would supply C_G=2sqrt C and delta=alpha/2; C8 with the power tradeoff gives C_G=4L_h+C_I and delta=alpha_0/(beta+1). Neither physical hypothesis has been established, so C29 is not an achieved capacity interval. Matching a particular analytic rate additionally needs an achievability construction.

## C8. A finite Hadamard counterexample to tensorizing t [proved, outside frozen model]

Take a qubit phase-flip channel `H_z(rho)=(1-z)rho+z Zrho Z`, 0<z<1/2. Its complement is entanglement breaking: measuring the input in the Z basis and preparing `sqrt(1-z)|0> +/- sqrt(z)|1>` realizes it. Thus H_z is Hadamard, and the established strong-additivity theorem for coherent information applies to it. Nevertheless its entropy-penalized score does NOT tensorize. The proof below is finite and does not invoke capacity regularization.

### C8a. Exact one-use zero throughout a noise interval

Write `H_z=(1-2z)id+2z Delta_Z`, with Delta_Z the complete Z dephasing. A nonminimal but valid Stinespring has three Kraus operators

\[
\sqrt{1-2z}\,I,\quad\sqrt{2z}|0\rangle\langle0|,
\quad\sqrt{2z}|1\rangle\langle1|.
\]

It is an isometric extension of the canonical two-dimensional complement, not extra physical access. Measure its environment in the three Kraus labels. The identity-branch reference state is rho_R with probability 1-2z; each Z-measurement-branch reference state is pure because R purifies the entire one-qubit input and the measurement is rank one. The resulting reference-label Holevo information is exactly `2z S(rho)`. Data processing therefore gives

\[
\ell_z(\rho)\ge2zS(\rho),\qquad
t(\rho,H_z)\le(1-4z)S(\rho). \tag{C30a}
\]

For 1/4<=z<1/2, pure inputs attain zero while every input has t<=0, hence

\[
\boxed{A_1(z):=\max_\rho t(\rho,H_z)=0.} \tag{C30b}
\]

### C8b. A fully separable five-use input has strictly positive t

For odd k define the rank-two X-repetition flat input

\[
\tau_k=\tfrac12\bigl(|+\rangle^{\otimes k}\langle+|^{\otimes k}
+|-\rangle^{\otimes k}\langle-|^{\otimes k}\bigr).
\]

This mixed input is separable across every physical cut; its full reference purification is essential. Write x_e for the X-basis word obtained by applying Z^e to |+>^k. A Z-error pattern e produces the reference-Bob vector `(|0>x_e+|1>x_(e^c))/sqrt2`. The inner product of the vectors for e and f is `(delta_(e,f)+delta_(e^c,f^c))/2=delta_(e,f)`, including f=e^c. Hence all error-pattern vectors are orthonormal. A pattern e and its complement e^c form one syndrome pair, each pair's Bob block being maximally mixed on span{x_e,x_(e^c)}. Therefore

\[
\begin{aligned}S(B)&=1+H(\text{syndrome}),\quad S(RB)=H(\text{error pattern}),\\I_c&=1-H(\text{error pattern}\mid\text{syndrome}).\end{aligned}
\]

At k=5 the pair representatives have weights r=0,1,2 and multiplicity binom(5,r). Put `a_r=(1-z)^(5-r)z^r`, `b_r=(1-z)^r z^(5-r)`. Then the exact finite score is

\[
t(\tau_5,H_z^{\otimes5})
=1-2\sum_{r=0}^2\binom5r(a_r+b_r)
h_2\!\left(\frac{b_r}{a_r+b_r}\right). \tag{C30c}
\]

The standard-library rational certificate `certify_hadamard_and_singlet.py` uses an atanh logarithm series with explicit remainder to prove

\[
0.228925340464030<t(\tau_5,H_{1/4}^{\otimes5})
<0.228925340464031,
\]
\[
0.163630485892562<t(\tau_5,H_{13/50}^{\otimes5})
<0.163630485892563.
\]

For fixed input, t decreases under real phase-flip degradation; indeed `H_v=H_r H_u` for r=(v-u)/(1-2u) when u<=v<1/2. Combining the endpoint certificate with C30b gives the whole interval conclusion

\[
\boxed{A_1(z)=0,\quad A_5(z)\ge t(\tau_5,H_z^{\otimes5})>0.16,
\qquad z\in[1/4,13/50].} \tag{C30d}
\]

Thus Hadamard strong additivity of Ic, entanglement breaking of the complement, or separability of the mixed input alone cannot justify tensorization of t. This is an actual finite-channel scope barrier, outside the frozen depolarizing/singlet model. It does not refute eventual sublinear G_n or the buffered conjecture for actual K_n. The symbol z here is a phase-flip probability and must not be identified with the frozen total-Pauli p.

## C9. Natural physical-environment filtration violates generalized EAT's non-signalling premise [proved barrier]

Generalised entropy accumulation requires maps M_i with a channel R_i on old side information such that

\[
\operatorname{Tr}_{\text{new output, hidden memory}}M_i
=R_i\circ\operatorname{Tr}_{\text{old hidden memory}}. \tag{C30}
\]

Sequentially processing arbitrary correlated channel inputs with side information equal to only the accumulated physical environment does not satisfy this map identity: the next true complement depends on the next unprocessed input. This failure occurs on the actual lawful singlet domain, not merely on arbitrary physical qubits.

Use two orthogonal A_4 singlets: psi_0=s_12 s_34 and psi_1 the triplet-pair spin-zero state. Their first-pair expectations are `<Z_1 Z_2>_0=-1` and `<Z_1 Z_2>_1=1/3`. For P=Z_1 Z_2, the canonical four-qubit environment has the exact off-diagonal entry

\[
[N_p^{c\otimes4}(\psi_x)]_{I,P}
=\sqrt{w_Iw_P}\langle P\rangle_x,
\quad\sqrt{w_Iw_P}=\frac p3(1-p)^3.
\]

The two environments therefore differ in that entry by `-4p(1-p)^3/9`. Testing the norm-one Hermitian observable `|I><P|+|P><I|` gives

\[
\boxed{\tfrac12\|N_p^{c\otimes4}(\psi_0)-N_p^{c\otimes4}(\psi_1)\|_1
\ge\frac{4p(1-p)^3}{9}>0.} \tag{C31}
\]

Now hold the first block fixed and choose psi_0 or psi_1 for the next block. The previous physical environment is identical in both cases but the updated side information differs by C31. No single channel of old side information can generate both. Indeed any common candidate output is at trace distance at least `2p(1-p)^3/9` from at least one case, by the triangle inequality.

This refutes only the proposed unqualified application of GEAT to this natural filtration. One may enlarge side information or impose additional channel/state assumptions, but the change in the information objective and its cost must then be proved. The primary theorem itself remains valid.

## C10. Exact legal local-instrument Jensen certificates [proved interface]

Let an instrument on A_2 of tau_12 produce a classical outcome X and lawful conditional A_1 inputs sigma_(1,x). The averaged A_1 input is tau_1. Let X be carried classically through the true channel and complement. For any ensemble decomposition tau=sum p_x sigma_x,

\[
t(\tau)-\sum_xp_xt(\sigma_x)
=2I(X:B)-2I(X:E)-I(X:A). \tag{C32}
\]

Each sigma_x is a legal single-block input, so

\[
a_n-t(\tau_1)\ge
I(X:A_1)-2I(X:B_1)+2I(X:E_1). \tag{C33}
\]

The right-hand side need not be positive; the trivial instrument supplies zero. Independently choose an instrument on A_1 for a corresponding certificate of the second marginal. Inserting both into the exact score interaction gives a valid bound by actual measurable Holevo quantities. This is more concrete than simply renaming delta_i, because every instrument provides legal physical comparison states and an exactly computable certificate. The open problem is a uniform PERFORMANCE lower bound on the chosen certificates that pays the cross-block credit; C33 alone does not provide one.

## C11. What remains OPEN

The full-noise averaged optimized area estimate C5, an effective buffered comparison C8, and a legal local-instrument/quantum-conditioning mechanism uniformly paying the cross-block gain are all unproved. The new complete fusion constants and averaged-to-pointwise conversion remove avoidable technical requirements but do not supply the missing physical mechanism. No unknown Delta_n is used as an effective remainder.


\clearpage

# D: independent audit, actual sign certificates, and a nearoptimal padding boundary

All logarithms and entropies are in bits; exponential tail bounds use natural exp. Every physical noise parameter is total nonidentity Pauli probability. No final tight rate, effective gain bound, novelty, or priority is claimed. The all-n proofs below are analytic; finite scripts certify only their declared finite arithmetic.

## D1. Which two-parameter response has a fixed sign? [independently derived]

Let rho_(X1X2C) be arbitrary, with quantum C. Dilate independent local channels as X_i -> B_i F_i. Expanding four conditional mutual informations gives
\[
\begin{aligned}
&I(X_1:X_2|C)+I(B_1:B_2|C)
-I(B_1:X_2|C)-I(X_1:B_2|C)\\
&=S(CB_1B_2F_1)+S(CB_1B_2F_2)
-S(CB_1B_2)-S(CB_1B_2F_1F_2)\\
&=I(F_1:F_2|CB_1B_2)\ge0.
\end{aligned}\tag{D1}
\]
Thus both Bob cross-block MI M(s,t)=I(B1:B2) and quantum-conditioned M_R(s,t)=I(B1:B2|R) have nonnegative mixed rectangles along independently degraded local semigroups. At positive noise times they have nonnegative mixed derivatives.

However F(s,t)=I(R:B1B2) obeys the exact entropy identity
\[
F=I(R:B_1)+I(R:B_2)+M_R-M.\tag{D2}
\]
Its rectangle is the DIFFERENCE
\[
\Delta F=I(F_1:F_2|RB_1B_2)-I(F_1:F_2|B_1B_2),\tag{D3}
\]
with no universal sign. D2 below gives actual complete-singlet certificates of both signs. It would be erroneous to reject the generic positive rectangle D1 using a full-reference counterexample, or to transfer D1's sign to F.

## D2. Both signs on the ACTUAL A4 tensor A4 domain [exact finite certificate]

Choose normalized four-spin singlets
\[
|0_L\rangle=\tfrac12(|0101\rangle-|0110\rangle-|1001\rangle+|1010\rangle),
\]
\[
|1_L\rangle=\tfrac1{\sqrt3}(|0011\rangle+|1100\rangle
-\tfrac12|0101\rangle-\tfrac12|0110\rangle-\tfrac12|1001\rangle-\tfrac12|1010\rangle).
\tag{D4}
\]
On two logical blocks take
\[
\tau_{12}=\tfrac12(|0_L0_L\rangle\langle0_L0_L|+|1_L1_L\rangle\langle1_L1_L|),
\quad
|\psi\rangle=\tfrac1{\sqrt2}(|0\rangle_R|0_L0_L\rangle+|1\rangle_R|1_L1_L\rangle).
\tag{D5}
\]
This R is a FULL purification, not a classical label. Apply the physical four-qubit product depolarizing channel to each block, with parameters u,v. Define F(u,v)=I(R:B1B2). By block symmetry, F(u,v)=F(v,u).

The standard-library script `certify_reference_rectangle.py` reconstructs the physical channel exactly. A4 inputs are collective SU(2) invariant, so the Bob channel decomposes into spin j=0,1,2, with multiplicity dimensions2,3,1 and carrier dimensions1,3,5. The m=0 basis consists of D4, the three pair-coupled spin1 vectors, and the symmetric spin2 vector; all basis vectors can be chosen unnormalized and rational. The script checks their J^2 eigenvalues, exact invariance under channel compression, and all carrier-weighted traces.

For the input D5, the diagonal logical operators have diagonal multiplicity outputs. The logical off-diagonal operator couples only paired basis vectors. Consequently all Bob and RB spectral components have dimension at most2. Every characteristic polynomial is rational of degree1 or2. The nonzero eigenvalues are enclosed by rational integer-square-root intervals; each logarithm is bounded via
\[
\ln x=2\sum_{r=0}^{N-1}\frac{z^{2r+1}}{2r+1}+\mathcal R_N,
\quad z=\frac{x-1}{x+1},\quad
0\le\mathcal R_N\le\frac{2z^{2N+1}}{(2N+1)(1-z^2)},\quad1\le x\le2.
\tag{D6}
\]
Range reduction by powers of2 handles other positive x. There is no floating eigensolver or logarithm in an assertion.

The exact outward intervals are
\[
-0.000913324248<\Delta F(1/20,3/20)<-0.000913324247,
\tag{D7}
\]
\[
0.001188518106<\Delta F(3/20,6/25)<0.001188518107,
\tag{D8}
\]
where DeltaF(a,b)=F(a,a)+F(b,b)-2F(a,b). Both rectangles lie entirely in the original parameter range(0,1/4). Continuity extends each strict sign to an open parameter neighborhood. Products of M such inputs embed lawfully in A_(4M) tensor A_(4M); full-reference MI is additive, so the rectangle difference is multiplied by M.

**Scope.** These are actual lawful all-size amplifiable sign certificates. They are not certified nearoptimal states. They refute a universal mixed sign of F, including any claim that the sign follows from singlet membership alone. They do not refute the weaker nearoptimal WHOLE folded-square inequality in A7.

## D3. True nearoptimizers can remain globally far from decoupled [analytic all-n family]

Let Omega4=I_(A4)/2, with canonical logical Bell purification RQ. Write P=Z1Z2 and use the canonical complete four-qubit Pauli environment. For the seed D4,
\[
V_4^\dagger P V_4=\operatorname{diag}(-1,1/3).
\tag{D9}
\]
The identity and P Pauli weights are w_I=(1-p)^4 and w_P=(p/3)^2(1-p)^2. On the REAL environment define the norm-one observable
\[
H_E=|I\rangle\langle P|+|P\rangle\langle I|,
\quad Z_R=|0\rangle\langle0|-|1\rangle\langle1|.
\]
The complementary matrix entry is sqrt(w_I w_P)Tr[P rho]. The full-reference expectation therefore is
\[
\begin{aligned}
\operatorname{Tr}[\rho_{RE}(Z_R\otimes H_E)]
&=2\sqrt{w_Iw_P}\,\tfrac12\operatorname{Tr}[Z_R V_4^\dagger P V_4]\\
&=-\tfrac43\sqrt{w_Iw_P}
=-\frac{4p(1-p)^3}{9}=:-c_p<0.
\end{aligned}\tag{D10}
\]
Under the product of its marginals, the same expectation is0 because Tr(rho_R Z_R)=0.

Take k independent copies and jointly measure the commuting local observables Z_R,H_E on each copy. The statistic X_i=Z_R H_E lies in[-1,1]. Its mean is -c_p under the actual joint state and0 under the product of the marginals. For the event mean(X_i)<-c_p/2, Hoeffding's inequality gives
\[
\frac12\|\rho_{RE}^{\otimes k}-(\rho_R\otimes\rho_E)^{\otimes k}\|_1
\ge1-2\exp(-kc_p^2/8).
\tag{D11}
\]
The exponent follows from interval length2: each wrong-tail probability is at most exp[-2k(c_p/2)^2/4]. For any compact I=[p_-,p_+] inside(0,1/4), c_p is increasing because c'_p=(4/9)(1-p)^2(1-4p)>0. Thus D11 holds uniformly with c_(p_-)>0.

Now choose any actual original nearoptimizer gamma_m on A_m, and k=floor(sqrt m). Append k copies of Omega4:
\[
\widetilde\tau_N=\gamma_m\otimes\Omega_4^{\otimes k},\qquad N=m+4k.
\tag{D12}
\]
This is an actual full singlet input, since products of singlets embed in the full parent singlet space. Its full purification and actual complement factor across these factors. By additivity,
\[
t(\widetilde\tau_N)=t(\gamma_m)+k t(\Omega_4),
\quad
\ell(\widetilde\tau_N)=\ell(\gamma_m)+k\ell(\Omega_4).
\tag{D13}
\]
For the seed S=1, 0<=ell<=2 and -3<=t<=1. Using ONLY the explicitly inherited qualitative limit a_m/m->Q, and choosing gamma_m exact maximizing for convenience,
\[
0\le a_N-t(\widetilde\tau_N)
\le[mQ-a_m]+k[4Q-t(\Omega_4)]=o(N),
\quad
\ell(\widetilde\tau_N)\le[mQ-a_m]+2k=o(N).
\tag{D14}
\]
Hence these are genuine original o(N)-nearoptimizers, satisfying the previous zero-leakage-rate and entropy-rate conclusions. Tracing out the base factor in the global reference/environment state and applying D11 proves
\[
\boxed{\frac12\|\widetilde\rho_{RE}-\widetilde\rho_R\otimes\widetilde\rho_E\|_1\longrightarrow1.}
\tag{D15}
\]
The appended k can be any diverging o(m) sequence. Thus zero leakage RATE, even plus true original nearoptimality, cannot force whole-state trace decoupling. This is not a refutation of rate-level conditional inequalities or the buffered tensorization target. D14's use of the qualitative limit is confined to identifying the nearoptimal family, never used as an effective error modulus.

## D4. Independent audit of finite optimality constraints [old formulas, correct scope]

The root integration reuses Round13's relative-entropy remainder. For P=supp tau, every sigma supportedP satisfies sigma<=c tau, so K sigma and Kc sigma have supports inside those of Ktau,Kctau. Logs are restricted to these supports. With
\[
H_\tau=P[\log\tau-2K^*(\log K\tau)+2(K^c)^*(\log K^c\tau)]P,
\]
direct entropy expansion gives
\[
t_K(\sigma)-t_K(\tau)=\operatorname{Tr}(\sigma-\tau)H_\tau
+D(\sigma\Vert\tau)-2D(K\sigma\Vert K\tau)+2D(K^c\sigma\Vert K^c\tau).
\tag{D16}
\]
At a global maximum, both signs of every supported traceless tangent are legal, so H_tau=t_K(tau)P. Therefore
\[
D(\sigma\Vert\tau)+2D(K^c\sigma\Vert K^c\tau)\le2D(K\sigma\Vert K\tau).
\tag{D17}
\]
At a local maximum one obtains the BKM Hessian condition, but not automatically the finite all-sigma inequality D17.

For any finite ensemble tau=sum_x r_x sigma_x,
\[
t_K(\tau)-\sum_xr_xt_K(\sigma_x)=2\chi_B-2\chi_E-\chi_A.
\tag{D18}
\]
If a(K)-t_K(tau)<=epsilon, all lawful sigma_x have t<=a, giving chi_A+2chi_E<=2chi_B+epsilon, with no minimum eigenvalue. This concerns classical labels with fixed mean tau. It is neither a channel order for arbitrary reference pairs nor a uniform quantum-auxiliary/complete order. The root's R1-R10 respects these quantifiers; the BKM signs and actual complementary operator matrix also check.

## D5. Independent folded-slack audit [exact]

Let chi_u=I(B1,u:B2,u), zeta_u=I(E1,u:E2,u), q=f(p). Actual local Bell-coordinate reduction E_p->B_q gives
\[
H_p=\zeta_p-\chi_q\ge0,\quad H_q=\zeta_q-\chi_p\ge0.
\tag{D19}
\]
Since C_p=-Ic_p-Ic_q for each local or joint input,
\[
C_p(\tau_1)+C_p(\tau_2)-C_p^{12}(\tau)=H_p+H_q.
\tag{D20}
\]
Set x=zeta_q-zeta_p>=0 and y=chi_p-chi_q>=0 using real complementary/Bob degradation. Then
\[
\Gamma=x+y,\quad H_q-H_p=x-y,\quad\Gamma\ge|H_q-H_p|,
\]
\[
\Xi_p=I(A1:A2)+H_p+H_q-\Gamma.
\tag{D21}
\]
All signs check. The inequality Gamma>=H_p+H_q does NOT follow: their difference is2(chi_p-zeta_p), not known nonnegative. Thus generic SSA and folded monotonicities leave the common positive part uncontrolled.

## D6. Independent finite regularity, averaged bridge, and complete fusion audit

Let h=h4. Actual finite response gives d_a=a_n(p)-a_n(q) in[0,2n Delta h] and d_b=b_n(p)-b_n(q) in[0,4n Delta h]. Consequently
\[
|\mathcal G_n(p)-\mathcal G_n(q)|=|d_b-2d_a|\le4n\Delta h,
\tag{D22}
\]
not8n Delta h. For g=G/n in entropy coordinate, g is nonnegative and4-Lipschitz. If integral g<=epsilon on an extended interval, integrating g(y)>=g(x)-4|y-x| on a symmetric radius r gives
\[
g(x)\le\epsilon/(2r)+2r\le2\sqrt\epsilon
\quad(r=\sqrt\epsilon/2\text{ fits}).\tag{D23}
\]
This is effective ONLY if the area estimate is independently effective; fixed-input areas do not bound integral max_input.

The independent C5-C7 audit confirms the complete shifted fusion construction, including all spin coherences, a single selected physical permutation, one-sided Ic input extension, true carrier purifiers, and pure singlet padding. Its sharper large-length constants F<=9sqrt(L log2(L+1)), m<=L/2+3sqrt(L log2(L+1)), and normalized15 are arithmetically correct for L>=8192. In the low-spin step the nonnegative baseline is the external low-spin maximum (j=0 pure input), not a claim that an actually occurring conditional sector is positive. C clarified this wording. The explicit geometric fusion tail and conditional gain tail check. They do not themselves bound G.

C8's strengthened finite Hadamard example also checks: H_z=(1-2z)id+2z Delta_Z has a legitimate nonminimal dilation whose branch measurement gives ell>=2z S. Hence at z=1/4 the one-use t maximum is0, whereas the five-X-repetition flat state has positive t certified by C's exact entropy script. The channel complement is entanglement breaking. Therefore even strong Ic additivity/Hadamard structure cannot by itself tensorize t. This is a scope barrier outside the frozen depolarizing model, not a capacity counterexample for K_n.

## D7. Entire actual spin law as a lazy random walk [independently derived, all n]

Let n=2N, lambda=e^-s=1-4p/3, and tau be ANY input in the full physical singlet subspace. For U_theta=diag(e^(i theta),e^(-i theta)), self-adjointness of the depolarizing map gives
\[
\begin{aligned}
\operatorname{Tr}[K_s(\tau)U_\theta^{\otimes n}]
&=\operatorname{Tr}[V\tau V^\dagger\,\mathcal D_s(U_\theta)^{\otimes n}],\\
\mathcal D_s(U_\theta)&=\cos\theta\,I+i\lambda\sin\theta\,Z.
\end{aligned}\tag{D24}
\]
Every singlet has total J_z=0. On every computational vector with n/2 zeros and n/2 ones, the operator in D24 is the SAME scalar
\[
(\cos\theta+i\lambda\sin\theta)^N(\cos\theta-i\lambda\sin\theta)^N
=(\cos^2\theta+\lambda^2\sin^2\theta)^N.
\tag{D25}
\]
Thus the character is independent of the logical input, including its coherences and multiplicities.

Because K_s(tau) is collective SU(2) invariant, if gamma_j(s) is its actual spin probability, the same character is
\[
\sum_{j=0}^{N}\frac{\gamma_j(s)}{2j+1}\sum_{m=-j}^j e^{2im\theta}.
\tag{D26}
\]
Set
\[
P_m(\lambda)=[z^m]\left[\frac{1+\lambda^2}{2}
+\frac{1-\lambda^2}{4}(z+z^{-1})\right]^N.
\tag{D27}
\]
This is the probability that N independent steps, valued -1,0,1 with probabilities (1-lambda²)/4,(1+lambda²)/2,(1-lambda²)/4, sum to m. Comparing finite Fourier coefficients in D25-D26 yields
\[
P_m=\sum_{j\ge|m|}\frac{\gamma_j}{2j+1},
\quad
\boxed{\gamma_j=(2j+1)(P_j-P_{j+1})},\quad P_{N+1}=0.
\tag{D28}
\]
This is an explicit complete actual-spin distribution, not an inference from detailed balance or an uncontrolled large-n limit.

Checks and consequences:

* lambda=1 gives gamma_0=1. At lambda=0 the generating function is4^-N z^-N(1+z)^(2N), so gamma_j=(2j+1)m_(n,j)/2^n, the exact stationary spin law.
* The random walk variance is n(1-lambda²)/4. Rotational invariance gives
\[
\mathbb E[J(J+1)]=3\mathbb E[J_z^2]=\frac{3n}{4}(1-\lambda^2),\tag{D29}
\]
matching B's generator calculation.
* The top-spin probability is
\[
\gamma_N=(n+1)[(1-\lambda^2)/4]^{n/2}
=(n+1)[(1-2p/3)(2p/3)]^{n/2},\tag{D30}
\]
matching B's separate coherent-state calculation.
* For an integer K>=1, telescoping D28 gives
\[
\Pr[J\ge K]=(2K+1)P_K+2\sum_{m>K}P_m
\le(2K+1)\Pr[\text{walk}\ge K].\tag{D31}
\]
Consequently the fully explicit Chernoff bound is
\[
\Pr[J\ge K]\le(2K+1)\inf_{t>0}e^{-tK}
\left[\frac{1+\lambda^2}{2}+\frac{1-\lambda^2}{2}\cosh t\right]^{n/2}
\le(2K+1)e^{-K^2/n}.\tag{D32}
\]
The last inequality is Hoeffding for N variables in[-1,1]. This tail controls only the actual spin FLAG. It does not compress or determine the exponentially large quantum multiplicity state.

## D8. Actual spin instrument and arbitrary quantum conditioning [independent audit]

B's O29-O45 have been checked independently. The decisive points are:

1. The summed iid local generator is S_n covariant. The transition effect from spin j to k therefore acts as a scalar on the irreducible M_(n,j). Individual one-site maps need not have this property.
2. For a normalized isotypic spin-j state, rest-spin l=j+-1/2 occurs with probability m_(n-1,l)/m_(n,j). One-site replacement recouples to j' with probability(2j'+1)/[2(2l+1)]. This derives the actual rates rather than fitting them:
\[
r_{j+1,j}=\frac{(n/2-j)(2j+3)}{2(2j+1)},\quad
r_{j-1,j}=\frac{(n/2+j+1)(2j-1)}{2(2j+1)}\ (j\ge1),
\]
with r_(1,0)=3n/4 and no downward j0 jump. The rates and D29 agree, including boundaries.
3. The normalized multiplicity transitions are CPTP. Thus their output CY marginals remain equal to the input CY marginal even when C,Y are arbitrary quantum systems. Old and new spin flags J,K are jointly independent of CY.
4. Keeping J yields a direct-sum conditional-information average. Forgetting J costs exactly I(Y:J|CKM_K), not zero. This proves B's exact nonnegative information-loss split O45 for arbitrary quantum C. The history flag remains a mathematical auxiliary, with its loss fully charged.

The old-flag cost has the further valid quantitative bound
\[
0\le I(Y:J|CKM)\le S(J|CKM)\le S(J|K)=H(J|K)\le\log(n/2+1).
\tag{D33}
\]
The first upper bound uses nonnegativity of S(J|YCKM) for a classical J with arbitrary quantum side information; the next uses SSA. Two whole-block increments can forget two old flags sequentially for total cost at most2log(n/2+1). This is a finite-step reduction, not free compression of an indefinitely long trajectory.

## D9. Independent controlled-CV audit

Root's CONTROLLED_SPIN_CV.md V2/V6/V7 have been checked independently. For Y=j(j+1)/n, the actual birth/death chain gives drift3/2-2Y and quadratic variation2(1-3/n)Y+3/n, including j=0. The third-order generator remainder is bounded by max|DeltaY| times the second jump moment, with max|DeltaY|<=2sqrt(M/n)+2/n on Y<=M. This yields the stated explicit O(n^-1/2) local generator comparison.

Three independent OU coordinates dG_a=-G_a ds+(1/sqrt2)dW_a have squared-radius generator (3/2-2Y)f'(Y)+Yf''(Y), with coordinate variance v=(1-e^-2s)/4. This agrees exactly with D27's walk variance after scaling W/sqrt n.

The scalar smooth-test theorem V8 has also been checked: discrete summation by parts yields its first error term, Gaussian absolute third moment for variance2v is8v^(3/2)/sqrt(pi), and Gaussian integration by parts transforms the one-dimensional weighted test into the3d Maxwell radius expectation. Conditions phi'(0)=phi'''(0)=0 ensure the even psi is C3. These statements concern the actual spin law and smooth scalar observables; they do not Gaussianize the logical quantum channel or its entropy.

No spin-only estimate here controls the multiplicity loss or history CMI sharply enough to close the requested tensorization. This is the remaining physical bridge.


\clearpage

# D final independent integration audit

Outcome: **PASS within the explicitly stated actual-singlet / external-quantum-conditioning scopes.** Final tight rate and an effective bound on optimized G_n remain open. This audit checks algebra, domains, complement handling, and constants; same-model agreement is not itself evidence.

## 1. Main bridge M8: one COMPLETE finite noise increment

Let the initial rho_CYB be an actual K_(n,p) output of a singlet input with an external extension CY. Equivalently use B's required joint rotation-invariant direct-sum form. Define d_n=log2(n/2+1). The actual instrument gives

I(Y:B_p|C)-I(Y:B_q|C)=L_(p->q)(Y|C)+M_(p->q)(Y|C),

where L is the average CPTP multiplicity-channel loss and

M=I(Y:J_old|C J_new M_new).

Both terms are nonnegative. Since J_old is classical,

M=S(J_old|C J_new M_new)-S(J_old|Y C J_new M_new)
 <=S(J_old|C J_new M_new)<=H(J_old|J_new)<=d_n.

All steps hold for arbitrary-dimensional quantum C,Y. Thus L <= actual full conditional-information drop <=L+d_n. It is ONE finite interval p->q, not a sum of infinitesimal history errors. The stated O(log n) bound is correct.

Scope clarification sent to root: independence of the spin FLAG from CY alone would be insufficient for an arbitrary abstract state; the rotation-invariant block form / actual singlet-channel output must be retained. Current applications satisfy it. Conditioning on this block's own complete past environment is not automatically covered, because it can retain carrier correlations or inter-spin coherences.

## 2. M9/M10: insertion of the exact reference window

For single-block full purification R and q=f(p),

I(R:B_p)-I(R:B_q)=2S(tau)-2ell_p+C_p.

Take Y=R,C empty in the finite bridge. The internal multiplicity loss therefore lies in

[2S-2ell_p+C_p-d_n, 2S-2ell_p+C_p].

There is no missing factor2: the comparison is a mutual-information drop; t has the separate factor2 in its derivative. At an original o(n)-nearoptimizer, the inherited qualitative limit gives S/n->Q, ell_p/n->0 and C_p/n->0, hence L/n->2Q. This identifies the carrier of the known response area; it does not independently compute Q or supply an effective rate of convergence.

## 3. M11: folded cross-square error is d_n, NOT2d_n

On the actual joint domain tau_12 in S(A_n tensor A_n), fix second-block noise v and apply the first-block finite increment p->q. The systems CY=(B2(v),R) are external to block1. Its old spin branch effects are scalar on A_n, so the required rotation-invariant form holds and its branch probabilities are independent of the external extension.

The chain rule cancels the unchanged I(R:B2(v)), giving

F(p,v)-F(q,v)=I(R:B1(p)|B2(v))-I(R:B1(q)|B2(v))=L(v)+M(v).

Consequently the folded rectangle equals

F(p,p)-F(q,p)-F(p,q)+F(q,q)=L(p)-L(q)+M(p)-M(q).

By the independently checked complement-folding identity this rectangle is C_(p,q)-C_(p,p). Since BOTH M(p),M(q) belong to the SAME interval[0,d_n], their difference belongs to[-d_n,d_n]. Therefore

|L(p)-L(q)-[C_(p,q)-C_(p,p)]|<=d_n,

and L(p)-L(q)>=-ell_(p,p)-d_n. This is correct with no domain substitution or classicalization of B2(v). It does not establish pointwise monotonicity of L(v) or an optimized tensorization inequality.

## 4. O9b: allowing old-spin/external correlations

For a general joint B-rotation-invariant state, the direct-sum CMI contains an extra I(Y:J|C). The spin transition is a classical channel j->k independent of the conditional CY state, so I(Y:K|CJ)=0 and I(Y:JK|C)=I(Y:J|C). These terms cancel when the old flag is kept. Forgetting J still costs the same bounded CMI. O9b therefore is valid for arbitrary quantum C,Y under its stated joint invariance assumption.

## 5. O10: arbitrary common replacement components are exponentially small

Assume c>=0 and K_(n,p)-c R_sigma is CP. Trace preservation gives c<=1. For c<1, K=c R_sigma+(1-c)Lambda with Lambda CPTP; c=1 would make K constant and is excluded by the actual distinguishing measurement below.

On v0=s12 tensor s34 and the orthogonal triplet-pair singlet v1, swap12 eigenvalues are-1,+1. The actual two-qubit noisy swap satisfies

N_p^(*tensor2)(SWAP)=lambda² SWAP+(1-lambda²)I/2.

Thus a singlet-projector measurement on Bob's pair12 has probabilities a=(1+3lambda²)/4 and b=(1-lambda²)/4, difference lambda². For M=floor(n/4) product blocks (and an identical pure singlet pair if needed), both inputs lie in full A_n and the observation laws are independent Bernoulli products.

Their classical Bayes error is at most B(p)^M/2, B=sqrt(ab)+sqrt((1-a)(1-b)). The common replacement component bounds the output trace distance by1-c, so its Helstrom error is at least c/2. Since Helstrom error cannot exceed this explicit measurement's error,

c<=B(p)^M.

The classical Cauchy inequality TV²+B²<=1 gives B<=sqrt(1-lambda^4)<=exp(-lambda^4/2), yielding O54 exactly. The bound is uniform on the declared compact p range, but it concerns the WHOLE lawful input domain, not a maximizing support or nearoptimal family. It is a valid method barrier, not a capacity bound or a refutation of the desired conditional-information approach.

## 6. Previously completed independent checks retained

* A: three positive response measures, endpoint limits, physical local-response bounds, folded signed-square identity and local-reference leakage audit.
* B: actual rest-spin derivation of birth/death rates, CPTP multiplicity transitions and their composition, logarithmic history bound.
* C: finite Lipschitz constant4, average-to-pointwise lemma, complete shifted fusion with9/3/15 constants, geometric tail and finite Hadamard scope counterexample.
* Root: fixed-support relative-entropy/KKT/BKM quantifiers and controlled spin-CV generator/Gaussian scalar comparison.
* D: exact actual A4 tensor A4 mixed-reference sign certificates; full character/random-walk proof; nearoptimal sublinear-padding obstruction; exact128-group seed/walk/generator replay.

No remaining mathematical error was identified in these audited claims after the stated scope clarifications. The unresolved physical task remains a quantitative estimate of quantum multiplicity conditional losses that can pay lawful local reoptimization and bound optimized G_n effectively.


\clearpage

# A independent cross-audit of B's actual window credits

Read-only audit of `../operator/PROOFS.md` O1-O3, performed after A's independent Stage1 findings were sent to root. Agreement is not itself proof; the following algebra identifies the exact checks.

## 1. Product-reference decomposition and positive cross-window slack

For product reference \(\sigma_X\otimes\sigma_Y\), expanding the two logarithms gives
\[
D(\rho_{XY}\Vert\sigma_X\otimes\sigma_Y)
=D(\rho_X\Vert\sigma_X)+D(\rho_Y\Vert\sigma_Y)+I(X:Y).
\]
Applied separately to true Bob/environment references, subtraction across an actual noise interval \(p\le q\) gives
\[
\Gamma=(z_q-z_p)+(\chi_p-\chi_q)\ge0.
\]
The first difference is nonnegative by genuine complementary degradation; the second by Bob local degradation. This uses no subtraction of unproved signs. O1/O2 pass.

## 2. H credits, discarded-half terms and score

Bell folding gives
\(H_p=z_p-\chi_q\ge0\), \(H_q=z_q-\chi_p\ge0\). Expanding \(I(Y_1Z_1:Y_2Z_2)\) yields precisely B's three CMIs; no conditional term is missing. Since
\[
I_c^{12}(u)-I_c^1(u)-I_c^2(u)=z_u-\chi_u,
\]
and \(C_u=-I_c(u)-I_c(f(u))\),
\[
C_p^1+C_p^2-C_p^{12}=H_p+H_q.
\]
Also
\[
c-\Gamma+H_p+H_q=c-2\chi_p+2z_p=\Xi_p.
\]
Writing \(x=z_q-z_p\ge0\), \(y=\chi_p-\chi_q\ge0\), the difference \(H_q-H_p=x-y\), so \(\Gamma=x+y\ge|H_q-H_p|\). O3-O8 pass. The upper bound \(\Xi\le c+2\min(H_p,H_q)\) is correctly identified as insufficient: the common large part is not controlled.

## 3. Relation to A's positive response measures

For general unequal noises, the extension of B's H is exactly
\[
H_{u,v}=\mu_E((0,s(u)]\times(0,s(v)])
-(g,g)_*\mu_B((0,s(u)]\times(0,s(v)]).
\]
Thus B's \(H_p,H_q\) are two values of A's lower-orthant cumulative residual. A21 alone gives no pointwise-density bound and does not bound its common extensive component. This makes the generic physical compatibility constraint explicit, without converting it into a tightness assertion.

## 4. Spin branches and the derivative warning

An input-independent spin branch flag with CPTP normalized branches has the same reference marginal \(\rho_R\) in every branch. Consequently the block spin formula extends to
\[
I(B_1:B_2\mid R)=\sum_{j,k}\gamma_j\gamma_k
I(M_1:M_2\mid R)_{(\Phi_j\otimes\Phi_k)(\rho)}.
\]
The reference may be quantum and arbitrarily large. However \(\gamma_j\) and \(\Phi_j\) depend on the noise. Differentiating this identity produces both \(\gamma'_j\) terms and normalized-channel derivative terms. A's positive full physical response measures do NOT imply positive response measures for each fixed normalized spin branch. A separate branch-transition law would be needed. The common input \(\tau\) must realize all branches simultaneously.

## Outcome

No error found in B O1/O2. Their mathematical content is generic local degradation plus true Bell folding. The useful singlet-specific structural interface in O3 keeps, rather than discards, the noncommuting multiplicities. The missing bridge remains an actual quantum-conditioned comparison on those multiplicities with an effective error; the scalar H algebra does not close it.

## Addendum: root V1-V10 controlled spin CV theorem and B O45-O47

Independently read `../root/CONTROLLED_SPIN_CV.md` V1-V10 and B's later O45-O47. PASS, with the scope at the end retained.

### A. Generator, variance and radial scale

Let \(y=j(j+1)/n\). The two increments are \(2(j+1)/n\) and \(-2j/n\). Substitution of the displayed birth/death rates gives
\[
\sum r\Delta=\tfrac32-2y,
\qquad \sum r\Delta^2=2(1-3/n)y+3/n.
\]
At zero the only jump has rate \(3n/4\) and increment \(2/n\), producing \(3/2\) and \(3/n\), respectively. This checks the separately stated zero boundary, including the smallest allowed \(n=2\).

For \(y^2\) the exact generator is
\(-4y^2+(5-6/n)y+3/n\), yielding V4 after insertion of V3. The Taylor second-coefficient discrepancy is \((-3y+3/2)/n\), bounded by \((3M+3/2)/n\). The absolute third-jump remainder is bounded by maximum jump times \(\sum r\Delta^2\), exactly the expression in V6. The stated norm interval must include all actual grid transitions, as the text already requires.

Three independent coordinates satisfying
\(dG_a=-G_a\,ds+2^{-1/2}dW_a\), started at zero, have coordinate variance
\(v=(1-e^{-2s})/4\). Ito gives radial-square drift \(3/2-2Y\) and quadratic variation \(2Y\), so the factor of two in V5 and the Gaussian variance in V8 agree.

### B. Exact character-to-random-walk normalization

The single-factor Fourier polynomial is
\[
\cos^2\theta+\lambda^2\sin^2\theta
=1-2v+ve^{2i\theta}+ve^{-2i\theta},
\quad v=(1-\lambda^2)/4.
\]
The \(n/2\)-fold product therefore gives \(W=\sum_{i=1}^{n/2}Z_i\), with probabilities \((v,1-2v,v)\). On the other hand a normalized spin-\(j\) carrier contributes
\((2j+1)^{-1}\sum_{k=-j}^j e^{2ik\theta}\). Equating Fourier coefficients gives
\(P_k=\sum_{j\ge|k|}\gamma_j/(2j+1)\), and hence V7 without an extra factor. In particular
\[
\operatorname{Var}(W/\sqrt n)=(n/2)(2v)/n=v.
\]

### C. Discrete half-sum and Lindeberg constant

Write \(h=n^{-1/2},x=jh\). The difference of the summation-by-parts coefficient and the even Gaussian-test coefficient is
\[
\begin{split}
&(2j+1)\phi(x)-(2j-1)\phi(x-h)
-2[\phi(x)+x\phi'(x)]\\
&=-h\phi'(x)+(2j-1)[\phi(x)-\phi(x-h)-h\phi'(x)].
\end{split}
\]
Its absolute value is at most
\(h\|\phi'\|+jh^2\|\phi''\|\). Symmetry supplies
\(\sum_{j\ge1}P_j\le1/2\) and
\(\sum_{j\ge1}P_j jh=\mathbb E|Wh|/2\le\sqrt v/2\). Thus V9 has precisely the factor \(1/(2\sqrt n)\).

For \(G_i\sim N(0,2v)\),
\[
\mathbb E|G_i|^3
=[(2v)^{1/2}]^3\frac{2\sqrt2}{\sqrt\pi}
=\frac{8v^{3/2}}{\sqrt\pi},
\quad \mathbb E|Z_i|^3=2v.
\]
With exactly \(n/2\) replacements and a third-order Taylor remainder coefficient \(1/6\), the total is
\[
\frac{v+4v^{3/2}/\sqrt\pi}{6\sqrt n}\|\psi'''\|,
\]
as in V8. No Berry-Esseen constant or unproved uniform limit is used.

### D. Smooth extension and Gaussian boundary terms

For \(r\ge0\), put \(a(r)=\phi(r)+r\phi'(r)\). Then
\[
a'(0)=2\phi'(0),\quad a'''(0)=4\phi'''(0),
\quad a'''(r)=4\phi'''(r)+r\phi''''(r).
\]
The stated \(\phi'(0)=\phi'''(0)=0\) makes \(\psi(x)=a(|x|)\) three-times continuously differentiable on the full line. Bounded \(\phi'\) gives at-most-linear growth of both \(\phi\) and \(\psi\), enough for all Gaussian boundary terms and expectations.

For half-normal density \(g_v(r)=\sqrt{2/(\pi v)}e^{-r^2/(2v)}\), integration by parts uses
\((rg_v)'=(1-r^2/v)g_v\). The boundary term \(r\phi(r)g_v(r)\) vanishes at zero and infinity, so
\[
\mathbb E\psi(Z)=\mathbb E[(Z^2/v)\phi(|Z|)].
\]
The resulting density is
\(r^2g_v(r)/v=\sqrt{2/\pi}r^2v^{-3/2}e^{-r^2/(2v)}\), exactly the radius of a THREE-dimensional Gaussian with each coordinate variance \(v\). V8-V10 pass.

### E. Spin-history merge with arbitrary external quantum conditioning

Under the O43 state form (constant \(CY\) marginal in every normalized spin branch), O45 follows by applying the direct-sum entropy formula before forgetting the old flag \(J\), then the chain rule. Every branch-internal loss is nonnegative by data processing on the multiplicity output.

Since \(J\) is classical even when \(C,Y,M_K\) are quantum,
\[
\begin{split}
I(Y:J\mid CKM_K)
&=S(J\mid CKM_K)-S(J\mid YCKM_K)\\
&\le S(J\mid CKM_K)
\le S(J\mid K)\le H(J)\le\log_2(n/2+1).
\end{split}
\]
The first inequality is nonnegative conditional entropy of a classical register given a quantum register (the Holevo bound); the next is SSA. Thus there is no hidden factor of two in O46. Sequentially forgetting two classical flags costs at most the sum of their entropy bounds, proving the two-block \(2\log_2(n/2+1)\) statement. No small quantum-memory assumption is involved.

Scope: \(C,Y\) may be arbitrary EXTERNAL quantum systems, including full reference and the opposite block outputs, provided O43 holds. One cannot silently choose a same-block environment containing the spin flag itself and retain the O43 independence assumption. The scalar Gaussian comparison does not control multiplicity kernels or conditional entropy test functions without additional uniform regularity. Repeated fine-grained history merges require an accounted step count or a coarse one-step instrument; a single \(O(\log n)\) bound does not erase all path-history costs automatically.


\clearpage

# B cross audit and verification record

- A independently checked O1/O2 identities, CMI expansions and signs. No issue found. A pointed out that H_p/H_q are two values of the same lower-orthant-dominance residual in its physical response measures.
- B independently read A0-A8/A12: the arbitrary quantum-conditioned rectangle identity, all three positive response measures, genuine complementary degradation and folded-square scope are correct. No inference of pointwise full-reference curvature is justified.
- D independently rederived O37/O38 from the shared rest-spin l=j+-1/2 recoupling and audited O29-O45. In particular, using normalized isotypic states for scalar probability computation is legitimate; only the full summed generator requires permutation symmetry; the individual T_i need not have scalar effects. The j=0 boundary is separate and correct.
- D checked O45 for arbitrary quantum C: every normalized transition map is TP, therefore CY is unchanged conditional on j,k, so J,K are independent CY and the direct-sum CMI formula is valid. Forgetting J costs exactly I(Y:J|CKM), not an uncharged free operation.
- O46/O47 independently checked by both C and D: elementary cq conditional entropy positivity bounds the history merging term by H(J|K)<=log(n/2+1).
- O9b generalizes O45 to arbitrary joint B-rotation-invariant states by cancelling I(Y:J|C) before and after the state-independent spin transition; it does not include arbitrary full past-environment conditioning when that destroys the required invariance.
- D independently audited O48-O54, including Bob swap probabilities, Bhattacharyya Bayes certificate, Helstrom direction and the exponent. All constants and scope passed. Its wording clarification c>=0 was applied explicitly.
- Exact verification: `python3 research_round16/operator/verify_operator_stdlib.py` completed successfully. `verification_results.json` records 63 passed groups, using only fractions/integers and standard library. n=2,4,...,100: multiplicities, complete indices, rate recoupling, detailed balance and moment equation. n=2,...,20 even: alias minimum across all count compositions at four rational p. n=2,4,6: independent full physical J^2 projectors, actual local replacement generator, actual finite depolarizing outputs, rational birth-death semigroup interpolation and D's character/random-walk formula agree exactly. No floating-point checks are used in this certificate.
- These finite certificates do not replace the all-n analytic proofs and do not certify any effective fusion tail or capacity value.


\clearpage

# C audit record

On2026-10-21 the independent D branch read C1-C8 and confirmed the exact finite regularity signs, constant4 in the entropy coordinate, averaged-to-pointwise constant2sqrt(epsilon), appended-input one-sided bound, full domain construction, coefficients9/3/15 with threshold8192, and conditional geometric/integral tail. D requested a wording clarification in C18: the low-spin state may be a legal external j=0 pure baseline rather than one of the original conditional candidates. This clarification is applied.

D independently checked the upgraded finite C8 mechanism: the three-Kraus phase-flip dilation is an isometric extension of the canonical complement; measuring it yields leakage at least2zS for a one-qubit input. The five-X-repetition syndrome entropy formula is correct. Exact rational endpoint certificates were then generated and independently requested for replay.

The primary source conditions for generalized EAT and the distinction between Ic and the tilted score were checked in retrieved full primary sources; no unrelated search result was imported as evidence. The final C8 finite proof does not depend on Q regularization.

Root was explicitly informed that no effective physical optimized-noise-area estimate C5 or buffered estimate C8 has been obtained. Conditional pipeline statements are labeled as such. Technical fusion constants do not control the unknown actual joint gain.

## Final cross-audit: controlled spin/CV limit and classical history merging

Read in full `root/CONTROLLED_SPIN_CV.md` and operator `PROOFS.md` O29-O45. The scalar theorem V8 passes independently:

* For x>0, psi'''(x)=4phi'''(x)+x phi''''(x). The stated zero-boundary derivatives make the even extension psi C3 at zero. The additional global bound on psi''' is stated explicitly rather than inferred from phi C4 alone.
* Discrete summation gives, for x=jh, the exact discrepancy `-h phi'(x)+(2j-1)[phi(x)-phi(x-h)-h phi'(x)]`. Its absolute value is bounded by `h[||phi'||+x||phi''||]`. Symmetry and E|Wh|<=sqrt(v) give the factor h/2 in V9.
* With m=n/2, scaled Z_i/sqrt(n) has total variance v. A Gaussian of variance2v has absolute third moment8v^(3/2)/sqrt(pi), while E|Z_i|^3=2v. Taylor matching of orders0,1,2 therefore gives exactly the V8 second coefficient `(v+4v^(3/2)/sqrt(pi))/(6sqrt(n))`.
* One-dimensional Gaussian integration by parts identifies E[phi(|Z|)+|Z|phi'(|Z|)] with E[(Z^2/v)phi(|Z|)], which equals the three-dimensional Gaussian-radius test. The stated derivative bounds give at most linear growth and Gaussian-decaying boundary terms. This is a scalar test theorem, not an entropy/quantum-kernel approximation.

O45's exact history decomposition also passes. Its merging term admits the following immediate all-reference finite-increment upper bound, stronger than leaving it unestimated:

\[
\begin{aligned}
I(Y:J\mid CKM)
&=H(J\mid CKM)-H(J\mid YCKM)\\
&\le H(J\mid CKM)\le H(J\mid K)
\le H(J)\le\log_2(n/2+1).
\end{aligned}
\]

Here J is a classical register. Conditional entropy of a classical register given any quantum system is nonnegative, which justifies dropping H(J|YCKM); strong subadditivity gives the next conditioning inequality. No classicality of C,Y,M is assumed. The tighter H(J|K) is computable from the actual spin transition law gamma_j beta_(k|j).

Thus the history-forgetting cost is uniformly O(log n) for a fixed finite increment. The other O45 term is the weighted loss INSIDE the exponentially large noncommuting multiplicity channels and can remain extensive. Neither the scalar CV limit nor the merging bound constructs a legal A_n input, controls that internal loss, or proves a buffered comparison. Applying V8 to a branch entropy would require the unproved uniform smoothness of that branch-dependent quantum quantity. Iterating infinitely many time steps cannot charge O(log n) per step without a new summability argument. These scope conclusions were sent to root and B.


\clearpage

# 主控一手文献核查：导入内容与适用边界

本轮检索覆盖量子容量／统计比较、信息组合、非交换熵因子化、连续变量熵功率、经典随机局部化与总自旋随机过程。以下不声称穷尽所有文献。未获得正文的条目只作线索，不导入未阅读的定理。分支 LITERATURE.md 另保留其实际阅读范围。

## 1. Hirche-Rouze-Stilck Franca (2022)

《On contraction coefficients, partial orders and approximation of capacities for quantum channels》，Quantum 6,862，arXiv:2011.05949v4。

一手全文：https://arxiv.org/html/2011.05949v4；PDF：https://arxiv.org/pdf/2011.05949。

主控实际核查 Section2.1 量词区分、Lemma2.1、Lemma3.1 及其证明、Theorem4.11 和其引用的容量适用条件。其 complete less-noisy 张量化证明通过替换第一块后把其余输出纳入量子参考，再替换第二块；普通经典 ensemble 比较无法自动承担这一参考扩张。本文不证明实际 K_n 满足该论文的 complete 或 fully-quantum 条件，不据此导入其 single-letter capacity 后果。本轮固定参考最大点相对熵条件明显弱于统一的 complete 信道序。

## 2. Winter-Yang (2016)

《Potential capacities of quantum channels》，arXiv:1505.00907v5。

一手入口：https://arxiv.org/abs/1505.00907。

主控阅读原始摘要与范围；C 分支核查 Hadamard strong additivity 的导入条件。Potential capacities 正是“在任意背景信道中多贡献多少”的比较；该量一般仍困难。Hadamard coherent-information additivity 不蕴含本项目 tilted score t=2Ic-S 的可加性。C 给出独立、显式的相位翻转反例，不把它误称为实际退极化 singlet 反例。

## 3. Ahmed-Smith-Wu (2026)

《Single-letter one-way distillable entanglement for non-degradable states》，arXiv:2603.23417v1。

一手全文：https://arxiv.org/html/2603.23417v1。

主控核查摘要、informationally-degradable 定义(23)及 PropositionIII.3 的量词。该工作给出一类强量子信息优势条件下的单向蒸馏可加性，也研究特定旗标结构和 spin alignment。不能因为实际输出具有 spin 旗标就认定满足其 degradability 或 alignment 假设。其 Renyi-2 结果也不替代本目标的 von Neumann 条件熵。

## 4. Hirche-Reeb (2018)

《Bounds on Information Combining With Quantum Side Information》，arXiv:1706.09752v2，IEEE TIT64,4739-4757。

一手入口：https://arxiv.org/abs/1706.09752。

主控核查原始摘要：二元经典输入组合、量子侧信息、已证近最优界与仍为猜想的最优界明确分开。本轮不把其二元 cq 假设套到任意非交换重数输入；保留其“先证明条件信息组合机制，再讨论编码”的研究架构启发。

## 5. 连续变量条件熵功率

De Palma-Trevisan，《The conditional Entropy Power Inequality for bosonic quantum systems》，arXiv:1706.00440；De Palma-Huber，《The conditional entropy power inequality for quantum additive noise channels》，arXiv:1803.00470；De Palma，《The Entropy Power Inequality with quantum conditioning》，arXiv:1808.08231。

一手入口：https://arxiv.org/abs/1706.00440；https://arxiv.org/abs/1803.00470；https://arxiv.org/abs/1808.08231。

主控检索到原始摘要及作者机构条目；1706.00440v4 HTML 访问失败，未导入未读的定理常数。这些结果具有指定 bosonic / classical mixing 与条件独立性假设。本问题任意跨块输入不满足相应条件独立性，且 spin 旗标的连续极限不是全重数信道的 bosonic Gaussian 化。新的有限 generator 误差只覆盖经典自旋标签的光滑观测，不自动覆盖熵或量子条件相关。

## 6. 新近非交换因子化线索

Dong-Gao-Ou-Yao-Zhou，《Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups》，arXiv:2606.17729v3；原始入口 https://arxiv.org/abs/2606.17729。

主控核查最新原始摘要；该 v3 明确加强 qubit PODS 情形。未获得 HTML 正文，本轮不导入其具体证明。Hypercontractivity / log-Sobolev tensorization 的对象不是本项目带真实互补减项的 t；不能将普通熵收缩直接相减得到条件泄漏的 signed 控制。

Gao-Wang，《Quantum Entropy Contraction and Factorization from Hypercontractivity》，arXiv:2609.20753。检索摘要指向“平均两个条件期望”的因子化；abs/html 获取失败，本轮仅作线索，不导入正文结论。

## 7. 随机局部化与表示随机过程的跨领域线索

《Factorizations of relative entropy using stochastic localization》，2026 出版条目给出经典 spin systems、弱相互作用和 approximate Shearer 假设。本轮未获得原始全文，不导入其定理。经典依赖条件不能视为量子重数相关的自动替代。

Marco S. Bianchi，《Birth and Death in Two-color ABJM》，arXiv:2609.05653，原始摘要涉及两行 Young 图的可逆 birth-death、Racah 模态及 radial OU 极限。其物理生成元与本项目不同，不能直接引用其速率；本轮自旋生成元由真实局部退极化和 shared-rest-spin 分解独立推导。该线索只说明同一表示几何在不同动力学中可能产生相近的连续径向结构，不构成定理转移。

## 8. 已有第十五轮基础

实际 Bell folding 的同族边缘、Frenkel 相对熵矩阵铅笔公式以及一般量子记忆局部响应定理，沿用第十五轮已核查的证明和原始来源。本轮不把它们列为新增成果。Devetak coding theorem 只用于有限 Ic<=nQ 与已声明的可靠编码推论；singlet 特定操作极限是另一个继承前提。

最终文献判断：可以借鉴 complete 比较的证明架构、条件熵流与表示随机过程；没有找到可直接代入并闭合实际 K_n 有效联合增益的现成定理。本轮的具体数学结论由完整证明承担，不由“跨领域类比”承担。


\clearpage

# A: primary literature read before the focused derivations

This is an applicability record, not a priority claim. Search date: 2026-10-20 UTC. Searches deliberately crossed coding theory, quantum Markov semigroups, quantum information combining and CV conditional entropy inequalities. Detailed claims below are limited to the pages/abstracts actually opened. Sources were accessed with the web tool; external result identifiers are provided for parent verification, not as citations inside a final paper.

1. Péter E. Frenkel, **Integral formula for quantum relative entropy implies data processing inequality**, Quantum 7, 1102 (2023), arXiv:2208.12194v4. Primary full HTML opened: https://arxiv.org/html/2208.12194v4 (tool ref turn731view1), journal primary https://quantum-journal.org/papers/q-2023-09-07-1102/ (turn730search4). This is the input to Round15's two-sided comparison of forward/reverse data-processing gaps. We do not import a new tensorization theorem from it. The two-dimensional rectangle identity derived here uses only entropy chain rules and SSA; Frenkel enters only via the previously checked explicit local response constants.

2. Avijit Mandal, Mert Gökduman, Henry D. Pfister, **Area Theorems for Quantum Error Correction**, arXiv:2610.22710v1 (2026-10-15). Primary full HTML opened: https://arxiv.org/html/2610.22710v1 (turn731view0). The work develops correction-class entropy for stabilizer codes and a depolarizing complementary folding relation. Here the actual Bell-environment channel identity is used with arbitrary full references; no stabilization assumption is imported into the arbitrary-input problem. The work explicitly distinguishes a total area from the noise levels where the change happens (Introduction, lines 77-82), which motivates examining two-dimensional response rather than adding more scalar area constraints.

3. Christoph Hirche and David Reeb, **Bounds on Information Combining With Quantum Side Information**, arXiv:1706.09752 (2017). Primary abstract opened: https://arxiv.org/abs/1706.09752 (turn731view2; abstract also turn730academia28). Its entropy-combining lower bounds concern prescribed binary CNOT combining with quantum side information and use recovery/duality. Potential inspiration: enforce an operational combining map and actual side-information structure before claiming a scalar entropy bound. It does not give an inequality for arbitrary singlet blocks or our actual Pauli-weighted channel.

4. Christoph Hirche, Xinyue Guan, Marco Tomamichel, **Chain Rules for Rényi Information Combining**, arXiv:2305.02589. Primary abstract opened: https://arxiv.org/abs/2305.02589 (turn731view3). Optimal quantum side-information combining at alpha=2 is specifically stated in the abstract. No alpha=2 conclusion is silently converted to the von Neumann target; the previous-round second-moment obstruction makes such a conversion especially delicate.

5. Giacomo De Palma and Dario Trevisan, **The Conditional Entropy Power Inequality for Bosonic Quantum Systems**, arXiv:1706.00440v2; CMP 360, 639-662 (2018). Primary abstract opened: https://arxiv.org/abs/1706.00440 (turn737view0). Its conditional EPI explicitly assumes the two inputs are conditionally independent given the quantum memory. The actual two-block optimization does not provide that assumption. Its semigroup/conditional-Fisher-information proof architecture is relevant inspiration, not an available arbitrary-correlated-input bound.

6. Giacomo De Palma and Stefan Huber, **The conditional entropy power inequality for quantum additive noise channels**, arXiv:1803.00470v2; JMP 59, 122201 (2018). Primary abstract opened: https://arxiv.org/abs/1803.00470 (turn737view1). Again the input and noise are conditionally independent given memory. The abstract states an Ornstein-Uhlenbeck convergence application; no constants or full technical hypotheses from unseen sections are imported.

7. Yangjing Dong, Li Gao, Fengning Ou, Penghui Yao, Haigang Zhou, **Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups**, arXiv:2606.17729v3. Primary abstract opened: https://arxiv.org/abs/2606.17729 (turn737view4). Its primitive reversible PODS hypercontractivity/log-Sobolev tensorization concerns ordinary entropy contraction. It does not license subtracting entropy-production bounds to obtain the signed full-reference quantity. The complete arbitrary-memory comparison in Round15 and the equal-mass signed-measure decomposition here show exactly where such a subtraction would need additional control.

8. Méasson-Montanari-Richardson-Urbanke, **The Generalized Area Theorem and Some of its Consequences**. Primary Stanford-hosted PDF located at https://web.stanford.edu/~montanar/RESEARCH/FILEPAP/gatpap.pdf (turn731search48), but the subsequent full open timed out (turn737view2). It is a search lead only; no theorem or constant imported.

9. **Quantum Entropy Contraction and Factorization from Hypercontractivity**, arXiv:2609.20753. Secondary search lead found; primary abstract open failed with DisabledError (turn737view3). Not used as proof or evidence for an imported technical assertion.

The strongest results in PROOFS.md are independently derived chain-rule/SSA identities. Their generic nature is stated explicitly; literature mechanisms do not substitute for the missing actual-singlet-specific quantitative comparison.

## Additional targeted primary reading after the mechanism was derived

10. Christoph Hirche, Cambyse Rouzé, Daniel Stilck França, **On contraction coefficients, partial orders and approximation of capacities for quantum channels**, Quantum 6,862 (2022), arXiv:2011.05949v4. Primary full HTML opened https://arxiv.org/html/2011.05949v4 (turn759view0); specific Lemma3.1 and Theorem4.11 inspected via find (turn760view0, turn760view3). Lemma2.1, lines140-152, explicitly separates classical reference conditioning from arbitrary quantum reference conditioning. Lemma3.1 proves tensorization of the COMPLETE less-noisy preorder; Theorem4.11(iii) bounds regularized quantum capacity by coherent information plus epsilon under epsilon fully-quantum-less-noisy assumptions. These assumptions have not been established for our actual block channels. This provides a precise architecture for the quantum-conditioned bridge, not its proof.

11. Andreas Winter, Dong Yang, **Potential capacities of quantum channels**, arXiv:1505.00907v5, IEEE TIT62(3),1415-1424 (2016). Primary abstract opened https://arxiv.org/abs/1505.00907 (turn758view0). It formalizes arbitrary contextual-channel activation and derives bounds via Hadamard lifts, while stating that potential capacities are generally themselves hard to compute. This is a useful warning against merely naming an amortized residual. No Hadamard-lift bound is claimed tight for our actual problem.

12. Masato Koashi, Andreas Winter, **Monogamy of entanglement and other correlations**, quant-ph/0310037, PRA69,022309 (2004). Primary abstract opened https://arxiv.org/abs/quant-ph/0310037 (turn759view2). This suggests measuring the cost of classicalizing a quantum conditioning system using entanglement/classical-correlation tradeoffs. The full identity was not inspected in this branch and is not imported as a proved quantitative estimate.

13. **Entanglement-of-formation potentials for feedback-assisted classical communication and randomness distillation**, arXiv:2610.04831. Primary search result located (turn758academia37); full HTML fetch failed (turn759view1). Its abstract-level exact-amortization claim is a lead for future inspection only. No claim or constant is used here.


\clearpage

# B primary literature and applicability

Only primary papers are imported. Bibliography retrieval is not proof of applicability. No priority claim.

1. Li Gao, Cambyse Rouze, **Complete Entropic Inequalities for Quantum Markov Chains**, Archive for Rational Mechanics and Analysis 245,183-238 (2022), https://link.springer.com/article/10.1007/s00205-022-01785-1 . Read primary full HTML Introduction/Theorems1.1-1.3; index definitions Eq.(14)-(16); Theorem5.1 and applications. Exact relevant statements: entropy tensorization can be uniform in arbitrary auxiliary dimension, but its constants depend on complete Pimsner-Popa index and L2-clustering. Eq.(14) gives sum of squared erased block dimensions. Theorem5.1 bounds scale as complete index/(1-lambda)^2. **Our use:** O4 independently proves the special index constants for carrier and multiplicity twirls. **Limit:** arbitrary-reference completeness does not mean uniformity in physical blocklength. Cannot subtract unrelated MLSI inequalities to control a signed mutual-information defect. Primary retrieval refs turn741view2,turn744view2,turn744view3.

2. Ivan Bardet, Angela Capel, Cambyse Rouze, **Approximate tensorization of the relative entropy for noncommuting conditional expectations**, arXiv:2001.07981v3, Ann.Henri Poincare23,101-140(2022). Primary PDF https://arxiv.org/pdf/2001.07981; primary publication https://link.springer.com/article/10.1007/s00023-021-01088-3 . Read abstract/introduction and setting: intersecting subalgebras and clustering-dependent constants, with multiplicative/additive errors for general noncommuting expectations. **Potential use:** a way to transform a verified approximate commuting-square estimate into an entropic bound. **Unproved obligation here:** identify the actual conditional expectations for maximizer-conditioned singlet errors and establish clustering with controlled n,p constants. We do not import such an estimate. refs turn732search1,turn732search4,turn744view1.

3. Yangjing Dong, Li Gao, Fengning Ou, Penghui Yao, Haigang Zhou, **Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups**, arXiv:2606.17729v1(2026), https://arxiv.org/pdf/2606.17729 . Read primary abstract, qubit Theorem4.2/4.5 and its preceding scalar assumptions. PODS/reversible semigroups, integer(q,2) hypercontractivity and complex interpolation, approximate LSI tensorization. **Potential use:** weighted Lp control after an explicit noise buffer. **Limit:** positive-matrix hypercontractivity relative to a fixed full-rank state is not by itself a signed conditional relative-entropy inequality about a maximizing code support; actual maximal-density and reference dependence have to be controlled. No claimed power-law fusion error follows directly. refs turn732search2,turn732search8,turn744view0.

4. Peter E. Frenkel, **Integral formula for quantum relative entropy implies data processing inequality**, Quantum7,1102(2023), arXiv:2208.12194. The precise matrix-pencil theorem was read and used in Round15 response/PROOFS.md; that proof is inherited, not a newly read theorem in this branch. Its actual CP comparison is available for arbitrary quantum auxiliary systems. **Use:** O3-type multiplicity conditioned responses may use it without requiring small memory. **Limit:** a full-block positivity floor can be exponentially small; O5 quantifies the improvement obtained from actual global Pauli aliases.

5. Debbie Leung, John Watrous, **On the complementary quantum capacity of the depolarizing channel**, arXiv:1510.01366. Round15 primary proof read controlled-SWAP/epolarizing/erasure comparison. **Use:** channel replacement components and heralded environment recovery are known operational comparison mechanisms; O20 here gives an actual-singlet-specific sufficient coefficient. **Limit:** the coefficient is not asserted optimal and remains exponential in n. No capacity converse is inferred from its existence alone.

Literature search covered complete entropy inequalities, quantum functional inequalities, noncommuting conditional expectations, hypercontractivity, representation commutants and channel complements. All general tools still require an actual weighted maximizer-conditioned estimate; none supplies it merely from singlet covariance.

6. Nathan Shammah, Shahnawaz Ahmed, Neill Lambert, Simone De Liberato, Franco Nori, **Open quantum systems with local and collective incoherent processes: Efficient numerical simulation using permutational invariance**, PRA98,063815(2018), arXiv:1805.05129v5, https://arxiv.org/pdf/1805.05129 . Read primary abstract/introduction and Sec.II starting local Lindblad definitions; appendix representation formula located for applicability. This literature studies local-noise transitions between total-spin Dicke sectors and efficient permutation-invariant dynamics. **Useful connection:** autonomous total-spin population dynamics are natural in open collective spin systems. **Critical distinction:** the usual efficient PIQS setting averages the permutation multiplicities; arbitrary complete singlet code inputs retain exactly those noncommuting multiplicities, often entangled with a full reference. O29-O47 therefore retain CPTP quantum transition maps rather than importing a polynomial-dimensional full-state simulation. Our rates are derived from actual one-site replacement recoupling, not claimed as a new collective-spin discovery. Primary refs turn762view0,turn762view1.

7. Independent auditor D derived a complete collective-character/random-walk formula for gamma_j(s) in research_round16/audit/PROOFS.md (D7, when finalized). It uses actual singlet invariance, not an external theorem. Our exact script independently compares it with physical Pauli output projectors and the birth-death transition semigroup at n=2,4,6; this is a finite certificate, while the analytic all-n proof belongs to D.


\clearpage

# C primary literature and exact applicability

All items were retrieved in this round before the focused proving. Source statements and new derivations below are distinguished. No priority claim.

1. Andreas Winter and Dong Yang, *Potential capacities of quantum channels*, arXiv:1505.00907v5, https://arxiv.org/pdf/1505.00907 . Actual reading: definitions of potential capacities, Definition 13, Proposition 14 and Corollary 15, Hadamard lift, and Theorem 17. Browser refs `turn739view0`, `turn743view3`. The one-shot coherent information of a Hadamard channel is strongly additive against arbitrary contextual channels. This requires an entanglement-breaking complementary channel. It does not state additivity of the different objective 2Ic-S; C8 below proves that extension false even for nontrivial qubit dephasing. Canonical Hadamard lifts give upper bounds, not automatic tight bounds or finite-block regularization moduli.

2. Tony Metger, Omar Fawzi, David Sutter, Renato Renner, *Generalised entropy accumulation*, arXiv:2203.04989v2, https://arxiv.org/html/2203.04989v2 . Actual reading: introduction's non-signalling condition, Lemma 1.2, Theorem 4.1 / Eq.(4.1), and Appendix A scope. Browser refs `turn739view1`, `turn742view1`, `turn743view4`. The theorem allows quantum side information but requires the marginal of new side information to be generated from previous side information without access to hidden memory. C9 exhibits an exact obstruction for the natural sequential physical-environment filtration. Enlarging the side information may change the target quantity; the theorem itself is not disproved.

3. Mark M. Wilde and Min-Hsiu Hsieh, *The quantum dynamic capacity formula of a quantum channel*, arXiv:1004.0458, https://arxiv.org/pdf/1004.0458 . Actual reading: capacity support-function setup and Hadamard additivity discussion, browser ref `turn743view0`. The positive-weight dynamic capacity support functions should not be conflated with an entropy-penalized objective that has coefficient -1 on input entropy. A direct applicability proof is needed.

4. Stephen D. Bartlett, Terry Rudolph, Robert W. Spekkens, *Reference frames, superselection rules, and quantum information*, arXiv:quant-ph/0610030v3, https://arxiv.org/abs/quant-ph/0610030 . Abstract and bibliographic scope read, browser ref `turn736view1`. Useful framework for representation carrier versus multiplicity; no quantitative fusion or depolarizing error constant imported from this review.

5. David P. DiVincenzo, Peter W. Shor, John A. Smolin, *Quantum Channel Capacity of Very Noisy Channels*, arXiv:quant-ph/9706061, https://arxiv.org/abs/quant-ph/9706061 . Abstract and bibliographic scope read (`turn743view2`); not used for a detailed numerical threshold. Motivates avoiding the inference that a separable mixed code input precludes quantum coding: its full purification can have essential quantum correlations.

6. Original project fusion derivation, not external literature: `inherited/Tight_Rate_Round9/inherited/Tight_Rate_Round8/inherited/research_round4/fusion/fusion_reduction.md`, Sections 1-5, and later shifted recursion in `.../research_round7/converse/SHIFTED_DINI_AND_LOCAL_REOPTIMIZATION.md`, Sections 1-2. Read in full in relevant scope and independently rederived in C4-C6. These are AI-assisted research materials, not presumed theorems. The actual valid interface uses a larger child length. No same-length complete fusion identity is assumed.

Search-only material not imported: an unrelated squeezed-light arXiv item surfaced through a guessed identifier; it supplies no evidence. Permutation-invariant SDP papers concern restricted computational ansatzes and do not prove optimizer coverage for the current nonconvex score.

7. Igor Devetak and Peter W. Shor, *The capacity of a quantum channel for simultaneous transmission of classical and quantum information*, arXiv:quant-ph/0311131v3, https://arxiv.org/pdf/quant-ph/0311131 . Abstract and generalized-dephasing scope checked (`turn753view0`). This corroborates the literature boundary but is not required by the final finite C8 certificate, which proves its own one-use zero and five-use positive statements without an asymptotic premise.

Final finite certificates: `certify_hadamard_and_singlet.py` uses only Python's standard library and exact rational intervals. It certifies two dephasing endpoints (the interval follows analytically from real degradation), exact four-spin singlet expectations/orthogonality, and128 finite rank/carrier identities. The all-n fusion inequalities and all-p physical scope statements are proved analytically in PROOFS.md; finite replay is not their proof.


\clearpage

# D primary-source reading and applicability

This branch uses primary sources only for imported factual claims. The exact finite certificates, random-walk character identity and padding family have explicit independent proofs in PROOFS.md. No novelty or priority is claimed. Abstract-only reading is distinguished below from a detailed theorem import.

1. Ibinson, Linden, Winter, *Robustness of quantum Markov chains*, quant-ph/0611057, CMP277(2008)289-304. Primary PDF https://arxiv.org/pdf/quant-ph/0611057, toolref turn755view0; theorem4 and proof retrieved via turn756view0. Read introduction and theorem4 neighborhood; not all14pages. Theorem4 bounds the relative-entropy distance to exact Markov states from below by CMI; the abstract and introduction discuss dimensional separation. This is a warning about exact-Markov approximation, not a replacement for recoverability. No detailed dimensional counterexample is imported into the present theorem: D3 supplies its own actual-input proof instead.

2. Fawzi, Renner, *Quantum conditional mutual information and approximate Markov chains*, arXiv1410.0664v3, CMP340(2015)575-611. Primary PDF https://arxiv.org/pdf/1410.0664, toolref turn755view1. Main-result equation(3) read on pages1-2: root fidelity >=2^[-I(A:C|B)/2]. This concerns recovery of a state and differs from proximity to an exact Markov state. Sublinear-but-diverging CMI gives no small global recovery error by this inequality. No theorem extending recoverability to the optimization is imported.

3. Smith, Smolin, *Degenerate Quantum Codes for Pauli Channels*, quant-ph/0604107v2, PRL98(2007)030501. Primary PDF https://arxiv.org/pdf/quant-ph/0604107, toolref turn755view3, repetition-code and complementary-correlation argument retrieved at turn756view2. Read introductory regularized-capacity discussion, repetition formulas(5),(6), and the mutual-information explanation of degradable coherent-information subadditivity. It motivates testing real cross-block correlation and retaining syndrome degeneracy. Its ordinary physical repetition constructions are not automatically singlet constructions; no claimed numerical capacity record is imported.

4. Watanabe, *Private and Quantum Capacities of More Capable and Less Noisy Quantum Channels*, arXiv1110.5746v3, PRA85(2012)012326. Primary PDF https://arxiv.org/pdf/1110.5746, turn755view2; proposition4 and theorem2 proof retrieved at turn756view1. Read the all-block quantifiers, relative-entropy/ensemble equivalence proposition4, and the correlation proof of tensorization. A fixed-reference test at one maximizing state does not establish this uniform all-state/all-block order. This is the exact scope reason root's finite optimality condition cannot invoke the capacity theorem directly.

5. Ding, Hayden, Walter, *Conditional Mutual Information of Bipartite Unitaries and Scrambling*, arXiv1608.04750v3. Primary abstract https://arxiv.org/abs/1608.04750, turn740view3. ABSTRACT ONLY. It advertises nonrobustness of a zero-CMI channel normal form and gaps with Renyi2 quantities; used as a research lead, not imported as a quantitative theorem.

6. Shirokov, *On lower semicontinuity of the quantum conditional mutual information and its corollaries*, arXiv2001.08691. Primary abstract search result turn738academia34. ABSTRACT ONLY; no theorem imported.

7. Hirche, Rouze, Stilck Franca, arXiv2011.05949. The root integration identifies the ordinary/complete/fully quantum less-noisy distinction and tensorization scope. This branch has not independently reread the full paper; it audits root's mathematical quantifier distinction directly and does not claim a separate detailed theorem import.

Searches also considered data hiding, secret sharing, noise interpolation and second-moment diagnostics. No secondary summary is used as mathematical evidence. The broad source check did not supply an effective physical joint-gain bound.


\clearpage

# 继承基础：第十五轮局部条件熵产生定理

以下为此前证明的原样摘录，不计为本轮新成果。

# B: actual noise response with an arbitrary quantum memory

All information quantities are in bits. Natural logarithms appear only in the semigroup time. No claim of priority is made. The integral representation used below is an existing theorem of Frenkel; its application to a difference of data-processing defects is reconstructed here.

## B1. A comparison theorem for forward and reverse data-processing defects

Let \(T\) be a positive trace-preserving linear map between finite matrix algebras. For two states \(\rho,\sigma\) whose relative entropies are finite, set
\[
g_T(\rho,\sigma)=D(\rho\Vert\sigma)-D(T\rho\Vert T\sigma)\ge0.
\tag{B1}
\]
Suppose
\[
0<a\le1\le b<\infty,\qquad a\sigma\preceq\rho\preceq b\sigma.
\tag{B2}
\]
The common support may be restricted before applying the formulas. Then
\[
\boxed{\frac1b g_T(\rho,\sigma)\le g_T(\sigma,\rho)\le\frac1a g_T(\rho,\sigma).}
\tag{B3}
\]
The constants do not depend on either matrix dimension.

**Proof.** For a Hermitian matrix \(X\), write \(X_-\) for its negative part. A positive trace-preserving map contracts the trace norm of Hermitian matrices: with \(X=X_+-X_-\), the triangle inequality gives
\[
\|TX\|_1\le\operatorname{Tr}T X_++\operatorname{Tr}T X_-=\|X\|_1.
\]
Since \(\operatorname{Tr}X_-= (\|X\|_1-\operatorname{Tr}X)/2\),
\[
\operatorname{Tr}(TX)_-\le\operatorname{Tr}X_-.
\tag{B4}
\]
For \(X_t=(1-t)\rho+t\sigma\), define the nonnegative function
\[
F_T(t)=\operatorname{Tr}(X_t)_-\operatorname{Tr}(T X_t)_-\ge0.
\tag{B5}
\]
Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum 7,1102(2023), arxiv2208.12194v4, Theorem6, states in natural units that relative entropy is the integral of the negative part of this pencil. For normalized states the trace correction vanishes. Subtracting its two finite nonnegative integrals and changing to bits yields
\[
g_T(\rho,\sigma)=\frac1{\ln2}\int_{\mathbb R}
\frac{F_T(t)}{|t|(t-1)^2}\,dt.
\tag{B6}
\]
For the reversed pair, change variable \(t\mapsto1-t\). Thus
\[
g_T(\sigma,\rho)=\frac1{\ln2}\int_{\mathbb R}
\frac{F_T(t)}{|1-t|t^2}\,dt.
\tag{B7}
\]
The ratio of the second kernel to the first is
\[
\frac{|t|(t-1)^2}{|1-t|t^2}=\frac{|t-1|}{|t|}.
\tag{B8}
\]
For \(0\le t\le1\), \(X_t\succeq0\), so \(F_T(t)=0\). For \(t<0\), the lower comparison in(B2) gives
\[
X_t\succeq[a+(1-a)t]\sigma.
\]
Hence \(F_T(t)=0\) on \([-a/(1-a),0)\) if \(a<1\). On the remaining negative half-line,
\[
1\le\frac{|t-1|}{|t|}=1+\frac1{|t|}\le\frac1a.
\tag{B9}
\]
For \(t>1\), the upper comparison gives
\[
X_t=t\sigma-(t-1)\rho\succeq[b-(b-1)t]\sigma.
\]
Consequently \(F_T(t)=0\) for \(1<t\le b/(b-1)\), and on the remaining positive half-line,
\[
\frac1b\le\frac{|t-1|}{|t|}=1-\frac1t\le1.
\tag{B10}
\]
Where \(F_T\ne0\), the ratio in(B8) is therefore in \([1/b,1/a]\). Integrating this pointwise comparison with the nonnegative measure in(B6) proves(B3). If \(a=1\) or \(b=1\), normalization forces \(\rho=\sigma\), so the conclusion is immediate. The singularities of the displayed kernels at0,1 cause no problem because the negative parts vanish in neighborhoods of these points under(B2). Common kernels of \(\rho,\sigma\) can be deleted; after \(T\), their common support can again be restricted. All relative entropies are finite under(B2). \(\square\)

The one-sided upper conclusion only requires \(\rho\succeq a\sigma\) and finiteness; the two-sided form is convenient for the physical application.

## B2. Complete local positivity bounds from actual Pauli weights

For a physical qubit \(j\), define the trace-preserving conditional expectation
\[
T_j(X)=\frac{I_j}{2}\otimes\operatorname{Tr}_jX.
\tag{B11}
\]
Let \(\operatorname{Ad}_P(X)=PXP^\dagger\). The Pauli twirl identity gives
\[
T_j=\frac14(\operatorname{id}+\operatorname{Ad}_{X_j}+\operatorname{Ad}_{Y_j}+\operatorname{Ad}_{Z_j}).
\tag{B12}
\]
For \(0<p\le3/4\), put
\[
a(p)=\frac{4p}{3},\qquad b(p)=4(1-p).
\tag{B13}
\]
Every Pauli coefficient of \(\mathcal N_p-aT_j\) and of \(bT_j-\mathcal N_p\) is nonnegative: the first has identity coefficient \(1-p-p/3=1-4p/3\) and zero nonidentity coefficients; the second has zero identity coefficient and nonidentity coefficient \(1-p-p/3\). Hence these maps are completely positive, i.e.
\[
\boxed{a(p)T_j\preceq_{\rm CP}\mathcal N_p\preceq_{\rm CP}b(p)T_j.}
\tag{B14}
\]
For any state \(\xi_{R B}\) with an arbitrary quantum system \(R\), let \(\omega=(\operatorname{id}\otimes\mathcal N_{p,j})\xi\). Since \(T_j\omega=T_j\xi\), the actual output satisfies
\[
a(p)T_j\omega\preceq\omega\preceq b(p)T_j\omega.
\tag{B15}
\]
No input spectrum, rank, tensor-product assumption, or bound on \(\dim R\) is used. In particular this applies after all other physical qubits have already experienced arbitrary channels.

## B3. Exact conditional entropy-production density

Parameterize physical depolarizing noise by
\[
s=-\ln(1-4p/3),\quad p(s)=\tfrac34(1-e^{-s}),\quad
\mathcal D_s=e^{-s}\operatorname{id}+(1-e^{-s})T.
\tag{B16}
\]
Then \(\mathcal D_s=\mathcal N_{p(s)}\), and
\[
\frac{d}{ds}\mathcal D_s^{\otimes n}=L\mathcal D_s^{\otimes n},
\qquad L=\sum_{j=1}^n(T_j-\operatorname{id}).
\tag{B17}
\]
Fix an arbitrary input purification \(\psi_{RQ}\), including a legal full singlet input if desired, and put
\[
\omega_{R B}(s)=(\operatorname{id}_R\otimes\mathcal D_s^{\otimes n})(\psi_{RQ}),
\quad \omega_B(s)=\operatorname{Tr}_R\omega_{R B}(s).
\]
Restrict \(R\) to its input support. For every \(s>0\), the full replacement component gives
\[
\omega_{R B}(s)\succeq(1-e^{-s})^n\psi_R\otimes I_B/2^n>0.
\tag{B18}
\]
Therefore entropy derivatives below are ordinary finite derivatives for \(s>0\); endpoint statements follow by improper integration and entropy continuity, not by inserting \(s=0\) in a logarithm.

Define
\[
J_j(X)=D(X\Vert T_jX)+D(T_jX\Vert X).
\tag{B19}
\]
Because \(\log(T_jX)=-I\log2+\log(\operatorname{Tr}_jX)\) acts trivially on qubit \(j\),
\[
\operatorname{Tr}(X-T_jX)\log(T_jX)=0.
\]
Consequently
\[
J_j(X)=\operatorname{Tr}(X-T_jX)\log_2 X,
\quad \frac{d}{ds}S(X(s))=\sum_jJ_j(X(s)).
\tag{B20}
\]
Let the local conditional response be
\[
\kappa_j(s)=J_j(\omega_{R B}(s))-J_j(\omega_B(s)).
\tag{B21}
\]
Writing \(B_{\bar j}\) for all Bob qubits except \(j\), the forward relative-entropy difference is exactly
\[
\begin{aligned}
&D(\omega_{R B}\Vert T_j\omega_{R B})-D(\omega_B\Vert T_j\omega_B)\\
&=[1-S(B_j\mid R B_{\bar j})]-[1-S(B_j\mid B_{\bar j})]\\
&=I(R:B_j\mid B_{\bar j})=:q_j(s).
\end{aligned}
\tag{B22}
\]
The reverse difference
\[
\xi_j(s)=D(T_j\omega_{R B}\Vert\omega_{R B})-D(T_j\omega_B\Vert\omega_B)\ge0
\tag{B23}
\]
is nonnegative by data processing under \(\operatorname{Tr}_R\). Therefore
\[
\boxed{\kappa_j=q_j+\xi_j\ge0.}
\tag{B24}
\]
This displays the reverse data-processing defect that a formula using only \(q_j\) would omit. It is not set to zero.

Apply(B3) to \(\rho=\omega_{R B}\), \(\sigma=T_j\omega_{R B}\), \(T=\operatorname{Tr}_R\), using the genuine physical comparison(B15). The resulting complete, dimension-free conditional response theorem is
\[
\boxed{
\left(1+\frac1{4(1-p)}\right) I(R:B_j\mid B_{\bar j})
\ \le\ \kappa_j
\ \le\ \left(1+\frac3{4p}\right)I(R:B_j\mid B_{\bar j}),
\quad0<p<3/4.
}
\tag{B25}
\]
This holds for arbitrary \(n\), arbitrary complete references, arbitrary logical inputs, and arbitrary other-site processing. The constants are uniform on any declared compact \(p\)-interval bounded away from0. The theorem does NOT require a small classical or quantum memory. It is a consequence of actual Pauli weights, not covariance alone.

## B4. Exact finite increments, area, and what has not closed

Let \(\ell(s)=I(R:E_s)=S(\psi_R)+S(R\mid B_s)\), with \(E_s\) a genuine whole complement, and let \(t(s)=S(\psi_R)-2\ell(s)\). Then
\[
\ell'(s)=-\frac{d}{ds}I(R:B_s)=\sum_j\kappa_j(s),\qquad
t'(s)=-2\sum_j\kappa_j(s).
\tag{B26}
\]
For \(0\le s_0<s_1<\infty\),
\[
\ell(s_1)-\ell(s_0)=\int_{s_0}^{s_1}\sum_j\kappa_j(s)\,ds,
\quad t(s_0)-t(s_1)=2\int_{s_0}^{s_1}\sum_j\kappa_j(s)\,ds.
\tag{B27}
\]
When \(s_0=0\), the integral means the monotone improper limit. Equivalently, composing the actual channels and retaining the fresh noise environment \(F\) gives the finite identity
\[
t(s_0)-t(s_1)=2I(R:F\mid B_{s_1}).
\tag{B28}
\]
At \(s=0\), \(I(R:B)=2S(\psi_R)\); at \(s\to\infty\), \(\omega_{R B}\to\psi_R\otimes I/2^n\), so \(I(R:B)\to0\). Thus
\[
\boxed{\int_0^\infty\sum_j\kappa_j(s)\,ds=2S(\psi_R).}
\tag{B29}
\]
This is an all-input quantum area identity. The known stabilizer correction-class area formalism is a special operational interpretation, not needed for this derivation.

Combining(B25) and(B27) gives controlled bounds using the physical conditional mutual-information profile. For any \(0<s_0<s_1\),
\[
\int_{s_0}^{s_1}\!\left(1+\frac1{4(1-p(s))}\right)\sum_jq_j(s)\,ds
\le\ell(s_1)-\ell(s_0)
\le\int_{s_0}^{s_1}\!\left(1+\frac3{4p(s)}\right)\sum_jq_j(s)\,ds.
\tag{B30}
\]
The measure is \(ds=4\,dp/(3-4p)\), not \(dp\). On compact intervals all constants are explicit. Pointwise conditioning involves the complete quantum system \(B_{\bar j}\), whose dimension can be exponential. The theorem is uniform in that dimension; it does not compress or reconstruct that system.

The unresolved part is now clear and remains substantial. The scalar quantity \(\sum_jq_j(s)\) is NOT fixed by the total area, nor by the input entropy. The theorem controls the conversion between that physical profile and true entropy loss, but no universal tight comparison of profiles of nearoptimal joint and locally reoptimized inputs has been proved. Nothing in(B25)-(B30) supplies an effective physical fusion tail or a matching lower bound.



\clearpage

# 继承基础：真实互补折叠与全输入熵坐标斜率

以下是第十五轮已证明内容的原样摘录，不计为本轮新结果。

# Round15 independent audit proofs: real noise response and complementary folding

All logarithms below are base2. No priority claim. The complete singlet domain of the project is always embedded into the original physical qubits; several facts below are stronger and hold for every physical density matrix. The historical rate reduction is not proved here.

## D1. Canonical physical reference, with all environment coordinates retained

Let \(\rho\) be any state on \(L\) physical qubits, let \(\upsilon=I/2^L\), and let \(|\psi\rangle_{RA}\) be a full purification. For a product Pauli law \(w_{\boldsymbol p}\), choose
\[
W_{\boldsymbol p}=\sum_P\sqrt{w_{\boldsymbol p}(P)}P\otimes|P\rangle_E,
\quad B_{\boldsymbol p}=\Phi_{\boldsymbol p}(\rho),
\quad E_{\boldsymbol p}=\Phi^c_{\boldsymbol p}(\rho).
\tag{D1}
\]
Here \(\boldsymbol p=(p_1,\ldots,p_L)\in[0,3/4]^L\), with probability \(1-p_j\) of identity and \(p_j/3\) of each nonidentity Pauli. Set
\[
H(\boldsymbol p)=\sum_j h_4(p_j),\quad c=L-S(\rho),
\quad D_B(\boldsymbol p)=D(B_{\boldsymbol p}\Vert\upsilon),
\quad D_E(\boldsymbol p)=D(E_{\boldsymbol p}\Vert\Phi^c_{\boldsymbol p}(\upsilon)).
\tag{D2}
\]
Pauli Hilbert-Schmidt orthogonality gives \(\Phi^c_{\boldsymbol p}(\upsilon)=\operatorname{diag}w_{\boldsymbol p}\). The actual complementary output has the same diagonal, because \(P^\dagger P=I\). Hence
\[
D_B=L-S(B),\qquad D_E=H(\boldsymbol p)-S(E),
\qquad 0\le D_B,D_E\le c.
\tag{D3}
\]
The upper bounds are data processing of \(D(\rho\Vert\upsilon)=c\). Vanishing Pauli weights at endpoints are handled by deleting their zero coordinates; equivalently by continuity from the interior. The full purification and purity of \(RBE\) give
\[
\ell_{\boldsymbol p}(\rho):=I(R:E)=S(\rho)-I_c(\rho,\Phi_{\boldsymbol p})
=H(\boldsymbol p)-c-D_E(\boldsymbol p)+D_B(\boldsymbol p).
\tag{D4}
\]

## D2. Opposite monotonicities of Bob and environment distinguishability

Suppose \(\boldsymbol q\ge\boldsymbol p\) coordinatewise. For every \(p_j<3/4\), define
\[
r_j=\frac{q_j-p_j}{1-4p_j/3}\in[0,3/4].
\tag{D5}
\]
The qubit Bloch multiplier of \(\mathcal N_p\) is \(1-4p/3\), so
\(\mathcal N_{q_j}=\mathcal N_{r_j}\circ\mathcal N_{p_j}\).
Thus \(\Phi_{\boldsymbol q}=\mathcal M\circ\Phi_{\boldsymbol p}\), with \(\mathcal M=\bigotimes_j\mathcal N_{r_j}\). All these channels fix \(\upsilon\); therefore
\[
D_B(\boldsymbol q)\le D_B(\boldsymbol p).
\tag{D6}
\]
For the complementary inequality it is essential to use a real sequential dilation, rather than equate error-label bases. Let \(U_1:A\to B_1E_1\) dilate \(\Phi_{\boldsymbol p}\), and let \(U_2:B_1\to B_2F\) dilate \(\mathcal M\). Their composition has complementary output \(E_1F\). Stinespring uniqueness supplies an environment isometry from a minimal complement of \(\Phi_{\boldsymbol q}\) into this sequential complement. Composing that isometry with \(\operatorname{Tr}_F\) yields a channel \(\mathcal T\) such that, for all inputs \(X\),
\[
\mathcal T(\Phi^c_{\boldsymbol q}(X))=\Phi^c_{\boldsymbol p}(X).
\tag{D7}
\]
For the canonical physical complements in the interior, both are minimal because all Pauli Kraus operators are nonzero and linearly independent. At endpoints the assertion follows by restricting to their support or by continuity. Apply D7 to both \(\rho\) and the SAME physical \(\upsilon\), then data processing gives
\[
D_E(\boldsymbol q)\ge D_E(\boldsymbol p).
\tag{D8}
\]
The reference output is transported along the actual channel \(\mathcal T\); it is not an independently chosen marginal. No environment has been deleted from the original leakage definition.

## D3. All-input entropy-coordinate response bound

Bob postprocessing makes \(I(R:B)\) nonincreasing. Since \(I(R:B)+I(R:E)=2S(\rho)\), it follows that \(\ell\) is nondecreasing. Subtract D4 at the two parameter vectors and use D6-D8:
\[
\boxed{0\le\ell_{\boldsymbol q}(\rho)-\ell_{\boldsymbol p}(\rho)
\le H(\boldsymbol q)-H(\boldsymbol p).}
\tag{D9}
\]
More precisely the slack is the sum of two genuine data-processing defects,
\[
H(\boldsymbol q)-H(\boldsymbol p)-[\ell_{\boldsymbol q}-\ell_{\boldsymbol p}]
=[D_E(\boldsymbol q)-D_E(\boldsymbol p)]
+[D_B(\boldsymbol p)-D_B(\boldsymbol q)]\ge0.
\tag{D10}
\]
This holds for every physical mixed input, all complete references, all dimensions of its support, and hence for every legal encoded singlet input. There is no stabilizer, flat spectrum, nearoptimizer, or iid-input assumption.

In particular, for equal noise on all sites and \(0\le p\le q\le3/4\),
\[
0\le\ell_q-\ell_p\le L[h_4(q)-h_4(p)],
\quad0\le t_p-t_q\le2L[h_4(q)-h_4(p)].
\tag{D11}
\]
The entropy coordinate \(a=h_4(p)/2\) increases continuously from0 to1. Define
\(F_\rho(a)=\ell_{p(a)}(\rho)/(2L)\).
For all \(a_2\ge a_1\),
\[
0\le F_\rho(a_2)-F_\rho(a_1)\le a_2-a_1.
\tag{D12}
\]
Therefore \(F_\rho\) is absolutely continuous, has an almost-everywhere derivative \(g_\rho\in[0,1]\), and
\[
\ell_0=0,\quad\ell_{3/4}=2S(\rho),\qquad
\boxed{\int_0^1 g_\rho(a)\,da=S(\rho)/L.}
\tag{D13}
\]
The second endpoint uses the full replacer channel, whose complement contains a reversible copy of the input. Equivalently \(I(R:B)=0\) there. This is a quantum-information response area theorem for arbitrary mixed input. For a maximally mixed stabilizer-code input \(S(\rho)=k\), the area is the code rate, agreeing with the scope in Mandal-Gökduman-Pfister. Here it is proved without classical correction-class variables. It is NOT a claim that every allowed curve is physically realizable, or that the area or slope locates its leakage threshold.

## D4. Exact complementary depolarizing channel and involution

This actual channel identity is Lemma21 of the primary paper arXiv2610.22710v1; we independently reconstruct it here. Let \(\sigma_0=I,\sigma_1=X,\sigma_2=Y,\sigma_3=Z\), and let
\(\alpha=\sqrt{1-p},\ \beta=\sqrt{p/3}\).
Let \(|\phi\rangle=(|00\rangle+|11\rangle)/\sqrt2\), and \(|\psi_e\rangle=(\sigma_e\otimes I)|\phi\rangle\). Choose the physical environment split \(E=E_1E_2\) by
\[
W_p=\alpha I\otimes|\psi_0\rangle
+\beta\sum_{e=1}^3\sigma_e\otimes|\psi_e\rangle.
\tag{D14}
\]
This is only a unitary change of basis of the canonical four-dimensional environment. Since
\(\operatorname{Tr}_{E_2}|\psi_e\rangle\langle\psi_f|=\sigma_e\sigma_f/2\),
\[
\operatorname{Tr}_{E_2}\Phi_p^c(X)
=\frac12\sum_{e,f}\sqrt{w_ew_f}\operatorname{Tr}(\sigma_f\sigma_eX)\sigma_e\sigma_f.
\tag{D15}
\]
Write \(X=(\operatorname{Tr}X)I/2+\sum_{a=1}^3\operatorname{Tr}(\sigma_aX)\sigma_a/2\). The identity coefficient in D15 is unchanged, while every nonidentity coefficient has multiplier
\[
\theta(p)=2\alpha\beta+2\beta^2.
\tag{D16}
\]
For example the four ordered pairs \((e,f)\) with \(e+f=a\) contribute \(2\alpha\beta+2\beta^2\). Pauli commutation phases in the trace and product cancel. Consequently, as LINEAR MAPS on all operators,
\[
\boxed{\operatorname{Tr}_{E_2}\Phi_p^c=\mathcal N_{f(p)},\qquad
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.}
\tag{D17}
\]
This identity therefore extends to entangled inputs and arbitrary reference systems, and tensorizes site by site. No environmental half is forgotten in the original complement; D17 describes a lawful subsequent processing used for data processing.

For \(0\le p\le3/4\), define
\[
\alpha'=\frac{\alpha+3\beta}{2},\quad\beta'=\frac{\alpha-\beta}{2}.
\tag{D18}
\]
Both are nonnegative, \(\alpha'^2+3\beta'^2=1\), and \(f(p)=3\beta'^2\). The linear transformation D18 squares to the identity. Thus \(f(f(p))=p\), and it is decreasing. Its unique fixed point is \(p=1/4\). In particular \(f(p)\ge p\) for \(0\le p\le1/4\).

## D5. Full-reference folding and the complete missing term

For any \(L\)-qubit physical input \(\rho\), let the actual p-noise environment be \(E_1^LE_2^L\) as in D14. Set
\[
C_p(\rho)=I(R:E_2^L\mid E_1^L)\ge0.
\tag{D19}
\]
Because the original global state \(RB^LE_1^LE_2^L\) is pure,
\(I_c(R\rangle E_1^LE_2^L)=-I_c(R\rangle B^L)\). On the other hand,
\[
I_c(R\rangle E_1^LE_2^L)-I_c(R\rangle E_1^L)
=I(R:E_2^L\mid E_1^L)=C_p(\rho).
\tag{D20}
\]
By D17 the retained half is precisely the q-noise output for the SAME input, with \(q=f(p)\). Thus
\[
\boxed{I_c(\rho,\Phi_p)+I_c(\rho,\Phi_q)=-C_p(\rho)\le0,}
\tag{D21}
\]
or equivalently \(\ell_p+\ell_q=2S(\rho)+C_p(\rho)\). Equality means that this particular conditional mutual information vanishes; it does not imply a dimension-small quantum memory, a single recovery map for all inputs, or that q-output equals the whole complement.

For \(0\le p\le1/4\), set
\[
\Delta H=L[h_4(q)-h_4(p)],\quad
\Delta_E=D_E(q)-D_E(p)\ge0,\quad
\Delta_B=D_B(p)-D_B(q)\ge0.
\tag{D22}
\]
D4 gives \(I_{c,p}-I_{c,q}=\ell_q-\ell_p=\Delta H-\Delta_E-\Delta_B\). Together with D21 this proves the exact three-defect formula
\[
\boxed{2I_{c,p}(\rho)=\Delta H-\Delta_E-\Delta_B-C_p(\rho).}
\tag{D23}
\]
In particular
\[
\boxed{I_{c,p}(\rho)\le\frac L2[h_4(f(p))-h_4(p)].}
\tag{D24}
\]
It holds at every blocklength, for ALL physical inputs and hence for the full singlet input. The usual regularized coherent-information formula would yield the same capacity upper bound. The formula of the scalar upper matches Theorem23 of arXiv2610.22710v1, which is stated there for stabilizer code families. We make no priority or best-known-bound claim; its scalar value is generally loose and established depolarizing upper bounds can be stronger.

For the project's tilted score, D23 gives
\[
\boxed{t_p(\rho)=\Delta H-S(\rho)-\Delta_E-\Delta_B-C_p(\rho).}
\tag{D25}
\]
Combining D25 with \(t_p\le S(\rho)\) also yields \(t_p\le\Delta H/2\). This does not prove the final tight rate. It exposes three costs that may depend extensively on the input and cannot be independently dropped in a tight argument.

