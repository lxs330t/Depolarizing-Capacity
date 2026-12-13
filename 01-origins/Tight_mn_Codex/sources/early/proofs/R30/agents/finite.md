# Round 30 — A：有限比较、响应包络与实际支撑障碍

日期：2026-10-25。所有熵以 2 为底。角色：独立研究有限、可改变谱或支撑的合法局部比较；不把局部驻点或全方向可观测性当成全局最优证书。

**状态。** 本报告没有证明有效的 G_n 尾界。得到三个可直接进入主线的有限维结论：(i) 同输入去卷积响应的最优值包络自动局限在原信道的近最优区域，且该区域的亏损窗口显式；(ii) 即使扩大到复相位/一般置换，所有高效返回输入过滤仍保持秩，不能从实际秩约束最大态提取正局部信用；(iii) 实际退极化 Stinespring 像在任意低 Schmidt 秩扇区中的质量有指数小上界，因而 2609.28592 的低秩 triangular support 机制不能直接或按低秩小误差移植。最后给出完整参考下有限制备恒等式和目前仍缺少的比较。

## A1. 对象与净收益的精确记账

令 n 为偶数，A_n 为完整 SU(2) singlet，d=dim A_n，K=K_n=N_p^tensor n Ad_V_n，N_p=(1-p)id+(p/3)sum Ad_sigma，0<p<1/4。W:A_n→BE 为实际完整环境等距。

对任何信道 F，定义

\[
t_F(\rho)=2S(F\rho)-2S(F^c\rho)-S(\rho)
=2I_c(F,\rho)-S(\rho).
\tag{A1}
\]

\[
a=\max_\rho t_K(\rho),\qquad b=\max_\tau t_{K\otimes K}(\tau),
\quad G=b-2a.
\]

\[
\Xi(\tau)=t_{K\otimes K}(\tau)-t_K(\tau_1)-t_K(\tau_2),
\quad\delta_i=a-t_K(\tau_i),\quad g(\tau)=\Xi-\delta_1-\delta_2.
\tag{A2}
\]

给定一个真正的成功 ensemble p_h,tau_h，记 D_i=sum p_h t_K(tau_ih)−t_K(tau_i)，D_12=sum p_h t_KK(tau_h)−t_KK(tau)。则直接展开得

\[
\sum_hp_h\delta_i(\tau_{ih})=\delta_i(\tau_i)-D_i,
\quad\Xi(\tau)-\sum_hp_h\Xi(\tau_h)=D_1+D_2-D_{12},
\]
\[
\boxed{\sum_hp_h g(\tau_h)=g(\tau)+D_{12}.}
\tag{A3}
\]

所以 D_1+D_2 产生的原始相互作用下降会同时降低需要扣除的局部亏损。仅证明 Xi 下降不能证明净 G 下降。

对显式合法 sigma_i，若 C_i=t_K(sigma_i)−t_K(tau_i)≥0，则 C_i≤delta_i，因此

\[
\boxed{g(\tau)\le\Xi(\tau)-C_1-C_2.}
\tag{A4}
\]

这只是验收接口。把 sigma_i 定义成未知局部全局最大态，不是新结果。

## A2. 去卷积响应包络有一个显式的近最优窗口

本节适用于任何同输入退化比较，不依赖置换是二阶或一般酉。设 F 与 K 有相同输入，且对任意实际旁观信道 L 和任意输入，

\[
0\le t_{F\otimes L}(\rho)-t_{K\otimes L}(\rho)\le e.
\tag{A5}
\]

一般相位置换构造给 e=2H(q)，也可用 e≤2 hgeom(1/(M²−1))。记

\[
\ell_1(\rho)=t_F(\rho)-t_K(\rho),\qquad
\ell_{12}(\tau)=t_{F\otimes K}(\tau)-t_{K\otimes K}(\tau),
\]
\[
\alpha=a(F)-a,\qquad\beta=b(F,K)-b,
\]
\[
\delta(\rho)=a-t_K(\rho),\qquad\Delta(\tau)=b-t_{K\otimes K}(\tau).
\]

**定理 A2（精确局限）。**

\[
\boxed{
\alpha=\max_\rho\{\ell_1(\rho)-\delta(\rho)\},\qquad
\beta=\max_\tau\{\ell_{12}(\tau)-\Delta(\tau)\}.
}
\tag{A6}
\]

并且 0≤alpha,beta≤e。若 sigma_F 是 F 的任意最大态、tau_F 是 F⊗K 的任意最大态，则

