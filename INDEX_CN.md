# 原稿索引与证明依赖

[返回总报告](HANDOFF_CN.md) · [复算范围](VERIFY_CN.md)

[直接打开原稿、附录和验证器](CATALOG_CN.md)。目录 01–05 是展开的正式材料，06 保存额外历史合稿及试探源文件。全部 1301 项按 [SOURCES.sha256](SOURCES.sha256) 核对。阅读不需要历史页面权限。

## 1　原始问题与有效尾

主目录为 `01-origins/Tight_mn_Codex/`。顺序是 `README_START_HERE.md`、`notes/01_model.md`、`notes/02_ledger.md`、`notes/03_root.md`、`notes/04_transfer.md` 及实验笔记。R01–R35 的底稿索引是 `sources/early/HISTORY.md`、`PROOF_LEDGER.md`、`evidence/REPORT_INDEX.json`，后两篇也在同一 early 目录。R36–R54 位于 `sources/rounds/`。较早独立原稿中 R24 已缺失，按日期查到 R23 和 R25，仍未找到 R24 的独立文件。另据 [早期来源说明](01-origins/Tight_mn_Codex/sources/early/COVERAGE_AND_PROVENANCE.md)，R03 的一份旧 ZIP 当年损坏，曾恢复 93 个通过 CRC 校验的条目，另有 R03 报告副本。无法断言损坏容器中没有其他条目。历史说明所指早期全量语料和当前摘编目录不同，当前覆盖以 SOURCES.sha256 为准。不能把后续回顾当作补齐原稿。

| 阶段 | 可重用的对象 | 边界或已发生的修订 |
|---|---|---|
| R01–07 | 单向 Choi 规约、singlet 容量保持、调和谱分层、互补 Gram | 低阶枚举量不能确定完整环境熵 |
| R08–11 | 典型错误壳、互补克隆、带权 Pauli 响应与低权纠错条件 | R09 的小位置集克隆边缘对任意相关输入可用，需注意给出哪一侧界 |
| R12–19 | 支撑变化、噪声输运、重数条件化、带旁观删除及有符号尾 | 码内切片有反例，保留原单块域上的外部竞争 |
| R20–35 | 同树正核、真实代价、支撑出生、融合和可降解扩展 | R35 的指定扩展精确路线要求额外容量相等，见总报告的私密性分离 |
| R36–40 | CP 支撑、共同树、BKM 代价、好叶净覆盖、二块到四块的转移 | 融合误差已有尾，四块最优值交换仍需证明 |
| R41–43 | 固定错误重量壳与局部缺口 | 典型壳换元付出次线性代价，壳内独立乘子公式不能照搬 |
| R44–46 | 最优平坦根泄漏、秩差、同长度转换 | R45 否定 R44 的二次模态充分证书。保留原含完整熵的耦合问题，容量接口用 R46 |
| R47–51 | 有限 POVM 与对偶、受限测量的局部化缺口、终端截断、量子剩余 | 代数折叠与物理旋转分块的节省不能自动相乘 |
| R52 | 码内逐输入代价、物理替换与半熵切割。小噪声有四自旋精确结果 | 固定四位的零增益只去掉一个尺度。一般重复码的真实泄漏可广延 |
| R53–54 | 转置恢复的错误配对，陪集 pinching 的带符号旗标修正 | 保真度目标需换回原分数。真环境的合法读出可以做见证 |

**后续 122 份材料。** 在 `continuation/` 下读 `REPORT.md`、`regrouping.md`、`balanced_cut.md`、`physical_replacement.md`、`average_gain.md`、`bob_covering.md`、`ambient_entropy.md`。再读 `cmi_next.md` 式 (4a)、`cmi_sectors.md`、`sector_round.md`、`sector_payment.md`、`sector_root.md`、`rate_bridge.md` 和 `spin_recoupling.md`。数值演进另看 `precision26/`、`pilot_next/`、`sector_pilot/`。原始降维资料有 `dimension_reduction/INDEX.md` 和 27 份输入。使用原始 $t=2I_c-S$ 时务必将 $S$ 换算为 bit。

## 2　一般非稳定子输入、低噪声精确性和真实码

`02-hashing/history/` 是 175 个早期试点文件的完整副本。其 `baseline/` 选录老模型与后续推导，原论文和所有早期附录仍以 01 为准。主稿 `main/proof_CN.md` 配套 `logdet/`、`icc/`、`ss/`、`extension/`、`examples/`。读 `02_TAIL_CN.md` 时把谱筛选常数更新到下面的 `prev/p10.md`。

`02-hashing/prev/` 的历史主稿原有页面链接，以下给出等价的文件定位。早期猜想按总报告修订。

