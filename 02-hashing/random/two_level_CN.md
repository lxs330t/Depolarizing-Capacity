# 用内层长校验和外层随机矩阵改写临界律

以下为 2026-12-13 独立推导。全部构造只使用二元 Z 型稳定子，所有辅助概率测度仅用于计算。记 Q 为无辅助量子容量，δ=Q−Rₕ 为每次使用按 bit 计的超额。计算熵与相对熵用 nat。取

\[
q=p/3,\quad w=1-p,\quad \eta=1-4q,\quad
\nu=2\sqrt{wq}+2q,\quad
\ell=\ln(w/q),\quad \sigma^2=2\sqrt{wq}/\nu .
\]

设 \(p_\times\) 为 \(\nu=\eta^2\) 在 (0,1/4) 里的根。以下从右逼近该根，定义

\[
g=\ln(\nu/\eta^2),\qquad X=\frac{\ln(1/g)}g .
\]

## 1　结论

设 \(a=\ell_\times\sigma_\times/(2\sqrt{2\pi})\)，\(b_0=-\ln\nu_\times\)。下文构造给出

\[
\boxed{\displaystyle
\liminf_{p\downarrow p_\times}
\frac{\ln\delta(p)}{X^{2/3}}
\ \ge - 3b_0\left(\frac a{4b_0}\right)^{2/3}
=-0.58352879\ldots .}
\tag{A}
\]

特别地，由 δ 有界立刻得到

\[
\boxed{\displaystyle
\lim_{p\downarrow p_\times}\frac{g\ln\delta(p)}{\ln(1/g)}=0.}
\]

这排除了在该尺度上的每个正临界系数，包括上轮所猜的 0.13302850… 。式 (A) 是单向界，仍允许实际开启更早或临界增益更大。第 6 节另给出有限点的整数证书

\[
\boxed{\displaystyle Q(0.184)>R_h(0.184)+10^{-108}.}
\tag{B}
\]

(B) 用的物理长度极大，属于存在性结果。海量块长被对称的概率计算消去，整数复算只需数秒。

## 2　两层模型与一个通用公式

将 kn 个 qubit 分成 n 组，每组 k 个。内层仅指定移位 P=Z 的 k 重张量积。外层取 m×n 独立均匀二元矩阵 H，把每行的 1 换成 P，0 换成恒等算符。只固定最后所得 m 条校验的共同 +1 子空间，输入取其完全混合态。绝不能先把 n 个内层校验各自固定。记

\[
d=n-m,\quad U=2^m,\quad
h=\nu^k,\quad b=\eta^{2k},\quad
A=(1+h)/2,\quad B=(1+b)/2 .
\]

每个内层错误字 e 的概率记 W(e)，n 组则记 \(W^n(e)\)。设 \(P(z)\) 是按二元字 z 施加内层移位。F 的每个分量为相应一组 X 或 Y 错误总数的奇偶性，独立地以 \((1-\eta^k)/2\) 为 1。定义

\[
\begin{aligned}
T_E(H)&=\mathbb E_{e\sim W^n}\ln(1+\sum_{s\ne0}x_s),\quad
x_s=\frac{W^n(e+P(sH))}{W^n(e)},\\
T_B(H)&=m\ln2-H_{\rm nat}(HF),\\
(I_c-knR_h)\ln2&=T_E(H)-T_B(H).
\end{aligned}
\tag{1}
\]

这里 s 遍历 m 位二元字，F 视为列向量。Bob 端不同综合征的码空间正交，环境端在每个校验陪集的矩阵秩一，因此秩为 r 的 H 在两式都多计了 \((m-r)\ln2\)，相减恰好抵消。

对固定非零 s，每一组的 z=(sH)ᵢ 都独立均匀。在每组上用如下概率测度倾斜

\[
\mathbb P_*(e,z)=\frac{\sqrt{W(e)W(e+zP)}}{1+h},\qquad
Y(e)=\tfrac12\ln\frac{W(e+P)}{W(e)}.
\]

z=1 时称这组激活，概率 h/(1+h)。条件于激活，Y 与 \(\ell S_k/2\) 同分布，Sₖ 是 k 步独立对称整数游走，步长 ±1 各有概率 σ²/2，步长 0 概率 1−σ²。条件于未激活，e 仍服从 W。令

