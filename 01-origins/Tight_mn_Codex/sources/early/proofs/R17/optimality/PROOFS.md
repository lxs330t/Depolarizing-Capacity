# A 分支：外部量子条件、内部因果条件与实际重数损失

全部对数以 2 为底。本文中有限恒等式独立从熵展开证明；不将恒等式本身误报为有效容量界。最终 tight rate 与有效 G_n 尾界均未闭合。

## A1. 对象、两种近最优性及经典标签检验

设 K:A→B 为有限维 CPTP 信道，V:A→BE 为真正 Stinespring 等距嵌入，K^c:A→E 为整个互补。对输入 τ_A 和其完整纯化 ψ_RA，令

\[
\ell_K(\tau)=I(R:E),\quad
t_K(\tau)=2S(B)-2S(E)-S(A)=S(A)-2\ell_K(\tau),
\quad a(K)=\max_\tau t_K(\tau).
\tag{A1}
\]

这些定义对 K=K_(n,p) 和 K=K_(n,p)^tensor2 使用不同的完整输入域；后者最大值为 b_n，不能以 a_(2n) 直接替换。

有限 ε-近最优表示 a(K)−t_K(τ)≤ε。它不包含未知 Q，也不自动意味着一个显式小泄漏。原渐近近最优序列的 ℓ=o(n) 则依赖此前已建立的操作/极限归约。

对任何 τ=Σ_x r_xσ_x，令 X 为经典标签。对三个熵使用 S(Σrσ)=ΣrS(σ)+χ，逐项得

\[
t_K(\tau)-\sum_xr_xt_K(\sigma_x)
=2I(X:B)-2I(X:E)-I(X:A).
\tag{A2}
\]

因为每个 t_K(σ_x)≤a(K)，有限近最优性给出

\[
I(X:A)+2I(X:E)-2I(X:B)\le\varepsilon.
\tag{A3}
\]

A2/A3 是继承 Round13/16 的恒等式，此处重推以核查方向。X 不作为免费发送的物理资源。

## A2. 量子条件得分与纯化对偶 [有限、一般信道]

令 ω_UA 为任意 τ_A 的量子扩张，纯化为 |ψ>_UWA。定义

\[
t_K(A|U)=2S(B|U)-2S(E|U)-S(A|U),
\]
\[
d_K(U)=t_K(A|U)-t_K(\tau)
=I(U:A)+2I(U:E)-2I(U:B).
\tag{A4}
\]

证明 A4：分别代入 S(Z|U)=S(Z)−I(U:Z)，三个条件熵中 S(U) 的系数正确抵消。

V 作用后 U W B E 为纯态，故 S(BU)=S(EW)、S(EU)=S(BW)，输入端 S(AU)=S(W)、S(AW)=S(U)。直接代入：

\[
\begin{aligned}
t_K(A|U)
&=2S(EW)-2S(BW)-S(W)+S(U)\\
&=-t_K(A|W).
\end{aligned}
\tag{A5}
\]

因此
\[
d_K(U)+d_K(W)=-2t_K(\tau).
\tag{A6}
\]

这是一条带符号对偶，不是 d_K(U) 的正性。把两个互补条件系统都替换成同一个经典 ensemble 会丢失这个结构。

**相对于源条件熵的精确偏差。** 主控提出、A 直接熵展开核查：若 C W A 纯，最终 C W B E 纯，则
\[
\begin{aligned}
t_K(A|C)-S(A|C)
&=2[S(EW)-S(BW)-S(W)+S(C)]\\
&=2[I(C:E)-I(W:E)].
\end{aligned}
\tag{A6b}
\]
完整纯化为 CW，所以 I(CW:E)=ℓ。两个互信息均在 [0,ℓ]，故
\[
\boxed{|t_K(A|C)-S(A|C)|\le2\ell.}
\tag{A6c}
\]
C 为空时偏差为−2ℓ，C 为整个纯化时偏差为+2ℓ，常数2尖锐。此式同时控制同一输入的所有外部条件 score，不引入记忆维数或迹距离近似。

## A3. 整体外部量子扩张的无维数泄漏界 [有限、一般信道]

