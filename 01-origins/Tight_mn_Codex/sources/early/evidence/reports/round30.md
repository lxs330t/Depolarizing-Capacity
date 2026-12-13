# tight m/n 第30轮：真实响应、最优值包络与得分转换亏损

日期：2026-10-25。对象：单向 LOCC，完整 singlet 输入，实际独立退极化噪声。熵与相对熵均用 log₂；BKM 积分核使用自然对数。

**结论状态：实际 K_n 的有效 G_n 尾界和最终 tight m/n 仍未证明；没有新增原操作率的认证数值上下界。** 本轮闭合了一组一般块长的真实响应定理，并证明了一个不同信道上的全块长解析校准定理。后者从机制推出平方根尾部，不能外推到原 K_n。

主要新增结果：

1. 一般置换酉与复相位的真实检验、随机置换幂返回，以及完整参考的有限历史延拓。
2. 用实际 CP 支配常数控制的参考敏感响应 J_U；具有无输入谱地板的统一二阶余项和可积的 CP 边界成本。
3. 保留真实最优值亏损的有限响应包络，严格分开同输入比较与不同最优输入之间的比较。
4. 同一真实历史的平均得分账本及条件性合并界；明确重启的环境局域性条件。
5. G_n 的相干信息联合优势／辅助得分转换亏损分解；在已知容量的可降解模型中解析证明 G_N 为平方根规模。

这里的证明已经过本轮多 agent 交叉检查及主控核查，未经过外部同行评审或形式化验证。不声称文献优先权。此前操作归约和全部历史证明没有在本轮逐篇重新审定。

## 1. 模型、符号和主目标

\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad 0<p<\frac14,
\qquad \lambda=1-\frac{4p}{3}.
\tag{1.1}
\]

\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\qquad
d_n=\dim A_n=\frac1{n/2+1}\binom n{n/2},\qquad
K_n=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\tag{1.2}
\]

n 为偶数，V_n 保留整个 singlet 重数空间。W:A_n→BE 是实际完整 Stinespring 等距。对任意输入 rho，R 是完整纯化，定义

\[
\ell_F(\rho)=I(R:E),\qquad
t_F(\rho)=2I_c(F,\rho)-S(\rho)=I_c(F,\rho)-\ell_F(\rho).
\tag{1.3}
\]

最后一式由纯 RBE 上 I(R:E)=S(rho)−I_c 得到。定义

\[
a_n=\max_\rho t_{K_n}(\rho),\qquad
b_n=\max_{\tau\in\mathcal S(A_n\otimes A_n)}t_{K_n\otimes K_n}(\tau),\qquad
G_n=b_n-2a_n\ge0.
\tag{1.4}
\]

联合域是 A_n⊗A_n，不能偷换成更大的 A_2n。沿用既有归约

\[
R_\to(p)=\lim_{n\to\infty}a_n(p)/n=Q(\mathcal N_p),\qquad
R_\to-\frac{a_n}{n}=T_f(n)+T_G(n),
\]
\[
T_G(n)=\sum_{j\ge0}\frac{G_{2^jn}}{2^{j+1}n}.
\tag{1.5}
\]

T_f 的显式消失界从此前工作继承。本轮没有把定性极限当成有效收敛速度。

记 K=K_n，Q=K⊗K。对联合输入 tau，

\[
\Xi(\tau)=t_Q(\tau)-t_K(\tau_1)-t_K(\tau_2)
=I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2),
\]
\[
\delta_i=a_n-t_K(\tau_i),\qquad
g_n(\tau)=t_Q(\tau)-2a_n=\Xi-\delta_1-\delta_2,
\qquad \Delta=b_n-t_Q(\tau).
\tag{1.6}
\]

联合近最优不蕴含两个边缘分别近最优。

## 2. 一个必要的重新定位：G_n 包含两种不同的正则化问题

定义同一合法域上的相干信息最优值

\[
c_n=\max_\rho I_c(K_n,\rho),\qquad
c_{n,n}=\max_\tau I_c(K_n\otimes K_n,\tau).
\]

定义转换亏损与相干信息联合优势

\[
\beta_n=c_n-a_n\ge0,\qquad
\beta_{n,n}=c_{n,n}-b_n\ge0,\qquad
\Gamma_n=c_{n,n}-2c_n\ge0.
\tag{2.1}
\]

非负性分别来自 t≤I_c 和产品输入可行。直接展开得

\[
\boxed{G_n=\Gamma_n+2\beta_n-\beta_{n,n}.}
\tag{2.2}
\]

这里 2beta_n−beta_nn 无固定符号，不把 G 解释成两个独立非负项的和。

更直接的率分解为

\[
\boxed{R_\to-\frac{a_n}{n}
=\left(R_\to-\frac{c_n}{n}\right)+\frac{\beta_n}{n}.}
\tag{2.3}
\]

由于 a_n≤c_n≤nQ(N_p)=nR，两个括号都非负，且 c_n/n→R、beta_n/n→0；这只给定性结论。

转换亏损本身有精确物理变分形式：

\[
\boxed{
\beta_n=\min_\rho\{c_n-I_c(K_n,\rho)+I(R:E)_\rho\}.
}
\tag{2.4}
\]

证明：括号等于 c_n−t_K(rho)。因此 a_n 的优化器同时满足

\[
0\le c_n-I_c(K_n,\rho_a)\le\beta_n,\qquad
0\le I(R:E)_{\rho_a}\le\beta_n.
\tag{2.5}
\]

这说明寻找 t 的近最优输入，要求同一个输入同时接近相干信息最优并减少实际泄漏。只研究相干信息的精确优化器，或者只研究一个便宜环境检验，都未必完成这一转换。第9节给出一个 c_N 精确可加、但 G_N 仍为 sqrt(N) 的全块长例子。

## 3. 一般置换与相位：完整真实检验和返回

令 g 为物理置换，U 为其在 A_n 上的限制，Uhat 为 Bob 上同一置换。实际退极化噪声给

\[
K\operatorname{Ad}_U=\operatorname{Ad}_{\widehat U}K.
\tag{3.1}
\]

若 g 支撑在 k 个位置，实际加权 Pauli 右乘给浴算子 T，使

\[
(I\otimes T)W=WU,\qquad
\|T\|\le r_p^k,\quad r_p=\sqrt{3(1-p)/p}.
\tag{3.2}
\]

具体为 D=diag(sqrt(w_P))、P_a U=sum_b R_ab P_b、T=DRD^(-1)。比较 W 的逐个 Pauli 分量即得等距关系；这是实际加权结构，不是无权误差代数。

