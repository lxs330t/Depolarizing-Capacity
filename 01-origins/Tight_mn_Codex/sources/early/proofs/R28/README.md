# 真实噪声下的相关提取与局部重优化

日期 2026-10-24，第二十八轮，单向 LOCC tight rate 研究。

先读 REPORT.zh.md。核心正面结果是：

1. 输入测量的互信息破坏量可以精确或稳健地转成同一实际环境切割的价格曲率。
2. 指定测量的真实实现概率有精确 SDP、对偶和归一化 Gram 块证书；允许固定边缘加权误差，不要求完整输入恢复。
3. 在同一真实固定支撑仪器上，提取量与重新优化后的分支亏损可共同支付。
4. 显式局部比较态可排除一类原始曲率不可提取、但净增益不具竞争力的固定背景输入。

未完成：完整 G_n 有效消失尾界、匹配最终 converse、新的操作率数值区间。

## 阅读路径

- REPORT.zh.md：中文完整定义、核心证明及当前缺口。
- extraction/PROOFS.md：任务实现、SDP、实际 pair 测量、两基信息排斥。
- converse/ROBUST_EXTRACTION.md：一次 cq-CMI 误差和状态加权版本的完整证明。
- root/GRAM_PINCHING_CERTIFICATE.md：实际 Gram 的解析可行证书。
- root/LOCAL_EFFECT_RANK.md：完整 singlet 效应秩与物理支撑的精确关系。
- closure/INTERFACE.md：显式局部比较与净增益排除、任务必要成本。
- audit/PROOFS.md：两类实际 parity、固定预算障碍、交叉核查。
- closure/PROOFS.md、converse/PROOFS.md：其他路线适用范围及通用障碍。擦除例子是对第十六轮已知非可加性障碍的更短说明，不算新发现。
- 各 SOURCES.md：原文链接、读取范围和归属。
- root/PROOF_AUDIT.md：审查范围及修正。

## 复现

Python 3、NumPy、SciPy 足够。在当前解压目录执行：

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verification/verify_interfaces.py
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 audit/verify_parity.py

这些是少量有针对性的浮点交叉检查，不是优化值、容量或有向区间证书。解析定理不依赖这些数值。

prerequisites 保存本轮引用的若干前轮原文及主报告，供接续阅读；不是全部历史档案。MANIFEST_SHA256.json 记录打包文件的校验信息。任何下一步研究应先保留真实噪声、完整参考及外部局部重优化，不能把本轮接口当作已完成的覆盖定理。

