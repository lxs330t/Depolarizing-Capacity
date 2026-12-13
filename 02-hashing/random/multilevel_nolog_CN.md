# 逐层保留小似然差事件可去掉最后的对数

本篇用《多层子空间抽取与强猜想右侧的增益》的 (M2)–(M6)，在该文第一轮递归之后重选全部后续层。证明独立于另附的显式系数计算。所有辅助对数均为自然底，速率用 bit。

## 1　结论和构造思路

用 \(q=p/3\)、\(w=1-p\)、\(\nu=2\sqrt{wq}+2q\)、\(\eta=1-4q\)、\(\ell=\ln(w/q)\)、\(g=\ln(\nu/\eta^2)\) 及 \(\delta=Q-R_h\)。当 p 从右侧逼近 \(p_\times\) 时，存在与 p 无关的有限常数 C，使
\[
 \boxed{\displaystyle
 \delta(p)\ge \exp[-C/\sqrt g].}\tag{N1}
\]
因此 \(-\sqrt g\ln\delta(p)/\ln(1/g)\to0\)。本结论不主张 C 最优，也不主张根左侧等于 hashing。

主要变化是每一层仅对部分有利的“校验字和错误字”配对记账。所有校验字仍真实地进入物理码。给定每个保留配对的对数似然差至多为 \(B_i/\sqrt g\)，将偶数 \(z_i\) 个配对分成两半，利用对称性和 Cauchy 不等式使总差落入更窄的窗口。这个事件只损失近似窗口宽度之比的因子。下一层的重叠代价因而下降，即使配对数目迅速增加，代价仍可求和。

## 2　状态量和初始层

写 \(T=1/\sqrt g\)。对一个二元 Z 移位空间 \(C_i\le\mathbb F_2^{N_i}\)，设 W 为该块长上物理 Pauli 错误分布。按 (M2) 定义
\[
 \lambda_c(e)=\sqrt{W(e+c)/W(e)},\quad
 S_i(e)=\sum_{0\ne r\in C_i}\lambda_r(e),\quad
 h_i=\mathbb E_W S_i=\sum_{0\ne c\in C_i}\nu^{|c|},\qquad
 b_i=\sum_{0\ne c\in C_i}\eta^{2|c|}.
\]
取 \(B_i>0\)，令
\[
 \begin{aligned}
 G_i=\{(c,e):\;&c\in C_i\setminus\{0\},\quad
 \ln(1+S_i(e))\le B_iT,\quad
 \ln(1+S_i(e+c))\le B_iT\},\\
 a_i&=\sum_{(c,e)\in G_i}W(e)\lambda_c(e),\qquad
 K_i=\ln(h_i/a_i).
 \end{aligned}
\]
这里 \(e+c\) 表示在 c 的支撑上加 Z。变换 \(e\mapsto e+c\) 保持联合权 \(W(e)\lambda_c(e)\)，并保持 \(G_i\)。因为
\[
 1+S_i(e+c)=\frac{1+S_i(e)}{\lambda_c(e)},
\]
在 \(G_i\) 上按该权归一化后，\(X=\ln\lambda_c(e)\) 分布对称且 \(|X|\le B_iT\)。

固定常数
\[
 \gamma=10^{-5},\quad \kappa=\gamma/8,\quad
 \alpha=1-40\gamma,\quad \tau=10^{-8},\quad B_0=10^6.
\]
将构造一列正偶数 \(z_0,\ldots,z_J\)，维持不变量
\[
 0<a_i\le h_i\le\tau,\qquad
 b_i\le\alpha a_i,\qquad K_i\le\kappa z_i.\tag{N2}
\]

