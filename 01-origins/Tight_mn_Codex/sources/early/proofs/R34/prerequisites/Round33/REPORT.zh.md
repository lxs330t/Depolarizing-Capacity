# Tight m/n 第33轮：单向证书的真实松弛、实际量子边界与双向方法障碍

日期：2026-10-25（Asia/Shanghai）。本轮按五 agent 加主控的方案完成解析推导、文献核对与内部交叉核查。所有熵和相对熵使用 log₂。

**结论状态：最终单向 tight m/n、有效原 G/Gamma 尾，以及有效趋紧的完整容量上证书仍未闭合。本轮没有新增原单向操作率的认证数值。**

本轮取得三个直接影响研究路线的结果：

1. 证明实际环境边界可以逼近任意有限量子记忆；在明确噪声区域，逐个条件增量独立取上界的方法即使保留局部亏损也会失败，必须保留累计补偿。
2. 给出实际全 n 的解析反例机制：任何同时覆盖双向辅助容量的证书，在 p∈(583/2400,1/4) 内必有正的广延松弛。这覆盖最优 canonical Kraus 旗标、任意集体 canonical 优化后的成本证书、squashed 及适用的双向/PPT 上界，不排除一般可降级扩展。
3. 对整个可降级扩展族，将优化严格归约到同一个实际 Choi 输入上的浴分裂与 CP 模拟约束；并得到任意明确输入的两个非负价格恒等式。该规约给出具体的新研究对象，但尚不提供消失误差。

所有主要推导经本轮内部逐式核查；这不等于外部同行评审或形式化验证。已有文献定理与本模型重构分别归属，不声称优先权。

## 1. 模型、目标与继承接口

固定任意 0<p<1/4、偶数 n≥2，
\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\mathrm{Ad}_{\sigma_a},
\quad\lambda=1-4p/3.
\tag{1.1}
\]
\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\quad
d_n=\dim A_n=\frac1{n/2+1}\binom n{n/2},\quad
K_n=\mathcal N_p^{\otimes n}\mathrm{Ad}_{V_n},\quad \mathcal E_n=K_n^c.
\tag{1.2}
\]
V_n 为完整 singlet 嵌入；保留全部重数、实际全环境和完整纯化参考。定义
\[
I_c(K,\rho)=S(K\rho)-S(K^c\rho),\quad
c_n=\max_\rho I_c(K_n,\rho),\quad q_n=Q(K_n),
\]
\[
a_n=\max_\rho[2I_c(K_n,\rho)-S(\rho)].
\tag{1.3}
\]
沿用此前操作归约 R=lim a_n/n=Q(Np)。原始噪声 EPR 任务到此容量表达的全部早期归约未在本轮从头重新审定。因 a_n≤c_n≤nR，有 c_n/n→R。

第31–32轮提供的接口为
\[
\frac{a_{kn}}{kn}\ge\frac{c_n}{n}-\frac{15}{\sqrt k}-\frac1{kn},\qquad
0\le R-\frac{q_n}{n}\le E_F(n),
\]
\[
E_F(n)=\frac{32(1+\sqrt2)}{\sqrt n}
+\frac{9[\log_2(n+1)+1]}n.
\tag{1.4}
\]
因此任何真正完整容量上证书 U_n≥q_n、任何明确认证下值 L_n≤c_n 都给
\[
\boxed{0\le R-\frac{a_{kn}}{kn}
\le\frac{U_n-L_n}{n}+E_F(n)+\frac{15}{\sqrt k}+\frac1{kn}.}
\tag{1.5}
\]
q_n 内仍有任意多次 K_n 使用的正则化，不是单次 c_n。式1.4中的融合尾没有成为 Gamma/G 的有效尾。

## 2. 上证书路线没有消除真实正则化难题

精确分解
\[
\frac{U_n-c_n}{n}
=\frac{U_n-q_n}{n}+\frac{q_n-c_n}{n}
\tag{2.1}
\]
的两项均非负，分别为证书额外松弛与真实正则化收益。

令 c_(n,n)=max Ic(K_n⊗K_n)、Gamma_n=c_(n,n)−2c_n、f_n^c=c_(2n)−c_(n,n)。先前望远镜给 R−c_n/n=T_f^c(n)+T_Gamma(n)，其中 T_f^c≤E_F。结合1.4便有
\[
\boxed{\left|\frac{q_n-c_n}{n}-T_\Gamma(n)\right|\le E_F(n).}
\tag{2.2}
\]
这解释新路线的准确价值：一个统一的容量证书可以一次覆盖全部使用次数，而非逐尺度估计；但其趋紧性仍须新定理。仅把 q_n 改名为一个证书不构成有效计算。

