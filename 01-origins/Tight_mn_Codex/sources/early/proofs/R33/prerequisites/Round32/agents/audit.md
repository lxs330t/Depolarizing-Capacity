# E：第32轮独立核查、实际模型障碍与多方向有符号响应

日期：2026-10-25。全部熵与相对熵用 log₂，BKM 积分使用自然对数，转换因子显式保留。以下为内部数学研究审查，不声称文献优先权、外部同行评审或形式化验证。

**结论：本轮 A 的任意量子旁观下 O(sqrt n) 相干信息融合界、D 的有限块全容量上证书转移、B 的多方向共同旗标字典和 C 的有限比较／补信道结构均已独立核查。原 Gamma/G 有效尾部及最终 tight m/n 仍未闭合。**

## E1. 模型、当前目标与审核范围

固定 0<p<1/4、偶数 n。A_n 是 n-spin 完整 singlet，d_n=dim A_n，K_n=N_p^⊗n Ad_Vn，实际 N_p=(1-p)id+(p/3)sum Ad_sigma_a，E=K_n^c，Bob 维数 b=2^n。参考 R 始终完整纯化输入。记

\[
c_n=\max_\rho I_c(K_n,\rho),\quad
c_{n,n}=\max_\tau I_c(K_n\otimes K_n,\tau),\quad
\Gamma_n=c_{n,n}-2c_n.
\tag{E1}
\]

沿用前轮归约 R=lim c_n/n=Q(N_p)，不把此归约视为本轮从原始资源任务重证的结论。第31轮已给统一转换 a_kn/(kn)≥c_n/n−15/sqrt k−1/(kn)；本轮不再独立假设同块 beta 的收敛率。

对联合输入，直接分解熵有

\[
\gamma(\tau)=I_c(K_n\otimes K_n,\tau)-2c_n
=I(E_1:E_2)-I(B_1:B_2)-\kappa_1-\kappa_2,
\quad\kappa_i=c_n-I_c(K_n,\tau_i).
\tag{E2}
\]

边缘亏损不能省略；c-nearoptimal 不自动具有前轮 t-nearoptimal 的小泄漏性质。

## E2. 多方向 BKM 与真实乘积路径

同一基态 sigma_RB、beta=Tr_R sigma，物理方向 X_alpha 为迹零 Hermitian 切向量。BKM 双线性型为

\[
\mathcal Q_\omega(X,Y)=\int_0^\infty
\operatorname{Re}\operatorname{Tr}[X(\omega+s)^{-1}Y(\omega+s)^{-1}]ds.
\]

定义 M_ab=Q_sigma(X_a,X_b)−Q_beta(Tr_R X_a,Tr_R X_b)。任意实 v 下，v^TMv 是对 X=sum v_aX_a 的 BKM 数据处理缺陷，因此 M≥0。若局部完整参考包括另一输入 A_2R，随后经实际 K_2 变为 RB_2，局部减联合矩阵同样是两个 BKM 数据处理缺陷之和，故也 PSD。这里只比较同一态和同一个物理映射。

真实乘积噪声 p-vector 路径产生 sigma(p)。熵微分给

\[
\boxed{\partial_i\partial_j I_c
=\frac{M_{ij}}{\ln2}
+\operatorname{Tr}[(\partial_i\partial_j\sigma)
(\log_2\sigma-I_R\otimes\log_2\beta)].}
\tag{E3}
\]

第一项是状态函数的 Hessian，第二项来自状态路径的加速度。若 L_j=sum_a(Ad_sigma_(j,a)−id)=−4(id−T_j)，lambda_j=1−4p_j/3，则

\[
\partial_{p_j}\sigma=\frac{L_j\sigma}{3\lambda_j},\qquad
\partial_{p_i}\partial_{p_j}\sigma
=\frac{L_iL_j\sigma}{9\lambda_i\lambda_j}\ (i\ne j),\qquad
\partial_{p_j}^2\sigma=0.
\tag{E4}
\]

