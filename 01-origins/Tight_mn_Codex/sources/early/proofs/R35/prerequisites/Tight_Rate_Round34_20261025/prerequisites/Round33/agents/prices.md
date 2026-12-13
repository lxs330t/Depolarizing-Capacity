# C：实际环境测量损失、局部价格与上证书的两项正支付

日期：2026-10-25。所有信息量为 log₂。固定任意 0<p<1/4、偶数 n，完整 singlet A=A_n，d=dim A，B 为 n 个物理 qubit。K=K_n=N_p^⊗n Ad_V，E=K^c 为实际完整环境。c=max Ic(K,rho)。本文不给 tight 率或有效消失模数；给出一般解析价格结构与确切的证书方法边界。文献已有的 Koashi–Winter、恢复定理明确归属，不声称优先权。

## C1. 任意输出扩展都是实际环境的分裂

固定 K 的 Stinespring W:A→BE。若 Ktilde:A→BF 满足 Tr_F Ktilde=K，取其 Stinespring Wtilde:A→BFG。Stinespring 唯一性给环境等距 J:E→FG（必要时增加固定纯辅助），使

\[
\widetilde W=(I_B\otimes J)W.
\tag{C1}
\]

因此原实际环境 E 可等距识别为 FG 的固定支持，扩展只是在同一个实际噪声实现中将 F 交给 Bob。取任意输入 rho，psi_RA 是其完整纯化，则输出 omega_RBFG 为纯态。由条件熵链式法则及纯态对偶，

\[
\begin{aligned}
h(\rho)&:=I_c(\widetilde K,\rho)-I_c(K,\rho)\\
&=S(BF)-S(G)-S(B)+S(FG)\\
&=S(F|B)+S(F|G)\\
&=I(R:F|B)=I(R:F|G)\\
&=I(R:E)-I(R:G)\ge0.
\end{aligned}
\tag{C2}
\]

这里的 R 随 rho 的纯化改变，最后两式全部在同一真实 Stinespring 态中使用。F 不被当成原任务的免费资源；它仅属于容量上界的扩展。由于 C2 的两个条件熵均为线性输出态的凹函数，h(rho) 对输入凹（即使 K 或 Ktilde 的相干信息不凹）。

若 Ktilde 可降级，U=Q(Ktilde)=max Ic(Ktilde)，则

\[
U-c=\max_\rho\{h(\rho)-[c-I_c(K,\rho)]\}.
\tag{C3}
\]

C3 是定义的精确展开，不是已证的小上界。

## C2. 协变扩展中的两个正相对熵损失

假设有限群 H 在 A 上不可约，且共同 Stinespring 分裂满足乘积协变：输入 U_g 对应输出 B,F,G 上的酉 W_g^B,W_g^F,W_g^G。B 路的群对称化扩展满足此条件；canonical Kraus lift 的 F,G 各携带相同标签置换。令 pi=I_A/d。每个约化输出映射 Y∈{B,BF,G,FG} 都协变。

对输出参考 sigma_Y=Y(pi)，所有对数限制到其固定支持。由 Schur 引理，Y†(log sigma_Y) 为输入上的标量；其在任意 rho 的期望相同。故对所有合法 rho，

\[
D_Y(\rho):=D(Y\rho\Vert Y\pi)=S(Y\pi)-S(Y\rho).
\tag{C4}
\]

由 Tr_F:BF→B 和 Tr_F:FG→G 的 DPI，定义两项非负损失

\[
\begin{aligned}
\mathfrak b(\rho)&=D_{BF}(\rho)-D_B(\rho)\ge0,\\
\mathfrak e(\rho)&=D_{FG}(\rho)-D_G(\rho)\ge0.
\end{aligned}
\tag{C5}
\]

C2、C4 逐项代入得到

\[
\boxed{h(\rho)=h(\pi)-\mathfrak b(\rho)-\mathfrak e(\rho).}
\tag{C6}
\]

因此 h 的最大值在 pi，且离开 pi 后的下降，恰是同参考下两次实际丢弃 F 的相对熵支付之和。不能用不匹配参考的 DPI 拼接出此结论。

若 Ktilde 可降级，存在 D:BF→G 满足 D Ktilde=G。于是还有非负项

