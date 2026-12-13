# 第31轮 E：一般性对抗审查与实际模型的范围结论

日期：2026-10-25。所有熵、相对熵及信息方差用 log₂；BKM 核用自然对数。本稿给出内部独立核查，不声称文献优先权，也不替代外部同行评审。

**结论状态。** 原实际 singlet 退极化信道的有效 G_n 尾界及最终 tight m/n 仍未闭合。本轮没有做低块长优化扫描或包络拟合。E 核查了 A/B/C/D 的主要新公式；另外给出实际模型的三个一般范围结果：全路径响应缺陷的守恒面积、固定正噪声下的开秩熵势垒、以及朴素顺序环境划分违反 GEAT 非信号条件的具体 singlet 构造。

## E1. 模型与净收益

令

\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\quad 0<p<\frac14,
\qquad K_n=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n},
\]

其中 V_n 保留完整 singlet 输入 A_n，d_n=dim A_n=Catalan(n/2)。对任意信道 F 与完整输入纯化 R，

\[
t_F(\rho)=2I_c(F,\rho)-S(\rho)=S(\rho)-2\ell_F(\rho),\quad \ell_F=I(R:E).
\tag{E1}
\]

定义 a_n=max t_K，b_n=max_{tau on A_n tensor A_n}t_KK，G_n=b_n-2a_n。对联合 tau，令 delta_i=a_n-t_K(tau_i)，则

\[
g_n(\tau)=t_{KK}(\tau)-2a_n
=-I(A_1:A_2)+2(\ell_1+\ell_2-\ell_{12})-\delta_1-\delta_2.
\tag{E2}
\]

这里局部参考是 RA_2 或 RA_1，联合参考是 R，不能在两者之间删去实际的另一个块。

## E2. 完整加噪路径的总面积：系数是 2I_A

把物理参数扩展为审查用的退极化半群

\[
p(u)=\frac34(1-e^{-4u}),\qquad K_{n,u}=\mathcal N_{p(u)}^{\otimes n}\operatorname{Ad}_{V_n},\quad u\ge0.
\]

目标仍在 p<1/4；u→infinity 只作为同一实际半群的数学端点检验，不是增加通信资源。

对输出态 sigma_RB、beta=Tr_R sigma 和单位置 Pauli V，令

\[
J_V=D(\sigma^V\Vert\sigma)-D(\beta^V\Vert\beta)\ge0.
\]

全部位点方向的和记 mathscr J_n，两个块的和记 mathscr J_nn。固定任意联合输入 tau，定义

\[
\mathscr D_n(u;\tau)
=\mathscr J_n(u,\tau_1)+\mathscr J_n(u,\tau_2)-\mathscr J_{n,n}(u,\tau).
\tag{E3}
\]

同输入的两次相对熵 DPI 缺陷给每个局部方向 J_local>=J_joint，因此 D>=0。固定输入的实际噪声导数为 d t/du=-2 mathscr J。由此

\[
\Xi_u(\tau):=t_{K_uK_u}(\tau)-t_{K_u}(\tau_1)-t_{K_u}(\tau_2),
\qquad \Xi'_u=2\mathscr D_n(u;\tau)\ge0.
\tag{E4}
\]

无噪声时 t=S，所以 Xi_0=-I_A。完全退极化时 I_c=-S、ell=2S，**t=-3S**，所以 Xi_infinity=3I_A。于是

\[
\boxed{\int_0^\infty\mathscr D_n(u;\tau)\,du=2I(A_1:A_2)_\tau.}
\tag{E5}
\]

另一直接证明是 int mathscr J_n=ell_infinity=2S(tau_i)，int mathscr J_nn=2S(tau)。积分端点合法：对每个 Pauli 方向，实际 CP 权重比给

\[
J_V\le\log_2m(u),\qquad m(u)=\frac{3[1-p(u)]}{p(u)}.
\]

在 u→0 时 log m=O(log(1/u))，在 u→infinity 时 log m=O(e^{-4u})，均可积。此论证对固定 n、任意输入秩有效，不借用输入最小本征值。

因而有限目标噪声满足

\[
\Xi_{u_p}=-I_A+2\int_0^{u_p}\mathscr D_n\,du,
\qquad
g_n=-I_A+2\int_0^{u_p}\mathscr D_n\,du-\delta_1-\delta_2.
\tag{E6}
\]

**含义。** 全路径缺陷面积只由输入相关决定。仅控制总面积，不控制其中多少出现在目标窗口，以及它与 delta_i 的同步，就无法控制净收益。初期内部讨论曾把 replacer 的 t 写成 -S，A 及时指出；本稿与全部最终报告均采用正确的 -3S，面积系数为 2I_A。

### E2.1 原实际模型中，广延响应缺陷不等于正净收益

取两个逻辑块之间的纯最大纠缠输入 tau=Phi_d，其边缘为 pi=I/d。联合参考平凡，因此所有联合 J=0、ell_12=0、t_KK(tau)=0。于是

\[
\int_0^{u_p}\mathscr D_n\,du=2\ell_K(\pi),\qquad g_n(\Phi_d)=-2a_n\le0.
\tag{E7}
\]

后一个不等式因为任何纯局部输入都给 t=0。

设 lambda=1-4p/3，q=(1+lambda)/2=1-2p/3。展开独立退极化的正项，

