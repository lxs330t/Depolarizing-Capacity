# A：实际混合量子边界的可达性、单步上证书障碍与累计支付

日期：2026-10-25。所有信息量用 log₂。本文结果为一般块长解析推导，无优化扫描。最终 tight m/n、有效 Gamma/G 尾以及趋紧完整容量证书尚未证明。本文件最主要的新交付是一条实际边界的普适可达性定理：对每个固定非平凡 singlet 块，任意有限量子条件系统都可由足够多的实际补信道输出逼近，且误差分析不含巨大边界维数。由此得到一类逐步上证书的实际模型障碍。

## A1. 模型、参考与目标

固定 0<p<1/4，n≥4 为偶数。令

\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\quad
A=A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\quad
d=d_n=\frac1{n/2+1}\binom n{n/2},
\tag{A1}
\]
\[
K=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}:A\to B,
\quad \mathcal E=K^c:A\to E,
\quad b=2^n,\quad e=\dim\operatorname{supp}\mathcal E(\pi_A)=bd.
\tag{A2}
\]

实际非最小浴可等距压到固定支持 E；不丢弃任何与输入有关的模式。V:A→BE 表示该实际 Stinespring 等距。定义

\[
c=c_n=\max_\rho I_c(K,\rho),\quad
c_E=\max_\rho I_c(\mathcal E,\rho)=-\min_\rho I_c(K,\rho).
\tag{A3}
\]

对任意有限条件系统 M 和任意 xi_AM，所有参考仍由其纯化 T 保留。定义局部条件得分

\[
\Theta_K(\xi_{AM})=S(B\mid M)-S(E\mid M)
=I_c(K,\xi_A)+I(E:M)-I(B:M).
\tag{A4}
\]

注意本文件 Theta 含单块 Ic 基线。若 kappa=c−Ic(K,xi_A)，则目标的实际带价格增量是

\[
I(E:M)-I(B:M)-\kappa=\Theta_K(\xi_{AM})-c,
\tag{A5}
\]

不是 Theta−kappa。这个差别对下述障碍不可省略。

## A2. 任意多块的精确关系

对 rho_A1...Am 任意，施加 V^⊗m，令 M_i=B_<i E_>i。参考 R 为 rho 的完整纯化，所有式子取这个共同全局态的边缘。记

\[
\operatorname{TC}(X^m)=\sum_iS(X_i)-S(X^m),\qquad
\kappa_i=c-I_c(K,\rho_{A_i}).
\tag{A6}
\]

则

\[
I_c(K^{\otimes m},\rho)-mc
=\operatorname{TC}(E^m)-\operatorname{TC}(B^m)-\sum_i\kappa_i
=\sum_i[\Theta_K(\xi_{A_iM_i})-c].
\tag{A7}
\]

证明第一式只需展开三项熵。第二式令 H_i=S(B_≤i E_>i)，则

\[
H_i-H_{i-1}=S(B_i\mid M_i)-S(E_i\mid M_i),
\]

求和得到 S(B^m)−S(E^m)。xi_AiMi 是其他实际信道输出到 M_i 后、尚未施加第 i 个 V 时的状态。因此 M_i 的确有物理来源，不是操作协议中免费提供的量子系统。

## A3. 实际补信道具有正量子容量

**命题 A1。** 对所有上述 n,p，c_E>0，因而 Q(E)>0。

**证明。** 记 delta=4p/3，则 Np=(1−delta)id+delta R，R(X)=Tr(X)I₂/2。实际 K 的 Bob 输出及未归一化 Choi 满足

\[
K(\rho)\succeq (\delta/2)^n I_B>0,
\qquad C_K\succeq\frac{\delta^n}{b}I_{B\otimes A}>0.
\tag{A8}
\]

取 Kraus 矩阵 A_f，按 L_f,(u,i)=(A_f)_ui 定义 Gram 因子，则

\[
\mathcal E(\rho)=L(I_B\otimes\rho)L^\dagger,
\qquad L^\dagger L=C_K^T>0.
\tag{A9}
\]

