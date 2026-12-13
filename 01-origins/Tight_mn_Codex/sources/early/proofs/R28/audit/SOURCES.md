# Round 28 D：文献与读取范围

以下只列直接使用或用于适用边界核查的一手资料，不以搜索未发现作为新颖性依据。

| 来源 | 本次读取范围 | 用途及限制 |
|---|---|---|
| Audenaert, [A Sharp Fannes-type Inequality for the von Neumann Entropy](https://arxiv.org/pdf/quant-ph/0610146) | 原 PDF，Theorem 1 及其定义的半迹距离规范 | `PROOFS.md` D28.17 使用其有限维熵连续性；不是全局量子容量收敛定理。 |
| Fuchs--van de Graaf, [Cryptographic Distinguishability Measures for Quantum Mechanical States](https://arxiv.org/pdf/quant-ph/9712042) | 原 PDF，Theorem 1、Eq. (46) 及证明定位 | D28.13 的环境严格迹范数收缩界；保真度采用未平方规范。 |
| Cubitt--Ruskai--Smith, [The structure of degradable quantum channels](https://arxiv.org/pdf/0802.1360) | 原 PDF §2，特别 Theorem 3、Lemma 2 | 审核 C 的 full-rank Choi 近降解障碍；C 的具体误差下界另行逐式重推，不声称文献首创。 |
| DiVincenzo--Leung--Terhal, [Quantum Data Hiding](https://arxiv.org/abs/quant-ph/0103098) | 摘要及任务范围 | 用于区分受限测量的状态区分与本题完整参考价格；没有把其 LOCC 范数界迁移成 price curvature 界。 |
| Bennett--Shor--Smolin--Thapliyal, [Entanglement-assisted capacity of a quantum channel and the reverse Shannon theorem](https://arxiv.org/abs/quant-ph/0106052) | 搜索检索到的原始摘要与通道互信息公式 | 通道互信息凹性的背景；本文价格凹性通过原报告纯 dilation 公式直接核对，不依赖额外定理。 |

内部原始材料：

- `output/Tight_Rate_Round27_20261023.md`：完整报告；本次针对 carrier completion、branch normalization、price identity、price concavity、product derivative、variable support 作独立核对。
- `output/Gn_Mechanism_Research_Review_20261023.md`：问题归约、正确联合增益符号、hard parity 与外部亏损的范围。
- `research_round23/regret/PROOFS.md`：C23.47--68，匹配价格、纯 dilation、曲率、完整泄漏分解。

供主控引用的本次浏览 refs（需要主控自行 open 后引用）：

- Audenaert PDF: `turn1273view0` / Theorem 1 定位 `turn1274view0`。
- Fuchs--van de Graaf PDF: `turn1273view1` / Theorem 1 与 Eq. (46) 定位 `turn1274view1`, `turn1274view3`。
- Cubitt--Ruskai--Smith PDF: `turn1273view2` / Theorem 3 定位 `turn1274view2`。
- Data hiding abstract: `turn1273view3`。

