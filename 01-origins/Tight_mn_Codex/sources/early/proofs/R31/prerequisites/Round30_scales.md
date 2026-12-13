# D：真实返回历史、近联合最优预算与跨尺度闭合的边界

日期：2026-10-25。所有熵以 2 为底。本文逐项推导，不声称文献优先权；它没有证明最终 tight 操作率或有效的 G 尾界。核心正面结论是允许失败返回后继续的有限历史恒等式、近联合最优输入的信息预算、带输入熵增项的条件闭合定理，以及 D11 的“同一实际 CP 打包的参考敏感响应由原环境泄漏支付”定理与可验证 SDP。核心范围结果是：完整量子记忆下的全混合，不能普遍沿用此前 O(log n) 的后验得分合并误差。

## D1. 对象、实际渠道与比较域

固定偶数 n、0<p<1/4。完整 singlet 空间与实际噪声为

\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\quad
d_n=\frac1{n/2+1}\binom n{n/2},\quad
K=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\tag{D1}
\]

对任意渠道 F，R 为完整输入纯化，定义

\[
t_F(\rho)=2I_c(F,\rho)-S(\rho)
=2S(F\rho)-2S(F^c\rho)-S(\rho).
\tag{D2}
\]

在联合域 A_n⊗A_n 上始终使用实际产品渠道 Q=K⊗K。记

\[
a=\max_\rho t_K(\rho),\quad b=\max_\tau t_Q(\tau),\quad
G=b-2a,\quad\Delta=b-t_Q(\tau).
\tag{D3}
\]

联合输入不替换成更大的 A_2n。旁观系统不免费去相干；环境含实际噪声的完整互补输出。以下等式也适用于单块，将 Q 换成 K 即可。

## D2. 一般置换相位检验与实际返回：本报告需要的单步事实

令 U 是保留完整 singlet 的实际物理置换限制，Bob 对应置换为 U_B，满足

\[
K\operatorname{Ad}_U=\operatorname{Ad}_{U_B}K.
\tag{D4}
\]

令 W 是实际 Stinespring，浴算子 T_U 满足 (I⊗T_U)W=WU。给定 |z|=1、0<ε<1、M≥||T_U||、M>1，置 c=(1+ε²M²)^−1/2。

\[
A_\pm=\frac c{\sqrt2}(I\pm\varepsilon zT_U),\qquad
A_f=c\varepsilon\sqrt{M^2I-T_U^\dagger T_U}.
\tag{D5}
\]

两成功项和为 c²(I+ε²T_U†T_U)，加失败项等于 I。作用于 W 后，成功支为 W C_±，其中

\[
C_\pm=\frac c{\sqrt2}(I\pm\varepsilon zU).
\tag{D6}
\]

这些过滤不必是正算子；C_±ρC_±† 是合法输入，成功仍经过 K。由于 U†U=I，失败效应为 ηI，其中

\[
\eta=c^2\varepsilon^2(M^2-1),\quad
q_s=c^2(1+\varepsilon^2)=1-\eta,\quad
\alpha=c^2\varepsilon^2,\quad\eta=(M^2-1)\alpha.
\tag{D7}
\]

故失败的规范输入就是原输入，失败渠道为

\[
F_U=\frac{M^2K-K\operatorname{Ad}_U}{M^2-1}.
\tag{D8}
\]

这由实际仪器给出 CP 余项，不能只由差映射的外观推定 CP。

令 r=M^−2。几何随机酉渠道

\[
\mathcal D_U=(1-r)\sum_{\ell\ge0}r^\ell\operatorname{Ad}_{U_B^\ell}
\tag{D9}
\]

满足 D_U F_U=K，因为 (1−r)Σr^ℓV^ℓ 是 (I−rV)/(1−r) 的逆。若 U^L=I，可把概率合并成

\[
q_j=\frac{(1-r)r^j}{1-r^L},\quad j=0,\ldots,L-1.
\tag{D10}
\]

对任意联合输入与实际旁观渠道，随机酉混合给

\[
0\le\ell_U(\rho):=t_{F_U\otimes L}(\rho)-t_{K\otimes L}(\rho)
\le e_U:=2H(q)
\le2\mathfrak h\!\left(\frac1{M^2-1}\right),
\tag{D11}
\]

其中 hfrak(x)=(x+1)log₂(x+1)−xlog₂x。证明：令 ensemble 成员为相同输入输出态的 Bob 酉旋转，coherent-information 损失为 χ_RB−χ_B，属于 [0,H(q)]；t=2Ic−S(input) 得 (D11)。这保留完整参考，且旁观渠道的全部 Bob 输出都留在 B 中。不能用一般不成立的 I(R:E_D|B)≤S(E_D) 代替这一随机酉论证。

同一个返回在输入端的非选择映射为

\[
\Lambda(\rho)=C_+\rho C_+^\dagger+C_-\rho C_-^\dagger+\eta\rho
=(1-\alpha)\rho+\alpha U\rho U^\dagger.
\tag{D12}
\]

此处失败输入 Kraus 是 √η I。Bob 返回渠道的环境保留在完整 Stinespring 中。由返回后的渠道精确等于 K，可经环境等距重嵌入使用标准 W 继续分析；这是一项精确的渠道分解，不向操作任务免费提供环境记录。若不允许该重嵌入，只采用首次失败停止的特殊情形即可。

**重启的实现范围。** 返回后的 Stinespring 环境包括原失败环境和 Bob 随机酉返回的环境。将它识别回标准 W 可能要求非局部的环境等距变换；本报告没有证明它保留原物理浴的 k 位点局部性。因此，下文允许重启的结论是在“允许保留全部参考的环境 Stinespring 识别”的渠道分解类中成立，不是原固定浴上仅重复同一个 k-local 仪器的实现定理。若要求严格原浴局部性，应限制为首次失败停止，或另行证明识别等距的局部实现和代价。

