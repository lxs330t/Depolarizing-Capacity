# 第十九轮主结论：闭合了条件删除，还没有闭合联合增益

本轮完成四路独立推导、真实物理算子证书和交叉审查。最实质的推进是：把此前常数成本的长度 reduction 提升为一个同时控制完整参考、真实环境泄漏、全局近最优缺口和输入相关的精确停止 instrument；进一步用真实退极化环境可以辨认二粒子自旋分支这一事实，建立实际加权信息信用。最终单向 tight \(\sup m/n\) 仍开放。本轮没有产生新的已认证容量数值区间，也没有证明实际联合增益的有效可求和尾。

下面先给出共同符号与结论的逻辑位置，随后完整保留各项全块长证明、文献适用范围、反例和精确算术证书。这里“本轮推导”指相对上一轮研究记录新增的推导，不声称在全部文献中的优先性。

## 1　固定问题，避免混用优化域

所有熵均以 bit 为单位。退极化参数为**总非恒等 Pauli 概率**：
\[
\mathcal N_p=(1-p)\operatorname{id}
+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\quad p\in I\Subset(0,1/4),\quad \lambda_p=1-4p/3.
\]
令 \(A_n=M_{n,0}\) 为完整的偶数 \(n\)-qubit singlet 空间，\(K_{n,p}\) 是其物理嵌入后逐 qubit 施加真实 \(\mathcal N_p\) 的信道。\(R\) 始终是完整输入纯化参考，\(E\) 始终是实际信道的整个互补输出。定义
\[
\begin{aligned}
\ell_K(\tau)&=I(R:E),\\
t_K(\tau)&=2I_c(\tau,K)-S(\tau)
=S(\tau)-2\ell_K(\tau)=2I(R:B)-3S(R),\\
a_n&=\max_{\tau\in\mathcal S(A_n)}t_{K_{n,p}}(\tau),\\
b_n&=\max_{\tau\in\mathcal S(A_n\otimes A_n)}
t_{K_{n,p}\otimes K_{n,p}}(\tau),\qquad G_n=b_n-2a_n\ge0.
\end{aligned}
\tag{O19.1}
\]
依照前轮已经建立的操作归约，原单向任务的渐近速率为
\[
R(p)=Q(\mathcal N_p)=\lim_{n\to\infty,\;n\ {\rm even}}\frac{a_n(p)}n.
\tag{O19.2}
\]
该操作归约是本轮使用的已有结果，不作为本轮新证明。\(A_n\otimes A_n\) 是 \(A_{2n}\) 的真子空间，不能把二者的最大值直接认作相同。

## 2　精确停止删除：成功概率不需要了解输入

随机选择物理对 \(C=\{i,j\}\)，令
\[
P_C=\frac{I-\operatorname{Swap}_C}2,\quad Q_C=I-P_C,
\qquad \pi_n=\frac{n+2}{4(n-1)}.
\]
投影到 \(P_C\) 时删去该纯二粒子 singlet，进入合法 \(A_{n-2}\)；投影到 \(Q_C\) 时保持实际的三重态分支，仍在 \(A_n\)。重复直到首次成功。完整历史记作 \(H\)，步数为 \(T\)。完整 singlet 恒等式给出
\[
\frac1{\binom n2}\sum_C P_C=\pi_n I,\qquad
\Pr(T=t)=\pi_n(1-\pi_n)^{t-1},\quad \mathbb ET=\pi_n^{-1}\le4.
\tag{O19.3}
\]
这不是“可以任选一个有利输入的概率”近似，而是每个条件输入上的精确恒等式。A 分支写出所有有序历史 Kraus 算子，证明保迹、完整参考下的归一化和几何截断误差。

## 3　每步的得分差有更短的二元信息公式

二元投影与随机 SWAP 具有同一个不保留标记的信道：
\[
P_C\rho P_C+Q_C\rho Q_C
=\frac{\rho+U_C\rho U_C^*}2.
\]
随机 SWAP 的公平比特为 \(W\)，物理投影结果为 \(J\)。两者是分别明确的扩张；也可在共同相干 qubit 的互补基中分别测量得到，不能同时视为两个经典结果。真实逐粒子噪声的交换协变性给出
\[
\begin{aligned}
t(\tau)&=\sum_jp_jt(\tau_j)+\Lambda_C(\tau),\\
\Lambda_C&=2I(R:W\mid B)_{\rm swap}
-I(R:J)_{\rm proj}-2I(R:J\mid B)_{\rm proj},\\
-3&\le\Lambda_C\le2.
\end{aligned}
\tag{O19.4}
\]
停止后的有符号成本 \(\mathcal C(\tau)=\mathbb E\sum_{r\le T}\Lambda_r\) 满足
\[
t(\tau)=\mathbb E_Ht(\tau_H)+\mathcal C(\tau),
\quad -3/\pi_n\le\mathcal C\le2/\pi_n.
\tag{O19.5}
\]
由此，上一轮的常数 \(32,64\) 分别改进为
\[
\boxed{0\le a_n-a_{n-2}\le8,\qquad
0\le b_n-b_{n-2}\le16.}
\tag{O19.6}
\]
常数还可由真实噪声信用继续降低，但常数降低本身不能决定渐近容量。

## 4　完整参考与真实泄漏也随 reduction 闭合

虽然 \(H(H)=O(\log n)\)，它对任意**未被该 instrument 操作**的系统 \(Y,Z\) 满足更强的条件信息界
\[
\boxed{I(Y:H\mid Z)\le g_n:=\frac{h_2(\pi_n)}{\pi_n}
\le4h_2(1/4)<3.246.}
\tag{O19.7}
\]
不能把受记录影响的最终 Bob 输出当作这里的未受操作条件系统。

每个详细历史只有一个 Kraus 算子，故条件输入仍有完整纯化参考；于是
\[
\begin{aligned}
S(\tau)-\mathbb E S(\tau_H)&=I(R:H),\\
\mathbb E\ell_{\rm out}
&=\ell_{\rm in}+\frac{\mathcal C-I(R:H)}2
\le\ell_{\rm in}+4.
\end{aligned}
\tag{O19.8}
\]
两个块各删一对时，泄漏增加至多 \(8\)。这条式子保留的是整个真实环境，并没有将环境替换成一个 Pauli 计数或低阶边缘。

若输入的全局得分缺口为 \(\varepsilon\)，终端平均缺口至多 \(\varepsilon+8\)；两个块至多 \(\varepsilon+16\)。进一步，A 分支证明失败历史访问较差全局状态的总加权缺口为显式 \(O((\varepsilon+1)\log n)\)（\(\varepsilon=O(1)\)，辅助输入对数维数为 \(O(n)\)）。所有稀有历史均保留概率权重。这不是“每个分支近最优”，也不是“每个局部边缘近最优”。

## 5　真实环境有不可省略的自旋信息信用

完整 singlet 迫使任意二粒子边缘具有严格形式
\[
\rho_s=sP+(1-s)Q/3.
\]
把此二粒子输入送入真实 \(\mathcal N_p^{\otimes2}\) 的互补信道。定义
\[
\chi_p(s)=I(J:E_{\rm pair}),\qquad
e_p(s)=h_2(s)-\chi_p(s)=H(J\mid E_{\rm pair}).
\tag{O19.9}
\]
相干二元旗标与相对熵数据处理给出
\[
I(W:E\mid RB)\ge I(J:E)\ge\chi_p(s).
\tag{O19.10}
\]
这里 \(E\) 为整个环境，\(E_{\rm pair}\) 只用来给它一个可计算的**下界**；其余环境没有从原账目中丢弃。

因此单步确实具有实际权重所强迫的非负信用：
\[
\begin{aligned}
\Lambda_C&=2e_p(s_C)-d_C,\\
d_C&=2I(W:B)+2\bigl[I(W:E\mid RB)-\chi_p(s_C)\bigr]\\
&\quad+I(R:J)+2I(R:J\mid B)\ge0.
\end{aligned}
\tag{O19.11}
\]
\(e_p\) 对先验 \(s\) 凹，且每次新配对的平均 \(s_C=\pi_n\)。停止过程于是有
\[
\boxed{\mathcal C(\tau)=\kappa_{n,p}-\mathcal F(\tau),\quad
\kappa_{n,p}=\frac{2e_p(\pi_n)}{\pi_n},\quad \mathcal F(\tau)\ge0.}
\tag{O19.12}
\]
\(\mathcal F\) 完整包含先验 Jensen 缺口、Bob 对交换比特的可见度、超出二粒子下界的环境信用以及投影记录信用。B 分支给出其逐历史公式、真实环境的显式小矩阵谱和无需数值优化的正信用下界；不固定 \(p=1/5\)。

其中一个特别有物理内容的下界只需考察“恰好一个非恒等 Pauli”这一真实噪声扇区。该扇区概率为 \(2p(1-p)\)，与输入自旋无关。可是在 \(\{|0a\rangle,|a0\rangle\}\) 内，环境矩阵为
\[
(1-p)\frac p3
\begin{pmatrix}1&c\\c&1\end{pmatrix},\qquad
c=(1-4s)/3.
\]
对称／反对称叠加能区分 singlet 与 triplet，因此
\[
\boxed{\chi_p(s)\ge2p(1-p)
\left[h_2\!\left(\frac{1+2s}{3}\right)
-(1-s)h_2(1/3)\right].}
\tag{O19.12a}
\]
方括号在 \(0<s<1\) 严格正。噪声**次数的经典概率**本身没有这项输入信息；它存在于同一误差次数内、不同位置之间的相干。这说明为什么此前 Gaussian 化必须保留完整算子壳：只保留经典次数分布会丢掉一个实际可验证的 \(O(p)\) 信用机制。这个观察不能被扩大为已经支付了全部联合相关优势。

## 6　物理分支与 Bayes 条件分支之间，已有受控桥梁

设详细成功历史 Kraus 为 \(L_h\)，概率 \(p_h\)。两个合法输入分别是
\[
\sigma_h=\frac{L_h\tau L_h^*}{p_h}\quad\hbox{在 }A_{n-2},
\qquad
\eta_h=\frac{\sqrt\tau L_h^*L_h\sqrt\tau}{p_h}
\quad\hbox{在 }A_n.
\]
它们每个历史严格同谱，且 \(\sum_hp_h\eta_h=\tau\)。后一种分支才具有 Bayes 平均保持性质。令 \(\chi_A,\chi_B,\chi_E\) 是这个 Bayes 集合经输入、真实输出和真实环境的 Holevo 信息，则
\[
\chi_A=I(R:H)\le g_n,
\quad
\mathbb E t_{K_n}(\eta_h)-t_{K_n}(\tau)
=\chi_A+2\chi_E-2\chi_B\in[-\chi_A,3\chi_A].
\tag{O19.13}
\]
若 \(\tau\) 的全局缺口不超过 \(\varepsilon\)，合法原域分支的平均得分不能超过其原域最大值，故还必须满足
\[
\chi_B-\chi_E\ge\frac{\chi_A-\varepsilon}{2}.
\tag{O19.13a}
\]
精确最优时尤其有 \(\chi_B\ge\chi_A/2\) 且 \(\chi_E\le\chi_A/2\)。这是该 Bayes 集合的实际接收端／环境信息条件；它不把物理投影的 \(J\) 与 Bayes 集合的 \(H\) 混为一个旗标。支持上的相对熵变分条件及其稀有分支误差在 C 分支单独展开，尚无量子记忆放大或跨优化器中心的自动推广。

这个条件还有逐态的精确变分字典。若 \(\tau_*\) 精确最优，则对每个支撑于 \(\operatorname{supp}\tau_*\) 的合法 \(\sigma\)，
\[
a_n-t_{K_n}(\sigma)
=2D(K_n\sigma\Vert K_n\tau_*)-2D(K_n^c\sigma\Vert K_n^c\tau_*)
-D(\sigma\Vert\tau_*)\ge0.
\tag{O19.13b}
\]
证明是优化支撑内部的驻定性和熵的精确展开；这是一般信道的优化器条件，不是额外的实际退极化 converse。它指出还缺什么：在停止过程实际产生的条件量子记忆方向上，控制该信息次序，并支付从联合优化器中心、支撑移到外部局部优化器中心、支撑的代价。有限近最优版本的误差会依赖小分支概率和谱，不能假定统一稳定。

这闭合了两种条件化之间的平均比较，但极分解输运不是实际 \(K_n\) 的自由协变。C 分支用真实四粒子、全秩输入给出对所有 \(0<p<1/4\) 的输出纯度证书，严格证明这种免费识别会出错。联合输入的 Bayes 极分解通常还会耦合两个码块，因此仍须保留外部局部重优化的信用。

本轮还补上一个单步合法性接口。对原始 \(\varepsilon\)-近最优 \(\tau\)，令
\[
\mu=\frac{\tau+U_C\tau U_C}{2}.
\]
真实 \(W\) 集合与保留原长度的真实 \(J\) 集合均以 \(\mu\) 为平均输入，而且 \(\mu\) 的全局缺口至多 \(\varepsilon+3\)。因此带有合法边缘缺口信用的条件信息法则可以在共同中心上分别应用。**但分别下界不能相减。** 对精确原始优化器，\(W\) 的条件法则已经自动饱和，而 \(J\) 只恢复已知的平均分支缺口非负。这项检查说明：仅由最优性推出的信息不等式，搬到正确中心以后仍可能没有新增物理约束；真正需要的是两个集合信用的相对、可累计控制。C、D 分支均给出精确等式和范围。

## 7　两个障碍现在有了严格范围

**慢模式。** 抹去停止记录并把成功 singlet 保留在 \(n\) 个位置，得到实际信道 \(\Phi_n\)。主控推导其 resolvent，并在完整 singlet 上构造
\[
X_n=P_{12}-\pi_nI,\quad
\Phi_n(X_n)=r_nX_n,\quad
r_n=\frac{n^2-2n+4}{n^2+6n-4}\to1.
\tag{O19.14}
\]
这个模式经真实 \(K_{n,p}\) 后仍有与 \(n\) 无关的可见度。它排除对此映射的所有输入统一严格收缩证明。所给探测输入没有近最优保证，因此没有把这一障碍扩大为最终 gain 不等式的反例。

**近最优输入的强旁信息。** D 分支给出具有严格近最优保证的填充构造：取 \(b_{n-k}\) 的最优核心，附加两个 \(k\)-spin singlet 空间间的纯最大纠缠态。联合输入仍合法，其总得分缺口至多 \(8k\)，而两块的输入互信息至少
\[
2\log_2\dim A_k=2k-O(\log k).
\tag{O19.15}
\]
取偶数 \(k\asymp\sqrt n\)，即得到 \(o(n)\)-缺口近最优、内部相关远大于 \(\log n\) 的实际输入；加入显式极小平坦成分还能使其全秩。因而“所有 \(o(n)\)-近最优输入都只有 \(O(\log n)\) 绝对内部相关”这条潜在捷径不成立。此构造不排除只对精确最优或常数缺口最优态建立更强选择定理，也不否定归一化为 \(n\) 后的相关约束。

## 8　对最终 tight bound 的确切影响

对任意精确局部最优输入和精确联合最优输入，令 \(D_{\rm loc},D_{\rm joint}\ge0\) 为对应终端集合相对合法短块最优值的平均缺口。两次联合删除的共同成本为 \(2\kappa_{n,p}\)，两份局部删除也是同一成本。它们精确消去，得到
\[
\boxed{
G_n-G_{n-2}
=2\bigl(\mathcal F_{\rm loc}+D_{\rm loc}\bigr)
-\bigl(\mathcal F_{\rm joint}+D_{\rm joint}\bigr).
}
\tag{O19.16}
\]
这是实际加权信息信用和合法局部重优化的精确式，但**仍然是账目，不是对右端的新上界**。此前不能控制的联合优势，现在必须落实为：联合输入能否系统性地减少这些物理信用；这种减少是否由全局近最优性、跨块量子相关或极分解输运产生一个可累计的补偿。

前轮已有
\[
R(p)-a_n(p)/n
=\sum_{j\ge0}\frac{G_{2^jn}(p)+f_{2^jn}(p)}{2^{j+1}n},
\qquad f_n=a_{2n}-b_n\ge0,
\tag{O19.17}
\]
其中融合和 Gaussian 计数误差已经显式可求和。本轮仍未给式（O19.17）中的实际 \(G\) 尾一个有效模数。因此不能宣布确定了 \(R(p)\)，也不能把常数 \(8\) 改得更小当作新的容量上界。

作为可审查的充分条件，A 分支另外给出：若未来证明实际物理量满足
\[
G_{2k}\le\theta G_k+Ck^\beta,
\qquad 0\le\theta<2,\quad\beta<1,
\]
则有显式尾界
\[
\sum_{j\ge0}\frac{G_{2^jn}}{2^{j+1}n}
\le\frac{G_n}{(2-\theta)n}
+\frac{Cn^{\beta-1}}{(2-\theta)(2-2^\beta)}.
\tag{O19.18}
\]
这条递推的物理前提未被证明。条件结论与全块长实际结论在报告中分开标注。即使得到有效正则化尾，解析 tight 公式仍须进一步识别饱和机制并与严格可达方案匹配。

## 9　接下来最集中的四路任务

下一步应保持一个主问题：式（O19.16）中，实际加权信用的联合减少，能否由局部重优化和受控势函数支付？不再把“所有相关都变小”当作默认中间目标。

| 分支 | 针对本轮结果的下一步 | 可验收的推进 |
|--|--|--|
| A：近最优选择 | 用加权缺口占用界，区分必须控制的优化器与可付代价的坏历史 | 一个保留完整参考的选择／稳定性定理，含可累计误差 |
| B：真实环境信用 | 比较局部与联合的环境辨认信用及其互补基残余，保留完整算子壳 | 一条实际 \(K_n\) 的联合信用不等式，或内部反例 |
| C：局部重优化与尺度 | 比较同谱物理／Bayes 分支的真实泄漏输运，允许外部局部最优态重选 | 可累计的跨尺度净成本界；不能只重写 \(G\) |
| D：对抗审查 | 以填充近最优态、强相关和慢模式攻击每个候选 | 对全部 \(p\) 区间有效的证明或有范围的严格反例 |

主控逐式核对：是否真正利用实际噪声；是否保留两块的不同优化域；所用旁信息是否未受操作；误差是否已可累计；所声称的收益是否超出了正则化恒等式本身。Gaussian 计数规约和表示论作为证明信用不等式的工具继续保留，不能代替它。

## 10　复核与可复现范围

所有新全块长结论均有解析证明。有限证书覆盖完整物理 singlet 基、实际 SWAP、停止归一化、极分解反例以及符号化真实环境谱；它们使用精确整数、有理数或符号多项式，不能替代全块长证明。采样的有理噪声仅用于发现符号或常数错误，绝非最终判据。独立审查的详细 PASS 范围和未通过／尚未证明部分单独保留。


\clearpage

# A19: stopped pair deletion with the complete reference

This branch proves a finite, exact input reduction. It does not determine the capacity or supply an effective tail for the joint gain. All logarithms in entropy expressions are base 2; `ln` is natural. No priority claim is made. The binary random-SWAP proof was obtained independently by branches A and C and checked by D. The constant information bound for the stopped transcript was first supplied by D; a complete proof is included below.

## A19.1. Model and a fixed auxiliary channel

Let $n\ge2$ be even, let $A_n=M_{n,0}$ be the **complete** $n$-qubit singlet multiplicity space, and identify it with its physical embedding. Let
\[
\mathcal N_p=(1-p)\operatorname{id}
 +\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad K_n=\mathcal N_p^{\otimes n}|_{A_n}.
\tag{A19.1}
\]
The claims below hold for every $p\in[0,1]$ for which (A19.1) is a channel; in particular they hold uniformly on the target interval $I\Subset(0,1/4)$. They use the actual IID channel, not a replacement noise or one selected parameter value.

An arbitrary finite-dimensional input $Z$ and fixed CPTP channel $L:Z\to B_Z$ may be present. All the deletion operations act on $A_n$ only. Set
\[
\begin{split}
v_n(L)&=\max_{\tau\in\mathcal S(A_n\otimes Z)}t_{K_n\otimes L}(\tau),\\
t_K(\tau)&=2I_c(\tau,K)-S(\tau)
 =2I(R:B)-3S(R)=S(\tau)-2\ell_K(\tau),\\
\ell_K(\tau)&=I(R:E).
\end{split}
\tag{A19.2}
\]
Here $|\psi\rangle_{R A_n Z}$ is a complete purification of the input, and $E$ is the **whole true complementary output** of $K_n\otimes L$. For each conditioned pure branch the same convention is used; a branch reference need not have the same marginal as the original reference. The auxiliary channel includes, as a special case, a second noisy singlet block. Thus $a_n=v_n(\mathbb C)$ and $b_{n,m}=v_n(K_m)$.

The fixed-reference functional
\[
J_R(\omega_{RB})=2I(R:B)_\omega-3S(R)_\omega
\tag{A19.3}
\]
is useful even for mixed reference extensions. For a classical label $X$, direct expansion of the two conditional entropies gives
\[
J_R(\omega_{RB})
=\sum_xp_xJ_{R_x}(\omega^x_{RB})
 -I(R:X)_\omega-2I(R:X|B)_\omega.
\tag{A19.4}
\]
This formula is valid when the $R_x$ marginals vary. If $X$ is independent of $R$, the first correction vanishes. Whenever the conditional $R A$ state is pure, its conditional $J$ equals the original physical $t$ of that branch. For a general mixed extension supported on a legal input space, resolving it into pure states and applying (A19.4) proves $J\le\max t$. This is the lawful comparison rule used here.

Write
\[
d=\log_2\dim(A_n\otimes Z).
\]
For every branch under discussion,
\[
-3d\le -3S(R)\le t\le S(R)\le d,
\qquad 0\le v_n(L)\le d.
\tag{A19.5}
\]
The bounds follow from $0\le I(R:B)\le2S(R)$. The maximum is nonnegative because any pure input has $t=0$. Adding a pure physical two-spin singlet to an input in $A_{n-2}\otimes Z$ preserves its score, including after the true noisy channel, so
\[
\Delta v_n:=v_n(L)-v_{n-2}(L)\ge0.
\tag{A19.6}
\]

## A19.2. Pair geometry and legal branch states

For an unordered physical pair $C=\{i,j\}$, define
\[
U_C=\operatorname{Swap}_{ij},\qquad
P_C=\frac{I-U_C}{2},\qquad Q_C=\frac{I+U_C}{2}.
\tag{A19.7}
\]
They project the pair onto spin 0 and spin 1. Both commute with total spin and preserve $A_n$. Since $U_{ij}=2\boldsymbol S_i\cdot\boldsymbol S_j+I/2$, total spin zero gives
\[
\sum_{i<j}\boldsymbol S_i\cdot\boldsymbol S_j=-\frac{3n}{8}I,
\quad
\sum_C P_C=\frac{n(n+2)}8 I=:c_nI.
\tag{A19.8}
\]
With $M_n=\binom n2$, set
\[
\pi=\pi_n=\frac{c_n}{M_n}=\frac{n+2}{4(n-1)},\qquad q=1-\pi.
\tag{A19.9}
\]
Thus $1/4<\pi\le1$, $0\le q<3/4$. The endpoint $n=2$ has $\pi=1,q=0$.

For fixed $C$, the singlet space splits as
\[
A_n\cong M_{n-2,0}\oplus M_{n-2,1}.
\tag{A19.10}
\]
In the first summand the physical pair is its unique pure singlet and the rest is in its complete singlet space. In the second, the remaining spin-1 carrier and the pair spin-1 carrier form their unique spin-1 singlet. The pair carrier has multiplicity one in both cases. Consequently, projecting a pure $R A_n Z$ input by $P_C$ or $Q_C$ leaves a pure branch after factoring out the fixed carrier singlet. In the $P_C$ branch, deleting the pair gives a legal pure-reference input in $A_{n-2}\otimes Z$. In the $Q_C$ branch, adding the canonical two-spin completion to the rest reconstructs **exactly the projected original $n$-spin state**. There is no unspecified recovery or approximation in this failure branch.

Let $D_C:P_CA_n\to A_{n-2}$ be the partial bra of the normalized pair singlet followed by a fixed relabeling of the remaining physical sites. It obeys $D_C^*D_C=P_C$. In a successful branch the noisy pair output is independent of $R$, $Z$, and the remaining outputs, so removing it leaves $J_R$, $t$, and the leakage to the complete remaining environment unchanged.

## A19.3. A sharper exact one-step signed ledger

Fix a pure input and one pair $C$. The nonselective input instrument is
\[
\mathcal M_C(\rho)=P_C\rho P_C+Q_C\rho Q_C
 =\frac12(\rho+U_C\rho U_C^*).
\tag{A19.11}
\]
The actual IID channel obeys the exact covariance
\[
K_n\operatorname{Ad}_{U_C}
=\operatorname{Ad}_{U_C}^{B}K_n.
\tag{A19.12}
\]
This is a physical pair permutation, not a logical unitary assumed to have a free implementation. The following are two different extensions of the same nonselective $R B$ marginal:

* Random-SWAP extension: choose a fair independent bit $W$, apply $U_C^W$ to the input, and keep $W$. Its two output scores are the same as the original score by (A19.12), and $I(R:W)=0$.
* Projective extension: apply $P_C,Q_C$ and keep $J\in\{0,1\}$. Both normalized pure-reference branches have the legal scores $t_0,t_1$ identified in A19.2.

Apply (A19.4) first to $W$, then to $J$. It gives
\[
\begin{split}
t(\tau)&=J_R(\mathcal M_C\tau)+2I(R:W|B)_{\mathrm{swap}},\\
J_R(\mathcal M_C\tau)
 &=p_0t_0+p_1t_1-I(R:J)_{\mathrm{proj}}
 -2I(R:J|B)_{\mathrm{proj}}.
\end{split}
\tag{A19.13}
\]
Therefore the exact signed reward is
\[
\boxed{t(\tau)=p_0t_0+p_1t_1+\Lambda_C(\tau),}
\tag{A19.14}
\]
\[
\boxed{\Lambda_C
=2I(R:W|B)_{\mathrm{swap}}
 -I(R:J)_{\mathrm{proj}}
 -2I(R:J|B)_{\mathrm{proj}},\qquad -3\le\Lambda_C\le2.}
\tag{A19.15}
\]
Every MI or CMI of a classical binary register is between 0 and 1. This proves the bounds. The two extensions in (A19.15) **must not be merged into a fictitious joint $WJ$ state**. The identity does not require such a state.

