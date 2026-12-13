# 本轮结论与阅读路线

**最终 tight \(\sup m/n\) 仍未闭合；本轮得到的是一条严格、可检验、能够接回真正近最优输入的机制链。没有声称刷新文献最强容量界。** 核心推进不在更多编码枚举，而在三个相互约束的对象：真实噪声的条件熵产生、互补输出的可操作分解、以及原目标近最优输入必须具有的信息响应窗口。

四路先独立提出机制、再做真实干预和交叉审查。A/B 独立预言 singlet 环境碎片的一点／两点／三点区别；B 的一般量子记忆响应式与 D 的全输入熵坐标面积界相接；C 用保留全参考的实际输入检验粗变量是否足够；主控最后才将成立的关系接回原最大类。各分支一致意见本身不作为证明，关键结论均有下面的显式推导或精确复现证书。

## 先固定符号

所有熵与相对熵单位为 bit。\(p\) 是**总非恒等 Pauli 概率**，原目标取任意声明的紧区间 \(I\Subset(0,1/4)\)，不是只考察 \(1/5\)。用于理解的实际噪声干预可延伸至完全替换端点 \(p=3/4\)，但不改变原目标。

| 符号 | 含义 |
|---|---|
| \(\mathcal N_p\) | \((1-p)\mathrm{id}+(p/3)\sum_a\mathrm{Ad}_{\sigma_a}\) |
| \(A_n,V_n,K_{n,p}\) | 完整 singlet 重数空间 \(M_{n,0}\)、物理嵌入及实际信道 |
| \(R,B,E\) | 完整输入纯化、Bob 输出、真实完整环境 |
| \(\ell_p,I_p,t_p\) | \(I(R:E_p)\)、coherent information、\(2I_p-S=I_p-\ell_p\) |
| \(a_n,b_n,\mathcal G_n\) | 单块最优、\(A_n\otimes A_n\) 联合最优、\(b_n-2a_n\) |
| \(s\) | 真实噪声时间 \(-\ln(1-4p/3)\) |
| \(\kappa_j,q_j\) | 第 \(j\) 点条件熵产生、\(I(R:B_j\mid B_{\bar j})\) |
| \(f(p),C_p\) | 互补环境中可提取的对偶退极化参数、舍弃另一半的条件信息 |
| \(D_E,D_B\) | 环境／Bob 相对于同一完整物理最大混合参考的相对熵 |

附录各分支有局部符号定义，例如 C 中 \(r\) 表示逻辑 Bloch 长度、A 中 \(r=4p/3\) 表示替换概率；这些符号不跨节混用。主控统一接口位于 W1--W21。

## 1. 已证明的关键定量桥梁

固定任意物理输入及完整纯化，令 \(\omega(s)=(\mathrm{id}_R\otimes\mathcal N_{p(s)}^{\otimes n})(\psi)\)。用 \(T_j(X)=I_j/2\otimes\operatorname{Tr}_jX\) 定义
\[
J_j(X)=D(X\Vert T_jX)+D(T_jX\Vert X),\quad
\kappa_j=J_j(\omega_{RB})-J_j(\omega_B).
\]
则对所有 \(n\)、所有参考维数、所有输入，\(0<p<3/4\)，
\[
\boxed{
\left(1+\frac1{4(1-p)}\right)q_j
\le\kappa_j\le
\left(1+\frac3{4p}\right)q_j,
\qquad q_j=I(R:B_j\mid B_{\bar j}).}
\tag{O1}
\]
并有精确增量与面积
\[
\ell_{p_1}-\ell_{p_0}
=\int_{s(p_0)}^{s(p_1)}\sum_j\kappa_j(s)\,ds,
\qquad\int_0^\infty\sum_j\kappa_j(s)\,ds=2S(\tau).
\tag{O2}
\]
这不是将两个无关的熵收缩界相减：证明直接控制 signed 数据处理缺陷。关键来自真实 Pauli 权重的完全正序夹逼
\[
\frac{4p}{3}T_j\preceq_{\rm CP}\mathcal N_{p,j}
\preceq_{\rm CP}4(1-p)T_j,
\]
以及 Frenkel 的矩阵铅笔积分表示。对同一个非负负谱损失积分，交换两个态只改变一个可显式控制的标量权重。完整证明在 B1--B30；D 独立核查共享支撑与全部常数。

其研究含义是：**可以不重建指数大的条件态，而证明对任意量子条件系统都一致的物理不等式。** 但 O1 没有确定 \(\sum_jq_j\) 的全局曲线；这是严格的局部桥梁，不是最终 converse。

## 2. 真正近最优输入比原先知道的更受约束

本项目沿用 \(a_n(p)/n\to Q(\mathcal N_p)\) 的历史操作归约。本轮未重新证明该归约；另使用已知 coding theorem 的有限块推论 \(I_p(\tau)\le nQ\)。若 \(t_p(\tau_n)\ge a_n-\epsilon_n\)、\(\epsilon_n=o(n)\)，则
\[
0\le\ell_p(\tau_n)=I_p-t_p
\le nQ-a_n+\epsilon_n=o(n).
\]
所以
\[
\boxed{I(R:E_p)_{\tau_n}=o(n),\qquad S(\tau_n)=nQ(\mathcal N_p)+o(n).}
\tag{O3}
\]
它把此前的必要熵亏损区间收紧为 \((n-S)/n\to1-Q\)，对原两块近最优类也成立。没有假设平坦码或对编码作分类。

在 Bell 环境 \(E=E_1E_2\) 中，有真实线性映射恒等式
\[
\operatorname{Tr}_{E_2}\mathcal N_p^c=\mathcal N_{f(p)},\qquad
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.
\]
因而
\[
\ell_p=I(R:B_{f(p)})+C_p,\quad C_p=I(R:E_2^n\mid E_1^n)\ge0.
\tag{O4}
\]
结合 O3，真正近最优类上 \(C_p=o(n)\)、\(I(R:B_{f(p)})=o(n)\)。它们的信息响应面积满足
\[
\boxed{
\frac1n\int_{s(p)}^{s(f(p))}\sum_j\kappa_j(s)\,ds\to2Q,\qquad
\frac1n\left[\int_0^{s(p)}+\int_{s(f(p))}^{\infty}\right]\sum_j\kappa_j(s)\,ds\to0.}
\tag{O5}
\]
这是一条直接由原目标导出的物理预测：为 \(p\) 近最优的输入，其主要参考信息流必须位于指定的真实噪声窗口。**一般输入上广延的 discarded-half 反例不能再被当作这个近最优类的障碍。** 该筛选是本轮最重要的主线修正之一。

必须保留局限：误差 \(nQ-a_n\) 尚无有效模量，\(o(n)\) 互信息也不等于全态 trace-distance 趋零。O3--O5 不提供已知块长阈值，更不能直接充当 fusion 尾。

## 3. 一个不需编码分类的全输入 converse，以及它的剩余 slack

同一物理最大混合参考下，实际增噪保证 \(D_E\) 增加、\(D_B\) 减少，故
\[
0\le\ell_q-\ell_p\le n[h_4(q)-h_4(p)]\quad(p\le q).
\tag{O6}
\]
对 \(q=f(p)\)、\(p\le1/4\)，令
\(\Delta_E=D_E(q)-D_E(p)\ge0\)、
\(\Delta_B=D_B(p)-D_B(q)\ge0\)。精确公式为
\[
\boxed{2I_p=n[h_4(f(p))-h_4(p)]-\Delta_E-\Delta_B-C_p.}
\tag{O7}
\]
因此对任意编码、任意跨块输入，
\[
Q(\mathcal N_p)\le\frac{h_4(f(p))-h_4(p)}2.
\tag{O8}
\]
最新 area 文献给出了同一函数的 stabilizer 版本，并明确它不竞争最强已知上界；本轮不声称新纪录。这里的价值是全输入证明与可操作的非负 slack，而不是函数外观。

O3 进一步说明，在真正近最优类上 \(C_p/n\to0\)，所以剩余广延 slack 位于 \(\Delta_E+\Delta_B\)。同时
\[
\frac{D_E(p)-D_B(p)}n\to Q-[1-h_4(p)].
\tag{O9}
\]
环境相对于全物理最大混合态辨认出准备／码空间结构，与环境泄漏码内参考，是两种不同的量。前者可以增加，后者仍可为零 rate。这解释了为什么“环境相干更多”本身不是坏编码判据。

## 4. 真实干预排除了哪些过强解释

**量子记忆有精确起点。** 任意 singlet 输入的单环境碎片与参考完全独立；两个碎片对参考总可分，但可有经典交换扇区信息；三个碎片已能携带非交换重数量子信息。完整平坦 \(\Omega_n\) 有全块长证书
\[
\mathfrak N(R:E_{123})\ge(4p/3)^3\frac{n+2}{4(n-1)}.
\]
全正 Pauli 权重的互补仅差可逆环境合同，所以 PPT／可分类型看不到噪声强度；恢复任意完整 \(k\)-qubit 物理输入的最大 herald 成功率为 \((4p/3)^k\)。这种定性结构不能单独控制泄漏大小。

**完整二阶响应曲线仍不足够。** 存在同谱的合法 \(A_4\) 混态 \(\tau_x,\tau_z\)，其输入普通 Pauli 二阶 enumerator、所有输出 spin 概率、整条 Bob 和真实环境 purity 曲线完全相同；但在 \(p=1/16\) 时精确证书给
\[
0.000717782879<t_p(\tau_x)-t_p(\tau_z)<0.000717782880,
\]
且两得分均大于 \(0.3\)。该差在显式参数区间持续为正。合法产品 singlet 嵌入将差线性放大，同时保留这些相同数据，故它们不能普适地以 \(o(n)\) 误差重建目标。两个族可认证为渐近次优，故该反例不否定只覆盖真正近最优类的特殊二阶不等式，也不排除保守上界。

**不能要求所有编码都快速丢失信息。** B 给出真实全参考 singlet 族，其 \(I(R:B)\to1\)，而全部 \(\sum_jq_j\to0\)。更强地，O3 的正 rate 输入在工作噪声之前有一段次线性总响应区间，排除了该区间上普适 \(\sum_j\kappa_j\ge c I_c\) 的猜想。均匀辅助维数控制可行，统一快速混合则过强。

**CV 与小记忆的边界。** 若一个态模拟／信道因式分解只保留任意大的经典旗标和 \(q\) quantum qubits，则 \(t\le q\)；近似版本付出显式条件熵连续性成本。固定模式数、仅多项式能量的 bosonic 系统也只能承载 \(O(\log n)\) 的得分。A 另给实际 singlet family 的固定误差量子记忆下界，允许经典历史无限大。它们限制普适全态模拟，不限制 O1 那样对任意大辅助系统成立的不等式。9.30 的固定 cutoff Gaussian 极限仍适合阈值见证及特定输入分析，不能自动覆盖所有正线性 rate 近最优类。

## 5. 对最终 tight 目标的准确影响

| 层次 | 本轮状态 | 对最终证明意味着什么 |
|---|---|---|
| 真实噪声局部响应与任意量子记忆 | 已证明 O1--O2 | 得到可累计的物理桥梁，免去小态模拟要求 |
| 原近最优输入的必要结构 | 已证明，依赖继承操作极限 | 熵率确定、工作点零泄漏率、响应窗口明确 |
| 全输入 folded converse | 已证明 O7--O8 | 有严格通用上界与 slack；没有最佳界纪录 |
| 二阶闭合与全态记忆简化 | 有精确、有作用域的反例／下界 | 排除过强主张，不能越界否定近最优路线 |
| 窗口内多体响应的 tight 可实现性 | OPEN | 需要实际加权 singlet 结构的新约束 |
| 有效多尺度尾与匹配可达率 | OPEN | 最终 tight \(\sup m/n\) 尚未闭合 |

下一轮应集中研究 O5 的**窗口内哪些曲线能由真实 \(K_n\) 的近最优输入实现，以及局部重优化怎样改变它们**。不能仅再定义一个缺陷后要求它小；应选能对干预作预测的结构，再用 O1 的统一不等式将预测转成有效界。A/B 的算子结构与响应机制、C 的可放大干预、D 的全参考审查可继续围绕同一个可证伪命题合作。

## 证明与复现索引

先读主控 W1--W21，掌握原目标接口与非有效处；再读 B1--B30 的 focused 定理。A0--A10 给实际环境结构与记忆成本；C1--C55 给区分干预、普通 enumerator 和精确证书；D1--D14 记录独立证明和量词审查。主控 R1--R15 给 EB 边缘、严格损失和 CV 承载规模。所有源文件、证书及独立审查均随证明包保留。

标准库整数／有理数验证与 NumPy 浮点诊断分开记录。前者核有限矩阵、根区间与熵区间，不冒充全 \(n,p\) 定理；后者仅作反事实预测的数值检查。全部全量词定理由文中解析证明承担。


\clearpage

# 主控：真正近最优输入的信息响应窗口

本章将本轮机制接回原目标。这里最重要的是一个必要结构定理；它依赖明确继承的操作极限，不提供尚缺的有效收敛速度。A、B、D 已分别独立核对其基础逻辑。所有 logarithm 为 base2。

## W1. 模型与三种不同的极限

\[
\mathcal N_p=(1-p)\operatorname{id}+(p/3)\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\quad
A_n=M_{n,0},\quad K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\]
偶数 \(n\)，完整 singlet multiplicity \(d_n=\mathrm{Cat}_{n/2}\)。\(R\) 是输入完整纯化，\(E\) 是真实完整互补。定义
\[
\ell_p(\tau)=I(R:E_p),\quad I_p(\tau)=I_c(\tau,K_{n,p}),\quad
t_p(\tau)=2I_p(\tau)-S(\tau)=I_p(\tau)-\ell_p(\tau).
\tag{W1}
\]
\[
a_n(p)=\max_{\tau\in\mathcal S(A_n)}t_p(\tau),\quad
b_n(p)=\max_{\tau\in\mathcal S(A_n\otimes A_n)}t_{K_{n,p}^{\otimes2}}(\tau),
\quad\mathcal G_n=b_n-2a_n.
\tag{W2}
\]
继承而未在本轮重新证明的历史前提是
\[
R(p)=\sup m/n=Q(\mathcal N_p)=\lim_{n\to\infty}a_n(p)/n.
\tag{W3}
\]
标准 quantum coding theorem 的正则化公式为
\[
Q(\mathcal N_p)=\sup_{L\ge1}\frac1L\max_{\rho\text{ on }(\mathbb C^2)^{\otimes L}}
I_c(\rho,\mathcal N_p^{\otimes L}).
\tag{W4}
\]
它给出每个有限块输入的严格上界 \(I_c(\rho,\mathcal N_p^{\otimes L})\le LQ\)，即使输入位于 singlet 或跨块相关也成立。W4 是已知定理，非本轮新证明；一手依据 Devetak, arXiv:quant-ph/0304127, Theorem5、Proposition7，及 Leung--Watrous arXiv:1510.01366v4 Eq.(8)。W3 是本项目特定 singlet reduction 的另一个前提，不能用 W4 自动代替其证明。

定义非负的、目前没有显式收敛模量的误差
\[
\Delta_n(p)=nQ(\mathcal N_p)-a_n(p)\ge0,\qquad \Delta_n(p)=o(n).
\tag{W5}
\]
三个概念必须分开：固定 \(n\) 的高噪声展开、固定 \(p\) 的大 \(n\) 近最优序列、以及具有可累计误差的有效 fusion 定理。只有第三个可直接闭合最终有限误差 tight bound。

## W2. 任意原近最优输入都具有零泄漏率与确定的熵率

设 \(\tau_n\) 满足 \(t_p(\tau_n)\ge a_n(p)-\epsilon_n\)，其中 \(\epsilon_n=o(n)\)。由 W1、W4，
\[
0\le\ell_p(\tau_n)=I_p(\tau_n)-t_p(\tau_n)
\le nQ-a_n+\epsilon_n=\Delta_n+\epsilon_n.
\tag{W6}
\]
同时 \(S(\tau_n)=t_p(\tau_n)+2\ell_p(\tau_n)\)，故
\[
nQ-\Delta_n-\epsilon_n\le S(\tau_n)
\le nQ+\Delta_n+\epsilon_n.
\tag{W7}
\]
因此
\[
\boxed{\ell_p(\tau_n)/n\longrightarrow0,\qquad
S(\tau_n)/n\longrightarrow Q(\mathcal N_p),\qquad
\frac{n-S(\tau_n)}n\longrightarrow1-Q(\mathcal N_p).}
\tag{W8}
\]
这把 Round14 的熵亏损必要区间收紧为精确的必要渐近熵率。它不假设平坦输入、不要求精确纠错、不对全部编码分类。它也不意味着低秩：熵率确定仍允许远大于 \(2^{S(\tau_n)}\) 的秩。

两块原近最优点完全相同地处理，物理长度改为 \(L=2n\)。由合法产品嵌入 \(A_n\otimes A_n\hookrightarrow A_{2n}\)，有 \(2a_n\le b_n\le a_{2n}\)，所以 \(b_n/(2n)\to Q\)。定义 \(\widehat\Delta_{2n}=2nQ-b_n=o(n)\)，W6--W8 对该类继续成立。这里没有把联合优化域替换成任意 \(A_{2n}\)。

## W3. 互补 reduction 在真正近最优类上的损失

采用 Bell 环境 \(E_p=E_1^nE_2^n\)，其中 \(E_1^n\) 恰为 \(\mathcal N_q^{\otimes n}\) 输出，\(q=f(p)\)。定义
\[
C_p=I(R:E_2^n\mid E_1^n).
\]
互信息链式法则给精确分解
\[
\boxed{\ell_p=I(R:E_1^n)+C_p=I(R:B_q)+C_p.}
\tag{W9}
\]
于是
\[
0\le C_p\le\ell_p\le\Delta_n+\epsilon_n,\qquad
0\le I(R:B_q)\le\Delta_n+\epsilon_n.
\tag{W10}
\]
特别在真正近最优序列上，\(C_p=o(n)\)。因此，平坦 singlet 或 \(\Omega_4\) 产品族上广延的 discarded-half 缺陷不是该近最优类的反例：W8--W10 已排除了它们。这是本轮对研究主线的一次实质筛选。

W10 不是完整态可恢复的 trace-distance 结论。即使 \(C_p=\sqrt n\) 也符合 \(o(n)\)，常见 recovery 保真度下界仍可能趋零。它也不说明经典历史或固定大小的 quantum memory 足以模拟该类；本轮 B 定理选择对任意大辅助系统一致的熵不等式，正是为避免这种额外要求。

## W4. 响应面积集中在一个真实、可描述的噪声窗口

设 \(s(u)=-\ln(1-4u/3)\)，\(0<p<1/4\)，\(q=f(p)>p\)。固定输入 \(\tau_n\)，令
\[
\mathcal J_n(s;\tau_n)=\sum_{j=1}^n\kappa_j(s;\tau_n)\ge0.
\tag{W11}
\]
B 分支已证明
\[
\ell_u-\ell_v=\int_{s(v)}^{s(u)}\mathcal J_n(s)\,ds,
\qquad \int_0^\infty\mathcal J_n(s)\,ds=2S(\tau_n).
\tag{W12}
\]
由 W9、纯态互补 \(\ell_q=2S-I(R:B_q)\)，得到精确的窗口与窗口外面积：
\[
\begin{aligned}
\int_{s(p)}^{s(q)}\mathcal J_n(s)\,ds
&=2S-2\ell_p+C_p,\\
\int_0^{s(p)}\mathcal J_n(s)\,ds
+\int_{s(q)}^\infty\mathcal J_n(s)\,ds
&=2\ell_p-C_p\le2\ell_p.
\end{aligned}
\tag{W13}
\]
因此真正近最优序列满足
\[
\boxed{
\frac1n\int_{s(p)}^{s(f(p))}\mathcal J_n(s)\,ds\to2Q(\mathcal N_p),\qquad
\frac1n\left[\int_0^{s(p)}+\int_{s(f(p))}^{\infty}\right]\mathcal J_n(s)\,ds\to0.
}
\tag{W14}
\]
这不是预先假设一个 GEXIT 曲线，而是从原目标最优性、真实互补 reduction 和精确熵流推出的必要响应形状。它预言：对于一个为噪声 \(p\) 近最优的输入，较低噪声下有一段零归一化泄漏的区域；在较高的对偶噪声 \(f(p)\) 后，Bob 的参考互信息也已成为次线性。中间窗口的具体形状、宽度及多块可实现性仍未知，不宣称跳变紧贴 \(p\)。

B 的实际权重比较给
\[
\left(1+\frac1{4(1-u)}\right)\sum_j I(R:B_j\mid B_{\bar j})_u
\le\mathcal J_n(s(u))
\le\left(1+\frac3{4u}\right)\sum_j I(R:B_j\mid B_{\bar j})_u.
\tag{W15}
\]
所以 W14 同时限制该自然条件信息的积分。它不要求保存指数大条件态，但仍保留了任意大的量子条件系统。

## W4b. 已证约束允许的曲线带，与尚缺的可实现性

令 \(q=f(p)\)、\(\Delta h=h_4(q)-h_4(p)>0\)。对任意固定输入及 \(p\le u\le q\)，D9 的斜率界和 W9 给非渐近约束
\[
\max\{0,\,2S-\ell_p-n[h_4(q)-h_4(u)]\}
\le\ell_u\le
\min\{2S,\,\ell_p+n[h_4(u)-h_4(p)]\}.
\tag{W15a}
\]
下界使用 \(\ell_q=2S-\ell_p+C_p\ge2S-\ell_p\)，再从 \(q\) 向 \(u\) 退回已证的最大熵增量；上界使用从 \(p\) 到 \(u\) 的增量与 \(\ell_u\le2S\)。因此对真正近最优序列，
\[
\max\{0,2Q-[h_4(q)-h_4(u)]\}
\le\liminf_n\ell_u/n\le\limsup_n\ell_u/n
\le\min\{2Q,h_4(u)-h_4(p)\}.
\tag{W15b}
\]
设 \(x=[h_4(u)-h_4(p)]/\Delta h\)、\(\theta=2Q/\Delta h\)，归一化的必要带即
\[
\max\{0,\theta+x-1\}\le\ell_u/(n\Delta h)\le\min\{\theta,x\}
\tag{W15c}
\]
的渐近版本。图中的 \(\theta\) 为示意参数，绝不是计算出的容量。

![必要响应曲线带；阴影只表示已证熵与互补约束的允许区域，不表示其中每条曲线都能由实际输入实现。\(\theta\) 的两种取值仅用于展示约束几何。](assets/response_band.png){width=95%}

若粗上界 \(Q=\Delta h/2\) 饱和，必要带退化为唯一直线，整个窗口必须饱和熵坐标斜率。这并不预测该粗界等于最终容量。问题恰是：真实加权误差与非交换重数排除了必要带中的哪些曲线？独立解决这件事才会收紧 converse；画出必要带或重新优化所有抽象曲线本身不足以解决它。

## W5. 一个真实的全输入 converse，以及它丢掉了什么

同一物理最大混合参考下，令
\[
D_B(u)=D(\mathcal N_u^{\otimes n}(\rho)\Vert I/2^n),\quad
D_E(u)=D(\mathcal N_u^{c\otimes n}(\rho)\Vert\operatorname{diag}w_u^{\otimes n}).
\]
真正增加噪声使 \(D_E\) 单调增加、\(D_B\) 单调减少；Pauli 正交性给
\[
\ell_u=nh_4(u)-[n-S(\rho)]-D_E(u)+D_B(u).
\tag{W16}
\]
因此每个输入有 \(0\le\ell_q-\ell_p\le n[h_4(q)-h_4(p)]\)。对偶窗口的精确差分是
\[
\ell_q-\ell_p=n[h_4(q)-h_4(p)]-\Delta_E-\Delta_B,
\quad\Delta_E=D_E(q)-D_E(p)\ge0,\quad
\Delta_B=D_B(p)-D_B(q)\ge0.
\tag{W17}
\]
与 \(I_p+I_q=-C_p\) 联立，得到全输入、全块长公式
\[
\boxed{2I_p=n[h_4(f(p))-h_4(p)]-\Delta_E-\Delta_B-C_p.}
\tag{W18}
\]
从而无需枚举编码即可严格推出
\[
\boxed{Q(\mathcal N_p)\le B(p):=\tfrac12[h_4(f(p))-h_4(p)],\quad0\le p\le1/4.}
\tag{W19}
\]
对 \(1/4\le p\le3/4\)，\(f(p)\le p\)，\(\mathcal N_p\) 是其互补的后处理，故 antidegradable，\(Q=0\)。W19 不是本轮声称的文献最优上界；最新 area 文献已经给出同一函数的 stabilizer 版本并明确其不竞争最强已知界。本轮自包含推导给出不依赖 stabilizer、平坦输入或纠错分类的有限块版本及所有被舍去的非负项。

