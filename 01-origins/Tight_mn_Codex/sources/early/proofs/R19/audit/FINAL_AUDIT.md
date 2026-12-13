# Round19 独立审查结论

本轮的停止删除、完整参考系统账目、真实二粒子环境信用、Bayesian/物理分支比较，以及精确最优支撑上的相对熵条件，均通过独立推导审查。两套精确算术证书已实际运行通过。最终 tight rate、实际联合增益的有效尾界及匹配构造仍未证明。

## 1. 通过审查的主要正面结果

令 `A_n=M_{n,0}` 为完整 singlet，`p` 始终为总非恒等 Pauli 错误概率，`0<p<1/4`。所有结论在整个参数区间成立，不以 `p=1/5` 或其他有限噪声点判定证明。

均匀选择物理 pair、投影 singlet/triplet 并在首次 singlet 时停止，是一个真正的 CP/TP 输入比较 instrument。每个条件输入都满足

\[
\pi_n=\frac{n+2}{4(n-1)},\qquad
\Pr(T=t)=\pi_n(1-\pi_n)^{t-1},\qquad ET\le4.
\]

完整参考系统下，二元随机 SWAP 与输入投影是同一个未标记输出的两个不同扩展。由此精确得到

\[
\Lambda_C=2I(R:W|B)_{
\mathrm{swap}}-I(R:J)_{\mathrm{proj}}
-2I(R:J|B)_{\mathrm{proj}},\qquad -3\le\Lambda_C\le2.
\]

成功 pair 是独立纯输入因子；其真实有噪声输出和真实环境可一起移除，信息量完全不变。因此

\[
0\le a_n-a_{n-2}\le8,
\qquad 0\le b_n-b_{n-2}\le16.
\]

这是对原先 `32,64` 的严格改进。有限停止深度 `k` 的 signed reward 尾误差不超过 `3(1-pi_n)^k/pi_n`，没有未知容量或未知泄漏收敛速度。

完整记录 `H` 对任意未被操作的兼容量子记忆满足

\[
I(Y:H|Z)\le g_n:=\frac{h_2(\pi_n)}{\pi_n}<3.246.
\]

单 Kraus 条件分支纯性进一步给出

\[
E S_{\rm out}=S_{\rm in}-I(R:H),
\qquad
E\ell_{\rm out}=\ell_{\rm in}
+\frac{\mathcal C-I(R:H)}2
\le\ell_{\rm in}+4,
\]

其中 `ell=I(R:E)` 使用各自实际信道的**整个真实环境**。输入块间相关的平均损失同样精确受控：

\[
I(A_n:Z)_{\rm in}-E I(A_{n-2}:Z)_{\rm out}
=I(Z:H)+I(Z:H|R)\le2g_n.
\]

所以常数次 reduction 保留了输入量子记忆；它没有自动将问题经典化。A 分支的全局 nearmax deficit 占用预算 `O(log n)` 也通过审查，且全部坏分支仍按其真实概率加权。

## 2. 实际物理环境给出的新信用通过审查

共同的 coherent flag 与相对熵数据处理给出

\[
I(W:RB)_{\rm swap}\le h_2(s)-I(J:E)_{\rm proj}.
\]

完整 singlet 强制 pair 边缘为 `sP+(1-s)Q/3`。由真实二粒子环境定义

\[
e_p(s)=H(J|E_{\rm pair}),
\]

则存在全部显式且非负的实际物理信用 `Q_C`，使

\[
\Lambda_C=2e_p(s)-Q_C.
\]

`Q_C` 保留了非局部环境 spin 记录、uncertainty slack、Bob 对 SWAP coin 的可见性及两项参考系统投影信用。它不是只研究 pair 边缘而丢掉其余环境的上界。

独立符号证书从完整 `16x16` Pauli Gram 矩阵直接验证了其 SU(2) block 分解、全部重数与噪声参数依赖。除粗 bath parity 外，D 分支还给出实际 one-error sector 内的交换相干测量：

