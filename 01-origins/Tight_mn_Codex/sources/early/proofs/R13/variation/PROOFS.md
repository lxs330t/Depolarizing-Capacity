# Round 13 A：可认证的有限更新、支持处理与实际熵曲率

## 状态、用途与限制

本分支闭合候选机制的第一半：对任意输入给出不调用联合最优化 oracle 的合法有限更新及其非负改进证书。它还证明一个实际退极化 singlet 通道上的完整 BKM 曲率结论，说明最新的凸优化全局证书不能直接套到本目标。

**尚未闭合第二半**：没有证明外部局部比较得分可以由同一个改进证书支付，没有得到实际 $\mathcal G_n$ 的新有效尾界，没有改进最终容量区间。下述镜像步是相对熵几何的自含重建，不主张算法优先权。$K_4$ 仅用于严格检验候选熵曲率，不作为最终容量判据。

## 1. 统一记号与支持约定

所有 $\log$ 均以 $2$ 为底，$\ln$ 为自然对数。对有限维信道 $K:A\to B$，固定真正的互补信道 $K^c:A\to E$，定义

\[
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho),\qquad
D(\sigma\Vert\rho)=\operatorname{Tr}\sigma(\log\sigma-\log\rho).
\tag{A1}
\]

实际问题取 $K=K_{n,p}$ 或 $K_{n,p}^{\otimes2}$，后者输入域仍是 $A_n\otimes A_n$。混态变化合法；exact-KL 是继承的优化正规形，不是要求每个中间混态都满足的附加资源限制。

设 $P=\operatorname{supp}\rho$。先在矩阵代数 $P M_A P$ 上工作。对任何 $\sigma$ 满足 $\operatorname{supp}\sigma\subseteq P$，正性给

\[
\operatorname{supp}K\sigma\subseteq\operatorname{supp}K\rho,
\qquad
\operatorname{supp}K^c\sigma\subseteq\operatorname{supp}K^c\rho.
\]

因此所有相对熵有限。输出对数取在其相关支持上，最后用 $P$ 压回输入。记

\[
G_\rho=P\bigl[\log\rho-2K^*(\log K\rho)
                       +2(K^c)^*(\log K^c\rho)\bigr]P.
\tag{A2}
\]

这是 $t$ 在该面上关于无迹方向的梯度；省略的标量项不影响更新，且

\[
\operatorname{Tr}\rho G_\rho=t_K(\rho).
\tag{A3}
\]

## 2. 精确相对熵余项

由定义直接展开

\[
S(\sigma)-S(\rho)
=-\operatorname{Tr}(\sigma-\rho)\log\rho-D(\sigma\Vert\rho).
\tag{A4}
\]

分别对输入、Bob 与真实环境使用 (A4)，得到完全非交换的恒等式

\[
\boxed{
\begin{aligned}
t_K(\sigma)-t_K(\rho)
={}&\operatorname{Tr}(\sigma-\rho)G_\rho+D(\sigma\Vert\rho)\\
&-2D(K\sigma\Vert K\rho)+2D(K^c\sigma\Vert K^c\rho).
\end{aligned}}
\tag{A5}
\]

数据处理不等式给 $0\le D(K\sigma\Vert K\rho)\le D(\sigma\Vert\rho)$，环境同样成立。因此余项 $\mathcal R$ 满足

\[
-D(\sigma\Vert\rho)\le\mathcal R(\sigma,\rho)
\le3D(\sigma\Vert\rho).
\tag{A6}
\]

这不是 $t$ 的凹性：余项没有统一的非正符号。特别不能把切平面当作普适上界。

## 3. 显式镜像更新与严格有限改进

### 定理 A1：支持面上的无 oracle 更新

对 $\gamma\ge1$ 定义

\[
T_\gamma(\rho)=
\frac{2^{\log\rho+G_\rho/\gamma}}
     {\operatorname{Tr}_P 2^{\log\rho+G_\rho/\gamma}},
\tag{A7}
\]

指数与迹都在 $P$ 上计算，然后嵌回 $A$。它是合法输入，且与 $\rho$ 具有同一支持。令 $T=T_\gamma(\rho)$，则

\[
\boxed{
\begin{aligned}
t_K(T)-t_K(\rho)
={}&\gamma D(\rho\Vert T)+(\gamma+1)D(T\Vert\rho)\\
&-2D(KT\Vert K\rho)+2D(K^cT\Vert K^c\rho)\\
\ge{}&\gamma D(\rho\Vert T)+(\gamma-1)D(T\Vert\rho).
\end{aligned}}
\tag{A8}
\]

