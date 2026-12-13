# 退极化信道低噪声量子容量的精确公式与稳定性

2026 年 12 月 13 日 · 独立研究稿，尚未经外部同行复核

第 1 至 4 节证明一般编码在低噪声区间的精确等号。第 5 节讨论单向蒸馏、私密性及原式 (4a)，第 6 节定位首次可能的偏离。第 7 节把证明推广到所有满足同一 Choi 谱条件的保幺单比特信道。

## 1　命题和约定

令 \(p\) 为非恒等 Pauli 的总概率，所有速率用 bit，散度 \(D\) 和无下标的熵 \(S\) 用 nat。取
\[
 N_p(\xi)=(1-p)\xi+\frac p3\sum_{P=X,Y,Z}P\xi P,\quad
 R_h(p)=1-h_2(p)-p\log_2 3,
\]
\[
 q=p/3,\qquad \eta=1-4q,\qquad
 \nu=2\sqrt{(1-p)q}+2q,\qquad
 a=1-2q,\quad b=2q .
\]
令 \(p_L\) 是 \((0,1/4)\) 内的唯一根
\[
 \boxed{ (1+3\nu)\left(a^{2/3}+b^{2/3}\right)^3=2 . }\tag{1}
\]
左端连续严格递增，在 \(p=0\) 处取值 1，在 \(1/4\) 处大于 2。这里 \(p_L\) 是充分判据的端点。向外有理区间为
\[
 0.0315832758935583<p_L<0.0315832758935585 .
\]
验证只需代入两端点，把平方根与立方根分别用整数平方、立方夹住。随附复核包中有实现。

**定理。** 对所有 \(0\le p\le p_L\)、所有正整数 \(n\)、所有 \(n\) 比特密度算符 \(\rho\)，记
\[
 \pi_n=I/2^n,\quad B=N_p^{\otimes n}(\rho),\quad
 E=(N_p^c)^{\otimes n}(\rho),\quad W_n=(N_p^c)^{\otimes n}(\pi_n).
\]
则
\[
 \boxed{D(E\Vert W_n)\ \le\ \tfrac12 D(B\Vert\pi_n).}\tag{2}
\]
因此
\[
 I_c(\rho,N_p^{\otimes n})\le nR_h(p)-\frac{D(B\Vert\pi_n)}{2\ln 2},
 \qquad
 \boxed{\mathsf R_\to(p)=Q(N_p)=R_h(p).}\tag{3}
\]
每个有限块长上，全混态是唯一使相干信息达到 \(nR_h\) 的态。允许任意谱、任意秩、跨全部物理位的纠缠和一般非稳定子输入。端点 \(p=0\) 由恒等信道直接成立，下文取 \(0<p\le p_L\)。

**为什么 (2) 就够。** 取环境正交基为独立 Pauli 错误标签。环境对角固定为 \(W_n=\operatorname{diag}(1-p,q,q,q)^{\otimes n}\)，故 \(D(E\Vert W_n)=S(W_n)-S(E)\)。类似地 \(D(B\Vert\pi_n)=n\ln2-S(B)\)。于是
\[
 (I_c-nR_h)\ln2=D(E\Vert W_n)-D(B\Vert\pi_n).\tag{4}
\]
信道在每个非平凡 Pauli 系数上的乘子 \(\eta^{|P|}>0\)，故 \(B=\pi_n\) 蕴含 \(\rho=\pi_n\)。由相干信息正则化定理得到 (3)。若从原项目的单向 Bell 对蒸馏出发，资源为 \((\mathrm{id}\otimes N_p)(\Phi_2)\)。发送半个 Bell 对可以制备一份资源，用该资源及正向经典通信传态可精确模拟一次 Pauli 信道。正向经典通信不提高量子容量，从而两项任务等价。也可直接用单向蒸馏正则化公式，在每个 Alice 仪器结果上用 (3) 的块界。

以下证明分三步。先作二元调和平均比较，再在任意 Pauli 乘积基上处理非交换矩阵的行振幅，最后在 Bob 一侧做典型谱截断。证明精确等号只需要 (2) 的系数 1 版，第 3 节末的超收缩一步把系数降至 \(1/2\)。

## 2　可以逐坐标迭代的调和平均

