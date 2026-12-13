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
