# C18：固定参考得分、真实噪声稀释与完整融合

本文件所有熵和 log 均为 bit，ln 为自然对数。最终 tight rate、有效物理缓冲余项以及有效 G 尾仍开放。最强有限新结果见 C18.27–28：固定参考混态扩张允许常数成本的物理 pair 删除，从而无长度偏移地控制完整融合和 ordinary/singlet 域差。C18.11–14 与 C18.24 中有关物理 G/r 的假设仍未证明。所有结果为本轮独立推导，无优先权主张。

## C18.1 对象和固定参考得分

对偶数 L，A_L=M_(L,0) 是完整 L-spin singlet 重数空间，V_L 为其物理嵌入，K_(L,p)=N_p^tensor L Ad_VL，其中
\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\qquad
\lambda_p=1-4p/3.
\]
定义 a_L(p)=max_tau t_(L,p)(tau)，t=2Ic-S，b_L(p)=max_tau t_(K_L,p tensor K_L,p)(tau)。记 a_0=0。所有纯输入 t=0，故 0<=a_L<=log dim A_L<=L。向合法 singlet 输入附加纯两-spin singlet 保持其 t，故 a_L 随偶数 L 单调不减，b_L 亦然。

关键辅助泛函对任意双系统态 omega_RB 定义为
\[
\mathfrak J_R(\omega_{RB})
:=2I(R\rangle B)_\omega-S(R)_\omega
=-2S(R|B)_\omega-S(R)_\omega
=2I(R:B)_\omega-3S(R)_\omega.
\tag{C18.1}
\]
若 R 是输入 tau_A 的完整纯化且 B=K(A)，它恰等于原物理目标 t_K(tau)。对一般混态扩张，不能将它叫作 t_K(omega_A)，但下节证明了可靠的上界。

## C18.2 任意混态参考扩张的精确凸性信用

固定信道 K:A->B 和合法线性输入子空间 H_0⊆A。对任意 omega_RA 支撑于 R tensor H_0，取任意纯态分解
\[
\omega_{RA}=\sum_zq_z\psi^z_{RA},\qquad \rho_A^z=\operatorname{Tr}_R\psi^z.
\]
给输出引入经典分解标签 Z。条件熵恒等式给
\[
\begin{aligned}
\mathfrak J_R((\mathrm{id}_R\otimes K)\omega)
={}&\sum_zq_z t_K(\rho_A^z)
-2I(Z:R|B)-I(Z:R).
\end{aligned}
\tag{C18.2}
\]
完整推导：S(R|B)-Σq_zS(R|B)_z=I(Z:R|B)，S(R)-Σq_zS(R)_z=I(Z:R)。每个 psi_z 是 rho_A^z 的完整纯化（多余零支撑无关），逐项代入 C18.1 即得。两个减项非负，所以
\[
\boxed{\mathfrak J_R((\mathrm{id}_R\otimes K)\omega)
\le\max_{\rho\in\mathcal S(H_0)}t_K(\rho).}
\tag{C18.3}
\]
本式无需把原 R 偷换成更大纯化，不要求 omega_RA 纯，也不要求分解标签对 Bob 免费可见。它同时证明 J 是关于 omega_RA 的凸泛函。固定 R 的边缘时，Bob 后处理只减小 I(R:B)，从而只减小 J。

## C18.3 经典旗标的正确参考公式

对任意 cq 态 Σ_zq_z |z><z| tensor omega_RB^z，R 的边缘通常依赖 z。精确地
\[
\mathfrak J_R(R:BZ)=\sum_zq_z\mathfrak J_{R_z}(R:B)_{\omega^z}-I(R:Z).
\tag{C18.4}
\]
这是 C18.2 中不将各分支纯化时的条件熵链式恒等式。若 Z 独立 R，最后一项为0。丢弃 Bob 的 Z 则再损失 2I(R:Z|B)。后文所有虚拟旗标都支付这个精确量，不引入免费操作资源。

## C18.4 物理噪声稀释的实际分支

取 0<=q<=p<3/4，r=lambda_p/lambda_q∈[0,1]。对 qubit replacement R(omega)=Tr(omega) I/2，直接比较 Bloch 收缩因子得
\[
\mathcal N_p=r\mathcal N_q+(1-r)\mathcal R.
\tag{C18.5}
\]
L 次乘积的 Bernoulli 保留子集 S⊆[L] 权重为 w_S=r^|S|(1-r)^(L-|S|)。给 Bob 增加虚拟经典 S，只能提高固定参考 J；丢掉 S 后恰为原 N_p^L。S 独立 R，因此
\[
t_{L,p}(\tau)
\le\sum_Sw_S\mathfrak J_R((\mathrm{id}_R\otimes\mathcal N_q^{\otimes |S|})(\omega_{RA_S})),
\quad \omega_{RA_S}=\operatorname{Tr}_{A_{S^c}}\psi_{RA_L}.
\tag{C18.6}
\]
replacement 输出独立于 R 和保留输出，对 J 不起作用。更精确地，右端减去左端等于 2I(R:S|B)≥0，B 是全部原物理 Bob 输出。

这里不是将后选择状态当作完整纯化输入。omega_RA_S 一般为混态扩张，须使用 C18.3。

## C18.5 保留子集的完整 Schur 结构

原输入和 R 的联合态对所有集体 SU(2) 在物理 L spins 上精确不变。偏迹保持不变性，因此 k=|S| 时
\[
\omega_{RA_S}=\bigoplus_jp_{j|S}\frac{I_{H_j}}{2j+1}\otimes\omega^{S,j}_{R M_{k,j}}.
\tag{C18.7}
\]
范围为 j=0,1,...,min(k,L-k)/2（k 偶数），或 j=1/2,3/2,...（k 奇数）。原全 singlet 意味着保留子集与丢弃子集的自旋相同，所以 j<=min(k,L-k)/2。

在输入先读出已经对角的 j，不改变 RA_S 的边缘。再把 j 交给 Bob 是一个合法的上界 extension。C18.4 给
\[
\mathfrak J_R(\mathcal N_q^k(\omega_{RA_S}))
\le\sum_jp_{j|S}\mathfrak J_{R_j}(\mathcal N_q^k(\pi_j\otimes\omega^{S,j}_{RM})),
\tag{C18.8}
\]
且右端与左端的精确差是 I(R:J|S)+2I(R:J|B,S)，逐 S 解释条件量。

## C18.6 固定参考下的 singlet 完成无得分罚项

