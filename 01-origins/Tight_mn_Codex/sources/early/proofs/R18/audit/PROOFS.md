# D18：真实环境支撑旋转、近最优 Petz 参考不稳定性与独立审查

本分支全部对数以 bit 为单位；自然对数写作 \(\ln\)。最终 buffered converse、有效 \(\mathcal G_n\) 尾界、容量数值区间与解析 tight rate 仍开放。D18.1–D18.6 是本轮在实际输入域上推导的结构定理或障碍；后续章节独立核查其他分支，不以同源模型的一致意见代替证明。

## D18.1 固定物理对象及通道分数

设偶数 \(n\)，\(A_n=M_{n,0}\) 是完整 \(n\)-qubit singlet 空间，\(V_n:A_n\hookrightarrow(\mathbb C^2)^{\otimes n}\) 为等距嵌入。采用
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\tag{D18.1}
\]
\(p\) 是总非恒等 Pauli 概率；研究任意声明的紧区间 \(I\Subset(0,1/4)\)。全部参考与互补均保留。对任意有限维信道 \(L:A\to B\) 及完整纯化 \(R\)，
\[
t_L(\rho)=2I_c(\rho,L)-S(\rho)=2I(R:B)-3S(R)=S(\rho)-2I(R:E).
\tag{D18.2}
\]
最后两式由输出 \(RBE\) 纯及 \(S(R)=S(\rho)\) 得到。分数不依赖互补的等距选择，但不同参数处互补态之间的相对熵依赖它们的共同对齐。

## D18.2 真实规范 Pauli 环境在任意两个噪声参数间支撑旋转

**定理。** 固定同一个 Pauli-label 环境，使用规范 Stinespring
\[
W_p=\sum_{P\in\{I,X,Y,Z\}^{\otimes n}}\sqrt{w_P(p)}\,PV_n\otimes|P\rangle_E,
\qquad w_P(p)=(1-p)^{n-|P|}(p/3)^{|P|}.
\tag{D18.3}
\]
令 \(E_p(\tau)=\operatorname{Tr}_B W_p\tau W_p^\dagger\)。对每一个合法输入 \(\tau\in\mathcal S(A_n)\)，每个不同的 \(p,q\in(0,1)\)，均有
\[
\boxed{D(E_p(\tau)\Vert E_q(\tau))=D(E_q(\tau)\Vert E_p(\tau))=+\infty.}
\tag{D18.4}
\]
在两块联合输入 \(A_n\otimes A_n\) 上结论也成立。

**证明。** 总自旋为零给出
\[
0=\Big(\sum_{i=1}^n\boldsymbol\sigma_i\Big)^2V_n
=\Big(3nI+2\sum_{i<j}\sum_{a=x,y,z}\sigma_i^a\sigma_j^a\Big)V_n.
\]
因此设 \(c_n=3n/2\)，则
\[
\Big(c_nI+\sum_{i<j,a}\sigma_i^a\sigma_j^a\Big)V_n=0.
\tag{D18.5}
\]
零重量与二重量 Kraus 振幅分别为
\[
u_0(p)=(1-p)^{n/2},\qquad
u_2(p)=(p/3)(1-p)^{(n-2)/2}.
\]
定义实环境向量 \(z_q\)：其 \(I^{\otimes n}\) 坐标为 \(c_n/u_0(q)\)，每个 \(\sigma_i^a\sigma_j^a\) 坐标为 \(1/u_2(q)\)，其他坐标为零。于是由环境 Gram 公式，
\[
\begin{aligned}
\langle z_q,E_p(\tau)z_q\rangle
&=\operatorname{Tr}\tau\,F_{p,q}^\dagger F_{p,q},\\
F_{p,q}&=\sum_P(z_q)_P\sqrt{w_P(p)}PV_n\\
&=c_n\Big[\frac{u_0(p)}{u_0(q)}-\frac{u_2(p)}{u_2(q)}\Big]V_n.
\end{aligned}
\tag{D18.6}
\]
\(p=q\) 时右端为零，所以正算子 \(E_q(\tau)\) 满足 \(z_q\in\ker E_q(\tau)\)。若 \(p\ne q\)，则
\[
\frac{u_2(p)}{u_0(p)}=\frac p{3(1-p)}\ne\frac q{3(1-q)},
\]
故 D18.6 严格大于零，与 \(\tau\) 无关。因此 \(\operatorname{supp}E_p(\tau)\not\subseteq\operatorname{supp}E_q(\tau)\)。交换 \(p,q\) 得反向不包含，按 Umegaki 相对熵支撑定义即得 D18.4。两块输入只须在第一块使用 D18.5，第二块取恒等，再对其所有 Pauli 环境坐标求和；或将完整 \(2n\)-qubit 输入视为总 singlet 直接应用证明。□

