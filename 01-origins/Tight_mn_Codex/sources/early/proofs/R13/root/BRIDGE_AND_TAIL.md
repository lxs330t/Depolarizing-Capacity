# 主控整合：哪些步骤已经闭合，哪些仍等价于核心难题

## I1. 继承目标与本轮成功判据

仍研究单向 Alice 到 Bob 的 noisy-EPR rate。噪声参数为总非单位 Pauli 概率，不使用 $p=1/5$ 作为证明判据。
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad p\in I\Subset(0,1/4).
\]
$A_n=M_{n,0}$、$d_n=\mathrm{Cat}_{n/2}$、$K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}$，联合输入是 $A_n\otimes A_n$。

保留之前经过审查、但本轮未逐项重新证明的操作归约：
\[
R(p)=\sup m/n=D_\to(\rho_p)=Q(\mathcal N_p)
=\lim_{n\to\infty}a_n(p)/n,
\]
\[
a_n=\max_\tau t_{K_{n,p}}(\tau),\qquad
\widetilde a_n^{(2)}=\max_{\tau\in\mathcal D(A_n\otimes A_n)}
t_{K_{n,p}^{\otimes2}}(\tau),\qquad
\mathcal G_n=\widetilde a_n^{(2)}-2a_n.
\]
本轮没有重新声称核验原始 9.30 文章和全部历史压缩包中的所有底层证明。继承档案完整保留在随附源码包中。

$\mathcal G_n/n\to0$ 已由继承极限与
$0\le\mathcal G_n\le a_{2n}-2a_n$ 定性推出。因此本轮只把以下内容算作正面闭合：所有潜在最优输入的**有效**补偿，或同一容量的完备有效上括区。本轮没有达到这一成功判据。谱正规形、合法比较类和严格路线排除分别计入，不能混称新的 tight converse。

## I2. 新的精确支持正规形

本轮 B 和主控共同证明，真实联合通道长度 $L=2n$ 时，令
$\beta=(2p/3)^{2n}$。每个精确最大点 $\tau_*$ 具有
\[
\lambda_{\min}^+(\tau_*)>\beta^2,\qquad
\lambda_{\min}^+(E_*)>\beta^3.
\]
并满足主控 (R12)：
\[
P^\perp H_{\tau_*}P=0,\qquad
\log_2\tau_*+P H_{\tau_*}P=t_{12}(\tau_*)P,
\]
\[
H_\tau=-2(K^{\otimes2})^*\log_2B
+2((K^c)^{\otimes2})^*(\log_EE).
\]
它将全部实际误差对的输入相关对数权重写清，并给出了非循环的必要条件。

因此，一个更窄而仍足够的待证目标可定义为以下**平稳类补偿命题**。令 $\mathfrak S_{n,p}$ 是满足上述谱地板、支持不变性及自洽式的全部输入。若能从每个 $\tau\in\mathfrak S_{n,p}$ 明确构造两个局部输入，使
\[
t_{12}(\tau)\le t_K(\sigma_1)+t_K(\sigma_2)+r_n(p),       \tag{I1}
\]
且 $r_n$ 有所需累计尾，则 $\mathcal G_n\le r_n$。这是因为 $\mathfrak S_{n,p}$ 包含实际最大点，不需要先分类全部平坦码。

(I1) **尚未证明**。D 的正率、线性次优族也在此类中，且可由显式外部局部基线支付；这说明必须保留外部比较，不可把平稳类等同于最优类。正规形对所有物理嵌入成立，尚未提供 singlet 特性所需的跨块补偿。

## I3. 共同有限改进接口闭合到哪一步

A 给出支持内镜像改进，主控给出支持旋转改进，B 给出支持缩减改进。它们可以顺序组合为合法的有限输入变化；每一项使用实际通道，无全局优化器调用。

若对相关输入已有
\[
t_{12}(\mathfrak T\tau)-t_{12}(\tau)\ge V(\tau)\ge0
\]
以及真正新的比较不等式
\[
t_{12}(\tau)-u(\tau)\le C_nV(\tau)+r_n,\qquad
u=t(\sigma_1)+t(\sigma_2)\le2a_n,
\]
那么对 $\varepsilon_n$ 近最优输入确有
\[
\mathcal G_n\le r_n+(C_n+1)\varepsilon_n.                 \tag{I2}
\]
第二条仍开放。D 已证明：若只要求存在 $u,\mathfrak T,V$，这一说法与原 $\mathcal G_n\le r_n$ 等价。新内容只能来自明确构造和结构估计，不能来自对未证优化量的重新命名。

谱缓冲和数值选择可以加入显式 $\zeta_n$。只要 $C_n$ 是明确可计算的有限常数，可以取足够小的 $\varepsilon_n,\zeta_n$，把所有这类技术误差之和控制为
\[
e_n\le(n+1)^{-2}.
\]
这只是说明技术精度可支付，绝不说明物理余项 $r_n$ 已小。

## I4. 这些技术误差确实可以接入真实 fusion 尾

