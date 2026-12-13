# 主控：真实自旋过程的受控连续结构

本节只把实际总自旋标签连续化。所有非交换重数通道仍保留，未证明它们可替换成 Gaussian bosonic 通道，也未给出最终有效联合增益尾。生成元速率由 B 的 shared-rest-spin 推导并由 D 独立核查；精确标签分布由 D 的集体 character 推导。

## V1. 实际有限链与精确矩

偶数 \(n\)，初始完整 singlet，真实噪声时间 \(s=-\ln(1-4p/3)\)。令 \(J_n(s)\) 为 Bob 输出的总 spin 标签。该分布与全部逻辑输入及其参考无关。其跳跃速率为
\[
r_+(j)=\frac{(n/2-j)(2j+3)}{2(2j+1)},\qquad
r_-(j)=\frac{(n/2+j+1)(2j-1)}{2(2j+1)}\ (j\ge1),
\tag{V1}
\]
其中 r_-(0)=0，r_+(0)=3n/4，r_+(n/2)=0。置
\[
Y_n=J_n(J_n+1)/n.
\]
正跳与负跳的 Y 增量分别为 2(j+1)/n 和 -2j/n。直接代入 V1（包括 j=0 单独验证）给
\[
\sum_{\pm}r_\pm\Delta_\pm=\frac32-2Y_n,
\quad
\sum_{\pm}r_\pm\Delta_\pm^2=2(1-3/n)Y_n+3/n.
\tag{V2}
\]
故
\[
\mathbb E Y_n(s)=\frac34(1-e^{-2s}),
\tag{V3}
\]
\[
\mathbb E Y_n(s)^2=
\left(\frac{15}{16}-\frac9{8n}\right)(1-e^{-2s})^2
+\frac3{4n}(1-e^{-4s}).
\tag{V4}
\]
证明 V4：对 f(y)=y^2，有限链生成元为
\(\mathscr L_nf=-4y^2+(5-6/n)y+3/n\)。代入 V3 解线性 ODE，初值为0。

## V2. 包括零边界的显式 generator 误差

对 f 三次连续可微，考察网格点 y=j(j+1)/n<=M，Taylor 的积分余项给
\[
\mathscr L_nf(y)
=\left(\frac32-2y\right)f'(y)
+\left[(1-3/n)y+\frac3{2n}\right]f''(y)+\mathcal R_n.
\]
因为 |Delta|<=2sqrt(M/n)+2/n，
\[
|\mathcal R_n|\le\frac{\|f'''\|}{6}
\left(2\sqrt{M/n}+2/n\right)(2M+3/n).
\]
因此对极限形式
\[
\mathscr L f(y)=\left(\frac32-2y\right)f'(y)+y f''(y),
\tag{V5}
\]
有可计算的局部一致误差
\[
\boxed{
|\mathscr L_nf-\mathscr L f|
\le\frac{3M+3/2}{n}\|f''\|
+\frac{(2\sqrt{M/n}+2/n)(2M+3/n)}6\|f'''\|.
}
\tag{V6}
\]
范数取在包含相关网格跃迁的区间上。V6 包括 j=0，不把径向坐标的奇异漂移错误地代入零边界。它是 generator 层面的定理，不单独宣称全路径或熵流已近似。

V5 正是三个独立 OU 坐标
\(dG_a=-G_a ds+2^{-1/2}dW_a\) 的平方半径 Y=sum_a G_a^2 的 generator；Ito 公式直接给漂移3/2-2Y与二次变差2Y。这是精确的极限算子识别。

## V3. 精确标签分布的随机游走表达

令 \(\lambda=e^{-s}\)、\(v=(1-\lambda^2)/4\)、\(m=n/2\)。取独立同分布变量
\[
\Pr(Z_i=1)=\Pr(Z_i=-1)=v,\qquad\Pr(Z_i=0)=1-2v,
\]
令 \(W=\sum_{i=1}^m Z_i\)、\(P_j=\Pr(W=j)\)。D 的全输入 character 证明给
\[
\boxed{\gamma_j(s)=(2j+1)(P_j-P_{j+1}),\quad 0\le j\le m.}
\tag{V7}
\]
具体证明见 D：singlet 上全部 computational amplitudes 的 \(J_z\) 为0，故集体 character 的实际期望为
\((\cos^2\theta+\lambda^2\sin^2\theta)^{n/2}\)；比较 SU(2) character 的 Fourier 系数可得 V7。不能将此公式解释成整个量子输出是经典随机游走。

## V4. 一个具有显式误差的真正 Gaussian/CV 近似

