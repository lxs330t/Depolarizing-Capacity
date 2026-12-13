# C29：有限局部信用、支撑开启与比较态选择

日期：2026-10-24。所有熵、相对熵和矩阵对数以 2 为底。下文是有限维解析推导；不声称新的容量数值界，也没有证明 G_n 有效尾界。实际模型和继承假设见 ../COMMON.md。

## 0. 本轮交付的范围

1. 对任意实际分支信道 F，给出一个完全显式的 Gibbs 比较输入，其有限得分改善有相对熵下界；不需要求解局部最优值，也不依赖统一最小谱界。
2. 用一次显式混合开启输入支撑，并精确支付其损失，使上项可用于奇异输入。
3. 精确化仪器证书的算术含义：若转换成本按实际分差取值，价格与分支信用完全合并为“根联合得分减去所选局部比较态平均得分”。因此，实际新增机制必须是比较态的构造与选择。
4. 给出可独立选择最佳合法比较叶子的严格增益；稀有叶子的局部比较不必按其概率打折。该操作属于外部局部重新优化，不是物理协议的免费后选择。
5. 在实际 K_4、一个显式开放噪声区间内证明：最优 Hermitian 无偏 lift 的原始方差超额，不能单独由局部得分亏损支付。此结果不否定带 Bob 项的完整 signed 比较。

## 1. 定向文献与实际读取范围

- Ramakrishnan–Iten–Scholz–Berta, *Computing Quantum Channel Capacities*, arXiv:1905.01286v4, https://arxiv.org/pdf/1905.01286 。读取 Lemma III.2 的一侧相对熵条件与 Gibbs 更新，Theorem III.3 的额外非负性条件，以及 §VI less-noisy coherent-information 的比较系数。下面的 Gibbs 操作属于这一既有 variational/Blahut–Arimoto 思路的 t_F 特化，不声称首创。原文的全局收敛定理不能自动用于本混合符号得分。
- He–Saunderson–Fawzi, *A Bregman Proximal Perspective on Classical and Quantum Blahut–Arimoto Algorithms*, arXiv:2306.04492v3, https://arxiv.org/pdf/2306.04492 。读取引言、§3.1 相对光滑性、Theorem 4.7 及证明范围、讨论中的非凸限制；这里仅借用以相对熵构造有限下界的思想，不移植其依赖凸性的全局速率。
- Berta–Sutter–Walter, *Quantum Brascamp–Lieb Dualities*, https://link.springer.com/article/10.1007/s00220-023-04678-w （arXiv:1909.02383）。读取 Theorem 2.1、Lemma 2.2、证明及奇异支撑 Remark 2.4。其定理使用非负系数；不能把本题混合符号 t 或 Xi 直接放入该定理并声称张量化。
- Liu–Hayashi, *A Posteriori Certification Framework for Generalized Quantum Arimoto–Blahut Algorithms*, arXiv:2601.09301v1, https://arxiv.org/pdf/2601.09301 。读取 §II 的更新、单调性条件和凸性所承担的角色。单调性不等于本题全局最优认证。
- Koßmann–Wilde, *Semidefinite optimization of the quantum relative entropy of channels*, arXiv:2410.16362v2, https://arxiv.org/html/2410.16362v2 。核对其对单个 channel relative entropy 的积分线性化及 SDP 目标范围；没有用它替代本题 signed 熵优化。
- Winter–Yang, *Potential capacities of quantum channels*, arXiv:1505.00907v5, https://arxiv.org/abs/1505.00907 。仅读取摘要层面的 contextual optimization 定义与范围提醒，不声称全文精读。
- 搜索命中 2609.09731 *Conditions for Global Optimality in Quantum Arimoto–Blahut Algorithms*，但原文读取失败，故未将其定理作为推导依据。

## 2. 精确有限得分公式

令 F:A→B 为任意信道，E=F^c 为所选完整互补。先在输入面 Q=supp rho 内工作，rho 在 Q 上正定；F rho、E rho 的对数均限制在各自支持。对任意 supp sigma⊆Q，记

\[
A_F(\rho)=\log\rho-2F^\dagger(\log F\rho)+2E^\dagger(\log E\rho),
\tag{C1}
\]

其中整个算子压缩到 Q。输出对数的任意零延拓不改变在 Q 上的二次型。定义

\[
\Phi_F(\sigma\Vert\rho)
=D(\sigma\Vert\rho)+2D(E\sigma\Vert E\rho)-2D(F\sigma\Vert F\rho).
\tag{C2}
\]

**命题 C1（有限比较恒等式）。**

\[
\boxed{
t_F(\sigma)-t_F(\rho)
=\operatorname{Tr}(\sigma-\rho)A_F(\rho)
+\Phi_F(\sigma\Vert\rho).
}
\tag{C3}
\]

证明：对任何两个同支持面上的态 x,y，

\[
S(x)-S(y)=-\operatorname{Tr}(x-y)\log y-D(x\Vert y).
\]

分别用于输入、Bob、环境，按 t_F=2S(F rho)−2S(E rho)−S(rho) 合并，即得 (C3)。此外

\[
\operatorname{Tr}\rho A_F(\rho)=t_F(\rho).
\tag{C4}
\]

没有对 sigma−rho 作小量展开，也没有遗漏奇异端点；只要求 sigma 的支持不超出 rho 的支持。

由 Bob 数据处理和环境相对熵非负，

\[
\Phi_F(\sigma\Vert\rho)\ge-D(\sigma\Vert\rho),
\]

故得到全局有限下界

\[
\boxed{
t_F(\sigma)-t_F(\rho)
\ge\operatorname{Tr}(\sigma-\rho)A_F(\rho)-D(\sigma\Vert\rho).
}
\tag{C5}
\]

## 3. 无需局部优化的 Gibbs 信用

定义 Q 上的合法状态

