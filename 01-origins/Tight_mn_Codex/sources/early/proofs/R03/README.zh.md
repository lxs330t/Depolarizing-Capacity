# 单向 noisy-EPR tight rate：第三轮证明材料

本轮没有给出 tight 容量值，也没有改善第二轮的数值端点。研究始终限定 Alice → Bob 单向 LOCC、全局误差渐近为零；总 Pauli 错误率 q=1/5，Bloch 系数 η=11/15。

当前严格区间仍为

\[
7/187500000000 < D_\rightarrow(\rho_{1/5})=Q(\mathcal D_{1/5}) < 0.09719.
\]

先读随包 PDF，再按下面索引查看完整证明、量词与证书。`final_result.json` 记录本轮状态；`reproducibility/root_verification.json` 是主控在新临时目录重新运行全部九个验证器的记录。

## 已闭合的主要结构

1. **原逐块模板的 sharp 方法下限。** 对所有输入成立、势函数一致为 o(n) 的 marginal-prefix 递推，其最佳每物理 qubit 常数精确等于 1。exact-type 压缩纯化给下限，精确增量恒等式给匹配上限。仅限制最终全局 singlet 或 SU(2)-invariant 前缀仍不能修复它。
2. **保留整个容量的固定 singlet 正规形。** 任意输入经 2-wise Pauli mask、集体 SU(2) twirl、低自旋选取与 singlet completion，只支付 O(n^(2/3)+log n) 相干信息及次线性物理长度成本。完整 Catalan multiplicity 保留。
3. **精确互补 multiplicity 通道 K_n。** 自旋标签与维数熵在 Bob/环境两侧精确抵消；标签概率有有理生成函数，且与逻辑输入无关。循环删除、Gram/PSD 锥和 Young 核字典明确。
4. **真实小块基例。** K_4 精确为 Pauli＋noisy-trine measurement＋constant instrument，输入维2、Bob维6。严格证书证明它非 antidegradable；负混态相干信息又排除 degradability。其 C_1=0 尚未证明，数值搜索不是结论。
5. **方法下限的更正。** 非物理 complete-RE 比较仍保持 private capacity 单调性。singlet 正规形也保留 private capacity；不能宣称这两项自动绕开 private-information 方法 floor。
6. **新的整体研究对象。** 固定有限 λ≥1，令 δ=S−I_c=I(R:E)，T_λ=S−λδ。已证明在完整 singlet 输入上正则化的 max T_λ/n 恰为 Q。这只是容量等价的量子泄露计费重写；尚未证明 sharp 的全局算子上界或匹配编码。

## 证明索引

- `entropy/increment_and_potential_no_go.md`：精确双边增量、常数1、full-Choi 推广与 singlet/cut scope。
- `entropy/fixed_reference_and_entropy_tilt.md`：输入熵势成本、固定参考流程、Geometry amortization 的准确模型。
- `entropy/pauli_flat_normal_form.md`：增长阶局部边缘完全最大混合且保最优相干信息率。
- `operator/singlet_multiplicity_channel.md`：固定 singlet 主定理、精确互补性、输入独立分支及 valence-bond 算子锥。
- `operator/schur_rate_reduction.md`：一般单 Schur 扇区的 O(log n) 成本、CP 子核与循环删除。
- `operator/young_kernel_blocks.md`：多项式 Choi 核与 Manivel 已有 multiplicity-free 定理；不缩减任意输入密度矩阵。
- `entropy/singlet_leakage_and_quantum_functional.md`：零环境泄露密度的正规形和固定 λ 的 T_λ。
- `operator/logical_error_dictionary.md`：singlet 子码的 Knill–Laflamme/swap 精确字典。
- `entropy/fixed_reference_affine_gap.md`、`operator/fixed_reference_gap.md`：固定参考候选及其严格方法 floor；不是已证 converse。
- `operator/private_capacity_singlet_boundary.md`、`operator/reachable_memory_cone.md`：private 正规形与可达量子记忆的闭包。
- `codes/CODE_RESULTS.md`：编码线证书入口。
- `audit/FINAL_AUDIT.md`：审核范围、已证与未证的边界；其余 audit 文档逐项列出。

## 一次重算九个严格验证器

只需 Python 3 标准库，在本文件所在目录运行：

```bash
python reproduce_round3.py
```

脚本在独立临时副本中运行九个验证器，保存每个日志、输入 SHA-256 和退出状态，不覆盖冻结证书。它会创建／更新本地 `reproducibility/root_verification.json`。解析证明负责所有块长的结论，有限计算只验证其具体算子与常数。

数值发现脚本另外需要 NumPy/SciPy/CVXPY。`k4_Ic_scan.json`、SDP 搜索的 `.npz` 等仅是发现记录，不能替代标准库验证器。九个 verifier 中没有信任浮点优化器的证明步骤。

## 第二轮基线

完整旧证明包作为 `baseline/Tight_Rate_Round2_20261016.zip` 附在第三轮总包根目录。若要复算旧数值端点，将它解压到独立目录，按其 README 操作。本轮没有重新运行昂贵的 750-qubit 区间任务，也没有把未完成 checkpoint 当成证明。旧证书已在第二轮独立复算并冻结。

本轮报告的 XeLaTeX 源在 `report/round3.tex`。复编译时将旧包中的 `research_round/fonts/` 放到本目录的同级 `research_round/`，或按本机字体调整源中的字体路径。

## 仍未完成

必须在同一个完整 multiplicity 算子锥上证明全块长上界，并给出达到相同 R* 的编码。低阶矩、局部 BKM、K_4 非反降解与容量等价重写均不完成这一步。固定参考正熵仿射族已有 0.0278673094 的方法成本下限；该数不是 Q 的下界。四路下一轮应集中一个全局量子泄露计费命题，持续检查方法 gap 与饱和，而非重启已排除的逐前缀归纳。
