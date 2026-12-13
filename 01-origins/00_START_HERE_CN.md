# 单向 noisy-EPR 最优渐近 m/n · 新对话交接

打包于 2026-12-12。原资料日期为 2026-11-19，最近一轮研究记录为 2026-11-21。以下路径均相对于本交接包的解压根目录。

## 给新 Codex 对话的第一条消息

> 请在本项目接续单向 noisy-EPR 最优渐近蒸馏率研究。先读交接包的 `00_START_HERE_CN.md`、`Tight_mn_Codex/continuation/sector_round.md` 和 `sector_payment.md`（后两篇在同一目录），再对照 `cmi_next.md` 的式 (4a)、R52 原文和最新试点证书。以非恒等 Pauli 总概率 p=0.10 为试点，研究典型扇区内的一般非稳定子编码。在同一物理切割上保留全部分支、真实概率和净收益的符号，检验实际最优平坦根的条件与原域单块竞争能否给出显式趋零的 r(k)，并接回 T_G+T_λ。请区分有限块精确结果、一般率证书和仍待证明的推广。若无法闭合，请用原模型算例定位第一条缺失的不等式，并尽量压窄认证区间。说明哪些结论对整个 0≤p≤0.10 成立，附证明、常数及可重跑代码。

## 已经走到哪里

模型为 Alice 向 Bob 的单向蒸馏，三个非恒等 Pauli 各以概率 \(p/3\) 发生。每份输入的渐近产率等于相应退极化信道的量子容量。对偶数块长 \(n\)，项目已建立
\[
\mathsf R_\to(p)=a_n/n+T_G(n)+T_\lambda(n),\qquad
T_f(n)=\sum_{j\ge0}\frac{f(2^jn)}{2^{j+1}n}.
\]
\(a_n\) 是完整原单块 singlet 域上 \(2I_c-S\) 对全部输入的最大值。记 \(b_n\) 为双块域上同一得分的最大值，则 \(G_n=b_n-2a_n\)，\(\lambda_n=a_{2n}-b_n\)。两项都非负。[定义及证明](Tight_mn_Codex/notes/01_model.md)

| 适用范围 | 可沿用的结论 |
|---|---|
| 全部编码，\(p=0.10\) | \(0.372508156338603160<\mathsf R_\to<0.410917907119177\) ebit/输入对。下端来自 hashing，上端来自 96 维可降解扩展。超过 hashing 的空间小于 \(0.038409750780573840\)。[试点证明和见证](Tight_mn_Codex/continuation/sector_pilot/REPORT.md) |
| 全部编码，\(0\le p\le0.10\) | \(0\le\mathsf R_\to(p)-R_h(p)\le1.15624872\,p^2\log_2(1/p)\)，其中 \(R_h=1-h_2(p)-p\log_2 3\)，零点取连续值。[全区间证书](Tight_mn_Codex/continuation/sector_pilot/curve.json) |
| 原域有限块 | 对 \(0\le p\le0.10\)，\(K_4\) 和 \(K_4^{\otimes2}\) 的相干信息都由完全混合输入唯一取到最大，双块值恰为单块值的两倍。对 \(p=.10\)，原有符号分数满足 \(a_4=0\)、\(0.212530150318<G_4<0.713519055934\)。双块有符号最优平坦根全为秩二；在同一切割上，用七个偏置给检验损失作上界后，单块竞争仍有至少 \(0.02398978685576\) bit 的**相干信息**余量。[有限块证明与数据索引](Tight_mn_Codex/continuation/sector_round.md) |
| 原尾，\(p=0.10,\ n=2^{48}\) | \(a_n/n>0.372508088486227\)，\(T_G+T_\lambda<0.038409818632950\)，其中 \(T_\lambda<2.66\times10^{-11}\)。现有一般编码证书在这一尺度留下的主要差额属于核心尾的控制问题。[单块下界](Tight_mn_Codex/continuation/cmi_next.md) · [六段重耦合](Tight_mn_Codex/continuation/spin_recoupling.md) · [合并最新上端](Tight_mn_Codex/continuation/sector_pilot/REPORT.md) |

## 第一条缺失的不等式

固定偶数 \(k\ge6\)，在原域 \(A_k^{\otimes t}\) 上，只需找到一列 \(t\to\infty\) 时逼近 \(Q(K_k)\) 的输入和同一切割上的合法读出，使
\[
\limsup_{t\to\infty}\frac{L_E-L_B+\sum_i(\delta_{B,i}-\delta_{E,i}-H_i)}{kt}
\le r_{\rm s}(k)
\]
具有显式的 \(r_{\rm s}(k)\to0\)。这里 \(L_V\) 为局部读出损失的总相关，\(\delta_{V,i}\) 为当前块与块外记录相关的读出损失，\(H_i\) 为同一原单块相干信息最优值减去条件竞争态的平均得分。原式 (4a) 使用有限偏置上包络时，每位再加 \(4/(k^2\ln 2)\)。R52 控制更换码内输入造成的泄漏；典型参考环境自身的跨块相关是尚未被支付的自由度。已有真实最优四位根及重复码可用于检验候选证明。[原式 (4a)](Tight_mn_Codex/continuation/cmi_next.md) · [等价的有符号恒等式与充分判据](Tight_mn_Codex/continuation/sector_payment.md) · [原模型算例](Tight_mn_Codex/continuation/sector_root.md)

