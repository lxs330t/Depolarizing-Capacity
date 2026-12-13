# 第31轮 C：允许开秩的有限局部比较、凹代理与相关参考态的算子代价

日期：2026-10-25。所有熵和相对熵使用 log₂；BKM 积分中的对数为自然对数。

**状态。** 本文没有证明原实际退极化 singlet 信道的有效 G_n 尾界。得到的是一个不需要原非凹优化全局解的有限局部信用证书、其精确产品结构，以及共同 CP 旗标不能自动产生该信用的严格限制。这些公式由 C 自行推导，代理的有限松弛、Gibbs 对偶和产品结构经 E 逐项复核。MM/CCCP 是已有优化方法；不把这里的重写称为新算法，不声称文献优先权。

## C1. 对象、环境支持和本轮任务

固定偶数 n、0<p<1/4，完整 singlet 输入空间为 A_n，d_n=dim A_n，实际信道

\[
K=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n},\qquad
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\tag{C1}
\]

保留实际完整 Stinespring，记其互补信道为 E=K^c。这里只为了写公式把实际环境映射记为 E，不是把环境测成经典 Pauli 标签。定义

\[
t_K(\rho)=2S(K\rho)-2S(E\rho)-S(\rho),\qquad
a(K)=\max_\rho t_K(\rho).
\tag{C2}
\]

实际非最小浴可能有所有输入都不占据的固定核。令

\[
\mathcal E_0=\operatorname{supp}E(I_{A_n}),\qquad
\pi=I_{A_n}/d_n.
\tag{C3}
\]

所有环境态都支持于 E_0。若 sigma>0，则 sigma>=cI，故 E(sigma)>=cE(I)>0 在 E_0 上。以下环境对数一律限制于 E_0；没有丢弃任何输入依赖的相干，也没有添加输入谱下界。

本轮寻找的是明确合法的 omega，使 t_K(omega)-t_K(rho) 有可核查正下界，随后把该信用与同一实际误差操作的支付对接。仅证明存在全局最优输入不算构造。

## C2. 原实际模型中的开秩熵势垒

**命题 C2。** 固定 n、p>0，取任意输入 rho、sigma，令

\[
\rho_\epsilon=(1-\epsilon)\rho+\epsilon\sigma,
\quad q_A=\operatorname{Tr}(P_{\ker\rho}\sigma),
\quad q_E=\operatorname{Tr}(P_{\ker E\rho}E\sigma).
\tag{C4}
\]

则 epsilon→0+ 时

\[
t_K(\rho_\epsilon)-t_K(\rho)
=-(q_A+2q_E)\epsilon\log_2(1/\epsilon)+O_{\rho,\sigma,n,p}(\epsilon).
\tag{C5}
\]

特别地，若 q_A>0，则该直线开秩方向在足够小幅度下严格降低得分。

**证明。** 对任意固定正半定 X，Y，TrX=TrY=1，X_epsilon=(1-epsilon)X+epsilonY。核子空间内的一阶新本征值由 epsilon P_kerX Y P_kerX 给出；正谱部分的熵变化为 O(epsilon)。因此

\[
S(X_\epsilon)-S(X)
=\operatorname{Tr}(P_{\ker X}Y)\epsilon\log_2(1/\epsilon)+O(\epsilon).
\tag{C6}
\]

如果 P_kerX Y P_kerX 的某些本征值为0，它们不贡献这一阶系数。正半定 Y 的交叉块不会产生额外的一阶正谱质量。实际 K 的 Bob 输出满足

\[
K\rho\succeq(2p/3)^n I_B>0,
\tag{C7}
\]

因为把每个退极化通道写为 lambda id+(1-lambda)Tr(.)I/2 后，全 replacer 项已经给出该下界。因此 Bob 熵在 epsilon=0 处光滑，没有 epsilon log 项。把 (C6) 分别应用到输入和完整环境，代入 (C2) 得 (C5)。证毕。

这是 E 首先指出、C 独立复核的实际模型范围结论。它与 Wu–Ma–Fullwood 对相干信息的核质量扰动思想一致，但本辅助得分多了 -S(rho)，符号必须重新计算。阈值可能依赖全部谱；本命题不声称有对 n 统一的邻域。它解释了为什么“找一个微小开秩梯度方向”不是一般性的信用提取方案。

