# 第34轮：共同信息价格、真实浴压缩与可认证容量上界

日期：2026-10-25。目标：原单向任务的 tight \(m/n\)。本轮采用五个并行研究方向，并由主控整合；主要证明经另一方向独立复算。所有结果仍需外部同行复核，不作文献优先权声明。

**本轮没有证明最终 tight 率，也没有证明共同价格 \(h_n+\mathfrak t_n=o(n)\)，没有新增原操作率的认证数值。** 已完成的推进是：完整可降级扩展族的反降级浴压缩表述；固定辅助维数下的线性半正定可行性；含误差的完整容量上证书；同扩展平坦、忠实输入正规形；实际自旋分布的精确公式与受控截断；以及对一个 Pauli 零元松弛家族的严格筛选。

新增自旋尾界控制的是**证书结构截断误差**，不是此前联合收益 \(G_n\) 的尾界。真正未知的共同价格仍被明确保留。

## 1. 模型、符号与继承接口

所有信息量用 \(\log_2\)，概率指数中的 \(\ln\) 是自然对数。固定任意
\[
0<p<\frac14,\qquad
\mathcal N_p(\rho)=(1-p)\rho+\frac p3\sum_{a=x,y,z}\sigma_a\rho\sigma_a,
\qquad \lambda=1-\frac{4p}{3}.
\tag{34.1}
\]
不固定 \(p=1/5\)。偶数 \(n\ge4\) 的完整 singlet 输入空间和实际信道为
\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\quad
d_n=\frac1{n/2+1}\binom n{n/2},\quad \pi_n=I_{A_n}/d_n,
\]
\[
K_n=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}:A_n\to B_n,\qquad
\mathcal E_n=K_n^c:A_n\to E_n,\quad \dim B_n=2^n.
\tag{34.2}
\]
\(V_n\) 保留全部 singlet 重数，\(\mathcal E_n\) 是完整实际补信道。\(R\) 是完整纯化参考，原操作率写作 \(R_*\)，剩余环境信道写作 \(\mathcal L\)，不与历史中的联合收益 \(G_n\) 混用。

\[
I_c(K,\rho)=S(K\rho)-S(K^c\rho),\quad
c_n=\max_\rho I_c(K_n,\rho),\quad q_n=Q(K_n),
\]
\[
a_n=\max_\rho\{2I_c(K_n,\rho)-S(\rho)\}.
\tag{34.3}
\]

以下为第31—33轮的**继承结果**，本轮不重新证明原 noisy-EPR 任务的全部操作归约：
\[
R_*=Q(\mathcal N_p)=\lim_n\frac{a_n}{n},\qquad \frac{c_n}{n}\to R_*,
\]
\[
0\le R_*-\frac{q_n}{n}\le E_F(n),\quad
E_F(n)=\frac{32(1+\sqrt2)}{\sqrt n}
+\frac{9[\log_2(n+1)+1]}n,
\]
\[
\frac{a_{kn}}{kn}\ge\frac{c_n}{n}-\frac{15}{\sqrt k}-\frac1{kn}.
\tag{34.4}
\]
因此，任何**完整容量**上证书 \(U_n\ge Q(K_n)\) 和合法下值 \(L_n\le c_n\) 给
\[
\boxed{
0\le R_*-\frac{a_{kn}}{kn}
\le\frac{U_n-L_n}{n}+E_F(n)+\frac{15}{\sqrt k}+\frac1{kn}.
}
\tag{34.5}
\]
单次使用或固定使用次数的优化上界，若未覆盖正则化容量，不能代入 \(U_n\)。

## 2. 同一个扩展、同一个输入上的共同价格

固定实际 Stinespring \(W:A_n\to B_nE_n\)。浴等距 \(J:E_n\to FG\) 给扩展 \(M_J:A_n\to B_nF\)，其 Bob 边缘为 \(K_n\)，补信道为 \(\mathcal L_J:A_n\to G\)。可降级要求真正 CPTP 的 \(\mathcal D:B_nF\to G\) 满足 \(\mathcal D M_J=\mathcal L_J\)。

对扩展作 \(S_n\) 轨道平均、向扩展 Bob 和环境复制同一个标签，保持原 Bob 边缘和可降级性。完整 singlet 上的 \(S_n\) 表示是不可约 Specht 表示 \((n/2,n/2)\)。可降级相干信息凹，故平均后的扩展由 \(\pi_n\) 优化：
\[
U_J=Q(M_J)=I_c(M_J,\pi_n).
\tag{34.6}
\]
这是上证书扩展的构造，不给原协议免费 twirl 输入。

对同一个平均后扩展定义
\[
h_J(\omega)=I(R:F\mid B_n)_\omega,
\]
\[
\mathfrak t_J(\omega)
=D(M_J\omega\Vert M_J\pi_n)
-D(\mathcal L_J\omega\Vert\mathcal L_J\pi_n)\ge0.
\tag{34.7}
\]
后一个非负性来自降级器 DPI。协变性及不可约性使各输出参考对数的输入线性期望为常数，因此
\[
U_J-I_c(M_J,\omega)=\mathfrak t_J(\omega).
\]
又由纯化下相干信息增量 \(I_c(M_J,\omega)-I_c(K_n,\omega)=I(R:F\mid B_n)\)，得
\[
\boxed{g_J(\omega):=U_J-I_c(K_n,\omega)
=h_J(\omega)+\mathfrak t_J(\omega).}
\tag{34.8}
\]

令 \(U_{\rm deg}(K_n)\) 为全部有限维可降级输出扩展的容量下确界。严格有
\[
\inf_{J,\omega}g_J(\omega)=U_{\rm deg}(K_n)-c_n.
\tag{34.9}
\]
所以本轮目标是这个特定完整上界族能否渐近趋紧。纯输入可能 \(h=0\) 但 \(\mathfrak t\) 很大；\(\pi_n\) 有 \(\mathfrak t=0\) 但 \(h\) 可能广延。必须处理两者之和。

## 3. 精确核心改写：实际环境的反降级压缩

固定实际 Choi 纯化
\[
|\Omega\rangle_{RB_nE_n}=(I_R\otimes W)|\Phi_{d_n}\rangle,\qquad
\Omega_R=\pi_n.
\tag{34.10}
\]
任意有限维 CPTP 浴处理 \(\Lambda:E_n\to G\) 的 Stinespring \(J:E_n\to FG\) 给
\[
\mathcal L_\Lambda=\Lambda\mathcal E_n,\quad
M_\Lambda^c=\mathcal L_\Lambda,\quad \operatorname{Tr}_F M_\Lambda=K_n.
\tag{34.11}
\]
反过来，任意输出扩展的纯化是原 \(K_n\) 的另一个 Stinespring，由唯一性来自原实际浴的等距后处理。因此该参数化覆盖完整扩展族。