最后等号同时使用 L_j²=−4L_j 和 d(lambda_j)/dp_j=−4/3。不能把跨位置的第二项删除，也不能由 PSD 推出 M_ij 逐项非负。

## E3. 同一最终 CQ 态的全部方向与正负交叉例

令 Z,W 为两个独立追加 Pauli 记录，最终 Bob 为 B′。两随机酉共轭超算子可交换，知道任一记录可以撤销相应酉，故四角相干信息精确为

\[
I_{00}=-S(R|B'ZW),\quad I_{10}=-S(R|B'W),\quad
I_{01}=-S(R|B'Z),\quad I_{11}=-S(R|B').
\]

条件互信息链式恒等式给

\[
\boxed{I_{00}-I_{10}-I_{01}+I_{11}
=I(Z:W|RB')-I(Z:W|B').}
\tag{E5}
\]

Z,W 经典，条件量子熵非负，因此两个 CMI 分别位于 [0,min(HZ,HW)]，四角差绝对值≤min(HZ,HW)。若整个方向是长度 n 的完整 Pauli 块，标签熵为 nh4，只给线性界；不能对全部方向重复求绝对值后宣称次线性累计。

任意多个方向也由同一最终态 Omega_RB′Z1…Zm 描述，方向集合 S 已加噪的相干信息为 −S(R|B′ Z_(S^c))。高阶差因此是同一态的有符号条件交互项。这个共同可实现性是结构，不是全尺度上界。

**同一输入上的两个相反符号。** 本例是方法范围反例，不是 singlet K_n 的反例。取

\[
\rho=\tfrac12(|00\rangle\langle00|+|11\rangle\langle11|),\qquad
|\psi\rangle_{R12}=\tfrac1{\sqrt2}(|000\rangle+|111\rangle).
\tag{E6}
\]

两个独立错误 bit 概率为 x,y∈(0,1/2)，e=x+y−2xy。若方向是 X_1,X_2，四个错误纯态在 RB 上正交，所以环境熵 h2(x)+h2(y)；Bob 按 parity 分成两个等权对子，所以熵 1+h2(e)。因此

\[
I_{11}^{X}=1+h_2(e)-h_2(x)-h_2(y),\quad
I_{10}^{X}=I_{01}^{X}=I_{00}^{X}=1,
\]
\[
\boxed{\Delta_X=h_2(e)-h_2(x)-h_2(y)<0.}
\tag{E7}
\]

若同一输入改用 Z_1,Z_2，两个 Pauli 在该码空间作用相同，只有 parity 两个错误纯态；Bob 熵始终1，环境熵为 h2(e)。故

\[
I_{11}^{Z}=1-h_2(e),\quad I_{10}^{Z}=1-h_2(x),\quad I_{01}^{Z}=1-h_2(y),\quad
\boxed{\Delta_Z=h_2(x)+h_2(y)-h_2(e)>0.}
\tag{E8}
\]

严格性来自 H(Z,W|Z xor W)>0。复制该构造得到任意多块的广延正或负交叉差，无需数值扫描。它排除普适跨方向好符号，不能据此断言实际 singlet 净 Gamma 猜想错误。

对两个完整实际宏块，还有测量前浴态的精确字典：纯 RBE 上

\[
I_{00}=S(R),\quad I_{10}=S(R|E_1),\quad
I_{01}=S(R|E_2),\quad I_{11}=S(R|E_1E_2).
\]

于是

\[
\boxed{I(E_1:E_2)-I(E_1:E_2|R)
=I(P_1:P_2|RB)-I(P_1:P_2|B).}
\tag{E9}
\]

左边是测量前完整量子浴，右边是读出 Pauli 标签后的 CQ 态。二者不是把量子浴复制后免费保留全部记录。代入 (E2) 仍留下 I(E1:E2|R)−I(B1:B2)−kappa1−kappa2，不可用独立错误先验删除。

## E4. c-only 有限比较接口及精确代理对偶亏损

