# 主控：被舍去的条件信息，与 CV 路线必须承载的量子规模

本章为自包含推导及本项目适用性分析，不作优先权声明。对原9.30论文，此轮已实际读取用户提供v2的主文、Theorem1--6及相应证明概述；本章不宣称重新核完25页所有补充估计。其固定激发截断的 Gaussian 极限是已有定理，不是本轮成果。全块长 singlet 嵌入和最终 rate 等价沿用冻结目标中的历史前提。

## R1. 互补的两个边缘，具有非常不同的操作含义

设 \(\alpha=\sqrt{1-p}\)、\(\beta=\sqrt{p/3}\)，采用真实 Bell 环境
\[
W_p=\alpha I\otimes|\Phi\rangle+\beta\sum_{a=x,y,z}\sigma_a\otimes(\sigma_a\otimes I)|\Phi\rangle,
\qquad |\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2.
\tag{R1}
\]
环境记为 \(E_1E_2\)，Bob 为 \(B\)。这是同一个退极化通道的 Stinespring，只改变环境坐标，没有向 Bob 免费提供任何旗标。令 \(\sigma_0=I\)、\(w_0=1-p,w_a=p/3\)。环境矩阵为
\[
\mathcal N_p^c(X)=\sum_{i,j}\sqrt{w_iw_j}\operatorname{Tr}(\sigma_j\sigma_iX)|\psi_i\rangle\langle\psi_j|.
\tag{R2}
\]
由 \(\operatorname{Tr}_{E_2}|\psi_i\rangle\langle\psi_j|=\sigma_i\sigma_j/2\)，展开任意 \(X\) 的 Pauli 系数，两个反序乘法的相位相消，得到
\[
\operatorname{Tr}_{E_2}\mathcal N_p^c=\mathcal N_{f(p)},\quad
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.
\tag{R3}
\]
这是 Mandal--Gökduman--Pfister, arXiv:2610.22710v1, Lemma21 的已有线性映射恒等式；这里独立重构，故任意参考和多体纠缠输入均适用。

另一边缘满足 \(\operatorname{Tr}_{E_1}|\psi_i\rangle\langle\psi_j|=(\sigma_j\sigma_i)^T/2\)。恒等 Pauli 与非恒等 Pauli 的交叉给 \(2\alpha\beta\)，不同非恒等 Pauli 的反序乘积给 \(-2\beta^2\)。因此
\[
\operatorname{Tr}_{E_1}\mathcal N_p^c(X)
=\mathcal A_\kappa(X):=\kappa X^T+(1-\kappa)\operatorname{Tr}(X)I/2,
\quad \kappa=2\alpha\beta-2\beta^2.
\tag{R4}
\]
对 \(0\le p\le3/4\)，\(\alpha\ge\beta\)，故 \(\kappa\ge0\)，且
\[
1-3\kappa=\alpha^2+9\beta^2-6\alpha\beta=(\alpha-3\beta)^2\ge0.
\tag{R5}
\]
所以 \(0\le\kappa\le1/3\)。此边缘是 entanglement breaking，可不依赖抽象判据而直接证明。令 \(|a,s\rangle\) 为 \(\sigma_a\) 的正负本征态，进行六结果 POVM \(M_{a,s}=|a,s\rangle\langle a,s|/3\)，并制备 \(|a,s\rangle^*\)。Bloch 展开给
\[
\sum_{a,s}\operatorname{Tr}(M_{a,s}X)(|a,s\rangle\langle a,s|)^T
=\frac{X^T+\operatorname{Tr}(X)I}{3}=\mathcal A_{1/3}(X).
\tag{R6}
\]
又 \(\mathcal A_\kappa=3\kappa\mathcal A_{1/3}+(1-3\kappa)\mathcal A_0\)，故对所有输入参考，\(R:E_2\) 可分。其归一化 Choi 为 \(\kappa F/2+(1-\kappa)I_4/4\)，对称与反对称子空间的本征值分别为 \((1+\kappa)/4\)、\((1-3\kappa)/4\)，也独立验证 CP。

## R2. 可分的边缘仍可以贡献广延的条件信息

