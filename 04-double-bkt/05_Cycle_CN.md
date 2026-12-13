# 随机环空间稳定子输入的精确临界律

2026-12-13，独立研究稿。本文给出真实量子输入、双侧解析估计和最先出现的临界常数。证明只需要有限维相干信息下界、基础概率和下面详述的插值。尚待独立复核。

## 1　定理与两种噪声

记
\[
 q=p/3,\quad w=1-p,\quad \eta=1-4q,\quad
 \nu=2\sqrt{wq}+2q,\quad \ell=\ln(w/q),\quad
 g=\ln(\nu/\eta^2),\qquad H(p)=1-h_2(p)-p\log_2 3.
\]
用 \(p_\times\) 表示 \(g=0\) 的根，\(p_\times=0.1838417503149804\ldots\)。下标 \(\times\) 表示在这个点取值。
\[
 \sigma_p^2=\frac{2\sqrt{wq}}{\nu}\ell^2,\qquad
 B_g=\frac{\pi\sigma_\times}{\sqrt8}=2.5478510050\ldots,\quad
 B_L=\frac{B_g}{\sqrt{g'(p_\times)}}=1.01057404489\ldots .
\]

图有 n 条边，每条边对应一个物理 qubit。度为 2 和 4 的顶点分别有 \(m_2,m_4\) 个，\(2m_2+4m_4=2n\)。把顶点的半边均匀随机配对，允许环和重边。等价地，把 n 个变量各自的两个插口与全部顶点插口均匀匹配。令
\[
 z_n=\frac{2m_2+12m_4}{2n}=1+4m_4/n\longrightarrow z\in[1,3].
\]
z 是沿随机边到达一个顶点后可选的其余边数的平均。按以下方式构造输入
\[
 C=\ker_{\mathbb F_2}\partial_G,\qquad
 \rho_C=2^{-n}\sum_{c\in C}Z^c.
\]
\(\partial_G\) 是模二顶点边关联矩阵。自环在关联矩阵中给零列。C 是所有顶点都具有偶度的边集，\(\rho_C\) 是一组交换 Z 校验的共同正本征空间的归一化投影。给定 \(p,z\) 和度数趋近方式，记
\[
 \Delta_n(p,z_n)=\mathbb E_G[I_c(\rho_C,N_p^{\otimes n})/n]-H(p)
\]
为 bit/次的平均增益，\(\underline\Delta,\overline\Delta\) 为其下、上极限。本文给的界对任何趋近方式都成立。先取 \(n\to\infty\)，再取临界极限。

**定理 A。** 当 \(z\eta^2\le1\) 时，若 \(z\nu\le1\)，则 \(\underline\Delta=\overline\Delta=0\)。若 \(z\nu>1\) 则 \(\underline\Delta>0\)。在 \(p\to p_\times,\ h=\ln(z\nu)\downarrow0\) 且 \(z\eta^2\le1\) 的任意路径上，
\[
 \lim\sqrt h\ln(1/\underline\Delta)=
 \lim\sqrt h\ln(1/\overline\Delta)=B_g . \tag{20}
\]
特别地，可以将图按物理噪声调到 \(z=\eta^{-2}\)。于是 \(h=g\)，根的位置是 \(z_\times=1/\nu_\times=1+\eta_\times\)，后者恰好来自 \(\eta_\times^3+\eta_\times^2=1\)。给全容量的无条件推论是
\[
 \boxed{\limsup_{p\downarrow p_\times^+}
 \sqrt{p-p_\times}\ln\frac1{Q(N_p)-H(p)}\le B_L .} \tag{21}
\]
这是下界方向。式 (20) 为指定随机码族的精确对数渐近，未作全容量的匹配上界声称。上极限、下极限的写法避开假设平均增益本身对每个 p 都有极限。

## 2　两个精确的经典表达式

此后熵用 nat。对任一图，
\[
 (I_c-n H(p))\ln 2=D_E-D_B.
\]
右边分别是相对于完全混合输入时两端基准的相对熵。对 Bob，输入在计算基是 \(C^\perp\) 上均匀，通道独立翻转每位的概率是 \(2q\)。所以 \(D_B=n\ln2-H_{\rm nat}(X+e)\)，其中 X 是均匀割空间字，e 为这些翻转。用 Walsh 展开或二阶 Rényi 界，
\[
 0\le D_B\le\ln\sum_{c\in C}(\eta^2)^{|c|}. \tag{22}
\]
对环境，误差基按 Pauli 字模 C 分块。不同陪集没有相干，每个陪集是一块秩一矩阵，因为稳定子对码空间作用为恒等。块的迹等于陪集概率。故环境散度为真实错误给定其陪集的熵。等价地，令均匀 \(U\in C\) 经过二元输入对称信道 \(\mathcal W\)，传 x 时输出为独立 Pauli 错误乘 \(Z^x\) 后的标号（忽略相位），则
\[
 D_E=H_{\rm nat}(U\mid\mathcal W^{\otimes n}(U),G=g_0). \tag{23}
\]
这里 \(g_0\) 表示当前固定图。因为每个输出下的后验就是相应陪集上的归一化错误概率。发送 0 时的全对数似然比 L 以概率 \(w,q,2q\) 取 \(\ell,-\ell,0\)。其 Bhattacharyya 系数为 \(\nu\)，以 \(e^{-L/2}\) 重加权并归一化后，一个步长的方差恰为 \(\sigma_p^2\)。

**Bob 的精确零成本区间。** 对 \(s\ge0\) 有
\[
 \mathbb E\sum_{c\in C}s^{|c|}=
 \sum_{j=0}^n\frac{\binom nj s^j}{\binom{2n}{2j}}
 [x^{2j}](1+x^2)^{m_2}(1+6x^2+x^4)^{m_4}.
\]
给定 j 条边，它们的 \(2j\) 个插口在所有插口中均匀选取，每点需取偶数个，便得此式。多项式按系数被 \((1+x^2)^{m_2}(1+3x^2)^{2m_4}\) 控制。用 Maclaurin 初等对称均值不等式，\(x^{2j}\) 的系数至多为 \(\binom nj z_n^j\)。再用 \(\binom nj^2\le\binom{2n}{2j}\) 得
\[
 \frac1n\mathbb E D_B\le\frac{\ln(n+1)}n+[\ln(z_n\eta^2)]_+ .
\]
故 \(z\eta^2\le1\) 时极限为零。这里即使平均分支数只渐近取等也成立。

## 3　环境熵上界来自树上的实余弦

二元输入输出对称信道简称 BMS。以下一律用全对数似然比，不用半对数。对 BMS 消息 a，L 按发送 0 采样，
\[
 \mathcal H(a)=\mathbb E\ln(1+e^{-L}),\quad
 Z(a)=\mathbb E e^{-L/2},\quad
 F_k(a)=\mathbb E[e^{-L/2}\cos(kL)] .
\]
可有 \(L=+\infty\)，此时贡献均为零。由 \(\ln(1+x)\le\sqrt x\) 知 \(\mathcal H\le Z\)。同一比特的独立观测记作 \(a*b\)，对应 L 相加。由 BMS 对称性，\(e^{-L/2}da(L)\) 是偶测度，故 \(F_k(a*b)=F_k(a)F_k(b)\)，Z 为 \(k=0\) 特例。独立比特的异或消息记作 \(a\boxast b\)，则 \(X=|\tanh(L/2)|\) 相乘。给定无符号 L 大小后，
\[
 F_k(a)=\mathbb E f_k(X),\qquad
 f_k(x)=\sqrt{1-x^2}\cos(2k\operatorname{atanh}x).
\]
这些公式来自两种符号的条件概率比为 \(e^{|L|}\)。所有混合消息均保留混合标签。

**截断余弦引理。** 取小 \(k>0,\ T=\pi/(2k)\)，有
\[
 F_k(a_1\boxast\cdots\boxast a_j)\le\sum_{i=1}^j F_k(a_i)+C(j+1)e^{-T/2},
 \quad 1\le j\le3 . \tag{24}
\]
确实 \(x_0=\tanh(T/2)\) 为首个零点，
\[
 f_k''(x)=-(1+4k^2)\cos(2k\operatorname{atanh}x)/(1-x^2)^{3/2}
\]
在 \([0,x_0]\) 非正且 \(f'_k(0)=0\)。在 \(x_0\) 以后用切线延长，再减去延长函数在 1 的值。切线在 1 的值恰为 \(-2k e^{-T/2}\)。所得函数 \(\tilde f\) 非负、凹、递减且 \(\tilde f(1)=0\)，与 \(f_k\) 的一致差至多 \(C e^{-T/2}\)。函数 \(b(s)=\tilde f(1-s)\) 是增凹函数且 \(b(0)=0\)，于是 \(b(s+t-st)\le b(s)+b(t)\)，当 \(s+t>1\) 可先缩至两项和为 1。对 X 的乘法即得 (24)。在 \(k=0\) 有精确的 \(Z(\boxast_i a_i)\le\sum_i Z(a_i)\)。

**另一个尾界。** 对任意固定 \(0<\delta<1\)，在 \(|L|\le(1-\delta)T\) 余弦至少为 \(\sin(\pi\delta/2)\)。外部的倾斜概率至多 \(2e^{-(1-\delta)T/2}\)，因 \(Z=\mathbb E\operatorname{sech}(|L|/2)\)。故
\[
 Z(a)\le C_\delta\big(F_k(a)+4e^{-(1-\delta)T/2}\big). \tag{25}
\]

**有限深树与极限次序。** 在随机边处看固定深度，出现碰撞概率 \(O_{\rm depth}(1/n)\)。到达的顶点度 j 渐近独立，服从插口分布 \(\rho_j=\lim j m_j/(2n)\)，\(z=\sum_j\rho_j(j-1)\)。可把均匀 C 码字的条件熵改写为独立均匀位经过通道，再把全部真实校验结果给解码者的条件熵。每个可行的综合征可平移为零，BMS 协变性使平均条件熵不变。只保留根附近树上的检查和观测，删除其他信息，根比特条件熵只能增大。对独立先验，树上可精确消去叶节点。校验节点的已知奇偶符号只翻转消息符号，沿真实比特规范化后得到独立 BMS 消息。因此若
\[
 a_0=\mathcal W,\qquad b_j=\sum_{r=2,4}\rho_r a_j^{\boxast(r-1)},\qquad
 a_{j+1}=\mathcal W*b_j,
\]
则由联合熵不超过单体熵和，
\[
 \limsup_n n^{-1}\mathbb E D_E\le
 \mathcal H(\mathcal W*b_j*b_j)\le \nu z^2 Z(a_j)^2
 \quad\text{对每个固定 j}. \tag{26}
\]
这里 j 表示深度。没有假定有限图的全局最优解码等于树上传信。

设
\[
 \nu(k)=F_k(\mathcal W)=2q+2\sqrt{wq}\cos(k\ell).
\]
小 k 时它为正。由 (24)，若 \(z\nu(k)<1\)，则
\[
 \limsup_j F_k(a_j)\le \frac{C e^{-T/2}}{1-z\nu(k)} .
\]
如果 \(z\nu\le1\)，先取深度极限再让 \(k\to0\)，由 (25)、(26) 得熵率零，即使临界处的分母为 \(O(k^2)\) 也不影响。现在设 \(h=\ln(z\nu)>0\) 很小，固定 \(0<\lambda<1\)，选
\[
 T=(1-\lambda)\frac{\pi\sigma_p}{\sqrt{8h}},\qquad k=\pi/(2T).
\]
因 \(\ln(z\nu(k))=h-\sigma_p^2 k^2/2+O(k^4)\)，有 \(1-z\nu(k)\ge c_\lambda h\)。于是
\[
 \limsup_n n^{-1}\mathbb E D_E
 \le C_{\lambda,\delta} h^{-2}\exp[-(1-\delta)T].\tag{27}
\]
让 h 趋零以后再让 \(\lambda,\delta\) 趋零，就得到 (20) 所需上界。平方来自根边两端同时有独立的树消息。

## 4　环境熵下界所用的插值公式

置 \(P(x)=\sum P_r x^r\)，其中 \(P_r\) 为顶点计数比例的极限，\(\bar r=P'(1)\)，\(\rho_r=rP_r/\bar r\)。给任意 BMS 试探消息 V，定义
\[
 U=\sum_r\rho_r V^{\boxast(r-1)}.
\]
则
\[
 \liminf_n\frac{\mathbb E D_E}{n}
 \ge \mathcal H(\mathcal W*U*U)+2\mathcal H(V)
 -2\mathcal H(V*U)-\frac{2}{\bar r}\sum_r P_r\mathcal H(V^{\boxast r}). \tag{28}
\]
这是 [Montanari, Tight bounds for LDPC and LDGM codes under MAP decoding](https://arxiv.org/abs/cs/0407060) 定理 2 第 3 项和式 (6.2) 在变量度 2 的特例。其检查度多项式只含偶次，故在整条实轴上凸。下面再给一个用少量已知比特解耦的证明，避免依赖任何一般的精确 Bethe 解猜想。

**解耦引理。** 对任意 n 个二元变量及任意已知数据，额外随机揭示 J 个独立均匀抽取的变量及其指标，允许重复，J 在 \(0,\ldots,L-1\) 均匀。对至多四个新独立均匀指标，给定全部数据后，其联合后验与各自边缘乘积的平均相对熵为 \(O(1/L)\)。确实令 \(b_j\) 为已揭示 j 个变量后下一个随机变量的平均条件熵。它非增，且在 \([0,\ln 2]\) 内。链式法则把所求量写成至多四项 \(b_J-b_{J+s}\) 的期望，求和望远镜即得。若从至少 \(\gamma n\) 个空闲插口中抽取且每变量最多两个插口，指标的联合抽样概率被独立均匀抽样的常数倍压住（固定 \(\gamma>0\)），故同样趋零。此处空闲集合由图决定，先固定图再揭示。用 Pinsker 和有限字母熵连续性，校验熵可按独立后验计算，误差 \(o(1)\)。多条独立信道的互信息加法误差也为 \(o(1)\)，因为输出总相关由输入总相关控制。

**替换过程。** 从 n 个独立均匀比特及其 \(\mathcal W\) 观测开始。先在全部变量插口上放独立的 U 观测，但均匀随机空出 R 个插口，R 在 \([\gamma n,2\gamma n]\) 内的整数上均匀。另作前述 \(L=\lfloor\sqrt n\rfloor\) 个以内的随机揭示，始终保留。按随机顺序把校验节点逐一放入。对下一个度 r 节点，从尚放 U 的插口中均匀抽 r 个，把它们的 U 观测删掉，改为给出这些比特的真实异或。可预先随机排列全部插口，把末 R 个空出。按顺序用前面的插口执行替换，因此任意时刻的真实检查部分服从标准匹配。总顶点数记 m，做 \(m-\lceil 2\gamma n\rceil\) 步即可，取 \(\gamma\) 充分小。此时还剩 \(O(\gamma n)\) 个插口和检查未处理。每个二元观测或检查改变熵至多 \(\ln2\)，所以起点与终点相对于所需两个模型的总误差为 \(O(\gamma n+\sqrt n)\)。

固定已做的真实检查后，先删去本轮 r 个 U、尚未加入校验时的模型称为中间模型。它在剩余插口中均匀空出 \(R+r\) 个，再从空位中均匀选 r 个用于新校验。因 R 均匀，\(R+r\) 的分布与 R 的全变差为 \(O(1/(\gamma n))\)，对有界的单步熵差可改用同一中间模型，去掉它对 r 的依赖。新插口可由有放回抽样替代，碰撞误差 \(O(1/(\gamma n))\)。余下检查度分布在平均意义下距全局分布 \(O_\gamma(n^{-1/2})\)，由无放回抽样的方差公式即得。在剩余检查数至少 \(2\gamma n\) 的整个过程中这个估计一致。即使后验与剩余度数相关，乘上有界单步函数仍只有上述误差。

**每步熵差。** 在中间模型的后验中，令 \(u_l\) 为随机空闲插口对应比特的条件磁化强度 \(\mathbb E[(-1)^X\mid\mathrm{data}]\) 的 \(2l\) 次方在插口上的平均。令 \(v_l=\mathbb E\tanh^{2l}(L_V/2)\)，则 U 的对应矩为 \(U_l=P'(v_l)/\bar r\)。设 \(c_l=1/[2l(2l-1)]\)。由
\(h_{\rm nat}((1+x)/2)=\ln2-\sum_{l\ge1}c_l x^{2l}\)，在可忽略的平均误差下，加入真实校验使熵减少 \(\ln2-\sum c_l u_l^r\)，原先的 r 个 U 观测使熵减少 \(r\sum c_l U_l(1-u_l)\)。后一式由把 BMS 写成带已知可靠度的二元对称信道而得。故替换后的熵减去替换前的熵，平均至少为
\[
 -\ln2+\sum_l c_l\big(P(u_l)+P'(v_l)(1-u_l)\big)
 \ \ge\ -\ln2+\sum_l c_l\big(P(v_l)+P'(v_l)(1-v_l)\big)
\]
再作后验平均并扣回 \(o(1)\)。第二步用凸性，级数绝对可和。乘以 \(m/n\to2/\bar r\)，加起点每位 \(\mathcal H(\mathcal W*U*U)\)，先令 n 趋大再令 \(\gamma\to0\)。利用
\(\mathcal H(V\boxast U)+\mathcal H(V*U)=\mathcal H(V)+\mathcal H(U)\) 即得 (28)。这个恒等式是对两个独立比特和它们的观测先揭示异或再揭示其中一位的熵链式法则。


## 5　截断余弦的反向构造

定义有限部分的倾斜测度 \(\tilde a(dx)=e^{-x/2}a(dx)\)，其质量为 \(Z(a)\)。给一个非负偶密度 f，若 \(\int e^{x/2}f(x)dx\le1\)，则令 \(a(dx)=e^{x/2}f(x)dx\)，剩余概率放在 \(+\infty\)，即得到一个合法 BMS 消息。具体可按绝对似然选择二元对称信道，剩余概率给完美观测。连续混合也可在固定参数下由有限混合逼近。

设试探 V 取有限 L 的概率为 \(\alpha\)，\(Z(V)=\beta\)。对有界正整数 r，
\[
 \|\widetilde{V^{\boxast r}}-r\tilde V\|_{\rm TV,mass}\le C_r\alpha\beta .
\]
这里使用符号测度绝对值的总质量。恰有一个有限消息时贡献 \(r(1-\alpha)^{r-1}\tilde V\)，至少两个有限时用 \(\sqrt{1-\prod X_i^2}\le\sum_i\sqrt{1-X_i^2}\) 即得余项。对变量卷积 \(*\)，倾斜测度则直接作普通卷积。熵是有界核 \(\kappa(x)=e^{x/2}\ln(1+e^{-x})\) 对倾斜测度的积分。这些事实给
\[
 \begin{aligned}
 \mathcal H(\mathcal W*U*U)&=z^2\mathcal H(\mathcal W*V*V)+O(\alpha\beta^2),\\
 \mathcal H(V*U)&=z\mathcal H(V*V)+O(\alpha\beta^2),\\
 \mathcal H(V^{\boxast r})&=r\mathcal H(V)-\tbinom r2\mathcal H(V*V)+O(\alpha\beta^2).
 \end{aligned}
\]
最后一式由前节对偶恒等式逐次加一条 V 得出。这一步保留两个 Bhattacharyya 因子，若仅用出现三个有限消息的概率，会损失临界常数。把三式代入 (28)，得到
\[
 \liminf_n n^{-1}\mathbb E D_E
 \ge z\big[z\mathcal H(\mathcal W*V*V)-\mathcal H(V*V)\big]-C\alpha\beta^2 .\tag{29}
\]

现在令
\[
 f_T(x)=T^{-1/2}\cos(\pi x/(2T))\,{\bf1}_{|x|\le T},\qquad
 \tilde V(dx)=a_T f_T(x)dx,\qquad a_T=e^{-T/2}T^{-6}.
\]
有 \(\|f_T\|_2=1\)，\(\beta=O(a_T\sqrt T)\)，\(\alpha\le e^{T/2}\beta=O(T^{-11/2})\)，所以大 T 时试探合法，余项 \(O(\alpha\beta^2)=o(a_T^2/T^2)\)。
令 \(C_T(x)=(f_T*f_T)(x)\)。因偶性，这也是平移自相关。对于固定 x，
\[
 T^2(1-C_T(x))\longrightarrow \pi^2x^2/8,\qquad
 0\le T^2(1-C_T(x))\le\pi^2x^2/8 .
\]
这是恒等式 \(1-C_T(x)=\|f_T(\cdot-x)-f_T\|_2^2/2\) 和 \(f_1\) 的弱导数平方范数 \(\pi^2/4\) 的直接应用。核 \(\kappa\) 有指数尾，二阶矩有限，\(K_0=\int\kappa(x)dx>0\)。环境步长的倾斜测度记作 \(\nu\mathbb P_J\)，它均值为零，方差为 \(\sigma_p^2\)（这里均值方差指归一化的 \(\mathbb P_J\)）。于是
\[
 \begin{aligned}
 \mathcal H(V*V)/a_T^2&=\int \kappa(x) C_T(x)\,dx,\\
 \mathcal H(\mathcal W*V*V)/a_T^2
 &=\nu\int\kappa(x)\mathbb E C_T(x-J)\,dx,\\
 \frac{\mathcal H(\mathcal W*V*V)}{\mathcal H(V*V)}
 &=\nu\left(1-\frac{\pi^2\sigma_p^2}{8T^2}+o(T^{-2})\right). \tag{30}
 \end{aligned}
\]
最后一步的二阶项相减恰抵消核自身的二阶矩。p 在根附近变化时步长一致有界，支配收敛仍适用。

若 \(z\nu>1\) 固定，取足够大 T 即有正的下界。若 \(h=\ln(z\nu)\downarrow0\)，固定 \(\lambda>0\)，取
\[
 T=(1+\lambda)\frac{\pi\sigma_p}{\sqrt{8h}} .
\]
则 (29) 右侧至少为 \(c_\lambda h e^{-T}T^{-12}\)。结合 (27)，再让 \(\lambda,\delta\) 趋零，可见每位的环境熵亏损上下极限共有精确的对数渐近。由第 2 节 Bob 的零成本性便证定理 A。由于对每个 n 期望不超过某张有限图的值，而一般量子容量是所有有限块每位相干信息的上确界，(21) 也是物理输入的可达结论。换底的 \(\ln2\) 在指数常数中消失。

## 6　图标度与物理含义

根附近
\[
 g'(p_\times)=
 \left[\frac{(1-2p)/\sqrt{3p(1-p)}+2/3}{\nu}
 +\frac8{3\eta}\right]_{p=p_\times}=6.3564081409\ldots .
\]
式 (20) 和 (21) 的常数都能从一个三点步长分布读出。Bob 端的二阶信息传播按 \(\eta^2\) 衰减，环境中两个 Pauli 错误难以区分的质量按 \(\nu\) 衰减。图把二者同时放大 z 倍。只有在 \(z\nu>1\) 且 \(z\eta^2\le1\) 的一侧，两种效应才被分离。根处两个阈值同时取等。对数似然的随机游走在宽度 \(2T\) 的区间内，最低模为余弦，代价是 \(\pi^2\sigma^2/(8T^2)\)。令它等于超临界量 h 给出 \(T\sim\pi\sigma/\sqrt{8h}\)。两端独立消息带来的指数为 \(e^{-T}\)。

这里的双侧渐近针对随机图平均相干信息的超额。图可以有依赖 n 的环，推导没有把所有约束都当作独立，也没有把环数直接当作编码收益。若希望把结论表述为典型图，交换两对匹配线只改变有界个奇偶约束。按独立比特加综合征模型，环境熵变化为 \(O(1)\)。Bob 的随机顶点标号经两张图得到的输出至多在有界个坐标不同，熵变化也是 \(O(1)\)。对均匀随机排列逐步揭示，利用交换两项的耦合及 Azuma 不等式，每位熵在固定 p 下以概率趋一偏离期望 \(o(1)\)。这允许在先固定 p、后取大块时用典型图表述，未证明最优图、任意编码或临界双极限的统一收敛。

