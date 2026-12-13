# A18 — 低熵高效仪器、平坦量子记忆正规形与有限近最优性

全部熵和相对熵以 bit 为单位；自然对数写作 ln。本文给出有限、带显式误差的工具定理，不宣称最终 buffered converse 或 tight rate 已闭合。主要结论 A18.1–A18.9 适用于一般有限维信道，故仍需另一个利用实际退极化权重的物理不等式。

## A18.1 对象及局部重优化信用

设 K:A→B 为 CPTP，V:A→BE 是其完整 Stinespring 等距嵌入。对输入 τ_A 和完整纯化 R，记
\[
\ell_K(\tau)=I(R:E),\qquad
t_K(\tau)=2S(B)-2S(E)-S(A)=S(A)-2\ell_K(\tau),
\]
\[
a(K)=\max_\sigma t_K(\sigma),\qquad
\delta_K(\tau)=a(K)-t_K(\tau)\ge0.
\tag{A18.1}
\]
纯输入有 t=0，故 a(K)≥0。对任意外部扩张 ρ_UA 和兼容外部条件 C，定义
\[
t_K(A|CU)=2S(B|CU)-2S(E|CU)-S(A|CU),
\]
\[
d_K(U|C)=t_K(A|CU)-t_K(A|C)
=I(U:A|C)+2I(U:E|C)-2I(U:B|C).
\tag{A18.2}
\]
C 为空时记 d_K(U)。全篇中的 A、B、E 不同时作为可复制的量子系统保留：涉及输入 A 的量在施加 V 前计算，其余在同一兼容实验施加 V 后计算。

## A18.2 高效仪器丢失的任意条件信息至多为记录熵

**定理。** 令 {F_z:U→Q} 为高效量子仪器，即每个记录恰一个 Kraus 算子，Σ_z F_z†F_z=I。保留完整经典记录 Z：
\[
\mathcal D(\rho_U)=\sum_z|z\rangle\langle z|_Z\otimes F_z\rho_UF_z^\dagger.
\tag{A18.3}
\]
对任意 ρ_CUY，令 p_z=Tr(F_zρ_UF_z†)。则
\[
\boxed{0\le I(U:Y|C)-I(ZQ:Y|C)\le H(p).}
\tag{A18.4}
\]

**证明。** 取 W 使 C U Y W 纯。采用真正 Stinespring
\[
W_{\mathcal D}|\psi\rangle_U
=\sum_z|z\rangle_Z|z\rangle_F\otimes F_z|\psi\rangle_Q.
\]
链式法则和等距不变性给信息损失恰为 I(F:Y|CZQ)，非负。最终 C Y W Z Q F 纯，CMI 对偶给
\[
I(F:Y|CZQ)=I(F:Y|W).
\]
因为 Z 被保留，丢弃 ZQ 后 FYW 严格为 cq 态：Σ_z p_z|z⟩⟨z|_F⊗ρ_YW^z。因此
\[
I(F:Y|W)=H(F|W)-H(F|YW)\le H(F|W)\le H(F)=H(p).
\]
两个经典条件熵非负；最后一步来自条件熵的次可加性。即得 A18.4。不存在对全部量子态做经典化的假设。□

若不保留完整 Z，或者每个记录有未保留的多个 Kraus 分支，则 F 不再只由该记录的复制寄存器构成，本定理的 H(p) 界不能直接使用。

## A18.3 倾斜条件得分的锐利记录成本

将 A18.4 分别应用于 Y=A、B、E。令相应信息损失为 L_A,L_B,L_E。由于 K 及 K^c 在 A 上局部作用，条件 DPI 又给
\[
0\le L_B,L_E\le L_A\le H(p).
\]
所以
\[
d_K(U|C)-d_K(ZQ|C)=L_A+2L_E-2L_B,
\]
\[
\boxed{-H(p)\le d_K(U|C)-d_K(ZQ|C)\le3H(p).}
\tag{A18.5}
\]
等价地，t_K(A|CU) 的变化满足同一界。常数的方向很重要，Bob 项的损失带负号。

一般信道中两端均能达到：K=id 时 d=-I(U:A|C)，完全替换信道且真环境保留 A 时 d=3I(U:A|C)。取在 Schmidt 基进行保留结果的 rank-one 仪器，原纯纠缠的量子互信息比测量后恰多 H(p)，得到 −H(p) 和 +3H(p)。这些只是一般信道常数校准，不是原目标区间的退极化反例。

## A18.4 显式谱仪器：高概率分支的量子记忆边缘精确平坦