取 |z|=1、0<epsilon<1、M≥||T|| 且 M>1，c=(1+epsilon²M²)^(-1/2)，定义浴 Kraus

\[
A_\pm=\frac c{\sqrt2}(I\pm\varepsilon zT),\qquad
A_f=c\varepsilon\sqrt{M^2I-T^\dagger T}.
\tag{3.3}
\]

完备性由两成功交叉项相消直接给出。成功完整输入过滤为 C_±=I±epsilon zU，后验为 C_±rho C_±†/Tr(C_±rho C_±†)。即使 C_± 不正，后验仍是合法 singlet 输入，其后经过精确同一个 K；规范极分解酉须吸收入输入，不能免费移到 Bob。

令

\[
X_{U,z}=(zU+\bar zU^\dagger)/2,\quad m_\rho=\operatorname{Tr}\rho X_{U,z},\quad
r_\varepsilon=2\varepsilon/(1+\varepsilon^2).
\]

则

\[
q_s=c^2(1+\varepsilon^2),\quad
p_\pm=(1\pm r_\varepsilon m_\rho)/2,\quad
D_f=\eta I,\quad \eta=c^2\varepsilon^2(M^2-1).
\tag{3.4}
\]

失败效应为标量，规范失败输入精确不变。失败信道由实际仪器给出

\[
\boxed{F_U=\frac{M^2K-K\operatorname{Ad}_U}{M^2-1}.}
\tag{3.5}
\]

设 r=M^(-2)、V=Ad_Uhat。随机酉信道

\[
\mathcal D_U=(1-r)\sum_{\ell\ge0}r^\ell\mathcal V^\ell
\tag{3.6}
\]

满足 K=D_U F_U：将 (id−rV)/(1−r) 与几何级数相乘即可。若 L 是原物理置换的阶，则

\[
\mathcal D_U=\sum_{j=0}^{L-1}q_j\operatorname{Ad}_{\widehat U^j},\qquad
q_j=\frac{(1-r)r^j}{1-r^L}.
\tag{3.7}
\]

不能只用可能较小的逻辑表示阶，除非也验证它是 Bob 作用的周期。

对完整参考及任何实际旁观信道 L′，随机酉标签的 Holevo 比较给

\[
\boxed{0\le t_{F_U\otimes L'}(\rho)-t_{K\otimes L'}(\rho)
\le2H(q)\le2\mathfrak h(1/(M^2-1)),}
\tag{3.8}
\]

其中 hfrak(x)=(x+1)log₂(x+1)−xlog₂x。证明：I_c 损失等于 chi_RB−chi_B，部分迹 DPI 给非负，且 chi_RB≤H(q)。不使用错误的一般 CMI≤单个环境熵上界。

z=1 和 z=i 分别读取 (U+U†)/2 与 i(U−U†)/2。对自伴置换，后一方向为0；相位修复需要真正非自伴置换。原始 Kraus 基 {cI,c epsilon zT,A_f} 与平衡基只差前两结果的 Hadamard 旋转，因此本轮延续同一失败态的精确双基价格关系，而非仅有算子张成。

## 4. 主结果：内在 CP 常数控制完整参考的响应

### 4.1 路径和物理常数

定义实际 CP 支配常数

\[
m_U=\inf\{m:K\operatorname{Ad}_U\le_{CP}mK\}.
\tag{4.1}
\]

实际 K 的 Choi 严格正，故 m_U 有限。它可由两个 Choi 算子的广义最大本征值计算。k 位点实际 lift 给 m_U≤r_p^(2k)，所以固定 p,k 时可选择不随 n 增长的常数。全局最优浴实现不必保持局域性。

若 m_U=1，TP 与 CP 次序蕴含 KAd_U=K，响应恒为0。下文 m=m_U>1。定义实际 CP 路径

\[
F_s=(1+s)K-sK\operatorname{Ad}_U,\qquad
0\le s\le s_*:=1/(m-1).
\tag{4.2}
\]

对任意输入／完整参考／实际旁观信道，记原始参考—全部 Bob 态为 sigma，Bob 边缘为 beta，并令

\[
\sigma^U=(I_R\otimes\widehat U)\sigma(I_R\otimes\widehat U)^\dagger,
\quad \beta^U=\widehat U\beta\widehat U^\dagger,
\quad \delta=\sigma-\sigma^U,
\]
\[
\sigma_s=\sigma+s\delta,\qquad \beta_s=\operatorname{Tr}_R\sigma_s,
\qquad L_U(s,\rho)=t_{F_s\otimes L'}(\rho)-t_{K\otimes L'}(\rho).
\tag{4.3}
\]

这里只在第一 Bob 因子施加 Uhat，旁观输出仍实际保留。CP 支配完全稳定，故 sigma^U≤m sigma。限制到原参考支持，实际 K 的正 Choi 保证所需对数存在；无需给输入最小本征值下界。

### 4.2 参考敏感系数与有限积分

定义

\[
\boxed{J_U(\rho)=D(\sigma^U\|\sigma)-D(\beta^U\|\beta)\ge0.}
\tag{4.4}
\]

非负性来自部分迹 DPI。直接微分熵，并使用 sigma^U 与 sigma、beta^U 与 beta 各自等熵，得到