| 相对位置 | 用途 |
|---|---|
| `main.md` → `upper1.md` → `upper2.md` | 辅助容量低噪声主项、任意维旁信息、迹对数积分和谱局部化 |
| `upper3.md` → `upper4.md` | 相对余项加强稿，后者的维数统一估计另行核查 |
| `lit.md`、`n5.md`、`block.md`、`light.md` | 互补单次容量、五次全谱、一般块长谱尾、支撑与非稳定子排除 |
| `p10.md`、`verify_p10.js`、`p10_verify.txt` | 当前试点上界、纯 BigInt 运算与参照输出 |
| `one.md`、`rnd.md` | 单校验起点与多校验对先前指数的改进 |

其余路径以 `02-hashing/` 为根。完整核查建议按以下顺序进行。

1. `main/Hashing_Exact_CN.md` §§1–4 及式 (8a)，再读 §§5–7 的应用与推广。`main/Hashing_Unital_Qubits.tex` 是英文主稿。互补推论见 `lit/literature_CN.md`。
2. `main/projectors_CN.md`、`global/obstruction_CN.md`、`global/proof.md`、`lit/renyi_lift_CN.md`、`lit/random_entropy_CN.md`。先分清能构造物理反例的违反和只会破坏一种证明的违反。
3. `abupper/{AB,FOUR,ARIMOTO}_CN.md`，`stabs/{arimoto,line_masks,rank3}_CN.md`，`nonstab/anti_check.md`。逐行检查输入是稳定子投影、同一基的混合，还是任意非对易态。
4. `random/two_level_CN.md` → `main/multilevel_CN.md` → `random/multilevel_nolog_CN.md` → `random/constant950_CN.md`。含对数的中间估计另见 `random/multilevel_constant_CN.md`。

## 3　两个临界端点

| 路线 | 原稿及对应问题 |
|---|---|
| 初版端点 `03-endpoints/` | `01_Upper_CN.md` 非渐近上界及旧式反例，`02_Assisted_CN.md` 辅助滤波，`03_Physical_blocks_CN.md` 固定块，`04_Left_CN.md` 全混邻域，`05_Literature_CN.md` 文献与物理极限，`Endpoint.tex` 合稿 |
| 最新右端 `04-double-bkt/` | `01_Upper_CN.md` 式 (1)–(10) 观测量提升、频率窗口和物理块界。接 `02_Lower_CN.md` 的辅助构造，再读 `03_Physical_CN.md` 式 (15)–(19) 纯码字和 `04_Plane_CN.md` 共同局域平面 |
| 最新左端 `04-double-bkt/` | 先读 `05_Cycle_CN.md` §§1、2、4 和 `08_Finite_CN.md` §1，再读 `07_Sharp_Cycle_CN.md` 和 `06_Optimize_CN.md`，最后复核 08 的整数证书。05 的 §§3、5 保留对数渐近的独立路径 |
| 文献与对象 | `09_Research_CN.md` 标记外部来源、易错步骤与开放问题。`Double_BKT_Research_CN.md` 合并原稿，`Double_BKT_Modes.png` 为两端模式示意，图像不承担数值证明 |
| 区间估计 `05-bounds/` | `00_START_HERE_CN.md`、`knots.json`、`verify_curve.py`、`certified.txt`、`rate.py` 及图源。旧上界仍可用，单点数值取总报告的较新证书 |

## 4　版本定位

| 研究包 | 展开位置 | 内容关系 |
|---|---|---|
| `Tight_mn_Research_Handoff_20261212.zip` | `01-origins/` | 旧路线及 122 份后续文件，旧容器的恢复版由 `python3 -B verify.py --restore` 按需重建 |
| `Tight_mn_Old_Route_Dimension_Reduction_Codex_20261119.zip` | `01-origins/` 的早期部分 | 原始清单和 843 个文件。若使用此版，后续内容可另从 02 的 baseline 查找，不能假设所有目录完全相同 |
| `Tight_mn_p010_Proofs_20261212.zip` | `02-hashing/history/` | 175 个文件已与较晚版本的对应目录逐字节比对 |
| `Hashing_Strong_Conjecture_20261213.zip` | `02-hashing/` | 228 个文件，等同于 03 的 previous.zip |
| `Depolarizing_BKT_20261213.zip` | `03-endpoints/` | 17 个文件，等同于 04 的 previous.zip |
| `Double_BKT_20261213.zip` | `04-double-bkt/` | 23 个文件。解开两层 previous.zip 即有 02、03、04 |
| `R_p_bounds_20261212.zip` | `05-bounds/` | 独立补充，未嵌入 04 |

直接克隆本仓库已含这些稿件，无须再次展开。额外的合稿与参数试探见 [06-notebooks](06-notebooks/README.md)。总报告第 9 节的接续指令只依赖明确给出的定义及任务。
