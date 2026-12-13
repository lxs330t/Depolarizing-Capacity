# 本轮结论与最终目标的距离

本轮继续研究单向 Alice 到 Bob 的 tight $\sup m/n$。**最终 tight rate 尚未证明，也没有得到新的最优容量数值区间。** 已闭合的主要问题是：一个此前仍可能成立的通用局部化方案，实际上在真实退极化 singlet 码上存在不可消除的线性间隙；同时可以把最终所需的统一尾界改成更弱的累计路径条件。两项结论改变后续主攻命题，而不是把同一个未证不等式换名。

报告的前半部分用中文给出对象、结论、关键推导和研究安排；后附四个分支与主控的完整推导原文。标准库精确证书与独立 NumPy 诊断分别标明；它们没有替代全块长数学证明。此为内部协作研究记录，不是外部同行评审，也不主张文献优先权。

## 符号、噪声与主命题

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

## 主结果：所有正交分解都无法修补一个具体的局部化模板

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

### 实际种子、连续参数证书与构造逻辑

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

## 全块长完整参考泄漏证书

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

## 正确的函数—算子字典，以及不能跨过的范数转换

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

## 最终尾界可以采用更弱的累计形式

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

## 有效数值 tight 与解析 tight 公式仍有区别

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

## 下一轮应集中攻什么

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


\clearpage

# Round 12 A: complete reset entropy, the correct KL Fourier object, and its dimension barrier

**Status.** The all-code effective compensation theorem M remains open. This branch supplies a new-to-project, full-reference entropy-rank leakage certificate; an exact all-order two-kernel identity for the actual Pauli channel; and two rigorous limitations of using the low-degree KL cutoff as a dimension-free entropy contraction. These are finite-block theorems, uniform over the noise interval stated below, not a new best capacity upper bound or a proof of M.

Information logarithms are base two. Natural logarithms occur only inside the explicitly defined function phi and BKM differentiation. Let L be the physical block length, H=(C^2)^tensor L, W:C^D->H an isometry, P=WW†, and pi_P=P/D. In the actual joint problem L=2n and ran W is contained in the complete singlet space A_n tensor A_n; every theorem below remains valid on that restricted domain without changing W or the reference.

The physical channel is

\[
 N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
 \qquad \eta=\eta_p=1-\frac{4p}{3}.
\tag{A1}
\]

Thus N_p=T_eta, where T_eta(X)=eta X+(1-eta)Tr(X)I/2. We work with 0<p<=1/4, hence 2/3<=eta<1. The complete flat purification is |Psi_P>=(I_R tensor W)|Phi_D>, with R=C^D. Its actual outputs are omega_RB and omega_RE, with omega_R=pi_R=I_R/D. Define

\[
 \delta_p(P)=I(R:E),\qquad
 t_p(P)=\log D-2\delta_p(P).
\tag{A2}
\]

All environments below are the true Pauli Stinespring environments. No auxiliary environment or input flag is made available for free.

## A. Literature first: what is used and what is not

1. **Li Gao and Long Zhao, Tight Entropy Contraction of Generalized Quantum Depolarization**, arXiv:2608.19685v1, 20 August 2026 (HTML dated 24 August). Sections 2.2, 3.3--3.4; Corollary 3.10; Example 4.2, equation (57). This gives the sharp order-controlled convexity ratio and its reference-complete reset application. We reconstruct below every inequality needed in this branch, including the product tensorization proof. Its results concern contraction relative to a conditional expectation, not arbitrary-pair quantum SDPI or the signed local-slack inequality in M. https://arxiv.org/html/2608.19685v1
2. **Li Gao and Cambyse Rouze, Complete entropic inequalities for quantum Markov chains**, arXiv:2102.04146v3, Section 2.3, Theorem 1.1 and Sections 3--5. This is the primary background for BKM estimates, complete indices and conditional expectations. https://arxiv.org/html/2102.04146v3
3. **Yu Cao, Counter-examples for Tensorization Property of Strong Data Processing Inequality for Quantum Divergences**, arXiv:2608.13204v1, Proposition 4 and Section 3.4. Ordinary fixed-reference Umegaki SDPI constants fail to tensorize for some channels; this does not refute tensorization of the special complete reset inequality proved here, and it does not refute depolarizing M. https://arxiv.org/html/2608.13204v1
4. **Ashley Montanaro and Tobias Osborne, Quantum boolean functions**, arXiv:0810.2435v5, Section 5 and Theorem 8.4; **Christopher King, Hypercontractivity for semigroups of unital qubit channels**, arXiv:1210.8412, Theorem 1. These supply the ordinary normalized Schatten hypercontractivity used only in Section E's explicitly delimited recipe. https://arxiv.org/pdf/0810.2435 ; https://arxiv.org/pdf/1210.8412
5. **Salman Beigi, Improved Quantum Hypercontractivity Inequality for the Qubit Depolarizing Channel**, arXiv:2105.00462v2, Theorems 2--4. Its entropy-sensitive improvements may use information beyond our standard recipe. We do not claim to rule them out; they do not by themselves prove the complete-reference local-slack inequality. https://arxiv.org/html/2105.00462v2
6. **Sebastian Stengele et al., Modified logarithmic Sobolev inequalities for CSS codes**, arXiv:2510.03090v2. Introduction, main theorem hypotheses and Sections 5--6. This uses Gibbs-state mixing/conditional expectations under spatial conditions. Arbitrary capacity-optimal singlet code projectors need not be Gibbs states satisfying those assumptions. https://arxiv.org/html/2510.03090v2

The Gaussian/continuous-variable analogy does not remove the need to preserve the centered logical-reference object in Sections C--D. No theorem about ordinary scalar functions is promoted to a complete quantum-reference assertion without proof.

## B. A self-contained complete entropy-rank leakage certificate

### B.1 An order-controlled convexity ratio

For x>0 define

\[
 \phi(x)=x\ln x-x+1,\qquad
 b_\eta(C)=\frac{\phi(1+\eta(C-1))}{\phi(C)},\quad C>1.
\tag{B1}
\]

**Lemma B1.** For states rho,sigma on a finite-dimensional common support, supp rho subset supp sigma and rho<=C sigma, C>1,

\[
 D(\eta\rho+(1-\eta)\sigma\Vert\sigma)
 \le b_\eta(C)D(\rho\Vert\sigma),\qquad 0\le\eta\le1.
\tag{B2}
\]

The formula is independent of the logarithm base used for both relative entropies.

**Proof, including the noncommutative step.** Set H=rho-sigma, rho_s=sigma+sH. On the support of sigma, rho_s>0 for 0<=s<1. With natural-log BKM form

\[
 g_X(H)=\int_0^\infty\operatorname{Tr}
 [H(X+uI)^{-1}H(X+uI)^{-1}]\,du,
\tag{B3}
\]

Frechet differentiation of log gives f(s)=D_nat(rho_s||sigma), f(0)=f'(0)=0, f''(s)=g_(rho_s)(H). Hence

\[
 f(z)=\int_0^z(z-s)g_{\rho_s}(H)\,ds.
\tag{B4}
\]

For positive definite X<=Y, the quadratic form g_X(H)>=g_Y(H). Indeed, if A=(X+uI)^-1 and B=(Y+uI)^-1, then A>=B>=0, and

\[
 A^T\otimes A-B^T\otimes B
 =(A^T-B^T)\otimes A+B^T\otimes(A-B)\succeq0.
\]

Vectorizing H proves the inequality for every u and then after integration. Also g_(cX)(H)=g_X(H)/c by substituting u=cv.

Write a=C-1. For 0<=s<t<1,

\[
 \frac{1+at}{1+as}\rho_s-\rho_t
 =\frac{t-s}{1+as}(C\sigma-\rho)\succeq0.
\tag{B5}
\]

Thus h(s)=(1+as)g_(rho_s)(H) is nondecreasing. Introduce the finite positive measure dmu(s)=(1-s)/(1+as) ds on [0,1], and

\[
 r_\eta(s)=\frac{(\eta-s)_+}{1-s}.
\]

This is nonincreasing. The reverse Chebyshev inequality follows directly from the nonpositive double integral of (h(s)-h(t))(r_eta(s)-r_eta(t)) against mu tensor mu. Therefore

\[
 \frac{f(\eta)}{f(1)}
 =\frac{\int h r_\eta\,d\mu}{\int h\,d\mu}
 \le\frac{\int r_\eta\,d\mu}{\int d\mu}.
\tag{B6}
\]

The two scalar integrals are

\[
 \int_0^z\frac{z-s}{1+as}\,ds
 =\frac{\phi(1+az)}{a^2}.
\tag{B7}
\]

Their ratio is exactly B1. If rho is rank deficient, replace it first by (1-epsilon)rho+epsilon sigma, use the same order C, and pass to epsilon down to zero by finite-dimensional entropy continuity. If rho=sigma the claim is trivial. This proves B2 without assuming the states commute. QED.

The scalar-weight proof is a derivation, not a new priority claim: it reconstructs the applicable Gao--Zhao convexity-ratio result.

### B.2 Why the complete qubit reset index is at most four

For a qubit A and an arbitrary finite reference R, define the trace-preserving conditional expectation

\[
 E_A(\rho_{RA})=\rho_R\otimes I_A/2.
\tag{B8}
\]

Pinching in a fixed orthonormal basis of A gives rho<=2 sum_i |i><i|rho|i><i|. Each diagonal R block rho_ii<=rho_R because rho_R=sum_i rho_ii. Therefore

\[
 \rho_{RA}\preceq2I_A\otimes\rho_R=4E_A(\rho_{RA}).
\tag{B9}
\]

The same argument with d basis vectors proves rho_RA<=d I_A tensor rho_R=d^2 E_A rho for a d-dimensional A. The constant four is attained by a two-qubit maximally entangled state, so no reference dimension enters.

Apply Lemma B1 with C=4 and sigma=E_A rho. Since E_A fixes rho_R and T_eta rho=eta rho+(1-eta)E_A rho,

\[
 D((\operatorname{id}_R\otimes T_\eta)\rho\Vert E_A\rho)
 \le c_p D(\rho\Vert E_A\rho),
\quad
 c_p:=b_{\eta_p}(4)=\frac{\phi(4-4p)}{4\ln4-3}.
\tag{B10}
\]

Here 1+3 eta_p=4-4p. Strict convexity of phi gives 0<c_p<eta_p<1 for 0<p<3/4. This coefficient remains valid for every additional untouched quantum system, which is the crucial completeness property.

### B.3 Finite product tensorization: the full quantum-reference chain rule

Let A_1,...,A_L be qubits, R arbitrary, E_i the reset of A_i, and E_all=E_1...E_L. Write T_i for T_eta on A_i. We prove

\[
 D((\operatorname{id}_R\otimes T_\eta^{\otimes L})\rho
     \Vert\rho_R\otimes I/2^L)
 \le c_p D(\rho\Vert\rho_R\otimes I/2^L).
\tag{B11}
\]

For a trace-preserving conditional expectation E_i and an E_i-invariant reference sigma, the exact Pythagorean chain rule is

\[
 D(\rho\Vert\sigma)
 =D(\rho\Vert E_i\rho)+D(E_i\rho\Vert\sigma).
\tag{B12}
\]

To check it, expand the relative entropies. Both log(E_i rho) and log sigma lie in the fixed algebra of E_i (including the untouched quantum systems), so their traces against rho equal their traces against E_i rho. Supports are inherited by positivity; regularization handles kernels.

Assume B11 proved for L-1 qubits and let T_rest=T_2...T_L. Applying B12 after T_1 T_rest yields

\[
\begin{aligned}
 D(T_1T_{\rm rest}\rho\Vert E_{\rm all}\rho)
 &=D(T_1T_{\rm rest}\rho\Vert E_1T_{\rm rest}\rho)
   +D(E_1T_{\rm rest}\rho\Vert E_{\rm all}\rho)\\
 &\le c_p D(T_{\rm rest}\rho\Vert E_1T_{\rm rest}\rho)
   +c_p D(E_1\rho\Vert E_{\rm all}\rho)\\
 &\le c_p[D(\rho\Vert E_1\rho)
             +D(E_1\rho\Vert E_{\rm all}\rho)]\\
 &=c_p D(\rho\Vert E_{\rm all}\rho).
\end{aligned}\tag{B13}
\]

The first term uses complete one-qubit B10, with R and all other qubits as the reference. The second uses the induction hypothesis on E_1 rho. The next line is ordinary data processing under T_rest and commutation E_1 T_rest=T_rest E_1. Thus this special tensorization is proved without assuming generic quantum SDPI tensorization. The case L=1 is B10.

### B.4 Apply the complete inequality to the actual encoded purification

For rho=Psi_P, the input relative entropy in B11 equals L+log D because Psi_P is pure and its R marginal is uniform. On Bob's actual output,

\[
 D(\omega_{RB}\Vert\pi_R\otimes I_B/2^L)
 =I(R:B)_\omega+D(\omega_B\Vert I_B/2^L)
 \ge I(R:B)_\omega.
\tag{B14}
\]

The full RBE state is pure, so I(R:B)+I(R:E)=2S(R)=2 log D. Combining B11--B14 gives the certificate

\[
 \boxed{\delta_p(P)\ge
     \max\{0,(2-c_p)\log D-c_p L\}.}
\tag{B15}
\]

Equivalently,

\[
 \boxed{t_p(P)\le2c_p L-(3-2c_p)\log D.}
\tag{B16}
\]

B15 is valid for arbitrary actual code isometries, including all degenerate exact-k codes in the complete joint singlet domain. Its coefficient is explicit throughout the whole interval; no numerical point is a proof criterion. It may be added inside the maximum defining the inherited leakage certificate ell(P,p).

For L=2n, any hypothetical violation t_p(P)>2b_n^k+r must therefore obey

\[
 2b_n^k+r<\log D
 <\frac{4c_p n-2b_n^k-r}{3-2c_p}.
\tag{B17}
\]

This can be intersected with every inherited rank window, but it does not in general make the window empty or sublinear. As an independent coding consequence, any sequence with vanishing complete leakage per physical use satisfies R<=c_p/(2-c_p). This is a generally weak capacity upper screen; no best-known-bound or priority claim is made. In particular it does not replace matching achievable constructions or the regularization-tail theorem.

### B.5 A certified strict improvement of the inherited leakage certificate, with its limited role

The new term is not merely a redundant maximum. The inherited random-copy and anti-flag certificate is

\[
 \ell_p^{\rm old}(P)=\max\{\mathcal J_{4p/3}(P),\ \log D-f_P(1-4p),\ 0\}.
\tag{B18}
\]

