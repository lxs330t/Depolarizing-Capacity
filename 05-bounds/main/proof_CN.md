# 一般退极化编码的上界与低噪声极限

2026-12-12 研究稿。以下为本轮推导的可复核证明，未经同行评审。前半段的行列式恒等式详见[基础推导](../logdet/proof.md)第 2–3 节。本篇列出试点证明需要的全部公式。主要上界不使用可降解扩展，也不假定编码稳定、输入平坦、块间独立或可交换。认证只涉及一个实变量。

## 一、从式 (4a) 到单个物理位

令 \(N=\mathcal N_p,\ q=p/3,\ v=4q,\ \eta=1-v,\ w=\operatorname{diag}(1-p,q,q,q)\)，\(\pi=I/2\)。\(N(\rho)=\eta\rho+v\pi\)，互补信道使用四个带相干振幅的 Pauli 错误。定义以 bit 计的
\[
 R_h=1-h_2(p)-p\log_2 3,\qquad
 I_{\rm cc}(N)=\sup_{\xi_{AZ}}\{S_{\rm bit}(B|Z)-S_{\rm bit}(E|Z)\}.
\]
本篇 \(S_{\rm bit}\) 表示以 2 为底的 von Neumann 熵。下文无下标的 \(S,D\) 用自然对数，所有 \(I_c,Q\) 用 bit。辅助 \(Z\) 是任意有限维量子系统。量 \(I_{\rm cc}\) 取自 [Cross、Li、Smith](https://arxiv.org/pdf/1601.05434)，下述针对退极化的估计由本轮推导。

在任意 \(M\) 位物理输入上，按原分块顺序逐位把 \(E_i\) 换成 \(B_i\)，记 \(Z_i=B_{<i}E_{>i}\)。令 \(\xi_i\) 为第 \(i\) 位未施噪、其他位已产生上述真实输出时的联合态。对任一如此得到的 \(\xi_{AZ}\) 写 \(R=\xi_Z,\ \sigma=\pi\otimes R\)，置
\[
 D_A=D(\xi\Vert\sigma),\quad D_B=D(BZ\Vert\sigma),\quad
 D_E=D(EZ\Vert w\otimes R),\quad \Delta=D_E-D_B .
\]
因 \(EZ\) 的每个对角块为 \(w_jR\)，严格有
\[
 S_{\rm bit}(B|Z)-S_{\rm bit}(E|Z)=R_h+\Delta/\ln2,\qquad
 I_c(N^{\otimes M},\rho)=MR_h+\sum_i\Delta_i/\ln2. \tag{1}
\]
各项都包含同一输入上的两端。允许全部 \(Z\) 用于上界，不向协议赠送 \(Z\)。所以
\(Q(N)\le I_{\rm cc}(N)\)。取 \(M=kt\)，任一单块域的最优相干信息记作 \(c_k\)，须另减 \(t(c_k-kR_h)\)，即得到 (4a) 使用真实 \(K\) 的分子。精确的原域和典型扇区处理见[核心尾](../02_TAIL_CN.md)。

**结果。** 在 \(p=1/10\)，
\[
 I_{\rm cc}(N)-R_h < 0.002051312293262,\qquad
 Q(N)\le I_{\rm cc}(N)<0.374559468631865. \tag{2}
\]
对 \(0<p\le0.10\) 取以下两个上界的较小者，\(p=0\) 取连续值零，
\[
 I_{\rm cc}(N)-R_h \le
 \min\left\{0.002051312293262,\;
 0.01000344(10p)^3\left(\frac{1-\ln(4p/3)}{1-\ln(2/15)}\right)^2\right\}. \tag{3}
\]
第六节还证明对 \(0<p\le0.04\) 有更强的显式界，特别是
\[
 \limsup_{p\downarrow0}p\ln\big(I_{\rm cc}(N_p)-R_h(p)\big)\le -3/4. \tag{4}
\]
因此 \(Q-R_h\) 也比任意固定幂更快趋零，允许差为零，约定 \(\ln 0=-\infty\)。这里的极限变量是物理噪声 \(p\)。固定 \(p\) 而令块长 \(k\) 增大是另外一个问题。

## 二、环境的精确行列式与标量上界

在 \(R\) 的支撑内令 \(X=2\xi,\ T=2\sigma=I\otimes R,\ \mathcal E_0=\operatorname{Tr}_A/2\)。写 \(P_0=I,P_1=X_{\rm P},P_2=Y_{\rm P},P_3=Z_{\rm P}\) 为四个 Pauli 代表。映射 \(\phi(X)_{ij}=\mathcal E_0(P_i X P_j)\) 是 \(X\) 张量一个二维恒等再转到 Bell 基的表示。于是 \(EZ=W^{1/2}\phi(X)W^{1/2}\)，\(W=w\otimes I_Z\)。令
\[
 c=\eta/q,\quad H=R(R+uI)^{-1},\quad K=\mathcal E_0[X(X+uI)^{-1}],\quad u>0 .
\]
矩阵逆的算子凸性给 \(0\preceq K\preceq H\)。在 \(\phi(X)+quW^{-1}\) 内，\(quW^{-1}\) 与 \(uI\) 只在恒等 Pauli 标签上相差一个标量乘投影。用矩阵行列式引理得
\[
 \det(EZ+quI)=\det W\,\det(X+uI)^2\,
 \det\!\left[\frac{q}{1-p}(I+cK)\right].
\]
将 \(X\) 换成 \(T\) 即得参考式。对同迹的 \(L,J\)，逐本征值积分给
\(\operatorname{Tr}(L\ln L-J\ln J)=\int_0^\infty\ln[\det(J+tI)/\det(L+tI)]dt\)。零本征值用极限。故
\[
 D_E=vD_A+q\int_0^\infty\operatorname{Tr}[\ln(I+cH)-\ln(I+cK)]du. \tag{5}
\]
沿 \(K+s(H-K)\succeq sH\) 积分，迹内差至多
\(\operatorname{Tr}[(H-K)H^{-1}\ln(I+cH)]\)。此处只对迹取导，没有要求两者可交换。

取 \(T\) 的乘积本征基 \(|i\rangle\)、本征值 \(r_i>0\)，以及 \(X\) 的本征基 \(|j'\rangle\)、本征值 \(\lambda_j\ge0\)。定义
\[
 U_{ij}=\langle i|j'\rangle,\quad
 \mu_{ij}=\tfrac12r_i|U_{ij}|^2,\quad y=\lambda_j/r_i,\quad
 \varphi(y)=\frac{y\ln y-y+1}{(y-1)^2}.
\]
\(\varphi(0)=1,\varphi(1)=1/2\)。\(\mu\) 是谱计算的概率，非协议的读出。\(\mathbb E y=1\)，\(D_A=\mathbb E[(y-1)^2\varphi(y)]\)。Pauli 平均给 \(X\preceq4T\)，故
\[
 \mathbb E y^2=\tfrac12\operatorname{Tr}XT^{-1}X\le4,\qquad
 \mathbb E(y-1)^2\le3. \tag{6}
\]
这里不能推断 \(y\le4\)，因为比较的是不同本征基。固定 \(Z\) 的每个本征向量后对 \(A\) 的两个标签平均，有 \(\mathbb E[\lambda\mid Z\text{ 标签}]=r\)。对 \(g(x)=x/(x+u)\) 使用
\[
 g(r)-g(\lambda)+g'(r)(\lambda-r)=u(\lambda-r)^2/[(r+u)^2(\lambda+u)] .
\]
线性项平均为零，代入 (5) 的上界并取 \(s=r/(r+u)\) 得
\[
 D_E\le \mathbb E[(y-1)^2(v\varphi(y)+qJ(y))],\quad
 J(y)=\int_0^1\frac{(1-s)\ln(1+cs)}{s[1+(y-1)s]}\,ds. \tag{7}
\]

Bob 端先使用基础比较 \(D_B\ge bD_A,\ b=\eta+v\ln v\)。为核对方向，取 \(F(t)=D(\sigma+t(\xi-\sigma)\Vert\sigma)\)。由于
\(\sigma_t\succeq\frac{1-t}{1-r}\sigma_r\) 对 \(t\ge r\) 成立，在负熵 Hessian 的逆矩阵积分中使用张量序并缩放积分变量得到 \((1-t)F''(t)\) 单调下降。将它与同为递减函数的 \((\eta-t)_+/(1-t)\) 积分，正相关给 \(F(\eta)\ge bF(1)\)，详见[基础推导第 3 节](../logdet/proof.md)。于是
\[
 \Delta\le\mathbb E[(y-1)^2G_0(y)],\qquad
 G_0=qJ-(b-v)\varphi. \tag{8}
\]

## 三、用同一个谱比构造 Bob 端的纯化

下文至第五节固定 \(p=.10\)。Bob 输出为 \(\eta\xi+v\sigma\)。令 \(\mathcal J=S(\eta\xi+v\sigma)-\eta S(\xi)-vS(\sigma)\) 是二元系综的 Holevo 信息。精确有 \(D_B=\eta D_A-\mathcal J\)。需要从上方控制 \(\mathcal J\)。

定义
\[
 h(y)=0.53+0.47\frac{2y^{1/3}}{1+y^{2/3}},\quad
 L(y)=\frac{1-h(y)^2}{(y-1)^2},\quad
 P(y)=\frac{(\sqrt y-h(y))^2}{(y-1)^2}.
\]
在 1 处取连续值。令矩阵 \(C_{ij}=U_{ij}\sqrt{\lambda_j/2}\) 与 \(M_{ij}=\sqrt{r_i/2}h(y_{ij})U_{ij}\)。有 \(CC^\dagger=\xi,\ MM^\dagger\preceq\sigma\)。后一个不等式可直接从 Gram 表示验证。对 \(a>0\) 令 \(g_a(t)=\sqrt{2a}\exp(-at)\) 为 \(L^2([0,\infty))\) 上的单位向量，则
\[
 \frac{2y^{1/3}}{1+y^{2/3}}
 =\langle g_{r_i^{2/3}},g_{\lambda_j^{2/3}}\rangle \quad(\lambda_j>0).
\]
给两端向量都直和一个相同的一维分量，权重分别取 \(\sqrt{.47},\sqrt{.53}\)，即表示 \(h(y_{ij})=\langle a_i,b_j\rangle\)。对零特征值用与全部 \(g_{r_i^{2/3}}\) 正交的新增单位向量，保留 \(0.53\)。定义两个等距 \(|i\rangle\mapsto |i\rangle a_i, |j\rangle\mapsto|j\rangle b_j\)，则矩阵 \((h(y_{ij})U_{ij})\) 是 \(U\otimes I\) 在这两个等距之间的压缩，算子范数至多 1。由此得证。

把 \(C,M\) 向量化。将 \(\xi\) 扩展为带成功标签的纯态 \(|C\rangle\)，将 \(\sigma\) 扩展为成功支的次归一纯态 \(|M\rangle\) 和失败支 \(\sigma-MM^\dagger\) 的任一纯化。分支之间去相干。丢标记和纯化空间后准确得到原系综，故 Holevo 信息按此扩展只增不减。记
\[
 f=1-\|M\|_2^2=\mathbb E[(y-1)^2L(y)],\qquad m=1-vf ,
\]
其中范数为 Hilbert–Schmidt 范数。失败总概率 \(vf\)，该支类别确定。标签互信息精确为 \(h_{\rm nat}(vf)-v h_{\rm nat}(f)\)，其对 \(f\) 的导数为 \(v\ln((1-vf)/(v(1-f)))\)。积分并用 \(-\ln(1-x)\le x/(1-f)\) 对 \(0\le x\le f<1\) 得上界
\[
 -vf\ln v+\frac{vf^2}{2(1-f)}.
\]
成功支的平均态未归一，两个非零本征值等于列 \(\sqrt\eta\,|C\rangle,\sqrt v\,|M\rangle\) 的 Gram 矩阵谱。以单位向量 \((\sqrt v,-\sqrt\eta)\) 做 Rayleigh 测试，较小本征值满足
\[
 \lambda_-\le v\eta\|C-M\|_2^2=v\eta\mathbb E[(y-1)^2P(y)].
\]
用 \(h_{\rm nat}(a)\le s a+\ln(1+e^{-s})\)，取 \(\gamma=.799,\ s=\gamma/(v\eta)\)，得真实成功支的加权信息
\[
 m h_{\rm nat}(\lambda_-/m)
 \le\gamma\mathbb E[(y-1)^2P(y)]+\ln(1+e^{-\gamma/(v\eta)}).
\]
两支权重已经计入。辅助纯化用于数据处理，未把这个标志交给原模型中的任何一方。

## 四、两个标量不等式合用

[整数与有理验收程序](filter_bound.py) 对全体 \(y\in[0,\infty)\) 同时验证
\[
\begin{split}
 G_0(y)+L(y)/4&\le0.0024,\\
 qJ(y)-(\eta-v)\varphi(y)+0.271L(y)+0.799P(y)&\le0.000143 . \tag{9}
\end{split}
\]
若 \(\Delta<0\)，本步已经满足所需上界，求和时保留其实际负值。若 \(\Delta\ge0\)，则由 (6)、(8) 和第一行有 \(f\le4\cdot3\cdot0.0024=0.0288\)，所以
\(-v\ln v+vf/[2(1-f)]<0.271\)。代入第三节两支信息，再用 (7) 和第二行得
\[
 \Delta\le3(0.000143)+\ln(1+e^{-.799/(v\eta)}).
\]
除以 \(\ln 2\) 即得 (2)。这是对任意 \(Z\) 的界，推到 \(M\) 位只用 (1) 的望远镜。它也控制任意 \(K_k\) 嵌入物理位后的相干信息。第一个优化域含有任意量子辅助，所以不能反过来把它的可行分数当成原协议的下端。

## 五、如何认证连续的谱比

取 \(z=y^{1/6}\)，\(d=.47\)，有
\[
 L=\frac{d(1+h)}{(1+z^4)(1+z^2+z^4)^2},\qquad
 P=\left(\frac1{1+z^3}+\frac{d(z^2-1)}{(1+z^4)(1+z^2+z^4)}\right)^2 .
\]
这两式在 \(z=1\) 无奇性。\(\varphi=\int_0^1(1-s)/(1+(y-1)s)\,ds\) 与 \(J\) 均递减。对 \(z\in[a,b]\)，正的 \(J\) 取左端，负的 \(\varphi\) 取右端。\(L\) 的分母取左端，\(h\) 在最靠近 1 的位置最大。\(P\) 先对括号两项按分子符号和分母单调性作有理外包，再取两端平方的最大值。区间 \([0,8]\) 从整段开始二分，两式都通过才结束，计 3832 段。\(z\ge8\) 时去掉两项负数，取 \(J(8^6)\)，加 \(L\le2d/8^8,\ P\le(8^{-3}+d8^{-6})^2\) 即可。

计算 \(J\) 时令 \(B=-\operatorname{Li}_2(-26)\)。有 \(J(0)=B,\ J(1)=B+1-(27/26)\ln27\)。其余点写 \(J=B-yT_y/(y-1)\)，其中
\[
 T_y=\int_1^y\ln(1+26(x-1)/(y-1))\frac{dx}{x}.
\]
\(0<y<1\) 取 \(r=26/(27-y)\)，则 \(T_y=\ln((27-y)/(1-y))\ln y-\operatorname{Li}_2(ry)+\operatorname{Li}_2(r)\)。
\(y>1\) 取 \(r=(27-y)/26\)，则 \(T_y=\ln(26/(y-1))\ln y+\tfrac12\ln^2y+\operatorname{Li}_2(r/y)-\operatorname{Li}_2(r)\)。由展开对数或求导得式。负自变量用
\(\operatorname{Li}_2(x)=-\operatorname{Li}_2(x/(x-1))-\ln^2(1-x)/2\)，正的 \(x>1/2\) 用反射公式；常数为 \(\operatorname{Li}_2(1)=2\operatorname{Li}_2(1/2)+\ln^2 2\)。余下自变量在 \([0,1/2]\)，级数前 128 项以尺度 \(10^{36}\) 向下取整，幂递推误差小于 2 个末位，整除再加 1 个末位，尾部小于 1 个末位，总外包 385 个末位。对数使用[基础验证器](../logdet/bound.py)的有理级数。指数以正指数的 68 阶下截断后取倒数。程序中转浮点只为显示，所有断言均为有理比较。

## 六、在零噪声端比任意固定幂更小的误差

本节不需要第三节的优化。记 \(\mathcal L=1-b=v(1-\ln v)\)，\(a(x)=1-\ln(1+x)/x\) 且 \(a(0)=0\)。由 (8) 有
\[
 G_0(y)=\int_0^1\frac{1-s}{1+(y-1)s}\,[\mathcal L-\eta a(cs)]\,ds. \tag{10}
\]
同一 \(y\) 下被积括号随 \(p\) 增大，因为 \(\mathcal L\) 增、\(\eta,c\) 减，\(a\) 增。对固定 \(p\) 该括号随 \(s\) 降。若 \(G_0(Y)\le0\)，则每个 \(0\le y\le Y\) 也满足 \(G_0(y)\le0\)，因为权重比 \([1+(Y-1)s]/[1+(y-1)s]\) 递增，较大的权重落在非正部分。\(y=0\) 取极限。

对 \(0<p\le.04\)，有 \(c=4\eta/v\ge71\)。取 \(Y=c^2\)，定义
\[
 A(c)=\ln c-2-\frac{\ln(1+c^2)}{2c},\quad D_*=\eta A(c)/\mathcal L .
\]
对 \(y\ge Y\)，正部分系数 \(y\varphi(y)\le\ln y\)，因为 \((2y-1)\ln y\le y(y-1)\) 在 \(y\ge4\) 成立。负部分系数满足
\[
\begin{aligned}
 \int_0^1\frac{y(1-s)a(cs)}{1+(y-1)s}ds
 &\ge \int_0^1 (1-s)\frac{a(cs)}s ds-\frac{c}{2y}\ln(1+y)\\
 &\ge \ln c-2-\frac{\ln(1+c^2)}{2c}.
\end{aligned}
\]
首步将分母除以 \(y\) 后用 \(s+1/y\) 替换，损失用 \(a(cs)\le cs/2\) 控制。第二步使用
\(\int_0^1 a(cs)ds/s=\int_0^1\ln(1+ct)dt\ge\ln c-1\) 及 \(\int_0^1a(cs)ds\le1\)。于是 \(yG_0(y)\le\mathcal L(\ln y-D_*)\)。在 \(c=71\) 时 \(\eta/\mathcal L>4.5,\ \ln71>4.26,\ \ln(1+71^2)<8.53\)。\(\eta/\mathcal L\) 与 \(A(c)/\ln c\) 在此后递增，后者由 \(\ln(1+c^2)/c\) 递减可见。因此 \(D_*>2\ln c=\ln Y\)。由过零比较，所有 \(y\le Y\) 的 \(G_0\) 均非正。对剩下的 \(y\) 最大化 \((\ln y-D_*)/y\) 并用 (6)，得到
\[
 \boxed{0\le Q-R_h\le I_{\rm cc}-R_h
 \le \frac{3\mathcal L}{e\ln2}\exp(-D_*)\quad(0<p\le.04).} \tag{11}
\]
因为 \(pD_*\to3/4\)，这证明 (4)。例如 \(p=.01\) 时 (11) 的右侧约为 \(7.33\times10^{-24}\) bit。该式只关乎量子容量，本文未将它推广到私有容量。

最后，(3) 的第二项由[基础推导第 5 节](../logdet/proof.md)对 (10) 缩放得到。第一项也可直接由物理串接得出。固定 \(\xi_{AZ}\) 与 \(\pi\otimes R\)，增大 \(p\) 时 \(D_B\) 由数据处理下降。后续噪声的环境可被丢弃，原环境是复合互补输出的后处理，故 \(D_E\) 随 \(p\) 不减。辅助系统不改变这两条信道等式。因此同一输入的 \(\Delta\) 和它的上确界均随 \(p\) 不减。
