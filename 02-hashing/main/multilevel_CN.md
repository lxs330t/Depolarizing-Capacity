# 多层子空间抽取与强猜想右侧的增益

2026-12-13 独立推导。速率单位为 bit，其余对数和熵取自然底。以下只用真实的 Z 型稳定子输入，不需要外部旁信息。

## 1. 结果与适用域

记
\[
 q=p/3,\quad \eta=1-4q,\quad \nu=2\sqrt{(1-p)q}+2q,\quad
 g=\ln(\nu/\eta^2),\quad \ell=\ln((1-p)/q).
\]
令 \(p_\times\) 为 \(\nu=\eta^2\) 在 \((0,1/4)\) 的根，\(\delta=Q-R_h\)。本篇证明在 \(p\downarrow p_\times\) 的右邻域内，有与 \(p\) 无关的常数 \(C>0\)，使
\[
 \boxed{\displaystyle
 \delta(p)\ \ge\ \exp\!\left[-C\,\frac{\ln(1/g)}{\sqrt g}\right].}\tag{M1}
\]
因此，若真实的开启点确在该根，且存在幂型的对数临界指数
\[
 \zeta=\lim_{g\downarrow0}\frac{\ln[-\ln\delta(p)]}{\ln(1/g)},
\]
则 \(\zeta\le 1/2\)。即使实际开启点更靠左，(M1) 也成立。这里不主张 \(1/2\) 最优。特例中单校验族该指数为 1，前轮单层随机混合只给了 1 这个上界，本轮长校验加随机外层先降到 \(2/3\)。本篇把层数也取为随噪声变化的量。

思路是把内层的一整族校验当作下一层可用的移位集合。每次先取许多份直和，再随机挑出一个子空间。选取时让环境的似然比矩保持有界，让典型校验重量按几何级数增长。每层丢弃的对数质量只与当前典型重量的平方根同阶。所有中间校验都只是对最后一组物理校验的代数描述，不在量子信道上逐层额外施加约束。

## 2. 一组足以向上递推的量

在根的一小段右邻域里固定 \(1/2<\nu<3/5\)、\(0<\ell<\sqrt8\)。对 \(C\le\mathbb F_2^N\) 令 \(W(e)\) 为 Pauli 错误字概率。二元字 \(c\) 在相应位置加 Z，记作 \(e+c\)。设
\[
 \lambda_c(e)=\sqrt{W(e+c)/W(e)},\qquad
 S(e)=\sum_{0\ne c\in C}\lambda_c(e),\qquad
 h=\mathbb E_W S=\sum_{0\ne c\in C}\nu^{|c|}.
\]
对非零字按 \(\nu^{|c|}/h\) 抽样，记其重量为随机变量 \(J\)，\(L=\mathbb EJ\)。固定 \(a=1/10\)。归纳假设是
\[
 0<h\le 1/100,\quad L\ge L_0,\quad
 \mathbb E e^{J/L}\le100,\qquad
 \mathbb E_W S^{1+a/\sqrt L}\le100 h. \tag{M2}
\]
\(L_0\) 是足够大的绝对常数。初始取长度 \(L_0\) 的全 1 字张成的一维校验空间。因为
\[
 \mathbb E_W\lambda_c^{1+\theta}
 =\nu_\theta^{|c|},\qquad
 \nu_\theta=2q+2\sqrt{(1-p)q}\cosh(\theta\ell/2)
 \le\nu e^{\theta^2}, \tag{M3}
\]
初始条件成立。最后一步用 \(\cosh u\le e^{u^2/2}\)。

## 3. 一次控制成本的放大

