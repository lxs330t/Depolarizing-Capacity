# tight m/n：第1—34轮历史工具复核与当前目标的重新接线

日期：2026-10-25。任务是回顾既有研究、辨认未充分使用的工具，不启动新一轮数值优化。所有熵和相对熵用 bit；ln 为自然对数。

本次按证明依赖检查截至第19轮总回顾、第26轮机制复核、第25—34轮报告及相关原始证明，重点回读第7轮谱正规形、第10轮子码和自旋证明、第15轮窗口、第27—30轮支付/响应、第31—34轮转换与证书。没有逐行重证全部数百份历史附录，也没有重新运行历史率证书。第24轮仍未定位到独立保存的报告，不填入推测内容。内部模型交叉审查不等于外部同行评审。

**主要发现：有若干旧工具可以更直接、更强地接入当前目标。第34轮部分基础结构属于重推，应修正其推进归属。没有发现一条已经证明、被遗漏后就能立即闭合最终率的定理。**

## 1. 当前目标与符号冻结

固定任意 0<p<1/4、偶数 n。物理噪声为
\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad \lambda=1-\frac{4p}{3}.
\tag{H1}
\]
完整 singlet 输入为
\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\quad
d_n=\frac1{n/2+1}\binom n{n/2},\quad \pi_n=I_{A_n}/d_n,
\]
\[
K_n=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n},\qquad
\mathcal E_n=K_n^c.
\tag{H2}
\]
保留实际全浴、全部重数和输入完整纯化 R。定义
\[
\ell_K(\rho)=I(R:E)_\rho=S(\rho)-I_c(K,\rho),
\quad t_K(\rho)=2I_c(K,\rho)-S(\rho)=I_c(K,\rho)-\ell_K(\rho),
\]
\[
a_n=\max_\rho t_{K_n}(\rho),\qquad c_n=\max_\rho I_c(K_n,\rho).
\tag{H3}
\]
t 和 Ic 不能混用；本文件的 b_n 仅用于旧两块 t 最优值，避免与历史平坦码最优值重名。

第31—32轮已经给出操作接口：
\[
0\le R_*-\frac{Q(K_n)}n\le E_F(n),\quad
E_F(n)=\frac{32(1+\sqrt2)}{\sqrt n}
+\frac{9[\log_2(n+1)+1]}n,
\]
\[
\frac{a_{kn}}{kn}\ge\frac{c_n}{n}-\frac{15}{\sqrt k}-\frac1{kn}.
\tag{H4}
\]
从而任意完整容量上证书 \(\widehat U_n\ge Q(K_n)\) 和明确合法输入 \(\omega_n\) 给
\[
R_*-\frac{a_{kn}}{kn}
\le\frac{\widehat U_n-I_c(K_n,\omega_n)}n
+E_F(n)+\frac{15}{\sqrt k}+\frac1{kn}.
\tag{H5}
\]
原始 noisy-EPR 操作归约仍是继承前提，本次没有从头重新证明它。

## 2. 首先修正研究重点：目标值上的两个优化严格分离

第33—34轮已证：对经合法群平均的可降级扩展 M_J、补信道 L_J，
\[
U_J=Q(M_J)=I_c(M_J,\pi_n),\qquad
g_J(\omega)=U_J-I_c(K_n,\omega)=h_J(\omega)+\mathfrak t_J(\omega).
\tag{H6}
\]
其中 h=I(R:F|B)，tfrak 为同一降级器的相对熵 DPI 损失，两项非负。

因此不仅有
\[
\inf_{J,\omega}g_J(\omega)=U_{\rm deg}(K_n)-c_n,
\tag{H7}
\]
而且固定 K_n 时，所有扩展都共享同一组输入优化器：
\[
\operatorname*{argmin}_\omega g_J(\omega)
=\operatorname*{argmax}_\omega I_c(K_n,\omega).
\tag{H8}
\]
任意两个输入的价格差
\[
g_J(\rho)-g_J(\omega)
=I_c(K_n,\omega)-I_c(K_n,\rho)
\tag{H9}
\]
完全不依赖 J。

