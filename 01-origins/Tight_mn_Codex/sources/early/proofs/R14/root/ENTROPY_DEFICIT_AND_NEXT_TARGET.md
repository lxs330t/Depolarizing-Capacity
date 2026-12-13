# 主控补充：最大混合输入为何不够，以及一个新的必要输入尺度

本章由同一物理 Stinespring 的相对熵收缩得到。A、D 独立核查基础恒等式；关于最优序列的推论还使用明确继承的 singlet rate 极限与标准 coherent-information 可达定理。它不是新的容量上界，也没有给出最优块长的有效阈值。

## T1. 任意 Pauli 输入的精确熵亏损恒等式

令物理维数为 \(D=2^L\)，\(w=(w_P)\) 是任意 Pauli 字分布，其熵为 \(H(w)\)。使用一个固定的完整物理 Stinespring
\[
W|\phi\rangle=\sum_P\sqrt{w_P}P|\phi\rangle\otimes|P\rangle_E.
\tag{T1}
\]
零重量概率的环境坐标可删除。记 \(\Phi,\Phi^c\) 为该物理通道及其互补，\(\upsilon=I_D/D\)。Pauli 的 Hilbert--Schmidt 正交性给
\[
\Phi(\upsilon)=\upsilon,\qquad
\Phi^c(\upsilon)=\operatorname{diag}w.
\tag{T2}
\]
对任意输入 \(\rho\)，\(\Phi^c(\rho)\) 的对角仍是 \(w\)，因为 \(P^\dagger P=I\)。令
\[
c=L-S(\rho)=D(\rho\Vert\upsilon),\quad
D_E=D(\Phi^c\rho\Vert\operatorname{diag}w),\quad
D_B=D(\Phi\rho\Vert\upsilon).
\tag{T3}
\]
直接展开相对熵及输出对角，
\[
D_E=H(w)-S(\Phi^c\rho),\qquad D_B=L-S(\Phi\rho).
\tag{T4}
\]
对同一个 \(\rho,\upsilon\) 应用数据处理给
\[
0\le D_E\le c,\qquad0\le D_B\le c.
\tag{T5}
\]
这里并未比较两个不同嵌入的互补。限制到 singlet 输入时，只需在同一个 \(W\) 前复合 \(V_n\)。由 \(S(\rho)=L-c\)，
\[
\delta(\rho):=I(R:E)=S(\rho)+S(E)-S(B)
=H(w)-c-D_E+D_B,
\tag{T6}
\]
\[
\boxed{
\max\{0,H(w)-2c\}\le\delta(\rho)\le H(w),
\quad
t(\rho)=L-2H(w)+c+2D_E-2D_B.
}
\tag{T7}
\]
此外 \(t\le S(\rho)=L-c\)。故
\[
\boxed{t(\rho)\le\min\{L-c,\ L-2H(w)+3c\}.}
\tag{T8}
\]
T6 保留真实环境内相干；\(D_E\) 衡量这些相干相对于完整物理最大混合输入的效应，不将它们设为零。

## T2. 完整 singlet 最大混合态的实际泄漏率

取 \(L=n\)、\(\rho=V_n\Omega_nV_n^\dagger\)、\(\Omega_n=I_{d_n}/d_n\)，于是
\[
c_n=n-\log d_n\le\log[(n+1)(n/2+1)]=O(\log n).
\tag{T9}
\]
该初等维数界来自最大二项系数不小于全部 \(n+1\) 项的平均值，以及 \(d_n=\binom n{n/2}/(n/2+1)\)。对 iid 噪声，\(H(w)=nh_4(p)\)，\(h_4(p)=h_2(p)+p\log3\)。T7 给全块长显式界
\[
nh_4(p)-2c_n\le I(R:E)_{\Omega_n}\le nh_4(p),
\]
\[
n-2nh_4(p)-c_n\le t_{K_{n,p}}(\Omega_n)
\le n-2nh_4(p)+3c_n.
\tag{T10}
\]
所以对每个固定 \(p\)，
\[
\boxed{
\frac1n I(R:E)_{\Omega_n}\longrightarrow h_4(p),\qquad
\frac1n t_{K_{n,p}}(\Omega_n)\longrightarrow1-2h_4(p).
}
\tag{T11}
\]
这些收敛的误差由 T9--T10 显式控制。对于实际重量层，令 \(H(w)=\log N_{n,k}\)，同一个证明给
\[
\log N_{n,k}-2c_n\le I(R:E_k)_{\Omega_n}\le\log N_{n,k}.
\tag{T12}
\]
若 \(k/n\to p\)，Stirling 公式的二项系数估计给
\(\log N_{n,k}/n\to h_4(p)\)，故 T11 的泄漏率与得分率结论也成立。没有把完整 \(K_n\) 改成小 \(K_4\) 模型。

