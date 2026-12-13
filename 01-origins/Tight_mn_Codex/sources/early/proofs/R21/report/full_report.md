# 本轮结论与完整证明入口

**最终状态：固定正噪声的实际 $G_n$ 有效尾界仍未闭合，最终 tight $\sup m/n$ 仍开放。** 本轮确实完成了新的全块长定理、实际 singlet 构造、外部重优化误差传递及独立证书；这些结果没有被合并成一个尚未证明的 converse。本文明确区分新证明、沿用归约、已有文献的应用、有限数值诊断与反例的适用范围。

## O21.1 问题、符号及本轮的确切目标

使用总非恒等 Pauli 概率的约定：

\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad \eta_p=1-4p/3.
\tag{O21.1}
\]

主问题在任意预先指定的紧区间 $I\Subset(0,1/4)$ 上讨论；额外结果的较小噪声区间会单独标明。没有使用 $p=1/5$ 或任何单点数值作为普适证明的判据。操作约定沿用此前的单向 Alice 到 Bob LOCC、渐近消失误差。

偶数块长 $n$ 的输入为**完整物理 singlet 空间** $A_n=M_{n,0}$，维数

\[
d_n=\frac1{n/2+1}\binom n{n/2}.
\]

实际嵌入后信道为 $K=K_{n,p}$；$R$ 总表示该输入的完整纯化参考，$E$ 保留实际全部噪声环境。定义

\[
\begin{aligned}
t_K(\rho)&=S(\rho)-2I(R:E)
=2I(R:B)-3S(\rho)\\
&=2S(K\rho)-2S(K^c\rho)-S(\rho),\\
a_n&=\max_{\rho\text{ on }A_n}t_K(\rho),\\
b_n&=\max_{\tau\text{ on }A_n\otimes A_n}t_{K\otimes K}(\tau),\\
G_n&=b_n-2a_n\ge0,\qquad f_n=a_{2n}-b_n\ge0.
\end{aligned}
\tag{O21.2}
\]

这里 $A_n\otimes A_n$ 是 $A_{2n}$ 的合法子空间，两者不能直接等同。沿用此前已建立的操作归约与精确尾恒等式：

\[
R_\to(p)=Q(\mathcal N_p)=\lim_{n\to\infty}a_n/n,
\quad
R_\to-a_n/n=T_G(n,p)+T_f(n,p),
\tag{O21.3}
\]

\[
T_G(n,p)=\sum_{j\ge0}\frac{G_{2^jn}(p)}{2^{j+1}n},\qquad
T_f(n,p)=\sum_{j\ge0}\frac{f_{2^jn}(p)}{2^{j+1}n}.
\tag{O21.4}
\]

此前 $T_f=O(\sqrt{\log n/n})$ 已有显式上界，$T_G\to0$ 已知定性成立。本轮目标是补上后者的**有效收敛速度**，而非再次证明定性收敛。此前的常数成本长度 reduction、Gaussian 近似误差和 stopped-deletion 账本均作为继承接口；本轮未将其重新计作成果，也未声称重做了历史全部证明。

## O21.2 可累计预算与外部重优化之间，新增了一条真正的误差传递引理

对同一棵合法输入 instrument 树，同时输运测试态 $\rho$ 与比较态 $\beta$。内部历史 $h$ 的路径权重为 $P_h$；$c_h$ 是两条预测分布的经典 KL，$\lambda_h$ 是该 flagged instrument 的量子 DPI 损失。有限树有精确等式

\[
\boxed{
D(\rho\Vert\beta)=\sum_{h\,\mathrm{internal}}P_h(c_h+\lambda_h)
+\sum_{h\,\mathrm{leaf}}P_hD(\rho_h\Vert\beta_h).
}
\tag{O21.5}
\]

若 $\rho\preceq q^{-1}\beta$，整个树的预算至多 $\log_2(1/q)$，没有深度因子。首次超阈值历史构成反链，还给出

\[
\Pr\!\left\{\sup_hD_{\max}(\rho_h\Vert\beta_h)>
\log_2(1/q)+u\right\}\le2^{-u}.
\tag{O21.6}
\]

重要的新接口是**外部得分缺口**的传递。设 $P_h,R_h$ 分别为两根态的终端路径分布，$d_h(x)=a_h-t_h(x)\ge0$，则

\[
\boxed{
\mathbb E_Pd_h(\rho_h)
\le q^{-1}\mathbb E_Rd_h(\beta_h)+q^{-1}h_2(q)
\le q^{-1}\mathbb E_Rd_h(\beta_h)+\log_2(1/q)+\log_2e.
}
\tag{O21.7}
\]

证明关键是保留条件支配概率 $q_h=qP_h/R_h$，先用二元混合的 Holevo 得分修正，再按比较态自己的路径测度求和、用熵凹性。它不要求每条历史近最优。若所有终端比较态是对应真实优化问题的精确最优态，支撑面驻定还将整个平均缺口直接控制在根态 $D(\rho\Vert\beta)$ 内。

这确实补上了“比较态误差如何传递到外部重优化”的数学步骤，但尚未证明**存在一棵具备所需终端误差的实际比较树**。完整证明与必要的 $q^{-1}$ 障碍见 A21.1-A21.5。仅有根态近最优性、低比较态互信息或对数支配成本，都不能删除这个放大因子。

## O21.3 一棵树只剩终端缺口，但真实噪声的带符号比较仍须证明

分别从长度 $N$ 的一个精确局部优化态和一个精确联合优化态出发，运行各自实际删除树至长度 $n$，无需在每一层重新选择优化态。终端缺口记为 $D^L_{n|N},D^J_{n|N}$，实际信息 credits 为 $\mathcal F^{L,J}_{k|N}$。有

\[
\boxed{
G_N-G_n=
\sum_{k=n+2,\,\mathrm{step}\,2}^{N}
[2\mathcal F^L_{k|N}-\mathcal F^J_{k|N}]
+2D^L_{n|N}-D^J_{n|N}.
}
\tag{O21.8}
\]

共同标量背景精确消去，内部独立重优化误差被一个终端缺口替代。这是改善后的账本，不是上界。A 分支明确保留了两个优化器的不同历史；也没有假设 $K_{k-2,p}\mathcal M_h$ 是 $K_{k,p}$ 的后处理。因此 (O21.5) 不能被重复用于各个中间噪声读出并伪装成累计闭合。

## O21.4 合法物理 shuffle 将尾问题化为带显式边界的相对熵产生

定义实际物理置换半群

\[
\mathcal P_{n,t}=\exp\!\left[t\left(\binom n2^{-1}
\sum_{i<j}\operatorname{Ad}_{S_{ij}}-\mathrm{id}\right)\right].
\]

它保留完整 singlet，且与实际加权 Pauli 噪声及其全环境协变。Gao-Rouze 的 complete MLSI，经独立核验的生成元归一化，给出相对 canonical center 的衰减 $e^{-t/(n-1)}$，可保留任意量子记忆。

从精确局部、联合优化态分别出发，定义 shuffle 后的真实得分损失 $L_L(n,p,t)$、$L_J(n,p,t)$。本轮证明

\[
\boxed{
|G_n-[L_J(n,p,t)-2L_L(n,p,t)]|
\le8\log_2d_n\,e^{-t/(n-1)}.
}
\tag{O21.9}
\]

取 $t_n=(n-1)\ln n$、$\mathscr A_n=L_J(t_n)-2L_L(t_n)$，则整个尾有

\[
\boxed{
\left|T_G(n,p)-\sum_{j\ge0}
\frac{\mathscr A_{2^jn}(p)}{2^{j+1}n}\right|\le8/n.
}
\tag{O21.10}
\]

其中每个损失都具有实际积分表达：

\[
L(t)=\int_0^t[\mathcal E_A+2\mathcal E_E-2\mathcal E_B](s)\,ds.
\tag{O21.11}
\]

这里 $\mathcal E_X\ge0$ 是同一实际置换过程在系统 $X$ 上的相对熵产生。积分中的组合没有自动的正负号。

这条新表示有可计算的 $8/n$ 边界，但中间的相对损失和仍未知。对 $p\in[1/8,1/4)$、偶数 $n\ge1024$，本轮进一步证明**每个精确优化态**都满足

\[
L_J(t_n)\ge n/4,\qquad L_L(t_n)\ge n/8.
\tag{O21.12}
\]

所以分别对两个正损失做 dyadic 累计，各自都会发散；先取相对差后则绝对可和。这是实际信道、实际精确优化器上的障碍，说明最终 converse 必须保留局部与联合之间的抵消。C21 给出完整证明及 full-reference 说明。

## O21.5 有限块的严格饱和性检验：任意混态可获得常数 parity 增益

给任意合法混态 $\alpha$，选与它交换的非平凡二值谱算子 $Z$，记 $z=\operatorname{Tr}\alpha Z\in(-1,1)$。偶数次重复上的合法态为

\[
\widehat\tau_k=
\frac{\alpha^{\otimes k}+(\alpha Z)^{\otimes k}}{1+z^k}.
\tag{O21.13}
\]

它在跨模块划分上可分；全局经典 parity 约束已足够产生这里的效应。令 $\sigma=K\alpha$、$A=K(\alpha Z)$、$c=(4p/3)^m$。实际噪声的全 replacement 分支给出

\[
z^2\le q_B:=\operatorname{Tr}A\sigma^{-1}A
\le1-c(1-z^2)<1,
\quad
\chi_B^2=\frac{q_B^k-z^{2k}}{(1+z^k)^2}.
\tag{O21.14}
\]

一般 $\alpha$ 的移动边缘项指数消失，故

\[
\liminf_{k\to\infty,\ k\text{ even}}
[t(\widehat\tau_k)-kt(\alpha)]\ge1.
\tag{O21.15}
\]

若 $\alpha$ 是 $a_m$ 的精确混态优化器，它的支撑面一阶驻定使移动边缘项**精确**消去，得到

\[
\begin{aligned}
t(\widehat\tau_k)-ka_m
&\ge1-\log_2(1+z^k)\\
&\quad-2\log_2\!\left(1+
\frac{q_B^k-z^{2k}}{(1+z^k)^2}\right).
\end{aligned}
\tag{O21.16}
\]

B21.8 给出显式偶数 $k_*$，使右侧严格大于 $1/2$；有已认证的 $a_m\ge L>0$ 时，还给出只依赖 $m,p,L,d_m$ 的重复次数上界。

因此正的最终速率不会等于某个有限块的正 $a_m/m$。这并不证明 $G_m>0$，因为重复模块子空间与完整 singlet 在中间长度仍有 fusion 差别；也没有给出剩余尾的上界。定性不饱和还可由已有 coherent-information 可达性推出，本文的额外内容是同一得分优化内部的明确合法构造、常数增益及驻定消项。不能将这一结论表述成一个新容量公式。

## O21.6 真环境的端点几何与 Umegaki 熵必须区别处理

本轮证明：任何满 Choi 秩有限信道的补信道，都可写为

\[
\Phi^c(X)=T^\dagger(I_B\otimes X)T,
\quad T\text{ 可逆},\quad\operatorname{Tr}_BTT^\dagger=I_A.
\tag{O21.17}
\]

可逆合同与迹恒等式分别给出（均可保留任意参考）

\[
\boxed{
\begin{aligned}
D_{\max}(\Phi^c\rho\Vert\Phi^c\sigma)
&=D_{\max}(\rho\Vert\sigma),\\
\operatorname{Tr}\Phi^c(\delta)[\Phi^c(\sigma)]^{-1}\Phi^c(\delta)
&=\operatorname{Tr}\delta\sigma^{-1}\delta.
\end{aligned}}
\tag{O21.18}
\]

实际 $K_{n,p}$ 由全 replacement 分支保证满 Choi 秩，故这些等式直接适用。恢复 SDP 还给出补环境中有标记完美恢复的成功概率

\[
q_*=max_{W_B\succeq0}
\{\operatorname{Tr}W_B:W_B\otimes I_A\preceq J_\Phi\}.
\tag{O21.19}
\]

这是正态 replacer 权重 $\alpha_+$，与允许 quasi-state 的其他 Doeblin 系数有区别。实际下界 $q_*\ge(4p/3)^n$ 为指数小；有标记概率恢复不等于确定性恢复。

最大型 BS 散度精确保留，而 Umegaki 散度的损失恰好等于 BS-Umegaki 缺口的增加。这说明端点度量可被极稀有分支支撑，最终得分却依赖分支权重的熵平均。R21.1-R21.6 完整推导这些等式；没有把度量等号误用为 Umegaki 等号恢复定理。

另一个实际构造甚至表明：得分距离最优仅 $O(\log N)$ 的输入，Bob 的加权收缩系数仍可趋近 $1$。因此仅有归一化近最优性，仍不足以产生统一的严格度量间隙。

## O21.7 正响应核增加了凸序结构，但不能独立取代实际联合可实现性

对一个物理 qubit $Q$、固定量子条件 $C$ 和参考 $V$，沿用

\[
F(\lambda)=I(V:Q\mid C)=
\lambda^2\int_{-3}^1\frac{d\nu(x)}{1-\lambda x}.
\]

本轮证明实际 $d\nu=\phi(x)\,dx$，密度连续，且存在零均值概率测度 $\zeta\preceq_{\rm cx}\xi$，使

\[
\begin{aligned}
\phi(x)&=\frac1{\ln2}\int(y-x)_+\,d(\xi-\zeta)(y),\\
\operatorname{Lip}(\phi)&\le1/\ln2,\qquad
\|\phi''\|_{\rm TV}\le2/\ln2.
\end{aligned}
\tag{O21.20}
\]

它比单独的正测度、矩或 Loewner 条件更强，质量界是两概率测度的方差差。D21.1 自含证明这一凸序表示，没有把经典 martingale coupling 自动当作物理量子 instrument。

对抗审查同时给出一个边界实例：**不同的 flagged-erasure 信道**，作用在同一完整 $A_4$ 上，所有单点响应可取实际 Bell 退极化响应的正比例，故满足上述全部标量形状和密度条件；其局部最优得分可以恰为零，两个模块的合法联合得分却严格为正。它证明这些标量条件与 singlet erasure 结构不自动导出加性。它没有反驳实际 Pauli 的有效尾界，也没有证明任何有效尾界都不可能。

D21.3 的另一个延迟标量模型只针对更弱的明确约束族，**不满足本轮新增曲率变差界**，也没有实际多 qubit 实现。本文保留这一失败信息，不将它当作加强后约束体系的反例。

## O21.8 文献提供了一个可计算的小噪声备用界

基于已有近似降解理论，本轮将保守常数与适用区间显式化。对 $0<p\le1/64$，置

\[
s=p+\frac83p^2,\quad e_p=12p^2,\quad
C_0(e)=2e+(1+e/2)h_2\!\left(\frac e{2+e}\right).
\]

直接证明 $\|\mathcal N_p^c-\mathcal N_s^c\mathcal N_p\|_\diamond\le e_p$。Sutter-Scholz-Winter-Renner 的 conditional-entropy 上界，加上实际 Pauli 协变性给出

\[
\boxed{
Q(\mathcal N_p)\le U_*(p):=
\min\{1,1-H_4(s)+C_0(12p^2)\}.
}
\tag{O21.21}
\]

因此任意已认证的合法有限 singlet 得分下界 $A_n^{\rm low}\le a_n$ 都给出

\[
\boxed{T_G(n,p)\le U_*(p)-A_n^{\rm low}/n.}
\tag{O21.22}
\]

无需认证该输入为全局最优。仅使用 canonical 输入，即可得到

\[
T_G(n,p)\le H_4(p)+C_0(12p^2)+2\log_2(n+1)/n.
\tag{O21.23}
\]

这是实际的联合 $n\to\infty,p\to0$ 控制；固定正 $p$ 时余差不保证消失。更精细的 $O(p^2\log(1/p))+\varepsilon_n$ 需要一个单独认证的**有效有限长度 singlet hashing benchmark**，现有定性 hashing 可达性并未提供它。该结果是已有容量理论的显式应用，没有主张改进已发表的最优容量界。

## O21.9 数值、精确证书与独立审查

主控独立计算了实际 $16$ 自旋 parity singlet 输入，完整参考维数 $4$。使用 $81$ 个精确 spin flag、保留全部重数，最大 reduced $RB$ 块维数 $324$；不存在 CV 截断或 Gaussian 近似。以下为浮点诊断，不是全局 $a_4,a_{16},G_4$ 的证书。

| $p$ | 指定四自旋模块 $t(\alpha)$ | 指定十六自旋态 $t(\tau)$ | 相对 $4t(\alpha)$ 的变化 |
|--|--:|--:|--:|
| $1/24$ | $0.603837857$ | $1.759672791$ | $-0.655678637$ |
| $1/16$ | $0.380254045$ | $1.444164555$ | $-0.076851626$ |
| $1/12$ | $0.149048739$ | $1.013935980$ | $0.417741022$ |
| $1/8$ | $-0.319455916$ | $-0.092340277$ | $1.185483385$ |

单模块参考解耦残差低于 $8\cdot10^{-17}$；实际 Gram、$\chi^2$ 与得分恒等式均与独立解析推导吻合。正的“相对指定乘积变化”不能替代对最优乘积基准的比较；负得分输入也不是正容量证书。

另外完成了三类独立核验：实际 $K_4$ 补环境与额外参考 qubit 的序散度/RLD/有标记恢复；不同 erasure 信道全部 $256$ 个双模块 flag 的完整参考 Schmidt 计算；原分支的精确有理/代数证书与矩阵诊断。四个分支之间交叉审查支持面导数、奇异环境支持、实际权重、生成元归一化和边界常数。全部脚本的汇总状态单独保存；有限核验通过不表示开放 converse 已被证明。

## O21.10 对最终 tight bound，已经接上什么、仍缺什么

本轮最有用的逻辑推进是：

1. 整个相容约化树的支配与相对熵预算，可以只支付一次。
2. 新误差传递引理明确了比较态自己的终端 regret 需要多小，才能控制外部局部重新优化。
3. 合法物理 shuffle 把未解尾改写为同一真实过程的相对熵产生积分，边界误差可求和。
4. 实际精确优化器的广延 shuffle 损失，以及完整环境的端点几何，证明某些独立估计会消灭必要的抵消。
5. parity 构造规定了有限块饱和性的边界，为候选 converse 提供了合法检验实例。

当前最具体的充分桥梁是：对 $N=2n$ 的实际优化根态与删除树，构造一个相容比较根态，满足

\[
\rho_N\preceq q_n^{-1}\beta_N,\qquad
q_n^{-1}\mathbb E_R[a_n-t_n(\beta_{n,H})]
+\log_2(1/q_n)\le s_n,
\tag{O21.24}
\]

其中 $s_n/n$ 有显式 dyadic 可求和速度；随后必须连同 (O21.8) 中的真实带符号 credits 比较一起，证明

\[
\boxed{G_{2n}-G_n\le r_n,\qquad
\sum_{j\ge0}\frac{r_{2^jn}}{2^{j+1}n}
\text{ 具有显式消失上界}.}
\tag{O21.25}
\]

两步都还需要新数学约束；(O21.24) 单独成功也不自动证明后一步。另一种等价主攻接口，是直接控制 (O21.10)-(O21.11) 中局部与联合熵产生的相对累计。对实际优化器分别估计正熵产生已被 (O21.12) 排除。

若最终获得例如 $r_n\le Cn^\beta$、$\beta<1$，则严格的 dyadic 求和给出

\[
T_G(n,p)\le G_n/n+
\frac{Cn^{\beta-1}}{2-2^\beta}.
\tag{O21.26}
\]

其中有限基块 $G_n$ 仍须认证上界。接上已控 $T_f$，才得到最终速率的有效逼近；再接上下界一致或显式极限，才完成 tight 数值/解析结论。本轮既没有把新表示误称为上界，也没有把严格的下方改进误称为尾上方闭合。

完整证明依次收录于 A21、B21、C21、D21 与 R21 各章。文献索引逐项说明引入的定理、适用假设和不能转移的部分；源代码与精确/数值证书随报告归档。


\clearpage

# A21: one-root comparison budgets and the cost of external refactorization

All logarithms are base 2. Every physical input below lies in the complete singlet space \(A_n=M_{n,0}\); \(K_{n,p}\) is the actual total-Pauli depolarizing channel after its embedding. Full reference systems are retained in every instrument comparison. The actual gain tail remains OPEN.

The positive result is an exact, depth-independent comparison budget for one compatible instrument tree. A correlated soft lift allows the budget to retain quantum memory at logarithmic initial cost while its local marginal is an almost optimal external comparator. A new actual singlet construction shows why replacing that correlated comparator by the product of its optimizing marginals can nevertheless cost linearly. The construction is not a joint-nearoptimal-state counterexample.

## A21.1. One compatible instrument tree pays its comparison budget once

Let \(\rho,\beta\) be normalized states with \(D(\rho\Vert\beta)<\infty\). At a node \(h\), let the same quantum instrument \(\{\mathcal M_{z|h}\}_z\) act on both conditional states. Its sum is trace preserving; output dimensions may depend on \(z\). Ancillary quantum memory can be included by replacing the maps with \(\operatorname{id}_Q\otimes\mathcal M_{z|h}\). Define
\[
\begin{aligned}
p(z|h)&=\operatorname{Tr}\mathcal M_{z|h}(\rho_h),&
\rho_{hz}&=\mathcal M_{z|h}(\rho_h)/p(z|h),\\
r(z|h)&=\operatorname{Tr}\mathcal M_{z|h}(\beta_h),&
\beta_{hz}&=\mathcal M_{z|h}(\beta_h)/r(z|h).
\end{aligned}
\tag{A21.1}
\]
Zero-probability \(\rho\) branches contribute zero. Support compatibility guarantees that \(r(z|h)>0\) whenever \(p(z|h)>0\). Let
\[
\begin{aligned}
c_h&=D\bigl(p(\cdot|h)\Vert r(\cdot|h)\bigr)\ge0,\\
\lambda_h&=D(\rho_h\Vert\beta_h)
-c_h-\sum_zp(z|h)D(\rho_{hz}\Vert\beta_{hz})\ge0.
\end{aligned}
\tag{A21.2}
\]
The second inequality is ordinary relative-entropy data processing through the flagged channel
\[
\mathcal M_h(X)=\bigoplus_z\mathcal M_{z|h}(X).
\]
Indeed, the exact direct-sum logarithm identity gives
\[
D(\mathcal M_h\rho_h\Vert\mathcal M_h\beta_h)
=c_h+\sum_zp(z|h)D(\rho_{hz}\Vert\beta_{hz}).
\tag{A21.3}
\]
No quantum conditional-relative-entropy chain rule is assumed.

**Theorem A21.1 (whole-tree budget).** For a finite rooted tree with leaf set \(\mathscr L\), write \(P_h\) and \(R_h\) for the two root-to-node path probabilities. Then
\[
\boxed{
D(\rho\Vert\beta)
=\sum_{h\ {\rm internal}}P_h(c_h+\lambda_h)
+\sum_{\ell\in\mathscr L}P_\ell D(\rho_\ell\Vert\beta_\ell).
}
\tag{A21.4}
\]
Furthermore,
\[
\sum_{h\ {\rm internal}}P_hc_h
=D\bigl((P_\ell)_\ell\Vert(R_\ell)_\ell\bigr).
\tag{A21.5}
\]

**Proof.** Multiply (A21.2) by \(P_h\). Since \(P_{hz}=P_hp(z|h)\),
\[
P_hD(\rho_h\Vert\beta_h)
=P_h(c_h+\lambda_h)+\sum_zP_{hz}D(\rho_{hz}\Vert\beta_{hz}).
\]
Sum over all internal nodes. Every nonroot internal divergence occurs once on each side and cancels, leaving precisely (A21.4). For the classical part,
\[
\log\frac{P_\ell}{R_\ell}
=\sum_{(h,hz)\ {\rm on\ path\ }\ell}
\log\frac{p(z|h)}{r(z|h)}.
\]
Averaging over leaves proves (A21.5). All quantities in the right side of (A21.4) are nonnegative. QED.

Thus, if \(\rho\preceq q^{-1}\beta\), all predictive classical divergences and input-instrument DPI losses, over an arbitrarily deep compatible tree, satisfy
\[
\boxed{
\sum_hP_h(c_h+\lambda_h)
+\sum_\ell P_\ell D(\rho_\ell\Vert\beta_\ell)
\le\log(1/q).
}
\tag{A21.6}
\]
The cost has no factor equal to the number of deletion levels.

### Countable stopped histories and a chosen terminal readout

For any countable terminal instrument \(\{\mathcal M_\ell\}\) which is trace preserving on the two states, the flagged output identity and DPI directly imply
\[
\boxed{
D(P\Vert R)+\sum_\ell P_\ell D(\rho_\ell\Vert\beta_\ell)
\le D(\rho\Vert\beta).
}
\tag{A21.7}
\]
This follows by finite coarse graining of the flag, lower semicontinuity, and monotone refinement. The actual stopped pair-deletion procedure has probability one of termination for both states: at every retained singlet length, its coarse success probability is the state-independent
\[
\pi_k=\frac{k+2}{4(k-1)}\ge\frac14.
\]
Finite truncations retain the unresolved branch; it cannot be dropped by postselection. Formula (A21.7), and the inequality for nonnegative cumulative losses along finite truncations, therefore apply. An exact infinite-tree equality is not needed or asserted without checking the limiting remainder.

For arbitrary leaf-dependent channels \(\mathcal L_\ell\), including the actual complete physical \(K_{k(\ell),p}\) or its full complement, one also has
\[
D(P\Vert R)+\sum_\ell P_\ell
D(\mathcal L_\ell\rho_\ell\Vert\mathcal L_\ell\beta_\ell)
\le D(\rho\Vert\beta).
\tag{A21.8}
\]
The channel may act with the identity on an untouched full reference.

**Important scope.** This bounds one compatible input tree and any chosen terminal readout. It does not allow summing the actual \(K_{k,p}\) divergence losses at every intermediate cut. In general
\[
K_{k-2,p}\circ\mathcal M_h
\]
is not known to be a postprocessing of \(K_{k,p}\). The previous polar-isometry/noise-covariance obstruction therefore remains. Also, the transported center \(\beta_h\) is not automatically a local optimizer on its new length.

### Uniform control of every rare history, without a depth factor

There is a stronger domination statement than the averaged relative-entropy budget. Suppose
\(\rho\preceq2^L\beta\). Complete positivity of the root-to-prefix map gives
\[
P_h\rho_h\preceq2^LR_h\beta_h,
\qquad
D_{\max}(\rho_h\Vert\beta_h)
\le L+\log(R_h/P_h).
\tag{A21.8a}
\]
Define the largest conditional domination cost encountered along a trajectory,
\[
Z=\sup_{h\ {\rm visited}}D_{\max}(\rho_h\Vert\beta_h).
\]
For every \(t>0\),
\[
\boxed{
\Pr_\rho\{Z>L+t\}\le2^{-t},
\qquad
\mathbb E_\rho Z\le L+\log_2e.
}
\tag{A21.8b}
\]
The bounds are independent of the number of tree levels.

**Proof.** Consider the first prefixes at which
\(D_{\max}(\rho_h\Vert\beta_h)>L+t\). They form a prefix-free antichain \(\mathscr A_t\). By (A21.8a), every such node satisfies \(P_h<2^{-t}R_h\). The probability of hitting this antichain is therefore
\[
\sum_{h\in\mathscr A_t}P_h
\le2^{-t}\sum_{h\in\mathscr A_t}R_h
\le2^{-t}.
\]
This argument works directly for a countable antichain, or by monotone limits of finite truncations; it does not assume a commutative quantum likelihood-ratio operator. Integrating the tail,
\[
\mathbb E(Z-L)_+
=\int_0^\infty\Pr\{Z>L+t\}\,dt
\le\int_0^\infty2^{-t}\,dt=\frac1{\ln2}.
\]
QED.

