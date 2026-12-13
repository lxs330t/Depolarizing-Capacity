# A：真实环境如何获得信息——可逆滤波、重数阈值与有损简化

本文件的命题均为有限维精确结论。除特别标明外，不要求输入 iid、平坦或最优。全文 log=log_2；ln 是自然对数。没有最终 tight-rate 或新容量区间的结论。A 独立提出空间重数预测后，B 独立提出完整权重的可逆合同表示，C 独立核查最小输入及 Catalan 系数；下面统一给出可复查推导。没有优先权主张。

## A0．符号与物理资源

物理单点噪声为
\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad 0<p<\frac14.
\tag{A0.1}
\]
即 p 是总非恒等 Pauli 概率。置
\[
r=\frac{4p}{3},\quad h_4(p)=h_2(p)+p\log3,
\quad\mathcal N_p=(1-r)\operatorname{id}+r\mathcal T,
\quad\mathcal T(X)=\operatorname{Tr}(X)I_2/2.
\tag{A0.2}
\]
偶数 n 的完整 singlet 逻辑空间为 A_n=M_{n,0}，d_n=Cat_(n/2)，嵌入 V_n:A_n→Q_1…Q_n。R 是任意完整参考。对任意态 ρ_RQ^n 支撑于 R⊗V_nA_n，实际环境子集 E_S 是真实乘积 Stinespring 后对其余物理输出及环境取迹所得，满足
\[
\rho_{RE_S}=(\operatorname{id}_R\otimes(\mathcal N_p^c)^{\otimes |S|})(\rho_{RQ_S}).
\tag{A0.3}
\]
这是因为所有作用于 S^c 的通道均迹保持。下面对环境进行滤波/丢弃只用于数据处理见证；不会把处理后的环境冒充原通道的完整互补。

## A1．经典 Pauli 标签不携带参考信息

更一般地，令 d=2^k，{P} 为 d² 个正交 Pauli 酉，Tr(P†Q)=dδ_PQ；w_P≥0，Σw_P=1。规范物理 Stinespring 为
\[
W_w=\sum_P\sqrt{w_P}\,P\otimes|P\rangle_E,
\qquad\Phi_w^c(X)=\sum_{P,Q}\sqrt{w_Pw_Q}\operatorname{Tr}(PXQ^\dagger)|P\rangle\langle Q|.
\tag{A1.1}
\]
对任意 ρ_RQ（无需纯态），环境对角块是
\[
\langle P|\rho_{RE}|P\rangle
=w_P\operatorname{Tr}_Q[(I_R\otimes P)\rho_{RQ}(I_R\otimes P^\dagger)]
=w_P\rho_R.
\tag{A1.2}
\]
所以规范标签基去相干 Δ_E 给
\[
(\operatorname{id}_R\otimes\Delta_E)\rho_{RE}=\rho_R\otimes\operatorname{diag}w,
\qquad I(R:\Delta E)=0.
\tag{A1.3}
\]
若定义同一单侧去相干的相对熵相干量 C_Δ(X)=S(Δ_EX)−S(X)，直接展开得
\[
C_\Delta(\rho_{RE})-C_\Delta(\rho_E)
=S(R)+S(E)-S(RE)=I(R:E).
\tag{A1.4}
\]
A1.4 是恒等式，不是新的泄漏界。它的作用是定位：在这个物理表示中，参考信息依赖错误分支之间的非对角关联；学习经典错误标签和学习逻辑信息是不同任务。环境等距变换后必须同步变换 Δ_E；不能在最小环境随意重新选择一个基，把 A1.3 当作基无关事实。真实实施去相干引入新的测量环境，完整互补须保留它。

## A2．全正 Pauli 权重只改变局部滤波，不能改变可分性/PPT 类型

