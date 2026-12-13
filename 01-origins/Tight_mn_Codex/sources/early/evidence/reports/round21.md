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

这确实补上了“比较态误差如何传递到外部重优化”的数学步骤，但尚未证明**存在一棵具备所需终端误差的实际比较树**。完整证明与必要的 $q^{-1}$ 障碍见 A21.1--A21.5。仅有根态近最优性、低比较态互信息或对数支配成本，都不能删除这个放大因子。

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

它保留完整 singlet，且与实际加权 Pauli 噪声及其全环境协变。Gao--Rouze 的 complete MLSI，经独立核验的生成元归一化，给出相对 canonical center 的衰减 $e^{-t/(n-1)}$，可保留任意量子记忆。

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

最大型 BS 散度精确保留，而 Umegaki 散度的损失恰好等于 BS--Umegaki 缺口的增加。这说明端点度量可被极稀有分支支撑，最终得分却依赖分支权重的熵平均。R21.1--R21.6 完整推导这些等式；没有把度量等号误用为 Umegaki 等号恢复定理。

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

直接证明 $\|\mathcal N_p^c-\mathcal N_s^c\mathcal N_p\|_\diamond\le e_p$。Sutter--Scholz--Winter--Renner 的 conditional-entropy 上界，加上实际 Pauli 协变性给出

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
|---|---:|---:|---:|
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

两步都还需要新数学约束；(O21.24) 单独成功也不自动证明后一步。另一种等价主攻接口，是直接控制 (O21.10)--(O21.11) 中局部与联合熵产生的相对累计。对实际优化器分别估计正熵产生已被 (O21.12) 排除。

若最终获得例如 $r_n\le Cn^\beta$、$\beta<1$，则严格的 dyadic 求和给出

\[
T_G(n,p)\le G_n/n+
\frac{Cn^{\beta-1}}{2-2^\beta}.
\tag{O21.26}
\]

其中有限基块 $G_n$ 仍须认证上界。接上已控 $T_f$，才得到最终速率的有效逼近；再接上下界一致或显式极限，才完成 tight 数值/解析结论。本轮既没有把新表示误称为上界，也没有把严格的下方改进误称为尾上方闭合。

完整证明依次收录于 A21、B21、C21、D21 与 R21 各章。文献索引逐项说明引入的定理、适用假设和不能转移的部分；源代码与精确/数值证书随报告归档。
