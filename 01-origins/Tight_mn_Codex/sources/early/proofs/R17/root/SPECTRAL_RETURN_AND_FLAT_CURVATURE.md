# 主控：Petz 回流的完整算子模式与均匀输入的曲率

本节是实际信道的二次型工具，不是容量上界。其表示论输入是文献已有的两行矩形 Kronecker 平方公式；具体应用于本轮真实 Petz 回流和 BKM 曲率的步骤在此逐项推导。全部 log 为 bit，BKM 核的积分采用自然对数。

## S1. 固定对象与引用范围

n=2m，A=M_(n,0) 是完整 singlet，d=dim A=Cat_m，U_pi 为 S_n 在 A 上的不可约实酉表示，形状 (m,m)。K_s 是实际局部退极化限制，R_s 是 kernel/PROOFS.md K17 的 CPTP Petz 回流，P_s=R_s K_s。B 分支 K19 已证明 P_s 保幺、HS 自伴、HS 半正定；K40 以下给出真实小时间导数。

以下引用已知定理，而非宣称新发现：

Manivel, arXiv:0809.3710；Bessenrodt–Bowman, arXiv:1609.03596v1, Proposition 3.3(ii)。定义
\[
\mathscr L_n=\{\lambda\vdash n:\ell(\lambda)\le4,\ \lambda_i\text{ 全偶}\}
\ \cup\ \{\lambda\vdash n:\ell(\lambda)=4,\ \lambda_i\text{ 全奇}\}.
\tag{S1}
\]
则 S_n 的 Kronecker 平方是
\[
[(m,m)]\otimes[(m,m)]=\bigoplus_{\lambda\in\mathscr L_n}[\lambda],
\tag{S2}
\]
每项重数一。这是完整算子空间的表示分解，与物理 Hilbert 空间的总 spin 分支 j 是不同的分解。

## S2. 应用于真实 P_s：多项式数目的算子特征值

实表示自对偶，因此 conjugation 表示 End(A) 的 character 是 chi_(m,m)^2，S2 给
\[
\operatorname{End}(A)=\bigoplus_{\lambda\in\mathscr L_n}\mathcal V_\lambda.
\tag{S3}
\]
每个 V_lambda 的维数 f^lambda 可为指数大。HS 正交投影为
\[
\mathsf P_\lambda(X)=\frac{f^\lambda}{n!}
\sum_{\pi\in S_n}\chi_\lambda(\pi^{-1})U_\pi XU_\pi^*.
\tag{S4}
\]
K_s、均匀输入 omega=I/d 的输出，以及 R_s 均 S_n 协变，故 P_s 与 conjugation 表示交换。由复 Schur 引理和重数一，存在标量
\[
\boxed{P_s=\sum_{\lambda\in\mathscr L_n}\mu_\lambda(s)\mathsf P_\lambda,\qquad0\le\mu_\lambda(s)\le1.}
\tag{S5}
\]
下界由 K19 的 HS 半正定性给出；上界由 P_s 保迹保幺 CP 及 Kadison：
Tr[P_s(X)^*P_s(X)]<=Tr P_s(X^*X)=Tr X^*X。平凡表示由 I 生成，故 mu_(n)=1。

令 p_<=4(k) 为 k 的至多四部分划分数（k<0 时为0）。S1 的偶/奇参数化给
\[
|\mathscr L_n|=p_{\le4}(m)+p_{\le4}(m-2)
\le\binom{m+3}{3}+\binom{m+1}{3}=O(n^3).
\tag{S6}
\]
最后一式由去掉弱降序约束、改数四元非负 composition 得到。S4 的直接实现仍需 factorial 求和；S5/S6 既不声称高效构造全部投影，也不把任意输入态降为多项式维。

## S3. 随机换位初始生成元的完整谱

B 分支从真实单 Pauli 误差与 rest-spin recoupling 推导了
\[
\dot P_0=\frac2{n+4}\sum_{1\le i<j\le n}(\operatorname{Ad}_{U_{(ij)}}-\mathrm{id}).
\tag{S7}
\]
这里仅为 s=0 导数；P_s 不是由此生成元产生的有限时间半群。

中心群代数元素 C=sum_(i<j)(ij) 在 [lambda] 上作用为 content sum
\[
\varkappa_\lambda=\sum_{(a,b)\in\lambda}(b-a)
=\frac12\sum_a\lambda_a(\lambda_a-2a+1).
\tag{S8}
\]
这是标准 S_n 中心 character 恒等式，可由 Jucys–Murphy 元素沿 Young branching 的逐盒本征值 b-a 相加得到。将 S8 应用于 S7 的 conjugation 表示每个不可约块，得到
\[
\boxed{\dot\mu_\lambda(0)
=-\frac2{n+4}\left[\binom n2-\varkappa_\lambda\right].}
\tag{S9}
\]
对于 n>=4，S1 中除 (n) 外最大 content 在 (n-2,2) 达到。理由：content 随 dominance 严格递增（将一盒从较低行移动到更高行时增加 column-row），任意非平凡偶划分受 (n-2,2) 支配；全奇四行划分也受它支配。因此最小非零衰减率是
\[
\boxed{\frac{4(n-1)}{n+4}.}
\tag{S10}
\]
这只是均匀参考 Petz 回流的小时间二次型谱隙，不是实际逻辑信息损失率，也不是 code-adapted decoder 的容量约束。