\[
\boxed{
\delta(\sigma_F)=\ell_1(\sigma_F)-\alpha\le e-\alpha,
\qquad
\Delta(\tau_F)=\ell_{12}(\tau_F)-\beta\le e-\beta.
}
\tag{A7}
\]

证明：t_F=t_K+ell_1=a−delta+ell_1，取最大即 A6。原信道最大态给候选值 ell≥0，所以 alpha,beta 非负；A5 给上界 e。将最大态代入 A6 得 A7。所有最大值由有限维紧性和熵连续性存在。

因此外部局部重优化响应只需研究原 K 的 e-近最优输入，而不需研究所有输入。这没有假设联合最大态的边缘近最优。两者必须区分。

更一般地，若候选 sigma 满足 t_F(sigma)≥a(F)−xi，则

\[
\delta(\sigma)\le e-\alpha+\xi.
\tag{A8}
\]

这个有限窗口可以与此前近最优响应窗口连接。但连接只提供定性小泄漏，不能偷换成有效尾界。确切地，沿用 R=Q(N_p)，对任意 rho，I_c(K,rho)≤nR，而 ell_K=I(R:E)=I_c−t，所以

\[
\ell_K(\rho)\le nR-a+\delta(\rho).
\]
\[
\ell_K(\sigma_F)\le nR-a+e-\alpha.
\tag{A9}
\]

由 a/n→R 可得 ell_K(sigma_F)=o(n)（固定 e）；但是 nR−a 正是本研究所求的未知尾部。因此 A9 不能作为可计算的收敛速度。

## A3. 两个响应包络之间的精确缺口

定义 G(F,K)=b(F,K)−a(F)−a。则

\[
\boxed{G(F,K)-G=\beta-\alpha.}
\tag{A10}
\]

单独知道 alpha,beta∈[0,e] 不比较其符号或累计。产品候选也不能解决此点。令 sigma_F 达到 a(F)，sigma_K 达到 a，则

\[
\Delta(\sigma_F\otimes\sigma_K)
=b-[t_K(\sigma_F)+a]
=G+\delta(\sigma_F),
\]
\[
\ell_{12}(\sigma_F\otimes\sigma_K)=\ell_1(\sigma_F).
\]

所以将这个产品候选代入 beta 的包络，只给

\[
\beta\ge\alpha-G,
\tag{A11}
\]

即 G(F,K)≥0，仍是产品输入给出的平凡非负性。把该产品候选视为 joint e-近最优输入，相当于预先假定 G 足够小。

这是响应包络方法的精确剩余困难：它缩小了需要比较的输入区域，却尚未提供两个区域之间的实际算子约束。

## A4. 有限历史和终端比较的信用不能重复计算

若实际历史平均返回为 pi⊗tau_2，则在 joint 最大态上

\[
b-t_K(\pi)-t_K(\tau_2)=G+\delta(\pi)+\delta(\tau_2).
\tag{A12}
\]

换成显式合法 sigma_1,sigma_2 后，左侧精确变为

\[
\begin{aligned}
b-t_K(\sigma_1)-t_K(\sigma_2)
={}&[b-t_K(\pi)-t_K(\tau_2)]\\
&-[t_K(\sigma_1)-t_K(\pi)]
-[t_K(\sigma_2)-t_K(\tau_2)].
\end{aligned}
\tag{A13}
\]

因此外部局部重优化能减去的是明确候选态的真实得分提升。不能从“终端已随机化”再额外扣除未知 delta_pi 或 delta_tau2；也不能把同一段信用在相互作用收缩与最终比较中重复支付。

包络 A6 不单独给出这些候选态。若用 sigma_F 但没有明确构造或非循环认证，仍隐藏了全局优化。

## A5. 相位探针的代数完备性仍不能打开输入的秩

设一块输入 rho 的秩为 r。任意高效局部过滤叶都有一个累计输入算子 B_h，其未归一化输入是 B_h rho B_h†。因而

\[
\operatorname{rank}\rho_h\le\operatorname{rank}\rho=r.
\tag{A14}
\]

成功过滤 I±epsilon zU 在 epsilon<1 时可逆，因此在正概率成功叶上甚至等号成立。相位置换失败效应 eta I，失败同输入返回也不提高秩。累计有限树允许任意方向、任意复相位、任意正负分支与按历史选方向；结论不变。

对于联合输入 tau，若块 i 边缘支持为 P_i，则任何只操作另一块的条件边缘仍支持于 P_i。这可由 tau=(I⊗P_i)tau(I⊗P_i) 及条件 CP 映射直接看出。加上本块过滤，其边缘秩仍不超过原秩。