“必须在同一个输入上核算 h 与 tfrak”依然正确；但它不意味着必须把扩展和输入当成一个双线性联合搜索问题。可分别构造一个好上证书与一个好输入下值，再比较它们。真正未证明的是上界族与下界族能否率级相遇。

此分离不表示优化容易：完整扩展的可行性、辅助维数和全局熵目标仍困难。它也不提供 Udeg-c 的消失界。

### 2.1 共同价格的更直接分解

纯 R B F G 上，条件互信息对偶性和链式法则给
\[
h_J(\omega)=I(R:F|G)_\omega
=I(R:E)_\omega-I(R:G)_\omega.
\]
又因扩展的相干信息为 S(omega)-I(R:G)，
\[
\boxed{
h_J(\omega)=\ell_K(\omega)-I(R:G)_\omega,\qquad
\mathfrak t_J(\omega)=U_J-S(\omega)+I(R:G)_\omega.
}
\tag{H10}
\]
因此
\[
0\le h_J(\omega)\le\ell_K(\omega),\qquad
g_J(\omega)=U_J-S(\omega)+\ell_K(\omega).
\tag{H11}
\]
这说明：在实际低泄漏码上 h 小对所有浴分裂统一成立，仍可能卡在扩展容量 U 与码的逻辑熵 S 之间。小 h 本身不是新压缩机制。

反事实检验：把原 Pauli 环境完全退相干，剩余 G 与 R 无关，确实反降级。但对应扩展可逆，
\[
U_J=\log_2d_n,\quad
h_J(\omega)=\ell_K(\omega),\quad
\mathfrak t_J(\omega)=\log_2d_n-S(\omega).
\tag{H12}
\]
故删除全部环境相干虽然可行，通常留下广延容量松弛。

### 2.2 上证书的直接信息保留目标

固定实际 pi 输入的 Choi 纯化 Omega。第34轮完整浴压缩定理给
\[
U_{\rm deg}(K_n)
=\log_2d_n-\sup_{\Lambda:\Lambda\mathcal E_n\ {\rm anti}}
I(R:G)_{(\mathrm{id}\otimes\Lambda)\Omega}.
\tag{H13}
\]
因此一个明确输入 \(\omega_n\) 的充分目标可写成
\[
I(R:G)_{\tau_n}
\ge\log_2d_n-I_c(K_n,\omega_n)-\varepsilon_n,
\quad \Lambda_n\mathcal E_n\ {\rm anti}.
\tag{H14}
\]
这等价于对应对称化证书满足 U-Ic≤epsilon；没有求出新上界。但它指出了构造浴处理时应保留的量：pi 参考下的相关，而非要求好码上 h 本身再小一遍。

## 3. 漏接的强工具之一：第7轮精确分层谱分解

第34轮的谱截断、分箱和平坦化成本 B_flat=O(log n) 可以直接由更早的精确结果替代。第7轮原文式(14b)已覆盖一般 alpha Ic-beta S；取 alpha=1,beta=0 就是当前目标，不必重新做谱分箱。

写
\[
\rho=\sum_{i=1}^d\lambda_i|i\rangle\langle i|,
\quad\lambda_1\ge\cdots\ge\lambda_d,\quad\lambda_{d+1}=0,
\]
\[
P_k=\sum_{i\le k}|i\rangle\langle i|,\qquad
q_k=k(\lambda_k-\lambda_{k+1}).
\]
则
\[
q_k\ge0,\quad\sum_kq_k=1,\qquad
\boxed{\rho=\sum_kq_kP_k/k.}
\tag{H15}
\]
定义
\[
z_1=1,\qquad z_k=\frac{(k-1)^{k-1}}{k^k}\ (k\ge2),
\quad Z_d=\sum_{k=1}^dz_k.
\tag{H16}
\]
令 u_k=k log₂k-(k-1)log₂(k-1)、nu_k=z_k/Z_d。输入 ensemble 的 Holevo 信息是
\[
\begin{aligned}
\chi_A
&=S(\rho)-\sum_kq_k\log_2k\\
&=H(\lambda)-\sum_k\lambda_ku_k\\
&=\log_2Z_d-D(\lambda\Vert\nu)
\le\log_2Z_d
\le\log_2(1+\ln d).
\end{aligned}
\tag{H17}
\]
这是精确恒等式，无小本征值截断。经典谱构造属于离散分层熵方法，相关文献归属见第7轮与本文末的一手来源；本次不是重新发现该经典构造。

