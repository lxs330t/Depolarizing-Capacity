# B：完整容量证书、最优 canonical lift 与乘积扩展的渐近限制

日期：2026-10-25。所有熵和相对熵用 log₂。本文为第33轮 B 路解析报告，不含数值扫描，不声称文献首创性。主问题的有效容量尾尚未闭合。

## B1. 模型与证书族

固定任意 0<p<1/4、偶数 n。A_n 是完整 n-spin singlet 空间，d_n=dim A_n；V_n 为完整嵌入，K_n=N_p^⊗n Ad_Vn，E_n=K_n^c，c_n=max Ic(K_n,rho)，q_n=Q(K_n)。完整物理浴、全重数及纯化参考均保留。

先对一般有限维信道 K:M_d→M_b 工作。任意有限 Kraus family A={A_x} 满足 K(rho)=sum_x A_x rho A_x†。其 canonical orthogonal-flag lift 定义为

\[
\widetilde K_{\mathsf A}(\rho)=\sum_x A_x\rho A_x^\dagger\otimes|x\rangle\langle x|_F.
\tag{B1}
\]

它的实际边缘 Tr_F Ktilde=K。一个 Stinespring 为 W=sum_x A_x⊗|x>_F⊗|x>_G；故补信道为 classical state sum_x p_x|x><x|_G，p_x=Tr A_xrhoA_x†。测量输出 F 并把同一 classical label 制备到 G 即为降级器。因此 Ktilde 可降级，且由可降级信道容量定理

\[
Q(\widetilde K_{\mathsf A})
=\max_\rho f_{\mathsf A}(\rho),\qquad
f_{\mathsf A}(\rho)=\sum_x p_x S\!\left(\frac{A_x\rho A_x^\dagger}{p_x}\right).
\tag{B2}
\]

p_x=0 的项连续定义为0。Bob 侧的 H(p) 与补侧 H(p) 正好抵消。因为 Tr_F 后处理等于 K，Q(K)≤Q(Ktilde)。这是真正覆盖任意多次使用的证书，不是单次 coherent information 上界。

canonical lifting、可加性及其最优 Kraus minmax 是 Winter–Yang 1505.00907v5 §IV.B、Lemma16、Theorem17 的已有结构。以下对实际不可约协变 K_n 给出不依赖未经说明 minimax 的完整直接证明。

## B2. 凹性与 Choi ensemble 字典

记 eta_x(rho)=A_xrhoA_x†，p_x=Tr eta_x。对 rho=t rho_0+(1-t)rho_1，固定 x 有 eta_x=t eta_x0+(1-t)eta_x1。熵凹性给

\[
p_x S(\eta_x/p_x)
\ge t p_{x0}S(\eta_{x0}/p_{x0})
+(1-t)p_{x1}S(\eta_{x1}/p_{x1}).
\tag{B3}
\]

sum_x 后 f_A 为凹函数。这一凹性针对扩展，不是原非凹 Ic(K,rho)。

令 pi=I_d/d、|Phi_d>=d^(-1/2)sum_i|i,i>，归一化 Choi

\[
\Omega_K=(\mathrm{id}_R\otimes K)(\Phi_d).
\tag{B4}
\]

每个 Kraus family 给一个纯态 ensemble

\[
\Omega_K=\sum_x|v_x\rangle\langle v_x|,\qquad
|v_x\rangle=(I_R\otimes A_x)|\Phi_d\rangle,
\quad p_x=\langle v_x|v_x\rangle.
\tag{B5}
\]

反过来，任意有限纯 ensemble Ω=sum_x p_x|vhat_x><vhat_x|，经逆向量化定义 A_x，使 sqrt(p_x)|vhat_x>=(I⊗A_x)|Phi_d>。Tr_B Ω=pi 强迫 sum_x A_x†A_x=I，因此正好给 K 的 Kraus representation。由纯分支两边熵相等，

\[
f_{\mathsf A}(\pi)=\sum_xp_xS((\widehat v_x)_B),\qquad
\inf_{\mathsf A}f_{\mathsf A}(\pi)=E_F(\Omega_K).
\tag{B6}
\]