\[
\mathfrak t(\rho):=D_{BF}(\rho)-D_G(\rho)\ge0.
\tag{C7}
\]

它恰是扩展相干信息的优化亏损：

\[
I_c(\widetilde K,\pi)-I_c(\widetilde K,\rho)
=D_{BF}(\rho)-D_G(\rho)=\mathfrak t(\rho).
\tag{C8}
\]

可降级相干信息凹，群平均 pi，故 U=Ic(Ktilde,pi)。结合 C2、C8 得到不含原优化器 oracle 的精确有限证书：

\[
\boxed{U-I_c(K,\omega)=h(\omega)+\mathfrak t(\omega)}
\qquad\text{对任意明确合法比较输入 }\omega.
\tag{C9}
\]

进而

\[
\boxed{U-c=\min_\rho[h(\rho)+\mathfrak t(\rho)].}
\tag{C10}
\]

两项分别是额外参考信息和扩展优化亏损，均非负。小 h 的输入未必使证书接近原相干信息最优值，因为 t 可仍然很大。若已经由解耦构造出小环境泄漏的好码输入，只能得到 h≤I(R:E) 小，不能省去 t。

反过来，若明确输入 omega 满足 h(omega)+t(omega)≤epsilon_n，就有完整容量上证书 U−c≤epsilon_n；接主控的融合和长度转换得到最终有限操作率误差。这是一个充分条件，但本文没有证明它能随 n 次线性。

还可将 C9 写为有符号相对熵的精确关系：

\[
I_c(K,\rho)-I_c(K,\pi)
=D_{FG}(\rho)-D_B(\rho)
=\mathfrak b(\rho)+\mathfrak e(\rho)-\mathfrak t(\rho).
\tag{C11}
\]

因此原输入优化中的非凹性，来自两个正丢弃损失与一个正降级损失之间的竞争。没有理由从三项各自非负推出其中一个支配另两个。

## C3. 相同价格的 BKM 曲率分解

在相关固定支持的内部取可微输入 rho、Hermitian 切向 X，令 Q_sigma 为自然对数 BKM 型。固定参考相对熵的二阶导数为 Q/ln2，故

\[
\begin{aligned}
\frac{d^2}{dt^2}\mathfrak t(\rho+tX)\big|_0
&=\frac{Q_{BF\rho}(BF X)-Q_{G\rho}(GX)}{\ln2}\ge0,\\
-\frac{d^2}{dt^2}h(\rho+tX)\big|_0
&=\frac{Q_{BF\rho}(BF X)-Q_{B\rho}(BX)
+Q_{FG\rho}(FG X)-Q_{G\rho}(GX)}{\ln2}\ge0.
\end{aligned}
\tag{C12}
\]

第一式由降级 DPI 的 BKM 单调性；第二式由两次丢弃 F 的 BKM 单调性。两者相减恢复实际输入曲率

\[
\frac{d^2}{dt^2}I_c(K,\rho+tX)\big|_0
=\frac{Q_{E\rho}(EX)-Q_{B\rho}(BX)}{\ln2}.
\tag{C13}
\]

这给出一个真正处于同一输入几何的正项分解，而非把噪声方向的正 Gram 误当输入曲率。若要证明全输入 Hessian 支配以推出 Ic 凹，就会与实际开秩非凹性冲突。应保留有限的两项竞争或受控积分，不采用普适曲率排序。

## C4. canonical Kraus lift 的价格就是实际环境测量损失

固定任意 Kraus 表示 K(rho)=sum_x A_x rho A_x†，canonical lift 的共同等距为

\[
\widetilde W=\sum_x A_x\otimes|x\rangle_F|x\rangle_G.
\tag{C14}
\]

G 是实际环境测量的 classical outcome X；FG 在 span{|xx>} 中仍保留环境相干性。纯化输入下每个 x 的 RB 条件态为纯态，令 p_x=Tr A_x rho A_x†。由条件熵直接得

\[
I_c(\widetilde K,\rho)
=\sum_xp_x S(A_x\rho A_x^\dagger/p_x)
=S(\rho)-I(R:X).
\tag{C15}
\]

因此

\[
\boxed{h(\rho)=I(R:E)-I(R:X).}
\tag{C16}
\]

