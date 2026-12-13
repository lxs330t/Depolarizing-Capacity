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

**全覆盖的准确含义。** （C22）—（C30）对每个联合混态都成立，因此“如何找到一个合法表示和局部候选列表”的覆盖问题已解决。并未证明这些有限列表在所有最大点上足够好；所需结论依然是实际通道对 \(\Phi\) 与有限选择增益的有效控制。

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

还可直接接主控已由 D 独立审查的 Gaussian 权重转换，避免先缩到单一中心层。令 \(L_n=2\log(3n)\)，以实际重量层的帽函数插值权重 \(g_j\) 定义合法旗标信道 \(K^G_{\rm flag}=\bigoplus_jg_j\mathcal C_{n,j}\)。主控 `root/TRANSPORT_CV_AND_CAPACITY.md` 的 R8 给全输入局部分数差至多 \(3L_n\)、联合差至多 \(6L_n\)。C4—C6 的同一 \(\tau\) 的候选矩阵并不依赖所评估的信道；按 \(K^G_{\rm flag}\) 的实际总分重新选择，记 C30a 的精确剩余项为 \(\mathcal R^G_n(\tau)\)。对原最大点依次转移联合分数与两个局部分数，得到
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

B、D 分支独立复核通过（C20）—（C30a）、（C34）、（C35）—（C41）。固定重量耦合与 D 独立一致。`canonical_residual_diagnostic.json` 另记录实际完整 \(K_4\) singlet、一般复混态完整参考、两个奇异重量层与一个原通道样本上的恒等式检查；最大数值差约 \(2.22\times10^{-15}\)。两个数值脚本均不替代本文全块长解析推导；精确有理脚本的范围仅是 C7.2 的明确有限 Fourier 列证书。

本轮正面闭合的是：共同重量选择成本、普适合法列表、完整参考比较、有效列表实现，以及明确的谱列表失败／Fourier 修复。最终物理补偿、全局容量上括区和解析 tight 公式仍开放。