\[
\sigma_*:=\frac{2^{\log\rho+A_F(\rho)}}{Z_F(\rho)},
\qquad
Z_F(\rho)=\operatorname{Tr}_Q 2^{\log\rho+A_F(\rho)}.
\tag{C6}
\]

矩阵指数定义使 sigma_* 在同一面内正定。它由 rho 和 F,E 的作用直接给出，不含 a_n 或未知最优输入。

**命题 C2（显式有限信用）。**

\[
\kappa_F(\rho):=\log Z_F(\rho)-t_F(\rho)
=D(\rho\Vert\sigma_*)\ge0,
\tag{C7}
\]

\[
\boxed{
t_F(\sigma_*)-t_F(\rho)\ge\kappa_F(\rho).
}
\tag{C8}
\]

更精确地，

\[
\boxed{
t_F(\sigma_*)-t_F(\rho)
=D(\rho\Vert\sigma_*)
+2\{D(\sigma_*\Vert\rho)-D(F\sigma_*\Vert F\rho)
+D(E\sigma_*\Vert E\rho)\}.
}
\tag{C9}
\]

证明：由 (C6)，

\[
\log\sigma_* -\log\rho=A_F(\rho)-\log Z_F(\rho).
\]

以 rho 取期望并用 (C4)，即得 (C7)。以 sigma_* 取期望给

\[
\operatorname{Tr}(\sigma_*-\rho)A_F(\rho)
=D(\sigma_*\Vert\rho)+\log Z_F(\rho)-t_F(\rho).
\]

代入 (C3)，得到 (C9)；其中大括号非负，因 D(F sigma_*||F rho)≤D(sigma_*||rho)。

这是真正的有限改进证书，可直接用作 COMMON 中分支的 sigma_ih；实际改进 c_ih 可以比 kappa 更大。再应用 R27 显式 Schur 完成，即得到合法 zeta_ih 及物理支撑成本。

对 0<theta≤1，还可定义 sigma_theta∝2^{log rho+theta A}。同一证明给

\[
t_F(\sigma_\theta)-t_F(\rho)
\ge\theta^{-1}\log\operatorname{Tr}2^{\log\rho+\theta A}-t_F(\rho)\ge0.
\tag{C10}
\]

最后一个非负性可由 Gibbs 变分公式，在变分中取原态 rho 得到。

**不能过度推断：**kappa=0 当且仅当 sigma_*=rho，即 A_F(rho)=t_F(rho)I_Q。它是该面的驻点条件，不是全局最优条件。纯输入的面只有一维，故此信用恒为零；实际小 p 的 K_4 却有严格正的混态得分（见第7节）。因此不能靠重复面内 Gibbs 步骤宣称全局优化。

## 4. 支撑开启：显式误差，不以谱地板作假设

设分支输入总维数为 d，pi=I/d。对任意 rho（包括奇异态）和 0<epsilon<1，令

\[
\rho_\epsilon=(1-\epsilon)\rho+\epsilon\pi.
\]

这是一个明确的比较输入，不声称原物理过程免费实施了混合。对二元准备 ensemble，记输入、Bob、环境 Holevo 量为 chi_A,chi_B,chi_E。直接熵展开给

\[
t_F(\rho_\epsilon)
=(1-\epsilon)t_F(\rho)+\epsilon t_F(\pi)
+2\chi_B-2\chi_E-\chi_A.
\tag{C11}
\]

由数据处理 0≤chi_E≤chi_A≤h_2(epsilon)，且 chi_B≥0，

\[
t_F(\rho_\epsilon)-t_F(\rho)
\ge\epsilon[t_F(\pi)-t_F(\rho)]-3h_2(\epsilon).
\tag{C12}
\]

因为 t_F(rho)=S(rho)−2I(R:E) 且 0≤I(R:E)≤2S(rho)，

\[
-3\log d\le t_F(\rho)\le\log d.
\]

故

\[
\boxed{
t_F(\rho_\epsilon)-t_F(\rho)
\ge-4\epsilon\log d-3h_2(\epsilon).
}
\tag{C13}
\]

从 faithful rho_epsilon 构造第3节 sigma_*(rho_epsilon)，再明确比较它与原 rho 的实际得分，选二者中的较高者 sigma_sel，得到

\[
\boxed{
t_F(\sigma_{\rm sel})-t_F(\rho)
\ge\left[\kappa_F(\rho_\epsilon)-4\epsilon\log d-3h_2(\epsilon)\right]_+.
}
\tag{C14}
\]

若 t_F(pi) 已知，应用更精细的 (C12) 替代 4epsilon log d。该结论提供合法支撑开启及有限信用，却没有证明必定出现正信用，也没有给未知全局最优值的逼近速率。

## 5. 与同一 ensemble 直接匹配的另一种有限信用

若 rho=sum_z p_z rho_z 是任何明确准备分解，熵展开给

\[
\sum_zp_z t_F(\rho_z)-t_F(\rho)
=\chi_A+2\chi_E-2\chi_B.
\tag{C15}
\]

在原态与 ensemble 成员中选择得分最高者，可构造信用至少

\[
\left[\chi_A+2\chi_E-2\chi_B\right]_+.
\tag{C16}
\]

这是“同一准备方向”下精确匹配的信用，不需要 Hessian 或小扰动。仍缺的是：由正联合 Xi 所涉及的同一实际加权误差关系，构造这样一个在局部具有足够大 (C15) 的 ensemble。独立寻找一个好看的 ensemble 不完成该桥梁。

## 6. 仪器证书的精确算术含义与确定性叶选择

沿 COMMON 的定义，令

\[
s_{ih}=t_{K_n}(\zeta_{ih}),\qquad
a_{ih}:=e_{ih}+s_{ih}-t_{F_{ih}}(\sigma_{ih})\ge0.
\]

a_ih 仅为该比较不等式的转换松弛，不是 a_n。则严格相消得到

