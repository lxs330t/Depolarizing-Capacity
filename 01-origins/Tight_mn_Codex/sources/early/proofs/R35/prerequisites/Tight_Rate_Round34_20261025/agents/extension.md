# A：实际浴扩展的可行构造、受控 Pauli 解码与无损自旋正规形

日期：2026-10-25。固定任意0<p<1/4、偶数n，完整singlet输入。所有熵/散度log₂。没有数值优化扫描，没有证明最终共同价格o(n)；以下给出全块长解析构造、准确的结构性限制，以及适用于主控一般浴后处理SDP的无损降维。文献已有的量子旗标充分条件明确归属，不声称优先权。

## A1. 模型与实际误差矩

令
\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\mathrm{Ad}_{\sigma_a},\quad
\lambda=1-4p/3,\quad A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),
\]
\[
d_n=\frac1{n/2+1}\binom n{n/2},\quad K_n=\mathcal N_p^{\otimes n}\mathrm{Ad}_{V_n},\quad E_n=K_n^c.
\tag{A1}
\]
V_n包含完整重数。取无相位Hermitian物理Pauli串集合P_n={I,X,Y,Z}^n、r=4^n，
\[
A_P=\sqrt{w_P}PV_n,\quad
w_P=(1-p)^{n-|P|}(p/3)^{|P|}>0,
\quad E_n(\rho)_{PQ}=\sqrt{w_Pw_Q}\operatorname{Tr}(PV_n\rho V_n^\dagger Q).
\tag{A2}
\]
所有参考使用完整纯化。定义压缩误差矩
\[
M_{QP}=V_n^\dagger QP V_n,
\quad\chi(P,Q)\in\{\pm1\},\quad PQ=\chi(P,Q)QP.
\tag{A3}
\]
M为算子而非迹。Tr M=0并不意味着M=0；例如允许的三自旋chirality可在完整重数空间非零。

## A2. 文献的扭曲交换充分条件：一个明确有限的集体家族

先取r×r复矩阵C，条件为
\[
\sum_Q|C_{QP}|^2=w_P,\qquad
C_{QP}=\chi(P,Q)C_{PQ}\quad\forall P,Q.
\tag{A4}
\]
定义归一化量子旗标
\[
|\phi_P\rangle_F=w_P^{-1/2}\sum_Q C_{QP}|Q\rangle_F,
\quad J|P\rangle_E=|\phi_P\rangle_F|P\rangle_G.
\tag{A5}
\]
G的正交标签使J为等距；实际扩展为
\[
\widetilde K_C(\rho)=\sum_Pw_PPV_n\rho V_n^\dagger P\otimes\phi_P,
\quad \operatorname{Tr}_F\widetilde K_C=K_n.
\tag{A6}
\]
其中phi_P同时表示对应纯态密度矩阵。

**显式降级器。** 在Bob物理输出B和F上做controlled Pauli：
\[
T(|\psi\rangle_B|Q\rangle_F)=Q|\psi\rangle_B|Q\rangle_H,
\quad\mathcal D=\operatorname{Tr}_B\mathrm{Ad}_T.
\tag{A7}
\]
原扩展Stinespring再接T后，在BHG上的向量为
\[
\sum_{P,Q} C_{QP}\,QP V_n|\psi\rangle\,|Q\rangle_H|P\rangle_G.
\tag{A8}
\]
交换H、G后，P,Q重命名并用QP=chi(P,Q)PQ及A4，向量不变。故H、G边缘相同，对全部输入及全部参考成立，D Ktilde_C=Ktilde_C^c。

A4是Kianvash–Fanizza–Giovannetti2008.02461 Proposition3.1/5.1的实际Pauli特例；这里完整重构降级器，未把它当新颖结论。C可以是任意集体矩阵，不要求张量积。它给一个可证伪的解析家族，并未证明其最优性。

如果仅把A4改成(C_QP−chi C_PQ)QP V_n=0，仍无额外singlet自由度，因为QP V_n是非零等距。这种逐对向量交换条件本身不能利用完整singlet压缩。下一节只要求所需边缘相等，条件更宽。

## A3. 一个利用实际压缩误差矩的结构化PSD可行家族

