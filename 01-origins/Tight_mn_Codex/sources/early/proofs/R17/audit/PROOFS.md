# D：有限近最优性的加权稳定性、后选择障碍与量子记忆余项

本文件区分以下层次：D1–D3 是适用于实际信道的有限定理；D4–D6 给出有完整量子参考的精确身份和校准；D7 是优化次序的解析反例，不声称来自实际退极化输入。最终有效的 noise-buffer 界与 tight rate 均未在本分支证明。

所有熵及相对熵以 bit 为单位。信道 \(K:A\to B\)，真实完整互补为 \(K^c:A\to E\)。
\[
t_K(\tau)=2S(B)-2S(E)-S(A),\qquad a(K)=\max_{\rho\in\mathcal S(A)}t_K(\rho).
\tag{D0}
\]
有限维紧性及熵连续性保证最大点存在。实际单块 \(A=A_n=M_{n,0}\)，或联合域 \(A=A_n\otimes A_n\)。本文不以未知容量或 \(nQ-a_n\) 控制误差。

## D1. 加权近最优稳定性：低熵经典标签可以处理

令 \(\tau=\sum_x r_x\sigma_x\)，\(X\) 是该分解的数学经典标签。定义
\[
\chi_A=I(X:A),\quad\chi_B=I(X:B),\quad\chi_E=I(X:E),\quad
\delta_x=a(K)-t_K(\sigma_x)\ge0.
\]
由三个输出熵的混合身份，
\[
t_K(\tau)-\sum_xr_xt_K(\sigma_x)=2\chi_B-2\chi_E-\chi_A.
\tag{D1}
\]
若 \(a(K)-t_K(\tau)\le\varepsilon\)，则
\[
\begin{aligned}
\sum_xr_x\delta_x
&=a(K)-t_K(\tau)+2\chi_B-2\chi_E-\chi_A\\
&\le\varepsilon+\chi_A
\le\varepsilon+H(X).
\end{aligned}
\tag{D2}
\]
第一步上界仅用 \(\chi_B\le\chi_A\)（DPI）和 \(\chi_E\ge0\)，所以常数是一个 \(\chi_A\)，不需要三个标签熵。特别地，任意 \(u>0\)，
\[
\boxed{\Pr\{\delta_X>u\}\le\frac{\varepsilon+\chi_A}{u}.}
\tag{D3}
\]
证明：\(u\Pr\{\delta_X>u\}\le\sum_xr_x\delta_x\)，再代入 D2。

结论适用于任意秩、任意经典分解；不用最小特征值。若标签有多项式多个取值，且 \(\varepsilon=o(n)\)，则平均分支得分缺口为 \(o(n)\)，并且线性差分支的总概率趋零。它不保证每一个非零概率分支近最优，也不允许把量子条件系统免费测量。

## D2. 原模型的显式低噪声正得分区间

设 \(\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\mathrm{Ad}_{\sigma_a}\)，定义
\[
h_4(p)=h_2(p)+p\log_2 3.
\]
对任意 \(N\) 个物理 qubit 的输入 \(\rho\)，Bob 是单位酉的混合，因此由熵凹性
\(S(B)\ge S(\rho)\)。标准 Pauli Stinespring 的环境对角为输入无关的独立 Pauli 权重。去相干增加熵，故 \(S(E)\le Nh_4(p)\)。若 \(R\) 纯化输入，则
\[
\ell_p=I(R:E)=S(\rho)+S(E)-S(B)\le Nh_4(p).
\tag{D4}
\]
这是有限维、全参考上界，没有使用容量。

完整四-spin singlet 空间 \(A_4\) 的维数为二。对 \(4\mid n\)，输入
\(\Omega_n=(I_{A_4}/2)^{\otimes n/4}\)
属于实际完整 \(A_n\)，且 \(S(\Omega_n)=n/4\)。因此
\[
a_n(p)\ge t_{n,p}(\Omega_n)\ge n[1/4-2h_4(p)].
\tag{D5}
\]

