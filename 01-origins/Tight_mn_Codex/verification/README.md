# 在新环境复现

从解压目录运行。下列入口也能以绝对路径从任意工作目录执行。所需依赖为 Python 3 与 NumPy；完整性检查只使用标准库。

~~~bash
python3 verification/verify_integrity.py
OPENBLAS_NUM_THREADS=1 python3 verification/check_local_gain.py
OPENBLAS_NUM_THREADS=1 python3 verification/probe_root4.py
OPENBLAS_NUM_THREADS=1 python3 verification/probe_root4.py --p 0.13 --rank 2
OPENBLAS_NUM_THREADS=1 python3 verification/legacy_r52.py
OPENBLAS_NUM_THREADS=1 python3 verification/legacy_r53.py
OPENBLAS_NUM_THREADS=1 python3 verification/legacy_r54.py
~~~

本包制作时新程序与三个旧程序均已实际运行。新程序的输出为 [results.json](results.json)，旧程序逐份输出为 [R52](legacy_r52_output.json)、[R53](legacy_r53_output.json)、[R54](legacy_r54_output.txt)。R52–54 脚本按原字节保存，分别核对逐输入泄漏与物理替换、解码 Pauli 配对、辅助旗标与算子界。更早各轮沿用已归档的证明与历史核查，未整体重跑早期大规模证书。

## 新脚本重算了什么

1. 构造完整四自旋 singlet 两个码字，枚举全部 256 个真实物理 Pauli 错误。由分支纯化的 \(RB\) 熵重算完整 \(S(E)\)，也从真错误 Gram 按块重算 \(S(E^L)\)。
2. 在三个 \(p\) 值校验有符号分裂恒等式、旗标的两项信用和正负号变化；四自旋配对自旋的纯叶得分为零。
3. 以固定复数混合态、两个不对易交换、两层不同强度的非投影分裂，保留四个混合末端。重算原树、单个二元检验、七层嵌套 Pauli 位移空间及零至四位克隆读出，检查下界方向及单调性。
4. 独立从原错误 Gram 构造 \(256\) 维环境，核对四个免费扇区的交叉零元、互补克隆全部 256 个 Pauli 矩、全部 255 个非零位移的二元块最优偏置。检验整树相消恒等式在固定读出、嵌套细分及有正切换费的读出三种情形的残差。
5. 输出 60 位重复码的解析概率和增益下界的十进制值。程序不构造 \(2^{60}\) 维矩阵；这项结论的证明是独立重复和二元 Fano 不等式。

浮点断言使用脚本给定绝对容差，熵忽略大小 \(10^{-14}\) 以下的正本征值。其他线性代数库可能改变末位。正增益和变号的有限混合算例采用浮点矩阵；它可作为设计严格区间认证或寻找机制的输入。R52 重复码、首末相消定理、两位免费综合征及二元块解析公式均有独立的推导。计算不对高块长最佳根做优化。

## 在原双块域替换一个根

[probe_root4.py](probe_root4.py) 也接受选项 `--isometry W.npy --p 0.10 --level 4`。W 的四行使用四自旋 singlet 的两个基矢的张量积词典，列是要比较的平坦码的正交基。`--level` 从 0 至 6 对应七种嵌套块维数。输出中的四项 `cuts` 分别为测量两侧的本征与 Fourier 基；基在数值平局时可以改变。真实作用在八个物理位置，保护参考。默认示例以 R52 已证小噪声最优根校准；其他随机输入只用来比较候选。存档 [默认输出](root4_primary.json) 和 [随机二秩点](root4_candidate.json)。
