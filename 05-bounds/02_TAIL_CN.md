# 式 (4a) 的同切割估计与剩余谱比区间

\(M=kt\)。\(c_k^{\rm ph}\) 和 \(c_k^{\rm s}\) 分别是 \(N_p^{\otimes k}\) 与完整 singlet 域 \(K_k\) 上的最大相干信息。\(a_n\) 仍是原域 \(2I_c-S\) 的最大值。相干信息和条件熵用 bit，相对熵用 nat。提醒原符号如下。对偶数 \(n\)，令 \(A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n})\)，\(K_n\) 为 \(N^{\otimes n}\) 限制到 \(A_n\) 的信道。对 \(K_n\) 和 \(K_n^{\otimes2}\) 分别在全输入域最大化 \(2I_c-S(\rho)\)，得 \(a_n,b_n\)。按[原包的容量接口](baseline/notes/01_model.md)，
\[
 G_n=b_n-2a_n,\qquad \lambda_n=a_{2n}-b_n,\qquad
 T_f(n)=\sum_{j\ge0}\frac{f(2^jn)}{2^{j+1}n},\qquad
 Q=\frac{a_n}n+T_G(n)+T_\lambda(n).
\]
两项非负分别来自乘积输入与 \(A_n^{\otimes2}\subseteq A_{2n}\)。末式来自有限望远镜及 \(a_m/m\to Q\)。

## 1　保留原域竞争与全部负项

在每个块内再固定一种物理位顺序。令 \(Z_i=B_{<i}E_{>i}\) 为真实混合输出，此处 \(i\) 是物理位序号。按[主证明](main/proof_CN.md)计算 \(\xi_i,\mu_i,y_i,\Delta_i\)。两种域任选一种，\(\Gamma_{\mathscr D}=c_k^{\mathscr D}-kR_h\)。逐位换输出，再把同块内的熵差合并，得
\[
 \mathcal A_{\mathscr D}=I_c(N^{\otimes M},\rho)-t c_k^{\mathscr D}
 =\frac1{\ln2}\sum_i\Delta_i-t\Gamma_{\mathscr D}. \tag{T1}
\]
因为 \(K+\Phi_{\rm cross}=\operatorname{TC}_E\)，这恰为交接包 cmi_next.md 式 (4a) 使用真实值的分子
\[
 K+\Phi_{\rm cross}-\operatorname{TC}_B
 -\sum_{j=1}^t[c_k^{\mathscr D}-I_c(\rho_{G_j})]
 =L_E-L_B+\sum_j(\delta_{B,j}-\delta_{E,j}-H_j).
\]
没有按条件分支各选一个码。若要控制 \(\widehat K\)，每位向上另加 \(4/(k^2\ln2)\)。回到真实容量无须再付这笔近似费。

\(\Gamma_{\rm ph}\ge0\)，原域不保证同一符号。取原单块 \(\omega_k=I_{A_k}/\dim A_k\) 竞争，Bob 混合酉、环境 Pauli 对角固定，故
\[
 \Gamma_{\rm s}\ge-\kappa_k,\qquad
 \kappa_k=k-\log_2\!\left[\binom{k}{k/2}/(k/2+1)\right]\le2\log_2(k+1).
\]
所以 (T1) 每位至多 \(\epsilon_p-\Gamma_{\mathscr D}/k\)，原域至多 \(\epsilon_p+\kappa_k/k\)。\(\epsilon_p\) 取主证明 (2)、(3)、(11) 中适用上界的最小值。

## 2　只保留一个有限的谱比区间和所有负项

