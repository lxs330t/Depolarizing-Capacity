# 主控补充：全阶支持方向的合法改进与自洽最优性条件

本节研究实际通道的全部输入支持方向。它给出可计算的一步增益和所有精确最优输入的必要条件，**没有给出 $\mathcal G_n$ 的有效次线性上界**。结论适用于任意物理等距嵌入，因而也适用于完整 singlet 和其两块乘积域。引用的 BKM、变分与流形工具属于已有数学；以下常数和接口为本轮自含重建，不主张文献优先权。

## R1. 符号与真实互补通道的正谱模型

令 $V:\mathbb C^d\to(\mathbb C^2)^{\otimes L}$ 为等距映射，$b=2^L$，
\[
K=\mathcal N_p^{\otimes L}\operatorname{Ad}_V,\qquad
\beta=(2p/3)^L,\quad 0<p<1/4.
\]
局部问题取 $L=n,d=d_n$；联合问题取 $L=2n,d=d_n^2$，没有改用整个 $A_{2n}$。

用全部 Pauli 错误的真实 Kraus 算子 $F_\mu=\sqrt{w_\mu}U_\mu V$，其中
\[
w_\mu=(1-p)^{L-|\mu|}(p/3)^{|\mu|}.
\]
定义互补通道
\[
K^c(X)_{\mu\nu}=\operatorname{Tr}(F_\mu X F_\nu^\dagger)
\]
和矩阵
\[
M_{\mu,(a,b_0)}=(F_\mu)_{b_0a},\qquad
H=M^\dagger M,\qquad 1\le b_0\le b.
\]
此约定直接给出
\[
K^c(X)=M(X\otimes I_b)M^\dagger.                         \tag{R1}
\]
$H$ 是未归一化 Choi 矩阵经过因子置换与全转置后的矩阵。因单 qubit 退极化 Choi 矩阵的四个特征值为 $2(1-p),2p/3,2p/3,2p/3$，张量积及等距压缩保序，故
\[
H\ge\beta I_{db},\qquad \operatorname{Tr}_B H=I_d,\quad \operatorname{Tr}H=d,\qquad
\|H\|_\infty\le d.                                      \tag{R2}
\]
等价的完全正序为 $K-\beta\operatorname{Tr}(\cdot)I_b\ge_{\rm CP}0$。特别地
\[
K(\tau)\ge\beta I_b                                      \tag{R3}
\]
对每个输入态成立。这里 $\beta$ 没有遗漏 Choi 的归一化因子。

设 $\tau=W sW^\dagger$，其中 $W:\mathbb C^r\to\mathbb C^d$ 等距，$s>0$、$\operatorname{Tr}s=1$。由 (R1)，$E=K^c(\tau)$ 的非零谱等于下述 $rb$ 维密度矩阵的谱：
\[
F=(\sqrt s\,W^\dagger\otimes I_b)\,H\,
             (W\sqrt s\otimes I_b).
\]
因此
\[
F\ge\beta(s\otimes I_b),\qquad
\operatorname{rank}E=rb,\qquad
\lambda_{\min}^+(E)\ge\beta\lambda_{\min}^+(\tau).         \tag{R4}
\]
证明使用 $CC^\dagger$ 和 $C^\dagger C$ 非零谱相等，其中
$C=M(W\sqrt s\otimes I_b)$；(R2) 使 $C$ 在其 $rb$ 维定义域上单射。环境使用完整真实互补输出；$F$ 是计算其正谱的矩阵，不是实际协议中的环境压缩操作。

## R2. 无损谱清理之后，支持旋转的二阶导数有显式界

熵分支已证明：任意输入可经有限次删除过小特征分量或以纯态替换，得到合法输入 $\tau^\sharp$，使
\[
t_K(\tau^\sharp)\ge t_K(\tau),\quad
t_K(\tau^\sharp)\ge0,\quad
\lambda_{\min}^+(\tau^\sharp)>\beta^2.                    \tag{R5}
\]
其完整证明见熵分支。这里不重复假设任意原始输入都有谱下界。若原输入是 $\varepsilon$ 近最优，清理后的输入仍是 $\varepsilon$ 近最优。

