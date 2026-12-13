# tight m/n：精读后的弱滤波支付与条件响应结构

日期：2026-10-24。研究对象：实际独立退极化噪声、完整 singlet 输入、单向 LOCC 操作归约；所有熵和相对熵以 2 为底。

这一轮没有证明新的容量数值界，也没有闭合 G_n 尾界。集中阅读后，得到一条在既有局部分支比较定理上成立的细化：**对明确构造的弱滤波，局部重优化成本可以按失败质量支付；对于第一次失败即停止的任意有限历史，参考—记录信息至多为 2 bit，完整支付界可以不含历史深度或访问位置并集的大小。** 这依赖特殊的成功保像与有界危险率结构，不是任意历史树定理。同时，给出了条件响应不能沿用单条熵曲线相对下界的解析例子。本文把这些独立推导与原文已有结论分开。

## 1. 模型与本轮真正要连接的对象

\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\quad0<p<\frac14,
\quad\lambda=1-\frac{4p}{3}.
\]

对偶数 n，令

\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\qquad
K_n=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\]

K_n 的实际 Stinespring 等距记为 W；输入的完整纯化参考记为 R。定义

\[
t_K(\rho)=S(\rho)-2I(R:E)=2S(B)-2S(E)-S(\rho),
\quad a_n=\max_\rho t_{K_n}(\rho),
\]

\[
G_n=\max_\tau t_{K_n\otimes K_n}(\tau)-2a_n.
\]

本轮沿用已固定的操作率归约与尾部恒等式，不重新审定全部历史证明。特别是 G_n 的输入是 A_n⊗A_n，不能把跨块 swap 后的任意 A_(2n) 态免费用于该优化。

第27轮已经证明：实际环境仪器若只作用于 k 个物理噪声位点，其任意规范分支信道 F_h 满足

\[
\alpha_h:=\max_\eta t_{F_h}(\eta)\le a_n+\mathfrak C_k,
\qquad\mathfrak C_k=3k+11\log_2(k+1).
\tag{1}
\]