For comparison with the original discarded-pair ledger, let $B_-$ be the original outputs outside the pair, let $B_C$ be the original pair output, and let $B'_C$ be the actually noisy canonical completed pair in branch $J=1$. The same score difference is
\[
\begin{split}
\Lambda_C={}&2I(R:B_C|B_-)_{\mathrm{original}}
 -I(R:J)_{\mathrm{proj}}
 -2I(R:J|B_-)_{\mathrm{proj}}\\
 &\quad-2p_1I(R:B'_C|B_-,J=1)_{\mathrm{completed}}.
\end{split}
\tag{A19.16}
\]
Indeed, removing the original pair costs the first term. Applying the projective flag to the common $RB_-$ marginal uses (A19.4). Reintroducing the completed pair contributes the last nonnegative branch term; the success pair contributes zero. This proves the original ledger without changing its systems. Formula (A19.15) exploits the stronger exact permutation identity and improves its universal upper bound from 8 to 2.

## A19.4. The stopped operation is an actual CPTP instrument

Repeat: choose a fresh independent uniform pair $C$; project with $P_C,Q_C$; stop on $P_C$, otherwise remain in the same legal $A_n$ and repeat. Retain **every pair label and every outcome**. Since all preterminal outcomes are failures, a terminal history is $h=(C_1,\ldots,C_t)$, with $t=T$. Its Kraus operator, from $A_n$ to the canonical $A_{n-2}$, is
\[
L_h=M_n^{-t/2}D_{C_t}Q_{C_{t-1}}\cdots Q_{C_1}.
\tag{A19.17}
\]
The order in this product is physical and is not commuted. Let
\[
\mathcal F(X)=\frac1{M_n}\sum_C Q_CXQ_C,
\qquad
\mathcal S^*(I)=\frac1{M_n}\sum_C P_C=\pi I.
\tag{A19.18}
\]
Because $\mathcal F^*(I)=qI$, induction gives
\[
\boxed{\sum_{|h|=t}L_h^*L_h
=(\mathcal F^*)^{t-1}(\pi I)
=\pi q^{t-1}I.}
\tag{A19.19}
\]
The probability sum is geometric and equals one. Thus
\[
\mathcal E_n(\rho)=\sum_{t\ge1}\sum_{|h|=t}
 |h\rangle\langle h|\otimes L_h\rho L_h^*
\tag{A19.20}
\]
is CP and TP, including after tensoring any quantum reference. It has exactly one Kraus operator per detailed history. The classical record has countable alphabet; its total probability is one and the input/output quantum dimensions are finite.

For any untouched external system $Y$, the POVM identity (A19.19) gives
\[
\rho_{Y,T=t}=\pi q^{t-1}\rho_Y.
\tag{A19.21}
\]
Hence $T$ is independent of the complete reference and
\[
\Pr(T=t)=\pi q^{t-1},\qquad
\Pr(T>k)=q^k,\qquad \mathbb ET=\pi^{-1}\le4.
\tag{A19.22}
\]
The detailed pair sequence is not independent of the reference after conditioning on the observed stopping history. A coupling of coarse success/failure bits across different inputs is valid because their conditional probability is always $\pi$; a coupling that identifies their detailed conditional pair transcripts is not justified.

For a finite cutoff $k$, the accumulated success effect is $(1-q^k)I$, while the unfinished effect is $q^kI$. Replace the latter CP branch by an abort channel into a fixed normalized state with an orthogonal abort record. On the common enlarged output space containing both successful and abort records,
\[
\boxed{\|\mathcal E_n-\mathcal E_n^{[k]}\|_\diamond\le2q^k.}
\tag{A19.23}
\]
This follows because the two maps agree on all successful branches up to $k$, and each remaining CP map is $q^k$ times a channel. It is uniform in all inputs and references.

This is an input-comparison instrument. Its projections occur before evaluating the respective legal inputs through the true channel. No repeated free measurement on Bob or extra LOCC communication resource has been asserted.

## A19.5. Finite telescoping, tails, and sharp length increments

At every conditional preterminal state apply the one-step identity (A19.14), averaging the next uniform pair. Write $Lambda_r$ for its conditional signed reward at step $r$. At finite depth $k$, exact scalar telescoping gives
\[
\begin{split}
t(\tau)={}&\mathbb E[\mathbf1_{T\le k}\,t(\tau_H)]
 +\mathbb E[\mathbf1_{T>k}\,t(\tau_{\mathrm{fail},k})]\\
 &+\mathbb E\sum_{r=1}^{T\wedge k}\Lambda_r.
\end{split}
\tag{A19.24}
\]
All references here are the actual conditional branches of the original complete reference. There is no replacement by a fresh marginal purifier midway through the identity.

The unfinished terminal score and its eventual successful score both lie in $[-3d,d]$. Their contribution difference is at most $4dq^k$. Also, since $|\Lambda_r|\le3$,
\[
\mathbb E\sum_{r>k}^{T}|\Lambda_r|
\le3\mathbb E(T-k)_+=\frac{3q^k}{\pi}.
\tag{A19.25}
\]
The stopped cost
\[
\mathcal C(\tau)=\mathbb E\sum_{r=1}^{T}\Lambda_r
\tag{A19.26}
\]
is therefore absolutely integrable. Taking $k\to\infty$ in (A19.24) proves
\[
\boxed{t(\tau)=\mathbb E_Ht(\tau_H)+\mathcal C(\tau),
\qquad -\frac3\pi\le\mathcal C(\tau)\le\frac2\pi.}
\tag{A19.27}
\]
The last inequality uses the **signed** upper bound $Lambda_r\le2$, not the absolute bound 3. An elementary bounded scalar reward and a geometric tail prove all stopping assertions; a quantum optional stopping theorem is not needed.

For every even $n\ge2$ and every fixed auxiliary $L$, maximize the left side of (A19.27) and upper-bound every successful terminal score by $v_{n-2}(L)$. Together with (A19.6),
\[
\boxed{0\le v_n(L)-v_{n-2}(L)
\le\frac2{\pi_n}=\frac{8(n-1)}{n+2}\le8.}
\tag{A19.28}
\]
At $n=2$ the first block is one dimensional, so the difference is actually zero. In particular
\[
\boxed{0\le a_n-a_{n-2}\le8,\qquad
0\le b_{n,n}-b_{n-2,n-2}\le16.}
\tag{A19.29}
\]
To prove the second bound, first apply (A19.28) with $L=K_n$, then with the blocks interchanged and $L=K_{n-2}$. More precisely its upper bound is $4/\pi_n=16(n-1)/(n+2)$. All operations use actual noisy pairs.

## A19.6. Nearmaximality propagates only in the weighted mean

Suppose the initial score is $v_n(L)-\epsilon$, with $\epsilon\ge0$. The terminal mean deficit is
\[
D_{\mathrm{out}}
:=v_{n-2}(L)-\mathbb E_Ht(\tau_H)\ge0.
\tag{A19.30}
\]
Equation (A19.27) gives the exact equality and uniform bound
\[
\boxed{D_{\mathrm{out}}
=\epsilon+\mathcal C(\tau)-\Delta v_n
\le\epsilon+\frac2\pi-\Delta v_n\le\epsilon+8.}
\tag{A19.31}
\]
For two sequential block deletions the corresponding bound is $\epsilon+4/\pi_n\le\epsilon+16$. It is a weighted average over complete histories. It does **not** imply that every terminal branch is nearly optimal, that the input marginals are locally near optimal, or that all failure descendants stay near optimal.

A precise fixed-pair necessary condition is also available. The successful branch score is at most $v_{n-2}$ and the failure branch score at most $v_n$. For the original input of deficit $\epsilon$, (A19.14) implies
\[
\boxed{\Lambda_C(\tau)\ge p_{0|C}\Delta v_n-\epsilon\ge-\epsilon.}
\tag{A19.32}
\]
In particular all fixed-pair rewards of an exact maximizing input are nonnegative. This assertion applies to that maximizing input, not automatically to all of its conditioned failure descendants.

## A19.7. The full transcript has constant information about untouched systems

Its Shannon entropy need not be constant: the elementary bound is
\[
H(H)\le H(T)+\mathbb ET\log_2M_n
=\frac{h_2(\pi)+\log_2M_n}{\pi}=O(\log n).
\tag{A19.33}
\]
However, its input-dependent information is much smaller. For **any** initial $\rho_{Y Z_0 A_n Z}$, suppose $Y,Z_0$ are left untouched by the entire stopped instrument. The system $Z_0$ here is arbitrary quantum side information, distinct from the input auxiliary $Z$. Then
\[
\boxed{I(Y:H|Z_0)\le H(T)
=\frac{h_2(\pi)}\pi
\le4h_2(1/4)<3.246.}
\tag{A19.34}
\]
This theorem was supplied by the independent audit branch D. Here is a direct finite proof. Pre-draw $k$ independent uniform pair labels $C^k$, before any input operation. Run the projectors until success or until $k$ failures. Let $T_k=T$ if $T\le k$, and $T_k=k+1$ otherwise. For every fixed $C^k$ the complete instrument, including all its success and abort outcomes, is trace preserving. It cannot change the joint $Y Z_0$ marginal. Thus its final marginal satisfies
\[
\rho_{Y Z_0 C^k}=\rho_{Y Z_0}\otimes\rho_{C^k},
\quad I(Y:C^k|Z_0)=0.
\tag{A19.35}
\]
The retained truncated history $H_k$ is a deterministic function of $(C^k,T_k)$. Data processing, the chain rule, and nonnegativity of conditional entropy for a classical register give
\[
\begin{split}
I(Y:H_k|Z_0)
&\le I(Y:C^k,T_k|Z_0)\\
&=I(Y:T_k|Z_0,C^k)\\
&\le H(T_k|Z_0,C^k)\le H(T_k).
\end{split}
\tag{A19.36}
\]
The marginal stopping distribution is truncated geometric, so
\[
H(T_k)=h_2(\pi)\sum_{r=0}^{k-1}q^r
=\frac{h_2(\pi)}\pi(1-q^k).
\tag{A19.37}
\]
The finite histories refine monotonically to the full a.s.-finite history. Their conditional mutual informations increase to $I(Y:H|Z_0)$. For finite-dimensional $Y$, the remaining conditional contribution is at most $2q^k\log_2\dim Y$, which also proves this convergence directly. Taking the limit proves (A19.34). The function $h_2(\pi)/\pi$ is decreasing: its derivative is $\log_2(1-\pi)/\pi^2\le0$. Its maximum for $\pi\ge1/4$ is therefore the displayed constant. At $n=2$ the transcript is deterministic.

Two distinctions are essential. Although $T$ alone is reference independent, the full history can contain reference information. Conversely, the **quantum outputs after the instrument are not untouched side information**. Consequently (A19.34) does not imply $I(R:H|B_{\mathrm{final}})\le H(T)$. Conditioning on an altered or channel-generated quantum output can reveal additional correlation. The theorem does not collapse the score ledger to a small unconditional classical quantity.

## A19.8. Exact entropy and true-environment leakage propagation

For a pure $R A_n Z$ input, every full-history Kraus branch is pure on $R A_{n-2}Z$. The unconditional reference marginal remains the original one because the instrument is TP. Hence the efficient-instrument entropy identity is exact:
\[
\boxed{S(\tau)-\mathbb E_HS(\tau_H)
=S(R)-\mathbb E_HS(R_H)=I(R:H).}
\tag{A19.38}
\]
In particular this entropy loss is between zero and $h_2(\pi)/\pi<3.246$, uniformly in $n$, input rank, and the size of the reference. This is the familiar entropy-reduction identity for an efficient quantum instrument, applied here to the explicitly normalized countable stopped instrument. Its countable limit is controlled by the finite-dimensional reference and (A19.22).

There is also a precise limitation on decorrelation by this reduction. Regard $Z$ as the other input block and leave it untouched during the deletion. Apply the efficient-instrument entropy identity to $A_n$ with purifier $RZ$, to $A_nZ$ with purifier $R$, and apply the cq entropy identity to the unchanged average marginal on $Z$. Subtracting gives
\[
\boxed{I(A_n:Z)_\tau-\mathbb E_H I(A_{n-2}:Z)_{\tau_H}
=I(Z:H)+I(Z:H|R)
\in\left[0,\frac{2h_2(\pi)}{\pi}\right].}
\tag{A19.38a}
\]
The upper bound follows from (A19.34), since both $Z$ and $R$ are untouched systems for this input instrument. Thus a family with extensive internal input correlation retains that correlation in its weighted terminal ensemble up to an explicit constant. This all-input statement does not exhibit an internally near-optimal counterexample, but it rules out claiming that the stopped reduction by itself forces all quantum memory into a weak-correlation sector. No claim about correlation after the incompatible original and shortened Bob channels follows from (A19.38a).

Use $t=S-2\ell$ separately for the original true channel and for every shortened true-channel branch. Combining (A19.27) and (A19.38),
\[
\boxed{\mathcal C(\tau)
=I(R:H)+2\left[\mathbb E_H\ell_{K_{n-2}\otimes L}(\tau_H)
 -\ell_{K_n\otimes L}(\tau)\right].}
\tag{A19.39}
\]
This equality compares physical quantities evaluated on their own original or terminal states; it does not assume that their incompatible environments are systems in one common state. In a successful projection the removed pure singlet pair, including its noisy environment, is independent of $R$, so using the whole shortened-channel environment in (A19.39) is exact.

The signed reward bound and $I(R:H)\ge0$ now prove a finite all-input leakage estimate:
\[
\boxed{\mathbb E_H\ell_{K_{n-2}\otimes L}(\tau_H)
\le\ell_{K_n\otimes L}(\tau)+\frac1\pi
\le\ell_{K_n\otimes L}(\tau)+4.}
\tag{A19.40}
\]
The lower estimate, when useful, is
\[
\mathbb E_H\ell_{\mathrm{out}}
\ge\ell_{\mathrm{in}}-\frac{3+h_2(\pi)}{2\pi}.
\tag{A19.41}
\]
Two sequential block deletions increase the mean whole-environment leakage by at most $2/\pi_n\le8$. Thus one stopped deletion preserves a sublinear leakage family up to an explicit additive constant. A linear number of deletions would still accumulate a possible linear error; this fact alone does not prove an effective capacity or gain tail.

Equation (A19.39) also gives the conceptual compression of the remaining cost. If an additional physical estimate showed that the terminal mean true leakage does not exceed the original leakage, then $\mathcal C\le h_2(\pi)/\pi$. Such leakage monotonicity has **not** been proved; the stopped input operation is not a postprocessing of the original complement. The exact positive leakage shift in (A19.39), rather than uncontrolled growth of transcript information, is the missing cost component.

## A19.9. A global nearmaximality occupation budget

This is a finite consequence beyond terminal score bookkeeping. It controls how much weight can visit globally poor failure states without declaring every branch near optimal. It still concerns the same joint optimization $v_n(L)$, and supplies no local-marginal replacement.

Assume $n\ge4$, so $0<q<1$. After $r$ failures, let $\rho_r$ be the normalized preterminal state, and put
\[
\delta_r=v_n(L)-t(\rho_r)\ge0,
\qquad d_r=\mathbb E[\mathbf1_{T>r}\delta_r],
\qquad d_0=\epsilon.
\tag{A19.42}
\]
Every state at this time remains in the original domain $A_n\otimes Z$. The score bounds imply $d_r\le4d q^r$. Define
\[
\Delta=\Delta v_n,\qquad
\eta=2-\pi\Delta\ge0,\qquad
A=\epsilon+\frac\eta\pi
=\epsilon+\frac2\pi-\Delta.
\tag{A19.43}
\]
The nonnegativity of $\eta$ follows from (A19.28). At one live state, let $delta_0^{\rm child}$ use the shorter optimum $v_{n-2}$ on success, and let $delta_1^{\rm child}$ use $v_n$ on failure. Uniformly averaging the pair and using (A19.14),
\[
\mathbb E[\delta_J^{\rm child}\mid\rho_r]
=\delta_r+\overline\Lambda(\rho_r)-\pi\Delta
\le\delta_r+\eta.
\tag{A19.44}
\]
Discarding the nonnegative success deficit, multiplying by the live-state probability, and averaging gives
\[
d_{r+1}\le d_r+\eta q^r,
\quad
\boxed{d_r\le\min\{A,4d q^r\}.}
\tag{A19.45}
\]
Consequently
\[
\boxed{\mathbb E\sum_{r=0}^{T-1}\delta_r
\le B_n:=\sum_{r\ge0}\min\{A,4d q^r\}.}
\tag{A19.46}
\]
This bound is explicit, finite, and keeps all rare histories weighted. If $A=0$, the left side is zero. If $A>0$, define
\[
k_*=
\left\lceil\frac{\ln_+(4d/A)}{\ln(1/q)}\right\rceil,
\qquad\ln_+x=\max\{0,\ln x\}.
\tag{A19.47}
\]
Splitting the series at $k_*$, where $4dq^{k_*}\le A$, proves
\[
\boxed{B_n\le A\left(k_*+\frac1\pi\right).}
\tag{A19.48}
\]
When $\epsilon=O(1)$ and $\log\dim Z=O(n)$, this is $O(\log n)$ with fully displayed constants. The case $n=2$ has $T=1$ and occupation exactly $\epsilon$. The degenerate dimension $d=0$ has all deficits zero.

An immediately effective version requires no knowledge of $\Delta v_n$ at all: replace $A$ everywhere in the minimum-series bound by $A_0=\epsilon+2/\pi$. The function $\sum_r\min\{A,4dq^r\}$ is increasing in $A$, so the resulting bound, and (A19.47)-(A19.48) with $A_0$ in place of $A$, remain valid. This distinguishes an optional sharper optimum-dependent bound from a completely explicit uniform one.

Two rigorous uses of the budget are
\[
\mathbb E\sum_{r<T}\sqrt{\delta_r}
\le\sqrt{\frac{B_n}\pi},
\qquad
\mathbb E\#\{r<T:\delta_r\ge u\}\le\frac{B_n}{u}\quad(u>0).
\tag{A19.49}
\]
The first is Cauchy-Schwarz on the measure assigning mass to each live history-step; its total mass is $\mathbb ET=1/\pi$. The second is Markov's inequality on that same measure. Since $|\Lambda|\le3$, the total absolute reward on steps with global deficit at least $u$ is at most $3B_n/u$.

These inequalities can support a future estimate valid on globally near-optimal descendants, while controlling the rest by a weighted error. They cannot validate an estimate requiring each *marginal* to be locally near optimal. Global optimization over $A_n\otimes Z$ and local marginal optimization over $A_n$ are different problems.

## A19.10. Lawful joint-versus-local accounting, and the remaining bridge

Apply the stopped instrument to one exact local maximizer, and define
\[
D_{\rm loc}=a_{n-2}-\mathbb E t_{\rm loc,out}\ge0.
\]
Apply the two sequential block instruments to an exact joint maximizer, and define
\[
D_{\rm joint}=b_{n-2,n-2}-\mathbb E t_{\rm joint,out}\ge0.
\]
The stopped ledgers give exactly
\[
\Delta a_n=\mathcal C_{\rm loc}-D_{\rm loc},\qquad
\Delta b_n=\mathcal C_{\rm joint}-D_{\rm joint},
\tag{A19.50}
\]
\[
\boxed{\Delta G_n
=(\mathcal C_{\rm joint}-D_{\rm joint})
 -2(\mathcal C_{\rm loc}-D_{\rm loc}).}
\tag{A19.51}
\]
Both comparisons use external legal maxima. They do not obtain local inputs by assuming Bob's conditional posterior is a freely available input ensemble. They also do not identify local and joint detailed histories. Formula (A19.51) is exact accounting, not a bound on its right side.

The present branch establishes that a single reduction has constant score cost, constant true-leakage cost, constant reference information, and a logarithmic global-deficit occupation budget. To advance the gain tail one still needs a physical compensation estimate for the *difference* of the two net costs in (A19.51). The exact whole-environment form (A19.39) identifies where such an estimate must act: reference information plus the joint-versus-local difference in true leakage shifts, while keeping the reoptimization deficits. Nonnegativity of original nearmax leakage or the constant mean stopping time does not give that estimate.

The root branch studies the erased-transcript physical operator independently and finds slow modes; therefore geometric stopping alone is not a dimension-uniform mixing theorem. Branch A's bounds do not claim otherwise. The final tight rate, an effective gain/noise-buffer tail, and a matching saturation construction remain **OPEN**.

## A19.11. Exact finite certificates and their scope

`certify_stopped_deletion.py` uses only Python integers and `Fraction`. It constructs actual qubit singlet pairing vectors and physical SWAP matrices, checks complete basis rank, the scalar pair effects, the spin-0/spin-1 branch domains, the projective/random-SWAP superoperator identity, and finite stopped normalization. It also checks actual rational-parameter IID depolarizing covariance. The JSON output records all tested finite lengths and depths. These certificates verify the finite physical objects and can detect convention or factor errors. They do not replace the all-$n$ proofs above and do not certify the open gain tail.

## A19.12. CONDITIONAL acceptance theorem: an explicit gain tail

**This section is conditional. The physical inequality assumed in (A19.C1) is not proved in this round. It is a sufficient acceptance criterion, not an inferred property of the actual channel.** Fix a noise parameter, or require all the following constants and hypotheses uniformly on a declared noise interval. Suppose there are known constants
\[
0\le\theta<2,\qquad C\ge0,\qquad\beta<1,
\]
and a known even endpoint $n_*\ge2$ such that, for every even $k\ge n_*$,
\[
\boxed{\mathcal G_{2k}\le\theta\mathcal G_k+Ck^\beta.}
\tag{A19.C1: UNPROVED PHYSICAL PREMISE}
\]
If the premise is initially stated for real $k_0$, take $n_*=2\lceil\max\{2,k_0\}/2\rceil$. Every subsequent argument stays on even lengths.

Put $r=2^\beta\in(0,2)$ and
\[
S_n=\sum_{j\ge0}\frac{\mathcal G_{2^jn}}{2^{j+1}n}.
\]
For every even $n\ge n_*$, the conclusion is
\[
\boxed{
S_n\le
\frac{\mathcal G_n}{(2-\theta)n}
+\frac{C\,n^{\beta-1}}{(2-\theta)(2-r)}.
}
\tag{A19.C2: CONDITIONAL}
\]
In particular the formula is regular at the resonance $\theta=r$, where its second denominator is $(2-\theta)^2$.

For completeness, let $g_j=\mathcal G_{2^jn}$. Iterating (A19.C1) without dropping the inhomogeneous term gives, for $j\ge1$,
\[
g_j\le
\begin{cases}
\displaystyle
\theta^jg_0+
Cn^\beta\frac{\theta^j-r^j}{\theta-r},&\theta\ne r,\\[6pt]
\displaystyle
\theta^jg_0+Cn^\beta j\theta^{j-1},&\theta=r.
\end{cases}
\tag{A19.C3}
\]
The nonresonant expression also covers $\theta=0$; $g_0$ is handled separately. Multiplying by $2^{-j-1}/n$ and summing the two geometric series proves (A19.C2). Equivalently the convolution has total weight
\[
\sum_{j\ge1}2^{-j}\sum_{\ell=0}^{j-1}
\theta^{j-1-\ell}r^\ell
=\frac{2}{(2-\theta)(2-r)}.
\]
All terms are nonnegative before this summation, so finite partial sums justify the passage to the infinite bound without any assumed effective gain tail.

An explicit modulus along a dyadic sequence is useful when only an initial finite bound is available. Set
\[
A=\theta/2,\quad B=r/2,\quad
T_J=S_{2^Jn_*}\qquad(J=0,1,\ldots).
\]
Using (A19.C3) and summing from $j=J$ gives the following **conditional** formulas:
\[
T_J\le
\frac{\mathcal G_{n_*}}{(2-\theta)n_*}A^J
+\frac{Cn_*^{\beta-1}}{\theta-r}
\left[\frac{A^J}{2-\theta}-\frac{B^J}{2-r}\right],
\quad \theta\ne r.
\tag{A19.C4a}
\]
The bracket divided by $\theta-r$ is nonnegative. At resonance, $\theta=r>0$,
\[
T_J\le A^J
\left[
\frac{\mathcal G_{n_*}}{(2-\theta)n_*}
+Cn_*^{\beta-1}
\left(\frac{J}{\theta(2-\theta)}
+\frac1{(2-\theta)^2}\right)
\right].
\tag{A19.C4b}
\]
For $\theta=0$, use $A^0=1$ and $A^J=0$ for $J>0$ in (A19.C4a). Both displayed bounds tend to zero effectively; the resonance introduces the usual factor $J$ multiplying a geometric decay. The initial quantity may be replaced by the unconditional bound $0\le\mathcal G_{n_*}\le2n_*$. Thus the conditional theorem does not require knowing the capacity.

The inherited **unconditional** same-length fusion theorem states
\[
0\le f_m=a_{2m}-b_m,\qquad
\frac{f_m}{2m}\le72\sqrt{\frac{\log_2(m+1)}m}.
\]
Consequently, with $L_n=\log_2(n+1)$ and $u=2^{-1/2}$, define the completely explicit error
\[
E_{\rm fus}(n)=\frac{72}{\sqrt n}
\left[
\frac{\sqrt{L_n}}{1-u}
+\frac{u}{2\sqrt{L_n}(1-u)^2}
\right].
\tag{A19.C5}
\]
Indeed $\log_2(2^jn+1)\le L_n+j$, $\sqrt{L_n+j}\le\sqrt{L_n}+j/(2\sqrt{L_n})$, and the two sums are $\sum_ju^j=(1-u)^{-1}$ and $\sum_jju^j=u/(1-u)^2$. This proves
\[
\sum_{j\ge0}\frac{f_{2^jn}}{2^{j+1}n}\le E_{\rm fus}(n)
=O\!\left(\sqrt{\frac{\log n}{n}}\right).
\]
Combine this with the inherited exact telescoping identity
$R-a_n/n=S_n+\sum_jf_{2^jn}/(2^{j+1}n)$ to obtain
\[
\boxed{
0\le R-\frac{a_n}{n}
\le
\frac{\mathcal G_n}{(2-\theta)n}
+\frac{Cn^{\beta-1}}{(2-\theta)(2-2^\beta)}
+E_{\rm fus}(n).
}
\tag{A19.C6: CONDITIONAL}
\]
Along $n=2^Jn_*$, replace the first two terms by the explicit right side of (A19.C4a) or (A19.C4b). This supplies an effective capacity-regularization bound **if (A19.C1) is physically proved**. It does not supply a closed analytical capacity formula or a matching saturation construction.

For completeness, the dyadic modulus extends to every sufficiently large even $N$. Take any dyadic $l=2^Jn_*\le N$, write $N=ql+s$ with $0\le s<l$, and note that $s$ is even. Superadditivity, $a_s\ge0$, and $a_l/l\le1$ give
\[
R-\frac{a_N}{N}
\le R-\frac{a_l}{l}+\frac lN.
\tag{A19.C7}
\]
For $N\ge n_*^2$, choose the largest such dyadic $l\le\sqrt N$, so $\sqrt N/2<l\le\sqrt N$. Equations (A19.C4)-(A19.C7) are then a fully effective bound on all even $N$. Zero remainder $s=0$ is allowed, with $a_0=0$.

An optional Gaussian-count interface keeps the distinction between a proved approximation and the unproved premise. The inherited bound $|\mathcal G_m-\mathcal G_m^{\rm g}|\le4Z_m$, where
$Z_m=7\log_2(3m)+2\log_2(m+1)$, implies
\[
\left|
R-\frac{a_n}{n}
-\sum_{j\ge0}\frac{\mathcal G^{\rm g}_{2^jn}}{2^{j+1}n}
\right|
\le E_{\rm fus}(n)+E_{\rm G}(n),
\]
\[
E_{\rm G}(n)
=\frac{28\log_2(3n)+8\log_2(n+1)+36}{n}.
\tag{A19.C8: UNCONDITIONAL INTERFACE}
\]
For the finite conditional bound (A19.C6), one can instead simply replace $\mathcal G_n$ by $\mathcal G_n^{\rm g}+4Z_n$. This adds $4Z_n/[(2-\theta)n]$. A recurrence for the Gaussian gains themselves would be a separate premise; it is not silently inferred from a physical recurrence or from the approximation error.

## A19.13. Scalar obstruction: finite structure alone has no universal modulus

The sharp deletion bound, superadditivity, and sublinear fusion error by themselves do not force an effective regularization modulus. The following scalar construction proves this limited logical statement. **It is not a physical channel counterexample and does not assert that the actual capacity has no effective modulus.**

Let $g_1=g_2=0$ and choose any nondecreasing sequence $g_i\in[0,1]$, $i\ge3$, tending to $1$. For even lengths define
\[
\widetilde a_{2k}=\sum_{i=1}^k g_i,\qquad
\widetilde b_{2k}=\widetilde a_{4k},\qquad
\widetilde f_n=0,\qquad
\widetilde{\mathcal G}_n=\widetilde a_{2n}-2\widetilde a_n,
\quad \widetilde a_0=0.
\tag{A19.S1}
\]
Because $g_i$ is nondecreasing,
\[
\widetilde a_{2(k+l)}-\widetilde a_{2k}
=\sum_{i=1}^l g_{k+i}\ge\sum_{i=1}^l g_i
=\widetilde a_{2l}.
\]
Hence $\widetilde a$ is superadditive, $\widetilde{\mathcal G}_n\ge0$, and
\[
0\le\widetilde a_n-\widetilde a_{n-2}\le1<8,\qquad
0\le\widetilde b_n-\widetilde b_{n-2}\le2<16.
\tag{A19.S2}
\]
Fusion is exact, which is stronger than the inherited fusion estimate. The endpoints are $\widetilde a_2=\widetilde a_4=\widetilde b_2=0$. Even the simple complete-singlet dimension bounds can be retained: $\widetilde a_{2k}\le(k-2)_+\le\log_2\operatorname{Cat}_k$ and $\widetilde b_{2k}\le(2k-2)_+\le2\log_2\operatorname{Cat}_k$. Here $\operatorname{Cat}_k\ge2^{k-1}$ for $k\ge1$, from its consecutive ratio. The special endpoint $k=1$ is checked separately.

Cesàro convergence gives
\[
\widetilde R=\lim_{k\to\infty}\frac{\widetilde a_{2k}}{2k}=\frac12.
\]
Write $g_i=1-r_i$ for $i\ge3$, where $r_i\downarrow0$ and $0\le r_i\le1$. Then, for $k\ge3$,
\[
\widetilde R-\frac{\widetilde a_{2k}}{2k}
=\frac{2+\sum_{i=3}^k r_i}{2k}
\ge\frac{r_k}{2}.
\tag{A19.S3}
\]
For one explicit slowly converging sequence, take
\[
r_i=\frac1{1+\lfloor\log_2\log_2(i+13)\rfloor}.
\tag{A19.S4}
\]
It produces a deficit bounded below by a constant multiple of $1/\log\log k$. More generally $r_i$ may decrease arbitrarily slowly. Given a proposed positive nonincreasing universal bound $\omega_k\to0$, choose, after finitely many initial terms,
$r_i=\min\{1,\sqrt{2\omega_i}\}$. Equation (A19.S3) exceeds $\omega_k$ for every sufficiently large $k$ with $0<\omega_k<1/2$. Thus there is no universal vanishing modulus that depends only on the deletion, superadditivity, and fusion constants. This statement concerns what follows from those scalar axioms; additional physical structure may rule out these sequences.

There is also an elementary finite-data obstruction. For any $K\ge2$, take $g_i=0$ for $i\le K$ and $g_i=1$ for $i>K$. Then
\[
\widetilde a_{2k}=(k-K)_+,\qquad \widetilde R=1/2.
\]
By choosing $K$ large enough, arbitrarily long finite prefixes of both $\widetilde a_n$ and $\widetilde b_n$ coincide with the identically zero sequence, whose limiting rate is zero. All displayed finite structural bounds still hold. In particular these bounds alone cannot certify the limiting rate from any uniformly prescribed finite prefix.

Finally the exact scalar telescoping identity has no fusion remainder:
\[
\sum_{j\ge0}\frac{\widetilde{\mathcal G}_{2^jn}}{2^{j+1}n}
=\frac12-\frac{\widetilde a_n}{n}.
\tag{A19.S5}
\]
Thus the unboundedly slow convergence is precisely a slow gain tail, not an overlooked geometric or Gaussian approximation error. An effective tail needs information beyond these scalar structural axioms. Equation (A19.C1) is one sufficient way to supply it; it is not claimed to be a necessary form for a successful physical theorem.


\clearpage

# B19: the dephasing qubit and an actual weighted bath credit

All logarithms in entropies are base 2. The symbol `ln` denotes the natural logarithm. The parameter $p$ is the **total** nonidentity Pauli probability, and every theorem below holds for every $p\in I\Subset(0,1/4)$, with the same formulas. The complete singlet space, the complete input reference, and the whole true environment are retained. This branch does not prove an effective tail for the joint gain or a formula for the capacity.

The binary-SWAP ledger was independently obtained by branches A, B, and C; D independently checked it. The main new physical estimate below concerns the amount of the dephasing qubit that the **actual pair bath** must distinguish. Root and D independently checked its proof and the bath parity calculation. No priority claim is made for the general uncertainty/Doeblin principles.

## B19.1. Model and the two extensions of one marginal

Let $n\ge2$ be even, $A_n=M_{n,0}\subset(\mathbb C^2)^{\otimes n}$, and
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad K_n=\mathcal N_p^{\otimes n}|_{A_n}.
\tag{B19.1}
\]
An arbitrary additional legal input $Z$, processed by a fixed channel $L$, may be included in $A=A_n\otimes Z$. The complete reference $R$ purifies this entire input. Write $B$ for **all** receiver outputs and $E$ for **all** true complementary outputs of $K_n\otimes L$. Thus
\[
t(\tau)=2I(R:B)-3S(R)=S(\tau)-2I(R:E).
\tag{B19.2}
\]
For a physical pair $C=\{i,j\}$ in the first block put
\[
U=\operatorname{Swap}_{ij},\qquad P=\frac{I-U}{2},\qquad Q=\frac{I+U}{2},
\qquad s=\operatorname{Tr}(P\tau).
\tag{B19.3}
\]
The nonselective pinching is
\[
\mathcal M(\rho)=P\rho P+Q\rho Q=\tfrac12(\rho+U\rho U).
\tag{B19.4}
\]
Physical permutation covariance of the actual IID channel is exact:
\[
K_n\operatorname{Ad}_U=\operatorname{Ad}_{U_B}K_n.
\tag{B19.5}
\]
No selective branch intertwining is asserted. The projective input flag $J\in\{0,1\}$, for $P,Q$, and the fair independent random-SWAP coin $W\in\{0,1\}$, for $I,U$, give two different extensions of the same nonselective $RB$ marginal. They are not jointly classical random variables on one assumed state.

