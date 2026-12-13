# 一般非稳定子输入的子空间判据

2026-12-13。本篇给出无辅助容量的一种可变阶上界。其目的在于保留输入与 Bob 的共同谱结构。结论中只剩一个正交投影和一个在投影支撑上求解的严格凹优化。判据尚未在 \(p=0.10\) 的任意子空间上证明。

## 1　判据

以下熵与散度均为 nat。固定物理块长 \(n\)，用 \(d=2^n\)、\(\pi=I/d\)。记 \(N=N_p^{\otimes n}\)、\(\Phi=(N_p^c)^{\otimes n}\)、\(W=\Phi(\pi)\)。在 \(0<p<1/4\) 取任意固定 \(1<\alpha\le2\)。对任意正半定 \(H\ne0\)，无需归一化，定义
\[
 Z_\alpha(H)=\operatorname{Tr}\!\left[
 (W^{(1-\alpha)/(2\alpha)}\Phi(H)W^{(1-\alpha)/(2\alpha)})^\alpha\right],
\]
\[
 F_\alpha(H)=\max_{\rho\ll H}\big\{(\alpha-1)D(N\rho\Vert\pi)
                                -\alpha D(\rho\Vert H)\big\}.
\]
\(\rho\ll H\) 指态的支撑包含在 H 的支撑内。\(D(\rho\Vert H)=\operatorname{Tr}\rho(\ln\rho-\ln H)\)。令
\[
 c_\alpha(p)=\sup_{n,\,P=P^2=P^\dagger\ne0}
 \frac{\ln Z_\alpha(P)-F_\alpha(P)}{n(\alpha-1)} .
\]
取 \(P=I\) 给 0，故 \(c_\alpha\ge0\)。本篇证明
\[
 \boxed{0\le (Q-R_h)\ln2\le c_\alpha(p).}\tag{1}
\]
给定 \(n,P\)，\(F_\alpha(P)\) 是严格凹目标的最大值。对不同输入态组成的非平凡系综，目标在平均态的值减分量平均值为
\(\alpha\chi_{\rm in}-(\alpha-1)\chi_B\ge\chi_{\rm in}>0\)，此处 \(\chi\) 是 Holevo 信息。

特别是 \(\alpha=2\)，以 \(\mathcal D_t\) 表示单位置 Bloch 乘子 t 的退极化。由环境碰撞恒等式
\(Z_2(P)=d\operatorname{Tr}[P\mathcal D_\nu^{\otimes n}(P)]\)。
故一个足以解决 \(p=0.10\) 的纯子空间问题是
\[
 \boxed{\displaystyle
 \ln \operatorname{Tr}[P\mathcal D_\nu^{\otimes n}(P)]
 \ \le\
 \max_{\rho\ll P}\{2S(\rho)-S(N\rho)\} .}\tag{2}
\]
这里 \(\nu=2\sqrt{(1-p)p/3}+2p/3\)。左端是在额外退极化演化下，子空间的维数乘平均回返概率的对数。右端的物理噪声仍为原 \(p\)。最大化并不要求在子空间内均匀取样。投影只限定支撑，不需要 Pauli 稳定性。若有对所有投影一致的 \(o(n)\) 误差，也足够，因为以下证明会使用整块独立复制。

## 2　投影判据无损提升到任意正权

第一，\(F_\alpha(H_1\otimes H_2)=F_\alpha(H_1)+F_\alpha(H_2)\)。产品输入实现下界，联合输入的目标减两个边缘目标之和为
\[
 (\alpha-1)I(B_1:B_2)-\alpha I(A_1:A_2)\le0
\]
即数据处理。因此等式成立。\(Z_\alpha\) 则直接相乘。

第二，对任何固定 H，令 \(H^{\otimes l}=\sum_j\lambda_j P_j\) 只列正本征值，不同值数 \(v_l\le(l+1)^d\)。若 \(P_j\) 为其中一个谱块，限制 \(F_\alpha\) 的竞争态在此块上，得
\[
 F_\alpha(P_j)+\alpha\ln\lambda_j\le l F_\alpha(H).
\]
由 Schatten 范数的三角不等式，
\[
 Z_\alpha(H)^{l/\alpha}\le\sum_j\lambda_j Z_\alpha(P_j)^{1/\alpha}
 \le v_l\exp\!\left(\frac{lF_\alpha(H)+nl(\alpha-1)c_\alpha}{\alpha}\right).
\]
对固定 \(n\) 取 \(l\to\infty\)，得到
\[
 \ln Z_\alpha(H)\le F_\alpha(H)+n(\alpha-1)c_\alpha .\tag{3}
\]
也就是说，把 \(c_\alpha\) 定义中的投影上确界改成一切正权的上确界，所得值完全一样。直接按 H 的本征方向逐个估计会产生指数维数损失，先独立复制恰好消除了这笔损失。

