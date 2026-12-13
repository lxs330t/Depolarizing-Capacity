# 阅读说明与结果分级

这份报告记录单向 noisy-EPR 任务 tight \(\sup m/n\) 的第十七轮研究。本轮按四个分支推进：有限近最优性、真实重数核、局部重优化与独立反例审查。记录日期为 UTC 2026 年 10 月 20 日。

**最终 tight rate 仍开放。没有得到新的容量数值区间，也没有证明有效的 \(\mathcal G_n\) 衰减速度。** 本轮新增内容是可核查的有限信息不等式、真实量子反向过程及其交换生成元、优化见证的正部面积接口，以及排除过强比较的实际近最优反例。它们的完整推导均收录在后文。

## 先定义物理模型

噪声采用总非恒等 Pauli 概率
\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\quad p\in I\Subset(0,1/4).
\]
不以单个 \(p=1/5\) 作为定理判据。令偶数 \(n\) 的完整 singlet 输入空间为 \(A_n=M_{n,0}\)，物理嵌入为 \(V_n\)，
\[
K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\]
对输入 \(\tau\)，\(R\) 是其完整纯化，\(E\) 是真实完整互补，
\[
\ell_p(\tau)=I(R:E),\qquad
t_{n,p}(\tau)=2I_c(\tau,K_{n,p})-S(\tau)=S(\tau)-2\ell_p(\tau).
\]
定义
\[
a_n(p)=\max_{\tau\in\mathcal S(A_n)}t_{n,p}(\tau),\qquad
b_n(p)=\max_{\tau\in\mathcal S(A_n\otimes A_n)}t_{K_{n,p}^{\otimes2}}(\tau),
\quad\mathcal G_n=b_n-2a_n.
\]
完整 \(A_{2n}\) 比 \(A_n\otimes A_n\) 大，二者的融合代价不能忽略。

沿用的操作与极限归约为
\[
R(p):=\sup m/n=D_\to(\rho_p)=Q(\mathcal N_p)=\lim_n a_n(p)/n.
\]
这是此前固定任务中的前提，不是本轮新证明。因此 \(\mathcal G_n/n\to0\) 已经定性成立；真正缺少的是不借用未知 \(Q\) 的显式收敛模，以及与可达率的匹配。

## 本轮最重要的三个正面结果

**一，任意外部量子条件下，目标接近输入条件熵的程度直接由泄漏控制。** 对同一输入的纯化 \(CWA\)，
\[
\boxed{t_K(A|C)-S(A|C)=2[I(C:E)-I(W:E)],\qquad
|t_K(A|C)-S(A|C)|\le2\ell.}
\]
其中 \(t_K(A|C)=2S(B|C)-2S(E|C)-S(A|C)\)，\(\ell=I(CW:E)\)。对任意外部扩张 \(CYA\)，若 \(u=I(Y:A|C)\)，则
\[
0\le t_K(A|CY)-t_K(A|C)+u\le4\ell,
\]
\[
\boxed{t_K(A|CY)-t_K(A|C)\le\min\{3u,4\ell-u\}\le3\ell.}
\]
这无需全态迹距离解耦。对于此前 \(\ell=o(n)\) 的原近最优序列，所有兼容外部条件的误差都统一为 \(o(n)\)，但其有效速度尚未知。它不允许把局部边缘的完整泄漏替换为整个联合输入的泄漏。

**二，真实重数跃迁具有量子详细平衡；均匀参考 Petz 回流产生明确的交换噪声。** 设总自旋载体维数 \(d_j=2j+1\)，重数维数 \(m_j\)，则
\[
(Q^h_{k\leftarrow j})^*=\frac{d_k}{d_j}Q^h_{j\leftarrow k},\qquad
\Lambda^h_{j\leftarrow k}=\frac{m_k}{m_j}(\Lambda^h_{k\leftarrow j})^*.
\]
右式是保持均匀重数参考的真实 CPTP Petz 反向。令 \(\mathcal R_s\) 为完整 Bob 到合法 singlet 输入的均匀参考 Petz map，\(\mathcal P_s=\mathcal R_s K_s\)，则
\[
\boxed{\left.\frac{d\mathcal P_s}{ds}\right|_0
=\frac2{n+4}\sum_{i<j}(\operatorname{Ad}_{U_{ij}}-\mathrm{id}),}
\]
\[
\boxed{\|\mathcal P_s-\mathrm{id}-s\mathscr G_n\|_\diamond
\le\frac{45n^2-33n}{16}s^2.}
\]
\(U_{ij}\) 是物理交换在完整 singlet 重数空间上的表示；\(s=-\ln(1-4p/3)\)。它给出真实非交换逻辑噪声的局部几何。误差要求 \(ns\) 足够小；\(\mathcal P_s\) 本身不是有限时间交换半群。实际高秩单错误纠正码进一步校准：均匀参考 Petz 与码参考自适应恢复可能具有不同的一阶 fidelity 损失，不能互相替代。