## D3. 完整参考下的节点记录预算

定义 Hermitian contraction

\[
X_{U,z}=\frac{zU+\bar zU^\dagger}{2},\qquad
r_\varepsilon=\frac{2\varepsilon}{1+\varepsilon^2}.
\tag{D13}
\]

条件成功的二元记录 POVM 为

\[
D_\pm^{s}=\frac12(I\pm r_\varepsilon X_{U,z}).
\tag{D14}
\]

它可实现为先测二元 POVM (I±X)/2，再通过可靠性 r_ε 的二元对称信道。对任意量子参考 R，R—理想记录—带噪记录构成 cq Markov 链，因此

\[
I(R:\pm\mid s)
\le1-h_2((1+r_\varepsilon)/2)
\le r_\varepsilon^2.
\tag{D15}
\]

最后一步可由正偶次幂展开验证：

\[
1-h_2((1+r)/2)
=\frac1{\ln2}\sum_{j\ge1}\frac{r^{2j}}{2j(2j-1)}\le r^2,
\tag{D16}
\]

因为系数非负且在 r=1 的和为1。失败标志效应 ηI，故它与 R 独立。一个完整三结果记录 Z 满足

\[
I(R:Z)\le q_sr_\varepsilon^2
=\frac{4\alpha}{1+\varepsilon^2}
=\frac{4\eta}{(M^2-1)(1+\varepsilon^2)}.
\tag{D17}
\]

设 T 是任意有限自适应树，节点 v 到达概率 s_v；方向、相位、强度、支持都可依赖过去记录，非交换性不改变以下链式法则。H 为完整叶记录，则

\[
I(R:H)=\sum_v s_v I(R:Z_v\mid h_v)
\le4\sum_v\frac{s_v\alpha_v}{1+\varepsilon_v^2}.
\tag{D18}
\]

所有等式均在每个条件节点的实际完整纯化上应用。若首次失败即停止且 M_v≥M_0>1，则互斥失败事件总概率 f=Σ_v s_vη_v≤1，得到

\[
I(R:H)\le\frac{4f}{M_0^2-1}.
\tag{D19}
\]

若失败返回后继续，Σs_vη_v 是失败次数的期望，不能再替换成≤1的概率。这是首次失败证明与重启证明之间不可省略的区别。

## D4. 允许返回后重启的精确得分账本

这里给出本报告的主要正面定理。每个节点使用实际浴检验；成功输入过滤为 C_±，失败先经过 F_U，再由 (D9) 返回同一个根渠道。可在任一块选择方向，另一块始终经过实际 K。

允许失败后继续时，采用 D2 中明确声明的环境识别操作；不把它视为保留原物理支持的免费局部操作。所有得分和参考信息等式对这个明确的渠道分解类精确成立。

节点 v 的条件输入为 τ_v；定义实际联合失败提升

\[
\ell_{12,v}=t_{F_{U_v}\otimes K}(\tau_v)-t_Q(\tau_v)\in[0,e_{U_v}],
\tag{D20}
\]

若检验块2，交换两块记号。匹配节点价格为

\[
P_v=I(R:Z_v\mid h_v)+2I(R:Z_v\mid B_v,h_v)\ge0,
\tag{D21}
\]

其中 B_v 是节点实际检验后、失败 Bob 返回之前的全部 Bob 输出，非选择浴操作保持该节点的 RB_v。定义

\[
\mathcal C_T=\sum_v s_v\eta_v\ell_{12,v},\qquad
\mathcal P_T=\sum_v s_vP_v,\qquad
\mathcal Q_T=\sum_v s_vI(R:Z_v\mid B_v,h_v).
\tag{D22}
\]

这些是同一实际树上的量。P_T 不应未经证明重写成单个最终 I(R:H)+2I(R:H|B_final)，因为 Bob 返回穿插其中。正确等式是

\[
\mathcal P_T=I(R:H)+2\mathcal Q_T.
\tag{D23}
\]

逐节点匹配恒等式为

\[
t_Q(\tau_v)=\sum_z p_{z|v}t_Q(\tau_{vz})
+\eta_v\ell_{12,v}-P_v.
\tag{D24}
\]

把所有节点乘到达概率并望远镜相加，得到

\[
\boxed{
t_Q(\tau)=\sum_hq_ht_Q(\tau_h)+\mathcal C_T-\mathcal P_T.
}
\tag{D25}
\]

这是任意有限树的精确等式，含失败后继续与重启。所有叶都经过同一个实际 Q；输入 Kraus 是成功过滤与标量失败的乘积。每个叶子的输入在完整原参考条件下仍有纯化，不遗漏失败返回的噪声环境。

令 Δ=b−t_Q(τ)，并注意每个叶均合法、t_Q(τ_h)≤b，则

\[
\boxed{
\sum_hq_h[b-t_Q(\tau_h)]+\mathcal P_T
=\Delta+\mathcal C_T.
}
\tag{D26}
\]

从而

\[
\boxed{
I(R:H)\le\mathcal P_T\le\Delta+\mathcal C_T
\le\Delta+\sum_vs_v\eta_ve_{U_v}.
}
\tag{D27}
\]

**物理含义。** 在联合近最优输入上，用这一真实返回体系获得的完整参考记录，以及平均叶子联合得分亏损，必须由同一次实验的失败得分提升支付。它不需要两个边缘分别近最优。

结合后面的高效输入仪器熵恒等式，还可直接读出

