# 无辅助正容量的纯码字判据

2026-12-13，研究稿。阈值问题与完整速率问题不同。本篇只在判定是否严格为正时给出充要条件。相对熵等使用 nat。

## 1　两个纯态就能判定有无量子通信

对有限维信道 \(B\)，取互补信道 E。任取两纯态 \(\psi,\phi\) 作为 n 次信道的输入，令
\[
 A_B=\operatorname{Tr}\sqrt{B^{\otimes n}(\psi)}\sqrt{B^{\otimes n}(\phi)},\qquad
 A_E=\operatorname{Tr}\sqrt{E^{\otimes n}(\psi)}\sqrt{E^{\otimes n}(\phi)} .
\]
这是量子亲和度，使用平方根的乘积取迹，与 Uhlmann 保真度不同。越小意味着越容易区分。

有如下双向判据
\[
 \boxed{Q(B)>0\iff \exists n\ge1,\;\psi,\phi\ \text{纯态},\quad A_E>A_B.}\tag{15}
\]
右边也可以要求两态正交。这个等价允许无界 n。其充分性还给出明确的有限块正相干信息见证。灵感来自二元量子假设检验、[Audenaert 等](https://arxiv.org/abs/quant-ph/0610027)和 [Nussbaum–Szkoła](https://arxiv.org/abs/quant-ph/0607216) 的 Chernoff 界，以及 [Mergen 项目关于 Wigner–Yanase 重复判据的报告](https://www.gokhanmergen.com/agentic-information-theory/papers/qubit-private-quantum-gap.html)。这里不主张一般等价的优先权。

**必要性。** 若有正容量，则能以等距编码、一般解码传送一个 qubit，纠缠保真度任意接近 1。可直接用 [量子编码定理](https://arxiv.org/abs/quant-ph/0304127) 的子空间传送版本。用编码后的逻辑 0、1 作两码字。解码后测 Z，错误概率趋零，故 \(A_B\to0\)。这也可直接用任意二元测量的经典重叠上界量子重叠，由插入测量算符及 Cauchy 即得。将解码等距化，输出与参考的 Bell 保真度趋一，纯化后整个态趋近 Bell 对与垃圾系统的乘积。因此环境对两码字的迹距离趋零，由 Powers–Størmer 不等式 \(1-A_E\le\|\rho_E-\sigma_E\|_1/2\) 得 \(A_E\to1\)。两个码字可取正交。

**充分性。** 任取一对满足 (15) 的码字，对每个整数 m，用等概的
\[
 (\psi\otimes\phi)^{\otimes m},\qquad(\phi\otimes\psi)^{\otimes m}
\]
作为二元信号 X。这里的张量积是对纯态密度矩阵的简记。设 Bob 与环境的最小平均判错率为 \(e_B,e_E\)。Bob 由 Powers–Størmer 得 \(e_B\le A_B^{2m}/2\)。下面证明存在只依赖原始环境态对的显式常数使
\[
 e_E\ge \frac{c_m}{4}A_E^{2m},\qquad
 c_m=\frac{9e^{-1/2}}{16(4\sqrt{m v}+2)} .\tag{16}
\]
对原始环境两态 \(P=\sum_i p_i|i\rangle\langle i|,\ Q=\sum_j q_j|j\rangle\langle j|\)，用概率
\(\sqrt{p_i q_j}|\langle i|j\rangle|^2/A_E\) 抽取正谱对，令 \(v=\operatorname{Var}(\ln p_i-\ln q_j)\)，有限。对任意等概两态与二元投影判决 \(\Pi,I-\Pi\)，由
\[
 |\langle i|j\rangle|^2\le2(|\langle i|\Pi|j\rangle|^2+|\langle i|(I-\Pi)|j\rangle|^2)
\]
可知最小误差至少为 \(\frac14\sum_{ij}\min(p_i,q_j)|\langle i|j\rangle|^2\)，因为 Helstrom 最优可取投影。对上述反向配对重复码，这个和恰为 \(A_E^{2m}\mathbb E e^{-|L-L'|/2}\)，其中 \(L,L'\) 是两个独立同分布的 m 项对数比之和。各有至少 \(3/4\) 的概率在均值两侧 \(2\sqrt{mv}\) 内。用不超过 \(4\sqrt{mv}+2\) 个单位区间覆盖并作不交分箱，两者落入同箱的概率由 Cauchy 至少为 \((3/4)^2/(4\sqrt{mv}+2)\)，即得 (16)。当 v 为零时直接用恒定比值。

由于每个条件输入纯，平均输入的相干信息为 \(H(X|E)-H(X|B)\)。测量加 Fano 给 \(H(X|B)\le h_{\rm nat}(e_B)\)，[条件最小熵猜测概率公式](https://arxiv.org/abs/0807.1338) 给 \(H(X|E)\ge-\ln(1-e_E)\ge e_E\)。后一个界也可直接用 Helstrom 对偶正矩阵 Y，它支配两项加权条件态且迹为 \(1-e_E\)。于是 \(\rho_{XE}\le I_X\otimes Y\)，由对数算子单调性和相对熵非负得到上述结论。综上
\[
 \boxed{Q(B)\ge
 \frac{c_m A_E^{2m}/4-h_{\rm nat}(A_B^{2m}/2)}{2mn\ln2}.}\tag{17}
\]
因 \(A_B<A_E\le1\)，对充分大 m 右边为正。在 \(A_B=0\) 时无需取大 m。交换两态再重复使对数比自动在零点居中，不需要单独假设原始两态有交换对称性。正性并不承诺单次两态的等概混合有正相干信息。

## 2　完全消去环境矩阵

令 \(|a\rangle,|b\rangle\) 为两纯码字，只算 Bob 的三块
\[
 P=B^{\otimes n}(|a\rangle\langle a|),\quad Q=B^{\otimes n}(|b\rangle\langle b|),\quad
 C=B^{\otimes n}(|a\rangle\langle b|).
\]
则
\[
 \boxed{\quad A_B=\operatorname{Tr}\sqrt P\sqrt Q,\qquad
 A_E=\|P^{-1/4} C Q^{-1/4}\|_2^2 .\quad}\tag{18}
\]
\(\|\cdot\|_2\) 为非归一化 Hilbert–Schmidt 范数，逆幂限于支撑。证明是把两等距像写成 Bob 为行、环境为列的矩阵 X,Y。此时 \(P=XX^\dagger,\ Q=YY^\dagger,\ C=XY^\dagger\)。环境两态共同转置后为 \(X^\dagger X,Y^\dagger Y\)，利用 \(\sqrt{X^\dagger X}=X^\dagger P^{-1/2}X\) 及迹循环性即得。对于本题 \(p>0\)，P,Q 自动满秩。

(15) 因此把完整零区间的判定归结为一个矩阵不等式。取
\[
 \Gamma(p)=\sup_{n,a,b}\frac{1}{n}\ln\frac{\|P^{-1/4}C Q^{-1/4}\|_2^2}
 {\operatorname{Tr}\sqrt P\sqrt Q},
 \qquad 0<p\le1/4
\]
允许两码字相同，零分子记作 \(-\infty\)。则
\[
 \Gamma(p)\ge0,\quad Q(N_p)=0\iff\Gamma(p)=0,\qquad
 \Gamma(1/4-\epsilon)\le e^{-b/\sqrt\epsilon}\quad(0<b<b_-)
 \tag{19}
\]
最后一式对充分小 \(\epsilon\) 成立，由上界稿 (2) 取对数。当两项都在 (0,1) 内，还可同时用另一半界
\[
 \ln\frac{A_E/(1-A_E)}{A_B/(1-A_B)}
 \le n\ln\frac{1+e^{-b/\sqrt\epsilon}}{1-e^{-b/\sqrt\epsilon}} .
\]
所以用任意有限块寻找真实正容量见证时，严格检验方向应为 \(A_E>A_B\)，需要控制相对精度。这个目标函数没有给出真实速率的等式。式 (17) 是可达界。

把上确界限于给定 n 得到的 \(\Gamma_n\) 随 p 非增。Bob 的退极化可由后处理实现，原环境可由复合环境取边缘实现，重叠随信道非减。这最后一条也可由 (3) 的变分式和对偶 Schwarz 证明。因此每一对码字都给出一个单调的阈值测试。

## 3　三类可计算的检查

**任意逐位纯乘积码字。** 两个单比特纯态夹角参数取 \(z=|\langle a|b\rangle|^2\)。置 \(a_0=1-2q,\ b_0=2q\)，则
\[
 A_B=z+(1-z)\sqrt{1-\eta^2},\quad
 A_E=z+(1-z)\frac{\eta^2}{a_0}
 -b_0(1-\sqrt{b_0/a_0})^2z(1-z).
\]
Bob 的平方根用两个本征投影直接展开。环境在方向 \(\boldsymbol n\) 的本征值为 \(a_0,b_0\)，第一向量为 \((\sqrt w|0\rangle+\sqrt q|\boldsymbol n\rangle)/\sqrt{a_0}\)，另一向量是垂直于 \(\boldsymbol n\) 的单位圆偏振。两个第一向量的重叠平方为 \((1-b_0(1-z)/a_0)^2\)，两个圆偏振向量的重叠平方为 \(z^2\)，交叉平方各为 \(b_0 z(1-z)/a_0\)。取加权和即得。故对任意条纯乘积码字对，利用重叠乘法性，能有 \(A_E>A_B\) 的噪声范围恰为
\[
 p<p_{\rm pair}=0.1819182569824\ldots,\qquad
 \eta^2/(1-2p_{\rm pair}/3)=\sqrt{1-\eta^2}.
\]
右边的 \(\eta\) 在该根处取值。根以下取正交对即够。这个数字小于 \(p_\times\)，说明逐位乘积的二元检验在 hashing 消失之前就已失效。它没有排除其他输入，甚至没有排除有限长度上直接在两个乘积字的混合上算相干信息。

**同一极大稳定子基中的两个码字。** 令 \(\mathcal L\subset\mathbb F_2^{2n}\) 为极大各向同性空间，第二码字由第一码字作 \(P_v\) 平移。设错误概率为 \(w_e\)，在各陪集 \(s\in\mathbb F_2^{2n}/\mathcal L\) 定义
\[
 W_s=\sum_{e\in s}w_e,\qquad
 Z_s=\sum_{e\in s}w_e(-1)^{[v,e]} .
\]
Bob 在此基对角，环境在各陪集为正交的秩一块，第二码字只令环境块内相位乘上辛字符。因此
\[
 A_B=\sum_s\sqrt{W_s W_{s+v}},\qquad A_E=\sum_s Z_s^2/W_s .
\]
这给出一个仅含经典概率的检验。若要证明任意稳定子编码不能通信，至少应控制所有这些二元比较。

**任意置换不变纯码字。** 对称性令 P,Q,C 同时按 Schur–Weyl 分块。每个总自旋 j 的块写作 \(P_j,Q_j,C_j\) 乘重数空间恒等，重数为 \(m_j=\binom n{n/2-j}-\binom n{n/2-j-1}\)，负指标二项式为零。两式 (18) 在各自的块上算完乘 \(m_j\) 求和。下文给出无需构造 \(2^n\) 维矩阵的精确系数提取公式。

令 \(K(x,y)=B\big((|0\rangle+x|1\rangle)(\langle0|+y\langle1|)\big)\)，把 x,y 视为独立形式变量。Dicke 基 \(|D_r^n\rangle\) 归一化。则
\[
 [B^{\otimes n}(|D_r^n\rangle\langle D_s^n|)]_j=
 \frac{[x^r y^s](\det K)^{n/2-j}\operatorname{Sym}^{2j}(K)}
 {\sqrt{\binom nr\binom ns}} .
\]
证明是对 \(K^{\otimes n}\) 两种形式展开后比较系数。右边为 \(GL(2)\) 的两行表示，先对可逆 K 成立，再由多项式性延拓。另有 \(\det K=(1-\eta^2)(1+xy)^2/4\)。因此寻找二元正性证书可以完全在多项式规模的实或复矩阵中做。数值上负幂需额外控制小本征值，不能只删除小谱块就宣布精确正性。

## 4　一个真正的一般限制

设两码字有共同的块分割且在各块间都是纯乘积。若 \(b_-=\pi^2\sqrt{27/1568}\)，则每个固定
\(c<b_-/\ln(7/3)\) 下，对于充分小 \(\epsilon\)，只要每块大小至多 \(c/\sqrt\epsilon\)，此类码字在任意总长度都无法给正的亲和度优势。理由是上界稿 (9) 的证明可以直接用 \(A_\alpha\) 的权重及 \(1-A_{\alpha,B}\) 的尺度。相应标量距离平方积分为 \(1-A_{\alpha,B}\)，去掉一位的距离为 \(A_{\alpha,-i}-A_{\alpha,B}\)。完全重复 (10) 的条件期望估计，得到每块 \(A_E\le A_B\)，再乘起来即可。这里共同分割是实质条件。