对 C18.7 一个 j 分支，新增 2j 个物理 spin，其完全对称 irrep 是 H_j。将旧 H_j 与新 H_j 准备为唯一的 spin-j singlet |Omega_j>，并保留原 omega_RM：
\[
\widetilde\omega_{R,A_{k+2j}}
=|\Omega_j\rangle\langle\Omega_j|_{H_j\,H_j^{new}}
\otimes\omega^{S,j}_{RM},
\tag{C18.9}
\]
经自然的 SU(2) 嵌入理解右端。它的物理支撑位于完整 A_(k+2j)，偏迹新 spins 恰恢复旧 π_j tensor omega_RM。对新旧全部 spins 施加同一个 N_q 后，丢弃 Bob 新输出恢复原分支。故 Bob DPI 和 C18.3 给
\[
\boxed{
\mathfrak J_{R_j}(\text{旧分支 Bob})
\le\mathfrak J_{R_j}(\text{完成后的 Bob})
\le a_{k+2j}(q).}
\tag{C18.10}
\]
第一步的信用恰为 2I(R:B_new|B_old,S,j)≥0。第二步用任意合法混态扩张的纯分解；不能断言完成态本身是原优化的完整纯化。此区分使得此前按输入完整纯化计算的 8j 罚项不再必要。

k+2j 为偶数，且 k+2j<=L。所有物理新增 spins 都经历 N_q，没有把它们作为无噪声辅助资源。

## C18.7 实际噪声—长度的精确随机 reduction

定义
\[
m_{k,j}=\binom{k}{k/2-j}-\binom{k}{k/2-j-1},\qquad
 d_L=m_{L,0}=\mathrm{Cat}_{L/2},
\]
非法 binomial 取0。固定 k，平均所有同大小保留子集的 spin-j 测量在 A_L 上与 S_L 对易。A_L 是不可约 S_L 表示 [L/2,L/2]，所以该平均为标量。其迹由完整 singlet 的两侧 Schur 分解给出 m_kj m_(L-k)j。于是，对任意输入 tau，
\[
\frac1{\binom Lk}\sum_{|S|=k}p_{j|S}
=\frac{m_{k,j}m_{L-k,j}}{d_L}.
\tag{C18.11}
\]
这仅在对子集平均后输入独立；不声称每个特定子集的 j 分布独立输入。

合并 C18.6–C18.11，并最大化 tau，得到真正全块长、全输入的实际 reduction：
\[
\boxed{
a_L(p)\le\mathbb E\,a_{K+2J}(q),\quad
K\sim\mathrm{Bin}(L,r),\quad
\Pr(J=j|K=k)=\frac{m_{k,j}m_{L-k,j}}{d_L}.}
\tag{C18.12}
\]
右侧所有长度均为合法偶数且不超过 L。最坏环境范数、最小谱值、迹距离解耦和有限数值外推都未使用。

可以保留 C18.2、C18.4、C18.6 中任意一组非负信用，得到更强的输入依赖比较。把纯分支得分替换为 a_(K+2J) 时还产生合法局部得分缺口。仅将全部信用重新命名并取 inf 并不产生新的有效界；要推进 buffered tensorization，仍需证明它们与联合—局部增益的额外关系。

## C18.8 显式压缩长度与失败概率

对 1<=k<=L-1，Hoeffding 的 binomial 系数上界和 d_L>=2^L/[(L/2+1)(L+1)] 给
\[
\Pr(J>v|K=k)
\le (L+1)^3e^{-8v^2/L},\qquad v\ge0.
\tag{C18.13}
\]
推导：m_kj<=2^k exp(-2j²/k)，m_(L-k)j<=2^(L-k) exp(-2j²/(L-k))，且 1/k+1/(L-k)>=4/L；把每个 j>v 项以 exp(-8v²/L) 上界，再以 L/2+1 上界项数，得到至多 (L+1)^3。k=0,L 时 J=0，亦满足。

取
\[
u_L=\sqrt{\frac L2\ln[2(L+1)^2]},\qquad
v_L=\sqrt{\frac L8\ln[2(L+1)^5]},
\]
\[
M_L(r)=\min\{L,\ 2\lceil(rL+u_L+2v_L)/2\rceil\}.
\tag{C18.14}
\]
Chernoff–Hoeffding 给 Pr(K>rL+u_L)<=1/[2(L+1)^2]，C18.13 给 Pr(J>v_L)<=1/[2(L+1)^2]。因此
\[
\Pr(K+2J>M_L(r))\le (L+1)^{-2},
\]
\[
\boxed{a_L(p)\le a_{M_L(r)}(q)+\frac L{(L+1)^2}.}
\tag{C18.15}
\]
使用了 a_m 随偶数 m 单调、a_m>=0、a_m<=L。若 M_L=L，本式仍正确但不提供长度压缩。

在目标 0<=q<=p<1/4 中 r>2/3，故典型长度仍大于 2L/3。这个 reduction 本身不能用趋零噪声缓冲将 2n 变成 n，也不证明有效 G 尾。取 L->∞ 得 R(p)<=rR(q) 是此结构的一个较粗极限推论；它不是 tight rate。

## C18.9 完整融合：半边集体 twirl 的固定参考成本

令原 parent 长度 L=2n，其中 n 可为奇数。完整 parent singlet 的分解为
\[
A_{2n}\simeq\bigoplus_j M_{n,j}\otimes M_{n,j},
\]
物理 carrier 是每个 j 的唯一 singlet。选择输入最大点及最小纯化 R，dim R<=d_(2n)。实际 iid 噪声对全部物理置换协变，故可选择一个物理置换使半边 spin>J 的质量不超过
\[
\beta_{n,J}=\frac{\sum_{j>J}m_{n,j}^2}{\mathrm{Cat}_n}
\le2(n+1)^3e^{-4(J+1)^2/n}.
\tag{C18.16}
\]
存在性由 S_(2n) 不可约表示的轨道平均给出。没有把置换混合当作免费操作。

对第一半边集体 SU(2) twirl，记条件期望 E_n，
\[
K_n=\sum_j(2j+1)^2=\binom{n+3}{3}.
\]
对任意量子参考 R 和任意 rho_RB，
\[
\rho_{RB}\preceq K_n(\mathrm{id}_R\otimes\mathbb E_n)(\rho_{RB}).
\tag{C18.17}
\]
证明：写 rho=XX* 并按 j 分解 X 的行块。加权 Cauchy 给 rho<=(Σ_jd_j²) directsum_j rho_jj/d_j²。每个 carrier depolarization 满足 rho_jj<=d_j I_(Hj) tensor Tr_Hj rho_jj=d_j²E_j(rho_jj)，故得 C18.17。对数算子单调性给 D(rho||E rho)<=log K_n。条件期望下 D(rho||E rho)=S(E rho)-S(rho)，所以
\[
I(R:B)_\rho-I(R:B)_{\mathbb E\rho}
=\Delta S(RB)-\Delta S(B)
\le\log K_n.
\]
Bob 边缘的 twirl 熵增非负。固定 S(R) 得 J_R 损失至多 2log K_n。

