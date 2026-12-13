# 主控一手文献核查：导入内容与适用边界

本轮检索覆盖量子容量／统计比较、信息组合、非交换熵因子化、连续变量熵功率、经典随机局部化与总自旋随机过程。以下不声称穷尽所有文献。未获得正文的条目只作线索，不导入未阅读的定理。分支 LITERATURE.md 另保留其实际阅读范围。

## 1. Hirche--Rouze--Stilck Franca (2022)

《On contraction coefficients, partial orders and approximation of capacities for quantum channels》，Quantum 6,862，arXiv:2011.05949v4。

一手全文：https://arxiv.org/html/2011.05949v4；PDF：https://arxiv.org/pdf/2011.05949。

主控实际核查 Section2.1 量词区分、Lemma2.1、Lemma3.1 及其证明、Theorem4.11 和其引用的容量适用条件。其 complete less-noisy 张量化证明通过替换第一块后把其余输出纳入量子参考，再替换第二块；普通经典 ensemble 比较无法自动承担这一参考扩张。本文不证明实际 K_n 满足该论文的 complete 或 fully-quantum 条件，不据此导入其 single-letter capacity 后果。本轮固定参考最大点相对熵条件明显弱于统一的 complete 信道序。

## 2. Winter--Yang (2016)

《Potential capacities of quantum channels》，arXiv:1505.00907v5。

一手入口：https://arxiv.org/abs/1505.00907。

主控阅读原始摘要与范围；C 分支核查 Hadamard strong additivity 的导入条件。Potential capacities 正是“在任意背景信道中多贡献多少”的比较；该量一般仍困难。Hadamard coherent-information additivity 不蕴含本项目 tilted score t=2Ic-S 的可加性。C 给出独立、显式的相位翻转反例，不把它误称为实际退极化 singlet 反例。

## 3. Ahmed--Smith--Wu (2026)

《Single-letter one-way distillable entanglement for non-degradable states》，arXiv:2603.23417v1。

一手全文：https://arxiv.org/html/2603.23417v1。

主控核查摘要、informationally-degradable 定义(23)及 PropositionIII.3 的量词。该工作给出一类强量子信息优势条件下的单向蒸馏可加性，也研究特定旗标结构和 spin alignment。不能因为实际输出具有 spin 旗标就认定满足其 degradability 或 alignment 假设。其 Renyi-2 结果也不替代本目标的 von Neumann 条件熵。

## 4. Hirche--Reeb (2018)

《Bounds on Information Combining With Quantum Side Information》，arXiv:1706.09752v2，IEEE TIT64,4739--4757。

一手入口：https://arxiv.org/abs/1706.09752。

主控核查原始摘要：二元经典输入组合、量子侧信息、已证近最优界与仍为猜想的最优界明确分开。本轮不把其二元 cq 假设套到任意非交换重数输入；保留其“先证明条件信息组合机制，再讨论编码”的研究架构启发。

## 5. 连续变量条件熵功率

De Palma--Trevisan，《The conditional Entropy Power Inequality for bosonic quantum systems》，arXiv:1706.00440；De Palma--Huber，《The conditional entropy power inequality for quantum additive noise channels》，arXiv:1803.00470；De Palma，《The Entropy Power Inequality with quantum conditioning》，arXiv:1808.08231。

一手入口：https://arxiv.org/abs/1706.00440；https://arxiv.org/abs/1803.00470；https://arxiv.org/abs/1808.08231。

主控检索到原始摘要及作者机构条目；1706.00440v4 HTML 访问失败，未导入未读的定理常数。这些结果具有指定 bosonic / classical mixing 与条件独立性假设。本问题任意跨块输入不满足相应条件独立性，且 spin 旗标的连续极限不是全重数信道的 bosonic Gaussian 化。新的有限 generator 误差只覆盖经典自旋标签的光滑观测，不自动覆盖熵或量子条件相关。

## 6. 新近非交换因子化线索

Dong--Gao--Ou--Yao--Zhou，《Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups》，arXiv:2606.17729v3；原始入口 https://arxiv.org/abs/2606.17729。

主控核查最新原始摘要；该 v3 明确加强 qubit PODS 情形。未获得 HTML 正文，本轮不导入其具体证明。Hypercontractivity / log-Sobolev tensorization 的对象不是本项目带真实互补减项的 t；不能将普通熵收缩直接相减得到条件泄漏的 signed 控制。

Gao--Wang，《Quantum Entropy Contraction and Factorization from Hypercontractivity》，arXiv:2609.20753。检索摘要指向“平均两个条件期望”的因子化；abs/html 获取失败，本轮仅作线索，不导入正文结论。

## 7. 随机局部化与表示随机过程的跨领域线索

《Factorizations of relative entropy using stochastic localization》，2026 出版条目给出经典 spin systems、弱相互作用和 approximate Shearer 假设。本轮未获得原始全文，不导入其定理。经典依赖条件不能视为量子重数相关的自动替代。

Marco S. Bianchi，《Birth and Death in Two-color ABJM》，arXiv:2609.05653，原始摘要涉及两行 Young 图的可逆 birth--death、Racah 模态及 radial OU 极限。其物理生成元与本项目不同，不能直接引用其速率；本轮自旋生成元由真实局部退极化和 shared-rest-spin 分解独立推导。该线索只说明同一表示几何在不同动力学中可能产生相近的连续径向结构，不构成定理转移。

## 8. 已有第十五轮基础

实际 Bell folding 的同族边缘、Frenkel 相对熵矩阵铅笔公式以及一般量子记忆局部响应定理，沿用第十五轮已核查的证明和原始来源。本轮不把它们列为新增成果。Devetak coding theorem 只用于有限 Ic<=nQ 与已声明的可靠编码推论；singlet 特定操作极限是另一个继承前提。

最终文献判断：可以借鉴 complete 比较的证明架构、条件熵流与表示随机过程；没有找到可直接代入并闭合实际 K_n 有效联合增益的现成定理。本轮的具体数学结论由完整证明承担，不由“跨领域类比”承担。
