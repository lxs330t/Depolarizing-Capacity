# Root：实际 singlet 信道中双向证书的不可消除松弛

日期：2026-10-25。以下为与 D/E 独立交叉推导的全块长解析结果。固定任意 0<p<1/4，n 偶数，完整 singlet 输入和独立实际退极化噪声。所有信息量用 log₂。Q₂ 表示可在信道使用之间免费双向经典通信的量子容量；原目标仍是单向归约后的 R=Q(Np)，本文件不改变任务。

本文件不求出 R，也不证明有效 Gamma 尾。它证明：一整类覆盖 Q₂ 的上证书，在明确的高噪声开区间内不可能与 c_n 的归一化差趋零；即便把 canonical Kraus 扩展做任意多次集体优化，这个障碍仍然存在。

## R1. 原对象与自洽的 no-cloning 上界

令
\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\mathrm{Ad}_{\sigma_a},\quad
\lambda=1-\frac{4p}{3},\quad
K_n=\mathcal N_p^{\otimes n}\mathrm{Ad}_{V_n},\quad
c_n=\max_\rho I_c(K_n,\rho).
\tag{R1}
\]

单 qubit 对称广播信道
\[
\mathcal C(\rho)=\frac23P_{\mathrm{sym}}(\rho\otimes I_2)P_{\mathrm{sym}},\quad
P_{\mathrm{sym}}=(I+\mathrm{SWAP})/2
\tag{R2}
\]
为 CPTP，两边缘均为 (2/3)rho+I₂/6=N_(1/4)(rho)。一个边缘的补信道含另一个边缘，故 N_(1/4) 反降级。对 0≤p≤1/4，
\[
\mathcal N_p=(1-4p)\mathrm{id}+4p\,\mathcal N_{1/4}.
\tag{R3}
\]

把 R3 的混合标签同时复制到 Bob 与环境，构造真正输出扩展。任意 m 次使用的相干信息是独立 flag patterns 的分支相干信息平均。每个分支含 r 个 identity qubits 及一个其余位置上的反降级乘积信道 A。对任意联合输入，
\[
I_c(\mathrm{id}_{2^r}\otimes\mathcal A,\rho)
=S(XB)-S(E)\le r+S(B)-S(E)\le r.
\tag{R4}
\]
最后一步使用反降级信道的全部输入 Ic≤0。平均 r=m(1−4p)，丢弃 Bob flag 不增 Ic。因此
\[
\boxed{Q(\mathcal N_p)\le1-4p,\qquad c_n\le n(1-4p).}
\tag{R5}
\]
这是全部 m 的证明，不使用普通 Q 的凸性。

## R2. 四自旋 singlet 投影的精确 Pauli 展开

记四自旋总角动量 J=(1/2)sum_i sigma_i。其 J² 本征值为 0,2,6，故 spin0 投影
\[
P_0=\frac{(J^2-2I)(J^2-6I)}{12}
=\frac1{24}\left[3I-\sum_{i<j}\boldsymbol\sigma_i\!\cdot\!\boldsymbol\sigma_j
+\sum_{\{ij\}\{kl\}}(\boldsymbol\sigma_i\!\cdot\!\boldsymbol\sigma_j)
(\boldsymbol\sigma_k\!\cdot\!\boldsymbol\sigma_l)\right].
\tag{R6}
\]
末和取三种无序配对 12|34、13|24、14|23。可用 sigma_a sigma_b=delta_ab I+i epsilon_abc sigma_c 直接展开验证；不同配对和中的奇项相消。Tr P0=rank P0=2。

采用四位点无相位 Hermitian Pauli strings P，有
\[
P_0=\sum_P c_PP,\qquad c_P=\operatorname{Tr}(P_0P)/16.
\]
R6 中 identity 系数为1/8；18个 weight2 strings 的系数均为−1/24；weight4 有3个四位同轴 strings 系数1/8、18个两两不同轴配对 strings 系数1/24。故各权重平方和为
\[
\sum_{|P|=0}c_P^2=\frac1{64},\quad
\sum_{|P|=2}c_P^2=\frac2{64},\quad
\sum_{|P|=4}c_P^2=\frac5{64},
\tag{R7}
\]
其余为0。等价地 Tr(P0P) 的平方按 weight 求和为 T0=4、T2=8、T4=20。Pauli strings 彼此正交，Tr PP'=16delta_PP'。

## R3. 一个实际可执行的双向协议

Alice 制备二 qubit 最大纠缠态 Phi₂，把发送半边交给 K4（即经 V4 编入完整 A4 后通过实际 Np^4）；Bob 测量 {P0,I−P0}。成功后以 V4† 解码，得到一个逻辑二 qubit 态。成功概率和其对 Phi₂ 的 fidelity 分别为 s、F。