原补信道的量子相关并未被免费替换为测量结果；两者之间的差恰是要支付的旗标信息。若 M 是 E 上某一测量，C16 是该测量的 mutual-information loss；优化测量后才是对应的一侧 discord。

在 pi 输入，记实际 Choi 纯化 Omega_RBE、Omega_RB=J_K/d。定义

\[
J^{E\to R}(\Omega_{RE})=\max_{\{M_x\}} I(R:X),\qquad
\delta_E(\Omega_{RE})=I(R:E)-J^{E\to R}(\Omega_{RE}).
\tag{C17}
\]

Koashi–Winter 的已有恒等式为

\[
E_F(\Omega_{RB})+J^{E\to R}(\Omega_{RE})=S(R)=\log_2d.
\tag{C18}
\]

其关键是 HJW：RB 的任意纯态分解可由纯化环境 E 的 rank-one POVM 产生；反之 rank-one POVM 给纯态分解。一般 POVM 细化为 rank-one 后，条件 R 熵的平均不会增加，因此同一个优化同时给 E_F 与 J。本文借用该已有定理；没有将其计为新成果。

B 路证明：对不可约协变 K，对所有 canonical Kraus lifts 的容量上证书取 inf，精确等于 E_F(Omega_RB)。其论证保留完整 Kraus 优化并群对称化，使扩展最优输入为 pi。于是最优 canonical 价格与原相干信息最优值的关系是

\[
\boxed{
U_{\rm can}-c
=\delta_E(\Omega_{RE})-[c-I_c(K,\pi)].
}
\tag{C19}
\]

这是同一个实际 Choi 态上的准确价格账本。C19 的右侧非负由 Ucan≥Q(K)≥c 保证，但其有效规模仍未知。不能从环境测量足够精确、从大 n 的某个好码或从抽象不可逆性猜测它趋零。

## C5. 实际加权误差核中的测量优化字典

物理 Pauli Kraus 为 A_P=sqrt(w_P)PV，w_P=(1-p)^(n−|P|)(p/3)^|P|。因此实际 Choi 补态恰为

\[
\Omega_{RE}=\frac1d\sum_{P,Q}
\bigl(A_Q^\dagger A_P\bigr)^T_R\otimes|P\rangle\langle Q|_E
=\frac1d\sum_{P,Q}\sqrt{w_Pw_Q}
\bigl[V^\dagger Q^\dagger PV\bigr]^T_R\otimes|P\rangle\langle Q|_E.
\tag{C20}
\]

任意 rank-one POVM |u_x><u_x|，sum_x|u_x><u_x|=I_E，等价于 Kraus 混合

\[
B_x=\sum_P\overline{u_{x,P}}A_P,
\qquad
p_x=\frac{\operatorname{Tr}B_x^\dagger B_x}{d},
\qquad
\Omega_{R|x}=\frac{(B_x^\dagger B_x)^T}{\operatorname{Tr}B_x^\dagger B_x}.
\tag{C21}
\]

因此 J 的优化始终在完整实际加权算子核 V†Q†PV 上进行，包含所有重数与相干关系。若只固定 Pauli 基标签，A_P†A_P=w_P I，条件 R 态均为 pi，故 I(R:P)=0，C15 给 Ufull=log d。对环境先混合再测量才可能提取 R 的 classical information。这个现象解释了为什么“原始错误标签完整”不等于“证书松弛小”。

## C6. 精确零价格的结构障碍

**引理。** 对实际 K_n 的任意可降级扩展，若 rho 的 rank≥2，则 h(rho)>0；纯 rho 时 h(rho)=0。

**证明。** 令 S=supp rho，J_S:C^r→A 为等距，r≥2。rho 在 S 上忠实。若 h=I(R:F|B)=0，量子 Markov 恢复定理给 CPTP R_B→BF 满足

\[
(\mathrm{id}_R\otimes\widetilde K_S)(\psi_\rho)
=(\mathrm{id}_R\otimes\mathcal R K_S)(\psi_\rho).
\tag{C22}
\]

纯化 psi_rho 在 S 上有可逆 Schmidt 系数，因此乘左右 rho^(-1/2) 后由 Choi 同构推出通道恒等式 Ktilde_S=R K_S。又有 K_S=Tr_F Ktilde_S，所以两通道后处理等价。

