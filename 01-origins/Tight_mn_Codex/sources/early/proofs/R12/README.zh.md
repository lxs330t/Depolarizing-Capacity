# 单向 tight sup m/n：第十二轮研究包

最终 tight rate 与所有码的有效补偿命题 M **仍然开放**。没有宣称改进最终最优容量数值。本包保存完整数学推导、相互独立的审查、精确有限证书以及与精确证书分开的 NumPy 诊断。

## 建议阅读次序

1. `report/round12.pdf`，48 页左右，中文综合结论后接全部证明附录。
2. `report/OVERVIEW.zh.md`、`root/RESEARCH_LEDGER.md`、`TARGET.md`，核对哪些已经证明、哪些仍未证明。
3. `adversarial/PROOFS.md`：本轮核心，真实信道中对所有正交分解均成立的方法间隙定理。
4. `operator/PROOFS.md`：完整参考泄漏证书、实际全阶双核、正确 KL--Fourier 对象与范数转换障碍。
5. `coverage/PROOFS.md` 与 `coverage/PPT_METHOD_GAP.md`：有效尾目标的放宽与实际双向松弛的严格间隙。
6. `local_codes/PROOFS.md`：实际种子全参数谱、严格区间与显式局部码。
7. 各 `AUDIT*.md`、`REPORT_AUDIT.md` 与 `verification/`。

模型保留完整参考、真实环境、全部 singlet 重数及简并；联合输入为 A_n tensor A_n，不是整个 A_(2n)。p 为总非单位 Pauli 概率。所有区间结论有解析或严格有理证书；有限内部点仅用于分离的数值诊断。K4 只作为实际全块长构造的固定种子。

## 核心结果

- p∈[11/100,3/25]、n=4m、m≥2^24：合法联合增长纠错码的得分在[n/64,n/32]；它每个子码的局部边缘得分都为负。因此任何“边缘得分＋纯态零基线”的正交分解都留下至少 n/64 预算；外部重新选择的合法局部码却支付全部联合得分，M 在这族上余项零。
- 给出所有长度、完整参考的泄漏下界，以及以同一个中心化 Pauli 压缩量表示 Bob 与环境 HS 相关的精确全阶两核。它们不是最终熵上界；无权范数向熵的提升有严格障碍。
- 最终有效收敛可要求参数固定的累计 fusion 路径尾，而不必先逐尺度取参数最坏包络。抽象反例严格区分两者；尚未构造实际信道的有效势。
- 一段实际紧区间内双向蒸馏与单向容量有严格间隙，排除上界双向蒸馏的层级自动收敛到本单向目标。

## 复现

在本目录的上级运行：

```bash
python3 research_round12/verification/run_all.py
python3 research_round12/verification/run_all.py --with-numpy
```

第一条只需 Python 标准库；第二条另需 NumPy。检查不会证明主命题 M，解析量词与误差见正文。PDF 重建另需 pandoc、XeLaTeX、fontTools；已附所需字体子集与其 SIL OFL 许可，运行 `python3 research_round12/report/build_report.py`。

`inherited/` 内保留上一轮完整 zip（其中递归保留更早依赖）。仅重放本轮脚本不需解包历史 zip；阅读继承证明时再解包。`MANIFEST_SHA256.json` 固定每个交付文件的摘要，不含自身。内部审查不等于外部同行评审。
