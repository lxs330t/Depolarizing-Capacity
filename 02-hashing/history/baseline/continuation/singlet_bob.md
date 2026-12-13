# 同一个 singlet 根的 Bob 可以接近哪个参考态

令偶数 \(n\ge2\)，\(A_n\) 为 \(n\) 个 qubit 的完整自旋零域，\(d_n=\binom n{n/2}/(1+n/2)\)，\(\omega_n=P_{A_n}/d_n\)，\(\pi_n=I/2^n\)。定义同长度的真实参考
\[
 \beta_n=N_p^{\otimes n}(\omega_n),\qquad E^*_n=(N_p^c)^{\otimes n}(\omega_n).
\]
\(h\) 个原块允许任意相关、任意根秩、所有平局。以下结论区分两个域：任意物理位置的编码可在逼近最优率时使 Bob 整块指数接近 \(\pi\)；在给定 singlet 域，连完全混合的 singlet 输入本身也留下可测的自旋信号。

## 1　原根到物理全混合态的精确最小半迹距

令 \(m\) 为实测 \(z\) 磁量子数，\(j\) 为实测总自旋，整系综不舍弃任何结果。每个 singlet 输入在计算基恰有 \(n/2\) 个 1。噪声使各位独立以概率 \(u=2p/3\) 翻转测量比特，所以所有 singlet 输入的 \(m\) 定律均为两个独立 \(\operatorname{Bin}(n/2,u)\) 的差。其概率 \(b_m\) 是
\[
 [z^m]\{u(1-u)z^{-1}+[1-2u(1-u)]+u(1-u)z\}^{n/2}.
\]
所有这些 Bob 态皆整体 \(\mathrm{SU}(2)\) 不变。给定自旋 \(j\)，磁量子数在 \(-j,\ldots,j\) 上均匀，因而
\[
 b(j)=\Pr(J=j)=(2j+1)(b_j-b_{j+1}). \tag{1}
\]
物理全混合 \(\pi_n\) 的 \(j\) 分布 \(u_n(j)\) 由相同表达式取翻转概率 \(1/2\) 得到。

**命题 1。** 对 \(h=1,2,\ldots\)，有精确的有限长度式
\[
 \min_{\rho:\,\operatorname{supp}\rho\subseteq A_n^{\otimes h}}
 \frac12\|N_p^{\otimes hn}(\rho)-\pi_{hn}\|_1
 =\frac12\left\|b^{\otimes h}-u_n^{\otimes h}\right\|_1 .                 \tag{2}
\]
证明可直接将输入按每块全体物理置换平均。排列群在每个 singlet 重数空间上不可约，平均后正好 \(\omega_n^{\otimes h}\)。这个物理平均与噪声可交换且保留 \(\pi_{hn}\)，故其半迹距为全域最小值。平均态的每块输出同时与置换群及整体 \(\mathrm{SU}(2)\) 对易，因此在各完整自旋扇区上为标量，半迹距就是自旋分布的经典距离。另一个读法是各块自旋测量的效应经真正信道回拉、压缩至 \(A_n\) 后全为标量，故任一相关输入上这些特定测量的结局都有同一个乘积分布。这只证明此仪器的统计量，不要求编码或根的两侧独立。

在 \(p=.10\) 精确整数卷积为每偶数一对 \((14,197,14)/225\)，理想项为 \((1,2,1)/4\)。表中 \(h=2\) 的 \(n\) 是每一侧长度。全部是对最优根也成立的原域下界。

| \(n\) | 单块最小半迹距 | 双块最小半迹距 |
|---:|---:|---:|
| 128 | 0.57017256001689… | 0.74739798931012… |
| 256 | 0.57207452202764… | 0.75020276965931… |

