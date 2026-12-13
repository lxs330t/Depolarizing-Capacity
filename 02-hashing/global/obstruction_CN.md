# 附录　任意振幅法的必要条件与精确标量障碍

约定 \(0<p<1/4\)，取
\[
 q=p/3,\quad \eta=1-4q,\quad a=(1+\eta)/2,\quad b=(1-\eta)/2,
 \qquad \nu=2\sqrt{(1-p)q}+2q .
\]
所有指数率在本附录中均用自然对数。以下障碍只适用于要求**所有振幅**都服从同一不等式的证明路线。其构造无需来自某个物理输入的 Bob 谱筛选，不能据此推出容量偏离 hashing。

## 一　一个有限群上的必要条件

设 \(G\) 是有限加法交换群，\(d=|G|\)，\(k>0\) 与 \(c\) 是 \(G\) 上的概率分布。\(C\) 表示由 \(c\) 给出的卷积算子。考虑 \(m\) 个独立坐标，记 \(D=d^m\)，\(k_m=k^{\otimes m}\)，\(C_m=C^{\otimes m}\)。对任一列表 \(x_1,\ldots,x_L\in G^m\) 和任一非负数组 \(\ell_{iy}\)，定义
\[
 v(y)=\sum_i\ell_{iy}^2,\qquad
 t_i=\left(\sum_y\sqrt{k_m(y-x_i)}\,\ell_{iy}\right)^2,
 \qquad z(x)=\sum_{i:x_i=x}t_i .
\]
若对所有 \(m,L\) 和所有这类数组，只要 \(v\equiv1\) 就有
\[
 D^{-1}\sum_x (C_m z)(x)^2\le1 ,
 \tag{1}
\]
那么必有
\[
 \boxed{\left(\sum_{s\in G}c(s)^2\right)
 \left(\sum_{s\in G} k(s)^{2/3}\right)^3\le1 .}
 \tag{2}
\]
即使将 (1) 的右端放宽为 \(e^{o(m)}\)，结论也成立。

**证明。** 固定任一有理概率向量 \(u\)，沿着 \(mu(s)\) 全为整数的块长取极限。令 \(A\) 是恰有组成 \(u\) 的序列集合，\(M=|A|\)，\(K=\prod_s k(s)^{mu(s)}\)，因而 \(k_m\) 在 \(A\) 上恒为 \(K\)。取
\[
 L=\lceil m^3D/M\rceil,\qquad \mu=LM/D\ge m^3.
\]
独立均匀抽取 \(x_i\)。每个 \(y\) 所属的平移集数
\(N_y=\sum_i\mathbf 1_{\{y-x_i\in A\}}\)
服从均值 \(\mu\) 的二项分布。Chernoff 界和并集界给
\[
 \Pr\{\exists y:\ N_y\notin[\mu/2,2\mu]\}\le2D e^{-\mu/12}\longrightarrow0.
\]
于是大块长下可固定一个使所有计数均在区间内的列表。取
\[
 \ell_{iy}=\frac{\mathbf1_{\{y-x_i\in A\}}}{\sqrt{N_y}} .
\]
这确保每个 \(y\) 都严格满足 \(v(y)=1\)。同时
\[
 t_i\ge\frac{M^2K}{2\mu},\qquad D^{-1}\sum_i t_i\ge MK/2 .
\]
因卷积核及 \(t_i\) 非负，展开平方时保留同一编号的项，再用 Cauchy 得
\[
 D^{-1}\sum_x(C_m z)(x)^2
 \ge \left(\sum_s c(s)^2\right)^m D^{-1}\sum_i t_i^2
 \ge \left(\sum_s c(s)^2\right)^m \frac{D}{L}\left(\frac{MK}2\right)^2 .
\]
由多项式系数的 Stirling 估计，
\(m^{-1}\ln M\to H(u)\)，\(m^{-1}\ln(MK)\to-D(u\Vert k)\)，且 \(D/L=M/\mu\)，\(\ln\mu=o(m)\)。因此 (1) 蕴含
\[
 \ln\sum_s c(s)^2+H(u)-2D(u\Vert k)\le0 .
\]
有理分布稠密，故可将 \(u\) 替换为任一概率分布。记 \(u_*(s)=k(s)^{2/3}/\sum_t k(t)^{2/3}\)，则
\[
 H(u)-2D(u\Vert k)=3\ln\sum_s k(s)^{2/3}-3D(u\Vert u_*).
\]
取 \(u=u_*\) 得 (2)。若 (2) 被严格违反，可选固定的有理逼近使上面的下界指数增长。证毕。

