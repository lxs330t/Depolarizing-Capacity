# 第十七轮：外部条件控制、真实 Petz 回流与内部因果补偿

本包研究单向 noisy-EPR 的 tight sup(m/n)。最终 tight rate、有效的 G_n 尾界和新的容量数值区间均未得到。本包区分已证定理、沿用归约、条件性桥梁及开放问题，不以有限计算外推全块长结论。

建议依次阅读：

1. `report/OVERVIEW.zh.md`：模型、结果分级与剩余缺口。
2. `root/INTEGRATED_CAUSAL_BRIDGE.md`：整合 M17.1–M17.7，给出内部条件项与合法局部重优化的精确补偿恒等式。
3. `report/round17.pdf`：完整证明、跨领域一手文献与独立审查。
4. `audit/FINAL_AUDIT.md`：独立审查结论和适用范围。

`optimality/`、`kernel/`、`bridge/`、`audit/` 分别为四个合作分支。`root/` 还包含完整算子谱/BKM 接口及实际绝对近最优输入的最坏相关滤波障碍。`inherited/` 只保存证明依赖，不计为本轮新增结果。

核心正面结果：

- 任意相容外部量子条件的目标偏差由完整泄漏以无维数常数控制；不能把局部边缘的完整泄漏替换成联合输入的泄漏。
- 真实重数跃迁具有量子详细平衡；均匀参考 Petz 回流的小时间生成元是 singlet 上的交换共轭，且有显式 diamond 余项。它本身不是有限时间交换半群。
- 对同一个固定近最优见证，正部面积预算可以转成有效 G_n 界；实际衰减预算仍未证明。
- 真实输入域中的严格障碍排除全输入统一 tilted 比较及由近最优性直接控制最坏相关滤波范数的路线。

完整有限复核：

```bash
python3 verification/run_all.py
```

全部脚本仅用 Python 标准库及精确整数/有理数。有限证书不替代解析证明。

重建 PDF 需要 Python/fontTools、pandoc、XeLaTeX、xdvipdfmx、pdfinfo：

```bash
python3 report/build_report.py
```

随包字体子集可重建未修改文本；新增字符需用 `--font /absolute/path/to/full-font.otf` 提供完整 Noto Serif CJK SC。字体许可证保留于 `report/assets/`。重打包运行 `python3 build_package.py`。哈希清单和 ZIP 校验脚本见根目录及 `verification/`。
