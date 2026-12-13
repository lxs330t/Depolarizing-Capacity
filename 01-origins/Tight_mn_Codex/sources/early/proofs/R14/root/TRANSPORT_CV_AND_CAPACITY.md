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
