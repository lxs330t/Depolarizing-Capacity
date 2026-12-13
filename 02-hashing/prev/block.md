# 无辅助编码超过 hashing 所需的块长与谱尾

https://chatgpt.com/space/page_d44a69c963ec819191261793fe52f83e

## 命题

2026-12-12 研究稿。考虑总 Pauli 错误率 p 的 qubit 退极化信道。记 nₘᵢₙ(p) 为存在某个 n 位输入，使相干信息严格超过 n 倍 hashing 的最小 n。若不存在，取无穷。本篇推导给出

```math
\liminf_{p\downarrow0}\frac{p^2 n_{\min}(p)}{\ln(1/p)}\ \ge\ \frac{3}{32}.
```

此结论对一般混合态成立。它不能排除在更长的块上存在改进。下文先给有限参数判据，再推导两个必要条件。所有散度用 nat，Rₕ 用 bit。

## 1　从 Bob 到环境的线性映射

```math
q=p/3,\quad w=\operatorname{diag}(1-p,q,q,q),\quad v=4q,\quad\eta=1-v,\quad
\pi=2^{-n}I,\quad \tau=2^{-n}\operatorname{Tr}.
```

令 N 为退极化信道，B、E 为 n 次输出，W=w 的 n 重张量幂。环境的对角分布为 W。因此

```math
(I_c-nR_h)\ln2=D_E-D_B,\qquad D_E=D(E\Vert W),\quad D_B=D(B\Vert\pi).
```

取 0<p<3/4。令 ℳ=NᶜN⁻¹，ℳₙ=ℳ 的 n 重张量幂。E=ℳₙ(B)。ℳ 保迹但通常不正，仅作线性恒等式使用。定义

```math
\begin{aligned}
m&=\eta(1-p)+p-vq,\qquad h=(1-p)v(p+\eta q),\\
g&=(\sqrt{m^2+4h}-m)/2,\qquad K=1+2(g+2vq)/\eta,\quad L=K^n,\\
r&=(2\sqrt{(1-p)q}+2q)/\eta^2,\qquad d=2r/(1+r).
\end{aligned}
```

**负部代价。** 对正矩阵 Y，

```math
\operatorname{Tr}[\pm {\cal M}_n(Y)]_+\le \tfrac12(L\pm 1)\operatorname{Tr}Y.\tag{1}
```

验证时用归一化 Choi 矩阵。令 V 的 ((a,j),b) 元为 √wⱼ(Pⱼ)ᵦₐ，Pⱼ 为四个 Hermitian Pauli。V†V=I，记 Π=VV†。直接代入 N⁻¹ 得

```math
J({\cal M})=\frac{\Pi-v I_2\otimes w}{2\eta}.
```

V 的两列各在 j=0 方向有长度 √(1−p)，其余部分长度 √p，各列的两类分量分别正交。因此分子由两份下列矩阵和四个 −vq 组成

```math
\begin{pmatrix}\eta(1-p)&\sqrt{p(1-p)}\\ \sqrt{p(1-p)}&p-vq\end{pmatrix}.
```

矩阵迹 m、行列式 −h，负本征值为 −g。因此 Choi 迹范数是 K。Pauli 共变性给 |J| 在输出端的偏迹为 KI₂/2，因为偏迹与全体 Pauli 对易。取张量幂后，Choi 正负部分别对应完全正映射，其输出迹为输入迹的 (L±1)/2 倍。对两者之差取正部即得 (1)。

**二次型代价。** 定义 χ(Y)=Tr[(W⁻¹ᐟ⁴YW⁻¹ᐟ⁴)²]。若 r<1，对 Hermitian X 有

```math
\chi({\cal M}_n(X\pi))=\sum_P r^{|P|}|\tau(XP)|^2\le(\tau |X|^{1+r})^{2/(1+r)}.\tag{2}
```

