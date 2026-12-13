# C：相干信息的有限局部比较、实际补信道 Gram 结构及全局化障碍

日期：2026-10-25。全部熵与相对熵以 log₂ 计。主结果均为解析推导，不含优化扫描。以下不声称优先权；外部文献的使用范围见末节。原实际模型的有效 Gamma/G 尾部和最终 tight m/n 尚未闭合。

## C1. 模型与固定浴支持

固定 0<p<1/4、偶数 n。A=A_n 是完整 singlet 空间，d=dim A，B 为 n 个物理 qubit，b=2^n。K=N_p^⊗n Ad_V，E=K^c 为实际完整补信道，Q=K⊗K。所有参考均保留完整纯化。设 pi=I_A/d，固定浴空间为 H_E^0=supp E(pi)；所有浴对数只在此空间上定义。

\[
I_c(K,\rho)=S(K\rho)-S(E\rho),\quad c_n=\max_\rho I_c(K,\rho),\quad
\gamma(\tau)=I_c(Q,\tau)-2c_n.
\tag{C1}
\]

实际噪声写为 N_p=lambda id+delta R，delta=4p/3，R(rho)=Tr(rho)I_2/2。因此

\[
K(\rho)\ge\mu I_B,\qquad \mu=(2p/3)^n>0,
\qquad C_K\succeq\frac{\delta^n}{b}I_{A\otimes B}.
\tag{C2}
\]

C_K 为未归一化 Choi，Tr_B C_K=I_A。第二式保留 all-replacer 项，其余为 CP。特别地 C_K>0。

## C2. c-only 凹代理与可认证的任意有限比较态

对任意忠实浴态 eta（位于固定支持），定义

\[
F_\eta(\rho)=S(K\rho)+\operatorname{Tr}E\rho\log_2\eta,\qquad
H_\eta=E^\dagger(\log_2\eta).
\tag{C3}
\]

直接展开得

\[
\boxed{I_c(K,\rho)-F_\eta(\rho)=D(E\rho\Vert\eta)\ge0.}
\tag{C4}
\]

F_eta 对输入凹。实际 K 在 lambda>0 时单射：其物理 Pauli 作用特征值为 lambda^weight，V 的算子嵌入也单射。因此不同输入产生不同 Bob 输出，熵严格凹性使 F_eta 严格凹；其最大化输入唯一。此唯一性只针对固定 eta，不表示原 c_n 全局选择已经解决。

更重要的是不必使用精确代理最大化 oracle。任取明确合法比较态 omega，令

\[
\beta=K\omega,\quad
B_\eta(\omega)=\lambda_{\max}[H_\eta-K^\dagger\log_2\beta],\quad
Z=B_\eta(\omega)I-H_\eta+K^\dagger\log_2\beta\succeq0.
\tag{C5}
\]

由于 (C2)，beta 始终忠实。定义显式代理对偶亏损

\[
\epsilon_\eta(\omega)=B_\eta(\omega)-F_\eta(\omega)=\operatorname{Tr}\omega Z\ge0.
\tag{C6}
\]

对任意 rho，使用 D(Krho||beta)=−S(Krho)−Tr Krho log beta，得到精确式

\[
\boxed{F_\eta(\rho)=B_\eta(\omega)-\operatorname{Tr}\rho Z-D(K\rho\Vert\beta).}
\tag{C7}
\]

因此任意明确比较态就给一个有限可认证对偶三元组 (beta,Z,epsilon)。无需假定已经求出原 c_n，亦无需对 F 求到精确最大值。

若 omega 是 F_eta 的唯一最大化输入，令 M_eta=F_eta(omega)。其一阶条件给 H_eta−K†log beta≤M_eta I，且根期望等于 M_eta。因此 B_eta=M_eta、epsilon=0，Tr omega Z=0。Gibbs 变分同样给精确内层对偶

\[
\boxed{M_\eta=\inf_{Y=Y^\dagger}\{\log_2\operatorname{Tr}2^Y+
\lambda_{\max}(H_\eta-K^\dagger Y)\}.}
\tag{C8}
\]

上界由 Gibbs 熵变分逐个 Y 给出，取 Y=log beta、上面的一阶条件达到等号。这里无需外层 minimax 交换。

对于任意根 rho，(C4)、(C7) 给真实有限信用恒等式

\[
\boxed{I_c(K,\omega)-I_c(K,\rho)
=\operatorname{Tr}\rho Z+D(K\rho\Vert K\omega)
+D(E\omega\Vert\eta)-D(E\rho\Vert\eta)-\epsilon_\eta(\omega).}
\tag{C9}
\]

