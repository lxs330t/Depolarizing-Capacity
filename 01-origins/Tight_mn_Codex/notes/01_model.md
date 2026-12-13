# 1　原问题与有效尾

设 \(\Phi_2\) 为归一化 Bell 态，\(\mathrm{Ad}_U(\xi)=U\xi U^\dagger\)。每份资源及退极化信道为
\[
\rho_p=(\mathrm{id}\otimes\mathcal N_p)(\Phi_2),\qquad
\mathcal N_p=(1-p)\mathrm{id}+\tfrac p3\!\sum_{a=X,Y,Z}\mathrm{Ad}_a .
\]
\(p\) 为非恒等 Pauli 总概率；Bloch 向量乘数为 \(1-4p/3\)。用 \(N\) 表示原方案使用的资源份数，以 \(n\) 表示下文的偶数分析块长。所有熵和 \(\log\) 都以 2 为底，\(\ln\) 表示自然对数。操作目标为
\[
\mathsf R_\to(p)=\sup\left\{\liminf_{N\to\infty}\frac{m_N}{N}:
\tfrac12\|\Lambda_N^\to(\rho_p^{\otimes N})-\Phi_2^{\otimes m_N}\|_1\longrightarrow0\right\}.
\]
这里 \(\Lambda_N^\to\) 为 Alice 向 Bob 单向 LOCC，误差约束作用于整个输出。Bell 传态用一次 Choi 资源和正向经典消息模拟一次 Pauli 信道；反向用一次信道制备一份 Choi 态。结合正向经典辅助不提高量子容量，得到 \(\mathsf R_\to=D_\to(\rho_p)=Q(\mathcal N_p)\)。一般固定 \(0<p<1/4\) 是本包的主要问题。\(p=0\) 时率为 1，\(1/4\le p\le1\) 时率为 0；有限长度增益为零与容量为零是两个问题。历史物理模型和操作规约见 [早期总纲 §§1–3](../sources/early/MASTER_RESEARCH_NOTE.md) 与 [R52 式 (1)–(4)](../sources/rounds/R52.pdf)。

## 量和域

| 符号 | 定义与作用 |
|---|---|
| \(A_n,V_n,d_n\) | \(A_n=\mathrm{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n})\)，\(V_n\) 是到物理 qubit 的包含映射，\(d_n=\binom{n}{n/2}/(n/2+1)\)。取完整 singlet 重数空间。 |
| \(K_n,T\) | \(K_n=\mathcal N_p^{\otimes n}\circ\mathrm{Ad}_{V_n}\)，\(T=K_n^{\otimes2}\)；\(A_n^{\otimes2}\) 嵌入 \(A_{2n}\)，两个优化域不同。 |
| \(R,B,E\) | 原输入任一纯化的参考、Bob 输出、完整 Stinespring 环境；局部参考依局部输入重取。 |
| \(I_c,\ell,t\) | \(I_c=S(B)-S(E)\)，\(\ell_N(\xi)=I(R:E)=S(\xi)-I_c\)，\(t_N(\xi)=2I_c-S(\xi)=S(\xi)-2\ell_N(\xi)\)。等式来自 \(RBE\) 纯。 |
| \(a_n,b_n,q_n\) | 对全部混合输入分别最大化 \(t_{K_n},t_{K_n^{\otimes2}},t_{K_n^{\otimes4}}\)。 |
| \(G_n,\lambda_n\) | \(G_n=b_n-2a_n\ge0\)，\(\lambda_n=a_{2n}-b_n\ge0\)。第一式取乘积输入，第二式用子域嵌入。 |
| \(T_f(n)\) | \(\sum_{j\ge0} f(2^jn)/(2^{j+1}n)\)。有效尾指给定 \(n\) 可计算一个趋零上界，最好给出常数和模量。 |
| \(\tau=P/s,\ell_\tau\) | 所有秩的归一化投影中，使双块 \(t_T\) 最大的任何一个；\(\ell_\tau=\ell_T(\tau)\)。它可与全部混合态优化器不同。 |

## 已接通的容量接口

