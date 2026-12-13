# 退极化信道辅助容量的全阶低噪声余项

https://chatgpt.com/space/page_7c96c336f95881918d2268f6581aea62

## 结论与边界

2026-12-12 独立研究强化草稿，需额外复核，尤其是第 11 至 14 节中的维数一致估计。本篇接续[前篇第 1 至 4 节](https://chatgpt.com/space/page_7fbc02bb36908191a3dca829713dcb55)的式 (1) 至 (6) 与[后篇第 5 至 9 节](https://chatgpt.com/space/page_8ead1eb5b30881918732cc82989f5e56)的式 (7) 至 (11)。保留原变量，替换分谱宽度 L 和正则化参数 ε。

总 Pauli 错误概率为 p，以下 H 与 S 用自然对数，容量用比特。Icc 是对任意有限维辅助系统 Z₀ 和输入 ξ 的条件相干信息上确界，即 [S(BₒZ₀)−S(EₒZ₀)]/ln 2 的上确界，Qss 是对称侧信道辅助容量。研究的函数及精度为

```math
\begin{gathered}
q=p/3,\quad v=4q,\quad\eta=1-v,\quad B=1-\eta^2,\quad c=\eta/q,\quad \ell=\ln(1+c),\\
w=(1-p,q,q,q),\quad R_h=1-H(w)/\ln 2,\quad
\alpha=(v/3,v/3,v(\eta+1/3)),\\
{\cal S}=\exp(-\eta\ell/B),\qquad {\cal T}={\cal S}\exp H(\alpha/B),\\
\boxed{\quad \frac{(\ln2)(C_*-R_h)}{{\cal T}}=1+O_N(p^N)
\qquad(C_*=I_{\rm cc},Q_{\rm ss}),\quad N=1,2,\ldots\quad} \tag{12}
\end{gathered}
```

此式描述 p 趋零时整个指数小项的相对误差。对于无辅助容量 Q，结论只有 0≤(ln 2)(Q−Rₕ)≤𝒯[1+O_N(pᴺ)]。没有从试探态推出 Q 超过 hashing 的正下界，也没有给出 p=0.10 的数值余项保证。

关键在于后篇式 (8) 的线性测试若直接用 Cauchy 不等式，误差会有平方根。这里保留环境 Jensen 差 Rδ 和谱截断边缘质量作为代价，再用正、负两侧的合同变换，将平方根误差与同一测试中丢弃的正量配对。

## 10　谱宽与两个边缘区

沿用 X=2ξ、T=ℰX、τ=Tr/2、C=U√Λ、D、E=C−D、A=EE†、H′=ℰDD†、Z=T−A−H′。ℰ 是输入比特上的 Pauli 平均。所有二范数用 τ。Δ=S(BₒZ₀)−S(EₒZ₀)−(ln 2)Rₕ。按原文以 i 和 j 分别标记 T 与 Λ 的二进谱区间，零列永远归低区。取充分大的固定 K，稍后按 N 选择。另记

```math
\begin{aligned}
&L=4\lceil K\log_2(c)/4\rceil,\quad \delta=2^{-L/2},\quad
\epsilon=2^{-L/256},\quad \chi=c^8\,2^{-L/512},\\
&D_{ij}=C_{ij}{\bf1}_{j-i\ge L},\qquad M=\|D\|_2^2,\\
&m_-=\sum_{L/4\le j-i<L}\|C_{ij}\|_2^2,\quad
m_+=\sum_{L\le j-i\le 2L}\|C_{ij}\|_2^2,\qquad m_e=m_-+m_+ .
\end{aligned}
```

下文可取 K≥8192。只研究 Δ≥𝒮 的态，其余态自动满足所需上界。为保留参数依赖，以下只用 L 至多为 c 的四分之一次方，常数与辅助维数无关。前篇式 (3) 仍成立，其中 b 可取绝对常数乘 ℓ/L。理由是低区 y≤2ᴸ⁺¹，在端点用 yk꜀(y)≥ℓ−3 和 yφ(y)≤ln y，再利用比值单调性。式 (4) 在高区 y≥2ᴸ⁻¹ 的积分低端损失至多 8cδ，高端损失至多 √δ。令 R₊=max(0,Rδ,bD₀−3ηM)，得到

```math
\begin{aligned}
&D_0+h^2\lesssim (L/\ell)(M+R_+),\\
&\Delta\le BM\ln(4/M)-\eta\ell M+O(vL)M-R_+/2,\\
&\ln(1/M)=\eta\ell/B+O(L),\qquad R_+\lesssim vL M,\qquad
D_0+h^2\lesssim (L/\ell)M .
\end{aligned}\tag{13}
```

第二行用 Δ=B D_A+G−d 与 G≤ηv ln(1/v) h²。由 Δ≥𝒮 知 M>0。若 ln(1/M)>ηℓ/B+4 ln c，仅保留第二行的正项也小于 𝒮。反向用 Δ>0 得第三行。由 f(y)≥常数乘 Ly 在下边缘区成立，知 mₑ=O(M)。式 (4) 再取 δ′=2⁻ᴸᐟ⁸，整个下边缘区的积分也至少为 ℓ−O(cδ′+ℓ√δ′)。与第一次取值平均，有绝对常数 b₁>0 使

```math
d\ge\eta\ell M+\tfrac12 R_\delta+b_1\ell m_- -O(\chi M). \tag{14}
```

## 11　从 Jensen 差到矩阵二次型

定义对称对数导数对应的逆算子 𝒟 和对数导数 𝒦。与后篇式 (7) 相比，这里需要右侧对正余项呈线性依赖。具体目标是

```math
\begin{gathered}
{\cal D}(Y)=2\int_0^\infty e^{-tT}Ye^{-tT}dt,\qquad {\cal K}=d\ln_T,\\
\Sigma=\tau Z{\cal D}(Z),\qquad \Xi=\tau Z{\cal K}(Z),\qquad
|\tau FZ|^2\le\Sigma\,\tau TF^2\quad(F=F^\dagger),\\
\Sigma\lesssim L^2(R_\delta+m_e+\chi M),\qquad
\Xi\lesssim L\Sigma+\chi M,\\
|\tau Z{\cal D}(H')|+|\tau Z{\cal K}(H')|
\lesssim m_e+\chi M .
\end{gathered}\tag{15}
```

**先去掉高区。** 任意列截断后的行块 Cᵢ 算子范数平方至多 8·2ⁱ。沿 j−i 固定的块对角线作直和，可见 T⁻¹ᐟ²E 的算子范数为 O(L)，因为负位移一侧另有 O(2⁽ʲ⁻ⁱ⁾ᐟ²) 的几何界。因此 A≤常数乘 L²T。令

```math
K_0=D\Lambda^{-1/2}U^\dagger,\qquad \|K_0\|_\infty\lesssim2^{-L/2},\quad
E=(I-K_0)C,\quad W=g_t(X),\quad g_t(z)=z/(z+t).
```

逆在零谱延为零。对 Y=I−K₀，由极分解或直接乘开可得

```math
\begin{aligned}
g_t(A)&=Y W^{1/2}[I+W^{1/2}(Y^\dagger Y-I)W^{1/2}]^{-1}W^{1/2}Y^\dagger,\\
\int_0^\infty\|g_t(A)-W+K_0W+WK_0^\dagger\|_2^2\,dt
&\lesssim L2^{-L}M .
\end{aligned}\tag{16}
```

第二行可逐项验证。括号的逆一致有界，减去单位阵后，二范数至多是括号内扰动的二范数的两倍。利用 ∫‖K₀W‖₂²dt=M，二次项 K₀WK₀† 的平方积分为 O(2⁻ᴸM)，与 W¹ᐟ²K₀†K₀W¹ᐟ² 相同。一次项用 W≤4gₜ(T)，给出下式，此处按单个本征向量求和。

```math
\int\|W^{1/2}K_0 W^{1/2}\|_2^2dt
\le 2\sum_{i,j:D_{ij}\ne0}|D_{ij}|^2
\frac{r_i\ln(\lambda_j/r_i)}{\lambda_j-r_i}
\lesssim L2^{-L}M .
```

**利用 Q 压缩后的 Jensen 差。** 令 P 为 4cT≤δu 的谱投影，Q=I−P。置 V_Y=I+c gᵤ(Y)，取 Y=X 或 A。以 t=u 代入 (16)，QK₀W 只对 u≤4crᵢ/δ 的行有贡献，逐项积分至多为常数乘 c2⁻ᴸᐟ²M。故

```math
\frac1c\int_0^\infty\|Q(V_X-V_A)Q\|_2^2du\lesssim c^2 2^{-L/2}M .
```

对任意正定矩阵 V，有 𝒥(V)≥‖(I−ℰ)g₁(V)‖₂²/2。在 V 与 ℰV 的交叠本征基上，设本征值比 s=z/m。加上迹为零的线性项后，标量不等式 s−1−ln s≥[(s−1)/(s+1)]²/2 和 |g₁(z)−g₁(m)|≤|z−m|/(z+m) 给出结论。压到 Q 内仍成立。又因 g₁ 对二范数是 1-Lipschitz，可用上式将 QV_XQ 换成 QV_AQ。

```math
g_1(V_A)=\tfrac12 I+\tfrac{c}{2(c+2)}g_t(A),\qquad
t=\frac{2u}{c+2},\qquad N_A=(I+V_A)^{-1} .
```

压缩误差 g₁(QV_AQ)−Qg₁(V_A)Q 等于 QN_AP(PN_AP)⁻¹PN_AQ。因 PV_AP≤(1+O(L²δ))P，中间的逆范数一致有界。故只需控制丢掉 P 行的代价。此时 P 的行满足 rᵢ≤δt，且

```math
\int_0^\infty\|P[g_t(A)-g_t(T)]\|_2^2dt
\lesssim m_-+(1+L)^2 2^{-L/4}M .\tag{17}
```

用 (16) 展开。右乘 U 后，W−K₀W−gₜ(T) 在高区只剩 −Uᵢⱼgₜ(rᵢ)，积分至多为 O(δM)。下边缘区直接用 ∫gₜ(z)²dt=z。在 j−i<L/4 处用

```math
\int_{r/\delta}^\infty |g_t(\lambda)-g_t(r)|^2dt
\le\delta(\lambda-r)^2/r\lesssim\delta\,2^{L/4}(\sqrt\lambda-\sqrt r)^2 .
```

余下的 PWK₀† 用 ‖PW¹ᐟ⁴‖∞²≤常数乘 √δ 及 ∫‖W³ᐟ⁴K₀†‖₂²dt=2M。由此证明 (17)。结合压缩误差，利用 P、Q 均属于 ℰ 的像并作变量代换，得到

```math
\int_0^\infty\|(I-{\cal E})g_t(A)\|_2^2dt
\lesssim R_\delta+m_-+\chi M .\tag{18}
```

**恢复矩阵二次型。** 对任意 Pauli 共轭 Aᵍ，在 A、Aᵍ 的交叠本征基上逐项用下式，两个本征值同时为零的项按零处理。

```math
\int_0^\infty\frac{t^2\,dt}{(a+t)^2(b+t)^2}\gtrsim\frac1{a+b},\qquad
{\sf L}_A+{\sf R}_{A^g}\lesssim L^2({\sf L}_T+{\sf R}_T).
```

这里 𝗟 和 𝗥 表示左乘和右乘。将第二个算子不等式取逆，奇异时先正则化再取极限，便知 A−Aᵍ 的 𝒟 二次型至多为常数乘 L²∫‖gₜ(A)−gₜ(Aᵍ)‖₂²dt。Pauli 平均后，由 (18) 控制了 (I−ℰ)Z 的 𝒟 二次型。

余下只需逐块估计。对 i≤k 记 n=k−i。𝒟 的权与 2⁻ᵏ 可比，𝒦 的权至多为常数乘 (1+n)2⁻ᵏ。若 n<L/2，在 (ℰZ)ᵢₖ 中只剩下列乘积

```math
({\cal E}Z)_{ik}={\cal E}(C_{i,J}C_{k,J}^\dagger),\qquad J=[i+L,k+L).
```

两行均在边缘区。用第 i 行的算子范数，该块二范数平方乘 2⁻ᵏ 后至多为常数乘 2⁻ⁿ第 k 行在整个 J 上的二范数平方。先按 k 求和再按 n 作几何求和，总计 O(mₑ)。

若 n≥L/2，直接看 Zᵢₖ=−Aᵢₖ−H′ᵢₖ。H′ 的相同加权代价至多为常数乘 2⁻ⁿ‖Dₖ‖₂²。A 的共同列满足 j<i+L。在 |j−k|≥2 的列用第 i 行算子范数，固定 n 后总代价为 O(2⁻ⁿh²)，因为 λ 与 r 相差至少两倍时 λ≤常数乘 (√λ−√r)²。在 |j−k|≤1 的列改用第 k 行算子范数，余下第 i 行在下边缘区，每个元素最多计入三次，且 n≤L+1。式 (13) 保证这些几何尾和乘 h² 可并入 χM。这样得到 (15) 中 Σ 的界。𝒦 在 n≤L+1 的部分至多增加 O(L) 倍，更远部分用几何和，得到 Ξ 的界。

最后记 F₀=𝒟(H′) 或 𝒦(H′)。它属于 ℰ 的像，故 τF₀Z 只需测试 ℰZ。由两个积分核和 H′ 的行块界，有

```math
\begin{aligned}
\|(F_0)_{ik}\|_\infty&\lesssim(1+n)2^{-n/2},\\
\sum_{k-i\ge L/2}2^k\|(F_0)_{ik}\|_2^2&\lesssim (1+L)^2 2^{-L/2} M .
\end{aligned}
```

第一行用 ‖H′ᵢₖ‖∞≤常数乘 2⁽ⁱ⁺ᵏ⁾ᐟ²，第二行用 ‖H′ᵢₖ‖₂≤常数乘 2ⁱᐟ²‖Dₖ‖₂。近块用第一行乘前述两个边缘行块的二范数，按 n 求和。远块用第二行与 Σ 配对。得到 (15) 的最后一行。

## 12　保留上边缘区的熵代价

由于 𝒦 保正且 𝒦(T)=I，(15) 给出

```math
\begin{aligned}
\tau H'{\cal K}(H')&\le M-\tau Z{\cal K}(H')\le M+O(m_e+\chi M),\\
\tau A(\ln A-\ln T)
&\le-M+\tau(H'+Z){\cal K}(H'+Z)\le O(\Xi+m_e+\chi M).
\end{aligned}
```

用后篇第 6 节的两个 Klein 不等式，第一行还用于控制正则化 ln(T+εH′) 的代价。令

```math
\begin{gathered}
\rho=DD^\dagger/M,\qquad\omega=(T+\epsilon H')/M,\quad d'=\tau\rho(\ln\rho-\ln\omega),\\
t_*=\frac{m_+}{M}\big[\ln(3/M)-1-(2L+1)\ln2\big]\gtrsim c\ell\,m_+/M .
\end{gathered}
```

后一个界由 (13) 给出。对高区 ln y 使用在 3/M 处的切线。上边缘区 y≤2²ᴸ⁺¹，所以在这部分可以从切线界减去方括号中的量。再用高区二阶矩至多 3+2M，得到

```math
\begin{aligned}
\sum_{\cal H}\mu y\ln y&\le M\,[\ln(3/M)-t_*]+2M^2/3,\\
D_A&\le M[1+\ln(1/M)+\min(\ln3-t_*,d')]
+O(\Xi+m_e+\chi M).
\end{aligned}\tag{19}
```

第二行汇合了两种估计。这里 M² 和 εM 都小于 χM。第一种保留 t∗，第二种保留 d′，后者会进入负半侧积分。

## 13　合同变换下的交叉项

设 G₀=K₀†，将它按 D 在上边缘区和更高部分拆成 G₁ 和 G₂。相应地将 D 拆成 D₁ 和 D₂。由块对角线的几何求和，‖G₀‖∞ 和 ‖G₁‖∞ 至多为常数乘 2⁻ᴸᐟ²，‖G₂‖∞ 至多为常数乘 2⁻ᴸ。下面的估计控制合同变换的代价。

```math
\tau G_0^\dagger T G_0\lesssim M,\qquad
\tau G_1^\dagger T G_1\lesssim m_+ + (1+L)^2 2^{-L}M .\tag{20}
```

确实，对 l=0,1，分别取 Y=D 和 Y=D₁。由 C†Gₗ=Y†，可将 τGₗ†AGₗ 写成 ‖Y†−D†Gₗ‖₂²。H′ 项用 τH′=M。Z 项由 (15) 至多为 √Σ ‖Gₗ‖∞(τGₗ†TGₗ)¹ᐟ²。将此项的一半二次代价移到左侧，再用 Σ=O(L²M)，得到 (20)。

对任意投影 F 满足 τFT≤常数乘 Lε⁻²M，有

```math
\begin{aligned}
|\tau F G_0^\dagger Z|&\lesssim m_e+(1+L)^3\epsilon^{-1}2^{-L/4}M,\\
|\tau F G_0^\dagger Z G_0|&\lesssim L\,2^{-L/2}M .
\end{aligned}\tag{21}
```

第二行直接把 G₀FG₀† 代入 (15)。第一行须区分 Z 的行与列。记 Z⁽⁰⁾ 为所有行标 k 与列标 i 满足 k−i<L/2 的块，包含整个上三角。由权重比较，

```math
\|Z^{(0)}T^{-1/2}\|_2^2\lesssim 2^{L/2}\Sigma,\qquad
|\tau F G_0^\dagger Z^{(0)}|\le\sqrt{\tau FT}\,\|G_0\|_\infty\|Z^{(0)}T^{-1/2}\|_2 .
```

其余块 k−i≥L/2 写成 W₁+W₂。W₁ 取 −Aₖᵢ 中满足 |j−k|≤1 的共同列，W₂ 为剩余部分。第 11 节远块的逐项估计给出

```math
\|T^{-1/2}W_2\|_2^2\lesssim2^{-L/2}(M+h^2),\qquad
\|T^{-1/2}W_1\|_2^2\lesssim m_-,\qquad
\|W_1T^{-1/2}\|_2^2\lesssim2^L m_- .
```

W₂ 与 T¹ᐟ²G₀F 配对。W₁ 的 G₁ 项与 T¹ᐟ²G₁F 配对，用 (20) 产生 √(m₊m₋)≤mₑ/2 以及指数小的误差。W₁ 的 G₂ 项改用与 Z⁽⁰⁾ 相同的右侧权重，利用 ‖G₂‖∞ 的额外衰减。这证明 (21)，避免了把 √(Mm₋) 留到最终估计中。

## 14　同时测试 Bob 积分两侧

令 x=|a−1|，限制 ε≤a≤1+4/ε 且 x≥ε。定义 J=I+G₀/(a−1)。前篇式 (1) 的两侧现在用同一个恒等式

```math
\begin{aligned}
X-aT&=\frac a{a-1}DD^\dagger-aH'
-(a-1)(E-D/(a-1))(E-D/(a-1))^\dagger-aZ,\\
(E-D/(a-1))^\dagger J&=E^\dagger-\frac{a}{(a-1)^2}D^\dagger G_0 .
\end{aligned}
```

对满足 (21) 条件的 F，代入并展开后有

```math
\begin{aligned}
\tau FJ^\dagger(X-aT)J
&=\tau F\big[\tfrac a{a-1}DD^\dagger-aT+A\big]+\mathcal R_a,\\
|\mathcal R_a|&\lesssim \frac a x m_e+\epsilon^{-10}2^{-L/4}M .
\end{aligned}\tag{22}
```

逐项看，DD† 与 H′ 的迹均为 M，J−I 的算子范数为 O(2⁻ᴸᐟ²/ε)。平方项用 ‖D†G₀‖₂≤常数乘 2⁻ᴸᐟ²√M 及 τFA≤τFT+√(ΣτFT)。Z 的两个交叉项按 (21) 估计，未扰动的三项 −aH′−(a−1)A−aZ 恰好合成 −aT+A。式 (22) 的第二项已放宽指数以容纳 L 的固定次幂。下文将 ‖J‖∞² 或 ‖J⁻¹‖∞² 换为 1 的相对误差均为 O(2⁻ᴸᐟ²/ε)。

**正半侧。** 令 a<1，F 为 J†(aT−X)J 的正谱投影。取 Y=JFJ†/‖J‖∞²，则 0≤Y≤I 且 τYX≤aτYT。由三角不等式 √(τYT)≤√(aτYT)+h，再用 (20) 比较 T¹ᐟ²JF 与 T¹ᐟ²F，可得 τFT≤常数乘 LM/x²。故可应用 (22)，且 τ(aT−X)₊ 至多为变换后正部迹乘 ‖J⁻¹‖∞²。

本段记 F₀=𝒟(H′)，u₁=τ(I−F)H′，u₂=τFA，w₀=τ(F−F₀)Z。因为 TF₀+F₀T=2H′ 及 τTF₀²=τH′F₀≤M−τZF₀，式 (15) 给出

```math
\begin{aligned}
w_0^2&\le\Sigma\,\tau T(F-F_0)^2\le\Sigma (u_1+u_2+w_0),\\
aw_0-au_1-xu_2&\lesssim a\Sigma/x .
\end{aligned}
```

第一行中 τZF₀ 恰好相消。第二行可用 w₀≤Σ+√(Σu₁)+√(Σu₂) 再逐项配方。于是 τF(aT−A)=aM−au₁−xu₂+aw₀+aτF₀Z。与 (22) 合并得到

```math
\tau(aT-X)_+
\le aM(1+1/x)+O\!\left(\frac a x (\Sigma+m_e+\chi M)
+\epsilon^{-11}2^{-L/4}M\right).\tag{23}
```

**负半侧。** 令 a=1+x，F 为 DD†−xT 的正谱投影，满足 τFT≤M/x。以 JFJ†/‖J‖∞² 测试，(22) 给出下界。丢掉 τFA≥0，再以 T+εH′ 代 T，可得

```math
\tau(X-aT)_+\ge\frac{aM}{x}\tau(\rho-x\omega)_+
-O\!\left(\frac a x m_e+\epsilon^{-11}2^{-L/4}M\right).\tag{24}
```

**积分。** 正半侧两端长度均为 ε 的缺口用 τ(aT−X)₊≤ah²/(1−a)，缺口对 G 的贡献为 O(εh²)。负半侧因 ρ≤4ω/ε，(24) 的主项仅需补 x<ε，代价为 O(vεM)。两式最末误差乘式 (1) 的权积分后至多为常数乘 ε⁻¹³2⁻ᴸᐟ⁴M。含 a/x 的项在正半侧产生 O(vℓ)，负半侧产生 O(vL)。

照后篇式 (10)、(11) 进行标量积分，负侧仍保留 η。具体地，对 F₁(x)=τ(ρ−xω)₊ 取概率测度 ν(dr)=rF₁″(dr)，则 d′=∫ln r dν，η²∫F₁(x)/(1+ηx)dx=η∫L₀(ln(ηr))dν。用 Jensen 不等式得

```math
\begin{aligned}
L_0(t)&=(1+e^{-t})\ln(1+e^t)-1,\\
G&\le vM[(2-v)\ln(1/v)-\eta-\eta L_0(\ln\eta+d')]\\
&\quad+O(vL m_e+v\ell\,\Sigma+\chi M).
\end{aligned}\tag{25}
```

## 15　吸收误差并优化

令 λ₀=η/(1+η)<1/2。因 0<L₀′<1，以下左侧关于 d′ 的最大值在 d′=ln3−t∗ 达到，并满足

```math
\min(\ln3-t_*,d')-\lambda_0 L_0(\ln\eta+d')
\le\ln3-\lambda_0 L_0(\ln(3\eta))-t_*/2 .
```

将 (14)、(15)、(19)、(25) 代回 Δ=B D_A+G−d。因 BMt∗ 至少为正的绝对常数乘 ℓm₊，共有三项可抵消误差，即 Rδ/2、b₁ℓm₋ 与 BMt∗/2。其余与 Rδ 和 mₑ 有关的误差合计为 O(vL³)(Rδ+mₑ)，在 vL³ 趋零时全部吸收。于是

```math
\begin{aligned}
\Delta
&\le BM\!\left[1+\ln\frac1{vM}-\frac{\eta\ell}B+\ln3
-\frac{\eta[1+L_0(\ln(3\eta))]}{1+\eta}
+O(c\chi)\right]\\
&=BM\!\left[1+\ln\frac{\mathcal T}{BM}+O(c\chi)\right]
\le\mathcal T\,e^{O(c\chi)} .
\end{aligned}\tag{26}
```

第二行用后篇第 9 节的熵恒等式。给定 N，取 K>512(N+10) 且 K≥8192，便有 cχ=O(pᴺ)。式 (26) 是对任意辅助维数一致的上界。证明的实质是先让各个矩阵误差由具有确定符号的量控制，再增大谱宽 L。

## 16　两个辅助量的下界

用弱 Pauli 等距映射 Vₛ 作用于最大混合比特，辅助系统保留四个相干标签。P₁、P₂、P₃ 表示三个非平凡 Pauli 算符，即

```math
V_s=\sqrt{1-s}\,I\otimes|0\rangle
+\sqrt{s/3}\sum_{i=1}^3 P_i\otimes|i\rangle .
```

给输入比特加纯化参考，EₒZ₀ 的熵即输出比特与参考的联合熵，为 H₄(p+ηs)，其中 H₄(t)=H(1−t,t/3,t/3,t/3)。在 BₒZ₀ 上按标签反控 Pauli，得到最大混合比特与下列四阶矩阵的直积

```math
\eta bb^\dagger+v\,{\rm diag}(|b_i|^2),\qquad
b=(\sqrt{1-s},\sqrt{s/3},\sqrt{s/3},\sqrt{s/3})^\mathsf T .
```

两个本征值为 vs/3，其余来自对角元 1−s、s(η+v/3) 和非对角元 η√(s(1−s)) 的二阶块。较小者为 sv(η+1/3)+O(s²)。由此对 s=o(p) 且 p 趋零有

```math
\begin{aligned}
\Delta_s&=Bs[1+\ln(1/s)-\ln B+H(\alpha/B)-\eta\ell/B]\\
&\quad +O\!\big(s^2[p^{-1}+|\ln s|]\big),\\
s&={\cal T}/B,\qquad\Delta_s={\cal T}[1+O_N(p^N)] .
\end{aligned}
```

对于 Qss，选一个输出与环境各获一个标签的对称侧信道，等距映射为

```math
\widetilde V_s=\sqrt{1-2s}\,I\otimes|00\rangle
+\sqrt{s/3}\sum_{i=1}^3 P_i\otimes(|i0\rangle+|0i\rangle).
```

对最大混合输入，迹掉任一标签后的联合输入态与单边态只在 0 和 i 的交叉项有差别，迹范数为 O(s³ᐟ²)。因交换对称，联合信道的相干信息正好使用这个约化态计算。固定输出维数下熵连续性给出 O(s³ᐟ²|ln s|) 的差，除以 𝒯 后仍小于任意固定次幂。由此及 Qss≤Icc 得 (12)。

## 补充讨论

任意阶结论只需要对每个 N 固定一次 K。若采用上文显式追踪的 L 依赖，把 L 取为不超过 c¹ᐟ⁴ 的最大四的倍数，则 (13) 允许 D₀+h² 增长到 O(LM/ℓ)，(15) 的二次型至多损失 L³，(26) 前仍有 vL³→0。这提示可进一步把相对余项压到 O(exp(−κc¹ᐟ⁴))，其中 κ>0。建议将这种随 p 改变谱宽的统一估计单独复核。即使成立，也不能外推为公式在有限 p 时精确相等。