**证明。** 从 (A7) 的矩阵对数得到

\[
\log T-\log\rho=G_\rho/\gamma-(\log Z)P.
\]

乘以 $T-\rho$ 并取迹，标量项消失：

\[
\operatorname{Tr}(T-\rho)G_\rho
=\gamma[D(T\Vert\rho)+D(\rho\Vert T)].
\]

代入 (A5) 即得等式；再用 $D(KT\Vert K\rho)\le D(T\Vert\rho)$ 得不等式。没有假设矩阵对易，也没有遗漏环境或参考。证毕。

默认取 $\gamma=1$，得到尤其清楚的式子

\[
t_K(T)-t_K(\rho)=D(\rho\Vert T)
 +2\{D(T\Vert\rho)-D(KT\Vert K\rho)+D(K^cT\Vert K^c\rho)\}
\ge D(\rho\Vert T).
\tag{A9}
\]

所以 $V(\rho)=D(\rho\Vert T(\rho))$ 是有限、非负、可直接计算的改进证书。这严格实现候选机制的式 (1)。

### 固定点与近最优必要条件

由 (A7)，

\[
T(\rho)=\rho\quad\Longleftrightarrow\quad
G_\rho=t_K(\rho)P.
\tag{A10}
\]

这只是支持面上的一阶驻定，不是全局最优。若 $a=\max_\sigma t_K(\sigma)$，且 $a-t_K(\rho)\le\varepsilon$，则合法性和 (A9) 仅推出

\[
D(\rho\Vert T(\rho))\le\varepsilon,
\qquad
\|\rho-T(\rho)\|_1\le\sqrt{2\ln2\,\varepsilon}.
\tag{A11}
\]

后一式为以 bit 计相对熵的 Pinsker 不等式。反向估计 $a-t(\rho)\le C V(\rho)$ 需要额外全局结构，后文给实际固定点障碍。

迭代 (A7) 的所有状态保持最初支持。由于 $-3\log d_A\le t_K(\rho)\le\log d_A$，(A8) 望远镜相加给

\[
\sum_{j=0}^{N-1}D(\rho_j\Vert\rho_{j+1})\le4\log d_A.
\tag{A12}
\]

这个有限总改进界不是容量误差证书；它只控制所选轨道的累计变化。

### 好码在自身支持上本来就接近最优

对秩 $D$ 的投影 $P$，$\pi_P=P/D$，以及任意 $\operatorname{supp}\sigma\subseteq P$，总有

\[
t_K(\sigma)\le S(\sigma)\le\log D,
\qquad
t_K(\pi_P)=\log D-2\delta_K(\pi_P).
\]

所以

\[
0\le\max_{\operatorname{supp}\sigma\subseteq P}t_K(\sigma)-t_K(\pi_P)
\le2\delta_K(\pi_P).
\tag{A12a}
\]

因此可靠的平坦码自动具有很小的支持内改进空间；其镜像残差也至多 $2\delta_K(\pi_P)$。这说明“小支持内残差”并不是全局近最优性的独有结构，也没有自动发现新的外部局部码。若要靠输入变化闭合最终 converse，支持的取向、秩的有限变化或外部重编码仍然重要。

## 4. 任意秩输入的有代价正规化

### 4.1 精确混合公式

对任意 $\rho,\omega$ 和 $0<\lambda<1$，置 $x=(1-\lambda)\rho+\lambda\omega$。令 $J$ 为这两个输入分支的辅助数学标签，$\chi_A=I(J:A)$，输出类似定义。只把它们用于恒等式，不把标签送给 Bob。对任一线性信道 $C$，

\[
S(Cx)=(1-\lambda)S(C\rho)+\lambda S(C\omega)+\chi_C,
\quad0\le\chi_C\le h_2(\lambda).
\]

因此实际无旗标得分满足

\[
t_K(x)=(1-\lambda)t_K(\rho)+\lambda t_K(\omega)
                +2\chi_B-2\chi_E-\chi_A.
\tag{A13}
\]

从 $t=S-2I(R:E)$ 及 $0\le I(R:E)\le2S$，有

\[
-3\log d_A\le t_K\le\log d_A.
\]

所以

\[
t_K(x)\ge t_K(\rho)-L_\lambda,
\qquad
L_\lambda=4\lambda\log d_A+3h_2(\lambda).
\tag{A14}
\]

也可用可计算的更小损失 $\lambda[t_K(\rho)-t_K(\omega)]_++3h_2(\lambda)$。这不需要估计巨大的输出或环境维数。