在真正近最优序列，\(I_p/n\to Q\)、\(C_p/n\to0\)，故 W18 进一步给
\[
\frac{\Delta_E+\Delta_B}{n}
\longrightarrow h_4(f(p))-h_4(p)-2Q(\mathcal N_p).
\tag{W20}
\]
这说明在正确的 nearoptimal 类上，剩余广延 slack 位于 Bob 的可区分性损失与完整环境的可区分性增益；不能继续把 \(C_p\) 的广延下界当成该类上的主猜想。W20 是解释性的精确接口，不是已控制右端未知最优值的新定理。要得到比 W19 更紧且可匹配的数值，仍需利用真实 \(K_n\) 的多体相容性，对这段熵流建立独立的定量约束，并构造相应饱和序列。

## W5b. 环境识别准备结构，不等于泄漏逻辑参考

由 W16 消去输入熵，得到另一个精确恒等式
\[
I_p=n[1-h_4(p)]+D_E(p)-D_B(p).
\tag{W20a}
\]
因此真正原近最优序列必须满足
\[
\frac{D_E(p)-D_B(p)}n\longrightarrow Q(\mathcal N_p)-[1-h_4(p)].
\tag{W20b}
\]
与此同时 W8 给 \(\ell_p/n\to0\)。两者毫不矛盾：\(D_E\) 比较的是“固定编码准备态”与“整个物理空间的最大混合态”所产生的环境输出；\(I(R:E)\) 比较的是环境与码内逻辑参考。环境可以分辨大家事先已知的准备结构，却仍难以分辨其中的逻辑量子信息。这解释了为何某些良好编码的环境熵降低或环境相干增加，不应一概视为有害泄漏。若超过 hashing 值的 rate 存在，必须由 W20b 的相对熵收缩差承载；该恒等式自身没有求出这个差的可行极值。

还可以将非有效条件改成一个有用但较松的有限判据。若已有任一认证容量上界 \(U(p)\)，则每个输入有
\[
\ell_p(\tau)\le nU(p)-t_p(\tau),\qquad
t_p(\tau)\le S(\tau)\le2nU(p)-t_p(\tau).
\tag{W20c}
\]
这是 W4 的 \(nQ\) 用 \(nU\) 替代后的直接推论。因此有限候选不必使用未知 Q 作为数值 oracle；可用本轮 W19 或更强的既有认证上界。只是当上、下界间仍有常数 rate 间隙时，W20c 的允许泄漏也仍可能广延，不能代替所缺的有效次线性尾。

## W6. 为什么一般快速混合不等式也不能成为答案

固定一个 \(p_0\in(0,1/4)\) 满足 \(Q(\mathcal N_{p_0})>0\)，取其原近最优序列。对 \(0<u_1<u_2<p_0\)，数据处理给
\[
I_c(\tau_n,\mathcal N_u^{\otimes n})\ge I_c(\tau_n,\mathcal N_{p_0}^{\otimes n})=nQ(\mathcal N_{p_0})+o(n),
\quad u\in[u_1,u_2].
\]
而实际响应面积满足
\[
\int_{s(u_1)}^{s(u_2)}\mathcal J_n(s)\,ds\le\ell_{p_0}(\tau_n)=o(n).
\tag{W21}
\]
所以不存在固定 \(c>0\)，能在这整个实际输入族和该噪声区间上普适保证 \(\mathcal J_n\ge c I_c\)。否则积分的下界为 \(cnQ[s(u_2)-s(u_1)]+o(n)\)，与 W21 矛盾。这是真正正 rate 输入上的路线边界，并非仅用一个负得分的经典冗余例子。

其作用域也有限：这些输入在 \(p_0\) 近最优，未必在每个较低的 \(u\) 近最优。因此不排除只对“当前噪声的当前最大点”成立的更精细比较，也不排除外部局部重优化或跨尺度的有符号抵消。

## W7. 研究链还缺的环节

1. 已闭合：实际噪声的 signed 条件熵产生可由自然 CMI 控制，常数不依赖参考或块长；无需全码分类或小态模拟。
2. 已筛选：低阶／谱数据不足以预测实际熵响应；完整 singlet 的非交换重数必须被算子不等式保留。
3. 新的必要结构：真正近最优输入有 W8 的熵率、W14 的响应窗口；所述 Bell reduction 的信息成本在该类上为 \(o(n)\)。
4. 尚缺：窗口内的响应可实现性约束、其与合法局部重优化的关系，以及覆盖原近最优类的有效误差。
5. 尚缺：给实际 fusion 路径的显式可累计尾，例如已知常数与阈值的 \(r_n\le C_I n^{1-\alpha}\)。W5 的 \(\Delta_n=o(n)\) 本身不足以给出该尾，不能将一个非有效必要条件当最终 tight 证明。
6. 尚缺：与 converse 相匹配的可达序列。局部生成合法码仍是检验饱和性与反例的工具，但不承担枚举全部编码的任务。

最终 tight \(\sup m/n\) 在本轮结束时仍 OPEN。本轮推进的是一条能对真实目标最大类作出新预测并接受反事实检验的物理机制链，而不是宣称把未知量命名后就已控制它。


\clearpage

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
F_T(t)=\operatorname{Tr}(X_t)_--\operatorname{Tr}(T X_t)_-\ge0.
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

The unresolved part is now clear and remains substantial. The scalar quantity \(\sum_jq_j(s)\) is NOT fixed by the total area, nor by the input entropy. The theorem controls the conversion between that physical profile and true entropy loss, but no universal tight comparison of profiles of nearoptimal joint and locally reoptimized inputs has been proved. Nothing in(B25)--(B30) supplies an effective physical fusion tail or a matching lower bound.

## B5. A nontrivial prediction and its precise boundary

Both constants in(B25) tend to2 as \(p\uparrow3/4\). Consequently, whenever \(q_j>0\),
\[
1+\frac1{4(1-p)}\le\frac{\kappa_j}{q_j}\le1+\frac3{4p},
\qquad\sup_{n,R,\psi,j}\left|\frac{\kappa_j}{q_j}-2\right|\longrightarrow0.
\tag{B31}
\]
The supremum is over terms for which the ratio is defined. If \(q_j=0\), (B25) forces \(\kappa_j=0\). Thus local response vanishes exactly with conditional mutual information in the physical output family. The high-noise quadratic factor2 is dimension-free, despite arbitrary conditional quantum memory. At \(p=3/4\) itself the state is replaced, so both numerator and denominator are0; no ratio is assigned there.

At \(p\downarrow0\), the upper constant diverges. The proof supplies no uniform noiseless-boundary comparison; singular entropy derivatives can occur there. Even when a singlet input makes the first noisy site exactly correctable, that does not justify taking a bounded reverse-defect factor at zero noise. This is a stated failure boundary, not evidence for an erroneous all-noise constant.

## B6. Independent check of the folded budget found by D

This subsection independently verifies D's formula; D owns its main proof and literature audit. Let \(q=f(p)=[3-2p-2\sqrt{3p(1-p)}]/4\), and use the Bell-environment representation from Mandal--Gökduman--Pfister arxiv2610.22710v1 Lemma21. Its full environment is \(E_1E_2\), with \(E_1\) exactly \(\mathcal N_q\)'s receiver output. For arbitrary physical input \(\rho\), pure full reference \(R\), and \(n\) sites, coherent-information chain rule gives
\[
I_c(p;\rho)+I_c(q;\rho)=-C_p(\rho),\qquad C_p=I(R:E_2^n\mid E_1^n)\ge0.
\tag{B32}
\]
Write \(H_p=h_2(p)+p\log3\), \(c=n-S(\rho)\),
\[
D_E(p)=D(\mathcal N_p^{c\otimes n}\rho\Vert\mathcal N_p^{c\otimes n}(I/2^n)),\quad
D_B(p)=D(\mathcal N_p^{\otimes n}\rho\Vert I/2^n).
\]
Pauli orthogonality gives \(I_c(p)=n(1-H_p)+D_E(p)-D_B(p)\). Since \(q\ge p\) for \(p\le1/4\), the real degradation and its complete environment imply
\[
\Delta_E=D_E(q)-D_E(p)\ge0,\quad
\Delta_B=D_B(p)-D_B(q)\ge0.
\tag{B33}
\]
Subtract the two coherent informations, then combine with(B32):
\[
\boxed{2I_c(p;\rho)=n(H_q-H_p)-\Delta_E-\Delta_B-C_p.}
\tag{B34}
\]
No stabilizer or flat-input hypothesis was used. In particular \(I_c(p;\rho)\le n(H_q-H_p)/2\) for every physical input. The resulting regularized capacity upper bound is explicit but the cited paper itself states that its stabilizer counterpart is not competitive with the strongest known bounds; no new best capacity bound is claimed here.

For the completely mixed physical input, \(D_E=D_B=0\), and
\[
C_p=n(H_p+H_q-2).
\tag{B35}
\]
For the complete singlet flat input, \(c_n=n-\log d_n=O(\log n)\) and \(0\le D_E,D_B\le c_n\), so(B32) gives
\[
|C_p-n(H_p+H_q-2)|\le2c_n.
\tag{B36}
\]
The folded channel family therefore closes exactly, while its discarded-half conditional information can remain extensive. The same-input map closure cannot by itself replace a proof that the nonnegative cost in(B34) has a sharp minimum on the relevant optimization class.

## B7. A lawful full-reference singlet family with persistent information but vanishing total local response

This rules out an ALL-INPUT lower bound \(\sum_jq_j\ge c(p)I(R:B)\) with \(c(p)>0\) independent of block length. The family is NOT a counterexample to a statement restricted to unpaid positive-rate maximizers.

On four spins define
\[
|u_0\rangle=|s\rangle_{12}|s\rangle_{34},\qquad
|u_1\rangle=\frac1{\sqrt3}\bigl(|t_+\rangle_{12}|t_-\rangle_{34}-|t_0\rangle_{12}|t_0\rangle_{34}+|t_-\rangle_{12}|t_+\rangle_{34}\bigr),
\tag{B37}
\]
where \(|s\rangle=(|01\rangle-|10\rangle)/\sqrt2\), \(|t_0\rangle=(|01\rangle+|10\rangle)/\sqrt2\), \(|t_+\rangle=|00\rangle\), \(|t_-\rangle=|11\rangle\). Both states have total spin0 and are orthonormal. For each integer \(r\ge2\), the legal singlet input and its full purification are
\[
\tau_r=\tfrac12\sum_{b=0}^1|u_b\rangle\langle u_b|^{\otimes r},\qquad
|\Psi_r\rangle=\frac{|0\rangle_R|u_0\rangle^{\otimes r}+|1\rangle_R|u_1\rangle^{\otimes r}}{\sqrt2}.
\tag{B38}
\]
The physical block length is \(n=4r\); product singlets embed isometrically into the COMPLETE \(A_{4r}\). This does not replace the input domain by arbitrary spin states. Let
\[
\rho_b=\mathcal N_p^{\otimes4}(|u_b\rangle\langle u_b|),\quad
X=\mathcal N_p^{\otimes4}(|u_0\rangle\langle u_1|).
\]
The true receiver state is
\[
\omega_r=\frac12\begin{pmatrix}\rho_0^{\otimes r}&X^{\otimes r}\\ (X^\dagger)^{\otimes r}&\rho_1^{\otimes r}\end{pmatrix}_R.
\tag{B39}
\]
Its reference dephasing \(\bar\omega_r\) is used only as a comparison state, never as a free physical operation on the original task.

Put \(a=4p/3\). The genuine decomposition \(\mathcal N_p=(1-a)\operatorname{id}+aT\) implies
\[
\mathcal N_p^{\otimes4}=a^4T^{\otimes4}+(1-a^4)M
\]
for a CPTP map \(M\), since the remaining tensor terms have nonnegative weights. The completely replacing term annihilates \(|u_0\rangle\langle u_1|\). A CPTP map contracts the trace norm of an arbitrary operator: duality and the Kadison--Schwarz inequality give \(\|M^\dagger(U)\|_\infty\le1\) for each unitary \(U\), and maximizing \(|\operatorname{Tr}UX|\) proves contraction. Hence
\[
\|X\|_1\le\gamma:=1-a^4<1.
\tag{B40}
\]
The singular values of an off-diagonal Hermitian block matrix occur in opposite pairs. Therefore
\[
\epsilon_r:=\tfrac12\|\omega_r-\bar\omega_r\|_1=\tfrac12\|X\|_1^r\le\tfrac12\gamma^r.
\tag{B41}
\]
All reference coherences have been explicitly bounded; none is omitted without a cost.

The projector onto the two-spin singlet is
\[
\Pi_s^{12}=\frac14\left(I-\sum_{c=x,y,z}\sigma_1^c\sigma_2^c\right).
\]
With \(\lambda=1-4p/3>0\), \(\mathcal N_p^\dagger\) multiplies each nonidentity Pauli by \(\lambda\). Since the pair12 is a singlet in \(u_0\) and a triplet in \(u_1\), measuring this projector at the receiver has conditional success probabilities
\[
v_0=\frac{1+3\lambda^2}{4},\qquad v_1=\frac{1-\lambda^2}{4},\qquad v_0-v_1=\lambda^2>0.
\tag{B42}
\]
Define its classical Bhattacharyya coefficient
\[
\beta=\sqrt{v_0v_1}+\sqrt{(1-v_0)(1-v_1)}<1.
\tag{B43}
\]
After measuring \(m\) intact four-spin blocks, maximum-likelihood discrimination of the equiprobable classical bit has error
\[
e_m=\tfrac12\sum_y\min\{P_0^{\otimes m}(y),P_1^{\otimes m}(y)\}
\le\tfrac12\sum_y\sqrt{P_0^{\otimes m}(y)P_1^{\otimes m}(y)}=\tfrac12\beta^m.
\tag{B44}
\]
For a binary variable, the classical conditional entropy after this decision is at most \(h_2(e_m)\): write the bit as its estimated value plus its binary error and apply the entropy chain rule. By data processing, giving the entire quantum receiver system cannot increase this conditional entropy. Thus
\[
I(R:B)_{\bar\omega_r}\ge1-h_2(\beta^r/2).
\tag{B45}
\]
If a SINGLE physical site \(j\) is removed, at least \(r-1\) intact blocks remain. Since \(R\) is classical in \(\bar\omega_r\), \(S(R\mid B)_{\bar\omega_r}\ge0\). Therefore
\[
I(R:B_j\mid B_{\bar j})_{\bar\omega_r}
=S(R\mid B_{\bar j})_{\bar\omega_r}-S(R\mid B)_{\bar\omega_r}
\le h_2(\beta^{r-1}/2).
\tag{B46}
\]

For completeness, the required reference-dimension continuity bound can be derived without invoking any dimension of Bob. If \(\epsilon=\tfrac12\|\rho-\sigma\|_1\), write \(\rho-\sigma=\Delta_+-\Delta_-\), each of trace \(\epsilon\). The common state
\[
\zeta=(\rho+\Delta_-)/(1+\epsilon)=(\sigma+\Delta_+)/(1+\epsilon)
\]
has two binary mixture decompositions. Conditional entropy of a mixture lies between the average conditional entropy and that average plus the mixing entropy, by strong subadditivity and a classical flag. As \(|S(R\mid B)|\le\log\dim R\), comparing the two decompositions yields
\[
|S(R\mid B)_\rho-S(R\mid B)_\sigma|
\le2\epsilon\log\dim R+(1+\epsilon)h_2\!\left(\frac\epsilon{1+\epsilon}\right).
\tag{B47}
\]
This is the standard Winter uniform conditional-entropy continuity bound, independently reconstructed here. In our construction \(\dim R=2\). Define the explicit increasing function
\[
v(\epsilon)=2\epsilon+(1+\epsilon)h_2\!\left(\frac\epsilon{1+\epsilon}\right),\quad
v'\!(\epsilon)=2+\log\frac{1+\epsilon}{\epsilon}>0.
\tag{B48}
\]
Combining(B41),(B45)--(B48), with \(\epsilon=\gamma^r/2\), gives the genuine full-reference inequalities
\[
\boxed{I(R:B)_{\omega_r}\ge1-h_2(\beta^r/2)-v(\gamma^r/2),}
\tag{B49}
\]
\[
\boxed{\sum_{j=1}^{4r}I(R:B_j\mid B_{\bar j})_{\omega_r}
\le4r\left[h_2(\beta^{r-1}/2)+2v(\gamma^r/2)\right].}
\tag{B50}
\]
The complementary upper bound is \(I(R:B)_{\omega_r}\le1+v(\gamma^r/2)\), since a classical reference bit has mutual information at most1. For every fixed \(0<p<3/4\), \(\beta,\gamma<1\), so the first quantity tends to1 and the second tends to0. The bounds are effective and uniform on any compact interval \([p_{\min},p_{\max}]\subset(0,3/4)\): put \(\lambda_{\min}=1-4p_{\max}/3\), then \(\beta\le\sqrt{1-\lambda_{\min}^4}<1\) and \(\gamma\le1-(4p_{\min}/3)^4<1\). To check the first inequality, for two classical distributions the Cauchy--Schwarz inequality gives \(\operatorname{TV}\le\sqrt{1-\beta^2}\); here \(\operatorname{TV}=|v_0-v_1|=\lambda^2\). Equation(B25) further implies \(\sum_j\kappa_j(p)\to0\) along the same sequence, although the receiver retains one bit of reference information.

The scope is exact. Since \(S(\tau_r)=1\) and \(I_c=I(R:B)-S(R)\), the true tilted score is \(t=2I(R:B)-3\to-1\). Pure inputs already have score0. Thus these states are paid/suboptimal and do NOT refute a new lower bound restricted to positive-rate nearoptimizers. They show why a universal mixing inequality for all reference correlations would be too strong, and why any proposed positive-rate restriction requires an actual proof.

## B8. A fixed-dimension high-noise prediction from the first nontrivial compressed Pauli weight

This supplement explains the factor2 in(B31) and produces an independent prediction from the physical operator structure. It is a fixed-\(n\) expansion near \(p=3/4\), not a uniform fixed-density capacity argument.

For a fixed purification \(\psi_{RQ}\), physical dimension \(D=2^n\), and Hermitian Pauli words \(P\), define
\[
A_P=\operatorname{Tr}_Q[(I_R\otimes P)\psi],\quad
C_P=A_P-\rho_R\operatorname{Tr}(\rho_QP).
\tag{B51}
\]
Pauli orthogonality gives
\[
\omega_{R B}(\lambda)-\rho_R\otimes\omega_B(\lambda)
=\frac1D\sum_{P\ne I}\lambda^{|P|}C_P\otimes P,
\quad\lambda=e^{-s}=1-4p/3.
\tag{B52}
\]
If every \(C_P=0\), the receiver is independent of \(R\) at every noise level and the prediction is trivial. Otherwise put \(w_*:=\min\{|P|:C_P\ne0\}\). Restrict \(R\) to the support of \(\rho_R\), so \(\rho_R>0\). The limiting product state is \(\rho_R\otimes I/D\), which is positive definite. The Fréchet derivative of the logarithm is
\[
\mathcal T_\rho(X)=\int_0^\infty(\rho+uI)^{-1}X(\rho+uI)^{-1}\,du.
\tag{B53}
\]
The second-order relative-entropy expansion about a faithful state is
\[
D(\beta+\Delta\Vert\beta)
=\frac1{2\ln2}\operatorname{Tr}\Delta\mathcal T_\beta(\Delta)+O(\|\Delta\|^3).
\tag{B54}
\]
It follows by twice differentiating \(\operatorname{Tr}(\beta+t\Delta)\ln(\beta+t\Delta)\); the first derivative cancels because \(\operatorname{Tr}\Delta=0\). The output product reference in(B52) differs from its limiting faithful state by \(O(\lambda)\). Analyticity on this fixed finite-dimensional positive neighborhood and Pauli orthogonality therefore give
\[
\boxed{I(R:B_\lambda)=c_*\lambda^{2w_*}+O(\lambda^{2w_*+1}),\qquad
c_*:=\frac1{2\ln2}\sum_{|P|=w_*}\operatorname{Tr}C_P\mathcal T_{\rho_R}(C_P)>0.}
\tag{B55}
\]
To check the normalization, \(\mathcal T_{\rho_R\otimes I/D}(C\otimes P/D)=\mathcal T_{\rho_R}(C)\otimes P\), and \(\operatorname{Tr}PQ=D\delta_{PQ}\). Removing site \(j\) deletes exactly the terms whose Pauli word is nonidentity on that site. Hence
\[
q_j(\lambda)=\frac{\lambda^{2w_*}}{2\ln2}
\sum_{\substack{|P|=w_*\\P_j\ne I}}\operatorname{Tr}C_P\mathcal T_{\rho_R}(C_P)
+O(\lambda^{2w_*+1}),
\tag{B56}
\]
\[
\sum_jq_j=w_*c_*\lambda^{2w_*}+O(\lambda^{2w_*+1}),\quad
\sum_j\kappa_j=-\frac{dI}{ds}=2w_*c_*\lambda^{2w_*}+O(\lambda^{2w_*+1}).
\tag{B57}
\]
Differentiating the expansion is legitimate because it is a convergent analytic power expansion at this fixed faithful limiting state. In particular the factor2 agrees with the nonperturbative dimension-free bounds(B25), rather than being fitted from numerical data.

For an actual singlet input, all single-site compressed Paulis vanish, so \(C_P=0\) at weight1 and \(w_*\ge2\). For a density matrix \(\tau\) faithful on a logical support projection \(P_\tau\), canonical purification gives, up to an irrelevant reference transpose,
\[
C_Q=\sqrt{\tau^T}\,(V^\dagger QV)^T\sqrt{\tau^T}
-\tau^T\operatorname{Tr}(\tau V^\dagger QV).
\]
Multiplication by the inverse square root on that support shows \(C_Q=0\) if and only if
\[
P_\tau V^\dagger QV P_\tau=\alpha_QP_\tau.
\tag{B58}
\]
Thus the first nonzero reference response is determined by the first physical Pauli that is non-scalar on the actual input support. This is the usual error-detection structure stated as a measurable heat-flow response, not a classification of codes. The coefficient depends on the full input spectrum as well as the support. No \(n\)-uniform remainder or prediction at the capacity-relevant fixed \(p\) follows from this high-noise Taylor expansion.

## B9. Nearmaximizers: what the inherited capacity reduction really forces

This result was identified by root and independently reconstructed here. It uses the explicitly INHERITED premise \(a_n(p)/n\to Q(\mathcal N_p)\), not a new proof of that reduction. It also uses the standard coherent-information capacity theorem (Devetak, arxivquant-ph/0304127, Theorem5 and Proposition7), which implies for every finite physical input
\[
I_c(\rho,\mathcal N_p^{\otimes n})\le n Q(\mathcal N_p).
\tag{B59}
\]
Indeed the maximum coherent information is superadditive under product inputs; repeating any fixed block makes its normalized coherent information a lower bound on the regularized limit. This argument includes the singlet-embedded input as one lawful physical input.