现在固定满足 $\lambda_{\min}(s)\ge\beta^2$ 的 $\tau=W sW^\dagger$。取任意 Hermitian $Z$，记 $h=\|Z\|_\infty$，定义
\[
U_\theta=e^{i\theta Z},\quad
\tau_\theta=U_\theta\tau U_\theta^\dagger,\quad
B_\theta=K(\tau_\theta).
\]
由对易子范数不等式与 CPTP 的 Hermitian 迹范数收缩，
\[
\|B_\theta'\|_1\le2h,\qquad \|B_\theta''\|_1\le4h^2.       \tag{R6}
\]
环境支持随 $\theta$ 改变，不能直接在一个错误的固定满秩环境空间上套用 $\log E$ 的二阶微分。正确做法是使用 (R4) 的正谱矩阵
\[
F_\theta=(\sqrt s\,W^\dagger U_\theta^\dagger\otimes I_b)
 H(U_\theta W\sqrt s\otimes I_b).
\]
所有 $\theta$ 都有 $\operatorname{Tr}F_\theta=1$ 和 $F_\theta\ge\beta^3 I_{rb}$。
利用迹保持条件可以避免额外的维数因子。设
$A_\theta=(U_\theta W\sqrt s\otimes I_b)$、
$Y_\theta=H^{1/2}A_\theta$，于是 $F_\theta=Y_\theta^\dagger Y_\theta$。由
$\operatorname{Tr}_B H=I_d$，
\[
\|Y_\theta\|_2^2=1,\quad
\|Y_\theta'\|_2^2
=\operatorname{Tr}H(Z\tau_\theta Z\otimes I_b)
=\operatorname{Tr}\tau_\theta Z^2\le h^2,\quad
\|Y_\theta''\|_2^2=\operatorname{Tr}\tau_\theta Z^4\le h^4.
\]
因此用 Schatten 范数的乘积不等式，
\[
\|F_\theta'\|_1
\le2\|Y_\theta'\|_2\|Y_\theta\|_2\le2h,\qquad
\|F_\theta''\|_1
\le2\|Y_\theta''\|_2\|Y_\theta\|_2+2\|Y_\theta'\|_2^2
\le4h^2.                                                \tag{R7}
\]

对任何二次可微的正定密度矩阵路径 $X_\theta\ge\alpha I$，
\[
S''(X_\theta)=
-\operatorname{Tr}X_\theta''\log_2X_\theta
-\frac1{\ln2}\operatorname{Tr}
 X_\theta'\,\mathrm D\ln(X_\theta)[X_\theta'].