\[
\sum_hq_hS(\tau_h)\ge S(\tau)-\Delta-\mathcal C_T.
\tag{D27a}
\]

因此，若支付和联合亏损都很小，这类平均条件化不能同时大量抽走输入纯化参考的信息或大幅降低平均联合输入熵。这里没有断言某个稀有叶不存在。

它也不排除稀有高得分局部比较叶。外部局部重新优化选择某个叶子时，不必按该叶概率折扣；(D26) 是平均账本，不能代替统一叶选择定理。

## D5. 条件历史合并到平均输入时，精确缺少什么

令 barτ=Σ_h q_hτ_h 为返回输入均值。通过同一个实际 Q 传输这个叶 ensemble，定义 Holevo 量

\[
\chi_A=S(\bar\tau)-\sum_hq_hS(\tau_h),\quad
\chi_B=S(Q\bar\tau)-\sum_hq_hS(Q\tau_h),\quad
\chi_E=S(Q^c\bar\tau)-\sum_hq_hS(Q^c\tau_h).
\tag{D28}
\]

所有叶输入来自高效输入仪器，故原纯化参考满足

\[
S(\tau)-\sum_hq_hS(\tau_h)=I(R:H).
\tag{D29}
\]

若 ΔS=S(barτ)−S(τ)，则

\[
\chi_A=\Delta S+I(R:H).
\tag{D30}
\]

自适应返回通道未必 unital，ΔS 可以为负；以下论证不假设其非负。

准备恒等式给

\[
J_T:=t_Q(\bar\tau)-\sum_hq_ht_Q(\tau_h)
=2\chi_B-2\chi_E-\chi_A.
\tag{D31}
\]

结合 (D23)、(D25)、(D30)，得到精确的同一历史账本

\[
\boxed{
t_Q(\tau)-t_Q(\bar\tau)
=\mathcal C_T+\Delta S
+2(\chi_E-\chi_B)-2\mathcal Q_T.
}
\tag{D32}
\]

因此，单独控制失败支付并不能完成条件历史的平均闭合。尚未支付的是输入熵增与环境对叶标签的区分优势，它们必须和同一历史的条件参考价格及局部有限信用比较。式 (D32) 是恒等式，不能被称为这一比较不等式已经成立。

由 Holevo 数据处理 0≤χ_B,χ_E≤χ_A，得到 J_T≥−3χ_A。于是

\[
\begin{aligned}
t_Q(\tau)-t_Q(\bar\tau)
&=\mathcal C_T-\mathcal P_T-J_T\\
&\le\mathcal C_T-\mathcal P_T+3\Delta S+3I(R:H)\\
&\le3\Delta S+\mathcal C_T+2\mathcal P_T\\
&\le3\Delta S+3\mathcal C_T+2\Delta.
\end{aligned}
\tag{D33}
\]

另一方面 barτ 是合法输入，t_Q(barτ)≤b，故

\[
\boxed{
-\Delta\le t_Q(\tau)-t_Q(\bar\tau)
\le3\Delta S+3\mathcal C_T+2\Delta.
}
\tag{D34}
\]

**高熵条件推论。** 若 2log₂d_n−S(τ)≤u，则 ΔS≤u，所以

\[
t_Q(\tau)-t_Q(\bar\tau)\le3u+3\mathcal C_T+2\Delta.
\tag{D35}
\]

若还能证明 barτ 是产品，联合优化器 Δ=0 上得到 G≤3u+3C_T。这是真正的条件定理，但现有工具并未证明所有有竞争力的联合输入都有 u=o(n)。不能把这个额外熵条件当作输入正规形已经成立。

另一可用的条件推论：若同一叶 ensemble 恰满足 χ_E≤χ_B，则 (D32) 给

\[
t_Q(\tau)-t_Q(\bar\tau)\le\mathcal C_T+\Delta S.
\tag{D36}
\]

实际渠道中该 Holevo 顺序仍需证明；一般渠道反例表明不能免费假定。

## D6. 首次失败停止、重启和有效 shuffle 暴露量

对固定策略与任意参考扩张，节点平均变化由 (D12) 给

\[
\bar\tau-\tau
=\sum_vs_v\alpha_v[(U_v\otimes I)\tau_v(U_v^\dagger\otimes I)-\tau_v].
\tag{D37}
\]

这是按拓扑顺序替换活节点后望远镜相加；不交换非交换算子，也不把自适应通道误认作随机酉。半迹范数因而满足

\[
\tfrac12\|\bar\tau-\tau\|_1\le\mathcal A_T(\tau):=\sum_vs_v\alpha_v.
\tag{D38}
\]

取任意参考—输入态的上确界可得相应 diamond 界。若首次失败即停且 M_v≥M_0>1，

\[
\mathcal A_T(\tau)\le\frac{f(\tau)}{M_0^2-1}\le\frac1{M_0^2-1}.
\tag{D39}
\]

若允许失败后继续，仍有 A_T≤E[N_fail]/(M_0²−1)，但 E[N_fail] 可增长。重启消除了“最多一次失败”的限制，同时也使累计支付重现；不能沿用深度无关的一次失败预算。

在独立同分布选择 U~μ、相同 M,ε 的首次失败情形，置

\[
P=\mathbb E_{U\sim\mu}\operatorname{Ad}_U,\quad
\mathcal S=c^2(id+\varepsilon^2P),\quad s=c^2(1+\varepsilon^2).
\tag{D40}
\]

最多 T 步的返回输入渠道精确为

\[
\mathcal R_T=\eta\sum_{j=0}^{T-1}\mathcal S^j+\mathcal S^T,
\tag{D41}
\]

