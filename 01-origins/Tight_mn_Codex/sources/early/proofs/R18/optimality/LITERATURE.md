# A18 一手文献核查与适用边界

检索与读取日期：UTC 2026-10-21。先核查统计比较、量子信息瓶颈及相对几何，再沿得到的平坦记忆结构核查纠缠滤波与矩阵级数。本轮只推进两条机制：①保留概率与局部信用的高效仪器正规形；②有限近最优性曲率及其受控量子提升。没有把论文中的已知定理当成本轮原创结论。

## 1. Hirche–Rouzé–Stilck França：统计比较的量词

- **论文**：*On contraction coefficients, partial orders and approximation of capacities for quantum channels*, arXiv:2011.05949v4，Quantum 6,862 (2022)。
- **一手全文**：https://arxiv.org/html/2011.05949v4 。
- **实际读取**：§2 中普通、complete 与 fully quantum less-noisy/more-capable 定义；§3.1，尤其 Lemma3.1 的 tensorization 条件。
- **可迁移结论**：量子参考是定理假设的一部分。全路径相对熵比较与一个输入点的 Hessian 必要条件具有不同量词；普通经典 ensemble 检验不能自动替代 complete order。
- **本轮使用**：A18.11–14 明确保留这一边界；只在平坦乘积参考和相对受控有限路径给出可证明的提升，不宣称全域信道序。
- **不可迁移**：没有已知 complete 比较可以直接施加于当前两个有符号 entropy 项；完整 singlet 的外部平坦纠缠障碍仍存在。
- **检索记录**：turn828view2、turn840view1。

## 2. Datta–Hirche–Winter：量子瓶颈与旗标凸化

- **论文**：*Convexity and Operational Interpretation of the Quantum Information Bottleneck Function*, arXiv:1810.03644v3 (2019)。
- **一手全文**：https://arxiv.org/html/1810.03644v3 。
- **实际读取**：§II 的两种模型 Eq.(4)/(5)；§III Theorem1 的 classical flag 证明；§V 的 privacy-funnel 与非加性限制。
- **可迁移结论**：固定边缘的 quantum bottleneck 优化需要保留参考来源；保留独立或可辨认经典旗标后，互信息可以严格按概率分解。
- **本轮使用**：启发把仪器记忆与合法局部重优化信用一起平均。A18.12 的重心等式由本任务熵展开自行证明。
- **不可迁移**：该文的优化曲线性质不等于当前非凸 t 的全局加性，也不给实际内部输出后选态一个原信道前的输入 posterior。
- **检索记录**：turn828view3。

## 3. Buscemi–Das–Wilde：高效仪器与完整 side information

- **论文**：*Approximate reversibility in the context of entropy gain, information gain, and complete positivity*, arXiv:1601.01207v3，PRA93,062314 (2016)。
- **一手全文**：https://arxiv.org/pdf/1601.01207v3 。
- **实际读取**：高效仪器一个结果对应一个 Kraus 的定义；PDF 第5–7页的 Theorem4、Theorem5 与 quantum side information 推导，Eq.(73)–(84)。
- **可迁移结论**：保留效率条件与全部量子 side information 后，测量信息增益具有可逆性解释。不能把未保留的 Kraus 细分默认为无成本。
- **本轮使用**：A18.2 直接构造仪器的真 Stinespring，通过 CMI 对偶证明损失≤H(Z)；未调用恢复保真度或该文的操作协议。
- **不可迁移**：本任务需要的是带符号 score 和局部重优化，不是单个测量的信息增益趋零。无需也没有假设其趋零。
- **检索记录**：turn833view0、turn834view0、turn834view1；题名/版本复核 turn854view0。

## 4. Hayashi–Yang：瓶颈算法的收敛条件

- **论文**：*Efficient algorithms for quantum information bottleneck*, arXiv:2208.10342v2，Quantum 7,936 (2023)。
- **一手全文**：https://arxiv.org/pdf/2208.10342v2 。
- **实际读取**：引言与广义量子 IB 目标 f_α；Theorem1 的条件(A1)及其收敛讨论，尤其 classical source 与 quantum representation 的区分。
- **可迁移结论**：迭代目标改善和全局最优保证要分别验证；后者依赖明确条件。
- **本轮使用**：只据此排除未经核验就将数值定点或 KKT 当成全局近最优证书的做法。A18.12 的有限比较直接使用 a−t≤ε，而非迭代停止标准。
- **不可迁移**：当前 t 的差熵目标不满足已经验证的全局凸性条件；没有借用该算法收敛速度来替代未知容量收敛模。
- **检索记录**：turn833view1、turn834view2；题名/版本复核 turn854view1。