令 D=dim U，ρ_U 为任意密度矩阵，0<η,κ 且 η+κ≤1/2。令 P_0 是特征值小于 η/D 的谱投影；其概率 q_0≤η。将其余正特征值按比值 1+κ 分箱，每箱最大/最小特征值≤1+κ。非空高谱箱数 v 可取满足
\[
v\le 1+\left\lceil\frac{\ln(D/\eta)}{\ln(1+\kappa)}\right\rceil.
\tag{A18.6}
\]
对高谱箱 P_j，设其最小实际特征值为 α_j>0、维数为 d_j。定义
\[
F_{j,+}=\sqrt{\alpha_j}\,P_j\rho_U^{-1/2},
\qquad F_{j,-}=(P_j-F_{j,+}^\dagger F_{j,+})^{1/2}.
\tag{A18.7}
\]
逆只在正支撑上取。再取 F_0=P_0，包括零特征值支撑上的任意补全。所有算子满足 ΣF_z†F_z=I。因此它们组成真正的高效仪器，不是单独付范数成本的非 TP 滤波器。

成功分支 z=(j,+) 的非归一化 U 边缘为
\[
F_{j,+}\rho_UF_{j,+}^\dagger=\alpha_jP_j.
\]
其概率 p_{j,+}=α_jd_j，归一化后量子记忆严格等于 P_j/d_j。设 q_j=Tr(P_jρ_U)，由谱箱比值
\[
p_{j,+}\ge\frac{q_j}{1+\kappa}.
\]
因此全部失败记录 {0,(j,−)} 的总概率 e 满足
\[
\boxed{e\le\eta+\frac{\kappa}{1+\kappa}\le\eta+\kappa.}
\tag{A18.8}
\]

把记录视为箱 J 与成功/失败位 S，则
\[
H(Z)=H(J,S)\le\log(v+1)+h_2(e)
\le\log(v+1)+h_2(\eta+\kappa)=:H_*.
\tag{A18.9}
\]
只用了失败位的平均概率与 h_2 的凹性，未对每个分支单独用最坏概率界。其余外部系统（C、完整纯化、另一块全部环境等）全部保留。

## A18.5 量子条件得分及重优化信用的平坦记忆正规形

先记录任意扩张的普适界
\[
|t_K(A|U)|\le3S(\tau_A)\le3\log\dim A.
\tag{A18.10}
\]
证明可由 Round17 的 d_K(U)≤3ℓ 得上界 t+d≤S+ℓ≤3S；纯化对偶 t(A|U)=−t(A|W) 给下界。也可逐项展开纯态熵得同一结果。将 CU 视为整体条件系统，同界适用。

对 A18.4 的仪器，令 ρ^z_CA Q 为归一化后状态，p_z 为概率。因为仪器局部作用于 U，Σ_z p_zρ^z_CA=ρ_CA。保留经典记录后的条件熵精确平均，A18.5 给
\[
t_K(A|CU)\le\sum_zp_zt_K(A|CQ)_{\rho^z}+3H_*.
\]
失败总权重≤e，故
\[
\boxed{
t_K(A|CU)\le
\sum_{z\in\mathrm{good}}p_z t_K(A|CQ)_{\rho^z}
+3e\log\dim A+3H_*.
}
\tag{A18.11}
\]
good 分支的 Q 边缘严格平坦，量子相关全部保留，没有声称 CQ 系统经典化。

C 为空时，令 τ_A^z=Tr_Qρ_AQ^z、δ_z=a(K)−t_K(τ_A^z)。经典 ensemble 恒等式给
\[
d_K(Z)=\sum_zp_zt_K(\tau_A^z)-t_K(\tau_A)
=\delta_K(\tau_A)-\sum_zp_z\delta_z.
\]
再用互信息链式法则 d_K(ZQ)=d_K(Z)+Σ_zp_zd_K(Q)_{ρ^z}，得到保留局部信用的精确平均式
\[
d_K(ZQ)-\delta_K(\tau_A)
=\sum_zp_z[d_K(Q)_{\rho^z}-\delta_z].
\tag{A18.12}
\]
从而
\[
\boxed{
d_K(U)-\delta_K(\tau_A)
\le\sum_{z\in\mathrm{good}}p_z
[d_K(Q)_{\rho^z}-\delta_K(\tau_A^z)]
+3e\log\dim A+3H_*.
}
\tag{A18.13}
\]
这里用了 a(K)≥0：失败分支 d−δ=t(A|Q)−a(K)≤3log dim A。因此罕见分支的坏信用只按概率支付，未对各 δ_z 作次线性假设。