令 \(q=p/3,v=4q,\eta=1-v,c=4\eta/v,\mathcal L=v(1-\ln v)\)。对 \(0<p\le.10\) 定义
\[
 G_p(y)=\int_0^1\frac{1-s}{1+(y-1)s}
 \left[\mathcal L-\eta\left(1-\frac{\ln(1+cs)}{cs}\right)\right]ds,\qquad
 F_p(y)=(y-1)^2G_p(y).
\]
该标量函数与 dyadic 尾内的 \(G_n\) 区分。主证明 (8) 给 \(\Delta_i\le\mathbb E_{\mu_i}F_p(y_i)\)。在 \(p=.10\)，有理验收给 \(G_p(31)<-0.000093,\ G_p(32)>0\)。由主证明 (10) 的单次变号和噪声单调性，
\[
 G_p(y)\le0\qquad(0\le y\le31,\ 0<p\le.10).
\]
任取 \(K_0\ge32\)。对 \(y>K_0\) 有 \(G_p(y)\le\mathcal L\,\varphi(y)\le\mathcal L\ln K_0/K_0\)，用到了 \(y\varphi(y)\le\ln y\) 及 \((\ln y)/y\) 递减。结合 \(\mathbb E(y-1)^2\le3\)，即使旁信息维数任意，远端正贡献每位也至多 \(3\mathcal L\ln K_0/K_0\) nat。

定义非负余量
\[
 b_i^*=D_{B,i}-(1-\mathcal L)D_{A,i},\qquad
 e_i^*=vD_{A,i}+q\mathbb E_{\mu_i}[(y_i-1)^2J(y_i)]-D_{E,i}.
\]
两项分别来自 Bob 径向比较与环境行列式压缩。任选已证下界 \(0\le\underline b_i\le b_i^*,\ 0\le\underline e_i\le e_i^*\)。例如主证明第三节的纯化给
\[
 \underline b_i=\left[(\eta-1+\mathcal L)D_{A,i}
 +vf_i\ln v-\frac{vf_i^2}{2(1-f_i)}
 -\gamma\mathbb E_{\mu_i}[(y_i-1)^2P(y_i)]-\ln(1+e^{-\gamma/(v\eta)})\right]_+
\]
对任意 \(\gamma>0\) 有效，不需预判 \(\Delta_i\) 的符号。也可两项都取零，得到只依赖输入和旁信息的谱及相对本征基的判据。

取 \(K_0=\max(32,k)\)，用真实谱权重定义
\[
 W_i=\mathbb E_{\mu_i}\!\left([F_p(y_i)]_+\mathbf 1_{31<y_i\le K_0}\right),\quad
 C_i=\mathbb E_{\mu_i}\!\left[ \max(0,-F_p(y_i))\right]+\underline b_i+\underline e_i .
\]
于是
\[
 \frac{\mathcal A_{\mathscr D}}{M}\le
 \frac{\sum_i(W_i-C_i)}{M\ln2}-\frac{\Gamma_{\mathscr D}}k
 +\frac{3\mathcal L\ln K_0}{K_0\ln2}. \tag{T2}
\]
取精确余量时上界和左端相差至多最后一项。只取廉价下界时为充分条件。这里 \(31\) 是标量上界的符号分界附近的安全整数，高于它并不保证有正增益。

**一族有显式模量的非稳定子输入。** 令
\[
 m_k(\rho)=\frac1M\sum_i\mathbb E_{\mu_i}
           [(y_i-1)^2\mathbf1_{31<y_i\le K_0}].
\]
若某族上 \(m_k(\rho)\le h(k)\)，则由[基础推导](logdet/proof.md)的 \(G_p\le0.002311285\)，原域净余量每位至多
\[
 \frac{0.002311285\,h(k)}{\ln2}
 +\frac{3\mathcal L\ln K_0}{K_0\ln2}+\frac{\kappa_k}k . \tag{T3}
\]
允许在 \(t\to\infty\) 后以上极限形式解释。只要求中间谱比的二阶权重有显式消失速度，允许任意大维数量子记忆以及 \(K_0\) 以上的尖峰。若每个 \(\xi_i\) 与 \(\pi\otimes R_i\) 对易，就可同时对角化，\(X_i\le4T_i\) 保证有权重的 \(y_i\le4\)。即使不对易，只要每个 \(R_i\) 在支撑上的条件数至多 \(31/4\)，亦有 \(y_i\le4\lambda_{\max}(R_i)/\lambda_{\min}(R_i)\le31\)。这两种情形均直接有 \(I_c\le MR_h\)。未证明一般近容量序列满足任一条件。

## 3　真实典型分支与实际平坦根