**范围。** 结论适用于每个输入，包括精确最大点和所有有限近最大点。它不依赖未知容量，也不来自罕见分支。但是，它只否定直接把两个参数处的规范 Pauli 环境当作同支撑参考。允许随参数改变环境等距、使用真实连接 bath，或直接比较光滑的环境熵，均未被否定。它不反驳有限噪声信息恒等式或最终 buffered bound。

## D18.3 Bob 与完整参考–Bob 态的参数漂移有统一有限控制

固定任意 \(N\)-qubit 输入及其任意外部参考 \(R\)，令
\[
\omega_{RB}(p)=(\operatorname{id}_R\otimes\mathcal N_p^{\otimes N})(\rho_{RA}).
\]
对 \(0<p<q<1\)，逐个 Kraus 权重比值给
\[
\boxed{
\Big(\frac{1-q}{1-p}\Big)^N\omega(p)
\preceq\omega(q)
\preceq\Big(\frac qp\Big)^N\omega(p).
}
\tag{D18.7}
\]
确实，对重量 \(k\)，权重比为
\( [(1-q)/(1-p)]^{N-k}(q/p)^k\)，位于 D18.7 两常数之间；乘各正分支态并求和即可。对 Bob 边缘同样成立。

若只考察 Bob，\(p>0\) 时输出严格正：Pauli twirl 及最小权重给
\[
B_p\succeq(2p/3)^N I_B\quad(0<p<3/4).
\tag{D18.8}
\]
逐项微分同理得到
\[
-\frac N{1-p}B_p\preceq\partial_pB_p\preceq\frac NpB_p.
\]
矩阵对数的 Fréchet 导数是正映射，且 \(D\ln(B)[B]=I\)，故
\[
\boxed{
-\frac N{(1-p)\ln2}I\preceq\partial_p\log_2B_p
\preceq\frac N{p\ln2}I.
}
\tag{D18.9}
\]
这些界虽保留线性 \(N\)，没有最小输入特征值因子。

更强的二次平均漂移界来自带经典 Pauli 标记的提升态
\[
\widehat\omega(p)=\sum_Pw_P(p)|P\rangle\langle P|\otimes
(I_R\otimes P)\rho_{RA}(I_R\otimes P).
\]
每个条件态与 \(p\) 无关，因此
\[
D(\widehat\omega(p)\Vert\widehat\omega(q))
=N d_2(p\Vert q),
\]
其中
\(d_2(p\Vert q)=p\log_2(p/q)+(1-p)\log_2[(1-p)/(1-q)]\)。丢弃标记并用 DPI：
\[
\boxed{D(\omega(p)\Vert\omega(q))\le N d_2(p\Vert q)
\le\frac{N(p-q)^2}{q(1-q)\ln2}.}
\tag{D18.10}
\]
最后一步由经典 \(D\le\log_2(1+\chi^2)\le\chi^2/\ln2\)，Bernoulli 的 \(\chi^2=(p-q)^2/[q(1-q)]\) 得到。此界不能把 \(RB\) 免费替代为真实 \(E\)；D18.4 正好显示这种偷换会失效。

## D18.4 实际绝对近最优参考之间，Petz 恢复在 diamond 范数下不一致连续

