# 用解析滤波器构造辅助容量的指数常数

2026-12-13，独立研究推导，待复核。论证只给对称侧信道辅助容量 \(Q_{\rm ss}\) 的下界。所有积分和中间熵用自然对数。

## 1　目标与局部信号

沿用 \(p=1/4-\epsilon,\ d=\sqrt\epsilon,\ w=1-p,\ q=p/3,\ \eta=1-4p/3\)。记
\[
 b_+=\pi^2\sqrt{31/1792}=1.29811028132\ldots .
\]
下面给出
\[
 \limsup_{\epsilon\downarrow0}\sqrt\epsilon\ln\frac{1}{Q_{\rm ss}(N_{1/4-\epsilon})}\le b_+ . \tag{11}
\]
所用二比特中点例及扩大参考空间的基本策略来自 [Mergen 项目的 12 月 12 日研究日志](https://www.gokhanmergen.com/agentic-information-theory/problems/quantum-capacity-depolarizing.html)。上一轮用有限有理逼近给出指数阶。这里使用条带边界反演、余弦频谱和行列式计算确定常数。

一个参考 qubit 连同一个物理 qubit 上取
\[
 \omega=(I+Z\otimes Z/2)/4,\qquad D=|00\rangle\langle11|+|11\rangle\langle00|.
\]
对 \(M=B,E\)，令 \(W=M(\omega)\)、\(D_M=M(D)\)，参考恒等省略。在 W 的谱基下设
\[
 f_s^M=\sum_{ab}\frac{|(D_M)_{ab}|^2}{(1-s)w_a+s w_b},\qquad F_p(s)=f_s^B-f_s^E .
\]
写 \(x=2s-1,\ u=\ln(s/(1-s))\)。有
\[
 F_p(s)=\frac{56}{3}\epsilon-\frac{31}{24}x^2+
 O(\epsilon^2+\epsilon x^2+x^4)
 =\frac{56}{3}d^2-\frac{31}{96}u^2+O(d^4+d^2u^2+u^4). \tag{12}
\]

为复核，Bob 给 \(8\eta^2/(1+\eta/2)\)。取环境二维平面中 \(v_\pm=(\sqrt w,\pm\sqrt q)\)，另取两个长度 \(\sqrt{2q}\) 彼此正交且垂直于该平面的向量 \(z_0,z_1\)。在等距像中计算基 b 对应 \(|b\rangle v_{(-1)^b}+|1-b\rangle z_b\)。它确实给 Bob 的退极化作用。Eve 的两参考块分别含平面矩阵 \((3v_\pm v_\pm^\dagger+v_\mp v_\mp^\dagger)/8\)，垂直方向的本征值为 \(6q/8,2q/8\)，二者次序互换。非对角块是 \(v_+ z_1^\dagger+z_0 v_-^\dagger\)。因此
\[
 f_s^E=64q\left[\frac{w\,R_x+q\,L_x-4(1+x)wq}{L_xR_x-4(1+x)^2wq}
 +(x\mapsto-x)\right],
\]
其中 \(L_x=4w(1+x)+6q(1-x)\)，\(R_x=4q(1+x)+6q(1-x)\)。
在端点两侧的中点值都为 \(8/3\)，对 \(\epsilon\) 的导数依次为 \(28/3,-28/3\)，环境的 \(x^2\) 系数为 \(31/24\)。所有分母在小邻域内对整个 \(s\in[0,1]\) 一致离零。故两端 \(f_s^M\) 都一致有界。

## 2　一个带宽为 \(\Omega\) 的构造

先在 \([-1,1]\) 上取 \(\varphi(\xi)=\cos(\pi\xi/2)\)，外部取零，令 h 是它的酉逆 Fourier 变换。它是实偶整函数，满足
\[
 \int h^2=1,\quad \int y^2 h(y)^2dy=\int|\varphi'|^2=\pi^2/4,\qquad
 |h(z)|\le C e^{|\Im z|}.
\]
这里 \(\varphi\) 两端为零，弱导数没有端点原子。取 \(g_*(u)=e^{-u^2}h(\Omega u)\)，高斯因子只用于控制两侧远尾。令 \(\Omega=L_1/d\)，其中
\[
 L_1>\frac{\pi}{2}\sqrt{\frac{31}{1792}}.
\]
令 \(s(u)=e^u/(1+e^u)\)，则
\[
 \int_0^1 g_*(u)^2ds\sim\frac{1}{4\Omega},\qquad
 \frac{\int_0^1 g_*(u)^2 F_p(s)\,ds}{\int_0^1 g_*(u)^2\,ds}
 =d^2\left(\frac{56}{3}-\frac{31}{96}\frac{\pi^2}{4 L_1^2}+o(1)\right)>0 .\tag{13}
\]
第二式用 \(y=\Omega u\) 和支配收敛。由偶性及一致光滑性有 \(|F_p(s(u))|\le C(d^2+u^2)\) 全局成立，所以只须二阶矩可积，无需假设 h 有有限四阶矩。

### 从连续函数到有限个谱点

在割平面 \(\mathbb C\setminus(-\infty,0]\) 上取 \(G(z)=g_*(\log z)\)，对数取主支。由 Cauchy 公式沿负轴两侧闭合，得到
\[
 G(z)=\int_0^\infty\frac{c(a)}{a+z}\,da,\qquad
 c(a)=-\pi^{-1}\Im g_*(\ln a+\mathrm i\pi).
\]
任一固定 \(\Omega\) 下，内外圆弧均因 \(e^{-(\ln|z|)^2}\) 衰减而消失。条带上界给
\[
 |c(e^v)|\le C e^{\pi\Omega-v^2},\qquad
 g_*(u)=\int_{\mathbb R} c(e^v)\frac{dv}{1+e^{u-v}}.
\]
对所有实 u 一致地，可将上式换成有限和
\[
 g(u)=\sum_{k=1}^m\frac{c_k}{a_k+e^u},\quad
 \|g-g_*\|_\infty\le e^{-\Omega},\quad
 \sum |c_k|\le e^{\pi\Omega+O(\sqrt\Omega)},\quad
 |\ln a_k|=O(\sqrt\Omega),\quad m=O(\Omega^{3/2}).\tag{14}
\]
具体取 \(|v|\le T=4\sqrt\Omega\)，丢掉部分的误差至多 \(Ce^{\pi\Omega-T^2}\)。把区间分成长度不超过 1 的小段，将每段上 \(c(e^v)dv\) 的正负两部分视为有限正测度，各用至多 \(k_0+2\) 点的矩匹配，保留次数 \(0,\dots,k_0\)，其中 \(k_0=\lceil 10\Omega\rceil\)。这由紧区间矩曲线凸包和 Carathéodory 定理即得。函数 \((1+e^{u-v})^{-1}\) 在每段中心半径 1 的复圆内模至多 1，因 \(\cos(\Im v)>0\)。实段上 Taylor 截断误差至多 \(2^{-k_0}\)。总误差至多 \(2C e^{\pi\Omega}2^{-k_0}\) 加上丢尾，在大 \(\Omega\) 时小于所需界。把每个带符号的点质量乘 \(a_k=e^{v_k}\) 即为 \(c_k\)。(13) 对 g 保持原渐近式。

## 3　只付一次振幅平方的代价

令辅助寄存器的正交标号为 \(i,j,1,\ldots,m\)。\(e_{ab}\) 表示矩阵单位。记
\[
 T_0=e_{ii}+e_{jj}+\sum a_k e_{kk},\quad Z_0=\operatorname{Tr}T_0,\quad
 V=\sum c_k(e_{ik}+e_{ki}),\quad X=\sum(e_{jk}+e_{kj}).
\]
经典 U 等概率取正负，输入为
\[
 \rho_\pm=\frac1{Z_0}\left[T_0\otimes\omega+\theta V\otimes D
                      \ \pm\tau X\otimes\omega\right],\qquad
 \theta=e^{-\pi\Omega-\Omega^{3/4}},\quad \tau=e^{-\Omega^{3/4}} .
\]
参考 F 是辅助寄存器及 \(\omega\) 的参考 qubit。两项扰动在 \(T_0\otimes\omega\) 归一化后的算子范数之和 \(\gamma\le e^{-\Omega^{3/4}+O(\sqrt\Omega+\ln\Omega)}\)，由 (14)、\(\omega\ge I/8\) 和三角不等式可见。因此输入正定且迹一。相同的相对序界在两端输出也成立。

记 \(\chi_M=I(U:MF)\)。以下严格保留全部高阶项，避免绝对值余量大于信号。对未归一化输出 \(P_\pm=Z_0 M(\rho_\pm),P_0=(P_++P_-)/2\)，有
\[
 Z_0\chi_M=\int_0^\infty\big[\ln\det(P_0+yI)
 -\tfrac12\ln\det(P_++yI)-\tfrac12\ln\det(P_-+yI)\big]dy .
\]
逐个本征值积分，上端的发散项由维数、迹相同消去。两种符号由翻转 j 的相位联系，行列式相同。消去所有 k 块，设 \(A=W+yI,\ A_k=a_kW+yI\)，剩余的两个对角块和非对角块为
\[
 L=A-\theta^2\sum c_k^2 D_M A_k^{-1}D_M,\qquad
 R=A-\tau^2\sum W A_k^{-1} W,\qquad
 \mp\theta\tau C_y=\mp\theta\tau D_M\sum c_k A_k^{-1}W .
\]
对均值，第二对角块为 A，非对角块为零。故积分分成
\[
 \ln\det A-\ln\det R
 \quad+\quad
 -\ln\det(I-\theta^2\tau^2 R^{-1/2} C_y^\dagger L^{-1} C_y R^{-1/2}).
\]
第一项在积分后与 M 无关。确实按 W 的各本征值 \(w_b\) 换元 \(y=w_b t\)，各项都是同一个标量积分乘 \(w_b\)，而 \(\sum w_b=1\)。

第二项非负。对每个 y，用 A 和各 \(A_k\) 同时归一化原矩阵，非对角扰动的范数至多 \(\gamma\)。Schur 补因此给 \((1-\gamma^2)A\le L,R\le A\)，且 \(\theta\tau\|A^{-1/2} C_y A^{-1/2}\|\le\gamma^2\)。由迹的正性和 \(-\ln(1-z)=z(1+O(z))\)，第二项一致等于
\[
 \theta^2\tau^2(1+O(\gamma^2))\operatorname{Tr}A^{-1}C_y^\dagger A^{-1} C_y .
\]
关键是这个误差相对于含 g 的二次项。交叉矩阵完全保留相消后的 \(\sum c_k A_k^{-1}W\)，其第 b 个本征值为 \(g(\ln(y/w_b))\)。于是
\[
 \int_0^\infty\operatorname{Tr}A^{-1} C_y^\dagger A^{-1} C_y\,dy
 =\sum_{ab}\int_0^\infty\frac{|(D_M)_{ab}|^2 g(\ln(y/w_b))^2}{(w_a+y)(w_b+y)}\,dy
 =\int_0^1 g(u)^2 f_s^M ds .
\]
末式逐列用 \(t=y/w_b,\ s=t/(1+t)\)。因此
\[
 \chi_B-\chi_E=\frac{\theta^2\tau^2}{Z_0}
 \left[\int_0^1g(u)^2 F_p(s)\,ds+
 O(\gamma^2)\int_0^1g(u)^2(f_s^B+f_s^E)\,ds\right].
\]
由 (13)、(14)，方括号大于 \(c_{L_1}d^2/\Omega\)。归一化 \(\ln Z_0=o(\Omega)\)。两侧除 \(2\ln 2\) 再用 [对称侧信道变分式](https://arxiv.org/abs/quant-ph/0607039) 得
\[
 Q_{\rm ss}\ge \exp[-2\pi\Omega-o(\Omega)] .
\]
让 \(L_1\) 从上方趋于 \((\pi/2)\sqrt{31/1792}\) 即为 (11)。此处每个噪声点都只用有限维参考。

## 4　与上界差多少

以 \(b_-=\pi^2\sqrt{27/1568}\) 表示上界稿对衰减常数给出的下限，则
\[
 1.29511578995\ldots=b_-\le
 \liminf_{d\downarrow0}d\ln(1/Q_{\rm ss})
 \le\limsup_{d\downarrow0}d\ln(1/Q_{\rm ss})\le b_+=1.29811028132\ldots,
 \quad b_+^2/b_-^2=217/216 .
\]
没有由此断定极限存在。相对间距 \(0.231214\ldots\%\) 指指数常数，不是对容量函数值的相对误差。上界的试探观测量只用了环境四维矩阵空间的部分方向，下界固定了一个二比特信号。两处都可能改进。把整个辅助寄存器迹掉，\(\rho_+\) 与 \(\rho_-\) 的物理边缘相同，故该做法仍需辅助资源。