\[
L=\sum z_iY_i=\tfrac12\ln x_s,
\quad K(x)=\cosh x\,\ln(1+e^{-2|x|})+|x|e^{-|x|}.
\]

单对项的均值是 \(A^n\mathbb E_* K(L)\)，由倾斜后 L 的对称性和配对交换直接得到。

为计入重叠，按任意顺序逐项加入似然比。相对于直接求和，每项损失至多为

\[
\min\big\{\sqrt{x_s},\sum_{r<s}\sqrt{x_r}\big\}.
\]

这是因为损失分别不超过 ln(1+xₛ) 和先前项之和加一后的对数，再用 ln(1+x)≤√x。给定 e 和 sH，其他每个非零 rH 仍边缘均匀。对 0<θ≤1，利用 min 的凹性和 min(1,x)≤xᶿ，得到

\[
\begin{aligned}
\mathbb E_H T_E&\ge(U-1)A^n[\mathbb E_*K(L)-U^\theta M_\theta^n],\\
M_\theta&=\mathbb E_*\left(\frac{1+e^Y}{2e^{zY}}\right)^\theta
=\frac{2^{-\theta}}{1+h}\mathbb E_{e\sim W}(1+e^Y)^{1+\theta}.
\end{aligned}
\tag{2}
\]

最后一个等式用 e 在移位下的置换，\(\mathbb E_W[(1+e^Y)^\theta e^{(1-\theta)Y}]=\mathbb E_W[(1+e^Y)^\theta e^Y]\)。Bob 只需碰撞界。令 y 独立均匀 m 位，\(Z=U\Pr(HF=y\mid H,y)-1\)，其中概率对 F 取。由二元随机矩阵的两两独立性，

\[
\mathbb E_H T_B\le \mathbb E Z^2=(U-1)B^n.
\tag{3}
\]

取平均得到过下界的某个实体编码。(1) 到 (3) 对所有有限参数都成立。

## 3　为什么内层重量可以改变指数

在激活条件下以 \(\mathbb E_*^+\) 表示均值，则

\[
M_\theta=2^{-\theta}\frac{1+hJ_k(\theta)}{1+h},\qquad
J_k(\theta)=\mathbb E_*^+\frac{(1+e^Y)^{1+\theta}-1}{e^Y}.
\]

令 k→∞、p→p×、\(\theta=t/\sqrt{k}\) 且 t>0 固定。中心极限定理给出 \(Y/\sqrt{k}\Rightarrow G\)，其中 G 是均值零、标准差 \(\ell_\times\sigma_\times/2\) 的正态变量。故

\[
J_k(t/\sqrt{k})\to J(t)=\mathbb E e^{t\max(G,0)},\qquad J'(0)=a .
\tag{4}
\]

严格地，若 \(Y/\sqrt k\to u\) 且 u>0，被积函数趋于 \(e^{tu}\)。若 u<0，趋于 1。其上界为 \((1+\theta)2^\theta e^{t\max(Y,0)/\sqrt{k}}\)，由独立有界增量的次高斯尾知二阶矩一致有界。这足以交换极限。

这一步揭示重叠代价的机制。一个激活组在平方根似然倾斜下只带来 \(O(\sqrt{k})\) 规模的对数差，两个指数的分裂却是 kg。用 n 个独立组，典型激活数为 \(nh/(1+h)\)。因物理长度也要从总增益中除掉，\(-\ln h\) 最终进入速率代价。

## 4　优化与渐近证明

固定 x>0，ε>0，取 k 为渐近于 \(xX^{2/3}\) 的偶数，取 n 为使

\[
z_0=nh\sim(1/2+\epsilon)X/k
\]

的取整序列，令

\[
d=\left\lceil\frac{(a+\epsilon)\sqrt{k}z_0}{\ln2}\right\rceil,\qquad m=n-d .
\]

则 \(kg\to0,z_0\to\infty\)，并且 m 为正。由 (4) 取充分小而固定的 t>0，有 \(J_k(t/\sqrt k)\le1+(a+\epsilon/2)t\)。所以

\[
\ln(U^\theta M_\theta^n)\le -\theta d\ln2+nh(J_k-1)\le-\epsilon t z_0/2 .
\tag{5}
\]

