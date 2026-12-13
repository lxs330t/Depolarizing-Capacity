# 反可降解端的通用指数常数

独立推导，2026-12-13。尚未经同行复核。本篇可独立于前一轮的端点上界阅读。相对熵和互信息取 nat，容量以 bit/次计。

## 1　命题

令 \(B=N_p,\ E=N_p^c\)，三个非恒等 Pauli 各以 \(q=p/3\) 发生，\(w=1-p,\ r=\sqrt{wq},\ \eta=1-4q,\ \nu=2r+2q\)。令
\[
 \epsilon=\tfrac14-p,\quad d=\sqrt\epsilon,\quad
 C=224/27,\quad j_*=7/9,\quad a_*=2/3,\qquad
 b_-=\pi^2\sqrt{\frac{a_*^2}{4j_* C}}
     =\pi^2\sqrt{27/1568}=1.29511578995\ldots.
\]
对任意 \(0<b<b_-\)，存在 \(d_b>0\)，使 \(0<d<d_b\) 时
\[
 Q(B)\le Q_{\rm ss}(B)\le e^{-b/d}. \tag{1}
\]
这是渐近判据。此处没有给 \(d_b\) 的显式数值，若需要某一具体小 \(\epsilon\) 的有限常数可用旧稿的非渐近式。最重要的是量词对全部参考维数一致。

对任意非负迹一态对 \(P,Q\)，写
\[
 A(P,Q)=\operatorname{Tr}\sqrt P\sqrt Q .
\]
给任意 \(n\) 和任意输入态对，可额外携带任意同一参考系统。用 \(A_B,A_E\) 表示全 \(B^{\otimes n}\)、全 \(E^{\otimes n}\) 的输出重叠。另有
\[
 \boxed{A_E\le(1+e^{-b/d})^n A_B,\qquad
 1-A_E\ge(1-e^{-b/d})^n(1-A_B).} \tag{2}
\]
同样两式适用于把平方根重叠换为任一固定 \(0<\alpha<1\) 的 \(\operatorname{Tr}P^\alpha Q^{1-\alpha}\)。阈值可依赖于 \(\alpha\)。(2) 特别控制 \(A_B\) 已经指数小时的相对误差。

## 2　变分式和一次观测量提升

对一位物理输入和参考系统上的任意满秩态对 \(\rho,\sigma\)，记其参考边缘为 \(R,S\)，Bloch 系数为 \(X_i=\operatorname{Tr}_A(\sigma_i\rho),Z_i=\operatorname{Tr}_A(\sigma_i\sigma)\)。用 \(P,Q\) 表示同一输出端的两态。对 \(t=e^u\) 设
\[
 K_{P,Q}Y=PY+tYQ,\quad
 f_{P,Q}=\max_Y(2\Re\langle P,Y\rangle-\langle Y,K_{P,Q}Y\rangle).
\]
优化遍历所有复矩阵，内积为 Hilbert–Schmidt 内积，第一变元取共轭。解为 \(Y=K_{P,Q}^{-1}P\)，代入其他候选时的损失恰为与最优解之差的 \(K_{P,Q}\) 范数平方。在各自谱基下 \(Y_{ab}=p_a\langle a|b\rangle/(p_a+tq_b)\)，故
\[
 D(P\Vert Q)=\int (f_{P,Q}-(1+t)^{-1})du,\quad
 A_\alpha(P,Q)=\frac{\sin\pi\alpha}{\pi}\int t^{\alpha-1}(1-f_{P,Q})\,du .\tag{3}
\]
第二式由 \(\int_0^\infty y^{\alpha-1}(1+y)^{-1}dy=\pi/\sin\pi\alpha\) 直接得出。积分均在整条 u 实轴上。

