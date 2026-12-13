# 第二十五轮：真实 G_n 的有限检验带、模相干机制与外部比较代价

日期：2026-10-23。研究对象仍是原来的单向任务。本文将本轮四路合作所得的解析证明、精确代数证书、数值核验和未证命题分开记录。

**本轮没有证明 G_n 的有效消失尾界，没有得到最终 tight m/n 的数值或闭式。** 已闭合的是：把唯一未支付的联合收益，定位到一个有限的高似然检验带；定位、支撑处理及到最终 dyadic 尾的转移，均有显式且可求和的误差。实际 Pauli 核还揭示了一个更具体的机制：完整环境保留最大似然阈值和 RLD 几何，但普通相对熵/BKM 信息损失来自真实加权核中的非交换结构。以下给出各条结论的严格内容，附录保留完整证明。

本轮不主张这些一般数学工具具有文献优先性。Frenkel 积分、maximal f-divergence 与普通相对熵的区别、Bregman 与 Gibbs 变分等均有明确原始文献。项目内新增的是这些工具在同一真实 K_n、完整环境、同一联合输入及其局部外部最优化下的接合、实际障碍与可验证公式。

## 1. 问题与符号：哪些是继承结果

物理噪声为
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\qquad 0<p<\frac14.
\tag{1}
\]
这里 p 是非恒等 Pauli 的总概率。本轮一般结论对所有这些 p 成立；需要参数一致常数时取任意事先声明的紧区间 I=[p_-,p_+]⊂(0,1/4)。p=1/5 只用于有限矩阵诊断，不承担证明判据。

偶数 n 下，A_n=M_(n,0) 是**完整** n-spin singlet，V_n 是真实物理嵌入，
\[
d_n=\frac{1}{n/2+1}\binom n{n/2},\qquad K=K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{2}
\]
R 完全纯化输入，B 是接收端，E 是完整真实互补环境。只允许固定环境等距换坐标，不做免费经典化。

| 符号 | 定义或含义 |
|---|---|
| t_K(ρ) | 2S(B)−2S(E)−S(ρ)=S(ρ)−2I(R:E) |
| a_n | max_(ρ on A_n) t_K(ρ) |
| b_n | max_(τ on A_n⊗A_n) t_(K⊗K)(τ) |
| G_n | b_n−2a_n≥0，两个真实 n 块的联合最优化收益 |
| f_n | a_(2n)−b_n≥0，完整 singlet 融合相对于乘积子空间的收益 |
| δ_i | a_n−t_K(τ_i)≥0，τ 的边缘相对于合法外部局部最优值的差 |
| β | τ_1⊗τ_2，固定由同一 τ 决定 |

沿用此前已经建立的操作归约及融合误差，不计为本轮新证明：
\[
R_\to(p)=Q(\mathcal N_p)=\lim_n\frac{a_n(p)}n,
\qquad R_\to(p)-\frac{a_n(p)}n=T_f(n,p)+T_G(n,p),
\tag{3}
\]
\[
T_G(n,p)=\sum_{j\ge0}\frac{G_{2^jn}(p)}{2^{j+1}n}.
\tag{4}
\]
T_f 已有显式趋零控制；本轮目标是一个不以未知 R 为参数的有效 T_G 收敛模。G_n=o(n) 以及 T_G→0 的定性结论本身不是本轮待补的定量结论。

操作等式 (3) 的逆方向需要以前确实证明的物理 singlet 编码规约，不能仅靠 singlet 维数足够大。本轮审查将这一点列为显式依赖；本文的有限块矩阵定理自身不依赖重新证明该操作等式。

## 2. 核心正面结果：所有未支付收益集中在一个有限检验带

置 F=K⊗K。对 Z=A,B,E，分别记 M_A=id、M_B=F、M_E=F^c，τ_Z=M_Zτ、β_Z=M_Zβ。定义二元检验量
\[
E_\gamma(\rho\|\sigma)=\operatorname{Tr}(\rho-\gamma\sigma)_+
=\max_{0\le Q\le I}\operatorname{Tr}Q(\rho-\gamma\sigma),\quad\gamma\ge1,
\tag{5}
\]
以及来自同一输入对、同一真实信道的有符号曲线
\[
H_\gamma(\tau)=E_\gamma(\tau_A\|\beta_A)
+2E_\gamma(\tau_E\|\beta_E)-2E_\gamma(\tau_B\|\beta_B).
\tag{6}
\]
取 Γ≥1，定义有限检验带面积
\[
\boxed{\mathcal B_{n,\Gamma}(\tau)=\frac1{\ln2}
\int_\Gamma^{\Gamma d_n^2}\frac{H_\gamma(\tau)}\gamma\,d\gamma.}
\tag{7}
\]

**定理 1（全秩与边界态统一的有限带定位）。** 令
\[
\Xi(\tau)=I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2).
\]
则
\[
G_n=\max_\tau[\Xi(\tau)-\delta_1-\delta_2],
\qquad
\boxed{|\Xi(\tau)-\mathcal B_{n,\Gamma}(\tau)|
\le3\log_2\Gamma+\frac3{\ln2}+\frac3{2\Gamma\ln2}.}
\tag{8}
\]
这个误差与未知容量、最小非零输入特征值、参考系统维数无关。秩预算指指定的二块边缘乘积；它不是一个未定义的量子“条件乘积态”假设。

证明链条如下，完整非交换证明见附录 A：

1. τ 的支撑包含在 β 的支撑中，所以全部正向相对熵有限。
2. Frenkel–Hirche–Tomamichel 的已有积分定理给
   \[
   D(\rho\|\sigma)=\frac1{\ln2}\int_1^\infty
   [E_\gamma(\rho\|\sigma)/\gamma+E_\gamma(\sigma\|\rho)/\gamma^2]d\gamma.
   \]
   三个信息量的符号和物理输入对始终同时保留。
3. CPTP 检验 DPI 给 |H_γ|≤3E_γ(τ||β)≤3，所以 γ≤Γ 只付 3log₂Γ，反向积分全部只付 3/ln2。
4. 若 r_i=rank τ_i，BKM 二次型满足锐的普适预算
   \[
   J_\beta(\tau-\beta)\le\frac{r_1r_2-1}{\ln2}\le\frac{d_n^2-1}{\ln2}.
   \tag{9}
   \]
   等边缘秩的最大纠缠态达到第一式。证明使用 logarithmic mean≥geometric mean、Tr Y²≤(Tr Y)²，以及边缘行列和的 Cauchy–Schwarz，不要求 τ 与 β 对易。
5. 非交换 BKM χ² 积分公式给
   \[
   (\ln2)J_\beta(X)=2\int_1^\infty
   [E_\gamma(\tau\|\beta)+\gamma^{-3}E_\gamma(\beta\|\tau)]d\gamma.
   \tag{10}
   \]
   因此 γ>Γd_n² 的剩余 signed 面积不超过 3/(2Γln2)。

这里截断的是高阈值的**加权质量**，不是宣称 D_max 有统一上界。事实上，固定 n 内输入对的 D_max 都可随近奇异谱而无界。

## 3. 这对最终 G 尾的误差具体是多少

固定 c>0，Γ_n=n^c，并令
\[
Z_n=\max_\tau[\mathcal B_{n,n^c}(\tau)-\delta_1-\delta_2].
\tag{11}
\]
Z_n 自动非负：取任意 a_n 的精确最优态 α，再取 τ=α⊗α，此时 β=τ、带面积与两个 δ 全为零。由定理 1，|G_n−Z_n|≤3c log₂n+3/ln2+3/(2n^c ln2)。因此
\[
\boxed{
\left|T_G(n,p)-\sum_{j\ge0}\frac{Z_{2^jn}(p)}{2^{j+1}n}\right|
\le\frac{3c(\log_2n+1)+3/\ln2}{n}
+\frac{3n^{-1-c}}{4\ln2(1-2^{-1-c})}.}
\tag{12}
\]
这是一条已经证明的有效**转移误差**，不是已经证明的 T_G 上界：右侧未知 Z_n 的值还没有得到有效消失控制。完整求和见附录 A。

换元 x=log₂γ/n 后，(7) 准确变为
\[
\frac{\mathcal B_{n,n^c}(\tau)}n
=\int_{c\log_2n/n}^{[c\log_2n+2\log_2d_n]/n}
H_{2^{nx}}(\tau)\,dx.
\tag{13}
\]
区间趋向 [0,2]。这使未闭合量成为有限区间上的信息密度曲线，避免无控制的端点与无限阈值；但这只是精确坐标变换，没有假设物理 Gaussian 化或独立逻辑输入。

对指定输入，单个 E_(exp u) 是 u 的递减函数，值在 [0,1]。mesh≤h 的上下矩形和对 signed band 给宽度≤5h/ln2 的积分证书。因此一维求积只需 O(n/精度) 个检验值；每次矩阵求值与对所有输入的全局优化仍可能指数困难，不能混同为高效算法。

## 4. 原来的曲率路径，困难到底位于哪里

置 X=τ−β、ρ_s=β+sX。bit 规范下
\[
J_\omega(Y)=\frac1{\ln2}\int_0^\infty
\operatorname{Tr}Y(\omega+uI)^{-1}Y(\omega+uI)^{-1}du,
\]
\[
q_s=J_{\rho_s}(X)+2J_{F^c\rho_s}(F^cX)-2J_{F\rho_s}(FX),
\qquad \Xi(\tau)=\int_0^1(1-s)q_s\,ds.
\tag{14}
\]
本轮证明了两个互补的截断预算：
\[
\int_\epsilon^1(1-s)|q_s|\,ds\le3\log_2(1/\epsilon),
\qquad
\int_0^\eta(1-s)|q_s|\,ds\le\frac{3\eta(d_n^2-1)}{\ln2}.
\tag{15}
\]
第一个来自二元经典分布→量子态的制备信道及 BKM DPI；第二个来自 (9) 和带旗标的 metric DPI。故取 η=n^(−c)/d_n²、ε=n^(−c)，唯一可能有线性未付贡献的路径区间可严格缩成
\[
\boxed{n^{-c}/d_n^2\le s\le n^{-c}.}
\tag{16}
\]
特别地，接近 s=1 的奇异端帽成本只有 −3log₂(1−ε)=O(ε)。它不是当前真正瓶颈。

更准确的 soft/hard 字典是：当 ε=1/(Γ+1) 时，早层的单项积分
\[
L_\epsilon(M)=D(M\tau\|M\beta)-D(M\tau\|M\rho_\epsilon)
\]
与正向 hard tail (ln2)^(−1)∫_Γ^∞E_γ(Mτ||Mβ)dγ/γ 的差位于
\[
-\left(1-\frac1{2\ln2}\right)\le\text{差}\le1+\frac1{2\ln2}.
\tag{17}
\]
三项 signed 合并后误差小于 6 bit。附录 B 给非交换换元后的两个显式核。soft-reference 恒等式本身属于此前 R22/R23 已有机制；本轮新增的是它与有限检验带的精确字典及统一误差，不能把同一恒等式再次计作 G 支付。

## 5. 真实 K_n 提供什么额外结构：阈值保持，检验质量改变

令 A_P=√w_P PV_n，其中 w_P=(1−p)^(n−|P|)(p/3)^|P|。固定基，定义
\[
R_{P,(b,i)}=(A_P)_{bi},\qquad C_n=R^\dagger R,
\quad \operatorname{Tr}_B C_n=I_A.
\tag{18}
\]
逐项计算得到完整 complement
\[
K^c(H)=R(I_B\otimes H)R^\dagger,
\qquad C_n\ge(2p/3)^nI>0.
\tag{19}
\]
极分解给固定等距环境换坐标 K̃^c(H)=C_n^(1/2)(I_B⊗H)C_n^(1/2)。所有 bath 相干仍保留。

**定理 2（完整的阈值保持与真实测试锥）。** 对所有输入对及其每个支撑 face，
\[
D_{\max}(K^c\rho\|K^c\beta)=D_{\max}(\rho\|\beta),
\tag{20}
\]
且广义似然特征值在环境恰重复 2^n 次。这一事实保留任意 untouched 量子记忆。与此同时，若 h_γ=τ−γβ，C_F 是 C_n⊗C_n 的正确重排，则
\[
\boxed{E_\gamma(\tau_E\|\beta_E)
=\operatorname{Tr}[C_F^{1/2}(I_{B_1B_2}\otimes h_\gamma)C_F^{1/2}]_+
=\max_{0\le M\le C_F}\operatorname{Tr}M(I\otimes h_\gamma).}
\tag{21}
\]
Bob 的检验则是 max_(0≤Q≤I)Tr[F^†Q h_γ]。两族测试受到同一 C_n 的限制。

证明 (20) 只用可逆合同保持矩阵序；(21) 用 effect Q 与 M=C_F^(1/2)QC_F^(1/2) 的一一对应。它们在所有 strictly Choi-positive 信道上成立；真正的 singlet 与实际 Pauli 特殊性还需作用在 C_n 的加权块上，不能把一般合同事实当作独有 converse。

完整表示分解保留所有重数：
\[
C_n=\bigoplus_{j,\Lambda}I_{2j+1}\otimes I_{f^\Lambda}\otimes C_{j,\Lambda}(p),
\]
\[
C_{j,\Lambda}(p)=\sum_{k=0}^n(1-p)^{n-k}(p/3)^kD_{j,\Lambda}^{(k)},
\quad D_{j,\Lambda}^{(k)}\ge0,\quad\sum_kD_{j,\Lambda}^{(k)}=2^nI.
\tag{22}
\]
任意输入 τ 可以跨这些块耦合，所以只知道 C_n 的谱或协变性仍不足。附录 C 给出完整的坐标、支撑及重数证明。

## 6. 更底层的机制：普通信息损失是模交换子差值的增长

定义 RLD 二次型和模修正
\[
\mathsf R_\omega(Y)=\frac1{\ln2}\operatorname{Tr}(Y\omega^{-1}Y),
\qquad \mathsf C_\omega(Y)=\mathsf R_\omega(Y)-J_\omega(Y).
\tag{23}
\]
本轮由 (19) 的白化 unitary 精确证明：完整环境保留全部 maximal perspective f 量，特别保留 RLD：
\[
\widehat D_f(K^c\rho\|K^c\beta)=\widehat D_f(\rho\|\beta),
\qquad \mathsf R_{K^c\omega}(K^cY)=\mathsf R_\omega(Y).
\tag{24}
\]
这里 Dhat_f(ρ||β)=Tr β f(β^(−1/2)ρβ^(−1/2))。这是 maximal-divergence 等号不保证普通可恢复性的已知区别在此模型中的精确实例。

对 Hermitian Y，谱分解给
\[
\boxed{\mathsf C_\omega(Y)=\frac1{2\ln2}\int_0^\infty
\|[(\omega+uI)^{-1},Y]\|_2^2du\ge0.}
\tag{25}
\]
证明的系数恒等式是
\[
\tfrac12(a^{-1}+b^{-1})-\frac{\ln a-\ln b}{a-b}
=\tfrac12\int_0^\infty[(a+u)^{-1}-(b+u)^{-1}]^2du.
\]
因此由 RLD 精确保留和普通 BKM DPI，
\[
\boxed{J_\omega(Y)-J_{K^c\omega}(K^cY)
=\mathsf C_{K^c\omega}(K^cY)-\mathsf C_\omega(Y)\ge0,}
\tag{26}
\]
而目标曲率可准确写成
\[
q_s=3J_{\rho_s}(X)-2J_{F\rho_s}(FX)
-2[\mathsf C_{F^c\rho_s}(F^cX)-\mathsf C_{\rho_s}(X)].
\tag{27}
\]
这明确指出实际 Pauli 核该控制什么：不是让最大似然阈值消失，而是控制其非交换加权检验质量，以及 (26) 的精确差值相对于局部外部比较代价的累计效应。

**必须先取差再估计。** 固定 n=4 的两个合法 singlet 逻辑 qubit，取 |ψ_q⟩=√(1−q)|00⟩+√q|11⟩，τ_q=|ψ_q⟩⟨ψ_q|、β_q=τ_(q,1)⊗τ_(q,2)。即使真实通道的 Choi 谱隙固定正，
\[
\mathsf C_{\beta_q}(\tau_q-\beta_q)
\ge\frac{1/[q(1-q)]-4}{\ln2}\longrightarrow\infty.
\tag{28}
\]
环境单项以同一速度发散，而它们的差≤J_β≤3/ln2。所有固定阶裸 commutator 范数反而趋零。沿整条路径亦有
\[
\int_0^1(1-s)\mathsf C_{\rho_s}(X)ds
=-\log_2[q(1-q)]-2h_2(q)\to\infty,
\]
\[
0\le\int_0^1(1-s)(\mathsf C_E-\mathsf C_A)ds
=D(\tau_q\|\beta_q)-D(F^c\tau_q\|F^c\beta_q)
\le2h_2(q)\to0.
\tag{29}
\]
所以分别对两个模修正取绝对值、或者用有限阶无权 commutator 范数代替它们，都会丢掉真实消去。附录 B/C 给逐步推导。

## 7. 真实加权相干确实带来严格检验损失，但目前系数仍指数弱

对单块 Hermitian H=H_+−H_-，令 a_±=Tr H_±，定义环境检验损失
\[
L_E(H)=\operatorname{Tr}H_+-\operatorname{Tr}[K^c(H)]_+.
\]
本轮从 (21) 中的最优 M、C−M 两个正算子，逐项用 Schatten Cauchy–Schwarz 得到
\[
\boxed{L_E(H)\ge
\frac{\|(I_B\otimes\sqrt{H_+})C_n(I_B\otimes\sqrt{H_-})\|_1^2}{a_++a_-}.}
\tag{30}
\]
若 H 的正负本征值是 h_i^+、h_j^-，其中 Hilbert–Schmidt 质量准确等于
\[
\sum_{i\in+,j\in-}h_i^+h_j^-\|K(|i\rangle\langle j|)\|_2^2
=2^{-n}\sum_{i,j,Q}h_i^+h_j^-\lambda_p^{2|Q|}
|\langle j|V_n^\dagger QV_n|i\rangle|^2,
\quad\lambda_p=1-4p/3.
\tag{31}
\]
这保留了全部实际权重，而不是只用最小本征值。一般粗界为 λ_p^(2n)。完整 singlet 进一步给 Klein 四元群轨道改进：全局 I、X^⊗n、Y^⊗n、Z^⊗n 在 singlet 上均为 scalar；Pauli 系数模沿四元素轨道相等，每轨道四个 weight 总和 3n。凸性给
\[
\|\mathcal N_p^{\otimes n}(A)\|_2^2
\ge\lambda_p^{3n/2}\|A\|_2^2
\quad\text{对所有 singlet-supported }A.
\tag{32}
\]
这一标量子问题还可完全求到最优。准确地说，
\[
\inf_{0\ne A=\Pi_0A\Pi_0}
\frac{\|\mathcal N_p^{\otimes n}(A)\|_2^2}{\|A\|_2^2}
=\kappa_n(\lambda_p),\qquad
\kappa_n(\lambda)=
\begin{cases}
(1+3\lambda^4)/4,&n=2,\\
\lambda^{6k},&n=4k,\ k\ge1,\\
\lambda^{6k+2}(3+\lambda^4)/4,&n=4k+2,\ k\ge1.
\end{cases}
\tag{32a}
\]
下界只用 Pauli 轨道及四个字母 counts 必须同奇偶：固定 parity 后，凸性迫使最小 counts 尽量平衡。上界由四-spin 逻辑 Y（只有 weight 3）和六-spin 实对称 witness 达到，再作合法 singlet tensor product。六-spin witness 的存在性来自 real-symmetric logical operator 维数 15，而 I 与两体算子的 span 至多 10；主控还独立构造了整数 witness，精确认证其 norm²=192、未归一化 Pauli 系数平方质量为 weight 4 上 9216、weight 6 上 3072，其余严格为零。故六-spin 缩率确为 (3λ⁸+λ¹²)/4，不依赖任何 p 数值测试。完整证明见附录 C 的 §2c，精确 witness 见复现包。

于是 (30) 的纯标量后果可加强成 κ_n(λ_p)a_+a_-/(a_++a_-)。这里已求到最优的是**所有 singlet-supported operator 的 HS 常数**；没有声称 (30) 中其他 Cauchy 松弛、testing penalty、BKM 或 G 的最优性。该常数仍随 n 指数变弱，统一压成这个标量的路线本身不能导出最终的次线性 G 支付。严格损失系数不声称适用于任意 untouched memory，因为记忆可独自保留信息。

对两块应用时物理长度是 2n，不能误把指数仍记成单块 n。下一步若用 (30)，应保留精确 trace norm 和同一正负似然子空间，先检查该 Cauchy 松弛的饱和性；不能假定将标量系数改好就自动 tight。

## 8. 可独立复用的辅助定理：完整输入的精确恢复概率是指数小的

定义环境上 CP、trace-nonincreasing 成功操作的最优输入无关精确恢复概率
\[
\alpha_*(K)=\max\{\alpha:\exists\mathcal L,
\ \mathcal L K^c=\alpha\operatorname{id}_A\}.
\tag{33}
\]
由复合信道 Choi 秩一，所有复合 Kraus 必须为 c_(ℓb)I。利用 C_n>0 可完全参数化所有恢复 instrument，得到相等的 primal/dual：
\[
\boxed{\alpha_*(K)=\max_{G\ge0,\,G\otimes I_A\le C_n}\operatorname{Tr}G
=\min_{Y\ge0,\,\operatorname{Tr}_A Y\ge I_B}\operatorname{Tr}C_nY.}
\tag{34}
\]
两个 SDP 都严格可行，所以强对偶成立。primal 和 dual 的 tensor product 可行性共同证明 α_* 乘法性；限制到合法输入子空间只会增加该最优概率。

完整 all-n 表示块中的精确 α_* 见附录 C。K_4 的六个真实 Pauli Gram 模式则有 exact rational/√3 全矩阵证书，给出全参数公式
\[
\alpha_*(K_{4,p})=\frac{8p^2(16p^2-72p+63)}{81},\quad0<p<1/4.
\tag{35}
\]
这是精确 SDP 最优值；附录的 primal、dual 同值，而非一次数值拟合。K_4 在这里用于得到 all-n 的合法子空间限制，不作为最终 G 问题的低阶替代。把完整 singlet 限制到 K_4 的 floor(n/4) 个真实乘积块，余下至多一个固定 pair singlet，可得
\[
\boxed{(4p/3)^n\le\alpha_*(K_{n,p})
\le\left[\frac{8p^2(16p^2-72p+63)}{81}\right]^{\lfloor n/4\rfloor}.}
\tag{36}
\]
方括号在本区间小于 23/81。因此“最大似然阈值精确保留”和“完整输入可恢复的成功质量”是截然不同的量；后者最优也指数小。它排除常数/逆多项式成功率的完整精确恢复捷径，不排除状态依赖或近似恢复，也不直接给 G 上界。

## 9. 外部比较代价可以合法传输，但不能用 stationarity 消掉

**同一固定物理信道的真准备分解。** 若 β=∑q_jσ_j，设 χ_A、χ_B、χ_E 为各处 Holevo 信息，则直接展开三个熵给
\[
\sum_jq_j\delta_K(\sigma_j)=\delta_K(\beta)+2\chi_B-2\chi_E-\chi_A,
\quad
\delta_K(\beta)-3\chi_A\le\sum_jq_j\delta_K(\sigma_j)
\le\delta_K(\beta)+\chi_A.
\tag{37}
\]
对联合净得分 g(τ)=t_F(τ)−2a_n，更应先保留符号：
\[
g(\tau)=\sum_jq_jg(\sigma_j)
+2\chi_{B_1B_2}-2\chi_{E_1E_2}-\chi_{A_1A_2}
\le\max_jg(\sigma_j)+H(J).
\tag{38}
\]
整棵真准备树只付一次叶标签 I(J:A)，不是每层重复付。这里输入 ensemble 平均必须确实等于原 τ；改变 residual channel 的 bath 分支不能替代它。

**一个可计算的合法改善步骤。** 写
\[
M_{K,\beta}=\log_2\beta+2K^{c\dagger}\log_2K^c\beta
-2K^\dagger\log_2K\beta,
\quad \beta^+=\frac{2^{\log_2\beta+M_{K,\beta}}}{\operatorname{Tr}2^{\log_2\beta+M_{K,\beta}}}.
\]
相对熵余项恒等式和 Gibbs 变分给
\[
0\le D(\beta\|\beta^+)\le t_K(\beta^+)-t_K(\beta)\le\delta_K(\beta).
\tag{39}
\]
多步改善可 telescoping，由真实 δ 支付。它不保证全局收敛。

**实际模型中的严格障碍。** 全 singlet 上 S_n 的输入表示不可约，K 协变，所以 ω_n=I/d_n 满足
\[
M_{K,\omega_n}=t_K(\omega_n)I,\qquad\omega_n^+=\omega_n.
\tag{40}
\]
任何确定性 S_n-equivariant 更新也固定 ω_n。但用真实 EA 信息上界 n[2−H_4(p)]，H_4(p)=h₂(p)+p log₂3，得到
\[
\delta_K(\omega_n)\ge[2H_4(p)-1]n
-3\log_2(n+1)-3\log_2(n/2+1).
\tag{41}
\]
特别对 p∈[1/8,1/4)、所有偶数 n≥128，δ_K(ω_n)>n/8，常数由精确整数不等式认证。一阶步骤的可见预算为零，真实外部改善却线性大。

结合 (37)：若从此根态真准备出平均 o(n)-regret 的支，必有 χ_A=Ω(n)。因此先付 O(log n) 条件化代价、再宣称所有局部支近最优的路线被实际模型排除。没有排除的是：保留 δ，从整段有符号测试面积直接证明支付。

## 10. 即使 rate-near-optimal，单点曲率仍不受多项式控制

四路审查构造了实际 singlet 家族，其起点 q_0 指数大，而净积分收益严格负；进一步可加极小完整白噪声，使输入在完整 A_n⊗A_n 上严格 full rank，现象不变。

更关键的是，结合继承的长度 reduction 0≤a_k−a_(k−2)≤32，可以将尖峰嵌入近最优大块。取 m=floor(√n/2)、N=n−4m，在两个 N-spin 块各置一个 a_N 的最优态，再加入 m 个合法四-spin 模块。附录 E 证明
\[
\boxed{\delta_1+\delta_2\le128m+6m h_2(q)=O(\sqrt n),
\qquad q_0\ge\frac{2^m-1-1/8}{\ln2}.}
\tag{42}
\]
这里 q 是显式的指数小混合概率，q_0 是路径曲率；二者不混同。于是边缘每比特 deficit 趋零，曲率仍超过任意多项式。用已继承的定性 G_n=o(n)，该联合输入也可置于 joint o(n)-near-optimal 范围。

这没有反驳整段 deficit-paid 不等式，也没有反驳 exact optimizer 或 constant-deficit 下可能成立的更强定理。它严格说明：只加上“近最优”三个字，仍不能把积分问题替换成逐点 Hessian 小界。构造、所有常数及负净收益的单独证明见附录 E；块间可分性本身不被当作负 coherent information 的理由。

## 11. 最终缺口已压成一个可验收的小命题，但尚未证明

可以只研究全局平坦态 π=P/rank P，其中 P 是 A_n⊗A_n 上任意非零投影，不假设其边缘平坦。取 Γ_n=n^c。一个足够的核心命题是
\[
\boxed{\mathcal B_{n,n^c}(\pi)
\le\delta_K(\pi_1)+\delta_K(\pi_2)+h_n^{\rm flat},
\quad\forall P,\ p\in I.}
\tag{43}
\]
若证得 h_n^flat≥0 的显式可求和次线性预算，则所有输入都能闭合。具体地，将任意 τ 的谱截出总质量≤n^(−2) 的低谱支，其余按比例 1+n^(−2) 分壳，至多 3n³ 个壳。用 (38) 的一次标签价格，分支近似平坦态的 trace distance≤n^(−2)，再用维数明确的 entropy continuity，得到
\[
G_n\le(h_n^{\rm flat})_++A\log_2n+B+\frac{16}{n}
+5g_2(n^{-2})+\frac3{2\ln2\,n^c},
\quad A=3(1+c),\quad B=2+3/\ln2,
\tag{44}
\]
其中 g₂(x)=(1+x)log₂(1+x)−x log₂x。除 h 项之外的 dyadic 尾全部不超过
\[
\frac{A(\log_2n+1)+B}{n}+\frac{32}{3n^2}
+\frac{40(\log_2n+1)}{7n^3}+\frac{40}{49n^3}
+\frac{3n^{-1-c}}{4\ln2(1-2^{-1-c})}.
\tag{45}
\]
这条 all-input 转移及误差已经证明；(43) 才是尚未证明的物理桥梁。整体谱平坦化的思想此前已有，本轮接通的是保留真实 δ 与有限 signed band 的明确版本，不能把它算成主 G bound 已成。

例如若未来得到 h_n^flat≤C_I n^(1−η)，η>0，则 h 部分尾为 C_I n^(−η)/[2(1−2^(−η))]。加上 (45) 和继承的 T_f，就给出 R_→ 的有效上下夹逼。得到任意精度 tight 夹逼并不自动给出简单的闭式容量函数。

稍弱命题也足够：若 (43) 的 δsum 系数为 1+ε_n，因 δsum≤8n，只要 ε_n 与 h_n/n 有显式的 dyadic 可求和包络，仍可完成最终转移。

## 12. 研究路线的实际调整与下一轮验收

下一轮应集中在 (43) 的**整带加权支付**。真实可攻击的两个接口是 (21) 的联合检验锥，以及 (26) 中先消去后的模修正差值；(30) 是一种可核验的下界，是否丢掉过多结构必须先审查。它们都要与合法的外部局部比较连接，不能只停留在谱表示精确或 raw 面积变小。