For the fixed-reference score $J_R(\rho_{RB})=2I(R:B)-3S(R)$, an arbitrary classical extension $X$ satisfies
\[
J_R(\rho)=\sum_xp_xJ_R(\rho^x)-I(R:X)-2I(R:X|B).
\tag{B19.6}
\]
To verify it, use
$\sum_xp_xI(R:B)_{\rho^x}=I(R:B)_\rho+I(R:X|B)-I(R:X)$
and
$\sum_xp_xS(R)_{\rho^x}=S(R)_\rho-I(R:X)$.
For the fair coin, $I(R:W)=0$, and each branch has score $t(\tau)$, by (B19.5). For the projector flag, normalized branches have their actual pure-reference legal-input scores $t_j$. Consequently
\[
\boxed{t(\tau)=s\,t_0+(1-s)t_1+\Lambda_C(\tau),}
\tag{B19.7}
\]
\[
\boxed{\Lambda_C=2I(R:W|B)_{W}-I(R:J)_{J}-2I(R:J|B)_{J}.}
\tag{B19.8}
\]
Every binary classical MI or CMI in (B19.8) is between 0 and 1, so $-3\le\Lambda_C\le2$. In the successful $P$ branch the pair is a pure singlet tensor factor and may be removed. In the $Q$ branch the canonical spin-1 completion reconstructs exactly the projected input; these are the legal branches of A19's stopped instrument.

## B19.2. One coherent qubit, with the true environment

Use the canonical single-site Stinespring isometry
\[
V_p|v\rangle=\sqrt{1-p}|v\rangle_B|0\rangle_E
 +\sqrt{p/3}\sum_{a=x,y,z}\sigma_a|v\rangle_B|a\rangle_E.
\tag{B19.9}
\]
For the chosen pair, the physical bath has two four-dimensional factors. Let $U_E$ exchange them. Including all other factors and the auxiliary channel,
\[
V U=(U_B\otimes U_E)V.
\tag{B19.10}
\]
The qubit isometry $D_A=P\otimes|0\rangle_F+Q\otimes|1\rangle_F$, followed by $V$, gives the pure state
\[
|\Omega\rangle_{FRBE}
 =|0\rangle_FVP|\psi\rangle_{RA}
  +|1\rangle_FVQ|\psi\rangle_{RA}.
\tag{B19.11}
\]
Measuring $F$ in the $Z$ basis gives exactly the projective flag $J$. In its $X$ basis,
\[
|\Omega\rangle
 =\frac1{\sqrt2}\left(|+\rangle_F|\Psi\rangle_{RBE}
 -|-\rangle_F(U_B\otimes U_E)|\Psi\rangle_{RBE}\right),
\quad |\Psi\rangle=V|\psi\rangle.
\tag{B19.12}
\]
The two outcomes are fair and give exactly the random-SWAP extension, with an irrelevant conditional global minus sign. The full-reference input makes both conditional $RBE$ vectors pure. Their overlap is $\langle\psi|U|\psi\rangle=1-2s$, hence
\[
I(W:RBE)_{W}=h_2(s).
\tag{B19.13}
\]
This follows either from the two nonzero eigenvalues of the mean of two pure vectors or from $S(F)=h_2(s)$ in (B19.11).

Bob-only dephasing has the dilation
\[
|\Omega_B\rangle
 =\frac1{\sqrt2}\left(|+\rangle|\Psi\rangle
 -|-\rangle U_B|\Psi\rangle\right).
\tag{B19.14}
\]
The actual input dephasing differs by a controlled operation on the **whole bath**:
\[
|\Omega\rangle=C_F^X(U_E)|\Omega_B\rangle,
\qquad C_F^X(U_E)=|+\rangle\langle+|\otimes I_E
 +|-\rangle\langle-|\otimes U_E.
\tag{B19.15}
\]
Thus the common coherent qubit is exact, but input spin projection and Bob spin projection are different selective instruments. The physical Pauli weights enter the coupling of $F$ to $E$, not just the abstract covariance relation.

## B19.3. A relative-entropy proof of the bath-credit inequality

Let $\Delta_Z$ dephase $F$ in (B19.11), and set $\omega=\Omega_{FRB}$. Pinching gives the exact relative entropy identity
\[
\begin{aligned}
D(\omega\Vert\Delta_Z\omega)
 &=S(\Delta_Z\omega)-S(\omega)\\
 &=h_2(s)+sS(RB)_0+(1-s)S(RB)_1-S(E)_{\Omega}\\
 &=h_2(s)-I(J:E)_{J}.
\end{aligned}
\tag{B19.16}
\]
The last equality uses the purity of each normalized $RBE$ branch, so $S(RB)_j=S(E)_j$. Relative entropy is finite: the support of a positive matrix lies in the support of its projective pinching.

Measuring $F$ in the $X$ basis sends the second relative-entropy argument to $I_W/2\otimes\Omega_{RB}$. The first argument becomes the actual random-SWAP $WRB$ state. Data processing gives
\[
\boxed{I(W:RB)_{W}\le h_2(s)-I(J:E)_{J}.}
\tag{B19.17}
\]
Combining (B19.13) with the exact chain rule yields the physical bath credit
\[
\boxed{I(W:E\mid RB)_{W}\ge I(J:E)_{J}.}
\tag{B19.18}
\]
Define the nonnegative uncertainty/DPI slack
\[
\delta_C=h_2(s)-I(J:E)_{J}-I(W:RB)_{W}\ge0.
\tag{B19.19}
\]
Then
\[
I(W:E|RB)_{W}=I(J:E)_{J}+\delta_C.
\tag{B19.20}
\]
This is an uncertainty relation with two quantum memories, proved here directly. It is not a joint classical $W,J$ assertion. It compares information within one coherent extension and preserves the true whole environment.

## B19.4. Complete singlets force an explicit actual pair-bath record

Every complete singlet input, including one correlated with $R$ or an auxiliary block, has an $SU(2)$-invariant pair marginal. The physical two-spin representation has spin 0 and spin 1 once each; Schur's lemma therefore gives
\[
\rho_C=\rho_s=sP+\frac{1-s}{3}Q.
\tag{B19.21}
\]
Whenever the respective branch has nonzero probability, its normalized conditional pair input is exactly $P$ or $Q/3$. Endpoint formulas use continuity and the convention that zero-probability entropy terms vanish. No multiplicity of the **remaining** singlet space has been discarded. Write
\[
\eta_0=(\mathcal N_p^c)^{\otimes2}(P),\quad
\eta_1=(\mathcal N_p^c)^{\otimes2}(Q/3),\quad
\eta_s=s\eta_0+(1-s)\eta_1,
\tag{B19.22}
\]
where the complements are the canonical true baths of (B19.9), and define
\[
\chi_p(s)=S(\eta_s)-sS(\eta_0)-(1-s)S(\eta_1),
\qquad e_p(s)=h_2(s)-\chi_p(s).
\tag{B19.23}
\]
These are respectively $I(J:E_C)$ and $H(J|E_C)$ of the actual two-site bath. In particular $0\le e_p(s)\le h_2(s)$. The function $e_p$ is concave in $s\in[0,1]$: the $JE_C$ state is affine in $s$, and conditional entropy is concave. For completeness, introduce a classical mixing flag $D$. Strong subadditivity gives $H(J|E_C)\ge H(J|E_CD)=\sum_dq_d H(J|E_C)_{s_d}$, which is precisely the required concavity.

Let $E_{\bar C}$ denote **all** complementary outputs except this pair bath. The exact chain rule gives
\[
I(J:E)_{J}=\chi_p(s)+I(J:E_{\bar C}|E_C)_{J}.
\tag{B19.24}
\]
Using (B19.13), (B19.20), and (B19.24) in (B19.8) proves the main exact physical decomposition:
\[
\boxed{\Lambda_C=2e_p(s)-\mathcal Q_C,}
\tag{B19.25}
\]
\[
\boxed{\begin{aligned}
\mathcal Q_C={}&2I(W:B)_{W}+I(R:J)_{J}+2I(R:J|B)_{J}\\
 &+2I(J:E_{\bar C}|E_C)_{J}+2\delta_C\ge0.
\end{aligned}}
\tag{B19.26}
\]
The last two terms explicitly retain the nonlocal bath spin record and the quantum uncertainty slack. They are exactly the terms that an analysis of only a small pair marginal would miss. The theorem is valid with arbitrary auxiliary channel $L$, including the other actual noisy singlet block.

### An elementary closed formula from physical bath SWAP parity

Let $Y\in\{+,-\}$ measure $U_E$ on the pair bath, and put
\[
\lambda=1-\frac{4p}{3},\qquad
\beta=\frac{1-\lambda^2}{4}=2\frac p3\left(1-\frac{2p}{3}\right).
\tag{B19.27}
\]
For the two possible pair inputs,
\[
\Pr(Y=-|J=0)=3\beta,\qquad \Pr(Y=-|J=1)=\beta.
\tag{B19.28}
\]
A direct derivation is as follows. Put $a=1-p,q=p/3$, and use $\sum_{r=x,y,z}\sigma_r\otimes\sigma_r=I-4P$. Expanding (B19.9),
\[
V_{p}^{\otimes2\,*}(I_B\otimes U_E)V_p^{\otimes2}
=(a^2+3q^2)I+2q(a+q)\sum_r\sigma_r\otimes\sigma_r.
\tag{B19.29}
\]
Its expectation is $1-6\beta$ on $P$ and $1-2\beta$ on $Q/3$; the odd probabilities are half of one minus these values. Therefore
\[
\chi_p(s)\ge\chi_p^{\rm par}(s)
:=h_2(\beta(1+2s))-s h_2(3\beta)-(1-s)h_2(\beta),
\tag{B19.30}
\]
\[
e_p(s)\le e_p^{\rm par}(s)
:=h_2(s)-h_2(\beta(1+2s))+s h_2(3\beta)+(1-s)h_2(\beta).
\tag{B19.31}
\]
The second function is $H(J|Y)$, so it is concave. All these scalar quantities are elementary explicit functions of the actual $p$, with no selected numerical $p$ criterion.

For an entirely analytic strict credit, $0<3\beta<5/12<1/2$ on the target interval, and
\[
-h_2''(x)=\frac1{(\ln2)x(1-x)}
\ge\frac1{3\beta(1-3\beta)\ln2},\qquad x\in[\beta,3\beta].
\tag{B19.32}
\]
Strong concavity of $h_2$, with endpoint separation $2\beta$, gives
\[
\boxed{\chi_p^{\rm par}(s)
\ge\frac{2\beta}{3(1-3\beta)\ln2}\,s(1-s).}
\tag{B19.33}
\]
At fixed prior away from 0 and 1 the physical record is at least order $p$ as $p\downarrow0$. The generic double-replacement bound of B19.7 below is only order $p^2$.

## B19.5. The exact pair-bath spectrum, including all multiplicities

This section supplies an independently checkable finite formula for $\chi_p(s)$, not just the parity lower bound. Set
\[
a=1-p,\quad q=p/3,\quad c=(1-4s)/3.
\tag{B19.34}
\]
The pair bath is $(\mathbf0\oplus\mathbf1)^{\otimes2}$, because a single Pauli bath has scalar basis vector $0$ and vector basis $x,y,z$. Its Gram matrix is
\[
(G_s)_{ab,cd}=\sqrt{w_aw_bw_cw_d}\,
\operatorname{Tr}[(\sigma_c\sigma_a\otimes\sigma_d\sigma_b)\rho_s],
\quad w_0=a,\ w_x=w_y=w_z=q.
\tag{B19.35}
\]
It is unitarily equal to $\eta_s$. The scalar bath block has basis $00,(xx+yy+zz)/\sqrt3$:
\[
G^{(0)}_s=\begin{pmatrix}
a^2&\sqrt3 aqc\\ \sqrt3 aqc&q^2(1-2c)
\end{pmatrix}.
\tag{B19.36}
\]
There are three identical spin-1 odd blocks,
\[
G^{(1,-)}_s=\begin{pmatrix}
aq(1-c)&2i c\sqrt{aq^3}\\-2i c\sqrt{aq^3}&q^2(1-c)
\end{pmatrix},
\tag{B19.37}
\]
where a common change of sign or phase of the second basis vector changes only the displayed off-diagonal signs. The spin-1 even part has eigenvalue $aq(1+c)$, with multiplicity 3. The spin-2 part has eigenvalue $q^2(1+c)$, with multiplicity 5. Thus the bath dimensions are $2+3\cdot2+3+5=16$, and the trace is
\[
a^2+6aq+9q^2=(a+3q)^2=1.
\tag{B19.38}
\]
Explicitly, its eigenvalues are
\[
u_\pm=\tfrac12\left(a^2+q^2(1-2c)
\pm\sqrt{[a^2-q^2(1-2c)]^2+12a^2q^2c^2}\right),
\tag{B19.39}
\]
\[
v_\pm=\tfrac12\left(q(a+q)(1-c)
\pm\sqrt{q^2(a-q)^2(1-c)^2+16aq^3c^2}\right),
\tag{B19.40}
\]
where $u_\pm$ each have multiplicity 1 and $v_\pm$ each have multiplicity 3, followed by the multiplicity-3 and multiplicity-5 eigenvalues above. Take $0\log0=0$. These formulas specify $S(\eta_s)$ and hence (B19.23) with no numerical diagonalization. At $s=1$, the nonzero eigenvalues are $a^2+3q^2$ once and $2q(a+q)$ three times (rank 4). At $s=0$, there is one nonzero scalar eigenvalue, three nonzero odd-spin-1 eigenvalues, three even-spin-1 eigenvalues, and five spin-2 eigenvalues (rank 12 for $p\in I$). The symbolic certificate checks the whole Gram matrix, its invariant subspaces, traces, endpoints, and parity probabilities.

## B19.6. Averaging and the stopped reward: a common physical background

The total-spin identity on the **complete** singlet space is
\[
\frac1{\binom n2}\sum_C P_C=\pi_n I,
\qquad \pi_n=\frac{n+2}{4(n-1)}.
\tag{B19.41}
\]
For every actual conditional legal input, $\mathbb E_Cs_C=\pi_n$. Averaging (B19.25) and using concavity of $e_p$ gives the finite physical bound
\[
\boxed{\mathbb E_C\Lambda_C\le2e_p(\pi_n)-\mathbb E_C\mathcal Q_C.}
\tag{B19.42}
\]
For the stopped deletion of A19, let $T$ be its first successful pair projection, and $\mathcal H_{r-1}$ the complete pre-step history. Every history has coarse success probability $\pi_n$, so $\mathbb ET=1/\pi_n\le4$. At every history retain its complete conditional reference, its legal original input, the actual channel, and the true bath. Define
\[
\begin{aligned}
\mathcal F_{n,p}(\tau):={}&
2\mathbb E\sum_{r\le T}
\left[e_p(\pi_n)-\mathbb E_{C_r|\mathcal H_{r-1}}e_p(s_{C_r})\right]\\
&+\mathbb E\sum_{r\le T}\mathcal Q_{C_r}\ \ge0,
\end{aligned}
\tag{B19.43}
\]
\[
\kappa_{n,p}=\frac{2e_p(\pi_n)}{\pi_n}.
\tag{B19.44}
\]
Each bracket in the first line is nonnegative by concavity. Bounded binary information terms and the geometric tail make every sum integrable. Conditional averaging of (B19.25) gives the **exact** identity
\[
\boxed{\mathcal C(\tau)=\kappa_{n,p}-\mathcal F_{n,p}(\tau).}
\tag{B19.45}
\]
This decomposes the signed stopped cost into a common physical background and explicit nonnegative credits. It neither assumes nor forces the positive cost to vanish. In particular, for any auxiliary channel $L$,
\[
\boxed{0\le v_n(L)-v_{n-2}(L)\le\kappa_{n,p}
\le\frac{2e_p^{\rm par}(\pi_n)}{\pi_n}
\le\frac{2h_2(\pi_n)}{\pi_n}\le8h_2(1/4)<6.491.}
\tag{B19.46}
\]
The last inequality follows since $\frac{d}{dx}[h_2(x)/x]=\log_2(1-x)/x^2\le0$ and $\pi_n\ge1/4$. At $n=2$, $e_p(1)=0$, as it must: the singlet input space is one dimensional. For the diagonal joint value, sequentially delete one pair in each block, using the same allowed auxiliary-channel statement:
\[
0\le b_n-b_{n-2}\le2\kappa_{n,p}.
\tag{B19.47}
\]

For a chosen exact local optimizer, let $D_{\rm loc}=a_{n-2}-\mathbb Et(\tau_H)\ge0$. For a chosen exact joint optimizer, let $D_{\rm joint}=b_{n-2}-\mathbb Et(\tau_{H_1H_2})\ge0$. The joint $\mathcal F_{\rm joint}$ is the sum of the actual conditional credit in its two sequential deletions. The two positive backgrounds cancel:
\[
\boxed{\begin{aligned}
a_n-a_{n-2}&=\kappa_{n,p}-\mathcal F_{\rm loc}-D_{\rm loc},\\
b_n-b_{n-2}&=2\kappa_{n,p}-\mathcal F_{\rm joint}-D_{\rm joint},\\
\mathcal G_n-\mathcal G_{n-2}
&=2(\mathcal F_{\rm loc}+D_{\rm loc})
 -(\mathcal F_{\rm joint}+D_{\rm joint}).
\end{aligned}}
\tag{B19.48}
\]
Different local and joint detailed histories are not identified. Their marginal inputs are not presumed near optimal. Their references are not replaced by smaller purifiers. Equation (B19.48) is exact accounting with physically resolved credits; **it is not yet a bound** on its last line.

The missing physical comparison is now concrete: does joint optimization save a persistent amount of the nonlocal bath spin record, uncertainty slack, Bob coin visibility, reference spin record, or terminal local reoptimization cost? A useful theorem must compensate this saving, perhaps over several lengths, for internally reachable joint near optimizers. The common scalar background and the fact that all individual credits are nonnegative do not compare the credits of two different optimizers. Merely replacing the last line by an assumed contraction factor would add the missing conclusion as a premise.

## B19.7. A second physical bound: actual double replacement

For clarity this independent mechanism is kept separate; it is useful for arbitrary external quantum conditioning, but weaker in small $p$ than the actual singlet bath parity credit.

Put $d_p=4p/3$, $r_p=d_p^2$, and $\mathcal R(X)=\operatorname{Tr}(X)I/2$. The actual channel obeys
\[
\mathcal N_p=(1-d_p)\operatorname{id}+d_p\mathcal R,
\tag{B19.49}
\]
\[
\mathcal N_p^{\otimes2}=r_p\mathcal R^{\otimes2}+(1-r_p)\mathcal H_p,
\quad
(1-r_p)\mathcal H_p=(1-d_p)^2\operatorname{id}^{\otimes2}
 +d_p(1-d_p)(\operatorname{id}\otimes\mathcal R+\mathcal R\otimes\operatorname{id}).
\tag{B19.50}
\]
All coefficients are nonnegative and sum to one. A fair coin $W$ applies SWAP on the chosen input pair. Let $Z_0$ be any untouched quantum conditioning system in an arbitrary compatible initial extension $Z_0RA$. Independently flag the mixture (B19.50) by $S$. In its double-replacement branch, tracing the input pair is invariant under its swap, so $W$ is independent of **joint** $RZ_0B$. The other branch is a channel on $A$. Conditional data processing and the exact flagged expansion prove
\[
\begin{aligned}
I(W:RB|Z_0)
&\le I(W:RBS|Z_0)\\
&=(1-r_p)I(W:RB|Z_0,S=1)\\
&\le(1-r_p)I(W:RA|Z_0).
\end{aligned}
\tag{B19.51}
\]
Here $S$ is an analytical receiver extension; it is not claimed to be an accessible flag of the original channel. This proof uses only the output-state mixture and gives no free operational resource. Subtracting $I(W:B|Z_0)$ by the chain rule gives
\[
\boxed{I(R:W|BZ_0)\le(1-r_p)I(W:RA|Z_0)-I(W:B|Z_0).}
\tag{B19.52}
\]
For the full pure-reference input with no additional quantum conditioning (or on each complete classical stopped history), $I(W:RA)=h_2(s)$. Thus (B19.13) implies
\[
I(W:E|RB)\ge r_ph_2(s),
\quad
\mathbb E_C\Lambda_C\le2(1-r_p)h_2(\pi_n)
-2\mathbb E_CI(W:B)-\mathbb E_C[I(R:J)+2I(R:J|B)].
\tag{B19.53}
\]
It can be combined with B19.4 by taking the better concave envelope. No arbitrary quantum-conditioning replacement of the pure-input $h_2(s)$ identity is used in the stopped theorem.

### Why the orientation of conditional information matters

One cannot instead assume $I(R:W|B)\le\eta I(R:W|A)$ when a channel processes $A$ into the **conditioning** system $B$. A classical counterexample suffices: take independent fair bits $R,W$, let $Y=R\oplus W$, $A=(R,Y)$, and let a channel discard the first component, leaving $B=Y$. Then
\[
I(R:W|A)=0,\qquad I(R:W|B)=1.
\tag{B19.54}
\]
This is a scope obstruction to a generally oriented conditional SDPI, not an actual-singlet near-optimal counterexample. The valid proof (B19.51) contracts information **to** $RB$, with $Z_0$ untouched, and then performs the exact subtraction in (B19.52).

## B19.8. Calibration and limitations

For $n=4$, $\dim A_4=2$, and each physical pair $P_C,Q_C$ has rank one on $A_4$. Every normalized projector branch input is pure and has $t_j=0$, at every physical $p$. Consequently
\[
\Lambda_C(\tau)=t_{4,p}(\tau)\quad\text{for every pair }C.
\tag{B19.55}
\]
At $p=0$, the environment is trivial and $\Lambda_C=I(R:J)\le h_2(s)$. This internal finite calibration prevents interpreting the loose general bound $\Lambda\le2$ as an equality criterion. Numerical checks in the certificate are supplementary; all channel statements above are proved for the full parameter interval.

The retained physical structure is stronger than bare covariance: the complete singlet forces Werner pair marginals; the real Pauli weights give distinct bath parity probabilities; complementary measurements of the same coherent qubit convert that distinguishability into the correct signed ledger credit. Nevertheless, it remains a constant length-reduction theorem. Root's actual slow mode shows that random swaps alone cannot give an $n$-uniform strict mixing theorem. The present inequalities do not exclude that slow mode on internally reachable near optimizers and do not prove a comparison between $\mathcal F_{\rm joint}+D_{\rm joint}$ and $2(\mathcal F_{\rm loc}+D_{\rm loc})$. Effective gain tails, buffered regularization, a new capacity interval, and the final analytic tight rate all remain **OPEN**.

## B19.9. A stronger elementary bath measurement: retain the one-error flag

Branch D independently derived and symbolically checked the following refinement. It can replace the parity lower bound when useful, while the exact envelope $e_p$ in B19.23 remains the main statement.

Measure whether the two canonical bath labels contain exactly one nonidentity Pauli label. Its probability is
\[
q_1=6(1-p)(p/3)=2p(1-p),
\tag{B19.56}
\]
independent of the pair input and of $J$. Indeed every Kraus operator in that sector has squared norm $aqI$ on the physical pair. In each of its three two-dimensional subspaces $\{|0r\rangle,|r0\rangle\}$, the bath Gram block for $\rho_s$ is
\[
aq\begin{pmatrix}1&c\\c&1\end{pmatrix},
\qquad c=(1-4s)/3.
\tag{B19.57}
\]
Measuring odd SWAP parity inside this sector has conditional probability $(1-c)/2$. This equals $1$ on the singlet input and $1/3$ on the triplet input. Keep the sector flag, measure parity only inside the one-error sector, and merge the other sector outcomes. The flag itself is $J$-independent, so its mutual information is exactly the one-error probability times its conditional mutual information. This lawful bath measurement gives
\[
\boxed{\chi_p(s)\ge\chi_p^{(1)}(s)
 :=2p(1-p)\left[
 h_2\!\left(\frac{1+2s}{3}\right)
 -(1-s)h_2(1/3)\right].}
\tag{B19.58}
\]
Equivalently, the first binary entropy may be written as $h_2(2(1-s)/3)$. This formula, including every coefficient, holds on the full parameter interval. The corresponding $h_2(s)-\chi_p^{(1)}(s)$ is a classical conditional entropy and is concave in $s$. It can therefore be substituted in the Jensen/stopping upper bound as an explicitly computable relaxation of $e_p$. The full pair bath can carry additional information in coherent superpositions of different error-count sectors; neither this classical measurement nor the coarser parity measurement replaces that full environment.

## B19.10. The fixed-input joint/local comparison retains a transverse quantum term

The following exact interface was also independently checked by root. Fix any actual input $\tau_{12}$ on $A_n\otimes A_m$, and its marginal $\tau_1$. Delete a chosen pair in the first block. Let $\Lambda_{12}$ be the joint reward, with complete reference purifying $\tau_{12}$, and let $\Lambda_1$ be the marginal reward, with complete reference purifying $\tau_1$ (which can be taken to be $RA_2$). These are different reference systems. Write $B_i,E_i$ for the **whole** outputs of block $i$.

The $W$ state is the fair pair-SWAP input extension and its actual output; the $J$ state is the retained-$n$ projector extension and its actual output. Both have the same nonselective marginal on each input/output system, but remain different extensions. Then
\[
\boxed{\begin{aligned}
\Lambda_{12}-\Lambda_1={}&
 I(W:A_2|A_1)_{W}
 -2I(W:B_2|B_1)_{W}+2I(W:E_2|E_1)_{W}\\
&+2I(J:B_2|B_1)_{J}-2I(J:E_2|E_1)_{J}.
\end{aligned}}
\tag{B19.59}
\]
To prove it, write $t_K=2S(B)-2S(E)-S(A)$ without changing its complete purification. For a covariant fair twirl, every conditional $A,B,E$ entropy equals the untwirled entropy. Thus
\[
t_K(\tau)-t_K(\mathcal M\tau)
=I(W:A)+2I(W:E)-2I(W:B).
\tag{B19.60}
\]
For the projector ensemble,
\[
t_K(\mathcal M\tau)-\sum_jp_jt_K(\tau_j)
=2I(J:B)-2I(J:E)-I(J:A).
\tag{B19.61}
\]
Apply these two identities to the joint channel and to block 1, then subtract and use the MI chain rules. The resulting input projector term is
$-I(J:A_2|A_1)$. It vanishes **because this particular retained-$n$ physical flag is determined by the orthogonal $P,Q$ sectors of $A_1$**: both $I(J:A_1A_2)$ and $I(J:A_1)$ equal $h_2(s)$. An arbitrary measurement flag would not permit this omission. The remaining terms are exactly (B19.59).

The $J$-induced marginal ensemble on $A_2$ is lawful and has barycenter $\tau_2$. Local reoptimization therefore controls
\[
\boxed{I(J:A_2)+2I(J:E_2)-2I(J:B_2)
=\sum_jp_jt_{K_m}(\tau_2^j)-t_{K_m}(\tau_2)
\le a_m-t_{K_m}(\tau_2).}
\tag{B19.62}
\]
This is an **unconditioned** comparison. It does not remove the conditioned $B_1,E_1$ quantities in (B19.59), and does not pay the fair-coin input CMI. Thus the difference of optimized deletion costs requires more than applying a scalar bound to each block.

In the noiseless case $B_i=A_i$ and $E_i$ is trivial. The same orthogonal-sector property gives $I(J:A_2|A_1)=0$, so
\[
\Lambda_{12}-\Lambda_1=-I(W:A_2|A_1)\le0.
\tag{B19.63}
\]
Actual noise changes the conditioning systems in the two complementary extensions. This locates a specific quantum information-flow obstruction; it is not a physical inequality paying it. In particular, using joint nearoptimality to replace the input quantum memory $A_2$ by recoverable $B_2$ would require a proof with reference $RA_1$, whereas the available original leakage concerns only the smaller complete reference of $\tau_{12}$.

## B19.11. An internal actual-domain obstruction to raw marginal-reward domination

This example disproves the overstrong inequality $\Lambda_{12}\le\Lambda_1(\tau_1)$ for all actual inputs, on a whole interval of the actual noise parameter. It does not disprove a claim that retains lawful local reoptimization credit or restricts to joint near optimizers.

Take $n=m=4$ and an orthonormal basis $|0_L\rangle,|1_L\rangle$ of the complete singlet $A_4$. Let
\[
|\Phi_L\rangle_{A_4A_4}
=\frac{|0_L0_L\rangle+|1_L1_L\rangle}{\sqrt2},
\qquad \omega_4=I_{A_4}/2.
\tag{B19.64}
\]
The joint input and every normalized input-projector branch are pure. Hence their $t$ scores are zero at every actual $p$, and $\Lambda_{12}=0$. The local marginal is $\omega_4$; by B19.55, $\Lambda_1=t_{4,p}(\omega_4)$.

We now bound this local score without a numerical parameter criterion. Root supplied the following sharper elementary route for proving its sign. Put $d=4p/3$. Equation (B19.49) says that the actual $\mathcal N_p$ is a degraded version of a flagged erasure channel $\mathcal E_d$: replace its erasure output by $I/2$ and leave its unerased qubit unchanged. Coherent information is monotone under receiver postprocessing, so
\[
I_c(\tau,K_4)\le I_c(\tau,\mathcal E_d^{\otimes4}).
\tag{B19.65}
\]
Every single physical qubit of any $\tau$ on $A_4$ is maximally mixed and has entropy 1. After tracing out one qubit, the three remaining spins have only the spin-$1/2$ carrier coupled to that qubit into a fixed singlet. The complete multiplicity is $M_{3,1/2}\cong A_4$. Thus, for each cut, a fixed isometry identifies the three-site marginal with
\[
\rho_{\rm three}\cong(I_2/2)\otimes W\tau W^\dagger,
\qquad S(\rho_{\rm three})=1+S(\tau).
\tag{B19.66}
\]
No input eigenvalue assumption enters this identity. The certificate checks the equivalent exact Kraus identity $K_j^\dagger K_k=\delta_{jk}I_{A_4}/2$ for the partial-bra Kraus operators of every removed physical site.

