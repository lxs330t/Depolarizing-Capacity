# D：统一两尺度得分转换、共同旗标与有效跨尺度闭合

日期：2026-10-25。熵和相对熵以 2 为底。本文没有证明实际完整 singlet 退极化模型的有效 \(G_n\) 尾界，也没有新增原操作率的认证数值上下界。主要交付是三组严格接口：

1. \(t\) 与一个共同擦除旗标的相干信息的精确字典，以及共同旗标与独立旗标之差的条件互信息公式。
2. 借用近期相对熵 decoupling 定理并自证谱无关 Rényi moment bound，得到统一的 \(a_{kn}/(kn)\ge c_n/n-C_*/\sqrt k-1/(kn)\)，\(C_*=4e+16e^{-e/2}<15\)。这是真实合法输入的有限 \(I_c\to t\) 转换，不需要解码、输入谱地板或环境维数常数。
3. 在继承的操作归约下，有效尾界与固定参数率的可计算性的关系，以及常数成本 reduction 本身不足以给出有效收敛的解析范围反例。

这些结果把困难定位到有效全局 converse／跨优化输入的有符号响应比较。没有把文献定理或本次重构宣称为首次发现。本文的关键新推导已交由 E 核查；内部交叉核查不是外部同行评审。

## D1. 模型与必须保留的归一化

固定可计算的 \(0<p<1/4\)，偶数 \(n\)，完整空间

\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\qquad
d_n=\frac1{n/2+1}\binom n{n/2},\qquad
K_n=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{D1}
\]

\(W:A_n\to BE\) 是实际完整 Stinespring 等距。对输入 \(\rho\) 的完整纯化 \(R\)，

\[
\ell_K(\rho)=I(R:E),\qquad
t_K(\rho)=2I_c(K,\rho)-S(\rho)=S(\rho)-2\ell_K(\rho).
\tag{D2}
\]

\[
a_n=\max_\rho t_{K_n}(\rho),\quad
b_n=\max_{\tau\in\mathcal S(A_n\otimes A_n)}t_{K_n\otimes K_n}(\tau),\quad
G_n=b_n-2a_n\ge0.
\tag{D3}
\]

完整替换信道的 \(I_c=-S(\rho)\)，因此

\[
\ell_{\rm rep}(\rho)=2S(\rho),\qquad
t_{\rm rep}(\rho)=-3S(\rho).
\tag{D4}
\]

特别不能把完全加噪终点误写为 \(-S(\rho)\)。对固定联合输入，初始相互作用得分 \(\Xi_0=-I(A_1:A_2)\)，完全替换终点是 \(\Xi_\infty=3I(A_1:A_2)\)。沿 A 的噪声时间路径，若

\[
\mathscr D(u,\tau)=\mathscr J_n(u,\tau_1)+\mathscr J_n(u,\tau_2)-\mathscr J_{n,n}(u,\tau)\ge0,
\]

则

\[
\Xi_u=-I(A_1:A_2)+2\int_0^u\mathscr D(v,\tau)\,dv,
\qquad
\int_0^\infty\mathscr D(v,\tau)\,dv=2I(A_1:A_2).
\tag{D5}
\]

式 (D5) 是预算与边界核对，不是有限 \(p\) 的净收益上界；右侧可为广延规模。

沿用、而不在本轮从原始 LOCC 协议重新证明的归约为

\[
R_\to=\lim_{n\to\infty}\frac{a_n}{n}=Q(\mathcal N_p),\qquad
R_\to-\frac{a_n}{n}=T_f(n)+T_G(n),
\]
\[
T_G(n)=\sum_{j\ge0}\frac{G_{2^jn}}{2^{j+1}n}.
\tag{D6}
\]

\(T_f\) 已有前轮显式消失上界，\(T_G\) 没有有效模数。

## D2. 一个精确算子字典：共同擦除旗标恰好表示辅助得分

对任意信道 \(K:A\to B\)，令 \(\mathcal E_\varepsilon\) 是作用于整个 Bob 输出的擦除信道，擦除概率 \(\varepsilon\)。输出成功支与擦除支在 Bob 上正交，完整环境也保留旗标；擦除支的环境包含整个 \(BE\)，等距于原输入。因此

\[
I_c(\mathcal E_\varepsilon\circ K,\rho)
=(1-\varepsilon)I_c(K,\rho)-\varepsilon S(\rho).
\tag{D7}
\]

证明：Bob 熵是
\(h_2(\varepsilon)+(1-\varepsilon)S(B)\)，环境熵是
\(h_2(\varepsilon)+(1-\varepsilon)S(E)+\varepsilon S(\rho)\)，两者相减即得。

取 \(\varepsilon=1/3\)，得到

\[
\boxed{t_K(\rho)=3I_c(\mathcal E_{1/3}\circ K,\rho).}
\tag{D8}
\]

所以 \(a_n\) 确实可以表示为某个辅助信道的一次相干信息最优值乘以 3。但对联合输入，