For every physical flat code, it obeys the universal ceiling

\[
 \ell_p^{\rm old}(P)\le4pL.
\tag{B19}
\]

Indeed, I(R:A_S)<=2|S| gives J_q<=2qL=8pL/3. Put Delta=L-log D. By data processing of D(pi_P||I/2^L)=Delta under partial trace, S(A_S)>=|S|-Delta. Consequently f_P(1-4p)>=(1-4p)L-Delta, giving log D-f_P(1-4p)<=4pL.

On the **whole** interval 0<p<=1/16 the coefficient satisfies

\[
 2(1-c_p)-4p>p/12.
\tag{B20}
\]

Here is an exact elementary verification. Put F(p)=(1-2p)phi(4)-phi(4-4p), so F(0)=0 and

\[
 F'(p)=-2\phi(4)+4\ln(4-4p)
 \ge6-4\ln(64/15)>1/8.
\]

The last inequality follows from ln(64/15)<47/32; it has the rational certificate sum_(j=0)^7 (47/32)^j/j!>64/15. Since phi(4)<3 (also certified by the positive exponential series), F(p)>p/8 implies 1-2p-c_p>p/24, proving B20.

Therefore, whenever the physical entropy deficit is Delta=L-log D,

\[
 (2-c_p)\log D-c_p L
 >4pL+pL/12-2\Delta.\tag{B21}
\]

There are legal exact-k_n examples in the actual joint singlet domain with Delta=O(sqrt n): apply the inherited first scalar-compression theorem to the entire A_n tensor A_n. It yields a joint exact-k_n projection with rank at least d_n^2/B_(2n,k_n)^2, hence

\[
 \Delta\le4\log(n+1)+2\log B_{2n,k_n}
 \le\tfrac12\sqrt n+6\log(n+1),\qquad L=2n.
\tag{B22}
\]

For a compact I=[p_-,p_+] subset (0,1/16], all even n>=max{32,(156/p_-)^2} obey log(n+1)<=sqrt n and 2Delta<=13sqrt n<=p_-L/24. On this actual exact-k_n family, B21 beats the entire old certificate by at least p_-L/24, uniformly over I.

This establishes a strict, extensive improvement of a specific leakage lower-certificate family. These near-full-rank codes are already in a class paid by the inherited covariance/entropy-deficit argument, and the comparison does not establish any improvement of the final optimized rate or solve the hard code class in M.

## C. The exact KL-to-Fourier dictionary, retaining every reference coefficient

Let U range over the Hermitian phase-free L-qubit Pauli strings, normalized by Tr(U†V)=2^L delta_UV. If P corrects every error of weight at most k, the Knill--Laflamme condition implies

\[
 W^\dagger U W=c_U I_D\quad\text{whenever }|U|\le2k.
\tag{C1}
\]

Indeed, every such U is, up to phase, a product E†F of two strings each of weight at most k.

Let Y be any operator on an arbitrary ancilla R' tensor C^D satisfying Tr_logical Y=0. Its encoded operator Z=(I tensor W)Y(I tensor W†) has matrix-valued Pauli coefficients

