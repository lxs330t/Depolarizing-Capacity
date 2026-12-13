# Tight one-way noisy-EPR rate: Round16

最终 tight rate 和有效的实际联合增益尾仍 OPEN。先读 report/OVERVIEW.zh.md 与 root/MAIN_BRIDGE_AND_REMAINING_GAP.md。

本轮最主要的正面结果是实际自旋 birth-death/CPTP 重数过程，以及一次完整噪声增量的条件信息 reduction：完整条件信息损失与实际重数通道平均损失之间，差一个位于 [0,log2(n/2+1)] 的旧自旋历史 CMI。对外部任意量子参考成立。该有限比较已经接回原近最优响应窗口。

## 内容

- root/：整合逻辑、受控标签 CV 证明、有限最优性与量子条件量词。
- response/：三个二维正响应测度、实际折叠、局部参考成本。
- operator/：真实 CPTP transition instrument、速率、对数历史损失、完全指数及全块 replacement 障碍。
- reoptimization/：完整 shifted fusion、有限噪声正则性、条件性平均到逐点桥梁、有限 Hadamard 反例。
- audit/：独立审查、实际 A4 tensor A4 双符号证书、近最优类整体解耦障碍、精确 character 分布。
- literature/：主控一手文献核查及实际阅读范围。各分支另有 LITERATURE.md。
- inherited/：必要的第十五轮基础证明摘录与接口，明确不是本轮新增成果。
- report/round16.pdf：完整排版报告；full_report.md 和 round16.tex 为合并源。
- verification/：标准库精确证书统一回放、结果与 QA 记录。

## 精确复核

在本目录运行：

```bash
python3 verification/run_all.py
```

六个脚本仅使用 Python 标准库。有限证书验证实际矩阵、谱区间、完整参考、有限反例、生成元和精确矩；全 n,p 定理由解析证明承担，不从有限样本外推。

## PDF 重建

```bash
python3 report/build_report.py
```

需要 pandoc、xelatex、xdvipdfmx、pdfinfo、Python fontTools。附带的 CJK 字体子集及许可证可重建未修改文本；若增加新的汉字，使用 --font 指定完整 Noto Serif CJK SC 字体。plot_spin_cv.py 仅用于科研可视化，依赖 numpy/matplotlib；其浮点曲线不是精确证书。

## 范围

p 是总非恒等 Pauli 概率，任意声明紧区间 I 严格包含于(0,1/4)，不以 p=1/5 作为最终判据。A_n tensor A_n 与完整 A_(2n) 不能混同；后者由带显式长度偏移的真实 fusion 处理。未知 nQ-a_n 未被当作有效尾。没有新的数值容量区间、最优界纪录或优先权主张。

MANIFEST_SHA256.json 给出包内文件哈希。所有反例都明确区分全输入、原近最优类、模型外反例和仅抽象测度例子。