并有

\[
\mathcal R_\infty=(M^2-1)(M^2id-P)^{-1}
=(1-M^{-2})\sum_{\ell\ge0}M^{-2\ell}P^\ell,
\quad\tfrac12\|\mathcal R_T-\mathcal R_\infty\|_\diamond\le s^T.
\tag{D42}
\]

证明只用 CP 映射的几何级数，因此不要求 P 自伴或 U 是对合。平均真正 shuffle 次数为

\[
m_T=\alpha\sum_{j<T}s^j=\frac{1-s^T}{M^2-1}.
\tag{D43}
\]

如果失败返回后每步都继续，固定 T 步的均值则是

\[
\mathcal R_T^{\mathrm{cont}}=[(1-\alpha)id+\alpha P]^T,
\qquad m_T^{\mathrm{cont}}=T\alpha,
\tag{D44}
\]

其名义失败支付上界为 Tηe_U=(M²−1)e_U m_T。这个上界可能很松，但现有支付定理没有证明随充分混合所需的有效暴露量增加时，真实 C_T 仍次线性。

## D7. 全量子记忆的全混合有一个不可忽略的熵规模

### D7.1 随机酉密钥熵下界

设 R(ρ)=Σ_j p_j U_jρU_j† 是 d 维随机酉渠道，T_d(ρ)=I_d Trρ/d，并假设

\[
\tfrac12\|\mathcal R-\mathcal T_d\|_\diamond\le\delta\le\tfrac12.
\tag{D45}
\]

令 Φ_d 是规范最大纠缠纯态，ω=(R⊗id)Φ_d。由 (D45)，ω 与 I_{d²}/d² 的半迹距≤δ。Fannes–Audenaert 界给

\[
S(\omega)\ge2\log_2d-\delta\log_2(d^2-1)-h_2(\delta).
\tag{D46}
\]

而 ω 是概率 p_j 的纯 Choi 态 ensemble，因此 S(ω)≤H(p)，得到

\[
\boxed{H(p)\ge2\log_2d-\delta\log_2(d^2-1)-h_2(\delta).}
\tag{D47}
\]

可数 ensemble 若熵无限则结论平凡；有限熵时截断并取极限即可。对完整 singlet，log₂d_n=n−(3/2)log₂n+O(1)，所以 δ=o(1) 时必须有 H(p)≥2n−o(n)。此前路径熵控制可以在小有效 shuffle 暴露时给 O(log n)，不能直接延长为完整参考下全混合的 O(log n) 预算。

这与近似随机化的旧文献不矛盾：只要求无参考输入接近完全混合，与 diamond/完整参考要求不同。Hayden–Leung–Shor–Winter 的原文明确区分不可访问纯化与可访问纯化的安全条件；本文 (D47) 则给出本任务直接需要的有限式。

### D7.2 实际两个噪声块上的得分合并障碍

上述熵下界不只是路径标签过大的一种表示问题。以下在实际 K⊗K 上给出后验得分合并的直接障碍。

取 τ=Φ_{d_n}，即两个完整 singlet 块之间的最大纠缠纯态。任意高效输入仪器叶子为 (L_h⊗I)Φ(L_h†⊗I) 的归一化纯态，所以对任何实际渠道 Q 都有

\[
t_Q(\tau_h)=0.
\tag{D48}
\]

理由是纯输入 S=0，且其任意 Stinespring 的 Bob 与环境熵相等，Ic=0。

假设平均输入渠道 R 在块1满足 (D45)。则 barτ=(R⊗id)Φ 与 π⊗π 的半迹距≤δ。固定 Q=K⊗K。Bob 维数≤2^{2n}，实际 Pauli 环境维数≤4^{2n}，输入维数=d_n²≤2^{2n}，故对 δ≤1/2，逐项使用熵连续性得到

\[
|t_Q(\bar\tau)-t_Q(\pi\otimes\pi)|
\le14n\delta+5h_2(\delta).
\tag{D49}
\]

设 h_4(p)=h₂(p)+p log₂3。实际随机 Pauli 渠道满足 S(Kπ)≥S(π)=log₂d_n，环境熵≤nh_4(p)，故

\[
t_K(\pi)\ge\log_2d_n-2nh_4(p).
\tag{D50}
\]

由产品加性、(D48) 得

\[
\boxed{
t_Q(\bar\tau)-\sum_hq_ht_Q(\tau_h)
\ge2\log_2d_n-4nh_4(p)-14n\delta-5h_2(\delta).
}
\tag{D51}
\]

固定 h_4(p)<1/2、δ=o(1)，右侧为 Ω(n)。这是同一实际输入域、两个都带真实噪声的渠道中的解析范围结果。

**范围。** Φ 的联合得分为0；在 b_n 广延为正时它不是联合近最优输入。因此它否定“所有输入、任意记忆、充分混合仍能用次线性误差合并后验得分”的普适命题，不否定带近最优性及额外实际结构的定理。

### D7.3 单有联合近最优性仍不普遍修复全混合

独立审查 agent E 证明了实际 cloner/旗标界

\[
t_{K_n,p}(\rho)\le[1-2(4p)^n]S(\rho),
\quad
t_{K_n,p\otimes K_n,p}(\tau)\le[1-2(4p)^{2n}]S(\tau).
\tag{D52}
\]

本报告仅使用该已交叉核查结论，详细 cloner 证明见 agents/audit.md。