写 Bob 最优解为 \(I H_0+\sum_i\sigma_i H_i\)，张量号省略，\(H=(H_1,H_2,H_3)\)。在这个三分量矩阵空间上定义自伴算子
\[
 R_0 H=(RH_i)_i,\qquad S_0 H=(H_i S)_i,\qquad
 (L H)_i=-\mathrm i\sum_{jk}\varepsilon_{ijk}X_kH_j,\quad
 (M H)_i=\mathrm i\sum_{jk}\varepsilon_{ijk}H_j Z_k .
\]
记 \(K=R_0+tS_0,\ T=L+tM\)。有 \(-R_0\le L\le2R_0\) 及 \(-S_0\le M\le2S_0\)。下界来自 \(\operatorname{Tr}\rho YY^\dagger\ge0\) 或 \(\operatorname{Tr}\sigma Y^\dagger Y\ge0\)，取 \(Y=\sum\sigma_i H_i\) 即可。上界用 \(-R\le X_k\le R\) 归一化后每块范数至多 1，每行列只含两块。右乘同理。下文使用的固定算子对为
\[
 A=R_0+L/4,\quad D_0=S_0+M/4,\qquad
 W=A+tD_0=K+T/4,\quad V=T-K/2.
\]
有 \(3K/4\le W\le3K/2\)。字母 \(D_0\) 只在本篇表示正算子。

在环境误差基 \(|0\rangle,|1\rangle,|2\rangle,|3\rangle\) 中选取
\[
 U_i=|0\rangle\langle i|,\quad V_i=|i\rangle\langle 0|,\quad
 G_i=\mathrm i\sum_{jk}\varepsilon_{ijk}|k\rangle\langle j|.
\]
互补信道取 \(E^\dagger(|i\rangle\langle j|)=\sqrt{w_iw_j}\sigma_i\sigma_j\)，其中 \(\sigma_0=I\)。给实三元组 \(v=(a,b,c)\) 写 \(T_i(v)=aU_i+bV_i+cG_i\)，则
\[
 E^\dagger T_i(v)=[r(a+b)+2qc]\sigma_i ,
\]
\[
 E^\dagger(T_i(v)T_j(v)^\dagger)
 =\alpha_L(v)\delta_{ij}I+\mathrm i\beta_L(v)\sum_k\varepsilon_{ijk}\sigma_k,
\qquad
 \alpha_L=wa^2+qb^2+2qc^2,\quad \beta_L=2rac+q(b^2+c^2).
\]
\(E^\dagger(T_i(v)^\dagger T_j(v))\) 用 \(\alpha_R,\beta_R\)，把 a,b 互换即可。直接相乘也给不同参数的双线性版本，混合项为对称极化，特别是 \(2rac\) 变为 \(r(ac'+ca')\)。所以候选 \(IH_0+\sum_i T_i(v)H_i\) 的纯向量部分二次代价为
\[
 \langle H,Q(v,v)H\rangle,\quad
 Q(v,v)=\alpha_L R_0+\beta_L L+t(\alpha_R S_0+\beta_R M).
\]
多个参数与多个向量的线性组合按同样双线性式求和。只要总的一次矩为 \(\eta\sigma_i H_i\)（对 i 求和），标量项、交叉项和变分式的线性项都与 Bob 完全相同。故 \(f_B-f_E\) 至多为候选向量代价减 \(\langle H,(K+\eta T)H\rangle\)。

## 3　三个方向

取
\[
 v_0=\frac{\eta}{\nu}(1,1,1)+\tfrac49 d^2 v_s,\qquad
 v_s=(1,1,-r/q),\qquad v_a=(1,-1,0).
\]
后两者一次矩为零。在环境候选上分别用 \(H,F,G\) 乘 \(v_0,v_s,v_a\)。逐项展开，在 \(d\to0\) 得
\[
 \begin{aligned}
 Q(v_0,v_0)-(K+\eta T)&=C d^2 W+O(d^4 K),\\
 Q(v_0,v_s)&=-\tfrac23 V+O(d^2K),\\
 Q(v_0,v_a)&=a_*(A-tD_0)+O(d^2K),\\
 J:=Q(v_a,v_a)&=(w+q)K+qT=j_* W-\tfrac19 V+O(d^2K).
 \end{aligned} \tag{4}
\]
这里 \(O(d^kK)\) 的意义是以 \(K^{-1/2}\) 左右合同后算子范数为 \(O(d^k)\)，常数与参考维数无关。为核对常数，\(\eta/\nu=1+4d^2+O(d^4)\)，第一行在加入 \(v_s\) 之前是 \(d^2(8K+8T/3)\)。对称修正增加 \((4/9)d^2(2K/3-4T/3)\)，恰为 \(Cd^2 W\)。其余二次项均统一为 \(O(K)\)。