Fix \(p_0\in(0,1/4)\), abbreviate \(Q_0=Q(\mathcal N_{p_0})\), and for any legal input define its (not necessarily computable) capacity deficit
\[
\varepsilon_n=nQ_0-t_{p_0}(\tau_n)\ge0.
\tag{B60}
\]
Using \(t=I_c-\ell=S-2\ell\) and(B59),
\[
\boxed{0\le\ell_{p_0}(\tau_n)\le\varepsilon_n,\quad
|S(\tau_n)-nQ_0|\le\varepsilon_n,\quad
nQ_0-\varepsilon_n\le I_c(p_0;\tau_n)\le nQ_0.}
\tag{B61}
\]
The entropy bound follows from \(S=nQ_0-\varepsilon_n+2\ell\). If \(t_{p_0}(\tau_n)\ge a_n(p_0)-o(n)\), the inherited limit implies \(\varepsilon_n=o(n)\). Hence every such nearmaximizer has vanishing leakage RATE and input entropy rate \(Q_0\). This is much stronger than a generic all-input entropy-deficit interval, but it gives no effective block threshold because \(nQ_0-a_n\) itself is unknown.

Put \(p_1=f(p_0)\), \(s_i=-\ln(1-4p_i/3)\). In the actual Bell-environment representation,
\[
\ell_{p_0}=I(R:E_1^n)+I(R:E_2^n\mid E_1^n)
=I(R:B_{p_1})+C_{p_0}.
\tag{B62}
\]
Therefore \(0\le C_{p_0}\le\ell_{p_0}\), \(0\le I(R:B_{p_1})\le\ell_{p_0}\). The exact area identity(B29) splits as
\[
\begin{aligned}
A_{\rm pre}&:=\int_0^{s_0}\sum_j\kappa_j\,ds=\ell_{p_0},\\
A_{\rm post}&:=\int_{s_1}^{\infty}\sum_j\kappa_j\,ds=I(R:B_{p_1})=\ell_{p_0}-C_{p_0},\\
A_{\rm window}&:=\int_{s_0}^{s_1}\sum_j\kappa_j\,ds
=2S-2\ell_{p_0}+C_{p_0}.
\end{aligned}
\tag{B63}
\]
All are for the SAME input and real physical noise path. In particular
\[
\boxed{A_{\rm pre}+A_{\rm post}\le2\varepsilon_n,\qquad
|A_{\rm window}-2nQ_0|\le2\varepsilon_n.}
\tag{B64}
\]
For \(Q_0>0\) and true nearmaximizers, an extensive reference-information response is confined, up to a sublinear integrated leakage, to the fixed window \([p_0,f(p_0)]\). This is not an assumed sharp threshold or a claim about the pointwise derivative at the window endpoints.

Let \(L_0=1+[4(1-p_0)]^{-1}\), \(U_0=1+3/(4p_0)\). Since the physical coefficients in(B25) are bounded respectively below by \(L_0\) and above by \(U_0\) throughout that window,
\[
\boxed{\frac{\max\{0,2nQ_0-2\varepsilon_n\}}{U_0}
\le\int_{s_0}^{s_1}\sum_jI(R:B_j\mid B_{\bar j})\,ds
\le\frac{2nQ_0+\varepsilon_n}{L_0}.}
\tag{B65}
\]
For the upper numerator, \(A_{\rm window}=2nQ_0-2\varepsilon_n+2\ell+C\le2nQ_0+\varepsilon_n\). The CMI integral outside the window is at most \(2\varepsilon_n\), since \(\kappa_j\ge q_j\). These bounds translate actual nearoptimality into a physical response profile without classifying codes or compressing the quantum conditioning system. They still do not locate or determine the profile inside the window, and they contain the unknown finite convergence deficit.

### B9.1 Why a uniform global mixing inequality cannot be the missing step

Assume \(Q_0>0\); such a region is already certified by the known hashing lower bound at \(h_4(p_0)<1\). Choose any \(0<q_1<q_2<p_0\). For a sequence of original nearmaximizers at \(p_0\), data processing along the SAME physical path gives
\[
I_c(q;\tau_n)\ge I_c(p_0;\tau_n)\ge nQ_0-\varepsilon_n
\quad(q\le p_0).
\tag{B66}
\]
But the total response on this earlier fixed interval is
\[
\int_{s(q_1)}^{s(q_2)}\sum_j\kappa_j\,ds
=\ell(q_2)-\ell(q_1)\le\ell(p_0)\le\varepsilon_n=o(n).
\tag{B67}
\]
If a putative inequality \(\sum_j\kappa_j\ge c\,[I_c]_+\) held with one fixed \(c>0\) throughout this interval for all such actual input/noise pairs, integration would imply
\[
\varepsilon_n\ge c\,[s(q_2)-s(q_1)](nQ_0-\varepsilon_n),
\]
contradicting \(\varepsilon_n/n\to0\). Thus even positive quantum-rate states cannot satisfy a universal dimension-free exponential loss of their surviving coherent information on every earlier noise interval. This conclusion needs only the inherited capacity reduction and standard coding theorem; it does not rely on the paid classical family in B7.

Known complete log-Sobolev inequalities do not contradict this: they control relative entropy to a fixed-point algebra, not the difference between \(R B\) and \(B\) productions. Those individual productions can be large while their difference is small. A successful tight converse must use the location, redistribution, or quantum compatibility of the remaining response, rather than imposing such a false uniform global mixing law.

## B10. Sharpness of the general defect-comparison constants

This sharpness concerns(B3) with only the stated sandwich, NOT the optimal constants for the more special physical family in(B25). Fix \(0<a<1<b\). For \(x\in(a,b)\), choose a sufficiently small \(u\in(0,1)\) so that \((1-ux)/(1-u)\in(a,b)\). For sufficiently small nonzero \(\epsilon\), define classical probability distributions
\[
\sigma=(u/2,u/2,1-u),\qquad
\rho_\epsilon=(u(x+\epsilon)/2,u(x-\epsilon)/2,1-ux).
\tag{B68}
\]
Their coordinate likelihood ratios satisfy(B2). Let \(T\) merge the first two outcomes and preserve the third. All third-coordinate and merged-mass terms cancel in the data-processing defects, giving
\[
\begin{aligned}
g_T(\rho_\epsilon,\sigma)
&=\frac u2\left[(x+\epsilon)\log\frac{x+\epsilon}{x}+(x-\epsilon)\log\frac{x-\epsilon}{x}\right]
=\frac{u\epsilon^2}{2x\ln2}+O(\epsilon^4),\\
g_T(\sigma,\rho_\epsilon)
&=-\frac u2\log\left(1-\frac{\epsilon^2}{x^2}\right)
=\frac{u\epsilon^2}{2x^2\ln2}+O(\epsilon^4).
\end{aligned}
\tag{B69}
\]
Thus their ratio tends to \(1/x\). Taking \(x\downarrow a\) after \(\epsilon\to0\) approaches the upper constant \(1/a\); taking \(x\uparrow b\) approaches the lower constant \(1/b\). No improvement of these constants can therefore hold for arbitrary positive trace-preserving maps and only the stated comparison hypothesis. Improving physical(B25) away from the already-sharp high-noise limit2 would require exploiting extra constraints of \(\sigma=T_j\rho\), physical qubit dimensions, or the original singlet family.


\clearpage

# A：真实环境如何获得信息--可逆滤波、重数阈值与有损简化

本文件的命题均为有限维精确结论。除特别标明外，不要求输入 iid、平坦或最优。全文 log=log_2；ln 是自然对数。没有最终 tight-rate 或新容量区间的结论。A 独立提出空间重数预测后，B 独立提出完整权重的可逆合同表示，C 独立核查最小输入及 Catalan 系数；下面统一给出可复查推导。没有优先权主张。

## A0．符号与物理资源

物理单点噪声为
\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad 0<p<\frac14.
\tag{A0.1}
\]
即 p 是总非恒等 Pauli 概率。置
\[
r=\frac{4p}{3},\quad h_4(p)=h_2(p)+p\log3,
\quad\mathcal N_p=(1-r)\operatorname{id}+r\mathcal T,
\quad\mathcal T(X)=\operatorname{Tr}(X)I_2/2.
\tag{A0.2}
\]
偶数 n 的完整 singlet 逻辑空间为 A_n=M_{n,0}，d_n=Cat_(n/2)，嵌入 V_n:A_n\ensuremath{\to}Q_1…Q_n。R 是任意完整参考。对任意态 ρ_RQ^n 支撑于 R⊗V_nA_n，实际环境子集 E_S 是真实乘积 Stinespring 后对其余物理输出及环境取迹所得，满足
\[
\rho_{RE_S}=(\operatorname{id}_R\otimes(\mathcal N_p^c)^{\otimes |S|})(\rho_{RQ_S}).
\tag{A0.3}
\]
这是因为所有作用于 S^c 的通道均迹保持。下面对环境进行滤波/丢弃只用于数据处理见证；不会把处理后的环境冒充原通道的完整互补。

## A1．经典 Pauli 标签不携带参考信息

更一般地，令 d=2^k，{P} 为 d² 个正交 Pauli 酉，Tr(P†Q)=dδ_PQ；w_P≥0，Σw_P=1。规范物理 Stinespring 为
\[
W_w=\sum_P\sqrt{w_P}\,P\otimes|P\rangle_E,
\qquad\Phi_w^c(X)=\sum_{P,Q}\sqrt{w_Pw_Q}\operatorname{Tr}(PXQ^\dagger)|P\rangle\langle Q|.
\tag{A1.1}
\]
对任意 ρ_RQ（无需纯态），环境对角块是
\[
\langle P|\rho_{RE}|P\rangle
=w_P\operatorname{Tr}_Q[(I_R\otimes P)\rho_{RQ}(I_R\otimes P^\dagger)]
=w_P\rho_R.
\tag{A1.2}
\]
所以规范标签基去相干 Δ_E 给
\[
(\operatorname{id}_R\otimes\Delta_E)\rho_{RE}=\rho_R\otimes\operatorname{diag}w,
\qquad I(R:\Delta E)=0.
\tag{A1.3}
\]
若定义同一单侧去相干的相对熵相干量 C_Δ(X)=S(Δ_EX)-S(X)，直接展开得
\[
C_\Delta(\rho_{RE})-C_\Delta(\rho_E)
=S(R)+S(E)-S(RE)=I(R:E).
\tag{A1.4}
\]
A1.4 是恒等式，不是新的泄漏界。它的作用是定位：在这个物理表示中，参考信息依赖错误分支之间的非对角关联；学习经典错误标签和学习逻辑信息是不同任务。环境等距变换后必须同步变换 Δ_E；不能在最小环境随意重新选择一个基，把 A1.3 当作基无关事实。真实实施去相干引入新的测量环境，完整互补须保留它。

## A2．全正 Pauli 权重只改变局部滤波，不能改变可分性/PPT 类型

设所有 w_P>0，记 u_P=d^-2、
\[
D_w=\sum_P d\sqrt{w_P}|P\rangle\langle P|.
\tag{A2.1}
\]
逐块比较 A1.1 得
\[
\rho_{RE}^{w}=(I_R\otimes D_w)\rho_{RE}^{u}(I_R\otimes D_w).
\tag{A2.2}
\]
这只是可逆正对角合同，不是迹保持物理等价。为识别 u 情形，引入两个 d 维系统 C,D 和环境酉
\[
U|P\rangle_E=d^{-1/2}|P^*\rangle\!\rangle_{CD}.
\tag{A2.3}
\]
列向量的内积为 d^-1Tr(P^TQ*)=δ_PQ，故 U 是酉。矩阵完备关系
\[
\sum_P P_{ba}P^*_{cd}=d\,\delta_{bc}\delta_{ad}
\tag{A2.4}
\]
给任意 |ψ\ensuremath{\rangle}=Σ_aψ_a|a\ensuremath{\rangle}，
\[
(I_B\otimes U)W_u|\psi\rangle
=\frac1{d\sqrt d}\sum_{P,a,b,c,e}P_{ba}P^*_{ce}\psi_a|b,c,e\rangle
=|\Phi_d\rangle_{BC}\otimes|\psi\rangle_D.
\tag{A2.5}
\]
因此完整参考也保留：
\[
(I_R\otimes U)\rho_{RE}^{u}(I_R\otimes U^\dagger)
=I_C/d\otimes\rho_{RD},
\tag{A2.6}
\]
其中 D 与原物理输入 Q 同构。对 R 作部分转置，
\[
(\rho_{RE}^{w})^{T_R}
=(I_R\otimes D_w)(\rho_{RE}^{u})^{T_R}(I_R\otimes D_w).
\tag{A2.7}
\]
可逆合同保留正定惯性，故
\[
\boxed{\rho_{RE}^{w}\text{ 为 PPT}\iff\rho_{RQ}\text{ 为 PPT}.}
\tag{A2.8}
\]
同理，可分态锥在任意局部 A\ensuremath{\mapsto}D_wAD_w 及其逆下保持，张量 I_C/d 和迹掉 C 都保持可分，所以
\[
\boxed{\rho_{RE}^{w}\text{ 可分}\iff\rho_{RQ}\text{ 可分}.}
\tag{A2.9}
\]
由 A0.3，此结论直接适用于实际 Kn 的任意环境碎片 E_S。它解释了一个此前容易混淆之处：只研究全误差支撑代数、可分性或 PPT 类型，看不到 p>0 的定量噪声强度。p\ensuremath{\to}0 时 D_w 的逆发散，端点 w 非全正，故不能把 A2.8 延拓成 p=0 的连续强度结论。弱噪声下很小的纠缠和完全无纠缠可以在类型上截然不同。

## A3．从真实环境完美提取物理输入的最佳成功概率

令 w_min=min_Pw_P，s=d²w_min。规范环境上的单 Kraus 成功滤波为
\[
F=\sum_P\sqrt{w_{\min}/w_P}|P\rangle\langle P|,
\qquad0\le F^\dagger F\le I_E.
\tag{A3.1}
\]
于是
\[
(I_R\otimes F)\rho_{RE}^{w}(I_R\otimes F)
=s\,\rho_{RE}^{u}.
\tag{A3.2}
\]
成功概率 s 与输入、参考、混合性无关。成功后应用 U 并迹掉 C，得到精确的 sρ_RQ，而非只有单系统边缘保真。补上失败操作并给失败固定输出，得到合法迹保持环境处理，其输出是成功概率 s 的量子擦除通道。

现在证明 s 最优，范围是：对所有输入精确恢复原 d 维物理系统，成功概率输入无关、没有预共享辅助资源。设某环境 CPTNI 操作 \(\mathcal R\) 满足
\[
\mathcal R\circ\Phi_w^c=s'\operatorname{id}_d.
\tag{A3.3}
\]
将它保留 Bob 系统一同实施，对归一化最大纠缠 Φ_RQ 输入所得成功 Choi 状态在 R 与恢复输出 Q' 的边缘是 s'Φ_RQ'，秩为一。任何以纯态为边缘的正算子都因子化，故联合成功状态必为
\[
s'\Phi_{RQ'}\otimes\sigma_B
\tag{A3.4}
\]
其中 σ_B 为某态。忘掉 Q' 后，Bob 的成功子通道必为替换通道 s' Tr(X)σ_B。因此
\[
J(\Phi_w)-s'(I_R/d\otimes\sigma_B)\ge0.
\tag{A3.5}
\]
用归一化 Bell 基 |Φ_P\ensuremath{\rangle}=(I_R⊗P)|Φ_d\ensuremath{\rangle}，有
\[
J(\Phi_w)=\sum_Pw_P\Phi_P,
\qquad\langle\Phi_P|I_R/d\otimes\sigma_B|\Phi_P\rangle=d^{-2}.
\tag{A3.6}
\]
在 A3.5 上取每个 Bell 向量期望得 w_P-s'/d²≥0，遂
\[
\boxed{s_{\max}=d^2\min_Pw_P.}
\tag{A3.7}
\]
对实际 k 个 iid depolarizing site，w_min=(p/3)^k，故
\[
\boxed{s_{\max}(k)=(4p/3)^k=r^k.}
\tag{A3.8}
\]
这里最优是恢复任意完整物理 k-qubit 输入；它不排除利用 singlet 限制、特定码、平均误差或只恢复某个逻辑子系统得到更大的成功率。不要把 A3.8 当作 singlet 容量 converse。

对单 qubit 的另一完全相同的资源解释是
\[
W|\psi\rangle
=\sqrt{1-r}|\psi\rangle_B|0\rangle_E
+\sqrt r|\Phi_2\rangle_{BC}|\psi\rangle_D|1\rangle_Z.
\tag{A3.9}
\]
环境可用 C,D,Z 的直和空间表示（有效维数五）。迹掉环境给原 N_p；测 Z 后成功支保留 D。此类 controlled-SWAP/erasure/epolarizing 比较已见 Leung-Watrous 1510.01366 Section4，不能宣称这里首次发现。A3.1-A3.7 给的是本项目使用的显式滤波和最佳成功率证明。

## A4．实际 singlet 的环境碎片：一个、两个与三个的精确边界

因为完整逻辑嵌入是 SU(2) singlet，任意参考态满足
\[
(I_R\otimes U_g^{\otimes n})\rho_{RQ^n}(I_R\otimes U_g^{\dagger\otimes n})=\rho_{RQ^n}.
\tag{A4.1}
\]
对子集 S，Schur 分解为
\[
Q_S\cong\bigoplus_j H_j\otimes M_{k,j},\qquad\dim H_j=2j+1,
\]
\[
\rho_{RQ_S}=\bigoplus_j\frac{I_{H_j}}{2j+1}\otimes X^j_{RM_{k,j}},
\quad X^j\ge0,\quad\sum_j\operatorname{Tr}X^j=1.
\tag{A4.2}
\]
推导：在 R 的任意矩阵元上取子块，这些 Q_S 算子与 U_g^⊗k 对易；Schur 引理消掉不同 j 的交叉块，并使每个不可约载体块是恒等，全部非平凡算子保留在 R 和重数空间。

k=1 只有 j=1/2 且 multiplicity1，故
\[
\rho_{RQ_i}=\rho_R\otimes I_2/2,\qquad I(R:E_i)=0.
\tag{A4.3}
\]
k=2 的 j=0,1 各重数一，因此
\[
\rho_{RQ_iQ_j}=X_R^0\otimes\Pi_0+X_R^1\otimes\Pi_1/3,
\tag{A4.4}
\]
是 R:Q_iQ_j 可分态，尽管 X_R^0 与 X_R^1 无需对易。故任何局部互补处理之后 R:E_iE_j 仍可分。它可以具有非零经典分支相关，所以“两个环境可分”不等于“两个环境零泄漏”。

k=3 时
\[
Q_S\cong H_{3/2}\oplus(H_{1/2}\otimes\mathbb C^2).
\tag{A4.5}
\]
重数二允许 R 与该虚拟 qubit 纠缠。最小实际例子为 n=4、τ=Ω_4=I_(A4)/2，取其完整逻辑参考 R。把前三个与最后一个 spin 耦合为 singlet，只有 j=1/2，得到局部酉同构
\[
\rho_{RQ_{123}}\cong\Phi_{R,M_{3,1/2}}\otimes I_{H_{1/2}}/2.
\tag{A4.6}
\]
令 negativity \(\mathfrak N(\omega)=(\|\omega^{T_R}\|_1-1)/2\)。Bell 态部分转置负特征值为 -1/2，故 A4.6 的负性是 1/2。A2 已证明实际 E_123 对任意 p>0 都 NPT；A3 和单侧滤波平均负性单调性给显式
\[
\boxed{\mathfrak N(\rho_{RE_{123}})\ge r^3/2>0.}
\tag{A4.7}
\]
为完整给出单调性理由，写 \(\omega^{T_R}=A_+-A_-\)，A_±≥0、TrA_-=N(ω)。任意完整单侧 CP 仪器 {T_z} 的输出负部迹之和不超过 Σ_zTrT_z(A_-)=TrA_-，于是 N(ω)≥Σ_z p_zN(ω_z)。成功支 A3.2 再经局部 U、迹 C 输出 A4.6，故至少支付 r³/2。

对任意偶 n≥4，以 Ω_4 tensor 固定 singlet pairs 嵌入 A_n，即得同一个三碎片 NPT 例子。更强地，完整 Ω_n 本身也满足统一证书。singlet 分割的逻辑空间为
\[
A_n\cong\bigoplus_j M_{3,j}\otimes M_{n-3,j},
\tag{A4.8}
\]
其中每一 j 的物理载体左右耦合成唯一 singlet。Ω_n 的参考包括每个 j、左重数、右重数。迹掉右物理系统后，j 块概率为
\[
q_j=\frac{m_{3,j}m_{n-3,j}}{d_n},\qquad m_{k,j}=\dim M_{k,j}.
\tag{A4.9}
\]
在左重数与其参考间留下 m_(3,j) 维最大纠缠态；载体及右参考边缘只张量无纠缠态。故
\[
\mathfrak N(\rho_{RQ_{123}})
=\sum_jq_j\frac{m_{3,j}-1}{2}
=\frac{m_{n-3,1/2}}{d_n}.
\tag{A4.10}
\]
用
\[
m_{k,j}=\binom{k}{k/2-j}-\binom{k}{k/2-j-1},
\quad d_n=\frac1{n/2+1}\binom n{n/2}
\tag{A4.11}
\]
计算，置 n=2m，
\[
\frac{m_{n-3,1/2}}{d_n}
=\frac{(2/m)\binom{2m-3}{m-2}}{(1/(m+1))\binom{2m}{m}}
=\frac{m+1}{2(2m-1)}=\frac{n+2}{4(n-1)}.
\tag{A4.12}
\]
最终
\[
\boxed{\mathfrak N(\rho_{RE_{123}}^{\Omega_n})
\ge r^3\frac{n+2}{4(n-1)}\longrightarrow\frac{r^3}{4}.}
\tag{A4.13}
\]
这同时预测并核验了：每个环境碎片零参考信息、任意两个只能出现可分参考相关、三个起可保留真正的量子重数信息。总自旋 j 的经典历史不能普适代替后者；但任意量子辅助下的统一不等式仍可能成立。NPT 不等于互补通道正容量，不等于 extensive 优化 gap，不等于 original nearmax 上的障碍。

## A5．定性类型为何不够：一个精确物理简化会丢掉线性信息

将单点 A3.1 的成功、失败都保留为旗标，成功恢复原 qubit，失败丢弃其余系统并输出固定 |erasure\ensuremath{\rangle}，得到环境处理
\[
\mathcal E_r(X)=rX\oplus(1-r)\operatorname{Tr}(X)|\perp\rangle\langle\perp|.
\tag{A5.1}
\]
对 n 点独立施加，输出记 G。对任意完整参考态，独立旗标与 R 无关，并有
\[
I(R:G)=\sum_{S\subseteq[n]}r^{|S|}(1-r)^{n-|S|}I(R:Q_S)
\le I(R:E^n).
\tag{A5.2}
\]
这是原输入的真实随机子集，而非假设 iid 输入。

对任意物理输入 ρ_Q^n，c=n-S(ρ)。DPI 给
\[
D(\rho_{Q_S}\Vert I/2^{|S|})\le D(\rho\Vert I/2^n)=c,
\]
所以 S(Q_S)≥|S|-c；同时 S(Q_S^c)≤n-|S|。若 R 完整纯化，则
\[
I(R:Q_S)=S(\rho)+S(Q_S)-S(Q_S^c)
\in[2|S|-2c,\,2|S|].
\tag{A5.3}
\]
下端可以为负，不会被当作负互信息；线性平均仍合法。因此
\[
2rn-2c\le I(R:G)\le2rn.
\tag{A5.4}
\]
为不依赖未检查的 Round14 证明，重述完整环境界。对 υ=I/2^n，物理 Pauli 正交性给 Φυ=υ、Φ^cυ=diag w；任意 ρ 的环境对角仍 w。于是
\[
D_B=n-S(B)\in[0,c],\qquad D_E=H(w)-S(E)\in[0,c],
\]
\[
I(R:E)=H(w)-c-D_E+D_B\in[H(w)-2c,H(w)].
\tag{A5.5}
\]
对 iid H(w)=nh_4(p)，相减 A5.4-A5.5 得
\[
\boxed{\left|I(R:E^n)-I(R:G)-n\bigl[h_4(p)-2r\bigr]\right|\le2c.}
\tag{A5.6}
\]
取实际 Ω_n，c=c_n=n-log d_n≤log[(n+1)(n/2+1)]=O(log n)，所以
\[
\boxed{\frac{I(R:E^n)-I(R:G)}n
\longrightarrow h_4(p)-\frac{8p}{3}>0\qquad(0<p<1/4).}
\tag{A5.7}
\]
严格正性无需数值：f(p)=h_4(p)-8p/3 在 [0,3/4] 严格凹，f(0)=f(3/4)=0，故内区 f(p)>0。任何紧区间 I⊂(0,1/4) 上 inf_If>0，误差 A5.6 显式统一。

