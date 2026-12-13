# 本轮结论与最终目标的距离

本轮继续研究单向 Alice 到 Bob 的 tight $\sup m/n$。**最终 tight rate 尚未证明，也没有得到新的最优容量数值区间。** 已闭合的主要问题是：一个此前仍可能成立的通用局部化方案，实际上在真实退极化 singlet 码上存在不可消除的线性间隙；同时可以把最终所需的统一尾界改成更弱的累计路径条件。两项结论改变后续主攻命题，而不是把同一个未证不等式换名。

报告的前半部分用中文给出对象、结论、关键推导和研究安排；后附四个分支与主控的完整推导原文。标准库精确证书与独立 NumPy 诊断分别标明；它们没有替代全块长数学证明。此为内部协作研究记录，不是外部同行评审，也不主张文献优先权。

## 1. 符号、噪声与主命题

全篇信息量以 bit 计，$\log=\log_2$；$\ln$ 是自然对数。$p$ 表示**总非单位 Pauli 错误概率**：

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad \eta_p=1-\frac{4p}{3}.
\]

固定偶数 $n\ge4$，$A_n=M_{n,0}$ 为完整 singlet 重数空间，$d_n=\mathrm{Cat}_{n/2}$；$V_n$ 是其物理等距嵌入，

\[
K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\]

联合输入是 $A_n\otimes A_n$，不能替换成整个 $A_{2n}$。$R$ 为输入的完整纯化参考，$B$ 为 Bob 输出，$E$ 为真实互补输出。定义

\[
\delta_K(\tau)=I(R:E),\qquad
t_K(\tau)=2I_c(\tau,K)-S(\tau)=S(\tau)-2\delta_K(\tau).
\tag{O1}
\]

最后等式由纯化输出 $RBE$ 的纯性推出：$I(R:E)=S(\tau)+S(E)-S(B)$。若 $P$ 是秩 $D$ 的投影，记 $\pi_P=P/D$，则 $t_K(\pi_P)=\log D-2\delta_K(\pi_P)$。

取

\[
k_n=\left\lfloor\frac{\sqrt n}{8\lceil\log_2(6n)\rceil}\right\rfloor.
\]

合法 exact-$k_n$ 码满足物理 Knill--Laflamme 条件 $Q E^\dagger FQ=c_{EF}Q$，对所有权重至多 $k_n$ 的 Pauli 错误成立，包含简并码。联合错误权重计算在全部 $2n$ 个位置上。

令 $b_n^k$ 为合法局部平坦码的最优 $t$，$T_n^k$ 为合法联合平坦码的最优 $t$，$F_n^k=T_n^k-2b_n^k$。此前的主命题 M 要求：对每个联合合法 $P$，存在两个合法局部码 $Q_1,Q_2$，使

\[
2\delta_p(P)+t_p(Q_1)+t_p(Q_2)\ge\log D-r_I(n),
\qquad p\in I\Subset(0,1/4),
\tag{O2}
\]

量词是 $\forall p\in I\ \forall P\ \exists Q_1,Q_2$：比较码可依赖 $p,P$，$r_I$ 独立于二者，并有显式可求和的归一化几何尾。它等价于 $F_n^k\le r_I(n)$。

后文整理成本所用的量为

\[
B_{L,k}=\sum_{w=0}^{\min(2k,L)}3^w\binom Lw,\qquad
g(1)=0,\quad g(s)=s^2h_2(s^{-2})\ (s>1),\qquad
c_d\le\log_2(1+\ln d),
\]

其中 $h_2(x)=-x\log_2x-(1-x)\log_2(1-x)$，端点用连续延拓。

继承的正规形归约给出

\[
\mathcal G_n(p)\le F_n^k(p)+\epsilon_n,
\quad \epsilon_n\le\tfrac12\sqrt n+3\log_2(n+1)+3,
\tag{O3}
\]

其中 $a_n=\max_\tau t_{K_{n,p}}(\tau)$，$\mathcal G_n=\max_\tau t_{K_{n,p}^{\otimes2}}(\tau)-2a_n$。本轮保留这些经过先前审查的操作归约作为前提；没有重新声称完成所有历史证明。

## 2. 主结果：所有正交分解都无法修补一个具体的局部化模板

**定理。** 令 $I_0=[11/100,3/25]$、$n=4m$。对每个整数 $m\ge2^{24}$，存在同一组不依赖 $p\in I_0$ 的联合 exact-$k_n$ 码 $P_m\subseteq A_n\otimes A_n$，满足

\[
\boxed{\frac n{64}\le t_{12,p}(\pi_{P_m})\le\frac n{32}.}
\tag{O4}
\]