## C3. 平滑后可全局认证的凹下代理

给任意忠实输入参考 sigma 和忠实环境参考 eta（后者在 E_0 上忠实），定义

\[
F_{\sigma,\eta}(\omega)
=2S(K\omega)+\operatorname{Tr}\omega\log_2\sigma
+2\operatorname{Tr}(E\omega)\log_2\eta.
\tag{C8}
\]

它对 omega 是凹函数，其余两项线性。直接展开相对熵得到精确恒等式

\[
\boxed{
t_K(\omega)-F_{\sigma,\eta}(\omega)
=D(\omega\Vert\sigma)+2D(E\omega\Vert\eta)\ge0.
}
\tag{C9}
\]

这是一种标准 minorization/CCCP 结构：线性下支撑 convex 项 -S(omega)、-2S(Eomega)，保留 concave 项 2S(Komega)。我们用它提供一次有限比较的证书，不从单调迭代推断全局最优。

对当前任意秩输入 rho，固定 0<nu<1，取

\[
\sigma_\nu=(1-\nu)\rho+\nu\pi,\qquad
\eta_\nu=E\sigma_\nu,
\qquad F_\nu=F_{\sigma_\nu,\eta_\nu}.
\tag{C10}
\]

定义已知根松弛

\[
d_\nu(\rho)
=D(\rho\Vert\sigma_\nu)+2D(E\rho\Vert\eta_\nu).
\tag{C11}
\]

由 sigma_nu>=(1-nu)rho、eta_nu>=(1-nu)Erho，log 的算子单调性在支持上给

\[
\boxed{
0\le d_\nu(\rho)\le -3\log_2(1-\nu).
}
\tag{C12}
\]

该误差与 rho 的最小正本征值、参考维数和 n 无关。它只控制当前位置的代理贴合，不保证代理优化器接近真实全局优化器。

对任意明确合法 omega，(C9) 在 omega、rho 处相减给

\[
\boxed{
t_K(\omega)-t_K(\rho)
\ge F_\nu(\omega)-F_\nu(\rho)-d_\nu(\rho).
}
\tag{C13}
\]

因此只要有限代理增益超过 d_nu，就有真实局部信用。omega 可以有比 rho 更大的秩。作为变分比较，Alice 可选择任意合法 singlet 输入；我们没有把这种准备当成原 rho 的免费可逆物理变换。

注意：仅求出 max F_nu 并不能保证原得分上升，它只保证最坏下降不超过 d_nu。忽略 (C13) 的最后一项会产生错误。

## C4. 凹代理的 Gibbs 对偶和有限证书

令

\[
H_{\sigma,\eta}=\log_2\sigma+2E^\dagger(\log_2\eta),
\qquad
M_K(\sigma,\eta)=\max_\omega[2S(K\omega)+\operatorname{Tr}\omega H_{\sigma,\eta}].
\tag{C14}
\]

**命题 C4。** 有精确对偶

\[
\boxed{
M_K(\sigma,\eta)
=\inf_{Y=Y^\dagger}
\left\{2\log_2\operatorname{Tr}2^Y
+\lambda_{\max}[H_{\sigma,\eta}-2K^\dagger Y]\right\}.
}
\tag{C15}
\]

**证明。** Gibbs 变分公式为

\[
2S(B)=\inf_{Y=Y^\dagger}
[2\log_2\operatorname{Tr}2^Y-2\operatorname{Tr}BY].
\tag{C16}
\]

对给定 Y，上式右侧由 Gibbs 相对熵非负；若 B>0，Y=log_2B 达到等号。取全部输入态形成的紧凸集，关于 omega 的表达式线性，关于 Y 凸且连续。Sion minimax 允许交换 max_omega 与 inf_Y。固定 Y 后，max_omega Tr omega(H-2K†Y)=lambda_max(H-2K†Y)，即 (C15)。

实际 Komega>0；令 omega_* 是代理最大化态，B_*=Komega_*>0。对凹目标的第一阶最优条件为

\[
\operatorname{Tr}(\omega-\omega_*)[H-2K^\dagger\log_2B_*]\le0
\quad\forall\omega.
\tag{C17}
\]

