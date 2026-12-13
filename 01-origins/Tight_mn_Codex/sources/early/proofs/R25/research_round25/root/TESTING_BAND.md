# R25 主控推导：把真实 G 缺口定位为有限高阈值检验带

2026-10-23。以下是有限维、全块长的严格定位结果，不是已经证明的 G 尾界。对外使用前须与四路证明和证书合并检查。所有信息量以 bit 为单位，`ln` 是自然对数。

## 1. 固定目标与支撑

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

## 2. 引入已有的量子二元检验积分定理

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

## 3. 无谱隙的秩预算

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

## 4. 有限检验带定位定理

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

## 5. 对实际 dyadic 尾的精确影响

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

## 6. 连续信息密度坐标：精确换元，不是物理 CV 近似

令 x=(log₂γ)/n，则 (R25.16) 精确变为

\[
\frac{\mathcal B_{n,n^c}(\tau)}n
=\int_{c\log_2n/n}^{(c\log_2n+2\log_2d_n)/n}
H_{2^{nx}}(\tau)\,dx.
\tag{R25.22}
\]

由于 log₂d_n=n−(3/2)log₂n+O(1)，积分区间趋于 [0,2]。这给了一个有限区间上的 information-spectrum 响应曲线：待控制的是同一真实输入在指数阈值 γ=2^(nx) 下的联合可实现性，而不是低阶矩。这里只做了变量替换，没有假设 Gaussian、独立同分布逻辑输入或经典化，所以不能单凭 (R25.22) 宣称物理 CV 化已经闭合。

## 7. 真实 Pauli 核如何进入检验带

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

## 8. 结论的严格范围

本文件已经闭合：全支撑安全的检验表达、两端阈值误差、有限高阈值带、到 dyadic T_G 的显式累计误差、实际完整环境的加权检验锥。

本文件没有闭合：(R25.20) 对实际 C_F 的统一支付不等式。没有从本轮这些定理导出新的容量数值、tight m/n 的最终值或已知最优容量上界的改善。局部高曲率、线性 raw 带面积、严格正的环境 Dmax 都不能单独作为对该支付不等式的反例。

已有路线中的条件树/表示论/CV 应以能否证明 (R25.20) 为验收标准；只重新精确表达 C_F，或只对没有 δ 的 raw 面积求界，不能算作这一缺口的解决。

## 参考文献

1. P. E. Frenkel, Integral formula for quantum relative entropy implies data processing inequality, Quantum 7, 1102 (2023), https://arxiv.org/abs/2208.12194 。用于量子积分定理。
2. C. Hirche and M. Tomamichel, Quantum Rényi and f-divergences from integral representations, Communications in Mathematical Physics (2024), https://arxiv.org/abs/2306.12343 。Corollary 2.3、Eq. 1.7 用于 hockey-stick 与 BKM χ² 的精确字典。
3. F. Hiai, M. Mosonyi and M. Tomamichel, Hockey stick f-divergences (2026 preprint), https://arxiv.org/abs/2607.08760 。补充二元检验、非归一化与算子代数扩展的文献背景；本文件的有限维推导不依赖其新扩展。
4. M. Berta, L. Lami and M. Tomamichel, Continuity of entropies via integral representations (2024/2025), https://arxiv.org/abs/2408.15226 。说明用同一检验积分处理量子熵而非先经典化的已知方法；不把其连续性界当作 (R25.20) 的证明。