## 3. 实际条件量子边界：局部可达性与累计必要性

### 3.1 同一输入的精确增量

任取 rho_A1...Am∈S(A_n^⊗m)，施加实际 Stinespring V^⊗m，R纯化整个输入。令
\[
\kappa_i=c_n-I_c(K_n,\rho_i)\ge0,\quad
M_i=B_{<i}E_{>i},\quad
\Theta_K(\xi_{AM})=S(B|M)-S(E|M).
\tag{3.1}
\]
TC(X^m)=sum_i S(X_i)−S(X^m)。直接展开及混合输出熵望远镜给
\[
\boxed{I_c(K_n^{\otimes m},\rho)-mc_n
=\operatorname{TC}(E^m)-\operatorname{TC}(B^m)-\sum_i\kappa_i
=\sum_i[\Theta_i-c_n].}
\tag{3.2}
\]
并且 Theta_i−c_n=I(E_i:M_i)−I(B_i:M_i)−kappa_i。Theta已含单块Ic基线，不能再误减一次kappa。

### 3.2 实际补信道具有正量子容量

对每个固定 n≥4、p>0，Np=(1−delta)id+delta replacer，delta=4p/3，给
\[
K_n(\rho)\succeq(2p/3)^n I_B>0,\quad
C_{K_n}\succeq(2p/3)^nI_{BA}>0.
\tag{3.3}
\]
Gram 正规形 E(rho)=L(I_B⊗rho)L†、L满列秩，故 rank E(rho)=b rankrho，且精确保留支持包含关系。

取两个正交纯输入 psi0、psi1，rho_t=(1−t)psi0+tpsi1。令 P0 为 Epsi0 的核投影，q=TrP0 Epsi1>0。环境熵开秩，而Bob纯输入输出满秩，因此
\[
S(E\rho_t)=S(E\psi_0)+qt\log_2(1/t)+O(t),\quad
I_c(K_n,\rho_t)=-qt\log_2(1/t)+O(t)<0.
\tag{3.4}
\]
于是 Q(E_n)≥Ic(E_n,rho_t)>0。此处只用每个固定n的正性，不声称其下界有好的n规模。

### 3.3 实际原始边界可以逼近任意有限量子记忆

给任意有限M与任意xi_AM。由Q(E)>0，可用等距J:M→A_n^⊗r和恢复D:E_n^⊗r→M使D E^r AdJ与id_M的diamond误差≤delta_c。取恢复的完整等距W_D:E^r→MF，Stinespring连续性给
\[
(W_D\otimes I_{B^r})V^{\otimes r}J
\approx I_M\otimes|\zeta\rangle_{FB^r},
\tag{3.5}
\]
算子范数误差≤sqrt(delta_c)。所以原始E^r经等距后接近xi_AM⊗zeta_F，额外F与局部块独立。

令t=sqrt(delta_c)≤1，b=2^n、e=b d_n，Winter条件熵连续性给
\[
\left|\Theta_{\rm actual}-\Theta_K(\xi_{AM})\right|
\le2t(\log_2b+\log_2e)+2(1+t)h_2\!\left(\frac{t}{1+t}\right).
\tag{3.6}
\]
误差不依赖巨大原始边界维数。不能仅用“解码后的M接近目标”代替3.5；有符号相关差在记忆上的任意数据处理中不单调。

因此即使固定局部边缘rho_A，仍严格有
\[
\boxed{\sup_{\substack{\text{全部实际混合边界}\\\xi_A=\rho_A}}\Theta_K
=\sup_{M,\,\xi_{AM}:\xi_A=\rho_A}\Theta_K(\xi).}
\tag{3.7}
\]
这只陈述逐项数学优化的可达集合，不给原协议免费环境访问权。完整证明在agents/boundary.md A1–A18。

### 3.4 逐步次线性上界在实际模型中失败

