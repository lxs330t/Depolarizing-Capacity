# A 第二遍：有限支持重编码能否支付全部尚未覆盖的码？

**结论。** 本次直接攻实际缺口，没有得到全覆盖补偿或新的 $r_n$。可以去掉一个真实的技术障碍：高秩平坦码可在显式极小损失下修剪到可写成两局部秩之积的维数，随后存在合法的全局输入旋转把它映到任意指定的局部乘积码。真正失败之处不是维数或合法性，而是沿这次有限支持变化的真实 Bob／环境熵曲率没有所需控制。下面给精确公式；它们是失败项的定位，不算对最终上界的证明。

所有 $\log$ 以 $2$ 为底。固定实际联合域 $A_n\otimes A_n$，$d=\dim A_n$，物理长度 $L=2n$，真正联合信道记 $K$。本文件的有限变化允许任意合法输入制备，不额外要求中间输入满足 exact-KL；若原码满足 KL，下述取子码仍保留它。

## 1. 可因子化秩的修剪引理

**引理 S1。** 任意 $1\le D\le d^2$ 都存在整数 $r_1,r_2\le d$，使

\[
D'=r_1r_2\le D,\qquad0\le D-D'\le\lfloor\sqrt D\rfloor.
\tag{S1}
\]

**证明。** 令 $h=\lfloor\sqrt D\rfloor$，$r_1=h$，$r_2=\min\{d,\lfloor D/h\rfloor\}$。若未触发 $d$ 上限，余数 $D-h\lfloor D/h\rfloor<h$。若触发，必有 $h\le d-1$；又 $D\le(h+1)^2-1=h^2+2h$，所以 $D-hd\le h$。两种情况都成立。证毕。

给秩 $D$ 的联合投影 $P$，任意选秩 $D'$ 的 $P'\le P$，则