由于噪声协变，Bob twirl 可移到输入。完整输入的 j,j' 相干被杀掉，而每个 j carrier singlet 变为 π_j tensor π_j，与 R 和完整双重数状态精确解耦。此处保留全部 R/M 相干。

## C18.10 无 8J 罚项的完整 shifted fusion

对 C18.9 的 twirled 状态在输入读出 j 并虚拟交给 Bob。C18.4 给 J(flag)<=Σ_jp_j J_j，没有额外 H(j) 正罚项。对 j<=J，分别新增 2j spins 将两边 carrier 完成为 singlets。固定参考下额外 Bob 输出不降低 J，由 C18.3 得 J_j<=b_(n+2j)(p)<=b_(n+2J)(p)。

对 j>J，直接用 J_j=2I(R:B)_j−3S(R)_j<=S(R)_j<=log dimR<=2n，避免按完成后更大的物理长度估计。因 b>=0，低分支平均可由其统一上界替代。因此
\[
\boxed{
a_{2n}(p)\le b_{n+2J}(p)+2\log\binom{n+3}{3}+2n\beta_{n,J}.}
\tag{C18.18}
\]
取 J_n 为对应半整数格点中最小满足 beta<=1/(n+1)^2 的值，m(L)=n+2J_n 为偶数。对所有偶数 L>=8192，令 phi(L)=sqrt(L log2(L+1))。C18.16 的指数上界给
\[
J_n\le\sqrt{\frac n4\ln[2(n+1)^5]}+1\le\frac34\phi(L).
\tag{C18.19}
\]
最后一步使用 n=L/2、ln2<0.7 和 phi(L)>=40：平方根系数<sqrt(0.525)<0.725，剩余1<=0.025phi。

所以
\[
\frac L2\le m(L)\le\frac L2+\frac32\phi(L)<\frac35L.
\tag{C18.20}
\]
又 log2(L+1)/L<1/400，log2(L+1)<=phi(L)/20，且 n+3<=L+1，故
\[
F_L:=2\log\binom{n+3}{3}+L\beta_{n,J_n}
\le6\log(L+1)+\frac L{(n+1)^2}\le\frac7{20}\phi(L).
\]
这里 L/(n+1)^2<=1/2<=phi/20。由 a_m/m<=1，2m−L=4J<=3phi，得到保守的统一归一化式
\[
\boxed{
\frac{a_L(p)}L\le\frac{a_{m(L)}(p)}{m(L)}
+4\sqrt{\frac{\log_2(L+1)}L}+\frac{G_{m(L)}(p)}L.
}
\tag{C18.21}
\]
原 Round16 技术常数15变为4；实际下降比例从3/4改为3/5。改进来自固定参考的严格信用，不是最终容量上界的新纪录。

## C18.11 新的完整融合尾 [条件性容量认证]

给偶数 N>=4096，沿真实 m(L) 下降至 terminal r∈[N,2N]。每个非 terminal parent>2N，孩子介于 parent/2 与3parent/5。令
\[
\gamma=5/3,\quad x=2N,\quad A=\log_2(x+1),\quad
R_N(p)=\max_{N\le r\le2N,\ r\ even}\frac{a_r(p)}r.
\]
对递减函数 f(L)=sqrt(log2(L+1)/L)，反向路径满足 L_i>=x gamma^i。与积分比较给
\[
\boxed{E_{\rm fus}^{(18)}(N)
=4\sqrt{A/x}\left[1+\frac2{\ln\gamma}
\left(1+\frac1{\ln(x+1)}\right)\right].}
\tag{C18.22}
\]
推导与以前相同但常数、实际下降比均更新：Σ_i f(x gamma^i)<=f(x)+(ln gamma)^(-1)∫_x^∞ f(t)dt/t，置 t=xe^u，log2(t+1)<=A+u/ln2，平方根凹性给积分<=x^(-1/2)[2sqrt A+2/(ln2 sqrt A)]；再用 ln2 A=ln(x+1)。

若独立证明 G_m<=C_G m^(1-zeta)，0<zeta<=1，m>=明确n0，则对 N>=max(4096,n0)，
\[
R_N(p)\le R(p)\le R_N(p)+E_{\rm fus}^{(18)}(N)
+\frac{C_G(2N)^{-\zeta}}{1-(3/5)^\zeta}.
\tag{C18.23 CONDITIONAL}
\]
未知 G 界没有被当作已证。

## C18.12 直接分配多尺度噪声缓冲 [新的条件性桥梁]

以 x=h4(p)，写 a_n(x)=a_n(p(x))，b 同理。设在较大紧区间 J 上，已独立证明
\[
b_m(x)\le2a_m(x-\delta)+r(m,\delta),
\quad0<\delta\le\delta_0,
\tag{C18.24 OPEN PHYSICAL HYPOTHESIS}
\]
以及显式 r(m,delta)<=C m^(1-alpha)delta^(-beta)，其中0<alpha<=1、beta>=0，m>=n0。alpha>1 时可弱化为alpha=1处理。

在每个真实融合父长度 L_i 及孩子 m_i=m(L_i)，使用 C18.18 并在该层给予 delta_i。C18.21 的同一推导给
\[
\frac{a_{L_i}(x_i)}{L_i}
\le\frac{a_{m_i}(x_i-\delta_i)}{m_i}
+4f(L_i)+C L_i^{-\alpha}\delta_i^{-\beta}.
\tag{C18.25}
\]
因为 m_i<=L_i 且1−alpha>=0。选择 Σ_i delta_i=eta<=delta0，且整个[x−eta,x]⊆J，所有中间噪声合法。

对有限路径，记 w_i=L_i^(-alpha)。若beta>0，Hölder 或 Lagrange 乘子给精确最优分配
\[
\delta_i=\eta\frac{w_i^{1/(\beta+1)}}{\sum_jw_j^{1/(\beta+1)}},\qquad
\min_{\sum\delta_i=\eta}\sum_iw_i\delta_i^{-\beta}
=\eta^{-\beta}\left(\sum_iw_i^{1/(\beta+1)}\right)^{\beta+1}.
\tag{C18.26}
\]
各delta_i<=eta，因此满足单层合法范围。beta=0时成本不依赖分配，右式仍等于Σ_iw_i。

