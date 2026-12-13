# 主控一手文献核查：跨领域工具与准确迁移范围

检索与读取日期：2026-10-21。全文读取范围、已知定理与本任务新增推导分别列出；仅看摘要的来源明确注明，不作为已读全文定理。四分支另各有详细文献表。未检索到同一句表述不构成原创优先权声明。

## 1. 正态逼近及连续变量接口

Nathan Ross, *Fundamentals of Stein's method*, Probability Surveys **8**, 210-293 (2011), https://arxiv.org/pdf/1109.1880 。主控读取概率度量定义、Lemma2.5(2)、Theorem3.1及独立和的上下文；kernel与audit另独立读同一原文。实际使用的外部输入仅是1-Lipschitz测试的Stein解满足 ||f''||<=2。G18.4-9明确给出leave-one-out三阶矩计算及clip/round误差；没有把原文不同的四阶矩Theorem3.2错引为本轮三阶矩界。新的量子接口来自实际shell displacement和带旗标CMI，非Ross原文的量子定理。

Joel A. Tropp, *User-Friendly Tail Bounds for Sums of Random Matrices*, Found. Comput. Math. **12**, 389-434 (2012), https://tropp.caltech.edu/papers/Tro11-User-Friendly-preprint.pdf 。主控读取Theorem4.1及Eq.(4.2)-(4.4)；A/D读取证明和积分尾上下文。采用已知matrix Gaussian series tail，并在A18.36自行证明实际量子块的方差和<=I。输入支撑维数d出现在对数中，量子记忆维数m已由共同平方和消去。该外部尾界不保证实际内部态具弱相关sandwich。

## 2. microcanonical channel 与表示结构

Philippe Faist and Sumeet Khatri, *Maximum channel entropy principle and microcanonical channels*, https://arxiv.org/html/2508.03994v1 。主控读摘要、结果概览、Theorem6.1 constrained channel postselection及Corollary6.2的iid-input陈述。其Schur-Weyl/type方法启发保留operator-valued shell；没有将iid输入或固定局部维数的结论升级为本任务任意高秩singlet输入。我们的Pauli count只有N+1标签，完整量子shell仍保留，故相关信息量的有限误差另有直接证明。

近期算子可模拟、PODS及entropy-cost semigroup文献曾一并核查；本轮未从中调用一个适用于当前非平稳全参考signed-score的现成converse。具体沿用限制在各分支文献表及前轮基础中说明。

## 3. 恢复、retrodiction、相对几何及量子条件

M. Junge, R. Renner, D. Sutter, M. M. Wilde, A. Winter, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, AHP **19**, 2955-2978 (2018), https://arxiv.org/pdf/1509.07127 。主控核查Theorem2.1、Remark2.2及Corollary4.1/4.2，B/D详细核查shared modular-time预算。固定参考的DPI缺口恢复定理不等于随n一致的Petz映射稳定性，也不能把内部相关缺口删除。

A. J. Parzygnat and F. Buscemi, *Axioms for retrodiction: achieving time-reversal symmetry with a prior*, Quantum **7**,1013 (2023), https://arxiv.org/html/2210.13531v2 。主控读摘要、引言和结果概览；B读Sec.3/4及AppendixC。普通态相对Petz的两时刻cocycle是已知背景；不能把平均rotated recovery当作自治半群或无条件因子化。

C. Hirche, C. Rouzé, D. Stilck França, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, Quantum **6**,862 (2022), https://arxiv.org/html/2011.05949v4 。A实际核查complete/fully quantum量词和tensorization。这里一个最大点的普通Hessian不是全域complete less-noisy序；本轮只在受控路径证明有限提升。

N. Datta, F. Hirche, A. Winter, *Convexity and Operational Interpretation of the Quantum Information Bottleneck Function*, https://arxiv.org/html/1810.03644v3 ，以及M. Hayashi, Y. Yang, *Efficient algorithms for quantum information bottleneck*, https://arxiv.org/pdf/2208.10342v2 ，J. He, J. Saunderson, H. Fawzi, *A Bregman Proximal Perspective on Classical and Quantum Blahut-Arimoto Algorithms*, https://arxiv.org/pdf/2306.04492v3 。A核查相应旗标、收敛及relative-convexity前提；它们启发合法局部重优化与相对曲率，没有替当前非凸score提供已验证的全局算法保证。

C. H. Bennett, H. J. Bernstein, S. Popescu, B. Schumacher, *Concentrating Partial Entanglement by Local Operations*, https://arxiv.org/pdf/quant-ph/9511030 。A读取Schmidt projection和Procrustean method。精确谱拉平滤波是已知思想；本轮新增分析是任意混合量子记忆的TP仪器、失败权重、兼容外部条件及局部信用的一体化有限正规形。

## 4. 容量与最新谱方法：任务及参数不能混同

Z. Song, X. Wang, M. Tomamichel, K. Fang, *Approximate majorization and high-order capacity of quantum depolarizing channels*, https://arxiv.org/html/2609.37240v1 。主控读全文可见的引言、approximate-majorization/log-determinant结果及其classical high-order capacity应用。本轮可借鉴“先找强结构，再控制目标泛函”的研究方式，但其CLASSICAL通信定理不控制本任务完整参考环境泄漏；原文引言也明确区分未解决的quantum capacity。

A. Agarwal et al., *Enhanced quantum capacity thresholds from symmetry*, https://arxiv.org/abs/2605.09138 （主控读取一手摘要，未将未读全文细节作为证明）。该工作展示representation/degeneracy可产生更好的可达见证；它不提供本轮所需全输入converse。

A. Krohn-Grimberghe, *A certified lower bound on the quantum-capacity threshold of the depolarizing channel*, https://arxiv.org/html/2608.15870v2 。主控读取引言、参数约定和认证框架说明。本轮未重跑其45-copy证书，也未把其具体阈值计为我们的结果。其per-Pauli参数须乘3才是本任务总错误概率。参考价值是明确分离构造、解析单调性和exact-arithmetic最终符号证书；有限精确测试不替代本任务全n不等式。

## 5. 障碍不是总体否定

G. Bai, F. Buscemi, V. Scarani, *A quantum entropy production operator*, https://arxiv.org/html/2412.12489v3 。B读取Sec.III及BS-Umegaki差异；本轮实际绝对近最优例子限制把该平均entropy-production替换成ordinary MI。它不否定entropy-production工具的一切可能用途。

T. Cubitt et al., *Unbounded number of channel uses are required to see quantum capacity*, https://arxiv.org/pdf/1408.5115 。D读取主文任务量词。一般变化维数／信道族的困难不能当作固定qubit depolarizing不存在有效尾的定理；本轮仍需利用具体物理结构。

更多精确源（Audenaert连续性、高效仪器及locking等）见四个LITERATURE.md。所有实际调用定理均标注支撑、参考和范数；没有使用二手综述替代技术引理。
