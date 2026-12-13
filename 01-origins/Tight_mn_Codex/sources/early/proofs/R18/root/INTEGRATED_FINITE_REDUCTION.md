# 有限长度、完整量子条件与最终 rate 的精确接口

本文件整合本轮已经独立核查的结构结果。所有熵以 bit 计；ln 为自然对数。最终有效 gain 尾、buffered remainder 和 tight rate 仍未证明。

## I18.1 固定模型与量词

采用总非恒等 Pauli 错误概率
\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad p\in I\Subset(0,1/4).
\]
偶数 n 的完整 singlet 输入空间记 A_n=M_(n,0)，其自然嵌入为 V_n，实际信道 K_(n,p)=N_p^(tensor n) Ad_(V_n)。对输入 tau_A、完整纯化 R 和该信道的完整真环境 E，定义
\[
\ell_K(\tau)=I(R:E),\qquad
t_K(\tau)=2I_c(\tau,K)-S(\tau)=S(\tau)-2\ell_K(\tau)
=2I(R:B)-3S(R).
\tag{I18.1}
\]
最后两个表达式相等是因为 RBE 纯，故 I(R:B)+I(R:E)=2S(R)。最大值记
\[
a_n(p)=\max_{\tau\in\mathcal S(A_n)}t_{K_{n,p}}(\tau),\quad
b_n(p)=\max_{\tau\in\mathcal S(A_n\otimes A_n)}t_{K_{n,p}\otimes K_{n,p}}(\tau),
\quad\mathcal G_n=b_n-2a_n.
\tag{I18.2}
\]
A_n tensor A_n 是 A_(2n) 的合法真子空间，不能直接当作同一域。纯输入 t=0，故 a_n>=0；乘积输入得分可加，故 b_n>=2a_n。输入包含关系又给 a_(2n)>=b_n。

沿用前轮已建立的操作归约和量子容量编码定理：本任务的单向 noisy-EPR 最优渐近 rate 为 R(p)=Q(N_p)=lim a_n(p)/n。此操作等价不是本轮的新定理。单向表示经典消息只允许 Alice 到 Bob；本轮没有改成双向 distillation。本轮也没有用未知 Q 或未知速度的 ell=o(n) 来支付误差。

## I18.2 固定参考的凸性使合法完成无需参考罚项

对任意混合扩张 omega_RA，定义
\[
J_R(\omega_{RB})=2I(R:B)-3S(R)=-2S(R|B)-S(R).
\]
条件熵和熵的凹性使 J_R 关于整个 omega_RB 凸。若输入 rho_RA=sum_z q_z psi_RA^z 是纯分解，则精确的凸性信用为
\[
J_R((\mathrm{id}\otimes K)\rho)
=\sum_zq_z t_K(\psi_A^z)-2I(Z:R|B)-I(Z:R)
\le a(K).
\tag{I18.3}
\]
证明可直接用 S(R|B) 的带旗标分解，两个余项均非负。因而在 carrier 完成中保持原 R、不把新增的系统强行加入参考，可以直接用合法最大值 a(K) 上界。新增 noisy Bob 输出只增加 J_R，其精确信用为 2I(R:B_new|B_old)。这消除了此前人为扩大参考引入的长度罚项。

## I18.3 每删去两个物理 qubit 的常数成本

本轮首先用一个实际 singlet-pair instrument 得到 O(log n) 删除界，再通过保留自旋0/1的自洽比较改进为常数。下面完整给出较强证明。

在 n-spin 完整 singlet 内，设 P_ij=(I-Swap_ij)/2 是第 i,j 对的 singlet 投影。总角动量为零给
\[
\sum_{i<j}\sum_a\sigma_i^a\sigma_j^a=-\frac{3n}{2}I,
\quad \sum_{i<j}\mathrm{Swap}_{ij}=\frac{n(n-4)}4I,
\quad\sum_{i<j}P_{ij}=\frac{n(n+2)}8I.
\tag{I18.4}
\]
取 a_n 的精确最大输入，保留其完整 R。删去 Bob 的任意一对输出 C，其余为 D。链式法则给
\[
J_R(B_CB_D)=J_R(B_D)+2I(R:B_C|B_D)\le J_R(B_D)+8,
\tag{I18.5}
\]
因为 dim B_C=4，CMI <=2log4=4。剩余输入 RA_(rest) 对 SU(2) 不变，且只有 j=0,1 两个 carrier 扇区。给出输入自旋旗标是合法的上界扩张。j=0 的输入是 A_(n-2) 中的混合扩张；j=1 可增加两个真实 noisy spins 完成回 A_n。由 I18.3，
\[
J_R(B_D)\le p_{ij}\,a_{n-2}+(1-p_{ij})a_n,
\quad p_{ij}=\operatorname{Tr}(P_{ij}\tau).
\tag{I18.6}
\]
这不要求剩余 R-input 态纯，也不要求 j 旗标原本可从噪声后的 Bob 读取。它是一个在已经 block diagonal 的输入上增加旗标的 converse 扩张。

