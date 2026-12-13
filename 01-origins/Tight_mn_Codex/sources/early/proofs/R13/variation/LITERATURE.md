# Round 13 A：先检索的一手文献与适用范围

本分支先查阅并对照下列来源，然后独立推导本项目的 tilted score 更新。没有把文献对凸问题的全局保证外推到非凹的 $t=2I_c-S$。

| 一手来源 | 核查位置／可借鉴工具 | 对当前目标的限制 |
|---|---|---|
| Salek–Hayashi, *Relative-Entropy Geometry and Convergence in Nonconvex Wiretap Optimization*, arXiv:2610.18785v1, https://arxiv.org/html/2610.18785v1 | Proposition 2.1, Theorems 2.2–2.4，Section 2.7；精确相对熵余项、有限单步进展、支持面驻定与全局性区别 | 一般情形的目标单调和轨道收敛没有给全局最优；less-noisy 的全局结论仅适用于其受限凸参数化，不是本问题的 $t$ |
| Liu–Hayashi, *Conditions for Global Optimality in Quantum Arimoto-Blahut Algorithms*, arXiv:2609.09731v1, https://arxiv.org/html/2609.09731v1 | Lemma 11, Theorem 12, Theorems 15–16；约束法空间、驻点和有限差分误差证书 | 其全局误差上界明确假设目标凸；本文实际 $K_4$ 全秩严格局部极小点说明不能直接引入该假设 |
| Ramakrishnan–Iten–Scholz–Berta, *Computing Quantum Channel Capacities*, arXiv:1905.01286v4, https://arxiv.org/abs/1905.01286 | 量子 Blahut–Arimoto、less-noisy 情形的 coherent-information 计算 | 不给任意退极化 singlet tilted score 的全局优化保证，更不消去块长正则化 |
| He–Saunderson–Fawzi, *A Bregman Proximal Perspective on Classical and Quantum Blahut-Arimoto Algorithms*, arXiv:2306.04492v3, https://arxiv.org/abs/2306.04492 | 以镜像下降、相对光滑性解释量子 AB 及凸优化的误差率 | 提供几何语言，不提供当前目标的凹性或近最优补偿定理 |
| Fatkhullin–He, *Taming Nonconvex Stochastic Mirror Descent with General Bregman Divergence*, arXiv:2402.17722v1, https://arxiv.org/abs/2402.17722 | 非凸镜像法、Bregman forward-backward envelope、generalized proximal PL 条件 | 全局收敛依赖额外 PL 型误差界；正是当前不能免费假设的结构。这里没有把机器学习对象等同于量子信道容量 |
| Hirche–Rouzé–França, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, arXiv:2011.05949v4, https://arxiv.org/html/2011.05949v4 | Sections 2–4；相对熵／互信息 less-noisy 的等价描述，complete ordering 张量化，Theorem 4.11 的容量近似 | 普通 less-noisy 不自动张量化；complete/reference 条件不能由无参考二阶矩取代。当前未证明实际 $K_n$ 满足所需排序 |
| Lieb–Ruskai, *A Fundamental Property of Quantum-Mechanical Entropy*, Phys. Rev. Lett. 30,434 (1973), https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.30.434 | 强次可加性及条件熵凹性，支撑本文退化损失的凹性证明 | 基础熵定理，没有单独推出最终 additivity 或 finite-block modulus |
| Ruskai, *Inequalities for Quantum Entropy: A Review with Conditions for Equality*, arXiv:quant-ph/0205064, https://arxiv.org/abs/quant-ph/0205064 | 强次可加性、相对熵单调性及等号条件的自含论述 | 只用其基础不等式；没有从近似等号反推本项目所需的外部局部比较码 |

检索还覆盖了量子相对熵优化的 SDP／内点法（如 arXiv:2404.17016、2407.00241）；这些工具针对规定的凸相对熵程序。当前目标含正负熵组合，不能把更快求解一个凸松弛当成证明该松弛完备。

用于主控网页引用的已检索页面：`turn554view0`（2610.18785），`turn554view1`/`turn559view2`（2609.09731），`turn554view2`（1905.01286），`turn575view0`（2306.04492），`turn575view1`（2402.17722），`turn559view0`（2011.05949），`turn575search0`（Lieb–Ruskai primary PRL）。主控引用前应自行打开对应来源；文档中的标准链接可直接用于阅读。