\[
 \widehat Z_U=2^{-L}\operatorname{Tr}_{A^L}[(I_{R'}\otimes U^\dagger)Z]
 =2^{-L}\operatorname{Tr}_{\rm logical}[(I_{R'}\otimes W^\dagger U^\dagger W)Y].
\tag{C2}
\]

Thus C1 gives widehat Z_U=0 at every degree |U|<=2k. This is the correct reference-preserving high-degree statement. It does not assert that the physical flat state pi_P has zero low-degree Pauli coefficients: c_U can be nonzero.

Parseval and the exact Pauli multipliers T_eta(U)=eta^|U| U now imply

\[
\begin{aligned}
 \|(\operatorname{id}_{R'}\otimes N_p^{\otimes L})Z\|_2^2
 &=2^L\sum_{|U|>2k}\eta^{2|U|}\|\widehat Z_U\|_2^2\\
 &\le\eta^{2(2k+1)}\|Z\|_2^2
 =\eta^{2(2k+1)}\|Y\|_2^2.
\end{aligned}\tag{C3}
\]

All Hilbert--Schmidt norms in C3 are ordinary unnormalized matrix norms. The statement is complete in the Hilbert-space sense: R' is arbitrary, and no ancilla-dimensional factor occurs.

In particular Y=Phi_D-pi_R tensor pi_D satisfies Tr_logical Y=0 and ||Y||_2^2=1-D^-2. Therefore

\[
 \boxed{\|\omega_{RB}-\pi_R\otimes\omega_B\|_2^2
 \le\eta^{2(2k+1)}(1-D^{-2}).}
\tag{C4}
\]

This can be exponentially small in k while I(R:B) is extensive. It is a spectral fact, not a statement of entropic decoupling.

## D. Exact all-order actual-noise two-kernel identity

Define the centered logical compression gap for each physical Pauli U by

\[
 C_U(P):=\left\|W^\dagger U W-
       \frac{\operatorname{Tr}(PU)}D I_D\right\|_2^2
 =\operatorname{Tr}(PUPU^\dagger)-\frac{|\operatorname{Tr}(PU)|^2}D\ge0,
\qquad C_w(P)=\sum_{|U|=w}C_U(P).
\tag{D1}
\]

These are unnormalized versions of the difference between the Shor--Laflamme B and A weight enumerators; no stabilizer or nondegeneracy assumption is used. They obey

\[
 C_w=0\ (w\le2k),\qquad
 \sum_{w=0}^L C_w=2^L(D^2-1).
\tag{D2}
\]

For the second identity, Pauli twirling gives sum_U UPU†=2^L D I and Parseval gives sum_U |Tr(PU)|^2=2^L D. Substitute in D1.

Let

\[
 Z_B=\omega_{RB}-\pi_R\otimes\omega_B,\qquad
 Z_E=\omega_{RE}-\pi_R\otimes\omega_E.
\]

Then the same nonnegative all-order gap polynomial controls the two **different** actual kernels:

\[
 \boxed{\|Z_B\|_2^2
   =\frac1{2^L D^2}\sum_{w=0}^L\eta^{2w}C_w(P),}
\tag{D3}
\]

\[
 \boxed{\|Z_E\|_2^2
   =\frac1{D^2}\sum_{w=0}^L
      (1-s_p)^{L-w}(s_p/3)^w C_w(P),\quad
      s_p=2p-\frac{4p^2}{3}=\frac34(1-\eta^2).}
\tag{D4}
\]

**Proof of D3.** Expand the complete purification in the physical Pauli basis:

\[
 Z_{RA^L}=\frac1{2^L D}\sum_U
 \left[(W^\dagger U W)^T-\frac{\operatorname{Tr}(PU)}D I_R\right]\otimes U.
\tag{D5}
\]

After T_eta each physical string gains eta^|U|; orthogonality gives D3. The transpose acts only on the full logical reference in its defining basis.

**Proof of D4.** The actual noise has Kraus sqrt(w_mu) U_mu, where w_mu=(1-p)^(L-|mu|)(p/3)^|mu|. The RE matrix in its environment basis is

\[
 \omega_{RE}=\frac1D\sum_{\mu,\nu}\sqrt{w_\mu w_\nu}
       (W^\dagger U_\nu^\dagger U_\mu W)^T
        \otimes|\mu\rangle\langle\nu|.
\tag{D6}
\]

Subtracting pi_R tensor omega_E centers each reference block. Orthogonality of the environment matrix units gives

\[
 \|Z_E\|_2^2=\frac1{D^2}\sum_{\mu,\nu}w_\mu w_\nu
     C_{U_\nu^\dagger U_\mu}(P).
\tag{D7}
\]

A phase in U_nu†U_mu leaves C unchanged. At each site, two independent Pauli draws have equal labels with probability (1-p)^2+p^2/3=1-s_p, and any specified nonidentity difference with probability 2p(1-p)/3+2p^2/9=s_p/3. Sitewise independence yields D4. QED.

These identities preserve the actual product weights and the common code compression. They are stronger than a low-order analogy, but remain second-moment identities. Recovering Umegaki entropy or local-code optimization from this nonnegative polynomial requires additional spectral information. Replacing the BKM weight by Hilbert--Schmidt weight without a condition-number loss would be an unjustified step.

## E. A precise dimension barrier for the standard hypercontractive recipe

This section rules out one explicit recipe; it does not rule out entropy-sensitive, conditional, or fully weighted hypercontractive methods.

Assume D>=2, k>=1 and L>=4k. Every exact-k code satisfies the quantum Singleton bound

\[
 \log D\le L-4k,\qquad\Delta:=L-\log D\ge4k.
\tag{E1}
\]

For completeness, partition the physical sites into disjoint A,B of size 2k each and the rest C. C1 implies both A and B are correctable erasures; hence I(R:A)=I(R:B)=0. In the pure RABC code purification,

\[
 S(R)+S(A)=S(BC)\le S(B)+S(C),
 \qquad S(R)+S(B)=S(AC)\le S(A)+S(C).
\]

Adding yields log D=S(R)<=S(C)<=L-4k. This handles degeneracy.

Suppose, to obtain a trace-distance estimate, one splits eta=alpha theta with eta<=theta<=1, applies the high-degree damping C3 with alpha and ordinary qubit hypercontractivity to T_theta. In normalized Schatten norms, the latter states

\[
 \|T_\theta^{\otimes L}Z\|_{2,\mathrm{norm}}
 \le\|Z\|_{r,\mathrm{norm}},\qquad r=1+\theta^2.
\tag{E2}
\]

Converting output Hilbert--Schmidt norm to trace norm gives the best factor supplied by this chain for a balanced flat-spectrum logical difference X (D even, eigenvalues +/-2/D):

\[
 \frac{\|N_p^{\otimes L}(W X W^\dagger)\|_1}{\|X\|_1}
 \le \alpha^{2k+1}\,2^{\Delta(1-1/r)}
 =\left(\frac\eta\theta\right)^{2k+1}
       2^{\Delta\theta^2/(1+\theta^2)}.
\tag{E3}
\]

Derivation: ||T_alpha T_theta Z||_1<=2^(L/2)||T_alpha T_theta Z||_2<=2^(L/2)alpha^(2k+1)||T_theta Z||_2; E2 converts the last norm into 2^[L(1/2-1/r)]||Z||_r. For this X, ||Z||_r/||X||_1=D^(1/r-1), giving E3. A lower-rank or less flat input spectrum only makes the norm conversion worse.

**Proposition E1.** Throughout the entire physical interval 0<=p<=1/4, the right side of E3 is strictly greater than one for every theta in [eta,1]. Thus the standard chain cannot improve even the trivial trace-distance contraction bound on this input class.

**Proof.** Put m=2k+1. Since Delta/m>=4k/(2k+1)>=4/3 and eta>=2/3, the natural logarithm of E3 divided by m is at least

\[
 F(\theta)=\ln(2/3)-\ln\theta
          +\frac43\ln2\,\frac{\theta^2}{1+\theta^2}.
\tag{E4}
\]

Its derivative satisfies

\[
 \theta F'(\theta)
 =-1+\frac{8\ln2}{3}\frac{\theta^2}{(1+\theta^2)^2}
 \le-1+\frac23\ln2<0.
\]

Therefore F(theta)>=F(1)=ln(2/3)+(2/3)ln2=ln(2^(5/3)/3)>0, since 2^5=32>27=3^3. This is an exact parameter-uniform proof, not a grid. QED.

The even-D condition is only for realizing the optimal balanced logical spectrum exactly. For odd D, using a balanced rank D-1 difference replaces D by D-1 in E3, enlarges Delta, and gives the same failure.

## F. A stronger actual-channel obstruction: high degree does not imply enhanced complete entropy decay

A tempting but false substitution in B11 would replace the constant c_p by eta^(2(2k+1)) on exact-k encoded purifications, borrowing the Hilbert--Schmidt exponent C4. We now refute that substitution inside the actual full-singlet model.

Use the independently proved Round 11 A stabilizer existence family: for N divisible by 4 and N>=4096, there exists a nondegenerate [[N,K,d]] outer code with K=N/4 and d=floor(N/32), obtained by the elementary random-Clifford union bound in inherited/research_round11/leakage/PROOFS.md, Section 6.1. Encode each outer qubit in the complete four-spin singlet A_4. The resulting physical code has

\[
 L=4N,\quad \log D=K=L/16,\quad
 k_{\rm phys}=\left\lfloor\frac{d-1}{2}\right\rfloor\ge N/256=L/1024.
\tag{F1}
\]

It lies in A_(L/2) tensor A_(L/2) by splitting the N singlet blocks in half, and corrects all physical errors of weight <=k_phys. In particular it is legal for the program's k_n once n=L/2 is large.

For all 0<p<=1/4096, the actual Pauli error weight has Binomial(L,p) distribution. Put a=1/1024. The usual exponential-moment bound, derived from E exp(tX)=(1-p+pe^t)^L and optimized at e^t=a/p, gives

\[
 \varepsilon_L:=\Pr\{\mathrm{Bin}(L,p)>k_{\rm phys}\}
 \le (ep/a)^{aL}\le(3/4)^{L/1024},
\tag{F2}
\]

using e<3 and p/a<=1/4. Integer thresholds only strengthen the inclusion of the failure event into {X>=aL}.

There is a single Bob recovery correcting every low-weight Pauli branch, so its effective logical channel is (1-epsilon_L)id+epsilon_L M for a CPTP M. On pi_D the decoded Bob entropy is at least (1-epsilon_L)log D by concavity. On Phi_D the decoded joint RB fidelity with Phi_D is at least 1-epsilon_L; pinching into Phi_D and its orthogonal complement gives

\[
 S(RB_{\rm dec})\le h_2(\varepsilon_L)+2\varepsilon_L\log D.
\]

Since coherent information cannot increase under Bob recovery,

\[
 \delta_p(P)\le3\varepsilon_L\log D+h_2(\varepsilon_L),
\quad
 I(R:B)\ge(2-3\varepsilon_L)\log D-h_2(\varepsilon_L).
\tag{F3}
\]

For all sufficiently large L, epsilon_L<1/2, as required for the entropy monotonicity used in the displayed bound. Earlier L can be discarded without affecting the asymptotic statement.

The actual output relative entropy therefore satisfies

\[
 \frac{D(\omega_{RB}\Vert\pi_R\otimes I/2^L)}
 {D(\Psi_P\Vert\pi_R\otimes I/2^L)}
 \ge\frac{(2-3\varepsilon_L)L/16-h_2(\varepsilon_L)}{17L/16}
 \longrightarrow\frac2{17}>0.
\tag{F4}
\]

But eta_p^(2(2k_n+1)) tends to zero uniformly for p in any compact I subset (0,1/4096], since k_n tends to infinity and eta_(p_-)<1. Thus the suggested high-degree-enhanced complete relative-entropy contraction is false in the actual model, even for growing-distance exact codes, the entire reference retained, and actual product noise at every parameter in I.

This does not contradict B11: c_p remains a positive dimension-free constant. It does not contradict C4: Hilbert--Schmidt norm is not mutual information. It does not refute M: external local codes can still compensate the joint score, and this family is simply a good transmitting code. The obstruction identifies precisely what a function--operator transfer must additionally preserve: the logarithmic/BKM weights and the local optimization budget.

## G. What these results change for the main proof

The certificate interface may now use

\[
 \ell_p^{\rm new}(P)=\max\{\ell_p^{\rm inherited}(P),
             (2-c_p)\log\operatorname{rank}P-c_p L\}.
\tag{G1}
\]

This is a proved improvement of the *available certificate family*, not a proved improvement of its all-code maximum or of the final capacity interval. No proof is offered that G1 plus known local witnesses covers every hard input.

The exact D3--D4 dictionary supplies a rigorous function representation of the actual weighted full-block reference correlations. C1--C4 show that the correct logical high-degree constraint is available. E and F show why damping this object in unweighted norm does not suffice: the missing entropy weight can compensate the entire apparent spectral decay. A future successful operator estimate must exploit more than the cutoff 2k, for example a weighted spectral distribution tied simultaneously to local marginal score deficits. The signed BKM integral from Round 11 remains the correct final interface; these results neither prove nor rename its missing inequality.

## H. Verification and provenance

`certify_operator.py` checks exact Pauli convolution probabilities, the algebraic exponent inequality 32>27, and the scalar integral identities with rational polynomial coefficients using only the Python standard library. `check_operator.py` (NumPy) checks D1--D4 directly on actual Pauli Kraus matrices, including A_4 singlet inputs, complete RB/RE states, and several noise parameters. It also tests the noncommutative convexity-ratio and complete product-reset inequalities on random reference-entangled states. Finite checks are separate diagnostics, not replacements for the all-L/all-p analytic proofs.

The all-order gap identities and the explicit standard-recipe obstruction are independently derived here from Pauli orthogonality, KL and the Singleton entropy argument. No claim of publication priority is made. This branch does not alter the inherited operational equivalence between the rate and Q(N_p), nor independently re-prove all historical normal-form reductions.


\clearpage

# Round 12 B：实际四-spin 谱与有显式块长的局部重优化

**状态。** 本文件闭合两个有限/全块长子问题：实际 `K_{4,p}` 在完整 singlet 最大混态上的全参数输出谱；以及一个有完全显式参数、无需无限块长黑箱的合法局部编码基线。它们为 D 分支的方法间隙反例提供物理种子和外部局部比较码。它们不证明所有联合码的补偿命题 M，也不声称改进已知容量纪录。

所有对数均以 2 为底。`ln` 表示自然对数。所有环境均为真实 Stinespring 环境；计算 `S(E)=S(RB)` 时参考 `R` 完整保留。

## 先查阅的文献与适用边界

| 一手来源 | 核查位置及本轮用途 | 不作的推论 |
|---|---|---|
| Bennett–DiVincenzo–Smolin–Wootters, *Mixed State Entanglement and Quantum Error Correction*, arXiv:quant-ph/9604024v2, https://arxiv.org/pdf/quant-ph/9604024 | hashing 与 Pauli/stabilizer 纠错的经典机制。本文件第 5 节重新证明所需有限长度界，而不引用未给常数的渐近编码定理 | 本轮保守基线不是新的编码纪录 |
| Calderbank–Rains–Shor–Sloane, *Quantum Error Correction via Codes over GF(4)*, arXiv:quant-ph/9608006, https://arxiv.org/abs/quant-ph/9608006 | Pauli 错误的有限辛空间及随机稳定子结构 | 不把非稳定子任意联合码规约成稳定子码 |
| Sahu–Li–Sala, *Entanglement cost hierarchies in quantum fragmented mixed states*, arXiv:2506.04637v1, https://arxiv.org/html/2506.04637v1 | Theorem 1, Eq. (10), Appendix A.3：强对称最大混态可由表示载体和重数因子分解分析 | 这一正常形不适用于任意子码 `P`；任意码的重数空间仍可有体积量级相关 |
| Zhu–Mao–Fang–Wang, *Geometric optimization for quantum communication*, arXiv:2509.15106v2, https://arxiv.org/html/2509.15106v2 | Section 4.5, Theorem 2, Eqs. (148)–(151)：其特定 unstabilized channel-divergence 的 amortization collapse | 该结论不是 `t=2 I_c-S` 的可加性，也没有消去容量正则化 |
| Gundersen et al., *Puncturing Quantum Stabilizer Codes*, arXiv:2410.17754, https://arxiv.org/abs/2410.17754 | 再核查 puncturing 所需稳定子结构与保留条件 | 切去一半物理位置并不免费保留任意码的得分、singlet 或参考 |

本轮的判断是：表示载体维数小、局部输入高度混合、甚至某个局部测试得分为负，都不能替代对外部局部码的重优化。下文给出一个可以完整核查的实际例子。

## 模型、基与纯化

物理退极化信道为

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad \eta=1-\frac{4p}{3}.
\tag{B2.1}
\]

等价地，`N_p(X)=eta X+(1-eta) Tr(X) I/2`。取完整四-spin singlet 空间 `A_4` 的实正交基

\[
\begin{aligned}
|s_0\rangle&=(|0101\rangle-|0110\rangle-|1001\rangle+|1010\rangle)/2,\\
|s_1\rangle&=(2|0011\rangle+2|1100\rangle-|0101\rangle-|0110\rangle
             -|1001\rangle-|1010\rangle)/(2\sqrt3).
\end{aligned}
\tag{B2.2}
\]

令 `V|a>=|s_a>`，`C_p=K_{4,p}=N_p^{tensor4} Ad_V`，`Omega=I_2/2`。用完整二维参考纯化：

\[
|\Phi_V\rangle=(|0\rangle_R|s_0\rangle+|1\rangle_R|s_1\rangle)/\sqrt2,
\quad
\Gamma_{RB,p}=(\mathrm{id}_R\otimes\mathcal N_p^{\otimes4})(\Phi_V),
\quad \beta_{B,p}=C_p(\Omega).
\tag{B2.3}
\]

其得分为

\[
t_{C_p}(\Omega)=2[S(\beta_{B,p})-S(\Gamma_{RB,p})]-1.
\tag{B2.4}
\]

这里计算真实环境熵所用的仅是整体 `RBE` 纯性。未将环境替换成可读的错误标签。

## 完整全参数谱及精确代数证明

### 谱公式

对整个 `0<=eta<=1`，Bob 的三个特征值及其重数为

\[
\begin{array}{c|c}
\text{特征值}&\text{重数}\\ \hline
\beta_0=(1+2\eta^2+5\eta^4)/16&2\\
\beta_1=(3+2\eta^2-5\eta^4)/48&9\\
\beta_2=(1-\eta^2)^2/16&5 .
\end{array}
\tag{B3.1}
\]

`Gamma_RB` 的五个特征值为

\[
\begin{array}{c|c}
\text{特征值}&\text{重数}\\ \hline
\gamma_I=(1+10\eta^2+8\eta^3+13\eta^4)/32&1\\
\gamma_X=(1-\eta)^2(5\eta^2+2\eta+1)/32&2\\
\gamma_Y=(1-\eta)^3(1+3\eta)/32&1\\
\gamma_9=(3+10\eta^2-13\eta^4)/96&9\\
\gamma_{19}=(1-\eta^2)^2/32&19 .
\end{array}
\tag{B3.2}
\]

这些数均非负，带重数之和为 1。例如

\[
3+2\eta^2-5\eta^4=(1-\eta^2)(3+5\eta^2),
\quad
3+10\eta^2-13\eta^4=(1-\eta^2)(3+13\eta^2).
\]

端点 `eta=1` 给 `beta={1/2,1/2}`、`Gamma` 纯态；`eta=0` 给 `beta=I_16/16`、`Gamma=I_32/32`，一致。

### 将所有矩阵计算转为有理数

设 `h_0=s_0`，`h_1=s_1/sqrt3`。这两个向量均为有理坐标。对矩阵单位定义

\[
M_{ab}(\eta)=\mathcal N_\eta^{\otimes4}(|h_a\rangle\langle h_b|),
\quad a,b\in\{0,1\}.
\tag{B3.3}
\]

每个矩阵元都是次数至多 4 的有理系数多项式，因为单点通道在 `eta` 上一次。式 (B2.3) 写成

\[
\beta(\eta)=\tfrac12[M_{00}(\eta)+3M_{11}(\eta)],
\quad
\Gamma(\eta)=\frac12
\begin{pmatrix}M_{00}&\sqrt3M_{01}\\ \sqrt3M_{10}&3M_{11}\end{pmatrix}.
\tag{B3.4}
\]

固定 `S=diag(I_16,sqrt3 I_16)`，做相似变换而非改变物理态：

\[
X(\eta)=S^{-1}\Gamma(\eta)S
=\frac12\begin{pmatrix}M_{00}&3M_{01}\\M_{10}&3M_{11}\end{pmatrix}.
\tag{B3.5}
\]

因此 `X(eta)` 为有理多项式矩阵，且与真实 `Gamma` 有完全相同的谱。`X` 本身一般不是 Hermitian，但这不影响相似变换、迹与谱的精确计算。

### 固定投影与次数界如何给全参数证明

在 `eta_0=1/2`，表 (B3.1) 中的三数及 (B3.2) 中的五数各自互异。对 `A_0=beta(eta_0)` 或 `X(eta_0)`，使用对应的候选特征值 `lambda_i` 定义有理矩阵

\[
E_i=\prod_{j\ne i}\frac{A_0-\lambda_j I}{\lambda_i-\lambda_j}.
\tag{B3.6}
\]

证书以有理运算直接验证

\[
E_i^2=E_i,\qquad E_iE_j=0\ (i\ne j),\qquad
\sum_iE_i=I,\qquad\operatorname{Tr}E_i=m_i,
\tag{B3.7}
\]

其中 `m_i` 是表中的重数。再对五个不同有理值

\[
\eta\in\{0,1/4,1/2,3/4,1\}
\tag{B3.8}
\]

逐一、逐矩阵元验证

\[
\beta(\eta)=\sum_{i=0}^2\beta_i(\eta)E_i^{(B)},
\qquad
X(\eta)=\sum_{i\in\{I,X,Y,9,19\}}\gamma_i(\eta)E_i^{(RB)}.
\tag{B3.9}
\]

等式两侧每个矩阵元的次数至多 4；五点相等意味着差多项式恒为零。故 (B3.9) 对全部 `eta` 精确成立，而不是网格猜测。式 (B3.7) 给直和本征空间和精确重数，完成谱证明。

`certify_k4_spectrum.py` 独立从 (B2.2) 和单点 replacement 公式重建矩阵，未使用浮点特征值；它验证了 6400 个有理矩阵元等式以及全部投影恒等式。

## 连续噪声区间：局部最大混态得分为负，局部相干信息仍为正

由 (B3.1)–(B3.2) 直接定义

\[
i(p)=-\sum_{j=0}^2m_j\beta_j\log\beta_j
       +\sum_{a\in\{I,X,Y,9,19\}}m_a\gamma_a\log\gamma_a.
\tag{B4.1}
\]

这就是实际 `I_c(Omega,C_p)`。为了不把小数当成证明，所有有理概率的对数均用下列严格包络：对 `1<=x<=2` 令 `z=(x-1)/(x+1)`，则

\[
\ln x=2\sum_{j=0}^{M-1}\frac{z^{2j+1}}{2j+1}+R_M,
\qquad
0\le R_M\le\frac{2z^{2M+1}}{(2M+1)(1-z^2)}.
\tag{B4.2}
\]

对任意正有理数先乘以 2 的整数次幂使其位于 `[1,2)`，再用同一公式包住 `ln2` 并相除。`M=48` 已足以给出

\[
\begin{aligned}
i(11/100)&\in[0.42447007577522881110,\ 0.42447007577522881111],\\
i(3/25)&\in[0.36827157445526884107,\ 0.36827157445526884108].
\end{aligned}
\tag{B4.3}
\]

这些小数只是有理包络的向外舍入显示；比较 `i(11/100)<7/16` 和 `i(3/25)>1/3` 用的是舍入前的精确分数。

现在将端点提升为整个区间的定理。若 `0<=p_1<=p_2<3/4`，令

\[
\eta_r=\eta(p_2)/\eta(p_1)\in[0,1],\qquad
\mathcal N_{p_2}=\mathcal N_r\circ\mathcal N_{p_1}.
\tag{B4.4}
\]

相干信息在 Bob 后处理下不增加，所以固定输入 `Omega` 的 `i(p)` 随 `p` 非增。于是

\[
\boxed{
\forall p\in[11/100,3/25],\qquad
\frac13<i(p)<\frac7{16},\quad
-\frac13<t_{C_p}(\Omega)<-\frac18.
}
\tag{B4.5}
\]

这是具有开区间宽度的严格连续参数结论。这里的端点选取是为给方法审查一个明确物理窗口；它们不承担最终 converse 的判据作用，更未固定 `p=1/5`。

## 不依赖渐近编码黑箱的显式局部重优化

### 实际合法的单块 Pauli–erasure 接收器

本节使用 Round 10 已证的完整四-spin 投影接收器：Bob 测量 `P_0=VV^dagger`；成功时用 `V^dagger`，失败时输出 erasure 旗标。全部结果保留，得到 CPTP 通道

\[
\mathcal E_\eta(H)=\sum_{a\in\{I,X,Y,Z\}}a_a\sigma_aH\sigma_a
\oplus(1-a)\operatorname{Tr}(H)|e\rangle\langle e|,
\tag{B5.1}
\]

其中

\[
a_I=\gamma_I,\quad a_X=a_Z=\gamma_X,\quad a_Y=\gamma_Y,
\quad a=\sum_a a_a=(1+2\eta^2+5\eta^4)/8.
\tag{B5.2}
\]

这些系数与 (B3.2) 的成功子块一致，但接收器本身是此前已证的通道恒等式，本文件不把最大混态谱提升成对任意输入的通道恒等式。

固定 `p_0=3/25`。对任何 `p<=p_0`，Bob 可先对真实物理输出补加噪声到 `p_0`，再使用这个固定接收器，因此始终只需研究 `E_{eta(p_0)}`。

接收 erasure 时额外输出一个最大混合 qubit，同时保留成功/erasure 旗标 `F`。该后处理将 (B5.1) 精确表示为有已知旗标的 Pauli 随机信道：

\[
\Pr(F=0,E=a)=a_a,\qquad
\Pr(F=1,E=a)=(1-a)/4.
\tag{B5.3}
\]

这里 `F` 是 Bob 实际可以读取的接收旗标，不是真实环境的完整错误标签。令 `w_a=a_a/a`。条件 Pauli 错误熵为

\[
h:=H(E|F)=aH(w)+2(1-a),\qquad
c:=1-h=a[1-H(w)]-(1-a).
\tag{B5.4}
\]

同一严格有理熵包络给

\[
c\in[0.13659852123986402411,\ 0.13659852123986402412],
\qquad c>1/8.
\tag{B5.5}
\]

此外全部条件概率 `Pr(E=a|F=f)` 至少 `2^{-16}`，由 (B5.2) 在 `eta=21/25` 处直接作有理数比较即可认证。因此随机变量

\[
Z=-\log\Pr(E|F)
\tag{B5.6}
\]

满足 `0<=Z<=16`，`E Z=h<7/8`。

### 条件典型集与显式稳定子碰撞界

使用 `g` 个独立四-spin 块，令 `K=floor(g/16)`。选择随机 `[[g,K]]` 稳定子码，其稳定子辛子空间 `S` 的维数为 `g-K`，随机分布在全部此维的完全各向同性子空间上。对任意非零 Pauli 标签 `v`，辛群传递性给

\[
\Pr_S[v\in S^\perp]
=\frac{2^{g+K}-1}{2^{2g}-1}
\le2^{-(g-K)+1}.
\tag{B5.7}
\]

这是准确的有限空间计数；无需假设不同错误碰撞独立。`v in S` 的退化碰撞实际无害，将其也计入只使界更保守。

对每个 Bob 已知的旗标向量 `f^g`，定义

\[
T(f^g)=\left\{e^g:-\log\Pr(e^g|f^g)\le g(h+1/32)\right\}.
\tag{B5.8}
\]

每个集合中元素的条件概率至少 `2^{-g(h+1/32)}`，故

\[
|T(f^g)|\le2^{g(h+1/32)}.
\tag{B5.9}
\]

Bob 对每个旗标向量、每个 syndrome，从这个集合选择一个代表错误并作 Pauli 修正。对一个真实典型错误，若没有任何其他典型错误与它相差 `S^perp` 中的向量，则解码成功。由 union bound 和 (B5.7)，在码的随机性上平均的碰撞概率至多

\[
2^{g(h+1/32)}2^{-(g-K)+1}
\le2^{1-g[c-1/16-1/32]}
\le2^{1-g/32}.
\tag{B5.10}
\]

另由 (B5.6) 的独立有界随机变量及 Hoeffding，

\[
\Pr[(E^g,F^g)\text{ 非典型}]
\le\exp\left[-\frac{2g(1/32)^2}{16^2}\right]
=e^{-g/131072}.
\tag{B5.11}
\]

因此至少存在一个确定的稳定子码及合法接收器，其逻辑非恒等 Pauli 概率不超过

\[
\boxed{\varepsilon_g=e^{-g/131072}+2^{1-g/32}.}
\tag{B5.12}
\]

当右侧超过 1 时可截断为 1；下文只使用其远小于 1 的范围。这一随机存在性是有限维的，原则上可穷举稳定子和 syndrome 代表得到对应编码。

为使穷举构造完全避开实数熵的等号判定，也可把 (B5.8) 的阈值直接改为 `29g/32`。此时典型集成员关系等价于有理数比较

\[
[\Pr(e^g|f^g)]^{32}\ge2^{-29g}.
\tag{B5.12a}
\]

因为 `h<7/8`，非典型事件仍离均值至少 `g/32`，(B5.11) 不变；集合大小至多 `2^{29g/32}`，与 `K<=g/16` 合并仍给 (B5.10) 的同一末端界。故编码、旗标相关 syndrome 表和实际失败率原则上均可作有限精确枚举，无需决定某个不可表达实数熵的边界等号。

### 从逻辑错误界到真实得分

Pauli 噪声、稳定子 syndrome 测量与 Pauli 修正合成后，逻辑信道仍是 Pauli 随机信道。对最大混合逻辑输入，其 Bob 输出精确为 `I_{2^K}/2^K`。其完整 `RB` 态是 Bell 对角态，非理想 Bell 权重之和最多 `varepsilon_g`。当 `varepsilon_g<=1/2` 时，

\[
S(RB)\le h_2(\varepsilon_g)+\varepsilon_g\log(4^K-1)
\le h_2(\varepsilon_g)+2\varepsilon_g K.
\tag{B5.13}
\]

因此经接收器后的平坦码得分至少

\[
K-2h_2(\varepsilon_g)-4\varepsilon_g K.
\tag{B5.14}
\]

真实物理通道在 Bob 后处理之前的相干信息更大，输入熵不变，所以 (B5.14) 同样是实际 `K_{4g,p}` 得分的下界。

外层稳定子编码输入位于 `(A_4)^{tensor g}`，自然嵌入完整 `A_{4g}`。未增加额外物理 qubit，未要求双向通信，也未把预共享纠缠作为免费资源。

### 同一全局 `k_n` 下的合法 exact-KL 码

设 `n=4g`，使用项目的

\[
k_n=\left\lfloor\frac{\sqrt n}{8\lceil\log(6n)\rceil}\right\rfloor,
\quad B_{n,k}=\sum_{w=0}^{\min(2k,n)}3^w\binom nw,
\quad g_0(s)=s^2h_2(s^{-2}),\quad g_0(1)=0.
\tag{B5.15}
\]

这里将原先写作 `g(s)` 的损失函数改记为 `g_0(s)`，避免与四-spin 块数 `g` 混淆。Round 10 已证的得分保持 scalar-compression/expurgation 定理给某个物理 exact-`k_n` 平坦子码 `Q_n`，使

\[
t_{K_{n,p_0}}(\pi_{Q_n})
\ge\left\lfloor\frac g{16}\right\rfloor
-2h_2(\varepsilon_g)-4\varepsilon_g\left\lfloor\frac g{16}\right\rfloor
-g_0(B_{n,k_n}).
\tag{B5.16}
\]

这个子码在固定 `p_0` 选择一次。所有 KL 等式只涉及物理误差算子，与 `p` 无关；物理退极化后处理关系又给同一 `Q_n` 对每个 `p<=p_0` 保持此下界。

为给完全显式的起点，注意

\[
\begin{aligned}
\log B_{n,k_n}
&\le\log(2k_n+1)+2k_n\log(3n)\\
&\le\log(n+1)+\sqrt n/4,\\
g_0(B_{n,k_n})
&\le2\log B_{n,k_n}+\log e
\le\sqrt n/2+2\log(n+1)+2.
\end{aligned}
\tag{B5.17}
\]

`n=4g` 且 `g>=256` 时 `log(4g+1)<=sqrt g`，故右侧不超过 `4 sqrt g`。对全部 `g>=2^{26}`，

\[
\varepsilon_g<2^{-10},\qquad
g_0(B_{4g,k_{4g}})\le4\sqrt g\le g/2048.
\tag{B5.18}
\]

前者由 `e^{-512}<2^{-512}` 及第二项更小得到；后者使用 `sqrt g>=8192`。于是 (B5.16) 下界至少

\[
\frac g{16}-1-2-\frac g{4096}-\frac g{2048}
\ge\frac g{32}=\frac n{128}.
\tag{B5.19}
\]

最终得到

\[
\boxed{
\begin{gathered}
n=4g,\quad g\ge2^{26}:\quad
\exists\text{ 一个合法 exact-}k_n\text{ 平坦局部码 }Q_n\subset A_n,\\
\forall p\in[0,3/25],\qquad t_{K_{n,p}}(\pi_{Q_n})\ge n/128.
\end{gathered}}
\tag{B5.20}
\]

这里起点刻意保守。它的用途是证明外部局部重优化可以支付一个明确的线性得分，而不是优化容量下界。

## 对 M 的精确作用与尚未解决的部分

1. **确实解决了一个输入类。** 对任何合法联合平坦码 `P subset A_n tensor A_n`，只要 `log rank P<=n/64`，都有

   \[
   t_{K_{n,p}^{\otimes2}}(\pi_P)
   =\log\operatorname{rank}P-2I(R:E)
   \le n/64\le2t_{K_{n,p}}(\pi_{Q_n}).
   \tag{B6.1}
   \]

   因而在 (B5.20) 的长度及参数范围，对这些码主命题 M 以余项 `r=0` 闭合。不要求 `P` 有产品向量、低互信息或容易读取的输入标签。

2. **为真正的方法间隙提供了可校准物理窗口。** 式 (B4.5) 中，重复最大混合 seed 的局部得分为负，而外部块编码 `Q_n` 的得分为正并且是线性的。若 D 构造的联合码每个归一化子投影局部边缘都接近 seed 最大混态，边缘模板可能只输出 0；但这不代表真实 `b_n` 小，式 (B5.20) 恰好给出严格相反的证书。D 的随机子空间、全分解性质须由 D 独立证明，本文件不预先假定。

3. **表示结构仍有明确缺口。** 表示载体的多项式维数只控制该载体上的熵；任意子码在指数大重数空间的相关不因此消失。Sahu–Li–Sala 的强对称最大混态公式可用于识别可控子类，但不能替代 all-code 正规形。

4. **M 仍开放。** 上述显式局部码只覆盖一个保守线性秩窗口；更高秩联合码的真实泄漏与局部最优值之间仍缺统一有效补偿。把当前得分基线从 `n/128` 优化到已知较好 rate 能扩大窗口，但若无法匹配 converse，不会自动得到 tight bound。

## 复核及文件

- `python3 -S research_round12/local_codes/certify_k4_spectrum.py`：纯标准库精确有理计算，PASS。输出 `k4_spectrum_certificate.json`。
- `ROOT_OPERATOR_AUDIT.md`：B 对主控 full compressed algebra / weighted injectivity / complete-reference Pinsker 推导的独立逐式审查，PASS。
- 五点验证只用于次数不超过 4 的**精确矩阵多项式恒等式**；连续噪声区间只使用严格端点包络和物理后处理关系。二者均与依靠单个噪声点猜测全参数命题不同。

内部证书复核不等于外部同行评审，也不证明未覆盖的主命题 M。


\clearpage

# Round 12 D: an actual all-partition gap of marginal-driven certificates

Status: the principal theorem below is an obstruction to a specified proof template, **not** a counterexample to M. On the very same family M holds with remainder zero by explicit existence of external local comparison codes. The noisy channel, full references, and exact growing-radius KL constraints are retained. No internal noise point is a final criterion.

All logarithms are base two, except `ln` and exponential functions `exp`.

## Primary literature and division of responsibility

The following primary texts were opened and their relevant statements inspected.

1. P. Hayden, D. W. Leung, A. Winter, *Aspects of generic entanglement*, https://arxiv.org/pdf/quant-ph/0407049, Theorem IV.1, equations (7)--(9), pp. 9--10. This supplies the quantitative Haar-subspace minimum-entanglement event used in Section 4. This is an imported known theorem, not a claim of new concentration theory.
2. P. Hayden, M. Horodecki, A. Winter, J. Yard, *A decoupling approach to the quantum capacity*, https://arxiv.org/pdf/quant-ph/0702005, Theorems I--II, Lemma 3.1, and proof of Theorem I, pp. 3--9. Section 3 below reconstructs the special maximally mixed-input Haar decoupling argument, including explicit typicality constants. The full-reference error is not replaced by a classical label.
3. Calderbank and Shor, *Good quantum error-correcting codes exist*, https://arxiv.org/abs/quant-ph/9512032, is primary context for positive-rate codes. No stabilizer theorem or asymptotic threshold from it is imported into the proof below.

The actual four-spin seed is proved independently by B in `../local_codes/PROOFS.md` and its standard-library exact certificate `../local_codes/certify_k4_spectrum.py`. The extraction of an exact-KL subcode with score loss `g(B)` is the explicitly inherited Round 10 theorem stated in the shared target. We do not relabel this inherited theorem as a new result.

## Statement: the actual family and the exact scope of the gap

Let

\[
 I_0=[11/100,3/25],\qquad C_p=K_{4,p},\qquad \Omega=I_2/2.
\]

The complete four-spin singlet space has dimension two. B proves, on the **whole** interval,

\[
 J_p:=I_c(\Omega,C_p)>1/3,
 \qquad t_{C_p}(\Omega)=2J_p-1<-1/8.                 \tag{D2.1}
\]

Put `n=4m`. There are actual joint exact-\(k_n\) flat codes

\[
 P_m\subseteq (A_4^{\otimes m})\otimes(A_4^{\otimes m})
 \subseteq A_n\otimes A_n,
\]

independent of `p` within `I_0`, such that for every sufficiently large integer `m`, uniformly in `p∈I_0`,

\[
 \frac m{16}\le t_{K_{n,p}^{\otimes2}}(\pi_{P_m})
 \le\log\operatorname{rank}P_m\le\frac m8.          \tag{D2.2}
\]

Every nonzero subprojection `P'≤P_m` has local marginal states `τ_i=Tr_other(P'/rank P')` satisfying

\[
 S(\tau_i)\ge m-3,
 \qquad t_{K_{n,p}}(\tau_i)\le-\frac m8+9<0.        \tag{D2.3}
\]

Thus, for **every** orthogonal partition `P_m=⊕_j P_j`, the previously used marginal-plus-pure local lower certificate

\[
 u_j^{\rm mar}=\max\{0,\ t_K(\tau_{j,1})+t_K(\tau_{j,2})
                 -2c_{d_n}-2g(B_{n,k_n})\}
\]

equals zero on every block. Its exact signed partition budget, retaining the actual Bob and environment Holevo terms, is

\[
\begin{aligned}
 \sum_j\lambda_j[t_{12}(\pi_{P_j})-u_j^{\rm mar}]
   +2\chi_B-2\chi_E-H(J)
 &=t_{12}(\pi_{P_m})-\sum_j\lambda_j u_j^{\rm mar}\\
 &=t_{12}(\pi_{P_m})\ge m/16=n/64.                 
\end{aligned}\tag{D2.4}
\]

Optimizing over **all** such partitions cannot remove this linear budget.

On the other hand there exist legal local exact-\(k_n\) codes `Q_m⊂A_4^{⊗m}⊂A_n`, likewise chosen uniformly for `I_0`, with

\[
 2t_{K_{n,p}}(\pi_{Q_m})\ge m/8
 \ge t_{K_{n,p}^{\otimes2}}(\pi_{P_m}).             \tag{D2.5}
\]

Consequently M holds with `r=0` on this family. The obstruction concerns **marginal-driven** scores (and the explicitly coarsened product-reference test in Section 7). The exact partition identity with arbitrary legal external comparison scores has no asserted gap; taking the external codes (D2.5) immediately pays it.

## Self-contained Haar coding estimate at the maximally mixed input

### One-shot Haar second moment

Let a pure state `|ψ〉^{ABE}` have input-reference dimension `D`. Fix a rank-`s` row-isometry `P:A→R` and choose Haar `U∈U(D)`. Write

\[
 V=\sqrt{D/s}\,PU,
 \qquad X^{RE}=(V\otimes I)\psi^{AE}(V^\dagger\otimes I).
\]

The argument in this paragraph applies also to a positive unnormalized `ψ^{AE}`. Its expectation is `π_R⊗ψ^E`. By Haar twirling of two copies,

\[
 \mathbb E(V^\dagger\otimes V^\dagger)F_R(V\otimes V)
 =\frac{D(D-s)}{s(D^2-1)}I
  +\frac{D(sD-1)}{s(D^2-1)}F_A.                   \tag{D3.1}
\]

To check the coefficients without a representation-theory shortcut, before multiplying by `(D/s)^2` the twirled operator has traces `s` and, after multiplying by `F_A`, `s²`. The only two invariant operators are `I,F_A`; solving these two linear equations gives (D3.1). The swap trick then yields

\[
\begin{aligned}
 \mathbb E\|X-\pi_R\otimes\psi^E\|_2^2
 &=\frac{1-Ds}{s(D^2-1)}\operatorname{Tr}(\psi^E)^2
   +\frac{D(sD-1)}{s(D^2-1)}\operatorname{Tr}(\psi^{AE})^2\\
 &\le\operatorname{Tr}(\psi^{AE})^2.              
\end{aligned}\tag{D3.2}
\]

The first coefficient is nonpositive; the second is at most one because `s≤D`. Cauchy--Schwarz for trace norm on `R⊗supp ψ^E`, followed by Jensen, proves

\[
 \mathbb E\|X-\pi_R\otimes\psi^E\|_1
 \le\sqrt{s\,\dim E\,\operatorname{Tr}(\psi^{AE})^2}. \tag{D3.3}
\]

The degenerate `D=1` case is trivial and is not used below.

For every Hermitian `Z` the same Haar map also obeys

\[
 \mathbb E\|VZV^\dagger\|_1
 \le\mathbb E\operatorname{Tr}(V|Z|V^\dagger)
 =\|Z\|_1,                                        \tag{D3.4}
\]

because `EV†V=I`. This is used to transfer a typicality approximation back to the actual channel, without changing the encoder.

### Typical projection with explicit constants

Fix the stronger endpoint `p_+=3/25` and a Stinespring purification `|ψ〉^{ABE}` for `C=C_{p_+}` at `Ω`. Then `dim A=2`, `dim B=16`, and the positive support of `E` has rank 32. Indeed the `RB` output is strictly positive, because the physical replacement probability is

\[
 q=4p_+/3=4/25,
\]

and the branch replacing all four physical qubits contributes `q⁴ I_{32}/32`. Hence every positive `E` eigenvalue is at least `q⁴/32=8/390625`; every `B` eigenvalue is at least `q⁴/16`. The surprisal `−log λ` on either support has range less than 16, since `390625/8<2^16`.

For `L` copies choose `δ=1/32` and spectral typical projections `Π_B,Π_E` with total surprisal within `Lδ` of its expectation. Hoeffding's scalar inequality applied to their eigenvalue distributions gives

\[
 \epsilon_B,\epsilon_E\le 2\exp[-2L\delta^2/16^2].  \tag{D3.5}
\]

Their joint action is a **single projection on the pure vector**,

\[
 |\psi_\delta\rangle=(I_A\otimes\Pi_B\otimes\Pi_E)|\psi\rangle^{\otimes L}.
\]

No projected or normalized state is assumed to be an actual channel input. The projections commute, their loss is at most `ε_B+ε_E`, and

\[
 \|\psi^{\otimes L}-\psi_\delta\|_1
 \le2\sqrt{\epsilon_B+\epsilon_E}
 \le4\exp[-L/262144]=:\gamma_L.                   \tag{D3.6}
\]

Here both symbols denote pure-state density operators, the second one possibly subnormalized. On the typical supports,

\[
 \dim E_\delta\le2^{L(S(E)+\delta)},\qquad
 \operatorname{Tr}(\psi_\delta^{AE})^2
 =\operatorname{Tr}(\psi_\delta^B)^2
 \le2^{-L(S(B)-\delta)}.                           \tag{D3.7}
\]

For the last inequality, tracing the `E` projection is order dominated by tracing identity. Consequently `ψ_δ^B≤Π_B ψ_B^{⊗L} Π_B`, whose maximal eigenvalue is at most the displayed typical bound; `Tr ψ_δ^B≤1` then bounds purity. This avoids the false assertion that a noncommuting marginal projection preserves eigenvectors.

Now let the code be a Haar random `s=2^{floor(LR)}` dimensional subspace of the **full** input `(C²)^{⊗L}`. Since the unprojected input is exactly maximally mixed, its encoded purification has norm exactly one for every `U`; no state-dependent renormalization occurs. Apply (D3.3) to the cut pure vector, and (D3.4), (D3.6) to the two approximation terms. This gives the actual complete-reference estimate

\[
 \mathbb E_U\|\rho_U^{RE}-\pi_R\otimes(\psi^E)^{\otimes L}\|_1
 \le8e^{-L/262144}+2^{-L(J_{p_+}-2\delta-R)/2}.      \tag{D3.8}
\]

For global rate `R_g=1/16` and local rate `R_l=1/8`, (D2.1) implies respectively

\[
 v_g(L)=8e^{-L/262144}+2^{-5L/48},\qquad
 v_l(L)=8e^{-L/262144}+2^{-7L/96}.                  \tag{D3.9}
\]

Set `η_g(L)=sqrt(v_g(L))`, `η_l(L)=sqrt(v_l(L))`. Markov's inequality shows that the actual trace-norm decoupling error is at most `η` with probability at least `1−η`. Both error functions are explicit and exponentially decreasing. For `L≥2^24`, they are below `1/4096`: use `L/262144≥64`, `e^{-64}<2^{-64}` and each binary-exponential term directly.

### From trace-norm decoupling to the score

The actual input code is `ρ=P/s≤(2^L/s)Ω^{⊗L}`. Thus the actual environment output is supported inside `supp(ψ_E)^{⊗L}`, of dimension `32^L=2^{5L}`. This is a support statement for the true complement, not a deletion of its information. If the full-reference trace-norm distance in (D3.8) is at most `η≤1/2`, entropy continuity on `E` and `RE` gives, conservatively,

\[
 \delta_C(P)=I(R:E)
 \le\eta(\log s+10L)+2h_2(\eta)
 \le11L\eta+2h_2(\eta).                           \tag{D3.10}
\]

The exact reference marginal is `π_R`, and the comparison is the product with the fixed full-input environmental state. Its mutual information is zero. The factor `η` above is a safe upper bound on the half trace distance. Therefore

\[
 t_{C^{\otimes L}}(\pi_P)
 \ge\lfloor LR\rfloor-22L\eta-4h_2(\eta).         \tag{D3.11}
\]

This derives the needed flat-code score directly; no diamond-norm recovery conclusion is being assumed.

## Intersect coding with the all-vector high-entanglement event

For the global code take `L=2m`, `R=1/16`, so its raw dimension is

\[
 s_m=2^{\lfloor m/8\rfloor}.
\]

Across the `m:m` logical split each half has dimension `d=2^m`. Theorem IV.1 of Hayden--Leung--Winter, with `α=1`, gives probability at least `1−β_m` that every unit vector in the random code has marginal entropy at least

\[
 m-1-1/\ln2>m-3,                                 \tag{D4.1}
\]

where the quantitative failure bound, valid whenever the right side is nonvacuous, can be upper bounded by

\[
 \beta_m\le
 \exp\!\left[2s_m\ln(15m)-\frac{4^m-1}{320m^2}\right]. \tag{D4.2}
\]

The general net proof in their equation (9) applies to our smaller dimension `s_m`; the dimension cap in their equation (7) is satisfied for all sufficiently large `m`. Their notation takes `exp` to base two: converting its negative exponent to a natural exponential cancels the factor `ln2` in the denominator. The denominator is then `32π²<320`, which justifies the conservative constant in (D4.2). In particular `m≥64` makes the exponent less than `−3`: it suffices to check `4^m−1≥320m²(30ms_m+3)`, using `ln(15m)≤15m`; the inequality at `m=64` is immediate by integer powers and persists by induction (the left exponential grows by four per step, while the polynomial times `s_m` grows by at most `2(65/64)^3<4`). Thus `β_m<1/8` on that range. The dimension cap follows already from `1753m³s_m<4^m`, checked at 64 and preserved by the same comparison.

For `m≥2^24`, Markov's coding failure probability `η_g(2m)` is below `1/4096`. Its sum with the entanglement failure probability is less than one. There exists a **single** raw subspace `S_m` with both (D3.11) at `p_+` and (D4.1). Randomness here proves existence of a deterministic encoder; no shared random resource is supplied to the protocol.

Every mixed state supported in `S_m` also has each marginal entropy at least `m−3`: decompose it spectrally into pure vectors in `S_m`, then use concavity of entropy.

## Exact growing-radius correction and negative marginal scores

Apply the inherited near-score exact-KL extraction to the actual physical raw joint code. All its vectors lie in `A_4^{⊗m}⊗A_4^{⊗m}⊂A_n⊗A_n`. There is a subprojection `P_m≤P_{S_m}` correcting all total physical errors of weight at most `k_n` and satisfying

\[
 t_{12,p_+}(\pi_{P_m})
 \ge\lfloor m/8\rfloor
   -44m\eta_g(2m)-4h_2(\eta_g(2m))-g(B_{2n,k_n}).  \tag{D5.1}
\]

The extraction does not erase the all-vector entropy property, because it selects a subspace. The relevant explicit inherited estimate may be relaxed to

\[
 g(B_{2n,k_n})\le\sqrt n/2+2\log(n+1)+3/2.        \tag{D5.2}
\]

Indeed `B≤(2k_n+1)(6n)^{2k_n}`, `g(B)≤2log B+log e`, and the definition of `k_n` gives `4k_n log(6n)≤sqrt n/2`. With `n=4m`, `m≥2^24`, use `log m≤sqrt m` to bound (D5.2) by `3sqrt m+15/2≤m/1024`; the ratio on the left divided by `m` decreases and the last inequality holds at `m=2^24`. Also `h_2(η)≤η log(e/η)≤27/8192` for `η≤1/4096`. Then (D5.1) is at least `m/16`; these rational constants are independently replayed in the certificate. The upper bound is `t≤S=log rank≤log s_m≤m/8`.

For smaller physical noise `p≤p_+`, the endpoint channel is a Bob postprocessing of the channel at `p`: its Pauli shrink factors multiply, with degradation factor `η(p_+)/η(p)∈[0,1]`. Coherent information cannot increase under Bob postprocessing. Hence the same code obeys the lower bound throughout `I_0`.

Now consider **any** nonzero `P'≤P_m`. Its marginal states are supported in `A_4^{⊗m}` and have entropy at least `m−3`. On that input space, `C_p^{⊗m}` is irreducibly covariant under the product group `S_4^m`. The inherited relative-entropy identity thus applies with reference `Ω_m=I/2^m`:

\[
 t_{C_p^{\otimes m}}(\tau)-m t_{C_p}(\Omega)
 =D_A-2D_B+2D_E\le3D_A,
 \qquad D_A=m-S(\tau)\le3.                        \tag{D5.3}
\]

Every output support is compatible because `τ≤2^m Ω_m`. Consequently

\[
 t_{K_{n,p}}(\tau_i)
 =t_{C_p^{\otimes m}}(\tau_i)
 \le-m/8+9.                                      \tag{D5.4}
\]

This is where covariance has a precise role: high marginal entropy forces proximity in **relative entropy score**, without claiming trace-norm proximity to `Ω_m`.

## All-partition failure and external-code success

For every orthogonal subcode partition, (D5.4) implies `u_j^mar=0`. The exact entropy-of-mixture identity is

\[
 t(\pi_P)=\sum_j\lambda_j t(\pi_{P_j})
      +2\chi_B-2\chi_E-H(J).                     \tag{D6.1}
\]

The reference used to define each component score is its full purification; `J` is only the ensemble label in this identity. Inserting `u_j=0` proves (D2.4). Arbitrarily many subspaces, negative component scores, and exact rather than upper-bounded Holevo terms do not help this marginal-driven certificate.

To produce external comparisons, take a Haar local code for `C_{p_+}^{⊗m}` at `R_l=1/8`. The estimate (D3.11) guarantees a deterministic raw code with

\[
 t_{C_{p_+}^{\otimes m}}(\pi_{Q_{\rm raw}})
 \ge\lfloor m/8\rfloor-22m\eta_l(m)-4h_2(\eta_l(m)).
\]

Extract a physical exact-`k_n` local subcode with loss `g(B_{n,k_n})`. For sufficiently large `m` (the same explicit lower cutoff `2^24` suffices),

\[
 2t_{K_{n,p}}(\pi_{Q_m})\ge m/8
 \ge t_{12,p}(\pi_{P_m}),\qquad p\in I_0.         \tag{D6.2}
\]

The channel with the worst noise is used once to choose each code; monotonicity then makes the statements uniform. These external local codes are legitimate singlet codes and use the same `k_n`, rather than a convenient shorter-block radius. They need not be subspaces of either marginal support or of the joint code.

Thus the quantum information is hidden from the marginal-score template, while a fresh local encoding can transmit enough information to pay the joint score. This is a quantified need for **reoptimization**, not evidence of a larger asymptotic capacity.

## A second precise limitation: the coarsened product-reference bound

For any `P'≤P_m`, write `D'=rank P'`. From the marginal entropies,

\[
 I(A_1:A_2)_{\pi_{P'}}\ge2m-6-\log D'
 \ge15m/8-6.                                     \tag{D7.1}
\]

Every support-compatible product reference satisfies

\[
 D(\pi_{P'}\Vert\sigma_1\otimes\sigma_2)
 =I(A_1:A_2)+D(\tau_1\Vert\sigma_1)+D(\tau_2\Vert\sigma_2)
 \ge I(A_1:A_2).                                 \tag{D7.2}
\]

Therefore the previously derived error budget `3D+ζ_1+ζ_2+normal-form-cost` is always at least `45m/8−18` on every block, even though actual optimized gain is nonpositive on the full family. If that inequality is used alone to infer a local lower guarantee from the observed joint score, the guarantee is nonpositive: `t(P')≤log D'≤m/8` and `ζ_i,c,g≥0`. This does **not** exclude a reference library whose explicitly certified local codes already have positive scores, nor a stronger estimate retaining favorable relative-entropy terms. The scope is the coarse `3D+ζ` error test.

The coarsened low-MI estimate also cannot repair this family: `3I_A≥45m/8−18>t(P')` for large `m`, so `min{t(P'),3I_A+cost}=t(P')`; it reduces to the same exact budget (D2.4).

## Exact full error algebra is always full: center-based reduction alone is vacuous

Let `T:C^D→(C²)^{⊗L}` be any isometry, including an actual singlet code embedding. Physical Pauli strings `U_μ` form a linear basis of `M_{2^L}`. For an arbitrary logical matrix `X∈M_D`, the physical matrix `TXT†` has a Pauli expansion. Compressing it gives

\[
 X=T^\dagger(TXT^\dagger)T
   \in\operatorname{span}\{T^\dagger U_\mu T\}_\mu.
\]

Thus

\[
 \operatorname{span}\{T^\dagger U_\mu T\}_\mu=M_D.  \tag{D8.1}
\]

For `0<p<1`, every Pauli noise weight is strictly positive; multiplying basis elements by their weights does not change this exact span. Its generated unital *-algebra is `M_D`, whose commutant and center are scalar. Compression itself is not multiplicative, and the conclusion is about the complete span/generated algebra, not a homomorphism.

No nontrivial exact central decomposition can therefore be inferred solely from keeping all error operators. Exact low-weight KL constraints remain nontrivial because they restrict a **truncated** operator system. Any useful full-noise decomposition must use quantitative weights, approximate commutation, singular spectra, entropy, or another controlled structure. Equation (D8.1) does not prohibit those routes.

## What this changes for the main target

The all-code M and the final rate remain open. What is now closed is a concrete logical alternative: the failure of an all-code proof through marginal-driven partition coverage is an actual theorem, even on positive-score exact-`k_n` codes and even if the partition search were unlimited. Increasing partition complexity alone cannot fix that method. A successful proof must supply genuinely better external local codes on some inputs, or exploit an operator/leakage estimate outside the discarded marginal/reference template.

All final constants rely on strict interval seed margins, not on a single sampled `p`. The random-code existence proof is quantitative and deterministic after selection, but is not an efficient encoder search or an improved known capacity rate.


\clearpage

# Round 12 C: effective capacity certificates and an avoidable uniform-envelope requirement

Status: the theorems below are proved as stated. The physical all-code compensation inequality is **not proved**. The countermodel in Section 5 is an abstract computable superadditive family; it is not asserted to be a depolarizing channel or a counterexample to the capacity target. All information logarithms are base two.

## Exact physical objects and inherited interfaces

For even `n`, let `A_n=M_(n,0)`, `d_n=Cat_(n/2)`, and `V_n` be the complete singlet embedding. Set

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\tag{1}
\]

The joint input is `A_n tensor A_n`, not the full `A_(2n)`. References and the true complement are complete. Write

\[
t_K(\tau)=2I_c(\tau,K)-S(\tau)=S(\tau)-2I(R:E),\quad
a_n(p)=\max_{\tau\in\mathcal D(A_n)}t_{K_{n,p}}(\tau),
\tag{2}
\]

\[
\widetilde a_n^{(2)}(p)=\max_{\tau\in\mathcal D(A_n^{\otimes2})}
t_{K_{n,p}^{\otimes2}}(\tau),\qquad
\mathcal G_n(p)=\widetilde a_n^{(2)}(p)-2a_n(p).
\tag{3}
\]

The following facts were proved and audited in earlier rounds; they are premises here, not newly proved operational reductions:

\[
0\le a_n(p)\le n,\quad
a_{n+m}(p)\ge a_n(p)+a_m(p),\quad
R(p):=Q(\mathcal N_p)=\sup_{n\ {\rm even}}a_n(p)/n.
\tag{4}
\]

The middle inequality follows from the actual inclusion `A_n tensor A_m subset A_(n+m)` and product preparation; it must not be confused with equality of the two input spaces. For `0<=p<=q<=1/4`, with `h(p)=h_2(p)+p log 3`,

\[
0\le\frac{a_n(p)-a_n(q)}n\le2[h(q)-h(p)],\qquad
0\le R(p)-R(q)\le h(q)-h(p).
\tag{5}
\]

For each finite `n`, `a_n` is uniformly computable on a computable compact interval: the previous compact-net construction supplies rational feasible inputs and entropy enclosures. Previous Round 11 additionally supplies fixed-block exact-KL optimization with algebraic code witnesses. None of those finite computations supplies a blocklength modulus for `R`.

For the physical error class with

\[
k_n=\left\lfloor\frac{\sqrt n}{8\lceil\log_2(6n)\rceil}\right\rfloor,
\]

let `b_n^k` and `T_n^k` be local and two-half exact-KL flat maxima, and `F_n^k=T_n^k-2b_n^k`. The inherited reduction is

\[
\mathcal G_n(p)\le F_n^k(p)+\eta_n,\qquad
\eta_n\le\tfrac12\sqrt n+3\log_2(n+1)+3.
\tag{6}
\]

An all-code compensation bound `F_n^k(p)<=r_I(n)` with an explicit summable scalar envelope is sufficient. The next sections show that its scalar-uniform form is a stronger requirement than effective capacity approximation itself.

## Primary literature inspected before the new derivations

1. H. Boche, Y. Böck, C. Deppe, *On Effective Convergence in Fekete's Lemma and Related Combinatorial Problems in Information Theory*, arXiv:2010.09896v5, Sections 3–5, especially Theorem 27. Theorem 27 states the equivalence of effective normalized convergence and computability of the limit for a nonnegative computable superadditive sequence. The results do not assert uncomputability of this fixed physical channel family. https://arxiv.org/html/2010.09896v5
2. R. G. Ahmed et al., *Single-letter one-way distillable entanglement for non-degradable states*, arXiv:2603.23417, 21-page PDF, Definition III.1, Propositions III.2–III.3, Section IV and conclusion. Regularized less-noisy ordering already quantifies over all blocklengths; informational degradability imposes a reference-complete information ordering. Generalized direct-sum applications invoke a spin-alignment assertion whose all-copy von Neumann version remains open. No isotropic/depolarizing equality is supplied. https://arxiv.org/pdf/2603.23417
3. X. Wang, *Pursuing the fundamental limits for quantum communication*, arXiv:1912.00931v3, Sections II.1–II.4, Propositions 1 and 3, Corollary 4. Flagged approximate-degradable extensions give valid computable upper bounds. No theorem states that successively enlarging the flag ansatz converges to the unassisted depolarizing capacity. https://arxiv.org/html/1912.00931v3
4. M. Tomamichel, *A strong converse for stabilizer codes over Pauli channels via the blowing-up lemma*, arXiv:2607.23450v1, Sections 1.1 and 6–7. The scope is full stabilizer syndrome subspaces, and the paper explicitly identifies an encoder-side obstruction beyond that class. It does not remove regularization of the stabilizer capacity or prove its equality to unrestricted capacity. https://arxiv.org/pdf/2607.23450
5. A. Krohn-Grimberghe, *A certified lower bound on the quantum-capacity threshold of the depolarizing channel*, arXiv:2608.15870, abstract and PDF inspected. Its exact finite witness and interval certification improve an achievability benchmark; they do not supply an upper-semicomputability theorem. Its quoted probability is per Pauli, whereas our `p` is the total nonidentity probability. https://arxiv.org/pdf/2608.15870
6. O. Fawzi, A. Shayeghi, H. Ta, *A hierarchy of efficient bounds on quantum capacities exploiting symmetry*, arXiv:2203.02127, scope screened via the primary abstract and publication record. Convergence for regularized channel divergence and applications to assisted capacities cannot be replaced by a convergence statement for unrestricted one-way `Q` without a new theorem. https://arxiv.org/abs/2203.02127
7. *From Permutation Symmetry to Communication Bounds and Additivity*, arXiv:2610.02176v1, Theorem 2, Corollary 3 and Section III scope checked. Its coherent-information conclusion restricts the entire input to the permutation-invariant sector/class specified there; its mixed-encoder discussion explicitly retains the classical decomposition label rather than permitting free unflagged averaging. It supplies no reduction of arbitrary full singlet-multiplicity code inputs to that class. https://arxiv.org/html/2610.02176v1

The formulae below are derived directly. No current source is used as a black box for the missing physical compensation theorem.

## An alternative upper hierarchy is sufficient; scalar M is not logically necessary

### Theorem C12.1 (computable semiconverse equivalence)

Fix a computable compact interval `I subset [0,1/4]`. Given the inherited finite-block algorithms and modulus (5), the following are equivalent:

1. `R:I->R` is uniformly computable as a function.
2. There is a uniform algorithm producing computable upper values `U_s(p)>=R(p)` at every computable `p`, with `inf_s U_s(p)=R(p)` pointwise. Monotonicity of `s -> U_s` is unnecessary.
3. The finite-block sequence `a_n(p)/n` has a computable modulus of convergence uniform on `I` (even `n`).
4. For any fixed even `n_0`, the exact dyadic gains

\[
D_j(p)=\frac{a_{2^{j+1}n_0}(p)-2a_{2^jn_0}(p)}{2^{j+1}n_0}\ge0
\tag{7}
\]

have a computable uniformly vanishing tail, with the supremum over `p` **outside** the sum:

\[
\sup_{p\in I}\sum_{j\ge J}D_j(p)\le\epsilon_J,\qquad
\epsilon_J\longrightarrow0\quad\hbox{effectively}.
\tag{8}
\]

Here a computable upper value means one can enclose it to any rational precision; an exact equality test is not required. An upper hierarchy must be accompanied by its completeness theorem `inf_s U_s=R`. Merely knowing `U_s>=R` is insufficient.

#### Proof of 1 => 2

For requested precision `2^-s`, compute a rational-valued enclosure of `R(p)` to error at most `2^(-s-1)` and add that error to its midpoint. This produces an upper value converging to `R`, uniformly. The construction is formal; it is not useful before the capacity algorithm is actually known.

#### Proof of 2 => 1

Replace the possibly nonmonotone hierarchy by its finite running minimum

\[
V_s(p)=\min_{1\le j\le s}U_j(p)\ge R(p).
\]

Define the computable finite lower envelope

\[
L_s(p)=\max_{1\le m\le s}a_{2m}(p)/(2m)\le R(p).
\tag{9}
\]

For every fixed `p`, `V_s(p)-L_s(p)->0`. To compute `R` uniformly to error `epsilon`, choose a finite computable noise grid `{p_i}` with `h`-coordinate covering radius at most `epsilon/8`. Such a grid is computable from continuity of the explicit scalar function `h`; endpoints and rational spacing suffice with a certified modulus. Dovetail finite evaluations until every grid point has certified upper/lower interval width below `epsilon/2`. More explicitly, at stage `s` approximate all finitely many `V_s(p_i),L_s(p_i)` to error at most `epsilon/32`, and stop when

\[
\widehat V_s(p_i)-\widehat L_s(p_i)+\epsilon/16<\epsilon/2
\quad\hbox{for every }i.
\tag{10}
\]

For each grid point the gap tends to zero, so the finite simultaneous strict test eventually passes. If `p_i` is within the stated `h`-radius of `p`, (5) gives the certified enclosure

\[
L_s(p_i)-\epsilon/8\le R(p)\le V_s(p_i)+\epsilon/8.
\tag{11}
\]

Its width is less than `3epsilon/4`; numerical tolerances can be included as in (10). The midpoint gives the requested approximation. This proof requires a **uniform** algorithm for the upper values, not the bare statement that every rational `R(p_i)` happens to be a computable real.

#### Proof of 1 => 3, with a direct tiling modulus

First do one fixed parameter. By nonnegative superadditivity and (4), for every `epsilon>0` there is some even `m` with

\[
\frac{a_m(p)}m>R(p)-\epsilon/4.
\tag{12}
\]

With algorithms for both sides one can search for a strict certified instance of (12). It terminates. For even `n=qm+r`, `0<=r<m`, superadditivity gives `a_n>=q a_m`, since `a_r>=0` (define `a_0=0`). Because `a_m/m<=1`,

\[
R-\frac{a_n}n
\le R-\frac{a_m}m+\frac rn\frac{a_m}m
<\epsilon/4+m/n.
\tag{13}
\]

Therefore every even `n>=4m/epsilon` has error less than `epsilon/2`. For uniformity choose a finite grid with `h`-radius `epsilon/24`, and search simultaneously for a block `m_i` at each grid point satisfying (12) with `epsilon/2` in place of `epsilon`. Set `M` above all the resulting tiling thresholds. At every grid point the error is below `epsilon/4`; for a nearby parameter, (5) adds at most `3epsilon/24`. The total is below `epsilon`. All searches and thresholds are effective.

#### Proof of 3 => 1

Choose the block from the uniform modulus, compute `a_n(p)/n` to the remaining finite precision, and use the certified error interval. This gives a uniform algorithm for `R`.

#### Equivalence with 4

Each gain in (7) is nonnegative and computable. Telescoping gives exactly

\[
\sum_{j=J}^{J+M}D_j(p)
=\frac{a_{2^{J+M+1}n_0}(p)}{2^{J+M+1}n_0}
 -\frac{a_{2^Jn_0}(p)}{2^Jn_0}.
\]

Taking `M->infinity` yields

\[
\boxed{\sum_{j\ge J}D_j(p)
=R(p)-\frac{a_{2^Jn_0}(p)}{2^Jn_0}.}
\tag{14}
\]

Thus 3 implies 4, and 4 plus one finite-block evaluation computes `R`. Equation (14) is the exact relation; it cannot be replaced by a sum of separate parameter suprema. This proves the theorem.

**Consequence for the research objective.** A complete computable upper hierarchy could bypass M. The missing assertion would then be the hierarchy's convergence to the **same unrestricted one-way capacity**. Existing PPT, separable, two-way assisted, degradable-extension, or symmetry relaxations are upper bounds; their completeness for `R` is a separate theorem. Solving their finite SDPs more accurately does not prove that theorem.

## A weaker sufficient target that respects shifted singlet fusion

The actual shifted fusion has a computable even child `m=m(L)` such that, for every sufficiently large even `L`,

\[
a_L(p)\le2a_{m(L)}(p)+27\phi(L)+\mathcal G_{m(L)}(p),
\quad
\phi(L)=\sqrt{L\log_2(L+1)},
\tag{15}
\]

\[
L/2\le m(L)\le L/2+5\phi(L),\qquad
2m(L)-L\le10\phi(L).
\tag{16}
\]

These are inherited audited inequalities. They are not an exact recurrence `a_(2n)=tilde a_n^(2)`. For `L>2N`, even `N>=4096`, they imply `L/2<=m(L)<3L/4`.

### Theorem C12.2 (accumulated-path certificate)

Suppose `g(n,p)>=0` is an explicit upper certificate for `mathcal G_n(p)`. For each starting even `L_0>2N`, descend along `L_(i+1)=m(L_i)` until the first terminal `L_q in [N,2N]`. Assume a proved, computable upper bound

\[
\sup_{p\in I}\ \sup_{L_0>2N}\
\sum_{i=0}^{q-1}\frac{g(m(L_i),p)}{L_i}\le E_g(N),
\quad E_g(N)\longrightarrow0\ \hbox{effectively}.
\tag{17}
\]

Then, for `R_N(p)=max_(N<=r<=2N, r even) a_r(p)/r`,

\[
\boxed{R_N(p)\le R(p)\le R_N(p)+E_{\rm fus}(N)+E_g(N),}
\tag{18}
\]

where, with `x=2N`,

\[
E_{\rm fus}(N)=37\sqrt{\frac{\log_2(x+1)}x}
\left[1+\frac2{\ln(4/3)}\left(1+\frac1{\ln(x+1)}\right)\right].
\tag{19}
\]

No separate-scale supremum over `p`, monotonicity of `g`, or monotonicity of `g(n,p)/n` is required.

#### Proof

Normalize (15), use `a_m/m<=1`, and retain `g` at its actual child and parameter:

\[
\frac{a_L}L\le\frac{a_m}m
 +\frac{2m-L}L\frac{a_m}m
 +\frac{27\phi(L)+g(m,p)}L
\le\frac{a_m}m+37\phi(L)/L+g(m,p)/L.
\tag{20}
\]

Iterating to the terminal window bounds the last term by (17). In reversed order the nonterminal parents increase at least geometrically by `4/3`. The function `phi(L)/L` is decreasing, so their universal costs are bounded by `sum_(j>=0)37phi(2N(4/3)^j)/(2N(4/3)^j)`. The elementary integral estimate from the inherited fusion proof gives (19): substitute `t=xe^u`, use `log_2(t+1)<=log_2(x+1)+u/ln2` and square-root concavity, and integrate `e^(-u/2)` and `u e^(-u/2)`. Thus every `a_(L_0)/L_0<=R_N+E_fus+E_g`. Take `L_0->infinity`. The lower bound is (4). This proves (18).

In particular `g(n,p)=F_n^k(p)+eta_n` is allowed by (6). The known `eta_n` contributes an explicit effective fusion tail, so the remaining structural target can be the accumulated costs `F^k` along actual fusion paths. It need not first be enlarged to one scalar envelope at each scale.

### Potential form of the new sufficient condition

A useful checkable way to establish (17) is to produce an explicit nonnegative function `W(n,p)` with a known uniform decay bound `W(n,p)<=w(N)` for every `n>=N`, where `w(N)->0` effectively, and prove

\[
\frac{g(m(L),p)}L\le W(m(L),p)-W(L,p).
\tag{21}
\]

The right side telescopes along each descending path:

\[
\sum_{i<q}g(m(L_i),p)/L_i
\le W(L_q,p)-W(L_0,p)\le w(N).
\tag{22}
\]

This is a **sufficient certificate interface**, not a constructed potential for the physical channel. Choosing `W` from the unknown rate gap would be circular. A genuine proof must construct it from known channel/code quantities and prove (21).

## Strict abstract countermodel: a computable limit need not admit a summable scalar uniform gain envelope

### Theorem C12.3

There is a uniformly computable family `a_n(x)`, `n>=1`, `x in [0,1]`, such that:

* `0<=a_n(x)<=n` and `a_(n+m)(x)>=a_n(x)+a_m(x)`;
* each normalized `a_n(x)/n` decreases in `x`, is uniformly Lipschitz, and has exact endpoint values `1` and `0`;
* `a_n(x)/n` converges uniformly and effectively to the explicit polynomial `R(x)=1-x+x(1-x)/4`;
* nevertheless on the fixed compact interior interval `I_0=[1/4,3/4]`,

\[
\boxed{\sum_{j=0}^\infty\sup_{x\in I_0}
\frac{a_{2^{j+1}}(x)-2a_{2^j}(x)}{2^j}=+\infty.}
\tag{23}
\]

Consequently no scalar nonnegative majorant of these dyadic gains can have a summable normalized dyadic tail. This holds despite a simple computable limit and an explicit uniform convergence modulus. The construction does not assert physical channel realizability.

#### Step 1: a positive partition of unity

For `k>=1`, put `N_k=2^k`, `h_k=1/N_k`, and define the standard linear hat functions on `[0,1]`

\[
\phi_{k,i}(x)=\max\{1-N_k|x-i/N_k|,0\},\qquad 0\le i\le N_k.
\tag{24}
\]

The endpoint hats are simply truncated by the interval. For `x in [i/N_k,(i+1)/N_k]`, only hats `i` and `i+1` are nonzero, and

\[
\phi_{k,i}(x)+\phi_{k,i+1}(x)=1.
\]

Hence `sum_i phi_(k,i)=1` on the whole interval. For every prefix of hats, its sum lies in `[0,1]` and is Lipschitz with constant at most `N_k`: it is a plateau of height one, at most one descending linear edge, and zero after that edge (the empty prefix is zero).

#### Step 2: enumerate positive increments

Enumerate pairs `(k,i)` lexicographically, first increasing `k`, then `i=0,...,N_k`. Let

\[
J_K=\sum_{k=1}^K(N_k+1)=2^{K+1}-2+K,\quad J_0=0.
\tag{25}
\]

Write `(k_j,i_j)` for the `j`th pair, `j>=1`, and set

\[
f_0(x)=0,\qquad
f_j(x)=\sum_{\ell=1}^j h_{k_\ell}\phi_{k_\ell,i_\ell}(x).
\tag{26}
\]

Each completed level contributes exactly the constant `h_k`. Therefore

\[
f_{J_K}(x)=\sum_{k=1}^K2^{-k}=1-2^{-K}.
\tag{27}
\]

At intermediate steps, only the current partial level varies with `x`; its Lipschitz constant is at most `h_k N_k=1`. It follows that

\[
0\le f_j\le1,\quad f_j\le f_{j+1},\quad\operatorname{Lip}(f_j)\le1,
\quad\sup_x[1-f_j(x)]\le2^{-K}\quad(j\ge J_K).
\tag{28}
\]

All these functions are rational piecewise linear and uniformly computable.

#### Step 3: make the parameter dependence decrease with fixed endpoints

Put `alpha=1/4` and define

\[
r_j(x)=1-x+\alpha x(1-x)f_j(x).
\tag{29}
\]

Then `r_j(0)=1`, `r_j(1)=0`, and `r_j` increases with `j`. At every point of differentiability,

\[
r_j'(x)=-1+\alpha[(1-2x)f_j(x)+x(1-x)f_j'(x)].
\]

The bracket has absolute value at most `1+1/4=5/4`, so

\[
-21/16\le r_j'(x)\le-11/16.
\tag{30}
\]

Piecewise absolute continuity transfers the derivative bounds to all finite differences. Thus `r_j` is decreasing, `0<=r_j<=1`, and `Lip(r_j)<=21/16`. Its explicit limit and uniform tail are

\[
R(x)=1-x+\alpha x(1-x),\qquad
0\le R(x)-r_j(x)\le\alpha2^{-K}/4=2^{-K}/16
\quad(j\ge J_K).
\tag{31}
\]

#### Step 4: impose superadditivity in the blocklength

For `n>=1`, set

\[
a_n(x)=n\,r_{\lfloor\log_2 n\rfloor}(x).
\tag{32}
\]

The integer `floor(log_2 n)` is computed by binary length, so no transcendental comparison is needed. If `q=floor(log_2(n+m))`, then `q>=floor(log_2 n)` and `q>=floor(log_2 m)`. By monotonicity in `j`,

\[
a_{n+m}=(n+m)r_q
\ge n r_{\lfloor\log_2 n\rfloor}+m r_{\lfloor\log_2m\rfloor}
=a_n+a_m.
\tag{33}
\]

All claimed range, endpoint and parameter properties follow from (29)–(30). For every `n>=2^(J_K)`, its normalized error is at most `2^(-K)/16`. This is an explicit computable, although enormous, uniform blocklength modulus.

#### Step 5: divergence after taking a separate parameter supremum at each scale

At dyadic blocklength `2^j`, the normalized gain is exactly

\[
\frac{a_{2^{j+1}}-2a_{2^j}}{2^j}
=2[r_{j+1}-r_j]
=2\alpha x(1-x)h_{k_{j+1}}\phi_{k_{j+1},i_{j+1}}(x).
\tag{34}
\]

For `k>=2`, there are at least `N_k/2` grid centers `i/N_k` in `[1/4,3/4]`. At each such center, its hat is one and `x(1-x)>=3/16`. Thus the sum of the separate suprema over the `k`th level is at least

\[
\frac{N_k}2\cdot2\alpha\cdot\frac3{16}\cdot\frac1{N_k}
=\frac{3\alpha}{16}=\frac3{64}.
\tag{35}
\]

Summing the positive constant over all levels proves (23). On the other hand, without interchanging supremum and sum, the exact telescope is

\[
\sum_{j\ge J}\frac{a_{2^{j+1}}(x)-2a_{2^j}(x)}{2^j}
=2[R(x)-r_J(x)]\le2^{-K}/8\quad(J\ge J_K),
\tag{36}
\]

uniformly in `x`. The uniform accumulated tail is therefore effective while every scalar per-scale majorant is nonsummable. This proves the theorem.

#### The same example satisfies an effective shifted-path certificate

This separation is not confined to exact dyadic paths. In the abstract model define

\[
G_m(x)=a_{2m}(x)-2a_m(x)=2m\,[r_{j+1}(x)-r_j(x)],
\qquad j=\lfloor\log_2m\rfloor.
\tag{37}
\]

The abstract `a_n` is nondecreasing in `n`: both the prefactor and the nonnegative `r` increase. Hence for every allowed child `m(L)>=L/2`,

\[
a_L(x)\le a_{2m(L)}(x)=2a_{m(L)}(x)+G_{m(L)}(x).
\tag{38}
\]

Thus the fusion inequality holds even with zero universal overhead. Along any descent with `L/2<=m(L)<3L/4`,

\[
\frac{G_{m(L)}(x)}L
\le\frac32\,[r_{\lfloor\log_2m(L)\rfloor+1}(x)
                    -r_{\lfloor\log_2m(L)\rfloor}(x)].
\tag{39}
\]

There can be at most three child lengths in a single dyadic band `[2^j,2^(j+1))`, since four successive lengths in that band would force the last to be less than `(3/4)^3*2^(j+1)<2^j`. Every child on a path stopped at `[N,2N]` is at least `N`. Summing (39) therefore gives

\[
\sup_x\sup_{\rm paths}\sum_{L>2N}\frac{G_{m(L)}(x)}L
\le\frac92\sup_x[R(x)-r_{\lfloor\log_2N\rfloor}(x)].
\tag{40}
\]

The right side has the explicit effective modulus (31). Consequently an effective accumulated-path certificate exists in this countermodel, even though the scalar-envelope requirement fails by (23). This proves strictness of the weaker path target within the abstract inherited recurrence architecture, without asserting a physical realization.

**Scope.** This does not prove that the actual physical `F_n^k` or `mathcal G_n` behaves in this way. It proves that the inherited structural facts—nonnegative superadditivity, known parameter modulus, monotone noise dependence, exact endpoint values, and even a computable analytic limit—do not justify demanding a separately optimized scalar envelope. A proof of such an envelope for the channel would remain sufficient and valuable; it is simply not a necessary logical route.

## How the research target should change

Three distinct deliverables must be kept separate:

1. A scalar theorem `F_n^k(p)<=r_I(n)` with an explicit summable envelope would close the effective regularization through the known fusion theorem.
2. A parameter-dependent, accumulated-path theorem (17) is a strictly less restrictive sufficient interface. A constructive potential (21) is one possible way to prove it.
3. An independent complete upper-semicomputable hierarchy would compute the same capacity by Theorem C12.1, even without proving the chosen scalar compensation ansatz. Its completeness, not finite SDP optimization, is the missing new theorem.

None has been proved here for the actual channel. The concrete contribution is to remove an avoidable proof requirement and state a weaker route with all shifted length and parameter quantifiers preserved. An analytic closed formula additionally requires a matching achievability family; effective numerical bracketing alone does not identify that formula.



\clearpage

# An explicit interior gap for two-way-valid converse hierarchies

Status: proved below using the standard recurrence and hashing protocols. This quantifies a known one-way/two-way distinction; it is **not** a new unassisted-capacity bound or an optimal two-way rate. The compact interval lies strictly inside the parameter regime of the main project. All logarithms are base two.

## The precise theorem and its limitation

Let

\[
\rho_p=(\operatorname{id}\otimes\mathcal N_p)(\Phi_2)
=(1-p)\Phi_{00}+\frac p3(\Phi_{01}+\Phi_{10}+\Phi_{11}),
\]

where `Phi_ab` is the Bell projector for `(I tensor X^a Z^b)|Phi_2>`. Let `D_<->(rho)` denote two-way LOCC distillable entanglement; the project's target is the different quantity `R(p)=D_->(rho_p)=Q(N_p)`.

### Theorem C12.4 (explicit relaxation gap)

For every `0<=p<=1/4`,

\[
D_{\leftrightarrow}(\rho_p)>\frac1{400}.
\tag{P1}
\]

For every

\[
p\in I_*:=\left[\frac{1999}{8000},\frac{19999}{80000}\right]
\Subset(0,1/4),
\]

the inherited no-cloning upper bound gives

\[
R(p)\le1-4p\le\frac1{2000}.
\tag{P2}
\]

Consequently any hierarchy whose every level satisfies

\[
U_s(p)\ge D_{\leftrightarrow}(\rho_p)
\]

obeys

\[
\boxed{\inf_s U_s(p)-R(p)>\frac1{500}
\quad\hbox{for every }p\in I_*.}
\tag{P3}
\]

This applies to a proposed hierarchy **only after checking that it upper-bounds two-way Choi-state distillation**—for example a distillation relaxation allowing all PPT operations. It does not rule out a hierarchy which retains one-way causality and has a separate convergence theorem. It is not correct to infer (P3) merely from the use of an SDP somewhere in a method.

## Primary sources and exact imported protocol facts

The original BBPSSW paper, Bennett, Brassard, Popescu, Schumacher, Smolin and Wootters, *Purification of Noisy Entanglement and Faithful Teleportation via Noisy Channels*, arXiv:quant-ph/9511027v2, Eq. (7) and protocol A1–A3, gives the two-to-one recurrence. Its Eq. (8) and subsequent paragraph identify the hashing yield. https://arxiv.org/pdf/quant-ph/9511027

The full hashing/error-correction treatment is Bennett, DiVincenzo, Smolin and Wootters, *Mixed-state entanglement and quantum error correction*, arXiv:quant-ph/9604024v2. https://arxiv.org/pdf/quant-ph/9604024

Below the recurrence map and all constants are reconstructed directly; the operational hashing theorem `D_->(rho_Bell)>=1-H(Bellweights)` is the standard coding theorem, also used in earlier project rounds. This new note does not import an unverified numerical distillation threshold.

## Reconstructing the recurrence by Bell-error labels

Write a Werner/isotropic Bell distribution as

\[
q_{00}=F,\quad q_{01}=q_{10}=q_{11}=u=(1-F)/3.
\]

Alice and Bob each apply a CNOT from their half of the first pair to their half of the second pair. Up to irrelevant phases, the two Bell labels transform as

\[
(a_1,b_1),(a_2,b_2)
\longmapsto (a_1,b_1\oplus b_2),(a_1\oplus a_2,b_2).
\tag{P4}
\]

They measure both qubits of the second pair in the computational basis and retain the first pair exactly when their results agree, which is the condition `a_1=a_2`. Both parties must know which pairs survived, so this recurrence stage uses two-way communication. Its success probability is

\[
s(F)=(F+u)^2+(2u)^2=F^2+2Fu+5u^2.
\tag{P5}
\]

The retained pair has label `(0,0)` precisely when `a_1=a_2=0` and `b_1=b_2`; this event has unconditioned probability `F^2+u^2`. A bilateral twirl makes the other three Bell weights equal while preserving `F`. Thus

\[
F' =\frac{F^2+u^2}{s(F)}.
\tag{P6}
\]

Each round consumes two input pairs, so its asymptotic survivor fraction is `s(F)/2`. Applying the protocol independently to many groups and retaining a number slightly below its expectation converts the stochastic yield into a deterministic asymptotic rate with abort probability tending to zero by the law of large numbers.

## Two exact rounds at the antidegradability boundary

At `p=1/4`, the initial Bell fidelity is `F_0=3/4`. Substitute in (P5)–(P6):

\[
s_0=\frac{13}{18},\qquad F_1=\frac{41}{52},
\]

\[
s_1=\frac{2305}{3042},\qquad F_2=\frac{1525}{1844},
\qquad e_2:=1-F_2=\frac{319}{1844}<\frac7{40}.
\tag{P7}
\]

The total pair yield after both rounds is

\[
Y=\frac{s_0s_1}{4}=\frac{2305}{16848}
=\frac18+\frac{199}{16848}>\frac18.
\tag{P8}
\]

No irrational numerical entropy has been evaluated in these formulae.

## An elementary certified hashing margin

For `0<x<1`, the inequality `-(1-x)ln(1-x)<=x` yields

\[
h_2(x)\le x\log_2(e/x).
\tag{P9}
\]

The function `x -> h_2(x)+x log_2 3` increases on `[0,3/4]`, since its derivative is `log_2[3(1-x)/x]>=0`. At `x_0=7/40`,

\[
\frac e{x_0}<16,\qquad \log_2 3<\frac85.
\tag{P10}
\]

The second inequality is exactly `3^5=243<256=2^8`. For the first, the exponential series gives

\[
e=1+1+\frac12+\sum_{k\ge3}\frac1{k!}
\le\frac52+\frac16\sum_{j\ge0}4^{-j}
=\frac{49}{18}<\frac{14}{5}=16x_0.
\tag{P11}
\]

Using `e_2<x_0` and (P9)–(P11),

\[
h_2(e_2)+e_2\log_2 3
\le h_2(x_0)+x_0\log_2 3
<\frac7{40}\left(4+\frac85\right)
=\frac{49}{50}.
\tag{P12}
\]

The one-way hashing theorem applied **after** the two-way recurrence consequently yields more than `1/50` ebits per surviving pair. Equations (P8), (P12) imply

\[
D_{\leftrightarrow}(\rho_{1/4})
\ge Y\,[1-h_2(e_2)-e_2\log_2 3]
>\frac18\cdot\frac1{50}=\frac1{400}.
\tag{P13}
\]

The initial two-way communication remains part of this protocol. Its final hashing stage being one-way does not convert the entire protocol into one-way LOCC.

## Transfer to the whole compact interior interval

For `p<=1/4`, the semigroup law gives a legitimate local degradation

\[
\mathcal N_{1/4}=\mathcal N_r\circ\mathcal N_p,
\qquad r=\frac{1/4-p}{1-4p/3}\in[0,1/4].
\tag{P14}
\]

Bob can apply `N_r` to his half of every Choi pair. Two-way distillable entanglement cannot increase under this local operation, so (P13) implies (P1).

For completeness, the known no-cloning line can be reconstructed from

\[
\mathcal N_p=(1-4p)\operatorname{id}+4p\,\mathcal N_{1/4},
\quad 0\le p\le1/4,
\]

where `N_(1/4)` is antidegradable. Grant Bob a classical branch flag, which can only help in an upper bound. On `L` uses let `G` be the noiseless subset. For any input `tau_(A_G A_barG)`,

\[
I_c(\tau,\operatorname{id}_G\otimes\mathcal N_{1/4}^{\otimes\bar G})
=S(A_G)+I_c(\tau_{\bar G},\mathcal N_{1/4}^{\otimes\bar G})
 -I(A_G:B_{\bar G})\le |G|.
\tag{P15}
\]

The inequality uses nonpositive coherent information for an antidegradable channel and nonnegative mutual information. Averaging over the independent branch flags gives `I_c<=L(1-4p)` for every block input. The regularized capacity theorem yields `R(p)<=1-4p`, namely (P2). Combining `1/400-1/2000=1/500` proves (P3).

## Practical implication for the alternate hierarchy route

The semiconverse equivalence in `PROOFS.md` allows an upper hierarchy to replace the scalar M ansatz, but it does not make every upper hierarchy complete. Equation (P3) is an explicit actual-channel certificate of this failure for a broad, precisely specified class of relaxations. A promising independent upper hierarchy must retain the one-way operational restriction or prove a collapse of the additional assistance on the same noise interval. The latter collapse is false on `I_*` by (P1)–(P2).


\clearpage

# Full compressed error algebra and the size of its weighted information

Status: elementary all-block proofs. These statements explain why an exact-algebra center cannot supply the missing decomposition. They do not prove the effective compensation theorem M. All entropy logarithms are base two.

## Every full compressed Pauli span is the full logical matrix space

Let L be the physical number of qubits, N=2^L, and let W:C^D -> C^N be any isometry. This includes the physical embedding of every code in A_n tensor A_n when L=2n. Let {U_mu} be all Hermitian Pauli words, with Tr(U_mu U_nu)=N delta_(mu,nu).

For any X in M_D, the physical operator Y=W X W^dagger has the Pauli expansion

\[
Y=\frac1N\sum_\mu\operatorname{Tr}(U_\mu Y)U_\mu.
\]

Multiplying by W^dagger and W gives

\[
X=\frac1N\sum_\mu\operatorname{Tr}(U_\mu W X W^\dagger)
                       W^\dagger U_\mu W.
\tag{1}
\]

Consequently span{W^dagger U_mu W}=M_D. The unital *-algebra generated by all compressed error products W^dagger U_nu^dagger U_mu W is also M_D (already take nu=identity). Its center is C I_D. No multiplicity or reference restriction was imposed. For D=1 this is the same statement M_1=C.

An equivalent quantitative identity is the compressed tight-frame formula

\[
\sum_\mu |\operatorname{Tr}(X^\dagger W^\dagger U_\mu W)|^2
       =N\|X\|_2^2.
\tag{2}
\]

Indeed Pauli Parseval gives the left-hand side as N||W X W^dagger||_2^2=N||X||_2^2. Thus the full family cannot have an exact blind logical direction. Low-weight scalar compression is fully compatible with (1): higher-weight words supply the missing directions.

## The genuine complement is injective at every positive noise

Put a=sqrt(1-p), b=sqrt(p/3), for 0<p<=1/4. A canonical one-qubit Stinespring isometry is

\[
U|\psi\rangle=a|\psi\rangle|0\rangle
                 +b\sum_{j=1}^3\sigma_j|\psi\rangle|j\rangle.
\]

Its complementary channel M_p has matrix entries

\[
[M_p(X)]_{\mu\nu}=\sqrt{w_\mu w_\nu}
                      \operatorname{Tr}(\sigma_\nu\sigma_\mu X),
\quad (w_0,w_1,w_2,w_3)=(a^2,b^2,b^2,b^2).
\tag{3}
\]

Define A_j=|0><j|+|j><0| and the Hermitian triplet matrices (T_j)_(kl)=-i epsilon_(jkl). Then

\[
M_p(I)=2\operatorname{diag}(a^2,b^2,b^2,b^2),\qquad
M_p(\sigma_j)=2ab A_j+2b^2 T_j.
\tag{4}
\]

The four outputs in (4) are Hilbert--Schmidt orthogonal; ||A_j||_2^2=||T_j||_2^2=2, and the two summands are orthogonal. In the orthonormal input basis {I/sqrt2,sigma_j/sqrt2}, the squared singular values of M_p are

\[
s_0^2=2(a^4+3b^4),\qquad
s_1^2=4b^2(a^2+b^2)\quad\text{(three times)}.
\tag{5}
\]

Their difference is

\[
s_0^2-s_1^2=2(a^2-b^2)^2\ge0.
\tag{6}
\]

Since b>0, s_1>0. Thus M_p is an injective linear map. Linear injectivity alone does not supply a physical inverse. Tensor-product singular values imply for every physical operator X, including non-Hermitian X,

\[
\|M_p^{\otimes L}(X)\|_2
\ge s_1^L\|X\|_2.
\tag{7}
\]

The same inequality holds with an arbitrary untouched reference H_R and id_R tensor M_p^L: expand in an orthonormal matrix-unit basis on R and sum squares. This is a genuinely complete Hilbert--Schmidt statement; no reference dimension appears in (7).

For the restricted code channel M_p^L Ad_W, injectivity follows immediately since Ad_W is an isometry in Hilbert--Schmidt norm. One can also read every Pauli coefficient from the (identity,mu) environment matrix entry, which is nonzero-weighted for all mu at p>0.

## Complete-reference leakage is strictly positive, with an exponential lower certificate

Let |Phi_W>_(RA)=(I tensor W)|Phi_D>, rho_RA=|Phi_W><Phi_W|, and rho_A=W W^dagger/D. Define

\[
X_{RA}=\rho_{RA}-\frac{I_R}{D}\otimes\rho_A.
\]

Using purity, Tr rho_RA^2=1, Tr(rho_RA(I/D tensor rho_A))=1/D^2, and Tr(I/D tensor rho_A)^2=1/D^2, hence

\[
\|X_{RA}\|_2^2=1-D^{-2}.
\tag{8}
\]

Let omega_RE=(id_R tensor M_p^L)(rho_RA). Then omega_R=I_R/D and omega_E=M_p^L(rho_A), so its correlation difference is exactly (id_R tensor M_p^L)(X_RA). Quantum Pinsker, with base-two relative entropy, and ||Y||_1>=||Y||_2 give

\[
\begin{aligned}
\delta_p(W)
&=D(\omega_{RE}\Vert\omega_R\otimes\omega_E)\\
&\ge\frac{\|\omega_{RE}-\omega_R\otimes\omega_E\|_1^2}{2\ln2}\\
&\ge\frac{s_1^{2L}(1-D^{-2})}{2\ln2}\\
&=\boxed{\frac{[\,4(p/3)(1-2p/3)\,]^L(1-D^{-2})}{2\ln2}}.
\end{aligned}
\tag{9}
\]

This is zero for D=1 and strictly positive for D>1,p>0. It applies to every physical code, including exact-k codes, and to the full true environment. It only decays exponentially with L and therefore does not supply the extensive or local-score-compensated leakage required by M. In fact good positive-rate codes can have exponentially small leakage, consistently with (9).

For completeness, the Pinsker step in (9) follows from a binary measurement onto the positive part of rho-sigma. Its output probabilities x,y obey |x-y|=||rho-sigma||_1/2. Data processing reduces quantum relative entropy to binary relative entropy. With natural logarithms, the latter as a function of x has value and first derivative zero at x=y and second derivative 1/[x(1-x)]>=4. Taylor integration therefore gives D_bin,e(x||y)>=2(x-y)^2. Dividing by ln2 gives precisely the constant in (9); boundary cases follow by continuity or infinite relative entropy. Thus no dimension-dependent entropy estimate is hidden in that step.

The distinction is substantive: the full weighted error family is never exactly blind on a nontrivial logical code, but the information carried by its weak directions can be exponentially small. Passing to the center of the full exact error algebra erases precisely this quantitative question.

## Relation to representation/CV methods

Any effective representation-theoretic decomposition must therefore retain the actual weights or a justified approximate spectral cutoff. A decomposition of the center of the full exact compressed error algebra is always trivial. Neither (2) nor (7) controls the Umegaki entropy at the scale needed for M: (2) is unweighted and (7) pays an exponential factor. An operator-to-CV transfer must preserve the complete reference and quantify the weighted metric, instead of using the absence of an exact kernel as an extensive leakage claim.

No priority claim is made for these linear-algebra/Pinsker facts; this round uses their explicit form to audit the proposed route.