## 二　标量随机轴法的极限

取 \(G=\mathbb F_2\)，\(k=(a,b)\)，\(c=((1+r)/2,(1-r)/2)\)，\(0\le r\le1\)。此时 \(C_m=T_r\) 是二元噪声算子，(2) 化为
\[
 (1+r^2)(a^{2/3}+b^{2/3})^3\le2 .\tag{3}
\]
由单点自适应调和平均与张量化，此条件也是充分的。这里表明，即便把常用的右端 \(\|v\|_2^2\) 改为任意对常数函数 \(1\) 取值至多 \(e^{o(m)}\) 的泛函，(3) 仍然必要。例如把它改为 \(\|T_{\sqrt3}v\|_2^2\) 无法改善阈值，尽管该量在随机 Pauli 轴上的平均恢复整个量子平方范数。

逐轴估计再均匀平均时取 \(r^2=3\nu\)。这就给出本路线的边界 \(p\simeq0.0315832758935584\)。该边界并不约束直接同时控制各轴的量子估计。

## 三　不损失随机轴因子的量子振幅猜想

在 \(n\) 比特上令 \(D=2^n\)，\(\tau=\operatorname{Tr}/D\)。设 \(P_e\) 是厄米相位 Pauli 字，独立错误概率为 \(w_e\)。对同型矩阵族 \(L_e\) 取
\[
 V=\sum_e L_eL_e^\dagger,\qquad
 S=\sum_e\sqrt{w_e}P_eL_e,\qquad Z=SS^\dagger .
\]
一个直接的量子振幅猜想是所有块长和矩阵族均满足
\[
 \sum_P \nu^{|P|}|\tau(PZ)|^2
 =\tau\big[(T^{\rm q}_{\sqrt\nu}Z)^2\big]\le\tau V^2 .
 \tag{4}
\]
这里 \(T^{\rm q}_t\) 是各位 Bloch 乘子为 \(t\) 的退极化信道。此猜想至少需要
\[
 \boxed{(1+\nu)(a^{2/3}+b^{2/3})^3\le2.}\tag{5}
\]
其交点约为 \(p=0.1027175934063754\)。单独这个必要条件在 \(p=0.10\) 尚未违反。第五节用随机稳定子加强它后，会在该点严格否定普适 (4)。

**嵌入。** 在计算基中写 \(P_e|x\rangle=\omega_e(x)|x+s(e)\rangle\)。随机 \(s(e)\) 的分布是 \(k_n=(a,b)^{\otimes n}\)。取第一节的列表和数组，令 \(L_e\) 的第 \(i\) 列为
\[
 L_e[:,i]=\sqrt{\frac{w_e}{k_n(s(e))}}\,
 \ell_{i,x_i+s(e)}P_e|x_i\rangle .
\]
每列都支撑于一个基向量，故 \(V\) 对角。按 \(s(e)\) 分组有 \(V_{yy}=\sum_i\ell_{iy}^2=1\)。由于 \(P_e^2=I\)，\(S\) 的第 \(i\) 列恰为 \(\sqrt{t_i}|x_i\rangle\)，故 \(Z\) 也对角且对角为 \(z\)。\(T^{\rm q}_{\sqrt\nu}\) 在此对角代数上就是 \(T_{\sqrt\nu}\)。将 (1) 的必要条件用于 \(r^2=\nu\) 即得 (5)。重复的列表索引没有影响，构造用的是单独的列。若要求列数不超过 \(D\)，选取接近最优且熵为正的有理组成后，\(L\le D\) 对充分大的块长成立。

## 四　用任意稳定子基得到更多必要条件

