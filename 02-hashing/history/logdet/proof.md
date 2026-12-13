# 一般量子旁信息下退极化互补的相对熵比较

> 本篇记录未加入纯化改进时的中间上界。第五节用于推导全区间的三次界，最终试点上端见[主证明](../main/proof_CN.md)。

这里用整个物理输入域，允许非稳定子、非平坦、任意跨块纠缠。总非恒等 Pauli 错误概率为 \(p\)。本节中 \(D,S,\ln\) 以 nat 计，\(I_c,R_h,Q\) 以 bit 计。令 \(R_h=1-h_2(p)-p\log_2 3\)。

## 1. 结论和证明接口

对每个 \(M\) 和每个 \(M\) 位输入有
\[
 \frac{I_c(\mathcal N_p^{\otimes M},\rho)}M-R_h(p)
 \le U(p),\qquad
 U(.10)=0.009913529467795 .
\]
另有全区间上界（在试点稍宽）
\[
 \frac{I_c(\mathcal N_p^{\otimes M},\rho)}M-R_h(p)
 \le 0.01000344\left(\frac{p}{.10}\right)^3
 \left(\frac{1-\ln(4p/3)}{1-\ln(2/15)}\right)^2,
 \qquad 0\le p\le.10,
\]
零点取连续极限。因而试点 \(Q<0.382421685806399\)。连同包内已证的 \(a_{2^{48}}/2^{48}>0.372508088486227\)，给
\[
 0\le T_G(2^{48})+T_\lambda(2^{48})<0.009913597320172 .
\]
固定噪声时，这个估计本身还没有给出随 \(k\) 趋零的模量。

令 \(q=p/3\), \(a=1-p\), \(\eta=1-4q=a-q\), \(w=\operatorname{diag}(a,q,q,q)\)，\(\pi=I_2/2\)。对任意单 qubit 和任意有限维量子旁系统 \(Z\) 的联合输入 \(\xi_{AZ}\)，设 \(R=\xi_Z\)，\(D_A=D(\xi\Vert\pi\otimes R)\)，\(D_B=D(BZ\Vert\pi\otimes R)\)，\(D_E=D(EZ\Vert w\otimes R)\)，后两者用同一输入的真实输出。环境在四个 Pauli 标签上的对角块是 \(w_i R\)。于是
\[
 S(B|Z)-S(E|Z)=(\ln2)R_h+D_E-D_B.
\]
按固定顺序在总输出的联合熵中把环境换成 Bob，第 \(i\) 次取真实 \(Z_i=B_{<i}E_{>i}\)，当前位暂不施噪。各次相加恰为总相干信息乘 \(\ln2\)。故只需给 \(D_E-D_B\) 一致上界。此计算不作后选，不给任何一方新信息。

## 2. 精确的环境行列式

假设 \(p>0\)，在 \(R\) 支撑中计算。令 \(X=2\xi\)，\(T=I_2\otimes R\)，\(\mathcal E_0=\operatorname{tr}_A/2\)。对四个厄米 Pauli \(P_i\)（\(P_0=I\)）定义
\[
 \phi(X)_{ij}=\mathcal E_0(P_i X P_j).
\]
这是保持恒等的星同态。具体地，将 \(X\) 作用于 \(A\otimes Z\)，另加一个静止的二维寄存器 \(A'\)。在 \(AA'\) 选正交基 \((P_i\otimes I)|\Phi_2\rangle\)，就得到上述矩阵。因此 \(\operatorname{Tr}\phi(X)=2\operatorname{Tr}X\)，且 \(EZ=\sqrt W\phi(X)\sqrt W\)，其中 \(W=w\otimes I_Z\)。对 \(u>0\)，写 \(\alpha=1-q/a\)，\(c=a/q-1=\eta/q\)。用矩阵行列式引理有
\[
 \det(EZ+quI)=\det W\,\det(X+uI)^2
 \det\big[I-\alpha u\,\mathcal E_0((X+uI)^{-1})\big].
\]
因为 \(quW^{-1}=uI-\alpha u |0\rangle\langle0|\otimes I_Z\)，这只需压缩至恒等标签对应的块。参考 \(w\otimes R\) 由 \(X\) 换为 \(T\) 即得。设
\[
 H=R(R+uI)^{-1},\qquad K=\mathcal E_0(X(X+uI)^{-1}).
\]
末个行列式内矩阵即 \((q/a)(I+cK)\)，参考则为 \((q/a)(I+cH)\)。因矩阵逆的算子凸性，\(0\preceq K\preceq H\)。