例如 eta=E[(1−nu)rho+nu pi] 时，根贴合误差≤−log₂(1−nu)。如果采用 exact proxy optimizer，则 epsilon=0；三个非负项必须共同支付这一平滑误差。任意方向得分改进不自动为正。

产品浴参考的代理严格可加：

\[
F_{\eta_1\otimes\eta_2}^{Q}(\tau)
=F_{\eta_1}^{K}(\tau_1)+F_{\eta_2}^{K}(\tau_2)-I(B_1:B_2),\qquad
M_{\eta_1\otimes\eta_2}^{Q}=M_{\eta_1}^{K}+M_{\eta_2}^{K}.
\tag{C10}
\]

前式直接分解 Bob 熵；上界用互信息非负，下界取产品最大化输入。

## C3. planning 支付式的严格核查与有限证书版本

给定任意 tau，取 sigma_nu=(1−nu)tau+nu pi⊗pi，eta=(E⊗E)sigma_nu，eta_i 为边缘。令 d_nu=D((E⊗E)tau||eta)，则

\[
0\le d_\nu\le b_\nu:=-\log_2(1-\nu).
\tag{C11}
\]

这是 eta≥(1−nu)(E⊗E)tau 与 log 算子单调性的直接结果。取任意两个明确比较态 omega_i，按 (C5)–(C6) 定义 beta_i,Z_i,epsilon_i。再定义

\[
\mathcal C_\eta=(E\otimes E)^\dagger[\log_2\eta-\log_2(\eta_1\otimes\eta_2)],
\qquad \widehat Z=Z_1\otimes I+I\otimes Z_2.
\tag{C12}
\]

分解联合代理，并用 (C7)，精确得到

\[
\begin{aligned}
F_\eta^Q(\tau)-B_1-B_2
={}&\operatorname{Tr}\tau(\mathcal C_\eta-\widehat Z)
-D(Q\tau\Vert\beta_1\otimes\beta_2).
\end{aligned}
\tag{C13}
\]

这里的 Bob 相对熵同时包含其跨块互信息与两个边缘相对熵。再由 (C4)、(C6) 得

\[
\begin{aligned}
I_c(Q,\tau)-\sum_i I_c(K,\omega_i)
={}&d_\nu+\sum_i\epsilon_i
+\operatorname{Tr}\tau(\mathcal C_\eta-\widehat Z)\\
&-D(Q\tau\Vert\beta_1\otimes\beta_2)
-\sum_iD(E\omega_i\Vert\eta_i).
\end{aligned}
\tag{C14}
\]

因为各 I_c(K,omega_i)≤c_n，得到有限证书接口

\[
\boxed{\begin{aligned}
\gamma(\tau)\le{}&b_\nu+\sum_i\epsilon_i
+\operatorname{Tr}\tau(\mathcal C_\eta-\widehat Z)\\
&-D(Q\tau\Vert\beta_1\otimes\beta_2)
-\sum_iD(E\omega_i\Vert\eta_i).
\end{aligned}}
\tag{C15}
\]

精确代理最大化时 epsilon_i=0，即 planning 式。任意有限求解或纯态 fallback 均可用，但 epsilon_i 必须保留。没有实际全 n 支付不等式时，(C15) 仍只是比较接口：其右侧恰是 I_c(Q,tau)−sum Ic(K,omega_i)+(b_nu−d_nu)，不是一个自动的小上界。

## C4. 正 Choi 补信道的实际 Gram 正规形

取 K 的实际 Kraus A_e:B×A，定义 L 的行、列为

\[
L_{e,(b,a)}=(A_e)_{ba}.
\tag{C16}
\]

逐项展开补信道给

\[
\boxed{E(\rho)=L(I_B\otimes\rho)L^\dagger,\qquad
\operatorname{Tr}_B L^\dagger L=I_A.}
\tag{C17}
\]

这里没有 rho^T；转置只出现在 L†L 与所选 Choi 矩阵的约定关系 L†L=C_K^T。C_K>0 使 L 满列秩。实际非最小浴中 L 可为矩形，但其像恰为固定 H_E^0；限制到该像后 L 可逆。

令 S=B⊗supp rho。由 L 的单射性，