后处理反转补信道顺序：若 N2=T N1，将 T 的 Stinespring 接在 N1 后，N1 的环境可由 N2 的环境丢弃新增环境得到，故 N1^c=S N2^c 对某 CPTP S 成立。应用 N2=Ktilde_S=R K_S，再用扩展的降级器 D，得到

\[
K_S^c=\mathcal S\widetilde K_S^c
=\mathcal S\mathcal D\widetilde K_S
=\mathcal S\mathcal D\mathcal R K_S.
\tag{C23}
\]

因此 K_S 可降级。然而实际噪声给 K_S(psi)>0 对每个纯 psi 成立，且 Choi(K_S)>0。设 b=dim B；则纯输入补态 rank b，而忠实输入补态 rank br>b。由于 K_S(psi)>0，可取 t>0 使 K_S(psi)≥tK_S(pi_S)；任何精确降级器将要求 E_S(psi)≥tE_S(pi_S)，与秩矛盾。故 h不能为0。纯 rho 的 R 平凡，CMI为0。证毕。

该引理本身只排除有限 n 上的精确零额外信息。下文 C31 将把它加强为对固定混态 rho、所有扩展维数统一的正下界；但两者都没有给出 Ω(n) 下界，因此不能据此排除 normalized U−c 趋零。

若某个固定扩展的 c>0，则它的 U>c：若 U=c，原 Ic 的某个最优输入 rho 有 h(rho)+t(rho)=0；c>0 强迫 rho 混合，而上述引理给 h>0，矛盾。再次强调，此严格差不提供所需的 n 渐近尺度。

## C7. 恢复定理能说明什么，不能说明什么

C9 中两项都有标准恢复解释。Fawzi–Renner 给 h(rho)≥−log₂F(omega_RBF,(id_R⊗R_B→BF)omega_RB)，这里 F=||sqrt(a)sqrt(b)||_1²。相对熵 DPI 恢复定理对降级器 D 给 t(rho)≥−log₂F(Ktilde rho,R_sigma,D(G rho))，恢复通道只依赖 sigma=Ktilde pi 及 D。

所以小证书差强迫同一输入同时具备两种恢复性质：Bob 可恢复新增 F 的参考相关；降级输出 G 可恢复该输入的扩展 Bob 边缘。第二个是边缘比较，不自动提升为保留任意 R 的信道恢复。恢复下界也不能反向用作 h+t 的小上界。

### C7a. 定量正面定理：状态检验降级缺口强制额外信息价格

对任意信道 N:A→B、固定输入 rho 及完整纯化 psi_RA，定义

\[
e_\rho(N):=\inf_{\mathcal D:B\to E}
\left\|(\operatorname{id}_R\otimes[N^c-\mathcal D N])(\psi_\rho)\right\|_1.
\tag{C24}
\]

这里的降级器允许依赖 rho，但同一个参考 R 保留，且 0≤e_rho≤2。对 N 的任意可降级输出扩展 M:A→BF，额外信息 h=Ic(M,rho)−Ic(N,rho) 满足

\[
\boxed{
e_\rho(N)\le4\sqrt{1-2^{-h}},\qquad
h\ge-\log_2\left(1-\frac{e_\rho(N)^2}{16}\right)
\ge\frac{e_\rho(N)^2}{16\ln2}.
}
\tag{C25}
\]

该定理不要求协变或输入忠实，常数不依赖维数。

**证明。** 固定同一个 psi_rho。Fawzi–Renner 的已有恢复定理给 CPTP R:B→BF，使

\[
F\bigl((\mathrm{id}_R\otimes M)\psi_\rho,
(\mathrm{id}_R\otimes\mathcal R N)\psi_\rho\bigr)\ge2^{-h}.
\tag{C26}
\]

令 P=sqrt(1−2^(−h))。取 N 的 Stinespring A→BE 和 R 的 Stinespring B→BFH，则 RN 的自然环境为 HE。取 M 的环境为 G。必要时将 H 张量一个固定纯辅助，使 dim(HE)≥dim G。Uhlmann 定理应用于两个 RBF 边缘，给等距 U:G→HE，使两纯化的 trace distance≤2P。令 S=Tr_H Ad_U:G→E，丢弃 BF 后有

