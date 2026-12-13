# 多层构造的显式渐近系数

这份附录使用《多层子空间抽取与强猜想右侧的增益》的 (M2)–(M6)。这里只用该文的递归产生一份粗略的内码，随后重选最后两层并精确控制常数。全部辅助熵及对数按自然底计，最终的容量差按 bit 计。

## 1　结果

沿用 \(q=p/3,\ w=1-p,\ \nu=2\sqrt{wq}+2q,\ \eta=1-4q,\ \ell=\ln(w/q),\ g=\ln(\nu/\eta^2)\)，且 \(p\downarrow p_\times\) 从右侧逼近。令
\[
 \sigma^2=2\sqrt{wq}/\nu,\qquad
 A=\frac{\ell_\times\sigma_\times}{2\sqrt{2\pi}}
 =0.45756122959\ldots,\qquad
 \delta=Q-R_h .
\]
则
\[
 \boxed{\displaystyle
 \limsup_{p\downarrow p_\times}
 \frac{-\sqrt g\,\ln\delta(p)}{\ln(1/g)}
 \le \inf_{s>0}\frac{A\sqrt{s}}{2(1-e^{-s})}
 =0.358493272579\ldots .}\tag{C1}
\]
这里 \(s_*=1.256431208626\ldots\) 是 \(e^s=1+2s\) 的唯一正根。仅对本构造的参数作优化，未证明真实容量具有这个临界系数。

证明分两步。倒数第二层把内码在 \(\nu^{|c|}\) 加权后的重量集中到 \(L=s/g\)，控制倾斜下的典型对数似然和。最后一层在似然比等于 1 的格点附近保留单对收益。这里需要局部概率估计，因为仅有趋零的大偏差概率仍可能远大于目标窗口的质量。

## 2　倒数第二层的目标

