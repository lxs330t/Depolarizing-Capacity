# Round 11 B：局部重优化、带得分的子码分解与精确适用边界

状态：下列有限块长定理均由本文逐式证明；它们覆盖明确子类并给出可接合证书，但不证明所有码的主命题 M。本文不把已知熵恒等式和重新组织的接口声称为新的文献级结论。

所有信息量以 bit 为单位。噪声参数 p 是总非单位 Pauli 概率。完整参考、真实互补输出与完整 singlet 重数始终保留。

## 0. 对象、合法码与本轮结论

令 n>=4 为偶数，A_n=M_(n,0)，d_n=dim A_n=Cat_(n/2)，V_n 为实际 singlet 嵌入，

\[
K=K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n},\qquad
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a.
\tag{B0.1}
\]

对任意有限信道 C 及输入 τ，定义

\[
t_C(\tau)=2S(C\tau)-2S(C^c\tau)-S(\tau).
\tag{B0.2}
\]

π_P=P/rank P 的完整纯化参考为 R 时，

\[
t_C(\pi_P)=\log_2\operatorname{rank}P-2I(R:E).
\tag{B0.3}
\]

联合输入始终位于 A_n tensor A_n，物理嵌入为 V_n tensor V_n；不能替换成完整 A_(2n)。局部和联合 physical exact-k 码都满足相应压缩 Knill--Laflamme 条件，联合错误权重为 2n 个位置上的总权重。简并被保留。k 可取任意非负整数；最终采用继承的 k_n≈sqrt(n)/log n。

继承并已核查的两个输入整理预算为

\[
c_d\le\log_2(1+\ln d),\qquad
g_l=g(B_{n,k}),\quad B_{n,k}=\sum_{w=0}^{\min(2k,n)}3^w\binom nw,
\tag{B0.4}
\]

其中 g(1)=0、g(s)=s² h_2(1/s²)。具体地，对任意 τ∈D(A_n)，可先选择平坦码再选择 exact-k 子码，得到合法 Q 使

\[
t_K(\pi_Q)\ge t_K(\tau)-c_{d_n}-g_l.
\tag{B0.5}
\]

平坦正规形是 pointwise 存在性。为避免把分解标签熵与输入 Holevo 量混淆，重写所需短证明：设 τ 的非增谱为 λ_1,...,λ_d，令 α_j=j(λ_j−λ_(j+1))、λ_(d+1)=0，则 τ=Σ_j α_j π_(P_j)，P_j 为前 j 个谱向量的投影。输入 Holevo 量是 χ_A=S(τ)−Σ_jα_j log j，而一般不等于 H(α)。设 z_1=1、z_j=(j−1)^(j−1)/j^j，Z=Σ_jz_j，分部求和得到

\[
\sum_j\alpha_j\log j=-\sum_i\lambda_i\log z_i,
\quad
\chi_A=\log Z-D(\lambda\Vert z/Z)\le\log Z=:c_d.
\]

因为 z_j<=1/j，所以 Z<=Σ_(j<=d)1/j<=1+ln d。score 混合恒等式和 χ_B<=χ_A、χ_E>=0 给 t(τ)<=Σα_j t(π_Pj)+χ_A，故至少一个平坦项保留 t−c_d；随后用 Round 10 的 entropy-expurgation。选取改变的是合法输入准备，不是对已传输参考免费后选择。这是继承接口的短证，不声称本轮原创。

本文交付：

1. 实际 singlet 不可约协变信道的精确相对熵缺额恒等式与近满秩局部重优化界；
2. 任意局部参考态的模块梯度缺额推广，含明确的非驻点误差；
3. 带各子块实际得分的正交子码分解定理：环境能读的经典旗标与条件量子相关可以共同支付跨块收益；
4. 实际 exact-k 码类中仍存在指数大、完全没有产品向量的码，严格排除普适的“在 P 内部抽取产品子码”路线；
5. 所有界的适用范围与剩余 all-code 覆盖问题。

## 1. 先查阅的一手文献及适用性