\[
\frac{L_U'(s)}2=
\{D(\sigma^U\|\sigma_s)-D(\beta^U\|\beta_s)\}
-\{D(\sigma\|\sigma_s)-D(\beta\|\beta_s)\},
\quad L_U'(0)=2J_U.
\tag{4.5}
\]

定义自然对数 BKM 二次型

\[
\mathcal Q_\omega(Y)=\int_0^\infty
\operatorname{Tr}[Y(\omega+uI)^{-1}Y(\omega+uI)^{-1}]du.
\]

固定输入时 I_c 是参考—Bob 状态的负条件熵，沿仿射信道路径为凸函数。更具体地，二阶导数给精确式

\[
\boxed{
L_U(s)=2sJ_U+
\frac2{\ln2}\int_0^s(s-u)
\{\mathcal Q_{\sigma_u}(\delta)-\mathcal Q_{\beta_u}(\delta_B)\}du.
}
\tag{4.6}
\]

BKM 的部分迹 DPI 保证被积差非负。这不是输入过滤的点态展开，而是由同一实际 CP 路径提供的有限积分式。

### 4.3 无谱地板的统一余项

令 a=max(1,m−1)、kappa_s=1−s(m−1)>0。由 0≤sigma^U≤m sigma，

\[
\|\sigma^{-1/2}\delta\sigma^{-1/2}\|\le a,\qquad
\mathcal Q_\sigma(\delta)\le\operatorname{Tr}(\delta\sigma^{-1}\delta)\le a^2.
\tag{4.7}
\]

第一步将 delta 相对 sigma 归一化；BKM≤RLD 可在 sigma 本征基逐项由对数平均不等式证明。又 sigma_u≥kappa_s sigma，resolvent 的 Hilbert–Schmidt 二次型次序给 Q_sigma_u≤Q_sigma/kappa_s。代入 (4.6)，

\[
\boxed{0\le L_U(s,\rho)-2sJ_U(\rho)
\le C_s s^2,\qquad
C_s=\frac{\max(1,m-1)^2}{[1-s(m-1)]\ln2}.}
\tag{4.8}
\]

常数对所有输入谱和所有量子参考统一。固定物理支持时可对 n 统一。它没有声称全局最优集合随 n 稳定。

### 4.4 CP 边界的失败价格仍可积

式 (4.5) 的第二个 DPI 缺陷非负。利用 sigma_s≥[1−s(m−1)]sigma 和 sigma^U≤m sigma，

\[
L_U'(s)/2\le\log_2\frac{m}{1-s(m-1)}.
\tag{4.9}
\]

令 y=s(m−1)≤1，并定义 chi(0)=0、chi(1)=1 及

\[
\chi(y)=1+\frac{(1-y)\ln(1-y)}y.
\]

积分得

\[
L_U(s)\le2s[\log_2m+\chi(y)\log_2e].
\tag{4.10}
\]

仪器参数 s=1/(M²−1)、alpha=c²epsilon²、eta=alpha/s。因此

\[
\boxed{\eta L_U(s)\le2\alpha[\log_2m+\chi(y)\log_2e]
\le2\alpha\log_2(em).}
\tag{4.11}
\]

边界 y=1 的对数奇异可积分，末端由熵连续性取极限。这个界去掉任意松弛 M 引入的 log M 成本，保留实际内在 m；同时必须保留 alpha 和 eta，不能据此声称任意强检验免费。

## 5. 真正的局部／联合响应比较接口

对局部输入和联合输入分别使用 (4.4)，记 J_1(rho)、J_12(tau)。对同一个联合 tau，令第一块的局部完整参考为 A_2R。将 A_2 经过实际 K 得到 B_2，两个相对熵 DPI 缺陷给

\[
\begin{aligned}
J_1(\tau_1)-J_{12}(\tau)
={}&D(\sigma_{RA_2B_1}^U\|\sigma_{RA_2B_1})
-D(\sigma_{RB_1B_2}^U\|\sigma_{RB_1B_2})\\
&+D(\sigma_{B_1B_2}^U\|\sigma_{B_1B_2})
-D(\sigma_{B_1}^U\|\sigma_{B_1})\ge0.
\end{aligned}
\tag{5.1}
\]

这是同输入的好符号。它不比较局部最优输入和联合最优输入。

定义最大值响应

\[
\alpha(s)=a(F_s)-a_n,\qquad
\zeta(s)=b(F_s,K)-b_n.
\]

其中 G(F_s,K):=b(F_s,K)−a(F_s)−a_n，所有最优值均在原合法完整输入域上取。

精确包络为

\[
\alpha(s)=\max_\rho\{L_1(s,\rho)-\delta(\rho)\},\quad
\zeta(s)=\max_\tau\{L_{12}(s,\tau)-\Delta(\tau)\}.
\tag{5.2}
\]

若 L≤e_s，则任意胜出的局部 F_s 优化器满足 delta≤e_s−alpha，联合优化器满足 Delta≤e_s−zeta。因而外部重优化确实可以限制在根信道的近最优窗口；这不等价于联合边缘近最优。

保留有限亏损，定义

\[
\mathcal A_1(s)=\max_\rho[2sJ_1(\rho)-\delta(\rho)],\qquad
\mathcal A_{12}(s)=\max_\tau[2sJ_{12}(\tau)-\Delta(\tau)].
\tag{5.3}
\]

由统一余项，A_1≤alpha≤A_1+C_s s²、A_12≤zeta≤A_12+C_s s²。于是

\[
\boxed{
\left|G(F_s,K)-G(K,K)-[\mathcal A_{12}(s)-\mathcal A_1(s)]\right|
\le C_s s^2.
}
\tag{5.4}
\]

只有一个 C_s s²，因为是两个位于同一 [0,C_s s²] 区间的余项之差。式中未知最大化仍是待比较对象，不能改名当成已求出的上界。

对固定 n，J 是连续函数：由 (4.8) 它是连续有限差商的一致极限。紧性和全局 argmax 给

\[
\alpha'(0+)=2\max_{\rho\in\operatorname{Opt}(a_n)}J_1(\rho),\qquad
\zeta'(0+)=2\max_{\tau\in\operatorname{Opt}(b_n)}J_{12}(\tau).
\tag{5.5}
\]

证明取胜出状态的收敛子列，非最优根态的固定亏损排除其胜出；反向由根优化器直接代入。局部驻点不能替换真实 argmax。固定 n 的 little-o 不自动对 n 统一，有限式 (5.4) 优先。

## 6. 与实际泄漏的桥梁：响应本身也必须由泄漏支持

在 CP 边界 s*=1/(m−1)，有真实分解

\[
K=\frac1m K\operatorname{Ad}_U+left(1-\frac1m\right)F_{s_*}.
\tag{6.1}
\]

CP Radon–Nikodym 定理将其实现为原实际浴上的高效二元分解 H。两个分支是 TP 信道乘常数，输入效应为标量，故 I(R:H)=0。协变性使第一支 I_c 与根 I_c 相同。旗标相干信息恒等式给

\[
\left(1-\frac1m\right)L_U(s_*)/2=I(R:H\mid B).
\tag{6.2}
\]

H 是实际环境的处理，纯 RBE 上

\[
I(R:H\mid B)\le I(R:E\mid B)=I(R:E).
\tag{6.3}
\]

由响应凸性 L(s*)≥2s*J，得到

\[
\boxed{J_U(\rho)\le m\,I(R:H\mid B)\le m\,I(R:E)_\rho.}
\tag{6.4}
\]

对旁观信道，E 必须是全部实际环境，B 是全部 Bob 输出。也可先用 (5.1) 将联合 J 控制到第一块局部泄漏。最小 m 的浴效应可能非局部；若坚持物理支持，使用该支持的实际 lift 常数。

由 (2.4)，任意输入有 ell_K≤beta_n+delta。因此

\[
J_1(\rho)\le m[\beta_n+\delta(\rho)].
\tag{6.5}
\]

当 2sm≤1，(5.3) 立刻给 A_1(s)≤2sm beta_n，故 alpha(s)≤2sm beta_n+C_s s²；联合版本用 beta_nn、Delta。这个推论把转换亏损、同一检验价格和最优响应联系起来，但 beta_n 本身仍未知。

关键限制：多个测试可携带冗余或协同信息，不能将 (6.4) 对任意重叠测试直接求和，替换为一个总泄漏。下面给出一个有真实共同可实现性条件的聚合版本。

### 6.1 同一批误差关系的 CP packing：一个泄漏支付整个加权响应

取有限协变酉族 U_j，p_j≥0，并要求

\[
\sum_jp_jK\operatorname{Ad}_{U_j}\le_{CP}K,\qquad
r=\sum_jp_j<1,\quad q=1-r.
\tag{6.6}
\]

定义真实残余信道 F=(K−sum p_j KAd_Uj)/q。CP Radon–Nikodym 给原浴上的共同仪器，分支信道恰为 p_j KAd_Uj 和 qF，输入效应均为标量。因此 I(R:H)=0。所有协变分支具有同一根得分，匹配恒等式给

\[
q[t_F(\rho)-t_K(\rho)]=2I(R:H\mid B).
\tag{6.7}
\]

固定输入的 t 对信道凸，且
F−K=q^(-1)sum p_j(K−KAd_Uj)。它在根信道的方向导数为 (2/q)sum p_jJ_Uj。凸函数有限位移不小于初始方向导数，故

\[
\boxed{\sum_jp_jJ_{U_j}(\rho)
\le I(R:H\mid B)\le I(R:E)_\rho.}
\tag{6.8}
\]

这是同一实际仪器的聚合支付，不是对多个独立测试重复使用总泄漏。完整旁观信道版本同样成立；必须保留全部 B、E。r=1 的边界可先把 p 缩放为 (1−epsilon)p 后取极限。

令 C 为一致约定下未归一化 Choi，C_j 为 KAd_Uj 的 Choi，Tr C=Tr C_j=d_n。对已给输入，定义有限 SDP

\[
\mathsf J_{\rm pack}(\rho)
=\max_{p_j\ge0}\left\{\sum_jp_jJ_{U_j}(\rho):\sum_jp_jC_j\preceq C\right\}.
\tag{6.9}
\]

其对偶为

\[
\boxed{\mathsf J_{\rm pack}(\rho)
=\min_{Y\succeq0}\{\operatorname{Tr}(CY):
\operatorname{Tr}(C_jY)\ge J_{U_j}(\rho)\ \forall j\}
\le I(R:E)_\rho.}
\tag{6.10}
\]

证明对偶：Lagrangian 为 Tr(CY)+sum p_j[J_j−Tr(C_jY)]。对 p≥0 上确界有限恰要求对偶约束。实际 C>0，微小严格正 p 和充分大的 Y=tI 分别给严格可行；trace 约束使 sum p≤1，所以强对偶成立且最优值可取到。没有额外维数因子。

若使用指定物理浴的右乘 lift，充分条件为 sum p_j T_j†T_j≤I；在最小浴中它与 Choi 条件通过可逆 Kraus congruence 对应。最优 packing 可能需要全局浴操作，不能由 SDP 自动推断物理局域实现。

证书方向必须保留：任意 primal 可行 p 都给真实泄漏下界 sum p_jJ_j；任意 dual 可行 Y 给的是 packing 最优值的上界，不能单独声称 I(R:E)≥Tr(CY)。只有精确最优值或匹配 primal/dual 证书才能使用 (6.10) 的等号。

相位 z=1、i 改变输入过滤读取的 quadrature，但 KAd_(zU)=KAd_U，J_(zU)=J_U。两相位不能在 packing 中被当作两份独立预算；若重复列入，其权重应合并。

式 (6.9) 的系数是同一输入的参考敏感信息响应，约束是实际加权算子核；它是一个可检查的有限优化量，不含未知容量。但其候选酉族可很大，且没有证明它在所有净联合竞争者上足够大。因此不能据此宣布原始泄漏下界目标或 G_n 尾界已闭合。

### 6.2 更直接地接回独立 Pauli 噪声：有序增量预算

响应、凸性及 packing 证明只需要分支是 Bob 输出酉轨道 K_j=Ad_Vj K；它们不要求 V_j 来自输入对称性。输入协变性只在“成功过滤后仍为同一个 K”的正规形中使用。因此可以把 J 扩展到单个物理 Bob Pauli。**此推广不自动延拓第3节的同 K 输入过滤／局部信用正规形。**

实际 Pauli 权重直接给一个精确恒等式：令

\[
\theta=\frac p{3-p},\qquad q=\frac{3-4p}{3-p}=1-3\theta,
\]
\[
\boxed{\mathcal N_p=\theta\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}\circ\mathcal N_p+q\operatorname{id}.}
\tag{6.11}
\]

