# A：完整 singlet 的相干信息融合、任意旁观系统与固定参考归约

日期：2026-10-25。第32轮。所有熵和相对熵为 bit。以下为内部数学研究材料；不声称文献优先权或已完成外部评审。

**主要结果：**本轮独立证明相干信息版本的完整块融合，并且对任意有限维实际旁观信道统一。其物理机制是：随机物理切分的平均边界自旋只有 O(sqrt(n))；只 twirl 一半后保留全部自旋分支，逐支补全并按平均付费，不做截断、不作后选择、不用随旁观维数增长的连续性估计。

由此得到 f_n^c=c_2n-c_nn 的显式 O(sqrt(n)) 包络和可计算消失 dyadic 尾。这个 f^c 是完整空间与产品 singlet 空间之间的融合项，**不是**原 G_n 或相干信息联合优势 Gamma_n 的有效尾界。它没有闭合最终 tight m/n。

## A1. 模型、旁观信道与目标

固定任意 0<p<1/4，物理噪声

\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\tag{A1}
\]

对偶数 m，令

\[
A_m=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes m}),\qquad
K_m=\mathcal N_p^{\otimes m}\operatorname{Ad}_{V_m},
\quad A_0=\mathbb C.
\tag{A2}
\]

每个 V_m 保留完整重数空间。给定任意有限维 CPTP 旁观信道 L:S→B_S，定义

\[
C_m(L)=\max_{\rho\in\mathcal S(A_m\otimes S)}I_c(K_m\otimes L,\rho),
\]
\[
C_{m_1,m_2}(L)=\max_{\rho\in\mathcal S(A_{m_1}\otimes A_{m_2}\otimes S)}
I_c(K_{m_1}\otimes K_{m_2}\otimes L,\rho).
\tag{A3}
\]

所有参考均完整纯化当前输入。旁观系统可与全部输入纠缠，不限制其维数或输入熵；常数不依赖它们。L 可取任意实际其他块的噪声或其张量积。没有增加无噪声通信资源。

无旁观时 C_m=c_m，C_n,n=c_n,n，f_n^c=c_2n-c_n,n≥0。另记 Gamma_n=c_n,n−2c_n≥0。

## A2. 实际载体补全的相干信息版本

设 psi_RXT 纯，并满足

\[
\psi_{RT}=\psi_R\otimes\pi_T,\qquad \dim T=r.
\tag{A4}
\]

旧输入是 psi_X，其完整参考 RT；新输入是 psi_XT，完整参考 R。在 X 上施加任意信道 N（可包含任意实际旁观信道），在 T 上施加实际信道 M。记 E_X,E_T 为完整环境，

\[
\mathcal D_T=I(R:E_XT)-I(R:E_XE_T)\ge0.
\tag{A5}
\]

不等式是同一状态上的 T→E_T 数据处理。由 I(R:T)=0，

\[
I(RT:E_X)-I(R:E_XE_T)
=I(T:E_X)+\mathcal D_T.
\tag{A6}
\]

且 S(psi_X)=S(R)+log r，S(psi_XT)=S(R)。利用 I_c=S(input)−I(reference:environment)，得到

\[
\boxed{I_c(N\otimes M,\psi_{XT})-I_c(N,\psi_X)
=-\log_2r+I(T:E_X)+\mathcal D_T\ge-\log_2r.}
\tag{A7}
\]

该式是第27轮 t=S−2ell 载体恒等式的 Ic=S−ell 直接版本，正文自证了所需系数。不能把旧输入的 RT 免费改成 R；两个输入和两套完整参考已分别列明。

应用到 m 个 spins 的自旋 j 分支 xi_M⊗pi_(V_j)，在新增 2j 个物理 spins 的对称自旋 j 子空间中取 T，与旧 V_j 组成 singlet。新输入是合法的 m+2j singlet；新增物理位置全部受实际 Np。单载体成本为 log(2j+1)。两块载体独立纯化时，总 T 维数为 (2j+1)^2，成本为 2log(2j+1)。即使 xi 在两块重数和旁观系统之间任意纠缠，T 与其完整纯化参考仍独立，故 (A7) 适用。

## A3. 对任意旁观系统统一的常数长度 reduction

对所有偶数 m≥2、任意上述 L，

\[
\boxed{0\le C_m(L)-C_{m-2}(L)\le32.}
\tag{A8}
\]

下界通过补一个纯 singlet 对；它的实际输出 BE 为纯态，单独相干信息0，故不改变得分。

证明上界。取 C_m(L) 的优化输入，完整纯化为 R，选两个物理位置 C，其余为 X。丢弃这两个 Bob 输出 B_C 的固定参考损失为

\[
I(R:B_C\mid B_XB_S)\le2\log_2\dim B_C=4.
\tag{A9}
\]

