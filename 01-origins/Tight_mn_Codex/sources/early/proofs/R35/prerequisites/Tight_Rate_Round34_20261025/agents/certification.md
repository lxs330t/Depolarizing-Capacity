# D：单 Choi 残差的完整容量认证、近似浴压缩与有限 SDP 证书

日期：2026-10-25。固定任意0<p<1/4，实际完整singlet信道K_n，全部重数、实际全浴和完整纯化参考保留。所有信息量用log₂。本报告不证明最终tight率、有效Gamma尾或共同价格次线性；它闭合一条此前存在指数维数风险的认证接口，并给root的反降级浴压缩模型一个稳健的有限SDP版本。

基本构件（协变Choi模拟、diamond SDP、Stinespring连续性、条件熵连续性、近似降级容量界）属于文献已有；此处逐项重构并整合到本模型，不声称文献优先权。没有低块长优化扫描或数值包络。

## D1. 约定与继承接口

令A=A_n、d=dimA_n、B=(C²)^⊗n、b=2^n，K=K_n=Np^⊗n AdVn，E=K^c，
\[
\pi_A=I_A/d,\quad |\Phi_d\rangle=d^{-1/2}\sum_i|i,i\rangle,
\quad\Omega_{RBE}=(I_R\otimes V)|\Phi_d\rangle\langle\Phi_d|(I_R\otimes V^\dagger).
\tag{D34.1}
\]
R≅A、Omega_R=pi_A。完整singlet上的S_n表示U_g不可约，实际输出有物理置换W_g使K Ad_Ug=Ad_Wg K。实际浴也有酉表示W_g^E满足VU_g=(W_g⊗W_g^E)V。

继承前两轮：原单向率R_*（与参考系统R区分）满足
\[
0\le R_*-Q(K_n)/n\le E_F(n),\quad
\frac{a_{kn}}{kn}\ge\frac{I_c(K_n,\omega)}n-\frac{15}{\sqrt k}-\frac1{kn}
\tag{D34.2}
\]
对任何明确合法omega成立。EF为上一轮显式融合尾。本文件只证明Q(K_n)的上证书，并把它代入D34.2。

对半迹距epsilon≤1定义
\[
w(\epsilon)=(1+\epsilon)h_2\!\left(\frac{\epsilon}{1+\epsilon}\right),\quad
B_b(\gamma)=\gamma\log_2b+w(\gamma/2),\quad0\le\gamma\le2.
\tag{D34.3}
\]
Winter条件熵连续性为 |S(X|Z)_rho−S(X|Z)_sigma|≤2epsilon logdimX+w(epsilon)，不依赖Z维数。

## D2. 不可约输入协变的 HP 映射：diamond 恰为归一化 Choi 迹范数

**命题D1。** 设有限群的输入表示U_g不可约，输出表示T_g酉，Hermiticity-preserving映射Delta:M_d→M_g满足Delta Ad_Ug=Ad_Tg Delta。不要求Delta正、TP或trace-annihilating。则
\[
\boxed{\|\Delta\|_\diamond
=\frac1d\|C_\Delta\|_1
=\|(\mathrm{id}_R\otimes\Delta)(\Phi_d)\|_1,}
\quad C_\Delta=(\mathrm{id}\otimes\Delta)(|\Phi_{\rm un}\rangle\langle\Phi_{\rm un}|).
\tag{D34.4}
\]

**证明。** C_Delta为Hermitian，协变给[C_Delta,barU_g⊗T_g]=0，因此其正负部分和绝对值也对同一表示不变。令C_Delta=C_+−C_-，则
\[
\operatorname{Tr}_{\rm out}|C_\Delta|=\eta I_R,
\qquad\eta=\operatorname{Tr}|C_\Delta|/d,
\tag{D34.5}
\]
因为barU仍不可约，Schur引理迫部分迹为标量。HP映射diamond SDP的对偶可写为最小mu，使C_Delta=M_+−M_-、M_±≥0、Tr_out(M_++M_-)≤mu I_R。取M_±=C_±给diamond≤eta。反向用输入Phi_d直接测试给diamond≥||C_Delta||1/d=eta。证毕。

也可用共同teleportation processor证明：同输入不可约协变、同输出表示的两个channel都可由同一Bellframe处理器和各自Choi态模拟。对任意参考输入，输出差是Choi态差的CPTP后处理，迹范数不增；Phi_d测试达到下界。此共同processor是Gschwendtner–Bluhm–Winter(2021) Proposition24已有结构。