L 满列秩；限制到实际固定浴支持后可逆。故输入支持包含当且仅当其环境支持包含，且 rank E(rho)=b rank rho。

取两个正交纯输入 psi₀、psi₁。令 eta_j=E(psi_j)、beta_j=K(psi_j)，P₀ 为 eta₀ 的核投影。支持关系给

\[
q:=\operatorname{Tr}P_0\eta_1>0.
\tag{A10}
\]

否则 eta₁ 的支持包含于 eta₀，而这将强迫 psi₁ 的一维支持包含于 psi₀。对 rho_t=(1−t)psi₀+t psi₁，有限维谱扰动给

\[
S((1-t)\eta_0+t\eta_1)
=S(\eta_0)+q\,t\log_2(1/t)+O(t).
\tag{A11}
\]

具体地，eta₀ 的正特征值部分光滑变化；其零特征值部分的一阶特征值是 tP₀eta₁P₀ 的正谱，其总质量为 qt，给式中非解析项。由于 beta₀ 严格正，Bob 熵仅变化 O(t)。纯输入的两个输出熵相等，故

\[
I_c(K,\rho_t)=-q\,t\log_2(1/t)+O(t)<0
\quad(t>0\text{ 足够小}).
\tag{A12}
\]

于是 Ic(E,rho_t)=−Ic(K,rho_t)>0。由标准量子编码定理，Q(E)≥Ic(E,rho_t)>0。这里没有证明这个正下界随 n 有好的规模；仅需每个固定 n 的严格正性。证毕。

这一正容量是环境作为一个数学信道的性质，不赋予原任务中 Bob 访问环境的权限。下节用它构造允许输入与其实际边界态，未改变原操作模型。

## A4. 实际环境边界的普适可达性

为避免“解码后相关”被错误替换成“原始边界相关”，定理在保留全部原始输出的等距图像上陈述。

**定理 A2。** 固定 K 如上。给任意有限 M、任意 xi_AM，以及任意 delta_c>0，存在整数 r、合法等距编码 J:M→A^⊗r、恢复信道 D:E^⊗r→M，使

\[
\|\mathcal D\circ\mathcal E^{\otimes r}\circ\operatorname{Ad}_J
-\operatorname{id}_M\|_\diamond\le\delta_c.
\tag{A13}
\]

取恢复器的 Stinespring 等距 W_D:E^⊗r→M F，可在有限辅助维数扩大后选择纯态 zeta_FB^r，使

\[
\left\|(W_D\otimes I_{B^r})V^{\otimes r}J
-I_M\otimes|\zeta\rangle_{FB^r}\right\|_\infty
\le\sqrt{\delta_c}.
\tag{A14}
\]

因此输入 rho_A A^r=(id_A⊗Ad_J)(xi_AM) 经过其余 r 个实际 E 信道，在等距 W_D 下满足

\[
\frac12\left\|
(\operatorname{id}_A\otimes\operatorname{Ad}_{W_D})
[(\operatorname{id}_A\otimes\mathcal E^{\otimes r})(\rho)]
-\xi_{AM}\otimes\zeta_F
\right\|_1\le t:=\sqrt{\delta_c}.
\tag{A15}
\]

其第一个实际混合增量满足

\[
\boxed{
\left|\Theta_K(\rho_{A E^r})-\Theta_K(\xi_{AM})\right|
\le 2t(\log_2 b+\log_2 e)+2g(t),
}\qquad
g(t)=(1+t)h_2\!\left(\frac{t}{1+t}\right),
\tag{A16}
\]

对 0≤t≤1 成立。左边第一项指对 A 再施加实际 V 后，以完整原始 E^r 为条件计算的得分。

**证明。** 由命题 A1 的 Q(E)>0，标准强子空间传输形式的编码定理给任意固定逻辑维数 dim M 的等距编码和恢复，误差可任意小，故有 A13。这里只在固定 M 上使用 diamond 误差；也可由固定维数 entanglement transmission 经 Choi 到 diamond 的界获得，常数仅依赖固定 dim M，不影响极限。

