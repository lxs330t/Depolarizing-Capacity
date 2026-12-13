# 第六轮：完整融合、量化损失和剩余证书目标

本轮在2026-10-17完成。原模型：q=1/5（非恒等Pauli总概率），η=11/15，Alice→Bob单向LOCC，误差为全局误差。原tight率、全块H、完整a8=0仍开放；没有改善原物理容量端点。

先读 `report/round6.pdf`（中文14页），再按需要读各目录证明笔记。顶层输出PDF也随交付提供。所有“新增”指本轮新增推导，不主张文献首创。

## 已完成的严格结果

1. `fusion/FULL_K8_KERNEL.md`：完整14维输入4+9+1融合核、参考安全Schur压缩、全部分支flag和精确Choi谱；j0/j1/j2严格NPT、j3显式35-outcome EB。输入融合相干全保留。
2. `fusion/HIGH_SPIN_EB_AND_CORRELATION_ORDER.md`：任意偶数块n=2k的j=k−1分支显式EB，j=k−r仅依赖≤2r位置约化算子；附局部pair-frame几何。非全局complete SDPI。
3. `root/SINGLET_FLAGS_LOW_ORDER_WEIGHT_AND_GAUSSIAN_LIMIT.md`：精确lazy-walk flag，固定关联阶edge的指数小权重，目标误差≤4PS，Maxwell弱CLT。高斯化的是输入独立经典flag，不是逻辑量子通道。
4. `root/EXACT_DEPHASING_STABILITY_FRONTIER.md`：任意量子记忆，J_t≥Φ_t(C)≥(ln2)^2 t²(1−t²)C³/3；Φ为capped-density放大问题的精确frontier，物理态全域最优性未证。本条加强并取代audit/DEPHASING_CUBIC_STABILITY.md中较弱4/27系数；旧界仍成立。
5. `entropy/CONDITIONAL_TENSORIZATION_CORRECTION.md`、`THREE_PAULI_RARE_PRIOR_OBSTRUCTION.md`：准确边缘修正k_RM−k_M，GHZ与稀有先验的严格障碍；纯RMA时的非线性可观测性正结果。未延伸到实际混合hybrid。
6. `audit/SINGLETON_PAIRING_LOSS.md`：熵依赖加权泄漏、秩尾稳定性；0≤max T2(K4^60)<1/50000 bit，非负输入S<1.000848bit。这不是完整K240，也未证明第60次精确零。
7. `codes/COMPLETE_FUSION_BOUNDARY.md`：完整K8与双用的严格近纯负性；输入融合pinching不一定提高T2。
8. `codes/MAXMIXED_EXACT_ENTROPY.md`：完整K8恒等混合输入的严格负Ic区间，非全域优化。
9. `codes/NON_AD_PRIVATE_ACTIVATION.md`：完整K8归一化j1分支严格非AD、正混合系综私有差；外加50%erasure下辅助激活。外加资源不属于原模型，未证明两信道零容量。
10. `codes/GAIN_LOSS_MECHANISM.md`：同一固定有理输入中j0/j1正私有差被其他分支负差严格抵消；不声称全输入补偿。
11. `audit/DEGRADABLE_ERASURE_T2_OBSTRUCTION.md`：可降解qutrit erasure仍可产生T2超可加性，精确秘密共享反例；不是原通道或H反例。

## 具体但尚未解出的有限目标

`root/FULL_K8_ZERO_REDUCTION_TO_ANTIDEGRADABLE_COMPONENTS.md`：若j1、j2分别有量子剩余θ1≤0.1、θ2≤0.09的真实AD分量分解，则完整a8和两用最大值都为0，严格余量>1/200。写出了等价的Choi对称广播延拓SDP，但未构造可行X。j1严格见证要求θ1>0.0398，并未排除预算。预算核验PASS不是SDP可行性PASS。

即使这一有限目标成功，仍需对所有偶数块控制优化后净相关增益。不能用正原始Γ替代正净增益，不能由固定块正值否定未指定常数G的H。

## 复现

Python 3.12下测试，运行：

```bash
python -m pip install -r requirements-strict.txt
python research_round6/reproduce_strict.py
```

若已进入research_round6目录，则 `python reproduce_strict.py`。脚本创建隔离副本，顺序复跑16个strict verifier，输出每项日志和 `reproduction/reproduction_status.json`。主控本轮fresh-copy复跑全部PASS；独立审查另有一轮完整复跑和针对性证书复算。

核心依赖为NumPy和SymPy；浮点矩阵只作谱候选，最终符号依赖exact rational残差和显式连续性误差，或纯整数/CRT。有限例检查不是全块解析定理的替代；解析证明在对应Markdown和报告中。

`search_*.py`、`explore_*.py`、`probe_*.py`及含discovery/probe命名的JSON全是探索。真实双K8数值探针有正原始Γ但负净增益，不能当作严格结论。探索可需SciPy：`pip install scipy`。

编译PDF：在 `research_round6/report` 运行 `xelatex round6.tex`（四遍完成目录引用）。随包字体subset已覆盖冻结源；若新增中文字需重建subset。完整字体来源和OFL见assets。`build_report.py`在原始全字体不存在时沿用已附subset。

## 证据与目录

- `audit/ROUND6_THEORY_AUDIT.md`：推导逐项交叉审查。
- `audit/AUDIT_STATUS.json`：审查agent记录；`reproduction/reproduction_status.json`：主控另一次隔离运行。
- `ROUND6_STATUS.json`：本轮最终已证/条件/开放状态。
- `SHA256SUMS`在压缩包顶层：全部封存文件散列。
- 包内research_round4和research_round5是继承正规形、旧QCE比较和探索依赖；其旧报告不是本轮新增结论。
- 第四、第五轮昂贵750-qubit容量下界本轮未重跑。原容量旧区间保持7/187500000000<R*<0.09719。