For a retained subset $S$, the flagged erasure coherent information averages $S(\tau_S)-S(\tau_{S^c})$ with weight $(1-d)^{|S|}d^{4-|S|}$. The size-2 terms cancel with their complements. The size-4/0 and size-3/1 terms give exactly
\[
\begin{aligned}
I_c(\tau,\mathcal E_d^{\otimes4})
&=\left[(1-d)^4-d^4
 +4d(1-d)^3-4d^3(1-d)\right]S(\tau)\\
&=(1-6d^2+4d^3)S(\tau).
\end{aligned}
\tag{B19.67}
\]
Consequently
\[
t_{4,p}(\tau)\le (1-12d^2+8d^3)S(\tau).
\tag{B19.68}
\]
The scalar coefficient has derivative $-24d(1-d)<0$ for $0<d<1$. At $p=63/256$, hence $d=21/64$, its exact value is $-307/32768$. Thus, throughout the whole interval $p\in[63/256,1/4)$,
\[
\boxed{a_4(p)=0,\qquad
t_{4,p}(\omega_4)\le-307/32768,\qquad
\Lambda_{12}-\Lambda_1\ge307/32768>0.}
\tag{B19.69}
\]
The local maximum equals zero because every pure legal input has score zero, and (B19.68) makes every mixed input's score negative in this interval. This does not determine the joint maximum $b_4$.
This is a fixed small-block, actual physical input, not an external-memory construction. Nevertheless, it is **not** certified joint-near-optimal, and its bad marginal score creates a lawful local deficit that can pay the displayed gap. It rules out removing local reoptimization from the bridge, and leaves the intended near-optimal credit comparison open.


\clearpage

# C19 - Lawful Bayesian comparison, physical polar transport, and signed local credit

This branch proves a finite comparison theorem for the actual stopped deletion instrument. It does **not** prove an effective joint-gain tail or an analytic tight capacity formula. All entropy logarithms are base 2. Natural logarithms are written `ln`. The statements concerning actual channels hold for every `0<p<1/4`; several algebraic statements hold for arbitrary finite-dimensional channels. No selected numerical value of `p` is used as a proof criterion.

The stopped instrument and its sharp ledger were independently found in branches A and C. We use the complete CP construction and independently audited bounds in `../renewal/PROOFS.md`; the reference-information bound was supplied by D. The new contribution here is a lawful input-preserving ensemble coupled to every shortened physical branch, its constant averaged channel cost, and an exact joint/local comparison preserving every signed CMI and every optimization deficit.

## C19.1. Notation and the instrument facts used

For a finite-dimensional channel `N:A→B`, choose its **whole** Stinespring environment `E`. Set

\[
t_N(\tau)=2S(N\tau)-2S(N^c\tau)-S(\tau)
=S(\tau)-2\ell_N(\tau),\qquad
\ell_N(\tau)=I(R:E),
\tag{C19.1}
\]

where `R` purifies the complete input. Let

\[
a(N)=\max_\tau t_N(\tau),\qquad
\delta_N(\tau)=a(N)-t_N(\tau)\ge0.
\tag{C19.2}
\]

In the physical model, `A_n=M_{n,0}` is the complete even-`n` singlet multiplicity space and

\[
K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n},\qquad
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\tag{C19.3}
\]

Thus `p` is the **total** nonidentity Pauli probability. Write `a_n=a(K_{n,p})`, `b_n=a(K_{n,p}⊗K_{n,p})`, and `G_n=b_n−2a_n`. The `p` argument is suppressed only inside formulas that hold for every `p`.

The stopped physical instrument has one Kraus operator

\[
F_h:A_n\longrightarrow A_{n-2}
\]

for each complete finite pair/outcome history `h`, and

\[
\sum_h F_h^\dagger F_h=I_{A_n}.
\tag{C19.4}
\]

It repeatedly chooses a uniform physical pair, projects onto pair singlet/triplet, and stops at the first singlet. Put

\[
\pi_n=\frac{n+2}{4(n-1)},\qquad
q_n=1-\pi_n,\qquad
g_n=\frac{h_2(\pi_n)}{\pi_n},\qquad
g_*=4h_2(1/4)<3.246.
\tag{C19.5}
\]

At `n=2`, interpret `A_0` as one-dimensional; then `π_2=1` and `g_2=0`. For every input, stopping length `T` is geometric with success probability `π_n`, so `E T=1/π_n≤4`. Detailed histories need not have input-independent probabilities.

For an arbitrary auxiliary input `Z` with channel `L:Z→D`, stop only on `A_n`. For normalized input `τ_{A_n Z}`, define

\[
p_h=\operatorname{Tr}(F_h\otimes I)\tau(F_h^\dagger\otimes I),\qquad
\sigma_h=\frac{(F_h\otimes I)\tau(F_h^\dagger\otimes I)}{p_h}.
\tag{C19.6}
\]

Terms of zero probability are omitted. Let

\[
N=K_{n,p}\otimes L,\qquad M=K_{n-2,p}\otimes L.
\]

The audited exact ledger and bounds are

\[
\mathcal C(\tau):=t_N(\tau)-\sum_h p_h t_M(\sigma_h),\qquad
-\frac3{\pi_n}\le\mathcal C(\tau)\le\frac2{\pi_n}.
\tag{C19.7}
\]

For the complete original purifier `R`, the same instrument satisfies

\[
c(\tau):=I(R:H)=S(\tau)-\sum_h p_hS(\sigma_h)
\in[0,g_n].
\tag{C19.8}
\]

These are input-comparison statements. They do not implement repeated free measurements on Bob's already noisy output. An auxiliary quantum system that has been changed by the instrument or by a channel is not an untouched side information register for the estimate `I(R:H)≤g_n`.

## C19.2. Exact Bayesian partner of an efficient instrument

The following statement is independent of the particular physical instrument.

**Theorem C19.2.** Let `A,Q` be finite-dimensional, let `{F_h:A→Q}` be a finite or countable efficient instrument satisfying (C19.4), and let `τ_A` be any density operator, with no invertibility assumption. Define `p_h,σ_h` as above and

\[
\eta_h=\frac{\sqrt\tau F_h^\dagger F_h\sqrt\tau}{p_h}.
\tag{C19.9}
\]

Then:

1. `η_h` is a normalized legal input on the **original** domain and
   \[
   \sum_h p_h\eta_h=\tau.
   \tag{C19.10}
   \]
2. `η_h` and `σ_h` have exactly the same nonzero eigenvalues, including all multiplicities. In particular,
   \[
   S(\eta_h)=S(\sigma_h),\qquad
   \operatorname{rank}\eta_h=\operatorname{rank}\sigma_h.
   \tag{C19.11}
   \]
3. There is a canonical support partial isometry `U_h:Q→A`,
   \[
   U_h=\sqrt\tau F_h^\dagger(F_h\tau F_h^\dagger)^{-1/2},
   \qquad \eta_h=U_h\sigma_hU_h^\dagger,
   \tag{C19.12}
   \]
   with all inverses restricted to the positive support. It is an isometry on `supp σ_h`; it need not be a permutation or a covariance of the physical noisy channel.
4. The input Holevo information of the ensemble is
   \[
   \chi_A:=S(\tau)-\sum_h p_hS(\eta_h)
   =I(R:H).
   \tag{C19.13}
   \]

**Proof.** Normalization follows from `Tr √τ F_h†F_h √τ=p_h`; summing and using completeness gives (C19.10). Put `X_h=F_h√τ`. The two unnormalized density operators are `X_hX_h†` and `X_h†X_h`. The singular-value decomposition of `X_h` proves equality of their nonzero spectra. The support polar decomposition `X_h†=U_h(X_hX_h†)^{1/2}` gives (C19.12) and `U_h†U_h=Π_{supp σ_h}`. This also covers singular `τ`.

For (C19.13), use the canonical purification `|ψ_τ>=vec(√τ)` on `A⊗R`. The subnormalized conditional reference state after applying `F_h` to `A` is `(√τ F_h†F_h √τ)^T`. A fixed transpose only changes the identification of `R` with a copy of `A` and preserves spectra. Since the unconditional reference is unchanged, its Holevo information with `H` is exactly (C19.13). For a countable instrument all sums converge as finite-dimensional states, and `0≤χ_A≤S(τ)≤log dim A`; no infinite classical entropy is needed. \ensuremath{\square}

The important distinction is exact: physical posteriors `F_hτF_h†` lie in the shortened physical domain; Bayesian posteriors `√τF_h†F_h√τ` preserve the original input in ensemble. Their spectra agree, whereas their physical code subspaces generally differ.

This is an input-comparison construction. Although the ensemble can be represented by a suitable POVM on a canonical reference copy, the reference is not assumed to be an available physical party in the communication task. No free operation on the inaccessible reference or a new capacity-achieving protocol is inferred.

## C19.3. Constant averaged physical polar comparison

Apply `N` and its **whole** complement to the Bayesian ensemble from C19.2. Write

\[
\chi_B=S(N\tau)-\sum_h p_hS(N\eta_h),\qquad
\chi_E=S(N^c\tau)-\sum_h p_hS(N^c\eta_h).
\tag{C19.14}
\]

All three quantities are ordinary Holevo mutual informations for the Bayesian cq ensemble. Data processing gives

\[
0\le\chi_B,\chi_E\le\chi_A=c(\tau).
\tag{C19.15}
\]

Define the Bayesian score credit and the physical polar transport cost by

\[
\mathcal B(\tau):=\sum_h p_ht_N(\eta_h)-t_N(\tau),
\tag{C19.16}
\]

\[
\mathcal P(\tau):=\sum_h p_h\big[t_N(\eta_h)-t_M(\sigma_h)\big].
\tag{C19.17}
\]

Every term uses a legal input for its displayed channel. The expression does not identify the incompatible original and shortened environments as simultaneous systems.

**Theorem C19.3.** For every physical input, every even `n≥2`, every `0<p<1/4`, and every auxiliary `L`,

\[
\boxed{\mathcal B=\chi_A+2\chi_E-2\chi_B,
\qquad -c\le\mathcal B\le3c.}
\tag{C19.18}
\]

Moreover,

\[
\boxed{\mathcal P=\mathcal C+\mathcal B
=2\sum_h p_h\big[\ell_M(\sigma_h)-\ell_N(\eta_h)\big].}
\tag{C19.19}
\]

Consequently,

\[
\boxed{-\frac3{\pi_n}-g_n\le\mathcal P(\tau)
\le\frac2{\pi_n}+3g_n.}
\tag{C19.20}
\]

In particular the signed averaged physical polar comparison is bounded by an explicit constant independent of block length, reference dimension, rank, and the auxiliary channel. This does **not** bound the absolute value of each rare branch cost or the average of branchwise absolute costs by a constant.

**Proof.** Substitute (C19.14) into `t=2S(B)−2S(E)−S(A)` to obtain (C19.18). Bounds follow from (C19.15), preserving the sign of Bob's term. The first equality in (C19.19) is the exact ledger. For its second equality use `S(η_h)=S(σ_h)` from (C19.11) separately in every branch and then `t=S−2ℓ`. Finally combine (C19.7), (C19.8), and (C19.18). \ensuremath{\square}

The constant bound is stronger than a dimension-based continuity argument `O(n√skew)`. It follows from the efficient instrument, its true noisy score ledger, and ensemble information bounds. No free covariance of the state-dependent `U_h` is asserted.

Branch B proves a sharper **actual-noise** background, using the fixed singlet/triplet two-spin bath states. Put

\[
\xi_0=\mathcal N_p^{c\,\otimes2}(P),\quad
\xi_1=\mathcal N_p^{c\,\otimes2}(Q/3),\quad
e_p(s)=h_2(s)-S(s\xi_0+(1-s)\xi_1)+sS(\xi_0)+(1-s)S(\xi_1),
\]

\[
\kappa_{n,p}=\frac{2e_p(\pi_n)}{\pi_n}\le2g_n.
\]

Its proved identity is `C=κ−F`, where `F≥0` retains the true bath spin record, Bob coin visibility, reference records, uncertainty slack, and Jensen credit. Consequently the upper bound in C19.20 improves to `κ_{n,p}+3g_n`. Here `F` is the physical remainder defined in `../physical/PROOFS.md`, B19.43, not an assumed joint/local cancellation. The two-site bath entropy is explicitly specified there for every `p`, rather than evaluated at one test parameter.

All countable-history comparisons have an explicit finite truncation. Put `d=dim(A_n⊗Z)` and retain only histories with `T≤k`. Since `0≤ℓ≤2S`, every original or shortened score lies in `[-3 log d,log d]`. Thus

\[
\left|\mathcal P-\sum_{T(h)\le k}p_h[t_N(\eta_h)-t_M(\sigma_h)]\right|
\le6q_n^k\log_2d.
\tag{C19.20a}
\]

The omitted Bayesian mean-score term has error at most `3q_n^k log d`; the omitted mean deficit in C19.4 is at most `4q_n^k log d`. These are bounds on unnormalized omitted averages, so they do not silently renormalize successful histories. With cutoffs `k_1,k_2` on two stops, replace `q_n^k` by `q_n^{k_1}+q_m^{k_2}`. The bounds hold for every input including singular and rare-branch cases, and do not depend on a capacity or leakage convergence modulus.

For deletion in two blocks, replace `F_h` by `F_{h_1}⊗F_{h_2}`, taking the second stop conditional on the first history. Then all preceding statements remain true with

\[
\gamma_{n,m}=g_n+g_m,\qquad
\mathcal C\in\left[-\frac3{\pi_n}-\frac3{\pi_m},
\frac2{\pi_n}+\frac2{\pi_m}\right],
\tag{C19.21}
\]

and `c≤γ_{n,m}`. The information bound follows from `I(R:H_1H_2)=I(R:H_1)+I(R:H_2|H_1)` and applying the untouched-reference theorem on each conditional second-stop input. In the equal-length case `γ_{n,n}≤2g_*` and the positive score cost is at most 16.

For a product input `α⊗β` and the product stopped instrument, the probabilities, physical states, Bayesian states, and support polar maps all factorize. For a correlated joint input they generally do not: `√τ_{12}(F_h†F_h⊗I)√τ_{12}` can be a correlated posterior, and its polar map can act on both blocks. Local physical measurement therefore does not justify replacing that map by two independent local encodings.

## C19.4. Explicit near-optimality credits and paired branches

**Theorem C19.4.** In C19.3 suppose

\[
a(N)-t_N(\tau)=\varepsilon_\tau\le\varepsilon.
\]

Then the *same* history probabilities provide the two legal near-optimal ensembles

\[
\boxed{\sum_h p_h\delta_N(\eta_h)
=\varepsilon_\tau-\mathcal B(\tau)
\le\varepsilon+g_n,}
\tag{C19.22}
\]

\[
\boxed{\sum_h p_h\delta_M(\sigma_h)
\le\varepsilon+\frac2{\pi_n},}
\tag{C19.23}
\]

and

\[
\boxed{\mathcal P(\tau)\le\frac2{\pi_n}+\varepsilon.}
\tag{C19.24}
\]

Here `a(M)≤a(N)` follows from adjoining an independent pure physical pair singlet, so that its output and whole environment are independent of the input purifier. For two-block deletion replace the right sides by `ε+γ_{n,m}` and `ε+2/π_n+2/π_m`, respectively.

**Proof.** Equation (C19.22) is the definition of the deficit and (C19.18). Since every `η_h` is an input for `N`, `B≤ε_τ`; insert this into `P=C+B` to obtain (C19.24). Finally,

\[
\sum_h p_h\delta_M(\sigma_h)
=a(M)-t_N(\tau)+\mathcal C(\tau)
\le\varepsilon_\tau+\frac2{\pi_n},
\]

which proves (C19.23). \ensuremath{\square}

Using branch B's actual-noise identity just stated, the sharper bounds are

\[
\sum_h p_h\delta_M(\sigma_h)\le\varepsilon+\kappa_{n,p},
\qquad \mathcal P(\tau)\le\kappa_{n,p}+\varepsilon.
\tag{C19.24a}
\]

At an exact optimizer, put `d_B=a(N)−Σ_h p_ht_N(η_h)=−B∈[0,g_n]`. Then

\[
\boxed{\kappa_{n,p}-\mathcal P=\mathcal F+d_B\ge0.}
\tag{C19.24b}
\]

For a joint optimizer and two equal stops, replace `κ` by `2κ`, `F` by its actual conditional joint sum, and use `0≤d_B≤2g_n`. Thus the physical remainder can be combined with a lawful original-domain Bayesian optimization deficit. No ordering between the combined local and joint remainders is implied.

For any `0<r<1`, Markov's inequality therefore gives

\[
\Pr_H\!\left\{\delta_N(\eta_H)+\delta_M(\sigma_H)>
\frac{2\varepsilon+g_n+2/\pi_n}{r}\right\}\le r.
\tag{C19.25}
\]

Thus one can align high-scoring original-domain and shortened-domain states with the **same exact input spectrum** and explicitly paid average deficits. This is stronger than independently choosing two unpaired optimizers. It does not imply every branch is near-optimal. In particular it supplies no marginal near-optimality claim for a joint optimizer.

At an exact optimizer, `−g_n≤B≤0`. For an exact joint optimizer under two equal stops, `−2g_n≤B_J≤0`. These signs will matter in the next section.

One immediate receiver-versus-bath condition is worth keeping explicit. For every legal input-preserving ensemble of an `ε`-near-maximizer, not just the stopped one,

\[
\boxed{\chi_B-\chi_E\ge\frac{\chi_A-\varepsilon}{2},\qquad
\chi_B\ge\frac{\chi_A-\varepsilon}{2},\qquad
\chi_E\le\frac{\chi_A+\varepsilon}{2}.}
\tag{C19.25a}
\]

These follow from `B≤ε` and `χ_B≤χ_A`; the middle lower bound can be replaced by zero when its displayed right side is negative. These are ordinary classical-message Holevo quantities of an **original-domain Bayesian ensemble**. They are distinct from the physical projector flag's bath information.

## C19.5. Joint/local Holevo contrast with all signed conditional information

Let `N_i:A_i→B_i` be finite-dimensional channels with whole environments `E_i`. For every joint input `ρ_{12}` define the correlation contribution

\[
\mathscr J(\rho)=I(A_1:A_2)_\rho
+2I(E_1:E_2)_{(N_1^c\otimes N_2^c)\rho}
-2I(B_1:B_2)_{(N_1\otimes N_2)\rho}.
\tag{C19.26}
\]

Direct entropy expansion gives

\[
t_{N_1\otimes N_2}(\rho)
=t_{N_1}(\rho_1)+t_{N_2}(\rho_2)+\mathscr J(\rho).
\tag{C19.27}
\]

The input and output quantities in (C19.26) are evaluated in their respective compatible experiments. No copy of a quantum input and its channel output is required.

For an arbitrary input-preserving ensemble `τ_{12}=Σ_h p_hη_h^{12}`, and `X=A,B,E`, let

\[
\chi_X=I(H:X_1X_2),\qquad \chi_{X_i}=I(H:X_i),
\]

\[
\Omega_X:=\chi_{X_1}+\chi_{X_2}-\chi_X
=I(H:X_1)-I(H:X_1\mid X_2)
=I(X_1:X_2)-I(X_1:X_2\mid H).
\tag{C19.28}
\]

`Ω_X` is signed. In particular, conditioning may increase the cross-block correlation. No term is discarded because its sign looks favorable.

Let

\[
\mathcal B_J=\sum_h p_ht_{N_1\otimes N_2}(\eta_h)-t_{N_1\otimes N_2}(\tau),
\]

\[
\mathcal B_i^J=\sum_h p_ht_{N_i}(\eta_{h,i})-t_{N_i}(\tau_i).
\]

Then

\[
\boxed{\mathcal B_J=\mathcal B_1^J+\mathcal B_2^J
-\Omega_A-2\Omega_E+2\Omega_B.}
\tag{C19.29}
\]

**Proof.** Write the three Bayesian score credits as in (C19.18); use `χ_X=χ_X1+χ_X2−Ω_X`. Alternatively average (C19.27) and subtract the unconditioned identity. Both routes yield all three signs in (C19.29). \ensuremath{\square}

For the stopped Bayesian ensemble, `χ_A≤γ_{n,m}`. The entire Bayesian cq state is generated by a channel from `A_1A_2`, so

\[
0\le I(H:X_1\mid X_2)\le I(H:X_1X_2)\le\chi_A\le\gamma_{n,m},
\]

\[
\boxed{-\chi_A\le\Omega_X\le\chi_A.}
\tag{C19.30}
\]

For the upper bound, `I(H:X_1X_2)≥max{χ_X1,χ_X2}` gives `Ω_X≤min{χ_X1,χ_X2}≤χ_A`; the lower bound follows from nonnegativity of the individual Holevo informations. These bounds concern the **Bayesian ensemble outputs**. They do not transfer to the physical-output conditional quantity `I(R:H|B_final)`.

There is an exact conditional receiver/bath inequality with lawful local credit. Suppose `τ_12` is globally `ε`-near-optimal and put `δ_2=a(N_2)−t_N2`. Chain-decomposing the joint Holevo credit into block 2 and its conditional block-1 contribution gives

\[
\boxed{\begin{aligned}
&2[I(H:B_1\mid B_2)-I(H:E_1\mid E_2)]-I(H:A_1\mid A_2)\\
&\hspace{12mm}\ge\delta_2(\tau_2)-\mathbb E\delta_2(\eta_{H,2})-\varepsilon
\ge-\chi_{A_2}-\varepsilon.
\end{aligned}}
\tag{C19.30a}
\]

Indeed the left side is `−B_J+B_2^J`, `B_J≤ε`, and `B_2^J≥−χ_A2` by local data processing. For the stopped Bayesian family `χ_A2≤g_n+g_m`, so the conditional inequality incurs no quantum-memory dimension factor. This application concerns the preserving Bayesian ensemble generated from the actual joint near-optimal input. It does not compare arbitrary quantum-ancillary tests or change the center to an external local optimizer. Section C19.12 gives a lawful common-center application to the two different physical `W,J` extensions; its variational inequalities yield no new converse.

Now take the physical equal-length problem and exact optimizers

\[
\tau_J\in\arg\max t_{K_n\otimes K_n},\qquad
\alpha\in\arg\max t_{K_n}.
\]

Use two stopped deletions on `τ_J` and one on `α`; use superscripts `J,L` to distinguish the two experiments. The external local comparator is always the actual `α` or a marginal of a legal Bayesian ensemble, and is explicitly reoptimized through its deficit. Define

\[
\delta_i(\rho_i)=a_n-t_{K_n}(\rho_i)\ge0.
\]

Then

\[
\mathcal B_i^J
=\delta_i((\tau_J)_i)-\mathbb E_J\delta_i(\eta^J_{H,i}),
\quad
\mathcal B_L=-\mathbb E_L\delta_i(\eta^L_H).
\tag{C19.31}
\]

Substitute these relations into (C19.29) and use `C=P−B`:

\[
\boxed{\begin{aligned}
\mathcal C_J-2\mathcal C_L
={}&(\mathcal P_J-2\mathcal P_L)
+\Omega_A+2\Omega_E-2\Omega_B\\
&-\sum_{i=1}^2\left[\delta_i((\tau_J)_i)
-\mathbb E_J\delta_i(\eta^J_{H,i})
+\mathbb E_L\delta_i(\eta^L_H)\right].
\end{aligned}}
\tag{C19.32}
\]

No individual marginal deficit in this formula is assumed small. Their *change* is the legitimate bounded Bayesian credit. Replacing the marginals by local maximizers without these deficits would be unjustified.

If `D_J=b_{n-2}−E_J t(σ_H^J)≥0` and `D_L=a_{n-2}−E_L t(σ_H^L)≥0`, the exact gain-increment equation is

\[
\begin{aligned}
G_n-G_{n-2}
={}&(\mathcal P_J-2\mathcal P_L)
+\Omega_A+2\Omega_E-2\Omega_B\\
&-\sum_{i=1}^2\left[\delta_i((\tau_J)_i)
-\mathbb E_J\delta_i(\eta^J_{H,i})
+\mathbb E_L\delta_i(\eta^L_H)\right]
-D_J+2D_L.
\end{aligned}
\tag{C19.33}
\]

The original exact-maximizer signs give a sharper bound than separately estimating all the CMIs:

\[
\boxed{|\mathcal B_J-2\mathcal B_L|\le2g_n.}
\tag{C19.34}
\]

Indeed `B_J∈[−2g_n,0]` and `B_L∈[−g_n,0]`. Thus the true joint/local comparison differs from the **same-spectrum physical polar leakage contrast** `P_J−2P_L` by an explicit constant, while preserving the output deficits. The latter contrast is a constrained physical intertwining quantity: the states are paired by the actual stopped instrument and by (C19.12), rather than being unrelated arbitrary encodings.

Equation (C19.33) is an exact interface, **not a proved summable upper bound**. A constant per deletion can accumulate linearly through `n/2` deletions; none of C19.20, C19.30, or C19.34 alone supplies a dyadic gain tail.

## C19.6. A further physical input-correlation restriction

The stopped instrument retains extensive quantum correlation; it is not a quantum-memory classicalization. For one stop on `A_n` with other input `Z`, branch A proves by efficient-instrument entropy identities

\[
I(A_n:Z)_\tau-\mathbb E I(A_{n-2}:Z)_{\sigma_H}
=I(Z:H)+I(Z:H\mid R)\in[0,2g_n].
\tag{C19.35}
\]

For the corresponding Bayesian ensemble, input correlation drop is the signed `Ω_A` from (C19.28), with `|Ω_A|≤g_n`. Subtracting gives

\[
\boxed{-g_n\le
\mathbb E I(A_n:Z)_{\eta_H}
-\mathbb E I(A_{n-2}:Z)_{\sigma_H}
\le3g_n.}
\tag{C19.36}
\]

For two stops use `g_n+g_m` instead of `g_n`. Since the full input spectra are equal branch by branch, the averaged sum of marginal entropy changes under the polar transport equals the correlation change in (C19.36). It is therefore also `O(1)`. A potentially extensive physical remainder must occur in the Bob/environment correlations and their optimized local deficits, rather than in an uncontrolled averaged input-entropy cost. The incompatible original and shortened Bob/environment experiments prevent directly applying (C19.35) to those output correlations.

There is a related actual history restriction. If `H_1,H_2` are the two physical terminal histories, then

\[
I(H_1:H_2)\le\min\{g_n,g_m\}.
\tag{C19.37}
\]

For example, before the second stop the second block was untouched by the first; `I(A_m:H_1)≤g_n`. Its local instrument produces `H_2`, so data processing gives `I(H_1:H_2)≤g_n`. Exchange the commuting input instruments to obtain the other bound. This does not bound conditional history information after conditioning on altered quantum outputs.

## C19.7. Why physical and Bayesian branches cannot be silently identified

For a single orthogonal projector `P` on the original input, define `q=Tr τP>0` and

\[
\sigma_P=P\tau P/q,\qquad
\eta_P=\sqrt\tau P\sqrt\tau/q.
\tag{C19.38}
\]

They agree if and only if `[τ,P]=0`. To see the nontrivial direction, equality forces `η_P` to have support in `P`, so

\[
\operatorname{Tr}[(I-P)\sqrt\tau P\sqrt\tau]
=\|(I-P)\sqrt\tau P\|_2^2=0.
\]

Taking the adjoint shows `[√τ,P]=0`, hence `[τ,P]=0`. The converse is immediate.

For the complete singlet, pair projectors are `(I−U_C)/2` and the transpositions generate `S_n`. By Schur-Weyl duality `A_n` carries the irreducible Specht representation of shape `(n/2,n/2)`. Consequently

\[
[\tau,P_C]=0\text{ for every pair }C
\quad\Longrightarrow\quad \tau=I_{A_n}/\dim A_n.
\tag{C19.39}
\]

This obstruction applies to actual optimizers in a uniform parameter region. The inherited finite flat-input estimate is

\[
t_{K_{n,p}}(\omega_n)
\le n[1-2h_4(p)]+6\log_2(n+1),\quad
\omega_n=I_{A_n}/\dim A_n,
\quad h_4(p)=h_2(p)+p\log_2 3.
\tag{C19.40}
\]

For completeness, this estimate follows without an unknown rate. Embed `ω_n` physically and compare it to `β=I/2^n`. Its relative entropy is `u=n−log dim A_n≤2 log(n+1)`, using `dim A_n=binom(n,n/2)/(n/2+1)≥2^n/(n+1)^2`. The true Bob and Pauli-environment output relative entropies to the corresponding outputs of `β` lie in `[0,u]` by data processing. The latter reference environment is diagonal with entropy `n h4(p)`. Entropy expansion therefore gives `t(ω_n)=n[1−2h4(p)]+u−2D_B+2D_E≤n[1−2h4(p)]+3u`, as displayed.

For all even `n≥256` and all `p∈[1/8,1/4)`, `h_4(p)>39/64`, hence

\[
t(\omega_n)<-\frac7{32}n+6\log_2(n+1)<0.
\tag{C19.41}
\]

The last inequality holds at `n=256` because `6 log_2 257<54<56` and thereafter by monotonicity of `log(n+1)/n`. Since a pure input has `t=0`, every actual maximizer has nonflat density. Equation (C19.39) then forces at least one actual pair projector not to commute with it. This rules out **exact** universal physical/Bayesian identification even on exact optimizing inputs in that whole interval. It gives no quantitative lower bound strong enough to rule out a useful weighted approximate identification.

The entropy constant is elementary: `h4` is increasing on this interval and
`h4(1/8)=3/8+(7/8)log2(8/7)+(1/8)log2 3>39/64`, since `ln(8/7)≥1/8`, `ln 2<1`, and `log2 3>1`.

### Exact physical four-spin certificate, valid for an interval of noise values

In the orthonormal four-spin singlet basis consisting of pair-singlet and coupled-triplet states, take

\[
H=\begin{pmatrix}2&i\\-i&2\end{pmatrix},\quad
\tau=H^2/10=\begin{pmatrix}1/2&2i/5\\-2i/5&1/2\end{pmatrix},\quad
P=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
\]

`τ` has positive eigenvalues `9/10,1/10`. The actual physical pair-singlet branch and its Bayesian partner are

\[
\sigma_P=P,\qquad
\eta_P=\frac15\begin{pmatrix}4&2i\\-2i&1\end{pmatrix}.
\tag{C19.42}
\]

Both branches are pure, but the second is not in the fixed physical pair-singlet subspace. This is not merely a difference of coordinates that can be treated as a free noise covariance. Let `λ=1−4p/3`. For a four-qubit density `ρ`, write `w_j(ρ)=Σ_{wt Q=j}(Tr ρQ)^2`. Actual Pauli diagonalization gives

\[
\operatorname{Tr}[\mathcal N_p^{\otimes4}(\rho)^2]
=\frac1{16}\sum_{j=0}^4w_j(\rho)\lambda^{2j}.
\tag{C19.43}
\]

For the physical embeddings of (C19.42), exact algebra gives

\[
(w_0,w_1,w_2,w_3,w_4)(\sigma_P)=(1,0,6,0,9),
\]

\[
(w_0,w_1,w_2,w_3,w_4)(\eta_P)
=\left(1,0,\frac{86}{25},\frac{128}{25},\frac{161}{25}\right).
\]

Therefore