\[
t_{K\otimes K}(\tau)=3I_c(\mathcal E_{1/3}\circ(K\otimes K),\tau),
\tag{D9}
\]

这里是**作用于整个联合输出的同一个擦除旗标**。它不是
\((\mathcal E_{1/3}\circ K)\otimes(\mathcal E_{1/3}\circ K)\)。这一区别不能省略。

### D2.1 共同旗标与独立旗标之差

设 \(R\) 纯化 \(\tau\)，\(\sigma_{RB_1B_2}\) 是两个实际 \(K\) 之后的态。记 \(\mathcal F_K=\mathcal E_{1/3}\circ K\)。则

\[
\boxed{
I_c(\mathcal E_{1/3}\circ(K\otimes K),\tau)
-I_c(\mathcal F_K\otimes\mathcal F_K,\tau)
=\frac29\{I(B_1:B_2\mid R)_\sigma-I(B_1:B_2)_\sigma\}.
}
\tag{D10}
\]

详细证明如下。定义四个条件分支的相干信息

\[
c_{11}=S(B_1B_2)-S(RB_1B_2),\quad
c_{10}=S(B_1)-S(RB_1),\quad
c_{01}=S(B_2)-S(RB_2),\quad
c_{00}=-S(R).
\]

它们恰是保留／擦除相应 Bob 系统后的相干信息，环境均完整保留。共同旗标给

\[
I_c^{\rm com}=\frac23c_{11}+\frac13c_{00},
\]

独立旗标给

\[
I_c^{\rm ind}=\frac49c_{11}+\frac29c_{10}+\frac29c_{01}+\frac19c_{00}.
\]

相减为

\[
I_c^{\rm com}-I_c^{\rm ind}
=\frac29(c_{11}+c_{00}-c_{10}-c_{01}).
\]

逐项展开后，括号正是
\(S(RB_1)+S(RB_2)-S(R)-S(RB_1B_2)-S(B_1)-S(B_2)+S(B_1B_2)\)，即 (D10)。

此式适用于实际 \(K_n\)，但没有由它获得该差值的次线性上界。它解释了为何将 \(t\) 嵌入相干信息之后，不能直接借独立产品信道的可加性：新的差正是一个保留完整参考的、有符号条件相互作用量。

### D2.2 不能用常数个旗标位支付这个差

以下是一般信道的范围反例，不是实际 \(K_n\) 的反例。取任意维数 \(d\)，\(K=\Delta_Z\) 为完整计算基去相干。

负号族：\(d^{-1/2}\sum_x|x\rangle_R|x\rangle_{A_1}|x\rangle_{A_2}\)。两个信道后是三个系统的完全相同经典标签，因此

\[
I(B_1:B_2)=\log d,\qquad I(B_1:B_2\mid R)=0.
\]

正号族：令加法模 \(d\)，取

\[
|\psi\rangle=\frac1d\sum_{s,x\in\mathbb Z_d}|s\rangle_R|x\rangle_{A_1}|x+s\rangle_{A_2}.
\]

该态归一化，\(R\) 是 \(A_1A_2\) 输入的纯化。两个信道后为均匀经典态 \((s,x,x+s)\)，故 \(B_1,B_2\) 独立，但给定 \(R=s\) 后完全相关：

\[
I(B_1:B_2)=0,\qquad I(B_1:B_2\mid R)=\log d.
\]

(D10) 因而可取 \(\pm(2/9)\log d\)。旗标数目固定仍可产生广延差，不能以旗标 Shannon 熵是常数为由舍弃它。

## D3. 有限相对熵 hashing 直接给出合法输入得分

