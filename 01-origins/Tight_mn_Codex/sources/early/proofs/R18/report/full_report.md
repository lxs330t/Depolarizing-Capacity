# 第十八轮集中研究：结果、机制与未闭合部分

**最终 tight rate 仍未证明。本轮取得了三个带显式误差的有限规约、一条真实泄漏响应约束，以及一段保留局部重优化信用的弱相关补偿定理。** 没有得到新的数值容量区间；没有把已知的定性极限、文献中的通用定理或有限算术检查当作最终 converse。

我们保持单向 LOCC、完整 singlet、全部参考和真实互补。噪声参数 p 始终指非恒等 Pauli 的总概率：N_p=(1-p)id+(p/3)sum Ad_sigma。不存在以 p=1/5 为最终判据的步骤。

## 1. 本轮最直接回答原始 reduction 问题的结果

设 a_n 是完整 n-spin singlet 的最优得分，b_n 是两个 n-spin singlet 块允许任意联合输入时的最优得分。得分 t=2I_c-S(input)=S(input)-2I(R:E)。新证明在全部偶数 n>=2 上给
\[
\boxed{0\le a_n-a_{n-2}\le32,\qquad0\le b_n-b_{n-2}\le64.}
\]
实际常数可改进为 gamma_n=min{2H_n,32(n-1)/(n+2)}，详细 H_n 见正文。删除必须以两个物理 qubit 为单位，才能保持完整 singlet 输入域。

机制不是穷举编码：被动丢弃一对 Bob 输出只损失有限 CMI；剩余输入只能处于总自旋0或1。前者直接落到长度 n-2，后者用两个真实 noisy spins 完成后回到同一 n。平均对的 singlet 概率由总角动量恒等式固定为 (n+2)/[4(n-1)]，于是可以消去右侧的同长度自项。完整参考和跨块纠缠均保留。

这进一步把完整 singlet 与双 singlet 的融合变成同一子块长度：
\[
\boxed{0\le a_{2n}-b_n\le D_n,
\qquad \frac{D_n}{2n}\le72\sqrt{\frac{\log_2(n+1)}n}.}
\]
同长度的 unrestricted physical score u_n 与 singlet score 也满足
\[
0\le u_n-a_n\le80\sqrt{n\log_2(n+1)}.
\]
这些是全输入、有限长度的技术误差；不使用未知容量 Q 或未知的近最优泄漏收敛模。它们解决了块长和输入域的转换，尚未限制同长度联合输入的全部收益。

## 2. 有误差保证的 Gaussian 噪声计数规约

保留固定 Pauli 错误数 k 中的完整量子信道 F_(N,k)。两个相邻 shell 可通过增加一个 Pauli 耦合，因此对任意兼容量子条件系统 C,Y，
\[
|I(Y:B_{k+1}|C)-I(Y:B_k|C)|\le\log_2(3N).
\]
实际错误数服从 Bin(N,p)。把它换成均值 Np、方差 Np(1-p) 的 Gaussian 变量，再裁剪到[0,N]并四舍五入，得到一个正的量子信道混合 K^G。Stein 方法提供两个计数分布 W1<=7/2 的显式界；计数旗标的有符号成本至多 log(N+1)。因此对所有输入、全参考一致有
\[
\boxed{|t_{N,p}(\tau)-t^G_{N,p}(\tau)|
\le Z_N:=7\log_2(3N)+2\log_2(N+1).}
\]
任意 quantum CMI，包括各自完整真环境的 CMI，误差至多 Z_N/2。这里 Gaussian 化的是一个经典噪声统计量；shell 内指数大的量子重数和相干完整保留。它没有把量子态假定为 Gaussian，也没有声称 diamond 范数近似。

令 G_n=b_n-2a_n，G_n^G 为 Gaussian 计数信道在同一合法域上的对应增益，则
\[
|G_n-G_n^G|\le4Z_n.
\]
另有固定计数 k=round(Np) 的统一 O(sqrt N log N) 规约。这说明计数涨落不是未解决的 extensive gain 的必要来源，但 fixed shell 内的量子兼容性仍可能承载全部困难。

## 3. 真实响应曲线现在多了一条可检验约束

完整环境按总 Pauli count pinching 后，具有与 p 无关的非负泄漏剖面 ell_k：
\[
\ell_p=\sum_k\mathrm{Bin}(N,p)(k)\ell_k+\theta_p,
\qquad0\le\ell_k\le2S(\tau),\quad0\le\theta_p\le\log_2(N+1).
\]
这不是任意一族响应曲线都能满足的条件。对同一输入、q>p，Neyman-Pearson 阈值比较给一个显式二项尾 ROC 上界；一个较简单的推论为
\[
\boxed{\ell_q\le
\sqrt{2S(\tau)\ell_p
\left(1+\frac{(q-p)^2}{p(1-p)}\right)^N}
+H(\mathrm{Bin}(N,q)).}
\]
其价值在于保留对实际 ell_p 的显式依赖，特别是在 ell_p 极小时。它的 sqrt-N 尺度定性推论已被已有熵连续性涵盖：q>p 时 N_q=N_eta compose N_p，eta=(q-p)/(1-4p/3)，且0<=ell_q-ell_p<=N h4(eta)。因此任何趋零的噪声增量都保持次线性泄漏，不能把较弱的 sqrt-N 推论单独算作新突破。

局限很明确：对常数距离的噪声窗口，似然比二阶矩可指数增长，ROC上界可能平凡。它也没有给 ell_p=o(N) 一个有效速度。因此它尚不能支付最终联合增益，但给出了依赖实际小泄漏值的有限可检验约束。

## 4. 平坦量子记忆可以合法获得，弱相关部分可以支付局部信用

对任意内部量子记忆，谱分箱与高效成功/失败仪器使高概率分支的记忆边缘精确平坦，保留全部量子系统。对本任务 U=B2、n>=4、dim U与dim A均不超过2^n，总代价
\[
E_n^{\rm flat}=9\log_2n+6+3h_2(2/n^2)+6/n.
\]
局部信用以正确重心保留：
\[
d_K(U)-\delta_K(\tau_A)
\le\sum_{z\in\mathrm{good}}p_z[d_K(Q)_z-\delta_K(\tau_A^z)]+E_n^{\rm flat},
\]
其中 delta=a(K)-t_K(tau)，d_K(U)=I(U:A)+2I(U:E)-2I(U:B)。失败分支和新仪器环境没有被删除。

在 flat 乘积参考 omega=I/m tensor tau 附近，若
\[
-\kappa\omega\preceq\rho-\omega\preceq\kappa\omega,
\]
本轮将有限局部重优化亏损通过矩阵 Gaussian series 提升到全部量子块，不含量子记忆维数因子。随后带符号 BKM 路径积分给一个完全显式的 d-delta 上界，并留下有利的 -delta/2。完整参数和常数见 A18.32-46。

这是一段非线性正面结果，但条件必须保留。平坦边缘不保证 weak sandwich；我们也证明了实际模型中外部平坦最大纠缠记忆的线性障碍。因此正确对象必须是内部可达且满足全局近最优约束的条件态，不能推广为所有平坦扩张。强相关部分仍未控制。

## 5. 这些结果对 tight rate 的精确意义

沿用前轮操作归约 R=Q(N_p)=lim a_n/n。令 f_n=a_(2n)-b_n；本轮已给显式 0<=f_n<=D_n。于是
\[
R(p)-\frac{a_n(p)}n
=\sum_{j\ge0}\frac{G_{2^jn}(p)+f_{2^jn}(p)}{2^{j+1}n}.
\]
取 Gaussian gain 后，得到已经闭合的结构接口
\[
\boxed{\left|R(p)-\frac{a_n(p)}n
-\sum_{j\ge0}\frac{G_{2^jn}^G(p)}{2^{j+1}n}\right|
\le E_{\rm fus}(n)+E_{\rm G}(n),}
\]
其中 E_fus=O(sqrt(log n/n))、E_G=O(log n/n)，完整显式公式见 I18.18-19。右侧没有隐藏的未知容量或未知泄漏模。

**没有闭合的恰是 Gaussian/fixed-shell 内部量子共同可实现性如何限制 G 的有效尾。** 如果获得 G_m^G<=C m^(1-alpha) 这样的真实物理估计，立即得到有计算阈值的容量上下区间。仅有定性极限、常数长度增量或局部 Hessian 都不够；本轮给出了相应的抽象障碍与实际态障碍。

## 6. 后续主线及本轮交付证据

最值得继续的问题已经缩到：对真实加权 operator-valued shell 产生的内部 flat-memory 条件态，全局近最优性与外部合法局部重优化，能否支付强相关部分及完整因果式中的正项？下一轮应先选这一条可证伪的候选不等式，允许跨 shell 使用相同输入的响应约束，并由对抗分支构造实际内部近最优反例。单独增加低阶矩或更精细表示精度不会自动推进这个缺口。

四路分工已经实际执行：A 负责正规形及有限曲率，B 负责完整环境和响应，C 负责合法长度 reduction 与 rate 连接，D 独立攻击和核查。文献覆盖统计比较、信息瓶颈、量子恢复、Bregman 几何、矩阵浓缩、Stein 正态逼近、microcanonical channels、近期容量及精确认证。每篇来源的实际读取范围和不可迁移条件均在文献附录列明。

验证脚本采用整数或有理数，检查真实有限 singlet、完整参考、Pauli shell、Petz 支撑及删除超算子恒等式；它们是解析证明的独立有限检查，不替代全 n 或全 p 的数学证明。最终审查记录保留了一个已修正的重要量词：G 的 dyadic 级数定性收敛来自已有输入包含关系，仍不能冒充有效衰减尾。


\clearpage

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


\clearpage

# Error transport with full quantum memory and fixed-count reduction

All entropies and logarithms are in bits. These are finite statements derived here from conditional-entropy identities. They are not a claim of priority over the general quantum method of types. The actual buffered gain estimate and final capacity remain OPEN.

## T18.1 General coupled random-unitary channels