| 来源 | 核查位置与可用内容 | 本文不作的推论 |
|---|---|---|
| Gundersen--Grassl--Popovski--Christensen--Wisniewski, *Puncturing Quantum Stabilizer Codes*, arXiv:2410.17754v2 | Introduction；Section III-A；Lemma 1；Sections III-D/F。逐坐标的 puncturing/shortening 及 stabilizer 生成元的变化 | 不推出任意非稳定子码在切去 n 个位置后仍保留次线性 score 损失；不自动保持 singlet 输入空间 |
| Bhat, *A completely entangled subspace of maximal dimension*, arXiv:quant-ph/0409032 | Theorem 1 与 Example 1，尤其反对角线系数和为零的矩阵子空间 | 完全无产品向量不等于有正得分，也不否定外部局部重优化 |
| Parthasarathy, arXiv:quant-ph/0405077 | 最大完全纠缠子空间维数 (d_1−1)(d_2−1) 的理论背景；本文件独立给所需构造 | 不据此宣布最优容量码必须完全纠缠 |
| Wu--Ma--Fullwood, *On small perturbations of coherent information*, arXiv:2507.16920v2 | Section III、Criterion 3、Appendix A，处理输入扰动、输出与环境支持、梯度和二阶变化 | 驻点不自动是全局最大值；相干信息优化结果不能不加输入熵项移植到 t=2I_c−S |
| Wilde--Hsieh, *The quantum dynamic capacity formula of a quantum channel*, arXiv:1004.0458v3 | 资源交易的准确操作意义；特别信道类的可加性 | 预共享纠缠或助手测量不是本项目免费的局部资源；该文未给实际退极化 t 的所需可加性 |
| Huber--Grassl, *Quantum Codes of Maximal Distance and Highly Entangled Subspaces*, arXiv:1907.07733 | exact-QEC 子空间与高阶局部边缘约束的联系 | 局部边缘一致并不推出跨半产品结构 |

原始链接：

- https://arxiv.org/html/2410.17754v2
- https://arxiv.org/pdf/quant-ph/0409032
- https://arxiv.org/abs/quant-ph/0405077
- https://arxiv.org/html/2507.16920v2
- https://arxiv.org/abs/1004.0458
- https://arxiv.org/abs/1907.07733

本轮的相关历史核查：Round 9 `entropy/CONDITIONAL_BRIDGE_AND_SCOPE.md` 已明确包含 t_12<=2a_n+3I_A 的一般估计和低熵产品混合界，且以 bit-flip 反例排除了仅靠输入纠缠量控制平坦 score 增益的捷径。因此本文第 4 节的低 MI 基础界是继承工具的显式合法码版本；第 5 节将它与真实环境旗标和子块负得分保留相结合。

## 2. 支持与不可约协变给出的实际相对熵恒等式

### 2.1 所有对数都在正确输出支持上定义

令 Ω=I_A/d，ω_B=KΩ。因为每个 τ<=dΩ，完全正性给

\[
K\tau\preceq d\,\omega_B.
\tag{B2.1}
\]

因此 supp Kτ⊂supp ω_B。环境同样有 K^cτ<=dω_E，ω_E=K^cΩ。定义 log ω 仅作用于其支持，在正交核空间任意固定为 0，不影响任何出现的迹。因此 p=0 等秩亏边界同样合法；这里没有假设环境在整个 4^n 维空间满秩。

### 2.2 实际物理协变与 Schur 引理

A_n 携带 S_n 的不可约表示 [n/2,n/2]，记为 U_π。实际嵌入满足 V_n U_π=P_π V_n，其中 P_π 置换物理位置。独立同分布噪声使

\[
K(U_\pi XU_\pi^\dagger)=P_\pi K(X)P_\pi^\dagger.
\tag{B2.2}
\]

选择每位点环境 C^4 的真实 Pauli Stinespring 表示。置换同样置换环境位置，于是 K^c 也协变。由于 Ω 不变，ω_B、ω_E 及其支持内对数都不变。故

\[
K^\dagger(\log\omega_B)=\beta I_A,\qquad
(K^c)^\dagger(\log\omega_E)=\epsilon I_A.
\tag{B2.3}
\]

这是在完整 input irrep 上使用 Schur 引理；没有丢弃任何输出重数或参考。

于是对任意 τ，交叉熵与 Ω 的相同：

\[
\operatorname{Tr}K\tau\log\omega_B
=\operatorname{Tr}\omega_B\log\omega_B,
\tag{B2.4}
\]

环境亦然。直接展开相对熵：

