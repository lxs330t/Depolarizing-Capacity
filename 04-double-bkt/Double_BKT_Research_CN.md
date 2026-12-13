# 退极化信道的两个临界端点与最低余弦模

2026 年 12 月 13 日 · 独立研究稿，尚未经外部同行复核。结论中的“全容量”均允许一般非稳定子输入。各篇的解析论证与脚本核实的有限算术分开列明。

## 先读结论

给定总非恒等 Pauli 错误概率 \(p\)，
\[
 N_p(\rho)=(1-p)\rho+\frac p3(X\rho X+Y\rho Y+Z\rho Z),\qquad
 \omega_p=(\mathrm{id}\otimes N_p)(|\Phi^+\rangle\langle\Phi^+|).
\]
\(R(p)=\mathsf R_\to(p)\) 是从 n 份独立的 \(\omega_p\) 用局域操作及 Alice 向 Bob 的经典通信、在误差趋零时得到的最大渐近 Bell 对数除以 n。发送半个 Bell 对能产生该资源，反过来可用它传态模拟 Pauli 信道。正向经典通信不提高量子容量，因此
\[
 R(p)=Q(N_p)=\sup_{n\ge1}\frac1n\max_\rho I_c(\rho,N_p^{\otimes n}),\qquad
 H(p)=1-h_2(p)-p\log_2 3 .
\]
\(I_c=S(B)-S(E)\) 在这里以 bit 计，B 是 Bob 输出，E 是互补输出。下文的 \(\ln\) 均为自然对数。记 \(Q_{\rm ss}\) 为额外允许对称侧信道的容量，\(Q\le Q_{\rm ss}\)。

本轮没有求出整个区间的精确 \(R(p)\)。推进最远的地方，是在一个真实的稳定子编码族里把左临界点、平方根指数及其常数同时算出，并将右侧辅助容量的指数常数夹到相差约 \(0.23\%\) 的区间。两个计算都出现第一 Dirichlet 余弦模。

图解见同名研究包中的 Double_BKT_Modes.png。

## 一　全容量可以使用的两条新界

令 \(\eta=1-4p/3,\ \nu=2\sqrt{(1-p)p/3}+2p/3\)，\(p_\times\) 为 \(\nu=\eta^2\) 的根。等价地
\[
 \eta_\times^3+\eta_\times^2=1,\qquad p_\times=0.1838417503149804\ldots .
\]
令 \(s=p-p_\times,\ \epsilon=1/4-p\)。本轮得到
\[
 \boxed{\begin{aligned}
 R(p)-H(p)&\ge c\,e^{-B_L/\sqrt{s}}
 &&(s\downarrow0^+),\\
 R(p)&\le e^{-b/\sqrt{\epsilon}}
 &&(\epsilon\downarrow0^+,\ 0<b<b_-),\\
 B_L&=1.010574044895\ldots,\qquad
 b_-=\pi^2\sqrt{27/1568}=1.295115789953\ldots .
 \end{aligned}}
\]
第一行有某个统一常数 \(c>0\)，没有把它设成 1。第二行对每个固定的 b 都在对应的充分小邻域成立。若无辅助容量提前归零，第二行依然成立。因为这两条界各缺一个方向，不能用它们宣告完整双 BKT 猜想成立。

## 二　左端，能够在一族真实编码中精确计算

取每个顶点度数为 2 或 4 的随机配对图，每条边放一个 qubit，取环空间 C 的所有 Z 校验的共同正本征空间的归一化投影为输入。设 z 为随机沿边到达一个顶点后其余边数的期望。图上出现两个不同阈值。

| 量 | 临界关系 | 含义 |
|---|---|---|
| Bob 端的熵亏损 | \(z\eta^2=1\) | 在左侧及取等时，每位成本趋于零 |
| 环境端的熵亏损 | \(z\nu=1\) | 在右侧有正的每位收益 |
| 两者相交 | \(\nu=\eta^2\) | \(z_\times=1/\eta_\times^2=1+\eta_\times\) |

设 \(z=\eta^{-2}\)，先固定 p 取大块极限。用 \(\Delta_{\rm graph}\) 表示该族平均每位相干信息超过 H 的部分。取上、下极限均可，或在第 06 篇的固定邻域优化 z。后者允许 Bob 付出正的广延成本。则
\[
 \boxed{\Delta_{\rm graph}(p)=0\quad(0\le p\le p_\times),\qquad
 \Delta_{\rm graph}(p)=\Theta\!\left(e^{-B_L/\sqrt{s}}\right)\quad(s\downarrow0^+).}
\]
这里 \(\Theta\) 位于指数外。特别地，若完整容量的超额也有同一个指数常数，额外乘一个趋零的 \(s^\alpha\)（\(\alpha>0\)）已经与可达下界矛盾。

