# 主控：真正近最优输入的信息响应窗口

本章将本轮机制接回原目标。这里最重要的是一个必要结构定理；它依赖明确继承的操作极限，不提供尚缺的有效收敛速度。A、B、D 已分别独立核对其基础逻辑。所有 logarithm 为 base2。

## W1. 模型与三种不同的极限

\[
\mathcal N_p=(1-p)\operatorname{id}+(p/3)\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\quad
A_n=M_{n,0},\quad K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\]
偶数 \(n\)，完整 singlet multiplicity \(d_n=\mathrm{Cat}_{n/2}\)。\(R\) 是输入完整纯化，\(E\) 是真实完整互补。定义
\[
\ell_p(\tau)=I(R:E_p),\quad I_p(\tau)=I_c(\tau,K_{n,p}),\quad
t_p(\tau)=2I_p(\tau)-S(\tau)=I_p(\tau)-\ell_p(\tau).
\tag{W1}
\]
\[
a_n(p)=\max_{\tau\in\mathcal S(A_n)}t_p(\tau),\quad
b_n(p)=\max_{\tau\in\mathcal S(A_n\otimes A_n)}t_{K_{n,p}^{\otimes2}}(\tau),
\quad\mathcal G_n=b_n-2a_n.
\tag{W2}
\]
继承而未在本轮重新证明的历史前提是
\[
R(p)=\sup m/n=Q(\mathcal N_p)=\lim_{n\to\infty}a_n(p)/n.
\tag{W3}
\]
标准 quantum coding theorem 的正则化公式为
\[
Q(\mathcal N_p)=\sup_{L\ge1}\frac1L\max_{\rho\text{ on }(\mathbb C^2)^{\otimes L}}
I_c(\rho,\mathcal N_p^{\otimes L}).
\tag{W4}
\]
它给出每个有限块输入的严格上界 \(I_c(\rho,\mathcal N_p^{\otimes L})\le LQ\)，即使输入位于 singlet 或跨块相关也成立。W4 是已知定理，非本轮新证明；一手依据 Devetak, arXiv:quant-ph/0304127, Theorem5、Proposition7，及 Leung--Watrous arXiv:1510.01366v4 Eq.(8)。W3 是本项目特定 singlet reduction 的另一个前提，不能用 W4 自动代替其证明。

定义非负的、目前没有显式收敛模量的误差
\[
\Delta_n(p)=nQ(\mathcal N_p)-a_n(p)\ge0,\qquad \Delta_n(p)=o(n).
\tag{W5}
\]
三个概念必须分开：固定 \(n\) 的高噪声展开、固定 \(p\) 的大 \(n\) 近最优序列、以及具有可累计误差的有效 fusion 定理。只有第三个可直接闭合最终有限误差 tight bound。

## W2. 任意原近最优输入都具有零泄漏率与确定的熵率

设 \(\tau_n\) 满足 \(t_p(\tau_n)\ge a_n(p)-\epsilon_n\)，其中 \(\epsilon_n=o(n)\)。由 W1、W4，
\[
0\le\ell_p(\tau_n)=I_p(\tau_n)-t_p(\tau_n)
\le nQ-a_n+\epsilon_n=\Delta_n+\epsilon_n.
\tag{W6}
\]
同时 \(S(\tau_n)=t_p(\tau_n)+2\ell_p(\tau_n)\)，故
\[
nQ-\Delta_n-\epsilon_n\le S(\tau_n)
\le nQ+\Delta_n+\epsilon_n.
\tag{W7}
\]
因此
\[
\boxed{\ell_p(\tau_n)/n\longrightarrow0,\qquad
S(\tau_n)/n\longrightarrow Q(\mathcal N_p),\qquad
\frac{n-S(\tau_n)}n\longrightarrow1-Q(\mathcal N_p).}
\tag{W8}
\]
这把 Round14 的熵亏损必要区间收紧为精确的必要渐近熵率。它不假设平坦输入、不要求精确纠错、不对全部编码分类。它也不意味着低秩：熵率确定仍允许远大于 \(2^{S(\tau_n)}\) 的秩。

两块原近最优点完全相同地处理，物理长度改为 \(L=2n\)。由合法产品嵌入 \(A_n\otimes A_n\hookrightarrow A_{2n}\)，有 \(2a_n\le b_n\le a_{2n}\)，所以 \(b_n/(2n)\to Q\)。定义 \(\widehat\Delta_{2n}=2nQ-b_n=o(n)\)，W6--W8 对该类继续成立。这里没有把联合优化域替换成任意 \(A_{2n}\)。

