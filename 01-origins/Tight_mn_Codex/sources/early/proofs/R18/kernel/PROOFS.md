# B18：真实噪声的态依赖反向、带权修复与完整量子壳层

本分支围绕两个候选机制展开：态依赖的有限噪声反向，以及熵生产/恢复所提供的带权控制。已知 Petz 组合规则与普适恢复定理均明确引用，不计为新的一般文献定理。本轮新增应用包括实际模型的正则化常数、有限共享模时间表示、反向 spin 自治的精确失效及其带权修复，以及绝对近最优输入上的 BS–Umegaki 缺口构造。最直接的后续物理桥梁见 B18.44–56：仅 pinching 完整环境的总 Pauli 重量，就能以 O(log N) 的完整参考信息代价，去除跨 p 的环境支撑奇异性，并精确保留所有壳层量子态。这与 root 的相邻壳层耦合和 Gaussian 计数近似配合，而没有把量子重数标量化。**最终有效缓冲余项、有效容量尾界和 tight rate 仍开放。**

## B18.1 对象、约定与完整环境

取偶数 n，A=A_n=M_(n,0)，d=dim A=Cat(n/2)，V:A→(C²)^tensor n 为完整 singlet 嵌入。实际通道
\[
K_p=\mathcal N_p^{\otimes n}\operatorname{Ad}_V,\qquad
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\tag{B18.1}
\]
p 是总非恒等 Pauli 概率。参数区间 I=[p_-,p_+] 满足0<p_-≤p_+<1/4。全部熵、相对熵、信息以 bit 为单位；矩阵模演化使用自然对数 ln。迹距离记 T(ρ,σ)=||ρ−σ||_1/2，根 fidelity 记 F(ρ,σ)=||sqrtρ sqrtσ||_1。

对一个完整纯化 R 及真实全部互补 E，t_K(ρ)=2S(B)−2S(E)−S(ρ)=S(ρ)−2I(R:E)。两个块的 T_p、b_n 与 TARGET.md 一致。任何附加参考都完整保留；仅恢复 Bob 边缘的命题会显式注明，不能提升为恢复参考关联。

## B18.2 实际 Bob 输出严格正，且模 Hamiltonian 具有显式线性尺度

令 s=−ln(1−4p/3)，物理半群为 \(\mathcal T_s=\mathcal D_s^{\otimes n}\)，其中 \(\mathcal D_s=e^{-s}\mathrm{id}+(1-e^{-s})\mathcal E\)，\(\mathcal E(X)=\operatorname{Tr}(X)I_2/2\)。在 tensor 展开中保留所有位点均被 replacement 的正项，得到对任意输入态
\[
K_p(\rho)\succeq(2p/3)^n I_{2^n}.
\tag{B18.2}
\]
因此所有正噪声 Bob 输出 faithful，且
\[
\|\ln K_p(\rho)\|_\infty\le n\ln\frac3{2p_-},\qquad p\in I.
\tag{B18.3}
\]
这控制对数，不控制逆密度矩阵的最坏范数。不能把 exp(n) 的逆矩阵 norm 当作 O(n)。

## B18.3 态依赖两时刻 Petz 反向的精确 cocycle

固定输入 \(\tau\)，令 \(\sigma_s=K_{p(s)}(\tau)\)，\(s>0\)；若 \(0<r<s<t\)，则 \(\sigma_t=\mathcal T_{t-s}(\sigma_s)\)。定义
\[
\mathcal R^\tau_{s\leftarrow t}(X)
=\sigma_s^{1/2}\mathcal T_{t-s}^{*}
 (\sigma_t^{-1/2}X\sigma_t^{-1/2})\sigma_s^{1/2}.
\tag{B18.4}
\]
这是 CP，且
\[
\operatorname{Tr}\mathcal R^\tau_{s\leftarrow t}(X)
=\operatorname{Tr}X\sigma_t^{-1/2}\mathcal T_{t-s}(\sigma_s)\sigma_t^{-1/2}
=\operatorname{Tr}X.
\]
故它为 CPTP，满足 \(\mathcal R^\tau_{s\leftarrow t}(\sigma_t)=\sigma_s\)。直接代入两次公式，两个 σ_s^(±1/2) 抵消，\(\mathcal T_{s-r}^*\mathcal T_{t-s}^*=\mathcal T_{t-r}^*\)，所以
\[
\boxed{\mathcal R^\tau_{r\leftarrow s}\mathcal R^\tau_{s\leftarrow t}
=\mathcal R^\tau_{r\leftarrow t}.}
\tag{B18.5}
\]
这是已知 ordinary Petz 的组合规则在实际轨迹上的应用，参见 Parzygnat–Buscemi2210.13531v2 Sec.3。它是依赖 τ 与两个时刻的 cocycle，不是固定 singlet return 的齐次半群。

令 F_s=σ_s^(1/2)，物理生成元 \(\mathcal L=\frac14\sum_{i,a}(\operatorname{Ad}_{\sigma_i^a}-\mathrm{id})\)。平方根导数由 Sylvester 方程
\[
F_s\dot F_s+\dot F_sF_s=\mathcal L(\sigma_s)
\]
唯一确定。对 B18.4 在 h=t−s=0 展开，得到真正的反向瞬时生成元
\[
\mathcal K_s(X)=F_s\mathcal L^*(F_s^{-1}XF_s^{-1})F_s
-\dot F_sF_s^{-1}X-XF_s^{-1}\dot F_s.
\tag{B18.6}
\]
其 jump operators 可取 \(W_{ia,s}=F_s\sigma_i^aF_s^{-1}/2\)，漂移为 \(G_s=-3nI/8-\dot F_sF_s^{-1}\)。保迹给 \(G_s+G_s^*+\sum W_{ia,s}^*W_{ia,s}=0\)。这完全保留量子参考依赖；不能以平坦参考的交换生成元代替它。B18.3 本身也不控制这些 jump operators 的逆谱因子。

## B18.4 实际态依赖反向不再具有标量 spin 转移