式 A18.13 的左端就是 t_K(A|U)−a(K)，故这一正规形确实保留了“量子条件得分对合法局部最大值的超额”。它只规整量子记忆的边缘谱，不控制其条件相关。

## A18.6 实际 n-qubit 内部 Bob 记忆的显式对数成本

在本任务中 U=B_2，D≤2^n，dim A≤2^n。取 n≥4，η=κ=n^(−2)。则 e≤2/n²。由 ln(1+κ)≥κ/2 及 2ln n≤n ln2，
\[
v+1\le4n^3,
\qquad H_*\le2+3\log n+h_2(2/n^2).
\]
因此 A18.11/A18.13 的总正规形误差不超过
\[
\boxed{
E_n=9\log n+6+3h_2(2/n^2)+6/n.
}
\tag{A18.14}
\]
这是一条所有相关输入、所有原噪声 p 一致成立的技术误差，不使用未知 Q 或泄漏收敛模。沿 dyadic 尺度 E_n/n 可求和。

但是 good 分支的 Q 维数仍可指数大；平坦边缘绝不意味着经典记忆、可分态或与 A 解耦。最大纠缠态的记忆边缘本来就平坦，它在本规约中可以完全不变。这是必须保留的失效边界。

## A18.7 作为合法 Bob 后处理的近最优保持

令 L:A→B 是任意信道，完整参考 R，D 是 A18.3 的高效仪器作用于 Bob 的一个子系统 U⊂B；Bob 保留 ZQ 和其余输出。新信道为 L'=D∘L，真互补包括旧环境与仪器复制寄存器 F。

