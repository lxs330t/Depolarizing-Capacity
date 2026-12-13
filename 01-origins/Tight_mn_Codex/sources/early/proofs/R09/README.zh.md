# 第九轮：实际共同码、Pauli 卷积与合法局部重优化

请先读 `report/round9.pdf`。完整逐项证明在对应分支的 Markdown 文件中；报告不是对最终 tight bound 的成功声明。

## 当前精确状态

模型：总非单位 Pauli 错误概率 `p=1/5`，Bloch 收缩 `eta=11/15`，单向 Alice→Bob LOCC。输入是完整 singlet `A_n=M_(n,0)`；两半输入 `A_n⊗A_n` 不等于完整 `A_(2n)`。

已证且经交叉复核：

1. 任意参考和任意码的 Pauli 卷积熵斜率，及与互补克隆结合的全块长熵筛选。
2. 三项非负损失的精确恒等式与相反张量符号；它们本身仍不控制最终净增益。
3. 固定产品输出的最优合法 Bob 解码重叠精确相乘；相对熵比较提取两个合法局部生成码。
4. 显式离散投影多项式。对已证明覆盖的类，比较成本 `u<=C n^alpha`、任意固定 `alpha<1` 已足够给有效可求和 converse。
5. 真正的 `8+8` singlet 码：全部 scalar split A/B 及二阶 KL 数据相同，但实际泄漏严格不同；张量化后差异线性。不是主猜想反例。
6. 实际接收端存在与参考分数无关的线性纠缠成本，故原始产品输出凸包距离过强。解码后比较允许丢弃解码器不使用的因子，覆盖定理仍开放。
7. 一对循环动量扇区正规形只损失 O(log n)，但每个扇区内部仍有指数维数。
8. 精确整数 CV 输入、严格区间谱认证及明确有限长度 `M=2^192` 给出 `Q(N)>2^-217`。这是独立正性验证，不是阈值新纪录或有用的数值 rate 改进。

没有证明：全部困难码的低成本结构覆盖、统一有效的 `G_n=o(n)` 包络、原 sharp H、最终数值 tight rate。没有找到 H 的实际反例。

## 如何复核

在此目录运行：

```bash
python3 verification/run_all.py
```

该命令将八个证书复制到临时目录隔离复跑。`geometry/certify_isoweight_leakage.py` 需要 NumPy、SciPy：浮点库只寻找候选基，源矩阵、残差和熵界用精确整数/有理数复核。其他主检查器仅需标准库。正性检查可独立纯标准库运行：

```bash
python3 -S seed/certify_seed.py --reuse
```

`seed/exact_seed.json` 是输入整数表；`seed/seed_certificate.json` 含有理候选基及确切区间端点。小数仅为展示，严格端点由整数或 Fraction 字段定义。

数学证明不依赖有限测试外推，也不需要原论文未公开的幅度表。原论文的有限 CV→Dicke 误差界及显式大长度估计在 `seed/POSITIVE_SEED_PROOF_CN.md` 完整写明。

## 文件导航

- `entropy/ALL_CODE_PAULI_ORBIT_SLOPE_AUDIT.md`：全输入斜率、Fourier 克隆、三损失、熵窗口及中央壳层的宽涨落。
- `entropy/CYCLIC_SECTOR_NORMAL_FORM.md`：动量正规形、精确维数、分支合法性边界。
- `coding/LEGAL_LOCAL_EXTRACTION.md`：合法解码 SDP、相对熵接口、缩维、完整成本和解码后比较。
- `root/DISCRETE_PROJECTOR_POLYNOMIAL.md`：显式小误差投影多项式。
- `geometry/ACTUAL_SPLIT_ENUMERATOR_LEAKAGE_OBSTRUCTION.md`：实际同二次数据而不同泄漏的精确构造。
- `adversarial/ACTUAL_RECEIVER_ENTANGLEMENT_OBSTRUCTION.md`：原始输出相对熵路线的实际反例。
- `seed/POSITIVE_SEED_PROOF_CN.md`：正性证书与有限长度推导。
- `audit/`、`adversarial/FINAL_ROUND9_AUDIT.md`：独立分支审查。
- `inherited/Tight_Rate_Round8/`：第八轮自含包，含平坦正规形、实际壳层输运和放大依赖。
- `inherited/rate_foundations/`：更早的容量保持 singlet 归约与其必要证明。

旧文件中的相对路径 `research_round8/...` 映射到 `inherited/Tight_Rate_Round8/...`；第九轮脚本按自身位置运行，不依赖旧工作目录。

## 历史证据校正

此前的“750-qubit 正性”未在本轮找回完整证书，不能作为可复跑输入。旧数值上下界不因被打包而重新得到认证；新主报告不声称其为当前最优端点。公开 CV 论文的阈值主张约为 0.2029161，先前“公开阈值低于 .2”的概括应更正。本轮自己的严格证书只承担 `p=.2` 的正性与明确保守下界。

通过此前已证 `lim b_n/n=Q(N)`，本轮正性推出正平坦 singlet 种子存在；不等于已经给出实用长度和全部系数的正平坦投影。

## 继续研究时必须保留的主命题

对同一个任意高秩 `P⊂A_n²`，证明完整中央泄漏和两个局部重优化分数满足报告式(9)，或证明解码后合法产品前像比较的统一次线性成本。最终缺口是对所有困难输入的覆盖，不是 Bob 解码器是否可分解。

禁止直接以全部二阶 scalar 枚举量重建泄漏、把输出分支免费当成新输入、丢掉局部优化松弛、把任意逻辑纯因子按物理无关因子移除，或将内部多 agent 一致视为外部验证。