但对**任意**非零子投影 $P'\le P_m$，其两个局部边缘 $\tau_i=\operatorname{Tr}_{\bar i}\pi_{P'}$ 都满足

\[
S(\tau_i)\ge m-3,\qquad
t_{K_{n,p}}(\tau_i)\le-\frac m8+9<0.
\tag{O5}
\]

因此，若对子码只使用上一轮的“边缘得分整理加纯态零基线”

\[
u_j^{\rm mar}=\max\{0,t_K(\tau_{j,1})+t_K(\tau_{j,2})
-2c_{d_n}-2g(B_{n,k_n})\},
\]

则对每个正交分解 $P_m=\bigoplus_jP_j$ 都有 $u_j^{\rm mar}=0$。保留所有负子块得分和真实 Holevo 项，也仍有精确恒等式

\[
\begin{aligned}
&\sum_j\lambda_j[t_{12}(\pi_{P_j})-u_j^{\rm mar}]
 +2\chi_B-2\chi_E-H(J)\\
&\hspace{15mm}=t_{12}(\pi_{P_m})-\sum_j\lambda_j u_j^{\rm mar}
\ge n/64.
\end{aligned}
\tag{O6}
\]

这里 $\lambda_j=\operatorname{rank}P_j/\operatorname{rank}P_m$，$J$ 是输入子码标签，$\chi_B=I(J:B)$、$\chi_E=I(J:E)$。它不是噪声位置旗标。**即使允许搜索所有正交分解，这个模板也有线性间隙。**

同一族码却存在外部重选的合法局部 $Q_m$，满足

\[
\boxed{2t_{K_{n,p}}(\pi_{Q_m})\ge n/32
\ge t_{12,p}(\pi_{P_m}).}
\tag{O7}
\]

所以主命题 M 在这族码上以 $r=0$ 成立。定理反驳的是**依赖边缘得分的全覆盖模板**，并没有反驳 M；允许任意外部比较码的有符号分解恒等式也没有被反驳。

还须限定其对最终优化的作用：这是一族保守低率码，并未证明它接近容量最优。若先用已知的外部局部码基线排除低得分输入，再只在剩余高得分区寻找分解，本定理没有否定该组合方案。它闭合的是一个通用模板的适用性判断；尚未给近最优输入的增益提供新的有效上界。

### 2.1 实际种子、连续参数证书与构造逻辑

取实际四-spin singlet 通道 $C_p=K_{4,p}$，$\Omega=I_2/2$。全参数精确谱恒等式及两个端点的有理对数区间证明

\[
\frac13<I_c(\Omega,C_p)<\frac7{16},\qquad
-\frac13<t_{C_p}(\Omega)<-\frac18,
\quad p\in I_0.
\tag{O8}
\]

这不是内部单点采样：谱是退极化收缩参数的四次多项式恒等式，由精确矩阵投影证明；端点严格区间加上物理退化单调性覆盖整个 $I_0$。本轮使用 $K_4$ 仅作为构造一个全块长反例族的固定实际种子，不用它判断最终容量。

对最强噪声端点 $p_+=3/25$，在 $C_{p_+}^{\otimes L}$ 的全部逻辑输入上选 Haar 随机码，维数 $s=2^{\lfloor LR\rfloor}$。完整参考的二阶矩、Bob 与真实环境的典型投影给

\[
\mathbb E\left\|\rho_{RE}-\pi_R\otimes\omega_E^{\otimes L}\right\|_1
\le 8e^{-L/262144}
 +2^{-L(I_c-1/16-R)/2}.
\tag{O9}
\]

全部常数的推导见附录 D3；典型投影只是证明工具，不给实际协议免费后选择。令 $R=1/16$、$L=2m$，可同时满足良好完整参考解耦与“每个纯向量跨 $m:m$ 切分的纠缠熵至少 $m-3$”的 Haar 子空间事件。后一个事件使用 Hayden--Leung--Winter 的定量定理，概率界与底数换算均列在附录。

随后用已证 exact-KL 近得分抽取，损失至多 $g(B_{2n,k_n})=O(\sqrt n)$。抽取的是子空间，所以保留所有向量的高纠缠性质。对任意子码边缘，由 $S_4^m$ 的不可约乘积协变性，

\[
\begin{aligned}
t_{C_p^{\otimes m}}(\tau)-m t_{C_p}(\Omega)
&=D(\tau\Vert\Omega^{\otimes m})-2D_B+2D_E\\
&\le3[m-S(\tau)]\le9.
\end{aligned}
\tag{O10}
\]

