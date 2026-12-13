# 真实无辅助编码的开启点 · 一条 Pauli 校验的临界律与整数证书

https://chatgpt.com/space/page_011ffcabb3cc8191979390df665d89e9

## 物理问题

2026-12-12 研究稿。p 是总 Pauli 错误率。考察一个可以完全分析的真实无辅助编码族，输入在一个重量 k 的 Pauli 字 P 上有可调偏置 t。取 k 个活跃位置，其余若有则用完全混合态。用 bit 给出单位速率，用 nat 计算下面的熵亏。

```math
\rho_{k,t}=2^{-k}(I+tP),\quad 0\le t\le1,\quad
G_1(p)=\sup_{k,t}\left[\frac1k I_c(\rho_{k,t},N_p^{\otimes k})-R_h(p)\right].
```

令 q=p/3，η=1−4q，ν=2√((1−p)q)+2q，ℓ=ln[(1−p)/q]。在 0≤p≤1/4 内定义 p× 为以下方程的唯一根

```math
\boxed{\ \nu=\eta^2,\qquad p_\times=0.1838417503149804\ldots\ } .
```

左边严格增加而右边严格下降。下面证明 G₁ 在根及其左侧恒为零，在右侧严格为正。对全体无辅助编码，这只给出首次超过 hashing 的位置至多为 p×。高噪声的正容量阈值是另一个问题。

## 1　校验带来的两种熵亏

```math
\lambda(t)=\tfrac12[(1+t)\ln(1+t)+(1-t)\ln(1-t)].
```

Bob 输出是将 t 换成 ηᵏt，所以 Bob 的熵亏为 D_B=λ(ηᵏt)。环境的基准对角分布是 Pauli 错误字概率 wₑ。实际输出按无序对 {e,e+P} 分块，矩阵对角为 a=wₑ 和 b=wₑ₊ₚ，非对角模为 t√(ab)。置 d=(a−b)/(a+b) 后，对环境熵亏的贡献为

```math
(a+b)\left[\lambda\!\left(\sqrt{d^2+(1-d^2)t^2}\right)-\lambda(d)\right].
```

总增益为 (D_E−D_B)/(k ln 2)。利用 λ(t)=Σₘ₌₁^∞ t²ᵐ/[2m(2m−1)]，每个环境块是 z=t² 的非负系数幂级数，常数项为零。故 D_E(t)≤t²D_E(1)。当 t=1 时，每个环境块秩一，熵亏恰为不知道一对错误中的哪一个发生所需的条件熵。

在每个位置把概率改成与 √(wₑwₑ₊ₚ) 成正比，归一化常数为 ν。两个非零对数似然比分别为 ±ℓ，另外两种给零。于是有以下精确随机游走表达

```math
\begin{aligned}
\sigma^2&=2\sqrt{(1-p)q}/\nu,\quad
\Pr(X_i=\pm1)=\sigma^2/2,\quad\Pr(X_i=0)=1-\sigma^2,\\
S_k&=\sum_{i=1}^kX_i,\quad K(j)=\cosh x\,\ln(1+e^{-2x})+x e^{-x},\quad x=|j|\ell/2,\\
D_E(1)&=\nu^k\mathbb E K(S_k).
\end{aligned}
```

逐对代入即可验证。K 是偶函数，随 |j| 递减。例如对 x 的导数为 sinh(x)ln(1+e⁻²ˣ)−xe⁻ˣ，利用 1−e⁻²ˣ≤2x 即可。它按 O((1+|j|)exp(−ℓ|j|/2)) 衰减。

## 2　精确开启点

固定输入时 D_E−D_B 随 p 在这里单调不减。增加噪声等于在 Bob 上再接一个信道，原环境可从复合环境取偏迹恢复。两边的参照输出也按同一映射变化，由数据处理得结论。因此左侧只需在 p× 检验。

在 p×，σ²<0.8，且大于 0.78。两步分布从中心到外侧依次为 (1−σ²)²+σ⁴/2、σ²(1−σ²)、σ⁴/4，是对称单峰分布。它与 K 的卷积最大值在 0，可将两个非负对称递减序列均拆成中心区间的指示函数之和来证明。故对 k≥2，