原输入约化为 omega_XS，完整参考可取 RC。原参考 R 与新参考 RC 的相干信息差为 S(C|RB_XB_S)≤S(C)，因此

\[
I_c(K_m\otimes L,\rho)
\le I_c(\mathcal N_p^{\otimes(m-2)}\otimes L,\omega)+4+S(C).
\tag{A10}
\]

因原 m 个位置位于 singlet，omega 对 X 的整体 SU(2) 不变，并且只含 j=0,1；在逻辑重数及 S 上保留任意状态：

\[
\omega=q_0\xi_0\ \oplus\ q_1\xi_1\otimes\pi_3,
\qquad q_0+q_1=1.
\tag{A11}
\]

两位置 C 的边缘对应 singlet/triplet，故

\[
S(C)=h_2(q_0)+q_1\log_2 3\le2.
\tag{A12}
\]

任意输入 ensemble 的相干信息混合差为 chi_B−chi_E≤H(q)。j=0 分支合法于 A_(m−2)，j=1 分支由 (A7) 增加两个有噪 spins 后合法于 A_m。因此

\[
I_c(\mathcal N_p^{\otimes(m-2)}\otimes L,\omega)
\le q_0C_{m-2}(L)+q_1[C_m(L)+\log_2 3]+h_2(q_0).
\tag{A13}
\]

需要 q_0 有统一下界。原 m-spin singlet上总角动量为0，任意态满足 sum_(i<j)<S_i·S_j>=−3m/8。故平均随机 pair 的 singlet 概率为

\[
\mathbb E_C q_0(C)=\frac14+\frac3{4(m-1)}\ge\frac14.
\tag{A14}
\]

物理置换保持实际 Np 的相干信息，即使有纠缠旁观系统也成立；可选择 q_0≥1/4 的 pair，而不改变根最优值。合并 (A10)–(A13)：

\[
q_0[C_m(L)-C_{m-2}(L)]
\le4+2S(C)\le8.
\tag{A15}
\]

由 q_0≥1/4 得 (A8)。m=2 时 q_0=1，结论同样成立。此处没有含旁观维数的连续性估计。

逐次作用到两个块并保留另一块及 L 为旁观，得到

\[
\boxed{C_{n+2j,n+2j}(L)\le C_{n,n}(L)+64j.}
\tag{A16}
\]

## A4. 随机物理切分的平均边界自旋

现在取完整 2n-spin singlet 输入，可与 S 任意纠缠。用物理置换选择 n|n 切分，令 J_A=sum_(i∈A)S_i。均匀切分下，每个位点属于 A 的概率为1/2；每对属于 A 的概率为 n(n−1)/[2n(2n−1)]。利用 total spin0，

\[
\begin{aligned}
\mathbb E_\pi\langle J_A^2\rangle
&=\frac{3n}{4}
+\frac{n(n-1)}{2n(2n-1)}\,2\sum_{i<j}\langle S_i\cdot S_j\rangle\\
&=\frac{3n}{4}-\frac{3n(n-1)}{4(2n-1)}
=\frac{3n^2}{4(2n-1)}=:v_n.
\end{aligned}
\tag{A17}
\]

这里 sum_(i<j)<Si·Sj>=−3(2n)/8=−3n/4。存在一个确定物理置换使 <J_A²>≤v_n；它保留根相干信息。设此切分的 j 权重为 q_j，得到

\[
\sum_jq_j j(j+1)\le v_n,
\qquad \sum_jq_jj\le\sqrt{v_n}.
\tag{A18}
\]

不截断任何高 j 分支。大自旋分支可能存在，但将按其真实概率付线性 j 成本。

## A5. 只 twirl 一半：精确有限随机酉与全部分支

n 为偶数时半块分解 H_n=directsum_(j=0)^(n/2) M_(n,j)⊗V_j。半块 SU(2) 作用的算子线性张成维数为

\[
r_n=\sum_{j=0}^{n/2}(2j+1)^2\le(n+1)^3.
\tag{A19}
\]

证明有限随机酉实现的 label 成本：向量化 U_g^⊗n 的全部向量位于维数 r_n 的子空间。rank-one Choi 算子 |U_g><U_g| 位于 Herm(r_n)，且 trace=2^n 固定；仿射维数≤r_n²−1。Caratheodory 定理使 Haar 平均可表示成至多 r_n² 个物理整体转动的凸组合。因此标签 entropy 不超过

\[
H(G)\le2\log_2r_n\le6\log_2(n+1).
\tag{A20}
\]

只在第一半块施加这一个集体 twirl。每个分支在 Np^⊗2n⊗L 下只是 Bob 第一半块的对应酉共轭，故每个分支的相干信息等于根值。平均态的相干信息减去该值等于 chi_B−chi_E，且 chi_E≤H(G)、chi_B≥0，所以