在整个区间 \(I_0=[1/1000,1/100]\) 上，\(h_4'(p)=\log_2[3(1-p)/p]>0\)。以下完全有理/整数证书给出
\[
h_4(1/100)=\frac1{100}\log_2 300+\frac{99}{100}\log_2(100/99)<\frac{39}{400}.
\tag{D6}
\]
确实，\(300^4=8100000000<2^{33}\)，故第一项小于 \(33/400\)。又
\(\ln(1+x)<x\) 对 \(x>0\)，以及
\(\ln2=2\sum_{k\ge0}(1/3)^{2k+1}/(2k+1)>2/3\)，故第二项小于 \(3/200\)。两者之和是 \(39/400\)。于是对所有 \(p\in I_0\)、\(4\mid n\)，
\[
\boxed{a_n(p)>11n/200,\qquad b_n(p)\ge2a_n(p)>11n/100.}
\tag{D7}
\]
这里使用合法产品输入得到 \(b_n\ge2a_n\)。该区间只是严谨校准例子，不是研究目标的全部参数区间，也不是新的最佳容量界。

## D3. 实际近最优类内的罕见坏分支：绝对误差也能趋零

先给一般有限混合定理。令 \(\tau_*\) 是 \(a(K)\) 的精确最大点，\(\sigma\) 是任何合法输入，\(0<q<1\)，
\[
\tau_q=(1-q)\tau_*+q\sigma.
\]
取混合标签 \(Z\)。由 D1 及 \(\chi_B\ge0\)、\(\chi_E\le\chi_A\le h_2(q)\)，
\[
\boxed{a(K)-t_K(\tau_q)\le q[a(K)-t_K(\sigma)]+3h_2(q).}
\tag{D8}
\]
另一方面 \(I(R:E)\le2S(A)\)，故 \(-3\log d\le t_K\le\log d\)，其中 \(d=\dim A\)。任意种子给出 \(a-t(\tau_q)\le4q\log d+3h_2(q)\)。若 \(\sigma\) 纯，则 \(t_K(\sigma)=0\)，从而有更强的
\[
a(K)-t_K(\tau_q)\le q\log d+3h_2(q).
\tag{D9}
\]

现在取实际联合信道 \(K_{n,p}^{\otimes2}\)，\(\tau_*\) 为其联合域上的精确 \(b_n(p)\)-最大点，\(\sigma=|v\rangle\langle v|\) 为任何合法纯联合 singlet 输入。令 \(q_n=n^{-2}\)。因为 \(\log\dim(A_n\otimes A_n)\le2n\)，D9 给出
\[
\boxed{
0\le b_n(p)-t_{12,p}(\tau_{q_n})
\le 2/n+3h_2(n^{-2})\longrightarrow0.
}
\tag{D10}
\]
对于 D2 的整个区间、\(4\mid n\)，罕见纯分支的得分缺口却为
\[
b_n(p)-t_{12,p}(\sigma)=b_n(p)>11n/100.
\tag{D11}
\]

这是真实输入域内的存在性反例，且近最优性由有限全局比较 D10 认证，而不是由低得分数值样本猜测。构造含有一个精确最大点，其存在由紧性保证；不声称计算出了该最大点矩阵。全纯化可取
\[
|\Psi_q\rangle_{ZRA}
=\sqrt{1-q}|0\rangle_Z|\psi_*\rangle_{RA}
+\sqrt q|1\rangle_Z|0\rangle_R|v\rangle_A.
\tag{D12}
\]
两个 \(Z\) 分支正交，迹掉 \(ZR\) 得到 \(\tau_q\)；测量参考中的 \(Z\) 得到上述分解。标签只用于数学分析，不向 LOCC 协议免费提供额外资源。

因此，即使绝对近最优误差趋零，也不能要求每一个非零概率后选择分支具有次线性缺口。必须保留概率权重或标签信息成本。D10–D11 不反驳 D2 的平均稳定性，不反驳实际 spin 旗标独立性，不直接反驳只对另一块 Bob 输出成立的条件比较。

## D4. 任意量子记忆相对经典测量的精确余项

固定扩张 \(\omega_{UA}\)，对 \(U\) 作 POVM \(\{M_x\}\)。使用 Stinespring 等距
\[
V:U\to XF_0F_1,\qquad
V=\sum_x|x\rangle_X|x\rangle_{F_0}\otimes\sqrt{M_x},\quad F=F_0F_1.
\tag{D13}
\]
\(V^\dagger V=I\)，迹掉 \(F\) 后 \(X\) 是经典测量结果，但联合 \(XFA\) 一般保留相干。定义
\[
d_p(U)=I(U:A)+2I(U:E_p)-2I(U:B_p),
\]
以及 \(d_p(X)\) 的同样表达。链式法则及等距不变性给出
\[
\boxed{
r_p:=d_p(U)-d_p(X)
=\alpha+2I(F:E_p|X)-2I(F:B_p|X),\quad
\alpha:=I(F:A|X).
}
\tag{D14}
\]
三个量都取自同一输入、同一真实 Stinespring。条件 DPI 给出 \(I(F:E_p|X)\le\alpha\)，故
\[
r_p\le3\alpha.
\tag{D15}
\]
若输入边缘 \(\tau_A\) 是 \(\varepsilon\)-近最大点，则测量给出的经典 ensemble 满足 \(d_p(X)\le\varepsilon\)，因此
\[
d_p(U)\le\varepsilon+r_p\le\varepsilon+3\alpha.
\tag{D16}
\]
任意边缘态则把 \(\varepsilon\) 换成 \(a(K)-t_K(\tau)\)。D16 是有效的正面条件转移，不证明 \(\alpha\) 或有符号 \(r_p\) 为次线性。

## D5. 有符号余项由两个实际 Bob 损失精确跟踪

将 \(XFA\) 纯化为 \(XFWA\)。等距演化后 \(XFWB_pE_p\) 仍纯。直接用互补熵：
\[
\begin{aligned}
\alpha&=I(F:A|X)=I(F:A|W)=S(F|X)+S(F|W),\\
I(F:E_p|X)+I(F:B_p|W)&=\alpha.
\end{aligned}
\tag{D17}
\]
例如第二行由
\(I(F:E|X)=S(F|X)+S(F|WB)\)
以及
\(I(F:B|W)=S(F|W)-S(F|WB)\)
逐项相加得到，不需要把环境假设为旋转不变输出。

令 \(b_X(p)=I(F:B_p|X)\)、\(b_W(p)=I(F:B_p|W)\)，则
\[
\boxed{r_p=3\alpha-2[b_X(p)+b_W(p)].}
\tag{D18}
\]
二者随真实增噪不增，故 \(r_p\) 不减。噪声端点为
\[
r_0=-\alpha,\qquad r_{3/4}=3\alpha.
\tag{D19}
\]
后一个端点是完整替换的校准，不是原 \(p<1/4\) 区间的容量结论。

对任意有限 \(p\to q\)，
\[
r_q-r_p
=2\{[b_X(p)-b_X(q)]+[b_W(p)-b_W(q)]\}.
\tag{D20}
\]
两项的条件系统 \(X,W\) 均在被噪声作用的物理块之外，满足 Round16 真实 singlet 输出的条件信息约化。因此
\[
2[\mathcal L_{p\to q}(F|X)+\mathcal L_{p\to q}(F|W)]
\le r_q-r_p
\]
\[
\le2[\mathcal L_{p\to q}(F|X)+\mathcal L_{p\to q}(F|W)]
+4\log_2(n/2+1).
\tag{D21}
\]

特别地，直接从噪声零时刻开始，旧自旋 \(J_{\rm old}=0\) 是确定变量，两个历史遗忘项均精确为零。由于 \(b_X(0)=b_W(0)=\alpha\)，得到
\[
\boxed{
r_p=-\alpha+2\bigl[\mathcal L_{0\to p}(F|X)+\mathcal L_{0\to p}(F|W)\bigr].
}
\tag{D22}
\]
这是精确、无对数误差的实际重数核表达。它不证明右端的正部或局部重优化差额小；该估计仍是开放的物理任务。

## D6. 原实际最大点上，丢弃量子记忆的无符号成本可以线性大

取任意 \(\tau_A=\sum_i\lambda_i|i\rangle\langle i|\)，\(U\) 为其完整纯化。采用 Schmidt 基测量，等距后
\[
|\Psi\rangle_{XFA}=\sum_i\sqrt{\lambda_i}|i\rangle_X|i\rangle_F|i\rangle_A,
\quad W\text{ 为平凡系统}.
\]
则
\[
\alpha=I(F:A|X)=S(\tau).
\tag{D23}
\]
更一般地，任何对纯化 \(U\) 的测量满足
\(\alpha=I(U:A)-I(X:A)=2S(\tau)-\chi_A\ge S(\tau)\)，
Schmidt 测量达到等号。因此即使优化所有测量，也不能使此例的 \(\alpha\) 小于 \(S(\tau)\)。

完整纯化给 \(I(U:B)=S(\tau)+I_c\)、\(I(U:E)=S(\tau)-I_c\)，故
\[
d_p(U)=-2t_p(\tau).
\tag{D24}
\]
Schmidt ensemble 的条件输入全部纯，得分为零；由 D1，
\[
d_p(X)=-t_p(\tau),\qquad \boxed{r_p=-t_p(\tau).}
\tag{D25}
\]
于是对 D2 区间内实际 \(a_n\)-精确最大点，
\[
\alpha=S(\tau_*)\ge a_n>11n/200,
\qquad r_p=-a_n<-11n/200.
\tag{D26}
\]
所以要求每个外部扩张的无符号 \(\alpha=o(n)\) 会被实际精确最大点否定。用 \(r_p\le3\alpha\) 代替 D14 中的正负相抵，会在线性尺度上丢失必要结构。D26 的 \(U\) 是完整纯化，不声称它已由另一块真实 Bob 输出实现。

## D7. 固定输入的有符号面积不足以控制优化包络

本节是纯解析证书，不声称构造了实际信道输入。令 \(x,z\in[0,1]\)，
\[
f_z(x)=\tfrac12-4|x-z|,\qquad f_*(x)=0.
\]
每个函数均为 4-Lipschitz，且包含零基线，匹配一般增益包络的必要解析性质。可是
\[
\int_0^1f_z(x)\,dx
=\tfrac12-2[z^2+(1-z)^2]\le-\tfrac12,
\]
所以 \(\sup_w\int f_w=0\)，而
\[
\max_w f_w(x)=\tfrac12\quad\text{对每个 }x,
\qquad \int_0^1\max_wf_w(x)\,dx=\tfrac12.
\tag{D27}
\]
因此对每个固定输入的有符号面积估计不能免费交换 max 与积分。正部面积是不同条件。

对于实际 \(f_\tau(x)=[t_{12,p(x)}(\tau)-2a_n(p(x))]/n\)，Round16 有限正则性给 4-Lipschitz。若独立证明 \(\sup_\tau\int[f_\tau]_+\le\epsilon_n\)，在一个内部点选择其最大化输入并保留为固定 witness，三角形面积 \(g^2/4\) 给出 \(g\le2\sqrt{\epsilon_n}\)（三角形半径 \(g/4\) 需落在积分区间内；一般半径版为 \(g\le\epsilon_n/(2r)+2r\)）。这一正部版本通过独立核验；实际正部面积估计本身仍开放。

## D8. 输出 spin 分支不是输入 ensemble：实际最大点也有线性坏分支

Round16 的精确静态分解是
\[
K_{n,p}=\bigoplus_j\gamma_j(p)\frac{I_{H_j}}{2j+1}\otimes\Phi_{j,p},
\qquad t_{K_{n,p}}(\tau)=\sum_j\gamma_j(p)t_{\Phi_{j,p}}(\tau).
\tag{D28}
\]
同一个 \(\tau\) 通过不同的 \(\Phi_j\)，并不是把输入分解为 \(\sum_j\gamma_j\sigma_j\) 后通过一个固定信道。因此 D2 的输入 ensemble 稳定性不能直接套在 D28 上。若令 \(a_j=\max_\sigma t_{\Phi_j}(\sigma)\)，则
\[
\sum_j\gamma_j[a_j-t_{\Phi_j}(\tau)]
=\sum_j\gamma_j a_j-t_K(\tau).
\tag{D29}
\]
全局近最大性仅控制右端中的 \(a(K)-t_K(\tau)\)，不控制额外的 \(\sum_j\gamma_ja_j-a(K)\)。后者正是允许分支分别换输入所引入的松弛，不可设为零。

最高自旋 \(j=n/2\) 的重数维数为一，因此 \(\Phi_{\rm top}\) 是常数输出信道，其真实互补完整保留输入。因此
\[
t_{\Phi_{\rm top}}(\tau)=-3S(\tau),\qquad a_{\rm top}=0.
\tag{D30}
\]
对 D2 区间内实际 \(a_n\)-精确最大点，
\[
\boxed{a_{\rm top}-t_{\Phi_{\rm top}}(\tau_*)=3S(\tau_*)>33n/200.}
\tag{D31}
\]
该分支概率严格为正且指数小：
\[
\gamma_{\rm top}(p)=(n+1)[(1-2p/3)(2p/3)]^{n/2}.
\tag{D32}
\]
为核查 D32，使用 \(\Pi_{\rm sym}=(n+1)\int dg\,[U_g|0\rangle\langle0|U_g^\dagger]^{\otimes n}\)。输出集体旋转不变，信道自伴，故
\(\gamma_{\rm top}=(n+1)\operatorname{Tr}\tau[\mathcal N_p(|0\rangle\langle0|)]^{\otimes n}\)。单点算符为 \(\operatorname{diag}(1-2p/3,2p/3)\)，而完整 singlet 位于 \(J_z=0\)，每个 computational 分量恰含 \(n/2\) 个零和一，得 D32。

这是真实输出分支上的严格反例，输入自身是精确全局最大点。它不排除保持概率权重及公共输入耦合的比较；它排除了逐分支无权近最优性要求。

## D9. 测量后丢失量子相关与纠缠形成量：已知对偶的适用范围

以下为 Koashi–Winter 已知定理的重构，非本轮新定理。对纯 \(UAW\)，定义 \(E_f(A:W)\) 为 \(\rho_{AW}\) 所有纯态分解中 \(\sum_xp_xS(\phi_A^x)\) 的最小值。则
\[
\sup_{\mathsf M:U\to X}I(X:A)=S(A)-E_f(A:W).
\tag{D33}
\]
证明：任意 POVM 可细化为 rank-one POVM；条件态 \(\rho_{AW}^x\) 此时纯，细化由熵凹性不能减小 \(I(X:A)\)。反过来，每个纯 ensemble 都由纯化系统上的 POVM 实现：写 \(\rho_{AW}=\sum_i\lambda_i|i\rangle\langle i|\)，任一分解满足 \(\sqrt{p_x}|\phi_x\rangle=\sum_i v_{xi}\sqrt{\lambda_i}|i\rangle\)，其中 \(v^\dagger v=I\)；在标准纯化上取相应 rank-one 测量向量即实现该分解。故最大 Holevo 量恰为 \(S(A)-\min\sum_xp_xS(\phi_A^x)\)，即 D33。

利用 D14 的 \(\alpha=I(U:A)-I(X:A)\)，得到
\[
\boxed{
\inf_{\mathsf M}\alpha
=I(U:A)-S(A)+E_f(A:W)
=S(U)-S(W)+E_f(A:W).
}
\tag{D34}
\]
这解释了为什么将全部量子条件经典化并非只需支付标签的 Shannon 熵。对实际 \(U=B_2\) 的情况，相应纯化 \(W\) 含原参考及另一块环境，尚没有证明 D34 的有效小量界。引入 \(E_f\) 不能被当成已经解决了原优化问题。

## D10. 任意外部量子条件下，同一个输入的 tilted 增益仍由 3ℓ 控制

**定理（有限维、全量子条件、维数无关）。** 固定 \(\tau_A\)、其最小完整纯化 \(\psi_{RA}\)，以及同一个 \(K:A\to B\) 的真实完整 Stinespring \(A\to BE\)。令 \(\omega_{CYA}\) 为 \(\tau_A\) 的任意扩张；\(C,Y\) 可以是任意维数量子系统，但都必须在 \(K\) 作用前作为该同一输入的外部扩张存在。定义
\[
u=I(Y:A|C),\qquad
d_K(Y|C)=I(Y:A|C)+2I(Y:E|C)-2I(Y:B|C),
\quad \ell=I(R:E).
\tag{D35}
\]
则
\[
0\le u-I(Y:B|C)\le\ell,\quad
I(Y:E|C)\le\min\{u,\ell\},
\tag{D36}
\]
\[
\boxed{d_K(Y|C)\le\min\{3u,4\ell-u\}\le3\ell.}
\tag{D37}
\]

**证明。** 首先解释外部扩张的精确作用域：纯化 \(\omega_{CYA}\) 为 \(|\omega\rangle_{CYWA}\)。最小纯化唯一性给一个等距 \(R\to CYW\)，其作用于 \(\psi_{RA}\) 后得到该纯态。迹掉 \(W\) 得到一个 CPTP map \(R\to CY\)，且它与作用于 \(A\) 的 \(K\) 对易。因此可对 \(R\to CY\) 使用保持 \(B,E\) 不变的数据处理。

由等距不变性和链式法则，
\[
v:=u-I(Y:B|C)=I(Y:E|BC)\ge0.
\]
链式法则、CMI DPI 和纯 \(RBE\) 的互补熵，依次给
\[
v\le I(CY:E|B)\le I(R:E|B)=I(R:E)=\ell.
\tag{D38}
\]
另有
\[
I(Y:E|C)\le I(CY:E)\le I(R:E)=\ell,
\]
且因为 \(E\) 由 \(A\) 的局部信道产生，条件 DPI 给 \(I(Y:E|C)\le u\)。最后
\[
d_K(Y|C)=-u+2v+2I(Y:E|C)\le4\ell-u,
\]
以及 \(d_K(Y|C)\le u+2I(Y:E|C)\le3u\)。按 \(u\le\ell\) 或 \(u\ge\ell\) 分情形取两上界的较小者，即得 D37。□

若定义 \(t_K(A|C)=2S(B|C)-2S(E|C)-S(A|C)\)，则熵展开还给
\[
\boxed{t_K(A|CY)-t_K(A|C)=d_K(Y|C)\le3\ell.}
\tag{D39}
\]
所以它控制加入一整个任意外部量子记忆的正得分增量，不必逐个小寄存器累计 \(3\ell\) 的误差。系数 3 对一般信道尖锐：取 \(C\) 平凡，擦去一个与 \(Y\) 最大纠缠的输入子系统并原样传送其余部分，即退化为 A 分支的擦除子系统饱和例。

还有一个更简洁的条件结构（由主控提出，本分支独立核验）。纯化 \(\rho_{CA}\) 为 \(CWA\)，输出 \(CWBE\) 纯，故
\(S(B|C)=S(E|W)+S(A|C)\)。逐项代入可得
\[
\boxed{
t_K(A|C)-S(A|C)
=2[I(C:E)-I(W:E)],\qquad
|t_K(A|C)-S(A|C)|\le2\ell.
}
\tag{D40}
\]
因为 \(CW\) 是 \(A\) 的完整纯化，两个环境互信息都属于 \([0,\ell]\)。常数 2 的绝对值界已在 \(C\) 平凡时由 \(t-S=-2\ell\) 达到；擦除子系统例中也能达到正号端点。不能把互补条件熵 \(S(B|C)\) 直接等同于 \(S(E|W)\)，二者之间的 \(S(A|C)\) 项不可漏掉。

**与近最优性的关系。** 对原渐近近最优类已经独立知道 \(\ell=o(n)\) 时，D39 给统一的外部量子条件信息控制；它不需要整体迹距离解耦。有限 \(\varepsilon\)-近最大性本身没有在此被证明可给一个有效小 \(\ell\)。此外，把 \(A=A_1A_2\) 作为同一个输入时，内部 \(B_2\) 不是其预先存在的外部扩张；把它当作 \(A_1\) 的外部条件时，所需 \(\ell\) 是局部边缘以 \(RA_2\) 为完整纯化的泄漏，而非联合 \(I(R:E_1E_2)\)。所以 D39 没有免费支付跨块局部重优化。

## 结论和剩余接口

本分支确立了：低熵经典分解的加权近最优稳定性；实际近最优类内不能作无权后选择的严格障碍；有符号量子记忆余项的完整参考双 Bob 表达；从确定初始自旋出发的零历史误差公式；以及实际最大点上无符号经典化成本必为线性大的校准。

它们没有给出 \(r_I(n,\eta)\) 的有效次线性界。D35–D39 说明，同一个输入的外部量子条件已可由完整泄漏直接控制；关键缺口应定位在内部因果条件和有效泄漏收敛。下一步的非平凡物理内容必须控制 D22 的有符号组合或其真正需要的局部重优化补偿，而不是把 \(\alpha\) 本身统一压成小量。D28–D32 还要求始终保留分支的公共输入耦合；分别优化分支会引入一个未支付的松弛。
