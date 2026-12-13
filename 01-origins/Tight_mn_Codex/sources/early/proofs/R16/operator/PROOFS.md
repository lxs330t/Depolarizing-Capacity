# B：真实 singlet 权重、跨块熵流与完全指数

本分支不证明最终 tight rate 或有效 fusion 尾。结论分为：已有表示结构的严格延伸、此次独立导出的恒等式／有限块界、以及仍未闭合的桥梁。所有 log 为 base 2。n 为正偶数，0<p<1/4；若扩展到 0<p<3/4 会另行说明。完整参考、完整 singlet 空间与真实完整互补始终保留。没有优先权主张。

## O1. 真实噪声窗口 slack 的跨块超可加性

物理信道为 N_p=(1-p)id+(p/3)sum_a Ad_sigma_a，A_n=M_(n,0)，K_p=N_p^tensor n Ad_V。暂取任意 tau_12 on A_n tensor A_n，其边缘为 tau_i。用相同物理最大混合参考 upsilon=I/2^n 定义
\[
D_B^i(u)=D(K_u(\tau_i)\Vert\upsilon),\quad
D_E^i(u)=D(K_u^c(\tau_i)\Vert\zeta_u),\quad
\zeta_u=\operatorname{diag}(w_u^{\otimes n}).
\]
joint 版本用参考 upsilon tensor upsilon 和 zeta_u tensor zeta_u。令
\[
\chi_u=I(B_1(u):B_2(u)),\qquad z_u=I(E_1(u):E_2(u)).
\]
**恒等式。** 对 u<=v，
\[
\begin{aligned}
D_B^{12}(u)&=D_B^1(u)+D_B^2(u)+\chi_u,\\
D_E^{12}(u)&=D_E^1(u)+D_E^2(u)+z_u.
\end{aligned}\tag{O1}
\]
证明：对任意 rho_XY 与产品 sigma_X tensor sigma_Y，直接展开对数：
\[
D(\rho_{XY}\Vert\sigma_X\otimes\sigma_Y)
=D(\rho_X\Vert\sigma_X)+D(\rho_Y\Vert\sigma_Y)+I(X:Y)_\rho.
\]
当参考奇异时限制于共同支撑；本节 p>0 时 Pauli 参考全秩，故无需额外假设。

定义实际窗口 slack
\[
\mathfrak D^i_{u,v}=D_E^i(v)-D_E^i(u)+D_B^i(u)-D_B^i(v),
\]
则
\[
\boxed{\mathfrak D^{12}_{u,v}-\mathfrak D^1_{u,v}-\mathfrak D^2_{u,v}
=(z_v-z_u)+(\chi_u-\chi_v)=:\Gamma_{u,v}\ge0.}\tag{O2}
\]
非负性的证明使用真实可降级关系，而非将两个未知符号项相减。Bob 增噪是局部 CPTP 后处理，所以 chi_v<=chi_u。若 v>=u，串接 Stinespring 可取 E_v 包含早期环境 E_u；规范互补与串接互补只差支撑上的等距嵌入，故存在真实 CPTP map E_v->E_u。因此 z_v>=z_u。跨块两侧分别应用这些局部处理即可。

适用范围：任意混态、任意跨块纠缠、所有 n；本结论本身不使用 singlet，仅在本项目实际域上应用。它准确表明输入相关不会减少这项窗口可区分性耗散。

## O2. 对偶窗口中的两个非负缺陷与留下的共同部分

置 q=f(p)=[3-2p-2sqrt(3p(1-p))]/4。Round15 已验证实际 Bell 环境的 CPTP 边缘满足 Tr_F K_p^c=K_q，且 f(q)=p。于是
\[
H_p:=z_p-\chi_q\ge0,\qquad H_q:=z_q-\chi_p\ge0.\tag{O3}
\]
这两个量都有逐项非负的 CMI 展开。写 E_i=X_iF_i，X_i 对应 Bob(q)；链式法则给
\[
\begin{aligned}
H_p&=I(X_1F_1:X_2F_2)-I(X_1:X_2)\\
&=I(F_1:X_2\mid X_1)+I(X_1:F_2\mid X_2)
+I(F_1:F_2\mid X_1X_2).
\end{aligned}\tag{O4}
\]
右侧三项都由 SSA 非负；不存在对量子条件系统作经典化。H_q 同理，采用 q 的实际 Bell 环境。

对每个输入用 C_p=-I_c(p)-I_c(q)，得到
\[
\boxed{C_p(\tau_1)+C_p(\tau_2)-C_p^{12}(\tau_{12})=H_p+H_q.}\tag{O5}
\]
证明：I_c^{12}(u)-I_c^1(u)-I_c^2(u)=z_u-chi_u。两参数 u=p,q 相加并取负号即可。

