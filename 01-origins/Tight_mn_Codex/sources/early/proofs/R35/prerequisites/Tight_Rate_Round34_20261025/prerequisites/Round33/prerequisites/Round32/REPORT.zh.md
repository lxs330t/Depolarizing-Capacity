# tight m/n 第32轮：保留量子记忆的融合、多方向交互与真实散度

日期：2026-10-25。单向 LOCC，完整 singlet，实际独立退极化噪声。所有熵、相对熵使用 log₂；BKM 使用自然对数时标明 ln2。

**结论状态：原 tight m/n、原 G_n 与相干信息 Gamma_n 的有效联合收益尾界仍未闭合；没有新增原操作率的认证数值上下界。** 本轮证明了保留任意有限量子旁观信道的 Ic 完整融合定理及 O(n^(-1/2)) 融合尾；据此闭合有限块信道容量上界对原目标率的合法转移。同时把多方向响应写成同一个实际错误记录态的条件相关差，并识别输入响应与噪声响应之间尚缺的关系。

另得到满 Choi 实际补信道的相对算子 *-嵌入、最大 f-散度精确保留，以及参考态模兼容性的严格分类。这解释了精确表示本身为何不能替代 Umegaki 信息支付。所有主要新证明经本轮内部交叉核查，未经过外部同行评审或形式化验证，不声称文献优先权。

## 1. 原对象与本轮主目标

固定任意 0<p<1/4，

\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\qquad \lambda=1-4p/3.
\tag{1.1}
\]

对偶数 n，令 A_n=Inv_SU(2)((C²)^⊗n)，V_n 为完整等距嵌入，d_n=dim A_n，

\[
d_n=\frac1{n/2+1}\binom n{n/2},\quad
K_n=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n},\quad
\mathcal E_n=K_n^c.
\tag{1.2}
\]

保持实际全浴、全重数和完整纯化参考 R。定义

\[
c_n=\max_\rho I_c(K_n,\rho),\qquad
c_{n,n}=\max_{\tau\in\mathcal S(A_n\otimes A_n)}I_c(K_n\otimes K_n,\tau),
\]
\[
\Gamma_n=c_{n,n}-2c_n\ge0,\qquad f_n^c=c_{2n}-c_{n,n}\ge0.
\tag{1.3}
\]

原辅助得分 t=2Ic−S 的最大值记 a_n。沿用此前操作归约 R=lim a_n/n=Q(Np)，以及第31轮已证

\[
\frac{a_{kn}}{kn}\ge\frac{c_n}{n}-\frac{15}{\sqrt k}-\frac1{kn}.
\tag{1.4}
\]

这些前置操作归约未在本轮从原始噪声 EPR 任务重新全部审定。因为 a_n≤c_n≤nR，有 c_n/n→R。于是本轮只需寻找有效相干信息 converse，不能未经证明给 c 近最优态套用旧 t 近最优态的小泄漏性质。

对固定联合 tau，kappa_i=c_n−Ic(K_n,tau_i)，直接展开得

\[
\boxed{\gamma_n(\tau):=I_c(K_n\otimes K_n,\tau)-2c_n
=I(E_1:E_2)-I(B_1:B_2)-\kappa_1-\kappa_2.}
\tag{1.5}
\]

这才是本轮多方向支付的目标，而不是某个单独相关量。

## 2. 主要新定理：任意旁观信道下的完整融合

令 L:S→B_S 为任意有限维实际信道，定义

\[
C_m(L)=\max_{\rho\in\mathcal S(A_m\otimes S)}I_c(K_m\otimes L,\rho),
\]
\[
C_{n,n}(L)=\max_{\rho\in\mathcal S(A_n\otimes A_n\otimes S)}I_c(K_n\otimes K_n\otimes L,\rho).
\tag{2.1}
\]

全部参考和 L 的完整环境保留。取

\[
\mu_n=\frac{3n^2}{4(2n-1)},\qquad r_n=\sum_{j=0}^{n/2}(2j+1)^2,
\]
\[
F_n=64\sqrt{\mu_n}+2\log_2r_n+\log_2(n/2+1)+2\log_2(n+1).
\tag{2.2}
\]

则对所有偶数 n≥2、所有上述有限 L，

\[
\boxed{0\le C_{2n}(L)-C_{n,n}(L)\le F_n.}
\tag{2.3}
\]