## 3　对任意输入选最合适的正权

首先建立对每一态 \(\rho\) 和任意正定 H 的熵界
\[
 (\alpha-1)D(\Phi\rho\Vert W)
 \le\ln Z_\alpha(H)+\alpha D(\rho\Vert H).\tag{4}
\]

取 \(l\) 份，按 \(H^{\otimes l}\) 的本征值压缩 \(\rho^{\otimes l}\) 得到 \(\bar\rho_l=\sum_j P_j\rho^{\otimes l}P_j\)。写
\[
 s=\exp[l(D(\rho\Vert H)+\epsilon)],\quad
 \Pi=\mathbf1_{\bar\rho_l\le sH^{\otimes l}} .
\]
此处比较的两个矩阵对易。设 \(\beta>1\) 充分接近 1，令
\(Z^{\rm rel}_\beta(\rho,H)=\operatorname{Tr}[(H^{(1-\beta)/(2\beta)}\rho H^{(1-\beta)/(2\beta)})^\beta]\)。
则
\[
 \operatorname{Tr}\rho^{\otimes l}(I-\Pi)
 \le s^{1-\beta} Z^{\rm rel}_\beta(\rho,H)^l\to0 .
\]
不等式来自在压缩后分布上用 Markov，再用压缩对 Schatten 范数的收缩。指数为负是由 \(\ln Z^{\rm rel}_\beta/(\beta-1)\to D(\rho\Vert H)\)。非归一化 H 的情形只差一个对数常数。

压缩不等式 \(\rho^{\otimes l}\le v_l\bar\rho_l\) 给
\[
 \sigma_l=\Pi\rho^{\otimes l}\Pi\le v_l s H^{\otimes l}.
\]
令 \(t_l=\operatorname{Tr}\sigma_l\to1\)。归一化的 \(\sigma_l/t_l\) 与原复制态的迹距离趋零，直接对投影作用到纯化再迹掉参考即可。对环境映射应用正性，对夹心后的正矩阵用本征值逐项单调性，以下左边的 \(Z_\alpha\) 在 nl 位上定义，得
\[
 (\alpha-1) D(\Phi^{\otimes l}(\sigma_l/t_l)\Vert W^{\otimes l})
 \le \ln Z_\alpha(\sigma_l/t_l)\le l\ln Z_\alpha(H)+\alpha\ln(v_l s/t_l).
\]
由环境对角固定和熵连续性，左侧与 \(l(\alpha-1)D(\Phi\rho\Vert W)\) 相差 \(o(l)\)。除以 \(l\) 后令 \(\epsilon\downarrow0\) 即是 (4)。

现在固定满秩物理输入 \(\rho\)，\(B=N\rho\)。取
\[
 \ln H_\rho=\ln\rho-\frac{\alpha-1}{\alpha}N^\dagger(\ln B-\ln\pi).
\]
对任意态 \(\sigma\)，代入 \(F_\alpha(H_\rho)\) 的目标，精确得到
\[
 (\alpha-1)D(N\sigma\Vert B)-\alpha D(\sigma\Vert\rho)\le0 .
\]
在 \(\sigma=\rho\) 时取等。因此 \(F_\alpha(H_\rho)=0\)，且 \(\alpha D(\rho\Vert H_\rho)=(\alpha-1)D(B\Vert\pi)\)。将此选择代入 (3)、(4) 得
\[
 D(\Phi\rho\Vert W)-D(B\Vert\pi)\le n c_\alpha .
\]
奇异输入由连续性处理。再取一切块长即得 (1)。这一步完全保留非对易的 \(\ln\rho\) 和 \(N^\dagger\ln B\)。

## 4　为什么在 0.10 值得试，为什么不能直接冲到塑性常数根

