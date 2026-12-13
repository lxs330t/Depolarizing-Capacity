# 任意维量子旁信息的尖锐低噪声上界（上）· 熵积分与谱筛选

https://chatgpt.com/space/page_7fbc02bb36908191a3dca829713dcb55

## 目标和约定

2026-12-12 研究稿，独立推导，尚未经外部同行复核。证明低噪声下条件相干信息的上界。任意有限维量子旁信息的维数与最小本征值都可以随 p 变化。全文熵与速率增量用 nat。下界和物理含义见主文。

```math
q=p/3,\quad v=4q,\quad \eta=1-v,\quad B=1-\eta^2,\quad c=\eta/q,\quad \ell=\ln(1+c),\quad {\cal S}=e^{-\eta\ell/B}.
```

```math
w=(1-p,q,q,q),\quad \alpha=(v/3,v/3,v(\eta+1/3)),\qquad {\cal T}=e^{H(\alpha/B)}{\cal S}.
```

记 A 为单个输入量子比特，输出与环境记作 Bₒ 和 Eₒ。噪声是以 w 随机施加 I,X,Y,Z。对输入 ξ 和旁信息 Z₀ 证明

```math
\Delta=S(B_oZ_0)-S(E_oZ_0)-\ln2+H(w)\ \le\ (1+o(1)){\cal T}\qquad(p\downarrow0).
```

证明分三步。先把环境熵写成一个正的矩阵 Jensen 差积分，筛出极小的一组大谱比。再证明其余部分在熵的二阶度量里接近 Pauli 平均。最后同时用 Bob 相对熵积分的两侧，精确求出常数。所有 O 与 o 对旁信息一致，依赖固定截断参数时另注明。

## 1　两个精确积分

```math
X=2\xi_{AZ_0},\quad R=\xi_{Z_0},\quad T=I_A\otimes R={\cal E}X,\quad \tau=\operatorname{Tr}/2 .
```

ℰ 为 A 端 Pauli 平均。限制到 T 的支撑，有 X≤4T。矩阵二范数的平方用 τ，矩形矩阵同样带 1/2。D_A、D_B、D_E 依次为输入和两个输出相对于输入 T/2 及其对应输出的相对熵。环境的基准态为 diag(w) ⊗ R，实际环境的每个 Pauli 对角块恰好为 wᵢR。因此

```math
\Delta=D_E-D_B=B D_A+G-d,\qquad G=\eta^2D_A-D_B,\qquad d=D_A-D_E .
```