因此，使用 \(t_{12}\le2\log d_n\) 再减去两份固定 \(\Omega_n\) 得分的那种通用比较预算 \(4I(R:E)_{\Omega_n}\)，在固定正密度时是广延的。这项结论只排除该特定预算变小；不说明 \(\Omega_n\) 这一对输入绝不可能以更精细的有符号抵消支付某个联合态。

## T3. 借助已知可达率，严格排除最大混合态的渐近最优性

这里唯一新导入的操作定理是标准 coherent-information 可达性：任意 \(I_c(\rho,\mathcal N)\) 是量子通信可达率，结合正则化给 \(Q(\mathcal N)\ge\max_\rho I_c(\rho,\mathcal N)\)。一手依据：I. Devetak, *The private classical capacity and quantum capacity of a quantum channel*, arXiv:quant-ph/0304127, Theorem 5、Proposition 7 及直接编码证明；另见 Devetak--Winter, arXiv:quant-ph/0306078, Theorem 10 的单向 hashing inequality。本章不把该已有编码定理当作本轮新结果。

对单 qubit 的最大混合输入，Bob 熵为一，环境是四项 Pauli 概率的对角态，所以
\[
I_c(I_2/2,\mathcal N_p)=1-h_4(p),\qquad
R(p)=Q(\mathcal N_p)\ge\max\{0,1-h_4(p)\}.
\tag{T13}
\]
使用继承的 \(a_n/n\to R(p)\) 以及 T11，得到
\[
\lim_{n\to\infty}\frac{a_n-t_{K_{n,p}}(\Omega_n)}n
=R(p)-1+2h_4(p).
\tag{T14}
\]
若 \(0<h_4(p)<1\)，则
\[
\boxed{\lim_{n\to\infty}\frac{a_n-t_{K_{n,p}}(\Omega_n)}n
\ge h_4(p)>0.}
\tag{T15}
\]
这是对实际 singlet 最大混合输入的渐近线性次优性陈述。它不是未知最优值的新下界；用的是已有可达率。继承极限没有给出此处的有效块长，因此 T15 不能自行替代 fusion 所需的有效物理尾。

## T4. 原最大点必须处于何种输入熵尺度

令 \(\tau_n\) 为实际单块目标的精确或 \(o(n)\) 近最优输入，定义物理熵亏损
\[
c(\tau_n)=n-S(\tau_n).
\]
由于 \(t(\tau_n)/n\to R(p)\)，将 T8 的两条上界分别移项，得到
\[
\boxed{
\liminf_n\frac{c(\tau_n)}n\ge\frac{R(p)-1+2h_4(p)}3,
\qquad
\limsup_n\frac{c(\tau_n)}n\le1-R(p).
}
\tag{T16}
\]
特别在 \(0<h_4(p)<1\) 时，
\[
\liminf_n\frac{c(\tau_n)}n\ge h_4(p)/3>0.
\tag{T17}
\]
原两块最大点也满足同一每物理 qubit 的尺度。由产品下界与完整 \(A_{2n}\) 上界，
\(2a_n\le b_n^{(2)}\le a_{2n}\)，继承极限给 \(b_n^{(2)}/(2n)\to R(p)\)。T8 取 \(L=2n\)、\(H=2nh_4(p)\)，所以 T16--T17 对 \(c=2n-S(\tau_*)\)、归一化 \(2n\) 继续成立。

“高熵”在此指熵接近整个 \(2^n\) 物理空间，不是高秩的同义词。满秩输入也可以具有线性熵亏损，故 T17 不给低秩正规形、不排除高秩秘密共享结构，也不使规范纯化候选的 performance 自动成立。它只给一个真实的必要输入尺度：仅删除 singlet 对称性对应的 \(O(\log n)\) 体积，尚不足以保护信息；近最优编码还需产生广延的谱／子空间选择。

如果只对 T8 的粗上界再优化 \(c\)，两直线在 \(c=H(w)/2\) 相交，给
\[
\sup_\rho t(\rho)\le L-H(w)/2.
\tag{T18}
\]
在 iid Pauli 噪声中，这只是熟知的 entanglement-assisted 型松上界 \(1-h_4(p)/2\)。本章不把它算作新的 tight converse。想进一步收紧，必须控制 T6 中 \(D_E-D_B\) 与实际局部重优化的关系，或直接控制 I17 的有符号余项，不能再独立粗化两个相对熵。