## S4. 一条全参数反事实检验：有限时间确实不是换位半群

n=4 的 sign 模式为 B K27–K30 的 chiral Y，
\[
\mu_{(1,1,1,1)}(s)=\frac{\lambda^6}{\gamma_0(s)},\quad
\gamma_0(s)=\frac{1+2\lambda^2+5\lambda^4}{8},\quad\lambda=e^{-s}.
\tag{S11}
\]
S9 预测其初始导数 -3；直接微分 S11 也给 -3。然而
\[
\gamma_0(s)-\lambda^3
=\frac{(1-\lambda)^2(5\lambda^2+2\lambda+1)}8>0
\quad(0<\lambda<1),
\]
故 mu_sign(s)<lambda^3=e^(-3s)。若把 S7 错当作整个有限时间的半群生成元，就会得到错误的等号。初始二阶系数也不同：mu_sign''(0)=7，而 e^(-3s) 的二阶导数为9。

## S5. 均匀输入的完整 BKM Hessian 也按这些算子模式对角化

记 omega_B=K_s(I/d)，omega_E=K_s^c(I/d)。对 Hermitian X 定义自然对数 BKM 核
\[
\mathcal T_\rho(X)=\int_0^\infty(\rho+zI)^{-1}X(\rho+zI)^{-1}dz.
\tag{S12}
\]
全部逆都限制在 rho 的支撑内。由于 I/d 在整个 A 上正定，任意 X 的两个输出都位于相应参考的支撑，故积分二次型有限。

实际输出 omega_B 在每个 H_j tensor M_j 块内为标量，且 K_s(X) 具有相同块结构，故两者交换。K17 的 Petz 公式化为
\[
P_s(X)=\frac1dK_s^*(\omega_B^{-1}K_s(X)),
\]
从而
\[
g_{\omega_B}(K_sX)=d\langle X,P_sX\rangle_{HS}.
\tag{S13}
\]
再定义正自伴 superoperator
\[
F_s=\frac1d(K_s^c)^*\mathcal T_{\omega_E}K_s^c.
\tag{S14}
\]
K_s^c 的 S_n 协变及 omega_E 的相应不变性保证 F_s 与 input conjugation 表示交换（canonical Pauli Stinespring 中只是同时置换 Pauli 词）。由 S3，F_s=sum_lambda nu_lambda(s) P_lambda，nu_lambda>=0。

对于任意 traceless Hermitian X、tau_epsilon=I/d+epsilon X，熵 Hessian S''=-g/ln2 给
\[
\boxed{\left.\frac{d^2}{d\epsilon^2}t_{K_s}(\tau_\epsilon)\right|_{\epsilon=0}
=\frac d{\ln2}\sum_{\lambda\ne(n)}
[1-2\mu_\lambda(s)+2\nu_\lambda(s)]\|\mathsf P_\lambda X\|_2^2.}
\tag{S15}
\]
均匀输入的一阶梯度因 S_n 不可约协变性而正比于 I，故在无迹方向驻定。S15 将其二阶必要条件化为 O(n^3) 个 scalar 符号条件；若所有非平凡系数严格负，则有限维 Taylor 定理给严格局部最大。若仅为半负，仍需更高阶检查；本节不声称已高效算出所有 nu_lambda，也不把局部条件当成全局最大性证书。

## S6. 为什么它还不是 tight bound

A 分支独立证明均匀输入的得分是 n[1-2h4(p)]+O(log n)，而原优化可利用非均匀码态。全域 t-凹性甚至在实际模型上有线性反例。因此不能把最优输入平均到 I/d，再只检查 S15。

S3–S15 给的是保留全部算子阶的谱接口；它能检验均匀参考的曲率、识别不同不可约模式，并校准错误半群近似。要进入最终容量结论，还须控制最优态支持上的、依赖输入参考的非交换条件量。投影到最优码空间通常破坏 S_n 不变性，S3 的无重数性质不会自动传递给该投影。

## 可复核证书

verification/verify_kronecker_spectrum.py 用独立 Murnaghan–Nakayama 字符递归和 conjugacy-class 有理求和，核查有限 n 的完整 Kronecker 平方；以 hook-length 维数式核查更大 n 的全维数；另核查 content 最大值与 S10。全 n 定理的证明依赖明确引用的已知 S2，不由有限脚本外推。