\[
\boxed{\operatorname{Tr}[K_{4,p}(\eta_P)^2]
-\operatorname{Tr}[K_{4,p}(\sigma_P)^2]
=-\frac4{25}\lambda^4(1-\lambda^2)^2<0
\quad(0<p<1/4).}
\tag{C19.44}
\]

Different output purities preclude an output-unitary covariance identifying these inputs for the actual noisy channel. The certificate uses no selected value `p=1/5` and verifies the complete physical singlet embedding and all 256 Pauli coefficients exactly. It is **not** an internally near-optimal gain counterexample: both pure branches have score zero. Its role is to invalidate an unproved free physical intertwining step.

## C19.8. Quantitative elementary skew-information estimate and its scope

For any input `τ` and projector `P`, define Wigner-Yanase skew information

\[
I_{\rm WY}(\tau,P)
=\operatorname{Tr}\tau P-\operatorname{Tr}\sqrt\tau P\sqrt\tau P
=\tfrac12\|[\sqrt\tau,P]\|_2^2.
\tag{C19.45}
\]

The normalized purifications `vec(P√τ)/√q` and `vec(√τP)/√q` of `σ_P,η_P` have overlap

\[
1-I_{\rm WY}(\tau,P)/q.
\]

Thus their half trace distance, and hence that of the marginal input states, is at most

\[
T_P\le\sqrt{1-(1-I_{\rm WY}/q)^2}
\le\sqrt{2I_{\rm WY}/q}.
\tag{C19.46}
\]

For the complementary branch `Q=I−P`, its skew information is the same. Cauchy-Schwarz gives

\[
\boxed{qT_P+(1-q)T_Q\le2\sqrt{I_{\rm WY}(\tau,P)}.}
\tag{C19.47}
\]

For the true `n`-qubit Bob output and the canonical `4^n`-dimensional whole environment, entropy continuity and exact equality of branch input entropies give

\[
\sum_{j=P,Q}q_j\,|t_{K_n}(\sigma_j)-t_{K_n}(\eta_j)|
\le6n\,e+4h_2(e),\quad
e=\sum_jq_jT_j\le\min\{1,2\sqrt{I_{\rm WY}}\}.
\tag{C19.48}
\]

Use the always valid bound `|Sρ−Sσ|≤T log d+h2(T)` for `0≤T≤1`. Jensen's inequality for `h2` proves the displayed averaged estimate with the actual `e`; substituting a larger upper bound for `e` into `h2(e)` requires observing its monotonicity range. This estimate is finite, but is not useful for a rate tail without an additional quantitative small-skew theorem. The constant *signed* comparison in C19.20 does not require such a small-skew theorem.

There is also a useful dimension-free marginal coherence estimate. Put `U=I−2P`. Direct expansion gives

\[
c_U:=\operatorname{Tr}\sqrt\tau U\sqrt\tau U=1-4I_{\rm WY}\in[0,1].
\]

Purifications `vec(√τ)` and `vec(U√τU)` have overlap `c_U`. The Holevo information of their equiprobable pure ensemble is `h2((1−c_U)/2)`. Partial trace cannot increase this information; hence

\[
\boxed{S((\tau+U\tau U)/2)-S(\tau)
\le h_2(2I_{\rm WY}(\tau,P)).}
\tag{C19.49}
\]

The actual full-reference random-SWAP ensemble has purifications related by `U` on the input alone, whose overlap is `Tr τU`, not `c_U`. Therefore (C19.49) controls marginal input coherence and cannot bound `I(R:W|B)` or the stopped physical score cost. Even if `[τ,P]=0`, a full reference can retain nontrivial SWAP-phase information. This is why a small unweighted commutator alone is not a substitute for the weighted physical leakage comparison.

There is an actual-domain finite witness for that last limitation. Take `n=4` and `τ=I_{A4}/2`. Every physical pair skew is zero. Every terminal `A2` input is pure and has score zero, so the stopped score cost is `C(τ)=t_K4(τ)`. The channel is random unitary, hence `S(B)≥S(τ)`, and dephasing the whole Pauli environment gives `S(E)≤4h4(p)`. Consequently `ℓ≤4h4(p)` and

\[
\mathcal C(\tau)\ge1-8h_4(p)>\frac{57}{64}
\qquad(0<p\le1/1024).
\tag{C19.50}
\]

Indeed `h4` is increasing and `h4(1/1024)≤[log2(3·1024)+log2 e]/1024<14/1024`. Also `a_4≤1`, so this input's global deficit is at most `8h4(p)` and tends to zero as `p→0`. This is a finite-`n`, parameter-dependent near-optimality statement, not a fixed-noise asymptotic-rate counterexample. Here every paired physical and Bayesian terminal branch is pure, so `P=0`: the nonzero stopped cost is exactly paid by the Bayesian score credit `B=−C`. Dropping that credit would incorrectly turn zero marginal skew into a vanishing physical cost.

## C19.9. What has and has not been closed

The new finite comparison is a lawful, spectrum-preserving coupling between actual shortened states and original-domain Bayesian inputs. It controls the averaged transport by constants, propagates global near-optimality with explicit deficits, and bounds the complete Bayesian joint/local Holevo correction while retaining its CMI signs. The operator `U_h` is explicit and may be genuinely nonlocal on a joint input. The actual four-spin certificate excludes treating it as a free noise covariance.

The remaining physical issue can be posed on these paired states, together with the external local optimizers: does their **excess true-environment polar leakage transport**, after the signed Bayesian and physical-output deficit credits in (C19.33), admit a summable multiscale bound? Branch B's actual-noise identity `C=κ−F`, `F≥0`, removes a common positive bulk term from the same comparison. It does not yet prove the required joint/local ordering of `F+D`, and no such ordering is inferred here.

Neither a constant per pair deletion nor qualitative dyadic summability supplies an effective modulus for `G_n/n`. An effective tail still requires a proved physical cancellation/contraction or a summable cumulative budget. An analytic tight formula would additionally require a matching explicit achievable expression. These two goals remain distinct and **OPEN**.

## C19.10. Optimizer-centered relative-entropy dictionary; finite rare-branch error

This section is a variational dictionary. The exact identity below reexpresses the optimization deficit on an optimizing support. It is not a standalone global converse, a tensorization theorem, or a proof of degradability.

**Theorem C19.10.** Let `N` be any finite-dimensional channel and let `τ_*` be an exact maximizer of `t_N` over the full declared legal density-operator domain. Suppose that domain contains all states supported on `C=supp τ_*`, as it does for the full singlet input domain. For every density operator `σ` supported on `C`,

\[
\boxed{\delta_N(\sigma)
=2D(N\sigma\Vert N\tau_*)-2D(N^c\sigma\Vert N^c\tau_*)
-D(\sigma\Vert\tau_*)\ge0.}
\tag{C19.51}
\]

In particular Bob's relative-entropy advantage over the **whole** bath is at least half the input relative entropy, with the center fixed at the exact optimizing state.

**Proof.** Work on the positive input support `C` and on the output supports `supp Nτ_*` and `supp N^cτ_*`. Since `σ≤c_σ τ_*` for some finite `c_σ`, positivity of each channel implies output support containment and finiteness of every displayed divergence. All Hermitian trace-zero directions `X` in `C` are feasible with both signs near `τ_*`. Differentiating entropy on the stated supports therefore proves

\[
P_C\left[\log\tau_*+2(N^c)^\dagger\log N^c\tau_*
-2N^\dagger\log N\tau_*\right]P_C=\lambda P_C.
\tag{C19.52}
\]

The scalar derivative terms proportional to `Tr X` vanish. Denote the operator inside the square brackets of (C19.52) by `H_*`. The exact entropy identity

\[
S(\rho)-S(\omega)=-D(\rho\Vert\omega)
-\operatorname{Tr}[(\rho-\omega)\log\omega]
\]

applied to input, Bob, and environment yields

\[
t_N(\sigma)-t_N(\tau_*)
=D_A+2D_E-2D_B
+\operatorname{Tr}[(\sigma-\tau_*)H_*].
\]

The last term vanishes by (C19.52). Since `t_N(τ_*)=a(N)`, this proves (C19.51). Zero eigenvalues outside `C` or the declared output supports cause no differentiation issue. \ensuremath{\square}

A finite near-optimal version shows why rare-branch probabilities and small eigenvalues cannot be discarded. Let `δ_N(τ)≤ε`, let `σ` be supported on `supp τ`, and put

\[
L_\tau(\sigma)=\|\tau^{-1/2}\sigma\tau^{-1/2}\|_\infty,
\quad
X_\tau(\sigma)=\operatorname{Tr}[(\sigma-\tau)\tau^{-1}(\sigma-\tau)].
\]

For every `0<q<min{1,L_τ(σ)^{-1}}`, the residual state

\[
\rho_q=\frac{\tau-q\sigma}{1-q}
\]

is positive and the binary ensemble `{q,σ;1−q,ρ_q}` has exact average `τ`. Then

\[
\boxed{2[D(N\sigma\Vert N\tau)-D(N^c\sigma\Vert N^c\tau)]
\ge D(\sigma\Vert\tau)-\frac\varepsilon q
-\frac{q\,X_\tau(\sigma)}{(1-q)\ln2}.}
\tag{C19.53}
\]

**Proof.** Define `F_τ(ω)=D(ω||τ)+2D(N^cω||N^cτ)−2D(Nω||Nτ)`. This is the **Bayesian-credit orientation**, the negative of the receiver-advantage-minus-input expression in (C19.53); it is unrelated to branch B's nonnegative physical remainder. The input-preserving binary ensemble credit is

\[
qF_\tau(\sigma)+(1-q)F_\tau(\rho_q)\le\varepsilon.
\]

Data processing gives `F_τ(ρ_q)≥−D(ρ_q||τ)`. The elementary quantum chi-square bound is

\[
D(\rho\Vert\tau)\le\frac{\operatorname{Tr}\rho^2\tau^{-1}-1}{\ln2}
=\frac{\operatorname{Tr}[(\rho-\tau)\tau^{-1}(\rho-\tau)]}{\ln2}.
\tag{C19.54}
\]

For a direct proof, use the positive relative modular operator `L_ρ R_{τ^{-1}}` on Hilbert-Schmidt space and the vector `√ρ`. The quadratic form of its logarithm equals `D(ρ||τ)`; applying `log2 x≤(x−1)/ln2` gives (C19.54). Singular `ρ` is handled on its positive support or by a limit. Since `ρ_q−τ=q(τ−σ)/(1−q)`, substitute (C19.54) and rearrange to obtain (C19.53). \ensuremath{\square}

At `ε=0`, sending `q→0` gives the inequality in (C19.51); equality with the deficit uses support stationarity. At finite `ε`, neither `L_τ(σ)` nor `X_τ(σ)` is uniformly controlled by rank or block length alone. They can be very large when the reference has small eigenvalues. For a stopped Bayesian branch, `η_h≤τ/p_h`, so `L_τ(η_h)≤1/p_h`; dividing by a rare `p_h` can destroy an error bound. This is why the aggregate Holevo formulation C19.18 and its weighted deficits are the primary comparison theorem.

## C19.11. Missing amplification and center change, identified by quantum Blackwell theory

The literature gives a precise warning about upgrading (C19.25a) or (C19.51). Buscemi, arXiv:1511.08893v2, Corollary 4, compares channels `N:Q→B`, `M:Q→E`. It characterizes the existence of a single CPTP postprocessing `M=T o N` by **guessing-probability / conditional-min-entropy dominance for every cq ensemble on `S⊗Q`**, with `S` an auxiliary system isomorphic to the target output `E`. This is a complete, ancillary comparison. Ordinary von Neumann Holevo dominance is a different condition. Shmaya's quantum Blackwell theorem and its non-CP obstruction in Section 6 similarly show why decision games with quantum environments matter.

Buscemi's remark after Lemma 2 permits replacing the identity ancilla by an **invertible noisy CPTP endomorphism with full operator range**. Thus the ancillary probe need not be noiseless. In our model `N_p^{⊗k}` is linearly invertible, but its restriction to a singlet is only an injective subspace channel. Its required ancillary span and the guessing-test comparison are not automatically supplied.

Our optimizer conditions have additional restrictions: they use one optimized mean and one optimizing support, rather than all mean states; they do not contain a freely added entangled ancillary system. In the actual joint reduction, the Bayesian polar map can also move the optimizing code to a different, nonlocal support.

The center-change problem can be seen exactly by Donald's identity. For an external comparator `α` with all needed support containments, define

\[
F_\alpha(\omega)=D(\omega\Vert\alpha)
+2D(N^c\omega\Vert N^c\alpha)-2D(N\omega\Vert N\alpha).
\]

For every input-preserving ensemble `τ=Σp_hη_h`,

\[
\boxed{\sum_h p_hF_\alpha(\eta_h)=F_\alpha(\tau)+\mathcal B(\tau).}
\tag{C19.55}
\]

Thus changing the comparison center from `τ` to `α` leaves an explicit possibly extensive term `F_α(τ)`. If `α` is supported on a different code, some divergences can instead be infinite. Neither problem is removed by the constant Holevo credit. In the joint/local task the external local centers `α⊗α` must be actual local optimizing inputs; they cannot be chosen retrospectively to be the correlated joint optimizing state.

This isolates two concrete missing upgrades: controlled comparison in the **conditional quantum-memory directions actually generated by the stop**, and controlled **center/support transport to external local optimizers**, with all real depolarizing weights retained. Full degradability or full quantum Blackwell dominance may be stronger than necessary. A proof on this physically generated family, with a summable cumulative error and the existing deficit credits, would suffice. No theorem cited here automatically supplies that narrower quantitative upgrade.

## C19.12. Common-center physical W/J comparison, and why its variational bound saturates

This final bridge was proposed by root and independently checked here. It corrects an overstrong reading of the earlier mismatch warning: conditional ensemble order **can** be applied to the actual `W` and `J` ensembles, at a common original-domain center with explicitly paid near-optimality cost. That application by itself supplies no new physical converse.

Fix a joint legal input `τ` on `A_n⊗A_m` and a physical pair SWAP `U` on the first block. Write

\[
P=(I-U)/2,\quad Q=(I+U)/2,\quad
\mu=\frac{\tau+U\tau U}{2}=P\tau P+Q\tau Q.
\tag{C19.56}
\]

There are two different preserving ensembles of the **same** legal input `μ`: the fair `W` ensemble `{τ,UτU}`, and the physical projector `J` ensemble `{s,PτP/s;1−s,QτQ/(1−s)}`, where `s=Tr Pτ`. Zero-probability projector branches are omitted. Their classical flags remain different extensions; no simultaneous classical `W,J` state is asserted.

Put `b_{n,m}=a(K_{n,p}⊗K_{m,p})`, `δ_12(ρ)=b_{n,m}−t(ρ)`, and `δ_1(ρ_1)=a_n−t_Kn(ρ_1)`. Let `e=δ_12(τ)≤ε` be the original global deficit and `d=δ_12(μ)`. Actual IID noise is covariant under the physical SWAP, so both `W` branch scores equal `t(τ)`. Its preserving-ensemble credit is therefore

\[
\mathcal B_{12,W}=t(\tau)-t(\mu)
=\chi_A^W+2\chi_E^W-2\chi_B^W=d-e.
\]

Data processing and the binary flag give

\[
\boxed{0\le d\le e+3\chi_A^W\le\varepsilon+3.}
\tag{C19.57}
\]

Thus the same conditional variational inequality used in C19.30a applies to both physical ensembles, with the exact actual deficit `d` of their common center. This is an ordinary entropy/Holevo argument on `A`, `B`, and the whole `E`; it does not require operating on an inaccessible purifier.

For `H=W,J`, define marginal preserving-ensemble credit

\[
\mathcal B_{1,H}=\mathbb E_Ht_{K_n}(\rho_{H,1})-t_{K_n}(\mu_1)
=\delta_1(\mu_1)-\mathbb E_H\delta_1(\rho_{H,1})
\]

and the signed conditional expression

\[
\mathcal Q_H
=2[I(H:B_2\mid B_1)-I(H:E_2\mid E_1)]-I(H:A_2\mid A_1).
\tag{C19.58}
\]

Every term is evaluated in its own compatible `H` extension. The MI chain rules give

\[
\mathcal Q_H=-\mathcal B_{12,H}+\mathcal B_{1,H}
=\mathbb E_H\delta_{12}(\rho_H)-d+\mathcal B_{1,H}.
\tag{C19.59}
\]

The common-center conditional variational lower bound is

\[
\boxed{\mathcal Q_H\ge\mathcal B_{1,H}-d.}
\tag{C19.60}
\]

Its exact slack is the nonnegative average global branch deficit. In particular, if

\[
\Lambda_{12}=t(\tau)-\mathbb E_Jt(\rho_J),
\]

then

\[
\boxed{\begin{aligned}
\mathcal Q_W&=e-d+\mathcal B_{1,W},\\
\mathcal Q_J&=e+\Lambda_{12}-d+\mathcal B_{1,J}.
\end{aligned}}
\tag{C19.61}
\]

Both `W` branches have exact deficit `e`. The `J` mean original-domain deficit is `e+Λ_12∈[0,ε+2]`, by the sharp binary reward bound. At an exact original optimizer `e=0`, (C19.60) is **saturated for W**. For `J`, its slack is exactly the already-known nonnegative average branch deficit `Λ_12`.

For comparison with the marginal reward, define

\[
\Lambda_1=t_{K_n}(\tau_1)-\mathbb E_Jt_{K_n}(\rho_{J,1})
=\mathcal B_{1,W}-\mathcal B_{1,J}.
\]

Subtracting the two **identities**, not two lower bounds, yields

\[
\boxed{\Lambda_{12}-\Lambda_1=\mathcal Q_J-\mathcal Q_W.}
\tag{C19.62}
\]

Here `I(J:A_2|A_1)=0` because the retained physical projector flag is determined by the orthogonal `P,Q` sectors of `A_1`. Thus (C19.62) agrees with branch B's full signed physical five-CMI interface.

The common center supplies a legitimate constant-cost transfer, but it does **not** upper bound the difference of the two `Q` expressions by subtracting their lower bounds. Doing so would be an invalid inference. Inserting the exact slacks in (C19.61) merely recovers `Λ_12≥−e`. A useful new result must control the actual weighted conditional response **beyond this variational identity**, or control its signed accumulation together with external local reoptimization. Common-center legality is now closed; the nontrivial physical inequality and its summable scale budget remain open.



\clearpage

# R19.1　停止删除的精确算子与真实可见的慢模式

本节是独立于熵账目的全块长算子推导。所有信道先作用在完整 singlet 空间 \(A_n=M_{n,0}\)，\(n\ge4\) 为偶数。它刻画的信道保留成功的二粒子 singlet 在原来的 \(n\) 个位置，但抹去整个经典停止记录。因此它不是已经缩短到 \(A_{n-2}\) 的有记录信道，也不是对该有记录信道的免费替换。

## 1　从真实投影到随机换位

令 \(U_{ij}\) 是物理粒子交换在 \(A_n\) 上的限制，
\[
P_{ij}=\frac{I-U_{ij}}2,\qquad Q_{ij}=\frac{I+U_{ij}}2,
\qquad M_n=\binom n2.
\]
自旋算子 \(\mathbf s_i=\boldsymbol\sigma_i/2\) 给出
\[
P_{ij}=\frac14I-\mathbf s_i\cdot\mathbf s_j.
\]
对每个 \(v\in A_n\)，总自旋 \(\sum_i\mathbf s_i\) 消去 \(v\)。故
\[
\sum_{j\ne i}P_{ij}
=\frac{n-1}{4}I-\mathbf s_i\cdot
 \Bigl(\sum_j\mathbf s_j-\mathbf s_i\Bigr)
=\frac{n+2}{4}I.
\tag{R19.1}
\]
求和得到
\[
\sum_{i<j}P_{ij}=\frac{n(n+2)}8I,
\quad \frac1{M_n}\sum_{i<j}U_{ij}
=\frac{n-4}{2(n-1)}I,
\quad \pi_n=\frac{n+2}{4(n-1)}.
\tag{R19.2}
\]
定义随机换位信道
\[
\mathsf T_n(X)=\frac1{M_n}\sum_{i<j}U_{ij}XU_{ij}.
\]
单步成功、失败的非归一化完全正映射分别为
\[
\begin{aligned}
\mathsf S_n^0(X)
&=\frac1{M_n}\sum_{i<j}P_{ij}XP_{ij}
 =\frac{3}{4(n-1)}X+\frac14\mathsf T_n(X),\\
\mathsf F_n^0(X)
&=\frac1{M_n}\sum_{i<j}Q_{ij}XQ_{ij}
 =\frac{2n-5}{4(n-1)}X+\frac14\mathsf T_n(X).
\end{aligned}
\tag{R19.3}
\]
例如展开 \(PXP=(X-UX-XU+UXU)/4\)，再用式（R19.2）即得第一式；第二式同理。它们满足
\[
(\mathsf S_n^0)^*(I)=\pi_n I,\qquad
(\mathsf F_n^0)^*(I)=q_n I,\qquad q_n=1-\pi_n.
\tag{R19.4}
\]
因而 \(\mathsf S_n^0/\pi_n\)、\(\mathsf F_n^0/q_n\) 均为信道。尤其 \(\|\mathsf F_n^0\|_\diamond=q_n<1\)，不依赖输入或参考维数。

## 2　停止过程的 resolvent

先失败 \(k\) 次再成功、最后抹去所有记录，得到
\[
\begin{aligned}
\Phi_n
&=\sum_{k=0}^{\infty}\mathsf S_n^0(\mathsf F_n^0)^k\\
&=\mathsf S_n^0(\mathsf{id}-\mathsf F_n^0)^{-1}\\
&=\bigl[3\mathsf{id}+(n-1)\mathsf T_n\bigr]
 \bigl[(2n+1)\mathsf{id}-(n-1)\mathsf T_n\bigr]^{-1}.
\end{aligned}
\tag{R19.5}
\]
Neumann 级数在 diamond 范数收敛。保留前 \(L\) 项的剩余映射完全正，且伴随作用于 \(I\) 为 \(q_n^LI\)，故剩余 diamond 范数恰为 \(q_n^L\)。因此完整和为保迹完全正映射。

式（R19.3）还表明 
\(\mathsf S_n^0\)、\(\mathsf F_n^0\) 是恒等信道和随机换位信道的非负组合。因而 
\(\Phi_n\) 是物理置换的随机酉混合；这只是抹记录后信道的表示，不允许把所有分支参考系统或停止记录丢出熵比较。

## 3　完整 singlet 上显式的慢模式

令
\[
X_n=P_{12}-\pi_n I.
\]
投影 \(P_{12}\) 的秩为 \(d_{n-2}=\dim A_{n-2}\)，而
\[
d_n=\frac1{n/2+1}\binom n{n/2},\qquad
\frac{d_{n-2}}{d_n}=\pi_n\in(0,1).
\]
故 \(X_n\ne0\)、\(\operatorname{Tr}X_n=0\)。对 \(P_{12}\) 的共轭中，只有恰与 \(\{1,2\}\) 相交一个位置的 \(2(n-2)\) 个换位改变它。因此
\[
\mathsf T_n(P_{12})
=\left(1-\frac{2(n-2)}{M_n}\right)P_{12}
+\frac1{M_n}\sum_{j=3}^n(P_{1j}+P_{2j}).
\]
由式（R19.1），后一个求和为 \((n+2)I/2-2P_{12}\)。代回得
\[
\mathsf T_n(P_{12})
=\left(1-\frac4n\right)P_{12}
+\frac{n+2}{n(n-1)}I,
\quad
\mathsf T_n(X_n)=\left(1-\frac4n\right)X_n.
\tag{R19.6}
\]
把此特征值代入 resolvent，得到
\[
\Phi_n(X_n)=r_nX_n,\qquad
r_n=\frac{n^2-2n+4}{n^2+6n-4}
=1-\frac{8(n-1)}{n^2+6n-4}.
\tag{R19.7}
\]
这给出一个显式慢模式，不需要假定已经求出整个伴随表示的谱隙。

## 4　模式不会被真实退极化噪声消去

固定任意 \(0<p<1/4\)，令 \(\lambda_p=1-4p/3>0\)。物理单 qubit 信道的伴随把每个 Pauli 算子乘以 \(\lambda_p\)。若 \(\widetilde P_{12}\) 为 Bob 物理输出上二粒子 singlet 投影，则
\[
K_{n,p}^*(\widetilde P_{12})
=\lambda_p^2P_{12}+\frac{1-\lambda_p^2}{4}I.
\tag{R19.8}
\]
于是
\[
\operatorname{Tr}\bigl[\widetilde P_{12}K_{n,p}(X_n)\bigr]
=\lambda_p^2\operatorname{Tr}(P_{12}X_n)
=\lambda_p^2d_n\pi_n(1-\pi_n)>0.
\tag{R19.9}
\]
特别地 \(K_{n,p}(X_n)\ne0\)。对 \(0<\varepsilon<1\)，定义合法全秩输入
\[
\tau_\pm=\frac1{d_n}(I\pm\varepsilon X_n).
\]
因为 \(X_n\) 的特征值为 \(1-\pi_n\) 和 \(-\pi_n\)，两输入严格正且归一化。由 \(\Phi_n(I)=I\)，有严格比值
\[
\frac{\|K_{n,p}\Phi_n(\tau_+-\tau_-)\|_1}
{\|K_{n,p}(\tau_+-\tau_-)\|_1}=r_n\longrightarrow1.
\tag{R19.10}
\]
而且它的实际输出振幅不随块长消失。由于输出差为迹零 Hermitian 算子，任意投影 \(\Pi\) 满足 \(\|Y\|_1\ge2|\operatorname{Tr}\Pi Y|\)。取 \(\Pi=\widetilde P_{12}\)，式（R19.9）给出
\[
\|K_{n,p}(\tau_+-\tau_-)\|_1
\ge4\varepsilon\lambda_p^2\pi_n(1-\pi_n)
\ge\frac34\varepsilon\lambda_p^2
>\frac{\varepsilon}{3}.
\tag{R19.11}
\]
最后一式使用 \(0<p<1/4\)，而 \(n\ge4\) 时 \(1/4<\pi_n\le1/2\)。因此这是一个有限可见度的物理慢模式。

因此不存在与 \(n\) 无关的 \(c<1\)，使这个真实域上的停止映射对所有输入的真实噪声输出迹距离都收缩至少 \(c\)。重复 \(k\) 次的比值为 \(r_n^k\)；固定幅度的衰减需要 \(k=\Omega(n)\)。

**范围。** 上述输入没有被证明在固定正噪声下近最优。因此（R19.10）只排除不区分输入、只靠此停止映射统一混合的证明，不否定带近最优性和局部信用的联合增益界，也不否定最终 tight rate。式（R19.11）排除了信号随块长消失的疑虑；迹距离比例是精确等式。


\clearpage

# Round19 independent audit: stopped deletion, signed credits and quantum records

Date: 2026-10-21. Ownership: D (`audit/`). These are independent derivations of the common A/root mechanism and two additional information statements. All logarithms are base 2. No statement here closes the effective physical joint-gain tail or the final tight rate.

## D19.0. Definitions and scope

Let `n>=4` be even and let `m>=2` be even when a second block is present. The channel is the **actual** physical channel

\[
\mathcal N_p=(1-p)\operatorname{id}
 +\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\quad 0<p<\tfrac14.
\]

Here `p` is the total nonidentity Pauli probability. All assertions below hold pointwise throughout this interval, hence uniformly on any declared compact subinterval wherever the displayed constant is independent of `p`. No distinguished noise value is used.

Write `A_n=M_{n,0}` for the complete physical singlet and `K_n` for the restriction of `N_p^{tensor n}` to its physical embedding. For a pure full-reference input `|psi>_{RA}` and its actual whole Stinespring output `RBE`, set

\[
S=S(R),\qquad \ell=I(R:E),\qquad
t=S-2\ell=2I(R:B)-3S(R).
\tag{D0.1}
\]

For joint inputs `A=A_n tensor A_m`, all occurrences of `B,E` mean both blocks. The input reference `R` always purifies the **whole** current input, including correlations between blocks. No marginal nearoptimality is assumed. Define

\[
a_n=\max_{\tau\in\mathcal D(A_n)}t_{K_n}(\tau),\quad
b_{n,m}=\max_{\tau\in\mathcal D(A_n\otimes A_m)}t_{K_n\otimes K_m}(\tau).
\]

Every pure input has `t=0`; in particular these maxima are nonnegative. The generic fixed-reference expression is

\[
J_R(R:B)=2I(R:B)-3S(R).
\tag{D0.2}
\]

When a classical label `X` has pure conditional full-reference inputs, the chain rule gives the exact identities

\[
J_R(R:BX)=\sum_xp_xt(\tau_x)-I(R:X),
\tag{D0.3}
\]
\[
J_R(R:B)=\sum_xp_xt(\tau_x)-I(R:X)-2I(R:X\mid B).
\tag{D0.4}
\]

Indeed `I(R:BX)=I(R:X)+sum p_x I(R:B)_x` and `S(R)=sum p_xS(R)_x+I(R:X)`. Substitution yields (D0.3); discarding `X` yields (D0.4). Thus reference changes have already been paid by the two negative terms.

## D19.1. The stopped comparison instrument is completely positive and trace preserving

For a physical pair `C={i,j}`, let

\[
U_C=\operatorname{Swap}_{ij},\qquad
P_C=(I-U_C)/2,\qquad Q_C=(I+U_C)/2,
\qquad M=\binom n2.
\]

Both projections preserve `A_n`, because permutations commute with collective spin. With `s_i=sigma_i/2`,

\[
P_{ij}=\tfrac14I-\boldsymbol s_i\cdot\boldsymbol s_j,
\quad
\sum_{i<j}\boldsymbol s_i\cdot\boldsymbol s_j
=\tfrac12\left(\boldsymbol J^2-\tfrac{3n}{4}I\right).
\]

Restricting to total spin zero therefore gives

\[
\boxed{\sum_C P_C=c_nI,\qquad
c_n=\frac{n(n+2)}8,\qquad
\pi=\frac{c_n}{M}=\frac{n+2}{4(n-1)}.}
\tag{D1.1}
\]

Hence `1/4<pi<=1/2` for `n>=4`, with `q=1-pi<3/4`. The case `n=2` has `pi=1` and immediate deletion to the one-dimensional empty singlet.

On the range of `P_C`, the pair is the fixed pure singlet and the remaining spins are in `A_{n-2}`. There is consequently an isometry `W_C` removing this pure pair, with `W_C^dagger W_C=P_C`. Conditional on the triplet outcome, the state `Q_C|psi>` is already a legal input in `A_n`. The spin-1 irrep of two physical qubits has multiplicity one, so removing and canonically completing its spin-1 partner returns exactly this triplet-projected input; there is no additional ensemble or convexity relaxation.

One trial, including its uniform classical setting, has Kraus operators