由互补性直接得到
\[
\boxed{M_\Lambda\text{可降级}\iff
\Lambda\mathcal E_n\text{反降级}.}
\tag{34.12}
\]
只要求复合信道反降级，不能额外强迫 \(\Lambda\) 本身反降级。

令 \(\tau_{RG}=(\mathrm{id}_R\otimes\Lambda)\Omega_{RE_n}\)。纯化给
\[
I_c(M_\Lambda,\pi_n)
=S(RG)_\tau-S(G)_\tau
=S(R\mid G)_\tau=\log_2d_n-I(R:G)_\tau.
\tag{34.13}
\]
任何原始可降级 \(M\) 可按第2节平均，使其容量恰为原 \(I_c(M,\pi_n)\)：平均后相干信息为各 \(I_c(M,U_g^\dagger\rho U_g)\) 的均值，凹性将它界于 \(I_c(M,\pi_n)\)，在 \(\pi_n\) 处取等。因此
\[
\boxed{
U_{\rm deg}(K_n)
=\inf_{\Lambda:\Lambda\mathcal E_n\ {\rm anti}}S(R\mid G)_\tau
=\log_2d_n-\sup_{\Lambda:\Lambda\mathcal E_n\ {\rm anti}}I(R:G)_\tau.
}
\tag{34.14}
\]
辅助维数 \(g=\dim G\) 尚无已证统一截断。这个式子是精确改写，没有算出最优值。

同一分裂的参考输入价格为
\[
h_J(\pi_n)=I(R:E_n)_\Omega-I(R:G)_\tau.
\tag{34.15}
\]
物理问题因而变为：为了让剩余环境可广播，至少要删除多少真实参考相关；原信道的输入优化优势能否吸收这份删除价格？这里允许相干浴处理，没有把环境强行经典化。

## 4. 一个全局对称 Choi 扩展与线性 SDP 可行性