熵导数的常数倍 I 在 trace-zero 方向消失。因此 Y_*=log_2B_* 达到对偶，且

\[
S_*:=M_K I-H+2K^\dagger\log_2B_*\succeq0,
\qquad S_*\omega_*=0.
\tag{C18}
\]

这也直接证明对偶可取到，不要求 omega_* 忠实。证毕。

任意显式 omega 给 M_K 下界，任意 Y 给其上界，匹配可认证代理全局最优。此处是凹优化的全局认证；不能移植为原 t_K 的全局认证。内层程序规模仍随 d_n 和实际输出/环境维数增长，不声称多项式复杂度或已经数值求解。

## C5. 一个不用求完整代理极值的有限方向证书

取 (C10) 的平滑参考，B=Krho>0，令

\[
G_\nu=H_{\sigma_\nu,\eta_\nu}-2K^\dagger\log_2B.
\tag{C19}
\]

对任意状态 omega，熵相对展开给

\[
\boxed{
F_\nu(\omega)-F_\nu(\rho)
=\operatorname{Tr}(\omega-\rho)G_\nu-2D(K\omega\Vert K\rho).
}
\tag{C20}
\]

令 v 为任意单位向量，C=K(|v><v|)，gamma=Tr[(|v><v|-rho)G_nu]，并取

\[
\omega_\epsilon=(1-\epsilon)\rho+\epsilon|v\rangle\langle v|,
\qquad
\chi=\operatorname{Tr}[(C-B)B^{-1}(C-B)]\ge0.
\tag{C21}
\]

定义 c(epsilon)=epsilon+(1-epsilon)ln(1-epsilon)。则

\[
\boxed{
t_K(\omega_\epsilon)-t_K(\rho)
\ge\epsilon\gamma-\frac{2\chi}{\ln2}c(\epsilon)-d_\nu(\rho).
}
\tag{C22}
\]

证明输出相对熵余项：令 Delta=C-B，B_s=B+sDelta>=(1-s)B。相对熵二阶导数是自然对数 BKM 二次型除以 ln2；其第一导数在0为0。BKM<=RLD 与相对算子比较给

\[
\mathcal Q_{B_s}(\Delta)\le\frac{\chi}{1-s},\qquad
D(B_\epsilon\Vert B)
\le\frac\chi{\ln2}\int_0^\epsilon\frac{\epsilon-s}{1-s}ds
=\frac\chi{\ln2}c(\epsilon).
\tag{C23}
\]

代入 (C20)、(C13) 即得 (C22)。如需完全元素化，BKM<=RLD 可在 B 的本征基逐项由对数平均不等式证明；相对缩放界与第30轮 entropy.md 中相同的 resolvent 二次型比较一致。

若 gamma>0、chi>0，则该下界中不含 d_nu 的部分在

\[
\epsilon_*=1-\exp[-\gamma\ln2/(2\chi)]
\tag{C24}
\]

达到

\[
\frac{2\chi}{\ln2}[x-1+e^{-x}],\qquad x=\gamma\ln2/(2\chi).
\tag{C25}
\]

只有当它超过 d_nu，才能认证正信用。若 chi=0，输出 entropy 余项为0，可直接使用线性式 epsilon gamma-d_nu。取 v 为 G_nu 的最大本征向量使 gamma>=0；它是否打开秩需检查 v 是否在原支持外。

这没有证明维数无关的收敛。一般方向的 chi 最坏可随 (2p/3)^(-n) 增长，且平滑导致核外 log nu 惩罚；不能把形式梯度正性当成有用的渐近局部信用。

## C6. 产品代理严格可加；非加性转移到相关参考态选择

先限制为单输入参考：

\[
F_K^\sigma(\rho):=F_{\sigma,E\sigma}(\rho),\qquad
M_K(\sigma):=M_K(\sigma,E\sigma).
\tag{C26}
\]

由 (C9) 及 (C10)–(C12)，

\[
\boxed{a(K)=\sup_{\sigma>0}M_K(\sigma).}
\tag{C27}
\]

证明：每个 F_K^sigma<=t_K，故 M_K(sigma)<=a。反向对任意 rho，sigma_nu=(1-nu)rho+nu*pi 给 M_K(sigma_nu)>=t_K(rho)+3log_2(1-nu)，取 nu→0 再取 rho 最大值。