```math
\mathbb E K(S_k)\le\mathbb E K(S_2)<0.486<1/2,\quad D_E(t)<\eta^{2k}t^2/2\le D_B(t)\quad(t>0).
```

k=1 时 D_E(t) 的 z 一次项为 a₁=q+(1−p)qℓ/(1−p−q)。因其余系数非负，

```math
D_E(t)\le a_1z+[D_E(1)-a_1]z^2,\qquad D_B(t)\ge\eta^2z/2+\eta^4z^2/12 .
```

在根处 a₁<0.234、D_E(1)<0.308，而 η²/2>0.284，η²/2+η⁴/12>0.311。消去 z 后检查两端即可。这些宽松截断可用 0.18384175<p×<0.18384176 将初等式做区间代入，K 只需 j=0,1,2。ln 可用其正变量的 2atanh 级数并加几何尾。

右侧只需取 t=1。下节给出 E K(Sₖ)∼C/√k，因此 ν>η² 时任意充分大的 k 都有正增益。由此也说明 p× 对**任意偏置的单条校验**是精确边界。

## 3　开启形状及下一项

以下令 p 从右趋近 p×。引入

```math
g=\ln(\nu/\eta^2)>0,\quad b=-\ln\eta^2,\quad
C=\frac{\sum_{j\in\mathbb Z}K(j)}{\sqrt{2\pi\sigma^2}},\quad
\beta=\frac{1-3\sigma^2}{8\sigma^2}
-\frac{\sum_j j^2K(j)}{2\sigma^2\sum_j K(j)} .
```

傅里叶反演给出

```math
\mathbb E K(S_k)=\frac{C}{\sqrt k}\left(1+\frac{\beta}{k}+O(k^{-2})\right).
```

具体地，把 K 的傅里叶级数乘 (1−σ²+σ²cos u)ᵏ 后在 [−π,π] 积分除以 2π。原点外一致指数小。原点处对特征函数取对数，二阶项为 −σ²u²/2，四阶项为 σ²(1−3σ²)u⁴/24。再乘 K 的傅里叶级数至二阶，令 u=y/√k 并取高斯矩即可。由于 σ² 一致远离 0 与 1，K 的任意固定矩一致可和，余项可用常数倍 k⁻² 乘高斯及固定多项式控制积分。

越靠近开启点，任何正增益的 k 都趋于无穷。这是因为上节每个固定 k 在消去 t² 后还有严格间隙。此时最优偏置恰为 t=1。事实上按 z 的二阶导数，环境只用 Sₖ=0 的项已有 νᵏPr(Sₖ=0)/6 的下界，而 Bob 的二阶导至多为 O(η⁴ᵏ)，故差是凸函数，最大值在端点。

定义 N 为 2C exp(gN)=√N 的较大实根。它可以写成 Lambert W 的负分支。定义离散修正函数 Ψ。

```math
N=-\frac{W_{-1}(-8C^2g)}{2g},\qquad
\Psi_b(N)=\max_{m\in\mathbb Z,\,m>N}(m-N)e^{-b(m-N)} .
```

则单校验族的最优单位增益具有如下渐近等价式

```math
\boxed{\displaystyle
G_1(p)\sim\frac{g e^{-bN}}{2N\ln2}\,\Psi_b(N) .}
```

证明。令 F(k)=gk+ln(2C)−(ln k)/2。对大 k，环境熵亏和 Bob 熵亏之比的对数是 F(k)+β/k+O(k⁻²)。F 在 1/(2g) 左侧递减，右侧递增。对充分大的固定 k₀，F 在 k₀ 与 N/2 之间负且一致离零，而从 N/2 到 N 其斜率为 g(1+o(1))。由于 gN→∞，正增益必有 k≥N−o(1)。对 k=N+u 且 u 有界，该比值减一等于 gu+o(g)，一致成立。对 u≥0，F(N+u)≤gu，因此将增益按 g exp(−bN)/N 归一化，远尾至多常数倍 (1+u)exp(−(b−g)u)。取整数最大值即得。Ψ 是有界且离零的周期函数，保留了校验长度只能取整数的事实。