\[
\mathcal N_p^{\otimes n}(\rho)=\sum_{S\subset[n]}\lambda^{|S|}(1-\lambda)^{n-|S|}\rho_S\otimes I/2^{n-|S|},
\]

逐项用 ||rho_S||_infinity<=1，得到 ||K rho||_infinity<=q^n。纯输入时 Bob 与环境非零谱相同，混态再用凸性，得到 ||K^c rho||_infinity<=q^n。因此

\[
S(K^c\pi)\ge-n\log_2q,\qquad
\ell_K(\pi)=\log_2d_n+S(K^c\pi)-S(K\pi)
\ge\log_2d_n-n-n\log_2q.
\]

中心二项系数至少 2^n/(n+1)，故 d_n>=2^n/[(n+1)(n/2+1)]。最终

\[
\boxed{
\int_0^{u_p}\mathscr D_n\,du
\ge-2n\log_2(1-2p/3)
-2\log_2[(n+1)(n/2+1)].
}
\tag{E8}
\]

对每个固定 p>0，右侧为正线性规模减去 O(log n)，但净收益始终非正。这不反驳“正净收益迫使可支付响应”的正向猜想；它排除用原始缺陷面积本身代替净收益，或把所有大响应态都当成竞争者。

## E3. 实际开秩熵势垒及统一近纯邻域

### E3.1 任意固定直线开秩方向

取任意 rho、sigma，rho_epsilon=(1-epsilon)rho+epsilon sigma。对任意态 X、Y，谱扰动在 ker X 上的一阶新质量是 Tr(P_kerX Y)，因而

\[
S((1-\epsilon)X+\epsilon Y)-S(X)
=\operatorname{Tr}(P_{\ker X}Y)\epsilon\log_2(1/\epsilon)+O(\epsilon).
\tag{E9}
\]

非零原谱贡献光滑 O(epsilon)，核中的一阶新本征值贡献所示对数项；核中一阶仍为0的本征值不改变该系数。

实际 Bob 输出有统一正下界

\[
K\rho\succeq\mu I_B,\qquad \mu=(2p/3)^n,
\tag{E10}
\]

因为产品退极化的全 replacer 项已经给出这个正项。所以 Bob 熵无 epsilon log 项。令

\[
q_A=\operatorname{Tr}(P_{\ker\rho}\sigma),\qquad
q_E=\operatorname{Tr}(P_{\ker K^c\rho}K^c\sigma)\ge0.
\]

把 (E9) 代入 t=2S_B-2S_E-S_A，得到

\[
\boxed{t_K(\rho_\epsilon)-t_K(\rho)
=-(q_A+2q_E)\epsilon\log_2(1/\epsilon)+O_{\rho,\sigma,n,p}(\epsilon).}
\tag{E11}
\]

因此 q_A>0 的微小直线开秩方向必先降低得分。该符号由实际正噪声和 -S_A 项共同决定；不能直接移植只研究 I_c 的正扰动判据。C 已独立复核此式。

### E3.2 主控提出、E 独立核查的统一近纯阈值

取任意纯 psi，任意与 psi 正交支持的 sigma，以及

\[
\rho=(1-\epsilon)|\psi\rangle\langle\psi|+\epsilon\sigma,
\qquad L_p=\log_2\frac3{2p}.
\]

沿 Bob 混合路径 B_s，B_s>=mu I，且其本征值不超过1。对 traceless normalized-state difference Delta，正质量至多1，所以

\[
\frac d{ds}S(B_s)=-\operatorname{Tr}\Delta\log_2B_s
\le\operatorname{range}(-\log_2B_s)\le\log_2(1/\mu)=nL_p.
\]

积分得到 S_B(rho)-S_B(psi)<=epsilon nL_p。环境熵凹性给

\[
S_E(\rho)\ge(1-\epsilon)S_E(\psi)+\epsilon S_E(\sigma)
\ge S_E(\psi)-\epsilon n,
\]

因为纯输入 S_E(psi)=S_B(psi)<=n。输入正交谱给 S(rho)=h_2(epsilon)+epsilon S(sigma)。因此

\[
\boxed{t_K(\rho)\le 2\epsilon n(L_p+1)-h_2(\epsilon).}
\tag{E12}
\]

由 h_2(epsilon)>epsilon log₂(1/epsilon)，对于

\[
0<\epsilon\le\epsilon_*(n,p):=2^{-2n(L_p+1)},
\]

所有这样的混态均有 t_K(rho)<0，而纯态得分为0。这是整个纯态流形附近的统一谱邻域结论，不仅是某条射线。

另一方面 K 是物理随机酉信道的 singlet 限制，故 S(K pi)>=S(pi)=log d_n。环境的 Pauli 基对角概率为真实误差分布 w_P，故

\[
S(K^c\pi)\le H(w_P)=n h_4(p),\qquad h_4(p)=h_2(p)+p\log_2 3.
\]

于是

\[
\boxed{a_n\ge t_K(\pi)\ge\log_2d_n-2n h_4(p).}
\tag{E13}
\]

任意固定 h_4(p)<1/2 的噪声下，大 n 全局最优值为广延正数，然而纯态邻域中的非纯态得分严格负。故“局部微小开秩必能找到有用信用”在真实模型中错误。阈值 epsilon_* 很小、随 n 指数衰减，本结论不是优化算法的复杂度下界，也不排除有限幅度重优化。

## E4. B 的共同实际检验差：恒等式正确，但没有自动输入 steering