对两实际块 Q=K_1 tensor K_2，取产品输入参考 sigma_1 tensor sigma_2。其环境参考也为产品。对任意联合 tau，

\[
\boxed{
F_Q^{\sigma_1\otimes\sigma_2}(\tau)
=F_{K_1}^{\sigma_1}(\tau_1)+F_{K_2}^{\sigma_2}(\tau_2)
-2I(B_1:B_2)_{Q\tau}.
}
\tag{C28}
\]

证明：所有 log 产品参考项拆成边缘线性项，仅 Bob 熵给 2S(B1B2)=2SB1+2SB2-2IB。于是

\[
\boxed{
M_Q(\sigma_1\otimes\sigma_2)
=M_{K_1}(\sigma_1)+M_{K_2}(\sigma_2),
}
\tag{C29}
\]

因为上界由 I_B>=0 给出，产品代理优化器达到等号。该结构对任意有限维信道成立，实际 K 的作用在于确保良好支持和后续算子约束；它本身不证明 t 可加。

若 rho_* 是原 a(K) 的真实优化器，sigma_nu=(1-nu)rho_*+nu*pi 给

\[
a(K)+3\log_2(1-\nu)\le M_K(\sigma_\nu)\le a(K).
\tag{C30}
\]

所以局部真实优化参考的产品代理可以逼近 2a。但 (C27) 中联合相关参考的 supremum 不能免费限制为产品。

## C7. 局部重优化信用的有限松弛

给联合输入 tau 的边缘 rho_i，构造各自 (C10) 的平滑参考。写

\[
M_i=M_K(\sigma_{i,\nu}),\quad
\gamma_i=M_i-F_i(\rho_i)\ge0,\quad
d_i=t_K(\rho_i)-F_i(\rho_i)\le-3\log_2(1-\nu).
\tag{C31}
\]

选定代理优化器 omega_i 后，真实得分至少 M_i，因此

\[
\delta_i=a_n-t_K(\rho_i)\ge\max\{0,\gamma_i-d_i\},
\tag{C32}
\]
\[
\boxed{
g_n(\tau)\le\Xi(\tau)-\sum_{i=1}^2\max\{0,\gamma_i-d_i\}.
}
\tag{C33}
\]

实际计算不需要精确 M_i：任意代理候选 omega_i 将 gamma_i 换成 F_i(omega_i)-F_i(rho_i) 即给证书；若下界负则选择原 rho_i，信用记0。由此局部信用不再被定义成未知全局 a_n 的差。

与 A 的前向有限价格精确对接如下。令 K_0=K_(n,u)、K_1=K_(n,u+h)，d_(u,h)(rho)=t_K0(rho)-t_K1(rho)，delta_u(rho)=a(u)-t_K0(rho)，Pi_n=a(u)-a(u+h)。任意合法 omega 给

\[
\Pi_n\le\delta_u(\rho)+d_{u,h}(\rho)
-[t_{K_1}(\omega)-t_{K_1}(\rho)].
\tag{C34}
\]

用新实际信道 K_1 构造凹代理后，将最后信用替换为 (C13) 或 (C22) 的认证下界即可。这里仍需要一个根局部近最优比较态及其亏损，不能从联合边缘近最优性取得它。

## C8. 相关参考态的算子与局部对偶余量

本节将非加性写成一个明确带局部重优化余量的算子目标。它是一般表示接口，尚未得到实际 K_n 上的次线性估计。

取任意忠实联合输入参考 sigma_12，边缘 sigma_i，环境参考

\[
\eta_{12}=(E_1\otimes E_2)\sigma_{12},\qquad
\eta_i=E_i\sigma_i.
\tag{C35}
\]

定义输入关联算子

\[
\begin{aligned}
\mathcal C_\sigma={}&\log_2\sigma_{12}-\log_2(\sigma_1\otimes\sigma_2)\\
&+2(E_1\otimes E_2)^\dagger
[\log_2\eta_{12}-\log_2(\eta_1\otimes\eta_2)].
\end{aligned}
\tag{C36}
\]

则对任意 tau，

\[
F_Q^{\sigma_{12}}(\tau)
=F_1(\tau_1)+F_2(\tau_2)-2I_B(\tau)
+\operatorname{Tr}\tau\mathcal C_\sigma.
\tag{C37}
\]