下面给出 (2) 本身在一个大类上的精确适用阈值。令 \(p_4\) 解
\[
 \ln4-H(1-p,q,q,q)=\ln(1+3\nu),\qquad
 p_4=0.12473663331\ldots .
\]
对每个在同一稳定子基对角的任意秩投影及其逐位酉共轭，(2) 对所有块长成立，当且仅当 \(p\le p_4\)（这里取 \(0<p<1/4\)）。

**充分性。** 对稳定子共同本征基，按四元桥附录将每个本征标签均匀提升至对应的 Pauli 陪集。对在此基对角的正权 H，把其本征值乘 d 得函数 \(f\)，沿纤维常数延拓到 \(G=\mathbb F_2^{2n}\)。则
\[
 Z_2(H)=\langle f,T_\nu f\rangle_{u_G},
\]
其中 \(T_\nu\) 是四元乘积噪声，\(u_G\) 是均匀律。令 \(M(x,y)=u_G(x)T_\nu(y|x)\)。由 Gibbs 公式
\[
 \ln Z_2(H)
 =\sup_{Q}\{\mathbb E_Q[\ln f(X)+\ln f(Y)]-D(Q\Vert M)\}.
\]
当 H 有零本征值时只考虑两端都在其支撑上的分布。用对称性平均 \(X,Y\)，再沿各纤维作共同平移平均，可将 Q 的两边缘都取成同一个纤维内均匀的分布 R。记其对应物理态为 \(\rho\)。此时四元桥不等式给
\[
 \begin{aligned}
 D(Q\Vert M)&\ge2D(R\Vert u_G)-D(T_\eta R\Vert u_G),\\
 \mathbb E_R\ln f-D(R\Vert u_G)&=-D(\rho\Vert H),\\
 D(T_\eta R\Vert u_G)&=D(N\rho\Vert\pi).
 \end{aligned}
\]
四元桥在 \(p=p_4\) 的证明见附录。较小 p 时左边的 \(Z_2(H)\) 随 \(\nu\) 减小，右边的 \(F_2(H)\) 由 Bob 数据处理增大。代回即得 \(\ln Z_2(H)\le F_2(H)\)，特别得到 (2)。同理产品基可用二元的无标签桥比较，在 \(\ln(1+\nu)\le\ln2-h_{\rm nat}(2p/3)\) 范围内通过。此处的端点指不保留额外分支的碰撞测试。

**必要性。** 取 \(p_4<p<p_h\)，其中 \(H(1-p_h,p_h/3,p_h/3,p_h/3)=\ln2\)。让 \(P=\psi\) 为一个纯稳定子态。此时右侧只能取 \(-S(N\psi)\)，而
\[
 \operatorname{Tr}\psi\,\mathcal D_\nu^{\otimes n}(\psi)
 \ge [(1+3\nu)/4]^n
\]
由保留恒等错误一项得到。另一方面存在一列稳定子态使 \(S(N\psi)\ge nH(1-p,q,q,q)-o(n)\)。事实上，均匀取极大各向同性子空间，不同错误的综合征碰撞概率是 \(1/(2^n+1)\)。选取概率趋 1、大小至多 \(e^{n(H(w)+\epsilon)}\) 的典型集且 \(H(w)+\epsilon<\ln2\)。对随机错误的平均解码失败概率至多为非典型概率加典型集大小除以 \(2^n+1\)，故存在一列使失败概率趋零。Fano 不等式给错误在已知综合征下的条件熵为 \(o(n)\)。不同综合征对应正交向量，故 Bob 的熵正是综合征熵。这与 \(p>p_4\) 一起严格违反 (2)，且差为线性量。更大 p 由单调性继承同一反例。

这个反例代表了测试本身的极限。纯输入相干信息为零，在 \(p_4<p<p_h\) 不可能直接击败正的 hashing 率。只用二阶，环境的少数大谱值会在熵估计中占比过高。

## 5　后续可证伪的具体问题