若记 c=I(A_1:A_2)，则 score interaction 为
\[
\Xi_p=c-2\chi_p+2z_p
=c-\Gamma_{p,q}+H_p+H_q.\tag{O6}
\]
置 x=z_q-z_p>=0,y=chi_p-chi_q>=0，则
\[
\Gamma=x+y,\quad H_q-H_p=x-y,
\quad\boxed{\Gamma\ge|H_q-H_p|}.\tag{O7}
\]
因此
\[
\Xi_p\le c+2\min(H_p,H_q).\tag{O8}
\]
O8 是正确但不足以闭合的上界。非负耗散能够控制两个缺陷的差，尚不能控制它们共同较大的部分。特别地，联合近最优时 C_p^{12}=o(n) 并不推出边缘 C_p(tau_i)=o(n)；O5 定位了其差额。任何以边缘 C_p=o(n) 为起点的证明都需要额外论证。

## O3. 实际 iid singlet 信道的完整 spin-branch 结构

本节重建 Round14 的 fixed-weight 结构并直接用于实际 iid 信道；不引入可免费获得的误差权重旗标。

Bob 的 Schur 分解是
\[
Q^n=\bigoplus_{j=0}^{n/2}\mathcal H_j\otimes M_{n,j},\quad d_j=2j+1.
\]
规范 Pauli Stinespring W_p 在集体 SU(2) 下 intertwine。完整环境因此可分解为
\[
E_p\cong\bigoplus_j\mathcal H_j^*\otimes N_{n,p,j},
\qquad
W_p=\bigoplus_j|\Omega_j\rangle\otimes T'_j.
\tag{O9}
\]
Omega_j 是载体的归一化唯一 singlet，所有环境重数均在 N_(n,p,j) 中，不能被替换成只含 j 的经典态。

由于 iid Pauli 权重在物理置换下不变，T'_j dagger T'_j 与输入 A_n 的不可约 S_n 作用对易。因此
\[
T_j'^\dagger T_j'=\gamma_j(p)I_{A_n},\quad
\gamma_j\ge0,\quad\sum_j\gamma_j=1.\tag{O10}
\]
对于 gamma_j>0，令 T_j=T'_j/sqrt(gamma_j)，定义互补 multiplicity channels
\[
\Phi_j=\operatorname{Tr}_{N_j}\operatorname{Ad}_{T_j},\qquad
\Psi_j=\operatorname{Tr}_{M_{n,j}}\operatorname{Ad}_{T_j}.
\]
则对任意 rho_RA（混态也可）完整输出精确为
\[
\omega_{RB}=\bigoplus_j\gamma_j\frac{I_{\mathcal H_j}}{d_j}\otimes(\mathrm{id}_R\otimes\Phi_j)(\rho),
\]
\[
\omega_{RE}=\bigoplus_j\gamma_j\frac{I_{\mathcal H_j^*}}{d_j}\otimes(\mathrm{id}_R\otimes\Psi_j)(\rho).
\tag{O11}
\]
追踪 B 时不同 j 块正交而消除环境 j 交叉项；追踪 E 同理。载体边缘是 I/d_j。由于各归一化分支均 CPTP，spin 旗标与所有外部参考精确独立。

两块输入即使纠缠，其旗标概率仍精确为 gamma_j(p)gamma_k(p)，且 J_1 与整块 B_2、E_2 的边缘分别独立。直接展开 direct-sum 熵可得
\[
\boxed{\chi_p=\sum_{j,k}\gamma_j\gamma_k
I(M_1:M_2)_{(\Phi_j\otimes\Phi_k)(\tau_{12})},}\tag{O12}
\]
\[
\boxed{z_p=\sum_{j,k}\gamma_j\gamma_k
I(N_1:N_2)_{(\Psi_j\otimes\Psi_k)(\tau_{12})}.}\tag{O13}
\]
证明中 marginals 满足 sum_k gamma_k S(Phi_j(tau_1))=S(Phi_j(tau_1))，旗标和载体熵在互信息中逐项抵消。完整参考的 I(R:B)、I(R:E) 也分别为对应分支互信息的平均，且 t_K=sum_j gamma_j t_Phi_j。

研究含义：O6--O8 中真正尚难控制的相关在非交换重数内，不可能仅通过更精确的 spin 旗标概率解决。O12/O13 不允许对每个分支独立选择输入；同一个 tau 必须同时实现全部分支。

## O4. 两种群平均的完全指数差异