**渐近下界。** 令 \(\eta=1-4p/3\)，\(c=1-\eta^2=4u(1-u)\)。对每个固定 \(p>0\)，\(2m/\sqrt n\) 的方差为 \(c\)，有正态极限。其格点质量在 \(2m/\sqrt n\to x\) 时为 \((2/\sqrt n)g_c(x)+o(1/\sqrt n)\)，其中 \(g_c\) 是方差 \(c\) 的正态密度：对上述有限支撑且跨度一的独立同分布差分作 Fourier 反演，零点附近的核展开为 \(1-u(1-u)t^2+O(t^4)\)，离开零点后模在紧集上严格小于一，变换 \(t\sqrt n\) 并用高斯控制可得。将 (1) 在 \(0\le j\le L\) 相加，等于 \(\Pr(|m|\le L)-(2L+1)b_{L+1}\)。故 \(2J/\sqrt n\) 极限为 \(\sqrt c\,\chi_3\)；对 \(\pi_n\) 对应为 \(\chi_3\)。对 \(h\) 个块直接检验 \(\sum_i(2J_i/\sqrt n)^2\) 是否不超过 \(x_h^2=-3hc\ln c/(1-c)\)，得到
\[
 \liminf_{n\to\infty,\,2\mid n}\ \min_\rho\frac12\|B_\rho-\pi_{hn}\|_1
 \ \ge\Pr(\chi_{3h}\le x_h/\sqrt c)-\Pr(\chi_{3h}\le x_h).                  \tag{3}
\]
试点 \(c=56/225\)，右边单块约为 \(0.574238\)，双块约为 \(0.752657\)。所有 \(p\in[0,.10]\) 的有限长度最小距离均不小于试点对应值，因为串接更多退极化噪声将 \(N_p\) 变为 \(N_{.10}\) 并保持 \(\pi\)。由此也得到整个区间一致的渐近下界。

## 2　换到可实现的参考，原 \(G_n\) 的常数恰好相消

**命题 2。** 对每个原域输入 \(\rho\)，用 \(B,E\) 表示它的真实输出，写 \(w_n=(N_p^c)^{\otimes n}(\pi_n)\)，有
\[
 \begin{aligned}
 D(B\Vert\pi_{hn})&=D(B\Vert\beta_n^{\otimes h})+hD(\beta_n\Vert\pi_n),\\
 D(E\Vert w_{hn})&=D(E\Vert(E^*_n)^{\otimes h})+hD(E^*_n\Vert w_n).
 \end{aligned}                                                            \tag{4}
\]
各块排列平均在输入上给 \(\omega_n^{\otimes h}\)，在输出上酉平均，保持相应比较参考。对数参考的线性期望在平均前后相等，展开相对熵即得；各个支撑都由平均态支配。令
\[
 V_h(\rho)=2D(E\Vert(E^*_n)^{\otimes h})-2D(B\Vert\beta_n^{\otimes h})-S(\rho).
\]
原 \(t_{K_n^{\otimes h}}(\rho)=2h I_c(\omega_n)+V_h(\rho)\)。因此原单块差精确为
\[
 \boxed{G_n=\max_{\rho\ {\rm on}\ A_n^{\otimes2}}V_2(\rho)
              -2\max_{\rho\ {\rm on}\ A_n}V_1(\rho).}                     \tag{5}
\]
常数对同一切割的原最优态、平坦子优化以及同一侧全部竞争态同样相消。分数取负的分支也保留在此式中。集中假设若改以 \(\beta_n\) 为基准，对实际最优根是否成立仍需独立证明。

## 3　两种真实参考的熵成本都有常数上界

对 \(0<c\le1\) 定义 \(K(c)=\log_2[\pi^{5/2}/(2c^{3/2})]\)，此处 \(\pi\) 是圆周率。对 \(0<p<1/4\)、任何偶数 \(n\ge2\)，有
\[
 D(\beta_n\Vert\pi_n)\le K(1-\eta^2),\qquad
 D(E^*_n\Vert w_n)\le K(1-\nu^2),\quad
 \nu=2\sqrt{p(1-p)/3}+2p/3.                                               \tag{6}
\]
这两项也都不超过 \(n-\log_2d_n\)，由输入相对熵的数据处理即得。

**证明。** 记 \(N_\gamma\) 为 Bloch 向量乘 \(\gamma\) 的信道。Haar 投影公式 \(P_{A_n}=\int U^{\otimes n}dU\) 与
\[
 U=\cos\theta I+i\sin\theta\,{\bf v}\cdot\boldsymbol{\sigma},\quad
 N_\gamma(U)=rV,\quad V\in\mathrm{SU}(2),\quad
 r^2=1-(1-\gamma^2)\sin^2\theta
\]
给出
\[
 2^n\|N_\gamma^{\otimes n}(\omega_n)\|_\infty
  =\frac{A_n(1-\gamma^2)}{d_n/2^n},\qquad
 A_n(c)=\frac2\pi\int_0^\pi\sin^2\theta(1-c\sin^2\theta)^{n/2}\,d\theta.
\]
范数上界由三角不等式，等号由 \(V^{\otimes n}\) 在每个 singlet 向量上均为恒等得到。积分分母 \(d_n/2^n=A_n(1)\)。在 \([0,\pi/2]\) 用 \(2\theta/\pi\le\sin\theta\le\theta\) 及 \(1-x\le e^{-x}\)，得 \(A_n(c)\le\pi^{5/2}/(2cn)^{3/2}\)。用中心二项式归纳下界 \(\binom{2m}m/4^m\ge1/(2\sqrt m)\) 与 \(m=n/2\) 得 \(d_n/2^n\ge1/(\sqrt2\,n^{3/2})\)。最大似然比取对数即得 (6) 第一式。对环境取原 Gram 的二阶夹心 Rényi 上界，等于
\(\log_2[2^n\operatorname{Tr}(N_{\sqrt\nu}^{\otimes n}(\omega_n)^2)]\)；因 Pauli 通道对 Hilbert–Schmidt 内积自伴，这个迹的内括号精确等于
\[
 2^n\operatorname{Tr}\big[\omega_n N_\nu^{\otimes n}(\omega_n)\big]
 =A_n(1-\nu^2)/A_n(1).
\]
最后一步使用上面证明过的 singlet 本征值等于算子范数，故得到 (6) 的较强版本。[完整 Gram 的 Pauli 展开](subset_entropy.md)