为使依赖明确，(D52) 的旗标部分可在这里重构。实际单位置渠道有 N_p=(4p)N_{1/4}+(1−4p)id；N_{1/4} 是对称克隆边缘，故反可降级。把 n 个位置的混合标签免费交给 Bob 只会提高 coherent information。所有位置都取 N_{1/4} 的分支概率是 w=(4p)^n，该分支 Ic≤0；其余任何分支均有 Ic≤S(ρ)。所以 Ic(K_n,p,ρ)≤(1−w)S(ρ)，代入 t=2Ic−S 即得第一式。对两个实际块同理使用 2n 个位置，得到第二式。这里标签仅用于上界，不加入原任务的免费资源。

若 (4p)^{2n}≥1/2，则 a_n=b_n=0，纯 Φ 恰为联合优化器。但完整块1混合后的输入 π⊗π 满足

\[
t_Q(\pi\otimes\pi)\le2[1-2(4p)^n]\log_2d_n,
\]

故即使 Δ=0，

\[
\boxed{
t_Q(\Phi)-t_Q(\pi\otimes\pi)
\ge2(\sqrt2-1)\log_2d_n.
}
\tag{D53}
\]

这是全混合导致的局部比较态 π 次优所造成的损失；该区域 G 本身为0。选择 p_n=(1/4)2^{-1/(2n)} 可得到增长 n 的族，但 p_n→1/4。它不反驳固定 p<1/4 的渐进尾界，不能拿来宣称 G 尾猜想为假。

## D8. 完全混合终端精确暴露局部重优化缺口

假设只对块1作完整 twirl，barτ=π⊗τ_2。定义 δ_π=a−t_K(π)、δ_2=a−t_K(τ_2)。则

\[
\boxed{
t_Q(\tau)-t_Q(\bar\tau)
=g_n(\tau)+\delta_\pi+\delta_2.
}
\tag{D54}
\]

证明仅用 t_Q(barτ)=t_K(π)+t_K(τ_2)。因此，全混合终端即使消除了跨块相关，也引入对 π 与 τ_2 的局部重优化亏损。式 (D53) 给出这种亏损可以广延的实际例子。

若最后明确构造局部比较态 σ_1,σ_2，信用

\[
C_{\rm term}=t_K(\sigma_1)+t_K(\sigma_2)-t_Q(\bar\tau)\ge0,
\tag{D55}
\]

那么实际可用上界是

\[
g_n(\tau)\le
\mathcal C_T+\Delta S+2(\chi_E-\chi_B)-2\mathcal Q_T-C_{\rm term}.
\tag{D56}
\]

这是同一树、同一叶 ensemble、明确合法终端比较态的接口。需要新增的实际结构是右侧带符号部分与信用之间的比较；不能把 (D56) 本身当作已得到有效上界。

## D9. 何时能真的转成 dyadic 尾界

设 N_j=2^j n。在每一尺度选联合优化器或取极限的近优化器，并对实际树证明 (D56) 的右侧≤B_{N_j}(p)。则

\[
T_G(n,p)\le\sum_{j\ge0}\frac{B_{2^jn}(p)}{2^{j+1}n}.
\tag{D57}
\]

该式只有在右侧具备明确的可计算消失模数时才闭合。单独 B_N=o(N) 不保证这条上包络可求和；尤其不能通过定性 G 尾存在来回填 B 的误差。

一种合法但尚未得到的替代，是直接在不同尺度建立实际带符号账本的望远镜关系，并验证边界项及剩余误差。必须给出同一个输入/渠道比较之间的映射，不能每一尺度重新挑选不兼容的近优化器后继续声称某个势函数望远镜相消。

本轮 (D26)、(D32)、(D34) 没有单独完成 (D57)。它们把尚缺的控制定位为：实际近优化输入上，输入熵生产及环境对叶记录的优势，能否被同一历史条件参考价格与明确局部比较信用支付。

## D10. 文献阅读及采用范围

1. **Berta–Wilde, arXiv:1709.04907v2, Amortization does not enhance the max-Rains information of a quantum channel.** 实际读取原文 §1、§3 Proposition 1 的 SDP 可行解拼接、§4 的逐次使用上界结构，以及文末对 depolarizing bound 松弛性的说明。启发是先证明对任意边界成立的一步净增益比较，再进行望远镜累计。该文以 max-Rains/PPT 锥结构为关键，不给本题 t=2Ic−S 的摊销坍缩或 tight depolarizing capacity。读取地址：https://arxiv.org/pdf/1709.04907 。

2. **Hayden–Leung–Shor–Winter, arXiv:quant-ph/0307104v3, Randomizing quantum states: Constructions and applications.** 实际读取 §I、§II 的无参考随机化定义与 Theorem II.2，以及原文对纯化访问条件的明确限制；未声称精读后续全部 locking/data-hiding 证明。它解释为什么无参考的约 log d 随机化密钥结果不能用于我们的 diamond/完整参考任务。本文 (D47) 是通过 Choi 熵独立重构的有限下界。地址：https://arxiv.org/pdf/quant-ph/0307104 。

3. **Vacchini, arXiv:1906.00693, Quantum renewal processes.** 实际读取原文 §II–III 的 CP renewal 映射、resolvent 与非交换算子顺序；本文只借鉴以正的 CP 路径展开验证 renewal 的方法，没有移植其连续时间动力学或 memory-kernel 物理解释。本文 (D41)–(D44) 都由实际输入 CP 映射直接推导。地址：https://arxiv.org/pdf/1906.00693 。

4. **Audenaert, arXiv:quant-ph/0610146, A Sharp Fannes-type Inequality for the von Neumann Entropy**（期刊题名 *A sharp continuity estimate for the von Neumann entropy*）。核对 arXiv 条目并使用标准有限维熵连续性界 |Sρ−Sσ|≤δlog₂(D−1)+h₂δ；本报告为适用域 δ≤1/2 明确代入各个实际维数，未声称本轮重新精读其全部证明。该界用于误差，不用于优化或容量认证。