结合 (O8) 得 (O5)。外部局部码则用 $R=1/8$、$L=m$ 的同一完整参考 Haar 估计，再做相同全局 $k_n$ 的合法抽取，得到 (O7)。这些是定量存在性证明，没有断言能高效搜索编码器。对较小 $p$，最强端点的码仍好，因而同一选择在整个区间有效。

**物理含义。** 联合码可以把可传输量子信息藏在两个高熵、低得分边缘之间。边缘看起来像糟糕输入，不意味着该半物理信道本身没有好编码。最终 converse 必须允许发现新的局部编码，或直接支付这种隐藏相关；反复细分原码不能代替这一步。

## 3. 全块长完整参考泄漏证书

令 $\varphi(x)=x\ln x-x+1$，定义显式系数

\[
c_p=\frac{\varphi(4-4p)}{\varphi(4)},\qquad \varphi(4)=4\ln4-3.
\tag{O11}
\]

对任意长度 $L$ 的实际平坦物理码，完整参考与真实环境满足

\[
\boxed{\delta_p(P)\ge\max\{0,(2-c_p)\log D-c_pL\}.}
\tag{O12}
\]

它不要求稳定子、无简并或低秩，可直接并入现有泄漏证书的最大值。这是对本项目可用证书的补充，不声称比文献最佳容量上界更好。

推导的关键是完整参考版本，而非无参考范数收缩。对任意量子 $R$，单 qubit 条件期望 $E_A\rho=\rho_R\otimes I_A/2$ 满足 $\rho\le4E_A\rho$。BKM 阶比较和反向 Chebyshev 积分证明，对态 $\rho,\sigma$、$C>1$、$0\le\eta\le1$，若 $\rho\le C\sigma$，则

\[
D(\eta\rho+(1-\eta)\sigma\Vert\sigma)
\le\frac{\varphi(1+\eta(C-1))}{\varphi(C)}D(\rho\Vert\sigma).
\tag{O13}
\]

此处是 Gao--Zhao 凸性比工具的自含重建，不主张新的比较定理。取 $C=4$，再利用量子条件期望的精确相对熵链式分解，逐位点得到

\[
D((\operatorname{id}_R\otimes\mathcal N_p^{\otimes L})\rho
\Vert\rho_R\otimes I/2^L)
\le c_pD(\rho\Vert\rho_R\otimes I/2^L).
\tag{O14}
\]

对平坦码的纯化，输入右侧是 $c_p(L+\log D)$；左侧至少 $I(R:B)$，而 $I(R:B)+I(R:E)=2\log D$。这就推出 (O12)。附录 A-B 给出所有支持、非交换阶比较与张量化步骤。

联合长度 $L=2n$ 时，假设有违反 $t_{12}\le2b_n^k+r$ 的码，它必须处于更窄的秩窗口

\[
2b_n^k+r<\log D<
\frac{4c_pn-2b_n^k-r}{3-2c_p}.
\tag{O15}
\]

但尚未证明该窗口为空，也未得到有效次线性余项。因此 (O12) 还不是最终 converse。

## 4. 正确的函数—算子字典，以及不能跨过的范数转换

令 $W:\mathbb C^D\to(\mathbb C^2)^{\otimes L}$ 为物理码等距映射。$U$ 遍历 Hermitian、无整体相位的 Pauli 字，归一化为 $\operatorname{Tr}(U^\dagger V)=2^L\delta_{UV}$；$\|\cdot\|_2$ 为未归一化 Hilbert--Schmidt 范数。定义非负中心化压缩量

\[
C_U(P)=\left\|W^\dagger UW-\frac{\operatorname{Tr}(PU)}D I_D\right\|_2^2,
\qquad C_w(P)=\sum_{|U|=w}C_U(P).
\tag{O16}
\]

exact-$k$ 意味着 $C_w=0$ 对 $w\le2k$ 成立，且

\[
\sum_wC_w=2^L(D^2-1).
\]

保留完整参考的相关差 $Z_B=\rho_{RB}-\pi_R\otimes\rho_B$、$Z_E=\rho_{RE}-\pi_R\otimes\rho_E$ 满足两个精确全阶核公式：

\[
\boxed{\|Z_B\|_2^2=\frac1{2^LD^2}\sum_w\eta_p^{2w}C_w(P),}
\tag{O17}
\]

\[
\boxed{\|Z_E\|_2^2=\frac1{D^2}\sum_w(1-s_p)^{L-w}(s_p/3)^wC_w(P),
\quad s_p=2p-\frac{4p^2}{3}.}
\tag{O18}
\]