常数不依赖 L 的维数或状态。完整证明与全部辅助引理见 agents/fusion.md A2–A7，以下给出证明链。

**载体补全。** 若纯 psi_RXT 满足 psi_RT=psi_R⊗pi_T、dim T=r，旧输入 psi_X 的参考为 RT，新输入 psi_XT 的参考为 R，则对 X、T 上的任意实际信道 N、M，

\[
I_c(N\otimes M,\psi_{XT})-I_c(N,\psi_X)
=-\log_2r+I(T:E_X)+\mathcal D_T\ge-\log_2r,
\tag{2.4}
\]

其中 D_T=I(R:E_XT)−I(R:E_XE_T)≥0 是 T→E_T 数据处理。由 Ic=S(input)−I(reference:environment) 和 I(R:T)=0 逐项展开即可。用 2j 个新增实际有噪 spins 的自旋 j 载体将旧 V_j 组成 singlet，单块成本 log(2j+1)。

**统一长度 reduction。** 对任意有限 L，

\[
\boxed{0\le C_m(L)-C_{m-2}(L)\le32.}
\tag{2.5}
\]

补纯 singlet 对给下界。上界取根优化输入，丢弃两位 Bob 输出损失≤4；约化输入 X 的完整参考须由 R 换成 RC，再付 S(C)。只出现 j=0,1 分支。相干信息混合差 chi_B−chi_E≤h2(q0)，j1 分支以 (2.4) 补回 m spins，得

\[
q_0[C_m(L)-C_{m-2}(L)]\le4+2S(C)\le8.
\]

总自旋0给平均 pair singlet 概率 E q0=1/4+3/[4(m−1)]≥1/4。实际置换协变可选 q0≥1/4 的 pair，因此得到32。所有熵价格与 L 维数无关。两边各补 2j 后回到 n，成本64j。

**平均边界自旋。** 对任意 2n-spin singlet 与旁观纠缠，均匀选 n 个物理位置，J_half² 的平均由 pair inclusion 给

\[
\mathbb E J_{\rm half}^2
=\frac{3n}{4}-\frac{3n(n-1)}{4(2n-1)}=\mu_n.
\tag{2.6}
\]

选一实际置换使该期望不超过 mu_n，故真实分支分布满足 E j≤sqrt(mu_n)。

**只 twirl 一半，保留全部 j。** n-spin 整体 SU(2) 转动的算子线性空间维数 r_n；其随机酉 twirl 的 Choi 位于 Hermitian 维数≤r_n² 的空间。Carathéodory 给至多 r_n² 个实际转动实现同一 twirl。每支物理整体转动保持根 Ic，混合后 Ic 至多下降 H(label)≤2log r_n。中间比较态可暂时不在全局 singlet；这不增加原合法输入域，随后必须完成载体补全。

全局 singlet 的 Schur 形式使一次半块 twirl 后得到全部分支

\[
\bigoplus_j q_j\,\tau_{M_j^AM_j^BS}\otimes\pi_{V_j^A}\otimes\pi_{V_j^B}.
\]

以混合不等式付 H(j)≤log(n/2+1)。每支两载体补全成本≤2log(n+1)，再付64j回到合法 A_n⊗A_n。按 q_j 平均，不丢弃任何分支，不作后选择，不使用依赖旁观维数的连续性。结合 (2.6) 得 (2.3)。下界由合法子空间包含直接成立。

由于 r_n≤(n+1)^3，且 n≥2 时 64sqrt(mu_n)≤32sqrt(2n)，

\[
F_n\le32\sqrt{2n}+9\log_2(n+1).
\tag{2.7}
\]

因此完整融合尾已经得到显式控制：

\[
\boxed{T_f^c(n):=\sum_{j\ge0}\frac{f_{2^jn}^c}{2^{j+1}n}
\le E_F(n):=\frac{32(1+\sqrt2)}{\sqrt n}
+\frac{9[\log_2(n+1)+1]}n.}
\tag{2.8}
\]

这是融合 f_c 的尾，不是 Gamma 或 G 的尾。平方根来自平均实际边界自旋，而非数值拟合。

## 3. 全局上界的合法转移：闭合覆盖，尚未闭合趋紧性

用 (2.3) 逐次分裂长块，每次将其余实际块当作 L，即可递归得到

\[
c_{2^kn}\le\max_\rho I_c(K_n^{\otimes2^k},\rho)
+\sum_{j=0}^{k-1}2^{k-1-j}F_{2^jn}.
\tag{3.1}
\]

