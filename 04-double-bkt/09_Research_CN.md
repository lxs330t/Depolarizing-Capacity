# 文献核查、证据分级及仍待解决的命题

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