**自包含一般引理。** 对 Hilbert 空间 direct sum_j H_j tensor M_j，定义
\[
\mathcal E(X)=\bigoplus_j\frac{I_{H_j}}{d_j}\otimes\operatorname{Tr}_{H_j}(P_jXP_j).
\]
则对任意参考 R 及任意 rho_RQ，
\[
\rho\preceq C(\mathrm{id}_R\otimes\mathcal E)(\rho),
\quad C=\sum_jd_j^2.\tag{O14}
\]
常数 C 最优，且
\[
\sup_{R,\rho}D(\rho\Vert\mathrm{id}\otimes\mathcal E(\rho))=\log C.\tag{O15}
\]
证明上界：只需纯态 |psi>=sum_j|psi_j>。在单个 j，按 H_j:RM_j Schmidt 分解，Schmidt rank<=d_j，故
\[
|\psi_j\rangle\langle\psi_j|
\preceq d_j I_{H_j}\otimes\operatorname{Tr}_{H_j}|\psi_j\rangle\langle\psi_j|
=d_j^2\mathcal E_j(|\psi_j\rangle\langle\psi_j|).
\]
对任意 x=sum_jx_j，用加权 Cauchy--Schwarz，
\[
|\langle x|\psi\rangle|^2
\le(\sum_jd_j^2)\sum_j |\langle x_j|\psi_j\rangle|^2/d_j^2
\le C\langle x|(\mathrm{id}\otimes\mathcal E)(\psi)|x\rangle.
\]
混态由线性和凸组合得到。D<=D_max<=log C。

下界及饱和：为每个 j 选 M_j 中固定向量并取 R_j 与 H_j 最大纠缠，构造
\[
|\psi\rangle=\sum_j\sqrt{w_j}|\Phi_{d_j}\rangle_{R_jH_j}|m_j\rangle,
\quad w_j=d_j^2/C.
\]
rho=psi 纯态，E(rho) 的第 j 块为 w_j I_Rj/d_j tensor I_Hj/d_j tensor |m_j><m_j|，故
\[
D(\psi\Vert E\psi)=H(w)+2\sum_jw_j\log d_j=\log C.
\]
这同时证明完全正序常数的最优性。

应用一：SU(2) twirl 只平均载体，保留 M_(n,j)，有
\[
\boxed{C_{\rm SU(2)}(n)=\sum_j(2j+1)^2=\binom{n+3}{3}.}\tag{O16}
\]
应用二：S_n twirl 平均重数 M_(n,j)，保留载体 H_j，有
\[
\boxed{C_{S_n}(n)=\sum_jm_{n,j}^2=\operatorname{Cat}_n.}\tag{O17}
\]
后一重数恒等式也等于 SU(2) commutant 的维数。完整计算如下：令 b_r=binom(n,r)，在区间外 b_r=0，并置 d_r=b_r-b_(r-1)，r=0,...,n+1。对称性给 d_(n+1-r)=-d_r，所以 sum_j m_(n,j)^2 是 sum_(r=0)^(n+1) d_r^2 的一半。Vandermonde 给 sum b_r^2=binom(2n,n)、sum b_r b_(r-1)=binom(2n,n-1)，故
\[
\tfrac12\sum_{r=0}^{n+1}d_r^2
=\binom{2n}{n}-\binom{2n}{n-1}
=\frac1{n+1}\binom{2n}{n}=\operatorname{Cat}_n.
\]

这与 Gao--Rouze (2022), Eq.(14) 的 complete Pimsner--Popa index 一致，但上述证明独立给出本项目需要的全参考特例。特别在 singlet A_n 上，S_n twirl 就是完整逻辑替换，完全指数为 d_n^2，最大熵损失为 2log d_n=2n-O(log n)。因此只保留 carrier 的群表示近似不能无代价消去逻辑重数。另一方面，对 singlet 输入 SU(2) twirl 本来就不改变态，其多项式指数本身没有控制尚余的逻辑优化。

## O5. 用真实全局 Pauli aliases 改善完全正序下界

此节是对 Round14 全局 Pauli alias 恒等式的定量延伸。没有声称下面常数是 K_p 的最优 replacement 成分。

令 D=2^n。四个全局 Pauli 项组成 projective 群 G={I^n,X^n,Y^n,Z^n}。在完整 singlet 上，每个 G 元素只作用一个标量相位，因此同一 orbit O 的四个 Pauli word 在逻辑嵌入后作用相同的 isometry（差相位）。于是
\[
K_p=\sum_O q_O(p)\operatorname{Ad}_{P_O V},\quad
q_O=\sum_{P\in O}(1-p)^{N_I(P)}(p/3)^{n-N_I(P)}.
\tag{O18}
\]
乘全局 Pauli 依次将四种 letter 变成 identity，因此若 a=3(1-p)/p>1，
\[
q_O=(p/3)^n\sum_{a'=0}^3 a^{N_{a'}(P)},\qquad\sum_{a'}N_{a'}=n.
\tag{O19}
\]
在均匀 Pauli 权重下，同一 orbit 的系数是 4/D^2，且均匀 twirl 限制输入后正是完整物理替换 T_phys(X)=Tr(X)I_D/D。因此
\[
\boxed{K_p\succeq_{\rm CP}c_n(p)\mathcal T_{\rm phys},\quad
c_n(p)=\frac{D^2}{4}\min_O q_O(p).}\tag{O20}
\]
证明：逐 orbit 相减，所有 Kraus 系数 q_O-c_n 4/D^2 非负。

