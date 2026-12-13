# 单向 tight sup(m/n)：第十九轮

本轮完整推导、文献范围和独立审查。最终 tight rate 以及实际联合增益的有效尾仍为 **OPEN**；没有新的已认证容量数值区间。

建议先读 report/OVERVIEW.zh.md，再按证明编号查阅：

- renewal/PROOFS.md：实际停止 instrument、完整参考账目、8/16 长度增量、常数记录信息、4/8 真实泄漏增量、加权全局缺口占用、条件尾定理。
- physical/PROOFS.md：共同相干旗标、真实 Werner 环境、完整 16 维 bath 谱、同误差次数相干信用、共同背景消去、条件信息界面与真实四粒子范围反例。
- bridge/PROOFS.md：严格同谱 Bayes／物理分支、平均真实泄漏输运、带全部局部缺口的联合比较、优化支撑的相对熵条件及 quantum Blackwell 范围。
- root/RESTART_RESOLVENT_AND_SLOW_MODE.md：完整实际 singlet 上的 resolvent、可见慢模式和不包含近最优性假设的范围。
- audit/FINAL_AUDIT.md、audit/CROSS_AUDIT.md：独立逐项检查、精确近最优 padding 与 OPEN 判断。

CURRENT_RESULTS.json 与 RESUME.md 是下轮的状态入口。所有新结果均有解析证明；有限证书不是全块长定理或容量证明的替代。

## 复现证书

Python 3，依赖 SymPy 和 NumPy：

    python3 verification/run_all.py

从任意目录运行脚本均可。两套基础物理 instrument 证书仅使用标准库整数和 Fraction。其余精确检查使用符号矩阵、多项式和有理数。physical/verify_bath_credit.py 另含明确标记的浮点诊断；其中的有限 p 取值不作为证明判据。脚本生成的 JSON 列出每项范围，不进行容量优化。

## 重建报告

依赖 Python fontTools、pandoc、XeLaTeX、xdvipdfmx、pdfinfo。未修改正文时可使用 assets 中附带且保留许可证的字体子集：

    python3 report/build_report.py

输出 report/round19.pdf。若修改正文并新增中文字，使用完整 Noto Serif CJK SC 字体：

    python3 report/build_report.py --font /absolute/path/NotoSerifCJKsc-Regular.otf

PDF 中数学推导与各分支 Markdown 源一致。字体子集及许可证属于可复现材料；没有引入额外的物理资源或 LOCC 辅助资源。

## 不能据此宣称的结论

常数 deletion 成本、常数信息记录、条件化的近最优保持以及正则化精确恒等式，都没有独自决定联合增益尾。条件递推是未来物理不等式的充分验收标准，其物理前提尚未证明。优化支撑上的相对熵字典是一般变分条件，不能把它说成新的普适 converse 或自动 degradability。