在 \(A_k^{\otimes t}\) 上对每个当前块 \(j\)，取块外真实旁系统 \(Z=B_{<j}E_{>j}\)，纯化为 \(RA_j Z\)。用原包形状与重数投影 \(P_z\)，回拉为 \(q_z I\)。对每个非零支取等距 \(V_z=(I\otimes P_z)V/\sqrt{q_z}\)。若给两侧都标记 \(z\)，则
\[
 \sum_z q_z [S(B_z|Z)-S(E_z|Z)]-[S(B|Z)-S(E|Z)]
       =H(z|BZ)-H(z|BR).
\]
这是纯态上 \(S(EZ)=S(BR)\) 及每一分支同一等式的结果。两条件熵均在 \([0,H(q)]\)。坏支总概率至多 \((k+1)^{-3}\)，每一条件得分绝对值至多 \(k\)，与 \(c_k^{\rm s}\) 之差的绝对值至多 \(2k\)。故把原净项换为好支按 \(q_z\) 加权的净项，归一化改变量至多
\[
 9\log_2(k+1)/k+2/(k+1)^3 . \tag{T4}
\]
若对全部块环境同时做读出，改用总相关恒等式。去相干使联合环境熵增至多 \(tH(q)\)，故总相关损失在 0 与 \(tH(q)\) 之间。将坏位置重置的附加总相关损失至多每次 \(4k\) bit 乘该位置的真实坏概率，因为损失至多该位置与其余位置的互信息。两种估计对应不同实验。(T2) 先在原态上作，投影后不将 \(V_z\) 冒充逐位 Pauli 信道。

对于 R52 的实际双块最优平坦根 \(\tau=P/s\)，\(\ell=I(R:E)\)，有
\(\ell(\xi)+D_\tau(\xi)\le\ell(\tau)+c_s\) 对每个支撑在 \(P\) 的 \(\xi\) 成立，\(c_s<1/(2\ln2)\)，这里沿用原文的 bit 单位。此式控制换码字时的条件环境相对熵。(T2) 的 \(y_i\) 却比较同一码态内 \(2\xi_{A_i Z_i}\) 与 \(I\otimes R_i\) 的谱，\(Z_i\) 是前 Bob 和后环境。还没有从 R52 导出对 \(m_k\) 的控制。对这些根取物理域分块时，不能把任意 \(k\) 位边缘强制压入 \(A_k\)。沿 \(2n\) 为 \(k\) 倍数的根序列可用 (T2) 物理域版，因为 \(t(\tau)/(2n)\to Q\) 且 \(t(\tau)\le I_c(\tau)\le2nQ\)。原域版须另取 \(K_k^{\otimes t}\) 的近容量输入。

**尚未证明的具体一步。** 对每个偶数 \(k\ge6\)，只需在一列原域近容量输入上证明
\[
 \limsup_{t\to\infty}\frac1{kt}\sum_i(W_i-C_i)
 \le (\ln2)\,[\Gamma_{\rm s}/k+\varepsilon_k],\quad
 \varepsilon_k\to0\ \text{且有显式模量}. \tag{T5}
\]
则 \(r_{\rm s}(k)=\varepsilon_k+3\mathcal L\ln K_0/(K_0\ln2)\) 可用于真实式。若在当前块典型读出上工作，加 (T4) 的费用。若验收偏置上包络，再加 \(4/(k^2\ln2)\)。无条件的 \(\epsilon_p\) 在固定 \(p>0\) 时仍是常数。

## 4　原模型检验

复用交接包 rate_bridge.md 的两位物理态
\[
 \rho=\tfrac12\sum_{a=0,1}|a\rangle\langle a|\otimes|v_a\rangle\langle v_a|,
 \quad |v_a\rangle=\frac{(1-z^2)|0\rangle+(-1)^a2z|1\rangle}{1+z^2},
 \quad z=1/512 .
\]
这是实际秩二平坦输入。第一步用 \(A_1E_2\)，第二步用 \(A_2B_1\)。两步净增益的符号及区间见原包 average_gain.md，谱比列由[矩阵实验](examples/real_cut.py)复算，后两列为浮点诊断。