Let A be any legal input space with fixed isometric embedding V into a finite physical Bob space B. Let two channels be random unitary mixtures
\[
\mathcal K_\mu(X)=\sum_u\mu(u)U_uVX V^*U_u^*,\qquad
\mathcal K_\nu(X)=\sum_v\nu(v)U_vVX V^*U_v^*.
\]
Take any classical coupling \(\pi(u,v)\) of the distributions. Suppose a finite classical variable D=f(u,v) specifies a unitary W_D such that \(U_v=e^{i\theta(u,v)}W_DU_u\). Its law is independent of the quantum input. For a fixed arbitrary input extension \(\rho_{CYA}\), define
\[
\Omega_{DCYB}=\sum_{u,v}\pi(u,v)|f(u,v)\rangle\langle f(u,v)|_D
\otimes(\operatorname{id}_{CY}\otimes\operatorname{Ad}_{U_uV})(\rho).
\]
The controlled unitary \(\sum_d|d\rangle\langle d|\otimes W_d\) gives \(\Omega'\). Their CYB marginals are the two channel outputs; their DCY marginals coincide. Local unitary invariance on DB gives
\[
I(Y:BD|C)_\Omega=I(Y:BD|C)_{\Omega'}.
\]
The chain rule therefore proves the exact signed identity
\[
I(Y:B|C)_\Omega-I(Y:B|C)_{\Omega'}
=I(Y:D|BC)_{\Omega'}-I(Y:D|BC)_\Omega.
\tag{T18.1}
\]
For classical D and arbitrary quantum BCY, \(0\le I(Y:D|BC)\le H(D)\): write it as \(H(D|BC)-H(D|BCY)\), using nonnegativity of classical conditional entropy and \(H(D|BC)\le H(D)\). Hence
\[
\boxed{|I(Y:B|C)_{\mathcal K_\mu\rho}-I(Y:B|C)_{\mathcal K_\nu\rho}|\le H_\pi(D).}
\tag{T18.2}
\]
All memories must be compatible with the SAME input and coupling experiment. This does not permit identifying two different channel environments as one fixed external memory.

## T18.2 Purified score and conditional score

For fixed input tau with full purifier R,
\[
t_\mathcal K(\tau)=2I_c(R\rangle B)-S(R)=2I(R:B)-3S(R).
\]
Since R is unchanged, T18.2 gives
\[
\boxed{|t_{\mathcal K_\mu}(\tau)-t_{\mathcal K_\nu}(\tau)|\le2H_\pi(D).}
\tag{T18.3}
\]
The equivalent exact formula is the difference of two classical-flag CMIs. Indeed \(I_c(R\rangle BD)=I_c(R\rangle B)+I(R:D|B)\), and the flagged coherent informations before/after the controlled unitary coincide. No flag is supplied for free: its removal is precisely the displayed CMI.

For a pure input CWA and its true channel complement E,
\[
t_\mathcal K(A|C)=2S(B|C)-2S(E|C)-S(A|C)
=2[I(W:B)-I(C:B)]-3S(A|C).
\tag{T18.4}
\]
To verify it, \(S(E|C)=S(BW)-S(C)=S(B|W)+S(A|C)\). Applying T18.2 to the two mutual informations yields
\[
|t_{\mathcal K_\mu}(A|C)-t_{\mathcal K_\nu}(A|C)|\le4H_\pi(D).
\tag{T18.5}
\]
This comparison retains the whole quantum complement through purity; it is not a comparison of mismatched canonical environments.

## T18.3 Fixed Pauli error counts

On N physical qubits, let \(\mathcal P_N=\{I,X,Y,Z\}^{\otimes N}\), modulo phases, and write |P| for its number of nonidentity factors. Define
\[
\mathcal F_{N,k}(X)=\frac1{\binom Nk3^k}\sum_{|P|=k}PXP^*,\quad 0\le k\le N.
\tag{T18.6}
\]
Restriction by ANY fixed V is allowed, including the complete singlet or the two-singlet product domain. For k<l, draw P uniformly with |P|=k; choose l-k uniformly random identity positions of P and independent nonidentity labels there; call this added Pauli D and put Q=DP. Then Q is uniform of weight l: each fixed Q has \(\binom lk\) possible k-weight suberrors, so its probability is
\[
\frac{\binom lk}{\binom Nk3^k\binom{N-k}{l-k}3^{l-k}}
=\frac1{\binom Nl3^l}.
\]
Symmetry gives D uniform of weight l-k. Therefore
\[
H(D)=\log_2\bigl[\binom N{l-k}3^{l-k}\bigr].
\]
The reverse coupling handles k>l. With \(d=|k-l|\),
\[
\boxed{|t_{N,k}(\tau)-t_{N,l}(\tau)|
\le2\log_2[\binom Nd3^d].}
\tag{T18.7}
\]
For adjacent counts this is \(2\log_2(3N)\), and telescoping gives the useful simpler estimate
\[
|t_{N,k}(\tau)-t_{N,l}(\tau)|\le2|k-l|\log_2(3N).
\tag{T18.8}
\]
For arbitrary compatible external quantum C,Y, replace the factor2 in T18.7/T18.8 by1 for I(Y:B|C). For conditional t(A|C), replace it by4. No small-rank assumption is used.

## T18.4 Exact canonical mixture, including its full-reference penalty

The actual iid depolarizing channel has the exact decomposition
\[
\mathcal N_p^{\otimes N}=\sum_{k=0}^N b_{N,p}(k)\mathcal F_{N,k},\quad
b_{N,p}(k)=\binom Nk p^k(1-p)^{N-k}.
\tag{T18.9}
\]
For one common tau and full R, retain the classical count K only as an accounting variable. The R marginal is independent of K. Conditional coherent information gives
\[
\boxed{t_{N,p}(\tau)=\sum_k b_{N,p}(k)t_{N,k}(\tau)-2I(R:K|B).}
\tag{T18.10}
\]
Thus
\[
0\le\sum_kb_{N,p}(k)t_{N,k}(\tau)-t_{N,p}(\tau)
\le2H(\operatorname{Bin}(N,p))\le2\log_2(N+1).
\tag{T18.11}
\]
One must not optimize each t_(N,k) separately and then assert that a single input achieves their mean. The identity always uses the same tau.

## T18.5 Uniform equivalence to a deterministic error count

Let k0 be a nearest integer to Np. Cauchy-Schwarz gives
\[
\mathbb E|K-k0|\le\sqrt{Np(1-p)}+\tfrac12.
\]
Combining T18.8 and T18.11 gives, simultaneously for ALL tau,
\[
\boxed{|t_{N,p}(\tau)-t_{N,k0}(\tau)|\le E_N(p),}
\tag{T18.12}
\]
\[
E_N(p):=2\log_2(3N)[\sqrt{Np(1-p)}+\tfrac12]+2\log_2(N+1).
\tag{T18.13}
\]
The universal bound \(E_N(p)\le(\sqrt N+1)\log_2(3N)+2\log_2(N+1)\) is O(sqrt(N)logN), with no unknown capacity or threshold. Consequently E_(2^jN)/(2^jN) is summable in j.

There is also a DIRECT coupling proof for conditional information. Draw K~Bin(N,p), and conditionally couple a uniform weight-K Pauli with a uniform weight-k0 Pauli by the preceding addition/removal construction. The latter marginal is uniform for every K, hence uniform unconditionally. The displacement D is conditionally uniform with weight |K-k0|, so
\[
H(D)\le H(K)+\mathbb E|K-k0|\log_2(3N)\le E_N(p)/2.
\]
Therefore, for every compatible quantum memory,
\[
\boxed{|I(Y:B_p|C)-I(Y:B_{k0}|C)|\le E_N(p)/2,}
\tag{T18.14}
\]
\[
|t_{N,p}(A|C)-t_{N,k0}(A|C)|\le2E_N(p).
\tag{T18.15}
\]
These statements concern information functionals; no channel diamond-norm approximation is asserted.

## T18.6 Exact reduction of the optimization gap

For physical n, preserve the legal domains and define
\[
A_{n,k}=\max_{\tau\in\mathcal S(A_n)}t_{\mathcal F_{n,k}V_n}(\tau),\qquad
B_{n,k,l}=\max_{\tau\in\mathcal S(A_n\otimes A_n)}
t_{(\mathcal F_{n,k}V_n)\otimes(\mathcal F_{n,l}V_n)}(\tau).
\]
Use independent displacement couplings on the two blocks. Their joint entropy is at most E_n(p), so their score error is at most 2E_n(p), even for entangled tau. Taking maxima AFTER the uniform statewise bounds proves
\[
|a_n(p)-A_{n,k0}|\le E_n(p),\qquad
|b_n(p)-B_{n,k0,k0}|\le2E_n(p).
\tag{T18.16}
\]
Thus the nonnegative fixed-count product gain
\(\Gamma_{n,k}=B_{n,k,k}-2A_{n,k}\) satisfies
\[
\boxed{|\mathcal G_n(p)-\Gamma_{n,k0}|\le4E_n(p).}
\tag{T18.17}
\]
The same construction gives a buffered interface. Let k=round(np) and l=round(nq_delta). If a NEW physical proof establishes
\(B_{n,k,k}\le2A_{n,l}+r^{\rm micro}(n,k,l)\), then
\[
b_n(p)\le2a_n(q_delta)+r^{\rm micro}(n,k,l)+2E_n(p)+2E_n(q_delta).
\tag{T18.18 CONDITIONAL}
\]
No such decaying r_micro is proved here. All singular quantum multiplicity and joint-coding structure INSIDE the fixed-count channel remains. This isolates a concrete burden: error-count fluctuations are not an extensive source of the unresolved gain, but coherent compatibility within a fixed error count can still be.

## T18.7 Cross-noise relative entropy in a safe common representation

For fixed full purification psi_RA, define actual RB outputs
\[
\omega_{RB,p}=\sum_P w_p(P)|\psi_P\rangle\langle\psi_P|,
\quad |\psi_P\rangle=(I_R\otimes PV)|\psi\rangle.
\]
The cq preparation channel \(|P\rangle\langle P|\mapsto|\psi_P\rangle\langle\psi_P|\) is the SAME at every p. Classical relative-entropy DPI gives
\[
D(\omega_{RB,p}\Vert\omega_{RB,q})\le D(w_p\Vert w_q)
=N d_2(p\Vert q),
\tag{T18.19}
\]
and the same for Bob after tracing R; reverse direction uses d_2(q||p). Here d_2 is binary relative entropy. This remains valid at exact optimizers, without spectral assumptions. For p,q>0 all weights are positive and the RB support is the fixed span of psi_P. By purity S(E_p)=S(RB_p), so it safely represents environment ENTROPY. It does not identify E_p and RB_p as channels nor preserve I(R:E_p) by a free replacement; R is part of RB and correlations must be recomputed correctly.

This distinction is essential because D proves that canonical Pauli-label E_p supports rotate with p even for every actual singlet input, so direct D(E_p||E_q) can be infinite. The safe common RB representation avoids that support error for entropy calculations.

## T18.8 Bayesian spin pullback is exactly uninformative

Let actual K have trace-constant orthogonal output branches j with K^*(Pi_j)=gamma_j I. For tau and sigma=K(tau), the state-reference Petz map is
\[
\mathcal R_\tau(Y)=\tau^{1/2}K^*(\sigma^{-1/2}Y\sigma^{-1/2})\tau^{1/2}.
\]
Since sigma is block diagonal, on its support
\[
\mathcal R_\tau(\Pi_j\sigma\Pi_j)
=\tau^{1/2}K^*(\Pi_j)\tau^{1/2}=\gamma_j\tau.
\tag{T18.20}
\]
At positive noise sigma is faithful on the actual full Bob space. Thus pulling spin labels back into a genuine barycentric input ensemble gives only copies of tau. Reference correlations in the recovered branches need not coincide. Nontrivial input decompositions require more than the autonomous spin label.

## Scope and status

T18.1-17 and T18.19-20 are proved finite information statements. T18.18 is a conditional interface. D independently checked the canonical/microcanonical argument; a finite exact script checks the nontrivial actual four-spin input and coupling identities. The final buffered r, flat-memory compensation, analytic tight rate and new numerical capacity interval remain OPEN.


\clearpage

# A uniform Gaussian reduction of the physical noise count

All logarithms in information expressions are base two; ln denotes the natural logarithm. This is a reduction of information functionals with arbitrary quantum memory. It does not replace the quantum state within an error shell by a Gaussian state, and it does not assert diamond-norm approximation or solve the remaining optimization.

## G18.1 Physical shell channels and arbitrary conditioning

For N physical qubits and an arbitrary fixed legal input embedding V, write
\[
\mathcal F_{N,k}(X)=\frac1{\binom Nk3^k}\sum_{|P|=k}PVXV^*P^*,\qquad 0\le k\le N.
\]
The domains may be the complete singlet or a product of complete singlets. Keep the same V throughout a comparison. For every fixed extension rho_CYA define
\[
f_k=I(Y:B_k\mid C)_{(\mathrm{id}_{CY}\otimes\mathcal F_{N,k})(\rho)}.
\]
The adjacent-shell displacement coupling proved in T18.1-8 gives
\[
|f_{k+1}-f_k|\le\log_2(3N),\qquad
|f_k-f_l|\le |k-l|\log_2(3N).
\tag{G18.1}
\]
This estimate is independent of the spectrum, rank, input, and dimensions of C,Y. It retains all coherent and degeneracy structure inside every shell.

For any probability law mu on {0,...,N}, define K_mu=sum_k mu_k F_(N,k) and temporarily copy its count into a classical register K. The CY marginal is independent of K, so the chain rule gives the exact identity
\[
I(Y:B\mid C)_{\mathcal K_\mu(\rho)}
=\sum_k\mu_k f_k-c_\mu,\qquad
c_\mu=I(Y:K\mid BC),\quad 0\le c_\mu\le H(\mu)\le\log_2(N+1).
\tag{G18.2}
\]
The flag is used only in the proof and is not supplied free to the receiver. For two count laws mu,nu, their 1-Wasserstein distance with cost |k-l| therefore controls the SAME-input functional:
\[
\boxed{\left|I(Y:B_\mu\mid C)-I(Y:B_\nu\mid C)\right|
\le\log_2(3N)W_1(\mu,\nu)+\max\{H(\mu),H(\nu)\}.}
\tag{G18.3}
\]
Proof: couple the counts, average G18.1, and use |c_mu-c_nu| <= max(H(mu),H(nu)). In particular the entropy penalty is a maximum, not a sum.

## G18.2 An explicit Stein bound, including its constant

We use the standard normal Stein equation
\[
f_h'(w)-wf_h(w)=h(w)-\mathbb E h(Z),\qquad Z\sim\mathsf N(0,1).
\]
For a 1-Lipschitz test h, the solution satisfies ||f_h''||_infinity <= 2. This is the primary-source estimate in Nathan Ross, Fundamentals of Stein's method, Probability Surveys 8 (2011), Lemma 2.5(2), arXiv:1109.1880. Smooth approximation justifies using all Lipschitz tests. The following third-moment calculation is given explicitly; it is not an invocation of that paper's different fourth-moment Theorem 3.2.

Let X_i be independent centered real random variables with sum_i v_i=1, v_i=E X_i^2, and let W=sum_i X_i and W_i=W-X_i. Independence and Taylor's formula imply
\[
\mathbb E[Wf_h(W)]
=\sum_i v_i\mathbb E f_h'(W_i)+R,
\qquad |R|\le\frac{\|f_h''\|_\infty}{2}\sum_i\mathbb E|X_i|^3.
\tag{G18.4}
\]
Moreover
\[
\left|\mathbb E f_h'(W)-\sum_i v_i\mathbb E f_h'(W_i)\right|
\le\|f_h''\|_\infty\sum_i v_i\mathbb E|X_i|
\le2\sum_i\mathbb E|X_i|^3.
\tag{G18.5}
\]
The last inequality follows from E|X_i| <= sqrt(v_i) and v_i^(3/2) <= E|X_i|^3. Taking the supremum over 1-Lipschitz h gives
\[
W_1(W,Z)\le3\sum_i\mathbb E|X_i|^3.
\tag{G18.6}
\]
Now K~Bin(N,p), 0<p<1, mu=Np, sigma^2=Np(1-p), and X_i=(Bernoulli(p)-p)/sigma. Their absolute third moments sum to
\[
\sum_i\mathbb E|X_i|^3
=\frac{p^2+(1-p)^2}{\sqrt{Np(1-p)}}.
\]
Rescaling G18.6 yields the uniform unnormalized bound
\[
\boxed{W_1(K,\mu+\sigma Z)\le3[p^2+(1-p)^2]\le3.}
\tag{G18.7}
\]
No regularity of an unknown quantum entropy profile was used.

## G18.3 A positive quantum channel driven by one Gaussian variable

Let clip(x)=min(N,max(0,x)), and choose nearest-integer rounding (ties have Gaussian probability zero). Define
\[
G=\operatorname{round}(\operatorname{clip}(Np+\sqrt{Np(1-p)}Z)),
\qquad g_{N,p}(k)=\Pr(G=k).
\]
The endpoint probabilities and interior probabilities are explicit normal-CDF differences:
\[
g_0=\Phi((1/2-Np)/\sigma),\quad
g_N=1-\Phi((N-1/2-Np)/\sigma),
\]
\[
g_k=\Phi((k+1/2-Np)/\sigma)-\Phi((k-1/2-Np)/\sigma),\quad 1\le k<N.
\tag{G18.8}
\]
These form a positive normalized count law. Because clipping is 1-Lipschitz, fixes K, and rounding moves its argument by at most 1/2, G18.7 and the triangle inequality give
\[
W_1(K,G)\le c_p:=3[p^2+(1-p)^2]+\tfrac12\le\tfrac72.
\tag{G18.9}
\]
Define the actual CPTP comparison channel
\[
\mathcal G_{N,p}=\sum_{k=0}^Ng_{N,p}(k)\mathcal F_{N,k}
=\int_{\mathbb R}\frac{e^{-z^2/2}}{\sqrt{2\pi}}
\mathcal F_{N,\operatorname{roundclip}(Np+\sigma z)}\,dz.
\tag{G18.10}
\]
This retains the full operator-valued physical shell channel. Only a one-dimensional classical noise statistic is put in continuous form; this is not a bosonic Gaussian-state approximation.

Since N_p^(tensor N)=sum_k Bin(N,p)(k) F_(N,k), G18.3 gives, for ALL compatible quantum extensions,
\[
\boxed{|I(Y:B_p\mid C)-I(Y:B_{\mathcal G}\mid C)|\le L_N(p),}
\tag{G18.11}
\]
\[
L_N(p):=c_p\log_2(3N)+\log_2(N+1).
\]
For a fixed input tau with its full purifier R, t=2I(R:B)-3S(R). Therefore
\[
\boxed{|t_{N,p}(\tau)-t_{\mathcal G_{N,p}}(\tau)|\le Z_N(p):=2L_N(p)
\le7\log_2(3N)+2\log_2(N+1).}
\tag{G18.12}
\]
For the conditional score on a pure CWA, T18.4 gives instead
\[
|t_{N,p}(A\mid C)-t_{\mathcal G_{N,p}}(A\mid C)|\le4L_N(p).
\tag{G18.13}
\]
These bounds hold before optimization, including at singular and entangled inputs. They concern information functionals, not trace or diamond distance between the channels. The complete true environments of the two channels may differ; purity and compatible Bob-side functionals are used to compare them safely.

The same constant also controls conditional mutual information in the TRUE WHOLE ENVIRONMENT. For the same input rho_CYA, choose W with CYWA pure. After either channel's complete Stinespring dilation, purity and the chain rule give
\[
\begin{aligned}
I(Y:E\mid C)
&=S(Y\mid C)+S(Y\mid WB)\\
&=S(Y\mid C)+S(Y\mid W)-I(Y:B\mid W).
\end{aligned}
\tag{G18.13a}
\]
The first two terms are channel independent. Apply G18.11 with conditioning W to obtain
\[
\boxed{|I(Y:E_p\mid C)-I(Y:E_{\mathcal G}\mid C)|\le L_N(p).}
\tag{G18.13b}
\]
This compares scalar information quantities calculated with their own complete true environments. It does not align those environments' supports or claim finite cross-environment relative entropy. The same purification identity upgrades T18.2 to complementary-channel conditional mutual information with its unchanged H(D) constant.

## G18.4 Uniform reduction of the joint optimization gap

For even n, let A_n be the complete n-spin singlet. Define a_n^G as the maximum of t for G_(n,p) on A_n. Define b_n^G on A_n tensor A_n with TWO INDEPENDENT Gaussian count variables and full joint reference. This is not the full A_(2n) domain.

The one-block statewise bound proves |a_n-a_n^G| <= Z_n. To compare joint states, replace one block channel at a time. In each step apply G18.11 with the other Bob block as the compatible conditioning C, and R as Y. The unchanged I(R:C) cancels, so each replacement changes t by at most Z_n, even for joint entangled inputs. Hence
\[
|b_n-b_n^G|\le2Z_n(p),\qquad
\boxed{|\mathcal G_n-\mathcal G_n^G|\le4Z_n(p),\quad
\mathcal G_n^G:=b_n^G-2a_n^G.}
\tag{G18.14}
\]
In particular the known error has normalized size O(log(n)/n), with an explicit summable dyadic tail. Since log(3*2^j*n)=log(3n)+j and log(2^j*n+1) <= log(n+1)+j,
\[
\sum_{j=0}^\infty\frac{Z_{2^jn}(p)}{2^jn}
\le\frac{14\log_2(3n)+4\log_2(n+1)+18}{n}.
\tag{G18.15}
\]
Only this approximation error is summed here. The unknown gain itself has not been bounded.

There is a rigorous conditional interface to the round's desired buffered theorem. If a new proof establishes
\[
b_n^G(p)\le2a_n^G(q_\delta)+r^G_I(n,\delta),
\]
then G18.12-14 give
\[
\boxed{b_n(p)\le2a_n(q_\delta)+r^G_I(n,\delta)
+2Z_n(p)+2Z_n(q_\delta).}
\tag{G18.16 CONDITIONAL}
\]
The existence of a useful r^G_I is not proved. Count fluctuations and their canonical mixture penalty are therefore removable at a rigorously summable cost, while the coherent joint compatibility INSIDE the operator-valued shells remains the central missing estimate.

## Audit and sources

The derivative estimate was read in the original Ross PDF (Lemma 2.5(2), Theorem 3.1). The leave-one-out calculation, rounding, quantum-memory interface, and constants were independently checked by the kernel and adversarial branches. The shell coupling is additionally checked on exact physical four-spin reference states in verification/verify_error_transport.py. These analytic Gaussian bounds do not depend on a numerical test at p=1/5.

Primary source: Nathan Ross, Fundamentals of Stein's method, Probability Surveys 8 (2011), 210-293, https://arxiv.org/abs/1109.1880 and https://arxiv.org/pdf/1109.1880 . Related microcanonical channel literature is discussed separately; no theorem about iid input states is silently upgraded to this arbitrary-input statement.


\clearpage

# A18 - 低熵高效仪器、平坦量子记忆正规形与有限近最优性

全部熵和相对熵以 bit 为单位；自然对数写作 ln。本文给出有限、带显式误差的工具定理，不宣称最终 buffered converse 或 tight rate 已闭合。主要结论 A18.1-A18.9 适用于一般有限维信道，故仍需另一个利用实际退极化权重的物理不等式。

## A18.1 对象及局部重优化信用

设 K:A\ensuremath{\to}B 为 CPTP，V:A\ensuremath{\to}BE 是其完整 Stinespring 等距嵌入。对输入 τ_A 和完整纯化 R，记
\[
\ell_K(\tau)=I(R:E),\qquad
t_K(\tau)=2S(B)-2S(E)-S(A)=S(A)-2\ell_K(\tau),
\]
\[
a(K)=\max_\sigma t_K(\sigma),\qquad
\delta_K(\tau)=a(K)-t_K(\tau)\ge0.
\tag{A18.1}
\]
纯输入有 t=0，故 a(K)\ensuremath{\ge}0。对任意外部扩张 ρ_UA 和兼容外部条件 C，定义
\[
t_K(A|CU)=2S(B|CU)-2S(E|CU)-S(A|CU),
\]
\[
d_K(U|C)=t_K(A|CU)-t_K(A|C)
=I(U:A|C)+2I(U:E|C)-2I(U:B|C).
\tag{A18.2}
\]
C 为空时记 d_K(U)。全篇中的 A、B、E 不同时作为可复制的量子系统保留：涉及输入 A 的量在施加 V 前计算，其余在同一兼容实验施加 V 后计算。

## A18.2 高效仪器丢失的任意条件信息至多为记录熵

**定理。** 令 {F_z:U\ensuremath{\to}Q} 为高效量子仪器，即每个记录恰一个 Kraus 算子，Σ_z F_z†F_z=I。保留完整经典记录 Z：
\[
\mathcal D(\rho_U)=\sum_z|z\rangle\langle z|_Z\otimes F_z\rho_UF_z^\dagger.
\tag{A18.3}
\]
对任意 ρ_CUY，令 p_z=Tr(F_zρ_UF_z†)。则
\[
\boxed{0\le I(U:Y|C)-I(ZQ:Y|C)\le H(p).}
\tag{A18.4}
\]

**证明。** 取 W 使 C U Y W 纯。采用真正 Stinespring
\[
W_{\mathcal D}|\psi\rangle_U
=\sum_z|z\rangle_Z|z\rangle_F\otimes F_z|\psi\rangle_Q.
\]
链式法则和等距不变性给信息损失恰为 I(F:Y|CZQ)，非负。最终 C Y W Z Q F 纯，CMI 对偶给
\[
I(F:Y|CZQ)=I(F:Y|W).
\]
因为 Z 被保留，丢弃 ZQ 后 FYW 严格为 cq 态：Σ_z p_z|z\ensuremath{\rangle}\ensuremath{\langle}z|_F\ensuremath{\otimes}ρ_YW^z。因此
\[
I(F:Y|W)=H(F|W)-H(F|YW)\le H(F|W)\le H(F)=H(p).
\]
两个经典条件熵非负；最后一步来自条件熵的次可加性。即得 A18.4。不存在对全部量子态做经典化的假设。□

若不保留完整 Z，或者每个记录有未保留的多个 Kraus 分支，则 F 不再只由该记录的复制寄存器构成，本定理的 H(p) 界不能直接使用。

## A18.3 倾斜条件得分的锐利记录成本

将 A18.4 分别应用于 Y=A、B、E。令相应信息损失为 L_A,L_B,L_E。由于 K 及 K^c 在 A 上局部作用，条件 DPI 又给
\[
0\le L_B,L_E\le L_A\le H(p).
\]
所以
\[
d_K(U|C)-d_K(ZQ|C)=L_A+2L_E-2L_B,
\]
\[
\boxed{-H(p)\le d_K(U|C)-d_K(ZQ|C)\le3H(p).}
\tag{A18.5}
\]
等价地，t_K(A|CU) 的变化满足同一界。常数的方向很重要，Bob 项的损失带负号。

一般信道中两端均能达到：K=id 时 d=-I(U:A|C)，完全替换信道且真环境保留 A 时 d=3I(U:A|C)。取在 Schmidt 基进行保留结果的 rank-one 仪器，原纯纠缠的量子互信息比测量后恰多 H(p)，得到 -H(p) 和 +3H(p)。这些只是一般信道常数校准，不是原目标区间的退极化反例。

## A18.4 显式谱仪器：高概率分支的量子记忆边缘精确平坦

令 D=dim U，ρ_U 为任意密度矩阵，0<η,κ 且 η+κ\ensuremath{\le}1/2。令 P_0 是特征值小于 η/D 的谱投影；其概率 q_0\ensuremath{\le}η。将其余正特征值按比值 1+κ 分箱，每箱最大/最小特征值\ensuremath{\le}1+κ。非空高谱箱数 v 可取满足
\[
v\le 1+\left\lceil\frac{\ln(D/\eta)}{\ln(1+\kappa)}\right\rceil.
\tag{A18.6}
\]
对高谱箱 P_j，设其最小实际特征值为 α_j>0、维数为 d_j。定义
\[
F_{j,+}=\sqrt{\alpha_j}\,P_j\rho_U^{-1/2},
\qquad F_{j,-}=(P_j-F_{j,+}^\dagger F_{j,+})^{1/2}.
\tag{A18.7}
\]
逆只在正支撑上取。再取 F_0=P_0，包括零特征值支撑上的任意补全。所有算子满足 ΣF_z†F_z=I。因此它们组成真正的高效仪器，不是单独付范数成本的非 TP 滤波器。

成功分支 z=(j,+) 的非归一化 U 边缘为
\[
F_{j,+}\rho_UF_{j,+}^\dagger=\alpha_jP_j.
\]
其概率 p_{j,+}=α_jd_j，归一化后量子记忆严格等于 P_j/d_j。设 q_j=Tr(P_jρ_U)，由谱箱比值
\[
p_{j,+}\ge\frac{q_j}{1+\kappa}.
\]
因此全部失败记录 {0,(j,-)} 的总概率 e 满足
\[
\boxed{e\le\eta+\frac{\kappa}{1+\kappa}\le\eta+\kappa.}
\tag{A18.8}
\]

把记录视为箱 J 与成功/失败位 S，则
\[
H(Z)=H(J,S)\le\log(v+1)+h_2(e)
\le\log(v+1)+h_2(\eta+\kappa)=:H_*.
\tag{A18.9}
\]
只用了失败位的平均概率与 h_2 的凹性，未对每个分支单独用最坏概率界。其余外部系统（C、完整纯化、另一块全部环境等）全部保留。

## A18.5 量子条件得分及重优化信用的平坦记忆正规形

先记录任意扩张的普适界
\[
|t_K(A|U)|\le3S(\tau_A)\le3\log\dim A.
\tag{A18.10}
\]
证明可由 Round17 的 d_K(U)\ensuremath{\le}3ℓ 得上界 t+d\ensuremath{\le}S+ℓ\ensuremath{\le}3S；纯化对偶 t(A|U)=-t(A|W) 给下界。也可逐项展开纯态熵得同一结果。将 CU 视为整体条件系统，同界适用。

对 A18.4 的仪器，令 ρ^z_CA Q 为归一化后状态，p_z 为概率。因为仪器局部作用于 U，Σ_z p_zρ^z_CA=ρ_CA。保留经典记录后的条件熵精确平均，A18.5 给
\[
t_K(A|CU)\le\sum_zp_zt_K(A|CQ)_{\rho^z}+3H_*.
\]
失败总权重\ensuremath{\le}e，故
\[
\boxed{
t_K(A|CU)\le
\sum_{z\in\mathrm{good}}p_z t_K(A|CQ)_{\rho^z}
+3e\log\dim A+3H_*.
}
\tag{A18.11}
\]
good 分支的 Q 边缘严格平坦，量子相关全部保留，没有声称 CQ 系统经典化。

C 为空时，令 τ_A^z=Tr_Qρ_AQ^z、δ_z=a(K)-t_K(τ_A^z)。经典 ensemble 恒等式给
\[
d_K(Z)=\sum_zp_zt_K(\tau_A^z)-t_K(\tau_A)
=\delta_K(\tau_A)-\sum_zp_z\delta_z.
\]
再用互信息链式法则 d_K(ZQ)=d_K(Z)+Σ_zp_zd_K(Q)_{ρ^z}，得到保留局部信用的精确平均式
\[
d_K(ZQ)-\delta_K(\tau_A)
=\sum_zp_z[d_K(Q)_{\rho^z}-\delta_z].
\tag{A18.12}
\]
从而
\[
\boxed{
d_K(U)-\delta_K(\tau_A)
\le\sum_{z\in\mathrm{good}}p_z
[d_K(Q)_{\rho^z}-\delta_K(\tau_A^z)]
+3e\log\dim A+3H_*.
}
\tag{A18.13}
\]
这里用了 a(K)\ensuremath{\ge}0：失败分支 d-δ=t(A|Q)-a(K)\ensuremath{\le}3log dim A。因此罕见分支的坏信用只按概率支付，未对各 δ_z 作次线性假设。

式 A18.13 的左端就是 t_K(A|U)-a(K)，故这一正规形确实保留了“量子条件得分对合法局部最大值的超额”。它只规整量子记忆的边缘谱，不控制其条件相关。

## A18.6 实际 n-qubit 内部 Bob 记忆的显式对数成本

在本任务中 U=B_2，D\ensuremath{\le}2^n，dim A\ensuremath{\le}2^n。取 n\ensuremath{\ge}4，η=κ=n^(-2)。则 e\ensuremath{\le}2/n²。由 ln(1+κ)\ensuremath{\ge}κ/2 及 2ln n\ensuremath{\le}n ln2，
\[
v+1\le4n^3,
\qquad H_*\le2+3\log n+h_2(2/n^2).
\]
因此 A18.11/A18.13 的总正规形误差不超过
\[
\boxed{
E_n=9\log n+6+3h_2(2/n^2)+6/n.
}
\tag{A18.14}
\]
这是一条所有相关输入、所有原噪声 p 一致成立的技术误差，不使用未知 Q 或泄漏收敛模。沿 dyadic 尺度 E_n/n 可求和。

但是 good 分支的 Q 维数仍可指数大；平坦边缘绝不意味着经典记忆、可分态或与 A 解耦。最大纠缠态的记忆边缘本来就平坦，它在本规约中可以完全不变。这是必须保留的失效边界。

## A18.7 作为合法 Bob 后处理的近最优保持

令 L:A\ensuremath{\to}B 是任意信道，完整参考 R，D 是 A18.3 的高效仪器作用于 Bob 的一个子系统 U⊂B；Bob 保留 ZQ 和其余输出。新信道为 L'=D\ensuremath{\circ}L，真互补包括旧环境与仪器复制寄存器 F。

输入熵不变，并且 t_L(τ)=2I(R:B)-3S(τ)。由 A18.4，
\[
\boxed{0\le t_L(\tau)-t_{L'}(\tau)\le2H_\tau(Z).}
\tag{A18.15}
\]
对所有输入由数据处理有 a(L')\ensuremath{\le}a(L)。若 τ 是 L 的 ε-近最优输入，则
\[
\boxed{a(L')-t_{L'}(\tau)\le\varepsilon+2H_\tau(Z).}
\tag{A18.16}
\]
同时
\[
0\le a(L)-a(L')\le\varepsilon+2H_\tau(Z).
\tag{A18.17}
\]
当 D 用 τ 在 Bob 子系统的边缘谱构造，以上是合法的输入依赖分析选择：固定 τ 后 D 是一个固定 CPTP 后处理。它不是协议免费获知 τ，也没有把仪器环境免费发送给 Bob。

特别取 L=K\ensuremath{\otimes}K、U=B2，τ 为原联合近最优输入，则新信道 K\ensuremath{\otimes}(D_τK) 在同一 A_n\ensuremath{\otimes}A_n 域上，最大值和见证误差只改变 O(log n)。且 a(D_τK)\ensuremath{\le}a(K)，所以一旦对这种正规形见证证明合法的非对称局部 converse，就能支付回原任务的对数误差。

## A18.8 不能偷换的输入／输出分解

本仪器给 A1 边缘一个真正 ensemble：Σ_zp_zτ_A1^z=τ_A1。因此 A18.12 的局部信用完全合法。但它没有给原 A1A2 输入一个可直接沿原 K\ensuremath{\otimes}K 前向计算的同一 ensemble。一般 Bob 后选态不等于 K 作用在其状态参考 Petz posterior 上。

若采用完整联合 Bob 后处理 A18.7，则需要使用新信道 K\ensuremath{\otimes}D_τK 及其真互补 E1E2F。不能只把 Bob 换成 ZQ 而在互补中遗漏 F。纯化的不同记录之间仍可有相干；只有相应丢弃后的 Z 边缘严格经典。

## A18.9 尚未闭合的平坦记忆比较

以上已把内部量子记忆的任意谱规整为多项式数的平坦边缘分支，总代价显式 O(log n)，同时保留局部重优化信用及罕见分支权重。它没有证明 good 分支中的 d_K(Q)-δ_K(τ_A^z) 小，也没有支付原因果式的其余 T_caus 项。

需要的新增物理输入仍是：真实退极化重数核、有限近最优性及合法局部重优化，如何限制这些平坦记忆条件态的有符号贡献。单独声称“边缘平坦，所以普通 BKM 最优性会自动量子放大”是不成立的证明步骤。

最终 buffered r_I、真实正部面积预算、新容量数值区间和解析 tight rate 全部 OPEN。

## A18.10 实际模型的平坦记忆障碍：仅保留局部信用仍不够

本节反驳一个过强的后续候选：“对所有平坦边缘量子记忆 Q，d_K(Q)-δ_K(τ_A) 都是 o(n)”。它在实际 K_(n,p) 上已有线性反例；它不覆盖“内部可达且联合近最优”的额外假设。

令 d_n=dim A_n=Cat_(n/2)、ω_n=I/d_n，并令 Q 与 A_n 为最大纠缠纯态，故 Q 边缘也严格平坦。纯化对偶给
\[
t_{K_{n,p}}(A_n|Q)=-t_{n,p}(\omega_n),
\]
\[
d_{K_{n,p}}(Q)-\delta_{K_{n,p}}(\omega_n)
=-t_{n,p}(\omega_n)-a_n(p).
\tag{A18.18}
\]
记 c_n=n-log d_n。由 Round17 A21 的实际 Pauli 相对熵展开
\[
t_{n,p}(\omega_n)\le n[1-2h_4(p)]+3c_n,
\quad c_n\le2\log(n+1),\quad a_n(p)\le\log d_n=n-c_n.
\]
代入 A18.18 得
\[
d(Q)-\delta(\omega_n)
\ge2n[h_4(p)-1]-2c_n.
\tag{A18.19}
\]
在整个参数区间 p\ensuremath{\in}[3/14,1/4) 上，h_4 单调且
\[
h_4(3/14)=\log14-\frac{11}{14}\log11>\frac{15}{14}.
\]
最后不等式等价于严格整数证书 14^14>2^15·11^11。因此对所有偶数 n\ensuremath{\ge}256，
\[
\boxed{
d(Q)-\delta(\omega_n)>
\frac n7-4\log(n+1)>0.
}
\tag{A18.20}
\]
n=256 时用 log257<9 和 256/7>36，之后 log(n+1)/n 严格递减即可。

与此同时，对 Q 的任何经典测量 X，诱导的是同一 ω_n 的合法 input ensemble，故恒有
\[
d_K(X)-\delta_K(\omega_n)=\sum_xp_xt_K(\sigma_x)-a_n\le0.
\tag{A18.21}
\]
由此可见，即使量子记忆边缘精确平坦，全部经典 ensemble 检验加局部重优化信用，仍然不能一般地推出量子条件比较。平坦记忆正规形必须与真实内部可达性及联合近最优性共同使用。

## A18.11 量子放大的模频率接口：只是一阶局部诊断

令 τ>0 在其支撑 P 上正定。自然对数 BKM 二次型为
\[
g_\tau(X)=\int_0^\infty\operatorname{Tr}
X^\dagger(\tau+sI)^{-1}X(\tau+sI)^{-1}ds.
\tag{A18.22}
\]
它也定义于任意复矩阵 X；X Hermitian 时是 -S 的 Hessian（除以 ln2）。对 r>0 定义偏斜模频率核
\[
g^{(r)}_\tau(X)=\int_0^\infty\operatorname{Tr}
X^\dagger(r\tau+sI)^{-1}X(\tau+sI)^{-1}ds.
\tag{A18.23}
\]
在 τ 特征基中系数为 [ln(rλ_i)-ln λ_j]/(rλ_i-λ_j)，相等时取连续极限。因为左右乘法由同一 τ 的函数组成，二次型为实非负。

若辅助边缘 ζ=Σ_α z_α|α\ensuremath{\rangle}\ensuremath{\langle}α|>0，H=[H_αβ] 为 UA 上任意 Hermitian 扰动，则逐块展开 resolvent，并以 s=z_βu 换元，得
\[
\boxed{
g_{\zeta\otimes\tau}(H)
=\sum_{\alpha,\beta}\frac1{z_\beta}
g^{(z_\alpha/z_\beta)}_\tau(H_{\alpha\beta}).
}
\tag{A18.24}
\]
同样公式适用于 id\ensuremath{\otimes}K 及 id\ensuremath{\otimes}K^c 后的二次型。

因此，对固定参考 τ，普通最大点 Hessian只检验 r=1；非平坦辅助参考的量子放大还检验所有出现的 z_α/z_β。对于 ζ=I/m，全部模频率恰为1，但必须仍逐一处理量子矩阵块。

若 τ 是精确 t 最大点，则对所有无迹 Hermitian X，
\[
g_\tau(X)+2g_{K^c\tau}(K^cX)-2g_{K\tau}(KX)\le0.
\tag{A18.25}
\]
对任意无迹复 X 写 X=H+iJ，K 保持伴随，而 BKM 自伴实结构使二次型交叉项抵消，所以相同不等式对无迹复 X 成立。因此当 ζ=I/m 且 H 的辅助边缘和 A 边缘均为0时，A18.24 给出在乘积点 ζ\ensuremath{\otimes}τ 的量子相关方向上非正 Hessian。

这只是乘积参考点处的局部必要条件。沿从 ζ\ensuremath{\otimes}τ 到真实相关态的仿射路径，中间参考一般非乘积，A18.24 的分块简化不再成立。A18.10 的线性障碍也说明“边缘平坦”本身不能替代沿全路径成立的比较。本文没有将该 Hessian 诊断升级为非线性完整信道序。

## A18.12 有限近最优性对受控相对方向的无最小特征值曲率界

本节将精确最大点的 BKM 必要条件推广到有限 ε-近最优输入，但不声称这已足够量子放大。取 τ 在其支撑 P 上正定、a(K)-t_K(τ)\ensuremath{\le}ε。令 X=X†、TrX=0、X=PXP，并满足相对支配条件
\[
-\tau\preceq X\preceq\tau.
\tag{A18.26}
\]
定义自然对数曲率缺陷
\[
C_\tau(X)=g_\tau(X)+2g_{K^c\tau}(K^cX)-2g_{K\tau}(KX).
\tag{A18.27}
\]
所有输出逆均在各自支撑内取，故不使用 p≠q 环境参考之间的相对熵。

**定理。** 对任意 0<h<1，
\[
\boxed{
C_\tau(X)\le\frac{2\varepsilon\ln2}{h^2}
+\frac{5h}{1-h}g_\tau(X).
}
\tag{A18.28}
\]
特别对 0<ε\ensuremath{\le}1/8，取 h=ε^(1/3)，得到
\[
\boxed{C_\tau(X)<12\varepsilon^{1/3}.}
\tag{A18.29}
\]
ε=0 时 h\ensuremath{\to}0 恢复 Cτ(X)\ensuremath{\le}0。

**证明。** 由 A18.26，τ_s=τ+sX 在 |s|<1 合法，且
\[
(1-|s|)\tau\preceq\tau_s\preceq(1+|s|)\tau.
\]
CP 性使同样的相对支配适用于 Kτ_s 和 K^cτ_s。若正矩阵 A\ensuremath{\ge}cB，则 resolvent 逆序和张量积正序给 g_A(Y)\ensuremath{\le}g_B(Y)/c。由此对三个 BKM 二次型均有
\[
\frac1{1+|s|}g_\omega(Y)
\le g_{\omega+sY}(Y)
\le\frac1{1-|s|}g_\omega(Y).
\]
因此
\[
C_{\tau_s}(X)\ge C_\tau(X)
-\frac{|s|}{1-|s|}
[g_\tau(X)+2g_{K^c\tau}(K^cX)+2g_{K\tau}(KX)].
\]
由相对熵 DPI 二阶微分得到 BKM 单调性 g_Kτ(KX),g_Kcτ(KcX)\ensuremath{\le}g_τ(X)，故 |s|\ensuremath{\le}h 时
\[
C_{\tau_s}(X)\ge C_\tau(X)-\frac{5h}{1-h}g_\tau(X).
\]
令 f(s)=t_K(τ_s)。则 f''(s)=C_(τ_s)(X)/ln2。有限最大值给 f(h)+f(-h)-2f(0)\ensuremath{\le}2ε。使用精确三角核积分
\[
f(h)+f(-h)-2f(0)
=\frac1{\ln2}\int_{-h}^{h}(h-|s|)C_{\tau_s}(X)ds
\]
即得 A18.28。

最后，X=τ^(1/2)Hτ^(1/2)、H=H†、||H||∞\ensuremath{\le}1。对 τ 的特征值 a,b，标量不等式
\[
\frac{\ln a-\ln b}{a-b}\le\frac12(a^{-1}+b^{-1})
\]
由 sinh y\ensuremath{\ge}y 得到。对 Hermitian X 的矩阵元求和，
\[
g_\tau(X)\le\operatorname{Tr}X\tau^{-1}X
=\operatorname{Tr}\tau H^2\le1.
\]
取 h=ε^(1/3)\ensuremath{\le}1/2，A18.28 右端\ensuremath{\le}(2ln2+10)ε^(1/3)<12ε^(1/3)。□

该界没有 min eigenvalue、rank 或输入维数因子，但其方向必须由 τ 相对支配。它不自动控制支持旋转方向，也不控制相关量子参考沿整条路径的曲率。将这种有限曲率界逐块放大到指数维量子记忆时，还必须给出全矩阵块的加权控制，不能将标量 12ε^(1/3) 无条件逐项相加。

**利用对称扰动可将有限误差改进为平方根。** 对同样 τ、X 和任意 0<h<1，实际成立
\[
\boxed{
C_\tau(X)\le\frac{2\varepsilon\ln2}{h^2}
+\frac{h^2}{(1-h^2)^2}g_{K\tau}(KX).
}
\tag{A18.30}
\]
因此当 0<ε\ensuremath{\le}1/16，h=ε^(1/4) 给出
\[
\boxed{C_\tau(X)<4\sqrt\varepsilon.}
\tag{A18.31}
\]

证明 A18.30：对三个输出中的任意一对 ω,Y（±Y\ensuremath{\le}ω），令 R_t=(ω+tI)^-1、A_t=R_t^(1/2)YR_t^(1/2)，则 A_t Hermitian 且 ||A_t||∞\ensuremath{\le}1。resolvent 恒等式及循环迹给
\[
g_{\omega+sY}(Y)=\int_0^\infty
\operatorname{Tr}[A_t^2(I+sA_t)^{-2}]dt.
\]
逐个特征值 a\ensuremath{\in}[-1,1] 使用
\[
\frac12[(1+sa)^{-2}+(1-sa)^{-2}]
=\frac{1+s^2a^2}{(1-s^2a^2)^2}
\in\left[1,1+\frac{3s^2}{(1-h^2)^2}\right],\quad |s|\le h,
\]
得到
\[
2g_\omega(Y)\le g_{\omega+sY}(Y)+g_{\omega-sY}(Y)
\le2g_\omega(Y)+\frac{6s^2}{(1-h^2)^2}g_\omega(Y).
\]
对 C 的正输入项和正环境项使用下界，对负 Bob 项使用上界：
\[
C_{\tau_s}(X)+C_{\tau_{-s}}(X)
\ge2C_\tau(X)-\frac{12s^2}{(1-h^2)^2}g_{K\tau}(KX).
\]
对称三角核积分中 ∫_0^h(h-s)s²ds=h⁴/12，故
\[
2\varepsilon\ge f(h)+f(-h)-2f(0)
\ge\frac{h^2}{\ln2}C_\tau(X)
-\frac{h^4}{\ln2(1-h^2)^2}g_{K\tau}(KX).
\]
整理即 A18.30。由于 g_Kτ(KX)\ensuremath{\le}1、h²=√ε\ensuremath{\le}1/4，右端系数\ensuremath{\le}2ln2+16/9<4，得到 A18.31。□

平方根界仍是支持内、相对支配方向上的局部必要条件；它没有消除 A18.24 的量子放大量词，更没有完成非线性内部因果补偿。

## A18.13 高斯矩阵级数把有限曲率误差提升到任意维平坦量子记忆

下面不逐个矩阵块支付 A18.30 的常数误差。利用全部块的共同相对正性，可以把量子记忆维数因子替换为输入支撑维数的对数。唯一调用的外部定理是 Tropp 的 matrix Gaussian series tail inequality，Theorem 4.1、Eq.(4.4)；其余计算在此给出。

设 τ_A 的支撑维数为 d，δ=a(K)-t_K(τ)；令 U 的维数为 m、ω=I_U/m\ensuremath{\otimes}τ。取 H=H†，满足
\[
\operatorname{Tr}_A H=0,\qquad \operatorname{Tr}_U H=0,
\qquad-\omega\preceq H\preceq\omega.
\tag{A18.32}
\]
所有输入算子限制到 supp τ；输出也各自限制到 Kτ、K^cτ 的支撑。定义放大曲率与 Bob metric
\[
\mathfrak C_\omega(H)=g_\omega(H)
+2g_{(\mathrm{id}\otimes K^c)\omega}((\mathrm{id}\otimes K^c)H)
-2g_{(\mathrm{id}\otimes K)\omega}((\mathrm{id}\otimes K)H),
\]
\[
\mathfrak g_B(H)=g_{(\mathrm{id}\otimes K)\omega}((\mathrm{id}\otimes K)H).
\tag{A18.33}
\]
这些 metric 仍用自然对数，与 A18.22 一致。取任意 0<η<1，令
\[
L^2=2\ln(2d/\eta).
\]
则对任意 0<h<1，
\[
\boxed{
\mathfrak C_\omega(H)
\le\frac{2\delta\ln2\,L^2}{h^2}
+\frac{h^2}{(1-h^2)^2}\mathfrak g_B(H)
+3\eta(L^2+2).
}
\tag{A18.34}
\]
特别，\(\mathfrak g_B(H)\le g_\omega(H)\le1\)。式 A18.34 不含 m 或最小非零特征值。

**证明：建立矩阵级数。** 在 U 的任意正交基写 H=[H_ab]，定义
\[
C=m(I_U\otimes\tau^{-1/2})H(I_U\otimes\tau^{-1/2}).
\]
由 A18.32，C=C† 且 ||C||∞\ensuremath{\le}1。取如下 Hermitian、无迹的 A 方向：
\[
X_{aa}=\sqrt m H_{aa},\quad
X_{ab}^{\mathrm R}=\sqrt{2m}\,\frac{H_{ab}+H_{ab}^\dagger}{2},\quad
X_{ab}^{\mathrm I}=\sqrt{2m}\,\frac{H_{ab}-H_{ab}^\dagger}{2i}\quad(a<b).
\tag{A18.35}
\]
每个方向无迹来自 Tr_A H=0，而非单独假设块无迹。以单指标 i 记这些方向，令 A_i=τ^(-1/2)X_iτ^(-1/2)。非交换平方也恰好满足
\[
\begin{aligned}
\sum_iA_i^2
&=\frac1m\left[\sum_aC_{aa}^2+
2\sum_{a<b}\big((\operatorname{Re}C_{ab})^2+(\operatorname{Im}C_{ab})^2\big)\right]\\
&=\frac1m\sum_{a,b}C_{ab}C_{ba}
=\frac1m\operatorname{Tr}_U C^2\preceq I_A.
\end{aligned}
\tag{A18.36}
\]
这里用 2[(Re Z)^2+(Im Z)^2]=ZZ†+Z†Z，不要求块相互 commute。

令 {γ_i} 为独立实标准高斯，Z=Σ_iγ_iA_i、X_γ=Σ_iγ_iX_i=τ^(1/2)Zτ^(1/2)。平坦块公式 A18.24、实虚部分解及 Eγ_iγ_j=δ_ij 给出三个精确二阶矩恒等式，例如
\[
\mathbb E g_\tau(X_\gamma)=g_\omega(H),\quad
\mathbb E g_{K\tau}(KX_\gamma)=\mathfrak g_B(H),\quad
\mathbb E C_\tau(X_\gamma)=\mathfrak C_\omega(H).
\tag{A18.37}
\]
这一步保留完整量子块，不是随机测量或把 U 经典化。

**证明：截断高斯尾。** Tropp Theorem 4.1 在固定 Hermitian 系数且 ||ΣA_i²||\ensuremath{\le}1 时给
\[
\Pr(\|Z\|_\infty>u)\le2d\,e^{-u^2/2}.
\]
因此选定 L 后
\[
\mathbb E[\|Z\|_\infty^2\,1_{\{\|Z\|>L\}}]
\le L^2\eta+\int_{L^2}^{\infty}2d\,e^{-v/2}dv
=\eta(L^2+2).
\tag{A18.38}
\]
在 good 事件 ||Z||\ensuremath{\le}L 上，Y_γ=X_γ/L 满足 -τ\ensuremath{\le}Y_γ\ensuremath{\le}τ，故 A18.30 适用：
\[
C_\tau(X_\gamma)\le
\frac{2\delta\ln2\,L^2}{h^2}
+\frac{h^2}{(1-h^2)^2}g_{K\tau}(KX_\gamma).
\]
在其余事件上，DPI 和 A18.12 的 RLD 比较给
\[
C_\tau(X_\gamma)\le g_\tau(X_\gamma)+2g_{K^c\tau}(K^cX_\gamma)
\le3g_\tau(X_\gamma)\le3\|Z\|_\infty^2.
\]
对两事件分别按概率平均，metric 项非负，可以把 good 事件积分扩大为全部积分。结合 A18.37-38，得到 A18.34。最后 g_ω(H)\ensuremath{\le}Tr Hω^(-1)H=Tr ω C²\ensuremath{\le}1、BKM DPI 给 Bob 项界。□

这里的随机方向还可写成一个真正的合法局部输入 ensemble，而不是输出分支的假 posterior。对每个 good γ，使用两个等权合法输入 τ±(h/L)X_γ；对 bad 事件使用 τ 本身，并保留原高斯概率权重。每个正负对的平均就是 τ，故整个 ensemble 的 barycenter 严格为 τ。它只是用于局部重优化的分析性比较态，不声称该 ensemble 由测量原内部记忆得到。坏事件的二阶贡献按 A18.38 支付，而不是重新归一化后删除。

**量词与限度。** δ 是实际局部重优化亏损，可以很大；本定理没有从联合近最优性推断局部近最优性。d 仅为输入支撑维数，log d\ensuremath{\le}n，因此付出的 L²=O(n+ln(1/η))。但定理仍只控制平坦乘积参考处、相对支配方向上的曲率。下一节给一段有限相关路径的正确积分方式。

## A18.14 有限弱相关中的局部信用自动支付：不假设局部边缘近最优

取任意兼容 ρ_UA，其 U 边缘严格为 I_U/m，A 边缘为 τ。写 ω=I_U/m\ensuremath{\otimes}τ。假设存在 0<κ<1，
\[
-\kappa\omega\preceq\rho-\omega\preceq\kappa\omega.
\tag{A18.39}
\]
令 H=(ρ-ω)/κ，则 A18.32 成立。记
\[
j(\kappa)=\kappa+(1-\kappa)\ln(1-\kappa)>0,
\quad
\frac{\kappa^2}{2}\le j(\kappa)\le\frac{\kappa^2}{2(1-\kappa)}.
\tag{A18.40}
\]
后一个上下界直接由
j(κ)=κ²∫_0^1(1-v)/(1-κv)dv 得到。取 0<η<1、L²=2ln(2d/η)，并要求
\[
j(\kappa)L^2\le\frac1{16}.
\tag{A18.41}
\]
则有如下保留局部重优化信用的维数一致界：
\[
\boxed{
\begin{aligned}
d_K(U)_\rho-\delta_K(\tau)
\le{}&-\frac12\delta_K(\tau)
+\frac{64j(\kappa)^2L^2}{9\ln2}
+\frac{3j(\kappa)\eta(L^2+2)}{\ln2}\\
&+\frac{2\kappa^3}{3\ln2(1-\kappa^2)}.
\end{aligned}}
\tag{A18.42}
\]
特别，若 κ\ensuremath{\le}1/2 且 κ²L²\ensuremath{\le}1/16，则条件 A18.41 成立，正误差至多
\[
\frac{64\kappa^4L^2}{9\ln2}
+\frac{3\kappa^2\eta(L^2+2)}{\ln2}
+\frac{8\kappa^3}{9\ln2}.
\tag{A18.43}
\]
此处 U 维数完全不出现，也没有要求 τ 的 δ 小或在局部极大点。

**证明。** 固定边缘使
\[
d_K(U)=D(\rho\Vert\omega)
+2D((\mathrm{id}\otimes K^c)\rho\Vert(\mathrm{id}\otimes K^c)\omega)
-2D((\mathrm{id}\otimes K)\rho\Vert(\mathrm{id}\otimes K)\omega).
\]
令 ω_v=ω+vκH。相对熵沿仿射路径的 Hessian 积分（与 B18.34 同式，注意此处 g 用自然对数）给
\[
d_K(U)=\frac{\kappa^2}{\ln2}\int_0^1(1-v)\mathfrak C_{\omega_v}(H)dv.
\tag{A18.44}
\]
由 (1-vκ)ω\ensuremath{\le}ω_v\ensuremath{\le}(1+vκ)ω，BKM 关于参考的逆序单调性和齐次性，
\[
\begin{aligned}
\mathfrak C_{\omega_v}(H)
&\le\frac{g_\omega(H)+2g_{(\mathrm{id}\otimes K^c)\omega}((\mathrm{id}\otimes K^c)H)}{1-v\kappa}
-\frac{2\mathfrak g_B(H)}{1+v\kappa}\\
&=\frac{\mathfrak C_\omega(H)}{1-v\kappa}
+\frac{4v\kappa}{1-v^2\kappa^2}\mathfrak g_B(H).
\end{aligned}
\tag{A18.45}
\]
这保留了有符号的背景曲率，不能把三个 entropy Hessian 分别取绝对值。若 Γ\ensuremath{\ge}0 为 A18.34 的右端，则用 C_ω\ensuremath{\le}Γ、g_B\ensuremath{\le}1，并积分 ∫v(1-v)dv=1/6，得到
\[
d_K(U)\le\frac{j(\kappa)}{\ln2}\Gamma
+\frac{2\kappa^3}{3\ln2(1-\kappa^2)}.
\tag{A18.46}
\]
选择 h²=4j(κ)L²\ensuremath{\le}1/4，A18.34 的亏损项在 A18.46 中恰为 δ/2；其他项满足 (1-h²)^-2\ensuremath{\le}16/9。减去 δ 得 A18.42。κ\ensuremath{\le}1/2 时 j(κ)\ensuremath{\le}κ²，1/(1-κ²)\ensuremath{\le}4/3，得到 A18.43。□

**对实际任务的贡献与剩余缺口。** A18.13-14 确认了一种受控的有限近最优性量子提升机制：先用实际局部重优化亏损支付曲率，再沿一段弱相关路径积分。它避免了“联合近最优 ⇒ 每个边缘近最优”这一错误假设。A18.4-6 的平坦分支可直接检验 A18.39；若实际物理核能提供一个带概率权重的弱相关部分，则其局部信用超额由 A18.42 计算。

但 A18.4 本身**没有**保证 A18.39，实际近最优性也**尚未**保证弱相关部分具有足够权重。A18.10 的外部最大纠缠反例仍位于强相关部分；它违反 κ<1。此定理不支付原完整因果式的其他项，因此不是 b_n-2a_n 的有效尾界。需继续研究真实内部可达结构如何共同补偿强相关分支与原因果正项，不能把这些成本删去。


\clearpage

# B18：真实噪声的态依赖反向、带权修复与完整量子壳层

本分支围绕两个候选机制展开：态依赖的有限噪声反向，以及熵生产/恢复所提供的带权控制。已知 Petz 组合规则与普适恢复定理均明确引用，不计为新的一般文献定理。本轮新增应用包括实际模型的正则化常数、有限共享模时间表示、反向 spin 自治的精确失效及其带权修复，以及绝对近最优输入上的 BS-Umegaki 缺口构造。最直接的后续物理桥梁见 B18.44-56：仅 pinching 完整环境的总 Pauli 重量，就能以 O(log N) 的完整参考信息代价，去除跨 p 的环境支撑奇异性，并精确保留所有壳层量子态。这与 root 的相邻壳层耦合和 Gaussian 计数近似配合，而没有把量子重数标量化。**最终有效缓冲余项、有效容量尾界和 tight rate 仍开放。**

## B18.1 对象、约定与完整环境

取偶数 n，A=A_n=M_(n,0)，d=dim A=Cat(n/2)，V:A\ensuremath{\to}(C²)^tensor n 为完整 singlet 嵌入。实际通道
\[
K_p=\mathcal N_p^{\otimes n}\operatorname{Ad}_V,\qquad
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\tag{B18.1}
\]
p 是总非恒等 Pauli 概率。参数区间 I=[p_-,p_+] 满足0<p_-\ensuremath{\le}p_+<1/4。全部熵、相对熵、信息以 bit 为单位；矩阵模演化使用自然对数 ln。迹距离记 T(ρ,σ)=||ρ-σ||_1/2，根 fidelity 记 F(ρ,σ)=||sqrtρ sqrtσ||_1。

对一个完整纯化 R 及真实全部互补 E，t_K(ρ)=2S(B)-2S(E)-S(ρ)=S(ρ)-2I(R:E)。两个块的 T_p、b_n 与 TARGET.md 一致。任何附加参考都完整保留；仅恢复 Bob 边缘的命题会显式注明，不能提升为恢复参考关联。

## B18.2 实际 Bob 输出严格正，且模 Hamiltonian 具有显式线性尺度

令 s=-ln(1-4p/3)，物理半群为 \(\mathcal T_s=\mathcal D_s^{\otimes n}\)，其中 \(\mathcal D_s=e^{-s}\mathrm{id}+(1-e^{-s})\mathcal E\)，\(\mathcal E(X)=\operatorname{Tr}(X)I_2/2\)。在 tensor 展开中保留所有位点均被 replacement 的正项，得到对任意输入态
\[
K_p(\rho)\succeq(2p/3)^n I_{2^n}.
\tag{B18.2}
\]
因此所有正噪声 Bob 输出 faithful，且
\[
\|\ln K_p(\rho)\|_\infty\le n\ln\frac3{2p_-},\qquad p\in I.
\tag{B18.3}
\]
这控制对数，不控制逆密度矩阵的最坏范数。不能把 exp(n) 的逆矩阵 norm 当作 O(n)。

## B18.3 态依赖两时刻 Petz 反向的精确 cocycle

固定输入 \(\tau\)，令 \(\sigma_s=K_{p(s)}(\tau)\)，\(s>0\)；若 \(0<r<s<t\)，则 \(\sigma_t=\mathcal T_{t-s}(\sigma_s)\)。定义
\[
\mathcal R^\tau_{s\leftarrow t}(X)
=\sigma_s^{1/2}\mathcal T_{t-s}^{*}
 (\sigma_t^{-1/2}X\sigma_t^{-1/2})\sigma_s^{1/2}.
\tag{B18.4}
\]
这是 CP，且
\[
\operatorname{Tr}\mathcal R^\tau_{s\leftarrow t}(X)
=\operatorname{Tr}X\sigma_t^{-1/2}\mathcal T_{t-s}(\sigma_s)\sigma_t^{-1/2}
=\operatorname{Tr}X.
\]
故它为 CPTP，满足 \(\mathcal R^\tau_{s\leftarrow t}(\sigma_t)=\sigma_s\)。直接代入两次公式，两个 σ_s^(±1/2) 抵消，\(\mathcal T_{s-r}^*\mathcal T_{t-s}^*=\mathcal T_{t-r}^*\)，所以
\[
\boxed{\mathcal R^\tau_{r\leftarrow s}\mathcal R^\tau_{s\leftarrow t}
=\mathcal R^\tau_{r\leftarrow t}.}
\tag{B18.5}
\]
这是已知 ordinary Petz 的组合规则在实际轨迹上的应用，参见 Parzygnat-Buscemi2210.13531v2 Sec.3。它是依赖 τ 与两个时刻的 cocycle，不是固定 singlet return 的齐次半群。

令 F_s=σ_s^(1/2)，物理生成元 \(\mathcal L=\frac14\sum_{i,a}(\operatorname{Ad}_{\sigma_i^a}-\mathrm{id})\)。平方根导数由 Sylvester 方程
\[
F_s\dot F_s+\dot F_sF_s=\mathcal L(\sigma_s)
\]
唯一确定。对 B18.4 在 h=t-s=0 展开，得到真正的反向瞬时生成元
\[
\mathcal K_s(X)=F_s\mathcal L^*(F_s^{-1}XF_s^{-1})F_s
-\dot F_sF_s^{-1}X-XF_s^{-1}\dot F_s.
\tag{B18.6}
\]
其 jump operators 可取 \(W_{ia,s}=F_s\sigma_i^aF_s^{-1}/2\)，漂移为 \(G_s=-3nI/8-\dot F_sF_s^{-1}\)。保迹给 \(G_s+G_s^*+\sum W_{ia,s}^*W_{ia,s}=0\)。这完全保留量子参考依赖；不能以平坦参考的交换生成元代替它。B18.3 本身也不控制这些 jump operators 的逆谱因子。

## B18.4 实际态依赖反向不再具有标量 spin 转移

采用已证实际 direct-sum 过程。写 \(\sigma(s)=\bigoplus_j\gamma_j(s)\rho_j(s)\)，每个 ρ_j 是完整量子重数密度矩阵，\(\mathcal Q^h_{k\leftarrow j}=\beta_{k|j}(h)\Lambda^h_{k\leftarrow j}\)。令 t=s+h，\(\sigma_k(t)=\gamma_k(t)\rho_k(t)\)。该 direct-sum 通道相对于 σ(s) 的 Petz 反向分支为
\[
\mathfrak R^{\tau,h}_{j\leftarrow k}(X)
=\sigma_j(s)^{1/2}(\mathcal Q^h_{k\leftarrow j})^*
 [\sigma_k(t)^{-1/2}X\sigma_k(t)^{-1/2}]\sigma_j(s)^{1/2}.
\tag{B18.7}
\]
其保迹 effect 为
\[
E^{\tau,h}_{j|k}=\sigma_k(t)^{-1/2}
\mathcal Q^h_{k\leftarrow j}(\sigma_j(s))\sigma_k(t)^{-1/2}.
\tag{B18.8}
\]
整体 sum_j E_(j|k)=I，但单个 effect 一般不是标量。因此不存在与所有重数输入无关的 reverse spin 转移概率。

这个失效可在实际域内精确证明。取 top spin J=n/2，其重数 m_J=1。S_n 协变与 M_k 不可约给
\[
\mathcal Q^h_{k\leftarrow J}(1)=\beta_{k|J}(h)I_{M_k}/m_k.
\]
于是
\[
\boxed{
E^{\tau,h}_{J|k}
=\frac{\gamma_J(s)\beta_{k|J}(h)}{m_k\gamma_k(t)}\rho_k(t)^{-1}.
}
\tag{B18.9}
\]
所有 γ 与 β 在正时间均为正：物理所有位点 replacement 的正项已给每个 spin 正质量。故 B18.9 为标量当且仅当 ρ_k(t)=I/m_k。

若对所有 k 都有平坦 ρ_k(t)，则 σ_t 在 S_n 下不变。\(\mathcal T_t\) 在 Pauli-weight 空间的本征值 e^(-tw) 均非零，故可逆且逆仍 S_n 协变。因此 VτV* 也在 S_n 下不变；M_(n,0) 的 S_n 表示不可约，Schur 引理给 τ=I/d。我们得到：

**定理。** 对任意非均匀 singlet 输入 τ、任意 s,h>0，实际态依赖 Petz 反向至少有一个非标量 spin 分支 effect。

Round17 A25 已证明在 p\ensuremath{\in}[1/8,1/4)、偶数 n\ensuremath{\ge}256，平坦输入严格低于 a_n。因此该区间的每一个单块精确最大点都具有上述失效。对两块，以 S_n×S_n、top-spin pair 及 I/d² 重复证明；b_n\ensuremath{\ge}2a_n>2t(I/d)，故每个联合最大点也不能同时保留所有 pair-spin 分支的标量 effect。

这排除精确复用“平坦参考反向＋自治 spin”结构，并不排除带权近似。特别 top-spin γ_J 可以指数小，不能从非标量性推断线性容量误差。

## B18.5 带权修复：保留自治 spin 的参考态反向，代价至多一个 log

在一个完整区间 s\ensuremath{\to}t=s+h，写
\[
p_{jk}=\gamma_j(s)\beta_{k|j}(h),\quad
\rho_{jk}=\Lambda_{k\leftarrow j}^h(\rho_j),\quad
\rho'_k=\sum_j\frac{p_{jk}}{\gamma'_k}\rho_{jk},\quad
r_{j|k}=p_{jk}/\gamma'_k.
\]
各 ρ_j、ρ_jk、ρ'_k faithful，因为正噪声输入 faithful，且实际 Λ 保持均匀态。对每个 normalized branch，取其相对于 ρ_j 的 ordinary Petz map R_(j←k)^(ρ_j)。它是 CPTP，且 R_(j←k)^(ρ_j)(ρ_jk)=ρ_j。

定义带经典 Bayes 权重的反向
\[
(\widetilde{\mathcal R}X)_j
=\sum_k r_{j|k}\mathcal R_{j\leftarrow k}^{\rho_j}(X_k).
\tag{B18.10}
\]
每条分支的 trace effect 精确为 r_(j|k) I，总映射为 CPTP。相对于 B18.7，它放弃精确恢复当前参考，但恢复了自治 spin 概率。

数据处理给
\[
D(\rho_j\Vert\mathcal R_{j\leftarrow k}^{\rho_j}(\rho'_k))
\le D(\rho_{jk}\Vert\rho'_k).
\]
对 k 用第二参数的凸性，并保留 old-spin 标签，得到
\[
\begin{aligned}
D(\sigma(s)\Vert\widetilde{\mathcal R}(\sigma(t)))
&\le\sum_{j,k}p_{jk}D(\rho_{jk}\Vert\rho'_k)\\
&=I(J:M_{\mathrm{new}}|K)\le H(J|K)\le\log_2(n/2+1).
\end{aligned}
\tag{B18.11}
\]
这是概率加权的 Umegaki 控制，不使用 min-spectrum、Dmax 或最坏效应 norm。只支付一个完整区间的历史标签；不得在每个微分步累加 log。

**严格作用域。** B18.11 只恢复指定的 Bob 参考边缘；把外部 Z 的相关也交给同一个局部 branch Petz，通常不再精确恢复。完整参考的信息损失仍需另行支付。也不能由单向 D\ensuremath{\le}O(log n) 直接推出目标熵得分接近：例如 ρ=|0><0|、ζ=(ρ+I/d)/2 满足 D(ρ||ζ)\ensuremath{\le}1，但 S(ζ)\ensuremath{\ge}(log d)/2。B18.11 是可处理的带权有限窗口结构，不是新的容量尾界。

## B18.6 平滑本地参考：不假设近最优输入的最小本征值

对任意联合输入 τ_A1A2，局部边缘为 τ_i，取0<η<1：
\[
\gamma_i=(1-\eta)\tau_i+\eta I/d,\qquad\gamma_\times=\gamma_1\otimes\gamma_2.
\tag{B18.12}
\]
有 γ_i\ensuremath{\ge}ηI/d、τ_i\ensuremath{\le}γ_i/(1-η)，所以
\[
\|\ln\gamma_i\|_\infty\le\ln(d/\eta),\qquad
0\le D(\tau_i\Vert\gamma_i)\le d_\eta:=-\log_2(1-\eta).
\tag{B18.13}
\]
这里只改变恢复的参考，不改变被研究输入 τ 或其合法性。

令 B_i=K_p(A_i)，c_A=I(A_1:A_2)_τ，c_B=I(B_1:B_2)。对乘积参考的相对熵链式分解给
\[
\Delta_\gamma:=D(\tau\Vert\gamma_\times)
-D(K_p^{\otimes2}\tau\Vert K_p\gamma_1\otimes K_p\gamma_2)
=c_A-c_B+\sum_i\{D(\tau_i\Vert\gamma_i)-D(K_p\tau_i\Vert K_p\gamma_i)\}.
\]
由 DPI，
\[
\boxed{c_A-c_B\le\Delta_\gamma\le c_A-c_B+2d_\eta.}
\tag{B18.14}
\]
若保留任意外部 Z，以参考 τ_Z\ensuremath{\otimes}γ_× 应用同一恢复，损失再加 \(I(Z:A_1A_2)-I(Z:B_1B_2)\)。特别 Z=R 为完整纯化时，该增加项恰是完整泄漏 ell_(12)。因此完整参考恢复的可用预算是 ell_(12)+c_A-c_B+2d_η，不能只留下全局泄漏。

## B18.7 同步模时间恢复：连续平均不等于独立局部平均

记 R_i 为 K_p 相对于 γ_i 的 ordinary Petz map，并定义
\[
\mathcal R_i^u=\operatorname{Ad}_{\gamma_i^{-iu}}\circ\mathcal R_i
\circ\operatorname{Ad}_{(K_p\gamma_i)^{iu}},\qquad u\in\mathbb R.
\tag{B18.15}
\]
这些映射 CPTP，且 R_i^u(K_pγ_i)=γ_i。乘积参考、乘积信道的 rotated map 在**同一** u 上精确分解为 R_1^u\ensuremath{\otimes}R_2^u。

使用 Junge-Renner-Sutter-Wilde-Winter1509.07127v3 Theorem2.1/Remark2.2，令
\[
\beta_0(t)=\frac\pi{2(\cosh\pi t+1)},\qquad
\overline{\mathcal R}=\int_{\mathbb R}\beta_0(t)
(\mathcal R_1^{t/2}\otimes\mathcal R_2^{t/2})\,dt.
\tag{B18.16}
\]
则
\[
F(\tau,\overline{\mathcal R}K_p^{\otimes2}\tau)^2\ge2^{-\Delta_\gamma}.
\tag{B18.17}
\]
完整 Z 的 amplification 同样有效，参考 τ_Z 的模旋转与其 identity channel 精确抵消，不在常数中引入 dim Z。对完整纯化使用 B18.14 后所述更大的损失。

不得将 B18.16 换为两个独立平均的 tensor product；共用的模时间是经典相关。也不得把该平均恢复当作 B18.5 的精确 cocycle。Parzygnat-Buscemi2210.13531v2 Proposition4.7 对这两种错误均有反例。

## B18.8 实际模型中只需多项式个共享模时间，且误差为 diamond norm

定义显式常数
\[
L_{n,\eta,I}=2\left[\ln(d/\eta)+n\ln\frac3{2p_-}\right].
\tag{B18.18}
\]
酉共轭满足 \(||\operatorname{Ad}_{e^{iuH}}-\operatorname{Ad}_{e^{ivH}}||_\diamond\le2|u-v|\|H\|_\infty\)。对 B18.15 的输入、输出两次旋转分别使用此界，取 u=t/2，并对两个局部 tensor factors 用三角形不等式，得
\[
\|\mathcal R_1^{t/2}\otimes\mathcal R_2^{t/2}
-\mathcal R_1^{v/2}\otimes\mathcal R_2^{v/2}\|_\diamond
\le L_{n,\eta,I}|t-v|.
\tag{B18.19}
\]

给定0<ζ<1，取
\[
T_\zeta=\pi^{-1}\ln(8/\zeta),\qquad
M_0=\left\lceil2T_\zeta L_{n,\eta,I}/\zeta\right\rceil.
\]
将[-T_ζ,T_ζ] 分为 M_0 等长区间，在各区间中点 t_m 采样，权重是 β_0 的区间质量；把尾部质量全部放在 t=0。尾质量
\[
\int_{|t|>T}\beta_0(t)dt=1-\tanh(\pi T/2)\le2e^{-\pi T}
\]
至多 ζ/4，其通道替换误差至多 ζ/2。区间内采样距离至多 ζ/(2L)，故误差至多 ζ/2。因此存在不超过
\[
\boxed{M=1+\left\lceil\frac{2L_{n,\eta,I}}{\pi\zeta}\ln\frac8\zeta\right\rceil}
\tag{B18.20}
\]
个同步局部恢复，满足
\[
\widehat{\mathcal R}=\sum_{m=1}^{M}w_m
(\mathcal R_1^{t_m/2}\otimes\mathcal R_2^{t_m/2}),\qquad
\boxed{\|\widehat{\mathcal R}-\overline{\mathcal R}\|_\diamond\le\zeta.}
\tag{B18.21}
\]
η、ζ 为逆多项式时，M 为 n 的多项式，H(m)\ensuremath{\le}log_2 M=O(log n)。这是有限经典控制的恢复表示，不是多项式维状态压缩，也不声称有效实现恢复矩阵。

## B18.9 完整参考、局部边缘与有限近最优轨道的条件性结论

每个模时间分支恢复 γ_i，且 T(τ_i,γ_i)\ensuremath{\le}η。两次 CPTP 收缩给
\[
T(\mathcal R_i^{t_m/2}K_p(\tau_i),\tau_i)\le2\eta.
\tag{B18.22}
\]
对任意外部 Z，令 \(\widehat\rho=(\mathrm{id}_Z\otimes\widehat{\mathcal R}K_p^{\otimes2})(\rho_{ZA_1A_2})\)。由 fidelity 与 B18.21，
\[
T(\rho,\widehat\rho)\le
\sqrt{1-2^{-\Delta_\gamma^Z}}+\zeta/2,
\quad
\Delta_\gamma^Z\le I(Z:A_1A_2)-I(Z:B_1B_2)+c_A-c_B+2d_\eta.
\tag{B18.23}
\]
这是全参考且无参考维数因子的定理，但仅在右端预算**绝对小**时给小迹距离；次线性预算并不够。

令恢复的联合输入分支为 \(\rho_m=(\mathcal R_1^{t_m/2}K_p\otimes\mathcal R_2^{t_m/2}K_p)(\tau)\)，\(\bar\rho=\sum_mw_m\rho_m\)。若 T_p(τ)\ensuremath{\ge}b_n-ε 且 z=T(τ,barρ)\ensuremath{\le}1/2，标准有限维熵连续性在输入 A_1A_2、Bob 的2n物理 qubit 与完整 Pauli 环境上分别给
\[
|T_p(\tau)-T_p(\bar\rho)|\le14nz+5h_2(z).
\tag{B18.24}
\]
常数来自 \(2\log\dim B+2\log\dim E+\log\dim(A_1A_2)\le4n+8n+2n\)。同一 p 下使用完整 canonical environment，故不比较不同 p 的旋转环境支撑。

对任意输入 ensemble，精确 Holevo 恒等式给
\[
T_p(\bar\rho)-\sum_mw_mT_p(\rho_m)=2\chi_B-2\chi_E-\chi_A\le H(m).
\]
因此
\[
\boxed{\sum_mw_m[b_n-T_p(\rho_m)]
\le\varepsilon+14nz+5h_2(z)+\log_2M.}
\tag{B18.25}
\]
这将小 Umegaki 损失接成一个实际 product-return 轨道的带权近最优限制。分支 ρ_m 一般仍是跨块纠缠态，故不能把它们替换成其边缘乘积，也没有自动获得两份 a_n 的上界。缺少的是该轨道的内部相干如何由局部重优化支付。

## B18.10 BS 相对熵不能无代价替换 Umegaki 信息

定义
\[
D_{\rm BS}(\rho\Vert\sigma)
=\operatorname{Tr}\rho\log_2(\rho^{1/2}\sigma^{-1}\rho^{1/2}),
\quad\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma.
\tag{B18.26}
\]
inverse、log 在支撑上理解。已知 D_BS\ensuremath{\ge}D；两态 commute 时相等。Bai-Buscemi-Scarani2412.12489v3 的 entropy-production operator 使用的是 D_BS，其 Eq.(20)-(22) 不能直接视为 Umegaki 互信息损失。

下面给出**实际绝对近最优输入**上的严格障碍。

令 Ω 是 b_n(p) 的任一精确最大点。n\ensuremath{\ge}10 偶数。对每个边缘 Ω_i，取两个最低本征值向量张成 V_i，其投影为 P_i；记 U_i=V_i^perp，Q=Q_1\ensuremath{\otimes}Q_2，Q_i=I-P_i。两个最小本征值之和至多2/d，所以
\[
w=\operatorname{Tr}Q\Omega\ge1-4/d,
\quad\Omega'=Q\Omega Q/w,\quad
T(\Omega,\Omega')\le\sqrt{1-w}\le2/\sqrt d.
\tag{B18.27}
\]
最后一步由投影后的纯化重叠至少 sqrt w 与迹距离收缩得到。n\ensuremath{\ge}10 时 d\ensuremath{\ge}42，故2/sqrt d<1/2。B18.24 的相同连续性估计给
\[
0\le b_n-T_p(\Omega')\le\epsilon_{\rm proj}(n)
:=28n/\sqrt d+5h_2(2/\sqrt d).
\tag{B18.28}
\]

在 V_1\ensuremath{\otimes}V_2 选定正交基，令
\[
|\psi_e\rangle=\sqrt{1-e}|00\rangle+\sqrt e|11\rangle,
\quad\theta=n^{-2},\quad e=2^{-n^3},
\quad\tau_n=(1-\theta)\Omega'+\theta|\psi_e\rangle\langle\psi_e|.
\tag{B18.29}
\]
这是完整 A_n\ensuremath{\otimes}A_n 内合法输入。任意纯输入的 t 为0。混合 Holevo 恒等式中 χ\ensuremath{\le}h_2(θ)，b_n\ensuremath{\le}2n，因此
\[
\boxed{0\le b_n-T_p(\tau_n)
\le\epsilon_{\rm proj}(n)+2/n+3h_2(n^{-2})\longrightarrow0.}
\tag{B18.30}
\]
这个界对 p 一致，不使用 Q。d=Cat(n/2)\ensuremath{\ge}2^n/(n+1)^2 保证投影误差指数衰减。

主分支和罕见分支在两个局部支撑都正交。故 τ_n 与其边缘乘积的两种相对熵都按 flag 分块计算。主分支的 BS-U 差非负。在罕见纯分支，λ_0=1-e、λ_1=e，边缘乘积为 θ² diag(λ)\ensuremath{\otimes}diag(λ)。其 BS 贡献为
\[
\theta\log_2\left[\frac1\theta
\left(\frac1e+\frac1{1-e}\right)\right],
\]
而 Umegaki 贡献为 \(\theta[-\log_2\theta+2h_2(e)]\)。因此
\[
\begin{aligned}
D_{\rm BS}(\tau_n\Vert\tau_{n,1}\otimes\tau_{n,2})-I(A_1:A_2)_{\tau_n}
&\ge\theta\left[\log_2\left(\frac1e+\frac1{1-e}\right)-2h_2(e)\right]\\
&\ge n-2/n^2.
\end{aligned}
\tag{B18.31}
\]
此处只用 h_2(e)\ensuremath{\le}1。固定 n 时令 e 更小，缺口可任意大，而 B18.30 的近最优证书不变。

所以即使保留概率权重，BS 型替换也可能对极小 Schmidt 权重过敏。该结论不排除平滑后的 BS 方法；它要求任何平滑/参考替换同时给出实际目标 t 的误差，而不能假定两种散度之差为次线性。

## B18.11 对主目标的准确贡献与仍缺的桥梁

本分支已给出：实际态相对的两时刻 cocycle；nonuniform 近最优参考下 exact spin 自治的必然失效；一个仅支付历史 Holevo 的边缘反向修复；完整参考有效的有限共享模时间恢复与显式 diamond 网格；实际 product-return 轨道的带权近最优限制；实际绝对近最优输入上的 BS-U 缺口障碍。

**尚未证明**这些工具足以产生 r_I(n,δ)=o(n) 的有效公式。特别：B18.11 的单向相对熵不是得分误差；B18.23 的控制预算包括 c_A-c_B，不能由全局小泄漏直接删去；B18.25 分支仍跨块相关。下一步需要把这些概率加权的内部相关成本与合法局部重优化信用相联，而非分别支付最坏 norm 或要求全部相关小。

## B18.12 A 分支平坦记忆正规形后的精确非线性接口

本节接 A18 的高效仪器。它把内部记忆的高概率分支边缘变成 I_U/r，总代价显式 O(log n)，但不使 U 与 A 独立。取其中一个条件态 ρ_UA，边缘 ρ_U=I_U/r、ρ_A=τ_A。令
\[
\omega_0=I_U/r\otimes\tau_A,\qquad X=\rho_{UA}-\omega_0,
\qquad\omega_v=\omega_0+vX\quad(0\le v\le1).
\tag{B18.32}
\]
先限制到 supp τ_A。正性保证 ρ_UA 支撑于 U\ensuremath{\otimes}supp τ_A；Bob 与完整环境也限制到 K(τ_A)、K^c(τ_A) 的支撑。因而0\ensuremath{\le}v<1 时所有相应参考 faithful；v=1 由单调极限处理。这里噪声 p 固定，不把不同 p 的 canonical E 支撑直接相较。

对 Hermitian Y 定义 bit 单位的 BKM 形式
\[
g_\omega(Y)=\frac1{\ln2}\int_0^\infty
\operatorname{Tr}Y(\omega+tI)^{-1}Y(\omega+tI)^{-1}\,dt.
\tag{B18.33}
\]
相对熵沿仿射路径的 Taylor 积分给
\[
D(\omega_0+X\Vert\omega_0)=\int_0^1(1-v)g_{\omega_v}(X)dv.
\]
固定边缘使 d_K(U)=I(U:A)+2I(U:E)-2I(U:B) 恰等于三个上述相对熵的组合。故
\[
\boxed{d_K(U)=\int_0^1(1-v)\mathcal H_v(X)dv,}
\tag{B18.34}
\]
其中
\[
\mathcal H_v(X)=g_{\omega_v}(X)
+2g_{(\mathrm{id}\otimes K^c)\omega_v}((\mathrm{id}\otimes K^c)X)
-2g_{(\mathrm{id}\otimes K)\omega_v}((\mathrm{id}\otimes K)X).
\tag{B18.35}
\]
这是精确式，不是普通 Hessian 已控制整个积分的断言。

## B18.13 平坦乘积端点的普通 BKM 条件确实能够量子放大

假设 τ_A 是 t_K 在自身支撑内的真正局部最大点。则对每个支撑内 traceless Hermitian H，
\[
g_{\tau_A}(H)+2g_{K^c\tau_A}(K^cH)-2g_{K\tau_A}(KH)\le0.
\tag{B18.36}
\]
写 X=Σ_ab|a><b|\ensuremath{\otimes}X_ab。ρ_U=I/r 保证每个 Tr X_ab=0。对乘积参考，B18.33 中的 resolvent 在 U 上为恒等，变量替换 t\ensuremath{\to}rt 给
\[
g_{I_U/r\otimes\tau_A}(X)
=r\sum_{a,b}g_{\tau_A}(X_{ab},X_{ab}^*).
\tag{B18.37}
\]
右端使用 BKM 的 complex sesquilinear 延拓。对 off-diagonal X_ab，把其 Hermitian 实部和虚部分开；它们均 traceless，B18.36 分别适用，交叉项在对称 Hessian 中抵消。Bob 与环境有同样 r 因子。因此
\[
\boxed{\mathcal H_0(X)\le0.}
\tag{B18.38}
\]
这给出无 ancilla 维数因子的二阶量子放大。它仅在乘积参考端点 v=0 成立；v>0 的参考 ω_v 已带量子相关。A18 的平坦化并不把整条路径都变成乘积参考。局部边缘若不是局部最大点，也不能把 B18.36 当作已知。

## B18.14 一个可验收的弱相关充分条件：显式三阶余项

仍采用 B18.13 的真正局部最大点假设。若另有0<κ<1，使
\[
-\kappa\omega_0\preceq X\preceq\kappa\omega_0,
\tag{B18.39}
\]
则对所有 v，\((1-v\kappa)\omega_0\preceq\omega_v\preceq(1+v\kappa)\omega_0\)。同一 Loewner 比较经 K 或 K^c 仍保持。

BKM metric 关于参考逆序单调：若 A\ensuremath{\ge}B>0，则 g_A(Y)\ensuremath{\le}g_B(Y)。证明为逐 t 使用 (A+t)^-1\ensuremath{\le}(B+t)^-1，以及它们 Kronecker 平方的正序；对 t 积分即可。再用 g_(cω)=c^(-1)g_ω，B18.38 推出
\[
\begin{aligned}
\mathcal H_v(X)
&\le\frac{g_{\omega_0}(X)+2g_{(id\otimes K^c)\omega_0}(K^cX)}{1-v\kappa}
-\frac{2g_{(id\otimes K)\omega_0}(KX)}{1+v\kappa}\\
&\le\frac{4v\kappa}{1-v^2\kappa^2}
g_{(id\otimes K)\omega_0}(KX)
\le\frac{4v\kappa}{1-\kappa^2}g_{\omega_0}(X).
\end{aligned}
\tag{B18.40}
\]
最后一步是 BKM 的数据处理。对 B18.34 积分，∫_0^1v(1-v)dv=1/6，得到
\[
d_K(U)\le\frac{2\kappa}{3(1-\kappa^2)}g_{\omega_0}(X).
\tag{B18.41}
\]
又令 H=ω_0^(-1/2)Xω_0^(-1/2)，||H||\ensuremath{\le}κ。BKM\ensuremath{\le}对称 RLD metric 给
\[
g_{\omega_0}(X)\le\frac1{\ln2}\operatorname{Tr}X\omega_0^{-1}X
=\frac1{\ln2}\operatorname{Tr}\omega_0H^2\le\frac{\kappa^2}{\ln2}.
\]
其中标量不等式是 (ln a-ln b)/(a-b)\ensuremath{\le}(a^(-1)+b^(-1))/2，在 ω_0 的谱基逐项使用。最终
\[
\boxed{d_K(U)\le\frac{2\kappa^3}{3\ln2(1-\kappa^2)}.}
\tag{B18.42}
\]
这是一条任意量子记忆维数一致的**充分条件定理**，在真正局部最大点、平坦量子记忆和相对算子弱相关三个条件下成立。它没有假设全域 complete channel order。

**为什么尚未闭合本任务。** A18 只给边缘平坦，没有给 B18.39；内部条件的局部边缘也未必近最优。最大纠缠态边缘平坦却相对乘积参考有 r² 量级的最大比率，立即违反 κ<1。B18.42 不能在整个实际近最优族上直接使用。若后续实际噪声/局部重优化能保证一个经支付的弱相关部分，则这里给出了该部分可直接验收的三阶误差；剩余强相关仍须保留原有信用共同补偿。

## B18.15 单一见证可选一个模时间，不必付混合标签

JRSWW 的强形式 Theorem2.1 实际给
\[
\int\beta_0(t)[-2\log_2F(\rho,
(id_Z\otimes\mathcal R_1^{t/2}\otimes\mathcal R_2^{t/2})\mathcal K\rho)]dt
\le\Delta_\gamma^Z.
\tag{B18.43}
\]
被积量非负，故对一个固定见证存在一个共同模时间，其 product recovery 满足 F²\ensuremath{\ge}2^(-Δ)。它是依赖该见证的存在性选择。B18.20-21 的有限网格价值在于对整个恢复通道、所有参考输入同时给 diamond 近似，不应夸大为单个见证存在性所必需。

即使选择这个单一模时间，恢复的联合输入一般仍纠缠，且 Δ 中仍有内部相关损失。它消除了连续共享标签的一项技术负担，没有消除局部重优化的主证明负担。

## B18.16 完整环境的误差壳层：仅损失一个经典计数熵

下面是一条不依赖输入谱、码的秩或量子记忆维数的精确物理桥梁。取 N 个物理 qubit，V:A\ensuremath{\to}(C²)^tensor N 为任意固定合法等距嵌入。它可以是单块完整 singlet 嵌入，也可以是两块 singlet 嵌入的张量积；后者取 N=2n。Pauli 字符串仅计模去全局相位的代表，重量记 |P|。令
\[
M_{N,k}=\binom Nk3^k,\quad
W_k=\frac1{\sqrt{M_{N,k}}}\sum_{|P|=k}PV\otimes|P\rangle_E,
\quad 0\le k\le N.
\tag{B18.44}
\]
不同 Pauli 标签正交，故 W_k^*W_k=I_A；每个 W_k 都是完整的 Stinespring 等距映射。定义其 Bob 通道 K^[k] 与**全部**互补 E^[k]。这些通道与 p 无关。记
\[
w_{N,p}(k)=\binom Nk p^k(1-p)^{N-k},\qquad
W_p=\sum_{k=0}^N\sqrt{w_{N,p}(k)}W_k.
\tag{B18.45}
\]
W_p 正是实际 iid Pauli 通道 K_p 的 canonical Stinespring 表示，因为每个重量 k 的 Pauli 振幅为 sqrt[(1-p)^(N-k)(p/3)^k]。全部 singlet 压缩保留在 V 内，没有只保留自旋标量。

令 Π_k=Σ_(|P|=k)|P><P|，Δ_E(X)=Σ_kΠ_kXΠ_k。对任意固定输入扩张 ρ_JA，直接计算得到
\[
(\mathrm{id}_J\otimes\Delta_E)(\mathrm{id}_J\otimes E_p)(\rho)
=\bigoplus_{k=0}^N w_{N,p}(k)
 (\mathrm{id}_J\otimes E^{[k]})(\rho).
\tag{B18.46}
\]
特别，壳层标签 k 的分布完全独立于 J，且所有条件量子态均与 p 无关。N+1 个标签取代了 4^N 个 Pauli 标签，但每个壳层内的全部相干、量子重数和参考关联都原样保留。

**任意量子记忆定理。** 对同一个任意固定输入扩张 ρ_CYA，令 E_p 表示上述全部环境，E^[k] 表示真实壳层互补，则
\[
\boxed{0\le I(Y:E_p|C)-\sum_k w_{N,p}(k)I(Y:E^{[k]}|C)
\le H(w_{N,p})\le\log_2(N+1).}
\tag{B18.47}
\]
这里 C、Y 均可为量子系统。它们可以包括另一个已固定通道实验的全部输出，前提是它们与当前输入来自同一个兼容联合态。比较不同 p 时，不能暗中把另一个也随 p 改变的环境当作共同的固定记忆。

证明如下。对任意 J，定义 pinching 熵增
\[
g_J=S(J\widehat E)-S(JE),\qquad\widehat E=\Delta_E(E).
\]
pinching 是有限酉平均，故 g_J\ensuremath{\ge}0。把 k 相干复制到一个辅助寄存器 Z；总等距演化不改变 S(JE)，复制后 Z 的熵为 H(w)。由 Araki-Lieb 不等式，丢弃 Z 所增加的熵至多 H(w)，故 g_J\ensuremath{\le}H(w)。于是 CMI 损失为 g_(CY)-g_C，数据处理保证它非负，且它至多 H(w)。另一方面 B18.46 以及 k 与 CY 独立给
I(Y:widehat E|C)=Σ_k w_k I(Y:E^[k]|C)。这证明 B18.47，且没有出现 dim C 或 dim Y。

## B18.17 有物理配对的旗标通道与精确完整参考得分

不能把 Δ_E E_p 称为**保持原 Bob 通道不变时的全部互补**。它不是原 Stinespring 的可逆环境坐标变换。正确物理解释是把壳层标签复制到 Bob：
\[
\widetilde W_p=\sum_k\sqrt{w_k}W_k\otimes|k\rangle_Z,
\qquad
\widetilde K_p(\rho)=\bigoplus_k w_k K^{[k]}(\rho).
\tag{B18.48}
\]
这里原 Bob 仍为 B，新增 Z 与 B 一起给接收端；全部互补恰是 B18.46 的 pinched 环境。丢弃 Z 恢复实际 K_p。对任意固定纯化 ψ_RA，记 ell_k=I(R:E^[k])，ell_p=I(R:E_p)。纯输出的互补恒等式给
\[
\begin{aligned}
\theta_p(\tau)
&:=\ell_p-\sum_k w_k\ell_k\\
&=I(R:BZ)_{\widetilde W_p\psi}-I(R:B)_{W_p\psi}
=I(R:Z|B)_{\widetilde W_p\psi}.
\end{aligned}
\tag{B18.49}
\]
因此 0\ensuremath{\le}θ_p\ensuremath{\le}H(w)，并且
\[
\boxed{\begin{aligned}
\ell_p(\tau)&=\sum_k w_k\ell_k(\tau)+\theta_p(\tau),\\
t_{K_p}(\tau)&=\sum_k w_k t_{K^{[k]}}(\tau)-2\theta_p(\tau),\\
0&\le t_{\widetilde K_p}(\tau)-t_{K_p}(\tau)\le2H(w).
\end{aligned}}
\tag{B18.50}
\]
这识别了 root/T18.10 的计数罚项就是**完整真实环境 pinching 丢失的参考信息**。它不只是 Bob 的形式混合。相同 τ、相同完整 R 的条件不能省略。

任意共同合法输入域上的最优值也满足
\[
0\le\max_\tau t_{\widetilde K_p}(\tau)-\max_\tau t_{K_p}(\tau)
\le2\log_2(N+1).
\tag{B18.51}
\]
这里先对同一 τ 取壳层平均，再对 τ 最大化；没有交换 max 与壳层平均。对两块任务，可以取 N=2n 的一个总重量标签；也可取两个独立标签 (k,l)，其熵为2H(Bin(n,p))。前者保留每个总重量壳层中的跨块相干，后者保留每个 (k,l) 壳层中的跨块输入关联；二者都不把联合量子重数优化化为标量问题。

## B18.18 pinching 后跨噪声相对熵有限且精确为二项分布相对熵

固定任意输入扩张 ρ_JA，取0<p,q<1。原 canonical 环境在 p≠q 时可因 singlet 恒等关系而支撑旋转；不能对原 E_p、E_q 直接假定有限相对熵。B18.46 则给出一个实际可实现、仅付 B18.47 信息代价的修复：
\[
\boxed{
D\bigl((id_J\otimes\Delta_EE_p)(\rho)
\,\Vert\,(id_J\otimes\Delta_EE_q)(\rho)\bigr)
=D(w_{N,p}\Vert w_{N,q})
=N\,d_{\rm Bern}(p\Vert q).}
\tag{B18.52}
\]
其中
d_Bern(p||q)=p log_2(p/q)+(1-p)log_2[(1-p)/(1-q)]。

证明：两个直和态有完全相同的每壳层条件态 ξ_JE^[k]，且所有二项权重严格正。直接和相对熵链式法则给 Σ_k w_p(k)log_2[w_p(k)/w_q(k)]，条件态项全部为0。二项系数相消，再用 E_p k=Np 即得最后等号。该式保留任意 J，包括完整 R 与全部兼容量子记忆。以 ln x\ensuremath{\le}x-1 又有显式局部比较
\[
N\,d_{\rm Bern}(p\Vert q)
\le\frac{N(p-q)^2}{q(1-q)\ln2}.
\tag{B18.53}
\]
本式没有证明 pinched 环境在相差常数的两个 p 上接近，也没有把 O(log N) 信息损失升级成原环境 trace-distance 近似。它的意义是：跨 p 的原支撑奇异性可在完整参考信息精度 O(log N) 内去除，剩余 p 依赖集中在一个经典充分参数 k 的分布上。之后需约束的是同一个量子壳层剖面 k\ensuremath{\mapsto}ell_k(τ)，而不是再支付原环境的最坏逆谱或比较不相容支撑。

## B18.19 兼容量子条件得分与条件债务的壳层误差

以下条件量只针对固定共同输入扩张，所有环境均为相应真实完整互补。Bob 端保留标签的链式法则给
\[
0\le\sum_k w_k I(Y:B^{[k]}|C)-I(Y:B_p|C)\le H(w).
\tag{B18.54}
\]
结合 B18.47，对
\[
d_p(U|C)=I(U:A|C)+2I(U:E_p|C)-2I(U:B_p|C)
\]
得到有确定方向的误差
\[
\boxed{0\le d_p(U|C)-\sum_k w_k d_k(U|C)\le4H(w).}
\tag{B18.55}
\]
该式同时保留债务中的正、负信息项，没有只控制某一个边缘得分。

再取
t_p(A|C)=2S(B_p|C)-2S(E_p|C)-S(A|C)。
令
b=S(B_p|C)-Σ_k w_kS(B^[k]|C)，
c=S(Δ_EE_p|C)-S(E_p|C)。
固定 C 边缘使0\ensuremath{\le}b\ensuremath{\le}H(w)（Holevo 混合熵界），pinching 使0\ensuremath{\le}c\ensuremath{\le}H(w)。直和熵给
\[
t_p(A|C)-\sum_k w_k t_k(A|C)=2b-2H(w)+2c.
\]
故
\[
\boxed{\bigl|t_p(A|C)-\sum_k w_k t_k(A|C)\bigr|\le2H(w).}
\tag{B18.56}
\]
条件得分通常没有 B18.50 的单边号；不能把完全纯化下的 θ\ensuremath{\ge}0 不加修改地用于任意条件参考。

**对 tight bound 的确切作用。** B18.44-56 把实际完整噪声增量归约到一个经典误差计数及其全部量子壳层，最坏信息代价仅 O(log N)。与 root 的相邻壳层耦合共同使用，可获得有误差保证的 Gaussian 计数结构，且不丢失参考系统。它们尚未给出壳层剖面的共同可实现性/局部重优化补偿不等式，因而仍没有给出最终有效 r_I(n,δ)。高重数量子相关仍在 ξ_JE^[k] 内；经典计数结构本身不能消除它。

## B18.20 任意兼容量子环境 CMI 的互补接口

对任意固定输入扩张 ρ_CYA，选取它的一个完整纯化 W，即 CYWA 纯。对任意通道 A\ensuremath{\to}B 及其真实全部互补 E，整体 CYWBE 纯，故
\[
\begin{aligned}
I(Y:E|C)
&=S(YC)+S(EC)-S(C)-S(YEC)\\
&=S(Y|C)+S(YWB)-S(WB)\\
&=S(Y|C)+S(Y|W)-I(Y:B|W).
\end{aligned}
\tag{B18.57}
\]
前两项都是共同输入的固定物理量。因此 root/T18.2 对 Bob 的任意兼容量子条件 MI 运输界，同时给真正完整环境 CMI 的同样运输界；不需要把两个环境嵌入同一个支持或把一个环境当作另一个实验的外部记忆。

更一般，令 μ、ν 为{0,…,N}上的任意分布，并取真实通道 K_μ=Σ_kμ_kK^[k]、K_ν=Σ_kν_kK^[k]。B18.44-50 对 μ、ν 分别仍成立。root/T18.8 的相邻壳层 Bob CMI 界和 B18.57 给
\[
|I(Y:E^{[k]}|C)-I(Y:E^{[l]}|C)|
\le |k-l|\log_2(3N).
\tag{B18.58}
\]
若 W_1(μ,ν)=inf E|K-L|，则按同一输入状态定义的完整环境满足
\[
\boxed{
|I(Y:E_\mu|C)-I(Y:E_\nu|C)|
\le\log_2(3N)W_1(\mu,\nu)+\max\{H(\mu),H(\nu)\}.}
\tag{B18.59}
\]
证明是对 B18.58 的耦合平均，加上 B18.47 中两个均为非负的剩余项；其差的绝对值至多两个上界的最大值，而不是上界之和。特别，可结合 root 的已证 Stein/Rounding W_1\ensuremath{\le}7/2 界，以显式 O(log N) 误差把实际完整环境 CMI 替换为 Gaussian 计数壳层通道的完整环境 CMI。这里只 Gaussian 化经典计数分布；每个壳层仍是原本的量子通道。B18.59 本身只依赖 root 已证的相邻壳层耦合，不依赖任何未经证明的剖面光滑性。

## B18.21 同一量子剖面的精确统计约束：有限噪声响应不能任意突变

现在利用壳层剖面的非负性，而不只利用表示。对0<p<q<1，定义二项分布的上 ROC 函数
\[
\mathsf B_{N;p\to q}(\alpha)
=\sup\left\{\sum_{k=0}^N w_{N,q}(k)f_k:
0\le f_k\le1,\quad\sum_{k=0}^Nw_{N,p}(k)f_k\le\alpha\right\},
\quad0\le\alpha\le1.
\tag{B18.60}
\]
这是一个显式有限统计量，不是未知容量或泄漏模。它的精确计算只需要一个二项尾阈值。选择 j\ensuremath{\in}{0,…,N}，使
\[
\Pr_p[K>j]\le\alpha\le\Pr_p[K\ge j],\qquad
\lambda=\frac{\alpha-\Pr_p[K>j]}{w_{N,p}(j)}\in[0,1].
\]
则
\[
\boxed{\mathsf B_{N;p\to q}(\alpha)=\Pr_q[K>j]+\lambda w_{N,q}(j).}
\tag{B18.61}
\]
证明只用单调似然比。令 L_k=w_q(k)/w_p(k)，则
L_(k+1)/L_k=q(1-p)/[p(1-q)]>1。取 f*_k=1_(k>j)+λ1_(k=j)。任意可行 f 均满足
\[
\sum_kw_p(k)L_k(f_k-f_k^*)
=\sum_kw_p(k)(L_k-L_j)(f_k-f_k^*)
+L_j\sum_kw_p(k)(f_k-f_k^*)\le0.
\]
前一和每项非正，后一和由约束非正；故 f* 最优。

**实际完整参考响应定理。** 对任意固定合法输入 τ，记 s_τ=S(τ)。若 s_τ>0，则
\[
\boxed{
\ell_q(\tau)\le
2s_\tau\,\mathsf B_{N;p\to q}\!\left(\frac{\ell_p(\tau)}{2s_\tau}\right)
+H(\operatorname{Bin}(N,q)).}
\tag{B18.62}
\]
证明：对同一个 τ、同一个完整 R，取 f_k=ell_k/(2s_τ)。互信息界给0\ensuremath{\le}f_k\ensuremath{\le}1。B18.50 的非负 θ_p 给
\[
\sum_kw_p(k)f_k=\frac{\ell_p-\theta_p}{2s_\tau}
\le\frac{\ell_p}{2s_\tau}.
\]
因此该量子剖面是 B18.60 的一个可行测试，且 ell_q=2s_τΣ_kw_q(k)f_k+θ_q，0\ensuremath{\le}θ_q\ensuremath{\le}H(w_q)。代入即得。若 s_τ=0，则 R 平凡、所有 ell 均为0；无需使用含0分母的式子。该论证没有把 ell_p 替换为尚未知的近最优泄漏收敛模。

一个更易使用的全显式上界由 Cauchy-Schwarz 给出。对任意可行 f，
\[
\sum_kw_q(k)f_k
\le\sqrt{\Big(\sum_kw_p(k)f_k\Big)
\Big(\sum_kw_p(k)L_k^2f_k\Big)}
\le\sqrt{\alpha\sum_kw_p(k)L_k^2}.
\]
二项式定理给
\[
\sum_kw_p(k)L_k^2
=\left(\frac{q^2}{p}+\frac{(1-q)^2}{1-p}\right)^N
=\left(1+\frac{(q-p)^2}{p(1-p)}\right)^N.
\]
从而
\[
\boxed{
\ell_q(\tau)\le
\min\left\{2s_\tau,
\sqrt{2s_\tau\ell_p(\tau)
\left(1+\frac{(q-p)^2}{p(1-p)}\right)^N}\right\}
+H(\operatorname{Bin}(N,q)).}
\tag{B18.63}
\]
整体还可再与平凡界 ell_q\ensuremath{\le}2s_τ 取 min。此处因子 N 完全由实际 Pauli 计数统计得到，而非某个环境最小特征值。

**有限宽度推论。** 令 h_N=log_2(N+1)。如果 ell_q\ensuremath{\ge}u_N>h_N、ell_p>0，并且
A_N=(u_N-h_N)²/(2s_τell_p)>1，则 B18.63 蕴含
\[
(q-p)^2\ge p(1-p)(A_N^{1/N}-1)
\ge\frac{p(1-p)}N\ln A_N.
\tag{B18.64}
\]
特别，若 p 位于固定紧区间、s_τ\ensuremath{\le}N、ell_p=o(N)，则对任何固定 c\ensuremath{\ge}0，q_N=p+c/√N（仍在物理区间时）满足 ell_(q_N)=o(N)。若 q_N 处泄漏上升到固定正线性比例，则必须 √N(q_N-p)\ensuremath{\to}∞。这里是已给定实际泄漏值的明确响应约束，并非对该泄漏值本身的有效估计。

**限度。** 当 q-p 为固定正常数，B18.60 的二项分布可以近乎完全区分，B18.63 也可退化为平凡界。因而这条定理控制了同一个实际输入的有限尺寸响应宽度，却没有闭合常数噪声窗口中的局部重优化补偿。若要推进最终 tight bound，仍需利用壳层量子剖面的共同可实现性，超出仅有0\ensuremath{\le}f_k\ensuremath{\le}1和经典似然统计的约束。

**交叉审查后的贡献定位。** 上述 sqrt-N 定性推论并不强于已有 entropy transport。q>p 时令 \(\eta=(q-p)/(1-4p/3)\)，则 \(\mathcal N_q=\mathcal N_\eta\circ\mathcal N_p\)。主控随机酉耦合定理与Bob退化DPI已给 \(0\le\ell_q-\ell_p\le N h_4(\eta)\)，因此任意趋零噪声增量都保持次线性泄漏。B18.62-64 的额外用途是其对实际小泄漏值的显式ROC/似然比依赖，特别是指数小泄漏，而不能把较弱的sqrt-N推论单独当作新瓶颈突破。


\clearpage

# C18：固定参考得分、真实噪声稀释与完整融合

本文件所有熵和 log 均为 bit，ln 为自然对数。最终 tight rate、有效物理缓冲余项以及有效 G 尾仍开放。最强有限新结果见 C18.27-28：固定参考混态扩张允许常数成本的物理 pair 删除，从而无长度偏移地控制完整融合和 ordinary/singlet 域差。C18.11-14 与 C18.24 中有关物理 G/r 的假设仍未证明。所有结果为本轮独立推导，无优先权主张。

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

取 0<=q<=p<3/4，r=lambda_p/lambda_q\ensuremath{\in}[0,1]。对 qubit replacement R(omega)=Tr(omega) I/2，直接比较 Bloch 收缩因子得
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
replacement 输出独立于 R 和保留输出，对 J 不起作用。更精确地，右端减去左端等于 2I(R:S|B)\ensuremath{\ge}0，B 是全部原物理 Bob 输出。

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
第一步的信用恰为 2I(R:B_new|B_old,S,j)\ensuremath{\ge}0。第二步用任意合法混态扩张的纯分解；不能断言完成态本身是原优化的完整纯化。此区分使得此前按输入完整纯化计算的 8j 罚项不再必要。

k+2j 为偶数，且 k+2j<=L。所有物理新增 spins 都经历 N_q，没有把它们作为无噪声辅助资源。

## C18.7 实际噪声-长度的精确随机 reduction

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

合并 C18.6-C18.11，并最大化 tau，得到真正全块长、全输入的实际 reduction：
\[
\boxed{
a_L(p)\le\mathbb E\,a_{K+2J}(q),\quad
K\sim\mathrm{Bin}(L,r),\quad
\Pr(J=j|K=k)=\frac{m_{k,j}m_{L-k,j}}{d_L}.}
\tag{C18.12}
\]
右侧所有长度均为合法偶数且不超过 L。最坏环境范数、最小谱值、迹距离解耦和有限数值外推都未使用。

可以保留 C18.2、C18.4、C18.6 中任意一组非负信用，得到更强的输入依赖比较。把纯分支得分替换为 a_(K+2J) 时还产生合法局部得分缺口。仅将全部信用重新命名并取 inf 并不产生新的有效界；要推进 buffered tensorization，仍需证明它们与联合-局部增益的额外关系。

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
Chernoff-Hoeffding 给 Pr(K>rL+u_L)<=1/[2(L+1)^2]，C18.13 给 Pr(J>v_L)<=1/[2(L+1)^2]。因此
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

对 j>J，直接用 J_j=2I(R:B)_j-3S(R)_j<=S(R)_j<=log dimR<=2n，避免按完成后更大的物理长度估计。因 b>=0，低分支平均可由其统一上界替代。因此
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
这里 L/(n+1)^2<=1/2<=phi/20。由 a_m/m<=1，2m-L=4J<=3phi，得到保守的统一归一化式
\[
\boxed{
\frac{a_L(p)}L\le\frac{a_{m(L)}(p)}{m(L)}
+4\sqrt{\frac{\log_2(L+1)}L}+\frac{G_{m(L)}(p)}L.
}
\tag{C18.21}
\]
原 Round16 技术常数15变为4；实际下降比例从3/4改为3/5。改进来自固定参考的严格信用，不是最终容量上界的新纪录。

## C18.11 新的完整融合尾 [条件性容量认证]

给偶数 N>=4096，沿真实 m(L) 下降至 terminal r\ensuremath{\in}[N,2N]。每个非 terminal parent>2N，孩子介于 parent/2 与3parent/5。令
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
因为 m_i<=L_i 且1-alpha>=0。选择 Σ_i delta_i=eta<=delta0，且整个[x-eta,x]⊆J，所有中间噪声合法。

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

已有连续性 0<=a_n(x-eta)-a_n(x)<=2n eta，因此R_N同样满足差<=2eta。C18.27给同噪声区间
\[
R_N(p(x))\le R(p(x))\le R_N(p(x))+2\eta+E_{\rm fus}^{(18)}(N)
+C_*(\alpha,\beta)\eta^{-\beta}(2N)^{-\alpha}+E_{\log}(N),
\tag{C18.29 CONDITIONAL}
\]
其中C_*=C/[1-(3/5)^(alpha/(beta+1))]^(beta+1)。beta>0时无约束最优eta=(beta C_*/2)^(1/(beta+1))(2N)^(-alpha/(beta+1))，若需则取合法上限截断。beta=0时可eta下降到0。所有阈值还须包含已证明物理缓冲界的n0；本文件没有给出它。

## C18.14 结构结论和仍缺失的物理桥梁

本轮得到了实际噪声参数与完整 singlet 长度间的精确随机 reduction，以及改善的完整融合。前者保留全部高阶重数和一个公共输入，不靠CV正则性；后者通过不扩大参考而严格移除不必要的 carrier 完成罚项。固定参考凸性中可见明确的非负信息信用。

这些结构没有将两份联合优化自动拆成两个单块最优值。目标区间 r>2/3 也说明纯稀释长度压缩不能单独完成一次二分。剩余物理命题仍是有限近最优性如何支付内部条件相关与外部局部重优化之间的比较。C18.24 的有效 r、实际正部面积预算及最终 tight rate 均 OPEN。

## C18.15 精确保留噪声稀释的非负信息信用

以下是 C18.6-12 的展开，不以重新命名信用宣称已证有效界。保持同一个输入纯化 R。令 S 为保留子集，J 为读出的 retained spin，Z 为完成态的一组纯分解标签。记 B 为全原 Bob，B_old 为保留旧 spins 的 N_q 输出，B_new 为 singlet 完成所增加的 Bob 输出。replacement 输出在条件 S 下独立，故可忽略。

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
这里 zeta^S 是固定 S 后带 spin 旗标的旧输出态，tilde-zeta^(Sj) 是固定 S,j 后完成 carrier 的输出态，hat-zeta^(Sj) 再保留纯分解标签 Z；每个均为对应正规化态。第一行分解标签 Z 的支撑全在合法 A_(k+2j)。每项均非负；它们分别来自虚拟噪声旗标、spin 旗标、额外 Bob 输出及凸分解。进一步以 a_(k+2j) 代替纯分支得分时，还应加上非负缺口 a_(k+2j)-t_(k+2j)(rho^(Sjz))。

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
将 C18.4-7 的稀释分别用于两块，并保留原始跨块 R/重数相干。原输入对 SU(2)×SU(2) 精确不变，故每个保留对 (S1,S2) 的 carrier 部分分别为 pi_j1 tensor pi_j2。两块各自完成 carrier 后，任意扩张凸性给合法 b_(k1+2j1,k2+2j2)。对子集的独立平均使用 S_n×S_n 不可约性，概率核精确因子化。因此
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
完全重复 C18.5-7，但没有 Bernoulli 保留数波动，得到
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

现在 k 取距离 rL 最近的整数，r=lambda_p/lambda_q，令 W 服从 C18.35。其均值与 Lp 的差不超过3/8，方差为 kq(1-q)+(L-k)3/16。对 canonical count V~Bin(L,p)，独立耦合已给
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

令 T_r(L,M) 为 C18.12 的随机长度核。在 L=2，T_r(2,2)=2r-r²，T_r(2,0)=(1-r)²。因此 r=s=1/2 时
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

由 m_nj<=2^n exp(-2j²/n)、d_j<=n+1 和项数<=n+1，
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

本节给出真正的 n 到 n-2 reduction。它只使用完整 singlet、实际物理置换和 iid 信道；不枚举码，也不假定输入谱平坦。所有偶数 n>=2 及全部 0<=p<=1 有效。记 U_ij 为物理 sites i,j 的 SWAP 在 A_n 上的表示，
\[
P_{ij}=\frac{I-U_{ij}}2,\qquad
c_n=\frac{n(n+2)}8,\qquad M_n=\binom n2.
\]
P_ij 投影到物理 pair ij 为 singlet 的子空间。在完整 A_n 中，该子空间恰为一个固定 pair singlet tensor 剩余 n-2 spins 的完整 A_(n-2)。设 S_i=sigma_i/2，总自旋 J=sum_i S_i，则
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
证明：展开 P rho P 的四项，并把 sum U 的标量值分别代入左右交叉项；恒等项系数为 (M_n-n(n-4)/2)/(4c_n)=3/(n+2)，每个共轭项系数为1/(4c_n)=2/[n(n+2)]。系数非负且总和1。所以同一个实际 instrument，在不读出结果时，是一个物理置换的凸混合。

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

每个 Z=ij 分支的输入都精确因子化为固定纯 pair singlet tensor 任意扩张 omega^(ij)_(R,A_(n-2))。通过 N_p 后，pair 的输出仍独立于 R 和剩余 Bob，所以其移除不改变分支 J。由 C18.3，每个分支 J<=a_(n-2)(p)。若原 omega_RA 纯，分支 R,A_(n-2) 也纯，其 J 本身就是合法残余输入的原得分。用 I(R:W|B)<=H_n 和其余负项非负，最大化得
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

若完整父长度2n 的 n 是奇数，不能写 b_n。令 j_min=1/2，nu=n+1 为最小合法偶数，则精确替代为 b_nu，长度求和有 J_n-1/2 项：
\[
a_{2n}(p)\le b_{n+1}(p)
+4\sum_{h=1}^{J_n-1/2}H_{n+1+2h}
+2\log_2\binom{n+3}3+2n\beta_{n,J_n}.
\tag{C18.52}
\]
因此新的删除定理能完全消去大 O(sqrt(n log n)) 的融合长度偏移；其代价是把原较好的 O(sqrt(log n/n)) 几何误差，换成同样可求和但更大的 O(log^(3/2)(n)/sqrt n) 得分误差。需要最小数值余项时仍可用 C18.11-14 的原 shifted 路线。

## C18.24 真正 dyadic 的条件尾公式

对任意偶数 N>=2，以 n=2^jN 反复应用 C18.50，不再需要半整数 shifted path。记 R=lim a_n/n（已知但无有效收敛模数），有
\[
\frac{a_N(p)}N\le R(p)\le\frac{a_N(p)}N
+\sum_{j=0}^{\infty}
\frac{\mathcal G_{2^jN}(p)+D_{2^jN}}{2^{j+1}N}.
\tag{C18.53}
\]
这里的 G 级数定性上已经有限，不能说其可求和性本身未知：合法 A_n tensor A_n 嵌入完整 A_(2n)，故 a_(2n)>=b_n>=2a_n。写 f_n=a_(2n)-b_n\ensuremath{\in}[0,D_n]，精确望远镜恒等式是 R-a_N/N=sum_j[G_(2^jN)+f_(2^jN)]/(2^(j+1)N)。各项非负，总和<=1。缺少的是对 N 有显式趋零速度的 G 尾估计。若另外独立证明 G_m<=C_G m^(1-zeta)，0<zeta<=1，对所有 m>=N 成立，则令 A=log2(N+1)、rho=2^(-1/2)，得到有效条件尾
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
具体地，长度求和项<=16sqrt(n)log^(3/2)(n+1)，twirl 项<=12log2(n+1)，尾项<=n/(n+1)^2；后两项分别不超过12和1倍同一基础函数。奇数 n 则以 nu=n+1 为合法 singlet 比较长度，并使用 J_n^th-1/2 个删除步骤。完整参考一直不变，且最终比较态由合法 input instrument 与实际 noisy completion 产生。

此式在所有噪声参数上统一地控制 unrestricted score 与完整 singlet score 的有限长度差；它不调用未知 Q 或近最优泄漏=o(n)。它消除了输入域变化所致的一个技术障碍，仍不能控制同一域中两份联合优化相对于分别局部优化的增益。

## C18.26 为什么相邻长度正则性还不能证明有效 G 尾

这是对上述有限接口的明确逻辑限制，不是实际退极化信道的反例。取任意非减序列 r_i\ensuremath{\in}[0,1/2]，r_1=r_2=0，定义抽象偶数长度分数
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

C18.48 的 O(log n) 增量还可用另一条实际机制强化为常数。取任意偶数 n>=2 的最优完整 singlet 输入与其原始纯化 R。固定物理 pair C，记 D 为其余 n-2 sites；实际 Bob 输出分别为 B_C、B_D。固定参考链式法则精确给
\[
t_{n,p}(\tau)=\mathfrak J_R(R:B_D)
+2I(R:B_C|B_D)\le\mathfrak J_R(R:B_D)+8.
\tag{C18.59}
\]
因为 dim B_C=4，CMI<=2log2(dim B_C)=4。此时只是丢弃 Bob 的两个实际输出；其余输入为 omega_RD=Tr_C psi，保留同一个 R，不能把它当成 Tr_C tau 的完整纯化。

omega_RD 精确 SU(2) 不变，且只含 spin j=0,1。这是原完整 singlet 要求 D 和 C 的 spin 匹配，而 C 只有 singlet/triplet 两种。读取已经块对角的 j 作为虚拟旗标，C18.4 的 Holevo 与 CMI 信用均非负。j=0 分支已经是 A_(n-2) 的任意参考扩张；j=1 分支增加两个实际 noisy spins 完成 carrier，成为 A_n 的任意参考扩张。C18.3/C18.10 因而给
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
C18.59-60 的左端对每个 C 均为 a_n，故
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

对 b_(n,m) 的最优输入，第二原始 singlet 块和全部跨块相关保持在同一状态中。在第一块丢弃 pair，j=0、j=1 分支分别给 b_(n-2,m)、b_(n,m)，其余步骤相同。分别作用两块后，将 C18.48-49 与新常数界取小，记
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
n 为偶数；奇数半长使用 C18.52 中的合法 nu=n+1，删除成本相应为2 sum_(h=1)^(J_n-1/2) gamma_(n+1+2h)。对所有偶数 n>=2，J_n<=2sqrt[n log2(n+1)]、log2(n+1)<=n 给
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


\clearpage

# D18：真实环境支撑旋转、近最优 Petz 参考不稳定性与独立审查

本分支全部对数以 bit 为单位；自然对数写作 \(\ln\)。最终 buffered converse、有效 \(\mathcal G_n\) 尾界、容量数值区间与解析 tight rate 仍开放。D18.1-D18.6 是本轮在实际输入域上推导的结构定理或障碍；后续章节独立核查其他分支，不以同源模型的一致意见代替证明。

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

## D18.3 Bob 与完整参考-Bob 态的参数漂移有统一有限控制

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

已逐式独立核查 A18.1-A18.17，结论通过，范围如下。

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
上述核心身份和不等式独立通过；随后核查 C18.19-29 的最终常数也通过：父长度至少8192时，子长度小于父长度的3/5，归一化融合成本常数4；多尺度积分、最优缓冲分配及同噪声终点的2η成本正确。已实际运行C分支5组精确证书，包括半块长度为奇数的8194情形。所有容量尾公式仍明确条件于未证明的物理增益界。

## D18.8 尚未关闭的核心缺口

本分支没有证明 \(b_n(p)\le2a_n(q_\delta)+r_I(n,\delta)\) 的有效次线性 \(r_I\)。D18.4 阻止用近最优态迹距离网格直接量化强恢复映射；D18.2 阻止未经对齐的规范环境跨噪声相对熵。两者均保留带权、同一输入、真实 bath 与有符号补偿的路线。A 的平坦记忆正规形、主控的固定错误重量 reduction 与 C 的完整融合改进通过独立审查；还需要一个只利用实际物理可实现性的内部补偿不等式。


\clearpage

# Pure-state local maxima of the score

All logarithms are base two. This finite lemma explains why local stationarity or a Hessian test alone cannot establish a global converse.

## P18.1 A general finite lemma

Let K:A->B be a finite-dimensional channel and E its true complementary channel. Suppose every pure input psi has Bob output B_psi >= mu I_B, for some 0<mu<=1. Let tau be a mixed state with largest eigenvalue 1-epsilon, and choose a corresponding pure eigenvector psi. Then
\[
\tau=(1-\epsilon)\psi+\epsilon\sigma,\quad \sigma\psi=0,
\qquad S(\tau)=h_2(\epsilon)+\epsilon S(\sigma).
\tag{P18.1}
\]
The nonnegativity of D(B_tau||B_psi) gives
\[
S(B_\tau)\le-\operatorname{Tr}B_\tau\log B_\psi
=(1-\epsilon)S(B_\psi)-\epsilon\operatorname{Tr}B_\sigma\log B_\psi
\le(1-\epsilon)S(B_\psi)+\epsilon\log(1/\mu).
\tag{P18.2}
\]
Environment entropy concavity, retaining the whole true environment, gives
\[
S(E_\tau)\ge(1-\epsilon)S(E_\psi)+\epsilon S(E_\sigma).
\tag{P18.3}
\]
The pure-input output BE is pure, so S(B_psi)=S(E_psi). Thus
\[
I_c(\tau,K)\le\epsilon[\log(1/\mu)-S(E_\sigma)]
\le\epsilon\log(1/\mu),
\]
and for t_K=2I_c-S(input),
\[
\boxed{t_K(\tau)\le2\epsilon\log(1/\mu)-h_2(\epsilon)-\epsilon S(\sigma).}
\tag{P18.4}
\]
If 0<epsilon<mu^2, then h_2(epsilon)>epsilon log(1/epsilon)>2epsilon log(1/mu). Consequently t_K(tau)<0. Every pure input has t_K=0.

## P18.2 Application to the actual depolarizing problem

For total nonidentity probability 0<p<1/4,
\[
\mathcal N_p=\left(1-\frac{4p}{3}\right)\mathrm{id}
+\frac{4p}{3}\mathcal R,\qquad \mathcal R(X)=\operatorname{Tr}(X)I/2.
\]
The all-replacement branch of N_p^(tensor N) has weight (4p/3)^N and output I/2^N. Hence, on every legal embedded domain,
\[
B_\psi\ge(2p/3)^N I,\qquad \mu=(2p/3)^N.
\]
It follows that every mixed input satisfying
\[
0<1-\lambda_{\max}(\tau)<(2p/3)^{2N}
\]
has strictly negative score. The pure inputs form a plateau of non-strict local maxima with score zero. They are not isolated strict maxima, because other nearby pure inputs have the same score. Whenever the global maximum a_N is positive, these are suboptimal local maxima.

The neighborhood is explicit but exponentially small, and this lemma gives no capacity bound. Its role is diagnostic: local second-order constraints may be useful necessary conditions, but they cannot by themselves characterize globally near-optimal states. This conclusion was independently checked by the adversarial branch.


\clearpage

# 平坦 singlet 输入的有限相对熵恒等式（继承基础的自含证明）

本节重述并证明前轮已经使用的恒等式，不计为本轮新的物理发现。它使本轮 A 的外部平坦记忆障碍无需依赖未附上的旧稿。所有 logarithms base two。

取偶数 n，完整 singlet 投影 Pi_0，维数 d_n=Cat_(n/2)，omega_n=Pi_0/d_n，zeta_n=I/2^n，c_n=n-log d_n。实际退极化 Bob 输出 B=N_p^n(omega_n)，完整规范环境输出 E=E_p(omega_n)。Pauli word P 的权重为 w_p(P)=(1-p)^(n-|P|)(p/3)^|P|。在 Pauli-label 环境基中
\[
(E_p(\rho))_{P,Q}=\sqrt{w_p(P)w_p(Q)}\operatorname{Tr}(Q^\dagger P\rho).
\]
因此 E_p(zeta_n)=diag w_p，且 E_p(rho) 的对角对每个 rho 都恰为 w_p。由 N_p^n(zeta_n)=zeta_n 及相对熵 DPI，
\[
D_B:=D(B\Vert\zeta_n)=n-S(B)\in[0,c_n],
\]
\[
D_E:=D(E\Vert\operatorname{diag}w_p)=nh_4(p)-S(E)\in[0,c_n],
\quad h_4(p)=h_2(p)+p\log_2 3.
\tag{F18.1}
\]
代入 t=2S(B)-2S(E)-S(omega_n) 给精确等式
\[
\boxed{t_{n,p}(\omega_n)=n[1-2h_4(p)]+c_n-2D_B+2D_E.}
\tag{F18.2}
\]
故上下界为 n[1-2h4]-c_n 与 n[1-2h4]+3c_n。

为给维数亏损一个无渐近常数界，中央二项式系数是 n+1 个二项式系数的最大项，因此 binom(n,n/2)>=2^n/(n+1)。由 Cat_(n/2)=binom(n,n/2)/(n/2+1)，
\[
d_n\ge\frac{2^n}{(n+1)^2},\qquad0\le c_n\le2\log_2(n+1).
\tag{F18.3}
\]
又 t=S-2ell<=S<=log d_n，故 a_n<=n-c_n。令 Q 与 A_n 为纯最大纠缠态，Q 边缘严格平坦；真 Stinespring 的纯化对偶给 t(A_n|Q)=-t(omega_n)。所以
\[
d_K(Q)-\delta_K(\omega_n)
=-t_K(\omega_n)-a_n\ge2n[h_4(p)-1]-2c_n.
\tag{F18.4}
\]
在 p\ensuremath{\in}[3/14,1/4) 上，h4 单调，h4(3/14)=log14-(11/14)log11>15/14；最后严格不等式等价于整数证书 14^14>2^15 11^11。因此 n>=256 偶数时 F18.4>n/7-4log(n+1)>0。n=256 时 log257<9 且256/7>36，之后 log(n+1)/n 递减。这是外部扩张的严格线性障碍，不声称该 Q 是另一个实际 Bob 块内部可达的近最优记忆。


\clearpage

# Round18 独立最终审查

审查者D逐项展开了关键公式、参考系统、真实互补、合法输入域、概率归一化、优化与极限顺序。下面的“通过”表示在原文声明的前提与范围内证明通过；同源模型的一致意见本身不作证据。最终有效增益尾、有效buffer余项与tight rate仍未证明。

## 1. 最终通过范围

| 文件/分支 | 独立核查范围 | 结论与限制 |
|--|--|--|
| A：输入与最优性 | A18.1-46 | 高效仪器平坦正规形、有限近最优曲率、Gaussian block lift、有限弱相关局部信用均通过；弱相对相关仍为额外条件 |
| B：完整环境与响应 | B18.1-64 | 态相对Petz、带权spin修复、有限共享模时间、BS障碍、弱相关接口、完整环境pinching、真实互补CMI对偶、精确ROC响应均通过；不得省略内部相关预算 |
| C：归约与整体桥梁 | C18.1-67 | thinning、完整融合、条件多尺度桥、固定retention、物理输入到singlet、常数成本长度降二均通过；联合量子优化仍保留 |
| 主控：误差运输 | T18.1-20 | 耦合随机酉、任意量子条件、固定Pauli重量、完整flag罚项均通过 |
| 主控：计数高斯化 | G18.1-16 | 正态Stein常数、正概率clip/round、量子记忆信息误差、两块优化及dyadic求和全部通过 |
| 主控：纯态平台 | P18.1-4及实际退极化应用 | 非严格纯态局部最大平台通过；不是孤立严格最大点，亦非容量界 |
| 主控：平坦输入基础 | F18.1-4 | 平坦输入相对熵恒等式、外部flat记忆障碍与参数证书通过；不是内部近最优反例 |
| 主控：整体有限规约 | I18.1-24及附加响应公式 | 有效几何/域/Gaussian误差、精确未知收益尾接口、信用与量词通过；已核对cut平均与维数条件 |
| 中文结论概览 | 主要公式与结论范围 | 主定理与开放状态一致；ROC宽度推论应与已有连续性比较后定位 |

以下给出新增部分的独立推导，便于核查。

## 2. Gaussian计数reduction：常数与量词

采用Ross原文Lemma2.5(2)的一维Stein解导数界。若独立中心化X_i满足Σv_i=1、v_i=E X_i²，W=ΣX_i、W_i=W-X_i，则
\[
\mathbb E[Wf(W)]=\sum_i v_i\mathbb E f'(W_i)+R,
\quad |R|\le\tfrac12\|f''\|_\infty\sum_i\mathbb E|X_i|^3.
\]
同时
\[
\begin{aligned}
\left|\mathbb E f'(W)-\sum_i v_i\mathbb E f'(W_i)\right|
&\le\|f''\|_\infty\sum_i v_i\mathbb E|X_i|\\
&\le\|f''\|_\infty\sum_i\mathbb E|X_i|^3.
\end{aligned}
\]
最后一步使用E|X|\ensuremath{\le}√E X²及(E X²)^(3/2)\ensuremath{\le}E|X|³。对1-Lipschitz测试h，||f_h''||∞\ensuremath{\le}2，因此
\[
W_1(W,Z)\le3\sum_i\mathbb E|X_i|^3.
\]
对K~Bin(N,p)重新乘标准差，
\[
W_1(K,Np+\sqrt{Np(1-p)}Z)
\le3[p^2+(1-p)^2]\le3.
\]
clip到[0,N]是1-Lipschitz并保持K；最近整数round另付至多1/2，故W1(K,G)\ensuremath{\le}7/2。端点和内部概率均为正态CDF差，严格定义一个正概率CPTP混合，而非带符号近似。

对同一兼容输入ρ_CYA，f_k=I(Y:B_k|C)由实际单Pauli壳层耦合满足Lip(f)\ensuremath{\le}log_2(3N)。任意count law μ的真实输出为
\[
I(Y:B_\mu|C)=\mathbb E_\mu f_k-c_\mu,
\quad c_\mu=I(Y:K|BC)\in[0,H(\mu)].
\]
K与CY独立，故没有额外I(Y:K|C)项。两个c均非负，其差只需支付最大熵上界。于是
\[
|I(Y:B_p|C)-I(Y:B_G|C)|
\le\tfrac72\log_2(3N)+\log_2(N+1).
\]
完整纯化的t=2I(R:B)-3S(R)乘2；条件t是两个兼容Bob MI之差，乘4。壳层内部的完整量子态、简并、全部输入秩及参考均保留。

对两块联合优化，依次替换每块，以另一个Bob作为量子条件；未替换块的R:C相关不变。故单块误差Z_n时，b误差\ensuremath{\le}2Z_n、G误差\ensuremath{\le}4Z_n。没有把full A_(2n)误写成A_n\ensuremath{\otimes}A_n。

G18.15的显式dyadic常数也正确：
\[
Z_{2^jn}\le7\log_2(3n)+2\log_2(n+1)+9j,
\quad \sum_{j\ge0}2^{-j}=\sum_{j\ge0}j2^{-j}=2.
\]
所以Σ_j Z_(2^jn)/(2^jn)\ensuremath{\le}[14log_2(3n)+4log_2(n+1)+18]/n。此处可求和的只是已知近似误差，不是尚未知的增益。

## 3. A的Gaussian矩阵提升与非线性局部信用

设ω=I_U/m\ensuremath{\otimes}τ，±H\ensuremath{\le}ω，C=m(I\ensuremath{\otimes}τ^-1/2)H(I\ensuremath{\otimes}τ^-1/2)，则||C||\ensuremath{\le}1。对对角块、非对角实虚块取系数√m、√(2m)，得到Hermitian无迹方向X_i。相对方差恰为
\[
\sum_i(\tau^{-1/2}X_i\tau^{-1/2})^2
=\frac1m\operatorname{Tr}_U C^2\preceq I.
\]
这里2[(ReZ)²+(ImZ)²]=ZZ†+Z†Z，对非交换块也成立。平坦乘积参考的三个BKM二次型按Gaussian二阶平均精确恢复；没有额外m误差因子。

Tropp tail选L²=2ln(2d/η)后，
\[
\mathbb E[\|Z\|^2\mathbf1_{\{\|Z\|>L\}}]
\le\eta(L^2+2).
\]
坏事件曲率\ensuremath{\le}3g_τ(X)\ensuremath{\le}3||Z||²，故尾系数3正确。good事件使用A18.30的有限近最优曲率；其δ项的平均可按概率\ensuremath{\le}1上界，Bob metric项为非负，可将good平均扩大为全平均。

有限相关积分中
\[
j(\kappa)=\kappa+(1-\kappa)\ln(1-\kappa)
=\kappa^2\int_0^1\frac{1-v}{1-\kappa v}\,dv.
\]
选择h²=4jL²\ensuremath{\le}1/4，局部重优化亏损项恰支付δ/2，留下-δ/2。其余64j²L²/(9ln2)、3jη(L²+2)/ln2、2κ³/[3ln2(1-κ²)]均逐项通过。

分析性局部ensemble由每个good Gaussian方向的τ±(h/L)X成对产生，bad方向使用τ；严格保持原局部输入重心，不声称来自原内部记忆的可测posterior。弱相关sandwich及其高权重仍未从实际Kn近最大条件推出。

## 4. B的完整环境pinching修复

按Pauli总重量pinch，固定任意共同量子参考J有精确直和
\[
\widehat E_{p,J}=\bigoplus_k w_p(k)\,\xi_{JE}^{[k]},
\]
条件态ξ与p无关，k独立于J。对任意J，pinching熵增g_J属于[0,H(w)]：随机酉平均给下界；相干复制k后环境熵H(w)，Araki-Lieb给上界。

故任意量子CMI损失g_CY-g_C属于[0,H(w)]，下界来自DPI。把k复制给Bob后的真实全部互补恰为上述pinched环境；原Bob不变时它不是自由的环境坐标替换。完整纯化下
\[
\ell_p-\sum_kw_k\ell_k=I(R:k|B),\qquad
t_p=\sum_kw_kt_k-2I(R:k|B).
\]
跨p,q的相对熵由直和链式法则严格等于D(w_p||w_q)=N d_Bern(p||q)。因此D分支发现的规范环境支撑旋转可以在O(logN)带权信息误差内修复；原环境的trace距离没有因此变小。

条件债务的有号误差[0,4H(w)]通过。条件t的两个熵增分别属于[0,H(w)]，故误差2b-2H(w)+2c属于[-2H(w),2H(w)]，不能一概套用完整纯化的单边号。

最后B18.57-59与G18.13a/b还有一个不用环境对齐的强化。固定CYWA纯，则任何真实完整Stinespring输出CYWBE纯，故
\[
I(Y:E|C)=S(Y|C)+S(Y|WB)
=S(Y|C)+S(Y|W)-I(Y:B|W).
\]
前两项由共同输入固定，因此Gaussian Bob CMI运输界以同一常数直接控制真实完整环境CMI。这里比较的是各自环境的信息数值；不声称原环境跨p相对熵有限。

### 同一输入的有限响应宽度

B18.60-64还由同一个非负壳层剖面证明了精确二项ROC限制。设S=S(τ)>0，f_k=ell_k/(2S)\ensuremath{\in}[0,1]，则E_p f=(ell_p-θ_p)/(2S)\ensuremath{\le}ell_p/(2S)。最大化E_q f的有限线性规划，因二项似然比随k递增，最优测试为一个高重量尾部加单阈值随机化。该逐项符号证明及α=0、1端点均正确。

Cauchy-Schwarz给完整参考的显式响应上界
\[
\ell_q\le\sqrt{2S\ell_p
\left(1+\frac{(q-p)^2}{p(1-p)}\right)^N}+H(\mathrm{Bin}(N,q)),
\]
还可与2S的平凡界取小。若输入族满足已给定的ell_p=o(N)、p位于紧区间，则任何固定c下q=p+c/√N仍有ell_q=o(N)；泄漏达到正线性比例需要√N(q-p)\ensuremath{\to}∞。这只传递已给定的实际泄漏值，不提供该值的有效收敛模；固定正常数噪声间隔时可退化为平凡界。

这个√N推论不是当前最强的连续性结论。令λ_p=1-4p/3、η=(q-p)/λ_p，则N_q=N_η\ensuremath{\circ}N_p。IID Pauli位移D的熵为Nh4(η)，实际Bob运输与纯化对偶给
\[
0\le\ell_q-\ell_p\le N h_4(\eta).
\]
因此紧区间中任何q_N-p\ensuremath{\to}0都保持给定的ell_p=o(N)。ROC公式的额外用途在其对**实际ell_p数值**（尤其指数小泄漏）的显式统计依赖；不能单凭√N推论宣称突破了既有响应连续性瓶颈。

## 5. C的相邻物理长度定理与融合移位消除

设n\ensuremath{\ge}4为偶数，U_ij是swap，P_ij=(I-U_ij)/2。总singlet代数给
\[
\sum_{i<j}P_{ij}=c_nI,\qquad c_n=n(n+2)/8.
\]
Kraus P_ij/√c_n组成TP仪器。设M=binom(n,2)，直接展开非选择映射：
\[
\mathcal E_n(X)=\frac3{n+2}X+
\frac2{n(n+2)}\sum_{i<j}U_{ij}XU_{ij}^*.
\]
系数非负且总和为1。实际iid噪声与所有swap协变，每个随机酉分支的固定参考J_R相同。忘掉M+1种随机酉标签，损失为2I(R:label|B)\ensuremath{\le}2log_2(M+1)。揭示原投影仪器标签只提高J_R，且
\[
J_R(\mathrm{flag})=\sum_zp_zJ_{R,z}-I(R:z)
\le\sum_zp_zJ_{R,z}.
\]
每个pair投影分支精确分离一个纯singletpair，其余属于合法A_(n-2)扩张。pair噪声输出与其余独立；固定参考凸性给分支J_R\ensuremath{\le}a_(n-2)。所以
\[
0\le a_n-a_{n-2}\le2\log_2[\binom n2+1],
\quad0\le b_n-b_{n-2}\le4\log_2[\binom n2+1].
\]
两块版保留跨块纠缠，两个记录熵相加即可。与完整融合结合，对偶数n消除子长度移位：
\[
\begin{aligned}
a_{2n}\le{}&2a_n+\mathcal G_n
+2\log_2\binom{n+3}3+2n\beta\\
&+4J\log_2[\binom{n+2J}2+1].
\end{aligned}
\]
J=O(√(nlogn))时，已知归一化误差O(log^(3/2)n/√n)，可沿dyadic求和。尚未控制G_n。一般偶数父长度的原shifted版仍可用于奇数半块；这里没有把半整数J误作可迭代降二次数。

C18.30-42的精确信用分解、实际丢弃子系统泄漏DPI、两块thinning的平均因子化核、固定retention count law、非半群校准与任意物理输入到singlet的有限比较也通过。

完整融合中γ_(n,j)=m_(n,j)²/d_(2n)是**随机置换/半cut平均**后的输入无关权重，固定cut的权重可依赖输入。正确步骤是从最大点平均尾概率后，选一个尾概率\ensuremath{\le}β的单一物理置换；实际iid协变保持得分，再对该选定态twirl。不能把平均权重误说成每个固定cut的精确权重。

### 更强的常数删除界

C随后给出的常数删除论证也独立通过。取完整singlet最大输入，保留同一参考R，直接丢掉任一物理pair的Bob输出C。因为dimC=4，
\[
J_R(B_{rest}C)-J_R(B_{rest})
=2I(R:C|B_{rest})\le8.
\]
输入剩余n-2 spins只含j=0,1。揭示j旗标的信用非正；j=0分支\ensuremath{\le}a_(n-2)，j=1通过实际有噪声的两spin完成后\ensuremath{\le}a_n。因此对该pair的输入singlet概率p0，
\[
a_n\le p_0a_{n-2}+(1-p_0)a_n+8.
\]
平均全部pair，sumP=c_nI给平均p0=(n+2)/[4(n-1)]>0，故
\[
0\le a_n-a_{n-2}\le\frac{32(n-1)}{n+2}\le32.
\]
任意异长度第二块保留全部相关，给相同单块删除界；依次删除两块得到0\ensuremath{\le}b_n-b_(n-2)\ensuremath{\le}64(n-1)/(n+2)\ensuremath{\le}64。于是原融合的已知长度移位成本可由64J替代上面较弱的4Jlog计数成本，归一化误差改进为O(√(logn/n))。

这种自洽消元使用p0的严格物理平均下界，既不需要局部边缘近最优，也不使用未知Q。它仍未限制联合优化增益G。

最终C18.63-66的统一常数也通过：J\ensuremath{\le}2√(nA)、A=log_2(n+1)\ensuremath{\le}n给hatD_n/(2n)\ensuremath{\le}72√(A/n)；同偶数长度unrestricted/singlet得分差\ensuremath{\le}80√(nA)。令ρ=2^-1/2，已知dyadic成本可取
\[
\widehat E_{del}(N)=72\sqrt{\frac{A}{N}}
\left[\frac1{1-\rho}+\frac{\rho}{2A(1-\rho)^2}\right],
\quad A=\log_2(N+1).
\]
该常数较松，有限数值优化仍可取与旧shifted成本的较小值。

### 精确dyadic核算

实际输入包含A_m\ensuremath{\otimes}A_m⊂A_(2m)，所以f_m=a_(2m)-b_m\ensuremath{\ge}0。令N偶数、m_j=2^jN，继承的极限给精确式
\[
R-\frac{a_N}{N}
=\sum_{j\ge0}\frac{\mathcal G_{m_j}+f_{m_j}}{2m_j}.
\]
所以实际G级数的定性可求和性已经成立；缺的是有效可计算尾。不能把“尚无有效尾”写成“实际级数可能发散”。若显式删除/融合上界f_m\ensuremath{\le}D_m有已知总成本E_del(N)，且Gaussian增益满足|G_m-G_m^G|\ensuremath{\le}4Z_m，那么
\[
\left|R-\frac{a_N}{N}
-\sum_{j\ge0}\frac{\mathcal G^G_{m_j}}{2m_j}\right|
\le E_{del}(N)
+\frac{28\log_2(3N)+8\log_2(N+1)+36}{N}.
\]
该式仍以未知Gaussian增益级数为主项，不是已经得到容量区间。C的抽象慢收敛序列障碍也正确，且它只反驳由这些有限接口推断统一有效尾的逻辑，不是实际退极化反例。

## 6. D的实际近最优Petz障碍：最终加强版

D18.4使用精确联合最大点Ω的**特征基**选择方向P，满足c=TrΩP\ensuremath{\le}2/D与物理Bob方向权重b\ensuremath{\le}2/D，D=Cat(n/2)²。于是Ω=(1-c)Ω'+cP严格正交，迹距离恰c；不再使用gentle投影的平方根误差。

真实重心的Holevo信用直接给
\[
(1-c)[b_n-T(\Omega')]+cb_n\le h_2(c),
\quad b_n-T(\Omega')\le2h_2(2/D).
\]
相对似然M\ensuremath{\ge}(1-p)^(2n)D/4\ensuremath{\ge}(9/4)^n/[4(n+1)^4]=L_n。整数9^20>16·21^4·4^20及单调比值给全部偶数n\ensuremath{\ge}20有L_n>4。选择u=1/(M+1)、v=2/(M+2)，两实际参考的迹距离\ensuremath{\le}1/M，两个绝对近最优缺口均\ensuremath{\le}2h_2(2/D)+2nζ_n+3h_2(ζ_n)，ζ_n=2/L_n。

精确Petz似然恒等式使相应测量效应的最大特征值分别1/2、2/3，从而恢复映射diamond距离\ensuremath{\ge}1/3。该结论对所有0<p<1/4统一成立，不靠p=1/5或未知容量阈值。它针对不同输入参考之间的最坏恢复范数，不反驳同一输入两时刻cocycle、带权熵比较或最终buffer界。

每个固定n,p>0时参考到Petz映射仍在有限维紧状态空间上一致连续。这里否定的是随n增长具有poly(n)常数的统一Hölder模，不是有限n的不连续性。

## 7. 证书与最终状态

- audit/verify_support_and_petz.py：物理spin关系、实际n=2环境支撑、非交换Petz谱与n\ensuremath{\ge}20阈值，精确整数/有理数证书PASS。
- kernel/verify_state_relative_reverse.py：4组精确检查，D实际重跑PASS。
- bridge/certify_thinning_fusion.py：含第6组全singlet基矩阵单位物理仪器证书，D已实际重跑，6组PASS。
- kernel/verify_environment_shells.py：D已实际重跑，5组PASS，rank-two真实四spin singlet参考状态的85144个精确壳层矩阵元素通过。
- verification/verify_error_transport.py：D已实际重跑，56个计数耦合、10组实际四spin完整参考矩阵、6个集体生成元检查PASS。
- 有限证书只检查所列有限实例与代数校准；所有全块长命题依赖对应解析证明。

尚未取得实际Kn的有效r_I(n,δ)、有效G_n尾、有效正部响应面积界、新容量数值区间或最终tight rate。当前正面结果使计数涨落、支持对齐、记忆谱和平凡长度移位等成本可被明确控制；真正缺口仍是壳层内部完整量子共同可实现性如何支付联合优化相对于合法局部重优化的优势。

最终文件级审查已经完成。主控整合稿已明确：cut自旋权重仅在置换平均后输入独立；flat-memory的显示误差要求n\ensuremath{\ge}4且dimU,dimA\ensuremath{\le}2^n；Petz障碍不声称固定n不连续。上述三个量词现均与分支证明一致。


\clearpage

# 主控一手文献核查：跨领域工具与准确迁移范围

检索与读取日期：2026-10-21。全文读取范围、已知定理与本任务新增推导分别列出；仅看摘要的来源明确注明，不作为已读全文定理。四分支另各有详细文献表。未检索到同一句表述不构成原创优先权声明。

## 1. 正态逼近及连续变量接口

Nathan Ross, *Fundamentals of Stein's method*, Probability Surveys **8**, 210-293 (2011), https://arxiv.org/pdf/1109.1880 。主控读取概率度量定义、Lemma2.5(2)、Theorem3.1及独立和的上下文；kernel与audit另独立读同一原文。实际使用的外部输入仅是1-Lipschitz测试的Stein解满足 ||f''||<=2。G18.4-9明确给出leave-one-out三阶矩计算及clip/round误差；没有把原文不同的四阶矩Theorem3.2错引为本轮三阶矩界。新的量子接口来自实际shell displacement和带旗标CMI，非Ross原文的量子定理。

Joel A. Tropp, *User-Friendly Tail Bounds for Sums of Random Matrices*, Found. Comput. Math. **12**, 389-434 (2012), https://tropp.caltech.edu/papers/Tro11-User-Friendly-preprint.pdf 。主控读取Theorem4.1及Eq.(4.2)-(4.4)；A/D读取证明和积分尾上下文。采用已知matrix Gaussian series tail，并在A18.36自行证明实际量子块的方差和<=I。输入支撑维数d出现在对数中，量子记忆维数m已由共同平方和消去。该外部尾界不保证实际内部态具弱相关sandwich。

## 2. microcanonical channel 与表示结构

Philippe Faist and Sumeet Khatri, *Maximum channel entropy principle and microcanonical channels*, https://arxiv.org/html/2508.03994v1 。主控读摘要、结果概览、Theorem6.1 constrained channel postselection及Corollary6.2的iid-input陈述。其Schur-Weyl/type方法启发保留operator-valued shell；没有将iid输入或固定局部维数的结论升级为本任务任意高秩singlet输入。我们的Pauli count只有N+1标签，完整量子shell仍保留，故相关信息量的有限误差另有直接证明。

近期算子可模拟、PODS及entropy-cost semigroup文献曾一并核查；本轮未从中调用一个适用于当前非平稳全参考signed-score的现成converse。具体沿用限制在各分支文献表及前轮基础中说明。

## 3. 恢复、retrodiction、相对几何及量子条件

M. Junge, R. Renner, D. Sutter, M. M. Wilde, A. Winter, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, AHP **19**, 2955-2978 (2018), https://arxiv.org/pdf/1509.07127 。主控核查Theorem2.1、Remark2.2及Corollary4.1/4.2，B/D详细核查shared modular-time预算。固定参考的DPI缺口恢复定理不等于随n一致的Petz映射稳定性，也不能把内部相关缺口删除。

A. J. Parzygnat and F. Buscemi, *Axioms for retrodiction: achieving time-reversal symmetry with a prior*, Quantum **7**,1013 (2023), https://arxiv.org/html/2210.13531v2 。主控读摘要、引言和结果概览；B读Sec.3/4及AppendixC。普通态相对Petz的两时刻cocycle是已知背景；不能把平均rotated recovery当作自治半群或无条件因子化。

C. Hirche, C. Rouzé, D. Stilck França, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, Quantum **6**,862 (2022), https://arxiv.org/html/2011.05949v4 。A实际核查complete/fully quantum量词和tensorization。这里一个最大点的普通Hessian不是全域complete less-noisy序；本轮只在受控路径证明有限提升。

N. Datta, F. Hirche, A. Winter, *Convexity and Operational Interpretation of the Quantum Information Bottleneck Function*, https://arxiv.org/html/1810.03644v3 ，以及M. Hayashi, Y. Yang, *Efficient algorithms for quantum information bottleneck*, https://arxiv.org/pdf/2208.10342v2 ，J. He, J. Saunderson, H. Fawzi, *A Bregman Proximal Perspective on Classical and Quantum Blahut-Arimoto Algorithms*, https://arxiv.org/pdf/2306.04492v3 。A核查相应旗标、收敛及relative-convexity前提；它们启发合法局部重优化与相对曲率，没有替当前非凸score提供已验证的全局算法保证。

C. H. Bennett, H. J. Bernstein, S. Popescu, B. Schumacher, *Concentrating Partial Entanglement by Local Operations*, https://arxiv.org/pdf/quant-ph/9511030 。A读取Schmidt projection和Procrustean method。精确谱拉平滤波是已知思想；本轮新增分析是任意混合量子记忆的TP仪器、失败权重、兼容外部条件及局部信用的一体化有限正规形。

## 4. 容量与最新谱方法：任务及参数不能混同

Z. Song, X. Wang, M. Tomamichel, K. Fang, *Approximate majorization and high-order capacity of quantum depolarizing channels*, https://arxiv.org/html/2609.37240v1 。主控读全文可见的引言、approximate-majorization/log-determinant结果及其classical high-order capacity应用。本轮可借鉴“先找强结构，再控制目标泛函”的研究方式，但其CLASSICAL通信定理不控制本任务完整参考环境泄漏；原文引言也明确区分未解决的quantum capacity。

A. Agarwal et al., *Enhanced quantum capacity thresholds from symmetry*, https://arxiv.org/abs/2605.09138 （主控读取一手摘要，未将未读全文细节作为证明）。该工作展示representation/degeneracy可产生更好的可达见证；它不提供本轮所需全输入converse。

A. Krohn-Grimberghe, *A certified lower bound on the quantum-capacity threshold of the depolarizing channel*, https://arxiv.org/html/2608.15870v2 。主控读取引言、参数约定和认证框架说明。本轮未重跑其45-copy证书，也未把其具体阈值计为我们的结果。其per-Pauli参数须乘3才是本任务总错误概率。参考价值是明确分离构造、解析单调性和exact-arithmetic最终符号证书；有限精确测试不替代本任务全n不等式。

## 5. 障碍不是总体否定

G. Bai, F. Buscemi, V. Scarani, *A quantum entropy production operator*, https://arxiv.org/html/2412.12489v3 。B读取Sec.III及BS-Umegaki差异；本轮实际绝对近最优例子限制把该平均entropy-production替换成ordinary MI。它不否定entropy-production工具的一切可能用途。

T. Cubitt et al., *Unbounded number of channel uses are required to see quantum capacity*, https://arxiv.org/pdf/1408.5115 。D读取主文任务量词。一般变化维数／信道族的困难不能当作固定qubit depolarizing不存在有效尾的定理；本轮仍需利用具体物理结构。

更多精确源（Audenaert连续性、高效仪器及locking等）见四个LITERATURE.md。所有实际调用定理均标注支撑、参考和范数；没有使用二手综述替代技术引理。


\clearpage

# A18 一手文献核查与适用边界

检索与读取日期：UTC 2026-10-21。先核查统计比较、量子信息瓶颈及相对几何，再沿得到的平坦记忆结构核查纠缠滤波与矩阵级数。本轮只推进两条机制：①保留概率与局部信用的高效仪器正规形；②有限近最优性曲率及其受控量子提升。没有把论文中的已知定理当成本轮原创结论。

## 1. Hirche-Rouzé-Stilck França：统计比较的量词

- **论文**：*On contraction coefficients, partial orders and approximation of capacities for quantum channels*, arXiv:2011.05949v4，Quantum 6,862 (2022)。
- **一手全文**：https://arxiv.org/html/2011.05949v4 。
- **实际读取**：§2 中普通、complete 与 fully quantum less-noisy/more-capable 定义；§3.1，尤其 Lemma3.1 的 tensorization 条件。
- **可迁移结论**：量子参考是定理假设的一部分。全路径相对熵比较与一个输入点的 Hessian 必要条件具有不同量词；普通经典 ensemble 检验不能自动替代 complete order。
- **本轮使用**：A18.11-14 明确保留这一边界；只在平坦乘积参考和相对受控有限路径给出可证明的提升，不宣称全域信道序。
- **不可迁移**：没有已知 complete 比较可以直接施加于当前两个有符号 entropy 项；完整 singlet 的外部平坦纠缠障碍仍存在。
- **检索记录**：、。

## 2. Datta-Hirche-Winter：量子瓶颈与旗标凸化

- **论文**：*Convexity and Operational Interpretation of the Quantum Information Bottleneck Function*, arXiv:1810.03644v3 (2019)。
- **一手全文**：https://arxiv.org/html/1810.03644v3 。
- **实际读取**：§II 的两种模型 Eq.(4)/(5)；§III Theorem1 的 classical flag 证明；§V 的 privacy-funnel 与非加性限制。
- **可迁移结论**：固定边缘的 quantum bottleneck 优化需要保留参考来源；保留独立或可辨认经典旗标后，互信息可以严格按概率分解。
- **本轮使用**：启发把仪器记忆与合法局部重优化信用一起平均。A18.12 的重心等式由本任务熵展开自行证明。
- **不可迁移**：该文的优化曲线性质不等于当前非凸 t 的全局加性，也不给实际内部输出后选态一个原信道前的输入 posterior。
- **检索记录**：。

## 3. Buscemi-Das-Wilde：高效仪器与完整 side information

- **论文**：*Approximate reversibility in the context of entropy gain, information gain, and complete positivity*, arXiv:1601.01207v3，PRA93,062314 (2016)。
- **一手全文**：https://arxiv.org/pdf/1601.01207v3 。
- **实际读取**：高效仪器一个结果对应一个 Kraus 的定义；PDF 第5-7页的 Theorem4、Theorem5 与 quantum side information 推导，Eq.(73)-(84)。
- **可迁移结论**：保留效率条件与全部量子 side information 后，测量信息增益具有可逆性解释。不能把未保留的 Kraus 细分默认为无成本。
- **本轮使用**：A18.2 直接构造仪器的真 Stinespring，通过 CMI 对偶证明损失\ensuremath{\le}H(Z)；未调用恢复保真度或该文的操作协议。
- **不可迁移**：本任务需要的是带符号 score 和局部重优化，不是单个测量的信息增益趋零。无需也没有假设其趋零。
- **检索记录**：、、；题名/版本复核 。

## 4. Hayashi-Yang：瓶颈算法的收敛条件

- **论文**：*Efficient algorithms for quantum information bottleneck*, arXiv:2208.10342v2，Quantum 7,936 (2023)。
- **一手全文**：https://arxiv.org/pdf/2208.10342v2 。
- **实际读取**：引言与广义量子 IB 目标 f_α；Theorem1 的条件(A1)及其收敛讨论，尤其 classical source 与 quantum representation 的区分。
- **可迁移结论**：迭代目标改善和全局最优保证要分别验证；后者依赖明确条件。
- **本轮使用**：只据此排除未经核验就将数值定点或 KKT 当成全局近最优证书的做法。A18.12 的有限比较直接使用 a-t\ensuremath{\le}ε，而非迭代停止标准。
- **不可迁移**：当前 t 的差熵目标不满足已经验证的全局凸性条件；没有借用该算法收敛速度来替代未知容量收敛模。
- **检索记录**：、；题名/版本复核 。

## 5. He-Saunderson-Fawzi：Bregman 相对几何

- **论文**：*A Bregman Proximal Perspective on Classical and Quantum Blahut-Arimoto Algorithms*, arXiv:2306.04492v3，2024 accepted version。
- **一手全文**：https://arxiv.org/pdf/2306.04492v3 。
- **实际读取**：§3.1 的 relative smoothness/convexity 与 Propositions3.10/3.11；Theorem4.7 的适用假设；von Neumann entropy 所给 Bregman 几何。
- **可迁移结论**：控制 entropy 的相对几何比用 Euclidean Hessian 和最小特征值下界更自然。全局算法保证依赖相对凸性等结构条件。
- **本轮使用**：A18.12 在 -τ\ensuremath{\le}X\ensuremath{\le}τ 的相对方向上得到有限曲率界，没有任何 min-eigenvalue 因子；完整公式自行推导，不来自该文现成命题。
- **不可迁移**：非凸 t 未被证明满足该文的全局结构。一个乘积参考处的二阶必要条件仍只是一处必要条件。
- **检索记录**：、；题名/版本复核 。

## 6. Bennett-Bernstein-Popescu-Schumacher：Procrustean 滤波

- **论文**：*Concentrating Partial Entanglement by Local Operations*, arXiv:quant-ph/9511030，PRA53,2046-2052 (1996)。
- **一手全文**：https://arxiv.org/pdf/quant-ph/9511030 。
- **实际读取**：§II Schmidt projection；§III Procrustean method（PDF 第7-8页）；前述测量记录与纠缠平均成本讨论。
- **可迁移结论**：已知 Schmidt 谱可以用局部成功滤波精确拉平；成功概率及失败分支不可省略。
- **本轮使用**：A18.4 的各谱箱采用同一已知滤波思想，再把全部成功、失败记录并成严格 TP 高效仪器。新增的是任意混合量子记忆、有限参数、保留外部条件及局部信用的联合正规形，而非滤波思想本身。
- **不可迁移**：不使用该文的渐近纯态 distillation yield 来断言本任务容量，也不将成功滤波视为确定性免费操作。
- **检索记录**：；题名/版本复核 。

## 7. Tropp：矩阵高斯尾替代逐块最坏误差

- **论文**：Joel A. Tropp, *User-Friendly Tail Bounds for Sums of Random Matrices*, arXiv:1004.4389，Found. Comput. Math.12,389-434 (2012)。
- **作者一手预印本**：https://tropp.caltech.edu/papers/Tro11-User-Friendly-preprint.pdf 。
- **实际读取**：§4.1 Theorem4.1、Eq.(4.2)-(4.4)；§4.2 的 mgf 证明结构；§4.4 的积分尾矩；§4.5 关于维数因子不可普遍移除的讨论。作者明确说明该 Gaussian/Rademacher 定理已有更早证明，不把它算作本轮新结果。
- **准确外部定理**：固定 Hermitian A_i、独立实标准高斯 γ_i，σ²=||ΣA_i²||，有 P(||Σγ_iA_i||\ensuremath{\ge}u)\ensuremath{\le}2d exp[-u²/(2σ²)]。
- **本轮实际满足的假设**：A18.36 直接证明 σ²\ensuremath{\le}1。d 是输入 τ 的支撑维数，而指数维的量子记忆 m 已经进入共同平方和并消去。
- **本轮新增推导**：A18.37 的完整 BKM 协方差、尾加权误差3η(L²+2)、A18.34 的有限亏损曲率提升，以及 A18.42 的局部信用支付；这些不是 Tropp 论文对当前目标的直接结论。
- **不可迁移**：矩阵尾界不给实际内部记忆一个弱相关 sandwich。仍需真实物理结构来控制强相关部分，不能把 log d 当成状态压缩。
- **检索记录**：、、；书目信息 、。

## 可核验的本轮边界

已知 ensemble/KKT 条件、已有的3ℓ全参考界只作为出发点。两条机制均没有证明主验收式的有效 r_I。平坦化仪器的失败概率和 Gaussian bad event 都保持原权重；没有对输出 spin label、Petz posterior 或仪器后选的联合输入偷换重心。所有 p 区间上的外部障碍由整数熵证书而非 p=1/5 数值点给出。


\clearpage

# B18 primary literature and exact transfer scopes

Read and checked 2026-10-21. Only primary papers or author-hosted mathematical derivations are used for technical transfers. Known imported results are separated below from model-specific proofs in PROOFS.md. Sources about a related entropy production are not silently identified with the Umegaki leakage objective.

## 1. Retrodiction and compositional recovery

**Arthur J. Parzygnat and Francesco Buscemi**, *Axioms for retrodiction: achieving time-reversal symmetry with a prior*, Quantum **7**, 1013 (2023), [arXiv:2210.13531v2](https://arxiv.org/html/2210.13531v2).

Read Sec.3, Sec.4/Proposition4.7 and AppendixC in the full paper. Ordinary state-relative Petz reverses compose when the intermediate reference is the propagated reference. This supplies the known background for B18.4-5. It does not make a state-dependent return a homogeneous semigroup. Their counterexamples for averaged rotated recovery prevent assigning exact cocycles or unrestricted tensor factorization to that average. Pointwise product recovery at one **shared** modular time remains valid and is what B18 uses.

**Marius Junge, Renato Renner, David Sutter, Mark M. Wilde and Andreas Winter**, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, Annales Henri Poincaré **19**, 2955-2978 (2018), [arXiv:1509.07127v3](https://arxiv.org/html/1509.07127v3).

Read full theorem statements, Theorem2.1 Eq.(17)-(18), and Remarks2.2/2.4. The strong form bounds an average of minus log fidelity for a universal rotated-Petz family. The weaker averaged-channel bound follows by convexity. B18 uses the same modular time on two factors and keeps the full external reference in the DPI deficit. A single witness admits an existential single-time choice; a finite universal diamond grid solves a different, simultaneous approximation problem. Neither form removes internal correlation loss from the entropy deficit.

**David Sutter, Marco Tomamichel and Aram W. Harrow**, *Strengthened Monotonicity of Relative Entropy via Pinched Petz Recovery Map*, IEEE Transactions on Information Theory **62**, 2907-2913 (2016), [arXiv:1507.00303v3](https://arxiv.org/html/1507.00303v3).

Read the introduction, recovery theorem and Sec.2.1 type pinching. Relevant mechanisms are measured-relative-entropy remainder and polynomial type labels at fixed physical dimension. We do not apply a fixed-input-dimension asymptotic type count with the singlet dimension growing exponentially. B18.44-56 instead construct the actual physical **total Pauli count** directly: exactly N+1 labels at every N, while preserving all within-shell quantum structure. This proof needs no asymptotic pinched-recovery theorem.

## 2. Entropy production: the divergence must match the objective

**Ge Bai, Francesco Buscemi and Valerio Scarani**, *A quantum entropy production operator*, [arXiv:2412.12489v3](https://arxiv.org/html/2412.12489v3) (2026 version; v4 abstract metadata also checked).

Read Sec.III, especially Eqs.(15)-(27), the average production formula and the discussion of the BS-Umegaki difference. The operator formulation provides a broad state-relative viewpoint, but its average uses Belavkin-Staszewski divergence. Our objective uses Umegaki mutual information. B18.26-31 gives actual absolute-nearmax singlet inputs on which their difference is at least linear, or arbitrarily large at fixed N. Thus this source is conceptual input plus an exact transfer restriction; it does not give the missing leakage comparison for free. The obstruction concerns the divergence conversion, not all entropy-production methods.

**Franco Fagnola and Rolando Rebolledo**, *Entropy production for quantum Markov semigroups*, [arXiv:1212.1366](https://arxiv.org/abs/1212.1366).

Only the primary abstract was obtained in this branch. Its stationary faithful entropy-production index concerns a different object. No theorem from this paper is invoked in PROOFS.md. A stationary detailed-balance result does not automatically control the nonstationary, input-dependent, conditional quantum leakage here.

**Álvaro M. Alhambra and Mischa P. Woods**, *Dynamical maps, quantum detailed balance and Petz recovery map*, Physical Review A **96**, 022118 (2017), [arXiv:1609.07496v4](https://arxiv.org/abs/1609.07496v4).

Primary abstract metadata were checked; repeated full-text retrieval failed. No theorem transfer is claimed. In particular, B18 does not cite this paper as proof that the actual nonuniform-reference return is a semigroup.

## 3. Probability and the rigorous continuous-variable interface

**Nathan Ross**, *Fundamentals of Stein's method*, Probability Surveys **8**, 210-293 (2011), [arXiv:1109.1880](https://arxiv.org/pdf/1109.1880).

Read the full PDF through Sec.3.1; Lemma2.5 gives the normal Stein solution derivative bound ||f''||\ensuremath{\le}2 for Lipschitz tests, and Theorem3.1 gives its Wasserstein interface. Using independence and one Taylor remainder, this yields W1(ΣXi,Z)\ensuremath{\le}3ΣE|Xi|³ for centered independent summands of total variance1. For a binomial count it gives the unscaled bound 3[p²+(1-p)²]. The parent branch supplies the complete derivation and adjacent-shell information Lipschitz proof; clipping and rounding add at most1/2 to W1. This functional Gaussian reduction does not assume unknown leakage profiles are smooth or that the full quantum state becomes Gaussian.

**Sourav Chatterjee**, *Stein's method and applications*, Berkeley STATC206A/MATHC223A author-hosted [lecture notes](https://souravchatterjee.su.domains/AllLectures.pdf), 2007.

Read the author-hosted probability metric setup and independent-sum derivation. The lecture derivation independently gives the same coarse constant3. It is corroborating material for the explicit calculation; the main external analytic input is the Stein solution derivative bound above.

**Irina Shevtsova**, *On the absolute constants in the Berry-Esseen type inequalities for identically distributed summands*, [arXiv:1111.6554](https://arxiv.org/pdf/1111.6554), 2011.

Read Theorems1-2 and Corollary1 in the full seven-page PDF. The explicit Kolmogorov constant0.4748 can support a direct lattice-Gaussian TV route. That route gives only O(sqrt N) absolute information error from bounded profiles. It was superseded here by the parent's proved adjacent-shell Lipschitz estimate plus Wasserstein Stein bound, giving O(log N) functional error. We therefore do not use a local CLT or assert a density approximation without proof.

## 4. Source-independent finite identities proved in this branch

The actual complete-environment shell representation, O(log N) full-reference pinching cost, cross-p equality to N times Bernoulli divergence, and signed conditional debt bookkeeping are proved directly in B18.44-56. They use elementary Stinespring algebra, data processing, pinching entropy bounds and direct-sum relative entropy. B18.57-59 transfers compatible quantum information transport to the actual complete environments by purification duality. B18.60-64 applies the classical monotone-likelihood/NP mechanism to the same nonnegative quantum leakage profile: its finite threshold optimization, chi-square bound and transition-width consequence are all proved explicitly. These are model-specific applications, not a claim that type pinching, purification duality or NP optimality are new general theorems.

Exact physical certificates reconstruct nonuniform actual four-qubit singlet inputs. The shell certificate retains a two-dimensional full reference, tests85144 exact rational full-reference matrix entries at p=3/19 and12/61, retains within-shell coherences, and independently detects the original canonical-environment support rotation. It does not extrapolate finite matrices into an all-N theorem.

## 5. What the literature does not settle here

No read theorem proves the buffered gain bound with an effective summable remainder. Universal recovery pays the actual DPI deficit including internal correlation loss; scalar reverse spin autonomy fails on the actual nonuniform nearmax family; the BS-to-Umegaki conversion has a rare-event obstruction. Full Pauli-count pinching removes a support pathology within the correct information accuracy, and the Gaussian count surrogate retains the complete quantum shell profiles. A further inequality must control those profiles jointly with lawful local reoptimization. The high-rank, strongly quantum correlated sector remains present.


\clearpage

# C18 一手文献核对与迁移范围

检索日期：2026-10-21 Asia/Shanghai。本分支先核对以下 primary sources，再推导固定参考得分和实际 thinning/fusion。这里只记录已实际读取的主文/定理位置，不声称穷尽文献。新有限恒等式均在 PROOFS.md 自行推导；没有将既有一般原则宣称为新定理。













7. **Strong Converse for Quantum Capacity via a Fully Quantum Blowing-Up Lemma**, 搜索返回 arXiv:2609.11771，但本次官方 PDF 抓取失败。没有实际读取或使用其 theorem；不计入已核对成果，也不以未知 Q 为中心的 converse 替代有效 regularization tail。

## 本轮真正新增与沿用的区分

- 已知一般原则：SSA、条件熵凹性、Bob DPI、classical flags 的熵公式、Schur-Weyl 分解、Hoeffding 界。
- 本轮独立组合和推导：固定参考 J_R 的精确 convexity credits；实际完整 singlet 的噪声-随机长度比较；零固定参考完成罚项的 full shifted fusion；新常数4及3/5下降比；条件性的最优多尺度缓冲分配；pair-singlet 投影 instrument 的非选择性信道为精确随机置换混合；利用被动删除、受控 singlet/triplet 完成和严格正成功率，证明 a_n-a_(n-2)<=32、b_n-b_(n-2)<=64；无长度偏移的有限 full-fusion 与普通物理输入/完整 singlet 域比较。
- 仍开放：利用真实近最优族控制内部因果补偿、物理 r_I(n,delta)、衰减面积预算和最终 tight rate。

后两条 deletion 证明没有直接调用文献中的 capacity/cost theorem。它们逐步从实际 SWAP/总自旋恒等式和上述固定参考熵恒等式推导；不作优先权主张。随机置换给出 O(log n) 成本，而被动删除加合法自项吸收把成本改善为噪声参数一致的常数。已知一般原则与本轮物理组合的边界见 PROOFS.md C18.21-28。熵成本 supporting line、固定参考 hypercontractivity 或 Gaussian 误差数近似均未被冒充为所需联合到局部不等式。


\clearpage

# D18 一手文献核对及精确适用范围

检索日期：2026-10-21，UTC。先查已有理论，再推导本分支的实际域障碍；下列不是穷尽式综述。两个搜索引擎的初始泛检索包含不相关结果，未作为证据。以下均实际打开一手论文，并注明读取范围。

## 1. Junge-Renner-Sutter-Wilde-Winter：固定参考的通用恢复

- 原文：https://arxiv.org/pdf/1509.07127 （v3，24页）。
- 实际读：引言 Eq.(5)-(13)，Theorem 2.1/Remark 2.2，及 Corollary 4.1-4.3 的精确陈述和 conditional-entropy 凹性余项推导。
- 核心输入：相对熵 DPI 缺口给一个依赖固定参考与信道的 rotated/averaged Petz 恢复余项；支撑包含条件必须成立。
- 可迁移：支持在同一合法参考下保留概率权重、CMI 与恢复余项；不能从两个非负余项的分别下界控制其有符号差。
- 不可迁移：定理没有声称恢复映射作为参考态函数在 diamond 范数下一致连续。本分支 D18.4 在实际绝对近最优类中反驳这一额外推断；也不能未经支撑运输把不同噪声的规范环境直接代入。
- Web retrieval refs: , .

## 2. Cree-Sorce：Petz 的二阶 Rényi 几何及谱依赖

- 原文：https://arxiv.org/pdf/2108.10893 （v4，12页）。
- 实际读：Introduction Eq.(4)-(20) 的恢复 map、范数界与维数/参考逆特征值依赖。
- 核心输入：针对 ordinary Petz 的几何界含 \(\|\sigma\|_2\sqrt{\|\sigma^{-1}\|_\infty}\) 以及二阶 sandwiched Rényi 的数据处理缺口；平坦参考有专门维数化简。
- 可迁移：说明必须核查参考谱与采用的散度，不能把 Umegaki、Rényi-2、BS 缺口互换。
- 不可迁移：不是本模型近最优态的 dimension-free diamond 稳定性定理。没有把所含指数维数或逆谱因子视为已支付的容量误差。


## 3. DiVincenzo-Horodecki-Leung-Smolin-Terhal：经典相关锁定

- 原文：https://arxiv.org/pdf/quant-ph/0303088 （7页）。
- 实际读：Eq.(1) 的测量经典相关定义；Eq.(5)-(7) 的两组互补基构造及 accessible-information 证明；Theorem 1/2 的陈述。
- 可迁移：小经典记录熵并不一般控制丢弃剩余量子相关的代价，须区分保留量子输出的 efficient instrument 与完全测量。
- 不可迁移：文献态没有认证为实际 singlet 退极化近最优输入；它只能检验一般“经典化”直觉，不能当作本 buffered target 的反例。本轮 A 的仪器保留 Q，故未被 locking 例子否定。


## 4. Cubitt 等：有限使用次数不能统一检测一般量子容量

- 原文：https://arxiv.org/pdf/1408.5115 （11页）。
- 实际读：主文开头容量定义、构造的任务与量词；关于 pbit、shield、switched channels 的具体解释。
- 可迁移：提醒必须使用固定物理族的额外结构，不能由一般正则化定义推断一个统一有限块长阈值。
- 不可迁移：该构造改变信道族/维数，不是固定 qubit depolarizing 的无有效收敛定理，也不否定本任务某种可求和尾界。


## 5. Audenaert：熵的尖锐连续性

- 原文：https://arxiv.org/pdf/quant-ph/0610146 （5页）。
- 实际读：Theorem 1，Eq.(3)、(6) 的 trace-distance 约定与完整陈述。
- 已知输入：\(\operatorname{T}=\frac12\|\rho-\sigma\|_1\) 时，\(|S(\rho)-S(\sigma)|\le\operatorname{T}\log_2(d-1)+h_2(\operatorname{T})\)。
- 本轮使用：其他分支明确输入/Bob/环境维数后的连续性误差；D18.4 的最终加强稿已改用特征基投影与精确重心信用，不再需要原来的维数连续性投影误差。该已知连续性定理不计为新成果。


## 6. 新旧结果边界

D18.2 的全输入规范环境支撑旋转由实际 singlet 代数与真实 Pauli 权重直接证明；D18.4 的实际绝对近最优 Petz 不一致连续性由有限最大点存在、特征基投影、实际重心的Holevo信用和一个精确广义似然比恒等式证明。未检索到同一表述不等于主张首次发现。两者均是具体证明路线的障碍，不是 tight rate 的否定结论。

复核 A 的 flat-memory 正规形、主控 fixed-weight reduction、C 的 thinning/融合使用各自完整证明，原稿和审查结论见 PROOFS.md/CROSS_AUDIT.md。

## 7. Ross：正态Stein方程的导数界

- 原文：https://arxiv.org/pdf/1109.1880 （86页）；Nathan Ross, Fundamentals of Stein's method, Probability Surveys 8 (2011),210-293。
- 实际读：Lemma2.5(2)、Theorem3.1以及Theorem3.2的精确矩条件，PDF第9-11页。
- 使用的已知输入：1-Lipschitz h 的一维正态Stein解满足||f_h''||∞\ensuremath{\le}2。主控与D分别展开leave-one-out，得到W1(W,Z)\ensuremath{\le}3ΣE|X_i|³，而非调用该文不同的四阶矩Theorem3.2。
- 本任务作用：把实际二项错误计数替换为正态变量经clip/round产生的正概率计数，W1误差\ensuremath{\le}7/2；与实际壳层信息Lipschitz界结合，给任意量子记忆下O(logN)函数误差。
- 不能迁移为：每个量子壳层是Gaussian态、固定计数误差相关可忽略、全信道diamond近似，或最终容量已经闭合。

