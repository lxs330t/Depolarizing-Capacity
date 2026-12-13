# 本轮结论：转换与输入构造已闭合，固定密度的量子补偿仍待证明

**最终 tight \(\sup m/n\) 还没有闭合。** 本轮得到的不是一个新的最终容量数值，而是三项可直接复用的全块长定理：真实噪声可在显式误差下变成典型错误层或 Gaussian 权重；任意联合混态都有合法的有限局部候选列表；最大混合输入的实际泄漏率可精确校准，并由已有可达率导出近最优输入的必要熵尺度。同时，两种具体的熵松弛与一类 PPT 外推被严格排除。

四路工作先检索并检查相关一手文献，再分别推导与交叉审查。检索覆盖信息半径、非交换 Brascamp--Lieb、算子空间范数、统计力学系综、Stein 方法与概率运输、规范纯化、权重枚举和 SU(2) 表示。详细来源及假设核对附后。内部多路复核增加可检查性，不等于外部同行评审，也不构成优先权声明。

## 先固定目标与最少记号

仍研究单向 Alice 到 Bob 的 noisy-EPR 任务。\(p\) 是总非单位 Pauli 概率，\(p=1/5\) 不作为任何全参数证明的判据：
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad p\in I\Subset(0,1/4).
\]
\(A_n=M_{n,0}\) 是完整 singlet 重数空间，\(d_n=\operatorname{Cat}_{n/2}\)，\(V_n\) 是其物理嵌入，\(K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}\)。定义
\[
t_K(\tau)=2I_c(\tau,K)-S(\tau)=S(\tau)-2I(R:E),
\]
\[
a_n=\max_{\sigma\in\mathcal D(A_n)}t_K(\sigma),\quad
b_n^{(2)}=\max_{\tau\in\mathcal D(A_n\otimes A_n)}t_{K^{\otimes2}}(\tau),\quad
\mathcal G_n=b_n^{(2)}-2a_n.
\]
\(R\) 始终完整纯化输入，\(E\) 是真实完整环境。两块域保持 \(A_n\otimes A_n\)，不改为全部 \(A_{2n}\)。本轮明确继承，而不重新证明，操作等价
\[
R(p)=\sup m/n=D_\to(\rho_p)=Q(\mathcal N_p)=\lim_n a_n/n.
\]
\(\mathcal G_n/n\to0\) 的定性结论已知；缺的是能给有效最终上界的收敛尾。

## 已经推进的四项正面结果

**一、不同错误重量之间有完整参考、旁侧稳定的控制。** 记实际重量层为 \(\mathcal C_{n,k}\)。耦合两个 Pauli 错误 \(P,Q\)，只记录差分 \(D=QP^\dagger\)，两边带标记输出由接收方受控酉相连，丢标记各花一个非负条件互信息。因而
\[
|t_{\Phi_\mu\otimes L}(\tau)-t_{\Phi_\nu\otimes L}(\tau)|\le2H(D),
\]
\[
|t_{\mathcal C_{n,k}\otimes L}(\tau)-t_{\mathcal C_{n,\ell}\otimes L}(\tau)|
\le2\log\left[\binom n{|k-\ell|}3^{|k-\ell|}\right].
\]
对所有混态和完整参考成立，旁侧信道 \(L\) 任意；没有输入 iid 假设。由此得到逐重量选不同局部输入再合并为共同输入的显式代价 \(O(\sqrt n\log n)\)。这项“共同输入选择”困难在本题的重量家族中已有有效控制，不能再将它与未解决的跨块量子编码混为一谈。

**二、CV 化现在有严格 rate 误差。** 用 Stein 方法耦合二项计数 \(K\) 与正态变量，证明未标准化的 \(W_1\) 误差不超过三。结合上述重量 Lipschitz 性，以 Gaussian 权重平均全部真实层，得到一个合法带经典旗标通道，其联合优势 \(\mathcal G_n^G\) 满足
\[
\boxed{|\mathcal G_n(p)-\mathcal G_n^G(p)|\le28\log_2(3n).}
\]
这不是 bosonic Gaussian 通道替代；Gaussian 化的是经典错误总量，层内量子算子与所有重数全部保留。新转换误差沿实际 fusion 路径的总预算为
\[
\boxed{E_G(N)=\frac{28}{N}\,[3\log_2(3N)+12\log_2(4/3)]\longrightarrow0.}
\]
因此“离散转连续是否会损失主导 rate”在这个明确接口中已得到回答；Gaussian 平均内的物理补偿仍未知。

**三、不再要求任意输入先有小纯核心正规形。** 对每个联合混态取规范纯化 \(|\sqrt\tau\rangle\!\rangle\)，局部 marginal 记为 \(\omega_i\)。用固定计算基、Fourier 基及任何已明确给出的有限编码基的平方根列
\[
v_j=\sqrt{\omega_i}Ue_j,\qquad
\xi_j=\operatorname{Tr}_{R_i}|v_j\rangle\langle v_j|/\|v_j\|^2
\]
生成实际局部混态。列表是有限且明确的，不调用未知局部最优值。完整参考的精确比较为
\[
\boxed{t_{12}(\tau)-u_1-u_2
=2\Lambda+I(A_1:A_2)-2(c_1+c_2)-h_1-h_2-s_1-s_2.}
\]
\(u_i\) 是该有限列表的最佳实际分数，\(s_i\) 是相对于同一 ensemble 平均值的选择收益；\(c_i,h_i,\Lambda\) 的定义、恒等式推导和可计算误差全部在 C 分支中给出。表示覆盖已经普适，得分足够好的 performance 覆盖仍未证明。只用谱列在实际指数秩族上可损失线性分数；Fourier 列能修复该明确族。

**四、最大混合输入及近最优输入的尺度得到校准。** 令 \(h=h_4(p)=h_2(p)+p\log_2 3\)。同一个完整物理 Pauli Stinespring 的相对熵收缩给
\[
\frac1n I(R:E)_{\Omega_n}\to h,
\qquad \frac1n t_K(\Omega_n)\to1-2h,
\quad\Omega_n=I_{d_n}/d_n,
\]
且误差为显式 \(O(\log n/n)\)。结合已有 coherent-information 可达率 \(R\ge1-h\)，在 \(0<h<1\) 上
\[
\lim_n\frac{a_n-t_K(\Omega_n)}n\ge h>0.
\]
实际近最优输入 \(\tau_n\) 还必须满足
\[
\boxed{\frac h3\le\liminf_n\frac{n-S(\tau_n)}n
\le\limsup_n\frac{n-S(\tau_n)}n\le1-R(p)\le h.}
\]
两块原最大点以总物理长度 \(2n\) 归一化时同样成立。这是必要的渐近输入尺度，不给有效有限块长阈值，也不等于低秩或低 reflected entropy。它解释了为什么仅用完整 singlet 最大混合态或小对称性载体不能达到最终容量：真正好的输入必须额外作广延的谱／子空间选择。

## 三项严格障碍以及它们不否定什么

| 被检验的具体桥梁 | 已证障碍 | 正确的结论范围 |
|---|---|---|
| 用一个 Bob 比较态线性化熵，再全局优化输入 | 松弛恰为 \(2\chi(K_n)\)；所有偶数 \(n\ge64\)、所有 \(0<p\le1/128\)，与真实最优值之差 \(>37n/64\) | 这项具体优化顺序不能给 tight converse；保留耦合参考态的变分方法仍可能有用 |
| 直接用反退化端点的局部最优输入支付噪声损失 | 端点局部最优输入纯，实际正率联合最大点的 excess-loss 广延 | 应研究局部输入沿噪声变化时的重优化，不能只拿端点作一次比较 |
| 将单错误层 complement 的 PPT 性外推至典型层 | 四自旋两错误 NPT 扇区可嵌入所有 \(2\le k\le n-2\)；线性重量的归一化 Choi 输出距 PPT 集有常数下界 | 排除精确／趋零误差的全局 PPT 替换；不否定局部收益补偿，也不推出融合缺陷广延 |

此外，A 给出 sharp 的实际子系统泄漏上界 \(\log\operatorname{Cat}_k\)，可由指数秩输入达到。它在 \(k=\Theta(n)\) 时广延，说明仅由 singlet 对称性不能把这类泄漏普遍压为 \(o(n)\)。同样不能把一个未证接近最优的高泄漏族当作最终命题的反例。

## 对最终 tight bound 的准确意义

本轮没有让最终容量区间缩短一个可报告的数值。它把最终上界尚缺的工作集中为：对原最大点，实际典型层或 Gaussian 权重下的上述有符号余项，能否被有限局部候选的真实收益支付，并留下有效可累计的 \(r_n(p)\)。

如果原最大点上的该比较成立，主控已严格接好
\[
\mathcal G_n(p)\le r_n(p)+28\log_2(3n)+\text{可支付技术误差}
\]
的 Gaussian 路线。继承的 shifted fusion 就给条件性括区
\[
R_N\le R\le R_N+E_{\rm fus}(N)+E_r(N)+E_G(N)+3/N^3.
\]
这里 \(E_r\) 仍未知。不能把已经很小的 \(E_G\) 当成整个未知 \(E_r\) 已经很小；也不能用 \(r_n=o(n)\) 一句话替代沿实际路径的有效求和证明。

## 下一步集中研究的逻辑结构

下一轮应以同一个有符号余项为共同对象，保留四路，但分工从“寻找正规形”转为“证明实际收益足够”。

| 分支 | 单一核心任务 | 对最终命题的交付要求 |
|---|---|---|
| 实际误差几何 | 在固定密度 shell 的全重数算子中，找到超出一般协变性的约束 | 一条直接限制 \(\Lambda\) 或环境相干、且保留所有简并的有符号不等式 |
| 局部候选收益 | 对明确有限注册表，估计 Jensen 收益与实际选优收益 | 原最大点上有效的 performance 界，或严格反例并明确需要增加哪种候选 |
| 原最大点与有限变化 | 利用已知谱／支持条件和新熵尺度，连接实际局部重编码 | 有限得分上界；支持内 BKM 恒等式不能用于任意支持外乘积态 |
| 对抗审查与误差 | 攻击全覆盖、近最优性、跨块高阶相干及求和 | 解析反例或可独立复核证书；每个余项检查是否真有有效尾 |

若候选 I/F 列表被反例击败，应先判定该输入是否已被外部局部基线支付、是否可能接近原最大点，再决定增加候选结构还是改用原通道的有限比较证书。若证明只能覆盖某一受控输入类，必须给类外的付费排除，不能悄悄把目标改成这一子类的最优值。

## 符号索引与阅读路径

本报告正文保留各分支的独立推导，因此同一个辅助量在独立章节可能使用局部字母；跨章节以此表为准。算子始终有明确系统下标。

| 符号 | 含义 |
|---|---|
| \(p\) | 总非单位 Pauli 概率，非 visibility 参数 |
| \(n\) | 单块物理 qubit 数，偶数；两块共 \(2n\) |
| \(A_n,d_n,V_n\) | 完整 singlet 逻辑空间、维数和物理嵌入 |
| \(K_{n,p},K^c_{n,p}\) | 实际噪声通道及其真实互补 |
| \(t,a_n,b_n^{(2)},\mathcal G_n\) | 倾斜得分、单块／两块最优值及联合优势 |
| \(\mathcal C_{n,k},N_{n,k},q_k\) | 实际均匀重量层、该层 Pauli 数与二项概率 |
| \(\overline K\) | 付费加入重量经典旗标的辅助通道 |
| \(c(n,p),\eta_n,\Gamma_{n,c}\) | 典型整数重量、转换误差及同层联合优势 |
| \(\mathcal L^G,\mathcal G_n^G\) | 保留全部实际层的 Gaussian 经典权重通道及其联合优势 |
| \(\omega_i,\xi_j,u_i,v_i,s_i\) | 规范局部 marginal、候选、最佳分数、ensemble 平均分数及匹配选择收益 |
| \(c_i,h_i,\Lambda\) | C 中明确定义的局部条件互信息、局部参考 Holevo 信息、跨实验室有符号相关 |
| \(c_n=n-\log d_n\) | 最大混合 singlet 输入相对整个物理空间的熵亏损；不同于重量 \(c(n,p)\) 与 \(c_i\) |
| \(r_n,E_r\) | 未证的真实物理补偿及其未知有效累计尾 |
| \(E_G,E_\Delta\) | 已证 Gaussian／单壳转换尾，不能替代 \(E_r\) |

可先读主控的 transport/CV 章、统一接口章和熵亏损章，再按需要查阅 A 的完整 singlet 结构、B 的熵与路线排除、C 的局部构造、D 的独立审查。所有工程证书只核验其声明的有限代数事实；全参数定理依赖正文解析证明。源码包保留本轮全部推导和完整 Round13 历史档案，便于继续研究。


\clearpage

# 主控：误差差分熵、受控连续化与容量接口

本章的结论是全输入的比较定理及有效误差界。它们不证明最终 tight rate，不给出新的容量括区。随机酉旗标比较由本轮多个分支分别重建，完整基准证明另见 D。这里证明其容量推论、概率运输接口和有量化误差的 Gaussian 权重表示。所有对数以 2 为底，除非写 ln。

## R1. 随机酉误差的完整参考运输界

设有限群的项目酉表示为 \(g\mapsto U_g\)，相位不影响通道。给定同一个物理等距嵌入 \(V:A\to B\)，令
\[
\Phi_\mu(X)=\sum_g\mu(g)U_gVX V^\dagger U_g^\dagger.
\]
取任意具有边缘 \(\mu,\nu\) 的联合分布 \(\pi(g,h)\)，并记 \(D=hg^{-1}\)。保持一个任意固定的另侧通道 \(\mathcal M\)，以及任意联合输入 \(\tau\) 与其完整纯化 \(R\)。在 Bob 处暂时记录 \(D\)，得到两个输出态
\[
\omega^0_{RBCD}=\sum_{g,h}\pi(g,h)
 (\operatorname{id}_R\otimes\operatorname{Ad}_{U_gV}\otimes\mathcal M)(\psi_\tau)
 \otimes|hg^{-1}\rangle\langle hg^{-1}|,
\]
及把 \(U_g\) 换成 \(U_h\) 的 \(\omega^1\)。其中 \(C\) 为另侧通道的 Bob 输出。对 \(D\) 控制施加 \(U_D\) 将 \(\omega^0\) 酉变为 \(\omega^1\)，故其 \(S(R|BCD)\) 相同。丢弃标签后的边缘恰为两个实际通道输出。

每个标签收益满足
\[
\ell_j=I_c(\omega^j_{RBCD})-I_c(\omega^j_{RBC})
=I(R:D|BC)_{\omega^j}\in[0,H(D)].                 \tag{R1}
\]
下界为强次可加；上界由经典 \(D\) 的 \(S(D|RBC)\ge0\)、\(S(D|BC)\le H(D)\)。因此
\[
I_c(\tau,\Phi_\mu\otimes\mathcal M)
-I_c(\tau,\Phi_\nu\otimes\mathcal M)=\ell_1-\ell_0,
\]
\[
\boxed{\quad
|I_c(\tau,\Phi_\mu\otimes\mathcal M)-I_c(\tau,\Phi_\nu\otimes\mathcal M)|\le H(D),
\quad |t_{\Phi_\mu\otimes\mathcal M}(\tau)-t_{\Phi_\nu\otimes\mathcal M}(\tau)|\le2H(D).
\quad}                                                     \tag{R2}
\]
两项标签损失在同一个长度为 \(H(D)\) 的区间内，故相减不需要再乘二。标签是分析中的辅助输出；原通道比较已支付其全部代价。证明没有把标签赋予原协议，也没有删去参考系统。

令 \(d(\mu,\nu)=\inf_{\pi}H_\pi(hg^{-1})\)。只在有限群上讨论时，该下确界由紧性达到。它对交换两边对称，并满足三角不等式：用共同中间边缘粘合两个耦合，\(D_{13}=D_{23}D_{12}\)，故
\[
H(D_{13})\le H(D_{12},D_{23})\le H(D_{12})+H(D_{23}).
\]
它对确定的左平移可为零，不能不加说明地称作概率分布间的真正距离。本轮不需要求解这个最小化；显式耦合已足够。此处最小化的是差分变量熵，不是文献中通常的联合耦合熵，也不是 KL 正则化的 Sinkhorn 代价。

## R2. 相同输入域上的正则化量子容量比较

对 \(m\) 次通道使用，独立使用同一误差耦合，标签向量有熵 \(mH(D)\)。R2 对任意跨使用纠缠输入仍成立，因而
\[
\left|\max_\tau I_c(\tau,\Phi_\mu^{\otimes m})
-\max_\tau I_c(\tau,\Phi_\nu^{\otimes m})\right|\le mH(D).
\]
除以 \(m\)，使用量子容量的正则化 coherent-information 公式，得到
\[
\boxed{|Q(\Phi_\mu)-Q(\Phi_\nu)|\le H(D).}             \tag{R3}
\]
输入等距嵌入完全相同；任意固定辅助通道也可以保留。R3 不是可计算容量公式：两边容量都可能仍需无穷块长优化。标准容量连续性文献的背景是 Leung--Smith, arXiv:0810.4931；R1--R3 在此另给自含的误差耦合证明。

## R3. 固定重量壳的连续性与经典 Wasserstein 代价

写 \(N_{n,k}=\binom nk3^k\)。若 \(k\le\ell\)，先均匀选择重量 \(k\) 的 Pauli 字 \(P\)，再在剩余位置均匀增加 \(r=\ell-k\) 个独立均匀非单位 Pauli，记所增字为 \(D\)，\(Q=DP\)。对任意固定 \(Q\)，其旧支持可取 \(\binom\ell k\) 种，故
\[
\Pr(Q)=\frac{\binom\ell k}
 {\binom nk3^k\binom{n-k}{\ell-k}3^{\ell-k}}
=\frac1{\binom n\ell3^\ell}.
\]
对 \(D\) 的同样计数给出其在重量 \(r\) 字上的均匀性。R2 因而证明
\[
\boxed{|t_{\mathcal C_{n,k}\otimes\mathcal M}(\tau)
-t_{\mathcal C_{n,\ell}\otimes\mathcal M}(\tau)|
\le2\log N_{n,|k-\ell|}\le2|k-\ell|\log(3n).}          \tag{R4}
\]
该式对每个输入、每个固定旁侧通道和完整参考一致。尤其单个重量坐标的 Lipschitz 常数可取 \(L_n=2\log(3n)\)。

更一般地，令 \(u,v\) 为 \(\{0,\ldots,n\}\) 上的分布，\(K\sim u,J\sim v\) 为任意耦合，\(M=|K-J|\)，\(\mu=\mathbb E M\)。给定 \(K,J\) 逐壳使用上述嵌套支持耦合，得到两个重量混合随机 Pauli 通道。其差分字重量为 \(M\)，所以
\[
H(D)\le H(M)+\mathbb E\log N_{n,M}.                    \tag{R5}
\]
对非负整数 \(M\)，与同均值几何分布作相对熵比较给
\[
H(M)\le g(\mu):=(\mu+1)\log(\mu+1)-\mu\log\mu,
\quad g(0)=0.
\]
又由 \(\binom nr\le(en/r)^r\)，及 \(x\mapsto x\log(3en/x)\) 的凹性，
\[
\mathbb E\log N_{n,M}\le\mu\log(3en/\mu),
\]
右侧在 \(\mu=0\) 取连续值零。因此，令
\[
F_n(\mu)=g(\mu)+\mu\log(3en/\mu),\qquad F_n(0)=0,
\]
有
\[
\boxed{
|t_{\Phi_u\otimes\mathcal M}(\tau)-t_{\Phi_v\otimes\mathcal M}(\tau)|
\le2F_n(W_1(u,v)),\quad
|Q(\Phi_u)-Q(\Phi_v)|\le F_n(W_1(u,v)).}                 \tag{R6}
\]
这里 \(W_1\) 是计数坐标上的一阶 Wasserstein 距离。最优耦合在有限空间上存在。\(F_n\) 在 \([0,n]\) 上递增，因为
\[
F_n'(\mu)=\log\frac{3n(\mu+1)}{\mu^2}>0.
\]
这类控制可以在原始 Pauli 概率总变差不小的情况下仍给次线性熵误差；不是 diamond 范数近似的重新表述。

## R4. 用 Stein 界完成一个有显式误差的 Gaussian 权重转换

设 \(K\sim\mathrm{Bin}(n,p)\)、\(\sigma^2=np(1-p)\)，\(Z\sim N(0,1)\)、\(Y=np+\sigma Z\)。以下用到一个明确的经典输入：对 1-Lipschitz 的实函数 \(h\)，标准正态 Stein 方程的解可取 \(\|f_h''\|_\infty\le2\)。见 Ross, *Fundamentals of Stein's method*, arXiv:1109.1880, Lemma 2.5(2), pp.8--9。下面的第三矩估计在此直接推导，并不把该文 Theorem 3.2 的第四矩版本冒充本式。

令 \(\xi_i=(X_i-p)/\sigma\)、\(W=\sum_i\xi_i\)、\(W_i=W-\xi_i\)，其中 \(X_i\) 独立 Bernoulli。\(\sum_i\mathbb E\xi_i^2=1\)。独立性与 Taylor 余项给
\[
\begin{aligned}
\mathbb E Wf(W)
&=\sum_i\mathbb E\{\xi_i[f(W_i+\xi_i)-f(W_i)]\}\\
&=\sum_i(\mathbb E\xi_i^2)\mathbb E f'(W_i)+\mathcal E,\\
|\mathcal E|&\le\sum_i\mathbb E|\xi_i|^3.
\end{aligned}
\]
且
\[
\left|\mathbb Ef'(W)-\sum_i(\mathbb E\xi_i^2)\mathbb Ef'(W_i)\right|
\le2\sum_i(\mathbb E\xi_i^2)\mathbb E|\xi_i|
\le2\sum_i\mathbb E|\xi_i|^3,
\]
末步由 Holder 的矩单调性。因此
\[
W_1(W,Z)\le3\sum_i\mathbb E|\xi_i|^3,
\quad
\boxed{W_1(K,Y)\le3[p^2+(1-p)^2]\le3.}                 \tag{R7}
\]
\(p=0,1\) 时按确定分布直接处理，不除以零。R7 是未标准化计数上的常数误差；不能把它读作总变差近似。

第一种受控 CV 表示保留全部实际重量层算子。对每个输入，把 \(k\mapsto t_{\mathcal C_{n,k}}(\tau)\) 在相邻整数间作线性插值，在 \([0,n]\) 外常值延拓，记为 \(f_\tau(x)\)。R4 保证其 Lipschitz 常数 \(L_n\)。定义
\[
\mathsf T^{G}_{n,p}(\tau)
=\int_{\mathbb R}f_\tau(np+\sigma z)\frac{e^{-z^2/2}}{\sqrt{2\pi}}\,dz.
\]
由 R7，
\[
\boxed{|t_{\overline K_{n,p}}(\tau)-\mathsf T^G_{n,p}(\tau)|
\le3L_n=6\log(3n).}                                    \tag{R8}
\]
该积分仍对全部参考、所有混态和全部重量层的同一输入一致。联合输入的网格函数作双线性插值；其每个坐标分别 \(L_n\)-Lipschitz，独立耦合两组计数给误差至多 \(6L_n\)。对局部／联合函数分别优化，记所得 Gaussian 平均联合优势为 \(\mathcal G_n^G\)，则
\[
|\overline{\mathcal G}_n-\mathcal G_n^G|\le12L_n,
\quad
\boxed{|\mathcal G_n-\mathcal G_n^G|
\le4H(q)+24\log(3n)\le28\log(3n).}                      \tag{R9}
\]
插值也可写为 \(f_\tau(x)=\sum_j b_j(x)t_{\mathcal C_{n,j}}(\tau)\)，其中端点截断的帽函数满足 \(b_j\ge0,\sum_jb_j=1\)。因此 \(\mathsf T^G\) 是权重 \(g_j=\mathbb E b_j(Y)\) 的合法经典旗标通道得分；联合 Gaussian 平均对应同一通道的两份张量积。它不是某个已知 bosonic Gaussian 量子通道，不能导入该类通道的 Gaussian 优化定理。

第二种转换甚至不需要把重量标签交给 Bob。先将 \(Y\) 投影至 \([0,n]\)，再四舍五入到整数 \(J\)，权重为 \(v_j=\Pr(J=j)\)，并定义不带旗标的实际随机 Pauli 通道 \(K^G=\sum_jv_j\mathcal C_{n,j}\)。不能声称 \(J\) 与未截断的 \(Y\) 总相差半格；正确的逐点界为
\[
|K-J|\le|K-\operatorname{clip}_{[0,n]}Y|+1/2\le|K-Y|+1/2.
\]
因此
\[
W_1(K,J)\le W_1(K,Y)+1/2\le7/2.
\]
对 \(n\ge4\)，R6 给
\[
\boxed{|t_{K_{n,p}\otimes\mathcal M}(\tau)-t_{K^G\otimes\mathcal M}(\tau)|
\le2F_n(7/2)=O(\log n),\quad
|Q(K_{n,p})-Q(K^G)|\le F_n(7/2).}                        \tag{R10}
\]
这里只 Gaussian 化了错误总量的经典变量，所有层内量子核原样保留。两种转换都没有证明这些量子核的跨块补偿。

## R5. 参数连续性与单点检验的正确范围

