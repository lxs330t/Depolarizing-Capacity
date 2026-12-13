# 第三轮独立数学与证书审核

审核结论：**PASS，按下列量词与限定使用。** 已逐段审核
`research_round3/report/round3.tex`；未发现影响报告主要结论的数学错误。
本轮仍未证明 tight rate，也未改善前轮认证区间

    7/187500000000 < Q(D_(1/5)) < 0.09719.

旧证书与前两轮冻结材料没有修改。下述“已证”指团队推导和独立审核闭合，
不声称文献首次。

## 已独立核过的主链

1. **逐块模板的 sharp no-go。** 任意固定 b、所有输入上的增量上界，若
   势函数有 uniform o(n) 末端界，最佳常数恰为 1。exact-type 输入、
   total-correlation 误差、压缩 purifier 的真实噪声、fixed-b 对齐均正确。
   终端可靠码的纯辅助态 padding 不能修复。此障碍也可用精确 global
   singlet purifier 实现，覆盖该 pure input 的全部 invariant prefix cuts。
   本结论不推出已经优化的 sup_n(C_(n+b)-C_n)=b。优化值满足
   0<=C_(n+b)-C_n<=b；形式上的势 C_n-nQ=o(n) 已编码未知容量，
   不提供独立 converse。真正优化器或经证明足够的更窄码类仍可另作 reduction。

2. **保留速率的 singlet 正规形。** 二元 pairwise mask 的 2r seed、
   SU(2) twirl 的 log binomial(n+3,3) 绝对 Ic 成本、低自旋尾估计、
   sector selection 的符号、真实 2j noisy-qubit completion 均正确。
   报告式 (3.7) 的常数已复核。singlet-product 超可加性确实给出 limit=sup。

3. **精确互补 multiplicity 通道。** invariant Stinespring 的同自旋唯一
   singlet coupling 给 A_k。联合 sector sum 保留相干；任一边缘的 cross
   terms 自动消失。Bob/E 的 representation 熵精确抵消。分支概率公式
   p_k=(2k+1)(a_k-a_(k+1)) 与 A_k†A_k=p_k I 正确。不能交换不同分支
   的输入优化，也不能把一般 mixed-spin embedding 自动当互补 pair。

4. **complete RE 的正式范围更正。** complete RE 比较等价于互补通道
   的反向 complete RE 比较，并逐 ensemble 增大 private information。
   tensorization 后 P(H)>=P(N)，无需物理 postprocessing。因此若
   P(H)=Q(H)，仍有 >0.00884506 方法成本。它不是 Q(N) 下界。
   singlet 正规形也保留 P，故不自动绕过这一成本。

5. **可达记忆锥。** 在 Q(K),Q(Kc)>0 的假设下，Bob-code 传 C、
   environment-code 传 purifier，配合 coherent decoder 与全部 junk，
   使纯输入可达记忆稠密于任意 finite mixed sigma_RCA。diamond、共同
   reference、CMI 连续性及 rare-flag 极限的顺序均正确。覆盖的所有纯输入
   不能未经证明改称“整个 reference 均被可靠传输的码”。

6. **固定参考 affine gap。** 精确恒等式与条件 converse 正确；共同
   orthogonal cq code 同时让两端解码，严格迫使该族的有效成本至少
   0.027867309374516...。F_kappa 的整体 singlet 转移保留该障碍。
   它是方法成本，不是真实容量下界；候选全局 gap 不等式仍未证明。

7. **泄露密度与 T_lambda。** 高 Ic、delta=S-Ic=o(n) 可以在同一个
   low-j sector 保留，completion 后仍成立。任意固定有限 lambda>=1 的
   max_singlet T_lambda/n 的 limit=sup=Q 正确。delta=o(n) 不等于
   单块 fidelity 趋一。T_lambda 是容量等价重写，尚非新 converse。
   新增固定块障碍：delta_n>=2(4/15)^n S；若 lambda>=1/[2(4/15)^n]，
   该块 max T_lambda=0。故 n 与 lambda 两个极限不能交换。

8. **表示核与小基例。** Young/Choi 的多项式结构仅描述 kernel，不缩小
   arbitrary exponential-dimensional tau。Manivel Theorem 1 的既有
   multiplicity-free 分解已亲自打开原文核对。所有 even n>=4 的 K_n
   非 degradable。K4 的非 antidegradable 分离证书严格成立；两者均不
   证明其 Q>0。K4 maximally mixed logical input 是 strict local minimum，
   不等于 global C1=0 或任意全局曲率结论。

另已核报告 (9.5)：single-Pauli Knill--Laflamme 条件在 singlet 子码上等价
于所有 transposition 的压缩为标量。重新查了 Geometry 论文的 Theorem 2
及 Remark 4，报告对 unstabilized amortization scope 的限定准确。
最终补充版本新增上述 optimized-C scope 段落，并将 (9.5) 的证明单列为
`operator/logical_error_dictionary.md`；两处已复核，均正确。

## 九项标准库证书的 fresh 独立复算

全部退出状态 0，保存输出逐项解析为 PASS / verified=true：

| 验证器 | 独立输出 |
|---|---|
| codes/certify_purifier_obstruction.py | purifier_obstruction_independent.log |
| entropy/certify_pairwise_pauli_mask.py | pairwise_pauli_mask_independent.log |
| operator/verify_cycle_kernel.py | cycle_kernel_independent.log |
| operator/verify_singlet_structure.py | singlet_structure_independent.log |
| codes/certify_schur_tests.py | schur_tests_independent.log |
| codes/certify_k4_nonantidegradable.py | k4_nonantidegradable_independent.log |
| codes/certify_k4_instrument.py | k4_instrument_independent.log |
| operator/certify_k4_bkm.py | k4_bkm_independent.log |
| entropy/certify_entropy_method_floors.py | entropy_method_floors_independent.log |

K4 dual 的配对严格 < -0.01023；其六个 exact positive-definite lifts
覆盖所有 complex symmetric extensions。instrument 的全部 56 个矩阵元、
Pauli/trine/constant 分支的 Hessian 公式已另手推。浮点 SDP、数值扫描及
optimizer 收敛不参与任何严格结论。有限实现检查不替代 all-n 解析证明。

## 明确未证的事项

尚未证明报告 (8.2) 或 (9.4)，未找到最终 R_*，未构造饱和当前上界的
singlet code，未证明 regularization 可移除、全局 Ic concavity 或 K4 的
容量值。没有做完整 literature-priority 调查，也没有声称多项式时间优化
所有 multiplicity 输入。PDF 版面 QA 与最终发布由主控负责。

详细推导分见本目录的 COMPLETE_RE_PRIVATE_MONOTONICITY、
UNIFORM_INCREMENT_AUDIT、SCHUR_SINGLET_AUDIT、REACHABLE_MEMORY_AUDIT、
FIXED_REFERENCE_METHOD_AUDIT、LEAKAGE_FUNCTIONAL_AUDIT、
K4_NONANTIDEGRADABLE_AUDIT、YOUNG_AND_K4_CURVATURE_AUDIT。

