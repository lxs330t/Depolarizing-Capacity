# 本轮一手文献核查索引

本表记录本轮实际检索并核查的相关定理、证明位置或适用范围。不是“全部论文逐页精读”的声明。各分支 PROOFS.md 还给出各自使用的位置；所有导入工具的前提都保留，没有把相关论文当作已证明主命题M的黑箱。概率约定应逐篇核对。

| 方向 | 一手来源与位置 | 本问题中的作用与边界 |
|---|---|---|
| 算子代数、完整熵不等式 | Gao--Zhao, https://arxiv.org/html/2608.19685v1 ，Prop2.3、Sec3.3--3.4、Cor3.10 | 重建序控制的凸性比和完整reset估计；不是一般SDPI自动张量化 |
| 量子Markov/条件期望 | Gao--Rouze, https://arxiv.org/html/2102.04146v3 ，Sec2.3、Thm1.1 | 完整指标与熵权重背景；任意码不自动满足其混合假设 |
| 收缩的严格障碍 | Cao, https://arxiv.org/html/2608.13204v1 ，Prop2、Prop4、Sec3.4 | 普通量子固定参考SDPI可不张量化；不否定本轮特殊完整reset证明 |
| 测度集中与高纠缠子空间 | Hayden--Leung--Winter, https://arxiv.org/pdf/quant-ph/0407049 ，ThmIV.1、Eq7--11 | 在同一Haar随机码上控制所有向量纠缠；明确原文exp底2的换算 |
| 解耦与编码 | Hayden--Horodecki--Winter--Yard, https://arxiv.org/pdf/quant-ph/0702005 ，ThmI--II、Lemma3.1 | 本轮重新推导最大混态输入的Haar二阶矩、典型投影与显式误差 |
| 有效分析、Fekete | Boche--Böck--Deppe, https://arxiv.org/html/2010.09896v5 ，Thm27、Sec3--5 | 可计算极限与有效收敛的正确逻辑；不证明固定退极化容量不可计算 |
| Boolean函数/超收缩 | Montanaro--Osborne, https://arxiv.org/pdf/0810.2435 ，Sec5、Thm8.4；King, https://arxiv.org/pdf/1210.8412 ，Thm1 | 明确界定普通无参考范数链；本轮只反驳这个指定链条 |
| 改进超收缩 | Beigi, https://arxiv.org/html/2105.00462v2 ，Thm2--4 | 熵敏感改进可能仍有用；未声称全部HC被排除 |
| Gibbs/纠错统计物理 | Stengele et al., https://arxiv.org/html/2510.03090v2 ，主定理、Sec5--6 | CSS Gibbs态混合假设不自动适用于任意容量码 |
| 单向蒸馏与信息序 | Ahmed et al., https://arxiv.org/pdf/2603.23417 ，DefIII.1、PropsIII.2--3、SecIV | all-n less-noisy条件和spin-alignment剩余假设必须保留；未提供退极化等式 |
| 协变/旗标上界 | Wang, https://arxiv.org/html/1912.00931v3 ，Props1、3、Cor4；Fanizza et al., https://arxiv.org/abs/2008.02461 | 有效上界不等于完备上界层级；没有未经证明的Q收敛结论 |
| 完整输入置换对称 | Baghali Khanian--Leung--Smith, https://arxiv.org/html/2610.02176v1 ，Thm2、Cor3、SecIII | 限制整个输入的置换不变性；不允许把任意码免费平均成Ω |
| 表示论与近期可达构造 | Agarwal et al., https://arxiv.org/html/2605.09138v2 ，方法与种子构造 | 对称子空间优化改善可达阈值；不是singlet全码converse |
| 精确有限证书 | Krohn-Grimberghe, https://arxiv.org/html/2608.15870v2 ，Sec5--6、AppsA--C | 整数/有理谱证书的可借鉴格式；其p是per-Pauli，不能直接当本项目总p |
| 稳定子强converse | Tomamichel, https://arxiv.org/pdf/2607.23450 ，Sec1.1、6--7 | 保留稳定子编码范围；不消去所有码的正则化 |
| 二方蒸馏原始协议 | BBPSSW, https://arxiv.org/pdf/quant-ph/9511027 ，Eq7--8、A1--A3 | 两轮递归再hashing给本轮严格资源间隙；递归使用双向通信 |
| hashing/稳定子原始机制 | BDSW, https://arxiv.org/pdf/quant-ph/9604024 ，hashing/error-correction部分；Calderbank et al., https://arxiv.org/abs/quant-ph/9608006 | 导入标准hashing操作定理；有限常数另行证明 |
| 量子碎片化表示结构 | Sahu--Li--Sala, https://arxiv.org/html/2506.04637v1 ，Thm1、Eq10、AppA.3 | 最大不变态的载体/重数分解，不能推广成任意子码低纠缠 |
| 几何优化框架 | Zhu--Mao--Fang--Wang, https://arxiv.org/html/2509.15106v2 ，Sec4.5、Thm2 | 特定channel divergence的amortization collapse不自动证明2Ic−S可加性 |
| SDP层级范围 | Fawzi--Shayeghi--Ta, https://arxiv.org/abs/2203.02127 ，范围核查 | 正则化divergence或辅助容量的完备性不等于本单向Q完备性 |

CV/表示迁移的实质判断标准是能否保持中心化逻辑参考对象、真实噪声权重和对数/BKM谱度量；本轮没有把形式上的函数或Gaussian类比当成熵不等式。