\[
\begin{aligned}
D_A&:=D(\tau\Vert\Omega)=\log d-S(\tau),\\
D_B&:=D(K\tau\Vert K\Omega)=S(K\Omega)-S(K\tau),\\
D_E&:=D(K^c\tau\Vert K^c\Omega)=S(K^c\Omega)-S(K^c\tau).
\end{aligned}\tag{B2.5}
\]

将三式代入 score，得到精确恒等式

\[
\boxed{t_K(\tau)-t_K(\Omega)=D_A-2D_B+2D_E.}
\tag{B2.6}
\]

相对熵非负与数据处理 D_B,D_E<=D_A 给

\[
-D_A\le t_K(\tau)-t_K(\Omega)\le3D_A.
\tag{B2.7}
\]

系数 3 对一般不可约协变信道不能改善：完全替换 Bob 输出的信道具有 t(τ)=−3S(τ)，达到右侧等号。这不是实际 p<=1/4 退极化信道的反例，只是说明协变性本身的边界。

### 2.3 联合码的近满秩补偿

联合输入携带 S_n×S_n 的不可约乘积表示。同一证明或直接乘积模算子得到，若 P 任意且 D=rank P，

\[
\Delta_P:=D(\pi_P\Vert\Omega^{\otimes2})
=2\log d_n-\log D,
\]
\[
t_{K^{\otimes2}}(\pi_P)
\le2t_K(\Omega)+3\Delta_P.
\tag{B2.8}
\]

对完整局部平坦码 I_A 用 Round 10 expurgation 可取合法 exact-k 子码 Q_p，满足 t_K(π_Qp)>=t_K(Ω)−g_l。故

\[
\boxed{
t_{K^{\otimes2}}(\pi_P)-2t_K(\pi_{Q_p})
\le3\Delta_P+2g_l.
}\tag{B2.9}
\]

P 本身甚至不必是 exact-k 码。局部 Q_p 可以随 p 变；选择不是后选择。于是 Δ_P<=u(n) 的全部输入以 r=3u+2g_l 闭合。这个结论对所有物理 p 有效，不用网格点。

**局限。** 对固定正噪声，真正具有正联合得分的困难码可以具有线性 Δ_P；C 分支给了实际 Ω 得分的显式估计，说明这种远离 Ω 的区域不能被忽略。近满秩桥是受控区域，不是 all-code converse。

## 3. 任意非均匀局部参考与可认证的驻点缺额

这一推广不要求 σ 是未知全局优化器。取某个明确的局部输入支持 S⊂A_n，σ 在 S 上严格正定。把信道视为限制在 S 上，输出支持问题与第 2.1 节相同。对 τ 支持于 S，定义

\[
G_\sigma=\log\sigma
-2K^\dagger(\log K\sigma)
+2(K^c)^\dagger(\log K^c\sigma),
\quad
\zeta_\sigma=\lambda_{\max}(G_\sigma)-\operatorname{Tr}\sigma G_\sigma\ge0.
\tag{B3.1}
\]

所有输入算子均限制在 S。对任意两个支持兼容的态 ρ、σ，直接由相对熵定义有

\[
S(\rho)-S(\sigma)
=-D(\rho\Vert\sigma)-\operatorname{Tr}(\rho-\sigma)\log\sigma.
\tag{B3.2}
\]

分别用于 input、Bob、environment，得到

\[
\begin{aligned}
t_K(\tau)-t_K(\sigma)
={}&D(\tau\Vert\sigma)-2D(K\tau\Vert K\sigma)
+2D(K^c\tau\Vert K^c\sigma)\\
&+\operatorname{Tr}(\tau-\sigma)G_\sigma.
\end{aligned}\tag{B3.3}
\]

因 Tr τG<=λmax G，最后一项<=ζσ。数据处理再给

\[
t_K(\tau)-t_K(\sigma)
\le3D(\tau\Vert\sigma)+\zeta_\sigma.
\tag{B3.4}
\]

如果 σ 是支持 S 内的满秩驻点，则对所有 traceless Hermitian X，t 的方向导数为 Tr XGσ=0，故 Gσ 为 scalar，ζσ=0。这里的驻点性质绝不意味着全局最优。Ω 的 ζ=0 则直接由不可约协变保证。

取两个明确的局部参考 σ_1、σ_2，支持分别 S_i，且联合 τ 支持于 S_1 tensor S_2。log tensor product 的相加性给