**定理。** 对任意 ω_UA，记 u=I(U:A) 和 ℓ=ℓ_K(τ)，则
\[
0\le I(U:A)-I(U:B)\le\ell,
\qquad I(U:E)\le\min\{u,\ell\},
\tag{A7}
\]
\[
\boxed{d_K(U)\le\min\{3u,\,4\ell-u\}\le3\ell.}
\tag{A8}
\]

**证明。** U W 是 τ 的一个完整纯化，与原 R 差参考等距嵌入，所以 I(UW:E)=ℓ。由输入等距不变性、链式法则和纯态 CMI 对偶，
\[
I(U:A)-I(U:B)=I(U:E|B)=I(U:E|W).
\]
此量非负，且 I(U:E|W)≤I(UW:E)=ℓ。另由 E 为 A 的局部信道和丢弃 W 的 DPI，I(U:E)≤u、I(U:E)≤ℓ。写 l_U=I(U:A)−I(U:B)，则
\[
d_K(U)=-u+2l_U+2I(U:E)\le4\ell-u.
\]
也有 d_K(U)≤u+2I(U:E)≤3u。若 u≤ℓ 用 3u≤3ℓ；若 u≥ℓ 用 4ℓ−u≤3ℓ，得 A8。□

**一般情形系数 3 尖锐。** 取 A=A_0 A_1，K=R_(A0)⊗id_(A1)，τ=I_(A0)/d⊗τ_(A1)，U 为 A0 的完整纯化，W 为 A1 的完整纯化。环境保留 A0，Bob 的 A0 输出固定，则 u=I(U:E)=ℓ=2log d、I(U:B)=0，从而 d_K(U)=3ℓ。此例不属于实际退极化模型，也不是近最优反例。

**实际结论的作用域。** 对整个原渐近近最优输入，若已知 ℓ=o(n)，则所有外部扩张的正条件得分增益至多 3ℓ=o(n)，即使全态迹距离完全不解耦。这不产生有效收敛速度，也不能用于局部边缘 τ_i，后者的完整参考是 R A_(other)，其泄漏可能广延。

**任意外部量子条件的强化。** D 分支提出、A 独立核查：对任意扩张 ρ_CYA，纯化为 C Y W A，令
\[
u=I(Y:A|C),\quad e=I(Y:E|C),
\quad v=I(Y:A|C)-I(Y:B|C).
\]
等距不变性、链式法则与最终纯态对偶给
\[
v=I(Y:E|CB)=I(Y:E|W)\ge0.
\]
由条件 DPI 和 e,v 分别嵌入全参考环境信息 I(CYW:E)=ℓ，
\[
0\le e,v\le\min\{u,\ell\}.
\]
于是定义 d_K(Y|C)=t_K(A|CY)−t_K(A|C)，有精确式与无维数界
\[
\boxed{d_K(Y|C)=-u+2(e+v)
\le\min\{3u,4\ell-u\}\le3\ell,}
\tag{A8b}
\]
\[
\boxed{0\le d_K(Y|C)+I(Y:A|C)\le4\ell.}
\tag{A8c}
\]
所以当整个输入的泄漏率为零时，增添任意外部量子条件对 tilted 得分的影响，在 rate 层面与对源熵 S(A|C) 的影响一致；并不要求联合态在迹距离上接近乘积。对局部块使用此式时，右端必须是该局部块带完整参考的 ℓ_loc，不能换成联合 ℓ_12。

## A4. 局部边缘的完整参考与内部因果相关 [实际双块]

对纯 ψ_RA1A2 施加两个实际信道，最终 R B1 E1 B2 E2 纯。第 1 块作为单独输入 τ_1 时，其完整参考 R A2 经过第二块等距嵌入后为 R B2 E2。因而

\[
\ell^{loc}_1=I(RB_2E_2:E_1)
=S(E_1)+S(B_1E_1)-S(B_1).
\tag{A9}
\]

