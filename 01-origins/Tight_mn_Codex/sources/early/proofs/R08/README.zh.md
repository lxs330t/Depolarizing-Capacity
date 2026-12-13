# Tight 单向率：第八轮研究与复现

日期：2026-10-19。模型：Pauli 概率 (4/5,1/15,1/15,1/15)；
完整 singlet 输入，Alice 到 Bob 单向任务，完整 Stinespring 参考和环境。

本轮没有证明 H 或最终 tight rate，没有改善数值容量端点。
“已证”指完整解析证明和独立数学审查，不表示证明助手验证。

## 先读什么

1. report/Tight_Rate_Round8_20261019.pdf：15 页中文主报告。
2. comparison/SHARP_SHELL_TRANSPORT_AND_CONSTRUCTIVE_COMPARISON.md：
   实际二项噪声与单一中央壳层的全块长归约。
3. entropy/SINGLET_PRESERVING_CODE_AMPLIFICATION.md：
   substate、合法纠缠生成、保 singlet 的放大及局部平坦分数之间的桥梁。
4. adversarial/FINAL_ROUND8_AUDIT.md：独立审计与数学冻结的 TeX SHA256。

主结论：

\[
|F_n-F_n^0|\le96\sqrt n+4\log_2(n+1),\qquad
|\mathcal G_n-F_n^0|\le96\sqrt n+6\log_2(n+1).
\]

这里 \(F_n^0\) 是恰有 \(k_0=\lfloor n/5+1/2\rfloor\) 个 Pauli 错误的完整
平坦码净增益，**尚无所需统一上界**。不能删除右边的 \(F_n^0\) 并声称 H。

另对合法的同块长纠缠生成量 \(\mathsf C_n(p)\)，\(p_0=15/64\)，

\[
b_n-16\le \mathsf C_n(p_0)\le b_n+\Lambda_n(p_0),
\]

其中 \(\Lambda_n\) 对所有偶数 \(n\ge4\) 均显式；
固定或多项式小成功率下，成本为可有效 Dini 求和的
\(O_s(\sqrt n\log^2n)\)。generation 与 transmission 的有限保真度口径有区分。

## 唯一仍需闭合的主机制

可以主攻中央壳层的全码泄漏—局部重优化不等式；或者主攻操作量

\[
\mathsf C_n^{(2)}(p_0)\le2\mathsf C_n(p_0)+r_n
\]

的显式可求和余项。两者都有已证明的返回原始 tight-rate 问题的逻辑链。
当前没有证明任一剩余命题。任意环境谱测试也不是 Bob 的合法解码器。

## 严格复现

数学证书脚本只需要 Python 3 标准库：

~~~sh
python3 reproduction/run_all.py
~~~

脚本在 reproduction/replay/ 复制冻结源码后分别运行，保留日志和 JSON。
包含 7 个严格脚本：96 个见证分组实例、448 阈值谱积分检验、
三轴局部 Stinespring 协变与 21 个 Chebyshev/fallback 实例、
28 相邻/83 直接壳层耦合、16 二项实例、
512 二项/512 Catalan 与 24 满支撑扰动、
支撑 Gibbs 缺口及 8382 个高重量乘子检查。
这些实例验证常数、支持和归一化，不能替代全块长解析证明。

报告重建需要 XeLaTeX 与 Python fontTools；包内已含重命名的 Noto 字体子集和 OFL。
运行 python3 report/build_report.py；输出位置由脚本末尾给出。
PDF 文本与几何边界已检查，全部 15 页已渲染复核。

## 依赖与范围

- inherited/ 仅保留本轮调用的前轮解析依赖：
  精确平坦正规形、singlet 延迟泄漏构造、实际负块修正、
  接收方增强、fusion 与保留长度偏移的 Dini 闭合。
- 正分数 padding 定理以**给定实际正平坦种子**为明确条件。
  旧 750-qubit 正性证书不在当前可独立核验材料中；本轮不重新确认该种子的存在性，
  也不把正 coherent information 当作正 \(T_2\)。
- 主壳层归约、完整谱证书、共同投影多项式接口和操作量夹逼不依赖上述正性。
- preliminary/ 的较弱 \(O(\sqrt n\log n)\) 版本只供审计追溯；
  当前权威常数是 SHARP_SHELL_TRANSPORT... 的 \(O(\sqrt n)\) 版本。
- 不打包所检索论文全文；文献链接与适用假设保留在证明和账本中。
- 不包含浮点探索脚本、运行时安装目录、身份凭据或上传助手。

FILES_SHA256.json 记录包内文件的内容校验和。
主 TeX 数学冻结 SHA256 为
0cc557699cc7906a5a9f36a7f9e7463c598db1d5f303993abd5fb6265eb07acd。