证明：sum_a Ad_sigma_a N_p 的 identity Pauli 权重为 p，每个非平凡 Pauli 权重为1−p/3；相减后仅余 identity，系数为 q。这使用实际独立退极化概率，不是通用协变性假设。

固定任意原合法输入及完整 R，令

\[
K^{(j)}=(\mathcal N_p^{\otimes j}\otimes\operatorname{id}^{\otimes(n-j)})\operatorname{Ad}_{V_n},
\qquad \ell_j=I(R:E_1\cdots E_j),\quad \ell_0=0.
\tag{6.12}
\]

第 j 位置应用 (6.11)，同一浴仪器的残余为 q K^(j−1)，其余三支为 theta Ad_sigma_(j,a) K^j。所有输入效应标量，精确旗标价格给

\[
I(R:H_j\mid B^{(j)})
=\frac q2[t_{K^{(j-1)}}(\rho)-t_{K^{(j)}}(\rho)]
=q(\ell_j-\ell_{j-1}).
\tag{6.13}
\]

在 K^j 上用输出 Pauli packing 的凸切线，得到

\[
\theta\sum_aJ_{j,a}(\rho;K^{(j)})
\le q(\ell_j-\ell_{j-1}).
\]

因此整条物理增量链具有一个总预算：

\[
\boxed{\frac p{3-4p}\sum_{j=1}^n\sum_{a=x,y,z}
J_{j,a}(\rho;K^{(j)})\le I(R:E_1\cdots E_n)_\rho.}
\tag{6.14}
\]

