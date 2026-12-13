# 4　把降维接到有符号增益上

本篇区分三种精度。对 singlet 全域的两位固有综合征是**精确**分块。对某个分裂标签的环境读出是**单侧**下界。对任意高秩最优根的**整体覆盖**仍需新的论证。互补克隆沿用 R09，若干基本不等式来自数据处理、条件熵连续性与二元判别；本包把它们接到 R52 与 R54 的同一原态，没有作首创性主张。

## 1. 原错误基、陪集和两个免费综合征

以下用 \(N\) 表示作用在物理 \(n\) 位的独立 Pauli 信道，逻辑输入默认先经 \(V_n\)。\(e\in\mathbb F_2^{2n}\)，取厄米 Pauli 代表 \(U_e\)，权重 \(w_e=(1-p)^{n-|e|}(p/3)^{|e|}\)。完整环境满足
\[
\omega^E_{ef}(\rho)=\sqrt{w_ew_f}\operatorname{Tr}(U_f^\dagger U_e\rho).
\tag{1}
\]
对线性子空间 \(L\)，\(\mathcal P_L(Y)=\sum_c\Pi_cY\Pi_c\)，\(c=e+L\)。它是对角字符的有限平均，是原环境上的 CPTP 映射；保留 \(e+f\in L\) 的矩阵元。若把 \(C=e+L\) 作为经典旗标附到辅助 Bob 输出，则互补输出等价于 \(E^L=\mathcal P_L(E)\)。纯化和链式法则给
\[
\delta_L(\rho)=\ell-\ell_L=I(R:C|B)\in[0,H(C)],\qquad t^L=t+2\delta_L .
\tag{2}
\]
例如给单块两个比较态、双块一个实际根作有符号比较时，回到原 \(t_{12}-t_1-t_2\) 需加 \(2(\delta_1+\delta_2-\delta_{12})\)。R54 已给对重新优化最大值的 \(4\,\mathrm{codim}L\) 费及低余维尾。[原推导](../sources/rounds/R54.pdf)

**在完整 singlet 上可免费提取两位。** 取 \(g_X=X^{\otimes n},g_Z=Z^{\otimes n}\)，\(L_0=\{h:[h,g_X]=[h,g_Z]=0\}\)，\([\ ,\ ]\) 是辛对易型。因 \(n\) 偶且 \(iX,iZ\in SU(2)\)，两算子在每个 singlet 向量上的本征值均为 \(i^{-n}\)。错误 \(U_e\) 将码送至本征值乘以 \((-1)^{[e,g_X]},(-1)^{[e,g_Z]}\) 的联合扇区。不同扇区正交。因此 \(e+f\notin L_0\) 时 \(V_n^\dag U_f^\dag U_e V_n=0\)。这个**算子**零元也使任意参考的 \(\omega^{RE}_{ef}\) 消失。故
\[
\mathcal P_{L_0}(\omega^{RE})=\omega^{RE},\qquad
a_n^{L_0}=a_n,\quad b_n^{L_0\oplus L_0}=b_n,\quad G_n^{L_0}=G_n .
\tag{3}
\]
原单块环境变成四个大小 \(4^n/4\) 的矩阵块；双块有十六个联合块。这是常数因子的精确节省。

若要求**整个 singlet 上对全部错误完美区分的线性 Pauli 综合征**，这两位已穷尽该机制。证明如下。在 \(0<p<1/4\) 所有错误有正概率；若线性位 \([e,g]\) 的不同取值对所有码输入都落入正交 Bob 扇区，取其中一个错误为恒等，得 \(P U_hP=0\) 对所有 \([h,g]=1\) 成立，\(P=V_nV_n^\dagger\)。任意 \(|\psi\rangle\in P\) 的密度矩阵在所有与 \(g\) 反对易的 Pauli 方向上系数为零，故与 \(U_g\) 对易。每个码向量都是 \(U_g\) 的本征向量；由线性，整个码在同一本征空间中。对任一完美配对，物理 singlet 对之积都在码内。若 Pauli 串稳定此积态到一相位，其在每一对的两因子必相同（不同 Pauli 将该对送至正交 Bell 态）。任意两位置能成为一对，所以各位置的 Pauli 标签均相同。仅有恒等、全 \(X\)、全 \(Y\)、全 \(Z\) 四个线性组合。此结论量词是“全码、全错误、完美辨认该线性位”；它保留了针对某个根、近似辨认及非线性读出的研究空间。