\[
\boxed{
\mathcal E_{\mathcal T}+\mathcal U_{\mathcal T}
=t_{K_n\otimes K_n}(\tau)
-\sum_hq_h(s_{1h}+s_{2h})
+\sum_hq_h(a_{1h}+a_{2h}).
}
\tag{C17}
\]

证明：把 c_ih=t_Fih(sigma_ih)−t_Fih(omega_ih) 代入 U_T，再用 t_joint,h=t_F1h(omega_1h)+t_F2h(omega_2h)+Xi_h 及根得分仪器恒等式。所有价格 P_T 完整相消，没有近似。

因此，若实际数值分差可以直接计算而将 a_ih 去掉，证书的实质就是构造两个合法局部比较态。历史树本身不会凭记账自动产生 converse；必须解释它为何能够选择好比较态。

而且，外部局部重新优化不要求保留树的概率重心。对每块分别选

\[
h_i^*\in\arg\max_h s_{ih},\qquad
\Gamma_{\mathcal T}:=\sum_{i=1}^2\left[\max_hs_{ih}-\sum_hq_hs_{ih}\right]\ge0.
\]

两个块可以选不同叶子；所得两个根比较态均独立合法。由于 a_n≥max_h s_ih，(C17) 给出

\[
\boxed{
g_n(\tau)
\le\mathcal E_{\mathcal T}+\mathcal U_{\mathcal T}
-\Gamma_{\mathcal T}-\sum_hq_h(a_{1h}+a_{2h}).
}
\tag{C18}
\]

稀有但高得分的合法比较态在 max_h s_ih 中无需按 q_h 打折。其使用属于外部比较输入的选择，不是原 Alice–Bob 协议得到免费后选择。平均输入熵只减少常数的定理，不限制某个稀有被选叶子的熵变化；但每个可逆叶子仍保持精确秩。

**新困难的更精确表述：**不能通过枚举任意巨大历史树及全部输入，把 max_h s_ih 重新变成 a_n。需要由同一实际加权误差证据直接指定有限、受控的候选和一个可证明有效的选择规则。(C18) 提供可用的选择信用，不保证它足以支付全部 G_n。

## 7. 实际 K_n 中原始 Hermitian lift 方差不能仅由局部亏损支付

令 W:A→BE 是实际 K_n 的最小 Stinespring 等距，E=K_n^c。对 faithful rho、Hermitian H，考虑所有无偏 Hermitian bath observable J，满足 E^dagger(J)=H。定义最小额外二阶矩

\[
\nu_\rho(H)=\min_{J=J^\dagger:\ E^\dagger J=H}
\{\operatorname{Tr}(E\rho)J^2-\operatorname{Tr}\rho H^2\}.
\tag{C19}
\]

physical29 已独立给出该二次优化的显式逆算子公式；这里只证明支付所需的范围障碍。

实际带权 Gram C_n>0 使 E(X)=C_n^(1/2)(I_B tensor X)C_n^(1/2) 为线性单射，故 E^dagger 在 Hermitian 空间上满射，(C19) 可行。当 rho>0 时 E rho 在最小 bath 上正定，目标二次型 coercive，故最小值达到。Kadison 不等式给 nu≥0。

**命题 C3。**若 Bob 信道 K_n 线性单射，则对任意非标量 H，nu_rho(H)>0。

证明：令 S=(I_B tensor J)W−WH。由无偏性直接展开，

\[
S^\dagger S=E^\dagger(J^2)-H^2.
\]

若某个最优 J 给 nu=Tr rho S^dagger S=0，rho faithful 推出 S=0，即 (I tensor J)W=WH。因 J,H Hermitian，也有 W^dagger(I tensor J)=HW^dagger。于是对任意输入 X，

\[
K_n([H,X])
=\operatorname{Tr}_E[(I\otimes J)WXW^\dagger-WXW^\dagger(I\otimes J)]=0.
\]

Bob 线性单射推出 [H,X]=0 对所有 X 成立，所以 H 是标量，矛盾。实际退极化的 Pauli 乘子 lambda=1−4p/3>0，故 K_n 确实单射。

为了使此障碍发生在真正的局部最大值上，取实际 K_4，其完整 singlet 输入维数为 2。令 pi=I_2/2、h_4(p)=h_2(p)+p log_2 3。实际环境的 Pauli 记录对角分布为四位点独立错误分布，故

\[
S(E\pi)\le4h_4(p),\qquad
I(R:E)_\pi\le2S(E\pi)\le8h_4(p),
\]

\[
t_{K_4}(\pi)\ge1-16h_4(p).
\tag{C20}
\]

对 0<p≤2^(-10)，由 h_2(p)≤p[log_2(1/p)+log_2 e]、log_2 e<2、log_2 3<2，以及 p(log(1/p)+4) 在该区间递增，

\[
h_4(p)<14/1024,\qquad
t_{K_4}(\pi)>25/32>0.
\tag{C21}
\]

所有纯输入的 t 均为零，所以 K_4 的任意全局最大值 rho_* 都不是纯态；逻辑维数为2，故 rho_* faithful。此时局部亏损 delta(rho_*)=a_4−t(rho_*)=0，命题 C3 却给任意非标量 H 的 nu_rho_*(H)>0。

因此不存在普适的

\[
\nu_\rho(H)\le f(\delta(\rho)),\qquad f(0)=0,
\tag{C22}
\]

即使只要求实际 K_4、上述显式小噪声区间。这是原始无偏 lift 额外方差的支付障碍；它不否定包括 Bob 方差、联合条件信息以及局部选择信用的完整 signed 比较。原始正方差不能一项一项粗暴收费。

## 8. 与全局最优性真正等价的校准比较（非构造性定位）

若 rho_* 是 F 的全局最优输入，在其支持 Q 内 faithful，则固定面上的变分给

\[
A_F(\rho_*)=t_F(\rho_*)I_Q.
\]

代入 (C3)，对所有支持在 Q 内的 sigma 得到