旁观一致性在这里不可缺；只有无旁观的 scalar fusion 不能直接递归。除以 2^k n 并取极限，结合 Q(K_n)/n≤Q(Np)=R，得

\[
\boxed{0\le R-\frac{Q(K_n)}n\le E_F(n).}
\tag{3.2}
\]

因此任何完整块信道量子容量上证书 U_n≥Q(K_n) 都合法给出

\[
\boxed{R\le\frac{U_n}n+E_F(n).}
\tag{3.3}
\]

接第31轮长度转换，

\[
\boxed{R-\frac{a_{kn}}{kn}
\le\frac{U_n-c_n}{n}+E_F(n)+\frac{15}{\sqrt k}+\frac1{kn}.}
\tag{3.4}
\]

有限 c_n 可用认证下值代替。关键限制是 U_n 必须上界完整 Q(K_n)，不能只上界单次 c_n。式 (3.2) 没有求出 Q(K_n)，它内部仍可有任意多次使用的联合优化。

现有 SDP、Rains 或旗标扩展族并不因此保证 (U_n−c_n)/n→0；这仍须新定理。一个只对有限 K_n 给出的上界在没有融合支付前不能直接上界原 R：p=0 时 log d_n/n<1=R 已给反事实检查。

另一方面，精确望远镜仍为

\[
\boxed{R-\frac{c_n}n=T_f^c(n)+T_\Gamma(n),\qquad
T_\Gamma(n)=\sum_{j\ge0}\frac{\Gamma_{2^jn}}{2^{j+1}n}.}
\tag{3.5}
\]

前项已显式闭合，后项尚无有效消失界。

## 4. 多方向响应的真实共同对象：同一个错误记录态

固定任意输入及完整参考。取 m 组独立追加 Pauli 随机酉噪声，标签 Z_1,...,Z_m，全部施加后的输出为 B_final。Pauli 共轭作为 superoperator 相互对易；已知某标签时可用 Bob 条件酉撤销对应噪声。由一个共同最终 CQ 态，所有子集 S 的剖面满足

\[
\boxed{I_c(K_S,\rho)=-S(R\mid B_{\rm final}Z_{S^c}).}
\tag{4.1}
\]

保留旗标用于熵恒等式，没有作为免费通信资源。全部高阶有限差是同一状态条件熵的 Möbius 交互项，不需要虚构一个共同标量正核。

两个方向的有限混合差精确为

\[
\boxed{\Delta I_c:=I_{00}-I_{10}-I_{01}+I_{11}
=I(Z:W\mid RB')-I(Z:W\mid B').}
\tag{4.2}
\]

证明是 I(R:Z|B'W)−I(R:Z|B') 的链式改写；条件W时的可逆操作给另一剖面。两项各在[0,min(HZ,HW)]，故 |Delta|≤min(HZ,HW)。这是有符号的后验错误相关差。

不能由方向对易推出固定符号。方法范围例：输入 rho=(|00><00|+|11><11|)/2，保留完整 GHZ 纯化。两个独立 bitflip 概率 x,y，e=x+y−2xy，直接计算四角熵给

\[
\Delta_X=h_2(e)-h_2(x)-h_2(y)<0,
\qquad \Delta_Z=-\Delta_X>0
\tag{4.3}
\]

（0<x,y<1/2）。误差在不同位置严格对易，输入和参考相同；可张量重复得到广延例。这不是原正 p singlet 像的反例。

把两个方向扩为两个完整块的实际 Pauli 标签 P1,P2，从干净联合输入开始，四角 Ic 分别为 S(R)、S(R|E1)、S(R|E2)、S(R|E1E2)。于是

\[
\boxed{I(E_1:E_2)-I(E_1:E_2\mid R)
=I(P_1:P_2\mid RB)-I(P_1:P_2\mid B).}
\tag{4.4}
\]

因此完整 bath 相关还含量子残余 I(E1:E2|R)。测量后的 Pauli 记录交互不能直接替代未测量环境相关；即使全部 classical flags 已精确处理，仍需控制该残余与局部亏损的共同关系。

## 5. 多方向 BKM：噪声方向与输入方向不能混同

对同一实际参考态 sigma_RB、beta=TrR sigma 和 Hermitian 切向量 X_i，在共同支持上定义自然对数 BKM 双线性型