\[
\boxed{\operatorname{rank}E\rho=b\,\operatorname{rank}\rho,\quad
\operatorname{supp}E\sigma\subseteq\operatorname{supp}E\rho
\Longleftrightarrow\operatorname{supp}\sigma\subseteq\operatorname{supp}\rho.}
\tag{C18}
\]

于是未平滑 eta=E rho 的代理 F_eta 对任何打开输入支持的比较态取 −infinity；zero-smoothing 代理锁住原支持。这是实际 full-Choi 几何，而非输入谱下界假设。

若 q_A=Tr Pi_ker(rho) sigma、q_E=Tr Pi_ker(E rho) E sigma，则对任意 v，
dist(Lv,LS)≥s_min(L)dist(v,S)。平方后得到

\[
L^\dagger\Pi_{\ker E\rho}L\succeq\lambda_{\min}(C_K)\Pi_{S^\perp},\qquad
\boxed{q_E\ge b\lambda_{\min}(C_K)q_A\ge\delta^n q_A.}
\tag{C19}
\]

这也给 c-only 开秩势垒。对 rho_epsilon=(1−epsilon)rho+epsilon sigma，零本征值熵展开及 (C2) 的 Bob 满秩性给

\[
\boxed{I_c(K,\rho_\epsilon)-I_c(K,\rho)
=-q_E\epsilon\log_2(1/\epsilon)+O(\epsilon).}
\tag{C20}
\]

只要输入确实开秩，q_E>0。因此去掉 t 中的输入熵惩罚并不消除环境引起的开秩势垒。特别取两个正交纯输入，各自 Ic=0，而足够小的非平凡混合由 (C20) 得 Ic<0，故 actual n≥4,p>0 的 Ic 输入函数必不凹。阈值常数可能随 n 很差，此式不声明算法复杂度下界。

## C5. 可概率恢复、最大散度精确保留及其范围

令 alpha=b lambda_min(C_K)∈(0,1]。在固定浴支持上定义成功 CP 映射

\[
\mathcal R_s(X)=\frac\alpha b\operatorname{Tr}_B[L^{-1}XL^{-\dagger}].
\tag{C21}
\]

其 trace effect 为 (alpha/b)(LL†)^−1≤I，所以 trace-nonincreasing，且 R_s(E rho)=alpha rho。失败部分丢弃为固定正交旗标，得到补信道后处理为成功概率 alpha 的量子擦除信道。因此普通 DPI 给

\[
\boxed{D(E\rho\Vert E\sigma)\ge\alpha D(\rho\Vert\sigma),\qquad
I(R:E)\ge\alpha I(R:A)=2\alpha S(\rho).}
\tag{C22}
\]

actual alpha≥delta^n，故这个一般块长下界指数弱；不把它当有效尾界。逐物理位点执行对应解码，还可得到随机子集量子擦除观察；但秘密共享／纠错编码阻止从任意随机子集信息直接推出线性总泄漏。

root 提出并由 C 独立核查的进一步结论：对 sigma>0，令 A=sigma^−1/2 rho sigma^−1/2，

\[
U=(E\sigma)^{-1/2}L(I_B\otimes\sigma^{1/2}).
\]

在固定浴支持上 U 为酉，且

\[
(E\sigma)^{-1/2}E\rho(E\sigma)^{-1/2}=U(I_B\otimes A)U^\dagger.
\tag{C23}
\]

对具有相应有限泛函演算的 f，定义最大型散度

\[
\widehat D_f(\rho\Vert\sigma)=\operatorname{Tr}\sigma f(\sigma^{-1/2}\rho\sigma^{-1/2}).
\]

代入 (C23)，再用 Tr_B L†L=I，得到

\[
\boxed{\widehat D_f(E\rho\Vert E\sigma)=\widehat D_f(\rho\Vert\sigma),\qquad
D_{\max}(E\rho\Vert E\sigma)=D_{\max}(\rho\Vert\sigma).}
\tag{C24}
\]

证明 trace 化为 Tr[(I⊗sqrt sigma)L†L(I⊗sqrt sigma)(I⊗f(A))]=Tr sigma f(A)。Dmax 由相对密度谱等于 A 的 b 次复制直接得到。最大 f-divergence 的标准单调性要求 operator-convex 等条件；这里保留恒等式的代数计算并不替代这些定义条件。特别地 BS（f(x)=xlog x）精确保留。

因此不能通过把 Umegaki 环境相对熵粗暴替换为 BS/Dmax，再期待它展示实际弱噪声依赖的收缩；实际信息变化保留在 maximal 与 Umegaki 之间的差中。这个结论不是原容量的 no-go。

