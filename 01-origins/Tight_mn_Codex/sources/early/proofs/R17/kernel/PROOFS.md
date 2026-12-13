# B：真实重数信道的量子反向过程与条件熵耗散

本文始终采用 Round17 TARGET.md 的实际退极化模型、完整 singlet 输入和真实完整参考。全部对数以 2 为底。以下 K1–K8 为本轮对实际通道独立推导的结构；其中用到的熵增益–伴随恢复不等式是已知结果，见 Buscemi–Das–Wilde, arXiv:1601.01207v3, Theorem 1 / Corollary 2，本文给出所需有限维证明与维数修正，不声称该一般不等式是新发现。最终有效 G_n 上界仍未证明。

## K1. 对象与嵌入

写 n 个物理 qubit 的 Schur 分解为
\[
\mathcal H_n=\bigoplus_{j=0}^{n/2}H_j\otimes M_j,
\quad d_j=\dim H_j=2j+1,\quad m_j=\dim M_j.
\tag{K1}
\]
Pi_j 是对应正交投影。物理噪声时间 h 的通道为 T_h=D_h^{tensor n}，D_h=e^{-h}id+(1-e^{-h})T，T(X)=Tr(X)I_2/2。T_h 保迹、保幺、完全正，并对通常 Hilbert–Schmidt 内积自伴。

重数密度矩阵的 trace-preserving 物理嵌入为
\[
\iota_j(X)=I_{H_j}/d_j\otimes X.
\]
实际重数 CP map 为
\[
Q^h_{k\leftarrow j}(X)=\operatorname{Tr}_{H_k}
\left[\Pi_kT_h(\iota_jX)\Pi_k\right].
\tag{K2}
\]
Round16 已证明 Tr Q^h_{k<-j}(X)=beta_{k|j}(h)Tr X；当 beta>0 时 Lambda^h_{k<-j}=Q/beta 为 CPTP。本文每次都保留完整矩阵 M_j，绝不只研究其 trace。

## K2. 有限步量子详细平衡：维数因子必须保留

对任意 X in B(M_j)、Y in B(M_k)，使用物理 T_h 的自伴性，
\[
\begin{aligned}
\operatorname{Tr}[Y^*Q_{k\leftarrow j}(X)]
&=d_j^{-1}\operatorname{Tr}_{\mathcal H_n}
[(I_{H_k}\otimes Y^*)\Pi_kT_h(\Pi_j(I_{H_j}\otimes X)\Pi_j)]\\
&=d_j^{-1}\operatorname{Tr}_{\mathcal H_n}
[\Pi_jT_h(\Pi_k(I_{H_k}\otimes Y^*)\Pi_k)\Pi_j(I_{H_j}\otimes X)]\\
&=\frac{d_k}{d_j}\operatorname{Tr}[Q_{j\leftarrow k}(Y)^*X].
\end{aligned}
\]
故通常矩阵 trace 下的伴随满足
\[
\boxed{(Q^h_{k\leftarrow j})^*=\frac{d_k}{d_j}Q^h_{j\leftarrow k}.}
\tag{K3}
\]
输入 I_{M_j} 在 S_n 下不变，Q 协变，且 M_k 上的 S_n 表示不可约。因此 Q_{k<-j}(I_{M_j}) 为 I_{M_k} 的标量倍；取 trace 得
\[
Q_{k\leftarrow j}(I_{M_j})
=\beta_{k|j}\frac{m_j}{m_k}I_{M_k}.
\tag{K4}
\]
设 omega_j=I_{M_j}/m_j，则
\[
\boxed{\Lambda_{k\leftarrow j}(\omega_j)=\omega_k.}
\tag{K5}
\]
将 K3 作用于 I_{M_k} 再用 trace effect，得到
\[
\beta_{k|j}d_jm_j=\beta_{j|k}d_km_k.
\tag{K6}
\]
特别 beta_{k|j}>0 iff beta_{j|k}>0。归一化 K3 并代入 K6，得
\[
\boxed{\Lambda^h_{j\leftarrow k}
=\frac{m_k}{m_j}(\Lambda^h_{k\leftarrow j})^*.}
\tag{K7}
\]
右端正是 Lambda_{k<-j} 相对于 omega_j 的 Petz 反向信道：
\[
\omega_j^{1/2}\Lambda_{k\leftarrow j}^*
(\omega_k^{-1/2}X\omega_k^{-1/2})\omega_j^{1/2}
=\frac{m_k}{m_j}\Lambda_{k\leftarrow j}^*(X).
\]
这里“反向”不表示逆映射；正反向复合一般仍会丢失信息。K7 给出实际跨重数通道的量子详细平衡，比仅有经典 spin detailed balance 更强。

## K3. 完整 direct-sum 量子过程的 Petz 反向就是自身

