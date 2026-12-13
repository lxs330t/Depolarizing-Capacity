# tight m/n 第31轮：有限噪声价格、正响应核与共同优化器

日期：2026-10-25。单向 LOCC；完整 singlet；实际独立退极化噪声。熵、相对熵用 log₂；自然对数因子显式保留。

**结论状态：原实际 K_n 的有效 G_n 尾界、最终 tight m/n 仍未闭合；本轮没有新增原操作率的认证数值上下界。** 本轮完成了五路解析研究和内部交叉审查。主要进展是把实际噪声、有限响应和外部局部重优化放到同一有限账本，证明单误差方向的正核形状控制，并得到对所有块长和输入谱统一的两尺度转换 a_kn/(kn)≥c_n/n−15/sqrt(k)−1/(kn)。真正未解决的是有效的全局 converse，或能够替代它的跨位置、跨噪声剖面及不同全局优化输入的共同约束。

不声称文献优先权。借用的外部定理明确标出；以下是可继续审查的研究材料，未经过外部同行评审或形式化验证。先前操作归约、本轮未调用的全部历史证明未被重新全面审定。

## 1. 对象、目标和归一化

固定任意 0<p<1/4，令

\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\qquad
\lambda=1-4p/3.
\tag{1.1}
\]

对偶数 n，

\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\quad
d_n=\frac1{n/2+1}\binom n{n/2},\quad
K_n=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{1.2}
\]

V_n 是完整空间的等距嵌入，不能只保留选定的低重数模式。W:A_n→BE 为实际 Stinespring；任意输入 rho 的完整纯化参考为 R。

\[
\ell_K(\rho)=I(R:E),\qquad
t_K(\rho)=2I_c(K,\rho)-S(\rho)=S(\rho)-2\ell_K(\rho).
\tag{1.3}
\]

纯 RBE 给 I_c=S(rho)−ell。定义

\[
a_n=\max_\rho t_{K_n}(\rho),\quad
b_n=\max_{\tau\in\mathcal S(A_n\otimes A_n)}t_{K_n\otimes K_n}(\tau),\quad
G_n=b_n-2a_n\ge0.
\tag{1.4}
\]

联合域是 A_n⊗A_n，并非整个 A_2n。沿用已有操作归约

\[
R_\to=\lim_n a_n/n=Q(\mathcal N_p),\qquad
R_\to-a_n/n=T_f(n)+T_G(n),\qquad
T_G(n)=\sum_{j\ge0}\frac{G_{2^jn}}{2^{j+1}n}.
\tag{1.5}
\]

T_f 已有显式消失上界；本轮不把定性极限当作有效模数。

对联合输入 tau，边缘局部参考必须包含另一输入和 R。记 delta_i=a_n−t_K(tau_i)，g=t_KK(tau)−2a_n，则

\[
\boxed{g=-I(A_1:A_2)+2(\ell_1+\ell_2-\ell_{12})-\delta_1-\delta_2.}
\tag{1.6}
\]

证明把 S(tau)−2ell_12 与两个 S(tau_i)−2ell_i 相减即可。联合近最优不蕴含边缘局部近最优。

## 2. 有限前向噪声：实际旗标价格与局部重优化严格配对

取噪声时间 u，p(u)=3(1−e^(−4u))/4，K_(n,u)=N_p(u)^⊗n Ad_V。追加时间 h 等价于在每个 Bob 物理位点追加 N_p(h)。用独立 Pauli 标签 Z_h 描述该随机酉分解，B′ 为追加噪声后全部 Bob 输出。

旗标态为 sum_z q_z |z><z|⊗(id_R⊗U_z)sigma(id_R⊗U_z†)。其带旗标相干信息等于根相干信息，各分支只是 Bob 酉。丢掉旗标的差是条件互信息，因此