纯AM输入给Theta=−Ic(K,rho_A)。原实际Choi输入估计和自包含no-cloning converse给
\[
I_c(K_n,\pi_n)=n[1-h_4(p)]+O(\log n),\quad
c_n\le n(1-4p),\quad h_4(p)=H(1-p,p/3,p/3,p/3).
\tag{3.8}
\]
故
\[
\boxed{\sup_{\rm actual}(\Theta_i-c_n)
\ge n[h_4(p)+4p-2]-[n-\log_2d_n].}
\tag{3.9}
\]
在h4(p)+4p>2的非空区域，此为正的线性规模；因为h4(1/4)+1−2=1−(1/2)log₂3>0，该区域包含1/4左侧开邻域。

这些见证的全块输入可严格纯，所以全局Ic=0、sum_iTheta_i=0：局部大正项必须被其他实际增量支付。把一个固定有限见证附到任意趋近q_n的长输入序列，单位使用率损失趋零，而坏局部项不消失。因此全局近最优性也不推出“每一项都小”。可尝试控制坏项密度、累计贡献或量子边界的形成成本。

这是逐项包络方法的反例，不是全局tight目标的反例。它说明历史共同来源不能在分别取上确界后重建。

## 4. 真正全m有效的浴证书，以及它丢掉的支付

任意有限实际浴等距W:E→CF，定义
\[
f_W(\rho)=\tfrac12[S(B|C)+S(B|F)]=\tfrac12I(R:B|C),
\]
\[
P_W(\rho)=\tfrac12[I(R:F|C)+I(R:C|B)]\ge0.
\tag{4.1}
\]
纯态对偶直接给f_W=Ic+P_W。条件熵次可加性对任意m、任意相关输入给
\[
I_c(K^{\otimes m},\rho)\le f_{W^{\otimes m}}(\rho)
\le\sum_if_W(\rho_i)\le mU_W,\quad U_W=\max_\rho f_W(\rho).
\tag{4.2}
\]
故U_W≥Q(K)。这一量子squashing结构及其容量作用属于已有Takeoka–Guha–Wilde方法；本轮逐项重构并接入价格。

令
\[
C_W^{(m)}=\tfrac12[\operatorname{TC}((BC)^m)-\operatorname{TC}(C^m)
+\operatorname{TC}((BF)^m)-\operatorname{TC}(F^m)]\ge0.
\tag{4.3}
\]
则精确地
\[
\boxed{I_c(K^{\otimes m},\rho)-mc_n
=\sum_i[P_W(\rho_i)-\kappa_i]
-P_{W^{\otimes m}}(\rho)-C_W^{(m)}(\rho).}
\tag{4.4}
\]
后两项非负，正是简单局部上证书全局化时删除的共同支付。它们有明确定义，但目前没有独立的有效下界足以抵消全部局部正项；用4.4重述这种下界不算证明。

利用S_n不可约性，对W加复制到C/F的群标签，得到f_sym(rho)=avg_g f_W(Ug†rhoUg)≤f_W(pi)。因此无需交换minmax就有
\[
\boxed{\inf_W\max_\rho f_W(\rho)=E_{\rm sq}(\Omega_n),\quad
\Omega_n=(\mathrm{id}\otimes K_n)(\Phi_{d_n}).}
\tag{4.5}
\]
没有证明squashing辅助维数界，也没有把该下确界当有限可计算优化。下一节证明这类证书在高p区不能趋紧。

## 5. 一整类上证书在实际模型中必然不tight

### 5.1 精确singlet Choi模拟

S_n在A_n的表示Ug不可约，Bob上物理置换为Wg。其归一化Choi为Omega_n。过完备Bell POVM
\[
M_g=\frac{d_n^2}{|S_n|}|\Phi_g\rangle\langle\Phi_g|,\quad
|\Phi_g\rangle=(U_g^\dagger\otimes I)|\Phi_{d_n}\rangle
\tag{5.1}
\]
由不可约twirl满足sum_g M_g=I。每个结果g在Bob产生未归一化K_n(Ug rho Ug†)/|S_n|，发送g并施加Wg†即恢复K_n(rho)。这个模拟精确保留任意外部参考。

因此
\[
\boxed{Q_2(K_n)=D_{\leftrightarrow}(\Omega_n).}
\tag{5.2}
\]
一向用K_n制备Omega_n再蒸馏；另一向将任意自适应双向协议中的每次K_n替换为5.1，得到Omega_n^⊗m上的LOCC蒸馏。

### 5.2 K4是全长度解析见证，不是数值外推