同一真实信道上，
\[
I_c(K,\rho)-\sum_kq_kI_c(K,P_k/k)=\chi_B-\chi_E\le\chi_A.
\tag{H18}
\]
因此有一个 k 满足
\[
I_c(K,P_k/k)\ge I_c(K,\rho)-\log_2Z_d.
\]
用式(H9)，可加强为
\[
\boxed{
\forall\rho\ \exists P\ne0\ \forall J:\quad
g_J(P/\operatorname{rank}P)
\le g_J(\rho)+\log_2Z_d.
}
\tag{H19}
\]
选择 Ic 最大的谱层即可，完全不依赖 J。对完整 singlet，成本至多 log₂(1+n ln2)=O(log n)。

这里小的是准备的 Holevo 信息 chi_A，未断言 H(q) 小；它不授予任何物理标签，也不提供全态低成本模拟。数学构造不等于高效算法。

第34轮整合定理可将 B_flat 换成 log₂Z_dn。若沿用其忠实化、全局比较态、浴截断和锚平滑，则
\[
\begin{aligned}
\widehat U_n-I_c(K_n,\omega_n)\le{}&
g_J(\rho_n)+\log_2Z_{d_n}
+\frac{2\log_2d_n}{n^2}+h_2(n^{-2})\\
&-\log_2(1-n^{-2})+8+2w(2/n),
\end{aligned}
\tag{H20}
\]
其中 w(x)=(1+x)h₂(x/(1+x))。

这严格简化辅助规约，改善其显式常数；没有控制右侧未知主价格。

来源：第7轮 normal_form/EXACT_LAYERED_NORMAL_FORM.md，第3—4节、式(5)—(14b)。第34轮报告式34.59。

## 4. 漏接的强工具之二：第10轮 exact-KL 正规形也适用于当前 Ic

第10轮先证明了一条与信道目标无关的几何分解。对任意秩 D 的投影 P 和维数≤s的算子系统 S，存在正交分割
\[
P=\sum_jQ_j,\quad Q_jXQ_j=c_{j,X}Q_j\quad(X\in\mathsf S),
\]
\[
\lambda_j=\frac{\operatorname{rank}Q_j}{D},\quad
H(\lambda)\le\gamma(s),\quad
\gamma(1)=0,\quad
\gamma(s)=s^2h_2(s^{-2})\le2\log_2s+\log_2e.
\tag{H21}
\]
其证明由量子 anticlique/Tverberg 存在定理与几何停止的熵预算组成：每次从剩余 d 维空间取至少 ceil(d/s²) 维标量压缩，叶秩分布的平均停止步数≤s²，和参数1/s²几何分布比较给上式。它不是码枚举或高效解码定理。

旧证明在应用 t 之前已经写出相干信息的精确分解：
\[
I_c(K,P/D)
=\sum_j\lambda_j I_c(K,Q_j/\operatorname{rank}Q_j)+\chi_B-\chi_E.
\]
因此
\[
\max_jI_c(K,Q_j/\operatorname{rank}Q_j)
\ge I_c(K,P/D)-\gamma(s).
\tag{H22}
\]
接第3节，得到当前目标可直接使用的推论：
\[
\boxed{
\forall\rho\ \exists Q\ {\rm scalar\ compression\ of}\ \mathsf S\
\forall J:\quad
g_J(Q/\operatorname{rank}Q)
\le g_J(\rho)+\log_2Z_{d_n}+\gamma(s).
}
\tag{H23}
\]

对整数 0≤2k≤n，取物理 weight≤2k 的压缩 Pauli 算子系统，
\[
s\le M(n,2k):=\sum_{w=0}^{2k}3^w\binom nw,
\tag{H24}
\]
Q 精确纠正所有 weight≤k 的物理 Pauli 错误。显式附加成本可取
\[
\gamma(s)\le4k\log_2(3n)+2\log_2(2k+1)+\log_2e.
\tag{H25}
\]
例如 k=floor(sqrt(n)/(8 log₂(3n))) 给 O(sqrt n) 成本。