另一方面，展开右端三个互信息：
\[
\begin{aligned}
&I(E_1:E_2)+I(E_1:B_2|B_1)+I(R:E_1|E_2)\\
={}&S(E_1)+S(E_2)-S(E_1E_2)\\
&+S(E_1B_1)+S(B_1B_2)-S(B_1)-S(E_1B_1B_2)\\
&+S(RE_2)+S(E_1E_2)-S(E_2)-S(RE_1E_2).
\end{aligned}
\]
纯态性给 S(RE2)=S(E1B1B2)、S(RE1E2)=S(B1B2)，故
\[
\boxed{\ell^{loc}_1
=I(E_1:E_2)+I(E_1:B_2|B_1)+I(R:E_1|E_2).}
\tag{A10}
\]
同理得到第 2 块。末项≤ℓ_12=I(R:E1E2)，前两项不由 ℓ_12 单独控制。

**一般信道精确最大点的校准例。** 令每块 A_i=L_iG_i，K_i=id_(Li)⊗R_(Gi)，dim L_i=d、dim G_i=g。单块 t(ρ_LG)=2S(L)−2S(G)−S(LG)≤S(L)−S(G)≤log d，第一步由 S(LG)≥S(L)−S(G)。故 a=log d，由 I_L/d⊗|0><0|_G 达到。取
\[
\tau_{12}=I_{L_1}/d\otimes I_{L_2}/d\otimes|\Phi_g\rangle\langle\Phi_g|_{G_1G_2}.
\]
整个两块信道同样只传 L1L2，故 b=2log d，且该 τ 正好达到。完整 R 只纯化 L1L2，因此 ℓ_12=0。却有
\[
\ell^{loc}_i=2\log g,\quad t(\tau_i)=\log d-3\log g,
\quad\delta_i=3\log g.
\]
又 c=I(A1:A2)=2log g、ζ=I(E1:E2)=2log g、χ=I(B1:B2)=0，所以 Xi=c−2χ+2ζ=6log g=δ1+δ2，净联合增益为零。

此例说明：即使精确联合最大、全参考泄漏为零，内部相关和局部泄漏也不必小；局部重优化信用可以精确支付它们。它是补偿型不等式的校准，不是实际退极化模型反例。

## A5. 将经典化的有符号余项完全写成实际 Bob 重数损失 [有限、实际模型]

从任意扩张 ω_UA 出发，选择量子到经典测量通道 M:U→X，令 W_M:U→XF 为其 Stinespring 等距嵌入。X A 边缘为经典-量子态；保留 F 时 X 不一定在整个态中经典。再以 W 纯化 X F A，使 |ψ>_XFWA 纯。所有这些寄存器都在 A 的物理信道外部。

定义有符号测量余项
\[
r_p=d_{K_p}(U)-d_{K_p}(X).
\]
由 isometry U≃XF 及链式法则，精确地
\[
\boxed{r_p=I(F:A|X)+2I(F:E_p|X)-2I(F:B_p|X).}
\tag{A11}
\]
由于 XFAW 纯，CMI 对偶给
\[
\alpha:=I(F:A|X)=I(F:A|W)=S(F|X)+S(F|W)\ge0.
\tag{A12}
\]
最终 X F W Bp Ep 亦纯。展开两个 CMI 并用互补熵逐项抵消，得到
\[
I(F:E_p|X)+I(F:B_p|W)=S(F|X)+S(F|W)=\alpha.
\tag{A13}
\]
因此
\[
\boxed{r_p=3\alpha-2I(F:B_p|X)-2I(F:B_p|W).}
\tag{A14}
\]
定义真实 Bob 损失
\[
D_{0p}^{C}=I(F:A|C)-I(F:B_p|C),\quad C=X,W.
\]
则
\[
\boxed{r_p=-\alpha+2(D_{0p}^{X}+D_{0p}^{W}).}
\tag{A15}
\]

现在令 A=A_n 为完整 singlet，K_p=K_(n,p)。Round16 的实际 instrument 定理适用任意外部 X,W,F。对起点 p=0，旧总自旋 J_old=0 确定，历史合并项 I(F:J_old|...) 精确为零。因此
\[
D_{0p}^{C}=\mathcal L_{0\to p}(F|C),\quad C=X,W,
\]
从而得到 **零历史误差的锚定公式**
\[
\boxed{
r_p=-\alpha+2\mathcal L_{0\to p}(F|X)
                 +2\mathcal L_{0\to p}(F|W).
}
\tag{A16}
\]
这是对实际量子重数核的精确 reduction，不使用辅助经典误差标签。它把经典到量子条件的差额定位为：两个互补外部条件下的实际重数损失，相对于输入条件相关 α 的平衡。