固定任意 \(n\)-qubit 输入 \(\rho\) 及完整纯化 \(R\)。记 \(I_c(p)=I_c(\rho,\mathcal N_p^{\otimes n})\)，\(q=f(p)\)。纯态 \(RB^nE_1^nE_2^n\) 与条件熵链式法则给
\[
C_p(\rho):=I(R:E_2^n\mid E_1^n)
=I_c(R\rangle E_1^nE_2^n)-I_c(R\rangle E_1^n)
=-I_c(p)-I_c(q)\ge0.
\tag{R7}
\]
因此，只知道 \(R:E_2^n\) 可分不能令 \(C_p\) 为零。取完整物理最大混合态 \(\upsilon=I/2^n\)，Pauli 正交性使 Bob 熵为 \(n\)、环境熵为 \(nh_4(p)\)，所以
\[
C_p(\upsilon)=n[h_4(p)+h_4(f(p))-2].
\tag{R8}
\]
括号在 \(0<p<3/4\) 严格为正，且有显式下界。这里给出 D 分支独立核实的证明，避免把一般熵不确定性的非负性直接升为严格性。

令 \(x=(\alpha,\beta,\beta,\beta)\)，\(y=Hx/2\)，其中 \(H\) 是四阶实对称 Hadamard 矩阵，则
\[
y=\tfrac12(\alpha+3\beta,\alpha-\beta,\alpha-\beta,\alpha-\beta),
\quad x_i^2=w_p(i),\quad y_i^2=w_q(i).
\tag{R9}
\]
设 \(\rho_x=|x\rangle\langle x|\)、\(\sigma_x=\operatorname{diag}(x_i^2)\)，\(\Delta_H\) 为 Hadamard 基去相干。由相互无偏性，\(\Delta_H\sigma_x=I_4/4\)，而 \(\Delta_H\rho_x\) 的谱为 \((1-q,q/3,q/3,q/3)\)。直接展开相对熵，得到
\[
g_{\Delta_H}(\rho_x,\sigma_x)
=D(\rho_x\Vert\sigma_x)-D(\Delta_H\rho_x\Vert\Delta_H\sigma_x)
=h_4(p)+h_4(q)-2.
\]
取 \(m=q/3>0\)、\(A=1-\operatorname{Tr}\sigma_x^2=1-(1-p)^2-p^2/3>0\)。在 Frenkel 的积分中令 \(t=-u\)、\(0<u<m\)，则
\[
\Delta_H[(1+u)\rho_x-u\sigma_x]
\succeq[(1+u)m-u/4]I_4\succ0.
\]
另一方面，以 \(\Pi=I_4-\rho_x\) 检验原矩阵，
\[
\operatorname{Tr}\Pi[(1+u)\rho_x-u\sigma_x]=-uA,
\quad\operatorname{Tr}[(1+u)\rho_x-u\sigma_x]_-\ge uA.
\]
故相对熵数据处理缺陷至少为
\[
\frac1{\ln2}\int_0^m\frac{uA}{u(1+u)^2}\,du
=\frac{Am}{(1+m)\ln2}>0.
\]
因此 R8 的广延系数不仅正，而且在任意声明的紧区间上有可计算的正下界。这里使用 Frenkel, Quantum7,1102(2023), Theorem6 的已有积分表示；矩阵铅笔的估计为本轮独立推导。

对完整 singlet 平坦输入 \(\Omega_n\)，定义 \(c_n=n-\log_2\mathrm{Cat}_{n/2}\)。Round14 的同一物理参考相对熵界 \(0\le D_E,D_B\le c_n\) 在此重新展开为
\[
I_c(p;\Omega_n)=n[1-h_4(p)]+D_E(p)-D_B(p),
\quad |D_E(p)-D_B(p)|\le c_n.
\]
代入 R7 可得全块长、显式误差
\[
|C_p(\Omega_n)-n[h_4(p)+h_4(f(p))-2]|\le2c_n,
\quad c_n\le\log_2[(n+1)(n/2+1)].
\tag{R10}
\]
这精确说明：同族信道闭合并不等于输入信息闭合；被丢弃的一个 entanglement-breaking 边缘依然可能在条件上贡献线性信息。这里的输入不是已认证的原近最优输入，因此 R10 不否定近最优类上的更精细 reduction。

## R3. 任意大经典旗标不能替代所需的量子承载规模