设所有 w_P>0，记 u_P=d^-2、
\[
D_w=\sum_P d\sqrt{w_P}|P\rangle\langle P|.
\tag{A2.1}
\]
逐块比较 A1.1 得
\[
\rho_{RE}^{w}=(I_R\otimes D_w)\rho_{RE}^{u}(I_R\otimes D_w).
\tag{A2.2}
\]
这只是可逆正对角合同，不是迹保持物理等价。为识别 u 情形，引入两个 d 维系统 C,D 和环境酉
\[
U|P\rangle_E=d^{-1/2}|P^*\rangle\!\rangle_{CD}.
\tag{A2.3}
\]
列向量的内积为 d^-1Tr(P^TQ*)=δ_PQ，故 U 是酉。矩阵完备关系
\[
\sum_P P_{ba}P^*_{cd}=d\,\delta_{bc}\delta_{ad}
\tag{A2.4}
\]
给任意 |ψ⟩=Σ_aψ_a|a⟩，
\[
(I_B\otimes U)W_u|\psi\rangle
=\frac1{d\sqrt d}\sum_{P,a,b,c,e}P_{ba}P^*_{ce}\psi_a|b,c,e\rangle
=|\Phi_d\rangle_{BC}\otimes|\psi\rangle_D.
\tag{A2.5}
\]
因此完整参考也保留：
\[
(I_R\otimes U)\rho_{RE}^{u}(I_R\otimes U^\dagger)
=I_C/d\otimes\rho_{RD},
\tag{A2.6}
\]
其中 D 与原物理输入 Q 同构。对 R 作部分转置，
\[
(\rho_{RE}^{w})^{T_R}
=(I_R\otimes D_w)(\rho_{RE}^{u})^{T_R}(I_R\otimes D_w).
\tag{A2.7}
\]
可逆合同保留正定惯性，故
\[
\boxed{\rho_{RE}^{w}\text{ 为 PPT}\iff\rho_{RQ}\text{ 为 PPT}.}
\tag{A2.8}
\]
同理，可分态锥在任意局部 A↦D_wAD_w 及其逆下保持，张量 I_C/d 和迹掉 C 都保持可分，所以
\[
\boxed{\rho_{RE}^{w}\text{ 可分}\iff\rho_{RQ}\text{ 可分}.}
\tag{A2.9}
\]
由 A0.3，此结论直接适用于实际 Kn 的任意环境碎片 E_S。它解释了一个此前容易混淆之处：只研究全误差支撑代数、可分性或 PPT 类型，看不到 p>0 的定量噪声强度。p→0 时 D_w 的逆发散，端点 w 非全正，故不能把 A2.8 延拓成 p=0 的连续强度结论。弱噪声下很小的纠缠和完全无纠缠可以在类型上截然不同。

## A3．从真实环境完美提取物理输入的最佳成功概率

令 w_min=min_Pw_P，s=d²w_min。规范环境上的单 Kraus 成功滤波为
\[
F=\sum_P\sqrt{w_{\min}/w_P}|P\rangle\langle P|,
\qquad0\le F^\dagger F\le I_E.
\tag{A3.1}
\]
于是
\[
(I_R\otimes F)\rho_{RE}^{w}(I_R\otimes F)
=s\,\rho_{RE}^{u}.
\tag{A3.2}
\]
成功概率 s 与输入、参考、混合性无关。成功后应用 U 并迹掉 C，得到精确的 sρ_RQ，而非只有单系统边缘保真。补上失败操作并给失败固定输出，得到合法迹保持环境处理，其输出是成功概率 s 的量子擦除通道。

现在证明 s 最优，范围是：对所有输入精确恢复原 d 维物理系统，成功概率输入无关、没有预共享辅助资源。设某环境 CPTNI 操作 \(\mathcal R\) 满足
\[
\mathcal R\circ\Phi_w^c=s'\operatorname{id}_d.
\tag{A3.3}
\]
将它保留 Bob 系统一同实施，对归一化最大纠缠 Φ_RQ 输入所得成功 Choi 状态在 R 与恢复输出 Q' 的边缘是 s'Φ_RQ'，秩为一。任何以纯态为边缘的正算子都因子化，故联合成功状态必为
\[
s'\Phi_{RQ'}\otimes\sigma_B
\tag{A3.4}
\]
其中 σ_B 为某态。忘掉 Q' 后，Bob 的成功子通道必为替换通道 s' Tr(X)σ_B。因此
\[
J(\Phi_w)-s'(I_R/d\otimes\sigma_B)\ge0.
\tag{A3.5}
\]
用归一化 Bell 基 |Φ_P⟩=(I_R⊗P)|Φ_d⟩，有
\[
J(\Phi_w)=\sum_Pw_P\Phi_P,
\qquad\langle\Phi_P|I_R/d\otimes\sigma_B|\Phi_P\rangle=d^{-2}.
\tag{A3.6}
\]
在 A3.5 上取每个 Bell 向量期望得 w_P−s'/d²≥0，遂
\[
\boxed{s_{\max}=d^2\min_Pw_P.}
\tag{A3.7}
\]
对实际 k 个 iid depolarizing site，w_min=(p/3)^k，故
\[
\boxed{s_{\max}(k)=(4p/3)^k=r^k.}
\tag{A3.8}
\]
这里最优是恢复任意完整物理 k-qubit 输入；它不排除利用 singlet 限制、特定码、平均误差或只恢复某个逻辑子系统得到更大的成功率。不要把 A3.8 当作 singlet 容量 converse。