固定 \(j\) 比特的一个极大交换 Pauli 群 \(\mathcal S\)（模相位），用生成元本征值给其本征基编上 \(G=\mathbb F_2^j\) 的标签。Pauli 作用只会平移标签和附加相位，平移量就是综合征。令 \(k\) 为 \(j\) 位原信道错误的综合征分布，\(c\) 为 \(j\) 位 \(T^{\rm q}_{\sqrt\nu}\) 所对应的综合征分布。在 \(m\) 个同样的 \(j\) 位块上重复第三节的嵌入，逐字保留 \(P_e^2=I\) 与分组恒等式。由 (2)，(4) 蕴含
\[
 \boxed{\frac{1}{2^j}\sum_{P\in\mathcal S}\nu^{|P|}\,
 \left(\sum_{s\in G} k(s)^{2/3}\right)^3\le1 .}\tag{6}
\]
事实上每个综合征字符对应唯一的 \(P\in\mathcal S\)，其在 \(c\) 下的期望是单比特 Pauli 收缩因子的乘积 \((\sqrt\nu)^{|P|}\)。Parseval 因此给出 \(\sum_s c(s)^2=2^{-j}\sum_{P\in\mathcal S}\nu^{|P|}\)。\(j=1\) 正好恢复 (5)。例如 Bell 基对应 \(\mathcal S=\{II,XX,YY,ZZ\}\)，\(k=((1+3\eta^2)/4,(1-\eta^2)/4,(1-\eta^2)/4,(1-\eta^2)/4)\)。此例比 (5) 弱。

这组障碍的机制是用恒组成的平移集把 Bob 侧的对角精确铺平，振幅仍在一组较少的行上相干叠加。最不利的组成按 \(k^{2/3}\) 倾斜，解释了调和判据中的 Rényi 阶数 \(2/3\)。若进一步利用物理筛选振幅的特殊结构，或改用一阶熵的典型化比较，以上障碍无权排除这些路线。

## 五　随机稳定子在 0.10 严格否定任意量子振幅估计

为便于与容量比较，从本节起指数率改用 bit。记
\[
 H_4(t)=h_2(t)+t\log_2 3,\qquad
 d(t\Vert p)=t\log_2(t/p)+(1-t)\log_2((1-t)/(1-p)),
 \quad H_4(\alpha_0)=1,\quad 0<\alpha_0<3/4.
\]
有 \(\alpha_0\simeq0.1892896249152318\)。普适 (4) 还要求
\[
 \boxed{\log_2\frac{1+3\nu}{2}\le2d(\alpha_0\Vert p).}\tag{7}
\]
在 \((0,\alpha_0)\) 上左端递增而右端递减，交点约为 \(p=0.0921483601458669\)。当 \(p=0.10\) 时左端减右端约为 \(0.05889510229939\) bit。因此即使允许 \(2^{o(n)}\) 的损失，(4) 在 \(0.10\) 也不成立。

**直接证明。** 在 \(n\) 比特的 Pauli 标签辛空间上均匀取极大各向同性子空间 \(\mathcal S\)，它有 \(D=2^n\) 个元素。取对应的一个共同本征态 \(\psi=|\psi\rangle\langle\psi|\)。对两个不同的无相位 Pauli 标签 \(e,f\)，有
\[
 \Pr\{s(e)=s(f)\}
 =\Pr\{e+f\in\mathcal S\}
 =\frac{D-1}{D^2-1}=\frac1{D+1}.
\]
第一步由 \(\mathcal S^\perp=\mathcal S\) 得到，第二步由辛群对非零向量的传递性和计数得到。不同综合征的 \(P_e|\psi\rangle\) 两两正交。

