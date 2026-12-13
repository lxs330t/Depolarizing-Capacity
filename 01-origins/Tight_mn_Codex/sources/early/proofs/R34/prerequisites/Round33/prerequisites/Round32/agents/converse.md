# D：任意量子旁观下的融合，有限块 converse 的合法转移与文献适用边界

日期：2026-10-25。全部熵和相对熵用 log₂。本报告的主要正面交付是：在 A 路已证明、E 路核查的任意实际旁观融合定理上，严格推出完整 singlet 率与有限块信道容量的有效近似，并把任何合法有限块全容量上证书接到最终操作率。它不是最终 tight converse；已有上界族的松弛是否消失仍未知。

没有低块长扫描、数值包络、特殊码枚举或尾幂猜测。不声称文献优先权。引用的已有结论与本轮推导分别说明。

内部审核状态：E 已独立核查 D9–D14 的递归、容量极限和全部系数；D18–D21 的实际 Pauli／twirl 字典；D22 显示优化域的维数松弛；D23 的相对熵补偿计算，均通过。尚无外部同行评审或形式化验证。

## D1. 对象与必须区分的三个量

固定 0<p<1/4。完整 singlet 输入 A_n=Inv_SU(2)((C²)^⊗n)，n 为偶数，d_n=dim A_n；实际信道 K_n=N_p^⊗n Ad_Vn。记

\[
c_n=\max_\rho I_c(K_n,\rho),\qquad
q_n:=Q(K_n),\qquad
a_n=\max_\rho[2I_c(K_n,\rho)-S(\rho)].
\tag{D1}
\]

q_n 是把一个 K_n 当成一个大字母信道后，允许任意多次使用的完整量子容量；不是单次 c_n。沿用先前操作归约，原目标率 R 满足 R=lim a_n/n=Q(N_p)。因为 a_n≤c_n≤nR，夹逼给 c_n/n→R。这里仅继承此等价，没有从原始噪声 EPR 资源任务再重证。

产品 singlet 空间 A_n^⊗k⊂A_kn，真实噪声限制为 K_n^⊗k，故

\[
\frac{q_n}{n}\le R.
\tag{D2}
\]

证明：max Ic(K_n^⊗k)/kn≤c_kn/(kn)，令 k→∞，右侧→R，左侧→q_n/n。

反过来，单独给出 q_n 的上界，除以 n 后通常不能上界 R。无噪声边界 p=0 已有 q_n=log d_n<nR=n。这个例子用于检查量词，不作为固定 p>0 的反例。下文的融合罚项正是使转移合法所需的补充。

## D2. 本轮 A/E 的任意旁观融合输入

对任意有限维实际旁观信道 L:S→B_S，令

\[
C_m(L)=\max_{\rho\in\mathcal S(A_m\otimes S)}I_c(K_m\otimes L,\rho),
\]
\[
C_{m,m}(L)=\max_{\rho\in\mathcal S(A_m\otimes A_m\otimes S)}I_c(K_m\otimes K_m\otimes L,\rho).
\tag{D3}
\]

本轮 A 路证明并经 E 核查的融合定理是

\[
\boxed{C_{2m}(L)\le C_{m,m}(L)+F_m,}
\tag{D4}
\]

其中 m≥2 为偶数，F_m 与 L 的维数、输入态及所有参考无关，可取

\[
F_m=64\sqrt{\frac{3m^2}{4(2m-1)}}
+2\log_2 r_m+\log_2(m/2+1)+2\log_2(m+1),
\]
\[
r_m=\sum_{j=0}^{m/2}(2j+1)^2\le(m+1)^3.
\tag{D5}
\]

所以

\[
\boxed{F_m\le32\sqrt2\sqrt m+9\log_2(m+1).}
\tag{D6}
\]

常数检查：64sqrt[3m²/(4(2m−1))]=32sqrt3 m/sqrt(2m−1)≤32sqrt2 sqrt m 对 m≥2 成立。三项对数总计≤9log(m+1)。有限 collective SU(2) twirl 的 Choi 向量所在空间维数 r_m，Carathéodory 给至多 r_m² 个实际旋转，其标签熵≤2log r_m。

融合证明的要点是保留全部自旋 j 分支并按其平均支付，而非截断后作可能改变巨大旁观态的后选择。选择物理置换使 E j(j+1)≤3m²/[4(2m−1)]，故 E j≤该均方根；每支 carrier 完成与长度 reduction 成本线性于 j，再加有限标签熵。全过程的最终比较态合法，旁观信道完整保留。详证在 agents/fusion.md；这里将其作为本轮已核查的输入，不把下面的跨尺度定理伪装成再次证明融合。

