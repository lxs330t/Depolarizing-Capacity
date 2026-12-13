# 第七轮：完整 K_n 的实际泄漏结构

本轮没有证明 H，没有得到 tight 数值，也没有改变此前容量端点。
主报告是 report/round7.pdf；生成源是 report/round7.tex。
新证明和严格证书位于本目录，前轮依赖随研究包一并保存。

## 核心推进

1. **任意谱到任意平坦码**：normal_form/EXACT_LAYERED_NORMAL_FORM.md。
   最大值仅差 log2 Z_d <= log2(1+ln d)；经典分层熵归属 Li。
2. **实际高秩延迟泄漏码**：normal_form/SINGLET_CONSTRAINT_AND_DEFERRED_LEAKAGE.md。
   rank 指数增长，任意 floor(L/200) 个真实环境完全与参考解耦；不是 H 反例。
3. **全码 Frobenius 障碍**：geometry/COMPLETE_CODE_GEOMETRY_AND_FROBENIUS_BARRIER.md。
   实际全相关优化区内，未白化 KL 平方缺陷已经自动指数小，不能直接替代泄漏。
4. **实际高秩线性负跨块修正**：
   geometry/SINGLET_ENVIRONMENT_SYNERGY_AND_NEGATIVE_CROSS_TERM.md。
   排除块环境近似超模性；其目标分数严格负，不是 H 反例。
5. **全阶函数--算子字典**：
   geometry/ALL_WEIGHT_SINGLET_FUNCTION_OPERATOR_DICTIONARY.md。
   精确保留 singlet 方程、Pauli 乘法和投影幂等性；尚未得到熵上界。
6. **真实记忆--相干余量字典**：
   converse/ACTUAL_CHANNEL_MEMORY_AND_ENTROPY_DICTIONARY.md。
   各参考系统明确；全码补偿 tradeoff 未证明。
7. **带真实长度偏移的条件闭合**：
   converse/SHIFTED_DINI_AND_LOCAL_REOPTIMIZATION.md。
   可求和余项不必是平方根；没有证明实际余项。
8. **独立审查与方法屏障**：adversarial/INDEPENDENT_AUDIT.md、
   adversarial/ERASURE_POSTPROCESSING_RATE_BARRIER.md。
9. **相干与 CV 定量接口**：root/LEAKAGE_COHERENCE_AND_CV_BRIDGE.md。
   明确全输入参考安全误差和模式/能量预算；没有构造全码 CV 近似。

## 验证

7 个核心脚本由独立新副本运行，均 PASS。完整日志与输出：
adversarial/independent_final_checks/。
根目录再核验其 SHA256 与当前冻结脚本一致：
reproduction/frozen_script_verification.json。

复跑：

    python3 research_round7/reproduction/run_all.py

需要 Python 3.10+，其中一个脚本需要 SymPy：

    python3 -m pip install sympy==1.14.0

其余六个只用标准库整数/Fraction。复跑在独立临时副本中执行，
不会覆盖原始证书；输出到新建 replay 目录。
有限实例核验不能替代全块长解析证明。

重建 PDF 需要 XeLaTeX、fontspec、AMS 数学包、mathrsfs；
已有重命名且附 OFL 的字体子集可直接编译：

    cd research_round7/report
    xelatex -interaction=nonstopmode -halt-on-error round7.tex

重复编译使目录与交叉引用稳定。修改中文内容时可能需要完整 CJK 字体；
现成子集只保证本报告字符覆盖。

## 未解决的最小桥梁

对所有完整联合 singlet 码投影 P，需要约束

    I(R:EF) >= [log2 rank(P) - 2 b_n - h_0(n)]/2

其中 b_n 是任意局部平坦码的最优分数，而 h_0 必须有显式可求和规模。
本轮精确压缩了这个问题，尚未证明它。
下一轮应围绕同一码投影的完整相对谱几何和局部重优化集中推进。