对典型扇区中局部非交换矩阵因子对数维数的加权块平均有显式上界 \(h(k)=o(k)\) 的码族，已有 \(r_{\rm s}(k)=[9\log_2(k+1)+h(k)]/k+2/(k+1)^3\)。一般近容量序列是否满足上述净收益界仍开放。若在原域完成这一步，\(T_G+T_\lambda\le C(n,k)+e_I(k)/k+r_{\rm s}(k)\)，可取偶数 \(k\to\infty,\ k=o(n)\)；要得到指定精度的具体产率，还要夹住相应有限 \(a_n\)。[转移费用](Tight_mn_Codex/continuation/rate_bridge.md) · [量词与常数](Tight_mn_Codex/continuation/sector_payment.md)

## 各轮资料和复算入口

| 研究阶段 | 先读 |
|---|---|
| 模型、旧 singlet 路线与降维原稿 | [原包主页](Tight_mn_Codex/README_START_HERE.md)；按序读 [notes/01 至 05](Tight_mn_Codex/notes/01_model.md)。原文重点为 [round09](Tight_mn_Codex/sources/early/evidence/reports/round09.tex)、[R45](Tight_mn_Codex/sources/rounds/R45.pdf)、[R46](Tight_mn_Codex/sources/rounds/R46.pdf)、[R48](Tight_mn_Codex/sources/rounds/R48.pdf)、[R52](Tight_mn_Codex/sources/rounds/R52.tex)、[R54](Tight_mn_Codex/sources/rounds/R54.tex) 及[降维索引](Tight_mn_Codex/dimension_reduction/INDEX.md)。 |
| 有符号分裂、共同 Y 标签、平衡切割 | [旧路线账本](Tight_mn_Codex/continuation/REPORT.md) → [物理重新排组](Tight_mn_Codex/continuation/regrouping.md) → [平衡切割](Tight_mn_Codex/continuation/balanced_cut.md) |
| 物理替换、平均净收益与真实环境 | [R52 物理替换](Tight_mn_Codex/continuation/physical_replacement.md) → [平均净收益](Tight_mn_Codex/continuation/average_gain.md) → [Bob 接近全混合](Tight_mn_Codex/continuation/bob_covering.md) → [环境熵](Tight_mn_Codex/continuation/ambient_entropy.md) |
| 条件互信息、有限偏置和典型扇区 | [条件互信息与式 (4a)](Tight_mn_Codex/continuation/cmi_next.md) → [典型环境](Tight_mn_Codex/continuation/cmi_sectors.md) → [最新研究摘要](Tight_mn_Codex/continuation/sector_round.md) |
| 数值上界与区间证书 | [precision26](Tight_mn_Codex/continuation/precision26/REPORT.md) → [pilot_next](Tight_mn_Codex/continuation/pilot_next/REPORT.md) → [sector_pilot 最终端点](Tight_mn_Codex/continuation/sector_pilot/results.json)。前轮数值均保留，引用最新区间时用最后一项。 |

从交接包解压根目录开始执行。哈希核对只需系统工具，矩阵探针和端点证书使用 Python 3 与 NumPy。

~~~sh
shasum -a 256 -c HANDOFF_SHA256SUMS
cd Tight_mn_Codex
python3 verification/verify_integrity.py
python3 verification/check_local_gain.py
python3 verification/probe_root4.py --p 0.10 --rank 2
python3 continuation/sector_coherent.py
python3 continuation/sector_odds7.py
python3 continuation/sector_pilot/verify.py
python3 continuation/sector_pilot/curve.py
~~~

## 原始附件的来源

上传时的文件名为 `Tight_mn_Old_Route_Dimension_Reduction_Codex_20261119.zip`。旧临时路径已失效，现有目录保留了原 SHA-256 清单及其中全部 843 个文件。[`original/` 中的内容恢复版](original/Tight_mn_Old_Route_Dimension_Reduction_Codex_20261119_CONTENT_RESTORED.zip) 收录这 843 个文件及清单本身，逐文件已按原哈希校验。原 ZIP 容器的压缩字节和元数据无法核验。原包内另附的降维 ZIP 仍可按原字节核验，连同其中 27 份输入均已保留。

`Tight_mn_Codex/` 是可直接开始工作的展开版，包括上述原始资料和 `continuation/` 中全部 122 个后续研究文件（32 篇 Markdown、42 个 Python 文件、48 个 JSON 文件）。`HANDOFF_SHA256SUMS` 可核验本次交接的逐文件内容。早期历史记录的覆盖范围沿用原包，第 24 轮独立原稿原本即缺；详见[历史索引](Tight_mn_Codex/notes/02_ledger.md)。
