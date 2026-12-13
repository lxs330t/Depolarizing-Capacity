# D：全块数组合证书、量子浴支付与双向松弛的实际障碍

日期：2026-10-25，第33轮。固定任意 0<p<1/4；完整 singlet、实际独立物理噪声、完整纯化参考；信息量用 log₂。

**状态。** 未闭合原 tight m/n 或 Gamma/G 有效尾。本文给出任意固定量子浴分裂的全 m 上证书和精确支付账本；最优协变版本为实际 Choi 态的 squashed entanglement。又证明所有上界 Q₂(K_n) 的证书在一段内部噪声区间具有广延方法间隙。前者是已有 squashed-bound 方法的自包含重构；后者为本模型的解析全 n 方法障碍，不是原 one-way 目标的反例。不声称文献首创。

**内部核查。** E 路已逐式复核 D33.1–30 的浴支付符号、复制旗标对称化、minmax sandwich、K4 的有理概率及熵界、任意大 n 嵌入、teleportation POVM 系数和完整参考保持。唯一 n=2 严格正下界边界问题已将 D33.22 限制为偶数 n≥4。尚未经过外部同行评审或形式化证明。

## D1. 任意多块净优势

令 A=A_n、K=K_n:A→B、E=K_n^c，V:A→BE 为完整实际 Stinespring；d=dim A，π=I/d，c_n=maxρ Ic(K,ρ)。对任意 m、任意输入 ρ_A^m，保留完整纯化 R 和全部 B^mE^m。定义

\[
\operatorname{TC}(X^m)=\sum_iS(X_i)-S(X^m),\qquad
\kappa_i=c_n-I_c(K,\rho_i)\ge0.
\tag{D33.1}
\]

直接展开得到

\[
I_c(K^{\otimes m},\rho)-mc_n
=\operatorname{TC}(E^m)-\operatorname{TC}(B^m)-\sum_i\kappa_i.
\tag{D33.2}
\]

令 M_i=B_<i E_>i，h_i=S(B_≤i E_>i)，则

\[
h_i-h_{i-1}=S(B_i|M_i)-S(E_i|M_i),
\]
\[
I_c(K^{\otimes m},\rho)-mc_n
=\sum_i[I(E_i:M_i)-I(B_i:M_i)-\kappa_i].
\tag{D33.3}
\]

这是实际混合输出恒等式。它不许可将 M_i 扩大成任意免费参考，也不赋予每项固定符号。

## D2. 任意固定量子浴分裂的全容量证书

取任意有限维等距 W:E→CF。令 ζ_BCF=(id⊗W)VρV†(id⊗W†)，RBCF 纯。定义

\[
f_W(\rho)=\tfrac12[S(B|C)+S(B|F)]
=\tfrac12 I(R:B|C),\qquad U_W=\max_\rho f_W(\rho).
\tag{D33.4}
\]

等号由纯态条件熵对偶给出。f_W 对输入凹且连续，因为两个条件熵都对线性输出态凹。此表示及凹性见 Takeoka–Guha–Wilde 1310.0129 Lemma4、Corollary6；下列所需支付和组合逐项自证。

定义

\[
P_W(\rho)=\tfrac12[I(R:F|C)+I(R:C|B)]\ge0.
\tag{D33.5}
\]

则

\[
\boxed{f_W(\rho)=I_c(K,\rho)+P_W(\rho).}
\tag{D33.6}
\]

证明：I(R:B)=S(R)+Ic、S(R)−Ic=I(R:CF)，故

\[
2f_W-2I_c=I(R:CF)-I(R:C)+I(R:C|B)
=I(R:F|C)+I(R:C|B).
\tag{D33.7}
\]

两项在同一实际输入和浴等距下计算，保留未测量的量子浴。

对任意相关输入 ρ_A^m，给每个实际浴施加同一个 W。条件熵次可加性给

\[
S(B^m|C^m)\le\sum_iS(B_i|C_i),\quad
S(B^m|F^m)\le\sum_iS(B_i|F_i).
\tag{D33.8}
\]

第一式差额为 TC((BC)^m)−TC(C^m)≥0，由相对熵在每个 BC→C 部分迹下的数据处理；第二式相同。结合 (D33.6)，对所有 m 和所有输入，