信道 \(\mathcal L:A_n\to G\) 反降级，当且仅当归一化 Choi \(\tau_{RG}\) 有
\[
\Theta_{RGG'}\succeq0,\quad G'\simeq G,\quad
\mathsf S_{GG'}\Theta\mathsf S_{GG'}=\Theta,\quad
\operatorname{Tr}_{G'}\Theta=\tau,\quad \Theta_R=\pi_n.
\tag{34.16}
\]
证明：反降级器作用在 Stinespring 环境上，产生两个边缘同为 \(\mathcal L\) 的广播信道，再交换平均。反向，\(d_n\Theta\) 是广播 CPTP 信道的 Choi；第二份输出是 \(\mathcal L\) 的输出扩展，故来自其完整环境后处理，即为反降级器。该证明适用于任意有限维，不套用 qubit 谱判据。

弱单调性给
\[
2S(R\mid G)_\tau
=S(R\mid G)_\Theta+S(R\mid G')_\Theta\ge0.
\tag{34.17}
\]

固定 \(g\)，以未归一化 \(C_\Lambda\) 和 \(\Theta\) 为变量：
\[
C_\Lambda\succeq0,\quad \operatorname{Tr}_G C_\Lambda=I_{E_n},\quad
\Theta\succeq0,\quad \mathsf S\Theta\mathsf S=\Theta,
\]
\[
\operatorname{Tr}_{G'}\Theta
=\mathcal T_\Omega(C_\Lambda)
:=(\mathrm{id}_R\otimes\Lambda)\Omega_{RE_n}.
\tag{34.18}
\]
\(\mathcal T_\Omega\) 已知且线性。全部约束均为线性等式加半正定条件，固定 \(g\) 时迹固定、可行域紧。它消除了直接优化 \(J,\mathcal D\) 的双线性可行性。

**实际环境像约束 \(\mathcal T_\Omega\) 不可删除。** 任意二可扩展态未必来自实际浴。目标 \(S(R\mid G)\) 是凹函数，在该凸集上最小化仍非凸；没有得到全局最优算法。

## 5. 条件熵切平面给出每个有限可行点的完整容量证书

固定忠实锚态 \(\sigma_{RG}>0\)，定义
\[
\ell_\sigma(\tau)
=-\operatorname{Tr}\tau[
\log_2\sigma_{RG}-I_R\otimes\log_2\sigma_G].
\tag{34.19}
\]
直接展开相对熵、再用部分迹 DPI：
\[
\boxed{
\ell_\sigma(\tau)-S(R\mid G)_\tau
=D(\tau\Vert\sigma)-D(\tau_G\Vert\sigma_G)\ge0.
}
\tag{34.20}
\]
不要求对易。固定 \(g,\sigma\) 后，最小化 \(\ell_\sigma\) 加式（34.18）是线性 SDP；任何认证的**原始可行值** \(v\) 均给
\[
\boxed{Q(K_n)\le S(R\mid G)_\tau\le v.}
\tag{34.21}
\]
第一步使用第3节合法对称化扩展。最小化 SDP 的**对偶下值不能单独作为容量上界**。未认证正性、CPTP 和边缘约束的浮点点也不够。

对可行 \(\tau\) 取
\[
\sigma_\nu=(1-\nu)\tau+\nu\pi_R\otimes\pi_G,\qquad0<\nu<1.
\]
因 \(\sigma_\nu\succeq(1-\nu)\tau\)，算子对数单调性给
\[
0\le\ell_{\sigma_\nu}(\tau)-S(R\mid G)_\tau
\le D(\tau\Vert\sigma_\nu)\le-\log_2(1-\nu).
\tag{34.22}
\]
无维数成本。固定 \(g\) 时由紧性、连续性及该平滑，
\[
\inf_{\sigma>0}\min_{(34.18)}\ell_\sigma(\tau)
=\min_{\substack{\dim G=g\\ \Lambda\mathcal E_n\ {\rm anti}}}
S(R\mid G)_\tau.
\tag{34.23}
\]
再对所有有限 \(g\) 取下确界恰为 \(U_{\rm deg}(K_n)\)。但锚遍历、维数增长均无有效逼近模数，也未证明 \(U_{\rm deg}-c_n=o(n)\)。

在同一输入上，
\[
v-I_c(K_n,\omega)
=h_J(\omega)+\mathfrak t_J(\omega)
+D(\tau\Vert\sigma)-D(\tau_G\Vert\sigma_G),
\tag{34.24}
\]
所以线性证书和共同价格处在同一本账中。

## 6. 不可约协变性消除 Choi 到 diamond 的维数放大

设 HP 映射 \(\Delta\) 满足
\(\Delta\operatorname{Ad}_{U_g}=\operatorname{Ad}_{T_g}\Delta\)，其中输入表示不可约，\(C_\Delta\) 是未归一化 Choi。则
\[
\boxed{\|\Delta\|_\diamond
=\frac1d\|C_\Delta\|_1
=\|(\mathrm{id}\otimes\Delta)(\Phi_d)\|_1.}
\tag{34.25}
\]
证明：\(C_\Delta\) 是 Hermitian，且与 \(\overline U_g\otimes T_g\) 对易；绝对值也如此。Schur 引理给
\(\operatorname{Tr}_{\rm out}|C_\Delta|=(\operatorname{Tr}|C_\Delta|/d)I\)。
HP diamond SDP 的对偶写为最小 \(\mu\)，使
\[
C_\Delta=M_+-M_-,\quad M_\pm\succeq0,\quad
\operatorname{Tr}_{\rm out}(M_++M_-)\preceq\mu I.
\]
取 Choi 正负部分给上界 \(\|C_\Delta\|_1/d\)；最大纠缠测试达到相同下界。证毕。

这是已有协变 Choi 模拟结构的直接范数推论，本轮不声称首创。一般非协变映射仍可有维数放大：常量输出信道与仅在一个输入基态上改变输出的测量制备信道，diamond 距离为 \(2\)，归一化 Choi 距离为 \(2/d\)。

对实际 \(K_n,\mathcal E_n\)，将候选降级器协变平均，两种误差均不增；平均后残差满足式（34.25），故
\[
\inf_{\mathcal D}\|\mathcal E_n-\mathcal D K_n\|_\diamond
=\inf_{\mathcal D}\|
(\mathrm{id}\otimes[\mathcal E_n-\mathcal D K_n])(\Phi_{d_n})\|_1.
\tag{34.26}
\]
结合继承的不可降级缺陷及恢复价格界，
\[
h_J(\pi_n)\ge
\frac{\epsilon_{\rm deg}(K_4)^2}{16\ln2}>0.
\tag{34.27}
\]
不再有 \(d_n^{-2}\) 因子。但它只是固定 \(p\) 的正常数，不否定归一化共同价格趋零，也不说明原 \(K_n\) 趋于可降级。

## 7. 近似反降级浴压缩的稳健全容量证书

给真正 CPTP 的 \(\Lambda:E_n\to G\)，令
\(\tau=(\mathrm{id}\otimes\Lambda)\Omega_{RE_n}\)。另给真正 PSD、交换对称且**精确**满足 \(\Theta_R=\pi_n\) 的 \(\Theta_{RGG'}\)，记
\[
\tau'=\operatorname{Tr}_{G'}\Theta,\quad
\|\tau-\tau'\|_1\le\delta,\quad
\gamma=\min\{2,2\sqrt\delta\}.
\tag{34.28}
\]
定义
\[
w(x)=(1+x)h_2\!\left(\frac{x}{1+x}\right),\qquad
\beta_b(\gamma)=\gamma\log_2b+w(\gamma/2).
\tag{34.29}
\]
则
\[
\boxed{Q(K_n)\le S(R\mid G)_{\tau'}+2\beta_{2^n}(\gamma).}
\tag{34.30}
\]

证明包含三步。

**第一步：单 Choi 误差变为全信道误差。**
\(\tau'\) 定义反降级 CPTP 信道 \(\mathcal L'\)。对实际 \(\mathcal L=\Lambda\mathcal E_n\) 和 \(\mathcal L'\) 同时作复制标签的轨道平均：
\[
\overline{\mathcal L}(\rho)=
\frac1{|S_n|}\sum_g\mathcal L(U_g^\dagger\rho U_g)\otimes|g\rangle\langle g|.
\tag{34.31}
\]
另一信道同理。两者共同协变；Choi 残差是原残差的参考酉共轭直和，迹范数不变，式（34.25）给 diamond 距离至多 \(\delta\)。实际平均仍来自原浴处理，其补信道 \(\overline M\) 有后处理精确得到 \(K_n\)。比较信道的反降级性由广播两边复制同一标签保留。

**第二步：对互补信道使用 Stinespring 连续性。**
存在共同输出空间 \(Z\) 的等距嵌入，使
\[
\|\overline M_Z-\overline M'_Z\|_\diamond\le\gamma.
\]
\(\overline M'\) 可降级。将原 Bob 后处理延拓到 \(Z\)：在原嵌入子空间内作用原后处理，正交补输出固定 Bob 态，得 CPTP 的 \(\mathcal P:Z\to B_n\)。于是
\[
\mathcal P\overline M_Z=K_n,\quad
K'_n=\mathcal P\overline M'_Z,\quad
\|K_n-K'_n\|_\diamond\le\gamma.
\tag{34.32}
\]

**第三步：只付最终 Bob 维数的容量连续性。**
任意 \(N,N':A\to B\) 的 diamond 距离至多 \(\gamma\) 时，逐个替换 \(m\) 次使用中的一个局部信道。除该 Bob 输出外的边缘相同；Bob 总熵差和参考-Bob 总熵差分别是条件熵差，每项至多 \(\beta_{\dim B}(\gamma)\)。因此
\[
|I_c(N^{\otimes m},\rho)-I_c((N')^{\otimes m},\rho)|
\le2m\beta_{\dim B}(\gamma).
\]
优化、正则化给
\[
|Q(N)-Q(N')|\le2\beta_{\dim B}(\gamma).
\tag{34.33}
\]
而不可约协变、可降级比较信道由 \(\pi_n\) 优化，
\(Q(\overline M')=S(R\mid G)_{\tau'}\)；群标签条件熵平均后恰抵消。由
\(Q(K'_n)\le Q(\overline M')\) 得式（34.30），证毕。该证明包含任意参考与跨使用纠缠。

归一化误差为
\[
\frac{2\beta_{2^n}(\gamma)}n
=2\gamma+\frac{2w(\gamma/2)}n.
\tag{34.34}
\]
没有 \(d_n,\dim G,n!\) 的额外维数因子。

固定 \(g,\sigma,\bar\delta\)，以 \(C_\Lambda,\Theta,Z_\pm\) 为 SDP 变量；保留正性、CPTP、交换对称、\(\Theta_R=\pi_n\)，并要求
\[
\tau-\tau'=Z_+-Z_-,\quad Z_\pm\succeq0,\quad
\operatorname{Tr}(Z_++Z_-)\le\bar\delta.
\tag{34.35}
\]
任意认证原始可行值 \(v=\ell_\sigma(\tau')\) 给
\[
\boxed{\widehat U_n=
v+2\beta_{2^n}(\min\{2,2\sqrt{\bar\delta}\})\ge Q(K_n).}
\tag{34.36}
\]
锚算符若有认证算子范数误差 \(\eta\)，再加 \(\eta\)。允许的近似仅是式（34.35）的边缘残差，不能把未经认证的 PSD、TP 或参考边缘误差包含进去。

## 8. 同扩展平坦化和忠实两值谱输入

对固定同一 \(J,\mathcal D,U_J\)，任意有限分解 \(\rho=\sum_xp_x\rho_x\) 的精确账本是
\[
\sum_xp_xg_J(\rho_x)
=g_J(\rho)+\chi_B-\chi_E
\le g_J(\rho)+H(p).
\tag{34.37}
\]
这里的 \(\chi\) 来自同一输入 ensemble。至少一支满足右端界；分支选择只是构造比较输入，不是原任务的免费后选择。

取
\[
\delta_n=\Delta_n=n^{-2},\quad
L_n^{\rm box}=\left\lceil n^2[n+2\log_2n]\right\rceil+1,\quad
v_n=\frac{2^{1/n^2}-1}{2},
\]
\[
B_n^{\rm flat}
=\frac{2n\delta_n+h_2(\delta_n)}{1-\delta_n}
+\log_2L_n^{\rm box}+3nv_n+2h_2(v_n)=O(\log n).
\tag{34.38}
\]
则任意输入 \(\rho\) 存在非零投影 \(P\subseteq A_n\)、\(r=\operatorname{rank}P\)，满足
\[
\boxed{g_J(P/r)\le g_J(\rho)+B_n^{\rm flat}.}
\tag{34.39}
\]

证明：

1. 去掉小于 \(\delta_n/d_n\) 的本征值，总质量 \(t\le\delta_n\)。由式（34.37）、\(g_J\ge0\) 和 \(g_J\le2\log_2d_n\le2n\)，高谱支价格增加至多 \((2n\delta_n+h_2(\delta_n))/(1-\delta_n)\)。
2. 剩余谱按 \(-\log_2\lambda_i\) 宽度 \(\Delta_n\) 分箱，箱数至多 \(L_n^{\rm box}\)。再用式（34.37）选一箱，成本至多 \(\log_2L_n^{\rm box}\)。
3. 箱内本征值比至多 \(2^{\Delta_n}\)，与支持上的平坦态半迹距至多 \(v_n\)。实际 Bob 和完整物理浴有 \(\log\dim B_n+\log\dim E_n\le3n\)，两次熵连续性给相干信息变化至多 \(3nv_n+2h_2(v_n)\)。同一 \(U_J\) 不变，即得结论。

该证明不付扩展 \(F,G\) 的维数、不假定最优态原来平坦，也不给高效寻找 \(P\) 的算法。一般可计算实矩阵的精确谱边界判断未必可判定；明确代数输入或认证谱间隙可支持任意额外精度的有限实现。

对 \(\rho_\delta=(1-\delta)\rho+\delta\pi_n\)，同一二元 ensemble 还给
\[
g_J(\rho_\delta)
=(1-\delta)g_J(\rho)+\delta h_J(\pi_n)+\chi_E-\chi_B,
\]
\[
\boxed{g_J(\rho_\delta)\le g_J(\rho)+2\delta\log_2d_n+h_2(\delta),
\qquad \rho_\delta\succeq\delta\pi_n.}
\tag{34.40}
\]
因此可以采用忠实两值谱
\[
\omega_\delta=(1-\delta)P/r+\delta\pi_n.
\tag{34.41}
\]
该规约控制谱形状，保留投影方向的全部未知性。

由 \(I_c(K_n,\omega)\le S(\omega)\) 及
\[
I_c(K_n,\omega)-I_c(K_n,\pi_n)
=D(\mathcal E_n\omega\Vert\mathcal E_n\pi_n)
-D(K_n\omega\Vert K_n\pi_n)
\le\log_2d_n-S(\omega),
\]
若 \(g_J(P/r)\le\varepsilon\)，则
\[
\boxed{U_J-\varepsilon\le\log_2r
\le\log_2d_n-h_J(\pi_n)+\varepsilon.}
\tag{34.42}
\]
正率见证必须有指数秩，纯态或固定逻辑维数的例子不能代替目标。另付 \(\log_2(n+1)\)，可按秩的二进制分解选到 \(r=2^k\)，不限制投影几何。

## 9. 全 \(K_n\) 的无损自旋与重数结构

Bob 的 Schur–Weyl 分解为
\[
B_n=\bigoplus_{j=0}^{n/2}V_j\otimes M_{n,j},\quad
\dim V_j=2j+1,\quad
\dim M_{n,j}=\frac{2j+1}{n/2+j+1}\binom n{n/2-j}.
\tag{34.43}
\]
实际单点浴携带 \(0\oplus1\) 的 \(SU(2)\) 表示，输入为 singlet，因此协变 Stinespring 的像在 Bob—浴的总 singlet 中：
\[
W=\bigoplus_j|s_j\rangle_{V_j^B V_j^E}\otimes W_j.
\]
\(W_j^\dagger W_j=K_n^\dagger(\Pi_j)\) 与输入不可约 \(S_n\) 表示对易，故
\[
W_j^\dagger W_j=q_jI_{A_n},\qquad \sum_jq_j=1.
\tag{34.44}
\]
权重与输入无关。归一化 \(W_j/\sqrt{q_j}\) 给互补重数信道 \(K_{n,j},\mathcal E_{n,j}\)，于是包含任意参考的精确恒等式是
\[
\boxed{
K_n(\rho)=\bigoplus_jq_j\pi_{V_j}\otimes K_{n,j}(\rho),\qquad
\mathcal E_n(\rho)\simeq\bigoplus_jq_j\pi_{V_j^E}\otimes\mathcal E_{n,j}(\rho).
}
\tag{34.45}
\]
所有重数保留。两边的 \(H(q)\) 及载体熵抵消，
\[
I_c(K_n,\rho)=\sum_jq_jI_c(K_{n,j},\rho).
\tag{34.46}
\]
但所有扇区须使用同一输入，不能把右侧每项分别优化后声称相等。多次使用的扇区模式概率为输入无关的乘积分布，条件信道仍作用在同一跨次纠缠输入上。

浴载体可通过原浴等距交给 Bob；它仅与 Bob 载体组成固定 singlet，独立于参考和重数，因此
\[
I(R:F_{\rm carrier}\mid B_n)=0
\quad\text{对所有输入精确成立}.
\tag{34.47}
\]
该零价格扩展通常不可降级。丢弃或制备固定载体，使原信道与保留 \(j\) 标签的重数信道互为后处理，故 \(I_c,Q,U_{\rm deg}\) 可无损转移到重数表述。

### 9.1 一般浴处理必须保留的全局混合

所有浴 CPTP 后处理在实际环境像上的作用恰为
\[
\boxed{\Lambda\mathcal E_n=\sum_jq_j\Lambda_j\mathcal E_{n,j},
\qquad \Lambda_j:\text{第 }j\text{ 浴重数空间}\to G\ {\rm CPTP}.}
\tag{34.48}
\]
一向将固定载体嵌入再作用 \(\Lambda\)；另一向读取浴已有正交 \(j\) 块、迹掉固定载体并施加 \(\Lambda_j\)。

**各 \(\Lambda_j\) 输出同一个 \(G\)，只对整体混合要求一个全局 \(\Theta\)。** 不能无损地强迫 \(G\) 保留 \(j\)，也不能强迫每支分别反降级。

严格反例：在边界 \(p=1/4\)，\(U_{\rm deg}(K_4)=0\)，但 \(j=0\) 分支有
\(q_0=233/648>1/3\) 和 \(I_c(K_{4,0},\pi_4)>17/50\)，逐支证书平均大于 \(17/150\)。同一分离延续到内部 \(583/2400<p<1/4\)。解析概率、fidelity、熵有理界及导数证明见 A、E 附录。有限块分离仅排除“逐支反降级不失一般性”，不证明其大 \(n\) 归一化间隙广延。

## 10. 实际自旋分布的精确公式与有效尾

因 \(q_j\) 输入无关，可用 \(n/2\) 对物理 singlet 的乘积输入计算。每对独立噪声后的总 \(z\) 自旋变量 \(X_\ell\in\{-1,0,1\}\) 有
\[
\Pr(X_\ell=\pm1)=\frac{1-\lambda^2}{4},\qquad
\Pr(X_\ell=0)=\frac{1+\lambda^2}{2}.
\tag{34.49}
\]
令 \(M=\sum_{\ell=1}^{n/2}X_\ell\)、\(r_m=\Pr(M=m)\)，则
\[
r_m=[z^m]\left[
\frac{1+\lambda^2}{2}+\frac{1-\lambda^2}{4}(z+z^{-1})
\right]^{n/2},
\]
\[
\mathbb E e^{tM}
=\left[1+\frac{1-\lambda^2}{2}(\cosh t-1)\right]^{n/2}.
\tag{34.50}
\]
旋转不变性给 \(r_m=\sum_{j\ge|m|}q_j/(2j+1)\)，所以
\[
\boxed{q_j=(2j+1)(r_j-r_{j+1}).}
\tag{34.51}
\]
这是全 \(n\)、全参数的精确有限公式，同时给
\[
\sum_jq_jj(j+1)=\frac{3n(1-\lambda^2)}4.
\tag{34.52}
\]

望远镜求和及 Hoeffding 界给
\[
q(j>J)=(2J+3)r_{J+1}+2\sum_{m\ge J+2}r_m
\le(2J+3)\Pr(M\ge J+1)
\le(2J+3)e^{-(J+1)^2/n}.
\tag{34.53}
\]
最后一步中 \(n/2\) 个独立变量的区间长均为 \(2\)，平方区间长总和为 \(2n\)。

取
\[
J_n=\min\left\{\frac n2,\left\lceil\sqrt{3n\ln n}\right\rceil\right\}.
\tag{34.54}
\]
截到 \(n/2\) 时尾为零；否则 \(2J_n+3\le2n\)，指数至多 \(n^{-3}\)，所以
\[
\boxed{q(j>J_n)\le2/n^2.}
\tag{34.55}
\]
这是简单统一包络，未声称最优指数或最优截断规模。

将式（34.48）中全部 \(j>J\) 的浴处理换成同一个固定输出 replacer，得到真正 CPTP 的 \(\Lambda^{[J]}\)。完整参考下每支概率仍为 \(q_j\)，因此
\[
\|\Lambda^{[J]}\mathcal E_n-\Lambda\mathcal E_n\|_\diamond
\le2q(j>J).
\tag{34.56}
\]
截断后不保证反降级。正确做法是**保留原全局 \(\Theta\)** 作比较，使用第7节鲁棒证书。

若 \(U^{\rm rob}_{n,J_n}\) 是仅保留 \(j\le J_n\) 的非平凡浴处理、允许残差 \(4/n^2\)、仍保留单一全局比较态的证书下确界，则
\[
\boxed{Q(K_n)\le U^{\rm rob}_{n,J_n}
\le U_{\rm deg}(K_n)+2\beta_{2^n}(4/n).}
\tag{34.57}
\]
新增归一化成本显式为
\[
\boxed{\frac8n+\frac{2w(2/n)}n.}
\tag{34.58}
\]
所以只需 \(O(\sqrt{n\log n})\) 个自旋扇区的非平凡浴处理。每个重数空间、辅助 \(G\) 及全局 \(\Theta\) 仍可能复杂。鲁棒比较态不必精确可达，不能反向声称 \(U_{\rm deg}\le U^{\rm rob}\)。

## 11. 整合定理：其余规约只增加显式次线性成本

给任意精确可行浴压缩、其平均后扩展 \(J\)、任意输入 \(\rho\)，记 \(g=g_J(\rho)\)。取 \(\delta=\nu=n^{-2}\)，经平坦化、忠实化得到
\[
\omega_n=(1-n^{-2})P/r+n^{-2}\pi_n.
\]
仅截去第10节高自旋的非平凡浴处理，保留原全局 \(\Theta\)，选
\(\sigma_\nu=(1-\nu)\tau+\nu\pi_R\otimes\pi_G\)。
这是第7节 SDP 的一个合法原始候选，其稳健上证书满足
\[
\boxed{
\begin{aligned}
\widehat U_n-I_c(K_n,\omega_n)
\le{}&g+B_n^{\rm flat}
+\frac{2\log_2d_n}{n^2}+h_2(n^{-2})\\
&-\log_2(1-n^{-2})+8+2w(2/n).
\end{aligned}}
\tag{34.59}
\]
逐项来源为：同扩展平坦化；同扩展忠实化；保留原比较态的浴截断；同一 \(\tau\) 的锚平滑；以及
\(2\beta_{2^n}(4/n)=8+2w(2/n)\) 的全容量修正。所有对象互相兼容。

**除未知主价格 \(g\) 外，全部新增成本是绝对 \(O(\log n)\)、归一化 \(O(\log n/n)\)。** 这是一条条件性无损规约，未证明 \(g=o(n)\)。它表明谱形状、端点、自旋尾和 Choi 误差维数放大已有受控处理；典型重数空间的主价格仍未控制。它只有从精确共同价格到受限鲁棒证书的正向保证，不保证鲁棒证书反向对应某个精确小价格扩展。

## 12. 所有扩展都要支付的原信道负曲率税

取线性输入路径 \(\rho_s=\pi_n+sX\)、\(X=\omega-\pi_n\)，定义自然对数 BKM 型
\[
\mathcal Q_\eta(Z)=\int_0^\infty
\operatorname{Tr}[Z(\eta+uI)^{-1}Z(\eta+uI)^{-1}]du.
\tag{34.60}
\]
相对熵二阶微分、Taylor 积分给
\[
D(Y\omega\Vert Y\pi_n)
=\frac1{\ln2}\int_0^1(1-s)\mathcal Q_{Y\rho_s}(YX)\,ds.
\tag{34.61}
\]
端点不满秩时先取 \(s<1\)，再以连续性和非负积分极限处理，不删除端点。

同一可降级扩展定义
\[
\mathcal A_s=\mathcal Q_{M\rho_s}(MX)
-\mathcal Q_{\mathcal L\rho_s}(\mathcal LX)\ge0,
\]
\[
\mathcal B_s=\mathcal Q_{M\rho_s}(MX)-\mathcal Q_{K\rho_s}(KX)
+\mathcal Q_{\mathcal E\rho_s}(\mathcal EX)
-\mathcal Q_{\mathcal L\rho_s}(\mathcal LX)\ge0.
\tag{34.62}
\]
分别由降级器及两次丢弃 \(F\) 的 BKM 单调性。令 \(f(s)=I_c(K_n,\rho_s)\)，则
\[
\mathcal B_s=\mathcal A_s+\ln2\,f''(s),\qquad
\mathfrak t_J(\omega)=\frac1{\ln2}\int_0^1(1-s)\mathcal A_s\,ds.
\tag{34.63}
\]
两者非负迫使 \(\mathcal A_s\ge[-\ln2 f''(s)]_+\)。因此原信道量
\[
\mathcal V_{K_n}(\omega)=\int_0^1(1-s)[-f''(s)]_+ds
\]
满足对所有扩展同时成立的必要条件
\[
\boxed{\mathfrak t_J(\omega)\ge\mathcal V_{K_n}(\omega),\qquad
U_{\rm deg}(K_n)\ge I_c(K_n,\omega)+\mathcal V_{K_n}(\omega).}
\tag{34.64}
\]
该量有限，至多 \(D(K_n\omega\Vert K_n\pi_n)\le\log_2d_n\)。

若实际近最优输入都必须支付广延 \(\mathcal V\)，该扩展路线会受真正阻碍；要有共同小价格，至少需某族近最优输入 \(\mathcal V=o(n)\)。本轮均未证明。

逐路径形式选择 \(\mathcal A_s=[-\ln2 f''(s)]_+\)、\(\mathcal B_s=[\ln2 f''(s)]_+\) 可在标量层面达到最低税，但未必来自同一个 CPTP 浴映射。跨方向完全正相容性不能由单路径曲率代替。二元混合 Holevo 余项至多一 bit 也不控制该税：\(d\) 维擦除信道、擦除概率 \(r<1/2\) 的 \(I_c=(1-2r)S\)，从 \(\pi_d\) 到纯态给 \(\mathcal V=(1-2r)\log_2d\)。这是一般推理反例，不是实际 singlet 模型的反例。

## 13. 两值相对谱没有消除环境的模非对易结构

前轮实际满 Choi Gram 表示为
\[
\mathcal E_n(\rho)=L(I_B\otimes\rho)L^\dagger,\quad
G=L^\dagger L=C_{K_n}^{T}>0.
\]
取极分解 \(L=UG^{1/2}\)，\(\eta_\pi=\mathcal E_n\pi_n=UGU^\dagger/d_n\)。平坦输入路径精确满足
\[
\eta_\pi^{-1/2}\mathcal E_n(\rho_s)\eta_\pi^{-1/2}
=a_sQ_P+b_s(I-Q_P),
\]
\[
Q_P=U(I_B\otimes P)U^\dagger,\quad
a_s=1-s+sd_n/r,\quad b_s=1-s.
\tag{34.65}
\]
这是相对密度两值谱；实际密度还夹有 \(\eta_\pi^{1/2}\)，一般不与 \(Q_P\) 对易。

若 \([\eta_\pi,Q_P]=0\)，则 \([G,I_B\otimes P]=0\)，按 Choi 矩阵单位展开给 \(K_n([P,X])=0\) 对所有 \(X\)。实际 \(K_n\) 单射，因为物理 Pauli 特征值 \(\lambda^{|P|}>0\)，嵌入也单射，故只能 \(P=0,I\)。定量地，
\[
\boxed{\|[\eta_\pi,Q_P]\|_2
\ge\frac{\lambda^n}{d_n}\sqrt{2r(d_n-r)}>0
\quad(0<r<d_n).}
\tag{34.66}
\]
证明用 \(\|K_nX\|_2\ge\lambda^n\|X\|_2\)，Choi/超算子 HS 范数的重排等价，以及
\(\sum_{ij}\|[P,E_{ij}]\|_2^2=2r(d_n-r)\)。

下界可能指数弱，不是熵或容量差下界。它排除“相对谱只有两值，所以环境可精确经典化”的捷径。未知的是高秩投影方向与实际加权参考态的模相容性，不是输入本征值数量。

## 14. 严格筛选：单个 Pauli 压缩零元不产生新的可见松弛

Pauli 串 \(P\) 的标签计数为 \(N_I,N_X,N_Y,N_Z\)，定义
\[
s(P)=(N_Y+N_Z\bmod2,\ N_X+N_Y\bmod2).
\]
对完整偶数 \(n\) singlet，
\[
\boxed{V_n^\dagger PV_n\ne0\iff s(P)=0.}
\tag{34.67}
\]
必要性：\(X^{\otimes n},Z^{\otimes n}\) 在 singlet 上均为标量 \((-1)^{n/2}I\)，反对易迫压缩为零。充分性：四个计数同奇偶。全偶时相同标签位置两两放 singlet，期望为 \(\pm1\)；全奇时各抽一个标签，取
\[
|a\rangle=|s_{12}\rangle|s_{34}\rangle,\quad
|b\rangle=|s_{13}\rangle|s_{24}\rangle,\quad
\langle a|I_1X_2Y_3Z_4|b\rangle=i/2\ne0,
\tag{34.68}
\]
其余按全偶方法配对。非零压缩的迹可为零，不能只查标量矩。

A 路的显式旗标家族用 \(\Gamma_{QP,Q'P'}\succeq0\) 定义
\[
T_{PP'}=\sum_Q\Gamma_{QP,QP'},\quad T_{PP}=w_P,\quad
w_P=(1-p)^{n-|P|}(p/3)^{|P|},
\]
\[
S_{QQ'}=\sum_P\chi(P,Q)\chi(P,Q')\Gamma_{QP,Q'P},
\tag{34.69}
\]
\(\chi=\pm1\) 为 Pauli 对易符号。分解
\(\Gamma_{QP,Q'P'}=\sum_k C_{Qk,P}\overline{C_{Q'k,P'}}\)，构造非正交旗标和 controlled-Pauli 降级器；其全输入条件是
\[
(S_{QQ'}-T_{QQ'})V_n^\dagger Q'^\dagger QV_n=0.
\tag{34.70}
\]
详细归一化和边缘矩阵元见 A 附录 A9—A13。式（34.67）使它等价于同 syndrome 内 \(S=T\)。

对行 \(Q\)、列 \(P\) 分别作 syndrome pinching：
\[
\Gamma'_{QP,Q'P'}
=\mathbf1_{s(Q)=s(Q')}\mathbf1_{s(P)=s(P')}\Gamma_{QP,Q'P'}.
\tag{34.71}
\]
保留 PSD 和对角权重，得到 \(S'=T'\) 在全部物理 Pauli 对上成立。实际补信道跨 syndrome 矩阵元原为零，所以
\[
\mathcal L_{T'}|_{A_n}=\mathcal L_T|_{A_n}.
\tag{34.72}
\]
每个该 singlet 松弛候选都有全物理输入的可降级 Pauli 旗标实现，实际剩余信道与目标不变。

若该物理扩展容量为 \(U_{\rm phys}\)，singlet 对称化证书为 \(U_\Gamma\)，则
\[
U_{\rm phys}-[n-\log_2d_n]\le U_\Gamma\le U_{\rm phys}.
\tag{34.73}
\]
由完整物理 Pauli 协变性，优化参考是 \(I/2^n\)；两输出相对熵差的数据处理将差界于
\(D(V_n\pi_nV_n^\dagger\Vert I/2^n)=n-\log_2d_n=O(\log n)\)。

这不排除所有集体旗标，也不排除集体物理 \(\Gamma\) 改善上界。它排除的是“仅删除零压缩约束本身产生新可见机制”。本轮因而停止该规范自由度的数值优化，转向保留完整真实环境像的全局 \(\Lambda,\Theta\)。

## 15. 广泛文献阅读的用途与适用边界

本轮检索和定点阅读覆盖容量扩展、对称可扩展性、量子统计实验、相对熵充分性、BKM 几何、SDP、协变模拟、Stinespring 连续性、状态重分配及 Gaussian 滤波。不声称穷尽 arXiv。均以一手来源为准，详细阅读范围在各方向报告中保留。

| 一手来源 | 实际读取/核查部分 | 本轮用途和不能推出的结论 |
|---|---|---|
| Smith–Smolin, [0712.2471](https://arxiv.org/pdf/0712.2471) | 可降级扩展、反降级交换构造 | 完整单向上界背景，不保证族趋紧 |
| Paddock–Chen, [1712.03399](https://arxiv.org/pdf/1712.03399) | 反降级—对称 Choi 字典 | 第4节另给全维自证，不用 qubit 谱判据解高维问题 |
| Gschwendtner–Bluhm–Winter, [Quantum 488](https://quantum-journal.org/papers/q-2021-06-29-488/pdf/) | Proposition 24 与共同 Choi processor | 第6节已有结构归属，不作首创声明 |
| Regula–Takagi–Gu, [2102.07773](https://arxiv.org/pdf/2102.07773) | Lemma 1 的 HP diamond SDP | 第6节独立 SDP 证明依据 |
| Kretschmann–Schlingemann–Werner, [quant-ph/0605009](https://arxiv.org/pdf/quant-ph/0605009) | Theorem 1、式（1）—（2） | 第7节互补比较，平方根误差要保留 |
| Winter, [1507.07775](https://arxiv.org/pdf/1507.07775) | Lemma 1、2 | 不付参考维数的条件熵连续性 |
| Sutter 等, [1412.0980](https://arxiv.org/pdf/1412.0980) | Proposition 3.2、Theorem 3.4(ii) | 多使用近似降级控制；近似补信道差不自动是 DPI 余项 |
| Kianvash–Fanizza–Giovannetti, [2008.02461](https://arxiv.org/pdf/2008.02461) | Proposition 3.1、5.1，Pauli 条件 | 显式旗标来源，本轮用完整零集进一步筛查 |
| Junge 等, [1509.07127](https://arxiv.org/pdf/1509.07127)；Hiai–Ruskai, [1508.03551](https://arxiv.org/html/1508.03551v1) | 恢复余项、BKM/相对熵系数定义 | 归一化价格小不推出绝对迹距小 |
| Hirche–George–Nuradha–Wilde, [2608.27171](https://arxiv.org/html/2608.27171v1) | §2—4 条件/完全/固定参考收缩 | 不能直接搬到真实输出像上的有符号比较 |
| Zhu–Zhu–Wang, [2303.07228v4](https://arxiv.org/html/2303.07228v4) | §III—IV、Theorem 7 | 反降级部分剥离可提供候选；剩余仍需可降级扩展 |
| Berta–Borderi–Fawzi–Scholz, [1810.12197](https://arxiv.org/pdf/1810.12197) | Appendix A、Theorem A.6 | 固定使用次数层级收敛不等于正则化容量一致控制 |
| Wilde, [2609.32515v1](https://arxiv.org/html/2609.32515v1) | §5.2 Lemma 5.1、§6.3 单 Gaussian 滤波 | 无成功概率保证、归一化可改参考、允许 Bob 旁信息；不能当 CPTP 浴压缩或普适维数截断 |
| Han–Li, [2610.29373v1](https://arxiv.org/html/2610.29373v1) | §2.2、§3.1 的 BA 收敛条件 | 需可降级、忠实优化器、严格收缩；实际 \(K_n\) 不满足第一条件 |

状态重分配的通信价格 \(I(R:F\mid B)/2\) 也不能直接变成本任务的免费浴压缩，还须支付纠缠资源并核查旁信息权限。附加与输入无关的纯纠缠可保持 \(h,\mathfrak t,U\) 不变，同时任意增加裸辅助维数，故小 \(h\) 不给维数截断。C、E 附录保留完整资源账本。

## 16. 有限精确代数检查与证明状态

本轮只作必要的精确代数诊断，使用标准库有理数和精确复数运算，没有低阶优化扫描、数值包络或原率外推。

| 检查 | 精确结果 | 范围 |
|---|---|---|
| \(n=2\) 全 Pauli 压缩 | 16 个中 4 个非零，与 syndrome 一致 | 有限诊断，非全 \(n\) 证明 |
| \(n=4\) 全 Pauli 压缩 | 256 个中 64 个非零，与 syndrome 一致 | 检查不以迹代替算子 |
| 四位点矩阵元 | \(\langle a|IXYZ|b\rangle=i/2\) | 非零见证 |
| \(n=4,\ x=\lambda^2\) 自旋分布 | \(q_0=(1+2x+5x^2)/8,\ q_1=(9+6x-15x^2)/16,\ q_2=5(1-x)^2/16\) | 归一化、Casimir、生成函数精确相符 |
| \(\lambda=2/3\) 边界常数 | \(q_0=233/648\) | 扇区反例常数，非任意参数证明判据 |
| 尾部望远镜式 | 精确通过 | 概率代数核查 |

一般结论依赖正文及证明包的全维解析证明。独立方向已审核：浴压缩与切平面证书方向；协变 diamond 恒等式；稳健完整容量证明；平坦化/忠实化；负曲率税；非对易投影界；Pauli 零集和 \(\Gamma\) 筛选；精确自旋尾及其组合。均为内部数学复核，尚非外部同行评审或形式化验证。

## 17. 现在还缺的足够命题

沿一条可计算的无界偶数序列 \(n_j\)，给实际 CPTP 头部浴处理、全局 \(\Theta_j\)、忠实锚 \(\sigma_j\)、明确合法的高秩输入 \(\omega_j\)，使
\[
\|\tau_j-\operatorname{Tr}_{G'}\Theta_j\|_1\le\delta_j,\qquad
\delta_j\to0,
\]
\[
\boxed{
\frac{\ell_{\sigma_j}(\operatorname{Tr}_{G'}\Theta_j)
-I_c(K_{n_j},\omega_j)}{n_j}\to0
}
\tag{34.74}
\]
并给有效误差模数。结合式（34.36）、（34.5）才得到最终操作率的任意精度夹逼。若从精确小价格扩展出发，第11节已控制全部额外开销。

剩余核心包含两个实质问题：

1. **物理相容性。** 能否在真实加权环境像上，用同一个浴压缩和一个全局对称扩展，既保留足够参考相关、又满足反降级？典型重数和跨扇区补偿不可删除。
2. **率级一致性。** 上述构造能否与同一个近最优高秩输入兼容，产生具有有效规模的次线性差？全路径曲率条件、模非对易性与全局 CP 约束还未接成正面比较。

不必先证明所有最优扩展的统一辅助维数上界；一族明确有限维、可认证、渐近趋紧的构造就足够。

**没有证据保证这条可降级扩展路线必然趋紧。** 若实际模型有广延 \(P-Q\) 间隙，或近最优输入不可避免地有广延负曲率税，就可能形成该路线的真正障碍；本轮未证明这些障碍在实际模型发生。有限块正价格、固定常数不可降级缺陷也不足以否定率级趋紧。

## 18. 下一步集中点与路线裁决

研究应围绕式（34.14）、（34.48）、（34.65）的共同对象展开：真实环境像中，同一高秩输入上的反降级相关保留。不能把三个结构分别放松后再拼接。

| 方向 | 核心问题 | 必须交付 |
|---|---|---|
| 全局浴压缩 | 共同 \(G\) 上的跨扇区 \(\Lambda_j\) 和单一 \(\Theta\)，利用非零压缩间的完整线性关系 | 真正 CPTP、真实像约束、全参考证据和保留互信息的解析界 |
| 高秩输入与模几何 | 两值谱投影的真实 BKM/模损失及第12节必要条件 | 全路径、跨方向、有有效规模的比较；局部 Hessian 不够 |
| 一致信息账本 | 同一个输入和压缩的条件熵与相干信息比较 | 式（34.74）的有效差界，或精确隔离仍缺的物理不等式 |
| 完整认证 | 用第7节支付实现误差，接到原操作率 | 有限可行对象和显式误差；不拿对偶下值或固定次数层级代替容量上界 |
| 独立反证 | 攻击共同可实现性，检查实际 \(P-Q\)、负曲率税等障碍 | 模型内的广延障碍或独立证明，不把低维反例外推全 \(n\) |

只用单 Pauli 零掩码、逐扇区强制反降级或不受限收缩系数的候选，须先通过本轮筛选。数值主要用于候选证伪和有限证书核查，不能替代一般物理比较。

本轮已把谱形状、端点、自旋尾及 Choi 认证风险变成显式可支付的次线性开销；最终 tight \(m/n\) 仍需新的共同相容性/信息比较定理，尚不是把有限矩阵计算得更大就能完成的问题。

## 证明包索引

- root/anti_compression.md：R1—R20，完整浴压缩、SDP、锚证书与单向范围。
- root/pauli_mask.md：P1—P10，Pauli 压缩零集和 \(\Gamma\) 筛选。
- agents/extension.md：A1—A56，物理候选、降级器、自旋与全局混合、生成函数和尾界。
- agents/geometry.md：B1—B35，完整路径、曲率税、统计实验字典、忠实化及模结构。
- agents/information.md：C34.1—C34.33，平坦正规形、秩窗口、完整参考和资源限制。
- agents/certification.md：D34.1—D34.27，全容量稳健认证及近似价格范围。
- agents/audit.md：E34.1—E34.42，独立证明、常数和反例的适用范围。
- verification/：标准库精确代数脚本及结果，无原率数值优化。
- prerequisites/：第31—33轮相关继承报告与证明；不声称本轮重新验证整个历史操作归约。

