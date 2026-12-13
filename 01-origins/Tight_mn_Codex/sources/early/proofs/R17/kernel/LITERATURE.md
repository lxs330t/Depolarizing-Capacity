# B 分支一手文献核对：恢复、完整熵耗散与非交换对偶

本记录区分“读到主定理及证明”“只读摘要/检索入口”。没有以二手评述或搜索摘要代替定理的假设。下列一般结果归属既有文献；PROOFS.md 中实际 singlet/multiplicity 通道的具体公式在本轮独立推导，未作首次性声明。

## 1. Buscemi–Das–Wilde：entropy gain 的伴随余项

- 原文：https://arxiv.org/html/1601.01207v3
- 论文：Approximate reversibility in the context of entropy gain, information gain, and complete positivity；PRA 93, 062314 (2016).
- 实际阅读：Section II 的有限维记号；Section III Theorem1 (31) 及 proof (32)–(35)；Section III.3 Corollary2 (50)–(53)。未将 Section IV 的全部 measurement-compression 结果作为已核验输入。
- 已知结论：entropy gain 下界为到 adjoint-roundtrip 的相对熵；证明是 log 的 operator Jensen，并可保留任意量子 side information。
- 本轮使用：实际 Lambda_(k<-j) 的输入/输出维数不同，必须加入 log(m_j/m_k)，并把 adjoint 乘以 m_k/m_j 变成真正 CPTP reverse。见 K10/K11。
- 不能推出：条件 MI loss 是 E^(CY)-E^C，分别的 entropy-gain 下界不能直接相减成恢复界。K31 给实际全通道/分支反例说明背景项不可删除。

## 2. Gao–Rouzé：Complete Entropic Inequalities for Quantum Markov Chains

- 原文：https://link.springer.com/article/10.1007/s00205-022-01785-1
- arXiv：https://arxiv.org/abs/2102.04146
- 实际阅读：Theorem1.1/1.2/1.3 的 complete 量词；Section3 Theorem3.3 的 GNS symmetry 与 faithful fixed-point expectation；Section4 Theorem4.1 的 fixed-reference norm comparison；Section5 的 approximate tensorization；Section6.2 的 random-transposition 模型入口。未复制其所有 index 常数到本模型。
- 可用之处：本轮 K3 已证明实际重数 semigroup 相对于 Omega 是 Petz 自反的，满足严格量子可逆结构。CMLSI 是正确的“任意外部环境”语言；K34 还对实际独立退极化给出更直接、自足且维数无关的耗散界。
- 不足：这些结果控制的是 relative entropy to a fixed-point conditional expectation。我们的跨块目标是两个 conditioning backgrounds 下耗散之差。K35/K36 精确展示两者不同；不能从正 spectral gap 直接宣告 G_n 的有效界。
- 归属：random transposition Markov dynamics 是已有对象；K46 的新推导是它怎样以准确系数 2/(n+4) 出现在本实际 uniform-reference Petz normal return 的一阶项中。

## 3. Gao–Wang：Quantum Entropy Contraction and Factorization from Hypercontractivity

- 原文：https://arxiv.org/html/2609.20753v2 （无版本 URL 亦返回 v2）
- 实际阅读：TheoremA/B/C；Section2.1 的 KMS/Petz dual；Section3.2 Theorem3.2、3.3 的 norm/faithful-state 条件；Section4 Theorem4.1 及其 Jensen–Shannon proof (4.10)–(4.19)，以及 complete 版本说明。
- 可用之处：现代 entropy contraction -> approximate tensorization 的路径不必先做 crude CP-order mixing，提示保留熵结构比追全域 replacement 强。
- 关键前提：Theorem4.1 的 E_1,E_2 必须是真正保持共同 faithful state 的 conditional expectations；其平均的 entropy contraction 也必须独立成立。
- 本轮边界：K30 给实际 P_s 的特征值 eta in(0,1)，故 P_s 不幂等，不是条件期望。不能直接给 Petz return 命名为 E_i 后套 Theorem4.1；也不能把 t=2Ic-S 的 signed 组合直接等同单个 relative entropy。
- 没有据此声称新容量 bound。