本报告没有运行数值优化或包络计算。独立交叉核查：一般 U 单步及节点记录与 B 交流；近联合最优账本和 signed Holevo 表达与 C 交流；实际 cloner 范围与 E 交流。模型同源核查不等于外部独立同行评审。

## D11. 追加：实际 CP 支配把参考敏感响应支付给环境泄漏

本节由主控提出单方向桥梁，D 独立核查；随后推广到由同一 CP 余项容纳的有限探针族。它不是无权求和或未证明的 Shearer 不等式。

### D11.1 参考敏感的方向响应

对任意输入 ρ 的完整纯化 ψ_RA，令

\[
\sigma_{RB}=(id_R\otimes K)\psi,\quad\beta_B=K\rho,\quad
\sigma^U=(id_R\otimes\operatorname{Ad}_{U_B})\sigma,\quad
\beta^U=\operatorname{Ad}_{U_B}\beta.
\tag{D58}
\]

定义

\[
J_U(\rho)=D(\sigma^U\|\sigma)-D(\beta^U\|\beta)\ge0.
\tag{D59}
\]

非负性是部分迹数据处理。实际 K 的 Choi 严格正，保证 σ 在 R 的支持面上严格正，且酉 U_B 保持该面，所以两个相对熵有限。

取实际 CP 路径

\[
F_s=(1+s)K-sK\operatorname{Ad}_U,
\qquad\ell(s)=t_{F_s}(\rho)-t_K(\rho).
\tag{D60}
\]

当 F_s 为 CP 时它也保持迹。固定纯化下 Ic(F,ρ)=−S(R|B) 是渠道 F 的凸函数，故 ℓ 凸：对任意两个渠道加一个混合旗标 H，平均 Ic 减去去掉旗标后的 Ic 等于非负的 I(R:H|B)。输入熵项不变。实际输出导数为 σ−σ^U 和 β−β^U，单位酉不改变两者各自的熵，所以

\[
\ell'(0)=2\{D(\sigma^U\|\sigma)-D(\beta^U\|\beta)\}=2J_U.
\tag{D61}
\]

例如 S'(β+s(β−β^U))|_0=−Tr(β−β^U)log₂β=−D(β^U||β)，参考—Bob 项同理。固定输入下的导数有限，不假定关于所有输入谱的一致 Taylor 误差。

### D11.2 单方向边界与精确价格

令

\[
m_U=\inf\{m:K\operatorname{Ad}_U\le_{CP}mK\}>1,
\qquad s_*=\frac1{m_U-1},
\]
\[
F_* =F_{s_*}=\frac{m_UK-K\operatorname{Ad}_U}{m_U-1}.
\tag{D62}
\]

K 严格正 Choi 保证有限最小值达到。排除逻辑标量 U 的平凡情形；若 m_U=1，则 CP 的迹零余项迫使 KAd_U=K，实际 injective K 进一步给 Ad_U=id，因此 J_U=0。

在最小实际 Stinespring 中，CP Radon–Nikodym 给一个高效二元浴仪器，实现子渠道

\[
\frac1{m_U}K\operatorname{Ad}_U,\qquad
\frac{m_U-1}{m_U}F_*.
\tag{D63}
\]

因为两个规范渠道都是 TP，输入效应分别是 I/m_U 和 (m_U−1)I/m_U，故结果 H 与完整 R 独立，I(R:H)=0。第一支的规范输入是 UρU†，由协变性其 t 得分与原输入相同。匹配价格因此给

\[
\frac{m_U-1}{m_U}\ell(s_*)=2I(R:H|B).
\tag{D64}
\]

非选择浴操作保持根 RB。根 RBE 纯，故条件数据处理和熵对偶给

\[
I(R:H|B)\le I(R:E|B)=I(R:E)=:\ell_K(\rho).
\tag{D65}
\]

凸切线界及 CP 边界的连续性又给 ℓ(s_*)≥2s_*J_U。因此

\[
\boxed{
J_U(\rho)\le m_UI(R:H|B)\le m_U\ell_K(\rho).
}
\tag{D66}
\]

这直接把实际归一化核的 CP 成本与原模型环境泄漏联系起来。它不是无代价可见性：m_U 可以大，不同 U 的响应也可高度冗余。

### D11.3 同一实际余项下的探针族打包

令有限个 U_j 均满足实际协变。取权重 p_j≥0，使

\[
\sum_jp_j K\operatorname{Ad}_{U_j}\le_{CP}K,
\quad r=\sum_jp_j<1,\quad q=1-r.
\tag{D67}
\]

定义同一个实际余项

\[
F=\frac{K-\sum_jp_jK\operatorname{Ad}_{U_j}}q.
\tag{D68}
\]

它是 CPTP。最小 Stinespring 的 RN 表示把这些正的子渠道同时实现为一个浴仪器；若 T_j 是同一最小浴中的右乘 lift，则 (D67) 等价于

\[
\sum_jp_jT_j^\dagger T_j\preceq I.
\tag{D69}
\]

仪器 Kraus 可取 √p_jT_j 与 sqrt(I−Σp_jT_j†T_j)。输入效应为 p_jI 和 qI，所以完整记录 H 仍独立于 R。

这里的最小浴可等距嵌入实际完整浴，但所得算子可能非局部；没有据此断言所有 CP 最优打包都具有指定的 k 位点物理支持。若要求原支持，直接用原实际浴中的局部 lift 检验 Σp_jT_j†T_j≤I，是可验证的充分条件。

所有置换支的得分等于 t_K(ρ)，匹配恒等式给