令

\[
a_r(K)=\max_{\operatorname{rank}\rho\le r}t_K(\rho),
\quad\rho_r\in\operatorname{argmax}_{\operatorname{rank}\rho\le r}t_K(\rho).
\]

**推论 A5。** 从 rho_r 出发，所有上述返回输入叶（包括最稀有的叶）满足

\[
t_K(\rho_h)\le a_r(K)=t_K(\rho_r).
\tag{A15}
\]

所以它们不能提供正局部信用。这个结论即使允许任意复输入过滤也成立；不只是实探针不可见性。

这不证明此类 rho_r 能作为实际 joint 近最优输入的边缘。它证明一个普适的“只要局部次优，就存在有限过滤改进”命题是错的。若要覆盖所有输入，选择器必须允许真正的秩打开制备，或者证明相关竞争区域不含这些障碍。

## A6. 在实际模型中，秩障碍不是空的

本节独立复核 R29 的关键机制，给出所有参数。

记

\[
h_4(p)=h_2(p)+p\log_2 3,\qquad
\beta=(2p/3)^n.
\]

随机 Pauli 混合给

\[
S(K\rho)\ge S(\rho),\quad S(K^c\rho)\le nh_4(p),
\]
\[
\boxed{S(\rho)-2nh_4(p)\le t_K(\rho)\le S(\rho).}
\tag{A16}
\]

第二个上界用 t=S−2I(R:E)。另外 N_p=lambda id+(1−lambda)R_{I/2}、lambda=1−4p/3，取所有位置 replacement 项，得 K(rho)≥beta I。

对任意 rho，令 epsilon 是其前 r 个本征值外的质量，sigma 为归一化前 r 谱截断，theta 为归一化正交尾。epsilon∈(0,1) 时 rho=(1−epsilon)sigma+epsilon theta。

Bob 项由相对熵非负：

\[
\begin{aligned}
S(K\rho)-S(K\sigma)
&=\varepsilon\operatorname{Tr}[(K\sigma-K\theta)\log_2 K\sigma]
-D(K\rho\|K\sigma)\\
&\le\varepsilon\log_2\beta^{-1}.
\end{aligned}
\]

环境凹性给 S(E rho)−S(E sigma)≥−epsilon S(E sigma)≥−epsilon n h4。正交谱熵恒等式给 S(rho)−S(sigma)=h2(epsilon)+epsilon[S(theta)−S(sigma)]≥h2(epsilon)−epsilon log r。因此

\[
\boxed{
t_K(\rho)\le t_K(\sigma)+C_{n,r}(p)\varepsilon-h_2(\varepsilon),
\quad C_{n,r}=2n\log_2\frac3{2p}+2nh_4(p)+\log_2 r.
}
\tag{A17}
\]

若 rho_r 达到 a_r，任意足够靠近 rho_r 的 rho 都有小尾质量 epsilon；而 t_K(sigma)≤a_r。取 epsilon≤2^(−C−1)，则 h2(epsilon)≥epsilon log(1/epsilon)≥epsilon(C+1)，故 t_K(rho)≤a_r−epsilon。epsilon=0 的 rank≤r 邻态也不超过 a_r。于是每个 rho_r 都是完整状态空间的非严格局部最大态。

秩为 1 时所有纯态 t_K=0，所以只要 a>0，所有纯态已是次优局部最大态。更强地，令 pi=I/d，取 log r<log d−2nh4，则

\[
t_K(\pi)-t_K(\rho_r)\ge\log_2 d-2nh_4(p)-\log_2r>0.
\tag{A18}
\]

当 h4(p)<1/4，取任意 2h4<alpha<1−2h4、r=floor 2^(alpha n)，大 n 时 a_r≥(alpha−2h4)n−O(1)>0，而 pi 给出广延有限改进 (1−2h4−alpha)n−O(log n)。这是一族实际高秩、正广延得分但次优的局部最大态。

式 A18 是合法的有限秩打开跳跃；A15 说明任何上述高效过滤叶都无法实现这种改进。它不证明 pi 普遍近最优——pi 的亏损仍可能广延。

局部障碍邻域随 n 指数缩小，不应把此处夸大成计算复杂性下界。

## A7. 有限制备恒等式：必须保留的非线性成本

对任意 ensemble {p_j,rho_j}，bar rho=sum p_j rho_j，令 chi_A=S(bar rho)−sum p_j S(rho_j)，chi_B、chi_E 类似。逐项展开 A1：