为下界单对项，记 J 为激活组数。\(2L/\ell\) 条件于 J 时是 kJ 步游走。无条件特征函数为

\[
\left[\frac{1+h(1-\sigma^2+\sigma^2\cos u)^k}{1+h}\right]^n.
\]

因为 k 偶数，此函数非负，在 \(|u|\le 1/\sqrt{k z_0}\) 时至少为 \(1-nhk\sigma^2u^2/2\ge1/2\)。用傅里叶反演并保留 L=0，

\[
\mathbb E_*K(L)\ge\frac{\ln2}{2\pi\sqrt{kz_0}} .
\tag{6}
\]

另一方面，

\[
n\ln\frac AB=n\ln\frac{1+h}{1+he^{-kg}}
\sim z_0kg\sim(1/2+\epsilon)\ln(1/g).
\]

因此 \((B/A)^n=o((kz_0)^{-1/2})\)，(5) 的重叠损失也满足同样的界。联立 (1) 至 (3) 及 (6)，对充分小的 g>0 有

\[
\delta(p)\ge\frac{(U-1)A^n}{4\pi nk\sqrt{kz_0}}.
\]

取对数并用 \(\ln n= -k\ln\nu+\ln z_0\) 及 \(n\ln(1+h)=O(z_0)\)，得

\[
\liminf \frac{\ln\delta}{X^{2/3}}\ge
-b_0 x-\frac{(a+\epsilon)(1/2+\epsilon)}{\sqrt x}.
\]

先令 ε→0，再取 \(x=(a/(4b_0))^{2/3}\)，即得 (A)。本证明从未交换 k 固定与 k 随 p 发散的极限。

## 5　有限证书用的重叠损失改进

固定 e 和 sH，设 \(y_s=\sum_{r<s}x_r\)。第 s 项本身贡献

\[
\ln(1+x_s/(1+y_s))\ge
\frac{\ln(1+x_s)}{1+y_s}\ge
\ln(1+x_s)\left(1-\tfrac12\sum_{r<s}\sqrt{x_r}\right).
\]

第一步用对数凹性，第二步用 \(y/(1+y)\le\sqrt{y}/2\)。取条件均值再与零取最大，带入前述倾斜测度。由于 \((1-v)_+\ge1-\sqrt{v}\)，每个 s 的均值除以 \(A^n\) 后至少为

\[
\mathbb E_* e^{-L}\ln(1+e^{2L})
\left[1-2^{-(d+1)/2}\prod_{i=1}^n\sqrt{1+e^{Y_i}}\right] .
\tag{7}
\]

这里严格的读法是对乘积整体取期望。可以在任意给定 e,sH 的事件上把整个被积函数换成零，因为原始逐项增量始终非负。上式使用的系数来自 \(\tfrac12 U2^{-n}=2^{-d-1}\)。

写 \(\lambda=\ell/2\)，\(p_j=\Pr(S_k=j)\)。未激活组给出的乘数均值为

\[
\mathbb E_W\sqrt{1+e^Y}=1+hD,\quad
D=\sum_{j=-k}^{k}\frac{p_j}{1+\sqrt{1+e^{\lambda j}}}.
\]

这是将 \(\sqrt{1+e^Y}-1\) 有理化再改变测度。对 j≥0 定义两个非负序列

\[
f_j=\begin{cases}p_0/2,&j=0,\\p_j,&j>0,\end{cases}
\qquad
v_j=f_j\sqrt{1+e^{-\lambda j}}.
\]

用 \(C_t^f(a,b)\) 记 \([u^a v^b](f(u)+f(v))^t\)，多项式由 f 的系数组成。\(C_t^v\) 用序列 v 同样定义。其概率解释为，条件于激活 t 个组，所有正位移之和 a、负位移绝对值之和 b 的联合概率是 \(C_t^f(a,b)\)。额外乘上每个激活组的 \(\sqrt{1+e^{Y_i}}\) 后，该联合权变为 \(e^{\lambda a/2}C_t^v(a,b)\)。零位移拆在两侧各一半只是为了方便卷积计算。

令 \(K_+(x)=e^{-x}\ln(1+e^{2x})\)。对每个 t,a,b 分别取 (7) 的正部下界，未激活组的 \((1+hD)^{n-t}\) 再保守地上界为 \((1+hD)^n\)，得到