\[
q[t_F(\rho)-t_K(\rho)]=2I(R:H|B)\le2\ell_K(\rho).
\tag{D70}
\]

另一方面

\[
F-K=\frac1q\sum_jp_j[K-K\operatorname{Ad}_{U_j}].
\]

在 K 处使用同一个凸函数的切线，方向导数线性，得到

\[
t_F(\rho)-t_K(\rho)\ge\frac2q\sum_jp_jJ_{U_j}(\rho).
\tag{D71}
\]

所以

\[
\boxed{
\sum_jp_jJ_{U_j}(\rho)
\le I(R:H|B)\le\ell_K(\rho).
}
\tag{D72}
\]

这是同一个输入、同一个实际浴仪器、同一个 CP 余项对整个探针族的预算。没有把各个仪器的支付重复计算，也没有对高度重叠的 J_j 作无权相加。

CP 支配可在实际 Choi 核上检验。令 C=C_K>0、C_j=C_{KAd_Uj}，有限族的可兼容响应量为

\[
\mathcal J(\rho)=\max\left\{\sum_jp_jJ_{U_j}(\rho):p_j\ge0,\ \sum_jp_jC_j\preceq C\right\}.
\tag{D73}
\]

其 SDP 对偶为

\[
\min\left\{\operatorname{Tr}(CY):Y\succeq0,\
\operatorname{Tr}(C_jY)\ge J_{U_j}(\rho)\ \forall j\right\}.
\tag{D74}
\]

原始可取所有 p_j 为充分小正数使残差严格正（C>0），对偶可取充分大的标量 Y 严格满足约束，故有限族满足强对偶。打包约束取迹给 Σp_j≤1；若等号使余项消失，可先将权重乘 1−δ 再令 δ↓0。因此

\[
\boxed{\mathcal J(\rho)\le\ell_K(\rho).}
\tag{D75}
\]

这给出可由真实核验证的响应预算，而非未知容量最优值。它仍缺少最关键的反向关系：净联合收益是否迫使一个受控物理探针族的 J-budget 或有限局部信用足够大。打包预算本身不提供这条可见性/可回收性定理。

相位探针的两个 quadrature 也不能重复收费：Ad_(zU)=Ad_U，所以 J_U 和 C_j 不随全局相位 z 变化；若同时列出 z=1,i，它们在 CP 打包约束和目标中的权重应合并。相位修复记录可见性，但不制造额外泄漏预算。

证书方向也要分清：任意原始可行权重给 Σp_jJ_j≤ell 的实际泄漏下界。任意对偶可行 Y 只给 Jpack≤Tr(CY)，其目标值本身不必小于 ell；只有对偶最优值借强对偶等于 Jpack 后才继承 (D75)。不能把任意对偶可行解误用为泄漏下界或已闭合的容量证书。

### D11.4 完整旁观渠道与局部泄漏的版本

把 K 换成 K⊗L，U 只作用第一输入，所有 Bob 输出都保留在 B，完整环境都保留在 E；(D60)–(D75) 的推导逐项不变。即使 L 的 Choi 不严格正，实际第一块 K 的严格正 Choi 给 σ_RB 在 B_1⊗support(σ_RB2) 上双边支配，故第一块输出酉保持其支持，方向相对熵仍有限。

还可以用第一块边缘的原始局部泄漏支付。先不传输 A_2，令 A_2R 纯化 τ_1。将 A_2 经过实际等距成为 B_2E_2 后，链式法则给

\[
I(R:H|B_1B_2)
\le I(A_2R:H|B_1)
\le I(A_2R:E_1|B_1)
=I(A_2R:E_1)=\ell_K(\tau_1).
\tag{D76}
\]

第一步可展开 I(B_2E_2R:H|B_1)：它等于 I(B_2:H|B_1)+I(R:H|B_1B_2)+I(E_2:H|B_1B_2R)。最后等式用第一块实际 Stinespring 的纯性。因此单方向及同仪器打包版本都可由该局部泄漏支付，但不能未经新的证明从局部泄漏小直接推出净 G 小。

## D12. 实际独立噪声的有序增量：把响应接回同一个泄漏预算

本节由主控提出、D 独立复核。其物理内容与此前完整噪声增量/响应窗口一致；这里补上 CP 响应及其精确系数，不声称发现了新的噪声动力学。

### D12.1 输出酉打包不要求输入协变

D11 的证明实际上只需要分支渠道 K_j=Ad_(V_j)K：输出酉不改变固定输入的 coherent information 或 t，所有分支为 TP 因而记录效应是标量。故只要 Σp_jAd_(V_j)K≤_CP K，完全相同的残差、凸切线与价格证明给

\[
\sum_jp_j\{D(\sigma^{V_j}\|\sigma)-D(\beta^{V_j}\|\beta)\}
\le I(R:H|B)\le I(R:E).
\tag{D77}
\]

这不要求 V_j 诱导合法的 singlet 输入酉。相应地，也不能把这些输出方向自动代入先前“成功输入过滤仍经过同一个 K”的有限信用或历史正规形。

### D12.2 真实单位置 Pauli 余项

定义

\[
\theta=\frac{p}{3-p},\qquad
q=\frac{3-4p}{3-p},\qquad 3\theta+q=1.
\tag{D78}
\]

实际 Pauli 渠道有精确 CP 分解

\[
\boxed{\mathcal N_p=\theta\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}\mathcal N_p+q\,id.}
\tag{D79}
\]

直接验证：Σ_aAd_(σa)N_p 中 id 系数为 p，每个非平凡 Pauli 系数为 1−p/3；乘 θ 并加 q id 后分别成为 1−p 和 p/3。每项均为实际 TP 渠道，因而此分解可由实际单位置浴仪器实现，记录与完整输入参考独立。