\[
K_{C,0}=M^{-1/2}W_CP_C:A_n\to A_{n-2},\quad
K_{C,1}=M^{-1/2}Q_C:A_n\to A_n.
\tag{D1.2}
\]

The success and failure effects are exactly

\[
\sum_CK_{C,0}^\dagger K_{C,0}=\pi I,\qquad
\sum_CK_{C,1}^\dagger K_{C,1}=qI.
\tag{D1.3}
\]

Repeat with a fresh independent uniform pair after each failure, stopping at the first success. For a history `h=(C_1,...,C_t)` of `t-1` failures followed by success, its terminal Kraus operator is

\[
L_h=M^{-t/2}W_{C_t}P_{C_t}Q_{C_{t-1}}\cdots Q_{C_1}.
\tag{D1.4}
\]

Inducting with (D1.3),

\[
\sum_{|h|=t}L_h^\dagger L_h=\pi q^{t-1}I,
\quad
\sum_hL_h^\dagger L_h=\sum_{t\ge1}\pi q^{t-1}I=I.
\tag{D1.5}
\]

This proves a countable CP instrument with trace-preserving total map. For an arbitrary reference entangled with the input,

\[
\boxed{\Pr(T=t)=\pi q^{t-1},\quad
\Pr(T>k)=q^k,\quad ET=1/\pi\le4.}
\tag{D1.6}
\]

The coarse POVM effect for `T=t` is scalar. Therefore `T` is independent of every untouched external quantum system, including `R`. The **detailed setting record conditional on the outcomes** need not be independent of `R`. These are input comparisons with repeated evaluations of actual channels; they are not a free repeated measurement protocol on the original Bob output.

## D19.2. Independent proof of the stronger binary-swap ledger

Fix one current pure full-reference input and one physical pair. Retain **all** Bob outputs, including this pair, in this argument. Let

\[
\mathcal D_C(\rho)=P_C\rho P_C+Q_C\rho Q_C
=\tfrac12(\rho+U_C\rho U_C).
\tag{D2.1}
\]

There are two different extensions of the same unflagged `RB` output obtained by applying the actual channel after `D_C`.

* In the **random-unitary extension**, `W` is an independent fair bit choosing `I` or `U_C`. The physical tensor channel is permutation covariant:
  `N_p^{tensor n} Ad_UC=Ad_UC N_p^{tensor n}`. Thus each conditioned branch has the original score `t`, and `I(R:W)=0`. The chain rule gives
  \[
  J_R(R:B)_{\rm common}=t-2I(R:W\mid B)_{\rm random}.
  \tag{D2.2}
  \]

* In the **projective extension**, `J` records `P_C` or `Q_C`. Each conditioned branch is pure on the full reference and a legal full input. Equation (D0.4) gives
  \[
  J_R(R:B)_{\rm common}
  =\sum_jp_jt(\tau_j)-I(R:J)_{\rm project}
  -2I(R:J\mid B)_{\rm project}.
  \tag{D2.3}
  \]

Equating (D2.2) and (D2.3) yields

\[
\boxed{t(\tau)=\sum_jp_jt(\tau_j)+\Lambda_C(\tau),}
\tag{D2.4}
\]
\[
\boxed{\Lambda_C
=2I(R:W\mid B)_{\rm random}
-I(R:J)_{\rm project}
-2I(R:J\mid B)_{\rm project}.}
\tag{D2.5}
\]

The first CMI and the last two information quantities belong to distinct compatible extensions of the same unflagged `RB`; no simultaneous global `RBWJ` state is asserted. Since `W,J` are binary classical registers, every displayed MI/CMI is between 0 and 1, so

\[
\boxed{-3\le\Lambda_C\le2.}
\tag{D2.6}
\]

On the singlet-success branch the pair input is pure and independent of the remaining input and `R`. Its actual noisy Bob output and its whole actual environment are independent factors. Removing them changes neither `I(R:B)` nor `I(R:E)` nor `S(R)`. Hence the success score in (D2.4) is exactly the legal `A_{n-2}` score, with no output-discarding loss. This supersedes the looser `[-11,8]` ledger in the initial target document.

## D19.3. Optional stopping, explicit signed tails and sharper length constants

Let `tau_h` be the normalized pure full-reference input after history `h`. Average (D2.4) over the fresh uniform pair at each active history. By induction the finite instrument tree satisfies

\[
t(\tau)=E\,t(\tau_{T\wedge k})
+E\sum_{r=1}^{T\wedge k}\Lambda_r.
\tag{D3.1}
\]

Here `Lambda_r` is the current pair ledger before drawing its outcome, hence is known after the fresh setting and before that binary outcome. This does not require a quantum entropy-production martingale. The classical instrument-tree process in (D3.1) is a martingale by its conditional mean identity.

For fixed finite input dimension `d`, `0<=I(R:B)<=2S(R)<=2log d` implies

\[
-3\log d\le t(\tau_h)\le\log d.
\tag{D3.2}
\]

Moreover `|Lambda_r|<=3` and `ET<=4`. The stopped variables are dominated by the integrable variable `3log d+3T`, so (D3.1) converges by dominated convergence. Thus

\[
\boxed{t(\tau)=E\,t(\tau_{\rm out})+\mathcal C(\tau),\quad
\mathcal C(\tau)=E\sum_{r=1}^{T}\Lambda_r,\quad
-3/\pi\le\mathcal C\le2/\pi.}
\tag{D3.3}
\]

If `C^{<=k}` is the sum through `T wedge k`, then

\[
\boxed{|\mathcal C-\mathcal C^{\le k}|
\le3\sum_{r>k}\Pr(T\ge r)=\frac{3q^k}{\pi}\le12q^k.}
\tag{D3.4}
\]

The unresolved score contribution in (D3.1) is at most `4(log d)q^k` in absolute value. All these errors are effective at fixed length and contain no unknown leakage or capacity modulus.

For a maximizing local input, `E t_out<=a_{n-2}`. Conversely one can append a fixed physical pair singlet to any `A_{n-2}` input, preserving its score, so `a_n>=a_{n-2}`. Consequently

\[
\boxed{0\le a_n-a_{n-2}\le\frac2{\pi_n}
=\frac{8(n-1)}{n+2}\le8.}
\tag{D3.5}
\]

Deleting from both blocks, sequentially and always using the full current reference, gives

\[
0\le b_{n,m}-b_{n-2,m-2}
\le\frac2{\pi_n}+\frac2{\pi_m}.
\tag{D3.6}
\]

In particular `0<=b_n-b_{n-2}<=4/pi_n<=16`. These improve the inherited `32,64` constants but do not control the signed difference between the joint cost and two independently reoptimized local costs.

## D19.4. Nearmax propagation is weighted, not branchwise

Suppose `t(tau)>=a_n-epsilon`, with `epsilon>=0`; write the actual deficit `epsilon_0=a_n-t(tau)<=epsilon`. From (D3.3),

\[
D_{\rm out}:=a_{n-2}-E t_{\rm out}
=\mathcal C+\epsilon_0-(a_n-a_{n-2}).
\tag{D4.1}
\]

Therefore

\[
\boxed{0\le D_{\rm out}\le\epsilon+2/\pi_n\le\epsilon+8.}
\tag{D4.2}
\]

For each terminal history let `d_h=a_{n-2}-t(tau_h)>=0`. Markov's inequality gives the valid rare-branch statement

\[
\Pr(d_h>L)\le\frac{\epsilon+2/\pi_n}{L},\qquad L>0.
\tag{D4.3}
\]

There is no conclusion that every terminal history is nearmaximal. Joint two-block deletion has the identical average statement with `epsilon+2/pi_n+2/pi_m`. Starting with `o(n)` score deficit and deleting a single pair from each block preserves `o(n)` average deficit, without yielding an effective rate for that `o(n)`.

## D19.5. A useful positive closure: bounded quantum information in the complete transcript

Let `H=(C_1,J_1,...,C_T,J_T)` be the detailed stopped transcript. Let `Y,Z` be arbitrary compatible finite-dimensional external quantum systems that are untouched throughout the input comparison. At each active history `h`, the fresh setting `C` is independent of the conditional state of `YZ`. Thus

\[
I(Y:CJ\mid Z,h)=I(Y:J\mid ZC,h)
\le H(J\mid C,h)\le h_2(\pi_n).
\tag{D5.1}
\]

The first inequality uses nonnegativity of the entropy of a classical register conditioned on quantum systems. The last inequality is concavity of binary entropy, since the outcome probability averaged over the fresh setting is always `pi_n`, even for the conditional quantum input at history `h`.

Pad the record after stopping with deterministic dummy symbols. Applying the quantum CMI chain rule to a finite prefix, averaging over past classical histories, and using `Pr(T>=r)=q^{r-1}` gives

\[
I(Y:H_{\le k}\mid Z)
\le h_2(\pi_n)\sum_{r=1}^{k}q^{r-1}
\le\frac{h_2(\pi_n)}{\pi_n}.
\tag{D5.2}
\]

The complete record has finite Shannon entropy, as shown below; the finite-prefix CMIs converge monotonically to the complete-record CMI. Hence

\[
\boxed{I(Y:H\mid Z)\le\frac{h_2(\pi_n)}{\pi_n}
=H(\operatorname{Geom}(\pi_n))\le4.}
\tag{D5.3}
\]

One may replace 4 by `4h_2(1/4)<3.246`, since `(h_2(x)/x)'=log_2(1-x)/x^2<0` and `pi_n>=1/4`. Keeping 4 is convenient. In contrast the whole classical record entropy can grow:

\[
H(H)=H(T)+H(H\mid T)
\le\frac{h_2(\pi_n)}{\pi_n}+\frac{\log_2 M}{\pi_n}
\le4+4\log_2 M.
\tag{D5.4}
\]

For given `T`, all binary outcomes are fixed by first-success stopping and there are at most `M^T` setting sequences. Equations (D5.3) and (D5.4) distinguish the information carried about an untouched quantum system from the record's raw Shannon entropy.

**Essential restriction.** In (D5.3), `Z` must be untouched external memory. The final noisy Bob system is generated from history-dependent input states. It cannot be substituted for `Z`. In particular this proof supplies no bound of 4 on `I(R:H|B_terminal)`. Conditional information may be unlocked by the output. D19.7 gives an actual-model example of the underlying invalid inference, with its scope stated explicitly.

## D19.6. Full-purifier entropy and whole-environment leakage close at constant cost

Since every terminal Kraus operator is single and the initial reference purifies the complete input, each conditional `R A_{n-2}` state is pure. Ignoring the terminal record leaves the reference marginal unchanged. Therefore

\[
\boxed{E S(\tau_{\rm out})=S(\tau)-I(R:H).}
\tag{D6.1}
\]

This is an elementary equality: the cq mutual information is `S(R)-sum_h p_h S(R_h)`, and conditional purity identifies `S(R_h)=S(tau_h)`. Combining (D0.1), (D3.3), and (D6.1) gives the exact leakage relation

\[
S-2\ell_{\rm in}
=S-I(R:H)-2E\ell_{\rm out}+\mathcal C,
\]
\[
\boxed{E\ell_{\rm out}
=\ell_{\rm in}+\frac{\mathcal C-I(R:H)}2
\le\ell_{\rm in}+\frac1{\pi_n}\le\ell_{\rm in}+4.}
\tag{D6.2}
\]

All leakages here use the **true whole environment of the actual shortened physical channel**. Removing a pure input pair preserves leakage because its Stinespring output is a reference-independent tensor factor, as proved after (D2.6). No environment coordinate is discarded or replaced by a classical count. For deleting one pair from both blocks, the joint version is

\[
E\ell_{\rm out}\le\ell_{\rm in}+1/\pi_n+1/\pi_m\le\ell_{\rm in}+8.
\tag{D6.3}
\]

These positive relations preserve `o(n)` whole-environment leakage under a fixed number of reductions. After a linear number of separate reductions the displayed cost may be `O(n)`; the relations therefore do not prove the missing summable multiscale physical gain budget.

## D19.7. Actual full-rank quantum counterexample to an invalid conditioning inference

This example addresses only the claim

`W independent of R => I(R:W|actual Bob output)=0`.

It is **not** a counterexample to the particular stopped instrument, an existence-of-instrument theorem, a nearmaximality theorem, or the positive bound with untouched conditioning memory in D19.5.

Use `n=4`, for which the complete singlet has dimension `d=2`. A physical pair swap `U` acts on this singlet with eigenvalues `+1,-1`, hence `Tr U=0`. This follows from the singlet-pair branch dimension `dim A_2=1` and the total dimension 2, and is checked directly in the exact certificate. Let `tau=I_{A_4}/2` and let `|Phi>` be its full maximally entangled reference purification. Choose an independent fair bit `W`, apply `U^W`, then the actual channel `K_4`.

Put

\[
\rho_w=(\operatorname{id}_R\otimes K_4\operatorname{Ad}_{U^w})
(|\Phi\rangle\langle\Phi|).
\]

The two input purifications are orthogonal because

\[
\langle\Phi|(I\otimes U)|\Phi\rangle=\operatorname{Tr}U/2=0.
\tag{D7.1}
\]

The reference and Bob marginals are each independent of `W`: the input marginal is invariant and the channel is fixed. Consequently

\[
I(R:W)=I(B:W)=0,\quad
I(R:W\mid B)=I(RB:W)
=\chi(\{1/2,\rho_0;1/2,\rho_1\}).
\tag{D7.2}
\]

For completeness there is a quantitative positive lower bound on the whole target noise interval. Define `lambda=1-4p/3`, so `2/3<lambda<1`. In the Hilbert-Schmidt orthonormal physical Pauli basis, the tensor channel acts on Pauli weight `w` by `lambda^w`; on four qubits every eigenvalue is at least `lambda^4`. The same is true after adjoining the identity channel on `R`. Since the difference of the two orthogonal input projectors has HS norm `sqrt 2`,

\[
\|\rho_0-\rho_1\|_1\ge\|\rho_0-\rho_1\|_2
\ge\sqrt2\lambda^4.
\tag{D7.3}
\]

Quantum Pinsker in bits says `D(rho||sigma)>=||rho-sigma||_1^2/(2 ln2)`. One direct proof measures the positive part of `rho-sigma`, uses relative entropy data processing, and applies the binary classical inequality `D((a,1-a)||(b,1-b))>=2(a-b)^2/ln2`; the latter follows from its second derivative `1/[a(1-a)ln2]>=4/ln2` and its zero value and derivative at `a=b`. With `bar rho=(rho_0+rho_1)/2`, the two distances to the mean equal half the branch distance. Thus

\[
\boxed{I(R:W\mid B)
\ge\frac{\|\rho_0-\rho_1\|_1^2}{8\ln2}
\ge\frac{\lambda^8}{4\ln2}>0.}
\tag{D7.4}
\]

This is an actual-channel, complete-singlet, full-rank input example for **all** `0<p<1/4`. Its rank is 2 because this is the entire four-spin input. No nearmaximality is asserted. It provides the appropriate correction: use the untouched-memory hypothesis of D19.5, and retain the conditional record term explicitly whenever Bob is generated from the record-dependent input.

## D19.8. What has and has not been established

The stopped CP instrument, full-reference binary ledger and constant-cost reduction pass independent audit. The entropy and actual-environment formulas (D6.1)-(D6.3) are positive closure statements, beyond the scalar score accounting. The complete record has bounded information about untouched external quantum memory despite having `O(log n)` raw entropy.

No derivation above compares the **joint** stopped signed cost with the cost under lawful **externally reoptimized local** inputs. In particular no inequality of the form `G_{2n}<=theta G_n+sublinear error` with `theta<2`, no summable buffered physical remainder, no explicit physical gain tail and no analytical tight-rate formula follows from these results. The missing physical compensation cannot be replaced by transcript independence, omission of reference credits, pointwise nearmaximality of rare branches, or an unsupported one-letter relative entropy chain rule.

## Reproduction and certificate interpretation

Run `python research_round19/audit/verify_stopped_instrument.py`. It uses only exact integers and `Fraction` and explicit conditions that remain active under Python optimization. It independently builds full physical singlet bases at `n=2,4,6,8` from noncrossing valence bonds, checks dimension, total-spin annihilation, pair actions, scalar effects, singlet removal and coarse stopping effects through six rounds. The six-round effects are computed by the exact adjoint failure channel, which sums all histories without individually listing exponentially many paths. It also computes exact output HS differences in the actual four-spin cipher at three ordinary rational noise parameters and verifies (D7.3). It does not compute or optimize entropy or capacity. The all-length proofs are the analytic arguments above, not extrapolations from the finite checks.

## D19.9. An internally nearmax-certified adversarial construction

This lemma pays the global nearmaximality gap by a proved finite upper bound. It does not replace that requirement by a large numerical score.

Let `n,k` be even, `2<=k<=n-2`, and put `d_k=dim A_k`. Choose an exact maximizer `rho_core` for `b_{n-k,n-k}`; it exists by finite-dimensional compactness and continuity. In each physical input block append a `k`-spin singlet gadget, jointly in the pure maximally entangled state

\[
|\Phi_{d_k}\rangle_{G_1G_2}
=d_k^{-1/2}\sum_{a=1}^{d_k}|a\rangle|a\rangle.
\]

The product `rho=rho_core tensor Phi` is a legal physical input in `A_n tensor A_n`: each block is a product of a core singlet and a gadget singlet. The gadget is globally pure and has trivial reference, so its score is exactly zero under any channel. Additivity of entropies on the core/gadget product gives

\[
t(\rho)=b_{n-k,n-k}.
\tag{D9.1}
\]

Iterating the **proved** joint increment bound over `k/2` reductions, not invoking unknown capacity convergence,

\[
\boxed{0\le b_{n,n}-t(\rho)
=b_{n,n}-b_{n-k,n-k}\le8k.}
\tag{D9.2}
\]

Input mutual information is additive on products and nonnegative on the core:

\[
\boxed{I(A_n^{(1)}:A_n^{(2)})_\rho
=I(A_{n-k}^{(1)}:A_{n-k}^{(2)})_{\rho_{\rm core}}
+2\log_2d_k\ge2\log_2d_k.}
\tag{D9.3}
\]

For a faithful version take `0<delta<=1/2` and

\[
\widetilde\rho=(1-\delta)\rho+\delta\frac{I_{A_n\otimes A_n}}{d_n^2}.
\tag{D9.4}
\]

Its trace distance from `rho` is at most `delta`. Audenaert's Theorem 1 (<https://arxiv.org/pdf/quant-ph/0610146>) gives `|Delta S|<=delta log_2 D+h_2(delta)` in this range for states of dimension `D`. The total actual physical channel has Bob dimension `2^{2n}` and canonical environment dimension `4^{2n}`. Since `t=2S(B)-2S(E)-S(A)`, contractivity and the input dimension `d_n^2<=2^{2n}` give

\[
|t(\widetilde\rho)-t(\rho)|
\le 2(2n\delta+h_2(\delta))
+2(4n\delta+h_2(\delta))
+2n\delta+h_2(\delta)
=14n\delta+5h_2(\delta).
\tag{D9.5}
\]

The three input entropies in mutual information similarly give

\[
|I(A_n^{(1)}:A_n^{(2)})_{\widetilde\rho}
-I(A_n^{(1)}:A_n^{(2)})_{\rho}|
\le4n\delta+3h_2(\delta).
\tag{D9.6}
\]

Thus there are full-rank actual inputs with the certified bounds

\[
\boxed{b_n-t(\widetilde\rho)
\le8k+14n\delta+5h_2(\delta),}
\tag{D9.7}
\]
\[
\boxed{I(A_n^{(1)}:A_n^{(2)})_{\widetilde\rho}
\ge2\log_2d_k-4n\delta-3h_2(\delta).}
\tag{D9.8}
\]

To make the asymptotic scope explicit, choose even `k` of order `sqrt n` and `delta=2^{-n}`. The dimension formula

\[
d_k=\frac1{k/2+1}\binom{k}{k/2}
\ge\frac{2^k}{(k+1)(k/2+1)}
\]

follows because the largest binomial coefficient is at least the average `2^k/(k+1)`. Consequently the normalized score deficit is `o(1)`, while input block mutual information is `Omega(sqrt n)` and exceeds every constant multiple of `log n` eventually.

**Conclusion and limit.** A claim that *every* `o(n)`-nearmaximal input has `O(log n)` unscaled internal correlations is false, including on faithful actual inputs. This does not disprove that nearmaximal inputs have `o(n)` normalized correlations, nor does it refute a gain recurrence, a nearmax-specific extensive-correlation theorem, or the tight rate. It says that any proposed normal form must explicitly pay its allowed score-deficit scale and retain arbitrary sublinear gadgets.

## D19.10. Independent audit of constant input-correlation loss

For a pure input `R A_n Z`, leave the other input block `Z` untouched during deletion. Conditional purity and the entropy identities yield

\[
\begin{aligned}
I(A_n:Z)_{\rm in}-E_HI(A_{n-2}:Z)_{H}
&=I(RZ:H)+I(Z:H)-I(R:H)\\
&=I(Z:H)+I(Z:H\mid R).
\end{aligned}
\tag{D10.1}
\]

Both `R` and `Z` are untouched, so (D5.3) applies separately to the last two terms. Therefore

\[
\boxed{0\le I(A_n:Z)_{\rm in}-E_HI(A_{n-2}:Z)_{H}
\le2h_2(\pi_n)/\pi_n<6.492.}
\tag{D10.2}
\]

This independently verifies the root/A refinement. It concerns **input** correlations, before applying the respective physical channels, and keeps the complete conditional ensemble. A fixed number of stopped deletions cannot by itself erase an extensive amount of input quantum memory. The statement has no incompatible output-conditioning assumption.

## D19.11. An explicit true-bath information certificate of order p

This provides an independent finite-outcome lower bound beneath B's exact true-pair-bath Holevo envelope. It uses actual environment coherences, rather than replacing the bath by its diagonal Pauli probabilities.

For a fixed pair let `s=Tr(P_C tau)`. Complete singlet invariance implies its marginal is exactly `sP+(1-s)Q/3`, with the two projective branches having pair inputs `rho_0=P` and `rho_1=Q/3`. In the canonical true complement, bath basis labels are two Pauli errors with probabilities `w_I=1-p`, `w_a=p/3`. The environmental block on `|aI>,|Ia>`, for each `a=x,y,z`, is

\[
E_j\big|_{\{aI,Ia\}}
=w\begin{pmatrix}1&c_j\\c_j&1\end{pmatrix},
\quad w=\frac{p(1-p)}3,\quad c_0=-1,\quad c_1=\frac13.
\tag{D11.1}
\]

This follows directly from the Kraus Gram formula `E_{P,Q}=sqrt(w_Pw_Q)Tr(Q^dagger P rho_j)` and the two Werner correlations `Tr(sigma_a tensor sigma_a rho_0)=-1`, `Tr(sigma_a tensor sigma_a rho_1)=1/3`.

Measure the bath's exactly-one-nonidentity-error sector, and within it the symmetric/antisymmetric vectors `(|aI> plus/minus |Ia>)/sqrt2`, ignoring the axis label. Its total probability

\[
q_1=6w=2p(1-p)
\]

is independent of `J`. Conditioned on that sector, the antisymmetric probability is 1 for `J=0` and `1/3` for `J=1`; the symmetric probabilities are 0 and `2/3`. The outside-sector outcome has probability `1-q_1`, independent of `J`. Therefore the mutual information in this three-outcome classical measurement is exactly

\[
q_1\,\eta(s),\quad
\eta(s)=h_2\!\left(\frac{2(1-s)}3\right)
-(1-s)h_2(1/3).
\tag{D11.2}
\]

Data processing on the actual bath proves

\[
\boxed{\chi_p(s):=I(J:E_{\rm pair})
\ge2p(1-p)\eta(s).}
\tag{D11.3}
\]

For `0<s<1`, the two conditional measurement laws differ and both priors are positive, so `eta(s)>0` by strict positivity of classical relative entropy. Thus this is explicitly order `p` for fixed nontrivial prior, whereas generic double replacement has weight `(4p/3)^2`. It can be combined with, or lie below, the exact 16-dimensional bath spectrum; it is not asserted to equal that quantum Holevo quantity.

Combined with the separately audited coherent-flag bound `I(W:RB)<=h_2(s)-chi_p(s)`, it yields a valid actual-weighted signed upper bound

\[
\Lambda_C\le2[h_2(s)-2p(1-p)\eta(s)]
-2I(W:B)-I(R:J)-2I(R:J\mid B).
\tag{D11.4}
\]

This strengthens a scalar local cost envelope, while retaining all negative credits and the full physical reference. It supplies no comparison with externally reoptimized local maxima, so it does not close the missing joint-local bridge.

## D19.12. Independent audit of the optimizer-support relative-entropy condition

This is the stronger C-branch condition, independently checked here. It holds for any finite-dimensional channel `N`, with its whole complement `N^c`. Let `tau_*` be an **exact** maximizer of `t_N`, and let `C=supp tau_*`. All inverses and logarithms below are restricted to the indicated positive supports. For every density `sigma` supported on `C`,

\[
\boxed{a(N)-t_N(\sigma)
=2D(N\sigma\Vert N\tau_*)
-2D(N^c\sigma\Vert N^c\tau_*)
-D(\sigma\Vert\tau_*)\ge0.}
\tag{D12.1}
\]

**Support and derivative proof.** Because `tau_*>0` on `C`, every such `sigma` obeys `q sigma<=tau_*` for some `q>0`. Positivity of the two channels proves support inclusion for both output relative entropies. They are finite. Every traceless Hermitian perturbation `X=P_C X P_C` is allowed with both sufficiently small positive and negative coefficients. The entropy derivative, on these fixed supports, shows that

\[
P_C\left[\log\tau_*
+2N^{c\,*}(\log N^c\tau_*)
-2N^*(\log N\tau_*)\right]P_C=\gamma P_C
\tag{D12.2}
\]

for a scalar `gamma`. The derivative's identity terms cancel against `Tr X=0`. Write the bracket as `H_*`. For `Delta=sigma-tau_*`, expand each entropy using

\[
S(\sigma)-S(\tau_*)
=-\operatorname{Tr}(\Delta\log\tau_*)-D(\sigma\Vert\tau_*).
\]

The exact score expansion is

\[
t_N(\sigma)-t_N(\tau_*)
=\operatorname{Tr}(\Delta H_*)
-2D(N\sigma\Vert N\tau_*)
+2D(N^c\sigma\Vert N^c\tau_*)
+D(\sigma\Vert\tau_*).
\]

Equation (D12.2) makes the linear term zero. Maximality gives the final nonnegative sign, proving (D12.1), including boundary `sigma`.

There is also a useful finite ensemble version that needs no lower bound on the least nonzero eigenvalue. For **any** legal input-preserving ensemble `tau=sum p_h eta_h`, let `chi_A,chi_B,chi_E` be its input, receiver and whole-environment Holevo quantities. If `tau` has score deficit at most `epsilon`, then `sum p_h t(eta_h)<=a(N)` and the entropy identity give

\[
\chi_A+2\chi_E-2\chi_B\le\epsilon,
\qquad
\boxed{\chi_B-\chi_E\ge(\chi_A-\epsilon)/2.}
\tag{D12.3}
\]

At an exact maximizer, data processing `chi_B<=chi_A` further implies `chi_B>=chi_A/2` and `chi_E<=chi_A/2`. For a stopped Bayesian ensemble, `chi_A=I(R:H)` and all states are on the original channel domain, so this is a lawful optimizer constraint. It is distinct from the actual projective spin label in the pair-bath theorem.

**Scope.** The relative-entropy order is on the *specific optimal support*. It is not asserted on the full ambient singlet space or with arbitrary extra quantum memory. It has not been tensorized between the joint optimizer and independently chosen local optimizers. An epsilon-nearmax state has no uniform derivative version of (D12.1) without further control; a rare-mixture passage would otherwise introduce `epsilon/q` and small spectral probabilities. These missing conditional/support comparisons are part of the remaining physical bottleneck, rather than consequences of ordinary relative-entropy data processing.

## D19.13. The actual W and J families have a lawful common nearmax center

This independently checks root's final one-step bridge. Let `N=K_n tensor K_m`, let `tau` have actual deficit `epsilon_tau=a(N)-t_N(tau)<=epsilon`, and fix a physical pair swap `U` in the first block. Set `mu=(tau+U tau U)/2=P tau P+Q tau Q`. Both input ensembles below preserve the same legal `mu`:

* The fair random-swap ensemble `W` has inputs `tau,U tau U`, with each score exactly `t_N(tau)` by actual physical covariance.
* The retained-`n` projective ensemble `J` has inputs `P tau P/s,Q tau Q/(1-s)`, with their original-domain physical scores.

Let `chi_X^W` be the ordinary input/whole-channel Holevo quantities of the first ensemble, with no extra reference in `X=A,B,E`. Entropy expansion gives exactly

\[
\delta_N(\mu)=\epsilon_\tau+\chi_A^W+2\chi_E^W-2\chi_B^W
\le\epsilon+3\chi_A^W\le\epsilon+3.
\tag{D13.1}
\]

We used ordinary data processing `0<=chi_B,chi_E<=chi_A` and the binary-label bound `chi_A<=1`. Thus the general finite nearmax Holevo/conditional order can be applied to each actual ensemble, separately at center `mu`. Their legal mean deficits are

\[
E_W\delta_N(\tau_W)=\epsilon_\tau,\qquad
E_J\delta_N(\tau_J)=\epsilon_\tau+\Lambda_C\in[0,\epsilon+2].
\tag{D13.2}
\]

For any input-preserving ensemble `H` of `mu`, let `B_J^H=E_Ht_N(eta_H)-t_N(mu)` and `B_2^H=E_Ht_{K_m}(eta_{H,2})-t_{K_m}(mu_2)`. The exact conditional identity is

\[
2[I(H:B_1|B_2)-I(H:E_1|E_2)]-I(H:A_1|A_2)
=-B_J^H+B_2^H\ge B_2^H-\delta_N(\mu).
\tag{D13.3}
\]

The `J` version retains its actual local credit. For `W`, the block-2 marginal is identical in both branches, so `B_2^W=0`, and the left side is **exactly** `epsilon_tau-delta_N(mu)`. This makes clear why this valid common-center construction supplies no new difference estimate by itself.

No simultaneous classical `W,J` state, state-dependent free covariance, or posterior input substitution is needed. It resolves the one-step *legality* mismatch at the cost of the explicit center deficit. It does not permit subtracting two lower bounds, provide summable accumulation, compare the distinct external local optimizer centers, or close the transverse physical credit inequality.


\clearpage

# Round19 独立审查结论

