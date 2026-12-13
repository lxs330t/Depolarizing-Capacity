# 一手文献检索与使用范围索引

检索日期：2026-10-20。本轮先检索，后提出各分支证明。表中是实际核查过的相关章节、定理或摘要，不声称逐页精读全部论文，也不声称完成穷尽的新颖性检索。分支的 LITERATURE.md 保留更详细检索记录；本表不用会话内检索 ID 作为永久引用。

| 方向／一手来源 | 核查位置 | 实际使用与不能越过的边界 |
|---|---|---|
| Salek--Hayashi, *Relative-Entropy Geometry and Convergence in Nonconvex Wiretap Optimization*, https://arxiv.org/html/2610.18785v1 | Sections 1.3、2.2--2.7、4 | 相对熵余项、有限更新、支持面收敛；一般非凸情形没有全局容量保证 |
| Liu--Hayashi, *Conditions for Global Optimality in Quantum Arimoto--Blahut Algorithms*, https://arxiv.org/html/2609.09731v1 | Theorem 12、Theorems 15--16 | 全局误差证书的凸目标前提必须保留，本题没有自动满足 |
| Ramakrishnan--Iten--Scholz--Berta, *Computing Quantum Channel Capacities*, https://arxiv.org/abs/1905.01286 | 原文 BA 框架与 less-noisy coherent information | 不同于 $2I_c-S$，也不自动处理正则化尾 |
| He--Saunderson--Fawzi, *A Bregman Proximal Perspective on Classical and Quantum Blahut--Arimoto Algorithms*, https://arxiv.org/abs/2306.04492 | 官方摘要、相对光滑框架；全文 HTML 访问失败的分支未导入其定理 | 作为几何背景，本轮有限更新另给自含证明 |
| Fatkhullin--He, *Taming Nonconvex Stochastic Mirror Descent with General Bregman Divergence*, https://arxiv.org/abs/2402.17722 | A 分支核查非凸镜像及 PL 条件 | 全局误差界是额外结构，不能把它当作任意容量目标性质 |
| Hirche--Rouze--Stilck Franca, *On Contraction Coefficients, Partial Orders and Approximation of Capacities for Quantum Channels*, https://arxiv.org/html/2011.05949v4 | Sections 2--4、6.2 | 普通、完整、全量子排序的量词区别；未证实际 $K_n$ 的所需排序 |
| Gao--Zhao, *Tight Entropy Contraction of Generalized Quantum Depolarization*, https://arxiv.org/html/2608.19685v1 | Section 3.4、Corollary 3.10 | reset 相对条件期望的熵收缩，不等于 Bob／环境的有符号比较 |
| Hiai--Mosonyi, *Different Quantum f-divergences and the Reversibility of Quantum Operations*, https://arxiv.org/html/1604.03089v4 | Section 3.3、Theorem 3.34、Section 4.2、Example 4.8 | maximal 与 Umegaki 的支持和可恢复性区别；本轮实际通道守恒定理另行推导 |
| Geng--Nair, *The Capacity Region of the Two-receiver Vector Gaussian Broadcast Channel with Private and Common Messages*, https://arxiv.org/html/1202.0097v1 | Section 2 因子化、倍增与旋转 | 借鉴极值研究策略；经典条件分布不是任意量子条件系统 |
| Nair, *Upper Concave Envelopes and Auxiliary Random Variables*, https://chandra.ie.cuhk.edu.hk/pub/papers/manuscripts/concenve.pdf | C 核查 Section 4.1 因子化链 | 本轮显式保留量子条件残项，没有导入同一因子化 |
| Winter--Yang, *Potential Capacities of Quantum Channels*, https://arxiv.org/abs/1505.00907 | contextual 任务与 Hadamard lift | 辅助任务上界未证明收敛到同一单向量子容量 |
| Berta--Sutter--Walter, *Quantum Brascamp--Lieb Dualities*, https://arxiv.org/html/1909.02383v3 | Theorem II.1、Fact II.2、Section II.3 | 指数对偶有用；一般量子张量化失败，非负系数前提须核对 |
| De Palma--Trevisan, *The Generalized Strong Subadditivity of the von Neumann Entropy for Bosonic Quantum Systems*, https://arxiv.org/html/2105.05627v2 | Theorem 1、quadrature 数据及有限能量条件 | CV／量子记忆工具；未建立当前任意 singlet 码的精确字典 |
| Fawzi--Kochanowski--Rouze--Van Himbeeck, *Additivity and Chain Rules for Quantum Entropies via Multi-index Schatten Norms*, https://arxiv.org/html/2502.01611v2 | Theorems 4.7、4.11、4.16，Corollaries 4.6、4.9 | 完全有界多指标范数与受约束优化条件熵；辅助系统与目标不同，尚缺到 $t$ 的比较 |
| Zhu--Mao--Fang--Wang, *Geometric Optimization for Quantum Communication*, https://arxiv.org/html/2509.15106v2 | Sections 4.2、4.5 | 实际有限块编码搜索和 amortization 范围；不自动给 tilted 目标的可加性 |
| Wu--Ma--Fullwood, *On Small Perturbations of Coherent Information*, https://arxiv.org/abs/2507.16920 | D 核查 Section III、Criteria 1--3 | 支持敏感扰动的相关工作；当前还须保留负输入熵项 |
| Audenaert, *A Sharp Fannes-type Inequality for the von Neumann Entropy*, https://arxiv.org/abs/quant-ph/0610146 | Theorem 1 | 实际输入、Bob、环境维数下的连续性；本轮取 $\delta\le1/2$ |
| Smith--Smolin--Winter, *The Quantum Capacity with Symmetric Side Channels*, https://arxiv.org/html/quant-ph/0607039v3 | Section IV、Eq.35 | 已知 no-cloning 直线，概率约定与本项目相同 |
| Bennett--DiVincenzo--Smolin, *Capacities of Quantum Erasure Channels*, https://arxiv.org/abs/quant-ph/9701015 | 原始擦除分支模型 | 本轮另证有限 tilted 基准；没有把旗标擦除模型当作无旗标退极化 |
| Hansen--Pedersen, *Jensen's Operator Inequality*, https://arxiv.org/abs/math/0204049 | 算子凸压缩形式 | A 第二遍完整推导其特定归一化缺陷等于实际环境 DPI 缺陷；该精确字典不是新上界 |
| Koashi--Winter, *Monogamy of Entanglement and Other Correlations*, https://arxiv.org/abs/quant-ph/0310037 | C 核查纠缠与优化经典相关的取舍 | 提醒量子条件化要付费，没有借此声称全码局部化 |

额外检索线索 arXiv:2610.04831 的全文未成功取回，本轮未使用其中定理。原始 9.30 资料与更早 zip 的底层归约仍作为继承前提，已保留在第十二轮完整包，而非声称本轮全部重新验证。

本轮所有关键新公式都有附录自含推导。文献工具的项目化重建与新的范围检验不等于原创优先权声明；没有查到一项结果，也不等于证明文献中从未出现。