设一个候选 reduction 在 Bob 之前只保留 \(JQ\)，其中 \(J\) 为经典旗标，\(\dim Q\le D\)，之后任意信道产生 \(\widetilde B\)。对任意输入纯化 \(R\)，DPI 给
\[
I_c(R\rangle\widetilde B)\le I_c(R\rangle JQ)
=\sum_jp_j[S(Q_j)-S(RQ_j)]\le\log D.
\tag{R11}
\]
此外，任何真正信道均有 \(I_c\le S(R)\)。令原目标得分为 \(t=2I_c-S(R)\)，则
\[
t\le\min\{S(R),\,2\log D-S(R)\}\le\log D.
\tag{R12}
\]
这个限制与经典旗标有多少值无关。它不是声称每个有用不等式都需要模拟全部条件态，而只是给出“将信道本身因式分解经过小量子记忆”的必要成本。

若该模拟仅近似原输出，满足完整参考下
\[
\tfrac12\|\omega_{RB}-\widetilde\omega_{RB}\|_1\le\varepsilon\le1,
\]
且两态具有同一 \(R\) 边缘，则 Winter, arXiv:1507.07775v6, Lemma2 给
\[
|I_c(\omega)-I_c(\widetilde\omega)|\le
2\varepsilon\log\dim R+(1+\varepsilon)h_2\!\left(\frac\varepsilon{1+\varepsilon}\right)=:v.
\tag{R13}
\]
因此 \(t(\omega)\le t(\widetilde\omega)+2v\le\log D+2v\)。对 \(\dim R\le2^n\)，得到
\[
\frac{t(\omega)}n\le\frac{\log D}n+4\varepsilon+
\frac{2(1+\varepsilon)}n h_2\!\left(\frac\varepsilon{1+\varepsilon}\right).
\tag{R14}
\]
所以，一个能覆盖 \(t\ge cn\) 的近最优类、且 \(\varepsilon_n\to0\) 的信道模拟，必须保留 \(\log D_n\ge cn-o(n)\) 的量子规模。单纯增加经典 sector 历史不能规避该结论。

## R4. 单模低能 CV 极限的适用边界

若 \(Q\) 是 \(L\) 个 bosonic 模式，总平均光子预算为 \(E=\sum_jp_j\operatorname{Tr}(N_{\rm tot}\rho_Q^j)\)，则热态极值、熵的次可加性与 \(g\) 的凹性给
\[
\sum_jp_jS(Q_j)\le Lg(E/L),\qquad
g(x)=(x+1)\log(x+1)-x\log x.
\tag{R15}
\]
为自包含，单模上界由几何分布热态 \(\gamma_E\) 的相对熵非负性得到：\(-\operatorname{Tr}\rho\log\gamma_E=g(E)\)，因此 \(S(\rho)\le g(E)\)。多模先用次可加性，再用凹性均分能量。旗标平均再用一次凹性。

以 R15 代替 R11 的 \(\log D\)，同样得到 \(t\le Lg(E/L)\)，以及带 R13 的近似版本。固定 \(L\)、多项式能量 \(E_n\) 只能承载 \(O(\log n)\) 的该得分，不能统一模拟正线性得分的输入类。固定截断 \(K\) 的单模版本更直接是 \(D=K+1\)。

这与9.30论文的正确用途完全一致：固定激发截断下的 Gaussian 通道可预测并优化特定有限维输入；证明一个正的 coherent information 后，选取足够大但有限的内码长度，再串接外码，可得到正容量的阈值见证。该工作不声称单个固定 cutoff 的极限承载所有正线性 rate 近最优输入。CV 化仍可以用于局部响应不等式、许多模式、增长 cutoff，或分块结构；它需要明确哪些量子信息得以保留以及误差如何累计。

## R5. 对本轮研究路线的含义

B分支的条件熵产生定理恰避开 R12 的模拟障碍：它不把 \(B_{\bar j}\) 压成小态，而给出对任意大辅助系统都一致的量子不等式。A/C 的实际碎片阈值则表明，若确实选择态模拟路线，三个环境碎片后就不能仅保留经典总自旋标签。

仍缺的实质不是再给未知最优值改名，而是利用 singlet 的真实加权多体约束，证明哪些条件信息响应曲线可以同时实现、哪些不能，尤其在原优化者与合法局部重优化之间。这是本轮留下的明确物理难点；R1--R15 本身没有闭合最终 tight rate。