在固定 \(p>0\)，若在归一化核心差以外另计算一次每尺度的单块参考偏差 \(\Delta_m=I_c(\omega_m)-mR_h\)，令 \(L_p=\max\{K(1-\eta^2),K(1-\nu^2)\}\)，则
\[
 \sum_{j\ge0}\frac{|\Delta_{2^jn}|}{2^{j+1}n}\le L_p/n.
\]
这仅是参考偏差的尾；(5) 中根本无需付它。常数在任意 \([p_0,.10]\)、\(p_0>0\) 上一致。包括 \(p=0\) 的整段可改用 \(n-\log d_n\le\frac32\log_2 n+\frac12\)，该参考尾统一至多 \((\frac32\log_2 n+2)/n\)。真正核心尾的剩余二元条件互信息见[主报告式 (8)–(10)](subset_entropy.md)；保留原域的近最优覆盖与秩约束另见[R52 的物理替换](physical_replacement.md)。

**完全混合 singlet 参考的符号。** 在上面的 Haar 积分令 \(\theta=y/\sqrt n\)，同一高斯上界给 \(A_n(c)/A_n(1)\to c^{-3/2}\)。由 (3) 证明中的自旋分布弱收敛，对实轴上任一有限分箱使用数据处理，再取分箱上确界，得
\[
 \liminf D(\beta_n\Vert\pi_n)\ge D(\sqrt{1-\eta^2}\,\chi_3\Vert\chi_3)
 = \frac{3}{2\ln 2}\big[-\eta^2-\ln(1-\eta^2)\big].
\]
这里散度作用在两个径向概率分布上，直接积分 Maxwell 密度比即可。试点右边为 \(1.384202991004\ldots\) bit，而完整真实环境熵亏的渐近上界为 \(-\tfrac32\log_2(1-\nu^2)=0.404874782264\ldots\) bit。因此
\[
 \limsup_{n\to\infty,\ 2\mid n}\big[I_c(\omega_n)-nR_h\big]
 \le -0.979328208739\ldots\ \text{bit}.
\]
这是每个大块的常数差。每个固定输入的超哈希差随 \(p\) 非降，故试点结果也给 \([0,.10]\) 一致的上端。有限长度的独立有理校验为 \(n=256\) 时 \(D_B>1.38202533469985\)，\(D_E<0.40662542620891\)，即 \(\Delta_{256}<-0.97539990849095\) bit。此处环境项是单侧严格上界，实际 \(I_c(\omega_n)\) 仍可更小。

**在原域按真实峰值付费。** 取 \(\epsilon=\|B-\beta_n^{\otimes h}\|_1/2\)，\(L=\{2^n\|\beta_n\|_\infty\}^h\)，\(M=hn\)。把 Bob 的 \(B>2L\pi_M\) 谱端判为失败。因为 \(\beta_n^{\otimes h}\preceq L\pi_M\)，该投影上的概率差至少为真实失败率的一半，故 \(f\le2\epsilon\)。在整块条件熵上稀有端的费用至多 \(2Mf\)，并且 \(D(B\Vert\pi_M)\le hK(1-\eta^2)+M\epsilon+h_2(\epsilon)\)。这把真实概率分解及 (8) 的归一化二元条件互信息表示直接带到原域的近优覆盖族。R52 所用的精确最优根若具有指定的覆盖速度，还受[实际错误质量给的独立秩下界](physical_replacement.md)约束。

复算精确有限值可在包内运行 \(\texttt{python3 continuation/singlet_bob.py}\)。[整数卷积与原域最小值代码](singlet_bob.py) · [两种块数的外包数值](singlet_bob.json)