还有一个实际全输入 less-noisy 障碍。取纯 psi、rho 在其正交补有正质量，sigma_nu=(1−nu)psi+nu pi。由 (C22)，DE(E rho||E sigma_nu)≥alpha D(rho||sigma_nu)→infinity；而 (C2) 给

\[
D(K\rho\Vert K\sigma_\nu)\le\log_2(1/\mu)<\infty.
\tag{C25}
\]

所以 actual n≥4,p>0 不满足对全部 full-rank 参考也成立的 DB≥DE 顺序；同一极限甚至排除任意有限常数 C 的全输入 DE≤C DB。这严格排除了直接套用以该顺序为前提的 coherent-information BA 全局收敛定理；不只是尚未验证其假设。上述开秩展开还说明补信道有正单字母相干信息，符合既有 rank-perturbation 文献思想。

## C6. 实际全秩对称固定点可以严格次优

完整 singlet A_n 上的 S_n 表示不可约。实际 K 及 E 对置换协变，故 eta_pi=E pi 在浴表示下不变，H_pi=E†log eta_pi 在输入上为标量。于是

\[
F_{\eta_\pi}(\rho)=S(K\rho)+\text{constant}.
\tag{C26}
\]

置换 twirl 将任意 rho 送为 pi，故 S(Krho)≤S(Kpi)。严格熵凹性与 K 单射使等号当且仅当 rho=pi。所以该代理有唯一全秩解 omega=pi，且 M=Ic(K,pi)、Z=0、根环境贴合信用0。

这不认证 c_n。令 h4(p)=h2(p)+p log₂3、Delta_n=n−log₂d_n=O(log n)。物理 singlet 混态 V pi V† 相对于物理最大混合态的散度为 Delta_n。Bob DPI 给

\[
0\le n-S(K\pi)\le\Delta_n.
\]

实际 Pauli 浴的对角始终为 w_P；物理最大混合输入的浴态恰为 diag w。再次 DPI 给

\[
0\le nh_4(p)-S(E\pi)=D(E\pi\Vert\operatorname{diag}w)\le\Delta_n.
\]

两式相减得到

\[
\boxed{|I_c(K_n,\pi_n)-n[1-h_4(p)]|\le\Delta_n.}
\tag{C27}
\]

对任意固定 p 满足 h4(p)>1，大 n 时 Ic(Kpi)<0，而任何纯输入 Ic=0。因此 pi 是 actual strictly-suboptimal 的全秩自洽代理固定点，且内层最大化仍唯一。这里不声称 pi 是原 Ic 的局部极大或算法吸引子；仅排除唯一内层解／对称固定点自动认证外层全局最优的推理。没有使用 p=1/5 数值判据。

还可选 logical A_n⊗A_n 上最大纠缠纯态 tau，其边缘为 pi。纯联合输入 Ic(Q,tau)=0，于是

\[
I(E_1:E_2)-I(B_1:B_2)=-2I_c(K,\pi)>0
\tag{C28}
\]

可广延，而两个本地 canonical proxy 都停在 pi、信用为0。它否定的是 raw joint advantage 自动产生正代理信用；净 gamma=−2c_n≤0，故不是正净 Gamma 的反例，边缘亏损不能省略。

## C7. 外层交换恰退化为经典输出信息半径

由 (C4) 与平滑逼近，

\[
c(K)=\sup_{\sigma>0}M_{E\sigma}
=\sup_{\sigma>0}\inf_Y\{\log_2\operatorname{Tr}2^Y+
\lambda_{\max}[E^\dagger\log E\sigma-K^\dagger Y]\}.
\tag{C29}
\]

若免费交换外层 sup、inf，得到的上界精确为

\[
\boxed{\inf_Y\sup_{\sigma>0}\Phi(\sigma,Y)
=\inf_{\zeta>0,\operatorname{Tr}\zeta=1}\max_{\psi\ \mathrm{pure}}D(K\psi\Vert\zeta).}
\tag{C30}
\]

证明对纯 psi，sup_sigma Tr Epsi log E sigma=−S(Epsi)，由相对熵非负及 sigma→psi 的平滑得到。交换两个 supremum、用纯输入 SEpsi=SBpsi，再令 zeta=2^Y/Tr2^Y，直接得到 (C30)。它是单字母 Holevo 输出信息半径，不能不加证明当作趋紧量子 converse。

对 actual irreducible K_n，这个半径甚至有精确形式