\[
I_c(K^{\otimes m},\rho)\le f_{W^{\otimes m}}(\rho)
\le\sum_if_W(\rho_i)\le mU_W,
\qquad\boxed{Q(K_n)\le U_W.}
\tag{D33.9}
\]

这里没有有限 m 外推、Markov 初态、输入 Ic 凹性或受限参考假设。

## D3. 全局化丢掉了哪些支付

令

\[
C_W^{(m)}(\rho)=\tfrac12\{\operatorname{TC}((BC)^m)-\operatorname{TC}(C^m)
+\operatorname{TC}((BF)^m)-\operatorname{TC}(F^m)\}\ge0.
\tag{D33.10}
\]

由条件熵次可加性的精确差额，得到

\[
\boxed{I_c(K^{\otimes m},\rho)-mc_n
=\sum_i[P_W(\rho_i)-\kappa_i]
-P_{W^{\otimes m}}(\rho)-C_W^{(m)}(\rho).}
\tag{D33.11}
\]

P_(W^m) 的 R 纯化整个输入；每个 P_W(ρ_i) 用该边缘的完整纯化，值由边缘 BCF 决定。还有

\[
\boxed{U_W-c_n=\max_\rho[P_W(\rho)-\kappa_n(\rho)].}
\tag{D33.12}
\]

所以固定局部证书的全局化丢掉了 P_(W^m) 和 C_W^(m) 两个非负量。此账本解释合法性，尚不证明它们可抵消所有局部正项；不能据此声称有效尾。

## D4. 协变优化与 Choi squashed entanglement

实际 A_n 上的置换表示 U_g 不可约，且可取 VU_g=(W_B(g)⊗W_E(g))V。对任意 W:E→CF，构造

\[
W_{\rm sym}=|S_n|^{-1/2}\sum_g
WW_E(g)^\dagger\otimes|g\rangle_{G_C}|g\rangle_{G_F}.
\tag{D33.13}
\]

把 C G_C、F G_F 作为两侧浴。不同 g 在两侧都有正交标签，故 W_sym 等距；单侧部分迹杀掉所有跨 g 相干。于是

\[
f_{W_{\rm sym}}(\rho)=|S_n|^{-1}\sum_gf_W(U_g^\dagger\rho U_g)
\le f_W(\pi).
\tag{D33.14}
\]

不等式是 f_W 凹性和不可约 twirl。π 达到，所以 U_(Wsym)=f_W(π)。这里只对凹上证书对称化，没有免费 twirl 原 Ic。

令 Ω_n=(id⊗K_n)(Φ_d)。按 E_sq 定义 inf_W f_W(π)=E_sq(Ω_n)，每个 U_W≥f_W(π)；对称化给逆向，故

\[
\boxed{\inf_W\max_\rho f_W(\rho)=E_{\rm sq}(\Omega_n).}
\tag{D33.15}
\]

下确界容许任意有限 C,F，不声称维数截断或达到。因此这个等式不把 E_sq 自动变成有限可计算数值；每个明确有限 W 都给有效证书。

校验：若 W 把 E 全留在 C、F 固定纯，f_W=(Sρ+Ic)/2，恢复半 entanglement-assisted 上界；若 W|x〉=|x〉_C|x〉_F，f_W=Σp_xS(B_x)，恢复正交 Kraus 旗标目标（B 路最优值 E_F(Ω_n)）。因此量子 squashing 包括经典旗标且 E_sq≤E_F。

## D5. 实际 K4 的双向蒸馏：全 n 解析见证

以下小块只用于可在任意大 Kn 内合法平行重复的方法障碍，不用于拟合原容量。令 P₀ 为四物理 spins 的完整总自旋0投影，rank P₀=2。K₄ 输入取 π₄=P₀/2 的最大纠缠纯化。Bob 测量 {P₀,I−P₀}，成功时解码 V₄† 到逻辑 qubit，并将成功告知 Alice；该反馈是双向辅助。

写 λ=1−4p/3。对四位 Pauli P，t_P=Tr(P₀P)，T_w=Σ_|P|=w |t_P|²。P₀ 对 S₄ 和 collective SU(2) 不变。奇数权重系数为0：权重1没有旋转标量；权重3的唯一三阶不变张量是 Levi–Civita，而物理置换对称性排除它。

