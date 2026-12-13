# Round18 独立最终审查

审查者D逐项展开了关键公式、参考系统、真实互补、合法输入域、概率归一化、优化与极限顺序。下面的“通过”表示在原文声明的前提与范围内证明通过；同源模型的一致意见本身不作证据。最终有效增益尾、有效buffer余项与tight rate仍未证明。

## 1. 最终通过范围

| 文件/分支 | 独立核查范围 | 结论与限制 |
|---|---|---|
| A：输入与最优性 | A18.1–46 | 高效仪器平坦正规形、有限近最优曲率、Gaussian block lift、有限弱相关局部信用均通过；弱相对相关仍为额外条件 |
| B：完整环境与响应 | B18.1–64 | 态相对Petz、带权spin修复、有限共享模时间、BS障碍、弱相关接口、完整环境pinching、真实互补CMI对偶、精确ROC响应均通过；不得省略内部相关预算 |
| C：归约与整体桥梁 | C18.1–67 | thinning、完整融合、条件多尺度桥、固定retention、物理输入到singlet、常数成本长度降二均通过；联合量子优化仍保留 |
| 主控：误差运输 | T18.1–20 | 耦合随机酉、任意量子条件、固定Pauli重量、完整flag罚项均通过 |
| 主控：计数高斯化 | G18.1–16 | 正态Stein常数、正概率clip/round、量子记忆信息误差、两块优化及dyadic求和全部通过 |
| 主控：纯态平台 | P18.1–4及实际退极化应用 | 非严格纯态局部最大平台通过；不是孤立严格最大点，亦非容量界 |
| 主控：平坦输入基础 | F18.1–4 | 平坦输入相对熵恒等式、外部flat记忆障碍与参数证书通过；不是内部近最优反例 |
| 主控：整体有限规约 | I18.1–24及附加响应公式 | 有效几何/域/Gaussian误差、精确未知收益尾接口、信用与量词通过；已核对cut平均与维数条件 |
| 中文结论概览 | 主要公式与结论范围 | 主定理与开放状态一致；ROC宽度推论应与已有连续性比较后定位 |

以下给出新增部分的独立推导，便于核查。

## 2. Gaussian计数reduction：常数与量词

采用Ross原文Lemma2.5(2)的一维Stein解导数界。若独立中心化X_i满足Σv_i=1、v_i=E X_i²，W=ΣX_i、W_i=W−X_i，则
\[
\mathbb E[Wf(W)]=\sum_i v_i\mathbb E f'(W_i)+R,
\quad |R|\le\tfrac12\|f''\|_\infty\sum_i\mathbb E|X_i|^3.
\]
同时
\[
\begin{aligned}
\left|\mathbb E f'(W)-\sum_i v_i\mathbb E f'(W_i)\right|
&\le\|f''\|_\infty\sum_i v_i\mathbb E|X_i|\\
&\le\|f''\|_\infty\sum_i\mathbb E|X_i|^3.
\end{aligned}
\]
最后一步使用E|X|≤√E X²及(E X²)^(3/2)≤E|X|³。对1-Lipschitz测试h，||f_h''||∞≤2，因此
\[
W_1(W,Z)\le3\sum_i\mathbb E|X_i|^3.
\]
对K~Bin(N,p)重新乘标准差，
\[
W_1(K,Np+\sqrt{Np(1-p)}Z)
\le3[p^2+(1-p)^2]\le3.
\]
clip到[0,N]是1-Lipschitz并保持K；最近整数round另付至多1/2，故W1(K,G)≤7/2。端点和内部概率均为正态CDF差，严格定义一个正概率CPTP混合，而非带符号近似。

对同一兼容输入ρ_CYA，f_k=I(Y:B_k|C)由实际单Pauli壳层耦合满足Lip(f)≤log₂(3N)。任意count law μ的真实输出为
\[
I(Y:B_\mu|C)=\mathbb E_\mu f_k-c_\mu,
\quad c_\mu=I(Y:K|BC)\in[0,H(\mu)].
\]
K与CY独立，故没有额外I(Y:K|C)项。两个c均非负，其差只需支付最大熵上界。于是
\[
|I(Y:B_p|C)-I(Y:B_G|C)|
\le\tfrac72\log_2(3N)+\log_2(N+1).
\]
完整纯化的t=2I(R:B)−3S(R)乘2；条件t是两个兼容Bob MI之差，乘4。壳层内部的完整量子态、简并、全部输入秩及参考均保留。

对两块联合优化，依次替换每块，以另一个Bob作为量子条件；未替换块的R:C相关不变。故单块误差Z_n时，b误差≤2Z_n、G误差≤4Z_n。没有把full A_(2n)误写成A_n⊗A_n。

