# 主控原始文献核查：哪些定理真正进入本轮证明

核查日期：2026-10-23。下面区分直接使用的已有定理、可迁移的设计思想、只作范围审查的新预印本。四路各自的 LITERATURE.md 还记录了具体阅读章节及不能跨越的假设。

| 原始文献 | 本轮实际使用 | 没有据此声称什么 |
|---|---|---|
| P. E. Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum 7, 1102 (2023), https://arxiv.org/abs/2208.12194 | 原文积分定理使矩阵 pencil 的正负部分可准确表示 Umegaki 相对熵；支撑条件逐一验证 | 不把经典对角化代替非交换定理 |
| C. Hirche, M. Tomamichel, *Quantum Rényi and f-divergences from integral representations*, CMP (2024), https://arxiv.org/abs/2306.12343 | Corollary 2.3 的正反向 hockey-stick 权重，以及 BKM χ² 的系数 2；由此另推有限带与 hard/soft 字典 | 不把 Petz χ²、RLD 或任意 Rényi 量混为一谈；signed 三项仍需真实支付 |
| F. Hiai, M. Mosonyi, M. Tomamichel, *Hockey stick f-divergences*, 2026 preprint, https://arxiv.org/abs/2607.08760 | 阅读原文引言、定义与扩展范围；确认二元检验表示在更广算子结构中的位置 | 本轮有限维核心证明不依赖其新扩展 |
| M. Berta, L. Lami, M. Tomamichel, *Continuity of entropies via integral representations*, IEEE TIT (2025), https://arxiv.org/abs/2408.15226 | 阅读原文主要半连续性定理及假设；启发直接处理量子熵而非先经典化 | 所需 domination 参数不能无证明改成 poly(n)；此论文没有代付我们的外部 deficit |
| F. Hiai, M. Mosonyi, *Different quantum f-divergences and the reversibility of quantum operations*, RMP (2017), https://arxiv.org/abs/1604.03089 | maximal f 等号比普通可恢复性弱；审查本轮 RLD/白化合同实例 | 不从 maximal/RLD 保持推出确定性 CPTP 恢复 |
| R. Kukulski, Ł. Pawela, Z. Puchała, *On the probabilistic quantum error correction*, IEEE TIT (2023), https://arxiv.org/abs/2206.05232 | 原文 Theorem 1 的概率精确纠错背景；复合 identity channel 的 Kraus 标量性在本文直接证明 | 不把环境成功旗标当免费传给 Bob，也不将概率恢复参数当容量公式 |
| I. Bardet, Á. Capel, C. Rouzé, *Approximate tensorization of relative entropy for noncommuting conditional expectations*, https://arxiv.org/abs/2001.07981 | 重新核对非交换 conditional expectation 的适用假设 | 没有构造出本问题所需 conditional expectations 与小常数，因而不直接套用 |
| C. Hirche, C. Rouzé, D. Stilck França, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, Quantum 6, 862 (2022), https://arxiv.org/abs/2011.05949 | 完全 less-noisy/order 需要保留 quantum memory；普通 one-block order 不够 | 不由三个单独 DPI 自动得到 signed tensorization |
| T. Cubitt et al., *Unbounded number of channel uses may be required to detect quantum capacity*, Nature Communications 6, 7739 (2015), https://arxiv.org/abs/1408.5115 | 有限 regularization 深度可能看不到正容量；容量计算需要有效尾而非形式极限 | 不是普通容量不可计算定理，也不排除固定退极化家族的有效收敛模 |
| S. Beigi, M. Tomamichel, *Strong Converses for Quantum Channel Capacities from Blowing-Up Lemmata*, 2026 preprint, https://arxiv.org/abs/2609.11771 | 阅读原文 blowing-up 与低度 Stinespring image-projector 构造；借用的是可考虑的算子近似思想 | 全文主定理未在本轮独立重证；其强 converse 门槛仍是未知 regularized Q，不等于已获得 finite-letter 收敛模 |
| T. V. Kondra et al., *Sharp Quantum Capacity Thresholds: Exponential Strong Converses for Degradable and Antidegradable Channels*, 2026 preprint, https://arxiv.org/abs/2608.01308 | 阅读原文 post-processing/AD 扩展与 Pauli 上界部分；记录外部 upper certificate 的可用位置 | U−a_n/n 的剩余可趋向 U−Q>0，不因显式就变成消失尾 |
| A. Agarwal et al., *Enhanced quantum capacity thresholds from symmetry*, 2026 preprint, https://arxiv.org/abs/2605.09138 | 阅读原文表示论、对称输入与简并的 lower-bound 机制；确认该任务是特定输入的可达性优化 | 不把 symmetric-subspace 编码家族当作覆盖完整 singlet 的 converse |
| A. Krohn-Grimberghe, *A certified lower bound on the quantum-capacity threshold of the depolarizing channel*, 2026 preprint, https://arxiv.org/abs/2608.15870 | 阅读原文 exact-arithmetic witness、证书格式与声明范围；借鉴把浮点候选转为有限整数比较的交付标准 | 没有在本轮复核其完整外部 payload；不将其 threshold 数值作为本轮新认证容量结果 |

这里的跨领域迁移包括：统计检验的 Neyman–Pearson 几何，算子 perspective 与信息几何，正 SDP 的 primal/dual 乘法机制，非凸优化中的 Bregman/Gibbs 预算，以及经典近似理论的低度多项式。它们用于寻找同一真实信道的可验证结构，不作为缺少假设时的类比证明。

项目本轮真正闭合的物理结论与未闭合桥梁分别见主文及每路 STATUS。没有一篇被检索到的文献直接证明本项目的 deficit-paid finite-band 不等式。
