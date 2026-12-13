# 第二十七轮：真实相干环境切割的物理支撑支付与剩余联合曲率

日期：2026-10-23。研究范围：原始单向任务、完整 singlet 输入、实际独立退极化噪声、完整真实互补环境。所有熵和相对熵使用 bit。

## 0 结论与未完成事项

**本轮没有闭合完整的 \(G_n\) 有效消失尾界，也没有改进原操作率的数值上下界。** 新增的是一条实际比较定理：对作用在少量真实噪声位置上的任意相干环境切割，切割的逻辑价格与切割后信道的外部重优化亏损，可以共同由原局部亏损加一个显式的物理支撑成本支付。证明给出合法 singlet 比较态，不依赖对未知容量、未知尾部或某个假设指数的估计。

设切割只涉及固定的 \(k\) 个物理位置。令 \(q_j,\eta_j,F_j\) 是同一真实 Stinespring 切割产生的概率、后验输入和规范化分支信道；令
\[
u_j=\max_\eta t_{F_j}(\eta),\qquad
\delta_j^{\rm br}=u_j-t_{F_j}(\eta_j),\qquad
\mathcal P(\rho)=I(R:J)+2I(R:J\mid B).
\tag{27.1}
\]
则本轮证明
\[
\boxed{
\sum_jq_j\delta_j^{\rm br}+\mathcal P(\rho)
\le \delta_K(\rho)+C_k,
\qquad C_k\le3k+11\log_2(k+1).
}
\tag{27.2}
\]
这里的切割可以是 Pauli 标签基中的非对角相干操作；概率可以依赖输入；分支可以稀有、奇异。\(u_j\) 在分支的整个合法输入支撑上优化，而非只测试原输入。

支撑固定时，完整泄漏中由该切割提取的价格
\[
\mathcal W(\rho):=\mathcal P(\rho)+I(R:J)
\]
还满足
\[
\boxed{
\sum_jq_j\delta_j^{\rm br}+\mathcal W(\rho)
\le\delta_K(\rho)+\widehat C_k,
\qquad\widehat C_k=C_k+k.
}
\tag{27.3}
\]

这两式把第23轮的真实价格与本轮构造的局部比较操作接上了。对同一个原始噪声实验中的相容切割历史，成本按涉及的位置并集计算，无需按历史深度重复收费。

**仍缺的主命题有了更具体的位置：** 能否用这样的低成本真实切割，提取所有可能贡献主导联合收益的价格曲率，使剩余分支的联合曲率与输入相关成本、真实局部亏损比较后不再保留无法控制的正项？本轮证明支付关系，但没有证明这种切割的存在性和充分性。

本报告中的“本轮证明”指以下逐式数学推导；不声称文献优先权或形式化证明助手认证。有限维计算仅作交叉检查，不替代全块长证明。

## 1 文献检索与方法筛选

本轮先按信息比较、算子不等式、统计可恢复性与熵的张量化检索，再回到真实 \(K_n\) 检查适用条件。以下均为一手论文；表中“未用于证明”表示没有把启发当作定理前提。