第一式用 [Frenkel 相对熵积分](https://arxiv.org/abs/2208.12194)。基准 T 和等迹矩阵 X 的相对熵等于下半轴 0 到 1 对 τ(aT−X)₊ 用 da/a 积分，加上 1 到无穷对 τ(X−aT)₊ 用同样权积分。Bob 端把 X 换为 ηX+vT，换元即可得

```math
\begin{aligned}
G={}&\eta^2 v\int_0^1\frac{(1-a)\tau(aT-X)_+}{a(v+\eta a)}\,da\\
&-\eta^2 v\int_1^\infty\frac{(a-1)\tau(X-aT)_+}{a(1+\eta(a-1))}\,da .
\end{aligned}\tag{1}
```

记 h²=τ(√X−√T)²。用 aT−X≤a(√X−√T)²/(1−a)，可由 (√X−a√T)²≥0 验证。先丢去第二项得到 G≤ηv ln(1/v) h²。

第二式用 gᵤ(x)=x/(x+u)，K=ℰgᵤ(X)，H=gᵤ(T)，以及

```math
V=I+c g_u(X),\qquad {\cal J}(V)=\tau\ln({\cal E} V)-\tau\ln V .
```

若压到 ℰ 不变投影的支撑上，沿用这些记号和相同的迹权重。下式是后续能保留正余项的关键。

```math
d=\frac{\eta}{c}\int_0^\infty {\cal J}(V)\,du .\tag{2}
```

证明。Pauli 指标矩阵 Φ(X)ᵢⱼ=Tr_A(Pᵢ X Pⱼ)/2 是 X 张量一个二阶单位阵在 Bell 基的表示。令 W=diag(w) ⊗ I，实际环境态 σ=√W Φ(X)√W。W⁻¹ 相对 I/q 只有第零块修正。记 K=I⊗K₀，在该块用矩阵行列式引理，

```math
\det(\sigma+quI)=\det W\,\det(X+uI)^2\det\!\left[\frac{q}{1-p}(I+cK_0)\right].
```

T 对应的式子把 K 换为 H。对等迹正矩阵，熵差可积分为加 uI 后的对数行列式差，直接对每个本征值积分即得。故

```math
D_E=vD_A+q\int_0^\infty\tau[\ln(I+cH)-\ln(I+cK)]\,du .
```

另有 ∫τ(H−K)du=D_A。令 a_c(s)=s−ln(1+cs)/c。对标量 λ，a_c(gᵤ(λ)) 对 u 的积分正比于 λ，比例与 λ 无关。故对 X 和 T 取迹后抵消。合并即得 (2)。

## 2　第一次筛选

用 rᵢ 与 λⱼ 记 T 与 X 的本征值，Uᵢⱼ 为两基的交叠。先在单个本征向量层面定义下列量，后续按二进制区间合并。

```math
y=\lambda_j/r_i,\quad\mu_{ij}=r_i|U_{ij}|^2/2,\quad f(y)=y\ln y-y+1 .
```

```math
\mathbb E_\mu y=1,\quad\mathbb E_\mu(y-1)^2=\tau XT^{-1}X-1\le3,\quad D_A=\mathbb E_\mu f,\quad h^2=\mathbb E_\mu(\sqrt y-1)^2.
```

由算子凹性 H≥K。沿 K+t(H−K)≥tH 取迹对数积分，对差分得到的上界为 τ[(H−K) ln(I+cH)/H]。在 T 的本征基下，gᵤ(r)−gᵤ(λ)+gᵤ′(r)(λ−r)=u(λ−r)²/[(r+u)²(λ+u)]。一次项与 T 的函数相乘后取迹为零。令 s=r/(r+u)，得到

```math
d\ge\eta\mathbb E_\mu (y-1)^2 k_c(y),\quad
k_c(y)=\int_0^1\frac{1-s}{1+(y-1)s}\left(1-\frac{\ln(1+cs)}{cs}\right)ds .
```

把括号换成 1 得 φ(y)=f(y)/(y−1)²。比值 k_c/φ 随 y 递减，因为括号递增，而增大 y 使积分的概率权向小 s 倾斜。令 a(x)=1−ln(1+x)/x，则 ∫₀¹a(cs)ds/s=∫₀¹ln(1+ct)dt。用 a(x)≤min(x/2,1)，对 y≥c² 有

```math
y k_c(y)\ge \ln c-2-\frac{c\ln(1+y)}{2y}.
```

确实，分母换成 1+ys 后，相比 ∫a(cs)ds/s，因 1−s 损失至多 1，因分母损失至多末项。现在把 r 与正的 λ 按区间 [2ⁱ,2ⁱ⁺¹) 与 [2ʲ,2ʲ⁺¹) 分组。零 λ 总归到低区。

```math
L=2\lceil 6\log_2 c\rceil,\quad {\cal H}=\{j-i\ge L\},\quad M=\sum_{\cal H}\mu y,\quad D_0=\sum_{{\cal H}^c}\mu f(y).
```

高区 y≥c¹²/2，低区 y≤4c¹²。由上式和 yφ(y)≤ln y（y≥4），对足够大的 c 可取绝对常数 b>0。由 (√y−1)²≤f(y) 和在高区按 μy/M 用 Jensen 得

```math
d\ge\eta(\ell-3)M+bD_0,\qquad h^2\le M+D_0,\quad D_A\le M\ln(4/M)+D_0.\tag{3}
```

## 3　第二次筛选与正余项

对 0<δ<1 取 P 为 4cT≤δu 的谱投影，Q=I−P。V 的 P 对角块 Aₚ 满足 P≤Aₚ≤(1+δ)P，因为 X≤4T。设 Sₚ=(PV⁻¹P)⁻¹ 是该块的 Schur 补，P≤Sₚ≤Aₚ。将 V 沿 P,Q 去掉非对角块增加的迹对数满足

```math
\Gamma(V)=\tau(\ln A_P-\ln S_P)\ge \frac{\tau(A_P-S_P)}{1+\delta}.
```

将 Sₚ 延零。恒等式 Aₚ−Sₚ=P(V−Sₚ)V⁻¹(V−Sₚ)P 可直接展开。用 V 和 Sₚ 在各自支撑上的本征基展开，记 wⱼ=cλⱼ/(λⱼ+u)，只保留 wⱼ≥√δ 项，得到

```math
\Gamma(V)\ge\frac{(1-\sqrt\delta)^2}{1+\delta}\sum_{j:w_j\ge\sqrt\delta}\frac{w_j^2\|P|j_X\rangle\|^2}{2(1+w_j)}.
```

另一方面，ℰV 的 Schur 补至少是 P，所以 Γ(ℰV)≤c²‖PKQ‖₂²。利用 PHQ=0、H−K≥0 和 P(H−K)P≤δP/c，可得 Γ(ℰV)≤cδ τ Q(H−K)Q。积分只需 u<4crᵢ/δ。用第 2 节的一阶余量并令 t=u/rᵢ，下列估计由 (1+√y)²≤2(1+y) 直接得到

```math
(y-1)^2\int_0^D\frac{t\,dt}{(1+t)^2(y+t)}
\le 4(1+\ln(1+D))(\sqrt y-1)^2.
```

把两个 Γ 的差代回 (2)，保留 Q 对角块自身的 Jensen 差，丢弃非负的 P 块项。对 wⱼ 的积分令 t=u/λⱼ。下界中空区间的积分约定为零。

```math
\begin{aligned}
R_\delta&=\frac{\eta}{c}\int_0^\infty{\cal J}(QVQ)\,du,\\
d&\ge R_\delta-O(\delta\ln(4c/\delta))h^2\\
&\quad+\eta\frac{(1-\sqrt\delta)^2}{1+\delta}\sum\mu y
\int_{4c/(\delta y)}^{c/\sqrt\delta-1}\frac{c\,dt}{(1+t)(1+t+c)} .
\end{aligned}\tag{4}
```

完整积分为 ℓ。取 δ=c⁻⁸，在高区损失的低端至多 8c⁻³，高端至多 √δ。再独立取 δ′=c⁻¹ᐟ⁸，低区中 y≥c¹ᐟ⁴/4 的部分也至少获得常数倍 ln c 的积分。记这部分的 μy 质量为 Mₘ。由此

```math
\begin{aligned}
d&\ge\eta\ell M+R_\delta-O(c^{-3})(M+D_0),\\
d&\ge\eta\ell M+\Omega(\ln c) M_m-O(c^{-1/16}\ln c)(M+D_0).
\end{aligned}\tag{5}
```

## 4　仅保留可能接近最优的态

以下只需讨论 Δ≥𝒮 的态，其余态自动满足目标。取 R₊=max(0,Rδ,bD₀−3ηM)。于是 D₀=O(M+R₊)。联立 (1)、(3)、(5) 的第一行得

```math
\Delta\le B M\ln(4/M)-\eta\ell M+O(v\ln c)M-R_+/2 .
```

因此 M>0，且 ln(1/M)≤ηℓ/B+4 ln c，否则连正向项之和也小于 𝒮。再代回并使用 (5) 第二行，得到

```math
R_+=O(v\ln c) M,\quad D_0+h^2=O(M),\quad M_m=O(c^{-1/16})M .\tag{6}
```

注意 M 极小，以下每个误差都要相对于 M 估计。仅仅有对 p 的高次小量不足以确定前因子。