反向长度几何界推出
\[
\sum_i L_i^{-\alpha/(\beta+1)}
\le\frac{(2N)^{-\alpha/(\beta+1)}}
{1-(3/5)^{\alpha/(\beta+1)}}.
\]
沿路径累计再用继承的操作极限，得到
\[
\boxed{R(p(x))\le R_N(p(x-\eta))+E_{\rm fus}^{(18)}(N)
+\frac{C\eta^{-\beta}(2N)^{-\alpha}}
{[1-(3/5)^{\alpha/(\beta+1)}]^{\beta+1}}.}
\tag{C18.27 CONDITIONAL}
\]
下界仍为 R_N(p(x))<=R(p(x))。没有先把缓冲界转换为逐点 G，也没有给每层付一个固定噪声缓冲导致总噪声漂移发散。

若 r 还含 C0 log2(m+1)，可按同样路径额外支付
\[
E_{\log}(N)\le C_0\left[\frac{\log_2(2N+1)}{2N}
+\frac{\log_2(2N+1)+1/\ln2}{2N\ln(5/3)}\right].
\tag{C18.28}
\]
这是对g(t)=log2(t+1)/t积分并用log(t+1)<=log(x+1)+ln(t/x)所得保守显式上界。

## C18.13 从缓冲终点回到同一物理噪声

已有连续性 0<=a_n(x−eta)−a_n(x)<=2n eta，因此R_N同样满足差<=2eta。C18.27给同噪声区间
\[
R_N(p(x))\le R(p(x))\le R_N(p(x))+2\eta+E_{\rm fus}^{(18)}(N)
+C_*(\alpha,\beta)\eta^{-\beta}(2N)^{-\alpha}+E_{\log}(N),
\tag{C18.29 CONDITIONAL}
\]
其中C_*=C/[1−(3/5)^(alpha/(beta+1))]^(beta+1)。beta>0时无约束最优eta=(beta C_*/2)^(1/(beta+1))(2N)^(-alpha/(beta+1))，若需则取合法上限截断。beta=0时可eta下降到0。所有阈值还须包含已证明物理缓冲界的n0；本文件没有给出它。

## C18.14 结构结论和仍缺失的物理桥梁

本轮得到了实际噪声参数与完整 singlet 长度间的精确随机 reduction，以及改善的完整融合。前者保留全部高阶重数和一个公共输入，不靠CV正则性；后者通过不扩大参考而严格移除不必要的 carrier 完成罚项。固定参考凸性中可见明确的非负信息信用。

这些结构没有将两份联合优化自动拆成两个单块最优值。目标区间 r>2/3 也说明纯稀释长度压缩不能单独完成一次二分。剩余物理命题仍是有限近最优性如何支付内部条件相关与外部局部重优化之间的比较。C18.24 的有效 r、实际正部面积预算及最终 tight rate 均 OPEN。

## C18.15 精确保留噪声稀释的非负信息信用

以下是 C18.6–12 的展开，不以重新命名信用宣称已证有效界。保持同一个输入纯化 R。令 S 为保留子集，J 为读出的 retained spin，Z 为完成态的一组纯分解标签。记 B 为全原 Bob，B_old 为保留旧 spins 的 N_q 输出，B_new 为 singlet 完成所增加的 Bob 输出。replacement 输出在条件 S 下独立，故可忽略。

精确逐层关系为
\[
\begin{aligned}
t_{L,p}(\tau)
={}&\sum_{S,j,z}w_Sp_{j|S}q_{z|Sj}
       t_{k+2j,q}(\rho^{Sjz})-\mathcal C,\\
\mathcal C
={}&2I(R:S|B)
+\sum_Sw_S\{I(R:J)_{\zeta^S}+2I(R:J|B_{old})_{\zeta^S}\}\\
&+2\sum_{S,j}w_Sp_{j|S}I(R:B_{new}|B_{old})_{\widetilde\zeta^{Sj}}\\
&+\sum_{S,j}w_Sp_{j|S}
 \{I(R:Z)_{\widehat\zeta^{Sj}}+2I(Z:R|B_{old}B_{new})_{\widehat\zeta^{Sj}}\}.
\end{aligned}
\tag{C18.30}
\]
这里 zeta^S 是固定 S 后带 spin 旗标的旧输出态，tilde-zeta^(Sj) 是固定 S,j 后完成 carrier 的输出态，hat-zeta^(Sj) 再保留纯分解标签 Z；每个均为对应正规化态。第一行分解标签 Z 的支撑全在合法 A_(k+2j)。每项均非负；它们分别来自虚拟噪声旗标、spin 旗标、额外 Bob 输出及凸分解。进一步以 a_(k+2j) 代替纯分支得分时，还应加上非负缺口 a_(k+2j)−t_(k+2j)(rho^(Sjz))。

实际混合 Stinespring 的环境在测量 S 后包含丢弃的输入 A_(S^c)，所以由真实互补 DPI，
\[
\boxed{\sum_Sw_S I(R:A_{S^c})_{\psi}\le\ell_{L,p}(\tau).}
\tag{C18.31}
\]
这里 S 独立 R。证明：取每站点 N_p=rN_q+(1-r)R 的相干 Stinespring，读出其分支 S；replacement 分支的环境保留原输入，并包含制备 I/2 所需的 purifier。测量 S 并丢弃其余环境是实际环境上的 CPTP 后处理。R:S 的 MI 为0，因此环境 MI 至少等于条件平均的 I(R:A_(S^c))。

本式说明近最优保护同时蕴含随机丢弃子集的量子鲁棒性。它仍依赖 ell 的实际有限值，不能将未知速度的 ell=o(L) 当作本轮需要的有效尾。

## C18.16 两个原始 singlet 块的 thinning 保留联合优化

对偶数 n,m 定义
\[
b_{n,m}(p)=\max_{\tau\in\mathcal S(A_n\otimes A_m)}
 t_{K_{n,p}\otimes K_{m,p}}(\tau),\qquad b_n=b_{n,n}.
\]
将 C18.4–7 的稀释分别用于两块，并保留原始跨块 R/重数相干。原输入对 SU(2)×SU(2) 精确不变，故每个保留对 (S1,S2) 的 carrier 部分分别为 pi_j1 tensor pi_j2。两块各自完成 carrier 后，任意扩张凸性给合法 b_(k1+2j1,k2+2j2)。对子集的独立平均使用 S_n×S_n 不可约性，概率核精确因子化。因此
\[
\boxed{b_n(p)\le
\mathbb E\, b_{K_1+2J_1,K_2+2J_2}(q)
\le\mathbb E\, b_{\max(K_1+2J_1,K_2+2J_2)}(q),}
\tag{C18.32}
\]
两份 (K_i,J_i) 独立且各服从 C18.12 的 n 块核。第二步只把较小的输入块以纯 singlet 填到较大长度，保持得分。即使原 tau 跨块纠缠，平均概率核仍因子化；量子条件态并未因子化。