### 定理 A2：支持安全的显式有限改进

取 $\omega=I_A/d_A$，则 $x\ge\lambda I_A/d_A$。对 $x$ 作 (A7) 的 $\gamma=1$ 更新，记 $Y=T(x)$；再定义

\[
\mathfrak T_\lambda(\rho)=
\begin{cases}Y,&t_K(Y)\ge t_K(\rho),\\\rho,&t_K(Y)<t_K(\rho),\end{cases}
\qquad
V_\lambda(\rho)=[D(x\Vert Y)-L_\lambda]_+.
\tag{A15}
\]

则两分支都是合法实际输入，且

\[
\boxed{t_K(\mathfrak T_\lambda(\rho))-t_K(\rho)
\ge V_\lambda(\rho)\ge0.}
\tag{A16}
\]

**证明。** (A9)、(A14) 给 $t(Y)-t(\rho)\ge D(x\Vert Y)-L_\lambda$。如果右侧为正，选择较高分支必为 $Y$；否则选择较高分支至少得零。证毕。

从而任意 $\varepsilon$ 近最优输入满足

\[
D(x\Vert T(x))\le\varepsilon+L_\lambda.
\tag{A17}
\]

式 (A15) 仅需要矩阵对数、指数、有限得分比较；没有用未知最优值定义 $V$ 或搜索新的联合最优输入。在精确相等无法数值决定时，可以用有理误差的得分区间实现：只有下界显示改进时才移动，并从 $V$ 扣除该显式评估误差。

### 4.2 本项目的显式误差规模

在联合域 $A_n\otimes A_n$，$d=d_n^2\le2^{2n}$。取

\[
\lambda_n=(n+1)^{-3}.
\]

利用 $h_2(z)\le z\log(e/z)$、$\log(n+1)\le n$ 与 $3\log e<5$，

\[
\begin{aligned}
L_{\lambda_n}
&\le\frac{8n+9\log(n+1)+3\log e}{(n+1)^3}\\
&\le\frac{17n+5}{(n+1)^3}
\le\boxed{\frac{17}{(n+1)^2}}.
\end{aligned}
\tag{A18}
\]

因此任意近最优输入都能移到输入谱地板

\[
x\ge\frac{I}{d_n^2(n+1)^3}
\]

以上，得分只损失 $17/(n+1)^2$。这足以让全秩对数/BKM 分析合法，归一化后的几何累计误差也显式可求和。**这项小正规化损失不等于未知补偿余项 $r_n$ 已被控制。**

实际物理长度 $L$ 时，Bob 维数是 $2^L$，标准 Pauli 环境维数至多 $4^L$；本证明始终使用真实互补输出。环境可以有公共零空间；输出对数依前述支持约定处理。全秩逻辑输入固定了相关输出支持，因而不会把公共零空间误当成正特征值。

## 5. 向外部局部乘积混合为何尚未给出上界

给定合法局部 $\sigma_1,\sigma_2$，记 $\sigma=\sigma_1\otimes\sigma_2$，$u=t_K(\sigma_1)+t_K(\sigma_2)$。联合取 $K^{\otimes2}$。输入 $\rho_s=(1-s)\rho+s\sigma$ 的实际得分精确为

\[
t_{12}(\rho_s)=(1-s)t_{12}(\rho)+s u+2\chi_B-2\chi_E-\chi_A.
\tag{A19}
\]

若 $\rho$ 为 $\varepsilon$ 近最优输入，则 $t_{12}(\rho_s)-t_{12}(\rho)\le\varepsilon$。整理只得到

\[
t_{12}(\rho)-u\ge
\frac{2\chi_B-2\chi_E-\chi_A-\varepsilon}{s}.
\tag{A20}
\]

这是关于联合优势的**下界方向**，而最终需要上界。要把混合路线推进为 converse，必须另外证明真实加权熵使某个有限混合点产生足够的超越，或者给出另一种能够改进联合输入的变化。单独使用“已近最优”和混合恒等式不会自动提供该结论。

## 6. 退化损失的全局凹性与实际曲率单调性

### 定理 A3：退化使目标沿输入方向变得更凸

设 $K_2=\mathcal D\circ K_1$。对 $K_1$ 固定 Stinespring 输出 $B_1E_1$；对 $\mathcal D$ 取等距嵌入 $B_1\to B_2F$。则 $K_2$ 的互补可取 $E_1F$。对所有输入，

