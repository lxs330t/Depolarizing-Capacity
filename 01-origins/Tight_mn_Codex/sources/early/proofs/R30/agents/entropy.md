# 第30轮 C：真实 CP 响应、交叉参考缺陷与带符号熵机制

日期：2026-10-25。全部熵和相对熵以 2 为底；BKM 核使用自然对数，因此公式中显式保留 \(\ln2\)。本报告只写有限维数学结论，不声称文献优先权。与 A、D、E 交叉核查的模型同源结果不等于外部同行评审。

**最终状态：没有得到原退极化完整 singlet 模型的有效 \(G_n\) 尾界。** 正面结果是：把同一真实误差方向的失败支付从通用随机酉熵包络进一步定位到一个参考敏感的相对熵数据处理缺陷；给出全输入秩统一的二阶余项；从而获得有限、保留近最优亏损的优化响应比较。负面结果是：一个可降解旗标模型中，局部得分恒为零、全部局部有限信用为零、完整共同记忆信息阶成立，但两次使用仍有正净收益。主控进一步得到该模型全块长 \(\sqrt n\) 校准，C、D 独立核查。

## C1. 对象与研究目标

原模型为
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\qquad0<p<\frac14,
\]
\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\qquad
K=K_n=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\]
\(V_n\) 保留整个 singlet 空间的全部重数。对任意信道 \(F\)，设 \(R\) 完全纯化输入，定义
\[
t_F(\rho)=2I_c(F,\rho)-S(\rho)
=2S(F\rho)-2S(F^c\rho)-S(\rho).
\tag{C1}
\]
\[
a=\max_\rho t_K(\rho),\quad
b=\max_\tau t_{K\otimes K}(\tau),\quad G=b-2a.
\]
联合输入在 \(A_n\otimes A_n\) 上。两个实际噪声块和全部参考系统始终保留。

令 \(U\) 是一个输入 singlet 上的物理置换酉，\(\widehat U\) 是 Bob 上同一个置换。实际独立噪声给协变性
\[
K\circ\operatorname{Ad}_U=\operatorname{Ad}_{\widehat U}\circ K.
\tag{C2}
\]
定义实际完全正支配成本
\[
m=m_U:=\inf\{c\ge1:K\circ\operatorname{Ad}_U\le_{\rm CP}cK\}.
\tag{C3}
\]
在原模型中实际 Choi 严格正，故 \(m<\infty\)。对支持在 \(k\) 个物理位置的置换，真实 Pauli 加权右乘给
\[
m_U\le r_p^{2k},\qquad r_p=\sqrt{\frac{3(1-p)}p}.
\tag{C4}
\]
这只是可用的物理上界；可以使用更小的实际压缩 Choi 成本。以下常数不含输入最小本征值。

## C2. 真实去卷积参数与同输入响应

对
\[
0\le s\le\frac1{m-1}
\]
定义
\[
F_s=(1+s)K-sK\circ\operatorname{Ad}_U.
\tag{C5}
\]
若 \(m=1\)，完全正映射 \(K-K\operatorname{Ad}_U\) 的迹在任意输入上为零，故该映射为零，\(F_s=K\)。下面仅讨论 \(m>1\)。

因为 \(K\operatorname{Ad}_U\le_{\rm CP}mK\)，有
\[
F_s\ge_{\rm CP}[1-s(m-1)]K\ge_{\rm CP}0.
\]
\(F_s\) 保迹，因此是真实信道。它正是平衡检验中
\[
s=(M^2-1)^{-1}
\]
时的失败信道。设
\[
r=\frac{s}{1+s}=M^{-2},\qquad\mathcal V=\operatorname{Ad}_{\widehat U}.
\]
协变性给
\[
F_s=\frac{\operatorname{id}-r\mathcal V}{1-r}\circ K,
\quad
K=\mathcal D_r\circ F_s,
\quad
\mathcal D_r=(1-r)\sum_{j\ge0}r^j\mathcal V^j.
\tag{C6}
\]
后一映射是随机酉信道，故对同一个输入和任意实际旁观信道 \(L\)，
\[
\ell_U(s,\rho):=t_{F_s\otimes L}(\rho)-t_{K\otimes L}(\rho)\ge0.
\tag{C7}
\]
所有出现的 Bob 系统包括 \(L\) 的实际输出，不把它变成免费辅助资源。

固定输入 \(\rho\)，取连续的典范纯化 \(\psi_\rho\)（例如 \(\sqrt\rho\) 典范纯化）。令
\[
\sigma=(\operatorname{id}_R\otimes K\otimes L)(\psi_\rho),\quad
\sigma^U=(I_R\otimes\widehat U\otimes I)\sigma(I_R\otimes\widehat U^\dagger\otimes I),
\]
\[
\beta=\operatorname{Tr}_R\sigma,\quad\beta^U=\operatorname{Tr}_R\sigma^U,\quad
\delta=\sigma-\sigma^U,\quad\delta_B=\operatorname{Tr}_R\delta.
\tag{C8}
\]
实际 CP 支配在所有参考扩张上给
\[
\sigma^U\le m\sigma,\qquad\beta^U\le m\beta.
\tag{C9}
\]
由于 \(\sigma^U\) 与 \(\sigma\) 酉等价、秩相同，支配还保证它们支持相同。在该共同支持上，以下逆和对数均合法；这也覆盖奇异输入和不忠实旁观信道。

设
\[
\sigma_u=\sigma+u\delta,
\qquad\beta_u=\beta+u\delta_B,
\quad 0\le u<\frac1{m-1}.
\tag{C10}
\]
它们是 \(F_u\otimes L\) 的参考—Bob 及 Bob 态，并满足
\[
\sigma_u\ge c_u\sigma,\quad\beta_u\ge c_u\beta,
\qquad c_u=1-u(m-1)>0.
\tag{C11}
\]

## C3. 内禀响应系数是一个完整参考数据处理缺陷

对部分迹 \(\mathcal T=\operatorname{Tr}_R\)，记
\[
\mathfrak d_{\mathcal T}(\omega\|\nu)
=D(\omega\|\nu)-D(\mathcal T\omega\|\mathcal T\nu)\ge0.
\]
定义
\[
\boxed{
J_U(\rho;K\otimes L)
=D(\sigma^U\|\sigma)-D(\beta^U\|\beta)\ge0.
}
\tag{C12}
\]
它不是仅 Bob 输出的熵响应；完整参考 \(R\) 不可省略。由 CP 支配，
\[
0\le J_U\le D(\sigma^U\|\sigma)\le\log_2m.
\tag{C13}
\]