For any \(\gamma\in(0,1)\) this also gives the fractional exponential-moment bound
\[
\mathbb E_\rho\,2^{\gamma(Z-L)_+}
\le\frac1{1-\gamma}.
\tag{A21.8c}
\]
Indeed, integrate the tail against
\(\gamma\ln2\,2^{\gamma t}\).
Thus a whole-trajectory logarithmic support bound can replace a union bound over independently treated rare histories. This controls domination, not score optimality or repeated noisy-channel defects.

If \(\rho\) and \(\beta\) have exactly the same marginal on the subsystem acted on by every instrument, then \(P_h=R_h\) at every prefix. In that special case (A21.8a) gives the deterministic \(Z\le L\). Arbitrary untouched quantum memory may still differ.

## A21.2. A correlated soft lift retains full quantum memory

Let \(\rho_{QA}\) be arbitrary, with marginal \(\rho_A\), and let \(\alpha_A\) be an exact local optimizer for \(t_K\). Define
\[
\widehat\beta_{QA}
=(1-q)\rho_Q\otimes\alpha_A+q\rho_{QA},
\qquad 0<q<1.
\tag{A21.9}
\]
Its marginals are \(\widehat\beta_Q=\rho_Q\) and
\(\widehat\beta_A=(1-q)\alpha_A+q\rho_A\).

**Theorem A21.2 (low-correlation dominating lift).**
\[
\boxed{
\begin{aligned}
D_{\max}(\rho_{QA}\Vert\widehat\beta_{QA})&\le\log(1/q),\\
\delta_K(\widehat\beta_A)&\le q\delta_K(\rho_A)+3h_2(q),\\
I(Q:A)_{\widehat\beta}&\le qI(Q:A)_\rho\le2q\log\dim A.
\end{aligned}}
\tag{A21.10}
\]

**Proof.** The first inequality follows from positivity of the first summand in (A21.9) and operator monotonicity of logarithm. The second is the previously proved binary Holevo mixing identity applied to the marginal. For the third, joint convexity of relative entropy and the common \(Q\) marginal give
\[
\begin{aligned}
I(Q:A)_{\widehat\beta}
&=D\bigl(\widehat\beta_{QA}\Vert
\rho_Q\otimes[(1-q)\alpha+q\rho_A]\bigr)\\
&\le(1-q)D(\rho_Q\otimes\alpha\Vert\rho_Q\otimes\alpha)
+qD(\rho_{QA}\Vert\rho_Q\otimes\rho_A)\\
&=qI(Q:A)_\rho.
\end{aligned}
\]
Finally \(I(Q:A)\le2S(A)\le2\log\dim A\). QED.

For \(A=A_N\), \(q=(N+1)^{-3}\), this gives logarithmic domination of the complete quantum-memory state, an \(O(N^{-2})\) local marginal deficit, and \(I(Q:A)_{\widehat\beta}=O(N^{-2})\). Unlike a product center \(\rho_Q\otimes\widehat\beta_A\), it does not charge an extensive initial \(I(Q:A)_\rho\) to (A21.6).

This is a lawful analytical comparison state, not an allowed free creation of correlation in the operational protocol. Its small correlation does not justify replacing it by a product under relative entropy tested on \(\rho\). The next theorem proves the obstruction in the actual singlet setting.

## A21.3. Exact optimizing marginals do not make product refactorization cheap

Let \(\alpha_n=\sum_i\lambda_i|i\rangle\langle i|\) be any exact local optimizer at physical noise \(p\). Copy this same eigenbasis into the second, identically embedded copy of \(A_n\), and choose the Schmidt purification
\[
|\psi_{\alpha}\rangle
=\sum_i\sqrt{\lambda_i}|i\rangle_{A_1}|i\rangle_{A_2},
\qquad
\tau=|\psi_{\alpha}\rangle\langle\psi_{\alpha}|.
\tag{A21.11}
\]
Both physical marginals are exactly \(\alpha_n\); no conjugate-state covariance or noise covariance is needed. Both factors are embedded in their actual complete singlet spaces. Put
\[
\beta=(1-q)\alpha_n\otimes\alpha_n+q\tau,
\qquad q=(n+1)^{-3}.
\tag{A21.12}
\]
Thus \(\tau_1=\tau_2=\alpha_n\) on the two actual copies.

**Theorem A21.3.** The comparator has EXACT locally optimizing marginals and
\[
\boxed{
\begin{aligned}
\beta_1=\beta_2&=\alpha_n,\\
I(A_1:A_2)_\beta&\le2qS(\alpha_n)\le2qn,\\
D_{\max}(\tau\Vert\beta)&\le3\log(n+1),\\
|t_{K\otimes K}(\beta)-2a_n|&\le6qn.
\end{aligned}}
\tag{A21.13}
\]
Nevertheless its product-refactorization cross term is bounded below by
\[
\boxed{
\operatorname{Tr}\tau
\left[\log\beta-\log(\alpha_n\otimes\alpha_n)\right]
\ge2S(\alpha_n)-3\log(n+1).
}
\tag{A21.14}
\]

**Proof.** Both mixture components have the same marginals \(\alpha_n\). Therefore
\[
\begin{aligned}
I(A_1:A_2)_\beta
&=D(\beta\Vert\alpha_n\otimes\alpha_n)\\
&\le qD(\tau\Vert\alpha_n\otimes\alpha_n)
=2qS(\alpha_n),
\end{aligned}
\]
by convexity in the first relative-entropy argument. Domination gives the third line in (A21.13). At the actual product channel,
\[
t_{12}(\beta)-2a_n
=I(A_1:A_2)_\beta-2I(B_1:B_2)_\beta+2I(E_1:E_2)_\beta.
\]
Both output mutual informations are between zero and the input mutual information, by local data processing, so this signed quantity lies between \(-I(A_1:A_2)_\beta\) and \(3I(A_1:A_2)_\beta\). This proves the fourth line. All \(E_i\) are whole true complements.

On the containing positive support,
\[
\begin{aligned}
&\operatorname{Tr}\tau
[\log\beta-\log(\alpha_n\otimes\alpha_n)]\\
&\qquad=D(\tau\Vert\alpha_n\otimes\alpha_n)-D(\tau\Vert\beta)\\
&\qquad=2S(\alpha_n)-D(\tau\Vert\beta)
\ge2S(\alpha_n)-\log(1/q).
\end{aligned}
\]
No triangle inequality for relative entropy has been used. QED.

### Explicit linear actual-noise range

For every fixed \(0<p\le1/1024\) and \(n=4m\), the inherited elementary four-spin construction gives
\[
a_n(p)\ge\frac{57n}{256}.
\tag{A21.15}
\]
For completeness: the uniform state \(\omega_4=I_{A_4}/2\) has \(S(\omega_4)=1\); random-unitary noise implies \(S(B)\ge1\), and dephasing the full actual Pauli environment implies
\[
S(E)\le4[h_2(p)+p\log3].
\]
Hence \(t(\omega_4)\ge1-8[h_2(p)+p\log3]>57/64\) for the stated range, because
\[
h_2(p)+p\log3\le
\frac{\log_2(3072)+\log_2e}{1024}<\frac{14}{1024}.
\]
Tensor \(m\) such physical singlet inputs to obtain (A21.15).

Since \(t_K(\alpha_n)\le S(\alpha_n)\), (A21.14) is at least
\[
\frac{57n}{128}-3\log(n+1).
\]
For \(n\ge256\), \(\log(n+1)/n\) is decreasing and \(\log257<9\). Thus
\[
3\log(n+1)\le\frac{27n}{256},
\]
and therefore
\[
\boxed{
\operatorname{Tr}\tau
[\log\beta-\log(\alpha_n\otimes\alpha_n)]
\ge\frac{87n}{256}\ge\frac n4
}
\tag{A21.16}
\]
for all \(n\ge256\), \(4\mid n\), and every fixed \(0<p\le1/1024\).

At the same time \(I(A_1:A_2)_\beta\le2n/(n+1)^3\) and
\(|t_{12}(\beta)-2a_n|\le6n/(n+1)^3\). This is an all-block actual-domain obstruction, not a numerical optimizer guess.

**Quantifier boundary.** The TEST \(\tau\) is a pure jointly entangled input, whose joint score is zero. Since \(b_n\ge2a_n\), its joint deficit is extensive in this range. The comparator \(\beta\) is within \(O(n^{-2})\) of the PRODUCT benchmark \(2a_n\), but its gap to \(b_n\) can still contain the unknown \(G_n\). Thus the theorem refutes cheap refactorization on arbitrary dominated tests, even with exact optimizing marginals; it does not refute a theorem restricted to actual joint near optimizers.

## A21.4. A whole deletion tree retains one endpoint reoptimization deficit