\[
\boxed{
D(\sigma\Vert\rho_*)+2D(E\sigma\Vert E\rho_*)
\le2D(F\sigma\Vert F\rho_*).
}
\tag{C23}
\]

这是局部最优价格校准过的相对熵比较，直接来自全局最优性，不是可免费使用的新噪声定理。若两个局部最优态均 full rank，产品参考的 A 算子分裂为标量之和，联合净收益恰好衡量 (C23) 对两个实际信道的张量化失败。对 rank-deficient 最优输入必须保留支持外的竞争者，不能把 (C23) 免费扩展至全部输入。

这为 A 的完整比较工作提供了一个精确接口：问题是校准后的比较能否以受控成本适应真实量子边界，而不是未校准方差大小本身。

## 9. 主线结论

本轮补上的是具体局部比较态的生成公式和有限信用证书；同时把仪器路线中的实际证明负担明确为受控的比较态选择。尚未证明正联合收益必然使这些显式信用足够大，也没有得到统一 r_n 或 G_n 的有效尾界。

下一步应将 (C6)/(C14)/(C16) 与同一个真实加权误差见证连接，研究其确定性选择收益 (C18)。若该连接只能给驻点信息，应及时转向有限变分或支持开启；若只能支付原始 lift 方差，则 (C22) 已给出实际模型中的明确障碍。

## 10. 与 B29 平衡实际滤波完全匹配的有限局部信用

这是本轮 A/B/C 交界处更直接的正面结果。取实际 k 位点、SU(2) 不变的 Hermitian X，且 ||X||≤1。B29 构造 T_X 满足 (I tensor T_X)W=WX。固定 M>||T_X||，令

\[
c=(1+\epsilon^2M^2)^{-1/2},\qquad
A_\pm=c(I\pm\epsilon T_X)/\sqrt2,
\]
\[
A_f=c\epsilon\sqrt{M^2I-T_X^\dagger T_X}.
\tag{C24}
\]

取 0<epsilon<1，两个成功后验的输入滤波 I±epsilon X 正定；二者的规范信道均为 K_n。三分支在实际环境上严格完备。以下只用该同一个 X，不另选一个方便的局部方向。

### 10.1 成功比较输入及其有限响应

对任意原输入 rho（允许奇异），记

\[
m=\operatorname{Tr}\rho X,\quad z=\operatorname{Tr}\rho X^2,\quad
d_\pm=1\pm2\epsilon m+\epsilon^2z,
\]
\[
\rho_\pm=(I\pm\epsilon X)\rho(I\pm\epsilon X)/d_\pm,
\quad
p_\pm=\frac{d_\pm}{2(1+\epsilon^2z)}.
\tag{C25}
\]

令条件于成功后的准备平均为

\[
\bar\rho_\epsilon=\sum_\pm p_\pm\rho_\pm
=\frac{\rho+\epsilon^2X\rho X}{1+\epsilon^2z}.
\tag{C26}
\]

直接定义同方向的有限得分响应

\[
\mathscr D_{F,\epsilon}(\rho;X)
:=\sum_\pm p_\pm t_F(\rho_\pm)-t_F(\rho).
\tag{C27}
\]

由 (C15) 用于同一个成功 ensemble，得到精确式

\[
\boxed{
\mathscr D_{F,\epsilon}(\rho;X)
=t_F(\bar\rho_\epsilon)-t_F(\rho)
+\chi_A+2\chi_E-2\chi_B.
}
\tag{C28}
\]

因此，在明确给出的三个合法输入 rho,rho_+,rho_- 中直接选择最高得分者，其信用至少为 [mathscr D]_+。式 (C28) 不需任何最小谱或线性化，也没有把两个不同实验的最优测量混到一起。

不能单独丢弃 t(bar rho)−t(rho) 这一漂移项。平衡的物理滤波不保证其规范输入平均仍为 rho；忽略它会给错误的二阶比较。

### 10.2 同一实际失败分支和完整价格

实际成功总概率和失败概率为

\[
q_s=\frac{1+\epsilon^2z}{1+\epsilon^2M^2},\qquad
\eta=\frac{\epsilon^2(M^2-z)}{1+\epsilon^2M^2}.
\tag{C29}
\]

令 D_0=M²I−X²>0。失败规范输入与失败规范信道均与 epsilon 无关：

\[
\rho_f=\frac{D_0^{1/2}\rho D_0^{1/2}}{M^2-z},\quad
W_f=(I\otimes\sqrt{M^2I-T_X^\dagger T_X})W D_0^{-1/2}.
\tag{C30}
\]

因此完整实际仪器价格满足

\[
\boxed{
\mathcal P(\rho)
=q_s\mathscr D_{K_n,\epsilon}(\rho;X)
+\eta\{t_{F_f}(\rho_f)-t_{K_n}(\rho)\}.
}
\tag{C31}
\]

证明：对实际三分支使用精确匹配式 t_K(rho)=q_+t_K(rho_+)+q_-t_K(rho_-)+eta t_Ff(rho_f)−P，其中 q_±=q_s p_±，再整理。

R27 给出失败的明确合法完成态 zeta_f，使

\[
t_{K_n}(\zeta_f)\ge t_{F_f}(\rho_f)-\mathfrak C_k.
\]

更精确地保留实际可计算分差 ell_f=t_Ff(rho_f)−t_K(zeta_f)≤Ck，则三分支平均信用严格等于 P−eta ell_f，而不仅是下界 P−eta Ck。

故四个明确状态 rho,rho_+,rho_-,zeta_f 的最佳成员 sigma_sel 满足

\[
\boxed{
t_{K_n}(\sigma_{\rm sel})-t_{K_n}(\rho)
\ge\max\{0,\mathscr D_{K_n,\epsilon}(\rho;X),
\mathcal P(\rho)-\eta\ell_f\}
\ge\max\{0,\mathscr D_{K_n,\epsilon}(\rho;X),
\mathcal P(\rho)-\eta\mathfrak C_k\}.
}
\tag{C32}
\]