若两个 letter 计数 x>=y+2，将 (x,y) 改成 (x-1,y+1) 会令 sum a^N 减少，因为
\[
a^x+a^y-a^{x-1}-a^{y+1}=(a-1)(a^{x-1}-a^y)>0.
\]
故最小值在四计数尽量平衡处达到。写 n=4k+r，r=0 或2，则
\[
\boxed{c_n(p)=4^{n-1}(p/3)^n a^k[(4-r)+ra].}\tag{O21}
\]
特别当 4|n，
\[
\boxed{c_n(p)=[4(p/3)^{3/4}(1-p)^{1/4}]^n.}\tag{O22}
\]
相较于未使用 singlet 的原始下界 (4p/3)^n，改进因子在 r=0 时是 a^(n/4)>1。AM--GM 给 4(p/3)^(3/4)(1-p)^(1/4)<=1，等号仅在 p=3/4；本项目 0<p<1/4 时仍严格指数小。

O20 对任意参考成立，且给出
\[
I(R:B)_p\le(1-c_n)I(R:A),\qquad
\boxed{I(R:E)_p\ge2c_n S(\tau)}
\tag{O23}
\]
（后一式 R 纯化 tau）。第一式证明：把 K_p 写为 c_n T_phys+(1-c_n)Lambda，给混合分支一个输入独立经典旗标，使用 DPI 与参考互信息的 direct-sum 表达，得 I(R:B)<= (1-c_n)I(R:Lambda(A)) <=(1-c_n)I(R:A)。纯态互补给后一式。

等价的操作解释：在上述 channel mixture 的 Stinespring 中，替换分支的环境完整携带输入 A；环境可测量分支并在概率 c_n 下精确恢复 A，含完整参考。所有 Stinespring 仅在实际支撑上差等距嵌入，因此这是原真实环境上的合法 CPTNI 后处理，而非额外拥有 classical error label。无需声称该 herald 成功率最优。

O23 的一个严格有限块推论是：任意 rank>1 输入 S>0 都有严格正泄漏，因此全正噪声下不存在完整误差集上的非平凡 exact decoupling。它与渐近近最优 ell=o(n) 完全相容，且 c_n 指数小，尚不足以产生有效 fusion 尾。

## O6. 一个实际最大 spin 分支的显式概率

完整对称输出 j=n/2 的重数为一，因而该分支 Bob 是输入独立替换，环境完整携带逻辑输入。其概率可精确求出：
\[
\boxed{\gamma_{n/2}(p)=(n+1)[(1-2p/3)(2p/3)]^{n/2}.}\tag{O24}
\]
证明：Pi_sym=(n+1)int dg |g0>^(tensor n)<g0|^(tensor n)。对任意 singlet tau，输出亦集体 invariant，故
\[
\gamma_{n/2}=(n+1)\operatorname{Tr}[\tau\,N_p(|0\rangle\langle0|)^{\otimes n}].
\]
N_p(|0><0|)=diag(a_0,b_0)，a_0=1-2p/3,b_0=2p/3。singlet 支撑于总 J_z=0，每个 computational basis 分量正有 n/2 个零和一，所以该乘积对 singlet 子空间作用为 (a_0 b_0)^(n/2) I。得 O24。

因此另有 ell>=2 gamma_(n/2) S。此界也是指数小；有时弱于 O23。其意义是用全部实际 spin 分支而非粗 Kraus 支撑得到直接、全块长的完整参考恢复支。

## O7. 与主控最大点条件的接口及尚缺步骤