G18.15的显式dyadic常数也正确：
\[
Z_{2^jn}\le7\log_2(3n)+2\log_2(n+1)+9j,
\quad \sum_{j\ge0}2^{-j}=\sum_{j\ge0}j2^{-j}=2.
\]
所以Σ_j Z_(2^jn)/(2^jn)≤[14log₂(3n)+4log₂(n+1)+18]/n。此处可求和的只是已知近似误差，不是尚未知的增益。

## 3. A的Gaussian矩阵提升与非线性局部信用

设ω=I_U/m⊗τ，±H≤ω，C=m(I⊗τ^−1/2)H(I⊗τ^−1/2)，则||C||≤1。对对角块、非对角实虚块取系数√m、√(2m)，得到Hermitian无迹方向X_i。相对方差恰为
\[
\sum_i(\tau^{-1/2}X_i\tau^{-1/2})^2
=\frac1m\operatorname{Tr}_U C^2\preceq I.
\]
这里2[(ReZ)²+(ImZ)²]=ZZ†+Z†Z，对非交换块也成立。平坦乘积参考的三个BKM二次型按Gaussian二阶平均精确恢复；没有额外m误差因子。

Tropp tail选L²=2ln(2d/η)后，
\[
\mathbb E[\|Z\|^2\mathbf1_{\{\|Z\|>L\}}]
\le\eta(L^2+2).
\]
坏事件曲率≤3g_τ(X)≤3||Z||²，故尾系数3正确。good事件使用A18.30的有限近最优曲率；其δ项的平均可按概率≤1上界，Bob metric项为非负，可将good平均扩大为全平均。

有限相关积分中
\[
j(\kappa)=\kappa+(1-\kappa)\ln(1-\kappa)
=\kappa^2\int_0^1\frac{1-v}{1-\kappa v}\,dv.
\]
选择h²=4jL²≤1/4，局部重优化亏损项恰支付δ/2，留下−δ/2。其余64j²L²/(9ln2)、3jη(L²+2)/ln2、2κ³/[3ln2(1−κ²)]均逐项通过。

分析性局部ensemble由每个good Gaussian方向的τ±(h/L)X成对产生，bad方向使用τ；严格保持原局部输入重心，不声称来自原内部记忆的可测posterior。弱相关sandwich及其高权重仍未从实际Kn近最大条件推出。

## 4. B的完整环境pinching修复

按Pauli总重量pinch，固定任意共同量子参考J有精确直和
\[
\widehat E_{p,J}=\bigoplus_k w_p(k)\,\xi_{JE}^{[k]},
\]
条件态ξ与p无关，k独立于J。对任意J，pinching熵增g_J属于[0,H(w)]：随机酉平均给下界；相干复制k后环境熵H(w)，Araki–Lieb给上界。

故任意量子CMI损失g_CY−g_C属于[0,H(w)]，下界来自DPI。把k复制给Bob后的真实全部互补恰为上述pinched环境；原Bob不变时它不是自由的环境坐标替换。完整纯化下
\[
\ell_p-\sum_kw_k\ell_k=I(R:k|B),\qquad
t_p=\sum_kw_kt_k-2I(R:k|B).
\]
跨p,q的相对熵由直和链式法则严格等于D(w_p||w_q)=N d_Bern(p||q)。因此D分支发现的规范环境支撑旋转可以在O(logN)带权信息误差内修复；原环境的trace距离没有因此变小。

条件债务的有号误差[0,4H(w)]通过。条件t的两个熵增分别属于[0,H(w)]，故误差2b−2H(w)+2c属于[−2H(w),2H(w)]，不能一概套用完整纯化的单边号。

最后B18.57–59与G18.13a/b还有一个不用环境对齐的强化。固定CYWA纯，则任何真实完整Stinespring输出CYWBE纯，故
\[
I(Y:E|C)=S(Y|C)+S(Y|WB)
=S(Y|C)+S(Y|W)-I(Y:B|W).
\]
前两项由共同输入固定，因此Gaussian Bob CMI运输界以同一常数直接控制真实完整环境CMI。这里比较的是各自环境的信息数值；不声称原环境跨p相对熵有限。

### 同一输入的有限响应宽度

B18.60–64还由同一个非负壳层剖面证明了精确二项ROC限制。设S=S(τ)>0，f_k=ell_k/(2S)∈[0,1]，则E_p f=(ell_p−θ_p)/(2S)≤ell_p/(2S)。最大化E_q f的有限线性规划，因二项似然比随k递增，最优测试为一个高重量尾部加单阈值随机化。该逐项符号证明及α=0、1端点均正确。