\[
\mathcal Q_\omega(X,Y)=\int_0^\infty\operatorname{Re}\operatorname{Tr}[X(\omega+sI)^{-1}Y(\omega+sI)^{-1}]ds.
\]

它给出

\[
M_{ij}=\mathcal Q_\sigma(X_i,X_j)-\mathcal Q_\beta(\operatorname{Tr}_RX_i,\operatorname{Tr}_RX_j),\qquad M\succeq0.
\tag{5.1}
\]

证明对每个实线性组合应用完整数据处理；这不是逐元非负。实际乘积噪声还含第二导数：

\[
\partial_{ij}I_c=\frac{M_{ij}}{\ln2}
+\operatorname{Tr}[(\partial_{ij}\sigma)(\log_2\sigma-I_R\otimes\log_2\beta)].
\tag{5.2}
\]

令 T_j 是第j物理 qubit replacer，L_j=sum_a(AdPauli_ja−id)=−4(id−T_j)，lambda_j=1−4p_j/3，则

\[
\partial_j\sigma=\frac{L_j\sigma}{3\lambda_j},\qquad
\partial_{ij}\sigma=\frac{L_iL_j\sigma}{9\lambda_i\lambda_j}\quad(i\ne j),\qquad
\partial_{jj}\sigma=0.
\tag{5.3}
\]

最后一式由 L_j²=−4L_j 与 lambda导数抵消，符合每个 p_j 的仿射性。交叉项是实际 double-centered 条件期望项，不能删去。

而改变输入 rho 的 Ic 曲率为

\[
\frac1{\ln2}\left[\mathcal Q_{\mathcal E\rho}(\mathcal E X)-\mathcal Q_{K\rho}(KX)\right],
\tag{5.4}
\]

一般有符号，不是 (5.1) 的正 Gram。原 converse 正需要它与 (5.1)–(5.3) 的实际共同关系；只把 noise Gram 写得更精确不能自动推进输入优化。

## 6. 固定参考与有限局部支付：不含精确优化器 oracle

完整 A_n 上的置换表示不可约，K、E 都实际协变。于是 K†logKpi 与 E†logEpi 在输入上是标量，故

\[
\boxed{I_c(K,\rho)-I_c(K,\pi_n)
=D(\mathcal E\rho\Vert\mathcal E\pi_n)-D(K\rho\Vert K\pi_n).}
\tag{6.1}
\]

线性项因协变和 Schur 引理消失。这保留全部优化，没有断言 pi_n 是真优化器。等价地，对置换轨道 ensemble，增益为 chi_E−chi_B；免费 twirl 恰会漏掉这笔差。

也可使用与 tau 对应的平滑实际环境参考 eta=(E⊗E)[(1−nu)tau+nu*pi⊗pi]，eta_i为边缘，b_nu=−log₂(1−nu)。任取明确合法局部比较态 omega_i（不要求精确代理最优），定义

\[
F_i(\rho)=S(K\rho)+\operatorname{Tr}\mathcal E\rho\log_2\eta_i,\quad
\beta_i=K\omega_i,\quad H_i=\mathcal E^\dagger\log_2\eta_i,
\]
\[
B_i=\lambda_{\max}(H_i-K^\dagger\log_2\beta_i),\quad
Z_i=B_iI-H_i+K^\dagger\log_2\beta_i\succeq0,\quad
\epsilon_i=B_i-F_i(\omega_i)\ge0.
\tag{6.2}
\]

令 C_eta=(E⊗E)†[log eta−log(eta1⊗eta2)]、Zhat=Z1⊗I+I⊗Z2。逐项相对熵展开给

\[
\boxed{\begin{aligned}
\gamma_n(\tau)\le{}&b_\nu+\epsilon_1+\epsilon_2
+\operatorname{Tr}\tau(\mathcal C_\eta-\widehat Z)\\
&-D(Q\tau\Vert\beta_1\otimes\beta_2)
-\sum_iD(\mathcal E\omega_i\Vert\eta_i).
\end{aligned}}
\tag{6.3}
\]

证明用 F_i(rho)=B_i−Tr rho Z_i−D(Krho||beta_i)，以及 Ic(K,omega_i)=F_i(omega_i)+D(Eomega_i||eta_i)；联合真实Ic与代理差≤b_nu。最后 c_n≥Ic(K,omega_i)。纯输入 fallback 可以选，但其 epsilon 必须支付，不能免费把负代理解换掉而省略差额。