令P0为四spin总自旋0投影、rank2。Pauli展开给
\[
\sum_{|P|=0}|\operatorname{Tr}P_0P|^2=4,\quad
\sum_{|P|=2}|\operatorname{Tr}P_0P|^2=8,\quad
\sum_{|P|=4}|\operatorname{Tr}P_0P|^2=20.
\tag{5.3}
\]
Alice发送编码半Bell对，Bob投影P0，成功概率s和条件逻辑Bell fidelity F为
\[
s=\frac{1+2\lambda^2+5\lambda^4}{8},\quad
sF=(1-p)^4+2(1-p)^2(p/3)^2+5(p/3)^4.
\tag{5.4}
\]
在cloning边界p*=1/4，
\[
s_*=\frac{233}{648}>\frac13,\quad
F_*=\frac{841}{932},\quad q_*=1-F_*<\frac1{10}.
\tag{5.5}
\]
反馈成功位置，再twirl/hash，标准Bell hashing率给每成功对1−h2(q*)−q*log₂3>17/50；整数不等式10¹⁰<2⁵9⁹、3⁵<2⁸即可严格认证此常数。因此
\[
Q_2(K_4,p_*)>17/150.
\tag{5.6}
\]
低噪声p≤p*可由Bob追加噪声达到p*，故此下界对全部p≤p*成立。Bob→Alice成功反馈不可省，因此它不是原单向率下界。

对每个偶数n≥4，A4^⊗floor(n/4)加固定singlet对是An合法子空间，实际噪声独立。平行协议给
\[
Q_2(K_n,p)>\frac{17}{150}\lfloor n/4\rfloor.
\tag{5.7}
\]
完整Pauli投影证明、确定成功数量的大数律步骤、无额外预共享纠缠的hashing归属均在root/irreversibility.md R1–R16及agents/composition.md D33.16–27。

### 5.3 全证书族的方法障碍

**定理。** 任意U_n≥Q₂(K_n)满足
\[
\boxed{\liminf_{n\to\infty,\ n\ \mathrm{even}}\frac{U_n-c_n}{n}
\ge\frac{17}{600}-(1-4p)=4p-\frac{583}{600}.}
\tag{5.8}
\]
因c_n≤n(1−4p)，将5.7直接相减即可。于是
\[
\boxed{583/2400<p<1/4\ \Longrightarrow\ \text{该类证书归一化松弛不能趋零}.}
\tag{5.9}
\]
若199/800≤p<1/4，下界至少7/300>1/50。该区间及常数用于解析定理，不依赖任何固定数值检验点。

5.2使EF(Omega_n)、EC(Omega_n)、Esq(Omega_n)及真正覆盖Q₂的Rains/PPT证书均在此类。特别地，全部canonical正交Kraus lifts的最小证书恰EF(Omega_n)；即使在r次宏块上优化任意集体Kraus表示，仍得到EF(Omega_n^⊗r)/r。对所有r取下确界是EC(Omega_n)≥Q₂(K_n)。因此增大这种集体优化的规模也不能消除5.8的间隙。

这排除的是证书族，不反驳最终单向tight目标；也不能把“使用SDP”的所有方法都归入。一般可降级扩展的Q可能小于其Q₂，故不受本定理一概排除。

## 6. 保留单向性的证书：同Choi输入与CP相容条件

### 6.1 全可降级扩展族的一输入规约

考虑所有有限维输出扩展Ktilde:A_n→BF，Tr_F Ktilde=K_n，且Ktilde可降级，定义
\[
U_{\rm deg}(K_n)=\inf_{\widetilde K\ \rm degradable}Q(\widetilde K).
\tag{6.1}
\]
对任何扩展加群轨道标签，Bob与环境各持一份；分支Ic平均，凹性给
\[
I_c(\widetilde K^{\rm sym},\rho)
=\frac1{|S_n|}\sum_g I_c(\widetilde K,U_g^\dagger\rho U_g)
\le I_c(\widetilde K,\pi_n).
\tag{6.2}
\]
实际边缘仍是K_n，新扩展仍可降级，rho=pi_n达到等号。因此
\[
\boxed{U_{\rm deg}(K_n)
=\inf_{\widetilde K\ \rm degradable}I_c(\widetilde K,\pi_n).}
\tag{6.3}
\]
这里对称化的是凹证书，不是原来的非凹Ic(K_n,rho)。不预设inf达到或辅助维数有上界。