第一项来自允许保留原态；第二项来自成功条件平均；第三项来自三分支转换后的平均。失败没有被丢弃。失败价格 eta Ck 为 O(epsilon²)，与同一平衡方向的有限成功响应处于同一阶。

式 (C32) 不保证某项严格正，更不保证可支付任意正 Xi；它新增的是“具体实际操作—有限局部信用—失败成本”在同一方向和同一强度下的严格接口。

### 10.3 正确的二阶量同时包含漂移和熵曲率

当 rho 在所考虑输入面内 faithful，且 X 保持该面时，可以取通常的熵 Hessian。令

\[
u=\{X,\rho\}-2m\rho,\quad Z=X\rho X.
\]

记 Q_omega(Y)=int_0^infty Tr Y(omega+s)^(-1)Y(omega+s)^(-1)ds。则

\[
\boxed{
\mathscr D_{F,\epsilon}(\rho;X)
=\epsilon^2\mathscr Q_F(\rho;X)+O_\rho(\epsilon^4),
}
\tag{C33}
\]

\[
\boxed{
\mathscr Q_F(\rho;X)
=\operatorname{Tr}Z[A_F(\rho)-t_F(\rho)I]
+\frac{Q_\rho(u)+2Q_{E\rho}(Eu)-2Q_{F\rho}(Fu)}{2\ln2}.
}
\tag{C34}
\]

证明：使用输入正算子 M 上的齐次透视函数

\[
g_F(M)=(\operatorname{Tr}M)t_F(M/\operatorname{Tr}M)
=2S_h(FM)-2S_h(EM)-S_h(M)
-(\operatorname{Tr}M)\log(\operatorname{Tr}M),
\]

其中 S_h(M)=−Tr M log M。其一阶导数在 rho 为 A_F(rho)，二阶导数在 Y 上为

\[
\frac{Q_\rho(Y)+2Q_{E\rho}(EY)-2Q_{F\rho}(FY)-(\operatorname{Tr}Y)^2}{\ln2}.
\]

取 M_±=rho±epsilon{X,rho}+epsilon²Z。平均 g_F(M_+),g_F(M_-) 后奇次项相消，再除以 1+epsilon²z。齐次性使二阶型可把 Y={X,rho} 换成 traceless u=Y−2m rho，得到 (C33)–(C34)。

这里 O_rho 不声称输入统一；当谱趋近边界或 X 改变原输入支持时，不能把这个展开免费用于统一界，应直接使用所有输入均有效的有限式 (C28)、(C31)、(C32)。

## 11. 满秩 Gibbs 固定点也可能在实际模型中严格次优

此节给出有限块范围检验，不是 G_n 尾界。q=1/4 时，下列对称克隆等距的 B 和 E_1 边缘相同，均为 N_q：

\[
W_q|0\rangle=\sqrt{2/3}|00\rangle|0\rangle
+\sqrt{1/6}(|01\rangle+|10\rangle)|1\rangle,
\]
\[
W_q|1\rangle=\sqrt{2/3}|11\rangle|1\rangle
+\sqrt{1/6}(|01\rangle+|10\rangle)|0\rangle.
\tag{C35}
\]

前两因子为 BE_1，末因子为 E_2。两向量正交归一；直接部分迹给 N_q(|0><0|)=diag(5/6,1/6)、N_q(|0><1|)=(2/3)|0><1|。因此 I(R:E_1^nE_2^n)≥I(R:E_1^n)=I(R:B^n)，加上纯化恒等式 I(R:E)+I(R:B)=2S(rho)，得到

\[
t_{K_{n,q}}(\rho)\le-S(\rho).
\tag{C36}
\]

现在 N_p=(4p)N_q+(1−4p)id。给 Bob 保留每个位置的独立混合标志，丢弃标志得到原 K_n，故 Bob 数据处理给 t_K≤t_flag。有旗标扩展可在 Bob 与环境各保留标签副本，标签 Shannon 熵相消，得分等于分支得分平均。全部选择 N_q 的概率为 w=(4p)^n，其得分至多 −S(rho)，其余分支对任意信道均有 t≤S(rho)。故

\[
\boxed{t_{K_{n,p}}(\rho)\le[1-2(4p)^n]S(\rho).}
\tag{C37}
\]

当 (4p)^n≥1/2 时 a_n=0，因为纯输入给0。这里 n 固定，门槛随 n 改变，不能令 n→∞ 后误读成整个该 p 区间的量子容量为零。也没有使用旗标扩展得分最大值的可加性。

完整 singlet A_n 是 S_n 不可约 Specht 模块 (n/2,n/2)，而实际噪声对物理置换协变。故在 pi_n=I/d_n 上，(C1) 的 A_K(pi_n) 与所有输入置换交换。Schur 引理给

\[
A_{K_n}(\pi_n)=t_{K_n}(\pi_n)I,
\quad\sigma_*(\pi_n)=\pi_n,\quad\kappa_{K_n}(\pi_n)=0.
\tag{C38}
\]

对偶数 n≥4，当 (4p)^n>1/2 时，(C37) 给 t(pi_n)<0，而纯输入给0。因此 pi_n 是严格次优的满秩 Gibbs 固定点。n=4 的整个区间 p>2^(-1/4)/4 都如此；纯有理子区间 7/32≤p<1/4 上有

\[
t_{K_4}(I_2/2)\le1-2(7/8)^4=-353/2048<0,\qquad a_4=0.
\tag{C39}
\]

所以“支撑开启后 Gibbs 信用为零”不能作为局部全局最优认证。需要联合误差见证指导有限比较和确定性叶选择。

## 12. 同一个块1探针在块2产生的明确 steering 信用

取第10节的 X 作用在块1，两个输入块仍分别通过实际 K_n。两个成功后验记为 tau_±，其块2边缘为 tau_{2±}。一般 X 下，