设 \(\phi:[0,\infty)\to\mathbb R\) 四次连续可微，\(\phi'(0)=\phi'''(0)=0\)，并令
\[
\psi(x)=\phi(|x|)+|x|\phi'(|x|).
\]
以下范数均为一致范数。要求 \(\|\phi'\|\)、\(\|\phi''\|\) 与 \(\|\psi'''\|\) 有限，例如满足上述零点条件的平滑紧支撑函数。\(\psi\) 在整个实轴上三次连续可微。

令 \(G_v\) 是三维独立中心 Gaussian 向量，每坐标方差 \(v\)。则对每个 \(n\)、\(s>0\)，
\[
\boxed{
\begin{aligned}
\left|\mathbb E\phi(J_n(s)/\sqrt n)-\mathbb E\phi(\|G_v\|)\right|
\le{}&\frac{\|\phi'\|+\sqrt v\|\phi''\|}{2\sqrt n}\\
&+\frac{v+4v^{3/2}/\sqrt\pi}{6\sqrt n}\|\psi'''\|.
\end{aligned}}
\tag{V8}
\]

证明分三步。

第一步：离散分部求和。取 \(h=1/\sqrt n\)，V7 与 \(P_j=P_{-j}\) 给
\[
\mathbb E\phi(Jh)=P_0\phi(0)+\sum_{j\ge1}P_j[(2j+1)\phi(jh)-(2j-1)\phi((j-1)h)].
\]
而
\[
\mathbb E\psi(Wh)=P_0\phi(0)+2\sum_{j\ge1}P_j[\phi(jh)+jh\phi'(jh)].
\]
Taylor 界
\(|\phi(x)-\phi(x-h)-h\phi'(x)|\le h^2||\phi''||/2\)
给两者差的绝对值至多
\[
h\sum_{j\ge1}P_j[\|\phi'\|+jh\|\phi''\|]
\le\frac h2[\|\phi'\|+\sqrt v\|\phi''\|],
\tag{V9}
\]
这里 \(\operatorname{Var}(Wh)=v\)，使用 Cauchy--Schwarz。

第二步：自包含 Lindeberg 替换。以独立 Gaussian \(G_i\sim\mathcal N(0,2v)\) 逐个替换 \(Z_i\)。两个变量均值0、方差 \(2v\)，在任意固定其余和的三阶 Taylor 展开中，0、1、2阶项完全抵消。故
\[
|E\psi(Wh)-E\psi(Z)|
\le\frac{\|\psi'''\|}{6n^{3/2}}\sum_{i=1}^{n/2}(E|Z_i|^3+E|G_i|^3),
\]
其中 \(Z\sim\mathcal N(0,v)\)。因为
\(\mathbb E|Z_i|^3=2v\)、\(\mathbb E|G_i|^3=8v^{3/2}/\sqrt\pi\)，右侧正是 V8 第二项。

第三步：Gaussian 分部积分。对 \(Z\sim\mathcal N(0,v)\)，
\[
E[|Z|\phi'(|Z|)]=E[(Z^2/v-1)\phi(|Z|)],
\]
故 \(\mathbb E\psi(Z)=\mathbb E[(Z^2/v)\phi(|Z|)]\)，恰为三维 Gaussian 半径的期望。边界项由 Gaussian 衰减和上述有界导数条件消失；也可先对紧支撑函数证明再截断。结合 V9 得 V8。

三维半径的密度为
\[
f_v(x)=\sqrt{2/\pi}\,x^2v^{-3/2}e^{-x^2/(2v)},\qquad x\ge0.
\tag{V10}
\]
这给出真实 singlet 输出 spin 标签的、全部输入一致的 O(n^-1/2) 平滑标量观测近似，非仅中心极限定理类比。

![真实自旋标签的离散概率除以网格宽度，与三维 Gaussian 半径密度的比较。图中仅作浮点可视化；全量词误差由 V8 的解析证明承担。不表示容量、最优码曲线或重数信道的 Gaussian 近似。](assets/actual_spin_cv.png){width=95%}

## V5. CV 方法仍需跨越的量子桥梁

V8 控制的是指定平滑标量测试 phi；它没有控制重数分支随 j 改变的量子核，也不保证条件熵作为 j 的函数具有一致导数界。实际增噪具有 B 的 CPTP transition instrument，信息差为“重数通道内部损失 + 合并旧历史损失”两项非负量。要推进 tight bound，需在完整量子参考下估计这些量或其与局部重新优化的组合。

若将来证明相应 operator-valued/conditional observable 对缩放标签具有所需的一致平滑性，V8 的技术可以成为带误差的连续转换；当前不能把这项未证明正则性藏进 Gaussian 最优性假设中。由此本轮 CV 化有了一个严格可用的底座，同时准确指出仍须保留的指数大非交换结构。
