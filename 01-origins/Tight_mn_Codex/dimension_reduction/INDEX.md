# 所给降维方法的使用索引

[原始 ZIP](Dimension_reduction%281%29.zip) 和 [展开的全部原稿](original) 内容逐字节相同。以下按本题的证明依赖安排阅读。\(D\) 表示输出 qubit 数或桶数时，Hilbert 空间维数是 \(2^D\)。一个可实现的原环境 CPTP 读出与随机折叠的矩近似，是两种精度保证。

| 原稿 | 可以使用的内容 | 本题中的边界 |
|---|---|---|
| [approximate multiplicativity simplified](original/approximate%20multiplicativity%20simplified.tex) | 对两个固定次数 \(\le k\) 的算子、同一随机 \(\Phi\)，当 \(D\ge C_0 k^4\) 时 \(\mathbb E\|\Phi(AB)-\Phi(A)\Phi(B)\|_{2,\mathrm{tr}}^2\le C_1k^4D^{-1}\|A\|_{4,\mathrm{tr}}^2\|B\|_{4,\mathrm{tr}}^2\)。使用归一化迹与各自系统的 Schatten 范数。 | 适于固定 Pauli 检验的少数乘积。要估原根上的期望、谱或 cb 范数仍需转换。 |
| [pauli_folding_multifactor_proof](original/pauli_folding_multifactor_proof.tex) | 各 \(A_j\) 次数和 \(K\)，乘积保序且共享种子；\(D\ge36\,16^tK^4\) 时均方误差 \(\le108\,16^tK^4D^{-1}\prod_j\|A_j\|_{p_j}^2\)，\(\sum_j1/p_j=1/2\) 按原文的 Hölder 指数使用。 | 先冻结检验、顺序和度数；把标签数、乘积长度与全树预算写在证明里。 |
| [weighted_pauli_folding_proof](original/weighted_pauli_folding_proof.tex) | 忠实乘积参考 \(\sigma^{\otimes n}\) 的带权估计，常数依赖 \(\kappa=\lambda_{\max}/\lambda_{\min}\)、总次数与矩阶。 | 独立的错误概率给对角乘积权，但真实 \(\omega_{RE}\) 通常含大量非对角相干。使用相关根作权重需证明范数比较。 |
| [smolin_all_cuts_counterexample](original/smolin_all_cuts_counterexample.tex) | Pauli 子代数上的精确条件期望、匹配与对称性，特殊四方例子给适用边界。 | 可借鉴条件期望以得到原环境的物理分块；一般纠缠 Clifford 会改变独立去极化错误的物理重量。 |
| [channel_composition_dimension_reduction](original/channel_composition_dimension_reduction.tex) | Pauli 合成分布的卷积及其精确推前。 | 完整互补态依赖 \(\sqrt{w_ew_f}\) 和相干项。卷积保持不能推出 Umegaki 熵或最优码的保持。 |
| [qubit overlapping（文件名有前置空格）](original/%20qubit%20overlapping.tex) | 其中一特定映射把 \((I+Z_1)/2\) 送为最小本征值 \(-1/2+1/D\) 的算子。 | \(D>2\) 时这个映射不能直接实施 CP 仪器；若只搜索效应，可回到原模型验证效应的正性与归一化。 |
| [noisy_QMIP_EPR](original/noisy_QMIP_EPR.tex) | 固定有限游戏得分的正性、平方根与归一化修复。 | 用于同一个标量得分时较接近本题；对全部输入、高秩最优根和整树费用需额外证明。 |

余下的 qudit、多方、带权及正性研究保留在原包，便于按引理交叉查阅。最接近原作者目标的外部例子有 [Qin–Yao 的完全量子 noisy games](https://arxiv.org/abs/2211.10613)；其操作任务和允许输入范围与本题有别。项目本身的对照见 [R54](../sources/rounds/R54.pdf)。针对本题重推的原域证书、相位、符号和条件都在 [第 4 篇](../notes/04_transfer.md)。