\[
G_{\sigma_1\otimes\sigma_2}=G_{\sigma_1}\otimes I+I\otimes G_{\sigma_2}.
\]

因此

\[
t_{K^{\otimes2}}(\tau)
\le t_K(\sigma_1)+t_K(\sigma_2)
+3D(\tau\Vert\sigma_1\otimes\sigma_2)
+\zeta_{\sigma_1}+\zeta_{\sigma_2}.
\tag{B3.5}
\]

再对每个 σ_i 使用 (B0.5)，选择实际合法局部码 Q_i，得到

\[
\boxed{
t_{K^{\otimes2}}(\tau)-t_K(\pi_{Q_1})-t_K(\pi_{Q_2})
\le3D(\tau\Vert\sigma_1\otimes\sigma_2)
+\zeta_{\sigma_1}+\zeta_{\sigma_2}
+c_{\dim S_1}+c_{\dim S_2}+2g_l.
}\tag{B3.6}
\]

这可用于一个显式 reference library：对每个联合输入选择能认证小右端的两个参考。所有输入和输出态、G 与 ζ 都是有限块长可计算对象；公式未调用未知 a_n 或 b_n。

**不可忽略的障碍。** 任意产品参考均有精确分解

\[
D(\tau_{12}\Vert\sigma_1\otimes\sigma_2)
=I(A_1:A_2)_\tau
+D(\tau_1\Vert\sigma_1)+D(\tau_2\Vert\sigma_2).
\tag{B3.7}
\]

故即使有无限多个产品参考，单靠 (B3.6) 也不能把线性跨半互信息变成次线性误差。这提示需要下一节保留可被环境读取的经典结构及负分数余量。

## 4. 继承的低跨半互信息界与合法局部码

对任意联合 τ，令 I_A=I(A_1:A_2)、I_B=I(B_1:B_2)、I_E=I(E_1:E_2)。逐项展开 score：

\[
t_{12}(\tau)-t_K(\tau_1)-t_K(\tau_2)
=I_A-2I_B+2I_E.
\tag{B4.1}
\]

数据处理 I_E<=I_A、I_B>=0 给右端<=3I_A。这已明确出现在 Round 9，不是本轮新发现。对 τ_i 用 (B0.5) 后，实际可选的局部码满足

\[
t_K(\pi_{Q_1})+t_K(\pi_{Q_2})
\ge t_{12}(\tau)-3I_A-2c_{d_n}-2g_l.
\tag{B4.2}
\]

因为任意 rank-one code 都合法且 t=0，也总能实现局部总得分 0。因此对每个 τ，至少可认证局部总得分

\[
u(\tau)=\max\{0,\ t_K(\tau_1)+t_K(\tau_2)-2c_{d_n}-2g_l\}.
\tag{B4.3}
\]

若另有明确局部码或 (B3.6) 的参考库，取这些可实现下界的最大值即可。重要的是：u 是可以由合法局部码实现的下界，不是将未知 b_n 换名。

## 5. 主交付：带实际得分的正交子码分解定理

### 5.1 分解、真实环境旗标与精确混合项

设 P 是任意联合 projection（可为 exact-k），作某个正交分解

\[
P=\bigoplus_{j=1}^mP_j,
\quad D_j=\operatorname{rank}P_j,
\quad\lambda_j=D_j/D,
\quad\tau_j=\pi_{P_j}.
\tag{B5.1}
\]

定义输入子码标签的 cq state

\[
\omega_{JBE}=\sum_j\lambda_j|j\rangle\langle j|\otimes U\tau_jU^\dagger,
\tag{B5.2}
\]

其中 U 为真实联合 Stinespring 等距映射。J 是分析 ensemble 的标签，并非协议额外得到的资源；它也不是独立的 Pauli 错误标签或随机擦除位置标签。全参考 R 从未被替换为 J。

令 χ_B=I(J:B)_ω、χ_E=I(J:E)_ω。因为输入子码正交，输入 Holevo 量 χ_A=H(J)。分别展开三个 entropy-of-mixture：

\[
t_{12}(\pi_P)=\sum_j\lambda_jt_{12}(\tau_j)+\kappa,
\quad
\kappa=2\chi_B-2\chi_E-H(J).
\tag{B5.3}
\]

又 χ_B<=H(J)，H(J|E)=H(J)−χ_E，所以