| 角色 | 集中任务 | 最小可验收交付 |
|---|---|---|
| A：整带消去 | 比较 exact Helstrom 检验损失与模修正差值，先保持共同根和符号 | 真正降低 (43) 右侧剩余量的积分估计，或严格的松弛间隙反例 |
| B：真实加权核 | 对 (22)、(30) 的同一正负似然子空间求共同权重约束 | 超出指数最坏系数的状态依赖整带预算，保全部重数与 p 区间 |
| C：外部比较 | 构造同一物理 K 下有限谱跳跃/非局部变分比较，支付整段正剩余 | 可 telescoping 的合法改善证书，初始预算由 δ 控制；不能以 stationarity 替代 |
| D：对抗审查 | 攻击 exact/near-optimal/full-rank/high-rank 与极薄路径层 | 独立反例或严格证书，尤其检查先后消去、参数一致性与状态筛选是否合法 |

主控不把“又得到一个恒等式”作为 G 尾的数值推进。验收应写清：哪部分 h_n 被实际降低，改善是有限块、全 n，还是仅在声明的输入子类成立；若限制输入，需证明被排除部分不可能提高原联合优化。

已经停止作为普适主桥梁的路线包括：无条件抹掉高 D_max；以 RLD/maximal f 代替普通 D/BKM 的物理损失；逐项控制会发散的两个模修正；只凭 rate-near-optimality 推逐点曲率界；用一阶或低信息正规化消除全部外部 regret。它们各有本轮实际模型中的明确障碍。

## 13. 文献范围与验证结果

本轮原文涉及：量子二元假设检验和积分 f-divergence、非交换条件期望的近似张量化、operator perspective/reversibility、量子 Fisher 几何、probabilistic QEC、非凸 Gibbs/Bregman 更新、低度多项式与 projective tensor norm 的强 converse 方法。相关定理只在各自假设下使用。

Frenkel (2208.12194) 与 Hirche–Tomamichel (2306.12343) 的积分公式是本轮主要可直接使用的外部定理。Hiai–Mosonyi (1604.03089)、Matsumoto (1311.4722) 及 Gao 等 (2302.02341) 解释 maximal/RLD 等号与普通可恢复性的区别。Bardet–Capel–Rouzé (2001.07981) 的 approximate tensorization 需要实际 conditional expectations 及其常数，不能自动套在 signed K/K^c 上。Kukulski–Pawela–Puchała (2206.05232) 是概率纠错的一般背景，(34)–(36) 在本文模型中另有直接证明。

还阅读了 2026 年关于 strong converse、对称编码 threshold 和 exact-arithmetic positivity 的预印本。强 converse 的门槛仍然是 regularized capacity；一个外部容量上界 U 若不等于 Q，只给不一定趋零的尾证书，不能自动成为我们需要的收敛模。本文不把这些新预印本的大定理当成本轮独立证明，也不以未经复核的最新数值改变任何最终结论。

四组验证脚本均已由主控重新运行，通过。分类如下：

| 验证 | 性质与结果 |
|---|---|
| K_4 Gram | exact rational/√3 矩阵重构；全部六投影、逐 weight 重构、primal/dual 同值、区间符号证书通过 |
| 全 n 尖峰常数 | exact rational/integer 不等式与解析证明；不是有限 n 外推 |
| 最优 singlet HS 系数 | 全 n Pauli orbit 证明；四-spin exact certificate 及主控独立六-spin 全整数 witness |
| 解析恒等式的矩阵诊断 | soft/BKM 残差约 4×10^(−15)，soft/testing 约 2×10^(−9)，χ² 约 10^(−9) |
| Gibbs 与对称冻结 | 数值恒等式通过；对称固定与线性 deficit 的定理另由解析及整数证明支撑 |
| 容量数值 | 本轮没有新的经过全局优化认证的容量数值区间 |

浮点残差只用于发现公式或实现错误，不提升为全 n 证明或全局优化证书。同一模型的多 agent 交叉检查不等于同行评议。

## 14. 阅读与复现

附录 A 是中文完整有限检验带推导；附录 B–E 分别是四路完整技术证明。脚本、证书 JSON、原始文献索引和冻结目标随复现包提供。为避免把外部论文全文当作交付内容，复现包只保留原文链接及用途，不打包下载的外部 PDF。

至此本轮能严格交付的结论是：端点、无限阈值、任意谱与外部准备接口的多项技术缺口已经闭合；最终未闭合处集中在 (43) 对真实共同加权核的整带支付。证明了这条桥梁，后面的 all-input、dyadic 和融合转移已具有明确误差；没有这条桥梁，现有结构仍不能输出 tight m/n。


---

## 附录 A：中文完整有限检验带推导

2026-10-23。以下是有限维、全块长的严格定位结果，不是已经证明的 G 尾界。对外使用前须与四路证明和证书合并检查。所有信息量以 bit 为单位，`ln` 是自然对数。

### 1. 固定目标与支撑

令 n 为偶数，A=M_(n,0) 是完整 n-spin singlet，d=d_n=binom(n,n/2)/(n/2+1)。固定真实信道 K=K_(n,p)，完整互补信道 K^c，F=K⊗K。

\[
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho),\qquad
a_n=\max_\rho t_K(\rho),\qquad
G_n=\max_\tau t_F(\tau)-2a_n.
\tag{R25.1}
\]

对任意联合输入 τ，令 τ_i 为边缘，β=τ_1⊗τ_2，δ_i=a_n−t_K(τ_i)。设 A 作为下标表示恒等信道，B 表示 F，E 表示完整 F^c，定义 τ_Z=M_Zτ、β_Z=M_Zβ。则

\[
\Xi(\tau)=D(\tau_A\|\beta_A)+2D(\tau_E\|\beta_E)-2D(\tau_B\|\beta_B),
\qquad G_n=\max_\tau[\Xi(\tau)-\delta_1-\delta_2].
\tag{R25.2}
\]

这是此前净增益恒等式的相对熵写法。确切地说，D(τ_Z||β_Z)=I(Z_1:Z_2)，因为每个边缘通道仍是同一真实 K 或 K^c。展开三个互信息即得 t_F(τ)−t_K(τ_1)−t_K(τ_2)。

支撑没有额外假设：若 P 投到 ker τ_1，则 Tr[(P⊗I)τ]=0，τ≥0 推出 (P⊗I)τ=0。因此 supp τ⊆supp τ_1⊗supp τ_2=supp β。有限维中存在有限常数 c_τ 使 τ≤c_τβ，通道正性进一步给 τ_Z≤c_τβ_Z。所以各个正向 D 都有限。不会要求 τ、τ_i 的最小非零特征值统一远离零。

### 2. 引入已有的量子二元检验积分定理

对归一化态 ρ、σ 和 γ≥1，定义

\[
E_\gamma(\rho\|\sigma)=\operatorname{Tr}(\rho-\gamma\sigma)_+
=\max_{0\le Q\le I}\operatorname{Tr}Q(\rho-\gamma\sigma).
\tag{R25.3}
\]

这是 Neyman–Pearson 二元检验的加权成功差。若 M 是 CPTP，M^† 把 effect 映为 effect，所以

\[
0\le E_\gamma(M\rho\|M\sigma)\le E_\gamma(\rho\|\sigma)\le1.
\tag{R25.4}
\]

使用 Frenkel 的积分定理及 Hirche–Tomamichel 的变量替换（2306.12343, Corollary 2.3），准确的 bit 规范是

\[
D(\rho\|\sigma)=\frac1{\ln2}\int_1^\infty
\left[\frac{E_\gamma(\rho\|\sigma)}\gamma
+\frac{E_\gamma(\sigma\|\rho)}{\gamma^2}\right]d\gamma.
\tag{R25.5}
\]

此为引用的已有定理，不声称本轮原创。其量子内容不能由把 log 当作标量函数逐项换元得到。引用的支撑假设已在第 1 节逐一验证。由 Frenkel 形式
\(\int_{\mathbb R}\operatorname{Tr}[(1-t)\rho+t\sigma]_-/(|t|(t-1)^2)\,dt\)，区间 [0,1] 的被积函数为零；在 t>1 上代 γ=t/(t−1)，在 t<0 上代 γ=(t−1)/t，分别得到正向权重 1/γ 与反向权重 1/γ²。自然单位再除 ln2 即为上式。

定义同一对物理输入上的有符号曲线

\[
H_\gamma(\tau)=E_\gamma(\tau_A\|\beta_A)
+2E_\gamma(\tau_E\|\beta_E)-2E_\gamma(\tau_B\|\beta_B),
\tag{R25.6}
\]

以及交换 τ_Z、β_Z 的 H_γ^rev。每一项的参考都是同一 β 的通道像，不允许独立选择环境参考。由 (R25.4)，

\[
-E_\gamma(\tau\|\beta)\le H_\gamma\le3E_\gamma(\tau\|\beta),
\qquad |H_\gamma|\le3E_\gamma(\tau\|\beta).
\tag{R25.7}
\]

反向曲线有完全相同的估计。由 (R25.5) 得到精确的有符号检验面积表达：

\[
\Xi(\tau)=\frac1{\ln2}\int_1^\infty
\left[\frac{H_\gamma(\tau)}\gamma
+\frac{H_\gamma^{\rm rev}(\tau)}{\gamma^2}\right]d\gamma.
\tag{R25.8}
\]

### 3. 无谱隙的秩预算

令 r_i=rank τ_i，r=r_1r_2。下面给出极高阈值质量的一致控制。定义自然单位 BKM 二次型

\[
g_\beta(X)=\int_0^\infty\operatorname{Tr}
X(\beta+uI)^{-1}X(\beta+uI)^{-1}du,\qquad X=\tau-\beta.
\tag{R25.9}
\]

在 β 的本征基中，系数为 c(a,b)=(ln a−ln b)/(a−b)，对 a=b 取 1/a。对 a,b>0，

\[
c(a,b)\le\frac1{\sqrt{ab}}.
\tag{R25.10}
\]

证明：令 a/b=e^(2v)，则 c(a,b)√(ab)=v/sinh(v)≤1，v=0 取极限。故

\[
g_\beta(X)\le\operatorname{Tr}(\beta^{-1/4}X\beta^{-1/4})^2
=\operatorname{Tr}(\beta^{-1/4}\tau\beta^{-1/4})^2-1.
\tag{R25.11}
\]

等号后的交叉项为 Tr τ=1，最后一项为 Tr β=1。令 Y=β^(−1/4)τβ^(−1/4)≥0，则 Tr Y²≤(Tr Y)²。若 λ_i、μ_j 是两个边缘的非零本征值，p_ij=⟨ij|τ|ij⟩，则其行列和分别是 λ_i、μ_j，Cauchy–Schwarz 给出

\[
\operatorname{Tr}Y=\sum_{ij}\frac{p_{ij}}{\sqrt{\lambda_i\mu_j}}
\le\sqrt{\left(\sum_{ij}\frac{p_{ij}}{\lambda_i}\right)
\left(\sum_{ij}\frac{p_{ij}}{\mu_j}\right)}=\sqrt{r_1r_2}.
\tag{R25.12}
\]

因此全量子、无需谱隙地有

\[
g_\beta(X)\le r_1r_2-1\le d^2-1.
\tag{R25.13}
\]

对于相等边缘秩 r_1=r_2=k 的最大纠缠纯态与 β=I/k²，(R25.13) 达到 k²−1。因此这个普适曲率起点预算的最坏维数阶不能直接改善为多项式于 log d。

Hirche–Tomamichel 的 BKM χ² 积分公式（2306.12343, Eq. 1.7 与 α=2 的定义）在此给出

\[
g_\beta(X)=2\int_1^\infty
\left[E_\gamma(\tau\|\beta)+\gamma^{-3}E_\gamma(\beta\|\tau)\right]d\gamma.
\tag{R25.14}
\]

这里 g_β(τ)=g_β(X)+1，故与原文减 1 的规范一致。对任意通道 M、Λ≥1，结合检验 DPI 及非负性，

\[
\frac1{\ln2}\int_\Lambda^\infty
\frac{E_\gamma(M\tau\|M\beta)}\gamma d\gamma
\le\frac{r_1r_2-1}{2\Lambda\ln2}.
\tag{R25.15}
\]

### 4. 有限检验带定位定理

取 Γ≥1，Λ=Γd²，定义

\[
\mathcal B_{n,\Gamma}(\tau)
=\frac1{\ln2}\int_\Gamma^{\Gamma d^2}
\frac{H_\gamma(\tau)}\gamma d\gamma.
\tag{R25.16}
\]

则对所有合法 τ、所有真实 p，同时有

\[
\boxed{|\Xi(\tau)-\mathcal B_{n,\Gamma}(\tau)|
\le C_{n,\Gamma}:=3\log_2\Gamma+\frac3{\ln2}
+\frac{3(d^2-1)}{2\Gamma d^2\ln2}.}
\tag{R25.17}
\]

证明分三项，均不要求满秩输入：(i) 低正向阈值的绝对积分≤3 log₂Γ，由 (R25.7) 及 E≤1；(ii) 全部反向积分≤3/ln2，因为 ∫₁∞γ^(−2)dγ=1；(iii) 正向 γ>Λ 的绝对积分≤3(d²−1)/(2Λln2)，由 (R25.7)、(R25.15)。相加即得。

令

\[
Z_{n,\Gamma}=\max_\tau[\mathcal B_{n,\Gamma}(\tau)-\delta_1-\delta_2],
\qquad \widehat Z_{n,\Gamma}=\max\{Z_{n,\Gamma},0\}.
\tag{R25.18}
\]

有限积分里的所有矩阵依赖 τ 连续，定义域紧，所以最大值存在。由 (R25.2)、(R25.17)，

\[
|G_n-Z_{n,\Gamma}|\le C_{n,\Gamma},\qquad
|G_n-\widehat Z_{n,\Gamma}|\le C_{n,\Gamma}.
\tag{R25.19}
\]

第二式还用了 G_n≥0。事实上这里 Z_(n,Γ) 自动非负：取任意精确 a_n 优化态 α 并令 τ=α⊗α，所有测试量和两个 deficits 都为零。所以正部记号可以完全省略，后文的 Zhat 等于 Z。它使下一步的具体命题变成

\[
\boxed{\mathcal B_{n,n^c}(\tau)\le\delta_1+\delta_2+h_n
\quad\text{对所有合法 }\tau,\ p\in I.}
\tag{R25.20}
\]

这与此前 G 上界相差一个已显式可求和的 O(log n) 成本；但 (R25.20) 本身尚未证明。

### 5. 对实际 dyadic 尾的精确影响

令 c>0 固定，Γ_N=N^c。把 (R25.19) 应用于 N=2^j n，并求和，则

\[
\left|T_G(n,p)-\sum_{j\ge0}
\frac{\widehat Z_{2^jn,(2^jn)^c}(p)}{2^{j+1}n}\right|
\le\frac{3c(\log_2n+1)+3/\ln2}{n}
+\frac{3n^{-1-c}}{4\ln2(1-2^{-1-c})}.
\tag{R25.21}
\]

证明使用 ∑2^(−j−1)=1，∑j2^(−j−1)=1，以及几何级数 ∑2^(−j(1+c)−1)=1/[2(1−2^(−1−c))]。因此本轮定位误差本身不会成为 tight 渐进率的瓶颈。

如果未来证得 (R25.20) 且 h_n≥0，则 (R25.21) 的右侧再加 ∑h_(2^jn)/(2^(j+1)n) 即为真正有效的 T_G 上界。例如 h_n=C_I n^(1−η)，η>0 时，这一新项为 C_I n^(−η)/[2(1−2^(−η))]。

只有“h_n/n→0”而没有显式加权尾控制，不足以交付我们需要的可计算收敛模。不得把 (R25.21) 中的未知 Z 当作已经算出的 h。

### 6. 连续信息密度坐标：精确换元，不是物理 CV 近似

令 x=(log₂γ)/n，则 (R25.16) 精确变为

\[
\frac{\mathcal B_{n,n^c}(\tau)}n
=\int_{c\log_2n/n}^{(c\log_2n+2\log_2d_n)/n}
H_{2^{nx}}(\tau)\,dx.
\tag{R25.22}
\]

由于 log₂d_n=n−(3/2)log₂n+O(1)，积分区间趋于 [0,2]。这给了一个有限区间上的 information-spectrum 响应曲线：待控制的是同一真实输入在指数阈值 γ=2^(nx) 下的联合可实现性，而不是低阶矩。这里只做了变量替换，没有假设 Gaussian、独立同分布逻辑输入或经典化，所以不能单凭 (R25.22) 宣称物理 CV 化已经闭合。

### 7. 真实 Pauli 核如何进入检验带

物理 Kraus 写作 A_P=√w_P P V_n，w_P=(1−p)^(n−|P|)(p/3)^|P|。令 D_B=2^n。固定输入与输出基，定义矩阵

\[
R_{P,(b,i)}=(A_P)_{bi},\qquad C_n=R^\dagger R
=\sum_Pw_P|\overline{PV_n}\rangle\!\rangle
\langle\!\langle\overline{PV_n}|.
\tag{R25.23}
\]

这是共轭 Choi 规范，避免对转置的含糊。逐项展开得

\[
K^c(H)=R(I_B\otimes H)R^\dagger,\qquad
\operatorname{Tr}_B C_n=I_A.
\tag{R25.24}
\]

Pauli 完备关系给 ∑_P|overline(PV)⟩⟩⟨⟨overline(PV)|=D_B I_(B A)。在 0<p<1/4，全部 w_P≥(p/3)^n，因此

\[
C_n\ge(2p/3)^n I_{BA}>0.
\tag{R25.25}
\]

R 可能为高矩形矩阵；把环境限制到其公共值域后，极分解 R=U C_n^(1/2)，其中 U 为等距嵌入。设 C_F 是 C_n⊗C_n 重排到 B₁B₂:A₁A₂ 的矩阵，h_γ=τ−γβ，则完整环境的检验量准确为

\[
\boxed{E_\gamma(\tau_E\|\beta_E)
=\operatorname{Tr}\left[C_F^{1/2}(I_{B_1B_2}\otimes h_\gamma)C_F^{1/2}\right]_+
=\max_{0\le M\le C_F}\operatorname{Tr}M(I_{B_1B_2}\otimes h_\gamma).}
\tag{R25.26}
\]

第二式由 effect Q 经 M=C_F^(1/2)QC_F^(1/2) 的一一对应得到。相应输入与 Bob 项分别是 Tr(h_γ)_+ 与 Tr[F(h_γ)]_+。因此所有真实权重、跨误差相干以及 singlet 的全部乘数都在 C_F 里保留。

可逆合同保持半正定序，所以

\[
K^c(\rho)\le\gamma K^c(\sigma)
\Longleftrightarrow\rho\le\gamma\sigma,
\qquad D_{\max}(K^c\rho\|K^c\sigma)=D_{\max}(\rho\|\sigma).
\tag{R25.27}
\]

这并不表示环境可以确定性无损恢复输入；合同逆一般不是保迹物理信道。它只说明“高似然阈值的存在”不会因真实 p>0 而消失。真正可能变小的是 (R25.26) 的加权检验质量，以及该质量相对于局部 δ 的净剩余。

### 8. 结论的严格范围

本文件已经闭合：全支撑安全的检验表达、两端阈值误差、有限高阈值带、到 dyadic T_G 的显式累计误差、实际完整环境的加权检验锥。

本文件没有闭合：(R25.20) 对实际 C_F 的统一支付不等式。没有从本轮这些定理导出新的容量数值、tight m/n 的最终值或已知最优容量上界的改善。局部高曲率、线性 raw 带面积、严格正的环境 Dmax 都不能单独作为对该支付不等式的反例。

已有路线中的条件树/表示论/CV 应以能否证明 (R25.20) 为验收标准；只重新精确表达 C_F，或只对没有 δ 的 raw 面积求界，不能算作这一缺口的解决。

### 参考文献

1. P. E. Frenkel, Integral formula for quantum relative entropy implies data processing inequality, Quantum 7, 1102 (2023), https://arxiv.org/abs/2208.12194 。用于量子积分定理。
2. C. Hirche and M. Tomamichel, Quantum Rényi and f-divergences from integral representations, Communications in Mathematical Physics (2024), https://arxiv.org/abs/2306.12343 。Corollary 2.3、Eq. 1.7 用于 hockey-stick 与 BKM χ² 的精确字典。
3. F. Hiai, M. Mosonyi and M. Tomamichel, Hockey stick f-divergences (2026 preprint), https://arxiv.org/abs/2607.08760 。补充二元检验、非归一化与算子代数扩展的文献背景；本文件的有限维推导不依赖其新扩展。
4. M. Berta, L. Lami and M. Tomamichel, Continuity of entropies via integral representations (2024/2025), https://arxiv.org/abs/2408.15226 。说明用同一检验积分处理量子熵而非先经典化的已知方法；不把其连续性界当作 (R25.20) 的证明。


---

## 附录 B：路径、精确 soft/hard 字典与积分证书

Date: 2026-10-23. All logarithms are base two; `ln` is natural logarithm.
This chapter proves localization and comparison theorems for the **actual**
complete-singlet channel. It does **not** prove an effective vanishing bound
on the gain tail. The soft-reference identity below is already implicit in
Rounds 22–23; the hard/soft kernel dictionary, the quantitative finite
testing band, and their connection to the product-root rank bound are the
present derivations. No claim of literature priority is made.

The product-root BKM bound in A25.3 was first communicated by agent D in
this round. A independently checked the proof below. A proposed its
conversion into an ultra-high testing cutoff; D independently checked the
noncommutative integral and the coefficient two. A25.4 was derived by A and
independently checked by D.

### A25.0. Definitions and scope

Let `n` be an even positive integer, let
\[
 d_n=\frac1{n/2+1}\binom n{n/2},\qquad A_n=\text{the complete physical singlet space},
\]
and let `V_n` embed `A_n` in `n` physical qubits. For
`p` in an arbitrary compact interval `I` contained in `(0,1/4)`, set
\[
 K=K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n},\qquad
 \mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\]
`K^c` is a complete true complementary channel. Write
\[
 t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho),\quad
 a_n=\max_\rho t_K(\rho),\quad b_n=\max_\tau t_{K\otimes K}(\tau),\quad G_n=b_n-2a_n.
\]
For a state `tau` on `A_n tensor A_n`, define
\[
 \beta=\tau_1\otimes\tau_2,\quad X=\tau-\beta,\quad
 \rho_s=(1-s)\beta+s\tau,\quad
 \delta_i=a_n-t_K(\tau_i).
\tag{A25.1}
\]
The three actual channels from this two-block input will be denoted
\[
 M_A=\mathrm{id},\qquad M_E=K^c\otimes K^c,\qquad M_B=K\otimes K.
\]
For any `M`, put `tau_M=M(tau)`, `beta_M=M(beta)`, and
`X_M=M(X)`. Since `beta` is a product of the marginals of `tau`,
`supp tau` is contained in `supp beta`. Every output support has the same
property. All logarithms and inverses are restricted to these supports.
No lower bound on a nonzero eigenvalue is assumed.

The exact target is
\[
 \Xi(\tau)=D(\tau\|\beta)+2D(\tau_E\|\beta_E)-2D(\tau_B\|\beta_B),\qquad
 G_n=\sup_\tau[\Xi(\tau)-\delta_1-\delta_2].
\tag{A25.2}
\]
Here each divergence is also the ordinary mutual information between the
two corresponding blocks. No new flags or measurements are given to Bob.

The BKM form in bits is
\[
 J_\omega(Y)=\frac1{\ln2}\int_0^\infty
 \operatorname{Tr}\{Y(\omega+u)^{-1}Y(\omega+u)^{-1}\}\,du.
\tag{A25.3}
\]
All universal statements below hold for arbitrary finite-dimensional
endpoints and arbitrary CPTP maps, not only this physical model. In
particular they hold for `id_C tensor M` for **every** quantum memory `C`,
with constants independent of `dim C`. The product-root rank bound uses
the specified two-block marginal product and is explicitly distinguished
from those universal statements.

### A25.1. Binary preparation controls the whole late part of the path

**Theorem A25.1.** For arbitrary states `beta,tau`, arbitrary CPTP `M`,
and `0<s<1`,
\[
 0\le J_{M\rho_s}(M(\tau-\beta))\le\frac1{\ln2\,s(1-s)}.
\tag{A25.4}
\]
The statement does not require `supp tau` contained in `supp beta`.

**Proof.** The classical preparation channel `P` sending the Bernoulli
distribution `(1-s,s)` to `(1-s)M(beta)+sM(tau)` is CPTP. Data processing
gives, for sufficiently small signed `h`,
\[
 D(M\rho_{s+h}\|M\rho_s)
 \le D((1-s-h,s+h)\|(1-s,s)).
\]
Both sides have zero first derivative at `h=0`. Their second derivatives
are respectively `J_(M rho_s)(MX)` and `1/[ln2 s(1-s)]`.
The interior support is the support of `M(beta)+M(tau)`, on which the
interior state is faithful. This proves (A25.4), including singular
endpoints and arbitrary retained memory. QED.

Metric data processing follows in exactly the same way by differentiating
relative-entropy data processing. Thus
\[
 0\le J_{M_E\rho_s}(X_E),J_{M_B\rho_s}(X_B)\le J_{\rho_s}(X).
\]
For
\[
 q_s=J_{\rho_s}(X)+2J_{\rho_{s,E}}(X_E)-2J_{\rho_{s,B}}(X_B),
\]
one obtains the **signed**, pointwise bounds
\[
 -J_{\rho_s}(X)\le q_s\le3J_{\rho_s}(X),\qquad |q_s|\le3J_{\rho_s}(X).
\tag{A25.5}
\]
Consequently for every `0<epsilon<1`,
\[
 \int_\epsilon^1(1-s)|q_s|\,ds
 \le3\log_2(1/\epsilon).
\tag{A25.6}
\]
In particular the last cap `[1-epsilon,1]` costs at most
`-3 log_2(1-epsilon)=O(epsilon)`, independent of `n` and quantum memory.
There is no uncontrolled endpoint at `s=1`.

**Conditional-memory version.** If an untouched memory `C` is included,
put `J_tilde_A=J_CA-J_C`, and similarly `J_tilde_B,J_tilde_E` using maps
which both retain `C`. Metric data processing gives
`0<=J_tilde_B,J_tilde_E<=J_tilde_A<=J_CA`.
The conditional score curvature is
`q_C=J_tilde_A+2J_tilde_E-2J_tilde_B`, so (A25.5)–(A25.6) hold with the
same constants. This does not assert that `CB` and `CE` are complementary
channels on `CA`, nor that a raw conditional cut penalty has a fixed sign.

### A25.2. The initial layer is exactly an old soft-reference remainder

For `supp tau` contained in `supp beta`, define
\[
 L_\epsilon(M)=\int_0^\epsilon(1-s)J_{M\rho_s}(X_M)\,ds.
\]
Taylor's formula for `D(M rho_s||M beta)`, whose first derivative at zero
is zero, gives
\[
\begin{aligned}
 L_\epsilon(M)
 &=D(M\rho_\epsilon\|M\beta)
 +(1-\epsilon)\operatorname{Tr}X_M
                [\log_2(M\rho_\epsilon)-\log_2(M\beta)]\\
 &=\operatorname{Tr}\tau_M[\log_2\rho_{\epsilon,M}-\log_2\beta_M]\\
 &=D(\tau_M\|\beta_M)-D(\tau_M\|\rho_{\epsilon,M}).
\end{aligned}
\tag{A25.7}
\]
The second line uses
`rho_epsilon+(1-epsilon)X=tau`. Hence
\[
 R_\epsilon(M):=\int_\epsilon^1(1-s)J_{M\rho_s}(X_M)\,ds
 =D(\tau_M\|\rho_{\epsilon,M})\le\log_2(1/\epsilon).
\tag{A25.8}
\]
One can justify Taylor's formula up to the possibly singular endpoint by
convexity and continuity: for the nonnegative convex function
`D(M rho_s||M beta)`, `(1-s)D'(s)` tends to zero, bounded above by
`D(M tau||M beta)-D(M rho_s||M beta)`. Alternatively (A25.7), first on
closed interior intervals, gives the same limit by (A25.8).

Set `L_epsilon^sgn=L_epsilon(A)+2L_epsilon(E)-2L_epsilon(B)`.
Because (A25.8) has the same input comparator and actual channels, DPI
gives
\[
 -\log_2(1/\epsilon)\le\Xi-L_\epsilon^{\rm sgn}
 \le3\log_2(1/\epsilon).
\tag{A25.9}
\]

For commuting endpoints, writing `lambda=tau/beta`, the initial layer is
the soft likelihood cutoff
\[
 L_\epsilon(M)=\mathbb E_{\tau_M}
       \log_2[(1-\epsilon)+\epsilon\lambda_M].
\tag{A25.10}
\]
For noncommuting endpoints, replacing the right side by a naive logarithm
of `beta^(-1/2) tau beta^(-1/2)` is generally invalid. A25.4 below gives the
correct operational cutoff without such a commutativity assumption.

There is also the exact identity
\[
 L_\epsilon(M)=\frac{D(\rho_{\epsilon,M}\|\beta_M)}\epsilon
 +\frac{1-\epsilon}{\epsilon}D(\beta_M\|\rho_{\epsilon,M}),
\tag{A25.11}
\]
so the second term lies between zero and `1/ln2`. In the physical
product-root path, the first divergence is the mutual information of the
weakly correlated state `rho_epsilon`, divided by its mixture weight.
This division is essential: small trace distance or small unamplified
mutual information does not make the initial layer small.