任取固定浴支持上的忠实 eta。F_eta(rho)=S(Krho)+Tr Erho log eta 凹，且 Ic−F=D(E rho||eta)。对任何显式合法 omega，令

\[
\beta=K\omega,\quad H=E^\dagger\log_2\eta,\quad
B=\lambda_{\max}(H-K^\dagger\log_2\beta),\quad
Z=BI-H+K^\dagger\log_2\beta\succeq0.
\tag{E10}
\]

Bob 真实满秩保证 log beta 有定义。展开相对熵直接得到

\[
F_\eta(\rho)=B-\operatorname{Tr}\rho Z-D(K\rho\Vert\beta),\qquad
\epsilon=B-F_\eta(\omega)=\operatorname{Tr}\omega Z\ge0.
\tag{E11}
\]

因此无需 exact proxy oracle。真正的有限信用为

\[
\boxed{I_c(K,\omega)-I_c(K,\rho)
=\operatorname{Tr}\rho Z+D(K\rho\Vert K\omega)
+D(E\omega\Vert\eta)-D(E\rho\Vert\eta)-\epsilon.}
\tag{E12}
\]

若 omega 是 F 最大化输入，一阶条件给 B=F(omega)、epsilon=0；Gibbs 对偶 inf_Y[logTr2^Y+lambda_max(H−K†Y)] 被 Y=log beta 取到。全秩 K 单射使 F 严格凹且内层解唯一，但没有证明原 Ic 外层全局最优。

取 eta=(E⊗E)[(1−nu)tau+nu pi⊗pi]，d_nu=D((E⊗E)tau||eta)≤b_nu=−log₂(1−nu)。定义 C_eta=(E⊗E)†[log eta−log eta1⊗eta2]、Zhat=Z1⊗I+I⊗Z2。完整支付式对任意有限比较态为

\[
\boxed{\begin{aligned}
\gamma(\tau)\le{}&b_\nu+\epsilon_1+\epsilon_2
+\operatorname{Tr}\tau(C_\eta-\widehat Z)\\
&-D(Q\tau\Vert\beta_1\otimes\beta_2)
-\sum_iD(E\omega_i\Vert\eta_i).
\end{aligned}}
\tag{E13}
\]

此右侧恰为 Ic(Q,tau)−sum_i Ic(K,omega_i)+(b_nu−d_nu)。不能仅因内层凹而断言它小。允许 pure fallback，但必须保留其 epsilon。

## E5. full-Choi 补信道 Gram、概率逆与最大散度

令实际 Kraus 为 A_e:B×A，取 L_{e,(b,a)}=(A_e)_(ba)。则逐项展开给

\[
E\rho=L(I_B\otimes\rho)L^\dagger,\qquad
\operatorname{Tr}_B L^\dagger L=I_A.
\tag{E14}
\]

采用这个 L 时没有 rho 转置；L†L 是对应重排 Choi 的转置，谱相同。实际 all-replacer 项给 C_K≥(4p/3)^n I/b，所以 L 满列秩。非最小浴限制到固定 range L 后可视为方阵可逆。

因此 rank(E rho)=b rank rho，且 supp(E sigma)⊆supp(E rho) 当且仅当 supp sigma⊆supp rho。令 q_A、q_E 是开秩扰动分别落入输入核、环境核的质量。由 dist(Lv,LS)≥smin(L)dist(v,S)，

\[
\boxed{q_E\ge b\lambda_{\min}(C_K)q_A\ge(4p/3)^n q_A.}
\tag{E15}
\]

actual Bob 满秩，故开秩混合的 Ic 首项为 −q_E epsilon log₂(1/epsilon)，严格为负。未平滑环境参考 eta=E rho 还会令所有开秩代理比较态 F=−infinity；去掉 t 的输入熵项不消除此障碍。

令 alpha=b lambda_min(C_K)∈(0,1]。成功 CP 映射

\[
\mathcal R_s(X)=\frac\alpha b\operatorname{Tr}_B[L^{-1}XL^{-\dagger}]
\]