固定实际Choi纯化Omega_RBE。任何扩展来自实际浴等距J:E→FG，omega^J_RBFG=(id_RB⊗J)Omega(id⊗J†)。扩展可降级当且仅当存在CPTP模拟器D:BF→G满足
\[
\boxed{(\mathrm{id}_R\otimes\mathcal D)\omega^J_{RBF}
=\omega^J_{RG}.}
\tag{6.4}
\]
因为pi_n忠实，此Choi恒等式等价于整个输入代数上的通道降级。固定有限J时，D的存在是有限SDP可行性问题；J与维数的整体优化仍非凸、未受控。

定义
\[
z_n=\inf_{J,\mathcal D\ \rm satisfying\ (6.4)}I(R:F|B)_{\omega^J},\quad
\alpha_n=c_n-I_c(K_n,\pi_n)\ge0.
\tag{6.5}
\]
条件熵链式法则给
\[
\boxed{U_{\rm deg}(K_n)-c_n=z_n-\alpha_n\ge0.}
\tag{6.6}
\]
这是一个固定实际物理态上的优化：最少需要把多少浴参考信息交给Bob，才能让剩余环境可由Bob模拟；与原输入优化优势比较。6.4只模拟RG边缘，不等同于完整Markov恢复。

6.6仍是精确规约，不是趋紧定理。若能给一个明确可行J,D及一个明确输入omega，建立下节的共同小价格，就可形成有效证书；若原私密容量与量子容量存在广延差，此族也会过松。

### 6.2 为何不要求原始旗标信息本身次线性

所有可降级扩展都满足U≥P(K_n)≥Q(K_n)，但不一定上界Q₂。Smith–Smolin的交换对称构造给任意反降级K一个Q=0的可降级扩展，严格的Tr_F边缘形式可通过保留Bob后处理的Stinespring输出得到。因此p=1/4时
\[
U_{\rm deg}(K_n)=c_n=0,\quad
z_n=\alpha_n=-I_c(K_n,\pi_n).
\tag{6.7}
\]
右侧可以线性增长，但净差为0。这是一个自洽边界检查：需要控制净价格，不能先要求z_n=o(n)。该边界不证明任何固定p<1/4的有效误差。

固定一个单物理位点不可约协变可降级扩展Phi，u=Q(Phi)，再取Phi^n限制An，仅有
\[
nu-[n-\log d_n]\le Q(\Phi^{\otimes n}\mathrm{Ad}_{V_n})\le nu.
\tag{6.8}
\]
证明用完整物理pi参考下的协变相对熵恒等式及DPI，输入相对熵正好n−log d_n。故固定乘积扩展的归一化松弛趋于u−R；只增大singlet块长不能改变它的首项。

## 7. 同一明确输入必须同时支付两项

固定经对称化的协变可降级扩展，完整浴E等距为FG，扩展Bob为BF，补输出为G。令pi=pi_n，定义所有相对熵使用相应固定输出Ypi：
\[
D_Y(\rho)=D(Y\rho\Vert Y\pi),\quad
h(\rho)=I(R:F|B)_\rho,
\quad\mathfrak t(\rho)=D_{BF}(\rho)-D_G(\rho)\ge0.
\tag{7.1}
\]
末非负由扩展降级器的数据处理。输入不可约协变使S(Yrho)=S(Ypi)−D_Y(rho)。因此
\[
\boxed{h(\rho)=h(\pi)
-[D_{BF}(\rho)-D_B(\rho)]
-[D_{FG}(\rho)-D_G(\rho)].}
\tag{7.2}
\]
两括号均非负，分别是实际丢弃F的相对熵损失。扩展由pi优化，记U=Q(Ktilde)，便有
\[
\boxed{U-I_c(K_n,\omega)=h(\omega)+\mathfrak t(\omega)
\quad\text{对每个明确合法输入 }\omega,}
\]
\[
\boxed{U-c_n=\min_\rho[h(\rho)+\mathfrak t(\rho)].}
\tag{7.3}
\]
这两项均非负：一项是扩展额外给Bob的参考信息，另一项是该输入相对扩展最优值的亏损。好码可有小h，却未必有小t；接近扩展最优输入可有小t，却未必有小h。必须在同一输入、同一扩展上同时控制。

对应输入BKM曲率分别为
\[
\mathfrak t''=\frac{Q_{BF\rho}(BFX)-Q_{G\rho}(GX)}{\ln2}\ge0,
\]
\[
-h''=\frac{Q_{BF\rho}(BFX)-Q_{B\rho}(BX)
+Q_{FG\rho}(FGX)-Q_{G\rho}(GX)}{\ln2}\ge0.
\tag{7.4}
\]
因此实际Ic曲率的符号竞争被写成同一输入几何上的正DPI损失竞争；没有证明普适支配，否则会错误推出实际Ic凹。