\[
\chi_p(s)\ge2p(1-p)
\left[h_2\!\left(\frac{2(1-s)}3\right)
-(1-s)h_2(1/3)\right].
\]

这个 `O(p)` 信息来自 `|aI>` 与 `|Ia>` 的相干性。单独的错误计数 flag 概率是 `2p(1-p)`，与输入 spin 无关，信息为零。这具体说明了为什么必须保留量子 operator shells。

Jensen 与停止归一化精确给出

\[
\mathcal C=\kappa_{n,p}-\mathcal F,\qquad
\kappa_{n,p}=\frac{2e_p(\pi_n)}{\pi_n},\qquad\mathcal F\ge0.
\]

实际 joint/local 比较中的共同正背景严格抵消，剩余为

\[
G_n-G_{n-2}
=2(F_{\rm loc}+D_{\rm loc})
-(F_{\rm joint}+D_{\rm joint}).
\]

这个等式通过审查。**不同最优输入的信用大小仍未得到比较**；各信用分别非负不足以给出最后一行的上界。

## 3. 两种“最优输入结构”结论需要区分

C 分支的 Bayesian partner 保持原输入 ensemble，且与每个实际缩短分支逐分支等谱。其 signed 平均真实环境 polar transport 受常数控制，所有 joint/local Holevo 项的正负号及重优化 deficit 均保留。没有将状态依赖的 polar isometry 当成免费噪声协变。

更强地，对任意有限维信道 `N` 的精确最优输入 `tau_*`，对每个 `sigma` 满足 `supp sigma subseteq supp tau_*`，有

\[
a(N)-t_N(\sigma)
=2D(N\sigma\Vert N\tau_*)
-2D(N^c\sigma\Vert N^c\tau_*)
-D(\sigma\Vert\tau_*)\ge0.
\]

该条件由最优支撑内的 stationarity 和精确熵展开证明；所有相对熵由支撑包含关系保证有限。任意原输入保持 ensemble 还满足

\[
\chi_B-\chi_E\ge\frac{\chi_A-\epsilon}{2}
\]

当原输入的全局最优 deficit 至多 `epsilon`。这是 receiver/bath 的合法信息约束。它还没有被证明能在两个不同优化支撑之间 tensorize，或在 nearmax reduction 的条件态上无谱代价地闭合。

## 4. 独立反例与障碍的精确范围

1. **停止快不意味着实际态混合快。** Root 的 erased-record、保留原 `n` 个物理位置的停止映射有模式 `X_n=P_12-pi_nI`，特征值
   \[
   r_n=\frac{n^2-2n+4}{n^2+6n-4}\to1.
   \]
   该模式在真实噪声后有至少 `epsilon/3` 的有限 trace-distance 可见度。它严格排除此特定 map 在全部输入域上的统一严格收缩；探针没有被证明是正噪声下 nearmax，故不反驳 nearmax-specific 增益定理。

2. **Nearmax 输入仍可含任意次线性内部 gadget。** 取精确 joint maximizer 的 `n-k` core，加上两块 `A_k` 间的纯 maximally entangled gadget。其实际 score deficit 严格不超过 `8k`，输入块相关至少 `2log dim A_k`。加入 `delta I/d_n^2` 得全秩后，deficit 只增加 `14n delta+5h_2(delta)`，相关只损失 `4n delta+3h_2(delta)`。取 `k~sqrt n`、`delta=2^{-n}` 得到真正 `o(n)`-nearmax、但内部相关 `Omega(sqrt n)` 的实际全秩输入。因此对**所有** `o(n)`-nearmax 输入要求绝对 `O(log n)` quantum memory 的条件不成立。这不涉及精确最优或常数 deficit 情形，也不反驳归一化 `o(n)` 约束。

3. **未操作系统的记录界不能在最终 Bob 上条件化。** D 的实际 `n=4` full-rank SWAP cipher 给出 `I(R:W)=0` 而
   \[
   I(R:W|B)\ge(1-4p/3)^8/(4\ln2)>0.
   \]
   此例只是条件信息推理的反例，没有冒充 stopped-instrument 或 nearmax gain 反例。

