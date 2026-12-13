# A 对 B 核心公式的独立代数审查

审查对象：`../entropy/PROOFS.md` 的真实互补分解、谱地板抽取、混态完整参考 Pauli 字典和 BKM 积分。此为内部交叉审查，不是外部同行评审。

结论：在文中固定的向量化约定、$0<p\le1/4$、全部 Pauli 权重为正的条件下，下列公式代数核查通过。

1. **(B7)--(B11)。** 用 $M_{P,(a,b)}=F_P(b,a)$ 逐项相乘，$K^c(\tau)=M(\tau\otimes I)M^\dagger$，这里输入确实不转置。$M^\dagger M=J_K^T$ 与该定义一致，Pauli 完备性给 $M^\dagger M\ge 2^L(p/3)^L I=\beta I$。因此真实环境秩恰为 $2^L\operatorname{rank}\tau$，非零谱地板至少 $\beta\lambda_{\min}^+(\tau)$。TP 边缘 $\operatorname{Tr}_B M^\dagger M=I_A$ 消去支持旋转导数中不必要的维数因子。

2. **(B16)--(B20)。** 以 $B_\sigma$ 为共同参考展开 Donald 恒等式，得到 $\chi_B=\lambda D(B_v\Vert B_\sigma)-D(B_\tau\Vert B_\sigma)$。$B_\sigma\ge\beta I$ 给 $\chi_B\le\lambda\log(1/\beta)$。正交输入的 Holevo 项恰为 $h_2(\lambda)$，环境项只用非负性；所以删去 $\lambda\le2^{t(\tau)}\beta^2$ 的正特征分量严格改进。严格性来自 $h_2(\lambda)>\lambda\log(1/\lambda)$。算法可以有限次终止，且没有用全局最优化 oracle。

3. **(B33)--(B35)。** 对 $|\psi_\tau\rangle=\sum_a|a\rangle\sqrt\tau|a\rangle$，环境 $(P,Q)$ 分块的参考 $(a,c)$ 元素是 $[\sqrt\tau F_Q^\dagger F_P\sqrt\tau]_{ca}$，故完整参考块确实转置。与 (B7) 的无转置输入不冲突。

4. **(B37)--(B39)。** Pauli Parseval 给 Bob 因子 $1/d_B$；环境矩阵单位正交，差分权重是两次真实错误之积，无额外 $d_B$。设 $A_U=W^\dagger UW$、$c_U=\operatorname{Tr}\tau A_U$。三项精确求和为

\[
\sum_U\operatorname{Tr}(\tau A_U\tau A_U)=d_B,
\quad\sum_U c_U\operatorname{Tr}(\tau^2A_U)=d_B\operatorname{Tr}\tau^3,
\quad\sum_U c_U^2=d_B\operatorname{Tr}\tau^2.
\]

故中心化平方和是 $d_B[1-2\operatorname{Tr}\tau^3+(\operatorname{Tr}\tau^2)^2]$。平坦时准确恢复上轮的 $D^{-2}$ 因子，没有把混态参考换成谱标签。

5. **(B41)--(B45)。** 自然对数二阶导数积分必须整体除以 $\ln2$，原文正确。若 $X\ge c\sigma$，由 resolvent 的 Kronecker 阶与齐次性，$g_X(Z)\le c^{-1}g_\sigma(Z)$；沿线 $X_s\ge(1-s)\sigma$，积分中的 $(1-s)$ 恰好抵消。于是 (B42) 是正确但可能很弱的泄漏上界，不可反向用作所需泄漏下界。三项 Hessian 的符号与本分支 (A23) 完全一致。

实质限制同意原文：谱地板仍随块长指数小，而平坦码通常远高于它。没有任何一项审查把正规化定理提升为外部局部补偿或最终容量尾界。