由于 Np^4 在 weight w Pauli 上的本征值为 lambda^w，R7 给
\[
s=\frac12\operatorname{Tr}[P_0\mathcal N_p^{\otimes4}(P_0)]
=\frac{1+2\lambda^2+5\lambda^4}{8}.
\tag{R8}
\]

带成功概率的 entanglement fidelity 为
\[
\begin{aligned}
sF&=\frac14\sum_Pw_P|\operatorname{Tr}(P_0P)|^2\\
&=(1-p)^4+2(1-p)^2(p/3)^2+5(p/3)^4\\
&=\frac{1+10\lambda^2+8\lambda^3+13\lambda^4}{32}.
\end{aligned}
\tag{R9}
\]
第一式是成功 CP 映射 Kraus {V4† P0 sqrt(wP) P V4} 的 entanglement-fidelity 公式。没有把条件信道擅自假定为 depolarizing；只用它对匹配逻辑 Bell 态的 fidelity。

在边界 p*=1/4，lambda*=2/3，精确地
\[
s_* =\frac{233}{648}>\frac13,\qquad
F_* =\frac{841}{932},\qquad
q_*:=1-F_* =\frac{91}{932}<\frac1{10}.
\tag{R10}
\]

Bob 把成功标签通过反向经典通信告诉 Alice；丢弃失败对。对成功逻辑对做 bilateral isotropic twirl，保留 F*，得到 Bell 分布 (F*,q*/3,q*/3,q*/3)。标准单向 hashing 定理给每个成功对的可达蒸馏率
\[
1-h_2(q_*)-q_*\log_2 3.
\tag{R11}
\]
在 0<q<3/4 上 h2(q)+qlog₂3 递增。又 h2(1/10)<1/2、log₂3<8/5；前者等价于整数不等式 10¹⁰<2⁵9⁹，后者等价于3⁵<2⁸。因此 R11 严格大于17/50，乘以s*>1/3得到
\[
\boxed{Q_2(K_4,p_*)>17/150.}
\tag{R12}
\]
这里实际采用了 Bob→Alice 的成功反馈，因此不能把 R12 当作原单向率下界。它的用途是检验放宽了通信方向的证书。

任意 0<p≤p* 时，Bob 可施加额外退极化把 Np 降到 Np*：其额外 Bloch 系数是(2/3)/lambda∈(0,1]。所以
\[
\boxed{Q_2(K_4,p)\ge Q_2(K_4,p_*)>17/150.}
\tag{R13}
\]
这一比较不需要假定 R8–R9 的条件 fidelity 单调。

## R4. 所有长度与整类证书的广延障碍

对任意偶数 n≥4，写 n=4k 或4k+2，合法输入子空间
\[
A_4^{\otimes k}\otimes|s\rangle^{\otimes(n-4k)/2}\subseteq A_n
\tag{R14}
\]
保留实际独立噪声，Bob 可丢弃 padding 输出。对每个K4独立执行R3协议，得
\[
Q_2(K_n,p)>\lfloor n/4\rfloor\,17/150.
\tag{R15}
\]

**定理 R1。** 若某上证书族满足 U_n≥Q₂(K_n,p)，则
\[
\frac{U_n-c_n}{n}
>\frac{17\lfloor n/4\rfloor}{150n}-(1-4p),
\]
\[
\boxed{\liminf_{n\to\infty,\ n\ \mathrm{even}}\frac{U_n-c_n}{n}
\ge4p-\frac{583}{600}.}
\tag{R16}
\]
特别地，对全部固定 p∈(583/2400,1/4)，右侧严格正，因而该类证书不可能满足所需归一化松弛趋零。若 p≥199/800，则下界为7/300>1/50。

这是实际全部 n、非空开噪声区间的解析结论；K4只用作能传播至所有长度的合法常数见证，不是由低阶数值猜测渐近包络。常数可改进，但无需优化常数即可排除整个方法族。

## R5. 完整 singlet Choi 的精确 teleportation simulation

