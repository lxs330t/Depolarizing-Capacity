# A 分支一手文献核查

检索日期：UTC 2026-10-20。不是穷尽式综述；下列注明实际读取位置、可迁移结论与不满足的条件。所有新有限恒等式在 PROOFS.md 自行给出推导，不依赖二手摘要。

## 1. Zhu–Wang：可观测量 shadow 的参考完全证书

- **当前版本**：Chengkai Zhu, Xin Wang, *Quantum incapacity from observable shadows*, arXiv:2607.24693v3，2026-10-05。旧 v1 标题为 *Quantum Incapacity beyond No-Cloning and PPT Mechanisms*，检索摘要仍可能返回旧标题。
- **一手链接**：https://arxiv.org/abs/2607.24693 ，https://arxiv.org/pdf/2607.24693 。HTML 未能取得，PDF 已读。
- **实际读取**：主文 §2、§3；SM S2.1–S2.3，尤其 Proposition S4、Theorem S5、Lemma S6、Lemma S2、Lemma S7；qutrit 例子主文 Eq.(8) 与 SM 结论位置。未声称逐项重验全部38页的 activation 构造。
- **通用定理的准确内容**：同输入信道 M,N，固定复线性保持伴随 J，J†M=N；外层映射 Δ_J(τ)=L_(Nτ)−J† L_(Mτ)J 从输入代数到 HS(B) 上算子的代数为 CP。该 CP 性等价于所有有限量子参考下的方差收缩。由 left/right quadratic weights、逆算子变分和 BKM 积分得到全参考相对熵比较。支撑压缩和共同混合正规化处理边界。
- **可用之处**：显示“不可物理实现的 signed observable lift”可以给出真正 complete 的信息不等式；解释为何 BKM 矩阵的外层 CP 因子分解比单个数值 Hessian 正性强。
- **不能迁移之处**：我们的最大点条件只在一个输入参考及其支持、未量子放大后成立；不满足其 all-state/all-reference 假设。qutrit rank-three defect 不是退极化完整 singlet 的证书。其容量为零结论不直接针对当前 t=2Ic−S 最大化。
- **本分支的新应用/障碍**：用合法 flagged 比较信道写出 tilted 量（A27/A28），包含参考边缘相对熵项；实际全域 tilted 比较被 A25 的有限线性障碍排除。只保留近最优/支持/补偿方向的启发。
- Web refs：turn778view0（版本），turn778view1、turn781view0（定理和证明）。

## 2. Hirche–Rouzé–Stilck França：普通、complete 与 fully quantum 比较

- *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, arXiv:2011.05949v4；Quantum 6,862 (2022)。
- 一手全文：https://arxiv.org/html/2011.05949v4 。
- 实际读取：§2.1 的 preorder 定义和 reference 量词；§3.1，尤其 Lemma3.1 tensorization；§4 的近似比较与容量适用范围。
- 可用：必须保留量子参考，固定参考必要条件不能直接成为 tensor-stable channel order。相对熵通过仿射 BKM 积分的比较需要沿路径每一点成立。
- 不能用：普通 ensemble 检验、一个最大点的 BKM 正性，均不是其 complete 量词；不能把本模型的互补某个边缘代替完整 complement。
- Web ref：turn773view1。

## 3. Koashi–Winter：纠缠与经典相关的互补

- *Monogamy of entanglement and other correlations*, arXiv:quant-ph/0310037，PRA69,022309 (2004)。
- 一手 PDF：https://arxiv.org/pdf/quant-ph/0310037 。
- 实际读取：§II 定义 I^← 及 Theorem1 的 E_F+I^←=S 等式和其纯化/测量证明。
- 启发：测量保留的经典信息与未测余系统应成对处理；不能只要求一个正的“量子相关量”消失。A11–A16 保留了当前目标的有符号 Bob 项，并用纯态 CMI 对偶得到两个互补记忆下的实际损失。
- 未借用：没有把 E_F 或 discord 的优化值当成已知，也没有从其等式推出实际 nearmax 类的次线性 discord；A16 由基本熵展开自行证明。
- Web ref：turn773view3，Theorem1位于PDF第2页。

## 4. Datta–Hirche–Winter：quantum information bottleneck

- *Convexity and Operational Interpretation of the Quantum Information Bottleneck Function*, arXiv:1810.03644v3 (2019)。
- 一手全文：https://arxiv.org/html/1810.03644v3 。
- 实际读取：模型 Eq.(4)/(5)，§III Theorem1 的 flagged convexification 思路，§V privacy-funnel 与非加性讨论。
- 启发：有量子 side information 的固定边缘优化应保留其物理来源；输入无关旗标给互信息的精确加权和，可构造 A27 的合法比较对象。
- 边界：优化曲线的凸性/凹性不推出多拷贝目标加性；该文的 bottleneck/privacy-funnel 任务不是当前 noisy-EPR task，未借用其 operational formula。
- Web refs：turn773view2、turn802view3。

## 5. Devetak；Devetak–Winter：已知 coding lower bound

- Devetak, *The private classical capacity and quantum capacity of a quantum channel*, arXiv:quant-ph/0304127v6，IEEE TIT51,44–55 (2005)。
- 一手 PDF：https://arxiv.org/pdf/quant-ph/0304127 。读取 Theorem5 的直接编码部分及 §5 capacity equivalence；直接部分说明任意输入的 Ic 可达。
- Devetak–Winter, *Distillation of secret key and entanglement from quantum states*, arXiv:quant-ph/0306078；一手 PDF：https://arxiv.org/pdf/quant-ph/0306078 。读取 Theorem10 hashing inequality及邻近上下文。
- 在当前 Pauli 参数下，物理 I/2 输入 Bob 熵为1、完整环境熵为 h_4(p)，故已知 Q(N_p)≥max{0,1−h_4(p)}。这只用于 A26 的全域 concavity 定性障碍；不是新可达率，也不供应任何未知的收敛速度。
- A25 的显式全有限障碍不使用该编码定理。
- Web refs：turn801view0、turn802view0（Theorem5）；turn801view1、turn802view2（Theorem10）。

## 未直接使用的线索

- Quantum-information-bottleneck algorithm arXiv:2208.10342：查到一手摘要，HTML访问失败，没有引入算法收敛常数或将其当作非凸 t 全局证书。
- 全部证明都不以“未查到既有结果”作为原创性证据。