需要特别区分：只有标量 c_2m≤c_mm+F_m 不足以支持下一节递归，因为后续替换发生在已有其他实际信道旁边。式 (D4) 的任意旁观量词不可省略。

## D3. 正面定理：完整率与有限块信道容量的显式融合近似

定义可计算融合尾

\[
E_F(n):=\sum_{j\ge0}\frac{F_{2^jn}}{2^{j+1}n}.
\tag{D7}
\]

由 (D6)，几何求和给

\[
\boxed{E_F(n)\le
\frac{32(1+\sqrt2)}{\sqrt n}
+\frac{9[\log_2(n+1)+1]}n.}
\tag{D8}
\]

证明 sqrt 项为

\[
\sum_{j\ge0}\frac{32\sqrt2\sqrt{2^jn}}{2^{j+1}n}
=\frac{32\sqrt2}{2\sqrt n}\frac1{1-2^{-1/2}}
=\frac{32(1+\sqrt2)}{\sqrt n}.
\]

对数项用 log(2^j n+1)≤j+log(n+1)，以及 sum 2^(−j−1)=sum j2^(−j−1)=1。

**定理 D1。** 对实际模型中任意偶数 n≥2，

\[
\boxed{0\le R-\frac{Q(K_n)}n\le E_F(n).}
\tag{D9}
\]

**证明。** 令

\[
d_k:=\max_\rho I_c(K_n^{\otimes2^k},\rho).
\]

从一个长度 2^k n 的完整 singlet 信道开始，第一次使用 (D4) 把它替换为两个长度 2^(k−1)n 的信道，付 F_(2^(k−1)n)。第二层分别替换两个因子，每次另一因子及此前拆出的全部因子都纳入 L，付两份 F_(2^(k−2)n)。如此继续，得到有限、无极限交换的式子

\[
\boxed{c_{2^kn}\le d_k+
\sum_{j=0}^{k-1}2^{k-1-j}F_{2^jn}.}
\tag{D10}
\]

任意旁观统一性保证每次替换的代价不随剩余信道或完整参考增长。除以 2^k n，得

\[
\frac{c_{2^kn}}{2^kn}
\le\frac{d_k}{2^kn}
+\sum_{j=0}^{k-1}\frac{F_{2^jn}}{2^{j+1}n}.
\tag{D11}
\]

左侧→R。相干信息的超可加性和标准容量正则化给 d_k/2^k→Q(K_n)。正项融合级数由 (D8) 收敛，故 k→∞ 得上界。下界已由 (D2) 证明。证毕。

这使“有限块信道容量”成为对原率的一种有效物理粗粒化；但是 q_n 本身仍是 regularized capacity，不是已经求出的有限矩阵最优值。

## D4. 正面定理：任何真正有限块 converse 都可合法转移

**定理 D2。** 若一个明确、可认证计算的量 U_n 满足

\[
U_n\ge Q(K_n),
\tag{D12}
\]

则

\[
\boxed{R\le\frac{U_n}n+E_F(n).}
\tag{D13}
\]

这是 (D9) 的直接推论。重要的是 (D12) 必须上界完整多次容量，不能只是单次相干信息 c_n 的上界。

结合 Round31 已证统一得分转换：任意偶数 N≥n，

\[
R-\frac{a_N}N\le
\left(R-\frac{c_n}n\right)
+\frac{15}{\sqrt{\lfloor N/n\rfloor}}+\frac{n+1}N,
\]

得到真正的有限证书形式

\[
\boxed{0\le R-\frac{a_N}N\le
\frac{U_n-c_n}n+E_F(n)
+\frac{15}{\sqrt{\lfloor N/n\rfloor}}+\frac{n+1}N.}
\tag{D14}
\]

若只有认证下值 L_n≤c_n，可把 U_n−c_n 换为 U_n−L_n。所有项都是明确有限证书或显式长度误差，未知容量没有被隐藏进势函数。

因此，一个足以闭合目标的新增性质是某一合法上界族满足

\[
\frac{U_n-c_n}n\longrightarrow0
\quad\text{并有有效控制。}
\tag{D15}
\]

已知 Rains、flagged extension 或其他 SDP 上界若用于 (D12)，能给合法上界；但本报告没有证明任意此类上界的 (D15)。不同资源松弛可能保留不可消除的广延方法间隙。