取 \(j=\lfloor n\alpha_0\rfloor\) 以及所有权重恰为 \(j\) 的 Pauli 错误。其数目 \(M_0=\binom nj3^j\) 满足 \(M_0/D=O(n^{-1/2})\) 且 \(n^{-1}\log_2 M_0\to1\)。每一错误质量相同，记为 \(K=(1-p)^{n-j}q^j\)。各错误与其他同型错误发生综合征碰撞的概率至多为 \((M_0-1)/(D+1)\)。由期望值可选取一个 \(\mathcal S\) 和一个子集 \(A\)，使 \(|A|=M=(1-o(1))M_0\)，该子集中的综合征均不相同。特别地
\[
 n^{-1}\log_2(MK)\to-d(\alpha_0\Vert p).
\]
取单列矩阵 \(L_e=\mathbf 1_{e\in A}P_e|\psi\rangle\)。于是 \(V\) 为秩 \(M\) 投影，\(Z=M^2K\psi\)。对任一纯态均有
\[
 \operatorname{Tr}\psi T^{\rm q}_{\nu}(\psi)
 \ge\left(\frac{1+3\nu}{4}\right)^n ,
\]
因为右端就是 \(T^{\rm q}_{\nu}\) 中所有位置均无错的概率，其余项非负。故
\[
 \frac{\tau[(T^{\rm q}_{\sqrt\nu}Z)^2]}{\tau V^2}
 \ge M^3K^2\left(\frac{1+3\nu}{4}\right)^n
 =\frac{M}{D}(MK)^2\left(\frac{1+3\nu}{2}\right)^n .
\]
取每比特对数即得 (7)。若要求 \(V=I\)，只需对某个 \(L_e\) 追加支撑在 \(I-V\) 上的一组正交单位列，其他 \(L_f\) 在相应位置补零列。这只给 \(Z\) 增加一个正半定项。\(T^{\rm q}_{\sqrt\nu}\) 正且两个正半定矩阵的乘积迹非负，故分子不减，分母变为 1，对指数率没有影响。

## 六　物理筛选振幅及固定块的独立复制也存在碰撞估计障碍

考虑更受限的版本。令 \(X=D\rho\) 是归一化输入，\(Y=N^{\otimes n}(X)\)，\(Q=\mathbf1_{Y\le 2I}\)，并取
\[
 L_e=\sqrt{w_e}QP_e\sqrt X,\quad
 V=QYQ,\qquad S=N^{\otimes n}(Q)\sqrt X,\qquad Z=SS^\dagger.
\]
若希望对任意输入序列，只要 \(\tau Y(I-Q)\to0\)，就有 \(\tau[(T^{\rm q}_{\sqrt\nu}Z)^2]\le2^{o(n)}\)，则对 \(0<p<\alpha_0\) 还需
\[
 \boxed{\log_2\frac{1+3\nu}{2}\le4d(\alpha_p\Vert p),\qquad
 \alpha_p=\frac{\log_2[2(1-p)]}{\log_2[(1-p)/q]}.}\tag{8}
\]
交点约为 \(0.10007103897556\)。在 \(0.10\) 处左端减右端约为 \(-0.00058704425244\) bit，尚未形成反例。这里 \(\alpha_p\) 解的是单个错误串的自信息恰为每位 1 bit 的方程，所以 \(H_4(\alpha_p)+d(\alpha_p\Vert p)=1\)。在所述区间 \(p<\alpha_p<\alpha_0\)，并且 \(\alpha_p\) 随 \(p\) 递增。这可由自信息对 \(\alpha\) 的导数为 \(\log_2[(1-p)/q]>0\)，而对 \(p\) 的偏导数为 \((p-\alpha)/(p(1-p)\ln2)\) 验证。故右端随噪声递减。