精确凹代理最优时 epsilon=0；任意有限比较也有完整证书。式 (6.3) 仍等价于用这些局部比较态检验联合值，再加平滑松弛。尚无对其右侧的有效统一上界，不把这个改写当作闭合。

## 7. 相对算子结构：精确嵌入尚不意味着真实信息收缩

完整独立证明见 root/gram.md。实际 K_n 的未归一化 Choi 严格正。固定 Kraus 矩阵 A_e[b,i]，令 L_e,(b,i)=A_e[b,i]，则

\[
\boxed{\mathcal E\rho=L(I_B\otimes\rho)L^\dagger,\qquad
\operatorname{Tr}_BL^\dagger L=I_A.}
\tag{7.1}
\]

无输入转置。最小浴中 L 可逆，物理浴中满列秩，因此 rank Eρ=d_B rankρ，且精确保留支持包含。对忠实 sigma，令 eta_sigma=E sigma、U_sigma=eta_sigma^(-1/2)L(I_B⊗sqrt(sigma))，则

\[
\boxed{\eta_\sigma^{-1/2}\mathcal E\rho\eta_\sigma^{-1/2}
=U_\sigma(I_B\otimes\sigma^{-1/2}\rho\sigma^{-1/2})U_\sigma^\dagger.}
\tag{7.2}
\]

U_sigma在最小浴为 unitary，非最小浴为固定range上的isometry。故固定参考的相对逻辑算子构成精确 *-嵌入。最大 f-散度

\[
\widehat D_f(\rho\Vert\sigma)=\operatorname{Tr}\sigma f(\sigma^{-1/2}\rho\sigma^{-1/2})
\]

由函数演算和 Tr_B L†L=I 给

\[
\boxed{\widehat D_f(\mathcal E\rho\Vert\mathcal E\sigma)=\widehat D_f(\rho\Vert\sigma),\qquad
D_{\max}(\mathcal E\rho\Vert\mathcal E\sigma)=D_{\max}(\rho\Vert\sigma).}
\tag{7.3}
\]

它甚至保留任意量子记忆的放大。取 f=xlog₂x 即 BS 散度。实际 Umegaki 散度没有这个等号；在 sigma=pi 时

\[
D(\rho\Vert\pi)-D(\mathcal E\rho\Vert\mathcal E\pi)
=\widehat D(\mathcal E\rho\Vert\mathcal E\pi)-D(\mathcal E\rho\Vert\mathcal E\pi).
\tag{7.4}
\]

因此用 BS/Dmax 替换环境 Umegaki 后，会遗漏环境信息流的一部分，不能凭其可处理性宣称实际支付已经得到控制。Bob项仍依赖噪声。

更严格地，写 G=L†L、L=UG^(1/2)，环境参考 eta_pi=UGU†/d，相对逻辑代数 A_pi=U(I_B⊗M_A)U†。证明了精确分类：

\[
\boxed{\eta_\pi^{it}\mathscr A_\pi\eta_\pi^{-it}=\mathscr A_\pi\ \forall t
\quad\Longleftrightarrow\quad K\text{ 是 replacer}.}
\tag{7.5}
\]

证明微分后 ad(logG) 保持 I_B⊗M_A，有限矩阵代数导子为inner，得 logG=H_B⊗I+I⊗H_A；Tr_B G=I 强迫 e^HA scalar，故Choi为product，等价replacer。还自证了 onto该代数的态保持双模条件期望同样只可能replacer，不需未经证明调用模理论。

实际 n≥4、lambda>0 的 Kn非replacer（Np^n线性可逆且输入维数>1），故该精确模兼容性不成立。n2输入一维为平凡例外。这不排除新的近似模控制；但误差及块长尺度必须真正证明。

## 8. 实际范围障碍：为什么普适少噪声与代理全局化不可直接使用

Gram 正规形给环境合法过滤恢复：alpha=d_B lambda_min(Choi_K)≤1，以成功概率 alpha 精确输出输入rho，否则输出擦除旗标。实际 alpha≥(4p/3)^n，因此

\[
D(\mathcal E\rho\Vert\mathcal E\sigma)\ge\alpha D(\rho\Vert\sigma).
\tag{8.1}
\]

它是指数弱的真实信息下界，不是有效联合收益尾部。