对于canonical扩展，F/G各是rank-one环境测量标签X，FG整体仍保存跨标签相干。其价格
\[
h(\rho)=I(R:E)-I(R:X).
\tag{7.5}
\]
Koashi–Winter/HJW及B路的canonical优化给
\[
U_{\rm can}-c_n
=\delta_E(\Omega_{RE})-[c_n-I_c(K_n,\pi_n)].
\tag{7.6}
\]
其中delta_E为测量E一侧的discord。优化测量的完整实际核为
\[
\Omega_{RE}=\frac1{d_n}\sum_{P,Q}\sqrt{w_Pw_Q}
[V_n^\dagger Q^\dagger PV_n]^T\otimes|P\rangle\langle Q|.
\tag{7.7}
\]
原Pauli标签本身满足条件R态恒为pi，I(R:P)=0，故完整原始旗标得到可逆上界log d_n。换Kraus测量可改善，但第5节已排除整个canonical族在高p区归一化趋紧。

## 8. 定量恢复定理提供必要价格，不提供尾上界

给任意有限信道K、任意输入rho及其完整纯化psi_rho，定义同参考的状态检验降级缺口
\[
e_\rho(K)=\inf_{\mathcal D:B\to E}
\|(\mathrm{id}_R\otimes[K^c-\mathcal DK])\psi_\rho\|_1.
\tag{8.1}
\]
对任何可降级输出扩展，其h=I(R:F|B)满足
\[
\boxed{e_\rho(K)\le4\sqrt{1-2^{-h}},\qquad
h\ge-\log_2(1-e_\rho(K)^2/16)\ge\frac{e_\rho(K)^2}{16\ln2}.}
\tag{8.2}
\]
证明：Fawzi–Renner给R:B→BF使扩展态与RK态的purified distance≤sqrt(1−2^-h)。Uhlmann给从扩展环境G到RK的环境（含原E）的等距比较，再丢弃恢复器额外环境，得S:G→E使第一段trace误差≤2sqrt(1−2^-h)。用扩展降级器G=D_ext Ktilde，再将Ktilde替换成RK，同输入收缩再付同样误差。S D_ext R为原K的合法状态检验降级器。没有把该恢复器错误升级为所有输入通用。

若rho在支持S上忠实，lambda_min(rho|S)>0，带权Choi转diamond还须付lambda_min^-1。实际限制K_n|S的fullChoi/纯Bob满秩排除任何rank≥2支持的精确降级。由此得到：若固定n的c_n>0，任取原Ic最优混态rho_*，对所有可降级扩展统一有
\[
\boxed{U-c_n\ge
\frac{\lambda_{\min}(\rho_*|S_*)^2\,\epsilon_{\rm deg}(K_n|S_*)^2}{16\ln2}>0.}
\tag{8.3}
\]
这排除该族在此固定n精确碰到c_n，甚至容许无界扩展维数。但未知最优输入谱与支持缺口没有好的n规模，故不能推出除以n后仍为正，也不证明q_n>c_n。

E路还把完整map降级障碍量化：令mu=(2p/3)^4，则
\[
\boxed{\epsilon_{\rm deg}(K_n)\ge\epsilon_{\rm deg}(K_4)
\ge\frac{32\mu^2}{1+2\mu}>0\qquad(n\ge4\text{偶数}).}
\tag{8.4}
\]
证明要点：固定pure psi，Q投影到supp Epi中与supp Epsi正交部分；Kpsi≥tKpi，q=TrQ Epi>0。epsilon-close降级器要求epsilon/2≥t(q−epsilon/2)，故epsilon≥2tq/(1+t)。K4可取t=2mu、q≥8mu。再以实际singlet对padding传到所有n。它仅排除全输入近似降级误差趋零；对pi的8.2下界仍带d_n^-2，通常指数弱。

## 9. 文献作用、验证与交付范围

本轮从容量上界、纠缠成本/不可逆性、环境测量、量子Markov恢复、完全条件化、固定问题层级和算子熵张量化等方向检索。没有声称穷尽全部arXiv。主要精读范围：