总自旋恒等式和置换对称给每对〈σ_i·σ_j〉_(P₀/2)=−1，旋转不变性给每个 a=x,y,z 的二点期望 −1/3。因此

\[
T_0=4,\qquad T_2=\binom42\cdot3\cdot(2/3)^2=8.
\tag{D33.16}
\]

Pauli 完备性及 TrP₀²=2 给 Σ_wT_w=16TrP₀²=32，故 T₄=20。噪声在 Pauli 权重 w 上特征值 λ^w，成功概率为

\[
s(p)=\operatorname{Tr}P_0\mathcal N_p^{\otimes4}(P_0/2)
=\frac1{32}\sum_w\lambda^wT_w
=\frac{1+2\lambda^2+5\lambda^4}{8}.
\tag{D33.17}
\]

成功的未归一化 Bell 重叠由 entanglement fidelity 的 Kraus 公式给出

\[
a(p)=\frac14\sum_Pw_P|\operatorname{Tr}V_4^\dagger PV_4|^2
=(1-p)^4+2(1-p)^2(p/3)^2+5(p/3)^4.
\tag{D33.18}
\]

成功态位于两个逻辑 qubit，Bell fidelity 为 F=a/s。双边 U⊗U* twirl 保留 F 并得到权重 (F,(1−F)/3,(1−F)/3,(1−F)/3)。这是目标双向辅助任务中的合法 LOCC。

边界 p=1/4 只用于被较低噪声合法退化到的测试态。此时

\[
\lambda=2/3,\quad s=233/648>1/3,\quad a=841/2592,
\quad F=841/932,\quad e=1-F=91/932<1/10.
\tag{D33.19}
\]

标准 Bell hashing 定理给成功态每份至少 1−h₂(e)−e log₂3 ebits。该编码定理是文献已有，以下常数量化自证：h₂(x)+xlog₂3 在 [0,3/4] 单调递增，h₂(x)≤xlog₂(𝑒/x)，且 10𝑒<32、3⁵<2⁸，故

\[
h_2(e)+e\log_23
<h_2(1/10)+(1/10)\log_23
<\tfrac1{10}(5+8/5)=33/50.
\tag{D33.20}
\]

于是成功后 yield>17/50。对 L 次独立 K₄ 使用，成功数 N_L 满足 N_L/L→s 概率1。固定任意 δ>0，若 N_L≥floor[(s−δ)L] 则保留恰该数目的成功态，否则 abort；大数律给 abort 概率→0。成功态逐份相同，随后 hashing 的任意低于 17/50 的率都有消失错误。先令 L→∞，再令 δ→0，得到

\[
\boxed{Q_2(K_4)|_{p=1/4}>17/150>1/10.}
\tag{D33.21}
\]

对 p≤1/4，Bob 可先追加实际退极化 N_r，r=(1/4−p)/(1−4p/3)，使 N_r∘N_p=N_(1/4)。所以同一下界对整个 0≤p≤1/4 有效。没有固定 p=1/5 判据，没有数值谱或优化扫描。

## D6. 所有上界 Q₂ 的证书均有广延方法间隙

对偶数 n≥4，k=floor(n/4)，输入 A₄^⊗k 并在余下0或2个位点补固定 singlet 对，是 A_n 的合法子空间。实际噪声在此分解成 k 份 K₄ 加固定辅助输入信道，故

\[
\boxed{Q_2(K_n)>\tfrac{17}{150}\lfloor n/4\rfloor\qquad(n\ge4\text{ even}).}
\tag{D33.22}
\]

沿用标准无克隆 converse R(p)≤1−4p 和 c_n≤nR。其组织可直接重构：N_p=(1−4p)id+4p N_(1/4)，N_(1/4) 反降级。给 Bob 分支旗标只能增加容量；固定 noiseless 子集 G 时

\[
I_c(\tau,\operatorname{id}_G\otimes\mathcal N_{1/4}^{\otimes\bar G})
=S(A_G)+I_c(\mathcal N_{1/4}^{\otimes\bar G},\tau_{\bar G})-I(A_G:B_{\bar G})
\le|G|.
\tag{D33.23}
\]