初始 \(C_0\) 直接用 (M2)–(M5) 的递归至第一次其平均重量 L 至少为 \(T^2\)，于是
\[
 T^2\le L\le3(10^6+1)T^2,\quad
 \ln N_0+\ln(1/h_0)=O(T),\qquad h_0\to0 .
\]
最后一式由 (M4) 的 \(h'\le60uH\) 以及前一层平均重量也趋无穷得到。在 \(\nu^{|c|}/h_0\) 非零字测度下，(M2) 确保 \(\mathbb E|c|^2\le200L^2\)，故由 Paley–Zygmund 有
\[
 b_0/h_0=\mathbb E e^{-g|c|}\le1-(1-e^{-1/2})/800 .
\]
取 \(\theta=0.1/\sqrt L\)。按 (M2)，在所有非零配对按 \(W(e)\lambda_c(e)/h_0\) 归一化的测度下，\(S_0(e)^\theta\) 期望至多 100。因此
\[
 1-a_0/h_0\le 200(e^{B_0T}-1)^{-\theta}<10^{-6}
\]
对充分大的 T 成立。系数 2 来自同时检查 \(e,e+c\)。故 \(b_0/a_0\le\alpha\)，当 \(z_0\) 充分大时 (N2) 全部成立，且 \(\ln(1/a_0)=O(T)\)。

## 3　反向选择窗口和配对数

固定充分大的绝对常数 Z，选取条件均见下文。取末项
\[
 z_J=2\left\lceil \frac{\ln T}{2\gamma}\right\rceil ,
 \qquad f(x)=2\lceil (\ln x)/\gamma\rceil .
\]
从末项反向递推 \(z_{i-1}=f(z_i)\)，直到下一项会小于 Z 即停止，并从 0 开始顺序编号。只考虑 T 使末项大于 Z。可取 Z 使 \(f(x)\le x/2\) 对所有 \(x\ge Z\) 成立。这样
\[
 Z\le z_0\le e^{\gamma Z/2},\quad
 z_{i+1}\ge2z_i,\quad
 \gamma z_i-2\gamma<2\ln z_{i+1}\le\gamma z_i .
\]
令 \(B_i=z_i^{-2}\) 对所有 \(i\ge1\)。这些选择的三个后果是
\[
 \begin{aligned}
 &\sum_{i=0}^J z_i B_i\le B_0e^{\gamma Z/2}+2/Z=O(1),\\
 &\min_i B_i T\ge T/z_J^2\to\infty,\qquad
 \max_i\frac{e^{\kappa z_i}}{B_iT}
 \le \frac{z_J^2 e^{\kappa z_J}}{T}=o(1),\\
 &(z_i+1)e^{\kappa z_i}\le\kappa z_{i+1}\qquad(0\le i<J).
 \end{aligned}\tag{N3}
\]
最后一式只要求 Z 足够大，因为 \(z_{i+1}>e^{\gamma z_i/2-\gamma}\) 且 \(\kappa<\gamma/2\)。中间一式用到 \(\kappa/\gamma=1/8\)。所有 o(1) 估计都对层号一致。首项虽可能极大，但独立于 T 有界。

## 4　直和中有多少可用配对

固定第 i 层并省略下标，记 \(z=z_i,B=B_i,a=a_i,h=h_i,b=b_i,K=K_i\)。取
\[
 t=\lceil z/a\rceil,\qquad D=C_i^{\oplus t}.
\]
在 D 上的 \(\lambda_c\) 是各组的乘积，\(1+S_D\) 也是各组 \(1+S_i\) 的乘积。对联合字 \((c,e)\) 定义候选事件如下。

1. 恰有 z 组字非零，且每个非零组的局部配对都在 \(G_i\) 中。
2. 零组上的 \(\sum\ln(1+S_i(e_j))\le zBT\)。
3. 若 \(i<J\)，则 \(|\ln\lambda_c(e)|\le B_{i+1}T/2\)。若 \(i=J\)，则要求 \(\ln\lambda_c(e)=0\)。

对所有候选配对有
\[
 \ln(1+S_D(e)),\quad \ln(1+S_D(e+c))\le2zBT.\tag{N4}
\]
令 \(M_i\) 为这些配对在 \(W(e)\lambda_c(e)\) 下的未归一化质量。这里 W 已按新的直和块长理解。我们证明
\[
 M_i\ge e^{(1-4\gamma)z}.\tag{N5}
\]

首先只施加第一项的质量为 \({t\choose z}a^z\)。因 \(ta\ge z\) 和 \(a\le\tau\)，有
\[
 {t\choose z}a^z\ge\frac{z^z(1-\tau)^z}{z!}
 \ge e^{(1-\gamma)z}
\]
对所有 \(z\ge Z\) 成立，最后用 Stirling 及 \(-\ln(1-\tau)<\gamma\)。给定非零组位置后，零组仍独立服从 W，其对数和期望至多 \(th\le(z+1)e^K\)。由 (N3) 和 Markov，第二项的通过概率至少为 1/2，对所有层一致。

第三项仅涉及非零组。它们独立服从归一化的好配对测度。令 \(X_j\) 为这些组的对数似然差，每项对称、范围在 \([-BT,BT]\)。总和与两个独立同分布的半和之差同分布。若 \(i<J\)，将长 \(zBT\) 的半和取值区间分为至多 \(1+2zB/B_{i+1}\) 个宽度不超过 \(B_{i+1}T/2\) 的小区间。两半落到同一区间的概率，由 Cauchy 不等式至少为
\[
 \frac1{1+2zB/B_{i+1}}\ge e^{-2\gamma z},
\]
因为 \(2\ln z_{i+1}\le\gamma z\)，且可取 Z 使 \(\ln(1+2zB_0)\le\gamma z\)。在末层，每个 \(X_j\) 是 \(\ell/2\) 的整数倍，\(\ell>2\) 在本邻域成立。半和的取值个数至多 \(1+zB_0T\)，故恰好相等的概率至少 \((1+zB_0T)^{-1}\ge e^{-2\gamma z}\)，这里 \(\ln T\le\gamma z_J\)。第二、第三项独立，最后用 \(1/2\ge e^{-\gamma z}\) 即证 (N5)。

## 5　抽取并控制候选配对周围的其他字

对 D 作随机二元线性映射到 \(\mathbb F_2^d\)，取核 \(C'\)，其中
\[
 d=\lceil3 z BT/\ln2\rceil,\qquad u=2^{-d}.
\]
非零字的保留概率为 u，任意两个不同非零字的保留指示独立。定义 \(h',b',S'\) 为核上相应的量。直接取期望给
\[
 \mathbb E_F b'\le u e^{\alpha(z+1)},\qquad
 \mathbb E_F h'\le u\exp((z+1)e^K).\tag{N6}
\]
这是因为 \((1+b)^t\le e^{tb}\)，\(tb\le\alpha(z+1)\)，且 \(th\le(z+1)e^K\)。由 (N3)，第二个上界一致趋零。

对每个候选 \((c,e)\)，条件于 c 已入核。用 \(r\ne0,c\) 表示其余非零字，则由 (N4)
\[
 \mathbb E_F\!\left[\sum_{r\in C',\ r\ne0,c}\lambda_r(e)\ \middle|\ c\in C'\right]
 \le u(1+S_D(e))\le e^{-zBT}.
\]
换为 \(e+c\) 同样成立。另有
\[
 \mathbb E_F[h'\mid c\in C']
 \le\nu^{|c|}+u\exp((z+1)e^K)
 \le (3/5)^z+o(1),
\]
因为 c 至少有 z 个非零物理位置。称候选被接受，如果 c 入核，以上两个其余似然和均不超过 1，且 \(h'\le\tau\)。先取 Z 使 \((3/5)^Z<\tau/8\)，再取 T 充分大，由三个 Markov 界，条件接受概率至少 1/2。令 \(A'(F)\) 为被接受候选在 \(W(e)\lambda_c(e)\) 下的总质量，得到
\[
 \mathbb E_F A'\ge u M_i/2.\tag{N7}
\]

若 \(i<J\)，每个被接受候选均属于下一层核的 \(G_{i+1}\)，因为
\[
 \ln(1+S'(e))\le\ln(2+e^{B_{i+1}T/2})\le B_{i+1}T
\]
且 \(e+c\) 亦然，使用了 (N3) 的一致下界。因此选择核后有 \(a_{i+1}\ge A'\)。

## 6　同时满足所有归纳条件的确定核

对 \(i<J\)，考虑线性组合
\[
 A'-2 b'-e^{-\kappa z_{i+1}}h'.
\]
由 (N3)、(N5)–(N7)，其期望至少
\[
 u\left[M_i/2-2 e^{\alpha(z+1)}-1\right]\ge uM_i/4.
\]
最后一步对所有 \(z\ge Z\) 成立，因 \(\alpha=1-40\gamma<1-4\gamma\)。选择一份达到此下界的核作为 \(C_{i+1}\)。由 \(A'>0\) 自动有 \(h_{i+1}\le\tau\)，且
\[
 a_{i+1}\ge u M_i/4>0,\quad
 b_{i+1}\le a_{i+1}/2,\qquad
 h_{i+1}\le e^{\kappa z_{i+1}}a_{i+1}.
\]
这证明 (N2) 得以维持，同时
\[
 N_{i+1}=tN_i,\qquad
 \ln(1/a_{i+1})\le3 z_i B_i T+\ln8 .\tag{N8}
\]
每层只取一份确定的核，不需在不同层上对成功概率作并集估计。

## 7　末层的相干信息和总成本

当 \(i=J\)，被接受的每个配对满足 \(\lambda_c(e)=1\) 且 \(S'(e)\le2\)。固定 e 最多有两个如此的非零字。若至少有一个，则 (M6) 中环境熵亏的被积函数至少是 \(\ln2\)。因此对每个核逐点积分给出
\[
 D_E(C')\ge(\ln2)A'/2,\qquad D_B(C')\le b'.
\]
由 (N5)–(N7)，有
\[
 \mathbb E_F[D_E-D_B]
 \ge u\left[(\ln2)M_J/4-e^{\alpha(z_J+1)}\right]
 \ge (\ln2)u M_J/8 .
\]
故存在一份实体 Z 稳定子码完全混合态，以 \(N_{J+1}=N_J t\) 个物理比特为块长，按 (M6) 实现
\[
 \delta(p)\ge \frac{u M_J}{8N_{J+1}}\ge\frac{u}{8 N_{J+1}} .
\]

最后恢复各层下标。由 \(t_i=\lceil z_i/a_i\rceil\) 和 (N8)，
\[
 \begin{aligned}
 \ln N_{J+1}
 &\le\ln N_0+\sum_{i=0}^{J}\left[\ln(z_i+1)+\ln(1/a_i)\right]\\
 &\le O(T)+O(z_J)+3T\sum_{i=0}^{J-1}z_i B_i=O(T).
 \end{aligned}
\]
这里 \(\sum_i z_i\le2z_J=O(\ln T)\)，且用到了 (N3)。末层的 \(-\ln u\le3 z_J B_J T+\ln2=O(T)\)，即得 (N1)。

所有常数先固定 \(\gamma,\kappa,\tau,\alpha,B_0\)，再取 Z 满足上述有限多个最终成立的不等式，最后才令 T 趋无穷。尽管显式常数很大，所有相对估计均对变化的层数一致。候选事件仅用于证明账面下界，输入端和接收端均不获知物理错误、候选配对或辅助筛选结果。