因此，一个完全合法、成功率已最优的“完美子集提取”处理，仍在高熵 singlet family 上丢失线性参考互信息。全支撑代数/PPT 与精确可恢复子集不能独自替代真实加权量。Ω_n 本身已知不是渐近原最优，这个结果仅排除该处理在全输入域的 o(n) 信息损失，并不排除专门覆盖近最优输入的控制。

## A6．连接两克隆分解的一个可量化边界（依赖明确的文献恢复定理）

以下 A6.1 是 B/root 的同一真实环境酉拆分，须由主控最终独立核验后接入：
\[
E\cong F_1F_2,\quad\operatorname{Tr}_{F_2}\mathcal N_p^c=\mathcal N_{f(p)},
\quad f(p)=\frac34-\frac p2-\frac12\sqrt{3p(1-p)}.
\tag{A6.1}
\]
若 p≤p_EB=(2-sqrt3)/4，则 f(p)≥1/2，qubit depolarizing N_f 是 entanglement breaking。一个自包含的 EB 充分性证明：其 Bloch 系数 λ=1-4f/3 在 [0,1/3]。λ=1/3 的通道通过均匀选择 x,y,z 轴、测量该 Pauli 并准备同一个本征态实现；与 T 凸混合覆盖 λ∈[0,1/3]。代入 f 即得上述 p 区间。

对 Ω_4 输入，R 维数二。全实际环境态 ω_RE 满足 N(ω)≥r³/2，因为三碎片部分迹的负性不大于全体负性。记
\[
\kappa=I(R:F_2^{\otimes4}\mid F_1^{\otimes4})_\omega.
\tag{A6.2}
\]
Fawzi-Renner 恢复定理给某 CPTP map T:F1^4\ensuremath{\to}F1^4F2^4，使根保真度 F(ω,Tω_RF1)≥2^-κ/2。由于 ω_RF1 可分且恢复只作用环境，σ=Tω_RF1 仍可分。对 R 维数二，部分转置的诱导迹范数不超过二，故
\[
2\mathfrak N(\omega)
=\|\omega^{T_R}\|_1-\|\sigma^{T_R}\|_1
\le\|(\omega-\sigma)^{T_R}\|_1\le2\|\omega-\sigma\|_1.
\tag{A6.3}
\]
因此 T(ω,σ)=||ω-σ||_1/2≥r³/4。Fuchs-van de Graaf 上界 T≤sqrt(1-F²) 给
\[
2^{-\kappa}\le F(\omega,\sigma)^2\le1-r^6/16,
\]
\[
\boxed{\kappa\ge-\log(1-r^6/16)>0.}
\tag{A6.4}
\]
对 τ=Ω_4^⊗M⊂A_(4M)（全参考 R=R_1…R_M）通道与态为积，CMI 精确相加，遂
\[
\kappa_{4M}\ge M[-\log(1-r^6/16)].
\tag{A6.5}
\]
这是合法高秩 family 上指定 discard 缺陷的广延下界。它不是近最优序列，也不是原目标所需的有符号抵消；丢弃缺陷不必小，可能必须由其他项共同支付。A6 的用途是防止把两克隆分解中某个量子辅助系统默默当作次线性损失。

A6.3 所用迹范数常数也可独立验证。对秩一算子 |u\ensuremath{\rangle}\ensuremath{\langle}v|，分别作 Schmidt 分解，部分转置后用三角不等式得
\[
\|(|u\rangle\langle v|)^{T_R}\|_1
\le\Big(\sum_i\sqrt{\lambda_i(u)}\Big)\Big(\sum_j\sqrt{\lambda_j(v)}\Big)
\le d_R\|u\|\|v\|.
\]
再对任意 X 的奇异值分解逐项相加，即得 ||X^T_R||_1≤d_R||X||_1。这里始终取 Ω4 最小完整逻辑参考 d_R=2，不取巨大但冗余的物理参考维数。

## A8．不只“需要量子记忆”：实际 family 的固定误差记忆下界

本节比 NPT 型别给出更强的有效结论，但清楚限定任务：**从保留的经典-量子记忆重建过去完整 R:E 联合态**。它不声称容量 converse 必须采用该模拟，也不要求信息不等式压缩辅助维数。

取任意 M≥1，合法输入 τ=Ω4^⊗M⊂A_(4M)，完整参考为 M 个逻辑 qubit。每块保留三个真实环境碎片，将第四个环境及全部 Bob 系统取迹。记结果 ρ_M。各块乘积，按 A3-A4，每块环境可独立施行本地仪器：以
\[
s=r^3=(4p/3)^3
\tag{A8.1}
\]
的输入无关概率提取一对与其 R qubit 精确最大纠缠的 qubit；失败可全部丢弃。把环境旗标告知参考端，以便参考端也丢弃失败的对应 R qubit。成功对数因此 K~Bin(M,s)。这里环境\ensuremath{\to}参考的经典通信只是构造 trace-distance 见证的数学处理，不是向原单向通信协议偷偷添加反向资源。

设一候选近似态 σ_M 可通过某个任意大的经典寄存器 C 和至多 D=2^q 维量子记忆 Z 重建。即对某 cq 态 χ 与环境解码通道 D_dec，有
\[
\chi_{RCZ}=\sum_c p_c|c\rangle\langle c|_C\otimes\chi^c_{RZ},
\quad\dim Z\le D,
\quad\sigma_M=(\operatorname{id}_R\otimes\mathcal D_{\rm dec})(\chi_{RCZ}).
\tag{A8.2}
\]
每个 χ^c 的任意纯态分解中 Schmidt rank≤D，因为 Z 维数至多 D。把 c 的混合与这些纯态分解合并，证明 χ 的 Schmidt number≤D。任何局部 Kraus 算子不能增加纯态 Schmidt rank，故解码和任何 LOCC 仪器的每个非零分支仍有 Schmidt number≤D。任意经典寄存器规模不改变这个结论。

对 Schmidt number≤D 的归一化态 ξ 位于 d×d 空间，最大纠缠重叠满足
\[
\langle\Phi_d|\xi|\Phi_d\rangle\le\min\{1,D/d\}.
\tag{A8.3}
\]
纯态证明：将 |ψ\ensuremath{\rangle} 系数写为矩阵 A，rank A≤D、||A||_2=1，则 |\ensuremath{\langle}Φ_d|ψ\ensuremath{\rangle}|²=d^-1|TrA|²≤d^-1||A||_1²≤D/d；混合态由线性性。Schmidt-number 的定义和 LOCC 单调性是 Terhal-Horodecki quant-ph/9911117 的标准结构，本节完整给出需要的证明，不使用“Schmidt number 张量积严格乘法”这种一般不正确的假设。

固定 α∈(0,1)，令 k0=floor((1-α)sM)。对任意输入态施行上述同一个 LOCC 仪器；若产生 K<k0 个成功旗标则拒绝，否则在余下的 K 对系统上测量最大纠缠投影 Φ_(2^K)。这定义了原 R:E 空间的一个合法二元量子检验 T（最终投影无需 LOCC 实现；trace-distance 对任意检验都适用）。对真实 ρ_M，成功支始终是精确 Bell 对，因此
\[
\operatorname{Tr}(T\rho_M)=\Pr\{K\ge k0\}
\ge1-\exp(-\alpha^2sM/2).
\tag{A8.4}
\]
对 σ_M，成功旗标分布未必二项式；完全不作这种假设。每个 K≥k0 分支的剩余态仍有 Schmidt number≤D，A8.3 给条件接受概率≤D/2^K≤D/2^k0。把所有分支概率相加至多一，故
\[
\operatorname{Tr}(T\sigma_M)\le2^{q-k0}.
\tag{A8.5}
\]
二元检验的变分迹距离公式遂给
\[
\boxed{\frac12\|\rho_M-\sigma_M\|_1
\ge1-e^{-\alpha^2sM/2}-2^{q-\lfloor(1-\alpha)sM\rfloor}.}
\tag{A8.6}
\]
若右端为负则仅是无效的松下界。特别 α=1/2 得显式有限 M 式
\[
\frac12\|\rho_M-\sigma_M\|_1
\ge1-e^{-sM/8}-2^{q-\lfloor sM/2\rfloor}.
\tag{A8.7}
\]
因此任意 q=o(M) 的这样的模拟，迹距离趋于其最大值一，而不仅是无法做到精确模拟。若某固定 ε<1 满足半迹距离≤ε，则
\[
q\ge\lfloor(1-\alpha)sM\rfloor+
\log\bigl(1-\varepsilon-e^{-\alpha^2sM/2}\bigr)
\tag{A8.8}
\]
在括号为正的 M 上成立。令 M\ensuremath{\to}∞ 后再 α↓0，
\[
\boxed{\liminf_{M\to\infty}\frac{q}{M}\ge s,
\qquad\liminf\frac{q}{4M}\ge\frac14(4p/3)^3.}
\tag{A8.9}
\]
Chernoff 常数也可从头验证：令 μ=sM，取 t=-ln(1-α)>0，Markov 和 1-s+se^-t≤exp[s(e^-t-1)] 给
\[
\Pr(K\le(1-\alpha)\mu)
\le\exp\{-\mu[\alpha+(1-\alpha)\ln(1-\alpha)]\}
\le e^{-\alpha^2\mu/2}.
\]
最后一步因为 g(α)=α+(1-α)ln(1-α)-α²/2 满足 g(0)=0、g'(α)=-ln(1-α)-α≥0。

全正权重极弱时 A8.9 的系数小但严格正；紧区间 I⊂(0,1/4) 上 s 有正的统一下界，所以这是 n 有效的全 family 结论。若 reduction 只需保留一个有符号目标的可控界，而无需重建过去联合态，A8 不适用；若只需覆盖原 nearmax，也需另证该 family 在适用类，不能直接套用。我们实际获得的是：经典历史可以任意大，仍不能免费移除普适状态模拟中的广延量子记忆。

## A9．主控新增 nearmax 正结果如何限制上述解释的用途

这里显式依赖历史操作归约 a_n/n\ensuremath{\to}Q(N_p)，本分支未重新证明这条归约。标准 coherent-information 可达性与容量 tensor-power 性质给任意合法 n-site 输入
\[
I_c(\tau,K_{n,p})\le nQ(p).
\tag{A9.1}
\]
令 Δ_n=nQ(p)-a_n≥0。如果 t(τ)≥a_n-ε，则由 t=Ic-ℓ、ℓ=I(R:E)≥0，
\[
0\le\ell(\tau)=I_c-t\le\Delta_n+\varepsilon,
\quad a_n-\varepsilon\le S(\tau)=t+2\ell\le2nQ(p)-a_n+\varepsilon.
\tag{A9.2}
\]
若 ε=o(n)，继承极限给
\[
\boxed{\ell(\tau_n)/n\to0,\qquad I_c(\tau_n)/n\to Q(p),\qquad S(\tau_n)/n\to Q(p).}
\tag{A9.3}
\]
两克隆拆分的 discard CMI 介于零与 ℓ_p 之间，因此在这类真正原 nearmax 上也为 o(n)。这说明 A5/A6 的 extensive family 不能当作 nearmax 闭合的反例；它们暴露的是普适全状态处理的代价。Δ_n 含未知 Q，且没有有效收敛速度，所以 A9.2 不是缺失的显式多尺度尾，也不是新容量数值界。

还有一个直接但有解释力的区分。A5.5 给
\[
I_c(\tau,K_{n,p})=n[1-h_4(p)]+D_E-D_B.
\tag{A9.4}
\]
故真正 nearmax 满足
\[
\boxed{(D_E-D_B)/n\to Q(p)-[1-h_4(p)].}
\tag{A9.5}
\]
若实际容量超过 hashing 值，增加的 rate 要由这种相对熵收缩差提供；与此同时参考泄漏率仍为零。D_E 衡量环境相对物理最大混合输入所显示的、由固定输入谱/子空间选择产生的结构，不是 I(R:E)。环境可能辨认大家事先知道的码子空间结构，却几乎辨认不了其中逻辑参考。把全部环境相干一概当作有害泄漏会误判这一点。A9.4 是已证恒等式的重新组织，不靠重新命名就解出了未知优化；真正需要的新不等式仍须限制多大输入熵率能够保持真实加权参考泄漏率为零。

## A10．反事实：保持输入并匹配噪声熵，量子环境记忆仍能完全消失

这不是改变研究目标，而是对机制做外部检验。将物理噪声替换成相位翻转
\[
\mathcal Z_z(X)=(1-z)X+zZXZ,\qquad0<z<1/2.
\tag{A10.1}
\]
其规范互补在 E=span{|I\ensuremath{\rangle},|Z\ensuremath{\rangle}} 为
\[
\mathcal Z_z^c(\rho)=
\begin{pmatrix}1-z&\sqrt{z(1-z)}\operatorname{Tr}(Z\rho)\\
\sqrt{z(1-z)}\operatorname{Tr}(Z\rho)&z\end{pmatrix}
=\sum_{b=0}^1\langle b|\rho|b\rangle|e_b\rangle\langle e_b|,
\]
\[
|e_b\rangle=\sqrt{1-z}|I\rangle+(-1)^b\sqrt z|Z\rangle.
\tag{A10.2}
\]
所以它是显式测量-准备通道，任何 R 输入都会给可分 R:E。k 点张量乘积仍是测量计算基字符串后准备 ⊗_i|e_(b_i)\ensuremath{\rangle}，因而所有 k、所有完整参考输出均可分。特别保持同一 Ω4 或 Ω_n，三碎片乃至全环境均无 R:E 的 NPT；A4 的三点量子边界消失。

若 0<h4(p)<1，存在唯一 z∈(0,1/2) 使 h2(z)=h4(p)，因为 h2 在该区间严格递增且端点值为零、一。于是这两个真实噪声模型具有相同的单点经典错误熵；对 singlet 的单点物理输入同为 I/2，所有单点 R:E 仍零相关。但 depolarizing 的三个环境碎片有 A4 的严格 NPT，dephasing 的任意环境集合始终可分。

这一干预验证了预测的限制：量子 multiplicity 是可供环境传递的信息载体，但环境是否能取得这种非交换信息，还取决于真实错误结构，单点噪声熵与低阶零泄漏都不足以判断。A2 的全正权重可逆滤波在相位翻转时失效（有两个权重严格零，F逆不存在）；A3 的 full physical input 完美 herald 最佳率恰为零，与 EB 完全一致。这个零率结论不排除针对某个固定经典子集或特定已知态的成功任务。

## A11．整套子集通道的精确中间量子维数，而非只举三个点

为了使“同一种 reduction 结构”有精确定义，考虑实际子集互补通道 Γ_(n,S):A_n\ensuremath{\to}E_S。允许任意经典寄存器 J、一个共同的 D 维量子寄存器 Z，以及两条固定 CPTP 通道
\[
A_n\xrightarrow{\ \mathcal A\ }\bigoplus_jZ\xrightarrow{\ \mathcal D\ }E_S,
\quad\Gamma_{n,S}=\mathcal D\circ\mathcal A,
\tag{A11.1}
\]
其中中间输出对 J 为经典。这里编码器作用于原逻辑输入；**不声称能先得到 E_S 再确定性压缩到 JZ 并复原**。若要求后一更严格的压缩任务，本节下界仍适用，上界未证明。

设 k=|S|，J_(n,k)={j:m_(k,j)>0 且 m_(n-k,j)>0}。对任意全正实际 Pauli 权重，最小维数恰为
\[
\boxed{D_{\min}(n,k)=\max_{j\in J_{n,k}}m_{k,j}.}
\tag{A11.2}
\]
上界：singlet 分割给 A_n≅⊕_j M_(k,j)⊗M_(n-k,j)。在这个逻辑分解中测 j、迹掉右重数，把保留左重数等距嵌入共同 Z，构成 \(\mathcal A\)。对任意完整参考，保留状态为 ⊕_jX^j_RM。解码准备 I_Hj/(2j+1)，恢复物理 Q_S 的 Schur 坐标，再施加原真实互补 (N_p^c)^⊗k，便得到 A0.3 原态，故 D=maxm 可行。这不需知道输入谱、码空间选择或未知最优输入。

下界：对逻辑 Ω_n 的完整最大纠缠参考输入，按 A4.8-A4.10 的同一推导，ρ_RQ_S 的 j 块包含 m_(k,j) 维的最大纠缠态，另张量载体最大混合和右参考固定边缘。可在 Q_S 和 R 上局部选取 j 并迹掉无关系统，得到这份最大纠缠态；所以 Schmidt number≥m_(k,j)。反向将每块固定边缘分解为纯态，最大纠缠的 Schmidt rank 正是 m_(k,j)，混合所有 j 给上界，遂
\[
\operatorname{SN}(\rho_{RQ_S}^{\Omega_n})=\max_{j\in J_{n,k}}m_{k,j}.
\tag{A11.3}
\]
可逆局部滤波保持 Schmidt number（正向、逆向各缩放为合法非零概率滤波）；张量 I_C/d 与局部迹掉 C 不改变它。A2 给
\[
\operatorname{SN}(\rho_{RE_S}^{\Omega_n})=\operatorname{SN}(\rho_{RQ_S}^{\Omega_n}).
\tag{A11.4}
\]
任何 A11.1 的中间 cq 态都有 Schmidt number≤D，解码不能增加，故 D 不得小于 A11.3。这证明匹配上下界，不依赖错误地假定 Schmidt number 对张量幂乘法。

当 k≤n/2，所有 k-site j 均有右伙伴，且
\[
2^k=\sum_j(2j+1)m_{k,j}
\le D_{\min}(n,k)\sum_j(2j+1)
\le D_{\min}(n,k)(k+2)^2.
\tag{A11.5}
\]
所以精确表示所需量子 qubit 数至少 k-2log(k+2)，只比原 k 个物理 qubit 省 O(log k)；经典寄存器不限也不改变这个下界。k=1,2,3 时依次 D_min=1,1,2，正好恢复单点无信息、两点可用经典分支、三点首次需要量子重数的现象。k=n 时只剩 j=0，D_min=d_n；任意正噪声强度都不能降低这个精确中间维数，尽管实际量子容量会下降。类型/精确维数因而必须与权重和误差强度分开研究。A8 给了一个额外的固定误差下界，但未声称 A11 的精确常数在固定误差下仍然最优。

## A7．对最终目标能说什么

严格新增理解是：全正 Pauli 噪声不改变参考/环境的可分与 PPT 类型，却通过可逆但病态的权重滤波改变强度；singlet 使前两点只有经典 sector，而第三点起保留量子 multiplicity；最自然的完美子集提取可以合法实施且成功率最佳，但全输入域上的信息损失线性。因此后续应控制真实权重下这些相关的强度及其与局部优化补偿的关系，而非仅证明代数不变或给出精确字典。

未证明：上述结构对所有原 nearmax 的紧强度不等式、有效多尺度物理尾、最终 tight sup m/n。A2/A4 不排除允许任意量子辅助的统一 converse；A5/A6 不排除原 nearmax 上有用的 reduction。正是这些范围把可检查机制与希望闭合的大命题区分开。


\clearpage

# C: same second-moment noise response, different reference leakage

All information quantities are in bits. We study the original iid Pauli channel, not a flagged replacement. The finite parameter used for an exact existence certificate is p0=1/16, not p=1/5. Analytical structural statements hold over their stated full parameter ranges. No final tight-rate improvement is claimed.

## C1. Definitions and exact physical singlet states

For one physical qubit,
\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_a X\sigma_a,
\qquad \lambda=1-\frac{4p}{3}.
\tag{C1}
\]
Thus N_p(I)=I and N_p(sigma_a)=lambda sigma_a. A Pauli string of weight w is an eigenoperator of N_p tensor n with eigenvalue lambda^w.

Let a,b be the following orthonormal total-spin-zero four-qubit states:
\[
\begin{aligned}
|a\rangle&=\frac{|0101\rangle-|0110\rangle-|1001\rangle+|1010\rangle}{2},\\
|b\rangle&=\frac{2|0011\rangle+2|1100\rangle-|0101\rangle-|0110\rangle-|1001\rangle-|1010\rangle}{\sqrt{12}}.
\end{aligned}
\tag{C2}
\]
The first is the product of two singlets; the second couples two spin-one triplets to total spin zero. Direct normalization gives <a|a>=<b|b>=1, <a|b>=0. Equivalently sum_j sigma_j^mu annihilates both for mu=x,y,z. Set V_4|0>=a, V_4|1>=b. This is the complete A_4=M_(4,0), of dimension two.

For alpha=x,y,z and 0<r<1 define
\[
\tau_\alpha(r)=\frac{I_2+r\sigma_\alpha}{2},\qquad
\rho_\alpha(r)=V_4\tau_\alpha(r)V_4^\dagger
=\frac{\Pi_0}{2}+\frac r2 O_\alpha,
\quad O_\alpha=V_4\sigma_\alpha V_4^\dagger.
\tag{C3}
\]
All three have the same nonzero spectrum {(1+r)/2,(1-r)/2}; they differ only by a lawful logical unitary. All one-physical-qubit marginals are I_2/2 because the entire input support is a singlet. We do not claim all two-site marginals agree.

The score and genuine leakage are
\[
t(\tau)=2S(B)-2S(E)-S(\tau),\qquad
I(R:E)=S(\tau)+S(E)-S(B),
\tag{C4}
\]
where R is a full purification. In the certificate E entropy is computed as S(RB), exactly, using purity of the complete RBE dilation. No environment degree of freedom is discarded.

## C2. The physical distinction between logical directions

Write
\[
h_{ij}=\sum_{a=x,y,z}\sigma_i^a\sigma_j^a,
\quad
D_{ijk}=\sum_{a,b,c}\epsilon_{abc}\sigma_i^a\sigma_j^b\sigma_k^c,
\quad
T=h_{12}h_{34}+h_{13}h_{24}+h_{14}h_{23}.
\tag{C5}
\]
All products in T act on disjoint pairs. The complete singlet projector is
\[
\Pi_0=\frac{3I-\sum_{i<j}h_{ij}+T}{24}.
\tag{C6}
\]
One verification uses the three dimer projectors: P_(ij)=(I-h_ij)/4 and
sum_(three pairings) P_(ij)P_(kl)=3Pi_0/2. Expanding this equality gives C6. Alternatively C6 equals (J^2-2I)(J^2-6I)/12 and is an orthogonal rank-two projector annihilated by the total spin.

Direct substitution of C2 gives
\[
\begin{aligned}
O_x^{(2)}&=\frac{-h_{13}+h_{14}+h_{23}-h_{24}}{8\sqrt3},\\
O_x^{(4)}&=\frac{h_{13}h_{24}-h_{14}h_{23}}{8\sqrt3},\\
O_z^{(2)}&=\frac{-2(h_{12}+h_{34})+h_{13}+h_{14}+h_{23}+h_{24}}{24},\\
O_z^{(4)}&=\frac{2h_{12}h_{34}-h_{13}h_{24}-h_{14}h_{23}}{24},\\
O_y&=\frac{D_{123}-D_{124}+D_{134}-D_{234}}{8\sqrt3}.
\end{aligned}
\tag{C7}
\]
Here O_x=O_x^(2)+O_x^(4), O_z=O_z^(2)+O_z^(4); the superscript denotes exact Pauli weight. Hilbert-Schmidt orthogonality of different Pauli words gives
\[
\operatorname{Tr}(O_x^{(2)})^2=\operatorname{Tr}(O_z^{(2)})^2
=\operatorname{Tr}(O_x^{(4)})^2=\operatorname{Tr}(O_z^{(4)})^2=1,
\quad\operatorname{Tr}O_y^2=2.
\tag{C8}
\]
The baseline Pi_0/2 is orthogonal, weight by weight, to each O_alpha. For example its weight-two component is -(sum h_ij)/48, whose pairing with O_z^(2) vanishes because -2-2+1+1+1+1=0. The corresponding sum for O_x^(2) is -1+1+1-1=0. The weight-four statement follows by the same Pauli expansion, or permutation symmetry within the real two-dimensional exchange representation.