\[
I_c(\text{root})\le I_c(\text{twirled input})+2\log_2r_n.
\tag{A21}
\]

twirl 的中间态一般离开整体 A_2n；它只是完整物理信道上的比较对象，不是声称可免费在原 singlet 优化域内执行。

完整 singlet 的 n|n branching 为 directsum_j M_(n,j)⊗M_(n,j)⊗|Omega_j>，Omega_j为V_j⊗V_j唯一singlet。单侧 twirl 已杀掉 j≠j′ 相干并 depolarize第一载体；第二载体成为独立 pi_(V_j)。因此中间态恰为

\[
\bar\rho=\bigoplus_{j=0}^{n/2}q_j\,
\xi_j^{M_AM_BS}\otimes\pi_{V_j,A}\otimes\pi_{V_j,B}.
\tag{A22}
\]

全部重数和与 S 的纠缠留在 xi_j。q_j 与 (A18) 相同。用 ensemble 熵差，

\[
I_c(\bar\rho)\le\sum_jq_j I_c(\xi_j\otimes\pi_{V_j,A}\otimes\pi_{V_j,B})+H(q),
\quad H(q)\le\log_2(n/2+1).
\tag{A23}
\]

没有读取、丢弃或后选择高 j 分支；这是总 ensemble 的数学不等式。

## A6. 任意量子旁观统一的完整融合定理

对每个 j，按 (A7) 给两半各增加 2j 个实际有噪 spins，把两个旧载体补全成两个长度 n+2j 的完整 singlet。参考只纯化 xi_j，新增载体与它独立，所以

\[
I_c(\xi_j\otimes\pi_{V_j,A}\otimes\pi_{V_j,B})
\le C_{n+2j,n+2j}(L)+2\log_2(2j+1)
\le C_{n,n}(L)+64j+2\log_2(2j+1).
\tag{A24}
\]

合并 (A18)、(A21)、(A23)、(A24)，得到对全部有限维 L 统一的

\[
\boxed{0\le C_{2n}(L)-C_{n,n}(L)\le F_n,}
\tag{A25}
\]

其中可取

\[
F_n=64\sqrt{v_n}+2\log_2r_n+\log_2(n/2+1)+2\log_2(n+1),
\quad v_n=\frac{3n^2}{4(2n-1)}.
\tag{A26}
\]

下界因 A_n⊗A_n⊂A_2n。特别有明确包络

\[
\boxed{F_n\le\frac{32\sqrt3\,n}{\sqrt{2n-1}}+9\log_2(n+1)
\le32\sqrt{3n}+9\log_2(n+1).}
\tag{A27}
\]

此处的 O(sqrt(n)) 来自真实随机切分的平均边界自旋与线性载体修复成本，不是对数值包络的拟合。常数没有做最优化。

特别地，原标量融合项满足

\[
\boxed{0\le f_n^c=c_{2n}-c_{n,n}\le F_n.}
\tag{A28}
\]

与先前临时的低自旋截断思路相比，保留全部分支按均值收费既更强，也避免了任意高维旁观系统的连续性问题。这里不把该弃用截断思路作为额外成果。

## A7. 融合尾的显式可计算消失界

令 z=2^(-1/2)。用 N=2^j n 和 ln(2^j n+1)≤ln(n+1)+jln2，(A27) 直接给

\[
\boxed{
\sum_{j\ge0}\frac{f_{2^jn}^c}{2^{j+1}n}
\le E_{\rm fus}^c(n)
:=\frac{16\sqrt3}{1-2^{-1/2}}\frac1{\sqrt n}
+\frac{9[\log_2(n+1)+1]}n.
}
\tag{A29}
\]

证明 sqrt 项是几何级数；log 项使用 sum 2^(-j)=2、sum j2^(-j)=2。此界不含未知容量、输入谱或旁观维数。

在继承极限 c_n/n→R 成立的前提下，dyadic 望远镜精确给

\[
\boxed{R-c_n/n=
\sum_{j\ge0}\frac{f_{2^jn}^c+\Gamma_{2^jn}}{2^{j+1}n}.}
\tag{A30}
\]

因此本轮闭合的是 f^c 尾。Gamma 的尾仍未知，不能将 (A29) 当作整个率差的有效界。

由于 (A25) 保留任意旁观信道，可在更大块中重复分裂而不丢掉交叉纠缠。这为 D 路的 finite-block channel upper certificate 加融合边界提供了合法接口。单独使用 U(K_n)/n 仍不合法；必须加入完整融合误差，且所选 U 是否渐近趋紧仍需独立证明。

## A8. 固定最大混合参考的精确相对熵差