因此实际 noise thinning 并不消除联合优化。目标 r>2/3 使得典型两个新块仍各有约 rn spins；C18.32 不能直接替换成 2a_n(q)。

## C18.17 固定保留数目的替换壳层与 Pauli 壳层

固定 0<=k<=L，定义实际 CPTP 信道
\[
\mathcal D_{L,k}^{q}
=\binom Lk^{-1}\sum_{|S|=k}
 \mathcal N_q^{\otimes S}\otimes\mathcal R^{\otimes S^c}.
\tag{C18.33}
\]
完全重复 C18.5–7，但没有 Bernoulli 保留数波动，得到
\[
\boxed{
\max_{\tau\in\mathcal S(A_L)}t(\tau,\mathcal D_{L,k}^{q})
\le\sum_j\frac{m_{k,j}m_{L-k,j}}{d_L}a_{k+2j}(q).}
\tag{C18.34}
\]
右端 k+2j 为偶数。对全输入固定 q，它是一个实际 canonical/subset-microcanonical 接口。

令 F_(L,w) 为均匀 weight-w 非恒等 Pauli 误差信道。D_(L,k)^q 的非恒等 Pauli 总数分布为
\[
W\overset{d}=\mathrm{Bin}(k,q)+\mathrm{Bin}(L-k,3/4),
\tag{C18.35}
\]
两项独立。给定 W=w，support 和非恒等 Pauli 颜色都均匀：这是 uniform subset 平均的 S_L 对称及各站点 Pauli 颜色均匀性。因此 D 是 F_(L,w) 的正概率混合。它与“固定非恒等 Pauli 数”的壳层不同，不用带符号逆变换冒充 CPTP 关系。

## C18.18 共用 Pauli 壳层的概率律比较 [使用主控已推导的有限 Lipschitz 接口]

主控壳层定理给固定输入、完整参考上的
\[
|t_w-t_{w+1}|\le2\log_2(3L).
\tag{C18.36 INHERITED ROOT INTERFACE}
\]
它通过相邻壳层的一个实际单 Pauli 耦合及相同旗标信用证明，详细原始推导在主控文件。这里仅给本分支所需的混合律推论。

对任意 count law mu,nu，记 K_mu=Σ_wmu_wF_w。精确旗标公式为
\[
t_\mu=\sum_w\mu_wt_w-c_\mu,\qquad
c_\mu=2I(R:W|B)\in[0,2\log_2(L+1)].
\]
两项 c_mu,c_nu 位于同一区间，故不是分别相加两个上界。最优传输耦合与 C18.36 给
\[
\boxed{|t_\mu-t_\nu|
\le2\log_2(3L)\,W_1(\mu,\nu)+2\log_2(L+1).}
\tag{C18.37}
\]
量词覆盖同一个固定输入及其完整参考；在相同合法输入域最大化仍成立。

现在 k 取距离 rL 最近的整数，r=lambda_p/lambda_q，令 W 服从 C18.35。其均值与 Lp 的差不超过3/8，方差为 kq(1−q)+(L−k)3/16。对 canonical count V~Bin(L,p)，独立耦合已给
\[
W_1(V,W)\le\sqrt{Lp(1-p)}
+\sqrt{kq(1-q)+(L-k)3/16}+3/8.
\]
因此 actual N_p^L 与 fixed-retention D_(L,k)^q 在原目标上的全输入统一误差不超过
\[
\boxed{E_{L,p,q}^{ret}
=2\log_2(3L)\left[\sqrt{Lp(1-p)}
+\sqrt{kq(1-q)+(L-k)3/16}+3/8\right]
+2\log_2(L+1).}
\tag{C18.38}
\]
结合 C18.34 得 deterministic retained-count 的有效长度比较。其归一化误差 O(log L/sqrt L) 可沿几何尺度求和。它消除了 retained count 和 Pauli count 互换时的模糊近似，但尚未把联合量子重数优化分成两个局部最优值。

## C18.19 thinning-completion 核自身不是半群

令 T_r(L,M) 为 C18.12 的随机长度核。在 L=2，T_r(2,2)=2r−r²，T_r(2,0)=(1−r)²。因此 r=s=1/2 时
\[
(T_rT_s)(2,2)-T_{rs}(2,2)=\frac18>0.
\tag{C18.39}
\]
物理 N_p 的半群性质不能强加到“先丢弃、再 singlet 完成”的长度核上。C18.12/C18.32 是严格 converse reduction，不是声称长度分布按自治物理噪声半群演化。

## C18.20 任意物理输入到完整 singlet 的显式有限比较

本节补强此前沿用的 singlet 极限基础，不将已知量子编码定理或操作归约计为新结果。定义 unrestricted physical score
\[
u_n(p)=\max_{\rho\in\mathcal S((\mathbb C^2)^{\otimes n})}
 t(\rho,\mathcal N_p^{\otimes n}).
\]
这里 n 可为任意正整数。取最大点和最小纯化 R，dimR<=2^n。令 Q_>J 为 n-spin 总自旋大于J 的投影。对全部局部 Pauli word 的共轭平均是完全混合，因此
\[
4^{-n}\sum_P\operatorname{Tr}(Q_{>J}P\rho P^*)
=\beta^{th}_{n,J}
:=2^{-n}\sum_{j>J}(2j+1)m_{n,j}.
\tag{C18.40}
\]
至少有一个 P 的 tail 不超过 beta。实际 iid 退极化信道对每个局部 Pauli 协变，故选择这个单一 P 保持原得分，不混合整个 orbit。

再对全体 n spins 作一个集体 SU(2) twirl。C18.17 的完整参考成本仍为2logK_n，K_n=binom(n+3,3)。输入变为 directsum_jp_j pi_j tensor omega_RMj。读出j旗标后，低j用C18.10完成到合法 A_(n+2j) 并填充到A_(n+2J)；高j固定参考得分<=logdimR<=n。故
\[
\boxed{u_n(p)\le a_{n+2J}(p)+2\log_2\binom{n+3}{3}
+n\beta^{th}_{n,J}.}
\tag{C18.41}
\]
反向显然 a_m<=u_m。所有输入/参考/完整互补均保留；唯一增加的是实际有噪声的 carrier 完成 spins。