\[
\boxed{t_K(\bar\rho)-\sum_jp_jt_K(\rho_j)=2\chi_B-2\chi_E-\chi_A.}
\tag{A19}
\]

因 0≤chi_B,chi_E≤chi_A，有

\[
-3\chi_A\le t_K(\bar\rho)-\sum_jp_jt_K(\rho_j)\le\chi_A.
\tag{A20}
\]

特别是 rho_s=(1−s)rho+s sigma，

\[
s[t_K(\sigma)-t_K(\rho)]-3h_2(s)
\le t_K(\rho_s)-t_K(\rho)
\le s[t_K(\sigma)-t_K(\rho)]+h_2(s).
\tag{A21}
\]

这些式子保留实际环境，无需免费去相干。若 rho 是奇异局部最大态，远端 sigma 可以有高得分，但很小 s 的混合仍受 A17 的负熵奇异项阻挡。故有限步的合法性不意味着存在单调上升路径。

## A8. 新的实际几何：退极化像均匀高 Schmidt 秩

本节给出一个只使用实际权重的界，适用于整个物理输入空间，故也适用于完整 singlet。

置

\[
\lambda=1-4p/3\in(0,1),\qquad q=\frac{1+\lambda}{2}=1-2p/3<1.
\]

展开所有 replacement 位置：

\[
\mathcal N_p^{\otimes n}(\rho)
=\sum_{S\subseteq[n]}\lambda^{|S|}(1-\lambda)^{n-|S|}
\rho_S\otimes\frac{I_{S^c}}{2^{n-|S|}}.
\tag{A22}
\]

每个归一化 rho_S 满足 ||rho_S||∞≤1，故三角不等式给

\[
\boxed{
\|K_n(\rho)\|_\infty
\le\sum_S\lambda^{|S|}\left(\frac{1-\lambda}{2}\right)^{n-|S|}
=q^n.
}
\tag{A23}
\]

对纯输入 psi，Wpsi 的 Schmidt 概率是 K(psi) 的谱，所以每个 Schmidt 概率≤q^n。

同一个非零谱也属于 E(psi)。对混态作纯态分解并用算子范数凸性，可得完整实际环境同样满足

\[
\boxed{\|K_n^c(\rho)\|_\infty\le q^n.}
\tag{A23b}
\]

令 S⊂B⊗E 是任意一个其所有向量 Schmidt 秩≤r 的线性子空间，P_S 为正交投影。归一化二分向量的最佳 Schmidt 秩 r 近似重叠平方为前 r 个 Schmidt 概率之和（由 Schmidt 分解和奇异值变分原理），因此

\[
\|P_S W\psi\|^2
=\sup_{v\in S,\|v\|=1}|\langle v,W\psi\rangle|^2
\le\sum_{j=1}^r\lambda_j(K\psi)\le r q^n.
\]

纯态分解并平均，得到对每个输入 rho 都成立的

\[
\boxed{\operatorname{Tr}[P_S W\rho W^\dagger]\le\min\{1,rq^n\}.}
\tag{A24}
\]

例如，固定 distinguished 子空间 B0⊂B、E0⊂E，dimB0=r_B、dimE0=r_E，取

\[
S=(B_0\otimes E)+(B\otimes E_0).
\]

每个系数矩阵可写成一项只占 r_B 行和一项只占 r_E 列，秩≤r_B+r_E，故

\[
\boxed{\operatorname{Tr}[P_S W\rho W^\dagger]\le(r_B+r_E)q^n.}
\tag{A25}
\]

对这种 union 支撑还有更直接的独立证明。两个局部投影交换，故 P_S=P_B0⊗I+I⊗P_E0−P_B0⊗P_E0≤P_B0⊗I+I⊗P_E0。取期望并用 A23、A23b 即得 A25。B 与 E 分别核查了这一路径。

对 2609.28592 的 triangular support，r_B=r_E=1，得捕获质量≤2q^n，遗漏质量≥1−2q^n。对固定 p>0，此处实际像与任何这种低秩支撑的距离随 n 增长变大。若想捕获至少 1−epsilon 的质量，必须

\[
r_B+r_E\ge(1-\epsilon)q^{-n}.
\tag{A26}
\]

这精确排除了把该论文的低秩支撑准则当成实际 K_n 的近似正规形。它不排除借用其 log-det 熵比较技术，也不排除适应性分块后研究别的非低秩约束。

物理解释范围：W(A_n) 是一个每个纯向量都带有广延噪声纠缠的子空间；即使逻辑参考近乎与环境解耦，这个 Bob–环境背景纠缠仍可很大。因此原始环境熵、重构噪声或低 Schmidt 秩近似不能单独替代参考敏感的带符号得分比较。