**Comparison with R22/R23, not a new gain bound.** R22 A22.54–57 already
used `beta_q=(1-q)(alpha tensor alpha)+q tau`, root domination and
`D(tau||beta_q)<=log(1/q)`. R23 C23.3–4 already proved the signed
relative-entropy remainder in the range `[-D,3D]`. Equations (A25.7)–9 are
that same support-safe soft-reference mechanism written along the
fixed-marginal chord. The comparator here is `tau_1 tensor tau_2`, so its
local deficits remain exactly the same along the path, but they need not
be zero. There is no stationarity or small-regret conclusion at
`rho_epsilon`. Calling (A25.9) an independent bound on `G_n` would repeat
the R22 circularity. Its legitimate use is to locate the unpaid quantity.

### A25.3. Product marginals control the very first layer without a gap

Let `r_i=rank tau_i`, `r=r_1 r_2`, and use the support product of these
marginals. The following sharp scale was first established by D this round.

**Theorem A25.3.**
\[
 J_\beta(X)\le\frac{r-1}{\ln2},\qquad
 J_{\rho_s}(X)\le\frac{J_\beta(X)}{1-s}.
\tag{A25.12}
\]
The first bound is attained by the uniformly maximally entangled state on
equal marginal ranks. It has no minimum-eigenvalue dependence.

**Proof of the first bound.** In an eigenbasis of `beta`, the logarithmic
mean inequality
\[
 \frac{\ln a-\ln b}{a-b}\le\frac1{\sqrt{ab}}
\]
implies
\[
 \ln2\,J_\beta(X)+1
 =\operatorname{Tr}\tau\,\mathcal T_\beta(\tau)
 \le\operatorname{Tr}(\beta^{-1/4}\tau\beta^{-1/4})^2,
\]
where `T_beta` is the Frechet derivative of the natural logarithm.
For the positive matrix `Y=beta^(-1/4) tau beta^(-1/4)`,
`Tr Y^2<=(Tr Y)^2`. Cauchy–Schwarz in the state `tau` gives
\[
 \operatorname{Tr}Y
 =\operatorname{Tr}\tau(\tau_1^{-1/2}\otimes\tau_2^{-1/2})
 \le\sqrt{\operatorname{Tr}\tau_1\tau_1^{-1}
                 \operatorname{Tr}\tau_2\tau_2^{-1}}
 =\sqrt{r_1r_2}.
\]
Combining proves the first assertion.

For the second assertion prepare a flagged state whose flag-zero branch
has probability `1-s` and state `beta+hX/(1-s)`, and whose flag-one branch
has probability `s` and state `tau`. Erasing the flag produces
`rho_s+hX`. Relative-entropy data processing relative to the flag state
with `h=0`, differentiated twice, yields
\[
 J_{\rho_s}(X)\le(1-s)J_\beta(X/(1-s))=J_\beta(X)/(1-s).
\]
No noncommutative inverse-order inequality is used. QED.

For `0<eta<1`, metric DPI and (A25.5) now show
\[
 -\frac{\eta(r-1)}{\ln2}\le
 \int_0^\eta(1-s)q_s\,ds
 \le\frac{3\eta(r-1)}{\ln2}.
\tag{A25.13}
\]
Choose `epsilon=1/(n^c+1)`, `eta=epsilon/d_n^2`, for a fixed `c>0`.
Combining (A25.6) and (A25.13) leaves only
\[
 \boxed{\frac1{d_n^2(n^c+1)}\le s\le\frac1{n^c+1}}
\tag{A25.14}
\]
with a possible extensive signed curvature contribution. The omitted
early contribution has magnitude at most `3/[(n^c+1)ln2]`; the late
contribution has magnitude at most `3 log_2(n^c+1)`. The interval has
length `2 log d_n=Theta(n)` in logarithmic mixture coordinates. This is
a localization, not a proof that its net excess above the deficits is small.

### A25.4. Exact quantum soft/hard cutoff dictionary

For states `u,v`, the hockey-stick testing function is
\[
 E_\gamma(u\|v)=\operatorname{Tr}(u-\gamma v)_+
 =\max_{0\le T\le I}\{\operatorname{Tr}Tu-\gamma\operatorname{Tr}Tv\},
 \qquad \gamma\ge1.
\tag{A25.15}
\]
It is the optimal binary-test tradeoff, is between zero and one, and
contracts under CPTP maps. The tests are mathematical witnesses, not a
new physical operation or free side information. Frenkel's representation,
in the form of Hirche–Tomamichel Eq. (1.6), reads
\[
 D(u\|v)=\frac1{\ln2}\int_1^\infty
 \left[\frac{E_\gamma(u\|v)}\gamma
             +\frac{E_\gamma(v\|u)}{\gamma^2}\right]d\gamma.
\tag{A25.16}
\]
This is valid for noncommuting quantum states.

Fix `Gamma>=1` and put `epsilon=1/(Gamma+1)`. Define
\[
 H_\Gamma(M)=\frac1{\ln2}\int_\Gamma^\infty
                 \frac{E_t(\tau_M\|\beta_M)}t\,dt.
\tag{A25.17}
\]
Applying (A25.16) to the two divergences in (A25.7) gives the exact identity
\[
\boxed{\begin{aligned}
 L_\epsilon(M)=\frac1{\ln2}\int_1^\infty\!\Bigg[
 &\frac{1-(1+t/\Gamma)^{-2}}t E_t(\tau_M\|\beta_M)\\
 &+\left(\frac1{t^2}-\frac{\Gamma^2}{(1+\Gamma t)^2}\right)
                  E_t(\beta_M\|\tau_M)\Bigg]dt.
\end{aligned}}
\tag{A25.18}
\]

**Change of variables, including both directions.** Before substitution,
the forward term of `D(tau||rho_epsilon)` vanishes for `gamma>=1/epsilon`.
For smaller gamma it is
\[
 E_\gamma(\tau\|\rho_\epsilon)
 =(1-\epsilon\gamma)
 E_{\gamma(1-\epsilon)/(1-\epsilon\gamma)}(\tau\|\beta).
\]
Set `t=gamma(1-epsilon)/(1-epsilon gamma)`. Then the forward integration
weight `d gamma (1-epsilon gamma)/gamma` becomes
\[
 \frac{(1-\epsilon)^2}{t(1-\epsilon+\epsilon t)^2}\,dt
 =\frac{(1+t/\Gamma)^{-2}}t\,dt.
\]
For the reverse term,
\[
 E_\gamma(\rho_\epsilon\|\tau)
 =(1-\epsilon)E_{(\gamma-\epsilon)/(1-\epsilon)}(\beta\|\tau).
\]
Set `t=(gamma-epsilon)/(1-epsilon)`. Its weight becomes
\[
 \frac{(1-\epsilon)^2}{[\epsilon+(1-\epsilon)t]^2}\,dt
 =\frac{\Gamma^2}{(1+\Gamma t)^2}\,dt.
\]
Subtracting from (A25.16) proves (A25.18).

**Dimension-free error.** Let
\[
 c_-=1-\frac1{2\ln2},\qquad c_+=1+\frac1{2\ln2}.
\]
Then, for every `M`,
\[
 \boxed{-c_-\le L_\epsilon(M)-H_\Gamma(M)\le c_+.}
\tag{A25.19}
\]
Indeed the negative contribution comes only from `t>=Gamma`, and its
absolute integral is at most
\[
 \frac1{\ln2}\int_1^\infty\frac{du}{u(1+u)^2}
 =\frac{\ln2-1/2}{\ln2}=c_-.
\]
The positive forward part on `[1,Gamma]` is bounded by
\[
 \frac{\ln2+1/2-\ln(1+1/\Gamma)-1/(\Gamma+1)}{\ln2}.
\]
The reverse kernel is nonnegative and has total mass
`1/(Gamma+1)`. Its contribution pays the last negative term and proves
the upper bound `c_+-log_2(1+1/Gamma)<=c_+`.

For the physical signed combination, define
`H_Gamma^sgn=H_Gamma(A)+2H_Gamma(E)-2H_Gamma(B)`. Then
\[
 -(5-1/(2\ln2))\le L_\epsilon^{\rm sgn}-H_\Gamma^{\rm sgn}
 \le5+1/(2\ln2)<6.
\tag{A25.20}
\]
Thus the BKM initial layer and the high forward quantum-test tail are
the **same physical obstruction up to fewer than six bits**, uniformly
over all ranks, all block lengths, all `p`, and arbitrary retained memory.
This is a precise dictionary, not a smallness theorem.

### A25.5. Product roots also remove the ultra-high likelihood tail

The noncommutative BKM chi-square identity of Hirche–Tomamichel,
Eq. (1.7), Section 2.6, says
\[
\begin{aligned}
 \chi^2_{\rm BKM}(\tau\|\beta)
 &:=\operatorname{Tr}\tau\mathcal T_\beta(\tau)-1
   =\ln2\,J_\beta(X)\\
 &=2\int_1^\infty
       [E_\gamma(\tau\|\beta)+\gamma^{-3}E_\gamma(\beta\|\tau)]\,d\gamma.
\end{aligned}
\tag{A25.21}
\]
The factor two in **both** integrands is from the second derivative of
`f(x)=x^2-1`. This is the integral/BKM chi-square, not the generally
different Petz Pearson divergence `Tr tau^2 beta^(-1)-1`.

From positivity, testing DPI, and A25.3, for every `Lambda>=1`,
\[
 \boxed{H_\Lambda(M)\le\frac{r_1r_2-1}{2\Lambda\ln2}.}
\tag{A25.22}
\]
This remains true when the max-relative entropy is arbitrarily large.
For example a two-Schmidt-coefficient pure state with one coefficient
tending to zero has unbounded `D_max(tau||tau_1 tensor tau_2)`; (A25.22)
does not need to exclude it.

Set `Lambda=Gamma d_n^2`. The actual signed ultra-tail obeys
\[
 -\frac{d_n^2-1}{2\Gamma d_n^2\ln2}
 \le H_\Lambda^{\rm sgn}
 \le\frac{3(d_n^2-1)}{2\Gamma d_n^2\ln2}.
\tag{A25.23}
\]
Hence all possible extensive obstruction lies in the **finite** testing
band `Gamma<=gamma<=Gamma d_n^2`, not at unbounded likelihood. The scale
matches the logarithmic mixture window (A25.14).

### A25.6. An equivalent banded master inequality with explicit tail error

For `Gamma>=1`, define the finite-band quantity
\[
 \mathcal H_\Gamma(\tau)=\frac1{\ln2}\int_\Gamma^{\Gamma d_n^2}
 \frac{E_\gamma(\tau\|\beta)+2E_\gamma(\tau_E\|\beta_E)
                       -2E_\gamma(\tau_B\|\beta_B)}\gamma\,d\gamma.
\tag{A25.24}
\]
Set
\[
 C_n(\Gamma)=\log_2\Gamma+\frac1{\ln2}
                    +\frac{d_n^2-1}{2\Gamma d_n^2\ln2}.
\tag{A25.25}
\]
Then
\[
 \boxed{-C_n(\Gamma)\le\Xi(\tau)-\mathcal H_\Gamma(\tau)
                                      \le3C_n(\Gamma).}
\tag{A25.26}
\]
To see this directly, the discarded positive divergence for each channel
is the sum of its low forward integral `[1,Gamma]`, entire reverse
integral, and ultra-high forward integral `(Gamma d_n^2,infinity)`.
It is nonnegative and contracts under the same physical channel, because
each hockey-stick function does. At input the three pieces are bounded by
`log_2 Gamma`, `1/ln2`, and `(d_n^2-1)/(2Gamma d_n^2 ln2)`.
The signed coefficients therefore put the total between minus the input
discarded quantity and three times it. This proof preserves the common
input root and the complete physical complement.

Let
\[
 B_n(\Gamma)=\sup_\tau[\mathcal H_\Gamma(\tau)-\delta_1-\delta_2].
\tag{A25.27}
\]
The supremum is attained: the finite-band testing objective and all
entropy scores are continuous on the compact state space, including its
rank boundary. Product local optimizers show `B_n(Gamma)>=0`. Equation
(A25.26) implies
\[
 \boxed{B_n(\Gamma)-C_n(\Gamma)\le G_n
                  \le B_n(\Gamma)+3C_n(\Gamma).}
\tag{A25.28}
\]
In particular choose the completely explicit `Gamma_n=n^c`, `c>0`.
The inherited dyadic gain tail differs from the banded tail by at most
\[
\boxed{
 \left|\sum_{j\ge0}\frac{G_{2^jn}-B_{2^jn}((2^jn)^c)}{2^{j+1}n}\right|
 \le\frac{3c(\log_2n+1)+3/\ln2}{n}
 +\frac{3}{4\ln2\,[1-2^{-c-1}]\,n^{c+1}}.
}
\tag{A25.29}
\]
The estimate follows from `sum 2^(-j-1)=sum j 2^(-j-1)=1` and the
geometric sum for `n^(-c-1)`; it is uniform over every compact `I` above.

The main open physical statement can therefore be written without
endpoint singularities or unknown limiting rates as
\[
 \mathcal H_{n^c}(\tau)
 \le(1+\varepsilon_n)(\delta_1+\delta_2)+h_n,
\tag{A25.30}
\]
with effective dyadically summable `epsilon_n` and `h_n/n`. This has not
been proved. A25.29 only transfers such a future bound to the original
gain tail. Universal testing DPI alone gives the range `[-E_A,3E_A]` and
does not pay the deficits. Actual weighted `K_n` information must enter
precisely in (A25.30).

### A25.7. Saturation and an actual-channel extensive-layer obstruction

**Universal binary saturation.** Orthogonal endpoints achieve equality
in (A25.4). They do not satisfy the physical product-marginal support
condition, so the next example is more relevant.

**Legal full-singlet saturation.** Let `tau=|Phi_d><Phi_d|` be maximally
entangled between two complete `A_n` spaces, `d=d_n`, and set `m=d^2`.
Then `beta=I/m`, and direct diagonalization gives
\[
 J_{\rho_s}(X)=\frac{m-1}{\ln2\,(1-s)[1+(m-1)s]},\quad
 L_\epsilon(A)=\log_2[1+(m-1)\epsilon].
\tag{A25.31}
\]
It attains `J_beta=(m-1)/ln2`. For polynomially small epsilon, the
initial input layer remains `2 log_2 d-O(log n)=Theta(n)`.
Moreover
\[
 E_\gamma(\tau\|\beta)=(1-\gamma/m)_+,\quad
 H_\Gamma(A)=\frac{\ln(m/\Gamma)-1+\Gamma/m}{\ln2}
 \quad(1\le\Gamma<m),
\tag{A25.32}
\]
and `H_Gamma(A)=0` for `Gamma>=m`. Thus the exponential likelihood range
cannot be replaced by only polynomial thresholds using rank information
alone.

**The signed initial layer can be extensive for the actual channel.**
Retain the same pure legal `tau`; write `omega=I/d_n` for its marginals.
For every pure input the channel score is zero, so
\[
 \Xi(\tau)=-2t_K(\omega),\qquad
 \Xi(\tau)-\delta_1-\delta_2=-2a_n\le0.
\tag{A25.33}
\]
Put `H_4(p)=h_2(p)+p log_2 3`. Each physical spin of every singlet input
has marginal `I/2`. The chain rule and local data processing yield
\[
\begin{aligned}
 I(R:B^n)&=\sum_i I(R:B_i|B_{<i})
 \le\sum_i I(RB_{<i}:B_i)\\
 &\le\sum_i I(RA_{\ne i}:B_i)=n[2-H_4(p)].
\end{aligned}
\tag{A25.34}
\]
The last reference before local processing purifies the maximally mixed
physical spin; its channel output is a Bell-diagonal state with
eigenvalues `1-p,p/3,p/3,p/3`. Since `t_K=2I(R:B)-3S(input)`,
\[
 \Xi(\tau)\ge6\log_2d_n-4n[2-H_4(p)]
 \ge[4H_4(p)-2]n-6\log_2[(n+1)(n/2+1)].
\tag{A25.35}
\]
For every `p in [1/8,1/4)`, `H_4(p)>11/16`: at `1/8` use
`7^7<2^20` and `9>8`, and then use monotonicity of `H_4`. Thus
\[
 L_\epsilon^{\rm sgn}(\tau)
 >\frac{3n}4-6\log_2[(n+1)(n/2+1)]-3\log_2(1/\epsilon).
\tag{A25.36}
\]
For `epsilon=1/(n^c+1)` the signed layer remains linear for all
sufficiently large even `n`, uniformly on that entire noise interval.
By (A25.26) the finite testing band is also extensive up to logarithmic
error. This is an obstruction **inside the actual physical family** to
proving an unbudgeted `L^sgn=o(n)` or `H=o(n)` for all inputs.
It is not a counterexample to the gain bound: the local deficits pay the
whole contribution exactly, as (A25.33) shows. Near-optimality and legal
external local reoptimization cannot be omitted from the desired bridge.

### A25.8. Fixed-input band certification uses only monotone test curves

For a fixed state `tau`, put `u=ln gamma`. Each
`e_M(u)=E_(exp u)(tau_M||beta_M)` is decreasing and lies in `[0,1]`.
Let `u_0<...<u_L` partition `[ln Gamma,ln Gamma+2ln d_n]`, with mesh at
most `h`. Rectangle sums bracket each integral with width at most `h`,
because the total variation of each `e_M` is at most one. For the signed
combination, use left rectangles for the positive terms and right
rectangles for the negative term to get an upper certificate; reverse
them for a lower certificate. The resulting bracket width is at most
\[
 \frac{5h}{\ln2}.
\tag{A25.37}
\]
Thus `O(log d_n / accuracy)=O(n/accuracy)` values of optimal binary-test
trace norms suffice to certify the **one-dimensional integration for a
specified input**, with no condition number or tail truncation assumption.
This does not make evaluating the exponentially large matrices or
optimizing over all inputs efficient, and it is not an effective gain
tail bound. It is a concrete independent-certificate interface.

### A25.9. What has and has not closed

* Closed: all-rank endpoint safety; dimension-free late-path variation;
  the exact quantum soft/hard likelihood dictionary; a rank-only
  ultra-high testing tail; a finite `Theta(n)` logarithmic likelihood
  band with explicit dyadic transfer error; an actual-channel obstruction
  to dropping local deficits; a certified fixed-input integration rule.
* Inherited and re-expressed, not newly closed: the soft-reference
  remainder and the Bregman/master equivalence from R22/R23.
* Still open: controlling the excess of the **actual** banded test area
  over `delta_1+delta_2` uniformly in `n` and `p`, by an explicit
  dyadically summable budget. None of the universal localization results
  uses the detailed Pauli weights strongly enough to prove it.
* No counterexample to the desired effective `T_G` tail or tight `m/n`
  conclusion is claimed.


---

## 附录 B.2：模修正必须先消去的独立审查

Date: 2026-10-23. This independently checks the new B/root modular
mechanism and gives a legal actual-channel obstruction to estimating its
positive components separately. It is not a counterexample to `G_n`.
All information quantities are in bits.

### 1. Independent check of the exact identity

For a faithful state `omega` on its support and a Hermitian tangent `Y`,
put
\[
 \mathsf R_\omega(Y)=\frac1{\ln2}\operatorname{Tr}Y\omega^{-1}Y,
 \qquad \mathsf C_\omega(Y)=\mathsf R_\omega(Y)-J_\omega(Y).
\]
Writing `R_u=(omega+uI)^(-1)`, direct trace expansion gives
\[
 \|[R_u,Y]\|_2^2
 =2\operatorname{Tr}Y^2R_u^2-2\operatorname{Tr}YR_uYR_u.
\]
Since `integral_0^infty R_u^2 du=omega^(-1)`,
\[
 \boxed{\mathsf C_\omega(Y)=\frac1{2\ln2}
         \int_0^\infty\|[(\omega+uI)^{-1},Y]\|_2^2\,du.}
\tag{MA.1}
\]
This fixes the factor `1/2` and the `ln2` normalization. In particular
`C=0` if and only if `[omega,Y]=0`; zero raw coherence alone is a very
special spectral statement, not an estimate on a near-singular family.

For the actual positive-Pauli-weight channel, write its minimal complete
complement as
\[
 K^c(\rho)=T^\dagger(I_B\otimes\rho)T,
 \qquad \operatorname{Tr}_BTT^\dagger=I_A.
\tag{MA.2}
\]
Its full Choi rank makes `T` invertible; on an input support face it is
injective on `B tensor support`. Inserting the inverse into the quadratic
form gives
\[
\begin{aligned}
 \ln2\,\mathsf R_{K^c\omega}(K^cY)
 &=\operatorname{Tr}T^\dagger(I\otimes Y\omega^{-1}Y)T\\
 &=\operatorname{Tr}Y\omega^{-1}Y.
\end{aligned}
\tag{MA.3}
\]
The same computation with `I_C tensor T` preserves arbitrary untouched
quantum memory, with no dimension-dependent constant. B's stronger
maximal-perspective preservation theorem implies this equality as well.
Subtracting BKM data processing proves
\[
 \boxed{J_\omega(Y)-J_{K^c\omega}(K^cY)
 =\mathsf C_{K^c\omega}(K^cY)-\mathsf C_\omega(Y)\ge0.}
\tag{MA.4}
\]
Thus the root/B identity and the complete-memory claim are correct.

### 2. A full-rank-root actual-domain stress test

Fix the genuine physical block length `n=4`; its complete singlet has
dimension two. Choose any orthonormal logical basis in that actual
singlet. For `0<z<1/2`, on the two actual blocks let
\[
 |\psi_z\rangle=\sqrt{1-z}|00\rangle+\sqrt z|11\rangle,
 \quad \tau_z=|\psi_z\rangle\langle\psi_z|,
 \quad \beta_z=\tau_{z,1}\otimes\tau_{z,2},\quad X_z=\tau_z-\beta_z.
\tag{MA.5}
\]
Write `a=1-z`, `b=z`. In the logical product basis,
\[
 \beta_z=\operatorname{diag}(a^2,ab,ab,b^2),
\]
and `X_z` has diagonal `(ab,-ab,-ab,ab)` and the only nonzero
off-diagonal entries `(X_z)_(00,11)=(X_z)_(11,00)=sqrt(ab)`.
Every root `beta_z` is full rank. Therefore no equality in this example
is obtained by evaluating a metric outside its support.

The four diagonal contributions to both quadratic metrics sum to one
in natural units. The RLD off-diagonal contribution is
`ab(a^(-2)+b^(-2))=b/a+a/b`. Hence
\[
 \ln2\,\mathsf R_{\beta_z}(X_z)=\frac1{z(1-z)}-1.
\tag{MA.6}
\]
The BKM off-diagonal contribution is
`2ab [ln(a^2)-ln(b^2)]/(a^2-b^2)`, so exactly
\[
 \ln2\,J_{\beta_z}(X_z)
 =1+\frac{4z(1-z)\ln[(1-z)/z]}{1-2z}\le3.
\tag{MA.7}
\]
The inequality also follows from the rank-product theorem; its value
tends to one as `z` tends to zero. Consequently
\[
 \mathsf C_{\beta_z}(X_z)
 \ge\frac{1/[z(1-z)]-4}{\ln2}\longrightarrow\infty.
\tag{MA.8}
\]
For the genuine `F=K_(4,p) tensor K_(4,p)` and its complete true
complement, (MA.3)–4 imply
\[
 \mathsf C_{F^c\beta_z}(F^cX_z)
 =\mathsf C_{\beta_z}(X_z)+\Delta_z,
 \qquad 0\le\Delta_z\le J_{\beta_z}(X_z)\le3/\ln2.
\tag{MA.9}
\]
Both positive corrections diverge; their usable difference remains
bounded. This is true at every `p` in any fixed compact
`I subset (0,1/4)`.

The actual **channel** still has a fixed positive Choi gap. To check this
without a hidden limiting hypothesis, the unnormalized Choi matrix of
`K_(n,p)` is
`C=sum_P w_P |PV_n>><<PV_n|`. Pauli twirling gives
\[
 \sum_P|PV_n\rangle\!\rangle\langle\!\langle PV_n|
 =2^n I_B\otimes I_{A_n}.
\]
Since `min_P w_P=(p/3)^n` on this parameter range,
\[
 C\succeq(2p/3)^n I.
\tag{MA.10}
\]
For the two `n=4` blocks, their product Choi gap is at least
`(2p_min/3)^8>0`, uniformly on `I`. Thus a channel Choi gap alone does not
control the input-dependent modular corrections.

### 3. Every fixed-order raw commutator can vanish in this example

Let `ad_omega(Y)=[omega,Y]`. Directly from (MA.5), for every fixed
integer `k>=1`,
\[
 \boxed{\|\operatorname{ad}_{\beta_z}^{\,k}(X_z)\|_2^2
 =2z(1-z)(1-2z)^{2k}\longrightarrow0.}
\tag{MA.11}
\]
Only the `00,11` pair contributes. These norms therefore fail to control
`C_beta(X)`, which diverges by (MA.8). This is not a statement about a
carefully weighted resolvent norm: the missing inverse-eigenvalue
weights are exactly what matters.

The actual environment has the same raw-commutator pathology. For any
CPTP map `M`,
\[
 \|M(X_z)\|_2\le\|M(X_z)\|_1\le\|X_z\|_1
 =2\sqrt{z(1-z)}+2z(1-z).
\]
Since `||M(beta_z)||_infinity<=1`,
\[
 \|\operatorname{ad}_{M(\beta_z)}^{\,k}(M(X_z))\|_2
 \le2^k[2\sqrt{z(1-z)}+2z(1-z)]\longrightarrow0.
\tag{MA.12}
\]
Apply this to the complete actual `F^c`: every finite collection of raw
commutators tends to zero while its modular correction diverges.

This rules out replacing the resolvent correction by a bound depending
only on finitely many such unweighted commutators and the fixed channel
gap. It does **not** rule out controlling the **difference** in (MA.4)
by a properly normalized, support-safe physical coherence quantity.

### 4. The obstruction survives integration over the entire path

For the same common-root chord, the maximal/Belavkin–Staszewski divergence
and ordinary divergence obey
\[
 \int_0^1(1-s)\mathsf C_{\rho_s}(X_z)ds
 =\widehat D(\tau_z\|\beta_z)-D(\tau_z\|\beta_z).
\tag{MA.13}
\]
One verifies this by writing `T=beta^(-1/2)X beta^(-1/2)`:
the second derivative of
`Tr beta (I+sT) log_2(I+sT)` is `R_(rho_s)(X)`, and the ordinary
relative-entropy second derivative is `J_(rho_s)(X)`. Both have zero
value and first derivative at zero. Nonnegative Bregman integrals give
the support-safe endpoint limit.

Here `beta_z^(-1/2)tau_z beta_z^(-1/2)` has rank one, with its nonzero
eigenvalue `1/a+1/b=1/(ab)`. Since its `beta_z`-weighted trace is one,
\[
 \widehat D(\tau_z\|\beta_z)=-\log_2[z(1-z)],\qquad
 D(\tau_z\|\beta_z)=2h_2(z).
\tag{MA.14}
\]
Consequently
\[
 \boxed{\int_0^1(1-s)\mathsf C_{\rho_s}(X_z)ds
 =-\log_2[z(1-z)]-2h_2(z)\longrightarrow\infty.}
\tag{MA.15}
\]
The actual environment correction also has a divergent integral, because
the maximal divergence is exactly preserved by its congruence channel.
But the physically useful difference satisfies
\[
\boxed{\begin{aligned}
 0\le\int_0^1(1-s)
 [\mathsf C_{F^c\rho_s}(F^cX_z)-\mathsf C_{\rho_s}(X_z)]ds
 &=D(\tau_z\|\beta_z)-D(F^c\tau_z\|F^c\beta_z)\\
 &\le2h_2(z)\longrightarrow0.
\end{aligned}}
\tag{MA.16}
\]
This excludes paying the sum of the two positive integrated corrections
by local score deficits: at fixed `n=4` the latter remain bounded, while
that sum diverges. The example has pure joint input, so its actual net
score is `Xi-delta_1-delta_2=-2a_4<=0`. No positive gain is inferred.

### 5. A stable interface to the finite testing band

The safe object is the **already canceled** BKM loss, not either modular
correction separately. Define the actual binary-test contraction
\[
 L_\gamma^E=E_\gamma(\tau\|\beta)
             -E_\gamma(F^c\tau\|F^c\beta)\ge0,
\]
and define its reverse version by swapping the endpoint states. Then
\[
 \int_0^1(1-s)(\mathsf C_E-\mathsf C_A)ds
 =\frac1{\ln2}\int_1^\infty
       [L_\gamma^E/\gamma+(L_\gamma^E)^{\rm rev}/\gamma^2]d\gamma.
\tag{MA.17}
\]
This representation has no subtraction of two divergent positive
budgets. In the finite band `[Gamma,Gamma d_n^2]`, let its forward
contribution be `Delta_E^band`. The product-root estimates in PROOFS
A25.26 give the one-sided statement
\[
 0\le[D(\tau\|\beta)-D(F^c\tau\|F^c\beta)]-\Delta_E^{\rm band}
 \le C_n(\Gamma).
\tag{MA.18}
\]
Moreover the exact soft-layer version uses A25.18 with `E_gamma` replaced
by the nonnegative loss `L_gamma^E`; its hard/soft error still belongs
to `[-c_-,c_+]`, with the **same** constants, rather than estimating
two correction terms separately.