若 τ 为有限 ε-近最优，则 A3 适用测量标签 X：
\[
\boxed{d_{K_p}(U)\le\varepsilon-\alpha
+2\mathcal L_{0\to p}(F|X)+2\mathcal L_{0\to p}(F|W).}
\tag{A17}
\]
要从此得到有用 quantum-conditioned 比较，需要证明两个损失之和≤α/2加上可支付的局部重优化信用/显式余项；该补偿不等式尚未证明。

对一般有限 p<q，A14 给
\[
r_q-r_p=2\{D_{pq}^{X}+D_{pq}^{W}\}\ge0.
\tag{A18}
\]
套 Round16 单完整区间定理，d_n=log2(n/2+1)，有
\[
2(\mathcal L_{p\to q}^{X}+\mathcal L_{p\to q}^{W})
\le r_q-r_p
\le2(\mathcal L_{p\to q}^{X}+\mathcal L_{p\to q}^{W})+4d_n.
\tag{A19}
\]
没有对本块环境做旋转不变假设；环境项由纯化对偶转成 Bob 项后才使用实际核定理。

**泄漏控制与符号校准。** 由 A13 和对称式，D_0p^X=I(F:E_p|W)、D_0p^W=I(F:E_p|X)。二者均≤min{α,ℓ}，所以
\[
r_p\le-\alpha+4\min\{\alpha,\ell\}\le3\ell.
\tag{A20}
\]
对 U=完整纯化 R，采用 Schmidt 基复制测量，W 平凡，α=Sτ。测量条件输入纯，故 A2 给 d(X)=−tτ；纯态互补直接给 d(U)=−2tτ，因此 r_p=−tτ。故在正的广延得分输入上，有符号余项可以为负广延量，即使 α 广延。不能要求每个扩张的 α=o(n) 来证明所需结论。

**统一写法。** A16 不只适用于测量余项。对任意纯化 C Y W A，u=I(Y:A|C)=I(Y:A|W)，同样的纯态熵展开给
\[
\boxed{d_{K_p}(Y|C)=3u-2I(Y:B_p|C)-2I(Y:B_p|W)
=-u+2\mathcal L_{0\to p}(Y|C)+2\mathcal L_{0\to p}(Y|W).}
\tag{A20b}
\]
两损失分别等于 e,v，均≤min{u,ℓ}，复得 A8b。测量经典化的余项只是 Y=F、C=X 的情形。这一写法将“量子条件得分如何偏离源条件熵”与两个互补记忆下的真实重数信息流直接对应，零历史误差仍依赖原始 singlet 起点。

## A6. 实际全输入域的统一 tilted 条件序为何过强

本节给实际 K_(n,p) 的全域方法障碍，而非近最优类反例。

令 d_n=dim A_n=Cat_(n/2)，ω_n=I_(A_n)/d_n，q_n=n−log d_n。物理输入 ρ_n=V_nω_nV_n† 满足
\[
D(\rho_n\Vert I/2^n)=q_n.
\]
对标准 Pauli 互补，完全混合物理输入的环境输出是 ζ_p=diag(w_p^tensor n)，且任何输入的该环境对角均为 w_p^tensor n。令
\[
D_B=D(K_p\omega_n\Vert I/2^n)=n-S(B),
\quad D_E=D(K_p^c\omega_n\Vert\zeta_p)=nh_4(p)-S(E),
\]
其中 h_4(p)=h_2(p)+p log 3。DPI 给 0≤D_B,D_E≤q_n。代入得精确式
\[
t_{n,p}(\omega_n)=n[1-2h_4(p)]+q_n-2D_B+2D_E,
\]
故
\[
\boxed{
n[1-2h_4(p)]-q_n\le t_{n,p}(\omega_n)
\le n[1-2h_4(p)]+3q_n.
}
\tag{A21}
\]
由 central binomial coefficient 是 n+1 个二项式系数中的最大者，binom(n,n/2)≥2^n/(n+1)，故
\[
q_n\le\log[(n+1)(n/2+1)]\le2\log(n+1).
\tag{A22}
\]