我们会用两种积分权重 \(\mu(u)\)，分别为 1 和 \(t^{\alpha-1}\sin(\pi\alpha)/\pi\)。写
\[
 \Delta=\int \mu(f_B-f_E)\,du,\qquad
 N=\int\mu\langle H,WH\rangle du.
\]
若 \(\Delta>0\)，则有
\[
 \int\mu\bigl(\|VH\|_{W^{-1}}^2+\|(A-tD_0)H\|_{W^{-1}}^2\bigr)\,du=O(d^2N). \tag{5}
\]
确实，分别单独允许 \(v_s,v_a\) 的修正。各取向量 \(-c W^{-1}Q(v_0,v_\bullet)H\)，其中 c 为充分小的固定正常数。由于二次代价至多为常数乘 W，交叉项至少抵掉正常数乘 \(\|Q(v_0,v_\bullet)H\|^2_{W^{-1}}\)。对两条不等式分别积分，使用 \(\Delta>0\) 与 (4) 得 (5)。若 \(N=0\)，基础候选已保证 \(\Delta\le0\)。

## 4　参考维数一致的频率成本

取 \(\Lambda=D_0^{-1/2} A D_0^{-1/2}\)，在它的固定谱基上设
\[
 U(u)=(\Lambda+t)^{1/2}D_0^{1/2},\quad
 h=\sqrt\mu\,U H,\quad
 Z=(\Lambda-t)(\Lambda+t)^{-1},\quad
 V'=U^{-\dagger}VU^{-1}.
\]
于是 \(U^\dagger U=W,\ U^{-\dagger}(A-tD_0)U^{-1}=Z\)。
(5) 给 \(\|h\|^2=N\)、\(\|Zh\|+\|V'h\|=O(d)\sqrt N\)，本节以下范数均为 u 上的向量值 \(L^2\) 范数。Z 每个方向是 \(-\tanh((u-\ln\lambda)/2)\)。有 \(\partial_u Z=-(I-Z^2)/2\)。\(V'\) 与一阶导数算子范数一致有界。事实上 \(V\) 与其导数均为 \(O(K)\)，且 \(U'U^{-1}=t/(2(\Lambda+t))\) 范数至多 \(1/2\)。

对任一固定 \(0<v<\pi\)，有
\[
 \int_{|\omega|>\Omega}\|\widehat h(\omega)\|^2d\omega
 \le C_v\,\mathcal M\,e^{-2v\Omega}. \tag{6}
\]
这里 \(\widehat h\) 用 \(e^{-\mathrm i\omega u}\) 的酉 Fourier 约定。按需要可取以下三种 \(\mathcal M\)。

* \(\mu=1\)，比较 \(\rho=\rho_{UFA},\sigma=\rho_U\otimes\rho_{FA}\) 时取 1。这一行的 U 是信息寄存器。
* \(\mu=t^{\alpha-1}\sin(\pi\alpha)/\pi\) 可取 \(A_{\alpha,B}\) 或 \(1-A_{\alpha,B}\) 中较小者。
* \(\mu=1\)，任意态对也可取 \(D_B=D(P_B\Vert Q_B)\)。

证明如下。把 \(t\) 换成 \(t e^{\mathrm i v}\) 作解析延拓，只延拓解及系数，不延拓共轭。因 \(|\lambda+t e^{\mathrm i v}|\le\lambda+t\)，\(W\asymp K\) 且 Bob 态满足 \(c I\otimes R\le P_B\le C'I\otimes R\)（另一态同理），移线后的范数平方至多为常数乘
\[
 \int\mu\|Y_B(te^{\mathrm i v})-I\otimes J(u)\|_{K_{P_B,Q_B}(t)}^2du
\]
对任意参考矩阵 J 均可。这里下界来自 Bob 含固定比例的全混输出，上界来自 \(\rho\le2I\otimes R\)。对 \(A_{\alpha,B}\) 这一尺度，取实轴上的参考最优解 \(J=K_{R,S}^{-1}R\)。实轴距离平方为 \(f_B-f_{R,S}\)，加权积分等于 \(A_{\alpha,\rm ref}-A_{\alpha,B}\)。由 \(P_B\ge(1-\eta)I/2\otimes R\) 及 Q 的对应界，对 \(\alpha,1-\alpha\) 两个幂用算子单调性再用正算子迹配对，得到
\(A_{\alpha,B}\ge(1-\eta) A_{\alpha,\rm ref}\)。故这部分至多是常数倍的 \(A_{\alpha,B}\)。余下的移线差 \(\|Y_B(te^{\mathrm i v})-Y_B(t)\|^2_{K_{P_B,Q_B}(t)}\) 在各自谱基下去掉权重 \(p_a|\langle a|b\rangle|^2\) 后，以 \(y=tq_b/p_a\) 记，有
\[
 \frac{y^2|1-e^{\mathrm i v}|^2}{(1+y)|1+ye^{\mathrm i v}|^2}
 \le 4\tan^2(v/2)\frac{y^2}{(1+y)^3}
 \le 4\tan^2(v/2)\frac y{1+y}.
\]
所以此项可由常数乘 \(1-f_B\) 控制，积分给同一尺度。这里必须减去实轴参考解。如果直接减去恒等矩阵，实轴代价会是 \(f_B-1+t\)，在大 t 处不再可积。

取 \(I\otimes J=I/(1+t e^{\mathrm i v})\) 则由
\[
 \frac{p_a}{p_a+z q_b}-\frac1{1+z}
 =\frac{z(p_a-q_b)}{(p_a+z q_b)(1+z)}
\]
得到实轴上的 \(\sec^4(v/2)(f_B-1/(1+t))\)。由 (3) 给出后两类估计。
对第一类取实轴参考最优解 \(J=K_{R,S}^{-1}R\)。实轴上的距离平方积分为 \(I(U:B|F)\le2\ln2\)。谱基计算给
\[
 \int\|Y_B(te^{\mathrm i v})-Y_B(t)\|_{K_{P_B,Q_B}(t)}^2du\le2\tan^2(v/2),
\]
其中用到 \(\int_0^\infty y(1+y)^{-3}dy=1/2\)。在每个固定满秩例子上，非标量系数在负无穷为 \(O(t)\)，在正无穷为 \(O(t^{-1})\)，乘上 \(U\sqrt\mu\) 仍在闭子带上指数衰减。沿两侧移线再作 Plancherel 即给 (6)。


## 5　最窄可用窗口

设 \(\Delta>e^{-b/d}\mathcal M\) 沿某列 \(d\to0\) 成立。由 (4)，\(N\ge \Delta/(C d^2+O(d^4))\)。选
\[
 \frac{b}{2v}<L_0<\frac{\pi a_*}{4\sqrt{j_* C}},\qquad 0<v<\pi
\]
可行，因为 \(b<b_-\)。由 (6)，频带 \(|d\omega|>L_0\) 的相对质量趋零。

取实值光滑紧支撑函数 m，令 \(\mathcal P\) 为乘子 \(\mathrm i m(d\omega)\) 的 Fourier 算子。它是反自伴的。对算子值乘法 Z 有
\[
 [Z,\mathcal P]=-d Z' m'(d(-\mathrm i\partial_u))+O(d^2),\qquad
 [V',\mathcal P]=O(d). \tag{7}
\]
第二个式子左侧的 \(V'\) 指第 4 节的归一化算子。证明只需把卷积核写成 \(d^{-1}k((u-v)/d)\)，对 \(Z(u)-Z(v)\) 作一阶 Taylor 展开。余项由二阶导数一致界及 \(\int |x|^2|k(x)|dx<\infty\) 控制。第一项的符号可由 \([u,\mathrm i m(d(-\mathrm i\partial_u))]=-d m'(d(-\mathrm i\partial_u))\) 核对。对 \(V'\) 使用一阶导界。结果不依赖谱中心数目。

在 (4) 的候选中取 \(F=0\)，令 \(\sqrt\mu U G=-d\,\mathcal P h\)。逐个 u 可用任意候选，所以变分式允许这样取。由 (5)、(7)，
\[
 2\Re\langle Zh,\mathcal P h\rangle
 =\langle h,[Z,\mathcal P]h\rangle
 =\frac d2\langle h,m'(d(-\mathrm i\partial_u))h\rangle+O(d^2N),
 \quad \|V'\mathcal P h\|=O(d)\sqrt N.
\]
在第一式中去掉 \(Z^2\) 只产生 \(O(d^2N)\)，因为 \(\|Z^2h\|\le\|Zh\|\)。代回二次代价，得到
\[
 \Delta\le d^2\int\left(C-\frac{a_*}{2}m'(d\omega)+j_*m(d\omega)^2\right)
             \|\widehat h(\omega)\|^2d\omega+O(d^3 N). \tag{8}
\]
关键在于 (5) 中的对称修正保证了最后系数可用 \(j_*=7/9\)，若只取粗算子上界，指数常数会变小。

取 \(\lambda>C\) 且 \(L_0<\pi a_*/(4\sqrt{j_*\lambda})\)。在 \([-L_0,L_0]\) 设
\[
 m(x)=\sqrt{\lambda/j_*}\tan\!\left(\frac{2\sqrt{j_*\lambda}}{a_*}x\right).
\]
在首个极点之前光滑截断到零。带内恰有 \((a_*/2)m'-j_*m^2=\lambda\)。带外系数有界，质量 \(o(N)\)。故 (8) 为负，与假设矛盾。这个 Riccati 方程是有限频带上第一 Dirichlet 本征值的另一种写法。

## 6　回到物理编码

第一类给任意辅助态的 \(I(U:BF)-I(U:EF)\le e^{-b/d}\)。[Smith、Smolin 与 Winter](https://arxiv.org/abs/quant-ph/0607039) 引理 1、定理 2 给出其上确界除以 \(2\ln 2\) 为 \(Q_{\rm ss}\)。对无辅助编码，取 \(UA^n\) 纯，按 \(F_i=B_{<i} E_{>i}\) 逐位替换，
\[
 2I_c=I(U:B^n)-I(U:E^n)
 =\sum_i [I(U:B_i F_i)-I(U:E_iF_i)] .
\]
这里 \(I_c\) 暂用 nat，除以 \(2n\ln2\) 即得 (1)。第二类给 \(A_{\alpha,E}-A_{\alpha,B}\le e^{-b/d}\min(A_{\alpha,B},1-A_{\alpha,B})\)。用同一替换法分别相乘得 (2)。互信息和正阶重叠均可逐个固定维数由满秩正则化及连续性去掉满秩假设。

第三类给 \(D_E\ge(1-e^{-b/d})D_B\)。另有一项有用的严格余量。对任意 \(b<b_-\) 存在 \(c_b>0\) 使
\[
 D_E\ge (1-e^{-b/d})D_B+c_b d^2(D_B-D_{\rm ref}). \tag{9}
\]
说明如下。取 \(b<b'<b_-\)，把上节反证中的 \(\Delta\) 换为 \(\Delta+\xi d^2N\)。只须把所有正项系数 C 改成 \(C+\xi\)，选固定 \(\xi>0\) 充分小，就仍可用指数 \(b'\)。若 \(\Delta\) 本身非正，也只需要 \(\Delta+\xi d^2N>0\) 即可推出 (5)，其证明中使用的正项上界随之调整。又 \(D_B-D_{\rm ref}\le C_1 N\)，因为参考最优解是把 Bob 最优解投影到 \(I\otimes J\) 子空间，距离可由去掉向量部分来估计。便得 (9)。

这改善了上一轮有限块全域零容量的系数。任意 \(c<b_-/\ln(7/3)=1.52852\ldots\) 都满足，对充分小的 \(\epsilon\) 和
\[
 n\le c/\sqrt{\epsilon},\qquad
 \max_{\rho_n}I_c(\rho_n,B^{\otimes n})=P^{(1)}(B^{\otimes n})=0. \tag{10}
\]
这里 \(P^{(1)}\) 为单次私密信息优化。证明如下。令 \(\kappa=e^{-b/d}\)，\(c\ln(7/3)<b<b_-\)。对真实 n 位态对无额外参考地使用 (9)，只保留最后一步的余量，对最后位置均匀平均，得到
\[
 D_n^E\ge(1-\kappa)^n D_n^B+
 \frac{c_b d^2(1-\kappa)^{n-1}}{n}\sum_i(D_n^B-D_{-i}^B).
\]
\(D_{-i}^B\) 为全 Bob 输出去掉 i 后的散度。下面证明比使用全局谱上下界更强的一步。

设 \(P\) 为任意全 Bob 输出，\(\mathcal E_i\) 表示把位置 i 退极化为恒等比特的条件期望。写 \(U=\mathcal E_i P\)，
\[
 1-\eta\le U^{-1/2}P U^{-1/2}\le1+3\eta .
\]
这里对 i 施加最后一次噪声，噪声前算子在 0 和 \(4U\) 之间。因 \(\mathcal E_i(U^{-1/2}P U^{-1/2})=I\)，将倒数用区间两端的割线上界，得到
\[
 \mathcal E_i(P^{-1})\le l\,U^{-1},\quad
 l=\frac{3}{4(1-\eta)}+\frac{1}{4(1+3\eta)}=7/3+O(d^2).
\]
在 \(\|F\|_{L_P}^2=\operatorname{Tr}F^\dagger P F\) 下，\(\mathcal E_i\) 的平方范数至多为 l。确实
\(\|\mathcal E_i F\|_{L_P}=\|U^{1/2}\mathcal E_i P^{-1/2}(P^{1/2}F)\|_{\rm HS}\)，其中中间算子写作左乘与投影的复合。该算子乘其伴随为 \(L_{U^{1/2}\mathcal E_i(P^{-1})U^{1/2}}\mathcal E_i\)。右乘权也一样，故 \(K_{P,Q}\) 下仍是同一平方范数上界。

对任意矩阵 Y 有
\[
 Y-\mathcal E_1\cdots\mathcal E_nY
 =\sum_i\mathcal E_1\cdots\mathcal E_{i-1}(I-\mathcal E_i)Y .
\]
令 \(r_i\) 为 Y 到 \(\operatorname{ran}\mathcal E_i\) 在 \(K_{P,Q}\) 下的距离。因 \(I-\mathcal E_i\) 在该子空间为零，第 i 项范数至多 \(l^{(i-1)/2}(1+\sqrt l)r_i\)。平方求和前用 Cauchy 不等式，得 Y 到标量的距离平方至多 \((1+\sqrt l)^2(\sum_{i=0}^{n-1}l^i)\sum_i r_i^2\)。取 Y 为变分最优解，去掉 i 后的散度损失恰为 \(r_i^2\) 的积分，全散度为到标量距离平方的积分。这给出
\[
 \sum_i (D_n^B-D_{-i}^B)\ge c_0 l^{-n} D_n^B.
\]
于是上式的正余量一致超过 \(n\kappa D_n^B\)，因为 \(c\ln(7/3)<b\)。故 \(D_n^E\ge D_n^B\)，在不同输入且 \(D_n^B>0\) 时严格。若 \(D_n^E\) 有限，环境映射为输入张量恒等因子的可逆合同（也可从 Pauli 基的满秩 Choi 分解看出），输入支撑包含，满秩正则化可用联合凸性和下半连续性去掉。把态对取成系综各分量与均值，再取纯态分解，即得 (10)。

(10) 仅针对某块出现任意微小正相干信息。若要传一个逻辑 qubit 且纠缠保真度至少 0.9，则对所得 Bell 对 twirl 后用 hashing，\(n Q(B)\ge1-h_2(0.1)-0.1\log_2 3\)。因而
\[
 \liminf_{\epsilon\downarrow0}\sqrt\epsilon\ln n_{0.9}(\epsilon)\ge b_- .
\]
若不能实现，则 \(n_{0.9}=+\infty\)。这些命题都容许无辅助容量提前消失。