## W3. 互补 reduction 在真正近最优类上的损失

采用 Bell 环境 \(E_p=E_1^nE_2^n\)，其中 \(E_1^n\) 恰为 \(\mathcal N_q^{\otimes n}\) 输出，\(q=f(p)\)。定义
\[
C_p=I(R:E_2^n\mid E_1^n).
\]
互信息链式法则给精确分解
\[
\boxed{\ell_p=I(R:E_1^n)+C_p=I(R:B_q)+C_p.}
\tag{W9}
\]
于是
\[
0\le C_p\le\ell_p\le\Delta_n+\epsilon_n,\qquad
0\le I(R:B_q)\le\Delta_n+\epsilon_n.
\tag{W10}
\]
特别在真正近最优序列上，\(C_p=o(n)\)。因此，平坦 singlet 或 \(\Omega_4\) 产品族上广延的 discarded-half 缺陷不是该近最优类的反例：W8--W10 已排除了它们。这是本轮对研究主线的一次实质筛选。

W10 不是完整态可恢复的 trace-distance 结论。即使 \(C_p=\sqrt n\) 也符合 \(o(n)\)，常见 recovery 保真度下界仍可能趋零。它也不说明经典历史或固定大小的 quantum memory 足以模拟该类；本轮 B 定理选择对任意大辅助系统一致的熵不等式，正是为避免这种额外要求。

## W4. 响应面积集中在一个真实、可描述的噪声窗口

设 \(s(u)=-\ln(1-4u/3)\)，\(0<p<1/4\)，\(q=f(p)>p\)。固定输入 \(\tau_n\)，令
\[
\mathcal J_n(s;\tau_n)=\sum_{j=1}^n\kappa_j(s;\tau_n)\ge0.
\tag{W11}
\]
B 分支已证明
\[
\ell_u-\ell_v=\int_{s(v)}^{s(u)}\mathcal J_n(s)\,ds,
\qquad \int_0^\infty\mathcal J_n(s)\,ds=2S(\tau_n).
\tag{W12}
\]
由 W9、纯态互补 \(\ell_q=2S-I(R:B_q)\)，得到精确的窗口与窗口外面积：
\[
\begin{aligned}
\int_{s(p)}^{s(q)}\mathcal J_n(s)\,ds
&=2S-2\ell_p+C_p,\\
\int_0^{s(p)}\mathcal J_n(s)\,ds
+\int_{s(q)}^\infty\mathcal J_n(s)\,ds
&=2\ell_p-C_p\le2\ell_p.
\end{aligned}
\tag{W13}
\]
因此真正近最优序列满足
\[
\boxed{
\frac1n\int_{s(p)}^{s(f(p))}\mathcal J_n(s)\,ds\to2Q(\mathcal N_p),\qquad
\frac1n\left[\int_0^{s(p)}+\int_{s(f(p))}^{\infty}\right]\mathcal J_n(s)\,ds\to0.
}
\tag{W14}
\]
这不是预先假设一个 GEXIT 曲线，而是从原目标最优性、真实互补 reduction 和精确熵流推出的必要响应形状。它预言：对于一个为噪声 \(p\) 近最优的输入，较低噪声下有一段零归一化泄漏的区域；在较高的对偶噪声 \(f(p)\) 后，Bob 的参考互信息也已成为次线性。中间窗口的具体形状、宽度及多块可实现性仍未知，不宣称跳变紧贴 \(p\)。

B 的实际权重比较给
\[
\left(1+\frac1{4(1-u)}\right)\sum_j I(R:B_j\mid B_{\bar j})_u
\le\mathcal J_n(s(u))
\le\left(1+\frac3{4u}\right)\sum_j I(R:B_j\mid B_{\bar j})_u.
\tag{W15}
\]
所以 W14 同时限制该自然条件信息的积分。它不要求保存指数大条件态，但仍保留了任意大的量子条件系统。

## W4b. 已证约束允许的曲线带，与尚缺的可实现性