由 Lambert W 展开得到最直观的对数尺度

```math
\lim_{p\downarrow p_\times}\frac{g\ln G_1(p)}{\ln(1/g)}=-\frac{b_\times}{2}.
```

将 β 项代回还能给出可直接用于算例的修正。令 N₂=N−β/(gN−1/2)，把主式中的 N 换成 N₂，前面的 g 换成 g−1/(2N₂)。这是保留对数比的第一次 Newton 修正和局部斜率，不能据此声称全部容量已知。

## 4　从近似到严格证书

下表所有增益均为每次使用的 bit 数。对数列给指定码值的常用对数。最后一列是用整数向下取整证明的严格下界，完全不依赖渐近式。

| p | N | N₂ | 选取 k | 指定码增益的 log₁₀ 近似 | 严格大于 |
| --- | --- | --- | --- | --- | --- |
| 0.188 | 39.76 | 43.33 | 45 | −14.516 | 3 × 10⁻¹⁵ |
| 0.185 | 275.06 | 276.33 | 278 | −73.004 | 9.9 × 10⁻⁷⁴ |
| 0.184 | 3240.69 | 3241.38 | 3243 | −799.393 | 4 × 10⁻⁸⁰⁰ |

**复算原理。** 令总分母 d=3000，错误概率写成 (a,p₀,p₀,p₀)/d，η=e/d。直接递推 D_E/η²ᵏ 所需的非归一化游走。原地系数为 2p₀d/e²，左右步系数为 d√(ap₀)/e²。只保留 |j|<420、末端求和只取 |j|≤36。所有项非负，删项得到下界。置 θ=√(p₀/a)，K(j) 在 j>0 时写为

```math
K(j)=\frac{1+\theta^{2j}}{2\theta^j}\ln(1+\theta^{2j})+\frac{j\ell}2\theta^j.
```

分子一律向下取整，分母向上取整。对 ln 用正的 2atanh 级数部分和。Bob 端用 λ(x)/x²≤1/[2(1−x²)]。用 ln 2<0.693148 转成 bit，余下只需整数比较。下列脚本已实际运行，三项均通过。

## 程序一　严格下界，Node.js 与 BigInt

```javascript
const S=10n**30n
const sqrtlow=x=>{
 let l=0n,h=3000n*S
 while(h-l>1n){let m=(l+h)/2n;if(m*m<=x) l=m;else h=m}
 return l
}
function loglow(a,b){
 let t=(a-b)*S/(a+b),x=t,z=0n
 for(let i=1n;i<801n;i+=2n){z+=2n*x/i;x=x*t*t/(S*S)}
 return z
}
function proof(p0,n,ten,coef){
 let p=BigInt(p0),d=3000n,a=d-3n*p,e=d-4n*p
 let t=sqrtlow(a*p*S*S),u=2n*p*d*S/(e*e),w=t*d/(e*e)
 let len=420,P=Array(len+1).fill(0n);P[0]=S
 for(let k=0;k<n;k++){
  let H=Array(len+1).fill(0n)
  H[0]=(u*P[0]+2n*w*P[1])/S
  for(let i=1;i<len;i++)H[i]=(u*P[i]+w*(P[i-1]+P[i+1]))/S
  P=H
 }
 let ell=loglow(a,p),ln2=loglow(2n,1n),total=P[0]*ln2/S
 let r=sqrtlow(p*S*S/a),lo=S,hi=S
 for(let j=1n;j<=36n;j++){
   lo=lo*r/S; hi=(hi*(r+1n)+S-1n)/S
   let y=lo*lo/S,ad=y*S/(2n*S+y),term=ad,Q=0n
   for(let i=1n;i<15n;i+=2n){Q+=2n*term/i;term=term*ad*ad/(S*S)}
   let kernel=(S+y)*Q/(2n*hi)+j*ell*lo/(2n*S)
   total+=2n*P[j]*kernel/S
 }
 let b=BigInt(n),num=e**(2n*b),den=d**(2n*b)
 let gap=total-S*den/(2n*(den-num))-1n
 if(gap*num*10n**BigInt(ten)<=BigInt(coef)*b*den*(693148n*S/1000000n))
  throw Error("lower bound failed")
 console.log([p0,n,String(gap),coef,ten])
}
proof(188,45,15,3)
proof(185,278,75,99)
proof(184,3243,800,4)
```