S_n 在完整 singlet 重数 A_n 上为不可约 Specht 表示；这是 Schur–Weyl 双中心化分解的标准内容。因而任意输入的置换平均为 ω_n。实际物理 Pauli 噪声置换协变，故置换不改变 t。

若 t_K 在全域凹，则对任意最大点 τ_* 的有限置换 orbit ensemble，
t_K(ω_n)≥average t_K(U_πτ_*U_π†)=a_n。
所以平坦态必须最优。

更一般地，若要求所有 τ、其所有经典 ensemble 都满足 dτ(X)≤r_n，则对最大点的 orbit ensemble，其平均 ω_n 上由 A2 得
\[
\boxed{r_n\ge a_n-t_{n,p}(\omega_n).}
\tag{A23}
\]

**全有限、统一参数区间证书。** 取 p∈[1/8,1/4)。因为 h_4 单调增加，而
\[
h_4(1/8)=3/8+(7/8)\log(8/7)+(1/8)\log3>39/64,
\]
其中 ln(8/7)≥1/8、ln2<1、log3>1，故 2h_4(p)−1>7/32。由 A21/A22，
\[
t_{n,p}(\omega_n)<-(7/32)n+6\log(n+1).
\tag{A24}
\]
函数 log(n+1)/n 严格递减，n=256 时 6log257<54<56=(7/32)256。因此对所有偶数 n≥256、所有 p∈[1/8,1/4)，平坦态得分严格为负。纯输入 t=0，故
\[
\boxed{a_n-t_{n,p}(\omega_n)>(7/32)n-6\log(n+1)>0.}
\tag{A25}
\]
因此覆盖全部输入的 dτ(U)≤o(n) 比较甚至在经典 U=X 上就失败，且有显式线性障碍。这个平均态 ω_n 不是近最优输入，所以不否定近最优支持或实际可达条件族的补偿比较。

**低噪声的定性补充。** A21 给平坦率极限 1−2h_4(p)。继承 a_n/n→Q(N_p)，并引用已知 coding lower bound Q(N_p)≥max{0,1−h_4(p)}，则
\[
\liminf_n\frac{a_n-t_{n,p}(\omega_n)}n
\ge\max\{0,1-h_4(p)\}-(1-2h_4(p))>0
\tag{A26}
\]
对所有 p>0 成立。A26 依赖继承操作极限和已知编码定理，没有有效起始 n，不当作本轮有效增益尾。A25 则是独立的全有限显式障碍。

## A7. 一手文献中的 signed-shadow 证书与本问题的接口

已读 Zhu–Wang arXiv:2607.24693v3，5 Oct 2026，现题 Quantum incapacity from observable shadows。通用充分条件是：同输入信道 M:A→E、N:A→B 存在一个固定的复线性、保持伴随映射 J:L(B)→L(E)，满足 J†M=N，且外层映射
\[
\Delta_J(\rho)=L_{N\rho}-J^\dagger L_{M\rho}J,
\quad L_\theta(X)=\theta X,
\]
作为 A→L(HS(B)) 的映射是 CP。Proposition S4 将其等价于任意量子参考下的方差收缩；Theorem S5/Lemma S6 转成全参考、全 faithful 输入的 BKM 比较；Lemma S2 用仿射路径积分转成 reference-complete 相对熵序；Lemma S7 处理输出支撑。该一般定理不是只对 qutrit，但 rank-three 因子分解是其特定 qutrit 例子的证书。