继承的移位 fusion 在 $N\ge4096$、$L>2N$ 时给子长度 $m(L)$，满足
\[
L/2\le m(L)\le3L/4,
\quad
a_L\le2a_{m(L)}+27\sqrt{L\log_2(L+1)}+\mathcal G_{m(L)}.
\]
沿 $L_{i+1}=m(L_i)$ 下降，终点 $L_q\in[N,2N]$。若
$\mathcal G_n\le r_n+e_n$ 且 $e_n\le(n+1)^{-2}$，则
\[
\sum_{i<q}\frac{e_{m(L_i)}}{L_i}
\le\sum_{i<q}\frac4{L_i^3}
\le\frac4{N^3}\sum_{j\ge1}(3/4)^{3j}
=\frac{108}{37N^3}<\frac3{N^3}.                          \tag{I3}
\]
因为倒推 $L_i\ge(4/3)^{q-i}L_q\ge(4/3)^{q-i}N$。此界不逐尺度改变 $p$。

所以若将来真正证明
\[
\sup_{p\in I}\sup_{\text{fusion paths}}
\sum_{i<q}\frac{r_{m(L_i)}(p)}{L_i}
\le E_r(N)\to0
\quad\hbox{有效},                                      \tag{I4}
\]
便有
\[
R_N(p)\le R(p)\le R_N(p)+E_{\rm fus}(N)+E_r(N)+3/N^3,   \tag{I5}
\]
\[
R_N=\max_{\substack{N\le r\le2N\\r\ {\rm even}}}a_r/r.
\]
为使历史常数可直接复核，令 $x=2N$，
\[
E_{\rm fus}(N)=37\sqrt{\frac{\log_2(x+1)}x}
\left[
1+\frac2{\ln(4/3)}
 \left(1+\frac1{\ln(x+1)}\right)
\right].
\]
这是继承的终端归一化与 fusion 求和界。技术误差 (I3) 已闭合，真实 $E_r$ 仍未构造；(I5) 目前是条件性括区，不能报告为新容量区间。

## I5. 外部重优化的新正面比较及未覆盖部分

C 已显示：对编码表示
\[
\tau=(U_1\otimes U_2)
(\omega_{C_1C_2}\otimes\sigma_{D_1}\otimes\sigma_{D_2})
(U_1\otimes U_2)^\dagger,
\]
可把每个核心边缘的谱纯态分量与同一个数据态编码，形成显式有限局部候选列表。择其较好者得到合法外部输入，且
\[
t_{12}(\tau)-u
\le2(\Lambda-c_1-c_2)+J_0.                              \tag{I6}
\]
$\Lambda=I(R_1B_1:R_2B_2)-I(B_1:B_2)$，
$c_i=I(J_i:R_i|B_i)\ge0$ 是实际局部选择增益；
$J_0=-2S(R_0|R_1R_2B_1B_2)-S(\omega)$ 保留混态核心的完整参考。

纯核心时 $J_0=0$，若其 Schmidt 秩为 $\chi$，
\[
t_{12}(\tau)-u\le4\log_2\chi.
\]
纯纠缠旁观因子与数据的物理通道若分离，$\Lambda=c_i=0$，故无须支付其纠缠熵。一般混态核心可取整个原输入，但那时 $J_0=t_{12}(\tau)$，恒等式变成同义反复。真正缺口是：为尚未支付的平稳／近最优输入找到受控表示，或直接控制 (I6) 的有符号参考相关项。

这比强行要求所有输入近似 CQ 更合适。C 的旁观纠缠构造已严格证明：仅由 $o(n)$ 的 rate deficit，不能推出到可分或 CQ 集的距离趋零。绝对 $\varepsilon_n\to0$ 近最优情形没有被该反例否定。

## I6. 真正推进近最优研究的负面结论

B 第二遍证明：
\[
\widehat D_f((\operatorname{id}_R\otimes K^c)\rho
\Vert(\operatorname{id}_R\otimes K^c)\sigma)
=\widehat D_f(\rho\Vert\sigma).
\]
这里是 maximal $f$-divergence，非 Umegaki 量。对固定真实边缘的 BS 相关散度，
\[
\widehat I_{\rm marg}(R:E)
=\log_2\sum_{\lambda_i(\tau)>0}\lambda_i(\tau)^{-1},
\qquad
\widehat I_{\rm marg}-I(R:E)\ge2t(\tau).
\]
因此在任意已认证正率区间上，每个绝对近最优输入都留下线性差；不是一个可由近最优性去掉的坏例子。任何主张该 BS 量能以 $o(n)$ 误差替换目标泄漏的路线已被否定。它没有排除真正估计 Umegaki/BKM、保留广延非交换缺陷的路线，也没有排除优化比较态的其他 Rényi 构造。

## I7. 下一次集中研究的具体交付标准

四路仍应围绕同一未证比较，而不是各自再增加低阶例子：

| 分支 | 具体对象 | 必须交付 |
|---|---|---|
| 支持与重编码 | (R12)--(R14) 的实际自洽平稳支持；有限乘积终点变化 | 对尚未支付类别的有限代价上界或严格反例，不能只有初始梯度 |
| 全阶熵核 | B 的实际 BKM／RLD 差及非交换对数核 | 与同一个外部局部得分连接的有符号比较；不能把广延缺陷丢掉 |
| 外部局部比较 | (I6) 的候选列表、$\Lambda,c_i,J_0$ | 全覆盖的付费正规形，或对剩余参考相关项的有效上界 |
| 独立审查 | 最大点覆盖、实际域、参考与累计尾 | 精确量词、常数和资源审查；近最优结论须直接针对该类 |

主控用 (I4) 检查每一个余项。若结果仅是更准确的 Choi 表示、更多平稳条件或一个已被外部基线支付的例子，就不能记作最终 converse 的正面收紧。有效容量括区仍需 (I4)；解析 tight 公式还需匹配可达构造。