| 一手文献 | 本轮读取的相关内容 | 对本题的用途与限制 |
|---|---|---|
| Winter–Yang, [Potential capacities of quantum channels](https://arxiv.org/abs/1505.00907) | 容量的上下文增益、Hadamard 提升与强可加性 | 任意辅助上下文的优化可能同样困难；不能以扩大辅助系统代替本题的实际双侧噪声约束。未用于新证明。 |
| Berta–Sutter–Walter, [Quantum Brascamp–Lieb Dualities](https://arxiv.org/abs/1909.02383) | 熵与矩阵指数对偶的框架 | 可提供证书语言；当前混合符号函数没有由对偶自动获得张量化。本轮未声称建立相应证书。 |
| LaRacuente, [Quasi-factorization and Multiplicative Comparison of Subalgebra-Relative Entropy](https://arxiv.org/html/1912.00983v6) | 近似条件期望、相对熵比较与非交换子代数 | 支持保留同一个条件期望和真实算子关系；不能相减两个独立正性界来估计 signed 净收益。 |
| Belzig–Gao–Smith–Wu, [Reverse-type Data Processing Inequality](https://arxiv.org/html/2411.19890v3) | 相对扩张系数、BKM 比较及逆 DPI 的失效范围 | 应比较同一输入对在两个实际通道中的行为；无统一逆 DPI 的替代。未为实际 \(K_n\) 找到足够的全域比较系数。 |
| Zhu–Wang, [Quantum Incapacity beyond No-Cloning and PPT Mechanisms](https://arxiv.org/html/2607.24693v1) | §3 的完整相对熵序、带权 signed-lift 缺陷与正因子分解 | 给出另一种可核查的通道比较证书；其 qutrit 证书不是本题退极化 singlet 通道的证书。本轮没有迁移其容量结论。 |
| Hirche, [Quantum estimation, channel orders, and private capacity](https://arxiv.org/html/2610.03706v1) | 估计序、signed lift 与完整比较 | 明确普通二元检验、量子参考与完整比较之间的区别。没有把标量测试比较升级为可物理实现的局部操作。 |
| Gao–Li–Marvian–Rouzé, [Sufficient statistic and recoverability via Quantum Fisher Information metrics](https://arxiv.org/abs/2302.02341) | 可恢复性与 Fisher 信息度量的适用条件；结合第25轮原文核查记录 | 完整互补保留 RLD 不等于保留普通相对熵或可恢复。本文不以 RLD 等号替代泄漏支付。 |
| Fawzi–Kochanowski–Rouzé–Van Himbeeck, [Additivity and chain rules for quantum entropies via multi-index Schatten norms](https://arxiv.org/abs/2502.01611) | 当前版本信息及第26轮已定位的链式规则适用方向 | 优化方向和参考位置必须一致；本轮未将 CB 范数公式当作 \(2I_c-S\) 的可加性定理。 |
| Gao–Zhao, [Tight Entropy Contraction of Generalized Quantum Depolarization](https://arxiv.org/html/2608.19685v1) | §3.4 的完整熵收缩张量化 | 控制相对于指定条件期望的正熵耗散；没有直接控制本题三个混合符号项。本轮的低自旋 twirl 成本另给初等证明。 |
| Song–Wang–Tomamichel–Fang, [Approximate majorization and high-order capacity of quantum depolarizing channels](https://arxiv.org/html/2609.37240v1) | Theorem 4、Proposition 6、§5 与 Appendix A 的限制 | shifted log-determinant 与参考谱反集中可导出谱控制，但论文处理经典通信；第25轮的相关输入对并非其中固定的纯乘积参考。没有直接得到 \(G_n\) 尾界。 |
| Zhu–Mao–Fang–Wang, [Geometric optimization for quantum communication](https://arxiv.org/html/2509.15106v2) | 扩展上界与 §4.5 的 amortization 定义 | 重读发现其“摊销不增强”依赖指定定义，不能替代本题量子边界的有符号增量。 |

筛选后的选择是：不尝试直接把任意量子记忆压成一个单块常数；先证明真实空间局域相干切割的外部支付。这利用实际独立噪声的局部 Stinespring 结构、完整 singlet 的表示分解和明确的比较态构造。

## 2 固定模型与符号

\[
\mathcal N_p=(1-p)\operatorname{id}
 +\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\quad 0<p<1/4,
\quad A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),
\]
\[
d_n=\frac1{n/2+1}\binom n{n/2},\qquad
K=K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{27.4}
\]
\(n\) 为偶数，\(V_n\) 是完整 singlet 的等距嵌入。环境是实际独立 Pauli 噪声的完整环境；允许固定等距换坐标，不允许免费去相干。

对任意信道 \(F\)，\(R\) 完全纯化被讨论的输入，
\[
\ell_F(\rho)=I(R:E),\qquad
t_F(\rho)=2S(B)-2S(E)-S(\rho)=S(\rho)-2\ell_F(\rho).
\tag{27.5}
\]
\[
a_n=\max_\rho t_K(\rho),\quad
b_n=\max_\tau t_{K\otimes K}(\tau),\quad
G_n=b_n-2a_n,\quad
\delta_K(\rho)=a_n-t_K(\rho).
\tag{27.6}
\]
联合域始终为 \(A_n\otimes A_n\)，不是更大的 \(A_{2n}\)。局部边缘的完整参考包含另一块和全局参考。

继承的操作归约及其精确尾部恒等式为
\[
R_\to(p)=\lim_{n\to\infty}a_n/n,\qquad
R_\to(p)-a_n/n=T_f(n,p)+T_G(n,p),
\]
\[
T_G(n,p)=\sum_{r\ge0}\frac{G_{2^rn}(p)}{2^{r+1}n}.
\tag{27.7}
\]
\(T_f\) 有既有显式消失界。本轮没有将定性收敛当作有效收敛。

## 3 一个更强的 singlet 补全引理

### 3.1 一般载体补全恒等式

设 \(|\psi\rangle_{RXT}\) 纯，且
\[
\psi_{RT}=\psi_R\otimes\pi_T,\qquad
\pi_T=I_T/r.
\tag{27.8}
\]
在 \(X\) 上施加任意信道 \(N:X\to B_X\)，完整环境为 \(E_X\)；在 \(T\) 上施加任意信道 \(M:T\to B_T\)，完整环境为 \(E_T\)。

“旧输入”为 \(\psi_X\)，其完整参考是 \(RT\)；“补全输入”为 \(\psi_{XT}\)，其完整参考是 \(R\)。这比较两个明确构造的输入，不是同一问题中删掉参考的一步等价变换。

记
\[
\ell_{\rm old}=I(RT:E_X),\qquad
\ell_{\rm new}=I(R:E_XE_T),
\]
\[
\mathcal D_T=I(R:E_XT)-I(R:E_XE_T)\ge0.
\tag{27.9}
\]
最后的不等式是对 \(T\to E_T\) 的数据处理；\(RE_XT\) 取自仅对 \(X\) 施加信道后的同一个状态。由于 \(R:T\) 的边缘未改变且独立，链式法则逐式给出
\[
\begin{aligned}
\ell_{\rm old}
&=I(T:E_X)+I(R:E_X\mid T),\\
I(R:E_XT)&=I(R:E_X\mid T),\\
\ell_{\rm old}-\ell_{\rm new}
&=I(T:E_X)+\mathcal D_T\ge0.
\end{aligned}
\tag{27.10}
\]
纯性与独立性给
\[
S(\psi_X)=S(RT)=S(R)+\log_2r,
\qquad S(\psi_{XT})=S(R).
\]
代入得分定义，得到精确恒等式
\[
\boxed{
t_{N\otimes M}(\psi_{XT})-t_N(\psi_X)
=-\log_2r+2I(T:E_X)+2\mathcal D_T.
}
\tag{27.11}
\]
因此
\[
\boxed{t_{N\otimes M}(\psi_{XT})\ge t_N(\psi_X)-\log_2r.}
\tag{27.12}
\]
补入载体的实际噪声没有被移走。两项非负信用分别是旧环境对载体的记录，以及将该载体通过实际互补信道时的信息损失。

若 \(N\) 为恒等信道，则两项信用均为零；逻辑参考与载体独立还保证 \(\ell_{\rm new}=0\)。所以 \(\log_2r\) 的系数 1 达到，不能普适改善。对 \(S-\mu\ell\)、\(\mu\ge0\)，同一证明把两项信用的系数 2 换为 \(\mu\)，最坏损失仍为 \(\log_2r\)。

### 3.2 应用于完整自旋重数

设 \(m\) 个旧 spins 的输入为
\[
\xi_s\otimes I_{V_s}/r_s,
\qquad r_s=2s+1,
\]
其中 \(\xi_s\) 是整个重数空间 \(M_{m,s}\) 上的任意混态。在 \(2s\) 个新增物理 spins 的对称自旋 \(s\) 载体中，取与旧 \(V_s\) 配对的 singlet \(|\Omega_s\rangle\)。令
\[
\zeta_s=\xi_s\otimes|\Omega_s\rangle\langle\Omega_s|.
\tag{27.13}
\]
它是 \(m+2s\) 个实际 spins 的合法 singlet 输入。若 \(R\) 纯化 \(\xi_s\)，则新增载体 \(T\) 与 \(R\) 独立，满足 (27.8)。故
\[
\boxed{
t_{K_{m+2s,p}}(\zeta_s)
\ge t_{\mathcal N_p^{\otimes m}}(\xi_s\otimes I_{V_s}/r_s)
-\log_2r_s.
}
\tag{27.14}
\]
与此前按新增 qubit 数量付费的通用补全界相比，这一步利用了“参考只携带重数信息”的特殊结构。它不授权对任意相关扩张使用同样的对数损失；若 \(R:T\) 不独立，(27.10) 就不成立。

## 4 实际局域相干切割的分支正规形

将物理位置分为 \(X\) 与 \(C\)，\(|C|=k\)、\(|X|=m=n-k\)。实际噪声等距为
\[
U_p^{\otimes n}=U_X\otimes U_C,
\quad U_C:C\to B_CE_C.
\]
在 \(E_C\) 上作任意高效仪器 \(\{L_j\}\)，即每个保留的记录对应一个 Kraus 算子，且 \(\sum_jL_j^\dagger L_j=I\)。可取相干投影，也可取一般非对角效应。

定义物理映射、物理效应和逻辑效应
\[
T_j=(I_{B_C}\otimes L_j)U_C,
\quad D_j=T_j^\dagger T_j,
\quad M_j=V_n^\dagger(I_X\otimes D_j)V_n.
\tag{27.15}
\]
对 \(\rho\)，有
\[
q_j=\operatorname{Tr}M_j\rho,\qquad
\eta_j=M_j^{1/2}\rho M_j^{1/2}/q_j.
\]
分支 \(q_j=0\) 在平均中省略。规范化分支等距为
\[
W_j=(U_X\otimes T_j)V_nM_j^{-1/2}
\tag{27.16}
\]
并在 \(\operatorname{supp}M_j\) 上使用逆。\(W_j^\dagger W_j=I\)；\(F_j\) 是其 Bob 信道，互补保留全部剩余环境。

把物理 \(T_j\) 极分解为 \(Z_j\sqrt{D_j}\)，则
\[
\widetilde V_j=(I_X\otimes\sqrt{D_j})V_nM_j^{-1/2}
\tag{27.17}
\]
也是等距。\(F_j\) 等于：先用 \(\widetilde V_j\) 编码，再在 \(X\) 上施加原来的实际噪声，在 \(C\) 上施加由 \(Z_j\) 给出的局部信道。这个正规形对分支的**整个输入支撑**成立，而非仅对原后验输入成立。

因此，对任意合法分支输入 \(\eta\)，记
\[
\sigma_{XC}=\widetilde V_j\eta\widetilde V_j^\dagger,
\qquad\omega_X=\operatorname{Tr}_C\sigma.
\]
由 Bob 数据处理，先保留 \(C\) 为无噪输出会得到上界：
\[
t_{F_j}(\eta)
\le t_{\mathcal N_p^{\otimes m}\otimes\operatorname{id}_C}(\sigma).
\tag{27.18}
\]
若 \(R\) 完全纯化 \(\sigma\)，则 \(RC\) 完全纯化 \(\omega_X\)。两个得分相减时完整环境 \(E_X\) 正好消去：
\[
\begin{aligned}
&t_{\mathcal N_p^{\otimes m}\otimes\operatorname{id}_C}(\sigma)
 -t_{\mathcal N_p^{\otimes m}}(\omega_X)\\
&\qquad=2S(C\mid B_X)+S(C\mid R)\le3k.
\end{aligned}
\tag{27.19}
\]
这里没有把同一输入的参考免费变小；等式明确支付了两个不同输入得分的参考差。

完整 singlet 的表示结构还给
\[
\operatorname{supp}\omega_X\subseteq
\bigoplus_{s\in\mathscr J_{m,k}}M_{m,s}\otimes V_s,
\quad
\mathscr J_{m,k}=\{s:\ s\le\min(m,k)/2,\ m/2-s\in\mathbb Z\}.
\tag{27.20}
\]
原因是原 singlet 中 \(X\) 与 \(C\) 必须有相同总自旋，而对 \(C\) 的任意局部滤波不改变 \(X\) 的支持。所有 \(M_{m,s}\) 都保留。

## 5 低自旋态到合法局部比较态的显式构造

对支持满足 (27.20) 的任意 \(\omega\)，取旧系统上的集体 SU(2) twirl：
\[
\bar\omega=\int dg\,U_g\omega U_g^\dagger
=\bigoplus_s v_s\,\xi_s\otimes I_{V_s}/r_s.
\tag{27.21}
\]
twirl 只是构造一个新的比较态，不声称原优化器可无代价 twirl。

令 \(\chi_A=S(\bar\omega)-S(\omega)\)。先去除自旋标签间相干，再替换各载体；用 \(S(V_s\mid M_{m,s})\ge-\log_2r_s\)，得到
\[
\chi_A\le H(v)+2\sum_s v_s\log_2r_s.
\tag{27.22}
\]
真实退极化信道对集体 SU(2) 协变，其完整环境也有相应固定等距协变。故群 ensemble 中各分量的原输入、Bob 和环境熵各自恒定。Holevo 数据处理给 \(\chi_B,\chi_E\le\chi_A\)，所以
\[
t(\omega)\le t(\bar\omega)+3\chi_A.
\tag{27.23}
\]
对 (27.21) 的正交自旋分支，输入 Holevo 恰为 \(H(v)\)。再用同一信道的准备分解公式，
\[
t(\bar\omega)
=\sum_s v_s t(\xi_s\otimes I/r_s)+2\chi_B'-2\chi_E'-H(v)
\le\sum_s v_s t(\xi_s\otimes I/r_s)+H(v).
\tag{27.24}
\]
给每个分支构造 (27.13) 的补全态。若 \(2s<k\)，再加 \((k-2s)/2\) 个固定纯 singlet 对，使总长度回到原来的 \(n\)。这些附加对也接受实际噪声；因输入纯且与逻辑参考独立，其乘积得分贡献为零。仍以 \(\zeta_s\in A_n\) 表示完成后的态。

合并 (27.14)、(27.22)—(27.24)，得到构造性比较
\[
\boxed{
t_{\mathcal N_p^{\otimes m}}(\omega)
\le\sum_s v_s t_K(\zeta_s)
 +4H(v)+7\sum_s v_s\log_2r_s.
}
\tag{27.25}
\]
这些 \(\zeta_s\) 是由 \(\omega\) 显式给出的至多 \(\lfloor k/2\rfloor+1\) 个合法比较态。没有枚举所有码，也没有预设比较态等于原边缘。

令
\[
\mathscr J_k=\{k/2,k/2-1,\ldots\}\cap[0,\infty),
\quad\Omega_k=\sum_{s\in\mathscr J_k}(2s+1)^{7/4},
\quad C_k=3k+4\log_2\Omega_k.
\tag{27.26}
\]
其中 \(C_0=0\)。由 Gibbs 变分公式或相对熵非负，
\[
4H(v)+7\sum_s v_s\log_2r_s
\le4\log_2\sum_s r_s^{7/4}\le4\log_2\Omega_k.
\]
\(\mathscr J_k\) 至多有 \(k+1\) 项，且 \(r_s\le k+1\)，所以
\[
\boxed{C_k\le3k+11\log_2(k+1).}
\tag{27.27}
\]

## 6 相干切割的外部重优化共同支付定理

### 6.1 分支最优值有真实局部比较上界

将 (27.19) 和 (27.25) 合并。对每个分支、每个分支输入 \(\eta\)，
\[
t_{F_j}(\eta)
\le\max_s t_K(\zeta_{j,s}(\eta))+C_k
\le a_n+C_k.
\]
因此
\[
\boxed{u_j=\max_\eta t_{F_j}(\eta)\le a_n+C_k.}
\tag{27.28}
\]
右边没有未知容量。证明包括稀有分支和整个 \(\operatorname{supp}M_j\) 上的重优化，故没有忽略后验筛选可能带来的增益。

### 6.2 与同一个实际逻辑价格相接

切割后令 \(J\) 为真实分析记录，并将记录的副本保留在完整互补环境中。\(R\) 为原输入的完整纯化。第23轮的精确匹配恒等式，或直接对同一 cq 状态展开熵，给
\[
t_K(\rho)=\sum_jq_jt_{F_j}(\eta_j)-\mathcal P(\rho),
\qquad\mathcal P=I(R:J)+2I(R:J\mid B)\ge0.
\tag{27.29}
\]
例如 \(I(R:J)=S(\rho)-\sum_jq_jS(\eta_j)\)；后验参考态可以与 \(\eta_j^T\) 相差等距，二者非零谱相同。

由此不是分别估计两项，而是直接把它们合并：
\[
\begin{aligned}
\sum_jq_j\delta_j^{\rm br}+\mathcal P(\rho)
&=\sum_jq_j[u_j-t_{F_j}(\eta_j)]
  +\sum_jq_jt_{F_j}(\eta_j)-t_K(\rho)\\
&=\sum_jq_ju_j-t_K(\rho)\\
&\le a_n+C_k-t_K(\rho).
\end{aligned}
\tag{27.30}
\]
这证明 (27.2)。

该定理最有用的解释是**近最优性在此类真实相干条件化下有定量稳定性**：若原输入的外部亏损为 \(\delta_K(\rho)\le e\)，则真实后验输入对各自重新优化后的分支信道仍满足
\[
\sum_jq_j\delta_j^{\rm br}\le e+C_k.
\]
例如当实际支撑 \(k=o(n)\) 且原亏损 \(e=o(n)\) 时，平均后验亏损也是次线性的；这不依赖未知容量收敛速度。第23轮对一般非局部条件化出现的线性分支亏损，在这里由实际空间支撑限制排除。

单独的价格维数界并不新：数据处理直接给 \(I(R:J\mid B)\le I(R:E_C\mid B)\le4k\)，结合 (27.36) 已有 \(\mathcal P\le9k\)。本轮新增内容是**后验外部优化亏损也与价格一起支付**，以及实现这项支付的合法比较态。不能仅凭一个 \(O(k)\) 价格界声称解决了后验优化或完整 \(G_n\)。

更直接的可回收信用也已给出：对实际 \(\eta_j\) 选 (27.25) 中得分最高的比较态 \(\zeta_j\)，则
\[
\boxed{
\sum_jq_j[t_K(\zeta_j)-t_K(\rho)]
\ge\mathcal P(\rho)-C_k.
}
\tag{27.31}
\]
因此这里的“局部可回收”是一个实际输入构造的分数改善，不是将未知最优值重新命名。比较 ensemble 不必保持原输入重心；它承担的是外部重优化的角色。

### 6.3 保留短长度信息的更精细版本

不把所有完成态都用 \(a_n\) 上界，而保留其实际最短完成长度，可得
\[
u_j\le3k+4\log_2
\sum_{s\in\mathscr J_{m,k}}
(2s+1)^{7/4}2^{a_{m+2s}(p)/4}.
\tag{27.32}
\]
令 \(a_0=0\)。该式来自对 (27.25) 中的 \(v\) 使用同一 Gibbs 变分公式。它是可用于有限块认证的更细上界；因为可能存在 \(m+2s=n\) 的分支，不能据此声称严格缩短已经自动发生。

## 7 相容历史只按物理位置并集收费

考虑原始同一个环境上的有限高效仪器树。每个最终详细历史 \(h\) 的物理 Kraus 算子只作用于位置集合 \(C_h\)，令 \(k_h=|C_h|\)。重复处理同一位置不增加这个集合的大小。将整段历史合并为一个叶仪器，并逐叶应用 (27.28)，得到
\[
\boxed{
\sum_hq_h\delta_h^{\rm br}+\mathcal P_{\rm tree}(\rho)
\le\delta_K(\rho)+\sum_hq_h C_{k_h}.
}
\tag{27.33}
\]
\(\mathcal P_{\rm tree}\) 是实际匹配价格的望远镜和，等于合并仪器的价格。没有历史深度或叶子数量因子。

若 \(\bar k=\sum_hq_hk_h\)，凹性给
\[
\sum_hq_hC_{k_h}\le3\bar k+11\log_2(1+\bar k).
\tag{27.34}
\]
这是按真实分支概率付费，不要求每条稀有历史都短。

适用条件不能省略：这些必须是**同一原始噪声实验**上实际可组合的环境操作。变化块长、重新编码、另取最优态后出现的不同历史，不能仅凭“并集”字样合并成同一实验。可数终止树在平均量存在且可由有限树极限逼近时沿用同式；不使用发散的旗标熵相减。

## 8 从切割价格到完整泄漏价格

一般相干切割会改变后验输入熵，故不能直接声称其价格等于被提取的 \(2\ell\)。由 (27.29) 及
\(S(\rho)-\sum_jq_jS(\eta_j)=I(R:J)\)，严格得到
\[
\boxed{
2\ell_K(\rho)=\mathcal W(\rho)+\mathcal L(\rho),
\quad
\mathcal W=\mathcal P+I(R:J),
\quad
\mathcal L=2\sum_jq_j\ell_{F_j}(\eta_j).
}
\tag{27.35}
\]
两项非负。对 scalar-effect 的 Pauli 记录，\(I(R:J)=0\)，才有 \(\mathcal W=\mathcal P\)。此恒等式的基础已经包含在第23轮 C23.61；本轮不把它列为新发现。

固定物理支撑 \(C\) 时，\(J\) 等价于对原物理输入 \(C\) 作一个 POVM。令 \(T\) 纯化该输入边缘，任意 \(RC\) 扩张都由 \(T\) 的一个信道得到。数据处理和 Holevo 上界给
\[
I(R:J)\le I(T:J)\le S(T)=S(C)\le k.
\tag{27.36}
\]
将此式与 (27.2) 相加即得 (27.3)。

若叶支撑 \(C_h\) 可变，不能未经证明将同一 \(I(R:J)\) 直接以 \(\mathbb E k_h\) 上界。令 \(S=C_h\) 为支撑标签，按标签把局部效应分组；条件于 \(S\) 后仍为该固定子集上的 POVM，所以
\[
I(R:J)\le I(R:S)+\mathbb E k_h\le H(S)+\mathbb E k_h.
\tag{27.37}
\]
因此可变支撑的 \(\mathcal W\) 支付界需保留 \(I(R:S)\) 或其显式上界。若子集事先独立随机选定并记录，则 \(I(R:S)=0\)。\(\mathcal P\) 的 (27.33) 本身没有这项附加条件。

## 9 对同一跨块误差关系的实际曲率比较

给两个实际 \(K_n\) 分别选固定支撑的局部相干切割 \(\mathcal I_1,\mathcal I_2\)，支撑大小为 \(k_1,k_2\)。\(\tau\) 是任意联合输入，\(\beta=\tau_1\otimes\tau_2\)。联合记录 \(J_1J_2\) 一般不独立。

在各自完整纯化下定义局部 \(\mathcal P_i,\mathcal W_i,\mathcal L_i\)，在联合完整纯化下定义 \(\mathcal P_{12},\mathcal W_{12},\mathcal L_{12}\)。记
\[
\bar\delta_i^{\rm br}
=\sum_jq_{ij}[u_{ij}-t_{F_{ij}}(\eta_{ij})].
\tag{27.38}
\]
这里 \(\eta_{ij}\) 是**只对第 i 个局部边缘实施自己的切割**的后验，不能改成条件于双方全部记录的后验。

第23轮已证明价格 \(\mathcal P\) 非负凹，且产品切割在产品参考处的切平面为局部切平面之和。同理，\(I(R:J)\) 是通道互信息，具有相同的凹性和产品切平面结构。故
\[
B_{\mathcal P}=\mathcal P_1(\tau_1)+\mathcal P_2(\tau_2)-\mathcal P_{12}(\tau)\ge0,
\]
\[
B_{\mathcal W}=\mathcal W_1(\tau_1)+\mathcal W_2(\tau_2)-\mathcal W_{12}(\tau)\ge0.
\tag{27.39}
\]
它们是同一产品参考上的真实价格曲率，\(B_{\mathcal W}\) 对应 (27.35) 中被该切割提取的完整泄漏价格部分。

将本轮支付定理分别用于这两个**同一联合输入的边缘**，然后保留联合价格，得到新的共同比较：
\[
\boxed{
B_{\mathcal P}-\delta_1-\delta_2
\le C_{k_1}+C_{k_2}
 -\bar\delta_1^{\rm br}-\bar\delta_2^{\rm br}
 -\mathcal P_{12}(\tau),
}
\tag{27.40}
\]
\[
\boxed{
B_{\mathcal W}-\delta_1-\delta_2
\le\widehat C_{k_1}+\widehat C_{k_2}
 -\bar\delta_1^{\rm br}-\bar\delta_2^{\rm br}
 -\mathcal W_{12}(\tau).
}
\tag{27.41}
\]
证明就是把 (27.2)/(27.3) 相加，再分别减去 \(\mathcal P_{12}\) 或 \(\mathcal W_{12}\)；这一步保留所有符号，不把联合与局部优化混为同一个态。

这回答了主线中的一部分具体问题：**如果跨块泄漏节省来自这些真实支撑内的价格曲率，它就不能在外部局部亏损之外免费产生任意大的收益。** 相同切割所产生的局部分支可以构造为合法 singlet 比较态，因而可回收至多一个显式支撑成本的差额。这比仅将“应存在支付”写成目标不等式更具体。

## 10 完整 Gn 还剩下什么

### 10.1 剩余曲率是同一净收益中尚未支付的部分

通道互信息 \(\ell_F\) 对输入凹：对同一信道的准备 ensemble，
\[
\ell_F(\rho)-\sum_jv_j\ell_F(\rho_j)
=\chi_A+\chi_E-\chi_B\ge0.
\]
所以 (27.35) 中的 \(\mathcal L\) 是凹函数的透视与线性滤波之和，也是凹的。产品切割在 \(\beta\) 处的所有输出对数均分裂为局部对数；\(\tau-\beta\) 的两个边缘为零，故其一阶变化为零。由凹性，
\[
B_{\mathcal L}:=\mathcal L_1(\tau_1)+\mathcal L_2(\tau_2)-\mathcal L_{12}(\tau)\ge0.
\tag{27.42}
\]
这些导数均限制在 \(\operatorname{supp}\tau_1\otimes\operatorname{supp}\tau_2\) 及各通道对应的固定输出支持上；\(\beta\) 在该面内忠实，不需任何统一最小谱界。

令 \(c(\tau)=I(A_1:A_2)_\tau\)。由已核实的正确符号，
\[
\begin{aligned}
g_n(\tau)&:=t_{K\otimes K}(\tau)-2a_n\\
&=B_{2\ell}-c(\tau)-\delta_1-\delta_2,\\
B_{2\ell}&=B_{\mathcal W}+B_{\mathcal L}.
\end{aligned}
\tag{27.43}
\]
代入 (27.41) 得到
\[
\boxed{
g_n(\tau)\le\widehat C_{k_1}+\widehat C_{k_2}
 +B_{\mathcal L}-c(\tau)
 -\bar\delta_1^{\rm br}-\bar\delta_2^{\rm br}
 -\mathcal W_{12}(\tau).
}
\tag{27.44}
\]
这是本轮接到完整 \(G_n\) 的接口。价格曲率部分已有实际支付；未闭合的是同一切割后的剩余量
\[
B_{\mathcal L}-c(\tau)-\bar\delta_1^{\rm br}-\bar\delta_2^{\rm br}
-\mathcal W_{12}(\tau).
\tag{27.45}
\]
其分支信道和输入全部由 (27.15)—(27.17) 给出，参考和局部重新优化均保留。不能仅因输入被切成更多分支就认定此量减小。

### 10.2 已支付部分确有显式可求和成本

若在每个长度 \(N=2^rn\) 使用两边相同的固定支撑大小 \(k\)，则 (27.44) 中**支撑成本本身**对 dyadic 尾的总贡献至多
\[
\boxed{
\sum_{r\ge0}\frac{2\widehat C_k}{2^{r+1}n}
=\frac{2\widehat C_k}{n}.
}
\tag{27.46}
\]
这是真正显式的可求和项。它不是完整 \(T_G\) 的上界，因为还必须累计 (27.45)。对更一般的实际支撑预算，先由构造得到各尺度 \(k_N\) 或平均支撑成本，再计算相应正项的级数；本轮不预先猜测 \(k_N\) 或 \(G_N\) 的幂次。

例如，**若另外证明**所有联合输入都存在这样的切割，并且 (27.45) 非正，那么才可由 (27.46) 推出完整尾界。这里的存在性和非正性不是本轮结论，不得把它们隐藏在“选择一个适当切割”中。

### 10.3 与第25轮实际检验带的关系

第25轮的主体仍是同一输入铅笔
\[
h_\gamma=\tau-\gamma(\tau_1\otimes\tau_2)
\]
上，实际带权环境检验锥与 Bob 检验锥的比较。本轮定理允许使用该铅笔启发的相干切割，但需要证明所选环境操作确实只涉及受控的实际位置，或有独立付费的相容历史实现。

因此下一次计算应直接检验两个问题：

1. 某个在真实检验带贡献正收益的切口，能否由受控支撑的实际环境操作提取，而不是只在抽象逻辑空间定义一个任意投影？
2. 提取后，(27.45) 是否真正下降，且下降与本轮给出的合法比较态及信用来自同一个输入和同一带权核？

这比拟合 \(G_N\) 的数值包络更可证伪。失败时要识别未被局部切割提取的实际算子模式，而不是再调整一个尾部指数。

## 11 适用边界与反事实核查

**不能把位置成本换成记录位数。** 第23轮已有一个经典位的非局部环境切割产生广延后验相关的障碍。这里的 \(k\) 是真实物理支撑大小，而非 \(\log|J|\)。一个全局二值投影通常有 \(k=n\)，本轮只能给线性成本。

**联合最优检验不必是产品切割。** (27.40)—(27.44) 使用两个块各自的实际仪器之积。第25轮真实检验带中的最优 \(E_1E_2\) 检验可以跨块非乘积；本轮未证明它可由廉价产品切割提取。任意联合切割若只用 \(b_n\) 支付其分支最优值，会把原 \(G_n\) 搬到右边，不能作为闭合。

**不能把局部支付变成任意量子记忆的无损提升。** (27.2) 比较真实切割的后验信道与显式重新构造的 singlet 输入，不是 \(T(A\mid C)\le a_n\)。因此与第26轮完整提升障碍并不矛盾。

**不能分别累计所有正损失。** (27.40)—(27.45) 始终保留联合价格、局部分支亏损和输入相关的相对差；没有重新采用已知会给广延损失的绝对值求和。

**补全引理要求独立性。** 若 \(R:T\) 原来相关，即使旧 \(X\) 纯，实际 \(T\) 噪声也可向环境泄漏逻辑参考。(27.10) 的 \(I(R:T)=0\) 此时缺失。本文只在 \(R\) 纯化重数、\(T\) 纯化独立载体的明确构造中使用它。

**没有把小块结果外推。** 全块长证明来自 (27.8)—(27.45)，不来自 \(K_4\) 的数值包络。完整 \(A_n\) 的所有重数一直保留，\(p=1/5\) 没有出现在任何证明判据中。

**同一噪声历史的合并不等于跨尺度最优态的合并。** (27.33) 解决一个真实实验的深度成本；尚不能对各尺度独立选出的最优根态自动共用一个预算。这仍是完整尾界需要解决的逻辑步骤。

## 12 数值交叉检查与复现

脚本：`verification/verify_localized_cuts.py`；数据：`verification/diagnostics.json`。运行：

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verification/verify_localized_cuts.py
```

检查包括：

- 实际完整四自旋 singlet 上，\(k=1,2\) 的非对角二值环境投影；参数 \(p=0.031,0.109,0.227\)，共6个例子。
- 规范后验输入、真实分支、极分解物理效应与 \(3k\) 比较；实际匹配价格恒等式的最大浮点残差约 \(4.8\times10^{-15}\)。
- 四自旋 \(r=2\)、六自旋 \(r=3\) 的载体补全，共24个噪声组合。旧系统参数含 \(0,0.043,0.173\)，新增系统含 \(0,0.061,0.231,0.75\)；零噪声及完全替换点仅作反事实与饱和性检查。对数补全下界的最小数值余量约 \(-1.2\times10^{-14}\)，与舍入误差相符。
- 两个实际 \(K_4\) 的联合输入，对产品相干切割检查价格曲率、完整泄漏曲率和剩余曲率的同输入分解。该计算不假设两边记录独立。
- \(0\le k\le24\) 的载体 twirl 指数与显式成本公式核查。

一个 \(k=1,p=0.109\) 的联合浮点例子给
\[
B_{\mathcal W}\approx0.0210611554,\quad
B_{\mathcal L}\approx0.1731563767,\quad
B_{2\ell}\approx0.1942175322,
\]
\[
c(\tau)\approx0.1683921776,\quad
\Xi(\tau)=B_{2\ell}-c(\tau)\approx0.0258253545.
\tag{27.47}
\]
这是实际同输入分解的检查：切割提取了非零曲率，残余也非零。局部外部最优值未认证，因此不能把正的原始 \(\Xi\) 叫作已认证的正 \(G_4\)。其余联合例子的完整数据保留在 JSON 中。

所有这些都是双精度诊断，**不是有向区间证书，也不是 \(a_n,b_n,G_n\) 的全局优化证书**。全块长结论的依据是上面的解析证明。

## 13 相对于已有结论的推进位置

| 内容 | 本轮状态 |
|---|---|
| 参考敏感相干差、真实 Gram 核、有限检验带 | 继承第7、25轮，不重新计作新成果 |
| 真实切割价格、其凹性和产品切平面 | 继承第23轮，使用其明确范围 |
| singlet 载体补全的 \(\log(2s+1)\) 损失及两项正信用 | 本轮给出更强的特殊构造证明；系数 1 有饱和例子 |
| 任意局域相干切割的分支正规形 | 本轮给出实际物理极分解，保留整个分支重优化支撑 |
| 相干切割价格与外部局部重新优化的共同支付 | 本轮新增 (27.2)、(27.28)—(27.31) |
| 相容历史按触及位置并集付费 | 本轮将共同支付推广为 (27.33)，不付深度因子 |
| 同一跨块价格曲率的实际比较 | 本轮新增 (27.40)、(27.41)，并接到完整净收益 (27.44) |
| 完整真实 \(G_n\) 的有效消失尾 | 未闭合；剩余 (27.45) 与廉价充分切割的存在性尚未证明 |
| 原操作率的上下界或 tight 值 | 本轮没有新增数值或闭式结论 |

当前最具体的后续问题不再是“猜一个 \(G_N\) 的衰减式”，而是：**真实检验带中的正联合曲率，是否必然存在能由受控物理支撑提取的部分，并且提取后的 (27.45) 有可验证的下降？** 本轮已经解决这种提取一旦发生时，局部外部信用如何支付；尚未解决提取是否足够。

## 附录 A：为何产品参考处的曲率不需要驻定性

对固定切割，将分析记录复制到完整互补环境，得到同一纯态 \(RBJE'\)。由纯性直接得到
\[
I(R:J)=S(J)+S(J\mid BE'),\qquad
I(R:J\mid B)=S(J\mid B)+S(J\mid E').
\]
右侧每一个状态都是输入的固定线性像。普通熵及条件熵的凹性证明 \(I(R:J)\)、\(I(R:J\mid B)\)、\(\mathcal P\) 和 \(\mathcal W\) 对输入凹；各函数的非负性由互信息及条件互信息的非负性保证，不要求右侧单个条件熵非负。对 \(\mathcal L\)，凹性已在第10节由通道互信息及其透视证明。

在产品参考 \(\beta=\tau_1\otimes\tau_2\) 上，每个产品输出 \(\sigma_1\otimes\sigma_2\) 的对数为
\[
\log(\sigma_1\otimes\sigma_2)
=(\log\sigma_1)\otimes I+I\otimes\log\sigma_2.
\]
局部匹配仪器的输入映射为 \(M_{ij}^{1/2}\rho M_{ij}^{1/2}\)；产品仪器的映射为两个局部映射之积。归一化概率中的对数项也同样分裂。故三个泛函的齐次切平面都满足
\[
\nabla\widehat F_{12}(\beta)
=\nabla\widehat F_1(\tau_1)\otimes I
 +I\otimes\nabla\widehat F_2(\tau_2),
\quad F\in\{\mathcal P,\mathcal W,\mathcal L\}.
\]
\(X=\tau-\beta\) 的边缘为零，因而 \(\operatorname{Tr}X\nabla\widehat F_{12}(\beta)=0\)。凹性给
\[
F_{12}(\tau)\le F_{12}(\beta)=F_1(\tau_1)+F_2(\tau_2).
\]
这证明 (27.39)、(27.42) 的符号与曲率解释。输入可以高秩、纠缠、边界奇异；只需在各边缘支撑的乘积面上求导。没有使用“边缘近最优”或“原输入为全空间忠实态”。

## 附录 B：本轮证据与可复查文件

本轮入口是已核实的 `Gn_Mechanism_Research_Review_20261023.md`，特别是第7、19、20、23、25、26轮的接口。关键原始依据为：第23轮 `regret/PROOFS.md` C23.47—68；第16轮 `reoptimization/PROOFS.md` C11 的通用补全界；第25轮 `kernel/PROOFS.md` §2a—2b 的实际核与检验损失；第26轮关于任意量子记忆提升的障碍。

本轮新增证明全部在本文件中；复现代码和未经舍入的数据在随附包内。没有修改历史档案，也没有把本轮局域支付定理写成完整容量的 tight converse。