The existing one-step formula can be applied without reoptimizing independently at every length. Start from one exact optimizer \(\alpha_N\), run the actual compatible stopped-deletion procedure down to length \(n\), and let \(\rho_{k,H}\) be its legal conditional input at length \(k\). Write
\[
\begin{aligned}
C_k^L&=\mathbb E\bigl[t_k(\rho_{k,H})
-\mathbb E(t_{k-2}(\rho_{k-2,H'})\mid H)\bigr],\\
D_{n|N}^L&=a_n-\mathbb E\,t_n(\rho_{n,H})\ge0.
\end{aligned}
\]
Scalar conditional expectation telescoping, not any noise covariance, gives
\[
\boxed{
a_N-a_n=\sum_{\substack{k=n+2\\k\ {\rm even}}}^{N}C_k^L-D_{n|N}^L.
}
\tag{A21.17}
\]
Start separately from one exact joint optimizer on \(A_N\otimes A_N\), with the actual two-block deletion tree. Define \(C_k^J\) and \(D_{n|N}^J\) in the same way. Then
\[
b_N-b_n=\sum_kC_k^J-D_{n|N}^J.
\]
The local and joint averaged actual costs have respectively one and two copies of the state-independent background:
\[
C_k^L=\kappa_{k,p}-\mathcal F^L_{k|N},\qquad
C_k^J=2\kappa_{k,p}-\mathcal F^J_{k|N}.
\]
Their scalar backgrounds therefore cancel in \(C_k^J-2C_k^L\). Thus
\[
\boxed{
G_N-G_n
=\sum_k\bigl[2\mathcal F^L_{k|N}-\mathcal F^J_{k|N}\bigr]
+2D_{n|N}^L-D_{n|N}^J.
}
\tag{A21.18}
\]
The credits here are evaluated on the ONE-root conditional families and need not equal the credits of separately reoptimized inputs at length \(k\).

This avoids paying a separately introduced reoptimization error at every intermediate length. It does not bound the remaining endpoint deficit \(D_{n|N}^L\), which can be extensive under the current hypotheses. The one-root input-relative-entropy budget (A21.6) and transported correlated lift do not automatically control this endpoint SCORE deficit.

Consequently, a sufficient new physical bridge would control
\[
\sum_{k=n+2}^{2n}
[2\mathcal F^L_{k|2n}-\mathcal F^J_{k|2n}]
+2D_{n|2n}^L-D_{n|2n}^J
\]
by a dyadically summable \(r_n\), using the actual kernel and a lawful external local reoptimization comparison. Equations (A21.17)-(A21.18) are exact bookkeeping, not such a bound.

## A21.5. External score deficits transfer in the comparator's own path measure

This lemma addresses external reoptimization directly and avoids requiring nearoptimality on every history. Let one compatible stopped input tree act on rho and beta, with root rho<=q^{-1}beta, 0<q<=1. At each terminal history h let P_h,R_h be the two path probabilities and rho_h,beta_h the normalized states. Let K_h be any declared legal terminal actual channel and a_h its maximum score on that legal domain. Set
\[
d_h(x)=a_h-t_{K_h}(x)\ge0.
\]
The two terminal families may have arbitrarily nonuniform pathwise deficits. Root domination implies
\[
\beta_h\ge q_h\rho_h,\qquad q_h=qP_h/R_h\le1
\]
whenever P_h>0. Write beta_h=q_h rho_h+(1-q_h)eta_h. For any binary mixture, the exact score correction is
\[
t_K(\beta)-q_h t_K(\rho)-(1-q_h)t_K(\eta)
 =2\chi_B-2\chi_E-\chi_A\le\chi_A\le h_2(q_h),
\]
because input-to-output data processing gives chi_B<=chi_A and chi_E>=0. Since t_K(eta)<=a_h, this yields
\[
q_h d_h(\rho_h)\le d_h(\beta_h)+h_2(q_h).
\tag{A21.19}
\]
Multiply by P_h/q_h=R_h/q and sum. Include histories with P_h=0 by setting q_h=0; their nonnegative comparator deficits only enlarge the right side. Both terminal probability measures have total mass one, and sum_h R_h q_h=q. Jensen's inequality for binary entropy therefore proves
\[
\boxed{
 \mathbb E_P d_h(\rho_h)
 \le q^{-1}\mathbb E_R d_h(\beta_h)+q^{-1}h_2(q)
 \le q^{-1}\mathbb E_R d_h(\beta_h)+\log_2(1/q)+\log_2e.
 }
\tag{A21.20}
\]
The final scalar bound follows from -(1-q)ln(1-q)<=q. Finite unresolved branches can be retained; for almost surely stopped countable histories the nonnegative sums and entropy concavity pass by finite coarse graining. The bound is independent of the tree depth and of the number of possible histories. It retains the full reference and applies to the actual terminal channels. No marginal nearoptimality assumption is made.

For comparison, if every terminal beta_h is an EXACT optimizer and rho_h is supported on its support, face stationarity improves the bound to the Umegaki budget itself. Indeed exact entropy expansion gives
\[
d_h(\rho_h)=2D(K_h\rho_h\|K_h\beta_h)
 -D(\rho_h\|\beta_h)-2D(K_h^c\rho_h\|K_h^c\beta_h)
 \le D(\rho_h\|\beta_h),
\tag{A21.21}
\]
where data processing supplies the last inequality. Hence the average terminal deficit is at most D(rho||beta). This statement requires exact optimality only at the terminal cut, not on every intermediate branch. It uses ordinary DPI once for the actual terminal readout, not a false changing-length channel-prefix telescope.

### The precise remaining physical bridge

Equation (A21.20) shows what is still needed for the local terminal term in (A21.18). One must construct a SINGLE compatible comparator beta for the actual root optimizer/deletion tree such that
\[
\rho_N\le q_n^{-1}\beta_N,\qquad
 q_n^{-1}\mathbb E_{R}\bigl[a_n-t_n(\beta_{n,H})\bigr]
 +\log_2(1/q_n)=o(n)
\tag{A21.22}
\]
with an explicit dyadically summable rate. A polynomial q_n is sufficient only if the comparator's own weighted terminal deficit is correspondingly smaller than q_n n. Root nearoptimality and a small whole-tree divergence budget do not establish (A21.22). If this comparator bridge holds, the remaining physical gain estimate is precisely the signed local/joint actual-credit comparison in (A21.18), with the terminal local regret now quantitatively paid. It cannot be replaced by bounds on arbitrary unconditioned marginal leakage.

The factor q^{-1} cannot in general be removed. On the actual low-noise complete singlets with a_n>=57n/256, choose an eigenvector state rho of an exact optimizer alpha_n. Then t(rho)=0 and beta=(1-q)alpha_n+q rho obeys
\[
q a_n-h_2(q)\le a_n-t(\beta)\le q a_n+3h_2(q),\qquad
 \rho\le q^{-1}\beta.
\tag{A21.23}
\]
Thus q=(n+1)^{-3} gives a summably nearoptimal comparator, logarithmic domination cost, but an extensive test deficit. Multiplying the comparator deficit by q^{-1} is of the correct order. As in A21.3, this TEST is far from an optimizer. The example does not disprove (A21.22) for the actual conditional descendants of a globally nearoptimal root. It does disprove a generic attempt to infer that bridge merely from nearoptimality of soft centers, support domination, and exact first/second variation at the original optimizer.

## A21.6. Final status and the precise surviving burden

Positive: a compatible entire input tree can amortize support/comparison divergences once, even while retaining full quantum memory through a correlated soft lift; its local marginal remains almost optimal. Independent recentering at every deletion level is unnecessary for this purpose. A one-root score ledger keeps only a terminal optimization deficit.

Negative: almost product comparators with exact optimizing local marginals may have a linear refactorization cross term on dominated tests. The actual singlet theorem (A21.16) rules out removing that term from an individual-test comparison.

OPEN: establish the weighted compatible-comparator bridge (A21.22) and control the signed actual noise credits on the joint-nearoptimal reachable family. The new regret-transfer lemma pays the external local deficit if that physical bridge is supplied, without assuming nearoptimality of every history. Neither the generic tree budget nor low comparator correlation supplies it automatically.


\clearpage

# B21. Actual weighted Gram contraction, parity surgery, and its scale limitation

All logarithms are base 2. Noise is the actual physical channel
\[
\mathcal N_p=(1-p)\operatorname{id}+
\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad \eta=1-\frac{4p}{3}.
\]
The principal range is \(0<p<1/4\). Every construction below uses the actual embedding of a legal code into the **complete** physical singlet, together with its full purification and its whole true Pauli environment. Tensor products of module singlets are used as legal subspaces of the larger complete singlet, never identified with that complete space.

**Status.** The effective \(G_n\) tail is still open. The new results here are an actual fixed-module amplification inequality, an exact all-noise four-spin weighted Gram calculation, and actual obstructions to uniform local-bath or metric-contraction shortcuts. The stronger **B21.8 in HARD_PARITY.md** proves constructive constant amplification at every exact mixed optimizer, without flatness, using support-face stationarity; B21.65-67 extend constant amplification to arbitrary fixed mixed inputs with an explicit moving-marginal correction. No numerical globally optimizing input or new capacity interval is certified.

## B21.1. Parity surgery on any legal flat module

Fix an even module length \(m\), a rank \(r=2^s\ge2\) projector \(P_0\) in \(A_m=M_{m,0}\), and
\[
\alpha=P_0/r,\qquad K=K_{m,p}|_{P_0}.
\]
Choose a logical identification of \(P_0\) with \(s\) qubits. Let \(\mathcal P_s\) denote the \(r^2\) Hermitian logical Pauli matrices, including the identity, without overall phases. Write \(K^c\) for the whole actual complement of this restricted embedded channel.

For \(k\in4\mathbb N\), impose the \(2s\) commuting logical stabilizers
\[
X_b^{\otimes k},\quad Z_b^{\otimes k},\qquad b=1,\ldots,s.
\]
The resulting projector and its normalized state are
\[
\Pi_k=\frac1{r^2}\sum_{U\in\mathcal P_s}U^{\otimes k},
\qquad
\tau_k=\frac{\Pi_k}{r^{k-2}}
=\frac1{r^k}\sum_{U\in\mathcal P_s}U^{\otimes k}.
\tag{B21.1}
\]
The restriction \(k\in4\mathbb N\) eliminates all \(\pm i\) Pauli multiplication phases. In particular the displayed summands form an abelian group of order \(r^2\), and the stabilizer average is a projector. Every nonidentity summand has trace zero, so
\[
\operatorname{rank}\Pi_k=r^{k-2},\qquad
S(\tau_k)=(k-2)\log r.
\tag{B21.2}
\]
Tracing out all but any one module annihilates every nonidentity summand. Therefore
\[
(\tau_k)_{A_i}=\alpha,
\qquad
\Delta:=\sum_iS((\tau_k)_{A_i})-S(\tau_k)=2\log r.
\tag{B21.3}
\]

### Exact full-reference blindness of a whole module

For every traceless single-module Pauli \(U_i\), one of the displayed stabilizers anticommutes with \(U_i\). Since this stabilizer acts as the identity on the range of \(\Pi_k\),
\[
\Pi_k U_i\Pi_k=0.
\]
Expanding an arbitrary single-module operator in the Pauli basis gives
\[
\Pi_k O_i\Pi_k=\frac{\operatorname{Tr}_{P_0}O_i}{r}\Pi_k.
\tag{B21.4}
\]
Let \(W:\mathbb C^{r^{k-2}}\longrightarrow\operatorname{ran}\Pi_k\) be any code isometry. A canonical full purification is
\[
|\Psi\rangle_{RA^k}=r^{-(k-2)/2}\sum_j|j\rangle_R W|j\rangle.
\]
Equation (B21.4) says that every matrix element
\(\langle j|W^\dag O_iW|l\rangle\) is
\(\delta_{jl}\operatorname{Tr}(O_i)/r\). Consequently
\[
\rho_{RA_i}=\rho_R\otimes\alpha,
\qquad
I(R:A_i)=0.
\tag{B21.5}
\]
Every full purification differs by a reference isometry, so the assertion is independent of the canonical choice. Applying the actual channel to the module gives, for its entire receiver output and its entire actual bath,
\[
\boxed{I(R:B_i)=I(R:E_i)=0,\qquad i=1,\ldots,k.}
\tag{B21.6}
\]
This is whole-module quantum-reference blindness, rather than blindness only to a chosen classical reference measurement.

## B21.2. Exact score and whole-bath leakage identities

Set
\[
\sigma=K(\alpha),\quad \epsilon=K^c(\alpha),\quad
C_B=D(K^{\otimes k}(\tau_k)\Vert\sigma^{\otimes k}),\quad
C_E=D((K^c)^{\otimes k}(\tau_k)\Vert\epsilon^{\otimes k}).
\tag{B21.7}
\]
All single-module marginals are the declared \(\sigma,\epsilon\). Thus
\[
S(B^k)=kS(\sigma)-C_B,\qquad
S(E^k)=kS(\epsilon)-C_E.
\tag{B21.8}
\]
Relative-entropy data processing from \(\tau_k\) and \(\alpha^{\otimes k}\) gives
\[
0\le C_B,C_E\le D(\tau_k\Vert\alpha^{\otimes k})=\Delta.
\tag{B21.9}
\]
For every input \(\rho\), with full purification \(R\), define
\[
\ell_K(\rho)=I(R:E),\qquad
t_K(\rho)=S(\rho)-2\ell_K(\rho).
\]
Purity of \(RBE\) gives the useful equivalent expressions
\[
\ell_K(\rho)=S(\rho)+S(E)-S(B),\qquad
t_K(\rho)=2S(B)-2S(E)-S(\rho).
\tag{B21.10}
\]
Substitute (B21.2), (B21.3), and (B21.8) into (B21.10). This proves the exact identities
\[
\boxed{
t_{K^{\otimes k}}(\tau_k)
=k\,t_K(\alpha)+\Delta+2(C_E-C_B),
}
\tag{B21.11}
\]
\[
\boxed{
\ell_{K^{\otimes k}}(\tau_k)
=k\,\ell_K(\alpha)-\Delta+C_B-C_E.
}
\tag{B21.12}
\]
In particular,
\[
-\Delta\le t(\tau_k)-kt(\alpha)\le3\Delta,
\qquad
k\ell(\alpha)-2\Delta\le\ell(\tau_k)\le k\ell(\alpha).
\tag{B21.13}
\]
Hence suppressing every individual whole-module reference correlation need not suppress the whole-bath leakage. The change in score remains only \(O(\log r)\), so this construction does **not** establish an extensive \(G_n\) or refute a sublinear optimized gain bound.

## B21.3. A self-contained weighted quadratic-metric contraction

For a positive state \(\omega\) and a supported operator \(X\), use
\[
g_\omega(X)=\operatorname{Tr}X^\dag\omega^+X,
\tag{B21.14}
\]
where the inverse is taken on the support. For Hermitian \(X\), this is the endpoint Petz/RLD quadratic form. The terminology is not needed in the proof.

**Lemma B21.1.** For a CPTP map \(\Phi\),
\[
g_{\Phi(\omega)}(\Phi(X))\le g_\omega(X).
\tag{B21.15}
\]
If \(\omega'=(1-c)\Phi(\omega)+c\zeta\), with \(0<c<1\) and \(\zeta\) any state, then
\[
g_{\omega'}((1-c)\Phi(X))\le(1-c)g_\omega(X).
\tag{B21.16}
\]

**Proof.** The supported Schur-complement matrix
\[
\begin{pmatrix}
\omega&X\\ X^\dag&X^\dag\omega^+X
\end{pmatrix}\succeq0
\]
remains positive under \(\operatorname{id}_2\otimes\Phi\). Its Schur complement and trace preservation prove (B21.15). To prove (B21.16), multiply this positive output matrix by \(1-c\) and add
\(c\,\operatorname{diag}(\zeta,0)\). The upper-left block is \(\omega'\), the off-diagonal block is \((1-c)\Phi(X)\), and the lower-right trace is \((1-c)g_\omega(X)\). The Schur complement proves the claim, including singular \(\Phi(\omega)\). QED.

The actual channel has the exact decomposition
\[
K=(1-c)\Psi+c\mathcal R_{2^m},\qquad
c=(1-\eta)^m=(4p/3)^m,
\tag{B21.17}
\]
where \(\mathcal R_d(X)=\operatorname{Tr}(X)I_d/d\) and \(\Psi\) is CPTP. Indeed, expand
\(\mathcal N_p=\eta\operatorname{id}+(1-\eta)\mathcal R_2\) on all \(m\) physical spins and single out the term in which every spin is replaced. All remaining coefficients are nonnegative in the declared noise range. This step uses the actual physical weights and the actual embedding.

For \(U\in\mathcal P_s\setminus\{I\}\), define
\[
A_U=K(U/r),\qquad
H_{UV}=\operatorname{Tr}A_U\sigma^{-1}A_V.
\tag{B21.18}
\]
The output \(\sigma\succeq cI/2^m\) is strictly positive. Since \(U/r\) is traceless and
\[
g_\alpha(U/r)=\operatorname{Tr}(U/r)(rI)(U/r)=1,
\]
Lemma B21.1 gives
\[
H_{UU}\le1-c,\qquad
|H_{UV}|\le\sqrt{H_{UU}H_{VV}}\le1-c.
\tag{B21.19}
\]
The last inequality is ordinary Cauchy-Schwarz in the weighted Hilbert space. We have not replaced the true environment by an error-label distribution.

### From the Gram matrix to an explicit Bob total-correlation bound

Linearity and (B21.1) give the exact operator expansion
\[
K^{\otimes k}(\tau_k)-\sigma^{\otimes k}
=\sum_{U\ne I}A_U^{\otimes k}.
\tag{B21.20}
\]
Therefore the actual output endpoint chi-square divergence is
\[
\begin{aligned}
\chi_B^2
&:=\operatorname{Tr}\bigl[K^{\otimes k}(\tau_k)-\sigma^{\otimes k}\bigr]
(\sigma^{-1})^{\otimes k}
\bigl[K^{\otimes k}(\tau_k)-\sigma^{\otimes k}\bigr]\\
&=\sum_{U,V\ne I}(H_{UV})^k
\le(r^2-1)^2(1-c)^k.
\end{aligned}
\tag{B21.21}
\]
The sum on the second line is real and nonnegative; bounding the absolute value of every summand proves the inequality even if some Gram entries are complex.

For completeness, the entropy comparison used next is valid without commutativity:
\[
D(\rho\Vert\omega)\le\log\operatorname{Tr}\rho^2\omega^{-1}
=\log\bigl(1+g_\omega(\rho-\omega)\bigr).
\tag{B21.22}
\]
To prove it, diagonalize \(\rho=\sum_i r_i|i\rangle\langle i|\) and
\(\omega=\sum_j w_j|j\rangle\langle j|\). The numbers
\(v_{ij}=r_i|\langle i|j\rangle|^2\) sum to one. Scalar Jensen gives
\[
\begin{aligned}
D(\rho\Vert\omega)
&=\sum_{ij}v_{ij}\log(r_i/w_j)\\
&\le\log\sum_{ij}v_{ij}(r_i/w_j)
=\log\operatorname{Tr}\rho^2\omega^{-1}.
\end{aligned}
\]
Terms with \(r_i=0\) are omitted. Expanding \(\rho=\omega+(\rho-\omega)\) and using both traces equal to one proves the last equality in (B21.22).

Combining (B21.21), (B21.22), (B21.11), and \(C_E\ge0\), proves the main positive inequality of this branch:
\[
\boxed{
\begin{aligned}
C_B&\le\varepsilon_k:=
\log\left[1+(r^2-1)^2\bigl(1-(4p/3)^m\bigr)^k\right],\\
t_{K^{\otimes k}}(\tau_k)
&\ge k\,t_K(\alpha)+2\log r-2\varepsilon_k.
\end{aligned}}
\tag{B21.23}
\]
All constants are explicit for every fixed physical module, throughout the declared noise range. On a compact interval, replacing \(p\) by \(p_-\) in the contraction factor makes the bound uniform.

### Exactly what the amplification implies about saturation

For example, choose the explicit multiple of four
\[
k_0=4\left\lceil\max\left\{1,
\frac{\ln[(r^2-1)^2/(\sqrt r-1)]}
{-4\ln[1-(4p/3)^m]}
\right\}\right\rceil.
\tag{B21.24}
\]
Then \(\varepsilon_{k_0}\le\frac12\log r\), and
\[
t(\tau_{k_0})\ge k_0t(\alpha)+\log r.
\tag{B21.25}
\]
The legal input \(\tau_{k_0}\) belongs to \(A_{k_0m}\). The inherited operational variational formula consequently gives
\[
R(p)\ge\frac{t_K(\alpha)}m+\frac{\log r}{k_0m}.
\tag{B21.26}
\]
If \(\alpha\) were an exact flat optimizer for \(a_m\), this would rule out
\(R(p)=a_m/m\). For a flat candidate with deficit
\(\delta_m(\alpha)=a_m-t_K(\alpha)\), the valid comparison is instead
\[
t(\tau_k)-ka_m
\ge2\log r-k\delta_m(\alpha)-2\varepsilon_k.
\tag{B21.27}
\]
An actual optimizer has not been proved flat. An unknown small deficit cannot be omitted. Furthermore the explicit \(k_0\) may grow exponentially with \(m\), so this is a fixed-module saturation test, not an effective upper bound on the optimized dyadic gain tail.

## B21.4. Exact weighted Gram for the complete four-spin module

Let
\[
|0_L\rangle=|s\rangle_{12}|s\rangle_{34},\qquad
|1_L\rangle=
\frac{|t_+\rangle_{12}|t_-\rangle_{34}
+|t_-\rangle_{12}|t_+\rangle_{34}
-|t_0\rangle_{12}|t_0\rangle_{34}}{\sqrt3}.
\tag{B21.28}
\]
These span the **whole** \(A_4\). Set \(\alpha=I_{A_4}/2\), and write
\[
x=\eta,\qquad A=5x^4+2x^2+1,
\qquad A_a=K_{4,p}(\sigma_a/2).
\]
The physical output of \(\alpha\) is scalar on each full spin isotypic space. For \(j=0,1,2\), with physical dimensions \(2,9,5\), those scalar eigenvalues are
\[
s_0=A/16,\qquad
s_1=(1-x^2)(5x^2+3)/48,\qquad
s_2=(1-x^2)^2/16.
\tag{B21.29}
\]
Here the dimensions include every carrier and every multiplicity. The squared Hilbert-Schmidt contributions, with those same full dimensions, are

| logical tangent | \(\operatorname{Tr}(P_{j=0}A_a^2)\) | \(\operatorname{Tr}(P_{j=1}A_a^2)\) | \(\operatorname{Tr}(P_{j=2}A_a^2)\) |
|--|--:|--:|--:|
| \(a=X,Z\) | \(x^4(1+x^2)^2/8\) | \(x^4(1-x^2)^2/8\) | \(0\) |
| \(a=Y\) | \(x^6/2\) | \(0\) | \(0\) |

All cross contributions \(\operatorname{Tr}(P_jA_aA_b)\), \(a\ne b\), vanish. Dividing the table columns by \(s_j\) proves
\[
\boxed{
H=\operatorname{diag}(q_\parallel,q_\perp,q_\parallel),
\quad
q_\parallel=
\frac{2x^4(1+x^2)^2}{5x^4+2x^2+1}
+\frac{6x^4(1-x^2)}{5x^2+3},
\quad
q_\perp=\frac{8x^6}{5x^4+2x^2+1}.
}
\tag{B21.30}
\]

### Reproducible algebraic proof of the table

For transparency, the full finite algebra used to derive the table is recorded here; no fitted interpolation is used as a numerical premise. In computational order \(0000,\ldots,1111\), the only nonzero entries of \(a=|0_L\rangle\) are
\[
a_{0101}=a_{1010}=1/2,\quad
a_{0110}=a_{1001}=-1/2.
\]
Write \(c=\sqrt3|1_L\rangle\). Its nonzero entries are
\[
c_{0011}=c_{1100}=1,\quad
c_{0101}=c_{0110}=c_{1001}=c_{1010}=-1/2.
\]
The exact physical depolarizing update on bit \(b\in\{1,2,4,8\}\), applied successively to the four bits, is
\[
M'_{uv}=
\begin{cases}
\frac{1+x}{2}M_{uv}+\frac{1-x}{2}M_{u\oplus b,v\oplus b},
&u_b=v_b,\\
xM_{uv},&u_b\ne v_b.
\end{cases}
\tag{B21.31}
\]
The four initial matrices are
\((aa^\dag+cc^\dag/3)/2\),
\((ac^\dag+ca^\dag)/(2\sqrt3)\),
\(i(ca^\dag-ac^\dag)/(2\sqrt3)\), and
\((aa^\dag-cc^\dag/3)/2\).

Every such matrix commutes with global \(SU(2)\), and the product physical noise is globally covariant. Restrict to the six computational words of weight two (magnetic weight zero). The total-spin squared matrix there is \(J^2=J_+^\dag J_+\), with
\((J_+)_{u,v}=1\) when a weight-one word \(u\) is contained in the weight-two word \(v\). Its three exact spectral projectors are
\[
Q_0=(J^2-2I)(J^2-6I)/12,\quad
Q_1=-J^2(J^2-6I)/8,\quad
Q_2=J^2(J^2-2I)/24.
\tag{B21.32}
\]
Their ranks are \(2,3,1\). Multiply (B21.31) by these explicit projectors. For \(M_a\) the weight-zero block of the noisy tangent, the full physical trace is
\((2j+1)\operatorname{Tr}(Q_jM_aM_b)\). This gives exactly the displayed table and zero cross terms, while
\(\operatorname{Tr}(Q_j\sigma)/\operatorname{rank}Q_j=s_j\) gives (B21.29). This is a finite polynomial matrix computation of degree at most eight, fully specified by (B21.28)-(B21.32).

`derive_k4_gram.py` reconstructs it symbolically. `verify_kernel.py` independently checks the same physical identities in the exact field \(\mathbb Q(\sqrt3,i)\) at nine distinct rational values of \(x\). Matrix entries in (B21.31) have degree at most four and all trace-table identities have degree at most eight. Nine exact roots therefore certify the all-parameter polynomial identities; this is not a finite-precision extrapolation. No optimization claim is made by either script.

### Strict all-noise contraction and the sharpened parity inequality

Put \(y=x^2\in(0,1)\). Direct algebra gives
\[
1-q_\perp=
\frac{(1-y)(8y^2+3y+1)}{5y^2+2y+1}>0,
\]
\[
1-q_\parallel=
\frac{(1-y)[20y^3(1-y)+4y^3+27y^2+14y+3]}
{(5y+3)(5y^2+2y+1)}>0,
\]
\[
q_\parallel-q_\perp=
\frac{4y^2(1-y)(5y^2+4y+3)}
{(5y+3)(5y^2+2y+1)}\ge0.
\tag{B21.33}
\]
Thus \(0\le q_\perp\le q_\parallel<1\) for the whole declared physical noise range. The diagonal Gram makes (B21.21) exact in the much sharper form
\[
\boxed{
\chi_B^2=2q_\parallel^k+q_\perp^k,
\quad
C_B\le\log(1+2q_\parallel^k+q_\perp^k),
\quad
t(\tau_k)\ge kt(\alpha)+2
-2\log(1+2q_\parallel^k+q_\perp^k).
}
\tag{B21.34}
\]
Unlike ordinary unweighted input enumerators, this coefficient uses the inverse of the **actual noisy physical output**, and it retains the distinct spin-one and spin-zero contributions.

## B21.5. Actual whole-bath leakage can survive every single-module test

For the four-spin module of B21.4, the whole-bath leakage has the explicit lower bound
\[
\ell_{K_{4,p}}(\alpha)\ge p(1-p)h_2(1/3)>0.
\tag{B21.35}
\]
Here is a short independent proof. Measure the purifying logical reference in its logical \(Z\) basis, producing an equiprobable bit \(Z\). The conditional states of physical pair \(12\) are respectively its singlet and its maximally mixed triplet. Consider the actual Pauli bath of that pair, and project onto the one-error sector. For each common Pauli axis the two possible error locations span a two-dimensional sector with matrix
\[
\frac{p(1-p)}3
\begin{pmatrix}1&c_z\\c_z&1\end{pmatrix},
\qquad c_0=-1,\quad c_1=1/3.
\]
Measure its symmetric and antisymmetric vectors and collect all remaining sectors into a third outcome. With \(u=p(1-p)\), the conditional outcome distributions are
\[
P(Y|Z=0)=(0,2u,1-2u),\qquad
P(Y|Z=1)=(4u/3,2u/3,1-2u).
\tag{B21.36}
\]
The one-error flag has the same probability \(2u\) for both inputs. Within that event the conditional binary distributions are \((0,1)\) and \((2/3,1/3)\), so
\[
I(Z:Y)=2u[h_2(1/3)-\tfrac12h_2(1/3)]
=u h_2(1/3).
\]
Reference measurement, bath measurement, and discarding the other bath systems are all lawful data processing. This proves (B21.35) for the full purifier and full true bath.

Use B21.12 with \(r=2\). The actual \(4k\)-spin parity family obeys
\[
\boxed{
I(R:E_i)=0\text{ for every whole four-spin module},\qquad
I(R:E^k)\ge k\,p(1-p)h_2(1/3)-4.
}
\tag{B21.37}
\]
Thus any unconditional inequality bounding whole leakage by a constant times the sum of those individual module mutual informations plus \(o(k)\) is false on actual physical inputs. Correctly conditioned terms such as \(I(R:E_i|E_{<i})\) are not refuted; their sum is exactly the whole leakage.

### Exact physical distance-four certificate

For this family, every physical Pauli of weight at most three has scalar compression to the code. If it touches multiple modules, at least one touched module has only one physical Pauli; the corresponding inner compression is zero because a singlet has no spin-one matrix element within spin zero. If it is wholly in one module, B21.4 makes its inner logical compression scalar after the outer code. These arguments exhaust all weight-at-most-three cases.

The exact distance is four. Direct evaluation in (B21.28) gives
\[
V_4^\dag Z_1Z_2V_4=
\begin{pmatrix}-1&0\\0&1/3\end{pmatrix}
=-\tfrac13I-\tfrac23Z_L.
\tag{B21.38}
\]
Apply this physical weight-two operator in each of two different modules. Single-logical terms vanish by B21.4, so the outer compression is
\[
\tfrac19\Pi_k+\tfrac49\Pi_k Z_{L,1}Z_{L,2}\Pi_k.
\tag{B21.39}
\]
The displayed logical two-body operator commutes with all stabilizers and is nonconstant on the code for \(k\ge4\); its two code eigenvalues are \(\pm1\). Thus the physical weight-four compression has eigenvalues \(5/9,-1/3\). The standard-library verifier independently checks the \(k=4\) case, including rank, all single-module Pauli compressions, and the witness variance \(16/81\).

In particular, the full purifier is independent of the bath of **any physical subset of at most three spins** as well: the adjoint of the channel to that bath subset consists of operators supported on those spins, whose compression is scalar. Whole-bath leakage nevertheless grows linearly as in (B21.37).

## B21.6. The weighted contraction gap cannot be uniform in module length

The strict contraction in B21.23 is physically useful at a fixed module. It cannot be promoted to an input-independent positive contraction gap across all module sizes. This statement also has an explicit actual singlet witness.

Using (B21.28), let
\[
\nu_l=\tfrac12\left(
|0_L\rangle\langle0_L|^{\otimes l}
+|1_L\rangle\langle1_L|^{\otimes l}\right),
\qquad
Z_l=|0_L\rangle\langle0_L|^{\otimes l}
-|1_L\rangle\langle1_L|^{\otimes l}.
\tag{B21.40}
\]
This is a legal rank-two flat input in \(A_{4l}\). Its tangent \(Z_l/2\) has input quadratic metric equal to one. Set
\[
q_l=g_{K_{4l,p}(\nu_l)}(K_{4l,p}(Z_l/2)).
\]
On each four-spin output, measure whether physical pair \(12\) is a singlet. Since
\(P_s=(I-\sum_a\sigma_a\otimes\sigma_a)/4\), and each two-body correlation is attenuated by \(x^2\), the conditional probabilities of that event are
\[
u_0=(1+3x^2)/4,\qquad u_1=(1-x^2)/4.
\tag{B21.41}
\]
The complete measurement produces product Bernoulli distributions \(P_0,P_1\). Quadratic-metric data processing, already proved in B21.15, yields
\[
\begin{aligned}
q_l
&\ge\sum_z\frac{(P_0(z)-P_1(z))^2}{2(P_0(z)+P_1(z))}\\
&=1-2\sum_z\frac{P_0(z)P_1(z)}{P_0(z)+P_1(z)}\\
&\ge1-\sum_z\sqrt{P_0(z)P_1(z)}
=1-z(p)^l,
\end{aligned}
\tag{B21.42}
\]
where
\[
z(p)=\sqrt{u_0u_1}+\sqrt{(1-u_0)(1-u_1)}<1.
\tag{B21.43}
\]
The strict inequality follows from \(u_0\ne u_1\) and equality conditions in Cauchy-Schwarz; in our range \(x>0\). The second inequality uses
\(2ab/(a+b)\le\sqrt{ab}\) for \(a,b\ge0\). This proves
\[
\boxed{q_l\longrightarrow1\text{ at least exponentially fast in }l.}
\tag{B21.44}
\]
It is an actual physical family, and no unweighted norm conversion is used.

### Merely normalized nearoptimality does not restore a uniform gap

This obstruction can coexist with an \(o(N)\) optimization deficit, without assuming flatness of an optimizer. Let \(\alpha_n\) be any exact optimizer for \(a_n\), and put
\[
N=n+4l,\qquad \rho_N=\alpha_n\otimes\nu_l
\quad\text{inside }A_n\otimes A_{4l}\subseteq A_N.
\]
The score is additive on these product inputs. Since \(S(\nu_l)=1\) and \(I(R:E)\le2S(R)=2\),
\[
t(\rho_N)=a_n+t(\nu_l)\ge a_n-3.
\]
Use the inherited, actually proved length reduction
\(0\le a_{j}-a_{j-2}\le32\), exactly \(2l\) times. Then
\[
\boxed{0\le a_N-t(\rho_N)\le64l+3.}
\tag{B21.45}
\]
For the tangent
\(X_N=\alpha_n\otimes Z_l/2\), tensor factorization gives
\[
g_{\rho_N}(X_N)=1,\qquad
g_{K_{N,p}(\rho_N)}(K_{N,p}(X_N))=q_l\ge1-z(p)^l.
\tag{B21.46}
\]
Taking \(l=\lceil c\ln(n+1)\rceil\) produces actual inputs with score deficit \(O(\log N)=o(N)\) while their weighted contraction coefficient approaches one polynomially fast. Thus an assumption of vanishing **normalized** score deficit alone does not imply a uniform contraction coefficient smaller than one.

This does not refute a theorem restricted to exact optimizers, absolute summably small deficits, or a quantitative budget that charges each slow tangent to a suitable weighted score loss. Those are materially stronger hypotheses and remain possible routes to the effective \(G_n\) tail.

## B21.7. Interface to the effective-tail problem

The positive actual structure is now explicit: high-order input parity constraints can cost only \(2\log r\) entropy, become exponentially invisible in Bob's output for a fixed noisy module, and thereby change the score by a computable positive constant. The same high-order correlations can keep the whole bath reference-correlated while every individual module bath is reference-blind.

However, the actual target compares a joint optimizer with **externally reoptimized local inputs** at all scales. B21.23 and B21.34 concern one specified flat module and its lawful parity extension; B21.42-B21.46 show why an input-independent metric gap does not supply that missing comparison. There is no derived bound of the form
\[
\sum_{k=n+2,\,\mathrm{step}\,2}^{2n}
\{2(\mathcal F_{L,k}+D_{L,k})-(\mathcal F_{J,k}+D_{J,k})\}
\le r_n
\]
with effective dyadically summable \(r_n/n\).

The remaining useful question is conditional and deficit-sensitive: can actual high-order modes whose receiver Gram is close to one be charged to their **relative** joint-versus-reoptimized-local score contribution along one compatible deletion/noise history? A uniform contraction over all modes, a sum of unconditional single-module leakage tests, and same-input positive Gram constraints alone cannot provide that answer. The main tail remains open.


\clearpage

# B21.8. Constant hard-parity amplification at every exact mixed optimizer

This strengthens the flat-module construction in PROOFS.md. It does not close the effective gain tail. Logarithms are base 2. The physical noise, full singlet embedding and whole true complement are exactly those of the frozen target.

## Theorem and construction

Let \(K=K_{m,p}\), \(0<p<1/4\), and let \(\alpha\) be an exact optimizer for \(a_m=\max t_K\), with support projector \(P\) of rank at least two. Choose a nontrivial spectral partition \(\Lambda\) of \(\alpha\) on its support and write
\[
Z=2\Lambda-P,\qquad [\alpha,Z]=0,\qquad Z^2=P,
\qquad z=\operatorname{Tr}\alpha Z\in(-1,1).
\tag{B21.47}
\]
Both partition sectors have positive \(\alpha\) weight. For every even \(k\ge2\), define
\[
\Pi_+=\frac{P^{\otimes k}+Z^{\otimes k}}2,
\qquad
\widehat\tau_k=
\frac{\Pi_+\alpha^{\otimes k}}{\operatorname{Tr}\Pi_+\alpha^{\otimes k}}
=\frac{\alpha^{\otimes k}+(\alpha Z)^{\otimes k}}{1+z^k}.
\tag{B21.48}
\]
The commuting projection proves positivity and normalization. This is a legal state in \(A_m^{\otimes k}\subseteq A_{km}\). Let
\[
\sigma=K\alpha,\quad \epsilon=K^c\alpha,\quad
A=K(\alpha Z),\quad
q=\operatorname{Tr}A\sigma^{-1}A,\quad c=(4p/3)^m.
\]
Then
\[
z^2\le q\le1-c(1-z^2)<1
\tag{B21.49}
\]
and the exact-optimizer score gain satisfies
\[
\boxed{
t_{K^{\otimes k}}(\widehat\tau_k)-ka_m
\ge1-\log(1+z^k)
-2\log\left[1+\frac{q^k-z^{2k}}{(1+z^k)^2}\right].
}
\tag{B21.50}
\]
The right side tends to one as even \(k\to\infty\). In particular define
\[
u=\max\{|z|,1-c(1-z^2)\}\in(0,1),\qquad
k_*=2\left\lceil\max\left\{1,\frac{\ln16}{-2\ln u}\right\}\right\rceil.
\tag{B21.51}
\]
Then
\[
\boxed{
t_{K^{\otimes k_*}}(\widehat\tau_{k_*})
\ge k_*a_m+1-3\log(17/16)>k_*a_m+\tfrac12.
}
\tag{B21.52}
\]
This is a constructive constant gain in the same score optimization, with no flatness assumption on the optimizer.

## Proof: the marginal moves and its gradient must be retained

The common single-module marginal is
\[
(\widehat\tau_k)_1=\alpha+\delta_k,
\qquad
\delta_k=\frac{z^{k-1}(\alpha Z-z\alpha)}{1+z^k},
\qquad \operatorname{Tr}\delta_k=0.
\tag{B21.53}
\]
Thus these marginals are generally different from \(\alpha\). Their precise gradient term, not an assumed marginal equality, is what exact stationarity removes.

Let logarithms be taken on the supports of \(\alpha,\sigma,\epsilon\), respectively. Define the compressed score gradient
\[
H_\alpha=P[\log\alpha-2K^*(\log\sigma)+2(K^c)^*(\log\epsilon)]P.
\tag{B21.54}
\]
For any Hermitian trace-zero \(Y=PYP\), both \(\alpha+hY\) and \(\alpha-hY\) are legal positive states when \(h\) is sufficiently small, since \(\alpha\) is strictly positive on \(P\). In fact \(\alpha\pm hY\succeq b_h\alpha\) for a \(b_h>0\). Applying \(K\) or \(K^c\) shows that both perturbed outputs are strictly positive on their **fixed** output supports. Hence their entropy derivatives are finite on these faces, even if the ambient bath state is singular. All supported input variations map inside \(\operatorname{supp}\epsilon\), so extending its logarithm by zero off that support does not change any of these derivatives.

The entropy derivative formula, with trace-zero constant terms removed, gives
\[
\left.\frac{d}{dh}t_K(\alpha+hY)\right|_{h=0}
=\operatorname{Tr}YH_\alpha.
\]
Exact optimality and both signs of \(h\) imply
\[
\operatorname{Tr}YH_\alpha=0\quad\text{for every such }Y,
\qquad H_\alpha=h_\alpha P.
\tag{B21.55}
\]
This uses stationarity only on the optimizer's support face. It does not require full rank in the complete singlet or differentiability in directions creating new support. In particular \(\operatorname{Tr}\delta_kH_\alpha=0\).

Now define
\[
D_B=D(K^{\otimes k}\widehat\tau_k\Vert\sigma^{\otimes k}),\qquad
D_E=D((K^c)^{\otimes k}\widehat\tau_k\Vert\epsilon^{\otimes k}).
\]
They are finite: \(\widehat\tau_k\) is dominated by a finite multiple of \(\alpha^{\otimes k}\), and the same remains true after both channels. Since \(\Pi_+\) commutes with \(\alpha^{\otimes k}\), its input entropy is exactly
\[
kS(\alpha)-S(\widehat\tau_k)
=1-\log(1+z^k)+k\operatorname{Tr}\delta_k\log\alpha.
\tag{B21.56}
\]
The output entropy identities must keep the linear marginal corrections:
\[
\begin{aligned}
S(K^{\otimes k}\widehat\tau_k)
&=kS(\sigma)-D_B-k\operatorname{Tr}K(\delta_k)\log\sigma,\\
S((K^c)^{\otimes k}\widehat\tau_k)
&=kS(\epsilon)-D_E-k\operatorname{Tr}K^c(\delta_k)\log\epsilon.
\end{aligned}
\tag{B21.57}
\]
Substituting into \(t=2S(B)-2S(E)-S(A)\) proves the exact identity
\[
\boxed{
t_{K^{\otimes k}}(\widehat\tau_k)-kt_K(\alpha)
=1-\log(1+z^k)+2D_E-2D_B
+k\operatorname{Tr}\delta_kH_\alpha.
}
\tag{B21.58}
\]
This identity holds for any supported mixed \(\alpha\). At an exact optimizer, (B21.55) cancels its last term exactly.

## Proof: weighted nontraceless contraction in the actual channel

Use the quadratic form \(g_\omega(X)=\operatorname{Tr}X^\dag\omega^+X\). Its CPTP monotonicity was proved by a supported Schur complement in PROOFS.md B21.3. The same proof gives joint convexity:
\[
g_{(1-c)\omega_0+c\omega_1}((1-c)X_0+cX_1)
\le(1-c)g_{\omega_0}(X_0)+cg_{\omega_1}(X_1).
\tag{B21.59}
\]
Indeed add the two positive block matrices
\([\omega_i,X_i;X_i^\dag,X_i^\dag\omega_i^+X_i]\) with those weights, and take the Schur complement and trace.

The actual all-replacement term gives
\(K=(1-c)\Psi+c\mathcal R_{2^m}\). Unlike the traceless flat-Pauli tangent, \(\alpha Z\) has trace \(z\); the replacement term is therefore \(czI/2^m\), which must be retained. Since
\[
g_\alpha(\alpha Z)=\operatorname{Tr}\alpha Z^2=1,
\qquad
g_{I/2^m}(zI/2^m)=z^2,
\]
joint convexity and monotonicity give \(q\le(1-c)+cz^2\). Weighted Cauchy-Schwarz gives \(q\ge(\operatorname{Tr}A)^2=z^2\), proving (B21.49).

Linearity gives the exact Bob output and its endpoint chi-square divergence:
\[
K^{\otimes k}\widehat\tau_k
=\frac{\sigma^{\otimes k}+A^{\otimes k}}{1+z^k},
\qquad
\chi_B^2=
\frac{q^k-z^{2k}}{(1+z^k)^2}.
\tag{B21.60}
\]
For the second equality subtract \(\sigma^{\otimes k}\), expand the weighted squared norm, and use \(\operatorname{Tr}A=z\). Its three numerator contributions are \(q^k,-2z^{2k},z^{2k}\). The noncommuting inequality
\(D(\rho\Vert\omega)\le\log(1+\chi^2(\rho\Vert\omega))\)
was proved from scalar Jensen in PROOFS.md B21.3. Combine it with \(D_E\ge0\) and stationarity in (B21.58), proving (B21.50).

For (B21.51), \(u^{k_*}\le1/16\). Since \(k_*\) is even, both \(z^{k_*}\) and \(q^{k_*}\) lie in \([0,1/16]\); thus \(\chi_B^2\le1/16\). Applying (B21.50) gives (B21.52). The strict final constant has the integer certificate \(17^6<2\cdot16^6\). This completes the proof.

## Consequence and precise limitation

The constructed state is legal in \(A_{k_*m}\), so the inherited variational supremum gives
\[
R(p)>\frac{a_m(p)}m+\frac1{2k_*m}.
\tag{B21.61}
\]
In particular, if \(R(p)>0\), no finite block can have \(a_m(p)/m=R(p)\): equality would give \(a_m>0\), so its optimizer could not be pure (every pure input has score zero), contradicting (B21.61).

This does **not** prove \(G_m>0\). The repeated module domain \(A_m^{\otimes k}\) and the larger complete-singlet domains at intermediate scales still differ. Nor is this an upper bound on any optimized gain tail. The sufficient \(k_*\) depends on the optimizer's spectral partition and can be extremely large. Without exact stationarity, the term \(k\operatorname{Tr}\delta_kH_\alpha\) in (B21.58) must be bounded rather than dropped.

The qualitative global nonsaturation consequence should not be advertised as an entirely new capacity theorem. Given the inherited equality \(R=Q\), ordinary coherent-information coding already yields
\[
Q\ge I_c(K,\alpha)/m
=[t_K(\alpha)+\ell_K(\alpha)]/m.
\]
Positivity of actual noisy leakage for a mixed input can therefore also imply qualitative nonsaturation. The additional content here is the explicit legal parity state, support-face cancellation, actual inverse-output Gram coefficient, and a constant increase of the original score without appealing to a different capacity objective.

## An optimizer-independent repetition length from a certified positive score

If \(d=\dim A_m\ge2\) and a certified number \(0<L<\log d\) satisfies \(a_m\ge L\), the sufficient length can be made independent of the unknown optimizing spectrum. Let \(\delta_0\in(0,1-1/d)\) be the unique solution
\[
h_2(\delta_0)+\delta_0\log(d-1)=L.
\tag{B21.62}
\]
The function on the left is continuous and strictly increasing on that interval. Write the largest eigenvalue of \(\alpha\) as \(1-\delta\). Entropy maximization over its remaining \(d-1\) eigenvalues gives
\[
L\le a_m=t(\alpha)\le S(\alpha)
\le h_2(\delta)+\delta\log(d-1),
\qquad \delta\le1-1/d.
\]
Thus \(\lambda_{\max}(\alpha)\le1-\delta_0\). There is a spectral partition with \(|z|\le\lambda_{\max}(\alpha)\): assign the positive eigenvalues successively to the currently lighter of two bins. At each step the absolute weight discrepancy is at most the largest eigenvalue already assigned, and both bins are nonempty because the rank is at least two.

Consequently, the fully specified quantities
\[
u_0=\max\{1-\delta_0,\ 1-c(2\delta_0-\delta_0^2)\}<1,
\qquad
k_0=2\left\lceil\max\left\{1,\frac{\ln16}{-2\ln u_0}\right\}\right\rceil
\tag{B21.63}
\]
are sufficient for the same gain. In particular
\[
\boxed{a_{k_0m}>k_0a_m+\tfrac12,
\qquad R(p)-a_m/m>1/(2k_0m).}
\tag{B21.64}
\]
Here only \(m,p,d,L\) are needed to bound the repetition count; (B21.62) is a computable scalar inverse. This is a lower bound on the finite-block gap. It remains distinct from the desired effective **upper** tail, and its repetition count may be exponentially large in \(m\).

## Arbitrary mixed inputs: the moving marginal can be bounded instead

The exact-optimizer theorem gives the sharper count above. There is also a broad constructive statement with no stationarity assumption: for **every fixed mixed legal module input** \(\alpha\), the same hard-parity construction has score gain with lower limit at least one bit along even repetitions.

Use (B21.47)-(B21.48) for any mixed \(\alpha\), let \(r=|z|<1\), and define
\[
\gamma_k=\frac{(1+r)r^{k-1}}{1+r^k},\qquad k\ge2\text{ even}.
\]
Since \(\alpha\) commutes with \(Z\), (B21.53) gives the operator domination
\[
-\gamma_k\alpha\preceq\delta_k\preceq\gamma_k\alpha.
\]
Both actual channels preserve this domination. A density operator has nonpositive logarithm on its support, so
\[
\begin{aligned}
|\operatorname{Tr}\delta_kH_\alpha|
&\le\gamma_k[S(\alpha)+2S(\sigma)+2S(\epsilon)]\\
&\le7m\gamma_k\le14m r^{k-1}.
\end{aligned}
\tag{B21.65}
\]
The dimension bounds are \(\dim A_m\le2^m\), \(\dim B=2^m\), and \(\dim E=4^m\) for the whole physical Pauli bath; no environment truncation is used. The entropy bound follows, for example, from \(-\gamma_k\sigma\preceq K\delta_k\preceq\gamma_k\sigma\) tested against the positive operator \(-\log\sigma\), and analogously for the other terms.

The metric estimate (B21.49) never used optimality. Therefore (B21.58) and (B21.60) give the computable bound
\[
\boxed{
\begin{aligned}
t_{K^{\otimes k}}(\widehat\tau_k)-kt_K(\alpha)
\ge{}&1-\log(1+r^k)\\
&-2\log\left[1+\frac{q^k-r^{2k}}{(1+r^k)^2}\right]
-7mk\gamma_k.
\end{aligned}}
\tag{B21.66}
\]
Here \(q\le1-c(1-r^2)<1\). The last three correction terms tend to zero, since \(kr^{k-1}\to0\). Thus
\[
\boxed{
\liminf_{\substack{k\to\infty\\k\ {\rm even}}}
\{t_{K^{\otimes k}}(\widehat\tau_k)-kt_K(\alpha)\}\ge1.
}
\tag{B21.67}
\]
Given \(\alpha,m,p\), checking the displayed scalar lower bound, with the known upper bound on \(q\), gives a terminating explicit search for a repetition count with gain exceeding \(1/2\). At an exact optimizer, B21.55 removes the \(7mk\gamma_k\) correction and yields the sharper closed count B21.51 or B21.63.

The state (B21.48) is diagonal in a product of eigenbases of \(\alpha\). It is therefore separable across the modules: these positive score interactions can arise from a global classical parity constraint on eigenlabels. This statement concerns the original entropy score, not perfect channel transmission or a tight capacity converse. It reinforces the limitation that a search restricted to pairwise or unconditioned module correlations misses the relevant collective effect.


\clearpage

# C21: physical permutation mixing, relative shuffle losses, and an extensive-loss obstruction

All entropies and relative entropies use logarithms to base 2. The logarithm in a mixing time is explicitly written `ln`. The channel parameter is the total nonidentity Pauli probability. The main effective gain tail remains **open**. This branch gives a new controlled physical regularization of that tail and rules out a tempting stronger regularization claim on the actual channels.

## C21.1. Frozen objects and scope

For even `n`, let `A_n=M_(n,0)` be the complete physical singlet, and let
\[
d_n=\dim A_n=\frac1{n/2+1}\binom n{n/2},\qquad \omega_n=I_{A_n}/d_n.
\tag{C21.1}
\]
Let `V_n` be its actual embedding into `n` qubits, and set
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\qquad
 K=K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{C21.2}
\]
The complement `K^c` retains all Pauli error labels, their coherences, and the complete true noise environment. For every legal input `rho`, the score is
\[
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho)
 =S(\rho)-2I(R:E)=2I(R:B)-3S(\rho),
\tag{C21.3}
\]
where `R` is a full purifier of that particular input. Define
\[
a_n=\max_\rho t_K(\rho),\qquad b_n=\max_\tau t_{K\otimes K}(\tau),\qquad G_n=b_n-2a_n\ge0.
\tag{C21.4}
\]
The joint domain is `A_n tensor A_n`, not the whole `A_(2n)`. Exact maximizers exist by compactness and entropy continuity. Fix any exact local maximizer `alpha` and any exact joint maximizer `tau` throughout this file. Their marginals are not assumed locally optimal.

The inherited exact identity and already controlled fusion tail reduce the missing part of the capacity calculation to
\[
T_G(n,p)=\sum_{j\ge0}\frac{G_{2^jn}(p)}{2^{j+1}n}.
\tag{C21.5}
\]
Nothing below bounds this series by an explicit quantity tending to zero. The new comparison isolates an actual relative entropy-production quantity with a rigorously controlled regularization boundary.

## C21.2. A legal physical shuffle with a complete entropy-decay estimate

Let `U_pi` be the physical permutation representation restricted to `A_n`. Let `S_ij=U_(ij)` and
\[
\mathcal T_n=\binom n2^{-1}\sum_{i<j}\operatorname{Ad}_{S_{ij}},\qquad
 \mathcal L_n=\mathcal T_n-\operatorname{id},\qquad
 \mathcal P_{n,t}=e^{t\mathcal L_n}.
\tag{C21.6}
\]
This is an actual random physical permutation, so it preserves the complete singlet input domain. Since the `S_n` representation on `A_n` is the irreducible Specht representation `(n/2,n/2)`, its fixed-point channel is
\[
\Pi_n(X)=\frac{\operatorname{Tr}X}{d_n}I_{A_n}.
\tag{C21.7}
\]

**Imported primary result and its exact normalization.** Gao and Rouze, *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146v3, Proposition 7.3 and Example 7.4, prove a complete modified logarithmic Sobolev lower bound `n/2` for the generator
\[
\mathcal L^{\rm RT}=\frac12\sum_{i\ne j}(\operatorname{Ad}_{S_{ij}}-\operatorname{id})
 =\binom n2\mathcal L_n.
\tag{C21.8}
\]
Their convention is relative-entropy decay `exp(-alpha t)`, with no additional factor of 2. The bound transfers to any representation, hence also to the singlet representation. Complete means the same bound holds with any untouched quantum memory. Consequently, for an arbitrary memory `C`,
\[
\boxed{
 D((\mathcal P_{n,t}\otimes\operatorname{id}_C)\rho\|\omega_n\otimes\rho_C)
 \le q_n(t)D(\rho\|\omega_n\otimes\rho_C),\qquad
 q_n(t)=e^{-t/(n-1)}.
 }
\tag{C21.9}
\]
The complete bound tensorizes. In particular,
\[
\begin{aligned}
 D(\mathcal P_{n,t}\rho\|\omega_n)&\le q_n(t)\log_2d_n,\\
 D((\mathcal P_{n,t}\otimes\mathcal P_{n,t})\tau\|\omega_n\otimes\omega_n)
 &\le2q_n(t)\log_2d_n.
 \end{aligned}
\tag{C21.10}
\]
For completeness, a direct transference verification is available: map an operator to `pi(X)(g)=U_g^dag X U_g` on the group with uniform measure. This is a trace-preserving star homomorphism with memory; group random transpositions intertwine with (C21.6), and the constant group average corresponds to (C21.7). Relative entropy is preserved by the embedding. Thus no special property of the full tensor-power representation is needed for the restriction.

**Actual noise covariance.** At the physical Stinespring level, choose
\[
W_p|\psi\rangle=\sum_{P\in\{I,X,Y,Z\}^{n}}\sqrt{w_P}\,P V_n|\psi\rangle\otimes|P\rangle_E,
 \qquad w_P=(1-p)^{n-|P|}(p/3)^{|P|}.
\tag{C21.11}
\]
A physical site permutation sends `P` to the permuted Pauli string without an extra phase, preserves `w_P`, and is implemented by corresponding unitaries on Bob's sites and on the entire error-label bath. Therefore `K` and `K^c` both intertwine (C21.6) with the same physical shuffle on their outputs. This is permutation covariance of the real channel. It makes no claim about a polar recovery isometry.

## C21.3. Exact relation to the inherited stopped singlet-pair restart

This section identifies the physical shuffle in an existing instrument. It does not claim a new entropy inequality for the discrete stopped map.

Choose an unordered physical pair `C` uniformly. Let
\[
P_C=(I-S_C)/2,\qquad Q_C=(I+S_C)/2,\qquad
 \pi_n=\frac{n+2}{4(n-1)}.
\tag{C21.12}
\]
The full-singlet identity `E_C S_C=(1-2pi_n)I` gives, for every legal matrix `X`, the averaged unnormalized success and failure channels
\[
\begin{aligned}
 \mathcal A_n(X)&=\mathbb E_C P_CXP_C
 =\frac14\{(4\pi_n-1)X+\mathcal T_n(X)\},\\
 \mathcal B_n(X)&=\mathbb E_C Q_CXQ_C
 =\frac14\{(3-4\pi_n)X+\mathcal T_n(X)\}.
 \end{aligned}
\tag{C21.13}
\]
Their traces are `pi_n Tr X` and `(1-pi_n)Tr X`. Retain the original `n` physical slots and, on success, retain/reinsert the projected singlet pair. If all pair-history records are forgotten, stopping at the first success produces
\[
\begin{aligned}
 \mathcal R_n
 &=\sum_{r\ge0}\mathcal A_n\mathcal B_n^r
 =\mathcal A_n(I-\mathcal B_n)^{-1}\\
 &=\big[\mathcal T_n+(4\pi_n-1)\operatorname{id}\big]
 \big[(1+4\pi_n)\operatorname{id}-\mathcal T_n\big]^{-1}.
 \end{aligned}
\tag{C21.14}
\]
The geometric expansion converges because `B_n=(1-pi_n)` times a channel. For `n>=4`, both normalized success and normalized failure channels in (C21.13) are convex combinations of `id` and `T_n`.

On the inherited `(n-2,2)` conjugation mode with `T_n` eigenvalue `lambda=1-4/n`, (C21.14) has eigenvalue
\[
\boxed{r_n=\frac{n^2-2n+4}{n^2+6n-4}.}
\tag{C21.15}
\]
This matches the previous slow mode. It explains why an independent constant contraction per deletion is unavailable. A continuous-time CMLSI does not by itself give the same sharp entropy-contraction constant for (C21.14); no such transfer is used here. The original recorded instrument and its score credits cannot be replaced by (C21.14) without keeping the corresponding record terms.

## C21.4. Canonical entropy identity, used as inherited structure

The following identity is structural input rather than a claimed new advance. For `X=A,B,E`, write
\[
\rho_A=\rho,\quad\rho_B=K\rho,\quad\rho_E=K^c\rho,
 \qquad \sigma_A=\omega_n,\quad\sigma_B=K\omega_n,\quad\sigma_E=K^c\omega_n.
\tag{C21.16}
\]
The physical group twirl of `rho_X` is exactly `sigma_X`, by (C21.7) and covariance. In particular `log sigma_X` is fixed by that twirl on its support. Thus
\[
\operatorname{Tr}\rho_X\log\sigma_X=\operatorname{Tr}\sigma_X\log\sigma_X,
 \qquad D_X(\rho):=D(\rho_X\|\sigma_X)=S(\sigma_X)-S(\rho_X).
\tag{C21.17}
\]
All supports are legitimate: `rho <= d_n omega_n`, hence `rho_X <= d_n sigma_X`. Therefore the exact score identity is
\[
F_K(\rho):=t_K(\rho)-t_K(\omega_n)
 =D_A(\rho)+2D_E(\rho)-2D_B(\rho).
\tag{C21.18}
\]
Data processing supplies `0<=D_B,D_E<=D_A`, so
\[
-D_A(\rho)\le F_K(\rho)\le3D_A(\rho).
\tag{C21.19}
\]
The same statements hold on the actual joint domain with canonical center `omega_n tensor omega_n`. The latter center has score `2t_K(omega_n)`.

Individual relative entropies contract under (C21.9), but the signed expression in (C21.18) does not inherit that contraction by subtraction. This distinction is essential below.

## C21.5. New finite-time relative shuffle-loss representation

Define actual legal shuffled inputs
\[
\alpha_t=\mathcal P_{n,t}(\alpha),\qquad
 \tau_t=(\mathcal P_{n,t}\otimes\mathcal P_{n,t})(\tau)
\tag{C21.20}
\]
and their exact score losses
\[
L_L(n,p,t)=a_n-t_K(\alpha_t),\qquad
 L_J(n,p,t)=b_n-t_{K\otimes K}(\tau_t).
\tag{C21.21}
\]
Both are nonnegative by exact global optimality of their starting inputs. No sign is asserted for the instantaneous loss rate away from the starting point. The losses are defined from a specified physical evolution, rather than by solving algebraically for `G_n`.

**Theorem C21.1.** For all even `n>=2`, every `p in [0,1]`, every choice of exact optimizers above, and all `t>=0`,
\[
\boxed{
 \left|G_n(p)-\{L_J(n,p,t)-2L_L(n,p,t)\}\right|
 \le8\log_2d_n\,e^{-t/(n-1)}
 \le8n e^{-t/(n-1)}.
 }
\tag{C21.22}
\]

**Proof.** Cancel the optimizer values in (C21.21). The residual is exactly
\[
G_n-(L_J-2L_L)=t_{K\otimes K}(\tau_t)-2t_K(\alpha_t)
 =F_{K\otimes K}(\tau_t)-2F_K(\alpha_t).
\tag{C21.23}
\]
Let `D_L=D(alpha_t||omega_n)` and `D_J=D(tau_t||omega_n tensor omega_n)`. By (C21.19),
\[
-D_J-6D_L\le F_{K\otimes K}(\tau_t)-2F_K(\alpha_t)\le3D_J+2D_L.
\tag{C21.24}
\]
Now insert `D_L<=q_n(t)log_2d_n` and `D_J<=2q_n(t)log_2d_n` from (C21.10). Each absolute endpoint is at most `8q_n(t)log_2d_n`. This proves the theorem. No signed entropy contraction is asserted. QED.

Set
\[
t_n=(n-1)\ln n,\qquad
 \mathscr A_n(p)=L_J(n,p,t_n)-2L_L(n,p,t_n).
\tag{C21.25}
\]
Then `|G_n-mathscr A_n|<=8log_2d_n/n<=8`. For every finite integer `J>=1`, therefore,
\[
\boxed{
 \left|\sum_{j=0}^{J-1}\frac{G_{2^jn}}{2^{j+1}n}
 -\sum_{j=0}^{J-1}\frac{\mathscr A_{2^jn}}{2^{j+1}n}\right|
 \le\frac8n(1-2^{-J}).
 }
\tag{C21.26}
\]
The already established absolute convergence of the nonnegative gain series, together with `|mathscr A_m|<=G_m+8`, makes the second series absolutely convergent. Taking the limit of these finite sums yields
\[
\boxed{
 \left|T_G(n,p)-\sum_{j\ge0}\frac{\mathscr A_{2^jn}(p)}{2^{j+1}n}\right|\le\frac8n.
 }
\tag{C21.27}
\]
This is an explicit boundary for an actual noise/permutation-compatible regularization. It is not an effective bound on the still unknown relative-loss sum.

## C21.6. The relative losses are integrated real entropy productions

For each `X=A,B,E`, let `L_X` denote the generator obtained by the same normalized physical permutations on that system, and let `sigma_X` be (C21.16). On the joint system use the sum of the two independent block generators. For `s>0`, define
\[
\mathcal E_X(\rho_{X,s})
 =-\operatorname{Tr}\big[\mathcal L_X(\rho_{X,s})
 (\log_2\rho_{X,s}-\log_2\sigma_X)\big]\ge0.
\tag{C21.28}
\]
Nonnegativity follows by differentiating relative-entropy monotonicity for this semigroup. Equivalently, it follows from entropy concavity under random unitaries. The fixed center makes the `log sigma_X` contribution vanish.

Every permutation has positive probability in the continuous-time random walk at each `s>0`: choose any finite transposition word and the corresponding positive Poisson event. On the irreducible singlet this implies `rho_(A,s)>=c_s omega_n` for some `c_s>0` depending on the starting state, and hence `rho_(X,s)>=c_s sigma_X` on the fixed canonical output support. All derivatives in (C21.28) are consequently finite for `s>0`. At `s=0`, the following integrals mean improper limits; entropy continuity supplies the endpoint.

Put
\[
\mathcal J_K(\rho_s)=\mathcal E_A(\rho_{A,s})
 +2\mathcal E_E(\rho_{E,s})-2\mathcal E_B(\rho_{B,s}).
\tag{C21.29}
\]
Direct differentiation of the actual entropy score gives
\[
\frac{d}{ds}t_K(\rho_s)=2\mathcal E_B-2\mathcal E_E-\mathcal E_A=-\mathcal J_K(\rho_s).
\tag{C21.30}
\]
It follows exactly that
\[
\begin{aligned}
 L_L(n,p,t)&=\int_0^t\mathcal J_K(\alpha_s)\,ds,\\
 L_J(n,p,t)&=\int_0^t\mathcal J_{K\otimes K}(\tau_s)\,ds.
 \end{aligned}
\tag{C21.31}
\]
These are finite integrals of a signed score-loss rate; the individual `E_X` are nonnegative, but their combination need not be. No infinite signed integral has been exchanged with the dyadic sum. Equations (C21.26) and (C21.31) can always be combined at a finite number of scales first.

**Purifier accounting.** The original purifier of `rho` is generally not a purifier of the mixed state `P_t rho`. At every `s`, (C21.3) uses a full purifier of `rho_s`; a coherent register implementing the random shuffle can be retained with the reference to realize one. The entropy formula itself depends only on `rho_s`, so it remains exact without fixing the old reference. The true physical noise environment `E` remains the complete bath of `N_p tensor n` throughout. A claim using the old reference alone would be incorrect.

## C21.7. New obstruction: canonical mixing can lose extensive optimized score

A possible shortcut would be to combine rapid physical permutation mixing with the assertion that an optimizer remains close in score to its canonical center, paying only `o(n)`. That assertion fails for the actual channel and every exact optimizer in a uniform interval of physical parameters.

First prove the elementary information bound used below. Set
\[
H_4(p)=h_2(p)+p\log_2 3.
\tag{C21.32}
\]
For the qubit depolarizing channel, the maximum input-reference/output mutual information is
\[
C_{\rm mi}(\mathcal N_p)=\max_\rho\{S(\rho)+S(\mathcal N_p\rho)-S(\mathcal N_p^c\rho)\}
 =2-H_4(p).
\tag{C21.33}
\]
This is also the entanglement-assisted capacity formula of Bennett-Shor-Smolin-Thapliyal, arXiv:quant-ph/0106052, Theorem 1. The needed single-channel identity can be proved directly: write its objective as `S(B)+S(B|E)` on a Stinespring output. Both summands are concave in the input, the second by strong subadditivity. Pauli covariance makes the objective invariant under the four Pauli conjugations, whose average input is `I/2`. Concavity therefore makes `I/2` optimal. Its output entropy is 1 and its complementary entropy is the Shannon entropy of `(1-p,p/3,p/3,p/3)`, giving (C21.33).

For any input to `m` independent uses and any extension `R`, the mutual-information chain rule gives
\[
\begin{aligned}
 I(R:B^m)&=\sum_{i=1}^m I(R:B_i\mid B_{<i})\\
 &\le\sum_{i=1}^m I(RB_{<i}:B_i)\le m[2-H_4(p)].
 \end{aligned}
\tag{C21.34}
\]
For the last inequality, postpone channel use `i` and regard `R B_(<i)` as an extension of its input. Any mixed extension is a channel applied to a full purifier, so data processing bounds its mutual information by (C21.33). This derivation does not assume that the original input is a product state, nor that `R` is classical.

The largest of the `n+1` binomial coefficients is the middle one. Thus
\[
\log_2d_n\ge n-\log_2(n+1)-\log_2(n/2+1)
 \ge n-2\log_2(n+1).
\tag{C21.35}
\]
Applying (C21.34) with a full purifier of `omega_n` and using (C21.3) yields
\[
\begin{aligned}
 t_K(\omega_n)&=2I(R:B)-3\log_2d_n\\
 &\le n[1-2H_4(p)]+6\log_2(n+1).
 \end{aligned}
\tag{C21.36}
\]
The derivative `H_4'(p)=log_2(3(1-p)/p)` is positive for `p<3/4`. At `p=1/8`,
\[
h_2(1/8)=3-\frac78\log_2 7>\frac12,
\tag{C21.37}
\]
since `7^7=823543 < 2^20=1048576`, and `(1/8)log_2 3>1/8`. Therefore `H_4(p)>5/8` uniformly for `p in [1/8,1/4)`, and
\[
t_K(\omega_n)\le-\frac n4+6\log_2(n+1).
\tag{C21.38}
\]

**Theorem C21.2 (actual all-optimizer mixing-loss obstruction).** For every `p in [1/8,1/4)`, every even `n>=1024`, every exact joint optimizer `tau`, and `t_n=(n-1)ln n`,
\[
\boxed{L_J(n,p,t_n)\ge\frac n4.}
\tag{C21.39}
\]

**Proof.** A pure legal input has `t=0`, since its `BE` output is pure and `S(B)=S(E)`. Thus `b_n>=0`. At `t_n`, (C21.10) gives `D_A(tau_(t_n))<=2log_2d_n/n<=2`. Equations (C21.19) and (C21.38) imply
\[
\begin{aligned}
 t_{K\otimes K}(\tau_{t_n})
 &\le2t_K(\omega_n)+3D_A(\tau_{t_n})\\
 &\le-\frac n2+12\log_2(n+1)+6.
 \end{aligned}
\tag{C21.40}
\]
Consequently
\[
L_J(n,p,t_n)\ge\frac n2-12\log_2(n+1)-6.
\tag{C21.41}
\]
For `n>=1024`, the function `log_2(n+1)/n` decreases, and `log_2 1025<11`. Hence
\[
\frac{12\log_2(n+1)+6}{n}
 \le\frac{132+6}{1024}<\frac14.
\tag{C21.42}
\]
Insert this into (C21.41). QED.

The same argument gives the optional local estimate
\[
L_L(n,p,t_n)\ge\frac n4-6\log_2(n+1)-3\ge\frac n8
 \qquad(n\ge1024).
\tag{C21.43}
\]
**Corollary C21.3 (the two positive scale charges actually diverge).** In the interval of Theorem C21.2 and for every even `n>=1024`,
\[
\sum_{j\ge0}\frac{L_J(2^jn,p,t_{2^jn})}{2^{j+1}n}=+\infty,
 \qquad
 \sum_{j\ge0}\frac{2L_L(2^jn,p,t_{2^jn})}{2^{j+1}n}=+\infty,
\tag{C21.43a}
\]
whereas
\[
\sum_{j\ge0}\frac{|L_J(2^jn,p,t_{2^jn})-2L_L(2^jn,p,t_{2^jn})|}{2^{j+1}n}
 \le T_G(n,p)+8/n<\infty.
\tag{C21.43b}
\]
Indeed, each summand in each positive series is at least `1/8`, by (C21.39) and (C21.43). The last inequality follows termwise from `|mathscr A_m|<=G_m+8`. Thus a method that first sums or upper-bounds the two positive scale charges separately loses an essential cancellation even on the actual globally optimizing histories. This obstruction is stronger than merely observing that signed quantities cannot be contracted by subtraction.

The losses are therefore individually extensive on actual globally optimizing inputs, not merely on arbitrary test inputs or on approximate stationary points. The theorem does not imply extensive `G_n`, since `L_J-2L_L` can have substantial cancellation. It rules out a proof that charges the two positive losses separately and assumes either is sublinear.

## C21.8. What remains to close

The exact deletion identity remains
\[
G_k-G_{k-2}=2(\mathcal F_{L,k}+D_{L,k})-(\mathcal F_{J,k}+D_{J,k}).
\tag{C21.44}
\]
Equations (C21.27) and (C21.31) provide a second, legal comparison interface:
\[
T_G(n,p)=\sum_{j\ge0}\frac1{2^{j+1}n}
 \int_0^{t_{2^jn}}
 [\mathcal J_{K\otimes K}(\tau_s)-2\mathcal J_K(\alpha_s)]\,ds
 +\varepsilon_n,\quad |\varepsilon_n|\le8/n.
\tag{C21.45}
\]
The displayed series means the limit of the finite sums already proved above. It introduces no bound involving the unknown capacity. The outstanding inequality is a summably controlled upper comparison of the **relative** integrated productions for the actual optimizers, or a cumulative stopped-deletion comparison equivalent in strength. Neither CMLSI, canonical symmetry, nor covariance alone supplies that signed comparison. The extensive-loss theorem shows exactly why a separate positive-cost estimate is too crude.

A useful candidate from another branch must, before it counts as closure, establish one of the following with explicit constants/onset: a summable upper envelope for the relative sum in (C21.45); a bound on its scale increments whose normalized positive error is dyadically summable; or a stopped-deletion potential with a genuinely controlled boundary. Merely naming the integrand a potential, or redefining it from `G_n`, does not meet that criterion.


\clearpage

# C21 supplemental check: a fully explicit low-noise fallback

This is a conservative plug-in of existing approximate-degradability theory, not closure of the fixed-positive-noise `G_n` tail. The low-noise literature was already identified in earlier rounds, but its explicit constants had not been imported. The bound below has an explicit range and can be paired with any certified finite singlet lower benchmark. It also explains which finite-length achievability statement would be needed to obtain the sharper small-noise residual.

## F1. Imported primary results and conventions

Leditzky-Leung-Smith, _Quantum and private capacities of low-noise channels_, [arXiv:1705.04335v3](https://arxiv.org/pdf/1705.04335), Theorem 6, bounds the capacity of a channel with diamond degradability error at most `e` by
\[
Q(\mathcal N)\le I_c(\mathcal N)+F_1(e),\quad
 F_1(e)=\frac e2\log_2 3+2e+h_2(e/2)
 +(1+e/2)h_2\!\left(\frac e{2+e}\right)
\tag{F1}
\]
when the environment has dimension four. The same diamond-error convention and formula were independently checked in the original Sutter-Scholz-Winter-Renner paper, [arXiv:1412.0980v3](https://arxiv.org/pdf/1412.0980), Definition 3.1 and Theorem 3.4(i). Their proof of Theorem 13 uses the actual degrading channel `M=N_s^c`, `s=p+8p^2/3`; we retain that choice but derive a simpler explicit error estimate instead of importing a Taylor remainder. Audenaert, [quant-ph/0610146](https://arxiv.org/pdf/quant-ph/0610146), Theorem 1, gives
\[
|S(\rho)-S(\sigma)|\le v_4(T):=T\log_2 3+h_2(T),\quad
 T=\tfrac12\|\rho-\sigma\|_1.
\tag{F2}
\]

## F2. An explicit degrading error, with no unspecified onset

For `0<p<=1/64`, put
\[
\eta=1-4p/3,\qquad s=p+8p^2/3,\qquad M=\mathcal N_s^c.
\tag{F3}
\]
Use the same Pauli-label basis for both four-dimensional complementary channels. Let `Phi=N_p^c-M N_p`, `delta=s-p`, and
\[
c(p)=\frac{\sqrt{p(1-p)}-\eta\sqrt{s(1-s)}}{\sqrt3},
 \qquad g(p)=\frac{p-\eta s}{3}.
\tag{F4}
\]
Its trace-functional part is `delta diag(1,-1/3,-1/3,-1/3) Tr X`, of diamond norm `2delta`. Each of its three Pauli-functional terms has one Hermitian off-diagonal `0,a` matrix of trace norm `2|c|` and one Hermitian error/error matrix of trace norm `2|g|`. Since the completely bounded trace norm of `X -> Tr(sigma_a X)` is `||sigma_a||_infinity=1`, triangle inequality gives
\[
\|\Phi\|_\diamond\le2\delta+6|c(p)|+6|g(p)|.
\tag{F5}
\]
This functional norm statement also follows by duality: the adjoint sends a scalar to that scalar times `sigma_a`, so its completely bounded operator norm equals one.

The cancellation in `c(p)` is exact. Expanding its difference of squares yields
\[
\begin{aligned}
 p(1-p)-\eta^2s(1-s)
 &=p^3\left(8-\frac{272}{27}p-\frac{256}{27}p^2+\frac{1024}{81}p^3\right).
 \end{aligned}
\tag{F6}
\]
For `0<p<=1/4`, the bracket is positive and at most 8. Positivity follows by dropping its last, positive term and substituting `p=1/4` in the negative terms, which gives lower bound `44/9>0`. For the upper bound, the net negative correction has coefficient at least `272/27-64/81>0`. Also `s<1`, `eta>0`, and the rationalizing denominator is at least `sqrt(p(1-p))>=sqrt(3p/4)`. Thus
\[
0\le c(p)\le\frac{16}{3}p^{5/2}.
\tag{F7}
\]
Furthermore
\[
|g(p)|=\frac49p^2(1-8p/3)\le\frac49p^2.
\tag{F8}
\]
Combining (F5)-(F8) gives
\[
\boxed{
 \|\mathcal N_p^c-\mathcal N_s^c\mathcal N_p\|_\diamond
 \le8p^2+32p^{5/2}\le12p^2=:e_p,
 \qquad 0<p\le1/64.
 }
\tag{F9}
\]
The final inequality uses `sqrt p<=1/8`. The constants are intentionally conservative; no claim of the optimal degradability constant is made.

## F3. Removing an unnecessary assumption about the one-shot optimizer

A direct use of a claimed exact formula for the depolarizing one-shot coherent-information optimizer is unnecessary. Fix any qubit input `rho` and average its four Pauli conjugates. Their average is `I/2`. Denote their output Holevo informations by `chi_B`, `chi_E` for the actual channel and complement, and by `chi_(E')` for the degraded output `E'=M B`. Pauli covariance makes each orbit have constant conditional output entropy. Therefore, with `H_4(p)=h_2(p)+p log_2 3`,
\[
\begin{aligned}
 I_c(I/2,\mathcal N_p)-I_c(\rho,\mathcal N_p)&=\chi_B-\chi_E,\\
 \chi_E-\chi_{E'}
 &=H_4(p)-H_4(s)+S(M\mathcal N_p\rho)-S(\mathcal N_p^c\rho).
 \end{aligned}
\tag{F10}
\]
Data processing gives `chi_(E')<=chi_B`. Since `p<s<3/4`, `H_4(s)>=H_4(p)`. The last entropy difference in (F10) is at most `v_4(e_p/2)` by (F2) and (F9); this modulus increases on the relevant tiny interval. Consequently
\[
I_c(\rho,\mathcal N_p)\le1-H_4(p)+v_4(e_p/2).
\tag{F11}
\]
This holds for every input, so maximizing is legitimate. The function `F_1` is increasing for `0<=e<=1` (each entropy term is increasing there; the prefactored last term has derivative `log_2((2+e)/e)/2>0`). Combining (F1) and (F11) gives the explicit capacity upper bound
\[
\boxed{
 Q(\mathcal N_p)\le U(p):=\min\{1,1-H_4(p)+C(12p^2)\},
 \quad0<p\le1/64,
 }
\tag{F12}
\]
where
\[
C(e)=e\log_2 3+2e+2h_2(e/2)
 +(1+e/2)h_2\!\left(\frac e{2+e}\right)
 =O(e\log(1/e)).
\tag{F13}
\]
The small-noise order is thus `O(p^2 log(1/p))`. This independently justified conservative constant is weaker than the sharpest published low-noise expansion. Its purpose is a certified fallback without an unspecified asymptotic constant or onset.

## F3a. A preferred, sharper specialization of the original conditional-entropy bound

The original Sutter-Scholz-Winter-Renner Theorem 3.4(ii) gives an even cleaner plug-in. For the specified degrading map `M`, its Eq. (5) defines
\[
U_M(\mathcal N_p)=\max_\rho S(F\mid\widetilde E),
\tag{F13a}
\]
where an isometry `W:B->widetilde E F` dilates `M`, after the actual channel. The scored marginal is `W N_p(rho) W^dag`, so its entropy difference is exactly
\[
S(F\mid\widetilde E)=S(\mathcal N_p\rho)-S(M\mathcal N_p\rho).
\tag{F13b}
\]
This conditional entropy is concave in `rho` by strong subadditivity. For `M=N_s^c`, both terms are invariant under Pauli input conjugations, by their actual covariance. Averaging those four inputs therefore proves, without a stationary-point assumption,
\[
U_M(\mathcal N_p)=S(\mathcal N_p(I/2))-S(\mathcal N_s^c(I/2))=1-H_4(s).
\tag{F13c}
\]
The original theorem with the explicit witness (F9) consequently yields the preferred upper bound
\[
\boxed{\begin{aligned}
 Q(\mathcal N_p)&\le U_*(p):=\min\left\{1,1-H_4(s)+C_0(12p^2)\right\},\\
 C_0(e)&=2e+(1+e/2)h_2\!\left(\frac e{2+e}\right),\\
 s&=p+8p^2/3.
 \end{aligned}}
\tag{F13d}
\]
It is valid throughout `0<p<=1/64`. The conditional-entropy theorem and its additivity are existing results, now specialized explicitly; no claim of a new or best literature capacity bound is made. The earlier Pauli-twirl argument is retained as an independent, weaker check of the convention and optimizer issue.

Since `H_4(s)>=H_4(p)`, one also has `U_*(p)<=1-H_4(p)+C_0(12p^2)`, and `C_0(12p^2)=O(p^2 log(1/p))` is a fully given function.

## F4. What this actually implies for the gain tail

The inherited exact identity has nonnegative fusion tail `T_f`:
\[
Q(\mathcal N_p)-a_n/n=T_G(n,p)+T_f(n,p),\qquad T_f\ge0.
\tag{F14}
\]
Therefore every true certified legal finite-block lower bound `A_n^low<=a_n` yields
\[
\boxed{T_G(n,p)\le U(p)-a_n/n\le U(p)-A_n^{\rm low}/n.}
\tag{F15}
\]
The preferred `U_*` from (F13d) may replace `U` in (F15) everywhere. A numerically optimized legal input with a rigorous score lower certificate suffices for `A_n^low`; no certificate of global optimality is required. This is a direct plug-in of the old identity and an existing type of capacity bound, not a new fixed-noise convergence theorem. For fixed positive `p`, even using the exact `a_n`, the right side converges to `U(p)-Q(N_p)`, which need not be zero.

There is an unconditional explicit finite singlet benchmark. For the legal canonical input `omega_n`, random-unitary noise gives `S(B)>=log_2 d_n`. Dephasing the full Pauli bath only increases entropy and has independent error probabilities, so `S(E)<=nH_4(p)`. Hence
\[
a_n\ge t_K(\omega_n)\ge\log_2d_n-2nH_4(p).
\tag{F16}
\]
Use (F12) without the optional minimum with 1, together with (F15)-(F16), to obtain the actual joint-parameter bound
\[
\boxed{
 T_G(n,p)\le H_4(p)+C(12p^2)+\frac{n-\log_2d_n}{n}
 \le H_4(p)+C(12p^2)+\frac{2\log_2(n+1)}n,
 \quad0<p\le1/64.
 }
\tag{F17}
\]
It vanishes along any sequence with `n->infinity` and `p->0`. Its residual is `O(p log(1/p))`, because the elementary finite singlet benchmark loses an extra `H_4(p)`. It does not attain the sharper `O(p^2 log(1/p))` residual by itself.

If a separate **effective finite-length** singlet construction certifies
\[
a_n/n\ge1-H_4(p)-\varepsilon_n(p),
\tag{F18}
\]
then one may instead conclude
\[
\boxed{T_G(n,p)\le C(12p^2)+\varepsilon_n(p).}
\tag{F19}
\]
The inherited asymptotic hashing lower bound `Q>=1-H_4(p)` does not imply (F18) with an explicit `n` and error. The project files explicitly distinguish those scopes. Without a proved effective finite singlet conversion, (F19) remains conditional. At fixed positive noise it still has the stated nonzero small-noise remainder rather than solving the requested `n`-tail problem.

The preferred bound (F13d) likewise sharpens (F17)-(F19) by replacing `C` with `C_0`; for example,
\[
\boxed{T_G(n,p)\le H_4(p)+C_0(12p^2)+2\log_2(n+1)/n,}
 \qquad
 T_G(n,p)\le C_0(12p^2)+\varepsilon_n(p)
 \ \text{under (F18)}.
\tag{F20}
\]
The exact expression using `U_*` additionally retains the favorable difference `H_4(p)-H_4(s)` when a finite hashing benchmark is available.

## F5. Novelty and scope accounting

- Existing theory supplies low-noise approximate degradability and the capacity-continuity theorem. This is not presented as a new capacity discovery.
- This supplement makes a conservative `p<=1/64`, `e_p=12p^2` witness and its finite-singlet plug-in completely explicit.
- The plug-in algebra follows immediately from the inherited exact tail identity.
- The actual fixed-positive-noise effective `G_n` tail is still open.


\clearpage

# D21: exact response regularity, a full-singlet comparison channel, and a delayed scalar relaxation

All logarithms are base 2; `ln` denotes the natural logarithm. This branch does **not** prove an effective tail for the actual Pauli gain. The three mathematical conclusions below have different scopes:

1. D21.1 is an actual theorem for the inherited full-memory one-qubit depolarizing response.
2. D21.2 is a globally optimized finite-block witness on the **same complete singlet space**, under a **different, flagged-erasure channel**. It shows that full-singlet erasure compatibility and very strong scalar response constraints can coexist with positive joint gain.
3. D21.3 is a precisely defined scalar necessary-constraint relaxation with arbitrary delayed gain, qualitative normalized-gain convergence and finite dyadic gain sum. It omits physical multiqubit realization. It also fails one new regularity constraint proved in D21.1; that failure is stated explicitly.

No result below is an actual physical Pauli lower bound for G_n, a counterexample to the desired tail, or an improvement of the capacity interval. No priority claim is made.

## D21.1. Actual response measures are positive potential differences of two probability measures

Use the exact notation of R20.1. Let Q be one physical qubit, V an arbitrary retained reference, and C arbitrary fixed quantum conditioning. Write

\[
\sigma=I_Q/2\otimes\rho_{VC},\qquad
\Delta=\rho_{VCQ}-\sigma,\qquad T=\operatorname{Tr}_V.
\]

Work on the support of sigma. Both sigma and T sigma have trace one and are positive definite on their respective supports. The unitary Pauli twirl gives rho <= 4 sigma. The inherited response theorem is

\[
F(\lambda):=I(V:Q\mid C)_{\sigma+\lambda\Delta}
=\lambda^2\int_{-3}^1\frac{d\nu(x)}{1-\lambda x}.
\tag{D21.1}
\]

The inherited Frenkel pushforward has

\[
h(u)=\operatorname{Tr}(\sigma+u\Delta)_-
-\operatorname{Tr}T(\sigma+u\Delta)_-\ge0,
\qquad
d\nu=(x=1/u)_*\frac{h(u)\,du}{\ln2\,|u|^3}.
\tag{D21.2}
\]

Here Tr X_- is the sum of the absolute values of negative eigenvalues, rather than a scalar negative part of the trace.

**Theorem D21.1 (continuous density and a convex-order representation).** Define

\[
m(x)=\operatorname{Tr}(\Delta+x\sigma)_-,\qquad
\widetilde m(x)=\operatorname{Tr}T(\Delta+x\sigma)_-.
\]

Then the actual measure in (D21.1) is absolutely continuous with the globally continuous density

\[
\boxed{\quad
\phi(x)=\frac{m(x)-\widetilde m(x)}{\ln2},\qquad d\nu(x)=\phi(x)\,dx.
\quad}
\tag{D21.3}
\]

In particular

\[
\begin{gathered}
\phi\ge0,\qquad \operatorname{supp}\phi\subseteq[-3,1],\qquad
\phi(-3)=\phi(1)=0,\\
\boxed{\ |\phi(y)-\phi(x)|\le |y-x|/\ln2\ },\qquad
0\le\phi(x)\le\frac{\min\{x+3,1-x\}}{\ln2}\quad(-3\le x\le1).
\end{gathered}\tag{D21.4}
\]

More strongly, the distributional second derivatives

\[
\xi=m'',\qquad\zeta=\widetilde m''
\]

are probability measures on [-3,1], both with mean zero, and

\[
\boxed{
\begin{aligned}
m(x)&=\int(y-x)_+\,d\xi(y),\\
\widetilde m(x)&=\int(y-x)_+\,d\zeta(y),\\
\zeta&\preceq_{\rm cx}\xi,\\
\phi''&=(\xi-\zeta)/\ln2,\qquad
\|\phi''\|_{\rm TV}\le2/\ln2.
\end{aligned}}
\tag{D21.5}
\]

Thus a finite-matrix response has substantially more structure than an arbitrary positive measure with the same support and mass.

**Proof of the density formula.** The Jacobian in (D21.2) gives, for x != 0,

\[
\frac{d\nu}{dx}=\frac{|x|h(1/x)}{\ln2}.
\]

For x > 0, homogeneity of Tr X_- gives exactly m(x)-m_tilde(x). For x < 0, multiplying a Hermitian operator by a negative scalar interchanges its positive and negative parts. Set Y=Delta+x sigma. Then

\[
|x|h(1/x)=\operatorname{Tr}(-Y)_-\operatorname{Tr}(-TY)_-.
\]

For every Hermitian Y,

\[
\operatorname{Tr}(-Y)_-=\operatorname{Tr}Y_-+\operatorname{Tr}Y.
\]

Trace preservation of T cancels the last terms, giving m(x)-m_tilde(x) again. The original pushforward has no atom at x=0: its inverse image is empty in finite u. Both negative traces are continuous, so (D21.3) extends continuously through x=0.

Positivity is negative-trace contraction under T. For x>=1, Y=rho+(x-1)sigma>=0. For x<=-3, rho<=4sigma gives Y<=0; both negative traces equal minus the common trace, so their difference vanishes. This proves support and endpoint statements.

For y=x+d, d>=0, positivity and the variational characterization of negative trace give

\[
0\le m(x)-m(y)\le d\operatorname{Tr}\sigma=d,
\qquad
0\le\widetilde m(x)-\widetilde m(y)\le d.
\]

Subtracting two numbers in [0,d] yields the Lipschitz bound d/ln2. Applying it from each zero endpoint proves the pointwise tent bound.

**Proof of the curvature representation.** Negative trace is a convex function of its Hermitian argument, so m and m_tilde are convex in x. They equal -x for x<=-3, because Tr Delta=0 and Tr sigma=1, and equal zero for x>=1. Their distributional derivatives therefore rise from -1 to 0. Each second derivative is a positive probability measure supported in [-3,1]. Recovering each convex function from its second derivative and its vanishing right tail gives the two integral formulas in (D21.5). For x<-3,

\[
-x=m(x)=\int(y-x)\,d\xi(y)=\int y\,d\xi(y)-x,
\]

so xi has mean zero; similarly zeta does. Positivity m>=m_tilde says that the integrals of every hinge (y-x)_+ under xi dominate those under zeta. A continuous convex function on a compact interval is uniformly approximable by convex piecewise-linear functions, each an affine function plus a nonnegative linear combination of hinges. Equal mass and mean cancel the affine term. Thus zeta <=_cx xi by the definition of convex order, without importing a coupling theorem. Finally phi''=(xi-zeta)/ln2 and its variation is at most (xi(R)+zeta(R))/ln2=2/ln2. QED.

**Mass as a variance difference.** Integration by parts in the distributional sense, or direct integration of the compactly supported potential difference, yields

\[
\int\phi(x)\,dx
=\frac{\int y^2\,d\xi(y)-\int y^2\,d\zeta(y)}{2\ln2}.
\tag{D21.6}
\]

On [-3,1], y^2<=3-2y. Since xi has mean zero, its second moment is at most 3. Thus the inherited sharp mass bound 3/(2 ln2) follows again. This makes explicit why mass alone loses the two-probability-measure realization.

For the actual Bell-input response,

\[
\phi_{\rm Bell}(x)=\begin{cases}
(x+3)/(4\ln2),&-3\le x\le0,\\
3(1-x)/(4\ln2),&0\le x\le1,
\end{cases}
\]

one has xi=(delta_-3+3 delta_1)/4, zeta=delta_0. The second-variation bound is saturated. The new description does not compare the response measures of different optimizing inputs and does not itself bound G_n.

## D21.2. A different global channel can satisfy all these scalar tests and full-singlet erasure compatibility

### The comparison family and exact scalar realizability

Let

\[
H_4(p)=h_2(p)+p\log3,\qquad
z(p)=1-H_4(p)/2,\qquad 0\le p\le3/4,
\]

and define a flagged-erasure qubit channel

\[
\mathcal E_p(X)=z(p)X\ \oplus\ [1-z(p)]\operatorname{Tr}(X)|e\rangle\langle e|.
\tag{D21.7}
\]

It has qutrit output with a visible erasure flag. This is **not** N_p. With lambda=1-4p/3, the Bell-input actual depolarizing response is F_Bell(lambda)=2-H_4(p), so z=F_Bell/2.

For any fixed quantum V,C and any state rho_VCQ, the independent erasure flag gives

\[
\boxed{ I(V:B\mid C)_{\mathcal E_p}=z(p)I(V:Q\mid C)_\rho. }
\tag{D21.8}
\]

Indeed the unerased branch contributes the original CMI, the erased branch contributes zero, and the classical flag is independent of VC. Put c=I(V:Q|C), so 0<=c<=2. Its response measure is exactly

\[
d\nu_c=(c/2)\phi_{\rm Bell}(x)\,dx.
\tag{D21.9}
\]

This satisfies all orders of moment, support-localizer and Loewner positivity, the dimension-free mass bound, reciprocal-response concavity, continuity, and all the stronger regularity constraints of D21.1. More than formal measure feasibility is true: every individual scalar curve cF_Bell/2 is realizable as an actual one-qubit depolarizing CMI. Put a flag in C, use a Bell VQ state with probability c/2, and an independent VQ state with the remaining probability. Conditional CMI averages over the flag and equals this curve. The different flags/realizations for separate curves need not glue to one actual Pauli tensor input.

The actual own-marginal chain identity remains valid with this different global channel. For a common input and fixed other outputs, write c_L,c_J,c_B2,c_E2 for the coefficients in the four CMIs of R20.12. Entropy chain rule gives c_L=c_J+c_B2+c_E2. Multiplying by the common positive measure phi_Bell/2 gives the full measure order, rather than only its pointwise scalar version.

The actual parameter modulus is also respected. Since

\[
|z'(p)|=\tfrac12\log\frac{3(1-p)}p\le\tfrac12\log\frac3p,
\]

changing one physical erasure parameter changes I(R:B) at rate at most 2|z'|; changing all n does so at rate at most 2n|z'|. Input entropy is fixed, hence

\[
|t_p-t_q|\le2n|p-q|\log\frac3{\min(p,q)}.
\tag{D21.10}
\]

This is stronger than the inherited 4n bound. Taking maxima and comparing b_n-2a_n gives the inherited 8n gain modulus. At p>=1/4 the retention is below 1/2; the erasure channel is antidegradable, and the optimized score is zero. Thus the zero high-noise endpoint also agrees. These facts do not identify the two channels.

### Complete four-spin singlet, with the entire logical qubit retained

Let s=(01-10)/sqrt(2), t_+=00, t_-=11, t_0=(01+10)/sqrt(2). An orthonormal basis for the **complete** A_4 is

\[
|0_L\rangle=|s\rangle_{12}|s\rangle_{34},\qquad
|1_L\rangle=(|t_+t_-\rangle+|t_-t_+\rangle-|t_0t_0\rangle)/\sqrt3.
\tag{D21.11}
\]

Dimension A_4=2. Direct exact compression verifies V^dag sigma_i^a V=0 for every site and Pauli axis. Therefore a single retained physical qubit is a constant channel from the logical input and has zero correlation with any full input reference. Conversely, any three retained spins recover the logical input exactly: the complementary one-site channel is constant, equivalently the known-erasure Knill-Laflamme condition holds on the whole A_4.

For a retained physical pair ij, rotational invariance gives a direct sum of a singlet scalar and a maximally mixed spin-one state. Its logical POVM is {P_ij,I-P_ij}, where P_ij=V^dag |s><s|_ij V. Exact matrices are

\[
P_{12}=P_{34}=\begin{pmatrix}1&0\\0&0\end{pmatrix},
\]

\[
P_{13}=P_{24}=\begin{pmatrix}1/4&\sqrt3/4\\\sqrt3/4&3/4\end{pmatrix},\qquad
P_{14}=P_{23}=\begin{pmatrix}1/4&-\sqrt3/4\\-\sqrt3/4&3/4\end{pmatrix},
\tag{D21.12}
\]

up to the sign of the chosen |1_L> basis vector; the exact verifier records its own convention. All are rank-one projectors. The corresponding three logical Bloch axes have Z components 1,-1/2,-1/2. Any rank-one measurement on a purified logical input leaves pure conditional reference states. Thus for **every** logical density matrix rho and its full purifier R:

\[
I(R:Q_S)=\begin{cases}
0,&|S|=0,1,\\
S(\rho),&|S|=2,\\
2S(\rho),&|S|=3,4.
\end{cases}
\tag{D21.13}
\]

For |S|=2 the output spin junk is independent of the reference conditional on the measurement flag, so it does not change the CMI. This identity preserves the complete logical space and full R; it is not a scalar bath approximation.

Independent erasure retention z on the four spins now gives

\[
I(R:B)=L(z)S(\rho),\qquad L(z)=6z^2-4z^3.
\]

Consequently the global optimization on the full A_4 is explicit:

\[
\boxed{
t_{\mathcal E^{\otimes4}}(\rho)=[2L(z)-3]S(\rho),\qquad
a_4^{\rm era}(z)=\max\{0,2L(z)-3\}.
}
\tag{D21.14}
\]

This is an exact local optimality certificate, not an assumed numerical optimizer.

### An exact joint witness on two complete singlet blocks

Take

\[
\tau_{12}=\tfrac12(|0_L0_L\rangle\langle0_L0_L|
+|1_L1_L\rangle\langle1_L1_L|),
\tag{D21.15}
\]

purified by (|000>+|111>)/sqrt(2) on R and the two logical blocks. Its entropy is one and both marginals are maximally mixed.

For each four-spin block define the erasure-pattern classes

\[
A=4z^3(1-z)+z^4,\qquad B=6z^2(1-z)^2,\qquad C=1-A-B.
\tag{D21.16}
\]

A means at least three retained spins and hence the full logical qubit; B means exactly two and hence one of the three rank-one measurement bases; C means at most one and hence a constant channel. The random pair basis is uniform among the three, each occurring twice. When measuring one logical part of the GHZ purification while the other is absent, the average correlation with R is

\[
m=\frac{1+2[1-h_2(1/4)]}{3}
=\frac{\log3}{2}-\frac13.
\tag{D21.17}
\]

The first basis perfectly reads the classical bit. Each other basis is a binary symmetric readout with crossover 1/4, giving 1-h_2(1/4).

The exact reference/output mutual information table is

| First block | Second block | I(R:outputs), with pair bases averaged |
|--|--|--:|
| A | A | 2 |
| A | C | 1 |
| B | C | m |
| A | B | 2-m |
| B | B | 1 |
| C | C | 0 |

The symmetric entries have the same values. For A,B, the conditional joint RA state after the rank-one measurement is pure, so the CMI is 1 plus its average entanglement entropy, namely 1+(1-m). For B,B the product of two rank-one measurements leaves a pure conditional R, so the correlation is S(R)=1, irrespective of the two bases. These arguments establish the whole table without discarding any reference.

Since 2A+B=L and A-C=L-1, the resulting joint MI is

\[
\begin{aligned}
I_J&=2A^2+2AC+2AB(2-m)+B^2+2BCm\\
&=L+B(L-1)(1-2m).
\end{aligned}
\]

Therefore

\[
\boxed{
t_J=2L-3+2B(L-1)\left(\frac53-\log3\right).
}
\tag{D21.18}
\]

Take the rational retention z=1681/2500. Then

\[
L=\frac{5846499509}{3906250000},\qquad
2L-3=-\frac{12875491}{1953125000}<0,
\]

\[
B=\frac{5686230822363}{19531250000000}.
\]

The integer inequality 3^17<2^27 proves log3<27/17, so 5/3-log3>4/51. Substituting into (D21.18), with L-1>0, gives the exact certificate

\[
\boxed{
a_4^{\rm era}=0,\qquad
b_4^{\rm era}\ge t_J>
\frac{2608802510943388156589}{162124633789062500000000}
>0.01609.
}
\tag{D21.19}
\]

There is a unique p in (0,1/4) with z(p)=1681/2500, because H_4 is strictly increasing there. Rational logarithm bounds in the verifier isolate it to approximately 0.10588468410125. Its numerical value is a diagnostic, not the positivity proof.

**Interpretation.** Even full singlet input compatibility, exact one-site erasure recovery, full R, all-order positive response constraints, the new probability-potential regularity, pointwise individual actual-response realizability, own-marginal order, physical parameter continuity and correct zero endpoints do not force one-block score additivity for every global channel sharing them. The different global error geometry of N_p is indispensable. D21.19 is only a four-spin comparison-channel obstruction: it does not prove a linear-in-n gain, arbitrary delayed gain, or a failure of an effective tail for N_p.

## D21.3. A weaker, all-scale scalar relaxation permits arbitrary late gain

This section isolates the logical difference between qualitative convergence and an effective modulus. It is a scalar relaxation; its data are not claimed to be joint density matrices, physical singlet channels, or actual Pauli optimizers. In particular the complete-singlet one-site erasure constraints and the new curvature-probability constraint are not imposed.

### Precisely defined relaxation

For even n set

\[
s_n=\log\dim A_n=\log C_{n/2},\qquad C_m=\frac1{m+1}\binom{2m}{m}.
\]

Define two normalized response functions

\[
J(\lambda)=\tfrac12F_{\rm Bell}(\lambda),\qquad
W(\lambda)=1-h_2((1-\lambda)/2).
\]

Their respective response measures have densities phi_Bell/2 and

\[
\phi_W(x)=\frac{1-|x|}{2\ln2}\mathbf1_{[-1,1]}(x).
\tag{D21.20}
\]

The latter follows by differentiating W twice, or by the classical perfectly correlated binary input through qubit depolarization. Put

\[
\ell=-3+2(J+W),\quad g=3-4W,\quad
T_h=s_n[\ell+(h/2)g],\quad 0\le h\le1.
\tag{D21.21}
\]

Assign the branch input entropy and reference/output MI

\[
S_h=s_n(1-h/2),\qquad
I_h=s_n[J+(1-h)W],
\tag{D21.22}
\]

so T_h=2I_h-3S_h exactly. The per-site scalar measure is

\[
d\nu_{n,h}=\frac{s_n}{n}
\left[\frac12\phi_{\rm Bell}+(1-h)\phi_W\right]dx.
\tag{D21.23}
\]

This positive measure is absolutely continuous, supported in [-3,1], and has mass at most

\[
\frac{s_n}{n}\left[\frac{3}{4\ln2}+\frac{1-h}{2\ln2}\right]
\le\frac{5}{4\ln2}<\frac{3}{2\ln2}.
\]

Consequently **all orders** of the inherited moment/Hankel/localizer/Loewner tests and reciprocal-response concavity hold analytically. This assertion does not rely on checking a finite moment truncation. The density is continuous, zero at the support endpoints, and 1/ln2-Lipschitz: its three slopes, in units 1/ln2, are 1/8, 1/8+(1-h)/2, and -3/8-(1-h)/2. All have magnitude at most 7/8.

Let H_n be any nondecreasing sequence in [0,1]. Define the available branch envelope

\[
\mathcal A(H)=\max\{0,\ell,\ell+(H/2)g\},\quad
a_n^{\rm sc}=s_n\mathcal A(H_n),\quad
b_n^{\rm sc}=2s_n\mathcal A(H_{2n}).
\tag{D21.24}
\]

Including h=0 ensures that A is nondecreasing in H even when g<0. Product branches are included because H_2n>=H_n. Thus

\[
\begin{aligned}
G_n^{\rm sc}&=2s_n[\mathcal A(H_{2n})-\mathcal A(H_n)]\ge0,\\
f_n^{\rm sc}&=(s_{2n}-2s_n)\mathcal A(H_{2n})\ge0,\\
a_{2n}^{\rm sc}&=b_n^{\rm sc}+f_n^{\rm sc}.
\end{aligned}
\tag{D21.25}
\]

Catalan supermultiplicativity proves the second inequality. Also 0<=A<=1 because I_h<=2S_h, so T_h<=S_h<=s_n. The elementary central-binomial bound gives

\[
0\le s_{2n}-2s_n\le2\log[(n+1)(n/2+1)],
\tag{D21.26}
\]

an explicit O(log n) fusion envelope.

The joint branch labelled h_J=H_2n may be assigned its OWN local branches h_L=H_n, with input entropy 2s_n(1-h_J/2) and each marginal entropy s_n(1-h_L/2). Their input mutual information is s_n(h_J-h_L)>=0. Their per-site measures satisfy

\[
\nu_{n,h_L}-\nu_{n,h_J}
=\frac{s_n}{n}(h_J-h_L)\phi_W(x)dx\ge0.
\tag{D21.27}
\]

One can split this positive difference equally between the two nonnegative scalar terms in the own-marginal chain identity. For global entropy bookkeeping set I_A=s_n(h_J-h_L), I_B=I_A W and I_E=I_A(1-W). They obey 0<=I_B,I_E<=I_A and

\[
\Xi=I_A-2I_B+2I_E=I_A g.
\]

At lambda=1, J=W=1, A=1 independently of H, so a_n=s_n and b_n=2s_n as required by the noiseless dimensions. At lambda=0, A=0. For p>=1/4, J<3/4 and J+W<3/2, so both endpoint branch scores are negative and A=0. The zero endpoints hold.

The inherited parameter moduli also hold on (0,1/4). With L_p=log(3/p),

\[
|J'(p)|\le L_p/2,\qquad |W'(p)|\le2L_p/3.
\]

Because the h-branch is the convex combination (1-h)ell+h(-3/2+2J), its derivative has magnitude at most 7L_p/3. This is below the 4L_p score constant. For G, it vanishes where g<=0. Where g>0 and both active envelopes are positive, G=s_n(H_2n-H_n)g and |G'|<=8nL_p/3. If only the upper envelope is positive, G=2s_n T_H/s_n and |G'|<=14nL_p/3. Thus the inherited 8nL_p gain constant is respected. Maxima are locally Lipschitz, and these piecewise derivative estimates integrate across switches.

### Arbitrary delayed ramps, while preserving the known qualitative limits

Choose an arbitrary even N>=10, and put

\[
H_n=\operatorname{clip}((n-N)/N,0,1).
\tag{D21.28}
\]

At the fixed comparison parameter lambda_*=91/100, p_*=27/400, certified rational logarithm bounds give

\[
\ell_* >0.00696>0,\qquad g_*>0.05906>1/20.
\tag{D21.29}
\]

Hence A(H)=ell_*+Hg_*/2, so

\[
G_n^{\rm sc}=s_n g_*(H_{2n}-H_n).
\tag{D21.30}
\]

For every fixed N, H_n=1 once n>=2N. Therefore G_n is **eventually exactly zero**, G_n/n tends to zero, and every dyadic gain series is finite. These qualitative inherited facts are not violated.

However H_N=0 and H_2N=1. Since C_m>=2^m for m>=5 (start at C_5=42 and use C_(m+1)/C_m>=2),

\[
\frac{G_N^{\rm sc}}N=\frac{s_N}N g_*\ge g_*/2>1/40,
\]

and

\[
\boxed{
T_G^{\rm sc}(N)=\sum_{j\ge0}\frac{G_{2^jN}^{\rm sc}}{2^{j+1}N}
=\frac{G_N^{\rm sc}}{2N}>1/80.
}
\tag{D21.31}
\]

The delay N can be arbitrarily large. Thus no **uniform** effective modulus tending to zero can be inferred from this precisely stated scalar package alone, across this class. The exact dyadic identity is retained: a_n/n tends to A(1), and telescoping a_2n-2a_n=G_n+f_n gives

\[
\mathcal A(1)-a_n/n
=\sum_{j\ge0}\frac{G_{2^jn}+f_{2^jn}}{2^{j+1}n}.
\tag{D21.32}
\]

This does not put an unknown tail into an error term; all artificial quantities are explicitly defined.

Loose constant deletion bounds are also retained. Catalan ratios give 0<=s_n-s_(n-2)<=2, and A is 3/2-Lipschitz in H. In the active ramp, n<=2N and H_n-H_(n-2)<=2/N. Therefore

\[
0\le a_n-a_{n-2}\le2+6=8.
\]

For b_n, H_2n-H_(2n-4)<=4/N and an active change implies n<=N+2; using the previous length n-2<=N gives

\[
0\le b_n-b_{n-2}\le4+12=16.
\tag{D21.33}
\]

These are loose length Lipschitz inequalities, not the actual kappa_(n,p) conditional-credit identity.

### Exact boundary of the negative conclusion

The delayed model does not satisfy the new probability-curvature condition of D21.1 at the maximal entropy h=0: for the unscaled density phi_Bell/2+phi_W, the total variation of its distributional second derivative is 3/ln2, above 2/ln2. Since s_n/n tends to one, the per-site factor does not repair it asymptotically. Therefore D21.31 is **not** a no-go theorem for a relaxation strengthened by all of D21.1.

Also omitted are: a common physical density-matrix realization; complete-singlet one-site erasure compatibility; the identical actual Pauli tensors across block lengths; the actual stopped-deletion branch credits and optimization deficits; and problem-specific operational capacity/achievability anchors beyond the formal regularized identity and endpoints. In particular the artificial limit A(1) is not asserted to equal Q(N_p). One must not describe this model as satisfying *all current physical information*.

This narrower result is useful: all-order positive kernels, own-marginal order, the qualitative normalized-gain limit, the qualitative dyadic summability, elementary length bounds and parameter continuity do not by themselves supply a uniform effective modulus. The stronger finite-block full-singlet example D21.2 survives the additional scalar regularity, but has no all-scale delay claim.

## D21.4. Independent audit of A21

The independently read target was selection/PROOFS.md, sections A21.1-A21.5. The following claims pass on their stated scope.

1. The one-root compatible instrument-tree relative-entropy budget is an exact direct-sum/DPI telescope. It pays the initial divergence once. It does not assume a quantum conditional-relative-entropy chain rule.
2. If rho<=2^L beta, complete positivity gives P_h rho_h<=2^L R_h beta_h. First-crossing prefixes with conditional Dmax>L+t obey P_h<2^-t R_h; the first-crossing antichain is prefix-free, hence its R probabilities sum to at most one. This proves the time-uniform bound 2^-t without a depth union bound. Integrating the tail yields \(\mathbb E Z\le L+1/\ln2\) and \(\mathbb E\,2^{\gamma(Z-L)_+}\le1/(1-\gamma)\). These are valid even though the likelihood operators need not commute.
3. The correlated lift beta_hat=(1-q)rho_Q tensor alpha_A+q rho_QA has logarithmic Dmax domination, the inherited small marginal score deficit, and I(Q:A)<=q I(Q:A)_rho by joint convexity. It is a comparison state, not free operational creation of correlation.
4. A21.3's **actual Pauli, actual complete-singlet** obstruction is valid. For an exact local optimizer alpha, its Schmidt purification tau in A_n tensor A_n has the same marginals alpha. The mixture beta=(1-q)alpha tensor alpha+q tau keeps those optimizing marginals exactly. Convexity gives I_beta<=2qS(alpha); the signed score identity and local DPI give score deviation in [-I_beta,3I_beta]. Domination gives Dmax<=log(1/q), while

\[
\operatorname{Tr}\tau[\log\beta-\log(\alpha\otimes\alpha)]
=2S(\alpha)-D(\tau\Vert\beta)
\ge2S(\alpha)-\log(1/q).
\]

The low-noise estimate a_n>=57n/256 for n divisible by4, p<=1/1024, follows from the true four-spin singlet input and the true Pauli environment. Thus S(alpha)>=a_n. For n>=256, log(n+1)/n<=9/256, giving 87n/256>=n/4 for the cross term. All steps use actual domains and certified optimizing marginals, not a guessed optimizer.

5. The quantifier caveat in A21.3 is essential and correct: the tested tau is pure, so its joint score is zero and its deficit is extensive in that low-noise range. Beta is near the product benchmark 2a_n, while its gap to b_n can still contain the unknown G_n. This does not refute a bridge restricted to actual joint near optimizers.

6. A21.4's one-root score ledger follows by conditional expectation telescoping and the inherited exact per-state stopped-cost formula C=kappa-F. In the joint tree each k step comprises two sequential actual deletions, so its common background is 2kappa. The resulting signed scale identity retains the terminal local deficit. No bound on that endpoint deficit follows from the input-tree Dmax/KL budget alone, and no changing-length noisy-channel divergence is being silently telescoped.

7. The new external-regret transfer A21.19-A21.23 passes. For beta_h=q_h rho_h+(1-q_h)eta_h, the exact binary Holevo correction is at most h_2(q_h), so q_h d_h(rho_h)<=d_h(beta_h)+h_2(q_h). Complete positivity gives q_h=qP_h/R_h<=1. Multiplying by R_h/q and using sum R_h q_h=q proves the stated comparator-path expectation bound by entropy concavity. For exact optimizing endpoint beta_h with supp rho_h contained in supp beta_h, beta_h is interior to its support face. Both positive and negative sufficiently small trace-zero variations in that face are legal, so the score gradient vanishes; the exact entropy expansion gives d_h(rho_h)=2D_B-D_A-2D_E<=D_A. Tree DPI then bounds the endpoint average once. The arbitrary-test eigenvector soft-mixture example has comparator deficit between q a_n-h_2(q) and q a_n+3h_2(q), while the test deficit is a_n. It correctly shows that inverse-q amplification cannot generally be discarded; it is not a reachable-nearoptimizer counterexample. The sufficient physical comparator property is its own weighted endpoint regret o(q_n n), not merely a small root deficit.

No actual effective gain-tail conclusion follows from A21 alone. The precise remaining burden is an actual physical comparison of the signed conditional noise credits and the endpoint lawful local reoptimization deficit for a joint-nearoptimal reachable family.

### Final independent scope audit: root complement geometry and B hard parity

Root's COMPLEMENT_GEOMETRY.md R21.1-R21.23 passes direct algebraic audit. With T_(b,a),i=conjugate(K_i(b,a)), the complement is T^dag(I_B tensor X)T and Tr_B TT^dag=I_A. Invertible T therefore preserves the entire positivity order, including arbitrary references, and exactly preserves Dmax. Substitution of the inverse complement state proves the RLD identity. For the heralded recovery SDP, the rank-one Choi matrix of q id forces every R_l M_b to be scalar times identity; the stated trace-nonincreasing congruence condition is equivalent to Z_B tensor I_A<=TT^dag. It is the positive-state replacer weight alpha_+, rather than the quasi-state variant. The unitary U in R21.19 proves every continuous maximal-g congruence identity; the preparation-channel proof of BS>=Umegaki and the gap identity are sound. Recovery success has probability q for every input operator, so its flag is independent of R; this validates I(R:E)>=2qS with a complete flagged success/failure channel. None of these statements is deterministic recovery or a useful uniform Umegaki contraction. The all-replacement lower q>=(4p/3)^n remains exponentially weak.

B's HARD_PARITY.md also passes. The optimizer support is a legitimate differentiable face, and all supported variations have fixed Bob/environment supports; therefore the stated gradient is scalar on that face. The moving marginal term in the hard parity entropy formula is kept until that stationarity is used, rather than incorrectly assuming fixed marginals. In the actual replacement branch the nontraceless alpha Z contributes z I/d, yielding q<=1-c(1-z^2); omitting z would be wrong. Tensor expansion gives precisely (q^k-z^(2k))/(1+z^k)^2, and the scalar Jensen inequality \(D\le\log_2(1+\chi^2)\) supplies the Umegaki upper bound. The even k_* rounding ensures u^k<=1/16, and the integer inequality 17^6<2*16^6 proves the strict gain exceeds one half. The eigenvalue-entropy scalar inverse and greedy two-bin partition also correctly make k_0 independent of the unknown optimizer spectrum when a positive score L is certified. This establishes a legal constant increase over repeated-module score and a strictly positive finite-block gap lower bound. It does not assert G_m>0 or an upper bound on any optimized gain tail.

## Reproducibility and status

Run:

    python research_round21/audit/verify_erasure_singlet.py
    python research_round21/audit/verify_scalar_delay.py
    python research_round21/audit/verify_density_curvature.py

The first script checks the whole A4 isometry, all one-site compressed Pauli operators, total spin, all six pair-projector matrices, exact local global-optimality coefficient, the exact rational joint lower bound, and a certified rational parameter interval. The second certifies the fixed interior signs by rational logarithm bounds and the delayed-ramp arithmetic; its all-order measure and all-block statements rely on the analytic proof, not finite sampling. Floating point numbers in the JSON files are explicitly diagnostic.

Root independently checked all 256 pairs of four-spin erasure flags via Schmidt entropy with the full reference, obtaining I_J approximately 1.508518941463105 and t_J approximately 0.01703788292621, and checked eight arbitrary mixed local inputs to floating-point error below 4.5e-16. Its separate root/verify_erasure_independent.py is a convention and formula audit, not a substitute for D21.19's exact rational proof.

Actual target: T_G(n,p)<=epsilon_G(n,p) with all constants and onset explicit remains **OPEN**. The new actual positive theorem is D21.1; the sharp repaired finite-block method boundary is D21.2; the narrower all-scale scalar nonuniformity theorem is D21.3. The most useful next physical task is a **joint compatibility theorem across actual Pauli bath cuts and lawful external optimizer transport**, beyond individual scalar response realizability.


\clearpage

# R21: 完整环境的序结构、二次度量与有标记恢复

本节是有限维信道的直接代数推导，不以任何未知容量、优化器正则性或泄漏收敛速度为前提。它用于排除过强的度量收缩桥梁，不能替代所需的 Umegaki 熵与带符号优化比较。所有对数为二进制。

## R21.1 满 Choi 秩的补信道是完全序嵌入

设 $\Phi:\mathcal B(A)\to\mathcal B(B)$ 是 CPTP，$r=\dim A$、$d=\dim B$。采用不归一化 Choi 矩阵及输出在前的向量化约定：

\[
J_\Phi=\sum_{a,a'}\Phi(|a\rangle\langle a'|)\otimes|a\rangle\langle a'|.
\tag{R21.1}
\]

假设 $J_\Phi>0$。选择最小 Kraus 族 $K_i:A\to B$，$i=1,\ldots,dr$，并定义方阵

\[
T_{(b,a),i}=\overline{(K_i)_{b,a}}.
\tag{R21.2}
\]

满 Choi 秩等价于 $T$ 可逆。真补信道在这一环境基中为

\[
\begin{aligned}
[\Phi^c(X)]_{ij}
&=\operatorname{Tr}(K_iXK_j^\dagger)\\
&=\sum_{b,a,a'}(K_i)_{ba}X_{aa'}\overline{(K_j)_{ba'}}\\
&=[T^\dagger(I_B\otimes X)T]_{ij}.
\end{aligned}
\tag{R21.3}
\]

注意 $TT^\dagger=\overline{J_\Phi}$，且迹保持给出

\[
\operatorname{Tr}_B(TT^\dagger)=I_A.
\tag{R21.4}
\]

因此，对所有 Hermitian $X$，可逆合同变换及 $I_B\otimes X$ 的谱意味着

\[
\Phi^c(X)\succeq0\quad\Longleftrightarrow\quad X\succeq0.
\tag{R21.5}
\]

同一证明可张量任意有限维参考 $R$，仅需重排 $R,B,A$ 次序。因此是完全序嵌入；它不声称逆映射在整个环境矩阵代数上迹保持。

由 max 相对熵的序定义（允许值 $+\infty$）立即得到

\[
\boxed{D_{\max}(\Phi^c(\rho)\Vert\Phi^c(\sigma))
=D_{\max}(\rho\Vert\sigma).}
\tag{R21.6}
\]

这一等式也对 $\mathrm{id}_R\otimes\Phi^c$ 成立，且允许奇异输入态；奇异态无需连续性假设，因为正性序完全等价。

## R21.2 完整环境保留 RLD 二次型

对 $\sigma>0$ 及 Hermitian $\delta$，由 (R21.3) 可得

\[
[\Phi^c(\sigma)]^{-1}
=T^{-1}(I_B\otimes\sigma^{-1})T^{-\dagger}.
\tag{R21.7}
\]

代入并循环移动迹，

\[
\begin{aligned}
\operatorname{Tr}\bigl[\Phi^c(\delta)[\Phi^c(\sigma)]^{-1}\Phi^c(\delta)\bigr]
&=\operatorname{Tr}\bigl[T^\dagger(I_B\otimes\delta\sigma^{-1}\delta)T\bigr]\\
&=\operatorname{Tr}\bigl[(\operatorname{Tr}_BTT^\dagger)\delta\sigma^{-1}\delta\bigr]\\
&=\boxed{\operatorname{Tr}(\delta\sigma^{-1}\delta)}.
\end{aligned}
\tag{R21.8}
\]

特别地，取 $\delta=\rho-\sigma$，RLD $\chi^2$ 散度精确保留；同样对完整参考系统成立。本节的二次型定义没有文献中某些度量约定的 $1/2$ 系数。

这**不等于** Umegaki 相对熵保留，也不等于无条件确定性可恢复。RLD 是端点度量；Gao-Li-Marvian-Rouzé, arXiv:2302.02341, Remark 4.8 明确区分了 regular 度量与 RLD 的可恢复性结论。本节直接证明所用等式，不借用不适用的等号恢复定理。

## R21.3 有标记完美恢复的精确 SDP

定义 $q_*(\Phi^c)$ 为所有完全正、迹不增加映射 $\mathcal R:E\to A$ 中满足

\[
\mathcal R\circ\Phi^c=q\,\mathrm{id}_A
\tag{R21.9}
\]

的最大 $q$。它是一个输入态无关的成功概率；失败分支不要求恢复。

补信道的一组 Kraus 算子为 $M_b=T^\dagger(|b\rangle\otimes I_A)$。设 $R_l$ 为恢复映射的 Kraus 算子。因 $q\,\mathrm{id}$ 的 Choi 矩阵秩为一，对每个 $l,b$ 必有

\[
R_lM_b=c_{lb}I_A.
\tag{R21.10}
\]

这是因为正半定秩一矩阵的任意正半定秩一分解，各向量都位于同一直线。于是存在行向量 $\langle v_l|$ 使

\[
R_lT^\dagger=\langle v_l|_B\otimes I_A,
\qquad
q=\sum_{l,b}|c_{lb}|^2=\operatorname{Tr}Z_B,
\quad
Z_B=\sum_l|v_l\rangle\langle v_l|\succeq0.
\tag{R21.11}
\]

迹不增加条件等价于

\[
\sum_lR_l^\dagger R_l
=T^{-1}(Z_B\otimes I_A)T^{-\dagger}\preceq I_E
\quad\Longleftrightarrow\quad Z_B\otimes I_A\preceq TT^\dagger.
\tag{R21.12}
\]

反过来，任意可行 $Z_B$ 分解成上述向量即可构造恢复映射。因此

\[
\boxed{q_*(\Phi^c)=\max_{Z_B\succeq0}\{\operatorname{Tr}Z_B:
Z_B\otimes I_A\preceq\overline{J_\Phi}\}.}
\tag{R21.13}
\]

对不等式取复共轭，置 $W_B=\overline Z_B$：

\[
q_*(\Phi^c)=\max_{W_B\succeq0}\{\operatorname{Tr}W_B:
W_B\otimes I_A\preceq J_\Phi\}.
\tag{R21.14}
\]

它恰是 $\Phi$ 中最大**正态 replacer 子信道权重**：$\Phi=q\mathcal R_\omega+(1-q)\Psi$，$\omega\succeq0$、$\operatorname{Tr}\omega=1$，$\Psi$ CPTP。与 George-Hirche-Nuradha-Wilde, arXiv:2503.22823 式 (3.25) 的 $\alpha_+$ 一致。该文主要的 $\alpha$ 允许 Hermitian quasi-state，**不可**将二者混同，也不在这里借用 $\alpha$ 的全部张量化性质。

式 (R21.14) 的最大值存在：可行集闭且 $0\le\operatorname{Tr}W\le1$。满 Choi 秩给出严格正的可行 $W$。

## R21.4 对实际 $K_{n,p}$ 的适用与限制

令 $c=(4p/3)^n$，$0<p<3/4$。单 qubit 分解为

\[
\mathcal N_p=\eta_p\,\mathrm{id}+(1-\eta_p)\mathcal R_{I_2/2},
\quad \eta_p=1-4p/3.
\tag{R21.15}
\]

张量积中所有位置都选择 replacer 的分支给出

\[
K_{n,p}=c\,\mathcal R_{I_{2^n}/2^n}+(1-c)\Psi_{n,p},
\quad
J_{K_{n,p}}\succeq(c/2^n)I_{B_n}\otimes I_{A_n}>0.
\tag{R21.16}
\]

故上述完全 $D_{\max}$ 保留及 RLD 保留对实际完整 singlet 输入与真实全环境均成立，且

\[
q_*(K_{n,p}^c)\ge(4p/3)^n>0.
\tag{R21.17}
\]

实际 Pauli Stinespring 环境可以比最小环境大；二者通过固定支持等距嵌入相连。因而结论不丢弃噪声路径、重数或参考相干。只是在不影响散度的固定公共支持上写出可逆 $T$。

概率下界指数小，不能用于产生需要的次线性泄漏下界。恰恰相反，(R21.6)-(R21.8) 表明：不能把完整环境替换成带统一严格收缩系数的 $D_{\max}$ 或 RLD 近似。在近无噪声情形，极少的环境分支足以保存极端序信息，Umegaki 熵却对分支权重进行平均。最终 $G_n$ 仍需要这种**加权平均与局部重新优化共同约束**，本节未证明其累计上界。

## R21.5 maximal 散度与 Umegaki 缺口的精确区分

为说明二次型不是孤立巧合，令 $g$ 在相关有限谱上连续，并定义 maximal 透视量

\[
\widehat D_g(\rho\Vert\sigma)
=\operatorname{Tr}\sigma\,g(\sigma^{-1/2}\rho\sigma^{-1/2}),\qquad \sigma>0.
\tag{R21.18}
\]

令 $\sigma_E=\Phi^c(\sigma)$ 及
$U=(I_B\otimes\sqrt\sigma)T\sigma_E^{-1/2}$。由 (R21.3)，$U^\dagger U=I$，方阵可逆性又给出 $UU^\dagger=I$。因此

\[
\sigma_E^{-1/2}\Phi^c(\rho)\sigma_E^{-1/2}
=U^\dagger(I_B\otimes\sigma^{-1/2}\rho\sigma^{-1/2})U.
\tag{R21.19}
\]

用函数演算及 (R21.4) 取加权迹：

\[
\begin{aligned}
\widehat D_g(\Phi^c\rho\Vert\Phi^c\sigma)
&=\operatorname{Tr}\big[(I\otimes\sqrt\sigma)TT^\dagger(I\otimes\sqrt\sigma)
(I\otimes g(\sigma^{-1/2}\rho\sigma^{-1/2}))\big]\\
&=\widehat D_g(\rho\Vert\sigma).
\end{aligned}
\tag{R21.20}
\]

同样可保留任意参考。一般 maximal 散度等号与二次等号之间的关系已见 Hiai-Mosonyi, arXiv:1604.03089, Theorem 3.34；本处是满 Choi 秩补信道的直接实现与适用性核验，不作一般散度理论的优先性声明。

特别取 $g(x)=x\log_2x$（$g(0)=0$），记相应 Belavkin-Staszewski 量为 $\widehat D_{\rm BS}$。它大于等于 Umegaki $D$，这一点也有直接证明：设 $X=\sigma^{-1/2}\rho\sigma^{-1/2}=\sum_jx_jP_j$，令 $q_j=\operatorname{Tr}\sigma P_j$、$p_j=x_jq_j$。将经典标签 $j$ 制备为 $\sigma^{1/2}P_j\sigma^{1/2}/q_j$，同一 CPTP 映射分别把 $p,q$ 送到 $\rho,\sigma$。DPI 给出

\[
D(\rho\Vert\sigma)\le D(p\Vert q)=\sum_jq_jx_j\log_2x_j
=\widehat D_{\rm BS}(\rho\Vert\sigma).
\tag{R21.21}
\]

记 $\mathfrak a(\rho,\sigma)=\widehat D_{\rm BS}(\rho\Vert\sigma)-D(\rho\Vert\sigma)\ge0$，则

\[
\boxed{D(\rho\Vert\sigma)-D(\Phi^c\rho\Vert\Phi^c\sigma)
=\mathfrak a(\Phi^c\rho,\Phi^c\sigma)-\mathfrak a(\rho,\sigma).}
\tag{R21.22}
\]

这是实际环境中 Umegaki 收缩与端点度量不收缩如何共存的精确字典。它没有给出右侧的维数无关界，更不等于 $G_n$ 的上界；其价值在于排除将两种几何混用。

## R21.6 稀有恢复分支给出的泄漏下界很弱

将成功恢复映射补成带成功/失败标记的 CPTP 映射。对 $RA$ 的全纯化，成功标记的概率为输入无关的 $q$，成功时恢复完整 $RA$；失败标记的参考边缘也仍为 $\rho_R$。互信息的 flagged 分解及 DPI 因而给出

\[
I(R:E)\ge q\,I(R:A)=2qS(\rho)\ge2(4p/3)^nS(\rho).
\tag{R21.23}
\]

它严格排除混态的零泄漏，但随块长指数退化，不能支撑所需的有效尾界。沿用本项目 $R=Q$ 的操作归约，普通 coherent-information 可达性已给出
$R\ge I_c(\rho,K_{n,p})/n=[t_K(\rho)+I(R:E)]/n$。
因此有限块正得分不可能精确达到最终正容量，这一定性判断不应被包装成新的容量公式。B21 的硬 parity 证明提供了更具体的事实：完全在同一个 $t$ 优化问题内部，即可用显式有限块扩张获得常数严格增益。

## 证书边界

配套脚本使用实际 $K_{4,p}$ 的最小环境及一个额外参考 qubit，核验完全序散度、RLD、heralded 恢复与迹不增加。数值核验仅检验实现约定和固定实例；所有维数、所有 $p$ 的断言由以上代数证明。


\clearpage

# Root independent audit and finite-verification boundary

This record distinguishes analytic checks from numerical implementation diagnostics. The actual effective gain tail remains OPEN.

## Analytic cross-checks

- A21.1: verified direct-sum logarithms and cancellation on a common instrument tree. The budget cannot be reused for each changing-length physical noise channel. A21.19-23: verified the inverse-q weighting, Holevo sign, and endpoint support-face stationarity; they do not construct the missing comparator.
- B21.1-23: independently derived the exact parity entropy/correlation identities, supported inverse-state metric contraction from a replacer branch, and the noncommuting entropy-versus-chi-square bound. Verified the absence of any inference from a specified flat module to a global optimizer.
- B21.47-67: independently checked the moved marginal, input entropy expansion, fixed-support derivative, exact KKT cancellation, nontraceless replacement contribution, chi-square normalization and constant repetition rounding. The general mixed-state gradient bound follows from order domination and weighted output entropies. Positive finite gap does not prove G_m>0.
- C21.9: read Gao-Rouze primary Prop.7.3/Example7.4 and checked the random-transposition normalization. Rechecked the signed entropy identity and the 8/n dyadic boundary. The separate positive entropy productions are not bounded by their relative difference.
- C low-noise fallback: read both original approximate-degradability sources and checked the polynomial cancellation, error convention and conditional-entropy concavity argument. The result is an application of existing capacity theory and has a nonzero fixed-p residual.
- D21.1: checked the negative-x sign change, continuous density, two probability curvature measures, mean-zero condition and variation bound. This is a stronger actual scalar constraint, not an optimizer comparison.
- D21.2: checked the all-input local erasure formula from complete-singlet one-erasure correction and pair rank-one measurements, plus the trine joint formula. It is a different global channel. D21.3 omits actual realization and fails the new curvature constraint; its scope remains explicitly weaker.
- R21.1-23 received independent A and D audits, both PASS. No deterministic recovery or Umegaki isometry is asserted.

## Independent actual calculations

The root verifier uses a separate physical Pauli-channel implementation and exact spin decomposition, rather than calling agent B's formulas to construct outputs.

1. `verify_complement.py`: four actual K4 noise values, minimal complete bath, extra quantum reference. Complete Dmax and RLD equalities, Kraus convention, heralded recovery and trace-nonincreasing condition pass. Largest observed Dmax residual is about3.1e-12; the analytic theorem is all-dimensional.
2. `verify_parity_full_reference.py`: actual sixteen-spin input, rank-four full reference, all81 spin sectors, all multiplicities retained. All one-module reference marginals are exactly product analytically; diagnostics are below8e-17. Full score and chi-square identities match the independent weighted Gram calculation. No global finite optimizer is certified.
3. `verify_erasure_independent.py`: a different flagged-erasure channel, same complete A4. Enumerates all256 two-module erasure flags using full-reference Schmidt entropies. Joint MI1.508518941463105 agrees with analytic1.508518941463106. Joint legal score0.01703788292621; D's exact rational certificate supplies the rigorous lower bound. Eight arbitrary mixed local states verify the all-state local formula to below4.5e-16.

## An additional independent soft perturbation check

The hard-parity theorem also has a weaker same-marginal corroboration. For any mixed alpha, choose a spectral projector Lambda with u=Tr(alpha Lambda) in(0,1), C=Lambda-uP and X=alpha C. Then v=Tr(alpha C^2)=u(1-u)>0. For k>=2,

\[
\tau_k=\alpha^{\otimes k}+\tfrac12X^{\otimes k}\succeq\tfrac12\alpha^{\otimes k},
\qquad (\tau_k)_i=\alpha.
\]

The scalar inequality (1+x)ln(1+x)-x>=x^2/3 for |x|<=1/2 gives

\[
C_A=D(\tau_k\|\alpha^{\otimes k})\ge v^k/(12\ln2).
\]

The actual replacement coefficient c gives chi-square_B<=(1/4)[(1-c)v]^k and C_B<=chi-square_B/ln2. Thus

\[
t(\tau_k)-kt(\alpha)=C_A-2C_B+2C_E
\ge\frac{v^k}{4\ln2}\left[\frac13-2(1-c)^k\right].
\]

For large finite k this is strictly positive. B independently audited these constants. The hard-parity theorem is stronger: its gain approaches at least one and it has an explicit constant-gain length at an optimizer. Neither construction supplies an effective upper tail.


# A21 independent cross-audit

Date: 2026-10-22. This record concerns analytic verification, not a numerical capacity certificate.

## Incoming independent audit of A

Agent D independently checked the whole-tree direct-sum relative-entropy identity, first-crossing antichain proof for the time-uniform Dmax bound, and its fractional moment. D confirmed that no changing-length noisy-channel-prefix telescope is silently assumed.

D also checked A21.3: both comparator marginals are exactly optimizing local inputs; the score correction lies between minus one and three times the input mutual information; the refactorization logarithm identity is exact; and the actual low-noise singlet lower bound implies the displayed linear cross term. For n>=256, the constants give 87n/256>=n/4. The test input is pure and not jointly nearoptimal. The comparison input is near 2a_n, not certified near b_n. These limitations are part of the result.

## Outgoing analytic audit of C

Independently read `research_round21/scale/PROOFS.md` and checked the following deductions.

1. The canonical entropy formula is t(rho)-t(omega)=D_A+2D_E-2D_B. Data processing bounds this between -D_A and 3D_A. The resulting optimizer shuffle-loss comparison has absolute remainder at most 8 log_2(d_n) exp[-t/(n-1)]. No monotonicity of the signed score is inferred from separate entropy contractions.
2. The mixing time t_n=(n-1) ln n leaves remainder at most 8 per block, hence the dyadic sum of these remainders is at most 8/n. This is a regularization identity with an explicit boundary, not a bound on the unknown relative-loss sum.
3. The all-optimizer extensive-loss proof uses I(R:B^m)<=m[2-h_4(p)]. The one-use objective is concave as S(B)+S(B|E), Pauli averaging gives the maximally mixed input, and the standard conditional-information chain bounds the product-channel objective. For p>=1/8 and p<1/4, h_4(p)>5/8; the exact check 7^7<2^20 proves the endpoint inequality. The stated even-n>=1024 constants pass. It follows that individual local/joint shuffle losses can be extensive, although their difference is the target.

## Primary-source normalization check for C's imported cMLSI

Li Gao and Cambyse Rouze, *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146v3, primary full PDF:

https://arxiv.org/pdf/2102.04146

Actually checked Eq. (2), Proposition 7.3 and Example 7.4, including their generator normalization. Their entropy-decay convention is exp(-alpha t), without an extra factor of two. Example 7.4 uses

\[
L^{RT}=\frac12\sum_{i\ne j}(\operatorname{Ad}_{S_{ij}}-\mathrm{id})
 =\sum_{i<j}(\operatorname{Ad}_{S_{ij}}-\mathrm{id}),
\]

and supplies complete MLSI at least n/2. C's normalized generator divides this by binom(n,2), giving at least 1/(n-1), exactly as used. Proposition 7.3 transfers the group inequality through an arbitrary unitary representation, with an untouched quantum memory. Thus restriction to the irreducible complete singlet representation does not require the full tensor power to contain every group irreducible representation. The complete inequality tensorizes as required for two independent block shuffles.

The primary-source normalization and all preceding algebra pass. This audit does not supply the missing signed entropy-production comparison or external reoptimization estimate.

## Outgoing independent audit of B hard-parity amplification

Read `research_round21/kernel/HARD_PARITY.md`, B21.47-B21.64. The entire proof passes independently. In particular:

- The hard parity projector is normalized by 1+z^k; its single-module marginal moves by the stated delta_k. The input entropy identity retains the correct positive k Tr delta log(alpha) correction.
- Exact face stationarity is valid on the optimizer support, including for a singular ambient whole-bath state, because all supported perturbations remain dominated above and below by alpha and their output supports are fixed.
- The actual replacement component of K(alpha Z) is cz I/d, since alpha Z need not be traceless. Keeping it gives the correct bound q<=1-c(1-z^2)<1. The exact noncommuting Bob chi-square is (q^k-z^(2k))/(1+z^k)^2.
- The explicit even repetition length makes |z|^k and q^k at most 1/16; 17^6<2 times 16^6 gives strict gain greater than 1/2. The legal module-product singlet embedding and strict finite-size rate gap follow.
- The optional entropy-envelope inverse and greedy two-bin eigenvalue partition correctly remove the unknown optimizing spectrum from the sufficient repetition count, provided a certified positive score lower bound L is given.

The proof does not imply G_m>0 at k=2 or an effective upper gain tail. Qualitative nonattainment of positive regularized rate at finite block length also follows by other known capacity arguments; the valuable explicit content here is a legal same-score parity amplifier.

## Outgoing independent audit of C low-noise fallback

Read `research_round21/scale/LOW_NOISE_FALLBACK.md`, especially F5-F13 and the later preferred F13a-F13d. Reexpanded the degrading-error polynomial directly: its coefficients, positivity lower bound 44/9, rationalization bound 16p^(5/2)/3, and the final 12p^2 constant for p<=1/64 are correct. The rank-one trace/Pauli functional diamond estimates and all Holevo signs pass.

Primary sources independently opened and checked:

- Leditzky, Leung and Smith, arXiv:1705.04335v3, Theorem 6: the displayed four-dimensional-environment capacity error uses the full diamond-distance parameter, with its required half-distance entropy arguments. https://arxiv.org/pdf/1705.04335
- Sutter, Scholz, Winter and Renner, arXiv:1412.0980v3, Eq. (5), Lemma 3.3 and Theorem 3.4(ii): the preferred U_M is a concave conditional-entropy optimization. Pauli invariance gives its optimizer I/2, hence U_M=1-H_4(s), and the remaining error is C_0(e)=2e+(1+e/2)h_2(e/(2+e)). https://arxiv.org/pdf/1412.0980

The specialization is valid but does not solve the fixed-positive-noise tail. Its elementary finite-singlet lower benchmark retains an H_4(p) residual. An O(p^2 log(1/p)) residual with explicit finite n requires the separately stated effective hashing/singlet achievability input.


# A21 independent audit of the root full-Choi complement theorem

Date: 2026-10-22. All assertions sent by the root pass with the conventions below. These metric equalities do not assert standard Umegaki relative-entropy preservation or an effective G tail.

## Complement congruence

Let Phi:A_r -> B_d be CPTP with full unnormalized Choi rank dr. Use minimal linearly independent Kraus matrices K_i, i=1,...,dr, and the B tensor A ordering. Set T_(b,a),i=overline(K_i[b,a]). Then T is square invertible and H=TT^dagger=overline(J_Phi). Direct multiplication gives

\[
[T^\dagger(I_B\otimes\rho)T]_{ij}
 =\sum_{b,a,c}K_i[b,a]\rho_{ac}\overline{K_j[b,c]}
 =\operatorname{Tr}K_i\rho K_j^\dagger
 =[\Phi^c(\rho)]_{ij}.
\]

Trace preservation gives Tr_B H=I_A. Invertible congruence reflects positive order, so, for every lambda>=0 and any PSD rho,sigma,

\[
\Phi^c(\rho)\le\lambda\Phi^c(\sigma)
 \Longleftrightarrow\rho\le\lambda\sigma.
\]

Thus Dmax is preserved, including its infinite-value support cases. This remains valid for the true nonminimal bath after identifying its fixed support isometrically with the minimal bath.

## Quadratic/RLD equality

For sigma>0 and Hermitian delta,

\[
[\Phi^c(\sigma)]^{-1}=T^{-1}(I_B\otimes\sigma^{-1})(T^\dagger)^{-1}.
\]

Consequently

\[
\begin{aligned}
 \operatorname{Tr}\Phi^c(\delta)[\Phi^c(\sigma)]^{-1}\Phi^c(\delta)
 &=\operatorname{Tr}T^\dagger(I_B\otimes\delta\sigma^{-1}\delta)T\\
 &=\operatorname{Tr}\delta\sigma^{-1}\delta\,\operatorname{Tr}_B H
 =\operatorname{Tr}\delta\sigma^{-1}\delta.
 \end{aligned}
\]

No commutativity of sigma and delta is assumed.

## Maximal f-divergence extension

Set X=sigma^{-1/2}rho sigma^{-1/2}, Y=Phi^c(sigma), and

\[
U=(I_B\otimes\sigma^{1/2})T Y^{-1/2}.
\]

Then U is square unitary and

\[
Y^{-1/2}\Phi^c(\rho)Y^{-1/2}=U^\dagger(I_B\otimes X)U.
\]

Functional calculus and cyclic trace therefore yield

\[
\begin{aligned}
 \operatorname{Tr}Y f(Y^{-1/2}\Phi^c(\rho)Y^{-1/2})
 &=\operatorname{Tr}(I_B\otimes\sigma^{1/2})H(I_B\otimes\sigma^{1/2})(I_B\otimes f(X))\\
 &=\operatorname{Tr}\sigma f(X).
 \end{aligned}
\]

In particular every maximal operator-convex f-divergence is preserved. Primary context actually checked: Hiai and Mosonyi, arXiv:1604.03089v4, Theorem 3.34 and Section 4.2/Example 4.8. The quadratic/maximal-f equivalence is established general structure and does not imply CPTP reversibility. Full PDF: https://arxiv.org/pdf/1604.03089 .

## Exact BS-Umegaki gap identity and its domain

For rho>=0 and sigma>0 on the input A_r, define the Belavkin-Staszewski maximal divergence by f(t)=t log_2(t), with 0 log 0=0:
\[
\widehat D(\rho\|\sigma)
 =\operatorname{Tr}\sigma f(\sigma^{-1/2}\rho\sigma^{-1/2}),
 \qquad \mathfrak A(\rho,\sigma)=\widehat D(\rho\|\sigma)-D(\rho\|\sigma)\ge0.
\]
All quantities are finite because sigma is strictly positive; rho may be singular. The complement Y=Phi^c(sigma) is strictly positive on the minimal bath. With a nonminimal true bath, all logarithms and inverse functions are restricted to its fixed output support. Exact maximal-divergence preservation gives the algebraic identity
\[
\boxed{
 D(\rho\|\sigma)-D(\Phi^c\rho\|\Phi^c\sigma)
 =\mathfrak A(\Phi^c\rho,\Phi^c\sigma)-\mathfrak A(\rho,\sigma).
 }
\]
The left side is the ordinary Umegaki DPI defect and is nonnegative. Thus it equals growth of the BS-Umegaki gap, rather than contraction of a maximal-f metric. This identity follows from the already proved preservation and makes no priority claim or quantitative estimate. It does not assert that a small input gap controls the output gap; commuting inputs can yield noncommuting bath outputs. It supplies no bound on the signed local/joint score response or G tail by itself.

There is a precise extension to singular sigma whenever supp(rho)<=C=supp(sigma). Restrict the input to C. The Choi matrix of the restricted Phi is a compression of the strictly positive J_Phi and is therefore strictly positive on B tensor C. Its rank is d times dim(C), and the same congruence proof applies in its minimal bath, isometrically identified with the fixed support of Phi^c(sigma). Thus the finite gap identity extends by this support restriction. All inverse/logarithm functions are then support-restricted; an unrestricted ambient inverse is not used. If rho is not supported in C, the finite difference of infinite divergences is not defined and this gap identity is not asserted.

## Heralded recovery SDP and the conjugation convention

The complement Kraus matrices are M_b=T^dagger(|b> tensor I_A). If a TNI CP recovery R has Kraus R_l and R Phi^c=q id_A, the composed map has Choi rank one. Thus every composed Kraus is scalar identity:

\[
R_\ell M_b=c_{\ell b}I_A,\qquad
 R_\ell T^\dagger=\langle v_\ell|_B\otimes I_A,
 \qquad\overline{v_\ell[b]}=c_{\ell b}.
\]

Hence R_l=(<v_l| tensor I)(T^dagger)^{-1}, and q=Tr Z, where Z=sum_l |v_l><v_l|. The TNI condition is, by multiplying by T and T^dagger, exactly Z tensor I_A<=TT^dagger. Conversely a spectral decomposition of any feasible Z constructs such recovery Kraus. Therefore

\[
q_* =\max\{\operatorname{Tr}Z:Z\ge0,\ Z\otimes I_A\le TT^\dagger\}.
\]

Partial trace implies Tr Z<=1 and compactness implies attainment. Since TT^dagger=overline(J_Phi), conjugation identifies this with the largest CP replacer subchannel rho -> Tr(rho) overline(Z) of Phi. This verifies the basis-dependent conjugation exactly.

## Actual complete-singlet channel

For 0<p<=3/4, N_p=(1-4p/3)id+(4p/3)D with D(X)=Tr(X)I_2/2. Retaining the all-replacement branch in the n-fold product proves

\[
K_{n,p}\ge_{CP}c\,\operatorname{Tr}(\cdot)I_B/2^n,
 \qquad c=(4p/3)^n>0.
\]

Thus J_K>=c I_B/2^n tensor I_(A_n)>0 for any physical singlet embedding, and q_*>=c. This covers all p in (0,1/4). The full-Choi premise fails at p=0; the displayed exponential success bound alone gives no useful capacity rate estimate.


# C21 independent cross-audits

## A / selection branch

Read `research_round21/selection/PROOFS.md` in full, including new A21.8a-c, A21.13-16, and the one-root score ledger.

- **PASS: whole-tree DPI budget.** The exact direct-sum relative-entropy identity at each flagged channel, weighted by the original `rho` path probabilities, cancels every internal divergence once. A countable stopped instrument requires retaining unresolved branches on finite truncations; A correctly states an inequality without asserting an unjustified infinite-tree equality.
- **PASS: depth-free rare-history domination.** From `P_h rho_h <= 2^L R_h beta_h`, conditional `D_max` exceeds `L+t` only if `P_h<2^{-t} R_h`. The first-hit prefixes form an antichain of total `R` probability at most 1. This proves the stated maximal tail, expectation bound `L+log_2 e`, and fractional exponential moment `1/(1-gamma)` without a union bound or classicalization of the quantum states.
- **PASS: correlated soft lift.** Common `Q` marginals make joint convexity give `I(Q:A)_betahat <= q I(Q:A)_rho`; domination remains logarithmic. This is a comparison state, not a free operational correlation resource.
- **PASS: actual product-refactorization obstruction.** The Schmidt purification has exactly the optimizing marginals. Its mixture with their product has mutual information at most `2q S(alpha)` and actual score within `6qn` of the product benchmark. The cross term is exactly `2S(alpha)-D(tau||beta)` and hence has the stated lower bound. The theorem correctly excludes any claim that the pure test is a joint near optimizer.
- **PASS: explicit parameter/onset constants.** At `p<=1/1024`, `H_4(p)<14/1024` yields the legal four-spin score `>57/64`; tensoring gives `a_n>=57n/256`. The `n>=256`, `4|n` threshold follows from `log_2 257<9` and monotonicity of `log(n+1)/n`; the final `87n/256>=n/4` bound is valid.
- **PASS with wording clarification requested: one-root ledger.** Its scalar telescoping signs are correct. For transparent cancellation, write local `C_k^L=kappa_k-F_k^L` and joint `C_k^J=2kappa_k-F_k^J`; the current phrase “each ... kappa minus credit” could otherwise obscure the factor of two.

This audit does not turn the input-tree budget into a repeated physical noisy-readout budget, and does not bound terminal score deficits. A correctly marks those implications open.

## B / kernel branch

Read `research_round21/kernel/PROOFS.md` B21.1-B21.7. The following audit is independent analytic checking, distinct from B's own exact finite verifier.

- **PASS: stabilizer normalization and full reference.** For `k in 4N`, multiplying the Hermitian logical Pauli tensors introduces only fourth powers of Pauli phases, so the `r^2` summands form the intended stabilizer group. Its normalized projector has rank `r^(k-2)`, input entropy deficit `2log r`, and single-module compression `(Tr O/r)Pi`. The last identity implies decoupling of the entire module from every full purifier, not only from a measured reference.
- **PASS: entropy score/leak identities.** Since every module marginal is the declared flat input, the input and output total correlations give exactly `t_code=k t_module+Delta+2(C_E-C_B)` and `ell_code=k ell_module-Delta+C_B-C_E`. Data processing bounds each output total correlation by `Delta`; all stated score/leak intervals follow with the correct signs.
- **PASS: weighted metric and factors.** Applying `id_2 tensor Phi` to the supported Schur-complement matrix proves metric monotonicity. Adding `c diag(zeta,0)` gives the stronger replacement-component factor `1-c`, rather than an unjustified unweighted norm estimate. The actual replacement probability is exactly `(4p/3)^m`. There are `r^2-1` nontrivial Paulis and hence `(r^2-1)^2` Gram terms. Complex off-diagonal terms cause no problem because they are individually bounded in absolute value before summation.
- **PASS: relative entropy versus chi square.** The spectral weights `r_i |<i|j>|^2` are a probability distribution; scalar Jensen gives the stated noncommuting bound `D(rho||sigma)<=log Tr rho^2 sigma^{-1}`. The expansion to `1+chi^2` is valid by trace cyclicity. No commutativity was assumed.
- **PASS: actual fixed-module amplification and its scale boundary.** The multiple-of-four ceiling in B21.24 enforces `(r^2-1)^2(1-c)^k <= sqrt(r)-1`, so the gain at least `log r` follows. The score deficit term `k delta_m` is necessary for comparison to the actual `a_m`. The exponentially large possible module repetition is correctly excluded as an effective tail bound.
- **PASS: all-noise rational gap factorizations.** Independently expanding the numerators of `1-q_parallel` and `q_parallel-q_perp` reproduces B21.33. The table itself is a fully specified finite polynomial calculation and is separately checked by B's exact verifier; this audit does not substitute for running that verifier.
- **PASS: whole-bath leakage measurement.** Summing the three one-error Pauli axes gives the distributions `(0,2u,1-2u)` and `(4u/3,2u/3,1-2u)`. Their shared event flag gives mutual information `u h_2(1/3)`. This is a lawful measured lower bound on the complete bath mutual information, not a bath approximation.
- **PASS: distance-four argument.** Every Pauli of weight at most three either contains a single physical spin in some module, which compresses to zero, or is contained in one module and becomes scalar under the outer KL condition. The two-module weight-four witness compresses to `Pi/9+(4/9)Pi Z_1 Z_2 Pi` and is nonconstant on the outer code, establishing exact distance four.
- **PASS: nonuniform Gram gap and nearoptimality quantifier.** The two conditional Bernoulli probabilities differ by `x^2`. The product affinity is `z(p)^l<1`; classical metric data processing gives `q_l>=1-z(p)^l`. Tensoring with an exact optimizer and using the inherited constant-cost length reduction yields deficit at most `64l+3`, while preserving the slow tangent. For `l=O(log n)`, this refutes a uniform metric gap under merely vanishing normalized deficit, without claiming a counterexample on exact optimizers or summably small absolute deficits.

B does not close the joint-versus-external-local comparison. Its claims of limitation are consistent with the effective-tail acceptance criterion.


# Root primary-literature scope index

Read date2026-10-22. This is a theorem-scope ledger, not a claim that every discovered paper was fully read. Branch-specific ledgers record additional primary readings and exact locations. Existing results are credited as existing results; direct project derivations make no priority claim.

## Complete entropy contraction and physical mixing

Li Gao and Cambyse Rouze, *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146v3, https://arxiv.org/pdf/2102.04146. Root read Proposition7.3/Example7.4 and approximate-tensorization hypotheses. The complete random-transposition lower bound transfers to the singlet representation and gives the normalized1/(n-1) decay. It controls positive relative entropies about their fixed conditional expectation. It supplies no signed receiver/environment comparison or external-optimizer order. A independently checked normalization from the primary text.

Dong, Gao, Ou, Yao and Zhou, *Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups*, arXiv:2606.17729v3, https://arxiv.org/pdf/2606.17729. Root and B read the full primary PDF and relevant theorem setup. Exact qubit hypercontractive tensorization concerns declared weighted norms and primitive semigroups. A strict reference-preserving contraction cannot be inferred by silently adjoining an untouched identity ancilla. B instead proves the particular actual metric inequality needed here directly.

*Quantum Entropy Contraction and Factorization from Hypercontractivity*, arXiv:2609.20753. Abstract discovered; full-text retrieval failed. No theorem is imported. This is a triage item, not a proof premise.

## Information duality and computation

Mario Berta, David Sutter and Michael Walter, *Quantum Brascamp-Lieb Dualities*, arXiv:1909.02383v3, https://arxiv.org/pdf/1909.02383. Root read TheoremII.1, positive-coefficient and support assumptions, and the discussion of nonautomatic tensorization. The positive-coefficient entropy duality cannot be applied verbatim to the signed tilted score. A useful variational dual still requires a physical analytic certificate for its regularization.

Jingbo Liu, Thomas Courtade, Paul Cuff and Sergio Verdu, *Brascamp-Lieb Inequality and Its Reverse: An Information Theoretic View*, arXiv:1605.02818v1, https://arxiv.org/pdf/1605.02818. Root read the primary paper's classical broadcast/MAC formulations. Classical Gaussian extremizers do not automatically control full-reference quantum conditional correlations or the singlet input constraint.

Ramakrishnan, Iten, Scholz and Berta, *Computing Quantum Channel Capacities*, arXiv:1905.01286v4, https://arxiv.org/pdf/1905.01286. Root read the quantum Blahut-Arimoto scope and convergence assumptions. The algorithms do not certify a generic global optimizer of the nonconcave finite t-score, nor an unbounded-block gain tail. No generic quantum-capacity uncomputability theorem is inferred.

## Quantum trajectories, stopping and coherence

Zhang, Wang, Zeng and Wang, *Conditional Entropy Production and Quantum Fluctuation Theorem of Dissipative Information: Theory and Experiments*, arXiv:2105.06419v3, https://arxiv.org/pdf/2105.06419. Root read the measurement-based fluctuation relation and the explicit distinction from full quantum dissipative information. Local two-point measurements can remove the quantum correlations needed here. A21's input-tree identity is instead derived from common flagged CPTP maps with complete retained quantum memory.

Branch A also read the primary FFRS relative-entropy chain rule, Audenaert skew divergence and Fawzi-Renner recovery theorem. Their general regularized divergence or prerequisite small CMI cannot be inserted as an already bounded quantity. See A's ledger for full details.

## Full-rank complements, maximal divergences and probabilistic recovery

Ian George, Christoph Hirche, Theshani Nuradha and Mark Wilde, *Quantum Doeblin Coefficients: Interpretations and Applications*, arXiv:2503.22823v3 / Quantum10,2115(2026), https://arxiv.org/pdf/2503.22823. Root read Eq.(3.25), the positive versus Hermitian-replacer distinction, and reverse-robustness discussion. R21's heralded-recovery SDP equals the positive coefficient alpha_+, not the paper's general quasi-state alpha. No multiplicativity statement is transferred between those distinct coefficients.

Li Gao, Haojian Li, Iman Marvian and Cambyse Rouze, *Sufficient statistic and recoverability via Quantum Fisher information metrics*, arXiv:2302.02341, https://arxiv.org/pdf/2302.02341. Root read the regular-metric recovery statement and Remark4.8. RLD is an endpoint exception, so its preservation does not prove deterministic recovery. R21 verifies the complete actual complement isometry directly.

Fumio Hiai and Milan Mosonyi, *Different quantum f-divergences and the reversibility of quantum operations*, arXiv:1604.03089v4, https://arxiv.org/pdf/1604.03089. Root opened the primary full text and checked the maximal-divergence comparison context; A independently read Theorem3.34 and Example4.8. Preservation of maximal divergences can coexist with Umegaki loss. R21 proves its congruence formula and BS-Umegaki gap identity self-containedly, without claiming a new general divergence theory.

## Effective low-noise upper bounds

Felix Leditzky, Debbie Leung and Graeme Smith, *Quantum and private capacities of low-noise channels*, arXiv:1705.04335v3, https://arxiv.org/pdf/1705.04335. Root read Theorem6, the actual degrading-map construction underlying Theorem13, and the conventions. Its low-noise capacity expansion is existing theory. C21 makes a conservative12p^2 witness valid on an explicit interval and keeps a sharper finite singlet hashing conversion conditional.

David Sutter, Volkher Scholz, Andreas Winter and Renato Renner, *Approximate Degradable Quantum Channels*, arXiv:1412.0980, https://arxiv.org/pdf/1412.0980. Root read the proof of Theorem3.4(ii), its conditional-entropy quantity and local continuity telescope; C and A independently read the defining Eq.(5), Lemma3.3 and theorem statement. Applying concavity and actual Pauli covariance gives the explicit U_* bound. This application does not establish a vanishing fixed-positive-noise G tail or improve the published optimal capacity endpoint.

## Response potentials and comparison models

Branch D read Frenkel's primary matrix-pencil relative-entropy formula; known erasure-code, Pauli-code and dephrasure constructions; delayed-capacity-detection examples; and classical convex-order/martingale-transport work. See D's ledger for exact papers and locations. D21 proves the stronger actual density/curvature/convex-order statement directly. The flagged-erasure witness is a different global channel even though each scalar response curve is individually realizable by actual qubit depolarization. Classical couplings of those scalar measures do not supply a common actual quantum bath.

## Consequence for method selection

The literature supplies real instruments, complete entropy control, positive weighted kernels and low-noise fallback bounds. It does not license subtracting unrelated lower bounds, changing optimizing states inside one physical history, treating a scalar realizability condition as a common quantum realization, or replacing actual weighted error coherences by error counts. The remaining physical comparator and signed-credit inequalities are stated as open hypotheses rather than attributed to any cited theorem.


# A21 literature: trajectory comparison and externally optimizing centers

Read date: 2026-10-22. These readings precede the whole-tree construction. No priority is claimed for skew regularization, flagged-state relative-entropy identities, or relative-entropy data processing. Round21 combines those standard tools with the actual stopped-deletion interface and proves an actual singlet refactorization obstruction.

## A-L1. Quantum relative-entropy chain rule: what it does and does not close

Kun Fang, Omar Fawzi, Renato Renner, David Sutter, *Chain Rule for the Quantum Relative Entropy*, Physical Review Letters 124, 100501 (2020), arXiv:1909.05826.

Primary full paper read:
https://www.kunfang.info/pdfs/FFRS20-PRL.pdf

Actually checked Theorem 2, Eqs. (8)-(10), and the surrounding distinction between stabilized and regularized channel divergence. Theorem 2 uses a regularized channel relative entropy in the general case. Importing that unknown term would relocate the regularization problem rather than solve our effective \(G_n\) tail.

A21.1 instead uses only the exact direct-sum logarithm identity for the SAME physical instrument applied to BOTH states. It does not assert a general quantum conditional-relative-entropy chain rule, or compare two different optimizing channels. Source retrievals:  and .

## A-L2. Skew/telescopic support regularization

Koenraad M. R. Audenaert, *Quantum Skew Divergence*, Journal of Mathematical Physics 55, 112202 (2014), arXiv:1304.5935v2.

Primary full HTML and Theorem 1/proof read:
https://arxiv.org/html/1304.5935v2

The basic mixture-domination logarithmic bound is known. A21.2 places the mixture on the full quantum-memory state while retaining an almost optimizing local marginal. It additionally records the \(qI(Q:A)\) correlation bound from joint convexity. It does not claim that ordinary relative entropy satisfies a triangle inequality. A21.3 is an actual-domain demonstration that refactorizing the lifted comparator can still be expensive. Retrievals:  and .

## A-L3. Recovery from conditional mutual information

Omar Fawzi and Renato Renner, *Quantum conditional mutual information and approximate Markov chains*, Communications in Mathematical Physics 340, 575-611 (2015), arXiv:1410.0664v3.

Primary PDF read, including the introduction, Lemma 2.3/Remark 2.4 and Theorem 5.1:
https://arxiv.org/pdf/1410.0664

Theorem 5.1 gives fidelity recovery from small conditional mutual information. It concerns a reconstruction map for the declared tripartite state. We have not proved the required small conditional quantity for the optimizing deletion tree. Moreover, recovery alone does not prove a receiver-minus-environment score order or external local optimality. Lemma 2.3/Remark 2.4 emphasize normalization and postselection costs; A21.1 retains the unresolved branch in finite stopped truncations rather than dividing by a rare branch probability.

Retrievals:  and .

## Cross-field discovery not used as a theorem premise

Gonzalo Manzano, Rosario Fazio and Édgar Roldán, *Quantum Martingale Theory and Entropy Production*, Physical Review Letters 122, 220602 (2019), arXiv:1903.02925.

Primary paper identified:
https://arxiv.org/abs/1903.02925
https://doi.org/10.1103/PhysRevLett.122.220602

The trajectory/martingale perspective motivated treating the root reference as one budget rather than restarting it at each cut. An author-hosted full-PDF retrieval timed out. The source is therefore discovery only and no theorem from it is imported. In particular A21.1 is a finite instrument-tree proof, not an asserted quantum-jump fluctuation theorem or optional-stopping theorem.

## Transfer conclusions

The new whole-tree logarithmic comparison cost is available only when all cuts are marginals of ONE instrument tree. It applies to a chosen terminal actual channel, but does not turn changing-length noisy outputs into a quantum Markov chain. The actual inability to identify \(K_{k-2,p}\mathcal M_h\) with a postprocessing of \(K_{k,p}\) is retained.

The remaining difficult quantity is the signed actual-channel correlation response plus terminal external SCORE reoptimization deficit. A21.3 excludes eliminating it merely from small comparator mutual information and nearoptimal local marginals. No effective tail or capacity interval follows from the literature readings alone.

## Additional primary reading for the root complement-metric audit

Fumio Hiai and Milan Mosonyi, *Different quantum f-divergences and the reversibility of quantum operations*, arXiv:1604.03089v4.

https://arxiv.org/pdf/1604.03089

Actually checked the maximal-f definition, Theorem 3.34, and Section 4.2/Example 4.8. Preservation of a nonlinear maximal f-divergence is equivalent to quadratic/RLD preservation, and it need not imply CPTP reversibility. The root's actual full-Choi complement factorization directly verifies this condition. It does not prove standard Umegaki divergence preservation. The independent congruence and recovery-SDP audit is in `ROOT_AUDIT.md`. Source retrievals:  and .

## Additional primary reading for independent cross-audit of C

Li Gao and Cambyse Rouze, *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146v3.

https://arxiv.org/pdf/2102.04146

Actually checked Eq. (2), Proposition 7.3 and Example 7.4. The entropy-decay convention and random-transposition generator normalization imply precisely the rate 1/(n-1) for C's normalized physical singlet shuffle. The transfer holds with untouched quantum memory and for the actual singlet representation. The resulting physical regularization controls its canonical-boundary error; it does not bound the difference of the extensive local/joint entropy-production integrals. Detailed independent audit is in `CROSS_AUDIT.md`.


# B21 primary-literature readings and theorem scope

Read date: 2026-10-22. These are primary papers actually opened and read during this branch. The first two readings preceded the construction. No priority is claimed for stabilizer parity codes, quadratic-metric data processing, or standard relative-entropy bounds. The branch's contribution to this project is the actual-singlet interface, exact weighted four-spin coefficients, and explicit scale limitation.

## B-L1. Complete entropy production and conditional expectations

Li Gao and Cambyse Rouzé, *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146v3.

Primary full PDF:
https://arxiv.org/pdf/2102.04146

Read the introduction, Theorems 1.1-1.6 and the definitions of complete MLSI/SDPI and approximate tensorization; the scale branch independently checked the random-transposition specialization in Section 7.1, Proposition 7.3/Example 7.4. Retrieval in this branch: ``.

The relevant hypotheses include a declared GNS-symmetric quantum Markov semigroup, its fixed-point conditional expectation, an invariant state, and quantitative spectral/index data. Completeness handles arbitrary quantum reference dimension for the stated entropy contraction. Approximate tensorization concerns the specified conditional expectations and their relative entropies.

These results do not order the signed quantity receiver-minus-environment after subtracting two lower entropy-production bounds. They also do not assert that an external local optimizer follows the same physical deletion history as a joint optimizer. Consequently no complete-MLSI constant is used as a proof of an effective optimized gain tail here.

## B-L2. Exact qubit hypercontractive tensorization

Dong, Gao, Ou, Yao and Zhou, *Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups*, arXiv:2606.17729v3.

Primary full PDF:
https://arxiv.org/pdf/2606.17729

Read the introduction and Theorems 1.1-1.4, together with the stated PODS and weighted-norm setup. Retrieval in this branch: ``; root independently retrieved and checked the full paper as ``.

Theorem 1.3 gives the stated exact qubit PODS tensorization. The norms and invariant reference state are part of the theorem's hypotheses. A usual Schatten/Kosaki hypercontractive inequality cannot be converted into a strict contraction after blindly adding an unprocessed identity ancilla: a test supported wholly on that ancilla already prevents that conclusion. No such unsupported complete-reference step is used in B21.

The paper suggests studying actual weighted modes rather than ordinary unweighted enumerators. It supplies neither the sign of the receiver-versus-environment comparison nor an external optimizing-input comparison. B21.3 instead proves its particular quadratic contraction directly from the actual replacement term and a Schur complement.

## B-L3. Quantum chi-square metrics and mixing

K. Temme, M. J. Kastoryano, M. B. Ruskai, M. M. Wolf and F. Verstraete, *The chi-square divergence and mixing times of quantum Markov processes*, arXiv:1005.2358.

Primary full PDF:
https://arxiv.org/pdf/1005.2358

Actually read Section II, Eq. (7), the family ordering around Eq. (20), Theorem 4 and its proof, Proposition 6 and its proof, and the spectral setup of Theorem 9. Retrievals: ``, ``, ``.

Theorem 4 and Proposition 6 give monotonicity of the stated quantum quadratic forms/divergences under CPTP maps. The endpoint alpha=0 or 1 form agrees, on Hermitian perturbations, with the inverse-state quadratic form used in B21.3. Theorem 9 is a fixed-state mixing statement with its declared weighted singular value; it does not provide a uniform gap over every growing encoded module.

B21.3 gives a self-contained block-matrix proof of the needed endpoint monotonicity, including support issues, and a self-contained proof of the entropy upper bound. Therefore the finite-module amplification does not depend on an unverified literature transfer. Its strict coefficient uses the actual channel's positive all-replacement term. It is **not** asserted as a strict complete SDPI for arbitrary reference-supported perturbations. Full reference systems are kept separately in the exact score/leakage identities B21.10-B21.12.

B21.6 provides an actual growing-module family with its weighted coefficient tending to one. This explains why fixed-state mixing intuition alone does not close the effective scale problem.

## B-L4. The global-parity outer code is standard

Daniel Gottesman, *Stabilizer Codes and Quantum Error Correction*, PhD thesis, arXiv:quant-ph/9705052.

Primary full PDF:
https://arxiv.org/pdf/quant-ph/9705052

Actually read Section 8.1, especially Eqs. (8.1)-(8.2) and the two-generator distance-two construction. Retrievals: ``, ``.

For every even number of logical qubits the familiar two global X/Z checks define a distance-two code with two stabilizer generators. B21.1 applies the product of these checks to each logical bit of an arbitrary flat singlet module; choosing a multiple of four avoids phase signs in the compact Pauli expansion. The existence of the outer code is not new.

The facts needed for this task are proved directly: exact all-module marginals, decoupling of the whole quantum purifier from every one-module input and bath, the fixed entropy loss, and the actual score/whole-bath identities. The physical four-spin inner module then raises the displayed certificate's exact physical distance to four. None of this proves that a globally optimizing input is flat or of stabilizer form.

The later construction in HARD_PARITY.md uses only one spectral parity check on an arbitrary exact mixed optimizer. Its marginal generally moves. The exact support-face first variation of the entropy score cancels that movement, producing the constant same-score gain. The stabilizer literature above is not being cited as a theorem proving this optimizer-sensitive entropy identity.

## Qualitative nonsaturation is not a priority claim

The hard-parity theorem has the global consequence that a positive limiting rate cannot be attained by a finite normalized t-score. This qualitative consequence can also be obtained from the inherited equality with ordinary quantum capacity, the usual coherent-information achievable rate, and positive actual leakage for a mixed finite-block input. The contribution recorded here is the constructive parity input and explicit constant improvement of the **same** score, with its exact support-face stationarity and weighted nontraceless coefficient. No new-priority claim is made for qualitative capacity nonsaturation or degenerate coding.

## Inherited rather than new readings/results

Complete output spin flags and input-independent spin probabilities are already in Round16. Ordinary Shor-Laflamme/MacWilliams enumerators and their inability to determine these full entropies were already studied in Rounds12/15. Their rediscovery is not counted as a Round21 result. The exact stopped-deletion identity and physical length-reduction constant in B21.45 are inherited assumptions checked in the round's frozen target; B21 does not reprove them or present them as new.

## What the cross-field reading permits

It supports studying a weighted operator Gram relative to the actual noisy state and treating high-order correlations explicitly. It does not license a uniform growing-block contraction, a universal sum of unconditional local leakage terms, a subtraction of lower entropy-production inequalities, or a change of optimizer inside a common physical-history identity. Those are precisely the limitations recorded in PROOFS.md B21.5-B21.7.


# C21 primary literature and exact transfer limits

Read on 2026-10-22. The research question is effective cumulative comparison, not merely existence of an asymptotic limit. The first search covered quantum/classical entropy mixing, conditional expectations, amortization, and nearly subadditive sequences. The actual new bridge uses physical permutation mixing; the other results delimit which generic shortcuts are valid.

1. **Li Gao and Cambyse Rouze, _Complete entropic inequalities for quantum Markov chains_, arXiv:2102.04146v3; Archive for Rational Mechanics and Analysis 245 (2022).** [Primary PDF](https://arxiv.org/pdf/2102.04146). Read the CMLSI convention and tensorization on pp. 2-3, Section 6.2 transference, Proposition 7.3 and Example 7.4 on pp. 44-46. The unnormalized random-transposition generator has complete entropy-decay constant at least `n/2`; normalization by `binom(n,2)` yields `1/(n-1)`. Its group-representation transfer applies to the singlet irrep with arbitrary quantum memory. Used in C21.2 and C21.5. Individual positive divergence decay does not imply decay of a signed score, and the continuous-time theorem does not automatically supply a sharp constant for a stopped discrete instrument.

2. **Ivan Bardet, Angela Capel and Cambyse Rouze, _Approximate tensorization of the relative entropy for noncommuting conditional expectations_, arXiv:2001.07981v3.** [Primary PDF](https://arxiv.org/pdf/2001.07981). Read Eq. (1.2), Theorem 2 and Sections 3.2-3.4. A commuting square gives exact entropy tensorization; noncommuting expectations require explicit clustering/additive controls. In particular, the conditional `L1 -> L_infinity` norm is a real hypothesis, and a state-dependent alternative may diverge at boundary states. The physical stopped-deletion operations are not automatically conditional expectations preserving one faithful center. No required clustering estimate for the actual joint/local optimizer comparison was established, so this paper is not imported as a gain bound.

3. **Kun Fang, Omar Fawzi, Renato Renner and David Sutter, _Chain Rule for the Quantum Relative Entropy_, Physical Review Letters 124, 100501 (2020).** [Primary author PDF](https://www.kunfang.info/pdfs/FFRS20-PRL.pdf). Read Proposition 1, Theorem 2 and Corollary 3. General channel-relative-entropy amortization collapses to its regularization, while an unregularized chain bound can fail. This prohibits treating a general amortization identity as an effective finite-block closure. No special theorem in that paper was verified to control the signed three-divergence expression for `K_(n,p)`.

4. **Zoltan Furedi and Imre Z. Ruzsa, _Nearly subadditive sequences_, arXiv:1810.11723v1.** [Primary PDF](https://arxiv.org/pdf/1810.11723). Read the abstract, comparable-length Theorem 1, and the nearly subadditive discussion/Theorem 5. Summability of a monotone error through `sum f(n)/n^2` is the relevant general threshold; divergent errors permit severe failures. This supports looking for logarithmic summable normalized scale budgets rather than insisting on a power law. The theorem does not produce the missing physical error function or an effective convergence modulus from qualitative convergence alone.

5. **Sharad Goel, _Modified logarithmic Sobolev inequalities for some models of random walk_, Stochastic Processes and their Applications 114 (2004), 51-79.** [Primary author PDF](https://5harad.com/papers/log-sob.pdf). Read generator normalization, MLSI definitions and the random-transposition treatment. Classical ordinary MLSI identifies a useful physical walk, but does not by itself justify arbitrary quantum-reference entropy contraction. The complete result in item 1 supplies that missing amplification requirement.

6. **Charles H. Bennett, Peter W. Shor, John A. Smolin and Ashish V. Thapliyal, _Entanglement-Assisted Capacity of a Quantum Channel and the Reverse Shannon Theorem_, arXiv:quant-ph/0106052v2.** [Primary PDF](https://arxiv.org/pdf/quant-ph/0106052). Read Theorem 1 and the entropy formula in Section II. The maximized channel mutual information is the entanglement-assisted capacity. For the needed depolarizing identity, C21.7 independently proves concavity/covariant optimality and its Bell-diagonal evaluation, then uses a direct chain rule for arbitrary multipartite inputs. This gives an obstruction to score-preserving canonical mixing; it is not a tight converse for the original task.

## Discovery not used as a premise

The 2026 paper titled _Quantum entropy contraction and factorization from hypercontractivity_ (arXiv:2609.20753) appeared in searches, but PDF and HTML retrieval failed. No theorem from it is claimed or used. Search snippets and secondary summaries were not treated as mathematical premises.

## Evidence map for integration

- Physical covariance and Schur canonical score identity: inherited structural facts, explicitly not counted as a new converse.
- Imported complete permutation entropy decay: item 1, with normalization proved in C21.2.
- New finite-time relative-loss comparison and its `8/n` dyadic boundary: C21.5, analytic derivation.
- New actual all-optimizer extensive-loss obstruction: C21.7, analytic derivation plus integer checks.
- Actual effective `G_n` tail: still open.

## Additional focused fallback requested during integration

7. **Felix Leditzky, Debbie Leung and Graeme Smith, _Quantum and private capacities of low-noise channels_, arXiv:1705.04335v3.** [Primary PDF](https://arxiv.org/pdf/1705.04335). Read Theorem 6 and Eq. (9)'s diamond-error convention; the complement matrices and proof of Theorem 13; and Theorem 14's small-noise scope. Existing capacity continuity is imported in `LOW_NOISE_FALLBACK.md`. Its actual degrading map is reused with a conservative explicit remainder-free witness. The finite-singlet plug-in is an immediate consequence of the inherited tail identity, not a new capacity theorem or a fixed-noise convergence modulus.

8. **Koenraad M. R. Audenaert, _A Sharp Fannes-type Inequality for the von Neumann Entropy_, quant-ph/0610146.** [Primary PDF](https://arxiv.org/pdf/quant-ph/0610146). Read Theorem 1 and the `T=||rho-sigma||_1/2` convention. Used only on the actual four-dimensional complementary outputs to make the approximate Pauli-twirl comparison explicit.

9. **David Sutter, Volkher B. Scholz, Andreas Winter and Renato Renner, _Approximate Degradable Quantum Channels_, arXiv:1412.0980v3.** [Original primary PDF](https://arxiv.org/pdf/1412.0980). Independently checked Definition 3.1, Eq. (5), Lemma 3.3, and Theorem 3.4(i)-(ii) to verify the exact diamond-norm and entropy-continuity constants imported through Leditzky-Leung-Smith. This avoids a factor-of-two convention inference from an abstract or search snippet.


# D21 primary literature actually consulted

This ledger distinguishes imported facts, methodological inspiration, and facts that do not apply to the frozen target. All files are derivations for the total-Pauli parameter p. No literature priority is asserted for the derived statements. The effective tail for the actual Pauli/singlet gain remains open.

## 1. Frenkel: relative entropy and negative-trace matrix pencils

Péter E. Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum 7, 1102 (2023), arXiv:2208.12194v4.

Primary full text read: https://arxiv.org/html/2208.12194v4

Read scope: introduction equation (1), negative-trace variational facts, the relative-entropy integral representation and its data-processing application. The imported ingredient is the integral of the negative trace of an affine Hermitian pencil. R20 had already applied it to the fixed-quantum-conditioning response. D21.1 derives, rather than attributes to the paper, the continuous response density and its probability-potential/convex-order representation, Lipschitz bound and curvature variation bound. The paper does not give the actual Pauli gain-tail converse, nor an external optimizing-input comparison.

## 2. Smith-Smolin: true Pauli degeneracy, rather than scalar classical-error surrogates

Graeme Smith and John A. Smolin, *Degenerate Quantum Codes for Pauli Channels*, Phys. Rev. Lett. 98, 030501 (2007), arXiv:quant-ph/0604107.

Primary full text read: https://arxiv.org/pdf/quant-ph/0604107

Read scope: regularized coherent information, cat-code construction and its syndrome/logical-error accounting, including equations (5)-(6). The relevance is that physically coherent degenerate error sectors can change achievable coherent information; error counts alone do not preserve the coding problem. The results are achievability examples and do not prove a universal converse. Their input code families are not automatically the complete singlet optimization domain used here. This literature supports retaining actual weighted Pauli operator geometry, not replacing it by a flagged erasure channel in the target proof.

## 3. Grassl-Beth-Pellizzari: known-location erasure and the four-qubit boundary

Markus Grassl, Thomas Beth and Thomas Pellizzari, *Codes for the Quantum Erasure Channel*, Phys. Rev. A 56, 33 (1997), arXiv:quant-ph/9610042v2.

Primary full text consulted: https://arxiv.org/pdf/quant-ph/9610042

Read scope: the known-position error model and the four-qubit one-erasure code/minimality discussion. This distinguishes correction of a known erasure from correction of an unlocated Pauli error. D21.2 verifies the relevant complete-singlet isometry and all six pair projectors independently; it does not identify the paper's particular code with the singlet code by assumption. The erasure-channel literature is used as a comparison model and a compatibility check, not as a solution for the actual depolarizing channel.

## 4. Leditzky-Leung-Smith: clean analytic models can have genuine joint gain

Felix Leditzky, Debbie Leung and Graeme Smith, *Dephrasure channel and superadditivity of coherent information*, Phys. Rev. Lett. 121, 160501 (2018), arXiv:1806.08327v3.

Primary full text consulted: https://arxiv.org/pdf/1806.08327

Read scope: channel and regularized coherent-information definitions, the analytic weighted repetition family, and the separate threshold limitation discussed with Appendix F. The paper provides a simple noisy-channel setting where nonadditivity is substantial and exactly analyzable for specified inputs. This motivates auditing a candidate universal local-response argument against a clean comparison channel. Its objective is coherent information, while the frozen finite-block objective here is 2 I_c minus input entropy; its channel and code domain differ too. No dephrasure threshold or coding rate is imported into a Pauli/singlet bound.

## 5. Cubitt-Elkouss-Matthews-Ozols-Pérez-García-Strelchuk: delayed detection is real in general channel families

Toby Cubitt, David Elkouss, William Matthews, Maris Ozols, David Pérez-García and Sergii Strelchuk, *Unbounded number of channel uses may be required to detect quantum capacity*, Nature Communications 6, 6739 (2015), arXiv:1408.5115.

Primary full text consulted: https://arxiv.org/pdf/1408.5115

Read scope: the stated arbitrarily delayed coherent-information positivity result and its erasure/private-state switched-channel mechanism. It cautions against deriving a uniform finite-length conclusion from generic quantum-channel regularization alone. Its channel family varies with the requested delay and uses a much richer structure than the fixed qubit depolarizing family. It does not establish undecidability for the present channel, nor an actual delayed-singlet gain example. D21.3 is an independent scalar-relaxation construction with an explicitly narrower constraint set, not an application of this theorem to N_p.

## 6. Nutz-Wang-Zhang: convex order and martingale couplings

Marcel Nutz, Ruodu Wang and Zhenyuan Zhang, *Martingale Transports and Monge Maps*, Annals of Applied Probability (2024), arXiv:2209.14432v2.

Primary full text consulted: https://arxiv.org/pdf/2209.14432

Read scope: the convex-order definition, Theorems 2.1 and 2.3, the refinement of Strassen's theorem in Theorem 3.1, and the distinction between matching marginal laws and retaining a specified underlying random-variable representation. The relevance is D21.1's newly derived pair of mean-zero probability measures in convex order. Classical martingale coupling is a possible language for organizing scalar compatibilities across cuts. A classical coupling of separately obtained measures is not a physical quantum instrument, does not preserve the actual Pauli bath coherences, and does not compare external optimizer histories. No martingale-transport theorem is required in the proofs: the convex-order statement is proved directly from hinge potentials.

## Research consequence

The literature supports two distinct moves: exploit actual signed operator-pencils more deeply, and explicitly test the boundary of what their scalar images retain. D21.1 makes the scalar image stricter. D21.2 shows that even individually realizable actual response shapes plus full-singlet erasure compatibility can belong to a different global channel with joint gain. A successful next bridge must couple the **same actual Pauli error geometry** across the relevant cuts and lawful optimizer comparisons, rather than merely collecting more independently feasible scalar kernels.