主控在本轮重新核对第十三轮的变分公式：若 tau 为 t_K 的精确最大点，在其支撑 P 内的任意 sigma 满足
\[
D(\sigma\Vert\tau)+2D(K^c\sigma\Vert K^c\tau)
\le2D(K\sigma\Vert K\tau).
\tag{O25}
\]
本分支没有独立承担主控的变分证明；其数学接口在此明确。由 DPI，立即有
\[
D_E\le\tfrac12D_A,\qquad D_B\ge\tfrac12D_A+D_E.
\tag{O26}
\]
对于每个 traceless Hermitian supported tangent X，实际补道的方向矩阵为
\[
[K_p^c(X)]_{PQ}=\sqrt{w_Pw_Q}\operatorname{Tr}[X V^\dagger Q^\dagger P V].
\tag{O27}
\]
若 Omega_rho(Y)=int_0^1 rho^s Y rho^(1-s) ds，则 BKM 条件是
\[
2\langle KX,\Omega_B^{-1}KX\rangle
-2\langle K^cX,\Omega_E^{-1}K^cX\rangle
\ge\langle X,\Omega_\tau^{-1}X\rangle.
\tag{O28}
\]
此处 inverse 和 trace 都在相应固定支撑内。O27 保留所有实际权重和全部非交换压缩算子；它给了一个 Q-free 的完整高阶测试。要导出有效跨块比较，还须证明这个 weighted BKM 限制怎样约束 maximizing support 及其跨块条件相关。不能仅从熵率或 O28 直接宣布 rank 控制，也不能只保留低阶 Pauli 矩阵。

当前结论：O2/O5/O7 精确定位了有利共同部分；O12/O13 把它留在必须研究的重数通道；O16/O17 解释群平均常数的真实规模；O20--O24 给出利用 actual singlet 权重的显式严格有限块界。但尚未把 O25--O28 的最大点结构与 O6 的剩余共同缺陷接成次线性有效误差。本分支不声称最终 tight bound 闭合。

## O8. 真正的总 spin 闭合：autonomous birth--death chain 与量子重数传输

本节是比 O3 的静态表示更强的动态结论。仅微分 gamma_j(s) 的静态平均会出现未定号的 gamma'_j 项；下面用实际噪声 semigroup 给出精确的 transition instrument，并为合并历史支付显式非负 CMI。没有把逻辑重数经典化。

定义 physical SU(2)-invariant 输入的一般块
\[
\iota_j(X)=\frac{I_{H_j}}{d_j}\otimes X,
\qquad
\mathcal Q^h_{k\leftarrow j}(X)
=\operatorname{Tr}_{H_k}\bigl[\Pi_k\mathcal D_h^{\otimes n}(\iota_j(X))\Pi_k\bigr].
\tag{O29}
\]
这是 M_(n,j)->M_(n,k) 的 CP map。它的 trace effect 与 S_n 在 M_(n,j) 上的不可约表示对易：因为 Pi_k 与 physical permutations 对易，D_h^n 与它们协变，I_Hj/d_j 不变。Schur 引理给
\[
\operatorname{Tr}\mathcal Q^h_{k\leftarrow j}(X)
=\beta_{k|j}(h)\operatorname{Tr}X,
\quad \beta_{k|j}\ge0,\quad\sum_k\beta_{k|j}=1.
\tag{O30}
\]
故非零概率时
\[
\Lambda^h_{k\leftarrow j}:=\mathcal Q^h_{k\leftarrow j}/\beta_{k|j}(h)
\tag{O31}
\]
是归一化 CPTP map。分支概率与 X、其混合性及所有外部参考均无关。

由于 D_h^n 保持 SU(2)-invariant algebra，各 intermediate k 块恰有 I_Hk/d_k tensor Q_k 的形状。所以真正 semigroup composition 给出 quantum-instrument law
\[
\boxed{\mathcal Q^{h+t}_{l\leftarrow j}
=\sum_k\mathcal Q^h_{l\leftarrow k}\circ\mathcal Q^t_{k\leftarrow j}.}\tag{O32}
\]
取 trace，得到真正 autonomous stochastic semigroup
\[
\boxed{\beta(h+t)=\beta(h)\beta(t),\quad
\gamma_j(s)=\beta_{j|0}(s).}\tag{O33}
\]
这不是仅对 permutation-invariant 输入成立：sigma on M_(n,j) 可以是任意矩阵，与任意大参考纠缠。只有 SU(2) carrier 形状被平均；所有非交换逻辑重数均保留。

### O8a. 生成元的解析推导

设 m=n/2，总 spin j=0,...,m。噪声时间生成元为 L=sum_i(T_i-id)。一次 T_i 只改变一个 qubit，余下 n-1 个 spin 的 l 保持。角动量耦合只能有 l=j-1/2 或 j+1/2，并且 j'=l+-1/2，因此 spin chain 只允许相邻跳跃。