在固定 n 位置输入及同一完整纯化上，令

\[
K^{(j)}=(\mathcal N_p^{\otimes j}\otimes id^{\otimes(n-j)})\operatorname{Ad}_{V_n},
\qquad \ell_j=I(R:E_1\cdots E_j),\qquad \ell_0=0.
\tag{D80}
\]

这里是推导中的有序中间渠道，最终仍为全部实际噪声 K^(n)=K_n。没有将 noiseless 中间系统加入原任务的免费资源。

对第 j 个实际输出 Pauli 记 J_{j,a}(ρ;K^(j))，定义完全同 (D59)，只把输出酉改为该位置 σ_a。式 (D79) 在当前渠道给

\[
K^{(j)}=\theta\sum_a\operatorname{Ad}_{\sigma_{j,a}}K^{(j)}+qK^{(j-1)}.
\tag{D81}
\]

匹配价格与记录独立性给

\[
q[t_{K^{(j-1)}}(\rho)-t_{K^{(j)}}(\rho)]
=2I(R:H_j|B^{(j)}).
\tag{D82}
\]

因为 t=S(input)−2leak，而各步输入不变，

\[
I(R:H_j|B^{(j)})=q(\ell_j-\ell_{j-1}).
\tag{D83}
\]

对该三 Pauli CP 打包应用 (D77) 的更精确中间界，得到

\[
\boxed{
\frac{p}{3-4p}\sum_a J_{j,a}(\rho;K^{(j)})
\le\ell_j-\ell_{j-1}.
}
\tag{D84}
\]

实际独立浴的旧边缘不受新位置噪声影响，故

\[
\ell_j-\ell_{j-1}=I(R:E_j|E_1\cdots E_{j-1})\ge0.
\tag{D85}
\]

因此所有位置共用一个完整实际泄漏预算：

\[
\boxed{
\frac{p}{3-4p}\sum_{j=1}^n\sum_{a=x,y,z}
J_{j,a}(\rho;K^{(j)})\le\ell_{K_n}(\rho).
}
\tag{D86}
\]

此处不同 j 的响应在不同的有序中间渠道上计算，不能未经证明替换成全部在最终 K_n 上的响应。它不是从 n 条各自消耗一次原泄漏的界直接相加，而是由同一有序独立噪声的条件信息增量望远镜相加。

后面的 noiseless 位置不使 J 发散：当前位置 j 具有 p>0 的严格正局部 Choi，故 σ_RB 的支持为完整 B_j 乘以其余系统的适当支持；第 j 位置 Pauli 保持该支持。输入谱奇异时先限制参考支持，方向相对熵仍有限。

### D12.3 连续噪声流与既有响应窗口

取生成元

\[
\mathcal L=\sum_{a=x,y,z}(\operatorname{Ad}_{\sigma_a}-id).
\]

它对 traceless Pauli 的特征值为 −4，故 e^(tL)=N_(p(t))，其中

\[
p(t)=\frac34(1-e^{-4t}),\qquad
\frac{dt}{dp}=\frac1{3-4p}.
\tag{D87}
\]

固定原输入和完整参考，让所有位置同时沿实际独立噪声流演化。对任意 t>0 的参考支持面，输出严格正，熵微分给

\[
\frac d{dt}S(\beta_B(t))
=\sum_{j,a}D(\beta_B(t)^{j,a}\|\beta_B(t)),
\]
\[
\frac d{dt}S(\sigma_{RB}(t))
=\sum_{j,a}D(\sigma_{RB}(t)^{j,a}\|\sigma_{RB}(t)).
\tag{D88}
\]

因此

\[
\boxed{
\frac d{dt}\ell_{p(t)}(\rho)=\sum_{j,a}J_{j,a}(t),\qquad
\frac d{dt}t_{K_{p(t)}}(\rho)=-2\sum_{j,a}J_{j,a}(t).
}
\tag{D89}
\]

等价地 dℓ_p/dp=ΣJ/(3−4p)。从正的下端点 δ>0 积分，再由渠道熵连续性令 δ↓0，得到

\[
\ell_{p(t)}(\rho)=\int_0^t\sum_{j,a}J_{j,a}(u)\,du.
\tag{D90}
\]

无噪端可能有对数奇异，不能直接宣称端点导数有限；非负的积分和 ℓ(0)=0 保证上述不定下端积分的正确意义。完整参考输出信息为 I(R:B_t)=2S(ρ)−ℓ_t，所以这正是此前响应面积/窗口研究所用的信息流。

时间归一化必须明确：若改用 s=−ln(1−4p/3)=4t，则 dℓ/ds=(1/4)ΣJ，相应每位置响应 κ_j(s)=(1/4)Σ_aJ_{j,a}(s)。面积保持相同，不能把两个时间参数下的瞬时系数直接混用。

式 (D84) 也可由单位置噪声参数下的泄漏凹性验证：固定其他位置，t 关于该位置的仿射渠道参数 p 是凸函数，故 ℓ(p) 凹；pℓ'(p)≤ℓ(p)−ℓ(0) 与 (D84) 相同。这是一般熵结构与实际 Pauli 生成元的结合，不是额外假定的经验规律。

**剩余缺口。** (D86)、(D90) 控制了真实响应的总预算与来源，却还没有把净联合收益与可回收局部比较联系起来。输出 Pauli 的分支并不保持先前 singlet 输入过滤正规形；任何把它用于有限信用和跨块优化的结论，都须重新建立相应比较，不能自动继承置换探针的树定理。