满足 R_s†I=(alpha/b)(LL†)^−1≤I、R_s E rho=alpha rho。补上固定失败旗标即精确量子擦除，故

\[
D(E\rho\Vert E\sigma)\ge\alpha D(\rho\Vert\sigma),\qquad
I(R:E)\ge2\alpha S(\rho).
\tag{E16}
\]

alpha 的通用下界指数弱，不能作为有效块长尾界。

对 sigma>0，令 U=(E sigma)^−1/2 L(I_B⊗sqrt sigma)。在固定浴支持上 U 酉，且 relative density 为 U(I_B⊗sigma^−1/2 rho sigma^−1/2)U†。再用 Tr_B L†L=I，得到 root 提出的精确保持性质

\[
\boxed{\widehat D_f(E\rho\Vert E\sigma)=\widehat D_f(\rho\Vert\sigma),\qquad
D_{\max}(E\rho\Vert E\sigma)=D_{\max}(\rho\Vert\sigma).}
\tag{E17}
\]

这里 Dhat_f=Tr sigma f(sigma^−1/2 rho sigma^−1/2)。代数等号适用于相应谱上有定义的 f；标准散度 DPI 另需其各自函数假设。特别 BS f=xlogx 完全保持。U 依赖 sigma，绝非一个共同确定性 CP inverse；实际 Umegaki 信息变化仍存在。粗替换为 BS/Dmax 会丢掉环境噪声权重所产生的那部分变化，Bob 项本身仍依赖噪声。

取 psi⊥phi，sigma_nu=(1−nu)psi+nu pi，rho=phi。由 (E16)，DE≥alpha log₂(d/nu)→infinity；Bob 统一输出下界 mu=(2p/3)^n 给 DB≤log₂(1/mu)。故对任意固定有限 C，都不存在全输入 DE≤C DB。rho 也可固定平滑成忠实态仍有此发散。它排除全输入 less-noisy/有限比值桥，不排除带净近最优性条件的目标。

## E6. 相对输入代数的模块不变性不是免费条件

设 G=L†L、L=U sqrt G。对 pi=I_A/d，eta_pi=UGU†/d。白化后的逻辑代数为 U(I_B⊗M_A)U†。若此代数在 eta_pi 的 modular group 下不变，则在 U 坐标中

\[
[\log G,I_B\otimes X]\in I_B\otimes M_A\quad\forall X.
\tag{E18}
\]

有限矩阵代数上的导子为内导子，所以 logG=H_B⊗I+I⊗H_A。由 Tr_B G=I_A 得 Tr exp(HB)exp(HA)=I_A，迫使 HA 为标量，故 G=G_B⊗I_A。对应 Choi 是 I_A⊗固定Bob态，即 K 是 replacer。反向显然。

同一结论还可完全用条件期望说明。任何 I_B⊗M_A 上的 bimodular conditional expectation 都形如 P(X_B⊗Y_A)=phi_B(X)I_B⊗Y_A。若保持 eta_pi，则 Tr G(X⊗Y)=phi_B(X)TrY，故 G=G_B⊗I。实际 n≥4 的 K_n 单射且输入维数>1，非 replacer，因此不存在上述指定相对逻辑代数的 eta_pi-preserving 条件期望。n=2 输入一维是平凡例外。

此结论只排除这个指定代数与状态的免费条件期望，不排除所有其他算子代数或近似张量化路线。

## E7. 实际全秩对称代理可严格次优

singlet A_n 上 S_n 不可约；K、E 置换协变，所以 K†logKpi、E†logEpi 都是标量。于是

\[
I_c(K,\rho)-I_c(K,\pi)=D(E\rho\Vert E\pi)-D(K\rho\Vert K\pi).
\tag{E19}
\]

pi 环境参考的 F_eta=S(Krho)+constant，twirl 输出为 Kpi，熵凹性使 pi 最大；K 单射和严格熵凹性使此内层解唯一。其对偶 Z=0、环境贴合信用0。