4. **Bayesian 和物理分支的等谱不提供免费协变。** C 的实际四 spin 输入给出整个噪声区间上的输出 purity 差
   \[
   -\tfrac4{25}\lambda^4(1-\lambda^2)^2<0.
   \]
   D 用 reduced pair purity 的独立方法再证了该系数。两分支 pure score 都为零，因此该证书不被用作 nearmax/gain 反例。

5. **标量有限结构不足以产生通用有效尾界。** A 的任意慢 Cesaro 例子满足更强的删除界、superadditivity 和零 fusion。它只排除从这些标量公理单独推出统一 modulus；它不是实际信道反例。条件 recurrence 的显式尾估计通过审查，但其物理前提仍未证明。

6. **原始 marginal reward 不能直接支配 joint reward。** B 新增的实际四 spin erasure 比较通过审查。对 `d=4p/3`，
   \[
   t_{4,p}(\tau)\le(1-12d^2+8d^3)S(\tau).
   \]
   在整个 `p in [63/256,1/4)` 上有 `a_4=0`、`t(omega_4)<=-307/32768`。纯 entangled `A_4 tensor A_4` 输入的 joint reward 为零，其 marginal reward 严格负。此例只反驳不付 local 重优化信用的原始支配；它没有 joint nearmax 证书，且不确定 `b_4` 或容量。

另有两个后续接口通过审查：B 的 fixed-input joint/marginal 差包含显式 transverse 条件信息；输入投影项为零依赖保留的正交 `P/Q` sectors。C 的 nearmax 相对熵界保留 `epsilon/q` 和 `q X_tau/((1-q)ln2)`，没有消去 rare branch 或小谱代价。C 引用的 quantum Blackwell 结果经重新打开原始文献确认，只能在其完整 guessing/min-entropy 或量子 decision-game 假设下用于 CPTP 比较；当前 optimizer-centered Umegaki 条件尚不满足这些假设。

Root 最后的共同中心接口也通过审查：对全局 `epsilon`-nearmax 的 `tau`，真实 `W` ensemble 和保留原长度的真实 `J` ensemble 都保持合法 `mu=(tau+U tau U)/2`，且 `delta(mu)<=epsilon+3`。因此条件 nearmax 信息不等式可分别作用于这两个实际 family；不需要假想同时的经典 `W,J`。这修复了单步 ensemble 合法性的一个缺口，但两个下界不能直接相减。`W` 的另一块边缘完全不变，其条件式本身等于原 deficit 减 `delta(mu)`；相对信用、累计误差和外部 local 最优中心转换仍需新定理。

## 5. 对 tight 目标的最终审查判断

本轮把“未知增益来自哪里”推进为真实 bath、uncertainty 与重新优化信用的精确结构，并且排除了若干未经证明的混合、弱记忆及 polar 协变捷径。它没有把某个尚未证明的信用比较改名为已解决的问题。

当前剩余的决定性命题是：利用完整实际 `K_n`、全局最优性及其支撑上的相对熵结构，证明 joint 相对于独立 local 重优化节省的净信用，具有可求和的跨尺度预算；或证明一个具有全部显式误差的等价物理补偿定理。普通协变性、常数停止时间、单对环境的严格信用及各信用非负，分别都没有给出这种比较。

## 6. 可复现材料

* `PROOFS.md`：完整独立推导及所有反例范围。
* `CROSS_AUDIT.md`：A19.1–13、B19.1–11、C19.1–11、root slow mode 的逐项审查。
* `LITERATURE.md`：主要原始文献、实际阅读位置及迁移限制。
* `verify_stopped_instrument.py`、`stopped_instrument_certificate.json`：整数/Fraction 物理 singlet、instrument、slow mode 和 cipher 证书。
* `verify_true_pair_bath.py`、`true_pair_bath_certificate.json`：全参数精确符号 bath block/parity 及独立四 spin purity 系数证书。

两套证书均已运行并返回 `all_passed: true`。无数值 entropy 优化、无新容量区间、无最终 tight 结论被推定。