令 \(q=f(p)\)、\(\Delta h=h_4(q)-h_4(p)>0\)。对任意固定输入及 \(p\le u\le q\)，D9 的斜率界和 W9 给非渐近约束
\[
\max\{0,\,2S-\ell_p-n[h_4(q)-h_4(u)]\}
\le\ell_u\le
\min\{2S,\,\ell_p+n[h_4(u)-h_4(p)]\}.
\tag{W15a}
\]
下界使用 \(\ell_q=2S-\ell_p+C_p\ge2S-\ell_p\)，再从 \(q\) 向 \(u\) 退回已证的最大熵增量；上界使用从 \(p\) 到 \(u\) 的增量与 \(\ell_u\le2S\)。因此对真正近最优序列，
\[
\max\{0,2Q-[h_4(q)-h_4(u)]\}
\le\liminf_n\ell_u/n\le\limsup_n\ell_u/n
\le\min\{2Q,h_4(u)-h_4(p)\}.
\tag{W15b}
\]
设 \(x=[h_4(u)-h_4(p)]/\Delta h\)、\(\theta=2Q/\Delta h\)，归一化的必要带即
\[
\max\{0,\theta+x-1\}\le\ell_u/(n\Delta h)\le\min\{\theta,x\}
\tag{W15c}
\]
的渐近版本。图中的 \(\theta\) 为示意参数，绝不是计算出的容量。

![必要响应曲线带；阴影只表示已证熵与互补约束的允许区域，不表示其中每条曲线都能由实际输入实现。\(\theta\) 的两种取值仅用于展示约束几何。](assets/response_band.png){width=95%}

若粗上界 \(Q=\Delta h/2\) 饱和，必要带退化为唯一直线，整个窗口必须饱和熵坐标斜率。这并不预测该粗界等于最终容量。问题恰是：真实加权误差与非交换重数排除了必要带中的哪些曲线？独立解决这件事才会收紧 converse；画出必要带或重新优化所有抽象曲线本身不足以解决它。

## W5. 一个真实的全输入 converse，以及它丢掉了什么

同一物理最大混合参考下，令
\[
D_B(u)=D(\mathcal N_u^{\otimes n}(\rho)\Vert I/2^n),\quad
D_E(u)=D(\mathcal N_u^{c\otimes n}(\rho)\Vert\operatorname{diag}w_u^{\otimes n}).
\]
真正增加噪声使 \(D_E\) 单调增加、\(D_B\) 单调减少；Pauli 正交性给
\[
\ell_u=nh_4(u)-[n-S(\rho)]-D_E(u)+D_B(u).
\tag{W16}
\]
因此每个输入有 \(0\le\ell_q-\ell_p\le n[h_4(q)-h_4(p)]\)。对偶窗口的精确差分是
\[
\ell_q-\ell_p=n[h_4(q)-h_4(p)]-\Delta_E-\Delta_B,
\quad\Delta_E=D_E(q)-D_E(p)\ge0,\quad
\Delta_B=D_B(p)-D_B(q)\ge0.
\tag{W17}
\]
与 \(I_p+I_q=-C_p\) 联立，得到全输入、全块长公式
\[
\boxed{2I_p=n[h_4(f(p))-h_4(p)]-\Delta_E-\Delta_B-C_p.}
\tag{W18}
\]
从而无需枚举编码即可严格推出
\[
\boxed{Q(\mathcal N_p)\le B(p):=\tfrac12[h_4(f(p))-h_4(p)],\quad0\le p\le1/4.}
\tag{W19}
\]
对 \(1/4\le p\le3/4\)，\(f(p)\le p\)，\(\mathcal N_p\) 是其互补的后处理，故 antidegradable，\(Q=0\)。W19 不是本轮声称的文献最优上界；最新 area 文献已经给出同一函数的 stabilizer 版本并明确其不竞争最强已知界。本轮自包含推导给出不依赖 stabilizer、平坦输入或纠错分类的有限块版本及所有被舍去的非负项。

在真正近最优序列，\(I_p/n\to Q\)、\(C_p/n\to0\)，故 W18 进一步给
\[
\frac{\Delta_E+\Delta_B}{n}
\longrightarrow h_4(f(p))-h_4(p)-2Q(\mathcal N_p).
\tag{W20}
\]
这说明在正确的 nearoptimal 类上，剩余广延 slack 位于 Bob 的可区分性损失与完整环境的可区分性增益；不能继续把 \(C_p\) 的广延下界当成该类上的主猜想。W20 是解释性的精确接口，不是已控制右端未知最优值的新定理。要得到比 W19 更紧且可匹配的数值，仍需利用真实 \(K_n\) 的多体相容性，对这段熵流建立独立的定量约束，并构造相应饱和序列。