Thus B's cross-likelihood Pauli-coherence penalty for `L_gamma^E` can be
inserted directly into the common finite-band target. In particular the
remaining signed expression is
\[
 \mathcal H_\Gamma(\tau)
 =\frac1{\ln2}\int_\Gamma^{\Gamma d_n^2}
 \frac{3E_\gamma(\tau\|\beta)-2E_\gamma(F\tau\|F\beta)-2L_\gamma^E}
      \gamma\,d\gamma.
\tag{MA.19}
\]
What is needed is a uniform comparison of this **combined** physical
area to `delta_1+delta_2`; neither RLD preservation nor a channel spectral
gap gives that comparison. A zero or small unweighted commutator is not
a replacement. The next useful theorem must retain the true weighted
cross-likelihood loss and legal external local reoptimization together.

### 6. A legitimate special class: the common input root commutes

There is a useful restricted class in which no subtraction of positive
modular corrections is necessary. If `[tau,beta]=0`, then
`[rho_s,X]=0` for every `s`, and hence
\[
 \mathsf C_{\rho_s}(X)=0,\qquad
 J_{\rho_s}(X)-J_{F^c\rho_s}(F^cX)
                 =\mathsf C_{F^c\rho_s}(F^cX).
\tag{MA.20}
\]
This class includes all inputs with flat marginals on their support
product, even when `tau` is entangled: their root is a scalar multiple of
the identity on that product. The environment correction is then a
single positive physical quantity and
\[
 0\le\int_0^1(1-s)\mathsf C_{F^c\rho_s}(F^cX)ds
 =D(\tau\|\beta)-D(F^c\tau\|F^c\beta)
 \le2\min\{S(\tau_1),S(\tau_2)\}.
\tag{MA.21}
\]
The finite-band coherence-loss interface (MA.17)–19 is therefore
especially transparent on this class. Its bound can still be linear in
`n`; it does not pay the local deficits. No reduction from all near-optimal
inputs to this commuting-root class has been proved, and imposing it for
free would change the original optimization problem.


---

## 附录 C：真实加权核、最优 HS 常数与恢复 SDP

Status: the effective tail of $G_n$ is **open**. The results below are exact helper theorems and actual-model obstructions. They do not establish $\Xi\le\delta_1+\delta_2+o(n)$.

All logarithms are base 2 except $\ln$. The physical noise convention is
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad p\in I=[p_-,p_+]\Subset(0,1/4).
\]
For even $n$, $A=A_n$ is the **complete** singlet, $d=\dim A_n=C_{n/2}$, $B=(\mathbb C^2)^{\otimes n}$ and $b=2^n$. A fixed real orthonormal singlet embedding is $V:A\to B$. Set $K=\mathcal N_p^{\otimes n}\operatorname{Ad}_V$.

The score and unresolved target are
\[
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho),\quad a_n=\max_\rho t_K(\rho),\quad
G_n=\max_\tau t_{K\otimes K}(\tau)-2a_n.
\]
For a two-block input $\tau$, put $\tau_i=\operatorname{Tr}_{\bar i}\tau$, $\beta=\tau_1\otimes\tau_2$, $X=\tau-\beta$, $\rho_s=\beta+sX$, $F=K\otimes K$ and $\delta_i=a_n-t_K(\tau_i)$. The interaction is
\[
\Xi=I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2),\qquad
G_n=\sup_\tau(\Xi-\delta_1-\delta_2).
\]
A useful bound must control this compensated quantity uniformly with an explicit dyadically sufficient remainder. The BKM metric used throughout, in bits, is
\[
J_\omega(Y)=\frac1{\ln2}\int_0^\infty\operatorname{Tr}[Y(\omega+uI)^{-1}Y(\omega+uI)^{-1}]du
\]
on the support of $\omega$, for Hermitian $Y$ supported there. All support inverses below are on their indicated supports.

### 1. Coordinate-exact Gram dictionary

For $P\in\{I,X,Y,Z\}^{\otimes n}$, define
\[
w_P=(1-p)^{n-|P|}(p/3)^{|P|},\qquad A_P=\sqrt{w_P}\,PV.
\]
Use physical bath basis $|P\rangle$ and the fixed Kraus complement
\[
K^c(H)_{P,Q}=\operatorname{Tr}(A_P H A_Q^\dagger).
\]
Choose computational basis $|b\rangle$ of $B$ and the chosen logical basis $|i\rangle$ of $A$. Define the rectangular matrix
\[
R_{P,(b,i)}=(A_P)_{bi},\qquad R:B\otimes A\longrightarrow E.
\]
Direct expansion, with **no unspecified vectorization convention**, gives
\[
\begin{split}
[R(I_B\otimes H)R^\dagger]_{P,Q}
&=\sum_{b,i,j}(A_P)_{bi}H_{ij}\overline{(A_Q)_{bj}}\\
&=\operatorname{Tr}(A_PH A_Q^\dagger).
\end{split}
\]
Consequently
\[
\boxed{K^c(H)=R(I_B\otimes H)R^\dagger.}\tag{1.1}
\]
Let
\[
C=R^\dagger R=\sum_P w_P\,|\overline{PV}\rangle\!\rangle\langle\!\langle\overline{PV}|,
\quad
|M\rangle\!\rangle=\sum_{b,i}M_{bi}|b\rangle|i\rangle.
\tag{1.2}
\]
Thus $C$ is the transpose of the usual unnormalized Choi matrix after exchanging the input and output factors. In particular it has the same eigenvalues. Trace preservation says
\[
\operatorname{Tr}_B C=I_A,\qquad \operatorname{Tr}C=d.
\tag{1.3}
\]
The complete Pauli frame obeys
\[
\sum_P|\overline{PV}\rangle\!\rangle\langle\!\langle\overline{PV}|=bI_{B\otimes A}.
\tag{1.4}
\]
Indeed Pauli vectorizations form an orthogonal basis of $B\otimes B$, of squared norm $b$, and right multiplication by $V$ compresses this tight frame through an isometry.

For $0<p<1/4$, $\min_Pw_P=(p/3)^n$ and $\max_Pw_P=(1-p)^n$. Therefore
\[
\boxed{(2p/3)^n I\le C\le 2^n(1-p)^n I.}\tag{1.5}
\]
In particular $R$ has full column rank $bd$. Write its polar decomposition $R=UC^{1/2}$, where $U:B\otimes A\to E$ is an isometry. Every output of $K^c$ lies in $\operatorname{ran}U$; compressing by $U^\dagger$ gives the minimal complement
\[
\boxed{\widetilde K^c(H)=C^{1/2}(I_B\otimes H)C^{1/2}.}\tag{1.6}
\]
All subsequent environment statements are invariant under this fixed isometry. No bath information is discarded.

**Scope.** Equations (1.1), (1.3), (1.6) and the results in Section 2 hold for any channel with strictly positive Choi matrix. The actual Pauli weights establish (1.4)–(1.5); the complete singlet is used substantively in Sections 4–6.

### 2. Exact preservation of generalized likelihood thresholds

Let $\rho,\beta$ be input states with $\operatorname{supp}\rho\subseteq\operatorname{supp}\beta$. Restrict to that input support, of dimension $r$. The map $R$ is injective on $B\otimes\operatorname{supp}\beta$. Hence
\[
\boxed{\operatorname{rank}K^c(\rho)=b\operatorname{rank}\rho.}\tag{2.1}
\]
Let $\beta_E=K^c(\beta)$, with inverse square root on its support, and define
\[
W=\beta_E^{-1/2}R(I_B\otimes\beta^{1/2}).
\]
On the relevant spaces, $WW^\dagger=I_{\operatorname{supp}\beta_E}$ and $W^\dagger W=I_{B\otimes\operatorname{supp}\beta}$, since both spaces have dimension $br$. Thus $W$ is unitary between them and
\[
\boxed{
\beta_E^{-1/2}K^c(\rho)\beta_E^{-1/2}
=W(I_B\otimes\beta^{-1/2}\rho\beta^{-1/2})W^\dagger.
}\tag{2.2}
\]
Every generalized eigenvalue is repeated exactly $b$ times. In particular, for every real $\gamma$, the positive, zero and negative inertia of $K^c(\rho)-\gamma K^c(\beta)$ are $b$ times those of $\rho-\gamma\beta$, on the common support. Writing $D_{\max}(\rho\|\beta)=\log_2\inf\{\gamma:\rho\le\gamma\beta\}$, it follows that
\[
\boxed{D_{\max}(K^c\rho\|K^c\beta)=D_{\max}(\rho\|\beta).}\tag{2.3}
\]
This is also **complete**: for arbitrary untouched quantum memory $M$ and arbitrary pairs $\rho_{MA},\beta_{MA}$ with the same support condition, replace $R$ by $I_M\otimes R$ and reorder factors. The generalized eigenvalues are again repeated $b$ times.

This does not assert equality of relative entropy, BKM metric or hypothesis-testing mass. Congruence preserves thresholds and inertia, while the actual Gram matrix changes their weights. Write $E_\gamma(\rho\|\beta)=\operatorname{Tr}(\rho-\gamma\beta)_+$ and use superscripts $A,B,E$ for the input, receiver and environment pairs. The exact mass formula, for $H_\gamma=\rho-\gamma\beta$, is
\[
\begin{split}
E_\gamma^E
&=\operatorname{Tr}\big[C^{1/2}(I_B\otimes H_\gamma)C^{1/2}\big]_+\\
&=\max_{0\le M\le C}\operatorname{Tr}[M(I_B\otimes H_\gamma)].
\end{split}\tag{2.4}
\]
The substitution is $M=C^{1/2}QC^{1/2}$, $0\le Q\le I$. Thus the actual environment's effective input tests form
\[
\mathfrak E_C=\{\operatorname{Tr}_B M:0\le M\le C\}\subseteq[0,I_A].
\tag{2.5}
\]
For the receiver,
\[
E_\gamma^B=\max_{0\le Q\le I_B}\operatorname{Tr}[K^\dagger(Q)H_\gamma],
\quad
\mathfrak B_K=\{K^\dagger(Q):0\le Q\le I_B\}.
\tag{2.6}
\]
These are two constrained test sets from the **same** weighted channel. For two blocks use $C\otimes C$, with the appropriate factor order, and the arbitrary common $H_\gamma=\tau-\gamma(\tau_1\otimes\tau_2)$. Averaging $\tau$ or discarding multiplicity spaces is not justified by the covariance of $C$.

### 2a. Maximal perspective divergences and RLD are preserved; BKM loss is a commutator increase

This is an instance of the known distinction between maximal divergences and recoverability, not a claim of a new general theory. See Matsumoto (Theorem 6.1, Section 6.4), Hiai–Mosonyi (Theorem 3.34, Example 4.8), and Gao–Li–Marvian–Rouzé (Remark 4.8).

For any scalar function $f$ finite on the spectrum in question, define its trace perspective on the common support by
\[
\widehat D_f(\rho\|\beta)=\operatorname{Tr}[\beta f(\beta^{-1/2}\rho\beta^{-1/2})].
\]
For operator-convex $f$ with the usual normalization this is the standard maximal quantum $f$-divergence. With the unitary $W$ from (2.2),
\[
W^\dagger\beta_EW=(I_B\otimes\beta^{1/2})C(I_B\otimes\beta^{1/2}).
\]
Functional calculus, cyclicity of trace and $\operatorname{Tr}_BC=I_A$ give
\[
\begin{split}
\widehat D_f(K^c\rho\|K^c\beta)
&=\operatorname{Tr}[(I_B\otimes\beta^{1/2})C(I_B\otimes\beta^{1/2})
(I_B\otimes f(\beta^{-1/2}\rho\beta^{-1/2}))]\\
&=\operatorname{Tr}[\beta f(\beta^{-1/2}\rho\beta^{-1/2})].
\end{split}
\]
Thus
\[
\boxed{\widehat D_f(K^c\rho\|K^c\beta)=\widehat D_f(\rho\|\beta).}\tag{2a.1}
\]
If $\beta$ has rank $r<d$, compress the input to its support first. Then $R$ is injective on $B\otimes\operatorname{supp}\beta$, its compressed Gram has partial trace $I_{\operatorname{supp}\beta}$, and exactly the same proof applies. A singular $\rho$ is allowed by continuous functional calculus if $f(0)$ is finite, and by extended-value limits otherwise. For arbitrary quantum memory $M$, the Gram is $I_M\otimes C$, after reordering, with partial trace over $B$ equal to $I_{MA}$. Consequently the equality is complete.

In particular $f(t)=t\log_2t$ gives the Belavkin–Staszewski divergence $\widehat D$, and $f(t)=(t-1)^2/\ln2$ gives exact preservation of the RLD metric in bits:
\[
\mathsf R_\omega(Y)=\frac1{\ln2}\operatorname{Tr}(Y\omega^{-1}Y),
\qquad
\boxed{\mathsf R_{K^c\omega}(K^cY)=\mathsf R_\omega(Y).}\tag{2a.2}
\]
One may also verify (2a.2) directly by inserting (1.6) and its inverse on the common support.

Define the nonnegative modular correction
\[
\mathsf C_\omega(Y)=\mathsf R_\omega(Y)-J_\omega(Y).
\]
For Hermitian $Y$ on the support of $\omega$, diagonalizing $\omega$ proves
\[
\boxed{\mathsf C_\omega(Y)=\frac1{2\ln2}\int_0^\infty
\|[(\omega+uI)^{-1},Y]\|_2^2\,du\ge0.}\tag{2a.3}
\]
Indeed the coefficient of $|Y_{ab}|^2$ is
\[
\frac12(\lambda_a^{-1}+\lambda_b^{-1})
-\frac{\ln\lambda_a-\ln\lambda_b}{\lambda_a-\lambda_b}
=\frac12\int_0^\infty[(\lambda_a+u)^{-1}-(\lambda_b+u)^{-1}]^2du.
\]
At repeated eigenvalues the coefficient is zero by continuity. This is valid on every support face and with untouched quantum memory.

Combining the RLD equality and BKM DPI gives the exact positive physical information loss
\[
\boxed{J_\omega(Y)-J_{K^c\omega}(K^cY)
=\mathsf C_{K^c\omega}(K^cY)-\mathsf C_\omega(Y)\ge0.}\tag{2a.4}
\]
For the two-block common correlation path of the target, put $\omega=\rho_s$, $Y=X$ and $F=K\otimes K$. Its actual signed kernel is exactly
\[
\boxed{q_s=3J_{\rho_s}(X)-2J_{F\rho_s}(FX)
-2[\mathsf C_{F^c\rho_s}(F^cX)-\mathsf C_{\rho_s}(X)].}\tag{2a.5}
\]
Thus the usual information loss is a **growth of resolvent commutators**, with the true Pauli weights in $F^c\rho_s$; RLD alone sees no loss at all. Equation (2a.5) identifies a possible useful physical mechanism, but it supplies no upper bound on its integrated excess without a new comparison to local deficits.

There is a support-safe integrated version. Let $\rho_s=\beta+s(\rho-\beta)$ and $X=\rho-\beta$. Write $T=\beta^{-1/2}X\beta^{-1/2}$. Differentiating $\operatorname{Tr}\beta(I+sT)\log_2(I+sT)$ gives second derivative $\mathsf R_{\rho_s}(X)$, because $T$ commutes with $I+sT$. Its initial value and first derivative vanish. Therefore
\[
\widehat D(\rho\|\beta)-D(\rho\|\beta)
=\int_0^1(1-s)\mathsf C_{\rho_s}(X)\,ds.\tag{2a.6}
\]
At singular endpoints the identity follows by first integrating to $s<1$ and taking the finite relative-entropy limit; both component Bregman integrals are nonnegative and finite on the common finite-dimensional support. Combining (2a.1) and (2a.6) gives
\[
D(\rho\|\beta)-D(K^c\rho\|K^c\beta)
=[\widehat D-D](K^c\rho\|K^c\beta)-[\widehat D-D](\rho\|\beta).
\tag{2a.7}
\]
These exact identities illustrate why replacing the actual BKM kernel by the maximal/RLD kernel can remove the physical loss which the converse needs.

There is an exact true-weight kernel using only the $bd$-dimensional Gram space. For $\omega>0$ on the input face, set $W_\omega=I_B\otimes\omega$ and $Z=I_B\otimes Y$. The inverse on the minimal output support is
\[
(\widetilde K^c\omega+uI)^{-1}
=C^{-1/2}(W_\omega+uC^{-1})^{-1}C^{-1/2}.
\]
Cyclic cancellation in the BKM integrand gives
\[
\boxed{J_{K^c\omega}(K^cY)=\frac1{\ln2}\int_0^\infty
\operatorname{Tr}\big[Z(W_\omega+uC^{-1})^{-1}Z(W_\omega+uC^{-1})^{-1}\big]du.}\tag{2a.8}
\]
For a proper input face use its compressed Gram, which remains strictly positive. The actual Pauli/singlet blocks determine $C^{-1}$, but arbitrary $\omega$ need not respect those blocks. Controlling only the eigenvalues of $C$ therefore loses the relative operator geometry with the same common input $\omega$.


### 2b. A positive actual testing penalty from cross-likelihood coherence

The next bound is a genuine quantitative actual-noise statement. Its global coefficient is exponentially weak, so it does not give the required $G_n$ tail.

