# 版本核对与可重跑的检验

[总报告](HANDOFF_CN.md) · [原稿定位](INDEX_CN.md) · [独立整数复核](check_report.js)

## 0　从新检出的仓库开始

~~~sh
python3 -B verify.py
python3 -B verify.py --full
node check_report.js
node 02-hashing/prev/verify_p10.js
~~~

第一条核查 1301 个文件的独立总清单、旧清单和嵌套包。第二条还会运行六个入口，含早期完整性测试、四组正式检验和曲线验证器。两条 JavaScript 命令另用支持 BigInt 的 Node.js。所有命令在仓库根目录执行。完整复核不需要外部数据或安装科学计算包。

原交接包 `01-origins/original/` 中的 844 项内容恢复版与现有展开文件重复。运行 `python3 -B verify.py --restore` 可重建这个 27072213 字节的 ZIP。实测用 zlib 1.2.12 得 SHA-256 `e79a7ae394658e3a9f1d62838f1f393dcfdd46ef6bb79e9d523a959ef31cca3a`，与原交接清单相同。不同压缩库可能给出不同容器字节。默认检查按各文件内容核验，不依赖压缩器。恢复只针对 12 月 12 日恢复版。

## 1　先核对总报告的数字

支持 BigInt 的 Node.js 环境在仓库根目录运行 `node check_report.js`，只需标准 JavaScript。脚本使用放大 $10^{55}$ 倍的闭区间，乘除向外舍入，平方根、立方根用整数二分。对 $1\le x\le2$ 采用 $z=(x-1)/(x+1)$，对数级数截到 159 次，正尾项的上界为 $2z^{161}/[161(1-z^2)]$。实际 JavaScript 运行结果如下。

~~~text
0.0315832758935583 < p_L < 0.0315832758935585
0.1838417503149803 < p_x < 0.1838417503149806
0.18928962491 < p_h < 0.18928962492
0.24365184707501 < p_pl < 0.24365184707502
Verified the p=0.10 conversions, dyadic tail update and exponent ratio.
The scalar 1461/10^7 and a_n/n lower bound require their source proofs.
~~~

这些比较核对数字的换算和变号。单调性仍要从定义证明。脚本把 $1461/10^7$ 的 nat 超额上界和原 $a_n/n$ 下界视为输入。前一数字由原稿 `prev/p10.md` 和 `prev/verify_p10.js` 给出，后一数字取自 `continuation/cmi_next.md`，不由新脚本单独推出。

## 2　原始包指纹

以下 SHA-256 在本次组装时取自对应研究包的原始字节。Git 的对象 SHA、ZIP 容器 SHA-256 和包内单个文件的 SHA-256 是三个不同的量。重新打包即使正文不变也可能改变容器指纹。

~~~text
b6ebf3f1d61c1015eef4cc5fcef6a800dbafb036fd748170b170b24d278fb8f7  Tight_mn_Research_Handoff_20261212.zip
2bda76f13e196e4b5bce227dd17275213bd025de2222ac6bfd5943d6b7753118  Tight_mn_p010_Proofs_20261212.zip
50851825555d07d567303000bfe0067e928928da672a6328cf47d6859632dace  Hashing_Strong_Conjecture_20261213.zip
d39e9dd4e760ffc39847c1ca4bc1185462a037e73b9aca15d24f7c74a4d96dc1  Depolarizing_BKT_20261213.zip
8d1f022ca90b7effb74edc24c1e6f4f1121637bd607babb1c30f987b7374b94a  R_p_bounds_20261212.zip
d020aee052fe0d0806d6be0ea05d41141e23be71e1636562fb6b0c4672f4ab50  Double_BKT_20261213.zip
~~~

2026-11-19 的历史资料以逐个文件的旧清单为准。2026-12-12 交接时恢复的 ZIP 不能反证旧容器的元数据相同。R24 独立原稿的缺失见索引。

## 3　仅有历史包时的复算入口

如果在独立工作区拿到的是压缩包，可在空目录用 Python 3.9 以上版本按下列顺序展开。先检查所用文件名和上表的容器指纹，避免用解压操作覆盖正在修改的工作树。数字目录是约定名称。03 和 02 的原包已经嵌套在 04 中，无须另找。

~~~sh
python3 -m zipfile -e Double_BKT_20261213.zip 04-double-bkt
python3 -m zipfile -e 04-double-bkt/previous.zip 03-endpoints
python3 -m zipfile -e 03-endpoints/previous.zip 02-hashing
python3 -m zipfile -e Tight_mn_Research_Handoff_20261212.zip 01-origins
python3 -m zipfile -e R_p_bounds_20261212.zip 05-bounds
~~~

若只拿到 11 月旧包，可单独解压到 01，原始 843 项在该版本核对。另查看 02 的 `history/baseline/` 以定位后来式 (4a) 的相关文件。只使用最新包可以运行以下四组 Python 检查和一点 BigInt 验算。

~~~sh
python3 -B 02-hashing/history/verify_all.py
python3 -B 02-hashing/verify_all.py
python3 -B 03-endpoints/verify_all.py
python3 -B 04-double-bkt/verify_all.py
node 02-hashing/prev/verify_p10.js
~~~

不要打开 Python 的优化开关，脚本使用 assert。执行目录内的原始 SHA 清单不应改动。需要额外检查原始档案和曲线时分别运行

~~~sh
(cd 01-origins/Tight_mn_Codex && python3 -B verification/verify_integrity.py)
(cd 05-bounds && python3 -B verify_curve.py)
~~~

早期矩阵探索另需 NumPy。一些原始文件使用 LaTeX 风格定界符，无法直接渲染时可阅读源码。历史链接仅用于定位，主报告优先给出文件名和证明编号。

## 4　本次核对的范围

| 对象 | 本次结果 | 能核实什么 |
|---|---|---|
| 01 的原始完整性检查 | 通过。843 个文件、822 条来源记录、27 个输入、早期 34 篇及后期 19 篇主要原稿 | 相对于现有清单的完整性 |
| 02/history | 默认七组检查通过 | 旧谱筛选、行列式、试点尾、低噪声、完全相干信息、辅助容量和扩展下限的数值步骤 |
| 02 | 默认检验通过 | 各项有限区间、低噪声根、受限输入与随机编码中的可计算证书 |
| 02/prev 的 BigInt | 在支持 BigInt 的 JavaScript 运行时重新执行，输出与原记录一致 | 两组区间回返计数 3811 和 156。上界对应的放大整数为 37271893408407703815485206021779226546813113303403 |
| 03 | 默认检验通过 | 旧闭式反例、频率窗口有理式、60 组非对易矩阵。未编译英文 TeX |
| 04 | 默认检验通过 | 小图配对、有限码整数下界、矩阵提升、滤波器与 162 对纯码字。纯码字浮点诊断的最大差约为 $1.22\times10^{-15}$ |
| 05 | 已重新运行，30 个节点、145662 个区间全部通过 | 原包 28 项逐一匹配，另外保留 CHECKS.txt |
| 新增 check_report.js | 在支持 BigInt 的 JavaScript 运行时通过 | 四个根的夹逼、试点单位换算、尾界新端点和两常数平方比 |

**有限检验不证明无限块长命题。** 特别是先固定块再复制、任意参考维数的一致性、极限图的交错次序、全部 $1<\alpha<2$ 的步骤，仍需逐行复核原文。复核时请记录所使用的原始版本、命题和误差界。