**定理 C3.1（有限响应积分）。** 对上面的所有对象，
\[
\boxed{
\frac12\ell_U'(u)
=\mathfrak d_{\mathcal T}(\sigma^U\|\sigma_u)
-\mathfrak d_{\mathcal T}(\sigma\|\sigma_u),
\qquad
\ell_U'(0)=2J_U.
}
\tag{C14}
\]

证明：输入熵固定，故
\[
\ell_U(u)=2[S(\beta_u)-S(\sigma_u)-S(\beta)+S(\sigma)].
\]
利用 \(\operatorname{Tr}\delta=\operatorname{Tr}\delta_B=0\)，
\[
\frac12\ell_U'(u)
=\operatorname{Tr}\delta\log_2\sigma_u
-\operatorname{Tr}\delta_B\log_2\beta_u.
\]
因为 \(S(\sigma^U)=S(\sigma)\)、\(S(\beta^U)=S(\beta)\)，有
\[
D(\sigma^U\|\sigma_u)-D(\sigma\|\sigma_u)
=\operatorname{Tr}(\sigma-\sigma^U)\log_2\sigma_u,
\]
Bob 亦同。相减即得 (C14)。在 \(u=0\) 时第二个数据处理缺陷为零，得到导数。

这给出失败支付的真实首项，而不是从一个辅助包络猜首项。

## C4. CP 边界也可积的支付界

由 (C14) 中第二个缺陷非负，
\[
\frac12\ell_U'(u)
\le D(\sigma^U\|\sigma_u)
\le\log_2\frac{m}{1-u(m-1)}.
\tag{C15}
\]
最后一步用 \(\sigma^U\le(m/c_u)\sigma_u\)。积分得
\[
\boxed{
\ell_U(s)\le2s\left[\log_2m+\frac{\chi(s(m-1))}{\ln2}\right],
\quad
\chi(y)=1+\frac{1-y}{y}\ln(1-y).
}
\tag{C16}
\]
定义 \(\chi(0)=0,\chi(1)=1\)。因此 \(0\le\chi(y)\le1\)。即使 \(s(m-1)=1\)，导数的对数奇异可积，有限维熵连续性把该不等式延拓到 CP 边界。这一精化由 E 独立核查并提出。

在真实平衡检验中记
\[
\alpha=c^2\varepsilon^2,
\qquad\eta=\alpha(M^2-1)=\frac\alpha s.
\]
故
\[
\boxed{
\eta\ell_U(s,\rho)
\le2\alpha\left[\log_2m+\frac{\chi(s(m-1))}{\ln2}\right]
\le2\alpha\log_2(e m).
}
\tag{C17}
\]
这把支付绑定到实际 CP 成本 \(m_U\)，不因人为选择过大的 \(M\) 引入额外 \(\log M\) 因子。对固定物理支持 \(k\)，(C4) 给
\[
\eta\ell_U
\le2\alpha\left[1/\ln2+k\log_2\frac{3(1-p)}p\right].
\tag{C18}
\]
它与任意外部量子记忆维数无关。它控制的是支付，不是 \(G_n\) 本身。

## C5. 全输入秩统一的二阶余项

定义自然对数 BKM 二次型
\[
Q_\omega(X)=\int_0^\infty
\operatorname{Tr}\left[X(\omega+tI)^{-1}X(\omega+tI)^{-1}\right]dt.
\tag{C19}
\]
部分迹数据处理的二阶展开给
\[
Q_{\sigma_u}(\delta)\ge Q_{\beta_u}(\delta_B).
\tag{C20}
\]
因此
\[
\ell_U''(u)
=\frac2{\ln2}[Q_{\sigma_u}(\delta)-Q_{\beta_u}(\delta_B)]\ge0.
\]
也就是说，同输入相干信息对这里的仿射信道外推是凸的。

**定理 C5.1（统一展开）。** 设 \(a_m=\max\{1,m-1\}\)，\(c_s=1-s(m-1)>0\)。则
\[
\boxed{
\begin{aligned}
\ell_U(s,\rho)
={}&2sJ_U(\rho)
 +\frac2{\ln2}\int_0^s(s-u)
 [Q_{\sigma_u}(\delta)-Q_{\beta_u}(\delta_B)]du,\\
0\le{}&\ell_U(s,\rho)-2sJ_U(\rho)
\le\frac{a_m^2s^2}{c_s\ln2}.
\end{aligned}
}
\tag{C21}
\]
余项对所有输入、完整参考及实际旁观系统统一。

证明余项界：由 (C9)，
\[
-(m-1)\sigma\le\delta\le\sigma.
\]
置 \(A=\sigma^{-1/2}\delta\sigma^{-1/2}\)，则 \(\|A\|\le a_m\)。谱分解中使用标量不等式
\[
\frac{\ln x-\ln y}{x-y}\le\frac{x^{-1}+y^{-1}}2
\]
给
\[
Q_\sigma(\delta)\le\operatorname{Tr}\delta\sigma^{-1}\delta
=\operatorname{Tr}\sigma A^2\le a_m^2.
\]
由 \(\sigma_u\ge c_u\sigma\) 的 resolvent 比较，
\[
Q_{\sigma_u}(\delta)\le c_u^{-1}Q_\sigma(\delta)\le a_m^2/c_s.
\]
这里比较可用正 Kronecker resolvent 二次型严格实现，不需要假设 \(\delta\) 正或与 \(\sigma\) 交换。再用 (C20) 和 Taylor 积分余项即可。

当输入秩变化时，(C21) 的常数保持不变；没有隐藏 \(\lambda_{\min}(\rho)^{-1}\)。对固定支持 \(k\)，可用 (C4) 选只依赖 \(p,k\) 的常数，因而点态展开的余项还对总块长统一。

## C6. 同一输入的局部响应与联合响应之差：两个真实数据处理缺陷