## W5b. 环境识别准备结构，不等于泄漏逻辑参考

由 W16 消去输入熵，得到另一个精确恒等式
\[
I_p=n[1-h_4(p)]+D_E(p)-D_B(p).
\tag{W20a}
\]
因此真正原近最优序列必须满足
\[
\frac{D_E(p)-D_B(p)}n\longrightarrow Q(\mathcal N_p)-[1-h_4(p)].
\tag{W20b}
\]
与此同时 W8 给 \(\ell_p/n\to0\)。两者毫不矛盾：\(D_E\) 比较的是“固定编码准备态”与“整个物理空间的最大混合态”所产生的环境输出；\(I(R:E)\) 比较的是环境与码内逻辑参考。环境可以分辨大家事先已知的准备结构，却仍难以分辨其中的逻辑量子信息。这解释了为何某些良好编码的环境熵降低或环境相干增加，不应一概视为有害泄漏。若超过 hashing 值的 rate 存在，必须由 W20b 的相对熵收缩差承载；该恒等式自身没有求出这个差的可行极值。

还可以将非有效条件改成一个有用但较松的有限判据。若已有任一认证容量上界 \(U(p)\)，则每个输入有
\[
\ell_p(\tau)\le nU(p)-t_p(\tau),\qquad
t_p(\tau)\le S(\tau)\le2nU(p)-t_p(\tau).
\tag{W20c}
\]
这是 W4 的 \(nQ\) 用 \(nU\) 替代后的直接推论。因此有限候选不必使用未知 Q 作为数值 oracle；可用本轮 W19 或更强的既有认证上界。只是当上、下界间仍有常数 rate 间隙时，W20c 的允许泄漏也仍可能广延，不能代替所缺的有效次线性尾。

## W6. 为什么一般快速混合不等式也不能成为答案

固定一个 \(p_0\in(0,1/4)\) 满足 \(Q(\mathcal N_{p_0})>0\)，取其原近最优序列。对 \(0<u_1<u_2<p_0\)，数据处理给
\[
I_c(\tau_n,\mathcal N_u^{\otimes n})\ge I_c(\tau_n,\mathcal N_{p_0}^{\otimes n})=nQ(\mathcal N_{p_0})+o(n),
\quad u\in[u_1,u_2].
\]
而实际响应面积满足
\[
\int_{s(u_1)}^{s(u_2)}\mathcal J_n(s)\,ds\le\ell_{p_0}(\tau_n)=o(n).
\tag{W21}
\]
所以不存在固定 \(c>0\)，能在这整个实际输入族和该噪声区间上普适保证 \(\mathcal J_n\ge c I_c\)。否则积分的下界为 \(cnQ[s(u_2)-s(u_1)]+o(n)\)，与 W21 矛盾。这是真正正 rate 输入上的路线边界，并非仅用一个负得分的经典冗余例子。

其作用域也有限：这些输入在 \(p_0\) 近最优，未必在每个较低的 \(u\) 近最优。因此不排除只对“当前噪声的当前最大点”成立的更精细比较，也不排除外部局部重优化或跨尺度的有符号抵消。

## W7. 研究链还缺的环节

1. 已闭合：实际噪声的 signed 条件熵产生可由自然 CMI 控制，常数不依赖参考或块长；无需全码分类或小态模拟。
2. 已筛选：低阶／谱数据不足以预测实际熵响应；完整 singlet 的非交换重数必须被算子不等式保留。
3. 新的必要结构：真正近最优输入有 W8 的熵率、W14 的响应窗口；所述 Bell reduction 的信息成本在该类上为 \(o(n)\)。
4. 尚缺：窗口内的响应可实现性约束、其与合法局部重优化的关系，以及覆盖原近最优类的有效误差。
5. 尚缺：给实际 fusion 路径的显式可累计尾，例如已知常数与阈值的 \(r_n\le C_I n^{1-\alpha}\)。W5 的 \(\Delta_n=o(n)\) 本身不足以给出该尾，不能将一个非有效必要条件当最终 tight 证明。
6. 尚缺：与 converse 相匹配的可达序列。局部生成合法码仍是检验饱和性与反例的工具，但不承担枚举全部编码的任务。

最终 tight \(\sup m/n\) 在本轮结束时仍 OPEN。本轮推进的是一条能对真实目标最大类作出新预测并接受反事实检验的物理机制链，而不是宣称把未知量命名后就已控制它。