\[
\tfrac12\|\pi_P-\pi_{P'}\|_1
=1-D'/D\le D^{-1/2}.
\tag{S2}
\]

对 $D\ge4$，实际维数的熵连续性（Bob $2^{2n}$、真实环境至多 $4^{2n}$、输入至多 $2^{2n}$）给

\[
|t_K(\pi_P)-t_K(\pi_{P'})|
\le14nD^{-1/2}+5h_2(D^{-1/2}).
\tag{S3}
\]

若 $\log D\ge cn$ 且 $c>0$，该成本在 $n$ 上指数小。若低秩代码已被某外部基线支付，则这个修剪成本不会成为剩余高率部分的主要困难。若没有那项筛选，(S3) 本身并不统一趋于零。

任意给定局部投影 $Q_i\subseteq A_n$、$\operatorname{rank}Q_i=r_i$，都存在输入域中的酉 $U$，使

\[
UP'U^\dagger=Q_1\otimes Q_2.
\tag{S4}
\]

构造方法是先把两个投影的任意正交基一一对应，再把该等距映射扩张到整个输入空间的酉。因此目标输入为实际合法的外部局部乘积，

\[
U\pi_{P'}U^\dagger=\pi_{Q_1}\otimes\pi_{Q_2},\quad
t_K(U\pi_{P'}U^\dagger)=t_{K_n}(\pi_{Q_1})+t_{K_n}(\pi_{Q_2}).
\tag{S5}
\]

这没有假设编码器必须是局部酉。它是重新制备一个合法输入的方法，而非让原协议免费执行跨 Alice/Bob 的操作。当前混态比较接口允许局部任意输入；若最终需 exact-$k_n$ 的局部比较码，仍须支付继承的局部正规形抽取误差。不能从联合 KL 条件自动推断指定秩的局部 KL 码存在。

## 2. 必须使用移动支持的正谱 Gram，而非无限的环境相对熵

写 $\tau=WsW^\dagger$，在平坦情形 $s=I_{D'}/D'$。沿任意酉 $U$ 定义 $\tau_U=UW sW^\dagger U^\dagger$。采用 B 与主控的真实加权矩阵

\[
K^c(X)=M(X\otimes I_b)M^\dagger,\qquad
H=M^\dagger M\ge\beta I,\quad
\operatorname{Tr}_B H=I,
\quad\beta=(2p/3)^{2n}.
\]

记

\[
B_U=K(\tau_U),\qquad
F_U=(\sqrt s\,W^\dagger U^\dagger\otimes I_b)
H(UW\sqrt s\otimes I_b).
\tag{S6}
\]

$F_U$ 是固定的 $D'b$ 维正定密度矩阵，非零谱恰为真实环境谱。若 $\lambda_{\min}(s)\ge\beta^2$，有 $F_U\ge\beta^3 I$。而直接写 $D(K^c\tau_U\Vert K^c\tau)$ 通常为无限大，因为两环境支持不同；不能把这个无限量当成有限支持旋转的余项。

固定 $U=I$ 的正谱坐标为参考，令 $\Delta B=B_U-B_0$、$\Delta F=F_U-F_0$。输入谱不变，精确熵展开给

\[
\boxed{\begin{aligned}
t_K(\tau_U)-t_K(\tau)
={}&-2\operatorname{Tr}\Delta B\log B_0
   +2\operatorname{Tr}\Delta F\log F_0\\
&-2D(B_U\Vert B_0)+2D(F_U\Vert F_0).
\end{aligned}}
\tag{S7}
\]

所有量有限且使用同一个实际 $H$，保留真正权重和全部重数。该式随选定 $W,s,U$ 的坐标规范写出，整体得分差与规范无关。

**失败点。** 支持内镜像驻定和主控全方向驻定只消去 (S7) 在 $U=I$ 的一阶变化，没有给它对有限 $U$ 的符号。$H\ge\beta I$ 与 TP 边缘控制曲率的绝对值，但没有比较两个相对熵项。单独舍弃其中一个有符号项会失去可能为体积量级的代价。

## 3. 一阶条件之后，剩下的是有限路径曲率

任取酉对数 $U=e^{iZ}$、$\|Z\|_\infty\le\pi$，令 $f(\theta)=t_K(e^{i\theta Z}\tau e^{-i\theta Z})$。若输入已满足支持方向驻定，则 $f'(0)=0$，从而

\[
f(1)-f(0)=\int_0^1(1-\theta)f''(\theta)\,d\theta.
\tag{S8}
\]

用 (S6) 的正谱模型，完整实际二阶导数是

\[
\begin{aligned}
f''(\theta)={}&-2\operatorname{Tr}B_\theta''\log B_\theta
 +2\operatorname{Tr}F_\theta''\log F_\theta\\
&+\frac2{\ln2}
 \bigl[g_{F_\theta}(F_\theta')-g_{B_\theta}(B_\theta')\bigr].
\end{aligned}
\tag{S9}
\]

主控已证明的 TP 改进常数为

\[
|f''(\theta)|\le\mathsf L\|Z\|_\infty^2,\qquad
\mathsf L=8\left[4\ell+
\frac{\beta^{-1}+\beta^{-3}}{\ln2}\right],\quad
\ell=\log(1/\beta).
\]

它仅给

\[
f(0)-f(1)\le\tfrac12\pi^2\mathsf L,
\tag{S10}
\]

随后最多用得分总范围把它截成 $O(n)$。指数曲率界没有推出所需的有效次线性余项。要由有限支持重编码闭合，需要证明对每个尚未支付的相关输入，**存在某个乘积终点**使 (S8) 的负累计成本至多 $r_n$，或以同一已定义改进 $V$ 支付。当前没有该定理。

这也说明为什么全方向驻定不是一个剩余的小技术问题：在真正的联合全局最大点，所有合法改进证书都为零，乘积终点的得分差本身就是必须控制的联合优势。把它称为“有限重编码最小能量”不会消去原难度。

## 4. 尝试 Jensen／Gibbs 压缩也停在同一处

本次还检查了把 (S6) 视为正乘积 Choi 算子的压缩，使用 $x\log x$ 的算子凸性。Hansen–Pedersen 的 Jensen 算子不等式（arXiv:math/0204049，https://arxiv.org/abs/math/0204049 ）确实给压缩熵的单边界，但对任意联合码只给一个非负的压缩缺陷。它不比较联合最优压缩和两个重新优化的局部压缩。

更明确地，对具有不可约输入置换协变性的实际 $K_n$，记 $\Omega=I_d/d$、$B_\Omega=K_n\Omega$、$E_\Omega=K_n^c\Omega$。协变性使 $K_n^*\log B_\Omega$ 和 $(K_n^c)^*\log E_\Omega$ 都为标量，故

\[
S(B_\tau)=S(B_\Omega)-D(B_\tau\Vert B_\Omega),\quad
S(E_\tau)=S(E_\Omega)-D(E_\tau\Vert E_\Omega).
\tag{S11}
\]

这里可以明确核查压缩与数据处理缺陷的关系，而不把二者未经定义地等同。令 $P=WW^\dagger$、$W:\mathbb C^D\to A_n$ 等距，并记

\[
\mathsf H=M^\dagger M,\quad
\mathsf H_P=(W^\dagger\otimes I_b)\mathsf H(W\otimes I_b),\quad
f(x)=x\log_2x,
\quad c=\frac1d\operatorname{Tr}f(\mathsf H),\quad
c_P=\frac1D\operatorname{Tr}f(\mathsf H_P).
\tag{S11a}
\]

$\operatorname{Tr}\mathsf H=d$、$\operatorname{Tr}\mathsf H_P=D$。互补分解说明 $E_\Omega$ 与 $\mathsf H/d$ 非零谱相同，$E_{\pi_P}$ 与 $\mathsf H_P/D$ 非零谱相同，故

\[
S(E_\Omega)=\log d-c,\qquad
S(E_{\pi_P})=\log D-c_P.
\tag{S11b}
\]

实际通道的置换协变性使 $\mathsf H$ 在输入表示与相应 Bob 表示的张量作用下不变。函数演算后取 Bob 偏迹，Schur 引理给 $\operatorname{Tr}_B f(\mathsf H)=cI_A$。定义具体的 unital CP 压缩 $\Phi_W(X)=(W^\dagger\otimes I_b)X(W\otimes I_b)$。其归一化迹 Jensen 缺陷为

\[
\frac1D\operatorname{Tr}\bigl[\Phi_W(f(\mathsf H))-f(\Phi_W(\mathsf H))\bigr]
=c-c_P\ge0.
\tag{S11c}
\]

非负性来自 $f$ 的算子凸性与 Jensen 不等式。另一方面，(S11) 与 (S11b) 给

\[
D_E=S(E_\Omega)-S(E_{\pi_P})
=\log d-\log D-c+c_P.
\]

因此只有在上述明确压缩和归一化约定下，才得到其与互补相对熵数据处理缺陷的精确等式

\[
J:=D_A-D_E=c-c_P,\qquad D_A=\log d-\log D.
\tag{S11d}
\]

于是精确得分式只是

\[
t(\pi_P)=t(\Omega)+3D_A-2(D_B+J).
\tag{S12}
\]

这恢复此前已有的协变相对熵恒等式，没有产生新上界。用“压缩缺陷非负”代替它的定量局部比较，会舍弃可能为 $\Theta(n)$ 的实际信息。普通相对熵恢复定理控制的是平均输入状态相对于 $\Omega$ 的恢复，不自动控制完整参考泄漏或构造外部局部量子码；没有在本次尝试中找到补足这一点的工具。

## 5. 对主控问题的直接回答

有限支持重编码在合法性、秩因子化与真实环境支持方面可以完全写清，(S1)--(S7) 已闭合这些问题；B 的无损谱处理和主控旋转增益也可兼容。但对**全部尚未支付、全方向驻定且可能近最优的支持**，当前没有证明外部局部支付。剩余项明确为 (S7) 的有符号完整熵差，或等价的 (S8)--(S9) 有限路径曲率。谱地板和 TP 只给有效有限常数，没有所需渐近尺度。

本次第二遍不应记成最终容量上界的进展。它排除了把维数因子化、支持对数或一阶驻定误当作最后桥梁，并给下一次真正的结构定理保留了同一实际加权对象。