令 \(\psi_{RA_1A_2}\) 纯化任意联合输入 \(\tau\)。先作用实际块1，再作用实际块2，所得态记为
\[
\omega_{RB_1B_2E_2}.
\]
上标 \(U\) 表示在 \(B_1\) 上作用 \(\widehat U\)。局部响应 \(J_U^{(1)}(\tau_1)\) 的完整参考必须是 \(RA_2\)；经块2等距后可等价保留 \(RB_2E_2\)。联合响应 \(J_U^{(12)}(\tau)\) 的参考只有 \(R\)，Bob 包括 \(B_1B_2\)。于是
\[
\begin{aligned}
J_U^{(1)}(\tau_1)
={}&D(\omega_{RB_1B_2E_2}^U\|\omega_{RB_1B_2E_2})
-D(\omega_{B_1}^U\|\omega_{B_1}),\\
J_U^{(12)}(\tau)
={}&D(\omega_{RB_1B_2}^U\|\omega_{RB_1B_2})
-D(\omega_{B_1B_2}^U\|\omega_{B_1B_2}).
\end{aligned}
\]
因此
\[
\boxed{
\begin{aligned}
J_U^{(1)}(\tau_1)-J_U^{(12)}(\tau)
={}&\left[D(\omega_{RB_1B_2E_2}^U\|\omega_{RB_1B_2E_2})
-D(\omega_{RB_1B_2}^U\|\omega_{RB_1B_2})\right]\\
&+\left[D(\omega_{B_1B_2}^U\|\omega_{B_1B_2})
-D(\omega_{B_1}^U\|\omega_{B_1})\right]\ge0.
\end{aligned}
}
\tag{C22}
\]
两项分别是丢弃实际 \(E_2\) 与实际 \(B_2\) 的相对熵数据处理缺陷。这与此前有限去卷积的交叉 CMI 分解同向，但现在给出真正的首阶物理系数。

**关键限制：** (C22) 比较的是同一 \(\tau\) 的边缘与联合响应。它不比较“重新选取的全局单块优化器”与“全局联合优化器”的响应。

### C6.1 与此前真实环境泄漏的直接桥梁

下面的短联系由主控提出，C 独立核查。它不需要新噪声模型，也不丢弃环境相干。

令 \(m>1\)、\(s_*=(m-1)^{-1}\)、\(q=m^{-1}\)。由 (C5)，有实际 CP 仪器分解
\[
K=qK\operatorname{Ad}_U+(1-q)F_{s_*}.
\tag{C22a}
\]
每个子映射的输入效应都是对应概率乘以 \(I\)。CP Radon–Nikodym/Stinespring 仪器实现给出原实际环境上的高效二结果仪器 \(H\)；因此对完整参考恰有 \(I(R:H)=0\)。该仪器可能需要整个环境：使用全局最小 \(m_U\) 时不能额外声称它只作用于 \(k\) 个浴位置。

协变性保证第一支参考—Bob 态由 Bob 酉变换相联，相干信息与根相同。相干信息的旗标恒等式给
\[
\boxed{
I(R:H\mid B)=\frac{1-q}{2}\,\ell_U(s_*,\rho).
}
\tag{C22b}
\]
这里对有旁观信道的情形取全部实际 Bob 输出 \(B\)。原 \(RBE\) 纯，条件数据处理给
\[
I(R:H\mid B)\le I(R:E\mid B)=I(R:E).
\]
利用 (C21) 的凸性下界在端点的连续延拓，
\[
\ell_U(s_*,\rho)\ge2s_*J_U(\rho),
\]
故
\[
\boxed{J_U(\rho;K\otimes L)\le m_U\,I(R:E)_{K\otimes L,\rho}.}
\tag{C22c}
\]
\(E\) 必须是 \(K\otimes L\) 的完整环境；一般不能只保留被探测那块的环境。\(m=1\) 时 \(J_U=0\)，另行成立。若只使用一个显式物理 lift 的成本上界 \(m_{\rm phys}\ge m_U\)，同样证明给 \(J_U\le m_{\rm phys}I(R:E)\)，并可保留那个实际仪器的支持。

此式把新的参考敏感响应连接到此前的泄漏/近最优工具。它不允许把多个探针的右侧重复相加后当作累计支付：同一泄漏可能被很多不同条件检验重复读取，仍需一个联合比较或望远镜规律。

### C6.2 同一实际仪器中的整族支付与 Choi packing

D 提出并由 C 独立核查如下整族版本，主控给出其有限 SDP 表示。它替代对多个独立探针重复收费的无根据步骤。

取有限个协变置换方向 \(U_1,\ldots,U_m\) 及非负权重 \(p_j\)，满足
\[
\sum_jp_jK\operatorname{Ad}_{U_j}\le_{\rm CP}K,
\qquad r=\sum_jp_j<1,\qquad q=1-r.
\]
定义一个实际残余信道
\[
F=\frac{K-\sum_jp_jK\operatorname{Ad}_{U_j}}q.
\tag{C22d}
\]
这些 CP 子映射构成同一个原浴仪器；每支输入效应分别为 \(p_jI\) 与 \(qI\)，所以 \(I(R:H)=0\)。所有协变分支的相干信息等于根值，旗标恒等式精确给
\[
\boxed{q[t_F(\rho)-t_K(\rho)]=2I(R:H\mid B).}
\tag{C22e}
\]
设 \(\sigma_j^U\) 是同一根参考—Bob 态在 Bob 上对应的酉变换。沿实际 CP 线段
\[
K_\theta=K+\theta(F-K),\qquad0\le\theta\le1,
\]
固定输入的相干信息凸性，以及根态方向导数的线性性，给
\[
t_F(\rho)-t_K(\rho)
\ge\left.\frac d{d\theta}t_{K_\theta}(\rho)\right|_{0^+}
=\frac2q\sum_jp_jJ_{U_j}(\rho).
\]
同一原纯态 \(RBE\) 上的条件数据处理再给
\[
\boxed{
\sum_jp_jJ_{U_j}(\rho)
\le I(R:H\mid B)
\le I(R:E).
}
\tag{C22f}
\]
整个证明保留完整参考。对一个被检验块和实际旁观信道，所有 Bob 与环境输出都可保留。还可用第二块的实际等距和链式法则得到
\[
I(R:H\mid B_1B_2)\le I(RA_2:H\mid B_1),
\]
因为两者之差是
\(I(B_2:H|B_1)+I(E_2:H|B_1B_2R)\ge0\)。因此联合版本的价格也受被检验块、以 \(RA_2\) 为完整参考的局部泄漏控制。

