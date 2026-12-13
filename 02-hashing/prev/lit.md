# 量子比特去极化信道的互补相干信息与私有信息

https://chatgpt.com/space/page_444a63d3cf0081919a3a727ddf212b76

同一个量子比特去极化信道的互补输出 E，在两种单次优化中给出完全不同的低噪声尺度。最大相干信息小于任意固定幂次，最大私有信息却从三次项开始。两者的差异可以追溯到一个具体操作，即取系综差时是否消去输入小本征值的一阶熵增。

设 p 是非平凡 Pauli 错误总概率。主信道输出记作 B，以下不把负的 hashing 率截断到零。

```math
\begin{aligned}
\mathcal N_p(\sigma)&=(1-p)\sigma+\frac p3\sum_{P=X,Y,Z}P\sigma P,\\
R_h(p)&=1-h_2(p)-p\log_2 3 .
\end{aligned}
```

Q⁽¹⁾ 表示最大单次相干信息，P⁽¹⁾ 表示最大单次私有信息，单位都是 bit。下列结果的低噪声极限均指 p 从正侧趋于 0。

```math
\begin{aligned}
P^{(1)}(\mathcal N_p)-R_h(p)&=Q^{(1)}(\mathcal N_p^c),\\
Q^{(1)}(\mathcal N_p^c)&\sim
 \frac{3e^{1/3}}{2^{2/3}\ln2}
 \left(\frac3{2p}\right)^{2/9}
 \left(\frac{2p}3\right)^{1/(2p)} .
\end{aligned}
```

```math
\begin{aligned}
P^{(1)}(\mathcal N_p^c)&=Kp^3[1+Lp+O(p^2|\ln p|)],\\
K&=\frac{16\rho(1-\rho)}{3\ln2},\quad
L=\frac{26}9+\frac{4\rho}3,\\
\ln\rho&=2(\rho-1),\qquad 0<\rho<1/2 .
\end{aligned}
```

数值上 ρ ≈ 0.20318786998，K ≈ 1.24573877151。**两式都不能直接给出正则化量子容量超过 hashing 的量。** 它们的用处是辨别尾界中哪些放松会改变渐近阶。第 5 节将结果直接用于任意量子侧信息的单次切割。