本轮的停止删除、完整参考系统账目、真实二粒子环境信用、Bayesian/物理分支比较，以及精确最优支撑上的相对熵条件，均通过独立推导审查。两套精确算术证书已实际运行通过。最终 tight rate、实际联合增益的有效尾界及匹配构造仍未证明。

## 1. 通过审查的主要正面结果

令 `A_n=M_{n,0}` 为完整 singlet，`p` 始终为总非恒等 Pauli 错误概率，`0<p<1/4`。所有结论在整个参数区间成立，不以 `p=1/5` 或其他有限噪声点判定证明。

均匀选择物理 pair、投影 singlet/triplet 并在首次 singlet 时停止，是一个真正的 CP/TP 输入比较 instrument。每个条件输入都满足

\[
\pi_n=\frac{n+2}{4(n-1)},\qquad
\Pr(T=t)=\pi_n(1-\pi_n)^{t-1},\qquad ET\le4.
\]

完整参考系统下，二元随机 SWAP 与输入投影是同一个未标记输出的两个不同扩展。由此精确得到

\[
\Lambda_C=2I(R:W|B)_{
\mathrm{swap}}-I(R:J)_{\mathrm{proj}}
-2I(R:J|B)_{\mathrm{proj}},\qquad -3\le\Lambda_C\le2.
\]

成功 pair 是独立纯输入因子；其真实有噪声输出和真实环境可一起移除，信息量完全不变。因此

\[
0\le a_n-a_{n-2}\le8,
\qquad 0\le b_n-b_{n-2}\le16.
\]

这是对原先 `32,64` 的严格改进。有限停止深度 `k` 的 signed reward 尾误差不超过 `3(1-pi_n)^k/pi_n`，没有未知容量或未知泄漏收敛速度。

完整记录 `H` 对任意未被操作的兼容量子记忆满足

\[
I(Y:H|Z)\le g_n:=\frac{h_2(\pi_n)}{\pi_n}<3.246.
\]

单 Kraus 条件分支纯性进一步给出

\[
E S_{\rm out}=S_{\rm in}-I(R:H),
\qquad
E\ell_{\rm out}=\ell_{\rm in}
+\frac{\mathcal C-I(R:H)}2
\le\ell_{\rm in}+4,
\]

其中 `ell=I(R:E)` 使用各自实际信道的**整个真实环境**。输入块间相关的平均损失同样精确受控：

\[
I(A_n:Z)_{\rm in}-E I(A_{n-2}:Z)_{\rm out}
=I(Z:H)+I(Z:H|R)\le2g_n.
\]

所以常数次 reduction 保留了输入量子记忆；它没有自动将问题经典化。A 分支的全局 nearmax deficit 占用预算 `O(log n)` 也通过审查，且全部坏分支仍按其真实概率加权。

## 2. 实际物理环境给出的新信用通过审查

共同的 coherent flag 与相对熵数据处理给出

\[
I(W:RB)_{\rm swap}\le h_2(s)-I(J:E)_{\rm proj}.
\]

完整 singlet 强制 pair 边缘为 `sP+(1-s)Q/3`。由真实二粒子环境定义

\[
e_p(s)=H(J|E_{\rm pair}),
\]

则存在全部显式且非负的实际物理信用 `Q_C`，使

\[
\Lambda_C=2e_p(s)-Q_C.
\]

`Q_C` 保留了非局部环境 spin 记录、uncertainty slack、Bob 对 SWAP coin 的可见性及两项参考系统投影信用。它不是只研究 pair 边缘而丢掉其余环境的上界。

独立符号证书从完整 `16x16` Pauli Gram 矩阵直接验证了其 SU(2) block 分解、全部重数与噪声参数依赖。除粗 bath parity 外，D 分支还给出实际 one-error sector 内的交换相干测量：

\[
\chi_p(s)\ge2p(1-p)
\left[h_2\!\left(\frac{2(1-s)}3\right)
-(1-s)h_2(1/3)\right].
\]

这个 `O(p)` 信息来自 `|aI>` 与 `|Ia>` 的相干性。单独的错误计数 flag 概率是 `2p(1-p)`，与输入 spin 无关，信息为零。这具体说明了为什么必须保留量子 operator shells。

Jensen 与停止归一化精确给出

\[
\mathcal C=\kappa_{n,p}-\mathcal F,\qquad
\kappa_{n,p}=\frac{2e_p(\pi_n)}{\pi_n},\qquad\mathcal F\ge0.
\]

实际 joint/local 比较中的共同正背景严格抵消，剩余为

\[
G_n-G_{n-2}
=2(F_{\rm loc}+D_{\rm loc})
-(F_{\rm joint}+D_{\rm joint}).
\]

这个等式通过审查。**不同最优输入的信用大小仍未得到比较**；各信用分别非负不足以给出最后一行的上界。

## 3. 两种“最优输入结构”结论需要区分

C 分支的 Bayesian partner 保持原输入 ensemble，且与每个实际缩短分支逐分支等谱。其 signed 平均真实环境 polar transport 受常数控制，所有 joint/local Holevo 项的正负号及重优化 deficit 均保留。没有将状态依赖的 polar isometry 当成免费噪声协变。

更强地，对任意有限维信道 `N` 的精确最优输入 `tau_*`，对每个 `sigma` 满足 `supp sigma subseteq supp tau_*`，有

\[
a(N)-t_N(\sigma)
=2D(N\sigma\Vert N\tau_*)
-2D(N^c\sigma\Vert N^c\tau_*)
-D(\sigma\Vert\tau_*)\ge0.
\]

该条件由最优支撑内的 stationarity 和精确熵展开证明；所有相对熵由支撑包含关系保证有限。任意原输入保持 ensemble 还满足

\[
\chi_B-\chi_E\ge\frac{\chi_A-\epsilon}{2}
\]

当原输入的全局最优 deficit 至多 `epsilon`。这是 receiver/bath 的合法信息约束。它还没有被证明能在两个不同优化支撑之间 tensorize，或在 nearmax reduction 的条件态上无谱代价地闭合。

## 4. 独立反例与障碍的精确范围

1. **停止快不意味着实际态混合快。** Root 的 erased-record、保留原 `n` 个物理位置的停止映射有模式 `X_n=P_12-pi_nI`，特征值
   \[
   r_n=\frac{n^2-2n+4}{n^2+6n-4}\to1.
   \]
   该模式在真实噪声后有至少 `epsilon/3` 的有限 trace-distance 可见度。它严格排除此特定 map 在全部输入域上的统一严格收缩；探针没有被证明是正噪声下 nearmax，故不反驳 nearmax-specific 增益定理。

2. **Nearmax 输入仍可含任意次线性内部 gadget。** 取精确 joint maximizer 的 `n-k` core，加上两块 `A_k` 间的纯 maximally entangled gadget。其实际 score deficit 严格不超过 `8k`，输入块相关至少 `2log dim A_k`。加入 `delta I/d_n^2` 得全秩后，deficit 只增加 `14n delta+5h_2(delta)`，相关只损失 `4n delta+3h_2(delta)`。取 `k~sqrt n`、`delta=2^{-n}` 得到真正 `o(n)`-nearmax、但内部相关 `Omega(sqrt n)` 的实际全秩输入。因此对**所有** `o(n)`-nearmax 输入要求绝对 `O(log n)` quantum memory 的条件不成立。这不涉及精确最优或常数 deficit 情形，也不反驳归一化 `o(n)` 约束。

3. **未操作系统的记录界不能在最终 Bob 上条件化。** D 的实际 `n=4` full-rank SWAP cipher 给出 `I(R:W)=0` 而
   \[
   I(R:W|B)\ge(1-4p/3)^8/(4\ln2)>0.
   \]
   此例只是条件信息推理的反例，没有冒充 stopped-instrument 或 nearmax gain 反例。

4. **Bayesian 和物理分支的等谱不提供免费协变。** C 的实际四 spin 输入给出整个噪声区间上的输出 purity 差
   \[
   -\tfrac4{25}\lambda^4(1-\lambda^2)^2<0.
   \]
   D 用 reduced pair purity 的独立方法再证了该系数。两分支 pure score 都为零，因此该证书不被用作 nearmax/gain 反例。

5. **标量有限结构不足以产生通用有效尾界。** A 的任意慢 Cesaro 例子满足更强的删除界、superadditivity 和零 fusion。它只排除从这些标量公理单独推出统一 modulus；它不是实际信道反例。条件 recurrence 的显式尾估计通过审查，但其物理前提仍未证明。

6. **原始 marginal reward 不能直接支配 joint reward。** B 新增的实际四 spin erasure 比较通过审查。对 `d=4p/3`，
   \[
   t_{4,p}(\tau)\le(1-12d^2+8d^3)S(\tau).
   \]
   在整个 `p in [63/256,1/4)` 上有 `a_4=0`、`t(omega_4)<=-307/32768`。纯 entangled `A_4 tensor A_4` 输入的 joint reward 为零，其 marginal reward 严格负。此例只反驳不付 local 重优化信用的原始支配；它没有 joint nearmax 证书，且不确定 `b_4` 或容量。

另有两个后续接口通过审查：B 的 fixed-input joint/marginal 差包含显式 transverse 条件信息；输入投影项为零依赖保留的正交 `P/Q` sectors。C 的 nearmax 相对熵界保留 `epsilon/q` 和 `q X_tau/((1-q)ln2)`，没有消去 rare branch 或小谱代价。C 引用的 quantum Blackwell 结果经重新打开原始文献确认，只能在其完整 guessing/min-entropy 或量子 decision-game 假设下用于 CPTP 比较；当前 optimizer-centered Umegaki 条件尚不满足这些假设。

Root 最后的共同中心接口也通过审查：对全局 `epsilon`-nearmax 的 `tau`，真实 `W` ensemble 和保留原长度的真实 `J` ensemble 都保持合法 `mu=(tau+U tau U)/2`，且 `delta(mu)<=epsilon+3`。因此条件 nearmax 信息不等式可分别作用于这两个实际 family；不需要假想同时的经典 `W,J`。这修复了单步 ensemble 合法性的一个缺口，但两个下界不能直接相减。`W` 的另一块边缘完全不变，其条件式本身等于原 deficit 减 `delta(mu)`；相对信用、累计误差和外部 local 最优中心转换仍需新定理。

## 5. 对 tight 目标的最终审查判断

本轮把“未知增益来自哪里”推进为真实 bath、uncertainty 与重新优化信用的精确结构，并且排除了若干未经证明的混合、弱记忆及 polar 协变捷径。它没有把某个尚未证明的信用比较改名为已解决的问题。

当前剩余的决定性命题是：利用完整实际 `K_n`、全局最优性及其支撑上的相对熵结构，证明 joint 相对于独立 local 重优化节省的净信用，具有可求和的跨尺度预算；或证明一个具有全部显式误差的等价物理补偿定理。普通协变性、常数停止时间、单对环境的严格信用及各信用非负，分别都没有给出这种比较。

## 6. 可复现材料

* `PROOFS.md`：完整独立推导及所有反例范围。
* `CROSS_AUDIT.md`：A19.1-13、B19.1-11、C19.1-11、root slow mode 的逐项审查。
* `LITERATURE.md`：主要原始文献、实际阅读位置及迁移限制。
* `verify_stopped_instrument.py`、`stopped_instrument_certificate.json`：整数/Fraction 物理 singlet、instrument、slow mode 和 cipher 证书。
* `verify_true_pair_bath.py`、`true_pair_bath_certificate.json`：全参数精确符号 bath block/parity 及独立四 spin purity 系数证书。

两套证书均已运行并返回 `all_passed: true`。无数值 entropy 优化、无新容量区间、无最终 tight 结论被推定。


\clearpage

# Round19 independent cross-audit

Audit owner: D. Date: 2026-10-21. The checked statements below are not justified by agent agreement: each item records the mathematical check and the scope that survives it.

## A. `renewal/PROOFS.md`, A19.1-A19.13

**Verdict: PASS.** Read the complete proof, including the later occupation budget.

The pair effect normalization and full-reference signed score identity were independently derived in audit D19.1-D19.3 and checked on physical singlet bases in the exact certificate. The record entropy and whole-complement leakage formulas preserve the original full purifier and the actual environments of the respective legal inputs. The finite cutoff diamond estimate is valid: the omitted and abort CP maps each have scalar effect `q^k I`, hence each has diamond norm `q^k`, and the triangle inequality gives `2q^k` on the enlarged common output space.

The extra fixed-pair nearoptimality condition is valid. If `v_n-t=epsilon`, the legal child-score upper bounds give

\[
t\le p_0v_{n-2}+p_1v_n+\Lambda_C
=v_n-p_0\Delta v+\Lambda_C,
\]

so `Lambda_C>=p_0 Delta v-epsilon`. It applies to that state, with its full objective, and does not assert nearoptimality of all descendants or local marginals.

For A19.9 define `D=log_2 dim(A_n tensor Z)`, and retain its notation `d_r=E[1_{T>r}delta_r]`. At one live history,

\[
E\delta_{\rm child}=\delta_r+\overline\Lambda-\pi\Delta v
\le\delta_r+2-\pi\Delta v.
\]

Discarding only the nonnegative success deficit yields

\[
d_{r+1}\le d_r+(2-\pi\Delta v)q^r,
\quad
d_r\le\min\{\epsilon+2/\pi-\Delta v,4Dq^r\}.
\]

This proves the stated logarithmic occupation budget and its Cauchy-Schwarz and Markov consequences. An immediately effective coarse envelope, requiring no computation of an optimum increment, is

\[
\sum_{r\ge0}d_r
\le\sum_{r\ge0}\min\{\epsilon+2/\pi,4Dq^r\}.
\]

If `epsilon=O(1)` and `D=O(n)`, the sum is `O(log n)`. This is a useful weighted global-nearmax statement, not a physical joint/local contraction theorem.

The later conditional acceptance theorem A19.12 also passes. Summing its inhomogeneous recurrence gives precisely

\[
\sum_{j\ge0}\frac{G_{2^jn}}{2^{j+1}n}
\le\frac{G_n}{(2-\theta)n}
+\frac{Cn^{\beta-1}}{(2-\theta)(2-2^\beta)}.
\]

I checked the resonance `theta=2^beta`, the `theta=0` convention, the dyadic-to-all-even argument, and the explicit fusion sum. The Gaussian error sums to `(4Z_n+36)/n`, matching the displayed expression. The recurrence premise is clearly unproved, so none of these conditional consequences is promoted to an unconditional tail.

The scalar obstruction A19.13 passes as a statement about the limited scalar axioms. Its nondecreasing increment construction is superadditive, has even smaller deletion constants, exact zero fusion, valid complete-singlet dimension envelopes, and the stated arbitrarily slow Cesaro deficit. Its exact telescoping identifies that deficit with the scalar gain tail. The construction is **not** an actual quantum channel and does not show that the actual rate lacks an effective modulus.

## Root. `root/RESTART_RESOLVENT_AND_SLOW_MODE.md`

**Verdict: PASS.** Read the complete current proof.

The local row identity follows from total spin zero:

\[
\sum_{j\ne i}P_{ij}=\frac{n+2}{4}I.
\]

Consequently the average conjugation of `P_12` equals

\[
\frac{\binom{n-2}{2}+1}{M}P_{12}
+\frac1M\sum_{j=3}^n(P_{1j}+P_{2j})
=\left(1-\frac4n\right)P_{12}+\frac{4\pi_n}{n}I.
\]

This independently proves `T_n X_n=(1-4/n)X_n`, `X_n=P_12-pi_nI`. Expansion of `(I-U)X(I-U)/4` and `(I+U)X(I+U)/4` proves exactly

\[
S_n^0=\frac3{4(n-1)}\mathrm{id}+\frac14T_n,
\quad
F_n^0=\frac{2n-5}{4(n-1)}\mathrm{id}+\frac14T_n.
\]

Both CP maps have scalar effects, so `||F_n^0||_diamond=q_n<1`. The Neumann resolvent is lawful, with CP remainder diamond norm exactly `q_n^L`, and its eigenvalue on `X_n` is

\[
r_n=\frac{n^2-2n+4}{n^2+6n-4}\to1.
\]

For `lambda_p=1-4p/3`, the dual actual channel sends the pair-singlet observable to `lambda_p^2P_12+(1-lambda_p^2)I/4`. Since

\[
\operatorname{Tr}(X_nP_{12})=d_n\pi_n(1-\pi_n)>0,
\]

the mode is visible after true physical noise. Faithful normalized states `(I plus/minus epsilon X_n)/d_n`, `0<epsilon<1`, realize the exact trace-distance ratio `r_n`, including after `K_{n,p}`. This is a valid actual-domain obstruction to a uniform contraction assertion for this erased-record retained-`n` channel.

The scope statements in root are necessary and correct: the map retains the successful pair at its original physical positions and erases the record; it is not the shortened recorded instrument. The states have not been certified nearmaximal at fixed positive noise. Thus this result neither refutes a nearmax-specific physical theorem nor a joint-gain recurrence or tight rate. The exact script in this directory independently checks the slow-mode relations at `n=4,6,8` in a nonorthogonal physical singlet basis.

The later finite-visibility strengthening R19.11 passes too. For trace-zero Hermitian `Y`, `||Y||_1>=2|Tr Pi Y|` for every projection. Thus the actual output separation is at least `4epsilon lambda_p^2 pi_n(1-pi_n)>epsilon/3`, uniformly over `n>=4` and `0<p<1/4`. The slow ratio does not hide an exponentially disappearing signal.

## B. `physical/PROOFS.md`, B19.1-B19.11

**Verdict: PASS.** Read the full current proof. The double-replacement estimate and the stronger coherent-bath theorem were independently checked, and the entire actual pair-bath block structure was symbolically certified in this directory.

Let `d_p=4p/3`, so `N_p=(1-d_p)id+d_p R`, with `R(X)=Tr(X)I/2`. On the chosen pair,

\[
\mathcal N_p\otimes\mathcal N_p
=d_p^2(\mathcal R\otimes\mathcal R)+(1-d_p^2)\mathcal H
\]

for a CPTP `H`. Choose an independent mixture flag `S`, and let `W` be the fair physical swap bit, initially independent of an arbitrary extension `ZRA`. The `S=0` branch traces and replaces the pair. Tracing a swapped pair leaves `RZA_-` unchanged, so its entire `RZB` output is independent of `W`. The flag is independent of `WZ`. Hence, with `Z` untouched,

\[
\begin{aligned}
I(W:RB\mid Z)
&\le I(W:RBS\mid Z)\\
&=(1-d_p^2)I(W:RB\mid Z,S=1)\\
&\le(1-d_p^2)I(W:RA\mid Z).
\end{aligned}
\]

The last inequality is data processing on the `RA` side, adjoining untouched `Z`; `A` includes all joint input blocks. Subtract the exact term `I(W:B|Z)` to obtain

\[
I(R:W\mid BZ)
\le(1-d_p^2)I(W:RA\mid Z)-I(W:B\mid Z).
\]

For a **full pure `RA`** input and no additional quantum `Z`, the two conditional states are pure and their overlap is `Tr(U_C tau)=1-2p_C`. Thus `I(W:RA)=h_2(p_C)`. This evaluation must not be asserted for a general mixed extension with an extra quantum conditioning system. It is valid separately at each fully conditioned classical history, taking `R` to purify the whole joint input.

Combining with the independently proved ledger yields

\[
\Lambda_C\le
2(1-d_p^2)h_2(p_C)-2I(W:B)
-I(R:J)-2I(R:J\mid B).
\]

Average over the fresh uniform pair and use `E p_C=pi_n` and concavity. This gives a valid constant-cost improvement, retaining every negative credit. It is not a joint/local compensation inequality. No assumption that final Bob is untouched has been used.

For the stronger coherent-flag theorem, purity gives

\[
D(\Omega_{FRB}\Vert\Delta_Z\Omega_{FRB})
=h_2(s)-I(J:E)_{\rm project}.
\]

Measuring `F` in `X` sends the pinched second argument to `I_W/2 tensor Omega_RB`, so relative-entropy data processing proves `I(W:RB)<=h_2(s)-I(J:E)`. Complete singlet invariance gives exactly the Werner pair marginal `sP+(1-s)Q/3`. The whole-bath chain rule and the nonnegative DPI slack then give the exact, signed identity

\[
\Lambda_C=2e_p(s)-\mathcal Q_C,\quad \mathcal Q_C\ge0.
\]

All terms of `Q_C`, including `2I(J:E_outside|E_pair)` and the uncertainty slack, are retained; this is stronger than a pair-marginal analogy. `e_p(s)=H(J|E_pair)` is concave in the prior, so the stopped normalization yields exactly `C=kappa-F`, with `F>=0`. The same background `kappa` cancels between the two actual local reductions and the joint two-block reduction. The remaining optimizer-dependent signed credits and reoptimization deficits are not ordered by nonnegativity alone.

The bath-spectrum formulas match a separate symbolic calculation from the full physical Pauli Gram output. My certificate verifies the two scalar-block eigenvalues, the two eigenvalues of each of the three odd spin-1 blocks, the even spin-1 multiplicity 3 and spin-2 multiplicity 5. It also checks actual bath swap parity and the stronger one-error-sector measurement. In particular the latter has no information in its count flag alone; its spin information is in coherent `|aI>`/`|Ia>` exchange parity. The exact bath envelope can therefore improve the local cost by an actual order-`p` physical credit without implying a gain-tail theorem.

**Later B19.10-11: PASS.** Subtracting the joint and first-marginal entropy/Holevo ledgers gives exactly the stated transverse CMI identity. Its input term `-I(J:A_2|A_1)` vanishes only because the retained-`n` projective input sectors on `A_1` are orthogonal and hence determine `J`. The lawful unconditioned `A_2` ensemble credit has the displayed local-deficit bound; it does not control the separate conditionings by `B_1,E_1` or the fair-coin input CMI.

The actual `A_4` erasure comparison is valid. A physical erasure with probability `d=4p/3`, followed by replacing its erased flag by `I/2`, gives the actual depolarizing channel. Receiver postprocessing decreases coherent information. Each one-spin marginal is `I/2`; complementary one-site partial-bra Kraus operators satisfy `K_j^dagger K_k=delta_jk I/2`, giving `S_3=1+S(tau)`. In the flagged four-erasure pattern sum, paired size-2/complement terms cancel, while size-0/4 and size-1/3 terms give

\[
I_c\le(1-6d^2+4d^3)S(\tau),\quad
t\le(1-12d^2+8d^3)S(\tau).
\]

The second coefficient is decreasing on `(0,1)` and equals `-307/32768` at `d=21/64`, so `a_4=0` on the entire interval `[63/256,1/4)`. For the pure entangled `A_4 tensor A_4` input the joint reward is zero, whereas its flat local marginal reward is at most `-307/32768`. This is an actual-domain counterexample to **raw** marginal-reward domination; it is not certified joint-nearmaximal and its lawful local reoptimization deficit pays the gap. It determines no `b_4` or capacity interval.

## C. `bridge/PROOFS.md`, C19.1-C19.11

**Verdict: PASS.** Read the full current proof.

For every efficient terminal Kraus operator `F_h`, `X_h=F_h sqrt(tau)` has `X_h X_h^dagger` equal to the physical posterior and `X_h^dagger X_h` equal to its original-domain Bayesian partner, up to their common probability. This proves the equal nonzero spectra and the support polar formula, including singular inputs. Completeness gives the exact input-preserving ensemble. Its input Holevo information is the efficient-instrument reference information `c<=g_n`.

Applying the original physical channel and its whole complement to that legal Bayesian ensemble gives

\[
\mathcal B=\chi_A+2\chi_E-2\chi_B\in[-c,3c],\quad
\mathcal P=\mathcal C+\mathcal B
=2E[\ell_{\rm shortened}(\sigma_h)-\ell_{\rm original}(\eta_h)].
\]

This is a valid **signed average** comparison, with no free covariance of the state-dependent polar map and no branchwise absolute-error claim. At exact global maxima `B<=0`; for an epsilon-nearmax input `B<=epsilon`. The partnered original-domain and shortened ensembles therefore have exactly the stated mean deficits and shared spectra.

The signed interaction terms satisfy

\[
\Omega_X=\chi_{X_1}+\chi_{X_2}-\chi_{X_1X_2}
=I(X_1:X_2)-I(X_1:X_2|H),
\]

so all three signs in `B_J=B_1+B_2-Omega_A-2Omega_E+2Omega_B` and the final deficit comparison are correct. Their boundedness refers to the Bayesian cq ensemble and does not transfer to physical `I(R:H|terminal B)`. The exact-maximizer intervals indeed give `|B_J-2B_L|<=2g_n`.

The input-correlation difference between the Bayesian and physical ensembles is in `[-g_n,3g_n]` because the physical loss is in `[0,2g_n]` and the Bayesian signed loss is in `[-g_n,g_n]`. The physical-history correlation bound uses the **fixed product local instruments**, whose Kraus families are independent of the other history; an arbitrary history-adapted policy could encode the first record into the second and would require a different statement.

The exact polar obstruction was independently checked by a different route from C's full Pauli expansion. For a pure four-spin singlet, all one-body and three-body reduced purities are fixed. In the output purity only the two-body reduced purities can change, with coefficient `lambda^4(1-lambda^2)^2/4`. C's physical branch has pair singlet weights `{1,1,1/4,1/4,1/4,1/4}`, whose reduced-purity sum is 3; its Bayesian partner has `{4/5,4/5,7/20,7/20,7/20,7/20}`, with sum `59/25`. This gives exactly `-(4/25)lambda^4(1-lambda^2)^2`. The symbolic certificate here verifies these coefficients as well.

The exact-optimizer noncommutation obstruction on the declared high-noise interval is correctly scoped. The flat-input bound can also be checked directly: data processing from `omega_n` versus `I/2^n` gives `S(E_omega)>=nh_4(p)-(n-log d_n)`, because its bath diagonal is the input-independent Pauli law. Hence `t(omega_n)<=n(1-2h_4(p))+3(n-log d_n)`, yielding its displayed `6log(n+1)` envelope. The dimension and monotonicity estimates used for `n>=256,p>=1/8` suffice. This is an exact state-identification obstruction at actual optimizers, not a quantitative approximate-transport counterexample.

Finally the skew-information continuity estimates and the marginal-coherence Holevo bound have the stated scope. The overlap for the **actual full-reference** random swap is `Tr tau U`; it cannot be replaced by the marginal conjugation overlap `Tr sqrt(tau) U sqrt(tau) U`. Their distinction is necessary and preserved.

The later finite small-noise zero-skew witness is valid: at `n=4,tau=I/2`, entropy concavity under the actual random-unitary channel gives `S(B)>=1`, and pinching the true environment gives `S(E)<=4h_4(p)`. Hence `t>=1-8h_4(p)>57/64` for `0<p<=1/1024`, while its global score deficit is at most `8h_4(p)` because `a_4<=1`. Every terminal physical and Bayesian branch is pure, so its polar score transport is exactly zero and its cost is paid by the Bayesian credit `B=-C`. The witness is finite-length and parameter-dependent, not a fixed-positive-noise asymptotic counterexample.

The communicated stronger exact-optimal-support condition passes independently; its full proof is also in audit D19.12. On `C=supp tau_*`, positivity makes every relative entropy finite and permits two-sided traceless tangent directions. The score gradient is scalar on `C`. Exact entropy expansion therefore gives

\[
a(N)-t_N(\sigma)=2D(N\sigma\Vert N\tau_*)
-2D(N^c\sigma\Vert N^c\tau_*)-D(\sigma\Vert\tau_*)\ge0
\]

for every density supported on `C`. For a legal input-preserving Bayesian ensemble at an epsilon-nearmax input, the finite counterpart is `chi_B-chi_E>=(chi_A-epsilon)/2`. This does not give an ambient or arbitrary-memory relative-entropy order, does not tensorize itself, and has no uniform derivative extension to nearmax inputs without support/spectral control.

**Later C19.10 finite error: PASS.** The oriented functional is `F=D_A+2D_E-2D_B`, so data processing gives the required **lower** bound `F>=-D_A`. If `rho_q=(tau-q sigma)/(1-q)`, the binary-ensemble inequality and the actual quantum chi-square bound imply exactly

\[
2(D_B-D_E)\ge D_A-\epsilon/q
-\frac{q\,\operatorname{Tr}[(\sigma-\tau)\tau^{-1}(\sigma-\tau)]}{(1-q)\ln2}.
\]

I checked the modular-operator proof of the chi-square bound: the positive operator `L_rho R_tau^{-1}` on vector `sqrt(rho)` has logarithm expectation `D(rho||tau)` and first moment `Tr rho^2 tau^{-1}`. The condition `q<1/L_tau(sigma)` guarantees a positive residual. The rare-probability and small-spectrum costs are retained and cannot be declared uniform.

**Later C19.11 primary-source scope: PASS.** Independently opened Buscemi arXiv:1511.08893v2, read Corollary 4 and the invertible-CPTP-ancilla remark after Lemma 2; independently opened Shmaya quant-ph/0410233v2, read Theorem 2 and Section 6's transpose obstruction. They do require the specified complete guessing/min-entropy or decision-game comparisons. Our support-centered Umegaki inequalities do not furnish those hypotheses. Donald's identity gives the displayed center-change formula with the unremoved `F_alpha(tau)` term; without support containment it can be infinite. No degradability conclusion is silently drawn.

**Root's final actual-ensemble common-center extension: PASS.** For a globally epsilon-nearmax input `tau`, both the actual fair-`W` ensemble and the retained-`n` physical-projector `J` ensemble preserve `mu=(tau+U tau U)/2`. With actual original deficit `epsilon_tau`, entropy expansion gives `delta(mu)=epsilon_tau+chi_A^W+2chi_E^W-2chi_B^W<=epsilon+3`. Thus the general conditional order applies separately to these actual families at the legal `mu` center, with that explicit deficit. `W` branch deficits equal `epsilon_tau`; `J` mean original-domain deficit is `epsilon_tau+Lambda<=epsilon+2`. This qualifies the earlier original-center family restriction without invoking a simultaneous `WJ` state. The `W` block-2 marginal is unchanged, so its conditional expression is exactly `epsilon_tau-delta(mu)`. Two lower bounds cannot be subtracted; relative/cumulative credit control and external local center transport remain unproved. Full derivation: audit D19.13.

## D. New nearmax padding construction and final scope

Root independently checked D19.9. It certifies nearmaximality by the proved upper bound `b_n-b_{n-k}<=8k`, then pays the faithful-mixture errors explicitly. It shows that a universal unscaled `O(log n)` internal-memory condition is incompatible with every `o(n)`-nearmax family. It does **not** concern exact maximizers or uniformly bounded-deficit families and does not contradict a normalized sublinear-memory condition. The actual slow-mode probe and four-spin cipher examples have **not** been certified nearmaximal and are not used as such.