由 m_nj<=2^n exp(−2j²/n)、d_j<=n+1 和项数<=n+1，
\[
\beta^{th}_{n,J}\le(n+1)^2e^{-2(J+1)^2/n}.
\]
令 J_n^th 为对应半整数格点上最小满足 beta^th<=1/(n+1)^2 的值。则
\[
J_n^{th}\le\min\{n/2,\sqrt{2n\ln(n+1)}+1\}.
\tag{C18.42}
\]
因此 C18.41 的物理长度增加为O(sqrt(nlogn))，加性得分成本O(logn)，完全显式。

这独立证明 unrestricted score 与完整 singlet score 的渐近 sup rate 相同：任何 u_n 接近的 rate 可转为长度 n+o(n) 的 singlet score，反向由输入包含关系。将该 score rate 识别为量子容量仍使用已知编码定理：每个 t<=Ic<=nQ，且可靠量子码的平坦逻辑输入具有S≈nQ、参考泄漏o(n)，故t≈nQ。本节没有给出未知 Q 的有效收敛速度。

## C18.21 可删除一对 spins 的精确物理 instrument

本节给出真正的 n 到 n−2 reduction。它只使用完整 singlet、实际物理置换和 iid 信道；不枚举码，也不假定输入谱平坦。所有偶数 n>=2 及全部 0<=p<=1 有效。记 U_ij 为物理 sites i,j 的 SWAP 在 A_n 上的表示，
\[
P_{ij}=\frac{I-U_{ij}}2,\qquad
c_n=\frac{n(n+2)}8,\qquad M_n=\binom n2.
\]
P_ij 投影到物理 pair ij 为 singlet 的子空间。在完整 A_n 中，该子空间恰为一个固定 pair singlet tensor 剩余 n−2 spins 的完整 A_(n−2)。设 S_i=sigma_i/2，总自旋 J=sum_i S_i，则
\[
J^2=\frac{3n}4I+\sum_{i<j}(U_{ij}-I/2),\qquad
\sum_{i<j}U_{ij}=\frac{n(n-4)}4I\quad\text{on }A_n.
\]
第二式因为完整 A_n 上 J=0。因此
\[
\sum_{i<j}P_{ij}=c_nI.
\tag{C18.43}
\]
Kraus P_ij/sqrt(c_n) 构成 A_n 上 trace-preserving instrument。非选择性信道具有一个特别重要的第二种精确表达：
\[
\begin{aligned}
\mathcal E_n(\rho)
&=c_n^{-1}\sum_{i<j}P_{ij}\rho P_{ij}\\
&=\frac3{n+2}\rho+\frac{2}{n(n+2)}\sum_{i<j}U_{ij}\rho U_{ij}^*.
\end{aligned}
\tag{C18.44}
\]
证明：展开 P rho P 的四项，并把 sum U 的标量值分别代入左右交叉项；恒等项系数为 (M_n−n(n−4)/2)/(4c_n)=3/(n+2)，每个共轭项系数为1/(4c_n)=2/[n(n+2)]。系数非负且总和1。所以同一个实际 instrument，在不读出结果时，是一个物理置换的凸混合。

令 W 是这个混合的标签，包括一次恒等和 M_n 个 SWAP。其熵是
\[
H_n:=H(W)=h_2\!\left(\frac3{n+2}\right)
+\frac{n-1}{n+2}\log_2M_n
\le\log_2(M_n+1).
\tag{C18.45}
\]
n=2 时所有置换在 A_2 上作用相同，可以直接用实际熵成本0；统一取 C18.45 仍是合法上界。

## C18.22 全输入的相邻物理长度得分界与精确信用

保持同一个任意参考 R。对任意支撑于 R tensor A_n 的 omega_RA，先用 C18.44 的独立随机置换 W，再通过实际 N_p^n。iid 信道精确置换协变，每个 W 分支的固定参考 J 与原 J 相等，且 W 独立 R。因此若 B 是非选择性输出，
\[
\mathfrak J_R(K_{n,p}\omega)
=\mathfrak J_R(K_{n,p}\mathcal E_n\omega)
+2I(R:W|B).
\tag{C18.46}
\]
另一方面，以 Z=ij 表示 C18.43 的 pair-projector instrument 结果。两种实现不读旗标时输出相同。C18.4 给精确等式
\[
\boxed{\mathfrak J_R(K_{n,p}\omega)
=\sum_zp_z\mathfrak J_{R_z}(\Omega^z_{RB})
+2I(R:W|B)-I(R:Z)-2I(R:Z|B).}
\tag{C18.47}
\]
两个 CMI 中 W 和 Z 属于不同的扩张态，各自都以相同的非选择性 RB 为边缘；没有把它们未经定义地放进一个共同状态。

每个 Z=ij 分支的输入都精确因子化为固定纯 pair singlet tensor 任意扩张 omega^(ij)_(R,A_(n−2))。通过 N_p 后，pair 的输出仍独立于 R 和剩余 Bob，所以其移除不改变分支 J。由 C18.3，每个分支 J<=a_(n−2)(p)。若原 omega_RA 纯，分支 R,A_(n−2) 也纯，其 J 本身就是合法残余输入的原得分。用 I(R:W|B)<=H_n 和其余负项非负，最大化得
\[
\boxed{0\le a_n(p)-a_{n-2}(p)\le2H_n
\le2\log_2\!\left[\binom n2+1\right].}
\tag{C18.48}
\]
下界来自追加纯 pair singlet。全部量词覆盖高秩、跨 sites 相干及完整参考。读出 Z 只用于 converse；不声称协议免费知道 Z。

同一 instrument 只作用于两个原始 singlet 块中的第一块，第二块保留任意量子相关。对 C18.32 的异长度 b_(n,m)，完全相同的推导给
\[
0\le b_{n,m}(p)-b_{n-2,m}(p)\le2H_n.
\]
继而分别删除两块的一对 spins，得到
\[
\boxed{0\le b_n(p)-b_{n-2}(p)\le4H_n,\qquad
|\mathcal G_n(p)-\mathcal G_{n-2}(p)|\le4H_n.}
\tag{C18.49}
\]
第二式使用 0<=Delta b<=4H_n 和 0<=Delta a<=2H_n，并非假定 G 单调。这是实际长度剖面的有限正则性，不是 G_n 的次线性有效上界。

## C18.23 移除完整融合的长度偏移