有限维 convex roof 的最小值可由有限 ensemble 达到：纯态空间紧、纯态 entanglement 连续，对 graph 的凸包应用 Carathéodory 即可；无须限定最小 Kraus rank 或正交 Choi 特征向量。

## B3. 不可约输入协变下，最优 canonical 证书精确等于 Choi E_F

设有限群 G 的输入表示 U_g 不可约，输出有 unitary representation W_g，满足 K Ad_Ug=Ad_Wg K。对任意 rho，Schur 引理给

\[
\frac1{|G|}\sum_gU_g^\dagger\rho U_g=\pi.
\tag{B7}
\]

对任意 Kraus family A 定义 symmetrized family

\[
B_{g,x}=|G|^{-1/2}W_gA_xU_g^\dagger.
\tag{B8}
\]

逐个 g 有 sum_x W_gA_xU_g† rho U_g A_x†W_g†=K(rho)，故 B 为同一 K 的 Kraus family。B2 的分支熵在 W_g 下不变，因此

\[
f_{\mathsf B}(\rho)
=\frac1{|G|}\sum_g f_{\mathsf A}(U_g^\dagger\rho U_g)
\le f_{\mathsf A}(\pi).
\tag{B9}
\]

最后一步是 B3/B7 的凹性。rho=pi 达到等号。取 B6 中最优 A 后，Q(Ktilde_B)=E_F(Ω_K)。反向对任意 A，max_rho f_A(rho)≥f_A(pi)≥E_F(Ω_K)。因此

\[
\boxed{
U_{\rm can}(K):=\inf_{\mathsf A}Q(\widetilde K_{\mathsf A})
=E_F(\Omega_K),\qquad Q(K)\le E_F(\Omega_K).
}
\tag{B10}
\]

这里的 inf 只遍历全部 canonical orthogonal Kraus lifts，不声称遍历全部可降级或量子旗标扩展。一般 K 的相关 minmax 已由1505.00907 Lemma16及1108.5357建立；B10的协变简化在此自证，不作新颖性宣称。

实际 A_n 作为 S_n 表示是 Specht M_(n/2,n/2)，不可约；物理置换在 Bob 上给 W_g，实际独立退极化满足协变。所以