Let $H=H_+-H_-$ be a nonzero Hermitian input operator, with orthogonal positive and negative parts, and put $a_+=\operatorname{Tr}H_+$, $a_-=\operatorname{Tr}H_-$. Define
\[
L_C(H)=\operatorname{Tr}H_+-\operatorname{Tr}[K^c(H)]_+\ge0.
\]
By (2.4), for an optimizing $0\le M\le C$,
\[
L_C(H)=u+v,
\quad u=\operatorname{Tr}[(I_B\otimes H_+)(C-M)],
\quad v=\operatorname{Tr}[(I_B\otimes H_-)M].
\]
Let $S=I_B\otimes\sqrt{H_+}$, $T=I_B\otimes\sqrt{H_-}$. The Schatten Cauchy–Schwarz inequality for a positive matrix gives
\[
\begin{split}
\|SCT\|_1
&\le\|SMT\|_1+\|S(C-M)T\|_1\\
&\le\sqrt{(a_+-u)v}+\sqrt{u(a_--v)}\\
&\le\sqrt{a_+v}+\sqrt{a_-u}
\le\sqrt{(a_++a_-)(u+v)}.
\end{split}
\]
Therefore
\[
\boxed{L_C(H)\ge\frac{\|(I_B\otimes\sqrt{H_+})C(I_B\otimes\sqrt{H_-})\|_1^2}{a_++a_-}.}\tag{2b.1}
\]
This retains the true Gram operator and the same two input likelihood subspaces. In a basis diagonalizing $H$, its Hilbert–Schmidt numerator obeys the exact identity
\[
\|SCT\|_2^2=
\sum_{i\in+,\,j\in-}h_i^+h_j^-
\|K(|i\rangle\langle j|)\|_2^2.\tag{2b.2}
\]
This follows directly from the block formula $C_{(b,i),(b',j)}=[K(|j\rangle\langle i|)]_{b',b}$ in the corresponding input basis.

Set $\lambda_p=1-4p/3\in(0,1)$. Pauli diagonalization of the actual physical noise gives, for each orthogonal logical pair,
\[
\begin{split}
\|K(|i\rangle\langle j|)\|_2^2
&=2^{-n}\sum_Q\lambda_p^{2|Q|}
|\langle j|V^\dagger QV|i\rangle|^2\\
&\ge\lambda_p^{2n}\|V|i\rangle\langle j|V^\dagger\|_2^2
=\lambda_p^{2n}.
\end{split}\tag{2b.3}
\]
The generic embedding bound (2b.3) is improved by the actual singlet structure. For any singlet-supported operator $A=\Pi_0A\Pi_0$, the four global Pauli left multiplications $I$, $X^{\otimes n}$, $Y^{\otimes n}$, $Z^{\otimes n}$ act on $A$ by scalar phases. Hence Pauli expansion coefficients have equal modulus along each four-element orbit. If a word has letter counts $(c_I,c_X,c_Y,c_Z)$, the four orbit weights are $n-c_I,n-c_X,n-c_Y,n-c_Z$, with sum $3n$. Convexity therefore gives
\[
\frac14\sum_{a\in\{I,X,Y,Z\}}\lambda_p^{2(n-c_a)}\ge\lambda_p^{3n/2}.
\]
Applying Parseval orbit by orbit proves
\[
\boxed{\|\mathcal N_p^{\otimes n}(A)\|_2^2\ge\lambda_p^{3n/2}\|A\|_2^2
\quad(A=\Pi_0A\Pi_0).}\tag{2b.4}
\]
Combining this genuinely singlet-weighted improvement with (2b.1)–(2b.2) yields
\[
\boxed{L_C(H)\ge\lambda_p^{3n/2}\frac{a_+a_-}{a_++a_-}.}\tag{2b.5}
\]
For $H=\rho-\gamma\beta$, $\gamma\ge1$, we have $a_-\ge a_+$. Hence
\[
E_\gamma(K^c\rho\|K^c\beta)
\le (1-\lambda_p^{3n/2}/2)E_\gamma(\rho\|\beta).
\tag{2b.6}
\]
If $a_+=0$ both sides vanish. Thus the actual hypothesis-testing mass strictly contracts whenever the input difference is indefinite, while the generalized threshold and RLD metric remain unchanged. Uniformly on $I$, $\lambda_p^{3n/2}\ge(1-4p_+/3)^{3n/2}$, which remains exponentially weak. The strict coefficient concerns the channel input without an additional untouched memory; arbitrary untouched memory can preserve its own information exactly and cannot satisfy this same coefficient.

As an exact check of the physical weight mechanism, the certificate verifies that $V_4YV_4^\dagger$ has Pauli weight energy $(0,0,0,2,0)$ at weights $0,\ldots,4$. Tensoring $k$ copies gives a singlet-supported operator in $A_{4k}$ with squared Hilbert–Schmidt contraction ratio exactly $\lambda_p^{6k}$. This checks the scalar Hilbert–Schmidt exponent along that subsequence. It asserts no optimality for the testing-loss bound, BKM comparison or $G_n$ tail.

The complete singlet gives additional identities inside the exact weighted expression (2b.3): $V^\dagger QV=0$ for all weight-one Pauli $Q$, and the weight-zero term vanishes for $i\ne j$. Replacing the full sum by a worst-weight or orbit-average scalar still loses most of this common weighted structure. A useful next result would estimate the sum of the actual cross-likelihood coherences on relevant near-optimal inputs, retaining the entire weight distribution and comparing it to external local deficits. The exponential scalar estimate alone is insufficient.

### 2c. Exact best scalar Hilbert–Schmidt coefficient (auxiliary refinement)

This refinement was developed jointly with the independent audit role. It concerns only the Hilbert–Schmidt ingredient in (2b.2), not the optimum BKM/testing penalty or $G_n$.

For $0<\lambda<1$ define
\[
\kappa_2(\lambda)=\frac{1+3\lambda^4}{4},\qquad
\kappa_{4k}(\lambda)=\lambda^{6k}\ (k\ge1),\qquad
\kappa_{4k+2}(\lambda)=\frac{\lambda^{6k+2}(3+\lambda^4)}4\ (k\ge1).
\tag{2c.1}
\]
Then the exact best scalar constant for all operators supported on the complete even-$n$ singlet is
\[
\boxed{\inf_{0\ne A=\Pi_0A\Pi_0}
\frac{\|\mathcal N_p^{\otimes n}(A)\|_2^2}{\|A\|_2^2}
=\kappa_n(\lambda_p).}\tag{2c.2}
\]
Here is a proof using only small exact witnesses and all-$n$ Pauli orbit constraints.

**Lower bound.** Invariance of $A$ under conjugation by each global $\pi$ rotation implies that a nonzero Pauli coefficient has $c_X,c_Y,c_Z$ of the same parity. Since $n$ is even, $c_I$ has that parity too. Within each parity sector, the convex sum $\sum_a\lambda^{2(n-c_a)}$ is minimized when the four counts differ by at most two: otherwise replacing a pair $(c_i,c_j)$ with $(c_i-2,c_j+2)$ decreases the convex sum whenever $c_i-c_j>2$.

For $n=4k$ the balanced orbit $(k,k,k,k)$ yields the lower envelope $\lambda^{6k}$. For $n=4k+2$, $k\ge1$, the two parity candidates are
\[
(k+2,k,k,k),\qquad(k-1,k+1,k+1,k+1).
\]
Their average weighted costs are respectively
\[
\frac{\lambda^{6k}(1+3\lambda^4)}4,
\qquad\frac{\lambda^{6k+2}(3+\lambda^4)}4.
\]
The first minus the second is $\lambda^{6k}(1-\lambda^2)^3/4\ge0$. For $n=2$ only the even-count orbit $(2,0,0,0)$ is possible. Parseval proves the lower bound (2c.1).

**Four-spin witness.** $A_4=V_4YV_4^\dagger$ is nonzero, Hermitian and purely imaginary in a real singlet basis. Its nonzero Pauli coefficients therefore have odd $c_Y$; global $\pi$ invariance makes all four counts odd. For $n=4$ they must equal $(1,1,1,1)$, so all its Pauli weight is three. Its exact squared contraction ratio is $\lambda^6$. The symbolic certificate verifies this independently. Tensor products of this witness realize equality for every $n=4k$.

**Six-spin witness without a numerical search.** The complete $A_6$ has real dimension five, so its real symmetric logical operators have dimension 15. Let
\[
C_{ij}=V_6^\dagger(\sigma_i\cdot\sigma_j)V_6,\qquad1\le i<j\le6.
\]
All weight-two compressed Paulis lie in their span, by global rotation invariance. Total spin zero yields six relations
\[
3I+\sum_{j\ne i}C_{ij}=0,\qquad i=1,\ldots,6.
\]
These are independent as coefficient relations among the formal list $(I,\{C_{ij}\})$: a linear combination with coefficients $a_i$ has edge coefficient $a_i+a_j$; vanishing for all pairs forces all $a_i=0$. Hence $\operatorname{span}(I,\{C_{ij}\})$ has dimension at most $16-6=10$. There exists a nonzero real symmetric $H$ orthogonal to this span.

The physical $A_6=V_6HV_6^\dagger$ is real symmetric, singlet-supported and has no Pauli coefficients at weights zero or two. Reality forces even $c_Y$; global rotation selection then makes all four letter counts even. The possible count patterns, up to permutation, are $(6,0,0,0)$, $(4,2,0,0)$ and $(2,2,2,0)$. The first two Klein orbits contain weight zero and weight two respectively, so all their coefficients vanish. Only $(2,2,2,0)$ remains. Each orbit has weights $(4,4,4,6)$ and equal coefficient moduli. Thus the exact squared contraction ratio is $(3\lambda^8+\lambda^{12})/4=\kappa_6(\lambda)$.

Tensoring this six-spin witness with $k-1$ four-spin witnesses realizes equality for $n=4k+2$, $k\ge1$. The two-spin singlet projector realizes the $n=2$ case. All witnesses lie in legal product subspaces of the **complete** $A_n$, so no smaller optimization domain is substituted in the lower bound.

One may replace $\lambda_p^{3n/2}$ by $\kappa_n(\lambda_p)$ in (2b.5)–(2b.6). This certifies the best coefficient available from a scalar lower bound on the receiver's Hilbert–Schmidt action. It remains exponentially small for fixed positive $p$; further progress requires the actual weighted common-input geometry or deficit compensation rather than optimizing this scalar ingredient.

### 3. Optimal input-independent heralded exact recovery from the complement

Define
\[
\alpha_*(K)=\max\{\alpha:\exists\text{ CP trace-nonincreasing }\mathcal L:E\to A,
\ \mathcal L K^c=\alpha\operatorname{id}_A\}.
\tag{3.1}
\]
The success probability is exactly $\alpha$, independent of the input. This is a diagnostic physical parameter, not a proposed capacity formula.

#### 3.1 Exact primal and dual SDP

The minimal complement in (1.6) has Kraus operators
\[
B_b=C^{1/2}(|b\rangle\otimes I_A):A\to B\otimes A.
\]
Let $L_\ell$ be Kraus operators of $\mathcal L$. Since the Choi matrix of $\alpha\operatorname{id}$ has rank one, every composed Kraus operator must be a scalar multiple of $I_A$:
\[
L_\ell B_b=c_{\ell b}I_A.
\tag{3.2}
\]
Conversely these identities are sufficient. Invertibility of $C^{1/2}$ now forces
\[
L_\ell=(r_\ell\otimes I_A)C^{-1/2},\quad r_\ell=(c_{\ell b})_b,
\qquad
G=\sum_\ell r_\ell^\dagger r_\ell\ge0,
\tag{3.3}
\]
with the rows $r_\ell$ defined in the displayed formula. The trace-nonincreasing condition becomes
\[
\sum_\ell L_\ell^\dagger L_\ell\le I
\iff G\otimes I_A\le C.
\]
Moreover $\alpha=\sum_{\ell,b}|c_{\ell b}|^2=\operatorname{Tr}G$. Thus **all** exact success instruments, not only a single filter, are included in
\[
\boxed{\alpha_*(K)=\max_{G\ge0,\ G\otimes I_A\le C}\operatorname{Tr}G.}\tag{3.4}
\]
The dual is
\[
\boxed{\alpha_*(K)=\min_{Y\ge0,\ \operatorname{Tr}_A Y\ge I_B}\operatorname{Tr}(CY).}\tag{3.5}
\]
Indeed the Lagrangian is $\operatorname{Tr}CY+\operatorname{Tr}G(I_B-\operatorname{Tr}_AY)$. Strict primal feasibility follows from $G=\varepsilon I_B$, $0<\varepsilon<\lambda_{\min}C$; strict dual feasibility follows from $Y=tI$, $td>1$. Strong duality and attainment follow in finite dimension. Also $d\operatorname{Tr}G\le\operatorname{Tr}C=d$, so $0<\alpha_*\le1$.

#### 3.2 Multiplicativity and restriction monotonicity

For two channels with positive Choi matrices, the Gram matrix of the product is $C_1\otimes C_2$ after factor permutation. If $G_i$ are primal feasible, so is $G_1\otimes G_2$, yielding $\alpha_{12}\ge\alpha_1\alpha_2$. If $Y_i$ are dual feasible, so is $Y_1\otimes Y_2$, because
\[
\operatorname{Tr}_{A_1A_2}(Y_1\otimes Y_2)
=(\operatorname{Tr}_{A_1}Y_1)\otimes(\operatorname{Tr}_{A_2}Y_2)\ge I.
\]
Its objective is $\operatorname{Tr}C_1Y_1\operatorname{Tr}C_2Y_2$. Strong duality gives
\[
\boxed{\alpha_*(K_1\otimes K_2)=\alpha_*(K_1)\alpha_*(K_2).}\tag{3.6}
\]
This short primal/dual proof is the positive SDP product mechanism; no general multiplicativity assertion is assumed.

If $J:A'\to A$ is an isometry and $K'=K\operatorname{Ad}_J$, then
\[
\boxed{\alpha_*(K)\le\alpha_*(K').}\tag{3.7}
\]
A full-input success map followed by $H\mapsto J^\dagger HJ$ exactly recovers the restricted input with the same probability. A complement of $K'$ is $K^c\operatorname{Ad}_J$; complementary isometries do not change the feasible recovery probability.

#### 3.3 Complete reverse bounds and their limitation

Taking $G=\lambda_{\min}C\,I_B$ gives
\[
\alpha_*(K)\ge b\lambda_{\min}C\ge(4p/3)^n.
\tag{3.8}
\]
Complete the success operation by a failure flag. Applying hockey-stick DPI or relative-entropy DPI to this instrument proves, also with arbitrary quantum memory,
\[
E_\gamma(K^c\rho\|K^c\beta)\ge\alpha_* E_\gamma(\rho\|\beta),
\quad D(K^c\rho\|K^c\beta)\ge\alpha_*D(\rho\|\beta).
\tag{3.9}
\]
The latter differentiates on common supports to
\[
J_{K^c\beta}(K^cX)\ge\alpha_*J_\beta(X).
\tag{3.10}
\]
These lower bounds quantify a rare exact input-copy branch implemented by a CP instrument on the full quantum environment. There is no assertion of a freely available classical Pauli/erasure flag. They do **not** yield the desired signed upper bound, and Section 6 proves that their best input-independent exact recovery probability is exponentially small for the complete singlet family.

### 4. Complete singlet and actual Pauli weight blocks

Choose the real Specht model of $A_n=M_{\lambda_0}$, $\lambda_0=(n/2,n/2)$. The physical output decomposes by Schur–Weyl duality as
\[
B=\bigoplus_{j=0}^{n/2} V_j\otimes M_{\lambda_j},
\qquad\lambda_j=(n/2+j,n/2-j).
\]
The Gram matrix commutes with $\overline{U}^{\otimes n}\otimes I_A$ for $U\in SU(2)$ and with $U_B(\pi)\otimes U_A(\pi)$ for $\pi\in S_n$; in our chosen real permutation/Specht bases the second formula contains no conjugation. This follows from physical rotation covariance and simultaneous permutation covariance of $K$, or directly by relabeling the complete weighted Pauli frame.

Decompose every tensor product $M_{\lambda_j}\otimes M_{\lambda_0}$ into Specht irreducibles with **all** Kronecker multiplicities retained:
\[
M_{\lambda_j}\otimes M_{\lambda_0}
=\bigoplus_{\Lambda\vdash n}M_\Lambda\otimes\mathbb C^{g_{\lambda_j,\lambda_0}^{\Lambda}}.
\]
Schur's lemma gives the exact all-$n$ structure
\[
\boxed{C=\bigoplus_{j,\Lambda} I_{2j+1}\otimes I_{f^\Lambda}\otimes C_{j,\Lambda}(p).}\tag{4.1}
\]
No multiplicity-free assumption is made. Define weight-$k$ Gram operators
\[
C^{(k)}=\sum_{|P|=k}|\overline{PV}\rangle\!\rangle\langle\!\langle\overline{PV}|.
\]
They possess the same block structure, with positive matrices $D_{j,\Lambda}^{(k)}$. Therefore
\[
\boxed{C_{j,\Lambda}(p)=\sum_{k=0}^n(1-p)^{n-k}(p/3)^kD_{j,\Lambda}^{(k)},
\quad D_{j,\Lambda}^{(k)}\ge0,
\quad\sum_kD_{j,\Lambda}^{(k)}=2^nI.}\tag{4.2}
\]
The joint constraints in (4.2) are physical, weighted constraints on all modes. Replacing every $D^{(k)}$ by an arbitrary positive matrix, or optimizing each block's input independently, enlarges the true problem and can destroy the desired cancellation.

Two nontrivial low-weight identities are explicit for every even $n\ge4$:
\[
C^{(0)}=d\Pi_{j=0,\Lambda=(n)},
\qquad
C^{(1)}=\frac{dn}{n-1}\Pi_{j=1,\Lambda=(n-1,1)}.
\tag{4.3}
\]
For the second identity use the error vectors $|\overline{\sigma_i^a V}\rangle\!\rangle$. Their Gram matrix is
\[
\operatorname{Tr}(V^\dagger\sigma_i^a\sigma_j^bV)
=d\delta_{ab}\begin{cases}1&i=j,\\-1/(n-1)&i\ne j.\end{cases}
\tag{4.4}
\]
Global rotation invariance gives $\delta_{ab}$, permutation invariance of the normalized complete singlet projector makes off-diagonal pairs equal, and $\sum_i\sigma_i^a V=0$ determines the value. Thus each of three spin components has the position-space Gram matrix $dn(I-J/n)/(n-1)$, of rank $n-1$. The associated physical image is exactly spin 1 times the standard permutation representation, giving (4.3). This is a property of the complete singlet, not of an arbitrarily chosen code.

Twirl an optimizer $G$ in (3.4) over physical $SU(2)$ and permutations. Since the accompanying input action leaves $I_A$ invariant, feasibility and objective are retained. The two commuting full actions force
\[
G=\sum_jg_j\Pi_j^B,\qquad g_j\ge0.
\]
The constraint is then $g_j\le\min_\Lambda\lambda_{\min}C_{j,\Lambda}(p)$ independently for each $j$. Hence the all-$n$ exact recovery formula is
\[
\boxed{\alpha_*(K_{n,p})=\sum_{j=0}^{n/2}(2j+1)f^{\lambda_j}
\min_{\Lambda:g_{\lambda_j,\lambda_0}^{\Lambda}>0}
\lambda_{\min}C_{j,\Lambda}(p).}\tag{4.5}
\]
This is useful for exact recovery and Gram spectra. It does not allow twirling an arbitrary correlated optimizing state in $\Xi$: the entropy functional and fixed common root are different objects.

### 5. Exact $K_4$ polynomial certificate on the whole parameter interval

For $n=4$, use the orthonormal real basis
\[
\begin{split}
|0\rangle&=(|0101\rangle-|0110\rangle-|1001\rangle+|1010\rangle)/2,\\
|1\rangle&=(|0011\rangle+|1100\rangle
-(|0101\rangle+|0110\rangle+|1001\rangle+|1010\rangle)/2)/\sqrt3.
\end{split}
\tag{5.1}
\]
Every multiplicity in (4.1) is one. Let $x=1-p$, $y=p/3$. The table gives the eigenvalue of each unweighted weight Gram $C^{(k)}$, its total multiplicity $m$, and thus the exact actual eigenvalue $c=\sum_kd_kx^{4-k}y^k$.

| $(j,\Lambda)$ | $m$ | $(d_0,d_1,d_2,d_3,d_4)$ |
|---|---:|---|
| $(0,(4))$ | 1 | $(2,0,4,0,10)$ |
| $(0,(2,2))$ | 2 | $(0,0,8,0,8)$ |
| $(0,(1,1,1,1))$ | 1 | $(0,0,0,16,0)$ |
| $(1,(3,1))$ | 9 | $(0,8/3,4/3,16/3,20/3)$ |
| $(1,(2,1,1))$ | 9 | $(0,0,4,8,4)$ |
| $(2,(2,2))$ | 10 | $(0,0,4,8,4)$ |

`derive_k4_gram.py` constructs the matrices over exact rational numbers and $\sqrt3$ using SymPy. For **each** $k=0,\ldots,4$ it verifies the entire $32\times32$ identity $C^{(k)}=\sum_\mu d_{\mu,k}\Pi_\mu$ and $\sum_kC^{(k)}=16I$. The projectors are explicit: total-spin spectral projectors on $B$, the normalized vectorized identity on spin 0, the antisymmetric vector in its two logical factors, and $3C^{(1)}/8$ on spin 1. It also verifies all projector identities $\Pi_\mu^2=\Pi_\mu$, pairwise orthogonality and their sum $I_{32}$. This is an algebraic certificate, not a floating-point fit or a test at $p=1/5$.

For $0<p<1/4$, the minimum spin-0 eigenvalue is
\[
c_{0,(1^4)}=16(1-p)p^3/27,
\]
and the minimum spin-1 and spin-2 eigenvalues are both
\[
c_{1,(2,1,1)}=c_{2,(2,2)}=4p^2(2p-3)^2/81.
\]
The exact positive difference factorizations are
\[
\begin{split}
c_{0,(4)}-c_{0,(1^4)}&=2(4p-3)^2(8p^2-12p+9)/81,\\
c_{0,(2,2)}-c_{0,(1^4)}&=8p^2(4p-3)^2/81,\\
c_{1,(3,1)}-c_{1,(2,1,1)}&=-8p(2p-3)(4p-3)^2/243.
\end{split}
\]
All are strictly positive on $0<p<1/4$; the first quadratic has negative discriminant and positive leading coefficient. For example $c_{0,(2,2)}\ge p^2/2> (16/27)p^3\ge c_{0,(1^4)}$ and $c_{0,(4)}\ge2(3/4)^4>c_{0,(1^4)}$. Also $c_{1,(3,1)}\ge3p/8>4p^2/9\ge c_{1,(2,1,1)}$. Inserting physical spin dimensions $2,9,5$ in (4.5) proves
\[
\boxed{\alpha_*(K_{4,p})=\frac{8p^2(16p^2-72p+63)}{81},\quad0<p<1/4.}\tag{5.2}
\]
An explicit dual certificate is $Y_*=2\Pi_{0,(1^4)}+\Pi_{1,(2,1,1)}+\tfrac12\Pi_{2,(2,2)}$. The script verifies $\operatorname{Tr}_AY_*=I_B$ and $\operatorname{Tr}CY_*=\alpha_*$ exactly. The feasible primal is $G_*=c_{0,(1^4)}\Pi_0^B+c_{1,(2,1,1)}(\Pi_1^B+\Pi_2^B)$, certified by the three positive differences above. Thus the same symbolic certificate provides both sides of the SDP optimum.

It is strictly increasing on this interval, tends to zero quadratically, and has supremum $23/81$ at $p=1/4$. The elementary lower bound $(4p/3)^4$ is therefore not sharp even in power of $p$ for this block.

### 6. All-$n$ exponential obstruction to uniform exact environment recovery

For even $n$, let $k=\lfloor n/4\rfloor$ and $r=n-4k\in\{0,2\}$. The product of $k$ complete four-spin singlets and, if $r=2$, a fixed two-spin singlet is a legal subspace of the **complete** $A_n$.

Restricting $K_{n,p}$ to this subspace gives $K_{4,p}^{\otimes k}$ tensored with a channel with one-dimensional input. A one-dimensional input has $\alpha_*=1$, since it can always be prepared on success probability one. Thus (3.6) and (3.7) give
\[
\boxed{
(4p/3)^n\le\alpha_*(K_{n,p})
\le\left[\frac{8p^2(16p^2-72p+63)}{81}\right]^{\lfloor n/4\rfloor}.
}\tag{6.1}
\]
Uniformly on a declared compact interval $I$,
\[
\boxed{\alpha_*(K_{n,p})\le a_I^{\lfloor n/4\rfloor},
\quad a_I=\frac{8p_+^2(16p_+^2-72p_++63)}{81}<23/81<1.}\tag{6.2}
\]
This is a genuine all-$n$ limitation. It rules out constant- or inverse-polynomial-probability exact reconstruction of the **entire** logical input from the environment as a shortcut. It does not rule out state-dependent or approximate recovery, and it does not bound $G_n$. Together with (2.3), it separates two facts: the largest generalized likelihood threshold is preserved exactly, but an input-independent branch which recovers all its mass is exponentially rare.

### 7. Actual-model endpoint positive curvature

Write $r_p=4p/3$. The all-replacement branch of the true depolarizing channel gives, for any $m$-spin input,
\[
\mathcal N_p^{\otimes m}(\rho)\ge\nu_m I_{2^m},\qquad\nu_m=(2p/3)^m.
\tag{7.1}
\]
For $F=K_{n,p}\otimes K_{n,p}$, take a maximally entangled logical pure state $\tau=|\Phi_d\rangle\langle\Phi_d|$, $\beta=I_D/D$, $D=d^2$ and $X=\tau-\beta$. Along $\rho_s=\beta+sX$,
\[
J_{\rho_s}(X)=\frac1{\ln2}\left[
\frac{(D-1)^2}{D(1+(D-1)s)}+\frac{D-1}{D(1-s)}\right].
\tag{7.2}
\]
For every faithful $\omega\ge\nu I$, spectral divided differences give $J_\omega(Y)\le\|Y\|_2^2/(\nu\ln2)$. Trace-norm contraction and $\|X\|_1\le2$ give
\[
J_{F\rho_s}(FX)\le\frac4{\nu_{2n}\ln2}.
\]
The environment term is nonnegative, so the actual signed kernel satisfies
\[
\boxed{q_s\ge\frac1{\ln2}\left[\frac{D-1}{D(1-s)}-\frac8{\nu_{2n}}\right]\longrightarrow+\infty.}\tag{7.3}
\]
This applies to every fixed $p>0$ and every even $n\ge4$, on the complete actual singlet model. Hence a universal pointwise inequality $q_s\le0$, or any finite state-uniform bound on $q_s$, is false. The weighted integral $(1-s)q_s$ can remain finite; no counterexample to the deficit-compensated master follows.

### 8. Explicit extensive positive interaction that is paid by local deficits

The following gives a uniform analytic witness without numerics. On $A_4$, choose any orthogonal logical pure states $|0\rangle,|1\rangle$ and
\[
\rho_q=(1-q)|0\rangle\langle0|+q|1\rangle\langle1|.
\]
Let $B_i=K_{4,p}(|i\rangle\langle i|)$ and $E_i=K^c_{4,p}(|i\rangle\langle i|)$. For pure inputs $S(B_i)=S(E_i)$; therefore
\[
t_K(\rho_q)=2\chi_B(q)-2\chi_E(q)-h_2(q)\le2\chi_B(q)-h_2(q).
\]
The exact relative-entropy identity
\[
\chi_B(q)=qD(B_1\|B_0)-D((1-q)B_0+qB_1\|B_0)
\]
shows $\chi_B(q)\le qD(B_1\|B_0)$. By (7.1), $B_0\ge(2p_-/3)^4I$ and
\[
D(B_1\|B_0)\le C_I=4\log_2\frac3{2p_-}.
\]
Choose
\[
\boxed{q_I=2^{-(2C_I+1)}=\tfrac12(2p_-/3)^8>0.}\tag{8.1}
\]
Since $h_2(q)\ge q\log_2(1/q)$, uniformly for every $p\in I$,
\[
\boxed{t_{K_{4,p}}(\rho_{q_I})\le-q_I.}\tag{8.2}
\]
Place $k=\lfloor n/4\rfloor$ such states in the legal product singlet subspace, with a pure two-spin singlet if needed. The resulting local input $\rho^{(n)}$ has $t_K(\rho^{(n)})\le-kq_I$. Purify each two-eigenvalue factor across the two macroscopic input blocks by
\[
|\Psi_q\rangle=\sqrt{1-q}|00\rangle+\sqrt q|11\rangle,
\]
and tensor these purifications. The joint $\tau$ is pure, so $t_F(\tau)=0$. Consequently
\[
\boxed{\Xi(\tau)=-2t_K(\rho^{(n)})\ge2kq_I=\Omega_I(n).}\tag{8.3}
\]
But its exact compensated value is
\[
\Xi-\delta_1-\delta_2=-2a_n\le0.
\tag{8.4}
\]
Thus positive interaction can be extensive in the actual all-$n$ model. Removing the local-deficit payment is not a viable simplification. This witness also proves $t_{K_4}$ is not concave for any positive $p$, since its pure endpoints both have score zero while a mixture has negative score.

### 9. The first remaining physical comparison

The results locate a sharper problem but do not solve it. At high likelihood threshold $\gamma$, the actual complement has exactly the input's threshold set, and its mass is governed by the constrained matrix interval $0\le M\le C\otimes C$. The receiver tests belong to $(K\otimes K)^\dagger[0,I]$. The missing input is a comparison of the **signed integrated** advantage of these two test families against legal, externally reoptimized local comparisons, retaining the same $\tau$ and product marginal reference throughout.

Neither covariance alone, the scalar bound $\lambda_{\min}C$, the exact-recovery probability $\alpha_*$, nor separate positive bounds on the three BKM terms provide this compensation. A successful proof must use how all weight-$k$ Gram blocks in (4.2) act on the same input likelihood subspaces, or establish a weaker state-dependent approximate recovery/entropy inequality with an explicit dyadically sufficient cost. No such bound is claimed here.


---

## 附录 D：外部比较、准备代价与平坦态转移

Date: 2026-10-23. All logarithms and entropies are in bits. This file proves
several auxiliary theorems; it **does not prove an effective tail bound for
\(T_G\)**. The actual weighted cross-channel inequality in §7 remains open.
No claim of literature priority is made for the elementary ingredients.

### 0. Model and scope

Let \(A_n\) be the full even-\(n\) qubit spin-zero singlet space,
\[
d_n=\dim A_n=\frac1{n/2+1}\binom n{n/2},\qquad
K=K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n},
\]
where
\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\]
The parameter \(p\) is the total nonidentity Pauli probability. The environment
is the complete true complement. For any channel \(F:A\to B\),
\[
t_F(\rho)=2S(F\rho)-2S(F^c\rho)-S(\rho),\quad
a_F=\max_\rho t_F(\rho),\quad \delta_F(\rho)=a_F-t_F(\rho).
\tag{C25.0}
\]
The same-channel conditions in this file are essential. The theorems on
preparation ensembles do not apply to an environment branch whose residual
channel has changed.

For \(F=K\otimes K\), joint input \(\tau\), and marginals \(\tau_i\), put
\[
\begin{split}
\Xi(\tau)&=I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2),\\
g(\tau)&=t_F(\tau)-2a_K
=\Xi(\tau)-\delta_K(\tau_1)-\delta_K(\tau_2).
\end{split}\tag{C25.1}
\]
Then \(G_n=\sup_\tau g(\tau)\). All identities below preserve the physical
channel and include its complete environment.

### 1. A whole-ensemble external-regret theorem

**Theorem C25.1 (one payment for a true preparation ensemble).**
Let \(\beta=\sum_j q_j\sigma_j\) be any finite ensemble on the input of one
fixed channel \(F\). Define the input and output Holevo informations
\[
\chi_A=S(\beta)-\sum_jq_jS(\sigma_j),\quad
\chi_B=S(F\beta)-\sum_jq_jS(F\sigma_j),\quad
\chi_E=S(F^c\beta)-\sum_jq_jS(F^c\sigma_j).
\]
Then
\[
\sum_jq_j\delta_F(\sigma_j)
=\delta_F(\beta)+2\chi_B-2\chi_E-\chi_A,
\tag{C25.2}
\]
and consequently
\[
\boxed{\delta_F(\beta)-3\chi_A
\le\sum_jq_j\delta_F(\sigma_j)
\le\delta_F(\beta)+\chi_A.}
\tag{C25.3}
\]
In particular \(\chi_A=I(J:A)\le H(J)\). If a preparation is produced by
a tree, apply (C25.2) to the complete leaf ensemble: its total charge is
\(I(J_{\rm leaf}:A)\), not the sum of repeatedly charged residual input
divergences at every node.

*Proof.* Expand all three entropies in (C25.0), obtaining
\[
t_F(\beta)-\sum_jq_jt_F(\sigma_j)=2\chi_B-2\chi_E-\chi_A.
\]
Subtracting from the same ceiling \(a_F\) gives (C25.2). For the cq state
\(\sum_jq_j|j\rangle\langle j|\otimes\sigma_j\), ordinary data processing
applied separately to \(F\) and \(F^c\) gives
\(0\le\chi_B,\chi_E\le\chi_A\). Thus the right side's correction lies in
\([-3\chi_A,\chi_A]\). Finally \(\chi_A=I(J:A)\le H(J)\). No convexity
of \(t_F\), stationarity of \(\beta\), or optimality of its marginals was
assumed. ∎

**Corollary C25.2 (common-root joint preparation).**
For any \(\tau=\sum_jq_j\sigma_j\) on \(A_n\otimes A_n\), let
\(\sigma_{ij}=\operatorname{Tr}_{3-i}\sigma_j\). Then
\[
\sum_jq_j[\delta_K(\sigma_{1j})+\delta_K(\sigma_{2j})]
\le\delta_K(\tau_1)+\delta_K(\tau_2)+\chi_{A_1}+\chi_{A_2}.
\tag{C25.4}
\]
More importantly, retain the signed cancellation before bounding:
\[
\boxed{g(\tau)=\sum_jq_jg(\sigma_j)
+2\chi_{B_1B_2}-2\chi_{E_1E_2}-\chi_{A_1A_2}.}
\tag{C25.5}
\]
Hence
\[
g(\tau)\le\sum_jq_jg(\sigma_j)+\chi_{A_1A_2}
\le\max_jg(\sigma_j)+H(J).
\tag{C25.6}
\]
Proof: apply Theorem C25.1 to the same fixed product channel \(F\), with
ceiling \(2a_K\); the algebra does not require that ceiling to be optimal
for \(F\). Equation (C25.4) follows from its marginal applications. ∎

Thus there is a legal way to transfer external local deficits through a
low-information input preparation. It does **not** say that the resulting
branch channels are the original channel if one instead conditions its
bath, nor that the branch inputs become near-optimal.

### 2. A computable external Gibbs improvement, without a global-convergence claim

Let \(\beta>0\) on the allowed input space. Output logarithms below act on
the fixed output supports generated from that input space. Set
\[
M_{F,\beta}=\log_2\beta+2F^{c\dagger}\log_2(F^c\beta)
-2F^\dagger\log_2(F\beta).
\tag{C25.7}
\]
The trace and differential satisfy
\[
\operatorname{Tr}\beta M_{F,\beta}=t_F(\beta),\qquad
dt_F(\beta)[Y]=\operatorname{Tr}YM_{F,\beta}
\quad(\operatorname{Tr}Y=0).
\]
For every \(\rho\), direct expansion of relative entropies gives
\[
\begin{split}
t_F(\rho)-t_F(\beta)-\operatorname{Tr}(\rho-\beta)M_{F,\beta}
={}&D(\rho\Vert\beta)+2D(F^c\rho\Vert F^c\beta)
-2D(F\rho\Vert F\beta).
\end{split}\tag{C25.8}
\]
Input-to-receiver DPI makes the remainder at least \(-D(\rho\Vert\beta)\).
Therefore
\[
t_F(\rho)\ge t_F(\beta)+\operatorname{Tr}(\rho-\beta)M_{F,\beta}
-D(\rho\Vert\beta).
\tag{C25.9}
\]

**Theorem C25.3 (legal Gibbs improvement).** Define
\[
z_\beta=\operatorname{Tr}2^{\log_2\beta+M_{F,\beta}},\qquad
\beta^+=\frac{2^{\log_2\beta+M_{F,\beta}}}{z_\beta},\qquad
v_F(\beta)=\log_2z_\beta-t_F(\beta).
\tag{C25.10}
\]
Then
\[
\boxed{0\le v_F(\beta)=D(\beta\Vert\beta^+)
\le t_F(\beta^+)-t_F(\beta)\le\delta_F(\beta).}
\tag{C25.11}
\]
For a sequence \(\beta_{r+1}=\beta_r^+\),
\[
\sum_{r=0}^{m-1}D(\beta_r\Vert\beta_{r+1})
\le t_F(\beta_m)-t_F(\beta_0)\le\delta_F(\beta_0).
\tag{C25.12}
\]
Thus (C25.10) is an explicit local reoptimization witness, with a genuinely
telescoping budget and no unknown \(G_n\) or regularized capacity in its
definition. It is not guaranteed to recover all of the deficit.

*Proof.* The logarithm of \(\beta^+\) is
\(\log_2\beta+M_{F,\beta}-(\log_2z_\beta)I\), even when the two summands do
not commute. This gives
\[
D(\beta\Vert\beta^+)=\log_2z_\beta-\operatorname{Tr}\beta M_{F,\beta}
=v_F(\beta)\ge0.
\]
The Gibbs variational principle, or just nonnegativity of
\(D(\rho\Vert\beta^+)\), shows that the maximum of the right side of
(C25.9) is \(\log_2z_\beta\), attained by \(\rho=\beta^+\).
This proves the middle inequality. The last inequality is the definition
of \(a_F\); summation proves (C25.12). More explicitly, (C25.8) gives
\[
\begin{split}
t_F(\beta^+)-t_F(\beta)-D(\beta\Vert\beta^+)
=2\{D(\beta^+\Vert\beta)-D(F\beta^+\Vert F\beta)
+D(F^c\beta^+\Vert F^c\beta)\}\ge0.
\end{split}\tag{C25.13}
\]
This identity also verifies all signs. ∎

For a product reference,
\[
M_{F_1\otimes F_2,\beta_1\otimes\beta_2}
=M_{F_1,\beta_1}\otimes I+I\otimes M_{F_2,\beta_2}.
\]
Consequently the Gibbs map factorizes exactly. A product initialization
never explores an entangled input, regardless of the number of these
steps. A rank-deficient initialization must first be regularized if one
wants to explore states outside its support; optimizing only within that
support does not certify the full external optimum.

### 3. Actual singlet symmetry makes the first-order witness blind to linear regret

**Theorem C25.4 (symmetric stationary state with extensive actual regret).**
Let \(\omega_n=I_{A_n}/d_n\). For every physical parameter \(0<p<1/4\),
\[
M_{K,\omega_n}=t_K(\omega_n)I_{A_n},\qquad
\omega_n^+=\omega_n,\qquad v_K(\omega_n)=0.
\tag{C25.14}
\]
Nevertheless, write
\[
H_4(p)=h_2(p)+p\log_2 3.
\]
Then
\[
\boxed{\delta_K(\omega_n)\ge
[2H_4(p)-1]n-3\log_2(n+1)-3\log_2(n/2+1).}
\tag{C25.15}
\]
In particular, uniformly for \(p\in[1/8,1/4)\) and every even \(n\ge128\),
\[
\delta_K(\omega_n)>n/8,
\tag{C25.16}
\]
while its explicit first-order witness is identically zero. The interval
is an analytic illustration, not a restriction to a diagnostic value
\(p=1/5\). More generally (C25.15) is extensive on every parameter compact
set on which \(H_4(p)>1/2\).

*Proof of stationarity.* Schur-Weyl duality identifies the action of
\(S_n\) on the full singlet with the irreducible Specht representation
of shape \((n/2,n/2)\). Denote it by \(D_g\). Physical product depolarizing
noise is permutation covariant. Its full Pauli Stinespring isometry
\[
W=\sum_P\sqrt{w_P}\,PV_n\otimes|P\rangle,
\qquad w_P=(1-p)^{n-|P|}(p/3)^{|P|},
\]
satisfies
\[
WD_g=(U_g^B\otimes U_g^E)W,
\]
where \(U_g^B\) permutes the physical output spins and \(U_g^E\) permutes
the Pauli-word labels. Hence the two outputs of \(\omega_n\), their
support logarithms, and their adjoint pullbacks are covariant. In
particular \(M_{K,\omega_n}\) commutes with all \(D_g\). Irreducibility
and Schur's lemma imply it is a scalar; its expectation fixes that scalar
to \(t_K(\omega_n)\). Substitution into (C25.10) proves (C25.14).

*Proof of the regret lower bound.* Every one-spin marginal of every input
supported in the full singlet is \(I_2/2\): it is invariant under the
fundamental irreducible \(SU(2)\) action. Let \(R\) purify such an input.
Using the mutual-information chain rule and DPI, for each \(j\),
\[
\begin{split}
I(R:B_j\mid B_{<j})
&=I(RB_{<j}:B_j)-I(B_{<j}:B_j)\\
&\le I(RB_{<j}:B_j)
\le I(RA_{\ne j}:B_j)
=2-H_4(p).
\end{split}
\tag{C25.17}
\]
Here the state on \(RA_{\ne j}B_j\) is formed by applying only the \(j\)-th
physical channel to the original purification; tracing and noisy
processing of its other inputs produces \(RB_{<j}B_j\). The last equality
uses that \(RA_{\ne j}\) purifies \(I_2/2\): the one-use reference-output
state is Bell-diagonal with probabilities \((1-p,p/3,p/3,p/3)\).
Thus
\[
I(R:B^n)\le n[2-H_4(p)].
\]
Since \(t_K(\rho)=2I(R:B^n)-3S(\rho)\),
\[
t_K(\omega_n)\le 2n[2-H_4(p)]-3\log_2d_n.
\tag{C25.18}
\]
The elementary central-binomial estimate
\(\binom n{n/2}\ge2^n/(n+1)\) implies
\[
\log_2d_n\ge n-\log_2(n+1)-\log_2(n/2+1).
\]
Finally \(a_K\ge0\), because every pure input has \(t_K=0\). Combining
these statements gives (C25.15).

