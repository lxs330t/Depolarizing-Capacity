# 主控文献核查：能引入哪些机制，哪些假设仍须自己证明

本轮先检索跨领域的一手文献，再开展共同停止过程与真实噪声的推导。下列条目是实际核查的定理和适用范围，不是声称这些文献已经解决退极化信道容量。各分支的 LITERATURE.md 给出进一步检索、具体定理位置和不适用原因。

## 1　相对熵张量化和耗散动力学

Ángela Capel, Angelo Lucia, David Pérez-García, *Quantum conditional relative entropy and quasi-factorization of the relative entropy*, arXiv:1804.09525v2, https://arxiv.org/pdf/1804.09525 。核查第 4.2 节定理 5（PDF 第 21 页）及第 4.3 节定理 7。定理 5 的系数为
\[
\bigl(1-2\|H(\sigma_{AC})\|_\infty\bigr)D(\rho\|\sigma),
\quad
H(\sigma_{AC})=
(\sigma_A^{-1/2}\otimes\sigma_C^{-1/2})\sigma_{AC}
(\sigma_A^{-1/2}\otimes\sigma_C^{-1/2})-I.
\]
它说明相对参考态的条件结构如何进入 quasi-factorization。正系数需要单独控制参考态的归一化相关；本问题的任意强相关近最优输入尚无这一控制，不能把该假设作为结论。我们由此改为对真实停止 instrument 的有符号信用进行比较。原文所用支持逆在其支持上理解，不能以最小特征值未知时假定多项式稳定。

## 2　一般量子相对熵链式法则

Kun Fang, Omar Fawzi, Renato Renner, David Sutter, *A chain rule for the quantum relative entropy*, arXiv:1909.05826, https://arxiv.org/pdf/1909.05826 。核查引言式（3）-（4）以及定理 3.5、推论 3.7 的范围。对一般信道，修正项是正则化的信道相对熵；单份修正项的普适形式有反例。该结果支持保留整个量子记忆，但不会自动消除我们要控制的正则化问题。

## 3　新的 single-letter 条件法则

Giulio Gasbarri, Matt Hoogsteder-Riera, *Single-letter Chain Rule for Quantum Relative Entropy*, arXiv:2510.16918v2（2026-05-25）, https://arxiv.org/html/2510.16918v2 。核查定理 1、2.2 和 2.3 节及定理 2。定理 1 使用依赖输入态的 POVM 诱导 Bayes 分支，而不是任意物理 Lüders 投影分支。第 2.3 节仍以正则化相对熵为最优态无关比较项；双参考 twisted recovery 也不一般保迹。本轮 C 分支严格区分两种分支，得到平均极分解输运的常数比较，没有宣称局部分块协变或 single-letter 容量。

## 4　Doeblin、局部替换与真实权重

Christoph Hirche, *Quantum Doeblin coefficients: A simple upper bound on contraction coefficients*, arXiv:2405.00105v2, https://arxiv.org/html/2405.00105v2 。核查命题 III.3 的 CP 替换分解及相关收缩系数范围。本轮不直接引用一个未证明的带条件记忆收缩结论；对随机交换比特，直接证明物理二粒子同时被替换时，该比特从完整参考和其余输出中消失，再由链式法则推出所需不等式。真实参数系数是 \((4p/3)^2\)。

## 5　二元信息合并与量子旁信息

Christoph Hirche, David Reeb, *Bounds on Information Combining With Quantum Side Information*, arXiv:1706.09752v2, https://arxiv.org/pdf/1706.09752 。核查定理 VI.1 与 VI.3：输入是两个独立二元 cq 态（后者还要求同分布）。本问题的两个 singlet 码块允许任意联合输入，不能把独立性从噪声的独立性推出。文中用二元信息和恢复性建立严格改进的思路有启发，但不能直接替换本轮的联合重优化不等式。

## 6　通信优化中 amortization collapse 的具体定义

Chengkai Zhu, Hongyu Mao, Kun Fang, Xin Wang, *Geometric optimization for quantum communication*, arXiv:2509.15106v2, https://arxiv.org/html/2509.15106v2 。本轮 C 分支核查该文定理 2、附录及 Remark 4（式 144）。该文的 channel coherent-information amortization 定义与携带 Alice/Bob 内部量子旁信息的熵资源差不同。Remark 4 本身明确区分两种定义。因此不能用它取消我们强相关输入中的内部条件系统。

## 7　停止时间与鞅文献

Gonzalo Manzano, Rosario Fazio, Édgar Roldán, *Quantum martingale theory and entropy production*, arXiv:1903.02925, https://arxiv.org/abs/1903.02925 。A、D 分支核查其平稳过程和熵产生鞅的假设。本轮得分不是该文的轨迹熵产生。我们实际使用有界单步有符号回报和显式几何尾，自行证明有限截断及极限，不以“可用 optional stopping”代替证明。

## 阅读后形成的具体取舍

本轮真正引入的是：精确二元信息账目；保留参考的停止 instrument；物理输入分支与 Bayes 分支的谱配对；真实噪声环境的可区分信用。一般熵张量化、信息合并和鞅定理只提供方法候选；它们要求的相关控制、独立性和轨迹结构都没有被默认满足。所有新的有限结论均在对应证明中从实际模型直接推出。