\[
\kappa\le 2H(J|E)-H(J).
\tag{B5.4}
\]

### 5.2 保留子块负得分的局部化证书

对每个 j，假定已经有合法局部码 pair 实现总得分至少 u_j>=0。至少可使用 (B4.3)。定义

\[
r_j=t_{12}(\tau_j)-u_j.
\tag{B5.5}
\]

r_j 允许为负，不能随意逐项取正部；负余量可以支付旗标的正贡献。设其中的实际局部 pair 得分为 v_j>=u_j。由于 max v_j>=Σλu_j，由 (B5.3) 有

\[
\max_jv_j\ge\sum_j\lambda_ju_j
=t_{12}(\pi_P)-\kappa-\sum_j\lambda_jr_j.
\]

故至少一个合法局部 pair 满足

\[
\boxed{
t_{12}(\pi_P)-t_K(\pi_{Q_1})-t_K(\pi_{Q_2})
\le\sum_j\lambda_jr_j+2\chi_B-2\chi_E-H(J).
}\tag{B5.6}
\]

为得到下面的显式上界，进一步选择 u_j 至少为 (B4.3) 的 baseline；已有其他证书时取两者的最大值。不能对一个任意较弱的 u_j（例如无条件只选 0）直接使用下面的第二项。由 (B4.1)--(B4.3) 得

\[
r_j\le\min\{t_{12}(\tau_j),\ 3I(A_1:A_2)_{\tau_j}+2c_{d_n}+2g_l\},
\tag{B5.7}
\]

从而有无需未知局部最优值的显式充分界

\[
\boxed{
t_{12}(\pi_P)-t_K(\pi_{Q_1})-t_K(\pi_{Q_2})
\le\sum_j\lambda_j\min\{t_{12}(\tau_j),\ 3I(A_1:A_2)_{\tau_j}+2c_{d_n}+2g_l\}
+2H(J|E)-H(J).
}\tag{B5.8}
\]

若选择更好的已认证 u_j，则直接使用更强的 (B5.6)。完整 χ_B 版本也比将 χ_B 上界为 H 的版本更强。最终希望控制的正误差可对整个右端取 max{0,·}，但不应先对每个 r_j 取正部。

### 5.3 两个精确边界检验

**纯纠缠联合码。** 若 rank P=1，则 t_12=0，因为 input pure 导致 S(B)=S(E)。选 m=1、u_1=0，(B5.6) 的右端严格为 0；不论 I_A 是否线性都闭合。若只要求 3ΣλI_A+flag 次线性，则会错误地排除这类本来平凡的输入。保留实际 score 正是修正这一问题。

**正交产品块。** 若

\[
P=\bigoplus_j(Q_{1j}\otimes Q_{2j}),
\tag{B5.9}
\]

则 τ_j=π_Q1j tensor π_Q2j，故 t_12(τ_j)=t(Q1j)+t(Q2j)。如果 P 是 joint exact-k 码，每个局部 Q_ij 也为 exact-k：先注意其产品空间是 P 的子空间，再对只作用于该半的 E^dag F 使用标量压缩条件并去掉另一半的非零投影。这保留所有简并系数。

因此可取 u_j=t(Q1j)+t(Q2j)，不论符号都可用这实际 pair；若和为负则另选 0 baseline 可使 r_j<=0。用 r_j<=0 得

\[
t_{12}(\pi_P)-\max_j[t(Q_{1j})+t(Q_{2j})]
\le2H(J|E)-H(J).
\tag{B5.10}
\]

这里 (B5.10) 直接选择原产品 pair，无需 u_j 非负的附加整理。若 χ_E>=H(J)/2，则 gain<=0；不要求环境完美读取全部标签。若有真实环境后处理的 J 解码器，错误概率 ε，则 Fano 与 Holevo 数据处理给

\[
H(J|E)\le h_2(\varepsilon)+\varepsilon\log_2(m-1),
\tag{B5.11}
\]

从而得到显式补偿预算。m=1 时 conditional entropy=0 单独处理。χ_E 的下界可以来自环境的任意 CPTP 后处理；对噪声随机旗标 S 的访问只可帮助构造该后处理，不能将 S 当成此处的输入子码标签 J。

### 5.4 低条件 MI 但不完全产品的子块

直接由 (B5.8) 或更松的版本，若某个分解满足