All reviewed positive statements and all counterexample scopes are consistent. No effective physical gain/noise-buffer tail, new numerical capacity interval, analytic tight rate, or matching saturation construction has been proved by this round.


\clearpage

# 主控文献核查：能引入哪些机制，哪些假设仍须自己证明

本轮先检索跨领域的一手文献，再开展共同停止过程与真实噪声的推导。下列条目是实际核查的定理和适用范围，不是声称这些文献已经解决退极化信道容量。各分支的 LITERATURE.md 给出进一步检索、具体定理位置和不适用原因。

## 1　相对熵张量化和耗散动力学

Ángela Capel, Angelo Lucia, David Pérez-García, *Quantum conditional relative entropy and quasi-factorization of the relative entropy*, arXiv:1804.09525v2, https://arxiv.org/pdf/1804.09525 。核查第 4.2 节定理 5（PDF 第 21 页）及第 4.3 节定理 7。定理 5 的系数为
\[
\bigl(1-2\|H(\sigma_{AC})\|_\infty\bigr)D(\rho\|\sigma),
\quad
H(\sigma_{AC})=
(\sigma_A^{-1/2}\otimes\sigma_C^{-1/2})\sigma_{AC}
(\sigma_A^{-1/2}\otimes\sigma_C^{-1/2})-I.
\]
它说明相对参考态的条件结构如何进入 quasi-factorization。正系数需要单独控制参考态的归一化相关；本问题的任意强相关近最优输入尚无这一控制，不能把该假设作为结论。我们由此改为对真实停止 instrument 的有符号信用进行比较。原文所用支持逆在其支持上理解，不能以最小特征值未知时假定多项式稳定。

## 2　一般量子相对熵链式法则

Kun Fang, Omar Fawzi, Renato Renner, David Sutter, *A chain rule for the quantum relative entropy*, arXiv:1909.05826, https://arxiv.org/pdf/1909.05826 。核查引言式（3）-（4）以及定理 3.5、推论 3.7 的范围。对一般信道，修正项是正则化的信道相对熵；单份修正项的普适形式有反例。该结果支持保留整个量子记忆，但不会自动消除我们要控制的正则化问题。

## 3　新的 single-letter 条件法则

Giulio Gasbarri, Matt Hoogsteder-Riera, *Single-letter Chain Rule for Quantum Relative Entropy*, arXiv:2510.16918v2（2026-05-25）, https://arxiv.org/html/2510.16918v2 。核查定理 1、2.2 和 2.3 节及定理 2。定理 1 使用依赖输入态的 POVM 诱导 Bayes 分支，而不是任意物理 Lüders 投影分支。第 2.3 节仍以正则化相对熵为最优态无关比较项；双参考 twisted recovery 也不一般保迹。本轮 C 分支严格区分两种分支，得到平均极分解输运的常数比较，没有宣称局部分块协变或 single-letter 容量。

## 4　Doeblin、局部替换与真实权重

Christoph Hirche, *Quantum Doeblin coefficients: A simple upper bound on contraction coefficients*, arXiv:2405.00105v2, https://arxiv.org/html/2405.00105v2 。核查命题 III.3 的 CP 替换分解及相关收缩系数范围。本轮不直接引用一个未证明的带条件记忆收缩结论；对随机交换比特，直接证明物理二粒子同时被替换时，该比特从完整参考和其余输出中消失，再由链式法则推出所需不等式。真实参数系数是 \((4p/3)^2\)。

## 5　二元信息合并与量子旁信息

Christoph Hirche, David Reeb, *Bounds on Information Combining With Quantum Side Information*, arXiv:1706.09752v2, https://arxiv.org/pdf/1706.09752 。核查定理 VI.1 与 VI.3：输入是两个独立二元 cq 态（后者还要求同分布）。本问题的两个 singlet 码块允许任意联合输入，不能把独立性从噪声的独立性推出。文中用二元信息和恢复性建立严格改进的思路有启发，但不能直接替换本轮的联合重优化不等式。

## 6　通信优化中 amortization collapse 的具体定义

Chengkai Zhu, Hongyu Mao, Kun Fang, Xin Wang, *Geometric optimization for quantum communication*, arXiv:2509.15106v2, https://arxiv.org/html/2509.15106v2 。本轮 C 分支核查该文定理 2、附录及 Remark 4（式 144）。该文的 channel coherent-information amortization 定义与携带 Alice/Bob 内部量子旁信息的熵资源差不同。Remark 4 本身明确区分两种定义。因此不能用它取消我们强相关输入中的内部条件系统。

## 7　停止时间与鞅文献

Gonzalo Manzano, Rosario Fazio, Édgar Roldán, *Quantum martingale theory and entropy production*, arXiv:1903.02925, https://arxiv.org/abs/1903.02925 。A、D 分支核查其平稳过程和熵产生鞅的假设。本轮得分不是该文的轨迹熵产生。我们实际使用有界单步有符号回报和显式几何尾，自行证明有限截断及极限，不以“可用 optional stopping”代替证明。

## 阅读后形成的具体取舍

本轮真正引入的是：精确二元信息账目；保留参考的停止 instrument；物理输入分支与 Bayes 分支的谱配对；真实噪声环境的可区分信用。一般熵张量化、信息合并和鞅定理只提供方法候选；它们要求的相关控制、独立性和轨迹结构都没有被默认满足。所有新的有限结论均在对应证明中从实际模型直接推出。


# A19 primary literature notes: renewal, stopping, instruments

The first pass of this branch searched and read primary sources on quantum renewal, efficient instruments, information gain, and stopping trajectories before developing the stopped ledger. The searches were not restricted to coding theory. The mathematical claims in `PROOFS.md` are proved there directly. No unrelated steady-state entropy-production theorem is used.

## 1. Efficient quantum instruments and information gain

Francesco Buscemi, Siddhartha Das, Mark M. Wilde, **Approximate reversibility in the context of entropy gain, information gain, and complete positivity**, arXiv:1601.01207v3 (2016).

Primary full text: <https://arxiv.org/pdf/1601.01207v3>.

Actually read: §III, especially the efficient-instrument definition near Eq. (54), the entropy-reduction/information-gain discussion through Eq. (67), Theorem 4 and Eqs. (68)-(69), and Theorem 5 with Eqs. (73)-(79) and its Uhlmann-based proof.

Relevance: an efficient instrument has one Kraus operator for each retained outcome. For a complete input purification its entropy reduction equals the reference/outcome mutual information. The fully recorded stopped instrument here remains efficient, so this established identity applies after our independent normalization and truncation proof. Its recovery results explain why keeping the correct reference and actual quantum side information matters.

Transfer limitation: the coarse stopping time is not the complete instrument outcome. Its reference independence does not by itself establish reversibility, bound the CMI conditioned on the *altered final Bob output*, or compare joint and local capacity maxima. The stated recoverability maps and hypotheses cannot be replaced by uniform polynomial reference-stability claims. No such replacement is used here.

Web verification in this run: ``, ``–``. Root should open the primary URL itself before using a source citation.

## 2. Operator-valued renewal constructions

Bassano Vacchini, **Quantum renewal processes**, arXiv:1906.00693; Scientific Reports 10, 5592 (2020).

Primary full text: <https://arxiv.org/pdf/1906.00693>.

Actually read: §II-III, in particular the operator construction and the positive renewal-series normalization in Eqs. (4)-(10); also the operator-ordering discussion immediately following it.

Relevance: the paper builds quantum evolutions from positive waiting-time weights and ordered CP transformations. It usefully separates scalar renewal normalization from the quantum maps and emphasizes that operator order is substantive. The stopped deletion proof follows this discipline: it retains ordered products of physical failure projectors and proves its own scalar effect identity before summing the resulting CP maps.

Transfer limitation: the present process is a discrete input-comparison instrument, with a terminal reduction of input dimension, not the particular continuous-time master equation considered there. Its geometric law follows from the singlet pair effect identity. Neither a continuous semigroup nor an existing renewal result gives a bound on the true-channel joint gain. Constant mean stopping time is not constant-time mixing of all quantum modes.

Web verification: ``, ``.

## 3. Why a thermodynamic optional-stopping theorem is not imported

Gonzalo Manzano, Rosario Fazio, Édgar Roldán, **Quantum Martingale Theory and Entropy Production**, arXiv:1903.02925v2 (2019).

Primary full text: <https://arxiv.org/pdf/1903.02925>.

Actually read: main-text setup and Eqs. (2)-(8), including the assumptions on the initial steady-state ensemble, the two-point measurement protocol, and the distinction between the corrected martingale quantity and the full trajectory entropy production.

Relevance: the paper provides a precise example where a quantum stopping argument needs a particular martingale and particular trajectory assumptions. This prevents an unjustified substitution of our information score for thermodynamic entropy production.

Transfer limitation: none of its stopping or fluctuation theorems is applied. Our input projections, arbitrary maximizing input, full reference, and score $2I(R:B)-3S(R)$ do not satisfy that steady-state setting. Finite scalar telescoping, a bounded signed reward, and an exact geometric tail prove all stopping limits needed here; no stationarity premise is added.

Web verification: ``, ``.

## 4. Resetting literature: abstract-level context only

Andreu Riera-Campeny, Jan Ollé, Axel Masó-Puigdellosas, **Measurement-induced resetting in open quantum systems**, arXiv:2011.04403v2 (2021).

Primary abstract: <https://arxiv.org/abs/2011.04403>.

Actually read: primary abstract and bibliographic metadata only. It places renewal equations and quantum first-return behavior in a broader open-system setting. No theorem from this paper is cited as support for the singlet deletion analysis, because its hypotheses and proofs were not inspected. Its presence in the search results is not evidence for a transfer.

Web verification: ``.

## Scope of the literature contribution

The sources helped select a rigorously normalizable instrument and identify the correct complete-reference bookkeeping. They do not supply the missing joint-versus-local compensation inequality. The new finite results are exact consequences of physical singlet geometry, IID permutation covariance, classical flag identities, and efficient-instrument entropy accounting. A separate physical estimate remains necessary for an effective gain tail or a tight capacity formula.


# B19 primary-literature ledger

Retrieved and read 2026-10-21. This is a theorem-scope ledger, not a claim that the final capacity question is settled. Primary sources were checked before selecting the two mechanisms in PROOFS.md: coherent binary dephasing with quantum memories, and an actual replacer component. All mathematical applications in the proof file are derived directly.

| Primary source and portions actually read | Result relevant here | Transfer restriction / decision |
|--|--|--|
| Christoph Hirche, **Quantum Doeblin coefficients: A simple upper bound on contraction coefficients**, arXiv:2405.00105v2, §§II-III, especially Corollary III.1 and Proposition III.3, Eqs. III.13-III.21. [Full text](https://arxiv.org/html/2405.00105v2).  | CP minorization by a replacer is equivalent to an erasure degradation and gives contraction bounds. This motivated the actual pair double-replacement component. | Ordinary less-noisy definitions in §II use a classical auxiliary. We do not silently substitute a complete conditional-MI theorem. B19.51 proves the particular full-quantum conditioned SWAP-orbit statement directly. The channel must act on a compared system, not arbitrarily on the conditioning system. |
| Ivan Bardet, Ángela Capel, Cambyse Rouzé, **Approximate Tensorization of the Relative Entropy for Noncommuting Conditional Expectations**, Ann. Henri Poincaré (2021), DOI 10.1007/s00023-021-01088-3, introduction, Theorem 2, Eqs. 3.8-3.11, and §4.2 Corollary 2. [Primary PDF](https://d-nb.info/1244465585/34).  | Theorem 2 bounds the entropy to an intersecting conditional expectation by the two partial entropies plus an explicit quantum correction; it requires the stated conditional \(L_1\to L_\infty\) clustering constant \(c_1<1\). The applications include uncertainty relations. | Small clustering is a premise, not a consequence of an exact representation or finite dimension. The weak correction can contain a pinching entropy or max-relative entropy. We have not verified these premises uniformly on the actual stopped singlet process. B19.16-20 instead prove the needed one-qubit uncertainty relation directly by relative-entropy DPI. |
| Li Gao, Cambyse Rouzé, **Complete Entropic Inequalities for Quantum Markov Chains**, Arch. Ration. Mech. Anal. 245 (2022), 183-238, DOI 10.1007/s00205-022-01785-1, Theorem 1.1 / discussion of Theorem 3.3, and §6.3 (random permutations), Corollary 6.8. [Primary PDF](https://d-nb.info/1265446733/34).  | A GNS-symmetric finite-dimensional QMS has a complete MLSI. The rate is bounded using its spectral gap and complete Pimsner-Popa index; the random-transposition applications preserve arbitrary quantum amplification. | “Complete” means uniform in auxiliary-memory dimension, not uniform in the physical block length. The index and normalized-generator spectral gap can still depend on \(n\). Parent's exact actual-singlet slow mode independently prevents importing a fixed strict per-restart contraction from this theorem. We use no unproved MLSI estimate. |
| Omar Fawzi, Renato Renner, **Quantum conditional mutual information and approximate Markov chains**, Commun. Math. Phys. 340 (2015), 575-611, DOI 10.1007/s00220-015-2466-x, Introduction Eqs. 2-6 and main-result statement referring to Theorem 5.1. [Primary PDF](https://arxiv.org/pdf/1410.0664).  | A small single-state CMI implies a high-fidelity reconstructed state, with the conditioning subsystem serving as the recovery input. | It does not compare a signed difference of CMIs evaluated on two differently optimized inputs. Nor does a lower bath credit imply a useful near-recovery approximation. Here the positive bulk bath credit generally remains nonzero. We use no recovery theorem in the proved bound. |
| Mario Berta, Mark M. Wilde, **Amortization does not enhance the max-Rains information of a quantum channel**, New J. Phys. 20 (2018), 053044, DOI 10.1088/1367-2630/aac153. Primary repository abstract and its exact divergence/assistance scope were checked. [Author repository](https://authors.library.caltech.edu/records/9qgxp-sx485).  | The amortized **max-Rains** entanglement of a channel collapses; this gives a PPT-preserving-assisted strong-converse upper benchmark. | This is not an amortization theorem for our signed Umegaki-entropy score \(2I_c-S\), nor an equality for one-way unassisted capacity. No transfer is used. The formal analogy “net resource after paying an input credit” is only a question-design aid. |

## Leads deliberately not promoted to theorem inputs

The search located **Conditional contraction coefficients and their applications to quantum networks**, arXiv:2608.27171. Its primary arXiv abstract, PDF, and HTML endpoints repeatedly failed to fetch. Secondary summaries are not a sufficient source for a technical theorem; this paper is therefore **not relied upon**, and no assertion about its theorem numbering or complete tensorization scope enters a proof. B19.51-54 are direct statements with an explicit orientation and an explicit counterexample to an invalid orientation.

The following searches were also considered: complete relative-entropy decay versus CP mixing time; semigroup approximate intertwiners; quantum Kac/random-transposition generators; and amortized information. The selected mechanism preserves the true bath and only uses a controlled two-basis qubit and its actual physical two-site marginal. An abstract covariance dictionary, by itself, is not the physical estimate.

## What is new in this round's derivation

No novelty is claimed for the general pinching-DPI uncertainty argument or the replacer/Doeblin principle. The task-specific combination is:

1. The stopped singlet deletion ledger has a coherent qubit whose \(Z\) and \(X\) measurements give exactly its legal projector flag and fair SWAP coin.
2. The complete singlet marginal is a Werner pair, with no assumption about the rest of its multiplicities or reference.
3. Actual Pauli weights force a known two-site bath Holevo record, which uncertainty converts into the sign needed in the full stopped reward.
4. The resulting common bulk cancels in the joint-minus-local accounting, leaving a precise comparison of genuine nonnegative physical credits and lawful terminal deficits.

The last comparison has **not** been proved. It is the remaining gain-control premise rather than a theorem supplied by any paper above.


# C19 - Primary-source review and exact transfer limits

Primary papers were read before committing to the comparison route. The technical results in `PROOFS.md` are derived there directly; no abstract slogan about amortization, conditional entropy, or quantum Bayes is used as a replacement for its hypotheses. Retrieval references are included for the root's verification; stable paper links are the reusable references. No secondary source is used for a technical conclusion.

## 1. Fang, Fawzi, Renner, Sutter - quantum relative-entropy chain rule

**Primary source:** [A chain rule for the quantum relative entropy, arXiv:1909.05826](https://arxiv.org/abs/1909.05826). Read the full theorem statements and surrounding proof in Theorem 3.5, Corollary 3.7, Remarks 3.8-3.9. Tool references: ``, ``.

The theorem bounds `D(Eρ||Fσ)` by input relative entropy plus a **regularized** channel relative entropy. With arbitrary quantum reference, Corollary 3.7 identifies amortized divergence with the regularized stabilized divergence. The paper explicitly exhibits failure of the general single-letter version. Its special single-letter cases require specific channel structure; the Belavkin-Staszewski relaxation changes the divergence.

**Use here:** this identifies the exact price of keeping full quantum side information. We do not infer a single-letter joint/local leakage bound for the complete singlet channel. Mere covariance under physical permutations does not establish the full-unitary covariance exception, and substituting a different divergence would need an independently controlled gap.

## 2. Gasbarri, Hoogsteder-Riera - Bayesian partitions and a conditional chain rule

**Primary source:** [Single-letter Chain Rule for Quantum Relative Entropy, arXiv:2510.16918v1](https://arxiv.org/abs/2510.16918). Read Section 2, Theorem 1 and Remarks 2-3, Section 3, Corollary 6, and Appendix B's stated counterexample scope. Tool references: ``, ``, ``, ``.

Equation (33) uses the normalized partition `(√τ G_j √τ)^T/Tr G_jτ`. These are barycentric reference posteriors, rather than the physical Lüders states `G_j^{1/2}τG_j^{1/2}`. The basis-projector chain rule in Corollary 6 requires an explicit trace condition on a twisted rotated-Petz expression. The paper explains why an unconditional version fails.

**Use here:** the partition suggests C19.2. Its normalization, spectrum pairing, support polar map, and physical stopped-channel cost are proved independently in our finite setting. The source does not supply noise covariance for the polar map or guarantee its trace condition on the actual singlet channel. We do not import either claim.

## 3. Zhu, Mao, Fang, Wang - coherent-information amortization scope

**Primary source:** [Geometric optimization for quantum communication, arXiv:2509.15106v2](https://arxiv.org/abs/2509.15106). Read Section 4.5, Definitions 6-7, Lemmas 14-15, Remark 4, Theorem 2 and its proof. Tool references: ``, ``, ``, ``.

Theorem 2 proves `I_c^A(N)=I_c(N)` for the quantity defined using an **unstabilized two-input channel divergence** in Definitions 6-7. Remark 4 explicitly distinguishes the version obtained by amortizing over a pre-existing entanglement partition.

**Use here:** this rules out conflating different meanings of “amortized coherent information.” It does not permit deleting arbitrary correlated quantum memory from our stopped joint input or paying the resulting cost by one optimized local score. Our Bayesian coupling keeps the original complete reference and all external local deficits instead.

## 4. Fang, Hamza Fawzi, Omar Fawzi - effective regularized relative entropy

**Primary source:** [Efficient approximation of regularized relative entropies and applications, arXiv:2502.15659v2](https://arxiv.org/abs/2502.15659). Read Assumption 9, Theorem 10, and the definitions in Sections 2.2-3.1. Tool references: ``, ``, ``, ``.

The framework concerns an infimum of relative entropy between two set sequences. Its assumptions include convex compact sets, permutation invariance, tensor closure, **positive-polar tensor closure**, a linear max-relative-entropy bound, and suitably symmetric semidefinite descriptions. Under these hypotheses it gives an explicit finite-block approximation and polynomial symmetry-reduced programs.

**Use here:** it is a substantive model for what an effective regularization theorem requires. Our difference-of-output-entropies maximization has not been embedded into such a set pair with the required polar closure. Symmetry alone therefore does not transfer its convergence rate. Constructing such an embedding would be a separate route needing proof and tightness validation.

## 5. Bardet, Capel, Rouzé - noncommuting entropy tensorization

**Primary source:** [Approximate tensorization of the relative entropy for noncommuting conditional expectations, arXiv:2001.07981v3](https://arxiv.org/abs/2001.07981). Read the main-results formulation, Sections 3.2-3.4, and the state-dependent clustering discussion surrounding equation (3.14). Tool references: ``, ``.

The paper bounds relative entropy to an intersecting algebra by two conditional relative entropies with multiplicative and additive errors. The coefficients depend on conditional-expectation geometry and clustering; the discussion notes that a state-dependent `L1→L∞` coefficient can diverge near singular states. Noncommuting algebras can leave a genuinely quantum additive correction.

**Use here:** this points toward proving an actual weighted algebra/intertwining estimate rather than assuming a classical chain rule. Our stopped comparison is not a conditional expectation onto two commuting algebras. No size-independent tensorization coefficient follows merely from the pair symmetry or geometric stopping. The explicit physical polar obstruction in C19.7 further prevents silently identifying the two compared algebras.

## 6. Schumacher-Westmoreland; Watanabe - variational geometry and less-noisy order

**Primary author analysis:** [Relative entropy in quantum information theory, quant-ph/0004045](https://arxiv.org/abs/quant-ph/0004045), Section 6, equations (70)-(77). Tool references: ``, ``. Their own coherent-information analysis expresses optimizer conditions using receiver/environment relative-entropy differences. This is the appropriate historical scope for our tilted-score variational dictionary C19.10; no novelty claim is made for the optimization principle. Our exact deficit identity includes the additional input-entropy term and a support-complete finite proof.

**Primary channel-order paper:** [Watanabe, Private and Quantum Capacities of More Capable and Less Noisy Quantum Channels, arXiv:1110.5746v3](https://arxiv.org/abs/1110.5746). Read Definitions 1-2 and the all-block ensemble conditions in Section III. Tool references: ``, ``. Those classes require channel-wide conditions across all block lengths and inputs. Our fixed optimized mean and support do not establish membership in them. The distinction matters before any single-letter or tensorization theorem can be applied.

## 7. Buscemi; Shmaya - complete quantum statistical comparison

**Primary:** [Buscemi, arXiv:1511.08893v2](https://arxiv.org/abs/1511.08893), Definition 4, Proposition 1, Lemma 2, Corollary 4. Tool references: ``, ``, ``, ``. The CPTP criterion uses conditional min-entropy with a quantum ancilla. C19.11 records the missing amplification and the invertible-noisy-ancilla exception.

**Primary:** [Shmaya, quant-ph/0410233v2](https://arxiv.org/abs/quant-ph/0410233), Theorem 2 and Section 6. Tool references: ``, ``. Quantum-environment decision games are essential to its CPTP order; comparisons with trivial environments can miss complete positivity. This is a limitation on importing a theorem, not a proof that full Blackwell comparison is necessary for our narrower goal.

## Result/transfer map

| Source idea | What C19 actually proves | What remains unproved |
|--|--|--|
| Bayesian partitions | A normalized barycentric ensemble paired isospectrally to every efficient-instrument branch | Physical covariance of the state-dependent polar map |
| Entropy/Holevo chain rules | Constant averaged Bayesian credit and its full signed cross-block CMI identity | Summable joint/local physical leakage compensation |
| Amortization | Explicit source-scope exclusion of an invalid side-information collapse | A useful amortization theorem for these actual noisy unravelings |
| Effective regularization | Concrete hypothesis list for any proposed import | A tight set-pair embedding with positive-polar tensor closure |
| Noncommuting tensorization | The appropriate algebraic obstruction and error types | A verified coefficient for the actual weighted `K_n` |

The finite comparison theorem is useful even though none of the reviewed papers solves the remaining physical cancellation. It avoids the two invalid moves most tempting in this task: replacing the physical posterior by a barycentric posterior for free, and treating a source's restricted amortization statement as a theorem about arbitrary correlated input memory.


# Round19 independent primary-literature audit

Date: 2026-10-21. The primary sources below were searched and read before developing the audit proofs. This file records the portions actually inspected and the exact limits of transferring their results. It is not a claim to have read every page of each paper. No secondary summary is used to justify a theorem.

## 1. Quantum stopping and martingales

**Gonzalo Manzano, Rosario Fazio, Édgar Roldán.** *Quantum Martingale Theory and Entropy Production*. Physical Review Letters **122**, 220602 (2019). Primary preprint: <https://arxiv.org/abs/1903.02925>; full text inspected: <https://arxiv.org/pdf/1903.02925>.

Read: the main-text stopped entropy-production relation, equations (9)-(10), and Supplement S2 on stopping and martingale conditions. The preprint page and PDF were retrieved through the web tool; relevant retrieval references in this agent's research session: ``, ``.

The paper studies exponential entropy-production martingales for monitored quantum-jump trajectories under its stationary open-system assumptions. Its optional-stopping conclusions depend on a true martingale and appropriate stopping/integrability hypotheses. Those hypotheses cannot be inferred merely because our deletion procedure has a geometric stopping time.

**Transfer used here.** It motivates checking the stopped object and integrability explicitly. We construct a classical instrument-tree score martingale from an exact conditional expectation identity, prove `ET<=4`, and dominate the stopped variables by `3log d+3T`. This directly proves the needed limit. We do **not** identify our signed score credit with thermodynamic entropy production, invoke stationary dynamics, or import its fluctuation theorem.

## 2. Amortization and the regularization barrier

**Kun Fang, Hamza Fawzi, Renato Renner, David Sutter.** *A Chain Rule for the Quantum Relative Entropy*. Communications in Mathematical Physics **385**, 1393-1405 (2021). Primary preprint: <https://arxiv.org/abs/1909.05826>; full text inspected: <https://arxiv.org/pdf/1909.05826>.

Read: Proposition 3.1, Theorem 3.5, Corollary 3.7, and Remarks 3.8-3.9 in the retrieved preprint. Retrieval references: ``, ``, ``.

The key distinction is between ordinary and regularized Umegaki channel relative entropy. The general chain rule uses the **regularized** channel quantity; the corresponding amortized channel divergence collapses to the regularized divergence. Proposition 3.1 demonstrates why the naive one-letter replacement is invalid in general. The finite-support/finite-Dmax qualifications in the theorem must also be checked rather than omitted. Replacer, cq, or sufficiently symmetric special cases do not automatically include the actual restricted singlet channels and the adaptive conditional states in this project.

**Transfer used here.** This is a rigorous warning against declaring a local reoptimization or a channel-relative-entropy term one-letter without a proved structural theorem. The stopped-instrument and transcript results in `PROOFS.md` use elementary mutual-information chain rules and do not invoke a false channel chain rule. This source does not close our physical joint-local gain gap. Replacing Umegaki by a different divergence would change the target and would need an independently paid comparison error.

## 3. Efficient measurement and full-reference entropy reduction

**Mario Berta, Joseph M. Renes, Mark M. Wilde.** *Identifying the Information Gain of a Quantum Measurement*. IEEE Transactions on Information Theory **60**(12), 7987-8006 (2014). Primary preprint: <https://arxiv.org/abs/1301.1594>; full text inspected: <https://arxiv.org/pdf/1301.1594>.

Read: introduction, equations (1)-(5), the efficient/single-Kraus instrument condition, the purification interpretation of measurement information, and the framework around Theorem 5. Retrieval references: ``, ``.

The relevant structural point is that an efficient instrument, conditioned on its complete outcome, maps a pure full-reference input to a pure full-reference branch. Then the entropy reduction equals the mutual information between the purifier and the complete record. Losing the full record or replacing the purifier by a marginal invalidates the simple equality.

**Transfer used here.** Our terminal Kraus operators are explicitly single operators and the complete terminal record is retained. The exact identity `E S(tau_out)=S(tau_in)-I(R:H)` is also derived directly in D19.6, so no measurement-compression rate theorem is needed. The source does not justify free communication of the record, a bound on its information conditioned on history-dependent Bob output, or our capacity converse.

## 4. Sharp entropy continuity for faithful nearmax witnesses

**Koenraad M. R. Audenaert.** *A Sharp Fannes-type Inequality for the von Neumann Entropy* (published as *A sharp continuity estimate for the von Neumann entropy*), Journal of Physics A **40**, 8127-8136 (2007). Primary full text: <https://arxiv.org/pdf/quant-ph/0610146>.

Read: trace-distance convention (3), Theorem 1 and equation (6), and its reduction to the classical eigenvalue problem. Retrieval reference: ``.

The theorem gives `|S(rho)-S(sigma)|<=T log_2(d-1)+h_2(T)`, with `T=||rho-sigma||_1/2`. Our faithful padding construction uses the weaker `delta log_2 d+h_2(delta)` form for `T<=delta<=1/2`, separately on the actual input, Bob and whole environment. The resulting finite score-gap and correlation errors are explicit; no unknown nearmax convergence rate is used.

## 5. Final targeted source audit: complete quantum statistical comparison

**Francesco Buscemi.** *Degradable channels, less noisy channels, and quantum statistical morphisms: an equivalence relation*. Primary: <https://arxiv.org/pdf/1511.08893>, version 2. Independently read Corollary 4 and the invertible-CPTP-ancilla remark following Lemma 2. Retrieval references: ``, ``, ``. The CPTP characterization requires the complete guessing-probability/conditional-min-entropy comparison with the specified ancilla. A support-centered ordinary Umegaki or Holevo inequality does not supply that hypothesis. The remark's invertibility means full operator range; injectivity of a singlet-restricted subspace channel is insufficient.

**Eran Shmaya.** *Comparison of Information Structures and Completely Positive Maps*. Primary: <https://arxiv.org/pdf/quant-ph/0410233>, version 2. Independently read Theorem 2 and Section 6. Retrieval references: ``, ``, ``. Section 6 constructs a transpose-based obstruction showing why trivial-environment decision games alone do not give the complete order. This confirms the limited source transfer in C19.11. It does not prove that full Blackwell dominance is necessary for our narrower physical gain theorem.

## 6. Cross-domain synthesis and actual conclusions

The three sources concern monitored trajectories, relative-entropy amortization, and quantum measurement information. They lead to a coherent audit rule: preserve the full reference, construct the stopped object exactly, and distinguish a finite transcript-information bound from a missing regularization theorem.

The actual positive estimates established here are stronger than mere bookkeeping: a lawful trace-preserving stopped comparison instrument, improved constant-cost reduction, constant full-reference entropy loss, and constant whole-environment leakage growth for a single deletion. Their proofs use the actual physical pair projections and the actual channel. None supplies the new inequality comparing joint signed costs with **externally reoptimized** local inputs. That remains the central missing transfer.

## 7. Source and citation handling

These URLs are primary author preprints of the identified research papers. Any root final answer using a child retrieval reference must independently reopen the corresponding URL, according to the tool's citation rules. The literature facts above should not be cited as proof of our new propositions; the latter are fully derived in `PROOFS.md` and independently finite-certified where indicated.