同迹正矩阵 \(L,J\) 的 \(\operatorname{Tr}(L\ln L-J\ln J)\) 等于 \(\int_0^\infty[\ln\det(J+tI)-\ln\det(L+tI)]dt\)，逐本征值积分即可，零本征值处取极限。用 \(t=qu\)，以及 \(\operatorname{Tr}(X\ln X-T\ln T)=2D_A\)，得到
\[
 D_E=4qD_A+q\int_0^\infty
 \operatorname{Tr}\big[\ln(I+cH)-\ln(I+cK)\big]du .                \tag{1}
\]
沿 \(K+s(H-K)\) 从 \(s=0\) 积到 \(1\)，因其大于等于 \(sH\)，逆序给
\[
 \operatorname{Tr}\big[\ln(I+cH)-\ln(I+cK)\big]
 \le \operatorname{Tr}\big[(H-K)H^{-1}\ln(I+cH)\big].                \tag{2}
\]
无需假设 \(H,K\) 对易。上式是本估计的一处松弛。

## 3. 将压缩差化为带两个矩约束的标量问题

取 \(T\) 的乘积本征基 \(|i\rangle\) 与本征值 \(r_i>0\)，及 \(X\) 的本征基 \(|j'\rangle\) 与本征值 \(\lambda_j\)。定义
\[
 \mu_{ij}=\tfrac12 r_i |\langle i|j'\rangle|^2,\qquad
 y_{ij}=\lambda_j/r_i,\qquad f(y)=y\ln y-y+1 .
\]
\(\mu\) 是概率，\(\mathbb E y=1\)，\(\mathbb E f(y)=D_A\)。四个局部 Pauli 共轭的和是 \(4T\)，故 \(X\preceq4T\)，从而
\[
 \mathbb E y^2=\tfrac12\operatorname{Tr}XT^{-1}X\le4,
 \qquad \mathbb E(y-1)^2\le3 .                                         \tag{3}
\]
这里并不要求每个 \(y\le4\)。给定 \(Z\) 的某个本征向量并平均其两个 \(A\) 标签，有 \(\mathbb E[\lambda\mid Z\text{ 的该本征向量}]=r\)，因为 \(\mathcal E_0(X)=R\)。对函数 \(g(v)=v/(v+u)\)，精确有
\[
 g(r)-g(\lambda)+g'(r)(\lambda-r)
 =\frac{u(\lambda-r)^2}{(r+u)^2(\lambda+u)}.
\]
把这个等式代入 (2) 的对角元，线性项平均为零。取 \(u=rt\)，再取 \(s=(1+t)^{-1}\)，得
\[
 D_E\le4qD_A+q\mathbb E\big[(y-1)^2 J_1(y)\big],\quad
 J_j(y)=\int_0^1\frac{(1-s)\ln(1+cs)}{s[1+(y-1)s]^j}\,ds .               \tag{4}
\]
\(J_1(0)\) 有有限极限。

Bob 端用 \(D_B\ge bD_A\)，\(b=\eta+(1-\eta)\ln(1-\eta)\)。为完整起见，令 \(\sigma=\pi\otimes R\)，\(Y=\xi-\sigma\)，\(V(t)=D(\sigma+tY\Vert\sigma)\)。有 \(V(0)=V'(0)=0\)。在 \(0\le r\le t<1\) 时有 \(\sigma+tY\succeq(1-t)(\sigma+rY)/(1-r)\)。由
\[
 V''(t)=\int_0^\infty\operatorname{Tr}\big[Y(\sigma+tY+uI)^{-1}Y(\sigma+tY+uI)^{-1}\big]du
\]
及正算子的张量序，积分变量按该比例缩放，得 \((1-t)V''(t)\) 递减。这个量与 \((\eta-t)_+/(1-t)\) 同序，积分乘积下界给 \(V(\eta)\ge b V(1)\)。奇异终点用连续延拓。

因此最终只需控制
\[
 D_E-D_B\le\mathbb E F_p(y),\qquad
 F_p(y)=q(y-1)^2J_1(y)-(b-4q)f(y).                                   \tag{5}
\]

## 4. 试点的一维全域验收

在 \(p=.10\)，\(c=26\)。对所有 \(y\ge0\) 同时有以下两行系数对应的上界
\[
 F_p(y)\le A(y-1)^2+B(y-1)+C .
\]

|用途|\(A\)|\(B\)|\(C\)|
|---|---:|---:|---:|
|试点|0.002269991|0.00460367|0.000061562|
|统一延拓|0.002311285|0|0|

由 (3) 及均值约束即得 \(\mathbb E F_p\le 3A+C\)。除以 \(\ln 2\) 给出所述常数。以下说明如何验收无穷区间。令 \(H_*(y)=F_p(y)-A(y-1)^2-B(y-1)-C\)，\(d=b-4q\)。在 \(y>0\) 有
\[
 F_p'=q(y-1)(J_1+J_2)-d\ln y,\qquad
 F_p''=2qJ_3-d/y.
\]
对 \(J_3\) 作 \(s=(1+yv)^{-1}\) 代换得
\[
 yH_*''(y)=q\int_0^\infty \frac{2v}{(1+v)^3}
 (1+yv)\ln\left(1+\frac c{1+yv}\right)dv-d-2Ay .
\]
因 \(x\ln(1+c/x)\) 严格凹，右端严格凹，并在无穷远趋于负无穷。于是二阶导数大于零的区域是单区间，\(H_*\) 至多有两个内部极大点。\(H_*'(0^+)=+\infty\)（\(J_2=O(1+|\ln y|)\)，其对数首项为 \(\ln(1+c)|\ln y|\)，且 \(d>q\ln(1+c)\)），另端 \(H_*\to-\infty\)。也可直接用下表两端的导数符号和凹性推知区间外的单调方向。

|行|左端|中心|右端|
|---|---:|---:|---:|
|试点|0.9734|0.97344|0.9735|
|试点|113.94|113.95|113.96|
|统一延拓|1|1|1|
|统一延拓|111.064|111.065|111.066|

在单点 \(1\) 处用 \(H_*(1)=H_*'(1)=0\) 且 \(H_*''(1)<0\)。其余三段由 [bound.py](bound.py) 验收左正右负的一阶导数、靠近 25 的一端的负二阶导数以及 \(H_*''(25)>0\)。用上述凹性，三段内均有 \(H_*''<0\)。用中心切线控制整段最大值，向外舍入后仍分别低于 \(-1.24\times10^{-9},-6.89\times10^{-6},-8.73\times10^{-6}\)。

**求积误差。** 程序只以浮点数显示结果，断言均为整数或有理比较。用 \(2\operatorname{atanh}((x-1)/(x+1))\) 对 \([1,2]\) 内实数的对数作 44 项下截，工作尺度 \(10^{36}\) 上幂递推每次下取整，累积每个幂的误差小于 \(9/8\) 个末位。44 次乘二并作整除后的总误差加几何尾小于 160 个末位。其余正数先按二次幂缩放。

对 \(J_j\)，将 \([0,1]\) 在 \(1/128,1/64,\ldots,1/2\) 处分段，每段等分 \(N=1024\) 后作复合 Simpson 求积。令某段长 \(h\)，则在此段
\[
 M=\max\{1,26/(1+26s),|y-1|/(1+(y-1)s)\}\le1/h
\]
对所用 \(0.9\le y\le128\) 成立。用 \(\ln(1+26s)/s=\int_0^{26}(1+ts)^{-1}dt\)，其第 \(l\) 阶导数除 \(l!\) 后绝对值至多 \(26M^l\)。另一因子 \([1+(y-1)s]^{-j}\) 相应界为 \(0.9^{-3}\binom{j+l-1}l M^l\)。含因子 \(1-s\) 在内，四阶导数绝对值至多 \(24\cdot26\cdot0.9^{-3}(35+20)M^4<50400/h^4\)。每段 Simpson 余项至多 \(280h/N^4\)，总余项至多 \(280/N^4\)。

## 5. 把试点上界延拓到低噪声区间

写 \(m=4q\)，\(L=1-b=m(1-\ln m)\)，\(\kappa=L/\eta\)，\(h(x)=1-\ln(1+x)/x\)。以下 0 下标表示 \(p_0=.10\) 的数值。由 \(f(y)/(y-1)^2=\int_0^1(1-s)/(1+(y-1)s)\,ds\) 得
\[
 G_p(y):=\frac{F_p(y)}{(y-1)^2}
 =L\int_0^1\frac{1-s}{1+(y-1)s}\left(1-\frac{h(cs)}\kappa\right)ds .
\]
在 \(y=1\) 取连续值。令 \(\lambda=(\kappa/c)/(\kappa_0/c_0)\le1\)，\(y'=1+\lambda(y-1)\)。因 \(h(x)/x=\int_0^1 t/(1+tx)dt\) 递减且 \(c\lambda=\kappa c_0/\kappa_0\)，代换 \(s=\lambda u\) 后，括号至多 \(1-h(c_0 u)/\kappa_0\)。该函数严格递减，且在 \(u_*=s_*<1/10\) 过零，等价的有理验收是 \(10\ln(18/5)<30(b_0-4q_0)\)。于是 \(u>1\) 对应的积分非正。在 \(0\le u\le1\)，\((1-\lambda u)/(1-u)\) 递增。正段用其在过零处的上界，负段用同一值作下界，得到
\[
 G_p(y)\le\lambda\frac{L}{L_0}\frac{1-\lambda s_*}{1-s_*}G_0(y')
 \le\lambda\frac{L}{L_0}[1+(1-\lambda)/9]\cdot0.002311285 .
\]
最后一步先代入试点统一行的正上界，故不要求 \(G_0\) 为正。若 \(p=p_0,y=0\)，直接取原式即可。

由 \(\lambda=(m/m_0)(L/L_0)(\eta_0/\eta)^2\ge(m\eta_0/(m_0\eta))^2\)，得 \(1-\lambda\le 2(m_0-m)/(m_0\eta)\)。又 \(1/9<m_0\)，所以
\[
 (\eta_0/\eta)^2[1+(1-\lambda)/9]\le1.
\]
故 \(G_p(y)\) 至多为 \(0.002311285(m/m_0)(L/L_0)^2\)。由 (3) 与 (5) 即得第 1 节的全区间结果。试点的另一行含一次项和常数，在此延拓未用到。