令 \(C\) 为一致归一化的根 Choi，\(C_j\) 为 \(K\operatorname{Ad}_{U_j}\) 的 Choi。对固定输入，定义整族可支付响应
\[
\mathcal J_{\rm pack}(\rho)
=\max\left\{\sum_jp_jJ_{U_j}(\rho):p_j\ge0,\ \sum_jp_jC_j\le C\right\}.
\tag{C22g}
\]
\(\operatorname{Tr}C_j=\operatorname{Tr}C\) 自动给 \(\sum p_j\le1\)。\(r=1\) 的可行边界用 \(p\mapsto(1-\epsilon)p\) 和极限处理，(C22f) 仍成立。因此
\[
\boxed{\mathcal J_{\rm pack}(\rho)\le I(R:E).}
\tag{C22h}
\]
该量有精确对偶
\[
\mathcal J_{\rm pack}(\rho)
=\min_{Y\ge0}\left\{\operatorname{Tr}(CY):
\operatorname{Tr}(C_jY)\ge J_{U_j}(\rho)\ \text{对全部 }j\right\}.
\tag{C22i}
\]
实际 \(C>0\) 时，充分小的全部严格正 \(p_j\) 给原问题严格可行，充分大的 \(Y=tI>0\) 给对偶严格可行；标准有限维 Slater 论证给强对偶和最优值达到。这个 SDP 是有限族的确切结构表示，不是数值包络。

最小实际 Kraus 坐标中，\(W U_j=(I\otimes T_j)W\)，由可逆 Kraus/Choi congruence，packing 约束等价于
\[
\boxed{\sum_jp_jT_j^\dagger T_j\le I_E.}
\tag{C22j}
\]
转置只取决于 Choi 向量化约定，不改变半正定不等式。原非最小物理浴上，对选定的具体 lifts 使用同一不等式仍是充分条件；但最优最小浴 packing 可能是非局部操作，不能免费附加物理支持结论。

**方法意义和限制：** (C22f) 对整批真实误差方向只使用一次同一环境泄漏，解决了逐个单探针泄漏上界不能相加的问题。尚需一个下界说明净联合收益或未支付的交叉边界收益必定在此受 CP 预算约束的整族响应中可见。代数方向完整不保证这个下界；(C22h) 本身也不导出 \(G_n\) 尾界。

### C6.3 从输入置换扩展到真实 Bob Pauli 轨道

主控注意到：C2–C7 的响应、CP packing 和泄漏证明真正需要的只是输出轨道
\[
K_j=\operatorname{Ad}_{V_j}\circ K,
\]
以及相应 CP 支配，并不需要存在输入酉 \(U_j\) 使 \(K_j=K\operatorname{Ad}_{U_j}\)。理由是所有根参考—Bob 态和轨道态都由同一个 Bob 酉相联，熵相同，所以所有方向导数、凸性、CP-RN 旗标证明不变。

输入协变性只在另一件事情中必需：把平衡仪器的成功分支解释成“同一个 \(K\) 作用于合法过滤输入”。下述输出 Pauli 探针不能未经证明获得这种输入后验解释。

对单物理 qubit，实际 Pauli 权重逐项给
\[
\boxed{
\mathcal N_p-\theta\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}\mathcal N_p
=q\operatorname{id},
\quad
\theta=\frac p{3-p},\quad q=\frac{3-4p}{3-p}=1-3\theta.
}
\tag{C22k}
\]
证明：移位和的恒等 Pauli 系数为 \(p\)，每个非恒等 Pauli 系数为 \((3-p)/3\)；代入 \(\theta\) 后非恒等项为零，恒等项为 \(q\)。原 \(0<p<1/4\) 内所有概率严格合法。

对 \(K_n\) 在位置 \(j\) 张量并限制同一 singlet 输入，定义仅移去该位置噪声的实际残余信道 \(K_n^{\setminus j}\)。则
\[
K_n=\theta\sum_a\operatorname{Ad}_{\sigma_a^{(j)}}K_n+qK_n^{\setminus j}.
\tag{C22l}
\]
在相同输入、完整参考上令
\[
J_{j,a}(\rho;K_n)
=D(\sigma_{RB}^{j,a}\|\sigma_{RB})-D(\sigma_B^{j,a}\|\sigma_B).
\]
同一实际单浴位置仪器的精确价格和 packing 给
\[
q[t_{K_n^{\setminus j}}(\rho)-t_{K_n}(\rho)]
=2I(R:H_j\mid B),\qquad
\theta\sum_aJ_{j,a}(\rho;K_n)\le I(R:H_j\mid B).
\tag{C22m}
\]
这里 \(K_n^{\setminus j}\) 是被精确支付的残余分支，不能作为免费的合法原资源比较态。这是对已有真实噪声增量工具的精确响应连接，不声称噪声增量思想首创。

若定义真实退极化半群
\[
\mathcal L=\sum_{a=x,y,z}(\operatorname{Ad}_{\sigma_a}-\operatorname{id}),
\qquad p(t)=\frac34(1-e^{-4t}),
\]
则 \(e^{t\mathcal L}=\mathcal N_{p(t)}\)：每个非恒等 Pauli 的生成元本征值为 \(-4\)。对全部物理位置同时加噪的 \(K_t\)，
\[
\frac d{dt}I_c(K_t,\rho)=-\sum_{j,a}J_{j,a}(\rho;K_t).
\]
因此
\[
\boxed{
I(R:E)_{K_p,\rho}
=\int_0^{-\frac14\ln(1-4p/3)}\sum_{j,a}J_{j,a}(\rho;K_t)dt.
}
\tag{C22n}
\]
\(J\) 使用以 2 为底的相对熵，所以没有额外 \(\ln2\) 因子。\(t=0\) 可能秩奇异，等式按 improper 积分及有限维熵连续性解释。若保留一个始终有噪声的旁观信道，则右侧给从零噪声第一块到目标噪声第一块的泄漏增量，不能把旁观信道原本的泄漏当作零。

### C6.4 不重复使用最终态泄漏的有序噪声累计