该代表码对任意≤2k物理位置集合 C 有
\[
\Omega_{RA_C}=\pi_R\otimes\Omega_{A_C},
\qquad I(R:E_C)=0.
\tag{H26}
\]
理由是 Q 对 C 上所有算子均标量压缩，随后局部补信道保持独立。条件于 E_rest 后则可能有大相关；典型错误重量 pn 是线性的，低权 exact-KL 不等于纠正典型噪声。

此外，若再混入 delta pi_n 以获得全支持，输入本身便不再是严格 exact-KL 平坦态。可以保留 exact-KL 核 Q 并显式支付平滑误差，或在平坦端点使用已证的反常积分处理；不能同时免费宣称满支持与非平凡 exact-KL 支持。

用途：下一轮可以针对这一结构代表类证明一般算子关系；低阶逻辑隐私不足以决定目标，已不只是一个非最优特殊码反例。

来源：第10轮 geometry/PROOFS.md 第2—4节，特别式3.10—3.12、4.10—4.14b。本节迁移是旧证明的直接推论，不宣称新的纠错存在定理。

## 5. 必须更正的推进归属：自旋规律第3轮已经存在

第10轮 geometry/PROOFS.md 明确写明：精确输入无关自旋规律继承第3轮 operator/singlet_multiplicity_channel.md 第3、5节。

对 n=2m，
\[
[a+b(z+z^{-1})]^m=\sum_r a_rz^r,\quad
a=(1+\lambda^2)/2,\quad b=(1-\lambda^2)/4,
\]
\[
q_j=(2j+1)(a_j-a_{j+1}).
\tag{H27}
\]
第10轮不仅有此式，还给出
\[
\Pr(j\ge J)\le(n+1)e^{-J^2/n},
\tag{H28}
\]
以及含实际方差 v=n(1-lambda²)/4 的细化
\[
\Pr(j\ge J)
\le(n+1)\exp\!\left[-\frac{J^2}{2(v+J/3)}\right].
\tag{H29}
\]
并已证明保留完整重数、归一化头部后的 diamond 距离和 t/G 误差界，例如
\[
|G_n-G_n^{\rm head}|\le24n\,\Pr(j\ {\rm in\ tail}).
\tag{H30}
\]

因此，第34轮该分布本身应归为继承/重推。第34轮值得保留的新增接线是：截断一般浴处理时不强迫每扇区 anti，保留原来的单一全局 Theta，再以稳健完整容量定理支付误差。

这不否定新接线的意义，但下一轮无需再次推导相同 q_j 或只改善经典自旋尾。

同时必须区分：

- 自旋指标 j 小，不意味着浴处理只作用于少数物理位置。
- 自旋扇区数少，不意味着每个重数空间小。
- 输入无关的扇区概率，不允许每支独立选择输入或强迫每支分别反降级。
- Gaussian 化的误差次数或自旋标签，不是 Gaussian 化任意量子重数态。

## 6. 旧响应窗口能用，但只能用在正确的近最优类别

第15轮定义
\[
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4,
\]
并从真实环境拆分给出
\[
\ell_p=I(R:B_{f(p)})+C_p,\qquad C_p\ge0.
\tag{H31}
\]
若 t_p(rho_n)≥a_n-epsilon_n、epsilon_n=o(n)，则
\[
\ell_p(\rho_n)\le nR_*-a_n+\epsilon_n=o(n),\qquad
S(\rho_n)/n\to R_*.
\tag{H32}
\]
广延响应面积集中在 [p,f(p)]，窗口外面积/n趋零；完整条件生产率、实际重数 CPTP 增量以及同输入正测度序都是已有工具。

但当前 U_n-Ic(K_n,omega_n) 的下值优化对象是 c_n。c_n 近最优不自动推出(H32)。令
\[
\beta_n=c_n-a_n\ge0.
\]
对 a_n 优化器 rho_a，
\[
c_n-I_c(K_n,\rho_a)\le\beta_n,\qquad
\ell_K(\rho_a)\le\beta_n.
\tag{H33}
\]
这只给定性 beta_n/n→0；没有新的有效模数。第31轮长度转换已经负责从任意 c_n 下值返回原 a_kn 操作率，不能为了使用旧窗口又免费假设所有 c_n 优化器低泄漏。