令 omega_i 是边缘参考 sigma_i 的局部代理优化器，B_i=K_i omega_i>0，M_i=M_Ki(sigma_i)，H_i=log sigma_i+2E_i†log eta_i。由 (C18)，

\[
S_i=M_i I-H_i+2K_i^\dagger\log_2 B_i\succeq0.
\tag{C38}
\]

在联合 Gibbs 对偶 (C15) 中选择
Y=log_2B_1 tensor I+I tensor log_2B_2，Tr 2^Y=1，得到

\[
\boxed{
M_Q(\sigma_{12})-M_1-M_2
\le\lambda_{\max}
[\mathcal C_\sigma-S_1\otimes I-I\otimes S_2].
}
\tag{C39}
\]

局部重优化因此以两个明确 PSD 对偶余量 S_i 进入同一个关联算子，而不是用两个互不相关的标量估计代替。

同时必须保留局部代理与真实局部 a 的差：

\[
M_Q(\sigma_{12})-2a_n
\le\lambda_{\max}(\mathcal C_\sigma-S_1\otimes I-I\otimes S_2)
-(a_n-M_1)-(a_n-M_2).
\tag{C40}
\]

如果 tau_* 是真实联合优化器，并取 sigma_nu=(1-nu)tau_*+nu(pi tensor pi)，则 (C12) 给 b_n<=M_Q(sigma_nu)-3log_2(1-nu)。因此

\[
\boxed{
G_n\le\lambda_{\max}(\mathcal C_{\sigma_\nu}-S_1\otimes I-I\otimes S_2)
-(a_n-M_1)-(a_n-M_2)-3\log_2(1-\nu).
}
\tag{C41}
\]

这不是可计算尾界：参考 sigma_nu 此处由未知联合优化器决定，且完整算子最大特征值仍未受实际加权核有效控制。它指出下一条算子不等式应约束什么，且避免丢掉外部局部重优化。任意给定 sigma 可以产生一个有限维内层证书；要做全局 converse，必须控制所有相关竞争参考或证明合法归约。

不能只控制原始 C_sigma：例如稀有相关参考的 log 比值可很大，且 Tr sigma C_sigma=I(A1:A2)_sigma+2I(E1:E2)_sigma 可广延。S_i 和 a_n-M_i 正是需要保留的比较价格。

## C9. 共同 CP 旗标为什么不自动提供局部准备信用

设第一实际块有共同 CP 分解

\[
K=\sum_jw_j\operatorname{Ad}_{U_j}K+qF,
\quad q=1-\sum_jw_j>0.
\tag{C42}
\]

每个分支是常数乘 TP 信道，故环境仪器的输入效应为 w_j I 或 qI。对任意完整纯化 R A1 A2，未触及的 A2R 与记录 H 因而满足

\[
\rho_{A_2RH}=\rho_{A_2R}\otimes\sum_hp_h|h\rangle\langle h|.
\tag{C43}
\]

证明：对任意 A2R 可观测 O，分支期望为 Tr[(effect_h tensor O)psi]=p_h Tr[O rho_A2R]。这确定了整个 cq 态，即 (C43)。

因此，即使 B 的有限响应差含有正量

\[
I(B_2:H\mid B_1)+I(E_2:H\mid RB_1B_2),
\tag{C44}
\]

也不能把它解释为 H 已经给第二输入准备了一组不同状态。该相关来自输出条件化，不是输入 steering。把共同仪器改为干涉/平衡基，或进行有限开秩准备，可能改变这一事实，但必须重新计算同一实际操作的支付。

C 的代理证书可判断某个这样的真实候选是否产生信用；目前没有从 (C44) 推出正代理增益的定理。这正是 B—C 对接仍缺的一步。

## C10. 不能丢掉的非凸参考选择与剩余桥梁

1. 对任意忠实输入参考 sigma，若输入维数为 d，则

\[
\sup_\rho D(\rho\Vert\sigma)
=-\log_2\lambda_{\min}(\sigma)\ge\log_2d.
\tag{C45}
\]

取 sigma 最小本征向量证明等号。因而不能把 (C9) 的 KL 松弛对所有输入统一当成小误差；双块输入至少有 2log_2d_n 的这种最坏规模。达到这个最坏值的纯态未必是净收益竞争者，本结论不反驳受控近最优区上的比较。

