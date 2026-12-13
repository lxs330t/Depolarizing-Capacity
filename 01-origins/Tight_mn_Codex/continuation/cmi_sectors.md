# 原双块真实环境的表示分解及显式尾

令 \(A_n\) 为偶数 \(n\) 自旋的完整 singlet，\(\omega_n=I_{A_n}/d_n,\ \beta_n=K_n(\omega_n),\ E_n^*=K_n^c(\omega_n)\)。对 \(h=1,2\)、任意原输入 \(\rho\) 定义
\[
 V_h(\rho)=2D(E_\rho\Vert (E_n^*)^{\otimes h})-2D(B_\rho\Vert\beta_n^{\otimes h})-S(\rho).
\]
原分数 \(t=V_h+2h I_c(\omega_n)\)，所以其常数在 \(G_n\) 中相消。本文给出物理环境读出，把这个原优化化成一族有平坦环境参考的条件优化，给出保留大表示空间后的误差。原优化中的 \(\rho\) 从始至终是同一个态。[中心化恒等式](singlet_bob.md)

**免费共同读出。** Pauli Stinespring 等距协变；Bob 每位作一个共同旋转时，四维环境按标量加三维矢量作相应旋转。输入为 singlet，故等距像对联合旋转不变。两端自旋表示只有相同的 \(j\) 才能组成自旋零，在两个表示因子上是不变的一维向量。等距在该扇区形为 \(|\mathrm{singlet}_j\rangle\otimes V_j\)。由输入在排列群下不可约，\(V_j^\dagger V_j=q_j I\)。两端原边缘均已按 \(j\) 正交，并可读出同一结果；表示因子的混合熵和标签熵在相干信息中精确相消。双块相关输入也成立。Bob 在各自旋表示因子上正比于恒等，\(\beta_n\) 在整个 \(j\) 扇区上正比于恒等，所以 \(B\) 与 \(\beta_n^{\otimes h}\) 对易。可以直接用 \(B>2\beta_n^{\otimes h}\) 作失败端，其概率至多两倍到正确参考的半迹距。下文再作更细的真实投影。