可把已有物理全局上界 U_phys≥R 与多组证书合并为

\[
\mathcal U_M=\min\left\{U_{\rm phys},
\min_{\substack{2\le n\le M\\n\ \mathrm{even}}}
\left[\frac{U_n}n+\overline E_F(n)\right]\right\},
\tag{D16}
\]

其中 overline E_F 是 (D8)。这是单调不增的合法全局上证书族。但单调性不证明它收敛到 R；还需 (D15) 或其他支付机制。

## D5. 同一实际加权误差的固定参考字典

本节是直接代数整理，不声称此前所有轮次未出现过等价形式。物理输入 hatrho=V_n rho V_n†，实际 Pauli 权重

\[
w_P=(1-p)^{n-|P|}(p/3)^{|P|},\quad
\eta_{PQ}=\sqrt{w_Pw_Q}\operatorname{Tr}(P\widehat\rho Q^\dagger).
\tag{D17}
\]

所有输入的实际浴对角元都精确为 w_P。令 w=diag(w_P)，pi_B=I/2^n、beta=N_p^⊗n(hatrho)，则

\[
D(\eta\Vert w)=nh_4(p)-S(\eta),\qquad
D(\beta\Vert\pi_B)=n-S(\beta).
\]

所以

\[
\boxed{I_c(K_n,\rho)=n[1-h_4(p)]
+D(\eta\Vert w)-D(\beta\Vert\pi_B).}
\tag{D18}
\]

两个参考均为实际独立噪声的固定产品参考。w 是完整物理补信道在物理最大混合态上的输出，不要求它属于 restricted singlet 输入像；它只作为相对熵比较态，不提供额外可用资源。

完整物理通道的数据处理给两项分别≤D(hatrho||pi_physical)=n−S(rho)。对 singlet pi_n，记 e_n=n−log d_n=O(log n)，从而

\[
\boxed{|I_c(K_n,\pi_n)-n[1-h_4(p)]|\le e_n.}
\tag{D19}
\]

一般输入真正的超越 hashing 基线优势由同一实际加权 Gram 态的 DE−DB 控制；分别使用两个 DPI 不能控制这个差。联合相对熵相对于产品参考的展开恰给 I(E1:E2)−I(B1:B2)，所以 (D18) 与共同合同的 gamma 完全一致。

## D6. 置换对称文献不能免费消去优化器

实际 Schur–Weyl 分解在总 spin0 上给不可约 Specht 模 A_n≅M_(n/2,n/2)。因此任意合法 rho 的完整物理置换 twirl 是 pi_n；只有 pi_n 是该空间上全置换不变态。

对置换轨道 ensemble {rho_g}，实际物理噪声和完整浴均协变，故各分支 Bob、浴熵不变。其平均输入 pi_n，于是

\[
\boxed{I_c(K_n,\rho)-I_c(K_n,\pi_n)
=\chi_E(\{\rho_g\})-\chi_B(\{\rho_g\}).}
\tag{D20}
\]

输入 Holevo 是 log d_n−S(rho)，所以仅用 DPI 可得

\[
I_c(K_n,\rho)\le I_c(K_n,\pi_n)+\log d_n-S(\rho).
\]

另有 Ic≤S(rho)。对 S(rho) 最大化这两个上界的最小值，只得到

\[
\boxed{c_n\le\frac{\log d_n+I_c(K_n,\pi_n)}2.}
\tag{D21}
\]

这是标准半 entanglement-assisted 型界，不是趋紧的新 converse。

Khanian–Leung–Smith, *From Permutation Symmetry to Communication Bounds and Additivity*, arXiv:2610.02176v1，§II、Corollary3 的优化明确限制为输入密度矩阵在每个排列下不变，给该类的 per-use bound Q1+O(log n/sqrt n)。它不能由物理通道 covariance 自动推广到所有合法 singlet 输入；缺少的正是 (D20) 的环境相对 Bob 优势。该文 §IV 对其他 concave functional 可以选 invariant optimizer 的论证，不能直接替换非凹 Ic。

## D7. 扩大 conditioning 的完全有界加性可能引入广延松弛

Kochanowski, arXiv:2610.04023v1 §4.3 Eq390 的 CB coherent information 在 von Neumann 极限写为