**范围。** 一般map只有||Delta||diamond≤d||normalizedChoi||1；D34.4必须保留完整共同协变与输入不可约假设。不能凭一个小子群、某些低阶不变模式或近似协变免费使用。该维数风险确实可以达到：N(rho)=Tr(rho)|0><0|，N'(rho)=Tr[(I−|0><0|)rho]|0><0|+rho00|1><1|，则diamond距离为2，但normalized-Choi距离为2/d；这对channel不具有所需的共同不可约协变。

## D3. 反降级/降级模拟器可先对称化，最小状态检验缺口等于最小 diamond 缺口

设M:A→O与L=M^c:A→G共同协变于U_g、输出表示R_g^O和T_g^G。任取CPTP D:O→G，定义
\[
\overline{\mathcal D}(X)=\frac1{|\mathsf G|}\sum_g
T_g^\dagger\mathcal D(R_gXR_g^\dagger)T_g.
\tag{D34.6}
\]
它CPTP且满足Dbar Ad_Rh=Ad_Th Dbar。残差L−Dbar M是原残差的酉前后处理平均，所以diamond与normalized-Choi迹范数均不增加。输入测试Phi_d在酉输入变换下只在R上作酉转动，故Choi目标的平均同样合法。

对Dbar使用D34.4，再比较两种最小化：一般diamond总不小于Choi测试；任取Choi最小解并对称化后，diamond恰等于不更大的Choi值。因此
\[
\boxed{\inf_{\mathcal D}\|L-\mathcal DM\|_\diamond
=\inf_{\mathcal D}\|(\mathrm{id}_R\otimes[L-\mathcal DM])(\Phi_d)\|_1.}
\tag{D34.7}
\]
最小值存在，因为有限维CPTP集紧。固定M与L时，右侧为有限SDP（D的Choi正性/TP与迹范数slacks）。它不是联合浴分裂优化的凸性声明。

实际K_n与E_n满足这些假设，所以原状态检验e_pi(K_n)恰等于完整epsilon_deg(K_n)。结合上一轮的恢复价格定理和epsilon_deg(K_n)≥epsilon_deg(K4)>0，任意可降级扩展都有
\[
\boxed{h_J(\pi_n)\ge-\log_2\left(1-\epsilon_{\rm deg}(K_n)^2/16\right)
\ge\frac{\epsilon_{\rm deg}(K_4)^2}{16\ln2}.}
\tag{D34.8}
\]
这里不再有d_n^(-2)损失。它仍只是固定p的正定常数，不给Omega(n)下界或有效尾。

## D4. 普通信道容量连续性：只付实际 Bob 维数