在代数 A=direct_sum_j B(M_j) 上，把 Q_h 看作保迹 CP map，(Q_h X)_k=sum_j Q^h_{k<-j}(X_j)。其 faithful stationary density 为
\[
\Omega=\bigoplus_j \frac{d_j}{2^n}I_{M_j}
=\bigoplus_j\pi_j\omega_j,\quad
\pi_j=\frac{d_jm_j}{2^n}.
\tag{K8}
\]
物理 T_h 保幺给 Q_h(Omega)=Omega。对任意 block density X，Petz map 的第 j 块为
\[
\begin{aligned}
(R_\Omega X)_j
&=\frac{d_j}{2^n}\sum_k(Q_{k\leftarrow j})^*
\left(\frac{2^n}{d_k}X_k\right)\\
&=\sum_k Q_{j\leftarrow k}(X_k)=(Q_hX)_j.
\end{aligned}
\tag{K9}
\]
所以 Q_h 是其 stationary reference 下自身的 Petz reverse。这是矩阵值过程的可逆性，不会把 M_j 经典化。对任意外部 Z 的 amplification 仍成立。

## K4. 分支完整熵耗散与严格的伴随恢复界

取任意外部量子系统 Z，rho in S(Z tensor M_j)，sigma=(id_Z tensor Lambda_{k<-j})(rho)。Z 的边缘保持不变。定义
\[
\begin{aligned}
\mathcal E^Z_{kj}(\rho)
&=D(\rho\Vert\rho_Z\otimes\omega_j)
-D(\sigma\Vert\rho_Z\otimes\omega_k)\\
&=\log\frac{m_j}{m_k}+S(M_k|Z)_\sigma-S(M_j|Z)_\rho.
\end{aligned}
\tag{K10}
\]
K5 与相对熵 DPI 立即给 E^Z>=0。设 R=Lambda_{j<-k}=(m_k/m_j)Lambda^*。完整 Jensen 给
\[
\log[(id_Z\otimes\Lambda^*)(\sigma)]
\succeq(id_Z\otimes\Lambda^*)(\log\sigma),
\]
因为 Lambda^* 是 unital CP。于是
\[
\begin{aligned}
D(\rho\Vert(id_Z\otimes R)(\sigma))
&=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}\rho\log[(id\otimes\Lambda^*)\sigma]
-\log\frac{m_k}{m_j}\\
&\le -S(\rho)+S(\sigma)+\log\frac{m_j}{m_k}
=\mathcal E^Z_{kj}(\rho).
\end{aligned}
\]
因此
\[
\boxed{\mathcal E^Z_{kj}(\rho)
\ge D\!\left(\rho\middle\Vert
(id_Z\otimes\Lambda_{j\leftarrow k}\Lambda_{k\leftarrow j})(\rho)\right).}
\tag{K11}
\]
奇异态用 sigma+epsilon I 的 operator Jensen 后取 epsilon down0；若右端 support 缺失则由下半连续性解释为 infinity，K10 有限时 K11 同时排除此情况。rho_Z 的支撑也可先限制。所有维数因素均显式；任意 Z 维数不进入常数。

K11 是已知 entropy gain/adjoint remainder 的实际归一化分支版本，不能把一般 Jensen 不等式算作本轮新文献定理。

## K5. 条件互信息损失是两种完整耗散之差

取 rho_CYM_j。写 rho_CM_j 为其 Y partial trace；对同一 Lambda 定义
\[
L_{kj}(Y|C)
=I(Y:M_j|C)_\rho-I(Y:M_k|C)_\sigma.
\]
将 K10 的两条条件熵式相减，维数修正精确抵消：
\[
\boxed{L_{kj}(Y|C)
=\mathcal E^{CY}_{kj}(\rho_{CYM_j})
-\mathcal E^C_{kj}(\rho_{CM_j})\ge0.}
\tag{K12}
\]
因此 K11 只推出
\[
\boxed{
D(\rho_{CYM_j}\Vert(id_{CY}\otimes R\Lambda)\rho_{CYM_j})
\le L_{kj}(Y|C)+\mathcal E^C_{kj}(\rho_{CM_j}).}
\tag{K13}
\]
背景耗散 E^C 不能丢弃。两项分别有下界，不意味着其差大于两个下界之差。对实际 nearoptimal-window 的应用，正是这个背景抵消问题仍需额外物理不等式；从完整 CLSI、spectral gap 或 Petz 恢复直接跳到条件损失界是不合法的。

## K6. 一次完整增噪的三项非负熵流分解