\[
\left\|(\mathrm{id}_R\otimes N^c)\psi_\rho
-(\mathrm{id}_R\otimes\mathcal S M^c)\psi_\rho\right\|_1\le2P.
\tag{C27}
\]

设 D_M:BF→G 为 M 的精确降级器，M^c=D_M M。同一 C26、Fuchs–van de Graaf 及 CPTP 收缩又给

\[
\left\|(\mathrm{id}_R\otimes\mathcal S\mathcal D_M M)\psi_\rho
-(\mathrm{id}_R\otimes\mathcal S\mathcal D_M\mathcal R N)\psi_\rho\right\|_1\le2P.
\tag{C28}
\]

三角不等式得到 N 的合法状态检验降级器 D= S D_M R，总误差≤4P。对 D 取 inf 得第一式；平方移项取 log 得第二式；−ln(1−x)≥x 得第三式。证毕。E 路已独立核查此证明的全参考与 Uhlmann 维数处理。

若 M 仅近似可降级，用同一输入检验其补信道模拟误差 delta_rho(M)，同一证明逐项再付该误差，给

\[
e_\rho(N)\le\delta_\rho(M)+4\sqrt{1-2^{-h}}.
\tag{C29}
\]

所以 C25 也给保留全部价格的近似版本，不能免费删除扩展自身的降级误差。

### C7b. 忠实输入到完整 diamond 缺口的明确代价

在 S=supp rho 上令 lambda=lambda_min(rho|_S)>0，N_S 为限制输入信道。对任意 Hermiticity-preserving Lambda:N_S输入→E，带权 Choi 滤波给

\[
\|\Lambda\|_\diamond
\le\|J_\Lambda\|_1
\le\lambda^{-1}\left\|(\mathrm{id}_R\otimes\Lambda)(\psi_\rho)\right\|_1.
\tag{C30}
\]

第一式可由任意纯测试向量写成 (X_R⊗I)|Phi_un>、||X||∞≤||X||₂=1 直接证明；第二式将加权 Choi 态左右乘 rho_R^(-1/2)，其算子范数平方为 lambda^(-1)。对降级器取 inf 后

\[
\epsilon_{\rm deg}(N_S)\le\lambda^{-1}e_\rho(N_S),
\qquad
\boxed{h\ge\frac{\lambda^2\epsilon_{\rm deg}(N_S)^2}{16\ln2}.}
\tag{C31}
\]

对实际完整 pi_n，lambda=1/d_n。若接主控已核查的 padding 缺口 epsilon_deg(K_n)≥epsilon_deg(K_4)>0，则

\[
h(\pi_n)\ge\frac{\epsilon_{\rm deg}(K_4)^2}{16\ln2\,d_n^2}.
\tag{C32}
\]

它是明确维数依赖的必要价格，通常指数弱，不能作为渐近广延障碍或原有效尾界。C25 的状态检验下界本身至多给 O(1) 数值，因为 e_rho≤2；要证明或排除 o(n) 证书差，仍需累计结构。

对 C9 的协变可降级证书，进一步有全实际量的必要比较

\[
U-c\ge\min_\rho\left[
-\log_2\left(1-\frac{e_\rho(K)^2}{16}\right)+\mathfrak t(\rho)
\right].
\tag{C33}
\]

C33 仍不声称右侧广延；它给出任何候选小证书差都必须同时通过的同输入检验。

### C7c. 任意维数扩展族的严格有限块方法间隙

若实际 c(K_n)>0，固定一个精确原相干信息最大化输入 rho_*，则其 rank≥2。令 S_*=supp rho_*，lambda_*=lambda_min(rho_*|S_*)。实际限制信道 K_n|S_* 不可降级，有限维降级器集紧给 epsilon_deg(K_n|S_*)>0。对任意可降级扩展，不要求协变，由其容量覆盖单次输入值，

\[
\boxed{
U-c_n\ge h(\rho_*)
\ge-\log_2\left(1-\frac{e_{\rho_*}(K_n)^2}{16}\right)
\ge\frac{\lambda_*^2\epsilon_{\rm deg}(K_n|S_*)^2}{16\ln2}>0.
}
\tag{C34}
\]