## 2. 固定分裂的量子信息，怎样缩小成一个真实读出

给定第 3 篇式 (6) 的一个实际分裂，令 \(Z\) 为标签，\(\chi_J=I(Z:J)\)。对固定 CPTP 读出 \(D:E\to Y\)，同一个 \(D\) 作用于每个未知标签，由数据处理，
\[
\boxed{\ \gamma_Z\ge\chi_A-2\overline\chi_B+2I(Z:Y)\ },\qquad
\chi_B\le\overline\chi_B\le\chi_A\ \text{可取}\ \overline\chi_B=\chi_A .
\tag{4}
\]
第一式其实只需 \(\overline\chi_B\ge\chi_B\)。Bob 原矩阵可算时直接用 \(\chi_B\)。压缩丢失的是正号环境信息；若把有损处理后的 Bob 信息误当成 \(\chi_B\) 的上界，就会把节点信用估得过高。

取 R54 的陪集读出。记 \(\sigma=\sum q_z\sigma_z\)，\(\kappa^L=t^L(\sigma)-\sum_zq_zt^L(\sigma_z)\)，把式 (2) 在重心和各叶相减，得
\[
\begin{aligned}
r_Z&=\delta_L(\sigma)-\sum_z q_z\delta_L(\sigma_z)\\
&=I(Z:C|B)+I(Z:E)-I(Z:E^L)\ge0,\qquad
\gamma_Z=2r_Z-\kappa^L .
\end{aligned}
\tag{5}
\]
具体地，按输出熵写 \(\delta_L=S(BC)-S(B)+S(E)-S(E^L)\)，每个熵在系综中的 Jensen 差恰是对应的 \(\chi\)。两项均至多 \(H(Z)\)，还可利用 \(\delta_L(\sigma)\le H(C)\)。直接按 (4) 只压缩 Eve，省去为辅助 Bob 的 \(I(Z:C|B)\) 估账的步骤。

