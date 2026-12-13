# 主控一手文献核对与迁移边界

本轮检索日期为2026-10-20。以下是为本轮具体证明接口选择的文献，不声称穷尽整个领域。主控实际打开并核对的材料列于此；分支额外读取的源及详细范围见各分支 LITERATURE.md。

## 信道比较与量子参考

1. **Zhu–Wang, Quantum incapacity from observable shadows, arXiv:2607.24693v3 (2026-10-05).** 主控读取当前HTML主文§2及补充S2的结构和定理位置；A、D详细核查BKM、outer-CP与支撑定理。https://arxiv.org/html/2607.24693v3 。旧v1/v2题名不同，不能用旧摘要代替最新定理。可迁移的是可检查的完全比较证书思想；本轮未构造实际近最优支持上的证书。实际全输入tilted比较有独立线性障碍。
2. **Hirche–Rouzé–Stilck França, On contraction coefficients, partial orders and approximation of capacities for quantum channels, arXiv:2011.05949v4; Quantum6,862(2022).** 主控前置核查§2.1、Lemma3.1及容量定理量词；A、D再次核对。https://arxiv.org/html/2011.05949v4 。普通ensemble、单参考BKM条件不能替代complete比较。
3. **Winter–Yang, Potential capacities of quantum channels, arXiv:1505.00907v5.** 主控核查摘要与此前已读任务定义；C核读相关定理。https://arxiv.org/abs/1505.00907 。Hadamard coherent-information可加性不是本任务t=2Ic-S可加性，也不提供内部量子条件的免费消除。

## 熵流、恢复与完全不等式

4. **Buscemi–Das–Wilde, Approximate reversibility in the context of entropy gain, information gain, and complete positivity, arXiv:1601.01207v3; PRA93,062314(2016).** 主控核对一手摘要，B核读定理。https://arxiv.org/abs/1601.01207 。一般entropy-gain/adjoint remainder是已知结果；B对实际重数维数修正和Petz反向给自足Jensen推导。不能把完整熵耗散的恢复界直接用于其条件差。
5. **Gao–Rouzé, Complete entropic inequalities for quantum Markov chains, arXiv:2102.04146v3.** 主控核对一手摘要，B读取相关完整定理与条件。https://arxiv.org/abs/2102.04146 。环境维数无关的熵不等式很有用，但与本轮有符号条件耗散不是同一个量。
6. **Capel–Lucia–Pérez-García, Quantum conditional relative entropy and quasi-factorization of the relative entropy, arXiv:1804.09525v2.** 主控核对一手摘要，作为条件相对熵和张量化方向。https://arxiv.org/abs/1804.09525 。未引入未经核对的quasi-factorization常数。
7. **Berta–Sutter–Walter, Quantum Brascamp–Lieb Dualities, arXiv:1909.02383v3; CMP2023.** 主控读取全文HTML的主定理结构，B/C核查具体假设和proof。https://arxiv.org/html/1909.02383v3 。可借鉴熵不等式与算子指数不等式的对偶；不能把Bob当作自由变量，因K逆不自动为正映射；generic tensorization不成立。

## 量子/经典条件与纠缠

8. **Koashi–Winter, Monogamy of entanglement and other correlations, arXiv:quant-ph/0310037.** 主控打开一手PDF并定位§II；A/C/D核读Theorem1及测量纯化证明。https://arxiv.org/pdf/quant-ph/0310037 。给出经典提取与剩余纠缠的确切对偶。高维E_F值仍未知；不能把一个新的convex-roof优化定义当成已解决的补偿机制。
9. **Fawzi–Renner, Quantum conditional mutual information and approximate Markov chains, arXiv:1410.0664.** D核读相关定理。https://arxiv.org/abs/1410.0664 。小CMI与恢复的量词正确，但原问题ell=o(n)不等于全态trace解耦，且条件恢复映射不自动是合法局部输入提取。

## 近期跨任务线索

10. **Kun Fang, Entanglement cost of quantum depolarization, arXiv:2610.00187v1.** 主控核读PDF§3 Lemma2/3及其张量化步骤，C细读方法。https://arxiv.org/pdf/2610.00187 。有用方法是选取偏置参考与生成元，把Dirichlet形式调到目标凸函数的支撑线，再用已证张量化。这是制备cost，不能把其等式当作distillation或Q的精确值；本轮没有迁移其结果成为容量定理。
11. **Baghali Khanian–Leung–Smith, From Permutation Symmetry to Communication Bounds and Additivity, arXiv:2610.02176v1.** 主控读取主文引言和定理范围，C核查完整假设。https://arxiv.org/html/2610.02176v1 。该文对输入的全物理S_n置换不变性有要求，不能替换为集体SU(2)的singlet条件。任意重数输入正是必须保留的逻辑内容。
12. **Dong等, arXiv:2606.17729v3；Gao–Wang, arXiv:2609.20753v2.** B/C核查引用版本和定理条件。https://arxiv.org/abs/2606.17729 ，https://arxiv.org/abs/2609.20753 。调谐qubit semigroup的精确张量化是方法线索；two-conditional-expectation定理不能直接用于本轮不幂等的Petz normal return。详细读取范围以分支记录为准。

## 对称群与完整算子模式

13. **Manivel, A note on certain Kronecker coefficients, arXiv:0809.3710, Theorem1.** 主控打开一手PDF，核读定理与Schur–Weyl解释。https://arxiv.org/pdf/0809.3710 。两行矩形的Kronecker平方无重数是已知定理；本轮将其应用于实际Petz回流和均匀输入BKM谱。
14. **Bessenrodt–Bowman, Multiplicity-free Kronecker products of characters of the symmetric groups, arXiv:1609.03596v1, Proposition3.3(ii).** 主控及D独立核对全文中的精确公式。https://arxiv.org/html/1609.03596v1 。主控另用精确字符递归检验有限n，并明确不以有限检验代替文献中的全n定理。

## 没有完成的迁移

上述材料尚未提供实际最优态族的衰减正部面积、有效r_I(n,eta)、近最优支持上的小完全比较误差，或最终解析rate的饱和构造。没有查到某个现成定理不构成新颖性证明；多个分支的一致意见也不能代替解析推导和证书。