独立噪声的旧环境边缘不受后续 Bob 操作影响，纯性又给 ell_j−ell_(j−1)=I(R:E_j|E_<j)≥0。因此该求和没有重复使用同一泄漏，也不需要未证明的 Shearer 步骤。部分噪声信道的 Choi 不一定严格正，但当前 j 位点具有正 Pauli 权重，其 CP 支配保证相同支持，方向导数仍合法。对联合输入用 V_n⊗V_n 和2n个物理位置，结论逐项成立。

量词限制非常重要：J 在不同的有序噪声剖面 K^j 上求值，不能替换成全部在最终 K_n 上计算的 J。中间无噪坐标是精确恒等式中的已支付分支，不是额外免费通信资源。这里闭合的是响应预算；局部重新优化、不同输入谱和跨尺度最优值仍未闭合。

还可用连续形式对接此前噪声增量／响应窗口。取生成元 L=sum_a(Ad_sigma_a−id)，p(t)=3(1−e^(-4t))/4，则固定输入满足

\[
\frac d{dt}I_c(K_{p(t)},\rho)=-\sum_{j,a}J_{j,a}(\rho;K_{p(t)}),
\quad
I(R:E)_{K_p}=\int_0^{t(p)}\sum_{j,a}J_{j,a}(\rho;K_{p(t)})dt.
\tag{6.15}
\]

导数来自单位酉熵产生：S′(sigma)=sum D(sigma^Pauli||sigma)。t=0 的奇异由熵连续性解释为反常积分。若只给某块加噪而另有实际旁观信道，积分表示该块加噪的泄漏增量，不能把旁观块原有泄漏设为0。

这些公式把本轮 J、实际 CP 可实现性与此前完整噪声增量连接在同一个物理量上；不声称连续面积恒等式本身是新发现。剩余难点是：由这种有序条件响应，如何控制净联合收益减去外部局部重优化信用，而不再次记住整个未知优化态。

## 7. 同一历史的精确账本与条件性合并界

取 Q=K⊗K。每个节点使用上面的实际检验，失败后由 Bob 返回 Q。允许有限重启，但重启后的扩大环境必须先通过保留完整参考的 Stinespring 识别恢复根形式；这种识别可能非局部。本节重启结论不声称保持原物理浴 k-local 实现。首次失败停止不需要这项额外识别。

记 s_v 为到达节点概率，ell_12,v 为该节点的联合失败得分提升，定义

\[
\mathcal C_T=\sum_vs_v\eta_v L_{12,v},\qquad
\mathcal P_T=\sum_vs_v\{I(R:Z_v\mid h_v)+2I(R:Z_v\mid B_v,h_v)\},
\]
\[
\mathcal Q_T=\sum_vs_v I(R:Z_v\mid B_v,h_v),\qquad
\mathcal P_T=I(R:H)+2\mathcal Q_T.
\tag{7.1}
\]

B_v 是返回前节点的实际全部 Bob 输出，不能未经证明将总价格改写成一个最终 Bob 条件下的 CMI。逐节点匹配并望远镜相加得

\[
\boxed{t_Q(\tau)=\sum_hq_ht_Q(\tau_h)+\mathcal C_T-\mathcal P_T.}
\tag{7.2}
\]

叶输入均合法，故对 Delta=b_n−t_Q(tau)，

\[
\boxed{\sum_hq_h[b_n-t_Q(\tau_h)]+\mathcal P_T=\Delta+\mathcal C_T,\qquad
I(R:H)\le\mathcal P_T\le\Delta+\mathcal C_T.}
\tag{7.3}
\]

实际 CP 价格还给

\[
\mathcal C_T\le2\sum_vs_v\alpha_v\log_2(e m_v).
\tag{7.4}
\]

弱去卷积时 C_T 的首项为 2sum s_v alpha_v J_12,v，余项由 (4.8) 控制。因此同一个 J 同时进入有限最优包络与实际历史支付。

令 bartau=sum q_h tau_h，dS=S(bartau)−S(tau)。将同一叶 ensemble 经过固定 Q，定义其输入、Bob、环境 Holevo 量 chi_A、chi_B、chi_E。高效输入仪器及准备恒等式给

\[
\chi_A=dS+I(R:H),\qquad
t_Q(\bar\tau)-\sum_hq_ht_Q(\tau_h)=2\chi_B-2\chi_E-\chi_A.
\tag{7.5}
\]

结合 (7.1)–(7.2)，

\[
\boxed{t_Q(\tau)-t_Q(\bar\tau)
=\mathcal C_T+dS+2(\chi_E-\chi_B)-2\mathcal Q_T.}
\tag{7.6}
\]

这是本轮识别出的具体未支付机制：输入熵生产和环境对同一叶标签的区分优势，与条件参考价格竞争。它仍是恒等式，不是已获控制的上界。

由 0≤chi_B,chi_E≤chi_A 及 (7.3)，

\[
\boxed{-\Delta\le t_Q(\tau)-t_Q(\bar\tau)
\le3dS+3\mathcal C_T+2\Delta.}
\tag{7.7}
\]

自适应返回通道不一定 unital，dS 不必非负；推导没有假定其非负。若 2log d_n−S(tau)≤u，则 dS≤u，得到 3u+3C_T+2Delta。若另证 bartau 为产品，Delta=0 时给真正条件界 G_n≤3u+3C_T；现有工具并未证明所有联合优化器具有次线性 u。

## 8. 为什么新的工具仍不能直接完成 G_n 尾部

### 8.1 净收益抵消与过滤秩障碍

成功响应记 D_i、D_12，则

\[
\sum_\pm p_\pm g_n(\tau_\pm)=g_n(\tau)+\mathscr D_{12}.
\tag{8.1}
\]

证明把 avg Xi=Xi−D1−D2+D12 与 avg delta_i=delta_i−D_i 相减。故单独 Xi 收缩不保证净 G 收缩。

任何高效输入过滤叶 rho_h=A_h rho A_h†/Tr(...) 都满足 rank rho_h≤rank rho。若 rho_r 是实际 t_K 在 rank≤r 上的最大态，所有这种叶均不能给正局部信用，即便允许全部复相位和最佳稀有叶。此前已证明实际低噪声下存在高秩且广延得分的严格次优 rank-constrained 最大态；相位完备性不能打开秩。它不证明联合优化器的边缘必定处于这些陷阱。

### 8.2 短历史与全置换的一步可见性都有定量盲区

深度 L、每步 k 位点并保持 singlet 的过滤，其记录效应属于压缩后物理 Pauli weight≤kL 的线性空间，维数至多

\[
\sum_{j\le kL}\binom nj3^j.
\tag{8.2}
\]