同样，响应窗口中的误差 nR_*-a_n 正是未知收敛差的一部分，不能用它支付待证主差。

旧窗口还有全输入有限公式
\[
2I_c(\rho,\mathcal N_p^{\otimes n})
=n[h_4(f(p))-h_4(p)]-\Delta_E-\Delta_B-C_p,
\quad\Delta_E,\Delta_B,C_p\ge0.
\tag{H34}
\]
它是保留实际信息损失的独立校准工具，给出已知粗 converse；没有控制这些非负项的最优共同规模。

来源：第15轮 root/NEAROPTIMAL_RESPONSE_WINDOW.md W6—W20；第30轮式2.1—2.5；第31轮长度转换；第32轮第1节已明确警示类别不能混用。

## 7. 不能漏掉的物理主体：参考敏感相干、真实加权 Gram 与检验损失

第7轮已经给出完整算子值核。记 L_QP=V_n†Q†PV_n、实际权重 w_P，则
\[
{}_E\langle P|\omega_{RE}|Q\rangle_E
=\sqrt{w_Pw_Q}(\sqrt\rho L_{QP}\sqrt\rho)^T.
\tag{H35}
\]
令 Delta_E 为 Pauli 标签退相干，则
\[
(\mathrm{id}_R\otimes\Delta_E)\omega_{RE}
=\rho_R\otimes\operatorname{diag}(w).
\]
所以参考泄漏精确等于
\[
\boxed{
I(R:E)=C_E(\omega_{RE})-C_E(\omega_E),
\qquad C_E(\xi)=D(\xi\Vert\Delta_E\xi).
}
\tag{H36}
\]
重要的是参考敏感相干差，不是浴总相干。环境能识别已知的编码准备结构，与识别码内逻辑信息是不同事情。

第25—32轮已经将实际补信道写为
\[
\mathcal E_n(H)=L(I_B\otimes H)L^\dagger,\qquad
C_n=L^\dagger L>0,\quad \operatorname{Tr}_BC_n=I.
\tag{H37}
\]
对 H=H_+-H_-，已有实际检验损失
\[
\operatorname{Tr}H_+
-\operatorname{Tr}[\mathcal E_n(H)]_+
\ge
\frac{\|(I\otimes\sqrt{H_+})C_n(I\otimes\sqrt{H_-})\|_1^2}
{\operatorname{Tr}H_++\operatorname{Tr}H_-}.
\tag{H38}
\]
这不是抽象协变性，而是同一正负似然切口的真实加权重叠。

第28轮还给实现指定输入 POVM 的实际浴 SDP：
\[
s_D=\max\left\{s:X_j\ge0,\quad
\sum_jX_j\le C_n,\quad\operatorname{Tr}_BX_j=sD_j\right\}.
\tag{H39}
\]
二值投影切口 C_n=[[A,X],[X†,B]] 的明确 pinching 候选满足
\[
s_D\ge1-\|A^{-1/2}XB^{-1/2}\|_\infty.
\tag{H40}
\]
这能检验某个粗处理是否真正能由浴实现。它不证明剩余信道反降级，不替代第34轮全局 Theta，也不保证抽取成功率非指数小。

与第34轮 Pauli 零掩码筛选结合，下一轮应保留的是非零压缩之间的完整线性关系和加权量子结构，而非只放松哪些矩阵元等于零。例如已有
\[
V_n^\dagger\sigma_i^a\sigma_j^bV_n
=\frac{\delta_{ab}}3(2S_{ij}-I),\qquad
\sum_{j\ne i}S_{ij}=\frac{n-4}{2}I.
\tag{H41}
\]
这些关系已包含于实际 Choi 像约束，可以指导解析构造；它们本身不使熵差消失。

## 8. 真实支付账本已经有多个完整接口

### 8.1 小物理支撑相干切割的外部重优化

