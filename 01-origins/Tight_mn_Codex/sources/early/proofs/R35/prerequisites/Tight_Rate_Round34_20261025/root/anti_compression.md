# 实际环境的反降级压缩：完整扩展族与有限单向证书

日期2026-10-25。所有信息量使用log₂。以下为root解析推导，E已独立核查主要等价与证书方向。有限维，实际完整singlet、全重数、全纯化参考不变。不声称文献优先权；补信道、Choi对称可扩展性、条件熵切平面均有标准来源，本文件在本项目中完整重构并组合。

最终tight率和有效共同价格o(n)仍未证明。本文最主要的正面作用是把先前J和D的双线性可行性改成固定辅助维数下的线性半正定可行性，并给出每一个有限原始可行点即可认证的完整量子容量上界。

## R1. 固定模型和共同参考

固定偶数n、0<p<1/4，A=A_n完整singlet，d=dimA，K=K_n:A→B，E=K^c:A→E为实际补信道。固定StinespringV:A→BE，pi=I_A/d，及其实际Choi纯化
\[
|\Omega\rangle_{RBE}=(I_R\otimes V)|\Phi_d\rangle,
\quad\Omega_R=\pi_R.
\tag{R1}
\]
K对S_n的输入不可约表示协变。沿用第33轮已证的扩展群平均：对全部可降级输出扩展M:A→BF、Tr_F M=K，
\[
U_{\rm deg}(K):=\inf_M Q(M)=\inf_M I_c(M,\pi).
\tag{R2}
\]
右边每个原始M不要求pi最大；对该M群平均并复制标签到Bob/环境后，得到另一个合法可降级扩展，其完整容量恰等于原M的Ic(pi)。不免费twirl原K输入。

## R2. 以环境CPTP压缩取代等距分裂和降级器

令Lambda:E→G为任意有限维CPTP。取其StinespringJ:E→FG，令
\[
M_\Lambda=\operatorname{Tr}_G\operatorname{Ad}_{(I_B\otimes J)V}:A\to BF,
\quad L_\Lambda=\Lambda\mathcal E:A\to G.
\tag{R3}
\]
M_Lambda边缘为K；L_Lambda是其完整补信道。每个输出扩展都可如此实现，必要时增加固定纯辅助，因为Stinespring唯一性把扩展环境分裂识别到原实际E上。

互补性直接给
\[
\boxed{M_\Lambda\text{可降级}\iff L_\Lambda\text{反降级}.}
\tag{R4}
\]
的确，M可降级等价于某D满足DM=L；以L的补信道为M，这正是L反降级的定义。

令tau_RG=(id_R⊗Lambda)(Omega_RE)。RBF G纯，故
\[
I_c(M_\Lambda,\pi)
=S(RG)_\tau-S(G)_\tau
=S(R|G)_\tau
=\log_2d-I(R:G)_\tau.
\tag{R5}
\]
因此
\[
\boxed{
U_{\rm deg}(K)
=\inf_{\Lambda:\,\Lambda\mathcal E\ \rm antidegradable}S(R|G)_\tau
=\log_2d-\sup_{\Lambda:\,\Lambda\mathcal E\ \rm antidegradable}I(R:G)_\tau.
}
\tag{R6}
\]
Lambda自身不必反降级；只要求复合Lambda E反降级。把条件加强成Lambda自身反降级可能引入方法松弛。G维数在整个下确界中尚无统一上限。

对同一分裂，原额外价格在pi为
\[
h(\pi)=I(R:E)_\Omega-I(R:G)_\tau.
\tag{R7}
\]
所以本轮的物理对象是：经过一个让剩余环境信道反降级的压缩，还能保留多少原本真实存在的参考相关。目标不是把全部浴量子信息测量成classical标签。

## R3. 反降级条件等价于一个对称Choi扩展