\[
\chi_{\rm rad}(K_n)=S(K_n\pi_n)-\min_{\psi\ \mathrm{pure}}S(K_n\psi).
\tag{C31}
\]

因为 K†logKpi scalar，D(Kpsi||Kpi)=S(Kpi)−S(Kpsi)。任意 zeta 对一个最小输出熵纯态的置换轨道平均散度为右侧+D(Kpi||zeta)，所以 inf_radius≥右侧；zeta=Kpi 达到。

一般方法范围例：d 维 erasure 概率 epsilon<1/2，Bob／浴熵分别为 h2(epsilon)+(1−epsilon)S(rho) 与 h2(epsilon)+epsilon S(rho)，所以 c=(1−2epsilon)log d。纯输出相对于最大混合输入输出的散度是 (1−epsilon)log d；由同一轨道平均论证，这是输出信息半径。因而外层交换损失 epsilon log d 可广延。这个例子不是 actual K_n 的最优间隙断言，只说明代理全局化交换不可能普遍无损。

## C8. 与多方向响应的实际对接位置

canonical pi 上 Ic 的一阶输入梯度为标量，因此所有 rho 有精确式

\[
I_c(K,\rho)-I_c(K,\pi)=D(E\rho\Vert E\pi)-D(K\rho\Vert K\pi).
\tag{C32}
\]

这也能沿 rho_t=pi+tX、X=rho−pi 写为

\[
I_c(K,\rho)-I_c(K,\pi)
=\frac1{\ln2}\int_0^1(1-t)
[\mathcal Q_{E\rho_t}(EX)-\mathcal Q_{K\rho_t}(KX)]dt.
\tag{C33}
\]

端点 rho 可能有核，用 t↑1 及熵连续性解释反常积分。这里是真正 input-direction 的 signed bath−Bob BKM 差，不等同于保留参考的 noise-direction 正 Gram。下一条新定理必须把实际 noise 多方向共同约束与 (C15)/(C32) 的有符号支付连接；单独再次证明某个正 Gram 不够。

本轮尚未得到 (C15) 右侧的一般块长可累计小上界。正面结果为有限可认证接口和 full-Choi 补结构；负面结果为精确指定的方法失效，不能解释为原 tight 猜想错误。

## C9. 文献检索、实际阅读与归属

先检索非凸熵代理、信息半径、量子 BA、rank perturbation、maximal f-divergence 与补信道，然后针对实际模型做上述自证。没有做低阶优化或包络。

- Salek–Hayashi, [2610.18785v1](https://arxiv.org/html/2610.18785v1)：实际读取 §2.2、§2.5–2.7（特别 Example2.5 与 global convergence 的凸性条件）、§4.2 Proposition4.1–4.2。参考敏感相对熵差和有限支持处理有启发；其驻点／monotone iteration 不能当本题全局 converse。
- Ramakrishnan–Iten–Scholz–Berta, [1905.01286v4](https://arxiv.org/html/1905.01286v4)：实际读取 §VI.1–VI.2 Eq64–73 与 less-noisy 顺序。我们的 (C25) 直接说明 actual 全输入不满足该前提；没有借用其全局误差界。
- Matsumoto, [1311.4722v4](https://arxiv.org/html/1311.4722v4)：实际读取 §6.1 Theorem6.1 的闭式、§6目录中 reverse test/RLD 范围。maximal f-divergence 的定义与标准归属来自该文；(C23)–(C24) 是本轮 root提出并由C独立核查的具体补信道代数应用，不声称文献首创。
- Singh–Datta, [2107.00392v2](https://arxiv.org/html/2107.00392v2)：实际读取 §3 Eq10–12、Theorem3.1、Corollary3.2 的rank-perturbation论证；actual补信道正相干信息也是该维数／满秩纯输出判据的直接应用，非本轮首创。没有把其随机通道结论当本 actual 模型定理。
- [2610.29373v1](https://arxiv.org/html/2610.29373v1)、[2608.15833](https://arxiv.org/abs/2608.15833) 仅检索到标题／摘要及相关假设作为后续候选；正文定理未被本报告依赖。

内部 E 已独立核查 (C8)、(C9)、(C15)（含任意 finite omega 的 epsilon 修正）、Gram 支持／heralded recover、全秩 canonical fixedpoint 与 (C27)、外层信息半径 (C29)–(C31)、input BKM式 (C33)。root 与 E 同时核查最大散度字典。没有外部同行审查或形式化验证。
