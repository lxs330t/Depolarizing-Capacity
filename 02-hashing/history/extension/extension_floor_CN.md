# 退极化量子容量的可降解扩展上界至少会高出 hashing 多少？

记 \(p\) 为三个非恒等 Pauli 的总概率，\(p_0=1-p\)，\(p_1=p_2=p_3=p/3\)，\(N_p\) 为物理信道。记 \(U(N)\) 为所有可降解扩展容量的下确界，每个候选可使用任意有限维辅助空间。由[联合扩展可加性](extension_additivity_CN.md)，每个联合 \(k\) 次使用的可降解扩展 \(F_k\) 必有 \(Q(F_k)/k\ge U(N_p)\)。下文给出
\[
 \boxed{U(N_{.10})-R_h(.10)>0.009838938883816,\qquad
 U(N_{.10})>0.382347095222419.}
\]
这是**某类上界本身的下限**。它既不提供 \(Q(N_p)\) 的新下界，也没有表明真实量子码能超过 hashing。在完全 less-noisy 但不可降解的扩展中，本证明所用的双份环境未必存在。

## 1. 由恢复定理得到边缘固定的二可扩态

把任一扩展的恢复作成等距，令 \(Q\) 为物理输出，\(T\) 为恢复余项，\(E\) 为扩展环境。扩展的 Bob 可等价看成 \(QT\)，丢 \(T\) 后得到 \(N_p\)。取全混合输入的标准纯化，得到纯态 \(\psi_{RQTE}\)，其中 \(R\) 为输入参考，\(D=ET\) 为原物理互补的环境。相干信息之差恰为
\[
 d=I_c(F,I/2)-R_h(p)=I(R:T\mid Q)_\psi=I(R:T\mid E)_\psi .
\]
第一式来自相干信息等于负条件熵，第二式来自纯态对偶。由于 \(F\) 可降解，在 \(QT\) 上实施其真实降解器得到 \(E'\)，保留 \(RE\)，便有 \(\psi_{RE}=\psi_{RE'}\)。这给 \(RE\) 在环境侧的二可扩展，必要时交换平均。

对 \(R,E,T\) 用 [Sutter、Tomamichel、Harrow, Corollary 3.7 及式 (29)](https://arxiv.org/pdf/1507.00303)。存在一条 CPTP 恢复 \(\mathcal L:E\to D\) 使得
\[
 \mathcal L(\psi_E)=\psi_D,\qquad
 d\ge D_{\rm M}(\psi_{RD}\Vert\tau_{RD}),\qquad
 \tau_{RD}=({\rm id}_R\otimes\mathcal L)(\psi_{RE}).
\]
\(D_{\rm M}\) 为对共同 POVM 取上确界的经典相对熵。对 \(E,E'\) 各施同一 \(\mathcal L\)，故 \(\tau\) 在 \(D\) 侧仍有二可扩展，记作 \(\Omega_{RDD'}\)，并且 \(\tau_D=\psi_D\) 精确成立。

由 Stinespring 唯一性，原物理互补在 \(D\) 上只差一个等距。用其在输出支撑上的逆，并在支撑外补 CPTP 返回，就能把 \(\psi,\tau,\Omega\) 的各个环境都回到四维 Pauli 标准表示。测量相对熵的数据处理保持上述下界方向。以下所有投影都在这个四维环境上算。\(p=0\) 可直接用 \(d\ge0\)。

## 2. 整段 \(0\le p\le0.10\) 的解析下限