\[
\begin{aligned}
t_{K_1}(\rho)-t_{K_2}(\rho)
&=2[S(B_1)-S(B_2)+S(E_1F)-S(E_1)]\\
&=\boxed{2[S(F|B_2)+S(F|E_1)]}.
\end{aligned}
\tag{A21}
\]

这里 $S(B_1)=S(B_2F)$。两项条件熵各自关于输入凹，因为对应输出态线性依赖输入，条件熵由强次可加性满足凹性。因此 $t_{K_1}-t_{K_2}$ 在整个输入态集上凹，$t_{K_2}-t_{K_1}$ 凸。这个证明包括边界态，不依赖 Hessian 存在。

在光滑支持面上定义自然对数 BKM 二次型

\[
g_\rho(X)=\operatorname{Tr}X\left[\int_0^\infty
 (\rho+sI)^{-1}X(\rho+sI)^{-1}\,ds\right].
\tag{A22}
\]

熵 Hessian 为 $S''(\rho;X)=-g_\rho(X)/\ln2$，所以

\[
t_K''(\rho;X)=
\frac{g_\rho(X)-2g_{K\rho}(KX)+2g_{K^c\rho}(K^cX)}{\ln2}.
\tag{A23}
\]

(A21) 意味着固定 $\rho,X$ 时，$t''$ 随信道退化单调增加。也可分别用 BKM 数据处理证明：Bob 的二次型降低，反向互补退化使真实环境的二次型升高。

对退极化参数 $p_2\ge p_1$ 且 $\eta_i=1-4p_i/3>0$，

