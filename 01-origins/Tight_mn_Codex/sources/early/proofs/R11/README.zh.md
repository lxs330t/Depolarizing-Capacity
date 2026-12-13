# 第十一轮：真实环境泄漏与局部码重优化

最终单向 tight sup m/n 尚未闭合。本包保留本轮的全部分支证明、有效范围、反例、有限检查与第十轮完整继承包。没有把固定 p 点检或定性 o(n) 当作最终判据。

建议阅读顺序：

1. `report/round11.pdf`：中文数学主报告，完整定义、关键证明、结算。
2. `TARGET.md`：唯一主命题 M、参考和物理输入范围。
3. `converse/SHADOW_CURVE.md`：本轮完全求解的实际单 qubit complete-observable-shadow 比较问题。
4. `local_codes/PROOFS.md`：局部重优化、支持与模块缺额、保留负得分的正交分解证书。
5. `leakage/PROOFS.md`：随机子集与 anti-flag 输入依赖泄漏证书，及其覆盖障碍。
6. `adversarial/PROOFS.md`：实际 exact-k 码中的线性公共相关，以及正得分族的零余项局部替换。
7. `root/BKM_CORRELATION_INTERFACE.md`：精确曲率字典与物理低权矩不能换错对象的说明。
8. `converse/PROOFS.md`：精确 KL 有限块认证、symmetry averaging 线性损失、倾斜目标的退化信道反例。
9. `adversarial/CROSS_AUDIT.md`、`adversarial/SHADOW_AUDIT.md` 与最终报告审核。
10. `inherited/Tight_Rate_Round10_General_Parameter_20261019.zip`：全部前序依赖与原始任务归约。

## 本轮结论分级

- 已证：单位置最优完整 shadow 曲线恰为物理 clone 曲线 f(p)；三参数完备性、Choi 分解与正 dual/SOS 证书覆盖所有允许的 HP 映射，而不额外假设它 covariant/unital。
- 已证：近满秩联合码及明确低产品参考代价类的有限块局部补偿。
- 已证：score-aware 正交分解定理；环境可读输入码标签与子块负得分可共同支付分解代价。
- 已证：实际高秩增长纠错码仍可有几乎不收缩的线性公共相关；即使联合得分为正也成立；该族通过合法局部替换满足 M，余项零。
- 已证：随机子集环境下界可以在实际线性距离 singlet 码上指数弱；不能据此判定真实泄漏小。
- 已证：精确 KL 固定块优化可计算，保持严格代数投影可行性；没有效率或渐近停止块长保证。
- 已证方法边界：全置换输入平均会损失线性得分；degradable 并不让 t=2Ic-S 可加；内部产品子码不存在性不能阻止外部重优化。
- 未证：所有困难码的统一有效覆盖、M 的一般次线性误差包络、最终 tight 数值区间与解析饱和公式。

本轮推导与文献已知机制分别标明，不主张完成了外部同行验证或证明了文献优先权。已知物理 clone 曲线与 no-cloning 容量线不是本轮新容量上界。

## 重放

四个严格脚本仅用 Python 标准库；局部有限矩阵诊断需要 NumPy。

```bash
python3 verification/run_all.py
```

本轮脚本路径由 `__file__` 定位，可在解压后独立运行。`converse/explore_shadow.py` 是发现阶段的可选数值探索，额外依赖 SciPy；最终 shadow 定理及其证书不依赖它。有限检查不代替全 n、全 p 的解析证明。

主报告使用 XeLaTeX；其所需中文字体子集随包保存。可在 `report/` 下编译两次 `xelatex round11.tex`。主报告中只是摘要说明的长常数论证，完整版本在对应分支文件中，未以摘要替代证明。