2. 即使一个代理优化过程具有单调真实改进，也不能推出原非凹问题的全局选择。第29轮实际 rank-constrained 局部最大态和本节 (C5) 的势垒均要求有限、非局部的变分跳跃，不能仅以 epsilon→0 梯度论证逃离。

3. 新的正面桥梁可以是：由同一实际误差响应差，构造一个 (C13)/(C22) 能认证的有限局部候选，并把信用与 (C34) 或历史账本相配。也可以是直接控制 (C40) 的带 S_i 关联算子及保留的局部亏损。任何一条都必须利用实际 K_n 的特殊权重，而非只用正 Choi、协变性或普通 DPI。

4. 目前没有证明这种桥梁，也没有原模型正净收益反例。已有公式为一般 n 有效的有限比较工具，不是有效 G_n 尾部。没有运行低块长优化、数值包络或特殊码扫描。

## C11. 文献检索与实际阅读范围

本轮先按局部熵优化、核谱扰动、凸凹代理、量子 AB 全局认证检索，再推导上面的有限比较。只把一手论文作为数学来源。检索摘要与读过证明明确区分。

- Yuille–Rangarajan, *The Concave-Convex Procedure (CCCP)*, NIPS 2001, https://proceedings.neurips.cc/paper_files/paper/2001/file/a012869311d64a44b5a0d567cd20de04-Paper.pdf 。实际读取 §2 Theorems 1–2 及其单调性证明、§3 Legendre 变分思想；借用一般 convex/concave 分解思想，没有套用其优化器全局选择结论。2003 Neural Computation 扩展版 https://doi.org/10.1162/08997660360581958 只核查书目信息和摘要。
- Wu–Ma–Fullwood, *On small perturbations of coherent information*, https://arxiv.org/html/2507.16920v2 。实际读取 §III Criterion1–3 和其核投影定义、满秩范围；本文 (C5) 直接自证辅助得分的核质量系数，不直接移植相干信息的正增益判据。
- Liu–Hayashi, *Conditions for Global Optimality in Quantum Arimoto–Blahut Algorithms*, https://arxiv.org/html/2609.09731v1 。读取摘要及 §I、目录中的 §III/§V 问题设置，核查其全局结论针对凸可微目标；没有把它用作本非凹 t 的收敛或全局性定理。
- He–Saunderson–Fawzi, *A Bregman Proximal Perspective on Classical and Quantum Blahut-Arimoto Algorithms*, https://arxiv.org/abs/2306.04492 。仅核查摘要的 convex/mirror-descent/relative-smoothness 范围，HTML 读取失败，未声称精读其证明或借用其收敛常数。

本稿 Gibbs/相对熵恒等式、Sion 对偶应用、平滑误差、产品代理和算子余量在正文完整推导；其方法属已有凸分析框架在当前辅助得分上的重组，不声称一般方法首创。

## C12. 小平滑代理也不能自动逃离实际秩陷阱

**命题 C12。** 假设 rho 是实际 t_K 在 rank<=r 上的全局最大态，rank rho<=r。令 sigma_nu=(1-nu)rho+nu*pi，eta_nu=E sigma_nu，则

\[
\boxed{\lim_{\nu\downarrow0}M_K(\sigma_\nu,\eta_\nu)=t_K(\rho).}
\tag{C46}
\]

因此，令平滑参数趋于0，不能保证从严格次优的秩约束最大态提取一个不消失的局部信用。它不排除某个有限 nu 的有效跳跃。

**证明。** 令 P=supp rho，omega_nu 是对应代理优化器，q_nu=Tr(Pperp omega_nu)。由于 pi 与 rho 对易，log sigma_nu 在 Pperp 上精确为 log_2(nu/d_n)I，在 P 上非正；环境参考也是密度矩阵，故 log eta_nu<=0。因此

\[
M_\nu=F_\nu(\omega_\nu)
\le2\log_2d_B+q_\nu\log_2(\nu/d_n).
\tag{C47}
\]

