# 多条随机校验如何改变临界指数 · 真实编码下界和整数证书

https://chatgpt.com/space/page_4877b329796481918c8ef66c43985baf

## 为什么要修正单校验猜想

2026-12-12 独立研究稿。用真实的无辅助编码，检验单条 Pauli 校验给出的临界行为。设 ΔQ=Q−Rₕ，速率用 bit，散度用 nat。p 为总 Pauli 错误率，q=p/3，η=1−4q，ν=2√((1−p)q)+2q。沿用[单校验证明](https://chatgpt.com/space/page_011ffcabb3cc8191979390df665d89e9)中的临界点和距离变量

```math
\nu(p_\times)=\eta(p_\times)^2,\qquad p_\times=0.1838417503149804\ldots,\qquad g=\ln(\nu/\eta^2).
```

当 p 从右趋近 p× 时，单校验族最佳增益 G₁ 的 ln 乘 g/ln(1/g) 趋于 −0.28119957…。本篇用多校验得到

```math
\boxed{\displaystyle
\liminf_{p\downarrow p_\times}\frac{g\ln\Delta Q(p)}{\ln(1/g)}
\ge -0.13302851 .}
```

因此 ΔQ/G₁ 趋于无穷。这个结论仍允许真实增益在更小的 p 就已出现。还给出一个数值无需外推的例子

```math
\boxed{\displaystyle Q(0.184)>R_h(0.184)+10^{-469}.}
```

证明只说明存在一个 8,970 位的码，使用至多 1,602 条 Z 型校验。下文没有声称已经找出具体矩阵。这里的物理要点是不同的校验组合提供了指数多的错误配对，而配对的重叠损失在一定密度以下仍然可控。

## 1　完全有限的随机编码模型

取 m×n 独立均匀二元矩阵 H，U=2ᵐ。用 H 的行作为 Z 型稳定子生成元，输入取共同 +1 子空间上的完全混合态。把 Pauli 错误写成二元串对，单位置的四个概率为 w=(1−p,q,q,q)，忽略相位。F 为 X 翻转串，各位置独立且翻转概率 2q。记 W(e) 为错误串概率，Z(u) 为按二元串 u 作 Z 错误。对固定 H 写

```math
\begin{aligned}
T_E(H)&=\mathbb E_{e\sim W}\ln\left(1+\sum_{s\in\mathbb F_2^m\setminus\{0\}}\frac{W(e+Z(sH))}{W(e)}\right),\\
T_B(H)&=m\ln2-H_{\rm nat}(HF),\\
(I_c-nR_h)\ln2&=T_E(H)-T_B(H).
\end{aligned}\tag{1}
```

最后一个等式可直接看出。Bob 的混合码空间按 syndrome 正交分块，环境矩阵在每个稳定子陪集上秩一。若 H 秩为 r，则 Bob 的真实熵亏是 r ln2−H(HF)，环境真实熵亏是给定陪集后的错误条件熵。两式都重复计入了 (m−r) ln 2，所以即使 H 不满秩，相减仍精确。

下面分别估计这两个量。定义

```math
A=\frac{1+\nu}{2},\quad B=\frac{1+\eta^2}{2},\quad V=(U-1)B^n,\quad t=\frac{\sqrt{1-p}+\sqrt q}{2}.
```

## 2　环境的配对熵和重叠损失

对一个固定非零 s，sH 是均匀二元串。按几何平均改变概率测度，单位置在错误 e 和位 z 上的联合概率为

```math
P_*(e,z)=\frac{\sqrt{w_e w_{e+zZ}}}{2A},\qquad z=0,1 .
```

令 ℓ=ln((1−p)/q)，K(j)=cosh(x)ln(1+exp(−2x))+x exp(−x)，其中 x=|j|ℓ/2。令 Sₙ 为 n 步独立游走，每步取 ±1 各有概率 σ²/2，取 0 概率为 1−σ²，σ²=√((1−p)q)/A。由配对交换对称性，若把 T_E 的对数改成逐个 s 的 ln(1+比值) 之和，则均值恰为

```math
(U-1)A^n\,\mathbb E K(S_n).
```

令 xₛ 表示第 s 个似然比。固定任意次序，将真实对数逐项加入。加入 xₛ 时，单独计入它造成的高估为

```math
\ln(1+x_s)-\ln\left(1+\frac{x_s}{1+\sum_{r<s}x_r}\right)
\le\min\left(\sqrt{x_s},\sum_{r<s}\sqrt{x_r}\right).
```

这是因为该差分别受 ln(1+xₛ) 和 ln(1+Σxᵣ) 控制，且 ln(1+x)≤√x。给定错误 e 和 sH，其他每个 rH 仍独立于 sH 且边缘均匀，彼此不必独立。记 mₑ=(√wₑ+√wₑ₊Z)/2。用 min 的凹性和 min(1,x)≤xᶿ，可把每个高估项的条件均值界为

```math
\sqrt{x_s}\left[U\prod_{i=1}^n\frac{m_{e_i}}{\sqrt{w_{e_i+(sH)_iZ}}}\right]^\theta,\qquad 0\le\theta\le1.
```

对此取平均，每个位置正好给出倾斜分布 P∗。故有完全有限的下界

```math
\begin{aligned}
M_\theta&=\frac{t^{1+\theta}[(1-p)^{(1-\theta)/2}+q^{(1-\theta)/2}]+2q}{A},\\
\mathbb E_H T_E&\ge(U-1)A^n[\mathbb E K(S_n)-U^\theta M_\theta^n].
\end{aligned}\tag{2}
```

## 3　Bob 的二阶与四阶矩

令 y 独立均匀分布在 m 比特上，P(x)=Pr(F=x)，令

```math
Z=\sum_x P(x)Y_x,\qquad Y_x=U{\bf1}_{Hx=y}-1.
```

则 E T_B=E f(1+Z)，f(x)=x ln x−x+1。对不同 x，增广向量 (x,1) 两两独立，任意三个相异者也线性独立。因此 E Z²=V。记

```math
B_4=(1-2q)^4+(2q)^4,\qquad C_4=(1+\eta^4)/2.
```

展开四阶矩。四个指标相同的项至多为 U³B₄ⁿ。两对相同至多为 3V²。其余除四个相异且异或和为零外期望均为零。这个例外里任意三个 syndrome 独立，第四个由前三个决定，故 E(Y₁Y₂Y₃Y₄)=U−1，四个输入的 P 权重和至多是四个独立翻转串异或和为零的概率 C₄ⁿ。得到

```math
\mathbb E Z^4\le U^3 B_4^n+3 V^2+U C_4^n.
```

因为 z≥−1 时 f(1+z)≤z²/2+|z|³/2，结合 Cauchy 不等式得到

```math
\mathbb E T_B\le\frac V2\left(1+\sqrt{\frac{U^3 B_4^n+3V^2+U C_4^n}{V}}\right).\tag{3}
```

负的 z 可由幂级数验证，正的 z 用 ln(1+z)≤z 积分即得。式 (1)–(3) 已足以复核文末的有限块数字。

## 4　为求临界指数而截去 Bob 的稀有尖峰

写 μ=m ln2/n。环境重叠项的控制阈值为

```math
\mu_E=-\partial_\theta\ln M_\theta|_{\theta=0}
=\frac{t}{A}\left[\sqrt{1-p}\ln\frac{\sqrt{1-p}}t+\sqrt q\ln\frac{\sqrt q}t\right].
```

若 μ 小于根处 μ_E 且保持严格间隔，则选固定小正 θ 使 (2) 中的损失一致指数小。对 Bob 而言，直接使用 (3) 的 U³ 项稍弱。令

```math
\mu_B=-\frac{(1-2q)^2\ln(1-2q)+(2q)^2\ln(2q)}{B}.
```

固定 μ 小于 μ_B，取 δ>0 使 μ+δ<μ_B。把满足 P(x)>exp(−n(μ+δ)) 的项分到 Zₕ，其余为 Zₗ。以 P(x)²/Bⁿ 作倾斜概率时，−ln P(x) 为独立有界和，均值 nμ_B。因此由大偏差界，E Zₕ²≤V exp(−Ω(n))。而第 3 节的四阶证明用于 Zₗ 时，第一项改为

```math
U^3\sum_{\rm light}P(x)^4\le U^3 e^{-2n(\mu+\delta)} B^n=O(e^{-2n\delta})V .
```

另两项在 μ<−ln B 时也是 V 乘指数小量。于是 E Zₗ⁴≤V exp(−Ω(n))。令 u₋=max(−u,0)，仅负半轴的三次项需要控制。若 |Zₕ|≥|Z|/2，则 Z₋³≤4Zₕ²，因为 Z₋≤1。其余情形用 Z₋³≤8|Zₗ|³。结合 Cauchy 不等式，得

```math
\mathbb E T_B\le V[1/2+O(e^{-\Omega(n)})].
```

在根处，μ_E≈0.1455965891，μ_B≈0.1684178044，而 −ln B≈0.242。故可取任何固定的 0<μ₀<μ_E(p×)，并让 m 为 nμ₀/ln2 的下取整。邻域中所有上述指数损失都一致成立。

## 5　无辅助下界的尺度

令 γ=ln(A/B)。根的右邻域内，γ/g→θ₀=η×²/(1+η×²)。由局部中心极限定理或单校验附录的傅里叶展开，E K(Sₙ)∼C(p)/√n，C(p) 在根处严格正且连续。固定 ε>0，取

```math
n=\left\lceil\frac{(1+\epsilon)\ln(1/\gamma)}{2\gamma}\right\rceil .
```

于是 exp(nγ)/√n→∞。环境熵亏均值相对 V 发散，而 Bob 的均值只约为 V/2 的量级，故至少有一个真实输入给出单位速率增益不低于 V/(n ln 2)。取对数，先令 p 从右趋近根，再令 ε→0、μ₀ 从下趋近根处 μ_E，得到

```math
\liminf_{p\downarrow p_\times}\frac{g\ln\Delta Q}{\ln(1/g)}
\ge-\frac{-\ln B_\times-\mu_E(p_\times)}{2\theta_0}
=-0.1330285008\ldots .
```

这说明校验的组合数对临界指数本身有影响。它给出全体编码的单向不等式。若有其他编码在更低噪声就带来正增益，本不等式仍然成立。

## 6　p=0.184 的整数证书

取 n=8970、m=1602、θ=3/32。以下所有比值以 V 为单位。脚本计算出环境配对的下界为 0.50619139501944…，环境重叠扣除不超过 0.00548，Bob 端不超过 0.5+10⁻¹⁶。因此平均净增益至少有 0.00071139 V nat。最后直接用大整数比较该数除以 n ln 2 与 10⁻⁴⁶⁹。

复核说明。程序用 S=10³⁰ 放大，每次非负整数除法默认为向下舍入。重叠项除以 V 后按下式计算。每个分数幂用整数根上界，最后两侧取 32 次幂比较。

```math
\frac{(U-1)A^n U^\theta M_\theta^n}{V}
=U^{3/32}(A M_\theta/B)^n.
```

对 (3) 中根号内的三项分别用 2U²(B₄/B)ⁿ、3UBⁿ、(C₄/B)ⁿ 估计。最后一项可以这样写，是因为对相异四元组的精确系数为 U−1 而非 U。三者分别验证小于 10⁻³⁶。游走已把 A/B 乘入每一步，并向下截断到 |j|<520，末端只取 |j|≤36，删去的均为非负项。K 的取整细节与单校验证书相同。

以下 JavaScript 只依赖原生 BigInt，已运行通过。

```javascript
const n=8970n,m=1602n,U=1n<<m,S=10n**30n
const d=375n,q=23n,w=306n,e=283n,bn=d*d+e*e,bd=2n*d*d
const divup=(a,b)=>(a+b-1n)/b
function floorRoot(a,k){
 let lo=0n,hi=1024n*S
 while(hi-lo>1n){let z=(lo+hi)/2n;if(z**k<=a)lo=z;else hi=z}
 return lo
}
function loglow(a,b){
 let t=(a-b)*S/(a+b),x=t,z=0n
 for(let i=1n;i<801n;i+=2n){z+=2n*x/i;x=x*t*t/(S*S)}
 return z
}
const sq=x=>floorRoot(x,2n)
const aLo=(d*S+2n*q*S+2n*sq(q*w*S*S))/(2n*d)
const aHi=aLo+2n
const tHi=divup(sq(w*S*S/d)+sq(q*S*S/d)+2n,2n)
const upPow=(x,i,k)=>1n+floorRoot(x**i*S**k/S**i,k)
const momHi=divup(upPow(tHi,35n,32n)*(upPow(divup(w*S,d),29n,64n)
        +upPow(divup(q*S,d),29n,64n))+divup(2n*q*S*S,d),aLo)
const ratioHi=divup(aHi*bd,bn)
const fHi=divup(momHi*ratioHi,S)
const er=548n*S/100000n
if((fHi**(n*32n))*(U**3n)>=er**32n*S**((n-1n)*32n))throw Error("overlap")
const B4n=(d+e)**4n+(d-e)**4n,B4d=(2n*d)**4n
const C4n=d**4n+e**4n,C4d=2n*d**4n
const small=(u,h,k)=>u*h**n*10n**36n<k**n
if(!small(2n*U*U,B4n*bd,B4d*bn)||!small(3n*U,bn,bd)
   ||!small(1n,C4n*bd,C4d*bn))throw Error("fourth")
const u=(d+2n*q)*d*S/bn,z=d*sq(w*q*S*S)/bn
let P=Array(521).fill(0n);P[0]=S
for(let k=0;k<Number(n);k++){
 let H=Array(521).fill(0n)
 H[0]=(u*P[0]+2n*z*P[1])/S
 for(let j=1;j<520;j++)H[j]=(u*P[j]+z*(P[j-1]+P[j+1]))/S
 P=H
}
let ell=loglow(w,q),total=P[0]*loglow(2n,1n)/S
let r=sq(q*S*S/w),lo=S,hi=S
for(let j=1n;j<=36n;j++){
 lo=lo*r/S;hi=divup(hi*(r+1n),S)
 let y=lo*lo/S,t=y*S/(2n*S+y),term=t,Q=0n
 for(let i=1n;i<15n;i+=2n){Q+=2n*term/i;term=term*t*t/(S*S)}
 let kernel=(S+y)*Q/(2n*hi)+j*ell*lo/(2n*S)
 total+=2n*P[j]*kernel/S
}
const gap=total-er-S/2n-S/10n**16n
if(gap*(U-1n)*bn**n*10n**469n<=n*(693148n*S/1000000n)*bd**n)
 throw Error("rate")
console.log([String(total),String(er),String(gap)])
```