[Leung 与 Watrous](https://arxiv.org/pdf/1510.01366) 证明了正噪声下互补量子容量严格为正，原文的替换概率相当于这里的 4p/3。[Mergen 项目 2026 年 12 月 3 日的 Claim 1](https://www.gokhanmergen.com/agentic-information-theory/problems/private-vs-quantum-capacity-gap.html) 给出了主信道单次私有信息的完整优化。下面用一次变号简化其形状分析，并进一步推导互补信道单次私有信息、低噪声展开与关断点附近的临界律。

# 1 输出谱和一次变号

取 0 < p ≤ 1/4。以下 h 表示用自然对数计算的二元熵。定义

```math
\begin{aligned}
q&=p/3,\quad a=1-p,\quad r=2q,\quad u=1-r,\\
\eta&=1-2r,\quad D=4aq/u^2,\quad w=r+uD .
\end{aligned}
```

输入小本征值记作 δ，Bloch 矢量长度为 t = 1 − 2δ。旋转协变性允许取对角输入。记

```math
z=\sqrt{1-D+Dt^2},\quad \theta=\frac{1-z}2,\quad h_\circ(t)=h\left(\frac{1-t}2\right).
```

主信道输出小本征值是 r + ηδ。环境态在 Kraus 指标 I、Z 上的块对角元是 a 和 q，非对角元为 √(aq)t。另一个块的两个对角元都为 q，非对角元模长为 qt。因此环境谱为

```math
r(1-\delta),\quad r\delta,\quad u(1-\theta),\quad u\theta .
```

以 nat 表示主信道相干信息，使用两种自变量记号，

```math
\begin{aligned}
j(\delta)=f(t)&=S(B)-S(E)\\
&=h_\circ(\eta t)-h(r)-r h_\circ(t)-u h_\circ(z).
\end{aligned}
```

注意 f(0) = (ln 2) Rₕ，f(1) = j(0) = 0。利用下式并代入新变量 x，

```math
\frac{\operatorname{atanh}z}{z}=\int_0^1\frac{ds}{1-s^2z^2},\qquad
x=\frac{\sqrt D\,s}{\sqrt{1-(1-D)s^2}},
```

可把主要导数写成同一个有符号权重的积分，

```math
\begin{aligned}
W(x)&=r+\frac{uD}{\sqrt{D+(1-D)x^2}}-\eta\,\mathbf{1}_{x\le\eta},\\
\frac{f'(t)}t&=\int_0^1\frac{W(x)}{1-t^2x^2}\,dx,\\
f''(t)&=\int_0^1 W(x)\frac{1+t^2x^2}{(1-t^2x^2)^2}\,dx .
\end{aligned}
```

在所取区间内，r + u√D ≤ η，故 W 只在 x = η 由负转正。对上面任一正核，取两个参数 t₂ > t₁ ≥ 0，新核与旧核之比随 x 严格递增。将该比值在 x = η 的值提出，剩余部分和 W 同号。因此若积分在某一点非负，在其右侧就严格为正。两个积分在 t 趋于 1 时均发散到正无穷。

这证明 f 的全局最大值位于端点，径向最小点 tₘ 唯一。若 f″(0) ≥ 0，则 tₘ = 0。若 f″(0) < 0，则 f 先降后升，并且 f″ 在最低点之前已转正。

# 2 主信道的下凸包和关断点

对任意输入系综，私有信息以 nat 计等于平均输入处的 f 减去各分量 f 的系综平均。Bloch 球上的下凸包是 f(max(t,tₘ))。这是因为该径向函数凸且非降，而内球每一点都能由球面上两个对跖状态混合达到。最大差在球心实现，故

```math
\begin{aligned}
Q^{(1)}(\mathcal N_p)&=\max(0,R_h),\\
P^{(1)}(\mathcal N_p)&=R_h-\frac{f(t_m)}{\ln2}
=R_h+Q^{(1)}(\mathcal N_p^c).
\end{aligned}
```

关断点由中心曲率为零确定，

```math
g(p)=f''(0)=r+\frac{2aq}{\eta}\ln(a/q)-\eta^2,\qquad
g(p_\star)=0 .
```

令 c = a/q ≥ 9，则 c ln c / [(c−1)(c+3)] 随 c 递减，故 g 随 p 严格递增。其在 p 趋于 0 时趋于 −1，在 p = 1/4 时为正。数值解 p★ ≈ 0.211678130942563。令

```math
b=\int_0^1 x^2 W_{p_\star}(x)\,dx
=\int_0^1(x^2-\eta_\star^2)W_{p_\star}(x)\,dx>0.
```

由 f(t) − f(0) = g t²/2 + [b + O(|p − p★|)] t⁴/4 + O(t⁶)，从左侧逼近关断点时有

```math
\begin{aligned}
t_m^2 &\sim g'(p_\star)(p_\star-p)/b,\\
P^{(1)}(\mathcal N_p)&\sim\frac{g'(p_\star)^2}{4b\ln2}(p_\star-p)^2 .
\end{aligned}
```

系数约为 75.51862019。这一关断点只适用于单次优化。[Infinity Machine 附录 A.3](https://arxiv.org/pdf/2610.35579) 报告了八次使用的正私有信息例子，替换概率 0.28466 对应总 Pauli 错误率 0.213495，已越过单次关断点。

# 3 互补单次相干信息的两项展开

记 F = −j。直接由输出谱求导，

```math
\begin{aligned}
F'(\delta)&=r\ln\frac{1-\delta}\delta+
u\frac{D(1-2\delta)}z\ln\frac{1+z}{1-z}\\
&\quad-\eta\ln\frac{u-\eta\delta}{r+\eta\delta}.
\end{aligned}
```

定义

```math
\begin{aligned}
\delta_0&=\exp\left[-\frac{\eta\ln(u/r)+uD\ln D}{w}\right],\\
C(\delta)&=\frac{\eta^2}{ru}-r+uD(1-2D)\\
&\quad+2uD(1-D)\ln(D\delta).
\end{aligned}
```

利用 θ = Dδ − D(1−D)δ² + O(Dδ³) 及其导数，对每个固定 M，在 0 < δ ≤ Mp² 上一致有

```math
\begin{aligned}
F'(\delta)&=w\ln(\delta_0/\delta)+\delta C(\delta)\\
&\quad+O\!\left(\delta^2[p^{-2}+p|\ln(p\delta)|]\right).
\end{aligned}
```

这里 p⁻² 项来自在 r 附近展开接收端的熵导数。因为 δ₀ 比任意幂次都小，δ₀/e 和 eδ₀ 两处的导数异号。由第 1 节的唯一性，驻点 δₘ = (1−tₘ)/2 落在其中。代入驻点方程得到 δₘ = δ₀[1+O(δ₀/p²)]。

从 F(0) = 0 积分至 δ₀，再把驻点移动带来的误差计入余项，得到

```math
\begin{aligned}
(\ln2)Q^{(1)}(\mathcal N_p^c)
&=w\delta_0+\frac{\delta_0^2}{2}
[C(\delta_0)-uD(1-D)]\\
&\quad+O(\delta_0^3/p^3).
\end{aligned}
```

特别地，积分中 δ ln δ 的原函数产生了 −uD(1−D) 这一项。再展开慢变因子，

```math
\begin{aligned}
\eta/w&=1/(2p)-5/9+O(p),\\
uD/w&=2/3+O(p),\\
\ln(u/r)&=\ln(3/(2p))-2p/3+O(p^2),\\
\ln D&=\ln(4p/3)+O(p).
\end{aligned}
```

这就给出开头的等价式。若只关心对数速度，可以写成

```math
\lim_{p\downarrow0}
\frac{-p\ln Q^{(1)}(\mathcal N_p^c)}{\ln(1/p)}=\frac12.
```

物理原因是环境的两个零本征值合计获得 wδ + O(pδ²) 的质量，带来 −wδ ln δ 的熵。接收端输出已经满秩，熵增首项为 ηδ ln(u/r)。两边斜率平衡决定了极小的最优混合度。

# 4 互补单次私有信息的立方律

以下设 Rₕ > 0。互补信道的相干信息是 −f，因此其单次私有信息由 f 的上凹包减去 f 决定。第 1 节已经证明 j″ 先正后负。结合 j(0) = 0、j(1/2) > 0 和 j′(1/2) = 0，函数 δj′ − j 从零开始先增后减，有且仅有一个正根 δₜ。记 β = j(δₜ)/δₜ，则

```math
\widehat j(\delta)=
\begin{cases}
\beta\delta,&0\le\delta\le\delta_t,\\
j(\delta),&\delta_t\le\delta\le1/2 .
\end{cases}
```

该函数关于 Bloch 长度非增且凹，因而在整个 Bloch 球上凹。直线段由同轴纯态和小本征值为 δₜ 的混态达到。所以它是所求上凹包。设 δᵥ 是直线段内 βδ − j(δ) 的唯一极大位置，有

```math
(\ln 2)P^{(1)}(\mathcal N_p^c)=\beta\delta_v-j(\delta_v),\qquad j'(\delta_v)=\beta.
```

为看清哪个尺度决定最优值，写 δ = sp²。此时接收端的二次曲率损失 δ²/p 与环境熵里的 pδ ln δ 去掉线性部分后处于同阶。按谱直接展开，

```math
\begin{aligned}
j(sp^2)&=A(p)sp^2+p^3[k(s)+p k_1(s)\\
&\qquad\qquad+O(p^2|\ln p|)],\\
A(p)&=\eta\ln(u/r)+uD\ln D+w(2\ln p-1),\\
k(s)&=2s\ln s-3s^2/4,\\
k_1(s)&=-4s\ln s/9+3s^2/2+3s^3/8 .
\end{aligned}
```

其中 k₁ 的三项依次来自 w 的二阶项、接收端二次曲率的常数修正和三次曲率。余项及其关于 s 的一阶导数在正半轴任一紧子区间上一致。函数 k(s)/s 在 s₀ = 8/3 处唯一极大。接触点方程的一阶扰动给出

```math
\delta_t/p^2=8/3+320p/27+O(p^2|\ln p|).
```

另一驻点由 k′(ρs₀) = k(s₀)/s₀ 确定。由此得到开头的 ρ 和 δᵥ/δₜ → ρ。两根均可在主项根两侧取固定点定号，再由已证的唯一性定位。驻点位移对一阶最优值的贡献为零，所以

```math
\begin{aligned}
K\ln2&=\rho k(s_0)-k(\rho s_0),\\
KL\ln2&=\rho k_1(s_0)-k_1(\rho s_0).
\end{aligned}
```

这给出了立方律和它的下一项。原本决定指数尺度的 A(p)δ 被取系综差的操作精确抵消。

# 5 对一般编码切割的约束

设 Rₕ > 0。一次变号还给出最佳二次惩罚，

```math
f(0)-f(t)\ge\kappa t^2,\qquad
\kappa=\min\{-g(p)/2,\,f(0)\}>0 .
```

证明只需把导数积分逐项展开，

```math
\frac{f(t)-f(0)}{t^2}
=\sum_{m\ge0}\frac{t^{2m}}{2m+2}\int_0^1 x^{2m}W(x)\,dx .
```

矩的符号至多从负转正一次，因为每多乘一个 x² 都增强正半区的相对权重。对右边逐项求导后仍有同样性质。若导数在某点非负，增大 t 后仍非负，因此原比值在端点取上确界。端点 t 趋于 0 和 t = 1 也表明 κ 无法提高。

对任意输入及量子侧信息 AS，将 A 经信道等距扩张为 BE。对 S 作任意测量得到 X。记条件输入的 Bloch 长度为 tₓ，记 ΔY = I(Y:S) − I(Y:X)。用 nat 表示时，互信息链式恒等式和上述惩罚给出

```math
\begin{aligned}
S(BS)-S(ES)-f(0)
&=\Delta_E-\Delta_B+\sum_x p_x[f(t_x)-f(0)]\\
&\le\Delta_E-\Delta_B-\kappa\sum_x p_xt_x^2 .
\end{aligned}
```

对秩一投影测量，ΔE − ΔB 等于在 S 上去相干引起的环境联合态熵增减去接收端联合态熵增。正切割增益要求它在每个测量基下都超过显式纯度代价。若 S 只含经典记录，读取标签使两个 Δ 同时为零，切割增益非正。

这也解释了为什么直接优化任意偏心系综的 I(X:E) − I(X:B) 会付出立方阶误差。真实切割中还保留了输入偏离球心的损失。上述不等式给出可以直接检验的必要条件，尚未在所有块长上控制量子侧信息的两个互信息损失之差。

# 6 数值复核

下表为高精度定点运算的检查值，单位 bit。它们用于复核解析式，未作区间算术认证。

| p | 互补单次相干信息 | 互补单次私有信息 |
| --- | ---: | ---: |
| 0.10 | 8.497437285885 × 10⁻⁶ | 2.012362084939 × 10⁻³ |
| 0.05 | 1.321739761506 × 10⁻¹⁴ | 1.908510193587 × 10⁻⁴ |
| 0.01 | 1.803034506250 × 10⁻¹⁰⁸ | 1.288940119167 × 10⁻⁶ |

在 p = 0.10 时，δₘ ≈ 0.0000301902414134193，δₜ ≈ 0.0502022149644020，δᵥ ≈ 0.00936698565637156。主信道单次私有信息约为 0.37251665377588904532 bit。第 3 节的一项、两项公式对互补相干信息分别预测 8.491372179718 × 10⁻⁶ 和 8.497429398919 × 10⁻⁶ bit。

独立复核时，可用 δ₀/e 和 eδ₀ 夹住 F′ 的零点，再分别于 (0, 1/2) 与 (0, δₜ) 二分求解 δj′ − j = 0 和 j′ − β = 0。后一个方程取严格位于开区间内的根。为避免小数相减的消去误差，用下面的等价式计算 θ，

```math
\theta=\frac{2D\delta(1-\delta)}{1+\sqrt{1-4D\delta(1-\delta)}} .
```

对表中最小的 p，保留 300 位十进制精度即可复核所列数字。

## 可运行的复核代码

下面的 JavaScript 使用 310 位定点小数，全区间二分计算三个内点。输出的 m、t、v 分别表示 δₘ、δₜ、δᵥ。代码中的 t 仅在此处表示接触点的小本征值。Q1 和 P1 都针对互补信道。三个指定噪声点均已运行。

```javascript
// Node.js 18+ or a JavaScript runtime with BigInt.
function verify(den, digits = 310) {
  const S = 10n ** BigInt(digits)
  const mul = (x, y) => x * y / S
  const div = (x, y) => x * S / y
  const show = x => {
    const s = x.toString()
    return s[0] + '.' + s.slice(1, 16) + 'e' + (s.length - 1 - digits)
  }
  function sqrt(x) {
    let y = S
    for (;;) {
      const t = (y + div(x, y)) / 2n
      if (t >= y) return y
      y = t
    }
  }
  function series(x) {
    let t = div(x - S, x + S)
    const d = mul(t, t)
    let v = t
    for (let k = 3n; t; k += 2n) {
      t = mul(t, d)
      v += t / k
    }
    return 2n * v
  }
  const L = series(2n * S)
  function ln(x) {
    if (x <= 0n) throw Error('Increase digits')
    const k = BigInt(x.toString(2).length - S.toString(2).length)
    return k * L + series(k > 0n ? x >> k : x << (-k))
  }
  const h = x => -mul(x, ln(x)) - mul(S-x, ln(S-x))
  const dh = x => ln(S-x) - ln(x)
  const p = S / BigInt(den)
  const r = 2n * p / 3n, u = S - r, e = u - r
  const D = div(mul(2n*r, S-p), mul(u, u))
  function evalJ(x) {
    const z = sqrt(S - mul(4n*D, mul(x, S-x)))
    const y = div(mul(2n*D, mul(x, S-x)), S+z)
    const dy = div(mul(D, S-2n*x), z)
    const b = r + mul(e, x)
    return [
      h(b)-h(r)-mul(r,h(x))-mul(u,h(y)),
      mul(e,dh(b))-mul(r,dh(x))-mul(mul(u,dy),dh(y))
    ]
  }
  function bisect(positiveLeft, hi) {
    let lo = 0n
    const atol = 10n ** 50n
    while (hi-lo > atol) {
      const m = (lo+hi)/2n
      if (positiveLeft(m)) lo = m
      else hi = m
    }
    return (lo+hi)/2n
  }
  const m = bisect(x => evalJ(x)[1] < 0n, S/2n)
  const t = bisect(x => {
    const [j,dj] = evalJ(x)
    return mul(x,dj) > j
  }, S/2n)
  const beta = div(evalJ(t)[0], t)
  const v = bisect(x => evalJ(x)[1] < beta, t)
  return {
    p: 1 / den, m: show(m), t: show(t), v: show(v),
    Q1: show(div(-evalJ(m)[0], L)),
    P1: show(div(mul(v,beta)-evalJ(v)[0], L))
  }
}
for (const den of [10,20,100]) console.log(verify(den))
```