\[
\begin{aligned}
\mathbb E_H T_E &\ge(1-2^{-m})2^{-d} E_*,\\
E_*&=\sum_{t,a,b}{n\choose t}h^tK_+(\lambda(a-b))
\left[C_t^f(a,b)-
\frac{(1+hD)^n e^{\lambda a/2}}{2^{(d+1)/2}}C_t^v(a,b)\right]_+ .
\end{aligned}\tag{8}
\]

(8) 的求和区域可任选，删项始终给下界。C 的计算式为

\[
C_t^f(a,b)=\sum_{i=0}^t{t\choose i}[u^a]f(u)^i\,[u^b]f(u)^{t-i}.
\]

Bob 端为保证有限精度，进一步保留四阶矩。对各个二元字 x 记 \(P_x=\Pr(F=x)\) 及 \(Y_x=U{\bf1}_{Hx=y}-1\)，则 \(Z=\sum P_xY_x\)。不同 x 对应增广向量 (x,1)，任意三个相异者线性独立。展开四阶矩时，四个全同的项系数至多 \(U^3\)，两对相同的贡献至多 \(3(\mathbb E Z^2)^2\)。四个相异时只有异或和为零的情形可能贡献，此时系数恰为 U−1，因为给定前三个，第四个由异或决定。四个独立翻转串异或为零的概率是 \([(1+b^2)/2]^n\)，而 \(\sum P_x^4=[(1+6b+b^2)/8]^n\)。故

\[
\frac{\mathbb E Z^4}{\mathbb E Z^2}\le
2^{1-2d}\left(\frac{1+6b+b^2}{1+b}\right)^n+
3\cdot2^{-d}(1+b)^n+
\left(\frac{1+b^2}{1+b}\right)^n=J_B.
\]

对 \(z\ge-1\) 有 \((1+z)\ln(1+z)-z\le(z^2+|z|^3)/2\)，正半轴用 ln(1+z)≤z 积分，负半轴用幂级数。结合 Cauchy 不等式得

\[
\mathbb E_H T_B\le (1-2^{-m})2^{-d} B_*,\qquad
B_*=\tfrac12(1+b)^n(1+\sqrt{J_B}).
\tag{9}
\]

## 6　有理和整数验算

取 \(p=23/125=0.184\)，此时 \(w=306/375, q=23/375,\eta=283/375\)。令

\[
k=120,\qquad n=695556\cdot 10^{25},\quad d=287,
\qquad kn=8.346672\cdot10^{32}.
\]

(8) 中取 \(1\le t\le75,\ 0\le a,b\le172,\ |a-b|\le6\)。独立整数脚本 verify_pair.py 给出 \(E_*>3.59340\times10^{13}\) 和 \(B_*<3.51562\times10^{13}\)。于是对某个实体码，

\[
\delta(0.184)\ge
\frac{(1-2^{-m})2^{-287}(E_*-B_*)}{kn\ln2}
>10^{-108}.
\]

复算时在当前目录运行以下命令

~~~sh
python3 -B verify_pair.py
~~~

脚本用 Python 3.9 以上的标准库。所有正实数按 \(10^{128}\) 放大，正项一律向下舍入，扣除项一律向上舍入，乘方用反复平方法并逐步舍入。开根使用整数平方根，正的对数用 \(2\operatorname{atanh}\) 的正项部分和计算下界。\(K_+(x)\) 在 x≥0 时以 \(e^{-x}[2x+\ln(1+e^{-2x})]\) 计算，负时直接用定义。无需列出矩阵 H，也无需 2 的 n 次幂。脚本最后仅用 \(1-2^{-m}\ge1-2^{-160}\) 与 ln2<0.694 转换速率。

## 7　物理含义与剩余问题

纯单校验的最优长度以 X 增长。普通二元随机校验同时提供许多潜在配对，却保留 X 量级的对数代价。两层构造把激活代价改为平方根尺度，进而压低到 \(X^{2/3}\)。这说明即使是固定方向的对易稳定子，不同层次的稀疏响应仍可改变对数增益的主尺度。该证明没有给出与 (A) 同尺度的上界，也没有宣称 \(p_\times\) 就是所有编码的首次开启点。