设 n 为偶数，J_n 为 C18.10 中 beta_(n,J_n)<=1/(n+1)^2 的最小合法 spin 截断。将 C18.49 沿真实合法长度 n,n+2,...,n+2J_n 求和，式 C18.18 的完整融合变为
\[
\boxed{a_{2n}(p)\le b_n(p)+D_n,\qquad
D_n=4\sum_{h=1}^{J_n}H_{n+2h}
+2\log_2\binom{n+3}3+2n\beta_{n,J_n}.}
\tag{C18.50}
\]
这是 same-length comparison；所有完整父 singlet 与原始双 singlet 输入域仍区分。由 J_n<=n/2 和 H_s<=log[binom(s,2)+1]<=2log(s+1)，
\[
D_n\le8J_n\log_2(2n+1)
+2\log_2\binom{n+3}3+\frac{2n}{(n+1)^2}.
\]
对所有偶数 n>=2，一个较松但方便的全长界是
\[
\boxed{\frac{D_n}{2n}\le
24\frac{[\log_2(n+1)]^{3/2}}{\sqrt n}.}
\tag{C18.51}
\]
常数核对：C18.19 的尾给 J_n<=sqrt[(n/4)ln(2(n+1)^5)]+1<=2sqrt[n log2(n+1)]。用 log2(2n+1)<=2log2(n+1)、log2 binom(n+3,3)<=6log2(n+1)，三个归一化项分别<=16、6、1 倍的右端基础函数，总数23<24。n=2 时即使显式尾估计截断超过 n/2，实际最小 J_n<=n/2，所用上界仍成立。

若完整父长度2n 的 n 是奇数，不能写 b_n。令 j_min=1/2，nu=n+1 为最小合法偶数，则精确替代为 b_nu，长度求和有 J_n−1/2 项：
\[
a_{2n}(p)\le b_{n+1}(p)
+4\sum_{h=1}^{J_n-1/2}H_{n+1+2h}
+2\log_2\binom{n+3}3+2n\beta_{n,J_n}.
\tag{C18.52}
\]
因此新的删除定理能完全消去大 O(sqrt(n log n)) 的融合长度偏移；其代价是把原较好的 O(sqrt(log n/n)) 几何误差，换成同样可求和但更大的 O(log^(3/2)(n)/sqrt n) 得分误差。需要最小数值余项时仍可用 C18.11–14 的原 shifted 路线。

## C18.24 真正 dyadic 的条件尾公式

对任意偶数 N>=2，以 n=2^jN 反复应用 C18.50，不再需要半整数 shifted path。记 R=lim a_n/n（已知但无有效收敛模数），有
\[
\frac{a_N(p)}N\le R(p)\le\frac{a_N(p)}N
+\sum_{j=0}^{\infty}
\frac{\mathcal G_{2^jN}(p)+D_{2^jN}}{2^{j+1}N}.
\tag{C18.53}
\]
这里的 G 级数定性上已经有限，不能说其可求和性本身未知：合法 A_n tensor A_n 嵌入完整 A_(2n)，故 a_(2n)>=b_n>=2a_n。写 f_n=a_(2n)−b_n∈[0,D_n]，精确望远镜恒等式是 R−a_N/N=sum_j[G_(2^jN)+f_(2^jN)]/(2^(j+1)N)。各项非负，总和<=1。缺少的是对 N 有显式趋零速度的 G 尾估计。若另外独立证明 G_m<=C_G m^(1−zeta)，0<zeta<=1，对所有 m>=N 成立，则令 A=log2(N+1)、rho=2^(−1/2)，得到有效条件尾
\[
\boxed{R(p)\le\frac{a_N(p)}N+
\frac{C_G N^{-\zeta}}{2(1-2^{-\zeta})}+E_{del}(N),}
\]
\[
E_{del}(N)=\frac{24A^{3/2}}{\sqrt N}
\left[\frac1{1-\rho}
+\frac{2\rho}{A(1-\rho)^2}
+\frac{\rho(1+\rho)}{A^2(1-\rho)^3}\right].
\tag{C18.54}
\]
证明：log2(2^jN+1)<=A+j，且 (A+j)^(3/2)<=A^(3/2)(1+j/A)^2；几何级数的一、二阶矩正好给上式。C_G 项由几何级数直接计算。这里的新结论是一个已完成的有限删除/融合接口；G 假设仍未证明。

## C18.25 任意物理输入与同长度完整 singlet 的有限误差

对偶数 n，C18.41 的 J_n^th 为整数，因此使用 C18.48 逐对移除完成 spins，得到
\[
\boxed{0\le u_n(p)-a_n(p)\le
2\sum_{h=1}^{J_n^{th}}H_{n+2h}
+2\log_2\binom{n+3}3+n\beta^{th}_{n,J_n^{th}}.}
\tag{C18.55}
\]
J_n^th<=min[n/2,sqrt(2n ln(n+1))+1]<=2sqrt[n log2(n+1)] 对偶数 n>=2 成立。与 C18.51 同样的初等估计给方便的统一界
\[
\boxed{0\le u_n(p)-a_n(p)\le
32\sqrt n\,[\log_2(n+1)]^{3/2}.}
\tag{C18.56}
\]
具体地，长度求和项<=16sqrt(n)log^(3/2)(n+1)，twirl 项<=12log2(n+1)，尾项<=n/(n+1)^2；后两项分别不超过12和1倍同一基础函数。奇数 n 则以 nu=n+1 为合法 singlet 比较长度，并使用 J_n^th−1/2 个删除步骤。完整参考一直不变，且最终比较态由合法 input instrument 与实际 noisy completion 产生。

此式在所有噪声参数上统一地控制 unrestricted score 与完整 singlet score 的有限长度差；它不调用未知 Q 或近最优泄漏=o(n)。它消除了输入域变化所致的一个技术障碍，仍不能控制同一域中两份联合优化相对于分别局部优化的增益。

## C18.26 为什么相邻长度正则性还不能证明有效 G 尾

这是对上述有限接口的明确逻辑限制，不是实际退极化信道的反例。取任意非减序列 r_i∈[0,1/2]，r_1=r_2=0，定义抽象偶数长度分数
\[
A_{2m}=2\sum_{i=1}^m r_i,\qquad
B_{2m}=A_{4m},\qquad G^{abs}_{2m}=B_{2m}-2A_{2m}.
\tag{C18.57}
\]
A 对长度超可加，0<=A_n<=log2(dim A_n)，B_n>=2A_n；邻长增量满足 Delta A<=1、Delta B<=2，远小于本节删除上界。完整融合 A_(2n)<=B_n 在这里甚至取等号。由于 r_i 有极限，G_abs_n/n->0。但对任意足够大的整数 M，选择 r_i=0(i<=M)、r_i=c(i>M)，0<c<=1/2，则
\[
G^{abs}_{2M}/(2M)=c.
\tag{C18.58}
\]
故仅凭这些有限正则性、超可加性、完整融合与定性极限，不存在一个与实际物理进一步约束无关的趋零通用尾。需要新的实际加权量子条件信息估计；不能把删除余项的显式可求和尾误认成 G 的有效趋零尾。G 的定性 dyadic 可求和性本来就由非负望远镜等式保证。

