# 单向 tight sup m/n：第十三轮完整研究记录

最终 tight rate、全覆盖补偿和真实有效 fusion 尾仍开放。本轮没有新的最终容量括区。

先阅读 report/OVERVIEW.zh.md；完整排版证明见 report/round13.pdf。当前目标与两遍推导成果分别记录于 TARGET.md、CURRENT_RESULTS.json、root/BRIDGE_AND_TAIL.md。精确输入域 A_n tensor A_n、总 Pauli p、完整参考和真实互补输出均保留。

本轮主要已证：
- 无损谱清理、有效缓冲版本、真实环境满列 Gram；
- 支持内镜像及全部支持旋转的显式有限增益；
- 正得分且线性次优的实际平稳族；
- 实际互补通道完整保持 maximal f-divergence，以及每个正率近最优输入上的固定边缘 BS 替换线性障碍；
- 真正对数加权交换子核与 Umegaki 缺陷积分；
- CQ 和含量子核心类的合法外部局部比较，明确覆盖缺口；
- 可退化擦除通道的严格有限 tilted 非可加基准（不是 Kn 反例）；
- 技术误差的显式 fusion 求和，以及丢失置换重数的特定 CV 转换失效检验。

复核（从包含 research_round13 的目录运行）：

    python3 research_round13/verification/run_all.py

前三个任务只需 Python 标准库并用有理数运算。最后一个需要 NumPy，明确标为浮点诊断，不能替代全参数／全长度证明。内部交叉审查文件在各分支目录，最终审查在 audit/FINAL_ROUND13_AUDIT.md。

重建 PDF：

    python3 research_round13/report/build_report.py

需要 pandoc、xelatex、fonttools。已包含当前报告的 Noto Serif CJK 字体子集及许可证，原完整字体若不在 tmp/fonts 下则使用所附子集。PDF 编译日志和临时图片不列入交付清单。

inherited/Tight_Rate_Round12_Global_Structure_20261020.zip 完整保留第十二轮及递归历史记录。该继承包 SHA256 为 61784f4cf6f27df4e53cf32ac176d0b1e5ca53a494197c325ff19e57ba3f2e7e。MANIFEST_SHA256.json 是本轮成员校验；build_package.py 重建交付包。所有量词和未知余项的状态以 CURRENT_RESULTS.json 和主控整合为准。