若可证明真实读出得到的 cq 态和计算所得 \(\widetilde\omega_{ZY}\) 有相同先验，且半迹距不超过 \(\epsilon\)，定义
\[
w(\epsilon,k)=2\epsilon\log k+(1+\epsilon)h_2(\epsilon/(1+\epsilon)).
\]
两态的 \(H(Z)\) 相等，Winter 条件熵连续性应用于 \(S(Z|Y)\)，给出 \(I(Z:Y)\ge I(Z:Y)_{\widetilde\omega}-w(\epsilon,|\mathcal Z|)\)。与 R52 式 (18) 比较：估整个 \(I(R:E)\) 要付参考维数；估**一个节点增益**只需付标签维数，二元时 \(k=2\)。在 (4) 中的实际损失为 \(2w\)；多节点按 \(2\sum_v p_v w(\epsilon_v,k_v)\) 计费。分裂初始分数 \(\bar t_X\)、终端完整泄漏或一个任意码的参考距离仍需原域控制。标准连续性来源见 [Winter](https://arxiv.org/abs/1507.07775)。

对二元标签，进一步只需一个原效应 \(0\le M\le I_E\)。令两态先验为 \(q,1-q\)，\(M\) 表示猜第一态，误判率为
\[
e_M=q\operatorname{Tr}[(I-M)\omega_+]+(1-q)\operatorname{Tr}[M\omega_-].
\]
可同时考虑常猜或翻转，使 \(e\le1/2\)。数据处理和二元 Fano 给 \(I(Z:E)\ge h_2(q)-h_2(e)\)，因为 \(H(Z|\widehat Z)\le H(Z\oplus\widehat Z)\)。结合 \(\chi_B\le\chi_A\) 得
\[
\underline\gamma_{\rm bin}=2[h_2(q)-h_2(e)]-\chi_A\ \le\ \gamma_Z .
\tag{6}
\]
对等先验正交输入，\(\chi_A=1\)。此粗界已有正信用的阈值是 \(h_2(e)<1/2\)，即 \(e<0.110027865\)（近似）。若完整经典混淆矩阵可算，可直接用 \(I(Z:\widehat Z)\) 取得更高的信用。

## 3. 两个真实、可验证的低维读出

**配对读出。** 令 \(\Delta=q\rho_+-(1-q)\rho_-\)，\(\rho_\pm\) 是嵌入物理空间的两个输入。由式 (1)，原环境中的差矩阵为 \(H=N^c(\Delta)\)。各陪集块中最优的二元检验可分别取 \(\Pi_cH\Pi_c\) 的正谱投影，合起来就是**一个**不依赖未知标签的 POVM。由迹范数变分式，
\[
 e_L=\tfrac12\!\left(1-\sum_c\|\Pi_cH\Pi_c\|_1\right).
\tag{7}
\]
用任意可认证的厄米收缩 \(J_c\)，\(\sum_c\operatorname{Tr}J_cH_c\) 是该范数和的下界；误判上界为偏置下界的 \(1/2\) 补数。若每个 \(J_c\) 相距至多 \(\eta_c\)（算子范数），偏置误差至多 \(\sum_c P(c)\eta_c\)：三角不等式给 \(\|H_c\|_1\le q\operatorname{Tr}\omega_{+,c}+(1-q)\operatorname{Tr}\omega_{-,c}=P(c)\)。

当 \(q=1/2,\ L=\langle h\rangle,\ h\ne0\)，每个 \(2\times2\) 块的对角均为零，非对角模为 \(\sqrt{w_ew_{e+h}}|\operatorname{Tr}(U_h\Delta)|\)。故**精确**
\[
1-2e_{\langle h\rangle}
=\left(\sum_e\sqrt{w_ew_{e+h}}\right)|\operatorname{Tr}(U_h\Delta)|
=\nu_p^{|h|}|\operatorname{Tr}(U_h\Delta)|,\quad
\nu_p=2\sqrt{(1-p)p/3}+2p/3 .
\tag{8}
\]
这条公式对一般相关输入成立；独立性只用于物理 Pauli **错误**的末一步。单位置非零移位的四项和为 \(\nu_p\)，零移位为 1。对互不共用错误标签的任意边集合 \(\mathcal M\)，把各 \(2\times2\) 块的符号收缩直和，在其余标签取零，得到更灵活的偏置下界
\[
 2\sum_{\{e,f\}\in\mathcal M}\sqrt{w_ew_f}\,|\operatorname{Tr}(U_{e+f}\Delta)| .
\tag{9}
\]
相位由 \(U_f^\dagger U_e\) 和已知两候选态决定；同一错误标签不可在此直和中重复计分。有非零对角时 (9) 仍是此非对角检验的下界。二元标签可以来自不对易的可行分裂；“互不共用”限制的是同一次读出的错误标签。

**互补克隆读出。** R09 已从 Pauli 非对称克隆得到一个真实环境边缘。写 \(d=2^n\)，把 \(|e\rangle\) 等距送到 \(U_e\) 的归一化向量化 \((U_e\otimes I)|\Phi_d\rangle\)，然后丢弃第二因子。该读出 \(D\) 的 Heisenberg 映射在误差 Hilbert 空间中为左乘：
\(\langle f|D^*(U_h)|e\rangle=d^{-1}\operatorname{Tr}(U_f^\dagger U_hU_e)\)。
代入 (1)，仅 \(f=e+h\) 有贡献。若 \(U_f^\dagger U_e=\alpha U_h\)，则上式矩阵元为 \(\bar\alpha\)，相位抵消。于是
\[
\operatorname{Tr}\{U_h D N^c(\rho)\}
 =\nu_p^{|h|}\operatorname{Tr}(U_h\rho).
\tag{10}
\]
令 \(\mathcal D_\nu\) 在一个 qubit 的三个无迹 Pauli 上乘 \(\nu\)，在恒等上乘 1。对固定位置集 \(S\) 再丢弃补集，Pauli 基完整性给
\(D_S N^c(\rho)=\mathcal D_{\nu_p}^{\otimes |S|}(\rho_S)\)。
取原 singlet 内任意相关分支 \(z\)，(4) 中可直接用
\[
I(Z:Y)=\chi\big(\{q_z,\mathcal D_{\nu_p}^{\otimes|S|}(\rho_{z,S})\}\big).
\tag{11}
\]
只需 \(2^{|S|}\) 阶量子态；这允许同一位置集内的非对易观测。若先做 \(\mathcal P_L\)，需保证所有要保留的位移 \(h\) 属于 \(L\)，或对丢失的项另估。原环境足以实现上述模拟，无需让 Alice 或 Bob 接触环境。对整个 singlet，一点物理边缘恒为 \(I_2/2\)，故一点克隆读出对所有标签都给零；第一个有辨识力的候选是两点。原互补克隆背景见 [R09 §3](../sources/early/printed/R09.pdf) 与 [Cerf](https://arxiv.org/abs/quant-ph/9805024)。

## 4. 原模型中一个确有正信用的例子

沿用 R52 的两个四自旋码字 \(|0_g\rangle,|1_g\rangle\)。第一个为两对 singlet 之积，第二个由两个 triplet 耦合成总自旋零。它们在前两位的 \(\langle\sigma_\alpha\otimes\sigma_\alpha\rangle\) 分别为 \(-1,1/3\)。取实际两位环境中的三个正交向量 \((|\alpha,I\rangle+|I,\alpha\rangle)/\sqrt2\) 的和投影。由式 (1)，对于两个基态，点击概率分别为 \(0,\,\gamma_p=4p(1-p)/3\)。每个向量的一次点击概率等于 \(p(1-p)(1+\langle\sigma_\alpha\otimes\sigma_\alpha\rangle)/3\)，三个求和即得。

等先验、正交码字 \(|z_g\rangle^{\otimes b}\) 构成一个原单块 singlet 系综。只要有一次点击就猜 1，则实际 \(e=(1-\gamma_p)^b/2\)，故
\[
\boxed{\ \gamma_{\rm split}\ \ge\ 1-2h_2\!\left(\tfrac12(1-\gamma_p)^b\right).\ }
\tag{12}
\]
\(p=1/5,b=15\) 时 \(e=\tfrac12(59/75)^{15}\simeq0.01367197413\)，右端约 **0.79149085 bit**。这给出 60 个物理 qubit 上这一分裂的严格正下界；每份资源的容量和一般最优根并未由此取值。独立张量一个固定混合数据态时，\(t\) 的乘积可加性令同一增益保持，故例子也能有混合叶。该读出只看每份四自旋的前两位；一个单独的 Pauli 矩量未必有同样的辨别力。

## 5. 附件的随机折叠怎样进入

若原读出有候选低 Pauli 次数表示，可以先用同一个折叠种子搜索短乘积与见证，再按式 (7) 回原块验证 \(J_c=J_c^\dagger\)、\(\|J_c\|_\infty\le1\) 及实际偏置。原块很大时需要解析的收缩界与偏置下界，或到真实读出的有认证近似；归一化 tracial 二范数小不能直接给该输入上的偏置误差。对于固定见证列表与独立于种子的权重，期望界对权重求和再取一个种子可行。若标签、权重、测量或要优化的输入随种子选择，须另证联合误差。[附件定理、反例和使用位置](../dimension_reduction/INDEX.md)

要接到第 3 篇式 (8) 的逻辑只有一步：在同一个原根，用 (4)、(6)、(7) 或 (11) 为已选各节点给下界，加上可认证的初始分数或外部竞争态，验证第 3 篇式 (8) 的余量尾。它允许缺少明显局部标签的实际根使用其他静态有符号比较。


## 6. 多步时可以只付一次环境分块费

这一点加强了 (4) 的逐节点估计。即便最优分裂要经过许多步，也可以把同一 pinching 对全部分裂增益造成的误差写成首末两项。以下各节点都使用真实 Bob 的 \(\chi_B\)，其余可认证的数值误差单列。

在单块输入 \(\xi\) 上令 \(\omega_\xi=K^c(\xi)\)，定义纯环境上的相干损失
\[
d_L(\xi)=S(\mathcal P_L\omega_\xi)-S(\omega_\xi)
=D(\omega_\xi\Vert\mathcal P_L\omega_\xi).
\]
它与 (2) 的参考泄漏损失 \(\delta_L(\xi)\) 不同。在一个重心精确的节点 \(v\)，令
\(\gamma^L_v=\chi_A-2\chi_B+2\chi_{E^L}\)；根据 Holevo 信息的定义，
\[
 \gamma_v-\gamma_v^L
 =2\left[\sum_z q_{z|v}d_L(\sigma_{vz})-d_L(\sigma_v)\right]\ge0.
\tag{13}
\]
所以对第 3 篇的精化森林，令 \(\Gamma=\sum_vp_v\gamma_v\)，
\(\Gamma_L=\sum_vp_v\gamma_v^L\)，在**整个森林使用同一个 \(L\)** 时
\[
\boxed{\quad
0\le\Gamma-\Gamma_L
=2\left[\sum_{u\,\mathrm{leaf}}p_ud_L(\sigma_u)
           -\sum_{x\,\mathrm{start}}p_xd_L(\sigma_x)\right]
\le2\sup_{\xi\in A_n}d_L(\xi).\quad}
\tag{14}
\]
相消只用 \(p_{vz}=p_vq_{z|v}\)；未分裂的初始节点两项相抵。也可在已知初始 \(x\) 后选择 \(L_x\) 并在其整棵子树固定，再对 \(x\) 加权。这里不通过随机折叠近似一个自适应过程。

**显式上限。** 在 (3) 的免费扇区内选 \(L\subseteq L_0\)，设 \(k=\mathrm{codim}_{L_0}L\)，\(C_0=e+L_0,\ C=e+L\)。逐个 \(C_0\) 块细分，得
\[
 0\le d_L(\xi)\le H(C|C_0)\le k .
\tag{15}
\]
具体地，原环境在 \(C_0\) 上本已为直和。每个归一化块上，等距拷贝精细投影标签到一个寄存器；拷贝后全态熵等于原块熵，目标边缘为 pinching 后状态，标签边缘为经典分布。由 Araki–Lieb，后状态的熵增加至多标签熵。以 \(P(C_0)\) 加权即得 (15)。Pauli 错误标签的对角权重 \(w_e\) 与输入无关，所以 \(H(C|C_0)\) 可直接用噪声分布计算。还可保留 (14) 的负起点项，用真实叶的较小相干损失进一步加强。

将第 3 篇式 (7) 中的真实 \(\Gamma\) 换成 \(\Gamma_L\)，保留原锚分数 \(\bar t_X\) 和同一外部竞争态。由于 \(x\mapsto\max(x,t_K(\zeta))\) 与 \(x\mapsto[x]_+\) 均为 1-Lipschitz，在**同一根、同一树**上，单块得分下界损失至多 \(2k\)；由它构造的 \(G_n\) 上证书增加至多 \(4k\)。该比较对每棵树逐点成立，因而在同一允许域中可再对树取优化。取 \(k(n)=\min(2n-2,\lceil\log_2(n+1)\rceil)\)，用 \(\lceil\log(2^jn+1)\rceil\le\log(n+1)+j+1\)，证明
\[
 \boxed{
 T_{4k}(n)\le \frac{4[\log_2(n+1)+2]}{n}.
 }\tag{16}
\]
若直接用压缩后的下界证明覆盖，可将它代入 (3.7)，无须再加 $4k$。式 (16) 衡量以压缩值代替同树完整值的最大代价。

这是**在原锚点上、整棵精化树的环境读出近似费**的有效尾；R54 的 \(4\,\mathrm{codim}L\) 比较则是两条换了信道的最优值之差。两者解决不同的问题，沿本篇路线无需把两笔费用机械叠加。对 \(k=O(\log n)\)，块维数一般仍为指数级；求真正的覆盖或大幅压到小块，仍需 (8) 的见证或实际首末相干差控制。

**允许沿树调整的情形。** 给每个内节点 \(v\) 一个 \(L_v\subseteq L_0\)，允许依赖已经发生的历史。将 (13) 对所有节点相加，除首末项，还剩
\[
 2\sum_{\substack{v\,\mathrm{internal}\\v\ \mathrm{not\ a\ start}}}
 p_v\big[d_{L_{\mathrm{parent}(v)}}(\sigma_v)-d_{L_v}(\sigma_v)\big].
\tag{17}
\]
当沿路径 \(L_v\subseteq L_{\mathrm{parent}(v)}\)，新 pinching 再细分从前的块，熵单调增加，故 (17) 非正。此时 \(2\max_v\mathrm{codim}_{L_0} L_v\) 依然是统一上界，并可替换为末端父节点的实际条件熵加权上界。允许非嵌套切换时仍有精确 (17)，其正部要计入账本。原 CP 树中若某一步会改变非选择态，(13) 的重心前提需重新核实；上述定理首先适用于构造单块竞争输入的静态树。