第27轮：若高效环境仪器真正只作用于 k 个物理噪声位置，规范分支为 F_h、eta_h，局部分支最优值 u_h，则对旧 t 目标
\[
\sum_hq_h[u_h-t_{F_h}(\eta_h)]
+\underbrace{I(R:H)+2I(R:H|B)}_{\mathcal P}
\le a_n-t_K(\rho)+C_k,
\]
\[
C_k\le3k+11\log_2(k+1).
\tag{H42}
\]
同一原始环境实验中的整个相容历史只按实际位置并集及分支概率支付，不乘树深度。

### 8.2 低信息实际 Pauli 记录

第23轮：对真实 Pauli 字 P 的经典记录 H，控制的是 I(P:H)，整个披露树只收费一次。若 I(P:H)=O(log n)，相关共同支付成本为显式
O(sqrt n (log n)^{3/2})。这包括外部分支重优化，不只是记录熵的粗界。

它的条件是记录确为实际 Pauli 字的经典后处理；一般量子切割、小输出维数、少自旋扇区不自动满足。

### 8.3 向当前 Ic 目标迁移时，先换正确价格

对同一匹配的真实环境仪器，
\[
\sum_hq_hI_c(F_h,\eta_h)-I_c(K,\rho)=I(R:H|B).
\tag{H43}
\]
更一般地，T_mu=mu Ic-(mu-1)S 的价格是
\[
\mathcal P_\mu
=(\mu-1)I(R:H)+\mu I(R:H|B).
\tag{H44}
\]
证明是 S(rho)-sum q S(eta_h)=I(R:H)，与(H43)直接线性组合。

因此 Ic 的价格只有 I(R:H|B)，不能继续照搬 t=T2 的系数。旧几何比较构造可供迁移，但仅知道(H42)的 t 不等式，不足以直接宣称同样常数的 Ic 分支最优界。

