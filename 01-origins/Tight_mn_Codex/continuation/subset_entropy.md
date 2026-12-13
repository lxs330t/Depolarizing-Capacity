# 真实 Pauli 环境、随机物理子集与稳定子码的最优率

本篇使用总非恒等错误率 \(p\)、底为 2 的熵；\(\ln\) 为自然对数。\(M\) 是原物理 qubit 数，\(\pi_A=I/2^{|A|}\)，\(E\) 是对完整物理输入取的最小错误 Gram，\(w_M=(1-p,p/3,p/3,p/3)^{\otimes M}\) 是对角参考。\(B=N_p^{\otimes M}(\rho)\)。全部证明允许输入跨任意物理切割纠缠。归一化平坦稳定子码在 \(0\le p\le0.103\) 的最优渐近量子传输率恰为
\[
 R_h=1-h_2(p)-p\log_2 3 .
\]
一般输入在 \(p=.10\) 的已认证区间为 \(0.372508156338<\mathsf R_\to<0.410918189211\)。稳定子结论只限制编码，解码器可任意。原 singlet 中的最优平坦投影允许更一般的码。

**原最优根的域。** 在实际 \(A_n\otimes A_n\) 中，每一个根都保留可测的总自旋信号。试点的任意根到全物理完全混合态的 Bob 半迹距，在每侧 \(n=256\) 时至少为 \(0.75020276965931\)，且其渐近下限至少为 \(0.75265\)。这使得「同一原根的 Bob 指数接近 \(\pi_{2n}\)」本身失效。取均匀 singlet 的真正输出 \(\beta_n,E_n^*\) 为参考，两个参考偏移却在原 \(G_n\) 中**精确相消**。若在其他比较中单独保留它们，其 dyadic 归一化尾在试点为 \(O(1/n)\)。下文全物理覆盖定理与这个原域结论共同使用。[精确自旋读出、参考相消与常数](singlet_bob.md)

## 1　对任意物理输入的熵比较

对 \(A\sim s\)，各物理位置以概率 \(s\) 独立列入分析用的子集 \(A\)。定义
\[
 \Phi_s(\rho)=\mathbb E_{A\sim s}D(\rho_A\Vert\pi_A),\qquad
 \Psi_s(\rho)=\mathbb E_{A\sim s}\log_2(2^{|A|}\operatorname{Tr}\rho_A^2).
\]
空集的两项均为零。令
\[
 \eta=1-4p/3,\quad \nu=2\sqrt{p(1-p)/3}+2p/3,\quad
 b=\eta+(1-\eta)\ln(1-\eta),\qquad e={\ln(1+3\nu)\over\ln4}.
\]
为免与错误串混淆，下文仅在下标用 \(e\) 表示该保留率。

**命题 1。** 每个 \(M\)、每个 \(0\le p<1/4\)、每个密度矩阵均满足
\[
 D(B\Vert\pi_M)\ge\Phi_b(\rho),\qquad D(E\Vert w_M)\le\Psi_e(\rho). \tag{1}
\]
因而在 \(e\le b\) 时有带符号的比较
\[
 I_c(\rho)-MR_h\le
 \mathbb E_{A\sim e}\{S(\rho_A)-S_2(\rho_A)\}-
 \{\Phi_b(\rho)-\Phi_e(\rho)\},\qquad S_2=-\log_2\operatorname{Tr}\rho^2 . \tag{2}
\]
第二个花括号非负。若 \(\epsilon=\|B-\pi_M\|_1/2\)，则在 \(A\sim b\) 下，
\[
 \mathbb E_A \|\rho_A-\pi_A\|_1/2\ \le\
 \sqrt{(\ln2)/2\, [M\epsilon+h_2(\epsilon)]}. \tag{3}
\]
这控制包含约 \(bM\) 个位置的随机输入边缘，即使全部跨段相关仍存在也成立。

