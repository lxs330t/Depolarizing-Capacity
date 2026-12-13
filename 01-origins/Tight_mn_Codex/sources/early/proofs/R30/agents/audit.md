# 第30轮 E：独立对抗审查、可见性范围与带符号熵核

日期：2026-10-25。全部熵以2为底，BKM核使用自然对数。本文没有证明实际 $G_n$ 的有效消失尾界；以下严格区分实际退极化模型中的结论、不同信道的方法范围反例，以及尚未证明的桥梁。没有运行数值扫描。

## 1. 对象与审查问题

偶数 $n$，$A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n})$，$d=d_n=\frac1{n/2+1}\binom n{n/2}$。$V:A_n\to(\mathbb C^2)^{\otimes n}$ 为完整嵌入，$K=\mathcal N_p^{\otimes n}\operatorname{Ad}_V$，$\mathcal N_p=(1-p)id+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}$，$0<p<1/4$。完整参考与真实环境始终保留。

\[
t_F(\rho)=2I_c(F,\rho)-S(\rho),\quad a_n=\max_\rho t_K(\rho),\quad b_n=\max_\tau t_{K\otimes K}(\tau),\quad G_n=b_n-2a_n.
\]

\[
\Xi(\tau)=t_{K\otimes K}(\tau)-t_K(\tau_1)-t_K(\tau_2)
=I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2).
\]

定义 $\delta_i=a_n-t_K(\tau_i)$，则净收益 $g_n(\tau)=\Xi-\delta_1-\delta_2$。主要审查：原始相互作用的收缩、探针完备性及全支撑CP返回，是否真能推出净收益控制。

## 2. 净收益账目：成功信用的完全抵消

任意保留同一产品信道 $K\otimes K$ 的成功后验集合 $\{p_h,\tau_h\}$，定义

\[
\mathscr D_i=\sum_hp_ht_K(\tau_{i,h})-t_K(\tau_i),\qquad
\mathscr D_{12}=\sum_hp_ht_{K\otimes K}(\tau_h)-t_{K\otimes K}(\tau).
\]

直接展开给

\[
\sum_hp_h\delta_i(\tau_{i,h})=\delta_i(\tau_i)-\mathscr D_i,
\]
\[
\Xi(\tau)-\sum_hp_h\Xi(\tau_h)=\mathscr D_1+\mathscr D_2-\mathscr D_{12},
\]
\[
\boxed{\sum_hp_hg_n(\tau_h)=g_n(\tau)+\mathscr D_{12}.}
\tag{E1}
\]

因此由 $\mathscr D_1+\mathscr D_2$ 导致的 $\Xi$ 下降，恰好伴随相同数量的边缘亏损下降。单独证明正的局部平均信用不能成为净 $G_n$ 收缩定理。

联合优化器的全部合法成功态都有 $t_{KK}(\tau_h)\le b_n$，故 $\mathscr D_{12}\le0$。若实际失败返回成本为 $e$，第29轮价格恒等式又给 $\mathscr D_{12}\ge-\eta e/q_s$。其内容是成功净收益平均只下降一个已支付量；不能把已支付量同时当作额外回收信用再减一次。

## 3. 实探针盲区：标准实/复算子结构的本模型实现

singlet空间可取实正交基：总 $J_z$ 与升降算子约束均可用实矩阵给出；物理置换保持该实子空间。置换对合的限制因此为实对称矩阵。

取非零实反对称矩阵 $A$，令 $H=iA$ 并归一化到 $\|H\|_\infty\le1$。$H$ Hermitian且无迹。令

\[
\pi=I/d,\qquad \tau_u=\frac{I\otimes I+uH\otimes H}{d^2},\qquad |u|<1.
\tag{E2}
\]

$H\otimes H$ 的范数至多1，故 $\tau_u>0$，迹为1，两个边缘均为 $\pi$。对任意实对称效应 $E$，

\[
\operatorname{Tr}(EH)=i\operatorname{Tr}(EA)
=i\operatorname{Tr}[(EA)^T]
=-i\operatorname{Tr}(AE)=0.
\]

因此

\[
\operatorname{Tr}_1[(E\otimes I)\tau_u]=\frac{\operatorname{Tr}E}{d}\,\pi.
\tag{E3}
\]

对输入Kraus $C$，远端未归一化后验只依赖 $E=C^\dagger C$，因为部分迹循环性给 $\operatorname{Tr}_1(C\tau C^\dagger)=\operatorname{Tr}_1(E\tau)$。所有实输入过滤乘积仍为实矩阵，其效应为实对称。因此任意有限纯实过滤历史都不能从 (E2) 对第二块产生steering。