对所有物理对平均，由 I18.4 得 pbar=(n+2)/[4(n-1)]。在 I18.5-6 中移走右侧 (1-pbar)a_n，得到
\[
\boxed{0\le a_n(p)-a_{n-2}(p)\le c_n^{\rm pass}:=\frac{32(n-1)}{n+2}\le32.}
\tag{I18.7}
\]
下界用纯 singlet 对填充输入，得分严格不变。相同证明对另一块始终保留的混合扩张适用，故
\[
0\le b_n-b_{n-2}\le2c_n^{\rm pass}\le64.
\tag{I18.8}
\]
instrument 证明还给 a_n-a_(n-2)<=2H_n、b_n-b_(n-2)<=4H_n，其中
\[
H_n=h_2\!\left(\frac3{n+2}\right)+\frac{n-1}{n+2}\log_2\binom n2.
\]
因此可以统一采用 c_n=min(2H_n,c_n^pass)，在小长度取更好的常数。完整高效仪器与两种旗标的精确信用见 C 分支；这里不把它们混成同一个环境。

## I18.4 完整 singlet 与同长度双 singlet 的融合误差

完整 singlet 跨两个 n-spin 半块的 spin 权重，在均匀随机物理置换／子集平均后输入独立：
\[
\gamma_{n,j}=\frac{m_{n,j}^2}{d_{2n}},\quad d_{2n}=\operatorname{Cat}_n,\quad
\beta_{n,J}=\sum_{j>J}\gamma_{n,j}.
\]
固定切分处的权重可以依赖输入，不能使用上述公式冒充其实际权重。正确操作是：对一个最大输入，只平均其各置换的尾概率，选出一个尾概率不超过 beta_(n,J) 的单一物理置换。iid 退极化的置换协变性使该单一置换保持原得分。之后只对所选输入执行下面的合法 twirl 与完成；并未把优化态本身无成本平均。
半块 SU(2) twirl、保留 spin 旗标及实际 noisy carrier 完成给已核查的有限融合式
\[
a_{2n}\le b_{n+2J}+2\log_2\binom{n+3}3+2n\beta_{n,J}.
\tag{I18.9}
\]
其中 twirl 的 Kraus rank 至多 sum_j(2j+1)^2=binom(n+3,3)，故 fixed-R MI 损失至多 log rank、J_R 损失至多其两倍。高 spin 分支保留其实际权重，得分上界2n。低 spin 的两个 carrier 各完成到合法 singlet，完整量子重数与跨块参考都保留。C 分支给出这些步骤的逐项等式及尾概率证明。

偶数 n 时取最小整数 J_n 使 beta_(n,J_n)<=1/(n+1)^2。由 I18.8 消除长度偏移：
\[
\boxed{0\le f_n:=a_{2n}-b_n\le D_n,}
\tag{I18.10}
\]
\[
D_n:=2\sum_{h=1}^{J_n}c_{n+2h}
+2\log_2\binom{n+3}3+2n\beta_{n,J_n}
\le64J_n+2\log_2\binom{n+3}3+\frac{2n}{(n+1)^2}.
\tag{I18.11}
\]
The spin tail estimate gives J_n<=2sqrt[n log2(n+1)] for every even n>=2. Using log binom(n+3,3)<=6log(n+1), log(n+1)<=n, and beta<=1/(n+1)^2, one convenient conservative bound is
\[
\frac{D_n}{2n}\le72\sqrt{\frac{\log_2(n+1)}n}.
\tag{I18.12}
\]
Indeed the three normalized terms have coefficients at most64,6,1 times sqrt(log(n+1)/n). Thus72 leaves slack. All known geometric costs are explicitly summable. This does NOT bound G_n.

同一删除定理还能把 unrestricted physical score u_n 与同长度 a_n 比较为 u_n-a_n=O(sqrt[n log n])，保留完整参考，常数见 C 分支。这解决的是优化域的技术转换，不是优化值本身的计算。

