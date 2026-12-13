# 第五轮：有限块目标已闭合，最终 tight 容量仍开放

本轮固定研究总 Pauli 错误率 q=1/5（Bloch 乘子11/15）的退极化信道，
原任务为 Alice→Bob 单向 LOCC、全局误差趋零的噪声EPR蒸馏。

最终严格主结论是，对任意跨块纠缠、相干和秩的输入，

\[
2I_c(\tau,K_4^{\otimes\ell})-S(\tau)\le-S(\tau)/140,
\qquad1\le\ell\le59.
\]

因此原定 B4 的最大值严格等于零；最大化输入恰为纯态。
这覆盖236物理qubit的“每四个qubit各自为singlet”乘积子空间。
它不等于完整 K236 的优化。

另严格证明：

- 任意有限量子记忆的 sharp 二次滤波熵界、条件信息插值及后验熵强凹性。
- 真正 K4 的容量上界24810383/361017000；每物理qubit的该编码类上界为24810383/1444068000。
- 普通两用相干信息的近纯边界在 epsilon≤2^-102 时严格为负；内部全域尚未闭合。
- 精确排除variance-dominating signed lift，以及complete BKM/相对熵环境占优路线。
- 该类旗标比较权重已最优；第60块判据失效不是实际正值见证。

原始物理容量的旧严格区间7/187500000000 < R* < 0.09719未改变。
全块长H、普通C4^(2)=0和最终tight sup m/n仍未证明。

## 阅读顺序

1. `report/round5.pdf`：中文完整报告，先读最终定理和范围。
2. `entropy/DEPHASING_QUADRATIC_59.md`：最终59块证明与精确参数。
3. `entropy/CONDITIONAL_QUADRATIC_DOMINATION.md`、`GLOBAL_QUADRATIC_MEMORY_FILTERING.md`：核心记忆工具。
4. `codes/QUADRATIC_FILTER_CURVATURE.md`：严格曲率推论。
5. `codes/COMPLETE_BKM.md`、`kernel/NO_SIGNED_LIFT.md`：被否定的更强顺序。
6. `root/FINAL_DEPHASING_COMPARISON_OPTIMALITY.md`及损失恒等式：下一步精确难点。
7. `audit/FINAL_THEORY_AUDIT.md`：独立审查与未闭合部分。

早期physical6块与trine-only25块材料作为独立基线保留；最终结果以59块版本为准。

## 复算

从本目录的父目录运行：

```sh
python research_round5/reproduce_round5.py
```

核心有理证书只依赖标准库。完整BKM外向区间验证需要numpy、sympy==1.14.0、mpmath==1.3.0。
`requirements-verification.txt` 给出所用版本。代码为每项验证建立独立临时拷贝，
防止不同进程覆盖证书，结果写入`reproducibility/root_verification.json`。
少量前轮精确物理字典依赖位于同包`research_round4/codes/`。

`explore*`、`search*`、`*_discovery*`是数值发现，不是全域证明。
PDF排版需XeLaTeX；报告附带用于此文的Noto字体子集及OFL许可。
前轮昂贵750qubit端点计算本轮未重跑。