\[
3\sum_j\lambda_jI(A_1:A_2)_{\tau_j}
+2H(J|E)-H(J)\le v_I(n),
\]

则 M 对该 P 以 r=v_I(n)+2c_d+2g_l 闭合。这个较简单的充分条件只应用于经审核的输入类，不要求它对纯纠缠 rank-one 输入成立。普适研究应保留 (B5.6)/(B5.8) 的 score-aware 形式。

### 5.5 近似结构的显式连续性预算

令 ε=(1/2)||π_P−σ||_1<=1/2。物理联合信道的 Bob 维数 2^(2n)，环境维数至多 4^(2n)，输入维数不超过 2^(2n)。态距离经 channel 不增加，熵连续性分别给

\[
|t_{12}(\pi_P)-t_{12}(\sigma)|
\le 2(2n\varepsilon+h_2\varepsilon)
+2(4n\varepsilon+h_2\varepsilon)
+2n\varepsilon+h_2\varepsilon
=14n\varepsilon+5h_2(\varepsilon).
\tag{B5.12}
\]

因此，对一个有合法局部 code 证书的近似正交块混合 σ，可将其分解误差按 (B5.12) 支付。σ 不必是平坦态；一般混合恒等式将 H(J) 改为输入 Holevo 量 χ_A，完整预算为 2χ_B−2χ_E−χ_A。若 σ 的组件局部码还没有 exact-k 条件，必须另行支付局部 g_l，不能免费赋予。

## 6. 严格障碍：实际 exact-k 码可以完全没有产品向量

这一节的基础子空间是 Bhat 的已知构造；新在本项目中的用途是将其放入实际 singlet 乘积空间，再用已证 exact-k 正规形。

固定 A_n 的某个正交基 |0>,...,|d−1>。定义

\[
T:\mathbb C^d\otimes\mathbb C^d\to\mathbb C^{2d-1},
\quad T(|i\rangle\otimes|j\rangle)=|i+j\rangle,
\quad\mathcal S=\ker T.
\tag{B6.1}
\]

T 满射，故 dim S=d²−(2d−1)=(d−1)²。若 x tensor y∈S，则其像是两个多项式

\[
f_x(z)=\sum_{i=0}^{d-1}x_i z^i,\qquad
f_y(z)=\sum_{j=0}^{d-1}y_j z^j
\]

的乘积的系数向量。C[z] 无零因子，因此非零 x、y 不可能满足 T(x tensor y)=0。S 中不存在非零产品向量。

将 actual physical exact-k error-product operator system 压缩到 S。其维数 s 不超过 B_(2n,k)。Round 10 scalar compression theorem 给 projection P⊂S，满足 actual joint exact-k 条件，且

\[
\boxed{
\operatorname{rank}P\ge
\left\lceil\frac{(d_n-1)^2}{s^2}\right\rceil.
}\tag{B6.2}
\]

因为子空间包含关系，P 仍无任何非零产品向量。因此，不存在非零 Q_1 tensor Q_2<=P。这个反例位于本项目真正的 joint 输入空间，保留 physical KL 约束，对所有 p 通用。

若 k=k_n，有 log s=O(sqrt n)，则 (B6.2) 给 log rank P>=2log d_n−O(sqrt n)。更精确地，

\[
\Delta_P\le2\log s+2\log_2\frac{d_n}{d_n-1}.
\tag{B6.3}
\]

故第 2 节的外部局部重优化仍以 O(sqrt n) 支付这族码。

**这两个结论同时成立：** 码内产品抽取失败，而目标补偿关系在这族码上成立。这说明研究应允许重选局部比较码，而不把码几何上的无产品向量误判为容量反例。本文没有声称这族码具有正联合得分或接近实际容量。

## 7. 本轮对 M 的实际推进与尚缺部分

本文件给出下列可组合的输入类覆盖：

- 近满秩/小相对熵缺额类：式 (B2.9)；
- 对显式产品 reference library 相对熵较小且模块缺额可控的类：式 (B3.6)；
- 低跨半 MI 类：继承工具的合法码形式 (B4.2)；
- 环境可读取输入块标签、块内剩余相关可支付的类：式 (B5.6)/(B5.8)；
- 非正得分和任意纯联合码：0 baseline。