该界来自完整 Schur 扇区、实际补全态和外部局部重新优化；不要求输入近最优，也覆盖稀有分支。这是本报告支付定理的前提，来源为 [第27轮报告](https://chatgpt.com/library?file_id=libfile_ff16348faa5081919dc7e92180672ed7&account_id=personal) 的 (27.19)–(27.28)。本轮只细化它在特殊仪器结构中的使用方式。

## 2. 精读了什么，以及真正学到的证明操作

| 原文 | 复核位置 | 取走的证明操作 |
|---|---|---|
| [Beigi–Mehrabi, 2610.28902v1](https://arxiv.org/html/2610.28902v1) | §6.1–6.4，尤其 Proposition 30 的正部核与单交叉证明 | 让同一个检验核控制整条响应曲线；选能在换测量基后继续使用的条件量 |
| [Gao–Guo–Wang, 2610.28600v1](https://arxiv.org/html/2610.28600v1) | Appendix B.2、D.1–D.3、F.1–F.2 | 将近恒等滤波补成真实 instrument，保留成功/失败；把误差放回原态上的条件预算 |
| [Hirche, 2610.03706v1](https://arxiv.org/html/2610.03706v1) | §3.2 的 coherent-qubit 积分与完整比较条件 | 二次检验必须保持正确权重和参考；多个 score 的相容性不能由分别最优化替代 |
| [Zhu–Wang, 2607.24693v3](https://arxiv.org/html/2607.24693v3) | Supplement S4–S6 的 variance、左右权重和 BKM 比较 | 物理 Hermitian observable 的共同方差比较，才可进入有限熵；代数上的非 Hermitian 重构不够 |
| [Fang, 2610.00187v1](https://arxiv.org/html/2610.00187v1) | §3.1 和 Appendix A 的参考态/生成元校准 | 先固定要接触的局部最优价格，再调比较算子，避免接受一个不匹配目标的松界 |

另核对 [Buscemi, 2610.29696v2](https://arxiv.org/html/2610.29696v2) 的标准/最大散度区别，以及 [Jain, 2610.21410v1](https://arxiv.org/html/2610.21410v1) Lemma 4.2 的边缘替换。没有声称逐行审定这些预印本的所有结果。

最具体的收获是：**比较态的合法性和被丢弃的失败分支必须进入推导，而不是事后再用连续性补上。** 下面按这一点构造实际操作。

## 3. 实际浴中的精确输入滤波：一个可直接核查的构造

### 3.1 加权 Pauli 右乘表示

取 k 个物理位点的子集 S。记 Pauli 字为 P_a，其实际概率为 w_a>0，

\[
W_S=\sum_a\sqrt{w_a}P_a\otimes|a\rangle_{E_S},\qquad
D_p=\operatorname{diag}(\sqrt{w_a}).
\]

对任意物理算子 L，定义矩阵 R_L：

\[
P_aL=\sum_b(R_L)_{ab}P_b,\qquad
(R_L)_{ab}=2^{-k}\operatorname{Tr}(P_b^\dagger P_aL).
\]

置

\[
T_L=D_pR_LD_p^{-1}.
\tag{2}
\]

逐个环境分量计算：

\[
\sum_b(T_L)_{ab}\sqrt{w_b}P_b
=\sqrt{w_a}P_aL.
\]

因此

\[
\boxed{(I_B\otimes T_L)W_S=W_SL.}
\tag{3}
\]

它保留任意附加参考和其余物理系统。Pauli 基在 Hilbert–Schmidt 内积下正交，右乘 L 的算子范数为 ||L||，故

\[
\|R_L\|=\|L\|,\qquad
\|T_L\|\le r_p^k\|L\|,
\quad r_p=\sqrt{\frac{3(1-p)}p}.
\tag{4}
\]

这里是实际 Pauli 权重的条件数；没有以无权误差代数替代真实噪声。

若 L 作用在 S 并与 SU(2) 的共同旋转交换，则它保持整个 A_n。于是 (3) 的成功后验是合法完整 singlet 输入。局部置换及其 Hermitian 线性组合提供这样的 L。完整重数不需删除。

### 3.2 近恒等正滤波和二值实际 instrument

令 X_S=X_S^†、||X_S||≤1、X_S 与共同 SU(2) 旋转交换。取

\[
L=I+\varepsilon X_S,\quad0<\varepsilon<1,
\quad h=\varepsilon r_p^k,\quad c=(1+h)^{-1}.
\]

L 正定。由 (4)，||T_L−I||≤h，故以下两个实际环境 Kraus 算子合法：

\[
A_s=cT_L,\qquad A_f=(I-c^2T_L^\dagger T_L)^{1/2}.
\tag{5}
\]

它们均只作用于 E_S。成功分支满足

\[
(I_B\otimes A_s)W=cWL.
\]

因此其规范分支信道恰为 K_n，输入变成 LρL/Tr(L²ρ)。失败输入效应是

\[
D_f=I-c^2L^2.
\]

令

\[
\eta=\operatorname{Tr}(D_f\rho),\quad v=\|D_f\|,
\quad0\le\eta\le v\le\bar v,
\]

\[
\boxed{
\bar v=1-\frac{(1-\varepsilon)^2}{(1+\varepsilon r_p^k)^2}
\le2\varepsilon(1+r_p^k).
}
\tag{6}
\]

因为 h>ε（k≥1），D_f 也正定。成功保持原信道，失败只改变 k 位点噪声；两者都保留实际后验和完整参考。

注意：成功分支的“仍是 K_n”不意味着整个 instrument 都能在原 Stinespring 像内。下一节会证明为何不能要求后一件事。

## 4. 按失败质量支付的局部重优化定理

### 4.1 一个无参考维数的稀薄记录界

设任意二值输入 POVM 的一个效应满足 0≤D_f≤vI，失败概率 η=Tr(D_fρ)。对任意参考扩张及其记录 Z，有

\[
\boxed{I(R:Z)\le v\,h_2(\eta/v)\le v,}
\tag{7}
\]

v=0 时右侧定义为零。

证明：先掷与输入独立的硬币 G，Pr(G=1)=v。G=0 时总是输出 s；G=1 时测量 {D_f/v,I−D_f/v}。忽略 G 后正好得到原 POVM 的参考—记录态。因此

\[
I(R:Z)\le I(R:ZG)
=vI(R:Z\mid G=1)
\le vH(Z\mid G=1)=v h_2(\eta/v).
\]

这是分析性构造，不给原任务免费增添参考信息。它避免把每个弱步骤的记录都粗估为 h_2(η)，造成无必要的 ε log(1/ε) 累计。

可选的状态敏感界为

\[
I(R:Z)\le\log_2\left(1+
\frac{\operatorname{Tr}\rho D_f^2-\eta^2}{\eta(1-\eta)}\right),
\quad0<\eta<1.
\tag{8}
\]

证明要点：对参考—记录 cq 态相对于 ρ_R⊗ρ_Z，用 D(ω||σ)≤log₂Tr(ω²σ^{-1})，再代入两个效应。满秩输入时得到等式的 RLD 二次项；奇异输入限制在参考支撑上，所得二次项不超过式 (8) 的分子。该上界仅用于记录成本，不用来替换环境 Umegaki 泄漏。

### 4.2 支付界

对真实高效 instrument 的两个规范后验 (F_z,ρ_z)，定义

\[
\alpha_z=\max_\omega t_{F_z}(\omega),\quad
\bar\delta^{\rm br}=\sum_zq_z[\alpha_z-t_{F_z}(\rho_z)],
\quad\delta(\rho)=a_n-t_{K_n}(\rho).
\]

这里对完整环境实施的 instrument 是证明中的分析操作，不向 Alice 或 Bob 免费开放环境。第27轮的匹配恒等式是

\[
t_{K_n}(\rho)=\sum_zq_zt_{F_z}(\rho_z)-\mathcal P(\rho),
\quad\mathcal P=I(R:Z)+2I(R:Z\mid B),
\quad\mathcal W=\mathcal P+I(R:Z).
\tag{9}
\]

本轮构造中，成功分支 α_s=a_n，失败分支由 (1) 满足 α_f≤a_n+𝔠_k。因此

\[
\begin{aligned}
\bar\delta^{\rm br}+\mathcal P
&=(1-\eta)\alpha_s+\eta\alpha_f-t_K(\rho)\\
&\le\delta(\rho)+\eta\mathfrak C_k.
\end{aligned}
\]

结合 (7)，得到

\[
\boxed{
\bar\delta^{\rm br}+\mathcal P\le\delta(\rho)+\eta\mathfrak C_k,
}
\tag{10}
\]

\[
\boxed{
\bar\delta^{\rm br}+\mathcal W
\le\delta(\rho)+\eta\mathfrak C_k+v h_2(\eta/v)
\le\delta(\rho)+v(\mathfrak C_k+1).
}
\tag{11}
\]

这些界对全部块长和全部输入成立；其依赖为 p、k、ε，没有隐藏 n 或参考维数。若要成功概率接近 1，应取 εr_p^k≪1；不能固定 ε 后任意增大支持。成本中的 r_p^k 不能忽略，尚未优化该辅助常数。

这是第27/28轮支付界在特殊实际仪器上的细化，**不是新的任意 instrument 定理或最终容量上界**。

### 4.3 与相关提取连接

该实际 instrument 在输入侧对应高效仪器

\[
\mathcal M=\{cL,\sqrt{D_f}\}.
\]

对联合输入 τ_(A1A2)，定义保留记录的相关破坏量

\[
d_{\mathcal M}
=I(A_1:A_2)_\tau-I(A'_1Z:A_2)_{\mathcal M(\tau)}.
\]

第28轮已证明，同一真实切割下

\[
\mathcal W_1(\tau_1)-\mathcal W_{12}(\tau)\ge2d_{\mathcal M}(\tau).
\]

将 (11) 用于边缘 τ1，得

\[
\boxed{
2d_{\mathcal M}(\tau)+\bar\delta_1^{\rm br}
+\mathcal W_{12}(\tau)
\le\delta_1+\eta\mathfrak C_k+v h_2(\eta/v).
}
\tag{12}
\]

所有项来自同一实际操作；式 (12) 不假定边缘最优。它新增的是可调节到零的操作成本，尚未证明这些弱探针覆盖全部正净联合收益。

### 4.4 可构造的局部比较态

第27轮对失败分支有显式 Schur 分解和合法补全；可选一个比较态 ζ_f，使 t_K(ζ_f)≥t_(F_f)(ρ_f)−𝔠_k。成功比较态直接取 ρ_s。因此

\[
(1-\eta)t_K(\rho_s)+\eta t_K(\zeta_f)
\ge t_K(\rho)+\mathcal P(\rho)-\eta\mathfrak C_k.
\tag{13}
\]

这是一项实际比较态收益，右侧没有未知容量。它不保证右侧严格高于根输入；是否有净改善取决于同一操作的价格与失败成本。

## 5. 第一次失败即停止：不按历史深度付费

考虑有限 T 步。只在之前全成功的分支继续进行上述弱滤波，第一次失败后停止。各步可作用在不同物理子集 S_j，大小为 k_j。令 s_j 为到达第 j 步的概率，η_j 为到达后失败的条件概率，q_j=s_jη_j；另有全成功叶。

**结构事实：**全成功叶的规范信道是 K_n 的输入酉重参数化，最优值仍为 a_n。第一次在 j 失败的叶信道，是该步 k_j 位点失败信道的输入酉重参数化，故最优值至多 a_n+𝔠_(k_j)。

证明：前面成功滤波的乘积记为 A，且 A 可逆。第 j 步失败对应的规范输入算子记为 M_f>0。根输入到该叶的输入矩阵为 M_f A。其极分解

\[
M_fA=U|M_fA|
\]

中的 U 为 A_n 上的酉；右侧正因子是该叶的规范输入更新，U 进入分支信道，不改变其最大得分。前面访问过多少物理位置，已经吸收到允许重新优化的输入中。最终失败信道自身只改变 S_j 上的噪声。

把全部叶合为一个实际 instrument，用 (9) 得

\[
\boxed{
\bar\delta^{\rm leaf}+\mathcal P_{\rm tree}
\le\delta(\rho)+\sum_{j=1}^Tq_j\mathfrak C_{k_j}.
}
\tag{14}
\]

若 k_j≤k，则 Σq_j≤1，故

\[
\boxed{
\bar\delta^{\rm leaf}+\mathcal P_{\rm tree}
\le\delta(\rho)+\mathfrak C_k.
}
\tag{15}
\]

此处不出现 T、历史叶数或访问位置并集的大小。原因是特殊的成功分支结构，而非一般历史都能省略并集成本。

对 W 仍须保留根参考—记录信息。链式法则和 (7) 给

\[
I(R:Z_{\rm tree})\le\sum_js_jv_jh_2(\eta_j/v_j).
\]

从而

\[
\boxed{
\bar\delta^{\rm leaf}+\mathcal W_{\rm tree}
\le\delta(\rho)+\sum_js_j
\left[\eta_j\mathfrak C_{k_j}+v_jh_2(\eta_j/v_j)\right].
}
\tag{16}
\]

对本轮特定的缩放选择，还能给根参考—记录信息一个统一常数界。令 α_j=r_p^(k_j)，则失败效应满足

\[
a_jI\preceq D_{f,j}\preceq b_jI,
\quad a_j=1-\frac{(1+\varepsilon_j)^2}{(1+\alpha_j\varepsilon_j)^2},
\quad b_j=1-\frac{(1-\varepsilon_j)^2}{(1+\alpha_j\varepsilon_j)^2}.
\]

因为 α_j≥r_p≥3，

\[
\frac{b_j}{a_j}
=\frac{\alpha_j+1}{\alpha_j-1}
\frac{2+\varepsilon_j(\alpha_j-1)}{2+\varepsilon_j(\alpha_j+1)}
\le2.
\]

于是 η_j≥a_j、I(R:Z_j|到达该步)≤b_j≤2η_j。对链式法则求和，

\[
\boxed{I(R:Z_{\rm tree})\le2\sum_js_j\eta_j\le2.}
\tag{16a}
\]

从而当所有 k_j≤k 时，

\[
\boxed{
\bar\delta^{\rm leaf}+\mathcal W_{\rm tree}
\le\delta(\rho)+\mathfrak C_k+2.
}
\tag{16b}
\]

若各步 k_j≥k_*，常数 2 还可替换为

\[
\zeta(p,k_*)=\Gamma_*h_2(1/\Gamma_*),\qquad
\Gamma_*=\frac{r_p^{k_*}+1}{r_p^{k_*}-1}\le2.
\tag{16c}
\]

理由是 h₂(t)/t 随 t 不增，将 (7) 除以 η_j，再使用 η_j/b_j≥1/Γ_*。关键量是输入与记录的互信息；记录本身可有很多值，其 Shannon 熵无需有统一常数上界。

对没有这个缩放性质、但仍成功保像的其他停止 instrument，也可用 I(R:Z_tree)≤P_tree，得到粗而无深度的

\[
\bar\delta^{\rm leaf}+\mathcal W_{\rm tree}
\le2\delta(\rho)+2\sum_jq_j\mathfrak C_{k_j}.
\tag{17}
\]

**边界：**这仍未证明终止时跨块相关已被去掉。过程可能很早失败，留下一个仍困难的联合输入。式 (14)–(17) 控制的是历史支付，不是终端 G 的有效 reduction。不能靠把 T 取很大就宣称闭合容量。

## 6. 单条熵曲线有统一形状；条件差未必有

### 6.1 单条曲线的正混合表示（本轮重构）

令 U=U^†=U^{-1} 作用于任意有限维系统，允许任意量子记忆。置

\[
\rho_0=\frac{\rho+U\rho U}{2},\quad A=\rho-\rho_0,\quad
\rho_r=\rho_0+rA,\quad J(r)=S(\rho_0)-S(\rho_r).
\]

Uρ0U=ρ0、UAU=−A，因此 Tr(A logρ0)=0。2610.28902 的正部积分给

\[
J(r)=\frac{r^2}{\ln2}\int_0^1\frac{k(x)}{1-r^2x^2}\,dx,
\qquad k(x)=2\operatorname{Tr}(A-x\rho_0)_+.
\tag{18}
\]

令 f(x)=||A−xρ0||_1，则 k(x)=f(x)−x。f 为偶凸、1-Lipschitz 函数；因 −ρ0≤A≤ρ0，k 在 [0,1] 上凸、非负、不增，且 x≥1 时为零。

凸函数的分布二阶导数给有限正测度 ν：

\[
k(x)=\int_{(0,1]}(t-x)_+\,d\nu(t),\qquad
\nu((0,1])=-k'_+(0)\le1.
\tag{19}
\]

具体地，ν 在 (0,1) 内是 k''，在 1 处加质量 −k'_−(1)。令

\[
\phi(t)=1-h_2((1+t)/2).
\]

将 (19) 代入 (18)，使用 Tonelli 和直接积分，得到

\[
\boxed{J(r)=\int_{(0,1]}\phi(rt)\,d\nu(t).}
\tag{20}
\]

它是精确的标量正混合表示，不是将量子态或量子操作变成一个经典可模拟模型；所有记忆信息仍编码在输入决定的 ν 中。不主张此表示具有文献首创性。

由 φ 的正系数级数

\[
\phi(t)=\frac1{\ln2}\sum_{m\ge1}\frac{t^{2m}}{2m(2m-1)},
\]

有 φ(rt)≤r²φ(t)。比值 φ(rt)/φ(t) 随 t 不增：正权重 t^(2m) 随 t 增大偏向高阶，而 r^(2m) 随阶数不增；逐项交叉相乘即得。故其最小值在 t=1，为 φ(r)。于是

\[
\boxed{\phi(r)J(1)\le J(r)\le r^2J(1).}
\tag{21}
\]

下界由 |+⟩ 取等；上界由趋于全混合的 qubit 态达到极限。参考和维数任意。

### 6.2 一个明确的条件响应障碍

令 Q 为 qubit，Y 为经典 bit，

\[
\rho_\varepsilon^{QY}
=\frac12\sum_{y=0}^1|y\rangle\langle y|\otimes
\frac{I+t_yX}{2},
\quad t_0=1,\quad t_1=1-2\varepsilon,
\quad0<\varepsilon<\frac12.
\]

对 Q 作 Z 去相干，沿同一 r 路径定义全态和 Q 边缘的 J。条件差为

\[
\begin{aligned}
F_\varepsilon(r)
&=J_{QY}(r)-J_Q(r)\\
&=\tfrac12\phi(r)+\tfrac12\phi(r(1-2\varepsilon))
-\phi(r(1-\varepsilon))\ge0.
\end{aligned}
\tag{22}
\]

它等于均匀二值 orbit 标签 Z 与 Y 给定 Q 的 CMI，也等于对应相对熵的部分迹损失。对每个固定 r<1，Taylor 展开给

\[
F_\varepsilon(r)
=\frac{\varepsilon^2r^2}{2\ln2(1-r^2)}+O_r(\varepsilon^3),
\]

而端点严格有

\[
F_\varepsilon(1)=h_2(\varepsilon/2)-\tfrac12h_2(\varepsilon)
=\frac\varepsilon2+O(\varepsilon^2).
\]

所以

\[
\boxed{\frac{F_\varepsilon(r)}{F_\varepsilon(1)}\longrightarrow0\quad(r<1).}
\tag{23}
\]

这否定把 (21) 直接提升成所有条件差的输入无关相对下界。它甚至只需要可交换态，不能将困难全归因于非对易纠缠。

更具体地，条件正部核为

\[
k_{\rm cond}(x)=\tfrac12(1-x)_+
+\tfrac12(1-2\varepsilon-x)_+-(1-\varepsilon-x)_+.
\tag{24}
\]

它是一个支撑于 [1−2ε,1]、高度 ε/2 的非负三角形，**不是凸核**。固定 r<1 的积分权重有界，所以只看见 O(ε²) 面积；r=1 时 1/(1−x²) 放大端点带，产生 O(ε) 信息。于是条件相减破坏了正混合类的闭合性。

该输入可嵌入 A4⊗A4：每个 A4 编码一个 logical qubit，并选物理 transposition 在首块实现 logical Z（整体符号无关）。因此它是合法 singlet 输入上的条件响应诊断。但 Fε(1) 本身趋零，且未包含局部最优亏损；**它不反驳 G_n 的消失，更不反驳最终 tight bound。** 与第26轮稀有记忆障碍相比，本轮将失效位置明确为条件正部核的端点质量。

## 7. 完整互补保留什么：重新连接已有 Gram 结构

实际完整互补已有表示

\[
E(\rho)=C_n^{1/2}(I_B\otimes\rho)C_n^{1/2},
\quad C_n>0,\quad\operatorname{Tr}_BC_n=I.
\tag{25}
\]

输入转置约定如不同，所有输入矩阵须同时转置。下面采用 (25)，先对满秩输入讨论，边界态在函数有相应连续延拓时取极限。

对 σ>0，令 S=E(σ)、X=C_n^(1/2)(I⊗σ^(1/2))、U=S^(−1/2)X。XX†=S，故 U 为酉，且

\[
S^{-1/2}E(\rho)S^{-1/2}
=U[I_B\otimes\sigma^{-1/2}\rho\sigma^{-1/2}]U^\dagger.
\tag{26}
\]

因此广义似然谱及其阈值被完整互补精确保留。更一般，定义

\[
\widehat D_f(\rho\|\sigma)
=\operatorname{Tr}\sigma f(\sigma^{-1/2}\rho\sigma^{-1/2}).
\]

将 (26) 代入并使用 U†SU=X†X 与 Tr_BC=I，得到

\[
\boxed{\widehat D_f(E\rho\|E\sigma)=\widehat D_f(\rho\|\sigma).}
\tag{27}
\]

这里 f 只要在所需谱上有定义即可；它是 Gram 表示的直接重构，不作为新容量结论。第25轮已知的 RLD 和最大似然阈值保持包含在其中。取 f(t)=t log₂t 可见，保持 maximal/BS 并不意味着保持 Umegaki。

所以，若只控制归一化似然特征值，恰好可能看不到真实泄漏损失。需要控制它们相对于 C_n 的加权谱投影、左右乘法结构及正部质量；这与第25轮的带权检验损失、模交换子差是相容的。

### 7.1 代数重构成为 Hermitian 检验时的精确额外方差

在 (3) 中取 H=H†。将 I_B⊗T_H 简记为 T，合法像投影为 P=WW†，则

\[
TW=WH,\qquad
N_H=(I-P)T^\dagger W=T^\dagger W-WH.
\]

取真正可测的 Hermitian observable J_H=(T_H+T_H†)/2。W†(I⊗J_H)W=H，且

\[
(I\otimes J_H)W=WH+\tfrac12N_H,\qquad W^\dagger N_H=0.
\]

由正交性得到

\[
\boxed{
W^\dagger(I\otimes J_H^2)W=H^2+\tfrac14N_H^\dagger N_H.
}
\tag{28}
\]

也就是说，非 Hermitian 右乘重构虽然满足 Tr(Eρ T_H†T_H)=Tr(ρH²)，把它变成真实 Hermitian observable 后会多出一项正方差。

若原先要重构 Bob observable O=O†，置 H=K†O，Bob 的自身方差缺陷为

\[
V_B(O)=K^\dagger(O^2)-(K^\dagger O)^2\ge0.
\]

于是这个指定环境重构与 Bob 的方差差，恰为

\[
\operatorname{Var}_{E\rho}(J_H)-\operatorname{Var}_{K\rho}(O)
=\operatorname{Tr}\rho[\tfrac14N_H^\dagger N_H-V_B(O)].
\tag{29}
\]

式 (29) 为“二次检验证书要支付什么”给了一个明确矩阵对象，但这个指定重构未必是最优 observable lift，也未证明右侧由局部最优信用支付。完整参考下可对 W 张量恒等映射重复同一计算。

## 8. 为何不能要求每个实际分支都保持原合法像

这里有一个简短的一般障碍。假定对所有输入，一个完整环境 instrument 的每个分支都留在同一 Stinespring 像 W(A_n)，从而诱导输入 CP 映射 T_h。

环境上的 trace-preserving 总操作不改变 Bob，故

\[
K_n\circ\sum_hT_h=K_n.
\]

在 λ>0 时，N_p^(⊗n) 在 Pauli 字基上可逆，所以 K_n 为线性单射。于是 ΣT_h=id。identity channel 的 Choi 矩阵秩一，所有正 Choi 分量只能与其成比例，因而

\[
\boxed{T_h=q_h\operatorname{id}.}
\tag{30}
\]

故任何非平凡滤波都必须容许某些分支离开原像或改变分支信道。这是 no-information-without-disturbance 原理在当前像条件下的直接表现；不主张新颖性。式 (5) 的构造只要求成功保像，并用 (1) 支付失败，恰好避开这一障碍。

该结论的量词是所有输入、整个完整 instrument；不排除单个成功分支、特定输入族或近似保像。λ=0 时 K_n 不再单射，论证不适用。

## 9. 对最终 G_n 的意义与下一步最小问题

这一轮补上的局部结构是：

\[
\text{合法弱输入滤波}
\xrightarrow{\text{真实加权 Pauli 右乘}}
\text{实际成功/失败 instrument}
\xrightarrow{\text{外部重新优化}}
\text{按失败质量支付及停止历史界}.
\]

同时，(23) 告诉我们不能直接用单条熵曲线的归一化形状约束条件差；(26)–(29) 说明完整互补保留广义谱，并把真正的有限熵难点留在加权检验和 Hermitian 方差缺陷中。

下一步最值得检验的不是某个 G_n 幂律，而是如下机制问题：

> 能否选择真实局部弱滤波方向，使 (29) 或相应正部核中尚未支付的部分，转成 (13) 的可构造局部得分改善；同时，第一次失败留下的联合输入能有独立的结构约束？

必须同时解决两项：选方向的收益/成本比较；失败或终端的联合残差。只证明历史价格有限而不控制终端，仍不能推出 G_n 尾界。双块竞争输入的两个边缘也未必各自近最优，δ₁、δ₂ 必须继续保留，不能用本轮界将它们预先置零。

以下三类结果都可以改变下一轮判断：

1. 一个含真实权重和局部价格的 score 比较，哪怕只先适用于经过有误差证明的输入正规形。
2. 证明给定一类竞争输入上的局部滤波策略必然产生可认证局部改善，使其无法继续贡献正净 G。
3. 对候选比较给出完整模型中的严格反例，明确需要增加哪一项边界信息，而非继续堆低阶数值。

所有策略仍须保留另一输入块的真实噪声与完整参考，不能改成任意免费量子辅助系统。

## 10. 检查与结果状态

主结论是本文解析推导及明确引用的既有分支定理。另用 `verify_mechanisms.py` 做小规模诊断：

- 实际 K4、p=0.137、两位点 swap 正滤波，ε=0.003；intertwiner 残差约 2.10×10⁻¹⁶，失败效应残差约 2.30×10⁻¹⁵。
- 指定 Hermitian lift 的额外方差恒等式残差约 4.86×10⁻¹³。
- 同一两位点弱滤波的 4096 步首次失败记录，Shannon 熵约 9.49566 bit，完整输入参考的互信息约 0.00202088 bit；相应统一参考信息上界约 0.523211 bit。这个诊断只解释记录熵与参考信息的区别，定理本身由 (16a)–(16c) 解析证明。
- 实际完整互补的 maximal 相对熵保持残差约 1.55×10⁻¹⁵；广义似然谱残差约 6.53×10⁻¹⁴。相同输入对的普通相对熵由约 0.683745 降至 0.193897，显示保持的量确实不同。
- 条件延迟例子使用 65 位十进制计算，仅检验已解析证明的展开；没有拟合 G_n。

这些不是有向区间证书或容量全局优化。脚本仅需 NumPy、SciPy 和 Python 标准库；结果在 `verification_results.json`。

最后的状态是：局部支付与特定停止历史有所细化；条件闭合的失效机制更明确；最终 tight m/n 和 G_n 的有效尾界仍未证明。