对单 qubit 的另一完全相同的资源解释是
\[
W|\psi\rangle
=\sqrt{1-r}|\psi\rangle_B|0\rangle_E
+\sqrt r|\Phi_2\rangle_{BC}|\psi\rangle_D|1\rangle_Z.
\tag{A3.9}
\]
环境可用 C,D,Z 的直和空间表示（有效维数五）。迹掉环境给原 N_p；测 Z 后成功支保留 D。此类 controlled-SWAP/erasure/epolarizing 比较已见 Leung–Watrous 1510.01366 Section4，不能宣称这里首次发现。A3.1–A3.7 给的是本项目使用的显式滤波和最佳成功率证明。

## A4．实际 singlet 的环境碎片：一个、两个与三个的精确边界

因为完整逻辑嵌入是 SU(2) singlet，任意参考态满足
\[
(I_R\otimes U_g^{\otimes n})\rho_{RQ^n}(I_R\otimes U_g^{\dagger\otimes n})=\rho_{RQ^n}.
\tag{A4.1}
\]
对子集 S，Schur 分解为
\[
Q_S\cong\bigoplus_j H_j\otimes M_{k,j},\qquad\dim H_j=2j+1,
\]
\[
\rho_{RQ_S}=\bigoplus_j\frac{I_{H_j}}{2j+1}\otimes X^j_{RM_{k,j}},
\quad X^j\ge0,\quad\sum_j\operatorname{Tr}X^j=1.
\tag{A4.2}
\]
推导：在 R 的任意矩阵元上取子块，这些 Q_S 算子与 U_g^⊗k 对易；Schur 引理消掉不同 j 的交叉块，并使每个不可约载体块是恒等，全部非平凡算子保留在 R 和重数空间。

k=1 只有 j=1/2 且 multiplicity1，故
\[
\rho_{RQ_i}=\rho_R\otimes I_2/2,\qquad I(R:E_i)=0.
\tag{A4.3}
\]
k=2 的 j=0,1 各重数一，因此
\[
\rho_{RQ_iQ_j}=X_R^0\otimes\Pi_0+X_R^1\otimes\Pi_1/3,
\tag{A4.4}
\]
是 R:Q_iQ_j 可分态，尽管 X_R^0 与 X_R^1 无需对易。故任何局部互补处理之后 R:E_iE_j 仍可分。它可以具有非零经典分支相关，所以“两个环境可分”不等于“两个环境零泄漏”。

k=3 时
\[
Q_S\cong H_{3/2}\oplus(H_{1/2}\otimes\mathbb C^2).
\tag{A4.5}
\]
重数二允许 R 与该虚拟 qubit 纠缠。最小实际例子为 n=4、τ=Ω_4=I_(A4)/2，取其完整逻辑参考 R。把前三个与最后一个 spin 耦合为 singlet，只有 j=1/2，得到局部酉同构
\[
\rho_{RQ_{123}}\cong\Phi_{R,M_{3,1/2}}\otimes I_{H_{1/2}}/2.
\tag{A4.6}
\]
令 negativity \(\mathfrak N(\omega)=(\|\omega^{T_R}\|_1-1)/2\)。Bell 态部分转置负特征值为 −1/2，故 A4.6 的负性是 1/2。A2 已证明实际 E_123 对任意 p>0 都 NPT；A3 和单侧滤波平均负性单调性给显式
\[
\boxed{\mathfrak N(\rho_{RE_{123}})\ge r^3/2>0.}
\tag{A4.7}
\]
为完整给出单调性理由，写 \(\omega^{T_R}=A_+-A_-\)，A_±≥0、TrA_−=N(ω)。任意完整单侧 CP 仪器 {T_z} 的输出负部迹之和不超过 Σ_zTrT_z(A_−)=TrA_−，于是 N(ω)≥Σ_z p_zN(ω_z)。成功支 A3.2 再经局部 U、迹 C 输出 A4.6，故至少支付 r³/2。