采用已证实际 direct-sum 过程。写 \(\sigma(s)=\bigoplus_j\gamma_j(s)\rho_j(s)\)，每个 ρ_j 是完整量子重数密度矩阵，\(\mathcal Q^h_{k\leftarrow j}=\beta_{k|j}(h)\Lambda^h_{k\leftarrow j}\)。令 t=s+h，\(\sigma_k(t)=\gamma_k(t)\rho_k(t)\)。该 direct-sum 通道相对于 σ(s) 的 Petz 反向分支为
\[
\mathfrak R^{\tau,h}_{j\leftarrow k}(X)
=\sigma_j(s)^{1/2}(\mathcal Q^h_{k\leftarrow j})^*
 [\sigma_k(t)^{-1/2}X\sigma_k(t)^{-1/2}]\sigma_j(s)^{1/2}.
\tag{B18.7}
\]
其保迹 effect 为
\[
E^{\tau,h}_{j|k}=\sigma_k(t)^{-1/2}
\mathcal Q^h_{k\leftarrow j}(\sigma_j(s))\sigma_k(t)^{-1/2}.
\tag{B18.8}
\]
整体 sum_j E_(j|k)=I，但单个 effect 一般不是标量。因此不存在与所有重数输入无关的 reverse spin 转移概率。

这个失效可在实际域内精确证明。取 top spin J=n/2，其重数 m_J=1。S_n 协变与 M_k 不可约给
\[
\mathcal Q^h_{k\leftarrow J}(1)=\beta_{k|J}(h)I_{M_k}/m_k.
\]
于是
\[
\boxed{
E^{\tau,h}_{J|k}
=\frac{\gamma_J(s)\beta_{k|J}(h)}{m_k\gamma_k(t)}\rho_k(t)^{-1}.
}
\tag{B18.9}
\]
所有 γ 与 β 在正时间均为正：物理所有位点 replacement 的正项已给每个 spin 正质量。故 B18.9 为标量当且仅当 ρ_k(t)=I/m_k。

若对所有 k 都有平坦 ρ_k(t)，则 σ_t 在 S_n 下不变。\(\mathcal T_t\) 在 Pauli-weight 空间的本征值 e^(−tw) 均非零，故可逆且逆仍 S_n 协变。因此 VτV* 也在 S_n 下不变；M_(n,0) 的 S_n 表示不可约，Schur 引理给 τ=I/d。我们得到：

**定理。** 对任意非均匀 singlet 输入 τ、任意 s,h>0，实际态依赖 Petz 反向至少有一个非标量 spin 分支 effect。

Round17 A25 已证明在 p∈[1/8,1/4)、偶数 n≥256，平坦输入严格低于 a_n。因此该区间的每一个单块精确最大点都具有上述失效。对两块，以 S_n×S_n、top-spin pair 及 I/d² 重复证明；b_n≥2a_n>2t(I/d)，故每个联合最大点也不能同时保留所有 pair-spin 分支的标量 effect。

这排除精确复用“平坦参考反向＋自治 spin”结构，并不排除带权近似。特别 top-spin γ_J 可以指数小，不能从非标量性推断线性容量误差。

## B18.5 带权修复：保留自治 spin 的参考态反向，代价至多一个 log

在一个完整区间 s→t=s+h，写
\[
p_{jk}=\gamma_j(s)\beta_{k|j}(h),\quad
\rho_{jk}=\Lambda_{k\leftarrow j}^h(\rho_j),\quad
\rho'_k=\sum_j\frac{p_{jk}}{\gamma'_k}\rho_{jk},\quad
r_{j|k}=p_{jk}/\gamma'_k.
\]
各 ρ_j、ρ_jk、ρ'_k faithful，因为正噪声输入 faithful，且实际 Λ 保持均匀态。对每个 normalized branch，取其相对于 ρ_j 的 ordinary Petz map R_(j←k)^(ρ_j)。它是 CPTP，且 R_(j←k)^(ρ_j)(ρ_jk)=ρ_j。

定义带经典 Bayes 权重的反向
\[
(\widetilde{\mathcal R}X)_j
=\sum_k r_{j|k}\mathcal R_{j\leftarrow k}^{\rho_j}(X_k).
\tag{B18.10}
\]
每条分支的 trace effect 精确为 r_(j|k) I，总映射为 CPTP。相对于 B18.7，它放弃精确恢复当前参考，但恢复了自治 spin 概率。