**证明。** 对第五节中的随机稳定子态取
\[
 \delta=n^{-1/2},\qquad X=(1-\delta)I+D\delta\psi.
\]
记 \(k(s)=\sum_{e:s(e)=s} w_e\) 为综合征分布，则 \(Y\) 在稳定子本征基中对角，本征值为 \(1-\delta+D\delta k(s)\)。被 \(Q\) 删去的综合征数至多为 \(D\delta/(1+\delta)\)，故
\[
 \tau Y(I-Q)\le \delta/(1+\delta)+\delta\to0,\qquad \tau V^2\le2 .
\]
取权重 \(j=\lceil n\alpha_p\rceil\) 的错误集合 \(A\)，其中每一错误质量 \(K\le1/D\)。对任一 \(e\in A\)，由第五节的碰撞概率，
\[
 \mathbb E_{\mathcal S}[k(s(e))]=K+\frac{1-K}{D+1}\le 2/D.
\]
Markov 不等式给出该错误所在的综合征被删去的概率至多为 \(2\delta/(1+\delta)\)。取平均可选出一列稳定子态，使 \(A\) 中至少 \(1-2\delta/(1+\delta)\) 比例的错误被保留。令 \(T=N^{\otimes n}(Q)\)。它在同一基中对角，\(|\psi\rangle\) 对应本征值满足
\[
 c=\langle\psi|T|\psi\rangle
 \ge (1-2\delta/(1+\delta)) |A|K=2^{-n[d(\alpha_p\Vert p)+o(1)]}.
\]
因此 \(Z=TXT\ge D\delta c^2\psi\)。由第五节的无错项估计，
\[
 \tau[(T^{\rm q}_{\sqrt\nu}Z)^2]
 \ge \delta^2 c^4 \left(\frac{1+3\nu}{2}\right)^n .
\]
这就证明 (8)。

**进一步取独立复制。** 本例也给出固定块的反例。令 \(B=Y/D\)，\(d_B=D_{\rm bit}(B\Vert I/D)\)，此处 \(D_{\rm bit}\) 特指二为底的 Umegaki 相对熵。纯稳定子经噪声后的态的熵不超过错误标签熵 \(nH_4(p)\)。由混合态的熵上、下界，
\[
 \delta n[1-H_4(p)]-h_2(\delta)\le d_B\le\delta n.
\]
因此 \(d_B\to\infty\)，而 \(d_B/n\to0\)。当 (8) 被严格违反时，取充分大的单一块长 \(n\)，固定上述输入，便可保证 \(d_B>1\)，且
\[
 \log_2\tau[(T^{\rm q}_{\sqrt\nu}Z)^2]>d_B+\varepsilon
\]
对某个 \(\varepsilon>0\) 成立。对这个固定块独立复制 \(l\) 次，按 Bob 相对信息谱取
\[
 Q_l=\mathbf1_{Y^{\otimes l}\le 2^{l(d_B+\varepsilon)}I},
 \qquad T_l=N^{\otimes nl}(Q_l),
 \qquad Z_l=T_l X^{\otimes l} T_l.
\]
\(Q_l\) 的接受概率趋于 1。因为 \(d_B>1\)，有 \(Q_l\ge Q^{\otimes l}\)，故 \(T_l\ge T^{\otimes l}\)。所有算子在同一稳定子乘积基中对角，因而 \(Z_l\ge Z^{\otimes l}\)。利用正性及张量积，有
\[
 \frac{1}{D^l}\operatorname{Tr}\big[(T^{\rm q}_{\sqrt\nu}Z_l)^2\big]
 \ge \left(\tau[(T^{\rm q}_{\sqrt\nu}Z)^2]\right)^l
 >2^{l(d_B+\varepsilon)}.
\]
左右之间甚至有指数间隔。归一化 \(Z_l\) 也不能消除此反例，因为 \(D^{-l}\operatorname{Tr} Z_l\le1\)。所以当 (8) 被严格违反时，一个指定形式的证明策略会失败。该策略按 Bob 的上端信息谱截断，再要求所得输入的环境二阶碰撞量以 Bob 的一阶相对熵为指数上界。