指数常数可以由单个错误的似然步长直接算出。设 \(q=p/3,\ w=1-p,\ \ell=\ln(w/q),\ g=\ln(\nu/\eta^2)\)，则
\[
 \sigma_p^2=\frac{2\sqrt{wq}}{\nu}\ell^2,\qquad
 B_L=\frac{\pi\sigma_\times}{\sqrt{8g'(p_\times)}}.
\]
在环境错误的两种解释之间，似然比的对数按 \(0,\pm\ell\) 游走。指数倾斜后它是对称的，方差为 \(\sigma_p^2\)。若将游走限制在 \([-T,T]\)，最低余弦模的损失是 \(\pi^2\sigma_p^2/(8T^2)\)。分支放大量 g 与这个损失平衡时，\(T\sim B_L/\sqrt{s}\)。每位的熵收益正好与 \(e^{-T}\) 同阶。

证明中，树估计给每个似然窗口的上界，沿随机揭示概率积分消去多余的幂。下界用同一余弦构造经典后验试探分布，经校验插值转成真实相干信息。有限块插值余量可取 \(100/\sqrt n\) bit/次，故存在 \(n=O(e^{2B_L/\sqrt s})\) 的内块实现该量级。单点整数证书例如 \(R(0.184)-H(0.184)>5.49622\times10^{-47}\)，这个小数值是保守下界。

## 三　右端，最优辅助指数常数的窄区间

写 \(b_+=\pi^2\sqrt{31/1792}\)。令 \(L_{\rm ss}(\epsilon)=\sqrt\epsilon\ln[1/Q_{\rm ss}(N_{1/4-\epsilon})]\)，有
\[
 \boxed{1.295115789953\ldots=b_-
 \le\liminf L_{\rm ss}\le\limsup L_{\rm ss}
 \le b_+=1.298110281326\ldots,\qquad b_+^2/b_-^2=217/216 .}
\]
这尚未给出极限存在性。两数的相对间距约为 \(0.2312\%\)，所指是对数指数常数，直接相除容量可能有很大误差。

右端物理机制是 Bob 只在一个宽度 \(O(\sqrt{\epsilon})\) 的对数谱窗口中可能优于环境。要集中到如此窄的窗口，所需 Fourier 频宽至少与 \(1/\sqrt{\epsilon}\) 同阶，条带解析性让可用信号指数衰减。上界涉及频带内的 Riccati 方程，下界直接取频带端点为零的余弦。这个共同的最低模给了两个端点一个数学联系。它不足以证明两侧属于二维 XY 模型的同一普适类。

还有两个结论可用于寻找真实编码。第一，对任意固定 \(a<1.52852479\)，充分接近 \(1/4\) 时，全部 \(n\le a/\sqrt\epsilon\) 的真实输入的最大相干信息和单次私密信息都为零。第二，对两条纯码字 \(|u\rangle,|v\rangle\) 只须计算
\[
 P=N_p^{\otimes n}(|u\rangle\langle u|),\quad Q_v=N_p^{\otimes n}(|v\rangle\langle v|),\quad C=N_p^{\otimes n}(|u\rangle\langle v|).
\]
则
\[
 R(p)>0\iff \exists\,n,u,v:\quad
 \|P^{-1/4} C Q_v^{-1/4}\|_2^2>\operatorname{Tr}\sqrt P\sqrt{Q_v}.
\]
逆幂限于支撑，二范数为未归一化 Hilbert–Schmidt 范数。两侧分别等于环境和 Bob 的输出亲和度。判据允许任意 n，单个小块失败不能判定容量为零。第 03 篇给出了把一个成功见证变成正相干信息的具体重复次数判据。

## 四　全区间状态

| 位置 | 目前能支持的结论 |
|---|---|
| \(0\le p\le p_L=0.03158327589\ldots\) | 前期独立证明稿给 \(R=H\)，本轮沿用。该证明尚待外部复核 |
| \(p_L<p\le p_\times\) | 一般输入的等号未定。图族的等号不排除其他编码更早开启 |
| \(p_\times<p<p_h=0.18928962491\ldots\) | \(R>H>0\)，左端有本轮新的定量下界 |
| \(p_h\le p<1/4\) | \(H\le0\)。已有有限正容量点，完整正容量区间和速率仍未确定。文献证据见第 09 篇 |
| \(p=1/4\) | 反可降解给 \(R=0\) |

前期在 \(p=0.10\) 得到 \(0.372508156338603160<R(0.10)<0.372718934084078\)。本轮的端点分析没有缩小这个内点区间。

若用最简洁的方式表述目前最值得检验的假设，可以保留“真临界点 \(p_\times\) 和 \(1/4\)”并进一步检验“随机环空间给出左侧最优指数常数，辅助信道给出右侧最优指数常数”。后面两句是新一层假设。即使它们都对，中间函数仍需要独立证明。

## 复核与接续顺序

1. 左端依次读 05 的第 1、2、4 节，08 的第 1 节，07 全篇，06 全篇。05 第 3、5 节另给较短的对数渐近证明。08 收录有限长度和数值证书。
2. 右端读 01 的观测量提升和频率乘子，02 的解析反演和 Schur 补。03、04 讨论无辅助物理约束。09 区分既有文献和本轮新推导。
3. 压缩包附上一轮原封存档 previous.zip，其中另含更早的低噪声稿和研究历史。若只看本轮，可直接读各篇。所有稿件均为研究推导，未经第三方核证。
4. 解压后使用 Python 3.9 或更高版本运行 `python3 -B verify_all.py`。有限检验包括整数界、全部小图配对、非对易矩阵、滤波器及行列式。它们不能验证无限维数或任意块长的解析结论。

---

# 第 05 篇　随机环空间稳定子输入的精确临界律

2026-12-13，独立研究稿。本文给出真实量子输入、双侧解析估计和最先出现的临界常数。证明只需要有限维相干信息下界、基础概率和下面详述的插值。尚待独立复核。

## 1　定理与两种噪声

记
\[
 q=p/3,\quad w=1-p,\quad \eta=1-4q,\quad
 \nu=2\sqrt{wq}+2q,\quad \ell=\ln(w/q),\quad
 g=\ln(\nu/\eta^2),\qquad H(p)=1-h_2(p)-p\log_2 3.
\]
用 \(p_\times\) 表示 \(g=0\) 的根，\(p_\times=0.1838417503149804\ldots\)。下标 \(\times\) 表示在这个点取值。
\[
 \sigma_p^2=\frac{2\sqrt{wq}}{\nu}\ell^2,\qquad
 B_g=\frac{\pi\sigma_\times}{\sqrt8}=2.5478510050\ldots,\quad
 B_L=\frac{B_g}{\sqrt{g'(p_\times)}}=1.01057404489\ldots .
\]

图有 n 条边，每条边对应一个物理 qubit。度为 2 和 4 的顶点分别有 \(m_2,m_4\) 个，\(2m_2+4m_4=2n\)。把顶点的半边均匀随机配对，允许环和重边。等价地，把 n 个变量各自的两个插口与全部顶点插口均匀匹配。令
\[
 z_n=\frac{2m_2+12m_4}{2n}=1+4m_4/n\longrightarrow z\in[1,3].
\]
z 是沿随机边到达一个顶点后可选的其余边数的平均。按以下方式构造输入
\[
 C=\ker_{\mathbb F_2}\partial_G,\qquad
 \rho_C=2^{-n}\sum_{c\in C}Z^c.
\]
\(\partial_G\) 是模二顶点边关联矩阵。自环在关联矩阵中给零列。C 是所有顶点都具有偶度的边集，\(\rho_C\) 是一组交换 Z 校验的共同正本征空间的归一化投影。给定 \(p,z\) 和度数趋近方式，记
\[
 \Delta_n(p,z_n)=\mathbb E_G[I_c(\rho_C,N_p^{\otimes n})/n]-H(p)
\]
为 bit/次的平均增益，\(\underline\Delta,\overline\Delta\) 为其下、上极限。本文给的界对任何趋近方式都成立。先取 \(n\to\infty\)，再取临界极限。

**定理 A。** 当 \(z\eta^2\le1\) 时，若 \(z\nu\le1\)，则 \(\underline\Delta=\overline\Delta=0\)。若 \(z\nu>1\) 则 \(\underline\Delta>0\)。在 \(p\to p_\times,\ h=\ln(z\nu)\downarrow0\) 且 \(z\eta^2\le1\) 的任意路径上，
\[
 \lim\sqrt h\ln(1/\underline\Delta)=
 \lim\sqrt h\ln(1/\overline\Delta)=B_g . \tag{20}
\]
特别地，可以将图按物理噪声调到 \(z=\eta^{-2}\)。于是 \(h=g\)，根的位置是 \(z_\times=1/\nu_\times=1+\eta_\times\)，后者恰好来自 \(\eta_\times^3+\eta_\times^2=1\)。给全容量的无条件推论是
\[
 \boxed{\limsup_{p\downarrow p_\times^+}
 \sqrt{p-p_\times}\ln\frac1{Q(N_p)-H(p)}\le B_L .} \tag{21}
\]
这是下界方向。式 (20) 为指定随机码族的精确对数渐近，未作全容量的匹配上界声称。上极限、下极限的写法避开假设平均增益本身对每个 p 都有极限。

## 2　两个精确的经典表达式

此后熵用 nat。对任一图，
\[
 (I_c-n H(p))\ln 2=D_E-D_B.
\]
右边分别是相对于完全混合输入时两端基准的相对熵。对 Bob，输入在计算基是 \(C^\perp\) 上均匀，通道独立翻转每位的概率是 \(2q\)。所以 \(D_B=n\ln2-H_{\rm nat}(X+e)\)，其中 X 是均匀割空间字，e 为这些翻转。用 Walsh 展开或二阶 Rényi 界，
\[
 0\le D_B\le\ln\sum_{c\in C}(\eta^2)^{|c|}. \tag{22}
\]
对环境，误差基按 Pauli 字模 C 分块。不同陪集没有相干，每个陪集是一块秩一矩阵，因为稳定子对码空间作用为恒等。块的迹等于陪集概率。故环境散度为真实错误给定其陪集的熵。等价地，令均匀 \(U\in C\) 经过二元输入对称信道 \(\mathcal W\)，传 x 时输出为独立 Pauli 错误乘 \(Z^x\) 后的标号（忽略相位），则
\[
 D_E=H_{\rm nat}(U\mid\mathcal W^{\otimes n}(U),G=g_0). \tag{23}
\]
这里 \(g_0\) 表示当前固定图。因为每个输出下的后验就是相应陪集上的归一化错误概率。发送 0 时的全对数似然比 L 以概率 \(w,q,2q\) 取 \(\ell,-\ell,0\)。其 Bhattacharyya 系数为 \(\nu\)，以 \(e^{-L/2}\) 重加权并归一化后，一个步长的方差恰为 \(\sigma_p^2\)。

**Bob 的精确零成本区间。** 对 \(s\ge0\) 有
\[
 \mathbb E\sum_{c\in C}s^{|c|}=
 \sum_{j=0}^n\frac{\binom nj s^j}{\binom{2n}{2j}}
 [x^{2j}](1+x^2)^{m_2}(1+6x^2+x^4)^{m_4}.
\]
给定 j 条边，它们的 \(2j\) 个插口在所有插口中均匀选取，每点需取偶数个，便得此式。多项式按系数被 \((1+x^2)^{m_2}(1+3x^2)^{2m_4}\) 控制。用 Maclaurin 初等对称均值不等式，\(x^{2j}\) 的系数至多为 \(\binom nj z_n^j\)。再用 \(\binom nj^2\le\binom{2n}{2j}\) 得
\[
 \frac1n\mathbb E D_B\le\frac{\ln(n+1)}n+[\ln(z_n\eta^2)]_+ .
\]
故 \(z\eta^2\le1\) 时极限为零。这里即使平均分支数只渐近取等也成立。

## 3　环境熵上界来自树上的实余弦

二元输入输出对称信道简称 BMS。以下一律用全对数似然比，不用半对数。对 BMS 消息 a，L 按发送 0 采样，
\[
 \mathcal H(a)=\mathbb E\ln(1+e^{-L}),\quad
 Z(a)=\mathbb E e^{-L/2},\quad
 F_k(a)=\mathbb E[e^{-L/2}\cos(kL)] .
\]
可有 \(L=+\infty\)，此时贡献均为零。由 \(\ln(1+x)\le\sqrt x\) 知 \(\mathcal H\le Z\)。同一比特的独立观测记作 \(a*b\)，对应 L 相加。由 BMS 对称性，\(e^{-L/2}da(L)\) 是偶测度，故 \(F_k(a*b)=F_k(a)F_k(b)\)，Z 为 \(k=0\) 特例。独立比特的异或消息记作 \(a\boxast b\)，则 \(X=|\tanh(L/2)|\) 相乘。给定无符号 L 大小后，
\[
 F_k(a)=\mathbb E f_k(X),\qquad
 f_k(x)=\sqrt{1-x^2}\cos(2k\operatorname{atanh}x).
\]
这些公式来自两种符号的条件概率比为 \(e^{|L|}\)。所有混合消息均保留混合标签。

**截断余弦引理。** 取小 \(k>0,\ T=\pi/(2k)\)，有
\[
 F_k(a_1\boxast\cdots\boxast a_j)\le\sum_{i=1}^j F_k(a_i)+C(j+1)e^{-T/2},
 \quad 1\le j\le3 . \tag{24}
\]
确实 \(x_0=\tanh(T/2)\) 为首个零点，
\[
 f_k''(x)=-(1+4k^2)\cos(2k\operatorname{atanh}x)/(1-x^2)^{3/2}
\]
在 \([0,x_0]\) 非正且 \(f'_k(0)=0\)。在 \(x_0\) 以后用切线延长，再减去延长函数在 1 的值。切线在 1 的值恰为 \(-2k e^{-T/2}\)。所得函数 \(\tilde f\) 非负、凹、递减且 \(\tilde f(1)=0\)，与 \(f_k\) 的一致差至多 \(C e^{-T/2}\)。函数 \(b(s)=\tilde f(1-s)\) 是增凹函数且 \(b(0)=0\)，于是 \(b(s+t-st)\le b(s)+b(t)\)，当 \(s+t>1\) 可先缩至两项和为 1。对 X 的乘法即得 (24)。在 \(k=0\) 有精确的 \(Z(\boxast_i a_i)\le\sum_i Z(a_i)\)。

**另一个尾界。** 对任意固定 \(0<\delta<1\)，在 \(|L|\le(1-\delta)T\) 余弦至少为 \(\sin(\pi\delta/2)\)。外部的倾斜概率至多 \(2e^{-(1-\delta)T/2}\)，因 \(Z=\mathbb E\operatorname{sech}(|L|/2)\)。故
\[
 Z(a)\le C_\delta\big(F_k(a)+4e^{-(1-\delta)T/2}\big). \tag{25}
\]

**有限深树与极限次序。** 在随机边处看固定深度，出现碰撞概率 \(O_{\rm depth}(1/n)\)。到达的顶点度 j 渐近独立，服从插口分布 \(\rho_j=\lim j m_j/(2n)\)，\(z=\sum_j\rho_j(j-1)\)。可把均匀 C 码字的条件熵改写为独立均匀位经过通道，再把全部真实校验结果给解码者的条件熵。每个可行的综合征可平移为零，BMS 协变性使平均条件熵不变。只保留根附近树上的检查和观测，删除其他信息，根比特条件熵只能增大。对独立先验，树上可精确消去叶节点。校验节点的已知奇偶符号只翻转消息符号，沿真实比特规范化后得到独立 BMS 消息。因此若
\[
 a_0=\mathcal W,\qquad b_j=\sum_{r=2,4}\rho_r a_j^{\boxast(r-1)},\qquad
 a_{j+1}=\mathcal W*b_j,
\]
则由联合熵不超过单体熵和，
\[
 \limsup_n n^{-1}\mathbb E D_E\le
 \mathcal H(\mathcal W*b_j*b_j)\le \nu z^2 Z(a_j)^2
 \quad\text{对每个固定 j}. \tag{26}
\]
这里 j 表示深度。没有假定有限图的全局最优解码等于树上传信。

设
\[
 \nu(k)=F_k(\mathcal W)=2q+2\sqrt{wq}\cos(k\ell).
\]
小 k 时它为正。由 (24)，若 \(z\nu(k)<1\)，则
\[
 \limsup_j F_k(a_j)\le \frac{C e^{-T/2}}{1-z\nu(k)} .
\]
如果 \(z\nu\le1\)，先取深度极限再让 \(k\to0\)，由 (25)、(26) 得熵率零，即使临界处的分母为 \(O(k^2)\) 也不影响。现在设 \(h=\ln(z\nu)>0\) 很小，固定 \(0<\lambda<1\)，选
\[
 T=(1-\lambda)\frac{\pi\sigma_p}{\sqrt{8h}},\qquad k=\pi/(2T).
\]
因 \(\ln(z\nu(k))=h-\sigma_p^2 k^2/2+O(k^4)\)，有 \(1-z\nu(k)\ge c_\lambda h\)。于是
\[
 \limsup_n n^{-1}\mathbb E D_E
 \le C_{\lambda,\delta} h^{-2}\exp[-(1-\delta)T].\tag{27}
\]
让 h 趋零以后再让 \(\lambda,\delta\) 趋零，就得到 (20) 所需上界。平方来自根边两端同时有独立的树消息。

## 4　环境熵下界所用的插值公式

置 \(P(x)=\sum P_r x^r\)，其中 \(P_r\) 为顶点计数比例的极限，\(\bar r=P'(1)\)，\(\rho_r=rP_r/\bar r\)。给任意 BMS 试探消息 V，定义
\[
 U=\sum_r\rho_r V^{\boxast(r-1)}.
\]
则
\[
 \liminf_n\frac{\mathbb E D_E}{n}
 \ge \mathcal H(\mathcal W*U*U)+2\mathcal H(V)
 -2\mathcal H(V*U)-\frac{2}{\bar r}\sum_r P_r\mathcal H(V^{\boxast r}). \tag{28}
\]
这是 [Montanari, Tight bounds for LDPC and LDGM codes under MAP decoding](https://arxiv.org/abs/cs/0407060) 定理 2 第 3 项和式 (6.2) 在变量度 2 的特例。其检查度多项式只含偶次，故在整条实轴上凸。下面再给一个用少量已知比特解耦的证明，避免依赖任何一般的精确 Bethe 解猜想。

**解耦引理。** 对任意 n 个二元变量及任意已知数据，额外随机揭示 J 个独立均匀抽取的变量及其指标，允许重复，J 在 \(0,\ldots,L-1\) 均匀。对至多四个新独立均匀指标，给定全部数据后，其联合后验与各自边缘乘积的平均相对熵为 \(O(1/L)\)。确实令 \(b_j\) 为已揭示 j 个变量后下一个随机变量的平均条件熵。它非增，且在 \([0,\ln 2]\) 内。链式法则把所求量写成至多四项 \(b_J-b_{J+s}\) 的期望，求和望远镜即得。若从至少 \(\gamma n\) 个空闲插口中抽取且每变量最多两个插口，指标的联合抽样概率被独立均匀抽样的常数倍压住（固定 \(\gamma>0\)），故同样趋零。此处空闲集合由图决定，先固定图再揭示。用 Pinsker 和有限字母熵连续性，校验熵可按独立后验计算，误差 \(o(1)\)。多条独立信道的互信息加法误差也为 \(o(1)\)，因为输出总相关由输入总相关控制。

**替换过程。** 从 n 个独立均匀比特及其 \(\mathcal W\) 观测开始。先在全部变量插口上放独立的 U 观测，但均匀随机空出 R 个插口，R 在 \([\gamma n,2\gamma n]\) 内的整数上均匀。另作前述 \(L=\lfloor\sqrt n\rfloor\) 个以内的随机揭示，始终保留。按随机顺序把校验节点逐一放入。对下一个度 r 节点，从尚放 U 的插口中均匀抽 r 个，把它们的 U 观测删掉，改为给出这些比特的真实异或。可预先随机排列全部插口，把末 R 个空出。按顺序用前面的插口执行替换，因此任意时刻的真实检查部分服从标准匹配。总顶点数记 m，做 \(m-\lceil 2\gamma n\rceil\) 步即可，取 \(\gamma\) 充分小。此时还剩 \(O(\gamma n)\) 个插口和检查未处理。每个二元观测或检查改变熵至多 \(\ln2\)，所以起点与终点相对于所需两个模型的总误差为 \(O(\gamma n+\sqrt n)\)。

固定已做的真实检查后，先删去本轮 r 个 U、尚未加入校验时的模型称为中间模型。它在剩余插口中均匀空出 \(R+r\) 个，再从空位中均匀选 r 个用于新校验。因 R 均匀，\(R+r\) 的分布与 R 的全变差为 \(O(1/(\gamma n))\)，对有界的单步熵差可改用同一中间模型，去掉它对 r 的依赖。新插口可由有放回抽样替代，碰撞误差 \(O(1/(\gamma n))\)。余下检查度分布在平均意义下距全局分布 \(O_\gamma(n^{-1/2})\)，由无放回抽样的方差公式即得。在剩余检查数至少 \(2\gamma n\) 的整个过程中这个估计一致。即使后验与剩余度数相关，乘上有界单步函数仍只有上述误差。

**每步熵差。** 在中间模型的后验中，令 \(u_l\) 为随机空闲插口对应比特的条件磁化强度 \(\mathbb E[(-1)^X\mid\mathrm{data}]\) 的 \(2l\) 次方在插口上的平均。令 \(v_l=\mathbb E\tanh^{2l}(L_V/2)\)，则 U 的对应矩为 \(U_l=P'(v_l)/\bar r\)。设 \(c_l=1/[2l(2l-1)]\)。由
\(h_{\rm nat}((1+x)/2)=\ln2-\sum_{l\ge1}c_l x^{2l}\)，在可忽略的平均误差下，加入真实校验使熵减少 \(\ln2-\sum c_l u_l^r\)，原先的 r 个 U 观测使熵减少 \(r\sum c_l U_l(1-u_l)\)。后一式由把 BMS 写成带已知可靠度的二元对称信道而得。故替换后的熵减去替换前的熵，平均至少为
\[
 -\ln2+\sum_l c_l\big(P(u_l)+P'(v_l)(1-u_l)\big)
 \ \ge\ -\ln2+\sum_l c_l\big(P(v_l)+P'(v_l)(1-v_l)\big)
\]
再作后验平均并扣回 \(o(1)\)。第二步用凸性，级数绝对可和。乘以 \(m/n\to2/\bar r\)，加起点每位 \(\mathcal H(\mathcal W*U*U)\)，先令 n 趋大再令 \(\gamma\to0\)。利用
\(\mathcal H(V\boxast U)+\mathcal H(V*U)=\mathcal H(V)+\mathcal H(U)\) 即得 (28)。这个恒等式是对两个独立比特和它们的观测先揭示异或再揭示其中一位的熵链式法则。


## 5　截断余弦的反向构造

定义有限部分的倾斜测度 \(\tilde a(dx)=e^{-x/2}a(dx)\)，其质量为 \(Z(a)\)。给一个非负偶密度 f，若 \(\int e^{x/2}f(x)dx\le1\)，则令 \(a(dx)=e^{x/2}f(x)dx\)，剩余概率放在 \(+\infty\)，即得到一个合法 BMS 消息。具体可按绝对似然选择二元对称信道，剩余概率给完美观测。连续混合也可在固定参数下由有限混合逼近。

设试探 V 取有限 L 的概率为 \(\alpha\)，\(Z(V)=\beta\)。对有界正整数 r，
\[
 \|\widetilde{V^{\boxast r}}-r\tilde V\|_{\rm TV,mass}\le C_r\alpha\beta .
\]
这里使用符号测度绝对值的总质量。恰有一个有限消息时贡献 \(r(1-\alpha)^{r-1}\tilde V\)，至少两个有限时用 \(\sqrt{1-\prod X_i^2}\le\sum_i\sqrt{1-X_i^2}\) 即得余项。对变量卷积 \(*\)，倾斜测度则直接作普通卷积。熵是有界核 \(\kappa(x)=e^{x/2}\ln(1+e^{-x})\) 对倾斜测度的积分。这些事实给
\[
 \begin{aligned}
 \mathcal H(\mathcal W*U*U)&=z^2\mathcal H(\mathcal W*V*V)+O(\alpha\beta^2),\\
 \mathcal H(V*U)&=z\mathcal H(V*V)+O(\alpha\beta^2),\\
 \mathcal H(V^{\boxast r})&=r\mathcal H(V)-\tbinom r2\mathcal H(V*V)+O(\alpha\beta^2).
 \end{aligned}
\]
最后一式由前节对偶恒等式逐次加一条 V 得出。这一步保留两个 Bhattacharyya 因子，若仅用出现三个有限消息的概率，会损失临界常数。把三式代入 (28)，得到
\[
 \liminf_n n^{-1}\mathbb E D_E
 \ge z\big[z\mathcal H(\mathcal W*V*V)-\mathcal H(V*V)\big]-C\alpha\beta^2 .\tag{29}
\]

现在令
\[
 f_T(x)=T^{-1/2}\cos(\pi x/(2T))\,{\bf1}_{|x|\le T},\qquad
 \tilde V(dx)=a_T f_T(x)dx,\qquad a_T=e^{-T/2}T^{-6}.
\]
有 \(\|f_T\|_2=1\)，\(\beta=O(a_T\sqrt T)\)，\(\alpha\le e^{T/2}\beta=O(T^{-11/2})\)，所以大 T 时试探合法，余项 \(O(\alpha\beta^2)=o(a_T^2/T^2)\)。
令 \(C_T(x)=(f_T*f_T)(x)\)。因偶性，这也是平移自相关。对于固定 x，
\[
 T^2(1-C_T(x))\longrightarrow \pi^2x^2/8,\qquad
 0\le T^2(1-C_T(x))\le\pi^2x^2/8 .
\]
这是恒等式 \(1-C_T(x)=\|f_T(\cdot-x)-f_T\|_2^2/2\) 和 \(f_1\) 的弱导数平方范数 \(\pi^2/4\) 的直接应用。核 \(\kappa\) 有指数尾，二阶矩有限，\(K_0=\int\kappa(x)dx>0\)。环境步长的倾斜测度记作 \(\nu\mathbb P_J\)，它均值为零，方差为 \(\sigma_p^2\)（这里均值方差指归一化的 \(\mathbb P_J\)）。于是
\[
 \begin{aligned}
 \mathcal H(V*V)/a_T^2&=\int \kappa(x) C_T(x)\,dx,\\
 \mathcal H(\mathcal W*V*V)/a_T^2
 &=\nu\int\kappa(x)\mathbb E C_T(x-J)\,dx,\\
 \frac{\mathcal H(\mathcal W*V*V)}{\mathcal H(V*V)}
 &=\nu\left(1-\frac{\pi^2\sigma_p^2}{8T^2}+o(T^{-2})\right). \tag{30}
 \end{aligned}
\]
最后一步的二阶项相减恰抵消核自身的二阶矩。p 在根附近变化时步长一致有界，支配收敛仍适用。

若 \(z\nu>1\) 固定，取足够大 T 即有正的下界。若 \(h=\ln(z\nu)\downarrow0\)，固定 \(\lambda>0\)，取
\[
 T=(1+\lambda)\frac{\pi\sigma_p}{\sqrt{8h}} .
\]
则 (29) 右侧至少为 \(c_\lambda h e^{-T}T^{-12}\)。结合 (27)，再让 \(\lambda,\delta\) 趋零，可见每位的环境熵亏损上下极限共有精确的对数渐近。由第 2 节 Bob 的零成本性便证定理 A。由于对每个 n 期望不超过某张有限图的值，而一般量子容量是所有有限块每位相干信息的上确界，(21) 也是物理输入的可达结论。换底的 \(\ln2\) 在指数常数中消失。

## 6　图标度与物理含义

根附近
\[
 g'(p_\times)=
 \left[\frac{(1-2p)/\sqrt{3p(1-p)}+2/3}{\nu}
 +\frac8{3\eta}\right]_{p=p_\times}=6.3564081409\ldots .
\]
式 (20) 和 (21) 的常数都能从一个三点步长分布读出。Bob 端的二阶信息传播按 \(\eta^2\) 衰减，环境中两个 Pauli 错误难以区分的质量按 \(\nu\) 衰减。图把二者同时放大 z 倍。只有在 \(z\nu>1\) 且 \(z\eta^2\le1\) 的一侧，两种效应才被分离。根处两个阈值同时取等。对数似然的随机游走在宽度 \(2T\) 的区间内，最低模为余弦，代价是 \(\pi^2\sigma^2/(8T^2)\)。令它等于超临界量 h 给出 \(T\sim\pi\sigma/\sqrt{8h}\)。两端独立消息带来的指数为 \(e^{-T}\)。

这里的双侧渐近针对随机图平均相干信息的超额。图可以有依赖 n 的环，推导没有把所有约束都当作独立，也没有把环数直接当作编码收益。若希望把结论表述为典型图，交换两对匹配线只改变有界个奇偶约束。按独立比特加综合征模型，环境熵变化为 \(O(1)\)。Bob 的随机顶点标号经两张图得到的输出至多在有界个坐标不同，熵变化也是 \(O(1)\)。对均匀随机排列逐步揭示，利用交换两项的耦合及 Azuma 不等式，每位熵在固定 p 下以概率趋一偏离期望 \(o(1)\)。这允许在先固定 p、后取大块时用典型图表述，未证明最优图、任意编码或临界双极限的统一收敛。

---

# 第 07 篇　环空间增益的常数倍双侧界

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

---

# 第 08 篇　有限块构造与可复算的噪声点

2026-12-13。将第 05 篇的熵下界另证一次，得到显式有限长度误差。证明不用钉扎解耦，改用 Gibbs 副本和随机空位。两种证明可互核。这里的正相干信息意味着存在渐近编码率，内块本身不承担所有外层传输任务。

## 1　有限长度不等式

取 \(n\ge1024\)，沿用度 2、4 的配置模型。所有比例用当前实际整数度数给出的比例，\(z=z_n\)，P 是顶点分布多项式，\(\bar r=P'(1)\)。记 \(\mathcal B_n(V)\) 为 (28) 右端的 nat 数值。对任意试探 V，
\[
 \frac{\mathbb E D_E}{n}\ge\mathcal B_n(V)-\frac{100\ln2}{\sqrt n} .\tag{44}
\]
取 \(M=\lceil\sqrt n\rceil\)，顶点数 m 介于 \(n/2\) 与 n。先把 \(2n\) 个插口随机排列，均匀空出末尾 \(R\in\{M,\dots,2M-1\}\) 个，前面放 U 观测。另把所有真实顶点校验随机排列。在前 \(m-2M\) 步中，每次将下一个校验的 r 个插口按排列从前面取出，删去上面的 U 观测，再给出真实异或。因为尚余至少 \(4M\) 个插口，步骤总可执行。初始与全 U 系统的条件熵相差至多 \(2M\ln2\)，终止与真实模型的条件熵相差至多 \(10M\ln2\)，后者只须再删除至多 \(8M\) 个 U 并加入 \(2M\) 个异或检查。熵在这两个系统间按原先独立均匀变量加综合征的写法比较。

固定此前的真实检查及匹配。记空位数为 s 的中间系统，是在未匹配插口中均匀空出 s 个，其余各放 U。其余未使用的排列未知，因而新填入或用于检查的空位是均匀抽样。对于下一步检查度 r，加入校验时的中间系统空位数为 \(R+r\)。其熵代价在 \([0,\ln2]\)，故在平均时可将空位数改为 R，误差至多 \(r\ln2/M\)。恢复原来 r 条一元观测的互信息可以逐条加回，空位数依次为 \(R+r,\dots,R+1\)。每一项都只依赖当前中间系统及一个均匀空位，故分别以 R 取代，共至多 \(r(r+1)\ln2/(2M)\) 误差。这样无需把 r 个一元观测的互信息假定成可加。真实检查抽 r 个空位，可以改成有放回，额外误差至多 \(6\ln2/M\)。三个误差总计每步至多 \(20\ln2/M\)。

固定 R 个空位与全部当前观测。记空位对应的真实符号为 \(X_i\)（允许不同空位对应同一符号），用尖括号表示其联合后验期望，并令 \(u_l=R^{-1}\sum_i\langle X_i\rangle^{2l}\)。取联合后验的 \(2l\) 份条件独立副本。对均匀有放回的 r 个空位，
\[
 \mathbb E_{i_1,\dots,i_r}\langle X_{i_1}\cdots X_{i_r}\rangle^{2l}
 =\left\langle\left(\frac1R\sum_i\prod_{\alpha=1}^{2l}X_i^{(\alpha)}\right)^r\right\rangle
 \ge u_l^r.
\]
这里 r 为偶数，Jensen 对整个 \([-1,1]\) 有效。由二元熵级数，本步的熵增量下界在扣误差前可取
\[
 F_r=-\ln2+\sum_l c_l\left[u_l^r+r U_l(1-u_l)\right],\qquad
 U_l=P'(v_l)/\bar r.
\]
它介于 \(-\ln2\) 和 \(4\ln2\) 之间。给定过去，R 个空位的中间系统分布不依赖下一步的 r。若剩余 j 个检查中度 4 的比例为 \(\hat P_4\)，则把度数分布改回全局 \(P_4\) 的条件误差至多 \(5\ln2|\hat P_4-P_4|\)。其平均由超几何方差控制在 \(5\ln2/(2\sqrt j)\) 以内，累加至多 \(5\sqrt n\ln2\)。此时第 05 篇的凸切线不等式直接适用。补回省略的 \(2M\) 项理论增量再耗至多 \(8M\ln2\)。于是总误差至多 \((20M+20n/M+5\sqrt n)\ln2\)，小于所列的 \(100\sqrt n\ln2\)。这就证明 (44)。

## 2　无需只给无穷块的存在性

取
\[
 m_4=\lfloor n(\eta^{-2}-1)/4\rfloor,\qquad m_2=n-2m_4 .
\]
此时 \(z_n\eta^2\le1\)，Bob 端每位成本至多 \(\log_2(n+1)/n\)。由 (44) 和第 07 篇下界，存在常数 \(C_0,c_0>0\)，当 \(p\downarrow p_\times\) 时可以取一个真实的有限图输入满足
\[
 \boxed{\quad n\le C_0 \exp[2B_L/\sqrt{p-p_\times}],\qquad
 I_c(\rho_C)/n-H(p)\ge c_0\exp[-B_L/\sqrt{p-p_\times}].\quad}\tag{45}
\]
具体取 n 为一个充分大固定常数乘 \(e^{2T_*}\) 后向上取整。分支数取整引起 \(h\) 的变化为 \(O(1/n)\)，\(T_*\) 的变化为 \(O(1/(nh^{3/2}))=o(1)\)。取大常数使插值误差小于收益的一半即可。由于换动两个插口只能改变有界个检查和 Bob 输出比特，排列鞅的涨落在总量上为 \(O(\sqrt n)\)，增大常数可令均匀随机抽图有固定正成功概率。若只要求存在性，直接用平均即可。式 (45) 仍是很大的内块规模，没有给出长块所需的高效解码器。

## 3　有限噪声点的有理证书

为了使单点数值可以用整数运算检查，使用一个比第 07 篇更保守的 V。令有限似然分支为该篇的 m 阶归一化格点余弦，以概率 \(\alpha\) 抽取，剩余给完美消息。每条校验只保留恰有一条有限输入的情况，因该情况下异或保留相同的可靠度，得到
\[
 z_{\rm eff}=\frac{3-z}{2}+3\frac{z-1}{2}(1-\alpha)^2 .
\]
由 (41) 和 (42)，允许固定实数 \(z=\eta^{-2}\) 取整数图列的极限，
\[
 Q-H\ge (z_{\rm eff}^2\nu_m-z)\frac{\alpha^2(m+1)}{A_m^2}
\]
只在括号为正时使用。这里 \(\ln 2\) 由 nat 换 bit 已约掉。使用
\[
 \nu_m\ge2q+2\sqrt{wq}(1-\vartheta_m^2/2),\qquad
 A_m\le\frac{2\vartheta_m(w/q)^{m/2}}{(1-\sqrt{q/w})^2}
\]
即可全程用有理上下夹逼。第一式来自余弦，第二式沿两端往内用 \(\sin x\le x\) 后延长几何级数。脚本先用浮点值选择 m，再用有理数重新检查，选择步骤不影响证书。以下只是保守下界，不能据此拟合真实容量。

| 总错误率 p | 格点半宽 m | 严格的 \(Q-H\) 下界，bit/次 |
|---|---:|---:|
| 0.183842 | 781 | \(7.7071\,10^{-899}\) |
| 0.18385 | 136 | \(1.01420\,10^{-168}\) |
| 0.1839 | 51 | \(6.2286\,10^{-71}\) |
| 0.184 | 31 | \(5.49622\,10^{-47}\) |
| 0.185 | 12 | \(1.7622\,10^{-22}\) |
| 0.186 | 9 | \(2.9117\,10^{-18}\) |
| 0.187 | 7 | \(4.7086\,10^{-16}\) |
| 0.188 | 6 | \(1.01542\,10^{-14}\) |
| 0.189 | 6 | \(8.1084\,10^{-14}\) |
| 0.1892896249 | 5 | \(1.24925\,10^{-13}\) |

在这些点中靠近 hashing 零点的若干处，已有其他编码可给更高可达率。此处用同一图机制连续逼近 \(p_\times\)。脚本为 certify_left.py。若需要一个显式的有限 n 充分判据，把 z 换成实际 \(z_n\)，再扣去 \(100/\sqrt n+\log_2(n+1)/n\) 即可。表中的 m 只标志试探分布，和图的物理块长 n 有别。

---

# 第 06 篇　从临界图到允许越过临界的图族

沿用环空间稿。此处允许把分支数推到 \(z\eta^2>1\)，检验 Bob 端有广延成本时能否改善左端量级。

## 1　Bob 端的三次代价下界

写 \(z_\times=1/\eta_\times^2\)。在它与 \(p_\times\) 的固定小邻域内，存在一致正常数 c 使
\[
 \liminf_n n^{-1}\mathbb E D_B\ge c[z\eta^2-1]_+^3 . \tag{31}
\]
事实上这里可允许整个 \(1\le z\le3\)，p 保持在根附近即可。

给各图顶点独立均匀符号 \(X_v\)，在每条边给出 \(Y_{ij}=X_iX_j Z_{ij}\)，其中 Z 为独立均值 \(\eta\) 的符号。这样 \(Y\) 正是 Bob 的计算基分布，即使图不连通也成立。设 \(m\) 是顶点数，\(\lambda(x)=[(1+x)\ln(1+x)+(1-x)\ln(1-x)]/2\)。有
\[
 D_B=H_{\rm nat}(X|Y)-m\ln2+n\lambda(\eta).
\]
取 \(0<s<1\)，用可靠度 \(t=\eta\sqrt s\) 的二元对称观测作为每个顶点插口的初始独立观测。依次用真实边信道替换两个插口，留下 \(\lceil\gamma n\rceil\) 条边以后收尾。与环空间稿第 4 节相同，先留出 \(2\lceil\gamma n\rceil\) 个随机插口，在最后 \(O(\gamma n)\) 步直接用每个观测改变至多 \(\ln2\) 来估计。这里每次都使用两个插口，不需要随机化空位数。另随机揭示 \(o(n)\) 个顶点比特，用同一个解耦引理。顶点度至多 4，随机空位对的指标分布仍被均匀分布常数倍支配。

在删去两个一元观测的中间系统中，令 \(u_l\) 为未使用空位上后验磁化的 \(2l\) 阶矩。新边给出的互信息为
\(\lambda(\eta)-\sum_l c_l\eta^{2l}u_l^2\)，原两观测给 \(2\sum_l c_l\eta^{2l}s^l(1-u_l)\)，两式都允许平均 \(o(1)\) 误差。相减后用 \(u_l^2-2s^l u_l\ge-s^{2l}\)。从而每步条件熵增量至少为
\(-\lambda(\eta)+2\lambda(t)-\lambda(\eta s)-o(1)\)。

令 \(D_j(t)\) 为同一个均匀符号被 j 路各自独立的可靠度 t 通道观测后，联合输出相对于均匀分布的散度。对应单顶点条件熵为 \(\ln2-j\lambda(t)+D_j(t)\)。相加后，\(\sum j m_j=2n\) 使线性观测项消去，得
\[
 \liminf_n n^{-1}\mathbb E D_B
 \ge\sum_{j=2,4}\omega_j D_j(\eta\sqrt s)-\lambda(\eta s),\qquad
 \omega_j=\lim m_j/n .\tag{32}
\]
这里先令 n 趋无穷，再令 \(\gamma\downarrow0\)。单顶点联合输出相对均匀律的密度为
\(\frac12\prod_i(1+t y_i)+\frac12\prod_i(1-t y_i)\)。
其非恒定部分以 \(t^2\sum_{i<k}y_i y_k\) 开头。由 Walsh 正交及 \(x\ln x\) 展开，
\(D_j(t)=\binom j2 t^4/2+O(t^6)\)。又 \(\sum\omega_j\binom j2=z\)，故 (32) 的下界为
\[
 \frac12\eta^2 (z\eta^2-1)s^2+O(s^3).
\]
当 \(x=z\eta^2-1>0\)，取 \(s=c' x\) 并令固定 \(c'>0\) 充分小即证 (31)。

## 2　局部最优分支数的刚性

固定充分小的 \(\delta_0>0\)，考虑一个事先固定的图族，允许的所有极限分支数为 \(1\le z\le z_\times+\delta_0\)。保留全部趋近方式，取各自上极限的上确界，记为 \(\Delta_{\rm graph}\)。这里的零基准可由 \(z=1\) 得到。则
\[
 \boxed{\begin{aligned}
 \Delta_{\rm graph}(p)&=0 &&(0\le p\le p_\times),\\
 \lim_{p\downarrow p_\times^+}\sqrt{p-p_\times}
 \ln(1/\Delta_{\rm graph}(p))&=B_L .
 \end{aligned}}\tag{33}
\]
若将上极限全部换成下极限，结论不变。这里的图族包括 Bob 成本为正的图。尚未将全局 \(z\le3\) 或任意非随机图列入此优化。

证明如下。由 (27)，对任意 \(b<B_g\)，在 \(p,z\) 充分接近临界时，若 \(h=\ln(z\nu)>0\)，每位环境收益的上极限至多 \(e^{-b/\sqrt h}\)。若 \(h\le0\)，环境收益率为零。写 \(y=\ln(z\eta^2)\)，则 \(h=g+y\)，且 (31) 给 Bob 成本至少 \(c[y]_+^3\)。当 \(p=p_\times\)，有 \(g=0\)。取固定小 \(\delta_0\)，正 y 一侧的指数项严格小于三次成本，其他 z 由 (26) 给零。对更小 p，固定输入的 \(D_E-D_B\) 随 p 非减，由 B 端后处理和 E 端丢弃附加环境即得。对 \(z=1\) 可以取全度二的图，在整个区间内两率都为零。这证明第一行。

现在固定任意接近 \(B_g\) 的 b，若 \(\delta_0\) 起初只按某个较小 \(b_0>0\) 选定，可先用 \(b_0\) 把一切有正收益的 y 迫到零。具体地，若 \(y\ge g>0\)，则 \(h\le2y\)，对于足够小的固定邻域，\(e^{-b_0/\sqrt{2y}}<cy^3\)，矛盾。若 \(0<y<g\)，正收益要求
\[
 y\le c^{-1/3}e^{-b_0/(3\sqrt{2g})}=o(g).
\]
若 \(y\le0\) 则直接有 \(h\le g\)。所以所有有正收益的图统一满足 \(0<h\le g+o(g)\)，可以重新使用任意 \(b<B_g\) 的上界。取 \(y=0\) 配合 (20) 实现匹配的反向估计。最后换元 \(g=g'(p_\times)(p-p_\times)+O((p-p_\times)^2)\) 即证 (33)。

还可由相同推导看出，达到最优对数常数的路径必须满足 \(y=o(g)\)。若有子列 \(y\le-c'g\)，则 \(h\le(1-c')g\)，导致严格更快的指数衰减。故这个族中分支数的选择在一阶上由 Bob 的临界条件锁定。

---

# 第 01 篇　反可降解端的通用指数常数

独立推导，2026-12-13。尚未经同行复核。本篇可独立于前一轮的端点上界阅读。相对熵和互信息取 nat，容量以 bit/次计。

## 1　命题

令 \(B=N_p,\ E=N_p^c\)，三个非恒等 Pauli 各以 \(q=p/3\) 发生，\(w=1-p,\ r=\sqrt{wq},\ \eta=1-4q,\ \nu=2r+2q\)。令
\[
 \epsilon=\tfrac14-p,\quad d=\sqrt\epsilon,\quad
 C=224/27,\quad j_*=7/9,\quad a_*=2/3,\qquad
 b_-=\pi^2\sqrt{\frac{a_*^2}{4j_* C}}
     =\pi^2\sqrt{27/1568}=1.29511578995\ldots.
\]
对任意 \(0<b<b_-\)，存在 \(d_b>0\)，使 \(0<d<d_b\) 时
\[
 Q(B)\le Q_{\rm ss}(B)\le e^{-b/d}. \tag{1}
\]
这是渐近判据。此处没有给 \(d_b\) 的显式数值，若需要某一具体小 \(\epsilon\) 的有限常数可用旧稿的非渐近式。最重要的是量词对全部参考维数一致。

对任意非负迹一态对 \(P,Q\)，写
\[
 A(P,Q)=\operatorname{Tr}\sqrt P\sqrt Q .
\]
给任意 \(n\) 和任意输入态对，可额外携带任意同一参考系统。用 \(A_B,A_E\) 表示全 \(B^{\otimes n}\)、全 \(E^{\otimes n}\) 的输出重叠。另有
\[
 \boxed{A_E\le(1+e^{-b/d})^n A_B,\qquad
 1-A_E\ge(1-e^{-b/d})^n(1-A_B).} \tag{2}
\]
同样两式适用于把平方根重叠换为任一固定 \(0<\alpha<1\) 的 \(\operatorname{Tr}P^\alpha Q^{1-\alpha}\)。阈值可依赖于 \(\alpha\)。(2) 特别控制 \(A_B\) 已经指数小时的相对误差。

## 2　变分式和一次观测量提升

对一位物理输入和参考系统上的任意满秩态对 \(\rho,\sigma\)，记其参考边缘为 \(R,S\)，Bloch 系数为 \(X_i=\operatorname{Tr}_A(\sigma_i\rho),Z_i=\operatorname{Tr}_A(\sigma_i\sigma)\)。用 \(P,Q\) 表示同一输出端的两态。对 \(t=e^u\) 设
\[
 K_{P,Q}Y=PY+tYQ,\quad
 f_{P,Q}=\max_Y(2\Re\langle P,Y\rangle-\langle Y,K_{P,Q}Y\rangle).
\]
优化遍历所有复矩阵，内积为 Hilbert–Schmidt 内积，第一变元取共轭。解为 \(Y=K_{P,Q}^{-1}P\)，代入其他候选时的损失恰为与最优解之差的 \(K_{P,Q}\) 范数平方。在各自谱基下 \(Y_{ab}=p_a\langle a|b\rangle/(p_a+tq_b)\)，故
\[
 D(P\Vert Q)=\int (f_{P,Q}-(1+t)^{-1})du,\quad
 A_\alpha(P,Q)=\frac{\sin\pi\alpha}{\pi}\int t^{\alpha-1}(1-f_{P,Q})\,du .\tag{3}
\]
第二式由 \(\int_0^\infty y^{\alpha-1}(1+y)^{-1}dy=\pi/\sin\pi\alpha\) 直接得出。积分均在整条 u 实轴上。

写 Bob 最优解为 \(I H_0+\sum_i\sigma_i H_i\)，张量号省略，\(H=(H_1,H_2,H_3)\)。在这个三分量矩阵空间上定义自伴算子
\[
 R_0 H=(RH_i)_i,\qquad S_0 H=(H_i S)_i,\qquad
 (L H)_i=-\mathrm i\sum_{jk}\varepsilon_{ijk}X_kH_j,\quad
 (M H)_i=\mathrm i\sum_{jk}\varepsilon_{ijk}H_j Z_k .
\]
记 \(K=R_0+tS_0,\ T=L+tM\)。有 \(-R_0\le L\le2R_0\) 及 \(-S_0\le M\le2S_0\)。下界来自 \(\operatorname{Tr}\rho YY^\dagger\ge0\) 或 \(\operatorname{Tr}\sigma Y^\dagger Y\ge0\)，取 \(Y=\sum\sigma_i H_i\) 即可。上界用 \(-R\le X_k\le R\) 归一化后每块范数至多 1，每行列只含两块。右乘同理。下文使用的固定算子对为
\[
 A=R_0+L/4,\quad D_0=S_0+M/4,\qquad
 W=A+tD_0=K+T/4,\quad V=T-K/2.
\]
有 \(3K/4\le W\le3K/2\)。字母 \(D_0\) 只在本篇表示正算子。

在环境误差基 \(|0\rangle,|1\rangle,|2\rangle,|3\rangle\) 中选取
\[
 U_i=|0\rangle\langle i|,\quad V_i=|i\rangle\langle 0|,\quad
 G_i=\mathrm i\sum_{jk}\varepsilon_{ijk}|k\rangle\langle j|.
\]
互补信道取 \(E^\dagger(|i\rangle\langle j|)=\sqrt{w_iw_j}\sigma_i\sigma_j\)，其中 \(\sigma_0=I\)。给实三元组 \(v=(a,b,c)\) 写 \(T_i(v)=aU_i+bV_i+cG_i\)，则
\[
 E^\dagger T_i(v)=[r(a+b)+2qc]\sigma_i ,
\]
\[
 E^\dagger(T_i(v)T_j(v)^\dagger)
 =\alpha_L(v)\delta_{ij}I+\mathrm i\beta_L(v)\sum_k\varepsilon_{ijk}\sigma_k,
\qquad
 \alpha_L=wa^2+qb^2+2qc^2,\quad \beta_L=2rac+q(b^2+c^2).
\]
\(E^\dagger(T_i(v)^\dagger T_j(v))\) 用 \(\alpha_R,\beta_R\)，把 a,b 互换即可。直接相乘也给不同参数的双线性版本，混合项为对称极化，特别是 \(2rac\) 变为 \(r(ac'+ca')\)。所以候选 \(IH_0+\sum_i T_i(v)H_i\) 的纯向量部分二次代价为
\[
 \langle H,Q(v,v)H\rangle,\quad
 Q(v,v)=\alpha_L R_0+\beta_L L+t(\alpha_R S_0+\beta_R M).
\]
多个参数与多个向量的线性组合按同样双线性式求和。只要总的一次矩为 \(\eta\sigma_i H_i\)（对 i 求和），标量项、交叉项和变分式的线性项都与 Bob 完全相同。故 \(f_B-f_E\) 至多为候选向量代价减 \(\langle H,(K+\eta T)H\rangle\)。

## 3　三个方向

取
\[
 v_0=\frac{\eta}{\nu}(1,1,1)+\tfrac49 d^2 v_s,\qquad
 v_s=(1,1,-r/q),\qquad v_a=(1,-1,0).
\]
后两者一次矩为零。在环境候选上分别用 \(H,F,G\) 乘 \(v_0,v_s,v_a\)。逐项展开，在 \(d\to0\) 得
\[
 \begin{aligned}
 Q(v_0,v_0)-(K+\eta T)&=C d^2 W+O(d^4 K),\\
 Q(v_0,v_s)&=-\tfrac23 V+O(d^2K),\\
 Q(v_0,v_a)&=a_*(A-tD_0)+O(d^2K),\\
 J:=Q(v_a,v_a)&=(w+q)K+qT=j_* W-\tfrac19 V+O(d^2K).
 \end{aligned} \tag{4}
\]
这里 \(O(d^kK)\) 的意义是以 \(K^{-1/2}\) 左右合同后算子范数为 \(O(d^k)\)，常数与参考维数无关。为核对常数，\(\eta/\nu=1+4d^2+O(d^4)\)，第一行在加入 \(v_s\) 之前是 \(d^2(8K+8T/3)\)。对称修正增加 \((4/9)d^2(2K/3-4T/3)\)，恰为 \(Cd^2 W\)。其余二次项均统一为 \(O(K)\)。

我们会用两种积分权重 \(\mu(u)\)，分别为 1 和 \(t^{\alpha-1}\sin(\pi\alpha)/\pi\)。写
\[
 \Delta=\int \mu(f_B-f_E)\,du,\qquad
 N=\int\mu\langle H,WH\rangle du.
\]
若 \(\Delta>0\)，则有
\[
 \int\mu\bigl(\|VH\|_{W^{-1}}^2+\|(A-tD_0)H\|_{W^{-1}}^2\bigr)\,du=O(d^2N). \tag{5}
\]
确实，分别单独允许 \(v_s,v_a\) 的修正。各取向量 \(-c W^{-1}Q(v_0,v_\bullet)H\)，其中 c 为充分小的固定正常数。由于二次代价至多为常数乘 W，交叉项至少抵掉正常数乘 \(\|Q(v_0,v_\bullet)H\|^2_{W^{-1}}\)。对两条不等式分别积分，使用 \(\Delta>0\) 与 (4) 得 (5)。若 \(N=0\)，基础候选已保证 \(\Delta\le0\)。

## 4　参考维数一致的频率成本

取 \(\Lambda=D_0^{-1/2} A D_0^{-1/2}\)，在它的固定谱基上设
\[
 U(u)=(\Lambda+t)^{1/2}D_0^{1/2},\quad
 h=\sqrt\mu\,U H,\quad
 Z=(\Lambda-t)(\Lambda+t)^{-1},\quad
 V'=U^{-\dagger}VU^{-1}.
\]
于是 \(U^\dagger U=W,\ U^{-\dagger}(A-tD_0)U^{-1}=Z\)。
(5) 给 \(\|h\|^2=N\)、\(\|Zh\|+\|V'h\|=O(d)\sqrt N\)，本节以下范数均为 u 上的向量值 \(L^2\) 范数。Z 每个方向是 \(-\tanh((u-\ln\lambda)/2)\)。有 \(\partial_u Z=-(I-Z^2)/2\)。\(V'\) 与一阶导数算子范数一致有界。事实上 \(V\) 与其导数均为 \(O(K)\)，且 \(U'U^{-1}=t/(2(\Lambda+t))\) 范数至多 \(1/2\)。

对任一固定 \(0<v<\pi\)，有
\[
 \int_{|\omega|>\Omega}\|\widehat h(\omega)\|^2d\omega
 \le C_v\,\mathcal M\,e^{-2v\Omega}. \tag{6}
\]
这里 \(\widehat h\) 用 \(e^{-\mathrm i\omega u}\) 的酉 Fourier 约定。按需要可取以下三种 \(\mathcal M\)。

* \(\mu=1\)，比较 \(\rho=\rho_{UFA},\sigma=\rho_U\otimes\rho_{FA}\) 时取 1。这一行的 U 是信息寄存器。
* \(\mu=t^{\alpha-1}\sin(\pi\alpha)/\pi\) 可取 \(A_{\alpha,B}\) 或 \(1-A_{\alpha,B}\) 中较小者。
* \(\mu=1\)，任意态对也可取 \(D_B=D(P_B\Vert Q_B)\)。

证明如下。把 \(t\) 换成 \(t e^{\mathrm i v}\) 作解析延拓，只延拓解及系数，不延拓共轭。因 \(|\lambda+t e^{\mathrm i v}|\le\lambda+t\)，\(W\asymp K\) 且 Bob 态满足 \(c I\otimes R\le P_B\le C'I\otimes R\)（另一态同理），移线后的范数平方至多为常数乘
\[
 \int\mu\|Y_B(te^{\mathrm i v})-I\otimes J(u)\|_{K_{P_B,Q_B}(t)}^2du
\]
对任意参考矩阵 J 均可。这里下界来自 Bob 含固定比例的全混输出，上界来自 \(\rho\le2I\otimes R\)。对 \(A_{\alpha,B}\) 这一尺度，取实轴上的参考最优解 \(J=K_{R,S}^{-1}R\)。实轴距离平方为 \(f_B-f_{R,S}\)，加权积分等于 \(A_{\alpha,\rm ref}-A_{\alpha,B}\)。由 \(P_B\ge(1-\eta)I/2\otimes R\) 及 Q 的对应界，对 \(\alpha,1-\alpha\) 两个幂用算子单调性再用正算子迹配对，得到
\(A_{\alpha,B}\ge(1-\eta) A_{\alpha,\rm ref}\)。故这部分至多是常数倍的 \(A_{\alpha,B}\)。余下的移线差 \(\|Y_B(te^{\mathrm i v})-Y_B(t)\|^2_{K_{P_B,Q_B}(t)}\) 在各自谱基下去掉权重 \(p_a|\langle a|b\rangle|^2\) 后，以 \(y=tq_b/p_a\) 记，有
\[
 \frac{y^2|1-e^{\mathrm i v}|^2}{(1+y)|1+ye^{\mathrm i v}|^2}
 \le 4\tan^2(v/2)\frac{y^2}{(1+y)^3}
 \le 4\tan^2(v/2)\frac y{1+y}.
\]
所以此项可由常数乘 \(1-f_B\) 控制，积分给同一尺度。这里必须减去实轴参考解。如果直接减去恒等矩阵，实轴代价会是 \(f_B-1+t\)，在大 t 处不再可积。

取 \(I\otimes J=I/(1+t e^{\mathrm i v})\) 则由
\[
 \frac{p_a}{p_a+z q_b}-\frac1{1+z}
 =\frac{z(p_a-q_b)}{(p_a+z q_b)(1+z)}
\]
得到实轴上的 \(\sec^4(v/2)(f_B-1/(1+t))\)。由 (3) 给出后两类估计。
对第一类取实轴参考最优解 \(J=K_{R,S}^{-1}R\)。实轴上的距离平方积分为 \(I(U:B|F)\le2\ln2\)。谱基计算给
\[
 \int\|Y_B(te^{\mathrm i v})-Y_B(t)\|_{K_{P_B,Q_B}(t)}^2du\le2\tan^2(v/2),
\]
其中用到 \(\int_0^\infty y(1+y)^{-3}dy=1/2\)。在每个固定满秩例子上，非标量系数在负无穷为 \(O(t)\)，在正无穷为 \(O(t^{-1})\)，乘上 \(U\sqrt\mu\) 仍在闭子带上指数衰减。沿两侧移线再作 Plancherel 即给 (6)。


## 5　最窄可用窗口

设 \(\Delta>e^{-b/d}\mathcal M\) 沿某列 \(d\to0\) 成立。由 (4)，\(N\ge \Delta/(C d^2+O(d^4))\)。选
\[
 \frac{b}{2v}<L_0<\frac{\pi a_*}{4\sqrt{j_* C}},\qquad 0<v<\pi
\]
可行，因为 \(b<b_-\)。由 (6)，频带 \(|d\omega|>L_0\) 的相对质量趋零。

取实值光滑紧支撑函数 m，令 \(\mathcal P\) 为乘子 \(\mathrm i m(d\omega)\) 的 Fourier 算子。它是反自伴的。对算子值乘法 Z 有
\[
 [Z,\mathcal P]=-d Z' m'(d(-\mathrm i\partial_u))+O(d^2),\qquad
 [V',\mathcal P]=O(d). \tag{7}
\]
第二个式子左侧的 \(V'\) 指第 4 节的归一化算子。证明只需把卷积核写成 \(d^{-1}k((u-v)/d)\)，对 \(Z(u)-Z(v)\) 作一阶 Taylor 展开。余项由二阶导数一致界及 \(\int |x|^2|k(x)|dx<\infty\) 控制。第一项的符号可由 \([u,\mathrm i m(d(-\mathrm i\partial_u))]=-d m'(d(-\mathrm i\partial_u))\) 核对。对 \(V'\) 使用一阶导界。结果不依赖谱中心数目。

在 (4) 的候选中取 \(F=0\)，令 \(\sqrt\mu U G=-d\,\mathcal P h\)。逐个 u 可用任意候选，所以变分式允许这样取。由 (5)、(7)，
\[
 2\Re\langle Zh,\mathcal P h\rangle
 =\langle h,[Z,\mathcal P]h\rangle
 =\frac d2\langle h,m'(d(-\mathrm i\partial_u))h\rangle+O(d^2N),
 \quad \|V'\mathcal P h\|=O(d)\sqrt N.
\]
在第一式中去掉 \(Z^2\) 只产生 \(O(d^2N)\)，因为 \(\|Z^2h\|\le\|Zh\|\)。代回二次代价，得到
\[
 \Delta\le d^2\int\left(C-\frac{a_*}{2}m'(d\omega)+j_*m(d\omega)^2\right)
             \|\widehat h(\omega)\|^2d\omega+O(d^3 N). \tag{8}
\]
关键在于 (5) 中的对称修正保证了最后系数可用 \(j_*=7/9\)，若只取粗算子上界，指数常数会变小。

取 \(\lambda>C\) 且 \(L_0<\pi a_*/(4\sqrt{j_*\lambda})\)。在 \([-L_0,L_0]\) 设
\[
 m(x)=\sqrt{\lambda/j_*}\tan\!\left(\frac{2\sqrt{j_*\lambda}}{a_*}x\right).
\]
在首个极点之前光滑截断到零。带内恰有 \((a_*/2)m'-j_*m^2=\lambda\)。带外系数有界，质量 \(o(N)\)。故 (8) 为负，与假设矛盾。这个 Riccati 方程是有限频带上第一 Dirichlet 本征值的另一种写法。

## 6　回到物理编码

第一类给任意辅助态的 \(I(U:BF)-I(U:EF)\le e^{-b/d}\)。[Smith、Smolin 与 Winter](https://arxiv.org/abs/quant-ph/0607039) 引理 1、定理 2 给出其上确界除以 \(2\ln 2\) 为 \(Q_{\rm ss}\)。对无辅助编码，取 \(UA^n\) 纯，按 \(F_i=B_{<i} E_{>i}\) 逐位替换，
\[
 2I_c=I(U:B^n)-I(U:E^n)
 =\sum_i [I(U:B_i F_i)-I(U:E_iF_i)] .
\]
这里 \(I_c\) 暂用 nat，除以 \(2n\ln2\) 即得 (1)。第二类给 \(A_{\alpha,E}-A_{\alpha,B}\le e^{-b/d}\min(A_{\alpha,B},1-A_{\alpha,B})\)。用同一替换法分别相乘得 (2)。互信息和正阶重叠均可逐个固定维数由满秩正则化及连续性去掉满秩假设。

第三类给 \(D_E\ge(1-e^{-b/d})D_B\)。另有一项有用的严格余量。对任意 \(b<b_-\) 存在 \(c_b>0\) 使
\[
 D_E\ge (1-e^{-b/d})D_B+c_b d^2(D_B-D_{\rm ref}). \tag{9}
\]
说明如下。取 \(b<b'<b_-\)，把上节反证中的 \(\Delta\) 换为 \(\Delta+\xi d^2N\)。只须把所有正项系数 C 改成 \(C+\xi\)，选固定 \(\xi>0\) 充分小，就仍可用指数 \(b'\)。若 \(\Delta\) 本身非正，也只需要 \(\Delta+\xi d^2N>0\) 即可推出 (5)，其证明中使用的正项上界随之调整。又 \(D_B-D_{\rm ref}\le C_1 N\)，因为参考最优解是把 Bob 最优解投影到 \(I\otimes J\) 子空间，距离可由去掉向量部分来估计。便得 (9)。

这改善了上一轮有限块全域零容量的系数。任意 \(c<b_-/\ln(7/3)=1.52852\ldots\) 都满足，对充分小的 \(\epsilon\) 和
\[
 n\le c/\sqrt{\epsilon},\qquad
 \max_{\rho_n}I_c(\rho_n,B^{\otimes n})=P^{(1)}(B^{\otimes n})=0. \tag{10}
\]
这里 \(P^{(1)}\) 为单次私密信息优化。证明如下。令 \(\kappa=e^{-b/d}\)，\(c\ln(7/3)<b<b_-\)。对真实 n 位态对无额外参考地使用 (9)，只保留最后一步的余量，对最后位置均匀平均，得到
\[
 D_n^E\ge(1-\kappa)^n D_n^B+
 \frac{c_b d^2(1-\kappa)^{n-1}}{n}\sum_i(D_n^B-D_{-i}^B).
\]
\(D_{-i}^B\) 为全 Bob 输出去掉 i 后的散度。下面证明比使用全局谱上下界更强的一步。

设 \(P\) 为任意全 Bob 输出，\(\mathcal E_i\) 表示把位置 i 退极化为恒等比特的条件期望。写 \(U=\mathcal E_i P\)，
\[
 1-\eta\le U^{-1/2}P U^{-1/2}\le1+3\eta .
\]
这里对 i 施加最后一次噪声，噪声前算子在 0 和 \(4U\) 之间。因 \(\mathcal E_i(U^{-1/2}P U^{-1/2})=I\)，将倒数用区间两端的割线上界，得到
\[
 \mathcal E_i(P^{-1})\le l\,U^{-1},\quad
 l=\frac{3}{4(1-\eta)}+\frac{1}{4(1+3\eta)}=7/3+O(d^2).
\]
在 \(\|F\|_{L_P}^2=\operatorname{Tr}F^\dagger P F\) 下，\(\mathcal E_i\) 的平方范数至多为 l。确实
\(\|\mathcal E_i F\|_{L_P}=\|U^{1/2}\mathcal E_i P^{-1/2}(P^{1/2}F)\|_{\rm HS}\)，其中中间算子写作左乘与投影的复合。该算子乘其伴随为 \(L_{U^{1/2}\mathcal E_i(P^{-1})U^{1/2}}\mathcal E_i\)。右乘权也一样，故 \(K_{P,Q}\) 下仍是同一平方范数上界。

对任意矩阵 Y 有
\[
 Y-\mathcal E_1\cdots\mathcal E_nY
 =\sum_i\mathcal E_1\cdots\mathcal E_{i-1}(I-\mathcal E_i)Y .
\]
令 \(r_i\) 为 Y 到 \(\operatorname{ran}\mathcal E_i\) 在 \(K_{P,Q}\) 下的距离。因 \(I-\mathcal E_i\) 在该子空间为零，第 i 项范数至多 \(l^{(i-1)/2}(1+\sqrt l)r_i\)。平方求和前用 Cauchy 不等式，得 Y 到标量的距离平方至多 \((1+\sqrt l)^2(\sum_{i=0}^{n-1}l^i)\sum_i r_i^2\)。取 Y 为变分最优解，去掉 i 后的散度损失恰为 \(r_i^2\) 的积分，全散度为到标量距离平方的积分。这给出
\[
 \sum_i (D_n^B-D_{-i}^B)\ge c_0 l^{-n} D_n^B.
\]
于是上式的正余量一致超过 \(n\kappa D_n^B\)，因为 \(c\ln(7/3)<b\)。故 \(D_n^E\ge D_n^B\)，在不同输入且 \(D_n^B>0\) 时严格。若 \(D_n^E\) 有限，环境映射为输入张量恒等因子的可逆合同（也可从 Pauli 基的满秩 Choi 分解看出），输入支撑包含，满秩正则化可用联合凸性和下半连续性去掉。把态对取成系综各分量与均值，再取纯态分解，即得 (10)。

(10) 仅针对某块出现任意微小正相干信息。若要传一个逻辑 qubit 且纠缠保真度至少 0.9，则对所得 Bell 对 twirl 后用 hashing，\(n Q(B)\ge1-h_2(0.1)-0.1\log_2 3\)。因而
\[
 \liminf_{\epsilon\downarrow0}\sqrt\epsilon\ln n_{0.9}(\epsilon)\ge b_- .
\]
若不能实现，则 \(n_{0.9}=+\infty\)。这些命题都容许无辅助容量提前消失。

---

# 第 02 篇　用解析滤波器构造辅助容量的指数常数

2026-12-13，独立研究推导，待复核。论证只给对称侧信道辅助容量 \(Q_{\rm ss}\) 的下界。所有积分和中间熵用自然对数。

## 1　目标与局部信号

沿用 \(p=1/4-\epsilon,\ d=\sqrt\epsilon,\ w=1-p,\ q=p/3,\ \eta=1-4p/3\)。记
\[
 b_+=\pi^2\sqrt{31/1792}=1.29811028132\ldots .
\]
下面给出
\[
 \limsup_{\epsilon\downarrow0}\sqrt\epsilon\ln\frac{1}{Q_{\rm ss}(N_{1/4-\epsilon})}\le b_+ . \tag{11}
\]
所用二比特中点例及扩大参考空间的基本策略来自 [Mergen 项目的 12 月 12 日研究日志](https://www.gokhanmergen.com/agentic-information-theory/problems/quantum-capacity-depolarizing.html)。上一轮用有限有理逼近给出指数阶。这里使用条带边界反演、余弦频谱和行列式计算确定常数。

一个参考 qubit 连同一个物理 qubit 上取
\[
 \omega=(I+Z\otimes Z/2)/4,\qquad D=|00\rangle\langle11|+|11\rangle\langle00|.
\]
对 \(M=B,E\)，令 \(W=M(\omega)\)、\(D_M=M(D)\)，参考恒等省略。在 W 的谱基下设
\[
 f_s^M=\sum_{ab}\frac{|(D_M)_{ab}|^2}{(1-s)w_a+s w_b},\qquad F_p(s)=f_s^B-f_s^E .
\]
写 \(x=2s-1,\ u=\ln(s/(1-s))\)。有
\[
 F_p(s)=\frac{56}{3}\epsilon-\frac{31}{24}x^2+
 O(\epsilon^2+\epsilon x^2+x^4)
 =\frac{56}{3}d^2-\frac{31}{96}u^2+O(d^4+d^2u^2+u^4). \tag{12}
\]

为复核，Bob 给 \(8\eta^2/(1+\eta/2)\)。取环境二维平面中 \(v_\pm=(\sqrt w,\pm\sqrt q)\)，另取两个长度 \(\sqrt{2q}\) 彼此正交且垂直于该平面的向量 \(z_0,z_1\)。在等距像中计算基 b 对应 \(|b\rangle v_{(-1)^b}+|1-b\rangle z_b\)。它确实给 Bob 的退极化作用。Eve 的两参考块分别含平面矩阵 \((3v_\pm v_\pm^\dagger+v_\mp v_\mp^\dagger)/8\)，垂直方向的本征值为 \(6q/8,2q/8\)，二者次序互换。非对角块是 \(v_+ z_1^\dagger+z_0 v_-^\dagger\)。因此
\[
 f_s^E=64q\left[\frac{w\,R_x+q\,L_x-4(1+x)wq}{L_xR_x-4(1+x)^2wq}
 +(x\mapsto-x)\right],
\]
其中 \(L_x=4w(1+x)+6q(1-x)\)，\(R_x=4q(1+x)+6q(1-x)\)。
在端点两侧的中点值都为 \(8/3\)，对 \(\epsilon\) 的导数依次为 \(28/3,-28/3\)，环境的 \(x^2\) 系数为 \(31/24\)。所有分母在小邻域内对整个 \(s\in[0,1]\) 一致离零。故两端 \(f_s^M\) 都一致有界。

## 2　一个带宽为 \(\Omega\) 的构造

先在 \([-1,1]\) 上取 \(\varphi(\xi)=\cos(\pi\xi/2)\)，外部取零，令 h 是它的酉逆 Fourier 变换。它是实偶整函数，满足
\[
 \int h^2=1,\quad \int y^2 h(y)^2dy=\int|\varphi'|^2=\pi^2/4,\qquad
 |h(z)|\le C e^{|\Im z|}.
\]
这里 \(\varphi\) 两端为零，弱导数没有端点原子。取 \(g_*(u)=e^{-u^2}h(\Omega u)\)，高斯因子只用于控制两侧远尾。令 \(\Omega=L_1/d\)，其中
\[
 L_1>\frac{\pi}{2}\sqrt{\frac{31}{1792}}.
\]
令 \(s(u)=e^u/(1+e^u)\)，则
\[
 \int_0^1 g_*(u)^2ds\sim\frac{1}{4\Omega},\qquad
 \frac{\int_0^1 g_*(u)^2 F_p(s)\,ds}{\int_0^1 g_*(u)^2\,ds}
 =d^2\left(\frac{56}{3}-\frac{31}{96}\frac{\pi^2}{4 L_1^2}+o(1)\right)>0 .\tag{13}
\]
第二式用 \(y=\Omega u\) 和支配收敛。由偶性及一致光滑性有 \(|F_p(s(u))|\le C(d^2+u^2)\) 全局成立，所以只须二阶矩可积，无需假设 h 有有限四阶矩。

### 从连续函数到有限个谱点

在割平面 \(\mathbb C\setminus(-\infty,0]\) 上取 \(G(z)=g_*(\log z)\)，对数取主支。由 Cauchy 公式沿负轴两侧闭合，得到
\[
 G(z)=\int_0^\infty\frac{c(a)}{a+z}\,da,\qquad
 c(a)=-\pi^{-1}\Im g_*(\ln a+\mathrm i\pi).
\]
任一固定 \(\Omega\) 下，内外圆弧均因 \(e^{-(\ln|z|)^2}\) 衰减而消失。条带上界给
\[
 |c(e^v)|\le C e^{\pi\Omega-v^2},\qquad
 g_*(u)=\int_{\mathbb R} c(e^v)\frac{dv}{1+e^{u-v}}.
\]
对所有实 u 一致地，可将上式换成有限和
\[
 g(u)=\sum_{k=1}^m\frac{c_k}{a_k+e^u},\quad
 \|g-g_*\|_\infty\le e^{-\Omega},\quad
 \sum |c_k|\le e^{\pi\Omega+O(\sqrt\Omega)},\quad
 |\ln a_k|=O(\sqrt\Omega),\quad m=O(\Omega^{3/2}).\tag{14}
\]
具体取 \(|v|\le T=4\sqrt\Omega\)，丢掉部分的误差至多 \(Ce^{\pi\Omega-T^2}\)。把区间分成长度不超过 1 的小段，将每段上 \(c(e^v)dv\) 的正负两部分视为有限正测度，各用至多 \(k_0+2\) 点的矩匹配，保留次数 \(0,\dots,k_0\)，其中 \(k_0=\lceil 10\Omega\rceil\)。这由紧区间矩曲线凸包和 Carathéodory 定理即得。函数 \((1+e^{u-v})^{-1}\) 在每段中心半径 1 的复圆内模至多 1，因 \(\cos(\Im v)>0\)。实段上 Taylor 截断误差至多 \(2^{-k_0}\)。总误差至多 \(2C e^{\pi\Omega}2^{-k_0}\) 加上丢尾，在大 \(\Omega\) 时小于所需界。把每个带符号的点质量乘 \(a_k=e^{v_k}\) 即为 \(c_k\)。(13) 对 g 保持原渐近式。

## 3　只付一次振幅平方的代价

令辅助寄存器的正交标号为 \(i,j,1,\ldots,m\)。\(e_{ab}\) 表示矩阵单位。记
\[
 T_0=e_{ii}+e_{jj}+\sum a_k e_{kk},\quad Z_0=\operatorname{Tr}T_0,\quad
 V=\sum c_k(e_{ik}+e_{ki}),\quad X=\sum(e_{jk}+e_{kj}).
\]
经典 U 等概率取正负，输入为
\[
 \rho_\pm=\frac1{Z_0}\left[T_0\otimes\omega+\theta V\otimes D
                      \ \pm\tau X\otimes\omega\right],\qquad
 \theta=e^{-\pi\Omega-\Omega^{3/4}},\quad \tau=e^{-\Omega^{3/4}} .
\]
参考 F 是辅助寄存器及 \(\omega\) 的参考 qubit。两项扰动在 \(T_0\otimes\omega\) 归一化后的算子范数之和 \(\gamma\le e^{-\Omega^{3/4}+O(\sqrt\Omega+\ln\Omega)}\)，由 (14)、\(\omega\ge I/8\) 和三角不等式可见。因此输入正定且迹一。相同的相对序界在两端输出也成立。

记 \(\chi_M=I(U:MF)\)。以下严格保留全部高阶项，避免绝对值余量大于信号。对未归一化输出 \(P_\pm=Z_0 M(\rho_\pm),P_0=(P_++P_-)/2\)，有
\[
 Z_0\chi_M=\int_0^\infty\big[\ln\det(P_0+yI)
 -\tfrac12\ln\det(P_++yI)-\tfrac12\ln\det(P_-+yI)\big]dy .
\]
逐个本征值积分，上端的发散项由维数、迹相同消去。两种符号由翻转 j 的相位联系，行列式相同。消去所有 k 块，设 \(A=W+yI,\ A_k=a_kW+yI\)，剩余的两个对角块和非对角块为
\[
 L=A-\theta^2\sum c_k^2 D_M A_k^{-1}D_M,\qquad
 R=A-\tau^2\sum W A_k^{-1} W,\qquad
 \mp\theta\tau C_y=\mp\theta\tau D_M\sum c_k A_k^{-1}W .
\]
对均值，第二对角块为 A，非对角块为零。故积分分成
\[
 \ln\det A-\ln\det R
 \quad+\quad
 -\ln\det(I-\theta^2\tau^2 R^{-1/2} C_y^\dagger L^{-1} C_y R^{-1/2}).
\]
第一项在积分后与 M 无关。确实按 W 的各本征值 \(w_b\) 换元 \(y=w_b t\)，各项都是同一个标量积分乘 \(w_b\)，而 \(\sum w_b=1\)。

第二项非负。对每个 y，用 A 和各 \(A_k\) 同时归一化原矩阵，非对角扰动的范数至多 \(\gamma\)。Schur 补因此给 \((1-\gamma^2)A\le L,R\le A\)，且 \(\theta\tau\|A^{-1/2} C_y A^{-1/2}\|\le\gamma^2\)。由迹的正性和 \(-\ln(1-z)=z(1+O(z))\)，第二项一致等于
\[
 \theta^2\tau^2(1+O(\gamma^2))\operatorname{Tr}A^{-1}C_y^\dagger A^{-1} C_y .
\]
关键是这个误差相对于含 g 的二次项。交叉矩阵完全保留相消后的 \(\sum c_k A_k^{-1}W\)，其第 b 个本征值为 \(g(\ln(y/w_b))\)。于是
\[
 \int_0^\infty\operatorname{Tr}A^{-1} C_y^\dagger A^{-1} C_y\,dy
 =\sum_{ab}\int_0^\infty\frac{|(D_M)_{ab}|^2 g(\ln(y/w_b))^2}{(w_a+y)(w_b+y)}\,dy
 =\int_0^1 g(u)^2 f_s^M ds .
\]
末式逐列用 \(t=y/w_b,\ s=t/(1+t)\)。因此
\[
 \chi_B-\chi_E=\frac{\theta^2\tau^2}{Z_0}
 \left[\int_0^1g(u)^2 F_p(s)\,ds+
 O(\gamma^2)\int_0^1g(u)^2(f_s^B+f_s^E)\,ds\right].
\]
由 (13)、(14)，方括号大于 \(c_{L_1}d^2/\Omega\)。归一化 \(\ln Z_0=o(\Omega)\)。两侧除 \(2\ln 2\) 再用 [对称侧信道变分式](https://arxiv.org/abs/quant-ph/0607039) 得
\[
 Q_{\rm ss}\ge \exp[-2\pi\Omega-o(\Omega)] .
\]
让 \(L_1\) 从上方趋于 \((\pi/2)\sqrt{31/1792}\) 即为 (11)。此处每个噪声点都只用有限维参考。

## 4　与上界差多少

以 \(b_-=\pi^2\sqrt{27/1568}\) 表示上界稿对衰减常数给出的下限，则
\[
 1.29511578995\ldots=b_-\le
 \liminf_{d\downarrow0}d\ln(1/Q_{\rm ss})
 \le\limsup_{d\downarrow0}d\ln(1/Q_{\rm ss})\le b_+=1.29811028132\ldots,
 \quad b_+^2/b_-^2=217/216 .
\]
没有由此断定极限存在。相对间距 \(0.231214\ldots\%\) 指指数常数，不是对容量函数值的相对误差。上界的试探观测量只用了环境四维矩阵空间的部分方向，下界固定了一个二比特信号。两处都可能改进。把整个辅助寄存器迹掉，\(\rho_+\) 与 \(\rho_-\) 的物理边缘相同，故该做法仍需辅助资源。

---

# 第 03 篇　无辅助正容量的纯码字判据

2026-12-13，研究稿。阈值问题与完整速率问题不同。本篇只在判定是否严格为正时给出充要条件。相对熵等使用 nat。

## 1　两个纯态就能判定有无量子通信

对有限维信道 \(B\)，取互补信道 E。任取两纯态 \(\psi,\phi\) 作为 n 次信道的输入，令
\[
 A_B=\operatorname{Tr}\sqrt{B^{\otimes n}(\psi)}\sqrt{B^{\otimes n}(\phi)},\qquad
 A_E=\operatorname{Tr}\sqrt{E^{\otimes n}(\psi)}\sqrt{E^{\otimes n}(\phi)} .
\]
这是量子亲和度，使用平方根的乘积取迹，与 Uhlmann 保真度不同。越小意味着越容易区分。

有如下双向判据
\[
 \boxed{Q(B)>0\iff \exists n\ge1,\;\psi,\phi\ \text{纯态},\quad A_E>A_B.}\tag{15}
\]
右边也可以要求两态正交。这个等价允许无界 n。其充分性还给出明确的有限块正相干信息见证。灵感来自二元量子假设检验、[Audenaert 等](https://arxiv.org/abs/quant-ph/0610027)和 [Nussbaum–Szkoła](https://arxiv.org/abs/quant-ph/0607216) 的 Chernoff 界，以及 [Mergen 项目关于 Wigner–Yanase 重复判据的报告](https://www.gokhanmergen.com/agentic-information-theory/papers/qubit-private-quantum-gap.html)。这里不主张一般等价的优先权。

**必要性。** 若有正容量，则能以等距编码、一般解码传送一个 qubit，纠缠保真度任意接近 1。可直接用 [量子编码定理](https://arxiv.org/abs/quant-ph/0304127) 的子空间传送版本。用编码后的逻辑 0、1 作两码字。解码后测 Z，错误概率趋零，故 \(A_B\to0\)。这也可直接用任意二元测量的经典重叠上界量子重叠，由插入测量算符及 Cauchy 即得。将解码等距化，输出与参考的 Bell 保真度趋一，纯化后整个态趋近 Bell 对与垃圾系统的乘积。因此环境对两码字的迹距离趋零，由 Powers–Størmer 不等式 \(1-A_E\le\|\rho_E-\sigma_E\|_1/2\) 得 \(A_E\to1\)。两个码字可取正交。

**充分性。** 任取一对满足 (15) 的码字，对每个整数 m，用等概的
\[
 (\psi\otimes\phi)^{\otimes m},\qquad(\phi\otimes\psi)^{\otimes m}
\]
作为二元信号 X。这里的张量积是对纯态密度矩阵的简记。设 Bob 与环境的最小平均判错率为 \(e_B,e_E\)。Bob 由 Powers–Størmer 得 \(e_B\le A_B^{2m}/2\)。下面证明存在只依赖原始环境态对的显式常数使
\[
 e_E\ge \frac{c_m}{4}A_E^{2m},\qquad
 c_m=\frac{9e^{-1/2}}{16(4\sqrt{m v}+2)} .\tag{16}
\]
对原始环境两态 \(P=\sum_i p_i|i\rangle\langle i|,\ Q=\sum_j q_j|j\rangle\langle j|\)，用概率
\(\sqrt{p_i q_j}|\langle i|j\rangle|^2/A_E\) 抽取正谱对，令 \(v=\operatorname{Var}(\ln p_i-\ln q_j)\)，有限。对任意等概两态与二元投影判决 \(\Pi,I-\Pi\)，由
\[
 |\langle i|j\rangle|^2\le2(|\langle i|\Pi|j\rangle|^2+|\langle i|(I-\Pi)|j\rangle|^2)
\]
可知最小误差至少为 \(\frac14\sum_{ij}\min(p_i,q_j)|\langle i|j\rangle|^2\)，因为 Helstrom 最优可取投影。对上述反向配对重复码，这个和恰为 \(A_E^{2m}\mathbb E e^{-|L-L'|/2}\)，其中 \(L,L'\) 是两个独立同分布的 m 项对数比之和。各有至少 \(3/4\) 的概率在均值两侧 \(2\sqrt{mv}\) 内。用不超过 \(4\sqrt{mv}+2\) 个单位区间覆盖并作不交分箱，两者落入同箱的概率由 Cauchy 至少为 \((3/4)^2/(4\sqrt{mv}+2)\)，即得 (16)。当 v 为零时直接用恒定比值。

由于每个条件输入纯，平均输入的相干信息为 \(H(X|E)-H(X|B)\)。测量加 Fano 给 \(H(X|B)\le h_{\rm nat}(e_B)\)，[条件最小熵猜测概率公式](https://arxiv.org/abs/0807.1338) 给 \(H(X|E)\ge-\ln(1-e_E)\ge e_E\)。后一个界也可直接用 Helstrom 对偶正矩阵 Y，它支配两项加权条件态且迹为 \(1-e_E\)。于是 \(\rho_{XE}\le I_X\otimes Y\)，由对数算子单调性和相对熵非负得到上述结论。综上
\[
 \boxed{Q(B)\ge
 \frac{c_m A_E^{2m}/4-h_{\rm nat}(A_B^{2m}/2)}{2mn\ln2}.}\tag{17}
\]
因 \(A_B<A_E\le1\)，对充分大 m 右边为正。在 \(A_B=0\) 时无需取大 m。交换两态再重复使对数比自动在零点居中，不需要单独假设原始两态有交换对称性。正性并不承诺单次两态的等概混合有正相干信息。

## 2　完全消去环境矩阵

令 \(|a\rangle,|b\rangle\) 为两纯码字，只算 Bob 的三块
\[
 P=B^{\otimes n}(|a\rangle\langle a|),\quad Q=B^{\otimes n}(|b\rangle\langle b|),\quad
 C=B^{\otimes n}(|a\rangle\langle b|).
\]
则
\[
 \boxed{\quad A_B=\operatorname{Tr}\sqrt P\sqrt Q,\qquad
 A_E=\|P^{-1/4} C Q^{-1/4}\|_2^2 .\quad}\tag{18}
\]
\(\|\cdot\|_2\) 为非归一化 Hilbert–Schmidt 范数，逆幂限于支撑。证明是把两等距像写成 Bob 为行、环境为列的矩阵 X,Y。此时 \(P=XX^\dagger,\ Q=YY^\dagger,\ C=XY^\dagger\)。环境两态共同转置后为 \(X^\dagger X,Y^\dagger Y\)，利用 \(\sqrt{X^\dagger X}=X^\dagger P^{-1/2}X\) 及迹循环性即得。对于本题 \(p>0\)，P,Q 自动满秩。

(15) 因此把完整零区间的判定归结为一个矩阵不等式。取
\[
 \Gamma(p)=\sup_{n,a,b}\frac{1}{n}\ln\frac{\|P^{-1/4}C Q^{-1/4}\|_2^2}
 {\operatorname{Tr}\sqrt P\sqrt Q},
 \qquad 0<p\le1/4
\]
允许两码字相同，零分子记作 \(-\infty\)。则
\[
 \Gamma(p)\ge0,\quad Q(N_p)=0\iff\Gamma(p)=0,\qquad
 \Gamma(1/4-\epsilon)\le e^{-b/\sqrt\epsilon}\quad(0<b<b_-)
 \tag{19}
\]
最后一式对充分小 \(\epsilon\) 成立，由上界稿 (2) 取对数。当两项都在 (0,1) 内，还可同时用另一半界
\[
 \ln\frac{A_E/(1-A_E)}{A_B/(1-A_B)}
 \le n\ln\frac{1+e^{-b/\sqrt\epsilon}}{1-e^{-b/\sqrt\epsilon}} .
\]
所以用任意有限块寻找真实正容量见证时，严格检验方向应为 \(A_E>A_B\)，需要控制相对精度。这个目标函数没有给出真实速率的等式。式 (17) 是可达界。

把上确界限于给定 n 得到的 \(\Gamma_n\) 随 p 非增。Bob 的退极化可由后处理实现，原环境可由复合环境取边缘实现，重叠随信道非减。这最后一条也可由 (3) 的变分式和对偶 Schwarz 证明。因此每一对码字都给出一个单调的阈值测试。

## 3　三类可计算的检查

**任意逐位纯乘积码字。** 两个单比特纯态夹角参数取 \(z=|\langle a|b\rangle|^2\)。置 \(a_0=1-2q,\ b_0=2q\)，则
\[
 A_B=z+(1-z)\sqrt{1-\eta^2},\quad
 A_E=z+(1-z)\frac{\eta^2}{a_0}
 -b_0(1-\sqrt{b_0/a_0})^2z(1-z).
\]
Bob 的平方根用两个本征投影直接展开。环境在方向 \(\boldsymbol n\) 的本征值为 \(a_0,b_0\)，第一向量为 \((\sqrt w|0\rangle+\sqrt q|\boldsymbol n\rangle)/\sqrt{a_0}\)，另一向量是垂直于 \(\boldsymbol n\) 的单位圆偏振。两个第一向量的重叠平方为 \((1-b_0(1-z)/a_0)^2\)，两个圆偏振向量的重叠平方为 \(z^2\)，交叉平方各为 \(b_0 z(1-z)/a_0\)。取加权和即得。故对任意条纯乘积码字对，利用重叠乘法性，能有 \(A_E>A_B\) 的噪声范围恰为
\[
 p<p_{\rm pair}=0.1819182569824\ldots,\qquad
 \eta^2/(1-2p_{\rm pair}/3)=\sqrt{1-\eta^2}.
\]
右边的 \(\eta\) 在该根处取值。根以下取正交对即够。这个数字小于 \(p_\times\)，说明逐位乘积的二元检验在 hashing 消失之前就已失效。它没有排除其他输入，甚至没有排除有限长度上直接在两个乘积字的混合上算相干信息。

**同一极大稳定子基中的两个码字。** 令 \(\mathcal L\subset\mathbb F_2^{2n}\) 为极大各向同性空间，第二码字由第一码字作 \(P_v\) 平移。设错误概率为 \(w_e\)，在各陪集 \(s\in\mathbb F_2^{2n}/\mathcal L\) 定义
\[
 W_s=\sum_{e\in s}w_e,\qquad
 Z_s=\sum_{e\in s}w_e(-1)^{[v,e]} .
\]
Bob 在此基对角，环境在各陪集为正交的秩一块，第二码字只令环境块内相位乘上辛字符。因此
\[
 A_B=\sum_s\sqrt{W_s W_{s+v}},\qquad A_E=\sum_s Z_s^2/W_s .
\]
这给出一个仅含经典概率的检验。若要证明任意稳定子编码不能通信，至少应控制所有这些二元比较。

**任意置换不变纯码字。** 对称性令 P,Q,C 同时按 Schur–Weyl 分块。每个总自旋 j 的块写作 \(P_j,Q_j,C_j\) 乘重数空间恒等，重数为 \(m_j=\binom n{n/2-j}-\binom n{n/2-j-1}\)，负指标二项式为零。两式 (18) 在各自的块上算完乘 \(m_j\) 求和。下文给出无需构造 \(2^n\) 维矩阵的精确系数提取公式。

令 \(K(x,y)=B\big((|0\rangle+x|1\rangle)(\langle0|+y\langle1|)\big)\)，把 x,y 视为独立形式变量。Dicke 基 \(|D_r^n\rangle\) 归一化。则
\[
 [B^{\otimes n}(|D_r^n\rangle\langle D_s^n|)]_j=
 \frac{[x^r y^s](\det K)^{n/2-j}\operatorname{Sym}^{2j}(K)}
 {\sqrt{\binom nr\binom ns}} .
\]
证明是对 \(K^{\otimes n}\) 两种形式展开后比较系数。右边为 \(GL(2)\) 的两行表示，先对可逆 K 成立，再由多项式性延拓。另有 \(\det K=(1-\eta^2)(1+xy)^2/4\)。因此寻找二元正性证书可以完全在多项式规模的实或复矩阵中做。数值上负幂需额外控制小本征值，不能只删除小谱块就宣布精确正性。

## 4　一个真正的一般限制

设两码字有共同的块分割且在各块间都是纯乘积。若 \(b_-=\pi^2\sqrt{27/1568}\)，则每个固定
\(c<b_-/\ln(7/3)\) 下，对于充分小 \(\epsilon\)，只要每块大小至多 \(c/\sqrt\epsilon\)，此类码字在任意总长度都无法给正的亲和度优势。理由是上界稿 (9) 的证明可以直接用 \(A_\alpha\) 的权重及 \(1-A_{\alpha,B}\) 的尺度。相应标量距离平方积分为 \(1-A_{\alpha,B}\)，去掉一位的距离为 \(A_{\alpha,-i}-A_{\alpha,B}\)。完全重复 (10) 的条件期望估计，得到每块 \(A_E\le A_B\)，再乘起来即可。这里共同分割是实质条件。

---

# 第 04 篇　三个 Pauli 分量的作用与平面限制

本篇给出右端一个受限模型的严格零私密信息区间，用于定位一般证明需要的量子自由度。采用上界稿第 2 节的 \(w,q,r,\eta\) 及环境矩阵记号。

## 1　共同平面的含义

在每个位置任选一个单比特正交 Pauli 标架。称一族 n 位输入具有共同的局域平面，如果对每个位置 i 能选一条轴 \(Y_i\)，使该族每个态都满足
\[
 \operatorname{Tr}_i[(Y_i\otimes I)\rho]=0
\]
作为其余全部量子比特上的矩阵恒等式。可以用局部酉把遗漏轴都转成 Y。这要求连同相关项一起消失，只看单体 Bloch 向量远远不够。在适当的基下也就是各位部分转置分别保持态不变。全部计算基概率分布、每位使用同一个大圆上任意多个纯字母并进行任意相关随机化都被包括。允许不同位置用不同平面。

置
\[
 \mu=2q+\frac{4wq}{w+q},\qquad
 p_{\rm pl}=0.243651847075015\ldots
\]
为 \(\eta^2=\mu\) 在 \([0,1/4]\) 的根，即 \(32p^3-144p^2+144p-27=0\) 的根。在这个区间内 \(\eta^2\) 严格递减，\(\mu\) 严格递增。

**定理。** 对 \(p_{\rm pl}\le p\le1/4\)，任意具有共同局域平面的态对都有
\[
 D(B^{\otimes n}\rho\Vert B^{\otimes n}\sigma)
 \le D(E^{\otimes n}\rho\Vert E^{\otimes n}\sigma).
\]
同样成立的还有 \(A_{\alpha,B}\ge A_{\alpha,E}\)，\(0<\alpha<1\)。可以有任意维量子记忆，只要遗漏分量的矩阵恒等式涵盖它。故此类输入的每个系综的私密信息非正。特别地，对任意逐位乘积基对角的单个输入，取其纯乘积谱分解，得到 \(I_c\le0\)。推广到任何有共同平面纯乘积系综分解的混合态也成立。一般仅知一个混合态在平面内时，它的任意纯态分解未必保留这个约束，不据此推出更强结论。

## 2　证明

只需在根处证明。更大的 p 可用 Bob 端串联退极化和环境端丢弃附加输出处理。在根处取
\[
 a=\frac{\eta}{\mu}\frac{2r}{w+q},\qquad b=\frac{\eta}{\mu},\qquad
 c=\frac{\eta}{ra+qb}.
\]
对 X、Z 的 Bob 观测量用上一份上界稿的 \(T_i(a,a,b)\) 提升至环境，对 Y 用 \(T_Y(0,0,c)\)。恒等升为恒等。三者自伴。在 X、Z 上一次矩为 \(2ra+2qb=\eta\)，平方的期望算子为 \(((w+q)a^2+2qb^2)I=I\)。在 Y 上一次矩可以任意，因为这一分量在输入上为零。平方为 \(2qc^2 I\le I\)。最后一步也可核实为 \(2q( (w+q)\mu/(2r^2+q(w+q)))^2<1\)，在根的窄有理区间直接代入即可。

不同方向的乘积经过 \(E^\dagger\) 都是第三个方向乘纯虚数。X、Z 彼此的乘积对应 Y，故其迹贡献为零。X 或 Z 与 Y 的乘积，除排列符号外系数为 \(\mathrm i(ra+qb)c=\mathrm i\eta\)，正好匹配 Bob。这个比较允许在各方向上乘任意参考矩阵，对两个左右乘权同时成立。于是 Bob 的任意试探矩阵在 Eve 端有一次项相等、二次成本不增的提升。上界稿 (3) 中的 \(f_B\le f_E\) 对全部 t 成立，积分得结论。局域平面条件对其他位置的任意信道保持，故可逐位替换。奇异态用混入同一全混态后取极限。

**此处的根有什么最优性。** 只在“对所有 t、允许任意量子记忆的逐点比较”这个层面它是精确的。考察单比特 \((I+uZ)/2\) 在 \(u=0\) 的扰动，取 \(t=1\) 的对称二次响应。Bob 的 SLD Fisher 信息为 \(\eta^2\)，环境为 \(\mu\)。由环境的对角谱 \(w,q,q,q\)，非零导数矩阵元分别具有大小 \(\sqrt{wq}\) 与 q，直接代入 \(2\sum_{ab}|D_{ab}|^2/(\lambda_a+\lambda_b)\) 即得。若 \(\eta^2>\mu\)，这个逐点比较已经失败。一般不应把它解释成某个受限私密容量的最优阈值。

## 3　和一般物理问题的距离

在上界稿的三分量计算中，两个有用方向和第三方向的交叉项可以用独立的第三个观测量调节。如果三条轴的一次矩都必须匹配，以上选择就失效。辅助下界正是用到三个方向，平均态中的 Z 相关和扰动 D 的 X、Y 两个分量一起出现。另一方面，平面定理并不保证任意辅助信号能由真实编码实现。对于有纠缠的纯码字，只要某物理位的 Schmidt 秩为 2，它的三个 Pauli 系数在余下系统上都是非零且线性独立的。因此平面限制不能替代一般证明。

更一般地，若一个系综只有 k 个位置没有共同平面，则对足够小的 \(\epsilon\)，任意固定 \(b<b_-\) 下，其私密信息（nat）至多为 \(k e^{-b/\sqrt\epsilon}\)。有平面的位置用上面的任意记忆比较，其他位置用上界稿 (1) 的单步互信息版本，直接相加。若是纯态系综，私密信息恰为平均态相干信息。这个量对平面以外位置计费，允许直接上界不是乘积码的混合编码。

相关背景见 [Zhu–Wang](https://arxiv.org/abs/2607.24693) 的观测量重建和 [Hirche](https://arxiv.org/abs/2610.03706) 的估计序。上面的平面计算直接使用矩阵二次型，无需假设一般 less-noisy 序可以张量化。

---

# 第 09 篇　文献核查、证据分级及仍待解决的命题

检索截至 2026-12-13。本文和包内所有数值均以三个非恒等错误概率总和 p 表示。不同资料中的 p 可能是单种错误的概率，或以概率 p 替换成全混态，此时应分别乘 3 或 \(3/4\) 转回本文约定。未进行完整优先权审查。

## 1　已发表论文、预印本和公开日志

| 资料 | 对本轮问题的用途与边界 |
|---|---|
| [Bennett 等，Mixed State Entanglement and Quantum Error Correction](https://arxiv.org/abs/quant-ph/9604024)，[Devetak](https://arxiv.org/abs/quant-ph/0304127)，[Devetak–Winter](https://arxiv.org/abs/quant-ph/0306078) | 单向蒸馏与纠错的关系、相干信息正则化公式及 hashing 基线。退极化信道可由其 Bell 资源传态模拟。 |
| [Leditzky、Leung、Smith，Quantum and private capacities of low-noise channels](https://arxiv.org/abs/1705.04335) | 低噪声近似性结果。上一轮的 \(p_L\) 精确等号是项目自身的推导，不能归给该文。 |
| [Smith、Smolin、Winter](https://arxiv.org/abs/quant-ph/0607039) | 引理 1 式 (26) 和定理 2 给对称侧信道辅助容量的变分式。这里的辅助端点结论明确以该模型为对象。 |
| [Montanari，Tight bounds for LDPC and LDGM codes under MAP decoding](https://arxiv.org/abs/cs/0407060) | 式 (6.2)、定理 2 第 3 项是环空间下界的工具之一。第 05 和 08 篇对所需特例各给一种证明。没有使用 Bethe 熵对所有参数精确的假设。 |
| [Area Theorems for Quantum Error Correction](https://arxiv.org/abs/2610.22710) | 近期以陪集熵和 EXIT 面积研究稳定子纠错。启发了逐位揭示的面积积分。第 07 篇的揭示概率是人为引入的独立参数。 |
| [Cycle Codes and Decoded Quantum Interferometry](https://arxiv.org/abs/2609.40036) | 环空间码在另一量子算法中的用途及解码问题。这里需要对每位联合熵控制常数倍渐近，不能直接用短环计数替代。 |
| [Ding、Wu、Xu、Yang，The planted matching problem](https://arxiv.org/abs/2103.09383) | 另一种图推断问题中 Bhattacharyya 阈值和逆平方根指数的先例。两边的数据模型和损失函数不同。 |
| [Pelissetto–Vicari](https://arxiv.org/abs/1212.2322) | 标准 BKT 的重整化流、关联长度及其修正。这里没有推导 XY 模型的微观自由度、涡旋解缚或刚度跃变。 |
| [Zhu–Wang](https://arxiv.org/abs/2607.24693)，[Hirche](https://arxiv.org/abs/2610.03706) | 观测量方差、估计序和辅助量子参考的关系。第 01 和 04 篇给出本题的具体矩阵计算。 |
| [A strong converse for stabilizer codes over Pauli channels](https://arxiv.org/abs/2607.23450) | 稳定子编码的强逆与给定输入的相干信息相关，未给出无限制最优输入。 |
| [Audenaert 等](https://arxiv.org/abs/quant-ph/0610027)，[Nussbaum–Szkoła](https://arxiv.org/abs/quant-ph/0607216)，[König、Renner、Schaffner](https://arxiv.org/abs/0807.1338) | 二元量子判别与条件最小熵。第 03 篇选择反向配对重复，避免假定原始两态具有交换对称性。 |
| [Agentic Information Theory 项目日志](https://www.gokhanmergen.com/agentic-information-theory/problems/quantum-capacity-depolarizing.html)，[同项目的私密容量稿](https://www.gokhanmergen.com/agentic-information-theory/papers/qubit-private-quantum-gap.html) | 12 月 12 日的未审稿尝试提供了中点测试和扩大参考的思路。另有 Wigner–Yanase 重复判据与混合编码的私密性研究。后者不能直接作为 Q 的下界。 |

## 2　真实正容量的右边界

* [Krohn-Grimberghe，arXiv:2608.15870](https://arxiv.org/abs/2608.15870) 给出 n 为 45 的机器可核算证书。单种错误概率 0.064956 换成总概率为 0.194868。这个量是正容量点。
* [Ahmed 等，arXiv:2609.39747](https://arxiv.org/abs/2609.39747) 的对称子空间极限把问题接到单模热衰减信道，报告约 0.2029 的阈值下界。它的固定激发极限并不负责给出所有物理输入上的逆定理。
* [Henry，Zenodo 24990550](https://zenodo.org/records/24990550) 在 12 月 9 日的独立预印本条目报告 mod-3 Fock 数态构造在 \(p=0.2072\) 有正的极限信道相干信息，量级约 \(10^{-96}\)，另报 \(n=90,p=0.19675\) 的有限块见证。本轮读取到条目说明，未独立运行其高精度源码。不能将单个玻色模式的 \(10^{-96}\) 换算成每个物理比特的速率。
* [Lin，arXiv:2612.04887](https://arxiv.org/abs/2612.04887) 对加性高斯噪声给出压缩猫态的 \(\sigma=0.6304\) 证书。那个 \(\sigma\) 不是本题总 Pauli 错误率。第 03 篇的双态判据提供一个额外的检验方向，并未由此突破上述可达点。

初步检查普通高斯位移态时，不能从单个试探族的判别阈值推断一般量子容量。同样，上一轮已指出固定激发热衰减极限在 \(p\ge (3/4)(1-1/\sqrt2)\approx0.2196699\) 时反可降解。证明见 previous.zip 内 05_Literature_CN.md。即使这个映射的优化完全解决，要继续逼近 \(1/4\) 也需要不同的物理输入极限或控制非一致截断。

## 3　哪些命题仍可证伪

**左端。** 任意输入的核心全域判据在 \(p_\times\) 是
\[
 D(E^{\otimes n}\rho\Vert W^{\otimes n})
 \le D(B^{\otimes n}\rho\Vert I/2^n),\qquad
 W=\operatorname{diag}(1-p,q,q,q).
\]
证明它就得到整个初始段。若仅在某个 \(1<\alpha<2\) 的夹心 Rényi 版本得到严格违反，前期成果里的混合尖峰构造也足以产生真实反例。第 05 至 08 篇给出真码的一种临界机制，其上界用了局部趋于树及均匀先验下的奇偶结构。不能把一般非稳定子态当作图的概率分布。

针对至今缺少的逆向界，最值得找的是一种不要求树结构的替代。以任意 Z 型线性子空间为起点，给 Bob 端割空间观测、环境端陪集观测分别增加一个随机已知位，研究两个面积积分之差。对具有环的图，删去观测确实能上界根熵，但删除过多会丢掉后验的独立分支，故仍要证明有用的联合估计。对于量子编码，替代经典后验可靠度的对象至少要保留式 (18) 的非对角矩阵 C。

**右端。** 定义 \(\Gamma(p)\) 如第 03 篇。只要在某个 \(p_0<1/4\) 对全部纯码字证明 \(\Gamma(p_0)=0\)，就推翻正容量一直延续至反可降解点的猜想。相反，给出一列 \(p_j\uparrow1/4\) 和各自的严格二元见证，就能证明每个 \(p<1/4\) 容量为正。要进一步证实右端指数，还需控制见证的块长、亲和度和差距。单独的严格符号没有这个定量含义。

**中间区间。** 即使阈值与两个临界标度都精确，也可以在中间的一段开区间改变候选曲线而不影响这些数据。没有额外的全域变分最优性，就无法从这些端点信息唯一反推出 \(Q(p)\)。目前不能把 \(\Delta_{\rm graph}\) 直接代入整段容量公式，也不能把 \(Q_{\rm ss}\) 的下界用作无辅助可达率。

## 4　复核时优先检查的五步

1. 第 08 篇替换空位时，先比较一元观测的连续删减，再对随机空位数平移。若略去这一步，联合互信息不等于各项之和。
2. 第 07 篇对根位使用两条独立树分支，在积分中根位不能自行被揭示。面积积分的尺度 \(T^{-3}\) 抵消了单根上界的 \(T^3\)。
3. 第 07 篇试探消息选择候选时只允许利用绝对值，条件符号按 BMS 保留。否则 (43) 的损失估计没有依据。
4. 第 01 篇的反自伴 Fourier 乘子和 Z 的对易子符号，及 \(V'\) 对乘子作用后依然为小量的步骤，控制了上界常数。第 02 篇先形成带符号矩阵和再作相对误差估计，不能先对每个谱点取绝对值。
5. 第 03 篇需要同一真实信道上的两个纯码字。第 02 篇中的自由辅助态不满足这一条件。两处极限都应维持各自量词。


## 5　有限检查及其不能取代的论证

本轮复算包含 2,137 个小图插口配对、11 个噪声点的整数下界、48 组非对易矩阵提升、15 组局部响应、30 组分块行列式、4 次核积分换元与 162 对纯码字。对有理常数的核对使用分数或整数。随机矩阵和核积分只用于浮点诊断，不能代替不等式的任意维数证明。复核中修正了亲和度相对误差的移线步骤。原先尝试减恒等算子会给出不可积尾项，最终的第 01 篇第 4 节用参考态的最优解消去这一项，再用正算子幂的单调性控制未移线的距离。这一修正针对亲和度的相对界。互信息的绝对上界使用条件互信息自身的维数界。