For the explicit range in (C25.16), \(H_4\) is increasing for \(p<3/4\).
Also
\[
H_4(1/8)=3-\frac78\log_2 7+\frac18\log_2 3>\frac{23}{32},
\]
where the strict inequality is exactly the integer inequality
\(81\cdot2^{73}>7^{28}\). Hence the leading coefficient in (C25.15)
exceeds \(7/16\). At \(n=128\),
\[
3\log_2[(129)(65)]<40=\frac5{16}\,128,
\]
certified by \((129\cdot65)^3<2^{40}\). The function
\[
\frac5{16}n-3\log_2[(n+1)(n/2+1)]
\]
is increasing for \(n\ge128\): its derivative is
\(5/16-(3/\ln2)[1/(n+1)+1/(n+2)]>0\), even with
the crude bound \(\ln2>1/2\). This proves (C25.16). ∎

**Corollary C25.5 (all deterministic equivariant updates have this blind spot).**
If a deterministic map \(\mathcal U\) from singlet input states to input
states satisfies
\[
\mathcal U(D_g\rho D_g^\dagger)=D_g\mathcal U(\rho)D_g^\dagger
\quad(g\in S_n),
\]
then \(\mathcal U(\omega_n)=\omega_n\). This follows directly from
irreducibility and trace one. Thus merely changing the first-order
algorithm while preserving deterministic equivariance does not fix the
problem. External optimization must allow a genuine symmetry-breaking
choice or retain a set/ensemble of choices before averaging.

There are legal finite improvements: any pure input \(\psi\) satisfies
\(t_K(\psi)=0\), so when (C25.15) is positive the jump from \(\omega_n\)
to \(\psi\) improves the score extensively. Along
\(\rho_s=(1-s)\omega_n+s\psi\), the first derivative at zero is zero,
but the exact second-derivative identity gives
\[
-t_K(\omega_n)=\int_0^1(1-s)
\{J_{\rho_s}(Y)+2J_{K^c\rho_s}(K^cY)-2J_{K\rho_s}(KY)\}\,ds,
\quad Y=\psi-\omega_n.
\tag{C25.19}
\]
This is an actual local finite-ray source of positive integrated
curvature. All component integrals are finite by the relative-entropy
formula and DPI from the faithful input \(\omega_n\); no smallest-output-
eigenvalue assumption is needed. It shows concretely why a useful
external payment may require finite spectral excursions or true
curvature information rather than stationarity.

### 4. Low-information preparation cannot universally remove external regret

**Theorem C25.6 (linear information cost of preparing near-optimal branches).**
For every exact preparation \(\omega_n=\sum_jq_j\sigma_j\),
\[
\chi_A\ge\frac{\delta_K(\omega_n)-\sum_jq_j\delta_K(\sigma_j)}3.
\tag{C25.20}
\]
In the analytic range of (C25.16), if the average branch deficit is at
most \(n/16\), then
\[
I(J:A_n)=\chi_A>n/48.
\tag{C25.21}
\]
More generally, at any fixed parameter with \(H_4(p)>1/2\), average
\(o(n)\) branch deficit forces
\[
\liminf_{n\to\infty}\frac{\chi_A}{n}
\ge\frac{2H_4(p)-1}{3}>0.
\tag{C25.22}
\]
*Proof.* Rearrange the lower bound of (C25.3), then use (C25.15)--(C25.16).
The logarithmic dimension terms vanish after division by \(n\). ∎

This is an actual-model obstruction to a proposed universal preliminary
step of “use an \(O(\log n)\)-information input ensemble and make all
local branches near-optimal.” It is not a counterexample to the desired
signed-gain inequality. A successful converse can instead keep and spend
the original extensive \(\delta_i\); it must not pretend to erase them
at negligible cost.

### 5. Which spectral preparations preserve the root and which do not

**Lemma C25.7 (exact local-shell compatibility criterion).** Let
\(Q_{ij}\) be orthogonal spectral-shell projectors for marginal \(\tau_i\),
and \(Q_{jk}=Q_{1j}\otimes Q_{2k}\). There is an exact ensemble
\(\tau=\sum_{jk}q_{jk}\sigma_{jk}\), with each \(\sigma_{jk}\) supported in
\(Q_{jk}\), if and only if
\[
\tau=\sum_{jk}Q_{jk}\tau Q_{jk}.
\tag{C25.23}
\]
*Proof.* A state supported in one orthogonal block has no off-block
matrix elements; summing preserves that property. Conversely, if
(C25.23) holds, take \(q_{jk}=\operatorname{Tr}Q_{jk}\tau\) and normalize
the nonzero blocks. ∎

For an actual permitted counterexample to automatic compatibility,
choose any two orthonormal singlet vectors \(u,v\) (possible at even
\(n\ge4\)) and
\[
|\Psi_\lambda\rangle=\sqrt\lambda\,|u,u\rangle+
\sqrt{1-\lambda}\,|v,v\rangle,\qquad\lambda\ne\tfrac12.
\]
If the marginal shells separate \(u\) and \(v\), its off-diagonal
\(|u,u\rangle\langle v,v|\) term violates (C25.23). The root-preserving
Bayesian/HJW construction
\[
q_j\sigma_j=\tau^{1/2}Q_j\tau^{1/2}
\]
does always sum to \(\tau\), but it does not preserve the shell support.
For this pure \(\tau\), every nonzero \(\sigma_j\) is \(\tau\) itself.

Nor can branch product references silently replace the original one.
For a general preparation, put \(\beta_j=\sigma_{1j}\otimes\sigma_{2j}\)
and \(\beta=\tau_1\otimes\tau_2\). Exactly,
\[
\sum_jq_j\beta_j-\beta
=\sum_jq_j(\sigma_{1j}-\tau_1)\otimes(\sigma_{2j}-\tau_2).
\tag{C25.24}
\]
The right side need not vanish; a half-half mixture of \(|u,u\rangle\)
and \(|v,v\rangle\) already gives a counterexample. Thus (C25.5) is a
whole signed-entropy transfer. It does not justify an equality between
the individual hockey-stick functions at each \(\gamma\).

### 6. High-threshold reduction with all external deficits retained

For states \(\rho,\sigma\), let
\[
E_\gamma(\rho\Vert\sigma)=\operatorname{Tr}(\rho-\gamma\sigma)_+,
\quad\gamma\ge1.
\]
We use the primary integral representation of quantum relative entropy
(Frenkel; Hirche--Tomamichel),
\[
D(\rho\Vert\sigma)=\frac1{\ln2}\int_1^\infty
\left[\frac{E_\gamma(\rho\Vert\sigma)}\gamma+
\frac{E_\gamma(\sigma\Vert\rho)}{\gamma^2}\right]d\gamma.
\tag{C25.25}
\]
For \(\beta=\tau_1\otimes\tau_2\), write
\[
H_\gamma(\tau)=E_\gamma(\tau\Vert\beta)
+2E_\gamma(F^c\tau\Vert F^c\beta)
-2E_\gamma(F\tau\Vert F\beta),
\]
\[
\mathcal H_\Gamma(\tau)=\frac1{\ln2}\int_\Gamma^\infty
\frac{H_\gamma(\tau)}\gamma\,d\gamma,\qquad
L_\Gamma=3\log_2\Gamma+\frac3{\ln2}.
\tag{C25.26}
\]
The support of \(\tau\) lies in that of its product of marginals, so the
integrals are finite by input DPI. Since \(0\le E_\gamma\le1\), the
signed combination lies in \([-2,3]\). Its removed forward interval
contributes at most \(3\ln\Gamma\), and its entire reverse part at most
\(3\). Thus
\[
|\Xi(\tau)-\mathcal H_\Gamma(\tau)|\le L_\Gamma.
\tag{C25.27}
\]
This inequality is uniform in blocklength and parameters; it is a
truncation estimate, not a bound for the remaining signed tail.

Let \(r_\Gamma(\tau)=\mathcal H_\Gamma(\tau)-\delta_K(\tau_1)-\delta_K(\tau_2)\).
Combining (C25.5) and (C25.27), any true preparation obeys
\[
r_\Gamma(\tau)\le\sum_jq_jr_\Gamma(\sigma_j)+\chi_{A_1A_2}+2L_\Gamma.
\tag{C25.28}
\]
This transfer permits each branch to use its own true product of
marginals, but only after integrating the signed information and paying
the stated errors. It is not a pointwise cone replacement.

#### 6.1 Explicit reduction to globally flat projectors

For completeness we give a fully explicit closure interface. The fact
that global spectral flattening costs \(O(\log n)\) is compatible with
earlier rounds' flat-code normal forms; the point here is retaining the
true external deficits and the high-threshold signed remainder in that
normal form.

Let \(D=d_n^2\le2^{2n}\), and choose \(0<\eta,\epsilon\le1/2\). Discard only
as a separately retained branch the eigenspaces of \(\tau\) with
eigenvalue below \(\eta/D\). Their total weight \(q_0\le\eta\). Partition
the remaining spectrum into geometric intervals of ratio at most
\(1+\epsilon\). There are at most
\[
m=\left\lceil\frac{\ln(D/\eta)}{\ln(1+\epsilon)}\right\rceil
\tag{C25.29}
\]
nonzero intervals. The resulting exact, root-compatible preparation is
\[
\tau=q_0\sigma_0+\sum_{j=1}^m q_j\sigma_j.
\]
If \(P_j\) supports the \(j\)-th spectral interval, put
\(\pi_j=P_j/\operatorname{rank}P_j\). The ratio bound implies
\(\frac12\|\sigma_j-\pi_j\|_1\le\epsilon\). The input-label cost is at
most \(\log_2(m+1)\).

We use the elementary entropy continuity bound
\[
|S(\rho)-S(\sigma)|\le e\log_2 d+g_2(e),\qquad
g_2(e)=(1+e)\log_2(1+e)-e\log_2e,
\tag{C25.30}
\]
where \(e=\frac12\|\rho-\sigma\|_1\). One self-contained proof writes
\(\rho-\sigma=e(\zeta_+-\zeta_-)\) and compares the entropy of
\((\rho+e\zeta_-)/(1+e)=(\sigma+e\zeta_+)/(1+e)\), using the lower and
upper entropy bounds for a binary mixture. The dimensions of the product
channel's input, receiver, and full Pauli bath are at most
\(2^{2n},2^{2n},2^{4n}\), respectively. Trace distance contracts through
each channel. Consequently
\[
|t_F(\sigma_j)-t_F(\pi_j)|\le14n\epsilon+5g_2(\epsilon).
\tag{C25.31}
\]

**Theorem C25.8 (sufficient flat-state high-tail theorem, with explicit transfer).**
Suppose a proven uniform estimate for all nonzero projectors
\(P\subset A_n\otimes A_n\) is
\[
\mathcal H_{\Gamma_n}(P/\operatorname{rank}P)
\le\delta_K(\pi_1)+\delta_K(\pi_2)+h_n^{\rm flat},
\quad\pi=P/\operatorname{rank}P.
\tag{C25.32}
\]
Then
\[
\boxed{G_n\le(h_n^{\rm flat})_++L_{\Gamma_n}
+\log_2(m+1)+14n\epsilon+5g_2(\epsilon)+2n\eta.}
\tag{C25.33}
\]
No marginal flatness or local optimality is assumed.

*Proof.* By (C25.27), (C25.32) implies \(g(\pi_j)\le h_n^{\rm flat}+L_\Gamma\).
By (C25.31), the same bound for \(g(\sigma_j)\) has the additional
continuity cost. For the retained low-spectrum branch,
\(g(\sigma_0)\le t_F(\sigma_0)\le S(\sigma_0)\le\log_2D\le2n\), since
\(a_K\ge0\) and \(t_F=S-2I(R:E)\). Apply (C25.6), retain its single
common input-label charge, and use \(q_0\le\eta\). Taking the supremum
over \(\tau\) proves the result. ∎

Set \(\eta=\epsilon=n^{-2}\), \(\Gamma_n=n^c\) for fixed \(c>0\).
For \(n\ge2\), (C25.29) gives \(m\le3n^3\), hence
\(\log_2(m+1)\le3\log_2n+2\). Indeed
\(\ln(Dn^2)\le(2\ln2+1)n<\frac{12}5n\), whereas
\(\ln(1+n^{-2})\ge\frac45n^{-2}\). Therefore
\[
G_n\le(h_n^{\rm flat})_++A\log_2n+B+\frac{16}{n}+5g_2(n^{-2}),
\quad A=3(1+c),\quad B=2+\frac3{\ln2}.
\tag{C25.34}
\]
All transfer terms are explicitly dyadically summable. In fact
\(g_2(n^{-2})\le n^{-2}(2\log_2n+2)\), and their contribution to
\(\sum_{j\ge0}G_{2^jn}/(2^{j+1}n)\) is at most
\[
\boxed{
\frac{A(\log_2n+1)+B}{n}
+\frac{32}{3n^2}
+\frac{40(\log_2n+1)}{7n^3}
+\frac{40}{49n^3}.}
\tag{C25.35}
\]
This is a computable convergence error for the **transfer**, not for the
still unproved physical flat-state bound \(h_n^{\rm flat}\).

#### 6.2 The finite-band version supplied by the root analysis

The common root's `../root/TESTING_BAND.md` strengthens the high-threshold
description to the finite band
\[
\mathcal B_{n,\Gamma}(\tau)=\frac1{\ln2}\int_\Gamma^{\Gamma d_n^2}
\frac{H_\gamma(\tau)}\gamma\,d\gamma.
\]
The bound used in the external-regret interface is
\[
|\Xi(\tau)-\mathcal B_{n,\Gamma}(\tau)|
\le C_{n,\Gamma}:=L_\Gamma+\frac{3(d_n^2-1)}{2\Gamma d_n^2\ln2}
\le L_\Gamma+\frac3{2\Gamma\ln2}.
\tag{C25.37}
\]
It does not assert a uniform \(D_{\max}(\tau\Vert\tau_1\otimes\tau_2)\)
cutoff. Such a cutoff is false for nearly singular entangled pure
states. Rather, the discarded testing **mass** has a dimension budget.
For clarity, the budget can be checked directly. Write
\(X=\tau-\beta\), \(\beta=\tau_1\otimes\tau_2\), on their common marginal
support. The natural-unit BKM form obeys
\[
g_\beta(X)\le\operatorname{Tr}(\beta^{-1/4}\tau\beta^{-1/4})^2-1
\le r_1r_2-1\le d_n^2-1.
\]
The first inequality follows from
\((\ln a-\ln b)/(a-b)\le1/\sqrt{ab}\). For the second, set
\(Y=\beta^{-1/4}\tau\beta^{-1/4}\ge0\) and use
\(\operatorname{Tr}Y^2\le(\operatorname{Tr}Y)^2\). If the marginal
eigenvalues are \(\lambda_i,\mu_j\), and
\(p_{ij}=\langle ij|\tau|ij\rangle\), Cauchy--Schwarz gives
\[
\operatorname{Tr}Y=\sum_{ij}\frac{p_{ij}}{\sqrt{\lambda_i\mu_j}}
\le\sqrt{\Big(\sum_{ij}\frac{p_{ij}}{\lambda_i}\Big)
\Big(\sum_{ij}\frac{p_{ij}}{\mu_j}\Big)}=\sqrt{r_1r_2}.
\]
The same primary testing-integral theorem at \(\alpha=2\) yields
\[
g_\beta(X)=2\int_1^\infty
[E_\gamma(\tau\Vert\beta)+\gamma^{-3}E_\gamma(\beta\Vert\tau)]d\gamma.
\]
Consequently the input forward tail above \(\Lambda\) is at most
\((d_n^2-1)/(2\Lambda\ln2)\). Testing DPI and the signed coefficient
bound \(|H_\gamma|\le3E_\gamma(\tau\Vert\beta)\), with
\(\Lambda=\Gamma d_n^2\), prove (C25.37).

Every same-root preparation statement and flat-state closure theorem in
§6 remains true with \(\mathcal H\) replaced by \(\mathcal B\) and
\(L_\Gamma\) replaced by \(C_{n,\Gamma}\). In particular, proving
\[
\mathcal B_{n,n^c}(\pi)\le\delta_K(\pi_1)+\delta_K(\pi_2)
+h_n^{\rm flat}\quad\text{for every globally flat }\pi
\tag{C25.38}
\]
would imply (C25.34), with the additional explicit term
\(3/(2n^c\ln2)\). Its dyadic contribution is at most
\[
\frac{3}{4\ln2\,(1-2^{-1-c})}\,n^{-1-c}.
\tag{C25.39}
\]
This is a finite-band **sufficient condition**, not a proof of the
remaining \(h_n^{\rm flat}\). It also makes clear that local finite-ray
witnesses must pay the full signed band, rather than merely match
threshold supports at the endpoint.

### 7. Exact remaining physical inequality and a finite-ray variant

The role-C work leaves the following first physical question unresolved:
can the actual Pauli-weighted singlet kernel prove (C25.38) with an
explicit sublinear, dyadically summable \(h_n^{\rm flat}\)? The complement
cone representation being developed by role B should be used in the
same forward comparison, with the original root and actual product
reference retained. Neither a disappearing high threshold nor a
low-information preparation that eliminates all external deficits is a
valid substitute.

A stronger, genuinely testable sufficient certificate would choose a
specified finite collection of **legal external states**
\(\{\zeta_{i,r}(P)\}_r\subset\mathcal D(A_n)\), and establish
\[
\mathcal B_{n,\Gamma_n}(\pi)\le W_1(\pi_1;P)+W_2(\pi_2;P)+h_n^{\rm flat},
\]
\[
W_i(\pi_i;P)=\max\big\{0,\max_r[t_K(\zeta_{i,r}(P))-t_K(\pi_i)]\big\}.
\tag{C25.36}
\]
Each \(W_i\le\delta_K(\pi_i)\) automatically. Its definition uses only
specified finite-block physical scores, not \(G_n\), \(R\), or a
conditioned replacement channel. The Gibbs states in §2 provide some
legal candidates, but §3 proves that they cannot be the entire family.
Pure-state jumps provide an essential explicit symmetry-breaking witness
when the marginal score is negative. The remaining difficulty is a
weighted-kernel theorem constructing enough finite-ray witnesses to pay
the positive joint high-threshold curvature for all hard flat inputs.
We have not proved that construction.

### 8. Relation to R22/R23 and what is actually new here

The modular remainder (C25.8) and the warning about conditional optimizer
regret are inherited from R23; their formulas are rederived here to make
the new statements checkable. Global flat-code normal forms also
predate this round. The role-C additions are:

1. The exact two-sided **same-channel preparation** transport and its
   single-charge signed common-root use, distinguished from bath-branch
   transport whose channels change.
2. A legal explicit Gibbs improvement and a full actual-model blindness
   theorem: full-singlet permutation symmetry fixes the maximally mixed
   input while its true external deficit is uniformly \(\Omega(n)\).
   This is stronger than a generic warning about nonconvex optimization.
3. A linear Holevo-information lower bound for any root-compatible
   preparation that tries to turn that symmetric root into near-optimal
   local inputs.
4. A high-threshold-to-flat-state sufficient theorem with an explicit
   dyadic transfer error, retaining all external deficits. Its unsolved
   physical hypothesis is stated in (C25.32), without claiming a new
   converse from a reformulation alone.

The master \(T_G\) bound remains open. These results narrow the permissible
payment mechanism: it must genuinely compare finite physical scores or
curvatures, must preserve common-root signed cancellation, and must keep
the original local deficits until they are actually spent.


---

## 附录 E：端点、全秩与近最优反例的审查

**Status.** The effective tail of the actual optimized gain remains **OPEN**. This note proves uniform, explicit reductions and actual-channel stress tests. None of the stress tests is a counterexample to the deficit-paid, integrated gain inequality. The historical operational equality is an inherited premise, not a theorem proved here.

All logarithms in entropies and relative entropies are base two. `ln` is natural. The physical channel is
\[
 N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
 \qquad p\in I=[p_-,p_+]\Subset(0,1/4).
\]
Set \(r_-=4p_-/3\). For even \(n\), \(A_n\) is the **complete** physical singlet space of dimension \(d_n=\operatorname{Cat}_{n/2}\), and \(K=N_p^{\otimes n}\operatorname{Ad}_{V_n}\). Its entire genuine complement is \(K^c\). No bath dephasing is performed.

For any input state \(\rho\),
\[
 t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho)
 =S(\rho)-2I(R:E).
\]
Define \(a_n=\max t_K\), \(b_n=\max t_{K\otimes K}\), and \(G_n=b_n-2a_n\). The optimization domains of \(b_n\) and \(a_{2n}\) differ.

For a joint input \(\tau\), let
\[
 \tau_i=\operatorname{Tr}_{3-i}\tau,\quad
 \beta=\tau_1\otimes\tau_2,\quad X=\tau-\beta,\quad
 \rho_s=(1-s)\beta+s\tau,
 \quad \delta_i=a_n-t_K(\tau_i).
\]
Write \(F=K\otimes K\), \(F^c=K^c\otimes K^c\), and
\[
 J_\omega(Y)=\frac1{\ln2}\int_0^\infty
 \operatorname{Tr}[Y(\omega+u)^{-1}Y(\omega+u)^{-1}]\,du,
\]
with inverses on the fixed support. The signed curvature is
\[
 q_s=J_{\rho_s}(X)+2J_{F^c\rho_s}(F^cX)-2J_{F\rho_s}(FX).
\]
The exact optimization identity is
\[
 G_n=\sup_\tau\left\{
 \int_0^1(1-s)q_s\,ds-\delta_1-\delta_2\right\}.
 \tag{D.1}
\]
We keep the deficits throughout.

### D.1 Fixed supports, metric monotonicity, and the sharp product-root budget

Let \(M_i=\operatorname{supp}\tau_i\), \(r_i=\dim M_i\). Positivity implies
\(\operatorname{supp}\tau\subset M_1\otimes M_2\): the expectation of each positive projector onto a marginal kernel is zero, so that projector annihilates \(\tau^{1/2}\). Thus \(\beta\) is faithful on the entire relevant input face, and \(\rho_s\) is faithful on that face for every \(s<1\). For a channel \(M\), all \(M\rho_s\), \(s<1\), are faithful on the support of \(M\beta\). This justifies every metric below without assuming a lower bound on the nonzero eigenvalues of the marginals.

For any CPTP map \(M\), relative-entropy DPI applied to \(\omega+hY\) and \(\omega\), followed by the second derivative at \(h=0\), gives
\[
 J_{M\omega}(MY)\le J_\omega(Y).
 \tag{D.2}
\]
In particular,
\[
 -J_{\rho_s}(X)\le q_s\le3J_{\rho_s}(X).
 \tag{D.3}
\]
The lower bound follows from \(J_B\le J_A\) and \(J_E\ge0\); the upper bound follows from \(J_E\le J_A\) and \(J_B\ge0\). No DPI is asserted for the signed combination itself.

**Theorem D.1 (sharp equal-rank budget).** For every finite-dimensional bipartite state \(\tau\),
\[
 \boxed{J_\beta(\tau-\beta)\le\frac{r_1r_2-1}{\ln2}.}
 \tag{D.4}
\]
When \(r_1=r_2=d\), this upper bound is attained by a maximally entangled pure \(\tau\), with \(\beta=I/d^2\). This is sharpness of the **input metric budget**, not of \(G_n\).

**Proof, including the noncommuting steps.** Diagonalize \(\beta\), with eigenvalues \(b_u>0\). In that basis,
\[
 (\ln2)J_\beta(Y)=\sum_{u,v}|Y_{uv}|^2\,c(b_u,b_v),
 \quad c(a,b)=\frac{\ln a-\ln b}{a-b},\quad c(a,a)=a^{-1}.
\]
The logarithmic mean \(L(a,b)=(a-b)/(\ln a-\ln b)\) is at least \(\sqrt{ab}\), hence \(c(a,b)\le(ab)^{-1/2}\). One direct proof sets \(a/b=e^{2z}\), so \(L(a,b)/\sqrt{ab}=\sinh z/z\ge1\).

Since \(D\ln\beta[\beta]=I\) on the support and \(\operatorname{Tr}\tau=\operatorname{Tr}\beta=1\), expanding \(Y=\tau-\beta\) yields
\[
 (\ln2)J_\beta(X)
 =\operatorname{Tr}[\tau D\ln\beta[\tau]]-1
 \le\operatorname{Tr}(\beta^{-1/4}\tau\beta^{-1/4})^2-1.
 \tag{D.5}
\]
Put \(Y=\beta^{-1/4}\tau\beta^{-1/4}\ge0\). Its eigenvalues are nonnegative, so
\(\operatorname{Tr}Y^2\le(\operatorname{Tr}Y)^2\). This is valid even when \(\tau\) and \(\beta\) do not commute.

In marginal eigenbases, write \(\tau_1=\sum_i\lambda_i|i\rangle\langle i|\), \(\tau_2=\sum_j\mu_j|j\rangle\langle j|\), and \(p_{ij}=\langle ij|\tau|ij\rangle\). The diagonal entries form a classical distribution with row sums \(\lambda_i\) and column sums \(\mu_j\). Therefore
\[
 \begin{aligned}
 \operatorname{Tr}Y
 &=\operatorname{Tr}(\tau\beta^{-1/2})
 =\sum_{i,j}\frac{p_{ij}}{\sqrt{\lambda_i\mu_j}}\\
 &\le\left(\sum_{i,j}\frac{p_{ij}}{\lambda_i}\right)^{1/2}
       \left(\sum_{i,j}\frac{p_{ij}}{\mu_j}\right)^{1/2}
 =\sqrt{r_1r_2}.
 \end{aligned}
 \tag{D.6}
\]
Combining (D.5)–(D.6) proves the claim. For maximally entangled \(\tau\), \(\beta=I/d^2\), and
\(\operatorname{Tr}X^2=1-d^{-2}\), giving equality. \(\square\)

**Lemma D.2 (metric along the mixture).** For \(s<1\),
\[
 J_{\rho_s}(X)\le\frac{J_\beta(X)}{1-s}.
 \tag{D.7}
\]
Use the flagged reference \(\Omega=(1-s)\beta\oplus s\tau\) and tangent \(Y=X\oplus0\). The tangent has trace zero and is supported in the first, faithful block. Forgetting the flag maps \((\Omega,Y)\) to \((\rho_s,X)\). By (D.2) and homogeneity of the metric,
\(J_{\rho_s}(X)\le J_\Omega(Y)=(1-s)^{-1}J_\beta(X)\).
This proof avoids any unproved operator-order assertion about a noncommutative logarithmic derivative. \(\square\)

Consequently the early signed integral obeys
\[
 -\frac{\eta(r_1r_2-1)}{\ln2}
 \le\int_0^\eta(1-s)q_s\,ds
 \le\frac{3\eta(r_1r_2-1)}{\ln2}.
 \tag{D.8}
\]
For the actual channel, \(r_1r_2\le d_n^2\). Thus arbitrarily nearly pure states do not require an assumed spectral gap. The cost of a uniform early cutoff is controlled by the **known dimension**. A cutoff of order \(d_n^{-2}\) is exponentially small in \(n\); this is not a polynomial-time evaluation theorem.

### D.2 The singular terminal endpoint costs only a dimension-free logarithm

**Theorem D.3 (exact terminal payment).** For any states \(\tau,\beta\) with \(\operatorname{supp}\tau\subset\operatorname{supp}\beta\), any channel \(M\), and \(s_0\in(0,1)\),
\[
 \boxed{\int_{s_0}^1(1-s)J_{M\rho_s}(MX)\,ds
 =D(M\tau\|M\rho_{s_0})\le-\log_2s_0.}
 \tag{D.9}
\]

**Proof.** For \(s<1\), differentiate \(D(M\tau\|M\rho_s)\). Since \(M\tau=M\rho_s+(1-s)MX\),
\[
 \begin{aligned}
 \frac d{ds}D(M\tau\|M\rho_s)
 &=-\frac1{\ln2}\operatorname{Tr}[M\tau D\ln(M\rho_s)[MX]]\\
 &=-(1-s)J_{M\rho_s}(MX).
 \end{aligned}
\]
The omitted first term is \(\operatorname{Tr}[M\rho_s D\ln(M\rho_s)[MX]]=\operatorname{Tr}MX=0\). Integrating to \(1-u\) and then taking \(u\downarrow0\) is legitimate because \(\rho_{1-u}\ge(1-u)\tau\), which implies
\(0\le D(M\tau\|M\rho_{1-u})\le-\log_2(1-u)\to0\).
The same operator inequality at \(s_0\), followed by operator monotonicity of log on the support, proves the bound. No derivative at the possibly singular state \(\tau\) is needed. \(\square\)

Let \(C_{s_0}=\int_{s_0}^1(1-s)q_s\,ds\). Its exact form is
\[
 C_{s_0}=D(\tau\|\rho_{s_0})
 +2D(F^c\tau\|F^c\rho_{s_0})
 -2D(F\tau\|F\rho_{s_0}).
\]
Using DPI for the two positive divergences separately gives
\[
 \boxed{-c_{s_0}\le C_{s_0}\le3c_{s_0},\qquad c_{s_0}=-\log_2s_0.}
 \tag{D.10}
\]
In particular, removing the final interval \([1-\epsilon,1]\) costs at most \(3[-\log_2(1-\epsilon)]\), uniformly in dimension, ranks, input spectrum, channel, and quantum ancillas. Much more strongly, the entire interval \([n^{-c},1]\) costs only \(3c\log_2 n\). This does not control the remaining interval beginning exponentially near zero.