**双端信息谱窗口。** 设 \(u_0\) 是 \(k\) 在 \(Y\le2I\) 上的条件分布，\(c=k(Y\le2I)\)。以 \(Y_s\) 记本征值。则
\[
 \mathbb E_{u_0}\log_2Y_s\le1<d_B<\mathbb E_k\log_2Y_s.
\]
最后一步由 \(d_B=(1-\delta)\mathbb E_{\rm unif}\log_2Y_s+\delta\mathbb E_k\log_2Y_s\) 以及均匀期望不超过 0 得出。故在 \(u_0\) 和 \(k\) 之间取一个凸组合 \(u\)，使 \(\mathbb E_u\log_2Y_s=d_B\)。由凸性有 \(D_{\rm bit}(u\Vert k)\le-\log_2 c\)。对任意固定 \(\varepsilon>0\)，令
\[
 Q_l'=\mathbf1_{\{|l^{-1}\log_2 Y^{\otimes l}-d_B I|\le\varepsilon I\}} .
\]
在 \(u^{\otimes l}\) 下，此事件和每份对数似然比 \(l^{-1}\log_2(u^{\otimes l}/k^{\otimes l})\) 逼近其期望的事件同时以趋于 1 的概率发生。因此换回 \(k^{\otimes l}\) 后，
\[
 \liminf_{l\to\infty}l^{-1}\log_2\Pr_{k^{\otimes l}}(Q_l')\ge-D_{\rm bit}(u\Vert k)\ge\log_2 c.
\]
若以 \(Q_l'\) 定义 \(T_l,Z_l\)，则 \(\langle \psi^{\otimes l}|T_l|\psi^{\otimes l}\rangle=\Pr_{k^{\otimes l}}(Q_l')\)。利用 \(X^{\otimes l}\ge(D\delta)^l\psi^{\otimes l}\) 及无错项，得到
\[
 \liminf_{l\to\infty}l^{-1}\log_2\left(D^{-l}\operatorname{Tr}[(T^{\rm q}_{\sqrt\nu}Z_l)^2]\right)
 \ge n\log_2\frac{1+3\nu}{2}+2\log_2\delta+4\log_2 c.
\]
在 (8) 严格违反时，上式仍严格大于 \(d_B+\varepsilon\)，前提是先固定充分大的 \(n\)，再取充分小的 \(\varepsilon>0\)。

## 七　允许任意高接受概率 Bob 筛选

把 \(Q_l\) 放宽为任何正收缩，允许依赖输入和复制数，也允许与 \(B^{\otimes l}\) 不对易。只要求
\[
 \operatorname{Tr}(B^{\otimes l}Q_l)\to1,\qquad
 T_l=N^{\otimes nl}(Q_l),\qquad Z_l=T_l X^{\otimes l} T_l .
\]
若对每个固定块输入都能找到这类筛选，使碰撞量每份的渐近对数不超过 \(d_B\)，则仍须有
\[
 \boxed{\log_2\frac{1+3\nu}{2}\le4d(\alpha_0\Vert p).}\tag{9}
\]
在 \((0,\alpha_0)\) 内的交点约为 \(0.10468436009945\)。

**证明。** 先固定 \(\alpha_0<\alpha<3/4\)。取权重 \(\lfloor n\alpha\rfloor\) 的全部 Pauli 字，共 \(M\) 个，每字质量 \(K\)。则 \(M/D\) 指数增长。用第五节的随机稳定子取样，并在其综合征中独立均匀选一个标签 \(s\)。设 \(N_s\) 为这些字中落在 \(s\) 的个数。第五节的二字碰撞概率给出
\[
 \mathbb E N_s=M/D,\qquad
 \mathbb E N_s^2=M/D+M(M-1)/[D(D+1)],\qquad
 \operatorname{Var}N_s\le M/D .
\]
因此可取一列稳定子，使 \(N_s<M/(2D)\) 的综合征所占比例至多 \(4D/M\)。其余综合征有 \(k(s)\ge MK/(2D)\)。每个综合征都有原像，故即使在例外集合上仍有 \(k(s)\ge q^n\)。把 \(k\) 也视为相应的对角输出态 \(N^{\otimes n}(\psi)\)，有
\[
 D_{\rm bit}(I/D\Vert k)\le n d(\alpha\Vert p)+o(n).
\]
对第六节的输入 \(B=(1-\delta)I/D+\delta k\)，凸性于是给
\(D_{\rm bit}(B\Vert k)\le n d(\alpha\Vert p)+o(n)\)。