数据处理给
\[
D(\rho_j\Vert\mathcal R_{j\leftarrow k}^{\rho_j}(\rho'_k))
\le D(\rho_{jk}\Vert\rho'_k).
\]
对 k 用第二参数的凸性，并保留 old-spin 标签，得到
\[
\begin{aligned}
D(\sigma(s)\Vert\widetilde{\mathcal R}(\sigma(t)))
&\le\sum_{j,k}p_{jk}D(\rho_{jk}\Vert\rho'_k)\\
&=I(J:M_{\mathrm{new}}|K)\le H(J|K)\le\log_2(n/2+1).
\end{aligned}
\tag{B18.11}
\]
这是概率加权的 Umegaki 控制，不使用 min-spectrum、Dmax 或最坏效应 norm。只支付一个完整区间的历史标签；不得在每个微分步累加 log。

**严格作用域。** B18.11 只恢复指定的 Bob 参考边缘；把外部 Z 的相关也交给同一个局部 branch Petz，通常不再精确恢复。完整参考的信息损失仍需另行支付。也不能由单向 D≤O(log n) 直接推出目标熵得分接近：例如 ρ=|0><0|、ζ=(ρ+I/d)/2 满足 D(ρ||ζ)≤1，但 S(ζ)≥(log d)/2。B18.11 是可处理的带权有限窗口结构，不是新的容量尾界。

## B18.6 平滑本地参考：不假设近最优输入的最小本征值

对任意联合输入 τ_A1A2，局部边缘为 τ_i，取0<η<1：
\[
\gamma_i=(1-\eta)\tau_i+\eta I/d,\qquad\gamma_\times=\gamma_1\otimes\gamma_2.
\tag{B18.12}
\]
有 γ_i≥ηI/d、τ_i≤γ_i/(1−η)，所以
\[
\|\ln\gamma_i\|_\infty\le\ln(d/\eta),\qquad
0\le D(\tau_i\Vert\gamma_i)\le d_\eta:=-\log_2(1-\eta).
\tag{B18.13}
\]
这里只改变恢复的参考，不改变被研究输入 τ 或其合法性。

令 B_i=K_p(A_i)，c_A=I(A_1:A_2)_τ，c_B=I(B_1:B_2)。对乘积参考的相对熵链式分解给
\[
\Delta_\gamma:=D(\tau\Vert\gamma_\times)
-D(K_p^{\otimes2}\tau\Vert K_p\gamma_1\otimes K_p\gamma_2)
=c_A-c_B+\sum_i\{D(\tau_i\Vert\gamma_i)-D(K_p\tau_i\Vert K_p\gamma_i)\}.
\]
由 DPI，
\[
\boxed{c_A-c_B\le\Delta_\gamma\le c_A-c_B+2d_\eta.}
\tag{B18.14}
\]
若保留任意外部 Z，以参考 τ_Z⊗γ_× 应用同一恢复，损失再加 \(I(Z:A_1A_2)-I(Z:B_1B_2)\)。特别 Z=R 为完整纯化时，该增加项恰是完整泄漏 ell_(12)。因此完整参考恢复的可用预算是 ell_(12)+c_A−c_B+2d_η，不能只留下全局泄漏。

## B18.7 同步模时间恢复：连续平均不等于独立局部平均

记 R_i 为 K_p 相对于 γ_i 的 ordinary Petz map，并定义
\[
\mathcal R_i^u=\operatorname{Ad}_{\gamma_i^{-iu}}\circ\mathcal R_i
\circ\operatorname{Ad}_{(K_p\gamma_i)^{iu}},\qquad u\in\mathbb R.
\tag{B18.15}
\]
这些映射 CPTP，且 R_i^u(K_pγ_i)=γ_i。乘积参考、乘积信道的 rotated map 在**同一** u 上精确分解为 R_1^u⊗R_2^u。

使用 Junge–Renner–Sutter–Wilde–Winter1509.07127v3 Theorem2.1/Remark2.2，令
\[
\beta_0(t)=\frac\pi{2(\cosh\pi t+1)},\qquad
\overline{\mathcal R}=\int_{\mathbb R}\beta_0(t)
(\mathcal R_1^{t/2}\otimes\mathcal R_2^{t/2})\,dt.
\tag{B18.16}
\]
则
\[
F(\tau,\overline{\mathcal R}K_p^{\otimes2}\tau)^2\ge2^{-\Delta_\gamma}.
\tag{B18.17}
\]
完整 Z 的 amplification 同样有效，参考 τ_Z 的模旋转与其 identity channel 精确抵消，不在常数中引入 dim Z。对完整纯化使用 B18.14 后所述更大的损失。

不得将 B18.16 换为两个独立平均的 tensor product；共用的模时间是经典相关。也不得把该平均恢复当作 B18.5 的精确 cocycle。Parzygnat–Buscemi2210.13531v2 Proposition4.7 对这两种错误均有反例。

## B18.8 实际模型中只需多项式个共享模时间，且误差为 diamond norm

定义显式常数
\[
L_{n,\eta,I}=2\left[\ln(d/\eta)+n\ln\frac3{2p_-}\right].
\tag{B18.18}
\]
酉共轭满足 \(||\operatorname{Ad}_{e^{iuH}}-\operatorname{Ad}_{e^{ivH}}||_\diamond\le2|u-v|\|H\|_\infty\)。对 B18.15 的输入、输出两次旋转分别使用此界，取 u=t/2，并对两个局部 tensor factors 用三角形不等式，得
\[
\|\mathcal R_1^{t/2}\otimes\mathcal R_2^{t/2}
-\mathcal R_1^{v/2}\otimes\mathcal R_2^{v/2}\|_\diamond
\le L_{n,\eta,I}|t-v|.
\tag{B18.19}
\]

给定0<ζ<1，取
\[
T_\zeta=\pi^{-1}\ln(8/\zeta),\qquad
M_0=\left\lceil2T_\zeta L_{n,\eta,I}/\zeta\right\rceil.
\]
将[-T_ζ,T_ζ] 分为 M_0 等长区间，在各区间中点 t_m 采样，权重是 β_0 的区间质量；把尾部质量全部放在 t=0。尾质量
\[
\int_{|t|>T}\beta_0(t)dt=1-\tanh(\pi T/2)\le2e^{-\pi T}
\]
至多 ζ/4，其通道替换误差至多 ζ/2。区间内采样距离至多 ζ/(2L)，故误差至多 ζ/2。因此存在不超过
\[
\boxed{M=1+\left\lceil\frac{2L_{n,\eta,I}}{\pi\zeta}\ln\frac8\zeta\right\rceil}
\tag{B18.20}
\]
个同步局部恢复，满足
\[
\widehat{\mathcal R}=\sum_{m=1}^{M}w_m
(\mathcal R_1^{t_m/2}\otimes\mathcal R_2^{t_m/2}),\qquad
\boxed{\|\widehat{\mathcal R}-\overline{\mathcal R}\|_\diamond\le\zeta.}
\tag{B18.21}
\]
η、ζ 为逆多项式时，M 为 n 的多项式，H(m)≤log_2 M=O(log n)。这是有限经典控制的恢复表示，不是多项式维状态压缩，也不声称有效实现恢复矩阵。

## B18.9 完整参考、局部边缘与有限近最优轨道的条件性结论

每个模时间分支恢复 γ_i，且 T(τ_i,γ_i)≤η。两次 CPTP 收缩给
\[
T(\mathcal R_i^{t_m/2}K_p(\tau_i),\tau_i)\le2\eta.
\tag{B18.22}
\]
对任意外部 Z，令 \(\widehat\rho=(\mathrm{id}_Z\otimes\widehat{\mathcal R}K_p^{\otimes2})(\rho_{ZA_1A_2})\)。由 fidelity 与 B18.21，
\[
T(\rho,\widehat\rho)\le
\sqrt{1-2^{-\Delta_\gamma^Z}}+\zeta/2,
\quad
\Delta_\gamma^Z\le I(Z:A_1A_2)-I(Z:B_1B_2)+c_A-c_B+2d_\eta.
\tag{B18.23}
\]
这是全参考且无参考维数因子的定理，但仅在右端预算**绝对小**时给小迹距离；次线性预算并不够。

令恢复的联合输入分支为 \(\rho_m=(\mathcal R_1^{t_m/2}K_p\otimes\mathcal R_2^{t_m/2}K_p)(\tau)\)，\(\bar\rho=\sum_mw_m\rho_m\)。若 T_p(τ)≥b_n−ε 且 z=T(τ,barρ)≤1/2，标准有限维熵连续性在输入 A_1A_2、Bob 的2n物理 qubit 与完整 Pauli 环境上分别给
\[
|T_p(\tau)-T_p(\bar\rho)|\le14nz+5h_2(z).
\tag{B18.24}
\]
常数来自 \(2\log\dim B+2\log\dim E+\log\dim(A_1A_2)\le4n+8n+2n\)。同一 p 下使用完整 canonical environment，故不比较不同 p 的旋转环境支撑。

对任意输入 ensemble，精确 Holevo 恒等式给
\[
T_p(\bar\rho)-\sum_mw_mT_p(\rho_m)=2\chi_B-2\chi_E-\chi_A\le H(m).
\]
因此
\[
\boxed{\sum_mw_m[b_n-T_p(\rho_m)]
\le\varepsilon+14nz+5h_2(z)+\log_2M.}
\tag{B18.25}
\]
这将小 Umegaki 损失接成一个实际 product-return 轨道的带权近最优限制。分支 ρ_m 一般仍是跨块纠缠态，故不能把它们替换成其边缘乘积，也没有自动获得两份 a_n 的上界。缺少的是该轨道的内部相干如何由局部重优化支付。

## B18.10 BS 相对熵不能无代价替换 Umegaki 信息

定义
\[
D_{\rm BS}(\rho\Vert\sigma)
=\operatorname{Tr}\rho\log_2(\rho^{1/2}\sigma^{-1}\rho^{1/2}),
\quad\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma.
\tag{B18.26}
\]
inverse、log 在支撑上理解。已知 D_BS≥D；两态 commute 时相等。Bai–Buscemi–Scarani2412.12489v3 的 entropy-production operator 使用的是 D_BS，其 Eq.(20)–(22) 不能直接视为 Umegaki 互信息损失。

下面给出**实际绝对近最优输入**上的严格障碍。

令 Ω 是 b_n(p) 的任一精确最大点。n≥10 偶数。对每个边缘 Ω_i，取两个最低本征值向量张成 V_i，其投影为 P_i；记 U_i=V_i^perp，Q=Q_1⊗Q_2，Q_i=I−P_i。两个最小本征值之和至多2/d，所以
\[
w=\operatorname{Tr}Q\Omega\ge1-4/d,
\quad\Omega'=Q\Omega Q/w,\quad
T(\Omega,\Omega')\le\sqrt{1-w}\le2/\sqrt d.
\tag{B18.27}
\]
最后一步由投影后的纯化重叠至少 sqrt w 与迹距离收缩得到。n≥10 时 d≥42，故2/sqrt d<1/2。B18.24 的相同连续性估计给
\[
0\le b_n-T_p(\Omega')\le\epsilon_{\rm proj}(n)
:=28n/\sqrt d+5h_2(2/\sqrt d).
\tag{B18.28}
\]

在 V_1⊗V_2 选定正交基，令
\[
|\psi_e\rangle=\sqrt{1-e}|00\rangle+\sqrt e|11\rangle,
\quad\theta=n^{-2},\quad e=2^{-n^3},
\quad\tau_n=(1-\theta)\Omega'+\theta|\psi_e\rangle\langle\psi_e|.
\tag{B18.29}
\]
这是完整 A_n⊗A_n 内合法输入。任意纯输入的 t 为0。混合 Holevo 恒等式中 χ≤h_2(θ)，b_n≤2n，因此
\[
\boxed{0\le b_n-T_p(\tau_n)
\le\epsilon_{\rm proj}(n)+2/n+3h_2(n^{-2})\longrightarrow0.}
\tag{B18.30}
\]
这个界对 p 一致，不使用 Q。d=Cat(n/2)≥2^n/(n+1)^2 保证投影误差指数衰减。

主分支和罕见分支在两个局部支撑都正交。故 τ_n 与其边缘乘积的两种相对熵都按 flag 分块计算。主分支的 BS−U 差非负。在罕见纯分支，λ_0=1−e、λ_1=e，边缘乘积为 θ² diag(λ)⊗diag(λ)。其 BS 贡献为
\[
\theta\log_2\left[\frac1\theta
\left(\frac1e+\frac1{1-e}\right)\right],
\]
而 Umegaki 贡献为 \(\theta[-\log_2\theta+2h_2(e)]\)。因此
\[
\begin{aligned}
D_{\rm BS}(\tau_n\Vert\tau_{n,1}\otimes\tau_{n,2})-I(A_1:A_2)_{\tau_n}
&\ge\theta\left[\log_2\left(\frac1e+\frac1{1-e}\right)-2h_2(e)\right]\\
&\ge n-2/n^2.
\end{aligned}
\tag{B18.31}
\]
此处只用 h_2(e)≤1。固定 n 时令 e 更小，缺口可任意大，而 B18.30 的近最优证书不变。

所以即使保留概率权重，BS 型替换也可能对极小 Schmidt 权重过敏。该结论不排除平滑后的 BS 方法；它要求任何平滑/参考替换同时给出实际目标 t 的误差，而不能假定两种散度之差为次线性。

## B18.11 对主目标的准确贡献与仍缺的桥梁

本分支已给出：实际态相对的两时刻 cocycle；nonuniform 近最优参考下 exact spin 自治的必然失效；一个仅支付历史 Holevo 的边缘反向修复；完整参考有效的有限共享模时间恢复与显式 diamond 网格；实际 product-return 轨道的带权近最优限制；实际绝对近最优输入上的 BS–U 缺口障碍。

**尚未证明**这些工具足以产生 r_I(n,δ)=o(n) 的有效公式。特别：B18.11 的单向相对熵不是得分误差；B18.23 的控制预算包括 c_A−c_B，不能由全局小泄漏直接删去；B18.25 分支仍跨块相关。下一步需要把这些概率加权的内部相关成本与合法局部重优化信用相联，而非分别支付最坏 norm 或要求全部相关小。

## B18.12 A 分支平坦记忆正规形后的精确非线性接口

本节接 A18 的高效仪器。它把内部记忆的高概率分支边缘变成 I_U/r，总代价显式 O(log n)，但不使 U 与 A 独立。取其中一个条件态 ρ_UA，边缘 ρ_U=I_U/r、ρ_A=τ_A。令
\[
\omega_0=I_U/r\otimes\tau_A,\qquad X=\rho_{UA}-\omega_0,
\qquad\omega_v=\omega_0+vX\quad(0\le v\le1).
\tag{B18.32}
\]
先限制到 supp τ_A。正性保证 ρ_UA 支撑于 U⊗supp τ_A；Bob 与完整环境也限制到 K(τ_A)、K^c(τ_A) 的支撑。因而0≤v<1 时所有相应参考 faithful；v=1 由单调极限处理。这里噪声 p 固定，不把不同 p 的 canonical E 支撑直接相较。

对 Hermitian Y 定义 bit 单位的 BKM 形式
\[
g_\omega(Y)=\frac1{\ln2}\int_0^\infty
\operatorname{Tr}Y(\omega+tI)^{-1}Y(\omega+tI)^{-1}\,dt.
\tag{B18.33}
\]
相对熵沿仿射路径的 Taylor 积分给
\[
D(\omega_0+X\Vert\omega_0)=\int_0^1(1-v)g_{\omega_v}(X)dv.
\]
固定边缘使 d_K(U)=I(U:A)+2I(U:E)−2I(U:B) 恰等于三个上述相对熵的组合。故
\[
\boxed{d_K(U)=\int_0^1(1-v)\mathcal H_v(X)dv,}
\tag{B18.34}
\]
其中
\[
\mathcal H_v(X)=g_{\omega_v}(X)
+2g_{(\mathrm{id}\otimes K^c)\omega_v}((\mathrm{id}\otimes K^c)X)
-2g_{(\mathrm{id}\otimes K)\omega_v}((\mathrm{id}\otimes K)X).
\tag{B18.35}
\]
这是精确式，不是普通 Hessian 已控制整个积分的断言。

## B18.13 平坦乘积端点的普通 BKM 条件确实能够量子放大

假设 τ_A 是 t_K 在自身支撑内的真正局部最大点。则对每个支撑内 traceless Hermitian H，
\[
g_{\tau_A}(H)+2g_{K^c\tau_A}(K^cH)-2g_{K\tau_A}(KH)\le0.
\tag{B18.36}
\]
写 X=Σ_ab|a><b|⊗X_ab。ρ_U=I/r 保证每个 Tr X_ab=0。对乘积参考，B18.33 中的 resolvent 在 U 上为恒等，变量替换 t→rt 给
\[
g_{I_U/r\otimes\tau_A}(X)
=r\sum_{a,b}g_{\tau_A}(X_{ab},X_{ab}^*).
\tag{B18.37}
\]
右端使用 BKM 的 complex sesquilinear 延拓。对 off-diagonal X_ab，把其 Hermitian 实部和虚部分开；它们均 traceless，B18.36 分别适用，交叉项在对称 Hessian 中抵消。Bob 与环境有同样 r 因子。因此
\[
\boxed{\mathcal H_0(X)\le0.}
\tag{B18.38}
\]
这给出无 ancilla 维数因子的二阶量子放大。它仅在乘积参考端点 v=0 成立；v>0 的参考 ω_v 已带量子相关。A18 的平坦化并不把整条路径都变成乘积参考。局部边缘若不是局部最大点，也不能把 B18.36 当作已知。

## B18.14 一个可验收的弱相关充分条件：显式三阶余项

仍采用 B18.13 的真正局部最大点假设。若另有0<κ<1，使
\[
-\kappa\omega_0\preceq X\preceq\kappa\omega_0,
\tag{B18.39}
\]
则对所有 v，\((1-v\kappa)\omega_0\preceq\omega_v\preceq(1+v\kappa)\omega_0\)。同一 Loewner 比较经 K 或 K^c 仍保持。

BKM metric 关于参考逆序单调：若 A≥B>0，则 g_A(Y)≤g_B(Y)。证明为逐 t 使用 (A+t)^−1≤(B+t)^−1，以及它们 Kronecker 平方的正序；对 t 积分即可。再用 g_(cω)=c^(−1)g_ω，B18.38 推出
\[
\begin{aligned}
\mathcal H_v(X)
&\le\frac{g_{\omega_0}(X)+2g_{(id\otimes K^c)\omega_0}(K^cX)}{1-v\kappa}
-\frac{2g_{(id\otimes K)\omega_0}(KX)}{1+v\kappa}\\
&\le\frac{4v\kappa}{1-v^2\kappa^2}
g_{(id\otimes K)\omega_0}(KX)
\le\frac{4v\kappa}{1-\kappa^2}g_{\omega_0}(X).
\end{aligned}
\tag{B18.40}
\]
最后一步是 BKM 的数据处理。对 B18.34 积分，∫_0^1v(1−v)dv=1/6，得到
\[
d_K(U)\le\frac{2\kappa}{3(1-\kappa^2)}g_{\omega_0}(X).
\tag{B18.41}
\]
又令 H=ω_0^(−1/2)Xω_0^(−1/2)，||H||≤κ。BKM≤对称 RLD metric 给
\[
g_{\omega_0}(X)\le\frac1{\ln2}\operatorname{Tr}X\omega_0^{-1}X
=\frac1{\ln2}\operatorname{Tr}\omega_0H^2\le\frac{\kappa^2}{\ln2}.
\]
其中标量不等式是 (ln a−ln b)/(a−b)≤(a^(−1)+b^(−1))/2，在 ω_0 的谱基逐项使用。最终
\[
\boxed{d_K(U)\le\frac{2\kappa^3}{3\ln2(1-\kappa^2)}.}
\tag{B18.42}
\]
这是一条任意量子记忆维数一致的**充分条件定理**，在真正局部最大点、平坦量子记忆和相对算子弱相关三个条件下成立。它没有假设全域 complete channel order。

**为什么尚未闭合本任务。** A18 只给边缘平坦，没有给 B18.39；内部条件的局部边缘也未必近最优。最大纠缠态边缘平坦却相对乘积参考有 r² 量级的最大比率，立即违反 κ<1。B18.42 不能在整个实际近最优族上直接使用。若后续实际噪声/局部重优化能保证一个经支付的弱相关部分，则这里给出了该部分可直接验收的三阶误差；剩余强相关仍须保留原有信用共同补偿。

## B18.15 单一见证可选一个模时间，不必付混合标签

JRSWW 的强形式 Theorem2.1 实际给
\[
\int\beta_0(t)[-2\log_2F(\rho,
(id_Z\otimes\mathcal R_1^{t/2}\otimes\mathcal R_2^{t/2})\mathcal K\rho)]dt
\le\Delta_\gamma^Z.
\tag{B18.43}
\]
被积量非负，故对一个固定见证存在一个共同模时间，其 product recovery 满足 F²≥2^(−Δ)。它是依赖该见证的存在性选择。B18.20–21 的有限网格价值在于对整个恢复通道、所有参考输入同时给 diamond 近似，不应夸大为单个见证存在性所必需。

即使选择这个单一模时间，恢复的联合输入一般仍纠缠，且 Δ 中仍有内部相关损失。它消除了连续共享标签的一项技术负担，没有消除局部重优化的主证明负担。

## B18.16 完整环境的误差壳层：仅损失一个经典计数熵

下面是一条不依赖输入谱、码的秩或量子记忆维数的精确物理桥梁。取 N 个物理 qubit，V:A→(C²)^tensor N 为任意固定合法等距嵌入。它可以是单块完整 singlet 嵌入，也可以是两块 singlet 嵌入的张量积；后者取 N=2n。Pauli 字符串仅计模去全局相位的代表，重量记 |P|。令
\[
M_{N,k}=\binom Nk3^k,\quad
W_k=\frac1{\sqrt{M_{N,k}}}\sum_{|P|=k}PV\otimes|P\rangle_E,
\quad 0\le k\le N.
\tag{B18.44}
\]
不同 Pauli 标签正交，故 W_k^*W_k=I_A；每个 W_k 都是完整的 Stinespring 等距映射。定义其 Bob 通道 K^[k] 与**全部**互补 E^[k]。这些通道与 p 无关。记
\[
w_{N,p}(k)=\binom Nk p^k(1-p)^{N-k},\qquad
W_p=\sum_{k=0}^N\sqrt{w_{N,p}(k)}W_k.
\tag{B18.45}
\]
W_p 正是实际 iid Pauli 通道 K_p 的 canonical Stinespring 表示，因为每个重量 k 的 Pauli 振幅为 sqrt[(1-p)^(N-k)(p/3)^k]。全部 singlet 压缩保留在 V 内，没有只保留自旋标量。

令 Π_k=Σ_(|P|=k)|P><P|，Δ_E(X)=Σ_kΠ_kXΠ_k。对任意固定输入扩张 ρ_JA，直接计算得到
\[
(\mathrm{id}_J\otimes\Delta_E)(\mathrm{id}_J\otimes E_p)(\rho)
=\bigoplus_{k=0}^N w_{N,p}(k)
 (\mathrm{id}_J\otimes E^{[k]})(\rho).
\tag{B18.46}
\]
特别，壳层标签 k 的分布完全独立于 J，且所有条件量子态均与 p 无关。N+1 个标签取代了 4^N 个 Pauli 标签，但每个壳层内的全部相干、量子重数和参考关联都原样保留。

**任意量子记忆定理。** 对同一个任意固定输入扩张 ρ_CYA，令 E_p 表示上述全部环境，E^[k] 表示真实壳层互补，则
\[
\boxed{0\le I(Y:E_p|C)-\sum_k w_{N,p}(k)I(Y:E^{[k]}|C)
\le H(w_{N,p})\le\log_2(N+1).}
\tag{B18.47}
\]
这里 C、Y 均可为量子系统。它们可以包括另一个已固定通道实验的全部输出，前提是它们与当前输入来自同一个兼容联合态。比较不同 p 时，不能暗中把另一个也随 p 改变的环境当作共同的固定记忆。

证明如下。对任意 J，定义 pinching 熵增
\[
g_J=S(J\widehat E)-S(JE),\qquad\widehat E=\Delta_E(E).
\]
pinching 是有限酉平均，故 g_J≥0。把 k 相干复制到一个辅助寄存器 Z；总等距演化不改变 S(JE)，复制后 Z 的熵为 H(w)。由 Araki–Lieb 不等式，丢弃 Z 所增加的熵至多 H(w)，故 g_J≤H(w)。于是 CMI 损失为 g_(CY)−g_C，数据处理保证它非负，且它至多 H(w)。另一方面 B18.46 以及 k 与 CY 独立给
I(Y:widehat E|C)=Σ_k w_k I(Y:E^[k]|C)。这证明 B18.47，且没有出现 dim C 或 dim Y。

## B18.17 有物理配对的旗标通道与精确完整参考得分

不能把 Δ_E E_p 称为**保持原 Bob 通道不变时的全部互补**。它不是原 Stinespring 的可逆环境坐标变换。正确物理解释是把壳层标签复制到 Bob：
\[
\widetilde W_p=\sum_k\sqrt{w_k}W_k\otimes|k\rangle_Z,
\qquad
\widetilde K_p(\rho)=\bigoplus_k w_k K^{[k]}(\rho).
\tag{B18.48}
\]
这里原 Bob 仍为 B，新增 Z 与 B 一起给接收端；全部互补恰是 B18.46 的 pinched 环境。丢弃 Z 恢复实际 K_p。对任意固定纯化 ψ_RA，记 ell_k=I(R:E^[k])，ell_p=I(R:E_p)。纯输出的互补恒等式给
\[
\begin{aligned}
\theta_p(\tau)
&:=\ell_p-\sum_k w_k\ell_k\\
&=I(R:BZ)_{\widetilde W_p\psi}-I(R:B)_{W_p\psi}
=I(R:Z|B)_{\widetilde W_p\psi}.
\end{aligned}
\tag{B18.49}
\]
因此 0≤θ_p≤H(w)，并且
\[
\boxed{\begin{aligned}
\ell_p(\tau)&=\sum_k w_k\ell_k(\tau)+\theta_p(\tau),\\
t_{K_p}(\tau)&=\sum_k w_k t_{K^{[k]}}(\tau)-2\theta_p(\tau),\\
0&\le t_{\widetilde K_p}(\tau)-t_{K_p}(\tau)\le2H(w).
\end{aligned}}
\tag{B18.50}
\]
这识别了 root/T18.10 的计数罚项就是**完整真实环境 pinching 丢失的参考信息**。它不只是 Bob 的形式混合。相同 τ、相同完整 R 的条件不能省略。

任意共同合法输入域上的最优值也满足
\[
0\le\max_\tau t_{\widetilde K_p}(\tau)-\max_\tau t_{K_p}(\tau)
\le2\log_2(N+1).
\tag{B18.51}
\]
这里先对同一 τ 取壳层平均，再对 τ 最大化；没有交换 max 与壳层平均。对两块任务，可以取 N=2n 的一个总重量标签；也可取两个独立标签 (k,l)，其熵为2H(Bin(n,p))。前者保留每个总重量壳层中的跨块相干，后者保留每个 (k,l) 壳层中的跨块输入关联；二者都不把联合量子重数优化化为标量问题。

## B18.18 pinching 后跨噪声相对熵有限且精确为二项分布相对熵

固定任意输入扩张 ρ_JA，取0<p,q<1。原 canonical 环境在 p≠q 时可因 singlet 恒等关系而支撑旋转；不能对原 E_p、E_q 直接假定有限相对熵。B18.46 则给出一个实际可实现、仅付 B18.47 信息代价的修复：
\[
\boxed{
D\bigl((id_J\otimes\Delta_EE_p)(\rho)
\,\Vert\,(id_J\otimes\Delta_EE_q)(\rho)\bigr)
=D(w_{N,p}\Vert w_{N,q})
=N\,d_{\rm Bern}(p\Vert q).}
\tag{B18.52}
\]
其中
d_Bern(p||q)=p log₂(p/q)+(1−p)log₂[(1−p)/(1−q)]。

证明：两个直和态有完全相同的每壳层条件态 ξ_JE^[k]，且所有二项权重严格正。直接和相对熵链式法则给 Σ_k w_p(k)log₂[w_p(k)/w_q(k)]，条件态项全部为0。二项系数相消，再用 E_p k=Np 即得最后等号。该式保留任意 J，包括完整 R 与全部兼容量子记忆。以 ln x≤x−1 又有显式局部比较
\[
N\,d_{\rm Bern}(p\Vert q)
\le\frac{N(p-q)^2}{q(1-q)\ln2}.
\tag{B18.53}
\]
本式没有证明 pinched 环境在相差常数的两个 p 上接近，也没有把 O(log N) 信息损失升级成原环境 trace-distance 近似。它的意义是：跨 p 的原支撑奇异性可在完整参考信息精度 O(log N) 内去除，剩余 p 依赖集中在一个经典充分参数 k 的分布上。之后需约束的是同一个量子壳层剖面 k↦ell_k(τ)，而不是再支付原环境的最坏逆谱或比较不相容支撑。

## B18.19 兼容量子条件得分与条件债务的壳层误差

以下条件量只针对固定共同输入扩张，所有环境均为相应真实完整互补。Bob 端保留标签的链式法则给
\[
0\le\sum_k w_k I(Y:B^{[k]}|C)-I(Y:B_p|C)\le H(w).
\tag{B18.54}
\]
结合 B18.47，对
\[
d_p(U|C)=I(U:A|C)+2I(U:E_p|C)-2I(U:B_p|C)
\]
得到有确定方向的误差
\[
\boxed{0\le d_p(U|C)-\sum_k w_k d_k(U|C)\le4H(w).}
\tag{B18.55}
\]
该式同时保留债务中的正、负信息项，没有只控制某一个边缘得分。

再取
t_p(A|C)=2S(B_p|C)−2S(E_p|C)−S(A|C)。
令
b=S(B_p|C)−Σ_k w_kS(B^[k]|C)，
c=S(Δ_EE_p|C)−S(E_p|C)。
固定 C 边缘使0≤b≤H(w)（Holevo 混合熵界），pinching 使0≤c≤H(w)。直和熵给
\[
t_p(A|C)-\sum_k w_k t_k(A|C)=2b-2H(w)+2c.
\]
故
\[
\boxed{\bigl|t_p(A|C)-\sum_k w_k t_k(A|C)\bigr|\le2H(w).}
\tag{B18.56}
\]
条件得分通常没有 B18.50 的单边号；不能把完全纯化下的 θ≥0 不加修改地用于任意条件参考。

**对 tight bound 的确切作用。** B18.44–56 把实际完整噪声增量归约到一个经典误差计数及其全部量子壳层，最坏信息代价仅 O(log N)。与 root 的相邻壳层耦合共同使用，可获得有误差保证的 Gaussian 计数结构，且不丢失参考系统。它们尚未给出壳层剖面的共同可实现性/局部重优化补偿不等式，因而仍没有给出最终有效 r_I(n,δ)。高重数量子相关仍在 ξ_JE^[k] 内；经典计数结构本身不能消除它。

## B18.20 任意兼容量子环境 CMI 的互补接口

对任意固定输入扩张 ρ_CYA，选取它的一个完整纯化 W，即 CYWA 纯。对任意通道 A→B 及其真实全部互补 E，整体 CYWBE 纯，故
\[
\begin{aligned}
I(Y:E|C)
&=S(YC)+S(EC)-S(C)-S(YEC)\\
&=S(Y|C)+S(YWB)-S(WB)\\
&=S(Y|C)+S(Y|W)-I(Y:B|W).
\end{aligned}
\tag{B18.57}
\]
前两项都是共同输入的固定物理量。因此 root/T18.2 对 Bob 的任意兼容量子条件 MI 运输界，同时给真正完整环境 CMI 的同样运输界；不需要把两个环境嵌入同一个支持或把一个环境当作另一个实验的外部记忆。

更一般，令 μ、ν 为{0,…,N}上的任意分布，并取真实通道 K_μ=Σ_kμ_kK^[k]、K_ν=Σ_kν_kK^[k]。B18.44–50 对 μ、ν 分别仍成立。root/T18.8 的相邻壳层 Bob CMI 界和 B18.57 给
\[
|I(Y:E^{[k]}|C)-I(Y:E^{[l]}|C)|
\le |k-l|\log_2(3N).
\tag{B18.58}
\]
若 W_1(μ,ν)=inf E|K−L|，则按同一输入状态定义的完整环境满足
\[
\boxed{
|I(Y:E_\mu|C)-I(Y:E_\nu|C)|
\le\log_2(3N)W_1(\mu,\nu)+\max\{H(\mu),H(\nu)\}.}
\tag{B18.59}
\]
证明是对 B18.58 的耦合平均，加上 B18.47 中两个均为非负的剩余项；其差的绝对值至多两个上界的最大值，而不是上界之和。特别，可结合 root 的已证 Stein/Rounding W_1≤7/2 界，以显式 O(log N) 误差把实际完整环境 CMI 替换为 Gaussian 计数壳层通道的完整环境 CMI。这里只 Gaussian 化经典计数分布；每个壳层仍是原本的量子通道。B18.59 本身只依赖 root 已证的相邻壳层耦合，不依赖任何未经证明的剖面光滑性。

## B18.21 同一量子剖面的精确统计约束：有限噪声响应不能任意突变

现在利用壳层剖面的非负性，而不只利用表示。对0<p<q<1，定义二项分布的上 ROC 函数
\[
\mathsf B_{N;p\to q}(\alpha)
=\sup\left\{\sum_{k=0}^N w_{N,q}(k)f_k:
0\le f_k\le1,\quad\sum_{k=0}^Nw_{N,p}(k)f_k\le\alpha\right\},
\quad0\le\alpha\le1.
\tag{B18.60}
\]
这是一个显式有限统计量，不是未知容量或泄漏模。它的精确计算只需要一个二项尾阈值。选择 j∈{0,…,N}，使
\[
\Pr_p[K>j]\le\alpha\le\Pr_p[K\ge j],\qquad
\lambda=\frac{\alpha-\Pr_p[K>j]}{w_{N,p}(j)}\in[0,1].
\]
则
\[
\boxed{\mathsf B_{N;p\to q}(\alpha)=\Pr_q[K>j]+\lambda w_{N,q}(j).}
\tag{B18.61}
\]
证明只用单调似然比。令 L_k=w_q(k)/w_p(k)，则
L_(k+1)/L_k=q(1−p)/[p(1−q)]>1。取 f*_k=1_(k>j)+λ1_(k=j)。任意可行 f 均满足
\[
\sum_kw_p(k)L_k(f_k-f_k^*)
=\sum_kw_p(k)(L_k-L_j)(f_k-f_k^*)
+L_j\sum_kw_p(k)(f_k-f_k^*)\le0.
\]
前一和每项非正，后一和由约束非正；故 f* 最优。

**实际完整参考响应定理。** 对任意固定合法输入 τ，记 s_τ=S(τ)。若 s_τ>0，则
\[
\boxed{
\ell_q(\tau)\le
2s_\tau\,\mathsf B_{N;p\to q}\!\left(\frac{\ell_p(\tau)}{2s_\tau}\right)
+H(\operatorname{Bin}(N,q)).}
\tag{B18.62}
\]
证明：对同一个 τ、同一个完整 R，取 f_k=ell_k/(2s_τ)。互信息界给0≤f_k≤1。B18.50 的非负 θ_p 给
\[
\sum_kw_p(k)f_k=\frac{\ell_p-\theta_p}{2s_\tau}
\le\frac{\ell_p}{2s_\tau}.
\]
因此该量子剖面是 B18.60 的一个可行测试，且 ell_q=2s_τΣ_kw_q(k)f_k+θ_q，0≤θ_q≤H(w_q)。代入即得。若 s_τ=0，则 R 平凡、所有 ell 均为0；无需使用含0分母的式子。该论证没有把 ell_p 替换为尚未知的近最优泄漏收敛模。

一个更易使用的全显式上界由 Cauchy–Schwarz 给出。对任意可行 f，
\[
\sum_kw_q(k)f_k
\le\sqrt{\Big(\sum_kw_p(k)f_k\Big)
\Big(\sum_kw_p(k)L_k^2f_k\Big)}
\le\sqrt{\alpha\sum_kw_p(k)L_k^2}.
\]
二项式定理给
\[
\sum_kw_p(k)L_k^2
=\left(\frac{q^2}{p}+\frac{(1-q)^2}{1-p}\right)^N
=\left(1+\frac{(q-p)^2}{p(1-p)}\right)^N.
\]
从而
\[
\boxed{
\ell_q(\tau)\le
\min\left\{2s_\tau,
\sqrt{2s_\tau\ell_p(\tau)
\left(1+\frac{(q-p)^2}{p(1-p)}\right)^N}\right\}
+H(\operatorname{Bin}(N,q)).}
\tag{B18.63}
\]
整体还可再与平凡界 ell_q≤2s_τ 取 min。此处因子 N 完全由实际 Pauli 计数统计得到，而非某个环境最小特征值。

**有限宽度推论。** 令 h_N=log₂(N+1)。如果 ell_q≥u_N>h_N、ell_p>0，并且
A_N=(u_N−h_N)²/(2s_τell_p)>1，则 B18.63 蕴含
\[
(q-p)^2\ge p(1-p)(A_N^{1/N}-1)
\ge\frac{p(1-p)}N\ln A_N.
\tag{B18.64}
\]
特别，若 p 位于固定紧区间、s_τ≤N、ell_p=o(N)，则对任何固定 c≥0，q_N=p+c/√N（仍在物理区间时）满足 ell_(q_N)=o(N)。若 q_N 处泄漏上升到固定正线性比例，则必须 √N(q_N−p)→∞。这里是已给定实际泄漏值的明确响应约束，并非对该泄漏值本身的有效估计。

**限度。** 当 q−p 为固定正常数，B18.60 的二项分布可以近乎完全区分，B18.63 也可退化为平凡界。因而这条定理控制了同一个实际输入的有限尺寸响应宽度，却没有闭合常数噪声窗口中的局部重优化补偿。若要推进最终 tight bound，仍需利用壳层量子剖面的共同可实现性，超出仅有0≤f_k≤1和经典似然统计的约束。

**交叉审查后的贡献定位。** 上述 sqrt-N 定性推论并不强于已有 entropy transport。q>p 时令 \(\eta=(q-p)/(1-4p/3)\)，则 \(\mathcal N_q=\mathcal N_\eta\circ\mathcal N_p\)。主控随机酉耦合定理与Bob退化DPI已给 \(0\le\ell_q-\ell_p\le N h_4(\eta)\)，因此任意趋零噪声增量都保持次线性泄漏。B18.62–64 的额外用途是其对实际小泄漏值的显式ROC/似然比依赖，特别是指数小泄漏，而不能把较弱的sqrt-N推论单独当作新瓶颈突破。
