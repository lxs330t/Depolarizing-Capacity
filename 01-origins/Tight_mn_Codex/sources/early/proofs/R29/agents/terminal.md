# D：终端余额、证书守恒与联合近最优性的稳定性

2026-10-24，Round 29。对象为实际独立退极化噪声、完整 singlet 输入及完整参考；所有熵以 2 为底。本文件不证明新的 G_n 尾界。新增内容是一个证书的精确消去恒等式，以及 R27 的带实际旁观信道版本；后者给出联合近最优输入在廉价真实条件化下的稳定性。

## 1 文献阅读与适用范围

先检索了量子停止仪器、摊销信息量、带量子记忆的势函数、条件熵累计及凸包方法，采用一手原文。

1. Winter–Yang, *Potential Capacities of Quantum Channels*, [1505.00907v5](https://arxiv.org/html/1505.00907v5)。读取 §I–III 的定义/上下文增益讨论和全文结构；没有逐行重新审定其容量界。所学限制：将任意旁观信道加入优化，通常把困难提升为 potential capacity，不能把增加记忆当作简化。
2. Wilde, *Entanglement-of-formation potentials for feedback-assisted classical communication and randomness distillation*, [2610.04831v1](https://arxiv.org/html/2610.04831v1)。仔细读取 §3、Lemma 4.1、Theorem 4.2 的纯态/混态部分、§4.3 累计。证明核心是保留实验室间的纠缠势，混态分解标签引入的输入/输出两项必须共同比较。这是经典反馈辅助经典容量及随机性蒸馏定理，不能移植其操作结论来求本题量子容量。
3. Metger–Fawzi–Sutter–Renner, *Generalised Entropy Accumulation*, [CMP 原文](https://link.springer.com/article/10.1007/s00220-024-05121-4)。读取引言证明概览的非信号条件、扩展 Uhlmann、Rényi 链式规则与对称化去正则化步骤；未审定整篇。其累计需要已建立的完整局部 tradeoff；不能把 EAT 当作本题 signed score 比较的替代。原文还明确区分了带错误条件系统/带正则化的无效链式规则与真正可用的局部界。
4. Shirokov, *Entropy reduction of quantum measurements*, [1011.3127](https://arxiv.org/abs/1011.3127)。本轮仅复核摘要和 R27/上一轮已使用的有限维高效测量恒等式，不声称本轮精读全文。

上述文献带来的有效方向是：累计应作用于一个有闭合一步不等式的共同势函数；若一步仍含未知的优化上下文，停止规则并不消除困难。

## 2 定义与共同模型

令 K=K_n，a=max_rho t_K(rho)，b=max_tau t_(K tensor K)(tau)，其中联合域为 A_n tensor A_n。记

\[
t_F(\rho)=2S(F\rho)-2S(F^c\rho)-S(\rho),\qquad
g(\tau)=t_{K\otimes K}(\tau)-2a.
\]

对实际块局域的有限仪器树 T，叶输入/信道/概率为 (omega_h,F_1h tensor F_2h,q_h)，且

\[
t_{K\otimes K}(\tau)
=\sum_hq_ht_{F_{1h}\otimes F_{2h}}(\omega_h)-P_T,
\quad P_T=I(R:H)+2I(R:H\mid B_1B_2)\ge0.
\tag{D.1}
\]

R 是原输入的完整纯化。分支必须为真实同一实验的规范分支，不能免费重置噪声。对每个分支选择局部输入 sigma_ih，以及合法根 singlet 比较态 zeta_ih。

\[
c_{ih}=t_{F_{ih}}(\sigma_{ih})-t_{F_{ih}}(\omega_{ih}),
\quad d_{ih}=t_{F_{ih}}(\sigma_{ih})-t_K(\zeta_{ih}).
\]

可用比较界给出 e_ih>=d_ih。允许 d_ih 为负；e_ih 通常取非负上界。定义比较松弛 s_ih=e_ih-d_ih>=0。

\[
E_T=\sum_hq_h(e_{1h}+e_{2h}),
\]
\[
U_T=\sum_hq_h[\Xi_h-c_{1h}-c_{2h}]-P_T,
\quad
\Xi_h=t_{F_{1h}\otimes F_{2h}}(\omega_h)
-t_{F_{1h}}(\omega_{1h})-t_{F_{2h}}(\omega_{2h}).
\]

## 3 定理 D1：证书的精确消去与松弛分解

**恒等式。** 对上述同一实验，

\[
\boxed{
E_T+U_T
=t_{K\otimes K}(\tau)
-\sum_hq_h[t_K(\zeta_{1h})+t_K(\zeta_{2h})]
+\sum_hq_h(s_{1h}+s_{2h}).
}
\tag{D.2}
\]

因而

\[
\boxed{
E_T+U_T-g(\tau)
=\sum_hq_h\big[(a-t_K(\zeta_{1h}))+(a-t_K(\zeta_{2h}))
+s_{1h}+s_{2h}\big]\ge0.
}
\tag{D.3}
\]

证明：逐支代入 c 的定义，得到

\[
\Xi_h-c_{1h}-c_{2h}
=t_{F_{1h}\otimes F_{2h}}(\omega_h)
-t_{F_{1h}}(\sigma_{1h})-t_{F_{2h}}(\sigma_{2h}).
\]

再由 e_ih=t_Fih(sigma_ih)-t_K(zeta_ih)+s_ih，分支 sigma 得分逐项消去；最后应用 D.1。减去 t_joint(root)-2a 就得 D.3。

**含义。** 对精确差额 e=d，instrument、P_T 和中间分支比较输入 sigma 从总证书中完全消去。它们仍可用于构造 zeta，但不能凭历史深度、记录信息界或提取曲率的名称独立改善证书。真正的新增数学约束是一个高质量的根局部比较态选择定理，以及可控的比较松弛。

这不是证明路线不可能。它给出一种排错方法：若某论证声称只由 P_T>=0、已知支付和更长历史推出一个更小的 E+U，而没有证明 zeta 的质量或松弛改善，必然遗漏了抵消项。

## 4 定理 D2：任意有限真实树的 Bellman 恒等式

令每个节点 v 的产品信道为 F_1v tensor F_2v，输入为 omega_v，局部最优值为 a_iv=max t_Fiv。定义

\[
g_v=t_{F_{1v}\otimes F_{2v}}(\omega_v)-a_{1v}-a_{2v}.
\]

节点 v 的下一步实际 instrument 有子节点 w，条件概率 q_(w|v)，价格 P_v。定义局部最优值漂移

\[
D_v=\sum_{w\succ v}q_{w|v}(a_{1w}+a_{2w})-(a_{1v}+a_{2v}).
\]

D.1 的条件版本直接给

\[
\boxed{g_v=\sum_{w\succ v}q_{w|v}g_w+D_v-P_v.}
\tag{D.4}
\]

设 q_v 是到达 v 的概率。有限树反复代入得到

\[
\boxed{
g_{\rm root}=\sum_{h\in\mathrm{leaf}}q_hg_h
+\sum_{v\in\mathrm{internal}}q_v(D_v-P_v).
}
\tag{D.5}
\]

其中漂移自行望远镜化：

\[
\sum_vq_vD_v
=\sum_hq_h(a_{1h}+a_{2h})-(a_{1,\rm root}+a_{2,\rm root}).
\tag{D.6}
\]

价格也满足 P_T=sum_v q_vP_v。证明可从逐节点 D.1 的得分望远镜直接得到，不需要假定记录 Shannon 熵有限（本节树有限）。

**禁止的推论。** D.5 中 g_h 是改变后分支信道的净收益，通常不等于原 K_n 的 G_n。丢弃所有失败叶、用原来的 a_n 免费代替分支最优值、或只保留 -P_v 而忽略 D_v，都会破坏等式。

## 5 定理 D3：R27 比较的旁观信道稳定版本

这里的前提是 R27 已核查的实际分支/低自旋补全结构；本节检查并写出其可带一个实际旁观信道的完整证明。

令 J:Z->B_Z 为任意固定有限维信道，环境 E_Z 保留。F 是 K_n 真实环境中只作用 k 个物理位置 C 的任意高效规范分支。则对每个分支输入 omega_(A Z)，存在明确的合法根比较态 zeta_(A_n Z)，使

\[
\boxed{
t_{F\otimes J}(\omega)
\le t_{K_n\otimes J}(\zeta)+C_k,
\qquad C_k\le3k+11\log_2(k+1).
}
\tag{D.7}
\]

因此，若 A(F,J)=max_omega t_(F tensor J)(omega)，则

\[
\boxed{A(F,J)\le A(K_n,J)+C_k.}
\tag{D.8}
\]

**注意量词。** 右侧是保留同一旁观信道后的联合最优值。没有证明 A(F,J)<=a_n+C_k，也没有赋予免费量子辅助输入。这与此前完整记忆提升的障碍相容。

### 5.1 先移走 k 个被修改的输出，付 3k

令 X 为 n-k 个剩余物理 spins。R27 规范嵌入将 omega 送到 sigma_(X C Z)，在 X 上为原噪声，在 C 上为某局部信道，在 Z 上为 J。Bob 数据处理允许先将 C 保留为无噪声输出以作上界。

设 R 完全纯化 sigma_(X C Z)，旧输入 sigma_(X Z) 的完整参考为 RC。写 B_0=B_X B_Z，E_0=E_X E_Z。同一纯态给

\[
\begin{aligned}
&t_{(N_X\otimes J)\otimes\mathrm{id}_C}(\sigma_{XCZ})
-t_{N_X\otimes J}(\sigma_{XZ})\\
&=2S(C\mid B_0)+S(C\mid R)\le3k.
\end{aligned}
\tag{D.9}
\]

E_0 的熵严格相消；Z 的大小、与 X 的纠缠均未进入常数。

### 5.2 只 twirl X，旁观输入保留在重数态中

剩余 X 的支持仍位于低自旋扇区 s<=k/2。集体 SU(2) twirl 只作用 X，得到

\[
\bar\sigma_{XZ}
=\bigoplus_s v_s\,\xi_{M_{m,s}Z}\otimes I_{V_s}/r_s,
\quad r_s=2s+1,
\tag{D.10}
\]

其中 m=n-k。令 chi_A=S(bar sigma)-S(sigma)。去扇区相干及载体混合的熵代价满足

\[
\chi_A\le H(v)+2\sum_sv_s\log_2r_s.
\tag{D.11}
\]

证明与 R27 一致：投影自旋标签造成的熵增加不超过 H(v)；每个 V_s 载体被完全混合，条件熵界 S(V_s|M_s Z)>=-log r_s 给至多 2log r_s。这里把 Z 保留在条件系统中，界不变。

N_X tensor J 对 X 的共同旋转保持协变，因为 J 不作用 X。群 ensemble 的输入、Bob、环境分量各自等熵。Holevo 数据处理因此给

\[
t(\sigma)\le t(\bar\sigma)+3\chi_A.
\tag{D.12}
\]

对 D.10 的正交扇区 ensemble，输入 Holevo=H(v)，Bob/环境 Holevo 都不超过 H(v)，从而

\[
t(\bar\sigma)
\le\sum_sv_st_{N_X\otimes J}(\xi_{M_sZ}\otimes I/r_s)+H(v).
\tag{D.13}
\]

### 5.3 实际载体补全仍然满足所需独立性

取 R 纯化 xi_(M_s Z)，添加载体 T，与旧 V_s 形成固定 singlet。此时 RT=R tensor I_T/r_s，所以 R27 载体补全恒等式可以应用于旧系统 XZ、旧信道 N_X tensor J，以及实际新增载体噪声 N_T。

因此得到合法 zeta_s 属于 A_(m+2s) tensor Z，满足

\[
t_{N_X\otimes J}(\xi_{M_sZ}\otimes I/r_s)
\le t_{K_{m+2s}\otimes J}(\zeta_s)+\log_2r_s.
\tag{D.14}
\]

新增载体也承受实际噪声。再加 (k-2s)/2 个固定纯 singlet 对，使第一块长度回到 n；其逻辑参考独立，乘积得分贡献为零。

结合 D.9–D.14 得

\[
t_{F\otimes J}(\omega)
\le\sum_sv_st_{K_n\otimes J}(\zeta_s)
+3k+4H(v)+7\sum_sv_s\log_2r_s.
\tag{D.15}
\]

选择得分最高的明确 zeta_s，并由 Gibbs 变分界

\[
4H(v)+7\sum_sv_s\log_2r_s
\le4\log_2\sum_s r_s^{7/4}
\le11\log_2(k+1),
\]

证明 D.7–D.8。

## 6 推论 D4：联合近最优性也在廉价真实条件化下稳定

对两个块的叶分支，各自为成功保像信道或 k_i 位点失败分支的输入酉重参数化。记

\[
\beta_h:=\max_\omega t_{F_{1h}\otimes F_{2h}}(\omega).
\]

先对第一块应用 D.8（第二块作为旁观信道），再对第二块应用，得到

\[
\boxed{\beta_h\le b_n+e_{1h}+e_{2h}.}
\tag{D.16}
\]

成功保像分支的 e=0；首次失败分支的 e<=C_k。所有过去成功滤波的可逆输入酉都由重新优化吸收，与上一轮极分解证明相同。

令联合根输入缺口与分支缺口分别为

\[
\epsilon_{12}=b_n-t_{K_n\otimes K_n}(\tau),
\quad
\Delta_h=\beta_h-t_{F_{1h}\otimes F_{2h}}(\omega_h)\ge0.
\]

D.1 给出严格恒等式

\[
\sum_hq_h\Delta_h+P_T
=\sum_hq_h\beta_h-t_{K_n\otimes K_n}(\tau).
\]

代入 D.16：

\[
\boxed{
\sum_hq_h\Delta_h+P_T
\le\epsilon_{12}+\sum_hq_h(e_{1h}+e_{2h}).
}
\tag{D.17}
\]

对两块首次失败停止且所有支持不超过 k 的历史，

\[
\boxed{P_T\le\epsilon_{12}+2C_k.}
\tag{D.18}
\]

精确联合优化器有 epsilon12=0。即使两个边缘各自有广延亏损，真实联合价格依然只有受控的支撑成本。这说明：在这一类廉价历史上，不能期待通过产生广延 P_T 单独支付真实最大化输入的广延联合相互作用；若有这样的贡献，局部信用或另一种结构性余额控制不可少。

D.17 不是 G_n 界，因为右侧使用 b_n 来衡量近最优性，且叶 joint optimizer gap beta_h 仍含实际上下文。其用途是研究最大化输入必须满足的必要条件，以及排查把价差支付误作联合容量消失的论证。

还可保留 D.7 的构造性，而不只使用 beta_h。对每个叶输入，逐块补全给出明确的联合根比较态 Z_h 属于 A_n tensor A_n，满足 t_joint,h(omega_h)<=t_(K tensor K)(Z_h)+e1h+e2h。由 D.1，直接得到

\[
\boxed{
\sum_hq_h[b_n-t_{K_n\otimes K_n}(Z_h)]+P_T
\le\epsilon_{12}+\sum_hq_h(e_{1h}+e_{2h}).
}
\tag{D.18a}
\]

Z_h 的构造可保留任意跨块纠缠，不能将其当作两个局部 zeta 的乘积。对任意 gamma>0，Markov 不等式还给

\[
\Pr_h\{b_n-t_{K_n\otimes K_n}(Z_h)\ge\gamma\}
\le\frac{\epsilon_{12}+\sum_hq_h(e_{1h}+e_{2h})}{\gamma}.
\tag{D.18b}
\]

上述都是按实际概率加权的稳定性。它们不排除一个稀有叶给出显著的外部局部比较改善；外部优化可以选取该比较态而不要求原协议以高概率制备它。因而不能从平均熵减少至多 4 bit 推断所有可选局部比较信用至多 O(1)。

## 7 停止历史的有效极限与不能省略的终端

固定有限 n 时，若第 j 步全成功后失败效应满足 D_f,j>=a_j I，则生存概率

\[
s_{T+1}\le\prod_{j=1}^T(1-a_j)
\le\exp\left(-\sum_{j=1}^Ta_j\right).
\tag{D.19}
\]

若 sum a_j=∞，第一次失败几乎必然发生。若 sum a_j<∞，则没有理由删除全成功极限叶。给定 a_j 的显式公式，D.19 可用于选取有限 T 控制丢弃的存活质量；无需数值扫历史。

固定 n 下所有输入、Bob、原环境维数有限；单个分支 t 的绝对值有统一有限界，例如 |t|<=3log d_A。故终端质量 s_T->0 时，得分尾项绝对值<=3s_Tlog d_A->0，有限树 D.1/D.5 可取极限。与参考的互信息/条件互信息可用有限维 R 的条件熵连续性取极限，不需要 H(H)<∞。

此处并没有得到跨 n 的统一尾界。若 n 同时增长，仍须给出 s_T(n)log d_n 的有效控制。更重要的是，第一次失败几乎必然发生，只表示残差进入失败叶，并不说明失败叶的 U_T 变小。

## 8 有效 dyadic 累计究竟要求什么

若真正从 D.2 的比较态选择推出 G_N<=B_N(p)，其中 B_N 为显式非负上界，则

\[
T_G(n,p)\le\sum_{j\ge0}\frac{B_{2^jn}(p)}{2^{j+1}n}.
\tag{D.20}
\]

仅 B_N=o(N) 不够保证这个上界级数收敛。例：B_N=N/log_2(N+2) 是显式次线性，但沿 dyadic 的归一化项相当于 1/(j+log n)，发散。这里不是构造实际 G_N 的反例；只是核查拟议上界是否足以累计。

可接受的交付应是 B_N 本身及一个显式余尾控制函数 J(n,epsilon)，满足

\[
\sum_{j\ge J(n,\epsilon)}\frac{B_{2^jn}(p)}{2^{j+1}n}\le\epsilon,
\]

且总右侧随 n 有效消失。这个模数必须来自实际选择定理或全局势函数，不来自定性容量极限。

## 9 对共同主线的最终建议

新的正面结果 D.17 表明，联合近最优输入在实际局部条件化下也具有稳定性。新的审查恒等式 D.2 则说明历史仪器不能凭自身改善根比较证书。

最值得主攻的对象因而是：在满足联合近最优性必要条件的输入上，真实加权误差关系能否选出可竞争的根局部比较 ensemble，并使平均比较松弛及剩余 joint advantage 具有独立的显式上界。应保留实际第二信道，不提升为免费任意记忆常数。

对任意候选定理，首先计算 D.2 的右侧：它究竟改善了根比较态的平均得分，还是只把 g 搬到了分支信道/记录中。若是后者，应立即换机制，不投入更深历史或更多数值包络。

## 10 后续核查：真实交叉边界增量的稳定性与剩余障碍

以下响应主控新问题，不引入新信道或免费记忆。先对第一块施加实际 K，令其输出为 B1E1；第二块实际信道记为 L（本题 L=K_n）。定义

\[
\theta_L(\tau)
=2S(B_2\mid B_1)-2S(E_2\mid E_1)
-S(A_2\mid B_1E_1).
\tag{D.21}
\]

第一块 Stinespring 等距保持条件输入熵，所以

\[
t_{K\otimes L}(\tau)=t_K(\tau_1)+\theta_L(\tau),
\qquad \theta_L(\tau)-t_L(\tau_2)=\Xi_{K,L}(\tau).
\tag{D.22}
\]

### 10.1 一块仪器产生的精确边界转向项

只在第二块的真实环境上实施有限高效仪器树，记叶输入 tau_h、分支 F_h、记录 H。由于输入侧诱导仪器 trace-preserving，第一块后验满足

\[
\tau_1=\sum_hq_h\tau_{1h}.
\]

对这个准备 ensemble，定义第一块的 signed steering 曲率

\[
M_K(H):=t_K(\tau_1)-\sum_hq_ht_K(\tau_{1h})
=2I(B_1:H)-2I(E_1:H)-I(B_1E_1:H).
\tag{D.23}
\]

证明：将 t 的三个熵分别作 ensemble 展开，输入 Holevo I(A1:H) 经实际等距等于 I(B1E1:H)。全部信息量来自同一个真实分支 ensemble。

联合得分匹配与 D.22 给出

\[
\boxed{\theta_L(\tau)
=\sum_hq_h\theta_{F_h}(\tau_h)-P_T-M_K(H).}
\tag{D.24}
\]

其中 theta_Fh 仍以第一块的实际 B1E1 为交叉边界。不能将 M_K 丢掉，也不能默认其有利符号。

令 chi=I(B1E1:H)=I(A1:H)。由 Holevo 数据处理，I(B1:H),I(E1:H) 都在 [0,chi]，所以

\[
\boxed{-3\chi\le M_K(H)\le\chi.}
\tag{D.25}
\]

若为上一轮首次失败即停止的仪器族，完整第二块参考可取 RA1，故

\[
\chi=I(A_1:H)\le I(RA_1:H)\le2.
\tag{D.26}
\]

结合 D.17 的单块改动版本，对近联合最优根输入得到

\[
\boxed{
-6\le\sum_hq_h\theta_{F_h}(\tau_h)-\theta_K(\tau)
\le\epsilon_{12}+\bar e+2,
\quad \bar e=\sum_hq_he_h\le C_k.
}
\tag{D.27}
\]

这是一条非平凡必要条件：联合近最优输入的真实交叉边界增量，在这一类廉价实际条件化下平均只改变常数规模，即使其两个局部边缘远离最优。它不要求 theta 的大小事先受控。

### 10.2 保留 Schur 补全 ensemble 可回到同一物理边界类

D.7 的证明在挑选最高得分扇区之前给出更细的 ensemble 版本 D.15。保留这些扇区比较态，记为 Z_(h,s) 属于 A_n tensor A_n，权重 Q_(h,s)=q_h v_(s|h)。这些操作仅改造第二块，因而

\[
\sum_s v_{s|h}(Z_{h,s})_1=\tau_{1h},
\qquad \sum_{h,s}Q_{h,s}(Z_{h,s})_1=\tau_1.
\tag{D.28}
\]

证明：规范嵌入、丢弃第二块 C、第二块 twirl 都是第二块上的 trace-preserving 操作；按自旋扇区取条件 ensemble 时其平均 spectator 边缘不变。随后添加载体 singlet 和纯对也不改变 spectator 边缘。

成功保像叶不需新增扇区标签；失败叶至多 k_h+1 个标签。令 Z=(H,S)，则

\[
\chi_Z=I(A_1:HS)
\le2+\sum_{h\in\mathrm{fail}}q_h\log_2(k_h+1).
\tag{D.29}
\]

此处 H 的两比特界只用于此前的首次失败族，S 的项是实际 Schur 标签成本。

定义 delta_joint=Σ_(h,s)Q t_KK(Z_hs)-t_KK(tau)。D.1/D.15 和联合近最优性分别给

\[
P_T-\bar e\le\delta_{\rm joint}\le\epsilon_{12}.
\tag{D.30}
\]

用 D.23 的 Z-label 版本展开第一块准备 ensemble，得到

\[
\boxed{
P_T-\bar e-3\chi_Z
\le\sum_{h,s}Q_{h,s}\theta_K(Z_{h,s})-\theta_K(\tau)
\le\epsilon_{12}+\chi_Z.
}
\tag{D.31}
\]

这是一个保持两块实际噪声和完整 singlet 域的条件增量返回关系；代价不含 n。它不能免费变成严格长度 reduction：Z_hs 仍在同一 A_n tensor A_n 中，且可保留完整跨块纠缠。

### 10.3 为什么这些必要条件仍不支付交叉 CMI 余额

令 M=B1E1。定义同一记忆条件下的第二信道得分

\[
T_L(A_2\mid M)
=2S(B_2\mid M)-2S(E_2\mid M)-S(A_2\mid M).
\]

链式法则严格给

\[
\boxed{\theta_L=T_L(A_2\mid M)
+2[I(B_2:E_1\mid B_1)-I(E_2:B_1\mid E_1)].}
\tag{D.32}
\]

因此，同记忆完整比较即使控制 T_L，仍留下物理 crossed-CMI 差。D.24/D.31 只是将这个差及局部项一起运送到实际分支或合法返回输入。它们没有比较该差与根局部信用；D.2 的消去再次表明，这个比较不能仅由历史价格构造获得。

对精确联合优化器，最终需要

\[
\theta_K(\tau)\le a_n+[a_n-t_K(\tau_1)]+\text{显式余量}.
\tag{D.33}
\]

减去右侧的两个已知得分项，D.33 恰是 G_n 上界。因此若把 D.33 本身命名为“边界势函数定理”，但不给出新的真实算子比较，就仍是重述目标。

真正待增补的结构必须是下述二者之一：真实加权 K_n 为 crossed-CMI 正差提供一组可付费的检验见证；或证明未被这些见证捕获的部分必然产生可构造的根局部比较信用。D.27/D.31 可作为这些候选见证必须遵守的近联合最优性约束，却不能单独替代该新比较关系。

## 11 与 B 的 balanced 实际仪器合并：二阶匹配的联合与边界稳定性

本节的仪器构造来自 physical29；以下独立给出累计及近联合最优性/交叉边界推论。它比旧单成功分支的线性失败概率具有实质改进：信号的对称弱测量响应与失败成本同为二阶。

### 11.1 实际三值仪器与逐步记录界

在物理 k 位点上取 SU(2)-不变 Hermitian 算子 X，逻辑限制的范数为 x，浴右乘重构为 T_X，满足 (I tensor T_X)W=WX。取

\[
M\ge\|T_X\|,\qquad M>x,\qquad
c=(1+\varepsilon^2M^2)^{-1/2},\quad0<\varepsilon x<1.
\]

实际环境 Kraus 算子为

\[
A_\pm=\frac c{\sqrt2}(I\pm\varepsilon T_X),\qquad
A_f=\big[I-c^2(I+\varepsilon^2T_X^\dagger T_X)\big]^{1/2}.
\tag{D.34}
\]

其两个成功规范信道仍为 K（或同一合法输入酉重参数化）。失败输入效应与概率为

\[
D_f=c^2\varepsilon^2(M^2I-X^2),\qquad
\eta=\operatorname{Tr}\rho D_f.
\tag{D.35}
\]

令

\[
v=\frac{\varepsilon^2M^2}{1+\varepsilon^2M^2},\quad
\Gamma=\frac{M^2}{M^2-x^2},\quad
y=\frac{2\varepsilon x}{1+\varepsilon^2x^2}.
\]

则 eta>=v/Gamma，eta<=v。先保留成功/失败标志，成功时再保留二值符号。前者由稀薄记录界至多 v h2(eta/v)。成功后的有效二值 POVM 是

\[
E_\pm=\frac12\left[I\pm\frac{2\varepsilon X}{I+\varepsilon^2X^2}\right],
\qquad\left\|\frac{2\varepsilon X}{I+\varepsilon^2X^2}\right\|\le y.
\]

对任意参考，二值记录互信息至多 phi(y)=1-h2((1+y)/2)：将 E_± 写成强度 y 的某二值 POVM 后接独立翻转概率 (1-y)/2 的二元对称信道，便有 H(sign|reference)>=h2((1-y)/2)，而 H(sign)<=1。

于是

\[
I(\text{full reference}:\{+, -, f\})
\le v h_2(\eta/v)+(1-\eta)\phi(y).
\tag{D.36}
\]

函数 h2(t)/t 单调递减，故第一项/eta<=Gamma h2(1/Gamma)。由 phi(y)<=y²（其幂级数系数非负、总和 phi(1)=1），以及

\[
1-\eta\le\frac{1+\varepsilon^2x^2}{1+\varepsilon^2M^2},
\]

第二项/eta 至多

\[
\frac{4x^2}{(M^2-x^2)(1+\varepsilon^2x^2)}
\le4(\Gamma-1).
\]

因此有完全显式的单步界

\[
\boxed{I(\text{full reference}:\{+,-,f\})\le\kappa(\Gamma)\eta,\quad
\kappa(\Gamma)=\Gamma h_2(1/\Gamma)+4(\Gamma-1).}
\tag{D.37}
\]

取实际上界 M=r_p^k||X_phys||，则 M>=3x，Gamma<=9/8。kappa 随 Gamma 单调递增，因而

\[
\kappa(\Gamma)\le\kappa_*:=\frac98h_2(8/9)+\frac12<2.
\tag{D.38}
\]

这里不声称最优常数；更粗的独立检查给 kappa*<=13/8，已经足够累计。

### 11.2 有任意多成功分叉的首次失败停止树

每个到达节点 v 可依据既往 ± 记录选择实际 X_v、k_v、eps_v。两成功分支均继续，第一次失败后停止。对固定有限深度，链式法则与 D.37 给

\[
I(R:H_T)\le\sum_vq_v\kappa(\Gamma_v)\eta_v
\le\kappa_*\sum_vq_v\eta_v.
\]

由于第一次失败事件互不相交，最后一和恰为总失败概率 f_T，故

\[
\boxed{I(R:H_T)\le\kappa_* f_T.}
\tag{D.39}
\]

它不含成功路径数、历史深度或记录 Shannon 熵。可逆成功输入乘积的极分解仍将过去全部成功吸收入输入酉；所以任一首次失败叶只支付最后一次失败涉及的 k_v 个物理位点，不能按访问位置并集收费。

### 11.3 联合最优性支付也与失败质量匹配

只在第二块实施上述树。每个全成功叶 joint 最大值仍为 b_n；第一次失败叶的 joint 最大值由 D.8 至多 b_n+C_(k_h)。记

\[
\bar e_T=\sum_{h\in\mathrm{fail}}q_h C_{k_h}.
\]

令 Delta_h 为实际叶输入相对于其 joint 最大值的缺口，则 D.1 严格给

\[
\boxed{\sum_hq_h\Delta_h+P_T\le\epsilon_{12}+\bar e_T.}
\tag{D.40}
\]

特别是单步平衡弱仪器，

\[
\boxed{\sum_zq_z\Delta_z+P\le\epsilon_{12}+\eta C_k.}
\tag{D.41}
\]

若 k_h<=k，联合完整价格 W_T=P_T+I(R:H_T) 满足

\[
\boxed{\sum_hq_h\Delta_h+W_T
\le\epsilon_{12}+(C_k+\kappa_*)f_T.}
\tag{D.42}
\]

若两块都实施各自的首次失败树，右侧将两个块的失败质量成本及记录成本分别相加即可；第二块条件于第一块记录使用 D.37，必须保留条件后验的完整参考。

### 11.4 同一物理交叉边界的二阶平均稳定性

D.23–D.24 对平衡树仍精确成立；D.39 给 chi=I(A1:H_T)<=kappa* f_T。因此

\[
\boxed{-3\kappa_*f_T
\le\sum_hq_h\theta_{F_h}(\tau_h)-\theta_K(\tau)
\le\epsilon_{12}+(C_k+\kappa_*)f_T.}
\tag{D.43}
\]

对精确 joint 优化器与单个弱步骤，eta=O(eps²)，所以平均 crossed increment 的改变也是 O(eps²)，成本与熵响应阶数一致。

保留 Schur 返回 ensemble 后，令 Z=(H,S)，D.28 的 spectator 边缘守恒仍成立，且

\[
\chi_Z\le\kappa_*f_T
+\sum_{h\in\mathrm{fail}}q_h\log_2(k_h+1)
\le[\kappa_*+\log_2(k+1)]f_T.
\tag{D.44}
\]

返回到同一实际 K_n tensor K_n 输入类的比较态因此满足

\[
\boxed{P_T-\bar e_T-3\chi_Z
\le\sum_{h,s}Q_{h,s}\theta_K(Z_{h,s})-\theta_K(\tau)
\le\epsilon_{12}+\chi_Z.}
\tag{D.45}
\]

这是一条真实、全块长、保留完整参考的二阶匹配 closure。它没有简化条件量子态，也没有控制 crossed-CMI 差的绝对值。下一步若要推出 G_n 尾界，仍需证明同一实际平衡方向如何产生根局部比较信用；D.2 的证书消去与 D.32 的物理 crossed-CMI 障碍均未消失。

## 12 平衡检验给联合优化器的显式正二次约束

本节把 D.41 在 eps->0 时展开，得到一个可直接作用于同一物理误差方向的必要约束；不假设输入 tau 满秩，也不引入统一输入最小谱。

设 tau 是 t_(K_n tensor K_n) 的精确最大化输入，R 为其 Schmidt 支撑上的完整纯化。令 F=K_n tensor K_n，B=B1B2，E=E1E2，实际纯输出为 Omega_(RBE)。第二块上使用 D.34 的平衡仪器。将 X 视为第二块合法输入上的 Hermitian 算子，并记

\[
\mu=\operatorname{Tr}\tau X,\qquad
\nu=\operatorname{Tr}\tau X^2,\qquad
m=M^2-\nu>0.
\]

令 psi_(RA) 为输入纯化、rho_(RB)=(id_R tensor F)(psi)，对 Y=R,B,RB 定义

\[
J_{RB}=(\mathrm{id}_R\otimes F)
\big[(I_R\otimes X)\psi+\psi(I_R\otimes X)\big],
\qquad \dot\rho_{RB}=J_{RB}-2\mu\rho_{RB},
\tag{D.46}
\]

其 R、B 边缘给 dot rho_R、dot rho_B。两个成功后验满足

\[
\rho_{Y,\pm}=\rho_Y\pm\varepsilon\dot\rho_Y+O(\varepsilon^2).
\tag{D.47}
\]

实际失败 Kraus 的形状严格不依赖 eps：

\[
A_f=c\varepsilon Q,\qquad Q=\sqrt{M^2I-T_X^\dagger T_X}.
\]

因此 eta=c²eps²m，且归一化失败态

\[
\rho_{RB,f}=\frac1m\operatorname{Tr}_E
\big[(I_{RB}\otimes Q)\Omega(I_{RB}\otimes Q)\big]
\tag{D.48}
\]

严格不依赖 eps。R、B 边缘亦如此。

### 12.1 边界输入仍有合法的输出 Taylor 展开

实际 K_n 的 Choi 正定下界给 CP-order K_n>=beta Tr(.)I_B，beta=(2p/3)^n。故 F>=beta²Tr(.)I_B，并对任意输入纯化有

\[
\rho_{RB}\succeq\beta^2\rho_R\otimes I_B.
\tag{D.49}
\]

R 已限制在 rho_R 的支撑上，所以 rho_R、rho_B、rho_RB 都在各自所用空间正定。这只是固定 n 的 Taylor 正则性，不将 beta 的指数小下界代入最终常数。任何输入秩都被覆盖。

### 12.2 联合价格的精确相对熵分解

环境 instrument trace-preserving，所以 rho_RB 与其边缘是所有记录分支的平均。Holevo 恒等式给

\[
\begin{aligned}
P&=I(R:H)+2[I(RB:H)-I(B:H)]\\
&=\sum_zq_z\big[D(\rho_{R,z}\|\rho_R)
+2D(\rho_{RB,z}\|\rho_{RB})
-2D(\rho_{B,z}\|\rho_B)\big].
\end{aligned}
\tag{D.50}
\]

每个括号都非负，因为 D_R>=0 且 D_RB>=D_B。

固定 n、固定 X 时，D(rho_Y±||rho_Y)=eps² Q_(rho_Y)(dot rho_Y)/(2ln2)+o(eps²)。由 D.47–D.50，

\[
\begin{aligned}
\lim_{\varepsilon\to0}\frac P{\varepsilon^2}
={}&\frac{Q_{\rho_R}(\dot\rho_R)
+2Q_{\rho_{RB}}(\dot\rho_{RB})-2Q_{\rho_B}(\dot\rho_B)}{2\ln2}\\
&+m\big[D(\rho_{R,f}\|\rho_R)
+2D(\rho_{RB,f}\|\rho_{RB})
-2D(\rho_{B,f}\|\rho_B)\big].
\end{aligned}
\tag{D.51}
\]

两个右侧大项均非负。二次型的非负性由相对熵 DPI 在 rho±epsilon dot rho 处二阶展开给 Q_RB>=Q_B。

### 12.3 优化器满足的实际物理检验约束

对精确 joint 最大化输入，D.41 给 P<=eta C_k=c²eps²mC_k。故

\[
\boxed{
\begin{aligned}
&\frac{Q_{\rho_R}(\dot\rho_R)
+2[Q_{\rho_{RB}}(\dot\rho_{RB})-Q_{\rho_B}(\dot\rho_B)]}{2\ln2}\\
&\quad+m\big[D(\rho_{R,f}\|\rho_R)
+2[D(\rho_{RB,f}\|\rho_{RB})-D(\rho_{B,f}\|\rho_B)]\big]
\le m C_k.
\end{aligned}
}
\tag{D.52}
\]

该约束来自实际同一个 X、同一个加权浴重构、同一个参考/输出以及真实失败态。它没有把稀有失败态设成根输入，也没有让参考变小。失败项中权重 m 不可忽略；BKM 正项和稀有失败条件散度正项必须一起支付。

这给出了一个可供 A/B/C 使用的非平凡 optimizer 约束：在每个受控物理支持方向上，真实 conditional-Fisher 响应与实际失败态条件散度的总和不能超过显式局部补全成本。它比只知道有限 P 是 O(1) 更直接地匹配同阶熵响应。

局限：D.52 目前仍是所有 joint 最大化输入的必要条件，而不是 G_n 上界。还缺一条实际 K_n 的观测/局部信用定理，把 D.32 中的 crossed-CMI 正差连到 D.52 的正形式，或证明不被这些正形式看见的部分已被根局部比较信用支付。不能从局部二阶必要条件直接宣称全局得分比较。

## 13 同一物理 involution 的 primitive/balanced 两基约束

此段采用 credit29 的共同方向构造，给终端结论一个进一步精确的必要条件。设 X 是实际物理置换 involution 在完整 singlet 上的限制，X²=I（例如任意物理 transposition），且所用支持为 k。实际 K_n 对该置换协变，所以 t_(K tensor K)((I tensor X)tau(I tensor X))=t_(K tensor K)(tau)。

取与 D.34 相同的 c、T_X、A_f，primitive 仪器为

\[
\{cI,\ c\varepsilon T_X,\ A_f\}.
\]

其输入效应都是标量，记录对完整参考独立。两个成功概率为 c²、c²eps²，失败概率 eta=c²eps²(M²-1)。primitive 和 balanced 使用完全相同的失败通道

\[
F_f=\frac{M^2K_n-K_n\circ\operatorname{Ad}_X}{M^2-1},
\tag{D.53}
\]

其 CP 性由实际仪器构造保证；完整互补仍取同一 QW 的规范等距，不能单独在环境上作无权相减。

若 tau 是精确 joint 最大化输入，则 primitive 两个成功输入的 joint 得分都等于 b_n。因此

\[
P_{\rm prim}=\eta[t_{K_n\otimes F_f}(\tau)-b_n]\ge0.
\]

由 D.8 的 joint 比较，

\[
\boxed{0\le t_{K_n\otimes F_f}(\tau)-b_n\le C_k.}
\tag{D.54}
\]

令 q_s=c²(1+eps²)，balanced 的两个成功条件得分平均为 bar t_s。两仪器的失败完全相同，故

\[
P_{\rm bal}-P_{\rm prim}=q_s(\bar t_s-b_n).
\]

两个 balanced 成功输入仍是原联合域的合法输入，得分各自不超过 b_n；再用 P_bal>=0，得到

\[
\boxed{-\frac{\eta C_k}{q_s}
\le\bar t_s-b_n\le0,\qquad
0\le P_{\rm bal}\le P_{\rm prim}\le\eta C_k.}
\tag{D.55}
\]

同一个真实误差方向的 primitive/balanced 基旋转因此把 joint 近最优性、失败通道与成功曲率锁在一个二阶预算内。它适用于所有块长与上述物理置换 involution；不是以 K4 数值作外推。它尚未把局部信用相加与 joint 量比较，所以不推出 G_n 消失。

## 14 物理 involution 的失败通道可由一个显式 Bob 退相干返回

此节结合 audit29/credit29 的直接降解证明，取代通用 Schur 补全以处理这一特定但全块长的真实仪器族。设 U 是 X 对应的 Bob 物理置换 involution，则 K Ad_X=Ad_U K。D.53 可写为

\[
F_f=\frac{M^2\mathrm{id}-\operatorname{Ad}_U}{M^2-1}\circ K,
\qquad
\mathcal D_U=\frac{M^2\mathrm{id}+\operatorname{Ad}_U}{M^2+1}.
\]

因为 Ad_U²=id，直接相乘给

\[
\boxed{K=\mathcal D_U\circ F_f.}
\tag{D.56}
\]

mathcal D_U 是翻转概率 q=1/(M²+1) 的二元 random-unitary 信道。

对任意输入及任意实际旁观信道 J，DPI 给 t_(Ff tensor J)>=t_(K tensor J)。令 sigma_(RBpre) 为降解前实际状态；降解损失的相干信息等于两分量 unitary ensemble 的 Holevo 差 chi_RB-chi_B，介于 0 与 h2(q)。因此

\[
\boxed{0\le t_{F_f\otimes J}(\omega)-t_{K\otimes J}(\omega)
\le e(M):=2h_2\!\left(\frac1{M^2+1}\right).}
\tag{D.57}
\]

注意不能仅由泛用 CMI<=S(E_D) 推此界；一般 CMI 并无这样的上界。这里使用 random-unitary ensemble 的特殊 Holevo 结构。

于是首次失败叶 Ff Ad_V_h 的根比较输入只需取 V_h omega_h V_h†，不需要自旋扇区标签；旁观边缘逐叶保持。所有 C_k 型局部/joint 比较成本在这一物理仪器族中可替换为 e(M_h)。其意义是失败改变量成为显式二元 Bob 退相干，而不仅是改善辅助常数。

由于失败效应 eta I 是标量，单步记录的成功/失败标志对完整参考独立，D.36 的第一项严格为零。于是

\[
I(R:H_v)\le q_{s,v}\phi\left(\frac{2\varepsilon_v}{1+\varepsilon_v^2}\right)
\le\frac{4\eta_v}{(M_v^2-1)(1+\varepsilon_v^2)}
\le\kappa_0\eta_v,
\quad\kappa_0=\frac4{M_0^2-1},
\tag{D.58}
\]

若各节点 M_v>=M0>=3，则 kappa0<=1/2。

现在允许两个实际块之间依历史交替选取操作，并在整个实验第一次失败时停止。每个全成功叶是 K tensor K 的局部输入酉重参数化；每个失败叶仅一块变为上述 Ff。令 f 为失败总概率，则

\[
\boxed{
I(R:H_T)\le\kappa_0 f,
\qquad
\sum_hq_h\Delta_h+P_T
\le\epsilon_{12}+\sum_{h\in\mathrm{fail}}q_he(M_h).
}
\tag{D.59}
\]

这是 joint 支付，允许跨块自适应。若试图分别用于两个局部边缘亏损，仍须处理对方记录造成的 steering；不能把 joint 定理免费当作两个独立局部仪器定理。

对仅改动第二块的情形，D.43–D.45 继续成立，将 bar e 换为 Σfail q e(M_h)，chi_Z<=kappa0 f，不再有 Schur 标签 log(k+1) 项。

## 15 生存预算：为什么廉价首次失败历史不能免费实现全输入混合

设每个节点 v 使用 D.34 的 physical permutation involution，并记

\[
\alpha_v=c_v^2\varepsilon_v^2,
\qquad \eta_v=(M_v^2-1)\alpha_v.
\]

成功返回输入算子为 c_v(I±eps_v X_v)/sqrt2；失败降解回根信道后，返回输入算子为 sqrt(eta_v)I。因此完整返回输入仪器的非选择映射为

\[
\boxed{\Lambda_v(\rho)
=(1-\alpha_v)\rho+\alpha_vX_v\rho X_v.}
\tag{D.60}
\]

设 p_v 为到达节点 v 的概率。第一次失败事件互斥，所以

\[
\boxed{
\sum_vp_v\alpha_v
\le\frac{\sum_vp_v\eta_v}{M_0^2-1}
=\frac f{M_0^2-1}.
}
\tag{D.61}
\]

此结论允许 X、支持、强度与操作块都依历史选择。

### 15.1 任意参考下的实际扰动上界

所有返回态均写在同一根输入物理坐标中。有限树的平均态变化逐节点望远镜化：

\[
\sum_hq_h\rho_{RA,h}-\rho_{RA,0}
=\sum_vp_v\alpha_v
\big[(I_R\otimes X_v)\rho_{RA,v}(I_R\otimes X_v)-\rho_{RA,v}\big].
\]

故由 triangle inequality 和每个括号的 trace norm<=2，

\[
\boxed{\frac12\left\|\sum_hq_h\rho_{RA,h}-\rho_{RA,0}\right\|_1
\le\sum_vp_v\alpha_v\le\frac f{M_0^2-1}.}
\tag{D.62}
\]

整个策略固定后，其非选择返回映射 R_T 是 CPTP；对任意输入参考取上确界得

\[
\boxed{\frac12\|\mathcal R_T-\mathrm{id}\|_\diamond
\le\frac1{M_0^2-1}.}
\tag{D.63}
\]

不能未经证明说整个自适应返回映射是 random-unitary 混合；feedback 可以破坏这种形式。D.62 的望远镜证明不要求这一点。

若输入维数为 d，则完全混合映射 T 与 identity 的半 diamond 距离至少 1-1/d²（以最大纠缠态检验）。因此 R_T 与 T 的半 diamond 距离至少

\[
1-\frac1{d^2}-\frac1{M_0^2-1}.
\tag{D.64}
\]

所以这个低价格首次失败族不能通过加长成功历史，自动完成完整输入的随机化。它仍允许稀有分支给出显著的外部比较信用，二者没有矛盾。

### 15.2 非自适应平均下可精确算出返回 shuffle resolvent

另有一个可精确计算的闭合结构。若每步固定 eps、M，独立抽取 involution，其平均共轭信道为 P，则不区分 ±、只保留继续成功的输入子信道为 S=c²(id+eps² P)，失败返回子信道为 eta id，eta=c²eps²(M²-1)。其 trace hazard 固定且正，故几乎必然首次失败。

无限停止后返回输入信道为绝对收敛的 CP 级数

\[
\begin{aligned}
\mathcal R
&=\eta\sum_{j\ge0}\mathcal S^j
=(M^2-1)(M^2\mathrm{id}-P)^{-1}\\
&=\left(1-\frac1{M^2}\right)
\sum_{\ell\ge0}M^{-2\ell}P^\ell.
\end{aligned}
\tag{D.65}
\]

它与 eps 无关；P 若为实际平均 shuffle，R 就是该 shuffle 的几何 resolvent。平均 shuffle 次数为 1/(M²-1)，而不是随历史深度无限增长。固定单个 X 时 P=Ad_X，D.65 恰为 D.56 的输入版二元退相干 D_q。

这是一个真实终端算子结构，并非 G_n 尾界。它给出了明确的“长历史不等于大有效演化时间”机制，也说明若要利用先前完整群混合结果，必须独立支付额外有效 shuffle 时间，不能从低记录价格推得已经完成混合。

## 16 iid involution 历史的量子记忆安全得分闭合

以下是主控提出、D 独立完整核查的进一步推论。它控制实际返回后验 ensemble 的非线性得分，不适用于外部任意重选的比较输入 sigma。

假定每个活节点独立按同一有限分布 mu 抽取合法物理置换 involution X，所有节点使用相同 eps、M。允许任意有限量子旁观系统 C，所有 X 作用于 A 并在 C 上为恒等。记最大成功深度 T，第一次失败即停止；若 T 步均成功，也以实际返回态结束。f_T=1-q_s^T，q_s=c²(1+eps²)，eta=1-q_s。

### 16.1 有限深度返回通道及实际 shuffle 步数

令 P=Σ_x mu_x Ad_X，S=c²(id+eps²P)。完整非选择返回通道严格为

\[
\boxed{\mathcal R_T=\eta\sum_{j=0}^{T-1}\mathcal S^j+\mathcal S^T.}
\tag{D.66}
\]

因为 S=q_s[(1-p)id+pP]，p=eps²/(1+eps²)，可如下生成其 random-unitary 分解：先抽成功轮数 J，其中 Pr(J=j)=eta q_s^j (0<=j<T)，Pr(J=T)=q_s^T；给定 J=j，再抽 L~Binomial(j,p)；最后独立抽 L 个 mu-distributed 置换，施加其乘积。于是 R_T=Σ_l Pr(L=l)P^l，并且

\[
\begin{aligned}
m_T:=\mathbb E L
&=p\mathbb E J
=p\sum_{j=1}^Tq_s^j\\
&=\frac{pq_s(1-q_s^T)}\eta
=\frac{f_T}{M^2-1}\le m_*:=\frac1{M^2-1}.
\end{aligned}
\tag{D.67}
\]

这里 J 是有效通道分解的时间变量；不以实际详细记录的 Shannon 熵替代此分解熵。

### 16.2 从均值而非随机支配控制分解熵

定义 g(m)=(m+1)log2(m+1)-m log2 m，g(0)=0。任何非负整数随机变量 L，只要均值为 m，均有 H(L)<=g(m)。证明：取具有相同均值的几何分布 G_l=(1+m)^(-1)[m/(1+m)]^l，用 D(P_L||G)>=0 并展开交叉熵即得。g 随 m 单调增加。

令通道分解路径标签 V=(L,G1,...,G_L)。条件于 L，每个 G_i 独立分布 mu，所以

\[
\boxed{H(V)=H(L)+m_TH(\mu)
\le g(m_T)+m_TH(\mu)
\le g(m_*)+m_*H(\mu).}
\tag{D.68}
\]

该证明不使用“随机支配推出熵支配”这种一般无效推论。

对任意 rho_(AC)，每个路径只在 A 上施加 unitary，因此整个 AC 输入熵逐路径相同。Holevo 上界给

\[
\boxed{0\le S((\mathcal R_T\otimes\mathrm{id}_C)(\rho))-S(\rho)
\le g(m_T)+m_TH(\mu).}
\tag{D.69}
\]

右侧没有 C 的维数。

### 16.3 实际详细后验的 Holevo 信息

让 H 保留实际活节点的 mu 抽样选择、所有 ± 及首次失败/截断信息。每个完整 h 对应一个单 Kraus 返回输入算子 M_h（含 sqrt(mu) 因子），所以该输入仪器高效；对完整纯化 R，

\[
S(\rho_{AC})-\sum_hq_hS(\zeta_{AC,h})=I(R:H).
\tag{D.70}
\]

每个活节点的随机选择独立于条件后的量子态，因此其链式法则增量 I(R:choice|past)=0。随后实际二值成功记录的条件信息由 D.58 控制；若需要，取 RC 为 A 的完整纯化，再由 DPI 降至 R。因此包括全部选择标签的完整记录仍满足

\[
\boxed{I(R:H)\le\kappa f_T,\qquad\kappa=\frac4{M^2-1}.}
\tag{D.71}
\]

不能删去这些选择标签而声称参考不变，也不能把它们的 Shannon 熵 T H(mu) 收到代价中；这里用的是每一步独立选择和随后的真实条件信息界。

实际后验平均为 bar zeta=(R_T tensor id_C)(rho)。结合 D.69–D.71，得到

\[
\boxed{
\chi_A:=S(\bar\zeta)-\sum_hq_hS(\zeta_h)
\le g(m_T)+m_TH(\mu)+\kappa f_T.
}
\tag{D.72}
\]

这使用的全是实际后验，未将其替换为外部重新优化输入。

### 16.4 任意信道上的非线性得分闭合

对任意固定信道 Q（它可以作用整个 AC，也可以是实际 K tensor K 或包含任意实际旁观信道），令

\[
\chi_B=S(Q\bar\zeta)-\sum_hq_hS(Q\zeta_h),
\quad
\chi_E=S(Q^c\bar\zeta)-\sum_hq_hS(Q^c\zeta_h).
\]

Holevo 数据处理给 0<=chi_B,chi_E<=chi_A。直接展开三项熵：

\[
\boxed{t_Q(\bar\zeta)-\sum_hq_ht_Q(\zeta_h)
=2\chi_B-2\chi_E-\chi_A.}
\tag{D.73}
\]

因此

\[
\boxed{
\left|t_Q((\mathcal R_T\otimes\mathrm{id}_C)(\rho))
-\sum_hq_ht_Q(\zeta_h)\right|
\le3[g(m_T)+m_TH(\mu)+\kappa f_T].
}
\tag{D.74}
\]

这是对任意输入、任意有限量子旁观系统、任意固定 Q 的全块长有限深度定理。若 mu 为 n 个物理 spins 上全部 transposition 的均匀分布，H(mu)=log2[n(n-1)/2]；固定 p、固定实际两位点 M 时，右侧为 O_p(log n)，与历史深度和量子旁观系统维数无关。

T->∞ 时，R_T 收敛到 D.65 的显式 resolvent，m_T->m_*；这些上界保持有效。有限 n 下可用有限维条件熵连续性取极限；有限 T 版本本身已完整可用于有效推导。

**边界。** D.74 只闭合真实返回后验的 nonlinear score；R_T 仍接近 identity，没有将整个条件量子边界压缩成低维对象。若 h 上另选 sigma_h 去优化局部得分，D.70 和 D.72 一般不再适用。其 O(log n) 误差是这一 history-to-resolvent 替换的误差，不能直接当作 G_n 的上界或其尾界。
