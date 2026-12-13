# 退极化信道辅助容量余项的平滑分谱强化附录

https://chatgpt.com/space/page_576bd68fc9f08191bd210c56992ccf58

## 相对误差能达到的尺度

2026-12-12 独立研究强化草稿，需额外复核。接续[全阶余项证明的第 10 至 16 节](https://chatgpt.com/space/page_7c96c336f95881918d2268f6581aea62)。沿用其记号、[前篇式 (1) 至 (6)](https://chatgpt.com/space/page_7fbc02bb36908191a3dca829713dcb55) 与[后篇式 (7) 至 (11)](https://chatgpt.com/space/page_8ead1eb5b30881918732cc82989f5e56)。本附录给出一条更强的推导，关键步骤是让式 (15) 中损失的 L³ 缩至 L/ℓ。若下列维数一致估计无误，则存在绝对常数 θ>0，使

```math
(\ln2)(C_*-R_h)={\cal T}+O({\cal T}^{1+\theta}),
\qquad C_*=I_{\rm cc},Q_{\rm ss},\qquad p\downarrow0 .\tag{27}
```

这将把辅助量的首个指数小项与更小指数尺度分开。θ 未优化，无辅助容量仍只得到上界。

## 17　平滑分谱

取充分小的固定绝对常数 σ>0，令 L 为不超过 σcℓ 的最大四的倍数。继续用 δ=2⁻ᴸᐟ²、ε=2⁻ᴸᐟ²⁵⁶、χ=c⁸2⁻ᴸᐟ⁵¹²。对 n=j−i，用平滑系数替代硬截断，零列取低区系数为 1。

```math
\begin{gathered}
f_n=\min(1,\max(0,2-n/L)),\quad d_n=1-f_n,\qquad
E_{ij}=f_n C_{ij},\quad D_{ij}=d_n C_{ij},\\
M=\sum\mu y\,d_n^2,\qquad D_0=\sum\mu f(y)(1-d_n^2),\\
m_-=\sum_{n\ge L/4}\mu y(1-d_n^2),\qquad
m_+=\sum_{n\le4L}\mu y d_n^2,\qquad m_e=m_-+m_+ .
\end{gathered}
```

其中 f(y)=y ln y−y+1。mₑ 恰为 L/4≤n≤4L 的全部质量。记 bₕ(n)=(1−|n|/h)₊。按块乘 bₕ 等同于用归一化 Fejér 核平均左右酉相位，算子范数不增。因 fₙ 在 n≥−L 时等于 两倍 b₂L(n) 减 bL(n)，其余负位移满足几何衰减，所以

```math
\|T^{-1/2}E\|_\infty\le 3\|T^{-1/2}C\|_\infty+O(2^{-L/2}),\qquad
A,\ {\cal E}A,\ DD^\dagger\le C_1 T .\tag{28}
```

因 X≤4T，C₁ 为绝对常数。由此可令 ω=T/M，无需 εH′ 正则化。C、E、D 及其任意列截断的第 i 行块算子范数仍为 O(2ⁱᐟ²)。

前篇式 (3) 按 dₙ² 与 1−dₙ² 分配，仍有 b≥常数乘 ℓ/L。再在 k꜀ 中只积 1/4≤s≤1/2 得 (y−1)²k꜀(y)≥常数乘 (√y−1)²，故同时有

```math
d\ge\eta(\ell-3)M+b D_0,\qquad
d\ge\eta(\ell-3)M+b_0\sum\mu(1-d_n^2)(\sqrt y-1)^2,\qquad b_0>0 .
```

将 R₊ 的定义加入第二个下界减 ηℓM 的余项，则 D₀≤常数乘 (L/ℓ)(M+R₊)，而 h²≤常数乘 (M+R₊)。式 (4) 仍适用于按 dₙ² 分配的高区，另一次用 δ′=2⁻ᴸᐟ⁸ 覆盖 m₋。因为 BL/ℓ=O(σ)，G≤ηv ln(1/v)h²，取 σ 足够小即可吸收 R₊ 项，得

```math
\begin{aligned}
\Delta&\le BM\ln(4/M)-\eta\ell M+O(\sigma+v\ell)M-R_+/2,\\
\Delta\ge{\cal S}\quad&\Longrightarrow\quad
\ln(1/M)=\eta\ell/B+O(c),\quad R_++h^2=O(M),\quad m_e=O(M).
\end{aligned}\tag{29}
```

式 (14) 保持成立。式 (16) 及 (20) 中 K₀ 与 G₀ 的算子范数也保持原界，因为 D 的支撑仍在 n≥L。以下估计均在 Δ≥𝒮 下进行。

## 18　用矩阵次序控制对数导数

定义 d(A) 为把 X 换成 A 后的环境 Jensen 积分，Vₐ=I+c gᵤ(A)。记 A₀=A−ℰA。前篇标量核 k꜀ 的下界也适用于 A 和 ℰA，按交叠本征基写为

```math
\begin{aligned}
d(A)&=\frac\eta c\int_0^\infty{\cal J}(V_A)\,du\\
&\ge\eta\int_0^1 b_c(s)
\langle A_0,[(1-s){\sf L}_{{\cal E}A}+s{\sf R}_A]^{-1} A_0\rangle\,ds,\\
b_c(s)&=(1-s)\big[1-\ln(1+cs)/(cs)\big].
\end{aligned}\tag{30}
```

这里 𝗟、𝗥 分别为左乘和右乘。等式与下界均对整体缩放齐次，奇异情形可先加正的标量矩阵再取极限。由 (28)，右侧逆算子大于等于以 T 替换两侧矩阵后的逆算子除以 C₁。先在 1/4≤s≤1/2 积分控制 𝒟，再在 n=k−i≤L/2 的块用 k꜀(y)/φ(y)≥常数乘 ℓ/L 控制 𝒦，得

```math
\begin{aligned}
\tau A_0{\cal D}(A_0)&\lesssim d(A),\\
\sum_{0\le k-i\le L/2}(1+k-i)2^{-k}\|(A_0)_{ik}\|_2^2&\lesssim (L/\ell)d(A).
\end{aligned}
```

对 ℰZ 的近块，两行在同一列处的乘积系数为 1−fₙfₘ−dₙdₘ，等于 dₙfₘ+fₙdₘ。系数非零时两行均在 mₑ 范围中。第 11 节的近块证明照用。远块中 A 的共同列满足 j<i+2L，在 |j−k|≤1 时 i 行仍在边缘区，且 k−i≤2L+1。其余部分仍有几何衰减。由此

```math
\begin{aligned}
\Sigma&\lesssim d(A)+m_e+\chi M,\\
\Xi&\lesssim (L/\ell)d(A)+L m_e+\chi M .
\end{aligned}\tag{31}
```

这一步单独尚未利用 d(A) 的小性。最后需要将它与原来的 Rδ 连接。

## 19　对小谱块保留逆矩阵权重

记 V=Vₐ、W=Vₓ、Y=Vₜ，均含单位项。P 和 Q 取自式 (4)。以下证明

```math
d(A)\lesssim R_\delta+\ell m_-+\chi M .\tag{32}
```

对 Z₁,H₁≥I 定义 Bregman 散度

```math
D(Z_1,H_1)=\tau[\ln H_1-\ln Z_1+H_1^{-1}(Z_1-H_1)] .
```

取 H₁=ℰ(QWQ)，则 𝒥(QVQ)≤D(QVQ,H₁)。因为后一项减去左侧恰是 D(ℰ(QVQ),H₁)。在 Z₁≥I 上，关于第一变量的 Hessian 至多为单位算子，且在交叠本征基逐项可证 ‖H₁⁻¹−Z₁⁻¹‖₂²≤2D(Z₁,H₁)。确实，若两标量本征值之比为 z，则差的平方至多为 (z−1)²/max(1,z)²≤2(z−1−ln z)。在 QWQ 处展开后得

```math
{\cal J}(QVQ)\le 2{\cal J}(QWQ)+\|Q(V-W)Q\|_2^2 .
```

第二项按全阶余项第 11 节用式 (16) 控制。对 P 块，代入参考矩阵 PYP，得 𝒥(PVP)≤‖P(V−Y)P‖₂²/2。又由 Schur 补 S=(PV⁻¹P)⁻¹ 的最小化性质及 S≥P，

```math
\Gamma(V)\le\tau(PVP-S)\le\tau P(V-Y)V^{-1}(V-Y)P .
```

第二个不等式两边之差为 τ(PYP−S)PV⁻¹P(PYP−S)。由于 ‖V¹ᐟ²P‖∞²=‖PVP‖∞≤2 且 V≥W/2，两个 P 侧的代价之和至多为常数乘 ‖P(V−Y)W⁻¹ᐟ²‖₂²。这里 V≥W/2 可由式 (16) 的第一行直接得到，因为 ‖V−W‖∞=O(c2⁻ᴸᐟ²)。在 Schur 分解中丢弃 −Γ(ℰV) 即可用上述三项估计整个 𝒥(V)。

将 P 侧代价按 η/c 积分。照式 (17) 用式 (16) 展开 gᵤ(A)−gᵤ(T)，右乘 U 后，一次项 W₀−K₀W₀−gᵤ(T) 的元素为 [fₙgᵤ(λ)−gᵤ(r)]Uᵢⱼ，此处 W₀=gᵤ(X)。对于 n<L/4，差分原样保留，可用式 (17) 的标量积分界。对于 n≥L/4，gᵤ(r) 项用 u≥4cr/δ，按行积分为 O(δr/c)。含 fₙ 的项保留右侧 W⁻¹ᐟ² 的权，给出

```math
c\int_0^\infty\frac{g_u(\lambda)^2}{1+c\,g_u(\lambda)}du
=\lambda\ell,\qquad f_n^2\le 1-d_n^2 .
```

所以这部分总代价至多为常数乘 ℓm₋。余下 PW₀K₀† 与 (16) 的平方误差均用 W⁻¹≤I，虽多出 c 因子仍小于 χM。合并 Q 侧的不等式得到 (32)。

## 20　代价的吸收

联立 (31) 与 (32)，得到

```math
\Sigma\lesssim R_\delta+\ell m_e+\chi M,\qquad
\Xi\lesssim(L/\ell)R_\delta+L m_e+O(c^2\chi M).
\tag{33}
```

式 (15) 最后一行的近块与远块测试依旧成立。以下列明平滑分谱对第 12 至 15 节的其余影响。

**输入熵。** 低区 Klein 上界中的迹缺口是 1−τA，与 τA(ln A−ln T) 的切线项相消。高区的 t∗ 把 (2L+1) 换为 (4L+1)，由 (29) 和 σ 足够小仍有 t∗≥常数乘 cℓm₊/M。由于 fₙ²+dₙ² 未必为 1，另有未计入的输入熵

```math
\sum\mu y\ln y\,2f_nd_n\lesssim L m_- .
```

这是因为 fₙdₙ 只在 L<n<2L 时非零且 2fₙdₙ≤1−dₙ²。因此 (19) 的误差只需增加 O(Lm₋)。

**合同变换。** 现取 G₁ 对应 L≤j−i≤4L 的 D，故 (20) 右边的 m₊ 保持不变，而 ‖G₂‖∞=O(2⁻²ᴸ)。式 (21) 的 W₁ 可以用 mₑ 代替 m₋，最右侧权重的估计变为 ‖W₁T⁻¹ᐟ²‖₂²≤常数乘 2²ᴸmₑ。额外因子由 G₂ 的衰减抵消。因为 (29)、(33) 给出 Σ=O(ℓM)，式 (20) 和 (21) 中指数小项的多项式系数仍然足够。式 (22) 至 (25) 依旧成立，在负半侧取 ω=T/M 时，ρ≤C₁ω 保证原积分上限足够大。

**最后优化。** 利用式 (33)，总误差中需要吸收的部分至多为

```math
O\big((vL/\ell+v\ell)R_\delta+(vL+v\ell^2)m_e\big) .
```

各隐含常数均可取与充分小的 σ 无关。因此先选 σ 足够小，再取 c 足够大，即可由 Rδ/2 和正的常数乘 ℓmₑ 吸收。剩余各项同式 (26)，其 O(cχ) 可放宽为 O(c⁴χ)。于是

```math
\Delta\le{\cal T}\exp[O(c^4\chi)],\qquad
\ln{\cal T}\sim-c\ell/8,\qquad
\ln(c^4\chi)\sim-(\ln2)\sigma c\ell/512 .
```

例如取 θ 小于 σ ln 2/64 与 1/2 的较小者即可。第 16 节下界的两个误差在此范围同样为 O(𝒯^(1+θ))，得到 (27)。此强化仍未给出第二个指数项的系数，更未判明无辅助容量是否存在第一个指数项。