\[
\sum_\pm p_\pm\tau_{2\pm}
=\frac{\tau_2+\epsilon^2\operatorname{Tr}_1(X\tau X)}{1+\epsilon^2z}.
\tag{C40}
\]

若 X²=I（实际物理 transposition 即为这样的合法 SU(2) 不变方向），由块1部分迹的循环性 Tr_1 X tau X=Tr_1 X² tau=tau2，且 z=1，故成功 steering ensemble 的重心恰为 tau2。

因此同一个真实检验明确给出块2比较输入 tau_{2+},tau_{2-}，其平均信用

\[
\mathscr D_2:=\sum_\pm p_\pm t_K(\tau_{2\pm})-t_K(\tau_2)
=\chi_{A_2}+2\chi_{E_2}-2\chi_{B_2}.
\tag{C41}
\]

选择原 tau2 与两个 steering 状态中得分最高者，给实际局部信用至少 [mathscr D2]_+。该信用不是另找一个与联合输入无关的 ensemble。

令 mathscr D1 为块1成功响应、mathscr D12 为联合成功响应。由得分相互作用的定义，

\[
\mathscr D_{12}-\mathscr D_1-\mathscr D_2
=\sum_\pm p_\pm\Xi_{K,K}(\tau_\pm)-\Xi_{K,K}(\tau).
\tag{C42}
\]

当 X²=I，失败输入效应为标量，故失败规范联合输入仍为 tau，失败局部信道为 F_f tensor K。以 Xi_f 表示它的相互作用，以 P1、P12 表示同一仪器的局部完整参考价格和联合价格。分别使用 (C31) 并相减，整理得到

\[
\boxed{
\Xi_{K,K}(\tau)
=q_s\sum_\pm p_\pm\Xi_{K,K}(\tau_\pm)
+\eta\Xi_{F_f,K}(\tau)
+(\mathcal P_1-\mathcal P_{12})+q_s\mathscr D_2.
}
\tag{C43}
\]

这是同一实际操作下的有限相关—信用平衡式。右侧的 steering 信用可用明确块2比较态支付，价格曲率的符号在 R28 已知；但是两个成功分支和失败分支的 Xi 均仍需控制，不能将 (C43) 当成自动收缩。

更显式地令 T=Tr_1(X tau)，它因部分迹循环性为 Hermitian，m=Tr T，r=2epsilon/(1+epsilon²)，则

\[
p_\pm=(1\pm rm)/2,\qquad
\tau_{2\pm}=(\tau_2\pm rT)/(1\pm rm).
\tag{C44}
\]

这个公式展示了同一 X 读取的跨块算子关系 T−m tau2。它只读取一个实际可实现方向；不能用任意辅助参考上的 HJW 分解替代这种受限 steering。

## 13. 同一实际控制的两个测量基：失败分支精确相消

B29 进一步观察到，第10节平衡仪器是共同三 Kraus 仪器

\[
B_0=cI,\qquad B_1=c\epsilon T_X,\qquad B_f=A_f
\tag{C45}
\]

在前两维结果空间作 Hadamard 旋转，即 A_±=(B_0±B_1)/sqrt2，失败保持原样。两套仪器都是同一实际环境上的合法分析操作。

原始基的两个成功概率为 r0=c²、r1=c²epsilon²z；后验根信道输入为 rho 和 rho_X=XrhoX/z（z=0 的零概率项略去）。后者作为 K_n 的明确输入是合法 singlet；若规范分支信道包含 X 的极分解酉，它正好吸收在 rho_X 中。两个成功 ensemble 的重心都为 (C26) 的 bar rho，且失败输入、失败信道、失败概率完全一致。

分别对两套仪器用匹配得分恒等式，直接相减得到

\[
\boxed{
\mathcal P_{\rm bal}-\mathcal P_{\rm prim}
=q_s\left[
\sum_\pm p_\pm t_K(\rho_\pm)
-\frac{t_K(\rho)+\epsilon^2z\,t_K(\rho_X)}{1+\epsilon^2z}
\right].
}
\tag{C46}
\]

若 X 是一个实际物理置换 involution，则 z=1，且实际信道置换协变使 t_K(XrhoX)=t_K(rho)。因此

\[
\boxed{
\mathcal P_{\rm bal}-\mathcal P_{\rm prim}
=q_s\mathscr D_{K,\epsilon}(\rho;X).
}
\tag{C47}
\]

所以这一类明确局部信用，等于同一控制在两个测量基之间改变所产生的实际价格差；失败分支已精确相消。这个关系为二基条件信息/信息排斥方法提供具体对应物，不能单凭“两个互补基”就推断价格差有统一正下界。

## 14. 联合近最优性校准同一双基响应

此节使用 D29 在 agents/terminal.md 中证明的 spectator 版本局部分支比较：一个 k 位点实际失败分支保留另一个实际 K_n 时，

\[
\max_\omega t_{F_f\otimes K_n}(\omega)\le b_n+\mathfrak C_k.
\tag{C48}
\]

这不把右侧换成 2a_n，因此不会循环宣称 G_n 已被支付。

令 X 为块1中的实际置换 involution，tau 为任意联合输入，

\[
\Delta_{12}=b_n-t_{K_n\otimes K_n}(\tau)\ge0.
\]

对两基原始仪器，两个成功输入为 tau 与 (X tensor I)tau(X tensor I)，其联合得分因物理置换协变而完全相同；失败规范输入仍是 tau。因此

\[
\mathcal P_{{\rm prim},12}
=\eta\{t_{F_f\otimes K_n}(\tau)-t_{K_n\otimes K_n}(\tau)\}.
\]

价格非负、(C48) 和近最优缺口共同给

\[
0\le\mathcal P_{{\rm prim},12}
\le\eta(\mathfrak C_k+\Delta_{12}).
\tag{C49}
\]

同一控制的测量基改变给

\[
\mathcal P_{{\rm bal},12}
=\mathcal P_{{\rm prim},12}+q_s\mathscr D_{12}.
\]