本节借用 Berta–Cheng–Yao, *Tight any-shot quantum decoupling*, [arXiv:2602.17430v2](https://arxiv.org/html/2602.17430v2) 的 Theorem 3，证明本题需要的有限得分转换。文献定理不是本轮成果；下面的目标域、输入分支和得分不等式在此逐项推导。

### D3.1 外部定理的精确使用形式

对双体态 \(\zeta_{XE}\)，任意 CPTP 映射 \(\mathcal T:X\to C\)，定义其归一化 Choi 态 \(\Omega_{X'C}\)，以及 \(\Omega_C=\mathcal T(I_X/|X|)\)。对 \(0<s\le1\)，该定理给

\[
\mathbb E_U D(\mathcal T(U\zeta U^\dagger)\Vert\Omega_C\otimes\zeta_E)
\le2g_s\,2^{-s\widetilde H_{1+s}(X\mid E)_\zeta-s\widetilde H_{1+s}(X'\mid C)_\Omega},
\tag{D11}
\]

其中

\[
\widetilde H_{1+s}(X\mid E)_\zeta
=-\widetilde D_{1+s}(\zeta_{XE}\Vert I_X\otimes\zeta_E),\qquad
g_s=\sup_{x>0}\frac{\log_2(1+x)}{x^s}
\le\frac{s^{s-1}(1-s)^{1-s}}{\ln2}.
\tag{D12}
\]

这里是使用固定 \(\zeta_E\) 的、未对条件态再优化的 sandwiched 条件熵。不能误用另一种 \(\uparrow\) 定义。\(s=1\) 的上式按极限解释；下文取 \(0<s<1\) 已足够。

### D3.2 任意有限块输入的转换定理

取实际 \(K_n\) 上任意合法输入 \(\rho\)，其纯化输出为 \(\omega_{RBE}\)。定义可由该有限态计算的

\[
h_s(\rho):=-\widetilde D_{1+s}(\omega_{RE}\Vert I_R\otimes\omega_E).
\tag{D13}
\]

对任意整数 \(k\ge1\)、\(M\ge1\)、\(0<s<1\)，有

\[
\boxed{
a_{kn}\ge\max\left\{0,\ \log_2M-4g_s M^s2^{-ks h_s(\rho)}\right\}.
}
\tag{D14}
\]

\(M\) 无需整除 \((\operatorname{rank}\rho)^k\)；零填充参考空间即可。若选择过大的 \(M\)，右侧自然可能无用，不产生非法大码空间。

证明分为四步。

**第一步：只在虚拟参考上作等秩高效测量。** 取 \(k\) 份完整纯化 \(\omega_{RBE}^{\otimes k}\)。将 \(R^{\otimes k}\) 等距嵌入维数 \(D'\) 的空间 \(X\)，其中 \(D'\) 为不小于原维数的最小 \(M\) 倍数。记 \(L=D'/M\)，分解 \(X\) 为 \(L\) 个维数 \(M\) 的正交子空间，并选单 Kraus 部分等距 \(V_h:X\to C\)，使

\[
\sum_{h=1}^L V_h^\dagger V_h=I_X,\qquad \dim C=M.
\]

定义通道

\[
\mathcal T(Y)=\sum_{h=1}^L|h\rangle\langle h|_H\otimes V_hYV_h^\dagger.
\tag{D15}
\]

对随机 \(U\) 作用后，每个非零概率分支都是 \(CB^kE^k\) 上的纯态，因为每支只有一个参考 Kraus。对应实际物理输入 \(\sigma_h\) 是 \(A_n^{\otimes k}\) 上合法态，其完整纯化参考可取 \(C\)。

**第二步：计算测量通道的 Choi 条件熵。** \(\mathcal T\) 的归一化 Choi 态是 \(L\) 个正交旗标的均匀混合，每支是秩 \(M\) 的最大纠缠纯态。因此

\[
\Omega_{CH}=\pi_C\otimes\pi_H,\qquad
\widetilde D_{1+s}(\Omega_{X'CH}\Vert I_{X'}\otimes\Omega_{CH})=\log_2M.
\tag{D16}
\]

例如直接计算时，\(\Omega\) 的非零本征值均为 \(1/L\)，而第二参数在相关支持上为 \(I/D'\)，所以
\(\operatorname{Tr}\Omega^{1+s}(I/D')^{-s}=(D'/L)^s=M^s\)。

零填充的局部等距不改条件 Rényi 熵；产品态的该熵可加。因此 (D11) 给

\[
\mathbb E_U\mathcal D_U\le2g_s M^s2^{-ks h_s(\rho)},\qquad
\mathcal D_U:=D(\zeta_{CHE}\Vert\pi_C\otimes\pi_H\otimes\omega_E^{\otimes k}).
\tag{D17}
\]

**第三步：将相对熵误差直接转为平均得分。** 写
\(\zeta_{CHE}=\sum_hp_h|h\rangle\langle h|\otimes\zeta^h_{CE}\)。相对熵的经典旗标链式恒等式及乘积第二参数展开给

\[
\begin{aligned}
\mathcal D_U
={}&D(p\Vert\operatorname{Unif}[L])\\
&+\sum_hp_h\left[\log_2M-S(C)_{\zeta^h}
+I(C:E)_{\zeta^h}
+D(\zeta_E^h\Vert\omega_E^{\otimes k})\right].
\end{aligned}
\tag{D18}
\]

每个括号内的四个组成中，\(\log M-S(C)\)、互信息和末项均非负。分支实际输入得分为

\[
t_{K_n^{\otimes k}}(\sigma_h)=S(C)_{\zeta^h}-2I(C:E)_{\zeta^h}.
\]

因此

\[
\begin{aligned}
\log M-\sum_hp_ht_{K_n^{\otimes k}}(\sigma_h)
&=\sum_hp_h[\log M-S(C)_h+2I(C:E)_h]\\
&\le2\mathcal D_U.
\end{aligned}
\tag{D19}
\]

这一步直接使用所需的得分；不需要先找 decoder，再用 \(k\delta\) 型熵连续性估计把保真度变回得分。

**第四步：选择一个合法输入并嵌入完整 singlet。** 从 (D17) 选择一个 \(U\) 使其 \(\mathcal D_U\) 不超过平均上界，再选择一个得分不低于分支平均的 \(h\)。产品 singlet 空间满足

\[
A_n^{\otimes k}\subseteq A_{kn}.
\]

物理独立噪声在该子空间上恰是 \(K_n^{\otimes k}\)，故这个 \(\sigma_h\) 是 \(a_{kn}\) 的合法比较态。代入 (D19) 得 (D14)。纯态输入总有 \(t=0\)，故可与零取最大值。证毕。

此证明是在合法输入优化中构造比较态。虚拟参考测量及选叶不声称是原通信任务中免费的物理后选择；所选 \(\sigma_h\) 可以作为合法输入直接准备。没有访问实际参考的协议权限被加入原任务。

### D3.3 显式块长选择与真正剩余的困难

若 \(h_s(\rho)>r>0\)，取 \(M=\lfloor2^{kr}\rfloor\)，则 \(\log M\ge kr-1\)，所以

\[
\boxed{
\frac{a_{kn}}{kn}
\ge\frac rn-\frac{1+4g_s2^{-ks(h_s-r)}}{kn}.
}
\tag{D20}
\]

对给定 \(\rho,s,r,\epsilon\)，只需选

\[
k\ge\frac{\log_2(4g_s/\epsilon)}{s(h_s-r)}
\tag{D21}
\]

即可令指数罚项不超过 \(\epsilon\)。所有量来自有限实际块，没有未知容量。

由于 \(h_s(\rho)\to I_c(K_n,\rho)\) 当 \(s\downarrow0\)，这给出给定有限相干信息值向更大合法块得分的有效转换。对一个已计算的有限态，选择满足严格 Rényi 熵不等式的有理 \(s,r\) 可以通过认证有限矩阵计算完成；不存在输入谱地板的额外假设。

这并不控制 \(R_\to-c_n/n\)。它说明：一旦拥有一个有效全局 converse \(U\ge R_\to\)，任何满足 \(h_s(\rho)>r\) 的有限态给

\[
\boxed{
0\le R_\to-\frac{a_{kn}}{kn}
\le U-\frac rn+\frac{1+4g_s2^{-ks(h_s-r)}}{kn}.
}
\tag{D22}
\]

因此最终率的闭合不必要求先得到同一块长 \(\beta_n\) 的最优渐近式。一个趋紧的有效相干信息 converse，加上这里的显式外层转换，已经足够。未知的全局 converse 没有因此被解决。

更具体地，若有限输入满足 \(I_c(K_n,\rho)\ge c_n-\nu\)，并选择 \(h_s(\rho)\ge I_c(K_n,\rho)-\eta\)、\(r=I_c(K_n,\rho)-2\eta>0\)，则 (D20) 给有限两尺度转换亏损估计

\[
\frac{\beta_{kn}}{kn}
\le\left(\frac{c_{kn}}{kn}-\frac{c_n}{n}\right)
+\frac{\nu+2\eta}{n}
+\frac{1+4g_s2^{-ks\eta}}{kn}.
\tag{D22a}
\]

这里的第一项是实际有限相干信息正则化增量；没有把它假设为小。这个公式明确说明，外层转换误差可以有效控制，而额外的跨块相干信息优势仍须另行支付。

### D3.4 不依赖输入谱地板的显式 Rényi 逼近

上面的转换还可完全去掉对某个输入的未知 \(s\downarrow0\) 收敛速度的依赖。令 \(d=\dim R\ge2\)，

\[
L_d=\ln(2d),\qquad C_d=\frac{8e}{\ln2}L_d^2.
\]

对任意 \(\omega_{RE}\)，其固定边缘条件 Rényi 熵满足

\[
\boxed{
\widetilde H_{1+s}(R\mid E)_\omega
\ge H(R\mid E)_\omega-C_ds,
\qquad 0<s\le\frac1{4L_d}.
}
\tag{D22b}
\]

以下给出一个宽松但完整的自证；不声称常数最优。

记 \(\gamma=I_R\otimes\omega_E\)，在其支持上计算所有逆。有限维归约不等式给 \(\omega_{RE}\le d\gamma\)。纯态时可由 Schmidt 分解和 Cauchy–Schwarz 证明，混态时对纯态分解求和。因此

\[
\operatorname{Tr}\omega^2\gamma^{-1}\le d,\qquad
\operatorname{Tr}(\Pi_\omega\gamma)\le\operatorname{Tr}\gamma=d.
\tag{D22c}
\]

第一式也可直接由 \(\gamma^{-1/2}\omega\gamma^{-1/2}\le dI\) 得出
\(\omega\gamma^{-1}\omega\le d\omega\)，再取迹。

取 \(\omega=\sum_i\lambda_i|i\rangle\langle i|\)、\(\gamma=\sum_j\mu_j|j\rangle\langle j|\)，在 \(\lambda_i>0\) 的项上定义经典概率与自然对数变量

\[
P_{ij}=\lambda_i|\langle i|j\rangle|^2,\qquad
Z_{ij}=\ln\lambda_i-\ln\mu_j.
\]

该概率归一化，且

\[
\mathbb E e^Z=\operatorname{Tr}\omega^2\gamma^{-1}\le d,
\quad \mathbb E e^{-Z}=\operatorname{Tr}(\Pi_\omega\gamma)\le d,
\quad \mathbb EZ=(\ln2)D(\omega\Vert\gamma).
\tag{D22d}
\]

于是 \(\mathbb E e^{|Z|}\le2d=e^{L_d}\)、\(\mathbb E|Z|\le L_d\)。因 \(L_d>1\)，凹性给 \(\mathbb E e^{|Z|/L_d}\le e\)。令 \(Y=Z-\mathbb EZ\)，Cauchy–Schwarz 与上一界给

\[
\mathbb E e^{|Y|/(2L_d)}
\le e^{|\mathbb EZ|/(2L_d)}\mathbb E e^{|Z|/(2L_d)}\le e.
\]

因此 \(\mathbb E|Y|^m/m!\le e(2L_d)^m\)。由于 \(\mathbb EY=0\)，对 \(0<s<1/(2L_d)\)，绝对收敛级数给

\[
\ln\mathbb E e^{sY}
\le\frac{4eL_d^2s^2}{1-2L_ds}.
\tag{D22e}
\]

而 Petz Rényi 相对熵恰是
\(D_{1+s}^{\rm P}(\omega\Vert\gamma)=(s\ln2)^{-1}\ln\mathbb E e^{sZ}\)。当 \(s\le1/(4L_d)\) 时，

\[
D_{1+s}^{\rm P}(\omega\Vert\gamma)-D(\omega\Vert\gamma)\le C_ds.
\]

最后使用 Araki–Lieb–Thirring 迹不等式的标准形式
\(\operatorname{Tr}(B^{1/2}AB^{1/2})^\alpha\le\operatorname{Tr}B^{\alpha/2}A^\alpha B^{\alpha/2}\)，\(\alpha\ge1\)，取 \(A=\omega\)、\(B=\gamma^{(1-\alpha)/\alpha}\)，得到
\(\widetilde D_\alpha\le D_\alpha^{\rm P}\)。加负号即得 (D22b)。奇异态先在共同支持上或加正则项后取极限。\(d=1\) 时条件熵恒为零，另行平凡处理。

因此，对 \(q=I_c(K_n,\rho)>0\)、任意 \(0<\eta<q\)，取

\[
s=\frac{\eta}{2C_d},\qquad r=q-\eta.
\]

由于 \(\eta<q\le\log_2d\)，该 \(s\) 自动满足 \(s<1/(4L_d)\)。于是 \(h_s-r\ge\eta/2\)。再用 \(g_s\le1/(s\ln2)\)，(D20) 给完全显式的有限转换

\[
\boxed{
a_{kn}\ge k(q-\eta)-1
-\frac{8C_d}{\eta\ln2}\,2^{-k\eta^2/(4C_d)}.
}
\tag{D22f}
\]

它对任意输入秩、任意实际块长、任意侧信息维数成立。若取 \(d=d_n\)、\(\eta=n\delta\)，则 \(L_d=O(n)\)，指数中的 \(\eta^2/C_d\) 由实际维数给出；没有隐藏输入最小本征值。这里仍是对给定有限相干信息 \(q\) 的可达转换，不能当作未知全局 converse。

### D3.5 主交付：统一的一般块长两尺度转换

令

\[
C_*:=4e+16e^{-e/2}<15.
\]

对所有偶数 \(n\ge2\)、整数 \(k\ge1\) 及任意实际 \(0<p<1/4\)，有

\[
\boxed{
\frac{a_{kn}(p)}{kn}
\ge\frac{c_n(p)}n-\frac{C_*}{\sqrt k}-\frac1{kn}.
}
\tag{D22g}
\]

这里 \(c_n=\max_\rho I_c(K_n,\rho)\)。常数不依赖 \(n,p\)、输入秩或环境维数。这个平方根是从相对熵 moment bound 和有限 decoupling 组合推出的**外层重复次数 \(k\)** 的转换误差；它不是原 \(G_N\) 的幂律猜测或尾界。

证明：若 \(d_n=1\) 或 \(c_n=0\)，右侧非正，结论由 \(a_{kn}\ge0\) 得到。否则取相干信息全局优化器 \(\rho\)，用完整参考维数 \(d=d_n\)，置

\[
L=\ln(2d_n),\quad C_d=8eL^2/\ln2,\quad
s=\frac1{4L\sqrt k},\quad r=c_n-2C_ds.
\]

若 \(r\le0\)，有
\(c_n/n\le2C_ds/n=4eL/(n\ln2\sqrt k)\)，仍由 \(a_{kn}\ge0\) 得到所需较宽的界。若 \(r>0\)，(D22b) 给

\[
h_s-r\ge C_ds,\qquad
ks(h_s-r)\ge kC_ds^2=\frac e{2\ln2}.
\]

于是 (D20) 及 \(g_s\le1/(s\ln2)\) 给

\[
\begin{aligned}
\frac{a_{kn}}{kn}
&\ge\frac{c_n}{n}-\frac{2C_ds}{n}
-\frac1{kn}-\frac{4g_se^{-e/2}}{kn}\\
&\ge\frac{c_n}{n}
-\frac{(4e+16e^{-e/2})L}{n\ln2\sqrt k}-\frac1{kn}.
\end{aligned}
\]

完整 singlet 维数满足

\[
d_n=\binom n{n/2}/(n/2+1)\le2^{n-1},\qquad
L=\ln(2d_n)\le n\ln2.
\]

代入即得 (D22g)。全局优化器只用于存在性；若已有认证输入下值 \(q\le c_n\)，同一证明直接把右侧 \(c_n\) 换成 \(q\)，不需要先求出该优化器。证毕。

一个直接后果是

\[
\boxed{
\frac{\beta_{kn}}{kn}
\le\left(\frac{c_{kn}}{kn}-\frac{c_n}{n}\right)
+\frac{C_*}{\sqrt k}+\frac1{kn}.
}
\tag{D22h}
\]

这将转换亏损与实际有限相干信息正则化增量明确分离。第一项没有受到本定理控制，所以 (D22h) 不能被读成同块 \(\beta_N/N=O(N^{-1/2})\)。

还可去掉整除限制。对任意偶数 \(N\ge n\)，令 \(k=\lfloor N/n\rfloor\)、\(r_0=N-kn\)，则 \(r_0\) 为偶数。附加 \(r_0/2\) 个纯 singlet 对给 \(a_N\ge a_{kn}\)。利用 \(0\le c_n/n\le1\)，有

\[
\boxed{
0\le R_\to-\frac{a_N}{N}
\le\left(R_\to-\frac{c_n}{n}\right)
+\frac{C_*}{\sqrt{\lfloor N/n\rfloor}}+\frac{n+1}{N}.
}
\tag{D22i}
\]

因此，若未来证明一个可计算消失 converse
\(R_\to-c_n/n\le E_c(n,p)\)，则 (D22i) 给直接、有效、一般块长的得分率收敛界。给定目标 \(\epsilon\)，先选择 \(n\) 使 \(E_c(n,p)\le\epsilon/3\)，再选 \(N\) 使另外两项各不超过 \(\epsilon/3\)，即可完成最终操作率的认证逼近。这一条件结论无需另行证明同块 \(\beta_n\) 的渐近式，也无需逐项计算原 \(G_n\) 的最优尾部形状。

## D4. 有效尾界究竟额外证明了什么

### D4.1 有限块的最优值具有显式可计算性

固定可计算 \(p\)。若 \(\frac12\|\rho-\sigma\|_1\le\epsilon\le1/2\)，实际信道及互补信道的迹距离都不增。输入维数至多 \(2^n\)，Bob 维数 \(2^n\)，可取物理 Pauli 环境维数 \(4^n\)。逐项用熵连续性得到

\[
\boxed{|t_{K_n}(\rho)-t_{K_n}(\sigma)|
\le7n\epsilon+5h_2(\epsilon).}
\tag{D23}
\]

证明为
\(|\Delta S_A|\le n\epsilon+h_2\epsilon\)、
\(2|\Delta S_B|\le2n\epsilon+2h_2\epsilon\)、
\(2|\Delta S_E|\le4n\epsilon+2h_2\epsilon\)，三项相加。对一维输入对应熵恒为零，仍满足所写的宽松界。

singlet 嵌入和 Pauli Kraus 系数可由有限代数／可计算实数给出。对纯化单位球作有效有限网，再部分迹得到输入态的有效有限网。由 (D23)，有限矩阵熵的认证计算与该有限网可给 \(a_n\) 的任意精度上下夹逼。算法可极其昂贵，但不存在“有限最优值原则上不可计算”的障碍。同理 \(c_n\) 可计算，及两块域上的 \(b_n\) 可计算。

### D4.2 固定参数下的等价定位

在 (D6) 与已知有效 \(T_f\) 上界成立的前提下，以下两种算法性陈述等价：

1. 给出可计算的 \(\varepsilon_G(n)\ge T_G(n)\)，且能够有效取得使 \(\varepsilon_G(n)\) 任意小的块长。
2. 固定可计算参数 \(p\) 的 \(R_\to(p)\) 是一个可计算实数。

正向：计算 \(a_n/n\)，加上显式 \(T_f\) 和 \(\varepsilon_G\)，给出 \(R_\to\) 的任意精度区间。

反向：若已有 \(R_\to\) 的认证上近似 \(U_k\downarrow R_\to\)，以及 \(a_n/n\) 的认证下近似 \(L_{n,k}\uparrow a_n/n\)，则

\[
0\le T_G(n)\le R_\to-a_n/n\le\max\{0,U_k-L_{n,k}\}.
\tag{D24}
\]

先将 \(k\) 取为随 \(n\) 增长的精度，例如两端各误差小于 \(2^{-n}\)，得到可计算且趋于零的尾上界。给定目标精度，可沿 dyadic 块长逐个搜索并认证右侧小于该精度；已知极限保证搜索终止。

这不是普通量子容量不可计算性的断言，也不是本模型无法解决的 no-go。它准确说明：**这里所追求的有效尾界已经是一份固定物理参数容量的可计算性证书；仅有定性极限和有限块计算能力，缺少的正是这个有效全局信息。**

### D4.3 常数成本 reduction 本身不足：一个纯标量范围反例

取一个可计算的递增有理数序列 \(q_k\uparrow q\)，其中 \(0<q<1/8\) 是不可计算的下半可计算实数。例如可取 \(q=\sum_{e\in\mathsf K}2^{-2e-4}\)，\(\mathsf K\) 为停机集合：有限步模拟给单调有理近似，间隔开的二进制位可恢复停机信息，而总和小于 \(1/12<1/8\)。定义实变量 \(x\ge0\) 上

\[
A(x)=\max\left\{0,\sup_{k\ge1}(xq_k-2^k)\right\}.
\tag{D25}
\]

对每个整数 \(n\)，当 \(2^k>n/8\) 时对应线严格为负，所以 \(A(n)\) 是有限个可计算有理数的最大值，因而可计算。它是斜率位于 \([0,1/8]\) 的仿射函数的上确界，故

\[
0\le A(n+2)-A(n)\le1/4.
\tag{D26}
\]

它还超可加。设 \(n,m\) 的两个获胜线中，\(q_j\ge q_k\)。若对应值均非负，选择 \(j\) 在 \(n+m\) 处给

\[
(n+m)q_j-2^j
\ge(nq_j-2^j)+(mq_k-2^k).
\]

某一项由零线获胜时同样成立，因此 \(A(n+m)\ge A(n)+A(m)\)。每条线除以 \(n\) 后单调增加，故 \(A(n)/n\uparrow q\)：上界是 \(q\)，下界由任意固定 \(k\) 的 \(q_k-2^k/n\) 取得。

设

\[
B_n=A(2n),\qquad H_n=B_n-2A(n)\ge0,\qquad f_n=0.
\]

则有与研究接口同形的精确式

\[
q-\frac{A(n)}n=\sum_{j\ge0}\frac{H_{2^jn}}{2^{j+1}n},
\tag{D27}
\]

且 \(B_{n+2}-B_n\le1/2\)。若从这些有限可计算值、超可加性和常数成本 reduction 自动得到有效消失尾界，就能计算 \(q\)，矛盾。

这只是对“这些标量性质足以推出有效尾部”这一逻辑的范围反例。\(A,B,H\) 不是实际 \(a,b,G\)；它不满足也不声称满足完整量子算子核、共同误差权重或 singlet 物理结构。它要求下一轮的闭合真正使用这些额外结构。

## D5. 有符号积分与跨尺度累计的正确接口

A 的精确有限响应公式可以在任意有限噪声分割上逐步相加；B 的条件 CMI 差和 C 的局部信用应在同一个分割、同一个原输入上配对。这里有三个不可互换的层次：

1. 固定输入的全部物理位置，共用一个真实环境预算。
2. 单一大块输入在一棵嵌套块树上的条件边界。
3. 每个尺度分别优化得到的 \(G_N\)。

第 1 层成立不能自动推出第 3 层共用一个预算。若希望通过第 2 层连接，必须先证明带任意量子边界的节点比较，再对同一输入望远镜相加；不能事后把各尺度的独立优化器当成同一态的约化态。

一个诚实的条件闭合标准是：由实际机制得到可计算 \(e_N\ge G_N\)，并能有效控制

\[
\sum_{j\ge0}\frac{e_{2^jn}}{2^{j+1}n}\longrightarrow0.
\tag{D28}
\]

\(e_N=o(N)\) 本身不足。例如 \(e_N=N/\log_2(N+2)\) 是次线性，但其 dyadic 归一化级数发散。

若得到的是物理势函数的望远镜界，也必须说明势函数由当前有限对象定义、具有可计算上界、不是未知未来 \(G\) 的尾和。比如已证

\[
\frac{G_N}{2N}\le\Psi_N-\Psi_{2N}+r_N,
\quad \Psi_N\ge0,
\tag{D29}
\]

则有限求和给

\[
\sum_{j=0}^{L}\frac{G_{2^jn}}{2^{j+1}n}
\le\Psi_n-\Psi_{2^{L+1}n}+\sum_{j=0}^{L}r_{2^jn}
\le\Psi_n+\sum_{j=0}^{L}r_{2^jn}.
\tag{D30}
\]

只有 \(\Psi_n\) 有有效消失上界且余项有有效可求和包络时，这才闭合。本文没有构造出满足这些条件的实际势函数，(D29)–(D30) 只是证书验收规则。

有符号响应积分还需独立处理换序：对有限尺度数先写严格恒等式；只有存在绝对可积支配或另一个有效截断估计后，才可把无限尺度和与噪声积分交换。\(G_N\ge0\) 是完成积分后的性质，不保证每个噪声时间的被积差非负。

## D6. 与局部凹代理的对接，以及为什么它还不是 converse

C 本轮构造的平滑 anchor 与凹下代理，能够给明确合法局部态的信用，并以有限对偶量认证其代理最优值。这有助于把历史账本中的 \(C_{\rm loc}\) 做成可检查对象，尤其允许打开秩。

但下代理给的是局部最优值得分的下界。它不自动给任意联合输入的上界，也不自动比较不同噪声剖面上的全局优化器。若将代理最大值或一个 stationary 解当作真实全局上界，就会使跨尺度证明失效。

与 D3 的直接转换配合后，现在可把后续任务分得更准确：

- 局部信用／有限可达部分：凹代理、相对熵 decoupling、实际合法输入都能提供有限证书。
- 未知全局部分：有符号条件响应如何在净联合竞争区被这些信用与已知成本支付，或另一个可计算趋紧的容量上证书。

这里不是两种证书可以相互替代：一个严格的有限下证书与一个不收敛的通用上界之间，仍可能有无法消除的方法间隙。

## D7. 文献读取范围与不能移植的假设

本轮先按顺序熵、信息谱、有限容量、decoupling 和可计算性做跨领域检索，再精读以下与接口直接相关的一手部分。

| 一手来源 | 实际读取范围 | 本文用途／边界 |
|---|---|---|
| Berta–Cheng–Yao, [2602.17430v2](https://arxiv.org/html/2602.17430v2) | §II.2 definitions、Theorem 3 与其证明、Lemma 9、Theorem 10 的 (63)–(64)、Theorem 14 的 (100)–(101) | 借用相对熵 decoupling，完整推导 D3 的实际得分转换；不把文献 any-shot coding 定理当本轮新容量结果 |
| Arqand–Tan, [2502.02563v4](https://arxiv.org/html/2502.02563v4) | Theorem 3.1、Corollary 3.3 的陈述及 SDP 证明结构；Theorem 4.1a/b、§4.3 关于 secret memory 的限制 | 它的可加对象是特定 marginal-constrained channel conditional entropy。初始指定输入边缘的产品约束不能由独立物理噪声推出；完整 crossed quantum memory 不能省略 |
| Buscemi–Datta, [1006.1896v2](https://arxiv.org/html/1006.1896v2) | §2–4 的 one-shot hashing 结构、§5 information-spectrum 公式 | 提供有限资源与一般相关序列的正确区分；其极限谱公式本身不产生本题有效收敛模数 |
| Tomamichel–Colbeck–Renner, [0811.1221](https://arxiv.org/abs/0811.1221) | 本轮核对摘要及 AEP 适用范围，未声称重读完整证明 | 只作为固定产品输入的有限熵转换背景；实际 D3 用的是上面精读的相对熵定理，不用未核常数 |

MEAT 的最新 v4 明确修正了 secret test registers 的技术问题。其 §4.3 指出当前链式法则未容纳与 GEAT 同样的可更新 secret memory；把所有历史边界简化成无条件经典记录，正好会越过这项限制。这里不能用“独立噪声”替代它要求的输入边缘或侧信息条件。

本轮还检索了普通容量可计算性、regularized channel Rényi divergence 的近期结果；没有将摘要中的“正则化量连续”误用为本固定退极化容量已有有效有限块 converse，也没有将零误差／特定辅助资源容量的不可判定性移植到本题。

## D8. 本轮准确交接

已证且可继续使用：

1. 共同比较旗标与独立旗标的差由 (D10) 精确给出；这个差有符号且可广延。
2. 任意实际有限块输入的条件 Rényi 熵通过 (D14) 给出显式大块合法得分。谱无关估计 (D22b) 与 (D22g) 进一步给统一外层重复 \(k\) 的转换误差；(D22i) 说明有效相干信息 converse 一旦获得，就不需另证同块 \(\beta_n\) 尾率或逐项最优 \(G_n\) 渐近式。
3. 有效尾部是一项有效全局结论；有限可计算性、常数 reduction、超可加性和定性极限不足以自动产生它。

仍未证明：原模型中净联合竞争者的有符号响应差由实际共同预算和合法局部信用累计支付；没有原 \(G_n\) 的有效尾上界，没有实际 \(R_\to-c_n/n\) 的趋紧有效 converse，没有同块 \(\beta_n\) 的有效渐近式。

下一轮最有价值的新增输入应是能够接入 A/B/C 的**完整量子边界比较关系**，或者一个实际容量的趋紧上证书。继续优化 D3 的编码常数或构造更多小码，不会补上这个缺口。