复合等距 (W_D⊗I_B^r)V^⊗r J 是 A13 恢复信道的一个 Stinespring 实现。恒等信道的 Stinespring 实现可以写成 I_M⊗|zeta>。Kretschmann–Schlingemann–Werner 连续性定理给 A14。其环境酉可吸收到 zeta_FB^r 的选择中，不要求在原模型实施 F 与 B^r 之间的操作。对任何输入纯化，等距的算子范数距离至多 sqrt(delta_c) 蕴含输出半迹距至多该值。取边缘即得 A15；局部再施加 V 不增加迹距。

条件熵在条件系统上的等距变换下不变；理想态中 F 与 A、M、B、E 独立，故 S(B|MF)=S(B|M)、S(E|MF)=S(E|M)。分别对 B|MF 和 E|MF 应用 Winter 条件熵连续性

\[
|S(X|Y)_\omega-S(X|Y)_\sigma|
\le 2t\log_2\dim X+g(t)
\]

得到 A16。巨大条件系统 E^r 或 F 的维数不出现。证毕。

**原始记忆而非解码后记忆。** 一般有符号差 I(E:M)−I(B:M) 在 M 上的任意数据处理中没有单调性，因此仅证明 D(E^r)≈M 不足。A14–A15 保留恢复等距的全部输出 MF，并证明多出的 F 与局部块独立；这才使原始 E^r 的条件得分受控。

## A5. 单步条件得分包络的精确等价

对固定边缘 rho_A，定义

\[
\mathcal A_K(\rho_A)=\sup_{M,\,\xi_{AM}:\,\xi_A=\rho_A}\Theta_K(\xi),
\tag{A17}
\]

并令 H_K(rho_A) 是对所有实际 m、位置 i、输入 rho_A^m 且第 i 个边缘等于 rho_A 的 Theta 增量的上确界。则

\[
\boxed{H_K(\rho_A)=\mathcal A_K(\rho_A).}
\tag{A18}
\]

上界直接成立，因为实际混合边界是任意有限 M 优化域的子集。下界由 A2：只需取 i=1、未来 r 个实际 E 输出，局部边缘在编码中精确保留，并让 delta_c→0。故等号甚至不需过去 Bob 输出。

这不是说可以在操作协议中免费访问任意记忆；它说明，在“对所有长块输入、逐个增量独立取上确界”这个数学松弛里，实际边界来源已经不能产生更小的局部包络。

一般有

\[
\max\{c,c_E\}\le\sup_{\rho_A}\mathcal A_K(\rho_A)\le\log_2d.
\tag{A19}
\]

左侧第一项取 M 平凡。第二项取 AM 为 rho_A 的纯化，此时 BE M 纯，给

\[
\Theta_K(\psi_{AM})=S(E)-S(B)=-I_c(K,\rho_A).
\tag{A20}
\]

上界有更强的固定边缘形式 |Theta|≤S(rho_A)。为证，取 xi_AM 的纯化 T，应用局部 V 后 TMBE 纯。记 D_M=I(E:M)−I(B:M)、D_T 类似。纯态对偶给 Theta_M=−Theta_T，所以

\[
\Theta_M=\frac{D_M-D_T}{2}
\le\frac{I(A:M)+I(A:T)}2=S(\rho_A).
\tag{A21}
\]

不等式由数据处理分别界 D_M≤I(A:M)、−D_T≤I(A:T)；最后一步由 TMA 纯。交换 M,T 给下界。没有证明 A19 两端一般相等。

若 M 是正交经典记录，则

\[
\Theta_K\!\left(\sum_xp_x\rho_x\otimes|x\rangle\langle x|\right)
=\sum_xp_x I_c(K,\rho_x)\le c.
\tag{A22}
\]

因此超越 c 的局部包络需要真正的量子条件结构；不能由经典记录的平均得分论证排除它。A22 不延伸到任意非正交量子标记的可分态。