对任意偶 n≥4，以 Ω_4 tensor 固定 singlet pairs 嵌入 A_n，即得同一个三碎片 NPT 例子。更强地，完整 Ω_n 本身也满足统一证书。singlet 分割的逻辑空间为
\[
A_n\cong\bigoplus_j M_{3,j}\otimes M_{n-3,j},
\tag{A4.8}
\]
其中每一 j 的物理载体左右耦合成唯一 singlet。Ω_n 的参考包括每个 j、左重数、右重数。迹掉右物理系统后，j 块概率为
\[
q_j=\frac{m_{3,j}m_{n-3,j}}{d_n},\qquad m_{k,j}=\dim M_{k,j}.
\tag{A4.9}
\]
在左重数与其参考间留下 m_(3,j) 维最大纠缠态；载体及右参考边缘只张量无纠缠态。故
\[
\mathfrak N(\rho_{RQ_{123}})
=\sum_jq_j\frac{m_{3,j}-1}{2}
=\frac{m_{n-3,1/2}}{d_n}.
\tag{A4.10}
\]
用
\[
m_{k,j}=\binom{k}{k/2-j}-\binom{k}{k/2-j-1},
\quad d_n=\frac1{n/2+1}\binom n{n/2}
\tag{A4.11}
\]
计算，置 n=2m，
\[
\frac{m_{n-3,1/2}}{d_n}
=\frac{(2/m)\binom{2m-3}{m-2}}{(1/(m+1))\binom{2m}{m}}
=\frac{m+1}{2(2m-1)}=\frac{n+2}{4(n-1)}.
\tag{A4.12}
\]
最终
\[
\boxed{\mathfrak N(\rho_{RE_{123}}^{\Omega_n})
\ge r^3\frac{n+2}{4(n-1)}\longrightarrow\frac{r^3}{4}.}
\tag{A4.13}
\]
这同时预测并核验了：每个环境碎片零参考信息、任意两个只能出现可分参考相关、三个起可保留真正的量子重数信息。总自旋 j 的经典历史不能普适代替后者；但任意量子辅助下的统一不等式仍可能成立。NPT 不等于互补通道正容量，不等于 extensive 优化 gap，不等于 original nearmax 上的障碍。

## A5．定性类型为何不够：一个精确物理简化会丢掉线性信息

将单点 A3.1 的成功、失败都保留为旗标，成功恢复原 qubit，失败丢弃其余系统并输出固定 |erasure⟩，得到环境处理
\[
\mathcal E_r(X)=rX\oplus(1-r)\operatorname{Tr}(X)|\perp\rangle\langle\perp|.
\tag{A5.1}
\]
对 n 点独立施加，输出记 G。对任意完整参考态，独立旗标与 R 无关，并有
\[
I(R:G)=\sum_{S\subseteq[n]}r^{|S|}(1-r)^{n-|S|}I(R:Q_S)
\le I(R:E^n).
\tag{A5.2}
\]
这是原输入的真实随机子集，而非假设 iid 输入。

对任意物理输入 ρ_Q^n，c=n−S(ρ)。DPI 给
\[
D(\rho_{Q_S}\Vert I/2^{|S|})\le D(\rho\Vert I/2^n)=c,
\]
所以 S(Q_S)≥|S|−c；同时 S(Q_S^c)≤n−|S|。若 R 完整纯化，则
\[
I(R:Q_S)=S(\rho)+S(Q_S)-S(Q_S^c)
\in[2|S|-2c,\,2|S|].
\tag{A5.3}
\]
下端可以为负，不会被当作负互信息；线性平均仍合法。因此
\[
2rn-2c\le I(R:G)\le2rn.
\tag{A5.4}
\]
为不依赖未检查的 Round14 证明，重述完整环境界。对 υ=I/2^n，物理 Pauli 正交性给 Φυ=υ、Φ^cυ=diag w；任意 ρ 的环境对角仍 w。于是
\[
D_B=n-S(B)\in[0,c],\qquad D_E=H(w)-S(E)\in[0,c],
\]
\[
I(R:E)=H(w)-c-D_E+D_B\in[H(w)-2c,H(w)].
\tag{A5.5}
\]
对 iid H(w)=nh_4(p)，相减 A5.4–A5.5 得
\[
\boxed{\left|I(R:E^n)-I(R:G)-n\bigl[h_4(p)-2r\bigr]\right|\le2c.}
\tag{A5.6}
\]
取实际 Ω_n，c=c_n=n−log d_n≤log[(n+1)(n/2+1)]=O(log n)，所以
\[
\boxed{\frac{I(R:E^n)-I(R:G)}n
\longrightarrow h_4(p)-\frac{8p}{3}>0\qquad(0<p<1/4).}
\tag{A5.7}
\]
严格正性无需数值：f(p)=h_4(p)−8p/3 在 [0,3/4] 严格凹，f(0)=f(3/4)=0，故内区 f(p)>0。任何紧区间 I⊂(0,1/4) 上 inf_If>0，误差 A5.6 显式统一。

因此，一个完全合法、成功率已最优的“完美子集提取”处理，仍在高熵 singlet family 上丢失线性参考互信息。全支撑代数/PPT 与精确可恢复子集不能独自替代真实加权量。Ω_n 本身已知不是渐近原最优，这个结果仅排除该处理在全输入域的 o(n) 信息损失，并不排除专门覆盖近最优输入的控制。

## A6．连接两克隆分解的一个可量化边界（依赖明确的文献恢复定理）