本节取实际 singlet 输出的联合态
\[
\rho_{ZB}=\bigoplus_j\gamma_j\frac{I_{H_j}}{d_j}\otimes\rho^j_{ZM_j},
\qquad\rho_Z^j=\rho_Z.
\tag{K14}
\]
记 p_{jk}=gamma_j beta_{k|j}，gamma'_k=sum_j p_{jk}；保留旧标签 J 的中间态为
\[
\widetilde\rho_{ZJKM}
=\bigoplus_{j,k}p_{jk}(id_Z\otimes\Lambda_{k\leftarrow j})(\rho^j).
\]
J,K 与 Z 独立（可由各 branch TP 直接检验）。输出 B' 恢复 carrier 后为实际 T_h(rho)。直接写条件熵，
\[
S(B|Z)=H(\gamma)+\sum_j\gamma_j[\log d_j+S(M_j|Z)_{\rho^j}],
\]
\[
S(B'|Z)=H(\gamma')+\sum_{j,k}p_{jk}[\log d_k+S(M_k|Z)_{\sigma^{jk}}]
+I(J:ZM\mid K)_{\widetilde\rho}.
\]
第二式用条件 ensemble entropy 的 Holevo 恒等式；J 与 ZK 独立，所以 I(J:ZM|K)=I(J:M|ZK)。两式相减、插入 K10，得到
\[
\boxed{\begin{aligned}
S(B'|Z)-S(B|Z)
={}&D(\gamma\Vert\pi)-D(\gamma'\Vert\pi)\\
&+\sum_{j,k}p_{jk}\mathcal E^Z_{kj}(\rho^j)
+I(J:ZM\mid K)_{\widetilde\rho}.
\end{aligned}}
\tag{K15}
\]
其中 pi 为 K8 的 stationary spin law。核对纯标量部分：
\[
D(\gamma\Vert\pi)-D(\gamma'\Vert\pi)
=H(\gamma')-H(\gamma)+\sum_{j,k}p_{jk}\log\frac{d_km_k}{d_jm_j}.
\]
再与 E^Z 中 log(m_j/m_k) 相加，恰给 carrier log(d_k/d_j)。K15 的三个项全部非负：第一项为 classical beta 的 DPI，第二项逐支使用 K5，第三项为 CMI。历史项上界为 H(J|K)<=log(n/2+1)。

在 K15 分别取 Z=CY 与 Z=C，再相减，第一项完全抵消，第二项给 K12 的平均，第三项之差由链式法则给 I(Y:J|CKM)。因此独立恢复 Round16 完整信息 reduction：
\[
\Delta_h I(Y:B|C)=\sum_{j,k}p_{jk}L_{kj}(Y|C)+I(Y:J|CKM).
\tag{K16}
\]
这精确展示了：经典 spin 耗散不承担条件信息差的主导项；条件信息取决于量子耗散在两个不同外部记忆下的差。

## K7. 静态实际 K_(n,p) 的合法 Petz 回流到 singlet 输入

令 A_n=M_0，omega_0=I/m_0，Phi_j=Lambda^s_{j<-0}，gamma_j=beta_{j|0}(s)，s=s(p)。定义完整 Bob 上的 map
\[
\boxed{\mathcal R_{n,p}(X)
=\sum_{j:\gamma_j>0}\Lambda^s_{0\leftarrow j}
\left(\operatorname{Tr}_{H_j}[\Pi_jX\Pi_j]\right).}
\tag{K17}
\]
对 0<p<3/4，beta 的 irreducibility 给全部 gamma_j>0。投影、partial trace、各 Lambda_reverse 都为 CP，且各项 trace 之和为 Tr X，所以 R 为真正 CPTP，输出是合法 A_n 态。它无需 postselection，也没有把一个 branch flag 作为免费额外资源。

由 K5，
\[
K_{n,p}(\omega_0)=\bigoplus_j\gamma_j\frac{I_{H_j}}{d_j}\otimes\omega_j.
\]
把此状态代入 Petz 公式，利用 K7 与 K 的 block range，可直接算得 K17 正是 K 相对于 omega_0 的 Petz map。对任意 rho_ZA，定义
\[
\mathcal E^Z_{n,p}
=D(\rho_{ZA}\Vert\rho_Z\otimes\omega_0)
-D((id\otimes K)\rho\Vert\rho_Z\otimes K\omega_0).
\]
direct-sum 相对熵给
\[
\mathcal E^Z_{n,p}=\sum_j\gamma_j\mathcal E^Z_{j0}(\rho).
\]
逐 branch 使用 K11，再对第二个相对熵参数用联合凸性，得
\[
\boxed{\mathcal E^Z_{n,p}
\ge D(\rho_{ZA}\Vert(id_Z\otimes\mathcal R_{n,p}K_{n,p})\rho_{ZA}).}
\tag{K18}
\]
P=R K 是合法、保幺、通常 HS 自伴且 positive-semidefinite 的 A_n 信道，因为
\[
P=\sum_j\gamma_j\frac{m_j}{m_0}\Phi_j^*\Phi_j,
\quad\operatorname{Tr}X^*P(X)
=\sum_j\gamma_j\frac{m_j}{m_0}\|\Phi_j(X)\|_2^2\ge0.
\tag{K19}
\]
因此 sigma_i=P(tau_i) 是可供局部重优化检验的一个完全合法的比较输入。然而尚未证明这些特定 sigma_i 的得分足以支付 joint gain；P 也可能离开原最优态的 support，因此不能无条件将它代入 fixed-support KKT 不等式。

## K8. 纯化测量余项的两记忆精确式：从 singlet 出发无历史代价

令 psi_XFWA 为纯态，A 属于完整 singlet A_n。X 可以是某个测量在指定基中的记录寄存器，F 是保留的测量环境，W 是剩余纯化；公式只要求所写全态纯。在此纯化态中不能同时假设整个 XFWA 关于 X 已去相干；当 F 保留 outcome copy 时 XA 边缘可以是 cq。若只给出去相干后的态，必须先补全纯化后再使用下述 duality。记
\[
\alpha=I(F:A|X)=I(F:A|W).
\]
纯度与 CMI duality 给
\[
\alpha=I(F:E_p|X)+I(F:B_p|W).
\tag{K20}
\]
因此测量后处理常出现的 signed residual
\[
r_p=I(F:A|X)+2I(F:E_p|X)-2I(F:B_p|X)
\]
满足
\[
\boxed{r_p=-\alpha+2[L_{0\to p}(F|X)+L_{0\to p}(F|W)].}
\tag{K21}
\]
这里 0->p 从原 singlet 输入开始，旧 spin J=0 确定。因此没有任何 history merging；两个 L 都严格是实际静态 Phi_j 的平均损失：
\[
L_{0\to p}(F|C)
=\sum_j\gamma_j[\alpha-I(F:M_j|C)_{\Phi_j}],
\quad C=X,W.
\tag{K22}
\]
用 K12 还可写
\[
\boxed{r_p=-\alpha+2\sum_j\gamma_j
[\mathcal E^{XF}_{j0}-\mathcal E^X_{j0}
+\mathcal E^{WF}_{j0}-\mathcal E^W_{j0}].}
\tag{K23}
\]
输入纯度负责 alpha 的两种表示，不会自动使两个背景项 E^X+E^W 消失。K23 给 A/D 的 signed measurement bridge 一套明确实际核表达；要给 r_p 建立有用上界，仍需利用有限 nearoptimality / 合法测量结构。K21–K23 不预设 r_p>=0 或 <=0。

## K9. Petz 回流与一次实际物理返回 singlet 的区别

设 s>0，Psi_j=Lambda^s_{0<-j} Lambda^s_{j<-0} 为 M_0 上的 CPTP map。K19 的 normal Petz return 是
\[
P_s=\sum_j\gamma_j(s)\Psi_j.
\tag{K24}
\]
而实际物理增噪时间 2s 后条件在总 spin0 的归一化通道为
\[
S_{2s}=\frac{Q^{2s}_{0\leftarrow0}}{\gamma_0(2s)}
=\sum_j\frac{\gamma_j(s)\beta_{0|j}(s)}{\gamma_0(2s)}\Psi_j.
\tag{K25}
\]
等式来自真正 instrument composition，并且 trace effect gamma_0(2s) 与输入无关，所以 S_{2s} 也是 CPTP。两条通道的分量相同，但其混合权重不同，不能将 P_s 直接称作“再加一次相同物理噪声后返回”。由 K6，
\[
\beta_{0|j}(s)=\frac{\pi_0}{\pi_j}\gamma_j(s),
\quad
\gamma_0(2s)=\pi_0\sum_j\frac{\gamma_j(s)^2}{\pi_j}
=\pi_0[1+\chi^2(\gamma(s)\Vert\pi)].
\tag{K26}
\]
因此实际返回的 spin bridge 权重相对于 Petz 权重有 gamma_j/pi_j 的额外 tilt。即使这些 classical priors 的相对熵有常数界，也不能据此宣称对应的量子条件熵之差是 O(1)：条件分支中的量子熵仍可能为 O(n)。本节不作这种跃迁。

## K10. 实际四-qubit chiral 模式：Petz 回流不是条件期望，背景耗散不可删除

本节是全噪声区间 0<p<3/4 的一个实际有限证书；不声称所取输入 nearoptimal。令 n=4，Pi_0 是 rank2 singlet projector，U_(abc) 表示三个 site 的循环置换，C_(abc)=U_(abc)-U_(abc)^*。定义
\[
A=\Pi_0C_{(123)}\Pi_0
=\tfrac14[C_{(123)}-C_{(124)}+C_{(134)}-C_{(234)}].
\tag{K27}
\]
site 标签在本节从1起算。右端 alternating sum 在 S_4 下按 sign 表示变换；在 SU(2) commutant 的三个 M_j 中，只有 M_0 的 Young shape(2,2) 是 self-conjugate，故 sign operator 只可能位于 j=0。限制到这个二维实表示，任意 antisymmetric matrix 都是 sign operator；对 C_(123) 作 sign 平均给右端，因而等于左端。也可直接用
\[
J^2=\sum_{a<b}SWAP_{ab},\quad
\Pi_0=(J^2-2I)(J^2-6I)/12
\]
逐项检验 K27。所有矩阵元素有理数，完整独立检查见 verify_reversible_chiral.py。

在 M_0 上，3-cycle 的特征值是 exp(+-2pi i/3)，所以 A^*=-A、A^2=-3Pi_0。定义 Y=A/(i sqrt3)，则 Y=Y^*，Y^2=Pi_0，TrY=0。交换子
\[
C_{(abc)}=[SWAP_{ab},SWAP_{bc}]
=-\frac i2\sum_{u,v,w}\epsilon_{uvw}\sigma_a^u\sigma_b^v\sigma_c^w
\]
是纯 Pauli weight3，K27 也因此具有纯 weight3。因此物理局部退极化给出全参数等式
\[
\mathcal D_s^{\otimes4}(Y)=\lambda^3Y,\qquad\lambda=e^{-s}=1-4p/3.
\tag{K28}
\]
静态 gamma_0 可以从独立三值随机游走计算。取 v=(1-lambda²)/4，两个变量之和满足 Pr(W=0)=1-4v+6v²、Pr(W=1)=2v-4v²，故
\[
\gamma_0(s)=1-6v+10v^2
=\frac{1+2\lambda^2+5\lambda^4}{8}.
\tag{K29}
\]
K28 的输出只在 j=0，故
\[
\Phi_0(Y)=\frac{\lambda^3}{\gamma_0}Y,
\quad\Phi_j(Y)=0\ (j\ne0).
\]
Phi_0 自伴，K19 给
\[
\boxed{P_s(Y)=\eta_sY,\qquad
\eta_s=\lambda^6/\gamma_0(s).}
\tag{K30}
\]
对 0<lambda<1，
\[
\gamma_0-\lambda^6
=\frac{(1-\lambda^2)(8\lambda^4+3\lambda^2+1)}8>0,
\]
所以 0<eta_s<1。于是 P_s²(Y)=eta_s²Y !=eta_sY，P_s 不幂等，因而不是条件期望。不能将其直接代入“两个条件期望”的 approximate tensorization 定理，除非先另行构造并验证所需期望。

现在取两个实际纯 singlet rho_+=(Pi_0+Y)/2、rho_-=(Pi_0-Y)/2，均 rank1、trace1。令 C 为等概率保存 +- 的经典寄存器，另取与 CA 独立的信息寄存器 U（可以是一个均匀 bit）。则
\[
I(U:A|C)=I(U:B|C)=0,
\]
故其条件 MI 损失精确为0；而 K30 给
\[
D(\rho_{UCA}\Vert(id_{UC}\otimes P_s)\rho_{UCA})
=-\log_2\frac{1+\eta_s}2>0.
\tag{K31}
\]
因此在实际完整 K_4 上，不能删除 whole-channel 版 K13 的背景 E^C 并宣称完整状态的 Petz 恢复误差被条件 MI 损失控制。若要直接核对 K13 的单 branch 版本，取 j=k=0，b=lambda³/gamma0；因 gamma0-lambda³=(lambda-1)²(5lambda²+2lambda+1)/8>0，故0<b<1，branch reverse-forward 的 Y 特征值为b²；同一输入给 D_branch=-log2[(1+b²)/2]>0，而 L_branch=0。U 的独立性使这个必要性十分透明：通道损失的是 C 已持有的相关，不是 U 的条件信息。本例不否定近最优输入上可能成立的、更精细的 signed-residual 比较。

## K11. 完整熵收缩已经成立，但不会自动控制条件 MI 差

为避免把通用 entropy mixing 误当成最终机制，本节给一个自足的全参考熵收缩证明。它适用于任意 n-qubit 输入，不要求 singlet。定义
\[
D_Z(\rho)=D(\rho_{ZB}\Vert\rho_Z\otimes I_B/2^n)
=n-S(B|Z)_\rho.
\]
令 T_i 替换第 i 个 qubit，固定其余系统，包括任意量子 Z。对正定态，generator L=sum_i(T_i-id) 给
\[
-\frac d{ds}D_Z(\rho_s)
=\sum_i\{D(\rho_s\Vert T_i\rho_s)+D(T_i\rho_s\Vert\rho_s)\}.
\tag{K32}
\]
这是因为 log(T_i rho) 位于 T_i 固定代数，故 Tr(rho-T_i rho)log(T_i rho)=0。另一方面，
\[
\begin{aligned}
\sum_iD(\rho\Vert T_i\rho)
&=n-\sum_iS(B_i|ZB_{\bar i})\\
&\ge n-S(B|Z)=D_Z(\rho),
\end{aligned}
\tag{K33}
\]
最后由链式法则与 SSA：额外条件系统只降低条件熵。K32、K33 与 Gronwall 给
\[
\boxed{D_Z(\rho_{s+h})\le e^{-h}D_Z(\rho_s).}
\tag{K34}
\]
任意初态用正则化/连续性处理；s>0 时物理噪声中已有严格正的 full replacement 分量，故在 supp rho_Z 上无奇异日志问题。常数与 n、Z 维数无关。K34 通过物理嵌入也适用于 K3 的完整重数过程。

然而
\[
\boxed{I(Y:B|C)=D_{CY}(\rho)-D_C(\rho).}
\tag{K35}
\]
分别控制 D_CY 与 D_C 的上界，不产生它们差的同样上界。这正是 K12 的另一种表示。

## K12. 即使实际 singlet 输入，也没有全输入、块长一致的严格 MI 收缩

令 n=4M（可附加同一个 singlet pair 处理 n=4M+2）。取 Round16 的两个正交四-qubit singlet：v_0=s_(12) tensor s_(34)，v_1 为两个 pair-triplet 耦合成总 singlet。令 Y 为等概率bit，输入为 |v_Y>^(tensor M)。这是实际 A_n 内的 cq 态，I(Y:A_n)=1。

Bob 在每个四-qubit 块的 pair12 上测量 singlet projector。真实输出 Bernoulli 概率为
\[
a=(1+3\lambda^2)/4,\quad b=(1-\lambda^2)/4,
\quad a-b=\lambda^2.
\]
以样本均值和 (a+b)/2 比较作二元判别，Hoeffding 给
\[
P_e\le e^{-M\lambda^4/2}.
\]
定义 epsilon_M=min(1/2,e^{-Mlambda^4/2})，允许误差大的情形直接随机猜测。DPI 与二元 Fano 给
\[
\boxed{\frac{I(Y:B_p)}{I(Y:A_n)}
\ge1-h_2(\varepsilon_M)\longrightarrow1.}
\tag{K36}
\]
在任意 p 紧区间 I inside(0,1/4) 上 lambda 有严格正常数下界，所以收敛一致。于是任何试图对所有实际 singlet 输入建立块长一致 I(Y:B_p)<=c_I I(Y:A_n)、c_I<1 的路线都失败，尽管 K34 完整熵收缩成立。

本例的输入熵是1，rate为0；没有宣称它属于正rate原 nearoptimal族。它说明必须使用 nearoptimality 和实际量子条件结构，不能仅套用一般 mixing 常数。

## K13. Petz normal return 的真实小噪声生成元是交换跳跃，并有显式全矩阵误差

本节的演化对象是 K19 的 P_s=R_s K_s，**不是**物理噪声 Q_s 本身。P_s 一般不是 semigroup；只研究 s=0 的导数及其有误差保证的局部近似。以下 n>=2 偶数。

在完整 singlet 上，一次单 site Pauli 把 spin0 送入 spin1。取 spin1 的 Cartesian carrier basis |a>, a=x,y,z。Wigner–Eckart 分解（或向量算符的 SU(2) intertwining）给出 M_0->M_1 的 map W_i，满足
\[
\sigma_i^a V_0=|a\rangle_{H_1}\otimes W_i.
\tag{K37}
\]
singlet 压缩中的二点各向同性给
\[
W_i^*W_i=I,
\quad W_i^*W_j=\frac13V_0^*(\boldsymbol\sigma_i\cdot\boldsymbol\sigma_j)V_0
=\frac{2U_{ij}-I}{3}\quad(i\ne j),
\tag{K38}
\]
其中 U_ij=V_0^*SWAP_ij V_0。证明：V_0^*sigma_i^a sigma_j^b V_0 在 a,b 指标中 SU(2) invariant，故为 delta_ab 乘以总收缩的1/3；i=j 则由 Pauli 乘法和 V_0^*sigma_i^c V_0=0 得 delta_ab I。

给定“恰有一次非恒等 Pauli”的 normalized multiplicity channel 是
\[
\Phi_1^{(1)}(X)=\frac1n\sum_iW_iXW_i^*.
\tag{K39}
\]
其反向为 (m_1/m_0)(Phi_1^{(1)})^*，且 m_1/m_0=3n/(n+4)。因而单跳 normal return 为
\[
\begin{aligned}
\Psi_1(X)
&=\frac{m_1}{m_0}\frac1{n^2}\sum_{i,j}W_i^*W_jXW_j^*W_i\\
&=\frac{(16-n)X+(8/n)\sum_{i<j}U_{ij}XU_{ij}^*}{3(n+4)}.
\end{aligned}
\tag{K40}
\]
最后一步逐项展开 K38，并用
\[
\sum_{i<j}U_{ij}=\frac{n(n-4)}4 I_{M_0},
\tag{K41}
\]
后者由 J²=n(4-n)I/4+sum SWAP 在 singlet 上 J²=0 得到。K40 中可能出现负的 identity 系数，不是将其声称为 convex channel mixture；其 CP 性由第一行的 Kraus 表达保证。

记 p=p(s)=3(1-e^{-s})/4，真实 Pauli 噪声中零错误、单错误和多错误的概率分别为
\[
w_0=(1-p)^n,\quad w_1=np(1-p)^{n-1},\quad r=1-w_0-w_1.
\]
零错误只进入 spin0；单错误只进入 spin1；至少两个错误进入的 spin j 概率记 r_j，sum r_j=r。因此 gamma_0=w_0+r_0，gamma_1=w_1+r_1，gamma_j=r_j (j>=2)。每个 fixed Pauli-weight channel 都 SU(2)、S_n 协变，所以各 r_j normalized residual branch 同样保迹并保持 normalized identity。

若两个这样的 uniform-preserving channels A,B 组成 Phi=(1-epsilon)A+epsilon B，其 reverse 也按同样权重线性混合。因此 Psi_Phi=R_Phi Phi 中，Psi_A 的权重为 (1-epsilon)²，其余部分为 CPTP mixture。于是
\[
\|\Psi_\Phi-\Psi_A\|_\diamond\le2[1-(1-\varepsilon)^2]\le4\varepsilon.
\tag{K42}
\]
将 K42 用于 spin0 与 spin1，并将其余 spin 分支与 identity 比较，得到
\[
\begin{aligned}
\|P_s-[(1-w_1)id+w_1\Psi_1]\|_\diamond
&\le4r_0+4r_1+2r_1+2\sum_{j>=2}r_j\\
&\le6r.
\end{aligned}
\tag{K43}
\]
union bound 给 r<=binom(n,2)p²，且 p<=3s/4、0<=3s/4-p<=3s²/8，所以
\[
r\le\frac{9n(n-1)}{32}s^2,
\qquad
0\le\frac{3n}{4}s-w_1\le\frac{9n^2-3n}{16}s^2.
\tag{K44}
\]
结合 K40–K44，得到全参数、任意辅助参考下的显式局部近似
\[
\boxed{\left\|P_s-id-s\mathscr G_n\right\|_\diamond
\le\frac{45n^2-33n}{16}s^2
\le\frac{45}{16}n^2s^2,}
\tag{K45}
\]
其中真正导数为
\[
\boxed{\mathscr G_n=\left.\frac{dP_s}{ds}\right|_{s=0}
=\frac{2}{n+4}\sum_{i<j}(\operatorname{Ad}_{U_{ij}}-id).}
\tag{K46}
\]
这是 M_0 上随机 transposition conjugation 的 Lindblad generator，保留全部逻辑重数。若用 semigroup e^{sG_n} 比较，设 a=n(n-1)/(n+4)，则 ||G_n||diamond<=2a；CPTP semigroup 的二阶积分余项<=2a²s²。因此
\[
\|P_s-e^{s\mathscr G_n}\|_\diamond
\le\left[\frac{45n^2-33n}{16}+2\left(\frac{n(n-1)}{n+4}\right)^2\right]s^2
\le\frac{77}{16}n^2s^2.
\tag{K47}
\]
K45/K47 的误差只在 ns 很小时自动小，不能将这个局部描述直接用于 fixed positive physical noise 或宣称已得大窗口 entropy approximation。即使 G_n 有常数 spectral gap，后者也不控制任意最优输入的条件信息损失。

## K14. 参考自适应 Petz 与联合/局部解码器之间的精确关联滤波

本节适用于实际 K=K_(n,p)，0<p<3/4。任意非零输入的 Bob 输出严格正定，因为物理噪声包含正的 full replacement 成分。给定 rho_A，定义参考自适应 Petz map
\[
R_\rho(X)=\rho^{1/2}K^*((K\rho)^{-1/2}X(K\rho)^{-1/2})\rho^{1/2}.
\tag{K48}
\]
这是 CP 且保迹的，输出支撑于 supp rho，因 Tr R_rho(X)=Tr X (K rho)^(-1/2)(K rho)(K rho)^(-1/2)=Tr X。

对任意 tau_12，写 tau_cross=tau_1 tensor tau_2，sigma=(K tensor K)(tau_12)，sigma_cross=K(tau_1) tensor K(tau_2)。输入逆在各边缘支撑上取 pseudoinverse。定义
\[
A=\tau_{12}^{1/2}\tau_{\times}^{-1/2},
\qquad B=\sigma_{\times}^{1/2}\sigma^{-1/2}.
\]
直接代入 K48 并消去相邻逆矩阵，得到
\[
\boxed{R_{\tau_{12}}^{K\otimes K}
=\operatorname{Ad}_A\circ(R_{\tau_1}^K\otimes R_{\tau_2}^K)
\circ\operatorname{Ad}_B.}
\tag{K49}
\]
这里 supp tau_12 subset supp tau_cross，所以支撑投影的消去合法。关联的参考自适应解码器与两个局部解码器之差，精确由输入/输出的两个 noncommuting correlation filters 表达；滤波一般不保迹，不能作为免费确定性局部操作。

它们的最坏放大因子为
\[
\|\operatorname{Ad}_A\|_\diamond
=\|\tau_{\times}^{-1/2}\tau_{12}\tau_{\times}^{-1/2}\|_\infty
=2^{D_{\max}(\tau_{12}\Vert\tau_{\times})},
\]
\[
\|\operatorname{Ad}_B\|_\diamond
=\|\sigma^{-1/2}\sigma_{\times}\sigma^{-1/2}\|_\infty
=2^{D_{\max}(\sigma_{\times}\Vert\sigma)}.
\tag{K50}
\]
这些量不由普通 mutual information 或固定参考 BKM 条件自动控制。

ordinary Petz 的 K49 对每个 rotated Petz 也成立，只需
\[
A_t=\tau_{12}^{(1+it)/2}\tau_\times^{-(1+it)/2},
\quad B_t=\sigma_\times^{(1+it)/2}\sigma^{-(1+it)/2}.
\]
但对 t 求平均后，不能把不同 t 的 filters 提出积分成为同一对确定滤波。K18 的 ordinary Petz 相对熵余项依赖 central uniform branch reference；对一般 tau 不可直接搬用。一般恢复定理的 rotated/averaged Petz、fidelity 和支持条件均须另行保留。

K49/K50 本身不控制容量；它们给出 code/reference-adapted recovery 与产品局部比较之间具体的算子缺口。若要用于最终得分，必须控制输入、Bob、环境这些关联滤波的补偿关系，而不能分别假设滤波成本都次线性。

## K15. 一个实际高秩校准：uniform Petz 的交换混合不能替代 code-adapted 恢复

本节只校准恢复路线，不提出新容量 lower bound，也不声称所取输入 nearoptimal。取 B>=4 为偶数，将 B 个逻辑 qubit 各编码到一个完整四-qubit singlet A_4，得到物理 n=4B qubits。逻辑 B-qubit 上取两个 commuting stabilizers
\[
S_X=X^{\otimes B},\qquad S_Z=Z^{\otimes B},
\quad\overline P=(I+S_X)(I+S_Z)/4.
\]
两生成元独立，所以 rank Pbar=2^{B-2}。任一单逻辑 site 非恒等 Pauli 都与至少一个 stabilizer 反对易，因此
\[
\overline P O_b\overline P=\tfrac12\operatorname{Tr}(O_b)\overline P
\tag{K51}
\]
对每个单 site operator O_b 成立。物理 P=V_4^{tensor B} Pbar V_4^{*tensor B} 属于完整 A_n，tau=P/r，r=2^{B-2}。

对同一四-qubit 块内的 i!=j，singlet 压缩给 delta_ab(2U_ij-I)/3，而 M_(4,0) 上任意 transposition U_ij 的 trace 为0：例如 U_12 在 singlet-pair / triplet-pair singlet 两基矢上本征值为 -1,+1，其他 transposition 与其共轭。由 K51，
\[
P\sigma_i^a\sigma_j^bP=-\delta_{ab}P/3.
\]
同 site 则 P sigma_i^a sigma_i^b P=delta_ab P。不同四-qubit 块，V_4^*sigma_i^aV_4=0 使 pair compression 为0。再加 P sigma_i^a P=0，这些等式验证整个 {I,sigma_i^a} 集合的 exact Knill–Laflamme 条件。

为说明其充分性而不隐藏编码假设，把 Gram 矩阵 C_ab（P E_a^*E_bP=C_abP）对角化；正特征值方向归一化后得到 G_r，满足 G_r^*G_t=delta_rt P，故其 ranges Q_r=G_rG_r^* 两两正交。取
\[
\mathcal D(X)=\sum_rG_r^*XG_r
+\operatorname{Tr}[(I-\sum_rQ_r)X]\tau.
\]
这是 CP、TP map，并严格纠正零/单物理 Pauli 错误。真实独立 Pauli 噪声因此满足
\[
F_e(\tau,\mathcal D\mathcal N_p^{\otimes n})
\ge(1-p)^n+np(1-p)^{n-1}
\ge1-\tbinom n2p^2.
\tag{K52}
\]
这里 F_e 为完整输入纯化的 entanglement fidelity。

现在比较 uniform-singlet-reference Petz return P_s。K46 给
\[
\left.\frac d{ds}F_e(\tau,P_s)\right|_0
=-\frac2{n+4}\sum_{i<j}[1-|\operatorname{Tr}(\tau U_{ij})|^2].
\]
同一四-qubit 块内有6B对，Tr(tau U_ij)=0。不同块有8B(B-1)对，由 SWAP=(I+sigma_i dot sigma_j)/2 和单块 singlet 压缩，Tr(tau U_ij)=1/2。故
\[
\boxed{\left.\frac d{ds}F_e(\tau,P_s)\right|_0
=-\frac{3B^2}{B+1}.}
\tag{K53}
\]
K45 还给完全显式余项
\[
\left|F_e(\tau,P_s)-\left(1-\frac{3B^2}{B+1}s\right)\right|
\le\frac{45n^2-33n}{16}s^2.
\tag{K54}
\]
与 K52 相比，某个合法 code-adapted decoder 没有一阶 fidelity 损失，但 canonical uniform Petz 有非零一阶损失。输入是实际高秩 singlet 态，证明不依赖数值优化；结论只涉及固定 n 的小噪声校准，不推广为 fixed-positive-p 的渐近 nearoptimal 反例。它显示 K46 的漂亮交换 generator 与真正 code/reference-adapted 可恢复性之间仍有实质差别。

## 当前剩余任务

本分支已把实际重数核提升到可逆 quantum Markov 结构，并建立真实 reverse channels、完整参考熵耗散、三项非负熵流、合法 singlet 回流及其严格作用边界。最终缺口仍是 K12/K23 中两个不同量子记忆下的耗散差，如何受有限 nearoptimality 约束并支付局部得分。完整 CLSI 只控制每一项本身，不能通过相减自动控制这个差；K18 也不是 free physical recovery，更不是局部得分改善证书。