## A6. 非空噪声区间中的广延单步障碍

沿用已证实际固定参考估计，令

\[
h_4(p)=H(1-p,p/3,p/3,p/3),\qquad
e_n^{\rm sing}=n-\log_2d_n=O(\log n).
\]

则

\[
I_c(K_n,\pi_n)\le n[1-h_4(p)]+e_n^{\rm sing}.
\tag{A23}
\]

已知 depolarizing 容量的 no-cloning 上界为 Q(Np)≤1−4p；这里不使用通常不成立的普通 Q 凸性。为完全固定参数约定，可给出如下全块长证明。令 P_sym=(I+SWAP)/2，则

\[
\mathcal C(\rho)=\frac23P_{\rm sym}(\rho\otimes I_2)P_{\rm sym}
\]

是 CPTP 对称广播信道，每个边缘等于 (2/3)rho+I₂/6=N_(1/4)(rho)。其一个克隆输出可从另一个输出的完整补信道中取出，故 N_(1/4) 反降级。取 gamma=1−4p，有 Np=gamma id+(1−gamma)N_(1/4)。把二元混合标签同时复制到 Bob 和环境得到合法扩展 T。对 m 次使用任意输入，两个完整标签熵相消，Ic(T^m,rho) 等于所有 flag pattern 的分支 Ic 平均。若某 pattern 有 r 个 identity 因子，其余因子共同构成反降级信道 A，故

\[
I_c(\operatorname{id}_{2^r}\otimes\mathcal A,\rho)
=S(XB)-S(E)\le r+I_c(\mathcal A,\rho_A)\le r.
\]

最后一步由反降级的数据处理及纯化给 Ic≤0。对 r 平均为 m gamma，再丢弃 Bob 标签由数据处理可知 Ic(Np^m,rho)≤m gamma。正则化即给 Q(Np)≤gamma。这个证明覆盖任意 m 和联合输入，未假设 Q 凸性。因此

\[
c_n\le nQ(\mathcal N_p)\le n(1-4p).
\tag{A24}
\]

令

\[
\delta_*(p)=h_4(p)+4p-2.
\tag{A25}
\]

对任何满足 delta_*(p)>0 的固定 p，A18、A20、A23–A24 给

\[
\boxed{
\sup_{\text{实际混合边界输入}}
\bigl[I(E_i:M_i)-I(B_i:M_i)-\kappa_i\bigr]
\ge n\delta_*(p)-e_n^{\rm sing}.
}
\tag{A26}
\]

此区域非空且包含 p=1/4 左侧的一个开邻域：h4(1/4)=2−(1/2)log₂3，故 delta_*(1/4)=1−(1/2)log₂3>0，由连续性即得。未依赖 p=1/5 或其他数值测试点。

因此任何将 A7 的每个实际条件增量独立界为 c_n+epsilon_n、并要求 epsilon_n=o(n) 的普适方案，在这一噪声区域不成立。即使保留所有局部 kappa 价格也不够；必须允许跨增量的补偿，或保留能跟踪这种补偿的边界量。

**完整纯输入的抵消检查。** A20 的目标 psi_AM 可取 pi_A 的纯化，再用 A2 的等距编码编码 M。得到的 A_n^{⊗(r+1)} 输入严格纯，因此

\[
I_c(K_n^{\otimes(r+1)},\rho)=0,
\qquad \sum_{i=1}^{r+1}\Theta_i=0.
\tag{A27}
\]

其第一项却可任意接近 −Ic(K_n,pi_n)，在 A26 区域比 c_n 高线性量。其余实际增量必须总和为负来补偿。这不反驳全局容量 bound；它直接展示“逐项取包络”会删除的支付机制。

## A7. 对本轮共同目标的含义与剩余桥梁