1. 在 \(p=0.10\) 证明 (2) 对所有非零正交投影成立，或者寻找真正的非稳定子子空间使它失效。前者足以将精确容量区间推进至 0.10。后者只否定本判据。
2. 对给定投影，右边有唯一最大态。可用对偶残差给搜索作严格认证。令 \(P\sigma P=\sigma\) 在 P 内满秩，定义
\[
 L_\sigma=P N^\dagger(\ln N\sigma)P-2\ln\sigma
\]
为子空间内的算子。则
\[
 2S(\sigma)-S(N\sigma)
 \le \max_{\rho\ll P}(2S(\rho)-S(N\rho))
 \le\lambda_{\max}(L_\sigma).
\]
因为左端就是 \(\operatorname{Tr}\sigma L_\sigma\)，而对任何竞争态有
\[
 2S(\rho)-S(N\rho)=\operatorname{Tr}\rho L_\sigma
 -2D(\rho\Vert\sigma)+D(N\rho\Vert N\sigma)
 \le\operatorname{Tr}\rho L_\sigma .
\]
最大态在 P 内满秩，因为 \(N\sigma\) 有全秩下界，而在未占据方向掺入小质量 t 产生正的 \(-2t\ln t\) 首项。最大态上 \(L_\sigma\) 必为标量。数值上只需提供一个在 P 内正定的试探态，即有上下两个可核算的界。
3. 在 \(p_4\) 之上可以降低 \(\alpha\)，因为 (1) 允许这样做。若目标是推翻强猜想本身，应另用全阶比较附录。在任何有限块找出某个 \(1<\alpha<2\) 的真实输入使 \(D_\alpha^*(E\Vert W)>D_\alpha^*(B\Vert\pi)\) 就足够，那里用物理混合得到真正的容量增益。这个判据和本篇的 \(F_\alpha\) 上界有不同的量词。