Combining (D.8)–(D.10), for \(0<\eta<s_0<1\),
\[
 \left|\Xi(\tau)-\int_\eta^{s_0}(1-s)q_s\,ds\right|
 \le\frac{3\eta(d_n^2-1)}{\ln2}+3\log_2(1/s_0).
 \tag{D.11}
\]
For example, \(\eta=n^{-c}/d_n^2\), \(s_0=n^{-c}\) isolates the interval between exponential and polynomial mixing weights at an explicit cost
\(3n^{-c}/\ln2+3c\log_2n\). This is a real narrowing of the unresolved mechanism, not an estimate of its value.

### D.3 Independent audit of A's hard-testing reduction; an ultra-high cutoff

This subsection independently verifies the proposal sent by agent A, using the original Hirche–Tomamichel text, equations (1.6)–(1.7) and (2.60)–(2.63), and the definition of its new integral \(f\)-divergence. This is **not** a substitution of a measured divergence for Umegaki relative entropy.

For normalized states put
\[
 E_\gamma(\omega\|\zeta)=\operatorname{Tr}(\omega-\gamma\zeta)_+,
 \quad H_\Lambda(M)=\frac1{\ln2}\int_\Lambda^\infty
 \frac{E_\gamma(M\tau\|M\beta)}\gamma\,d\gamma,
 \quad\Lambda\ge1.
\]
The original integral identity for \(f(x)=x^2-1\), whose two second-derivative weights are both 2, gives the fully noncommutative formula
\[
 (\ln2)J_\beta(X)
 =2\int_1^\infty\left[
 E_\gamma(\tau\|\beta)+\gamma^{-3}E_\gamma(\beta\|\tau)
 \right]d\gamma.
 \tag{D.12}
\]
Here the convention at a singular \(\tau\) is the monotone limiting convention; the forward integral is finite because \(\beta\) is faithful on the input face. This can also be obtained by taking faithful approximants in the original formula and using (D.5).

Dropping the reverse nonnegative term and using (D.2),
\[
 0\le H_\Lambda(M)
 \le\frac{J_{M\beta}(MX)}{2\Lambda}
 \le\frac{r_1r_2-1}{2\Lambda\ln2}.
 \tag{D.13}
\]
Hockey-stick DPI implies \(H_\Lambda(F),H_\Lambda(F^c)\le H_\Lambda(\operatorname{id})\). Hence the signed ultra-tail satisfies
\[
 \left|H_\Lambda(\operatorname{id})+2H_\Lambda(F^c)-2H_\Lambda(F)\right|
 \le\frac{3(d_n^2-1)}{2\Lambda\ln2}.
 \tag{D.14}
\]
With \(\Lambda=\Gamma d_n^2\), the right side is at most \(3/(2\Gamma\ln2)\). Thus no unknown minimum marginal eigenvalue appears in a uniform hard-testing truncation.

For clarity, the **low** testing part is also explicit. Frenkel's identity is
\[
 D(\omega\|\zeta)=\frac1{\ln2}\int_1^\infty
 \left[\frac{E_\gamma(\omega\|\zeta)}\gamma+
 \frac{E_\gamma(\zeta\|\omega)}{\gamma^2}\right]d\gamma.
\]
For every channel, its difference from \(H_\Gamma(M)\) is nonnegative and at most
\(\log_2\Gamma+1/\ln2\). It also obeys DPI. Splitting off both the low and ultra-high parts therefore gives
\[
 \begin{aligned}
 \Xi(\tau)&=\frac1{\ln2}\int_\Gamma^{\Gamma d_n^2}
 \frac{E_\gamma(\tau\|\beta)+2E_\gamma(F^c\tau\|F^c\beta)
 -2E_\gamma(F\tau\|F\beta)}\gamma\,d\gamma+\mathcal E,\\
 |\mathcal E|&\le3\log_2\Gamma+\frac3{\ln2}+
 \frac3{2\Gamma\ln2}.
 \end{aligned}
 \tag{D.15}
\]
Taking the supremum **after retaining the same \(\tau\), its marginals, and its deficits** yields an exact finite-band optimization up to this explicit error. The logarithmic band width is \(2\log d_n=\Theta(n)\); finite-band is not finite-complexity or a completed tensorization bound.

The additional mixture-to-hard-tail bridge proposed by A was also checked independently. If \(\epsilon=1/(\Gamma+1)\),
\[
 L_\epsilon(M):=\int_0^\epsilon(1-s)J_{M\rho_s}(MX)ds
 =D(M\tau\|M\beta)-D(M\tau\|M\rho_\epsilon).
\]
Changing variables in the forward and reverse Frenkel integrals gives respectively the two nonnegative difference kernels
\[
 \frac{1-(1+t/\Gamma)^{-2}}t,
 \qquad \frac1{t^2}-\frac{\Gamma^2}{(1+\Gamma t)^2}.
\]
Let \(c_-=1-1/(2\ln2)\), \(c_+=1+1/(2\ln2)\). For \(\Gamma\ge1\),
\[
 -c_-\le L_\epsilon(M)-H_\Gamma(M)\le c_+.
 \tag{D.16}
\]
For the upper bound it is essential to pay the reverse positive term: its total kernel mass is \(1/(\Gamma+1)\), which cancels precisely the corresponding term excluded from the lower end of the forward kernel. The sharper upper envelope is \(c_+-\log_2(1+1/\Gamma)\). The negative high-threshold kernel mass is \(c_-\). Combining the signed coefficients gives an absolute discrepancy at most
\[
 3c_++2c_-=5+\frac1{2\ln2}<6\text{ bits}.
 \tag{D.17}
\]

### D.4 Actual-channel all-length exponential curvature spikes with negligible score

This is an exact actual-model obstruction to pointwise curvature payment. It is **not** an obstruction to integrated payment.

Fix two orthogonal four-spin singlets \(|0_L\rangle,|1_L\rangle\). For \(n=4m\), their product code is a lawful subspace of the **complete** \(A_n\). Let
\[
 \rho_q=(1-q)|0_L\rangle\langle0_L|+q|1_L\rangle\langle1_L|,
\]
and, across the two large blocks, take
\[
 \tau_q=\left[(1-q)|0_L0_L\rangle\langle0_L0_L|
 +q|1_L1_L\rangle\langle1_L1_L|\right]^{\otimes m}.
 \tag{D.18}
\]
The marginals are \(\rho_q^{\otimes m}\), of rank \(2^m\) and entropy \(m h_2(q)\). On their support \(\tau_q\) and \(\beta_q\) commute. A direct classical computation gives
\[
 (\ln2)J_{\beta_q}(\tau_q-\beta_q)
 =\sum_x\frac{p_x^2}{p_x^2}-1=2^m-1,
 \tag{D.19}
\]
independently of \(q\in(0,1)\). Here \(p_x\) is the Bernoulli product weight of the logical string \(x\). Also
\[
 \|\tau_q-\beta_q\|_1\le4m q,
 \tag{D.20}
\]
by the tensor-product telescoping inequality: for one paired bit the trace distance is exactly \(4q(1-q)\), and after reordering physical modules both distributions are products of \(m\) such pairs.

The actual depolarizing channel is
\(N_p=(1-r)\operatorname{id}+r\mathcal R\), \(r=4p/3\), with \(\mathcal R\) the completely replacing channel. Therefore the two-block receiver satisfies
\[
 F\beta_q\ge(r/2)^{2n}I,
\quad
 J_{F\beta_q}(FX)
 \le\frac{16m^2q^2}{\ln2}(2/r)^{2n}.
 \tag{D.21}
\]
The metric estimate follows from \(J_\omega(Y)\le\|Y\|_2^2/(\lambda_{\min}\omega\ln2)\), trace-norm contraction, and \(\|Y\|_2\le\|Y\|_1\).

Choose the fully explicit value, uniformly for every \(p\in I\),
\[
 \boxed{q_n=\frac{(r_-/2)^{\max(n,16)}}{16m}.}
 \tag{D.22}
\]
Then (D.21) is at most \(1/(16\ln2)\). Dropping the nonnegative environmental metric proves
\[
 \boxed{q_{s=0}\ge\frac{2^m-1-1/8}{\ln2}.}
 \tag{D.23}
\]
In contrast, since \(0\le a_n\le\log_2d_n\le n\) and \(t_K(\rho)\ge-3S(\rho)\),
\[
 0\le\delta_1+\delta_2\le2n+6m h_2(q_n)=O(n).
 \tag{D.24}
\]
Thus no universal inequality of the form
\(q_0\le P(n)(1+\delta_1+\delta_2)+h_n\), with \(P\) polynomial and \(h_n\) subexponential, can hold for all actual inputs. This remains true even though the marginals become arbitrarily close to pure states and have exponentially small entropy.

**The integrated net gain is strictly negative on this witness.** This requires a separate proof; blockwise separability alone does not imply it. For one eight-spin module let \(B_i=N_p^{\otimes8}(|i_Li_L\rangle\langle i_Li_L|)\). Both branches are pure at the input, so their individual coherent informations vanish, and
\[
 I_c(\tau_q^{\mathrm{module}},N_p^{\otimes8})
 =\chi_B-\chi_E\le\chi_B\le qD(B_1\|B_0).
\]
The last bound follows from the exact ensemble relative-entropy identity with reference \(B_0\). Since \(B_0\ge(r/2)^8I\),
\(D(B_1\|B_0)\le8\log_2(2/r_-)\). The score is consequently bounded by
\[
 t_{K_4\otimes K_4}(\tau_q^{\mathrm{module}})
 \le16q\log_2(2/r_-)-h_2(q).
\]
For (D.22),
\(\log_2(1/q_n)\ge16\log_2(2/r_-)+\log_2(16m)\), hence the right side is at most \(-4q_n\). Additivity on the product of the \(m\) modules gives
\[
 \boxed{t_F(\tau_{q_n})-2a_n\le-4m q_n-2a_n<0.}
 \tag{D.25}
\]
The sharp spike is therefore either integrated away or paid by the exact local deficits; it cannot refute the desired upper bound on \(G_n\). It rules out an unjustified replacement of the integrated problem by a pointwise Hessian estimate with polynomial constants.

**Strict full-rank version on the complete singlet.** The phenomenon is not an artifact of using a proper support face. Put
\[
 \widetilde\tau=(1-\kappa)\tau_{q_n}+\kappa I_{A_n\otimes A_n}/d_n^2,
 \qquad
 \kappa=\frac{q_n^{m+2}}{100(n+1)^2},
\]
and form its own product of marginals \(\widetilde\beta\) and tangent \(\widetilde X\). Both \(\widetilde\tau\) and \(\widetilde\beta\) have full rank on the complete \(A_n\otimes A_n\).

Extend the logical string basis to a basis of \(A_n\). If \(x\) is one of the \(2^m\) logical strings, its weight \(p_x\) is at least \(q_n^m\). The marginal diagonal entry is
\(u_x=(1-\kappa)p_x+\kappa/d_n\), and the joint diagonal entry at \((x,x)\) is at least \((1-\kappa)p_x\). Our choice satisfies
\[
 \frac{\kappa}{d_n(1-\kappa)p_x}\le\frac1{100}.
\]
Consequently, restricting the nonnegative classical chi-square sum to these diagonal pairs gives
\[
 (\ln2)J_{\widetilde\beta}(\widetilde X)
 =\sum_{x,y}\frac{\widetilde p_{xy}^2}{u_xu_y}-1
 \ge\left(\frac{100}{101}\right)^2 2^m-1.
\]
Also \(\|\widetilde X\|_1\le4mq_n+6\kappa\le5mq_n\). Thus
\[
 J_{F\widetilde\beta}(F\widetilde X)
 \le\frac{25}{256\ln2}<\frac1{8\ln2},
 \qquad
 \boxed{\widetilde q_0\ge
 \frac{(100/101)^2 2^m-5/4}{\ln2}.}
 \tag{D.25a}
\]
The last bound is already positive for \(m=1\), and is exponential for arbitrary \(m\).

The strict negative net gain also survives with an explicit estimate. The half trace distance between the original and perturbed input is at most \(\kappa\). Output dimensions can be taken as \(D_B=2^{2n}\), \(D_E\le2^{4n}\), \(D_A=d_n^2\le2^{2n}\). The uniform finite-dimensional entropy bound therefore gives
\[
 |t_F(\widetilde\tau)-t_F(\tau_{q_n})|
 \le14n\kappa+5h_2(\kappa)\le mq_n.
\]
For the last inequality, use \(h_2(x)\le x\log_2(e/x)\),
\(q^{m+1}\log_2(1/q)\le[(m+1)e\ln2]^{-1}<(m+1)^{-1}\), and \(\log_2(100(n+1)^2)+\log_2e<9+2(n+1)\). Dividing by \(mq\) bounds the left side by
\[
 \frac{24n+63}{100m(n+1)^2}<1\qquad(n=4m\ge4).
\]
It follows that
\[
 t_F(\widetilde\tau)-2a_n\le-3mq_n-2a_n<0.
 \tag{D.25b}
\]
The marginal entropy is at most
\(m h_2(q_n)+\kappa n+h_2(\kappa)\); hence the full-rank deficits remain \(O(n)\). This provides a full-domain, full-rank actual counterexample to pointwise polynomial curvature payment, with a rigorously nonpositive integrated gain.

**Even marginal \(o(n)\)-near-optimality does not remove pointwise spikes.** This extension uses the separately inherited constant-cost length theorem
\[
 0\le a_k-a_{k-2}\le32.
 \tag{D.25c}
\]
For even \(n\ge8\), take \(m=\lfloor\sqrt n/2\rfloor\), \(N=n-4m\ge2\), and let \(\alpha_N\) be an exact optimizer of \(a_N\). Use \(\alpha_N\otimes\alpha_N\) as a product input on the first \(N\) spins of the two blocks, tensor the unperturbed bad-module state (D.18) on the remaining \(4m\) spins, and set
\(q=(r_-/2)^{\max(4m,16)}/(16m)\).

Both the actual channel and its true complement factor on this lawful product-singlet subspace. The BKM metric is stable under a common tensor factor:
\[
 J_{\omega\otimes\sigma}(Y\otimes\sigma)=J_\omega(Y).
\]
To verify this, diagonalize \(\sigma\) with eigenvalues \(u_k\); each matrix-element contribution has the factor \(u_k^2 c(u_k\lambda_i,u_k\lambda_j)=u_kc(\lambda_i,\lambda_j)\), and \(\sum_k u_k=1\). This works on the support even if \(\alpha_N\) is singular. Hence the actual signed curvature \(q_0\) of the padded state is exactly that of its bad modules and obeys (D.23) with \(n\) replaced there by \(4m\).

On each large block, the marginal score equals \(a_N+m t_{K_4}(\rho_q)\). Telescoping (D.25c) gives
\(a_n-a_N\le32(4m)/2=64m\), and thus
\[
 0\le\delta_1+\delta_2\le128m+6m h_2(q)=O(\sqrt n)=o(n),
 \quad
 q_0\ge\frac{2^m-1-1/8}{\ln2}.
 \tag{D.25d}
\]
The latter exceeds every polynomial in \(n\). Under the already inherited qualitative \(G_n=o(n)\), the same joint input is also \(o(n)\)-near-optimal for \(b_n\): its gap is at most
\(G_n+128m+3m h_2(q)=o(n)\).

This refutes a pointwise polynomial curvature lemma even if it is restricted only by marginal or joint **rate-near-optimality**. It does not refute an exact-optimizer or constant-deficit statement, and it does not refute any of the integrated inequalities sought in this round. The length theorem is explicitly inherited, not proved anew by the numerical checks.

### D.5 Actual-channel information fragility with retained memory

The original LaRacuente–Smith example shows that arbitrarily weak depolarization can remove an unbounded fraction of mutual information. The following direct specialization uses the actual complete-singlet channel, with explicit constants, and does not require treating logical \(K_4\) as a depolarizing channel.

Let
\[
 |\psi_\pm\rangle=\sqrt{1-q}|0_L\rangle\pm\sqrt q|1_L\rangle,
 \quad
 \omega_{CA}=\frac12\sum_{c=\pm}|c\rangle\langle c|_C\otimes|\psi_c\rangle\langle\psi_c|.
\]
Then \(I(C:A)_\omega=h_2(q)\). Put \(\lambda_*=(r_-/2)^4\), and let \(H=K_4(|0_L\rangle\langle1_L|+|1_L\rangle\langle0_L|)\). Its trace norm is at most 2. The average receiver output is at least \(\lambda_*I\); the two deviations are \(\pm\sqrt{q(1-q)}H\). The upper bound on relative entropy by the Petz order-two divergence, followed by \(\ln(1+x)\le x\), gives
\[
 I(C:B)\le\frac{4q(1-q)}{\lambda_*\ln2}.
\]
Therefore
\[
 \boxed{\frac{I(C:B)}{I(C:A)}
 \le\frac{4(1-q)}{\lambda_*\ln2\,\log_2(1/q)}\longrightarrow0.}
 \tag{D.26}
\]
Tensoring \(m\) independent copies embeds this construction legally in \(A_{4m}\) and preserves the ratio. Padding by independent pure pair singlets covers every even \(n\ge4\). Every mixed \(CA\) state here can be purified by an additional retained reference; no purification is discarded to obtain the inequality.

Thus a spectrum-independent reverse mutual-information estimate on **all** actual inputs, even with classical memory, is false. An optimizer-restricted, already-smoothed, or deficit-paid version is not refuted. This is why a lower bound on receiver response cannot simply be assumed from finite local noise strength.

### D.6 What the effective-tail goal would imply, and what strong converse does not imply

Assume the inherited equality
\[
 Q(N_p)=\lim_n a_n(p)/n,
\quad Q(N_p)-a_n(p)/n=T_f(n,p)+T_G(n,p),
\]
and the inherited effective bound on \(T_f\). If the target supplies a computable bound
\(0\le T_G(n,p)\le\epsilon_G(n,p)\to0\), with a computable convergence modulus and computable noise parameter \(p\), then \(Q(N_p)\) is a computable real, uniformly wherever all these data are uniform.

Here is the algorithmic implication in detail. The finite-dimensional objective \(t_K\) has a computable uniform entropy modulus on the compact state space. With half trace distance \(\zeta\), the elementary entropy bound gives a usable modulus
\[
 |t_K(\rho)-t_K(\sigma)|
 \le2[\zeta\log D_B+h_2(\zeta)]
 +2[\zeta\log D_E+h_2(\zeta)]
 +[\zeta\log d_n+h_2(\zeta)],
\]
in its usual small-\(\zeta\) range; dimensions \(D_B=2^n\), \(D_E\le4^n\) are explicit. A finite rational net of states, and interval computations of the channel and entropy, therefore compute \(a_n/n\) to any prescribed finite precision. Choose \(n\) so that the two certified tails are below half the desired precision, and compute that finite optimum to the other half. This is enormous finite computation, but it is a genuine capacity-computation theorem if the tail modulus is proved.

The original Cubitt–Elkouss–Matthews–Ozols–Pérez-García–Strelchuk theorem constructs channels, with dimensions allowed to vary, whose positive quantum capacity is invisible to any prescribed finite number of coherent-information regularization steps. It does **not** prove that ordinary quantum capacity is uncomputable, and it does not rule out an explicit modulus for this fixed qubit depolarizing family. Nevertheless, a channel-independent finite-step cutoff or an unstated effective Fekete lemma would bypass precisely the phenomenon the original theorem warns about.

We inspected the new Beigi–Tomamichel preprint 2609.11771v2, Theorem 1 and its blowing-up/low-degree Stinespring-projector interface. If accepted, its conclusion is an exponential strong converse **above the unknown regularized capacity**: rates at least \(Q(N)+\gamma\), for sufficiently large block length, have exponentially decaying fidelity. This does not by itself upper-bound \(Q(N)-a_n/n\). The code conversion controls nonzero success at a rate; it does not say that a finite-block entropy optimum already approximates capacity. Its low-degree operator approximation could be a useful new geometric input, but an explicit transfer theorem to the same deficit-paid objective is still required.