对同一记忆处理 C→C'D，若 L_X=I(X:D|C')，则
\[
I_c(A|C)-I_c(A|C')=L_E-L_B,\qquad
|L_E-L_B|\le L_A.
\tag{H45}
\]
同一记忆链分别望远镜，无深度因子；不自动覆盖变化信道、变化块长及独立优化器。

### 8.4 为什么这些账本还没闭合主差

它们已经证明某些可实现操作的价格和局部信用共同受控。剩余问题是能否用满足它们条件的操作完成所需的全局 anti 压缩/证书，或在不丢弃负项的账本中得到趋紧上界。

不能把“有有限预算”误写成“足以提取全部需要的相关”。第29—30轮已给出高秩过滤陷阱、稀有分支及净收益抵消：只让原始相关缩小，不保证扣掉局部亏损后的净目标缩小。

## 9. 旧方法障碍必须与上证书族一起保留

### 9.1 双向有效的证书族

第33轮已在实际模型证明：一整类上界 Q2 的证书在靠近 p=1/4 的固定内部区间存在归一化广延间隙。它覆盖相应 canonical EOF/EC、squashed 和确实双向有效的 Rains 类，不覆盖全部一般可降级扩展。不能因为换用“大 SDP”就越过这个障碍。

### 9.2 一般可降级扩展的 private-capacity 检查

已有
\[
U_{\rm deg}(K_n)\ge P(K_n)\ge Q(K_n).
\tag{H46}
\]
尚未证明实际模型存在广延 P-Q 间隙，也未证明不存在。Udeg-c 趋零不是免费的通用定理。

本次由第34轮连续性接口得到一个直接诊断：稳健证书也不能在归一化零残差下无代价逃过 private 障碍。若 actual/comparator 条件如第34轮、gamma=min(2,2sqrt delta)，则
\[
P(K_n)\le S(R|G)_{\tau'}+4\beta_{2^n}(\gamma).
\tag{H47}
\]
证明：对 m 次使用的任意 ensemble，私有信息为 Ic(平均输入)-平均Ic(各分量)。第34轮的每个输入 Ic 连续性界为 2m beta，故私有信息差≤4m beta。比较的 Bob 后处理信道 K' 来自可降级 M'，所以 P(K')≤P(M')=Q(M')=S(R|G)tau'。最后正则化。P(M')=Q(M')也可由可降级 Ic 凹且非负、相干信息可加直接得到。

因此当 delta→0，若 P(K_n)-c_n=Omega(n)，该稳健证书族同样不可能与 c_n 归一化相遇。这个条件性障碍不证明实际模型存在该间隙。

### 9.3 其他必须保留的范围限制

- 完整压缩误差代数为全矩阵代数，不能期待非平凡精确中心解决主体。
- RLD、maximal f 或 Dmax 的精确保留，不是 Umegaki 相对熵充分性；BS 替换可对真正正率输入产生广延失真。
- 全输入最坏 HS 常数及完整精确恢复成功率已有指数最优/上界；继续改善同一个最坏标量不产生缺少的信息支付。
- 终端任意参考随机化已有严格工具；不能由终端混合反推之前的 signed 熵流小。
- 原 K_n 的 diamond 不可降级缺陷有常数正下界；不能要求原信道本身随 n 趋于可降级。
- 同输入的正响应测度/多方向 BKM 正核不比较各尺度独立优化器。固定条件下的收缩也不能用于同时改变条件系统。
- 固定单物理位点乘积扩展限制到 singlet 只改变 O(log n) 容量，不改变其首项 rate 松弛。

## 10. 需要冻结的历史更正与证据等级

1. 截至第19轮 full_review.md 第9节的联合收益符号写反。后续复核的正确式为
\[
\Xi=t_{K\otimes K}(\tau)-t_K(\tau_1)-t_K(\tau_2)
=I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2).
\tag{H48}
\]
恒等信道、纯最大纠缠两块输入给 Xi=-2log d，可直接核查符号。引用旧总回顾时应覆盖其错误显示式。

2. 原 t 目标的常数停止删除已由第18轮32/64改进至第19轮8/16，另有更细实际 bath 信用表达。第32轮带任意旁观信道的 Ic 长度 reduction 仍使用其已证常数32。两个目标和量词不同，不能互换常数。

3. 第34轮的自旋精确分布至少第3轮已存在；第10轮已有尾、完整参考范数和得分截断。新增归属应放在全局 anti 约束与稳健完整容量的接线。

4. 第34轮谱分箱平坦化可由第7轮更强精确分层谱定理替代。不是重新发现 O(log n) 正规形。

5. 历史真正改变原率端点的认证结果仍是 p=1/5 的特定数值：
\[
\frac7{187500000000}<R_\to(1/5)<0.09719.
\tag{H49}
\]
本次只核查其归属和已有证书说明，未重新运行750-qubit区间计算。浮点峰值、方法成本下限、特定K4类上界都不是新的原率端点。

6. K4^tensor k 的域是 A4^tensor k，不是完整 A4k。小块重复结论不能替代完整 singlet converse。

## 11. 从全部历史重新排列下一轮的主线

下一轮不应再证明输入可平坦化、自旋概率可计算、记录成本有限或终端能混合。更合适的是：

1. 固定当前完整容量证书和相干信息目标，使用(H19)/(H23)统一下值输入代表类。若 exact-KL 结构无实际帮助，只保留较轻的(H19)，不为正规形本身继续细化。
2. 用同一个实际加权 Gram/Choi 像设计浴压缩。完整非零算子关系、参考敏感相干差和(H38)—(H40)提供可检查的物理依据。
3. 对候选的全局反降级性给真正 Theta 或鲁棒证据；不把每自旋扇区分别 anti、不把局部测量实现当作反降级。
4. 若构造由小支持/低信息真实记录组成，使用已有共同支付和同实验树账本。若它是全局量子处理，明确指出旧支付定理还缺的适用桥梁。
5. 以实际保留的参考相关(H14)或认证上、下值差验收。必要时先证明该候选族确有广延障碍，及时换族。
6. 只在构造或新不等式给出误差后讨论尾部形式；不猜 n 的幂次，不扩大低维包络来代替一般比较。

当前最集中的未解机制仍为：
\[
\boxed{
\text{真实加权环境像与一个全局对称扩展，能否保留足够 pi-参考相关，}
\quad
\frac{\widehat U_n-I_c(K_n,\omega_n)}n\to0
\text{ 且具有有效模数？}
}
\tag{H50}
\]
它是精确的待证目标，不是本次发现的新定理。回顾发现的是可立即重用的更强正规形、应澄清的优化分离，以及真正必须保留的物理约束。

## 12. 主要来源与定位

- 第1—19轮完整回顾及原始证明包：Tight_Rate_Research_Retrospective_20261021.zip，[Tight_Rate_Research_Retrospective_20261021.zip](https://chatgpt.com/library?file_id=libfile_13331fb948248191a59c54355b2e52c9&account_id=personal)。
- 第7轮：sources/round07/normal_form/EXACT_LAYERED_NORMAL_FORM.md，式5—14b；root/LEAKAGE_COHERENCE_AND_CV_BRIDGE.md。
- 第10轮：sources/round10/geometry/PROOFS.md，§2—4的anticlique与熵分割、§6的继承自旋规律和截断；其中明确指回第3轮。
- 第15轮：root/NEAROPTIMAL_RESPONSE_WINDOW.md，W6—W20。
- 第19轮：physical/PROOFS.md、renewal/PROOFS.md；停止删除、实际 bath 信用。
- Gn_Mechanism_Research_Review_20261023.md，[Gn_Mechanism_Research_Review_20261023.md](https://chatgpt.com/library?file_id=libfile_6fe6b71891bc8191a652d47096377b1a&account_id=personal)；完整参考、价格曲率、有限检验带及历史符号更正。
- 第25轮报告，[Tight_Rate_Round25_20261023.md](https://chatgpt.com/library?file_id=libfile_1b93427f1c8481919033d91c582f4e29&account_id=personal)；附录C实际测试损失及模相干差。
- 第27轮报告，[Tight_Rate_Round27_20261023.md](https://chatgpt.com/library?file_id=libfile_ff16348faa5081919dc7e92180672ed7&account_id=personal)；式27.28—27.34共同支付与支撑并集。
- 第28轮报告，[Tight_Rate_Round28_20261024.md](https://chatgpt.com/library?file_id=libfile_d22d9a8655ac8191adce2655f49bf356&account_id=personal)；式28.20—28.27实际浴测量实现。
- 第29轮报告，[Tight_Rate_Round29_20261024.md](https://chatgpt.com/library?file_id=libfile_535d5aa1a61881918ce514551b1b3251&account_id=personal)；保留转换松弛的真实证书账本。
- 第30轮报告，[Tight_Rate_Round30_20261025.md](https://chatgpt.com/library?file_id=libfile_c66b1f48fbd881918b6c928793b78153&account_id=personal)；Ic/t两种正则化、CP响应、净收益抵消。
- 第31轮报告包含于第34轮证明包的 prerequisites/Round33/prerequisites/Round31/；长度转换及有限噪声价格。
- 第32轮报告，[Tight_Rate_Round32_20261025.md](https://chatgpt.com/library?file_id=libfile_cf1a617dc708819186102b3fb165ec6a&account_id=personal)；任意旁观信道融合和完整容量转移。
- 第33轮报告，[Tight_Rate_Round33_20261025.md](https://chatgpt.com/library?file_id=libfile_c974c0cc99fc8191afd27798a021b664&account_id=personal)；式6.6的z-alpha差、式7.3价格分解及证书族障碍。
- 第34轮报告，[Tight_Rate_Round34_20261025.md](https://chatgpt.com/library?file_id=libfile_2f5d8f61df3c8191b46a422d5b4658c4&account_id=personal)；证明包 [Tight_Rate_Round34_20261025.zip](https://chatgpt.com/library?file_id=libfile_204f7d02b8108191b8d2b0d1bf686043&account_id=personal)；真实浴反降级、线性锚证书、鲁棒全容量及整合式34.59。
- Cheuk Ting Li, Discrete Layered Entropy, Conditional Compression and a Tighter Strong Functional Representation Lemma，[2501.13736v3](https://arxiv.org/html/2501.13736v3)：本次回查定义和性质，经典分层熵不归属为项目原创。
- Knill–Laflamme–Viola, Theory of Quantum Error Correction for General Noise，[quant-ph/9908066](https://arxiv.org/pdf/quant-ph/9908066)：量子纠错存在/标量压缩来源，第10轮有自包含重构。这里不把已知存在定理当作新的容量突破。

本次直接推论(H19)、(H23)、(H43)—(H47)均在正文给出推导；它们不含低阶数值扫描，也不宣称文献优先权。最终 tight 率和有效共同价格仍开放。