1. 全 m 字典 A7 精确成立，但只是目标重写。
2. A2/A18 是实质结构结论：对固定块，任意有限量子条件结构可以由实际未来环境产生；不能期待仅靠“记忆来自实际噪声”便让每个增量自动接近无记忆 c_n。
3. A26 是 actual 模型的解析障碍，不是扩大模型的反例，也不是码枚举。它要求保留不同增量之间的共同来源与负贡献。
4. 这不排除全局上证书 U_n 的趋紧，也不排除扩展信道的带价格 CMI 比较；它排除的是不带跨步信用的局部独立条件包络。
5. 下一条桥必须把形成环境量子边界所需的其余输入得分，与这一边界产生的局部优势放在同一份账中。若使用势函数，不能以未知剩余容量定义；应是可认证的实际信息量，并证明端点成本不会广延积累。

**近最优输入也不能逐点排除坏增量。** 固定 n 和 A27 的一个有限长纯 witness omega，长度为 ell，第一增量记为 theta_bad。令 sigma_M 是满足 Ic(K^⊗M,sigma_M)/M→q_n 的输入序列，考虑合法输入 sigma_M⊗omega。其 Ic 为 Ic(K^⊗M,sigma_M)+0，故

\[
\frac{I_c(K^{\otimes(M+\ell)},\sigma_M\otimes\omega)}{M+\ell}\longrightarrow q_n.
\tag{A28}
\]

witness 的第一增量以先前 M 个 Bob 输出和其余 witness 环境为条件。前者与 witness 完全独立，故不改变 theta_bad。于是即使只对全局单位使用得分趋近 q_n 的输入序列，A26 的坏单步仍可存在。全局近最优性至多有望约束其密度、加权总量或形成成本；不能直接推出每个条件增量都接近 c_n。若 q_n=0，纯 witness 本身已为全局最优值。这个结论不否认平均意义的近最优性约束。

## A8. 文献与实际阅读范围

- Devetak, *The private classical capacity and quantum capacity of a quantum channel*, [quant-ph/0304127v6](https://arxiv.org/pdf/quant-ph/0304127)：读取 §4 Theorem5 的 direct coding theorem 和 §5 Proposition7 关于 entanglement generation/transmission 等价。借用标准量子编码定理以从 c_E>0 得到固定逻辑维数的可恢复子空间；不把编码定理算作本轮新结果。
- Kretschmann–Schlingemann–Werner, *The Information-Disturbance Tradeoff and the Continuity of Stinespring's Representation*, [quant-ph/0605009v1](https://arxiv.org/pdf/quant-ph/0605009)：读取 §III Theorem1 Eq18 和 §IV。A14 直接使用其维数无关的平方根连续性；注意本报告使用 Schrödinger diamond 形式，对应其 Heisenberg cb 范数。
- Winter, *Tight uniform continuity bounds for quantum entropies*, [1507.07775v6](https://arxiv.org/pdf/1507.07775)：读取 §II Lemma2 的陈述与混合态证明。A16 使用 local conditioned system 维数 b,e，不使用巨大条件系统的维数。
- Smith–Smolin–Winter, *The quantum capacity with symmetric side channels*, [quant-ph/0607039v3](https://arxiv.org/pdf/quant-ph/0607039)：读取 §III 的加性/凸性结构、§IV depolarizing Eq35 及其 p=1/4 端点推导。A24 使用其已知 bound，不假设普通量子容量凸。
- 搜索还检查 informational degradability/less-noisy orders、量子统计比较、flagged extensions、conditional entropy power inequality。未核实全文定理或未满足本实际条件者未用于新结论。没有声称全面穷尽今年 arXiv。

## A9. 审核状态

已向 E 路提供 A2 证明架构；其独立核查通过 coherent decoder、保留 F B^r、以及维数局部连续性三点。A5 的 Theta 与 kappa 记号已特别核对：净贡献是 Theta−c。E 另给出并核查 A24 的自包含 flag-pattern 证明及 N_(1/4) 对称广播式，已纳入本文。本文无浮点验证，全部为解析证明；内部同源模型交叉核查不替代外部同行评审。