## C18.27 固定参考混态扩张使常数成本的物理删除成为可能

C18.48 的 O(log n) 增量还可用另一条实际机制强化为常数。取任意偶数 n>=2 的最优完整 singlet 输入与其原始纯化 R。固定物理 pair C，记 D 为其余 n−2 sites；实际 Bob 输出分别为 B_C、B_D。固定参考链式法则精确给
\[
t_{n,p}(\tau)=\mathfrak J_R(R:B_D)
+2I(R:B_C|B_D)\le\mathfrak J_R(R:B_D)+8.
\tag{C18.59}
\]
因为 dim B_C=4，CMI<=2log2(dim B_C)=4。此时只是丢弃 Bob 的两个实际输出；其余输入为 omega_RD=Tr_C psi，保留同一个 R，不能把它当成 Tr_C tau 的完整纯化。

omega_RD 精确 SU(2) 不变，且只含 spin j=0,1。这是原完整 singlet 要求 D 和 C 的 spin 匹配，而 C 只有 singlet/triplet 两种。读取已经块对角的 j 作为虚拟旗标，C18.4 的 Holevo 与 CMI 信用均非负。j=0 分支已经是 A_(n−2) 的任意参考扩张；j=1 分支增加两个实际 noisy spins 完成 carrier，成为 A_n 的任意参考扩张。C18.3/C18.10 因而给
\[
\mathfrak J_R(R:B_D)\le
p_{0|C}a_{n-2}(p)+(1-p_{0|C})a_n(p).
\tag{C18.60}
\]
第二项合法地允许完全不同的外部重优化输入；它只在本节用来吸收同长度最优值，没有将一个实际量子条件态偷换为原边缘。

平均所有 M_n 个 pair，C18.43 给一个与输入无关的严格正成功概率
\[
\pi_n=\frac1{M_n}\sum_Cp_{0|C}
=\frac{n+2}{4(n-1)}.
\]
C18.59–60 的左端对每个 C 均为 a_n，故
\[
a_n\le\pi_n a_{n-2}+(1-\pi_n)a_n+8.
\]
自项可合法移到左边，因为 pi_n>0，得到
\[
\boxed{0\le a_n(p)-a_{n-2}(p)
\le\frac8{\pi_n}=\frac{32(n-1)}{n+2}\le32.}
\tag{C18.61}
\]
这是一条全输入、全有限 n、噪声参数一致的实际物理估计，不用未知 Q、不用泄漏=o(n)、不依赖输入谱、也没有增加 R。

对 b_(n,m) 的最优输入，第二原始 singlet 块和全部跨块相关保持在同一状态中。在第一块丢弃 pair，j=0、j=1 分支分别给 b_(n−2,m)、b_(n,m)，其余步骤相同。分别作用两块后，将 C18.48–49 与新常数界取小，记
\[
\gamma_n=\min\left\{2H_n,\frac{32(n-1)}{n+2}\right\},
\]
\[
\boxed{0\le a_n-a_{n-2}\le\gamma_n,\quad
0\le b_{n,m}-b_{n-2,m}\le\gamma_n,\quad
0\le b_n-b_{n-2}\le2\gamma_n,\quad
|G_n-G_{n-2}|\le2\gamma_n.}
\tag{C18.62}
\]
关键结构是：被动丢弃 pair 后不一定得到合法 singlet，但失败的 triplet 分支只需回到同一个原长度；输入无关的成功权重把这个自比较严格闭合。这和直接穷举所有码的组织方式不同。

## C18.28 常数删除给出的最终完整融合与域比较接口

用 C18.62 替换 C18.50 的删除成本，完整融合的首选有限公式为
\[
\boxed{\begin{aligned}
a_{2n}(p)&\le b_n(p)+\widehat D_n,\\
\widehat D_n&=2\sum_{h=1}^{J_n}\gamma_{n+2h}
+2\log_2\binom{n+3}3+2n\beta_{n,J_n}\\
&\le64J_n+2\log_2\binom{n+3}3+\frac{2n}{(n+1)^2}.
\end{aligned}}
\tag{C18.63}
\]
n 为偶数；奇数半长使用 C18.52 中的合法 nu=n+1，删除成本相应为2 sum_(h=1)^(J_n−1/2) gamma_(n+1+2h)。对所有偶数 n>=2，J_n<=2sqrt[n log2(n+1)]、log2(n+1)<=n 给
\[
\boxed{\frac{\widehat D_n}{2n}\le
72\sqrt{\frac{\log_2(n+1)}n}.}
\tag{C18.64}
\]
核对：三项分别<=64、6、1 倍基础函数，总数71<72。它保持 shifted fusion 原来的可求和尺度，同时完全消除了 length shift；常数较松，不主张所有有限 n 的数值成本优于原 shifted 公式。

普通物理输入与相同偶数长度 singlet 输入的优化差同样改进为
\[
\boxed{0\le u_n(p)-a_n(p)\le
\sum_{h=1}^{J_n^{th}}\gamma_{n+2h}
+2\log_2\binom{n+3}3+n\beta^{th}_{n,J_n^{th}}
\le80\sqrt{n\log_2(n+1)}.}
\tag{C18.65}
\]
第一项<=32J_n^th<=64sqrt[n log2(n+1)]，其余项分别<=12和1倍基础函数。奇数 n 使用最小合法偶数 n+1。此比较不改变信道、不把真实互补换成截断环境。

最终 dyadic 条件尾可直接把 C18.54 中 E_del 替换为更好的显式函数
\[
\boxed{\widehat E_{del}(N)
=72\sqrt{\frac{A}{N}}
\left[\frac1{1-\rho}
+\frac{\rho}{2A(1-\rho)^2}\right],\qquad
A=\log_2(N+1),\quad\rho=2^{-1/2}.}
\tag{C18.66}
\]
证明仅用 sqrt(A+j)<=sqrt(A)+j/(2sqrt(A)) 与两条几何级数。无条件的精确式则是
\[
\boxed{R(p)-\frac{a_N(p)}N
=\sum_{j\ge0}\frac{G_{2^jN}(p)+f_{2^jN}(p)}{2^{j+1}N},
\quad0\le f_n:=a_{2n}-b_n\le\widehat D_n.}
\tag{C18.67}
\]
所有技术几何/域余项 f 已有显式可求和尾；仍需实际加权量子条件信息约束给 G 的有效尾或目标缓冲 r。这是本分支对最终 tight bound 推进的准确界限。
