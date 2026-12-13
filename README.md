# Depolarizing Capacity

**退极化信道的单向蒸馏率与量子容量**　研究记录 · 2026-12-13

从 [总报告 HANDOFF_CN.md](HANDOFF_CN.md) 开始。第 1 节定义原问题，第 2 节列出整个参数区间，第 3–7 节给出关键推导，第 8 节区分物理机制与猜想，第 9 节有可直接交给独立 Codex Work 的研究指令。

[逐篇索引与版本关系](INDEX_CN.md)　·　[复算记录及来源指纹](VERIFY_CN.md)　·　[整数区间复核](check_report.js)

$$
\mathcal N_p(\rho)=(1-p)\rho+\frac p3\sum_{P=X,Y,Z}P\rho P,\qquad
R(p)=\mathsf R_\to(p)=Q(\mathcal N_p).
$$

这里 $p$ 是三种非恒等 Pauli 错误的总概率。令 $H=1-h_2(p)-p\log_2 3$。速率单位是 ebit/输入对或 qubit/次。

| 位置 | 当前研究稿能支持的判断 |
|---|---|
| $0\le p\le p_L=0.03158327589\ldots$ | 项目推导给出一般编码的 $R=H$，尚待独立同行复核 |
| $p_L<p\le p_\times=0.18384175031\ldots$ | 一般编码等号开放。$p=.10$ 的最新上端为 $0.372718934084078$ |
| $p_\times<p<p_h=0.18928962491\ldots$ | 真实编码严格 $R>H>0$ |
| $p_h\le p<1/4$ | $H\le0$，已有正容量点。完整的正性范围与精确函数开放 |
| $p=1/4$ | 反可降解给 $R=0$ |

**两端的证据不对称。** 左端随机环空间码的双侧估计给无辅助超额的下界。右端对称侧信道辅助容量的双侧估计给无辅助容量的上界。一般容量的双 BKT 猜想和全区间函数均未证明。

## 证明与复算

[247 个原稿与代码入口](CATALOG_CN.md) · [1301 项内容清单](SOURCES.sha256) · [研究历史与缺件说明](INDEX_CN.md)

| 入口 | 阅读重点 |
|---|---|
| [原模型](01-origins/Tight_mn_Codex/notes/01_model.md) · [式 (4a)](01-origins/Tight_mn_Codex/continuation/cmi_next.md) | 原始最优比率、singlet 域和有符号尾 |
| [低噪声主证明](02-hashing/main/Hashing_Exact_CN.md) · [试点](02-hashing/prev/p10.md) · [Rényi 放大](02-hashing/lit/renyi_lift_CN.md) | 先核全输入等号，再检验根处的逆命题 |
| [端点初稿](03-endpoints/00_START_HERE_CN.md) · [双端点](04-double-bkt/00_START_HERE_CN.md) | 旧闭式反例、真实图码、辅助上界与纯态对判据 |
| [函数界](05-bounds/00_START_HERE_CN.md) · [探索稿](06-notebooks/README.md) | 区间证书、历史合稿、参数搜索和早期试探 |

~~~sh
python3 -B verify.py --full
node check_report.js
node 02-hashing/prev/verify_p10.js
~~~

已有资料缺第 24 轮独立原稿，R03 有一份早期压缩档曾受损。已保留可用报告和来源记录。原始推导按原版本保存，结论状态以总报告为准。

直接运行 `node check_report.js` 可核对四个关键根、试点换算、尾上界更新和指数常数平方比。

[上下界计算器](envelope.py) 支持十进制或分数输入。运行 `python3 -B envelope.py 0.1 0.184 1/4`，推导和误差说明见总报告 §9.2。