本节给 B/C 路一个无需跨输入改变参考态的精确字典。令 pi=I_(A_n)/d_n，beta0=Kpi，eta0=Epi（log 在 eta0 固定支持）。完整 A_n 在 S_n 的 Young irrep (n/2,n/2) 上不可约；实际 K 和 E 对物理置换协变。因此 K†log beta0 与 E†log eta0 都与该不可约表示对易，必为标量。

对任意 rho，交叉期望为相同常数，展开相对熵得到

\[
\boxed{I_c(K,\rho)-I_c(K,\pi)
=D(E\rho\Vert E\pi)-D(K\rho\Vert K\pi).}
\tag{A31}
\]

全秩 pi 给 Erho≤d_n Epi，故两个 D 都有限；不要求 rho 忠实。于是

\[
c_n=I_c(K,\pi)+\sup_\rho\{D(E\rho\Vert E\pi)-D(K\rho\Vert K\pi)\}.
\tag{A32}
\]

产品域用 S_n×S_n 同样不可约，得到联合版本。Gamma 正是该固定实际参考相对熵差的产品优化缺陷。

pi 环境参考的凹代理 F(ρ)=S(Kρ)+TrEρlogEpi，其线性项是常数。输出置换 twirl 为 Kpi，entropy concavity 给 S(Kρ)≤S(Kpi)，因此代理全局最大在 pi，M=Ic(K,pi)，其局部 PSD dual slack 精确为0。

这不证明 pi 是真实 Ic 的最优态：全部非凸增益仍留在 (A32) 的有符号 D 差里。对输入 twirl 的真实改变恰是 chi_B−chi_E，没有统一好符号。

## A9. c 版本的有限价格与共同优化器边界

实际新增 Pauli 标签 Z 的相干信息损失为 d_c=I(R:Z|B′)，不是 t 版本的两倍。若 kappa_u=c_n(u)−Ic(K_u,rho)，则

\[
\Pi_n^c(u,h)=c_n(u)-c_n(u+h)=\min_\rho[\kappa_u(\rho)+d_c(u,h;\rho)].
\tag{A33}
\]

前向优化包络仍取 global Opt 上的最小响应。真实统一加噪需要 min_Opt sum_j J_j，不能替换成 sum_j min_Opt J_j。低泄漏的 t-nearoptimal 窗口不自动适用于 c-nearoptimal 状态。

本轮 (A25) 和 (A31) 没有控制这些共同优化器的多方向优势。它们只使全空间融合误差有效，并提供固定参考的共同分析对象。

## A10. 文献检索和实际阅读范围

先检索 permutation symmetry、reference-frame/singlet 编码、coherent-information additivity、entropy pinching/flags 和 quantum conditional entropy continuity，筛选后主要读取以下一手来源。

1. Baghali Khanian–Leung–Smith, [2610.02176v1](https://arxiv.org/html/2610.02176v1), §I–II、Theorem2/Corollary3 及附录 symmetric purification/postselection 条件。其单字母渐近 upper bound 要求输入对全部物理位置的 S_n 置换不变。完整 singlet 是整体 SU(2) 不变，输入仍是整个不可约重数空间上的任意态；不能据此替换为 permutation invariant 输入。它的 symmetric-purification 论证不覆盖任意 singlet 输入。
2. Winter, [1507.07775v6](https://arxiv.org/html/1507.07775v6), §II Lemma2 与证明。它说明条件熵连续性只依赖被条件系统的维数；本轮最终 fusion 不使用连续性估计，而通过保留全部分支平均支付避免高维旁观问题。
3. Agarwal et al., [2605.09138v2](https://arxiv.org/abs/2605.09138), 已读取摘要的构造范围（未声称逐行审其证明）：其高容量构造位于 symmetric spin sector，而非这里任意 singlet 重数输入。不能把对称码结果或 scalar de Finetti 直接变成本题 converse。
4. 旧第27轮载体补全证明：从明确 Library 主报告读取 §3.1–3.2，核查 I(R:T)=0 的必要性；本轮 A7 对 Ic 系数重新自证。第31轮五路报告用于符号、输入完整参考与代理范围核对。

本轮无低块长优化、无尾部拟合、无固定 p=1/5 检验判据。所有主要结果为一般 n 的解析证明。

## A11. 审核状态与准确未解问题

E 已独立核查载体补全、旁观统一32长度 reduction、单侧 twirl label 成本、全部 j 分支平均融合、sqrt 平均角动量、固定 pi 相对熵差。D 独立检查了 finite random-unitary 实现的 Caratheodory 支持界和旁观系统量词，正在使用 (A25) 推导合法全局上证书转移。

尚未证明原 Gamma_n 或 G_n 的有效消失尾；尚未证明某个有限信道上界 U(K_n)/n 加 (A29) 渐近达到 R；最终 tight m/n 未闭合。新的 f^c 边界和固定参考字典不能替代多方向环境−Bob 差的实际支付。