| 一手文献 | 实际使用及限制 |
|---|---|
| Winter–Yang 1505.00907 §IV.B Lemma16/Thm17 | canonical Kraus lifting与channel EOF；本轮给实际不可约协变直接证明，非首创 |
| Smith–Smolin 0712.2471 §II–III | additive/degradable扩展与反降级交换扩展；不能推断所有扩展趋紧 |
| Smith–Smolin–Winter quant-ph/0607039 Thm6 | Qss在degradable上等于Q，故Q≤Qss≤Udeg；未见Udeg=Qss或辅助维数截断 |
| Takeoka–Guha–Wilde 1310.0129 Lemma4/Cor6/Thm9 | 浴squashing凹证书及双向上界；本轮精确支付与实际方法障碍 |
| Koashi–Winter quant-ph/0310037 Thm1 | EOF与环境测量相关的互补恒等式；不免费舍弃discord |
| Fawzi–Renner 1410.0664及Junge等1509.07127 | 恢复下界与同参考充分性；不反向推出小价格 |
| KSW quant-ph/0605009及Winter1507.07775 | coherent恢复及条件熵连续性；避免巨大记忆维数误差 |
| Bennett等quant-ph/9604024 §3.2.3 | 标准Bell hashing率1−H，成功反馈另计双向资源 |
| Berta等1108.5357 | channel EC正则化/minmax；成本不是单向容量 |
| Horodecki等quant-ph/0404096 | EOF/EC locking，禁止无证明迁移Ic的标签熵融合支付 |
| Fang2610.00187及其2606.17729张量化来源 | 支持线和全张量幂证明思路；未把两qubit结论套到高维encoded Choi |
| Yang2609.33815 §II | 恢复与模余项区分的启发；不依赖其新公式证明主结论 |
| 1810.12197 AppA.6 | 固定信道/消息保真度层级，未提供任意使用次数一致容量converse |

各agent文件列出精确URL、读取范围和完整证明。主结果经E逐式核查，root/D独立计算K4投影与模拟，B/C互核价格和扩展条件。没有低阶优化扫描、数值包络或尾幂猜测。

唯一验证脚本verification/verify_round33_exact.py仅用Python标准库的Gaussian有理数/Pauli代数，精确核查P0²=P0、rank2、Pauli权重平方和[4,0,8,0,20]、s/F有理数、cloner全部矩阵单位边缘和hashing整数界。全部通过；它是代数诊断，不是容量优化或原操作率数值证书。

## 10. 对最终目标的准确影响与下一条桥

现在可明确停止把以下机制单独当成普适主桥：独立约束每个实际条件增量、依赖全Kn的diamond近似降级误差随n消失、在高p区优化覆盖Q₂的证书期待单向tight、仅把既有单点扩展重复到更大singlet。

正面保留的是：全量子记忆融合和有限操作率转换；固定Choi上的真实浴核；6.4的CP相容约束；7.3同输入的两个非负价格；4.4明确的累计负支付。它们把“证书是否合法”和“其松弛为何能小”分开了。

一个具体充分突破可以陈述为：构造明确的、真正单向适用的协变可降级扩展及明确输入omega_n，证明
\[
h_n(\omega_n)+\mathfrak t_n(\omega_n)\le\varepsilon_n,
\quad \varepsilon_n/n\to0\text{且有可计算模数}.
\tag{10.1}
\]
此时以L_n=Ic(K_n,omega_n)，式1.5立即给
\[
\boxed{R-\frac{a_{kn}}{kn}
\le\frac{\varepsilon_n}{n}+E_F(n)+\frac{15}{\sqrt k}+\frac1{kn}.}
\tag{10.2}
\]
另一条可能是保留4.4的全局P与C，证明由实际边界形成成本强制支付的累计定理，而不对每项独立取包络。二者都还缺新比较不等式；10.1不是本轮已证明的结论，也不预设它对全部可降级扩展族必能实现。

还须检查P(K_n)−Q(K_n)或Qss(K_n)−Q(K_n)是否给所选单向证书留下广延松弛。本轮没有证明actual模型存在这种分离。若出现解析方法间隙，应更换证书族，而不继续靠扩大数值规模。

**本轮没有闭合最终tight值，但证明了两类原先不能排除的主路线障碍，并把仍可能成功的单向证书规约到同一实际Choi态的可检查CP条件与共同价格。接下来的新增定理必须解释共同小价格或跨历史累计补偿；精确表示本身已不足以完成这一步。**
