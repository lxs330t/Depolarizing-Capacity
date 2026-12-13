# 单向 tight sup(m/n)：第十八轮可复核研究交付

最终 tight rate、有效物理 buffered remainder、有效联合收益尾均仍 OPEN。没有新数值容量区间。本轮是已经核查的有限结构与归约进展，不能把已知误差的可求和性当作未知物理增益的有效控制。

阅读顺序：

1. `report/OVERVIEW.zh.md`：中文结论、意义及限制。
2. `root/INTEGRATED_FINITE_REDUCTION.md`：模型、常数成本长度删除、同长度完整融合、Gaussian计数、精确rate接口。
3. `root/ENTROPIC_ERROR_TRANSPORT.md`、`root/GAUSSIAN_NOISE_COUNT_REDUCTION.md`：统一量子条件运输与连续计数规约的完整证明。
4. `optimality/PROOFS.md`：TP平坦记忆、局部信用、有限曲率及矩阵Gaussian提升。
5. `kernel/PROOFS.md`：真实完整环境、shell pinching、ROC及恢复路线的边界；`bridge/PROOFS.md`：所有有限长度归约与多尺度条件结论。
6. `audit/PROOFS.md`、`audit/FINAL_AUDIT.md`：实际反例／障碍与独立审查。`root/FLAT_INPUT_FOUNDATION.md`自含重证一个继承基础；`root/PURE_STATE_LOCAL_PLATEAU.md`说明局部优化的限制。

每个分支有 `STATUS.json`、`LITERATURE.md`；根目录 `CURRENT_RESULTS.json`冻结结果状态，`RESUME.md`给后续接续要求。文献表列明实际读取范围与不能迁移的前提。此交付不声称重新打包全部历史研究，也不把已有量子容量编码定理当作本轮原创。

复现有限精确证书（Python3标准库；不要使用`-O`）：

```bash
python3 verification/run_all.py
```

六个程序使用整数／有理数，保留真实有限singlet、完整参考与实际物理Pauli。它们检查代数实例与归一化，不以数值点替代全n／全p解析证明。统一结果写入`verification/ALL_CERTIFICATES.json`。

重建完整PDF需要Python fontTools、pandoc、xelatex、xdvipdfmx、pdfinfo。报告包含字体子集与许可证；不改文字时可直接：

```bash
python3 report/build_report.py
```

如增加汉字，可用`--font /absolute/path/NotoSerifCJKsc-Regular.otf`重新做字体子集。数学源及构建器全部保留；最终PDF通过文本边界与逐页缩略图检查，关键公式页另以较高分辨率目检。

日期：2026-10-21，Asia/Shanghai。所有信息量单位为bit，只有显式ln用自然对数；p是总非恒等Pauli概率。单向LOCC未变为双向。