## 5. He–Saunderson–Fawzi：Bregman 相对几何

- **论文**：*A Bregman Proximal Perspective on Classical and Quantum Blahut-Arimoto Algorithms*, arXiv:2306.04492v3，2024 accepted version。
- **一手全文**：https://arxiv.org/pdf/2306.04492v3 。
- **实际读取**：§3.1 的 relative smoothness/convexity 与 Propositions3.10/3.11；Theorem4.7 的适用假设；von Neumann entropy 所给 Bregman 几何。
- **可迁移结论**：控制 entropy 的相对几何比用 Euclidean Hessian 和最小特征值下界更自然。全局算法保证依赖相对凸性等结构条件。
- **本轮使用**：A18.12 在 −τ≤X≤τ 的相对方向上得到有限曲率界，没有任何 min-eigenvalue 因子；完整公式自行推导，不来自该文现成命题。
- **不可迁移**：非凸 t 未被证明满足该文的全局结构。一个乘积参考处的二阶必要条件仍只是一处必要条件。
- **检索记录**：turn833view2、turn840view0；题名/版本复核 turn854view2。

## 6. Bennett–Bernstein–Popescu–Schumacher：Procrustean 滤波

- **论文**：*Concentrating Partial Entanglement by Local Operations*, arXiv:quant-ph/9511030，PRA53,2046–2052 (1996)。
- **一手全文**：https://arxiv.org/pdf/quant-ph/9511030 。
- **实际读取**：§II Schmidt projection；§III Procrustean method（PDF 第7–8页）；前述测量记录与纠缠平均成本讨论。
- **可迁移结论**：已知 Schmidt 谱可以用局部成功滤波精确拉平；成功概率及失败分支不可省略。
- **本轮使用**：A18.4 的各谱箱采用同一已知滤波思想，再把全部成功、失败记录并成严格 TP 高效仪器。新增的是任意混合量子记忆、有限参数、保留外部条件及局部信用的联合正规形，而非滤波思想本身。
- **不可迁移**：不使用该文的渐近纯态 distillation yield 来断言本任务容量，也不将成功滤波视为确定性免费操作。
- **检索记录**：turn845view0；题名/版本复核 turn854view3。

## 7. Tropp：矩阵高斯尾替代逐块最坏误差

- **论文**：Joel A. Tropp, *User-Friendly Tail Bounds for Sums of Random Matrices*, arXiv:1004.4389，Found. Comput. Math.12,389–434 (2012)。
- **作者一手预印本**：https://tropp.caltech.edu/papers/Tro11-User-Friendly-preprint.pdf 。
- **实际读取**：§4.1 Theorem4.1、Eq.(4.2)–(4.4)；§4.2 的 mgf 证明结构；§4.4 的积分尾矩；§4.5 关于维数因子不可普遍移除的讨论。作者明确说明该 Gaussian/Rademacher 定理已有更早证明，不把它算作本轮新结果。
- **准确外部定理**：固定 Hermitian A_i、独立实标准高斯 γ_i，σ²=||ΣA_i²||，有 P(||Σγ_iA_i||≥u)≤2d exp[−u²/(2σ²)]。
- **本轮实际满足的假设**：A18.36 直接证明 σ²≤1。d 是输入 τ 的支撑维数，而指数维的量子记忆 m 已经进入共同平方和并消去。
- **本轮新增推导**：A18.37 的完整 BKM 协方差、尾加权误差3η(L²+2)、A18.34 的有限亏损曲率提升，以及 A18.42 的局部信用支付；这些不是 Tropp 论文对当前目标的直接结论。
- **不可迁移**：矩阵尾界不给实际内部记忆一个弱相关 sandwich。仍需真实物理结构来控制强相关部分，不能把 log d 当成状态压缩。
- **检索记录**：turn849view0、turn850view0、turn850view1；书目信息 turn847search0、turn847search1。

## 可核验的本轮边界

已知 ensemble/KKT 条件、已有的3ℓ全参考界只作为出发点。两条机制均没有证明主验收式的有效 r_I。平坦化仪器的失败概率和 Gaussian bad event 都保持原权重；没有对输出 spin label、Petz posterior 或仪器后选的联合输入偷换重心。所有 p 区间上的外部障碍由整数熵证书而非 p=1/5 数值点给出。