以下 A6.1 是 B/root 的同一真实环境酉拆分，须由主控最终独立核验后接入：
\[
E\cong F_1F_2,\quad\operatorname{Tr}_{F_2}\mathcal N_p^c=\mathcal N_{f(p)},
\quad f(p)=\frac34-\frac p2-\frac12\sqrt{3p(1-p)}.
\tag{A6.1}
\]
若 p≤p_EB=(2−sqrt3)/4，则 f(p)≥1/2，qubit depolarizing N_f 是 entanglement breaking。一个自包含的 EB 充分性证明：其 Bloch 系数 λ=1−4f/3 在 [0,1/3]。λ=1/3 的通道通过均匀选择 x,y,z 轴、测量该 Pauli 并准备同一个本征态实现；与 T 凸混合覆盖 λ∈[0,1/3]。代入 f 即得上述 p 区间。

对 Ω_4 输入，R 维数二。全实际环境态 ω_RE 满足 N(ω)≥r³/2，因为三碎片部分迹的负性不大于全体负性。记
\[
\kappa=I(R:F_2^{\otimes4}\mid F_1^{\otimes4})_\omega.
\tag{A6.2}
\]
Fawzi–Renner 恢复定理给某 CPTP map T:F1^4→F1^4F2^4，使根保真度 F(ω,Tω_RF1)≥2^-κ/2。由于 ω_RF1 可分且恢复只作用环境，σ=Tω_RF1 仍可分。对 R 维数二，部分转置的诱导迹范数不超过二，故
\[
2\mathfrak N(\omega)
=\|\omega^{T_R}\|_1-\|\sigma^{T_R}\|_1
\le\|(\omega-\sigma)^{T_R}\|_1\le2\|\omega-\sigma\|_1.
\tag{A6.3}
\]
因此 T(ω,σ)=||ω−σ||_1/2≥r³/4。Fuchs–van de Graaf 上界 T≤sqrt(1−F²) 给
\[
2^{-\kappa}\le F(\omega,\sigma)^2\le1-r^6/16,
\]
\[
\boxed{\kappa\ge-\log(1-r^6/16)>0.}
\tag{A6.4}
\]
对 τ=Ω_4^⊗M⊂A_(4M)（全参考 R=R_1…R_M）通道与态为积，CMI 精确相加，遂
\[
\kappa_{4M}\ge M[-\log(1-r^6/16)].
\tag{A6.5}
\]
这是合法高秩 family 上指定 discard 缺陷的广延下界。它不是近最优序列，也不是原目标所需的有符号抵消；丢弃缺陷不必小，可能必须由其他项共同支付。A6 的用途是防止把两克隆分解中某个量子辅助系统默默当作次线性损失。

A6.3 所用迹范数常数也可独立验证。对秩一算子 |u⟩⟨v|，分别作 Schmidt 分解，部分转置后用三角不等式得
\[
\|(|u\rangle\langle v|)^{T_R}\|_1
\le\Big(\sum_i\sqrt{\lambda_i(u)}\Big)\Big(\sum_j\sqrt{\lambda_j(v)}\Big)
\le d_R\|u\|\|v\|.
\]
再对任意 X 的奇异值分解逐项相加，即得 ||X^T_R||_1≤d_R||X||_1。这里始终取 Ω4 最小完整逻辑参考 d_R=2，不取巨大但冗余的物理参考维数。

## A8．不只“需要量子记忆”：实际 family 的固定误差记忆下界

本节比 NPT 型别给出更强的有效结论，但清楚限定任务：**从保留的经典—量子记忆重建过去完整 R:E 联合态**。它不声称容量 converse 必须采用该模拟，也不要求信息不等式压缩辅助维数。

取任意 M≥1，合法输入 τ=Ω4^⊗M⊂A_(4M)，完整参考为 M 个逻辑 qubit。每块保留三个真实环境碎片，将第四个环境及全部 Bob 系统取迹。记结果 ρ_M。各块乘积，按 A3–A4，每块环境可独立施行本地仪器：以
\[
s=r^3=(4p/3)^3
\tag{A8.1}
\]
的输入无关概率提取一对与其 R qubit 精确最大纠缠的 qubit；失败可全部丢弃。把环境旗标告知参考端，以便参考端也丢弃失败的对应 R qubit。成功对数因此 K~Bin(M,s)。这里环境→参考的经典通信只是构造 trace-distance 见证的数学处理，不是向原单向通信协议偷偷添加反向资源。

