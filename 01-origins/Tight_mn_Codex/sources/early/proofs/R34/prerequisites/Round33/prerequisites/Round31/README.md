# tight m/n Round 31 — independent continuation packet

日期：2026-10-25。先读 REPORT.zh.md，随后读 agents/scales.md D3.4–D3.5 和 agents/weighted.md 正核部分。

本包包含第31轮全部五路详细推导、主控综合证明、内部审查、一个实际模型身份检查和本轮使用的第30轮前置材料。它不声称包含此前所有轮次的完整历史。

## 最重要的结果与状态

- 对实际完整 singlet、所有偶数 n≥2、整数 k≥1，a_kn/(kn)≥c_n/n−C*/sqrt(k)−1/(kn)，C*=4e+16exp(−e/2)<15；c_n=max coherent information，a_n=max[2Ic−S]。这是统一可达转换，不是原 G_n 尾部幂律。
- 实际单 Pauli 方向参考敏感正核，以及以实际 CP 比值控制的有限响应双边界；完整参考和任意输入秩均保留。
- 同一真实前向旗标的局部／联合信息节省与外部重优化亏损漂移精确配对。
- 单噪声坐标最优值分别凸，响应随自身噪声下降；跨坐标共同优化器仍未控制。
- 有限开秩凹代理与对偶可认证，但外层参考选择仍非凸；实际近纯开秩存在得分势垒。
- 原 G_n 有效尾部、最终 tight m/n 和相干信息有效全局 converse 均未证明；没有原操作率新认证数值。

## 文件

- REPORT.zh.md：完整对象、主结论、选定证明及路线边界。
- agents/variational.md：A，有限噪声价格、统一误差、全局包络、共同优化器。
- agents/weighted.md：B，实际核、CP截断、全参考正核、实际多位置覆盖障碍。
- agents/reopt.md：C，平滑凹代理、有限信用、产品张量化、外层松弛。
- agents/scales.md：D，谱无关Rényi桥、统一两尺度转换、有效性量词。
- agents/audit.md：E，独立推导及关键审核，真实量子记忆和开秩障碍。
- COMMON.md：任务初始统一约定；最终报告和审查优先于预研猜想。
- KNOWN_GAPS.md：明确未闭合目标与不可作出的推断。
- prerequisites/：本轮实际使用的第30轮前置材料。
- verification/：一个固定K4身份核对、结果、文档检查；没有优化扫描。

## 继续研究的建议输入

使用完整Kn；保持两个块都受实际噪声；参考R始终是完整纯化；局部参考包含另一输入；不固定p=1/5。下一条新不等式应研究多位置和不同噪声剖面的共同优化约束，或直接给相干信息的有效全局converse。不要把单方向核矩的几何尾称为原G_n块长尾，也不要把有限凹内层优化称为原问题全局认证。

运行身份检查：

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verification/verify_round31.py

所有证明是内部研究材料，不声称优先权，尚未经外部同行评审或形式化验证。