**引理D2。** 若N,N':A→B满足||N−N'||diamond≤gamma≤2，则
\[
\boxed{|Q(N)-Q(N')|\le2B_b(\gamma).}
\tag{D34.9}
\]

**证明。** 对任意m次相关输入rho及其完整纯化R，逐个替换N为N'。每一步两输出态的半迹距≤gamma/2；除第i个Bob输出外的边缘完全相同，因为两channel均TP。于是Bob总熵差是S(B_i|B_neqi)之差，条件熵连续性给绝对值≤B_b(gamma)。RB总熵差同理等于S(B_i|R B_neqi)之差，也≤B_b(gamma)。每个相干信息差≤2B_b(gamma)，对m次求和得到
\[
|I_c(N^{\otimes m},\rho)-I_c((N')^{\otimes m},\rho)|\le2mB_b(\gamma).
\tag{D34.10}
\]
取各自输入最大值、除以m、正则化给D34.9。完整R和其余输出维数不出现。证毕。

这是标准容量连续性机制的自包含重构，不声称新定理。重要的是b为最终物理Bob输出2^n，而非扩展BF或群标签维数。

## D5. 近似反降级浴压缩的单 Choi 全容量证书

给任意有限维CPTP浴压缩Lambda:E→G，令
\[
\tau_{RG}=(\mathrm{id}_R\otimes\Lambda)(\Omega_{RE}),\qquad L=\Lambda E.
\tag{D34.11}
\]
另给一个归一化Theta_RGG'≥0，满足G'≅G、交换G/G'不变，且Theta_R=pi_R。令tau'=Tr_G' Theta。因为tau'_R=pi，tau'定义一个CPTP信道L':A→G；Theta定义其对称广播channel。因此L'反降级。

若
\[
\|\tau-\tau'\|_1\le\delta\le2,\qquad
\gamma=\min\{2,2\sqrt\delta\},
\tag{D34.12}
\]
则
\[
\boxed{Q(K_n)\le S(R|G)_{\tau'}+2B_{2^n}(\gamma).}
\tag{D34.13}
\]
特别地归一化修正为
\[
\frac{2B_{2^n}(\gamma)}n
=2\gamma+\frac{2w(\gamma/2)}n.
\tag{D34.14}
\]
没有d_n、dimG或|S_n|的乘法/对数代价。

**证明第一步：不用假设原Lambda或Theta协变，先对上证书作轨道对称化。** 定义
\[
\bar L(\rho)=\frac1{|\mathsf G|}\sum_gL(U_g^\dagger\rho U_g)\otimes|g\rangle\langle g|_H,
\quad\bar L'(\rho)=\frac1{|\mathsf G|}\sum_gL'(U_g^\dagger\rho U_g)\otimes|g\rangle\langle g|_H.
\tag{D34.15}
\]
输入群作用对应H上的左正则标签置换，所以两map共同协变；normalized-Choi残差是原残差的R酉共轭直和，迹范数仍等于||tau−tau'||1。D34.4给||Lbar−Lbar'||diamond≤delta。

Lbar仍来自原E的浴后处理：先用实际浴群表示撤销g，再用Lambda，附H=g。其补信道可选为
\[
\bar M(\rho)=\frac1{|\mathsf G|}\sum_g
(W_g\otimes I_F)M(U_g^\dagger\rho U_g)(W_g^\dagger\otimes I_F)
\otimes|g\rangle\langle g|_{H_B},
\tag{D34.16}
\]
其中M:A→BF为L的补信道，由Lambda的Stinespring接在原V后得到。Tr_FHB Mbar=K精确成立。标签H_B与H在Stinespring中各持一份，未赋予原任务免费资源。

Lbar'仍反降级：将Theta对应的广播channel按同一轨道平均，在G/G'两输出各复制同一个g标签，得到两个边缘都为Lbar'的广播channel。

**第二步：比较互补信道并保留原Bob后处理。** KSW Stinespring连续性给共同环境输出Z上的等距嵌入i、i'，使两个补信道
Mbar_Z=Ad_i Mbar、Mbar'_Z=Ad_i' Mbar'满足diamond距离≤2sqrt(delta)，而任意channel距离≤2，所以≤gamma。

这里Mbar'为Lbar'的一个补信道，因Lbar'反降级而可降级。定义一个CPTP后处理P:Z→B，令它在i原输出子空间上等于原来的Tr_FHB，在正交补上输出任意固定sigma_B。例如
\[
\mathcal P(X)=\operatorname{Tr}_{F H_B}(i^\dagger Xi)
+\operatorname{Tr}[(I-ii^\dagger)X]\,\sigma_B.
\tag{D34.17}
\]
于是P Mbar_Z=K。令K'=P Mbar'_Z，则||K−K'||diamond≤gamma，Q(K')≤Q(Mbar')。

**第三步：精确计算比较可降级信道的容量。** Lbar'共同协变且输入表示不可约，故可选其补信道Mbar'协变；可降级Ic凹，pi优化。Choi条件熵给
\[
Q(\bar M')=I_c(\bar M',\pi)
=S(R|GH)_{\bar\tau'}=S(R|G)_{\tau'}.
\tag{D34.18}
\]
最后等号因为bar-tau'在H=g上是原tau'的R局部酉共轭态，标签条件熵按g平均，熵不变。D34.9给Q(K)≤Q(K')+2B_b(gamma)，结合以上两式得D34.13。证毕。

**精确情形。** delta=0时无需误差项，退化为root的精确反降级浴压缩证书Q(K)≤S(R|G)_tau。该值非负，因为比较补信道可降级且纯输入Ic=0。

## D6. 线性条件交叉熵与真正可认证的有限 SDP

固定g=dimG、容差delta_bar、忠实锚sigma_RG。定义
\[
H_\sigma=-\log_2\sigma_{RG}+I_R\otimes\log_2\sigma_G,
\quad C_\sigma(\tau')=\operatorname{Tr}H_\sigma\tau'.
\tag{D34.19}
\]
直接展开和部分迹DPI给
\[
\boxed{C_\sigma(\tau')-S(R|G)_{\tau'}
=D(\tau'\Vert\sigma)-D(\tau'_G\Vert\sigma_G)\ge0.}
\tag{D34.20}
\]

考虑变量C_Lambda（浴压缩的Choi）、Theta_RGG'及Z_±。约束
\[
C_\Lambda\succeq0,\quad\operatorname{Tr}_G C_\Lambda=I_E,
\quad\Theta\succeq0,\quad\Theta_R=\pi_R,\quad
F_{GG'}\Theta F_{GG'}=\Theta,
\]
\[
\tau=(\mathrm{id}_R\otimes\Lambda)(\Omega_{RE}),\quad
\tau'=\operatorname{Tr}_{G'}\Theta,\quad
\tau-\tau'=Z_+-Z_-,\quad Z_\pm\succeq0,
\quad\operatorname{Tr}(Z_++Z_-)\le\bar\delta.
\tag{D34.21}
\]
固定Omega与sigma后，所有约束和目标v=TrH_sigma tau'均为线性SDP。对任意经过认证的**原问题可行解**（不要求最优），
\[
\boxed{\widehat U_n=v+2B_{2^n}(\min\{2,2\sqrt{\bar\delta}\})\ge Q(K_n).}
\tag{D34.22}
\]
delta_bar=0给精确可行性版本。一个SDP对偶下值只下界此最小化问题的最优值，不能直接当作容量上界；未经可行性认证的浮点primal也不够。若H_sigma以有限精度给出，算子范数误差eta还须加eta（tau'迹1）。

实际有限共同输入omega的下值L_n=Ic(K_n,omega)，若熵下值误差eta_L已计入，则继承接口给
\[
\boxed{0\le R_*-\frac{a_{kn}}{kn}
\le\frac{\widehat U_n-L_n}{n}+E_F(n)+\frac{15}{\sqrt k}+\frac1{kn}.}
\tag{D34.23}
\]
一条可计算无界n_j序列使右侧趋零即足够；不需要所有偶数n先有相同幂律。

**范围。** D34.21没有证明有限g可覆盖最优扩展，也没有证明v−L_n=o(n)。近似残差delta_bar趋零仅使D34.22的认证修正消失，条件熵/锚/局部得分的真正松弛仍可能广延。

## D7. 另一种稳健价格表达：近似降级必须用真的 DPI 损失

若直接使用扩展M、模拟器D及其真实补信道L，设原Bob边缘为K，并已完成共同协变对称化。记q=||L−DM||diamond、epsilon=q/2、g=dimG。定义
\[
f_D(\rho)=S(M\rho)-S(DM\rho)=S(H|G')_{V_D M\rho},
\quad t_D(\rho)=D(M\rho\Vert M\pi)-D(DM\rho\Vert DM\pi)\ge0.
\tag{D34.24}
\]
f_D凹、协变，pi优化，且f_D(pi)−f_D(rho)=t_D(rho)。设h(rho)=Ic(M,rho)−Ic(K,rho)=I(R:F|B)。精确有
\[
f_D(\pi)-I_c(K,\omega)
=h(\omega)+t_D(\omega)+[S(L\omega)-S(DM\omega)].
\tag{D34.25}
\]
最后方括号不是非负项。记A_g(epsilon)为Audenaert熵连续性界（epsilon≤1−1/g时为epsilon log(g−1)+h2(epsilon)，否则logg）。标准全m近似降级界由相邻channel替换和条件熵次可加性给
\[
Q(K)\le Q(M)\le f_D(\pi)+B_g(q),
\]
\[
\boxed{Q(K)-I_c(K,\omega)
\le h(\omega)+t_D(\omega)+A_g(q/2)+B_g(q).}
\tag{D34.26}
\]
这正是Sutter等Theorem3.4(ii)的结构；这里只给同输入价格版本。q=0退化成原h+t。q>0时，不可把D(Mrho)换回Lrho后仍声称相对熵差非负。

若原M,D不协变，可以作轨道对称化。此时h与t_D应使用轨道平均后的扩展和同一个omega；不能拿原扩展中某一个特殊输入上的小价格直接替换轨道平均价格。群标签若作为同分布classical条件保留，混合熵中其标签熵可精确抵消；否则使用总G维数会引入不必要的log|S_n|。具体地，每次hybrid替换的两个local maps Psi0、Psi1均满足Tr_Gi Psi_j(rho_AiZ)=pi_Hi⊗rho_Z，因为每个群分支均TP。因此S(GiHi|Z)=log|S_n|+S(Gi|HiZ)，相同标签项抵消，Winter连续性只付dimGi=g而非g|S_n|。

与D34.22相比，D34.26的误差成本依赖原剩余浴g，但只有线性的q而非sqrt(q)。选择哪个证书较强由实际g、b、残差和输入价格决定，不能无条件互相替换。

## D8. 其他候选路线核查与及时转向

1. 1810.12197v3 TheoremA.6的层级在固定channel、固定消息维数下收敛于forward-LOCC编码保真度。它不提供任意使用次数m的一致容量上界；缺少m/层级交换控制，不将它包装成趋紧容量算法。
2. 2303.07228v4 Theorem7的反降级部分squeezing能生成单向上证书，但仍使用剩余channel的degradable extension。它提供实际feasiblefamily的可能来源，不保证全singlet族共同价格消失，也不能免费用普通Q凸性。其特别的deg/anti分解须明确实现。
3. symmetric-side-channel Qss在degradable上等于Q，并对原channel给有效upper；辅助维数缺口仍存在。不能假定Qss=Udeg或Qss=Q；可能的P−Q/Qss−Q间隙仍需检查。
4. 本轮D34.4解决的是认证时的维数放大，不是物理原Kn趋于可降级。上一轮epsilon_deg(Kn)的正下界仍成立，也与D34.8一致。

## D9. 一手文献读取与归属

- Gschwendtner–Bluhm–Winter, *Programmability of covariant quantum channels*, Quantum488(2021), https://quantum-journal.org/papers/q-2021-06-29-488/pdf/ ：实际读取Proposition24与其Choi teleportation processor证明。D34.4是该已有结构的直接范数推论，也给独立SDP证明；不声称首创。
- Regula–Takagi–Gu, *Operational applications of the diamond norm...*, https://arxiv.org/pdf/2102.07773 ：读取Lemma1及§6对偶，尤其C=M+−M−与部分迹约束。用于D34.4标准SDP来源。
- Sutter–Scholz–Winter–Renner, *Approximate Degradable Quantum Channels*, https://arxiv.org/pdf/1412.0980v3 ：读取§3 Proposition3.2、Lemma3.3、Theorem3.4(ii)及其混合条件熵telescoping证明，§4.1 symmetric-side-channel范围。D34.26重构已有机制。
- Kretschmann–Schlingemann–Werner, *The Information-Disturbance Tradeoff and the Continuity of Stinespring's Representation*, https://arxiv.org/pdf/quant-ph/0605009 ：读取Eq(1)–(2)、Theorem1的dimension-independent连续性，采用Schrödinger对偶diamond形式。D34.12–18的sqrt误差来源。
- Winter, *Tight uniform continuity bounds for quantum entropies*, https://arxiv.org/pdf/1507.07775v6 ：读取Lemma1/2与条件系统维数独立证明；D34.3、9及26误差来源。
- Berta–Borderi–Fawzi–Scholz, *Semidefinite programming hierarchies for constrained bilinear optimization*, https://arxiv.org/pdf/1810.12197v3 ：读取AppendixA TheoremA.6与其限制，不借其固定问题收敛推断容量。
- Zhu–Zhu–Wang, *Estimate distillable entanglement and quantum capacity by squeezing useless entanglement*, https://arxiv.org/pdf/2303.07228 ：读取Theorem1、7及deg/anti分解证明；仅作为单向构造候选，不采用文中小维numerics。
- Smith–Smolin–Winter, *The quantum capacity with symmetric side channels*, https://arxiv.org/pdf/quant-ph/0607039 ：核查Theorem6与维数限制，未导入新的等价声明。

## D10. 准确剩余命题

现在每个有限可行(Lambda,Theta,delta_bar,sigma)都能输出经全部参考认证的上界，并与同一个明确输入下值比较。需要新增的数学控制仍是：找到这些对象，使
\[
\frac{C_\sigma(\tau')-I_c(K_n,\omega_n)}n\to0,
\qquad\delta_n\to0
\tag{D34.27}
\]
且有有效模数（或用D34.26的相应信息价格与浴维数误差控制）。此目标尚未证明；D34.27不能当成结果。

内部E已逐式审核D34.1–27全部主要证明通过，记录于audit34报告。本文无数值扫描，没有新增原操作率认证数值；所有新接口仍需外部同行复核。