令Gamma为以(Q,P)为基标的r²×r²正半定矩阵。定义
\[
T_{PP'}=\sum_Q\Gamma_{QP,QP'},\quad T_{PP}=w_P,
\]
\[
S_{QQ'}=\sum_P\chi(P,Q)\chi(P,Q')\Gamma_{QP,Q'P}.
\tag{A9}
\]
要求
\[
\boxed{\Gamma\succeq0,\quad \operatorname{diag}T=w,\quad
(S_{QQ'}-T_{QQ'})M_{Q'Q}=0\ \forall Q,Q'.}
\tag{A10}
\]
这是有限PSD与线性约束；对固定实际Kn的每个非零矩M，相应标量系数必须为0；M=0的对不加约束。所有对角M=I，因而也强迫sum_P Gamma_QP,QP=w_Q。

**定理A1。** 每个A10的可行Gamma给原实际Kn的一个有限维精确可降级扩展。其剩余环境信道只由T决定：
\[
\mathcal L_T(\rho)_{PP'}
=T_{PP'}\operatorname{Tr}(PV_n\rho V_n^\dagger P')
=H_{PP'}E_n(\rho)_{PP'},\quad
H_{PP'}=T_{PP'}/\sqrt{w_Pw_{P'}}.
\tag{A11}
\]

**证明。** 分解
\[
\Gamma_{QP,Q'P'}=\sum_k C_{Qk,P}\overline{C_{Q'k,P'}}.
\tag{A12}
\]
最多r²项即可。取F基|Q,k>，phiP=wP^(-1/2)sum_Qk C_Qk,P|Q,k>，J|P>=phiP⊗|P>G。A9的T对角条件保证每个phiP归一化，故J等距、原边缘精确。Tr_BF后得到A11。T为partialtrace Gamma，故T≥0；H为对角合同后的正相关矩阵、diag H=1，所以L_T也确是浴的Schur CPTP后处理。

降级器先controlledQ作用B，再丢弃B和k，保留Q作为G输出。其(Q,Q')元为
\[
\begin{aligned}
[\mathcal D\widetilde K(\rho)]_{QQ'}
&=\sum_{P,k}C_{Qk,P}\overline{C_{Q'k,P}}
\operatorname{Tr}(QP V_n\rho V_n^\dagger P Q')\\
&=S_{QQ'}\operatorname{Tr}(QV_n\rho V_n^\dagger Q').
\end{aligned}
\tag{A13}
\]
第二式使用P Q'Q P=chi(P,Q)chi(P,Q')Q'Q。目标L_T对应同一函数乘以T_QQ'。A10正好保证二者对所有rho相等。Choi线性延伸保留任意参考，故精确降级。证毕。

纯Gamma=|vec C><vec C|且C满足A4时自动可行，故本家族包含A2。Gamma=diag(w⊗w)总可行，给T=diag w与可逆完整旗标扩展，确认可行集非空。它不是所需小价格的构造。

**实际压缩的作用与边界。** 物理全输入Pauli通道对应M_Q'Q非零对所有Q,Q'，故要求S=T；singlet可删除真正M=0的条件，例如V†sigma_i^a V=0。不能仅按weight奇偶删除：三点chirality是允许的SU2标量。也不能据此断言可见T可行域必严格扩大；部分自由度可能只改变不可见矩阵元，必须在最终通道或目标值中检验。

## A4. 结构化家族的容量目标与物理乘积障碍

给任意可行Gamma，由A11与其Choi态
\[
\tau^T_{RG}=(\mathrm{id}_R\otimes\mathcal L_T)(\Phi_{d_n}),
\quad\tau^T_R=\pi_n
\tag{A14}
\]
计算扩展在pi的Ic：S(RG)_tau−S(G)_tau=S(R|G)_tau。即使原Gamma不Sn不变，按Round33的复制群旗标对扩展对称化，仍得到完整容量上证书
\[
\boxed{U_\Gamma=S(R|G)_{\tau^T}\ge Q(K_n).}
\tag{A15}
\]
这是对称化后的扩展容量，不应把未经对称化原扩展的pi值直接称容量。

固定G时，A10可行域凸，tau关于T线性，但S(R|G)为凹函数，最小化仍非凸；不存在由PSD可行性自动得到全局最优的结论。主控的固定参考条件cross-entropy上切面可为每个可行点提供线性可认证上证书，这里不重复其证明。

若使用物理全输入条件S=T，则完整物理扩展M_Gamma在全部Pauli输入群下协变（旗标不动），输入群不可约。可降级使pi_phys优化，且
\[
M_\Gamma(\pi_{\rm phys})=\pi_{\rm phys}\otimes\sum_Pw_P\phi_P,
\quad \mathcal L_T(\pi_{\rm phys})=\operatorname{diag}w.
\]
phiP Gram谱与T相同，所以
\[
Q(M_\Gamma)=n[1-h_4(p)]+S(T).
\tag{A16}
\]
对这种任意集体Gamma，singlet限制的容量U_singlet满足
\[
Q(M_\Gamma)-e_n\le U_{\rm singlet}\le Q(M_\Gamma),
\quad e_n=n-\log d_n=O(\log n).
\tag{A17}
\]
证明沿用物理Pauli不可约协变下的固定参考散度恒等式，两个输出相对熵各≤D(Vpi_nV†||pi_phys)=e_n。Gamma可随n变化且不必乘积，A17只比较同一个物理全输入扩展与其singlet限制，并不证明跨n松弛消失。

因此这种物理充分家族的真正未解优化，是在固定实际权重和扭曲边缘条件下，控制S(T)的全n规模。不能通过固定小块或固定单物理位点旗标重复后，期待自动改变首项。

## A5. 完整Kn的无损SU2自旋正规形

令物理Bob空间按Schur–Weyl分解
\[
B=\bigoplus_{j=0}^{n/2} V_j\otimes M_{n,j},\quad
\dim V_j=2j+1,\quad
\dim M_{n,j}=\frac{2j+1}{n/2+j+1}\binom n{n/2-j}.
\tag{A18}
\]
单qubit退极化的实际浴携带SU2表示0⊕1，Stinespring可取SU2协变；n次浴表示为其tensorpower。输入An为trivial SU2，因此Kn Stinespring的像完全在Inv(B⊗E)。分解实际浴
\[
E=\bigoplus_j V_j^*\otimes N_{n,j}\ \oplus E_{\rm unused},
\]
保留全部N重数；E_unused对所有合法输入恒为零。唯一的载体singlet给
\[
V=\bigoplus_j |s_j\rangle_{V_jV_j^*}\otimes W_j,
\quad W_j:A_n\to M_{n,j}\otimes N_{n,j}.
\tag{A19}
\]
这里W_j暂不归一化，sum_jW_j†W_j=I。

**定理A2。** 存在输入无关的q_j>0，sum_jq_j=1，使W_j†W_j=q_jI。令V_j^mult=W_j/sqrt(q_j)，并定义其互补信道K_j,E_j，则对所有输入及完整参考，
\[
\boxed{
K_n(\rho)=\bigoplus_jq_j\,\pi_{V_j}\otimes K_j(\rho),\qquad
E_n(\rho)=\bigoplus_jq_j\,\pi_{V_j^*}\otimes E_j(\rho).
}
\tag{A20}
\]

**证明。** W_j†W_j=K_n†(Pi_j^B)。Pi_j与所有物理置换对易，Kn的Sn协变性使该输入算子与An上的Sn表示对易。An对应Specht(n/2,n/2)，不可约，故Schur引理使其等于标量q_j I。p>0时K_n(rho)>0、Pi_j非零，故q_j>0。归一化W_j因此为等距。A19中不同j载体彼此正交，分别迹掉B或E抹去跨j项，singlet载体的边缘为pi，得到A20。把输入rho换为任意带参考算子逐项线性延伸即可，未测量或丢弃逻辑参考。证毕。

q_j可明确计算为
\[
q_j=\frac1{d_n}\operatorname{Tr}[\Pi_j\mathcal N_p^{\otimes n}(\Pi_0)]
=\frac1{d_n}\sum_Pw_P\operatorname{Tr}(\Pi_jP\Pi_0P).
\tag{A21}
\]
这给有限全权重表达，不要求数值扫描。

由A20，两侧的H(q)与sum q log(2j+1)精确相消：
\[
\boxed{I_c(K_n,\rho)=\sum_jq_jI_c(K_j,\rho).}
\tag{A22}
\]
对任意m次使用及纠缠输入，jpattern的测量effect为tensor_j(q_jI)，所以实际pattern概率精确为乘积且与整个输入/参考独立。各pattern条件信道则是对应K_j的tensorproduct，不得分别重新选择输入。

这不是把完整Kn限制到某个低j子空间；完整输入An及全部multiplicity仍在，输出的spin carrier仅为固定、无输入信息的局部状态。

## A6. 零参考信息价格的载体转移，与一般浴后处理的无损分块

记E的基为|j,m,alpha>，m为载体、alpha为浴重数。等距
\[
J_0|j,m,\alpha\rangle_E
=|j,m\rangle_F|j,\alpha\rangle_G
\tag{A23}
\]
把载体给Bob、复制已有j标签。A19成为按j的固定载体singlet与多重数通道的乘积。条件于Bob已有j，F与Bcarrier组成固定纯态并与R及multiplicity独立。因此
\[
\boxed{I(R:F|B)=0\quad\text{对所有输入精确成立}.}
\tag{A24}
\]
这个零价格转移不使扩展可降级；否则会与实际Kn不可降级矛盾。它只实现无损载体正规形。

K_n与\widehat K_n=directsum_j q_jK_j互为Bob后处理：丢弃或制备pi载体；E_n与\widehat E_n=directsum_jq_jE_j同样如此。因此本研究可无损使用这些multiplicity信道，保持完整输入。

**定理A3（一般浴映射的准确参数化）。** 对任何有限输出G，所有Lambda:E_n→G在实际输入像上的作用，恰为
\[
\boxed{L(\rho)=\Lambda E_n(\rho)
=\sum_jq_j\Lambda_j E_j(\rho),\qquad
\Lambda_j:N_{n,j}\to G\ \text{CPTP},}
\tag{A25}
\]
其中所有Lambda_j使用同一个输出空间G。

证明一向定义Lambda_j(X)=Lambda(在j块嵌入pi_Vj⊗X)，这是CPTP；反向先读出浴已正交的j块、迹掉carrier，再施加Lambda_j，构成整体CPTP。E_unused任意补成TP。带参考等式由A20保证。

这把主控的anti后处理SDP无损写成多个sector通道Choi，但仅要求混合
\[
\tau_{RG}=\sum_jq_j(\mathrm{id}_R\otimes\Lambda_j)(\Omega^{E_j}_{R E_j})
\tag{A26}
\]
有一个全局对称extensionTheta_RGG'。**不能要求每个Lambda_j E_j分别anti，也不能强制G保存j标签。**这些额外限制会抹掉跨sector的补偿。

## A7. 受控尾部：安全的结论与不能免费的步骤

Bob Casimir为
\[
J_B^2=\frac{3n}{4}I+\frac12\sum_{i<k}\boldsymbol\sigma_i\cdot\boldsymbol\sigma_k.
\]
局部退极化令两点项乘lambda²，因此
\[
\mathcal N_p^{\otimes n\dagger}(J_B^2)
=\lambda^2J_B^2+(1-\lambda^2)\frac{3n}{4}I.
\]
输入总spin0，故
\[
\boxed{\sum_jq_jj(j+1)=\nu_n:=\frac{3n}{4}(1-\lambda^2),\qquad
q(j>J)\le\frac{\nu_n}{(J+1)(J+2)}\quad(J\ge0\text{整数}).}
\tag{A27}
\]
较松nu/[J(J+1)]对J>0也成立。

### A7a. 分sector可降级构造的条件性充分定理

若每个sector选定精确可降级扩展M_j，均可按同一输入Sn群对称化，使pi_n优化Ic，记U_j=Q(M_j)。构造整体扩展读取Bob原有j、使用sector扩展并保留原载体。其降级器读取j，处理multiplicity后制备环境载体pi。因此整个扩展精确可降级，
\[
U=\sum_jq_jU_j,\quad
h(\omega)=\sum_jq_jh_j(\omega),\quad
\mathfrak t(\omega)=\sum_jq_j\mathfrak t_j(\omega).
\tag{A28}
\]
每式使用同一个omega；没有sum_j q_j min_omega换成min_omega sum_j。

对于j>J的尾部，给Bob整个sector环境使扩展可逆、U_j=log d_n。任意omega的Ic(K_j,omega)≥−S(omega)≥−logd_n，所以尾部共同价格≤2logd_n qtail。故
\[
\boxed{h(\omega)+\mathfrak t(\omega)
\le\sum_{j\le J}q_j[h_j(\omega)+\mathfrak t_j(\omega)]
+\frac{2\nu_n\log_2d_n}{(J+1)(J+2)}.}
\tag{A29}
\]
例如J=ceil n^(3/4)时，最后项≤(3/2)(1−lambda²)sqrt n，因为logd_n≤n。此sqrt尾成本来自真实Casimir，不是猜测原G尾的幂次。若J>n/2，实际尾为0。

**局限。** A28–29仅为这个额外限制家族的充分构造，未证明它可渐近最优；下一节给出其有限块边界障碍。

### A7b. 对一般Lambda的近似头部约化

使用A25，在j>J处把Lambda_j换成同一个固定replacer_gamma，记所得L'。完整参考下每个sector是TP，故
\[
\boxed{\|L-L'\|_\diamond\le2q(j>J).}
\tag{A30}
\]
这是输入/辅助维数无关的全信道界，来自已知物理classical尾权重。

但是L anti不意味着L'仍anti，因为替换发生在进入Lambda前的不可见sector，而非L输出上的统一后处理。因此不能直接把一般可行Lambda尾部删除并声称精确可降级。

可安全采用D路的近似对称extension鲁棒证书：保留原全局Theta作为L'的近似anti证据，并显式支付其连续性与完整容量修正。若D路证书误差只依赖logd_n而非G维数，A30与A27给有效次线性头部约化。这一组合需要以D路的完整定理为条件，不在本文件免费宣称精确共同价格界。

## A8. 分sector降级不是无损要求：精确边界检验

在p*=1/4，原K4反降级，整个一般可降级扩展族存在Udeg(K4)=0的交换对称证书。另一方面，Bob总spin0 sector的概率和逻辑Bell fidelity为Round33已证
\[
q_0=233/648>1/3,\qquad F_0=841/932,\qquad e_0=1-F_0<1/10.
\tag{A31}
\]
该sector的归一化Choi是两个逻辑qubit的态；对它作bilateral twirl不增加coherent information（其在固定R边缘下对RB态凸，轨道Bob熵与RB熵不变，故原Ic≥twirled Ic），得到Bell概率(F0,e0/3,e0/3,e0/3)。因此
\[
I_c(K_{4,0},\pi_4)\ge1-h_2(e_0)-e_0\log_23>17/50.
\tag{A32}
\]
也可直接用参考边缘I2/2、Bob边缘I2/2及fidelity最大熵界得到此下界。任意分sector可降级证书U_j≥c(K_j)≥0，于是
\[
\boxed{\sum_jq_jU_j>17/150,
\qquad U_{\rm deg}(K_4)=0\quad(p=1/4).}
\tag{A33}
\]
这说明原信道的cross-sector补偿可以是实质的。A33本身只是边界有限块例，不足以排除该家族在每个固定内部p的大n归一化趋紧；它严格阻止把分sector精确降级当成不失一般性的归约。

E路将此检验推进到内部区间。写lambda=1−4p/3，q0=s(lambda)=(1+2lambda²+5lambda⁴)/8递增，而
\[
F_0(\lambda)=\frac{1+10\lambda^2+8\lambda^3+13\lambda^4}{4+8\lambda^2+20\lambda^4},
\]
\[
F_0'(\lambda)=\frac{32\lambda(1-\lambda)(5\lambda^4+11\lambda^3+9\lambda^2+5\lambda+2)}{(4+8\lambda^2+20\lambda^4)^2}\ge0
\quad(0\le\lambda\le1).
\tag{A34}
\]
因此p≤1/4时A32的同一正下界成立，分sector证书始终>17/150。另一方面，反降级/identity混合给原K4的一般可降级扩展Udeg(K4)≤4(1−4p)。故p>583/2400时，分sector精确降级族在实际内部模型已具有严格有限块间隙。这里仍不把单个K4间隙外推为所有n的广延间隙。

## A9. 另一条停止支线的筛选：classical commuting-error分组

一种看似可集体压缩的构造，是将物理Pauli错误概率拆成带classical标签C的分支，每个分支（去掉一个共同unitary后）的错误集合两两对易。每支是多qubit generalized dephasing，完整物理pi输入的Choi可通过Clifford变换成maximally-correlated态，其双向蒸馏率及相对熵上界均为n−H(P|C=c)。标记分支的平均证书为n−H(P|C)=n−H(P)+I(P:C)；只有C由P确定的确定性分组才进一步等于n−H(P)+H(C)。

若用这种分支证书的已知双向上界性质覆盖原K_n，它仍属于Round33排除的Q2-valid类，不能在高p区作为单向tight主族。故本轮没有继续进行weighted coloring、低维commuting partition或其数值优化。一般非正交且保留相干的Gamma/一般Lambda未被这个筛选排除。

## A10. 读取文献与精确范围

- Kianvash–Fanizza–Giovannetti,*Bounding the quantum capacity with flagged extensions*,https://arxiv.org/pdf/2008.02461 ，读取§3 Proposition3.1与证明、§4.1、§5 Proposition5.1及Pauli充分条件。A4–8是其结构重构；本文A10–13是按实际压缩边缘条件写出的显式可行家族，不声称文献优先权。
- Ouyang,*Channel covariance, twirling, contraction, and some upper bounds on the quantum capacity*,https://arxiv.org/pdf/1106.2337 ，读取群twirl/contracted输入结构及相关定义；未用其可计算特例外推本模型容量。
- Zhu–Mao–Fang–Wang,*Geometric optimization for quantum communication*,https://arxiv.org/html/2509.15106v2 ，读取扩展的浴等距参数化与§3.3容量上界；不采用数值流形搜索或其unstabilized amortization替代全参考证书。
- Smith–Smolin,*Additive extensions of a quantum channel*,https://arxiv.org/pdf/0712.2471 ，反降级交换扩展机制沿用Round33完整重构，不重新宣称新结果。
- Bennett等quant-ph/9604024的Bell hashing与maximally-correlated/dephasing性质沿用Round33已核查标准结论。A31–33的概率/fidelity与entropy有理界全为此前自证的解析节点。

## A11. 当前交付与仍缺什么

本路给出一个真实有限可降级三元组生成器Gamma→(J,D)，以及利用全Kn特殊结构的无损multiplicity浴正规形。最重要的是，实际sector标签可在后处理前读出，但剩余G应允许忘记标签并跨sector混合；不能把每sector分别anti/deg作为无损约束。

共同小价格尚未证明。Gamma可行性本身、无损spin分解本身、以及Casimir尾本身都不控制典型multiplicity部分的净价格。下一条需要新增的比较，必须在一个明确可行候选与同一输入omega上控制整个典型头部，或者在一般Lambda的全局对称extension中利用cross-sector补偿。没有新的原单向操作率认证数值，没有猜测原G幂律。

## A12. 一般上证书的典型头部约化：保留全局补偿并支付鲁棒误差

本节把A25/A30与D路已证明的完整容量鲁棒定理组合。它不是分sector降级假设，而是在一个全局对称extension比较态中保留全部cross-sector支付。

记b=2^n，w_cont(epsilon)=(1+epsilon)h2(epsilon/(1+epsilon))，
\[
\beta_b(\gamma)=\gamma\log_2b+w_{\rm cont}(\gamma/2),\qquad0\le\gamma\le2.
\tag{A35}
\]
D路定理为：任意实际可达tau=(id_R⊗Lambda)Omega_RE，以及任意对称Theta_RGG'（Theta_R=pi）之边缘tau'，若||tau−tau'||1≤delta，则
\[
Q(K_n)\le S(R|G)_{\tau'}
+2\beta_b(\min\{2,2\sqrt\delta\}).
\tag{A36}
\]
这个完整容量结果对原Lambda无协变假设；其证明先对候选作复制群标签轨道对称化，使用输入不可约性令Choi迹距等于diamond，再用KSW与仅依赖最终Bob维数b的容量连续性。没有dimG或输入维数乘法代价。详证agents/certification.md D34.11–18。

**定理A4。** 给任意精确可行反降级浴压缩L=Lambda E_n及其全局对称Choi extensionTheta。通过只修改j>J的浴处理器为共同replacer_gamma，得到实际可达L_J，使
\[
\|L_J-L\|_\diamond\le2r_{n,J},\quad
r_{n,J}:=\sum_{j>J}q_j\le\nu_n/[(J+1)(J+2)].
\tag{A37}
\]
保留原来的Theta作比较，便得到合法上证书
\[
\boxed{Q(K_n)\le S(R|G)_{\tau_L}
+2\beta_{2^n}(\min\{2,2\sqrt{2r_{n,J}}\}).}
\tag{A38}
\]
新压缩映射在所有高j仅输出gamma，不再需要追踪这些sector内部的输入统计；但比较Theta仍为一个共同全局态，不分别约束各j的反降级性。

**证明。** A25使L_J是合法CPTP浴后处理。每个被替换分支仍TP；任意参考输入中，分支发生概率精确q_j。差通道diamond≤sum_jbad q_j·2=2r。故其normalizedChoi距离也≤2r。原L反降级的对称Theta仍归一化且Theta_R=pi；代入A36得到A38。证毕。

更准确地，定义U_(n,J)^rob为所有仅在j≤J作一般浴处理、高j为共同replacer、并允许A36比较态的上证书下确界，得
\[
\boxed{Q(K_n)\le U_{n,J}^{\rm rob}
\le U_{\rm deg}(K_n)
+2\beta_{2^n}(\min\{2,2\sqrt{2r_{n,J}}\}).}
\tag{A39}
\]
右侧用任意epsilon近优的原可行Lambda，再epsilon→0。左侧是每个鲁棒候选均上界Q。不能加强成Udeg≤Urob：鲁棒比较态不必精确可达，故Urob不必属于原精确可降级扩展族。

取J_n=ceil n^(3/4)，A27给r≤(3/4)(1−lambda²)n^(-1/2)，因此归一化新增成本满足
\[
\boxed{\frac{2\beta_{2^n}(\gamma_n)}n
\le4\sqrt{\tfrac32(1-\lambda^2)}\,n^{-1/4}
+\frac{2w_{\rm cont}(\gamma_n/2)}n,\quad
\gamma_n=\min\{2,2\sqrt{2r_{n,J_n}}\}.}
\tag{A40}
\]
若J_n≥n/2，实际r=0。该n^(-1/4)是可证明的“证书搜索头部约化”误差，来自实际Casimir尾加KSW平方根，不是原Gamma/G的尾或共同价格的消失定理。

A39–40的意义是：若某个精确可降级扩展族本来可能趋紧，允许鲁棒认证后，只保留典型自旋头部的非平凡浴处理不会丢失这一可能性。它没有证明典型头部存在小价格，也没有给剩余multiplicity或G维数的效率界。实际共同价格仍是核心未解项。

## A13. 精确压缩零掩码与Gamma家族的物理延拓筛选

下面的零掩码证明由主控提出并独立复核。它把A10看似利用完整singlet的新自由度精确定位为不可见的跨syndrome项，避免继续对该松弛作数值搜索。

定义Pauli串P的二比特syndrome s(P)，记录P与X^{\otimes n}及Z^{\otimes n}的对易/反对易关系。

**定理A5。** 对全部偶数n与完整singlet等距V_n，
\[
\boxed{V_n^\dagger P V_n\ne0
\quad\Longleftrightarrow\quad
s(P)=0.}
\tag{A41}
\]

**证明。** 在singlet上，X^{\otimes n}和Z^{\otimes n}均作用为标量(-1)^{n/2}。若P反对易其中之一，压缩算子等于其负值，因而为零。反之，若P均对易，两条parity方程使X、Y、Z标签数的奇偶相同；n偶数进一步使I标签数有相同奇偶。

如果四种标签数均偶数，将相同标签的物理位置两两配对并取各对singlet，其Pauli期望为若干个±1的乘积，故压缩非零。如果四种标签数均奇数，抽取一个I、X、Y、Z位置。四位singlet基取
\[
|0_L\rangle=|s_{12}\rangle|s_{34}\rangle,\qquad
|1_L\rangle=\frac{|0011\rangle+|1100\rangle
-\tfrac12(|0101\rangle+|0110\rangle+|1001\rangle+|1010\rangle)}{\sqrt3}.
\]
直接作用给
\[
\langle1_L|I_1X_2Y_3Z_4|0_L\rangle=-i/\sqrt3\ne0.
\]
其余相同标签数均偶数，仍两两放置singlet。这个完整n位singlet子空间中的非零矩阵元证明结论。Q'Q可能带整体相位，不影响压缩是否为零。证毕。

因此M_{Q'Q}非零准确等价于s(Q)=s(Q')。现在对任意A10可行Gamma分别pinch其行Pauli和列Pauli的syndrome：
\[
\Gamma'_{QP,Q'P'}=
\mathbf1_{s(Q)=s(Q')}\mathbf1_{s(P)=s(P')}
\Gamma_{QP,Q'P'}.
\tag{A42}
\]
这是正交投影pinching，故Gamma'仍PSD且列权重w不变。其A9边缘为
\[
T'_{PP'}=\mathbf1_{s(P)=s(P')}T_{PP'},\qquad
S'_{QQ'}=\mathbf1_{s(Q)=s(Q')}S_{QQ'}.
\tag{A43}
\]
同syndrome内，A10/A41已强迫S=T；不同syndrome内，S'=T'=0。因此Gamma'满足物理全输入的S'=T'条件。与此同时，实际E_n在不同syndrome间的矩阵元恒为零，故
\[
\boxed{\mathcal L_{T'}|_{A_n}=\mathcal L_T|_{A_n}.}
\tag{A44}
\]
这不只保留Choi迹或特定输入，而是完整输入信道及任意参考的相等。

**推论A6。** A10的每个实际剩余环境信道都可由一个全物理输入可降级Pauli旗标扩展实现。该具体结构化家族没有利用超出两个全局parity稳定子的可见singlet压缩优势。

精确容量比较不需要假定Gamma有Sn对称性。设Gamma'的全物理扩展为M_phys。它在Pauli输入群下协变，因可降级而由pi_phys优化，记U_phys=Q(M_phys)。singlet限制M_code的互补信道与原Gamma实际扩展相同，故这两种实际扩展在输出等距意义下等价、原始容量相同。固定参考pi_phys的散度恒等式和数据处理给
\[
U_{\rm phys}-(n-\log_2d_n)
\le I_c(M_{\rm code},\pi_n)
\le Q(M_{\rm code})\le U_{\rm phys}.
\tag{A45}
\]
若进一步按Sn复制群标签对实际扩展作对称化，其上证书恰为Ic(M_code,pi_n)，仍落在同一个O(log n)夹层。

A44–45是家族筛选而非其无效性的最终证明：集体物理Gamma本身仍可能带来容量上界改进；本轮没有证明它的熵率最优值，也没有证明此族一定与c_n有线性间隙。它严格说明，不能把删除压缩零矩阵的条件本身视为逼近共同小价格的新机制。

## A14. 真实自旋分布的精确生成函数与更强典型头部约化

A27的Casimir界足以给次线性误差，但实际q_j还有直接可计算的完整渐进结构。这里不增加任何关于原G_n的假设：我们只利用已经证明的q_j输入无关性，选择一个便于计算的合法输入来精确求相同的q_j。

取n/2对singlet的张量积。每对经过实际噪声后为
\[
\sigma_{\lambda^2}
=\lambda^2|s\rangle\langle s|+(1-\lambda^2)I_4/4.
\tag{A46}
\]
各对相互独立。其两位总J_z是随机变量X，取值±1的概率均为(1−lambda²)/4，取值0的概率为(1+lambda²)/2。因此令M=sum_{k=1}^{n/2}X_k，r_m=Pr(M=m)，得到精确Laurent生成多项式
\[
\boxed{\sum_mr_mz^m=
\left[\frac{1+\lambda^2}{2}
+\frac{1-\lambda^2}{4}(z+z^{-1})\right]^{n/2}.}
\tag{A47}
\]
乘积输出仍SU2不变，固定spin j内的m分布均匀，所以
\[
r_m=\sum_{j\ge |m|}\frac{q_j}{2j+1},\qquad
\boxed{q_j=(2j+1)(r_j-r_{j+1}).}
\tag{A48}
\]
这里r_{n/2+1}=0。A47–48给全n、全p的精确有限系数公式，不需要优化任意输入，也不需要低阶数值包络。先前若已有同样的表示理论系数公式，应视为对其物理生成函数的重构及在本轮一般浴证书中的应用，不主张文献优先权。

由A48望远镜求和，对于整数0≤J<n/2，
\[
\begin{aligned}
r_{n,J}:=\Pr(j>J)
&=(2J+3)r_{J+1}+2\sum_{m\ge J+2}r_m\\
&\le(2J+3)\Pr(M\ge J+1).
\end{aligned}
\tag{A49}
\]
精确moment-generating function为
\[
\mathbb Ee^{tM}
=\left[1+\frac{1-\lambda^2}{2}(\cosh t-1)\right]^{n/2}.
\tag{A50}
\]
于是任意t≥0给出全p的显式Chernoff界
\[
r_{n,J}\le(2J+3)e^{-t(J+1)}
\left[1+\frac{1-\lambda^2}{2}(\cosh t-1)\right]^{n/2}.
\tag{A51}
\]
为了给不涉及额外优化的简单包络，使用1+(1−lambda²)(cosh t−1)/2≤cosh t≤e^{t²/2}。最后一步由对数导数tanh t≤t积分得到。取t=2(J+1)/n可得
\[
\boxed{r_{n,J}\le(2J+3)\exp[-(J+1)^2/n].}
\tag{A52}
\]
若J=n/2，真实尾权重精确为0。

选取
\[
J_n=\min\{n/2,\lceil\sqrt{3n\ln n}\rceil\}.
\tag{A53}
\]
若截断未覆盖全部sector，A52给
\[
r_{n,J_n}\le(n+3)n^{-3}\le2/n^2\quad(n\ge4),
\tag{A54}
\]
否则尾为0，同一上界仍成立。将它代入A39，令gamma_n=min{2,2sqrt(2r)}≤4/n，得到
\[
\boxed{Q(K_n)\le U_{n,J_n}^{\rm rob}
\le U_{\rm deg}(K_n)
+2\beta_{2^n}(4/n),\quad n\ge4,}
\tag{A55}
\]
以及显式归一化差
\[
\boxed{\frac{2\beta_{2^n}(4/n)}n
=\frac8n+\frac{2w_{\rm cont}(2/n)}n.}
\tag{A56}
\]
A56把A40的粗n^{-1/4}代价改善为O(1/n)，同时仅需要j≤O(sqrt(n ln n))处的非平凡浴处理；实际遗漏部分由统一replacer处理。若使用A51的实际lambda可进一步优化常数，本轮不进行常数搜索。

这仍然是一条**真实自旋尾与证书搜索误差**定理，而不是原净联合收益G_n的有效尾界。辅助G维数、头部multiplicity映射和一个全局对称Theta仍必须由原问题决定；A55没有证明Udeg−c次线性，也没有证明该头部内可采用分sector独立反降级。关键的cross-sector补偿完整保留在同一个Theta中。