环境也保留分支标签，旗标 Ic 是分支平均。平均 |G|=N(1−4p)，对全部 N 和全部输入成立，容量正则化给该线。反降级边界为标准已知物理事实，下文给出显式 cloner 证明以免只依赖引用。

因此任何族 U_n 满足 U_n≥Q₂(K_n)，都必须有

\[
\boxed{\liminf_{n\to\infty}\frac{U_n-c_n}{n}
\ge\frac{17}{600}-(1-4p).}
\tag{D33.24}
\]

对 p∈(583/2400,1/4)，右侧严格正。尤其

\[
199/800\le p<1/4
\quad\Longrightarrow\quad
\liminf(U_n-c_n)/n\ge7/300>1/50.
\tag{D33.25}
\]

这是实际完整 singlet、所有大 n 的解析方法障碍。Takeoka–Guha–Wilde Theorem9 给 Q₂(K)≤E_sq(K)；协变优化 (D33.15) 等于 E_sq(K_n)，所以所有固定 squashing 证书受此障碍。B 的 canonical orthogonal flag 最优值 E_F(Ω_n)≥E_sq(Ω_n)，亦受障碍。

此结论不排除一般非 Hadamard 的可降级扩展：一个可降级信道的无辅助 Q 不必上界其 Q₂。真正单向的 SDP 或有量子相干浴残余的单向证书，也不因“使用 SDP”而自动属于本 no-go。

## D7. 反降级边界的显式证明

令 S=(I+F)/2 为两个 qubit 的对称投影，F 为 swap。标准对称 1→2 cloner 可自包含定义为

\[
\mathcal C(\rho)=\tfrac23 S(\rho\otimes I_2)S.
\tag{D33.26}
\]

它 CP，且 Tr S(ρ⊗I)=3Trρ/2，故 TP。展开四项并取第二 qubit 部分迹，

\[
\operatorname{Tr}_2 S(\rho\otimes I)S
=\tfrac14(2\rho+\rho+\rho+I\operatorname{Tr}\rho)
=\rho+\tfrac14I\operatorname{Tr}\rho.
\]
\[
\operatorname{Tr}_2\mathcal C(\rho)
=\tfrac23\rho+\tfrac16 I\operatorname{Tr}\rho
=\mathcal N_{1/4}(\rho).
\tag{D33.27}
\]

对称性给另一个边缘完全相同。取 C 的 Stinespring A→B₁B₂F₀，则 N_(1/4) 的一份完整环境是 B₂F₀；丢弃 F₀ 并把 B₂ 识别为 Bob 输出，精确生成同一 N_(1/4)。所以反降级成立，无需依赖参数习惯不同的引用。CP 张量积保留反降级。

反降级信道的任意输入纯化 RBE 满足 I(R:B)≤I(R:E)；纯态恒等式 I(R:B)+I(R:E)=2S(R) 给 Ic=S(R)−I(R:E)≤0，这说明 (D33.23) 所用非正性。

## D8. 不可约协变群的精确 Choi teleportation simulation

本节根据信道协变直接构造，避免把“协变”与只对 Pauli 群成立的 teleportation-covariance 混淆。令 G 为有限群，U_g 在 d 维输入上不可约，K(U_gρU_g†)=W_gK(ρ)W_g†。资源 Ω_RB=(id⊗K)(Φ_d)。在 Alice 的输入 A 和资源 R 上定义

\[
|\Phi_g\rangle_{AR}=(U_g^\dagger\otimes I)|\Phi_d\rangle,
\qquad M_g=\frac{d^2}{|G|}|\Phi_g\rangle\langle\Phi_g|.
\tag{D33.28}
\]

Schur 引理给 unitary 1-design 平均 |G|⁻¹Σ_g U_g†XU_g=(TrX/d)I，应用于 Φ_d 的 A 半边得 Σ_gM_g=I_AR，所以这是实际 POVM，允许过完备 Bell 元素。

对纯输入 |ψ〉，标准收缩