## I18.5 不依赖编码的量子噪声计数 transport

对两个随机酉噪声分布 mu,nu，若一个经典耦合用位移 D 指定 U_v=W_D U_u（忽略相位），对任意 SAME-input rho_CYA 有
\[
I(Y:B_\mu|C)-I(Y:B_\nu|C)
=I(Y:D|BC)_{\rm after}-I(Y:D|BC)_{\rm before}.
\]
两项都在[0,H(D)]，故绝对差<=H(D)。该式是受控酉不变性和 CMI 链式法则的直接结果。对完整参考 score，差<=2H(D)。对两个不同的真环境，不需要先把它们的支撑硬对齐；固定输入纯化 CYWA 给
\[
I(Y:E|C)=S(Y|C)+S(Y|W)-I(Y:B|W),
\]
故真环境的条件 MI 也满足同一 transport 界。

对均匀 weight-k Pauli shell F_(N,k)，从随机空位增加一个非恒等 Pauli，位移仅有3N种可能。因此所有量子条件 profile 满足
\[
|I(Y:B_{k+1}|C)-I(Y:B_k|C)|\le\log_2(3N).
\tag{I18.13}
\]
实际 iid 信道是 Bin(N,p) 壳层混合，但计数旗标必须支付：
\[
t_{N,p}(\tau)=\mathbb E_{K\sim\mathrm{Bin}(N,p)}t_{N,K}(\tau)-2I(R:K|B).
\tag{I18.14}
\]
由此得到两条独立且互补的规约。固定 K=round(Np) 可在所有输入上一致付 O(sqrt N log N) 误差。另一条保留计数涨落，却把它们高斯化到 O(log N) 误差。

具体令 Z~N(0,1)，G=roundclip(Np+sqrt[Np(1-p)]Z)，并定义实际正混合量子信道 K^G_(N,p)=sum_k Pr(G=k) F_(N,k)。Stein 的 leave-one-out 计算给 W1(Bin(N,p),G)<=7/2；同一输入的壳层 profile 是 log(3N)-Lipschitz，而两个计数旗标罚项之差<=log(N+1)。因此
\[
\boxed{|t_{N,p}(\tau)-t^G_{N,p}(\tau)|\le Z_N,
\quad Z_N:=7\log_2(3N)+2\log_2(N+1).}
\tag{I18.15}
\]
相应的 arbitrary-memory CMI 误差为 Z_N/2。每一步都在优化之前一致成立，完整证明和更好的 p 依赖常数在 G18.1-16。Gaussian 是一维经典噪声计数，并未用 Gaussian quantum state 代替完整重数态。

用同一个合法 singlet 输入域定义 a_n^G，用两份独立 Gaussian 计数及合法 A_n tensor A_n 定义 b_n^G，则
\[
\boxed{|\mathcal G_n-\mathcal G_n^G|\le4Z_n,
\quad\mathcal G_n^G=b_n^G-2a_n^G\ge0.}
\tag{I18.16}
\]
不同块长、量子记忆的任意谱、噪声计数分布都已有明确技术规约，但 shell 内的强量子相干并未消失。