可将当前 tilted 比较写成一对合法 flagged 信道。选择固定 replacement R_ω，并令
\[
M_K=(2/3)K\oplus(1/3)R_\omega,
\quad N_K=(1/3)id_A\oplus(2/3)K^c.
\tag{A27}
\]
由于旗标概率与输入无关，对任意参考 U，
\[
I(U:M_K(A))=(2/3)I(U:B),
\quad I(U:N_K(A))=(1/3)I(U:A)+(2/3)I(U:E).
\]
所以若 M_K ⪰_cRE N_K，则 d_K(U)≤0 对全部输入和扩张成立。对任意参考输入对 ρ_UA,σ_UA，其精确 RE 差是
\[
3[D(M_K\rho\Vert M_K\sigma)-D(N_K\rho\Vert N_K\sigma)]
=2D(K\rho\Vert K\sigma)+D(\rho_U\Vert\sigma_U)
-D(\rho\Vert\sigma)-2D(K^c\rho\Vert K^c\sigma).
\tag{A28}
\]
注意 reference marginal 的 D(ρ_U||σ_U) 项，不能丢掉。无参考、固定参考 τ 的 Hessian 恰是 2g_K−g_A−2g_E，与最大点必要条件相接，但后者只在一个输入参考、无放大、支撑内成立，不能替代该文要求的全部量词。

A25/A26 进一步说明：在实际大块 K_n 的整个输入域上，不能期待这种精确全域证书或次线性误差版本。可探索的是最大支持、近最优可达方向或带显式补偿的较弱证书；这些仍未建立。

**归一化方向不能严格收缩。** 若 source M、target N 的输出支撑已压缩为 faithful，shadow 的目标恒等可观测量 I_B 方差为零。无偏和方差收缩强制 J(I_B)=I_E。因此
\[
\Delta_J(\tau)|I_B\rangle\!\rangle
=|N\tau-J^\dagger(M\tau)\rangle\!\rangle=0.
\]
不能在整个 HS 空间上要求 J† L_(Mτ)J≤c L_(Nτ)、c<1：取 I_B 的二次型即 1≤c。严格系数只能作用于正确中心化的方向，或采用 A27 这样归一化一致的 flagged 比较。不能遗漏恒等方向后仍声称外层 CP 全域严格收缩。

## A8. 有限近最优性同时约束整个反向噪声区间 [Q-free]

固定输入 τ 及其任意一个 ensemble，X 为该经典标签。令 0≤u≤v<3/4，Bob 有真实退化 K_v=D_h K_u，完整互补在逆向有真实后处理 K_u^c=T K_v^c（由连接 Stinespring 并丢弃新 bath 得到，差等距嵌入不影响信息）。因此
\[
I(X:B_v)\le I(X:B_u),\quad I(X:E_v)\ge I(X:E_u),
\]
即
\[
d_{K_u}(X)\le d_{K_v}(X).
\tag{A29}
\]
所以若 τ 在 p 为有限 ε-近最优，则
\[
\boxed{d_{K_u}(X)\le\varepsilon\quad
\text{对所有 }0\le u\le p\text{ 及所有 }\tau\text{ 的 ensemble}.}
\tag{A30}
\]
它没有断言 τ 在较低噪声处近最优。

为把这个约束接到实际核，令 |ψ>_XWA 为该 cq 扩张的一个纯化。X A 边缘经典，整个 XWA 不必对 X 对角。输入纯态 CMI 对偶给
\[
I(X:A|W)=I(X:A)=:\chi_A.
\]
最终 X W B_u E_u 纯，展开熵得
\[
I(X:E_u)+I(X:B_u|W)=\chi_A.
\]
故
\[
d_{K_u}(X)=-\chi_A
+2\{I(X:A)-I(X:B_u)\}
+2\{I(X:A|W)-I(X:B_u|W)\}.
\]
对完整 singlet 采用确定旧自旋 0 的锚定实际增量，有零历史误差：
\[
\boxed{
\mathcal L_{0\to u}(X|\varnothing)
+\mathcal L_{0\to u}(X|W)
\le\frac{\chi_A+\varepsilon}{2},
\qquad0\le u\le p.
}
\tag{A31}
\]
这是一组使用同一输入、同一 ensemble 的真实核累计预算，完整保留 W 的量子性。它可用于检验固定 witness 的噪声轨迹，而不交换 max 与积分。量子标签 U 的对应预算或局部重优化补偿仍待证明。