Hence a precise full-p response prediction is
\[
\Phi_p(O_y)=\lambda^3O_y,\qquad
\Phi_p(O_{x,z})=\lambda^2O_{x,z}^{(2)}+\lambda^4O_{x,z}^{(4)},
\quad \Phi_p=\mathcal N_p^{\otimes4}.
\tag{C9}
\]
For all 0<p<3/4 and 0<r<1,
\[
\operatorname{Tr}B_z^2-\operatorname{Tr}B_y^2
=\frac{r^2}{4}\lambda^4(1-\lambda^2)^2>0.
\tag{C10}
\]
This distinction is physical Pauli degree (exchange versus chirality), not an input-spectrum effect. It does not by itself fix the sign of a von Neumann leakage difference, since Bob and the complete environment both change.

## C3. A stronger discrimination: x and z have all ordinary quadratic enumerators equal

For any n-qubit density matrix rho define the ordinary weight enumerator
\[
A_w(\rho)=\sum_{|P|=w}|\operatorname{Tr}(\rho P)|^2,
\qquad A_\rho(z)=\sum_{w=0}^n A_w(\rho)z^w.
\tag{C11}
\]
This is the unnormalized Rains/Shor-Laflamme A enumerator, evaluated at the operator pair (rho,rho). C6-C8 give the exact profiles
\[
\begin{array}{c|ccccc}
 &A_0&A_1&A_2&A_3&A_4\\\hline
\rho_x(r),\rho_z(r)&1&0&2+4r^2&0&5+4r^2\\
\rho_y(r)&1&0&2&8r^2&5.
\end{array}
\tag{C12}
\]
For example A_w=16 Tr[(rho^(w))^2]; the baseline squared norms are 1/16,1/8,5/16 at weights 0,2,4. Adding rO_x/2 or rO_z/2 adds r^2/4 at both weights 2 and 4 and has no cross term. At r=1/2,
\[
\boxed{A_{\rho_x}(z)=A_{\rho_z}(z)=1+3z^2+6z^4.}
\tag{C13}
\]

The other ordinary quadratic enumerator is
\[
B_w(\rho)=\sum_{|P|=w}\operatorname{Tr}(\rho P\rho P).
\tag{C14}
\]
It also agrees for x,z. A self-contained proof is useful. Expand rho=2^(-n)sum_Q r_Q Q. Conjugating Q by P contributes a sign s(P,Q). Orthogonality gives
\[
\operatorname{Tr}(\rho P\rho P)=2^{-n}\sum_Q r_Q^2s(P,Q).
\]
At a site with Q=I, summing P weighted by x for identity and y otherwise gives x+3y; at a nonidentity site it gives x-y. Consequently
\[
B_\rho(x,y)=2^{-n}A_\rho(x+3y,x-y).
\tag{C15}
\]
Thus equality of A implies equality of B. This is the ordinary MacWilliams relation for arbitrary operators; it does not require a flat code projector. Position/axis-resolved complete enumerators, higher traces and the full compressed error matrices are not asserted equal.

## C4. The entire Bob and environment purity curves coincide

First Pauli orthogonality and C1 imply, for any input rho,
\[
\operatorname{Tr}[\mathcal N_p^{\otimes n}(\rho)]^2
=2^{-n}\sum_w A_w(\rho)\lambda^{2w}.
\tag{C16}
\]
For x,z this is the same function of p:
\[
\boxed{\operatorname{Tr}B_x^2=\operatorname{Tr}B_z^2
=\frac{1+(2+4r^2)\lambda^4+(5+4r^2)\lambda^8}{16}.}
\tag{C17}
\]

For the actual full Pauli complement, with w_P the physical iid error probabilities,
\[
(E_\rho)_{PQ}=\sqrt{w_Pw_Q}\operatorname{Tr}(\rho Q^\dagger P),
\]
and therefore
\[
\operatorname{Tr}E_\rho^2
=\sum_{P,Q}w_Pw_Q|\operatorname{Tr}(\rho Q^\dagger P)|^2.
\tag{C18}
\]
Ignore only irrelevant Pauli phases in labeling Q^dagger P. On one site the difference error is identity with probability
\[
a=(1-p)^2+p^2/3,
\]
and each specified nonidentity Pauli with probability
\[
b=2p(1-p)/3+2p^2/9.
\tag{C19}
\]
The differences remain iid. Equation C18 becomes
\[
\operatorname{Tr}E_\rho^2=\sum_w A_w(\rho)a^{n-w}b^w.
\tag{C20}
\]
Thus the genuine environment, retaining the full reference purification, has
\[
\boxed{\operatorname{Tr}E_x^2=\operatorname{Tr}E_z^2
=a^4+(2+4r^2)a^2b^2+(5+4r^2)b^4.}
\tag{C21}
\]
In particular the two whole receiver/environment Rényi-two noise-response curves agree for every physical p, not only at the finite certification point. Their equality does not determine the von Neumann entropy difference.

## C5. Output total-spin probabilities contain no input-orientation information

For general even n, let Pi_J be the projector onto total output spin J, and let U_pi denote a physical permutation. The actual iid channel commutes with every permutation, and Pi_J commutes with every permutation. Hence
\[
X_J=V_n^\dagger(\mathcal N_p^{\otimes n})^\dagger(\Pi_J)V_n
\]
commutes with the irreducible S_n representation (n/2,n/2) on the entire A_n. Schur's lemma gives X_J=q_J(n,p) I_(A_n). It follows that
\[
\boxed{\Pr_\tau(J)=\operatorname{Tr}[\Pi_J K_{n,p}(\tau)]=q_J(n,p)
\quad\text{for every lawful }\tau.}
\tag{C22}
\]
This does not say conditional multiplicity states are equal. On the contrary, the conditional multiplicity states carry the input dependence. In the four-spin p0=1/16 certificate,
\[
(q_0,q_1,q_2)=\frac1{331776}(257578,71553,2645).
\tag{C23}
\]
The carrier distributions match not as an accidental feature of two chosen inputs, but for the entire singlet input domain.

## C6. Exact physical entropy calculation and finite certificate

Take r=1/2 and p0=1/16. The reference has dimension two. Convenient full purifications are
\[
\begin{aligned}
|\psi_z\rangle&=\frac{\sqrt3}{2}|0\rangle_R|a\rangle+\frac12|1\rangle_R|b\rangle,\\
|\psi_x\rangle&=\frac{\sqrt3}{2}|0\rangle_R\frac{|a\rangle+|b\rangle}{\sqrt2}
+\frac12|1\rangle_R\frac{|a\rangle-|b\rangle}{\sqrt2},\\
|\psi_y\rangle&=\frac{\sqrt3}{2}|0\rangle_R\frac{|a\rangle+i|b\rangle}{\sqrt2}
+\frac12|1\rangle_R\frac{|a\rangle-i|b\rangle}{\sqrt2}.
\end{aligned}
\tag{C24}
\]
Apply the real physical N_p on each of the four B sites, leaving R unchanged. With q=2p/3 the exact entry update at a bit position j is
\[
M'_{uv}=\begin{cases}
(1-q)M_{uv}+qM_{u\oplus2^j,v\oplus2^j},&u_j=v_j,\\
(1-2q)M_{uv},&u_j\ne v_j.
\end{cases}
\tag{C25}
\]
It works for both B and RB because the reference bit is never flipped. All entries lie in Q(sqrt3,i); no square root of two remains after the outer product.

SU(2) invariance block diagonalizes the receiver as spin 0/1/2 carriers with multiplicities 2,3,1. The RB state is invariant only on B, so the corresponding multiplicity block sizes are 4,6,2. One can recover each block from the physical magnetization-zero basis of six bit strings (Hamming weight two), without an irrational Clebsch-Gordan basis. Let J_+ map that basis to weight-one strings, with a unit entry exactly when one bit is flipped. Then
\[
J^2=J_+^TJ_+,\quad
P_0=(J^2-2I)(J^2-6I)/12,\quad
P_1=-J^2(J^2-6I)/8,\quad
P_2=J^2(J^2-2I)/24.
\tag{C26}
\]
Take rational independent columns C_J of P_J and L_J=(C_J^TC_J)^(-1)C_J^T. For an invariant block M, L_J M C_J is similar to its true orthonormal-basis block; C_J(L_J M C_J)=M C_J certifies the invariant range. For RB replace C_J by I_R tensor C_J. Every eigenvalue from the J block occurs with carrier multiplicity 2J+1 in the physical matrix.

The exact resulting factor polynomials, with all multiplicities, are in `exact_four_spectra.json`. For clarity, the x/z spin-zero and spin-two RB factors agree; their distinction lies in the spin-one multiplicity spectrum. The x spin-one receiver block has factors
\[
(995328x-23851)
(990677827584x^2-47479136256x+475929133),
\tag{C27}
\]
whereas the z block has
\[
(995328x-12719)(995328x-29417)^2.
\tag{C28}
\]
These expressions denote products; overall leading constants do not affect roots. The x spin-one RB block has the factors
\[
\begin{aligned}
&1761205026816x^2-42203676672x+24394835,\\
&3101843146481947279097856x^4-148658655009687107272704x^3\\
&\qquad+1576077556856748244992x^2-2059103457613578240x+595107974677225.
\end{aligned}
\tag{C29}
\]
The z spin-one RB factors are
\[
\begin{aligned}
&(442368x-529)(3981312x-46115)\\
&\quad\times(1761205026816x^2-52052557824x+24394835)^2.
\end{aligned}
\tag{C30}
\]
Each of these spin-one roots has an additional physical carrier multiplicity three. The data file supplies the remaining factors rather than omitting them from the entropy.

There are two independent exact replays, both using only the Python standard library:

1. `verify_exact_four.py` rebuilds C24-C26 using an explicit Q(sqrt3,i) field, applies C25, verifies carrier invariant ranges, computes all 18 characteristic polynomials by the Faddeev recurrence, and compares them with the factors. It also recomputes all Pauli A_w coefficients exactly. PASS.
2. `certify_four_entropy.py` isolates every root with rational square-root brackets or a rational Sturm chain. It then bounds logarithms using, for 1<=z<=2 and u=(z-1)/(z+1),
\[
\ln z=2\sum_{j=0}^{N-1}\frac{u^{2j+1}}{2j+1}+R_N,
\qquad0\le R_N\le\frac{2u^{2N+1}}{(2N+1)(1-u^2)}.
\tag{C31}
\]
Scaling a rational argument by an exact power of two reduces it to [1,2]; ln2 is bounded by the same formula. The implementation uses N=48, interval arithmetic, and outward rational rounding. No floating logarithm or numerical eigensolver enters a certificate assertion. PASS.

The exact score intervals are
\[
\begin{array}{c|cc}
&\text{lower}&\text{upper}\\\hline
t_x&0.303591124247&0.303591124248\\
t_y&0.304052894204&0.304052894205\\
t_z&0.302873341368&0.302873341369
\end{array}
\tag{C32}
\]
Every displayed decimal endpoint is a terminating rational bound. Most importantly, direct interval evaluation of the differences gives
\[
\boxed{0.000717782879<t_x-t_z<0.000717782880,}
\tag{C33}
\]
\[
0.001179552836<t_y-t_z<0.001179552837.
\tag{C34}
\]
By the equal input entropies in C3,
\[
I(R:E)_z-I(R:E)_x=(t_x-t_z)/2>0.
\tag{C35}
\]
All three inputs have strictly positive score greater than 3/10. This avoids pure-input zero-score trivialities, but does not prove any is near optimal. The optional SymPy 1.14 generator `exact_four.py` is convenience only; it is not needed by either exact replay.

## C7. A finite difference becomes a universal all-blocklength obstruction

For a positive integer ell, tensor products of singlets give a lawful isometry
\[
J_\ell:A_4^{\otimes\ell}\hookrightarrow A_{4\ell}.
\tag{C36}
\]
Define sigma_alpha,ell=J_ell tau_alpha(1/2)^(tensor ell) J_ell^dagger. These two inputs occupy the same lawful subspace, have the same full spectrum including zeros, and have nonzero eigenvalues that are products of ell factors 3/4 or 1/4. Their physical states are exactly rho_alpha^(tensor ell), not an arbitrary state outside A_(4ell).

The real channel and a product full purification factor across the ell four-spin blocks. Entropy additivity yields
\[
t_{K_{4\ell,p_0}}(\sigma_{x,\ell})-
t_{K_{4\ell,p_0}}(\sigma_{z,\ell})
=\ell\Delta,\qquad\Delta=t_x-t_z>0.
\tag{C37}
\]
Their ordinary Pauli enumerator is also exactly equal:
\[
A_{\rho_x^{\otimes\ell}}(z)=A_{\rho_z^{\otimes\ell}}(z)
=(1+3z^2+6z^4)^\ell.
\tag{C38}
\]
This follows by factoring Tr[(rho tensor eta)(P tensor Q)] and convolving weights. B enumerators agree by C15. The entire Bob and environment purity curves agree by C16 and C20; the total output-spin probabilities agree by C22. Each single-site physical/environment marginal agrees as well.

Let M_n(rho) contain any selection or all of the following retained data: the input spectrum, all ordinary A_w,B_w, all one-site marginals, all total-spin probabilities, and the whole pair of receiver/environment purity-versus-p curves. Let F_n be any deterministic function of this data. Then
\[
M_{4\ell}(\rho_x^{\otimes\ell})=M_{4\ell}(\rho_z^{\otimes\ell}).
\]
If F has uniform score reconstruction error epsilon_n, the triangle inequality gives
\[
\ell\Delta
\le |t_x^{(\ell)}-F_{4\ell}(M)|+|F_{4\ell}(M)-t_z^{(\ell)}|
\le2\epsilon_{4\ell}.
\]
Therefore
\[
\boxed{\sup_{\rho\text{ lawful}}|t_{K_{4\ell,p_0}}(\rho)-F_{4\ell}(M_{4\ell}(\rho))|
\ge\frac{\ell\Delta}{2},\qquad
\frac{\epsilon_{4\ell}}{4\ell}\ge\frac\Delta8>0.}
\tag{C39}
\]
The analogous leakage reconstruction error is at least ell Delta/4. If an interval based only on M is required to enclose every input score, its width must be at least ell Delta. This is a certified extensive failure of universal o(n) reconstruction from these data.

Scope is essential. C39 does not rule out a conservative upper bound depending on M, a proof restricted to certified nearmaximizers, or an inequality with extra nonquadratic structure/large quantum memory. The paired inputs are positive-score high-rank examples (rank 2^ell), not certified near optimal. No quantitative barrier for the optimized a_n or G_n follows from C39 alone. In a two-block application one may take two lawful A_(4ell) blocks; C36 concerns a single admissible singlet block and never replaces A_n tensor A_n by all A_(2n).

In fact the inherited operational limit and the standard hashing lower bound prove these particular product families are asymptotically linearly suboptimal. At p0=1/16, h_4(p0)<1/2, so R(p0)>1/2, whereas C32 gives t(sigma_alpha,ell)/(4ell)<0.077. Thus the asymptotic optimized deficit exceeds (1/2-0.077)n. This uses the inherited limit and gives no effective singlet blocklength threshold. It further clarifies why the global reconstruction counterexample is not an attack on a nearmax-only hypothesis.

## C8. Independent audit of the three-fragment multiplicity mechanism

The mechanism and response branches proposed the following general filter. We independently verify it here.

For a k-qubit physical subsystem Q, dimension d=2^k, let rho_RQ be arbitrary, with R of any dimension and not necessarily a purification of Q. For a full positive Pauli law w on d^2 Pauli strings, the canonical complement state satisfies
\[
[\rho_{RE}(w)]_{PQ}=\sqrt{w_Pw_Q}\operatorname{Tr}_Q[(I_R\otimes Q^\dagger P)\rho_{RQ}].
\tag{C40}
\]
For the uniform law u_P=1/d^2, define D_w=diag(d sqrt(w_P)). Then
\[
\rho_{RE}(w)=(I_R\otimes D_w)\rho_{RE}(u)(I_R\otimes D_w).
\tag{C41}
\]
At the uniform law Bob is completely depolarized. There exists a fixed environment unitary U, independent of rho, that identifies its Stinespring complement with
\[
\rho_{RE}(u)\simeq \rho_{RQ}\otimes I_d/d.
\tag{C42}
\]
For completeness, a dilation of the completely depolarizing channel is |psi>_Q -> |Phi_d>_(B,F) tensor |psi>_G. Its d^2 Kraus operators are matrix units divided by sqrt(d), while the uniform-Pauli dilation uses the Hilbert-Schmidt-orthonormal Pauli basis divided by d. A unitary basis change of these Kraus families gives C42. It is a change of environment coordinates, not disposal of an environment.

Because D_w is invertible and local on E, separability and PPT are equivalent before and after C41: positive congruence preserves positivity of the R partial transpose; applying a rescaled D_w^(-1) gives the converse. Both congruences can be scaled to CP trace-nonincreasing local filters. Thus
\[
\rho_{RE}(w)\text{ is separable/PPT/NPT}
\Longleftrightarrow
\rho_{RQ}\text{ has the same respective property}.
\tag{C43}
\]
This includes full reference correlations, not only the environment marginal.

The concrete physical filter
\[
F_w=\operatorname{diag}\sqrt{w_{\min}/w_P},\qquad F_w^\dagger F_w\le I,
\]
succeeds with input-independent probability
\[
s=d^2w_{\min},\qquad
(I_R\otimes F_w)\rho_{RE}(w)(I_R\otimes F_w)
=s\rho_{RE}(u).
\tag{C44}
\]
For iid N_p with 0<p<1/4, w_min=(p/3)^k, so s=(4p/3)^k. Let N denote negativity, N(X)=(||X^(T_R)||_1-TrX)/2 for a positive possibly subnormalized X. Completing F_w to a trace-preserving flagged local instrument and using trace-norm contractivity on the partial transpose gives
\[
\boxed{N(\rho_{RE}(w))\ge(4p/3)^kN(\rho_{RQ}).}
\tag{C45}
\]
No conditional success normalization is mistaken for unconditional gain: the probability s is explicitly paid. The exponential cost in k is precisely why this does not solve a fixed-density capacity converse.

## C9. Exact quantum onset and the complete-singlet three-site coefficient

For a global singlet input with full reference, the physical state on a k-site subset S obeys
\[
\rho_{RQ_S}=\bigoplus_j \frac{I_{2j+1}}{2j+1}\otimes X^{(j)}_{R M_{k,j}},
\tag{C46}
\]
because collective SU(2) acts trivially on the global singlet and hence its reduced joint reference state commutes with each local representation. For k=1 only j=1/2 with multiplicity one occurs; rho_RQ1=rho_R tensor I/2, giving I(R:E_1)=0. For k=2, j=0 and j=1 both have multiplicity one, so C46 is a classical j mixture of product R/carrier states and is separable. Applying the actual local complementary maps gives separable R:E_S for |S|<=2 at every lawful input.

For k=3 the j=1/2 multiplicity is two. With n=4 and Omega_4=I_(A4)/2, a local change of the three-spin Schur basis identifies
\[
\rho_{RQ_{123}}\simeq |\Phi_2\rangle\langle\Phi_2|_{R,M}\otimes I_2/2,
\qquad N(\rho_{RQ_{123}})=1/2.
\tag{C47}
\]
This follows directly by coupling the three-spin carrier to the fourth spin into the unique singlet, while the two-dimensional multiplicity remains perfectly entangled with R. C45 yields actual NPT at all p>0, even for the reduced physical environment on only three sites:
\[
N(R:E_{123})_{\Omega_4}\ge\tfrac12(4p/3)^3.
\tag{C48}
\]
The rest of the environment may be traced out in this test; local operations on the complementary physical sites do not change the RQ_S marginal. Thus three sites is the first possible entanglement-carrying environment fragment, not simply the first classical information-carrying fragment.

For the complete uniform Omega_n=I_(A_n)/d_n, d_n=Cat_(n/2), the exact physical three-site negativity can also be computed. Across the bipartition 3 | n-3,
\[
A_n\cong\bigoplus_{j=1/2,3/2}M_{3,j}\otimes M_{n-3,j},\quad
m_{3,1/2}=2,\quad m_{3,3/2}=1.
\]
The reference purification has orthogonal j and remaining-multiplicity sectors. In the j=1/2 branch it is maximally entangled with the local two-dimensional multiplicity, while the j=3/2 branch is separable. The branch probability is 2m_(n-3,1/2)/d_n, and a normalized two-dimensional maximally entangled pair has negativity 1/2. Therefore
\[
\boxed{N(\rho_{RQ_{123}})_{\Omega_n}
=\frac{m_{n-3,1/2}}{d_n}
=\frac{n+2}{4(n-1)}\longrightarrow\frac14.}
\tag{C49}
\]
To verify the last equality, write n=2m:
\[
m_{2m-3,1/2}=\binom{2m-3}{m-2}-\binom{2m-3}{m-3}
=\frac2m\binom{2m-3}{m-2},\quad
d_n=\frac1{m+1}\binom{2m}{m},
\]
whose ratio is (m+1)/(2(2m-1)). Thus for all even n>=4,
\[
\boxed{N(R:E_{123})_{\Omega_n}\ge (4p/3)^3\frac{n+2}{4(n-1)}
\ge\frac14(4p/3)^3.}
\tag{C50}
\]
This remains a fixed-fragment entanglement statement. It does not bound I(R:E^n) from below extensively on unknown nearoptimal inputs, and does not prove a complement quantum capacity or an optimized additivity gap.

## C10. Implications and explicit remaining gap

The finite singlet calculation becomes a full-size method obstruction because its product embedding preserves exactly the proposed retained data while the target separates linearly. Therefore a successful reduction needs either information beyond ordinary quadratic error geometry, a mechanism that quantitatively excludes these states from the class it studies, or an inequality that remains valid with the unresolved quantum multiplicity/reference structure still present.

The fragment result explains why scalar spin labels suffice at one and two physical sites and cease to describe all quantum correlations at three. It does not require that a future proof compress all quantum memory to a small classical history. A complete inequality uniform over an arbitrary auxiliary quantum system is still a possible route.

Neither C39 nor C50 is the missing final converse. The next missing bridge remains a relation, on the actual maximizing or rigorously containing class, between the lawful noise-response structure and a common-local comparison or a directly integrable entropy bound, with an effective sublinear/fusion budget. No such quantitative bridge is proved in this branch.

## C11. The obstruction persists on an explicit noise interval

The finite exact point is not an assertion that only one exceptional noise value fails. Use the all-input response inequality independently proved in D3 (and audited in `CROSS_AUDIT.md`): for every fixed physical L-qubit input,
\[
|t_p(\rho)-t_q(\rho)|\le2L|h_4(p)-h_4(q)|.
\tag{C51}
\]
It follows by the exact identity ell_p=H_p-c-D_E(p)+D_B(p), Bob's relative-entropy contraction, and the reverse environmental contraction supplied by a real sequential dilation. In this application L=4.

Let
\[
J=\left[\frac1{16}-2^{-18},\frac1{16}+2^{-18}\right].
\tag{C52}
\]
This interval is contained in [1/20,1/8]. On that larger interval,
\[
0<h_4'(p)=\log_2\frac{3(1-p)}p\le\log_2 57<6.
\tag{C53}
\]
For every p in J, equation C51 bounds the variation of the x/z difference by
\[
|\Delta(p)-\Delta(p_0)|\le16|h_4(p)-h_4(p_0)|
\le96\cdot2^{-18}=\frac3{8192}.
\tag{C54}
\]
Together with C33 this yields the rational bound
\[
\boxed{\Delta(p)>\frac{35}{100000}\quad\text{for every }p\in J.}
\tag{C55}
\]
Indeed 0.000717782879-3/8192>0.00035. Each score varies by at most 48*2^(-18)=3/16384, so C32 also gives t_x(p),t_z(p)>3/10 throughout J. All equality-of-retained-data claims hold for every p already. Consequently the product family and the extensive reconstruction obstruction C39 are uniform on this explicit compact interval, with Delta replaced by 35/100000. This is not a universal capacity statement over the whole project's noise range; it is an effective open-interval method obstruction.

## C12. The same paid filter gives actual mutual-information lower bounds

