# 对称侧信道辅助容量的匹配下界

2026-12-13，研究推导，尚未外部复核。本篇给出同一平方根指数的可达侧，适用于 \(Q_{\rm ss}\)。**辅助信道没有被消除，故以下下界不适用于无辅助 \(Q\)。**

## 1　来源和命题

[Smith–Smolin–Winter](https://arxiv.org/pdf/quant-ph/0607039) 引理 1、定理 2 给出
\[
 2\ln2\, Q_{\rm ss}=\sup_{\rho_{UFA}}\{ I(U:BF)-I(U:EF)\}.
 \tag{1}
\]
其中 A 为信道输入，B、E 为主信道与互补信道输出，互信息以 nat 计算。本文取经典二元 U 和量子 F。

**来源分界。** [Agentic Information Theory 项目退极化条目](https://www.gokhanmergen.com/agentic-information-theory/problems/quantum-capacity-depolarizing.html) 中 2026-12-12 的未审稿尝试（codex-serial-r1）已提出下文的二比特中点见证、扩大参考空间的二阶扰动和多项式集中思路，得到辅助正性。相关基础见 [Hirche](https://arxiv.org/abs/2610.03706) 和 [Zhu–Wang](https://arxiv.org/abs/2607.24693)。其有限差分逼近没有给出这里需要的统一码率。本文重算上述步骤，直接构造分母受控的有理函数，令系数只指数增长，给出含扰动代价的可达率。没有依赖该未审稿项目的其他命题。

**结论。** 存在绝对常数 \(C,\epsilon_0>0\)，对 \(0<\epsilon=1/4-p<\epsilon_0\)，
\[
 \boxed{\quad Q_{\rm ss}(N_p)\ge e^{-C/\sqrt\epsilon}.\quad} \tag{2}
\]
结合上界稿，\(-\ln Q_{\rm ss}(N_p)=\Theta(\epsilon^{-1/2})\)。这仅确定对数尺度，不声称已知极限常数或前因子。

## 2　一个宽度为平方根量级的中点优势

对正定 W、自伴 D 与 \(0\le s\le1\) 定义
\[
 K_s(W)Y=(1-s)WY+sYW,\qquad f_s(W,D)=\langle D,K_s(W)^{-1}D\rangle.
\]
未归一化熵取 \(-\operatorname{Tr}W\ln W\)，沿 D 的负二阶导等于 \(\int_0^1 f_s\,ds\)。在特征基逐项积分倒数恰得对数的一阶差商，包括重根。中点满足
\[
 f_{1/2}(W,D)=\max_{G=G^\dagger}
 \{2\operatorname{Tr}(DG)-\operatorname{Tr}(WG^2)\}.
\]
由对偶映射的 Schwarz 不等式，这个量对信道收缩。

在参考 qubit 和物理 qubit 上取
\[
 \omega=(I+Z\otimes Z/2)/4,\qquad
 D=|00\rangle\langle11|+|11\rangle\langle00|,
\]
定义 \(F(s)=f_s(B\omega,BD)-f_s(E\omega,ED)\)，参考恒等省略。写 \(x=2s-1\)。则
\[
 F(s)\ge \tfrac{28}{3}\epsilon-\tfrac83\frac{x^2}{1-x^2},\qquad |x|<1. \tag{3}
\]

证明如下。Bob 耦合的两个本征值相等，第一项恰为 \(8\eta^2/(1+\eta/2)\)，在 \(\epsilon=0\) 取值 \(8/3\)，由凸性在右侧至少增加 \((28/3)\epsilon\)。在 \(p=1/4\) 取等距
\[
 |0\rangle\longmapsto |0\rangle u+|1\rangle v,\qquad
 |1\rangle\longmapsto |1\rangle w'+|0\rangle z .
\]
这里 \(u=(\sqrt a,\sqrt b),w'=(\sqrt a,-\sqrt b)\)，\(a=3/4,b=1/12\)。\(v,z\) 相互正交且垂直于这个平面，平方范数均为 \(2b\)。直接取迹可验主信道。Eve 的非对角参考块为 \(uz^\dagger+v(w')^\dagger\)，在参考 0 块中平面上是 \(M=(3uu^\dagger+w'(w')^\dagger)/8\)，v 方向特征值为 \(3b/4\)，参考 1 块交换 \(u,w'\) 和 \(v,z\)。故中点值为
\[
 16b\, u^\dagger(M+3bI/4)^{-1}u=32b=8/3.
\]
在 \(p<1/4\)，将 Bob 再退极化至边界，得到的联合环境丢掉新增部分就回到原来的 Eve。由等距唯一性及中点收缩，原中点不超过 \(8/3\)。在一般 s，把 W 谱基中正反两个方向配对，其相对于中点的倍数为
\[
 [1-x^2((w_i-w_j)/(w_i+w_j))^2]^{-1}\le(1-x^2)^{-1}.
\]
此即 (3)。

## 3　指数代价的精确有理窗口

取奇数 \(m\ge3\)，置 \(d=4m\)。以
\(\{\alpha_j\}_{j=1}^d=\{\pm(1/4+i/(8m)):1\le i\le2m\}\)
为极点倒数。记
\[
 P_m(x)=(1-x^2)^m\left(\frac{\sin(m\arcsin x)}{mx}\right)^2,\quad
 D_m(x)=\prod_{j=1}^d(1-\alpha_j x),\qquad
 g(s)=P_m(2s-1)/D_m(2s-1).
 \tag{4}
\]
在零点取连续值。m 奇数使正弦项除 x 后为次数 \(m-1\) 的多项式，故 \(\deg P_m=4m-2\)。成对取极点给
\(1\ge D_m(x)\ge(1-x^2/4)^{2m}\ge(1-x^2)^m\)。
由于 \(|\sin(m\theta)|\le m|\sin\theta|\)，
\[
 0\le g(s)\le\min(1,(m|x|)^{-2}).
\]
在 \(|x|\le1/(2m)\) 上，\((1-x^2)^m\ge3/4\) 且正弦商大于 \(1/2\)，故 \(g\ge3/16\)。于是存在 \(c_1,c_2>0\) 使
\[
 \int_0^1g^2ds\ge c_1/m,\qquad
 \int_0^1 g^2\,\frac{x^2}{1-x^2}\,ds\le c_2/m^3 .
 \tag{5}
\]
第二式可见于
\((1-x^2)^{2m-1}/D_m^2\le (1-x^2/4)^{-4}\le(4/3)^4\)，再于 \(1/m\) 处分开积分 \(x^2\min(1,(m|x|)^{-4})\)。例如取 \(c_1=9/512,c_2=5\) 足够。取 \(m\) 为不小于 \(20/\sqrt\epsilon\) 的最小奇数，(3)–(5) 给
\[
 J_m=\int_0^1g(s)^2 F(s)\,ds\ge c_3/m^3
 \tag{6}
\]
且可取 \(c_3=1\)，因为 \(\epsilon m^2\ge400\)。

关键是下式的系数有统一控制。取 \(a_j=(1+\alpha_j)/(1-\alpha_j)\in[1/3,3]\)，有
\[
 g(s)=\sum_{j=1}^d c_j\frac{1-s}{(1-s)a_j+s},
 \qquad \sum_j|c_j|\le e^{C_0 m}. \tag{7}
\]
实际上每个基函数等于 \((1-x)(1-\alpha_j)/[2(1-\alpha_j x)]\)。以 \(P_m(x)/(1-x)\) 为分子做部分分式，得到
\[
 c_j=\frac{2}{1-\alpha_j}
 \frac{P_m(1/\alpha_j)/(1-1/\alpha_j)}
 {\prod_{i\ne j}(1-\alpha_i/\alpha_j)} .
\]
这里多项式在 \(|x|\le4\) 上绝对值至多 \(e^{O(m)}\)，由正弦倍角的二项展开即得，极点离 1 至少 1。将 \(\alpha_j\) 递增排列，分母绝对值至少
\[
 (4m)^{-(d-1)}(j-1)!(d-j)!
 \ge \frac{(d-1)!}{(8m)^{d-1}}\ge e^{-O(m)}.
\]
这一步避免了用极小间距作高阶差分时的过大系数。各 \(c_j\) 可以取精确有理数。

## 4　从窗口到一个物理辅助态

另取寄存器 L，正交标号 \(i,j,1,\ldots,d\) 中 i、j 为两个额外标号。令 \(e_{ab}=|a\rangle\langle b|\)，
\[
 \begin{split}
 T&=e_{ii}+e_{jj}+\sum_k a_k e_{kk},\qquad
 G=\sum_k(e_{kj}+e_{jk}),\\
 V_1&=\sum_k c_k(e_{ik}+e_{ki})\otimes D,\quad
 X=G\otimes\omega,\quad
 W_\theta=T\otimes\omega+\theta V_1,\quad Z_0=\operatorname{Tr}T .
 \end{split}
\]
取等概率二元标签 U，条件输入为 \((W_\theta\pm\tau X)/Z_0\)。参考 F 包括 L 和原来的参考 qubit。下文保证这些态正定且迹为一。

对 \(M=B,E\) 设 \(W=M\omega,D_M=MD\)。写 \(K=K_s(T\otimes W)\)，\(L_1=K_s(M V_1)\)，\(Y=K^{-1}(G\otimes W)\)。
Y 的唯一非零块为
\[
 Y_{kj}=\frac I{(1-s)a_k+s},\qquad
 Y_{jk}=\frac I{(1-s)+s a_k}.
\]
\(L_1Y\) 的唯一非零块为 \(ij\) 的 \(g(s)D_M\) 和 \(ji\) 的 \(g(1-s)D_M\)。展开 \((K+\theta L_1)^{-1}\)，常数项不依赖 M，一阶内积为零，二阶项为 \(\theta^2\langle L_1Y,K^{-1}L_1Y\rangle\)。用 \(f_s=f_{1-s}\)（自伴方向）得到
\[
 \int_0^1 [f_s(B W_\theta,B X)-f_s(E W_\theta,E X)]ds
 =2\theta^2 J_m+O(\theta^3 e^{C_4m}). \tag{8}
\]
这里和下式均可取绝对常数。说明如下。对 \(p\in[1/5,1/4]\)，输入的 \(\omega\succeq I/8\)，B 保幺，E 由上界稿 (5) 给 \(E\omega\succeq(2q/8)I\)。因 \(T\succeq I/3\)，有 \(\|K^{-1}\|\le180\)。\(\|L_1\|\le\|M V_1\|_\infty\le2\|V_1\|_\infty\le 2\sum |c_k|\)（若用逐块三角界也可再乘 2）。\(\|G\otimes W\|_{\rm HS}^2\le2d\)。当 \(\theta\|K^{-1}\|\|L_1\|\le1/2\) 时，Neumann 级数自三阶起的绝对和至多
\(2\|G\otimes W\|_{\rm HS}^2\|K^{-1}\|(\theta\|K^{-1}\|\|L_1\|)^3\)。
因此可固定足够大 \(C_5\)，使 \(\theta=e^{-C_5m}\) 对所有充分大 m 既保证输入、两端输出最小本征值至少为未扰动下界的一半，又使 (8) 至少为 \(\theta^2/m^3\)。

最后把 \(\pm\tau X\) 加入。对 \(M=B,E\) 记 \(L_X=K_s(MX)\)。有 \(\|L_X\|\le2\sqrt{d}\)，而 \(K_s(MW_\theta)^{-1}\) 范数不超过 360。故在 \(|v|\le\tau\) 上只要 \(720\tau\sqrt d\le1/2\)，将 \(W_\theta\) 改为 \(W_\theta+v X\) 引起的 (8) 积分变化至多 \(O(\tau d^{3/2})\)，这是逆算子差恒等式与 \(\|M X\|_{\rm HS}^2\le2d\) 的直接结果。
取固定足够大 \(C_6>2C_5\)，令 \(\tau=e^{-C_6m}\)，在整个区间内输入正定、积分至少为 \(\theta^2/(2m^3)\)。因 \(\operatorname{Tr}V_1=\operatorname{Tr}X=0\)，归一化因子不变。对两端熵的中心二阶差积分，得到
\[
 \begin{split}
 I(U:BF)-I(U:EF)
 &=\frac1{2Z_0}\int_{-\tau}^{\tau}
  (\tau-|v|)\int_0^1
  [f_s(B(W_\theta+vX),BX)-f_s(E(W_\theta+vX),EX)]\,ds\,dv\\
 &\ge\frac{\tau^2\theta^2}{4Z_0m^3}\ge e^{-C_7m},
 \end{split}\tag{9}
\]
其中 \(Z_0\le2+3d\)。代入 (1)，\(m=O(1/\sqrt\epsilon)\) 即证 (2)。中间优化的参考维数 \(2(d+2)=O(1/\sqrt\epsilon)\)，指数小的是扰动强度和可达率。

## 5　结论的边界

迹掉 L 后，两种条件输入完全一致。信号必须与参考寄存器一起读取。这里的参考是辅助容量变分式的自由系统，而真实 n 次信道望远镜式的 \(F_i=B_{<i}E_{>i}\) 必须来自同一 n 体输入和所有物理信道。用这个试探态优化单个切割不能保证其余切割的净收益非负。特别地，不能把 (9) 除以一个假定多项式块长就视为无辅助码率。

辅助正性在足够靠近 \(1/4\) 的左邻域成立后，更小 p 可由 Bob 的后处理单调性继承。\(p=1/4\) 及其右侧，反可降解信道张量对称侧信道仍反可降解，故 \(Q_{\rm ss}=0\)。