令 Delta_n=n−log₂d_n。Bob 与浴分别相对于物理最大混合态输出和实际 diag(w) 作 DPI，给

\[
0\le n-S(K\pi)\le\Delta_n,\quad
0\le nh_4(p)-S(E\pi)\le\Delta_n.
\]

因此

\[
\boxed{|I_c(K_n,\pi_n)-n[1-h_4(p)]|\le\Delta_n=O(\log n).}
\tag{E20}
\]

任意固定 h4(p)>1 的允许噪声，大 n 时 pi 的 Ic<0，而纯输入 Ic=0。因此内层唯一、全秩自洽固定点不认证外层全局最优。没有声称它是吸引子或原 Ic 的局部极大。

再取 A_n⊗A_n 上逻辑最大纠缠纯输入，其边缘 pi，联合 Ic=0，所以原始 IE−IB=−2Ic(Kpi)>0 可广延，两局部 pi 代理却无信用。净 gamma=−2c_n≤0，故必须保留 kappa；本例不反驳正净 Gamma 目标。

## E8. 任意量子旁观下的融合全链核查

对任意实际有限旁观 L，定义 C_m(L)=max Ic(K_m⊗L)。删除物理 pair 的 Bob 输出损失≤4，再把参考 R 完整扩为 RC 付 S(C)。剩余只含 j=0,1，S(C)=h2(q0)+q1log3≤2。相干信息混合上界为 avg Ic+H(q)；triplet 载体新增两个实际 noisy spins 完成 singlet 付 log3。于是

\[
q_0[C_m(L)-C_{m-2}(L)]\le4+2S(C)\le8.
\]

总 spin0 给 random pair 平均 q0=1/4+3/[4(m−1)]≥1/4，故存在 pair 得

\[
\boxed{0\le C_m(L)-C_{m-2}(L)\le32.}
\tag{E21}
\]

固定参考与完整参考的转换不可省略。载体修复的一般证明：旧参考 RT、新参考 R，RT=R⊗pi_T，dim T=r。把 T 变为新增实际输入，旧与新 Ic 之差下界 −log r，由同一状态上的 T→E_T DPI 与 I(R:T)=0 得到。两侧独立载体因此付2log r；L 及所有参考维数均不进入常数。

对完整2n-spin singlet随机物理 n|n 切分，pair inclusion概率为 (n−1)/[2(2n−1)]，总cross spin和为−3n/2。故

\[
\mathbb E J_A^2=\frac{3n^2}{4(2n-1)}=:v_n.
\tag{E22}
\]

可选择物理置换使 sum q_j j(j+1)≤v_n，进而 E j≤sqrt v_n；不截断高自旋。

半块 SU2 rotation 算子span维数 r_n=sum_(j≤n/2)(2j+1)²≤(n+1)³。其 Choi 向量位于r_n维空间，Carathéodory 给≤r_n²个旋转，标签熵≤2log r_n。只 twirl 一半已去掉 j≠j′ 相干，并把每个 singlet carrier 变为 pi_j⊗pi_j；全部重数和任意旁观纠缠留存。每支原 Ic 不变，混合损失≤标签熵。

各 j 分支增加2j spins到每半块，全部仍实际噪声，参考修复付2log(2j+1)，两侧32长度归约付64j。ensemble混合再付一次H(q)≤log(n/2+1)。因此

\[
\boxed{0\le C_{2n}(L)-C_{n,n}(L)\le F_n,}
\]
\[
F_n=64\sqrt{v_n}+2\log_2r_n+\log_2(n/2+1)+2\log_2(n+1)
\le32\sqrt2\sqrt n+9\log_2(n+1).
\tag{E23}
\]

所有高 j 分支按真实权重支付。中间 twirl 态可离开整体 singlet，只作实际物理比较；逐支 completion 后恢复合法域。无后选择、无旁观维数连续性罚项。

dyadic求和得

