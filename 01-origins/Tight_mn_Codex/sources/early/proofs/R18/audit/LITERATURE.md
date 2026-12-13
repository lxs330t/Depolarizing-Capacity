# D18 一手文献核对及精确适用范围

检索日期：2026-10-21，UTC。先查已有理论，再推导本分支的实际域障碍；下列不是穷尽式综述。两个搜索引擎的初始泛检索包含不相关结果，未作为证据。以下均实际打开一手论文，并注明读取范围。

## 1. Junge–Renner–Sutter–Wilde–Winter：固定参考的通用恢复

- 原文：https://arxiv.org/pdf/1509.07127 （v3，24页）。
- 实际读：引言 Eq.(5)–(13)，Theorem 2.1/Remark 2.2，及 Corollary 4.1–4.3 的精确陈述和 conditional-entropy 凹性余项推导。
- 核心输入：相对熵 DPI 缺口给一个依赖固定参考与信道的 rotated/averaged Petz 恢复余项；支撑包含条件必须成立。
- 可迁移：支持在同一合法参考下保留概率权重、CMI 与恢复余项；不能从两个非负余项的分别下界控制其有符号差。
- 不可迁移：定理没有声称恢复映射作为参考态函数在 diamond 范数下一致连续。本分支 D18.4 在实际绝对近最优类中反驳这一额外推断；也不能未经支撑运输把不同噪声的规范环境直接代入。
- Web retrieval refs: turn830view0, turn838view0.

## 2. Cree–Sorce：Petz 的二阶 Rényi 几何及谱依赖

- 原文：https://arxiv.org/pdf/2108.10893 （v4，12页）。
- 实际读：Introduction Eq.(4)–(20) 的恢复 map、范数界与维数/参考逆特征值依赖。
- 核心输入：针对 ordinary Petz 的几何界含 \(\|\sigma\|_2\sqrt{\|\sigma^{-1}\|_\infty}\) 以及二阶 sandwiched Rényi 的数据处理缺口；平坦参考有专门维数化简。
- 可迁移：说明必须核查参考谱与采用的散度，不能把 Umegaki、Rényi-2、BS 缺口互换。
- 不可迁移：不是本模型近最优态的 dimension-free diamond 稳定性定理。没有把所含指数维数或逆谱因子视为已支付的容量误差。
- Web ref: turn830view1.

## 3. DiVincenzo–Horodecki–Leung–Smolin–Terhal：经典相关锁定

- 原文：https://arxiv.org/pdf/quant-ph/0303088 （7页）。
- 实际读：Eq.(1) 的测量经典相关定义；Eq.(5)–(7) 的两组互补基构造及 accessible-information 证明；Theorem 1/2 的陈述。
- 可迁移：小经典记录熵并不一般控制丢弃剩余量子相关的代价，须区分保留量子输出的 efficient instrument 与完全测量。
- 不可迁移：文献态没有认证为实际 singlet 退极化近最优输入；它只能检验一般“经典化”直觉，不能当作本 buffered target 的反例。本轮 A 的仪器保留 Q，故未被 locking 例子否定。
- Web refs: turn827view2, turn838view2.

## 4. Cubitt 等：有限使用次数不能统一检测一般量子容量

- 原文：https://arxiv.org/pdf/1408.5115 （11页）。
- 实际读：主文开头容量定义、构造的任务与量词；关于 pbit、shield、switched channels 的具体解释。
- 可迁移：提醒必须使用固定物理族的额外结构，不能由一般正则化定义推断一个统一有限块长阈值。
- 不可迁移：该构造改变信道族/维数，不是固定 qubit depolarizing 的无有效收敛定理，也不否定本任务某种可求和尾界。
- Web refs: turn827view3, turn838view1.

## 5. Audenaert：熵的尖锐连续性

- 原文：https://arxiv.org/pdf/quant-ph/0610146 （5页）。
- 实际读：Theorem 1，Eq.(3)、(6) 的 trace-distance 约定与完整陈述。
- 已知输入：\(\operatorname{T}=\frac12\|\rho-\sigma\|_1\) 时，\(|S(\rho)-S(\sigma)|\le\operatorname{T}\log_2(d-1)+h_2(\operatorname{T})\)。
- 本轮使用：其他分支明确输入/Bob/环境维数后的连续性误差；D18.4 的最终加强稿已改用特征基投影与精确重心信用，不再需要原来的维数连续性投影误差。该已知连续性定理不计为新成果。
- Web ref: turn839view0.

## 6. 新旧结果边界

D18.2 的全输入规范环境支撑旋转由实际 singlet 代数与真实 Pauli 权重直接证明；D18.4 的实际绝对近最优 Petz 不一致连续性由有限最大点存在、特征基投影、实际重心的Holevo信用和一个精确广义似然比恒等式证明。未检索到同一表述不等于主张首次发现。两者均是具体证明路线的障碍，不是 tight rate 的否定结论。

复核 A 的 flat-memory 正规形、主控 fixed-weight reduction、C 的 thinning/融合使用各自完整证明，原稿和审查结论见 PROOFS.md/CROSS_AUDIT.md。

## 7. Ross：正态Stein方程的导数界

- 原文：https://arxiv.org/pdf/1109.1880 （86页）；Nathan Ross, Fundamentals of Stein's method, Probability Surveys 8 (2011),210–293。
- 实际读：Lemma2.5(2)、Theorem3.1以及Theorem3.2的精确矩条件，PDF第9–11页。
- 使用的已知输入：1-Lipschitz h 的一维正态Stein解满足||f_h''||∞≤2。主控与D分别展开leave-one-out，得到W1(W,Z)≤3ΣE|X_i|³，而非调用该文不同的四阶矩Theorem3.2。
- 本任务作用：把实际二项错误计数替换为正态变量经clip/round产生的正概率计数，W1误差≤7/2；与实际壳层信息Lipschitz界结合，给任意量子记忆下O(logN)函数误差。
- 不能迁移为：每个量子壳层是Gaussian态、固定计数误差相关可忽略、全信道diamond近似，或最终容量已经闭合。
- Web refs: turn856view0,turn858view0。
