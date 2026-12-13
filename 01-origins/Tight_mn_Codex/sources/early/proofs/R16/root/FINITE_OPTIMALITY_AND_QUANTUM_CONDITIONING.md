# 主控：有限近最优性、可区分性平衡与量子条件缺口

本文给出可核查的有限块条件，供本轮二维响应机制使用。它重用第十三轮的相对熵余项和混合恒等式，不把旧公式重新计为突破。新接口在于把有限近最优输入必须通过的全部经典 ensemble 检验，与跨块 reduction 所要求的量子条件比较明确区分。最终有效联合增益界仍未证明。

## R1. 对象与支持

设有限维信道 \(K:A\to B\)，真实互补 \(K^c:A\to E\)，所有熵以 bit 计。
\[
t_K(\tau)=2S(K\tau)-2S(K^c\tau)-S(\tau),\qquad a(K)=\max_\tau t_K(\tau).
\tag{R1}
\]
物理对象为 \(K_{n,p}\) 或 \(K_{n,p}^{\otimes2}\)，使用相应的完整合法输入域。令 \(P=\operatorname{supp}\tau\)。若 \(\sigma\in\mathcal S(P)\)，则有限维正定性给 \(\sigma\preceq c\tau\) 对某个有限 \(c\)，故 \(K\sigma\preceq cK\tau\)、互补亦然。因此所有下述相对熵有限；对数仅在其支撑上取值。

## R2. 任意 ensemble 的精确平衡

取任意有限 ensemble \(\tau=\sum_xr_x\sigma_x\)，令 \(X\) 为数学上的经典标签，不向物理协议发送它。记
\[
\chi_A=I(X:A),\qquad \chi_B=I(X:B),\qquad \chi_E=I(X:E).
\]
从 \(S(\tau)=\sum_xr_xS(\sigma_x)+\chi_A\)，及两个输出的同一恒等式，逐项相减得到
\[
\boxed{t_K(\tau)-\sum_xr_xt_K(\sigma_x)=2\chi_B-2\chi_E-\chi_A.}
\tag{R2}
\]
若 \(a(K)-t_K(\tau)\le\varepsilon\)，则每个 \(t_K(\sigma_x)\le a(K)\)，所以
\[
\boxed{\chi_A+2\chi_E\le2\chi_B+\varepsilon.}
\tag{R3}
\]
这对任何秩、任何 ensemble 都成立，没有最小特征值或未知容量误差。注意方向：它只给一个特定 ensemble 的平均得分不能超过当前得分太多，不能据此自动控制外部单块最优值。

## R3. 精确最大点的单态相对熵检验

定义在 \(P\) 上的梯度
\[
H_\tau=P\{\log\tau-2K^*(\log K\tau)+2(K^c)^*(\log K^c\tau)\}P.
\tag{R4}
\]
利用 \(S(\sigma)-S(\tau)=-\operatorname{Tr}(\sigma-\tau)\log\tau-D(\sigma\Vert\tau)\)，分别展开三个熵，得
\[
\begin{aligned}
t_K(\sigma)-t_K(\tau)
={}&\operatorname{Tr}(\sigma-\tau)H_\tau+D(\sigma\Vert\tau)\\
&-2D(K\sigma\Vert K\tau)+2D(K^c\sigma\Vert K^c\tau).
\end{aligned}
\tag{R5}
\]
若 \(\tau\) 是全局最大点，则在 \(P\) 上正定。任意无迹 Hermitian 方向 \(X=PXP\) 的正负充分小扰动均合法，所以一阶导数为零，\(H_\tau=\lambda P\)。又
\(\operatorname{Tr}\tau H_\tau=t_K(\tau)\)，故 \(\lambda=t_K(\tau)\)。将其代入 R5 并用最大性，得
\[
\boxed{D(\sigma\Vert\tau)+2D(K^c\sigma\Vert K^c\tau)\le2D(K\sigma\Vert K\tau),\quad\sigma\in\mathcal S(P).}
\tag{R6}
\]
由输入到 Bob 的 DPI，还得到
\[
D(K^c\sigma\Vert K^c\tau)\le\tfrac12D(\sigma\Vert\tau),\qquad
D(K\sigma\Vert K\tau)\ge\tfrac12D(\sigma\Vert\tau)+D(K^c\sigma\Vert K^c\tau).
\tag{R7}
\]
其意义是：在一个实际最优输入的支持内，所有相对于该输入的可区分性方向，都必须由 Bob 保留至少一半，同时扣除环境取得的部分。R6 只针对固定参考 \(\tau\)；不能把它提升为任意参考态对的全局信道序，更不能把参考系统自动量子化。

## R4. 加权 BKM 算子形式

定义自然对数 BKM 二次型
\[
g_\omega(Y)=\operatorname{Tr}Y\int_0^\infty(\omega+zI)^{-1}Y(\omega+zI)^{-1}\,dz.
\]
固定支撑上，\(S''(\omega;Y)=-g_\omega(Y)/\ln2\)。因此最大点的二阶必要条件为
\[
\boxed{2g_{K\tau}(KX)-2g_{K^c\tau}(K^cX)\ge g_\tau(X),\quad X=X^*,\ \operatorname{Tr}X=0,\ X=PXP.}
\tag{R8}
\]
真实 Pauli 互补的每个矩阵元为
\[
[K_{n,p}^c(X)]_{P,Q}=\sqrt{w_P(p)w_Q(p)}\operatorname{Tr}[X V_n^*Q^*PV_n].
\tag{R9}
\]
故 R8 的环境 BKM 项保留全部加权误差算子的相干和重数，并非二阶 Pauli enumerator。R8 是局部必要条件，既不是充分最大性证书，也尚未给出支持秩或 \(\mathcal G_n\) 的有效界。第十三轮已给一阶固定点可为严格局部最小的实际反例。

## R5. 经典标签与量子条件变量的精确差别

对任意扩张 \(\omega_{UA}\)（\(U\) 可以是量子），定义
\[
t_K(A|U)_\omega=2S(B|U)-2S(E|U)-S(A|U).
\]
由条件熵定义有
\[
\boxed{t_K(\tau_A)-t_K(A|U)=2I(U:B)-2I(U:E)-I(U:A).}
\tag{R10}
\]
当 \(U=X\) 经典时，\(t_K(A|X)=\sum_xr_xt_K(\sigma_x)\)，于是 R3 成立。但量子 \(U\) 没有这种合法输入 ensemble 的解释；R3 未证明 R10 右端对任意量子 \(U\) 都有同样下界。

跨块问题还更细：分解目标时分别出现 \(S(B_2|B_1)\)、\(S(E_2|E_1)\)、\(S(A_2|A_1)\)，条件系统并不相同。必须利用这些条件系统由同一真实 Stinespring 演化产生的关系，不能用一个任意辅助态上确界直接代替。

Hirche--Rouze--Stilck Franca, arXiv:2011.05949v4, Section2.1 区分普通、complete 和 fully quantum less-noisy 序；Lemma3.1 证明其 complete 版本的 tensorization。这里只借用其正确的量词区分。R3/R6 不是该论文所需的统一 complete 信道序，不能直接套其容量结论。

## R6. 本轮剩余证明负担

需要证明真实加权 \(K_n\) 如何把 R3/R6 这类有限近最优约束，扩展到 reduction 中实际出现的量子条件系统，并以局部重优化支付差额。若通过噪声缓冲实现，误差必须对 \(n,p,\eta\) 显式，不能由未知 \(nQ-a_n\) 提供。上述必要条件与三种二维正响应测度是可组合的接口，尚未构成有效联合增益定理。