假设第一块有同一实际 CP 分解

\[
K=\sum_jw_j\operatorname{Ad}_{U_j}K+qF,\qquad q=1-\sum_jw_j>0.
\tag{E14}
\]

同一环境仪器记录 H；全部分支输入效应分别 w_j I、qI。令 L_local=t_F(tau_1)-t_K(tau_1)，L_joint=t_FK(tau)-t_KK(tau)。旗标相干信息恒等式给

\[
qL_{\rm local}/2=I(RA_2:H|B_1),\qquad
qL_{\rm joint}/2=I(R:H|B_1B_2).
\]

对实际 W_2:A_2→B_2E_2 用等距不变性，再用链式法则，

\[
\begin{aligned}
I(RA_2:H|B_1)
&=I(RB_2E_2:H|B_1)\\
&=I(B_2:H|B_1)+I(R:H|B_1B_2)+I(E_2:H|RB_1B_2).
\end{aligned}
\]

所以

\[
\boxed{\frac q2(L_{\rm local}-L_{\rm joint})
=I(B_2:H|B_1)+I(E_2:H|RB_1B_2)\ge0.}
\tag{E15}
\]

所有 H 必须来自同一个实际仪器；B_2 仍为实际有噪声输出。CP Radon–Nikodym 的平方根效应给高效条件浴实现，故不需要额外参考操作。

但标量输入效应同时意味着，对未触及的完整 A_2R，

\[
\boxed{\rho_{A_2RH}=\rho_{A_2R}\otimes p_H.}
\tag{E16}
\]

证明：对任意 A_2R 可观测 O，第 h 分支期望恰为 p_h Tr(O rho_A2R)。因此 H 本身不改变第二块条件输入，不能把 (E15) 的正输出条件相关直接称为已提取的局部准备信用。改为平衡测量基会改变输入效应，必须重新计算实际支付。

## E5. B 的 trace-norm pinching kernel 字典：完整参考下成立

本节核查 B 从 Beigi–Mehrabi 2610.28902v1 §6.2 Eq.(152) 移植的表示。对任意 Bob 自伴酉 Z（实际物理 Pauli 直接满足论文 qubit 假设），定义

\[
\omega_0=\Delta_Z\omega,\quad A=\omega-\omega_0,\quad
K_\omega(x)=\|A-x\omega_0\|_1-x,\quad 0\le x\le1.
\tag{E17}
\]

限制到 supp omega_0，omega_0>0，ZAZ=-A，-omega_0<=A<=omega_0。故 K>=0，且 x>=1 时 K=0。论文的自然对数积分表示为

\[
S(\omega_0)-S(\omega_0+rA)
=r^2\int_0^1\frac{K_\omega(x)}{1-r^2x^2}\,dx,\quad 0\le r\le1.
\tag{E18}
\]

完整参考 sigma_RB 与 beta=Tr_R sigma 给 pointwise kernel

\[
k_{\rm ref}(x)=K_\sigma(x)-K_\beta(x)\ge0,
\tag{E19}
\]

因为部分迹对 Hermitian trace norm 收缩，且部分迹与 Bob pinching 相容。于是

\[
\boxed{I_c(\mathcal P_{Z,r}K,\rho)-I_c(\Delta_ZK,\rho)
=\frac{r^2}{\ln2}\int_0^1\frac{k_{\rm ref}(x)}{1-r^2x^2}\,dx.}
\tag{E20}
\]

对于同一 tau 的 local 和 joint 参考，处理 A_2→B_2 与 trace B_2 两个 CPTP 映射分别缩短 trace norm，故

\[
k_{\rm local}-k_{\rm joint}
=(K_{\sigma_{\rm local}}-K_{\sigma_{\rm joint}})
+(K_{\beta_{\rm joint}}-K_{\beta_{\rm local}})\ge0
\quad\text{逐点}.
\tag{E21}
\]

对实际 p>0，sigma 在 supp rho_R tensor B 上忠实。sigma、ZsigmaZ 均忠实，故

\[
\eta=\|\omega_0^{-1/2}A\omega_0^{-1/2}\|<1.
\]

于是 K_omega(x)=0 对 x>=eta，r=1 端的导数积分没有隐藏奇异。由 (E20) 微分，并注意 F_s 的有效 r=1+2s、L=2 Ic 差，得到

\[
\boxed{J_Z(\rho)=\frac4{\ln2}\int_0^1\frac{k_{\rm ref}(x)}{(1-x^2)^2}\,dx.}
\tag{E22}
\]

系数4已独立核查。一般奇异 root 只保证 r<1 的光滑性和 r→1 熵连续；J_Z 可能无穷，不能无条件声称有限。该表示同样没有把局部／联合不同优化器之间的比较变成已知不等式。

## E6. C 的局部凹代理、对偶与相关 anchor 审查

令 E=K^c，eta 在全局环境支持 supp E(I) 上忠实，sigma>0。定义

\[
F_{\sigma,\eta}(\omega)=2S(K\omega)+\operatorname{Tr}\omega\log_2\sigma+2\operatorname{Tr}(E\omega)\log_2\eta.
\]

直接展开有

\[
t_K-F_{\sigma,\eta}=D(\omega\Vert\sigma)+2D(E\omega\Vert\eta)\ge0.
\tag{E23}
\]

