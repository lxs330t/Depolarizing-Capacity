# 从 Rényi 比较失败到单个真实码

2026-12-13 研究附录。本文所有散度用 nat，容量与 hashing 率用 bit。以下为本轮独立推导，尚需外部复核。

## 1　量词与主命题

记 \(N=N_p\) 为总非平凡 Pauli 错误率 \(0<p<1/4\) 的量子比特退极化信道。对任意固定 \(\ell\) 位密度矩阵 \(\rho\)，定义
\[
\pi=I/2^\ell,\quad B=N^{\otimes\ell}(\rho),\quad E=(N^c)^{\otimes\ell}(\rho),\quad
W=\operatorname{diag}(1-p,p/3,p/3,p/3)^{\otimes\ell}.
\]
因 \(E\) 的对角恰为 \(W\)，
\[
(I_c(\rho,N^{\otimes\ell})-\ell R_h(p))\ln2
=D(E\Vert W)-D(B\Vert\pi).
\]
对 \(1<\alpha\le2\)，令
\[
 Z_\alpha(A\Vert T)=\operatorname{Tr}\left(T^{(1-\alpha)/(2\alpha)} A T^{(1-\alpha)/(2\alpha)}\right)^\alpha,\qquad
 d_\alpha(A\Vert T)=\frac{\ln Z_\alpha(A\Vert T)}{\alpha-1}.
\]
即 sandwiched Rényi 散度。\(T\) 只需在目标支撑上正定。

**命题。** 下列条件等价。

1. \(Q(N)=R_h(p)\)。
2. 对任意 \(\ell,\rho\) 和所有 \(1<\alpha<2\)，有 \(d_\alpha(E\Vert W)\le d_\alpha(B\Vert\pi)\)。
3. 对任意 \(\ell,\rho\)，任取一个预先固定的趋于 1 的阶数序列 \(\alpha_j>1\)，对全部充分大的 \(j\) 有同一比较。

第二条是对同一输入、同一基准的全阶比较。它仅比较完全混合输入基准，不能加强为对所有基准的 less noisy。第三条按 \(\alpha\downarrow1\) 连续性推出每个有限块满足 hashing 上界，取上确界给第一条。第二条当然推出第三条。关键是第一条推出第二条，下节给出构造性证明。

## 2　显式的有限块放大

若某个 \(\ell,\rho,1<\alpha<2\) 满足
\[
\gamma=d_\alpha(E\Vert W)-d_\alpha(B\Vert\pi)>0,
\]
取任意满足 \(k\gamma>\ln(\ell k+1)\) 的正整数 \(k\)。则存在 \(t>0\)，使真实输入
\[
\sigma_t=\frac{\pi^{\otimes k}+t\rho^{\otimes k}}{1+t}
\]
在 \(\ell k\) 位严格超过 hashing。下述做法对任何这样的 \(k\) 给出定量下界。可从 \(k=1\) 开始每次加倍检测，有限步必停。

**证明。** 按 \(W_k=W^{\otimes k}\) 的谱块对 \(E_k=E^{\otimes k}\) 做 pinching，记结果为 \(\bar E_k\)。谱块数 \(v\le\ell k+1\)，因为四元 Pauli 概率只取两值。令
\[
X=W_k^{-1}\bar E_k,\qquad Y=(\pi^{\otimes k})^{-1}B^{\otimes k},\qquad F(z)=(1+z)\ln(1+z)-z.
\]
各对相乘的算符对易。由相对熵数据处理与 \(\operatorname{Tr} W_k X=\operatorname{Tr}\pi^{\otimes k}Y=1\)，
\[
(1+t)\Delta(\sigma_t)
\ge H(t):=\operatorname{Tr}W_k F(tX)-\operatorname{Tr}\pi^{\otimes k}F(tY),
\quad \Delta=(I_c-\ell k R_h)\ln 2 .
\tag{1}
\]
设 \(A=W_k^{(1-\alpha)/(2\alpha)} E_k W_k^{(1-\alpha)/(2\alpha)}\)，\(\bar A\) 为其谱块压缩。pinching 不等式给 \(A\le v\bar A\)。用 \(x^{\alpha-1}\) 算子单调性及迹的块对角性，
\[
\operatorname{Tr} A^\alpha
\le v^{\alpha-1}\operatorname{Tr} A\bar A^{\alpha-1}
=v^{\alpha-1}\operatorname{Tr}\bar A^\alpha.
\]
因此
\[
\operatorname{Tr}W_k X^\alpha-\operatorname{Tr}\pi^{\otimes k}Y^\alpha
\ge L:=\frac{Z_\alpha(E\Vert W)^k}{v^{\alpha-1}}-Z_\alpha(B\Vert\pi)^k>0 .
\tag{2}
\]
对标量 \(x\ge0\)，两次分部积分给
\[
 \int_0^\infty\!t^{-1-\alpha}F(tx)\,dt
 = C_\alpha x^\alpha,\qquad
 C_\alpha=\frac{\pi_{\rm circ}}{\alpha(\alpha-1)\sin(\pi_{\rm circ}(\alpha-1))}.
\]
这里 \(\pi_{\rm circ}=3.14159\ldots\)。由 (1)、(2)，
\[
\int_0^\infty H(t)t^{-1-\alpha}\,dt\ge C_\alpha L>0 .
\]
故有某个真实输入严格超过 hashing。pinching 只是针对环境散度下界的证明操作，码无需实施这种操作。