## A9. 固定两个期望值的分解：可借用与不可借用

2609.28592 Lemma 4.3 使用标准 rank reduction：在 rank r≥2 支撑上，Hermitian 变化有 r² 个实自由度，固定 trace 与两个期望值只给三条线性约束，故可沿非零方向移动到两端边界并递归为纯态分解。

更一般地，m 个线性期望约束的可行态都可分解成满足相同约束、秩 r 满足 r²≤m+1 的极端态。证明：若 r²>m+1，支撑上存在非零 Hermitian H 满足全部 m+1 条齐次约束，从而沿 rho±tH 作非平凡可行分解；矛盾于极端性。紧凸集极端点分解完成结论。

但保持量子记忆边缘、乃至完整参考相关，通常不是两个标量约束；它需要一整套算子分量。简单反例：若 A 为一维、C 为混合 qubit，唯一态 rho_AC 的 C 边缘混合，不存在纯 AC 态保持该边缘。因而“两个能量/检验期望可保持”不能被提升成任意量子记忆下的纯态正规形。

本题最终还需保持 A2/R 与真实 B1E1 的交叉条件结构；当前未发现能将它压成常数多个标量的合法归约。

## A10. 文献核查与迁移范围

只采用一手原文。以下说明本 agent 实际读取范围，未声称通读每篇全部证明。