**Bob 证明。** 给定一个物理位置和任意量子旁信息 \(Z\)，令
\(\sigma=\pi_i\otimes\rho_Z,\ X=\rho_{iZ}-\sigma,\ \sigma_t=\sigma+tX\)。
在 \(\sigma\) 的支撑内、暂用自然对数，令 \(F(t)=D(\sigma_t\Vert\sigma)\)。
有 \(F(0)=F'(0)=0\)，
\[
 F''(t)=\int_0^\infty\operatorname{Tr} X(\sigma_t+uI)^{-1} X(\sigma_t+uI)^{-1}\,du.
\]
若 \(r\le t<1\)，令 \(c=(1-t)/(1-r)\)，则 \(\sigma_t\succeq c\sigma_r\)。
取逆，利用对正矩阵 \(R\preceq T\) 有 \(R^\top\otimes R\preceq T^\top\otimes T\)，再令 \(u=cv\)，得到 \(F''(t)\le F''(r)/c\)。所以 \(g(t)=(1-t)F''(t)\) 单调下降。\(F(1)=\int_0^1g(t)dt\)，端点可用单调收敛。\(F(\eta)=\int_0^1g(t)(\eta-t)_+/(1-t)\,dt\)。因两个因子都下降，积分至少为两积分的积，后一因子的积分恰为 \(b\)。这给出保留任意旁信息的 \(F(\eta)\ge bF(1)\)。

与参考态的全相对熵按链式法则分解为 \(F(\eta)+D(\rho_Z\Vert\sigma_Z)\)，其中 \(\sigma_Z\) 为同一线路在参考输入 \(\pi_M\) 下的旁信息。把这一位置换成以概率 \(b\) 完整保留、否则擦除的分析信道，其全相对熵为 \(bF(1)+D(\rho_Z\Vert\sigma_Z)\)。先处理其余位置，依次替换每个位置，在含正交擦除标记的末端按真实概率取平均即可得到 (1) 左式。熵连续性、量子 Pinsker 不等式及平方根的凹性给 (3)。此比较只用于熵估计。

**环境证明。** 记 \(r_P=\operatorname{Tr}\rho P\)，取无相位 Hermitian Pauli 词。完整错误 Gram 是 \(E_{uv}=\sqrt{w_uw_v}\operatorname{Tr}(\rho P_v^\dagger P_u)\)。相对熵不超过二阶夹心 Rényi 散度，故
\[
 D(E\Vert w_M)\le\log_2\operatorname{Tr}(w_M^{-1/4}Ew_M^{-1/4})^2
  =\log_2 Z(\nu,\ldots,\nu),\quad
 Z(z)=\sum_P |r_P|^2\prod_{i\in\operatorname{supp}P}z_i .
\]
最后的 \(\nu\) 是相差一个非零 Pauli 标签的真错误概率的 Bhattacharyya 和。对 \(p=0\) 直接由纯环境取极限。在一个顶点 \(1_A\)，Pauli 正交性给 \(Z(1_A)=2^{|A|}\operatorname{Tr}\rho_A^2\)。固定其余坐标，第 \(i\) 坐标从 0 到 1 的倍率 \(R=Z(1)/Z(0)\) 满足 \(1\le R\le4\)。下端来自系数非负；上端在顶点来自 \(\rho_{Ai}\preceq2I_i\otimes\rho_A\)，因为四个局域 Pauli 共轭之和为 \(2 I_i\otimes\rho_A\)。乘 \(\rho_{Ai}\) 取迹即可。其余坐标有分数值时，多重仿射插值保持 \(Z(1)\le4Z(0)\)。

对 \(0\le y=\ln R\le\ln4\)，凸函数 \(\ln(1-\nu+\nu\exp y)\) 在端点连线下方，所以 \(\log Z(\nu)\le(1-e)\log Z(0)+e\log Z(1)\)。依次处理各坐标得 (1) 右式。最后用 \(I_c-MR_h=D(E\Vert w_M)-D(B\Vert\pi_M)\) 及部分迹的数据处理证得 (2)。相关的经典随机限制方法可参见 [Abawonse、Hązła、O'Donnell](https://arxiv.org/abs/2508.06940)；上述计算直接针对量子输入及其真实错误 Gram。

## 2　任意长度的稳定子码及其子码

**命题 2。** 在 \(0\le p\le0.103\)，任何所有物理边缘都在各自支撑上平坦的输入（包括整个集合的边缘）满足 \(I_c\le MR_h\)。全混合态达到等号。于是以每个稳定子子空间为编码像、允许任意解码的容量等于 \(R_h\)。

**证明。** \(\nu\) 在此区间递增，\(b\) 随 \(p\) 递减。端点 \(0.103\) 的外向区间给 \(e<0.587824395<0.590012727<b\)。试点 \(b=0.598012930594\ldots,\ e=0.581501516393\ldots\)。边缘平坦时 \(S=S_2\)，(2) 即得；若 \(\rho\ne\pi_M\)，可用嵌套随机子集耦合，事件小集为空而大集为全集的概率为 \((b-e)^M>0\)，因此有限长度严格小于 \(MR_h\)。

若稳定子群为 \(\mathcal S\)，则 \(\rho=2^{-M}\sum_{g\in\mathcal S}g\)。取部分迹只留下支撑在 \(A\) 上的子群，每个 \(\rho_A\) 都是归一化投影，且 \(D(\rho_A\Vert\pi_A)=\log_2|\mathcal S_A|\)。逐位置任意酉旋转仍保留这个条件。趋于可靠的稳定子码若有 \(d\) 维逻辑空间，对其平坦输入作真实解码，数据处理与条件熵连续性给 \(\log_2d\le I_c+o(M)\)。另一方面随机稳定子码达到哈希率。也可直接引用稳定子限制容量的正则化定理。[Hamada，Information Rates Achievable with Algebraic Codes](https://arxiv.org/abs/quant-ph/0207113)

**命题 3（任意稳定子支撑内的非平坦输入）。** 若 \(\tau\) 是稳定子码的归一化投影且 \(\operatorname{supp}\rho\subseteq\operatorname{supp}\tau\)，则
\[
 I_c(\rho)-MR_h\le I_c(\tau)-MR_h +D(\rho\Vert\tau).
 \tag{4}
\]
父码可先作任意局域酉旋转。此式把码内熵亏 \(\log_2\operatorname{rank}\tau-S(\rho)\) 直接计价，允许子空间中的任意相关及任意小本征值。

**证明。** 逻辑 Pauli 在码上不可约，平均其物理 Pauli 代表的共轭将 \(\rho\) 变成 \(\tau\)。这些共轭在 Bob 和完整环境分别诱导酉共轭，因而
\(S(E_\tau)-S(E_\rho)=D(E_\rho\Vert E_\tau)\)，同理 \(B\)。由此
\(I_c(\rho)-I_c(\tau)=D(E_\rho\Vert E_\tau)-D(B_\rho\Vert B_\tau)\le D(\rho\Vert\tau)\)。
局域旋转时用物理退极化信道对所有局域酉的协变性。两个散度的负号可以保留。

**推论（非 Clifford 旋转次数）。** 对稳定子编码器允许任意多个 Clifford 操作，再允许 \(l\) 个 \(\exp(i\theta_jP_j)\) 旋转，其中 \(P_j\) 可为任意重量的物理 Pauli 词、角度任意。得到的归一化平坦码满足
\[
 I_c/M\le R_h+l/M .
\]
事实上每遇 Clifford，共轭当前稳定子父码即可。每遇 Pauli 旋转，只保留与该 Pauli 对易的父码稳定子；它们组成指数至多 2 的子群，仍稳定完整新子空间。父码对数维数至多增一，编码子空间的秩始终保持。用 (4) 得证。因此即使这些旋转传播到全部位置，只要 \(l=o(M)\)，其编码族的最优渐近率仍恰为 \(R_h\)；若要比哈希率高 \(\delta>0\)，则这种电路的非 Clifford Pauli 旋转密度至少为 \(\delta-o(1)\)。这里充分条件针对等距编码器的门分解，解码器仍可任意选择。

若一实际输入的物理分解为 \(\rho=\sum_z q_z\sigma_z\)，对第 \(z\) 支删除 \(g_z\) 个实际位置，剩余态落在上述父码 \(\tau_z\)，则
\[
 I_c(\rho)-MR_h\le (\chi_B-\chi_E)+
 \sum_z q_z\big[g_z(1-R_h)+D(\sigma_{z,H_z}\Vert\tau_z)\big]. \tag{5}
\]
这是混合恒等式、R52 的 \(J(G|H)\le S(G)\le g_z\) 及 (4)。任意坏支可以独立改用 \(M(U(p)-R_h)\) 作为它的上界。若 \(M=kt\)、\(H(Z)\le t\)、平均删除位数及平均好支码内熵亏各至多 \(t\)、坏支质量至多 \(1/k\)，(5) 给此类输入显式每位过量 \(r(k)=[3-R_h+U(p)-R_h]/k\)。各条件是这个充分命题的假设。它们尚未在一般最优码上建立。给定支内相关由真实联合态计算，单块信用只来自剩余原物理输入。若状态距离一个满足条件的物理混合为半迹距 \(\theta\)，另加 \(3M\theta+2h_2(\theta)\) 即可。若须先用对易 Pauli 检查投影成综合征支，其真实分布为 \(q\)，输入 pinching 的熵增至多 \(H(q)\)；Pauli 群平均的输出 Holevo 信息也各至多该熵增。因此可以给额外的去相干操作另付 \(H(q)\)。

## 3　十二个物理位置上的同一次切割

分成三个四位组。取由四个可交换词生成的稳定子，它们分别在第 1、3 组或第 2、3 组同时施加全 \(X\) 或全 \(Z\)。群词忽略相位，在三组内为 \((a,b,a+b)\)，其中 \(a,b\in\mathbf F_2^2\)。四个约束独立，码秩 \(2^8\)。九个非平凡词重 8，六个重 12。因此每一条六对六切割两侧都完全混合，尽管全输入含有跨半块相干。

Bob 的 16 个综合征概率由 \(\eta^{\mathrm{wt}(s)}\) 在 \(\mathcal S\) 上的 Fourier 反演给出。真实环境在每一错误陪集上为秩一，环境熵亏为 \(H(u\mid u+\mathcal S)\)。在 \(p=1/10\)，错误 \(u\) 的概率分子为 \(27^{n_I(u)}\)，分母 \(30^{12}\)。三组各按四种符号的计数分类，求和只需 \(35^3\) 种计数，每个陪集保留全部十六项。两组完整进入随机集时有两位约束，三组完整时有四位；故 \(\Phi_s=\Psi_s=6s^8-2s^{12}\)。

| 同一物理输入的量 | \(p=.10\)，bit |
|---|---:|
| 真实环境熵亏 \(D_E=I(E_G:E_H)\) | 0.00270240307438… |
| 随机子集对其给的上界 \(\Psi_e\) | 0.07545391196572… |
| 随机子集给 Bob 的下界 \(\Phi_b\) | 0.09395402883195… |
| 真实 Bob 熵亏 \(D_B=I(B_G:B_H)\) | 0.48143344013207… |
| 以 \(\pi_6\) 物理替换一侧的 \(I_c\) 增益 \(D_B-D_E\) | 0.47873103705768… |
| 原有符号项 \(I_A-2I_B+2I_E\)，\(I_A=4\) | 3.04253792588462… |

在此例，跨块环境相关严格为正，整项有符号分裂也严格为正，但未经替换的全码比 \(12R_h\) 少 0.47873103705768… bit。反向从两个完全混合半块的乘积比较回此候选时同一差取负号。两半最优相干信息竞争为 \(c_6=6R_h\)。全码得分约 3.991366839006 bit，同一切割 \(J(G|H)\) 约 1.756317900974 bit。这个十二位码是物理模型的可行点；原双 singlet 域另行用四自旋脚本验证。[十二位精确求和](subset_entropy.py) · [有理外包结果](subset_entropy.json)

另在真正 \(A_4\otimes A_4\) 上重跑给定种子的二秩投影。\(p=.10\) 时根的完整 \(t=0.0188944471607\) bit；用第二块本征基切割，同次起点 \(t_X=-0.0388830754546\)，真实分裂增益 \(+0.0024537956366\)，固定降维读出的增益下证书为 \(-0.0833214663072\)，外部单块竞争分数 \(0\)。因此该切割可入账的最优已知单块分数仍为 \(0\)，对半根余 \(0.0094472235803\) bit。这个随机投影没有全局最优性证书。原附件完整性复核通过 843 个文件、822 条来源记录；四自旋真正分裂恒等式及该原双块探针均已重跑。[分裂脚本](../verification/check_local_gain.py) · [原双块探针](../verification/probe_root4.py)

## 4　真实概率、R52 与第一条开放不等式

将输入纯化，以 \(X\) 记录实际 iid 四元 Pauli 错误，条件量子态是 \(V_X|\psi\rangle_{RA}\) 在 \(RB\) 上的纯态。对任一物理组 \(G\) 及余集 \(H\)，定义 \(J(G|H)=I_c(\rho)-I_c(\rho_H)\)。原 Gram 与该纯态系综的平均态同谱，链式法则给
\[
 D(E\Vert w_M)=H(X\mid RB),\qquad
 J(G|H)-gR_h=H(X_G\mid RB)-D(B\Vert\pi_G\otimes B_H). \tag{6}
\]
条件于 \(X_G\) 时可撤销已知 Pauli，\(RA_G\) 正好纯化剩余输入，故 (6) 同时计入全部跨块相干。真实 Bob 的谱投影用 \(B>2\pi_M\) 定义失败，在 \(\epsilon=\|B-\pi_M\|_1/2\) 下实际质量 \(f\le2\epsilon\)。令 \(h_G^{\rm good}=H(X_G\mid RB,\text{成功})\)，使用测量后的条件状态；则
\[
 H(X_G\mid RB)\le(1-f)h_G^{\rm good}+2gf. \tag{7}
\]
这里是向上界方向对旁信息作数据处理，再按经典成功、失败分支展开。因失败分支的经典字母数至多 \(4^g\)，其费用按 \(2gf\) 支付。它没有变成一笔所有输入都要付的最坏值。联合替换任意多位置为 \(\pi_G\) 所获的分数至多 \(D(B\Vert\pi_M)\le M\epsilon+h_2(\epsilon)\)，这是 (6) 取反向并用 \(H(X_G|RB)\ge0\)。所以当全 Bob 指数覆盖时，换掉一个小块为 \(\pi_G\) 的最优性检验本身至多能探出指数小的改进。

可以把余下的环境自由度压成二元的支撑记录。每位先以概率 \(v=4p/3\) 选入替换历史 \(F\)，选入者取均匀四元 Pauli，未选入者取恒等；\(Y=\operatorname{supp}X\)。这恰好产生原信道，不把 \(F\) 交给收发方。给定 \(Y\)，\(F\) 对 Pauli 轴及 \(RB\) 条件独立；在 \(Y=0\) 的位置，选入 \(F\) 的条件概率是 \(p/[3(1-p)]\)。给定 \(F\)，在其中均匀扭转后的联合态为 \(\pi_F\otimes\psi_{RH}\) 的相应边缘，熵为 \(|F|+S(\rho_F)\)。所以
\[
 \begin{split}
 D(E\Vert w_M)&=\Phi_v(\rho)+C_M,\quad C_M=I(F:Y\mid RB),\\
 I_c(\rho)-MR_h&=C_M-a_M',\qquad a_M'=D(B\Vert\pi_M)-\Phi_v(\rho).
 \end{split} \tag{8}
\]
这里 \(a_M'\) 仅为该输入的两项熵差，和 singlet 最优值 \(a_n\) 独立。\(p\le.103\) 时 \(v\le b\)，故 \(0\le a'_M\le D(B\Vert\pi_M)\)，同样对任何边缘成立。给定 Bob 指数覆盖时，每一物理切割同时满足
\[
 J(G|H)-gR_h=C_M-C_H-a'_M+a'_H,\qquad
 |a'_M-a'_H|\le M\epsilon+h_2(\epsilon). \tag{9}
\]
\(C_H\) 必须以 \(RA_G\) 纯化 \(\rho_H\) 后重算。同一谱投影也可用于 (8) 所含的实际 \(H(X|RB)\)，无需假设按块独立。

**第一条尚缺的上界。** 记 \(c_k=\max_\sigma I_c(\sigma,N_p^{\otimes k})\)。要从 (8) 得到一般的有效 \(r(k)\)，充分且在逼近极值的覆盖序列上必要的总量估计是
\[
 \limsup_{M\to\infty} C_M/M
 \ \le\ c_k/k-R_h+r(k),\qquad r(k)\longrightarrow0
 \quad\text{（全部 Bob 覆盖序列，且给出可计算的 }r\text{）}. \tag{10}
\]
可将长度限制在 \(k\) 的倍数；原覆盖定理允许半迹距 \(e^{-\sqrt M}\)。若有上哈希的固定种子，也可用某正指数的覆盖。对局部替换路线，固定同一覆盖阈值，例如 \(\epsilon_M\le e^{-\sqrt M}\)；部分迹后误差仍至多 \(e^{-\sqrt M}\le e^{-\sqrt{M-g}}\)。一个充分的首次违反检验是在该域最短违反长度的输入上找到非空整 \(k\) 块组，使 (9) 右端不大于 \(g(c_k/k-R_h+r(k))\)。若真有首次违反，则删除该组后的边缘尚未违反，迫使 \(J(G|H)>g(c_k/k+r(k))\)，构成矛盾。此推论只需存在一组。R52 的最优性给出相反方向的替换必要条件，而 (7) 本身只消去了稀有峰的费用。仍须控制成功分支内错误支撑与替换历史在 \(RB\) 条件下的相关。[按实际概率展开与定重误差](ambient_entropy.md) · [R52 逐输入与相干扰动检验](physical_replacement.md) · [Bob 覆盖定理](bob_covering.md)

**为何不能直接给 (10) 套二阶矩。** 在试点可以显式构造一族平坦码，使 Bob 整块半迹距指数小、真实 \(D(E\Vert w_M)/M\to0\)，而在物理输入的每一种正权分解中，每个非零支撑态都让错误 Gram 的 BKM 二阶上界每位渐近超过 \(31/640=0.0484375\)。它甚至高于一般率现有的 \(0.038411\) 超哈希上界。构造把一个指数稀有的相干振幅嵌入所有逻辑码字；任何静态选取逻辑分支都保留这一振幅。在另一族任意逼近最优的真正平坦码上，(1) 中的 \(\Psi_e/M\) 也可因同一机制超过 \(0.27\)，尽管 Bob 保持指数覆盖、逐输入泄漏仍小。两例分别否定将这些二阶上界按分支平均就足够的推论；精确最优根的 (10) 仍开放。真实熵、近最优性及全部失败支的费用见[相干码的逐支反例](ambient_entropy.md)及[近最优平坦码的检验](physical_replacement.md)。

## 5　接回原单块与复算

原域量满足
\[
 \mathsf R_\to=a_n/n+T_G(n)+T_\lambda(n),\qquad
 0\le T_G+T_\lambda\le\mathsf R_\to-c_k/k+C(n,k)
 \quad (n\text{ 偶},\,1\le k\le n/6).
\]
\(C(n,k)\) 的全部有限常数见[有限块转换式 (4)](rate_bridge.md)。如果 (10) 成立，取 \(k(n)\to\infty,\ k(n)=o(n)\) 即得显式趋零的总尾。单独的融合尾在所有 \(0<p<1/4\)、偶数 \(n\ge6\) 上满足
\[
 T_\lambda(n)\le {2\over n}\left[30+{1038\over13}\{\log_2(1+n/6)+1\}\right].
\]
现有 \(c_1,\ldots,c_7\) 在 \(p\le.10\) 等于 \(jR_h\)；\(c_k\) 对一般 \(k\ge8\) 仍待全域认证，原域 \(a_n\) 仍须分别认证（试点已知 \(a_4=0\)）。总尾不要求知道某个候选就是实际最优根。试点取 \(n=2^{48}\)，原 singlet 分数下界 \(a_n/n>0.372507597674\) 与上界配出 \(T_G+T_\lambda<0.038410591537\)；其中 \(T_\lambda<2.66\times10^{-11}\)。这个常数和 \(O(\log n/n)\) 融合项不能单独证明核心尾的有效趋零速度。[原单块下界](round_20261121.md) · [区间上证书](precision26/results.json)

对一般编码还有独立的统一结论
\[
 0\le \mathsf R_\to(p)-R_h(p)\le 1.1563\,p^2\log_2(1/p),\quad 0\le p\le.10
\]
（零点连续延拓）。例如 \(k\ge100\)、\(0\le p\le k^{-1/2}\) 时，\(Q-c_k/k\le0.57815\log_2(k)/k\)，给出随 \(k\) 缩小的噪声区间上显式一致的 \(r(k)\)。其右端对 \(p\downarrow0\) 趋零；固定 \(p=.10\) 时仍要靠 (10)。另有端点传递：对每个固定种子，\(D_B\) 随 \(p\) 下降，\(D_E\) 随 \(p\) 上升。前者由串接额外退极化噪声，后者由串接的互补输出丢弃新增环境取得较低噪声的互补输出，并对参考输入同步处理得出。因此 \(\mathsf R_\to(p)-R_h(p)\) 非降；若在 .10 证明哈希等号，整个 \([0,.10]\) 的一般编码等号都得到。[旗标与连续区间证明](precision26/REPORT.md) · [连续区间证书](precision26/uniform_curve.py)

从包根可运行下列入口。数值证书对数使用高精度向两端外舍入，十二位码的权重、综合征和均为有理数。

~~~sh
python3 verification/verify_integrity.py
python3 verification/check_local_gain.py
python3 verification/probe_root4.py --p 0.10 --rank 2
python3 continuation/subset_entropy.py
python3 continuation/singlet_bob.py
python3 continuation/ambient_entropy.py
python3 continuation/precision26/verify.py
python3 continuation/precision26/uniform_curve.py
~~~