因为概率独立于重数输入，可以在 normalized isotypic state Pi_j/(d_j m_(n,j)) 上计算。对余下 n-1 系统的 spin l，其先验权重是
\[
\frac{m_{n-1,l}}{m_{n,j}},
\qquad m_{n,j}=m_{n-1,j-1/2}+m_{n-1,j+1/2}.
\tag{O34}
\]
在一个固定 l copy，partial trace of Pi_j 为 d_j I_l/d_l；所以 T_i 后 qubit 为 I_2/2，rest carrier 为 I_l/d_l。新耦合 spin j' 的概率精确为 d_(j')/(2d_l)。于是
\[
P^{(T_i)}_{j'|j}
=\sum_{l:\ j,j'\in\{l-1/2,l+1/2\}}
\frac{m_{n-1,l}}{m_{n,j}}\frac{2j'+1}{2(2l+1)}.
\tag{O35}
\]
所有 n 个 site 的贡献相同。故 offdiagonal rates 为
\[
\begin{aligned}
r_{j+1,j}
&=n\frac{m_{n-1,j+1/2}}{m_{n,j}}\frac{2j+3}{4(j+1)},\\
r_{j-1,j}
&=n\frac{m_{n-1,j-1/2}}{m_{n,j}}\frac{2j-1}{4j}\quad(j>0).
\end{aligned}\tag{O36}
\]
由 binomial multiplicity formula 得
\[
\frac{m_{n-1,j+1/2}}{m_{n,j}}
=\frac{2j+2}{2j+1}\frac{n/2-j}{n},
\quad
\frac{m_{n-1,j-1/2}}{m_{n,j}}
=\frac{2j}{2j+1}\frac{n/2+j+1}{n}.
\]
代入得到全 n 精确 rates：
\[
\boxed{r_{j+1,j}=\frac{(n/2-j)(2j+3)}{2(2j+1)},}\tag{O37}
\]
\[
\boxed{r_{j-1,j}=\frac{(n/2+j+1)(2j-1)}{2(2j+1)}\quad(j\ge1).}\tag{O38}
\]
边界 r_(-1,0)=r_(m+1,m)=0，r_jj=-(r_(j+1,j)+r_(j-1,j))。j=0 不能把 O38 的有理表达式直接外推；正确 r_(1,0)=3n/4。

stationary law 是
\[
\pi_j=\frac{(2j+1)m_{n,j}}{2^n},\quad
\pi_j r_{j+1,j}=\pi_{j+1}r_{j,j+1}.
\tag{O39}
\]
第一式来自 physical maximally mixed fixed point；第二式也可从 O36 的同一 shared l 直接验证，因此 chain reversible 且 irreducible。

### O8b. 精确二阶宏观量与作用域

对 j>0，
\[
r_++r_-=(n-1)/2,\quad
r_+-r_-=-j-1/2+\frac{n+1}{2j+1}.
\tag{O40}
\]
设 z(j)=j(j+1)，由 z(j+1)-z(j)=2(j+1)、z(j-1)-z(j)=-2j，O37/O38 给
\[
(\mathscr L z)(j)=-2z(j)+3n/2,
\tag{O41}
\]
边界 j=0 直接由 2r_(1,0)=3n/2 验证。初始 singlet z(0)=0，因此
\[
\boxed{\mathbb E_s[J(J+1)]=\frac{3n}{4}(1-e^{-2s}).}\tag{O42}
\]
这是真实全部输入都相同的宏观响应，非数值拟合。它确定总 spin 典型尺度为 sqrt(n)，但绝不确定重数上的参考互信息或目标 t。

## O9. 真实 transition instrument 的信息损失分解

令 C,Y 为任意量子系统。实际 singlet 输出可以写为
\[
\rho_{CYB}=\bigoplus_j\gamma_j\frac{I_{H_j}}{d_j}\otimes\rho^j_{CYM_j},
\quad \rho^j_{CY}=\rho_{CY}\text{ 对全部 }j.
\tag{O43}
\]
第二条是 normalized spin branch CPTP 的直接结果；例如 Y=另一块 Bob、C=完整 R 时成立。

对增量 h，暂在数学上保留旧旗标 J，新的旗标 K 与重数输出 M_K 由 O29--O31 产生：
\[
\sigma_{CYJKM_K}
=\sum_{j,k}\gamma_j\beta_{k|j}(h)|j,k\rangle\langle j,k|
\otimes(\mathrm{id}_{CY}\otimes\Lambda^h_{k\leftarrow j})(\rho^j).
\tag{O44}
\]
J,K 的联合概率与 CY 完全独立。忘掉旧 J、补上新的 carrier I_Hk/d_k 后就是实际 D_h^n(rho)，没有改动物理信道。对旗标 independent CY 的 direct-sum 信息公式给
\[
I(Y:B|C)_\rho=\sum_j\gamma_j I(Y:M_j|C)_{\rho^j},
\]
\[
I(Y:JKM_K|C)_\sigma
=\sum_{j,k}\gamma_j\beta_{k|j}I(Y:M_K|C)_{\Lambda_{k\leftarrow j}\rho^j}.
\]
再用 I(Y:JKM|C)-I(Y:KM|C)=I(Y:J|CKM)，精确得到
\[
\boxed{\begin{aligned}
I(Y:B_s|C)-I(Y:B_{s+h}|C)
={}&\sum_{j,k}\gamma_j\beta_{k|j}
\bigl[I(Y:M_j|C)_{\rho^j}
-I(Y:M_K|C)_{\Lambda_{k\leftarrow j}\rho^j}\bigr]\\
&+I(Y:J|CKM_K)_\sigma.
\end{aligned}}\tag{O45}
\]
所有右端项非负：每个 Lambda 是局部 CPTP，作用于 Y,C 之外；最后一项由 SSA。C 可以是完整大参考，无需与 Y 经典或可分。

O45 的物理含义是：真实增噪的跨块条件信息损失分为重数通道内部的不可恢复损失，以及合并不同旧 spin 历史后失去的信息。单独对 gamma_j 加导数的未定号项因此有了精确非负记账；不需要假设每个归一化 Phi_j(s) 自身为 semigroup。

该历史旗标只是计算辅助对象，不能作为原 LOCC 协议的免费资源。O45 是原信道信息差的恒等式，最后 CMI 完整支付忘掉它的代价。下一小节给出该经典历史项的显式对数界；有效局部重优化仍须控制 multiplicity channel 内部的量子条件相关。

### O9a. 一个完整有限增噪步骤只需支付显式对数历史成本

O45 的最后一项事实上有直接有效上界。设 sigma 的 classical J,K 联合分布为 gamma_j beta_(k|j)，则
\[
\boxed{0\le I(Y:J|CKM_K)_\sigma
\le H(J|K)_\sigma\le H(J)\le\log(n/2+1).}\tag{O46}
\]
证明：J 是 classical，故任意量子 Z 下 S(J|Z)>=0（cq Holevo 上界）。所以
\[
I(Y:J|CKM)=S(J|CKM)-S(J|YCKM)
\le S(J|CKM)\le S(J|K)=H(J|K),
\]
第二个不等式为 SSA。K 亦为 classical，故最后使用 classical entropy bound。

因此，对单个实际增噪步骤 s->s+h，无须逐步细化为指数大的条件态历史，就可得到
\[
\begin{aligned}
0\le{}&I(Y:B_s|C)-I(Y:B_{s+h}|C)\\
&-\sum_{j,k}\gamma_j\beta_{k|j}
\{I(Y:M_j|C)_{\rho^j}-I(Y:M_K|C)_{\Lambda\rho^j}\}
\le{}&H(J|K)\le\log(n/2+1).
\end{aligned}\tag{O47}
\]
这是一个显式、全参考、有限块的信息 reduction。它仍保留全部大的 quantum multiplicity register；不声称其中的量子损失可由 spin 随机过程计算。

对两块分别施行一个有限增噪步骤并保留各自旧旗标，可依次忘掉两个旧旗标。对 I(B_1:B_2|C) 的额外差额每次都是一个 classical-quantum CMI，分别不超过 H(J_1)、H(J_2)，总成本至多 2log(n/2+1)。这给出 cross-block 条件信息的相同有限误差 reduction。反复保留整个路径的成本不能自动以单步 O(log n) 代替；如要做多尺度累计，仍需控制步骤数和所有保留条件。

### O9b. 可以允许旧 spin 与外部量子条件系统相关

O45/O46 实际只要求初始 joint state 对 B 单独的 collective SU(2) 旋转不变，不必要求 O43 中各 rho_CY^j 相同。一般 invariant state 仍有
\[
\rho_{CYB}=\bigoplus_j\gamma_j I_{H_j}/d_j\otimes\rho^j_{CYM_j},
\]
但 CY 边缘可依赖 j。此时 direct-sum chain rule 给
\[
I(Y:B|C)=I(Y:J|C)+\sum_j\gamma_j I(Y:M_j|C)_{\rho^j}.
\]
transition beta_(k|j) 与 conditional quantum state 无关，故在 O44 的 sigma 中
\[
I(Y:K|CJ)=0,\quad I(Y:JK|C)=I(Y:J|C).
\]
因此前后保留历史旗标时，这些额外的 I(Y:J|C) 完全抵消，O45 的相同公式仍成立；随后忘掉 J 的成本仍由 O46 控制。这个推广不需要任何小维数或经典化的 C。

作用域边界：若 C/Y 包含本块自己的完整过去环境，joint state 未必在只旋转 B 时不变（它一般只在 Bob 和环境共同旋转时 invariant，且可有跨 spin 相干），因此不能自动调用本小节。原问题 C=完整输入参考 R、Y=另一块 Bob 或其完整环境时满足所需不变性。

## O10. 全 singlet 域上的任意 replacement 成分都至多指数小

O20 给出一个指数小但改进的实际 CP 下界。本节证明：只要要求 CP 比较覆盖整个完整 singlet 输入域，任何 input-independent replacement component 都不可能具有多项式大小。这个障碍不适用于只在最优支持或近最优输入类上的非线性比较。

设 n>=4 偶数，0<p<3/4，lambda=1-4p/3>0。令 sigma_B 是任意固定输出态，c>=0，且
\[
K_{n,p}\succeq_{\rm CP}c\mathcal R_{\sigma_B},
\qquad\mathcal R_\sigma(X)=\operatorname{Tr}(X)\sigma_B.
\tag{O48}
\]
由 trace preservation，c<=1，若 c<1 可写 K=cR_sigma+(1-c)Lambda，Lambda CPTP。c=1 将使 K 为常数信道，与下面 O50 的两个不同输出测量概率矛盾，因此不影响后续比较。

取两个四-spin singlet：v_0=singlet_(12) tensor singlet_(34)，v_1 为两个 triplet spin1 carrier 耦合为总 spin0，即
\[
|v_1\rangle=\frac1{\sqrt3}
\bigl(|00\rangle|11\rangle+|11\rangle|00\rangle
-|t_0\rangle|t_0\rangle\bigr),
\quad |t_0\rangle=(|01\rangle+|10\rangle)/\sqrt2.
\tag{O49}
\]
它们均属于 A_4，且 pair12 的 SWAP 本征值分别为 -1,+1，故正交。物理观测 singlet-projector P_s=(I-SWAP_12)/2 只作用 Bob 的两个 qubit。由于
\[
\mathcal N_p^{*\otimes2}(\mathrm{SWAP})
=\lambda^2\mathrm{SWAP}+(1-\lambda^2)I/2,
\]
测量 P_s 的概率分别为
\[
a=\frac{1+3\lambda^2}{4},\qquad
b=\frac{1-\lambda^2}{4},\quad a-b=\lambda^2>0.
\tag{O50}
\]
这是实际 Bob 测量，不需要知道错误标签或访问环境。

令 M=floor(n/4)，取输入 |v_0>^(tensor M) 与 |v_1>^(tensor M)，n mod4=2 时再 tensor 同一个固定 singlet pair。这两个输入都合法嵌入完整 A_n。每个四-spin 块独立测量 P_s，所得分布为 Bernoulli(a) 与 Bernoulli(b) 的 M 次乘积。

定义其单块 Bhattacharyya coefficient
\[
\mathcal B(p)=\sqrt{ab}+\sqrt{(1-a)(1-b)}<1.
\tag{O51}
\]
等先验 classical Bayes error 满足 min(x,y)<=sqrt(xy)，所以
\[
P_e^{\rm classical}
=\tfrac12\sum_z\min(P_a^{\otimes M}(z),P_b^{\otimes M}(z))
\le\tfrac12\mathcal B(p)^M.
\tag{O52}
\]
另一方面，O48 对两输出差给
\[
\tfrac12\|K(\rho_0)-K(\rho_1)\|_1\le1-c.
\]
于是其 optimal Helstrom error P_e^H=[1-||outputdifference||_1/2]/2 满足 c<=2P_e^H；再用 P_e^H<=P_e^classical 得
\[
\boxed{c\le\mathcal B(p)^{\lfloor n/4\rfloor}.}\tag{O53}
\]
甚至有简单指数形式。对两个 classical distributions P,Q，Cauchy--Schwarz 给
\[
\tfrac12\sum|P-Q|
\le\sqrt{1-(\sum\sqrt{PQ})^2}.
\]
在 O50 的 Bernoulli 分布中 TV=a-b=lambda^2，因此 B(p)<=sqrt(1-lambda^4)<=exp(-lambda^4/2)，从而
\[
\boxed{c\le\exp[-\tfrac12\lfloor n/4\rfloor(1-4p/3)^4].}\tag{O54}
\]
若 p 在本项目任意紧区间 I subset(0,1/4)，lambda>=2/3，指数可对 I 一致。故以覆盖所有合法输入的全块 replacement/Doeblin 成分作为唯一主桥梁，会内在地付出指数小系数；仅改善 O20 的 orbit 估计不能将其变成次线性有效 fusion 尾。

O53/O54 是全输入 CP map 比较的严格 no-go，不是最终容量 lower/upper bound，也不否定保留所有量子条件系统的局部响应不等式、最大点支持条件或合法外部重优化。这两个输入不被宣称近最优。