**显式增益。** 记 \(Z_2=Z_2(E\Vert W)\)。由 \(F(z)\le z^2/2\) 和 Hilbert–Schmidt 投影收缩，
\[
H(t)\le t^2 Z_2^k/2.
\]
可取
\[
u=\left[\frac{(2-\alpha)C_\alpha L}{Z_2^k}\right]^{1/(2-\alpha)},\qquad
J_\alpha(u)=\frac{u^{-\alpha}}{\alpha}+\frac{u^{1-\alpha}}{\alpha-1}.
\]
则去掉 \(0<t<u\) 的正积分损失至多 \(C_\alpha L/2\)。又 \(J_\alpha(u)=\int_u^\infty(1+t)t^{-1-\alpha}dt\)，所以
\[
\boxed{\displaystyle
Q(N)-R_h(p)\ge\frac{C_\alpha L}{2\ell k\ln2\,J_\alpha(u)}.}
\tag{3}
\]
若要写出具体输入，取 \(t\) 从 \([u,\infty)\) 上密度 \((1+t)t^{-1-\alpha}/J_\alpha(u)\) 抽取，平均净收益达到这个下界。也可在正有理数上枚举，严格正性和连续性保证遇到证书，只需证明严格超额便可停止。

## 3　为什么二阶精确等号提供了额外测试

令 \(\eta=1-4p/3,\ \nu=2\sqrt{(1-p)p/3}+2p/3\)。对 Hermitian Pauli 字 \(P\)，记 \(c_P=\operatorname{Tr}\rho P\)。由环境的 Pauli Gram 表示，固定错误差 \(P\) 时几何均值的求和为 \(\nu^{|P|}\)。Bloch 收缩在 Bob 端给 \(\eta^{2|P|}\)，所以
\[
Z_2(E\Vert W)=\sum_P\nu^{|P|} c_P^2,\qquad
Z_2(B\Vert\pi)=\sum_P\eta^{2|P|}c_P^2.
\tag{4}
\]
在 \(\nu=\eta^2\) 的唯一根 \(p_\times\)，二端二阶量对**每个物理输入**相等。设 \(\psi_E(\alpha)=\ln Z_\alpha(E\Vert W)\)，Bob 同理。若 \(Q=R_h\) 则必须有
\[
\psi'_E(2)\ge\psi'_B(2).
\]
若不等号反向且严格，则在某个 \(\alpha<2\) 必有超额，(3) 得出一个有限块反例。连续性还将反例推广至略小于 \(p_\times\) 的噪声。

令 \(S=T^{-1/4}AT^{-1/4}\), \(\widehat A=S^2/\operatorname{Tr}S^2\)。在正谱支撑上求导，得到
\[
\left.\frac{d}{d\alpha}\ln Z_\alpha(A\Vert T)\right|_2
=\frac12\left[D(\widehat A\Vert T)+\ln Z_2(A\Vert T)\right].
\tag{5}
\]
验证时令 \(S_s=T^{(1-s)/(2s)}AT^{(1-s)/(2s)}\)，有 \(S'_s=-\{S_s,\ln T\}/(2s^2)\)。对 \(\operatorname{Tr}S_s^s\) 用迹循环性即得。故在根处，必要条件是
\[
\boxed{D(\widehat E\Vert W)\ge D(\widehat B\Vert\pi).}
\]
这是对平方后重新归一化的输出态的另一方向比较。它只是一条局域于阶数 2 的必要条件。直接比较 \(Z_2\) 或一阶导数尚不足以推出全阶。

## 4　接回其他噪声

若 \(p>p_\times\)，(4) 对任一非完全混合输入有严格反向差，由连续性选 \(\alpha<2\) 即得到严格正增益。特别地，只用单量子比特纯输入就够了。对 \(w=1-p,\ q=p/3\)，其两端为
\[
 Z_\alpha(E\Vert W)=(w^{1/\alpha}+q^{1/\alpha})^\alpha+2^\alpha q,\quad
 Z_\alpha(B\Vert\pi)=\tfrac12[(1+\eta)^\alpha+(1-\eta)^\alpha].
\]
因此区间上端可以由与单条长校验不同的机制给出，采用的输入是完全混合态和一条纯乘积尖峰的混合。这个证明在 \(p_\times\) 只取得二阶等号。不能据此认定该处就是一般编码的首次超额点。

附录《量子凸分裂和随机码的熵指数》给出另一种构造及更强的渐近速率结果。这里的 (3) 独立于其结论。