设一候选近似态 σ_M 可通过某个任意大的经典寄存器 C 和至多 D=2^q 维量子记忆 Z 重建。即对某 cq 态 χ 与环境解码通道 D_dec，有
\[
\chi_{RCZ}=\sum_c p_c|c\rangle\langle c|_C\otimes\chi^c_{RZ},
\quad\dim Z\le D,
\quad\sigma_M=(\operatorname{id}_R\otimes\mathcal D_{\rm dec})(\chi_{RCZ}).
\tag{A8.2}
\]
每个 χ^c 的任意纯态分解中 Schmidt rank≤D，因为 Z 维数至多 D。把 c 的混合与这些纯态分解合并，证明 χ 的 Schmidt number≤D。任何局部 Kraus 算子不能增加纯态 Schmidt rank，故解码和任何 LOCC 仪器的每个非零分支仍有 Schmidt number≤D。任意经典寄存器规模不改变这个结论。

对 Schmidt number≤D 的归一化态 ξ 位于 d×d 空间，最大纠缠重叠满足
\[
\langle\Phi_d|\xi|\Phi_d\rangle\le\min\{1,D/d\}.
\tag{A8.3}
\]
纯态证明：将 |ψ⟩ 系数写为矩阵 A，rank A≤D、||A||_2=1，则 |⟨Φ_d|ψ⟩|²=d^-1|TrA|²≤d^-1||A||_1²≤D/d；混合态由线性性。Schmidt-number 的定义和 LOCC 单调性是 Terhal–Horodecki quant-ph/9911117 的标准结构，本节完整给出需要的证明，不使用“Schmidt number 张量积严格乘法”这种一般不正确的假设。

固定 α∈(0,1)，令 k0=floor((1−α)sM)。对任意输入态施行上述同一个 LOCC 仪器；若产生 K<k0 个成功旗标则拒绝，否则在余下的 K 对系统上测量最大纠缠投影 Φ_(2^K)。这定义了原 R:E 空间的一个合法二元量子检验 T（最终投影无需 LOCC 实现；trace-distance 对任意检验都适用）。对真实 ρ_M，成功支始终是精确 Bell 对，因此
\[
\operatorname{Tr}(T\rho_M)=\Pr\{K\ge k0\}
\ge1-\exp(-\alpha^2sM/2).
\tag{A8.4}
\]
对 σ_M，成功旗标分布未必二项式；完全不作这种假设。每个 K≥k0 分支的剩余态仍有 Schmidt number≤D，A8.3 给条件接受概率≤D/2^K≤D/2^k0。把所有分支概率相加至多一，故
\[
\operatorname{Tr}(T\sigma_M)\le2^{q-k0}.
\tag{A8.5}
\]
二元检验的变分迹距离公式遂给
\[
\boxed{\frac12\|\rho_M-\sigma_M\|_1
\ge1-e^{-\alpha^2sM/2}-2^{q-\lfloor(1-\alpha)sM\rfloor}.}
\tag{A8.6}
\]
若右端为负则仅是无效的松下界。特别 α=1/2 得显式有限 M 式
\[
\frac12\|\rho_M-\sigma_M\|_1
\ge1-e^{-sM/8}-2^{q-\lfloor sM/2\rfloor}.
\tag{A8.7}
\]
因此任意 q=o(M) 的这样的模拟，迹距离趋于其最大值一，而不仅是无法做到精确模拟。若某固定 ε<1 满足半迹距离≤ε，则
\[
q\ge\lfloor(1-\alpha)sM\rfloor+
\log\bigl(1-\varepsilon-e^{-\alpha^2sM/2}\bigr)
\tag{A8.8}
\]
在括号为正的 M 上成立。令 M→∞ 后再 α↓0，
\[
\boxed{\liminf_{M\to\infty}\frac{q}{M}\ge s,
\qquad\liminf\frac{q}{4M}\ge\frac14(4p/3)^3.}
\tag{A8.9}
\]
Chernoff 常数也可从头验证：令 μ=sM，取 t=−ln(1−α)>0，Markov 和 1−s+se^-t≤exp[s(e^-t−1)] 给
\[
\Pr(K\le(1-\alpha)\mu)
\le\exp\{-\mu[\alpha+(1-\alpha)\ln(1-\alpha)]\}
\le e^{-\alpha^2\mu/2}.
\]
最后一步因为 g(α)=α+(1−α)ln(1−α)−α²/2 满足 g(0)=0、g'(α)=−ln(1−α)−α≥0。

全正权重极弱时 A8.9 的系数小但严格正；紧区间 I⊂(0,1/4) 上 s 有正的统一下界，所以这是 n 有效的全 family 结论。若 reduction 只需保留一个有符号目标的可控界，而无需重建过去联合态，A8 不适用；若只需覆盖原 nearmax，也需另证该 family 在适用类，不能直接套用。我们实际获得的是：经典历史可以任意大，仍不能免费移除普适状态模拟中的广延量子记忆。