**引理。** 有限维信道L:A→G反降级，当且仅当其归一化Choi tau_RG存在Theta_RGG'≥0，使
\[
\operatorname{Tr}_{G'}\Theta=\tau_{RG},\quad
\operatorname{Tr}_G\Theta=\tau_{RG'},\quad
G'\simeq G.
\tag{R8}
\]
可额外要求Theta在交换G,G'下不变；对任意满足两边缘相等的扩展做二元平均即可。

**证明。** 若L反降级，取StinespringW:A→GH和反降级器Acal:H→G'，则(id_G⊗Acal)Ad_W是一个广播信道，两个边缘都为L。对其Choi态取交换平均得R8。

反过来，Theta_R=pi_R，因此dTheta为一个CPTP广播信道Bcal:A→GG'的Choi。其G边缘为L。任意同输入、同G边缘的信道扩展，都可由L的完整环境H通过一个CPTP映射到G'得到；由Stinespring唯一性或其纯化给出。于是G'边缘L=Acal L^c，L反降级。证毕。

这是标准反降级—输出二可扩展字典，文献1712.03399介绍并用于qubit刻画；这里的证明不依赖qubit维数。

两份边缘相等和弱单调性还给
\[
2S(R|G)_\tau=S(R|G)_\Theta+S(R|G')_\Theta\ge0,
\quad I(R:G)_\tau\le S(R)=\log_2d.
\tag{R9}
\]
因此R6的条件熵非负，和量子容量上证书的方向自洽。

## R4. 固定g的可行性是线性SDP

固定g=dimG。令C_Lambda为未归一化Choi，输入E、输出G，约束
\[
C_\Lambda\succeq0,\qquad\operatorname{Tr}_G C_\Lambda=I_E.
\tag{R10}
\]
定义已知线性映射T_Omega(C_Lambda)=(id_R⊗Lambda)(Omega_RE)。取Theta_RGG'为另一变量，约束
\[
\Theta\succeq0,\quad
\mathsf S_{GG'}\Theta\mathsf S_{GG'}=\Theta,\quad
\operatorname{Tr}_{G'}\Theta=T_\Omega(C_\Lambda).
\tag{R11}
\]
另一边缘相等自动由交换对称性给出，Theta_R=pi由R10–11给出。故C_Lambda,Theta的全部可行性约束均为线性等式加半正定条件；固定g时可行集合紧（两变量迹固定，有限维且闭）。

R10–11没有J,D的乘积变量，也没有将与原E无关的任意二可扩展态当成可行点。实际输入像约束T_Omega不可删除。

目标S(R|G)是凹函数，其最小化仍非凸；互信息的最大化也仍是凸函数最大化。线性化可行域没有解决整体优化和渐近问题。

## R5. 条件熵切平面给出有限SDP上证书

任取固定忠实锚态sigma_RG>0，不要求它本身是可行输出；定义Hermitian算符
\[
H_\sigma=\log_2\sigma_{RG}-I_R\otimes\log_2\sigma_G,
\qquad\ell_\sigma(\tau)=-\operatorname{Tr}\tau H_\sigma.
\tag{R12}
\]
相对熵DPI在Tr_R下给出精确余项
\[
\boxed{
\ell_\sigma(\tau)-S(R|G)_\tau
=D(\tau\Vert\sigma)-D(\tau_G\Vert\sigma_G)\ge0.
}
\tag{R13}
\]
逐项展开：Dτ||σ−DτG||σG=−Sτ+SτG−Trτlogσ+TrτGlogσG，恰为右侧条件熵差。此式不需要tau与sigma对易。

考虑固定sigma,g的线性SDP
\[
v_{g,\sigma}=\min_{C_\Lambda,\Theta\ \rm satisfying\ R10\!–\!R11}
\ell_\sigma(T_\Omega(C_\Lambda)).
\tag{R14}
\]
任何**原始可行点**给v_primal=ell_sigma(tau)，利用R2、R5、R13得到真正的完整容量上证书
\[
\boxed{Q(K)\le S(R|G)_\tau\le v_{\rm primal}.}
\tag{R15}
\]
第一不等式须使用群平均扩展：若rawM不由pi优化，把它对实际S_n平均并复制标签，容量变为R5，边缘仍是K。因此不要求Lambda本身先协变。

SDP对偶值仅是R14最小值的下界，不能单独作为Q(K)的上界。对偶可用于核查原始解的优化差，但本报告的容量认证依赖实际原始可行点或下面的有严格余项的近似版本。没有交换max/min，也不假定锚优化已找到全局最优。

## R6. 锚平滑损失与任意固定辅助维数的完备性

对可行tau，取sigma_nu=(1−nu)tau+nu pi_R⊗pi_G，0<nu<1。则sigma_nu≥(1−nu)tau，且sigma_nu_R=pi_R。log单调性给D(tau||sigma_nu)≤−log₂(1−nu)。R13于是给
\[
0\le\ell_{\sigma_\nu}(\tau)-S(R|G)_\tau
\le-\log_2(1-\nu).
\tag{R16}
\]
这个锚损失不含g,d或flag维数。

固定g时，由可行域紧和条件熵连续性，R6中的该g最小值Udeg^(g)达到。R13给任何锚的v_gsigma≥Udeg^(g)；对最优tau取R16并nu→0，得
\[
\boxed{\inf_{\sigma>0}v_{g,\sigma}
=\min_{\Lambda:\dim G=g,\Lambda E\ \rm anti}S(R|G)_\tau.}
\tag{R17}
\]
若某g不可行，按+infinity约定。允许任意g后
\[
\boxed{\inf_{g\ge1,\sigma>0}v_{g,\sigma}=U_{\rm deg}(K).}
\tag{R18}
\]
这是针对完整可降级扩展族的切平面SDP表示，不是已知有效收敛层级：锚与g的遍历没有已证收敛模数，也未证明Udeg−c归一化趋零。每个有限可行值可认证，但“可认证的上界族”不同于“已经证明趋紧”。

## R7. 与共同价格的精确联系

对R15可行Lambda，取对应的群平均可降级扩展M_sym，其U= S(R|G)_tau。对任意明确输入omega，仍有第33轮的h+t恒等式。于是
\[
v_{\rm primal}-I_c(K,\omega)
=h_{\rm sym}(\omega)+\mathfrak t_{\rm sym}(\omega)
+\underbrace{D(\tau\Vert\sigma)-D(\tau_G\Vert\sigma_G)}_{\text{锚支付}\ge0}.
\tag{R19}
\]
所以本轮将扩展认证和共同价格放在同一个可执行接口中，代价只有一项明确DPI余项。R16可将该锚余项压到任意指定值；但原两项h+t是否次线性仍未证明。

接继承融合与长度转换，任何明确omega_n和原始可行证书v_n给
\[
\boxed{R-\frac{a_{kn}}{kn}\le
\frac{v_n-I_c(K_n,\omega_n)}n+E_F(n)+\frac{15}{\sqrt k}+\frac1{kn}.}
\tag{R20}
\]
使用D路近似反降级可行性时还须增加其明确continuity修正，不把近似Theta当成精确ΛE反降级。

## R8. 为什么这个家族没有自动落入上轮Q₂障碍

一般反降级压缩Lambda E条件只保证U上界原单向/无辅助Q及private capacity，不保证覆盖Q₂。反降级K的交换对称扩展可使R6为0，即便K有正双向容量。因此本家族确实保留单向区别。

若加强为先测量E得到classicalG，则目标变成max可访问参考相关，回到canonical EOF松弛；若采用固定half-erasureLambda，则I_RG=(1/2)I_RE，U=(logd+IcKpi)/2，回到半entanglement-assisted上界。这些特殊可行构造不证明一般可行家族趋紧。

新文献2609.32515的Gaussian单滤波保留某些degradable-code输出的交换对称并控制条件smooth entropy，但其Lemma5.1明确不保证成功概率，归一化可以改变参考R，恢复还允许接收方量子旁信息。不能直接将该滤波当R10里的CPTP环境压缩，或作为R18的普适辅助维数截断。这里没有使用该新定理闭合维数问题。

## R9. 来源及准确范围

- Paddock–Chen,1712.03399,https://arxiv.org/pdf/1712.03399：核查Choi对称可扩展与反降级字典；R3给全维自证，不调用其qubit谱判据处理高维Kn。
- Smith–Smolin,0712.2471,https://arxiv.org/pdf/0712.2471：输出可降级扩展与private容量覆盖，及反降级交换扩展。R2为本项目已自证的不可约群平均强化。
- Zhu–Zhu–Wang,2303.07228v4,https://arxiv.org/html/2303.07228v4：阅读§III–IV的反降级/二可扩展one-way上界与剥离框架，作为保留单向性的文献背景；不将其松弛与本R14证明等同。
- Wilde,2609.32515v1,https://arxiv.org/html/2609.32515v1：读取§5.2、§6.3及滤波说明；只用于辨明维数工具的适用条件，不借此宣称本优化已压缩。

R6、R10–R19已由E独立逐式核查，尚无外部同行评审/形式化验证。主tight问题仍开放；本轮无原操作率的新认证数值。