\[
\sup_{E,\rho_{EQR}}[-S(R\mid EP)]_{(\mathrm{id}_E\otimes\Phi\otimes\mathrm{id}_R)(\rho)},
\qquad R\simeq Q.
\tag{D22}
\]

按该显示定义的无约束优化域，这个量等于 log dim Q：上界是 −S(R|EP)≤S(R)≤log dimR；下界选择 ER 最大纠缠、Q 任意独立态，通道甚至可以完全忽略。因而其加性不等于普通 coherent information 加性。对完全擦除信道，普通 c=0，而 (D22)=log dimQ，方法间隙已经广延。

这里不是否定该文其他 multi-index norm 或 conditional entropy 定理；只说明把同一条件系统加到所有项时，优化域会发生本质变化。约束边缘／参考的保留不能省略。

Zhu–Mao–Fang–Wang, arXiv:2509.15106v1 §4.5 的 amortization collapse 同样不能直接当作顺序容量 converse。其对象是 unstabilized divergence 的不同输入补偿。一个直接证明为：

\[
\begin{aligned}
&D((\mathrm{id}_R\otimes K)\rho\Vert I_R\otimes K\sigma_A)-D(\rho\Vert\sigma)\\
&=-S(R|B)_{K\rho}
+D(K\rho_A\Vert K\sigma_A)-D(\rho\Vert\sigma)\\
&\le-S(R|B)_{K\rho}\le c(K).
\end{aligned}
\tag{D23}
\]

第一个上界由连续两次 DPI；最后的最大值可取纯输入，因为负条件熵凸，参考维数为输入维数。rho=sigma 取相干信息最优纯化达到。这里减的是完整输入相对熵，不是携带过去 Bob 量子记忆时的输入 coherent information；无法据此推 Γ=0。

## D8. 有效性与本轮精确状态

在继承的 R 归约成立下，c_n/n→R。但 scalar positive limits、有限可计算性和单坐标 convexity不提供 (D15)。本轮明确闭合的是融合尾 (D8) 及有限块全容量上界的转移 (D13)–(D14)。

若继续 Gamma 路线，

\[
R-c_n/n=\sum_{j\ge0}\frac{f_c(2^jn)+\Gamma_{2^jn}}{2^{j+1}n}.
\tag{D24}
\]

f_c≤F 的尾已有显式控制；Gamma 的有效尾仍未控制。无穷符号积分与尺度求和不能未经绝对控制交换。写一个未知的未来 tail 作为势函数，或者把所有 anchor 最优化改名为上证书，不解决这一问题。

下一条实质新定理可研究同一实际加权误差使 (D18) 的 DE−DB 或 root/C 的完整 anchor 支付项满足有效多方向比较。若成功建立某一上证书族的 (D15)，D14 和 Round31 长度转换就直接闭合原操作率。当前没有这条定理，也没有新增原率认证数值。

## D9. 一手文献读取范围

- Khanian–Leung–Smith, [2610.02176v1](https://arxiv.org/html/2610.02176v1)：读取 §I–II 及 Lemma1、Theorem2、Corollary3 证明，§IV.2 invariant-optimizer 条件，以及 §V。严格保留 permutation-invariant 输入限制，未据此宣称任意代码可对称化。
- Kochanowski, [2610.04023v1](https://arxiv.org/html/2610.04023v1)：读取 §4.2 的定义／duality和 §4.3 Eq387–392 及 Theorem4.3；只用其显示 CB 优化域作范围分析，没有复证全部 quasi-/anti-norm 理论。
- Fawzi–Kochanowski–Rouzé–Van Himbeeck, [2502.01611v3](https://arxiv.org/html/2502.01611v3)：读取引言、§1.1 范数/条件熵对应的陈述以及约束输入范围。其特殊 stabilizing conditional entropy不等于本普通 c。
- Zhu–Mao–Fang–Wang, [2509.15106v1](https://arxiv.org/html/2509.15106v1)：读取摘要、§3 上界方法范围与 §4.5 定义／relative-entropy 字典。D23 在正文自证，未借其数值最优值作认证。
- 搜索同时覆盖 max-Rains amortization、flagged extensions、low-noise approximate degradability 和 operator relative entropy。只搜索到摘要或未逐项读取 theorem 的结果没有被用于正文新定理。特别不把已知近似可降解的固定 p 误差当作块长消失误差。

所有本轮主要证明为一般 n 解析；内部多 agent 审核不替代外部同行评审或形式化证明。最终 tight bound 与 Gamma 尾部仍开放。
