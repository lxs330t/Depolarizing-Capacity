# 同一物理切割上，逐项正部路线的精确等价条件

本节研究式 (4a) 中的量子旁信息。对任一固定 \(0\le p\le0.10\)，写 \(N=\mathcal N_p\)，\(K_k=N^{\otimes k}|_{A_k}\)，\(c_k=\max_\sigma I_c(K_k,\sigma)\)，本节的 \(c_k\) 始终指原 singlet 域。\(k\) 为偶数且 \(k\ge4\)。全篇以 bit 计。用 \(Z_i=B_{<i}E_{>i}\) 记实际的混合输出，对 \(K_k^{\otimes t}\) 的任一输入定义
\[
 d_i=S(B_i|Z_i)-S(E_i|Z_i)-c_k,\qquad
 P_k=\sup_{t,\rho}\frac1{kt}\sum_i [d_i]_+ .
\]
由原包 sector_payment.md 命题 1，用当前块外任一合法 POVM 都有 \(d_i=D_{E,i}-D_{B,i}-H_i\)，其中 \(H_i\) 已扣除了真实的原单块最优竞争。总和 \(\sum_i d_i=I_c(\rho)-tc_k\) 也就是局部经典读出后的 \(L_E-L_B+\sum_i(\delta_{B,i}-\delta_{E,i}-H_i)\)。**这里取正部的是每个混合输出的条件熵差减去单块最优值**，不是只对互信息之差取正部，也不是在扇区中另选输入。

## 1. 结论和量词

