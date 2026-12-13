# 第31轮 B：真实条件缺陷、正 pinching 核与跨位点冗余障碍

日期：2026-10-25。信息量使用 log₂；文献中的自然对数积分显式除以 ln2。对象为完整 singlet 输入和两个实际退极化块。不证明原 G_n 尾界，不提出其幂律。本报告给出一般块长、任意量子参考的有限条件缺陷字典及正核表示，并证明原实际模型中的全块长局部信息张量化障碍。

## B1. 对象、来源和实际阅读范围

A_n 为 n spins 完整 SU(2) singlet 空间，K_n=N_p^{⊗n} Ad_Vn，N_p=(1-p)id+(p/3)Σ_a Ad_σa，固定 0<p<1/4。W_i:A_i→B_iE_i 是两个实际等距。τ_A1A2 的完整纯化为 R。t_K=2I_c−S(input)，a_n=max t_K，G_n=max_τ t_KK−2a_n。局部块1的完整参考是 RA2。

本轮先检索信息组合、完整熵不等式、普适恢复与量子条件熵，然后集中读取：

- Beigi–Mehrabi, [2610.28902v1](https://arxiv.org/html/2610.28902v1)，§6.1 Lemma29，§6.2 Proposition30、Eq.(149)–(154)及单交叉证明，§6.3–6.4 组合/归纳。采用 Eq.(152) 的二元 pinching 精确积分；下文的参考敏感差、双 CP 截断和实际 singlet 应用逐项推导。未核验整篇 CV 传递。
- Gao–Rouzé, [2102.04146v3](https://arxiv.org/html/2102.04146v3)，引言 Theorems1.1–1.3 与 BKM/条件期望张量化假设。其完整旁观系统控制重要，但两条正相对熵估计不能直接相减用于 signed score。
- Junge–Renner–Sutter–Wilde–Winter, [1509.07127v3](https://arxiv.org/html/1509.07127v3)，§2 Theorem2.1、恢复映射、Remark2.4 universality/stabilization 与§3证明入口。参考态含 R 时，恢复不自动具有 Bob 局域性。
- Hirche–Reeb, [1706.09752v2](https://arxiv.org/abs/1706.09752v2)，核对摘要及证明路线，HTML全文未成功读取。不借用未核实的 sharp 条件版 MGL 或其猜想。
- Winter, [1507.07775v6](https://arxiv.org/html/1507.07775v6)，§II Lemma2 及其 Jordan 分解证明，用于 B9 的仅依赖 dim R 的连续性；Fuchs–van de Graaf, [quant-ph/9712042v2](https://arxiv.org/html/quant-ph/9712042v2)，§4–5 区分错误率／trace norm／根 fidelity 的约定。B9 使用标准 1−F≤D_tr 和二元 Helstrom 公式，不将平方 fidelity 与根 fidelity 混淆。

关键步骤经 A/E/root 交叉核查；不是外部评审，不声称优先权。

## B2. 同一实际仪器的有限局部／联合缺陷

考虑第一块的同一 CP 分解
\[
K=\sum_j w_j K^{U_j}+qF,\quad K^{U_j}=\operatorname{Ad}_{U_j}K,
\quad q=1-\sum_jw_j>0.
\tag{B2.1}
\]
CP Radon–Nikodym 在实际环境中实现分支，记录为 H。输入效应是 w_jI、qI，因此 H 与完整 RA2 独立。定义
\[
L_1=t_F(\tau_1)-t_K(\tau_1),\quad
L_{12}=t_{F\otimes K}(\tau)-t_{K\otimes K}(\tau).
\]
酉支得分与 K 相同，旗标相干信息恒等式给
\[
qL_1/2=I(RA_2:H\mid B_1),\quad
qL_{12}/2=I(R:H\mid B_1B_2).
\tag{B2.2}
\]
由真实 W2 将 A2 等距变为 B2E2，同一状态上链式展开得到
\[
I(RA_2:H\mid B_1)=I(B_2:H\mid B_1)+I(R:H\mid B_1B_2)
+I(E_2:H\mid RB_1B_2).
\]
因此
\[
\boxed{\frac q2(L_1-L_{12})
=I(B_2:H\mid B_1)+I(E_2:H\mid RB_1B_2)\ge0.}
\tag{B2.3}
\]
第二项保留完整 R 和实际 E2，不能当作 Bob 免费可恢复的信用。

A 的前向 Pauli 增量也有同一字典：只给第一块追加实际随机酉噪声，Z 是其浴标签，B1′ 是加噪输出，d1、d12 为局部／联合 t 损失，则
\[
\boxed{\frac{d_1-d_{12}}2
=I(B_2:Z\mid B'_1)+I(E_2:Z\mid RB'_1B_2).}
\tag{B2.4}
\]
令 Π1=a(root)−a(next)，固定边缘的亏损 δ 满足
\[
\delta_{\rm next}(\tau_1)-\delta_{\rm root}(\tau_1)=d_1-\Pi_1.
\]
所以只改变第一块时，混合信道 g=t_joint−a(first)−a(second) 的变化精确为
\[
\boxed{g_{\rm next}-g_{\rm root}
=2\{I(B_2:Z\mid B'_1)+I(E_2:Z\mid RB'_1B_2)\}
-[\delta_{\rm next}-\delta_{\rm root}].}
\tag{B2.5}
\]
它将同一实际误差缺陷与外部重优化亏损配对；尚缺累计差的控制。

## B3. 参考敏感熵差的同一非负标量核

令 Q 为一个 Bob qubit，C 为其余全部 Bob 输出，σ_RQC 为实际输出，β_QC=Tr_Rσ。取 Q 上非平凡自伴酉 Z，定义
\[
\Delta_Z=\tfrac12(id+\operatorname{Ad}_Z),\quad
\mathcal P_{Z,r}=\tfrac{1+r}{2}id+\tfrac{1-r}{2}\operatorname{Ad}_Z,
\quad0\le r\le1.
\]
对 ω=σ 或 β，令
\[
\omega_0=\Delta_Z\omega,\quad A_\omega=\omega-\omega_0,\quad
K_\omega(x)=\|A_\omega-x\omega_0\|_1-x
=2\operatorname{Tr}(A_\omega-x\omega_0)_+,\quad0\le x\le1.
\tag{B3.1}
\]
ZAωZ=−Aω、Zω0Z=ω0、−ω0≤Aω≤ω0；限制在 supp ω0 后没有零谱问题。Beigi–Mehrabi §6.2 Eq.(152) 给精确积分
\[
S(\omega_0)-S(\mathcal P_{Z,r}\omega)
=\frac{r^2}{\ln2}\int_0^1\frac{K_\omega(x)}{1-r^2x^2}\,dx.
\tag{B3.2}
\]
Tr_R 与 Δ_Z 交换，Hermitian trace norm 在部分迹下收缩，故
\[
\boxed{k_{R:Q|C}(x):=K_\sigma(x)-K_\beta(x)\ge0\quad\forall x.}
\tag{B3.3}
\]
令 K 生成 σ，定义 Φ_Z(r)=I_c(P_Zr K,ρ)−I_c(Δ_Z K,ρ)。将两份(B3.2)相减即得
\[
\boxed{\Phi_Z(r)=\frac{r^2}{\ln2}\int_0^1
\frac{k_{R:Q|C}(x)}{1-r^2x^2}\,dx.}
\tag{B3.4}
\]
这是 signed entropy difference 的正核表示，保留两熵之间的抵消。r=1 由单调收敛与熵连续性取极限。

令 X 为 Q 的 Z 基测量记录，则
\[
\boxed{\Phi_Z(1)=I(R:Q\mid C)-I(R:X\mid C)\ge0.}
\tag{B3.5}
\]
它是测量丢失的条件参考信息。独立二元随机酉旗标表示给 Φ_Z(1)≤1 bit。

在实际 p>0 根态上，σ 在 supp σ_R⊗B 严格正。令
J_Z=D(ZσZ||σ)−D(ZβZ||β)，则
\[
\boxed{J_Z=\frac4{\ln2}\int_0^1
\frac{k_{R:Q|C}(x)}{(1-x^2)^2}\,dx.}
\tag{B3.6}
\]
系数：P_(1−2ε)=(1−ε)id+εAd_Z，其 I_c 损失导数为 J_Z，故 J_Z=2Φ′(1)。一般奇异根只保证 r<1 光滑、r=1 熵连续，J_Z 可以无穷。

## B4. 局部／联合差也有逐点正核

对同一 τ、同一 Q⊂B1，σ_loc=σ_RA2B1，经实际 K2 成为 σ_joint=σ_RB1B2；β_joint=σ_B1B2，β_loc=σ_B1。所有 Δ、A 与这两种处理交换，所以
\[
\begin{aligned}
k_{\rm loc}(x)-k_{\rm joint}(x)
={}&[K_{\sigma_{\rm loc}}(x)-K_{\sigma_{\rm joint}}(x)]\\
&+[K_{\beta_{\rm joint}}(x)-K_{\beta_{\rm loc}}(x)]\ge0.
\end{aligned}
\tag{B4.1}
\]
两项分别是实际旁观处理与部分迹的 trace norm DPI 缺陷。将 k 换为该正差核，(B3.4)、(B3.6)全部成立。

有限 binary pinching 的得分损失 L_r=t_K−t_(P_rK) 精确为
\[
L_r=2[\Phi(1)-\Phi(r)]
=\frac{2(1-r^2)}{\ln2}\int_0^1
\frac{k(x)}{(1-x^2)(1-r^2x^2)}\,dx.
\tag{B4.2}
\]
换成正差核就得到 d1−d12。实际完整 depolarizing 增量满足
\[
\mathcal D_h=\mathcal P_{Z,e^{-2h}}
\mathcal P_{Y,e^{-2h}}\mathcal P_{X,e^{-2h}},
\tag{B4.3}
\]
因为每种 Bloch 分量都被乘以 e^(−4h)。逐 site、逐 axis 可累计(B4.2)，但每步的核必须在该步真实中间态上取值。

## B5. 实际 CP 权重给无谱地板的核支撑及有限形状界

若 K^Z≤CP mK，再用 Z 共轭得 K≤CP mK^Z。因此
\[
\omega^Z\le m\omega,\quad\omega\le m\omega^Z
\Longrightarrow -c\omega_0\le A_\omega\le c\omega_0,
\quad c=\frac{m-1}{m+1}<1.
\tag{B5.1}
\]
例如 A≤cω0 等价于 ω≤mωZ。于是全部普通核、参考差核、局部／联合差核均支撑于 [0,c]。实际 single-site Pauli 权重比较给
\[
m\le\frac{3(1-p)}p,\qquad c\le\frac{3-4p}{3-2p}<1.
\tag{B5.2}
\]
它对 n、输入谱、量子参考、实际旁观块统一；当前 p=0 的干净 site 不享有 c<1。

将(B3.4)、(B3.6)写成正测度平均，得到
\[
\boxed{\frac{r^2(1-c^2)}{1-r^2c^2}\Phi(1)
\le\Phi(r)\le r^2\Phi(1),\quad
4\Phi(1)\le J_Z\le\frac{4\Phi(1)}{1-c^2}.}
\tag{B5.3}
\]
更紧地，以 k(x)/(1−x²)² 归一化为 ν_J，
\[
\frac{L_r}{J}=\frac{1-r^2}{2}\mathbb E_{\nu_J}
\frac{1-x^2}{1-r^2x^2}.
\]
故
\[
\boxed{\frac{(1-r^2)(1-c^2)}{2(1-r^2c^2)}J
\le L_r\le\frac{1-r^2}{2}J.}
\tag{B5.4}
\]
J=0 时同时为0。整套形状界对局部／联合正差核成立，可与 A 的有限 Π 价格对接。

保留全部矩 M_k=∫x^(2k)k(x)dx，则
\[
\Phi(r)=\frac1{\ln2}\sum_{k\ge0}r^{2k+2}M_k,
\quad M_{k+1}\le c^2M_k.
\tag{B5.5}
\]
全部 Hankel 二次型 Σ_ij z_i bar(z_j)M_(i+j)=∫|Σ_i z_i x^(2i)|²k(x)dx≥0；c²M_(i+j)−M_(i+j+1)同理。余项有显式几何界
\[
0\le\Phi(r)-\frac1{\ln2}\sum_{k<M}r^{2k+2}M_k
\le\frac{r^2M_0}{\ln2}\frac{(r^2c^2)^M}{1-r^2c^2}.
\tag{B5.6}
\]
**这是单个响应核的表示尾部，不是 G_n 的块长尾部。** 不同 site、profile、优化器的测度仍可重新分布。

## B6. 保持任意量子条件系统的单-site 比较

令 F_Q=I(R:Q|C)。在 Q 上追加 depolarizing 时间 h，λ=e^(−4h)，输出为 λσ+(1−λ)π_Q⊗σ_RC。固定 RC 边缘时 I(R:QC) 对这个信道混合凸，替换支的 I(R:QC)=I(R:C)，所以
\[
I(R:Q_h|C)\le\lambda I(R:Q|C).
\tag{B6.1}
\]
在 h=0 微分，dI_c/dh=−Σ_a J_Qa，得到 Σ_aJ_Qa≥4I(R:Q|C)。由(B5.3)，
\[
\boxed{I(R:Q|C)\le\frac1{1-c^2}\sum_a\Phi_{Q,a}(1).}
\tag{B6.2}
\]
所有量子 C、R 的维数任意。局部／联合差也满足对应式，因为
\[
F_{Q,\rm loc}-F_{Q,\rm joint}
=I(B_2:Q|C_1)+I(E_2:Q|RC_1B_2)\ge0,
\tag{B6.3}
\]
右侧两项各自对 Q 上混合具有(B6.1)的凸收缩，故 Σ_aΔJ_Qa≥4(F_loc−F_joint)，再使用同一正差核。

这个单-site 结论不能自动张量化为整体 I(R:B) 的界，见 B9。

## B7. 完整 singlet 的实际 SU(2) 结构与 assigned entropy

初始任意纯化满足 (id_R⊗U^⊗n)ψ=ψ。每个 N_p 都 SU(2)-协变，故即使各 site 的 p_j 不同（包括某些 p_j=0），仍有
\[
(I_R\otimes U^{\otimes n})\sigma(I_R\otimes U^{\otimes n})^\dagger=\sigma.
\tag{B7.1}
\]
单 physical Q 与 R 的约化态因此是 σ_R⊗π_Q。测量 Q 的不同旋转基得到的条件 C、RC 态，只差其余 Bob spins 上同一旋转的共轭。因此每个固定 isotropic profile 上：

- physical Q 的 bias 为0，单独不含逻辑参考信息；
- K_σ、K_β、k_ref、Φ、J 对三个 Pauli 轴相同；
- 新文 Lemma29 的测量基优化不存在 σ 与 β 各选不同基的困难。

令 X 为任意共同基上的记录，定义 a_B=S(QC)−S(C|X)、a_RB=S(RQC)−S(RC|X)。由 Q 结果均匀，
\[
\boxed{a_B-a_{RB}=I(R:Q|C)-I(R:X|C)=\Phi_Z(1).}
\tag{B7.2}
\]
这是 assigned entropy 与本题正参考核之间的精确字典。

范围：单轴 partial pinching 的中间态通常不再全 SU(2) 不变，不能将轴等价性用于三步分解的每个中间态。完整 isotropic 增量前后，以及任意 site-dependent isotropic profile，仍保持(B7.1)。RQ 独立不意味着 k_ref=0，逻辑信息可以完全位于条件相关中。

## B8. scalar 单交叉不能直接移植到参考差

正差核不必是一个普通 pinching 核。以下解析 method-range 例子还保留全 SU(2) 不变与 RQ 独立。

取两个 Bob qubits Q,C 上的 Werner 态
\[
\omega_v=v|s\rangle\langle s|+(1-v)I_4/4,
\quad0<v_1<v_2<1.
\]
R 为等概率 classical flag，选择 ω_v1 或 ω_v2；β=ω_vbar，vbar=(v1+v2)/2。它们在 U⊗U 下不变，RQ=ρ_R⊗π_Q。Z_Q pinching 的 offdiagonal 只在 |01>,|10> 块，直接对角化 A−xω0 得
\[
K_v(x)=\left[v-\frac{1+v}{2}x\right]_+
=b(v)[c(v)-x]_+,
\quad b(v)=\frac{1+v}{2},\quad c(v)=\frac{2v}{1+v}.
\tag{B8.1}
\]
于是 k_ref=.5K_v1+.5K_v2−K_vbar。记 c1<cbar<c2，精确为
\[
k_{\rm ref}(x)=
\begin{cases}
0,&0\le x\le c_1,\\
\tfrac12b(v_1)(x-c_1),&c_1\le x\le c_{\bar v},\\
\tfrac12b(v_2)(c_2-x),&c_{\bar v}\le x\le c_2,\\
0,&x\ge c_2.
\end{cases}
\tag{B8.2}
\]
这是先升后降的正 hat。普通 K_ω(x)=2Tr(A−xω0)_+ 则非增且凸；特别地 k_ref(0)=0 却不恒0，不可能是任何单个普通 pinching 核。新文用于单 K 的 scalar comparison/single-crossing 证明不能直接移植到 k_ref。

本例不声称 σ 是原完整 K_n 在指定 p 上的像，也不声称它是净收益竞争者；它排除“只靠全 SU(2)、零 bias、RQ 独立即可恢复普通 scalar 核结构”的方法。正测度表示 B3–B5 仍完整成立。

## B9. 原实际模型的全块长冗余障碍

命题：对每个固定 0<p<1/4，存在 n=4L 个实际完整 singlet 输入，使输出满足
\[
I(R:B)\longrightarrow1,\qquad
\sum_{j=1}^{4L}I(R:B_j\mid B_{\ne j})\longrightarrow0.
\tag{B9.1}
\]
任何固定常数都不能使整体 I(R:B) 被这组单-site 条件量的和普遍控制。该族不产生正净收益。

证明。取四 spin singlet 空间内任意两个正交 ψ0,ψ1，构造
\[
|\Psi_L\rangle_{RA_{4L}}
=\frac{|0\rangle_R|\psi_0\rangle^{\otimes L}
+|1\rangle_R|\psi_1\rangle^{\otimes L}}{\sqrt2}.
\tag{B9.2}
\]
其输入确在完整 A_4L，输入熵为1。定义 β_i=K4(ψ_i)、η_i=K4^c(ψ_i)。λ=1−4p/3>0 使 K4 单射，故 β0≠β1。互补通道也单射：实际 Pauli 浴矩阵的 (P,I) entry 为 √(w_Pw_I)Tr(Pρ)，所有权重正，因而这些 entries 决定全部 Pauli 期望。故 η0≠η1。

取根 fidelity r=F(β0,β1)<1、f=F(η0,η1)<1。令 X=K4(|ψ0><ψ1|)，trace norm 酉变分与 Uhlmann 给
\[
\|X\|_1=\max_U|\langle W\psi_1|(U_B\otimes I_E)W\psi_0\rangle|=f.
\]
输出 σ_RB 与去掉 R 交叉项的 cq 态
\[
\chi_{RB}=\tfrac12\sum_i|i\rangle\langle i|\otimes\beta_i^{\otimes L}
\]
的半 trace distance 为 ε_L=f^L/2。二元 Helstrom 判别及 fidelity 界使 m 个完整块的平均错误率至多 r^m/2。因此 H(R|B)_χ≤h2(r^L/2)。删去任意一个 physical site，仍保留 L−1 个完整四-spin 块，故
\[
I(R:B_j|B_{\ne j})_\chi
\le H(R|B_{\ne j})_\chi\le h_2(r^{L-1}/2).
\tag{B9.3}
\]
令 w(ε)=2ε+(1+ε)h2(ε/(1+ε))。dim R=2 的条件熵连续性给 MI 差≤w(ε_L)、每个 CMI 差≤2w(ε_L)，因此
\[
1-h_2(r^L/2)-w(\varepsilon_L)\le I(R:B)_\sigma\le1+w(\varepsilon_L),
\]
\[
0\le\sum_jI(R:B_j|B_{\ne j})_\sigma
\le4L\{h_2(r^{L-1}/2)+2w(\varepsilon_L)\}\to0.
\tag{B9.4}
\]
连续性仅用 R 的维数，不用指数大的 Bob 维数。最后 I_c=I(R:B)−S(input)→0，所以 ell→1、t→−1。a_n≥0，故这不是正 g_n 竞争者。它仅证明一般局部到整体张量化不成立，不反驳原 tight 猜想。

## B10. 与共同优化器兼容性对接，剩余缺口

A 证明同一实际 profile 的噪声全局最优响应是 min_Opt Σ_jJ_j，而逐 site 比较只能给 Σ_j min_Opt J_j。两者之差非负；等号需要同一个全局优化器同时达到每个 site 的最小响应。置换对称性只令各个单独的最小值相同，不能允许免费 twirl 输入，因为 t 非凹。

本报告的正核方法对每个给定输入和每步实际 profile 给完整稳定控制，却不提供上述不同极值之间的共同最优性。B8排除了 scalar 单交叉的直接移植，B9排除了普适单-site 信息张量化。因此下一桥梁必须利用正净收益竞争条件，将核跨位点重分布与(B2.5)的外部亏损漂移、或 C 的显式开秩局部信用联系起来。

若普适恢复使用含 R 的参考态，它一般作用完整参考—Bob代数，不是原合法局部操作。必须额外证明作用域和同一批误差方向的兼容性，才能用作局部信用。

没有低阶数值扫描、优化包络或外推；所有定量式均为解析公式。B3–B5 经 E/root 独立核查，B9 经 E 核查。原 G_n 的有效尾界及 tight m/n 仍未闭合。