记 \(a_l=\operatorname{Tr}(B^{\otimes l}Q_l)\)，\(b_l=\operatorname{Tr}(k^{\otimes l}Q_l)\)。对二元测量作相对熵数据处理，
\[
 l D_{\rm bit}(B\Vert k)\ge d(a_l\Vert b_l)\ge-a_l\log_2 b_l-h_2(a_l).
\]
由于 \(a_l\to1\)，有 \(\liminf_l l^{-1}\log_2 b_l\ge-D_{\rm bit}(B\Vert k)\)。自伴性给
\(b_l=\langle\psi^{\otimes l}|T_l|\psi^{\otimes l}\rangle\)。无须任何对易性，
\[
 \langle\psi^{\otimes l}|Z_l|\psi^{\otimes l}\rangle\ge(D\delta)^l b_l^2,\qquad
 \operatorname{Tr} Z_l^2\ge(D\delta)^{2l} b_l^4 .
\]
无错项给 \(\operatorname{Tr}[(T^{\rm q}_{\sqrt\nu}Z_l)^2]\ge[(1+3\nu)/4]^{nl}\operatorname{Tr} Z_l^2\)。所以碰撞量每份的渐近对数下界是
\[
 n\log_2\frac{1+3\nu}{2}+2\log_2\delta-4D_{\rm bit}(B\Vert k).
\]
这不超过 \(d_B\le\delta n\) 才可能完成所述证明。先让 \(n\to\infty\)，再让 \(\alpha\downarrow\alpha_0\)，即得 (9)。

## 八　任意输入平滑的碰撞界也有上限

最后允许为每个 \(n,\rho\) 和每个复制数 \(l\) 自由选择任意量子态 \(\sigma_l\)，只要求 \(\|\sigma_l-\rho^{\otimes l}\|_1\to0\)。若总能达到
\[
 \limsup_{l\to\infty}\frac{1}{l}\log_2
 \left(D^l\operatorname{Tr}[(T^{\rm q}_{\sqrt\nu}\sigma_l)^2]\right)
 \le D_{\rm bit}(N^{\otimes n}(\rho)\Vert I/D),
 \tag{10}
\]
则必要条件为
\[
 \boxed{\log_2\frac{1+3\nu}{2}\le 1-H_4(p).}\tag{11}
\]
在 \((0,\alpha_0)\) 上交点约为 \(0.12473663331401\)。即使允许所有输入平滑，此种只在输入一侧平滑、最后对环境取完整二阶碰撞量的方法也受此限。

**证明。** 取 \(\rho=\psi\) 为纯稳定子态。任何许可的 \(\sigma_l\) 都有 \(\operatorname{Tr}\sigma_l^2\ge (\operatorname{Tr}\sigma_l\psi^{\otimes l})^2\to1\)。由无错项，(10) 左端至少为 \(n\log_2[(1+3\nu)/2]\)。

当 \(0<p<\alpha_0\) 时，随机极大稳定子可使综合征熵达到 \(nH_4(p)-o(n)\)。具体地取 \(p<\beta<\alpha_0\)，权重至多为 \(n\beta\) 的 Pauli 字集合 \(A_n\) 以趋于 1 的概率覆盖真实错误，且 \(|A_n|\le2^{nH_4(\beta)+o(n)}=o(D)\)。在第五节的随机选择下，给定 \(A_n\) 中任一真实错误，它在 \(A_n\) 中有另一错误与其综合征碰撞的概率至多为 \(|A_n|/(D+1)\)。平均后可固定一列稳定子，使只在 \(A_n\) 中唯一逆解时输出该逆解的解码器错误概率趋于零。于是 Fano 不等式给出错误在给定综合征下的条件熵为 \(o(n)\)。综合征的熵就是 \(N^{\otimes n}(\psi)\) 的熵。对这列输入应用 (10) 并除以 \(n\) 即得 (11)。

各节的阈值限制的是逐步放宽的**证明策略**。以上推导都没有展示一阶相对熵不等式的反例，也没有证明容量在这些数值附近离开 hashing。特别地，在环境本身做第二次平滑或直接比较一阶熵，仍然可以绕开这些障碍。

数值复核可运行同目录的 `certify_obstruction.py`。脚本使用有理数对根式及对数给出朝外区间，并在每个候选根两侧检验符号。