在 \(m\) 位均匀二元立方体上，令 \(T_t\) 为逐位独立翻转概率 \((1-t)/2\) 的经典算子。所有经典二范数均用均匀概率归一化。取 \(r=\sqrt{3\nu}\)，由 (1) 有 \(0<r<1\)。设 \(J_\eta h=(T_\eta(1/h))^{-1}\)，倒数均逐点取。

**引理。** 若 \((1+r^2)(a^{2/3}+b^{2/3})^3\le2\)，则对任意 \(m\) 和 \(f>0\)，存在 \(h>0\) 使
\[
 T_rf\le J_\eta h,\qquad \|h\|_2\le\|f\|_2 .\tag{5}
\]

**一位。** 由齐次性和交换两点，只需检验 \(f_\pm=1\pm s\)，\(0\le s<1\)。令
\[
 z=rs,\qquad d_0=\eta\tanh\left(\tfrac13\operatorname{atanh}\eta\right),\qquad
 C=a^{2/3}+b^{2/3}.
\]
若 \(z\ge d_0\)，取 \(h_\pm\) 为向量 \((1+z)C(a^{1/3},b^{1/3})\)。正向调和平均为 \(1+z\)，反向与正向之比为
\[
 \frac{a/h_++b/h_-}{b/h_++a/h_-}
 =\frac{1-d_0}{1+d_0}\ \ge\ \frac{1-z}{1+z}.
\]
这里利用 \(\tanh(\operatorname{atanh}\eta/3)=(a^{1/3}-b^{1/3})/(a^{1/3}+b^{1/3})\)。由 Cauchy，
\[
 \|h\|_2^2=\tfrac12 C^3(1+rs)^2
 \le \tfrac12 C^3(1+r^2)(1+s^2)\le1+s^2.
\]
若 \(z\le d_0\)，取 \(h_\pm=(1-z^2)/(1\mp z/\eta)\)，两点调和约束均取等，分母为正。置 \(x=z^2/\eta^2\)，则
\[
 \frac{\|h\|_2^2-1}{x}
 =\frac{3-2\eta^2+(\eta^4-2\eta^2-1)x+\eta^4x^2}{(1-x)^2}.
\]
右侧导数为 \((1-\eta^2)[5-\eta^2-(3\eta^2+1)x]/(1-x)^3\ge0\)。因此只需在 \(z=d_0\) 核实 \(\|h\|_2^2\le1+z^2/r^2\)。此处两种解一致，以上 Cauchy 估计对 \(s=d_0/r\) 依旧有效，即便该数大于 1。\(z=0\) 可直接代入。

**多位。** 记单坐标算子为 \(J_i,T_i\)，参数分别是 \(\eta,r\)。\(J_i\) 单调且凹，因为
\[
 \left(\sum_j w_j/x_j\right)^{-1}
 =\inf_{\sum_j w_j u_j=1}\sum_j w_j u_j^2 x_j .
\]
权重为相应翻转行的概率。对 \(i\ne j\)，凹性给 \(T_jJ_i h\le J_iT_jh\)。对 \(f\) 的每条第一坐标切片分别应用一位结论，得到 \(h_1\)，其总二范数不增。于是
\[
 T_m\cdots T_1 f\le J_1 T_m\cdots T_2 h_1
 \le J_1 J_2 T_m\cdots T_3 h_2\le\cdots\le J_1\cdots J_m h_m.
\]
每个新函数均按对应坐标的切片选择，保留了对其他坐标的依赖。相邻两次倒数相消，故 \(J_1\cdots J_m=J_\eta\)，得到 (5)。

一位判据也是该引理的必要条件。仅正向约束就由 Hölder 给出 \(C^3\le(h_+^2+h_-^2)(a/h_++b/h_-)^2\)，令 \(s=r\) 即得到判据。因此要越过 (1)，必须改变引理的用途或比较方式。

## 3　从矩阵振幅到环境二阶散度