## 程序二　临界公式的数值检验

以下浮点程序只用于评估趋势。它在修正根附近枚举 20 个整数，使用有限傅里叶求和并丢弃极小项。first 和 kbest 分别指窗口内第一个正增益长度和窗口内最佳长度。没有在整个整数轴上做数值最优性认证。best、leading、refined 依次为码的增益、主式和修正式的常用对数。

```javascript
function crossing(p){
 const q=p/3,eta=1-4*q,root=Math.sqrt((1-p)*q),nu=2*(root+q)
 const ell=Math.log((1-p)/q),s2=2*root/nu,g=Math.log(nu/(eta*eta)),b=-2*Math.log(eta)
 const K=Array.from({length:61},(_,j)=>{
  const x=j*ell/2
  return Math.cosh(x)*Math.log1p(Math.exp(-2*x))+x*Math.exp(-x)
 })
 const C=(2*K.reduce((x,y)=>x+y)-K[0])/Math.sqrt(2*Math.PI*s2)
 const beta= (1-3*s2)/(8*s2)-K.reduce((x,y,j)=>x+y*j*j,0)/((2*K.reduce((x,y)=>x+y)-K[0])*s2)
 if(g<=0||8*C*C*g>=1/Math.E)return [p,g,C,beta]
 let left=1/(2*g),right=2*left
 const f=k=>g*k+Math.log(2*C)-.5*Math.log(k)
 while(f(right)<0)right*=2
 for(let j=0;j<80;j++){let m=(left+right)/2;if(f(m)<0)left=m;else right=m}
 let N=(left+right)/2
 let N2=N-beta/(N*g-.5)
 const m0=Math.floor(N2)
 const ks=Array.from({length:20},(_,i)=>m0-5+i)
 const M=ks[ks.length-1]+K.length+1
 const es=ks.map(()=>0)
 for(let a=0;a<=M/2;a++){
  const rad=2*Math.PI*a/M,phi=1-s2+s2*Math.cos(rad)
  if(Math.abs(phi)**ks[0]<1e-30)continue
  const z=K.reduce((u,y,j)=>u+(j?2:1)*y*Math.cos(j*rad),0)*(a>0&&a*2<M?2:1)/M
  let term=z*(phi**ks[0])
  for(let j=0;j<ks.length;j++){es[j]+=term;term*=phi}
 }
 let best=-Infinity,kbest,first,lg=0
 const lam=x=>x<1e-4?.5+x*x/12+x**4/30:((1+x)*Math.log1p(x)+(1-x)*Math.log1p(-x))/(2*x*x)
 for(let j=0;j<ks.length;j++){
  const k=ks[j],gap=Math.exp(g*k)*es[j]-lam(eta**k)
  if(gap<=0)continue
  if(!first)first=k
  const value=(Math.log(gap/(k*Math.LN2))-b*k)/Math.LN10
  if(value>best){best=value;kbest=k;lg=Math.log(es[j]*2)+g*k}
 }
 let asym=(x,ga)=> (Math.log(ga/(2*x*Math.LN2))-b*x+Math.log(Math.max(...ks.map(k=>Math.max(0,k-x)*Math.exp(-b*(k-x))))))/Math.LN10
 return {p,g,C,beta,N,N2,first,kbest,best,lg,leading:asym(N,g),refined:asym(N2,g-1/(2*N2))}
}
for(const p of [.188,.187,.186,.185,.184,.1839,.18385,.183842])console.log(crossing(p))
```