若该数小于 d_n²，可选非零 traceless Hermitian H 与全部效应正交。则 tau_u=(I⊗I+uH⊗H)/d_n² 对所有这些记录无 steering。固定 kL≤alpha n、alpha<3/4 时，大 n 维数保证盲区存在。实际 K 可逆保留系数 lambda>0，故相关并未物理消失。

即使用全部置换与两相位，无权 frame 恒等式也只有

\[
\mathbb E_{g,z}\|\operatorname{Tr}_1[(X_{g,z}\otimes I)C]\|_2^2
=\frac{\|C\|_2^2}{2d_n}
\tag{8.3}
\]

（Hermitian C；来自不可约矩阵系数正交与两相位平均）。常数随 n 指数衰减。

B 的矩阵 Bernstein 构造给更直接的族：tau 为 r 个独立 Haar 旋转最大纠缠态的均匀混合，边缘均 pi，I_A≥2log d−log r；对全部 2n! 探针可同时使一步 steering 得分信用为 O(n log n/d)（取 r=d）。完整存在性、常数及归一化证明在 agents/physics.md，并经 E 核查。实际得分筛选给

\[
g_n(\tau)\le\log_2r-2\log_2d_n+4n h_4(p),\quad
h_4(p)=h_2(p)+p\log_2 3.
\tag{8.4}
\]

所以低噪声 h4<1/4 时 r=d 的隐藏族远离联合竞争区。它否定普适相关可见性，不反驳近最优净收益猜想。

### 8.3 不能把真实 Stinespring 几何近似成低秩三角支撑

由 N_p=lambda id+(1−lambda)Tr(.)I/2，展开全部保留位置并取算子范数，

\[
\|K_n(\rho)\|_\infty\le
\sum_{S\subset[n]}\lambda^{|S|}[(1-\lambda)/2]^{n-|S|}
=q^n,\quad q=1-2p/3<1.
\tag{8.5}
\]

纯输入的 Bob 与环境非零谱相同；混态用凸性，故环境也≤q^n。若
S=(B_0⊗E)+(B⊗E_0)，则其投影≤P_B0⊗I+I⊗P_E0，因而

\[
\operatorname{Tr}P_S W\rho W^\dagger\le(\dim B_0+\dim E_0)q^n.
\tag{8.6}
\]

这排除了直接或低秩小误差移植近期振幅阻尼 triangular-support 加性定理。该文的矩阵熵证明思想仍可研究，不能移植其支撑假设。

### 8.4 全混合不是深度免费的低误差终端

若随机酉返回输入通道在 half-diamond delta 内逼近完全混合（取 0≤delta≤1/2），最大纠缠参考输入及熵连续性给随机标签熵

\[
H(\text{标签})\ge2\log d_n-\delta\log(d_n^2-1)-h_2(\delta).
\tag{8.7}
\]

因此 O(log n) 路径熵闭合不能直接延长到任意参考安全的完整混合。实际低噪两个块中，纯最大纠缠输入的高效过滤叶 t 均为0，而完全混合平均的 t 可为 Omega(n)；通用次线性后验合并误差因此不成立。E 还给出 p_n→1/4 的实际族，联合输入已精确最优且平均合并损失仍广延；它不是固定 p 的容量反例。

更根本地，完整块1输入 twirl 的均值为 pi⊗tau_2。若 tau 是联合优化器，则

\[
t_Q(\tau)-t_Q(\pi\otimes\tau_2)
=G_n+[a_n-t_K(\pi)]+[a_n-t_K(\tau_2)].
\tag{8.8}
\]

即使 G_n=0，这个终端平均差也可很大。需要局部重新优化，不能把 pi 当作已优化比较态。

## 9. 全块长解析校准：已知可加容量仍可产生平方根 G_N

**本节研究不同信道，不是原实际 K_n。** 目的在于分离第2节的两种机制，避免把一个未经依据的尾幂律移植到原模型。

定义带正交 Bob 旗标的 qubit 信道

\[
\mathcal F(\rho)=\tfrac12\rho\ \oplus\ \tfrac12\Delta_X(\rho),\qquad
\Delta_X(\rho)=\sum_{x=\pm}|x\rangle\langle x|\rho|x\rangle\langle x|.
\tag{9.1}
\]

这里 |±> 是 Pauli-X 基；下界编码使用互补的计算／Z 基。选择 Stinespring 使互补信道为半数常量与半数同一 X 测量：

\[
\mathcal F^c(\rho)=\tfrac12|e_0\rangle\langle e_0|
\ \oplus\ \tfrac12\sum_{x=\pm}\langle x|\rho|x\rangle|e_x\rangle\langle e_x|.
\tag{9.2}
\]

Bob 根据旗标，对好分支输出常量、坏分支读取 X 即可模拟环境，故 F 可降解。直接计算

\[
I_c(\mathcal F,\rho)=\tfrac12S(\rho),\qquad
t_{\mathcal F}(\rho)=0\quad\forall\rho.
\tag{9.3}
\]

因此全部单次局部信用为0。两次 Z-copy 输入 (|00><00|+|11><11|)/2 却给 t=1/2，正净联合优势已经出现。

### 9.1 全部输入的熵阈值上界

N 次使用时，令 S⊆[N] 是好位置，J=|S|~Bin(N,1/2)。给定旗标，坏位置先作 X 基 rank-one 测量，输出 X_bad 同时出现在 Bob 和环境。故对任意混态输入 rho，

\[
I_c(\mathcal F^{\otimes N},\rho)
=\mathbb E_S S(A_S\mid X_{S^c}).
\tag{9.4}
\]

输入完整纯化为 RA^N。条件在 rank-one 测量的每个结果上，RA_S 为纯态，所以

\[
S(A_S\mid X_{S^c})=S(R\mid X_{S^c})\le S(R)=S(\rho),
\]

且该条件熵至多 |S|。令 s=S(rho)，于是

\[
t_{\mathcal F^{\otimes N}}(\rho)
\le2\mathbb E\min(s,J)-s
=\frac N2-\mathbb E|J-s|.
\tag{9.5}
\]

绝对偏差由二项中位数最小化，k=floor(N/2) 是中位数。若 N 奇数，中位数之间的绝对偏差是常数。因此定义

\[
v_N=\mathbb E|J-N/2|=\mathbb E|J-k|,\qquad U_N=N/2-v_N,
\]
\[
A_N^{\mathcal F}:=\max_\rho t_{\mathcal F^{\otimes N}}(\rho)\le U_N.
\tag{9.6}
\]

这里的上界覆盖所有量子输入，没有限制为经典码。另由 (9.4)，I_c≤EJ=N/2，最大混合输入饱和，故

\[
C_N^{\mathcal F}:=\max I_c(\mathcal F^{\otimes N})=N/2.
\tag{9.7}
\]

