# 主控一手文献核查与导入边界

检索和核查日期：2026-10-20。四分支各自的 LITERATURE.md 列出其完整来源。此表只补充主控实际阅读并用于本轮整合的来源，以及最容易误用的技术范围。不是穷尽式优先权检索；本轮不声明相关一般工具为原创。

| 来源 | 实际核查位置与使用 | 没有导入的结论 |
|---|---|---|
| Nathan Ross, *Fundamentals of Stein's method*, [arXiv:1109.1880](https://arxiv.org/pdf/1109.1880), Probability Surveys 8 (2011), DOI 10.1214/11-PS182 | 主控读取原 PDF 的 Lemma 2.5(2)，正态 Stein 解的二阶导数因子至多二；R7 的第三绝对矩估计由此逐项另行推导 | Theorem 3.2 原文含第四矩项，不能把它误引为本轮的第三矩公式；计数的 Wasserstein 近似也不是总变差近似 |
| I. Devetak, *The private classical capacity and quantum capacity of a quantum channel*, [quant-ph/0304127](https://arxiv.org/pdf/quant-ph/0304127) | Theorem 5、其直接编码证明和 Proposition 7：coherent information 可达与正则化容量公式；T13 只计算单 qubit 最大混合输入的 \(1-h_4(p)\) | 正则化公式不提供本题的有效块长；未把量子容量与 Holevo 经典容量混为一谈 |
| I. Devetak and A. Winter, *Distillation of secret key and entanglement from quantum states*, [quant-ph/0306078v1](https://arxiv.org/html/quant-ph/0306078v1) | Theorem 10：单向 hashing inequality；作为操作方向和已知可达率的独立校准 | 单向与双向可达集合没有被等同；不以该定理替代 singlet 极限的历史归约 |
| B. Schumacher and M. D. Westmoreland, *Optimal signal ensembles*, [quant-ph/9912122v1](https://arxiv.org/html/quant-ph/9912122v1) | Sections 3--5，信息半径与最佳平均输出；B 独立推导其在指定 Bob 线性化中的精确作用 | \(2\chi(K)\) 是该松弛的值，不能把它当成本题倾斜目标的相同最优值 |
| P. Faist and S. Khatri, *Maximum channel entropy principle and microcanonical channels*, [2508.03994v1](https://arxiv.org/html/2508.03994v1) | 分别检查 Theorem 6.1 的一般信道 CP-order postselection 与 Theorem 6.8 的指定 iid 纯化输入、单拷贝热化 | 不将整个论文误称为仅研究 iid 输入；也不将单拷贝热化或 CP 支配直接读作本题全局有符号熵补偿 |
| O. Fawzi, J. Kochanowski, C. Rouzé and T. Van Himbeeck, *Additivity and chain rules for quantum entropies via multi-index Schatten norms*, [2502.01611v2](https://arxiv.org/html/2502.01611v2) | Definitions 4.14--4.15 与 Theorem 4.16 的线性限制、任意辅助系统和 CB 范数乘法性 | 未证明规范纯化约束下的 \(2I_c-S\) 等于其中某个范数，故不导入倾斜得分可加性 |
| S. Dutta and T. Faulkner, *A canonical purification for the entanglement wedge cross-section*, [1905.00577](https://arxiv.org/pdf/1905.00577) | 原 PDF Section 2，规范纯化、参考边缘转置、reflected entropy 及 \(I\le S_{\rm ref}\) 的一般有限维证明 | 本题没有 holography、几何态、Markov 或小 reflected entropy 假设；C 的界由基本熵公式重新推导 |
| G. Smith and J. A. Smolin, *Additive extensions of a quantum channel*, [0712.2471v1](https://arxiv.org/html/0712.2471v1)；F. Kianvash, M. Fanizza and V. Giovannetti, *Bounding the quantum capacity with flagged extensions*, [2008.02461v2](https://arxiv.org/html/2008.02461v2) | 旗标扩展、适用的退化／可加前提；本轮旗标损失另以完整参考条件互信息精确支付 | 未证明实际重量层退化，未将低熵旗标视作免费输入适应或自动 single-letter 化 |

关于 coupling 的检索还检查了 [arXiv:1303.3235](https://arxiv.org/abs/1303.3235)、[1901.07530](https://arxiv.org/abs/1901.07530) 的摘要，以及 [2509.19598v1](https://arxiv.org/html/2509.19598v1) 的 Theorem I.1。它们通常优化联合耦合熵。本轮比较使用的是差分变量 \(QP^\dagger\) 的熵，不是同一个优化目标，也不是 KL 正则化运输代价。本轮无需声称或求解最优差分熵耦合，显式嵌套支持耦合已经足够。

跨统计力学、算子空间和连续变量的检索改变了研究对象的表示，但没有消除其量子优化约束。真正导入的工具只在上述明确范围内使用；本轮新推导、独立核查和开放桥梁分别列于各证明章及最终审查。外部原文仅作链接索引，不将未经许可的论文全文重新打包。