## A9．主控新增 nearmax 正结果如何限制上述解释的用途

这里显式依赖历史操作归约 a_n/n→Q(N_p)，本分支未重新证明这条归约。标准 coherent-information 可达性与容量 tensor-power 性质给任意合法 n-site 输入
\[
I_c(\tau,K_{n,p})\le nQ(p).
\tag{A9.1}
\]
令 Δ_n=nQ(p)−a_n≥0。如果 t(τ)≥a_n−ε，则由 t=Ic−ℓ、ℓ=I(R:E)≥0，
\[
0\le\ell(\tau)=I_c-t\le\Delta_n+\varepsilon,
\quad a_n-\varepsilon\le S(\tau)=t+2\ell\le2nQ(p)-a_n+\varepsilon.
\tag{A9.2}
\]
若 ε=o(n)，继承极限给
\[
\boxed{\ell(\tau_n)/n\to0,\qquad I_c(\tau_n)/n\to Q(p),\qquad S(\tau_n)/n\to Q(p).}
\tag{A9.3}
\]
两克隆拆分的 discard CMI 介于零与 ℓ_p 之间，因此在这类真正原 nearmax 上也为 o(n)。这说明 A5/A6 的 extensive family 不能当作 nearmax 闭合的反例；它们暴露的是普适全状态处理的代价。Δ_n 含未知 Q，且没有有效收敛速度，所以 A9.2 不是缺失的显式多尺度尾，也不是新容量数值界。

还有一个直接但有解释力的区分。A5.5 给
\[
I_c(\tau,K_{n,p})=n[1-h_4(p)]+D_E-D_B.
\tag{A9.4}
\]
故真正 nearmax 满足
\[
\boxed{(D_E-D_B)/n\to Q(p)-[1-h_4(p)].}
\tag{A9.5}
\]
若实际容量超过 hashing 值，增加的 rate 要由这种相对熵收缩差提供；与此同时参考泄漏率仍为零。D_E 衡量环境相对物理最大混合输入所显示的、由固定输入谱/子空间选择产生的结构，不是 I(R:E)。环境可能辨认大家事先知道的码子空间结构，却几乎辨认不了其中逻辑参考。把全部环境相干一概当作有害泄漏会误判这一点。A9.4 是已证恒等式的重新组织，不靠重新命名就解出了未知优化；真正需要的新不等式仍须限制多大输入熵率能够保持真实加权参考泄漏率为零。

## A10．反事实：保持输入并匹配噪声熵，量子环境记忆仍能完全消失

这不是改变研究目标，而是对机制做外部检验。将物理噪声替换成相位翻转
\[
\mathcal Z_z(X)=(1-z)X+zZXZ,\qquad0<z<1/2.
\tag{A10.1}
\]
其规范互补在 E=span{|I⟩,|Z⟩} 为
\[
\mathcal Z_z^c(\rho)=
\begin{pmatrix}1-z&\sqrt{z(1-z)}\operatorname{Tr}(Z\rho)\\
\sqrt{z(1-z)}\operatorname{Tr}(Z\rho)&z\end{pmatrix}
=\sum_{b=0}^1\langle b|\rho|b\rangle|e_b\rangle\langle e_b|,
\]
\[
|e_b\rangle=\sqrt{1-z}|I\rangle+(-1)^b\sqrt z|Z\rangle.
\tag{A10.2}
\]
所以它是显式测量—准备通道，任何 R 输入都会给可分 R:E。k 点张量乘积仍是测量计算基字符串后准备 ⊗_i|e_(b_i)⟩，因而所有 k、所有完整参考输出均可分。特别保持同一 Ω4 或 Ω_n，三碎片乃至全环境均无 R:E 的 NPT；A4 的三点量子边界消失。

若 0<h4(p)<1，存在唯一 z∈(0,1/2) 使 h2(z)=h4(p)，因为 h2 在该区间严格递增且端点值为零、一。于是这两个真实噪声模型具有相同的单点经典错误熵；对 singlet 的单点物理输入同为 I/2，所有单点 R:E 仍零相关。但 depolarizing 的三个环境碎片有 A4 的严格 NPT，dephasing 的任意环境集合始终可分。

这一干预验证了预测的限制：量子 multiplicity 是可供环境传递的信息载体，但环境是否能取得这种非交换信息，还取决于真实错误结构，单点噪声熵与低阶零泄漏都不足以判断。A2 的全正权重可逆滤波在相位翻转时失效（有两个权重严格零，F逆不存在）；A3 的 full physical input 完美 herald 最佳率恰为零，与 EB 完全一致。这个零率结论不排除针对某个固定经典子集或特定已知态的成功任务。

## A11．整套子集通道的精确中间量子维数，而非只举三个点

