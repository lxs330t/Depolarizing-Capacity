# 左端的局部等号定理与临界律

2026-12-13，研究推导，尚未外部同行复核。本文讨论一个与块长无关的全混态邻域。比较的是相干信息最大化中使用的候选输入，未对所有无限制输入证明等号。

## 1　结论

取总错误概率 p，\(q=p/3,w=1-p,\eta=1-4q,\nu=2\sqrt{wq}+2q\)。令 \(p_\times\) 是 \(\nu=\eta^2\) 在 \((0,1/4)\) 的唯一根，等价于 \(\eta^3+\eta^2=1\)。写 \(g=\ln(\nu/\eta^2)\)，\(H=1-h_2(p)-p\log_2 3\)。对 \(\tau_0>0\)，定义受限增益
\[
 G_{\tau_0}(p)=
 \sup_{\substack{n\ge1,\ \rho\ {\rm state}\\ 2^n\|\rho\|_\infty\le 1+\tau_0}}
 \left\{\frac{I_c(\rho,N_p^{\otimes n})}{n}-H(p)\right\}.
\]
这里 \(I_c\) 用 bit。存在与 n 无关的常数 \(\tau_*>0\)，使任取固定 \(0<\tau_0\le\tau_*\)，都有
\[
 \boxed{\begin{aligned}
 G_{\tau_0}(p)&=0 &&(0\le p\le p_\times),\\
 G_{\tau_0}(p)&>0 &&(p_\times<p\le1/4),\\
 \ln G_{\tau_0}(p)
 &=\frac{\ln\nu_\times}{2g}
 \left[\ln(1/g)+\ln\ln(1/g)+O(1)\right] &&(g\downarrow0).
 \end{aligned}} \tag{L}
\]
第一行中达到等号的有限块输入只有全混态。全混态邻域只要求上侧算子界，允许有零本征值，允许任意非交换 Pauli 展开，未要求稳定子、固定谱、乘积结构或低重量项消失。本证明只给 \(\tau_*\) 的存在性，不保证它有大的数值。因为该限制不在取张量幂时自动保持，\(G_{\tau_0}+H\) 是受限相干信息包络，不把它称为一个新的操作容量。

更一般地，定理给出一个在 Bob 输出上表述的排除判据。第二、三节的关键是把固定低重量部分的二阶系数恢复为一半，同时对任意高重量扰动保持一致。直接用二次型粗界会损失因子 2，不能保证重量 1 的符号。

## 2　两个二次型

下文熵和散度用 nat。设 \(d=2^n,\ \pi=I/d,\ \tau=\operatorname{Tr}/d\)。记
\[
 \rho=(I+A)/d,\quad A=\sum_{P\ne I} c_P P,\quad
 B=N_p^{\otimes n}\rho=(I+Y)/d,\quad
 Y=\sum_{P\ne I} \eta^{|P|}c_P P,
 \quad \chi=\tau Y^2 .
\]
环境为 \(W+U=(N_p^c)^{\otimes n}\rho\)，\(W=\operatorname{diag}(w,q,q,q)^{\otimes n}\)。环境对角恒为 W，故以 \(D_E=D(W+U\Vert W)\)，\(D_B=D(B\Vert \pi)\) 记，
\[
 (I_c-nH)\ln2=D_E-D_B . \tag{21}
\]
所有后续估计先只在 \(p_\times\) 附近的固定紧邻域做，故单位置的非零概率和 \(\eta\) 一致离零。

固定整数 m，以 L 表示重量 \(1,\ldots,m\) 的部分，以 T 表示其余项，应用到 \(A,Y,U\) 和平方量 \(\chi\) 上。定义
\[
 K_s(Z)=(1-s)L_Z+sR_Z,\qquad
 J(V)=\int_0^1\langle V,K_s(W)^{-1}V\rangle\,ds,\qquad
 J_L=J(U_L),\quad J_T=J(U_T).
\]
这里 \(L_Z,R_Z\) 为左右乘，内积是通常 Hilbert–Schmidt 内积。矩阵元按 Pauli 标签差分离，因此即使在每个固定 s，低重量与高重量也正交。令 \(\ell=\ln(w/q)\)，令 \(S_j\) 为独立对称步的 j 步和，每步在 \(\pm1\) 各有概率 \(\sqrt{wq}/\nu\)，在 0 有概率 \(2q/\nu\)。则
\[
 J(U)=J_L+J_T=\sum_{P\ne I}\nu^{|P|}c_P^2 b_{|P|},\qquad
 b_j=\mathbb E\frac{S_j\ell/2}{\sinh(S_j\ell/2)}. \tag{22}
\]
零点取连续值。事实上 \(U_{ef}=\sqrt{W_eW_f}\tau(P_fP_e A)\)，不同字在矩阵元上支撑不交。积分产生 \(W_eW_f(\ln W_e-\ln W_f)/(W_e-W_f)\)。按 \(\sqrt{W_eW_f}\) 重加权即得 (22)。