对单 qubit 的 \(p\le p'\)，令 \(\delta=p'-p\)。以概率 \(1-p'\) 两边均不出错，以概率 \(p\) 两边用相同均匀非单位 Pauli，以概率 \(\delta\) 只在第二边施加均匀非单位 Pauli。差分误差分布为 \((1-\delta,\delta/3,\delta/3,\delta/3)\)。独立耦合物理位置，令
\[
h_4(x)=h_2(x)+x\log3.
\]
R2 因此给
\[
|t_{n,p}(\tau)-t_{n,p'}(\tau)|\le2n h_4(\delta),\qquad
|a_n(p)-a_n(p')|\le2n h_4(\delta),
\]
\[
\boxed{|\mathcal G_n(p)-\mathcal G_n(p')|\le8n h_4(\delta).}       \tag{R11}
\]
这使有限块、有证书的参数网格可以扩展成区间证书。它不使一个数值单点变成全参数、全块长证明。

结合继承的逐点 \(\mathcal G_n/n\to0\)，R11 还给任意紧参数区间上的一致定性收敛：给定误差，先由共同连续性模选有限网格，再对有限个网格点取足够大的共同块长。这个最后的块长来自没有已知收敛模的逐点极限，故仍未得到有效 fusion 尾。

## R6. 容量任务的意义与未闭合处

R2--R10 是任意输入和任意完整参考的全块长比较。它们将依赖多个重量层共同优化的困难，受控地转移到固定典型重量，或转移到具有 Gaussian 经典变量的等价率问题。不存在 iid 输入限制，也不要求先把任意输入经典化。

但是固定典型重量的两块优化优势
\[
\Gamma_{n,k}=\max_\tau t_{\mathcal C_{n,k}^{\otimes2}}(\tau)
-2\max_\sigma t_{\mathcal C_{n,k}}(\sigma)
\]
仍未获得足够的有效上界；Gaussian 平均里的同一层内量子问题也仍未解决。所有这里已经控制的误差均是转换误差，不得将其写成未知 \(\Gamma_{n,k}\) 已被控制。

最大点的转移也只在得分误差意义下成立。若两个联合目标逐点相差至多 \(\epsilon_n\)，原目标最大点在新目标中的亏损至多 \(2\epsilon_n\)。本章的 \(\epsilon_n\) 可以随长度增长为 \(O(\log n)\)，而非绝对误差趋零。因此不能将原目标的驻点方程赋给 Gaussian 或单壳目标，也不能不支付该误差就使用要求绝对近最优的引理。

## R7. 两个容量推论及其严格边界

固定典型重量 \(c\)，令 \(\mu_n=\mathbb E|K-c|\)，\(K\sim\operatorname{Bin}(n,p)\)。把计数律耦合到确定值 \(c\)，R5--R6 立即给
\[
|Q(K_{n,p})-Q(\mathcal C_{n,c})|\le F_n(\mu_n),
\quad \mu_n\le\sqrt{np(1-p)}+1,
\tag{R12}
\]
若最后这个便捷上界超出 \(n\)，使用真实 \(\mu_n\le n\) 即可。对实际偶数 \(n\ge4\) 不会发生该问题。固定 \(p\) 时 \(F_n(\mu_n)=O(\sqrt n\log n)\)。这里 \(Q(K_{n,p})\) 是允许任意多次使用整块 singlet 通道的正则化容量，不是单次 \(a_n\)。

由编码嵌入与 \(t\le I_c\le Q(K_{n,p})\)（最后不等式针对单次最大 coherent information），有
\[
\frac{a_n(p)}n\le\frac{Q(K_{n,p})}n\le Q(\mathcal N_p).
\]
使用明确继承的 \(a_n/n\to Q(\mathcal N_p)\)，夹逼与 R12 给
\[
\lim_{n\to\infty}\frac{Q(\mathcal C_{n,c(n,p)})}n=Q(\mathcal N_p).
\tag{R13}
\]
这建立典型层容量的相同极限，但不能提供原容量的有效上括区：\(Q(\mathcal C_{n,c})\) 本身仍未知，且夹逼中 \(Q(\mathcal N_p)-a_n/n\) 的有效收敛模仍缺。

若改用全部物理输入域、没有 singlet 限制，记重量层为 \(\mathcal C^{\rm phys}_{n,c}\)。同一耦合直接作用于 \(\mathcal N_p^{\otimes n}\)。按整块通道计 \(Q(\mathcal N_p^{\otimes n})=nQ(\mathcal N_p)\)，这是对正则化编码使用数重新分组。因此有显式的
\[
\left|\frac{Q(\mathcal C^{\rm phys}_{n,c})}n-Q(\mathcal N_p)\right|
\le\frac{F_n(\mu_n)}n.
\tag{R14}
\]
R14 仍只比较两个可能未知的容量；其输入域与主问题 singlet 层不同，不能在 I7 的同层得分优化中偷换使用。

最后，R11 的参数常数还可利用噪声顺序改进。对 \(p\le p'<1/4\)，新噪声分解说明 \(a_n(p)\ge a_n(p')\)、\(b_n^{(2)}(p)\ge b_n^{(2)}(p')\)。R2 对直接参数耦合给两者的差分别至多 \(2nh_4(p'-p)\)、\(4nh_4(p'-p)\)。两个待相减量均在 \([0,4nh_4(p'-p)]\) 中，故
\[
|\mathcal G_n(p)-\mathcal G_n(p')|\le4nh_4(|p-p'|).
\tag{R15}
\]
R11 的保守常数八仍有效。R15 与任何单点数值样本结合时，必须另给该有限块上严格的数值证书和参数网格间距；它仍不产生全块长尾。


\clearpage

# A branch: actual singlet structure, sharp erased-subsystem leakage, and a full-length one-error comparison

This branch does not prove the fixed-positive-noise tight rate or target (F). It proves an actual-singlet, all-input comparison for small error weight, a sharp obstruction to improving one of its ingredients, an exact multiplicity-channel decomposition, and a precise limit of the global-Pauli alias mechanism. All references and all quantum systems are retained. The results are self-contained reconstructions; no priority claim is made.

Throughout, information is in bits. Let \(n\) be even, \(A_n=M_{n,0}\), \(d_n=\operatorname{Cat}_{n/2}\), and \(V_n:A_n\to(\mathbb C^2)^{\otimes n}\) the complete singlet embedding. The actual joint domain remains \(A_n\otimes A_n\). A reference \(R\) purifies the complete logical input. A partial trace of an environment below is only an entropy calculation, not a free resource in the protocol.

## A1. Audit of the weight-flag reduction

For \(N_{n,k}=\binom nk3^k\), define
\[
\mathcal C_{n,k}(X)=N_{n,k}^{-1}\sum_{|P|=k}PV_nXV_n^\dagger P^\dagger,
\qquad
q_k=\binom nkp^k(1-p)^{n-k}.
\tag{A1}
\]
Each summand is an isometric channel and therefore \(\mathcal C_{n,k}\) is CPTP. Since a Pauli word of weight \(k\) has probability \((1-p)^{n-k}(p/3)^k\),
\[
K_{n,p}=\sum_kq_k\mathcal C_{n,k}.
\tag{A2}
\]
Introduce the auxiliary classical output
\[
\overline K_{n,p}(X)=\sum_kq_k\mathcal C_{n,k}(X)\otimes|k\rangle\langle k|_Z.
\tag{A3}
\]
For the actual full-reference output \(\omega_{RBZ}\), erasing \(Z\) gives the original output. Hence
\[
\begin{aligned}
t_{\overline K}(\tau)-t_K(\tau)
&=2[-S(R|BZ)_\omega+S(R|B)_\omega]\\
&=2I(R:Z|B)_\omega.
\end{aligned}
\tag{A4}
\]
Strong subadditivity gives nonnegativity. Because \(Z\) is classical, \(S(Z|RB)\ge0\), and
\[
I(R:Z|B)=S(Z|B)-S(Z|RB)\le S(Z|B)\le H(q).
\]
Thus
\[
0\le t_{\overline K}(\tau)-t_K(\tau)\le2H(q)\le2\log(n+1).
\tag{A5}
\]
The two entropies \(S(BZ)\) and \(S(RBZ)\) both contain the same direct-sum term \(H(q)\). It cancels, proving
\[
t_{\overline K}(\tau)=\sum_kq_kt_{\mathcal C_{n,k}}(\tau).
\tag{A6}
\]
For two blocks the tag law is \(q_kq_\ell\) for every, possibly entangled, input; its entropy is \(2H(q)\). If \(\overline a_n\) and \(\overline b_n^{(2)}\) are the tagged local and joint maxima, then
\[
0\le\overline a_n-a_n\le2H(q),\qquad
0\le\overline b_n^{(2)}-b_n^{(2)}\le4H(q),
\]
and therefore
\[
|\overline{\mathcal G}_n-\mathcal G_n|\le4H(q).
\tag{A7}
\]
No one of these statements equates the corresponding maximizers or gives shellwise positive Choi floors.

## A2. A zero-cost total-spin reduction which retains the logical multiplicities

The physical Schur--Weyl decomposition is
\[
(\mathbb C^2)^{\otimes n}
\cong\bigoplus_{j=0}^{n/2}\mathcal H_j\otimes M_{n,j},
\quad
\dim\mathcal H_j=2j+1,
\quad
m_{n,j}:=\dim M_{n,j}
=\binom n{n/2-j}-\binom n{n/2-j-1}.
\tag{A8}
\]
Collective \(SU(2)\) acts on \(\mathcal H_j\), and physical permutations act irreducibly on \(M_{n,j}\). In particular, \(A_n=M_{n,0}\) is the irreducible Specht representation of shape \((n/2,n/2)\).

The fixed-weight Stinespring isometry may be taken as
\[
W_k=N_{n,k}^{-1/2}\sum_{|P|=k}PV_n\otimes|P\rangle_E.
\tag{A9}
\]
Under a collective rotation each nonidentity Pauli transforms in the spin-one representation, with its support unchanged. Give \(E\) the contragredient error-word representation. Then \(W_k\) intertwines the trivial collective input action with the joint output action. The error representation decomposes under \(SU(2)\) as
\[
E_k\cong\bigoplus_{j=0}^{k}\mathcal H_j^*\otimes N_{k,j}.
\tag{A10}
\]
The spaces \(N_{k,j}\) retain every support and every representation multiplicity. For example their dimensions in this nonminimal environment are
\[
\dim N_{k,j}=\binom nk(c_{k,j}-c_{k,j+1}),
\qquad
c_{k,r}=[z^r](z^{-1}+1+z)^k.
\tag{A11}
\]
Some of these directions can be unused by \(W_k\); they are not discarded without an isometric identification of the actual support.

There is exactly one normalized invariant vector \(|\Omega_j\rangle\) in \(\mathcal H_j\otimes\mathcal H_j^*\). Its two marginals are \(I/(2j+1)\). Thus
\[
W_k=\bigoplus_j|\Omega_j\rangle\otimes T'_{k,j},
\qquad
T'_{k,j}:A_n\longrightarrow M_{n,j}\otimes N_{k,j}.
\tag{A12}
\]
Permutation covariance says that \((T'_{k,j})^\dagger T'_{k,j}\) commutes with the irreducible input action. Schur's lemma therefore gives
\[
(T'_{k,j})^\dagger T'_{k,j}=\gamma_{k,j}I_{A_n},
\qquad
\gamma_{k,j}\ge0,
\quad\sum_j\gamma_{k,j}=1.
\tag{A13}
\]
Consequently the total-spin outcome is independent of the input, including its reference. For \(\gamma_{k,j}>0\), let \(T_{k,j}=T'_{k,j}/\sqrt{\gamma_{k,j}}\), and define the complementary multiplicity channels
\[
\Phi_{k,j}=\operatorname{Tr}_{N_{k,j}}\operatorname{Ad}_{T_{k,j}},
\qquad
\Psi_{k,j}=\operatorname{Tr}_{M_{n,j}}\operatorname{Ad}_{T_{k,j}}.
\tag{A14}
\]
The two physical output states, with full reference untouched, have the respective forms
\[
\bigoplus_j\gamma_{k,j}\frac{I_{\mathcal H_j}}{2j+1}
\otimes(\operatorname{id}_R\otimes\Phi_{k,j})(\psi_{RA}),
\]
and the same expression with \(\Psi_{k,j}\). The carrier entropies and the classical sector entropy cancel exactly. Hence
\[
\boxed{t_{\mathcal C_{n,k}}(\tau)=\sum_j\gamma_{k,j}t_{\Phi_{k,j}}(\tau).}
\tag{A15}
\]
For two channels the sector law is \(\gamma_{k,j}\gamma_{\ell,h}\) even on a joint entangled input, so
\[
t_{\mathcal C_{n,k}\otimes\mathcal C_{n,\ell}}(\tau)
=\sum_{j,h}\gamma_{k,j}\gamma_{\ell,h}
t_{\Phi_{k,j}\otimes\Phi_{\ell,h}}(\tau).
\tag{A16}
\]
This is a lossless score identity, not an independent optimization over sectors. The logical multiplicities remain exponentially large. The semiclassical theorems for channels *between irreducible SU(2) carriers* do not directly evaluate the \(\Phi_{k,j}\), which act on these multiplicities.

## A3. Sharp reference leakage from a physical subset of a singlet

Let \(S\) be any physical subset of size \(k\), with complement \(T\). Write the local spin decompositions
\[
B_S=\bigoplus_j\mathcal H_j\otimes M_{k,j},\qquad
B_T=\bigoplus_j\mathcal H_j^*\otimes M_{n-k,j}.
\]
A total singlet can use only matched spins. Therefore the complete logical input has the unitary decomposition
\[
A_n\cong\bigoplus_j M_{k,j}\otimes M_{n-k,j}.
\tag{A17}
\]
The physical embedding pairs the two carriers into \(|\Omega_j\rangle\). For any purification of any input, tracing \(T\) gives
\[
\rho_{RB_S}
=\bigoplus_j q_j\frac{I_{\mathcal H_j}}{2j+1}\otimes\rho^{(j)}_{R M_{k,j}},
\tag{A18}
\]
where \(q_j\) may depend on the input. This form follows either from (A17), tracing the orthogonal carrier and multiplicity sectors of \(T\), or from collective invariance of \(RB_S\).

Introduce the sector label \(J\). The carrier is independent of \(R\) conditioned on \(J\), so the mutual-information chain rule gives
\[
\begin{aligned}
I(R:B_S)
&=I(R:J)+\sum_jq_j I(R:M_{k,j})_{\rho^{(j)}}\\
&\le H(q)+2\sum_jq_j\log m_{k,j}\\
&\le\log\sum_jm_{k,j}^2.
\end{aligned}
\tag{A19}
\]
The first bound uses classicality of \(J\), and the dimension bound \(I(R:M)\le2\log\dim M\). For the second, put \(z=\sum_jm_{k,j}^2\), \(r_j=m_{k,j}^2/z\); then its difference from \(\log z\) is exactly \(-D(q\Vert r)\).

The multiplicity identity is
\[
\sum_jm_{k,j}^2=\operatorname{Cat}_{k}=\frac1{k+1}\binom{2k}{k}.
\tag{A20}
\]
One proof is to count singlets in \(k+k\) spins using the matched-spin decomposition. An elementary check uses \(u_a=\binom ka-\binom k{a-1}\). The sequence is antisymmetric around \((k+1)/2\), and Vandermonde gives
\[
\begin{aligned}
2\sum_jm_{k,j}^2
&=\sum_{a=0}^{k+1}u_a^2\\
&=2\binom{2k}{k}-2\binom{2k}{k-1}
=\frac2{k+1}\binom{2k}{k}.
\end{aligned}
\]
Combining (A19)--(A20),
\[
\boxed{I(R:B_S)\le\log\operatorname{Cat}_k.}
\tag{A21}
\]
For \(k=1\), the right side is zero: every individual physical qubit is exactly decoupled from the complete logical reference. This also follows from \(V_n^\dagger\sigma_a^{(i)}V_n=0\).

### Sharpness, including a high-rank input construction

Assume \(n\ge2k\). Then \(M_{n-k,j}\ne0\) for every spin present in \(k\) sites. Choose a unit vector \(|v_j\rangle\) in each of these complementary multiplicity spaces, set
\[
q_j=m_{k,j}^2/\operatorname{Cat}_k,
\qquad
\tau_{\mathrm{er}}=\bigoplus_jq_j\frac{I_{M_{k,j}}}{m_{k,j}}\otimes|v_j\rangle\langle v_j|.
\tag{A22}
\]
A full purification consists of an orthogonal reference label \(j\), a maximally entangled pair between \(R_j\) and \(M_{k,j}\), the fixed complementary multiplicity vector, and the physical singlet carrier \(|\Omega_j\rangle\). Both inequalities in (A19) are equalities. Explicitly,
\[
\begin{aligned}
S(R)&=H(q)+\sum_jq_j\log m_{k,j},\\
S(B_S)&=H(q)+\sum_jq_j[\log(2j+1)+\log m_{k,j}],\\
S(B_T)&=H(q)+\sum_jq_j\log(2j+1),
\end{aligned}
\]
so
\[
I(R:B_S)=H(q)+2\sum_jq_j\log m_{k,j}=\log\operatorname{Cat}_k.
\tag{A23}
\]
The input rank is \(\sum_jm_{k,j}=\binom k{\lfloor k/2\rfloor}\), which is exponential when \(k\) grows linearly. Stirling's formula gives
\[
\log\operatorname{Cat}_k=2k-\tfrac32\log k-\tfrac12\log\pi+O(k^{-1}).
\tag{A24}
\]
Thus the singlet constraint alone does not make an erased positive-fraction subset have sublinear reference leakage. This family is not asserted to be a nearoptimizer of the main noisy channel and does not refute target (F).

## A4. A finite, explicit, all-input local comparison for fixed error weight

Let \(\mathcal T=(\operatorname{Ad}_X+\operatorname{Ad}_Y+\operatorname{Ad}_Z)/3\). For a known subset \(S\), apply \(\mathcal T\) on those \(k\) sites and the identity on the others; call the resulting input-restricted channel \(\mathcal D_S\). The average of \(\mathcal D_S\) over all size-\(k\) subsets is exactly \(\mathcal C_{n,k}\).

Discarding the noisy output sites of \(\mathcal D_S\) gives the erasure-to-complement channel \(\mathcal E_S=\operatorname{Tr}_S\operatorname{Ad}_{V_n}\), since each \(\mathcal T\) is trace preserving. By coherent-information data processing,
\[
I_c(\tau,\mathcal D_S)\ge I_c(\tau,\mathcal E_S)
=S(\tau)-I(R:B_S).
\tag{A25}
\]
The equality uses purity of \(RB_SB_T\). Hence (A21) gives
\[
t_{\mathcal D_S}(\tau)\ge S(\tau)-2\log\operatorname{Cat}_k.
\tag{A26}
\]
Reveal the error-location set as a classical tag \(L\), of entropy \(\log\binom nk\). The tagged score is the average of (A26); forgetting this tag costs at most \(2H(L)\) by (A4). Therefore, for every input,
\[
\boxed{
S(\tau)-2\log\left[\binom nk\operatorname{Cat}_k\right]
\le t_{\mathcal C_{n,k}}(\tau)\le S(\tau).
}
\tag{A27}
\]
Equivalently, the true complete-reference environment leakage obeys
\[
I(R:E_k)\le\log\left[\binom nk\operatorname{Cat}_k\right].
\tag{A28}
\]
The location tag is only a comparison tool; its entire entropy cost was paid. No individual Pauli-axis tag was provided for free.

Let \(\Omega_n=I_{A_n}/d_n\). Applying (A27) to this explicit lawful input and using \(t_{\mathcal C_{n,k}^{\otimes2}}(\tau)\le S(\tau)\le2\log d_n\), we obtain the all-input finite comparison
\[
\boxed{
t_{\mathcal C_{n,k}^{\otimes2}}(\tau)
\le2t_{\mathcal C_{n,k}}(\Omega_n)
 +4\log\left[\binom nk\operatorname{Cat}_k\right].
}
\tag{A29}
\]
This supplies actual local comparison inputs, not an unknown local optimum. It holds on all mixed inputs and hence on all relevant maximal or high-rank inputs.

For \(k=1\), it gives the effective residual \(4\log n\). More generally,
\[
4\log\left[\binom nk\operatorname{Cat}_k\right]
\le4k\log(en/k)+8k.
\tag{A30}
\]
Thus \(k=O(n^{1-\alpha}/\log n)\) yields an explicit power-small normalized residual. This is a vanishing-noise scaling, not the original fixed-positive-\(p\) task.

If \(k/n\to p\in(0,1/4)\), then
\[
\frac4n\log\left[\binom nk\operatorname{Cat}_k\right]
\longrightarrow4[h_2(p)+2p]>0.
\tag{A31}
\]
Consequently (A29) does not close the actual central shell \(k\simeq np\). The sharpness of (A21) prevents a universal replacement of its erased-subset leakage by \(o(n)\); it does not exclude a more refined signed comparison or a restriction to unpaid maximizers.

## A5. The one-error shell: exact environment, a sharper all-input comparison, and PPT structure

Write \(U_{ij}=V_n^\dagger\operatorname{SWAP}_{ij}V_n\). The Kraus operators of \(\mathcal C_{n,1}\) are \(\sigma_a^{(i)}V_n/\sqrt{3n}\). On a singlet, rank-one rotation tensors have zero compression, and rank-two tensors have only the scalar part. Thus
\[
V_n^\dagger\sigma_a^{(i)}\sigma_b^{(j)}V_n
=\begin{cases}
\delta_{ab}I,&i=j,\\
\delta_{ab}(2U_{ij}-I)/3,&i\ne j.
\end{cases}
\tag{A32}
\]
For the second line, the scalar is identified by summing over \(a=b\) and using \(\boldsymbol\sigma_i\cdot\boldsymbol\sigma_j=2\operatorname{SWAP}_{ij}-I\).

After permuting the environment factors, the actual complement is
\[
\mathcal C_{n,1}^c(\tau)=\frac{I_3}{3}\otimes e_n(\tau),
\quad
[e_n(\tau)]_{ii}=1/n,
\quad
[e_n(\tau)]_{ij}=\frac{2\operatorname{Tr}(\tau U_{ij})-1}{3n}
\ (i\ne j).
\tag{A33}
\]
The formula extends linearly, replacing constants by \(\operatorname{Tr}X\) for an arbitrary operator \(X\). Because \(\sum_i\sigma_a^{(i)}V_n=0\), the all-ones site vector lies in the kernel of \(e_n(X)\) for every \(X\). Its support lies in the standard \(S_n\) representation of dimension \(n-1\).

At \(\Omega_n\), permutation covariance makes this state scalar on the standard representation, and its trace is one. Therefore
\[
e_n(\Omega_n)=P_{\mathrm{std}}/(n-1).
\tag{A34}
\]
Only total spin one occurs at Bob. At \(\Omega_n\), covariance makes Bob uniform on the entire spin-one subspace of dimension \(3m_{n,1}\). Hence
\[
\begin{aligned}
I_c(\Omega_n,\mathcal C_{n,1})
&=\log[m_{n,1}/(n-1)],\\
\delta_1(\Omega_n):=I(R:E)_{\Omega_n}
&=\log[d_n(n-1)/m_{n,1}].
\end{aligned}
\tag{A35}
\]
The exact multiplicity ratio is
\[
m_{n,1}/d_n=3n/(n+4),
\quad
\delta_1(\Omega_n)=\log\frac{(n-1)(n+4)}{3n}.
\tag{A36}
\]

For completeness, channel mutual information \(\delta_K(\tau)=S(\tau)+S(K^c\tau)-S(K\tau)\) is concave in \(\tau\). For a mixture, its Jensen difference is
\[
\chi_A+\chi_E-\chi_B\ge0,
\tag{A37}
\]
because \(\chi_B\le\chi_A\). Its covariance and irreducible input orbit then imply \(\delta_1(\tau)\le\delta_1(\Omega_n)\). We obtain
\[
\boxed{
t_{\mathcal C_{n,1}^{\otimes2}}(\tau)
\le2t_{\mathcal C_{n,1}}(\Omega_n)
 +4\log\frac{(n-1)(n+4)}{3n}.
}
\tag{A38}
\]
This sharpens the \(4\log n\) budget of (A29). The leakage maximum at \(\Omega_n\) does not say that its tilted score is maximal.

There is also an exact PPT property. Equation (A33) has equal \((i,j)\) and \((j,i)\) output entries as a linear map, so
\[
\mathsf T\circ e_n=e_n.
\tag{A39}
\]
Since \(e_n\) is CPTP on its support, it is completely copositive as well. Every reference/output state of this complement is PPT. To see directly why its coherent information is nonpositive, let \(\rho_{RE}\) be PPT and apply the reduction map on \(R\). The composition of reduction with transpose is CP, having Choi matrix \(I-F\ge0\). Thus
\[
\rho_{RE}\le I_R\otimes\rho_E.
\]
Operator monotonicity of the logarithm, restricted to supports or obtained by a positive regularization, implies
\[
S(RE)\ge S(E).
\]
Complementarity therefore gives
\[
I_c(\tau,\mathcal C_{n,1})\ge0
\tag{A40}
\]
for every input. This is not a degradability or tilted-additivity theorem. The same PPT argument is stable under tensor products, but does not bound the positive tilted superadditivity by itself.

### Exact four-spin calibration

For \(n=4\), the input is the \((2,2)\) irrep of \(S_4\), and both Bob's multiplicity and the active site environment are the standard \((3,1)\) irrep of dimension three. The standard tensor square contains one copy of \((2,2)\), lying in its symmetric square:
\[
\operatorname{Sym}^2(3,1)=(4)\oplus(3,1)\oplus(2,2).
\tag{A41}
\]
For the five conjugacy classes of sizes \((1,6,3,8,6)\), the standard character is \((3,1,-1,0,-1)\), and the \((2,2)\) character is \((2,0,2,-1,0)\). The symmetric-square character \((\chi(g)^2+\chi(g^2))/2\) is \((6,2,2,0,0)\), verifying (A41) and uniqueness. Accordingly the multiplicity Stinespring image is symmetric under swapping Bob and environment. Their channels are unitarily equivalent, so
\[
I_c(\tau,\mathcal C_{4,1})=0,
\qquad
t_{\mathcal C_{4,1}}(\tau)=-S(\tau),
\qquad
\max_\tau t_{\mathcal C_{4,1}^{\otimes r}}(\tau)=0
\tag{A42}
\]
for every \(r\). This calibrates one shell and explains why its four-spin geometry should not be mistaken for the large-\(n\), fixed-positive-noise central shell.

## A6. Global-Pauli aliases: exact compression and a low-weight limitation

For \(a=x,y,z\), the collective rotation \((-i\sigma_a)^{\otimes n}\) acts trivially on the complete singlet. Thus
\[
\sigma_a^{\otimes n}V_n=(-1)^{n/2}V_n.
\tag{A43}
\]
Modulo scalar Pauli phases, the group generated by these three words has four elements. For every Pauli word \(P\), the four words in its global orbit act proportionally on the singlet. Write \(U_{Pg}V_n=c_{P,g}U_PV_n\), \(|c_{P,g}|=1\). In the complete actual Stinespring isometry, its orbit contribution is
\[
U_PV_n\otimes\sum_g\sqrt{w_{Pg}}c_{P,g}|Pg\rangle
=\sqrt{\widetilde w_{[P]}}U_PV_n\otimes|v_{[P]}\rangle,
\tag{A44}
\]
where
\[
\widetilde w_{[P]}=\sum_gw_{Pg}.
\]
Different orbits have orthogonal environment supports. This is an exact isometric environment compression retaining every reference correlation. If \(N_a(P)\) counts the appearances of Pauli letter \(a\),
\[
\widetilde w_{[P]}
=\sum_{a=I,X,Y,Z}(1-p)^{N_a(P)}(p/3)^{n-N_a(P)}.
\tag{A45}
\]
For the classical error-word distribution, the entropy reduction under this four-to-one quotient is at most \(\log4=2\). The quantum leakage is preserved exactly by the support isometry in (A44); it is not approximated by that classical entropy.

There are no two distinct global aliases inside a shell of weight \(k<n/2\). Indeed,
\[
|Pg|=n-N_g(P),\qquad |P|=n-N_I(P)=k.
\]
Equality of these weights for a nonidentity \(g\) would require
\[
N_g(P)=N_I(P)=n-k>k,
\]
whereas \(N_g(P)\le k\). This is impossible. Thus the relevant shell \(k\simeq np\), \(p<1/4\), receives no within-shell Kraus duplication from this particular symmetry. Other collective-rotation linear relations remain, but cannot be inferred solely from the four-element quotient.

## A7. Why the one-error PPT mechanism fails in every central shell

The PPT property in (A39) is special to one error. In fact, for every even \(n\ge4\) and every \(2\le k\le n-2\), the actual shell complement \(\mathcal C_{n,k}^c\) is not PPT. This failure has a nonvanishing, explicitly bounded entanglement witness at fixed positive error density, including on inputs of asymptotically full exponential rank. It still does not imply a positive normalized fusion defect.

### A four-spin, two-error seed

Consider \(\mathcal C_{4,2}\), with 54 equiprobable Pauli words. By (A13), the Bob spin probabilities are input independent. Evaluate them on the product of singlets on pairs \(12\) and \(34\). Of the six possible error-support pairs, two are contained in one singlet and four meet both singlets.

For a same-pair support, the nine equally likely axis pairs preserve spin zero for the three equal-axis choices and produce spin one for the six distinct-axis choices. For a cross-pair support, the state is a uniform mixture of two independent spin-one triplets. Its total-spin probabilities are the normalized irrep dimensions \((1,3,5)/9\). Consequently,
\[
\begin{aligned}
\gamma_{2,0}&=\tfrac13\tfrac13+\tfrac23\tfrac19=\tfrac5{27},\\
\gamma_{2,1}&=\tfrac13\tfrac23+\tfrac23\tfrac39=\tfrac49,\\
\gamma_{2,2}&=\tfrac23\tfrac59=\tfrac{10}{27}.
\end{aligned}
\tag{A46}
\]
Bob's spin-two multiplicity has dimension one. Thus the normalized multiplicity Stinespring map in that sector is simply an isometry \(T:A_4\to N_{2,2}\) into the environment. The spin-two block of the complement on any input is
\[
\gamma_{2,2}\frac{I_5}{5}\otimes T\tau T^\dagger.
\tag{A47}
\]
Let \(|\Phi_2\rangle\) purify \(\Omega_4=I_2/2\), and let \(\rho^{(4)}_{R_4E_4}\) be its full complementary-channel output. The partial transpose of its spin-two block has five negative eigenvalues
\[
-\frac{\gamma_{2,2}}{2\cdot5}=-\frac1{27},
\tag{A48}
\]
because a normalized maximally entangled qubit has one partial-transpose eigenvalue \(-1/2\). The other spin blocks are orthogonal. With the negativity convention
\[
\mathfrak N(\rho):=\frac{\|\rho^{T_R}\|_1-1}{2},
\]
this proves
\[
\mathfrak N(\rho^{(4)})\ge\gamma_{2,2}/2=5/27.
\tag{A49}
\]
No numerical eigenvalue calculation enters this conclusion.

### Embedding the seed into an arbitrary actual fixed-weight shell

There is a lawful singlet isometry \(\iota:A_4\otimes A_{n-4}\to A_n\), obtained by taking a four-spin singlet and an \((n-4)\)-spin singlet. Use
\[
\tau^{(n)}=\iota(\Omega_4\otimes\Omega_{n-4})\iota^\dagger,
\tag{A50}
\]
where \(A_0=\mathbb C\). Purify both tensor factors and retain the full reference \(R_4R_{n-4}\).

In the actual Pauli-word environment, let \(\Pi\) project onto words having exactly two nonidentity letters in the first four positions. Its success probability is input independent and equals
\[
\begin{aligned}
\eta_{n,k}
&=\frac{N_{4,2}N_{n-4,k-2}}{N_{n,k}}
=\frac{6\binom{n-4}{k-2}}{\binom nk}\\
&=\frac{6k(k-1)(n-k)(n-k-1)}{n(n-1)(n-2)(n-3)}>0.
\end{aligned}
\tag{A51}
\]
After reordering the retained error-word labels, the unnormalized success block of the complete reference/environment state factors exactly as
\[
\Pi\rho^{(n)}\Pi
=\eta_{n,k}\,\rho^{(4)}_{R_4E_4}\otimes
\rho^{(n-4,k-2)}_{R_{n-4}E_{n-4}}.
\tag{A52}
\]
This identity follows by factoring each selected error word as a weight-two word on four sites times a weight-\((k-2)\) word on the remaining sites; the embedding and purification are also products. No cross terms inside either factor are deleted. Cross terms between success and failure are present in the original state and are handled by the next inequality.

Pinching the environment into \(\Pi\) and \(I-\Pi\) contracts the trace norm of the Hermitian partial transpose, and commutes with transposition on the reference. Moreover \(\|\sigma^{T_R}\|_1\ge\operatorname{Tr}\sigma=1\) for every normalized state. Thus
\[
\begin{aligned}
\| (\rho^{(n)})^{T_R}\|_1
&\ge \eta_{n,k}\| (\rho^{(4)})^{T_{R_4}}\|_1
\| (\rho^{(n-4,k-2)})^{T_{R_{n-4}}}\|_1+(1-\eta_{n,k})\\
&\ge\eta_{n,k}(1+\gamma_{2,2})+(1-\eta_{n,k})
=1+\eta_{n,k}\gamma_{2,2}.
\end{aligned}
\tag{A53}
\]
In particular,
\[
\boxed{\mathfrak N(\rho^{(n)})\ge\frac5{27}\eta_{n,k}>0.}
\tag{A54}
\]
If \(k/n\to p\in(0,1/4)\), its explicit lower bound tends to
\[
\frac{10}{9}p^2(1-p)^2>0.
\tag{A55}
\]
For \(n=2m\), the input rank satisfies
\[
\frac{\operatorname{rank}\tau^{(n)}}{d_n}
=\frac{2\operatorname{Cat}_{m-2}}{\operatorname{Cat}_m}
=\frac{m(m+1)}{2(2m-1)(2m-3)}\longrightarrow\frac18.
\tag{A56}
\]
Hence the obstruction is not confined to low-rank logical inputs or exponentially rare selected locations. It obstructs a PPT-based simplification of the actual leakage, rather than giving a counterexample to target (F). Neither a constant negativity lower bound nor asymptotically full exponential rank proves that this input is unpaid, nearoptimal, or has an extensive signed fusion defect. NPT also does not, by itself, prove positive quantum capacity of the complement or exclude other zero-capacity mechanisms.

### A dimension-independent distance from PPT, including the normalized Choi input

The witness can also be bounded in operator norm, so the obstruction is stronger than positivity failure of a possibly tiny eigenvalue. On the four-spin spin-two sector set
\[
W_0=I_5\otimes(|\psi^-\rangle\langle\psi^-|)^{T_{R_4}},
\]
using the isometric logical-qubit identification in (A47), and extend it by zero on the other sectors. Here \(|\psi^-\rangle\) is the antisymmetric two-qubit vector in the reference/logical-environment factors. Then
\[
\|W_0\|_\infty=\tfrac12,\qquad
\operatorname{Tr}(W_0\rho^{(4)})=-\gamma_{2,2}/2,
\tag{A57}
\]
and \(\operatorname{Tr}(W_0\sigma)\ge0\) for every PPT \(\sigma\). Indeed \(W_0\) is the partial transpose of a positive operator. Apply the success filter in (A52), trace the remaining reference/environment pair, and pull \(W_0\) back through the resulting CP trace-nonincreasing local map. Its adjoint is subunital and hence contracts the operator norm on Hermitian operators. The resulting full-system witness \(W\) satisfies
\[
\|W\|_\infty\le\tfrac12,\qquad
\operatorname{Tr}(W\rho^{(n)})=-\eta_{n,k}\gamma_{2,2}/2,
\quad
\operatorname{Tr}(W\sigma)\ge0\quad(\sigma\text{ PPT}).
\]
Trace-norm duality gives the explicit distance bound
\[
\boxed{\inf_{\sigma\,\mathrm{PPT}}\|\rho^{(n)}-\sigma\|_1
\ge\eta_{n,k}\gamma_{2,2}=\tfrac{10}{27}\eta_{n,k}.}
\tag{A58}
\]
All \(\sigma\) here are normalized states on the same full reference/environment space.

Finally, let \(\zeta^{(n)}\) denote the normalized Choi output of the actual shell complement, obtained by purifying \(\Omega_n\). Filter its reference onto the transpose of the logical subcode in (A50). The success probability is
\[
\lambda_n=\frac{2\operatorname{Cat}_{n/2-2}}{\operatorname{Cat}_{n/2}}\longrightarrow\tfrac18,
\]
and the normalized success state is exactly \(\rho^{(n)}\), up to a reference isometry. The same local pinching and bounded-witness arguments give
\[
\mathfrak N(\zeta^{(n)})\ge\tfrac5{27}\lambda_n\eta_{n,k},
\qquad
\inf_{\sigma\,\mathrm{PPT}}\|\zeta^{(n)}-\sigma\|_1
\ge\tfrac{10}{27}\lambda_n\eta_{n,k}.
\tag{A59}
\]
In particular, for \(k/n\to p\in(0,1/4)\),
\[
\liminf_n\mathfrak N(\zeta^{(n)})\ge\frac5{36}p^2(1-p)^2>0.
\tag{A60}
\]
Thus neither exact PPT nor a uniformly vanishing trace-norm PPT approximation of the actual shell Choi outputs can follow from singlet symmetry. This is still a fixed entanglement obstruction, not an extensive rate comparison or a no-go theorem for nearoptimizer compensation.

## A8. Exact calibration of the maximally mixed singlet input by relative-entropy data processing

This is a stronger fixed-density calibration than the small-block leakage lower bounds. It determines the normalized leakage and score of the explicit input \(\Omega_n\), with errors of order \(\log n/n\), for both the actual iid channel and a central fixed-weight shell. It does not optimize the tilted score over all inputs.

### General flat-subspace lemma for an orthogonal random-unitary channel

Let the physical Hilbert space have dimension \(D\), and let
\[
\mathcal P(X)=\sum_{\alpha}w_\alpha U_\alpha XU_\alpha^\dagger,
\qquad
\operatorname{Tr}(U_\beta^\dagger U_\alpha)=D\delta_{\alpha\beta},
\quad w_\alpha>0,\quad\sum_\alpha w_\alpha=1.
\tag{A61}
\]
Take any rank-\(r\) physical projector \(\Pi\), let \(\rho=\Pi/r\), \(\upsilon=I_D/D\), and set
\[
c=\log D-\log r,
\qquad H(w)=-\sum_\alpha w_\alpha\log w_\alpha.
\]
Use the actual word-label Stinespring isometry
\[
W=\sum_\alpha\sqrt{w_\alpha}U_\alpha\otimes|\alpha\rangle_E.
\]
Write \(B=\mathcal P(\rho)\), \(E=\mathcal P^c(\rho)\), and retain the complete reference that purifies \(\rho\). Unitality and orthogonality give
\[
\mathcal P(\upsilon)=\upsilon,
\qquad
\mathcal P^c(\upsilon)=\sum_\alpha w_\alpha|\alpha\rangle\langle\alpha|.
\tag{A62}
\]
For the second identity, its \((\alpha,\beta)\) entry is
\(\sqrt{w_\alpha w_\beta}\operatorname{Tr}(\upsilon U_\beta^\dagger U_\alpha)\).
For \(\rho\), the diagonal entries of the actual complementary output remain exactly \(w_\alpha\), since every \(U_\alpha\) is unitary. Therefore
\[
\begin{aligned}
D(\rho\Vert\upsilon)&=c,\\
D_B:=D(B\Vert\upsilon)&=\log D-S(B),\\
D_E:=D\!\left(E\middle\Vert\sum_\alpha w_\alpha|\alpha\rangle\langle\alpha|\right)
&=H(w)-S(E).
\end{aligned}
\tag{A63}
\]
These formulas do not replace the quantum environment by a classical random variable: every off-diagonal entry of \(E\) remains in \(S(E)\). Only the cross-entropy with its known diagonal reference is evaluated. Data processing under the physical channel and under its physical complement gives independently
\[
0\le D_B\le c,\qquad 0\le D_E\le c.
\tag{A64}
\]
The actual full-reference leakage is consequently
\[
\boxed{
\delta_{\mathcal P}(\rho):=I(R:E)
=H(w)-c-D_E+D_B,
\qquad
\max\{0,H(w)-2c\}\le\delta_{\mathcal P}(\rho)\le H(w).
}
\tag{A65}
\]
The equality uses \(I(R:E)=S(\rho)+S(E)-S(B)\), valid because \(RBE\) is pure. The interval follows from (A64) and nonnegativity of mutual information. The corresponding tilted score satisfies
\[
\boxed{
\log D-c-2H(w)
\le t_{\mathcal P}(\rho)
\le\min\{\log D-c,\ \log D+3c-2H(w)\}.
}
\tag{A66}
\]
The lemma is valid for every flat physical subspace. It does not need an unproved shellwise spectral floor, a distance property of the code, or any removal of operator multiplicities.

### Applying the lemma to the complete singlet

For \(\rho=V_n\Omega_nV_n^\dagger\), \(D=2^n\), \(r=d_n\), put
\[
c_n=n-\log d_n.
\]
The elementary central-binomial estimate
\(\binom n{n/2}\ge2^n/(n+1)\), obtained because this coefficient is the largest of the \(n+1\) coefficients summing to \(2^n\), gives
\[
0\le c_n\le\log[(n+1)(n/2+1)]\le2\log(n+1).
\tag{A67}
\]
Every actual Pauli word is Hilbert--Schmidt orthogonal on the full physical input space. In a fixed shell, \(H(w)=\log N_{n,k}\), so (A65) becomes
\[
\boxed{
\max\{0,\log N_{n,k}-2c_n\}
\le I(R:E_k)_{\Omega_n}
\le\log N_{n,k}.
}
\tag{A68}
\]
For the actual iid Pauli channel, the genuine word entropy is
\[
H(w)=n h_4(p),\qquad h_4(p)=h_2(p)+p\log3,
\]
and exactly the same argument gives
\[
\boxed{
\max\{0,nh_4(p)-2c_n\}
\le I(R:E)_{\Omega_n,K_{n,p}}
\le nh_4(p).
}
\tag{A69}
\]
No weight flag is introduced in (A69); \(E\) is the entire actual iid environment. In both cases, the relative entropy in (A63) is taken for the full physical channel before restricting its input to the singlet. Thus the comparison with the maximally mixed physical input is legitimate even though that comparison input is not a lawful logical code state. It is used only to bound the entropy of the actual lawful input.

For completeness, the leakage maximum is attained at \(\Omega_n\) for each shell and for the iid channel. For an arbitrary mixture, the Jensen difference of \(\delta\) is \(\chi_A+\chi_E-\chi_B\ge0\), as in (A37); hence \(\delta\) is concave. Permutation covariance makes it invariant under the logical \(S_n\) action. Averaging any input over this irreducible representation produces \(\Omega_n\). Therefore
\[
\delta_{\mathcal C_{n,k}}(\tau)\le\delta_{\mathcal C_{n,k}}(\Omega_n),
\qquad
\delta_{K_{n,p}}(\tau)\le\delta_{K_{n,p}}(\Omega_n).
\tag{A70}
\]
This is an optimization statement about leakage, not about \(t=S-2\delta\).

### Explicit errors, fixed-density limits, and the limitation of the dimension-only comparison

Let \(u=k/n\). The elementary type bounds
\[
nh_2(u)-\log(n+1)\le\log\binom nk\le nh_2(u)
\tag{A71}
\]
follow by writing the binomial probability at parameter \(u\): the probability at \(k\) is a mode and is therefore at least \(1/(n+1)\), while every probability is at most one. Equations (A67)--(A68) consequently imply the explicit all-\(n,k\) bounds
\[
0\le h_4(u)-\frac1n I(R:E_k)_{\Omega_n}
\le\frac{\log(n+1)+2c_n}{n}
\le\frac{5\log(n+1)}n,
\tag{A72}
\]
and (A66) implies
\[
\left|\frac1n t_{\mathcal C_{n,k}}(\Omega_n)-[1-2h_4(u)]\right|
\le\frac{3c_n+2\log(n+1)}n
\le\frac{8\log(n+1)}n.
\tag{A73}
\]
For iid noise, the corresponding estimates are
\[
0\le h_4(p)-\frac1n I(R:E)_{\Omega_n,K_{n,p}}
\le\frac{2c_n}{n},
\qquad
\left|\frac1n t_{K_{n,p}}(\Omega_n)-[1-2h_4(p)]\right|
\le\frac{3c_n}{n}.
\tag{A74}
\]
They are uniform in \(p\). In a central shell with \(k/n\to p\), continuity of \(h_4\) now proves
\[
\frac1n I(R:E_k)_{\Omega_n}\longrightarrow h_4(p),
\qquad
\frac1n t_{\mathcal C_{n,k}}(\Omega_n)\longrightarrow1-2h_4(p),
\tag{A75}
\]
and the same two limits hold directly for the actual iid channel. If \(I=[p_-,p_+]\Subset(0,1/4)\) and \(|k/n-p|\le1/n\), the derivative \(h_4'(x)=\log[3(1-x)/x]\) adds at most \(\log(6/p_-)/n\) to the first normalized estimate, and twice that to the second, for \(n\ge2/p_-\). This supplies an explicit uniform central-shell calibration.

For any single channel, the dimension-only local comparison with \(\Omega_n\) reads
\[
t_{\mathcal C_{n,k}^{\otimes2}}(\tau)
\le2\log d_n
=2t_{\mathcal C_{n,k}}(\Omega_n)+4\delta_{\mathcal C_{n,k}}(\Omega_n).
\tag{A76}
\]
Equations (A68) and (A75) prove that this particular residual has normalized limit \(4h_4(p)>0\) at fixed positive density. Thus this proof route cannot give an effectively sublinear residual. Equation (A76) may be loose because it discarded the joint leakage: nothing here proves that the pair \((\Omega_n,\Omega_n)\) itself fails target (F), or that the optimized global gain is extensive. Recovering a signed joint/local cancellation remains essential.

### Independent small-block consistency check

There is a separate actual-singlet derivation of a weaker extensive lower bound. Embed \(m=\lfloor n/4\rfloor\) independent \(\Omega_4\) inputs, with a pure two-spin singlet when \(n\equiv2\pmod4\). Dephase the actual error environment by the vector of within-block error weights, preserving every coherence inside each selected shell. The tag law is independent of the full reference; conditional complement states factor into the local shell outputs. Data processing and additivity of mutual information for those product states give
\[
\delta_{\mathcal C_{n,k}}(\Omega_n)
\ge m\left[\frac{4\binom{n-4}{k-1}}{\binom nk}
+\frac{20}{27}\frac{6\binom{n-4}{k-2}}{\binom nk}\right].
\tag{A77}
\]
Here (A70) pays the change from the product input to \(\Omega_n\); (A42) gives \(\delta_{\mathcal C_{4,1}}(\Omega_4)=1\); and the independent spin-two identity sector in (A47) gives \(\delta_{\mathcal C_{4,2}}(\Omega_4)\ge2\gamma_{2,2}=20/27\). Its normalized lower limit is \(p(1-p)^3+(10/9)p^2(1-p)^2\). This check is subsumed quantitatively by (A68); it illustrates that actual local quantum leakage can be propagated to a fixed-density shell without treating the weight tag as a free protocol resource.

### A finite comparison on a specified high-entropy region, and why it does not cover the remaining maximum

The algebra of (A63)--(A65) does not actually require flatness when the input-dependent deficit is retained. For an arbitrary physical input \(\rho\), replace \(c\) by
\[
c(\rho)=\log D-S(\rho)=D(\rho\Vert I_D/D).
\]
The same diagonal identity and two applications of data processing give
\[
t_{\mathcal P}(\rho)\le
\min\{S(\rho),\ 4\log D-3S(\rho)-2H(w)\}.
\tag{A78}
\]
Now let \(\tau\) be any input on the actual two-block domain \(A_n\otimes A_n\), and define its logical entropy deficit
\[
\varepsilon(\tau)=2\log d_n-S(\tau)\ge0.
\]
The physical dimension in (A78) is \(2^{2n}\). For two actual shell channels, write \(H_k=\log N_{n,k}\), \(H_\ell=\log N_{n,\ell}\). Their product word distribution has entropy \(H_k+H_\ell\). Substituting \(S(\tau)=2n-2c_n-\varepsilon\) in (A78) gives
\[
t_{\mathcal C_{n,k}\otimes\mathcal C_{n,\ell}}(\tau)
\le2n+6c_n+3\varepsilon(\tau)-2(H_k+H_\ell).
\tag{A79}
\]
By the lower bound in (A66), the sum of the two lawful explicit local scores obeys
\[
t_{\mathcal C_{n,k}}(\Omega_n)+t_{\mathcal C_{n,\ell}}(\Omega_n)
\ge2n-2c_n-2(H_k+H_\ell).
\]
Therefore
\[
\boxed{
t_{\mathcal C_{n,k}\otimes\mathcal C_{n,\ell}}(\tau)
\le t_{\mathcal C_{n,k}}(\Omega_n)+t_{\mathcal C_{n,\ell}}(\Omega_n)
+8c_n+3\varepsilon(\tau).
}
\tag{A80}
\]
The same inequality holds for the actual iid channel, directly using its orthogonal Pauli word law, and for the weight-flagged channel, by averaging (A80) on the same \(\tau\). Thus the class with an explicit bound \(\varepsilon(\tau)\le Cn^{1-\alpha}\) has a lawful common local comparison with residual
\(8c_n+3Cn^{1-\alpha}\le16\log(n+1)+3Cn^{1-\alpha}\). Existing fusion estimates make this residual effective on that specified class.

This is **not** coverage of the original nearoptimal inputs. The root's independently audited entropy-deficit result, using the inherited rate identity \(R(p)=Q(\mathcal N_p)\) and the existing coherent-information hashing lower bound, proves that whenever \(0<h_4(p)<1\), original nearoptimal single-block inputs satisfy
\[
\liminf_n\frac{n-S(\tau_n)}n\ge\frac{h_4(p)}3>0.
\tag{A81}
\]
Indeed (A78) gives \(t/n\le1-2h_4(p)+3[n-S(\tau_n)]/n\), while the inherited nearoptimal limit and hashing lower bound give \(t/n\to R(p)\ge1-h_4(p)\); rearranging proves (A81).
For original two-block nearoptimizers the same statement holds per \(2n\) physical qubits. Since \(c_n=O(\log n)\), it forces a linear logical deficit \(\varepsilon\), rather than the sublinear deficit required to make (A80) effective. Hence this region theorem locates a class which can be paid; it does not close the remaining physical maximum or establish additional coverage of its asymptotic core. High rank remains compatible with a linear entropy deficit.

## A9. What this branch does and does not connect to the main theorem

Equations (A29) and (A38) are explicit lawful comparisons on every input, including high-rank inputs. Their residuals give effective tails in small-weight regimes. Equations (A15)--(A16) identify the exact multiplicity channels carrying all of the remaining reference correlations. Equations (A21)--(A24) provide a sharp full-reference subsystem-leak bound and show where its extension to the main fixed-positive-noise regime fails. Equation (A44) is a true actual-singlet compression, with a quantified constant-size gain.

The calibration (A65)--(A75) also computes the normalized leakage and score of the explicit \(\Omega_n\) baseline, uniformly and with logarithmic finite-length errors. For \(k\simeq np\) with fixed positive \(p\), however, no inequality of this branch makes the residual in target (F) effectively sublinear. In particular, neither the polynomial number of spin labels nor small SU(2) carriers makes the exponentially large multiplicity channels classical or freely optimizable. A successful next bridge must control their signed quantum correlations together with an actual local reoptimization gain, or must prove a paid restriction on the relevant maximizing supports.

The sharp erased-subsystem family need not be unpaid by the known local baselines. A counterexample to a uniform erasure-leak improvement is not a counterexample to the proposed nearoptimizer compensation. The exact \(k=1\) results are all-length structural calibrations, not a claim about a fixed noise interval in the original problem.

The second-pass construction (A46)--(A60) also explains why the all-length one-error PPT result cannot be promoted, even by a uniform vanishing PPT approximation of the actual shell Choi outputs, to the relevant central shell: actual environment coherence transmits an embedded logical qubit with constant selected probability. This argument keeps the true error environment and full high-rank reference. The quantitative entanglement witness does not replace the Umegaki signed-correlation comparison needed in (F).

## A10. Finite certificate scope

The companion standard-library rational certificate checks the Catalan multiplicity identity, the exact rational extremal sector weights, the four-spin character decomposition, physical singlet projectors/Pauli compressions at \(n=4,6\), the actual \((4,2)\) shell spin weights in (A46), and the exact filtering probability in (A51). It is independent of floating-point eigenvalues. These finite identities support the conventions and displayed algebra; the analytic proofs above carry the all-\(n\), full-reference statements and do not certify the still-open main comparison.


\clearpage

# B: true entropy comparisons, parameter control, and two precise route obstructions

**Status.** The final tight rate and target (F) for fixed-density errors remain open. This branch independently verifies the error-weight flag reduction, records its exact optimizer scope, proves a finite fresh-noise conditional-information identity and a uniform parameter modulus, and identifies two rigorously scoped obstructions to otherwise natural entropy proofs. The main new obstruction is an extensive gap for a particular one-Bob-state entropy linearization, on the actual full singlet channel and a whole positive-rate noise interval. The gap does not exclude other variational methods.

No numerical observation is used to prove an all-parameter or all-length statement. Standard entropy facts used below are derived or their relevant application is shown. The local witness residual in Section 7 was independently communicated by C and algebraically checked here. The one-error singlet structure in Section 8 is A's result; this branch checks its entropy implications.

## B1. Definitions and elementary entropy bounds

All logarithms are base two; \(\ln\) denotes the natural logarithm. For an input \(\tau\) with a full purification \(\psi_{RA}\) and a channel \(K:A\to B\),
\[
t_K(\tau)=-2S(R|B)-S(\tau)
=2S(B)-2S(E)-S(\tau)
=S(\tau)-2I(R:E).
\tag{B1}
\]
The equality using \(E\) requires the actual complementary output of a Stinespring isometry. The conditional-entropy expression needs only the \(RB\) state and therefore remains valid when the receiver has a flag or an untouched spectator system.

Araki--Lieb gives \(-S(\tau)\le I_c(\tau,K)\le S(\tau)\). Consequently,
\[
-3S(\tau)\le t_K(\tau)\le S(\tau)\le\log d_A.
\tag{B2}
\]
Pure inputs have score zero. The score is continuous on the compact input state space, so its maximum is attained. No stationary condition is being used as a sufficient global-optimality condition.

## B2. Audit of the common error-weight flag

Let \(\mathcal C_{n,k}\), \(q_k\), and \(\overline K\) be as in the frozen target. The error weight has input-independent law \(q\), since every Pauli Kraus operator obeys \(F_P^\dagger F_P=w_PI\). Tracing the classical output \(Z\) from \(\overline K\) gives the original \(K\).

For the joint state \(\omega_{RBZ}=({\rm id}_R\otimes\overline K)(\psi)\),
\[
\begin{aligned}
t_{\overline K}(\tau)-t_K(\tau)
&=2[S(R|B)-S(R|BZ)]\\
&=2I(R:Z|B).
\end{aligned}
\tag{B3}
\]
Strong subadditivity gives the lower bound zero. Since \(Z\) is classical,
\(S(Z|RB)\ge0\) and \(S(Z|B)\le H(Z)\). Therefore
\[
0\le t_{\overline K}(\tau)-t_K(\tau)
\le2H(q)\le2\log(n+1).
\tag{B4}
\]
There is no physically free flag in the original protocol: (B4) pays for adding it.

The output is the classical direct sum \(\sum_kq_k|k\rangle\langle k|\otimes\omega^k_{RB}\). Applying \(S(\sum q_k|k\rangle\langle k|\otimes\rho_k)=H(q)+\sum q_kS(\rho_k)\) to both \(BZ\) and \(RBZ\) gives
\[
t_{\overline K}(\tau)=\sum_kq_kt_{\mathcal C_{n,k}}(\tau).
\tag{B5}
\]
The same input \(\tau\) occurs in all terms. In two blocks the flag law is \(q\otimes q\), even for an entangled input: the corresponding Kraus effects are \(q_kq_lI\). Thus
\[
0\le t_{\overline K^{\otimes2}}(\tau)-t_{K^{\otimes2}}(\tau)
\le4H(q).
\tag{B6}
\]
Writing \(\overline a_n\) and \(\overline b_n^{(2)}\) for the flagged maxima,
\[
0\le\overline a_n-a_n\le2H(q),\qquad
0\le\overline b_n^{(2)}-b_n^{(2)}\le4H(q).
\]
Both nonnegative errors lie in intervals of the same length after multiplying the local one by two. Hence the optimized gaps satisfy the sharper difference bound
\[
\boxed{|\overline{\mathcal G}_n-\mathcal G_n|\le4H(q),}
\tag{B7}
\]
not an unnecessarily doubled \(8H(q)\).

### B2.1 A complement description, without changing its entropy

In the original Pauli environment, let \(\Pi_k\) project onto the span of labels of weight \(k\). A Stinespring realization of the flagged channel copies only the weight to \(Z\). Its complementary state is
\[
\overline K^c(X)=\sum_k\Pi_kK^c(X)\Pi_k.
\tag{B8}
\]
All coherences between Pauli errors of the same weight are retained. Equation (B3) equivalently says that pinching the genuine environment in these \(n+1\) blocks reduces \(I(R:E)\) by at most \(H(q)\). It does not justify deleting within-weight coherence or permutation multiplicities.

### B2.2 Uniform score proximity does not transfer derivatives or spectral floors

For \(k=0\), \(\mathcal C_{n,0}=\operatorname{Ad}_{V_n}\) is an isometry. If two logical pure states are orthogonal, their Bob outputs under this channel are orthogonal, so their relative entropy is infinite. For every \(p>0\), however, the original Bob outputs satisfy \(K_{n,p}(\sigma)\succeq(2p/3)^nI\) and the same Bob relative entropy is finite. Thus a finite bound such as (B4), or the shell-score bounds below, does not imply a comparable BKM kernel, support, or derivative bound. Original-channel stationary equations must not be assigned to flagged or shell maximizers.

## B3. Shell continuity and the exact size of optimizer transfer

The adjacent-shell coupling was independently found by D/root; the following entropy proof checks the constant and its full-reference scope. Draw a uniform Pauli string \(P\) of weight \(k<n\), a uniform position \(i\) outside its support, and a uniform \(a\in\{x,y,z\}\). Put \(Q=\sigma_a^{(i)}P\) and mark \(C=(i,a)\). Then \(Q\) is uniform at weight \(k+1\): each weight-\(k+1\) string has exactly \(k+1\) preimages, and
\[
N_{n,k}(n-k)3=N_{n,k+1}(k+1).
\tag{B9}
\]
The marginal mark law is uniform on \(3n\) values. The two marked output channels, before and after replacing \(P\) by \(Q\), are related by the receiver-controlled unitary \(\sum_{i,a}|i,a\rangle\langle i,a|\otimes\sigma_a^{(i)}\). Their scores are equal. Forgetting the mark costs a score in \([0,2\log(3n)]\) on either side, by (B3). Subtracting the two costs gives
\[
\boxed{|t_{\mathcal C_{n,k+1}\otimes L}(\tau)
-t_{\mathcal C_{n,k}\otimes L}(\tau)|\le2\log(3n),}
\tag{B10}
\]
for any additional channel \(L\), any correlated input, and a complete purification of that entire input. In particular the constant is independent of the spectator dimension.

Let \(k_0\) be a nearest integer to \(np\), and set
\[
\varepsilon_n(p)=2\log(3n)\left[\sqrt{np(1-p)}+\tfrac12\right].
\tag{B11}
\]
Telescoping (B10), then using \(\mathbb E|K-k_0|\le\sqrt{\operatorname{Var}K}+|np-k_0|\), gives the uniform fixed-input estimates
\[
|t_{\overline K}(\sigma)-t_{\mathcal C_{n,k_0}}(\sigma)|
\le\varepsilon_n(p),
\tag{B12}
\]
\[
|t_{\overline K^{\otimes2}}(\tau)
-t_{\mathcal C_{n,k_0}^{\otimes2}}(\tau)|
\le2\varepsilon_n(p).
\tag{B13}
\]
These bounds are uniform over all inputs before optimization. Consequently local optima differ by at most \(\varepsilon_n\), joint optima by at most \(2\varepsilon_n\), and the two optimized gaps by at most \(4\varepsilon_n\).

There is also a noncircular bound on optimizing separately at each weight. If \(a_{n,k}=\max_\sigma t_{\mathcal C_{n,k}}(\sigma)\), then
\[
0\le\sum_kq_ka_{n,k}-\overline a_n\le2\varepsilon_n(p).
\tag{B14}
\]
Indeed (B10) implies \(a_{n,k}\le a_{n,k_0}+2\log(3n)|k-k_0|\), while a single central-shell optimizer gives \(\overline a_n\ge a_{n,k_0}-\varepsilon_n\). This proves a paid relaxation; without (B10), interchanging the maximization and weighted sum would be unjustified.

An original joint maximizer \(\tau_*\) is not necessarily a central-shell maximizer. Let \(b_{n,k_0}^{(2)}\) denote the latter optimum. Equations (B6) and (B13) give
\[
\begin{aligned}
b_{n,k_0}^{(2)}&\le b_n^{(2)}+4H(q)+2\varepsilon_n,\\
t_{\mathcal C_{n,k_0}^{\otimes2}}(\tau_*)&\ge b_n^{(2)}-2\varepsilon_n.
\end{aligned}
\]
Therefore
\[
\boxed{b_{n,k_0}^{(2)}
-t_{\mathcal C_{n,k_0}^{\otimes2}}(\tau_*)
\le4H(q)+4\varepsilon_n(p).}
\tag{B15}
\]
The right side grows as \(\sqrt n\log n\). It is a small *rate* deficit, not a vanishing absolute deficit. The proof cannot use exact central-shell stationarity on \(\tau_*\), and a theorem requiring absolute \(\epsilon\to0\) nearoptimality would not automatically apply.

## B4. Fresh noise: exact conditional-information loss and a parameter modulus

Write \(\eta_p=1-4p/3\). If \(0\le p<q\le1/4\), set
\[
r=\frac{q-p}{\eta_p}.
\tag{B16}
\]
The visibility identity \(\eta_q=\eta_p(1-4r/3)\) proves
\(\mathcal N_q=\mathcal N_r\circ\mathcal N_p\). Apply an isometry for the fresh \(L\)-qubit channel \(\mathcal N_r^{\otimes L}\) to the receiver's output at \(p\), and call its environment \(F\) and final receiver \(B_q\). Isometric invariance and the conditional entropy chain rule yield
\[
\boxed{t_{K_{L,p}}(\tau)-t_{K_{L,q}}(\tau)
=2I(R:F|B_q)\ge0.}
\tag{B17}
\]
This is an exact finite-increment identity. No differentiability, original input floor, or moving-support derivative is needed.

The sharp elementary upper bound comes from a *classical* full fresh-error flag. Let \(W\) denote the Pauli string of the fresh error, with entropy
\[
H(W)=Lh_4(r),\qquad h_4(r)=h_2(r)+r\log3.
\]
The receiver-controlled inverse Pauli maps the flagged \(RB_qW\) state to the pre-noise \(RB_p\) state tensored with the independent law of \(W\). Hence the flagged score equals the pre-noise score, and
\[
\boxed{0\le t_{K_{L,p}}(\tau)-t_{K_{L,q}}(\tau)
=2I(R:W|B_q)\le2Lh_4(r).}
\tag{B18}
\]
The quantum \(F\) and classical \(W\) extensions need not be identical states; the two conditional informations have the same displayed value because both compute this coherent-information difference. Bounding the quantum quantity merely by \(2S(F)\) would lose an unnecessary factor two.

Maximizing preserves the one-sided bounds. For the local and actual two-block optima,
\[
0\le a_n(p)-a_n(q)\le2nh_4(r),\quad
0\le b_n^{(2)}(p)-b_n^{(2)}(q)\le4nh_4(r).
\tag{B19}
\]
Thus
\[
\boxed{\left|\frac{\mathcal G_n(p)}n-
\frac{\mathcal G_n(q)}n\right|\le4h_4(r).}
\tag{B20}
\]
Again the factor is four rather than eight because both terms subtracted in the gap lie in \([0,4nh_4(r)]\).

For a fixed compact \(I\subset(0,1/4)\), put \(\eta_-=1-4\max I/3\). An explicit modulus is
\[
\omega_I(\delta)=4h_4(\delta/\eta_-),
\tag{B21}
\]
on the relevant parameter range. Here \(\delta/\eta_-<3/4\), where \(h_4\) is increasing. Equation (B21) applies uniformly in block length.

As a qualitative consequence, the inherited pointwise convergence \(\mathcal G_n(p)/n\to0\) is uniform on every such \(I\). To prove this, fix \(\epsilon>0\), choose a finite \(\delta\)-net with \(\omega_I(\delta)<\epsilon/2\), choose a sufficiently large block length for each of the finitely many net points using pointwise convergence, and take their maximum. This argument supplies no known block threshold: the pointwise thresholds are precisely what is missing. It does not give an effective fusion tail or prove computability of the capacity.

## B5. A rigorous obstruction to a direct antidegradable noise anchor

The exact noise-loss identity suggests comparing joint and local losses between \(p\) and a more noisy point \(q\). The following statement shows why the antidegradable endpoint cannot close this particular comparison by itself.

First prove that \(q_*=1/4\) is antidegradable in the convention used here. Let \(F\) be the swap on two qubits and \(P_{\rm sym}=(I+F)/2\). The universal symmetric cloner
\[
\mathcal V(X)=\frac23P_{\rm sym}(X\otimes I)P_{\rm sym}
\tag{B22}
\]
is CP and trace preserving because \(\operatorname{Tr}P_{\rm sym}(X\otimes I)=3\operatorname{Tr}X/2\). Each marginal is
\[
\operatorname{Tr}_2\mathcal V(X)
=\frac23X+\frac16\operatorname{Tr}(X)I
=\mathcal N_{1/4}(X).
\tag{B23}
\]
For example, expand the two symmetrizers and use the four partial traces \(2X,X,X,(\operatorname{Tr}X)I\). Symmetry gives the other marginal. A Stinespring environment retaining the second clone can simulate the first by tracing its remaining system. This proves antidegradability, including after tensor powers and the singlet embedding.

For an antidegradable channel, data processing gives \(I_c(B)\le I_c(E)=-I_c(B)\), so
\[
t_{K_{n,q_*}}(\sigma)\le-S(\sigma),\qquad a_n(q_*)=0.
\tag{B24}
\]
Every exact local score maximizer at \(q_*\) is therefore pure.

For arbitrary local witnesses \(\sigma_1,\sigma_2\), let their total deficit at \(q\) be
\[
\epsilon_q=2a_n(q)-t_{K_{n,q}}(\sigma_1)
-t_{K_{n,q}}(\sigma_2)\ge0.
\]
Define the fresh-noise losses \(L_n(\sigma)=t_{K_{n,p}}(\sigma)-t_{K_{n,q}}(\sigma)\). If \(\tau_p\) is an original joint maximizer at \(p\), then
\[
\boxed{\mathcal G_n(p)\le\mathcal G_n(q)
+L_{2n}(\tau_p)-L_n(\sigma_1)-L_n(\sigma_2)+\epsilon_q.}
\tag{B25}
\]
Indeed the joint optimum at \(q\) upper-bounds \(t_{K_q^{\otimes2}}(\tau_p)\), while the two scores at \(p\) lower-bound \(2a_n(p)\). Subtracting proves (B25). All losses can be written as twice the true fresh-environment conditional information by (B17).

Now take \(q=q_*\). Equation (B24) gives
\(S(\sigma_1)+S(\sigma_2)\le\epsilon_{q_*}\). By (B2), each loss is at most \(4S(\sigma_i)\), so
\[
L_n(\sigma_1)+L_n(\sigma_2)\le4\epsilon_{q_*}.
\tag{B26}
\]
Writing \(b=b_n^{(2)}(p)=t_{K_p^{\otimes2}}(\tau_p)\), (B24) and (B2) also give
\[
L_{2n}(\tau_p)
\ge b+S(\tau_p)\ge2b.
\tag{B27}
\]
Therefore the raw excess-loss term in (B25) obeys
\[
\boxed{L_{2n}(\tau_p)-L_n(\sigma_1)-L_n(\sigma_2)
\ge2b_n^{(2)}(p)-4\epsilon_{q_*}.}
\tag{B28}
\]
On any interval with a certified local baseline \(a_n(p)\ge cn\), one has \(b_n^{(2)}\ge2cn\); the right side is at least \(4cn-4\epsilon_{q_*}\). Thus forcing the local comparison to be optimal at the antidegradable endpoint leaves an extensive residual on actual positive-rate original maximizers. This disproves a small-residual claim for that particular direct anchor mechanism. It does not exclude shorter noise increments with a new reoptimization theorem, a different signed potential, or comparisons that explicitly pay for the local entropy emerging as the noise decreases.

## B6. A particular variational relaxation equals twice Holevo information

This is the branch's main independently derived route obstruction. It concerns the *order of one precise relaxation*, not every variational or Brascamp--Lieb method.

For a fixed positive density \(\beta_B\), relative entropy nonnegativity gives
\(S(K\tau)\le-\operatorname{Tr}(K\tau)\log\beta\). Define
\[
F_\beta(\tau)
=-2\operatorname{Tr}(K\tau)\log\beta
-2S(K^c\tau)-S(\tau),
\quad
U(K)=\inf_{\beta>0,\operatorname{Tr}\beta=1}\max_\tau F_\beta(\tau).
\tag{B29}
\]
Then \(t_K(\tau)\le F_\beta(\tau)\), so \(a(K)\le U(K)\). Moreover,
\[
F_\beta(\tau)=t_K(\tau)+2D(K\tau\Vert\beta).
\tag{B30}
\]
For fixed \(\beta\), the first term of (B29) is linear in \(\tau\), while the two negative entropy terms are convex. Hence \(F_\beta\) is convex. Decompose any input into pure states; convexity shows its score is no larger than the largest pure-component value. For pure \(v\), Bob and environment have equal entropy and the input entropy vanishes, giving
\[
\max_\tau F_\beta(\tau)=2\max_{v\ {\rm pure}}D(Kv\Vert\beta).
\tag{B31}
\]

Let \(\chi(K)\) be the maximum Holevo information over finite input ensembles. Refining mixed ensemble members into pure states cannot decrease the Holevo quantity, by entropy concavity, so pure ensembles suffice. The information-radius formula is
\[
\chi(K)=\inf_\beta\max_{v\ {\rm pure}}D(Kv\Vert\beta).
\tag{B32}
\]
For completeness, one direction follows from the exact identity
\[
\sum_xp_xD(\omega_x\Vert\beta)
=\chi(\{p_x,\omega_x\})+D(\overline\omega\Vert\beta).
\tag{B33}
\]
For the reverse direction, choose an optimal finite ensemble and its average \(\beta_*\). In our physical model every output is positive, so \(\beta_*>0\). Adding any pure output \(\omega\) with weight \(s\) changes its Holevo quantity by
\[
s[D(\omega\Vert\beta_*)-\chi(K)]+o(s).
\]
Optimality forces \(D(\omega\Vert\beta_*)\le\chi(K)\) for every pure output, proving (B32). Existence of an optimal finite ensemble follows from compactness and finite-dimensional Caratheodory reduction of the pair consisting of its average output and average output entropy. For a general channel whose outputs do not fill \(B\), the same argument first works on their joint support; smoothing the reference by an arbitrarily small maximally mixed component then gives the infimum over strictly positive references in (B29).

Combining (B29)--(B32),
\[
\boxed{U(K)=2\chi(K).}
\tag{B34}
\]
Thus optimizing a single Bob cross-entropy reference after globally maximizing the remaining negative entropies produces a classical Holevo-radius bound. It does not preserve the optimized quantum tilted objective.

### B6.1 An extensive gap on the actual full singlet channel, at positive rate

Set \(d=d_n\), \(\Omega_n=I_d/d\), and \(h_4(p)=h_2(p)+p\log3\). The full physical Pauli error law has entropy \(nh_4(p)\).

For each pure input, the Stinespring environment has diagonal equal to that error law. Pinching it in the Pauli basis can only increase entropy, so its entropy, and hence the pure-input Bob entropy, is at most \(nh_4(p)\).

For any orthonormal pure input basis with uniform prior and mean \(\Omega_n\), the average Bob entropy obeys
\[
S(K\Omega_n)\ge S(V_n\Omega_nV_n^\dagger)=\log d_n.
\tag{B35}
\]
This follows directly from entropy concavity and the random-unitary form of the physical noise. The ensemble therefore gives
\[
\chi(K_{n,p})\ge\log d_n-nh_4(p).
\tag{B36}
\]
On the other hand, (B2) gives \(a_n\le\log d_n\). Equations (B34) and (B36) imply
\[
\boxed{U(K_{n,p})-a_n(p)\ge\log d_n-2nh_4(p).}
\tag{B37}
\]
The same expression is a known elementary score lower bound: using (B35) and \(S(K^c\Omega_n)\le nh_4(p)\) in (B1) gives
\[
a_n(p)\ge t_K(\Omega_n)\ge\log d_n-2nh_4(p).
\tag{B38}
\]
We do not claim (B38) as a new capacity lower bound; its use here quantifies the relaxation gap precisely in a positive-rate region.

For all even \(n\ge64\),
\[
\log d_n\ge3n/4.
\tag{B39}
\]
One proof uses \(d_n\ge2^n/(n+1)^2\) and \(\log(n+1)\le n/8\) for \(n\ge64\). At \(64\), \(65<2^8\); the difference \(n/8-\log(n+1)\) is increasing thereafter since \(\ln2>1/2\). An alternative exact-integer Catalan induction is checked in the certificate.

For \(0<p\le1/128\),
\[
h_4(p)\le p\log(3e/p)<11/128.
\tag{B40}
\]
To see the first inequality, use \(-(1-p)\ln(1-p)\le p\). The function \(p\ln(3e/p)\) increases for \(p<3\). At \(p=1/128\), \(e<3\) and \(9\cdot128=1152<2^{11}\) give the strict second bound. Thus
\[
\boxed{
a_n(p)>\frac{37}{64}n,
\qquad
U(K_{n,p})-a_n(p)>\frac{37}{64}n>\frac n2,
\quad n\ge64\ {\rm even},\ 0<p\le1/128.
}
\tag{B41}
\]
In particular, this holds uniformly on the compact interval \([1/256,1/128]\). The comparison involves the actual complete singlet channel, all its physical Pauli weights and multiplicities, and its true maximum. The obstacle is not caused by a low-score trial state, a wrong auxiliary capacity, or one special numerical noise point.

The theorem rules out using the particular \(U\) as an asymptotically tight converse. It does not rule out a variational proof with coupled Bob/environment references, an input-dependent certificate whose validity is checked uniformly, or a trace inequality retaining the original signed structure.

## B7. The exact signed correlation that still has to be paid

For any two channels and any joint input, expanding the three entropies gives
\[
\boxed{
t_{K_1\otimes K_2}(\tau)-t_{K_1}(\tau_1)-t_{K_2}(\tau_2)
=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2).
}
\tag{B42}
\]
The input mutual information is not a free classical label. The environment mutual information retains all true quantum correlations.

For shell flags, independence and input-independence of their law imply
\[
I(B_1Z_1:B_2Z_2)
=\sum_{k,l}q_kq_l I(B_1:B_2)_{k,l},
\tag{B43}
\]
and the same for the block-diagonal complementary outputs. For example, \(Z_1\) is independent of \(B_2Z_2\), and the \(Z_2\) distribution is unchanged even conditionally on \(B_1Z_1\); conditional mutual-information chain rules then yield (B43). This does not assert that Bob or the environment independently carry all input correlations.

If explicit local reoptimizations give gains \(g_i=t_{K_i}(\sigma_i)-t_{K_i}(\tau_i)\), then the finite comparison is exactly (B42) minus \(g_1+g_2\). This is a useful bookkeeping identity, not a proved small upper bound.

C has a stronger universal finite-list construction. Let \(|\sqrt\tau\rangle\rangle\) be the canonical purification on \(A_1A_2R_1R_2\), split between \(A_1R_1\) and \(A_2R_2\). Choose explicit finite pure ensembles of its two local marginals, pass \(A_i\) through \(K_i\), and select the best actual local input from each list. If \(J_i\) is the proof-only ensemble label, define
\[
c_i=I(J_i:R_i|B_i),\quad h_i=I(J_i:R_i),\quad
\Lambda=I(R_1B_1:R_2B_2)-I(B_1:B_2).
\tag{B44}
\]
Each list component is purified by its actual \(R_i\). Conditional-entropy expansion gives its average score as
\[
-2S(R_i|B_i)-S(R_i)+2c_i+h_i.
\tag{B45}
\]
The two best members dominate these averages. Subtract (B45) from the joint score and use
\(-S(R_1R_2|B_1B_2)+S(R_1|B_1)+S(R_2|B_2)=\Lambda\). This proves
\[
\boxed{t_{12}(\tau)-u
\le2\Lambda+I(R_1:R_2)-2(c_1+c_2)-h_1-h_2.}
\tag{B46}
\]
Here \(I(R_1:R_2)=I(A_1:A_2)_\tau\), since the reference state is \(\tau^T\). The canonical purification exists universally. What remains open is an effective upper bound on its signed residual for the relevant original maximizers, using a specified explicit ensemble family. Optimizing over all decompositions merely to reproduce the unknown local optimum would not establish a new mechanism.

The quantity \(S(A_1R_1)\) of this canonical purification is reflected entropy. That identification is exact, but no holographic assumption, small reflected-entropy gap, Markov property, or tensor-network typicality is available for arbitrary code inputs here.

## B8. Entropy audit of A's one-error singlet channel

A proves the actual representation identity for \(k=1\): the environment is a spin-one maximally mixed carrier tensored with a site channel \(e\), whose matrix entries obey \(e_{ij}=e_{ji}\) as linear functionals, completely with reference systems. Therefore \(T\circ e=e\), where \(T\) is transpose, and the complementary channel is PPT.

The entropy consequence is elementary and does not assume degradability. For a PPT state \(\rho_{RE}\), the reduction criterion gives
\[
\rho_{RE}\preceq I_R\otimes\rho_E.
\tag{B47}
\]
Indeed the reduction map \(\mathcal R(X)=\operatorname{Tr}(X)I-X\) satisfies that \(\mathcal R\circ T\) is CP: its Choi matrix is \(I-F\succeq0\). Apply this CP map after the positive partial transpose of \(\rho\). Operator monotonicity of logarithm in (B47) gives
\[
\operatorname{Tr}\rho[\log\rho-\log(I_R\otimes\rho_E)]\le0,
\quad S(R|E)\ge0.
\tag{B48}
\]
Singular supports follow by a positive regularization and a limit. For a pure Stinespring extension, \(I_c(R\rangle B)=S(R|E)\), so
\[
I_c(\tau,\mathcal C_{n,1})\ge0
\quad\text{for every input.}
\tag{B49}
\]

Let \(\delta(\tau)=I(R:E)\) be the channel mutual information of this complement. It is concave in the input. One direct proof is to purify an ensemble average as \(\sum_x\sqrt{p_x}|x\rangle_X|x\rangle_Y|\psi_x\rangle_{R_0A}\). Dephasing \(X\) and dropping \(Y\) is a processing of its purifying reference, after which \(I(XR_0:E)=I(X:E)+\sum_xp_xI(R_0:E)_x\ge\sum_xp_xI(R_0:E)_x\). Reference data processing proves concavity. Permutation covariance and irreducibility on \(A_n\) then give \(\delta(\tau)\le\delta(\Omega_n)\).

A's exact multiplicity calculation yields
\[
\delta(\Omega_n)=\log\frac{(n-1)(n+4)}{3n}.
\tag{B50}
\]
This follows from \(m_{n,1}/d_n=3n/(n+4)\), \(S(E_{\Omega})=\log[3(n-1)]\), and \(S(B_{\Omega})=\log[3m_{n,1}]\). Therefore the fixed local witness \(\Omega_n\) gives an all-input two-block comparison
\[
\boxed{t_{\mathcal C_{n,1}^{\otimes2}}(\tau)
\le2t_{\mathcal C_{n,1}}(\Omega_n)
+4\log\frac{(n-1)(n+4)}{3n}.}
\tag{B51}
\]
Proof: the joint score is at most \(S(\tau)\le2\log d_n\), whereas each local witness has score \(\log d_n-2\delta(\Omega_n)\). This is a nontrivial genuine all-block-length comparison with \(O(\log n)\) residual, but it applies to exactly one physical error per block. At fixed positive \(p\), the typical weight is \(k\simeq np\), so (B51) does not close (F).

## B9. What exact nearoptimality gives without an inf--sup swap

There is a useful exact finite identity at an original maximum. It also identifies why stationary equations alone have not bounded C's residual.

Let \(T=K_{n,p}^{\otimes2}\), let \(\tau_*\) be an exact original maximum, and put \(P=\operatorname{supp}\tau_*\). The state \(\tau_*\) is positive on \(P\). For any \(\sigma\) supported in \(P\), its two channel outputs are supported in those of \(\tau_*\): indeed \(\sigma\preceq c\tau_*\) for a finite \(c\), and positivity preserves this inequality. Thus all relative entropies below are finite on the relevant supports.

For \(\Delta=\sigma-\tau_*\), write \(B_*=T(\tau_*)\), \(E_*=T^c(\tau_*)\), \(B_\sigma=T(\sigma)\), and \(E_\sigma=T^c(\sigma)\). Entropy's exact Bregman identity is
\[
S(\rho')-S(\rho)
=-\operatorname{Tr}(\rho'-\rho)\log\rho-D(\rho'\Vert\rho).
\tag{B52}
\]
Apply it to each of the three entropies in \(t=2S(B)-2S(E)-S(A)\). It gives
\[
t_T(\sigma)-t_T(\tau_*)
=\ell_{\tau_*}(\Delta)-2D(B_\sigma\Vert B_*)
+2D(E_\sigma\Vert E_*)+D(\sigma\Vert\tau_*),
\tag{B53}
\]
where the full, true-complement derivative is
\[
\ell_{\tau_*}(\Delta)
=-2\operatorname{Tr}T(\Delta)\log B_*
+2\operatorname{Tr}T^c(\Delta)\log E_*
+\operatorname{Tr}\Delta\log\tau_*.
\tag{B54}
\]
The maximum is an interior point of the state space on \(P\). Both signs of every traceless Hermitian direction on \(P\) are feasible for a sufficiently small step, so \(\ell_{\tau_*}(\Delta)=0\). Consequently
\[
\boxed{
t_T(\tau_*)-t_T(\sigma)
=2D(B_\sigma\Vert B_*)-2D(E_\sigma\Vert E_*)
-D(\sigma\Vert\tau_*)\ge0.
}
\tag{B55}
\]
This retains Umegaki relative entropy and its actual environment. Global maximality proves the nonnegative sign, while the desired comparison needs a small *upper* bound on this same signed defect for a specified lawful product witness \(\sigma=\sigma_1\otimes\sigma_2\).

If such a product witness lies in \(P\), the flagged comparison follows with
\[
t_{\overline K^{\otimes2}}(\tau_*)
-t_{\overline K}(\sigma_1)-t_{\overline K}(\sigma_2)
\le 2D(B_\sigma\Vert B_*)-2D(E_\sigma\Vert E_*)
-D(\sigma\Vert\tau_*)+4H(q).
\tag{B56}
\]
This uses (B4) and (B6), and product additivity of the local scores. C's universal candidate products need not be supported in \(P\). Therefore (B55)--(B56) cannot be imposed on arbitrary members of that list. Rank-deficient maxima cannot be made full rank without paying an explicit score and derivative regularization cost.

The exact defect can also be kept in its finite BKM form. Define
\[
\mathcal T_\rho(X)=\int_0^\infty
(\rho+uI)^{-1}X(\rho+uI)^{-1}\,du,\qquad
\rho_s=(1-s)\tau_*+s\sigma.
\]
Twice differentiating \(\operatorname{Tr}\rho_s\log_2\rho_s\), or integrating its first derivative, gives
\[
D(\sigma\Vert\tau_*)
=\frac1{\ln2}\int_0^1(1-s)
\operatorname{Tr}\Delta\,\mathcal T_{\rho_s}(\Delta)\,ds.
\tag{B57}
\]
The formula extends to a singular endpoint \(\sigma\) by continuity from \(s<1\). Applying it also to the two channel outputs rewrites the right side of (B55) as
\[
\frac1{\ln2}\int_0^1(1-s)\left[
2\operatorname{Tr}\Delta_B\mathcal T_{B_s}(\Delta_B)
-2\operatorname{Tr}\Delta_E\mathcal T_{E_s}(\Delta_E)
-\operatorname{Tr}\Delta\mathcal T_{\rho_s}(\Delta)
\right]ds.
\tag{B58}
\]
No noncommutative defect has been omitted. The integral is nonnegative at an exact global maximum, but its integrand is not asserted to be nonnegative along the whole path, and neither stationarity nor BKM positivity supplies the needed small upper bound.

Equations (B55)--(B58) are a finite certificate interface, not a solution obtained by renaming an optimized gap. To use it one still needs an explicit product witness of controlled support and a new physical inequality that upper-bounds the signed true-channel defect. Alternatively C's universally valid list identity (B46) avoids the support restriction, but still requires a physical upper bound on its actual signed residual. A shell point with the growing absolute deficit in (B15) does not inherit the exact derivative condition (B54).

## B10. Exact boundary of the progress

The positive results are the paid all-input shell reductions, a uniform normalized parameter modulus, the universal explicit-list entropy interface, and genuine small-shell singlet comparisons. The two new negative results are the extensive one-Bob-state dual gap and the direct antidegradable-anchor excess-loss obstruction.

No inequality of the required effectively summable scale has been proved for the signed universal residual (B46), or for a fixed-density central shell at original maximum inputs. The original full-singlet constraints, full reference, and actual weighted quantum errors remain essential in that missing finite comparison. Internal agreement between A/B/C/D is not a replacement for its proof.


\clearpage

# C：共同局部输入、可计算纯化列表与真正剩余的量子相关

**结论边界。** 本分支证明了两个全块长工具：固定重量层的有限候选可在显式次线性代价下合成为同一个局部输入；任意联合混态都能通过规范纯化产生有限的合法局部混态列表，并有保留完整参考的精确得分比较。后者不要求旧的“小纯核心加独立数据”正规形，但其有符号余项在所有相关最大点上的有效上界仍未证明。因此最终 tight rate、全部最大点补偿和真实物理 fusion 尾保持开放。以下不主张文献优先权。

先检索的一手文献及假设核查见 LITERATURE.md。固定标签、条件熵链式法则、规范纯化和纯态 ensemble 都是已有工具；下面给出适用于本题的自含构造和全部常数，不以未经核验的类比替代推导。

## C1. 记号与旗标恒等式的独立核查

所有对数为二底。局部物理长度为偶数 \(n\)，输入是完整 \(A_n=M_{n,0}\)，维数 \(d=d_n\)。两块输入始终是 \(A_n\otimes A_n\)。记
\[
f_k(\sigma)=t_{\mathcal C_{n,k}}(\sigma),\qquad
\overline f_p(\sigma)=\sum_kq_k(p)f_k(\sigma),\qquad
q_k=\binom nkp^k(1-p)^{n-k}.
\tag{C1}
\]
\(\mathcal C_{n,k}\) 是全部重量 \(k\) 的 Pauli 错误的均匀通道，保留完整物理嵌入。对任意信道 \(L\)，以输入的完整纯化 \(R\) 定义
\[
t_L(\sigma)=-2S(R|B)-S(\sigma).
\tag{C2}
\]

给 Bob 重量标签的辅助通道为
\[
\overline K_{n,p}(X)=\sum_kq_k\mathcal C_{n,k}(X)\otimes|k\rangle\langle k|_Z.
\]
忘掉 \(Z\) 得原始 \(K_{n,p}\)。条件熵链式法则给
\[
t_{\overline K}(\sigma)-t_K(\sigma)=2I(R:Z|B).
\tag{C3}
\]
强次可加性给非负性；因 \(Z\) 经典，\(S(Z|RB)\ge0\)、\(S(Z|B)\le H(Z)\)，故
\[
0\le t_{\overline K}(\sigma)-t_K(\sigma)\le2H(q)\le2\log(n+1).
\tag{C4}
\]
又因 \(\rho_{RBZ}\) 对 \(Z\) 直和，\(S(BZ)\) 与 \(S(RBZ)\) 的 \(H(q)\) 抵消：
\[
t_{\overline K}(\sigma)=\sum_kq_k f_k(\sigma)=\overline f_p(\sigma).
\tag{C5}
\]
两个标签 \(Z_1Z_2\) 对所有联合输入的分布为 \(q\otimes q\)，因为每个重量 instrument 的效果算子是 \(q_k I\)。所以联合增益属于 \([0,4H(q)]\)。若 \(\overline a_n,\overline b_n^{(2)}\) 是辅助通道的局部及联合最优值，则
\[
0\le\overline a_n-a_n\le2H(q),\qquad
0\le\overline b_n^{(2)}-b_n^{(2)}\le4H(q),
\]
从而
\[
|\overline{\mathcal G}_n-\mathcal G_n|\le4H(q).
\tag{C6}
\]
辅助旗标仅用于比较，未被作为原单向协议的免费资源。

## C2. 固定重量之间的全参考比较

本节与 D 分支独立得到相同构造。它对任意物理输入等距嵌入成立，并未使用 singlet 特性；它解决重量改变的技术成本，不能单独充当 singlet converse。

先给一般有限耦合。设 \(P,Q\) 是两个 Pauli 错误分布的一个耦合，\(D=QP^\dagger\) 取去掉全局相位的 Pauli 标签。对任意输入和其完整参考，以及任意不受这次错误影响的 Bob 辅助系统 \(Y\)，定义
\[
\theta^{(0)}_{RBYD}
=\sum_{P,Q}\pi(P,Q)
(I_R\otimes P_B\otimes I_Y)\psi_{RBY}
(I_R\otimes P_B^\dagger\otimes I_Y)\otimes|D\rangle\langle D|,
\tag{C7}
\]
其中 \(\psi_{RBY}\) 是已经过物理等距嵌入的输入／参考状态，每项为酉共轭。令 \(\theta^{(1)}\) 将 \(P\) 换为 \(Q\)。在 \(D\) 上受控施加 \(D_B\)，恰把 \(\theta^{(0)}\) 变成 \(\theta^{(1)}\)。因此保留标签时两态的 \(-S(R|BYD)\) 相同。去标签每次的损失为 \(I(R:D|BY)\in[0,H(D)]\)，所以
\[
|t_Q(\tau)-t_P(\tau)|\le2H(D).
\tag{C8}
\]
这一证明不要求没有参考，也不要求 \(Y\) 与输入独立。

对 \(0\le k\le\ell\le n\)，令 \(r=\ell-k\)。先均匀选重量 \(k\) 的 \(P\)，再在其未占用位置中均匀选 \(r\) 个新位置及每个位置的三个非单位 Pauli，令新增错误为 \(D\)、\(Q=DP\)。对每个固定 \(Q\)，有 \(\binom\ell k\) 个前驱；对每个固定 \(D\)，有 \(\binom{n-r}k3^k\) 个前驱。由
\[
\binom nk3^k\binom{n-k}r3^r
=\binom n\ell3^\ell\binom\ell k
=\binom nr3^r\binom{n-r}k3^k,
\tag{C9}
\]
\(Q\) 在重量 \(\ell\) 层均匀，\(D\) 在重量 \(r\) 层均匀。逆耦合处理 \(k>\ell\)。记
\[
\mathsf d_n(r)=2\log\left[\binom nr3^r\right],\qquad\mathsf d_n(0)=0.
\]
式（C8）给出
\[
\boxed{|f_k(\sigma)-f_\ell(\sigma)|
\le\mathsf d_n(|k-\ell|)}.
\tag{C10}
\]
尤其相邻重量差至多 \(2\log(3n)\)，且任意 \(r\) 都有
\[
\mathsf d_n(r)\le2r\log(3n).
\tag{C11}
\]
对联合输入，逐块使用保留任意 \(Y\) 的版本，得到
\[
|t_{\mathcal C_{n,k}\otimes\mathcal C_{n,\ell}}(\tau)
-t_{\mathcal C_{n,c}\otimes\mathcal C_{n,c}}(\tau)|
\le\mathsf d_n(|k-c|)+\mathsf d_n(|\ell-c|).
\tag{C12}
\]

取明确可计算的整数 \(c\in[0,n]\)，使 \(|c-np|\le1\)：先将 \(np\) 以有理区间逼近至误差至多 \(1/4\)，再对该有理近似取最近整数即可，不判定 \(np\) 是否恰为半整数。定义明确有限和
\[
\eta_n(p)=\sum_kq_k(p)\mathsf d_n(|k-c|).
\tag{C13}
\]
于是对全部输入一致有
\[
|\overline f_p(\sigma)-f_c(\sigma)|\le\eta_n(p),
\quad
|t_{\overline K^{\otimes2}}(\tau)-t_{\mathcal C_{n,c}^{\otimes2}}(\tau)|
\le2\eta_n(p).
\tag{C14}
\]
二项分布的方差和 Cauchy--Schwarz 给
\[
\mathbb E|K-c|\le\sqrt{np(1-p)}+1,
\quad
\eta_n(p)\le2\log(3n)\left[\sqrt{np(1-p)}+1\right].
\tag{C15}
\]
这对一般 \(p\) 成立，不依赖数值采样。

## C3. 真正可构造的共同候选：不调用未知最优编码

给定每层一个明确候选 \(\sigma_k\)，或更一般的有限候选列表。选择 \(j_*\) 使 \(f_c(\sigma_{j_*})\) 距该有限列表的最大值至多 \(\zeta\)。由（C10），
\[
\sum_kq_k f_k(\sigma_k)
\le\sum_kq_k f_c(\sigma_k)+\eta_n
\le f_c(\sigma_{j_*})+\eta_n+\zeta
\le\overline f_p(\sigma_{j_*})+2\eta_n+\zeta.
\]
因此
\[
\boxed{
\overline f_p(\sigma_{j_*})
\ge\sum_kq_k f_k(\sigma_k)-2\eta_n-\zeta.
}
\tag{C16}
\]
也可直接按 \(\overline f_p\) 从同一有限列表选较好者，得到不弱于此界的结果。这是具体有限选择，不是调用 \(a_n\) 或任何未知全局优化器。

若仅作数学推论，令 \(a_{n,k}=\max_\sigma f_k(\sigma)\)，取各层达到最大值的输入再用上述界，得到
\[
0\le\sum_kq_k a_{n,k}-\max_\sigma\overline f_p(\sigma)\le2\eta_n.
\tag{C17}
\]
（C17）是优化值比较，不宣称已给出那些最大点；可实际使用的构造是（C16）中明确提供的列表。

### C3.1 将逐重量的两块比较合成为同一对局部输入

假设对给定联合输入 \(\tau\) 和每个 \((k,\ell)\)，已有明确局部候选 \(\sigma_1^{k\ell},\sigma_2^{k\ell}\) 和已证余项，使
\[
t_{\mathcal C_{n,k}\otimes\mathcal C_{n,\ell}}(\tau)
\le f_k(\sigma_1^{k\ell})+f_\ell(\sigma_2^{k\ell})+r_{k\ell}(\tau).
\tag{C18}
\]
按 \(q_kq_\ell\) 平均并用（C10），右侧候选得分至多
\[
\max_{k,\ell}\left[f_c(\sigma_1^{k\ell})+f_c(\sigma_2^{k\ell})\right]
+2\eta_n+\sum_{k,\ell}q_kq_\ell r_{k\ell}.
\]
从该有限 pair 列表按中心层总分选 \(\zeta\) 近最优 pair，两个候选在实际加权总分下至多再损失 \(2\eta_n\)。故存在显式有限选择的一对共同局部输入，满足
\[
\boxed{
t_{\overline K^{\otimes2}}(\tau)
\le\overline f_p(\sigma_1)+\overline f_p(\sigma_2)
+\sum_{k,\ell}q_kq_\ell r_{k\ell}(\tau)+4\eta_n+\zeta.
}
\tag{C19}
\]
允许两侧从各自的候选并集中独立选取，只会改善结果。只在典型重量对上证明（C18）也可：其余分支用两个纯输入及 \(t_{12}\le2\log d\) 的平凡余项，另支付 \(2\log d\) 乘异常概率。

这实际补齐了共同输入选择的一段缺口，但没有证明任何可用的全覆盖 \(r_{k\ell}\)。低熵旗标本身不足以得到（C17）；近层的 Pauli 耦合是不可省略的结构。

## C4. 任意混态的规范纯化有限局部列表

现在不要求输入具有小量子核心、低 Schmidt 秩或近似 CQ 结构。取任意 \(\tau\in\mathcal D(A_1\otimes A_2)\)，\(\dim A_i=d\)。令 \(R_i\) 是 \(A_i\) 的固定基副本，定义规范纯化
\[
|\Psi\rangle_{A_1A_2R_1R_2}
=|\sqrt\tau\rangle\!\rangle
=\sum_{a_1,a_2,r_1,r_2}
(\sqrt\tau)_{a_1a_2,r_1r_2}
|a_1a_2\rangle|r_1r_2\rangle.
\tag{C20}
\]
直接偏迹给 \(\Psi_{A_1A_2}=\tau\)、\(\Psi_{R_1R_2}=\tau^T\)，所以 \(R_1R_2\) 是完整参考，并且
\[
I(R_1:R_2)_\Psi=I(A_1:A_2)_\tau.
\tag{C21}
\]

记 \(\omega_i=\Psi_{R_iA_i}\)，维数 \(D_i=d^2\)。固定有限的显式酉矩阵注册表 \(\mathcal U_i\)，至少含 \(I\) 及 \(D_i\) 维 Fourier 矩阵。也可以加入已明确给出的因子化编码基，但不优化于全部酉群。对每个 \(U\in\mathcal U_i\) 和每个基向量，令
\[
v_{ij}^{U}=\sqrt{\omega_i}U|e_j\rangle,
\quad w_{ij}^{U}=\langle v_{ij}^{U}|v_{ij}^{U}\rangle,
\quad \alpha_{ij}^{U}=v_{ij}^{U}/\sqrt{w_{ij}^{U}}
\quad(w_{ij}^{U}>0).
\tag{C22}
\]
由 \(UU^\dagger=I\)，
\[
\sum_j|v_{ij}^{U}\rangle\langle v_{ij}^{U}|=\omega_i,
\quad\sum_jw_{ij}^{U}=1.
\tag{C23}
\]
因此这是已知局部 canonical marginal 的一个纯态 ensemble。每个
\[
\xi_{ij}^{U}=\operatorname{Tr}_{R_i}|\alpha_{ij}^{U}\rangle\langle\alpha_{ij}^{U}|
\tag{C24}
\]
都是原来的 \(A_n\) 上可实际制备的局部混态，\(R_i\) 为它的完整纯化。该构造只用有限矩阵平方根、固定基和偏迹，没有特征向量选择、远程测量后选择、免费传送标签或未知局部最优值。

在形式上也可先作 \(\sqrt\tau\) 的算子 Schmidt 分解，从 Schmidt 向量产生同类列表。但固定基平方根列构造避免了简并特征空间的选择与精确零判定问题；精确可计算实现见 C6。

## C5. 保留完整参考的普适局部比较

本节的 \(L_i\) 可取实际 \(K_{n,p}\)、固定重量 \(\mathcal C_{n,k}\)，或含重量旗标的 \(\overline K_{n,p}\)。将 \(A_1A_2\) 送入 \(L_1\otimes L_2\)，\(R_1R_2\) 保持不动，得到 \(\Omega_{R_1B_1R_2B_2}\)。选定每侧一个注册表基 \(U_i\)。定义 ensemble 输出状态及数学标签 \(J_i\)，并记
\[
c_i=I(J_i:R_i|B_i)\ge0,
\qquad h_i=I(J_i:R_i)\ge0,
\tag{C25}
\]
\[
\Lambda=I(R_1B_1:R_2B_2)_\Omega-I(B_1:B_2)_\Omega\ge0.
\tag{C26}
\]
平均 \(R_iB_i\) 状态正是 \(\Omega_{R_iB_i}\)。定义平均局部得分
\[
v_i=\sum_jw_{ij}^{U_i}t_{L_i}(\xi_{ij}^{U_i}).
\]
因为 \(R_i\) 纯化每个完整局部输入，条件熵与 Holevo 展开给精确式
\[
\begin{aligned}
v_i
&=-2\sum_jw_{ij}S(R_i|B_i)_j-\sum_jw_{ij}S(R_i)_j\\
&=-2S(R_i|B_i)_\Omega-S(R_i)_\Psi+2c_i+h_i.
\end{aligned}
\tag{C27}
\]
另一方面，原联合输入的完整参考为 \(R_1R_2\)，所以
\[
t_{L_1\otimes L_2}(\tau)
=-2S(R_1R_2|B_1B_2)-S(R_1R_2).
\tag{C28}
\]
四个条件熵的展开为
\[
-S(R_1R_2|B_1B_2)+S(R_1|B_1)+S(R_2|B_2)=\Lambda,
\]
而 \(-S(R_1R_2)+S(R_1)+S(R_2)=I(R_1:R_2)\)。因此
\[
\boxed{
t_{L_1\otimes L_2}(\tau)-v_1-v_2
=2\Lambda+I(A_1:A_2)_\tau-2(c_1+c_2)-h_1-h_2.
}
\tag{C29}
\]

从有限列表并集中每侧选较好输入，且将一个固定纯态加入列表。为避免把“选择收益”藏在口头表述中，精确定义
\[
u_i=\max\left\{0,\max_{U\in\mathcal U_i,\,j:w_{ij}^U>0}
t_{L_i}(\xi_{ij}^U)\right\},\qquad
u=u_1+u_2,\qquad
\beta_i^{U_i}=u_i-v_i^{U_i}\ge0.
\tag{C29a}
\]
每个固定纯输入的得分确为零：其参考可取一维，故 \(I_c=S(\sigma)=0\)。不计 C6 的显式选择精度时，\(u\ge v_1+v_2\)。故
\[
\boxed{
t_{L_1\otimes L_2}(\tau)-u
\le\Phi_{U_1,U_2}(\tau)
:=2\Lambda+I(A_1:A_2)_\tau-2(c_1+c_2)-h_1-h_2.
}
\tag{C30}
\]
更精确的、对每个固定 \((U_1,U_2)\) 都成立的恒等式为
\[
\boxed{
t_{L_1\otimes L_2}(\tau)-u_1-u_2
=\Phi_{U_1,U_2}(\tau)-\beta_1^{U_1}-\beta_2^{U_2}.
}
\tag{C30a}
\]
注册表有限，全部量都由给定 \(\tau\) 和实际信道有限计算；减掉 \(\beta_i\) 后（C30a）的值不依赖所用 ensemble。不能只控制平均得分 \(v_i\) 而忽略可能很大的 \(\beta_i\)。这里不存在未付费的混态核心参考：整个 \(R_1R_2\) 一直保留。\(I(A_1:A_2)\) 与 \(h_i\) 是旧的独立数据纯化模型没有的项，不能删掉。

**全覆盖的准确含义。** （C22）-（C30）对每个联合混态都成立，因此“如何找到一个合法表示和局部候选列表”的覆盖问题已解决。并未证明这些有限列表在所有最大点上足够好；所需结论依然是实际通道对 \(\Phi\) 与有限选择增益的有效控制。

### C5.1 可计算的 reflected-entropy 类上界

记
\[
S_{\rm ref}(\tau)=S(R_1A_1)_\Psi=S(R_2A_2)_\Psi.
\tag{C31}
\]
这是规范纯化的 reflected entropy，也等于 \(\sqrt\tau\) 的算子 Schmidt 概率分布熵；此处仅用其有限维定义，不导入任何 holographic 性质。

局部数据处理和 \(\Psi\) 的纯性给
\[
I(R_1B_1:R_2B_2)_\Omega
\le I(R_1A_1:R_2A_2)_\Psi=2S_{\rm ref}(\tau).
\tag{C32}
\]
又因 \(S(A_2)_\Psi=S(R_2)_\Psi\)，
\[
I(R_1A_1:A_2)_\Psi
=S(R_1A_1)+S(A_2)-S(R_2)=S_{\rm ref}(\tau).
\]
再丢弃 \(R_1\)，得到
\[
I(A_1:A_2)_\tau\le S_{\rm ref}(\tau).
\tag{C33}
\]
舍去（C30）中非正项，证明
\[
\boxed{
t_{L_1\otimes L_2}(\tau)
\le u+4S_{\rm ref}(\tau)+I(A_1:A_2)_\tau
\le u+5S_{\rm ref}(\tau).
}
\tag{C34}
\]
因此原最大点若能以显式成本归入 \(S_{\rm ref}=O(\log n)\) 的类，就有有效次线性补偿；该覆盖前提**未证**。此类允许一般满秩纠缠输入，和旧的小纯核心类不是同一个限制。大纯纠缠旁观因子的 \(S_{\rm ref}\) 可以很大，必须保留（C30）的负项及实际选择收益，而非把（C34）当成必要的结构条件。

上述“允许满秩纠缠输入”可以由一个明确族核查，不能解释为最大点的结构定理。取
\[
\tau_\varepsilon=(1-\varepsilon)I/d^2+\varepsilon|\Phi_d\rangle\langle\Phi_d|,
\qquad |\Phi_d\rangle=d^{-1/2}\sum_j|jj\rangle.
\tag{C34a}
\]
当 \(0<\varepsilon<1\) 时满秩；其偏转置在反对称子空间的特征值为
\([1-(d+1)\varepsilon]/d^2\)，因此 \(\varepsilon>1/(d+1)\) 时纠缠。令 \(\lambda_+=\varepsilon+(1-\varepsilon)/d^2\)、\(\lambda_-=(1-\varepsilon)/d^2\)。它的规范纯化与乘积实验室向量 \(|I/d\rangle\!\rangle\) 的重叠是
\[
a=d^{-1}\left[\sqrt{\lambda_+}+(d^2-1)\sqrt{\lambda_-}\right]
\ge(1-d^{-2})\sqrt{1-\varepsilon},
\quad
\delta:=\sqrt{1-a^2}\le\sqrt{\varepsilon+2d^{-2}}.
\tag{C34b}
\]
纯态的半迹范数距离等于 \(\delta\)，偏迹只会缩小它。故 \(\omega_i\) 距一个纯态至多 \(\delta\)，其最大特征值至少 \(1-\delta\)。若 \(\delta\le1-d^{-2}\)，将剩余特征值均匀分配使熵最大，得到
\[
S_{\rm ref}(\tau_\varepsilon)
\le h_2(\delta)+\delta\log(d^2-1).
\tag{C34c}
\]
在本题 \(d=d_n\) 指数增长时，选 \(\varepsilon=n^{-4}\)，则对所有充分大的偶数 \(n\) 同时有纠缠和 \(S_{\rm ref}=O(n^{-1})\)。这是全秩类的存在例，不支持把未知最大点归入该类。

## C6. 严格可计算的有限选择，不判定零特征值

固定每侧一个注册表基，令列数为 \(D=d^2\)，目标遗漏质量为 \(0<\epsilon<1\)。计算每个 \(w_j\) 的有理近似 \(\widehat w_j\)，误差小于 \(\epsilon/(4D)\)。保留所有满足
\[
\widehat w_j>\epsilon/(2D)
\tag{C35}
\]
的列。每个保留列的真实重量大于 \(\epsilon/(4D)\)，可计算其规范化；每个遗漏列重量至多 \(3\epsilon/(4D)\)，故遗漏总质量 \(s<\epsilon\)。这里没有测试 \(w_j=0\)。

所有局部得分满足 \(t_L(\xi)\le S(\xi)\le\log d\)。令 \(u_i\ge0\) 为保留列表与固定纯态中的最大得分。则
\[
v_i=\sum_{\rm kept}w_jt_j+\sum_{\rm omitted}w_jt_j
\le(1-s)u_i+s\log d\le u_i+\epsilon\log d.
\tag{C36}
\]
若再以有限有理区间选择一个距最大值至多 \(\zeta_i\) 的候选，最终精确余项仅增加
\[
\epsilon_1\log d+\epsilon_2\log d+\zeta_1+\zeta_2
\le n(\epsilon_1+\epsilon_2)+\zeta_1+\zeta_2.
\tag{C37}
\]
同样的保留步骤对注册表中的每个基执行；并集最优值不低于每个单列表，因此（C30）与（C34）均保留此显式误差。取 \(\epsilon_i,\zeta_i\) 为合适的已知逆幂即可接入继承技术误差预算。复杂度可能指数大，本节没有效率声明。

过滤后的选择收益也可完全保留。对匹配的一对 ensemble \(U_i\)，分别记遗漏质量 \(s_i\)、保留部分均分 \(v_{{\rm kept},i}\)、遗漏部分均分 \(v_{{\rm omit},i}\)，并以 \(\widetilde u_i\ge0\) 表示过滤列表并集的精确最佳分。则
\[
B_i^{U_i}=(1-s_i)\widetilde u_i-v_{{\rm kept},i}\ge0,
\quad
t_{12}-\widetilde u_1-\widetilde u_2
=\Phi_{U_1,U_2}-B_1^{U_1}-B_2^{U_2}
+\sum_i(v_{{\rm omit},i}-s_i\widetilde u_i).
\tag{C37a}
\]
最后两项分别至多 \(\epsilon_i\log d\)，再支付有理近似选优的 \(\zeta_1+\zeta_2\)。所有 \(\Phi\)、\(B_i\) 必须使用同一匹配的 \(U_1,U_2\)；不允许独立最小化 \(\Phi\) 后再从不相关基中最大化收益。

## C7. 反事实检验：为何必须固定并审查实际列表

### C7.1 乘积混态与纯联合态

若 \(\tau=\tau_1\otimes\tau_2\)，则规范纯化在两实验室间也是乘积，\(\omega_i\) 是纯态。所有非零平方根列都产生同一输入 \(\tau_i\)，得分精确相加；（C30）的余项为零。

若 \(\tau\) 为纯联合态，其联合得分为零，固定纯态基线已经支付。对计算基平方根列，\(\omega_i=\tau_i^T\otimes\tau_i\)，每列在 \(R_i:A_i\) 间为乘积，所以候选输入也是纯态，平均得分为零；（C29）的全部参考相关项恰好抵消。由此可见原输入的纠缠熵本身不是要支付的得分。

对已给出“纯核心加独立数据”的局部编码模型，可以将相应局部因子基加入有限注册表。规范纯化的平方根在纯核心的输入／反射参考与数据纯化之间分解；其列给出纯核心分量加原数据混态。原信道还在核心／数据上分解时，每个此类候选与数据具有相同得分，恢复 Round13 的零余项纯旁观因子比较。不知道该因子化时，不声称固定计算基自动找到它。

### C7.2 谱列表可线性失败；Fourier 列修复一个实际高秩族

取任意 \(d\) 个逻辑正交基，令
\[
\tau=\sum_{j=1}^d p_j|jj\rangle\langle jj|,\qquad p_j>0.
\tag{C38}
\]
规范局部 marginal 为 \(\omega_i=\sum_jp_j|jj\rangle\langle jj|\)。若只用其谱 ensemble，所有候选为纯 \(|j\rangle\)，得分全为零。若 \(p_j\) 互异，这不是简并基选择造成的。

而 \(D=d^2\) 维固定 Fourier 基每列在计算基上模长均为 \(D^{-1/2}\)。故（C22）的所有列重量为 \(1/D\)，规范化向量形如
\[
|\alpha_a\rangle=\sum_j\sqrt{p_j}e^{i\theta_{aj}}|j\rangle_{R_i}|j\rangle_{A_i}.
\]
每个对应的合法局部输入都是
\[
\xi_{ia}=\sum_jp_j|j\rangle\langle j|.
\tag{C39}
\]
所以 Fourier 列从同一规范 marginal 给出真正混态编码，谱列表给不出。这是选择构造的差别，不是免费保留标签。

这一失败可发生在实际完整 singlet 的指数秩族上。令
\[
p_j=\frac{d+j}{(3d^2+d)/2},\quad 1\le j\le d=d_n.
\]
最大概率小于 \(2/d\)，故 \(H(p)>\log d-1\)。对总物理长度 \(2n\) 的随机 Pauli 通道，环境对角分布的熵为 \(2n h_4(p_{\rm noise})\)，其中
\[
h_4(p)=h_2(p)+p\log3.
\]
环境熵至多该对角熵；Bob 是随机酉混合，\(S(B)\ge S(\tau)\)。因此
\[
t_{12}(\tau)\ge H(p_j)-4n h_4(p_{\rm noise}).
\tag{C40}
\]
这里小噪声区间也可直接作解析核查：\(-(1-p)\log(1-p)\le p\log e\)，故
\(h_4(p)\le p\log(3e/p)\)。该函数在 \(0<p\le2^{-12}\) 上递增，而 \(3e<16\)，所以整个区间上 \(h_4(p)<2^{-12}\cdot16=1/256\)。由此在 \(0<p_{\rm noise}\le1/4096\) 上有
\[
t_{12}(\tau)>\frac{63n}{64}-2\log(n+1)-1,
\tag{C41}
\]
使用 \(d_n\ge2^n/[(n+1)(n/2+1)]\)。谱列表仍然只有零分输入，形成实际高秩、正率的构造失败。Fourier 列的局部输入具有
\[
t_K(\xi_i)\ge H(p_j)-2n h_4(p_{\rm noise}),
\]
当 \(H(p_j)\ge4n h_4(p_{\rm noise})\) 时，两侧得分和至少 \(H(p_j)\ge t_{12}(\tau)\)，所以该族确由 Fourier 列支付。它也可被已有显式大局部基线支付，**不是原最大点上的最终命题 F 的反例**。

有限精确证书 `certify_fourier_candidates.py` 验证 \(d=2\)、\(p_j=9/25,16/25\) 时全部平方根列、Fourier 相位、ensemble 和局部偏迹恒等式；全 \(d,n,p\) 结论使用上述解析证明，不依赖该有限实例。

## C8. 与主命题的剩余距离

对实际中心重量 \(c\) 及原通道最大点，C4--C6 已给统一、无需正规形猜想的共同局部列表。令 \(\mathcal M_{n,p}\) 是**原始** \(K_{n,p}^{\otimes2}\) 的全部最大点集合，不要求这些点同时最大化旗标通道或中心重量通道。将有限列表按实际中心层得分定义 \(u_{i,c}\)，并记
\[
\mathcal R_{n,c}(\tau)
=2\Lambda_c+I(A_1:A_2)
-2(c_{1,c}+c_{2,c})-h_1-h_2
-\beta_{1,c}^{U_1}-\beta_{2,c}^{U_2}
=t_{\mathcal C_{n,c}^{\otimes2}}(\tau)-u_{1,c}-u_{2,c}.
\tag{C42}
\]
这里 \(\Lambda_c,c_{i,c},\beta_{i,c}\) 均在实际 \(\mathcal C_{n,c}\) 上计算；\(h_i\) 由输入 ensemble 决定。**仍然开放的候选 performance 命题**是
\[
\boxed{
\sup_{p\in I}\ \sup_{\tau_*\in\mathcal M_{n,p}}
\mathcal R_{n,c(n,p)}(\tau_*)\le r_n,
\quad r_n\text{ 具有明确、可累计的 fusion 预算。}
}
\tag{C43}
\]
这比“找到合法表示”强得多。有限注册表 \(\{I,F\}\) 是否已经足够也未证；如否，必须给出明确可计算的扩展与新的误差分析。

若（C43）成立，令 \(\sigma_{i,c}\) 为各侧按 \(u_{i,c}\) 选到的候选。逐次用（C14）得到
\[
\begin{aligned}
t_{\overline K^{\otimes2}}(\tau_*)
&\le t_{\mathcal C_{n,c}^{\otimes2}}(\tau_*)+2\eta_n\\
&\le f_c(\sigma_{1,c})+f_c(\sigma_{2,c})+r_n+2\eta_n\\
&\le\overline f_p(\sigma_{1,c})+\overline f_p(\sigma_{2,c})+r_n+4\eta_n.
\end{aligned}
\tag{C44}
\]
同一对局部输入在**全部重量的实际加权总分**下有效，没有逐分支适应。也可在原有限并集中直接以 \(\overline f_p\) 选较好者，只会改善右侧。再由（C4）及 \(t_{K^{\otimes2}}(\tau_*)=b_n^{(2)}\)，
\[
\boxed{
\mathcal G_n(p)\le r_n+4\eta_n(p)+4H(q(p))
+\text{C6 的明确选择误差}.
}
\tag{C45}
\]
因此共同重量与辅助旗标只支付 \(O(\sqrt n\log n)\)；这不证明真实物理余项 \(r_n\) 次线性。其量词不能仅限低秩、小反射熵、辅助最大点或一个已被基线支付的族。

还可直接接主控已由 D 独立审查的 Gaussian 权重转换，避免先缩到单一中心层。令 \(L_n=2\log(3n)\)，以实际重量层的帽函数插值权重 \(g_j\) 定义合法旗标信道 \(K^G_{\rm flag}=\bigoplus_jg_j\mathcal C_{n,j}\)。主控 `root/TRANSPORT_CV_AND_CAPACITY.md` 的 R8 给全输入局部分数差至多 \(3L_n\)、联合差至多 \(6L_n\)。C4-C6 的同一 \(\tau\) 的候选矩阵并不依赖所评估的信道；按 \(K^G_{\rm flag}\) 的实际总分重新选择，记 C30a 的精确剩余项为 \(\mathcal R^G_n(\tau)\)。对原最大点依次转移联合分数与两个局部分数，得到
\[
\mathcal G_n(p)
\le\sup_{\tau_*\in\mathcal M_{n,p}}\mathcal R^G_n(\tau_*)
+12L_n+4H(q)
+\text{明确选择误差}
\le\sup_{\tau_*\in\mathcal M_{n,p}}\mathcal R^G_n(\tau_*)
+28\log(3n)+\text{明确选择误差}.
\tag{C45a}
\]
这里每侧依然只有一个合法共同输入；Gaussian 只改变经典重量，不把完整量子核变成 bosonic Gaussian 信道。C45a 比 C45 的转换误差小，但仍未证明 \(\mathcal R^G_n\) 的物理上界。

（C43）不是已完成的全局定理；（C42）本身是精确余项恒等式，并非该余项小的证明。若允许优化于所有纯 ensemble 或所有酉注册表，可能把原局部编码优化重新藏入辅助变量，因此本分支只冻结明确有限列表，允许在证书指出具体缺口后有理由地扩大。

## C9. 第二遍的身份信道校准与审查结果

在身份信道上 \(t_{\rm id}(\xi)=S(\xi)\)，所以固定列表是否满足
\[
S(\tau)\le\max_{\xi\in\mathcal L_1}S(\xi)
+\max_{\xi\in\mathcal L_2}S(\xi)+o(n)
\tag{C46}
\]
是一个独立的列表校准问题；即使证明它也未控制实际信道中的完整环境泄漏。脚本 `diagnose_identity_lists.py` 检查 \(d\le5\) 的复随机不同秩输入，以及 \(q=3,5,7,11\) 的二次图 Bell 平坦混合与每个 \(q\) 的十二次独立局部逻辑旋转。在这批有限输入中未找到（C46）零余项版的违反；最困难的 \(q=11\) 旋转样本仍有约 \(0.139\) bit 的余裕。它是明确标注的浮点诊断，**未证明**（C46），也不作为任何容量判据。未旋转二次图中计算基列表含最大纠缠局部向量，因此不能把该族误报为固定列表反例。

B、D 分支独立复核通过（C20）-（C30a）、（C34）、（C35）-（C41）。固定重量耦合与 D 独立一致。`canonical_residual_diagnostic.json` 另记录实际完整 \(K_4\) singlet、一般复混态完整参考、两个奇异重量层与一个原通道样本上的恒等式检查；最大数值差约 \(2.22\times10^{-15}\)。两个数值脚本均不替代本文全块长解析推导；精确有理脚本的范围仅是 C7.2 的明确有限 Fourier 列证书。

本轮正面闭合的是：共同重量选择成本、普适合法列表、完整参考比较、有效列表实现，以及明确的谱列表失败／Fourier 修复。最终物理补偿、全局容量上括区和解析 tight 公式仍开放。


\clearpage

# 主控补充：最大混合输入为何不够，以及一个新的必要输入尺度

本章由同一物理 Stinespring 的相对熵收缩得到。A、D 独立核查基础恒等式；关于最优序列的推论还使用明确继承的 singlet rate 极限与标准 coherent-information 可达定理。它不是新的容量上界，也没有给出最优块长的有效阈值。

## T1. 任意 Pauli 输入的精确熵亏损恒等式

令物理维数为 \(D=2^L\)，\(w=(w_P)\) 是任意 Pauli 字分布，其熵为 \(H(w)\)。使用一个固定的完整物理 Stinespring
\[
W|\phi\rangle=\sum_P\sqrt{w_P}P|\phi\rangle\otimes|P\rangle_E.
\tag{T1}
\]
零重量概率的环境坐标可删除。记 \(\Phi,\Phi^c\) 为该物理通道及其互补，\(\upsilon=I_D/D\)。Pauli 的 Hilbert--Schmidt 正交性给
\[
\Phi(\upsilon)=\upsilon,\qquad
\Phi^c(\upsilon)=\operatorname{diag}w.
\tag{T2}
\]
对任意输入 \(\rho\)，\(\Phi^c(\rho)\) 的对角仍是 \(w\)，因为 \(P^\dagger P=I\)。令
\[
c=L-S(\rho)=D(\rho\Vert\upsilon),\quad
D_E=D(\Phi^c\rho\Vert\operatorname{diag}w),\quad
D_B=D(\Phi\rho\Vert\upsilon).
\tag{T3}
\]
直接展开相对熵及输出对角，
\[
D_E=H(w)-S(\Phi^c\rho),\qquad D_B=L-S(\Phi\rho).
\tag{T4}
\]
对同一个 \(\rho,\upsilon\) 应用数据处理给
\[
0\le D_E\le c,\qquad0\le D_B\le c.
\tag{T5}
\]
这里并未比较两个不同嵌入的互补。限制到 singlet 输入时，只需在同一个 \(W\) 前复合 \(V_n\)。由 \(S(\rho)=L-c\)，
\[
\delta(\rho):=I(R:E)=S(\rho)+S(E)-S(B)
=H(w)-c-D_E+D_B,
\tag{T6}
\]
\[
\boxed{
\max\{0,H(w)-2c\}\le\delta(\rho)\le H(w),
\quad
t(\rho)=L-2H(w)+c+2D_E-2D_B.
}
\tag{T7}
\]
此外 \(t\le S(\rho)=L-c\)。故
\[
\boxed{t(\rho)\le\min\{L-c,\ L-2H(w)+3c\}.}
\tag{T8}
\]
T6 保留真实环境内相干；\(D_E\) 衡量这些相干相对于完整物理最大混合输入的效应，不将它们设为零。

## T2. 完整 singlet 最大混合态的实际泄漏率

取 \(L=n\)、\(\rho=V_n\Omega_nV_n^\dagger\)、\(\Omega_n=I_{d_n}/d_n\)，于是
\[
c_n=n-\log d_n\le\log[(n+1)(n/2+1)]=O(\log n).
\tag{T9}
\]
该初等维数界来自最大二项系数不小于全部 \(n+1\) 项的平均值，以及 \(d_n=\binom n{n/2}/(n/2+1)\)。对 iid 噪声，\(H(w)=nh_4(p)\)，\(h_4(p)=h_2(p)+p\log3\)。T7 给全块长显式界
\[
nh_4(p)-2c_n\le I(R:E)_{\Omega_n}\le nh_4(p),
\]
\[
n-2nh_4(p)-c_n\le t_{K_{n,p}}(\Omega_n)
\le n-2nh_4(p)+3c_n.
\tag{T10}
\]
所以对每个固定 \(p\)，
\[
\boxed{
\frac1n I(R:E)_{\Omega_n}\longrightarrow h_4(p),\qquad
\frac1n t_{K_{n,p}}(\Omega_n)\longrightarrow1-2h_4(p).
}
\tag{T11}
\]
这些收敛的误差由 T9--T10 显式控制。对于实际重量层，令 \(H(w)=\log N_{n,k}\)，同一个证明给
\[
\log N_{n,k}-2c_n\le I(R:E_k)_{\Omega_n}\le\log N_{n,k}.
\tag{T12}
\]
若 \(k/n\to p\)，Stirling 公式的二项系数估计给
\(\log N_{n,k}/n\to h_4(p)\)，故 T11 的泄漏率与得分率结论也成立。没有把完整 \(K_n\) 改成小 \(K_4\) 模型。

因此，使用 \(t_{12}\le2\log d_n\) 再减去两份固定 \(\Omega_n\) 得分的那种通用比较预算 \(4I(R:E)_{\Omega_n}\)，在固定正密度时是广延的。这项结论只排除该特定预算变小；不说明 \(\Omega_n\) 这一对输入绝不可能以更精细的有符号抵消支付某个联合态。

## T3. 借助已知可达率，严格排除最大混合态的渐近最优性

这里唯一新导入的操作定理是标准 coherent-information 可达性：任意 \(I_c(\rho,\mathcal N)\) 是量子通信可达率，结合正则化给 \(Q(\mathcal N)\ge\max_\rho I_c(\rho,\mathcal N)\)。一手依据：I. Devetak, *The private classical capacity and quantum capacity of a quantum channel*, arXiv:quant-ph/0304127, Theorem 5、Proposition 7 及直接编码证明；另见 Devetak--Winter, arXiv:quant-ph/0306078, Theorem 10 的单向 hashing inequality。本章不把该已有编码定理当作本轮新结果。

对单 qubit 的最大混合输入，Bob 熵为一，环境是四项 Pauli 概率的对角态，所以
\[
I_c(I_2/2,\mathcal N_p)=1-h_4(p),\qquad
R(p)=Q(\mathcal N_p)\ge\max\{0,1-h_4(p)\}.
\tag{T13}
\]
使用继承的 \(a_n/n\to R(p)\) 以及 T11，得到
\[
\lim_{n\to\infty}\frac{a_n-t_{K_{n,p}}(\Omega_n)}n
=R(p)-1+2h_4(p).
\tag{T14}
\]
若 \(0<h_4(p)<1\)，则
\[
\boxed{\lim_{n\to\infty}\frac{a_n-t_{K_{n,p}}(\Omega_n)}n
\ge h_4(p)>0.}
\tag{T15}
\]
这是对实际 singlet 最大混合输入的渐近线性次优性陈述。它不是未知最优值的新下界；用的是已有可达率。继承极限没有给出此处的有效块长，因此 T15 不能自行替代 fusion 所需的有效物理尾。

## T4. 原最大点必须处于何种输入熵尺度

令 \(\tau_n\) 为实际单块目标的精确或 \(o(n)\) 近最优输入，定义物理熵亏损
\[
c(\tau_n)=n-S(\tau_n).
\]
由于 \(t(\tau_n)/n\to R(p)\)，将 T8 的两条上界分别移项，得到
\[
\boxed{
\liminf_n\frac{c(\tau_n)}n\ge\frac{R(p)-1+2h_4(p)}3,
\qquad
\limsup_n\frac{c(\tau_n)}n\le1-R(p).
}
\tag{T16}
\]
特别在 \(0<h_4(p)<1\) 时，
\[
\liminf_n\frac{c(\tau_n)}n\ge h_4(p)/3>0.
\tag{T17}
\]
原两块最大点也满足同一每物理 qubit 的尺度。由产品下界与完整 \(A_{2n}\) 上界，
\(2a_n\le b_n^{(2)}\le a_{2n}\)，继承极限给 \(b_n^{(2)}/(2n)\to R(p)\)。T8 取 \(L=2n\)、\(H=2nh_4(p)\)，所以 T16--T17 对 \(c=2n-S(\tau_*)\)、归一化 \(2n\) 继续成立。

“高熵”在此指熵接近整个 \(2^n\) 物理空间，不是高秩的同义词。满秩输入也可以具有线性熵亏损，故 T17 不给低秩正规形、不排除高秩秘密共享结构，也不使规范纯化候选的 performance 自动成立。它只给一个真实的必要输入尺度：仅删除 singlet 对称性对应的 \(O(\log n)\) 体积，尚不足以保护信息；近最优编码还需产生广延的谱／子空间选择。

如果只对 T8 的粗上界再优化 \(c\)，两直线在 \(c=H(w)/2\) 相交，给
\[
\sup_\rho t(\rho)\le L-H(w)/2.
\tag{T18}
\]
在 iid Pauli 噪声中，这只是熟知的 entanglement-assisted 型松上界 \(1-h_4(p)/2\)。本章不把它算作新的 tight converse。想进一步收紧，必须控制 T6 中 \(D_E-D_B\) 与实际局部重优化的关系，或直接控制 I17 的有符号余项，不能再独立粗化两个相对熵。


\clearpage

# 主控整合：从真实噪声到同层量子补偿，以及最终上界的接口

本章区分三件事：已经证明的全输入转换；仍然未证的固定密度量子补偿；以及该补偿若成立时如何进入最终 rate。所有对数为二底。历史操作等价与 shifted fusion 作为明确继承前提使用，本轮不重新声称核验原始 9.30 论文和所有历史归约。

## I1. 仍然是同一个单向容量问题

噪声参数始终是总非单位 Pauli 概率：
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad p\in I\Subset(0,1/4).
\tag{I1}
\]
输入为完整 singlet 重数空间 \(A_n=M_{n,0}\)，\(n\) 偶数，\(d_n=\operatorname{Cat}_{n/2}\)。令
\[
K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n},
\quad t_K(\tau)=2I_c(\tau,K)-S(\tau)=S(\tau)-2I(R:E),
\]
\[
a_n=\max_{\sigma\in\mathcal D(A_n)}t_K(\sigma),\quad
b_n^{(2)}=\max_{\tau\in\mathcal D(A_n\otimes A_n)}t_{K^{\otimes2}}(\tau),\quad
\mathcal G_n=b_n^{(2)}-2a_n.
\tag{I2}
\]
这里 \(R\) 完整纯化输入，\(E\) 为真实完整环境。两块输入域是 \(A_n\otimes A_n\)，不能改成全部 \(A_{2n}\)。保留继承操作结论
\[
R(p)=\sup m/n=D_\to(\rho_p)=Q(\mathcal N_p)
=\lim_{n\to\infty,\ n\text{ even}}a_n(p)/n.
\tag{I3}
\]
本轮没有证明新的数值容量上括区，也没有得到解析 tight 公式。\(\mathcal G_n/n\to0\) 的定性结论已继承；真正未解决的是收敛的有效尾，而非再证明一次该定性极限。

## I2. 典型层替换已是定理，共同输入不再是无控制松弛

设 \(K\sim\operatorname{Bin}(n,p)\)，\(q_k=\Pr(K=k)\)，实际均匀重量通道为 \(\mathcal C_{n,k}\)。给定可计算实数 \(p\)，用有理近似选择整数 \(c=c(n,p)\)，使 \(|c-np|\le1\)，无需判断实数是否恰在半整数点。定义
\[
\eta_n(p)=2\mathbb E\log\left[\binom n{|K-c|}3^{|K-c|}\right]
\le2\log(3n)\,[\sqrt{np(1-p)}+1].
\tag{I4}
\]
D/root 的差分误差耦合给出，对任意完整参考、所有联合混态以及任意固定旁侧信道，
\[
|t_{\mathcal C_{n,k}\otimes L}(\tau)-t_{\mathcal C_{n,\ell}\otimes L}(\tau)|
\le2\log\left[\binom n{|k-\ell|}3^{|k-\ell|}\right].
\tag{I5}
\]
这是同一个实际输入的比较，不是 iid 输入定理，也不要求互相接近的 Choi 支持。它证明
\[
\left|\sum_kq_kt_{\mathcal C_{n,k}}(\sigma)-t_{\mathcal C_{n,c}}(\sigma)\right|\le\eta_n,
\]
\[
0\le\sum_kq_k\max_\sigma t_{\mathcal C_{n,k}}(\sigma)
-\max_\sigma\sum_kq_kt_{\mathcal C_{n,k}}(\sigma)\le2\eta_n.
\tag{I6}
\]
因此单独优化各重量再合并输入的代价，在这个特定家族中已被有效控制。一般低熵旗标不具备该性质，D28 的单比特旗标反例说明不能跳过 I5。

令
\[
\Gamma_{n,c}=max_\tau t_{\mathcal C_{n,c}^{\otimes2}}(\tau)
-2\max_\sigma t_{\mathcal C_{n,c}}(\sigma).
\tag{I7}
\]
旗标代价与两个优化的统一误差给
\[
\boxed{|\mathcal G_n-\Gamma_{n,c}|\le\Delta_n:=4H(q)+4\eta_n
\le16\sqrt n\log(3n).}
\tag{I8}
\]
注意没有一项 I4--I8 控制 \(\Gamma_{n,c}\) 自身。现在的核心问题可以集中到 \(c\simeq np\) 的同一个实际重量层内部，不必同时解决多个重量层之间的输入选择。

## I3. Gaussian 经典变量提供更小的全输入转换预算

root R7--R10 将计数 \(K\) 与 \(Y=np+\sqrt{np(1-p)}Z\)、\(Z\sim N(0,1)\) 耦合，证明
\[
W_1(K,Y)\le3[p^2+(1-p)^2]\le3.
\tag{I9}
\]
对每个输入，将实际 \(t_{\mathcal C_{n,k}}\) 作分片线性插值，再对 \(Y\) 平均。等价地，令 \(b_j\) 为截断端点的帽函数，\(g_j=\mathbb E b_j(Y)\)，定义合法的带经典旗标通道
\[
\mathcal L^G_{n,p}(X)=\sum_{j=0}^n g_j\mathcal C_{n,j}(X)\otimes|j\rangle\langle j|.
\tag{I10}
\]
不替换任何层内量子核。记其两块优化优势为 \(\mathcal G_n^G\)，则
\[
\boxed{|\mathcal G_n(p)-\mathcal G_n^G(p)|\le\delta_n^G:=28\log(3n).}
\tag{I11}
\]
相比单壳转换的 \(O(\sqrt n\log n)\)，Gaussian 权重转换的误差为 \(O(\log n)\)。两条路线是可选择的接口，无需把两种转换误差一起累加。

I10 只把经典错误总量连续化。其输入仍是有限维逻辑量子态，\(\mathcal C_{n,j}\) 的完整重数、非交换算子和参考相干全部保留。它不自动成为 bosonic Gaussian 通道，不具备已知的 Gaussian 最优输入定理。

若 \(\tau_*\) 是原目标精确最大点，原联合得分与 Gaussian 联合得分的逐点误差至多
\(e_{\rm joint}=4H(q)+12\log(3n)\)。于是
\[
\max_\tau t_{(\mathcal L^G)^{\otimes2}}(\tau)
-t_{(\mathcal L^G)^{\otimes2}}(\tau_*)\le2e_{\rm joint}.
\tag{I12}
\]
这只是 \(O(\log n)\) 的绝对亏损和趋零的 rate 亏损；不能把原目标驻点方程赋给 Gaussian 最大点，也不能把 I12 称为绝对近最优误差趋零。

## I4. 任意混态的合法有限局部候选已统一构造

对任意 \(\tau\in\mathcal D(A_1\otimes A_2)\)，取固定基规范纯化
\[
|\Psi\rangle=|\sqrt\tau\rangle\!\rangle_{A_1A_2:R_1R_2},
\quad\omega_i=\Psi_{R_iA_i}.
\tag{I13}
\]
固定一个有限且显式的酉注册表 \(\mathcal U\)，例如包含单位矩阵与 Fourier 矩阵；不在所有酉矩阵上优化。对每个 \(U\in\mathcal U\)，
\[
v_{ij}^U=\sqrt{\omega_i}Ue_j,\quad w_{ij}^U=\|v_{ij}^U\|^2,
\quad\xi_{ij}^U=\operatorname{Tr}_{R_i}
\frac{|v_{ij}^U\rangle\langle v_{ij}^U|}{w_{ij}^U}.
\tag{I14}
\]
正重量列产生 \(A_n\) 上的实际混态输入；用 C35--C37 的有理缓冲可避免判定重量是否精确为零。有限列表加入纯态零分基线和任何已经给出的显式编码。令
\[
u_i=\max_{\xi\in\text{该有限列表}}t_L(\xi),\qquad u=u_1+u_2.
\tag{I15}
\]
这是有限选择，不调用未知的 \(a_n\)。计算复杂度可指数大，本轮没有多项式效率声明。

对每侧注册表中任意给定 \(U_i\)，C 的数学 ensemble 产生局部平均得分 \(v_i\)。令
\[
c_i=I(J_i:R_i|B_i),\quad h_i=I(J_i:R_i),\quad
\Lambda=I(R_1B_1:R_2B_2)-I(B_1:B_2),\quad s_i=u_i-v_i\ge0.
\tag{I16}
\]
标签 \(J_i\) 仅用于证明；不送给物理协议。完整条件熵展开给精确恒等式
\[
\boxed{t_{L^{\otimes2}}(\tau)-u
=2\Lambda+I(A_1:A_2)_\tau
-2(c_1+c_2)-h_1-h_2-s_1-s_2.}
\tag{I17}
\]
对不同基，\(v_i,c_i,h_i,s_i\) 各自改变，但右侧总和因左侧固定而不变。因此若保留精确选择收益，单纯再取各基右侧的最小值并不会产生新的数学收益；真正有用的是找出某个基下可估计的负项和选择收益。

遗漏质量 \(\epsilon_i\) 与选择精度 \(\zeta_i\) 时，只需加
\[
\epsilon_1\log d_n+\epsilon_2\log d_n+\zeta_1+\zeta_2
\tag{I18}
\]
的显式余项。若不保留选择收益，C34 给较粗但全输入的
\[
t_{L^{\otimes2}}(\tau)-u\le5S_{\rm ref}(\tau),
\quad S_{\rm ref}(\tau)=S(R_1A_1)_{|\sqrt\tau\rangle\rangle}.
\tag{I19}
\]
I19 对低 reflected-entropy 类是一个已证次线性比较；没有证据表明所有未支付最大点都在该类。大纯纠缠旁观因子可使该粗界很大，却由 I17 的负项精确支付。因此不能把低 \(S_{\rm ref}\) 作为未经证明的全局正规形。

## I5. 本轮真正剩下的一个物理比较

可选的主攻命题是：对固定密度实际层 \(c(n,p)\)，对原最大点 \(\tau_*\) 或一个明确且含原最大点的必要条件类，证明某个明确有限候选注册表满足
\[
\boxed{
2\Lambda+I(A_1:A_2)-2(c_1+c_2)-h_1-h_2-s_1-s_2
\le r_n(p),
}
\tag{I20}
\]
其中所有量来自 \(L=\mathcal C_{n,c}\) 的同一个实际通道、同一个输入与 C 的实际列表，且
\[
\sup_{p\in I}\sup_{\text{实际 fusion 路径}}
\sum_i\frac{r_{m(L_i)}(p)}{L_i}\le E_r(N)\longrightarrow0
\quad\text{具有显式有效上界}.
\tag{I21}
\]
若直接在 Gaussian 旗标通道上证明对应 I20，可使用更小的 I11 转换预算，但仍要控制全部实际量子层。

这不是已经证明的新全局不等式。I17 将剩余难点具体写出，I14 给出独立于最优值的候选机制，I20 的上界本身仍缺。若取允许所有 ensemble 的注册表并在其中藏入任意局部态，I20 会重新包含原优化问题，不能算作推进。

I20 若只在原最大点成立，也已足够，不需要据此宣称控制了全部变换后最大点。直接以同一 \(\tau_*\) 和选出的 \(\sigma_1,\sigma_2\) 比较原得分，单壳路线得到
\[
\mathcal G_n\le r_n+e_n+4H(q)+4\eta_n.
\tag{I20a}
\]
完整不等式链为
\[
\begin{aligned}
b_n^{(2)}&\le t_{\overline K^{\otimes2}}(\tau_*)
\le t_{\mathcal C_{n,c}^{\otimes2}}(\tau_*)+2\eta_n\\
&\le\sum_i t_{\mathcal C_{n,c}}(\sigma_i)+r_n+e_n+2\eta_n\\
&\le\sum_i t_{\overline K}(\sigma_i)+r_n+e_n+4\eta_n\\
&\le\sum_i t_K(\sigma_i)+r_n+e_n+4\eta_n+4H(q).
\end{aligned}
\]
原联合得分不超过旗标得分，只需使用这个单侧关系；无需再次加入联合侧的 \(4H(q)\)。Gaussian 路线同样逐点比较，得到
\[
\mathcal G_n\le r_n+e_n+4H(q)+12L_n
\le r_n+e_n+28\log(3n),\qquad L_n=2\log(3n).
\tag{I20b}
\]
因此只覆盖原最大点的 performance 定理就能接入后述同一误差尾；不能错误地反推 \(\Gamma_{n,c}\le r_n\) 或 \(\mathcal G_n^G\le r_n\)。

其物理内容是：联合输入留下的跨实验室量子相关 \(\Lambda\) 和输入相关，是否必然伴随足够大的局部 ensemble Jensen 收益及实际候选选择收益。有效证明应比较这些量的有符号组合，不能逐项粗略上界后丢掉负项。

## I6. 新的误差预算确实能进入实际 fusion

继承的真实下降满足 \(N\ge4096\)、\(L>2N\)，
\[
L/2\le m(L)\le3L/4,
\quad a_L\le2a_{m(L)}+27\sqrt{L\log(L+1)}+\mathcal G_{m(L)}.
\tag{I22}
\]
沿 \(L_{i+1}=m(L_i)\) 至终点 \(L_q\in[N,2N]\)。单壳转换 I8 的实际累计代价由 D27 逐项证明为
\[
E_\Delta(N)=\frac{16}{\sqrt N}
\left[(3+2\sqrt3)\log(3N)+(24+14\sqrt3)\log(4/3)\right].
\tag{I23}
\]
Gaussian 转换 I11 的累计代价更小。首先
\[
\frac{\delta^G_{m(L_i)}}{L_i}
\le28\frac{\log(3L_i)}{L_i}.
\]
\(x\mapsto\log(3x)/x\) 在该范围递减。倒推 \(L_i\ge(4/3)^{q-i}N\)，令 \(j=q-i\ge1\)，得到
\[
\sum_i\frac{\delta^G_{m(L_i)}}{L_i}
\le\frac{28}{N}\sum_{j\ge1}(3/4)^j
[\log(3N)+j\log(4/3)].
\]
由 \(\sum_{j\ge1}(3/4)^j=3\)、\(\sum_{j\ge1}j(3/4)^j=12\)，
\[
\boxed{E_G(N)=\frac{28}{N}[3\log(3N)+12\log(4/3)].}
\tag{I24}
\]
这些是已经证明的有效转换尾，不是未知物理补偿的尾。

若将来证明原最大点上的 I20b（或者更强的 \(\mathcal G_n^G\le r_n+e_n\)），其中 \(e_n\le(n+1)^{-2}\)，并证明 I21，才有条件性最终括区
\[
R_N(p)\le R(p)\le R_N(p)+E_{\rm fus}(N)+E_r(N)+E_G(N)+3/N^3,
\tag{I25}
\]
\[
R_N=\max_{N\le r\le2N,\ r\text{ even}}a_r/r,
\quad x=2N,
\]
\[
E_{\rm fus}(N)=37\sqrt{\frac{\log(x+1)}x}
\left[1+\frac2{\ln(4/3)}\left(1+\frac1{\ln(x+1)}\right)\right].
\tag{I26}
\]
若证明的是单壳 I20，则把 I25 中 \(E_G\) 换成 \(E_\Delta\)。技术 \(e_n\) 的尾继承为 \(108/(37N^3)<3/N^3\)。\(E_r\) 当前仍未构造，故 I25 不能报告为已得到的容量区间。即使构造了有效容量括区，也还要与可达编码匹配，才能给出特定解析 tight 公式。

## I7. 哪些路线本轮应停止作为普适主桥梁

**一个 Bob 比较态的全局线性化。** B 证明
\[
U(K)=\inf_{\beta>0}\max_\tau
\{-2\operatorname{Tr}K(\tau)\log\beta-2S(K^c\tau)-S(\tau)\}
=2\chi(K).
\tag{I27}
\]
对实际完整 singlet 通道，所有偶数 \(n\ge64\)、整个 \(0<p\le1/128\)，
\[
a_n(p)>37n/64,\qquad U(K_{n,p})-a_n(p)>37n/64.
\tag{I28}
\]
因此这项具体的 inf--max 松弛在真正正率最大值上也有线性缺口。它不否定保留耦合比较态的变分方法。

**直接锚定反退化端点。** 在 \(q=1/4\) 局部最优输入必为纯态，不能记录从小噪声处产生的广延输入熵。B28 在原正率联合最大点上给出广延的 excess-noise-loss；这否定“只用端点局部最优输入支付联合损失”的具体机制，不否定沿噪声路径不断重优化。

**将单错误层的 PPT 性外推至典型层。** A 的 \(k=1\) complement 为 PPT，且有全长度 \(O(\log n)\) 局部比较。但实际 \(2\le k\le n-2\) 的 complement 可保留一个四自旋 \(k=2\) NPT 扇区，在线性 \(k\) 时有常数下界。高秩构造、归一化 Choi 证书与到 PPT 集的距离界见 A 的第二遍证明和 D 审查。它不推出 \(\mathcal G_n\) 广延，亦不是 I20 的反例。

**仅用小载体或子系统泄漏。** A 精确消去 SU(2) carrier，但指数大的重数通道仍在。实际子系统泄漏的最优值 \(\log\operatorname{Cat}_k\sim2k\) 可由高秩输入达到，不能普遍替换为 \(o(n)\)。这只否定无条件的泄漏小量假设，仍允许近最优性与局部收益联合补偿。

## I8. 本轮结论与下一步决策标准

已经完成：从真实 weighted channel 到典型层／Gaussian 计数的全输入有效转换；共同重量输入选择的有效成本；任意混态的规范纯化有限局部候选；保留完整参考的精确有符号余项；实际 singlet 的小错误比较与固定密度 PPT 外推障碍；严格限定的变分和端点路线排除。

没有完成：I20 的有效上界、包含全部未支付最大点的 performance 定理、未知物理尾 \(E_r\)、新的容量上括区或最终解析 tight 公式。本轮的正面结果缩小并精确化了剩余物理机制，未数值收紧最终 rate。

下一轮应共用 I20 的同一个对象，分别研究真实重数误差几何、局部候选收益、原最大点的有限改进和独立反例，而不是再各自增加若干低阶例子。每个候选引理都需回答：其假设是否覆盖原最大点；比较输入是否明确且合法；广延非交换项是否被真实支付；余项是否满足 I21。若一个结果只精确化通道表示或增加必要驻点条件，应记为工具，而不能记作最终 converse 的闭合。


\clearpage

# Round 14 final independent audit

**Verdict: the stated finite reductions and the three focused route audits pass. The fixed-positive-density main comparison F and the final tight \(\sup m/n\) remain open.**

This audit checks full-reference formulas, actual singlet encodings, total-Pauli probability conventions, selection indices, filter costs, and the distinction between finite algebra certificates and all-parameter proofs. Detailed earlier derivations are in `PROOFS.md` and `SECOND_PASS_AUDIT.md`. The independent reproducible checks are in `certificates/run_audit.py`; they use exact integers and rational numbers and write `certificates/audit_certificate.json`.

## 1. Status ledger

| Claim | Status | Exact scope |
|---|---|---|
| Error-weight flag and optimized-gap conversion | PASS | Full reference, common input, costs \(2H(q)\) locally and \(4H(q)\) for the gap |
| Entropy-of-difference error transport | PASS | Arbitrary random-unitary coupling, same input embedding, arbitrary tensor spectator |
| Common center-shell selection | PASS | All inputs, explicit \(O(\sqrt n\log n)\) error and accumulated tail |
| Classical Gaussian count representation | PASS | All shell quantum kernels retained, \(O(\log n)\) conversion, effective accumulated tail |
| \(U(K)=2\chi(K)\) | PASS | Exactly the stated receiver-only cross-entropy linearization followed by global input maximization |
| \(U-a>37n/64\) at positive rate | PASS | Actual full singlet channel, every even \(n\ge64\), all \(0<p\le1/128\) |
| One-error complementary channel is PPT | PASS | Exact shell \(k=1\), not general \(k\) |
| Positive-density complementary outputs are quantitatively NPT | PASS | Full maximally mixed logical input \(\Omega_n\), actual shell complement and complete reference; explicit witness and PPT-distance lower bound |
| \(\Omega_n\) environment leakage density | PASS | \(I(R:E)_{\Omega_n}=H(w)+O(n-\log d_n)\) for the fixed physical Pauli error law |
| Canonical finite candidate residual | PASS | Exact identity for every input and every matched finite ensemble pair |
| Filtered finite selection implementation | PASS | No zero-eigenvalue test; declared mass and selection errors paid |
| Small corrected residual on all original maximizers | OPEN | This is the unproved physical comparison, not a consequence of legal representation |
| Effective fixed-density same-shell fusion residual | OPEN | No uniform quantitative upper bound yet |
| Final capacity bracket / analytic tight rate | OPEN | None of the finite reductions supplies it |

## 2. B's positive-rate relaxation obstruction

The convention is fixed throughout:
\[
\mathcal N_p=(1-p)\operatorname{id}
+\frac p3(\operatorname{Ad}_X+\operatorname{Ad}_Y+\operatorname{Ad}_Z).
\tag{V1}
\]
Thus \(p\) is total nonidentity error probability and the Bloch visibility is \(1-4p/3\). In particular, the symmetric-cloning anchor is \(p=1/4\), not a parameter imported from another depolarizing convention.

For a positive density \(\beta\), define
\[
F_\beta(\tau)=-2\operatorname{Tr}(K\tau)\log\beta
-2S(K^c\tau)-S(\tau),\qquad
U(K)=\inf_\beta\max_\tau F_\beta(\tau).
\]
Both negative entropy terms are convex, so the maximum can be taken on a pure input. For a pure \(v\), \(S(Kv)=S(K^cv)\), giving
\[
\max_\tau F_\beta(\tau)=2\max_{v\ {\rm pure}}D(Kv\Vert\beta).
\]
The finite-dimensional relative-entropy information radius therefore gives
\[
\boxed{U(K)=2\chi(K).}
\tag{V2}
\]
Here \(\chi\) is the maximum one-use Holevo information; it is not silently identified with a regularized classical capacity. B independently proves the needed radius identity by the exact average-relative-entropy formula and perturbing an optimal finite ensemble. For the actual \(p>0\) channel every receiver output is positive, so the entropy derivative at that ensemble's average is legitimate. The radius identity was also checked in Schumacher--Westmoreland, arXiv:quant-ph/0004045, equation (52).

Set \(d=d_n=\operatorname{Cat}_{n/2}\), and
\(h_4(p)=h_2(p)+p\log3\). A uniform orthonormal logical ensemble has average input \(\Omega_n\), and random-unitary entropy concavity gives average output entropy at least \(\log d\). Each pure member's output entropy equals its environment entropy, which is at most the entropy of the physical Pauli label, \(nh_4(p)\). Consequently
\[
\chi(K_{n,p})\ge\log d-nh_4(p),\qquad a_n(p)\le\log d.
\]
The input \(\Omega_n\) gives the same known elementary lower bound for the tilted optimum. Hence
\[
U(K_{n,p})-a_n(p)\ge\log d-2nh_4(p),
\quad a_n(p)\ge\log d-2nh_4(p).
\tag{V3}
\]
For every even \(n\ge64\), \(\log d_n\ge3n/4\). This can be checked by an exact Catalan induction: \(\operatorname{Cat}_{32}^2>2^{96}\), and the squared successive Catalan ratio is at least eight because
\[
\left[\frac{2(2m+1)}{m+2}\right]^2\ge8
\quad\Longleftrightarrow\quad 2m^2-4m-7\ge0.
\]
At \(m=32+x\) that polynomial is \(2x^2+124x+1913>0\) for every \(x\ge0\).

For \(0<p\le1/128\),
\[
h_4(p)\le p\log(3e/p)<11/128.
\]
The first inequality is \(-(1-p)\ln(1-p)\le p\); monotonicity of \(p\ln(3e/p)\), \(e<3\), and \(9\cdot128=1152<2^{11}\) prove the second. Substitution into (V3) proves the strict uniform inequalities
\[
\boxed{a_n(p)>\frac{37}{64}n,\qquad
U(K_{n,p})-a_n(p)>\frac{37}{64}n.}
\tag{V4}
\]
This is an extensive relaxation gap on actual positive-rate instances, for example on the whole compact interval \([1/256,1/128]\). It is not evidence against every variational method: the order and the isolated receiver reference in \(U\) are essential to the obstruction.

## 3. A's actual high-rank central-shell NPT theorem

### 3.1 The four-qubit physical seed

For four physical spins and exactly two errors, the total-spin-two sector probability is
\(\gamma=10/27\). To see this on a product of two singlets: same-pair supports have probability \(1/3\) and cannot reach total spin two; cross-pair supports have probability \(2/3\), produce two uniform triplets, and have spin-two fraction \(5/9\). Thus \(\gamma=(2/3)(5/9)\). Permutation covariance and the irreducible \((2,2)\) logical input make the sector effect scalar, so this probability holds for every logical input. The audit script independently checks the physical seed by averaging all 54 two-error Pauli words against the exact rational fully symmetric projector.

Bob's spin-two multiplicity is one-dimensional. The full Stinespring map in that sector is consequently a five-dimensional singlet carrier times an isometry of the entire logical qubit into the environment multiplicity. For input \(\Omega_4=I_2/2\), the reference/complement state in the sector is, up to an environment isometry,
\[
\gamma\frac{I_5}{5}\otimes|\Phi_2\rangle\langle\Phi_2|.
\tag{V5}
\]
Its reference partial transpose has five negative eigenvalues \(-\gamma/10=-1/27\), hence negative trace mass \(\gamma/2=5/27\).

A bounded decomposable witness is
\[
W_0=I_5\otimes
\bigl(|\psi^-\rangle\langle\psi^-|\bigr)^{T_R},
\]
extended by zero on the other environment sectors. It satisfies
\(\|W_0\|_\infty=1/2\), is nonnegative on all PPT states, and has expectation \(-\gamma/2\) on the full seed output. The exact checks use \(W^2=I_4/4\), \(W^{T_R}=|\psi^-\rangle\langle\psi^-|\), and \(\operatorname{Tr}W|\Phi_2\rangle\langle\Phi_2|=-1/2\).

### 3.2 Actual shell filter, not an altered noise law

Embed \(A_4\otimes A_{n-4}\) lawfully into one complete \(A_n\), and input \(\Omega_4\otimes\Omega_{n-4}\), with all mixedness purified. In the genuine Pauli-word environment project onto the event that exactly two of the \(k\) erroneous sites occur in the first four positions. The success probability is the exact input-independent hypergeometric weight
\[
\theta_{n,k}=\frac{6\binom{n-4}{k-2}}{\binom nk}
=\frac{6k(k-1)(n-k)(n-k-1)}{n(n-1)(n-2)(n-3)}.
\tag{V6}
\]
It is positive for \(2\le k\le n-2\). Conditional on success, the normalized Stinespring map is precisely the product of the actual four-qubit two-error channel and the actual rest \((k-2)\)-error channel. This follows by factoring its uniform shell amplitudes; no error-axis coherence inside either factor is discarded.

For the full maximally mixed logical input \(\Omega_n\), first project only its purifying reference onto the conjugate of that lawful subcode. The success probability is
\[
\lambda_n=\frac{2d_{n-4}}{d_n}
=\frac{m(m+1)}{2(2m-1)(2m-3)},\qquad n=2m,
\tag{V7}
\]
which tends to \(1/8\). Its conditioned input is exactly the preceding product input. The reference filter and the environment filter are local across \(R:E\), and the complete success map, including tracing the rest, is CP, trace nonincreasing, and PPT preserving.

Pull \(W_0\) back through that success map. Its adjoint is subunital, so the pulled-back Hermitian witness has operator norm at most \(1/2\). Its expectation on the genuine full-reference \(\Omega_n\) output is \(-\lambda_n\theta_{n,k}\gamma/2\), while every PPT comparison state has nonnegative expectation. Hölder's inequality proves
\[
\boxed{\inf_{\sigma\ {\rm PPT}}
\|\rho_{RE,\Omega_n}-\sigma\|_1
\ge\lambda_n\theta_{n,k}\gamma.}
\tag{V8}
\]
Here distance means the trace norm, without a factor \(1/2\). The same quantity with a factor \(1/2\) is the lower bound for half trace distance.

Complete the two filters to local instruments and retain their outcome flags. Partial transpose of such an instrument is again a CP trace-preserving instrument, so it contracts the trace norm of the Hermitian partial transpose. Its success block has norm at least \(\lambda_n\theta_{n,k}(1+\gamma)\), because the rest has partial-transpose norm at least its trace. The total failure trace is \(1-\lambda_n\theta_{n,k}\). Thus
\[
\boxed{\mathcal N(\rho_{RE,\Omega_n})
:=(\|\rho_{RE,\Omega_n}^{T_R}\|_1-1)/2
\ge\lambda_n\theta_{n,k}\gamma/2.}
\tag{V9}
\]
If \(k/n\to p\in(0,1/4)\), the two lower bounds have limits at least
\[
\frac5{18}p^2(1-p)^2\quad\text{and}\quad
\frac5{36}p^2(1-p)^2,
\tag{V10}
\]
respectively. This uses the original full-rank \(\Omega_n\), full reference, actual shell distribution, and complete complement. It rules out an exact PPT-complement theorem or a uniform vanishing trace-norm PPT approximation in the central shells. It does not prove a positive optimized tilted gap, and does not refute F.

## 4. Root's stronger entropy-deficit calibration

Fix one physical random-Pauli Stinespring isometry
\[
W=\sum_P\sqrt{w_P}\,P\otimes|P\rangle_E.
\]
The actual embedded channel uses \(WV_n\), so its complement is the restriction of this same map. Compare the physical input \(\rho=V_n\Omega_nV_n^\dagger\) with \(\upsilon=I/2^n\). Their relative entropy is
\(c_n=n-\log d_n\). Orthogonality of distinct physical Pauli words gives
\(E(\upsilon)=\operatorname{diag}w\), while the diagonal of \(E(\rho)\) is also \(w\). Therefore
\[
D_E:=D(E\rho\Vert E\upsilon)=H(w)-S(E\rho)\in[0,c_n]
\]
by data processing. Unitality gives \(B(\upsilon)=\upsilon\), and likewise
\[
D_B:=D(B\rho\Vert\upsilon)=n-S(B\rho)\in[0,c_n].
\]
No complementary-isometry change is made; the external physical comparison input is used only for this valid relative-entropy data-processing inequality. Thus
\[
\boxed{I(R:E)_{\Omega_n}
=H(w)-c_n-D_E+D_B
\in[\max\{0,H(w)-2c_n\},H(w)].}
\tag{V11}
\]
Equivalently
\[
t_K(\Omega_n)=n-2H(w)+c_n+2D_E-2D_B,
\quad|t_K(\Omega_n)-(n-2H(w))|\le3c_n.
\tag{V12}
\]
Since \(c_n\le2\log(n+1)\), the leakage density is \(h_4(p)\) for iid Pauli noise and for the central shell \(k=np+O(1)\). The corresponding score density is \(1-2h_4(p)\). In the shell case use \(H(w)=\log[\binom nk3^k]\); in the iid case \(H(w)=nh_4(p)\). This supersedes the weaker four-block extensive-leakage lower bound, but does not supersede the NPT obstruction.

For a general physical input replace \(c_n\) with \(c=n-S(\rho)\). Combining nonnegative leakage with the lower bound \(H(w)-2c\) yields only
\[
t(\rho)\le\min\{n-c,n-2H(w)+3c\}\le n-H(w)/2.
\tag{V13}
\]
The last bound follows by intersecting the decreasing and increasing affine terms at \(c=H(w)/2\). It is the familiar loose entanglement-assisted upper bound, not the desired tight quantum converse.

## 5. C's exact finite-list bonus and filtered errors

Let \(v_i^{U_i}\) be an actual finite ensemble average score obtained from the canonical local purification state, and let
\(u_i\) be the best score in the complete fixed finite registry union together with a pure baseline. Then \(u_i\ge0\) and
\(\beta_i^{U_i}=u_i-v_i^{U_i}\ge0\). The full-reference entropy expansion gives
\[
\Phi_{U_1,U_2}=2\Lambda+I(A_1:A_2)-2c_1-2c_2-h_1-h_2
=t_{12}-v_1^{U_1}-v_2^{U_2}.
\]
Therefore
\[
\boxed{t_{12}-u_1-u_2
=\Phi_{U_1,U_2}-\beta_1^{U_1}-\beta_2^{U_2}.}
\tag{V14}
\]
This equality holds for every **matched** pair of registry indices. The corrected expression is independent of that choice. One cannot minimize \(\Phi\) at one pair and independently maximize the bonus at another. The updated C30a/C42 state that constraint correctly.

For filtered columns, write \(s_i<\epsilon_i\) for omitted mass, \(v_{{\rm kept},i}\) and \(v_{{\rm omit},i}\) for unnormalized contributions, and \(\widetilde u_i\ge0\) for the best retained-union score. The nonnegative bonus is now
\[
B_i=(1-s_i)\widetilde u_i-v_{{\rm kept},i}\ge0.
\]
The exact identity, with no omitted normalization factor, is
\[
\boxed{t_{12}-\widetilde u_1-\widetilde u_2
=\Phi-B_1-B_2+
\sum_i(v_{{\rm omit},i}-s_i\widetilde u_i).}
\tag{V15}
\]
Every local score is at most \(\log d_n\); hence each last correction is at most \(\epsilon_i\log d_n\). A certified finite approximate winner adds \(\zeta_1+\zeta_2\). These are one-sided upper bounds; no false absolute-value bound on negative omitted scores is required.

The filtered implementation is effective: for \(D=d_n^2\) columns, approximate \(w_j\) within \(\epsilon/(4D)\), retain those rational approximations exceeding \(\epsilon/(2D)\). Retained true weights exceed \(\epsilon/(4D)\), and omitted total mass is less than \(\epsilon\). This avoids testing whether an eigenvalue or a column weight is exactly zero. The input matrix square root is computable even at a rank change. All ensemble components, errors, references and normalization factors in (V14)--(V15) are accounted for.

The corrected residual remains the actual finite-list performance gap. Its smallness on all original maximizers is not established by the identity or by the existence of the list. The Fourier repair of the explicit nondegenerate classical-correlated family passes, but only refutes a spectral-only candidate list; it is neither an F counterexample nor an original-maximizer theorem.

## 6. Additional support and optimizer checks

B52--B58 pass on their stated support. If \(P=\operatorname{supp}\tau_*\) and \(\sigma\) is supported in \(P\), then \(\sigma\preceq c\tau_*\), and positivity keeps both channel outputs inside fixed supports. Two-sided feasible variations on \(P\) make the true first derivative vanish at an original maximum. The exact identity is
\[
t_T(\tau_*)-t_T(\sigma)
=2D(B_\sigma\Vert B_*)-2D(E_\sigma\Vert E_*)-D(\sigma\Vert\tau_*)\ge0.
\tag{V16}
\]
Its BKM integral has weight \(1-s\), as the integral Taylor remainder requires. This sign is supplied by global maximality; it is not an upper bound. C's products need not be supported in \(P\), which can even have no product vectors. Thus the support qualification cannot be removed without a new paid argument.

Original maximizers transferred to a shell or Gaussian objective have growing absolute deficits, \(O(\sqrt n\log n)\) or \(O(\log n)\). They do not inherit exact stationarity of those auxiliary objectives. Original positive-Choi floors do not transfer to shells, including the isometric zero-error shell. The complete reference is retained in every validated transport statement.

## 7. What the exact certificate proves

Run:

```bash
python research_round14/audit/certificates/run_audit.py
```

The audited run reports `PASS`. Its exact checks cover the Catalan induction constants and Pauli convention; an independent rational physical calculation of \(\gamma=10/27\); the seed partial-transpose eigenspaces, bounded witness and limiting rational constants; finite hypergeometric and subcode-ratio identities; and formal entropy-polynomial and selection-bonus equalities. All-length claims use the analytic proofs above, not a finite sample of \(n,k,p\). No floating-point diagnostic is used as a theorem.

**NOT IMPLIED:** a new effective capacity interval; a closed same-shell converse; universal sufficiency of the fixed \(\{I,F\}\) registry; a small-reflected-entropy normal form for maximizers; degradability or tilted additivity from a small flag; exact branchwise error correction from shell-average error; or failure of F from the NPT examples.

## 8. Final root spotchecks: original-maximizer bridge and entropy window

### 8.1 I20a--I20b need only the original maximum class

Let \(\tau_*\) maximize the original joint score. Assume a specified finite local list proves the center-shell comparison at this same input, with residual \(r_n+e_n\). The actual score inequalities, before maximizing anything else, give
\[
\begin{aligned}
b_n^{(2)}
&\le t_{\overline K^{\otimes2}}(\tau_*)
\le t_{\mathcal C_c^{\otimes2}}(\tau_*)+2\eta_n\\
&\le t_{\mathcal C_c}(\sigma_1)+t_{\mathcal C_c}(\sigma_2)
+r_n+e_n+2\eta_n\\
&\le t_K(\sigma_1)+t_K(\sigma_2)
+r_n+e_n+4\eta_n+4H(q)\\
&\le2a_n+r_n+e_n+4\eta_n+4H(q).
\end{aligned}
\tag{V17}
\]
The flag insertion at the joint upper comparison is one-sided, so no extra \(4H(q)\) is paid there. This proves I20a. It requires only the original maximizers to satisfy the assumed performance bound. It does not bound all center-shell maxima.

For the Gaussian flagged representation, replace \(2\eta_n\) by the joint \(6L_n\), and each local \(\eta_n\) by \(3L_n\). Exactly the same argument proves
\[
\boxed{\mathcal G_n\le r_n+e_n+4H(q)+12L_n
\le r_n+e_n+28\log(3n).}
\tag{V18}
\]
This verifies I20b without asserting that all Gaussian maximizers satisfy the comparison. The established conversion tails apply once the missing performance residual has its own effective accumulated tail.

### 8.2 T16--T17 are valid necessary entropy scales

For the iid physical channel write \(h=h_4(p)\) and \(c_n(\tau)=n-S(\tau)\). The general envelope (V13), before optimizing over \(c\), says
\[
\frac{t(\tau)}n\le1-\frac{c_n(\tau)}n,
\qquad
\frac{t(\tau)}n\le1-2h+3\frac{c_n(\tau)}n.
\]
For an exact or \(o(n)\)-nearoptimal sequence, the explicitly inherited \(a_n/n\to R(p)\) gives \(t(\tau_n)/n\to R(p)\). Rearranging the two displayed inequalities proves
\[
\boxed{
\liminf_n\frac{c_n(\tau_n)}n\ge\frac{R(p)-1+2h_4(p)}3,
\qquad
\limsup_n\frac{c_n(\tau_n)}n\le1-R(p).}
\tag{V19}
\]
The standard coherent-information coding theorem gives
\(R(p)=Q(\mathcal N_p)\ge\max\{0,1-h_4(p)\}\). The cited primary source was independently opened: Devetak, arXiv:quant-ph/0304127, Theorem 5's direct coding proof and Proposition 7. For \(0<h_4(p)<1\), (V19) consequently has lower bound \(h_4(p)/3>0\), as in T17.

For original two-block maxima, the domain distinction is handled lawfully:
\(2a_n\le b_n^{(2)}\le a_{2n}\). The upper inequality embeds \(A_n\otimes A_n\) as a subcode of the complete \(A_{2n}\), rather than equating the domains. Squeezing proves \(b_n^{(2)}/(2n)\to R(p)\), so the same entropy window holds with physical length \(2n\). These are asymptotic necessary conditions. Neither the inherited singlet-rate limit nor the cited direct coding theorem supplies the effective block threshold needed for the final fusion residual.

### 8.3 Explicit calibration errors and high-entropy comparisons

A71 uses the binomial probability at parameter \(u=k/n\): it is a mode and lies between \(1/(n+1)\) and one. Thus
\(nh_2(u)-\log(n+1)\le\log\binom nk\le nh_2(u)\), including \(k=0,n\) by deterministic endpoint distributions. This verifies the final constants
\[
0\le h_4(k/n)-\delta_{\Omega_n,k}/n\le5\log(n+1)/n,
\]
\[
|t_{\mathcal C_{n,k}}(\Omega_n)/n-(1-2h_4(k/n))|
\le8\log(n+1)/n.
\tag{V20}
\]
For iid noise the corresponding bounds are \(2c_n/n\) and \(3c_n/n\), uniformly in \(p\). At \(|k/n-p|\le1/n\), \(p\in[p_-,p_+]\Subset(0,1/4)\), and \(n\ge2/p_-\), the additional derivative error is at most \(\log(6/p_-)/n\), and twice that for the score. These checks validate A72--A75 including their parameter range.

The same entropy-deficit identity also yields a valid explicit high-entropy-class comparison. Put \(\epsilon=2\log d_n-S(\tau)\). For any two shells \(k,\ell\), their product physical error entropy is \(H_k+H_\ell\); the envelope gives
\[
t_{k\ell}(\tau)\le2n+6c_n+3\epsilon-2(H_k+H_\ell),
\]
whereas the two fixed local \(\Omega_n\) scores sum to at least
\(2n-2c_n-2(H_k+H_\ell)\). Therefore
\[
t_{k\ell}(\tau)\le t_k(\Omega_n)+t_\ell(\Omega_n)+8c_n+3\epsilon.
\tag{V21}
\]
It also holds for iid channels and common-input flagged averages. It supplies an effective comparison only when \(\epsilon\) has a suitable explicit sublinear scale. The necessary window (V19) instead forces an extensive entropy deficit on positive-rate nearoptimizers. Thus (V21) is a proved paid class, not an unproved coverage theorem.

**Final freeze:** all focused audit items above are PASS with the stated scopes; F, its effective fixed-density physical residual, and final tight rate are OPEN. No numerical diagnostic is promoted to an all-input theorem.


\clearpage

# 主控一手文献核查与导入边界

检索和核查日期：2026-10-20。四分支各自的 LITERATURE.md 列出其完整来源。此表只补充主控实际阅读并用于本轮整合的来源，以及最容易误用的技术范围。不是穷尽式优先权检索；本轮不声明相关一般工具为原创。

| 来源 | 实际核查位置与使用 | 没有导入的结论 |
|---|---|---|
| Nathan Ross, *Fundamentals of Stein's method*, [arXiv:1109.1880](https://arxiv.org/pdf/1109.1880), Probability Surveys 8 (2011), DOI 10.1214/11-PS182 | 主控读取原 PDF 的 Lemma 2.5(2)，正态 Stein 解的二阶导数因子至多二；R7 的第三绝对矩估计由此逐项另行推导 | Theorem 3.2 原文含第四矩项，不能把它误引为本轮的第三矩公式；计数的 Wasserstein 近似也不是总变差近似 |
| I. Devetak, *The private classical capacity and quantum capacity of a quantum channel*, [quant-ph/0304127](https://arxiv.org/pdf/quant-ph/0304127) | Theorem 5、其直接编码证明和 Proposition 7：coherent information 可达与正则化容量公式；T13 只计算单 qubit 最大混合输入的 \(1-h_4(p)\) | 正则化公式不提供本题的有效块长；未把量子容量与 Holevo 经典容量混为一谈 |
| I. Devetak and A. Winter, *Distillation of secret key and entanglement from quantum states*, [quant-ph/0306078v1](https://arxiv.org/html/quant-ph/0306078v1) | Theorem 10：单向 hashing inequality；作为操作方向和已知可达率的独立校准 | 单向与双向可达集合没有被等同；不以该定理替代 singlet 极限的历史归约 |
| B. Schumacher and M. D. Westmoreland, *Optimal signal ensembles*, [quant-ph/9912122v1](https://arxiv.org/html/quant-ph/9912122v1) | Sections 3--5，信息半径与最佳平均输出；B 独立推导其在指定 Bob 线性化中的精确作用 | \(2\chi(K)\) 是该松弛的值，不能把它当成本题倾斜目标的相同最优值 |
| P. Faist and S. Khatri, *Maximum channel entropy principle and microcanonical channels*, [2508.03994v1](https://arxiv.org/html/2508.03994v1) | 分别检查 Theorem 6.1 的一般信道 CP-order postselection 与 Theorem 6.8 的指定 iid 纯化输入、单拷贝热化 | 不将整个论文误称为仅研究 iid 输入；也不将单拷贝热化或 CP 支配直接读作本题全局有符号熵补偿 |
| O. Fawzi, J. Kochanowski, C. Rouzé and T. Van Himbeeck, *Additivity and chain rules for quantum entropies via multi-index Schatten norms*, [2502.01611v2](https://arxiv.org/html/2502.01611v2) | Definitions 4.14--4.15 与 Theorem 4.16 的线性限制、任意辅助系统和 CB 范数乘法性 | 未证明规范纯化约束下的 \(2I_c-S\) 等于其中某个范数，故不导入倾斜得分可加性 |
| S. Dutta and T. Faulkner, *A canonical purification for the entanglement wedge cross-section*, [1905.00577](https://arxiv.org/pdf/1905.00577) | 原 PDF Section 2，规范纯化、参考边缘转置、reflected entropy 及 \(I\le S_{\rm ref}\) 的一般有限维证明 | 本题没有 holography、几何态、Markov 或小 reflected entropy 假设；C 的界由基本熵公式重新推导 |
| G. Smith and J. A. Smolin, *Additive extensions of a quantum channel*, [0712.2471v1](https://arxiv.org/html/0712.2471v1)；F. Kianvash, M. Fanizza and V. Giovannetti, *Bounding the quantum capacity with flagged extensions*, [2008.02461v2](https://arxiv.org/html/2008.02461v2) | 旗标扩展、适用的退化／可加前提；本轮旗标损失另以完整参考条件互信息精确支付 | 未证明实际重量层退化，未将低熵旗标视作免费输入适应或自动 single-letter 化 |

关于 coupling 的检索还检查了 [arXiv:1303.3235](https://arxiv.org/abs/1303.3235)、[1901.07530](https://arxiv.org/abs/1901.07530) 的摘要，以及 [2509.19598v1](https://arxiv.org/html/2509.19598v1) 的 Theorem I.1。它们通常优化联合耦合熵。本轮比较使用的是差分变量 \(QP^\dagger\) 的熵，不是同一个优化目标，也不是 KL 正则化运输代价。本轮无需声称或求解最优差分熵耦合，显式嵌套支持耦合已经足够。

跨统计力学、算子空间和连续变量的检索改变了研究对象的表示，但没有消除其量子优化约束。真正导入的工具只在上述明确范围内使用；本轮新推导、独立核查和开放桥梁分别列于各证明章及最终审查。外部原文仅作链接索引，不将未经许可的论文全文重新打包。


\clearpage

# A branch primary-source review and scope

Search date: 2026-10-20. Searches covered quantum weight/shadow enumerators, SU(2) covariant channels and semiclassical limits, permutation-invariant optimization, reference-frame/noiseless-subsystem methods, quantum statistical ensembles, and PPT/reduction methods. The list records material actually retrieved, not an exhaustive novelty review. All project-specific conclusions in PROOFS.md are derived there rather than imported by analogy.

1. **Eric M. Rains, Quantum Weight Enumerators**, arXiv:quant-ph/9612015v1, https://arxiv.org/pdf/quant-ph/9612015. Read definitions and Theorems 2, 3, 4, 7, 8. The paper provides Pauli-weight bilinear enumerators, partial-trace identities and MacWilliams duality. These are useful consistency conditions for a code's compressed errors. They do not give the von Neumann entropy of the full error Gram or a same-input tilted-score factorization. No exact-distance bound is imported as an average shell-noise capacity converse.

2. **Tommaso Aschieri, B\latinchar{ł}a\latinchar{ż}ej Ruba, Jan Philip Solovej, SU(2)-equivariant quantum channels: semiclassical analysis**, arXiv:2404.04133, https://arxiv.org/pdf/2404.04133. Read introduction, representation preliminaries and Appendix A, in particular Lemma A3 and Corollary A4. Its controlled semiclassical maps are between irreducible SU(2) carriers. The present channels retain exponentially large permutation multiplicities, on which SU(2) is trivial. Therefore those semiclassical entropy approximations cannot simply replace the multiplicity channels in (A15).

3. **Bjarne Bergh and Marco Parentin, Permutation Invariant Optimization Problems in Quantum Information Theory: A Framework for Channel Fidelity and Beyond**, arXiv:2604.27040v1, https://arxiv.org/html/2604.27040v1. Read Sections III.1--III.4, Corollary III.8, Theorem III.10 and the introduction's scope of the symmetric seesaw method. Its block-algebra algorithms apply to permutation-invariant variables; the coding seesaw restricted to invariant codes gives lower bounds. An arbitrary maximizing input in the complete singlet multiplicity space is not permutation invariant, and twirling it is not justified by the nonconcave tilted objective. The paper supports exact covariant operations and small invariant seed computations, not a global symmetry reduction of our input optimization.

4. **Stephen D. Bartlett, Terry Rudolph, Robert W. Spekkens, Reference frames, superselection rules, and quantum information**, arXiv:quant-ph/0610030v3, https://arxiv.org/pdf/quant-ph/0610030. Read the collective-rotation irreducible/multiplicity distinction. It motivates the exact subsystem decomposition used in A2--A3: irrep carriers are symmetry degrees of freedom, while the protected quantum data live in multiplicities. The sharp reference-leakage optimization over the particular singlet bipartition is reconstructed explicitly in A3; it is not claimed to follow from a generic small-carrier heuristic.

5. **Micha\latinchar{ł} Horodecki and Pawe\latinchar{ł} Horodecki, Reduction criterion of separability and limits for a class of protocols of entanglement distillation**, arXiv:quant-ph/9708015, https://arxiv.org/abs/quant-ph/9708015 and Phys. Rev. A 59, 4206 (1999). Primary abstract and original reduction-map provenance checked. A5 gives its own short CP-transpose and log-monotonicity proof of the implication used. PPT of the one-error complement is not promoted to entanglement breaking, degradability, or tilted additivity.

6. **Shun Watanabe, Private and Quantum Capacities of More Capable and Less Noisy Quantum Channels**, arXiv:1110.5746, https://arxiv.org/abs/1110.5746. Primary abstract distinguishes zero quantum capacity of the complement (more capable) from zero private capacity (less noisy). This distinction prevents the PPT-complement observation in A5 from being used as an automatic single-letter or tilted-additivity theorem. No such capacity theorem is required by our proofs.

7. **Graeme Smith and John A. Smolin, Additive Extensions of a Quantum Channel**, arXiv:0712.2471, https://arxiv.org/html/0712.2471v1. The flag-extension framework is the primary background for A1 and A4. Their useful capacity upper bounds require additional additivity/degradability hypotheses; our location and weight flags are instead charged directly by the full-reference conditional mutual information in (A4), without assuming such hypotheses.

8. **G. Vidal and R. F. Werner, A computable measure of entanglement**, arXiv:quant-ph/0102117v1, https://arxiv.org/pdf/quant-ph/0102117, Phys. Rev. A 65, 032314 (2002). Read the negativity definition, trace-norm characterization and Section II's local-manipulation argument. A7 directly derives the specific pinching and tensor trace-norm inequalities required for the actual error environment. The negativity is used only to certify failure of a PPT-based mechanism and a distance from PPT; it is not substituted for the Umegaki leakage or for the target tilted-score comparison.

9. **Göran Lindblad, Completely positive maps and entropy inequalities**, Communications in Mathematical Physics 40, 147--151 (1975), https://doi.org/10.1007/BF01609396. The primary publisher abstract explicitly states monotonicity of quantum relative entropy under trace-preserving completely positive maps; the full publisher article is access restricted. A8 uses that standard theorem twice, on the same two physical inputs under the channel and its actual complement. It derives the entire flat-subspace calibration and all finite-length errors explicitly, without changing to a BS or other relative entropy. The reference physical maximally mixed state is not incorrectly treated as a lawful logical code input.

Failed HTML access for older Rains and SU(2) entries was followed by successful primary-PDF retrieval. Broad search hits about classical/Holevo capacity or unverified ensemble-equivalence claims were not used to infer the quantum tilted bound.


\clearpage

# B: primary literature audit and its exact usable scope

Research date: 2026-10-20. The search covered operator spaces, quantum probability, statistical mechanics, entropy-production methods, signal-ensemble geometry, and canonical purification. Entries distinguish a theorem whose assumptions were inspected from a connection identified only at abstract level. No result below is silently imported as the missing finite signed compensation theorem.

## 1. Information radius: a usable theorem and a proved obstruction

**Benjamin Schumacher and Michael D. Westmoreland, “Optimal signal ensembles,”** [quant-ph/9912122v1](https://arxiv.org/html/quant-ph/9912122v1), Sections 3-5, especially equations (8), (17), and (19). The full relevant argument was read.

For finite-dimensional output ensembles, the optimized Holevo quantity equals a minimum relative-entropy radius. An optimal mean output has maximal support and is a radius center. The paper uses the identity expressing the ensemble-average divergence to another state as its Holevo quantity plus the mean-output divergence.

This is directly applicable to B29-B34. It identifies the proposed one-Bob-state cross-entropy relaxation exactly as \(2\chi(K)\). B35-B41 then prove an extensive relaxation gap for the actual complete singlet channel on a whole positive-rate interval. This does not concern the regularized classical capacity, and does not obstruct every variational entropy method.

## 2. Quantum Brascamp-Lieb duality: a precise dictionary, not the desired inequality

**Mario Berta, David Sutter, and Michael Walter, “Quantum Brascamp-Lieb Dualities,”** [1909.02383v3](https://arxiv.org/html/1909.02383v3), Theorem II.1 and Fact II.2. The statements and proof were inspected.

Theorem II.1 assumes positive reference operators and positive coefficients, and makes a relative-entropy inequality for positive trace-preserving maps equivalent to a trace-exponential inequality. This supplies a genuine noncommutative dual language. It does not prove its best constant for our physical kernels.

The target \(2I_c-S\) has signed entropy terms and a reference constrained to purify the input. A valid application must preserve those features or account for every relaxation. B29-B41 show that one seemingly natural choice of optimization order instead yields a macroscopically loose Holevo-radius quantity. Coupled reference choices and a dual retaining the signed structure remain possible.

## 3. Multi-index operator norms: check the free auxiliary and linear constraints

**Omar Fawzi, Jan Kochanowski, Cambyse Rouzé, and Thomas Van Himbeeck, “Additivity and chain rules for quantum entropies via multi-index Schatten norms,”** [2502.01611v2](https://arxiv.org/html/2502.01611v2), Theorems 4.11, 4.13, 4.16; Definitions 4.14-4.15. These statements and their nearby explanations were inspected.

The paper proves multiplicativity of specified completely bounded multi-index norms for CP maps, sequential-composition bounds, and versions under linear input constraints. The restricted state space imposes
\[
(\otimes_i\mathcal N_i)(\operatorname{Tr}_E\rho)
  =(\otimes_i\tau_i)\operatorname{Tr}\rho,
\]
and the norm maximizes over an arbitrary auxiliary \(E\).

This is promising for a correctly formulated shell-kernel bound. It does not identify the \(2I_c-S\) optimization, or its canonical-purification constraint, with one of those CB norms. Discarding that distinction could change the optimizer problem. No tilted-objective additivity theorem was inferred from the paper.

## 4. Microcanonical channels: distinguish channel postselection from one-copy thermality

**Philippe Faist and Sumeet Khatri, “Maximum channel entropy principle and microcanonical channels,”** [2508.03994v1](https://arxiv.org/html/2508.03994v1), Theorems 6.1 and 6.8, Section 6 and nearby proofs. These statements were read, including the input and reduction scope.

Theorem 6.1 is a genuine general CP-order postselection theorem for permutation-invariant channels, involving reference filters, a de Finetti purification, fidelity factors, and polynomial prefactors. It is not merely a theorem about iid inputs.

Theorem 6.8 compares a one-copy averaged output, obtained from a specified full-rank iid purification input to an approximate microcanonical channel, with a thermal-channel output. Its hypotheses include input eigenvalue bounds and explicit microcanonical tolerances.

Neither conclusion currently gives our all-encoded-input signed score comparison. One-copy closeness cannot replace a global entropic estimate. CP domination alone is also insufficient to control the needed signed entropy. In Round14 the separately proved Pauli coupling and root's Stein transport yield direct all-input weight conversions; the hard within-shell quantum kernel is retained.

## 5. Quasifactorization: strong hypotheses that shell channels do not automatically satisfy

**Nicholas LaRacuente, “Quasi-factorization and Multiplicative Comparison of Subalgebra-Relative Entropy,”** [1912.00983v6](https://arxiv.org/html/1912.00983v6), Theorems 1.1 and 1.3 and their hypotheses. These statements were inspected.

The exact conditional-expectation inequality uses a commuting square. Multiplicative comparison of relative entropies requires explicit two-sided Loewner comparability, with constants depending on the comparison. Complete quasifactorization retains arbitrary auxiliary systems.

Our shell channels are not given as commuting conditional expectations, and distinct weight-shell Choi supports differ. The physical \(p>0\) Bob floor does not create a uniform floor for every shell, nor dimension-independent comparison constants. A new theorem identifying suitable algebras and controlling their actual constants would be needed before applying this machinery.

**Ángela Capel, Angelo Lucia, and David Pérez-García, “Quantum conditional relative entropy and quasi-factorization of the relative entropy,”** [1804.09525](https://arxiv.org/abs/1804.09525). This round inspected the abstract; no exact theorem from this source was used.

## 6. Conditional entropy power inequalities: an informative analogy with a missing channel dictionary

**Giacomo De Palma and Stefan Huber, “The conditional entropy power inequality for quantum additive noise channels,”** [1803.00470v2](https://arxiv.org/abs/1803.00470). This round inspected the primary abstract.

The result concerns additive noise and requires input and noise to be conditionally independent given the memory. Its Gaussian saturation and noise-interpolation perspective motivate looking for a finite fresh-noise identity. B17-B18 provide that identity directly for Pauli noise.

No bosonic Gaussian representation of the complete singlet multiplicity channel was established. Gaussianizing the classical total error count does not satisfy the channel assumptions of a bosonic EPI. The fresh conditional-information loss also has a signed joint-versus-local excess that the EPI analogy alone does not control.

## 7. Canonical purification and quantum correlation tradeoffs

**Souvik Dutta and Thomas Faulkner, “A canonical purification for the entanglement wedge cross-section,”** [1905.00577](https://arxiv.org/abs/1905.00577). The primary abstract and definition-level context were inspected; no holographic theorem was imported.

The entropy of one side of the canonical purification is reflected entropy. This identifies the quantity in C31 exactly; its elementary comparison with input mutual information is rederived in C32-C34. General singlet-channel inputs have no holographic, approximate Markov, or small-reflected-entropy-gap hypothesis.

**Masato Koashi and Andreas Winter, “Monogamy of entanglement and other correlations,”** [quant-ph/0310037](https://arxiv.org/abs/quant-ph/0310037). The primary abstract was reread this round. Its quantum-versus-classical correlation tradeoff motivates studying the actual ensemble Jensen gains in C29, but no bound on those specific gains was derived here.

**John A. Smolin, Frank Verstraete, and Andreas Winter, “Entanglement of assistance and multipartite state distillation,”** [quant-ph/0505038](https://arxiv.org/abs/quant-ph/0505038). The primary abstract was inspected. Its regularized assistance theorem and environment-assisted channel task do not provide a finite local witness without additional measurements/resources. The task and quantifiers differ from target F.

## 8. What the search changed

The literature supports retaining genuine conditional entropy, full auxiliary systems, and the original order of optimization. It suggests useful dual languages and canonical-purification bookkeeping, but does not supply the missing signed constant for fixed-density physical errors.

The rigorous new conclusions of this branch are a uniform finite-noise modulus, an actual-maximizer obstruction to one direct antidegradable anchor, and the precisely scoped extensive gap of one Bob-reference relaxation. The final global compensation inequality and its effective fusion tail remain unproved.


\clearpage

# C 分支一手文献核查与实际采用范围

本分支先检索原始研究论文，再构造本题的全参考比较。以下区分读到的原文、可用启发、实际导入结果与不能跨越的假设。公式 C1-C46 的本题推导在 `PROOFS.md` 自含给出；未把任何启发性类比记作已证明的物理补偿。这里不主张文献优先权。

## 1. 经典信息论：凹包分解与最优点的两个副本

Yong Geng, Chandra Nair, *The capacity region of the two-receiver vector Gaussian broadcast channel with private and common messages*, arXiv:1202.0097v1.

原文：[arXiv HTML](https://arxiv.org/html/1202.0097v1)。已核对 Section 2，特别是 Claim 3 的乘积信道互信息展开、Claim 5 的上凹包分解及其条件变量、Gaussian doubling 的独立性步骤。启发是把联合收益写成保留条件变量的精确式，再由最优性压紧。此文的辅助变量是经典条件变量，其 Markov 结构和 Gaussian 噪声的旋转闭合不可直接替换成量子记忆或 singlet 通道；本分支没有移植其因子化不等式。

检索记录：`turn648view0`、`turn650view3`。

## 2. 量子旗标扩展：辅助上界与原通道必须付差值

Farzad Kianvash, Marco Fanizza, Vittorio Giovannetti, *Bounding the quantum capacity with flagged extensions*, arXiv:2008.02461v2 (2022).

原文：[arXiv HTML](https://arxiv.org/html/2008.02461v2)。已读 Sections 2-3 及 Proposition 3.1；核查旗标混合信道定义及可降解性的充分条件。采用的结构是显式保留再忘掉经典标签。本题只用自证的差值 \(2I(R:Z|B)\)，逐个支付重量标签与 Pauli 耦合标签。不推断本题辅助通道可降解，也不从 coherent information 性质推出倾斜得分 \(2I_c-S\) 的可加性。

检索记录：`turn611view0`、`turn651view0`。

## 3. 统计力学：正则／微正则等价不能被当作全码范数界

Fernando G. S. L. Brandão, Marcus Cramer, *Equivalence of Statistical Mechanical Ensembles for Non-Critical Quantum Systems*, arXiv:1502.03263v1 (2015).

原文：[arXiv HTML](https://arxiv.org/html/1502.03263v1)。已核对 Theorem 1、Proposition 2 和 finite-correlation-length 假设。结果比较许多体态在小空间区域上的边缘，要求局部 Hamiltonian 与相关长度条件；本题需要对任意完整码输入、任意参考和 Bob 旁观系统一致成立。故未导入其定理。真正采用的是独立构造的固定重量 Pauli 耦合和条件熵账本；它无需热态或空间聚类假设。

检索记录：`turn611view1`、`turn630view2`、`turn651view2`。

## 4. 规范纯化、算子 Schmidt 与 reflected entropy

Souvik Dutta, Thomas Faulkner, *A canonical purification for the entanglement wedge cross-section*, arXiv:1905.00577v1 (2019).

原文：[arXiv PDF](https://arxiv.org/pdf/1905.00577)。已核对 PDF pp. 2、6 的规范纯化与 reflected entropy 定义，包括 Eqs. (1.1)-(1.3)、(2.1)-(2.4)。采用有限维 \(|\sqrt\tau\rangle\!\rangle\) 与 \(S(A_1R_1)\)；自证其参考边缘、算子 Schmidt 解释、\(I(A_1:A_2)\le S_{\rm ref}\) 与粗类预算。不采用 holographic area、半面积或 entanglement-wedge 假设，也未假定本题最大点的 reflected entropy 小。

检索记录：`turn620view1`、`turn651view1`。

## 5. 纠缠／经典相关的互补：优化 ensemble 与固定列表不同

Masato Koashi, Andreas Winter, *Monogamy of Entanglement and Other Correlations*, arXiv:quant-ph/0310037v1 (2003; journal 2004).

原文：[arXiv PDF](https://arxiv.org/pdf/quant-ph/0310037)。已核对 Theorem 1、测量优化的 \(I^{\leftarrow}\) 定义和证明的纯化／ensemble 步骤。该恒等式连接纠缠形成与互补系统的优化经典相关。它说明本题的负向 Holevo／CMI 项应被保留，却未给固定 \(I,F\) 平方根列的逐实例高性能保证。未用优化测量的结论代替可计算有限列表，更未把它变为协议的免费通信。

检索记录：`turn648view1`、`turn650view0`。

## 6. 纠缠辅助：正则化存在性不能替代单块、噪声加权见证

John A. Smolin, Frank Verstraete, Andreas Winter, *Entanglement of assistance and multipartite state distillation*, arXiv:quant-ph/0505038 (2005).

原文：[arXiv PDF](https://arxiv.org/pdf/quant-ph/0505038)。已核对 Theorem 1、Section III 的多副本辅助协议及 Section IV 的 channel-with-helper 应用。其最优正则化辅助率为两个边缘熵的较小者，但允许第三方测量与宣布结果，并取渐近多副本极限。本题没有该免费 helper，目标又是实际噪声后的 \(2I_c-S\)。因此此定理只作为避免误用的边界；本分支不把它导入单块固定列表比较。

检索记录：`turn630view1`、`turn648view2`。

## 7. 纯态 ensemble 分类：只核对到元数据和摘要

L. P. Hughston, R. Jozsa, W. K. Wootters, *A complete classification of quantum ensembles having a given density matrix*, Physics Letters A 183 (1993), 14-18.

原始出版社：[DOI 页面](https://www.sciencedirect.com/science/article/pii/0375960193908809)。出版社全文访问返回 403；仅核对书目信息与摘要，未宣称完整审阅其证明。C22-C24 的固定列 ensemble 身份 \(\sum_j\sqrt\omega U|j\rangle\langle j|U^\dagger\sqrt\omega=\omega\) 独立自证，不依赖导入该分类定理。尤其不允许把任意 ensemble 的存在性误写成已找到噪声下的局部最优输入。

检索记录：`turn618search0`；访问限制 `turn619view1`。

## 8. 可实际继承的结构与剩余文献缺口

本分支继承的共同逻辑是：精确条件熵账本、明确可计算的固定纯态 ensemble、完整混态参考和 paid flag transfer。未发现能直接证明实际中心重量通道对全部原始联合最大点的 C43 补偿的已核验定理。

后续检索若围绕 reflected entropy、assistance、凹包或统计决策继续展开，必须回答固定有限列表在**实际加权物理信道**中的表现；仅有 ensemble 存在性、Gaussian 表示、边缘熵相近、平均错误或低熵标签，都不足以补齐这个缺口。


\clearpage

# D branch primary literature and exact scope

Search and inspection date: 2026-10-20. Searches covered flagged channels, conditional entropy continuity, quantum statistical ensembles, channel-capacity continuity, and transport/coupling comparisons. The proofs in PROOFS.md are self-contained reconstructions for the present finite Pauli model. No priority claim is made; a search does not establish novelty.

## 1. Flagged extensions

Graeme Smith and John A. Smolin, *Additive Extensions of a Quantum Channel*, arXiv:0712.2471v1.

Primary text inspected: https://arxiv.org/html/0712.2471v1 , Section II, Theorem 3; Section III-A, Lemma 4 and equations (9)--(13).

Relevant content: tracing out a flag recovers the original convex mixture, and flagged mixtures of degradable branches admit a degrading map. The source explicitly optimizes one common input before bounding by separate branch optima. Our D1 flag identities do not require degradability. Our actual fixed-weight branches have not been proved degradable; importing the source's single-letter quantum capacity conclusion would therefore be unjustified. Even coherent-information additivity would not establish tilted-score additivity, as Round13's erasure benchmark shows.

Farzad Kianvash, Marco Fanizza and Vittorio Giovannetti, *Bounding the Quantum Capacity with Flagged Extensions*, arXiv:2008.02461v2; Quantum 6, 647 (2022).

Primary text inspected: https://arxiv.org/html/2008.02461v2 , Introduction, Sections 3--5, and Section 7.

Relevant content: sufficient degradability conditions for flagged mixtures, including Pauli channels, and the possibility of extensions of tensor powers. Section 7 explains that optimizations and Kraus choices remain nontrivial. We use flagging as a finite entropy comparison, not as a claim that coarse error-weight flags satisfy those degradability conditions or close the capacity.

## 2. Continuity and tensor spectators

Debbie Leung and Graeme Smith, *Continuity of Quantum Channel Capacities*, arXiv:0810.4931v2; Communications in Mathematical Physics 292, 201--215 (2009).

Primary PDF inspected: https://arxiv.org/pdf/0810.4931 , Section III, Theorem 11; Section IV, Lemma 12; regularized coherent-information formula in Theorem 6.

Relevant content: a telescoping argument bounds output entropy changes linearly in the number of uses, uniformly over a complete reference, and transfers such bounds to regularized capacities. D2/D7 use the same logical need for spectator-uniform estimates, but obtain their one-step estimate by a classical coupled-error mark and controlled receiver unitaries. They do not assume diamond closeness; D9.3 shows a case where that distance tends to its maximum.

Koenraad Audenaert, Bjarne Bergh, Nilanjana Datta, Michael G. Jabbour, Angela Capel and Paul Gondolf, *Continuity Bounds for Quantum Entropies Arising from a Fundamental Entropic Inequality*, arXiv:2408.15306v3.

Primary text inspected: https://arxiv.org/html/2408.15306v3 , Introduction and Section 2.

Relevant content: entropy and conditional-entropy continuity, including the case of a shared conditioning marginal. These results are useful if a later candidate witness is given only approximately. They are not a substitute for our coupled-unitary identity, and no small trace distance of an entire microcanonical and canonical channel is assumed.

## 3. Statistical-mechanical ensemble equivalence: a useful warning

Fernando G. S. L. Brandao and Marcus Cramer, *Equivalence of Statistical Mechanical Ensembles for Non-Critical Quantum Systems*, arXiv:1502.03263v1.

Primary text inspected: https://arxiv.org/html/1502.03263v1 , Theorem 1, Proposition 2, and Section III.

Relevant content: finite correlation length and finite-range assumptions give local-state equivalence on restricted regions; Section III explicitly distinguishes this from global closeness. The arbitrary high-rank singlet encodings in the present capacity problem have not been shown to satisfy those spatial assumptions. We therefore do not import its local-state theorem as a global reference-preserving capacity converse. Our D4 equivalence is a uniform comparison of a specified entropic functional, proved directly by error coupling.

Hal Tasaki, *On the Local Equivalence between the Canonical and the Microcanonical Distributions for Quantum Spin Systems*, arXiv:1609.06983.

Primary abstract inspected: https://arxiv.org/abs/1609.06983 . The attempted HTML version did not load, so no detailed theorem from it is used. Its local-state and high-temperature setting reinforces the scope distinction above, but contributes no assumed step to our proof.

## 4. What these sources do not resolve

None of these primary results proves a signed finite comparison between the true two-block shell optimum and two legal local inputs on the complete singlet multiplicity space. The all-input error-layer transport theorem removes one common-input relaxation cost, but the same-shell cross-block quantity remains a separate unknown. Neither a small flag, statistical-mechanical terminology, nor a continuity modulus gives its effective blocklength tail.

## 5. Second-pass primary sources and exact imported statements

Nathan Ross, *Fundamentals of Stein's Method*, arXiv:1109.1880v1.

Primary PDF inspected: https://arxiv.org/pdf/1109.1880 , Proposition 2.4, Lemma 2.5(2), printed pages 8--9, and the following independent-sum section.

The specific imported statement is the normal Stein solution bound \(\|f_h''\|_\infty\le2\|h'\|_\infty\). Root and D directly derive the third-moment Wasserstein estimate used in this round. The source's different fourth-moment Theorem 3.2 is not misidentified as that estimate. This classical approximation acts on the error-count coordinate only; it supplies no bosonic Gaussian-channel optimizer theorem.

Benjamin Schumacher and Michael D. Westmoreland, *Relative Entropy in Quantum Information Theory*, arXiv:quant-ph/0004045v1.

Primary PDF inspected: https://arxiv.org/pdf/quant-ph/0004045 , Section 4, maximal-distance characterization and equations (44)--(52), especially the minimax relative-entropy radius in (52).

This supports the one-use Holevo information radius used in B's exact identity \(U(K)=2\chi(K)\). B also reconstructs the necessary finite-dimensional argument. The old text's subsequent additivity discussion is not imported as a current theorem, and one-use Holevo information is not identified with regularized classical capacity. The actual singlet extensive gap is established by the independent entropy argument, not assumed from the radius formula alone.

Michal Horodecki and Pawel Horodecki, *Reduction Criterion of Separability and Limits for a Class of Protocols of Entanglement Distillation*, arXiv:quant-ph/9708015v3.

Primary PDF inspected: https://arxiv.org/pdf/quant-ph/9708015 , reduction criterion and Appendix A's decomposition of the reduction map through transposition.

For the exact one-error complement, A/B/D use the directly checked CP map \(\mathcal R\circ T\), whose Choi matrix is \(I-F\succeq0\), to derive \(\rho_{RE}\preceq I_R\otimes\rho_E\) from PPT. This gives its conditional-entropy consequence. The positive-density shells are independently shown NPT; no PPT simplification is carried to them from the one-error theorem.

Reinhard F. Werner, *Optimal Cloning of Pure States*, arXiv:quant-ph/9804001v1.

Primary PDF inspected: https://arxiv.org/pdf/quant-ph/9804001 , equation (3.3), its trace-preserving normalization, and the reduced-clone visibility formula.

At \(d=2,N=1,M=2\), the map is exactly \((2/3)P_{\rm sym}(X\otimes I)P_{\rm sym}\). B's direct marginal calculation then proves antidegradability at total-Pauli probability \(p=1/4\). Optimality of cloning is not needed in the audit; only the explicit CP two-output extension and its identical marginals are used.

Igor Devetak, *The Private Classical Capacity and Quantum Capacity of a Quantum Channel*, arXiv:quant-ph/0304127v6.

Primary PDF independently inspected: https://arxiv.org/pdf/quant-ph/0304127 , Theorem 5, its direct coding proof, and Proposition 7.

These supply the standard coherent-information achievable rate and its regularized identification with unassisted quantum capacity. The audited consequence is \(Q(\mathcal N_p)\ge\max\{0,1-h_4(p)\}\), combined with the explicitly inherited singlet-rate limit in the root's entropy-window argument. No new achievable coding theorem or effective singlet blocklength threshold is inferred from this source. The operational identification of the historical noisy-EPR task remains an inherited premise, not something re-proved by this citation.