P 遍历 Pauli 字。对环境矩阵元按两侧 Pauli 标签的差分组，重量 j 的逆映射提供 η⁻²ʲ，每个非平凡差分的系数和为 2√((1−p)q)+2q。右侧由 [King，推论 2](https://arxiv.org/pdf/1210.8412) 对 Bloch 乘子 √r 使用 1+r 到 2 的归一化超收缩。

## 2　对真实输出谱截断

以下取 X=2ⁿB、Xₛ=min(X,sI)，s≥1。记 μ=τXₛ，αₛ=1−μ，f(x)=x ln x−x+1，Fₛ=τf(Xₛ)。分部积分得到

```math
D_B=F_s+\alpha_s\ln s+\int_s^\infty\alpha_z\,dz/z.\tag{3}
```

对 Yₛ=ℳₙ(Xₛπ)−μW，因 Tr Yₛ=0，(2) 给

```math
\chi(Y_s)\le(\tau X_s^{1+r})^{2/(1+r)}-\mu^2\le 2r s^d F_s .\tag{4}
```

第二步先比较 x¹⁺ʳ 和 f 的二阶导数，得 τXₛ¹⁺ʳ−μ¹⁺ʳ≤r(1+r)sʳ[Fₛ−f(μ)]。再对外层幂函数在至多 sʳ 的区间用导数上界。

取 h(t)=Tr(tW−E)₊ 若 t≤1，t>1 时取 Tr(E−tW)₊。由 [Frenkel 的积分公式](https://arxiv.org/pdf/2208.12194) 有 D_E=∫h(t)dt/t。还将用到对任意 Hermitian Z 的恒等式

```math
\int_{\mathbb R}\operatorname{Tr}[\operatorname{sgn}(u)Z-|u|W]_+\,du
=\tfrac12\operatorname{Tr}Z\,D\!\ln_W[Z]\le\tfrac12\chi(Z).
```

这可对 W+εZ 的广义相对熵（扣去迹的一次变化）令 t=1+εu 后取二阶系数。最后一步用对数平均大于等于几何平均。

定义 νₛ=Tr[−ℳₙ((X−Xₛ)π)]₊。这是截去的大谱部分经线性映射后负部的迹。其正部迹为 αₛ+νₛ。取 a>0、0<b<1、T>1，令 A=exp(a/d)。

在 t≤T 处，分解为 E=W+Z+ℳₙ((X−X_A)π)，其中 Z=Y_A−α_AW。对 t<1，h(t)/t 单调递增，故其积分至多为 h 积分的两倍。对 t>1 则只需对 Z 部分用 1/t≤1，对尾项保留 ln T。由于 χ(Z)=χ(Y_A)+α_A² 且 α_A²≤α_A，得到

```math
\int_0^T h(t)\frac{dt}t
\le 2r e^a F_A+(1+\ln T)\alpha_A+(2+\ln T)\nu_A .\tag{5}
```

在 t>T 处取 s=A(t/T)ᵇᐟᵈ。对任意效应 P，Cauchy 不等式给 Tr PYₛ≤√(χ(Yₛ)Tr PW)，这里用 Tr(P√W P√W)≤Tr PW。对 Tr PW 优化得到

```math
h(t)\le\frac{2r e^a(t/T)^bD_B}{4(t-1)}+\alpha_s+\nu_s .
```

因 (t−1)⁻¹≤T/[t(T−1)]，积分 ∫ₜ^∞(x/T)ᵇdx/[x(x−1)] 在 t=T 时至多为 1/[(T−1)(1−b)]，故

```math
\int_T^\infty h(t)\frac{dt}t\le
\frac{2re^a D_B}{4(T-1)(1-b)}+\frac db\int_A^\infty(\alpha_s+\nu_s)\,\frac{ds}s.\tag{6}
```

## 3　有限判据与块长

由 (1) 有 νₛ≤(L−1)αₛ/2。代入 (5)、(6)，再按 (3) 的三项分别对齐，得到 D_E≤ΛD_B，其中

```math
\begin{aligned}
\Lambda={}&\max\left\{2re^a,\left[L+\tfrac12(L+1)\ln T\right]\frac da,\frac{(L+1)d}{2b}\right\}\\
&+\frac{2re^a}{4(T-1)(1-b)} .
\end{aligned}
```

若 Λ<1，唯有 B=π 才可能取等，而 N 可逆。这就给出了全体输入中完全混合态唯一最优的充分条件。以下为本轮复算实例，每行涵盖该 n 及更小块长。

| p | n | a | b | T | Λ 的向上界 |
| --- | --- | --- | --- | --- | --- |
| 0.020 | 20 | 0.85 | 0.37 | 3.6 | 0.99624 |
| 0.015 | 350 | 1.02 | 0.40 | 3.8 | 0.99754 |
| 0.010 | 1,600 | 1.23 | 0.45 | 3.7 | 0.99823 |
| 0.005 | 11,000 | 1.63 | 0.51 | 4.7 | 0.99800 |
| 0.001 | 500,000 | 2.47 | 0.66 | 6.5 | 0.99886 |
| 0.0001 | 75,000,000 | 3.46 | 0.81 | 10 | 0.89673 |

复算可全用有理数。用 (1−p)v(p+q)/m 代替 g 作上界，以 exp(n(K−1)) 代替 L。下方脚本对 r 中平方根按 10⁴⁰ 放大并向上取整。exp(x) 的自变量均在 [0,5]，取初值 2，对 j 从 48 降至 1 用 1+x·当前值/j 更新，即为上界，因 48 阶及之后相邻项比不超过 5/49。对 ln T 令 z=(T−1)/(T+1)，取初值 1/(1−z²)，从 j=120 降至 0 用 1/(2j+1)+z²·当前值 更新，最后乘 2z 即得上界。

渐近时 K=1+16p²/3+O(p³)，r∼2√(p/3)，d∼4√(p/3)。若 n≤(3/32−ε)ln(1/p)/p²，则 Ld→0。固定 a=1、b=1/2、T=2 即有 Λ→0，证明篇首结论。

## 4　去掉最坏情形常数后还剩什么

直接对 (5)、(6) 取 T=2，b=1−1/√ln(1/r)，让 a 在 [(1−ε)ln(1/r),(1−ε/2)ln(1/r)] 均匀分布，0<ε<1 固定。则带有 reᵃ 的项合计为 o(D_B)。对 a 平均，α_A 和 ν_A 的系数相对于对应尾积分多出 O(d/ln(1/r))。再用 (3) 吸收 α 的全部贡献，可见沿任何严格超过 hashing 的输入序列都必须满足

```math
d\int_{\exp[(1-\epsilon)\ln(1/r)/d]}^\infty\nu_s\,\frac{ds}s\ge(1-o(1))D_B .
```

特别地，若最大本征值达不到积分下限，积分恒零。先固定 ε 再令其趋零，得

```math
\ln\|2^n B\|_\infty\ \ge\ \left(\frac{\sqrt3}{8}-o(1)\right)\frac{\ln(1/p)}{\sqrt p}.
```

这里给出了一个直接面向真实输入的尾界目标。只要能用 D_B 给出严格小于 1 的归一化 ν 尾积分上界，即可排除极低噪声下的一般编码正增益。ℳ 并非物理信道，ν 也并非纠缠负性。它测量把 Bob 的大本征值部分单独送入这个逆向线性映射所产生的非正性。

## 附录　用原生 BigInt 复核六行上界

表中参数依次按 10⁴、1、100、100、10、10⁵ 放大存储。输出每一行的 Λ 上界乘以 10⁴⁰，若超出表中声明的上限则报错。

```javascript
const D=10n**40n
function up(a,b){ return (a+b-1n)/b }
function sqrtceil(x){let lo=0n,hi=D
  while(lo+1n<hi){let m=(lo+hi)/2n;if(m*m>=x)hi=m;else lo=m}
  return hi
}
function expup(x){
  if(x<0n||x>5n*D)throw Error("exp")
  let y=2n*D
  for(let j=48n;j>0n;j--)y=D+up(x*y,j*D)
  return y
}
function logup(T){
 let z=up((T-D)*D,T+D), z2=up(z*z,D), y=up(D*D,D-z2)
 for(let j=120n;j>=0n;j--)y=up(D,2n*j+1n)+up(z2*y,D)
 return up(2n*z*y,D)
}
let rows=[[200,20,85,37,36,99624],[150,350,102,40,38,99754],[100,1600,123,45,37,99823],[50,11000,163,51,47,99800],[10,500000,247,66,65,99886],[1,75000000,346,81,100,89673]]
for(let row of rows){
 let [k,n,a,b,t,bound]=row.map(BigInt)
 let N=30000n,e=N-4n*k,w=N-3n*k,m=e*w+3n*k*N-4n*k*k
 let r=up((2n*sqrtceil(w*k*D*D/(N*N)+1n)*N+2n*k*D)*N,e*e)
 let d=up(2n*r*D,D+r)
 let K1=up(2n*D*(w*4n*k*4n*k*N+8n*k*k*m),m*N*e)
 let L=expup(n*K1), E=up(2n*r*expup(a*D/100n),D)
 let H=up((2n*D*L+(L+D)*logup(t*D/10n))*d*100n,2n*D*D*a)
 let J=up((L+D)*d*100n,2n*D*b)
 let rest=up(E*1000n,4n*(t-10n)*(100n-b))
 let lambda=[E,H,J].reduce((x,y)=>x>y?x:y)+rest
 if(lambda*100000n>=bound*D)throw Error(row.join())
 console.log(String(lambda))
}
```
