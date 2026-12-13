# C18 一手文献核对与迁移范围

检索日期：2026-10-21 Asia/Shanghai。本分支先核对以下 primary sources，再推导固定参考得分和实际 thinning/fusion。这里只记录已实际读取的主文/定理位置，不声称穷尽文献。新有限恒等式均在 PROOFS.md 自行推导；没有将既有一般原则宣称为新定理。

1. **Ruskai, Inequalities for Quantum Entropy: A Review with Conditions for Equality**, quant-ph/0205064v2. 原文 https://arxiv.org/pdf/quant-ph/0205064 。读取导论、SSA/相对熵单调性与凸性部分；用于定位 C18.2 的一般熵学依据。C18.2 实际通过两个非负互信息写出精确信用，未依赖新的 SSA 强化。已知凸性/SSA 是文献输入，不是本轮成果。Web ref: turn842view2。

2. **Smith–Smolin, Additive extensions of a quantum channel**, arXiv:0712.2471v1. 原文 https://arxiv.org/pdf/0712.2471 。读取定义与 Theorem 3 及其实际 depolarizing 应用。原定理把 additive extension 的 coherent information 作为容量上界。C18 只借鉴“构造 extension 后支付/保留旗标”的组织方式；并未证明新的 extension 对当前 t 强可加，不能将原容量结论直接代入。Web refs: turn842view1, turn843view1。

3. **Fanizza–Kianvash–Giovannetti, Quantum flags, and new bounds on the quantum capacity of the depolarizing channel**, arXiv:1911.01977v3. 原文 https://arxiv.org/html/1911.01977v3 。读取主文 flagged depolarizing 构造与 degradable-extension 上界。C18 的 Bernoulli replacement 旗标属于已知 converse 技巧；新部分在保留完整 singlet 的随机长度 reduction 和固定参考信用。本文不是声称新容量数值纪录。Web refs: turn842view0, turn843view0。

4. **Winter–Yang, Potential Capacities of Quantum Channels**, arXiv:1505.00907v5. 原文 https://arxiv.org/pdf/1505.00907 。读取 potential 定义、Hadamard lifting 和 Proposition 14 的强可加证明。它给 coherent-information 的结论，不能推出 t=2Ic−S 的可加性；Round16 已有严格 Hadamard 反例。因此本轮不把 additive lift 当作 t 的 tensorization 证书。Web refs: turn825view1, turn842view4。

5. **Fang, Entanglement cost of quantum depolarization**, arXiv:2610.00187v1. 原文 https://arxiv.org/pdf/2610.00187 。读取 Section 3 的 Lemma 2、Lemma 3、Eq.(20)–(33) 和 tuned-reference 作用。它构造熵的 supporting-line 下界并控制 convex-roof preparation cost。当前 converse 的局部提取需要可达的 entropy/leakage 比较；这些下界不自动提供这样的比较态。可借鉴调谐 reference/generator 的策略，未迁移其 cost 定理为 capacity 定理。Web refs: turn825view0, turn843view3。

6. **Dong–Gao–Ou–Yao–Zhou, Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups**, arXiv:2606.17729v3. 原文 https://arxiv.org/pdf/2606.17729 。读取 Sections 2.1–2.2、Theorem 3.7/Corollary 3.8、Theorem 3.14 与 qubit refinement 的作用域。固定 full-rank invariant reference、reversibility 和 PODS 是结构假设。完整 singlet 压缩后、输入相关的量子条件核是否满足这些假设尚未证明；无法只凭 covariance 或可逆性调用其常数。Web refs: turn825view2, turn842view5。

7. **Strong Converse for Quantum Capacity via a Fully Quantum Blowing-Up Lemma**, 搜索返回 arXiv:2609.11771，但本次官方 PDF 抓取失败。没有实际读取或使用其 theorem；不计入已核对成果，也不以未知 Q 为中心的 converse 替代有效 regularization tail。

## 本轮真正新增与沿用的区分

- 已知一般原则：SSA、条件熵凹性、Bob DPI、classical flags 的熵公式、Schur–Weyl 分解、Hoeffding 界。
- 本轮独立组合和推导：固定参考 J_R 的精确 convexity credits；实际完整 singlet 的噪声—随机长度比较；零固定参考完成罚项的 full shifted fusion；新常数4及3/5下降比；条件性的最优多尺度缓冲分配；pair-singlet 投影 instrument 的非选择性信道为精确随机置换混合；利用被动删除、受控 singlet/triplet 完成和严格正成功率，证明 a_n−a_(n−2)<=32、b_n−b_(n−2)<=64；无长度偏移的有限 full-fusion 与普通物理输入/完整 singlet 域比较。
- 仍开放：利用真实近最优族控制内部因果补偿、物理 r_I(n,delta)、衰减面积预算和最终 tight rate。

后两条 deletion 证明没有直接调用文献中的 capacity/cost theorem。它们逐步从实际 SWAP/总自旋恒等式和上述固定参考熵恒等式推导；不作优先权主张。随机置换给出 O(log n) 成本，而被动删除加合法自项吸收把成本改善为噪声参数一致的常数。已知一般原则与本轮物理组合的边界见 PROOFS.md C18.21–28。熵成本 supporting line、固定参考 hypercontractivity 或 Gaussian 误差数近似均未被冒充为所需联合到局部不等式。