没有证明任意近最优 P 都落入这些类的并集。特别是以下情况仍然开放：码具有正得分、远离简单产品参考、跨半相关线性，同时任何可用正交输入分解的环境标签信息与块内得分预算都不足。环境的量子信息可能不适合压缩成单个可读经典旗标，不能以“环境能看到某些低阶数据”替代覆盖证明。

因此最具体的剩余接口是：构造某个真正使用 actual weighted common-W Gram 的泄漏证书或 input code decomposition，使 (B5.6) 的整个有符号预算，或主控直接的泄漏+局部码证书，被统一上界为有效可求和的 r_I(n)。本文件不把这个剩余接口的命名当作已解决问题。

## 8. 有限矩阵诊断与交叉审查

`python3 research_round11/local_codes/check_localization.py` 使用 NumPy，已运行 PASS，输出 `localization_checks.json`。它在五个不同物理参数上从全部 256 个四-spin Pauli Kraus 算子重建 actual K_4，检查 Ω 模块拉回标量性及非均匀参考 Bregman 恒等式；另检查三个不同产品信道的乘积梯度、五个随机正交子码分解的有符号预算、嵌套平坦分解，以及 d=2,...,8 的 convolution kernel 整数基。kernel 秩由模 101 消元给非零整子式证据，T 乘 kernel basis 为零则用整数精确检查。

矩阵熵诊断使用浮点，既不认证参数区间，也不代替上述解析全块长证明。所有新定理的证据仍是正文逐式推导。

D 分支独立核查了第 0--3 节、子码分解常数和无产品向量构造，并指出 (B5.7) 必须明确选择不弱于 (B4.3) 的 baseline；正文已修正。B 分支独立逐式核查 D 的 Sections 3--10，包括增加正得分独立量子组件后仍保留公共相关、相同 global k_N 下的 KL 闭合、显式起点常数，以及 pure-padding 局部替换的 r=0 证书。此为内部交叉审查，不是外部同行评审。

## 9. 附加精确校准：实际八-spin 纠错码给 F_4^[1]>0

本节只校准不能要求逐块 remainder=0。它不是主 k_n 序列的反例：尤其 k_4=0，而本节刻意使用 k=1。它也不作为本轮主要渐近进展，不声称新的编码纪录。下面完整证明避免仅靠单个噪声点的数值判断。

### 9.1 局部 A_4 不存在二维 exact-one-error 码

取 Round 10 的实正交 singlet 基 |s_0>,|s_1>，逻辑 Pauli 记为 X,Y,Z。SU(2) 选择规则和交换算子恒等式给

\[
V_4^\dagger\sigma_i^aV_4=0,
\qquad
V_4^\dagger\sigma_i^a\sigma_j^bV_4
=\frac{\delta_{ab}}3V_4^\dagger(2S_{ij}-I)V_4
\quad(i\ne j).
\tag{B9.1}
\]

V_4 和 transposition S_ij 都为实矩阵，且 S_ij=S_ij^T。因此右侧为实对称 2×2 矩阵，属于 span{I,X,Z}。同一位置的 Pauli 乘积则为 I 或压缩为零的单 Pauli。

因为 s_0 的前两位置为 singlet、s_1 的前两位置为 triplet，

\[
V_4^\dagger(\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2)V_4
=\operatorname{diag}(-3,1).
\tag{B9.2}
\]

这不是标量，而它是 exact-one-error product system 中的算子。A_4 只有二维；任何 rank-two code 都是整个 A_4，故不满足该标量压缩条件。rank-one code 总满足且 t=0，所以

\[
\boxed{b_4^{[1]}(p)=0\quad\text{对所有 }p.}
\tag{B9.3}
\]

### 9.2 联合 A_4 tensor A_4 中的二维 exact-one-error 码

定义逻辑投影

\[
P=\frac{I_4+Y\otimes Y}{2}.
\tag{B9.4}
\]

其 rank=2，一组正交基为

\[
|0_C\rangle=(|s_0s_0\rangle-|s_1s_1\rangle)/\sqrt2,
\qquad
|1_C\rangle=(|s_0s_1\rangle+|s_1s_0\rangle)/\sqrt2.
\tag{B9.5}
\]

所有 physical weight<=2 Pauli 压缩至两个 singlet 半块后，或者为零（跨半两个 single Pauli），或者位于