第二式来自两个独立真实 Pauli 错误的差分分布，包含全部误差权重与同一 $W$ 的共同压缩约束。它们是严格二阶矩字典；还没有把 Umegaki 熵变成仅由这一个多项式决定的量。

更精确地，exact-KL 使每个中心化逻辑算子及其任意参考系数的低 Pauli 次数为零，故 Hilbert--Schmidt 范数具有 $\eta_p^{2k+1}$ 衰减。另考虑一个具体的**无参考**范数估计链条：假设 $D\ge2$、$k\ge1$、$L\ge4k$，逻辑无迹算子 $X$ 取等数正负特征值的平坦谱（偶数 $D$ 时特征值为 $\pm2/D$）。普通超收缩加秩转换产生的因子为

\[
\left(\frac\eta\theta\right)^{2k+1}
2^{\Delta\theta^2/(1+\theta^2)},\quad
\eta\le\theta\le1,\quad \Delta=L-\log D\ge4k.
\tag{O19}
\]

在上述条件下，对全部 $0\le p\le1/4$，该因子严格大于 $1$。奇数 $D$ 改取秩 $D-1$ 的平衡谱，因子只会更大。证明将其对数除以 $2k+1$，下界为

\[
F(\theta)=\ln(2/3)-\ln\theta+\tfrac43\ln2\frac{\theta^2}{1+\theta^2}
\ge F(1)=\ln(2^{5/3}/3)>0,
\]

最后一步等价于精确整数不等式 $32>27$。这里排除的是**这个具体的无权范数链条**，不是全部超收缩或 CV 技术。实际正率 singlet 好码还直接反驳了把上述高次数衰减指数照搬成完整相对熵收缩系数的做法。

另有简单但重要的代数事实：对每个 $W$，

\[
\operatorname{span}\{W^\dagger UW:U\text{ 为全部 Pauli 字}\}=M_D.
\tag{O20}
\]

因为把 $WXW^\dagger$ 展开成物理 Pauli 基再压缩，就恢复任意逻辑 $X$。故完整精确误差代数的中心总是标量。表示论/CV 下一步要研究**带真实权重的近似结构与对数度量**，不能等待这个精确中心自动给出非平凡分块。

## 5. 最终尾界可以采用更弱的累计形式

定义完整 singlet 最优 $a_n$ 的精确 dyadic 增益

\[
D_j(p)=\frac{a_{2^{j+1}n_0}(p)-2a_{2^jn_0}(p)}{2^{j+1}n_0}\ge0.
\]

注意这里 $a_{2n}$ 优化整个 $A_{2n}$，而 $\mathcal G_n$ 只优化 $A_n\otimes A_n$，两者不能混同。由继承的操作极限 $R(p)=\lim a_n(p)/n$，精确望远镜恒等式是

\[
\boxed{R(p)-\frac{a_{2^Jn_0}(p)}{2^Jn_0}=\sum_{j\ge J}D_j(p).}
\tag{O21}
\]

最终统一近似所需的是控制 $\sup_{p\in I}\sum_{j\ge J}D_j(p)$；先逐项取 $\sup_p$ 得到的 $\sum_j\sup_pD_j(p)$ 是更强要求。

附录 C 构造了完全可计算的非负超可加族，具有噪声单调性、统一 Lipschitz 界、精确端点和简单多项式极限，且有效一致收敛，但后一个级数发散。它是抽象逻辑反例，不是物理退极化码反例。它证明不能仅凭这些一般性质把逐尺度最坏参数包络当成必要条件。

更贴近实际 singlet fusion：继承的子块长 $m(L)$ 满足

\[
L/2\le m(L)\le L/2+5\sqrt{L\log_2(L+1)},
\]

\[
a_L(p)\le2a_{m(L)}(p)+27\sqrt{L\log_2(L+1)}+\mathcal G_{m(L)}(p).
\]

若有显式非负证书 $g(n,p)\ge\mathcal G_n(p)$，沿 $L_{i+1}=m(L_i)$ 下降直到 $L_q\in[N,2N]$，只需证明

\[
\boxed{\sup_{p\in I}\sup_{L_0>2N}
\sum_{i<q}\frac{g(m(L_i),p)}{L_i}\le E_g(N)\longrightarrow0
\quad\text{有效}.}
\tag{O22}
\]

由 $a_m/m\le1$ 正规化并迭代，得到真正的容量括区

\[
R_N(p)\le R(p)\le R_N(p)+E_{\rm fus}(N)+E_g(N),
\quad R_N=\max_{N\le r\le2N,\ r\text{ 偶}}a_r/r,
\tag{O23}
\]