1. G. Liu–M. Hayashi, [2609.09731v1](https://arxiv.org/html/2609.09731v1), *Conditions for Global Optimality in Quantum Arimoto–Blahut Algorithms*. 读取摘要、III-D Lemmas 10–11/Theorem 12 和 III-E 的可行有限差分认证。核心使用的逻辑是：全局证书明确依赖目标凸性，且算法方向和真实梯度需符合约束几何。本 t_K 一般非凹，A6 不能由 AB 固定点代替。

2. F. Salek–M. Hayashi, [2610.18785v1](https://arxiv.org/html/2610.18785v1), *Relative-Entropy Geometry and Convergence in Nonconvex Wiretap Optimization*. 读取 §1 的 ordering/scope，§4.1–4.3、Propositions 4.1–4.2 的完整相对熵证明。可借用带符号熵差的精确有限变化、数据处理控制和“支撑面驻点”的谨慎解释。其编码变量为有限经典联合概率，目标与本题量子输入 t_K 不同；不能把其单调迭代或 less-noisy 全局定理直接移植。

3. Z. Tang–C. Zhu–G. Bai–X. Wang, [2609.28592v1](https://arxiv.org/html/2609.28592v1), *Classical Capacity and Entanglement Cost of the Amplitude Damping Channel*. 读取 §4 Theorems 4.1–4.2、Lemma 4.3 及 rank reduction 完整证明，§5.1 将支撑条件接入 Holevo 加性的逻辑。它依赖特殊 Stinespring support，研究的是 Holevo/formation，不是本 t_K；A23–A26 给出本实际模型中精确的低秩支撑迁移障碍。未独立重做 Appendix A 的完整 log-det 证明。

4. R29 的有限 Gibbs 恒等式及高秩局部极大态结论作为前置材料重新核查；本报告 A17 给出自足推导。一般量子 BA/Bregman 方法不声称为本轮新算法。

没有运行小 n 优化或 G_n 包络拟合。A1–A26 的结论均为解析有限维推导；其他 agent 同源交叉检查不等于外部同行评审。

## A11. 最终剩余问题

本轮对有限重优化得到的正面桥梁是 A6–A8：其相关输入确实位于原信道的显式近最优窗口，可以把已有窗口工具用在正确对象上。

不能闭合的地方也精确：还没有一种实际权重约束，把这个局部响应包络与原 joint 近最优区域相联系，并构造替代未知最优态的合法候选。高效过滤保持秩，低 Schmidt 秩支撑近似又与真实噪声像相反；仅扩大探针覆盖或改进驻点算法不足。

下一条有内容的新定理应当控制两类原信道近最优响应的差（A10），或直接对明确有限比较给 A4 的剩余量一个可累计上界。其误差不能含 nR−a_n、a(F) 的未知认证亏损，或未知 G(F,K)。本报告没有证明此定理。

## A12. 与 C 交叉核查：有限、统一的 BKM 响应包络

这一节采用 C 的真实去卷积价格公式，并独立核验其包络步骤与谱控制；不把固定 n 的小参数极限当成 n 一致估计。

设 U 为实际协变置换酉，m≥1 满足 K Ad_U≤_CP mK。取

\[
F_s=(1+s)K-sK\operatorname{Ad}_U,
\quad0\le s<1/(m-1),
\tag{A27}
\]

其中 m=1 的非平凡响应不存在（K Ad_U=K），可直接置全部响应为0。此处与环境预算参数的关系是 M²=1+1/s。

对输入 rho 的规范纯化 psi_RA，置

\[
\sigma=(id_R\otimes K)\psi,\quad
\sigma^U=(I_R\otimes\widehat U)\sigma(I_R\otimes\widehat U^\dagger),
\quad\delta=\sigma-\sigma^U,
\]
\[
\beta=\operatorname{Tr}_R\sigma,\quad\delta_B=\operatorname{Tr}_R\delta,
\quad\sigma_u=\sigma+u\delta,\quad\beta_u=\beta+u\delta_B.
\]

由完全正支配，sigma^U≤m sigma。故在共同支持上 sigma_u≥c_s sigma，c_s=1−s(m−1)>0，所有对数与 Hessian 都合法。定义

\[
J_U(\rho)=D(\sigma^U\|\sigma)-D(\beta^U\|\beta)\in[0,\log_2m].
\tag{A28}
\]

非负性来自部分迹 DPI；上界来自 sigma^U≤m sigma 的 max-relative-entropy 控制。

令自然对数 BKM 型

\[
Q_\omega(Y)=\int_0^\infty\operatorname{Tr}[Y(\omega+tI)^{-1}Y(\omega+tI)^{-1}]dt.
\]

输出酉保持 sigma 与 beta 的谱。由 S'=−Tr(delta log)/ln2 及 S''=−Q/ln2，可逐态精确积分为

\[
\ell_s(\rho):=t_{F_s}(\rho)-t_K(\rho)
=2sJ_U(\rho)+\frac2{\ln2}\int_0^s(s-u)
[Q_{\sigma_u}(\delta)-Q_{\beta_u}(\delta_B)]du.
\tag{A29}
\]

BKM 数据处理使被积差非负。置 a_m=max{1,m−1}，则 −a_m sigma≤delta≤a_m sigma。为了给不依赖输入最小本征值的上界，可用

\[
Q_{\sigma_u}(\delta)\le c_s^{-1}Q_\sigma(\delta)
\le c_s^{-1}\operatorname{Tr}(\delta\sigma^{-1}\delta)
\le a_m^2/c_s.
\]

第一步来自 resolvent 次序与正 Kronecker 二次型；第二步是 BKM≤RLD 二次型（在 sigma 本征基可由标量 logarithmic mean 比较验证）；最后一步写 H=sigma^−1/2 delta sigma^−1/2，||H||≤a_m，则 Tr(delta sigma^−1 delta)=Tr(sigma H²)≤a_m²。

因此

\[
\boxed{0\le\ell_s(\rho)-2sJ_U(\rho)
\le C_s s^2,\qquad C_s=\frac{a_m^2}{c_s\ln2}.}
\tag{A30}
\]

完整参考、任意实际旁观信道时，同一 CP 支配常数 m 保持，故同一界适用于 joint 响应。若 U 支持在固定 k 个实际位置上，可取 m≤r_p^(2k)，于是 C_s 不随总块长、输入谱或记忆维数增长。

这还给比通用随机酉 Shannon 成本更接近局部结构的有限界：

\[
\ell_s(\rho)\le 2s\log_2m+C_s s^2.
\tag{A31}
\]

其小 s 主项没有人工的 s log(1/s)。故 A7 的实际近最优窗口可取 e_s=min{2H(q),2s log m+C_s s²}。

现在定义保留亏损价格的两个有限包络：

\[
\mathcal A_1(s)=\max_\rho[2sJ_U^1(\rho)-\delta(\rho)],
\qquad
\mathcal A_{12}(s)=\max_\tau[2sJ_U^{12}(\tau)-\Delta(\tau)].
\tag{A32}
\]

对 A30 逐态取最大，并用 A6，得

\[
\mathcal A_1(s)\le\alpha(s)\le\mathcal A_1(s)+C_s s^2,
\quad
\mathcal A_{12}(s)\le\beta(s)\le\mathcal A_{12}(s)+C_s s^2.
\]
\[
\boxed{
\left|G(F_s,K)-G(K,K)-[\mathcal A_{12}(s)-\mathcal A_1(s)]\right|
\le C_s s^2.
}
\tag{A33}
\]

这里是 C_s 而非 2C_s：两个余项分别在同一个区间 [0,C_s s²] 内，它们之差绝对值≤C_s s²。A33 在上述局部支持条件下对 n 一致，但包络仍含未知最大化，只是精确有限接口，不是可计算的 G 证书。

**固定 n 的导数推论。** 由于 ell_s/(2s) 连续且由 A30 一致收敛到 J_U，后者在包括奇异输入的整个紧状态空间上连续。若 x_s 是扰动最大态，A31 给原目标亏损 O(s)，故任意收敛子列的极限都在原全局最大态集合。比较原最大态给下界、扰动最大态给上界，得

\[
\lim_{s\downarrow0}\frac{\alpha(s)}s
=2\max_{\rho\in\operatorname{argmax}t_K}J_U^1(\rho),
\quad
\lim_{s\downarrow0}\frac{\beta(s)}s
=2\max_{\tau\in\operatorname{argmax}t_{K\otimes K}}J_U^{12}(\tau).
\tag{A34}
\]

所有原最大态都必须保留，不能任取一个。该导数极限只对固定 n 成立；A30 的输入一致性不自动给近最优集合随 n 的稳定模数，所以 A34 不能直接跨尺度累计。A32–A33 是避免此交换极限问题的正确有限表述。

## A13. 与主控交叉核查：把辅助得分代价与相干信息正则化分开

为避免与 singlet 维数 d_n 冲突，用 P_n 表示新的罚项。定义

\[
c_n=\max_\rho I_c(K_n,\rho),\quad
c_{n,n}=\max_\tau I_c(K_n\otimes K_n,\tau),
\]
\[
P_n=c_n-a_n,\qquad P_{n,n}=c_{n,n}-b_n,\qquad
\mathcal S_n=c_{n,n}-2c_n\ge0.
\tag{A35}
\]

因为 t=I_c−ell，其中 ell=I(R:E)≥0，有

\[
\boxed{
P_n=\min_\rho\{[c_n-I_c(K_n,\rho)]+\ell_{K_n}(\rho)\}\ge0.
}
\tag{A36}
\]

若 rho 达到 a_n，则 A36 的两项分别都≤P_n。反之，只要明确构造某个 rho 使相干信息亏损≤u_n、泄漏≤v_n，就有 P_n≤u_n+v_n。联合版本相同。

逐项代入得严格分解

\[
\boxed{G_n=\mathcal S_n+2P_n-P_{n,n}.}
\tag{A37}
\]

沿用 R=Q(N_p) 和 a_n/n→R，a_n≤c_n≤nR，因而 c_n/n→R、P_n/n→0，但没有有效速度。

\[
\boxed{R-\frac{a_n}{n}=
\left(R-\frac{c_n}{n}\right)+\frac{P_n}{n}.}
\tag{A38}
\]

这说明 G_n 同时包含真正的相干信息联合收益和本辅助得分的输入熵/泄漏罚项曲率。即使相干信息已知可加，G_n 也不必为零；反过来，控制 P_n 仍不控制相干信息正则化尾。若找到针对 R 的直接 converse，可以绕开某一种 G_n 尾界形式。

这个结构只做目标诊断；P_n、c_n 和剩余容量亏损都不能作为未经计算的最终误差常数。

## A14. 与 C 交叉核查：一个能精确识别 G 机制的全块长例子

**本节是不同于实际 K_n 的解析模型。** 它不能给出本退极化 singlet 问题的尾界；它解释为什么必须区分 A37 中的相干信息收益和辅助得分罚项。

取 qubit 信道

\[
F=\tfrac12\operatorname{id}\oplus\tfrac12\Delta_X,
\qquad\Delta_X(\rho)=\sum_{x=\pm}|x\rangle\langle x|\rho|x\rangle\langle x|,
\tag{A39}
\]

两个正交分支旗标在实际 Bob 与环境均保留。identity 分支的互补为固定纯态，Delta_X 的互补等价于记录 X 测量结果。单次 I_c(F,rho)=S(rho)/2，所以 t_F≡0、a_1=0；相干信息容量却已可加，为每次1/2。

对 n 次 F，令 S 为 identity 位置集合，M=|S|~Bin(n,1/2)。其余位置 dephase_X 并给共同记录 X_{S^c}。保留旗标及真正的互补输出，可精确写成

\[
I_c(F^{\otimes n},\rho)
=\mathbb E_S\sum_xp(x)S(\rho_{A_S|X_{S^c}=x}).
\tag{A40}
\]

对每个 S，X_{S^c} 是有效的秩一输入测量，后验完整输入熵恰为 S(rho_{A_S|x})。用输入纯化 R，sum_xp_x S(rho_{A_S|x})=S(rho)−I(R:X_{S^c})≤S(rho)；另由维数它≤|S|。因此记 s=S(rho)，

\[
t_{F^{\otimes n}}(\rho)\le 2\mathbb E\min\{s,M\}-s
=\frac n2-\mathbb E|M-s|.
\tag{A41}
\]

绝对偏差在二项分布中位数处最小。取整数 k=floor(n/2)，定义

\[
U_n=\frac n2-\mathbb E|M-k|.
\]

则 a_n(F)≤U_n。现在构造接近它的合法输入，整个论证不使用小 n 扫描。

令 G 为满行秩 k×n 二元矩阵，C_G={uG:u∈F_2^k}。在计算 Z 基取

\[
\rho_G=2^{-k}\sum_{u\in\mathbb F_2^k}|uG\rangle\langle uG|.
\tag{A42}
\]

其输入熵为 k。对任意 S，Z 对角输入上 X_{S^c} 的结果均匀且与码字无关，所以条件 A_S 的熵是 rank(G_S)。由 A40，

\[
t_{F^{\otimes n}}(\rho_G)=2\mathbb E_S\operatorname{rank}(G_S)-k.
\tag{A43}
\]

为证明存在好 G，先取全部 k×n 矩阵的均匀分布（未条件化）。对固定 |S|=m，G_S 为 iid 二元矩阵。若 m≥k，令 D=k−rank(G_S)。核向量第一矩给

\[
\mathbb E(2^D-1)=(2^k-1)2^{-m}\le2^{k-m}.
\]

因为非负整数 D≤2^D−1，ED≤2^{k−m}。若 m≤k，对转置使用同一论证。因此总有

\[
\mathbb E_G[\min(k,m)-\operatorname{rank}(G_S)]\le2^{-|k-m|}.
\tag{A44}
\]

对全部 n 列，union bound 给 Pr(rankG<k)≤(2^k−1)2^−n<2^{k−n}。条件化到满行秩后，非负亏损平均最多除以 1−2^{k−n}。记 p_n^*=max_m Pr(M=m)，则

\[
\mathbb E_{G\mid\mathrm{full}}\mathbb E_S
[\min(k,M)-\operatorname{rank}(G_S)]
\le\frac{\sum_m\Pr(M=m)2^{-|m-k|}}{1-2^{k-n}}
\le\frac{3p_n^*}{1-2^{k-n}}.
\]

故至少有一个明确存在的满秩二元码满足

\[
\boxed{
U_n-\frac{6p_n^*}{1-2^{k-n}}
\le a_n(F)\le U_n.
}
\tag{A45}
\]

这里下界来自概率存在法；可枚举寻找，但未声称其算法高效。p_n^*=O(n^−1/2)，误差已经为 O(n^−1/2)，无需 O(1) 松弛。

二项分布的精确中心偏差为

\[
\mathbb E|M-n/2|=
\begin{cases}
m\binom{2m}{m}/2^{2m},&n=2m,\\
(2m+1)\binom{2m}{m}/2^{2m+1},&n=2m+1.
\end{cases}
\tag{A46}
\]

奇数 n 的任一 s∈[m,m+1] 都给同一偏差，因此可用 n/2 代替 k。Stirling 展开得

\[
\boxed{a_n(F)=\frac n2-\sqrt{\frac n{2\pi}}+O(n^{-1/2}).}
\tag{A47}
\]

另一方面 c_n(F)=n/2：A40≤E|S|=n/2，最大混合输入达到。于是这个模型的相干信息没有联合收益，mathcal S_n=0，而

\[
P_n(F)=\sqrt{\frac n{2\pi}}+O(n^{-1/2}).
\]

其 block 空间没有 singlet/fusion 限制，所以 b_n(F)=a_{2n}(F)，

\[
\boxed{G_n(F)=\frac{\sqrt2-1}{\sqrt\pi}\sqrt n+O(n^{-1/2}),}
\tag{A48}
\]
\[
T_G(n,F)=\frac12-\frac{a_n(F)}n
=\frac1{\sqrt{2\pi n}}+O(n^{-3/2}).
\tag{A49}
\]

本模型的尾形状来自独立分支数量的中心波动与编码秩阈值，而非从低阶数值包络猜测。在原 K_n 上，是否有相似的“近最优相干信息与低泄漏同时实现”的有限块波动机制，仍需利用真正的 Pauli 权重、码空间与完整参考约束证明，不能按类比推出。