为了使“同一种 reduction 结构”有精确定义，考虑实际子集互补通道 Γ_(n,S):A_n→E_S。允许任意经典寄存器 J、一个共同的 D 维量子寄存器 Z，以及两条固定 CPTP 通道
\[
A_n\xrightarrow{\ \mathcal A\ }\bigoplus_jZ\xrightarrow{\ \mathcal D\ }E_S,
\quad\Gamma_{n,S}=\mathcal D\circ\mathcal A,
\tag{A11.1}
\]
其中中间输出对 J 为经典。这里编码器作用于原逻辑输入；**不声称能先得到 E_S 再确定性压缩到 JZ 并复原**。若要求后一更严格的压缩任务，本节下界仍适用，上界未证明。

设 k=|S|，J_(n,k)={j:m_(k,j)>0 且 m_(n−k,j)>0}。对任意全正实际 Pauli 权重，最小维数恰为
\[
\boxed{D_{\min}(n,k)=\max_{j\in J_{n,k}}m_{k,j}.}
\tag{A11.2}
\]
上界：singlet 分割给 A_n≅⊕_j M_(k,j)⊗M_(n−k,j)。在这个逻辑分解中测 j、迹掉右重数，把保留左重数等距嵌入共同 Z，构成 \(\mathcal A\)。对任意完整参考，保留状态为 ⊕_jX^j_RM。解码准备 I_Hj/(2j+1)，恢复物理 Q_S 的 Schur 坐标，再施加原真实互补 (N_p^c)^⊗k，便得到 A0.3 原态，故 D=maxm 可行。这不需知道输入谱、码空间选择或未知最优输入。

下界：对逻辑 Ω_n 的完整最大纠缠参考输入，按 A4.8–A4.10 的同一推导，ρ_RQ_S 的 j 块包含 m_(k,j) 维的最大纠缠态，另张量载体最大混合和右参考固定边缘。可在 Q_S 和 R 上局部选取 j 并迹掉无关系统，得到这份最大纠缠态；所以 Schmidt number≥m_(k,j)。反向将每块固定边缘分解为纯态，最大纠缠的 Schmidt rank 正是 m_(k,j)，混合所有 j 给上界，遂
\[
\operatorname{SN}(\rho_{RQ_S}^{\Omega_n})=\max_{j\in J_{n,k}}m_{k,j}.
\tag{A11.3}
\]
可逆局部滤波保持 Schmidt number（正向、逆向各缩放为合法非零概率滤波）；张量 I_C/d 与局部迹掉 C 不改变它。A2 给
\[
\operatorname{SN}(\rho_{RE_S}^{\Omega_n})=\operatorname{SN}(\rho_{RQ_S}^{\Omega_n}).
\tag{A11.4}
\]
任何 A11.1 的中间 cq 态都有 Schmidt number≤D，解码不能增加，故 D 不得小于 A11.3。这证明匹配上下界，不依赖错误地假定 Schmidt number 对张量幂乘法。

当 k≤n/2，所有 k-site j 均有右伙伴，且
\[
2^k=\sum_j(2j+1)m_{k,j}
\le D_{\min}(n,k)\sum_j(2j+1)
\le D_{\min}(n,k)(k+2)^2.
\tag{A11.5}
\]
所以精确表示所需量子 qubit 数至少 k−2log(k+2)，只比原 k 个物理 qubit 省 O(log k)；经典寄存器不限也不改变这个下界。k=1,2,3 时依次 D_min=1,1,2，正好恢复单点无信息、两点可用经典分支、三点首次需要量子重数的现象。k=n 时只剩 j=0，D_min=d_n；任意正噪声强度都不能降低这个精确中间维数，尽管实际量子容量会下降。类型/精确维数因而必须与权重和误差强度分开研究。A8 给了一个额外的固定误差下界，但未声称 A11 的精确常数在固定误差下仍然最优。

## A7．对最终目标能说什么

严格新增理解是：全正 Pauli 噪声不改变参考/环境的可分与 PPT 类型，却通过可逆但病态的权重滤波改变强度；singlet 使前两点只有经典 sector，而第三点起保留量子 multiplicity；最自然的完美子集提取可以合法实施且成功率最佳，但全输入域上的信息损失线性。因此后续应控制真实权重下这些相关的强度及其与局部优化补偿的关系，而非仅证明代数不变或给出精确字典。

未证明：上述结构对所有原 nearmax 的紧强度不等式、有效多尺度物理尾、最终 tight sup m/n。A2/A4 不排除允许任意量子辅助的统一 converse；A5/A6 不排除原 nearmax 上有用的 reduction。正是这些范围把可检查机制与希望闭合的大命题区分开。