在本紧邻域存在 \(0<c<C\) 和 \(0<\gamma<1\)，使
\[
 c/\sqrt j\le b_j\le C/\sqrt j,\qquad \sup_{j\ge1}b_j\le1-\gamma . \tag{23}
\]
上界可用 Fourier 反演。单步特征函数 \(1-\alpha+\alpha\cos t\)，\(\alpha=2\sqrt{wq}/\nu\) 一致离开 0 和 1，在 \([-\pi,\pi]\) 的模至多 \(e^{-c' t^2}\)。故最大原子 \(O(j^{-1/2})\)，且核函数在整数格上一致可和。下界保留 \(S_j=0\)，条件于非零步数为偶数的概率有一致正下界，中心二项概率至少为 \(c''/\sqrt j\)。每个固定 j 有正概率离开 0，紧性与一致衰减给最后一条。

## 3　局部比较引理

假设 \(d\|B\|_\infty\le K\)（这里 K 为固定的实数上限，\(K\ge1\)）。对于 \(0<\chi\le1\)，存在不依赖块长和输入的常数，使
\[
 \begin{split}
 D_B&\ge\tfrac12\chi_L+\tfrac1{2K}\chi_T-C_{m,K}\chi^{5/4},\\
 D_E&\le\tfrac12 J_L+J_T+C_m\chi^{1/4}(\chi+J_T).
 \end{split} \tag{24}
\]
这里不假设 W 的最小特征值有与 n 无关的下界。

**Bob 端。** 用
\[
 D_B=\int_0^1(1-u)\int_0^1
 \langle Y,K_s(I+uY)^{-1}Y\rangle_\tau ds\,du,
\]
内积用归一化迹。公式来自负熵的二阶导，末端奇异时取极限。对任意正定算子 M 和任意测试 Z，
\[
 \langle V,M^{-1}V\rangle=
 2\Re\langle V,Z\rangle-\langle Z,MZ\rangle+
 \|V-MZ\|_{M^{-1}}^2 . \tag{25}
\]
令 \(M=K_s(I+uY)\)，\(Z=Y_L\)。由 qubit 超收缩（[King 2012](https://arxiv.org/abs/1210.8412) 的 \(2\to4\) 收缩），任意 Pauli 次数至多 m 的算子 \(L=L^\dagger\) 有
\(\|L\|_{4,\tau}\le3^{m/2}\|L\|_{2,\tau}\)。确实可先把每个 Pauli 系数乘 \(3^{|P|/2}\) 再应用收缩。
因此 \(\|Y_L\|_{4,\tau}\le C_m\sqrt\chi\)，\(\|Y\|_{4,\tau}\le C_K\chi^{1/4}\)，
\(\|K_s(Y)Y_L\|_{2,\tau}\le C_{m,K}\chi^{3/4}\)。
于是 (25) 的前两项为 \(\chi_L+O_{m,K}(\chi^{5/4})\)。因 \(M\preceq K I\)，余项至少为
\(K^{-1}(\chi_T-O_{m,K}(\chi^{5/4}))\)。积分得第一式。

**环境端的低重量测试。** 对 \(K_0'=K_s(W)\) 定义 \(Z_*= (K_0')^{-1}U_L\)。以下构造 \(\widetilde Z\)，对所有 s 一致满足
\[
 \|Z_*-\widetilde Z\|_{K_0'}\le C_m\chi^{3/4},\qquad
 \|K_s(U)\widetilde Z\|_{(K_0')^{-1}}\le
 C_m\chi^{1/4}\|U\|_{(K_0')^{-1}} . \tag{26}
\]
原因在于低重量矩阵只移动有限个环境谱层。写 \(U_L=W^{1/2} M_L W^{1/2}\)，其中
\((M_L)_{ef}=\tau(P_e A_L P_f)\)（迹循环）。这是把左乘 \(A_L\) 写在正交归一的 Hermitian Pauli 基中。特别有
\[
 \operatorname{Tr}W M_L^4=\tau A_L^4\le C_m\chi^2,
\]
因为每个对角元都等于 \(\tau A_L^4\)，并且 \(\tau A_L^2\le\eta^{-2m}\chi\)。

将 \(M_L\) 按行、列 Pauli 重量之差 \(j\in[-m,m]\) 分为 \(M_j\)。设 \(\Pi_k\) 投影到重量 k，\(\mathcal P\) 表示按重量压缩。则
\(M_j=\sum_k\Pi_{k+j}M_L\Pi_k\)，
\(M_j^\dagger M_j\preceq\mathcal P(M_L^2)\)，另一方向同理。在每一重量子空间上 W 是标量，平方的迹单调性和压缩 Schwarz 给
\[
 \operatorname{Tr}W (M_j^\dagger M_j)^2,\ 
 \operatorname{Tr}W (M_j M_j^\dagger)^2
 \le\operatorname{Tr} W M_L^4\le C_m\chi^2 .
\]
\(Z_*\) 就是 \(\sum_j d_j(s)M_j\)，其中 \(d_j(s)=\sqrt v/((1-s)v+s)\)，\(v=(q/w)^j\)，故系数绝对值一致有界。把每个 \(M_j\) 在每对谱块间的奇异值截在 \(\chi^{1/4}\)，得 \(\widetilde M_j\)，定义 \(\widetilde Z=\sum_j d_j(s)\widetilde M_j\)。由
\((z-\chi^{1/4})_+^2\le z^4/\sqrt\chi\) 和以上两个四阶界得到 (26) 第一式。

对任何矩阵 U，右乘 \(\widetilde M_j\) 只把列重量改变 j 的绝对值所给的层数。范数 \(\|\cdot\|_{(K_0')^{-1}}^2\) 在 \((e,f)\) 元上的权为
\(((1-s)W_e+sW_f)^{-1}\)，改变这列时权值比至多 \((w/q)^m\)。固定行并逐个列块应用奇异值上界，得到
\(\|U\widetilde M_j\|_{(K_0')^{-1}}\le (w/q)^{m/2}\chi^{1/4}\|U\|_{(K_0')^{-1}}\)。
左乘同理，求和证得第二式。这一步避免了对巨大条件数的直接估计。

**完成环境估计。** 写 \(j_s=\|U\|_{(K_0')^{-1}}^2,\ j_{s,L},j_{s,T}\) 类似，\(j_{s,L}\le C_m\chi\)，后者由固定谱层比及二阶矩得出。令 \(M=K_s(W+uU)\succeq(1-u)K_0'\)，在 (25) 取 \(V=U,Z=\widetilde Z\)。因 \(U_T\) 与 \(Z_*\) 正交，且 \(\|Z_*\|_{K_0'}^2=j_{s,L}\)，(26) 与加权 Cauchy 给
\[
 \begin{aligned}
 2\Re\langle U,\widetilde Z\rangle-\langle\widetilde Z,M\widetilde Z\rangle
 &\le j_{s,L}+C_m\chi^{1/4}(\chi+j_s),\\
 \|U-M\widetilde Z-U_T\|_{(K_0')^{-1}}
 &\le C_m(\chi^{3/4}+\chi^{1/4}\sqrt{j_s}).
 \end{aligned}
\]
具体地，第一行测试替换的交叉误差至多 \(C_m\chi^{3/4}\sqrt{j_s}\)，由 \(2\sqrt{\chi j_s}\le\chi+j_s\) 即可。第二行来自 \(K_0' Z_*=U_L\)。因此
\[
 (1-u)\|U-M\widetilde Z\|_{M^{-1}}^2
 \le j_{s,T}+C_m\chi^{1/4}(\chi+j_s).
\]
对 (25) 整体乘 \(1-u\) 在 \(s,u\in[0,1]\) 积分即得 (24)。只有低重量前两项保留了 \(\int_0^1(1-u)du=1/2\)，任意高重量尾无需能在算子范数下线性化。

## 4　从局部比较到真实增益上界

任意固定 K，先由 (23) 选充分大的固定 m，使 \(2C/\sqrt{m+1}\le1/(8K)\)。根处 \(\nu=\eta^2\)，在根的足够小右邻域 \(e^{gm}(1-\gamma)\le1-\gamma/2\)。于是 \(J_L\le(1-\gamma/2)\chi_L\)。对 \(g>0\) 充分小定义
\[
 L_g=\ln(1/g),\qquad
 J_-=\left\lfloor\frac{L_g+\ln L_g-C_-}{2g}\right\rfloor .
\]
取足够大的固定 \(C_->0\)。在 \(m+1\le j\le J_-\)，\(C e^{gj}/\sqrt j\le1/(8K)\)。其对数是凸函数，只需检查两端，右端极限 \(C\sqrt2 e^{-C_-/2}\) 可任意小。在 \(g=0\) 取 \(J_-=\infty\)。

将 \(J_T\) 在 \(J_-\) 处分开。由 (24)，存在 \(\delta_K>0,c_K>0,C_K'>0\)，只要
\[
 d\|B\|_\infty\le K,\qquad \chi\le\delta_K,
\]
就有
\[
 \boxed{\displaystyle
 D_E-D_B\le -c_K\chi+
 C_K'\sum_{|P|>J_-}\nu^{|P|} c_P^2 .}
 \tag{27}
\]
这里先固定 m 和 K，再缩小 \(\delta_K\) 使 \(\chi^{1/4}\) 各项能被主项余量吸收。在 \(p=p_\times\) 尾和为零，故这给出任意峰值常数 K、足够小二阶偏差下的符号结论。

取 \(K=2,\tau_*=\min(1,\delta_2)\)。如果 \(d\|\rho\|_\infty\le1+\tau_*\)，则由保幺性和迹归一化，
\[
 d\|B\|_\infty\le1+\tau_*,\quad
 \chi\le\tau A^2=d\operatorname{Tr}\rho^2-1\le\tau_* .
\]
由 (27) 在根处严格排除非全混输入，较小 p 利用对每个固定输入 \(D_E-D_B\) 随 p 非减。证明单调性只须把增噪写成 Bob 再过一层退极化，环境丢掉新增部分可恢复原环境，基准全混输入对应的状态也服从同一数据处理。对于 \(g>0\)，得到 \(G_{\tau_0}(p)\le C'\nu^{J_-}\)。

## 5　匹配下界与解释

取固定 \(0<z\le\min(\tau_0,1/2)\)，对恰好 j 位的全重量 Pauli 字 P 取
\(\rho=(I+zP)/2^j\)。则 \(-z W\preceq U\preceq z W\)，因为互补映射正。于是二阶积分下界给
\(D_E\ge z^2\nu^j b_j/[2(1+z)]\)，另一端由二阶散度给 \(D_B\le z^2\eta^{2j}\)。由 (23) 取足够大的固定 \(C_+\)，
\[
 J_+=\left\lceil\frac{L_g+\ln L_g+C_+}{2g}\right\rceil
\]
能使 \(c e^{g J_+}/\sqrt{J_+}>4(1+z)\)。因此
\[
 G_{\tau_0}(p)\ge c_z\,\nu^{J_+}/J_+^{3/2}.
\]
更大 p 由单调性继承正性。两端取对数，\(\ln\nu=\ln\nu_\times+O(g)\)，得到 (L)。

**对全体输入的意义。** 上轮多层稳定子构造在根右侧提供 \(\exp[-O(1/\sqrt g)]\) 量级的下界。若使用上轮结果，则任何固定在 (L) 输入邻域内的候选，即使长度任意，也无法在临界处达到真实最优增益。更一般地，若 \(d\|B\|_\infty\le K,\chi\le\delta_K\) 而每次使用增益至少 \(e^{-C/\sqrt g}\)，(27) 强迫
\[
 \ln(d\operatorname{Tr}\rho^2)\ge
 |\ln\nu|J_- -C/\sqrt g-O_K(1).
\]
对归一化投影码，左端就是按 nat 计的输入冗余度 \(\ln(d/\operatorname{rank}\rho)\)。因此两端同为平方根指数的可能图像对输入提出明确要求。左端真正最优的编码要么离开 Bob 的小二阶偏差或有界峰值区，要么使用随噪声剧烈增长的输入冗余。本推导不能排除在 \(p_\times\) 已有别的非局部最优解。