Likewise an explicit upper bound \(U(p)\) from an antidegradable extension (including the candidate \(U(p)=\max(1-4p,0)\) in 2608.01308v1's Pauli specialization) would give
\[
 0\le T_G(n,p)\le U(p)-a_n(p)/n-T_f(n,p).
\]
This is a valid finite certificate if all terms are certified. Its limit is \(U(p)-Q(N_p)\), which need not vanish. No convergence modulus follows unless one proves equality or provides a converging hierarchy of external upper bounds. The new preprints' mathematical claims have not been independently re-proved in this audit.

The operational identity itself remains an inherited premise. The easy direction is \(t_K\le I_c(K,\rho)\), since \(t_K=I_c-I(R:E)\); hence the singlet score rate cannot exceed ordinary capacity. The reverse direction needs both a capacity-achieving code theorem and a valid negligible-overhead passage into the **physical singlet embedding**. Dimension counting alone does not prove that passage: an arbitrary isometry into a same-size singlet does not intertwine the physical product noise. This note does not challenge a separately proved historical singlet reduction, but it records exactly which nontrivial interface must be cited before promoting an effective score theorem into an operational rate theorem.

### D.7 Positive sufficient versions that survive the audit

Let \(B_{n,\Gamma}(\tau)\) denote the signed finite testing-band integral in (D.15). The genuinely new physical statement needed can be posed as
\[
 B_{n,\Gamma_n}(\tau)\le\delta_1+\delta_2+h_n
 \quad\text{for the same joint input and its same marginals.}
 \tag{D.27}
\]
With \(\Gamma_n=n^c\), this gives
\(G_n\le h_n+3c\log_2n+3/\ln2+3/(2n^c\ln2)\). Explicit dyadic summability of \(h_n/n\) then supplies the intended tail. This is a sufficient condition, not a proved consequence of complete-singlet covariance.

A weaker admissible version is
\[
 B_{n,\Gamma_n}(\tau)\le(1+\varepsilon_n)(\delta_1+\delta_2)+h_n.
\]
Because \(-3\log d_n\le t_K\le\log d_n\), one has \(\delta_1+\delta_2\le8n\). Thus it gives \(G_n\le8n\varepsilon_n+h_n+O(\log n)\), with all errors explicit. It still needs a real estimate; (D.4), ordinary DPI, or complete-singlet irreducibility does not imply it.

An optimizer-restricted proof is sufficient only if it includes a quantitative selection lemma: excluded states must be shown unable to improve the *joint* objective after local reoptimization. A bound on the measure, rank, or distance of an exceptional input set is not enough by itself. Near-pure support regularization must preserve the deficits and be paid using a stated entropy modulus, rather than discarding boundary optimizers.

**Final audit disposition.** Uniform endpoint payment, sharp product-root budget, a finite high-testing band, and explicit actual-model curvature/fragility calibrations are established. The deficit-paid value of that band and the effective optimized \(G_n\) tail remain open. No new tight capacity, noise threshold, or numerical capacity interval is claimed.


---

## 附录 E.2：跨路审查与精确全偶数 HS 证明

### A: mixture/hard-testing bridge

Checked `../path/PROOFS.md` against the original Hirche–Tomamichel and Frenkel formulae. Both fractional-linear substitutions are correct. The reverse positive term must be included in the upper-envelope proof; its mass cancels the omitted low end of the forward kernel. The resulting one-channel bounds are `[-c_-,c_+]`, where `c_±=1±1/(2 ln2)`, and the signed absolute envelope is `5+1/(2 ln2)<6`. D's verification independently integrates eigenvalue hockey-stick functions to check the noncommutative chi-square coefficient two and these constants. Support claims hold on the product-marginal face, including singular endpoint states.

The conditional-memory metric statement also passes: subtracting the same untouched-memory metric from the input and each output preserves the two DPI comparisons, and partial trace gives nonnegativity. No complementary-channel claim on the enlarged input is needed.

### Root: finite band and dyadic constants

Checked `../root/TESTING_BAND.md`, Sections 1–6. The support argument, Umegaki integral, rank budget, finite band `[Gamma,Gamma d_n²]`, continuity of the finite-band optimum, dyadic remainder constants, and exact information-density change of variable all pass. One harmless simplification was communicated: the optimized finite-band `Z` is automatically nonnegative. A product of any exact `a_n` optimizer has `tau=beta`, zero testing integral, and zero deficits. Thus clipping `Z` at zero does not change it.

### C: preparation, Gibbs map, and flat transfer

Checked `../regret/PROOFS.md` through its finite-band flat-state transfer. The ensemble entropy signs, the `[-3 chi_A,+chi_A]` regret interval, whole-root signed transfer, Gibbs/Bregman signs, and symmetry-stationarity argument all pass. The global spectral-shell preparation is root compatible; local marginal-shell decompositions are correctly kept separate. The dimension costs `14 n epsilon+5 g2(epsilon)`, the rare-branch charge `2n eta`, and the explicit dyadic transfer errors are consistent. These transfer theorems do not yet estimate the physical flat-state high-band value.

### B: actual cross-likelihood testing loss

Independently checked `../kernel/PROOFS.md`, Section 2b. For `H=H_+-H_-`, `a_±=Tr H_±`, the optimizing interval test `0<=M<=C` gives

\[
 L_C(H)=u+v,\quad
 u=\operatorname{Tr}[(I\otimes H_+)(C-M)],\quad
 v=\operatorname{Tr}[(I\otimes H_-)M].
\]

Schatten Cauchy–Schwarz gives the exact numerator lower bound

\[
 L_C(H)\ge
 \frac{\|(I\otimes\sqrt{H_+})C(I\otimes\sqrt{H_-})\|_1^2}{a_++a_-}.
\]

The block dictionary for its Hilbert–Schmidt norm is correct after choosing the input eigenbasis of `H`. The original coefficient `lambda_p^(2n)` is a valid bound, but the complete-singlet constraint improves it as follows. The strict bound is not asserted with arbitrary untouched quantum memory.

#### A sharp singlet Hilbert–Schmidt coefficient supplied by D

Let \(\lambda=1-4p/3\in(0,1)\). For any operator \(A=V_n H V_n^\dagger\), expand in physical Pauli words. Write \(c_0,c_x,c_y,c_z\) for a word's counts, summing to \(n\). Global \(X^{\otimes n},Y^{\otimes n},Z^{\otimes n}\) act as the same scalar on the spin-zero space. Consequently the absolute Pauli coefficient is the same at all four words in its global-Pauli Klein-four orbit. Their weights are

\[
 n-c_0,\quad n-c_x,\quad n-c_y,\quad n-c_z,
\]

whose sum is \(3n\). Jensen immediately gives

\[
 \boxed{\|N_p^{\otimes n}(A)\|_2^2\ge
 \lambda^{3n/2}\|A\|_2^2.}
\]

The exponent is attainable when \(n=4k\). In a real orthonormal four-spin singlet basis, take logical \(H=\sigma_y\). Its physical embedding is imaginary antisymmetric. A nonzero Pauli coefficient must then have an odd number of `Y` factors. Invariance under global pi rotations requires the three nonidentity counts to have the same parity; for four spins they must all be one. Thus only weight-three Pauli words occur, and \(N_p^{\otimes4}(A)=\lambda^3A\). Tensoring \(k\) copies gives a lawful complete-singlet-supported operator attaining \(\lambda^{6k}\).

There is an exact even-length refinement. Global pi rotations require **all four** counts to have the same parity. For \(n=4k+2\ge6\), minimizing the convex orbit weight over these integer counts gives

\[
 \kappa_n(\lambda)=\frac{3\lambda^{6k+2}+\lambda^{6k+6}}4.
\]

The two closest parity patterns are permutations of `(k-1,k+1,k+1,k+1)` and `(k+2,k,k,k)`. Their cost difference, second minus first, is
\(\lambda^{6k}(1-\lambda^2)^3/4\ge0\). More uneven same-parity counts can only increase the convex cost. At `n=2`, the unique singlet operator instead has coefficient `(1+3 lambda^4)/4`.

The refined bound is attained already at six spins. Here the logical dimension is five, and real symmetric logical operators have dimension 15. Let
\(C_{ij}=V_6^\dagger(\boldsymbol\sigma_i\cdot\boldsymbol\sigma_j)V_6\).
The operators `I` and the 15 `C_ij` satisfy six independent coefficient relations

\[
 \sum_{j\ne i}C_{ij}=-3I\qquad(i=1,\ldots,6).
\]

Independence follows because a combination with coefficients `a_i` has pair coefficient `a_i+a_j`; vanishing for every pair in `K6` forces all `a_i=0`. Hence their span has dimension at most `16-6=10`, leaving a nonzero real symmetric logical `H` orthogonal to it. Rotational invariance makes every weight-two Pauli compression proportional to one of these `C_ij`; weight zero also vanishes by orthogonality. Real symmetry makes the `Y` count even, and the pi-rotation selection rule makes all counts even. Excluding the weight-zero and weight-two orbits leaves precisely counts `(2,2,2,0)`, whose orbit weights are `(4,4,4,6)`. Equal coefficient moduli then give the exact norm ratio `(3 lambda^8+lambda^12)/4`. Tensoring this six-spin witness with `k-1` four-spin chirality witnesses attains the displayed coefficient for every `n=4k+2>=6`.

Thus the minimum Hilbert–Schmidt squared contraction on **all** complete-singlet-supported operators is known exactly from these orbit constraints. This is optimality of this norm coefficient. Extra Schatten/Cauchy inequalities in a testing-loss estimate need not be sharp, and no optimal `G_n` claim follows.

B independently checked the coarse orbit improvement and its four-spin sharpness; the refined six-spin construction was communicated for independent inclusion. D's direct actual-Pauli diagnostics check the four-spin saturation. The resulting coefficient remains exponentially small at fixed positive noise, so the principal finite-band deficit payment remains open.

#### Optional square-root improvement of the scalar testing coefficient

The same cross block is the root fidelity of the two unnormalized environment outputs:
\[
 \|\sqrt{K^cH_+}\sqrt{K^cH_-}\|_1
 =\|(I\otimes\sqrt{H_+})C(I\otimes\sqrt{H_-})\|_1.
\]
One can verify the equality from the two rectangular purification factors `R(I tensor sqrt(H_±))` and the polar decomposition/Uhlmann identity. The Hilbert–Schmidt estimate just proved gives its square at least \(\kappa_n a_+a_-\), where \(\kappa_n\) is the sharp norm coefficient above. Choose purifications with this overlap and use contractivity of trace norm under partial trace. The difference of two unnormalized pure states of squared norms `a_±` and overlap `f` has trace norm \(\sqrt{(a_++a_-)^2-4f^2}\). Thus
\[
 L_C(H)\ge\frac{a_++a_--\sqrt{(a_++a_-)^2-4\kappa_n a_+a_-}}2.
\]
For `a_- >= a_+`, put `z=a_-/a_+>=1` and `c=sqrt(1-kappa_n)`. The inequality
\[
 (z-1+2c)^2-[(z+1)^2-4\kappa_n z]
 =4c(1-c)(z-1)\ge0
\]
gives the slightly stronger uniform bound
\[
 E_\gamma(K^c\rho\|K^c\beta)
 \le\sqrt{1-\kappa_n}\,E_\gamma(\rho\|\beta),\qquad\gamma\ge1.
\]
Apply the same estimate after swapping the endpoints and integrate the two Frenkel kernels to get the corresponding unassisted relative-entropy contraction. Differentiation gives its BKM contraction. These constants still approach one exponentially with length; they do not give the deficit-paid gain bound. They are **not** asserted after adjoining arbitrary untouched memory, nor tensorized into a squared coefficient for quantum mutual information without an additional theorem.


---

## 附录 F：主控原始文献用途与假设核查

核查日期：2026-10-23。下面区分直接使用的已有定理、可迁移的设计思想、只作范围审查的新预印本。四路各自的 LITERATURE.md 还记录了具体阅读章节及不能跨越的假设。

| 原始文献 | 本轮实际使用 | 没有据此声称什么 |
|---|---|---|
| P. E. Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum 7, 1102 (2023), https://arxiv.org/abs/2208.12194 | 原文积分定理使矩阵 pencil 的正负部分可准确表示 Umegaki 相对熵；支撑条件逐一验证 | 不把经典对角化代替非交换定理 |
| C. Hirche, M. Tomamichel, *Quantum Rényi and f-divergences from integral representations*, CMP (2024), https://arxiv.org/abs/2306.12343 | Corollary 2.3 的正反向 hockey-stick 权重，以及 BKM χ² 的系数 2；由此另推有限带与 hard/soft 字典 | 不把 Petz χ²、RLD 或任意 Rényi 量混为一谈；signed 三项仍需真实支付 |
| F. Hiai, M. Mosonyi, M. Tomamichel, *Hockey stick f-divergences*, 2026 preprint, https://arxiv.org/abs/2607.08760 | 阅读原文引言、定义与扩展范围；确认二元检验表示在更广算子结构中的位置 | 本轮有限维核心证明不依赖其新扩展 |
| M. Berta, L. Lami, M. Tomamichel, *Continuity of entropies via integral representations*, IEEE TIT (2025), https://arxiv.org/abs/2408.15226 | 阅读原文主要半连续性定理及假设；启发直接处理量子熵而非先经典化 | 所需 domination 参数不能无证明改成 poly(n)；此论文没有代付我们的外部 deficit |
| F. Hiai, M. Mosonyi, *Different quantum f-divergences and the reversibility of quantum operations*, RMP (2017), https://arxiv.org/abs/1604.03089 | maximal f 等号比普通可恢复性弱；审查本轮 RLD/白化合同实例 | 不从 maximal/RLD 保持推出确定性 CPTP 恢复 |
| R. Kukulski, Ł. Pawela, Z. Puchała, *On the probabilistic quantum error correction*, IEEE TIT (2023), https://arxiv.org/abs/2206.05232 | 原文 Theorem 1 的概率精确纠错背景；复合 identity channel 的 Kraus 标量性在本文直接证明 | 不把环境成功旗标当免费传给 Bob，也不将概率恢复参数当容量公式 |
| I. Bardet, Á. Capel, C. Rouzé, *Approximate tensorization of relative entropy for noncommuting conditional expectations*, https://arxiv.org/abs/2001.07981 | 重新核对非交换 conditional expectation 的适用假设 | 没有构造出本问题所需 conditional expectations 与小常数，因而不直接套用 |
| C. Hirche, C. Rouzé, D. Stilck França, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, Quantum 6, 862 (2022), https://arxiv.org/abs/2011.05949 | 完全 less-noisy/order 需要保留 quantum memory；普通 one-block order 不够 | 不由三个单独 DPI 自动得到 signed tensorization |
| T. Cubitt et al., *Unbounded number of channel uses may be required to detect quantum capacity*, Nature Communications 6, 7739 (2015), https://arxiv.org/abs/1408.5115 | 有限 regularization 深度可能看不到正容量；容量计算需要有效尾而非形式极限 | 不是普通容量不可计算定理，也不排除固定退极化家族的有效收敛模 |
| S. Beigi, M. Tomamichel, *Strong Converses for Quantum Channel Capacities from Blowing-Up Lemmata*, 2026 preprint, https://arxiv.org/abs/2609.11771 | 阅读原文 blowing-up 与低度 Stinespring image-projector 构造；借用的是可考虑的算子近似思想 | 全文主定理未在本轮独立重证；其强 converse 门槛仍是未知 regularized Q，不等于已获得 finite-letter 收敛模 |
| T. V. Kondra et al., *Sharp Quantum Capacity Thresholds: Exponential Strong Converses for Degradable and Antidegradable Channels*, 2026 preprint, https://arxiv.org/abs/2608.01308 | 阅读原文 post-processing/AD 扩展与 Pauli 上界部分；记录外部 upper certificate 的可用位置 | U−a_n/n 的剩余可趋向 U−Q>0，不因显式就变成消失尾 |
| A. Agarwal et al., *Enhanced quantum capacity thresholds from symmetry*, 2026 preprint, https://arxiv.org/abs/2605.09138 | 阅读原文表示论、对称输入与简并的 lower-bound 机制；确认该任务是特定输入的可达性优化 | 不把 symmetric-subspace 编码家族当作覆盖完整 singlet 的 converse |
| A. Krohn-Grimberghe, *A certified lower bound on the quantum-capacity threshold of the depolarizing channel*, 2026 preprint, https://arxiv.org/abs/2608.15870 | 阅读原文 exact-arithmetic witness、证书格式与声明范围；借鉴把浮点候选转为有限整数比较的交付标准 | 没有在本轮复核其完整外部 payload；不将其 threshold 数值作为本轮新认证容量结果 |

这里的跨领域迁移包括：统计检验的 Neyman–Pearson 几何，算子 perspective 与信息几何，正 SDP 的 primal/dual 乘法机制，非凸优化中的 Bregman/Gibbs 预算，以及经典近似理论的低度多项式。它们用于寻找同一真实信道的可验证结构，不作为缺少假设时的类比证明。

项目本轮真正闭合的物理结论与未闭合桥梁分别见主文及每路 STATUS。没有一篇被检索到的文献直接证明本项目的 deficit-paid finite-band 不等式。


---

## 附录 F.2：路径分支文献索引

Accessed 2026-10-23. Only primary papers are used for mathematical claims.
The principal new calculation is the exact kernel transform in PROOFS
A25.18–20. The effective actual `G_n` tail remains open.

1. **Andrew Lesniewski and Mary Beth Ruskai**, *Monotone Riemannian metrics
   and relative entropy on noncommutative probability spaces*, J. Math.
   Phys. 40, 5702–5724 (1999).
   [arXiv:math-ph/9808016](https://arxiv.org/abs/math-ph/9808016),
   [author-hosted original PDF](https://lesniewski.us/papers/papers_2/MonotoneRiemannianMetrics.pdf).
   Cross-domain input: relative-entropy Hessians as monotone quantum
   information metrics. We use only BKM monotonicity, and give the needed
   data-processing differentiation proof in A25.1. A generic monotone
   metric theorem does not control the sign of `J_A+2J_E-2J_B`.

2. **Koenraad M. R. Audenaert**, *Quantum Skew Divergence*, J. Math. Phys.
   55, 112202 (2014).
   [arXiv:1304.5935](https://arxiv.org/abs/1304.5935).
   Full text read: `sources/1304.5935.txt`, definition and Theorem 1,
   Section 3; derivative-of-logarithm tools in subsequent sections.
   A skewed reference `(1-epsilon) beta+epsilon tau` bounds
   `D(tau||reference)` by `-log epsilon`, including singular endpoints.
   This is established theory, not a new present-round gain bound.
   It explains the R22 soft-reference construction and A25.7–9.

3. **Péter E. Frenkel**, *Integral formula for quantum relative entropy
   implies data processing inequality*, Quantum 7, 1102 (2023).
   [arXiv:2208.12194](https://arxiv.org/abs/2208.12194),
   [published DOI](https://doi.org/10.22331/q-2023-09-07-1102).
   Full original provided at `../literature/2208.12194.pdf` and `.txt`.
   Theorem 6 expresses Umegaki relative entropy through positive/negative
   parts of affine matrix pencils. It supplies the noncommutative
   justification behind the testing integral used below; no classical
   diagonalization of the two states is assumed.

4. **Christoph Hirche and Marco Tomamichel**, *Quantum Rényi and
   f-divergences from integral representations*, Commun. Math. Phys.
   (2024), DOI 10.1007/s00220-024-05087-3.
   [arXiv:2306.12343](https://arxiv.org/abs/2306.12343).
   Full original read at `../literature/2306.12343.txt`: Eq. (1.6),
   Section 2.3 for the forward/reverse hockey-stick formula; Eq. (1.7)
   and Section 2.6, Eq. (2.60)–(2.63) for integral/BKM chi-square;
   Section 2.2 for the testing variational formula and data processing.
   These identities are decisive: a soft BKM layer becomes a positive
   weighted testing cutoff; rank-bounded BKM chi-square also caps the
   ultra-high likelihood tail. In particular this is **not** the Petz
   Pearson `Tr tau^2 beta^(-1)-1`. The present exact soft/hard kernel
   weights are derived from their known representation.

5. **Mario Berta, Ludovico Lami and Marco Tomamichel**, *Continuity of
   entropies via integral representations*, IEEE Trans. Inf. Theory
   (2025), DOI 10.1109/TIT.2025.3527858.
   [arXiv:2408.15226](https://arxiv.org/abs/2408.15226),
   [HTML original](https://arxiv.org/html/2408.15226v2).
   Full original at `../literature/2408.15226.txt`, introduction Eq. (1),
   Theorem 1 and its proof. This develops dimension-independent
   one-sided entropy continuity from the testing representation. The
   equal-marginal applications are relevant to our fixed-marginal chord.
   They do not supply the physical signed-curvature/deficit inequality:
   their domination parameter cannot simply be made polynomial for all
   product-marginal input pairs.

6. **Dénes Petz**, *Sufficient subalgebras and the relative entropy of
   states of a von Neumann algebra*, Commun. Math. Phys. 105, 123–131
   (1986).
   [author-hosted original PDF](https://math.bme.hu/~petz/pdf/29suff.pdf).
   Cross-domain interpretation checked: equality of statistical
   distinguishability corresponds to sufficiency/coarse graining.
   This motivates measuring which high-likelihood tests survive into
   actual `B` and `E`, rather than estimating three unrelated norms.
   No recovery or sufficiency hypothesis is asserted for the actual
   depolarizing singlet channel; none is used in the current proof.

### Relationship to earlier rounds

`research_round22/history/PROOFS.md`, A22.54–58 already pays a root
relative-entropy ledger with the soft comparator. Its joint regret
retains `(1-q)G_n`, an explicit obstruction to declaring closure.
`research_round23/regret/PROOFS.md`, C23.3–9 already establishes the
fixed-channel and conditional-memory Bregman identities and the constants
`[-D,3D]`. A25.7–9 are recognized as these mechanisms in the marginal
product chord. The present contribution is the exact operational cutoff
dictionary, its quantitative two-ended localization, and the genuine
actual-channel obstruction to dropping deficits.

All literature inputs survive arbitrary finite quantum memory because
they apply to `id_C tensor M`. The product-root rank estimate has its own
explicit domain and is not silently extended to a nonexistent quantum
conditional product state.


---

## 附录 F.3：算子核分支文献索引

All sources below were opened at their primary arXiv records; PDFs and extracted text are in `sources/`. General background mechanisms are not claimed as discoveries. The self-contained actual-model derivations are in `PROOFS.md`.

| Primary source | Exact place read | Mechanism used and limitation |
|---|---|---|
| P. Belzig, L. Gao, G. Smith, P. Wu, [Reverse-type Data Processing Inequality](https://arxiv.org/abs/2411.19890), v3 (2025) | Lemmas 4.1–4.3; depolarizing examples; Section 7 | Relative-entropy channel comparison is equivalent to its BKM comparison on every supported tangent. CP order alone does not order transformed tangents. The complete comparison/tensorization extension is explicitly nontrivial. We retain actual weighted tangents; no ordinary depolarizing scalar coefficient is asserted for the signed receiver/environment combination. |
| C. Hirche, C. Rouzé, D. Stilck França, [On contraction coefficients, partial orders and approximation of capacities for quantum channels](https://arxiv.org/abs/2011.05949), v4; Quantum 6, 862 (2022) | Definition of complete less noisy; Proposition 2.3; Lemma 3.1 | Complete relative-entropy order tensorizes by retaining the other output as quantum memory. Ordinary one-block order is inadequate. The actual score is not concave; complete unconditioned less-noisy domination would be too strong and is not used. |
| K. Matsumoto, [A new quantum version of f-divergence](https://arxiv.org/abs/1311.4722), v4 (2018) | Section 4.3, Theorem 6.1, Sections 6.2 and 6.4 | The maximal perspective formula uses the whitened relative operator; its infinitesimal metric is RLD. It supplies the correct vocabulary for the exact maximal-divergence preservation by a full-Choi complement. This is distinct from Umegaki/BKM preservation. |
| F. Hiai, M. Mosonyi, [Different quantum f-divergences and the reversibility of quantum operations](https://arxiv.org/abs/1604.03089), v4; Rev. Math. Phys. 29 (2017) | Theorem 3.34; Section 4.2; Example 4.8 | Preservation of maximal divergences is weaker than reversibility. This prevents interpreting the congruence/RLD identity as free deterministic recovery. The model-specific heralded recovery SDP is proved independently. |
| L. Gao, H. Li, I. Marvian, C. Rouzé, [Sufficient statistic and recoverability via Quantum Fisher Information metrics](https://arxiv.org/abs/2302.02341) (2023) | Regularity definition; Theorem 4.6; Remark 4.8 | Regular monotone metrics can control recovery; RLD is a nonregular exception. Their explicit warning about RLD matches the actual-channel preservation found here. Our resolvent-commutator identity isolates the difference between RLD and the required BKM metric. |
| R. Kukulski, Ł. Pawela, Z. Puchała, [On the probabilistic quantum error correction](https://arxiv.org/abs/2206.05232); IEEE TIT (2023), [DOI](https://doi.org/10.1109/TIT.2023.3254054) | Theorem 1 and its Kraus conditions | Exact postselected identity recovery forces each composed Kraus operator to be a scalar identity. We specialize that condition to the full-Choi complement and derive a linear SDP, its dual, exact multiplicativity, and complete-singlet exponential restriction bound. No novelty claim is made for probabilistic correction itself. |
| F. Buscemi, [Comparison of quantum statistical models: equivalent conditions for sufficiency](https://arxiv.org/abs/1004.3794); CMP 310 (2012) | Theorem 3 and Proposition 5 | Testing-region comparison and its complete auxiliary-system extension motivate retaining the actual feasible test sets. Scalar threshold agreement does not establish CPTP recovery or the signed target inequality. |
| T. Lee, R. Mittal, [Product theorems via semidefinite programming](https://arxiv.org/abs/0803.4206) (2008) | Product-SDP framework and positive primal/dual method | Cross-field method: find a positive SDP with both primal and dual tensor feasibility. Here the recovery SDP admits a short direct product proof. This multiplicative parameter is a diagnostic, not the unknown signed $G_n$ itself. |

### What was transferred successfully

1. Statistical experiment geometry yields exact physical test sets: $\mathfrak E_C=\operatorname{Tr}_B[0,C]$, whereas $\mathfrak B_K=K^\dagger[0,I]$.
2. Maximal-divergence/RLD geometry exposes a distinction: all generalized likelihood thresholds and RLD are preserved by the actual complement, while actual hypothesis-testing mass and BKM can contract.
3. The difference between the two metrics is exactly an integrated resolvent commutator. Thus the relevant information loss is an increase of a noncommutative correction, not a loss of the largest whitened eigenvalue.
4. Positive primal/dual tensorization yields an exact recovery diagnostic whose complete-singlet all-$n$ probability is exponentially small.

### What remains untransferred

No cited result controls the signed joint-vs-local excess with explicit sublinear error for this actual family. Generic DPI, complete order without its hypotheses, a scalar Choi minimum, exact RLD preservation, or the recovery SDP cannot replace that missing theorem. The physical task remains to connect weighted common-root testing/commutator losses to external local reoptimization deficits.


---

## 附录 F.4：外部比较分支文献索引

Read/rechecked 2026-10-23. Primary technical sources only. This file
distinguishes a mechanism suggested by a source from an imported theorem.
The actual \(G_n\) tail is not proved by any cited source.

### 1. Channel-context and amortized potentials

Andreas Winter and Dong Yang, *Potential capacities of quantum channels*,
IEEE Transactions on Information Theory 62, 1415--1424 (2016),
[arXiv:1505.00907v5](https://arxiv.org/abs/1505.00907).
The local full text `../../research_round23/root/sources/1505.00907.txt`
was reread at the potential definitions and Hadamard lifting/strong
additivity arguments. The contextual supremum alone is not a computable
tail bound. Hadamard lifting is an upper resource comparison and changes
what is available to the receiver; it is not a free replacement of the
physical singlet channel. Our Gibbs witness instead compares legal
finite-block input states of the original channel. Original full text is available locally from R23.

The recent *Geometric optimization for quantum communication*,
[arXiv:2509.15106](https://arxiv.org/abs/2509.15106), was reread in the
local full text at Section 4.5, Definitions 6--7, Theorem 2 and Remark 4.
Its amortization collapse concerns the unstabilized divergence of a
specific pair of channels. Remark 4 explicitly distinguishes the
arbitrary boundary-memory increment. We do not apply that collapse to
the present score, to arbitrary conditional channels, or to the physical
joint-gain tail. Source:
`../../research_round23/root/sources/2509.15106.txt`, lines 2211--2370.

Mark M. Wilde, *Entanglement-of-formation potentials for feedback-assisted
classical communication and randomness distillation*,
[arXiv:2610.04831](https://arxiv.org/abs/2610.04831), was already audited in
R23. Its preparation cost is a useful design principle. Its feedback and
formation-entanglement operational setting is not an upper-bound theorem
for our quantum score. We do not claim a new full rereading this round;
see the R23 source audit for the exact sections previously read.

### 2. Convex analysis and Bregman methods

Kerry He, James Saunderson and Hamza Fawzi, *A Bregman Proximal Perspective
on Classical and Quantum Blahut--Arimoto Algorithms*, IEEE Transactions
on Information Theory 70, 5710--5730 (2024),
[arXiv:2306.04492v3](https://arxiv.org/abs/2306.04492).
Primary PDF read at Definitions 3.8--3.9, Proposition 3.10, Theorem 4.7,
Section 6 and the nonconvex discussion near the conclusion. The standard
global rates use convexity and the stated relative-curvature assumptions.
C25.9 is only a minorization and supplies monotonic improvement; it does
not prove convexity or global convergence. C25.14--16 give a physical
symmetry obstruction to relying on a first-order stationary point.


The Gibbs variational step and the two-sided Holevo mixture calculation
in PROOFS.md are proved directly. They do not rely on importing an
unverified global-convergence result from this paper.

### 3. Quantum approximate tensorization and noncommutative conditioning

Ángela Capel, Angelo Lucia and David Pérez-García, *Quantum conditional
relative entropy and quasi-factorization of the relative entropy*,
Journal of Physics A 51, 484001 (2018),
[arXiv:1804.09525v2](https://arxiv.org/html/1804.09525v2).
The primary full-text HTML was read at Theorems 2, 3, 5 and 7 and their
hypotheses. The conditional relative entropy is a difference of full and
marginal relative entropies; quasi-factorization uses a specified
reference-state interaction coefficient. In our support-safe master the
three references are already products across the two channel blocks.
Applying their product-reference tensorization separately to A, E and B
does not compare those channels with the required signs. The outstanding
issue is a cross-channel, common-root weighted inequality, not a missing
ordinary reference tensorization. 

Giulio Gasbarri and Matt Hoogsteder-Riera, *Single-letter Chain Rule for
Quantum Relative Entropy*,
[arXiv:2510.16918v2](https://arxiv.org/abs/2510.16918), was reread in the
local text for its setting and checked against the earlier R23 audit.
Reference-dependent ensemble partitions do not automatically give one
common state-independent instrument that simultaneously preserves both
roots. C25.23--24 make a different, elementary incompatibility explicit
for local spectral shells. No chain rule is used to identify an HJW
preparation with a changed-channel bath branch.

### 4. Hypothesis-testing integrals and the finite signed band

Péter E. Frenkel, *Integral formula for quantum relative entropy implies
data processing inequality*, Quantum 7, 1102 (2023),
[arXiv:2208.12194v4](https://arxiv.org/abs/2208.12194).

Christoph Hirche and Marco Tomamichel, *Quantum Rényi and f-divergences
from integral representations*, Communications in Mathematical Physics
(2024), [arXiv:2306.12343v3](https://arxiv.org/abs/2306.12343).
The shared local primary full text
`../literature/2306.12343.txt` was read at Equations 1.3, 1.6, 1.7 and the
support convention, with the root's derivation checked in
`../root/TESTING_BAND.md`. Equation 1.6 is the quantum relative-entropy
testing integral; the \(\alpha=2\) case and Equation 1.7 give the BKM
testing-mass budget. We use these as existing theorems, then prove the
external preparation and spectral transfer estimates ourselves. The
integral does not make the signed physical compensation automatic.
Primary complete local copies of both sources were read in the shared literature folder.

### 5. Scope of the present contributions

C25's rigorous negative statements use the actual full-singlet channel:
its symmetric maximally mixed state has zero equivariant first-order
improvement despite linearly large external regret, and converting it
to near-optimal branch inputs in a true preparation costs linear Holevo
information. The same-channel ensemble transport and finite-band
closure interface are positive auxiliary results. No source search or
these results establishes a new numerical capacity value, closes the
physical band payment, or establishes literature novelty of the
auxiliary theorems.


---

## 附录 F.5：对抗审查分支文献索引

Read on 2026-10-23. Sources below are original papers or original preprints. A preprint's own theorem is distinguished from an independently established result of this project. Numerical diagnostics at several noise parameters are not substituted for the declared compact-interval quantifiers.

| Original source; passages actually read | What enters this audit | What does not follow |
|---|---|---|
| Zhen Wu, Zhihao Ma, James Fullwood, *On small perturbations of coherent information*, [arXiv:2507.16920v2](https://arxiv.org/html/2507.16920v2). Original Sections II–III, Criteria 1–3, the superadditivity Proposition 2, discussion, and Appendix A's support/rank entropy expansions; source PDF and extracted text in `sources/2507.16920.*`. | First versus second entropy variations must be distinguished, especially when an output acquires new support. A positive perturbation of a product of **known single-block optimizers** can certify superadditivity. It motivates independently testing the proposed BKM payment against near-pure states. | Their score is coherent information, not our `2 Ic-S`. A positive local Hessian at an arbitrary input is not a counterexample to the integrated deficit-paid inequality or a capacity theorem. The present audit instead proves explicit support-safe truncations and fully pays the integrated witness. |
| Nicholas LaRacuente, Graeme Smith, *Information Fragility or Robustness Under Quantum Channels*, [arXiv:2312.17450](https://arxiv.org/abs/2312.17450), original Theorems 1.1–1.2, Example 3.1, Lemma 3.2, and Sections 4.2–4.3, especially Theorem 4.11 and Proposition 4.13. Original source saved in `sources/2312.17450.*`. The journal version is CMP 407, 237 (2026). | Quantum mutual information admits no universal reverse contraction under arbitrarily weak Pauli noise. Commuting or already-smoothed variants require extra hypotheses, often with marginal spectral parameters. D.5 derives an explicit actual `K4` specialization rather than pretending its logical channel is depolarizing. | An unrestricted input fragility example does not settle what exact or near-capacity optimizers can do, nor control the signed receiver/environment comparison. The paper's positive commuting theorems cannot be imported after dropping commutativity or their spectral dependence. |
| Christoph Hirche, Marco Tomamichel, *Quantum Rényi and f-divergences from integral representations*, [arXiv:2306.12343v3](https://arxiv.org/abs/2306.12343), CMP 405, 208 (2024). Original definition of integral f-divergences, equations (1.6)–(1.7), Section 2.6, equations (2.60)–(2.63), and hockey-stick DPI. Full original and extracted text read from `../literature/2306.12343.*`. | The relative-entropy integral is exactly Umegaki relative entropy. The new `f(x)=x²−1` divergence is the BKM quadratic form; the two integral coefficients are both 2. This verifies A's hard-testing bridge and proves D.12–D.15's rank-controlled ultra-high cutoff. | This integral f-divergence is not silently identified with an arbitrary Petz or sandwiched divergence. DPI of the individual hockey-stick terms does not imply DPI, sign, or additivity for the signed `input+2 environment−2 Bob` combination. |
| Péter E. Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, [arXiv:2208.12194v4](https://arxiv.org/abs/2208.12194), Quantum 7, 1102 (2023). The relative-entropy integral and its monotonicity mechanism, read in the original text saved in `../literature/2208.12194.*`, together with the exact equivalent hockey-stick expression in the preceding source. | Gives the exact hypothesis-testing coordinates underlying A's bridge. D independently checks both fractional-linear changes of variables and the reverse-term payment needed for its dimension-free constants. | Rewriting the unknown optimized curvature integral is not itself a new upper bound. The remaining deficit-paid finite testing band is still open. |
| Toby Cubitt, David Elkouss, William Matthews, Maris Ozols, David Pérez-García, Sergii Strelchuk, *Unbounded number of channel uses are required to see quantum capacity*, [arXiv:1408.5115](https://arxiv.org/abs/1408.5115); published under the title *Unbounded number of channel uses may be required to detect quantum capacity*. Original main theorem, construction discussion, and Methods proof architecture on PDF pp. 2–4; `sources/1408.5115.*`. | An arbitrarily prescribed finite regularization depth can fail to detect positive capacity in a varying channel family. This prevents importing a free finite-step convergence principle. D.6 separately proves the actual logical implication `effective G tail + inherited rate equality -> computable depolarizing capacity`. | The original result is not a proof of uncomputability of ordinary quantum capacity, nor a prohibition on a noise-dependent modulus for a fixed qubit depolarizing family. Its channel dimensions are not held fixed in that theorem. |
| Salman Beigi, Marco Tomamichel, *Strong Converses for Quantum Channel Capacities from Blowing-Up Lemmata*, [arXiv:2609.11771v2](https://arxiv.org/abs/2609.11771). Original introduction, Theorem 1, and the stated one-shot code-conversion/low-degree Stinespring-image-projector interface. Read from root's `../literature/2609.11771.*`. | The new preprint's geometric interface may be worth transferring: low-degree image-projector approximations have a controlled projective tensor norm and convert weak-success codes. Its theorem is reported as a preprint claim, not independently re-proved here. | Strong converse above the **unknown regularized capacity** does not automatically furnish an effective finite-letter convergence modulus or a bound for our `G_n`. No rate threshold is replaced by a finite-block optimum in the source statement. |
| Tulja Varun Kondra et al., *Sharp Quantum Capacity Thresholds: Exponential Strong Converses for Degradable and Antidegradable Channels*, [arXiv:2608.01308v1](https://arxiv.org/abs/2608.01308). Original introduction, definitions of extension/post-processing, and the stated antidegradable-component upper-bound interface; read from root's `../literature/2608.01308.*`. | External channel upper bounds can be inserted into a rigorously certified `U(p)-a_n/n-T_f` remainder. The common noise convention must be converted: our `p` is total nonidentity Pauli probability. | Such a remainder need not vanish: its limit is the slack `U-Q`. The source is a recent preprint; the full strong-converse and Pauli-specialization proofs were not independently audited in this round. |

### Original contributions and independent checks

`PROOFS.md` proves a sharp product-root BKM budget, a dimension-free exact terminal payment, an explicit ultra-high-testing cutoff, an actual-model exponential pointwise spike including strictly full-rank complete-singlet states, and an actual-memory fragility estimate. A's mixture/hard-tail bridge and its coefficients were independently checked rather than accepted on agreement alone.

The new pointwise obstruction explicitly retains the integrated score: its net joint gain is rigorously negative. An inherited constant-cost length reduction also pads the spike into marginal `o(n)`-near-optimal inputs, showing why rate-near-optimality is insufficient for a universal pointwise polynomial-curvature lemma. This does not refute an integrated or exact-optimizer converse.

All mathematical claims proved here have formulas and quantifiers in `PROOFS.md`. No consulted source closes the actual effective `G_n` tail. The recent strong-converse results are relevant external interfaces, not evidence that the regularized optimization has already become effective.