设一般信道 K:M_d→M_b 满足有限群不可约输入表示 U_g 的协变性 K Ad_Ug=Ad_Wg K。令 Ω_K=(id⊗K)(Phi_d)。不可约矩阵元正交给
\[
\frac1{|G|}\sum_g|U_g\rangle\!\rangle\langle\!\langle U_g|
=\frac1d I_{d^2}.
\tag{R17}
\]
定义归一化 Bell vectors |Phi_Ug>=(U_g⊗I)|Phi_d>。在待发送输入 A0 与资源参考 A' 上的 POVM
\[
M_g=\frac{d^2}{|G|}|\Phi_{U_g}\rangle\langle\Phi_{U_g}|,
\qquad\sum_gM_g=I_{A_0A'}
\tag{R18}
\]
合法，允许 overcomplete。任意纯输入 psi，经Bell投影的资源输入端未归一化向量为 U_g†|psi>/d（由坐标直接收缩）；故使用Ω后，Bob 分支为 |G|⁻¹ K(U_g†rhoU_g)。发标签g后，Bob施加Wg把它改回 |G|⁻¹ K(rho)。对输入参考的任意纠缠线性延伸完全一致。因此这是确定性的精确 LOCC 信道模拟。

实际K_n输入的S_n表示是不可约Specht(n/2,n/2)，输出是物理置换表示，故R17–18适用。

制备Ω_n的一个信道使用给 D↔(Ω_n)≤Q₂(K_n)；反过来R18把任意自适应双向协议展开成仅作用于Ω_n^⊗m的LOCC，故
\[
\boxed{Q_2(K_n)=D_{\leftrightarrow}(\Omega_n).}
\tag{R19}
\]
这里采用标准容量与纠缠蒸馏定义；最后通过 teleportation 把 ebits 转成量子通信，只消耗允许的经典通信。

于是标准状态纠缠测度关系给
\[
Q_2(K_n)\le E_{\rm sq}(\Omega_n),\qquad
Q_2(K_n)\le E_C(\Omega_n)\le E_F(\Omega_n).
\tag{R20}
\]
因此R16明确覆盖这些Choi证书，以及任何真正上界PPT辅助/双向容量的Rains等证书。不能把“任意叫Rains的单次量”未经验证均纳入；条件始终是覆盖完整Q₂。

## R6. 任意多次集体 canonical lifting 仍不能消除此障碍

B路已独立重构Winter–Yang结构：不可约协变K的所有canonical orthogonal Kraus lifts最小容量为EF(Ω_K)。对乘积群G^r仍不可约，故
\[
U^{\rm can}_{n,r}:=\frac1r\inf_{\mathsf A}Q(\widetilde{K_n^{\otimes r}}_{\mathsf A})
=\frac1rE_F(\Omega_n^{\otimes r})\ge Q(K_n).
\tag{R21}
\]
右侧每个r都上界Q₂(K_n)：由R19和蒸馏率正则化，D↔(Ω_n)≤EF(Ω_n^r)/r。下确界为EC(Ω_n)，因此
\[
\boxed{\inf_{r\ge1}U^{\rm can}_{n,r}=E_C(\Omega_n)\ge Q_2(K_n).}
\tag{R22}
\]
R16适用于任意选择r=r(n)、甚至对全部r先取下确界。故不能靠更大canonical旗标集体优化消除高p区的广延方法间隙。

## R7. 适用边界与下一步

1. R16排除的是覆盖双向容量的证书族，不反驳原单向tight目标、Gamma尾存在性，也不给原R新的下界。
2. 一般可降级扩展未必上界Q₂；因此不能把R16套用到全部量子旗标/可降级扩展。它们上界private capacity，另有P−Q潜在障碍，但本轮没有证明actual depolarizing存在广延P−Q分离。
3. EF/EC具有locking现象，不能把上一轮Ic的O(log label)融合支付直接搬过去。我们不使用任何此类转移。
4. 近期2610.00187对两qubit Bell diagonal EC的解析结果不能直接求出高维编码Ω_n。本文的R16无需该新结果；其有用启发是支持超平面必须有真正全张量幂定理。

## R8. 一手来源与重构范围

- Bennett, DiVincenzo, Smolin, Wootters, *Mixed-state entanglement and quantum error correction*, quant-ph/9604024：读取hashing与Bell diagonal纯化段落；R11为借用的标准coding theorem，非本轮新定理。
- Winter–Yang, *Potential capacities of quantum channels*,1505.00907v5,§IV.B、Lemma16、Theorem17：canonical Kraus lift与channel EF上界；B路完整重构，R21是其实际不可约协变特例。
- Berta–Brandão–Christandl–Wehner, *Entanglement Cost of Quantum Channels*,1108.5357v3：读取成本正则化和minmax结构；不将成本当单向容量。
- Horodecki et al.,*Locking entanglement measures with a single qubit*,quant-ph/0404096：读取首例与locking证明范围，解释为何不能免费迁移Ic融合。
- Fang,*Entanglement cost of quantum depolarization*,2610.00187v1：读取§3和§4相应定理；不借其qubit结论推断encoded Ω_n成本。

R6–R16由root和D分别从Pauli正交/投影推导，E再核查。有限符号核验脚本仅验证代数和整数不等式，不作数值优化或容量外推。全部结果仍需外部同行核查，不声称文献优先权。