本篇只用有限维数据处理、Gibbs 公式、谱压缩、夹心 Rényi 单调性和典型性。第 3 节的平滑是相对熵版本渐近等分性的一个直接证明，可对照 [Datta 等](https://arxiv.org/abs/1106.3089)。

## 6　另一条只涉及输入空间的充分条件

在同一 n 位上，写 \(\mathcal T_t=\mathcal D_t^{\otimes n}\)，\(\tau=\operatorname{Tr}/d\)。以下条件对一切 n 成立即足够推出 \(Q=R_h\)。对任意 \(f>0,\ \tau f^2=1\)，存在 \(Y>0\) 满足
\[
 \boxed{\ln(\mathcal T_{\sqrt\nu}f)\le N^\dagger(\ln Y),\qquad
 \tau Y^2=1.}\tag{5}
\]
这是一个矩阵对数的比较，保留对数内和对数外两种噪声作用的区别。对可交换代数，它对应几何平均。没有假设矩阵指数具有算子单调性。

**固定 f 的等价说法。** 对所有态 \(\rho\) 有
\[
 2\operatorname{Tr}\rho\ln(\mathcal T_{\sqrt\nu}f)
 \le D(N\rho\Vert\pi).\tag{6}
\]
由 (5) 到 (6) 用 \(D(N\rho\Vert Y^2/d)\ge0\)。反过来，取使右侧减左侧最小的态 \(\rho_*\)。\(N\rho_*\) 严格正定。沿任意纯态方向求单侧导数，得到
\[
 N^\dagger\ln(dN\rho_*)-2\ln(\mathcal T_{\sqrt\nu}f)\ge
 \big[D(N\rho_*\Vert\pi)-2\operatorname{Tr}\rho_*\ln(\mathcal T_{\sqrt\nu}f)\big] I .
\]
取 \(Y=(dN\rho_*)^{1/2}\) 即得 (5)。

**为什么能推容量。** 取环境正定测试算子 K，设
\(\operatorname{Tr}(W^{1/4}K W^{1/4})^2=1\)。设 \(G=\Phi^\dagger K\)。存在 Hermitian \(f_0\) 使 \(G=\mathcal T_{\sqrt\nu}f_0,\ \tau f_0^2\le1\)。事实上对任意 Hermitian L，夹心 Hilbert–Schmidt 对偶及环境碰撞恒等式给
\[
 |\tau LG|=|\operatorname{Tr}K\Phi(L/d)|
 \le\|\mathcal T_{\sqrt\nu}L\|_{2,\tau}.
\]
\(\mathcal T_{\sqrt\nu}\) 自伴可逆，故取 \(f_0=\mathcal T_{\sqrt\nu}^{-1}G\) 即可。以正部或绝对值替换 \(f_0\)，再将二范数增至 1，所得正算符 f 满足 \(\mathcal T_{\sqrt\nu}f\ge G\)。允许对 f 用正定逼近。对数的算子单调性和压缩 Jensen 不等式给
\[
 \operatorname{Tr}\Phi(\rho)\ln K
 \le\operatorname{Tr}\rho\ln G
 \le\operatorname{Tr}\rho\ln(\mathcal T_{\sqrt\nu}f)
 \le\tfrac12 D(N\rho\Vert\pi).
\]
对半正定情形按极限处理。

对 \(l\) 份复制按 \(W^{\otimes l}\) 的谱块压缩真实环境，记为 \(\bar E_l\)。上式用于 \(nl\) 位，取
\(K=((W^{\otimes l})^{-1}\bar E_l)^{1/2}\)，则归一化自动成立，可先将 \(\bar E_l\) 与参考态作任意小比例的混合。左端为 \(\tfrac12 D(\bar E_l\Vert W^{\otimes l})\)。压缩至多有 \(nl+1\) 个谱块，由 \(E^{\otimes l}\le(nl+1)\bar E_l\) 及对数单调性，
\[
 lD(E\Vert W)\le D(\bar E_l\Vert W^{\otimes l})+\ln(nl+1)
 \le l D(N\rho\Vert\pi)+\ln(nl+1).
\]
令 l 趋于无穷即得。

**与 (2) 的关系。** 若所有子空间满足 (2)，则 (3) 在 \(\alpha=2\) 给 \(\ln Z_2(H)\le F_2(H)\)。对 \(G=\mathcal T_{\sqrt\nu} f\)，用第 3 节的 \(H_\rho\)，有
\[
 \operatorname{Tr}H_\rho G
 \le\sqrt{Z_2(H_\rho)}\le1,\qquad
 \operatorname{Tr}\rho\ln G
 \le D(\rho\Vert H_\rho)+\ln\operatorname{Tr}H_\rho G
 \le \tfrac12 D(N\rho\Vert\pi).
\]
第二个不等式用 Gibbs 公式和 Golden–Thompson。故 (2) 足以推出 (5)。式 (5) 可以单独尝试，尚未证明它与 (2) 等价。即使只在 \(\rho\) 的同一固定参考态下比较，也不可把条件推到任意旁信息系统。新问题是如何利用 \(N\) 同时作用在全部物理坐标这一事实。
## 7　为什么逐位加一个完美量子记忆会失败

即使 (2) 对全部相同噪声的物理位成立，若在某些位置把 \(N\) 和 \(\mathcal T_\nu\) 都替换为恒等，增强版也会失败。设第一位受物理噪声，第二位完全无噪，取正交向量
\[
 |u_\pm\rangle=|\pm\rangle\otimes|v_\pm\rangle,\qquad
 |v_\pm\rangle=(|0\rangle\pm\sqrt\epsilon\,|1\rangle)/\sqrt{1+\epsilon},
 \qquad P=\sum_{\pm}|u_\pm\rangle\langle u_\pm|.
\]
这里第一位的 \(|\pm\rangle\) 是任一正交基。把第一位在这组基下去相干，或同时翻转第一位标签并在第二位施加相位 Z，都保持子空间及目标的对称性。去相干可看成对应两个酉的随机平均。由第 1 节的严格凹性及上述群平均，最优态为 \(P/2\)。

记 \(s=|\langle v_+|v_-\rangle|^2=(1-\epsilon)^2/(1+\epsilon)^2\)。左边是
\[
 \ln[(1+\nu)+(1-\nu)s]=\ln2-2(1-\nu)\epsilon+O(\epsilon^2).
\]
右边为 \(\ln2-h_{\rm nat}(x)\)，其中 \(x\) 是两态混合 \(a|v_+\rangle\langle v_+|+b|v_-\rangle\langle v_-|\) 的小本征值。它满足 \(x(1-x)=ab(1-s)\)，即 \(x=(1-\eta^2)\epsilon+O(\epsilon^2)\)。故右边为
\[
 \ln2-(1-\eta^2)\epsilon\ln(1/\epsilon)+O_p(\epsilon).
\]
对固定 \(p>0\) 充分小的 \(\epsilon\) 使左边严格大于右边。这精确说明了无噪记忆引入的近零谱问题。上述增强版甚至不能直接解释为物理的混合信道碰撞判据，因为恒等信道的互补输出是常数。这里检验的是将数学不等式逐位放大的做法。