**三，推进有效增益界不必先控制随噪声变化的最优态族。** 在 \(x=h_4(p)\) 坐标，对固定联合输入定义
\[
f_\tau(x)=\frac{t_{K_{n,p(x)}^{\otimes2}}(\tau)-2a_n(p(x))}{n}.
\]
每个 \(f_\tau\) 都是 4-Lipschitz。若对每个查询点所需的一族固定 \(\varepsilon\)-近最优见证，能独立证明
\[
\sup_{\tau\in W}\int_J[f_\tau(x)]_+dx\le A_n,
\]
则在距离边界为 \(d>0\) 的内部区间，只要 \(A_n\le4d^2\)，
\[
\boxed{\mathcal G_n(p)/n\le\varepsilon/n+2\sqrt{A_n}.}
\]
这项条件性桥梁已经证明；实际衰减的面积预算没有证明。正部不可删除，也没有交换最大值与积分。

## 对核心困难的修正定位

“外部量子记忆难以控制”不是足够精确的表述。上面的泄漏定理已经控制兼容的外部量子条件。局部 reduction 面对的另一块 Bob 输出，是从被共同优化的输入内部产生的因果条件；局部边缘的纯化包括另一块输入，故其泄漏可以广延。

本轮把得分差精确展开为：未被测量记录提取的输入相关、条件环境相关、Bob 保留相干的负项，以及合法局部重优化信用。不能分别把这些量都要求为次线性；它们可以各自广延而在总目标中抵消。详见主控整合和 C 分支的因果分解。

## 两条严格排除的捷径

1. 全输入域的统一 tilted 比较会迫使 \(t\) 凹并把最优点平均到均匀 singlet。实际均匀输入的得分率为 \(1-2h_4(p)+O(\log n/n)\)，它在明确参数区间、明确有限块长就与最大值相差线性规模。故只能考虑受控支持、实际可达族或带重优化信用的比较。
2. 即使绝对得分缺口趋于0，相关 Petz 滤波器的最坏范数仍可指数大。本报告给出实际 \(A_n\otimes A_n\) 中的构造，其得分缺口不超过 \(2/n+3h_2(n^{-2})\)，但
\[
D_{\max}(\tau\Vert\tau_1\otimes\tau_2)\ge2n-O(\log n).
\]
因此不能从近最优性直接支付最坏滤波范数。概率权重、平滑和有符号补偿仍未被排除。

## 文献与验证的归属

本轮查阅量子信道比较、observable shadows、熵增益与恢复、完全熵不等式、量子 Brascamp–Lieb、量子信息 combining、纠缠与经典相关互补、调谐半群，以及对称群 Kronecker 分解的一手材料。报告列明实际读取位置与不能迁移的假设，不声称穷尽文献。

特别区分：近期 entanglement cost 的精确结果不等于本任务 distillation/capacity 的精确结果；完全物理置换不变输入的定理不覆盖任意 singlet 重数输入；已知 Kronecker 公式的引用不算本轮新定理。

三个标准库精确脚本分别检查真实四-qubit矩阵与交换生成元、实际近最优障碍的基础证书、以及完整有限 Kronecker 字符与谱维数。全块长命题由解析证明支持，不由有限数值外推。

## 本轮仍明确开放的三个问题

- 对实际近最优输入，证明有符号因果条件项能够由合法局部重新优化支付，并具有显式可累计误差。
- 得到上述固定见证正部面积的衰减预算，或等价强度的有效噪声缓冲界。
- 将有效 converse 与同一物理模型中的可达结构匹配，识别最终 tight rate。

报告后续依次给出主控整合、四分支完整证明、谱接口、严格近最优滤波障碍、独立审查及一手文献核对。所有未证明的候选界均明确标为开放。