定义同一输入域上的实际中间信道
\[
K^{[j]}=(\mathcal N_p^{\otimes j}\otimes\operatorname{id}^{\otimes(n-j)})\operatorname{Ad}_{V_n},
\qquad j=0,\ldots,n.
\]
令
\[
\ell_j=I(R:E_1\cdots E_j)_{K^{[j]},\rho},\qquad\ell_0=0.
\]
固定完整输入纯化后，实际增加第 \(j\) 个浴给
\[
\ell_j-\ell_{j-1}=I(R:E_j\mid E_1\cdots E_{j-1})\ge0.
\tag{C22o}
\]
在当前第 \(j\) 个有噪位置应用 (C22k)，残余信道恰为 \(K^{[j-1]}\)。相同输入熵不变，故
\[
t_{K^{[j-1]}}-t_{K^{[j]}}=2(\ell_j-\ell_{j-1}).
\]
于是该实际单步仪器满足
\[
I(R:H_j\mid B)=q(\ell_j-\ell_{j-1}),
\qquad
\theta\sum_aJ_{j,a}(\rho;K^{[j]})\le q(\ell_j-\ell_{j-1}).
\]
逐项相加得到主控提出、C 与 D 独立核验的整块累计桥梁
\[
\boxed{
\frac p{3-4p}\sum_{j=1}^n\sum_{a=x,y,z}
J_{j,a}(\rho;K^{[j]})
\le I(R:E_1\cdots E_n)_{K_n,\rho}.
}
\tag{C22p}
\]
所有位置只使用同一真实环境链式泄漏一次，无须额外 Shearer 假设。中间信道的 Choi 可能不严格正，但当前有噪坐标的 Pauli CP 支配给共同输出支持，足以使响应导数有限；其成本仍可取 \(3(1-p)/p\)。

**关键范围：** 求和中的响应在不同的有序噪声轮廓 \(K^{[j]}\) 上计算，不能把它们全部替换为最终 \(K_n\) 上的响应。洁净位置是明确记录的分析中间对象，不是免费原资源。若下一步要用该式控制净联合收益，必须另外控制不同轮廓间的比较输入重优化和实际交叉边界；(C22p) 尚未单独完成这件事。

## C7. 全局优化响应：必须保留亏损定价

记
\[
\delta(\rho)=a-t_K(\rho),\qquad
\Delta(\tau)=b-t_{K\otimes K}(\tau),
\]
\[
\alpha(s)=a(F_s)-a(K),\qquad
\beta(s)=b(F_s,K)-b(K,K).
\]
它们精确满足
\[
\alpha(s)=\max_\rho[\ell_U^{(1)}(s,\rho)-\delta(\rho)],\qquad
\beta(s)=\max_\tau[\ell_U^{(12)}(s,\tau)-\Delta(\tau)].
\tag{C23}
\]
所以胜出输入自动处于由真实 \(\ell\) 控制的根近最优窗口，而不能要求联合优化器的边缘也近最优。

定义有限响应包络
\[
\mathcal A_1(s)=\max_\rho[2sJ_U^{(1)}(\rho)-\delta(\rho)],
\quad
\mathcal A_{12}(s)=\max_\tau[2sJ_U^{(12)}(\tau)-\Delta(\tau)].
\tag{C24}
\]
令 \(C_s=a_m^2/(c_s\ln2)\)。由全输入统一展开，
\[
\mathcal A_1(s)\le\alpha(s)\le\mathcal A_1(s)+C_s s^2,
\quad
\mathcal A_{12}(s)\le\beta(s)\le\mathcal A_{12}(s)+C_s s^2.
\]
由于
\[
G(F_s,K)-G(K,K)=\beta(s)-\alpha(s),
\]
得到 A 独立提出并核查的有限形式
\[
\boxed{
\left|G(F_s,K)-G(K,K)-[\mathcal A_{12}(s)-\mathcal A_1(s)]\right|
\le C_s s^2.
}
\tag{C25}
\]
这是一条实际量化比较，不是最终上界证书：两个包络仍含全局亏损。它的用途是明确应证明哪一条响应比较，并避免把它们替换成局部驻点。

对固定 \(n\)，\(J_U\) 是连续函数：\(\ell_U(s,\rho)/(2s)\) 是连续的有限维熵函数，(C21) 表明其一致收敛到 \(J_U\)。输入状态空间紧，故标准紧致最大化论证给
\[
\boxed{
\alpha'(0^+)=2\max_{\rho\in\operatorname{Opt}(K)}J_U^{(1)}(\rho),\qquad
\beta'(0^+)=2\max_{\tau\in\operatorname{Opt}(K\otimes K)}J_U^{(12)}(\tau).
}
\tag{C26}
\]
证明：下界用任一根优化器代入；上界取 \(s\)-优化器，其根亏损由 (C23) 为 \(O(s)\)，任何聚点属于根全局优化集，再用 \(J_U\) 连续性。此证明允许非唯一优化器与奇异输入。

**不能交换两个极限：** (C26) 的包络小 \(o(s)\) 是每个固定 \(n\) 的结论。即使 (C21) 对固定支持的余项常数统一，也不自动得到优化集稳定性的全 \(n\) 模数。跨块长必须优先使用有限形式 (C25)，或另外证明全局近最优集的稳定性。

### C7.1 响应包络与输入熵转换罚项的直接联系

对任意根信道 \(Q\)，定义
\[
c(Q)=\max_\rho I_c(Q,\rho),\qquad
\mathsf P(Q)=c(Q)-a(Q)\ge0.
\]
因为完整环境泄漏精确等于 \(I_c(Q,\rho)-t_Q(\rho)\)，故
\[
I(R:E)_{Q,\rho}\le\mathsf P(Q)+[a(Q)-t_Q(\rho)].
\tag{C26a}
\]
与 (C22c) 合并，
\[
J_U^{(1)}(\rho)\le m[\mathsf P(K)+\delta(\rho)],\qquad
J_U^{(12)}(\tau)\le m[\mathsf P(K\otimes K)+\Delta(\tau)].
\tag{C26b}
\]
当 \(2sm\le1\) 时，亏损定价的符号恰好给
\[
\boxed{
\mathcal A_1(s)\le2sm\mathsf P(K),\qquad
\mathcal A_{12}(s)\le2sm\mathsf P(K\otimes K).
}
\tag{C26c}
\]
例如第一式由
\(2sJ-\delta\le2sm\mathsf P(K)+(2sm-1)\delta\)
逐态取上确界得到。因此
\[
\alpha(s)\le2sm\mathsf P(K)+C_s s^2,
\quad
\beta(s)\le2sm\mathsf P(K\otimes K)+C_s s^2.
\tag{C26d}
\]
这是与相干信息—修正得分转换罚项的实际桥梁；\(\mathsf P\) 本身仍需控制，不能把它留在最终尾界中而宣称已闭合。尤其 \(\mathsf P(K\otimes K)\) 不应未经证明替换为 \(2\mathsf P(K)\)。