另一方面，根态给 M_nu>=t_K(rho)-d_nu，右侧趋于有限 t_K(rho)。所以 q_nu→0。取任意 nu_l→0 的最大化状态收敛子列，omega_nu_l→omega_0，则 omega_0 支持于 P，rank omega_0<=rank rho<=r。

把含核对数按扩展值解释，映射 (X,Y)↦Tr X log_2Y 在密度矩阵对上上半连续。具体证明可用连续截断 f_L(y)=max{log_2y,-L}：Tr XlogY<=Tr X f_L(Y)，固定 L 时取极限，再令 L→∞。因而

\[
\begin{aligned}
\limsup_l F_{\nu_l}(\omega_{\nu_l})
\le{}&2S(K\omega_0)+\operatorname{Tr}\omega_0\log_2\rho
+2\operatorname{Tr}E\omega_0\log_2E\rho\\
={}&F_{\rho,E\rho}(\omega_0)\le t_K(\omega_0)\le t_K(\rho).
\end{aligned}
\tag{C48}
\]

支持合法性：omega_0 支持于 P，故 omega_0<=c rho 对某个有限 c；完全正性给 Eomega_0<=cErho，所以 (C48) 的环境对数在共同支持上有意义。最后由 M_nu>=t_K(rho)-d_nu 和 d_nu→0 得 liminf>=t_K(rho)。所有子列均满足上下界，得到 (C46)。证毕。

本命题对给定实际 n,p 成立，不声称给出了M_nu的统一收敛速度。结合第29轮已建立的实际高秩严格次优秩约束最大态，它排除了“小平滑即可把新代理变成无条件全局选择机制”的推理；这些态不是已知联合优化器的边缘，故不能用它反驳原 G_n 猜想。

## C13. 外层 minimax 松弛会产生广延间隙

本节是另一个方法范围检查，不是原实际 K_n 反例。记

\[
\Phi_K(\sigma,Y)=2\log_2\operatorname{Tr}2^Y
+\lambda_{\max}[\log_2\sigma+2E^\dagger\log_2E\sigma-2K^\dagger Y].
\tag{C49}
\]

已有 a(K)=sup_sigma>0 inf_Y Phi。内层 Sion 交换正确，并不意味着外层 sup_sigma 与 inf_Y 可交换。事实上外层交换后的上界精确为

\[
\boxed{
\inf_Y\sup_{\sigma>0}\Phi_K(\sigma,Y)
=2\inf_{\zeta>0,\operatorname{Tr}\zeta=1}
\max_{\psi\ \mathrm{pure}}D(K\psi\Vert\zeta).
}
\tag{C50}
\]

**证明。** 对任意纯输入 psi，(C9) 的相对熵非负性给

\[
\operatorname{Tr}\psi\log_2\sigma
+2\operatorname{Tr}E\psi\log_2E\sigma
\le-2S(E\psi).
\tag{C51}
\]

取 sigma_nu=(1-nu)psi+nu*pi，根贴合误差<=-3log(1-nu)→0，故 supremum 恰为右侧。max eigenvalue 可写为纯态期望最大值；两个 supremum 可互换，所以

\[
\begin{aligned}
\sup_\sigma\Phi_K(\sigma,Y)
&=2\log_2 Z+\max_\psi[-2S(E\psi)-2\operatorname{Tr}K\psi Y]\\
&=2\max_\psi D(K\psi\Vert\zeta),
\qquad Z=\operatorname{Tr}2^Y,\quad\zeta=2^Y/Z.
\end{aligned}
\tag{C52}
\]

最后一步使用纯 Stinespring 输出上 S(Epsi)=S(Kpsi)，并消去 log Z。任意忠实 zeta 都由 Y=log_2zeta 实现，得 (C50)。证毕。

例如 K=id_d 时，真实 t_K(rho)=S(rho)，所以 a(K)=log_2d；而

\[
\inf_\zeta\max_\psi D(\psi\Vert\zeta)
=\inf_\zeta[-\log_2\lambda_{\min}(\zeta)]
=\log_2d.
\tag{C53}
\]

因此 (C50) 给 2log_2d，松弛损失 log_2d，已经是广延量。这个零噪声通道检查说明：代理内层的全局可认证性不能免费提升为原 t 的全局 converse；需要保留并控制外层相关参考选择的真实代价。本文没有以此断言原固定 p>0 的实际模型具有同样最优间隙。
