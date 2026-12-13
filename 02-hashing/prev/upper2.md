# 任意维量子旁信息的尖锐低噪声上界（下）· 局部化、前因子与刚性

https://chatgpt.com/space/page_8ead1eb5b30881918732cc82989f5e56

本篇接续[熵积分与谱筛选](https://chatgpt.com/space/page_7fbc02bb36908191a3dca829713dcb55)，保留原式号和记号。

## 5　局部化引理

沿用前半篇的记号。把 C=U√Λ 按行列谱区间切开，Λ 为 X 的本征值对角阵。令 D 只保留高区块，E=C−D。此处 E 是矩阵，不表示信道环境。设

```math
A=EE^\dagger,\quad H'={\cal E}DD^\dagger,\quad Z=T-A-H',\quad \tau DD^\dagger=\tau H'=M,\quad \tau A=1-M .
```

记 Pᵢ 为 T 的区间投影，Wᵢₖ=PᵢWPₖ。对任意可能接近最优的态，即 Δ≥𝒮，证明

```math
\sum_{i\le k}(1+k-i)2^{-k}\|Z_{ik}\|_2^2=O(c^{-1/32})M.\tag{7}
```

这控制熵 Hessian 所需的范数。令 𝒦_T 为矩阵对数在 T 的导数，内积用 τ。由对数差商的上界和自伴性，

```math
{\cal K}_T(Y)=\int_0^\infty(T+tI)^{-1}Y(T+tI)^{-1}dt,\quad
\|Z\|_{\cal K}^2=\tau Z{\cal K}_T(Z)=O(c^{-1/32})M .
```

对正矩阵 F，由逆对数差商至多是两个本征值的算术平均及 Cauchy 不等式，

```math
|\tau FZ|\le C_0 c^{-1/64}\sqrt{M\tau TF^2} .\tag{8}
```

以下给出 (7) 的逐块证明。Cᵢ 指第 i 行块，任意列截断的算子范数平方至多 8·2ⁱ，因 CC†=X≤4T。ℰ 保持各行列块并收缩二范数。在 |j−k|≥2 区域，Cₖⱼ 的二范数平方之和至多常数倍 h²，由 (√λ−√r)²≥const·λ 即得。

**远块。** 令 d₁=k−i≥L/2。此时 Tᵢₖ=0，Aᵢₖ 是两行 Cᵢ 和 Cₖ 在共同列 j<i+L 上的乘积。H′ 项对 (7) 的贡献至多

```math
O(1)\sum_{k,d_1\ge L/2}(1+d_1)2^{-d_1}\|D_k\|_2^2=O(L2^{-L/2})M .
```

对 A 项，在 |j−k|≥2 时同样用第 i 行算子范数，以上式的 M 换成 O(h²)。在 |j−k|≤1 时改用第 k 行算子范数。此时第 i 行保留的列属于中间区，且 d₁≤L+1。每个 i,j 只被计至多三次，代价 O(LMₘ)。

**近块的平均分量。** 令 0≤d₁<L/2。由 T=ℰCC†，ℰZ 的 ik 块只剩两行在 i+L≤j<k+L 的乘积再取平均。第 k 行这些列全在中间区。用第 i 行算子范数再对 (1+d₁)2⁻ᵈ¹ 求和，代价 O(Mₘ)。

**近块的偏离平均分量。** 只需控制 A−ℰA。固定 k，令 S 为 k−L/2<i≤k 的行投影之和，u 在如下区间中变化，

```math
I_k=[c^{5/4}2^k,\,2c^{5/4}2^k),\quad Y=u g_u(X),\quad V=I+(c/u)Y .
```

有 S≤Q（取 δ=c⁻⁸），且 SVS≤(1+8c⁻¹ᐟ⁴)S。于是

```math
{\cal J}(QVQ)\ge{\cal J}(SVS)\ge c_0(c/u)^2\|S(Y-{\cal E}Y)S\|_2^2
```

其中 c₀ 为正的绝对常数。第一步在 Q 内记 V₁=QVQ，V₀=ℰV₁，把 Jensen 差写成 z−1−ln z 在 V₀⁻¹ᐟ²V₁V₀⁻¹ᐟ² 上的迹。用等距映射 V₀¹ᐟ²S(SV₀S)⁻¹ᐟ² 作压缩，由算子凸性及函数非负得到。第二步对 −Tr ln 在有界谱区间用 Hessian 下界，线性项迹为零。故 (7) 中用 Y 代 A 的偏离平均项，在每个 Iₖ 取平均后总计至多

```math
O(L)\sum_k \frac{2^{-k}}{|I_k|}\int_{I_k}(u/c)^2{\cal J}(QVQ)\,du
=O(L c^{1/4} R_\delta),
```

因为 Iₖ 两两不交。下面估计替换误差。令 h₀(x)=x²/(x+u)，减去 h₀(T) 不影响偏离平均分量。对 i≤k，

```math
(A-Y-h_0(T))_{ik}=P_i U f_i(\Lambda) U^\dagger P_k-P_i h_0(T)P_k,\quad
f_i(x)=x{\bf1}_{x<2^{i+L}}-\frac{ux}{x+u}.
```

将右端第二项写成 PᵢUU†h₀(T)Pₖ 再按列谱切分。若 λ<c¹ᐟ⁴2ᵏ，则 fᵢ(λ)=h₀(λ) 与 i 无关。对 k 块的 r，利用 √x 变量下的导数界有

```math
2^{-k}|h_0(\lambda)-h_0(r)|^2\le C_1 c^{-7/4}(\sqrt\lambda-\sqrt r)^2.
```

由 U 酉，对 i 求和后总成本 O(Lc⁻⁷ᐟ⁴h²)。若 λ≥c¹ᐟ⁴2ᵏ，单独的 h₀(r) 项也满足此估计。余下 fᵢ(λ) 在截断点以下用 |fᵢ|≤λ，写成 C 的两行间夹 fᵢ(λ)/λ，使用第 i 行的算子范数。第 k 行此时在中间区，几何求和得 O(Mₘ)。在截断点以上用 |fᵢ|/λ≤2c⁵ᐟ⁴2⁻ᴸᐟ²，第 k 行远离对角带，成本 O(c⁵ᐟ²2⁻ᴸh²)。代入 (6)，所有成本之和满足 (7)。

## 6　输入熵的两个上界

由于 𝒦_T 是自伴保正映射且 𝒦_T(T)=I，用 H′=T−A−Z 得

```math
\|H'\|_{\cal K}^2\le M+\|H'\|_{\cal K}\|Z\|_{\cal K}\le M+o(M)
```

其中最后一步先解二次不等式。由对数算子凹性在 T 处的切线界，

```math
\tau A(\ln A-\ln T)\le\tau(A-T)+\|A-T\|_{\cal K}^2\le o(M).
```

奇异矩阵用连续极限。Klein 不等式给 τE†E ln Λ≤τA ln A+M。按矩阵元把 D_A 分成 E 和 D 两部分，低区因此至多 M+o(M)。高区在 μy/M 下用 Jensen，并用高区二阶矩至多 3+o(1)，得到

```math
D_A\le M[\ln(1/M)+1+\ln3+o(1)] .\tag{9}
```

第二个上界需要保留矩阵形状。固定 ε>0，令

```math
\rho=DD^\dagger/M,\quad\omega=(T+\epsilon H')/M,\quad d'=\tau\rho(\ln\rho-\ln\omega).
```

此处 τρ=1，ω 不要求归一化。因 DD†≤4H′，有 ρ≤4ω/ε。对 D†D/M 和 Λ 用 Klein 得 τD†D ln Λ≤τDD† ln(DD†)−M ln M。对数切线界给

```math
\tau DD^\dagger[\ln(T+\epsilon H')-\ln T]\le4\epsilon\|H'\|_{\cal K}^2 .
```

故 (9) 中的 ln3 也可换为 d′+4ε，固定 ε 的附加 o(1) 已计入。

## 7　Bob 积分的正半侧

在 (1) 的 0<a<1 部分，令 F 为 aT−X 的正谱投影，ψ²=τFT。由 E=C−D、(8) 和 T=A+H′+Z，

```math
\psi^2\le(\sqrt a\,\psi+\sqrt M)^2+M+O(c^{-1/64})\psi\sqrt M,\qquad
\psi\le C_2\sqrt M/(1-\sqrt a).
```

再对矩阵配方，

```math
aT-X=a H'+\frac{a}{1-a}DD^\dagger-(1-a)\left(E+\frac{D}{1-a}\right)\left(E+\frac{D}{1-a}\right)^\dagger+aZ.
```

用 F 测试并乘 (1) 的权，误差积分是 O(c⁻¹ᐟ⁶⁴ ln c)vM。主项可精确积分，

```math
G_+\le vM\left[\eta^2\int_0^1\frac{2-a}{v+\eta a}da+o(1)\right]
=vM[(2-v)\ln(1/v)-\eta+o(1)] .\tag{10}
```

## 8　Bob 积分的负半侧

本节决定尖锐前因子。对 x=a−1>0 固定，

```math
X-aT=\frac{a}{x}DD^\dagger-aH'-x(E-D/x)(E-D/x)^\dagger-aZ.
```

取 F 为 DD†−xT 的正谱投影，τFT≤M/x。定义一个接近恒等的相合变换，零谱上的逆取零。

```math
J=I+U\Lambda^{-1/2}D^\dagger/x,\quad C^\dagger(J-I)=D^\dagger/x,\quad\|J-I\|_\infty=O(2^{-L/2})/x.
```

最后一个界按 j−i≥L 的每条块对角线分开。每块的算子范数至多 √8·2⁻⁽ʲ⁻ⁱ⁾ᐟ²，同一对角线作用在正交块间，再几何求和。这消除了对维数的依赖。由此

```math
(E-D/x)^\dagger J=E^\dagger-(1+1/x)D^\dagger(J-I).
```

为控制 J†ZJ，令 Y₀=JFJ†、Ω=τY₀T。由 (8) 有 τFA≤τFT+|τFZ|=Oₓ(M)。再用上式得到 τY₀A=Oₓ(M)。由于 Y₀ 有界，Ω≤Oₓ(M)+oₓ(√(MΩ))，从而 Ω=Oₓ(M)，τY₀Z=oₓ(M)。以 Y₀/‖J‖∞² 作为效应测试 X−aT 的正部，DD† 和 H′ 的测试误差均为 oₓ(M)，负平方项变成 −xτFA+oₓ(M)。主项还多出非负的 τFA，所以

```math
\tau(X-aT)_+\ge(a/x)\tau(DD^\dagger-xT)_+-o_x(M).
```

在任意固定紧区间 0<δ₁≤x≤4/ε 上误差一致。用更大的 T+εH′ 代 T 只降低右边。先令 p 趋零，再使 δ₁ 趋零，所丢积分至多 δ₁。负侧的大小 G₋ 满足

```math
G_-\ge vM\left[\eta^2\int_0^{4/\epsilon}\frac{F_0(x)}{1+\eta x}\,dx-o(1)\right],\quad F_0(x)=\tau(\rho-x\omega)_+ .\tag{11}
```

F₀ 是凸递减函数，F₀(0)=1，在 4/ε 以后为零。取概率测度 ν(dr)=rF₀″(dr)，其中二阶导数按分布理解。两次积分并用相对熵积分公式给

```math
F_0(x)=\int(1-x/r)_+\,d\nu(r),\quad
d'=1+\int_0^1\frac{F_0(x)-1}{x}\,dx+\int_1^\infty\frac{F_0(x)}x\,dx=\int\ln r\,d\nu .
```

中间式对未归一化 ω 也成立。例如先把 ω 除以 τω，再将积分变量缩回并减去 ln(τω)。于是 (11) 中含 η² 的积分等于 η∫L₀(ln(ηr))dν，其中

```math
L_0(t)=(1+e^{-t})\ln(1+e^t)-1,\quad L_0'(t)=1-e^{-t}\ln(1+e^t).
```

L₀ 严格凸且 0<L₀′<1。由 Jensen，该积分至少为 ηL₀(d′+ln η)。

## 9　常数匹配与刚性

联立 (5)、(9) 的两个版本及 (10)、(11)，整理得到

```math
\frac{\Delta}{BM}\le \ln\frac1{vM}+1-\frac{\eta\ell}{B}
+\min(\ln3,d')-\frac{\eta[1+L_0(d'+\ln\eta)]}{1+\eta}
+4\epsilon+o(1).
```

含 d′ 的项在 d′=ln3 处严格最大。代入后先优化 M，再令 ε 趋零。由

```math
3(1+\eta)\exp\!\left[-\frac{\eta[1+L_0(\ln(3\eta))]}{1+\eta}\right]
=3(1+\eta)(1+3\eta)^{-\frac{1+3\eta}{3(1+\eta)}}=e^{H(\alpha/B)}
```

得到 Δ≤(1+o(1))𝒯。这里保留 η 是为了揭示与试探谱完全相同的熵函数。误差仍为相对 o(1)，不能凭这个代数恒等式宣称已经控制下一阶。

还有一个定量结论。在高区按 μy/M 取期望，记 κ=ln(3/M)−E_high ln y。由高区二阶矩界 κ≥−o(1)。把 (9) 中的 ln3 换为 ln3−κ，利用 L₀ 的斜率至多 1，前式右边至少再降低 κ/2−o(1)。写 z=BM/𝒯 得

```math
\Delta/{\cal T}\le z[1-\ln z-\kappa/2+o(1)]\le e^{-\kappa/2+o(1)} .
```

本推导先假定 Δ≥𝒮。若只要求 Δ≥γ𝒯，任意固定 γ>0，在第 4 节以常数倍 𝒮 代入即可，后面不变。因此接近满额时 z→1 且 κ→0。由 u=My/3 和恒等式

```math
\kappa=\mathbb E_{\rm high}(u-1-\ln u)+1-\tfrac13\sum_{\cal H}\mu y^2
```

得到高区二阶矩趋于 3，My/3 按高区加权分布依概率趋于 1。即使只达到固定比例 γ，高区二阶矩也至少为 3γ²−o(1)。这是对接近最优旁信息的必要条件，尚未证明能在真实多位编码的各次切割中同时实现。