## C8. 与真实条件历史的连接

D 的有限返回历史账本中，每个活节点 \(v\) 的实际同输入失败损失为 \(\ell_v^{(12)}\)，到达概率 \(w_v\)，失败概率 \(\eta_v\)。支付为
\[
\mathcal C_{\mathcal T}=\sum_v w_v\eta_v\ell_v^{(12)}.
\]
由 (C17)，
\[
\boxed{
\mathcal C_{\mathcal T}\le
2\sum_v w_v\alpha_v\log_2(e m_{U_v}).
}
\tag{C27}
\]
在内点小去卷积参数下，还可按 (C21) 展开为
\[
\mathcal C_{\mathcal T}
=2\sum_v w_v\alpha_v J_{U_v}^{(12)}(\tau_v)
 +\mathcal R_{\mathcal T},\qquad
0\le\mathcal R_{\mathcal T}\le
\sum_vw_v\alpha_v C_{s_v}s_v.
\tag{C28}
\]
这是真正相同的 \(J_U\)：它同时出现于近最优响应包络和实际历史支付。

对返回的全部输入叶子 \(\zeta_h\)，\(\bar\tau=\sum_hq_h\zeta_h\)，D 的精确式为
\[
t_{K\otimes K}(\tau)-t_{K\otimes K}(\bar\tau)
=\mathcal C_{\mathcal T}+dS+2(\chi_E-\chi_B)-2\mathcal Q_{\mathcal T},
\tag{C29}
\]
其中 \(dS=S(\bar\tau)-S(\tau)\)，\(\mathcal Q\) 是匹配实际仪器、Bob 返回之前的条件信息价格之和。自适应树不必单调增加输入熵，所以不能在未经证明时假设 \(dS\ge0\)。

由完整记录和匹配价格，近联合最优输入满足 D 的上界
\[
t(\tau)-t(\bar\tau)\le3dS+3\mathcal C_{\mathcal T}+2\Delta(\tau).
\]
这个上界即使 \(dS<0\) 也成立：\(\chi_A=dS+I(R:H)\)，准备恒等式给 Jensen 缺陷至少 \(-3\chi_A\)，再用匹配价格 \(\mathcal P\le\Delta+\mathcal C\)。它仍未给所需的反方向残差控制。

当前最精确的实际缺口是：能否用实际加权核将 (C29) 中的带符号 Holevo 缺陷、(C22) 中的交叉参考缺陷，以及 (C24) 的有限局部重优化包络联系起来，使未支付联合收益可累计。分别控制各个正项不足以完成这一步。

## C9. 全相关路径的有限 BKM 表达式

对任意联合输入 \(\tau\)，令 \(\sigma=\tau_1\otimes\tau_2\)，\(H=\tau-\sigma\)。在共同输入支持上定义 \(\rho_u=\sigma+uH\)。实际输出记为 \(B\rho_u=(K\otimes K)\rho_u\)、\(E\rho_u=(K^c\otimes K^c)\rho_u\)。相对熵的积分余项给
\[
\boxed{
\Xi(\tau)=\frac1{\ln2}\int_0^1(1-u)
\left[Q_{\rho_u}(H)+2Q_{E\rho_u}(EH)-2Q_{B\rho_u}(BH)\right]du.
}
\tag{C30}
\]
证明：各项分别应用
\[
D(\rho_1\|\rho_0)=\frac1{\ln2}\int_0^1(1-u)Q_{\rho_u}(\rho_1-\rho_0)du
\]
及 \(I=D(\text{联合}\|\text{边缘乘积})\)。若端点奇异，取 \(u<1\) 后作有限熵连续极限；初始乘积态在其边缘支持上忠实。没有添加最小谱地板。

(C30) 说明只在一个点比较 Hessian 不能替代有限结论：完整相关路径中的实际权重会改变，而 Bob 项带负号。它本身是精确表示，不是新增 \(G_n\) 界。

## C10. 一个可降解模型：所有局部信用为零仍有净联合收益

本节是**不同信道的范围反例**，不能当作原退极化 \(K_n\) 的反例。

令 \(\Delta_X\) 为 qubit 的完全 \(X\) 基去相干信道，取自互补等距
\[
W_X|+\rangle=|+\rangle_B|+\rangle_E,
\qquad W_X|-\rangle=|-\rangle_B|-\rangle_E.
\]
定义双方均保留正交旗标的信道
\[
\mathcal F(\rho)=\tfrac12\rho\ \oplus\ \tfrac12\Delta_X(\rho),
\qquad
\mathcal F^c(\rho)=\tfrac12|e\rangle\langle e|\ \oplus\ \tfrac12\Delta_X(\rho).
\tag{C31}
\]
它可由两个等距的正交直和实现；交叉旗标在部分迹时消失。Bob 在第一支输出固定态、第二支恒等，即得到环境，所以 \(\mathcal F\) 可降解。

旗标熵相消给
\[
I_c(\mathcal F,\rho)=\tfrac12 S(\rho),\qquad
\boxed{t_{\mathcal F}(\rho)=0\quad\text{对所有输入}.}
\tag{C32}
\]
因此单块优化完全平坦，任何有限局部候选态的得分信用均为零。

对任意量子记忆 \(C\)、任意 \(\omega_{CA}\) 和任意参考 \(\omega_C\otimes\zeta_A\)，设输入相对熵为 \(D_A\)，去相干后的相对熵为 \(D_X\)。直和公式给
\[
D_B=\tfrac12D_A+\tfrac12D_X,\qquad D_E=\tfrac12D_X,
\]
故完整共同记忆锚定阶精确成立：
\[
\boxed{D_A+2D_E=2D_B.}
\tag{C33}
\]

