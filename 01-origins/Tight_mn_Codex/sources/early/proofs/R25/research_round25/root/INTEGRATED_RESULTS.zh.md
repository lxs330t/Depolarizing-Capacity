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