\[
\operatorname{span}\{I,X\otimes I,Z\otimes I,I\otimes X,I\otimes Z\}.
\tag{B9.6}
\]

每个非恒等生成元 A 都与 Y tensor Y 反对易，因此

\[
PAP=\tfrac14 A(I-Y\otimes Y)(I+Y\otimes Y)=0.
\tag{B9.7}
\]

故 physical weight<=2 的每个 Pauli 都压缩为标量；任意两个 weight<=1 errors 的乘积均在这个 span 中，因而 physical eight-spin code 精确纠正所有单位置 Pauli 错误。这保留了简并与完整参考。

### 9.3 真实噪声下的整个连续参数区间得分

真实 N_p^tensor8 的错误数服从 Binomial(8,p)。令 ε 是至少两个错误的概率。由 28 对位置的 union bound，

\[
\varepsilon=1-(1-p)^8-8p(1-p)^7\le28p^2.
\tag{B9.8}
\]

上述 KL 条件给 Bob-only CPTP recovery，其有效逻辑信道可写为

\[
\mathcal D\circ\mathcal N_p^{\otimes8}\circ\operatorname{Ad}_{W_C}
=(1-\varepsilon)\operatorname{id}_2+\varepsilon\mathcal M
\tag{B9.9}
\]

其中 M 为某个 CPTP map。理由是低错误分支的归一化 Pauli mixture 被同一 recovery 精确纠正，高错误分支归一化后仍为 CPTP。p=0 以连续延拓解释。

对逻辑 π=I/2，输出 Bob entropy 由凹性下界为 1−ε。解码后的 RB 态与 Φ_2 的重叠至少 1−ε；记 q=1−<Φ_2|ρ_RB|Φ_2><=ε。在 {Φ_2,I−Φ_2} 上 pinching 增大熵，三维正交补的熵至多 log3，所以

\[
S(RB)\le h_2(q)+q\log3
\le h_2(\varepsilon)+\varepsilon\log3,
\quad 0\le\varepsilon\le3/4.
\tag{B9.10}
\]

后一单调性由导数 log[3(1−q)/q]>=0 验证。相干信息在 Bob 后处理下不增加，故真实未解码信道的得分满足

\[
t_{K_{4,p}^{\otimes2}}(\pi_P)
\ge1-2\varepsilon-2h_2(\varepsilon)-2\varepsilon\log3.
\tag{B9.11}
\]

现在对整个 0<=p<=1/128，有 ε<=ε_0=7/4096。使用

\[
h_2(x)\le x\log_2(e/x),\quad
\log_2(4096/7)<10,\quad \log_2e<3/2,\quad\log_23<2,
\]

及 x log(e/x) 在 (0,1] 上单调增加，得到

\[
\boxed{
\forall p\in[0,1/128],\qquad
t_{K_{4,p}^{\otimes2}}(\pi_P)
\ge1-29\varepsilon_0
=\frac{3893}{4096}>\frac{19}{20}.
}\tag{B9.12}
\]

其中 log_2e<3/2 可由 ln2>2/3（atanh 的正项级数）直接证明。结合 (B9.3)，

\[
F_4^{[1]}(p)\ge3893/4096>0
\quad(p\in[0,1/128]).
\tag{B9.13}
\]

这是一条严格区间结论，并非固定点试验。它说明 exact low-weight correction 并不自动给 joint-vs-local constrained optimum 的逐块严格可加性。所需主目标仍是有效几何尾项；有限块长允许正 gain。

### 9.4 有限精确证书与作用范围

`python3 -S research_round11/local_codes/certify_eight_spin_code.py` 仅用标准库与 Q(sqrt3) 精确分数运算。为避免 sqrt2，使用 (B9.5) 中去掉 1/sqrt2 的两列，先验证 Gram=2I，再对全部 1+24+252=277 个 weight<=2 physical Pauli 验证标量压缩。整体 i 相位不改变该条件。另给出 weight-three Pauli X_1Y_2Z_3 的非标量压缩，验证此码的 distance 正好为 3。输出 `eight_spin_code_certificate.json`。

本节的 F_4^[1] 与主序列 F_4^[k_4] 必须区分；在主序列 k_4=0 时，局部完整 A_4 是允许的比较码，因此 (B9.13) 不能用作主命题 M 的反例，也不能推出渐近 rate 存在线性增益。

