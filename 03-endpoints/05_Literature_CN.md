# 相关工作、物理解释与复核重点

检索与整理日期 2026-12-13。以下统一采用三种非恒等 Pauli 错误的总概率 p。不同预印本的计算精度和证书状态有差异。此处不主张原创性已经过完整优先权调查。

## 1　哪些来自已有文献

| 资料 | 在本题中的作用与边界 |
|---|---|
| [Smith、Smolin、Winter，The quantum capacity with symmetric side channels](https://arxiv.org/abs/quant-ph/0607039) | 引理 1、定理 2 给出单次带任意参考系统的互信息差变分式。这个辅助上界对多个信道相加。这里的上界部分也用望远镜直接覆盖真实输入。 |
| [Smith、Yard，Quantum Communication With Zero-Capacity Channels](https://arxiv.org/abs/0807.4935) | 用半擦除信道将私密信息转为相干信息。辅助下界直接调用前一行的变分式，无需把这些辅助传输资源算成免费物理信道。 |
| [Brown、Fawzi、Fawzi，Device-independent lower bounds on the conditional von Neumann entropy](https://arxiv.org/abs/2106.13692) | 相对熵的变分表示和 Kosaki 公式的联系。上界稿第 2 节用谱基直接证明所需积分，保留整个连续参数。 |
| [Zhu、Wang，Quantum incapacity from observable shadows](https://arxiv.org/abs/2607.24693) | 通过任意参考下的观测统计量比较，给出反可降解与 PPT 以外的零容量机制。一般 qutrit 例子不自动适用 qubit 退极化信道。 |
| [Hirche，Quantum estimation, channel orders, and private capacity](https://arxiv.org/abs/2610.03706) | 完全测量型 \(\chi^2\) 比较与相对熵次序的联系。引发了筛选不同度量参数的思路。 |
| [Agentic Information Theory，2026-12-12 的 codex-serial-r1 未审稿尝试](https://www.gokhanmergen.com/agentic-information-theory/problems/quantum-capacity-depolarizing.html) | 已给出辅助正性到 \(1/4\) 的论证、\((I+ZZ/2)/4\) 的中点测试和参考寄存器的二阶构造。已注明有限差分系数未控。本文沿用并重算这些步骤，新增精确的受控有理分式及尺度估计。该网页是研究日志，可能继续更新。 |
| [Kondra 等，Sharp Quantum Capacity Thresholds](https://arxiv.org/abs/2608.01308) | 第 (49) 式的 Pauli 上界给 \(Q\le[1-4p]_+\)。超过固定传输速率时的保真度强逆指数，与本文研究容量本身随 p 的消失速度是两个不同极限。 |
| [King，Hypercontractivity for semigroups of unital qubit channels](https://arxiv.org/abs/1210.8412) | 左端局部证明只需要 qubit 退极化在归一化 Schatten 范数下的 \(2\to4\) 超收缩。 |
| [Pelissetto、Vicari，Renormalization-group flow and asymptotic behaviors at the BKT transitions](https://arxiv.org/abs/1212.2322) | 标准 BKT 的关联长度本质奇点、重整化流和修正项。本文的平方根指数来自解析集中，尚无二维涡旋、普适刚度跳跃或对应的微观 RG 定理。 |

## 2　可达性与 Gaussian 极限

- [Krohn-Grimberghe，arXiv:2608.15870](https://arxiv.org/abs/2608.15870) 给出 \(n=45\) 的有限算术证书，单种错误率 \(0.064956\)，换到本题为 \(0.194868\)。这是明确的无辅助正容量点。
- [Ahmed 等，arXiv:2609.39747v3](https://arxiv.org/abs/2609.39747v3) 的定理 6 用固定激发截断的对称子空间转到玻色热衰减信道，报告阈值下界约 \(0.2029\)。定理中的固定截断与有限点数值的精度应分别核验。
- [Henry，Zenodo 24990550，2026-12-09](https://zenodo.org/records/24990550) 报告通过 mod-3 Fock 编码将正容量下界推进到 \(0.2072\)，并有 \(n=90,\ p=0.19675\) 的显式数值见证。前一个点报告的量级约 \(10^{-96}\) 是 Gaussian 端的正相干信息。它不直接给出每次 qubit 使用的正速率大小。本轮未独立复跑其高精度源码。
- [Lin，arXiv:2612.04887](https://arxiv.org/abs/2612.04887) 对加性 Gaussian 噪声用三分量压缩猫态取得 \(\sigma=0.6304\) 的证书，提示应区分单模 Gaussian 试探态与一般非 Gaussian 编码。该参数不是本题的 p。

特别要注意固定低激发极限本身的限制。采用真空协方差为 I 的约定，Ahmed 等的极限信道是
\[
 \mathcal G_\eta
 =\mathcal A_{(1+\eta)/(2\eta)}\circ\mathcal L_{2\eta^2/(1+\eta)}
 =\mathcal L_T\circ\mathcal A_{\eta/T},\qquad
 T=\eta-\frac{1-\eta}{2\eta}.
\]
第二个等式由 \(\mathcal L_t(V)=tV+(1-t)I\) 与
\(\mathcal A_g(V)=gV+(g-1)I\) 复合后比较线性部分与噪声协方差即得。若
\(p\ge \tfrac34(1-1/\sqrt2)=0.2196699\ldots\) 且 \(p\le1/4\)，则 \(0<T\le1/2\)。此时纯损耗的环境端持有透过率 \(1-T\) 的输出，再施加损耗就能模拟透过率 T 的输出。因此此 Gaussian 极限反可降解。这个限制亦见前述 Agentic 项目。它允许有限块修正、随块长改变的截断或其他非对称输入绕过，不能用它断定真实信道零容量。

## 3　物理图像中的两个不同尺度

右端有两个效应。相对于完全对称的克隆点，主输出相对环境中那份近似副本的优势至多是 \(O(\epsilon)\)。环境还可以使用其余量子自由度，因而单看两份副本会漏掉一笔非负的收益。保留这笔收益的反对称分量，就得到 (11) 中的双曲正切平方。每个方向只在一个宽度 \(O(\sqrt\epsilon)\) 的对数谱窗口内可能让 Bob 获胜。要把大部分质量放在这么窄的区间，Fourier 变量必须达到 \(O(1/\sqrt\epsilon)\) 的量级或更高。复解析性把可用的高频质量约束在指数尾里。辅助下界反过来设计一个有理函数实现这种集中。

这给出 BKT 型尺度类比，支撑这个类比的数学对象是**谱分辨率**。可以将 \(\log(1/Q_{\rm ss})\) 与 \(\log\xi\) 的增长阶作比较，但没有从中推出同一普适类。对原容量，若它在 \(1/4\) 前已归零，所有超多项式上界仍然成立。若它一路为正，也可能比辅助率小得多。即使知道函数值比任意幂小，也不能在未证明正则性时直接宣称每阶通常导数都存在。

左端有不同的证据。单移位、局部谱受限的多体输入都受到 \(j^{-1/2}\) 的似然配对损失。对它们，第一批能抵偿这项损失的重量在 \([\ln(1/g)+\ln\ln(1/g)+O(1)]/(2g)\)。上轮的多层随机子空间通过集体选择重叠事件改变这个成本。左端的一般匹配上界仍缺失。右端的频率是对数似然参数的对偶量，左端的 j 是 Pauli 字的重量。把二者视为同一个变量没有依据。

## 4　优先复核和下一步

1. 独立核对上界稿 (10) 中 \(\mathrm i\) 和两个左右乘次序，然后核对 (12) 的参考商空间范数与 Fourier 移线。把 \(\lambda\) 的窗口直接合并会导致参考维数失控。
2. 下界稿应检查正定扰动的两个不同小参数。若把滤波器系数大小忽略，所得仅是正性陈述。将主结论改到无辅助容量的关键工作是为同一真实输入构造全部位置的切割，总和须严格为正。
3. 若尝试提前零容量，优先研究 (16) 中按切割求和的额外代价。只量化最后一位的冗余度会碰到重复经典标签的反例。另一方向是在 (10) 舍弃的对称和标量残差中寻找对物理切割更强的约束。
4. 左端可从 (27) 入手，尝试将高 Bob 谱峰用软截断和多层条件化分离。只把全混态附近的等号结论套在整个码空间上，会漏掉高冗余码。完整强猜想仍须在 \(p_\times\) 对任意输入证明 \(D_E\le D_B\)，或找出反例。