F 凹。取 sigma_nu=(1-nu)rho+nu pi、eta_nu=E sigma_nu，则根松弛 d_nu=t(rho)-F_nu(rho)<=-3log₂(1-nu)。因此任意显式候选 omega 给真实信用

\[
t_K(\omega)-t_K(\rho)\ge F_\nu(\omega)-F_\nu(\rho)-d_\nu.
\tag{E24}
\]

不能丢掉 d_nu，不能从 minorization 迭代单调性推断原非凹问题全局最优。

### E6.1 Gibbs 对偶和有限方向

令 H=log₂sigma+2E†log₂eta，M=max_omega F。熵 Gibbs 变分与 Sion minimax（输入态域紧）给

\[
\boxed{M=\inf_{Y=Y^\dagger}[2\log_2\operatorname{Tr}2^Y+
\lambda_{\max}(H-2K^\dagger Y)].}
\tag{E25}
\]

若 omega_* 是代理优化器，B_*=Komega_*>0，则 Y_*=log₂B_* 达到对偶；最优性给

\[
S_*=MI-H+2K^\dagger\log_2B_*\succeq0,\quad S_*\omega_*=0.
\tag{E26}
\]

任意 Y 是代理极值上界，任意显式 omega 是下界，两者方向不可调换。

对 B=Krho、C=K|v><v|、Delta=C-B，chi=Tr(Delta B^{-1}Delta)，G_nu=H_nu-2K†log₂B，gamma=Tr[(|v><v|-rho)G_nu]。令 c(epsilon)=epsilon+(1-epsilon)ln(1-epsilon)。由相对熵精确展开与 BKM<=RLD，

\[
F_\nu(\omega_\epsilon)-F_\nu(\rho)
=\epsilon\gamma-2D(B+\epsilon\Delta\Vert B),
\]
\[
D(B+\epsilon\Delta\Vert B)
\le\frac\chi{\ln2}\int_0^\epsilon\frac{\epsilon-s}{1-s}ds
=\frac\chi{\ln2}c(\epsilon).
\]

故 C 的有限证书

\[
t_K(\omega_\epsilon)-t_K(\rho)
\ge\epsilon\gamma-\frac{2\chi}{\ln2}c(\epsilon)-d_\nu
\tag{E27}
\]

系数正确。gamma,chi>0 时 epsilon_*=1-exp[-gamma ln2/(2chi)]；chi=0 时单独用线性项。最坏 chi 可随 n 指数增长，不构成统一信用下界。

### E6.2 产品代理精确可加，但真实 anchor 选择仍非凸

产品参考给

\[
F_{12}(\tau)=F_1(\tau_1)+F_2(\tau_2)-2I(B_1:B_2),\quad M_{12}=M_1+M_2.
\tag{E28}
\]

对忠实相关参考 sigma_12，令 eta_12=E_1E_2 sigma_12，定义

\[
\mathcal C_\sigma=\log_2\sigma_{12}-\log_2(\sigma_1\otimes\sigma_2)
+2(E_1\otimes E_2)^\dagger[\log_2\eta_{12}-\log_2(\eta_1\otimes\eta_2)].
\]

代入联合 Gibbs 对偶并选择 Y=log₂B_1 tensor I+I tensor log₂B_2，得到

\[
\boxed{M_{12}(\sigma_{12})-M_1-M_2
\le\lambda_{\max}(\mathcal C_\sigma-S_1\otimes I-I\otimes S_2).}
\tag{E29}
\]

这里 Tr2^Y=1，局部 PSD 余量的符号均为负。若以未知联合优化器平滑构造相关参考，额外根松弛不超过 -3log₂(1-nu)；但参考依赖未知优化器和相关算子谱都仍须控制。这是正确接口，不是已获 converse。

### E6.3 小平滑不能统一逃离实际秩陷阱

若 rho 是 rank<=r 域中的真实最大态，C 证明 M_K(sigma_nu)→t_K(rho)；E 已独立核查。关键步骤：代理优化输入 omega_nu 的 P_kerρ 质量 q_nu 满足

\[
F_\nu(\omega_\nu)\le2\log_2d_B+q_\nu\log_2(\nu/d_A),
\]

根贴合的有限下界迫 q_nu→0。任意聚点 omega_0 支持于 rho，且 Eomega_0 支持于 Erho。用连续截断 f_L(x)=max(log₂x,-L) 证明 Tr X log Y 的上半连续性，得

\[
\limsup M_K(\sigma_\nu)\le F_{\rho,E\rho}(\omega_0)\le t_K(\omega_0)\le t_K(\rho).
\]

反向由根贴合趋零给出。此结论不排除某个有限 nu 的有用比较，只排除“取足够小平滑就保证正信用”的普适论证。

### E6.4 自由交换外层 sup/inf 会丢失广延量

C 的精确表示 a(K)=sup_{sigma>0}inf_Y Phi(sigma,Y)，其中 Phi 是 (E25) 的目标。若自由交换为 inf_Y sup_sigma，则

\[
\boxed{\inf_Y\sup_{\sigma>0}\Phi(\sigma,Y)
=2\inf_{\zeta>0,\operatorname{Tr}\zeta=1}\max_{\psi\text{ pure}}
D(K\psi\Vert\zeta).}
\tag{E30}
\]