等价地，定义上凹包接触缺口
\[
\mathcal C_u(\tau)=\sup_{\tau=\sum r_x\sigma_x}
\left[\sum_xr_xt_{K_u}(\sigma_x)-t_{K_u}(\tau)\right].
\]
由单点 ensemble 它非负；A29 说明它随噪声不减；A30 说明近最优 τ 满足整个区间 \(\mathcal C_u(\tau)\le\varepsilon\)。此定义仅组织已有有限限制，不作为已得到有效容量界的新量。

## A9. 对本轮主桥梁的具体结论

1. 整个输入的外部量子扩张可由 3ℓ 控制；原近最优 ℓ=o(n) 已给定性信息控制。这不需要迹距离解耦。
2. 内部 reduction 将另一块输出用作局部条件时，完整参考扩大，A10 中内部两项可能广延；这才是剩余因果接口。
3. 经典到量子差额可由 A16 精确定位到两个互补外部条件下的实际重数损失，起点0时零历史误差。负的输入相关项必须保留。
4. 全域 complete/t-concavity 路线有实际有限线性障碍 A25；必须保留近最优性、最大支持或合法局部重优化补偿。
5. A31 将有限近最优的全部经典 ensemble 检验写成整个反向噪声区间上的实际核累计预算。它没有把局部边缘当成近最优，也没有交换优化与积分。
6. 尚缺一个能支付内部重数条件损失的有效补偿不等式。C 的 fixed-witness positive-excursion 接口允许只控制固定近最优 witness 的有限噪声区域，不必先证明全输入 complete order；本分支未证明该 excursion 的有效面积界。

本文没有给出 r_I(n,η) 的次线性显式上界，也没有缩小最终容量数值区间。

## A10. 一个可直接验收的条件信息证书接口 [充分条件，实际证书未构造]

本节把文献的 signed-shadow 定理转为当前 weighted 条件量的一个明确充分条件。它不是新的实际通道序断言。

对任意有限维 K:A→B，定义 A27 的合法 flagged 信道 M_K,N_K。对 c≥1，再令
\[
N_{K,c}=c^{-1}N_K\oplus(1-c^{-1})R_{\omega_0}.
\tag{A32}
\]
所有旗标的概率均与输入无关，replacement 的固定输出可以取一维。

**充分证书。** 若存在固定的复线性保持伴随映射 J 从 N_(K,c) 的可观测量空间到 M_K 的可观测量空间，满足
\[
J^\dagger M_K=N_{K,c},\quad
\tau\longmapsto L_{N_{K,c}(\tau)}-J^\dagger L_{M_K(\tau)}J\ \text{为外层CP映射},
\tag{A33}
\]
则对任意输入扩张 ρ_YCA、任意外部量子系统 C,Y，
\[
\boxed{
I(Y:A|C)+2I(Y:E|C)\le2c I(Y:B|C),
}
\tag{A34}
\]
从而
\[
\boxed{I(Y:A|C)+2I(Y:E|C)-2I(Y:B|C)
\le4(c-1)\log\dim A.}
\tag{A35}
\]

**证明。** 由文献中的 PropositionS4、TheoremS5/LemmaS7、LemmaS2，A33 给 M_K⪰_cRE N_(K,c)。将全参考 RE 比较应用于支持相容输入对
\[
\rho_{YCA},\quad \rho_Y\otimes\rho_{CA},
\]
参考取 YC，可得 I(Y:C M_K(A))≥I(Y:C N_(K,c)(A))。这些互信息的支撑条件自动成立：任意双系统态支撑于其两个边缘支撑的张量积。

输入无关的 direct-sum 旗标满足精确平均公式，且 replacement 的条件 MI 为零，故
\[
I(Y:C M_K(A))=I(Y:C)+(2/3)I(Y:B|C),
\]
\[
I(Y:C N_{K,c}(A))
=I(Y:C)+(1/(3c))I(Y:A|C)+(2/(3c))I(Y:E|C).
\]
同一个 I(Y:C) 精确抵消，得 A34。再减 2I(Y:B|C)，并用条件 DPI 与有限维 CMI 界
\[
I(Y:B|C)\le I(Y:A|C)\le2\log\dim A,
\]
得 A35。□