然而，取可分离的经典相关输入
\[
\tau_Z=\tfrac12|00\rangle\langle00|+\tfrac12|11\rangle\langle11|.
\]
其熵为 1，边缘为 \(I/2\)。两个位置都走恒等支时相干信息为1；仅一个位置走 \(X\) 去相干时，条件熵 \(S(A_i|X_j)=1\)；两位置都去相干时自互补，相干信息为0。故
\[
I_c(\mathcal F^{\otimes2},\tau_Z)=\tfrac34,\qquad
t_{\mathcal F^{\otimes2}}(\tau_Z)=\tfrac12.
\tag{C34}
\]

事实上这是精确全局最大值。对任意两 qubit 输入 \(\tau\)，设 \(s=S(\tau)\)，则
\[
I_c(\mathcal F^{\otimes2},\tau)
=\tfrac14s+\tfrac14[S(A_1|X_2)+S(A_2|X_1)].
\]
若 \(R\) 纯化 \(\tau\)，对另一 qubit 的 rank-one \(X\) 测量后，条件 \(RA_i\) 纯；凹性给
\[
0\le S(A_i|X_j)\le S(R)=s,
\qquad S(A_i|X_j)\le1.
\]
所以
\[
t_{\mathcal F^{\otimes2}}(\tau)
\le-\tfrac12s+\min(s,1)\le\tfrac12.
\]
与 (C34) 合并，得到
\[
\boxed{a_1^{\mathcal F}=0,\qquad a_2^{\mathcal F}=\tfrac12,\qquad G_1^{\mathcal F}=\tfrac12.}
\tag{C35}
\]
这个例子同时具有：可降解、单块 \(t\) 凹、全部输入局部全局最优、完整共同记忆锚定阶成立；仍存在正净联合收益。因而这些一般条件不能单独承担本题核心桥梁。

## C11. 全块长校准：已知容量模型仍有 \(\sqrt n\) 的修正得分增益

本节的全块长构造由主控提出，C 与 D 独立核查。它不是原 singlet 信道的尾界。

设 \(J\sim\operatorname{Bin}(n,1/2)\) 为恒等分支的位置数。对任意输入，逐分支相干信息是
\[
S(A_{\rm good}|X_{\rm bad}).
\]
完整纯化和 rank-one 测量给
\[
0\le S(A_{\rm good}|X_{\rm bad})\le\min\{S(\rho),J\}.
\tag{C36}
\]
因此最大相干信息 \(c_n=n/2\)：上界由 \(S(\cdot|\cdot)\le J\)，最大混合输入饱和。可降解加性也给已知单字母量子容量 \(Q(\mathcal F)=1/2\)。

但修正得分满足更严格的有限块上界。对 \(s=S(\rho)\)，
\[
t_{\mathcal F^{\otimes n}}(\rho)
\le2\mathbb E\min\{s,J\}-s
=\frac n2-\mathbb E|J-s|.
\]
绝对偏差在二项分布的中位数处最小。设
\[
v_n=\mathbb E|J-n/2|,\qquad U_n=n/2-v_n.
\]
偶数时中位数为 \(n/2\)；奇数时 \(\lfloor n/2\rfloor\) 与 \(\lceil n/2\rceil\) 之间均最优。因此
\[
a_n^{\mathcal F}\le U_n.
\tag{C37}
\]

为给全块长可达下界，取 \(k=\lfloor n/2\rfloor\)，随机二元矩阵 \(G\in\mathbb F_2^{n\times k}\)，令 \(\rho_G\) 在经典 \(Z\) 基代码 \(\operatorname{im}G\) 上均匀。于是
\[
S(\rho_G)=\operatorname{rank}G\le k.
\]
测量坏位置的 \(X\) 基对经典 \(Z\) 码字给均匀结果，不泄漏码字；剩余状态在投影代码 \(\operatorname{im}G_S\) 上均匀。因此
\[
I_c(\mathcal F^{\otimes n},\rho_G)=\mathbb E_S\operatorname{rank}G_S.
\tag{C38}
\]
对均匀随机 \(j\times k\) 二元矩阵 \(M\)，若 \(j\ge k\)，
\[
\mathbb E|\ker M|=1+(2^k-1)2^{-j}\le2.
\]
由整数不等式 \(d\le2^d-1\)，有更精确的界
\[
\mathbb E(k-\operatorname{rank}M)
\le(2^k-1)2^{-j}\le2^{k-j}.
\]
若 \(j<k\)，对转置应用同一证明，得到
\[
\mathbb E[\min(j,k)-\operatorname{rank}M]\le2^{-|j-k|}.
\tag{C39}
\]
记显式有限和
\[
r_n=2\sum_{j=0}^n2^{-n}\binom nj\,2^{-|j-k|},\qquad k=\lfloor n/2\rfloor.
\]
故
\[
\mathbb E_Gt(\rho_G)
\ge2\mathbb E\min(k,J)-k-r_n=U_n-r_n.
\]
存在一个确定代码达到这个下界，不需要假设 \(G\) 满列秩。又因 \(\sum_{\ell\in\mathbb Z}2^{-|\ell|}=3\)，
\[
r_n\le\min\{2,6p_n^*\},\qquad p_n^*=2^{-n}\binom n{\lfloor n/2\rfloor}=O(n^{-1/2}).
\]
综上
\[
\boxed{U_n-r_n\le a_n^{\mathcal F}\le U_n.}
\tag{C40}
\]

精确偏差为
\[
v_{2m}=m\frac{\binom{2m}{m}}{2^{2m}},\qquad
v_{2m+1}=(2m+1)\frac{\binom{2m}{m}}{2^{2m+1}}.
\]
Stirling 给
\[
v_n=\sqrt{\frac{n}{2\pi}}+O(n^{-1/2}),
\]
于是
\[
\boxed{
a_n^{\mathcal F}=\frac n2-\sqrt{\frac{n}{2\pi}}+O(n^{-1/2}),\qquad
a_{2n}^{\mathcal F}-2a_n^{\mathcal F}
=(2-\sqrt2)\sqrt{\frac{n}{2\pi}}+O(n^{-1/2}).
}
\tag{C41}
\]
不加 singlet 限制的该模型中，\(\mathcal F^{\otimes n}\otimes\mathcal F^{\otimes n}=\mathcal F^{\otimes2n}\)，所以后者就是其 \(G_n\)。显式尾部为
\[
\boxed{
\frac{v_n}{n}\le\frac12-\frac{a_n^{\mathcal F}}n
\le\frac{v_n+r_n}{n}.
}
\tag{C42}
\]
特别是该精确可计算尾部为 \((2\pi n)^{-1/2}+O(n^{-3/2})\)。这个加强只是同一随机矩阵秩证明的一阶矩估计，不需要额外码扫描。