\[
\boxed{\sum_{j\ge0}\frac{f^c_{2^jn}}{2^{j+1}n}
\le E_F(n):=\frac{32(1+\sqrt2)}{\sqrt n}
+\frac{9[\log_2(n+1)+1]}n.}
\tag{E24}
\]

这里闭合的是 f^c=c_2n−c_nn 融合尾，不是 Gamma 或原 G 尾。

## E9. 全容量证书转移与未解目标

任意旁观统一性允许递归分裂一个2^kn完整块。每层j付2^(k−1−j) F_(2^jn)，因此

\[
c_{2^kn}\le\max_\rho I_c(K_n^{\otimes2^k},\rho)
+\sum_{j=0}^{k-1}2^{k-1-j}F_{2^jn}.
\]

除以2^kn，有限正级数收敛和标准容量正则化给

\[
\boxed{0\le R-Q(K_n)/n\le E_F(n).}
\tag{E25}
\]

Q(K_n)/n≤R 的反向由产品singlet输入域包含于完整singlet域得到。只给标量fusion而无旁观量词不足以做此递归。

若 U_n 是完整多次容量上证书 U_n≥Q(K_n)，则

\[
R\le U_n/n+E_F(n),
\]
\[
\boxed{0\le R-a_N/N\le(U_n-c_n)/n+E_F(n)
+15/\sqrt{\lfloor N/n\rfloor}+(n+1)/N.}
\tag{E26}
\]

有限单次 c_n 上界不能替代 U_n。现有 Rains、flagged extension 或其他松弛是否满足 (U_n−c_n)/n→0 仍未证明，单调取min也不保证趋紧。

已另核 D 的固定Pauli参考 DE−DB字典、置换twirl的chiE−chiB、半EA界和引用多指数文献的优化域差别。扩大conditioning可能使显示CB优化直接达到log dim输入，不能把其加性当普通 Ic 加性；ordinary c正则化并未消失。

## E10. 一手文献实际读取范围与准确结论

首先检索量子容量加性、熵局部极值、BKM几何、补信道和完全熵张量化；随后实际读取：

- Gao–Rouzé, [2102.04146v3](https://arxiv.org/html/2102.04146v3)：§2.3 Lemma2.1–2.2 的 BKM 两次积分，§5 条件期望与state-preserving tensorization前提。用于核查矩阵和输入方向二次积分；没有把正相对熵定理当signed差现成上界。
- Ramakrishnan–Iten–Scholz–Berta, [1905.01286v4](https://arxiv.org/html/1905.01286v4)：§VI Eq65、70–73 的less-noisy order与全局算法条件。实际 (E16) 的发散对照排除此全输入前提，不引用其算法误差界来认证原模型。
- Baghali Khanian–Leung–Smith, [2610.02176v1](https://arxiv.org/html/2610.02176v1)：§I–II，Theorem2 的全物理置换不变输入／纯化条件。没有把SU2 singlet误当全Sn不变输入。选择一个物理置换保值与对所有置换混合完全不同。
- Buscemi, [2610.29696v2](https://arxiv.org/html/2610.29696v2)：§1、§4.2 Eq12–14 的endpoint/maximal f-divergence与Umegaki/BS区别。Gram保持与模块判据是本轮root提出、由C/E独立核查的具体代数应用，不声称文献首创。
- Kochanowski, [2610.04023v1](https://arxiv.org/html/2610.04023v1)：§4.3 Eq390 的明确CB优化域。若按其无约束自由rho_EQR域取ER最大纠缠、Q独立，von Neumann目标可达log dimR，说明它不是普通coherent信息。本审查不否定其他范数与条件熵定理。

本轮没有低阶优化扫描或数值尾包络。A/B/C/D上述关键证明均已通过内部交叉核查；没有发现阻塞错误。尚未证明 Gamma/G 的有效尾界、实际环境−Bob差的一般可累计支付，或上证书族的渐近无松弛性。最终 tight m/n 仍未闭合。