其中 $E_{\rm fus}$ 有完全显式的 $O(\sqrt{\log N/N})$ 常数，见附录 C。(O22) 已被证明是充分条件，但尚未为实际信道构造出 $g$ 及其有效尾。

一个具体的非循环候选是显式势函数 $W\ge0$：

\[
\frac{g(m(L),p)}L\le W(m(L),p)-W(L,p),\qquad
\sup_{p,\,n\ge N}W(n,p)\le w(N)\to0.
\tag{O24}
\]

那么路径成本望远镜相消，$E_g(N)\le w(N)$。用未知 $R-a_n/n$ 定义 $W$ 并不算证明；需要从真实算子、谱或可认证局部比较构造它。

## 6. 有效数值 tight 与解析 tight 公式仍有区别

在继承的固定块可计算性与显式参数连续性前提下，附录 C 严格证明：容量函数统一可计算、存在对同一容量完备的可计算上界层级、有限块具有有效一致收敛模数、(O21) 的统一累计尾可计算，这四者等价。这个结论是有效 Fekete 理论在本问题中的定量展开，不能据此宣告本信道容量已可计算。

因此有两条可继续闭合的路：证明 (O22)，或构造一套确实收敛到同一单向容量的上界层级。仅仅改进 PPT、双向辅助、退化扩展等松弛的有限优化精度，不证明该层级的完备性。附录 C 还给出实际参数区间内双向蒸馏与单向目标的严格间隙，具体说明一大类双向上界层级不可能自动 tight。

具体地，令 $\rho_p=(\operatorname{id}\otimes\mathcal N_p)(\Phi_2)$。在实际紧区间

\[
I_*=[1999/8000,19999/80000]\Subset(0,1/4),
\]

可严格认证

\[
D_{\leftrightarrow}(\rho_p)>1/400,
\qquad R(p)=D_{\to}(\rho_p)\le1/2000.
\tag{O25}
\]

前一式在 $p=1/4$ 的 Bell fidelity $3/4$ 上做两轮 BBPSSW，得到 fidelity $1525/1844$、保留率 $2305/16848>1/8$，再用严格熵界认证 hashing rate $>1/50$，最后由 Bob 局部退化推广；后一式来自已知 no-cloning 直线 $R\le1-4p$。所以若某层级每一层都满足 $U_s\ge D_{\leftrightarrow}$，它对本单向目标始终留下 $>1/500$ 的间隙。此结论要求核对层级确实上界双向蒸馏，不能泛指所有 SDP。完整 Bell 分支、成功概率与有理常数证明附后。

即使获得有效容量括区，也还需要匹配可达构造，才能识别一个解析的最终 tight 公式。当前没有完成这一层。

## 7. 下一轮应集中攻什么

主攻应收缩为：**利用真实全阶误差几何，构造允许外部局部码重优化的累计补偿证书。** 不再把“所有码都能靠边缘分解支付”当成待证明覆盖定理，因为本轮已反驳它。

建议四路继续围绕同一可接合对象工作：

| 分支 | 核心任务 | 成功判据 |
|---|---|---|
| A：熵权重与全阶核 | 将 (O17)--(O18) 提升到支持受控的 BKM/相对熵比较，保留局部松弛 | 得到能支付实际最优增益的有符号不等式；不能只给 HS 衰减 |
| B：外部局部重优化 | 对边缘为负但联合为正的输入，构造新的局部码或非循环参考库 | 合法码、同一个 $k_n$、明确得分及误差；不要求码在 $P$ 内 |
| C：累计势与尾界 | 构造 (O24) 的可认证势或直接证明 (O22) | 沿真实移位 fusion 路径有效衰减，保留同一个 $p$ |
| D：独立审查 | 攻击权重到熵的转换、比较码资源与层级完备性 | 严格反例或独立证明，逐项核对量词和常数 |

主控的停止准则应是：新结果是否缩小了**所有潜在近最优码**尚未覆盖的集合，或是否首次给出一个实际可计算的容量上括区误差。若只把第二矩算得更精确、再增加低阶例子，或给现有模板加更多分解标签，而没有通过上述判据，就不能记作最终 tight bound 的闭合推进。

\newpage
# 完整推导附录的阅读说明

以下依次收录 A（算子与完整熵证书）、B（实际种子谱与局部码）、D（所有分解方法间隙）、C（有效尾与替代 converse）、主控（完整代数与带权单射性）。附录保留各分支原始公式编号，便于与可复核源码及审查记录对应。引用的一手工具均在各分支开头列出准确位置；无法直接应用的文献同样标明边界。

本轮新增结论与继承前提的区别、内部审查状态和复现命令，另见同包的中文 README、研究账本和验证记录。