Complete C44 to a trace-preserving local instrument by adjoining the failure Kraus operator sqrt(I-F_w^dagger F_w), and retain its classical outcome Z. On success, change environment coordinates as in C42. The success R marginal is s rho_R, and the failure R marginal is (1-s)rho_R, because C44 is input independent as a completely positive map on the joint reference. Hence I(R:Z)=0. Mutual information for a classical flag and data processing give
\[
\begin{aligned}
I(R:E(w))&\ge I(R:ZE')\\
&=I(R:Z)+sI(R:E'\mid Z=\mathrm{success})
+(1-s)I(R:E'\mid Z=\mathrm{failure})\\
&\ge sI(R:Q).
\end{aligned}
\tag{C56}
\]
Thus for an actual k-site reduced environment and any global input,
\[
\boxed{I(R:E_S)\ge (4p/3)^k I(R:Q_S).}
\tag{C57}
\]
No success normalization is omitted and no environment is freely removed. This bound, like C45, becomes exponentially small with a growing subset size.

For the complete uniform Omega_n, let m_(k,j) denote the spin multiplicity of k physical sites. In the Schur decomposition across S|S^c, the classical sector probabilities are
\[
q_j=\frac{m_{k,j}m_{n-k,j}}{d_n}.
\]
The Q_S marginal has entropy H(q)+sum_j q_j[log(2j+1)+log m_(k,j)], and the complementary physical marginal has the analogous formula with m_(n-k,j). Since RQ_S has the latter entropy by global purity,
\[
\begin{aligned}
I(R:Q_S)&=\log d_n+\sum_jq_j\log\frac{m_{k,j}}{m_{n-k,j}}\\
&=H(q)+2\sum_jq_j\log m_{k,j}.
\end{aligned}
\tag{C58}
\]
The last equality follows from log q_j=log m_(k,j)+log m_(n-k,j)-log d_n; zero-probability sectors are omitted.

Set c_n=(n+2)/(4(n-1)) for even n>=4. For k=2, the two local multiplicities are both one and the j=0 probability is Cat_(n/2-1)/Cat_(n/2)=c_n. Thus
\[
I(R:Q_{12})=h_2(c_n),\qquad
\boxed{I(R:E_{12})\ge(4p/3)^2 h_2(c_n)>0.}
\tag{C59}
\]
The same actual two-site joint state is separable by C9, so this is a classical-information onset, not an entanglement onset.

For k=3, q_(1/2)=2c_n and the corresponding local multiplicity is two, while the other is one. Therefore
\[
I(R:Q_{123})=h_2(2c_n)+4c_n\ge2,
\qquad
\boxed{I(R:E_{123})\ge2(4p/3)^3.}
\tag{C60}
\]
The inequality uses 2c_n in [1/2,1], and the concavity of h_2(x)+2x, whose values at both endpoints are two. Alongside C50, this gives a quantitative progression on the actual full-singlet sequence: each one-site environment is decoupled, two-site environments already have nonzero separable correlations, and three-site environments admit NPT reference correlations. Overlapping fragments cannot simply have their information or negativities added. These exact fragment facts do not supply an extensive bound on unknown nearoptimal inputs.

## C13. Where the missing spectral information first appears

The x/z distinction can be located analytically, rather than attributed only to a certified entropy number. Define, for the same lambda=1-4p/3 and 0<r<1,
\[
a_0=\frac{1+2\lambda^2+5\lambda^4}{16},\quad
a_1=\frac{3+2\lambda^2-5\lambda^4}{48},\quad
a_2=\frac{(1-\lambda^2)^2}{16},\quad
d=\frac{r\lambda^2(1-\lambda^2)}{12}.
\tag{C61}
\]
The receiver spectra for every 0<p<3/4 are
\[
\begin{array}{c|c|c|c}
\text{sector}&x&z&\text{physical repetition}\\\hline
J=0&a_0\pm r(\lambda^2+\lambda^4)/4&a_0\pm r(\lambda^2+\lambda^4)/4&1\\
J=1&a_1,\ a_1\pm\sqrt3d&a_1-2d,\ a_1+d,\ a_1+d&3\\
J=2&a_2&a_2&5
\end{array}
\tag{C62}
\]
To derive this, C6 makes the baseline Pi_0/2 equal I/16-H/48+T/48 with H=sum h_ij. On J=0,1,2 the eigenvalues of H are -6,-2,6, and the corresponding T values are 15,-5,3, respectively. Applying the Pauli-degree multipliers gives a_0,a_1,a_2. The weight-two operators obey on J=0 the exact identities O_(x,z)^(2)=O_(x,z)/2, so their degree-four components have the same restriction. On J=1 their characteristic polynomials are
\[
\chi_{O_x^{(2)}|J=1}(u)=u^3-u/12,
\qquad
\chi_{O_z^{(2)}|J=1}(u)=u^3-u/12+1/108.
\tag{C63}
\]
These follow directly by restricting C7 to the rational J=1 basis in C26. `verify_exact_four.py` independently checks both characteristic polynomials and both J=0 identities in exact Q(sqrt3,i) arithmetic. Since O_(x,z) has zero restriction on J=1, its degree-four component there is the negative of its degree-two component. Scaling by r(lambda^2-lambda^4)/2 yields C62. All other sectors give the stated scalar baseline.

The two spin-one eigenvalue triples have equal sum and sum of squares. Their sum of cubes differs:
\[
\begin{aligned}
&[a_1^3+(a_1+\sqrt3d)^3+(a_1-\sqrt3d)^3]\\
&\quad-[(a_1-2d)^3+2(a_1+d)^3]=6d^3.
\end{aligned}
\]
Including the physical carrier factor three,
\[
\boxed{\operatorname{Tr}B_x^3-\operatorname{Tr}B_z^3=18d^3>0
\quad(0<p<3/4,\ 0<r<1).}
\tag{C64}
\]
Thus a precise missing degree of freedom is visible in the cubic multiplicity spectrum even though all quadratic noise responses coincide. C64 is a spectral diagnostic, not a statement that one cubic moment suffices universally. The full-reference entropy separation still uses the genuine environment spectrum and C33; a receiver-only third moment cannot replace that proof.


\clearpage

# 主控：被舍去的条件信息，与 CV 路线必须承载的量子规模

本章为自包含推导及本项目适用性分析，不作优先权声明。对原9.30论文，此轮已实际读取用户提供v2的主文、Theorem1--6及相应证明概述；本章不宣称重新核完25页所有补充估计。其固定激发截断的 Gaussian 极限是已有定理，不是本轮成果。全块长 singlet 嵌入和最终 rate 等价沿用冻结目标中的历史前提。

## R1. 互补的两个边缘，具有非常不同的操作含义

设 \(\alpha=\sqrt{1-p}\)、\(\beta=\sqrt{p/3}\)，采用真实 Bell 环境
\[
W_p=\alpha I\otimes|\Phi\rangle+\beta\sum_{a=x,y,z}\sigma_a\otimes(\sigma_a\otimes I)|\Phi\rangle,
\qquad |\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2.
\tag{R1}
\]
环境记为 \(E_1E_2\)，Bob 为 \(B\)。这是同一个退极化通道的 Stinespring，只改变环境坐标，没有向 Bob 免费提供任何旗标。令 \(\sigma_0=I\)、\(w_0=1-p,w_a=p/3\)。环境矩阵为
\[
\mathcal N_p^c(X)=\sum_{i,j}\sqrt{w_iw_j}\operatorname{Tr}(\sigma_j\sigma_iX)|\psi_i\rangle\langle\psi_j|.
\tag{R2}
\]
由 \(\operatorname{Tr}_{E_2}|\psi_i\rangle\langle\psi_j|=\sigma_i\sigma_j/2\)，展开任意 \(X\) 的 Pauli 系数，两个反序乘法的相位相消，得到
\[
\operatorname{Tr}_{E_2}\mathcal N_p^c=\mathcal N_{f(p)},\quad
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.
\tag{R3}
\]
这是 Mandal--Gökduman--Pfister, arXiv:2610.22710v1, Lemma21 的已有线性映射恒等式；这里独立重构，故任意参考和多体纠缠输入均适用。

另一边缘满足 \(\operatorname{Tr}_{E_1}|\psi_i\rangle\langle\psi_j|=(\sigma_j\sigma_i)^T/2\)。恒等 Pauli 与非恒等 Pauli 的交叉给 \(2\alpha\beta\)，不同非恒等 Pauli 的反序乘积给 \(-2\beta^2\)。因此
\[
\operatorname{Tr}_{E_1}\mathcal N_p^c(X)
=\mathcal A_\kappa(X):=\kappa X^T+(1-\kappa)\operatorname{Tr}(X)I/2,
\quad \kappa=2\alpha\beta-2\beta^2.
\tag{R4}
\]
对 \(0\le p\le3/4\)，\(\alpha\ge\beta\)，故 \(\kappa\ge0\)，且
\[
1-3\kappa=\alpha^2+9\beta^2-6\alpha\beta=(\alpha-3\beta)^2\ge0.
\tag{R5}
\]
所以 \(0\le\kappa\le1/3\)。此边缘是 entanglement breaking，可不依赖抽象判据而直接证明。令 \(|a,s\rangle\) 为 \(\sigma_a\) 的正负本征态，进行六结果 POVM \(M_{a,s}=|a,s\rangle\langle a,s|/3\)，并制备 \(|a,s\rangle^*\)。Bloch 展开给
\[
\sum_{a,s}\operatorname{Tr}(M_{a,s}X)(|a,s\rangle\langle a,s|)^T
=\frac{X^T+\operatorname{Tr}(X)I}{3}=\mathcal A_{1/3}(X).
\tag{R6}
\]
又 \(\mathcal A_\kappa=3\kappa\mathcal A_{1/3}+(1-3\kappa)\mathcal A_0\)，故对所有输入参考，\(R:E_2\) 可分。其归一化 Choi 为 \(\kappa F/2+(1-\kappa)I_4/4\)，对称与反对称子空间的本征值分别为 \((1+\kappa)/4\)、\((1-3\kappa)/4\)，也独立验证 CP。

## R2. 可分的边缘仍可以贡献广延的条件信息

固定任意 \(n\)-qubit 输入 \(\rho\) 及完整纯化 \(R\)。记 \(I_c(p)=I_c(\rho,\mathcal N_p^{\otimes n})\)，\(q=f(p)\)。纯态 \(RB^nE_1^nE_2^n\) 与条件熵链式法则给
\[
C_p(\rho):=I(R:E_2^n\mid E_1^n)
=I_c(R\rangle E_1^nE_2^n)-I_c(R\rangle E_1^n)
=-I_c(p)-I_c(q)\ge0.
\tag{R7}
\]
因此，只知道 \(R:E_2^n\) 可分不能令 \(C_p\) 为零。取完整物理最大混合态 \(\upsilon=I/2^n\)，Pauli 正交性使 Bob 熵为 \(n\)、环境熵为 \(nh_4(p)\)，所以
\[
C_p(\upsilon)=n[h_4(p)+h_4(f(p))-2].
\tag{R8}
\]
括号在 \(0<p<3/4\) 严格为正，且有显式下界。这里给出 D 分支独立核实的证明，避免把一般熵不确定性的非负性直接升为严格性。

令 \(x=(\alpha,\beta,\beta,\beta)\)，\(y=Hx/2\)，其中 \(H\) 是四阶实对称 Hadamard 矩阵，则
\[
y=\tfrac12(\alpha+3\beta,\alpha-\beta,\alpha-\beta,\alpha-\beta),
\quad x_i^2=w_p(i),\quad y_i^2=w_q(i).
\tag{R9}
\]
设 \(\rho_x=|x\rangle\langle x|\)、\(\sigma_x=\operatorname{diag}(x_i^2)\)，\(\Delta_H\) 为 Hadamard 基去相干。由相互无偏性，\(\Delta_H\sigma_x=I_4/4\)，而 \(\Delta_H\rho_x\) 的谱为 \((1-q,q/3,q/3,q/3)\)。直接展开相对熵，得到
\[
g_{\Delta_H}(\rho_x,\sigma_x)
=D(\rho_x\Vert\sigma_x)-D(\Delta_H\rho_x\Vert\Delta_H\sigma_x)
=h_4(p)+h_4(q)-2.
\]
取 \(m=q/3>0\)、\(A=1-\operatorname{Tr}\sigma_x^2=1-(1-p)^2-p^2/3>0\)。在 Frenkel 的积分中令 \(t=-u\)、\(0<u<m\)，则
\[
\Delta_H[(1+u)\rho_x-u\sigma_x]
\succeq[(1+u)m-u/4]I_4\succ0.
\]
另一方面，以 \(\Pi=I_4-\rho_x\) 检验原矩阵，
\[
\operatorname{Tr}\Pi[(1+u)\rho_x-u\sigma_x]=-uA,
\quad\operatorname{Tr}[(1+u)\rho_x-u\sigma_x]_-\ge uA.
\]
故相对熵数据处理缺陷至少为
\[
\frac1{\ln2}\int_0^m\frac{uA}{u(1+u)^2}\,du
=\frac{Am}{(1+m)\ln2}>0.
\]
因此 R8 的广延系数不仅正，而且在任意声明的紧区间上有可计算的正下界。这里使用 Frenkel, Quantum7,1102(2023), Theorem6 的已有积分表示；矩阵铅笔的估计为本轮独立推导。

对完整 singlet 平坦输入 \(\Omega_n\)，定义 \(c_n=n-\log_2\mathrm{Cat}_{n/2}\)。Round14 的同一物理参考相对熵界 \(0\le D_E,D_B\le c_n\) 在此重新展开为
\[
I_c(p;\Omega_n)=n[1-h_4(p)]+D_E(p)-D_B(p),
\quad |D_E(p)-D_B(p)|\le c_n.
\]
代入 R7 可得全块长、显式误差
\[
|C_p(\Omega_n)-n[h_4(p)+h_4(f(p))-2]|\le2c_n,
\quad c_n\le\log_2[(n+1)(n/2+1)].
\tag{R10}
\]
这精确说明：同族信道闭合并不等于输入信息闭合；被丢弃的一个 entanglement-breaking 边缘依然可能在条件上贡献线性信息。这里的输入不是已认证的原近最优输入，因此 R10 不否定近最优类上的更精细 reduction。

## R3. 任意大经典旗标不能替代所需的量子承载规模

设一个候选 reduction 在 Bob 之前只保留 \(JQ\)，其中 \(J\) 为经典旗标，\(\dim Q\le D\)，之后任意信道产生 \(\widetilde B\)。对任意输入纯化 \(R\)，DPI 给
\[
I_c(R\rangle\widetilde B)\le I_c(R\rangle JQ)
=\sum_jp_j[S(Q_j)-S(RQ_j)]\le\log D.
\tag{R11}
\]
此外，任何真正信道均有 \(I_c\le S(R)\)。令原目标得分为 \(t=2I_c-S(R)\)，则
\[
t\le\min\{S(R),\,2\log D-S(R)\}\le\log D.
\tag{R12}
\]
这个限制与经典旗标有多少值无关。它不是声称每个有用不等式都需要模拟全部条件态，而只是给出“将信道本身因式分解经过小量子记忆”的必要成本。

若该模拟仅近似原输出，满足完整参考下
\[
\tfrac12\|\omega_{RB}-\widetilde\omega_{RB}\|_1\le\varepsilon\le1,
\]
且两态具有同一 \(R\) 边缘，则 Winter, arXiv:1507.07775v6, Lemma2 给
\[
|I_c(\omega)-I_c(\widetilde\omega)|\le
2\varepsilon\log\dim R+(1+\varepsilon)h_2\!\left(\frac\varepsilon{1+\varepsilon}\right)=:v.
\tag{R13}
\]
因此 \(t(\omega)\le t(\widetilde\omega)+2v\le\log D+2v\)。对 \(\dim R\le2^n\)，得到
\[
\frac{t(\omega)}n\le\frac{\log D}n+4\varepsilon+
\frac{2(1+\varepsilon)}n h_2\!\left(\frac\varepsilon{1+\varepsilon}\right).
\tag{R14}
\]
所以，一个能覆盖 \(t\ge cn\) 的近最优类、且 \(\varepsilon_n\to0\) 的信道模拟，必须保留 \(\log D_n\ge cn-o(n)\) 的量子规模。单纯增加经典 sector 历史不能规避该结论。

## R4. 单模低能 CV 极限的适用边界

若 \(Q\) 是 \(L\) 个 bosonic 模式，总平均光子预算为 \(E=\sum_jp_j\operatorname{Tr}(N_{\rm tot}\rho_Q^j)\)，则热态极值、熵的次可加性与 \(g\) 的凹性给
\[
\sum_jp_jS(Q_j)\le Lg(E/L),\qquad
g(x)=(x+1)\log(x+1)-x\log x.
\tag{R15}
\]
为自包含，单模上界由几何分布热态 \(\gamma_E\) 的相对熵非负性得到：\(-\operatorname{Tr}\rho\log\gamma_E=g(E)\)，因此 \(S(\rho)\le g(E)\)。多模先用次可加性，再用凹性均分能量。旗标平均再用一次凹性。

以 R15 代替 R11 的 \(\log D\)，同样得到 \(t\le Lg(E/L)\)，以及带 R13 的近似版本。固定 \(L\)、多项式能量 \(E_n\) 只能承载 \(O(\log n)\) 的该得分，不能统一模拟正线性得分的输入类。固定截断 \(K\) 的单模版本更直接是 \(D=K+1\)。

这与9.30论文的正确用途完全一致：固定激发截断下的 Gaussian 通道可预测并优化特定有限维输入；证明一个正的 coherent information 后，选取足够大但有限的内码长度，再串接外码，可得到正容量的阈值见证。该工作不声称单个固定 cutoff 的极限承载所有正线性 rate 近最优输入。CV 化仍可以用于局部响应不等式、许多模式、增长 cutoff，或分块结构；它需要明确哪些量子信息得以保留以及误差如何累计。

## R5. 对本轮研究路线的含义

B分支的条件熵产生定理恰避开 R12 的模拟障碍：它不把 \(B_{\bar j}\) 压成小态，而给出对任意大辅助系统都一致的量子不等式。A/C 的实际碎片阈值则表明，若确实选择态模拟路线，三个环境碎片后就不能仅保留经典总自旋标签。

仍缺的实质不是再给未知最优值改名，而是利用 singlet 的真实加权多体约束，证明哪些条件信息响应曲线可以同时实现、哪些不能，尤其在原优化者与合法局部重优化之间。这是本轮留下的明确物理难点；R1--R15 本身没有闭合最终 tight rate。


\clearpage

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
Pauli Hilbert--Schmidt orthogonality gives \(\Phi^c_{\boldsymbol p}(\upsilon)=\operatorname{diag}w_{\boldsymbol p}\). The actual complementary output has the same diagonal, because \(P^\dagger P=I\). Hence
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

Bob postprocessing makes \(I(R:B)\) nonincreasing. Since \(I(R:B)+I(R:E)=2S(\rho)\), it follows that \(\ell\) is nondecreasing. Subtract D4 at the two parameter vectors and use D6--D8:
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
The second endpoint uses the full replacer channel, whose complement contains a reversible copy of the input. Equivalently \(I(R:B)=0\) there. This is a quantum-information response area theorem for arbitrary mixed input. For a maximally mixed stabilizer-code input \(S(\rho)=k\), the area is the code rate, agreeing with the scope in Mandal--Gökduman--Pfister. Here it is proved without classical correction-class variables. It is NOT a claim that every allowed curve is physically realizable, or that the area or slope locates its leakage threshold.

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

## D6. A real calibration: the discarded environment half is extensive

For the full physical maximally mixed input \(\upsilon\), \(D_E=D_B=0\) at every noise. Since \(I_{c,p}(\upsilon)=L[1-h_4(p)]\), D21 gives
\[
C_p(\upsilon)=L[h_4(p)+h_4(f(p))-2].
\tag{D26}
\]
This coefficient is nonnegative by the real-channel proof of D19--D21. It vanishes at noiseless/replacer paired endpoints and is positive, for example, at the antidegradable fixed point where it is \(2[h_4(1/4)-1]>0\). Thus retaining only the complementary clone can discard linear conditional information; channel-family closure is not response closure.

For the actual full singlet flat input \(\rho_n=V_n(I_{d_n}/d_n)V_n^\dagger\), put \(c_n=n-\log d_n\). D3 and the identity
\(I_{c,p}=n[1-h_4(p)]+D_E(p)-D_B(p)\) imply
\[
|C_p(\rho_n)-n[h_4(p)+h_4(f(p))-2]|\le2c_n=O(\log n).
\tag{D27}
\]
Also \(0\le\Delta_E,\Delta_B\le c_n\). This transfers the physical calibration to the actual complete-singlet sequence with an explicit dimension error. It does not say these flat states are optimal; Round14 showed they are asymptotically suboptimal in the positive hashing-rate region.

## D7. Why separate complete entropy-production bounds do not close the signed response

Suppose a local depolarizing semigroup is generated by \(T_j-\operatorname{id}\), where \(T_j\) replaces site j by the maximally mixed qubit. For faithful states, its entropy production is
\[
J_j(\omega)=D(\omega\Vert T_j\omega)+D(T_j\omega\Vert\omega).
\tag{D28}
\]
Indeed \(\frac d{ds}S(\omega_s)=\operatorname{Tr}[(\omega-T_j\omega)\log\omega]\), while \(\operatorname{Tr}[(\omega-T_j\omega)\log(T_j\omega)]=0\) by the conditional-expectation property; expanding the two relative entropies proves D28. With a passive reference,
\[
\frac d{ds}S(R\mid B)_{\omega_s}
=\sum_j[J_j(\omega_{RB})-J_j(\omega_B)]\ge0.
\tag{D29}
\]
Nonnegativity follows by tracing R in BOTH directions of each relative entropy. However, two lower bounds \(J_{RB}\ge\alpha D_{RB}\) and \(J_B\ge\alpha D_B\) cannot be subtracted to conclude \(J_{RB}-J_B\ge\alpha(D_{RB}-D_B)\). In general algebra this implication is false; the negative term needs an upper bound or a shared-defect argument. For R independent of B, both differences vanish even when both unconditioned productions are arbitrarily nonzero. Complete MLSI constants handle ancillary dimensions, but they do not eliminate this signed-difference issue.

At nonfaithful initial encoded inputs D28 can contain infinities. The finite-channel identities D9--D25 avoid an \(\infty-\infty\) subtraction. A differential proof must regularize first, or establish the finite integral identity before taking derivatives almost everywhere.

## D8. What is and is not settled

PROVED: an all-input uniform entropy-coordinate response law; an exact real complement involution; a full-reference three-defect folding identity; finite-block scalar converse and a calibration of extensive discarded information. These facts do not classify encodings and do not require a small conditional state.

OPEN: a physical lower bound on the combined defects strong enough on original nearmaximizers to match a certified achievable rate, or an effective joint-vs-local response comparison with summable fusion error. Neither the area law, nor exact family closure, nor the scalar upper above supplies it. No proof that the actual capacity interval narrows beyond best known upper bounds is asserted.

## D9. Independent audit of B's two-sided conditional entropy-production theorem

This section independently proves the comparison proposed by B. Its imported ingredient is Frenkel, *Quantum*7:1102(2023), Theorem6, read in the primary journal PDF. It is a comparison of DATA-PROCESSING DEFECTS, not merely of two relative entropies.

Let \(\mathcal T\) be a positive trace-preserving linear map, and assume density matrices \(\rho,\sigma\) obey
\[
0<a\le1\le b<\infty,\qquad a\sigma\le\rho\le b\sigma.
\tag{D30}
\]
This ensures they have the same support, their images also have the same support, and all relative entropies below are finite. Define
\[
G_{\mathcal T}(\rho,\sigma)=D(\rho\Vert\sigma)-D(\mathcal T\rho\Vert\mathcal T\sigma),
\quad X_t=(1-t)\rho+t\sigma,
\quad v(t)=\operatorname{Tr}(X_t)_--\operatorname{Tr}(\mathcal T X_t)_-.
\tag{D31}
\]
For a Hermitian X, \(\operatorname{Tr}X_-=(\|X\|_1-\operatorname{Tr}X)/2\). Positivity and trace preservation imply \(\|\mathcal TX\|_1\le\|X\|_1\): write \(X=X_+-X_-\) and use the triangle inequality and positivity. Hence \(v(t)\ge0\). Frenkel's identity, converted from natural logarithms to bits, gives
\[
G_{\mathcal T}(\rho,\sigma)=\frac1{\ln2}\int_{\mathbb R}\frac{v(t)}{|t|(t-1)^2}\,dt.
\tag{D32}
\]
The trace correction cancels under \(\mathcal T\). The swap of \(\rho,\sigma\) is precisely \(t\mapsto1-t\), with the SAME nonnegative v. Its kernel ratio is
\[
\frac{w(1-t)}{w(t)}=\frac{|t-1|}{|t|},\qquad w(t)=\frac1{|t|(t-1)^2}.
\tag{D33}
\]
By D30, \(X_t\ge0\) for
\(-a/(1-a)\le t\le b/(b-1)\); the endpoints at \(a=1\) or \(b=1\) are interpreted by limits (in either case trace1 forces \(\rho=\sigma\), and both G vanish). To check the left interval, for \(t<0\),
\[
X_t\ge[a+(1-a)t]\sigma.
\]
To check the right interval, for \(t>1\),
\[
X_t\ge[1-t+t/b]\rho.
\]
The middle \([0,1]\) is a positive convex combination. Thus v vanishes on that interval. Outside it,
\[
\frac1b\le\frac{|t-1|}{|t|}\le\frac1a.
\tag{D34}
\]
Integrating the shared positive kernel proves
\[
\boxed{\frac1bG_{\mathcal T}(\rho,\sigma)
\le G_{\mathcal T}(\sigma,\rho)
\le\frac1aG_{\mathcal T}(\rho,\sigma).}
\tag{D35}
\]

Now let \(\omega_{RB}\) be the result of applying actual p-noise to site j of any prior state, with arbitrary passive quantum systems. Write \(T_j\) for replacement of that qubit by \(I/2\). Direct Pauli coefficient comparison gives, in completely positive order,
\[
\frac{4p}{3}T_j\le\mathcal N_{p,j}\le4(1-p)T_j,
\qquad0<p\le3/4.
\tag{D36}
\]
Indeed \(T_j=\tfrac14\sum_{e=0}^3\operatorname{Ad}_{\sigma_e,j}\); subtracting the left side leaves identity coefficient \(1-4p/3\), while subtracting \(\mathcal N_p\) from the right side leaves nonidentity coefficients \(1-4p/3\). Every remainder is CP, including under the full reference. Since \(T_j\mathcal N_{p,j}=T_j\), D36 yields
\[
a\sigma\le\omega\le b\sigma,
\quad\sigma=T_j\omega,\quad a=4p/3,\quad b=4(1-p).
\tag{D37}
\]
Apply D35 to \(\mathcal T=\operatorname{Tr}_R\). Its forward defect equals
\[
G_{\operatorname{Tr}_R}(\omega,T_j\omega)
=S(B_j\mid B_{\ne j})-S(B_j\mid RB_{\ne j})
=I(R:B_j\mid B_{\ne j})_\omega.
\tag{D38}
\]
Let \(\kappa_j=J_j(\omega_{RB})-J_j(\omega_B)\), where J is D28. The two terms in each J form exactly the forward and reverse defects. Therefore the signed production has the dimension-independent, full-reference bound
\[
\boxed{\left(1+\frac1{4(1-p)}\right)I(R:B_j\mid B_{\ne j})
\le\kappa_j
\le\left(1+\frac3{4p}\right)I(R:B_j\mid B_{\ne j}).}
\tag{D39}
\]
This is stronger than merely stating that \(\kappa_j\ge0\). It controls the same signed difference that separate CMLSI inequalities could not be subtracted to control. All entropies in D38--D39 are bits; no extra \(\ln2\) remains because both defect integrals carry the same conversion factor.

For \(p=p(s)=\frac34(1-e^{-s})\), \(\partial_s\omega=\sum_j(T_j-\operatorname{id})\omega\). Hence
\[
\frac d{ds}\ell_{p(s)}=\sum_j\kappa_j,
\quad-\frac d{ds}t_{p(s)}=2\sum_j\kappa_j,
\tag{D40}
\]
at positive s, with the finite integral interpretation avoiding singular initial inputs. Since \(dp/ds=(3-4p)/4\), the p-derivative is \(4/(3-4p)\sum_j\kappa_j\). D39 does not imply that this sum is controlled by a few scalar state variables, nor that the joint-vs-local response difference is small. Those are additional global physical questions.

## D10. The other environment marginal is entanglement breaking, yet its conditional contribution is extensive

Root proposed the following check; the calculation here is independent. In the same Bell environment D14, tracing \(E_1\) instead gives
\[
\operatorname{Tr}_{E_1}\Phi_p^c(X)
=\mathcal T_{\kappa(p)}(X):=\kappa(p)X^{\mathsf T}+[1-\kappa(p)]\operatorname{Tr}(X)I/2,
\quad\kappa(p)=2\beta(\alpha-\beta).
\tag{D41}
\]
The partial Bell matrix is now \((\sigma_f\sigma_e)^{\mathsf T}/2\). The two identity--Pauli ordered pairs contribute \(+2\alpha\beta\), while the two distinct nonidentity pairs contribute \(-2\beta^2\), proving D41 on the complete Pauli operator basis. On \([0,3/4]\), \(\alpha\ge\beta\), so \(\kappa\ge0\); moreover
\[
1-3\kappa=(\alpha-3\beta)^2\ge0.
\tag{D42}
\]
Thus \(0\le\kappa\le1/3\). Entanglement breaking can be proved constructively. Let \(|a,s\rangle\) be the \(s\in\{\pm1\}\) eigenvector of Pauli \(a\in\{x,y,z\}\). The six effects \(M_{a,s}=|a,s\rangle\langle a,s|/3\) sum to I, and direct Bloch expansion gives
\[
\sum_{a,s}\operatorname{Tr}(M_{a,s}X)|a,s\rangle^*\langle a,s|^*
=\frac{X^{\mathsf T}+\operatorname{Tr}(X)I}{3}
=\mathcal T_{1/3}(X).
\tag{D43}
\]
The map \(\mathcal T_{\kappa}=3\kappa\mathcal T_{1/3}+(1-3\kappa)\mathcal T_0\) is a convex mixture of measure-and-prepare maps, so it is EB. Equivalently its normalized Choi matrix is
\[
J(\mathcal T_\kappa)=\kappa F/2+(1-\kappa)I_4/4,
\tag{D44}
\]
with eigenvalues \((1+\kappa)/4\) of multiplicity3 and \((1-3\kappa)/4\) of multiplicity1. These spectra also independently check complete positivity. The measure-and-prepare proof avoids assuming a dimensional PPT criterion.

Nevertheless D26--D27 show that \(C_p=I(R:E_2^L\mid E_1^L)\) is generally linear in L, including for the actual complete-singlet flat input. Thus an EB MARGINAL is not a license to discard its contribution conditional on a correlated quantum system. This is a real physical calibration at all blocklengths; it does not prove this cost is large or small on original nearmaximizers.

## D11. Effective regularity of optimized values, without changing input domain

D11 is pointwise for every input from a fixed allowed set. Maximizing within the SAME allowed set gives
\[
0\le a_n(p)-a_n(q)\le2n[h_4(q)-h_4(p)]\quad(p\le q),
\tag{D45}
\]
and the same normalization per qubit for every finite joint domain. For ordinary coherent information, pointwise D9 gives
\[
0\le\max_\rho I_c(\rho,\mathcal N_p^{\otimes L})-
\max_\rho I_c(\rho,\mathcal N_q^{\otimes L})
\le L[h_4(q)-h_4(p)].
\tag{D46}
\]
Passing to the regularized capacity formula yields
\[
\boxed{0\le Q(\mathcal N_p)-Q(\mathcal N_q)\le h_4(q)-h_4(p).}
\tag{D47}
\]
This is a universal effective noise-coordinate regularity statement, not a computable capacity bracket at one p. It does not need the singlet operational reduction. In particular, tighter discretization in p is justified, but no mesh of unknown capacity values becomes known automatically.

## D12. A strictly positive, explicit discarded-half coefficient at every interior noise

No equality classification for an uncertainty theorem is needed. In dimension4 let
\[
x=(\alpha,\beta,\beta,\beta)^T,\quad y=Hx/2,
\quad\varrho=|x\rangle\langle x|,\quad\varsigma=\operatorname{diag}(x_i^2),
\tag{D48}
\]
where H is the real Hadamard matrix with first row all1 and the other rows of sum0. Let \(\Delta_H\) dephase in the Hadamard basis. Mutual unbiasedness gives
\[
\Delta_H\varsigma=I_4/4,\quad
\Delta_H\varrho=\operatorname{diag}_H(y_i^2),\quad
G_{\Delta_H}(\varrho,\varsigma)=h_4(p)+h_4(f(p))-2.
\tag{D49}
\]
For \(0<p<3/4\), both probability distributions have full support. Put
\[
m=\min_i y_i^2=f(p)/3>0,\quad
A=1-\operatorname{Tr}\varsigma^2
=1-(1-p)^2-p^2/3>0.
\tag{D50}
\]
For \(t=-u\) and \(0<u<m\), the measured pencil remains positive:
\[
\Delta_H[(1+u)\varrho-u\varsigma]
=(1+u)\operatorname{diag}_H(y_i^2)-uI_4/4
\succeq(m-u/4)I_4\succeq3mI_4/4.
\tag{D51}
\]
Meanwhile the projection \(\Pi=I_4-\varrho\) gives
\[
\operatorname{Tr}\Pi[(1+u)\varrho-u\varsigma]=-uA.
\]
Since \(\operatorname{Tr}X_-\ge-\operatorname{Tr}\Pi X\) for any projection, the premeasurement negative-part trace is at least uA. Thus the positive DPI-defect integrand in D32 is at least uA on \(-m<t<0\). Integrate only that interval to obtain
\[
\boxed{h_4(p)+h_4(f(p))-2
\ge\frac{A}{\ln2}\int_0^m\frac{du}{(1+u)^2}
=\frac{A m}{(1+m)\ln2}>0.}
\tag{D52}
\]
This bound is explicit and uniformly positive on every fixed compact interval inside \((0,3/4)\). It tends to zero at the paired noiseless/replacer endpoints, as required. Together with D27, it proves the discarded-half CMI is extensive on the actual singlet flat family at ANY fixed interior noise, with a computable threshold determined by the displayed dimension error. It remains an all-input calibration, not a nearoptimizer obstruction.

## D13. Independent scope and certificate audit of A/C

A's optimal heralding success theorem is valid in its declared scope. An environment CPTNI recovery \(\mathcal R\circ\Phi^c=s\operatorname{id}_d\) produces a successful Choi state with pure R/recovered-input marginal. Its full successful state must factor as \(s\Phi_{RQ'}\otimes\sigma_B\). Hence the successful Bob subchannel is \(s\operatorname{Tr}(\cdot)\sigma_B\), a CP subchannel of the original Pauli channel. Against any normalized Bell error vector, its normalized Choi expectation is \(s/d^2\), while the original expectation is \(w_P\). Positivity forces \(s\le d^2\min_Pw_P\), attained by A's diagonal filter. This does not optimize recovery restricted to a singlet code or only a logical subsystem.

A's full-positive-weight congruence preserves separability and PPT because both the filter and its inverse are local invertible congruences on the environment. At the uniform Pauli law the complement is unitarily the physical input tensored with a maximally mixed ancillary system. It follows that the singlet 1/2/3-fragment onset statement is exact: singleton joint reference state is product, pair joint reference state is separable, and three fragments can support NPT multiplicity correlations. Success probability \((4p/3)^3\) is paid in the negativity bound. The normalized complete-singlet coefficient \((n+2)/[4(n-1)]\) and its \(1/4\) limit are correct. None proves positive complementary quantum capacity or a final rate gap.

For C, independent algebraic construction in `verify_intervention_algebra.py` verifies the four-spin singlet projector, x/z Pauli-weight2/4 decompositions, y chirality decomposition and all squared norms. Its nine exact checks pass. The script shares only C's rational field arithmetic, not the Pauli expansion construction. Replaying C's two standard-library checks rebuilds all18 actual-channel characteristic blocks, all ordinary A enumerators, and every entropy interval using rational Sturm chains and bounded logarithm series. These checks pass.

The complete-channel purity equalities follow analytically: Bob purity is \(2^{-n}\sum_w A_w\lambda^{2w}\), and full-environment purity is \(\sum_w A_w a^{n-w}b^w\), where a,b are the real difference-error probabilities. Thus x/z ordinary A equality suffices at ALL p. The certified positive score difference at \(p_0=1/16\) is
\[
0.000717782879<t_x-t_z<0.000717782880.
\tag{D53}
\]
The existence proof can legitimately use this rational parameter. It is not a numerical proof of an all-p converse. Legal product-singlet embeddings amplify D53 linearly while preserving the claimed whole input spectrum, ordinary quadratic enumerators, whole purity-versus-noise curves and total-spin probabilities. Consequently these retained data cannot universally reconstruct the score with o(n) error. The example does not rule out conservative upper bounds from those data or claims restricted to actual nearoptimizers.

## D14. A stronger necessary condition on true nearoptimizers, independently audited

Root proposed this consequence; its proof is independently checked here. It uses the inherited \(a_n/n\to Q(\mathcal N_p)\) and the known quantum coding theorem, so it is a new inference within the adopted model, not a new proof of that historical rate reduction.

For every physical n-qubit input, the standard coherent-information coding theorem applied to n uses treated as one channel gives
\[
I_c(\rho,\mathcal N_p^{\otimes n})\le nQ(\mathcal N_p).
\tag{D54}
\]
Equivalently it follows directly from the regularized coherent-information capacity formula. Suppose \(t_p(\tau_n)\ge a_n-r_n\), \(r_n=o(n)\). Set \(\Delta_n=nQ-a_n\ge0\), so \(\Delta_n=o(n)\). Since \(t=I_c-\ell\),
\[
\boxed{0\le\ell_p(\tau_n)\le\Delta_n+r_n=o(n),\qquad
S(\tau_n)=t_p+2\ell_p=nQ+o(n).}
\tag{D55}
\]
Thus \((n-S(\tau_n))/n\to1-Q\), a stronger asymptotic entropy statement than the interval established in Round14. For true joint nearoptimizers on \(A_n\otimes A_n\), replace n by2n and use the inherited joint normalized limit.

In the actual Bell environment,
\[
\ell_p=I(R:E_1^n)+C_p,
\]
so D55 implies \(C_p=o(n)\) and \(I(R:B_{f(p)})=o(n)\), although neither need be o(1). Consequently
\[
\ell_{f(p)}=2S(\tau_n)-I(R:B_{f(p)})=2nQ+o(n).
\tag{D56}
\]
Monotonicity bounds the entire region below the operating noise:
\[
\sup_{0\le q\le p}\ell_q(\tau_n)/n\le\ell_p(\tau_n)/n\to0.
\tag{D57}
\]
The integrated true conditional production on \([p,f(p)]\) is \(2nQ+o(n)\). Below p its total is o(n), and by D39 the integrated conditional-mutual-information profile is also o(n). This does not prove an immediate transition at p, or a small pointwise derivative there.

This upgrades the interpretation of all-input counterexamples: flat singlet states and A's product witnesses with extensive \(C_p\) are automatically excluded from the true nearoptimizer class. One cannot use their extensive discard cost as evidence that true nearoptimizers must retain that same cost. Conversely, D55 does not give global trace-distance decoupling because o(n) mutual information may diverge. Its error \(\Delta_n=nQ-a_n\) is unknown and lacks an effective convergence rate; invoking D55 to provide that very rate would be circular. Final finite-block tightness and the effective physical fusion tail remain OPEN.


\clearpage

# Round15 independent mathematical and scope audit

Verdict: the focused conditional entropy-production theorem, all-input noise-response/folding results and stated finite certificates pass the checks below. The final tight one-way sup m/n and an effective physical fusion tail are NOT proved.

**The nearoptimizer/rate-interface verdict is conditional on the explicitly inherited operational equality and singlet rate limit. This round does not re-prove those premises.** The all-input finite-dimensional inequalities and actual-channel certificates do not need that inherited equality.

## 1. Focused theorem

B's dimension-independent comparison is valid. With rho, sigma mutually dominated by a sigma<=rho<=b sigma, Frenkel's shared negative-part kernel gives b^-1 g_forward<=g_reverse<=a^-1 g_forward. The swapped kernel ratio is |t-1|/|t|; domination deletes the central interval where this ratio would be uncontrolled. All integrands have the same nonnegative DPI-defect, so this is not subtraction of unrelated lower bounds.

For an actual locally noised qubit, a=4p/3 and b=4(1-p) follow in CP order directly from the physical Pauli coefficients. They remain true with arbitrary quantum reference and all other-site channels. The two entropy-production defects are finite on their common support, and their forward part is exactly I(R:B_j|B_rest). The bounds are therefore valid for every finite n and all p in the declared compact interval, with explicit constants. Positive semigroup time makes the full joint state faithful on the input-reference support. Zero time is treated by a finite/integrated identity; no infinity-minus-infinity is used. Entropies in bits and ds=4dp/(3-4p) are consistent.

B's legal product-singlet repetition family is a genuine all-input failure of sum_j conditionalMI>=c(p) globalMI. Its full-reference coherences are bounded, not discarded for free; CPTP trace-norm contraction applies to arbitrary off-diagonal operators. Binary discrimination and both conditional-entropy continuity factors are correct. The actual score tends to -1, so this family is paid by pure zero-score inputs and cannot refute a nearoptimizer-only inequality. A small transpose mismatch in B's canonical-purification display was reported to B and corrected there; the scalar-support conclusion is unaffected.

## 2. All-input response and folding

D1--D5 retain the same full physical maximally mixed reference. Bob distinguishability decreases under extra real Pauli noise, while its whole complementary distinguishability increases. Their opposite monotonicities give 0<=Delta leakage<=Delta physical error entropy, not an entropy-of-independent-error-increment cost. This includes arbitrary correlated input states and site-dependent noise, with zero-weight endpoints treated by support restriction/continuity.

Bell complementary marginals and their phases were checked independently on all four Pauli basis operators by exact polynomial arithmetic. The retained clone is N_f(p), with f an actual involution, not an analogy. The other marginal is transpose depolarizing with kappa in[0,1/3], explicitly measure-and-prepare. Full-reference chain rules yield the exact three-defect budget. No part of E is discarded from the original leakage. The scalar upper matches the recent paper's formula but is not claimed best known or tight.

D12 proves the flat-input discarded-half coefficient is strictly positive throughout the interior using the same positive kernel and a finite interval of negative pencil eigenvalues; no numerical p=1/5 test or unproved equality classification is needed. This extensive calibration does NOT apply to actual nearoptimizers automatically.

## 3. Nearoptimizer upgrade

Root's strongest new necessary condition passes independent checking. The ordinary coherent-information coding theorem gives Ic_n<=nQ for every physical input. Together with the explicitly inherited singlet limit a_n/n->Q and t=Ic-leakage, every o(n)-nearoptimizer has leakage<=nQ-a_n+o(n)=o(n) and S/n->Q. Its Bell discarded-half CMI and information in the retained complementary clone are each o(n). The joint domain uses total2n, without replacing A_n tensor A_n by all A_2n.

This is asymptotic structure, not an effective converse. The unknown deficit nQ-a_n is precisely an uncomputed convergence error. Using its qualitative smallness as a computable fusion tail would be circular. o(n) MI may diverge, so it is not vanishing trace-distance decoupling or o(1) conditional MI. The area below the operating noise is sublinear, and the window to f(p) carries 2nQ+o(n); no immediate sharp threshold at p or pointwise small derivative is inferred.

## 4. Real interventions and memory

A's all-positive Pauli filter, separability/PPT equivalence, 1/2/3-fragment onset and maximal herald success d^2 min_P w_P are mathematically valid in the stated full-physical-input scope. The herald optimum does not constrain a code-specific or logical-only recovery optimum. NPT does not prove positive complement capacity or an extensive optimized gap.

A's quantum-memory lower bound uses a Schmidt-number bound and a final joint Bell measurement as a trace-distance witness. The herald operation is local; the final Bell test is not asserted to be an LOCC decoder. The simulated state's flag distribution is arbitrary, while the binomial model is used only for the real product input. Its scope is all-input state reconstruction; the product inputs are not certified original nearoptimizers.

C's analytic Pauli decompositions and norms pass an independent exact construction. Its standard-library checker reconstructs all18 physical output characteristic blocks and enumerators; its second checker uses rational root isolation and rigorously bounded logarithms. Both pass. Equal whole Bob/environment purity curves follow for every noise parameter from the equal ordinary A enumerator. The positive entropy/score separation at p0=1/16, its certified interval extension and legal singlet tensor amplification rule out universal o(n) score reconstruction from the listed quadratic/spectral data. They do not rule out conservative upper bounds, higher correlations or nearoptimizer-only performance.

Root's classical-flag-plus-small-quantum-memory bound t<=logD and its Winter-continuity error pass. The CV entropy budget Lg(E/L) is correct when E is the total average energy including the classical-flag average. Fixed modes with polynomial energy cannot simulate a positive linear score input class with vanishing reference-preserving error. This does not exclude uniform inequalities with arbitrary large auxiliaries, growing mode count, or local CV analyses.

## 5. Verification and outstanding obligations

Executed successfully: audit/verify_bell_stdlib.py (19 exact polynomial identities), audit/verify_intervention_algebra.py (nine independent exact operator identities), intervention/verify_exact_four.py (18 actual-channel blocks plus enumerators), intervention/certify_four_entropy.py (rational entropy intervals). Optional SymPy cross-check also passed but is not needed by the standalone checks. Finite checks support the finite examples and displayed algebra, not a global capacity optimization.

Final OPEN obligations: effective necessary conditions on original nearoptimizers with computable error; physical restrictions on their whole response profiles relative to legal locally reoptimized inputs; a summable physical fusion remainder or a matching all-code converse. This round supplies a real uniform conditional-information bridge and stronger asymptotic optimizer structure; it does not supply those final obligations or prove a new best capacity bracket.

Final root-document check: `root/NEAROPTIMAL_RESPONSE_WINDOW.md` W1--W21 passes the same premise-qualified audit, including the exact outer-window budget, the interpretation of preparation-structure distinguishability in W20b, the finite bound from any certified upper U in W20c and the positive-rate earlier-noise mixing obstruction W21. `root/QUANTUM_MEMORY_AND_CV.md` passes with energy understood as the classical-flag-averaged total energy; the depolarizing f-degradation paragraph is restricted to the stated [0,3/4] noise family. These are mathematical and quantifier checks, not floating-point diagnostics.


\clearpage

# 一手文献、实际阅读范围与可导入内容

本轮先作跨领域检索，再选择 focused 命题。检索结果、摘要与主定理全文分开对待；下面不声称所有所列论文已从头到尾重新证明。各分支 LITERATURE.md 有进一步的逐项适用范围。没有优先权主张，未检索到同一表述不等于首次提出。

1. **P. E. Frenkel**, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum7,1102(2023), arXiv:2208.12194v4. 主控实际打开期刊16页PDF，读§4 Theorem6及负部积分、§6数据处理证明；B、D、C独立读并核对同一核。导入的是已有积分表示。本轮从共享非负核与真实 CP 夹逼推导正反 DPI 缺陷比较及条件熵产生界，不把该比较直接当作全局容量闭合。

   https://quantum-journal.org/papers/q-2023-09-07-1102/pdf/

2. **A. Mandal, M. Gökduman, H. D. Pfister**, *Area Theorems for Quantum Error Correction*, arXiv:2610.22710v1(2026-10-15). 主控、B、D、C实际读HTML，重点§4与§5.2 Lemma21、Theorem23、Remark24。Bell互补的同族退极化边缘是已有线性映射恒等式；正文 converse 范围为 stabilizer。我们不直接取消其类限制，而另用同一物理参考下的两条相对熵单调性证明全输入斜率和 finite coherent-information converse。其标量界并非文献最优。

   https://arxiv.org/html/2610.22710v1

3. **D. Leung, J. Watrous**, *On the complementary quantum capacity of the depolarizing channel*, arXiv:1510.01366v4, Quantum1,28(2017). 主控、A实际读PDF，尤其§4 Eq.(27)--(30) controlled-SWAP、erasure、epolarizing比较及§2的正则化容量式。完美子集提取的操作图像有已有文献基础，不能作新发现主张；本轮具体使用的可逆滤波、全物理输入最佳 herald 概率与 singlet 多重数预测有自包含证明。

   https://arxiv.org/pdf/1510.01366

4. **R. G. Ahmed et al.**, *A depolarizing choir sings in Gaussian harmony*, arXiv:2609.39747v2(2026-10-01). 本轮主控实际读取用户提供25页版本的主文，覆盖Theorem1--6及证明概述、固定激发cutoff与Gaussian thermal attenuator参数。网页版本无法取回时使用上传原文，未把摘要当全文。没有声称本轮重新核完所有补充界或重新认证其极小正数值。导入启发是用实际有限维结构得到有误差的连续极限；本轮另证明少模／低能全态模拟的承载规模边界，避免误把固定cutoff阈值见证当正线性rate全类正规形。

   https://arxiv.org/abs/2609.39747

5. **A. Agarwal et al.**, *Enhanced quantum capacity thresholds from symmetry*, arXiv:2605.09138v1. 主控读HTML§1--2及§5 degeneracy的典型Kraus环境秩估计；A/B独立检索。其 symmetric-subspace 正 coherent-information 构造解释环境熵压低，但不提供完整 singlet 输入域的 converse。准备结构与逻辑参考泄漏的区别在本轮被明确分开。

   https://arxiv.org/html/2605.09138v1

6. **A. Winter**, *Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints*, arXiv:1507.07775v6, CMP347,291(2016). 主控实际读PDF Lemma2及证明；B重构所需的二混合证明。用于参考维数而非环境维数的连续性误差；不给出小量子记忆或Gaussian输入最优性。

   https://arxiv.org/pdf/1507.07775

7. **I. Devetak**, *The private classical capacity and quantum capacity of a quantum channel*, arXiv:quant-ph/0304127. 已有标准 coding theorem/正则化容量式为明确外部前提，Round14读到Theorem5与Proposition7，本轮仅使用其有限块 \(I_c\le nQ\) 推论。它不自动证明本项目特定 singlet tilted-score 极限；该历史归约仍独立标为继承。

   https://arxiv.org/abs/quant-ph/0304127

8. **L. Gao, C. Rouzé**, *Complete Entropic Inequalities for Quantum Markov Chains*, arXiv:2102.04146, ARMA2022；**L. Gao, L. Zhao**, *Tight Entropy Contraction of Generalized Quantum Depolarization*, arXiv:2608.19685v1. B/D及主控读相关定义／主定理。任意辅助维数的complete不等式提供正确问题语言；分别收缩两个正熵产生不等式，不能无代价相减来控制本轮 signed difference。B的共享核比较针对这个缺口。

   https://arxiv.org/abs/2102.04146

   https://arxiv.org/html/2608.19685v1

9. **Á. Capel, C. Rouzé, D. Stilck França**, *The modified logarithmic Sobolev inequality for quantum spin systems: classical and commuting nearest neighbour interactions*, arXiv:2009.11817v2. 主控实际读主论述与peeling/approximate tensorization适用条件，作为统计力学方向的检索。原问题没有已证的 Gibbs clustering 假设，不将其size-independent结果无条件套用到所有编码。

   https://arxiv.org/html/2009.11817v2

10. **M. Tomamichel**, *A strong converse for stabilizer codes over Pauli channels via the blowing-up lemma*, arXiv:2607.23450v1. 主控、B/D读本文scope与相关定理，经典product-error事件与强converse桥梁依赖明确的stabilizer结构，未推广到完整singlet所有输入。这里的全输入证明不借用该未证推广。

    https://arxiv.org/html/2607.23450v1

11. **A. Krohn-Grimberghe**, *A certified lower bound on the quantum-capacity threshold of the depolarizing channel*, arXiv:2608.15870v1. 主控读HTML的验证框架与参数约定；未重跑该文45-copy见证，未将其数值标为本轮证书。本轮标准库有理根与熵界采用可独立验证的原则，证明对象是自己的有限干预。

    https://arxiv.org/html/2608.15870v1

12. **O. Fawzi, R. Renner**, arXiv:1410.0664；**D. Kretschmann, D. Kribs, R. Spekkens**, arXiv:0711.3438；**B. Terhal, P. Horodecki**, quant-ph/9911117。A检索并读取相关恢复、隐私-纠错与Schmidt-number内容。A6明确依赖已有recovery theorem；A8所需Schmidt-number单调与Bell重叠界则完整写出简短证明。它们不证明参考率为零就能以trace-distance恢复全态。

13. **F. Leditzky, D. Leung, G. Smith**, *Quantum and private capacities of low-noise channels*, arXiv:1705.04335，以及reverse-DPI文献 arXiv:2411.19890。用于避免把已有低噪声理解或一般扩张系数当新发现；没有将未逐式导入的常数作为本轮新界。主控对低噪声文献只读摘要／定位，不能据此宣称重证其 \(p\)-渐近估计。

    https://arxiv.org/abs/1705.04335

    https://arxiv.org/html/2411.19890v2

完整性边界：早期GBS文章和方法zip不是本轮全部重新阅读的对象；本轮关于其共同框架的看法只是研究组织背景，不作为任何新数学结论的证据。所有关键新界的数学负担已经在具体物理通道上展开，无需依赖抽象框架的类比。


\clearpage

# A branch primary-source reading and applicability

This is an evidence log, not an originality claim. Exact formulas in PROOFS.md are derived there; a similar literature statement is not silently substituted for a full-reference proof.

1. Cleve, Gottesman, Lo, *How to share a quantum secret*, quant-ph/9901025 (1999), full five-page PDF read: https://arxiv.org/pdf/quant-ph/9901025 . Primary retrieval turn686view1. Relevant Proposition6 and Theorem7 identify erased-region indistinguishability with recoverability; the example preceding them distinguishes partial information from no information. This supplies the correct secret-sharing interpretation of single-fragment privacy, not a capacity formula or an iid-noise converse. Our singlet supports are not being claimed to be threshold secret-sharing schemes.

2. Braunstein, Pati, *Quantum information cannot be completely hidden in correlations*, gr-qc/0603046, full four-page PDF read: https://arxiv.org/pdf/gr-qc/0603046 . Retrieval turn686view2 / turn688view1. Read the derivation and explicit three-party teleportation discussion. It explicitly permits information in multipartite correlations and requires the complete purification for its bipartite no-hiding conclusion. Hence it does not contradict zero one-site leakage plus nonzero joint leakage, and gives no permission to omit a measurement superenvironment.

3. Bartlett, Rudolph, Spekkens, *Reference frames, superselection rules, and quantum information*, quant-ph/0610030v3 (2007), primary author review, relevant complete sections II.C and III.A read: https://arxiv.org/pdf/quant-ph/0610030 . Retrieval turn688view0 / turn692view2 / turn695view1. Theorem1 gives carrier/multiplicity form; equations(3.9),(3.16),(3.20)-(3.22) explicitly show two-qubit multiplicity-free and three-qubit multiplicity-two structures and the general multiplicity formula. This is a standard representation-theory input, independently applied to a complete arbitrary reference in A4; it is not a new representation theorem or proof that physical local depolarizing noise is harmless on multiplicities. The review concerns collective reference-frame twirling, a distinct channel from the physical iid channel used here.

4. Leung, Watrous, *On the complementary quantum capacity of the depolarizing channel*, arXiv:1510.01366, Quantum1,28 (2017): https://arxiv.org/pdf/1510.01366 . Full eleven-page PDF read; retrieval turn695view0 / turn700view1-3. Their parameter eta is 4p/3 in our convention. Section4(27)-(30) gives a controlled-SWAP common dilation comparing depolarizing, erasure, and epolarizing channels. Consequently our erasure postprocessing is a reconstruction of an existing comparison structure. Their Theorem1 proves positive complementary coherent information for eta>0 and Theorem2 extends to Pauli channels with at least three positive probabilities. Our three-fragment NPT certificate is a different, weaker property and must not be substituted for or advertised as a new proof of those capacity theorems. Our exact full-support local-filter equivalence and the best full-physical-input herald success probability are proved self-contained in A2-A3; no priority claim is made.

5. Vidal, Werner, *A computable measure of entanglement*, quant-ph/0102117, PRA65,032314 (2002): https://arxiv.org/pdf/quant-ph/0102117 . Definition, SectionII, Proposition3 read from full twelve-page PDF, retrieval turn692view1 / turn695view2-3. It proves average negativity monotonicity under local instruments. A4 reproduces the required argument and keeps success probability; postselected negativity is not treated as an unconditional free resource. NPT is not a lower bound on quantum capacity without additional coding arguments.

6. Fawzi, Renner, *Quantum conditional mutual information and approximate Markov chains*, arXiv:1410.0664v3: https://arxiv.org/html/1410.0664v3 . Main statement and definitions read; retrieval turn710view0, main-result equations(2)-(3). Root already inspected the full theorem in the prior planning turn. It gives existence of a recovery map with root fidelity >=2^-I/2 for each tripartite state. A6 uses only this theorem to turn a finite-dimensional NPT-vs-EB discrepancy into a strictly positive discard-CMI bound. It does not give a small recovery-memory dimension, a universal map across inputs, or an effective final converse.

Searches also covered operator-algebra sufficiency, probabilistic exact recovery, unambiguous channel correction and environment coherence; search hits without read applicable primary text are not premises. The words 'no-hiding', 'quantum multiplicity', and 'error-branch coherence' are used only within the explicit dictionaries/proofs above. No statement that a result is absent from literature is made.

7. Terhal, Horodecki, *A Schmidt number for density matrices*, quant-ph/9911117, PRA61,040301 (2000): https://arxiv.org/pdf/quant-ph/9911117 . Primary definition and LOCC monotonicity, and the maximal-entangled-state overlap witness, were read from the full PDF. A8 uses precisely these standard finite-dimensional facts and supplies the elementary arguments. Their tensor-product caveat matters: one must not assume Schmidt number multiplies under tensor powers. The A8 amplifier uses an actual independent herald instrument plus a threshold test, not such an assumption.


\clearpage

# B primary literature and exact applicability

Search performed 2026-10-20. No source snippet is treated as a complete proof. Search spanned entropy-production/thermodynamics, quantum Markov semigroups, hypothesis testing and sufficient statistics, classical EXIT/GEXIT, complementary channels, cloning, and coding converses. No novelty claim is made for the reconstructed consequences.

1. **P. E. Frenkel, Integral formula for quantum relative entropy implies data processing inequality**, Quantum7,1102(2023), arxiv2208.12194v4. Primary PDF: https://arxiv.org/pdf/2208.12194 . Read theorem6, pp5--6, integral at eq1 and its positivity proof; natural logarithm convention explicitly onp2. Exact imported fact is D(ρ||σ)=Tr(ρ-σ)+∫dt/[|t|(t-1)^2]Tr[((1-t)ρ+tσ)_-]. B1--B3 give a self-contained application to forward/reverse DPI defects under aσ≤ρ≤bσ. The nonnegative integrand avoids illegitimate subtraction of arbitrary scalar entropy bounds and retains all noncommutativity.

2. **A. Jen\latinchar{č}ová, Recoverability of quantum channels via hypothesis testing**, LettersMathPhys114,31(2024), arxiv2303.11707v2. Primary PDF https://arxiv.org/pdf/2303.11707 . Read introduction and integral/sufficiency setup; confirms that the negative-part pencil tracks losses of optimal binary discrimination, not merely a classical eigenvalue trick. Recovery theorem is not needed for B1--B69; no universal fixed recovery or small-memory conclusion is inferred.

3. **L. Gao, C. Rouzé, Complete entropic inequalities for quantum Markov chains**, ARMA245,183--238(2022), arxiv2102.04146v3. Primary PDF https://arxiv.org/pdf/2102.04146 . Read Section3, especially definitions of EP/MLSI/CMLSI and theorem3.3 pp17--20. Complete means uniform over arbitrary ancillary matrix dimension. This motivates allowing the original quantum conditioning system rather than demanding a small finite statistic. Its nonnegative relative entropy production cannot be subtracted termwise to bound the conditional difference; B67 supplies a concrete reason why an excessively strong global mixing conclusion would fail.

4. **Quantum Entropy Contraction and Factorization from Hypercontractivity**, arxiv2609.20753. Primary fullHTML https://arxiv.org/html/2609.20753 . Read theoremB, theoremC and section4 theorem4.1: a common faithful invariant state, genuine conditional expectations, and a quantitative entropy-contraction coefficient are prerequisites; approximate tensorization follows with3/[2(1-η)]. No such coefficient for the original optimized conditional response was supplied. We therefore do not invoke this work to claim the tight converse, nor do we confuse positivity/finite-dimensional existence with useful uniform constants.

5. **A. Mandal, M. Gökduman, H. D. Pfister, Area Theorems for Quantum Error Correction**, arxiv2610.22710v1, 2026-10-15. Primary fullHTML https://arxiv.org/html/2610.22710v1 . Read §§1,4.7,5.2 and theorem23. The correction-class entropy and announced converse are stated for stabilizer codes. Lemma21 is, however, a linear map identity for every operator: Bell-coordinate complement F1F2, TrF2 Nc_p=N_f(p), f=[3-2p-2√(3p(1-p))]/4. That fact is used in B32/B62; D independently combines it with a true all-input physical entropy slope, avoiding an unsupported extension of stabilizer classical cosets. The paper's own discussion compares its bound with stronger known bounds, so this round makes no record claim. Root/D own the main folded-budget proof.

6. **A. Winter, Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints**, CommunMathPhys347,291--313(2016), arxiv1507.07775v6. Primary PDF https://arxiv.org/pdf/1507.07775 . Read Lemma2 and proof pp1--2. B47 reconstructs exactly this dimension-of-R-only conditional entropy bound by the common-mixture argument. This permits rigorous comparison with a classical reference while paying every original GHZ coherence, even though Bob's dimension grows exponentially.

7. **I. Devetak, The private classical capacity and quantum capacity of a quantum channel**, IEEETransInfTheory51,44--55(2005), arxivquant-ph/0304127v6. Primary PDF https://arxiv.org/pdf/quant-ph/0304127 . Read theorem5, proposition7 and finite-block/coherent-info coding explanation. The standard regularized capacity formula implies Ic(ρ,N^tensor n)≤nQ(N) for every finite physical input. This, together with the separately inherited singlet tilted-score limit, yields B61. The standard theorem does not itself certify that historical singlet reduction; that premise remains marked inherited.

8. **M. Tomamichel, A strong converse for stabilizer codes over Pauli channels via the blowing-up lemma**, arxiv2607.23450v1. Primary HTML https://arxiv.org/html/2607.23450v1 located and inspected for model/scope. Its algebraic stabilizer restriction cannot silently be erased. No theorem from it is used in the general input proofs.

Other searches located Cerf's original cloning papers and primary thermo-entropy-production work. The branch does not rely on uninspected old capacity formulas or a claim that a source establishes the final depolarizing capacity. Most useful cross-domain transfer this round is Frenkel's binary-hypothesis-testing integral, because it controls the *difference* of data-processing losses, rather than only separate entropy-production terms.

## Direct derivations versus imported results

- Imported: Frenkel integral; standard SSA/DPI/Pauli twirl; Winter continuity (also rederived); standard regularized coherent-information capacity theorem.
- Reconstructed here: kernel-ratio comparison B3, actual complete Pauli response B25, support/area details B18--B30, legal full-reference redundancy obstruction B37--B50, Pauliweight high-noise prediction B51--B58, and independent nearmax corollaries B60--B67 identified by root.
- Not established: any new best capacity bound, effective physical fusion tail, optimal input class or final tight supm/n. No inference from a small numerical sample replaces these quantified proofs.


\clearpage

# C: primary literature and exact scope

This branch searched before focused algebraic proving. No priority claim is made.

1. Eric M. Rains, *Quantum weight enumerators*, arXiv:quant-ph/9612015 (1996), full HTML read, Sections 1-3, especially Lemma 1, Theorems 3-7 and the erasure interpretation in Theorem 10. URL: https://arxiv.org/html/quant-ph/9612015v1 . Root-accessible web refs from this branch: turn684view1 / turn696view3. The ordinary Shor-Laflamme A/B enumerators are quadratic invariants, related by a MacWilliams transform for arbitrary operator pairs. We use the exact definitions and independently derive our purity consequences. The source does NOT say that these enumerators determine the full output spectrum or von Neumann entropy. Our intervention tests precisely that stronger, generally false extrapolation. Complete position/axis-resolved enumerators are not claimed equal.

2. Xiao-yu Chen and Li-zhen Jiang, *Graph state basis for Pauli Channels*, arXiv:1007.4611 (2010), full 5-page PDF opened/read, https://arxiv.org/pdf/1007.4611 , ref turn696view0. Its block diagonalization exploits graph/stabilizer structure and equal-weight stabilizer inputs. It motivates keeping the full joint reference output rather than a receiver-only score, but the present singlet mixed inputs are not silently placed in the stabilizer family. The stated stabilizer eigenvalue formulas are not imported as a universal singlet formula.

3. Richard Cleve, Daniel Gottesman, Hoi-Kwong Lo, *How to share a quantum secret*, arXiv:quant-ph/9901025 (1999), full 5-page PDF and HTML read, https://arxiv.org/pdf/quant-ph/9901025 / https://arxiv.org/html/quant-ph/9901025v1 , refs turn696view1 / turn684view3. The no-information-versus-reconstruction viewpoint suggests testing fragments jointly, and highlights why one-fragment privacy does not imply joint privacy. The arbitrary singlet space is not asserted to be a threshold secret-sharing code.

4. Arnau Sala and Jeroen Danon, *The exchange-only singlet-only spin qubit*, arXiv:1702.01650v2 (2017), full HTML read including four-spin decomposition, https://arxiv.org/html/1702.01650v2 , refs turn684view2 / turn696view2. This is an independent condensed-matter motivation for two singlet logical states and the distinction between exchange operators and leakage. Its physical protection assumptions concern magnetic and charge fluctuations and are not identical to our iid Pauli noise. No capacity theorem is imported from it.

The wider search also covered Pauli-channel graph methods, tensor enumerators, reference-frame multiplicities and code/noise-aware learning. Only the primary texts actually read and used are counted above. Search results alone do not supply premises.

## Provenance of the intervention

- The initial y/z comparison was discovered by numerical diagnostics, then converted to exact algebra and rational entropy bounds. It is not advertised as a blind prediction.
- The independent mechanism branch predicted beforehand that lawful isospectral orientation changes could change reference leakage, and separately predicted the first entanglement-carrying multiplicity at three fragments. Those are independently testable structural claims.
- The x/z version is a strengthened discriminating test: even the whole pair of second-moment noise curves agrees. Its exact proof is in C1-C11 below. It tests the sufficiency of the retained data, without claiming that either tested input is near optimal.


\clearpage

# D primary-source audit and applicability

No priority claim. Search covered quantum channel theory, statistical sufficiency/hypothesis testing, quantum functional inequalities, thermodynamic information flow and cloning. Search snippets were used only to locate primary text. The following primary documents were actually opened; the indicated portions, not every page of every source, support the stated scope.

1. **Péter E. Frenkel, Quantum7,1102(2023), Integral formula for quantum relative entropy implies data processing inequality.** Primary PDF: https://quantum-journal.org/papers/q-2023-09-07-1102/pdf/ . Read Theorem6 and §§2,4,6; natural-log normalization explicitly checked. Its shared positive negative-part kernel supports the reconstructed forward/reverse DPI-defect comparison in D9. A comparison of two relative entropies alone would not justify subtraction of their postchannel versions. This is the most useful imported ingredient of this branch.

2. **Avijit Mandal, Mert Gökduman, Henry D. Pfister, Area Theorems for Quantum Error Correction, arXiv2610.22710v1,15October2026.** Primary fullHTML: https://arxiv.org/html/2610.22710v1 . Read Introduction, §§4.7,5.2 and Remark24. Their classical correction-class interpretation and Theorem23 are stated for stabilizer-code families; Lemma21 is an exact depolarizing complementary-output MAP identity and hence applies to all entangled inputs. D1--D5 independently establish all-input entropy-coordinate response and fold it. The resulting scalar bound matches theirs, and their Remark24 says it is not competitive with the strongest known depolarizing upper bounds. We therefore do not claim a new best capacity upper bound. The paper's erasure folding is not silently transferred to depolarizing noise.

3. **Li Gao, Long Zhao, Tight Entropy Contraction of Generalized Quantum Depolarization, arXiv2608.19685v1.** Primary fullHTML: https://arxiv.org/html/2608.19685v1 . Read Proposition1.1, Theorem1.2, §3.4/Corollary3.10 and qubit example4.1. The complete constants and CP-index framework legitimately allow arbitrary ancilla dimensions and tensor-stable contraction. They bound individual relative entropies to a conditional expectation. D7 records why subtracting two lower production bounds is invalid. D9 instead compares two defects using a shared positive kernel and actual local Pauli CP-order bounds. No numerical value of their optimized constants is assumed.

4. **Li Gao, Cambyse Rouzé, Complete Entropic Inequalities for Quantum Markov Chains, arXiv2102.04146v3 / ARMA2022.** Primary PDF: https://arxiv.org/pdf/2102.04146 . Read Theorems1.1--1.3 and their definitions of CMLSI/CSDPI; relevant finite-dimensional framework and common BKM approach. Completeness handles arbitrary passive quantum memory, so a useful inequality need not compress that memory. No generic theorem there is identified with the present tilted objective without an extra proof.

5. **Nicolas J. Cerf, Asymmetric quantum cloning machines in any dimension, arXivquant-ph/9805024v2.** Primary PDF: https://arxiv.org/pdf/quant-ph/9805024 . Read qubit Bell-amplitude transforms §II.B, entropic no-cloning discussion, and capacity §II.G. The Hadamard transformation of Pauli amplitudes and two different clone channels are longstanding structure; the third clone's transpose channel also appears. This prevents a novelty claim for the physical clone representation. Its legacy interpolation upper bound has an explicit continuity caveat in footnote7; we do not import that proof or optimize historical bounds here.

6. **Anna Jen\latinchar{č}ová, Recoverability of quantum channels via hypothesis testing, arXiv2303.11707v2 / LMP2024.** Primary PDF: https://arxiv.org/pdf/2303.11707 ; primary journal: https://link.springer.com/article/10.1007/s11005-024-01775-2 . Read §§2.2--2.3, Theorems1--3, Petz map formula. It connects the same Frenkel kernel to sufficiency and recovery, and clarifies that small information loss is an input-dependent approximate recovery statement, not automatically a dimension-small or universal-family statistic. The strictness proof D12 ultimately uses Frenkel directly and does not require importing a Petz equality classification.

7. **Conditional entropy production and quantum fluctuation theorem of dissipative information: Theory and experiments, arXiv2105.06419 / PRXQuantum3,030315(2022).** Primary PDF: https://arxiv.org/pdf/2105.06419 . Read setup and information-loss/CMI discussion in §§II--III and conclusion. This supplies a physically meaningful interpretation of conditional information lost to a fresh environment, including quantum references. It does not supply the required all-blocklength signed-production comparison or capacity-tight profile constraint. No fluctuation theorem is used as a proof of our converse.

8. **Debbie Leung, John Watrous, On the complementary quantum capacity of the depolarizing channel, arXiv1510.01366.** Primary PDF opened: https://arxiv.org/pdf/1510.01366 . Used as provenance context for A's epolarizing/erasure comparison; A owns the full relevant reading and reconstruction. This audit's proof of maximal heralded identity success is self-contained and does not assume positivity of complementary capacity from NPT alone.

The branch's exact full-reference facts are reconstructed in PROOFS.md. C's ordinary quadratic enumerators are used only through its self-contained Pauli expansion/MacWilliams calculation, not through a classification of all stabilizer codes. The final tight rate remains open; no source is cited as establishing the missing fixed-density physical compensation theorem.