证明：对固定纯 psi，KL 非负给 sup_sigma[<psi|log sigma|psi>+2Tr(Epsi)log(E sigma)]=-2S(Epsi)，由 sigma→psi 平滑饱和；纯输入 S(Epsi)=S(Kpsi)，再设 zeta=2^Y/Tr2^Y 即得。identity channel 的真实 a=log d，而交换后的值为2log d。这只是外层交换方法的范围反例，不是 p>0 原信道的反例。

## E7. D 的有限相对熵 decoupling→辅助得分：核查通过

D 使用 Berta–Cheng–Yao 2602.17430v2 Theorem3。对给定输入纯化经实际 W 后的 omega_RBE，令

\[
h_s=-\widetilde D_{1+s}(\omega_{RE}\Vert I_R\otimes\omega_E),\quad0<s\le1.
\]

对 k 个独立副本，把虚拟参考 R^k 零填充到 D' 可被整数 M 整除的维数，Haar U 后作等秩 M 投影块；每块仅一个 Kraus A_h:R'→C。完整测量通道 T 输出 C,H。

其 normalized Choi 条件于 H 是秩 M 最大纠缠纯态，因此

\[
\widetilde H_{1+s}(A'|CH)_{\operatorname{Choi}(T)}=-\log_2M.
\]

零填充不改变原 h_s。文献 Theorem3 给

\[
\mathbb E_U D(\Omega_{CHE}\Vert\pi_C\otimes\pi_H\otimes\omega_E^{\otimes k})
\le2G_s M^s2^{-ks h_s}.
\tag{E31}
\]

对任意 U，D 的经典旗标链式分解至少为

\[
\sum_hp_h[\log_2M-S(C_h)+I(C:E)_h].
\]

每个条件分支 C B^k E^k 纯，且输入为合法 singlet σ_h，所以

\[
t_{K_n^{\otimes k}}(\sigma_h)=S(C_h)-2I(C:E)_h
\ge\log_2M-2[\log_2M-S(C_h)+I(C:E)_h].
\]

这里使用 S(C_h)<=log M。平均后必有合法分支达到平均下界；A_n^tensor k 嵌入 A_kn，故

\[
\boxed{a_{kn}\ge\log_2M-4G_s M^s2^{-ks h_s}.}
\tag{E32}
\]

U 只作用虚拟纯化参考作为输入存在性证明，没有授予通信任务参考操作、额外纠缠、免费后选或解码资源。每个投影块一个 Kraus 保证条件纯性；一般多 Kraus 分支不能未经说明沿用。

该定理给相对于一个已给定块输入的有效得分转换。它不提供 R-c_n/n 的 converse；想在 k=1 对全 n 优化器统一接近 I_c，仍需实际条件 Rényi 信息谱控制。D 已保留此限制。

### E7.1 D 的谱无关条件 Rényi 逼近：独立完整证明

D 随后提出一个不依赖输入最小本征值或环境维数的逼近引理，E 已逐项核查。设 rho_RE 为任意态，d=dim R>=2，sigma=I_R tensor rho_E。标准 pinching 不等式给 rho<=d sigma：先对 R 的 d 个基投影作 pinching，再用各对角块不超过其总和 rho_E。

设 rho 的正本征值 lambda_i、本征向量 u_i，sigma 的正本征值 mu_j、本征向量 v_j。定义 Nussbaum–Szkoła 分布及自然对数变量

\[
P_{ij}=\lambda_i|\langle u_i|v_j\rangle|^2,\quad
Z_{ij}=\ln\lambda_i-\ln\mu_j.
\]

支持包含保证分布上无 mu_j=0 的问题。由 rho<=d sigma，令 A=sigma^{-1/2}rho sigma^{-1/2}<=dI，则

\[
\mathbb Ee^Z=\operatorname{Tr}(\rho^2\sigma^{-1})=\operatorname{Tr}(\sigma A^2)\le d,
\qquad
\mathbb Ee^{-Z}=\operatorname{Tr}(P_{\operatorname{supp}\rho}\sigma)\le d.
\]

取 L=ln(2d)>1，concavity of x^(1/L) 与 Jensen 给

\[
\mathbb Ee^{|Z|/L}\le(2d)^{1/L}=e,\qquad \mathbb E|Z|\le L.
\]

令 Y=Z-EZ。Cauchy–Schwarz（或 concavity）进一步给 E exp(|Y|/(2L))<=e。因此 E|Y|^k<=e k!(2L)^k；由于 EY=0，对 0<s<=1/(4L)，

\[
\mathbb Ee^{sY}
\le1+\frac{e(2Ls)^2}{1-2Ls}\le1+8eL^2s^2.
\]

Petz Rényi divergence 的 moment 表示与 log(1+x)<=x 得

\[
D_{1+s}^{\rm Petz}(\rho\Vert\sigma)-D(\rho\Vert\sigma)
\le\frac{8eL^2}{\ln2}s.
\]

Araki–Lieb–Thirring 给 sandwiched D<=Petz D（alpha>1），所以对于实际纯 RBE 输出，

\[
\boxed{h_s(\rho)\ge I_c(K_n,\rho)-C_d s,\qquad
C_d=\frac{8e}{\ln2}\ln^2(2d),\quad0<s\le\frac1{4\ln(2d)}.}
\tag{E32a}
\]

d=1 时参考平凡，h_s=I_c=0，可单独处理。该引理的 d 依赖是 log² d，而非某个输入谱地板；没有声称任意相关输入的方差是 O(n)，其代价允许 O(n²)。

### E7.2 从引理导出的统一两尺度得分转换

给 k>=1，令 s=1/(4L sqrt(k))、r=I_c-2C_d s。若 r<=0，用 a_kn>=0 即可获得下面宽松界。若 r>0，则 h_s-r>=C_d s，而且

\[
ksC_ds=\frac e{2\ln2},\qquad
G_s\le\frac1{s\ln2}.
\]

取 M=floor(2^(kr)) 并用 (E32)，除以 kn 后得到

\[
\boxed{
\frac{a_{kn}}{kn}\ge\frac{I_c(K_n,\rho)}n
-\frac{(4e+16e^{-e/2})L}{n\ln2\sqrt k}-\frac1{kn}.
}
\tag{E32b}
\]

采用完整规范参考，singlet 维数 d=d_n=binom(n,n/2)/(n/2+1)<=2^(n-1)，所以 L/(n ln2)<=1（n>=2；d=1 平凡）。取局部相干信息优化输入，得到完全显式的一般两尺度转换

\[
\boxed{
\frac{c_n}n-\frac{a_{kn}}{kn}
\le\frac{C_*}{\sqrt k}+\frac1{kn},\qquad
C_*:=4e+16e^{-e/2}<15.
}
\tag{E32c}
\]

该常数约14.98323；保持闭式即可，不以常数优化作为成果。严格的15上界可用 e∈(2.718,2.719) 及 exp(e/2)>sum_(j=0)^8(1.359)^j/j!>1000/257，得到 C_*<14.988<15。它是由条件 Rényi moment 控制和实际单 Kraus decoupling 构造导出的尺度，不是预猜 G_n 幂律。仍未控制 c_kn/(kn)-c_n/n，因此没有闭合原有效尾部。

不要求 N 是 n 的倍数：若 N>=n 为偶数，k=floor(N/n)，剩余偶数位置填纯 singlet 对，所有位置仍受实际噪声，a_N>=a_kn。由 0<=c_n/n<=1，严格推出

\[
R_\to-\frac{a_N}{N}
\le\left(R_\to-\frac{c_n}n\right)
+\frac{C_*}{\sqrt{\lfloor N/n\rfloor}}+\frac{n+1}{N}.
\tag{E32d}
\]

主控 §8.1、D 最终 D22g–i 的这组系数已再度独立核查通过。它没有给出第一括号的有效 converse。

## E8. 顺序熵工具的实际适用性：NS 与边缘约束不能省略

### E8.1 真实 singlet 家族已使朴素 bath 划分违反 GEAT NS

GEAT 的一个核心条件是存在只作用旧侧信息 E_{j-1} 的通道 R_j，使

\[
\operatorname{Tr}_{S_jR_j}\mathcal M_j
=\mathcal R_j\operatorname{Tr}_{R_{j-1}}.
\tag{E33}
\]

这里 R_j 是内部 memory 的系统名，mathcal R_j 是通道名，不混为本问题参考 R。

考虑 n=4 的两个正交 singlet：

\[
|\psi_0\rangle=|s\rangle_{12}|s\rangle_{34},\qquad
|\psi_1\rangle=\frac{|t_+\rangle_{12}|t_-\rangle_{34}-|t_0\rangle_{12}|t_0\rangle_{34}+|t_-\rangle_{12}|t_+\rangle_{34}}{\sqrt3}.
\tag{E34}
\]

所有单 spin 边缘都为 I/2，故加噪第1位置后的环境 E_1 对两个输入完全相同。但 pair12 边缘分别是纯 singlet 与 I_triplet/3。

单位置实际互补信道在 Pauli 浴基中的矩阵元为

\[
[\mathcal N_p^c(\rho)]_{ab}=\sqrt{w_aw_b}\operatorname{Tr}(\sigma_b^\dagger\sigma_a\rho),\quad
w_0=1-p,\ w_a=p/3.
\]

取 b=0，因所有权重严格正，该行决定 rho 的全部 Pauli 期望，因此 N_p^c 是线性单射。其两份张量也单射，故两个不同 pair12 输入在 E_1E_2 上的实际输出不同。

因此旧环境 E_1 态相同，而下一步 E_1E_2 态不同；不存在只从 E_1 生成 E_1E_2 的共同通道。这使“remaining spins 作 secret memory、已产生 bath 作侧信息”的朴素划分在**实际可达 singlet 输入族上**违反 (E33)。给其余位置填固定 singlet 即扩展为一般 4L。

这不否定所有 EAT 分组方法。扩大侧信息或重排寄存器可能满足条件，但必须保留新增量子边界及其信息代价，不能随后免费删除。

### E8.2 已有 MEAT 的反例说明为何只匹配逐步边缘仍不够

Arqand–Tan 2502.02563v4 AppendixA 给出了 NS 与历史边缘约束直接结合的反例。按其机制重写：共享一个均匀 bit C，memory 和侧信息都保留 C；若 C=0，每轮输出独立均匀 bit，若 C=1，每轮输出固定符号。NS 成立且逐轮 memory 边缘一直是同一个均匀 bit。

对任意 alpha>1，sandwiched 上条件熵为

\[
H_\alpha^\uparrow(S^N|C)
=-\frac\alpha{\alpha-1}\log_2\left[\frac{1+2^{-(\alpha-1)N/\alpha}}2\right]
\le\frac\alpha{\alpha-1}.
\tag{E35}
\]

但固定单轮、固定 finite hat-alpha>1 的约束熵下界为正数

\[
c_{\widehat\alpha}
=-\frac{\widehat\alpha}{\widehat\alpha-1}\log_2\left[\frac{1+2^{-(\widehat\alpha-1)/\widehat\alpha}}2\right]>0.
\]

若把逐轮边缘约束的最小值自由相加，就得到 N c，与 (E35) 矛盾。该例是文献已有的工具范围反例，不是原 K_n 的反例。它警告本题不能把“每步都匹配实际边缘”当成保留整条量子历史兼容性的替代。

### E8.3 全 rank 本身不提供平方根信息谱

在合法 singlet 空间取任意向量 |0>，并定义 full-rank 输入

\[
\rho_n=\frac12|0\rangle\langle0|+\frac1{2(d_n-1)}(I-|0\rangle\langle0|),\qquad d_n>1.
\]

其输入 surprisal 在概率各1/2时分别为1及1+log₂(d_n-1)，故

\[
\operatorname{Var}_{\rho_n}[-\log_2\rho_n]=\frac14\log_2^2(d_n-1)=\Theta(n^2).
\tag{E36}
\]

这只排除“任意输入全 rank 加独立物理噪声就自动给 O(n) 输入信息方差”的推理。它并未证明目标近最优输入的条件 Rényi 方差也为二次规模，更没有证明其尾界不成立。

## E9. A 的有限包络、统一有序误差与坐标凸性核查

A 的精确新增噪声旗标公式 d=t_K-t_DK=2I(R:Z|B') 已复核。Z 是实际追加随机酉标签，逐支可撤销酉使旗标相干信息等于原值；不把一般原环境 dephase 后免费替代。根亏损 delta 与新增实际价格组成

\[
\Pi_n(u,h)=\min_\rho[\delta_{n,u}(\rho)+d_n(u,h;\rho)]=a_n(u)-a_n(u+h).
\]

于是 G_n(u+h)-G_n(u)=2Pi_n-Pi_nn 精确成立。两最小化的不同域仍是缺口。

单位置新增 N_q 在已有 p>=p_*>0 的 root 上，Y=(1/3)sum sigma^a<=M sigma，M=3(1-p_*)/p_*。令 a=max(1,M-1)，BKM<=RLD 和 sigma_v>=(1-q)sigma 给

\[
0\le\frac{2q}3\sum_aJ_a-d_{\rm site}\le\frac{a^2q^2}{(1-q)\ln2}.
\tag{E37}
\]

按实际位置更新的 ordered profiles 求和，单块误差 nCq²，联合2nCq²。两正余项相减，使净价格误差仅2nCq²，而不是4nCq²。除以2n后统一误差 Cq²。把不同位置响应全部替换成 root 响应会失去这一证明。

固定其他位置噪声，a_n(p_vec) 对单一 p_j 凸：固定输入的 -2S(R|B)-S(input) 对仿射输出凸，sup仍凸。前向实际加噪使其单调下降，且

\[
\partial_{p_j,+}a_n=-\frac2{3\lambda_j}\min_{\operatorname{Opt}(a_n)}\mathscr J_j,
\quad\lambda_j=1-4p_j/3.
\tag{E38}
\]

凸性使 minJ_j/lambda_j 随自身 p_j 下降；lambda_j 亦正且下降，故 minJ_j 自身下降。它不控制别的位置加噪造成的改变。

同时加噪时的包络是 min_Opt sum_j J_j，而逐位置 min 之和是 sum_j min_Opt J_j。因此

\[
\mathfrak F_n:=\min_{\operatorname{Opt}}\sum_j\mathscr J_j-
\sum_j\min_{\operatorname{Opt}}\mathscr J_j\ge0.
\tag{E39}
\]

紧性和响应连续性给出等号当且仅当有一个全局优化器同时达到全部坐标最小响应。置换对称性只保证各 min 数值相同，原得分非凹使优化器平均不必仍优化，不能由此推出共同 argmin。

## E10. 跨尺度证书的有效性审查

1. 即使 e_N=o(N)，也不保证 sum_j e_(2^j n)/(2^(j+1)n) 可求和。例 e_N=N/log(N+2) 的 dyadic 项近似1/(log n+j log2)，发散。需要明确可计算消失模数或真正望远镜势。
2. 固定 n 的全局 envelope 导数和固定 p 的输入谱控制，不自动对所有 n 统一。
3. 无限尺度中的响应 integrand 有符号；不能未经绝对可积或其他合法极限定理把 sum、integral、sup/min 自由交换。
4. 未知最优响应曲线、未知联合 anchor 或未知真实尾部不能通过改名成为可计算势函数。
5. D 的抽象可计算超可加序列例子已核查：令可计算有理 q_k increasing 到不可计算 lower-c.e. q∈(0,1/8)，A(n)=max(0,sup_k[nq_k-2^k])。固定 n 只有有限 k 可能正，A(n)可计算；斜率范围给0<=A(n+2)-A(n)<=1/4；选择两个赢家中较大斜率证明超可加；A(n)/n→q。令 b_n=A(2n)、f_n=0，则 dyadic tail=q-A(n)/n 没有效模数。它只说明常数 reduction 和超可加性不蕴含有效尾部，不是 actual K_n 的可计算性反例。

## E11. 实际阅读范围与归属

- Metger–Fawzi–Sutter–Renner, [2203.04989v2](https://arxiv.org/html/2203.04989v2)：实读 Theorem1.1、Lemma1.2、NS解释及 Future work，尤其 Eq.(1.2) 与侧信息晚揭露的限制。本稿 E8.1 是对实际 singlet family 的直接核查，不归为文献已有例子。
- Arqand–Tan, [2502.02563v4](https://arxiv.org/html/2502.02563v4)：实读 §3 的对象/chain-rule结构，§6、AppendixA Eq.(147)–(150)。共享 latent-bit 反例属于原文，E8.2 为其机制改写；未从其 conditional-channel additivity 推出本辅助得分可加。
- Wu–Ma–Fullwood, [2507.16920v2](https://arxiv.org/html/2507.16920v2)：实读 §III Criterion1–3 及核质量定义、满秩范围。本稿辅助得分的 -S_input 使 E11 必须重算符号。
- Beigi–Mehrabi, [2610.28902v1](https://arxiv.org/html/2610.28902v1)：实读 §6.1–6.2，尤其 Eq.(149)、(152)、support restriction；用于核查 B 的 pinching 字典。不把论文的非条件 minimum-output entropy 结果当成完整参考的 channel-capacity converse。
- Berta–Cheng–Yao, [2602.17430v2](https://arxiv.org/html/2602.17430v2)：实读 Theorem3 及 proof Eq.(28)–(41)，conditional Rényi 定义 Eq.(18)。相对熵 decoupling 定理为文献已有；D 的单Kraus旗标score转换由本轮自行推导并经本稿核查。
- Hirche–Reeb, [1706.09752v2](https://arxiv.org/abs/1706.09752)：检索与摘要范围，用于区分 quantum-side-information combining 与近期无条件 Mrs Gerber 命题；未把其 conjecture 当作已证明结论。

## E12. 末轮补充核查记录

以下结论在其他 worker 稿件完成后又逐项核查，通过且已将范围同步给主控。

1. B 的双向 CP 序给 support c=(m-1)/(m+1)。若 Phi(r) 是 (E20)，则

\[
\frac{r^2(1-c^2)}{1-r^2c^2}\Phi(1)\le\Phi(r)\le r^2\Phi(1),\qquad
4\Phi(1)\le J_Z\le\frac{4\Phi(1)}{1-c^2}.
\]

有限损失 L_r=2[Phi(1)-Phi(r)] 的两端界由同一正测度给出。矩 M_k=int x^(2k)k(x) dx 满足 M_(k+1)<=c²M_k、Hankel/localizing positivity 和显式几何余项。这是响应核表示的尾，不是原块长 G_n 的尾。

2. B 的任意量子条件单位置比较正确：在 Q 上作保留参数 lambda 的 depolarizing，固定 RC 边缘的 joint convexity 给

\[
I(R:Q_h|C)\le e^{-4h}I(R:Q|C),\qquad
\sum_aJ_{Q,a}\ge4I(R:Q|C).
\]

local-joint CMI 差分解成两个非负 CMI，各自在 Q 加噪下有同样收缩。该比较不可自动按 Q 相加为整个 I(R:B) 的界。

3. B 的 Werner-flag 例子给 k_ref 一个先升后降的 hat，直接2x2块特征值计算成立。它保留 SU(2) 对称、零 bias 与 RQ 独立，排除普通 scalar pinching 核的单调凸形状直接转移；不是实际 K_n 指定 p 的像或净收益反例。

4. B 的 actual 4-spin repetition 构造已核查：选正交 singlets psi_0,psi_1，K_4 与 K_4^c 都单射，故 beta_i=K_4 psi_i、eta_i=K_4^c psi_i 的 fidelity r,f 都小于1。L 个4-spin块的逻辑 cat 纯化使 Bob 参考态距其 classical-flag 版本的半迹距离为 f^L/2，因 ||K_4(|psi_0><psi_1|)||_1=F(eta_0,eta_1)。删一个 site 后仍有 L-1 完整块，Helstrom 判bit误差<=r^(L-1)/2。用 dimR=2 的条件熵连续性，得到 sum_site I(R:B_j|B_notj)→0，但 I(R:B)→1。环境相同分析给 ell→1、输入S=1，因此 t→-1；它是普适单site信息张量化的实际反例，不是正净收益竞争者。

5. D 的 common-vs-independent erasure 公式正确：t_K=3Ic(E_(1/3)K)，但联合得分对应整个两块的同一个擦除旗标；替换成独立擦除的差为 (2/9)[I(B1:B2|R)-I(B1:B2)]。两个任意 d 完全去相干例子使差达到 ±(2/9)log d，说明固定个数旗标位不保证小误差；属于不同信道范围例。

6. 固定可计算 p 的有限最优值可计算。熵连续性给 |t(rho)-t(sigma)|<=7n epsilon+5h₂(epsilon)，有效有限网加有限矩阵熵认证给上下夹逼，但算法可极昂贵。在继承的操作极限和显式有效 T_f 约束下，“有效 G 尾模数”与“该固定 p 的最终率是可计算实数”算法性等价。D 没有把这解释为本模型容量不可计算。

本稿没有形成原模型 G_n 的次线性可累计上界。最核心的未闭合关系仍是：同一批实际加权误差造成的条件响应缺陷，如何在保留全部量子边界、有限局部重优化和优化器兼容性的前提下支付净收益。上述正面公式、有效两尺度转换和实际障碍应同时用于下一步证明，不能只保留其中好符号的部分。