输入熵不变，并且 t_L(τ)=2I(R:B)−3S(τ)。由 A18.4，
\[
\boxed{0\le t_L(\tau)-t_{L'}(\tau)\le2H_\tau(Z).}
\tag{A18.15}
\]
对所有输入由数据处理有 a(L')≤a(L)。若 τ 是 L 的 ε-近最优输入，则
\[
\boxed{a(L')-t_{L'}(\tau)\le\varepsilon+2H_\tau(Z).}
\tag{A18.16}
\]
同时
\[
0\le a(L)-a(L')\le\varepsilon+2H_\tau(Z).
\tag{A18.17}
\]
当 D 用 τ 在 Bob 子系统的边缘谱构造，以上是合法的输入依赖分析选择：固定 τ 后 D 是一个固定 CPTP 后处理。它不是协议免费获知 τ，也没有把仪器环境免费发送给 Bob。

特别取 L=K⊗K、U=B2，τ 为原联合近最优输入，则新信道 K⊗(D_τK) 在同一 A_n⊗A_n 域上，最大值和见证误差只改变 O(log n)。且 a(D_τK)≤a(K)，所以一旦对这种正规形见证证明合法的非对称局部 converse，就能支付回原任务的对数误差。

## A18.8 不能偷换的输入／输出分解

本仪器给 A1 边缘一个真正 ensemble：Σ_zp_zτ_A1^z=τ_A1。因此 A18.12 的局部信用完全合法。但它没有给原 A1A2 输入一个可直接沿原 K⊗K 前向计算的同一 ensemble。一般 Bob 后选态不等于 K 作用在其状态参考 Petz posterior 上。

若采用完整联合 Bob 后处理 A18.7，则需要使用新信道 K⊗D_τK 及其真互补 E1E2F。不能只把 Bob 换成 ZQ 而在互补中遗漏 F。纯化的不同记录之间仍可有相干；只有相应丢弃后的 Z 边缘严格经典。

## A18.9 尚未闭合的平坦记忆比较

以上已把内部量子记忆的任意谱规整为多项式数的平坦边缘分支，总代价显式 O(log n)，同时保留局部重优化信用及罕见分支权重。它没有证明 good 分支中的 d_K(Q)−δ_K(τ_A^z) 小，也没有支付原因果式的其余 T_caus 项。

需要的新增物理输入仍是：真实退极化重数核、有限近最优性及合法局部重优化，如何限制这些平坦记忆条件态的有符号贡献。单独声称“边缘平坦，所以普通 BKM 最优性会自动量子放大”是不成立的证明步骤。

最终 buffered r_I、真实正部面积预算、新容量数值区间和解析 tight rate 全部 OPEN。

## A18.10 实际模型的平坦记忆障碍：仅保留局部信用仍不够

本节反驳一个过强的后续候选：“对所有平坦边缘量子记忆 Q，d_K(Q)−δ_K(τ_A) 都是 o(n)”。它在实际 K_(n,p) 上已有线性反例；它不覆盖“内部可达且联合近最优”的额外假设。

令 d_n=dim A_n=Cat_(n/2)、ω_n=I/d_n，并令 Q 与 A_n 为最大纠缠纯态，故 Q 边缘也严格平坦。纯化对偶给
\[
t_{K_{n,p}}(A_n|Q)=-t_{n,p}(\omega_n),
\]
\[
d_{K_{n,p}}(Q)-\delta_{K_{n,p}}(\omega_n)
=-t_{n,p}(\omega_n)-a_n(p).
\tag{A18.18}
\]
记 c_n=n−log d_n。由 Round17 A21 的实际 Pauli 相对熵展开
\[
t_{n,p}(\omega_n)\le n[1-2h_4(p)]+3c_n,
\quad c_n\le2\log(n+1),\quad a_n(p)\le\log d_n=n-c_n.
\]
代入 A18.18 得
\[
d(Q)-\delta(\omega_n)
\ge2n[h_4(p)-1]-2c_n.
\tag{A18.19}
\]
在整个参数区间 p∈[3/14,1/4) 上，h_4 单调且
\[
h_4(3/14)=\log14-\frac{11}{14}\log11>\frac{15}{14}.
\]
最后不等式等价于严格整数证书 14^14>2^15·11^11。因此对所有偶数 n≥256，
\[
\boxed{
d(Q)-\delta(\omega_n)>
\frac n7-4\log(n+1)>0.
}
\tag{A18.20}
\]
n=256 时用 log257<9 和 256/7>36，之后 log(n+1)/n 严格递减即可。

与此同时，对 Q 的任何经典测量 X，诱导的是同一 ω_n 的合法 input ensemble，故恒有
\[
d_K(X)-\delta_K(\omega_n)=\sum_xp_xt_K(\sigma_x)-a_n\le0.
\tag{A18.21}
\]
由此可见，即使量子记忆边缘精确平坦，全部经典 ensemble 检验加局部重优化信用，仍然不能一般地推出量子条件比较。平坦记忆正规形必须与真实内部可达性及联合近最优性共同使用。

## A18.11 量子放大的模频率接口：只是一阶局部诊断

令 τ>0 在其支撑 P 上正定。自然对数 BKM 二次型为
\[
g_\tau(X)=\int_0^\infty\operatorname{Tr}
X^\dagger(\tau+sI)^{-1}X(\tau+sI)^{-1}ds.
\tag{A18.22}
\]
它也定义于任意复矩阵 X；X Hermitian 时是 −S 的 Hessian（除以 ln2）。对 r>0 定义偏斜模频率核
\[
g^{(r)}_\tau(X)=\int_0^\infty\operatorname{Tr}
X^\dagger(r\tau+sI)^{-1}X(\tau+sI)^{-1}ds.
\tag{A18.23}
\]
在 τ 特征基中系数为 [ln(rλ_i)−ln λ_j]/(rλ_i−λ_j)，相等时取连续极限。因为左右乘法由同一 τ 的函数组成，二次型为实非负。

若辅助边缘 ζ=Σ_α z_α|α⟩⟨α|>0，H=[H_αβ] 为 UA 上任意 Hermitian 扰动，则逐块展开 resolvent，并以 s=z_βu 换元，得
\[
\boxed{
g_{\zeta\otimes\tau}(H)
=\sum_{\alpha,\beta}\frac1{z_\beta}
g^{(z_\alpha/z_\beta)}_\tau(H_{\alpha\beta}).
}
\tag{A18.24}
\]
同样公式适用于 id⊗K 及 id⊗K^c 后的二次型。

因此，对固定参考 τ，普通最大点 Hessian只检验 r=1；非平坦辅助参考的量子放大还检验所有出现的 z_α/z_β。对于 ζ=I/m，全部模频率恰为1，但必须仍逐一处理量子矩阵块。

若 τ 是精确 t 最大点，则对所有无迹 Hermitian X，
\[
g_\tau(X)+2g_{K^c\tau}(K^cX)-2g_{K\tau}(KX)\le0.
\tag{A18.25}
\]
对任意无迹复 X 写 X=H+iJ，K 保持伴随，而 BKM 自伴实结构使二次型交叉项抵消，所以相同不等式对无迹复 X 成立。因此当 ζ=I/m 且 H 的辅助边缘和 A 边缘均为0时，A18.24 给出在乘积点 ζ⊗τ 的量子相关方向上非正 Hessian。

这只是乘积参考点处的局部必要条件。沿从 ζ⊗τ 到真实相关态的仿射路径，中间参考一般非乘积，A18.24 的分块简化不再成立。A18.10 的线性障碍也说明“边缘平坦”本身不能替代沿全路径成立的比较。本文没有将该 Hessian 诊断升级为非线性完整信道序。

## A18.12 有限近最优性对受控相对方向的无最小特征值曲率界

本节将精确最大点的 BKM 必要条件推广到有限 ε-近最优输入，但不声称这已足够量子放大。取 τ 在其支撑 P 上正定、a(K)−t_K(τ)≤ε。令 X=X†、TrX=0、X=PXP，并满足相对支配条件
\[
-\tau\preceq X\preceq\tau.
\tag{A18.26}
\]
定义自然对数曲率缺陷
\[
C_\tau(X)=g_\tau(X)+2g_{K^c\tau}(K^cX)-2g_{K\tau}(KX).
\tag{A18.27}
\]
所有输出逆均在各自支撑内取，故不使用 p≠q 环境参考之间的相对熵。

**定理。** 对任意 0<h<1，
\[
\boxed{
C_\tau(X)\le\frac{2\varepsilon\ln2}{h^2}
+\frac{5h}{1-h}g_\tau(X).
}
\tag{A18.28}
\]
特别对 0<ε≤1/8，取 h=ε^(1/3)，得到
\[
\boxed{C_\tau(X)<12\varepsilon^{1/3}.}
\tag{A18.29}
\]
ε=0 时 h→0 恢复 Cτ(X)≤0。

**证明。** 由 A18.26，τ_s=τ+sX 在 |s|<1 合法，且
\[
(1-|s|)\tau\preceq\tau_s\preceq(1+|s|)\tau.
\]
CP 性使同样的相对支配适用于 Kτ_s 和 K^cτ_s。若正矩阵 A≥cB，则 resolvent 逆序和张量积正序给 g_A(Y)≤g_B(Y)/c。由此对三个 BKM 二次型均有
\[
\frac1{1+|s|}g_\omega(Y)
\le g_{\omega+sY}(Y)
\le\frac1{1-|s|}g_\omega(Y).
\]
因此
\[
C_{\tau_s}(X)\ge C_\tau(X)
-\frac{|s|}{1-|s|}
[g_\tau(X)+2g_{K^c\tau}(K^cX)+2g_{K\tau}(KX)].
\]
由相对熵 DPI 二阶微分得到 BKM 单调性 g_Kτ(KX),g_Kcτ(KcX)≤g_τ(X)，故 |s|≤h 时
\[
C_{\tau_s}(X)\ge C_\tau(X)-\frac{5h}{1-h}g_\tau(X).
\]
令 f(s)=t_K(τ_s)。则 f''(s)=C_(τ_s)(X)/ln2。有限最大值给 f(h)+f(−h)−2f(0)≤2ε。使用精确三角核积分
\[
f(h)+f(-h)-2f(0)
=\frac1{\ln2}\int_{-h}^{h}(h-|s|)C_{\tau_s}(X)ds
\]
即得 A18.28。

最后，X=τ^(1/2)Hτ^(1/2)、H=H†、||H||∞≤1。对 τ 的特征值 a,b，标量不等式
\[
\frac{\ln a-\ln b}{a-b}\le\frac12(a^{-1}+b^{-1})
\]
由 sinh y≥y 得到。对 Hermitian X 的矩阵元求和，
\[
g_\tau(X)\le\operatorname{Tr}X\tau^{-1}X
=\operatorname{Tr}\tau H^2\le1.
\]
取 h=ε^(1/3)≤1/2，A18.28 右端≤(2ln2+10)ε^(1/3)<12ε^(1/3)。□

该界没有 min eigenvalue、rank 或输入维数因子，但其方向必须由 τ 相对支配。它不自动控制支持旋转方向，也不控制相关量子参考沿整条路径的曲率。将这种有限曲率界逐块放大到指数维量子记忆时，还必须给出全矩阵块的加权控制，不能将标量 12ε^(1/3) 无条件逐项相加。

**利用对称扰动可将有限误差改进为平方根。** 对同样 τ、X 和任意 0<h<1，实际成立
\[
\boxed{
C_\tau(X)\le\frac{2\varepsilon\ln2}{h^2}
+\frac{h^2}{(1-h^2)^2}g_{K\tau}(KX).
}
\tag{A18.30}
\]
因此当 0<ε≤1/16，h=ε^(1/4) 给出
\[
\boxed{C_\tau(X)<4\sqrt\varepsilon.}
\tag{A18.31}
\]

证明 A18.30：对三个输出中的任意一对 ω,Y（±Y≤ω），令 R_t=(ω+tI)^−1、A_t=R_t^(1/2)YR_t^(1/2)，则 A_t Hermitian 且 ||A_t||∞≤1。resolvent 恒等式及循环迹给
\[
g_{\omega+sY}(Y)=\int_0^\infty
\operatorname{Tr}[A_t^2(I+sA_t)^{-2}]dt.
\]
逐个特征值 a∈[−1,1] 使用
\[
\frac12[(1+sa)^{-2}+(1-sa)^{-2}]
=\frac{1+s^2a^2}{(1-s^2a^2)^2}
\in\left[1,1+\frac{3s^2}{(1-h^2)^2}\right],\quad |s|\le h,
\]
得到
\[
2g_\omega(Y)\le g_{\omega+sY}(Y)+g_{\omega-sY}(Y)
\le2g_\omega(Y)+\frac{6s^2}{(1-h^2)^2}g_\omega(Y).
\]
对 C 的正输入项和正环境项使用下界，对负 Bob 项使用上界：
\[
C_{\tau_s}(X)+C_{\tau_{-s}}(X)
\ge2C_\tau(X)-\frac{12s^2}{(1-h^2)^2}g_{K\tau}(KX).
\]
对称三角核积分中 ∫_0^h(h−s)s²ds=h⁴/12，故
\[
2\varepsilon\ge f(h)+f(-h)-2f(0)
\ge\frac{h^2}{\ln2}C_\tau(X)
-\frac{h^4}{\ln2(1-h^2)^2}g_{K\tau}(KX).
\]
整理即 A18.30。由于 g_Kτ(KX)≤1、h²=√ε≤1/4，右端系数≤2ln2+16/9<4，得到 A18.31。□

平方根界仍是支持内、相对支配方向上的局部必要条件；它没有消除 A18.24 的量子放大量词，更没有完成非线性内部因果补偿。

## A18.13 高斯矩阵级数把有限曲率误差提升到任意维平坦量子记忆

下面不逐个矩阵块支付 A18.30 的常数误差。利用全部块的共同相对正性，可以把量子记忆维数因子替换为输入支撑维数的对数。唯一调用的外部定理是 Tropp 的 matrix Gaussian series tail inequality，Theorem 4.1、Eq.(4.4)；其余计算在此给出。

设 τ_A 的支撑维数为 d，δ=a(K)−t_K(τ)；令 U 的维数为 m、ω=I_U/m⊗τ。取 H=H†，满足
\[
\operatorname{Tr}_A H=0,\qquad \operatorname{Tr}_U H=0,
\qquad-\omega\preceq H\preceq\omega.
\tag{A18.32}
\]
所有输入算子限制到 supp τ；输出也各自限制到 Kτ、K^cτ 的支撑。定义放大曲率与 Bob metric
\[
\mathfrak C_\omega(H)=g_\omega(H)
+2g_{(\mathrm{id}\otimes K^c)\omega}((\mathrm{id}\otimes K^c)H)
-2g_{(\mathrm{id}\otimes K)\omega}((\mathrm{id}\otimes K)H),
\]
\[
\mathfrak g_B(H)=g_{(\mathrm{id}\otimes K)\omega}((\mathrm{id}\otimes K)H).
\tag{A18.33}
\]
这些 metric 仍用自然对数，与 A18.22 一致。取任意 0<η<1，令
\[
L^2=2\ln(2d/\eta).
\]
则对任意 0<h<1，
\[
\boxed{
\mathfrak C_\omega(H)
\le\frac{2\delta\ln2\,L^2}{h^2}
+\frac{h^2}{(1-h^2)^2}\mathfrak g_B(H)
+3\eta(L^2+2).
}
\tag{A18.34}
\]
特别，\(\mathfrak g_B(H)\le g_\omega(H)\le1\)。式 A18.34 不含 m 或最小非零特征值。

**证明：建立矩阵级数。** 在 U 的任意正交基写 H=[H_ab]，定义
\[
C=m(I_U\otimes\tau^{-1/2})H(I_U\otimes\tau^{-1/2}).
\]
由 A18.32，C=C† 且 ||C||∞≤1。取如下 Hermitian、无迹的 A 方向：
\[
X_{aa}=\sqrt m H_{aa},\quad
X_{ab}^{\mathrm R}=\sqrt{2m}\,\frac{H_{ab}+H_{ab}^\dagger}{2},\quad
X_{ab}^{\mathrm I}=\sqrt{2m}\,\frac{H_{ab}-H_{ab}^\dagger}{2i}\quad(a<b).
\tag{A18.35}
\]
每个方向无迹来自 Tr_A H=0，而非单独假设块无迹。以单指标 i 记这些方向，令 A_i=τ^(−1/2)X_iτ^(−1/2)。非交换平方也恰好满足
\[
\begin{aligned}
\sum_iA_i^2
&=\frac1m\left[\sum_aC_{aa}^2+
2\sum_{a<b}\big((\operatorname{Re}C_{ab})^2+(\operatorname{Im}C_{ab})^2\big)\right]\\
&=\frac1m\sum_{a,b}C_{ab}C_{ba}
=\frac1m\operatorname{Tr}_U C^2\preceq I_A.
\end{aligned}
\tag{A18.36}
\]
这里用 2[(Re Z)^2+(Im Z)^2]=ZZ†+Z†Z，不要求块相互 commute。

令 {γ_i} 为独立实标准高斯，Z=Σ_iγ_iA_i、X_γ=Σ_iγ_iX_i=τ^(1/2)Zτ^(1/2)。平坦块公式 A18.24、实虚部分解及 Eγ_iγ_j=δ_ij 给出三个精确二阶矩恒等式，例如
\[
\mathbb E g_\tau(X_\gamma)=g_\omega(H),\quad
\mathbb E g_{K\tau}(KX_\gamma)=\mathfrak g_B(H),\quad
\mathbb E C_\tau(X_\gamma)=\mathfrak C_\omega(H).
\tag{A18.37}
\]
这一步保留完整量子块，不是随机测量或把 U 经典化。

**证明：截断高斯尾。** Tropp Theorem 4.1 在固定 Hermitian 系数且 ||ΣA_i²||≤1 时给
\[
\Pr(\|Z\|_\infty>u)\le2d\,e^{-u^2/2}.
\]
因此选定 L 后
\[
\mathbb E[\|Z\|_\infty^2\,1_{\{\|Z\|>L\}}]
\le L^2\eta+\int_{L^2}^{\infty}2d\,e^{-v/2}dv
=\eta(L^2+2).
\tag{A18.38}
\]
在 good 事件 ||Z||≤L 上，Y_γ=X_γ/L 满足 −τ≤Y_γ≤τ，故 A18.30 适用：
\[
C_\tau(X_\gamma)\le
\frac{2\delta\ln2\,L^2}{h^2}
+\frac{h^2}{(1-h^2)^2}g_{K\tau}(KX_\gamma).
\]
在其余事件上，DPI 和 A18.12 的 RLD 比较给
\[
C_\tau(X_\gamma)\le g_\tau(X_\gamma)+2g_{K^c\tau}(K^cX_\gamma)
\le3g_\tau(X_\gamma)\le3\|Z\|_\infty^2.
\]
对两事件分别按概率平均，metric 项非负，可以把 good 事件积分扩大为全部积分。结合 A18.37–38，得到 A18.34。最后 g_ω(H)≤Tr Hω^(−1)H=Tr ω C²≤1、BKM DPI 给 Bob 项界。□

这里的随机方向还可写成一个真正的合法局部输入 ensemble，而不是输出分支的假 posterior。对每个 good γ，使用两个等权合法输入 τ±(h/L)X_γ；对 bad 事件使用 τ 本身，并保留原高斯概率权重。每个正负对的平均就是 τ，故整个 ensemble 的 barycenter 严格为 τ。它只是用于局部重优化的分析性比较态，不声称该 ensemble 由测量原内部记忆得到。坏事件的二阶贡献按 A18.38 支付，而不是重新归一化后删除。

**量词与限度。** δ 是实际局部重优化亏损，可以很大；本定理没有从联合近最优性推断局部近最优性。d 仅为输入支撑维数，log d≤n，因此付出的 L²=O(n+ln(1/η))。但定理仍只控制平坦乘积参考处、相对支配方向上的曲率。下一节给一段有限相关路径的正确积分方式。

## A18.14 有限弱相关中的局部信用自动支付：不假设局部边缘近最优

取任意兼容 ρ_UA，其 U 边缘严格为 I_U/m，A 边缘为 τ。写 ω=I_U/m⊗τ。假设存在 0<κ<1，
\[
-\kappa\omega\preceq\rho-\omega\preceq\kappa\omega.
\tag{A18.39}
\]
令 H=(ρ−ω)/κ，则 A18.32 成立。记
\[
j(\kappa)=\kappa+(1-\kappa)\ln(1-\kappa)>0,
\quad
\frac{\kappa^2}{2}\le j(\kappa)\le\frac{\kappa^2}{2(1-\kappa)}.
\tag{A18.40}
\]
后一个上下界直接由
j(κ)=κ²∫_0^1(1-v)/(1−κv)dv 得到。取 0<η<1、L²=2ln(2d/η)，并要求
\[
j(\kappa)L^2\le\frac1{16}.
\tag{A18.41}
\]
则有如下保留局部重优化信用的维数一致界：
\[
\boxed{
\begin{aligned}
d_K(U)_\rho-\delta_K(\tau)
\le{}&-\frac12\delta_K(\tau)
+\frac{64j(\kappa)^2L^2}{9\ln2}
+\frac{3j(\kappa)\eta(L^2+2)}{\ln2}\\
&+\frac{2\kappa^3}{3\ln2(1-\kappa^2)}.
\end{aligned}}
\tag{A18.42}
\]
特别，若 κ≤1/2 且 κ²L²≤1/16，则条件 A18.41 成立，正误差至多
\[
\frac{64\kappa^4L^2}{9\ln2}
+\frac{3\kappa^2\eta(L^2+2)}{\ln2}
+\frac{8\kappa^3}{9\ln2}.
\tag{A18.43}
\]
此处 U 维数完全不出现，也没有要求 τ 的 δ 小或在局部极大点。

**证明。** 固定边缘使
\[
d_K(U)=D(\rho\Vert\omega)
+2D((\mathrm{id}\otimes K^c)\rho\Vert(\mathrm{id}\otimes K^c)\omega)
-2D((\mathrm{id}\otimes K)\rho\Vert(\mathrm{id}\otimes K)\omega).
\]
令 ω_v=ω+vκH。相对熵沿仿射路径的 Hessian 积分（与 B18.34 同式，注意此处 g 用自然对数）给
\[
d_K(U)=\frac{\kappa^2}{\ln2}\int_0^1(1-v)\mathfrak C_{\omega_v}(H)dv.
\tag{A18.44}
\]
由 (1−vκ)ω≤ω_v≤(1+vκ)ω，BKM 关于参考的逆序单调性和齐次性，
\[
\begin{aligned}
\mathfrak C_{\omega_v}(H)
&\le\frac{g_\omega(H)+2g_{(\mathrm{id}\otimes K^c)\omega}((\mathrm{id}\otimes K^c)H)}{1-v\kappa}
-\frac{2\mathfrak g_B(H)}{1+v\kappa}\\
&=\frac{\mathfrak C_\omega(H)}{1-v\kappa}
+\frac{4v\kappa}{1-v^2\kappa^2}\mathfrak g_B(H).
\end{aligned}
\tag{A18.45}
\]
这保留了有符号的背景曲率，不能把三个 entropy Hessian 分别取绝对值。若 Γ≥0 为 A18.34 的右端，则用 C_ω≤Γ、g_B≤1，并积分 ∫v(1−v)dv=1/6，得到
\[
d_K(U)\le\frac{j(\kappa)}{\ln2}\Gamma
+\frac{2\kappa^3}{3\ln2(1-\kappa^2)}.
\tag{A18.46}
\]
选择 h²=4j(κ)L²≤1/4，A18.34 的亏损项在 A18.46 中恰为 δ/2；其他项满足 (1−h²)^−2≤16/9。减去 δ 得 A18.42。κ≤1/2 时 j(κ)≤κ²，1/(1−κ²)≤4/3，得到 A18.43。□

**对实际任务的贡献与剩余缺口。** A18.13–14 确认了一种受控的有限近最优性量子提升机制：先用实际局部重优化亏损支付曲率，再沿一段弱相关路径积分。它避免了“联合近最优 ⇒ 每个边缘近最优”这一错误假设。A18.4–6 的平坦分支可直接检验 A18.39；若实际物理核能提供一个带概率权重的弱相关部分，则其局部信用超额由 A18.42 计算。

但 A18.4 本身**没有**保证 A18.39，实际近最优性也**尚未**保证弱相关部分具有足够权重。A18.10 的外部最大纠缠反例仍位于强相关部分；它违反 κ<1。此定理不支付原完整因果式的其他项，因此不是 b_n−2a_n 的有效尾界。需继续研究真实内部可达结构如何共同补偿强相关分支与原因果正项，不能把这些成本删去。