这里还得到一条真正约束噪声响应的有限不等式。按总 Pauli count 对完整环境 pinching，令 ell_k=I(R:E^[k])，则完整 Stinespring 与计数旗标给
\[
\ell_p=\sum_k w_{N,p}(k)\ell_k+\theta_p,
\qquad0\le\ell_k\le2S(\tau),\quad0\le\theta_p\le H(\mathrm{Bin}(N,p)).
\tag{I18.16a}
\]
同一个输入的所有 ell_k 与 p 无关。设 S(tau)>0，f_k=ell_k/(2S)，P=Bin(N,p)、Q=Bin(N,q)，定义有限 ROC 函数
\[
\mathsf B_{P\to Q}(\alpha)=\max_{0\le f_k\le1,\,\sum_kP_kf_k\le\alpha}\sum_kQ_kf_k.
\]
于是直接得到
\[
\ell_q\le2S\,\mathsf B_{P\to Q}(\ell_p/(2S))+H(Q).
\tag{I18.16b}
\]
q>p 时似然比 Q_k/P_k 随 k 严格增加，因此最优 f 是上尾阈值加至多一个分数点，具有显式二项尾公式。更简单的 Cauchy-Schwarz 计算为
\[
\begin{aligned}
\mathbb E_Qf&=\mathbb E_P[(Q/P)f]
\le\sqrt{\mathbb E_P f^2\,\mathbb E_P(Q/P)^2}
\le\sqrt{\frac{\ell_p}{2S}\left(1+\frac{(q-p)^2}{p(1-p)}\right)^N},
\end{aligned}
\]
其中最后一项由独立 Bernoulli 似然比二阶矩直接相乘。因此
\[
\boxed{\ell_q\le\sqrt{2S\ell_p\left(1+\frac{(q-p)^2}{p(1-p)}\right)^N}+H(Q).}
\tag{I18.16c}
\]
S=0 时全部泄漏为零。对紧噪声区间内的任意输入族，若 ell_p=o(N)，则所有固定 c 对应的 ell_(p+c/sqrt N)=o(N)。这是有限 ROC 公式的正确推论，但不能将这个推论本身宣称为新的最强宽度结果：已有 entropy transport 更强。事实上，q>p 时令 eta=(q-p)/(1-4p/3)，则 N_q=N_eta compose N_p。位移噪声熵为 N h4(eta)，所以 T18.2、纯化及退化 DPI 给
\[
0\le\ell_q-\ell_p\le N h_4(\eta).
\tag{I18.16d KNOWN TRANSPORT CONSEQUENCE}
\]
这已说明任意 q_N-p_N->0 都保持 ell=o(N)。ROC 新接口的价值是显式依赖实际 ell_p、特别是指数小的 ell_p，而非其较弱的 sqrt-N 定性推论。常数距离 q-p>0 时 ROC 仍可平凡，也没有提供 ell_p 的未知有效模，故不能闭合原常数噪声响应窗口或最终 rate。

## I18.6 对最终 tight rate 的精确意义

写 m_j=2^j n。由定义、乘积域包含关系和 I18.10，
\[
\frac{a_{2m}}{2m}-\frac{a_m}{m}
=\frac{\mathcal G_m+f_m}{2m},\qquad0\le f_m\le D_m.
\]
取 dyadic 极限，得到严格的非负级数恒等式
\[
\boxed{R(p)-\frac{a_n(p)}n
=\sum_{j=0}^{\infty}\frac{\mathcal G_{m_j}(p)+f_{m_j}(p)}{2m_j}.}
\tag{I18.17}
\]
因此 G 的 dyadic 级数定性收敛本来就由输入包含和有界 rate 推出；本轮不把它计作新的有效尾界。缺的是随 n 显式趋零、可计算的上界。

令 A=log2(n+1)、rho=2^(-1/2)。由 I18.12 和 sqrt(A+j)<=sqrt A+j/(2sqrt A)，已知融合尾满足
\[
\sum_{j\ge0}\frac{f_{m_j}}{2m_j}\le E_{\rm fus}(n),
\quad E_{\rm fus}(n):=\frac{72}{\sqrt n}
\left[\frac{\sqrt A}{1-\rho}+\frac{\rho}{2\sqrt A(1-\rho)^2}\right].
\tag{I18.18}
\]
Gaussian 误差则满足
\[
2\sum_{j\ge0}\frac{Z_{m_j}}{m_j}
\le E_{\rm G}(n):=\frac{28\log_2(3n)+8\log_2(n+1)+36}{n}.
\tag{I18.19}
\]
这是 sum 2^(-j)=2、sum j2^(-j)=2 的直接计算。结合 I18.16-19，得到本轮一条完整的结构结论：
\[
\boxed{\left|R(p)-\frac{a_n(p)}n
-\sum_{j=0}^{\infty}\frac{\mathcal G_{2^jn}^G(p)}{2^{j+1}n}\right|
\le E_{\rm fus}(n)+E_{\rm G}(n).}
\tag{I18.20}
\]
右侧全显式，阶数 O(sqrt(log n/n))。未知量已集中到实际 operator-valued Gaussian-count channel 的同长度联合收益尾。其级数定性有限可从 I18.16-17 推出；没有证明它的有效衰减速度。

例如若独立证明 G_m^G<=C m^(1-alpha)，0<alpha<=1，则立即有
\[
\frac{a_n}n\le R(p)\le\frac{a_n}n+
\frac{C n^{-\alpha}}{2(1-2^{-\alpha})}+E_{\rm fus}(n)+E_{\rm G}(n).
\tag{I18.21 CONDITIONAL}
\]
这里 C、alpha 及长度阈值的物理证明仍缺失。更宽松的带噪声缓冲命题也足够：若 x=h4(p)、q_delta=h4^(-1)(x-delta)，且
\[
b_n^G(p)\le2a_n^G(q_\delta)+r_I^G(n,\delta),
\]
则真实信道满足 b_n(p)<=2a_n(q_delta)+r_I^G+2Z_n(p)+2Z_n(q_delta)。C 分支给出多尺度总噪声预算的最优分配，不能把每层固定 delta 累加到无限噪声漂移。

