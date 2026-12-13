# C 分支一手文献核查与实际采用范围

本分支先检索原始研究论文，再构造本题的全参考比较。以下区分读到的原文、可用启发、实际导入结果与不能跨越的假设。公式 C1—C46 的本题推导在 `PROOFS.md` 自含给出；未把任何启发性类比记作已证明的物理补偿。这里不主张文献优先权。

## 1. 经典信息论：凹包分解与最优点的两个副本

Yong Geng, Chandra Nair, *The capacity region of the two-receiver vector Gaussian broadcast channel with private and common messages*, arXiv:1202.0097v1.

原文：[arXiv HTML](https://arxiv.org/html/1202.0097v1)。已核对 Section 2，特别是 Claim 3 的乘积信道互信息展开、Claim 5 的上凹包分解及其条件变量、Gaussian doubling 的独立性步骤。启发是把联合收益写成保留条件变量的精确式，再由最优性压紧。此文的辅助变量是经典条件变量，其 Markov 结构和 Gaussian 噪声的旋转闭合不可直接替换成量子记忆或 singlet 通道；本分支没有移植其因子化不等式。

检索记录：`turn648view0`、`turn650view3`。

## 2. 量子旗标扩展：辅助上界与原通道必须付差值

Farzad Kianvash, Marco Fanizza, Vittorio Giovannetti, *Bounding the quantum capacity with flagged extensions*, arXiv:2008.02461v2 (2022).

原文：[arXiv HTML](https://arxiv.org/html/2008.02461v2)。已读 Sections 2—3 及 Proposition 3.1；核查旗标混合信道定义及可降解性的充分条件。采用的结构是显式保留再忘掉经典标签。本题只用自证的差值 \(2I(R:Z|B)\)，逐个支付重量标签与 Pauli 耦合标签。不推断本题辅助通道可降解，也不从 coherent information 性质推出倾斜得分 \(2I_c-S\) 的可加性。

检索记录：`turn611view0`、`turn651view0`。

## 3. 统计力学：正则／微正则等价不能被当作全码范数界

Fernando G. S. L. Brandão, Marcus Cramer, *Equivalence of Statistical Mechanical Ensembles for Non-Critical Quantum Systems*, arXiv:1502.03263v1 (2015).

原文：[arXiv HTML](https://arxiv.org/html/1502.03263v1)。已核对 Theorem 1、Proposition 2 和 finite-correlation-length 假设。结果比较许多体态在小空间区域上的边缘，要求局部 Hamiltonian 与相关长度条件；本题需要对任意完整码输入、任意参考和 Bob 旁观系统一致成立。故未导入其定理。真正采用的是独立构造的固定重量 Pauli 耦合和条件熵账本；它无需热态或空间聚类假设。

检索记录：`turn611view1`、`turn630view2`、`turn651view2`。

## 4. 规范纯化、算子 Schmidt 与 reflected entropy

Souvik Dutta, Thomas Faulkner, *A canonical purification for the entanglement wedge cross-section*, arXiv:1905.00577v1 (2019).

原文：[arXiv PDF](https://arxiv.org/pdf/1905.00577)。已核对 PDF pp. 2、6 的规范纯化与 reflected entropy 定义，包括 Eqs. (1.1)—(1.3)、(2.1)—(2.4)。采用有限维 \(|\sqrt\tau\rangle\!\rangle\) 与 \(S(A_1R_1)\)；自证其参考边缘、算子 Schmidt 解释、\(I(A_1:A_2)\le S_{\rm ref}\) 与粗类预算。不采用 holographic area、半面积或 entanglement-wedge 假设，也未假定本题最大点的 reflected entropy 小。

检索记录：`turn620view1`、`turn651view1`。

## 5. 纠缠／经典相关的互补：优化 ensemble 与固定列表不同

Masato Koashi, Andreas Winter, *Monogamy of Entanglement and Other Correlations*, arXiv:quant-ph/0310037v1 (2003; journal 2004).

原文：[arXiv PDF](https://arxiv.org/pdf/quant-ph/0310037)。已核对 Theorem 1、测量优化的 \(I^{\leftarrow}\) 定义和证明的纯化／ensemble 步骤。该恒等式连接纠缠形成与互补系统的优化经典相关。它说明本题的负向 Holevo／CMI 项应被保留，却未给固定 \(I,F\) 平方根列的逐实例高性能保证。未用优化测量的结论代替可计算有限列表，更未把它变为协议的免费通信。

检索记录：`turn648view1`、`turn650view0`。

## 6. 纠缠辅助：正则化存在性不能替代单块、噪声加权见证

John A. Smolin, Frank Verstraete, Andreas Winter, *Entanglement of assistance and multipartite state distillation*, arXiv:quant-ph/0505038 (2005).

原文：[arXiv PDF](https://arxiv.org/pdf/quant-ph/0505038)。已核对 Theorem 1、Section III 的多副本辅助协议及 Section IV 的 channel-with-helper 应用。其最优正则化辅助率为两个边缘熵的较小者，但允许第三方测量与宣布结果，并取渐近多副本极限。本题没有该免费 helper，目标又是实际噪声后的 \(2I_c-S\)。因此此定理只作为避免误用的边界；本分支不把它导入单块固定列表比较。

检索记录：`turn630view1`、`turn648view2`。

## 7. 纯态 ensemble 分类：只核对到元数据和摘要

L. P. Hughston, R. Jozsa, W. K. Wootters, *A complete classification of quantum ensembles having a given density matrix*, Physics Letters A 183 (1993), 14–18.

原始出版社：[DOI 页面](https://www.sciencedirect.com/science/article/pii/0375960193908809)。出版社全文访问返回 403；仅核对书目信息与摘要，未宣称完整审阅其证明。C22—C24 的固定列 ensemble 身份 \(\sum_j\sqrt\omega U|j\rangle\langle j|U^\dagger\sqrt\omega=\omega\) 独立自证，不依赖导入该分类定理。尤其不允许把任意 ensemble 的存在性误写成已找到噪声下的局部最优输入。

检索记录：`turn618search0`；访问限制 `turn619view1`。

## 8. 可实际继承的结构与剩余文献缺口

本分支继承的共同逻辑是：精确条件熵账本、明确可计算的固定纯态 ensemble、完整混态参考和 paid flag transfer。未发现能直接证明实际中心重量通道对全部原始联合最大点的 C43 补偿的已核验定理。

后续检索若围绕 reflected entropy、assistance、凹包或统计决策继续展开，必须回答固定有限列表在**实际加权物理信道**中的表现；仅有 ensemble 存在性、Gaussian 表示、边缘熵相近、平均错误或低熵标签，都不足以补齐这个缺口。
