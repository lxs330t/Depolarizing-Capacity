# R21: 完整环境的序结构、二次度量与有标记恢复

本节是有限维信道的直接代数推导，不以任何未知容量、优化器正则性或泄漏收敛速度为前提。它用于排除过强的度量收缩桥梁，不能替代所需的 Umegaki 熵与带符号优化比较。所有对数为二进制。

## R21.1 满 Choi 秩的补信道是完全序嵌入

设 $\Phi:\mathcal B(A)\to\mathcal B(B)$ 是 CPTP，$r=\dim A$、$d=\dim B$。采用不归一化 Choi 矩阵及输出在前的向量化约定：

\[
J_\Phi=\sum_{a,a'}\Phi(|a\rangle\langle a'|)\otimes|a\rangle\langle a'|.
\tag{R21.1}
\]

假设 $J_\Phi>0$。选择最小 Kraus 族 $K_i:A\to B$，$i=1,\ldots,dr$，并定义方阵

\[
T_{(b,a),i}=\overline{(K_i)_{b,a}}.
\tag{R21.2}
\]

满 Choi 秩等价于 $T$ 可逆。真补信道在这一环境基中为

\[
\begin{aligned}
[\Phi^c(X)]_{ij}
&=\operatorname{Tr}(K_iXK_j^\dagger)\\
&=\sum_{b,a,a'}(K_i)_{ba}X_{aa'}\overline{(K_j)_{ba'}}\\
&=[T^\dagger(I_B\otimes X)T]_{ij}.
\end{aligned}
\tag{R21.3}
\]

注意 $TT^\dagger=\overline{J_\Phi}$，且迹保持给出

\[
\operatorname{Tr}_B(TT^\dagger)=I_A.
\tag{R21.4}
\]

因此，对所有 Hermitian $X$，可逆合同变换及 $I_B\otimes X$ 的谱意味着

\[
\Phi^c(X)\succeq0\quad\Longleftrightarrow\quad X\succeq0.
\tag{R21.5}
\]

同一证明可张量任意有限维参考 $R$，仅需重排 $R,B,A$ 次序。因此是完全序嵌入；它不声称逆映射在整个环境矩阵代数上迹保持。

由 max 相对熵的序定义（允许值 $+\infty$）立即得到

\[
\boxed{D_{\max}(\Phi^c(\rho)\Vert\Phi^c(\sigma))
=D_{\max}(\rho\Vert\sigma).}
\tag{R21.6}
\]

这一等式也对 $\mathrm{id}_R\otimes\Phi^c$ 成立，且允许奇异输入态；奇异态无需连续性假设，因为正性序完全等价。

## R21.2 完整环境保留 RLD 二次型

对 $\sigma>0$ 及 Hermitian $\delta$，由 (R21.3) 可得

\[
[\Phi^c(\sigma)]^{-1}
=T^{-1}(I_B\otimes\sigma^{-1})T^{-\dagger}.
\tag{R21.7}
\]

代入并循环移动迹，

\[
\begin{aligned}
\operatorname{Tr}\bigl[\Phi^c(\delta)[\Phi^c(\sigma)]^{-1}\Phi^c(\delta)\bigr]
&=\operatorname{Tr}\bigl[T^\dagger(I_B\otimes\delta\sigma^{-1}\delta)T\bigr]\\
&=\operatorname{Tr}\bigl[(\operatorname{Tr}_BTT^\dagger)\delta\sigma^{-1}\delta\bigr]\\
&=\boxed{\operatorname{Tr}(\delta\sigma^{-1}\delta)}.
\end{aligned}
\tag{R21.8}
\]

特别地，取 $\delta=\rho-\sigma$，RLD $\chi^2$ 散度精确保留；同样对完整参考系统成立。本节的二次型定义没有文献中某些度量约定的 $1/2$ 系数。

这**不等于** Umegaki 相对熵保留，也不等于无条件确定性可恢复。RLD 是端点度量；Gao--Li--Marvian--Rouzé, arXiv:2302.02341, Remark 4.8 明确区分了 regular 度量与 RLD 的可恢复性结论。本节直接证明所用等式，不借用不适用的等号恢复定理。

## R21.3 有标记完美恢复的精确 SDP

定义 $q_*(\Phi^c)$ 为所有完全正、迹不增加映射 $\mathcal R:E\to A$ 中满足

\[
\mathcal R\circ\Phi^c=q\,\mathrm{id}_A
\tag{R21.9}
\]

的最大 $q$。它是一个输入态无关的成功概率；失败分支不要求恢复。

补信道的一组 Kraus 算子为 $M_b=T^\dagger(|b\rangle\otimes I_A)$。设 $R_l$ 为恢复映射的 Kraus 算子。因 $q\,\mathrm{id}$ 的 Choi 矩阵秩为一，对每个 $l,b$ 必有

\[
R_lM_b=c_{lb}I_A.
\tag{R21.10}
\]

这是因为正半定秩一矩阵的任意正半定秩一分解，各向量都位于同一直线。于是存在行向量 $\langle v_l|$ 使

\[
R_lT^\dagger=\langle v_l|_B\otimes I_A,
\qquad
q=\sum_{l,b}|c_{lb}|^2=\operatorname{Tr}Z_B,
\quad
Z_B=\sum_l|v_l\rangle\langle v_l|\succeq0.
\tag{R21.11}
\]

迹不增加条件等价于

\[
\sum_lR_l^\dagger R_l
=T^{-1}(Z_B\otimes I_A)T^{-\dagger}\preceq I_E
\quad\Longleftrightarrow\quad Z_B\otimes I_A\preceq TT^\dagger.
\tag{R21.12}
\]

反过来，任意可行 $Z_B$ 分解成上述向量即可构造恢复映射。因此

\[
\boxed{q_*(\Phi^c)=\max_{Z_B\succeq0}\{\operatorname{Tr}Z_B:
Z_B\otimes I_A\preceq\overline{J_\Phi}\}.}
\tag{R21.13}
\]

对不等式取复共轭，置 $W_B=\overline Z_B$：

\[
q_*(\Phi^c)=\max_{W_B\succeq0}\{\operatorname{Tr}W_B:
W_B\otimes I_A\preceq J_\Phi\}.
\tag{R21.14}
\]

它恰是 $\Phi$ 中最大**正态 replacer 子信道权重**：$\Phi=q\mathcal R_\omega+(1-q)\Psi$，$\omega\succeq0$、$\operatorname{Tr}\omega=1$，$\Psi$ CPTP。与 George--Hirche--Nuradha--Wilde, arXiv:2503.22823 式 (3.25) 的 $\alpha_+$ 一致。该文主要的 $\alpha$ 允许 Hermitian quasi-state，**不可**将二者混同，也不在这里借用 $\alpha$ 的全部张量化性质。

式 (R21.14) 的最大值存在：可行集闭且 $0\le\operatorname{Tr}W\le1$。满 Choi 秩给出严格正的可行 $W$。

## R21.4 对实际 $K_{n,p}$ 的适用与限制

令 $c=(4p/3)^n$，$0<p<3/4$。单 qubit 分解为

\[
\mathcal N_p=\eta_p\,\mathrm{id}+(1-\eta_p)\mathcal R_{I_2/2},
\quad \eta_p=1-4p/3.
\tag{R21.15}
\]

张量积中所有位置都选择 replacer 的分支给出

\[
K_{n,p}=c\,\mathcal R_{I_{2^n}/2^n}+(1-c)\Psi_{n,p},
\quad
J_{K_{n,p}}\succeq(c/2^n)I_{B_n}\otimes I_{A_n}>0.
\tag{R21.16}
\]

故上述完全 $D_{\max}$ 保留及 RLD 保留对实际完整 singlet 输入与真实全环境均成立，且

\[
q_*(K_{n,p}^c)\ge(4p/3)^n>0.
\tag{R21.17}
\]

实际 Pauli Stinespring 环境可以比最小环境大；二者通过固定支持等距嵌入相连。因而结论不丢弃噪声路径、重数或参考相干。只是在不影响散度的固定公共支持上写出可逆 $T$。

概率下界指数小，不能用于产生需要的次线性泄漏下界。恰恰相反，(R21.6)--(R21.8) 表明：不能把完整环境替换成带统一严格收缩系数的 $D_{\max}$ 或 RLD 近似。在近无噪声情形，极少的环境分支足以保存极端序信息，Umegaki 熵却对分支权重进行平均。最终 $G_n$ 仍需要这种**加权平均与局部重新优化共同约束**，本节未证明其累计上界。

## R21.5 maximal 散度与 Umegaki 缺口的精确区分

为说明二次型不是孤立巧合，令 $g$ 在相关有限谱上连续，并定义 maximal 透视量

\[
\widehat D_g(\rho\Vert\sigma)
=\operatorname{Tr}\sigma\,g(\sigma^{-1/2}\rho\sigma^{-1/2}),\qquad \sigma>0.
\tag{R21.18}
\]

令 $\sigma_E=\Phi^c(\sigma)$ 及
$U=(I_B\otimes\sqrt\sigma)T\sigma_E^{-1/2}$。由 (R21.3)，$U^\dagger U=I$，方阵可逆性又给出 $UU^\dagger=I$。因此

\[
\sigma_E^{-1/2}\Phi^c(\rho)\sigma_E^{-1/2}
=U^\dagger(I_B\otimes\sigma^{-1/2}\rho\sigma^{-1/2})U.
\tag{R21.19}
\]

用函数演算及 (R21.4) 取加权迹：

\[
\begin{aligned}
\widehat D_g(\Phi^c\rho\Vert\Phi^c\sigma)
&=\operatorname{Tr}\big[(I\otimes\sqrt\sigma)TT^\dagger(I\otimes\sqrt\sigma)
(I\otimes g(\sigma^{-1/2}\rho\sigma^{-1/2}))\big]\\
&=\widehat D_g(\rho\Vert\sigma).
\end{aligned}
\tag{R21.20}
\]

同样可保留任意参考。一般 maximal 散度等号与二次等号之间的关系已见 Hiai--Mosonyi, arXiv:1604.03089, Theorem 3.34；本处是满 Choi 秩补信道的直接实现与适用性核验，不作一般散度理论的优先性声明。

特别取 $g(x)=x\log_2x$（$g(0)=0$），记相应 Belavkin--Staszewski 量为 $\widehat D_{\rm BS}$。它大于等于 Umegaki $D$，这一点也有直接证明：设 $X=\sigma^{-1/2}\rho\sigma^{-1/2}=\sum_jx_jP_j$，令 $q_j=\operatorname{Tr}\sigma P_j$、$p_j=x_jq_j$。将经典标签 $j$ 制备为 $\sigma^{1/2}P_j\sigma^{1/2}/q_j$，同一 CPTP 映射分别把 $p,q$ 送到 $\rho,\sigma$。DPI 给出

\[
D(\rho\Vert\sigma)\le D(p\Vert q)=\sum_jq_jx_j\log_2x_j
=\widehat D_{\rm BS}(\rho\Vert\sigma).
\tag{R21.21}
\]

记 $\mathfrak a(\rho,\sigma)=\widehat D_{\rm BS}(\rho\Vert\sigma)-D(\rho\Vert\sigma)\ge0$，则

\[
\boxed{D(\rho\Vert\sigma)-D(\Phi^c\rho\Vert\Phi^c\sigma)
=\mathfrak a(\Phi^c\rho,\Phi^c\sigma)-\mathfrak a(\rho,\sigma).}
\tag{R21.22}
\]

这是实际环境中 Umegaki 收缩与端点度量不收缩如何共存的精确字典。它没有给出右侧的维数无关界，更不等于 $G_n$ 的上界；其价值在于排除将两种几何混用。

## R21.6 稀有恢复分支给出的泄漏下界很弱

将成功恢复映射补成带成功/失败标记的 CPTP 映射。对 $RA$ 的全纯化，成功标记的概率为输入无关的 $q$，成功时恢复完整 $RA$；失败标记的参考边缘也仍为 $\rho_R$。互信息的 flagged 分解及 DPI 因而给出

\[
I(R:E)\ge q\,I(R:A)=2qS(\rho)\ge2(4p/3)^nS(\rho).
\tag{R21.23}
\]

它严格排除混态的零泄漏，但随块长指数退化，不能支撑所需的有效尾界。沿用本项目 $R=Q$ 的操作归约，普通 coherent-information 可达性已给出
$R\ge I_c(\rho,K_{n,p})/n=[t_K(\rho)+I(R:E)]/n$。
因此有限块正得分不可能精确达到最终正容量，这一定性判断不应被包装成新的容量公式。B21 的硬 parity 证明提供了更具体的事实：完全在同一个 $t$ 优化问题内部，即可用显式有限块扩张获得常数严格增益。

## 证书边界

配套脚本使用实际 $K_{4,p}$ 的最小环境及一个额外参考 qubit，核验完全序散度、RLD、heralded 恢复与迹不增加。数值核验仅检验实现约定和固定实例；所有维数、所有 $p$ 的断言由以上代数证明。