## I18.7 平坦内部记忆与仍需物理输入的强相关部分

设局部 K:A->BE，a=max t，delta(tau)=a-t(tau)，以及量子条件超额
\[
d_K(U)=t_K(A|U)-t_K(A)
=I(U:A)+2I(U:E)-2I(U:B).
\tag{I18.22}
\]
高效仪器每个记录恰一个 Kraus、Bob 保留 ZQ，故任意 quantum CMI 损失<=H(Z)。谱分箱加严格 TP 的成功/失败滤波，使 good Q 边缘精确平坦。对 n>=4、dim U<=2^n 且 dim A<=2^n（包括本任务的 U=B2），总代价
\[
E_n^{\rm flat}=9\log_2n+6+3h_2(2/n^2)+6/n,
\]
并保持合法局部信用：
\[
d_K(U)-\delta_K(\tau_A)
\le\sum_{z\in\mathrm{good}}p_z[d_K(Q)_z-\delta_K(\tau_A^z)]+E_n^{\rm flat}.
\tag{I18.23}
\]
所有失败分支均按原概率支付，仪器新环境完整保留。分支并非原联合输入的任意前向 ensemble，故不能在后续偷换可达性条件。

A 分支还证明：在 flat 乘积参考 omega=I_U/m tensor tau 周围，有限局部重优化亏损可通过矩阵 Gaussian series 同时控制全部量子块，无指数记忆维数代价。若 rho 具同样两个边缘且满足
\[
-\kappa\omega\preceq\rho-\omega\preceq\kappa\omega,
\quad L^2=2\ln(2\operatorname{rank}\tau/\eta),
\quad j=\kappa+(1-\kappa)\ln(1-\kappa),\quad jL^2\le1/16,
\]
则已严格证明
\[
d_K(U)-\delta\le-\delta/2+
\frac{64j^2L^2}{9\ln2}+\frac{3j\eta(L^2+2)}{\ln2}
+\frac{2\kappa^3}{3\ln2(1-\kappa^2)}.
\tag{I18.24}
\]
完整推导包括对称 resolvent、Tropp 尾及 signed BKM 路径积分，见 A18.26-46。这里没有假设局部边缘近最优，delta 的一半由合法外部重优化支付。

但 flat 边缘不蕴含这个 weak-correlation sandwich，真实联合近最优性也尚未保证 weak 部分足够。实际模型已有外部 flat maximally-entangled memory 使 d-delta 线性为正的严格例子；它不是内部可达联合近最优反例。故全体 flat 扩张的普适 d-delta<=o(n) 命题应放弃，内部可达性必须进入所需定理。

## I18.8 本轮排除的过强路线与下一条可证伪的主线

D 证明同一规范 Pauli-label 表示下，不同 p 的完整环境支撑会旋转，D(E_p||E_q) 对实际所有 singlet 输入可为无穷。B 的总错误数 pinching 恰好修复这一点，损失<=H(Bin)，但须配对给 Bob 复制 count flag 后的真互补；不能把它称为原 unchanged-Bob 信道的同一互补。Petz 映射在实际绝对近最优参考中也不存在随 n 一致的多项式 Hölder 型 trace-distance 到 diamond 稳定模；对每个固定 n 和正 p，它仍连续，不能说成有限维不连续。BS 与 ordinary mutual information 的缺口可线性大。这些结果限制具体的范数／散度转换，并未否定最终 tight rate。

结合全部正反结果，下一步需要的新物理约束必须同时保留：真实 Pauli 权重、完整 singlet operator shell、内部量子条件的来源、有限全局近最优性，以及合法局部重优化信用。可以主攻带权强相关部分是否由完整因果式中的负信用支付，或者构造实际内部近最优反例迫使更换势函数。不能只证明更多表示精确性，也不能仅把未知 G 或完整因果恒等式换一个名字。

本轮完成的层次是有限规约、误差预算及部分弱相关补偿；本轮尚未完成的层次是实际强相关补偿、有效 gain 尾、可认证的最终最优 rate。没有宣称新的数值容量区间，也没有将文献已有 Stein/Tropp/Petz 定理计为原创。