Cauchy–Schwarz给完整参考的显式响应上界
\[
\ell_q\le\sqrt{2S\ell_p
\left(1+\frac{(q-p)^2}{p(1-p)}\right)^N}+H(\mathrm{Bin}(N,q)),
\]
还可与2S的平凡界取小。若输入族满足已给定的ell_p=o(N)、p位于紧区间，则任何固定c下q=p+c/√N仍有ell_q=o(N)；泄漏达到正线性比例需要√N(q−p)→∞。这只传递已给定的实际泄漏值，不提供该值的有效收敛模；固定正常数噪声间隔时可退化为平凡界。

这个√N推论不是当前最强的连续性结论。令λ_p=1−4p/3、η=(q−p)/λ_p，则N_q=N_η∘N_p。IID Pauli位移D的熵为Nh4(η)，实际Bob运输与纯化对偶给
\[
0\le\ell_q-\ell_p\le N h_4(\eta).
\]
因此紧区间中任何q_N−p→0都保持给定的ell_p=o(N)。ROC公式的额外用途在其对**实际ell_p数值**（尤其指数小泄漏）的显式统计依赖；不能单凭√N推论宣称突破了既有响应连续性瓶颈。

## 5. C的相邻物理长度定理与融合移位消除

设n≥4为偶数，U_ij是swap，P_ij=(I−U_ij)/2。总singlet代数给
\[
\sum_{i<j}P_{ij}=c_nI,\qquad c_n=n(n+2)/8.
\]
Kraus P_ij/√c_n组成TP仪器。设M=binom(n,2)，直接展开非选择映射：
\[
\mathcal E_n(X)=\frac3{n+2}X+
\frac2{n(n+2)}\sum_{i<j}U_{ij}XU_{ij}^*.
\]
系数非负且总和为1。实际iid噪声与所有swap协变，每个随机酉分支的固定参考J_R相同。忘掉M+1种随机酉标签，损失为2I(R:label|B)≤2log₂(M+1)。揭示原投影仪器标签只提高J_R，且
\[
J_R(\mathrm{flag})=\sum_zp_zJ_{R,z}-I(R:z)
\le\sum_zp_zJ_{R,z}.
\]
每个pair投影分支精确分离一个纯singletpair，其余属于合法A_(n−2)扩张。pair噪声输出与其余独立；固定参考凸性给分支J_R≤a_(n−2)。所以
\[
0\le a_n-a_{n-2}\le2\log_2[\binom n2+1],
\quad0\le b_n-b_{n-2}\le4\log_2[\binom n2+1].
\]
两块版保留跨块纠缠，两个记录熵相加即可。与完整融合结合，对偶数n消除子长度移位：
\[
\begin{aligned}
a_{2n}\le{}&2a_n+\mathcal G_n
+2\log_2\binom{n+3}3+2n\beta\\
&+4J\log_2[\binom{n+2J}2+1].
\end{aligned}
\]
J=O(√(nlogn))时，已知归一化误差O(log^(3/2)n/√n)，可沿dyadic求和。尚未控制G_n。一般偶数父长度的原shifted版仍可用于奇数半块；这里没有把半整数J误作可迭代降二次数。

C18.30–42的精确信用分解、实际丢弃子系统泄漏DPI、两块thinning的平均因子化核、固定retention count law、非半群校准与任意物理输入到singlet的有限比较也通过。

完整融合中γ_(n,j)=m_(n,j)²/d_(2n)是**随机置换/半cut平均**后的输入无关权重，固定cut的权重可依赖输入。正确步骤是从最大点平均尾概率后，选一个尾概率≤β的单一物理置换；实际iid协变保持得分，再对该选定态twirl。不能把平均权重误说成每个固定cut的精确权重。

### 更强的常数删除界

C随后给出的常数删除论证也独立通过。取完整singlet最大输入，保留同一参考R，直接丢掉任一物理pair的Bob输出C。因为dimC=4，
\[
J_R(B_{rest}C)-J_R(B_{rest})
=2I(R:C|B_{rest})\le8.
\]
输入剩余n−2 spins只含j=0,1。揭示j旗标的信用非正；j=0分支≤a_(n−2)，j=1通过实际有噪声的两spin完成后≤a_n。因此对该pair的输入singlet概率p0，
\[
a_n\le p_0a_{n-2}+(1-p_0)a_n+8.
\]
平均全部pair，sumP=c_nI给平均p0=(n+2)/[4(n−1)]>0，故
\[
0\le a_n-a_{n-2}\le\frac{32(n-1)}{n+2}\le32.
\]
任意异长度第二块保留全部相关，给相同单块删除界；依次删除两块得到0≤b_n−b_(n−2)≤64(n−1)/(n+2)≤64。于是原融合的已知长度移位成本可由64J替代上面较弱的4Jlog计数成本，归一化误差改进为O(√(logn/n))。

这种自洽消元使用p0的严格物理平均下界，既不需要局部边缘近最优，也不使用未知Q。它仍未限制联合优化增益G。