这校准了一个重要区分：\(G_n\) 不只包含信道相干信息的真正正则化困难；即使相干信息容量完全单字母，\(2I_c-S\) 中输入熵选择与随机分支的涨落也能产生 \(\sqrt n\) 的有限块增益。不能由“渠道可降解/容量已知”推断修正得分可加。

## C12. 文献实际阅读范围与方法边界

本报告没有把以下论文的结论直接套到带符号 \(\Xi\) 上。

1. Gao–Rouzé, *Complete entropic inequalities for quantum Markov chains*, [2102.04146v3](https://arxiv.org/html/2102.04146v3)。实际读取 §2.3 的 BKM resolvent、Loewner 比较及熵积分证明，以及 §5 的共同条件期望张量化结构。这里采用的是标准核比较方法；它不控制本题跨 Bob/环境条件的带符号熵组合。网页定位：Lemma 2.1–2.2、§5。

2. Bardet–Capel–Rouzé, *Approximate tensorization of the relative entropy for noncommuting conditional expectations*, [2001.07981v3](https://arxiv.org/html/2001.07981v3)。读取引言、§3.3 Theorem 2 的假设、缺陷项及 §3.4 的聚类解释；没有声称重新推导整篇定理。需要两个明确的状态保持条件期望及其交叠控制。本题的 \(K\) 与 \(K^c\) 不是可直接代入的两个条件期望。

3. Gao–Wang, *Quantum Entropy Contraction and Factorization from Hypercontractivity*, [2609.20753v1](https://arxiv.org/html/2609.20753v1)。读取 §4 从平均条件期望熵收缩得到近似张量化的结构，尤其 Jensen–Shannon 项和共同保持态。未把正相对熵收缩推成带符号 Holevo 差收缩。

4. LaRacuente, *Quasi-factorization and Multiplicative Comparison of Subalgebra-Relative Entropy*, [1912.00983v6](https://arxiv.org/html/1912.00983v6)。读取引言 Theorem 1.3、CP/Loewner 比较讨论及相应乘性扰动框架；采用其“使用相对算子大小而非绝对最小本征值”的思路，未移植其全部常数或迭代定理。

5. Leditzky–Leung–Smith, *Dephrasure channel and superadditivity of coherent information*, [1806.08327v3](https://arxiv.org/html/1806.08327v3)。本轮只核查旗标、去相干与可降解/不可降解背景，不把本报告的旗标恒等—完全去相干例子说成该文的原模型，也不声称上述修正得分校准具有首创性。

6. Winter–Yang, *Potential Capacities of Quantum Channels*, [1505.00907v5](https://arxiv.org/html/1505.00907v5)。核查 §II 的容量正则化与可降解单字母相干信息事实，用于区分本题 \(t\) 的正则化和标准相干信息的正则化。

7. Cubitt–Ruskai–Smith, *The structure of degradable quantum channels*, [0802.1360v2](https://arxiv.org/pdf/0802.1360)。实际读取 §2.2 的 Theorem 3：若有纯输入给满秩 Bob 输出，可降解信道的最小环境维数必须等于 Bob 维数。下节给其在本实际模型上的短证明应用，不声称是新结构定理。

## C13. 既有可降解结构定理对实际模型的应用

这是一个路线范围结论，不是关于 \(G_n\) 的上界。

**命题 C13.1。** 若 \(K:A_d\to B_D\) 的 Choi 严格正且 \(d>1\)，则 \(K\) 不可降解。这是 Cubitt–Ruskai–Smith Theorem 3 的直接推论。

短证明：严格正 Choi 给 \(K\ge_{\rm CP}c\operatorname{Tr}(\cdot)I_B\)，故对每个纯输入 \(\psi\)，\(K(\psi)>0\)，秩为 \(D\)。最小环境维数等于 Choi 秩 \(dD\)，最小 Kraus 的线性独立性给 \(K^c(I/d)>0\) 在整个环境上秩为 \(dD\)。若存在降解映射 \(\mathcal D\) 满足 \(K^c=\mathcal D K\)，那么 \(K(\psi)>0\) 意味着
\[
\operatorname{supp}\mathcal D(K(\psi))
=\operatorname{supp}\mathcal D(I_B)
=\operatorname{supp}K^c(I/d)=E.
\]
因此 \(K^c(\psi)\) 的秩为 \(dD\)。然而纯 Stinespring 输出的两边约化秩必须相同，故 \(\operatorname{rank}K^c(\psi)=\operatorname{rank}K(\psi)=D\)，矛盾。

原 \(K_n\) 的严格正 Choi 来自实际退极化 Choi 的严格正性及输入等距压缩；\(n\ge4\) 时 \(d_n>1\)，所以该命题适用。它不排除近似可降解、特定输入的统计比较或本报告 \(F_s\to K\) 的 Bob 返回。最后一个返回比较的是两个 Bob 信道，不能误读为把 \(K\) 降解到 \(K^c\)。

## C14. 最终结论与剩余桥梁

已得到的实际模型正面结构是：

- 同一真实误差的内禀参考敏感响应 \(J_U\)，及其两个交叉数据处理缺陷分解。
- 无输入谱地板的有限响应积分、CP 边界可积支付和全输入统一二阶余项。
- 保留全局近最优亏损的有限响应包络；固定块长的精确优化导数。
- 与真实历史支付账本中同一个 \(J_U\) 的连接。

尚缺：证明实际退极化权重和完整 singlet 压缩如何约束不同全局近最优集合上的 \(J_U\) 响应，或直接控制同一返回历史的带符号 Holevo 缺陷减去可回收局部信用。当前的同输入单调性 (C22) 不足以比较这些不同最优集合；(C25) 也不能留下未知包络就算作最终证书。

不同信道的全块长校准说明输入熵选择与分支涨落可以是独立的有限块机制。它帮助选择正确的控制量，但没有给原 \(K_n\) 的 \(G_n\) 包络，不能据此猜原问题的 \(\sqrt n\) 指数。