取 Hermitian Pauli 代表 \(P_a\)。令 \(V:\mathbb C^2\to R\otimes D\) 的矩阵元为
\[
 V_{(r,a),b}=\sqrt{p_a}(P_a)_{br},\qquad \Pi=VV^\dagger .
\]
由 \(N_p\) 幺正混合，\(V^\dagger V=I\)。归一化的互补 Choi 态就是 \(\psi_{RD}=\Pi/2\)。用二元测试 \(\{\Pi,I-\Pi\}\)，可得
\[
 d\ge-\log_2\operatorname{Tr}(\Pi\tau)
 \ge -\log_2\frac{1+s(p)}2,\quad
 s(p)=\frac{1-4p/3+\sqrt{(1-2p/3)^2+4p(1-p)}}{2}.                  \tag{1}
\]
证明如下。令 \(A=\Pi_{RD}\otimes I_{D'}\)，\(B=\Pi_{RD'}\otimes I_D\)，按相同顺序排列。二可扩展性给
\[
 \operatorname{Tr}(\Pi\tau)=\operatorname{Tr}[(A+B)\Omega/2]
 \le(1+\|AB\|_\infty)/2 .
\]
事实上若 \(A=UU^\dagger,B=WW^\dagger\) 为两个等距的像投影，\([U\ W]^\dagger[U\ W]\) 的两对角块是恒等，两非对角块为 \(U^\dagger W\) 与其伴随，故最大特征值为 \(1+\|U^\dagger W\|_\infty=1+\|AB\|_\infty\)。本例中两个等距分别将 \(V\) 嵌入 \(RD\) 与 \(RD'\)，保留另一环境。重排指标后 \(U^\dagger W\) 的 \((c,a)\) 块为 \(\sqrt{p_a p_c}\,\overline{P_a P_c}\)。左乘分块 \(\overline P_c\)、右乘分块 \(\overline P_a\)，即化为 \(\chi(a,c)\sqrt{p_a p_c}I_2\)。对应四维实矩阵在非零标签的和为零子空间上本征值 \(2p/3\)，余下二维块为
\[
 \begin{pmatrix}1-p&\sqrt{p(1-p)}\\\sqrt{p(1-p)}&-p/3\end{pmatrix}.
\]
在指定区间最大奇异值就是 (1) 的 \(s(p)\)，证毕。\(p=.10\) 时该解析代价约为 \(0.008602007464\) bit，\(p\downarrow0\) 时为 \(2p^2/(3\ln2)+O(p^3)\)。

## 3. 试点的有理对偶测试

进一步使用 \(\tau_D=\operatorname{diag}(p_0,p_1,p_2,p_3)\)。为使投影完全实有理，选取错误代表 \(U_a=I,X,iY,Z\)。这只重定环境基矢相位。对实数 \(t>0\) 令
\[
 V(t)_{(r,a),b}=\frac{(1,t,t,t)_a(U_a)_{br}}{\sqrt{1+3t^2}},\quad
 \Pi(t)=V(t)V(t)^\top,\quad C(t)=\Pi(-1/(3t)).
\]
\(V(t)^\top V(-1/(3t))=0\)，两个像正交。真实的 \(\psi_{RD}\) 支撑在其直和内，对 \(C(t)\) 的真实概率为
\[
 r=\frac{p+3(1-p)t^2-2t\sqrt{3p(1-p)}}{1+3t^2}.
\]
这是两个归一权重向量在二维平面上投影的平方，直接相乘也给出该式。取共同三元测量 \(\{\Pi(t),C(t),I-\Pi(t)-C(t)\}\)，为三个结果赋权 \((1,w,0)\)，记 \(W=\Pi(t)+w C(t)\)。零权的结果在真实态上概率为零。将备择态的分布按这些权重归一化，用经典相对熵非负性可得
\[
 d\ge r\log_2 w-\log_2\operatorname{Tr}(W\tau).                  \tag{2}
\]
令 \(J=|0\rangle\langle0|\) 为恒等错误投影。给定有理数 \(\lambda\)，构造 \(RDD'\) 上的实对称矩阵
\[
 B=\tfrac12(W_{RD}+W_{RD'})
    +\lambda\left((1-p)I-\tfrac12(J_D+J_{D'})\right)
\]
（省略未写寄存器上的恒等）。二可扩与固定边缘保证 \(\operatorname{Tr}(B\Omega)=\operatorname{Tr}(W\tau)\)。取以下有理数，十进制写法均为精确输入，
\[
 t=0.1933712994,\quad w=0.000481673,\quad
 \lambda=0.100996763,\quad\beta=0.99318774039861 .
\]
[精确验证器](verify_floor.py) 用有理 Schur 补逐枢轴验收 \(32\times32\) 矩阵 \(\beta I-B\succ0\)。于是 (2) 大于 \(r\log_2 w-\log_2\beta\)。用整数平方根给 \(r\) 作上包络，取对数时把自变量缩至 \([1,2]\) 并用
\[
 0\le\ln x-2\sum_{j=0}^{41}\frac{z^{2j+1}}{2j+1}
 \le\frac{2z^{85}}{85(1-z^2)},\qquad z=(x-1)/(x+1).
\]
这些步骤给 \(d>0.009838938883816\) bit。所有扩展满足 \(Q(F)\ge I_c(F,I/2)\)，且验证器给出的有理下界严格超过上述向下截断数，故取下确界后仍有题首的不等式。加上交接包的 hashing 下界 \(0.372508156338603160\) 即得试点第二个数。

复核只需 Python 标准库，执行 python3 verify_floor.py，不要关闭断言。试探参数的数值优化及其全局最优性均不参与证明。