\[
\mathcal N_{p_2}=\mathcal N_{p'}\circ\mathcal N_{p_1},
\qquad 1-4p'/3=\eta_2/\eta_1.
\]

因此 (A21)--(A23) 适用于实际 $K_{n,p}$，也适用于其固定联合输入域。

## 7. 实际完整 $K_4$ 的严格全区间 BKM 曲率证书

### 定理 A4：全秩镜像固定点可以是严格局部极小点

令 $C_p=K_{4,p}$，$\Omega=I_2/2$，$\rho(r)=\frac12(I+r_xX+r_yY+r_zZ)$。对整个

\[
I_0=[11/100,3/25],
\]

有

\[
\boxed{\left.\frac{d^2}{ds^2}t_{C_p}(\rho(sv))\right|_{s=0}
>\frac18\|v\|_{\mathbb R^3}^2.}
\tag{A24}
\]

与此同时，$\Omega$ 是 (A7) 的全秩固定点，继承的严格谱证书给 $t_{C_p}(\Omega)<-1/8$，而所有纯输入的 $t$ 都为零。因此该固定点是严格局部最小且非全局最优。

这不是依靠一个数值采样点作最终判据：下述有理证书在一个有理端点核验严格余量，(A21) 将它解析推广到整个连续区间。它只检验优化几何，不能替代全块长 converse。

### 7.1 对称性消去交叉项

完整四-spin singlet 是 $S_4$ 的二维不可约表示。物理置换与独立同分布退极化相容，故 $t_{C_p}(U_g\rho U_g^\dagger)=t_{C_p}(\rho)$。在 $\Omega$ 处，梯度与全部 $U_g$ 对易，由 Schur 引理为标量，得到 (A10)。

可选两个换位的逻辑表示为

\[
U_{12}=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\qquad
U_{23}=\begin{pmatrix}1/2&\sqrt3/2\\\sqrt3/2&-1/2\end{pmatrix}
\]

（第二个矩阵的整体符号不影响共轭）。其共轭作用使 Bloch 空间分解为二维 $\operatorname{span}\{X,Z\}$ 与一维 $\operatorname{span}\{Y\}$。不变实二次型在前一空间为标量，两块没有交叉项。因此只需检验 $Z/2$、$Y/2$ 两个方向。

### 7.2 完整环境的极分解公式

设 $W$ 为两个正交 singlet 基向量组成的等距嵌入，Pauli 误差字权重为 $w_P$。令 $A_P=PW$，组成矩阵

\[
M_{P,(a,b)}=\sqrt{w_P}(A_P)_{ba}.
\]

那么 $C_p^c(\rho)=M(\rho\otimes I_{16})M^\dagger$。记 $H=M^\dagger M$，其极分解为 $M=U\sqrt H$；在当前实基中 $H=2\Gamma^T$，$\Gamma$ 是完整参考 Choi 态。由于 $\Gamma$ 为实对称，可以写作 $H=2\Gamma$；若采用共轭的 Kraus 索引约定，仅把输入方向转置，下面的两个二次型不变。

故真实环境在公共支持上等距等价于

\[
C_p^c(\Omega)\simeq\Gamma,\qquad
C_p^c(\Delta)\simeq2\sqrt\Gamma(\Delta\otimes I_{16})\sqrt\Gamma.
\tag{A25}
\]

没有把环境去相干成错误标签。$\Gamma$ 有 $32$ 个严格正特征值，完整保留。

### 7.3 固定谱投影给有理 BKM 系数

对本轮随附的继承源码 `inherited_k4_spectrum.py`，$\beta=C_p(\Omega)$、$\Gamma$ 的完整全参数谱与固定谱投影已经由有理矩阵多项式证明。记其正特征值为 $\beta_i,\gamma_j$，谱投影为 $B_i,E_j$。定义

\[
\ell_2(a,b)=
\begin{cases}(\log_2a-\log_2b)/(a-b),&a\ne b,\\
1/(a\ln2),&a=b.
\end{cases}
\tag{A26}
\]

则

\[
\frac{g_\beta(C_p\Delta)}{\ln2}
=\sum_{i,j}\ell_2(\beta_i,\beta_j)
\operatorname{Tr}(B_i C_p\Delta B_j C_p\Delta),
\tag{A27}
\]

由 (A25)，

\[
\frac{g_{C_p^c\Omega}(C_p^c\Delta)}{\ln2}
=4\sum_{i,j}\gamma_i\gamma_j\ell_2(\gamma_i,\gamma_j)
\operatorname{Tr}[E_i(\Delta\otimes I)E_j(\Delta\otimes I)].
\tag{A28}
\]

每项迹均非负。虽然 singlet 正交基含 $\sqrt3$，继承的固定相似变换使所有投影有理；对 $Y$ 方向两个虚因子与两个 $\sqrt3$ 因子恰好相消，系数仍为有理数。脚本逐项精确验证这些系数非负，并将全表写入证书。

对任何正有理数 $x$，写 $x=2^k y$、$1\le y\le2$，$z=(y-1)/(y+1)$。使用严格有理余项

\[
\ln y=2\sum_{j=0}^{47}\frac{z^{2j+1}}{2j+1}+R,
\qquad0\le R\le\frac{2z^{97}}{97(1-z^2)}.
\tag{A29}
\]

这给所有 $\ell_2$ 的上下界。端点 $p_-=11/100$ 的严格结果为

\[
\begin{aligned}
h_{XZ}(p_-)&\in[0.13690827241757326408,\ 0.13690827241757326409],\\
h_Y(p_-)&\in[0.15405543169491689690,\ 0.15405543169491689691].
\end{aligned}
\tag{A30}
\]

两者严格大于 $1/8$。由 (A21) 的退化损失凹性，Hessian 随 $p$ 单调增加，故 (A24) 在整个 $I_0$ 成立。$\Omega$ 梯度为零且 Hessian 正定，有限维 Taylor 定理说明它是严格局部极小。定理得证。

复核只需标准库：`python3 research_round13/variation/certify_k4_curvature.py`。浮点特征值没有参与该证书。证书不是独立同行评审；全区间结论还依赖文中已展示的解析单调性与对称性论证。

## 8. 与最终闭合命题的精确接口

从 (A16) 可选一个实际、无 oracle 的共同对象 $\mathfrak T_\lambda,V_\lambda$。如果未来对所有相关近最优输入能构造外部局部 $\sigma_i$，并证明

\[
t_{12}(\rho)-t_K(\sigma_1)-t_K(\sigma_2)
\le C_n V_\lambda(\rho)+r_n(p),
\tag{A31}
\]

则 $\varepsilon_n$ 近最优性与 $u\le2a_n$ 确实推出

\[
\mathcal G_n(p)\le r_n(p)+(C_n+1)\varepsilon_n.
\tag{A32}
\]

(A31) 未被本分支证明。特别，不能用“镜像算法会增加分数”代替 (A31)，也不能从小 $V$ 推导小优化间隙。定理 A4 已反驳一个面向全部输入的无条件全局残差误差界；独立审查分支还给出正得分的大块支持固定点，说明只删掉负得分输入也不足以排除支持陷阱。

真正剩余的数学任务是：在外部局部基线尚未支付、且可能决定联合最优值的输入上，利用实际权重和完整算子结构证明 (A31)，或者构造另一种有限重编码并给相应支付定理。当前有限改进及谱正规化为这项任务提供了合法接口，但没有替代它。