### 9.2 一个全尺度构造达到熵阈值，误差由随机矩阵秩确定

取随机二元矩阵 G∈F₂^(N×k)，k=floor(N/2)，独立均匀条目。令 rho_G 是其计算基码空间 im G 上的均匀混合；即使 G 不满秩也合法。于是

\[
S(\rho_G)=\operatorname{rank}G\le k.
\tag{9.8}
\]

坏位置的 X 测量结果对每个 Z 码字都是均匀且独立的；剩余好位置是投影码 im G_S 上的均匀混合。因此

\[
I_c(\mathcal F^{\otimes N},\rho_G)=\mathbb E_S\operatorname{rank}G_S,
\quad
t(\rho_G)=2\mathbb E_S\operatorname{rank}G_S-\operatorname{rank}G.
\tag{9.9}
\]

这一步依赖互补基；若坏测量和码字采用同一基底，公式不成立。

对均匀 j×k 二元矩阵，令 d=min(j,k)−rank。若 j≥k，核向量第一矩给

\[
\mathbb E2^d=1+(2^k-1)2^{-j},\qquad
\mathbb Ed\le\mathbb E(2^d-1)\le2^{-(j-k)}.
\tag{9.10}
\]

j<k 时对转置同理，故 E d≤2^(-|j−k|)。对全部 G、S 平均，并使用 (9.8)，

\[
\mathbb E_G t(\rho_G)
\ge2\mathbb E\min(k,J)-k-r_N=U_N-r_N,
\]
\[
r_N:=2\sum_{j=0}^N2^{-N}\binom Nj2^{-|j-k|}
\le\min\{2,6p_N^*\},\quad p_N^*=2^{-N}\binom N{\lfloor N/2\rfloor}.
\tag{9.11}
\]

最后一步用 sum_{j∈Z}2^(-|j−k|)=3。必有一个明确有限二元码达到平均下界；不需要枚举所有量子编码，也不需要满秩条件化。

因此得到全块长定理

\[
\boxed{\max\{0,U_N-r_N\}\le A_N^{\mathcal F}\le U_N.}
\tag{9.12}
\]

### 9.3 渐近式和尾界由机制推出

二项绝对偏差有精确式

\[
v_{2m}=\frac{m\binom{2m}{m}}{4^m},\qquad
v_{2m+1}=\frac{(2m+1)\binom{2m}{m}}{2^{2m+1}}.
\tag{9.13}
\]

由 Stirling 及 p_N*=O(N^(-1/2))，

\[
\boxed{A_N^{\mathcal F}=\frac N2-\sqrt{\frac{N}{2\pi}}+O(N^{-1/2}).}
\tag{9.14}
\]

这里 C_N=N/2 精确可加；全部平方根差额来自 beta_N=C_N−A_N。相应

\[
\boxed{G_N^{\mathcal F}:=A_{2N}^{\mathcal F}-2A_N^{\mathcal F}
=(2-\sqrt2)\sqrt{\frac N{2\pi}}+O(N^{-1/2}).}
\tag{9.15}
\]

若写 A_N=U_N−e_N，0≤e_N≤r_N，则非渐近界还给
2v_N−v_2N−r_2N≤G_N≤2v_N−v_2N+2r_N。

极限率为1/2，dyadic 望远镜和精确满足

\[
\boxed{\frac{v_N}{N}\le
T_G^{\mathcal F}(N)=\frac12-\frac{A_N^{\mathcal F}}N
\le\frac{v_N+r_N}{N}
=\frac1{\sqrt{2\pi N}}+O(N^{-3/2}).}
\tag{9.16}
\]

平方根来自独立好位置数的波动，以及输入熵 k 和可保留条件熵 J 之间的阈值，而非低阶数据拟合。这个结果校准了 G 的机制，**不证明原 K_n 的 beta_n、Gamma_n 或 G_n 具有同一尺度**。

## 10. 核心命题的准确状态与路线选择

本轮没有得到原目标

\[
I(R:E)_{\tau}\ge\frac{S(\tau)-2a_n-e_n}{2}
\tag{10.1}
\]

的次线性、可累计 e_n。现在有两条可以分别检验的接口。

**接口一：同一批真实误差的参考敏感响应。** J_U 是可严格微分、可聚合支付的自然量；(6.8)–(6.10) 给实际 leakage 下界。剩余问题是：在净联合竞争区，真实加权核是否强迫足够大的、可同时实现的 packed 响应，或者强迫它对应一个明确局部重优化收益？一般 frame 张成、普通协变性或单点正曲率都不足以保证。

**接口二：相干信息正则化与转换亏损分别处理。** 若能得到

\[
R_\to-c_n/n\le E_c(n,p),\qquad \beta_n/n\le E_\beta(n,p),
\tag{10.2}
\]

并且两误差有可计算消失模数，便直接闭合原率，不必逐项求最优 G_n。第9节说明转换亏损可能由信息／熵阈值的真实波动控制；实际独立 Pauli 噪声的经典权重集中尚不足以控制全部条件量子信息谱，不能据此宣布 (10.2)。

已有近最优响应窗口可用到 (5.2) 的外部近最优比较态，但若误差仍写成 nR−a_n，就是把未知尾部带回自身。须明确分离已知物理输入、真实 CP 成本、近最优性亏损和未知转换量。

若选择历史方案，则新的不等式必须真正比较

\[
dS+2(\chi_E-\chi_B)-2\mathcal Q_T
\quad\text{与明确可回收的局部信用及跨尺度余项}.
\tag{10.3}
\]

不能只再次证明失败概率小、历史能随机化、原始 Xi 下降或某个算子代数可精确表示。

## 11. 方法范围反例和已排除的推理

以下均为范围结论，不是原 tight 猜想的反例。

1. 第9节 F 可降解且 t_F 恒为0，单次所有局部信用为0，仍有 G_1=1/2。更一般的 flagged id/replacer/dephase 家族证明：即使 t 单块严格凹、边缘全局最优，并具有完整共同记忆的锚定相对熵阶，仍可严格超可加；详见 agents/entropy.md。不能把共同记忆顺序转成实际交叉边界比较。
2. E 将此前 qutrit 擦除反例加上 epsilon=2^(-12) 的满秩协变 replacer。它具有严格正 Choi、单射、完整酉协变性、全部 U,z 探针和几何返回，仍有三次得分超过三倍单次最大值：差至少 (118/729)log₂3−15/128>0。完整连续性推导在 agents/audit.md。这说明新探针工具及全 Choi 正性本身不能替代实际退极化权重。
3. 实际 K_n 的正 Choi 也排除整个通道的精确 degradability（n≥4）。这是 Cubitt–Ruskai–Smith 的标准结构限制在本模型的应用：纯输入 Bob 输出满秩 d_B，若可降解则最小环境维数不超过 d_B；实际正 Choi 的最小环境维数为 d_n d_B>d_B。它不影响 F_U→K 的明确 Bob 退化关系，也不排除受限输入上的近似比较。