记
\[
 u_M(\chi_{AZ})=S(BZ)-S(EZ),\qquad
 U_D(M)=\max_{\dim Z\le D,\chi}u_M(\chi),\qquad U(M)=\sup_D U_D(M).
\]
\(U\) 即 [Cross、Li、Smith 的 completely coherent information](https://arxiv.org/abs/1601.05434)，亦见 [PRL 118, 040501 式 (8)](https://doi.org/10.1103/PhysRevLett.118.040501)。不假定辅助维数的统一上界。

**本节推论。** 对每个固定 \(p\) 都有
\[
 \sup_{t,\rho,i} d_i=U(K_k)-c_k,\qquad
 \lim_{k\to\infty,\;2\mid k} P_k=0
 \quad\Longleftrightarrow\quad Q(N)=U(N).                              \tag{I}
\]
更精确地，对任一固定有限维辅助输入 \(\chi_{AZ}\)（单个物理 qubit 和辅助 \(Z\)）有
\[
 \frac{Q(N)}{Q(N)+S(Z)_\chi}\,[u_N(\chi)-Q(N)]_+
 \ \le\ \liminf_{k\to\infty,\;2\mid k}P_k
 \ \le\ \limsup_{k\to\infty,\;2\mid k}P_k
 \ \le\ U(N)-Q(N).                                                   \tag{II}
\]
左侧构造中的同一完整输入可让 \(\sum_i d_i\le0\) **精确成立**。因此逐项取正部会丢掉真实的抵消。右侧为零也只给定性收敛，未给显式模量。若只需在某列近容量输入上证明有符号和的上界，(I) 不构成反例。

试点 \(p=.10\) 的显式辅助输入给 \(u_N>0.3725449594361449524\)，对应的系数大于 \(0.9956392496200200787\)。所以若企图以任意输入的逐项正部和证明原尾，则其定性结论就已要求 \(Q-R_h>0.0000368030975417918\)。反之，若 \(Q=R_h\)，则该正部和每位至少留下显式正常数。**这个二择结论没有提高无辅助量子容量的下界。**

## 2. 有限辅助维数的重耦合

取 \(\chi_{AZ}\) 的纯化 \(RAZ\)，把 \(A\) 送入信道的等距扩张，余下为纯态 \(RBEZ\)。恒等式
\[
 u_M=S(BZ)-S(BR)
     =S(A)-I(B:Z)-I(E:R|B)
\]
来自 \(I(A:R)=I(BE:R)\)。交换 \(R,Z\) 会把 \(u\) 变号，故 \(|u_M|\le S(A)\le\log_2\dim A\)，不能以任意信道的输出 Bob 维数代替输入维数。把两块的 \(E\) 依次换成 \(B\)，将未换的 \(E\)、已换的 \(B\) 和原来的 \(Z\) 一起视为旁信息，即得 \(U(M_1\otimes M_2)\le U(M_1)+U(M_2)\)，反向取乘积输入。特别 \(U(N^{\otimes k})=kU(N)\)。

原包 spin_recoupling.md 命题 2 的六段重耦合给出下述有限维版本，对偶数 \(k\ge6\) 记
\[
 e_I(k)=10+\frac{462}{13}\log_2(1+k/6).
\]
则
\[
 U_D(N^{\otimes k})\le U_{2^{20}D}(K_k)+e_I(k),\qquad
 U_D(N^{\otimes k})\le U_D(K_k)+e_I(k)+20.                             \tag{III}
\]
证明中要留意删去物理位时的辅助维数。

1. 取 \(m\) 为不超过 \(k/6\) 的最大奇数，保留 \(H\) 的 \(6m\) 位，余下 \(r=k-6m\le10\) 位。将原 \(u\) 加减 \(S(B_HE_r Z)\)，第一项差为 \(u_{N^{\otimes r}}\) 取旁信息 \(B_H Z\)，至多 \(r\)。第二项差是保留通道取旁信息 \(E_r Z\) 的 \(u\)，故辅助维数最多变为 \(4^rD\)。若不允许增维，直接丢掉余下位置并保持 \(Z\)，则差为 \(S(B_r|B_HZ)-S(E_r|E_HZ)\le3r\)。两种做法都不用解码实际的 \(E_r\)，它在前一种比较中只是候选输入的辅助系统。

2. 在 \(6m\) 位和相应维数限制的辅助系统上取最优态。对六段选 Pauli 取向使好自旋组概率至少 \(s=13/16\)，再各自作集体 \(SU(2)\) 旋转平均。好组指六段自旋的张量积包含零自旋。概率下界来自原包 spin_recoupling.md 命题 2 的完全混合计数，因为确定 Pauli 变换保持 \(u\)，平均后物理边缘完全混合。令 \(L=6\log_2(m+1)\)。对 \(BZ,EZ\) 的轨道 Holevo 信息分别不超过整个输入（含 \(Z\)）上的 \(3L\)，由各段旋转平均的 Kraus 数上界 \((m+1)^3\) 即得。取联合自旋标签的平均另付至多 \(L\)。各条件输入对相同维数下的全域最优值的缺口非负，所以有一个好组缺口至多 \(4L/s\)。把六个自旋表示因子重耦合为纯 singlet 至多再付 \(L\)，理由是独立旋转平均回原条件态的熵增至多 \(L\)。最后补回 \(r/2\) 个独立纯 singlet 对，贡献恰为零。总费用至多 \(r+(4/s+1)L\) 或 \(3r+(4/s+1)L\)。挑选条件态只为证明原域上存在竞争输入，真正传输并不获得这些标签。

对 (III) 取辅助维数上确界，结合原域包含关系和 \(U\) 可加性，得到
\[
 0\le kU(N)-U(K_k)\le e_I(k).
\]
同样，原包的普通相干信息重耦合及超可加性给 \(c_k/k\to Q(N)\)。因此 \(0\le P_k\le[U(K_k)-c_k]/k\) 给出 (II) 的上侧。

## 3. 真实旁系统可同时实现一批辅助输入

这一步只用原信道的等距编码，不允许另加无噪声链路。对固定 \(k\)，令 \(M=K_k\)，\(c=c_k>0\)。正性来自原四位输入与独立纯 singlet 对的乘积。取一个有限维的目标输入 \(\xi_{AZ}\)，\(D=\dim Z\ge2\)，令 \(h=\log_2D\)。取 \(0<a<c\)，对任意大 \(\ell\) 个辅助块使用等距量子码，逻辑维数 \(m_\ell\) 满足 \(\log_2m_\ell/\ell\to a\)，最大纠缠态的传输误差趋零。可将 \(m_\ell\) 取到 \(\log_2m_\ell\le\ell c\)。这是 [Devetak 的量子信道编码定理，式 (58)–(59)](https://arxiv.org/pdf/quant-ph/0304127) 直接应用到 \(M\)。

令 \(b=\lfloor\log_2m_\ell/h\rfloor\)。取 \(\xi^{\otimes b}\) 的 \(b\) 个目标输入，辅助系统 \(Z^{\otimes b}\) 等距编码进排在最前的 \(\ell\) 块 \(G\)，目标的 \(A\) 放进其后的 \(b\) 块 \(H\)。全部物理输入在 \(A_k^{\otimes(\ell+b)}\) 内。

**为何可用原始 \(B_G\) 而非仅解码后的某个子系统。** 令逻辑有效信道为 \(\Omega\)，最大纠缠保真度（平方约定）至少 \(1-\epsilon\)。若没有任意态传输保证，可在逻辑端预先作一个固定酉及相应的逆后处理。对该酉作 Haar 平均所得信道为退极化映射，保留系数至少 \(1-m_\ell^2\epsilon/(m_\ell^2-1)\ge1-4\epsilon/3\)，因为该平均保持最大纠缠保真度。规定的 \(Z^{\otimes b}\) 边缘嵌入逻辑空间后，纠缠保真度对信道线性，故至少有一个确定酉在该边缘的完整纯化上达到 \(1-4\epsilon/3\)。编码前使用此酉。对解码使用等距扩张并保留全部垃圾寄存器 \(J\)。由 Uhlmann 定理和半迹距的单调性，解码后的 \(B_G\) 连同 \(A_H\) 距离
\(\xi_{AZ}^{\otimes b}\otimes\zeta_J\)
至多 \(x=\sqrt{4\epsilon/3}\) 的半迹距，嵌入逻辑空间的等距在此省略。独立余态这一点十分重要，单单丢掉解码垃圾不能推出两个条件熵差的比较。

对每个目标 \(i\in H\)，在同一个编码态上把其他目标送到真实的 \(B_{<i},E_{>i}\)。因数据处理，半迹距仍至多 \(x\)。在理想比较态中，除本身 \(Z\) 之外的所有旁信息与当前输入独立。原始 \(B_G\) 的等距解码不改条件熵，故 [条件熵连续性](https://arxiv.org/abs/1507.07775) 给出同一组界
\[
 \left|d_i-\left(u_M(\xi)-c\right)\right|
 \le w_{2^k}(x)+w_{4^k}(x),\qquad
 w_d(x)=2x\log_2 d+(1+x)h_2(x/(1+x)).
\]
实际只须取 \(\epsilon<3/4\)。先固定 \(k\) 再让 \(\ell\to\infty\)。只取一个目标、遍历有限 \(Z\) 便得 (I) 第一式。使用上述全部 \(b\) 个目标、取 \(a\uparrow c\) 则有
\[
 P_k\ge \frac{c}{c+\log_2D}\,
         \frac{[u_M(\xi)-c]_+}{k}.                                     \tag{IV}
\]

**同一构造中的抵消可以在有限块精确核对。** \(A_H\) 边缘为乘积，\(S(A_G)=bS(Z)_\xi\le\log_2m_\ell\le\ell c\)。对总输入的纯化 \(R\) 用原包 R52 的物理删除恒等式（亦见 average_gain.md 式 (1)），恰有
\[
 \sum_{i=1}^{\ell+b} d_i =
 b S(Z)_\xi-\ell c-I(A_G:B_H)-I(R:E_G|E_H)
 -b[c-I_c(M,\xi_A)]\le0.                                               \tag{V}
\]
这里 \(I(A_G:B_H)\) 在 \(G\) 施噪前计算。使用的等距编码只影响 \(G\)，没有改变 \(H\) 的真实乘积边缘。此式不需要解码近似或渐近假设。若目标步有大量正贡献，它们全部由同一输入上辅助块的负贡献补偿。该例并非全域最优平坦根的构造。

## 4. 从固定辅助输入到典型扇区

给定单物理位试探 \(\chi_{AZ}\)，取其 \(k\) 次张量积。对任意 \(\gamma>0\)，将 \(Z^k\) 的谱典型子空间等距压到至多 \(2^{k(S(Z)+\gamma)}\) 维，保留一个额外失败符号。具体可选所有本征概率至少 \(2^{-k(S(Z)+\gamma)}\) 的字。若坏质量为 \(\epsilon_k\)，压缩并等距放回加一个额外维度时，完整输入与初始态的半迹距至多 \(\sqrt{\epsilon_k}+\epsilon_k/2\)，由温和测量引理及坏支质量得出。坏支替为失败标记而不重新归一。大数律给 \(\epsilon_k\to0\)。条件熵连续性遂给压缩后的 \(u\ge k u_N(\chi)-o(k)\)。再用 (III) 对此固定维数的最大值作比较，得到实际 \(\xi_k\) 位于 \(A_k\otimes Z_k\)，满足
\[
 \log_2\dim Z_k\le k(S(Z)+\gamma)+21,\qquad
 u_{K_k}(\xi_k)\ge k u_N(\chi)-e_I(k)-o(k).
\]
代入 (IV)，让 \(k\to\infty\)，最后取 \(\gamma\downarrow0\)，得到 (II) 的下侧。若 \(U(N)>Q(N)\)，可取某个有限 \(Z\) 的 \(u_N(\chi)>Q(N)\)，故下侧严格为正。这证明 (I)。

**当前块环境按真实典型标签读出以后。** 使用原包 cmi_sectors.md 的投影 \(P_z\)，令 \(V_z=(I\otimes P_z)V/\sqrt{q_z}\) 为原 \(K_k\) 在非零概率支的条件等距，输出为 \(B_z,E_z\)。以 \(z\) 同时标记 Bob 和环境仅用于计算。给定任一 \(\chi_{AZ}\) 及纯化 \(R\)，
\[
 \sum_z q_z u_{V_z}(\chi)-u_{K_k}(\chi)
   =H(z|BZ)-H(z|BR).
\]
这是由 \(u=S(BZ)-S(BR)\) 和忘掉 Bob 标签后精确返回原 Bob 输出得到。两项都在 \([0,H(q)]\) 内。对原典型集 \(\mathcal T_k\) 定义
\(d_i^{\rm typ}=\sum_{z\in\mathcal T_k}q_z[u_{V_z}(\chi_{A_i Z_i})-c_k]\)，仅对**当前块**作投影，\(Z_i=B_{<i}E_{>i}\) 保持为真实信道的同一混合输出。由 \(|u_{V_z}|\le k\)，\(0\le c_k\le k\) 及原坏概率界，
\[
 |d_i^{\rm typ}-d_i|\le 9\log_2(k+1)+2k/(k+1)^3 .
\]
每个分支用同一输入、同一单块竞争值，无任何逐支重优化。由正部函数的 1-Lipschitz 性，(I) 第二式及 (II) 对这一典型加权版本仍成立。这一步没有证明在全部外围块同时执行不可逆读出后，旁信息仍可当成完美量子寄存器。

## 5. 每个有限块的严格分离

若信道 \(M\) 输入维数至少 2，输出维数为 \(D_B\)，并满足
\(M=\lambda\mathcal R+(1-\lambda)M_0\)，其中 \(\mathcal R(X)=\operatorname{Tr}(X)I/D_B\)、\(0<\lambda\le1\)、\(M_0\) 为信道，则
\[
 U_2(M)>\max_\sigma I_c(M,\sigma)=c.
\]
这对满 Choi 秩信道成立，因为可从 Choi 矩阵减去小的完全替换分量。对 \(p>0\) 的 \(K_k\) 可直接取 \(\lambda=(4p/3)^k\)。该结论是对辅助优化而非实际多块最优值的分离。

取一真实最优 \(\tau\)，在其本征基中取循环移位 \(W\)，使 \(\operatorname{Tr}W\tau=0\)。以等距
\[
 J_\delta=\sqrt{1-\delta}\,I\otimes|0\rangle_Z+
          \sqrt{\delta}\,W\otimes|1\rangle_Z,\qquad 0<\delta<1/2
\]
将 \(\tau\) 变为 \(\chi=J_\delta\tau J_\delta^\dagger\)。设 \(X=M(\tau)\)。输出 \(BZ\) 左上主块为 \((1-\delta)X\)，且整个矩阵至少为 \(\lambda\,\pi_B\otimes\operatorname{diag}(1-\delta,\delta)\)。由特征值交错，最大的 \(D_B\) 个特征值逐个不低于 \((1-\delta)X\) 对应特征值，多出的总质量至多 \(\delta\)。对 \(-x\log_2 x\) 用导数下界 \(-\log_2 e\)。剩下的 \(D_B\) 个特征值之和介于 \(\lambda\delta\) 与 \(\delta\) 之间。因此
\[
 S(BZ)-S(X)\ge
 \lambda\delta\log_2(1/\delta)-\delta(\log_2D_B+\log_2e).
\]
取 \(R\) 纯化 \(\tau\)，记 \(BR\) 输出为 \((1-\delta)\rho_0+\delta\rho_1\)，对应不旋转及 \(W\) 旋转输入。两者的 \(R\) 边缘相同，且 \(\rho_0\ge\lambda\,\pi_B\otimes\tau_R\)。相对熵非负、对数的算子单调性与 Araki–Lieb 不等式依次给
\[
 S(BR)-S(\rho_0)
 \le\delta[-\operatorname{Tr}\rho_1\log_2\rho_0-S(\rho_0)]
 \le\delta[2\log_2D_B+\log_2(1/\lambda)] .
\]
对数在 \(B\otimes\operatorname{supp}\tau_R\) 上取。两式相减，可令
\[
 \delta=2^{-[3\log_2D_B+\log_2(1/\lambda)+3]/\lambda}
\]
得到 \(u_M(\chi)-c>\delta\)。这一保守分离随 \(k\) 很快变小。没有由此证明 \(U(N)>Q(N)\)。在 \(p=0\)，纯环境给 \(U(K_k)=c_k=\log_2\dim A_k\)，于是 \(P_k=0\)。

## 6. 试点的独立有理核对

在原物理单 qubit 上令 \(v=4p/3,\ \eta=1-v\)，取 \(w=(1-q,q/3,q/3,q/3)\)，\(q=1/10000\)。用
\(W_q=\sum_{j=0}^3\sqrt{w_j}P_j\otimes|j\rangle_Z\)
作用于完全混合 qubit，\(P_j=I,X,Y,Z_{\rm Pauli}\)。这是 [Smith、Smolin、Winter 第 V 节式 (41)–(47)](https://arxiv.org/pdf/quant-ph/0607039) 对称侧信道辅助构造中的试探态。此处只取它的 \(u\)，不使用辅助容量作为无辅助下界。

对 \(BZ\) 做由 \(Z\) 控制的 Pauli 共轭，得到
\(\pi_B\otimes A\)，其中 \(A=\eta|\sqrt w\rangle\langle\sqrt w|+v\operatorname{diag}w\)。其本征值有两份 \(vq/3\)，另外两份是矩阵
\[
 \begin{pmatrix}
 1-q&\eta\sqrt{(1-q)q}\\
 \eta\sqrt{(1-q)q}&q(\eta+v/3)
 \end{pmatrix}
\]
的本征值。另一方面 \(BR\) 是两次 Pauli 卷积得到的 Bell 对角态。记 \(H_4(x)=h_2(x)+x\log_2 3\)，遂有
\[
 u_N=1+S(A)-H_4(p+\eta q),\qquad S(Z)=H_4(q).
\]
取 \(p=1/10\)，同目录 icc_check.py 用整数开方、有理反双曲正切级数及其几何余项验收
\[
\begin{aligned}
 0.372544959436144952442 &< u_N < 0.372544959436144952443,\\
 0.000036803097541791841 &< u_N-R_h < 0.000036803097541791842,\\
 0.995639249620020078785 &< R_h/(R_h+S(Z)) < 0.995639249620020078786 .
\end{aligned}
\]
执行命令为 python3 icc_check.py，仅需 Python 标准库。系数可理解为 (IV) 构造中目标块比例的渐近下确保证，允许先取码率和典型窗口任意接近极限。未证明这些目标块在所有大 \(k\) 上有正收益，符号还取决于 \(Q(N)\)。