**命题 1。** 在四元 Pauli 错误标签的环境 \((\mathbb C^4)^{\otimes n}\)，存在一个原域的固定投影读出 \(z=(\lambda,a)\)，其非零结果数 \(L_n\le(n+1)^9\)，对所有单块输入，得到结果 \(z\) 的实际概率都是同一个 \(q_z\)。在任意跨块相关输入上，两块结果的实际概率都为 \(q_zq_{z'}\)。保留结果以及它的量子余态，每个条件环境参考都是一个置换群不可约空间 \([\lambda]\) 上的完全混合态。每个相应条件环境映射本身都是完全正、保迹的映射。

**证明。** 相同物理位置的排列在原 singlet 上为不可约的对称群表示 \([n/2,n/2]\)，在最小环境上是同一排列对 \(n\) 个四元错误标签的置换。因此 \(E_n^*\) 与所有这些置换对易。作 Schur–Weyl 分解
\[
 (\mathbb C^4)^{\otimes n}=\bigoplus_{\lambda\vdash n,\,\ell(\lambda)\le4} U_\lambda\otimes[\lambda].
\]
在每个 \(U_\lambda\) 中对角化参考态所对应的矩阵，用投影 \(P_z=|a\rangle\langle a|\otimes I_{[\lambda]}\)。这些是真正环境上的正交投影。Weyl 维数公式给 \(\dim U_\lambda=\prod_{i<j}(1+(\lambda_i-\lambda_j)/(j-i))\le(n+1)^6\)；图形数至多 \((n+1)^3\)。\(P_z\) 的回拉在输入上与每个置换对易，只能是 \(q_z I_{A_n}\)；它在 \(\omega_n\) 上的期望就是 \(q_z\)。所以 \(q_z>0\) 时，保留投影余态再除以 \(q_z\) 给保迹映射 \(\mathcal E_z\)。参考余态为 \(\pi_{[\lambda]}\)。双块概率随即由回拉的张量积得到，任何输入相关都保留。零概率支在全部输入上都为零。特别，发给双方一个单独的经典 \(z\) 对辨别编码没有帮助；信息仍可能存在于量子余态及不同结果间的相干中。

**命题 2。** 令 \(V_h^P\) 把 \(V_h\) 中的环境相对熵替换为
\[
 \sum_{\boldsymbol z} q_{z_1}\cdots q_{z_h}
 D\left((\mathcal E_{z_1}\otimes\cdots\otimes\mathcal E_{z_h})(\rho)
     \,\middle\Vert\,\bigotimes_i\pi_{[\lambda_i]}\right).                 \tag{1}
\]
则 \(0\le V_h(\rho)-V_h^P(\rho)\le2h\log_2 L_n\)。对两侧分别使用同一输出读出，跨块真实环境互信息的损失至多 \(2\log_2 L_n\)，其余的跨块互信息等于
\(\sum_{z,z'}q_zq_{z'}I(\mathcal E_z:\mathcal E_{z'})\) 在同一输入上的值。

**证明。** 当投影与参考对易，相对熵差正好是 pinching 熵增，在 \(h\) 块至多 \(h\log_2 L_n\)。跨块的损失为联合熵增减去两笔边缘熵增，非负来自数据处理。一个系统的条件结果不会改变另一个系统的余态边缘，因为 \(\mathcal E_z\) 保迹。因而去相干后的量恰为 (1) 及按固定概率平均的条件互信息。换算回 \(t\) 时 (1) 提供对当前物理输入分数的下证书。没有将一支各自优化后再当作原域单块得分。

**命题 3。** 记 \(w=(1-p,p/3,p/3,p/3)\)（按顺序递减）。定
\[
 d(n)=\sqrt{28\ln(n+1)/n},\qquad
 {\cal B}=\{\lambda:\|\lambda/n-w\|_1>d(n)\}.
\]
任一原输入上，单块读到 \({\cal B}\) 的真实概率至多 \((n+1)^{-3}\)。对任一 \(h\) 块，在出现至少一个 \({\cal B}\) 标签时把条件量子余态换成相应参考，保留标签和实际概率，将 (1) 中的相对熵贡献计为零。记这样得到的分数为 \(V_h^{\rm typ}\)。则
\[
 0\le V_h-V_h^{\rm typ}\le 2h\log_2 L_n+4h^2 n/(n+1)^3.                  \tag{2}
\]
这一步不是把成功概率重新归一化。它适用于 \(h=1,2\) 的每个最优根和每个竞争态。

**证明。** \(\omega_n\preceq(2^n/d_n)\pi_n\)，故 \(E_n^*\preceq(2^n/d_n)w^{\otimes n}\)，且 \(2^n/d_n\le(n+1)^2\)。在 Schur 空间上，\(w^{\otimes n}\) 的最大本征值至多 \(\prod_i w_i^{\lambda_i}\)（最高权及权的主序关系）。\(\dim[\lambda]\le\binom{n}{\lambda_1,\ldots,\lambda_4}\le2^{nH(\lambda/n)}\)。前一不等式也可从标准 Young 表的每行元素集合决定全表得到。合并上述维数与图形数，坏集合总概率至多 \((n+1)^{11}\exp[-nd(n)^2/2]\)，其中用自然单位的 Pinsker 不等式。在 \(p=0\) 这些概率直接由纯环境给出。每一非零标签的条件相对熵不超过 \(2hn\) bit，\(h\) 块坏概率至多 \(h(n+1)^{-3}\)，乘回 (1) 的实际概率并计入系数 2 即得 (2)。谱浓缩所用的原始 Schur 估计见 [Keyl–Werner](https://arxiv.org/abs/quant-ph/0102027)。

令 \(G_n^{\rm typ}=\max_{\rho\in A_n^{\otimes2}}V_2^{\rm typ}(\rho)-2\max_{\sigma\in A_n}V_1^{\rm typ}(\sigma)\)，其中“\(\in\)”表示密度算子的支撑。两处均保持同一输入面对所有标签。由两处误差各自非负，
\[
 |G_n-G_n^{\rm typ}|\le36\log_2(n+1)+16n/(n+1)^3.
\]
因此得无条件的有效比较
\[
 \boxed{\left|T_G(n)-\sum_{j\ge0}
 \frac{G_{2^jn}^{\rm typ}}{2^{j+1}n}\right|
 \le\frac{36(\log_2(n+1)+1)}{n}+\frac{64}{7n^3}.}                         \tag{3}
\]
该误差对 \(0\le p<1/4\) 一致。典型条件空间 \([\lambda]\) 本身的维数可以是指数级。式 (3) 单独没有上界其中的典型尾。对于真实记录 \(C=I(F:Y|RB)\)，先前等式给 \(C=D(E_\rho\Vert(E_n^*)^{\otimes h})+hD(E_n^*\Vert w^{\otimes n})-\Phi_{4p/3}(\rho)\)；(1)、(2) 只替换第一项，故同样控制真正成功支所需的环境熵估计。

**四位整数检验。** 对任一 \(A_4\) 输入，五个环境 Young 图形 \(4,31,22,211,1111\) 的实际概率依次为
\[
 66613/101250,\quad 5026/16875,\quad269/10125,\quad98/5625,\quad1/3750 .
\]
程序从真实错误 Gram 直接计算 \((\dim[\lambda]/24)\sum_{\pi\in S_4}\chi_\lambda(\pi)\operatorname{Tr}(U_\pi E)\)，在二聚体 singlet 和两个 triplet 耦合的非稳定子 singlet 上得到相同分数。每个字的物理权重为 \(27^{n_I}/30^4\)，此检验全程用整数。[复算代码](cmi_schur.py) · [结果](cmi_schur.json)