\[
(\langle\Phi_g|_{AR}\otimes I_{A'})
(|\psi\rangle_A\otimes|\Phi_d\rangle_{RA'})
=d^{-1}U_g|\psi\rangle_{A'}
\tag{D33.29}
\]

给出测量结果 g 后 Bob 未归一化态 |G|⁻¹K(U_gρU_g†)。Alice 将 g 向前发送，Bob 施加 W_g†，每支结果都是 |G|⁻¹K(ρ)。线性性使此式对任意输入及任意外部参考完全成立。因此恰一份 Ω 加 forward LOCC 可精确模拟一次 K；没有近似误差，没有免费量子通信。

对于实际 K_n，G=S_n 在完整 singlet 上为不可约 Specht 表示，W_g 是实际物理置换，故该模拟成立。

因此

\[
\boxed{Q_2(K_n)=D_{\leftrightarrow}(\Omega_n).}
\tag{D33.30}
\]

一向：一次 K_n 发送半个 Φ_d 生成 Ω_n，再双向 distill，故 Q₂≥D₂。另一向：任意 adaptive Q₂ 协议中的每次 K_n 以本模拟替换，得到从相同份数 Ω_n 出发的 LOCC distillation，故 Q₂≤D₂。精确模拟不改变原协议错误；取渐近率得等号。

所以所有上界双向 Choi distillable entanglement 的态证书（包括 E_F、其正则化 E_C、E_sq、适用的 Rains/PPT bounds）都属于 (D33.24) 的排除类。这里使用的是每个具体证书已有的双向上界性质，不能将任意 SDP 归入。

补充 (D33.15) 与渠道 E_sq 的关系不需要未经证明交换 minimax：定义 E_sq(K)=maxρ inf_W f_W(ρ)，则其值≤inf_W maxρ f_W=E_sq(Ω)，又在 ρ=π 处≥E_sq(Ω)，故恰相等。于是固定 W 的 U_W≥E_sq(K)≥Q₂(K)，其类覆盖也独立于 teleportation simulation 成立。

## D9. 文献读取与归属

- Takeoka–Guha–Wilde, *The squashed entanglement of a quantum channel*, arXiv:1310.0129v3, https://arxiv.org/pdf/1310.0129 。实际读取 Lemma4、Lemma5、Corollary6、Theorem7、Corollary8、Theorem9 及其证明所在 §3–4。双条件熵表示、凹性、squashed capacity bound 为已有成果。本报告给本项目价格字典和固定 W 的直接全 m 组合证明，不声称首创。
- Bennett et al., *Purification of Noisy Entanglement and Faithful Teleportation via Noisy Channels*, quant-ph/9511027v2, https://arxiv.org/pdf/quant-ph/9511027 。读取 twirl、hashing yield 协议陈述；不使用 recurrence 数值结果。
- Bennett–DiVincenzo–Smolin–Wootters, *Mixed State Entanglement and Quantum Error Correction*, quant-ph/9604024v2, https://arxiv.org/pdf/quant-ph/9604024 。实际核查 §3.2.3 pp.33–36 的 Bell-diagonal hashing 1−S(W) 收益、Eq.(47) Werner 熵、§4 的 one-way / two-way 区分；K4 概率和 fidelity 完全自证。尤其 hashing 无需预先纯纠缠对，不能混同旧 breeding 协议。
- Hirche–Rouzé–França, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, arXiv:2011.05949, https://arxiv.org/pdf/2011.05949 。检索完整 less-noisy tensorization 和近似序主题，未导入定理：本题带局部 κ 价格，实际全输入 DE≤C DB 已失败。没有把摘要当作可调用的完整结论。
- Smith–Smolin–Winter, *The quantum capacity with symmetric side channels*, quant-ph/0607039v3, https://arxiv.org/pdf/quant-ph/0607039 。读取引言的辅助优化域、加性及 side-channel 维数限制，没有将该量当作已计算容量。

## D10. 准确的研究影响

量子 squashing 给一个合法、凹、全 m 可组合且明确保留浴残余的证书，但它因双向上界性质，在上述实际噪声区间不能趋紧。Canonical Hadamard flags 和 collective entanglement-cost 证书有同类障碍。继续增大 n 或提高这些族的优化精度不会消除该差。

下一步需要保留本报告的同输入支付账本，同时使用真正尊重单向限制的结构，例如非 Hadamard 可降级扩展、保留量子相干残余的单向条件比较，或有独立趋紧证明的单向层级。原 tight 率、单向上证书有效消失模数仍未证明。