## 4. Berta–Sutter–Walter：Quantum Brascamp–Lieb Dualities

- 原文：https://link.springer.com/article/10.1007/s00220-023-04678-w
- arXiv：https://arxiv.org/abs/1909.02383
- 实际阅读：Section2.1 Theorem2.1 的正权重 q_k、正 reference 和 TPP 假设；Fact2.2 的 Legendre 公式；Theorem2.1 完整双向 proof；Remark2.4 的 singular support 扩展；Corollary2.5；Section3 minimum output entropy 的应用入口。没有导入其 Gaussian optimality 常数。
- 可用之处：把 relative entropy 不等式转成 matrix exponential inequality，可作为实际 matrix-valued kernels 的函数—表示—算子接口。
- 不能直接套用：t<=C 写成2S(B)<=S(A)+2S(E)+C，但自由变量是输入 tau_A；把 Bob 当作 BL 的输入域需一个正的 inverse/extension of K。K^(-1) 通常不是正 map，K48 Petz 不是 inverse，K49 还保留非保迹 correlation filters。
- 因此该对偶提供证明语言，尚未给出实际所需不等式。

## 5. Carlen–Maas：Gradient flow and entropy inequalities for QMS with detailed balance

- 原文：https://arxiv.org/abs/1609.01254
- 实际阅读范围：一手摘要及模型定义说明；HTML/PDF未在本分支完整取得，所以不导入其具体 curvature/MLSI 定理或常数。
- 启发：量子 detailed balance 可以提供 relative entropy gradient-flow 解释。
- 本轮采用的是 K3–K9、K32 的自足有限维代数推导，不把该 abstract 当成实际核的 curvature 证明。

## 6. Gao–Guo：Relative Entropy Decay via BKM coercivity for QMS

- 原文：https://arxiv.org/abs/2609.15902
- 实际阅读范围：一手 abstract；HTML/PDF读取失败。只记录潜在线索，不导入 proof、equivalence 常数或 qubit-auxiliary 结论。
- 可能启发：把 complete entropy production 与 BKM coercivity 联系。
- 本模型边界：即使给每一个背景的耗散更好控制，K12 中的差仍需要独立论证。

## 7. Gao–Guo：Tight entropy contraction beyond detailed balance

- 原文：https://arxiv.org/abs/2609.24953
- 实际阅读范围：一手 abstract；正文读取失败。不声称已核查其 logarithmic dimension-factor 定理。
- 本轮实际核本就满足 K3/K9 的 symmetry，且 K34 有直接完整耗散估计；所以不依赖该新预印本关闭任何 proof gap。

## 8. Barnum–Knill：Reversing quantum dynamics with near-optimal quantum and classical fidelity

- 原文：https://arxiv.org/abs/quant-ph/0004088
- 实际阅读范围：一手摘要；不导入某个未经逐条核验的 transpose-recovery fidelity 常数。
- 启发：参考自适应恢复与 uniform-reference 恢复必须区分。
- K52 的恢复存在性由本轮 explicit KL Gram diagonalization 自足证明；K53 的 uniform Petz 一阶损失由实际 generator 算出，二者不依赖此文的 near-optimal recovery bound。

## 工具检索标识（供主控复核，不作为数学证明）

1601.01207：turn779view0，turn785view0/1；2022 Gao–Rouzé：turn795view0，turn807view0/1/2/3；2609.20753：turn779view3，turn795view1/2；1909.02383：turn809view0，turn810view0。其余只读摘要的 refs 见本分支消息/检索历史。

## 对本轮主目标的判断

这些文献使三条区分变得清楚：entropy production vs conditional loss；Petz normal return vs conditional expectation；uniform-reference reverse vs code/reference-adapted reverse。本分支已把实际核分别接到这些成熟语言，并给出严格有限校准，但未把它们升级成未知容量之外的有效 G_n 尾界。主要物理缺口仍是近最优输入上的 compensated quantum-conditioned comparison。