|步骤|净增益（bit）|谱比超过 31 的概率|此区域的中心二阶矩贡献|
|---|---:|---:|---:|
|第一步|约 \(+1.241480114\cdot10^{-6}\)|\(5.884\cdot10^{-11}\)|0.999981|
|第二步|约 \(-0.372511442169\)|0|0|

首位边缘恰为 \(\pi\)。稀有事件负担接近 1 的二阶矩，支付第一步正收益的是另一位的负收益。完整两位 \(I_c\) 约为 \(0.372506112\) bit，低于两份 hashing。它不是全域最优根。原包另有 \(A_4^{\otimes2}\) 的对应正单步例，及每个四位实际最优平坦根由外部单块竞争付清的结果。此处未假设其重复态在更大块继续最优。

令 \(d_j=S(B_j|Z_j)-S(E_j|Z_j)-c_k^{\rm s}\)，这次下标表示完整块。由[辅助量的真实实现](icc/icc.md)与[反向顺序检验](ss/NOTE_CN.md)，
\[
 \sup_{t,\rho,j}d_j= I_{\rm cc}(K_k)-c_k^{\rm s},\qquad
 \sup_{t,\rho,j}\tfrac12(d_j+d_j^{\rm rev})=Q_{\rm ss}(K_k)-c_k^{\rm s}.
\]
两者除 \(k\) 后的极限分别为 \(I_{\rm cc}(N)-Q(N)\) 与 \(Q_{\rm ss}(N)-Q(N)\)。若将每个 \(d_j\) 取正部再求和，所有输入上的每位上确界趋零当且仅当 \(Q=I_{\rm cc}\)。显式两侧对称振幅的辅助分数高于 \(0.372544878254736706117\)，单侧试探分数高于 \(0.372544971834301874253\)。故若证明对所有输入逐项正部都能消掉，就已迫使存在严格超 hashing 的无辅助码。辅助下界本身没有这个推论。

## 5　回到两条 dyadic 尾

沿用同长度重耦合与有限种子转换。若 (T5) 得证，则对于 \(6\le k\le n/6\) 的偶数 \(k\) 有
\[
 T_G(n)+T_\lambda(n)\le C(n,k)+\frac{10+(462/13)\log_2(1+k/6)}k+r_{\rm s}(k).
\]
物理域直接证明可省中项。\(C(n,k)\) 见[原 rate_bridge.md 式 (4)](baseline/continuation/rate_bridge.md)，随 \(n/k\to\infty\) 趋零。对目前的无条件结论，直接使用原恒等式与单块竞争更紧。设
\[
 B_n=\frac{\log_2(3(1-p)/p)\,\mathbb E|W-np|+5/2+30+(1038/13)\log_2(1+n/6)}n,\quad W\sim\mathrm{Bin}(n,p).
\]
由原 cmi_next.md 式 (8)、spin_recoupling.md 式 (4a)，偶数 \(n\ge6\) 时
\[
 T_G+T_\lambda\le\epsilon_p+B_n,\qquad
 T_\lambda\le\frac2n[30+(1038/13)(\log_2(1+n/6)+1)] .
\]
\(p=0\) 直接用 \(a_n=\log_2\dim A_n,\ G_n=0\)。对 \(p>0\)，第一式使用可行下界，并未求解 \(a_n\)。以主证明的有理上端代入[复算程序](examples/cmi_tail.py)得到

| \(p=.10\) 的 \(n\) | \(a_n/n\) 下界 | \(T_G+T_\lambda\) 上界 |
|---:|---:|---:|
| \(2^{16}\) | 0.351221686720441 | 0.023337781911424 |
| \(2^{22}\) | 0.371575066953479 | 0.002984401678386 |
| \(2^{30}\) | 0.372471353658186 | 0.002088114973679 |
| \(2^{48}\) | 0.372508088486227 | 0.002051380145638 |

\(T_\lambda(2^{48})<2.66\times10^{-11}\)。两条尾非负，上界不能直接相减。若取 \(0<p\le k^{-1/2}\) 且 \(k\ge625\)，则主证明 (11) 在 \(p=k^{-1/2}\) 处的值控制该整段的物理域每位净增益。原域加 \(\kappa_k/k\)。