对任一二元 Z 移位空间 C，按 (M2) 记 \(S(e)=\sum_{0\ne c\in C}\lambda_c(e)\)，其中 \(\lambda_c=\sqrt{W(e+c)/W(e)}\)，W 为相应块长上的物理错误分布。定义 \(h=\mathbb E_W S\)，J 为对 C 中非零字按 \(\nu^{|c|}/h\) 抽样后的重量。固定任意 \(s>0\)，令 \(L=s/g\)，再取任意固定 \(v>0\)。设 G 为中心正态变量，其标准差为 \(\ell_\times\sigma_\times/2\)，记
\[
 \Psi(v)=\mathbb E\exp(v\max\{G,0\}),\qquad
 \theta=v/\sqrt L .
\]
我们将构造一份物理长 N 的 C，使
\[
 \begin{gathered}
  h\to0,\quad \ln N+\ln(1/h)=o(\sqrt L\ln L),\qquad
  J/L\xrightarrow{\Pr}1,\quad \mathbb EJ/L\to1,\\
  \frac{\mathbb E_W(1+S)^{1+\theta}-1}{h}
  \le\Psi(v)+o(1). 
 \end{gathered}\tag{C2}
\]
其中所有小量都在固定 s、v 后令 g 趋零，C 可以依赖这两者。由于 \(\Psi'(0)=A\)，末层可把平均对数代价压到任意接近 \(A\sqrt L\)。

## 3　重量的浓缩与代价

取 \(B=\ln\ln(1/g)\)。当 g 足够小时，用 (M2)–(M5) 的固定参数递归至第一次 \(L_-\ge1/(gB)\)，以减号下标标记所得各量。由 (M4) 和该递归的几何增长，
\[
 \frac1{gB}\le L_-\le\frac{3(10^6+1)}{gB},\quad
 \ln N_-+\ln(1/h_-)=O(\sqrt{L_-}),\qquad h_-\to0 .
\]
最后一个极限来自递归中 \(h'\le60uH\) 以及前一层的平均重量也发散。取
\[
 t_- = \left\lceil\frac{(1+h_-)L}{h_-L_-}\right\rceil,\quad
 z_-=t_-h_-=\Theta(B),\quad
 D=C_-^{\oplus t_-},\quad H_-=(1+h_-)^{t_-}.
\]
以 \(\nu^{|c|}/H_-\) 在 D 全部字上抽样，包括零字。对应重量 \(J_D\) 的均值为 \(z_- L_-/(1+h_-)=L+O(h_-L_-)\)，方差不超过 \(200z_-L_-^2\)。因此
\[
 \Pr\{|J_D/L-1|>z_-^{-1/4}\}=o(1).
\]
这个窗口称作中间区间。对每个固定 \(r>0\)，(M4) 前的单块指数矩估计在 \(rL_-/L\to0\) 时给出
\[
 \mathbb E e^{rJ_D/L}
 \le \exp\!\left(\frac{z_-}{1+h_-}
 \left[rL_-/L+150(rL_-/L)^2\right]\right)
 \le e^{r+o(1)}.\tag{C3}
\]

对 D 再抽取一个随机核 C，核的余维参数及单字保留率为
\[
 d_- =\left\lceil z_-^2\sqrt{L_-}/\ln2\right\rceil,
 \qquad u_-=2^{-d_-}.
\]
这里多付一次 \(z_-\) 的因子，不影响 (C1)，却足以压掉任意固定 v 所需的重叠项。确实
\[
 -\ln u_-=O(\sqrt L B^{3/2})=o(\sqrt L\ln L),\qquad
 u_- H_-\to0 .
\]
核内落在中间区间的非零质量，其均值为 \((1+o(1))u_-H_-\)，方差因两两独立不超过 \(u_-H_-(3/5)^{L/2}\)，相对方差为 o(1)。区间外非零字的加权质量，即使再乘 \(1+|c|/L+e^{v^2|c|/L}\)，期望仍是 \(o(u_-H_-)\)，这是 (C3) 和 Cauchy 不等式的直接结果。由 Chebyshev 和 Markov，概率趋于 1 时
\[
 h=(1+o(1))u_-H_-,
 \quad J/L\xrightarrow{\Pr}1,\quad \mathbb E J/L\to1,
 \quad \mathbb E[e^{v^2 J/L}\mathbf1_{\text{区间外}}]=o(1).\tag{C4}
\]
这里及下文的“概率趋于 1”可取确定性误差序列，例如将相对方差取四次根、相对期望取平方根。对这样的核，\(N=N_-t_-\) 和 h 满足 (C2) 的长度代价。

## 4　控制似然矩的首项

记 \(R(x)=(1+x)^{1+\theta}-1\)，取 g 充分小使 \(0<\theta\le1\)。对非负数列，
\[
 0\le R\left(\sum_i x_i\right)-\sum_i R(x_i)
 \le(1+\theta)\sum_i x_i\left(\sum_{j\ne i}x_j\right)^\theta .
\]
把各项依次加入，用 \(R'\) 单调以及 \((a+b)^\theta-a^\theta\le b^\theta\) 积分即可。应用于抽核后的 S，给定一个非零字已保留，其他每个非零字仍以概率 \(u_-\) 保留。用凹性得到
\[
 \mathbb E_F\mathbb E_W\left[R(S)-\sum_{0\ne c\in C}R(\lambda_c)\right]
 \le(1+\theta)u_-^{1+\theta}\mathbb E_W S_D^{1+\theta}
 \le2u_-^{1+\theta}e^{102z_-}=o(u_-H_-).\tag{C5}
\]
第二步如 (M5)，此时 \(\theta\le 0.1/\sqrt{L_-}\)。最后一步因为
\(\theta d_-\ln2\ge v z_-^2\sqrt{L_-/L}=\Theta(v z_-^{3/2})\)。
因此还可要求 (C5) 左侧的内层期望在同一个已选核上为 \(o(u_-H_-)\)，并保持 (C4)。

对单个重量 j 的字，在 \(W\lambda_c/\nu^j\) 倾斜下，\(Y=\ln\lambda_c\) 分布为 j 步对称游走乘 \(\ell/2\)，单步在 \(\pm1\) 的概率各是 \(\sigma^2/2\)，其余落在 0。于是
\[
 \frac{\mathbb E_W R(\lambda_c)}{\nu^j}
 =\mathbb E_{\rm tilt}\frac{(1+e^Y)^{1+\theta}-1}{e^Y}
 \le4(1+e^{v^2 j/L}).
\]
上界用 \((1+\theta)2^\theta e^{\theta\max(Y,0)}\) 控制被积函数，再用 (M3)。当 \(j/L\to1\) 时，\(Y/\sqrt L\Rightarrow G\)，被积函数依分布收敛至 \(e^{v\max(G,0)}\)。用上述同样控制及 (M3) 的 \(2\theta\) 版本可知二阶矩一致有界，故期望趋于 \(\Psi(v)\)。此结论对中间区间的 j 一致，因为任取其中一列都满足 \(j/L\to1\)。结合 (C4) 的尾部控制，再加 (C5)，即得 (C2)。

## 5　末层的参数和 Bob 项

现在固定 \(\epsilon>0\)，并取充分小但固定的 \(v>0\)，使
\(\Psi(v)\le1+(A+\epsilon/2)v\)，使用该 v 对应的 (C2)。令
\[
 \beta=\frac{1/2+\epsilon}{1-e^{-s}},\quad
 t=\lceil\beta\ln L/h\rceil,\quad z=th=\beta\ln L+o(1),
 \quad H=(1+h)^t,\quad
 d=\left\lceil(A+3\epsilon)z\sqrt L/\ln 2\right\rceil,\quad u=2^{-d}.
\]
对 \(C^{\oplus t}\) 再抽独立随机核 \(C'\)，最后输入为 \(C'\) 的 Z 稳定子码完全混合态，块长 \(M=Nt\)。由于 \(gL=s\)，(C2) 给出 \(\mathbb E e^{-gJ}\to e^{-s}\)。由 (M6)，
\[
 \frac{\mathbb E_F D_B}{uH}
 \le \left(\frac{1+h\mathbb E e^{-gJ}}{1+h}\right)^t
 \le e^{-(1-e^{-s}+o(1))z}
 =L^{-1/2-\epsilon+o(1)}
 =o\big((Lz)^{-1/2}\big).\tag{C6}
\]

## 6　环境的局部概率估计

在 \(C^{\oplus t}\) 上，定义联合倾斜分布
\[
 \Pr_*(e,c)=\frac{W(e)\lambda_c(e)}{H},
 \qquad c\in C^{\oplus t}.
\]
它包括零字并在 t 组间独立。第 i 组置
\[
 V_i=(2/\ell)\ln\lambda_{c_i}(e_i)\in\mathbb Z,\qquad
 Y_i=\ln(1+S(e_i)),\qquad V=\sum_i V_i,\quad Y=\sum_iY_i.
\]
这里 S 对每个单组 C 计算。条件于全部字的重量和为 j，V 就是 j 步整数游走。存在统一正常数 \(c_0,C_0\)，使游走 \(T_j\) 满足
\[
 \frac{c_0}{\sqrt{1+j}}\le \Pr(T_j=0),
 \qquad \sup_a\Pr(T_j=a)\le\frac{C_0}{\sqrt{1+j}} .\tag{C7}
\]
下界由二项分布的非零步数取偶数以及中央二项系数得到。上界用傅里叶反演和
\( |1-\sigma^2+\sigma^2\cos x|\le e^{-c x^2}\)
在 \([-\pi,\pi]\) 的一致成立性，因 \(\sigma^2\) 始终处于 (0,1) 的紧子区间。
总重量的均值是 \(z\mathbb EJ/(1+h)=(1+o(1))zL\)，故 Jensen 或 Markov 与 (C7) 给
\[
 \Pr_*(V=0)\ge c_1/\sqrt{zL}.
\]
全零字概率为 \(H^{-1}=L^{-\beta+o(1)}=o((zL)^{-1/2})\)。

还须说明在该窗口上 Y 过大的事件可忽略。由 (C2) 及 v 的选择，
\[
 \mathbb E_*e^{\theta Y_i}=\frac{\mathbb E_W(1+S)^{1+\theta}}{1+h}
 \le \exp((A+\epsilon)vh).
\]
取固定整数 \(r\ge2\)，使 \(\beta(1-1/r)>1/2\)。将 t 个组均分为 r 块，大小至多差 1。若 \(Y>(A+2\epsilon)z\sqrt L\)，至少一块 I 的 Y 和大于
\((A+2\epsilon)|I|h\sqrt L\)。对固定 I 记此事件为 \(E_I\)。由指数 Markov，
\[
 \Pr_*(E_I)\le e^{-\epsilon v |I|h}\le e^{-\epsilon v z/(2r)}.
\]
在补块 \(I^c\) 中，任一组出现重量至少 \(L/2\) 的字的概率为 \((1+o(1))h\)，由 (C2) 得到。因此补块没有这种字的概率至多
\[
 \exp[-(1-1/r+o(1))z]=o((Lz)^{-1/2}).
\]
若至少出现一个这样的字，补块的总重量至少 \(L/2\)，由 (C7) 补块位移和的最大点概率至多 \(O(1/\sqrt L)\)。补块与 I 独立，故
\[
 \Pr_*(E_I,V=0)\le
 O(L^{-1/2})e^{-\epsilon v z/(2r)}+o((Lz)^{-1/2})
 =o((Lz)^{-1/2}).
\]
对固定 r 求和后，
\[
 \Pr_*\{c\ne0,\ V=0,\ Y\le(A+2\epsilon)z\sqrt L\}
 \ge c_2/\sqrt{zL}.\tag{C8}
\]
这个分块步骤保留了窗口宽度所给的 \(L^{-1/2}\)。若只对全局重叠损失直接用一次 Markov，上述常数一般无法得到。

## 7　用局部事件恢复相干信息

对全部非零字按任意顺序加入 \(\lambda_c^2\)。当 c 被保留时，若更早保留字的平方似然和为 y，该项的增量有下界
\[
 \ln\left(1+\frac{\lambda_c^2}{1+y}\right)
 \ge \frac{\ln(1+\lambda_c^2)}{1+y}
 \ge \ln(1+\lambda_c^2)\left(1-\frac12\sum_{r<c,\,r\in C'}\lambda_r\right).
\]
用到对数凹性及 \(y/(1+y)\le\sqrt y/2\)。条件于 c 被保留，其余非零字各自保留概率为 u。增量非负，故对 (M6) 取期望可得
\[
 \mathbb E_F D_E
 \ge u\sum_{c\ne0}\mathbb E_W\!\left[\ln(1+\lambda_c^2)
 \,[1-u e^{Y}/2]_+\right] .
\]
上式在每一项中对整项乘积取 W 均值，且 \(e^Y=\sum_{r\in C^{\oplus t}}\lambda_r\)。切换到联合倾斜分布并保留 (C8) 的事件，因 \(V=0\) 则 \(\lambda_c=1\)，且 \(u e^Y\le e^{-\epsilon z\sqrt L}\)，故
\[
 \mathbb E_F D_E\ge c_3 uH/\sqrt{zL}.
\]
与 (C6) 合并，存在实体核给出
\[
 \delta(p)\ge c_4\frac{uH}{Nt\sqrt{zL}} .
\]
常数吸收 nat 到 bit 的换算。用 \(\ln(Nt)=o(\sqrt L\ln L)\) 以及 \(L=s/g\)，得到
\[
 \limsup_{p\downarrow p_\times}
 \frac{-\sqrt g\ln\delta(p)}{\ln(1/g)}
 \le(A+3\epsilon)\frac{(1/2+\epsilon)\sqrt s}{1-e^{-s}} .
\]
极限顺序是先固定 s 和 \(\epsilon\)，再选固定 v 和 r，最后才令 g 趋零。所得不等式对每个 \(\epsilon>0\) 都成立，故可令 \(\epsilon\downarrow0\) 再对 s 取下确界，证明 (C1)。

## 8　参数的物理解释

内码的典型配对重量约为 \(s/g\)。一个配对在 Bob 端相对于环境端衰减 \(e^{-s}\)，而其对数似然差在几何平均倾斜下的正部均值为 \(A\sqrt{s/g}\)。末层需要约 \(\ln(1/g)/[2(1-e^{-s})]\) 个这样的配对，才能抵消单对事件的中心窗口损失。平衡两项就给出 \(e^s=1+2s\)。这是该分层机制内一个可以明确优化的尺度，不限定其他结构的编码。