最终C18.63–66的统一常数也通过：J≤2√(nA)、A=log₂(n+1)≤n给hatD_n/(2n)≤72√(A/n)；同偶数长度unrestricted/singlet得分差≤80√(nA)。令ρ=2^−1/2，已知dyadic成本可取
\[
\widehat E_{del}(N)=72\sqrt{\frac{A}{N}}
\left[\frac1{1-\rho}+\frac{\rho}{2A(1-\rho)^2}\right],
\quad A=\log_2(N+1).
\]
该常数较松，有限数值优化仍可取与旧shifted成本的较小值。

### 精确dyadic核算

实际输入包含A_m⊗A_m⊂A_(2m)，所以f_m=a_(2m)−b_m≥0。令N偶数、m_j=2^jN，继承的极限给精确式
\[
R-\frac{a_N}{N}
=\sum_{j\ge0}\frac{\mathcal G_{m_j}+f_{m_j}}{2m_j}.
\]
所以实际G级数的定性可求和性已经成立；缺的是有效可计算尾。不能把“尚无有效尾”写成“实际级数可能发散”。若显式删除/融合上界f_m≤D_m有已知总成本E_del(N)，且Gaussian增益满足|G_m−G_m^G|≤4Z_m，那么
\[
\left|R-\frac{a_N}{N}
-\sum_{j\ge0}\frac{\mathcal G^G_{m_j}}{2m_j}\right|
\le E_{del}(N)
+\frac{28\log_2(3N)+8\log_2(N+1)+36}{N}.
\]
该式仍以未知Gaussian增益级数为主项，不是已经得到容量区间。C的抽象慢收敛序列障碍也正确，且它只反驳由这些有限接口推断统一有效尾的逻辑，不是实际退极化反例。

## 6. D的实际近最优Petz障碍：最终加强版

D18.4使用精确联合最大点Ω的**特征基**选择方向P，满足c=TrΩP≤2/D与物理Bob方向权重b≤2/D，D=Cat(n/2)²。于是Ω=(1−c)Ω'+cP严格正交，迹距离恰c；不再使用gentle投影的平方根误差。

真实重心的Holevo信用直接给
\[
(1-c)[b_n-T(\Omega')]+cb_n\le h_2(c),
\quad b_n-T(\Omega')\le2h_2(2/D).
\]
相对似然M≥(1−p)^(2n)D/4≥(9/4)^n/[4(n+1)^4]=L_n。整数9^20>16·21^4·4^20及单调比值给全部偶数n≥20有L_n>4。选择u=1/(M+1)、v=2/(M+2)，两实际参考的迹距离≤1/M，两个绝对近最优缺口均≤2h₂(2/D)+2nζ_n+3h₂(ζ_n)，ζ_n=2/L_n。

精确Petz似然恒等式使相应测量效应的最大特征值分别1/2、2/3，从而恢复映射diamond距离≥1/3。该结论对所有0<p<1/4统一成立，不靠p=1/5或未知容量阈值。它针对不同输入参考之间的最坏恢复范数，不反驳同一输入两时刻cocycle、带权熵比较或最终buffer界。

每个固定n,p>0时参考到Petz映射仍在有限维紧状态空间上一致连续。这里否定的是随n增长具有poly(n)常数的统一Hölder模，不是有限n的不连续性。

## 7. 证书与最终状态

- audit/verify_support_and_petz.py：物理spin关系、实际n=2环境支撑、非交换Petz谱与n≥20阈值，精确整数/有理数证书PASS。
- kernel/verify_state_relative_reverse.py：4组精确检查，D实际重跑PASS。
- bridge/certify_thinning_fusion.py：含第6组全singlet基矩阵单位物理仪器证书，D已实际重跑，6组PASS。
- kernel/verify_environment_shells.py：D已实际重跑，5组PASS，rank-two真实四spin singlet参考状态的85144个精确壳层矩阵元素通过。
- verification/verify_error_transport.py：D已实际重跑，56个计数耦合、10组实际四spin完整参考矩阵、6个集体生成元检查PASS。
- 有限证书只检查所列有限实例与代数校准；所有全块长命题依赖对应解析证明。

尚未取得实际Kn的有效r_I(n,δ)、有效G_n尾、有效正部响应面积界、新容量数值区间或最终tight rate。当前正面结果使计数涨落、支持对齐、记忆谱和平凡长度移位等成本可被明确控制；真正缺口仍是壳层内部完整量子共同可实现性如何支付联合优化相对于合法局部重优化的优势。

最终文件级审查已经完成。主控整合稿已明确：cut自旋权重仅在置换平均后输入独立；flat-memory的显示误差要求n≥4且dimU,dimA≤2^n；Petz障碍不声称固定n不连续。上述三个量词现均与分支证明一致。