右侧与扩展维数和选择无关，所以对全部可降级扩展取 inf 后仍严格大于 c_n。该结论是有限块证书族的严格间隙，不证明 q_n>c_n，也不给随 n 的有效规模；rho_* 及其最小正本征值尚未知。它尤其不能排除该严格间隙除以 n 后趋零。

### C7d. 任意可降级扩展还覆盖完整私密容量

令 P(K) 为不辅助的私密经典容量。对任意 ensemble {p_x,rho_x}，私密信息为

\[
\chi_B-\chi_E
=I_c(K,\overline\rho)-\sum_xp_x I_c(K,\rho_x).
\tag{C35}
\]

可降级 M 的相干信息凹，且纯输入相干信息为0，所以 Ic(M,rho)≥0；C35 给 P^(1)(M)≤max Ic(M)，对最大化输入作纯态分解达到等号。任意 tensor power 仍可降级且相干信息可加，因此 P(M)=Q(M)=U。原 K 是从 M 丢弃 F 得到，Bob 的 Holevo 信息不增加，而原环境 FG 的 Holevo 信息不小于 G；每个 ensemble 的原私密信息不超过扩展值。此关系对任意多次使用成立，故

\[
\boxed{U\ge P(K)\ge Q(K).}
\tag{C36}
\]

对不可约协变 K，任意 sigma 的群轨道平均为 pi，轨道成员的 Ic 相同，C35 给额外的同实际信道下界

\[
\boxed{U\ge P(K)\ge P^{(1)}(K)
\ge I_c(K,\pi)-\min_\sigma I_c(K,\sigma)
=I_c(K,\pi)+c(K^c).}
\tag{C37}
\]

所以从 canonical E_F 家族转向所有可降级扩展，虽然可以避开某些两向任务的松弛，却仍可能保留私密容量相对量子容量的任务间隙。本文没有证明 actual K_n 存在 normalized P−Q 正间隙，不能据此否定该路线；C36–C37 是必须保留的范围条件。

近期 Yang 2609.33815v1 将 Umegaki DPI loss 写成恢复项与非负模边界余项。读取其 §II.1–II.3 后，当前可安全使用的启发是：只控制恢复误差仍可能漏掉正的模余项。其恒等式本身不给 h+t 的消失规模。本文未依赖其新定理证明 C1–C23。

## C8. 阅读来源与当前缺口

- Koashi–Winter, *Monogamy of entanglement and other correlations*, [quant-ph/0310037](https://arxiv.org/pdf/quant-ph/0310037)，读取 §II Theorem 1 及其 rank-one refinement/HJW 证明；C18 是文献已有。
- Kianvash–Fanizza–Giovannetti, *Bounding the quantum capacity with flagged extensions*, [arXiv:2008.02461v2](https://arxiv.org/pdf/2008.02461)，读取引言及 sufficient-condition 结构；其 nonorthogonal flag family 可供 B 路，但本文未把其特定降级条件当作已满足。
- Fawzi–Renner, *Quantum conditional mutual information and approximate Markov chains*, [arXiv:1410.0664v3](https://arxiv.org/pdf/1410.0664)，引言主要定理与零 CMI 恢复含义。
- Junge–Renner–Sutter–Wilde–Winter, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, [arXiv:1509.07127v3](https://arxiv.org/pdf/1509.07127)，§I 的 exact sufficiency 与 universal recovery 定理。
- Yang, *Quantum data processing equality*, [arXiv:2609.33815v1](https://arxiv.org/html/2609.33815v1)，§II.1–II.3 的定义、Poisson/恢复余项与 CMI specialization；仅用作区分恢复部分和正模余项的启发，未借其公式闭合本题。
- Cornelio–de Oliveira–Fanchini, *Entanglement irreversibility from quantum discord and quantum deficit*, [arXiv:1007.0228v3](https://arxiv.org/pdf/1007.0228)，读取引言和 EOF/EC 的正则化与不可逆性范围。一般 mixed-state 不可逆性不证明 actual singlet Choi 的广延间隙。

当前尚缺：为一个明确有效的上证书与明确输入 omega_n，同时证明 h_n(omega_n)+t_n(omega_n)=o(n) 且有可计算模数，或证明该证书族具有不可消除的广延间隙并及时换族。C9 的两项都真实且非负，但目前没有强制它们同时小的实际噪声定理。