左侧非负，且每个合法成功输入的得分至多 b_n，故

\[
\boxed{
-\frac{\eta}{q_s}(\mathfrak C_k+\Delta_{12})
\le\mathscr D_{12}\le\Delta_{12}.
}
\tag{C50}
\]

这是有限 epsilon、全输入有效的联合近最优响应窗口，没有预设两个局部边缘近最优。因为 X²=I，eta/q_s=epsilon²(M²−1)/(1+epsilon²)，所以精确联合最优输入 Delta12=0 时，

\[
-\frac{\epsilon^2(M^2-1)}{1+\epsilon^2}\mathfrak C_k
\le\mathscr D_{12}\le0.
\tag{C51}
\]

用 (C42)，同一个检验导致的相互作用变化因此满足

\[
\boxed{
\mathscr D_1+\mathscr D_2-\Delta_{12}
\le\Xi(\tau)-\sum_\pm p_\pm\Xi(\tau_\pm)
\le\mathscr D_1+\mathscr D_2
+\frac{\eta}{q_s}(\mathfrak C_k+\Delta_{12}).
}
\tag{C52}
\]

其中 mathscr D1 由块1的两个成功比较输入实现，mathscr D2 由块2的同一 steering ensemble 实现。两者正部均是明确局部选择信用；联合松弛则由实际失败概率支付。这正是同一误差方向下的“检验—局部信用—联合近最优性”有限联系。

它尚未证明任何 Xi 收缩量必定为正。若需要继续迭代，不能把多次相对于同一根态的选择信用直接相加，必须构造实际更新后的比较态并保留对应的全历史松弛。没有该新增结构，(C52) 仍不能导出 G_n 尾界。

## 15. 置换 involution 的失败分支可用二元熵直接支付

本节将 E29 审核得到的精确 Bob 降解结构进一步变成显式得分界。它比第14节的通用 Schur 成本更强，且给直接的合法比较输入。

当 X 是实际置换 involution，记 Bob 上相应酉为 U，满足 U²=I、K∘Ad_X=Ad_U∘K。第10节的失败效应为标量，Bob 映射满足

\[
F_f=\frac{M^2K-\operatorname{Ad}_U\circ K}{M^2-1}.
\tag{C53}
\]

这是实际环境构造给出的 CP 信道，不是任意差映射的正性假设。定义真正的随机酉信道

\[
\mathcal D_U=\frac{M^2\operatorname{id}+\operatorname{Ad}_U}{M^2+1},
\quad q=\frac1{M^2+1}.
\]

利用 (Ad_U)²=id 直接相乘得到

\[
\boxed{K=\mathcal D_U\circ F_f.}
\tag{C54}
\]

因此失败分支是受控制的对称性去卷积，Bob 经一层二元随机酉噪声又回到原信道。

**命题 C4（二元熵支付，保留任意实际 spectator）。**对任何输入 rho 和任何另一个实际信道 L，

\[
\boxed{
0\le t_{F_f\otimes L}(\rho)-t_{K\otimes L}(\rho)
\le2h_2\!\left(\frac1{M^2+1}\right).
}
\tag{C55}
\]

证明：t=2I_c−S(input)。左侧由 Bob 数据处理非负。以 B' 表示去卷积后的全部 Bob 输出（包括 spectator 输出），E 表示其完整环境。将二元随机酉 D_U 用一个 qubit Z 实现。随机酉平均使 S(B_after)≥S(B')；而

\[
S(EZ)-S(E)\le S(Z)\le h_2(q),
\]

最后一步因 Z 的固定对角概率为 (1−q,q)。因此相干信息的损失