**为何采用 erasure 旗标而不是直接给 BKM 比较乘 c。** 只有 D_M≥c^(-1)D_N 的乘法比较时，应用上述输入对后会得到一个额外的 −(1−1/c)I(Y:C) 项。对任意外部记忆，该共同参考相关可任意大；A32 将 reference-only 部分以相同归一化保留，使其恰好抵消。这里不是给物理 LOCC 协议免费分支信息，而是用虚拟 flagged 信道的精确熵恒等式证明实际 K 输出的不等式。

**固定信道对的有限 SDP 形式。** 对 source M:A→S、target N:A→T，令 H_S=L(S)、H_T=L(T) 为 Hilbert–Schmidt 空间。外层 maps τ→L_(Mτ)、τ→L_(Nτ) 本身 CP：在标准列向量化下 vec(θX)=(I⊗θ)vec(X)，故其 Choi 矩阵是 channel Choi 与恒等的张量积（差固定排列）。记它们的 Choi 为 C_M^L,C_N^L，令 D_J=I_A⊗J，Q=(C_M^L)^(1/2)。则外层CP条件等价于
\[
C_N^L-D_J^\dagger C_M^L D_J\succeq0,
\]
又由恒等下角块的 Schur 补，等价于线性矩阵不等式
\[
\boxed{
\begin{pmatrix}
C_N^L&D_J^\dagger Q\\
Q D_J&I
\end{pmatrix}\succeq0.
}
\tag{A36}
\]
复线性保持伴随、J†M=N 都是 J 的实线性约束，因此对固定 M,N 这是一个有限 SDP 可行性证书问题。它的矩阵规模仍可指数大；这是比较证书的 SDP，绝不是非凸 t 最大化已变为 SDP。

可对候选最大支持 P 限制 K 的输入后尝试 A33/A36；若对实际全部需要的输入有 c−1 的显式小上界，则 A35 给全外部量子条件一致的误差。当前尚未构造这种实际近最优/支持证书，也未证明它支付局部重优化。A25 说明，在完整 A_n 全域上不能以 c→1 来绕过线性障碍；证书不可行也只否定这个充分路线，不等于否定 tight bound。

更定量地，在完整 A_n 全域把 A34 应用于最大点置换 orbit 的经典 ensemble，d(X)=a_n−t(ω_n)，且 I(X:B)≤I(X:A)≤log d_n。因此任何这样的全域证书都必须满足
\[
\boxed{c-1\ge\frac{a_n-t(\omega_n)}{2\log d_n}.}
\tag{A37}
\]
对 A25 的显式区间和 n，右端至少大于 \([7n/32-6\log(n+1)]/(2n)\)。这为实际证书搜索提供一个不能越过的校准，而不是把证书参数趋于1当作无条件合理的目标。

**已知 erasure 信道的精确校准（不属于实际退极化模型）。** 取 K_ε(ρ)=(1−ε)ρ⊕ε|e><e|、K_ε^c(ρ)=ερ⊕(1−ε)|e'><e'|。对任意外部 Y,C，记 u=I(Y:A|C)，输入无关旗标使
\[
I(Y:B|C)=(1-\epsilon)u,\quad I(Y:E|C)=\epsilon u,
\quad d_K(Y|C)=(4\epsilon-1)u.
\]
M_K 是总未擦除概率 2(1−ε)/3 的带细分旗标 erasure；N_(K,c) 的总未擦除概率为 (1+2ε)/(3c)。当 ε<1 时，通过对 source 未擦除分支继续擦除并重新分配输入无关旗标，可以物理退化到 target，当且仅当
\[
c\ge c_*(\epsilon):=\max\{1,(1+2\epsilon)/(2-2\epsilon)\}.
\tag{A38}
\]
充分性是这个显式 CPTP 退化，J=D† 即满足 shadow；必要性由 A34 对任意 u>0 的输入直接给出。于是 ε≤1/4 时 c=1，恢复 d≤0 与 t_K(τ)=(1−4ε)Sτ；ε>1/4 时，全域需要固定正 slack，而最优输入为纯态，限制到其一维支持则 c=1 平凡成立。这个校准同时核查了 flagged 比例、c 的位置及“全域”和“最大支持”之间的区别，不能作为退极化 K_n 的证书。