以下给一组刻意放宽的常数，便于逐项检查。取 \(z_0=10^6\)，\(t=\lceil z_0/h\rceil,\ z=th\in[z_0,z_0+1]\)。记 \(D=C^{\oplus t}\)。用独立均匀随机线性映射 \(F:D\to\mathbb F_2^d\)，取 \(C'=\ker F\)。置
\[
 d=\left\lceil K z\sqrt L/\ln 2\right\rceil,\qquad
 u=2^{-d},\qquad K=10^8,\qquad H=(1+h)^t,\quad \bar h=u(H-1).
\]
任一非零字以概率 \(u\) 保留，不同非零字的指示变量两两独立。若随机核包含正质量，它就是一个合法的非零校验空间，无须另证满秩。

**重量控制。** 直和的所有字按 \(\nu^{|c|}/H\) 取样，重量 \(J_D\) 是 t 个独立随机变量之和。每个变量以 \(h/(1+h)\) 的概率取一份 \(J\)，否则为零。因此
\[
 \mathbb E J_D=\frac{zL}{1+h},\qquad
 \operatorname{Var} J_D\le 200 zL^2.
\]
这里利用 \(x^2\le2e^x\)。由 Chebyshev，区间 \([0.8zL,1.2zL]\) 之外的权重比例小于 \(0.006\)。若只计此区间内的随机保留质量 \(h'_{\rm mid}\)，则
\[
 \mathbb E h'_{\rm mid}\ge0.994\bar h,\qquad
 \operatorname{Var} h'_{\rm mid}\le\bar h(3/5)^{0.8zL}.
\]
由 \(d\ln2\le Kz\sqrt L+\ln2\)，增大最初的 \(L_0\) 可使此方差不超过 \(10^{-6}\bar h^2\)，对以后每层一致。故 \(h'_{\rm mid}\ge0.96\bar h\) 的失败概率小于 \(0.002\)。区间外的非零保留质量 \(h'_{\rm out}\) 的期望不超过 \(0.007\bar h\)，所以 \(h'_{\rm out}\le0.2\bar h\) 的失败概率小于 \(0.035\)。

对 \(0\le s\le 1/2\)，由 \(e^{s x}\le1+s x+s^2 x^2 e^{x/2}/2\) 和 \(x^2e^{-x/2}\le 3\) 可得
\[
 \mathbb E e^{sJ/L}\le1+s+150s^2 .
\]
取 \(s=2/z\)，得到
\[
 \mathbb E e^{2J_D/(zL)}
 \le \exp(2+600/z)<8 .
\]
故
\[
 \mathbb E_F\sum_{0\ne c\in C'}\nu^{|c|}e^{2|c|/(zL)}
 \le8uH\le9\bar h.
\]
由 Markov，该和不超过 \(60\bar h\) 的失败概率不超过 0.15。以上三项均成立时，
\[
 0.96\bar h\le h'\le 60\bar h,\qquad
 \tfrac12 zL\le L'\le 3zL,\qquad
 \mathbb E e^{J'/L'}\le100 .\tag{M4}
\]
下界用区间内权重占比至少 \(0.96/(0.96+0.2)\)，上界用 Jensen。注意 \(H/(H-1)<1.001\)。

**似然矩控制。** 令 \(\theta=a\sqrt{2/(zL)}\)。给定 e 和某个字 c 已保留，其他非零字各自仍以概率 u 保留。用 \((x+y)^\theta\le x^\theta+y^\theta\) 和凹性，
\[
 \mathbb E_F\mathbb E_W(S')^{1+\theta}
 \le u\sum_{0\ne c\in D}\nu_\theta^{|c|}
   +u^{1+\theta}\mathbb E_W S_D^{1+\theta}. \tag{M5}
\]
第一项不超过 \(uH\,\mathbb E e^{2J_D/(zL)}\le9\bar h\)。因 \(1+S_D\) 等于 t 组 \(1+S\) 的乘积，由 (M2) 以及在 1 和 \(1+a/\sqrt L\) 之间作 Hölder 插值，
\[
 \mathbb E(1+S)^{1+\theta}
 \le 1+2h+\mathbb E S^{1+\theta}\le1+102h.
\]
所以第二项除以 \(\bar h\) 至多
\[
 \frac{\exp(102z-aK\sqrt{2z})}{H-1}<1 .
\]
由 Markov，\(\mathbb E_W(S')^{1+\theta}\le80\bar h\) 的失败概率至多 0.125。全部失败概率之和小于 1，固定一份同时通过的核。由 \(L'\ge zL/2\) 和再次插值可知最后一条 (M2) 也成立。由 \(h'\le60uH\) 可知 \(h'\le0.01\)。

这样得到了能够一直往上迭代的非零空间，同时
\[
 \ln(1/h')\le K z\sqrt L+O(1),\qquad N'=tN .
\]
所有绝对常数均与 p、层数无关。初始层 \(L_0\) 例如可取 \(10^{20}\)。这些常数仅为渐近证明服务，有限 p 的实用数值见另附两层证书。

## 4. 何时停止递归

当 \(1/g>L_0\) 时持续应用上述抽取，直至第一次 \(L\ge1/g\)。由 (M4)，最终
\[
 1/g\le L\le 3(z_0+1)/g,\qquad
 \ln(1/h)=O(\sqrt L),\qquad \ln N=O(\sqrt L).
\]
最后两式的常数可依赖起始 \(L_0\)。确实每次 \(\ln t\le\ln(z_0+1)+\ln(1/h)\)，而后一项由上一次的平方根界控制，第一层只有一个有限常数。由于每层 L 至少放大 \(z_0/2\)，平方根之和由末项控制。

再作最后一次直和和抽取。此时把 \(z_0\) 改取为 \(10^5\ln L\)，仍置 \(t=\lceil z_0/h\rceil,\ z=th,\ H=(1+h)^t,\ d=\lceil K z\sqrt L/\ln 2\rceil,\ u=2^{-d}\)。最后这一次只使用期望，无须再检验下一层矩条件。

## 5. 恢复相干信息

对最后得到的核 \(C'\) 取其 Z 校验共同 +1 子空间上的完全混合态。该态是标准物理输入，\(M=Nt\) 位。环境矩阵在校验陪集上秩一，Bob 的本征值仅由翻转串的 syndrome 决定。因此用 nat 计的环境和接收端熵亏满足
\[
 \begin{aligned}
 D_E(C')&=\mathbb E_W\ln\left(1+\sum_{0\ne c\in C'}\lambda_c^2\right),\\
 D_B(C')&\le\sum_{0\ne c\in C'}\eta^{2|c|},\\
 (I_c-MR_h)\ln2&=D_E-D_B .
 \end{aligned}\tag{M6}
\]
第二式可由 \(2^M B=\sum_{c\in C'}\eta^{|c|} Z(c)\) 用 \(\ln x\le x-1\) 直接证明。环境第一式只用真实核里的字，没有依赖随机矩阵满秩的条件。

**Bob 代价。** 在 (M2) 下，\(\mathbb EJ^2\le200 L^2\)。Paley–Zygmund 给 \(\Pr(J\ge L/2)\ge1/800\)。因 \(gL\ge1\)，
\[
 \mathbb E_F D_B
 \le u(1+h\mathbb E e^{-gJ})^t
 \le uH\exp[-c_1 z],\qquad
 c_1=\frac{1-e^{-1/2}}{808}.
\]

**环境的单对贡献。** 对重量 j 的非零字 c，
\[
 \mathbb E_W\ln(1+\lambda_c^2)\ \ge\ c_2\frac{\nu^j}{\sqrt{j+1}}
\]
有统一常数 \(c_2>0\)。证明可只保留 \(\lambda_c=1\) 的事件。在几何平均倾斜下，对数似然差除以 \(\ell\) 是 j 个对称整数步之和，每步 ±1 各有概率 \(\sigma^2/2=\sqrt{(1-p)q}/\nu\)，其余为零。步数中非零步的个数为二项变量，偶数概率 \([1+(1-2\sigma^2)^j]/2\) 在本邻域一致离零。给定偶数步后回到零的概率由中央二项系数下界至少为常数倍 \(1/\sqrt{j+1}\)。在回到零时倾斜与原分布相差因子 \(\nu^j\)，单对得分为 \(\ln2\)。由 \(\mathbb E J_D\le zL\) 和 Markov，所选非零且不超过 \(4zL\) 的字至少占直和总权重的一半。因此逐单对相加、再取随机核均值，至少为
\[
 c_3 u H/\sqrt{zL}.
\]

**配对重叠。** 依次加入 \(\lambda_c^2\)，相对于单对分数之和的逐项损失至多
\(\min\{\lambda_c,\sum_{r\ne0,c\,:\,r\in C'}\lambda_r\}\)。这是因为损失同时受本项的 \(\ln(1+\lambda_c^2)\) 和此前项累计的对数控制，且 \(\ln(1+x^2)\le x\)。给定 c 入选，其余单字以概率 u 入选。用凹性与 \(\min(1,x)\le x^\theta\)，总损失的均值至多
\[
 u^{1+\theta}\mathbb E_W\sum_{0\ne c\in D}
 \lambda_c^{1-\theta}(1+S_D)^\theta
 =u^{1+\theta}\mathbb E_W S_D(1+S_D)^\theta.
\]
等号由逐项换元 \(e\mapsto e+c\) 得到，因为
\(W(e+c)=W(e)\lambda_c(e)^2\)，
\(1+S_D(e+c)=(1+S_D(e))/\lambda_c(e)\)。
取 \(\theta=a/\sqrt L\)，损失至多为
\(u\exp[(102-Ka)z]\)。因 \(z\ge 10^5\ln L\)，此损失和 Bob 代价均为 \(o(uH/\sqrt{zL})\)。故至少存在一份物理输入使
\[
 \delta(p)\ge\frac{c_3 uH}{2 Nt\ln 2\sqrt{zL}}.
\]
利用 \(-\ln u\le K z\sqrt L+\ln2\)，\(\ln(Nt)=O(\sqrt L)\) 得到 (M1)。

## 6. 这个推导修正了什么

先取一个重量 L 的校验，触发有效配对的权重 \(\nu^L\) 很小。直接把 \(\nu^{-L}\) 作为所需长度，物理成本的对数就与 L 同阶。递归方法在低一级先组合出高重量但具有很多不同实现的校验。由 (M4) 的质量估计，下一层只要支付平方根量级的对数成本。最终一步用 \(\ln L\) 个量级的有效配对将 Bob 侧低重量残余压下去。最后的对数因子能否继续去掉，是一个新的问题。

这是一个下界方法。它没有排除在根之前就出现超额的编码，也没有给出全体编码的最优临界律。
