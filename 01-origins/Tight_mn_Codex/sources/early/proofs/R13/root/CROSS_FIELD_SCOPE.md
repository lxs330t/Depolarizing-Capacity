# 跨领域工具的最后核查：哪些转换保留目标

本节给出工具适用范围和一个与 CV 化直接相关的精确检验。它不新增容量上界。

## X1. 完全有界多指标范数：有用的新工具，尚缺目标字典

Fawzi--Kochanowski--Rouze--Van Himbeeck,
*Additivity and Chain Rules for Quantum Entropies via Multi-index Schatten Norms*,
https://arxiv.org/html/2502.01611v2 ，Theorems 4.7、4.11、4.16 及 Corollaries 4.6、4.9，证明了相关完全有界范数的乘法性，以及带任意量子辅助系统和特定线性约束的优化 sandwiched 条件 Rényi 熵可加性。这里的辅助系统必须保留在公式中。

本轮没有找到把
\[
2S(B)-2S(E)-S(A)
\]
在**同一个完整输入纯化**下的优化，等价地写成该文一个已满足全部前提的范数优化的字典。不能把输出条件熵优化中的辅助系统删掉，再把所剩量识别为 $a_n$。C 的量子条件分数反例和擦除通道基准说明这类目标替换会改变问题。

另一方面，B 的 BS 障碍针对 maximal divergence 和固定边缘比较，**并未排除**该文 sandwiched Rényi / operator-valued Schatten 工具。若下一步使用它，应直接展示：输入域、辅助系统、正负熵系数、$\alpha\to1$ 极限以及相对于真正 $t$ 的比较误差。当前只将其记录为值得进一步研究的工具，没有导入一个未经证明的 tight 结论。

## X2. 只保留集体模式会把本题变成常值信道

该结论解释为什么 CV 化必须分辨全部 singlet 重数，而不能只保留总自旋或置换平均后的变量。

令 $U_\pi^A$ 是 $S_n$ 在 $A_n=M_{n,0}$ 上的不可约 Specht 作用，$U_\pi^B$ 为物理输出上的置换。定义对应 twirl
\[
\mathcal T_A(X)=\frac1{n!}\sum_\pi U_\pi^A X(U_\pi^A)^\dagger,\quad
\mathcal T_B(Y)=\frac1{n!}\sum_\pi U_\pi^B Y(U_\pi^B)^\dagger.
\]
由 Schur 引理和通道协变性，
\[
\mathcal T_A(\tau)=I_{d_n}/d_n=\Omega_n,\qquad
\boxed{\mathcal T_B\circ K_{n,p}(\tau)=K_{n,p}(\Omega_n).} \tag{X1}
\]
因此任何仅依赖置换 twirl 后输出的转换 $C_n$ 都满足
\[
C_n\circ K_{n,p}(\tau)=C_n(K_{n,p}(\Omega_n)),
\]
是输入无关的 replacement channel。这样的有效模型对传输未知量子态的容量为零。

特别，总自旋 $J_x,J_y,J_z$ 的多项式均与全部物理置换对易；其统计属于上述不可分辨输入的集体信息。在 singlet 输入上 $J_\alpha V_n=0$。一个只从这类集体可观测量建立的 Gaussian/CV 模型，没有保留指数维的重数自由度。该结论不针对包含其他、能分辨重数的 CV 编码。

错误转换的近似代价也能严格量化。设某有效模型已经是 replacement channel，后续接任意合法确定性解码到一个 $D$ 维目标输入，仍是 replacement channel $\mathcal R_\sigma$。以 $D$ 维最大纠缠态测试，理想输出为 $\Phi_D$，实际为 $I_R/D\otimes\sigma$，其与 $\Phi_D$ 的重叠为
\[
\operatorname{Tr}\left[\Phi_D(I_R/D\otimes\sigma)\right]=1/D^2.
\]
故
\[
\frac12\|\Phi_D-I_R/D\otimes\sigma\|_1\ge1-1/D^2,\qquad
\frac12\|\operatorname{id}_D-\mathcal R_\sigma\|_\diamond
\ge1-1/D^2.                                             \tag{X2}
\]
当 $D$ 随块长增长时，误差趋向一，而不是零。结合 D/B 在实际连续低噪声区间的正率编码，(X1) 类型模型不可能以 vanishing operational error 描述那些编码。

(X1) 使用的不可约性正是 C18--C20；不是新增关于某种未指定 CV 方法的普适不可能性结论。它只排除一个明确的丢重数转换。真正的函数—表示—算子迁移应保留 $M_{n,0}$ 的逻辑算子、全部噪声压缩，以及 BKM 对数权重；这一要求比总自旋的中心极限图像更强。

## X3. 文献中的 Gaussian 因子化为什么值得借鉴，为什么尚不能导入

Geng--Nair, https://arxiv.org/html/1202.0097v1 ，Section 2 的倍增、旋转与上凹包络方法，研究极值分布在可控变换下的因子化。这个研究策略适合本题的“近最优输入 + 有限重编码”视角。然而其经典条件分布仍是合法局部输入；量子输出条件化后不自动具有这项性质。C28--C29 给出实际 Kn 的线性条件得分超越，C 第二遍则把需要支付的量明确为 $\Lambda-c_1-c_2$ 与 $J_0$。

Berta--Sutter--Walter, https://arxiv.org/html/1909.02383v3 ，Section II.3 也明确说明一般量子 Brascamp--Lieb 数据不自动张量化。De Palma--Trevisan, https://arxiv.org/html/2105.05627v2 ，Theorem 1 则是在特定 bosonic quadrature 数据、正系数和能量/有限熵条件下的量子记忆定理。不能仅凭“条件熵”或“Gaussian”名称把本题带符号、任意码输入的目标归入其中。

本轮的可操作判断是：保留这些跨领域工具；下一步只接受具有精确目标字典与显式比较代价的迁移。没有找到字典时，工具相关性应标作启发，而非已经完成的证明。