## 12. 文献使用、跨领域启发与未移植条件

本轮首先按机制检索，覆盖算子 CP 分解、随机矩阵、量子／经典信息谱、非凸熵优化、条件期望张量化、随机化与摊销。没有重新声称逐篇阅读今年全部 quant-ph/math；此前大范围元数据综述与本次精读是不同工作。各 agent 报告列出了实际读取的章节和失败的迁移条件。

| 一手文献 | 实际用途与读取位置 | 本题仍需新增的内容 |
|---|---|---|
| Raginsky, [math-ph/0303056v3](https://arxiv.org/html/math-ph/0303056v3) | §3.1–3.2：CP Radon–Nikodym 与 Kraus 实现 | 实际加权 lift、共同 CP packing 与得分响应 |
| D’Ariano–Perinotti–Sacchi, [quant-ph/0310013v2](https://arxiv.org/html/quant-ph/0310013v2) | §2–3：算子 frame／群表示 | 有成本的、净得分相关的可见性 |
| Tropp, [1004.4389v7](https://arxiv.org/html/1004.4389v7) | Theorem6.1(ii)、Lemma6.7：矩阵 Bernstein | 隐藏输入是否属于实际联合竞争区 |
| Gao–Rouzé, [2102.04146](https://arxiv.org/abs/2102.04146) | 完整熵不等式及由二次估计到熵估计的结构 | 带符号 Bob／环境比较与交叉条件 |
| Bardet–Capel–Rouzé, [2001.07981](https://arxiv.org/abs/2001.07981) | 非交换条件期望的近似张量化 | 当前量不是现成的单一正相对熵 |
| Gao–Wang, [2609.20753v1](https://arxiv.org/html/2609.20753v1) | §2、§4：hypercontractivity、Jensen–Shannon 与因子化 | 不把普通混合误差当净联合优势 |
| Liu–Hayashi, [2609.09731v1](https://arxiv.org/html/2609.09731v1) | §III–V：全局最优条件与反例 | 本得分非凹，不能套凸目标认证 |
| Salek–Hayashi, [2610.18785v1](https://arxiv.org/html/2610.18785v1) | §2、§4：有限相对熵恒等式与支持面收敛 | 单调迭代不代表全局选择定理 |
| Tang–Zhu–Bai–Wang, [2609.28592v1](https://arxiv.org/html/2609.28592v1) | §4、AppendixA：triangular 支撑、logdet 与保持两期望分解 | 实际 Stinespring 低秩支撑质量指数小 |
| Berta–Wilde, [1709.04907v2](https://arxiv.org/abs/1709.04907) | §3–4：摊销与逐次望远镜 | 需要同一实际历史的正确价格与边界 |
| Hayden–Leung–Shor–Winter, [quant-ph/0307104v3](https://arxiv.org/abs/quant-ph/0307104) | §I–II：随机化和纯化参考的区别 | 无参考随机化不替代 diamond 混合 |
| Vacchini, [1906.00693](https://arxiv.org/abs/1906.00693) | §II–III：量子 renewal 与操作次序 | 重启不免费保留原浴局域性 |
| Cubitt–Ruskai–Smith, [0802.1360v2](https://arxiv.org/pdf/0802.1360) | Theorem3／§2.2：可降解通道维数限制 | 不能假设实际完整 K_n 可降解 |
| Cubitt et al., [1408.5115](https://arxiv.org/abs/1408.5115) | 主控核查摘要命题：一般信道可延迟出现正容量 | 不把一般无界块长例子当本固定退极化模型的反例 |

没有以这些文献的名称、类比或数值稳定性替代本报告的实际公式推导。第9节所用二元矩阵核第一矩在正文完整自证，不借用未读取的随机码渐近定理。

## 13. 验证结果及其边界

所有主要结果为解析推导。A/B/C/D/E 和主控交叉核查了关键积分、CP 边界、有限包络、旁观系统、历史账本与全块长二项校准；这不是外部独立验证。

仅使用一个实际 K4、p=0.137、三位置循环、相位 i、epsilon=0.002 的针对性实现检查：

- 环境仪器完备性残差约 4.90e−15，真实 lift 残差约 5.80e−16。
- 成功公式、标量失败、几何随机幂返回的残差均低于 1e−14。
- 实际内在 CP 比值约636.77895，J_U约4.50763；失败得分提升约0.00134385，一阶预测约0.00133600，非负余项约7.85e−6，处于统一余项界内。
- 加权失败价格约3.53e−5，内在 CP 上界约8.38e−5；双基价格等式残差约5.61e−17。
- 同一三循环及其平方的一组明确 CP 可行权重给 packed 响应约0.00353910，同仪器条件价格约0.00366868，实际完整泄漏约0.65538509；旗标恒等式残差约3.20e−16。这只核查一个可行打包，未优化该 SDP。
- 不同旗标模型的单次 pi 得分0，两次 Z-copy 得分1/2；一个固定三位二元码的秩公式给精确有理得分3/4。

这些是双精度身份核对和有限有理数核对，不是优化器全局证书、有向区间证书或原容量上下界。没有做小块容量扫描、包络拟合、p=1/5 判据或数值外推。

运行：

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verification/verify_round30.py

## 14. 继续研究的交接说明

优先读本报告第2、4–7、9–10节；agents/ 给出全部细节和范围反例，prerequisites/ 是本轮实际使用的前置材料。本包不宣称包含此前所有轮次的完整历史。

下一步的成功标准应当是以下之一：

- 利用实际独立退极化权重，证明净联合竞争者的 packed 参考敏感响应／条件响应能够支付所需泄漏，且局部重优化代价不被遗漏。
- 控制 beta_n 的实际量子信息谱转换误差，并独立获得 c_n 的有效全局 converse。
- 证明一个具体核心桥梁不成立，给出实际模型和一般块长的反例，从而明确更换路线。

仅改善 CP 通用常数、张成整个算子空间、证明一次历史可混合或观察更多低阶数据，不满足这一标准。

**本轮取得了实际响应与共同泄漏支付的严格接口，也解析闭合了一个说明 G_n 机制的全块长模型；原实际 K_n 的 tight m/n 与有效 G_n 尾部仍未闭合。**