\[
\boxed{d_n(u,h;\rho):=t_{K_{n,u}}(\rho)-t_{K_{n,u+h}}(\rho)
=2I(R:Z_h\mid B')\in[0,2n h_4(p(h))],}
\tag{2.1}
\]

其中 h_4(q)=h_2(q)+q log₂3。上界用独立经典标签熵；不是将其作为免费通信资源。

定义根亏损 delta_(n,u)(rho)=a_n(u)−t_Knu(rho)。对任意输入有 t_next=t_root−d，所以

\[
\boxed{\Pi_n(u,h):=a_n(u)-a_n(u+h)
=\min_\rho\{\delta_{n,u}(\rho)+d_n(u,h;\rho)\}.}
\tag{2.2}
\]

胜出的输入满足 delta_(n,u)≤Pi_n。联合同理，故

\[
\boxed{G_n(u+h)-G_n(u)=2\Pi_n(u,h)-\Pi_{n,n}(u,h).}
\tag{2.3}
\]

这是有限步恒等式，不含导数截断。Pi 仍有未知全局最小化，不能改名当成尾部证书。

现在只给块1追加噪声，块2仍保留实际 K。局部完整参考是 RA_2，经实际 W_2 识别为 RB_2E_2。对同一个新增标签 Z，

\[
\begin{aligned}
\frac{d_{\rm loc}-d_{\rm joint}}2
&=I(RB_2E_2:Z\mid B_1')-I(R:Z\mid B_1'B_2)\\
&=I(B_2:Z\mid B_1')+I(E_2:Z\mid RB_1'B_2)=:\mathcal C_Z\ge0.
\end{aligned}
\tag{2.4}
\]

第二行是条件互信息链式法则。令 delta、delta_+ 为该边缘在加噪前后相对于各自局部最优值的亏损，由定义

\[
\delta_+-\delta=d_{\rm loc}-\Pi_n.
\]

允许两个块使用各自真实噪声最优值的混合剖面净得分于是满足

\[
\boxed{g_+-g=\Pi_n-d_{\rm joint}
=2\mathcal C_Z-(\delta_+-\delta).}
\tag{2.5}
\]

这把同一实际误差记录的条件节省与外部重优化亏损漂移完全配对。若只累计 C_Z 而忽略 delta 漂移，得到的不是净 G 控制。

相同两 CMI 分解适用于前轮共同 CP packing 仪器：若残余概率为 q、局部和联合失败得分提升为 L_loc,L_joint，则 q(L_loc−L_joint)/2 恰等于 (2.4) 的两项（把 Z 换成同一 H）。

## 3. 响应积分、统一有限误差与优化器兼容性

对任意实际输出 sigma_RB、beta_B，Bob 酉方向 U 的响应定义为

\[
J_U=D(\sigma^U\Vert\sigma)-D(\beta^U\Vert\beta)\ge0.
\tag{3.1}
\]

完整参考部分迹 DPI 给非负。令 mathscr J_n=sum_(j,a)J_ja；固定输入直接微分随机酉熵得到

\[
\frac d{du}t_{K_{n,u}}(\rho)=-2\mathscr J_n(u,\rho).
\tag{3.2}
\]

对固定 n，紧性、连续性和有限包络的收敛子列证明

\[
a_n'(u)=-2\underline{\mathscr J}_n(u)\ \text{a.e.},\qquad
\underline{\mathscr J}_n(u)=\min_{\rho\in\operatorname{Opt}(a_n(u))}\mathscr J_n(u,\rho).
\tag{3.3}
\]

是全局优化集合上的 min，因为前向加噪的导数是 −2J。u>0 的实际 CP Pauli 比值不超过 3(1−p(u))/p(u)，给 J≤log₂该比值；因此零端点有 O(n log(1/u)) 可积包络。a_n 在有限时间区间绝对连续。

无噪时 a_n(0)=log d_n、t_K0K0(tau)=S(tau)。对同一个固定联合 tau 积分得

\[
\boxed{g_n(\tau;p)=-D(\tau\Vert\pi_n\otimes\pi_n)
+2\int_0^{u_p}[2\underline{\mathscr J}_n(u)-\mathscr J_{n,n}(u,\tau)]du.}
\tag{3.4}
\]

局部比较器随 u 重优化，tau 保持固定。未知极值和有符号抵消都仍在，故此式是正确坐标而非已获上界。

本轮还消除了固定 n little-o 的一个使用障碍。若原某个位点噪声至少 p_*>0，追加 N_q，设 M=3(1−p_*)/p_*、a=max(1,M−1)，则 BKM 积分与 CP 次序给

\[
0\le\frac{2q}3\sum_aJ_a-d_{\rm site}
\le\frac{a^2q^2}{(1-q)\ln2}=:Cq^2.
\tag{3.5}
\]

它在所有输入谱、参考和实际旁观块上统一。按位置顺序、在正确的变化剖面上相加，局部余项≤nCq²、联合≤2nCq²。有限亏损包络因此给净增量线性化误差≤2nCq²；除以 n 后不依赖 n。不能把有序剖面上的 J 都替换为起点 J。完整证明在 agents/variational.md A34–41。

更有结构性的结论是：令 p⃗ 为各物理位置噪声，a(p⃗)=max t_Kp⃗。固定其他坐标时，信道关于 p_j 仿射，固定输入 t=−2S(R|B)−S(input) 对信道凸。因此 a、b 各自对每个坐标分别凸，并在 p_j<3/4 时单调下降。若 lambda_j=1−4p_j/3，

\[
\partial_{p_j,+}a(\mathbf p)
=-\frac{2\underline J_j(\mathbf p)}{3\lambda_j},\qquad
\underline J_j=\min_{\rho\in\operatorname{Opt}(a(\mathbf p))}\sum_aJ_{j,a}(\rho).
\tag{3.6}
\]

凸性使 −partial a 单调不增；lambda_j 也非负下降，所以 underline J_j 随自身噪声下降。这个结论允许跨秩和优化器切换。

但统一加噪必须保留

\[
\boxed{\min_{\operatorname{Opt}}\sum_jJ_j
-\sum_j\min_{\operatorname{Opt}}J_j\ge0.}
\tag{3.7}
\]

等号成立当且仅当存在同一个全局优化器同时达到全部逐坐标最小值：每项非负差的和为零当且仅当逐项为零。置换协变只让逐坐标最小值相等，不能由输入 twirl 免费产生共同最优输入，因为 t 对输入非凹。

有限价格也必须满足路径一致性 Pi_j(p⃗)+Pi_k(T_jp⃗)=Pi_k(p⃗)+Pi_j(T_kp⃗)，因为两路径终点相同。此恒等式本身不提供有效上界。

## 4. 主要新结构：保留参考的正 pinching 核及全形状控制

本节借鉴 Beigi–Mehrabi, [arXiv:2610.28902v1](https://arxiv.org/html/2610.28902v1) §6.2 的二元 pinching 熵积分表示。外部 scalar 积分是借用工具；下面对参考差、局部／联合差、实际 CP 常数的字典均逐项核查。详细证明见 agents/weighted.md，并由 E 及主控核对。

令 U=U†=U^(-1) 是一个物理 Pauli，

\[
\Delta_U\omega=(\omega+U\omega U)/2=: \omega_0,\quad A_\omega=\omega-\omega_0,\quad
\mathcal P_r\omega=\omega_0+rA_\omega,\quad 0\le r\le1.
\tag{4.1}
\]

参考态 sigma_RB 及 beta_B 的 U 均只作用同一个 Bob 位点。定义

\[
K_\omega(x)=\|A_\omega-x\omega_0\|_1-x,\qquad
k(x)=K_\sigma(x)-K_\beta(x),\quad 0\le x\le1.
\tag{4.2}
\]

部分迹作用到同一个 Hermitian 矩阵并收缩迹范数，所以

\[
\boxed{k(x)\ge0\quad\forall x.}
\tag{4.3}
\]

令 Phi(r)=Ic(P_r K,rho)−Ic(Delta_U K,rho)。分别在 sigma 和 beta 使用二元熵积分，并相减，得到同一个正核

\[
\boxed{\Phi(r)=\frac{r^2}{\ln2}\int_0^1\frac{k(x)}{1-r^2x^2}\,dx,\qquad
J_U=\frac4{\ln2}\int_0^1\frac{k(x)}{(1-x^2)^2}\,dx.}
\tag{4.4}
\]

第二式可由第一式微分：Phi′(1)=J_U/2，且 d[r²/(1−r²x²)]/dr=2r/(1−r²x²)²。

实际 Pauli 方向满足双向 CP 支配 K^U≤mK、K≤mK^U；可取 m=3(1−p)/p。前者用原 Pauli 权重比，后者用 U²=I 再共轭。令

\[
c=\frac{m-1}{m+1}<1.
\tag{4.5}
\]

由 sigma 与 sigma^U 的双向次序直接解得 −c sigma_0≤A_sigma≤c sigma_0，beta 同理。故 x≥c 时 A−xomega_0≤0、其迹范数恰为 x，所以 K、k 支撑于 [0,c]。这一支持界不需要输入最小谱下界，也不随旁观系统或 n 增长（单物理位点、固定 p）。

在正测度 k(x)dx/(1−x²) 下取加权平均，得到

\[
\boxed{\frac{r^2(1-c^2)}{1-r^2c^2}\Phi(1)
\le\Phi(r)\le r^2\Phi(1),\qquad
4\Phi(1)\le J_U\le\frac{4\Phi(1)}{1-c^2}.}
\tag{4.6}
\]

更直接地，前向得分损失 L_r=2[Phi(1)−Phi(r)] 满足

\[
\boxed{\frac{(1-r^2)(1-c^2)}{2(1-r^2c^2)}J_U
\le L_r\le\frac{1-r^2}{2}J_U.}
\tag{4.7}
\]

证明使用 J 测度下比值 (1−r²)(1−x²)/[2(1−r²x²)] 在 [0,c] 的上下界。J=0 时正核为零，所有式仍成立。

固定同一联合输入，local−joint 核差逐点也是两个迹范数 DPI 缺陷之和：第一步把局部参考 A_2R 经实际 K_2 变为 RB_2，第二步部分迹 B_2。故这个差也非负，并继承 (4.4)–(4.7)。这提供了完整参考的有限缺陷与初始缺陷之间的双边比较，而非把两条不同熵下界直接相减。

展开 (4.4) 的几何级数可得全部偶次系数为同一正测度的 Hausdorff 矩；由于 x≤c<1，展开和积分一致收敛。这里控制的是全核形状，不是只计算几个低阶矩。

**范围。** 任意各向同性噪声向量 p⃗ 仍逐位点 SU(2) 协变，所以 singlet 输入的 RB 在每块整体 SU(2) 下不变；测量单个物理 qubit 的基可以用整体转动比较。单 Pauli partial pinching 的中间态通常不再具有这个对称性。不能以各向同性为由把所有中间核视为相同。

正参考核也不继承 scalar K 的全部形状。一个解析范围例：两 qubit Werner 态 omega_v=v|singlet><singlet|+(1−v)I/4 的单 qubit pinching 给 K_v(x)=[v−(1+v)x/2]_+。用经典参考等概率选择 0<v_1<v_2<1，则 k=(K_v1+K_v2)/2−K_(v1+v2)/2 是先为零、再升后降的正帽形核。故不能免费移植 scalar 单调／单交叉论证。它不是原 K_n 像或近最优输入的反例。

## 5. 有限开秩的局部信用：可认证凹代理与其真正限制

记 E=K^c，并限制浴到 E(pi_n) 的固定支持。取任意输入 rho、0<nu<1，

\[
\sigma_\nu=(1-\nu)\rho+\nu\pi_n,\qquad \eta_\nu=E\sigma_\nu.
\]

对合法比较输入 omega 定义

\[
F_\nu(\omega)=2S(K\omega)+\operatorname{Tr}\omega\log_2\sigma_\nu
+2\operatorname{Tr}E\omega\log_2\eta_\nu.
\tag{5.1}
\]

这是关于 omega 的凹函数，并且直接展开相对熵给

\[
\boxed{t_K(\omega)-F_\nu(\omega)
=D(\omega\Vert\sigma_\nu)+2D(E\omega\Vert\eta_\nu)\ge0.}
\tag{5.2}
\]

在根 rho，sigma_nu≥(1−nu)rho、eta_nu≥(1−nu)E rho。log 算子单调性给

\[
0\le d_\nu:=t_K(\rho)-F_\nu(\rho)
\le-3\log_2(1-\nu).
\tag{5.3}
\]

因此任意显式 omega 给真实信用下界

\[
\boxed{t_K(\omega)-t_K(\rho)
\ge F_\nu(\omega)-F_\nu(\rho)-d_\nu.}
\tag{5.4}
\]

若右侧为正，就完成一个实际有限开秩改进。它没有保证总能找到正改进。

令 H_sigma=log sigma+2E†log(E sigma)，M_sigma=max_omega F_sigma(omega)。Gibbs 变分与内层 Sion 交换给

\[
\boxed{M_\sigma=\inf_{Y=Y^\dagger}
\left\{2\log_2\operatorname{Tr}2^Y+
\lambda_{\max}(H_\sigma-2K^\dagger Y)\right\}.}
\tag{5.5}
\]

因为 2S(Komega)=inf_Y[2logTr2^Y−2Tr Komega Y]，对固定 Y 最大化 omega 的线性项就是最大本征值；对 omega 凹且紧、Y 凸，内层交换成立。实际 Bob 输出一致满秩，最大点 omega_* 可取 Y=log(Komega_*)，一阶最优条件给 PSD 对偶余量 M_sigma I−H_sigma+2K†Y≥0，证明等号与取到性。任意比较态给下界，任意 Y 给 M 的上界；二者不能互换证书方向。

产品参考有精确张量化：

\[
F_{\sigma_1\otimes\sigma_2,\eta_1\otimes\eta_2}(\tau)
=F_1(\tau_1)+F_2(\tau_2)-2I(B_1:B_2),
\]
\[
\boxed{M_{12}(\sigma_1\otimes\sigma_2,\eta_1\otimes\eta_2)=M_1+M_2.}
\tag{5.6}
\]

上界用 I(B1:B2)≥0，下界用产品最优输入。于是内层凹优化已经可加；原非加性仍留在外层相关参考态选择。严格有 a(K)=sup_(sigma>0) M_sigma：上界由 F≤t，下界对每个输入用 (5.3) 平滑逼近。

完整的相关参考对数算子与局部 PSD 余量比较见 agents/reopt.md C39–41，那里还保留真实 a_n−M_i 的亏损，未把正 KL 贴合项当作小量。

不能再免费交换外层 sup_sigma 与 inf_Y。交换后的界精确等于两倍输出信息半径

\[
2\inf_{\zeta>0,\operatorname{Tr}\zeta=1}
\max_{\psi\ \mathrm{pure}}D(K\psi\Vert\zeta).
\tag{5.7}
\]

证明：对纯 psi，sup_sigma Tr psi H_sigma=−2S(Epsi)，由 (5.2) 上界及平滑纯态达到。再用纯输出 S(Epsi)=S(Kpsi)、zeta=2^Y/Tr2^Y。恒等信道 a=log d，而交换界为 2log d，已经存在广延松弛。这是方法范围例，不是原固定 p>0 的最优间隙定理。

## 6. 原实际模型的开秩势垒与近纯阈值

实际 p>0 下，Bob 输出对所有输入一致满秩。若 rho_epsilon=(1−epsilon)rho+epsilon sigma 打开输入核，令 q_A=Tr Pi_ker(rho) sigma>0，q_E=Tr Pi_ker(Erho) E sigma≥0。零本征值的一阶扰动给

\[
S(\rho_\epsilon)-S(\rho)=q_A\epsilon\log_2(1/\epsilon)+O(\epsilon),
\]

环境同理，Bob 因满秩只有 O(epsilon) 项。因此

\[
\boxed{t_K(\rho_\epsilon)-t_K(\rho)
=-(q_A+2q_E)\epsilon\log_2(1/\epsilon)+O(\epsilon).}
\tag{6.1}
\]

无穷小开秩不提供普适正信用。

还可以对所有近纯输入给统一的显式版本。实际 N_p=lambda id+(1−lambda)replacer，所以

\[
K_n(\rho)\ge\mu I_{2^n},\qquad \mu=(2p/3)^n.
\tag{6.2}
\]

取谱分解 rho=(1−epsilon)|psi><psi|+epsilon sigma，sigma 与 psi 正交。沿 Bob 混合路径，本征值≥mu，熵导数范围给

\[
S(K\rho)-S(K\psi)\le\epsilon\log_2(1/\mu)
=\epsilon n\log_2(3/(2p)).
\]

环境凹性及纯输入 S(Epsi)=S(Kpsi)≤n 给 Delta S_E≥−epsilon n；输入谱熵为 h2(epsilon)+epsilon S(sigma)。合成得

\[
\boxed{t_{K_n}(\rho)
\le2\epsilon n[\log_2(3/(2p))+1]-h_2(\epsilon).}
\tag{6.3}
\]

因此只要 0<epsilon≤2^(−2n[log₂(3/(2p))+1])，所有此类混态均有负得分，而纯态得分0。阈值随 n 指数小，不是算法复杂度下界。

另一方面，物理 N_p^⊗n unital，故 S(Kpi_n)≥log d_n；环境 Pauli 概率 dephasing 后熵是 nh4(p)，所以 S(Epi_n)≤nh4(p)。因此

\[
\boxed{a_n\ge t_K(\pi_n)\ge\log_2d_n-2nh_4(p).}
\tag{6.4}
\]

h4(p)<1/2 时大 n 有正广延比较值。这说明实际模型同时存在近纯局部势垒和远处正得分输入，不能期待无穷小局部改进自动解决全局选择。

更一般地，对任何秩≤r 的实际得分最大态 rho，(5.1) 的 M_sigma_nu→t_K(rho) 当 nu→0。代理最大态若在 supp rho 外保留固定质量，log sigma_nu 使代理趋于−∞；故聚点回到原支持，再由 F≤t 与上半连续性完成上界，根贴合给下界。完整证明见 C46–48。这不排除有限幅度比较，但排除了无限缩小平滑即自动逃离陷阱的推理。

## 7. 量子记忆与多位置累计：两个实际范围障碍

共同 CP packing 的每支输入效应为标量，因而 rho_(A2RH)=rho_(A2R)⊗p_H。它的输出条件相关不能直接当成未触及输入的 steering，也不能直接作为 (5.4) 的局部准备信用。

单物理 qubit Q、其余 Bob 系统 C 满足一个完整参考估计：若仅给 Q 施加 N_h=lambda id+(1−lambda)replacer，互信息关于该混合通道凸，且 replacer 后 I(R:Q|C)=0，故

\[
I(R:Q\mid C)_{N_h}\le\lambda I(R:Q\mid C),\qquad
\sum_aJ_{Q,a}\ge4I(R:Q\mid C).
\tag{7.1}
\]

但不能推 sum_j I(R:B_j|B_neq_j) 控制 I(R:B)。B/E 给出完整实际 singlet 构造：用两个正交四 spin singlet psi0,psi1，取 n=4L 的参考纯化 (|0>psi0^⊗L+|1>psi1^⊗L)/sqrt2。Bob 条件输出不同，环境条件输出也不同（实际 Pauli complement 单射）。两者各自可指数精度判别重复标签；RB 非对角块迹范数为 F(eta0,eta1)^L，故完整参考态指数逼近经典重复标签态。去掉任意一个物理输出仍有 L−1 个完整块，因而

\[
I(R:B)\to1,\qquad
\sum_j I(R:B_j\mid B_{\ne j})\to0.
\tag{7.2}
\]

全参考的连续性只依赖 dim R=2，完整误差在 agents/weighted.md。该输入 Ic→0、t→−1，远离正净收益竞争区；它否定的是无条件多位置覆盖，不反驳原 tight 目标。

另一实际障碍针对直接套 GEAT。四 spin 的 psi0=singlet12⊗singlet34，psi1=两个 triplet 耦合为总 singlet。它们单 spin 边缘均 pi，所以加第1位噪声后的 E1 相同；pair12 边缘不同，实际补信道张量单射使 E1E2 不同。因此不存在只从 E1 生成 E1E2 的通道同时再现此真实可达族。把剩余输入作为 secret memory、仅把已产生浴作为 conditioning 的朴素非信号条件不成立。扩大 conditioning 可以恢复正确描述，但尚未得到低成本闭合。完整证明见 agents/audit.md。

## 8. 一般有限得分转换：不必再独立猜测同块 beta 尺度

定义 c_n=max Ic(K_n,rho)、beta_n=c_n−a_n。仍有

\[
R_\to-a_n/n=(R_\to-c_n/n)+\beta_n/n.
\tag{8.1}
\]

借用 Berta–Cheng–Yao [arXiv:2602.17430v2](https://arxiv.org/html/2602.17430v2) Theorem3 的相对熵 decoupling，可直接推出本题的有限得分转换，而无需先解码再使用带维数罚的连续性估计。

给任意实际有限块输入 rho，记 omega_RBE 为纯化输出，0<s<1，

\[
h_s=-\widetilde D_{1+s}(\omega_{RE}\Vert I_R\otimes\omega_E),\qquad
g_s=\sup_{x>0}\frac{\log_2(1+x)}{x^s}.
\tag{8.2}
\]

这里固定第二参数 omega_E，未对条件态额外优化。对任意整数 k,M≥1，

\[
\boxed{a_{kn}\ge\max\{0,\log_2M-4g_s M^s2^{-ks h_s}\}.}
\tag{8.3}
\]

证明：把 R^⊗k 零填充到 M 的整数倍维数，随机酉后用等秩 M 单 Kraus 正交分块测量，保留块标签 H 与块内参考 C。外部定理及该测量的 Choi 条件熵 −log M 给存在 U 使

\[
\mathcal D_U=D(\zeta_{CHE}\Vert\pi_C\otimes\pi_H\otimes\omega_E^{\otimes k})
\le2g_sM^s2^{-ks h_s}.
\]

逐经典旗标展开，

\[
\mathcal D_U=D(p_H\Vert\pi_H)+\sum_hp_h[\log M-S(C)_h+I(C:E)_h+D(\zeta_E^h\Vert\omega_E^{\otimes k})].
\]

每项非负，而分支输入得分为 S(C)_h−2I(C:E)_h，故平均得分≥log M−2D_U。选择不低于平均的叶输入；A_n^⊗k⊂A_kn，真实噪声限制恰是 K_n^⊗k，所以该叶是合法比较态。参考测量只用于证明输入存在，不给原操作任务增加访问 R 或免费后选择权限。完整出处、Choi 计算和所有边界见 agents/scales.md D11–22。

若 h_s>r>0，取 M=floor 2^(kr)，则

\[
\frac{a_{kn}}{kn}\ge\frac rn-\frac{1+4g_s2^{-ks(h_s-r)}}{kn}.
\tag{8.4}
\]

给定有限态可以有效计算这些量，h_s→Ic 当 s↓0。于是若另有实际全局 converse U≥R，便有

\[
0\le R-a_{kn}/(kn)\le U-r/n+\frac{1+4g_s2^{-ks(h_s-r)}}{kn}.
\tag{8.5}
\]

它没有提供未知 U，也没有控制 R−c_n/n；意义是把外层转换这一部分变为明确有限公式。无需把同一块长 beta 的最优渐近式当作必须先解决的额外任务。

### 8.1 谱无关的 Rényi 逼近与统一两尺度定理

上述 h_s 的收敛还可以完全显式化。对任意 rho_RE、d=dim R≥2，令 sigma=I_R⊗rho_E、L=ln(2d)，则

\[
\boxed{h_s\ge I_c-C_ds,\qquad C_d=\frac{8e}{\ln2}L^2,\quad 0<s\le\frac1{4L}.}
\tag{8.7}
\]

这里 Ic=−D(rho_RE||sigma)，在纯 RBE 处恰是信道相干信息。证明如下。R 上 d² 个 Weyl 酉的求和包含原态，给 rho≤d sigma。在相应本征基的 Nussbaum–Szkoła 概率 P_ij=rho_i|<i|j>|² 下，令 Z=ln rho_i−ln sigma_j，则

\[
\mathbb E e^Z=\operatorname{Tr}\rho^2\sigma^{-1}\le d,\quad
\mathbb E e^{-Z}=\operatorname{Tr}\Pi_{\rho}\sigma\le d,\quad
|\mathbb EZ|\le\ln d.
\]

所有逆只在共同支持上取；第一上界由 rho≤d sigma，后两步用 trace sigma=d 和 Jensen。由 E exp|Z|≤2d，设 X=Z−EZ，则

\[
\mathbb E e^{|X|/(2L)}\le e,\qquad
\mathbb E|X|^j\le e\,j!(2L)^j.
\]

当 2Ls≤1/2，Taylor 展开并用 EX=0，得

\[
\ln\mathbb E e^{sX}\le8eL^2s^2.
\]

这给 Petz Rényi D_(1+s)−D≤C_ds。Araki–Lieb–Thirring 不等式给 sandwiched Rényi≤Petz Rényi，故取负号得到 (8.7)。没有环境维数或输入谱地板。

由此得到本轮最直接的统一长度转换：对全部偶数 n≥2 和整数 k≥1，

\[
\boxed{\frac{a_{kn}(p)}{kn}\ge\frac{c_n(p)}n
-\frac{C_0}{\sqrt{k}}-\frac1{kn},\qquad
C_0=4e+16e^{-e/2}<15.}
\tag{8.8}
\]

证明取 c_n 的实际优化器；若 c_n=0 结论由 a≥0 直接成立。否则其参考维数至少2，可嵌入 d_n。令 L=ln(2d_n)、s=1/(4Lsqrt(k))、r=c_n−2C_ds。若 r≤0，c_n≤2C_ds，故所需下界仍由 a≥0 成立。若 r>0，(8.7) 给 h_s−r≥C_ds，且

\[
ks(h_s-r)\ge kC_ds^2=\frac e{2\ln2}.
\]

又 g_s≤1/(sln2)，代入 (8.4)，得到

\[
\frac{c_n}n-\frac{a_{kn}}{kn}
\le\frac{[4e+16e^{-e/2}]L}{n\ln2\sqrt{k}}+\frac1{kn}.
\]

singlet 维数 d_n≤2^(n−1)，所以 L≤nln2，证明 (8.8)。该平方根是从指数估计与相对熵得分转换推出，不是对原 G_n 尾部的幂律猜测。没有声称 C_0 最优。

因此还严格有

\[
\boxed{\frac{\beta_{kn}}{kn}\le
\left(\frac{c_{kn}}{kn}-\frac{c_n}n\right)
+\frac{15}{\sqrt{k}}+\frac1{kn},}
\tag{8.9}
\]

\[
\boxed{R-\frac{a_{kn}}{kn}\le
\left(R-\frac{c_n}n\right)+\frac{15}{\sqrt{k}}+\frac1{kn}.}
\tag{8.10}
\]

这消除了必须先猜出同块 beta_n 渐近式的必要性：给定任何有限相干信息下值，其更大合法块得分损失有统一控制。R−c_n/n 的有效 converse 仍未知，故 (8.10) 不是最终有效尾界。

不要求整除也可以。对任意偶数 N≥n，取 k=floor(N/n)，剩余偶数位置直接补合法纯 singlet 对；其得分为0且全部仍受实际噪声。因此 a_N≥a_kn。用 c_n/n≤1 和余数<n，得宽松而显式的

\[
\boxed{R-\frac{a_N}{N}\le
\left(R-\frac{c_n}{n}\right)
+\frac{C_0}{\sqrt{\lfloor N/n\rfloor}}+\frac{n+1}{N}.}
\tag{8.10a}
\]

若某 n 已有可计算上证书 U_n≥R 和有限下证书 L_n≤c_n/n，可将第一括号替为 U_n−L_n。只要这些证书能趋紧，(8.10a) 就提供最终率的有效长度控制。当前缺的是趋紧的全局上证书，不是有限转换公式。

### 8.2 相干信息嵌入中的共同旗标

一个有用但不闭合的字典：若 E_(1/3) 是作用于整个 Bob 输出的擦除信道，F_K=E_(1/3)K，则 Ic(F_K,rho)=t_K(rho)/3。联合 b_n 对应共同擦除旗标，不是 F_K⊗F_K 的独立旗标。两者差恰为

\[
I_c(E_{1/3}(K\otimes K),\tau)-I_c(F_K\otimes F_K,\tau)
=\frac29[I(B_1:B_2\mid R)-I(B_1:B_2)].
\tag{8.11}
\]

它可广延，不能按旗标位数视为常数成本。故把得分嵌入相干信息也不会自动继承张量化。

## 9. 有效尾界的量词与当前准确缺口

固定可计算 p 时，有限 a_n、b_n、c_n 都原则上可认证计算。输入 half-trace 距离≤epsilon≤1/2 时，逐项熵连续性给

\[
|t_K(\rho)-t_K(\sigma)|\le7n\epsilon+5h_2(\epsilon).
\tag{9.1}
\]

系数来自输入≤2^n、Bob=2^n、物理浴≤4^n；有限有效网结合有限矩阵熵计算即可。它可能极昂贵，不是可扩展算法。

在继承归约 (1.5) 及 T_f 有效界成立的前提下，下列算法存在性等价：固定 p 的 R 是可计算实数；存在可计算消失的 T_G 上界并能有效找到达到给定精度的块长。正向用有限 a_n 和两尾界夹 R；反向用 R 的认证上近似减去 a_n/n 的认证下近似夹 T_G，沿 dyadic 搜索必终止。这不是一般容量不可计算性的断言，也不是原模型不可解定理。

常数成本 reduction、超可加性、有限值可计算和定性极限本身仍不足以给有效尾部。D25–27 给出一个不可计算极限的纯标量解析例；其不具备真实 K_n 结构，不能误当原模型反例。

本轮尚未证明：净联合竞争者的同一批参考核，在多位置和不同优化剖面间受到足够的共同约束，使积分优势在扣除初始熵价格及局部重优化后具有可累计的剩余上界。单坐标形状、单坐标最优响应单调和同输入正性已经可控；(3.7) 的共同优化问题、相关参考态的外层选择及有限 C_Z 的分配仍未控制。

若得到 G_N≤e_N，还须给出 sum_j e_(2^jn)/(2^(j+1)n) 的可计算消失上界；e_N=o(N) 单独不够。若使用势函数，必须从有限物理量独立定义并证明其边界和误差，不能把未知未来 T_G 改名为势函数。无限有符号积分与尺度求和不能未经绝对控制就交换。

## 10. 文献、核查与数值边界

本轮先按机制跨领域检索；不声称重新全文阅读今年全部 quant-ph/math。每路报告列出实际读取章节和未能迁移的条件。

| 一手来源 | 本轮用途 | 没有因此获得的结论 |
|---|---|---|
| Beigi–Mehrabi, 2610.28902v1, §6.1–6.4 | 二元 pinching 积分、熵赋值与 qubit tensorization | scalar 输出熵下界不能直接相减成参考敏感 converse |
| Arqand–Tan, 2502.02563v4, §3、§4.3、Appendix A | 边缘约束 channel conditional entropy 与顺序链式的精确量词 | 不允许直接混用 secret quantum memory 与逐轮实际边缘约束 |
| Fawzi et al., 2502.01611v3 | multi-index Schatten 范数、稳定化条件熵加性 | 不是本题 signed t 的现成加性 |
| Berta–Cheng–Yao, 2602.17430v2, Theorem3 | 相对熵 decoupling 的外部有限定理 | Haar-achievability 不能当任意编码全局 converse |
| Hirche–Reeb, 1706.09752 | 量子侧信息组合的证明方法与范围 | 不把独立 binary/cq 假设外推到任意跨块输入 |
| Salek–Hayashi, 2610.18785v1 | 非凸熵优化中的相对熵代理与驻点范围 | 单调迭代与凹内层不认证外层全局最优 |
| Koßmann–Wilde, 2410.16362v2 | 有限 channel relative entropy 积分／SDP 证书范围 | 有限块可认证计算不提供无限块有效尾界 |

内部五路交叉核查已覆盖有限旗标价格、BKM 余项、坐标凸性、正核与形状界、凹代理及外层松弛、有限得分转换。各 agent 详细记录审核范围。多模型一致不替代数学证明或外部独立评审。

只做一个实际 K4、p=0.137 的固定输入和固定单 Pauli 方向身份检查，无优化扫描：Phi 积分残差约1.64e−15，J 积分残差约1.04e−14，代理相对熵恒等式残差约7.99e−15；有限得分损失0.250849位于解析区间[0.090467,0.331185]。数据、代码在 verification/。这是双精度核对，不是有向区间认证、容量上下界或渐近证据。

## 11. 继续研究的最小交接

优先使用有限价格 (2.2)–(2.5)、正核 (4.4)–(4.7) 和代理信用 (5.4)。下一条真正有价值的新不等式必须同时处理同一个输入／实际操作的核、外部局部比较及多方向共同选择，而非各自再证明一个正性。

可接受的突破有：实际模型中的可累计净上界；直接有效全局 converse 加有限转换；或对某条明确候选桥梁的实际一般块长反例。单独完善局部表示、增加低阶矩或拟合尾幂不算主目标闭合。

**目前完成的是实际单方向与有限重优化接口的严格控制；尚缺跨位置、跨剖面、跨优化输入的共同约束。最终 tight m/n 仍是开放结论。**