有限求和逐项给出
\[
\frac{a_{2^Jn}}{2^Jn}-\frac{a_n}{n}=
\sum_{j=0}^{J-1}\frac{G_{2^jn}+\lambda_{2^jn}}{2^{j+1}n}.
\tag{1}
\]
项目先用完整 singlet 的容量保持编码和同块长比较证明左端第一项沿此序列趋于 \(Q(\mathcal N_p)\)；单靠空间维数不能推导该步。[早期 R03](../sources/early/printed/R03.pdf)；[R46 式 (R46.15)–(R46.37) 和附录 B](../sources/rounds/R46.pdf)

令 \(A_m^{\rm phys}=\max_\xi t_{\mathcal N_p^{\otimes m}}(\xi)\)。R46 的同长度比较为
\[
0\le A_n^{\rm phys}-a_n\le E_n,\qquad
0\le A_{2n}^{\rm phys}-b_n\le2E_n,\qquad
E_n=\min\!\left(n,14\min\{n/2,\lceil\sqrt{2n\ln(n+1)}\rceil\}+6+12\log(n+1)\right).
\]
因为 \(a_{2n}\le A_{2n}^{\rm phys}\)，有 \(\lambda_n\le2E_n\)。举例，令 \(r=2^{-1/2}\)，由 \(\ln(2^jn+1)\le\ln(n+1)+j\ln2\)、\(\sqrt{x+y}\le\sqrt x+\sqrt y\)、\(\sqrt j\le j\) 得
\[
T_\lambda(n)\le
\frac{14\sqrt2}{\sqrt n}\left(\frac{\sqrt{\ln(n+1)}}{1-r}
 +\frac{\sqrt{\ln2}\,r}{(1-r)^2}\right)
+\frac{40+24(\log(n+1)+1)}{n}.
\tag{2}
\]
这里用了 \(2E_m\le28\sqrt{2m\ln(m+1)}+40+24\log(m+1)\)。这是一条便于复用的宽松上界。

对同一信道取最高分平坦根，调和平坦化给
\[
b_n=t_T(\tau)+\epsilon_b,\quad 0\le\epsilon_b\le\omega_{d_n^2},
\qquad \omega_d=\log\sum_{k=1}^d k^{-1}.
\]
由 \(\sum_{k\le d}k^{-1}\le1+\ln d\)、\(d_n\le2^n\) 及几何求和，
\(T_{\omega_{d_\bullet^2}}(n)\le[\log(1+2n\ln2)+1]/n\)。
单、双平坦根的完整泄漏另有界 \(\mathcal B(n),\mathcal B(2n)\) 及显式尾；如调用，使用 [R46 式 (R46.7)–(R46.13)](../sources/rounds/R46.pdf) 的常数。以下主线保留 \(-\ell_\tau\) 作为信用，无须先把它换成绝对误差。

因此，只要能对每个尺度的一个实际最优平坦根，从单块可行输入构造 \(L(\tau)\le a_n\)，并证明
\[
\tfrac12\log s-\ell_\tau-L(\tau)\le u(n),\qquad T_u(n)\le U(n)\longrightarrow0,
\]
便有
\[
0\le\mathsf R_\to(p)-a_n/n
\le 2U(n)+[\log(1+2n\ln2)+1]/n+T_\lambda(n).
\tag{3}
\]
逐步取 \(G_n=t_T(\tau)+\epsilon_b-2a_n\le2u(n)+\omega_{d_n^2}\)，代回 (1) 即证。式 (3) 给有效正则化误差；数值到指定精度还要认证该有限块 \(a_n\) 的上下界。单有 \(u(n)=o(n)\) 并不能估算上述级数，例如 \(u(n)=n/\log(n+1)\)。

历史 \(p=1/5\) 的 \(7/187500000000<\mathsf R_\to(1/5)<0.09718439115\) 可作量纲校准。[R37 的 750 输入更正](../sources/rounds/R37.pdf) 与 [首轮和第二轮数值账本](../sources/early/NUMERICAL_RESULTS.md)。它是历史项目区间，不能由本包的小块实验改写；求一般 \(p\) 的有效尾也不以这个点为前提。
