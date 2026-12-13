# 主控：绝对近最优输入仍可需要指数大的相关滤波器

这是本轮实际 K_(n,p)^tensor2 输入域内的严格障碍。它不否定任何有效 G_n 界，也不否定有概率权重、平滑或带局部重优化补偿的比较；它只排除从近最优性直接推出 unsmoothed max-relative-entropy 相关滤波成本很小。

## F1. 对象

n 为偶数且 n>=4，A=A_n=M_(n,0)，d=Cat_(n/2)>=2。K=K_(n,p) 是本轮真实完整信道。记
\[
b=b_n(p)=\max_{\omega\in\mathcal S(A\otimes A)}t_{K^{\otimes2}}(\omega),\quad
t(\omega)=2S(B)-2S(E)-S(\omega).
\]
有限维紧性与熵的连续性保证最大点 Omega 存在。对任意纯输入 sigma，BE 纯，故 t(sigma)=0；任意输入 t=S-2I(R:E)<=S<=2log d。因此0<=b<=2log d<=2n。

## F2. 对每个实际最大点选择低边缘权重子空间

写 Omega_i 的特征值升序为 a_1<=...<=a_d。取 r=floor(d/2)。必有 a_r<=2/d：否则至少 d-r+1>d/2 个特征值大于2/d，迹大于1，矛盾。令 S_i 为最低 r 个本征向量的 span；在该子空间内
\[
\Omega_i|_{S_i}\preceq(2/d)I_{S_i}.
\tag{F1}
\]
选择任意正交基，定义 S_1 tensor S_2 上的最大纠缠纯态 Phi_r，其边缘为 I_(S_i)/r。

对0<theta<1，令
\[
\tau_\theta=(1-\theta)\Omega+\theta\Phi_r.
\tag{F2}
\]
这是完整 A_n tensor A_n 内的合法实际输入。

## F3. 无未知容量的绝对近最优证书

对二元混合采用精确 Holevo 恒等式
\[
t(\tau_\theta)-(1-\theta)t(\Omega)-\theta t(\Phi_r)
=2\chi_B-2\chi_E-\chi_A.
\]
每个 Holevo 量在[0,h2(theta)]，故右端>=-3h2(theta)。利用 t(Phi_r)=0 得
\[
\boxed{0\le b-t(\tau_\theta)
\le\theta b+3h_2(\theta)
\le2n\theta+3h_2(\theta).}
\tag{F3}
\]
取 theta=n^-2，右端2/n+3h2(n^-2)->0。此处是绝对误差趋于0，不仅是o(n)的 rate 误差；没有使用未知Q、未知收敛阈值或数值求出的近最大点。

## F4. 最大相对熵相关仍为广延

记 tau_i 为 tau_theta 的两个边缘。S_i 是 Omega_i 的谱子空间且 Phi_r 的边缘正比于其投影，因此
\[
\tau_i|_{S_i}\preceq(2/d+\theta/r)I_{S_i}\preceq(5/d)I_{S_i},
\tag{F4}
\]
最后用 r>=d/3（对所有整数d>=2成立）和 theta<=1。因此
\[
\langle\Phi_r|\tau_1\otimes\tau_2|\Phi_r\rangle\le25/d^2,
\quad
\langle\Phi_r|\tau_\theta|\Phi_r\rangle\ge\theta.
\tag{F5}
\]
由于任何双体态都支撑于其边缘支撑的张量积，Dmax(tau_theta||tau1 tensor tau2) 有限。若 tau_theta<=2^q tau1 tensor tau2，则用 F5 测试该算子不等式，必有 theta<=2^q 25/d²。因此
\[
\boxed{D_{\max}(\tau_\theta\Vert\tau_1\otimes\tau_2)
\ge2\log_2d+\log_2\theta-\log_2 25.}
\tag{F6}
\]
中央二项式系数是 n+1 项中最大的一项，故
\[
d=\frac{\binom n{n/2}}{n/2+1}
\ge\frac{2^n}{(n+1)(n/2+1)}.
\]
于是 theta=n^-2 给完全显式的
\[
\boxed{D_{\max}(\tau_{n^{-2}}\Vert\tau_1\otimes\tau_2)
\ge2n-2\log_2[(n+1)(n/2+1)]-2\log_2n-\log_2 25
=2n-O(\log n).}
\tag{F7}
\]
本定理只使用上述下界。不应假设这种以真实边缘乘积为参考的 Dmax 有维数上界：即使 d=2，概率为1-theta与theta的完全相关经典二元态也有 Dmax>=-log2(theta)。这与另一些采用自由优化参考态定义的 max-information 不同。

## F5. 对实际参考依赖 Petz 因子分解的意义

B 分支独立推导：对 tau=tau12、tau_cross=tau1 tensor tau2、sigma=K^tensor2(tau)、sigma_cross=K(tau1)tensorK(tau2)，
\[
R_\tau^{K^{\otimes2}}
=\operatorname{Ad}_{A_\tau}\circ(R_{\tau_1}^K\otimes R_{\tau_2}^K)
\circ\operatorname{Ad}_{B_\tau},
\quad
A_\tau=\tau^{1/2}\tau_\times^{-1/2},\quad
B_\tau=\sigma_\times^{1/2}\sigma^{-1/2}.
\tag{F8}
\]
逆在支撑内取；Bob 的 sigma 在正噪声下全秩。输入相关滤波器满足
\[
\|A_\tau\|_\infty^2
=2^{D_{\max}(\tau\Vert\tau_\times)}.
\tag{F9}
\]
F3/F7 因而证明：即使实际输入的绝对最优得分缺口趋于0，F9也可达到2^(2n-O(logn))。这不表示整个 R_tau 的实现有此资源代价；R_tau 本身是CPTP，两个非TP滤波器之间可能有抵消。它排除的是分别按最坏算子范数支付每个滤波器并期待由近最优性得到次线性log成本的路线。

余下可行方向包括：保持概率权重、在实际态上估计滤波而非最坏范数、带明确平滑代价的比较，或者让该项与局部得分信用抵消。本节没有证明其中任何一个足以控制G_n。