令 \(d=2^m,\ \tau=\operatorname{Tr}/d\)，\(P_e\) 为取 Hermitian 相位的 Pauli 字，\(w_e\) 为独立四元错误概率。取任意一族同尺寸 \(d\times d'\) 复矩阵 \(L_e\)，定义
\[
 A=\sum_e\sqrt{w_e}\,P_e L_e,\qquad Z=AA^\dagger,\qquad
 V=\sum_e L_e L_e^\dagger .
\]
任选一组逐位以 \(X,Y,Z_{\rm Pauli}\) 中一条轴对角化的乘积基，令 \(z,v\) 为该基下 \(Z,V\) 的对角函数。在这个基中，Pauli 字只将行指标 \(x\) 变为 \(x\oplus b_e\) 并乘模一相位。按 \(w_e\) 取样时，\(b_e\) 每位独立且为 1 的概率恰为 \(b\)。对任意 \(f>0\) 选取 (5) 中的 \(h\)。用矢量的带权 Cauchy 不等式估计第 \(x\) 行，
\[
 z(x)\le\left(\sum_e\frac{w_e}{h(x\oplus b_e)}\right)
       \left(\sum_e h(x\oplus b_e)\|L_e(x\oplus b_e,:)\|^2\right).
\]
第一因子为 \(T_\eta(1/h)(x)\)，乘 \(T_r f(x)\) 后不超过 1。第二因子对 \(x\) 均匀平均，依次对每个 \(e\) 作平移，有
\[
 \langle T_r z,f\rangle=\langle z,T_rf\rangle
 \le\langle v,h\rangle\le\|v\|_2\|f\|_2.
\]
由 \(T_r z\ge0\) 可取正函数的对偶上确界，得 \(\|T_r z\|_2^2\le\|v\|_2^2\)。

现在逐位独立均匀选 Pauli 轴。重量 \(j\) 的 Pauli 字以 \(3^{-j}\) 的概率保留在对角线上，其他时候对角全零。每个保留的字给出一个不同的 Walsh 字符，受 \(T_r\) 作用后再乘 \(r^j\)。由 Parseval 及 \(r^2/3=\nu\)，
\[
 \sum_P\nu^{|P|}|\tau(PZ)|^2
 \ \le\ \sum_P3^{-|P|}|\tau(PV)|^2
 =\|\mathcal D_{1/\sqrt3}^{\otimes m}(V)\|_{2,\tau}^2.\tag{6}
\]
这里 \(\mathcal D_t(F)=tF+(1-t)(\operatorname{Tr}F)I/2\) 为单比特 Bloch 收缩，\(\|F\|_{u,\tau}=(\tau|F|^u)^{1/u}\)。没有对 \(L_e\) 或 \(V\) 同时对角化。

另一边令 \(\Phi_m=(N_p^c)^{\otimes m}\)。有
\[
 \Phi_m(Z/d)_{ef}=\sqrt{w_e w_f}\,\tau(P_fP_e Z).
\]
展开二阶夹心表达式，Pauli 相位在取模平方时消掉。按标号差分组，非平凡差在每位的系数为 \(\sum_e\sqrt{w_e w_{e+P}}=2\sqrt{(1-p)q}+2q\)，零差为 1。因而 (6) 左端恰为
\[
 \operatorname{Tr}\Big[\big(W_m^{-1/4}\Phi_m(Z/d)W_m^{-1/4}\big)^2\Big].\tag{7}
\]
注意 (7) 允许 \(Z/d\) 未归一化。

仅用 (6) 右端不超过 \(\tau V^2\) 即可证明容量等号。为得定量稳定性，使用 Montanaro–Osborne 定理 46 或 King 定理 1 的量子比特超收缩不等式。对 \(1<u\le2\)、\(t\le\sqrt{u-1}\)，右侧的二范数不超过 \(\|V\|_{u,\tau}\)。取 \(u=4/3,t=1/\sqrt3\) 得
\[
 \operatorname{Tr}\Big[\big(W_m^{-1/4}\Phi_m(Z/d)W_m^{-1/4}\big)^2\Big]
 \le(\tau V^{4/3})^{3/2}.\tag{8}
\]

## 4　把接收端的谱截断拉回物理输入

固定任意 \(n,\rho\)。下文复制的是这整个输入块，块内部任意相关。令 \(l\) 为复制份数，\(m=nl,\ d=2^m,\ X=d\rho^{\otimes l},\ Y=dB^{\otimes l}\)。对任意 \(\varepsilon>0\) 记
\[
 d_B=D(B\Vert\pi_n),\qquad s=e^{l(d_B+\varepsilon)},\qquad
 \Pi=\mathbf1_{\{Y\le sI\}},\qquad \alpha_l=\tau Y(I-\Pi).
\]
当按 \(B\) 的本征值抽样时，随机变量 \(\ln(2^n\lambda_j(B))\) 的均值为 \(d_B\)。大数律给 \(\alpha_l\to0\)。

**关键选择**是在第 3 节令
\[
 L_e=\sqrt{w_e}\,\Pi P_e\sqrt X .
\]
于是
\[
 V=\Pi Y\Pi,\qquad A=N_p^{\otimes m}(\Pi)\sqrt X .
\]
由于 \(V\le sI,\ \tau V\le1\)，(8) 右端至多 \(s^{1/2}\)。同时，写 \(M=N_p^{\otimes m}(\Pi)\)，则 \(0\le M\le I\)。由信道自伴性，
\[
 \frac1d\|A-\sqrt X\|_{\rm HS}^2
 =\tau X(I-M)^2\le\tau X(I-M)
 =\tau Y(I-\Pi)=\alpha_l .
\]
又 \(\|A\|_{\rm HS}\le\sqrt d\)，分解 \(AA^\dagger-X=(A-\sqrt X)A^\dagger+\sqrt X(A^\dagger-\sqrt X)\)，用 Schatten Hölder 得
\[
 \|Z/d-\rho^{\otimes l}\|_1\le2\sqrt{\alpha_l},\qquad u_l=\tau Z\longrightarrow1.
\]
这给出一份真的归一化输入 \(Z/(du_l)\)。它的环境 \(E'=\Phi_m(Z/(du_l))\) 满足 \(\|E'-E^{\otimes l}\|_1\le4\sqrt{\alpha_l}\)。不需要把输出截断后的密度矩阵通过线性逆信道送回去，后者一般可能失去正性。

相对熵由二阶夹心 Rényi 散度控制。由 (7)–(8)，
\[
 D(E'\Vert W_m)
 \le\ln\operatorname{Tr}\Big[\big(W_m^{-1/4}E'W_m^{-1/4}\big)^2\Big]
 \le\tfrac l2(d_B+\varepsilon)-2\ln u_l .
\]
环境输出 \(E'\) 与 \(E^{\otimes l}\) 的对角均为 \(W_m\)。因而两相对熵之差恰为熵差的相反数。若两态迹距离为 \(T_l\)，则熵差绝对值至多 \(T_l\ln(4^{nl}-1)+h_{\rm nat}(T_l)=o(l)\)。其中 \(n\) 固定，\(T_l\to0\)。除以 \(l\)，先令 \(l\to\infty\)，再令 \(\varepsilon\downarrow0\)，即得 (2)。若删去超收缩步骤，改用 \(\tau V^2\le s\)，同一证明得到 \(D(E\Vert W_n)\le D(B\Vert\pi_n)\)。

**可复核要点。** (6) 同时适用于全部矩阵振幅，包括依赖非局域谱投影的振幅。(8) 只对 \(V\) 使用超收缩。典型化没有假设 \(E'\) 与 \(E^{\otimes l}\) 彼此对易。复制极限对每个固定块独立成立，故可在所得不等式中再取全部块长的上确界。


### 4.1　噪声趋零时的加强

还可把 (2) 的常数换成随噪声消失的量。令 \(g_0=(a^{2/3}+b^{2/3})^3,\ c=3\nu g_0/(2-g_0)\in(0,1]\)。有
\[
 \boxed{D(E\Vert W_n)\le\frac{c}{1+c}D(B\Vert\pi_n),\qquad
 \frac{c}{1+c}\sim 2\sqrt{3p}\quad(p\downarrow0).}\tag{8a}
\]
证明时将 (5) 的 r 改为 \(\sqrt{(2-g_0)/g_0}\)，它可能大于先前的 r，但仍然不超过 1。重复到 (6)，令 \(U=\mathcal D_{\sqrt{\nu/c}}^{\otimes m}(Z)\)。仍然有 \(\|U\|_{2,\tau}^2\le s^{1/2}\)，且 \(U\ge0,\ \tau U=u_l\)。真正需要控制的是
\[
 \|\mathcal D_{\sqrt c}^{\otimes m}(U)\|_{2,\tau}^2
 \le\|U\|_{1+c,\tau}^2
 \le u_l^{2(1-c)/(1+c)}(\|U\|_{2,\tau}^2)^{2c/(1+c)}
 \le u_l^{2(1-c)/(1+c)}s^{c/(1+c)}.
\]
第一步再次用超收缩，第二步是 Schatten 范数插值。与第 4 节相同地归一化并取极限即可。这个系数是严格上界，未证明它是最佳收缩率。

## 5　物理推论

### 5.1　低噪声修正恒等于零

在 \(0<p\le p_L\) 上，利用 \(\ln(1-p)\) 的绝对收敛级数，得到真正的函数恒等式
\[
 \boxed{Q(N_p)=1-p\log_2(3e/p)
       +\log_2 e\sum_{j=2}^{\infty}\frac{p^j}{j(j-1)}.}\tag{9}
\]
对任意 \(m\ge2\) 在第 \(m\) 项截断，余项在
\[
 \frac{(\log_2 e)p^{m+1}}{m(m+1)}
 \quad\text{与}\quad
 \frac{(\log_2 e)p^{m+1}}{m(m+1)(1-p)}
\]
之间。这里保留了 \(p\ln p\) 的非解析性。先前只知对每个固定幂阶，容量与 hashing 都具有同一展开。现在连超越一切幂次的非零量子容量修正也已排除，适用范围为 (1) 给出的整段。

由 (3)，若某输入每位相干信息距最优至多 \(\epsilon\) bit，则 \(D(B\Vert\pi_n)\le 2n\epsilon\ln2\)。这是熵密度意义的稳定性。它不要求长码的整个输入态在迹距离上接近全混态，尤其高重量的 Pauli 相关可能在 Bob 输出上已非常弱。

### 5.2　私密经典容量仍有严格增益

令 \(P\) 是无辅助私密经典容量，\(Q^{(1)}\) 为最大单次相干信息。对任何系综 \(\{\lambda_i,\rho_i\}\) 的私密信息，
\[
 I(X:B)-I(X:E)=I_c(\bar\rho)-\sum_i\lambda_i I_c(\rho_i)
 \le nR_h+Q^{(1)}((N_p^c)^{\otimes n}).
\]
取使互补相干信息最大的输入，均匀取其 Pauli 共轭轨道。每个分量的相干信息不变，平均态恰为 \(\pi_n\)。所以逐块取等，正则化后
\[
 \boxed{P(N_p)-Q(N_p)=Q(N_p^c)>0,\qquad 0<p\le p_L.}\tag{10}
\]
严格正性为 Leung 与 Watrous 已证的结果。也可取单比特近纯输入 \(\operatorname{diag}(1-t,t)\)。在 \(t=0\)，Bob 有两个正本征值，环境的四个本征值中两个为零。小 \(t\) 使环境开出总质量 \([b+4(1-p)q/a]t+O_p(t^2)\) 的两个小谱值。互补相干信息以 nat 为单位有正项 \([b+4(1-p)q/a]t\ln(1/t)+O_p(t)\)，对每个固定正 \(p\) 可取到正值。

这解释了在同一段噪声下两类速率的分离。无辅助编码若让环境偏离基准，Bob 也会偏离，(2) 为同一个真实输入把两者联系起来。私密通信可以把有利于环境的混态当作每个信号的内部随机化，同时用对称轨道保证平均输入最优。随附文献附录还给出了 \(p\ln[P^{(1)}(N_p)-Q(N_p)]/\ln(1/p)\to-1/2\) 的推导，单次结论不能直接外推为正则化差距的渐近等价。

### 5.3　接回原式 (4a)

按原项目记号，\(K_k\) 是限制在完整 \(SU(2)\) singlet 子空间 \(A_k\) 的 \(k\) 次信道，\(k\) 为偶数，\(d_k=\dim A_k=\binom{k}{k/2}/(k/2+1)\)。记 \(c_k^{\rm s}=\max I_c(K_k)\)，\(c_k^{\rm ph}=\max I_c(N^{\otimes k})\)，均用 bit。式 (4a) 在保留全部真实项和块内损失后，其分子为
\[
 \mathcal A_{\mathscr D}
 =I_c(\rho,N^{\otimes kt})-tc_k^{\mathscr D}
 ={\rm TC}_E-{\rm TC}_B-
 \sum_{j=1}^t(c_k^{\mathscr D}-I_c(\rho_j,N^{\otimes k})) .
\]
此处 \({\rm TC}\) 是各块熵之和减总熵，用 bit。物理全域有 \(c_k^{\rm ph}=kR_h\)。原域取 \(I_{A_k}/d_k\) 竞争，Bob 的熵亏不超过输入熵亏，环境熵亏非负，故
\[
 0\le kR_h-c_k^{\rm s}\le \kappa_k:=k-\log_2 d_k\le 2\log_2(k+1).
\]
结合 (3)，对每个 \(t\) 和任意允许的输入，
\[
 \boxed{\frac{\mathcal A_{\mathscr D}}{kt}
 \le \mathbf1_{\{\mathscr D={\rm s}\}}\frac{\kappa_k}{k}
 -\frac{D(B\Vert \pi_{kt})}{2kt\ln2}.}\tag{11}
\]
如沿用旧包有限网近似，再照原约定加 \(4/(k^2\ln2)\)。所以此区间内一般非稳定子编码的有符号核心余量已经有趋零模量。若使用原始 \(a_n=\max_\rho[2I_c(\rho,K_n)-S(\rho)/\ln2]\) 的望远镜接口，则 \(T_G(n)+T_\lambda(n)=R_h-a_n/n\)。这不意味着原域在有限 \(n\) 的两个非负尾分别为零。式 (11) 暂时不能用于 \(p=0.10\)。

## 6　首次偏离的定位

在 \(0\le p\le1/4\) 令 \(\delta(p)=Q(N_p)-R_h(p)\)。对任何固定输入，随噪声增加，Bob 由后接信道得到，所以 \(D_B\) 不增。采用两级 Stinespring 环境后丢弃第二级即可恢复前一级环境，故 \(D_E\) 不减。两组基准也做同一变换。由 (4) 及 \(Q\) 的单调性，
\[
 0\le\delta(p_2)-\delta(p_1)\le R_h(p_1)-R_h(p_2)\qquad(p_1\le p_2).
\]
故零集是闭区间 \([0,p_{\rm on}]\)。环境与 Bob 的二阶夹心量分别有权重 \(\nu^{|P|}\) 与 \(\eta^{2|P|}\)。若 \(\nu>\eta^2\)，一条足够长的 Z 校验就有严格增益。具体地，输入 \((I+Z_{\rm Pauli}^{\otimes k})/2^k\) 给 \(D_B\le\eta^{2k}\)，环境的配对条件熵至少 \(c_p\nu^k/\sqrt{k+1}\)。后一估计可在几何倾斜的配对错误分布下只计两似然相等的事件。每个位置对数似然差除以 \(\ln((1-p)/q)\) 后为对称的 \(0,\pm1\) 步，非零步数为二项变量，取偶概率有正常数下界。给定偶数步，中央二项系数给回到零的概率下界为常数倍 \(1/\sqrt{k+1}\)。此时原分布正好等于倾斜分布乘 \(\nu^k\)，条件熵为 \(\ln2\)。因此
\[
 \boxed{p_L\le p_{\rm on}\le p_\times
       =\frac34(1-\eta_\times),\quad \eta_\times^3+\eta_\times^2=1,\quad
       p_\times=0.1838417503149804\ldots .}\tag{12}
\]
右端是 \(\nu=\eta^2\) 的根。强猜想要求 \(p_{\rm on}=p_\times\)，本稿尚未判定。(1) 在 \(0.10\) 失效也不给出反例。


## 7　推广到一般单比特保幺信道

独立结论如下。令 \(\mathcal M\) 为保幺的单比特量子信道，\(J_\mathcal M=(\mathrm{id}\otimes\mathcal M)(\Phi_2)\) 为迹 1 的 Choi 态。则
\[
 \boxed{1-\lambda_{\max}(J_\mathcal M)\le p_L
 \quad\Longrightarrow\quad Q(\mathcal M)=1-\frac{S(J_\mathcal M)}{\ln 2}.}\tag{13}
\]
同样的等号对这类信道的任意有限张量积按各因子相加成立，输入可在不同因子间纠缠。式 (2) 中的 \(1/2\) 是各向同性时得到的常数，一般情形下使用下文的常数。这里只处理单比特输入和单比特输出。

先证 Pauli 情形，概率向量为 \(w=(1-p,x_1,x_2,x_3)\)，\(x_i\ge0,\ \sum_i x_i=p\)。设 \(\{i,j,k\}=\{1,2,3\}\)，定义
\[
 b_i=p-x_i,\quad a_i=1-b_i,\quad \eta_i=1-2b_i,\quad
 \nu_i=2\sqrt{(1-p)x_i}+2\sqrt{x_j x_k},
\]
\[
 g(b)=\big[(1-b)^{2/3}+b^{2/3}\big]^3,\qquad
 k(b)=\frac{g(b)}{2-g(b)}.
\]
在 \(0\le b_i<1/2\) 下，一个更精细的充分判据是
\[
 \boxed{\sum_i \nu_i k(b_i)\le1 .}\tag{14}
\]
记 \(t_i\) 为轴 i 的抽取概率，选 \(t_i\ge \nu_i k(b_i)\)，\(\sum_i t_i=1\)，并置 \(r_i^2=\nu_i/t_i\)。零概率的轴从不抽取，当两者均为零时不需定义商。沿轴 i，物理翻转率正是 \(b_i\)，而
\((1+r_i^2)g(b_i)\le2\) 正好是 (5)。若 \(b_i=0\)，直接用 \(h=T_{r_i}f\)。第 2 节逐位迭代允许参数逐位不同。于是 (6) 中每个非平凡字在其轴 i 的左权重变成 \(t_i r_i^2=\nu_i\)，恰与真实环境碰撞系数匹配。右权重变成 \(t_i\le1\)，所以仍然有 \(\tau V^2\) 上界。第 4 节不变，得 \(D_E\le D_B\)。有零误差概率时，夹心算子逆幂在环境参考态的支撑上理解。

若 \(\mu=\max_i t_i<1\)，在 (6) 右侧用 \(\mu^{|P|}\) 控制每个权重，再取超收缩指数 \(1+\mu\) 得
\[
 D_E\le \frac{2\mu}{1+\mu}D_B .
\]
在 (14) 取严格不等时，可以将剩余概率均分给三个轴，使 \(\mu<1\)。对不同物理位各选自己的轴分布即可证明张量积结论，右侧用所有位置上最大的 \(\mu\)。也可略去超收缩，直接得到容量可加性。

**为什么相同总误差下各向同性最难通过 (14)。** 下证 \(0<p\le p_L<0.032\) 时
\[
 \sum_i\nu_i k(b_i)\le 3\nu k(2p/3),\qquad
 \nu=2\sqrt{(1-p)p/3}+2p/3.
\]
由 \(2\sqrt{x_jx_k}\le b_i\)，只需证明
\[
 f(x)=m(x)k(p-x),\qquad m(x)=2\sqrt{(1-p)x}+p-x
\]
在 \([0,p]\) 凹，再用 Jensen。以下给出保守的有理界以免依赖采样验证。记 \(b=p-x,\ y=(b/(1-b))^{1/3}\)，则 \(0<y<1/3\)。直接微分，
\[
 g=\frac{(1+y^2)^3}{(1+y^3)^2},\quad
 g'(b)=\frac{2(1+y^2)^2(1-y)}{y(1+y^3)},\quad
 k'(b)=\frac{2g'(b)}{(2-g)^2}>0.
\]
当 \(0<y\le1/4\) 时，
\[
 \frac{d}{dy}\ln k'(b)
 =\frac{4y}{1+y^2}-\frac1{1-y}-\frac1y-\frac{3y^2}{1+y^3}
    +\frac{2\,dg/dy}{2-g}<0.
\]
确实前四项和至多 \(-4\)。又 \(dg/dy=6y(1-y)(1+y^2)^2/(1+y^3)^3\le(18/16)(17/16)^2\)，且 \(2-g\ge2-(17/16)^3\)，故最后一项小于 4。此时 \(k''(b)<0\)。

当 \(1/4\le y<1/3\) 时，\(b\ge1/65\)，从而 \(x\le0.032-1/65<0.017\)。\(g''(b)<0\) 由上式中前四项和为负得到，因为 \(4y/(1+y^2)\le4/3\) 且 \(1/y>3\)。所以
\[
 \frac{k''(b)}{k'(b)}
 \le\frac{2g'(b)}{2-g(b)}
 \le\frac{16(10/9)^2}{2-(10/9)^3}<32,
 \qquad
 \frac{2m'(x)}{m(x)}
 \ge \frac{2(\sqrt{0.968/0.017}-1)}{2\sqrt{0.017}+0.032}>40 .
\]
两段中均有 \(m'(x)>0,m''(x)<0\)，故
\(f''=m''k-2m'k'+mk''<0\)，端点用连续性。由此 (14) 的左端至多 \(3\nu k(2p/3)\)，且仅在各错误等概率时取等。式 (1) 就是令这个最大值为 1。这里的最坏分配针对充分判据本身。


还可对 (13) 的整个区域统一取 \(\mu\le2/5\)，故 \(D_E\le(4/7)D_B\)。证明只须说明每个 \(\nu_i k(b_i)<2/5\)，因为各下限之和不超过 1，三个上限之和为 \(6/5\)。固定比例 \(x/p\)，上述 \(f(x)\) 随 p 非减，故可在 \(p=0.032\) 作检验，凹性证明在此处仍成立。取 \(b_*=1/126,\ x_*=0.032-b_*\)，对应 \(y_*=1/5\)。代入公式，用有理数及平方夹住根号，得 \(0.3131<m<0.3132,\ 5.342<m'<5.343,\ 1.239<k<1.240,\ 21.53<k'<21.54\)。故 \(f(x_*)<0.389,\ |f'(x_*)|<0.15\)，由凹切线在整个区间 \(f<0.389+0.15\times0.032<2/5\)。

**一般保幺情形。** 在 Bloch 球上，保幺信道由实三阶线性映射表示。取带符号的奇异值分解，将两个正交因子都调整到 \(SO(3)\)，对应输入、输出两端的单比特酉。剩下的对角 Bloch 映射是 Pauli 通道，因为其 Choi 态在 Bell 基下对角，完全正性给出四个非负概率。用固定 Pauli 酉重排至最大概率对应恒等。预后酉保持容量与 Choi 谱，故 \(1-\lambda_{\max}\) 正是所需的 p，得到 (13)。可对照 [On unital qubit channels](https://arxiv.org/abs/2301.01358) 的规范形。

## 参考文献及证明依赖

- I. Devetak, [The private classical capacity and quantum capacity of a quantum channel](https://arxiv.org/abs/quant-ph/0304127)。两种容量的正则化公式。I. Devetak、A. Winter, [Distillation of secret key and entanglement from quantum states](https://arxiv.org/abs/quant-ph/0306078)。单向蒸馏。
- M. Müller-Lennert 等，[On quantum Rényi entropies](https://arxiv.org/abs/1306.3142)。夹心 Rényi 散度随阶数单调。K. M. R. Audenaert，[A sharp continuity estimate for the von Neumann entropy](https://arxiv.org/abs/quant-ph/0610146)。熵连续性。
- A. Montanaro、T. J. Osborne，[Quantum Boolean Functions](https://arxiv.org/abs/0810.2435)，定理 46。C. King，[Hypercontractivity for semigroups of unital qubit channels](https://arxiv.org/abs/1210.8412)，定理 1。仅用于把 (2) 的常数从 1 改进到 \(1/2\)。
- D. Leung、J. Watrous，[On the complementary quantum capacity of the depolarizing channel](https://arxiv.org/abs/1510.01366)。C. Hirche、F. Leditzky，[Bounding quantum capacities via partial orders and complementarity](https://arxiv.org/abs/2202.11688)。涉及 (10) 的严格性和一般上界。
- F. Leditzky、D. Leung、G. Smith，[Quantum and private capacities of low-noise channels](https://arxiv.org/abs/1705.04335)。既有低噪声近似结果。

本文的低噪声精确取等和式 (2) 是本轮推导。上述参考文献提供所注明的工具或对照。整数区间程序仅核实数值判据，不代替一般不等式证明。