\[
\boxed{U_{\rm can}(K_n)=E_F(\Omega_n),\qquad
\Omega_n=(\mathrm{id}_{A_n'}\otimes K_n)(\Phi_{d_n}).}
\tag{B11}
\]

这并未断言原 Ic 由 pi_n 优化。pi_n 优化的是经过 Kraus ensemble 优化再群平均后的特定可降级扩展。

对 K_n^⊗m 使用乘积群 S_n^m，其输入表示仍不可约（每个因子不可约的外张量积）。因此同一证明给

\[
\boxed{U_{\rm can}(K_n^{\otimes m})=E_F(\Omega_n^{\otimes m}),\qquad
q_n\le\frac1mE_F(\Omega_n^{\otimes m})\quad\forall m.}
\tag{B12}
\]

后式用 Q(K_n^m)=m q_n。inf_m E_F(Ω_n^m)/m=E_C(Ω_n)，故 q_n≤E_C(Ω_n)。它给另一合法但可能非有效可计算的证书族；没有证明 E_C−q 的归一化松弛消失。

## B4. 同输入额外参考信息与完整浴字典

对任意输入 rho，保持完整纯化 psi_RA。令 sigma_RBF=(id_R⊗Ktilde)(psi)，其 RB边缘为实际 K 输出。由 Ic=−S(R|output)，

\[
\boxed{I_c(\widetilde K,\rho)-I_c(K,\rho)=I(R:F|B)_\sigma.}
\tag{B13}
\]

对任意可降级扩展 Ktilde，令 U=max Ic(Ktilde)、c=max Ic(K)、kappa(rho)=c−Ic(K,rho)，于是

\[
\boxed{U-c=\max_\rho[I(R:F|B)-\kappa(\rho)].}
\tag{B14}
\]

canonical lift 选择的原信道 bath 可写为 E'=FG 的 span{|x,x>} 上的 coherent label state；它与原最小 bath 固定等距等价。G、F 单独是 classical记录，FG整体一般包含跨x相干。不能把这个整体当成两个独立 classical copies。

对B8的symmetrized family，群h作用为(g,x)→(hg,x)，F和G都有相应标签置换。因此B、BF、G、FG四个reduced channel均协变，且输入仍不可约。这一事实供C路推导同参考的相对熵价格；原环境E'=FG与physical E的固定等距字典也保持全部参考。

式B14是精确比较接口，尚不使右侧小。C路进一步通过HJW/Koashi–Winter将最优canonical lift的pi参考代价识别为实际bath的一侧discord，详见agents/prices.md。

## B5. 固定乘积协变扩展不会因singlet限制自动趋紧

下面排除一类容易误判的推进：固定一个已有的单物理位点上界，再增大n、只优化singlet输入，并不能自动消除该上界原有的每位点松弛。

设 Φ:C²→Btilde 是 N_p 的任意固定可降级扩展，满足Tr_F Φ=N_p，且Φ在输入一个不可约有限群（或紧群）下协变。用其一个完整补信道Φ^c。其单次Ic由pi_2优化，记

\[
u=Q(\Phi)=I_c(\Phi,\pi_2).
\tag{B15}
\]

证明pi优化：可降级使Ic凹；协变使群轨道Ic相同；不可约平均为pi。定义n物理位点扩展后限制到完整singlet

\[
\widetilde K_n=\Phi^{\otimes n}\operatorname{Ad}_{V_n},\qquad
U_n=Q(\widetilde K_n).
\tag{B16}
\]

限制输入保留降级器，所以Ktilde_n仍可降级。显然U_n≤Q(Φ^n)=nu。

令Π=I_(2^n)/2^n、hatrho=V_n pi_n V_n†、e_n=D(hatrho||Π)=n−log d_n。完整Φ^n在物理输入空间的不可约乘积群下协变。因此其输出参考β0=Φ^nΠ、η0=(Φ^c)^nΠ满足

\[
(\Phi^{\otimes n})^\dagger\log\beta_0=\alpha I,
\qquad ((\Phi^c)^{\otimes n})^\dagger\log\eta_0=\beta I
\tag{B17}
\]

在各固定输出支持上定义log；任意输出支持包含于参考支持。相对熵逐项展开给

\[
I_c(\Phi^{\otimes n},\widehat\rho)-nu
=D((\Phi^c)^{\otimes n}\widehat\rho\Vert\eta_0)
-D(\Phi^{\otimes n}\widehat\rho\Vert\beta_0).
\tag{B18}
\]

两个D均处于[0,e_n]（对输入参考Π用DPI）。于是用这个明确合法singlet输入即有

\[
\boxed{nu-e_n\le U_n\le nu,\qquad
e_n=n-\log_2d_n=\tfrac32\log_2n+O(1).}
\tag{B19}
\]

所以U_n/n→u，结合继承c_n/n→R，

\[
\boxed{\frac{U_n-c_n}{n}\longrightarrow u-R.}
\tag{B20}
\]

这没有证明任意固定Φ的u−R严格正；它证明singlet限制至多改变O(logn)，不能被当成消除固定每位点松弛的机制。允许Φ本身随n改变或使用非乘积的全块扩展，不在这个结论的排除范围内。

## B6. 文献核查与范围

1. Winter–Yang, *Potential capacities of quantum channels*, https://arxiv.org/pdf/1505.00907, v5 §IV.B Proposition14、Lemma16、Theorem17及canonical lifting公式。原文明确给optimal canonical lift=channel EF；本文重构不可约协变版本的完整直接证明，不将已有minmax作为新结果。
2. Kianvash–Fanizza–Giovannetti, *Bounding the quantum capacity with flagged extensions*, https://arxiv.org/pdf/2008.02461, §§3–5，尤其Proposition5.1。量子非正交flags的充分降级条件与Pauli权重约束确有可处理结构，但不是任意flags都可降级，也不保证随块长趋紧。
3. Zhu–Mao–Fang–Wang, *Geometric optimization for quantum communication*, https://arxiv.org/html/2509.15106v2, §3.1 Fact2、§3.3 Corollary8。全部channel extensions可通过原bath的isometry E→FG参数化；其数值流形优化和approx-degradable罚项并不提供本题所需的统一渐近误差定理。未采用其数值扫描。
4. Fanizza–Kianvash–Giovannetti, *Quantum flags, and new bounds on the quantum capacity of the depolarizing channel*, https://arxiv.org/abs/1911.01977。本路核查摘要和后续2008正文的对应构造，没有声称该篇逐页精读。
5. Smith–Smolin, *Additive extensions of a quantum channel*, https://arxiv.org/pdf/0712.2471, v1 §§II–III，Theorem3、Lemma4、no-cloning扩展、凸组合结构。其extension允许任意Bob后处理；B10节用后处理的Stinespring把它转为本题Tr_F形式。

## B7. 当前剩余桥梁

B11把整个canonical正交旗标族精确压缩成E_F(Ω_n)，B12覆盖其所有macroblock版本；但没有证明E_F(Ω_n)/n或E_C(Ω_n)/n趋近R。真实Choi是完整singlet压缩的多体态，不能从某个物理pair的纠缠或小概率投影成本推断其总体formation cost。

更一般的量子flags可低于canonical E_F上界；其降级性与参考信息价格必须联立证明。B19排除了仅靠singlet限制改善固定乘积协变扩展的想法。进一步推进应由actual weighted bath的相干结构与局部价格给出，而不是优化该已知乘积界的小阶常数。

## B8. 任意可降级扩展的精确群平均：全输入优化归约到同一个 Choi 输入

本节按C路提示进一步证明：群平均的正面作用并不限于canonical lifts。它能够无损简化整个可降级扩展族，但不免费平均原始Ic。

令K满足B7的不可约协变条件，取任意有限维可降级扩展Ktilde:A→BF，Tr_F Ktilde=K。写其Stinespring为V:A→BFG，补信道为Ktilde^c:A→G，且D:BF→G为实际降级器。加入两个classical群标签H,H'，定义

\[
\widetilde K^{\rm sym}(\rho)
=\frac1{|\mathsf G|}\sum_{g\in\mathsf G}
(W_g\otimes I_F)\widetilde K(U_g^\dagger\rho U_g)
(W_g^\dagger\otimes I_F)\otimes|g\rangle\langle g|_H.
\tag{B21}
\]

一个完整Stinespring是

\[
V_{\rm sym}=\frac1{\sqrt{|\mathsf G|}}\sum_g
[(W_g\otimes I_F\otimes I_G)VU_g^\dagger]
\otimes|g\rangle_H|g\rangle_{H'}.
\tag{B22}
\]

Tr_FH后由K协变得到K本身；补信道为

\[
(\widetilde K^{\rm sym})^c(\rho)
=\frac1{|\mathsf G|}\sum_g\widetilde K^c(U_g^\dagger\rho U_g)
\otimes|g\rangle\langle g|_{H'}.
\tag{B23}
\]

读出Bob的H=g，先在B上撤销W_g，再用D，最后制备H'=g，即可从BFH精确模拟B23。因此新扩展仍可降级。

输出和补输出的标签H熵均为log|G|，相消后

\[
I_c(\widetilde K^{\rm sym},\rho)
=\frac1{|\mathsf G|}\sum_g I_c(\widetilde K,U_g^\dagger\rho U_g)
\le I_c(\widetilde K,\pi).
\tag{B24}
\]

这里使用原扩展的可降级Ic凹性，rho=pi达到等号。故

\[
\boxed{Q(\widetilde K^{\rm sym})=I_c(\widetilde K,\pi)
\le Q(\widetilde K).}
\tag{B25}
\]

记Dext(K)为全部有限维可降级输出扩展，不预设旗标维数。任意扩展都有Q≥Ic(pi)；反向对每个扩展用B21–25。因此

\[
\boxed{
U_{\rm deg}(K):=\inf_{\widetilde K\in\mathrm{Dext}(K)}Q(\widetilde K)
=\inf_{\widetilde K\in\mathrm{Dext}(K)}I_c(\widetilde K,\pi).
}
\tag{B26}
\]

canonical lift保证该族非空。这个inf不声称达到，也不声称已有统一有限F维数或有效算法。群标签虽可巨大，标签熵在Ic中精确相消；不可将其误读成原任务的免费通信资源。

取原Choi纯化Psi_RBE，所有输出扩展均可由E上的isometry E→FG产生（2509.15106 §3.1 Fact2）。在Psi固定pi输入上，令

\[
z_{\rm deg}(K)=\inf_{\widetilde K\in\mathrm{Dext}(K)}I(R:F|B),\qquad
\alpha(K)=\max_\rho I_c(K,\rho)-I_c(K,\pi).
\tag{B27}
\]

由B13/B26精确得到

\[
\boxed{
U_{\rm deg}(K)=I_c(K,\pi)+z_{\rm deg}(K),\qquad
U_{\rm deg}(K)-\max_\rho I_c(K,\rho)=z_{\rm deg}(K)-\alpha(K)\ge0.
}
\tag{B28}
\]

特别对实际Kn成立。这是全容量证书族的同Choi参考精确规约。它识别应研究的机制是“使扩展可降级所需的条件信息”与“实际局部优化优势”之间的差，而非要求z本身次线性；两者可以各自广延而净差小。目前没有证明z−alpha=o(n)。

对称后的扩展在BFH上协变，输出群作用为W_h⊗I_F⊗T_h，其中T_h|g>=|hg>；补侧G H'上为I_G⊗T_h。原K的完整环境在FHG H'上保留，并与原physical浴固定等距。这些同参考协变性质供C路保留全部相对熵价格。

## B9. 可降级扩展的另一条必要方法条件：private capacity

E路提示：任意可降级信道Q=P，且向Bob丢弃F不能提高private capacity。因此对于任意Ktilde∈Dext(K)，

\[
\boxed{Q(\widetilde K)=P(\widetilde K)\ge P(K)\ge Q(K).}
\tag{B29}
\]

第一等式是1505.00907 §II Lemma3所回顾的已有可降级容量定理。第二不等式也可直接从private信息写出：原environment可等距写成FG，扩展环境G由它丢弃F得到；给Bob更大输出BF、给Eve更小输出G，任何原private code仍有效。于是

\[
\boxed{U_{\rm deg}(K_n)-c_n\ge
[P(K_n)-q_n]+[q_n-c_n].}
\tag{B30}
\]

如果以后证明P(K_n)相对q_n存在广延间隙，那么整个可降级扩展族都不能归一化趋紧。这里没有证明或假设实际退极化有这样的P−Q分离；B30仅是须正面检查的必要条件。

这类证书与上界two-way capacity的证书不同：可降级信道自身可以有Q_2>Q（典型为可降级擦除信道），所以不能直接用two-way资源间隙排除全部可降级扩展。D路正在构造的actual Q2障碍若成立，作用于E_F、E_C、squashed等更强资源上证书；不应误用到B26。

## B10. 一般可降级扩展确实能保留单向性质：antidegradable时的零成本证书

这里完整重构Smith–Smolin 0712.2471 §III.B的已有机制，用于确认B26没有被two-way障碍一并排除。

设K:A→B antidegradable，取U:A→BE及D:E→B使D K^c=K。把B、E嵌入同一维数d=max(dimB,dimE)的空间F1,F2，令

\[
V=\frac1{\sqrt2}\left(U\otimes|0\rangle_{C_1}|1\rangle_{C_2}
+\operatorname{SWAP}_{F_1F_2}U\otimes|1\rangle_{C_1}|0\rangle_{C_2}\right).
\tag{B31}
\]

标签使两支正交，V为isometry。交换F1C1与F2C2恰互换两项，故V输出整体在此交换下不变。因此T=Tr_F2C2 Ad_V的complement在空间识别后等于T，它既可降级也anti，Ic(T,rho)=0对所有rho，Q(T)=0。

T输出的block形式为

\[
T(\rho)=\tfrac12K(\rho)\otimes|0\rangle\langle0|
+\tfrac12K^c(\rho)\otimes|1\rangle\langle1|.
\tag{B32}
\]

Bob后处理R读标签：0支取嵌入B上的原态，1支用D；在未用支持上任选固定输出以完成CPTP。故R T=K。为得到本题严格的output-extension形式，取R的Stinespring J:F1C1→BF，定义Ktilde=Ad_J T。输出isometry保持Q及降级性（降级器先用J的CPTP左逆，再用T的降级器），且Tr_F Ktilde=K。于是

\[
\boxed{K\text{ antidegradable}\ \Longrightarrow\ U_{\rm deg}(K)=0.}
\tag{B33}
\]

非负性来自任意信道纯输入Ic=0，所以Q≥0。这个零证书仍可对应有正two-way entanglement的原K；它没有上界Q2的义务。

同一类Udeg为凸函数：若K=tK0+(1−t)K1，对各自任意可降级扩展Li，给Bob加classical分支标签，补侧复制同标签，得到可降级扩展L。Ic(L,rho)=tIc(L0,rho)+(1−t)Ic(L1,rho)，从而

\[
U_{\rm deg}(tK_0+(1-t)K_1)
\le tU_{\rm deg}(K_0)+(1-t)U_{\rm deg}(K_1).
\tag{B34}
\]

若inf不达到，先选任意epsilon近似扩展再epsilon→0即可；没有假定优化器存在。

对本题参数N_p=(1−4p)id+4pN_(1/4)，N_(1/4) antidegradable，得到已知no-cloning容量界的一个具体可降级扩展实现：

\[
\boxed{U_{\rm deg}(\mathcal N_p)\le1-4p.}
\tag{B35}
\]

此处仅用已知anti阈值，可参0712.2471 Theorem6。它与B19合用说明固定这种乘积扩展只复现原已知每位点界，不完成tight研究。但在p→1/4边界它能趋于0；canonical/Esq等保留two-way资源的松弛则可能维持正值。这是两类证书的实质物理差别，而非数值精度问题。

## B11. 固定物理浴上的可降级补全：一个Choi态与一个CP模拟器条件

取实际K_n的固定完整StinespringU:A_n→B E及忠实输入pi_n，令

\[
|\Omega\rangle_{RBE}=(I_R\otimes U)|\Phi_{d_n}\rangle,
\qquad \Omega_{RB}=\Omega_n.
\tag{B36}
\]

对任意有限F,G及isometryJ:E→FG，定义

\[
|\omega^J\rangle_{RBFG}=(I_{RB}\otimes J)|\Omega\rangle,
\quad \widetilde K_J=\operatorname{Tr}_G\operatorname{Ad}_{(I_B\otimes J)U},
\quad E_J=\operatorname{Tr}_{BF}\operatorname{Ad}_{(I_B\otimes J)U}.
\tag{B37}
\]

全部输出扩展均有这种形式：任意扩展的Stinespring也是原K的Stinespring，将原E固定支持等距到FG即可（2509.15106 Fact2）。物理非最小浴可先限制到supp E(pi)，其它未占据方向任意等距补齐，不改变任意实际输入。

**精确等价条件。** Ktilde_J可降级，当且仅当存在CPTP D:BF→G，使

\[
\boxed{(\mathrm{id}_R\otimes D)(\omega^J_{RBF})=\omega^J_{RG}.}
\tag{B38}
\]

必要性由D Ktilde_J=E_J直接作用在Phi得到。充分性：取R矩阵元，由

\[
\omega^J_{RBF}=\frac1{d_n}\sum_{i,j}|i\rangle\langle j|_R
\otimes\widetilde K_J(|i\rangle\langle j|),
\tag{B39}
\]

以及E_J的同式，B38对每个i,j强迫D Ktilde_J(|i><j|)=E_J(|i><j|)，矩阵单位线性张成整个输入代数，故是全部输入、包括任意参考放大上的精确信道等式。这里忠实pi至关重要；不能仅在某个低秩候选码输入上检验，就声称全信道可降级。

固定J后，B38是一个明确SDP可行性问题。写D的未归一化Choi Y_(G,BF)，要求

\[
Y\succeq0,\qquad\operatorname{Tr}_G Y=I_{BF},\qquad
D_Y(X)=\operatorname{Tr}_{BF}[Y(I_G\otimes X^T)].
\tag{B40}
\]

把B39的每个BF矩阵块代入D_Y，要求等于对应RG块，是Y的有限线性约束。J仍为非凸isometry变量，F,G维数尚无已证足够上界，不能把“固定J的SDP”改称整个z优化是可解SDP。

结合B26–28，得到物理浴上的准确目标

\[
\boxed{\begin{aligned}
z_{\rm deg}(K_n)&=\inf_{F,G,J,D}\ I(R:F|B)_{\omega^J},\\
\text{subject to }&J^\dagger J=I_E,\quad D\ \mathrm{CPTP},\\
&(\mathrm{id}_R\otimes D)\omega^J_{RBF}=\omega^J_{RG}.
\end{aligned}}
\tag{B41}
\]

这把可降级约束落实为固定实际浴态的相容CP模拟条件。B38只要求恢复RG边缘，既不要求D保留原BF，也不要求重建同一个RBFG整体。因此它不是I(R:G|BF)=0的量子Markov条件，不能无证明套用Petz/Fawzi–Renner对整个三体态的恢复判据。

## B12. 与symmetric-side-channel容量的已知关系及层级边界

Smith–Smolin–Winter, *The quantum capacity with symmetric side channels*, https://arxiv.org/pdf/quant-ph/0607039, v3 §III–IV证明Q_ss的加性、凸性及Theorem6的Q_ss(L)=Q(L)（L可降级）。由其操作定义，Bob后处理不能提高Q_ss。因此每个本题可降级扩展满足

\[
Q(K)\le Q_{\rm ss}(K)\le Q_{\rm ss}(\widetilde K)=Q(\widetilde K),
\qquad
\boxed{Q(K)\le Q_{\rm ss}(K)\le U_{\rm deg}(K).}
\tag{B42}
\]

这个方向无需交换minimax：任何原K的对称旁信道辅助码，都可在Ktilde输出端先丢弃F再照原方案执行；Ktilde可降级时，该辅助不提升其容量。它进一步给一个条件性方法障碍：若Q_ss(K_n)−q_n广延，则Udeg同样不可能归一化趋紧。这里未证明实际Kn有这种差。

0712.2471 §V指出，在允许无限维对称旁信道A时，N⊗A是additive extension，其Q等于Q_ss(N)。这不是“可降级扩展”，还改变了输入（可向旁信道编码），所以不能由此断言Udeg=Q_ss；所核查原文没有提供反向不等式。0607039v3引言及结论还明确指出未获辅助信道维数上界。因而本轮不把Q_ss的single-letter形式当成有限有效证书层级。

相关但不同的有限层级：Berta–Borderi–Fawzi–Scholz, https://arxiv.org/pdf/1810.12197v3, §4 Definition4.1给固定信道、固定message dimension的coding fidelity F(N,M)，AppendixA TheoremA.6给固定N,M的forward-LOCC fidelity收敛SDP层级，依赖带约束de Finetti；其固定维度收敛误差具有维数因子。LemmaA.3的F_LOCC1≥F≥F_LOCC1²也回收forward assistance不提高渐近Q。该文TheoremA.6之后还明确指出：若把约束放松成仅n-extendible channels，其收敛证明不再适用。它能认证指定有限编码问题，不能仅凭该定理交换“层级深度→infty”与“macrochannel使用次数m→infty”，得到U_n≥Q(K_n)且U_n−c_n=o(n)。缺少的是对增长的block/message维数一致的converse与收敛控制。本路核查其引言、§4.1–4.2和AppendixA相关显示定理，没有重证其全部de Finetti结果。

准确剩余事项因而是：对B41的实际bath相容条件找可处理的必要/充分信息不等式；给出足够的辅助维数或相应截断误差；并证明zdeg−alpha的有效控制。单态CP模拟规约已经严格成立，任何渐近小量仍须新增机制。