\[
I_c(F_f\otimes L,\rho)-I_c(K\otimes L,\rho)
=S(B')-S(B_{\rm after})+S(EZ)-S(E)
\]

至多 h_2(q)，乘以2即得。该证明没有丢弃 spectator 或缩小逻辑参考。

于是每个失败分支可以直接选 SAME input 作为根合法比较态，成本

\[
e_f=2h_2(1/(M^2+1)),
\tag{C56}
\]

不再需要通用 Ck。因为 canonical failure input 未改变，rho 本身就是合法 A_n 输入。对于局部信用，实际完成分差为 ell_f=t_Ff(rho)−t_K(rho)，满足 0≤ell_f≤e_f。

原始价格恒为 eta[t_Ff−t_K]，(C55) 直接对 SAME input 适用，所以不再需要用联合最优值作比较。对所有联合输入均有 0≤P_prim,12≤eta e_f；结合全局近最优性给出的上界，响应窗口因此改进为

\[
\boxed{
-\frac{2\eta}{q_s}h_2(1/(M^2+1))
\le\mathscr D_{12}\le\Delta_{12}.
}
\tag{C57}
\]

该下界对任意根输入成立；仅右侧使用近最优性。相互作用窗口 (C52) 中的上端松弛也改为 eta e_f/q_s，不含 Delta12。在精确联合最大值处，负向响应的支付为

\[
\frac{2\epsilon^2(M^2-1)}{1+\epsilon^2}
h_2(1/(M^2+1)).
\tag{C58}
\]

当 M 很大时，(M²−1)h_2(1/(M²+1))=O(log M)，不同于用 Ck 得到的 M²Ck。这里的结论是实际二元控制的成本改善，不能据此推断整个 G_n 的渐近形状。

在本特殊 involution 情形，可以直接取失败比较态 zeta_f=rho，实际分差 ell_f=t_Ff(rho)−t_K(rho)。因此完整三分支转换后的加权信用严格等于

\[
\mathcal P_{\rm bal}-\eta\ell_f=q_s\mathscr D_{K,\epsilon}(\rho;X).
\tag{C58a}
\]

选择原 rho、rho_+、rho_- 中的最高分者，信用至少 [mathscr D]_+，已经不小于 [P_bal−eta ell_f]_+。这两项不能当成两笔独立信用相加；失败没有产生新的输入候选，它的作用是实际信道去卷积与二元熵支付。

E29 还证明（见 agents/audit.md 的对应机制证明），同一个 Bob 降解的链式法则给

\[
\Xi_{K,L}(\tau)-\Xi_{F_f,L}(\tau)
=2I(B_2:Z\mid B_1)+2I(E_2:Z\mid B_1B_2R)\ge0.
\tag{C59}
\]

因此失败不会增加原始 Xi。仍不能从这里推断净 G 单调：局部最优值也随失败信道改变，需保留所有得分信用。当前新增的是一个具体、有限、同时具有 CP 实现、二元熵支付和符号控制的共同机制。

## 16. 二元熵支付推广到任意有限首次失败停止树

以下树每一步都用第10节的实际置换 involution 探针，两个成功结果均可继续，第一次失败即停止。X、epsilon、M 可以随全部过去成功记录自适应变化；必须始终是同一实际噪声实验上可组合的环境操作。这里只断言有限树。

### 16.1 完整参考—记录信息按失败概率收费

单步失败效应为 eta I，成功总效应为 q_s I，故失败/成功标志 F 对任意参考 R 独立。给定成功，符号记录的输入 POVM 为

\[
D_\pm^{\rm succ}=(I\pm rX)/2,\qquad r=2\epsilon/(1+\epsilon^2).
\tag{C60}
\]

这是先对 X 作理想二值投影测量，再经交叉概率 (1−r)/2 的二元对称经典信道得到符号。对任意参考扩张，记录 cq 态也有同一 Markov 分解，故数据处理和二元信道的容量界给

\[
I(R:\pm\mid F=s)\le\phi(r):=1-h_2((1-r)/2)\le r^2.
\tag{C61}
\]

第二个不等式可直接证明：phi(r) 的展开为

\[
\phi(r)=\frac1{\ln2}\sum_{j\ge1}\frac{r^{2j}}{(2j)(2j-1)},
\]

全部系数非负，r=1 时系数和为1，且 r^{2j}≤r²。端点由连续性处理。

因此整个三值单步记录满足

\[
\begin{aligned}
I(R:H)&=q_s I(R:\pm\mid F=s)\\
&\le q_s r^2
=\frac{4\epsilon^2}{(1+\epsilon^2M^2)(1+\epsilon^2)}\\
&=\frac{4}{(M^2-1)(1+\epsilon^2)}\eta
\le\frac4{M^2-1}\eta.
\end{aligned}
\tag{C62}
\]

若全树所有 M_v≥M_0≥3，定义 kappa_0=4/(M_0²−1)≤1/2。对每个节点条件于过去历史重复应用 (C62)，由经典记录链式法则，

\[
\boxed{I(R:H_{\rm tree})\le\kappa_0 P_{\rm fail}\le\tfrac12.}
\tag{C63}
\]

这里 sum_v Pr(reach v)eta_v=P_fail，因为每条路径第一次失败便停止。界控制的是参考—记录互信息，不是记录 Shannon 熵，也不压缩完整条件量子边界。

### 16.2 合法比较与分支最优值的无支撑成本界

所有成功算子 I±epsilon X 正定可逆。沿此前成功路径的乘积为 A_h。第一次失败出现在节点 v 时，当前失败输入效应为 eta_v I，故根到叶的正态更新来自 A_h 的极分解 A_h=U_h|A_h|。规范叶信道为 F_{f,v}∘Ad_{U_h}；全成功叶为 K∘Ad_{U_h}。

对任何规范分支输入 sigma_h，直接取合法完整 singlet 比较态

\[
\zeta_h=U_h\sigma_hU_h^\dagger.
\]

由 (C55)，

\[
t_{F_h}(\sigma_h)\le t_K(\zeta_h)+e_h,
\quad e_h=2h_2(1/(M_v^2+1))
\]

于首次失败叶；全成功叶 e_h=0。这对整个分支输入支持成立，无需删掉重数、访问位置并集或 Schur 完成。对任意实际 spectator 仍成立。

令 alpha_h=max_sigma t_Fh(sigma)，bar_delta_leaf=sum_hq_h[alpha_h−t_Fh(rho_h)]，delta_root=a_n−t_K(rho)。将叶子合为一个实际仪器，精确匹配恒等式给

\[
\boxed{
\bar\delta^{\rm leaf}+\mathcal P_{\rm tree}
\le\delta_{\rm root}+\sum_{h:\rm fail}q_h e_h.
}
\tag{C64}
\]

若 W=P+I(R:H)，结合 (C63)，

\[
\boxed{
\bar\delta^{\rm leaf}+\mathcal W_{\rm tree}
\le\delta_{\rm root}
+\sum_{h:\rm fail}q_he_h+\kappa_0 P_{\rm fail}.
}
\tag{C65}
\]

其中 sum qfail e_h≤2h_2(1/(M_0²+1))P_fail。特别 M_0=3 时，P 支付常数至多 2h_2(1/10)，W 再加1/2，均不随块长、历史深度或访问支持增长。

若在两个实际块上交替操作并在任一块第一次失败时全局停止，每个失败叶只有一个去卷积分支，spectator 版本证明使联合最优值漂移也只付一次 e_h。若每块独立首次失败后才停止该块，则最终至多两个失败，成本按两个实际失败质量相加。两种停止规则不能混写。

跨块自适应的全局首次失败树，其联合价格/联合最优亏损支付是合法的；但不能把它自动解释为两个根边缘各自有一个相同的局部价格实验。远端记录依赖会产生 steering，需要显式保留。局部 (C64)–(C65) 用于单块树或独立局部树；全局树用 b_n 及联合亏损替代 a_n、delta_root。

这个推广替代了本特殊置换族的通用 Ck 支撑比较，但没有证明树能找到足够大的局部信用，也没有控制终端 U_T。令 M 很大可使成本很小，同时成功概率也变小、失败信道趋近原信道；因此小成本本身并不意味着大量提取。