此现象的实/复算子分解本身是既有结构：Caves–Fuchs–Rungta在 [quant-ph/0009063v1](https://arxiv.org/html/quant-ph/0009063v1) §I，式(6)–(9)讨论了实对称联合空间中额外的双反对称分量。这里把它作为方法范围检查，绝不把 (E2) 自动称为正 $G_n$ 反例。

## 4. 复杂相位也不能自动获得短历史的全局可见性

### 定理 E4：有界支撑、有限深度的解析盲区

设输入过滤历史的每一步，其物理输入Kraus只作用于至多 $k$ 个位置，且保持完整singlet。历史深度至多 $L$，可以依此前结果自适应选位置、方向、相位。令 $m=\min(kL,n)$。若

\[
\sum_{j=0}^m\binom nj3^j<d_n^2,
\tag{E4}
\]

则存在无迹 Hermitian $H\ne0$，$\|H\|_\infty\le1$，使状态 (E2) 对每一个这样的记录效应都满足 (E3)。这包含第30轮的一般置换与相位成功过滤，以及标量失败效应。

**证明。** 一个历史乘积 $C_h$ 的物理支持包含在该路径访问位置的并集，大小至多 $kL$；其效应 $C_h^\dagger C_h$ 同样如此。全部这类效应的压缩都属于实线性空间

\[
\mathcal L_{n,m}=\operatorname{span}_{\mathbb R}\{V^\dagger O_SV:O_S=O_S^\dagger,\ |S|\le m\}.
\]

全部重量至多 $m$ 的Hermitian Pauli串形成该物理算子空间的基，共 $\sum_{j\le m}\binom nj3^j$ 个；压缩只能降低维数，故 $\dim_\mathbb R\mathcal L_{n,m}\le\sum_{j\le m}\binom nj3^j$。完整逻辑Hermitian空间维数为 $d_n^2$。由 (E4) 选取正交补中非零 $H$；由于 $I\in\mathcal L_{n,m}$，自动 $\operatorname{Tr}H=0$。缩放到范数1。所有记录效应均满足 $\operatorname{Tr}(E_hH)=0$，代入 (E2) 即得。适应性改变可选路径，但不改变任一路径效应所属空间。证毕。

**渐进范围。** $d_n=\Theta(2^n n^{-3/2})$，所以 $d_n^2=\Theta(4^n n^{-3})$。固定 $0<\alpha<3/4$，若 $m\le\alpha n$，则

\[
\sum_{j\le m}\binom nj3^j\le(n+1)2^{n[h_2(\alpha)+\alpha\log_2 3]},\qquad h_2(\alpha)+\alpha\log_2 3<2.
\]

故大 $n$ 满足 (E4)。尤其 $kL=o(n)$ 时必有盲区。

这里的量词是：对包含全部这些历史效应的空间，统一选一个 $H$；不是看见某条历史后才改变输入。结论也不是任何长历史都失败；$L$ 增长到宏观位置覆盖后，维数论不再提供该结论。

### 物理噪声确实仍保留了这类相关

令 $\widetilde H=VHV^\dagger$。对于所有物理Pauli串 $P$，若其重量不超过 $m$，则

\[
\operatorname{Tr}(P\widetilde H)=\operatorname{Tr}(V^\dagger PVH)=0.
\]

因此 $\widetilde H$ 的Pauli展开只含重量大于 $m$ 的项。实际退极化的Pauli乘子为 $\lambda=1-4p/3>0$，故

\[
\boxed{\|K(H)\|_2\le\lambda^{m+1}\|H\|_2.}
\tag{E5}
\]

这由Pauli正交性逐项平方求和得到。另一方面，全部Pauli乘子非零，故 $K$ 在线性算子空间单射，所以 $K(H)\ne0$。两个Bob输出在 (E2) 上的相关项为 $uK(H)\otimes K(H)/d^2\ne0$。

(E5) 不能直接变成容量支付：它是无权Hilbert–Schmidt范数；熵核有输出权重，而 $\Xi$ 中Bob相关的符号为负。Bob相关的衰减甚至可能增加原始 $\Xi$。必须保留边缘亏损与实际带符号核。

## 5. 全置换相位族的精确无权框架常数

逻辑置换作用是维数 $d$ 的不可约表示。对任意 $C\in\mathcal B(A_n\otimes A_n)$，记

\[
Z_g=\operatorname{Tr}_1[(U_g\otimes I)C].
\]

Schur矩阵元正交性给

\[
\boxed{\mathbb E_{g\sim\mathrm{Unif}(S_n)}\|Z_g\|_2^2=\frac1d\|C\|_2^2.}
\tag{E6}
\]

证明：按第一块矩阵元写 $C=\sum_{i,j}|i\rangle\langle j|\otimes C_{ij}$，则 $Z_g=\sum_{i,j}(U_g)_{ji}C_{ij}$。利用 $\mathbb E(U_g)_{ji}\overline{(U_g)_{lk}}=\delta_{jl}\delta_{ik}/d$ 即得。

若 $C=C^\dagger$，取两个相位象限

\[
X_{g,0}=(U_g+U_g^\dagger)/2,\qquad X_{g,1}=i(U_g-U_g^\dagger)/2.
\]

其部分迹是 $Z_g$ 的Hermitian和反Hermitian象限，故平方范数之和等于 $\|Z_g\|_2^2$。所以全部相位方向虽代数上完备，均匀无权HS平均的框架常数是 $1/d$，随块长指数小。这不是加权可见性的否定定理；它要求任何维数无关的加权修复都必须实际证明。

## 6. 盲区的有限熵响应：无最小本征值地板的BKM比较

这一节给出一个严格的正面接口，避免把 (E5) 的无权范数直接转换为熵。

对任意信道 $F$，令 $\sigma_F=F(\pi)$，$Y_F=F(H)/d$。因 $-I\le H\le I$，有 $-\sigma_F\le Y_F\le\sigma_F$。限制到 $\sigma_F$ 的支持；令

\[
S_F=\sigma_F\otimes\sigma_F,\qquad Z_F=Y_F\otimes Y_F,\qquad \rho_F(u)=S_F+uZ_F.
\]

用 $B_F=\sigma_F^{-1/2}Y_F\sigma_F^{-1/2}$ 得 $\|B_F\|\le1$，因而

\[
(1-|u|)S_F\le\rho_F(u)\le(1+|u|)S_F.
\tag{E7}
\]

边缘不变，所以 $I_F(u):=I(F(A_1):F(A_2))_{\tau_u}=D(\rho_F(u)\|S_F)$。定义自然对数BKM二次型

\[
Q_S(Z)=\int_0^\infty\operatorname{Tr}[Z(S+sI)^{-1}Z(S+sI)^{-1}]\,ds.
\]

对 $0\le v<1$，$\rho_F(t)$ 在 $0\le t\le v$ 上满足 $\rho_F(t)\ge(1-t)S_F$ 及相反上界。逆矩阵Loewner序与向量化给：若 $0\le A\le B$，则 $A^T\otimes A\le B^T\otimes B$，故即使 $Z$ 不定号，$\operatorname{Tr}(ZAZA)\le\operatorname{Tr}(ZBZB)$。积分换元又给 $Q_{aS}(Z)=Q_S(Z)/a$。因此

\[
\frac{Q_{S_F}(Z_F)}{1+t}\le Q_{\rho_F(t)}(Z_F)\le\frac{Q_{S_F}(Z_F)}{1-t}.
\]

由于 $\operatorname{Tr}Z_F=0$，相对熵一阶导数在0处为零，而二阶导数是 $Q/\ln2$。积分两次，得到对 $v=|u|$：

\[
\boxed{
\frac{(1+v)\ln(1+v)-v}{\ln2}\,Q_F
\le I_F(u)\le
\frac{v+(1-v)\ln(1-v)}{\ln2}\,Q_F,
\quad Q_F:=Q_{S_F}(Z_F).
}
\tag{E8}
\]

负 $u$ 只需把 $Z_F$ 换为 $-Z_F$；其二次型不变。较粗但方便的版本为

\[
\frac{u^2Q_F}{2\ln2(1+v)}\le I_F(u)\le\frac{u^2Q_F}{2\ln2(1-v)}.
\tag{E9}
\]

全部常数只依赖 $|u|$，不含 $\lambda_{\min}(\rho)$ 或环境维数；输出为奇异态时已在其支持内处理。对 $F=id$，

\[
Q_A=\left(\frac{\operatorname{Tr}H^2}{d}\right)^2.
\]

令 $Q_B=Q_K$、$Q_E=Q_{K^c}$，则 (E9) 给实际带符号量的有限上下界：

\[
\frac{u^2}{2\ln2}\left[\frac{Q_A+2Q_E}{1+v}-\frac{2Q_B}{1-v}\right]
\le\Xi(\tau_u)\le
\frac{u^2}{2\ln2}\left[\frac{Q_A+2Q_E}{1-v}-\frac{2Q_B}{1+v}\right].
\tag{E10}
\]

净收益还必须扣除 $2[a_n-t_K(\pi)]$。因此真正剩下的是实际加权核 $Q_A+2Q_E-2Q_B$ 与局部最优性之间的比较。这里没有证明其符号；(E8)–(E10) 把“盲区可能无害”的判断变成一个有明确物理权重的可核查问题。

## 7. 实际模型中，广延的原始相互作用可以与零净收益共存

继承并核验第29轮的对称克隆—旗标界：在 $q=1/4$，实际退极化的互补输出含一个与Bob相同的克隆，因此 $I(R:E)\ge I(R:B)$，而两者之和为 $2S(\rho)$，故 $t_{K_{m,q}}(\rho)\le-S(\rho)$。

对 $p<q$，$\mathcal N_p=(4p)\mathcal N_q+(1-4p)id$。给Bob保留每位置混合标志只会提高相干信息；旗标也可在环境保留副本，此时旗标熵相消，得分为各分支平均。全为 $\mathcal N_q$ 的分支概率是 $(4p)^m$，其得分至多 $-S(\rho)$；其余每支有通用 $t\le S(\rho)$。因此

\[
t_{K_{m,p}}(\rho)\le[1-2(4p)^m]S(\rho).
\tag{E11}
\]

同一证明适用于 $2n$ 物理位点上的产品singlet输入子域。若 $(4p)^{2n}\ge1/2$，则 $a_n=b_n=0$，因为任意纯输入恰有 $t=0$。

现在令 $\tau=|\Phi_d\rangle\langle\Phi_d|$ 为两个完整逻辑块间的纯最大纠缠态，其边缘为 $\pi$。任意信道的纯输入都有 $t=0$，故

\[
g_n(\tau)=0,\quad G_n=0,\qquad
\Xi(\tau)=-2t_K(\pi)
\ge2[2(4p)^n-1]\log_2d_n.
\tag{E12}
\]

例如取 $p_n=2^{-1/(4n)}/4$，则 $(4p_n)^{2n}=2^{-1/2}>1/2$，并有

\[
\Xi(\tau)\ge2(2\cdot2^{-1/4}-1)\log_2d_n=\Omega(n),\qquad G_n=0.
\]

这是实际合法模型中的全块长族，但 $p_n$ 随 $n$ 趋近 $1/4$。它不是固定 $p$ 的容量渐近结论；其作用是严格排除“显著/广延 $\Xi$ 就代表显著净联合收益”的推理。

## 8. 一般工具本身不足以张量化：平滑后的严格正Choi反例

这节是不同信道的方法范围反例，绝不替代实际 $K_n$。

### 8.1 未平滑的三-qutrit擦除构造

令 $\mathcal E_u$ 是qutrit擦除信道，输出维数4。单次得分

\[
t_{\mathcal E_u}(\rho)=(1-4u)S(\rho).
\]

取 $u=2/9$，所以 $a(\mathcal E_u)=\frac19\log_2 3$。使用已知三-qutrit秘密共享码（Cleve–Gottesman–Lo，原文式(1)–(2)，下式补全归一化）

\[
|s_L\rangle=3^{-1/2}\sum_{j\in\mathbb Z_3}|j,j+s,j+2s\rangle,
\qquad \rho_{\rm code}=\frac13\sum_s|s_L\rangle\langle s_L|.
\]

每一处擦除时，其余两处可以恢复秘密，单处完全无秘密信息；二/三处擦除时环境恢复，Bob无秘密信息。因此对逻辑最大混合输入，条件相干信息为 $+\log_2 3$ 或 $-\log_2 3$。两/三处擦除的总概率 $P_{bad}=3u^2-2u^3$，于是

\[
t_{\mathcal E_u^{\otimes3}}(\rho_{\rm code})
=[1-4P_{bad}]\log_2 3
=(1-12u^2+8u^3)\log_2 3.
\]

在 $u=2/9$，

\[
t_3=\frac{361}{729}\log_2 3,\qquad
3a_1=\frac{243}{729}\log_2 3,\qquad
\Delta_0=\frac{118}{729}\log_2 3>0.
\tag{E13}
\]

### 8.2 使Choi严格正并保留全部酉协变性

定义

\[
F_\varepsilon=(1-\varepsilon)\mathcal E_{2/9}
+\varepsilon\mathcal R,
\qquad \mathcal R(X)=\operatorname{Tr}(X)I_4/4,
\qquad\varepsilon=2^{-12}.
\tag{E14}
\]

未归一化Choi满足 $C_{F_\varepsilon}\ge\varepsilon I_{12}/4>0$。若 $F_\varepsilon(X)=0$，取迹得 $\operatorname{Tr}X=0$，从而 $F_\varepsilon(X)=(1-\varepsilon)(1-u)X\oplus0$，所以 $X=0$。信道线性单射。

对任意 $U\in U(3)$，输出表示为 $\widehat U=U\oplus1$，有 $F_\varepsilon\operatorname{Ad}_U=\operatorname{Ad}_{\widehat U}F_\varepsilon$。完整Choi秩意味着最小Kraus算子构成 $4\times3$ 矩阵空间的基，因此右乘每个 $U$ 都在该Kraus空间内：存在有限范数的实际环境 $T_U$，使 $(I\otimes T_U)W=WU$。

所以第30轮全部一般酉相位探针、实际失败分支以及随机幂Bob返回都适用于此信道，甚至具有比实际置换族更大的全 $U(3)$ 对称性。

### 8.3 显式连续性保证严格超可加性不消失

$\frac12\|F_\varepsilon-\mathcal E_u\|_\diamond\le\varepsilon$，三次使用的半diamond距离至多 $3\varepsilon$。对固定输入，以 $t=2S(B)-2S(RB)-S(input)$ 计算，参考可取输入维数大小。Fannes–Audenaert界给统一单次扰动

\[
c_1\le2\varepsilon\log_2 48+4h_2(\varepsilon),
\]

因为Bob维数4、RB维数12。三次使用则有

\[
c_3\le18\varepsilon\log_2 48+4h_2(3\varepsilon).
\]

故

\[
t_{F_\varepsilon^{\otimes3}}(\rho_{\rm code})-3a(F_\varepsilon)
\ge\Delta_0-c_3-3c_1.
\]

用 $h_2(x)\le x[\log_2(1/x)+\log_2e]$、$\log_2 48<6$、$\log_2e<2$，以及 $\varepsilon=2^{-12}$，得

\[
c_3+3c_1
\le24\varepsilon\log_2 48+12h_2(\varepsilon)+4h_2(3\varepsilon)
<480\varepsilon=\frac{15}{128}.
\]

于是

\[
\boxed{
t_{F_\varepsilon^{\otimes3}}(\rho_{\rm code})-3a(F_\varepsilon)
\ge\frac{118}{729}\log_2 3-\frac{15}{128}>0.
}
\tag{E15}
\]

最后严格正性无需浮点：$\log_2 3>1$，而 $118\cdot128>15\cdot729$。

结论：严格正Choi、线性单射、完整酉协变性、所有酉方向的实际lift、有限同输入返回支付，这一整组性质仍不足以张量化本得分。若设 $a_m=\max t_{F_\varepsilon^{\otimes m}}$，由 $a_4\ge a_3+a_1$ 及 (E15) 可知至少 $a_2-2a_1$、$a_4-2a_2$ 中一个严格正。并未断言此信道满足任何额外的实际退极化权重条件，也未断言完整anchored SDPI在平滑后保持。

## 9. 一般酉相位检验的独立核查

取 $A_\pm=c(I\pm\varepsilon zT_U)/\sqrt2$，$A_f=c\varepsilon\sqrt{M^2I-T_U^\dagger T_U}$，$|z|=1$。正负交叉项相消，完备性直接成立。成功输入Kraus为 $I\pm\varepsilon zU$；不需要它是正算子，但若使用规范化极分解，必须将输入酉吸收到合法输入态。

失败输入效应是 $c^2\varepsilon^2(M^2I-U^\dagger U)=\eta I$，所以失败规范输入与原输入一致，实际失败信道为 $F_U=(M^2K-K\operatorname{Ad}_U)/(M^2-1)$。协变性写成 $F_U=(id-r\operatorname{Ad}_{\widehat U})K/(1-r)$，$r=M^{-2}$。因此

\[
(1-r)\sum_{\ell\ge0}r^\ell\operatorname{Ad}_{\widehat U^\ell}\circ F_U=K
\]

以范数收敛几何级数逐项相消。若 $U^L=I$，折叠为 $q_j=(1-r)r^j/(1-r^L)$。随机酉混合带来的相干信息差为 $\chi_{RB}-\chi_B\in[0,H(q)]$，故同输入 $t$ 差在 $[0,2H(q)]$，任意实际旁观系统可一起放入Bob输出。

相位 $z=i$ 对自伴对合 $U$ 只给 $X_{U,i}=0$，此时 $I\pm i\varepsilon U$ 是标量乘酉、记录无信息；需要非自伴的置换方向才能修复反对称扇区。不能仅对原来的transposition加相位就声称覆盖复相关。

## 10. 文献范围与审查结论

实际读取：

- Caves–Fuchs–Rungta，[quant-ph/0009063v1](https://arxiv.org/html/quant-ph/0009063v1)，§I尤其式(6)–(9)：实/复算子空间的双反对称分量；用于定位实探针盲区，不用其纠缠形成量公式证明容量。
- Cleve–Gottesman–Lo，[quant-ph/9901025v1](https://arxiv.org/html/quant-ph/9901025v1)，开篇式(1)–(2)及三-qutrit恢复说明：使用既有秘密共享码；本节连续性平滑及本得分算术另行推导，不声称码的原创性。
- Audenaert，[quant-ph/0610146v1](https://arxiv.org/html/quant-ph/0610146v1)，Theorem 1及其前后的适用约定：使用熵连续性不等式，不声称重证整个论文。
- Salek–Hayashi，[2610.18785v1](https://arxiv.org/html/2610.18785v1)，§1.2–1.4：区分单调更新、支撑面驻点、额外less-noisy全局性与正则化；未把其wiretap收敛定理移植到本 $2I_c-S$。
- Smith–Smolin，[quant-ph/0604107](https://arxiv.org/abs/quant-ph/0604107)：检索/摘要层面背景，未成功读取HTML全文，未作为任何新证明依据。

本轮审查没有发现一般酉相位检验一步公式错误，发现的是三条必须保留的范围界限：净收益中的局部信用抵消；复相位不足以自动解决有界支撑短历史盲区；全部CP/协变工具本身仍不能替代实际加权熵比较。正面接口 (E8)–(E10) 给出无输入谱地板的有限熵核控制，但其真实带符号核与局部最优性之间的比较仍未完成。

## 11. 对C的关键新结果：统一二阶响应与全局包络的独立核查

下述已独立逐步核查；完整主证明由C给出。固定实际协变酉 $U$，令内在CP支配常数

\[
m=\inf\{c:K\operatorname{Ad}_U\le_{CP}cK\}<\infty.
\]

当 $m=1$ 时，正CP差的所有输入输出迹为0，故 $K\operatorname{Ad}_U=K$，去卷积信道恒为 $K$，全部响应为0。以下 $m>1$。

对 $0\le s<1/(m-1)$，定义真实CP信道 $F_s=(1+s)K-sK\operatorname{Ad}_U$。固定输入及其完整纯化，令 $\sigma=(id_R\otimes K)\psi$，$\sigma_U=(id_R\otimes K\operatorname{Ad}_U)\psi$，$\beta=\operatorname{Tr}_R\sigma$，$\beta_U=\operatorname{Tr}_R\sigma_U$。协变性保证 $\sigma_U$、$\sigma$ 酉等谱，$\beta_U$、$\beta$ 同理。令

\[
\sigma_s=(1+s)\sigma-s\sigma_U,\quad
\beta_s=\operatorname{Tr}_R\sigma_s,\quad
\ell(s)=t_{F_s}(\rho)-t_K(\rho).
\]

### 11.1 完整参考的响应是相对熵DPI缺陷

直接对 $2S(\beta_s)-2S(\sigma_s)$ 求导并利用酉等谱性：

\[
\frac{\ell'(s)}2=
\{D(\sigma_U\|\sigma_s)-D(\beta_U\|\beta_s)\}
-\{D(\sigma\|\sigma_s)-D(\beta\|\beta_s)\}.
\]

因此

\[
\ell'(0)=2J_U(\rho),\qquad
J_U(\rho)=D(\sigma_U\|\sigma)-D(\beta_U\|\beta)\ge0.
\tag{E16}
\]

没有将两个正的DPI缺陷之差称为处处非负；其凸性另由下一节证明。CP序给 $\sigma_U\le m\sigma$ 和 $\sigma_s\ge c_s\sigma$，$c_s=1-s(m-1)>0$。保留非正第二项、再用 $D\le D_{max}$ 得 $\ell'(s)/2\le\log_2(m/c_s)$。

对这一界积分比使用端点最大值更稳健。令 $y=s(m-1)\le1$，$\chi(y)=1+(1-y)\ln(1-y)/y$，连续定义 $\chi(0)=0,\chi(1)=1$，则

\[
\ell(s)\le2s[\log_2m+\chi(y)\log_2e].
\tag{E17}
\]

在平衡仪器中 $s=(M^2-1)^{-1}$、$\eta=\alpha/s$、$\alpha=c^2\varepsilon^2$，故

\[
\eta\ell(s)\le2\alpha[\log_2m+\chi(y)\log_2e]\le2\alpha\log_2(em).
\]

CP边界 $y=1$ 的导数上界可有对数奇异，但积分有限；用有限维熵连续性从内部取极限。该边界延拓只用于有限支付界，不把下一节的 $1/c_s$ 二阶界延拓到边界。

### 11.2 二阶余项确实对输入谱、参考维数统一

置 $\Delta=\sigma-\sigma_U$，$a=\max(1,m-1)$。相对算子 $A=\sigma^{-1/2}\Delta\sigma^{-1/2}$ 满足 $\|A\|\le a$。在其参考支持上，

\[
Q_\sigma(\Delta)\le\operatorname{Tr}(\Delta\sigma^{-1}\Delta)
=\operatorname{Tr}(\sigma A^2)\le a^2.
\]

第一步可在 $\sigma$ 的本征基中验证：BKM标量核 $(\ln x-\ln y)/(x-y)$ 不超过 $(x^{-1}+y^{-1})/2$；Hermitian矩阵元成对求和即给RLD上界。

由 $\sigma_s\ge c_s\sigma$ 和第6节的逆矩阵Kronecker序，$Q_{\sigma_s}(\Delta)\le Q_\sigma(\Delta)/c_s$。对部分迹使用BKM度量数据处理，得到

\[
0\le\ell''(s)=\frac2{\ln2}\{Q_{\sigma_s}(\Delta)-Q_{\beta_s}(\Delta_B)\}
\le\frac{2a^2}{c_s\ln2}.
\]

因此

\[
\boxed{0\le\ell(s)-2sJ_U(\rho)\le\frac{a^2s^2}{c_s\ln2}.}
\tag{E18}
\]

实际严格正Choi保证 $\sigma$ 在参考支持上忠实；奇异输入先限制该支持。CP序及其常数对任意参考放大仍成立，所以此界没有隐藏 $\lambda_{min}(\rho)$。任意实际旁观信道一起纳入Bob输出后，证明相同。

### 11.3 全局最优包络导数可以合法交换

固定 $n,U$，定义 $\mathcal A=\arg\max_\rho t_K(\rho)$。每个有限 $s$ 的 $\ell(s,\rho)$ 对输入连续，而 (E18) 对所有输入统一；故 $J_U$ 是连续函数的统一极限，跨输入秩边界仍连续。

由紧致性与统一展开，

\[
\left.\frac{d}{ds^+}\max_\rho t_{F_s}(\rho)\right|_{s=0}
=2\max_{\rho\in\mathcal A}J_U(\rho).
\tag{E19}
\]

下界取在 $\mathcal A$ 上使 $J_U$ 最大的固定输入。上界取 $s_j\downarrow0$ 的全局最大输入 $\rho_j$，紧致取子列 $\rho_j\to\rho_*$；连续性和 $\ell=O(s_j)$ 保证 $\rho_*\in\mathcal A$，再用统一余项即可。全局最优集合不能换成局部驻点集合。

联合包络对 $F_s\otimes K$ 同理，真正在控制净增益变化的是

\[
2\left[\max_{\tau\in\arg\max t_{KK}}J_{U,1}^{(2)}(\tau)
-\max_{\rho\in\arg\max t_K}J_U(\rho)\right].
\tag{E20}
\]

这是一条严格、输入谱统一的全局响应接口；它尚未比较两个不同的最大集合。逐态的 $J_{joint}(\tau)\le J_{local}(\tau_1)$，不能把非最优边缘 $\tau_1$ 免费放入 $\arg\max t_K$。这仍是最终实际结构桥梁。

## 12. 对A的谱与有限包络定理的独立核查

A给出的两个结论均通过逐步核查。

第一，$\lambda=1-4p/3$、$q=(1+\lambda)/2=1-2p/3$。产品退极化的正展开为

\[
\mathcal N_p^{\otimes n}(\rho)=\sum_{S\subset[n]}\lambda^{|S|}(1-\lambda)^{n-|S|}\rho_S\otimes I/2^{n-|S|}.
\]

因 $\|\rho_S\|_\infty\le1$，逐项取范数得 $\|K\rho\|_\infty\le q^n$。纯输入时Bob与实际环境输出非零谱相同；混态再由凸性得 $\|K^c\rho\|_\infty\le q^n$。对 $\dim B_0=r_B$、$\dim E_0=r_E$，三角支撑

\[
\mathcal S=(B_0\otimes E)+(B\otimes E_0)
\]

的投影是 $P_{\mathcal S}=P_{B_0}\otimes I+I\otimes P_{E_0}-P_{B_0}\otimes P_{E_0}$，因此实际 $W\rho W^\dagger$ 在其上的质量至多 $(r_B+r_E)q^n$。任何支撑于 $\mathcal S$ 的近似态与真实态的半迹距离至少 $1-(r_B+r_E)q^n$。这排除未经证明的低秩三角边界替代，不排除更一般的熵意义闭合。

第二，设统一展开 $\ell_s=2sJ+r$，$r\in[0,C_s s^2]$。记单块和联合的全局得分亏损分别为 $\delta$、$\Delta$，并定义

\[
\mathfrak A_1(s)=\max_\rho[2sJ_1(\rho)-\delta(\rho)],\qquad
\mathfrak A_{12}(s)=\max_\tau[2sJ_{12}(\tau)-\Delta(\tau)].
\]

局部最优值提升 $\alpha$ 与联合提升 $\beta$ 分别属于 $\mathfrak A_i+[0,C_s s^2]$。故

\[
\left|[G(F_s,K)-G(K,K)]-[\mathfrak A_{12}(s)-\mathfrak A_1(s)]\right|\le C_s s^2.
\]

两个非负余项相减的绝对值至多一个统一上界，常数不是 $2C_s$。此式保留了有限亏损，避免把非最优高响应输入误认为全局最优响应。它仍含一个需要真实结构比较的优化包络。

## 13. 全块长玩具模型的独立核查与必要基底约定

本节核查主控/C/D给出的结构校准模型，不是实际 $K_n$。令单qubit信道

\[
F(\rho)=\tfrac12\rho\text{（Bob旗标0）}\oplus\tfrac12\Delta_X(\rho)\text{（Bob旗标1）},
\]

其中 $X$ 必须明确为Pauli-$X$，即坏分支测量/去相干在 $\{|+\rangle,|-\rangle\}$ 基底。完整互补输出为好分支的常态加坏分支的同一测量记录，并保留环境旗标。设 $A_n^{toy}=\max t_{F^{\otimes n}}$、$J\sim\operatorname{Bin}(n,1/2)$、$v_n=\mathbb E|J-n/2|$、$U_n=n/2-v_n$。已核验

\[
\boxed{\max(0,U_n-2)\le A_n^{toy}\le U_n.}
\tag{E21}
\]

**上界。** 旗标图样给好位置集合 $S$、坏位置的经典测量记录 $X_{S^c}$，条件相干信息恰为 $S(A_S|X_{S^c})$。它不超过 $|S|$，也不超过输入熵 $s=S(\rho)$（一般相干信息上界 $I_c\le S(\rho)$）。因此

\[
t_{F^{\otimes n}}(\rho)\le2\mathbb E\min(s,J)-s.
\]

右侧为关于 $s$ 的凹分段线性函数，在二项分布的中位数处最大。对称性给最大值 $U_n$；奇数 $n$ 的中间半整数区间是平台。

**下界。** 取 $k=\lfloor n/2\rfloor$，随机均匀二进制 $n\times k$ 矩阵 $G$；令 $\rho_G$ 为其像空间在计算/$Z$基底中的均匀混合，输入熵 $\operatorname{rank}G$。坏位置的Pauli-$X$测量结果对每个计算基码字均匀，独立于码字标签，所以好位置的条件状态恰为限制码 $G_S$ 的均匀混合，条件相干信息 $\operatorname{rank}G_S$。

对均匀 $j\times k$ 二进制矩阵，若 $j\ge k$，右零空间大小满足 $\mathbb E2^{nullity}=1+(2^k-1)2^{-j}\le2$；Jensen给 $\mathbb E nullity\le1$。若 $j<k$，转置后相同，故一般 $\mathbb E[\min(j,k)-\operatorname{rank}G_S]\le1$。于是

\[
\mathbb E_Gt_{F^{\otimes n}}(\rho_G)
\ge2\mathbb E\min(k,J)-k-2=U_n-2.
\]

至少一个矩阵达到平均下界；纯输入另给0。这是所有 $n\ge1$ 的存在性证明，没有数值拟合。

**基底失效检查。** 若坏分支改为计算/$Z$基去相干，但仍用相同计算基码混合，则条件相干信息变为 $\operatorname{rank}G-\operatorname{rank}G_{S^c}$，不是 $\operatorname{rank}G_S$；下界证明会失效。此时必须把码整体旋转到互补的Hadamard基。这个基底约定已向主控和C明确提醒。

中心二项式给

\[
v_{2m}=m\binom{2m}{m}/4^m,\qquad
v_{2m+1}=(2m+1)\binom{2m}{m}/2^{2m+1}.
\]

Stirling因此给 $v_n=\sqrt{n/(2\pi)}+O(n^{-1/2})$，于是

\[
A_n^{toy}=\frac n2-\sqrt{\frac n{2\pi}}+O(1),\quad
G_n^{toy}=(2-\sqrt2)\sqrt{\frac n{2\pi}}+O(1),
\]
\[
\frac{v_n}{n}\le\frac12-\frac{A_n^{toy}}n\le\frac{v_n+2}{n}.
\tag{E22}
\]

这些常数及尾区间通过独立核查。它解释了一种确实产生有效尾界的机制：随机可用位置数量的二项涨落与全块编码维数相匹配；平方根尺度从机制导出，并未预先猜测。将此机制移植到实际加权singlet核，仍需新的物理结构定理。

## 14. 最终独立审查：多个真实方向的CP打包与泄漏支付

这一节对主控/C/D新增的实际桥梁作最终核查；结论成立。

固定有限协变酉族 $U_j$，令 $K_j=K\operatorname{Ad}_{U_j}$。选择 $p_j\ge0$ 使

\[
\sum_jp_jK_j\le_{CP}K,\qquad r=\sum_jp_j<1,\qquad q=1-r.
\]

残余信道 $F=(K-\sum_jp_jK_j)/q$ 为CPTP。对固定输入及完整纯化，$J_j$ 采用 (E16) 的DPI缺陷。则

\[
\boxed{\sum_jp_jJ_j\le I(R:H\mid B)\le I(R:E).}
\tag{E23}
\]

**实际仪器与标量效应。** CP Radon–Nikodym定理在固定实际Stinespring的最小环境子空间给出效应 $D_j\ge0$、$D_f\ge0$，和为I，对应CP子信道 $p_jK_j$、$qF$。使用单个正根环境Kraus $\sqrt{D_j}$ 给出高效仪器；非最小实际环境上按支持延拓。每个子信道的输入效应分别为 $p_jI$、$qI$，所以对任意量子参考，结果记录 $H$ 与 $R$ 独立。各成功分支的得分由协变性等于 $t_K(\rho)$，完整价格恒等式因此给

\[
q[t_F(\rho)-t_K(\rho)]=2I(R:H\mid B).
\tag{E24}
\]

这里无需每个实际分支等距在相同浴坐标中恰等于 $WU_j$；其Bob子信道及纯化等距性已保证得分一致，环境等距不会改变互补熵。

**凸性与响应。** 固定纯化时 $t_F(\rho)=-2S(R|B)_{(id\otimes F)\psi}-S(\rho)$，由条件熵凹性知它对信道凸。且

\[
F-K=q^{-1}\sum_jp_j(K-K_j).
\]

因此在原 $K$ 的切线下界给

\[
t_F(\rho)-t_K(\rho)\ge\frac2q\sum_jp_jJ_j.
\]

结合 (E24) 得第一个不等式。测量 $E\to H$ 的条件数据处理给 $I(R:H|B)\le I(R:E|B)$；原始 $RBE$ 是纯态，因此 $I(R:E|B)=S(R)+S(E)-S(B)=I(R:E)$，得第二个不等式。所有参考与原环境均保留，没有使用一般错误的CMI环境熵上界。

对任意实际旁观信道，打包约束可张量旁观信道，全部Bob输出合并，证明不变。

**SDP。** 令 $C>0$ 为原信道未归一化Choi，$C_j$ 为 $K_j$ 的同约定Choi。精确打包值为

\[
P(\rho)=\max_{p_j\ge0}\left\{\sum_jp_jJ_j:\sum_jp_jC_j\preceq C\right\}
=\min_{Y\succeq0}\left\{\operatorname{Tr}(CY):\operatorname{Tr}(C_jY)\ge J_j\ \forall j\right\}.
\tag{E25}
\]

拉格朗日函数为 $\operatorname{Tr}(CY)+\sum_jp_j[J_j-\operatorname{Tr}(C_jY)]$，故对偶符号如上。$C>0$ 保证取全部足够小的严格正 $p_j$ 为严格可行点，对偶也可用充分大的正标量单位阵严格可行；目标有限，强对偶成立。约束取迹给 $\sum_jp_j\le1$，可行集紧致。

若最优权重在 $r=1$ 边界，用 $(1-\epsilon)p_j$ 逼近后对 (E23) 取极限，得到 $P(\rho)\le I(R:E)$。单一方向取 $p=1/m_U$ 给 $J_U\le m_U I(R:E)$；$m_U=1$ 为零响应的平凡情况。

**三个核查注意。** 第一，$z=1,i$ 的两个相位测量有相同的 $\operatorname{Ad}_U$、同一个 $J_U$ 和同一CP资源，不能当作两份独立权重免费重复计算。第二，任意对偶可行 $Y$ 只给打包最优值的上界；不能把任意 $\operatorname{Tr}(CY)$ 声称为泄漏下界。要认证泄漏下界，使用原始可行权重，或使用已精确求解/强对偶识别的最优值。第三，最小浴的RN实现可能非局部，若后续要求位点局部支持，还须另行证明；(E23) 本身不需要该支持假设。

(E23) 是真实加权CP可实现性到完整参考泄漏的严格比较，超出了各方向分别套一个通用熵成本。但它仍未比较局部与联合的全局最优响应包络，也未给 $G_n$ 尾界。