选正交纯 psi,phi，sigma_nu=(1−nu)psi+nu*pi、rho=phi，环境DE≥alpha log(d/nu)→infty，而实际 Bob输出≥muI、mu=(2p/3)^n，所以 DB≤log(1/mu)有限。于是全输入的 DE≤C DB 对任何有限C都不成立；不能采用普适 less-noisy 比较。即便把 rho 固定平滑为忠实态，发散仍存在。

开秩混合时 Bob熵无epsilon log首项，环境因支持打开有正首项，故Ic有负的epsilon log首项。两纯态Ic均0，因此实际n≥4,p>0输入Ic不凹；不能套用需要concavity/less-noisy的全局优化定理。

还给出实际全秩次优固定点：eta_pi=Epi下 E†logeta_pi为scalar，F_pi仅差S(Krho)，置换twirl与K单射使唯一凹代理优化器为pi。实际Pauli浴对角恒为w，因此

\[
I_c(K_n,\rho)=n[1-h_4(p)]+D(\mathcal E\rho\Vert w_p^{\otimes n})-D(K_n\rho\Vert I/2^n),
\tag{8.2}
\]

并由DPI得 |Ic(K,pi)−n(1−h4)|≤n−log d_n=Ologn。对任意固定h4(p)>1的大n，Icpi<0而pureIc0，所以该唯一凹内层解严格次优。不是p=1/5数值判据，也没有声称该区容量为正。

外层代理sup/inf免费交换精确变成Holevo输出信息半径 chi(K)，不是所需趋紧quantum converse；一般擦除信道的chi−c可广延。相关补信道权重与实际输入像约束仍须保留。

## 9. 文献使用、验证及准确剩余问题

本轮从容量、算子代数、信息几何、条件熵、非凸优化、对称性和最大f散度等方向检索，主要精读范围列于各agent报告。不声称重新全文覆盖今年全部arXiv。

| 一手来源 | 使用或排除的准确条件 |
|---|---|
| Khanian–Leung–Smith, 2610.02176v1, §II–IV | 其capacity限制要求全输入密度矩阵全S_n不变；在不可约singlet只剩pi，不能免费twirl任意码 |
| Gao–Zhao, 2608.19685v1, §2–3 | 正relativeentropy收缩/complete放大和条件期望条件；不能直接减成signed input或多方向上界 |
| Buscemi, 2610.29696v2, §2–4 | 共同参考下spectral/Jensen和标准、最大散度区别；不借其定义消除实际Umegaki差 |
| Matsumoto, 1311.4722v4 | 最大f散度标准来源；root只核查摘要范围，Gram保持证明独立自证 |
| Hayashi等, 1905.01286v4, §VI | BA全局CI结论需要less-noisy条件，已由实际rank结构排除普适套用 |
| 2610.04023v1，CB coherent-info定义 | 无约束conditioning可借E-R纠缠把值抬到log输入维数，不等于本c |
| 2509.15106，amortization相关量 | unstabilized不同输入散度差不等于本题带完整量子旁观的净支付 |

内部E审核了context融合、递归上证书转移、多方向旗标、anchor有限dual gap、Gram/maximalf及模分类，A/B/C/D互核相关关键式。所有证明尚未经外部同行评审。

仅一个固定实际K4、p=.137、固定输入和两方向的双精度身份检查：BS保持残差约3.61e−16、Dmax保持约3.09e−14、相对算子嵌入约1.08e−14；finite cross约−0.00273694，两个CMI之差恒等式残差约4.44e−16；显式比较态dual gap约0.08948、相对熵代理恒等式残差约6.15e−14。代码和原始结果在verification/。不是区间证明、优化扫描或操作率证书。

当前主要缺口可以准确写为：

1. 构造 U_n≥Q(K_n)，并证明(U_n−c_n)/n具有有效消失控制；或
2. 直接给Gamma的有效可累计上界；或
3. 证明actual多方向posterior错误相关与未测量bath量子残余、局部信用之间的新比较，足以导出前两者之一。

融合尾f_c、单方向形状、精确算子嵌入和有限代理对偶都已提供接口，但不证明上述比较。禁止以未知未来tail定义势函数，以o(n)替代可求和模数，或把不同散度/不同参考/不同优化器的数据处理混在一起。

**本轮闭合了全量子记忆下的融合及有限块converse覆盖；多方向的真正有符号交互已识别。最终tight率仍缺真实净支付或趋紧全局上证书。**