这是本轮主要实际近最优障碍。它针对恢复映射对输入参考的最坏范数稳定性；不否定带权熵比较或同一输入的两时刻反向过程。

令 \(n\ge4\) 为偶数，\(d_n=\dim A_n=\operatorname{Cat}(n/2)\)，\(D=d_n^2\)，\(L=K_{n,p}^{\otimes2}\)。任意精确最大点 \(\Omega\) 满足 \(T(\Omega)=b_n\)。取 \(\Omega\) 的一组正交特征基 \(\{\phi_j\}_{j=1}^D\)，物理向量为 \(V\phi_j\)，\(V=V_n\otimes V_n\)。记
\[
c_j=\langle\phi_j|\Omega|\phi_j\rangle,\qquad
b_j=\langle V\phi_j|L(\Omega)|V\phi_j\rangle.
\]
由于 \(\sum_jc_j=1\)、\(\sum_jb_j\le1\)，存在 \(\phi\) 使 \(c+b\le2/D\)，故分别 \(c,b\le2/D\)。设 \(P=|\phi\rangle\langle\phi|\)，
\[
\Omega'=\frac{\Omega-cP}{1-c}.
\tag{D18.11}
\]
由于所取方向是特征向量，\(P\Omega'=0\)，并有精确正交重心分解 \(\Omega=(1-c)\Omega'+cP\)。以 \(\operatorname{T}=\frac12\|\cdot\|_1\) 记迹距离，
\[
\operatorname{T}(\Omega,\Omega')=c\le2/D.
\tag{D18.12}
\]
令严格正的 Bob 态 \(B=L(\Omega')\)、\(A=L(P)\)，则
\[
b':=\langle V\phi|B|V\phi\rangle
=\frac{b-c\langle V\phi|A|V\phi\rangle}{1-c}
\le\frac{2/D}{1-2/D}\le4/D,
\]
而零 Pauli 错误分支给
\[
a':=\langle V\phi|A|V\phi\rangle\ge(1-p)^{2n}.
\]
于是广义似然比最大值
\[
M:=\|B^{-1/2}AB^{-1/2}\|_\infty
\ge\frac{a'}{b'}
\ge\frac14(1-p)^{2n}D.
\tag{D18.13}
\]
中央二项式系数是最大项，故 \(\binom n{n/2}\ge2^n/(n+1)\)，从而
\[
d_n\ge\frac{2^n}{(n+1)^2},\qquad
\boxed{M\ge\frac{[4(1-p)^2]^n}{4(n+1)^4}.}
\tag{D18.14}
\]
对任意 \(I\Subset(0,1/4)\)，右端至少以底数 \(4(1-p_+)^2>9/4\) 指数增长。

事实上可在整个开区间使用同一个保守下界
\[
M\ge L_n:=\frac{(9/4)^n}{4(n+1)^4}.
\tag{D18.14a}
\]
精确整数比较 \(9^{20}>16\cdot21^4\cdot4^{20}\) 给 \(L_{20}>4\)；对偶数 \(n\ge20\)，
\(L_{n+2}/L_n=(9/4)^2[(n+1)/(n+3)]^4>1\)。因此以下全部渐近结论具有显式起点 \(n=20\)，不用未知的近最优收敛阈值。

选择
\[
u=\frac1{M+1},\qquad v=\frac2{M+2},\qquad
\tau_w=(1-w)\Omega'+wP\quad(w=u,v).
\tag{D18.15}
\]
两态均是原联合域的合法输入，且
\[
\operatorname{T}(\tau_u,\tau_v)=v-u
=\frac M{(M+1)(M+2)}\le1/M.
\tag{D18.16}
\]

**绝对近最优性。** 这里可以直接利用真实输入重心信用，而不支付环境维数连续性。对上面的正交二元 ensemble，有 \(\chi_A=h_2(c)\)、\(0\le\chi_B\le\chi_A\)、\(\chi_E\ge0\)。利用 \(T(P)=0\) 与 \(T(\Omega)=b_n\)，
\[
\begin{aligned}
(1-c)[b_n-T(\Omega')]+cb_n
&=b_n-(1-c)T(\Omega')\\
&=2\chi_B-2\chi_E-\chi_A\le h_2(c).
\end{aligned}
\]
左端各项非负，因为 \(b_n\ge0\) 且 \(\Omega'\) 合法。由 \(c\le2/D\le1/2\)，
\[
b_n-T(\Omega')\le\frac{h_2(c)}{1-c}
\le2h_2(2/D)=:\Delta_n.
\tag{D18.17}
\]
纯输入 \(P\) 的分数为零。混合 Holevo 恒等式给
\[
\boxed{
0\le b_n-T(\tau_w)\le\Delta_n+2nw+3h_2(w).
}
\tag{D18.18}
\]
由 D18.14，右端在每个紧区间 \(I\) 上显式指数趋零（乘多项式因子）；没有使用 \(Q\) 或未知收敛速度。

更具体地，对全部偶数 \(n\ge20\) 与 \(0<p<1/4\)，令 \(\zeta_n=2/L_n<1/2\)，则 \(u,v\le\zeta_n\)，两个近最优缺口统一不超过
\[
2h_2(2/D)+2n\zeta_n+3h_2(\zeta_n)\longrightarrow0,
\qquad\operatorname{T}(\tau_u,\tau_v)\le L_n^{-1}.
\tag{D18.18a}
\]

**Petz 映射分离。** 定义真正的态参考 Petz 恢复
\[
\mathcal R_w(Y)=\tau_w^{1/2}L^*\bigl[\sigma_w^{-1/2}Y\sigma_w^{-1/2}\bigr]\tau_w^{1/2},
\qquad\sigma_w=(1-w)B+wA.
\tag{D18.19}
\]
\(\sigma_w\) 严格正，故 \(\mathcal R_w\) 是整个 Bob 空间上的 CPTP map。由于 \(P\Omega'=0\)，
\[
\mathcal R_w^*(P)=w\sigma_w^{-1/2}A\sigma_w^{-1/2}=:E_w.
\tag{D18.20}
\]
令 \(C=B^{-1/2}AB^{-1/2}\)。取
\(X_w=\sigma_w^{-1/2}B^{1/2}\)，则
\(X_w[(1-w)I+wC]X_w^*=I\)。因此
\(U_w=X_w[(1-w)I+wC]^{1/2}\) 是酉矩阵，且
\[
E_w=U_w\frac{wC}{(1-w)I+wC}U_w^*,\qquad
\|E_w\|_\infty=\frac{wM}{1-w+wM}.
\tag{D18.21}
\]
代入 D18.15，\(\|E_u\|=1/2\)、\(\|E_v\|=2/3\)。故
\(\|E_v-E_u\|_\infty\ge1/6\)。存在 Bob 纯输入 \(Y\) 使两恢复态在测量 \(P\) 的概率差至少 \(1/6\)。它们均为迹一，故
\[
\boxed{\|\mathcal R_v-\mathcal R_u\|_\diamond\ge1/3.}
\tag{D18.22}
\]

**结论及限制。** 对任意紧区间 \(I\Subset(0,1/4)\)，存在绝对近最优误差指数趋零、彼此迹距离指数趋零的两个实际参考态，其 Petz 恢复的 diamond 距离仍至少 \(1/3\)。因此任何固定 \(\gamma>0\) 的
\[
\|\mathcal R_\rho-\mathcal R_\sigma\|_\diamond
\le\operatorname{poly}(n)\operatorname{T}(\rho,\sigma)^\gamma
\]
不能在所有实际近最优参考上统一成立。障碍来自最坏 Bob 查询方向的似然放大；不把该最坏查询的成本等同于真实输出分布下的平均成本。此结论不否定原 buffered 容量界，也不否定固定输入、仅改变噪声参数时的 Petz cocycle。

对每个固定n和固定p>0，Bob输出有统一正下界，平方根和输出逆平方根连续，因此Petz参考映射在该有限维紧状态空间上仍一致连续。本结论否定的是n增长时具有poly(n)常数的统一Hölder模；不是有限n的不连续性。

## D18.5 对 A18 高效仪器正规形的独立审查

已逐式独立核查 A18.1–A18.17，结论通过，范围如下。

每条保留记录一个 Kraus 的仪器 \(U\to ZQ\) 的 Stinespring 是 \(\sum_z|z\rangle_Z|z\rangle_FF_z\)。对纯化 \(CUYW\)，条件信息损失
\[
I(U:Y|C)-I(ZQ:Y|C)=I(F:Y|CZQ)=I(F:Y|W)\le H(Z).
\tag{D18.23}
\]
最后一步因为迹掉保留的 \(ZQ\) 后 \(FYW\) 为 cq 态，\(H(F|YW)\ge0\)。对 \(Y=A,B,E\) 的损失满足 \(0\le L_B,L_E\le L_A\le H(Z)\)，所以带符号分数损失位于 \([-H(Z),3H(Z)]\)，常数正确。

谱分箱后的成功滤波和失败算子合起来严格 TP；成功记忆边缘精确平坦，失败权重不超过 \(\eta+\kappa\)。记录熵界为 \(\log(v+1)+h_2(\eta+\kappa)\)。取 \(\eta=\kappa=n^{-2}\)、\(D_U,d_A\le2^n\)，得到
\[
E_n=9\log_2 n+6+3h_2(2/n^2)+6/n.
\]
信用平均身份使用的 \(A\) ensemble 真正保持重心，失败分支只按总概率支付；不能把它偷换成原联合输入在原信道前的 ensemble。完整 Bob 后处理使 \(t\) 损失不超过 \(2H(Z)\)，由固定输入近最大性推出新信道最大值与见证误差界均正确。新互补必须包含仪器环境 \(F\)。

good 记忆仍可能指数维且高度纠缠。该正规形是新工具，不是已取得 \(\mathcal G_n\) 尾界。

## D18.6 主控固定 Pauli 重量 reduction 的独立审查

令 \(F_{N,k}\) 为恰 \(k\) 个非恒等 Pauli、支撑和轴均匀的信道。对同一任意输入及完整参考，写 \(t_k=t_{F_{N,k}}\)。D 独立验证以下结论。

从均匀重量 \(k<N\) 的 \(P\) 中，均匀选择一个空位和一条 Pauli 轴，记 \(Q\) 并令 \(P'=QP\)。\(Q\) 的边缘在 \(3N\) 个单错误中均匀，\(P'\) 在重量 \(k+1\) 中均匀，因为每个 \(P'\) 有 \(k+1\) 种删除来源，
\[
\frac{k+1}{\binom Nk3^k\,3(N-k)}
=\frac1{\binom N{k+1}3^{k+1}}.
\]
保留经典 \(Q\) 后，受控 Bob 酉保持条件 coherent information；忘掉该标签时，两端的损失各是一个 \([0,H(Q)]\) 中的条件互信息。因此
\[
\boxed{|t_{k+1}-t_k|\le2\log_2(3N).}
\tag{D18.24}
\]
若 \(K\sim\operatorname{Bin}(N,p)\)，iid Bob 态是重量态的混合。由 \(I_c=-S(R|B)\)，
\[
t_{\mathcal N_p^{\otimes N}}=\mathbb E[t_K]-2I(R:K|B).
\tag{D18.25}
\]
其中 \(0\le I(R:K|B)\le H(K)\le\log_2(N+1)\)。对最近整数 \(k_0\)，
\[
\boxed{
|t_{\mathcal N_p^{\otimes N}}-t_{F_{N,k_0}}|
\le2\log_2(3N)\bigl[\sqrt{Np(1-p)}+1/2\bigr]+2\log_2(N+1).
}
\tag{D18.26}
\]
这是同一固定输入的全参考界。可在证明统一误差后对同一合法域取最大值；没有给标签免费资源，也没有交换最大值与积分。环境通过完整 \(RB\) 的纯度恒等式严格保留。该结果本身不证明固定重量信道的增益尾界。

## D18.7 C 分支 thinning 与完整融合的独立审查（通过）

对任意输入扩张 \(\rho_{RA}\)，定义固定参考分数
\[
J_R(L(\rho))=-2S(R|B)-S(R).
\]
条件熵凹且 \(-S(R)\) 凸，故 \(J_R\) 对 \(\rho_{RA}\) 凸。分解成纯 \(RA\) 态，每一项是合法输入的普通 \(t_L\)，所以 \(J_R\le a(L)\)。这在扩大输入支撑但不扩大 \(R\) 时尤其有用。

thinning：\(\mathcal N_p=r\mathcal N_q+(1-r)\mathcal R\)，\(r=\lambda_p/\lambda_q\)、\(\lambda_p=1-4p/3\)。保留随机 subset 旗标只提高 converse。singlet 的 retained 子系统分解为 \(\pi_j\otimes\rho_{RM_j}\)；给定输入 \(j\) 旗标后 \(J_R(\mathrm{flag})=\sum_jp_jJ_{R,j}-\chi(R:j)\le\sum_jp_jJ_{R,j}\)。添加 \(2j\) 个物理自旋完成 singlet 不改变旧边缘，新增 Bob 输出只提高 \(J_R\)。平均 subset 的权重为 \(m_{k,j}m_{L-k,j}/m_{L,0}\)。这些步骤均通过；\(r>2/3\) 意味着此 reduction 自身不能在原参数域将 \(2n\) 缩到 \(n\)。

完整融合：半块 collective SU(2) twirl 的完全指数可取
\[
K_n=\sum_j(2j+1)^2=\binom{n+3}3.
\]
证明使用加权 block Cauchy 与 \(\rho_{jj}\preceq d_j^2\mathcal T(\rho_{jj})\)，即 \(\rho\preceq K_n\mathcal T(\rho)\)，包括任意参考。条件期望满足
\[
I(R:B)_\rho-I(R:B)_{\mathcal T\rho}
=\Delta S(RB)-\Delta S(B)\le D(\rho_{RB}\Vert\mathcal T\rho_{RB})\le\log K_n.
\]
因而 \(J_R\) 成本至多 \(2\log K_n\)。输入半块 twirl 消除不同 \(j\) 的相干并将载体 singlet 变为 \(\pi_j\otimes\pi_j\)，参考和重数结构仍完整。揭示 \(j\) 的额外 \(-\chi(R:j)\) 有利于上界。低自旋通过固定参考的 singlet completion 控制为 \(b_{n+2J}\)；高自旋 \(J_R\le S(R_j)\le\log\dim R\le2n\)。若尾概率至多 \(\beta\)，则
\[
\boxed{a_{2n}(p)\le b_{n+2J}(p)+2\log_2\binom{n+3}3+2n\beta.}
\tag{D18.27}
\]
上述核心身份和不等式独立通过；随后核查 C18.19–29 的最终常数也通过：父长度至少8192时，子长度小于父长度的3/5，归一化融合成本常数4；多尺度积分、最优缓冲分配及同噪声终点的2η成本正确。已实际运行C分支5组精确证书，包括半块长度为奇数的8194情形。所有容量尾公式仍明确条件于未证明的物理增益界。

## D18.8 尚未关闭的核心缺口

本分支没有证明 \(b_n(p)\le2a_n(q_\delta)+r_I(n,\delta)\) 的有效次线性 \(r_I\)。D18.4 阻止用近最优态迹距离网格直接量化强恢复映射；D18.2 阻止未经对齐的规范环境跨噪声相对熵。两者均保留带权、同一输入、真实 bath 与有符号补偿的路线。A 的平坦记忆正规形、主控的固定错误重量 reduction 与 C 的完整融合改进通过独立审查；还需要一个只利用实际物理可实现性的内部补偿不等式。