\]
其中
\[
\mathrm D\ln(X)[Y]=\int_0^\infty(X+uI)^{-1}Y(X+uI)^{-1}\,du,
\]
且
\[
0\le\operatorname{Tr}Y\,\mathrm D\ln(X)[Y]
 \le \alpha^{-1}\|Y\|_2^2.
\]
最后不等式由 $\|(X+uI)^{-1}\|_\infty\le(\alpha+u)^{-1}$ 积分得到。故
\[
|S''(X_\theta)|\le
\|X_\theta''\|_1\log_2(1/\alpha)
+\frac{\|X_\theta'\|_2^2}{\alpha\ln2}.                    \tag{R8}
\]
输入熵 $S(\tau_\theta)$ 恒定；环境熵是 $S(F_\theta)$。令
\[
\ell=\log_2(1/\beta),\qquad
\mathsf L_{L,p,d}=
8\left[4\ell+\frac{\beta^{-1}+\beta^{-3}}{\ln2}\right].
\]
由 (R3)、(R6)--(R8)，对全部实数 $\theta$，
\[
\left|\frac{d^2}{d\theta^2}t_K(\tau_\theta)\right|
\le\mathsf L_{L,p,d}\|Z\|_\infty^2.                      \tag{R9}
\]
该常数随 $L$ 指数增长；它是有限块支持旋转的有效光滑常数，不是渐近容量余项。对紧区间 $p\in I$，以 $p_-=\inf I$ 替换 $p$ 即给统一常数。

## R3. 一步可计算的支持方向增益

在 $E=K^c(\tau)$ 的支持上取对数，并以零延拓至其核，记为 $\log_E E$。定义实际全阶算子
\[
H_\tau=-2K^*(\log_2B)+2(K^c)^*(\log_E E),\qquad B=K(\tau).
\]
$H_\tau$ 与 (R2) 的 Choi 矩阵 $H$ 不同；下标用于区分。

$\tau_\theta$ 的秩恒定，由 (R4) 环境秩也恒定。恒秩密度矩阵路径的熵导数是
$-\operatorname{Tr}X'\log_X X$：核上的对角导数为零，支持外的非对角导数不贡献此迹。因而
\[
\left.\frac d{d\theta}t_K(\tau_\theta)\right|_{\theta=0}
=\operatorname{Tr}\big(i[Z,\tau]H_\tau\big)
=\operatorname{Tr}\big(Z\,i[\tau,H_\tau]\big).
\]
令
\[
\Gamma(\tau)=\|i[\tau,H_\tau]\|_1.
\]
若 $\Gamma>0$，取 $Z=\operatorname{sign}(i[\tau,H_\tau])$；零特征空间取零。于是 $\|Z\|_\infty=1$，上述导数恰为 $\Gamma$。若 $\Gamma=0$，取 $Z=0$。用 (R9) 的 Taylor 下界，取
\[
\theta_*=\Gamma/\mathsf L_{L,p,d},\qquad
\mathfrak U(\tau)=e^{i\theta_*Z}\tau e^{-i\theta_*Z},
\]
得到完全合法、无优化器 oracle 的有限变化：
\[
\boxed{
t_K(\mathfrak U(\tau))-t_K(\tau)
\ge\frac{\Gamma(\tau)^2}{2\mathsf L_{L,p,d}}.
}                                                        \tag{R10}
\]
与谱清理组合，也给从任意原始输入出发的改进映射。若清理后的 $\tau$ 是 $\varepsilon$ 近最优，则
\[
\boxed{\Gamma(\tau)\le
\sqrt{2\mathsf L_{L,p,d}\varepsilon}.}                    \tag{R11}
\]
这是关于全部支持方向的量化必要条件。它比“某次算法看起来不再改变”精确，但没有逆命题；审查分支给出实际正得分而线性次优的支持内固定点。

### 有效数值版本避免不可判定的精确符号选择

上面的 $\operatorname{sign}$ 是有限维精确数学定义；不把精确实数的零特征值判定当成可计算黑箱。若需要对任意可计算矩阵统一实现，令 $J_\tau=i[\tau,H_\tau]$，取任意正有理数 $\kappa$，定义
\[
Z_\kappa=J_\tau(J_\tau^2+\kappa^2I)^{-1/2},\qquad
g_\kappa=\operatorname{Tr}(Z_\kappa J_\tau)\ge0.
\]
这些矩阵函数连续且可计算，$\|Z_\kappa\|_\infty\le1$。逐特征值使用
$0\le |x|-x^2/\sqrt{x^2+\kappa^2}\le\kappa$，得
\[
\Gamma-d\kappa\le g_\kappa\le\Gamma.
\]
选择 $\theta=g_\kappa/\mathsf L$，同一 Taylor 证明给合法增益
$g_\kappa^2/(2\mathsf L)$。故近最优状态满足
$\Gamma\le d\kappa+\sqrt{2\mathsf L\varepsilon}$。

谱清理的精确数学规则也不宣称可统一判定 $t(\tau)=0$ 或 $\lambda=\beta^2$。熵分支给出带缓冲的可计算版本：对任意 $0<\zeta\le1/2$，得分损失至多 $\zeta$，非零输入谱大于 $\beta^2/4$、非零环境谱大于 $\beta^3/4$。该版本只需把曲率常数替换为
\[
\mathsf L^{\rm eff}_{L,p}
=8\left[4\ell+2+\frac{\beta^{-1}+4\beta^{-3}}{\ln2}\right],
\]
并将近最优误差改为 $\varepsilon+\zeta$。因此本节的有限增益接口可以有效实现，同时明确支付每个判定缓冲误差。

## R4. 精确最优输入的自洽支持条件

令 $\tau$ 为精确全局最大点，$P=\operatorname{supp}\tau$。纯态给 $t=0$，故最大值非负。熵分支给 $\lambda_{\min}^+(\tau)\ge2^{t(\tau)}\beta^2$，所以以下支持内对数有显式控制。

任意支持内无迹 Hermitian 变化的导数为
\[
\operatorname{Tr}X\big(\log_2\tau+P H_\tau P\big).
\]
它必须为零，于是括号等于一个标量乘 $P$；与 $\tau$ 取迹识别标量为 $t(\tau)$。同时，由 (R10)，$\Gamma(\tau)=0$。因此
\[
\boxed{
\log_2\tau+P H_\tau P=t(\tau)P,\qquad
[\tau,H_\tau]=0.
}                                                        \tag{R12}
\]
第二式结合 $\tau|_P>0$，蕴含 $P^\perp H_\tau P=0$。所以 $P$ 是 $H_\tau$ 的不变子空间，且
\[
\tau=
\frac{P\,2^{-H_\tau}P}{\operatorname{Tr}(P\,2^{-H_\tau})},
\qquad
t(\tau)=-\log_2\operatorname{Tr}(P\,2^{-H_\tau}).           \tag{R13}
\]
注意 $H_\tau$ 本身依赖未知 $\tau$，这不是一个已经求解的 Gibbs 模型。尤其 (R12) 没有说 $P$ 必须是某个已知 Hamiltonian 的最低能级空间，也没有比较不同秩、不同支持上的全局最优值。支持扩张的熵障碍正是这些条件没有自动解决的部分。

### 真实全部误差对进入哪个最优性算子

由 Kraus 表达式，可把上述算子直接写为
\[
\begin{aligned}
H_\tau={}&-2\sum_\mu w_\mu
 V^\dagger U_\mu^\dagger(\log_2B)U_\mu V\\
&+2\sum_{\mu,\nu}\sqrt{w_\mu w_\nu}
 (\log_EE)_{\nu\mu}\,
 V^\dagger U_\nu^\dagger U_\mu V.
\end{aligned}
\tag{R14}
\]
例如第二项由
$(K^c)^*(Y)=\sum_{\mu,\nu}Y_{\nu\mu}F_\nu^\dagger F_\mu$
逐项推出。式 (R14) 保留全部误差阶、物理权重、简并、重数与依赖输入的非交换环境对数。
因此下一步要约束的是这些**依赖输入的对数加权压缩**如何选择 $P$ 并决定 (R13) 的值，而不只是原始无权误差代数的跨度，或某个二阶矩。
本轮尚未用 singlet 特性证明足以限制这项非线性全阶算子的跨块比较。

## R5. 与主命题的精确距离

本轮给出了两个不同的合法增益：支持面内的相对熵镜像增益、(R10) 的支持旋转增益；谱清理还排除了可被显式删除的小特征分量。三者均由实际输入和通道直接计算，保留完整 $R,E$。

然而，为得到最终 tight bound，仍需在经过这些改进后、接近最优的联合输入上证明一个**外部局部比较**：
\[
t_{K^{\otimes2}}(\tau)
-t_K(\sigma_1)-t_K(\sigma_2)
\le C_n V(\tau)+r_n(p),
\]
其中 $\sigma_i$ 必须实际构造，$r_n$ 要满足真实 fusion 路径的有效累计尾。我们尚未证明这一式。真实最优点的所有上述增益均为零；在这些点上，该式要求的恰是新的结构性补偿，不能用一阶或二阶平稳性取代。

故本节推进的是**输入正规形、全部支持方向的可检验必要条件及数值搜索接口**，没有缩小最终容量括区，没有覆盖所有尚未支付的潜在近最优平坦码。所有平坦码的非零特征值 $1/D\ge2^{-L}>\beta^2$，所以谱清理不会消去这批核心困难对象。

## R6. 可比照的一手工具与范围

- Berta--Sutter--Walter, *Quantum Brascamp--Lieb Dualities*, https://arxiv.org/html/1909.02383v3 ，Theorem II.1、Fact II.2、Section II.3：熵的对偶、矩阵指数与一般量子张量化范围。其定理的非负系数结构不能直接代入本题带符号目标。
- He--Saunderson--Fawzi, *A Bregman Proximal Perspective on Classical and Quantum Blahut--Arimoto Algorithms*, https://arxiv.org/abs/2306.04492 ：相对光滑及镜像方法的优化背景，不能自动给非凹目标全局收敛。
- Zhu--Mao--Fang--Wang, *Geometric Optimization for Quantum Communication*, https://arxiv.org/html/2509.15106v2 ，Section 4.2：用流形变化搜索编码状态的相关工作；其有限块优化和扩展上界不证明本题有效正则化尾。
- Salek--Hayashi, https://arxiv.org/html/2610.18785v1 ，Sections 2.2--2.7、4.1--4.3：相对熵更新、支持和非凸全局保证的边界。本节 (R9)--(R13) 另给完整推导。

