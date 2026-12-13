# Round 12 B：实际四-spin 谱与有显式块长的局部重优化

**状态。** 本文件闭合两个有限/全块长子问题：实际 `K_{4,p}` 在完整 singlet 最大混态上的全参数输出谱；以及一个有完全显式参数、无需无限块长黑箱的合法局部编码基线。它们为 D 分支的方法间隙反例提供物理种子和外部局部比较码。它们不证明所有联合码的补偿命题 M，也不声称改进已知容量纪录。

所有对数均以 2 为底。`ln` 表示自然对数。所有环境均为真实 Stinespring 环境；计算 `S(E)=S(RB)` 时参考 `R` 完整保留。

## 1. 先查阅的文献与适用边界

| 一手来源 | 核查位置及本轮用途 | 不作的推论 |
|---|---|---|
| Bennett–DiVincenzo–Smolin–Wootters, *Mixed State Entanglement and Quantum Error Correction*, arXiv:quant-ph/9604024v2, https://arxiv.org/pdf/quant-ph/9604024 | hashing 与 Pauli/stabilizer 纠错的经典机制。本文件第 5 节重新证明所需有限长度界，而不引用未给常数的渐近编码定理 | 本轮保守基线不是新的编码纪录 |
| Calderbank–Rains–Shor–Sloane, *Quantum Error Correction via Codes over GF(4)*, arXiv:quant-ph/9608006, https://arxiv.org/abs/quant-ph/9608006 | Pauli 错误的有限辛空间及随机稳定子结构 | 不把非稳定子任意联合码规约成稳定子码 |
| Sahu–Li–Sala, *Entanglement cost hierarchies in quantum fragmented mixed states*, arXiv:2506.04637v1, https://arxiv.org/html/2506.04637v1 | Theorem 1, Eq. (10), Appendix A.3：强对称最大混态可由表示载体和重数因子分解分析 | 这一正常形不适用于任意子码 `P`；任意码的重数空间仍可有体积量级相关 |
| Zhu–Mao–Fang–Wang, *Geometric optimization for quantum communication*, arXiv:2509.15106v2, https://arxiv.org/html/2509.15106v2 | Section 4.5, Theorem 2, Eqs. (148)–(151)：其特定 unstabilized channel-divergence 的 amortization collapse | 该结论不是 `t=2 I_c-S` 的可加性，也没有消去容量正则化 |
| Gundersen et al., *Puncturing Quantum Stabilizer Codes*, arXiv:2410.17754, https://arxiv.org/abs/2410.17754 | 再核查 puncturing 所需稳定子结构与保留条件 | 切去一半物理位置并不免费保留任意码的得分、singlet 或参考 |

本轮的判断是：表示载体维数小、局部输入高度混合、甚至某个局部测试得分为负，都不能替代对外部局部码的重优化。下文给出一个可以完整核查的实际例子。

## 2. 模型、基与纯化

物理退极化信道为

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad \eta=1-\frac{4p}{3}.
\tag{B2.1}
\]

等价地，`N_p(X)=eta X+(1-eta) Tr(X) I/2`。取完整四-spin singlet 空间 `A_4` 的实正交基

\[
\begin{aligned}
|s_0\rangle&=(|0101\rangle-|0110\rangle-|1001\rangle+|1010\rangle)/2,\\
|s_1\rangle&=(2|0011\rangle+2|1100\rangle-|0101\rangle-|0110\rangle
             -|1001\rangle-|1010\rangle)/(2\sqrt3).
\end{aligned}
\tag{B2.2}
\]

令 `V|a>=|s_a>`，`C_p=K_{4,p}=N_p^{tensor4} Ad_V`，`Omega=I_2/2`。用完整二维参考纯化：

\[
|\Phi_V\rangle=(|0\rangle_R|s_0\rangle+|1\rangle_R|s_1\rangle)/\sqrt2,
\quad
\Gamma_{RB,p}=(\mathrm{id}_R\otimes\mathcal N_p^{\otimes4})(\Phi_V),
\quad \beta_{B,p}=C_p(\Omega).
\tag{B2.3}
\]

其得分为

\[
t_{C_p}(\Omega)=2[S(\beta_{B,p})-S(\Gamma_{RB,p})]-1.
\tag{B2.4}
\]

这里计算真实环境熵所用的仅是整体 `RBE` 纯性。未将环境替换成可读的错误标签。

## 3. 完整全参数谱及精确代数证明

### 3.1 谱公式

对整个 `0<=eta<=1`，Bob 的三个特征值及其重数为

\[
\begin{array}{c|c}
\text{特征值}&\text{重数}\\ \hline
\beta_0=(1+2\eta^2+5\eta^4)/16&2\\
\beta_1=(3+2\eta^2-5\eta^4)/48&9\\
\beta_2=(1-\eta^2)^2/16&5 .
\end{array}
\tag{B3.1}
\]

`Gamma_RB` 的五个特征值为

\[
\begin{array}{c|c}
\text{特征值}&\text{重数}\\ \hline
\gamma_I=(1+10\eta^2+8\eta^3+13\eta^4)/32&1\\
\gamma_X=(1-\eta)^2(5\eta^2+2\eta+1)/32&2\\
\gamma_Y=(1-\eta)^3(1+3\eta)/32&1\\
\gamma_9=(3+10\eta^2-13\eta^4)/96&9\\
\gamma_{19}=(1-\eta^2)^2/32&19 .
\end{array}
\tag{B3.2}
\]

这些数均非负，带重数之和为 1。例如

\[
3+2\eta^2-5\eta^4=(1-\eta^2)(3+5\eta^2),
\quad
3+10\eta^2-13\eta^4=(1-\eta^2)(3+13\eta^2).
\]

端点 `eta=1` 给 `beta={1/2,1/2}`、`Gamma` 纯态；`eta=0` 给 `beta=I_16/16`、`Gamma=I_32/32`，一致。

### 3.2 将所有矩阵计算转为有理数

设 `h_0=s_0`，`h_1=s_1/sqrt3`。这两个向量均为有理坐标。对矩阵单位定义

\[
M_{ab}(\eta)=\mathcal N_\eta^{\otimes4}(|h_a\rangle\langle h_b|),
\quad a,b\in\{0,1\}.
\tag{B3.3}
\]

每个矩阵元都是次数至多 4 的有理系数多项式，因为单点通道在 `eta` 上一次。式 (B2.3) 写成

\[
\beta(\eta)=\tfrac12[M_{00}(\eta)+3M_{11}(\eta)],
\quad
\Gamma(\eta)=\frac12
\begin{pmatrix}M_{00}&\sqrt3M_{01}\\ \sqrt3M_{10}&3M_{11}\end{pmatrix}.
\tag{B3.4}
\]

固定 `S=diag(I_16,sqrt3 I_16)`，做相似变换而非改变物理态：

\[
X(\eta)=S^{-1}\Gamma(\eta)S
=\frac12\begin{pmatrix}M_{00}&3M_{01}\\M_{10}&3M_{11}\end{pmatrix}.
\tag{B3.5}
\]

因此 `X(eta)` 为有理多项式矩阵，且与真实 `Gamma` 有完全相同的谱。`X` 本身一般不是 Hermitian，但这不影响相似变换、迹与谱的精确计算。

### 3.3 固定投影与次数界如何给全参数证明

在 `eta_0=1/2`，表 (B3.1) 中的三数及 (B3.2) 中的五数各自互异。对 `A_0=beta(eta_0)` 或 `X(eta_0)`，使用对应的候选特征值 `lambda_i` 定义有理矩阵

\[
E_i=\prod_{j\ne i}\frac{A_0-\lambda_j I}{\lambda_i-\lambda_j}.
\tag{B3.6}
\]

证书以有理运算直接验证

\[
E_i^2=E_i,\qquad E_iE_j=0\ (i\ne j),\qquad
\sum_iE_i=I,\qquad\operatorname{Tr}E_i=m_i,
\tag{B3.7}
\]

其中 `m_i` 是表中的重数。再对五个不同有理值

\[
\eta\in\{0,1/4,1/2,3/4,1\}
\tag{B3.8}
\]

逐一、逐矩阵元验证

\[
\beta(\eta)=\sum_{i=0}^2\beta_i(\eta)E_i^{(B)},
\qquad
X(\eta)=\sum_{i\in\{I,X,Y,9,19\}}\gamma_i(\eta)E_i^{(RB)}.
\tag{B3.9}
\]

等式两侧每个矩阵元的次数至多 4；五点相等意味着差多项式恒为零。故 (B3.9) 对全部 `eta` 精确成立，而不是网格猜测。式 (B3.7) 给直和本征空间和精确重数，完成谱证明。

`certify_k4_spectrum.py` 独立从 (B2.2) 和单点 replacement 公式重建矩阵，未使用浮点特征值；它验证了 6400 个有理矩阵元等式以及全部投影恒等式。

## 4. 连续噪声区间：局部最大混态得分为负，局部相干信息仍为正

由 (B3.1)–(B3.2) 直接定义

\[
i(p)=-\sum_{j=0}^2m_j\beta_j\log\beta_j
       +\sum_{a\in\{I,X,Y,9,19\}}m_a\gamma_a\log\gamma_a.
\tag{B4.1}
\]

这就是实际 `I_c(Omega,C_p)`。为了不把小数当成证明，所有有理概率的对数均用下列严格包络：对 `1<=x<=2` 令 `z=(x-1)/(x+1)`，则

\[
\ln x=2\sum_{j=0}^{M-1}\frac{z^{2j+1}}{2j+1}+R_M,
\qquad
0\le R_M\le\frac{2z^{2M+1}}{(2M+1)(1-z^2)}.
\tag{B4.2}
\]

对任意正有理数先乘以 2 的整数次幂使其位于 `[1,2)`，再用同一公式包住 `ln2` 并相除。`M=48` 已足以给出

\[
\begin{aligned}
i(11/100)&\in[0.42447007577522881110,\ 0.42447007577522881111],\\
i(3/25)&\in[0.36827157445526884107,\ 0.36827157445526884108].
\end{aligned}
\tag{B4.3}
\]

这些小数只是有理包络的向外舍入显示；比较 `i(11/100)<7/16` 和 `i(3/25)>1/3` 用的是舍入前的精确分数。

现在将端点提升为整个区间的定理。若 `0<=p_1<=p_2<3/4`，令

\[
\eta_r=\eta(p_2)/\eta(p_1)\in[0,1],\qquad
\mathcal N_{p_2}=\mathcal N_r\circ\mathcal N_{p_1}.
\tag{B4.4}
\]

相干信息在 Bob 后处理下不增加，所以固定输入 `Omega` 的 `i(p)` 随 `p` 非增。于是

\[
\boxed{
\forall p\in[11/100,3/25],\qquad
\frac13<i(p)<\frac7{16},\quad
-\frac13<t_{C_p}(\Omega)<-\frac18.
}
\tag{B4.5}
\]

这是具有开区间宽度的严格连续参数结论。这里的端点选取是为给方法审查一个明确物理窗口；它们不承担最终 converse 的判据作用，更未固定 `p=1/5`。

## 5. 不依赖渐近编码黑箱的显式局部重优化

### 5.1 实际合法的单块 Pauli–erasure 接收器

本节使用 Round 10 已证的完整四-spin 投影接收器：Bob 测量 `P_0=VV^dagger`；成功时用 `V^dagger`，失败时输出 erasure 旗标。全部结果保留，得到 CPTP 通道

\[
\mathcal E_\eta(H)=\sum_{a\in\{I,X,Y,Z\}}a_a\sigma_aH\sigma_a
\oplus(1-a)\operatorname{Tr}(H)|e\rangle\langle e|,
\tag{B5.1}
\]

其中

\[
a_I=\gamma_I,\quad a_X=a_Z=\gamma_X,\quad a_Y=\gamma_Y,
\quad a=\sum_a a_a=(1+2\eta^2+5\eta^4)/8.
\tag{B5.2}
\]

这些系数与 (B3.2) 的成功子块一致，但接收器本身是此前已证的通道恒等式，本文件不把最大混态谱提升成对任意输入的通道恒等式。

固定 `p_0=3/25`。对任何 `p<=p_0`，Bob 可先对真实物理输出补加噪声到 `p_0`，再使用这个固定接收器，因此始终只需研究 `E_{eta(p_0)}`。

接收 erasure 时额外输出一个最大混合 qubit，同时保留成功/erasure 旗标 `F`。该后处理将 (B5.1) 精确表示为有已知旗标的 Pauli 随机信道：

\[
\Pr(F=0,E=a)=a_a,\qquad
\Pr(F=1,E=a)=(1-a)/4.
\tag{B5.3}
\]

这里 `F` 是 Bob 实际可以读取的接收旗标，不是真实环境的完整错误标签。令 `w_a=a_a/a`。条件 Pauli 错误熵为

\[
h:=H(E|F)=aH(w)+2(1-a),\qquad
c:=1-h=a[1-H(w)]-(1-a).
\tag{B5.4}
\]

同一严格有理熵包络给

\[
c\in[0.13659852123986402411,\ 0.13659852123986402412],
\qquad c>1/8.
\tag{B5.5}
\]

此外全部条件概率 `Pr(E=a|F=f)` 至少 `2^{-16}`，由 (B5.2) 在 `eta=21/25` 处直接作有理数比较即可认证。因此随机变量

\[
Z=-\log\Pr(E|F)
\tag{B5.6}
\]

满足 `0<=Z<=16`，`E Z=h<7/8`。

### 5.2 条件典型集与显式稳定子碰撞界

使用 `g` 个独立四-spin 块，令 `K=floor(g/16)`。选择随机 `[[g,K]]` 稳定子码，其稳定子辛子空间 `S` 的维数为 `g-K`，随机分布在全部此维的完全各向同性子空间上。对任意非零 Pauli 标签 `v`，辛群传递性给

\[
\Pr_S[v\in S^\perp]
=\frac{2^{g+K}-1}{2^{2g}-1}
\le2^{-(g-K)+1}.
\tag{B5.7}
\]

这是准确的有限空间计数；无需假设不同错误碰撞独立。`v in S` 的退化碰撞实际无害，将其也计入只使界更保守。

对每个 Bob 已知的旗标向量 `f^g`，定义

\[
T(f^g)=\left\{e^g:-\log\Pr(e^g|f^g)\le g(h+1/32)\right\}.
\tag{B5.8}
\]

每个集合中元素的条件概率至少 `2^{-g(h+1/32)}`，故

\[
|T(f^g)|\le2^{g(h+1/32)}.
\tag{B5.9}
\]

Bob 对每个旗标向量、每个 syndrome，从这个集合选择一个代表错误并作 Pauli 修正。对一个真实典型错误，若没有任何其他典型错误与它相差 `S^perp` 中的向量，则解码成功。由 union bound 和 (B5.7)，在码的随机性上平均的碰撞概率至多

\[
2^{g(h+1/32)}2^{-(g-K)+1}
\le2^{1-g[c-1/16-1/32]}
\le2^{1-g/32}.
\tag{B5.10}
\]

另由 (B5.6) 的独立有界随机变量及 Hoeffding，

\[
\Pr[(E^g,F^g)\text{ 非典型}]
\le\exp\left[-\frac{2g(1/32)^2}{16^2}\right]
=e^{-g/131072}.
\tag{B5.11}
\]

因此至少存在一个确定的稳定子码及合法接收器，其逻辑非恒等 Pauli 概率不超过

\[
\boxed{\varepsilon_g=e^{-g/131072}+2^{1-g/32}.}
\tag{B5.12}
\]

当右侧超过 1 时可截断为 1；下文只使用其远小于 1 的范围。这一随机存在性是有限维的，原则上可穷举稳定子和 syndrome 代表得到对应编码。

为使穷举构造完全避开实数熵的等号判定，也可把 (B5.8) 的阈值直接改为 `29g/32`。此时典型集成员关系等价于有理数比较

\[
[\Pr(e^g|f^g)]^{32}\ge2^{-29g}.
\tag{B5.12a}
\]

因为 `h<7/8`，非典型事件仍离均值至少 `g/32`，(B5.11) 不变；集合大小至多 `2^{29g/32}`，与 `K<=g/16` 合并仍给 (B5.10) 的同一末端界。故编码、旗标相关 syndrome 表和实际失败率原则上均可作有限精确枚举，无需决定某个不可表达实数熵的边界等号。

### 5.3 从逻辑错误界到真实得分

Pauli 噪声、稳定子 syndrome 测量与 Pauli 修正合成后，逻辑信道仍是 Pauli 随机信道。对最大混合逻辑输入，其 Bob 输出精确为 `I_{2^K}/2^K`。其完整 `RB` 态是 Bell 对角态，非理想 Bell 权重之和最多 `varepsilon_g`。当 `varepsilon_g<=1/2` 时，

\[
S(RB)\le h_2(\varepsilon_g)+\varepsilon_g\log(4^K-1)
\le h_2(\varepsilon_g)+2\varepsilon_g K.
\tag{B5.13}
\]

因此经接收器后的平坦码得分至少

\[
K-2h_2(\varepsilon_g)-4\varepsilon_g K.
\tag{B5.14}
\]

真实物理通道在 Bob 后处理之前的相干信息更大，输入熵不变，所以 (B5.14) 同样是实际 `K_{4g,p}` 得分的下界。

外层稳定子编码输入位于 `(A_4)^{tensor g}`，自然嵌入完整 `A_{4g}`。未增加额外物理 qubit，未要求双向通信，也未把预共享纠缠作为免费资源。

### 5.4 同一全局 `k_n` 下的合法 exact-KL 码

设 `n=4g`，使用项目的

\[
k_n=\left\lfloor\frac{\sqrt n}{8\lceil\log(6n)\rceil}\right\rfloor,
\quad B_{n,k}=\sum_{w=0}^{\min(2k,n)}3^w\binom nw,
\quad g_0(s)=s^2h_2(s^{-2}),\quad g_0(1)=0.
\tag{B5.15}
\]

这里将原先写作 `g(s)` 的损失函数改记为 `g_0(s)`，避免与四-spin 块数 `g` 混淆。Round 10 已证的得分保持 scalar-compression/expurgation 定理给某个物理 exact-`k_n` 平坦子码 `Q_n`，使

\[
t_{K_{n,p_0}}(\pi_{Q_n})
\ge\left\lfloor\frac g{16}\right\rfloor
-2h_2(\varepsilon_g)-4\varepsilon_g\left\lfloor\frac g{16}\right\rfloor
-g_0(B_{n,k_n}).
\tag{B5.16}
\]

这个子码在固定 `p_0` 选择一次。所有 KL 等式只涉及物理误差算子，与 `p` 无关；物理退极化后处理关系又给同一 `Q_n` 对每个 `p<=p_0` 保持此下界。

为给完全显式的起点，注意

\[
\begin{aligned}
\log B_{n,k_n}
&\le\log(2k_n+1)+2k_n\log(3n)\\
&\le\log(n+1)+\sqrt n/4,\\
g_0(B_{n,k_n})
&\le2\log B_{n,k_n}+\log e
\le\sqrt n/2+2\log(n+1)+2.
\end{aligned}
\tag{B5.17}
\]

`n=4g` 且 `g>=256` 时 `log(4g+1)<=sqrt g`，故右侧不超过 `4 sqrt g`。对全部 `g>=2^{26}`，

\[
\varepsilon_g<2^{-10},\qquad
g_0(B_{4g,k_{4g}})\le4\sqrt g\le g/2048.
\tag{B5.18}
\]

前者由 `e^{-512}<2^{-512}` 及第二项更小得到；后者使用 `sqrt g>=8192`。于是 (B5.16) 下界至少

\[
\frac g{16}-1-2-\frac g{4096}-\frac g{2048}
\ge\frac g{32}=\frac n{128}.
\tag{B5.19}
\]

最终得到

\[
\boxed{
\begin{gathered}
n=4g,\quad g\ge2^{26}:\quad
\exists\text{ 一个合法 exact-}k_n\text{ 平坦局部码 }Q_n\subset A_n,\\
\forall p\in[0,3/25],\qquad t_{K_{n,p}}(\pi_{Q_n})\ge n/128.
\end{gathered}}
\tag{B5.20}
\]

这里起点刻意保守。它的用途是证明外部局部重优化可以支付一个明确的线性得分，而不是优化容量下界。

## 6. 对 M 的精确作用与尚未解决的部分

1. **确实解决了一个输入类。** 对任何合法联合平坦码 `P subset A_n tensor A_n`，只要 `log rank P<=n/64`，都有

   \[
   t_{K_{n,p}^{\otimes2}}(\pi_P)
   =\log\operatorname{rank}P-2I(R:E)
   \le n/64\le2t_{K_{n,p}}(\pi_{Q_n}).
   \tag{B6.1}
   \]

   因而在 (B5.20) 的长度及参数范围，对这些码主命题 M 以余项 `r=0` 闭合。不要求 `P` 有产品向量、低互信息或容易读取的输入标签。

2. **为真正的方法间隙提供了可校准物理窗口。** 式 (B4.5) 中，重复最大混合 seed 的局部得分为负，而外部块编码 `Q_n` 的得分为正并且是线性的。若 D 构造的联合码每个归一化子投影局部边缘都接近 seed 最大混态，边缘模板可能只输出 0；但这不代表真实 `b_n` 小，式 (B5.20) 恰好给出严格相反的证书。D 的随机子空间、全分解性质须由 D 独立证明，本文件不预先假定。

3. **表示结构仍有明确缺口。** 表示载体的多项式维数只控制该载体上的熵；任意子码在指数大重数空间的相关不因此消失。Sahu–Li–Sala 的强对称最大混态公式可用于识别可控子类，但不能替代 all-code 正规形。

4. **M 仍开放。** 上述显式局部码只覆盖一个保守线性秩窗口；更高秩联合码的真实泄漏与局部最优值之间仍缺统一有效补偿。把当前得分基线从 `n/128` 优化到已知较好 rate 能扩大窗口，但若无法匹配 converse，不会自动得到 tight bound。

## 7. 复核及文件

- `python3 -S research_round12/local_codes/certify_k4_spectrum.py`：纯标准库精确有理计算，PASS。输出 `k4_spectrum_certificate.json`。
- `ROOT_OPERATOR_AUDIT.md`：B 对主控 full compressed algebra / weighted injectivity / complete-reference Pinsker 推导的独立逐式审查，PASS。
- 五点验证只用于次数不超过 4 的**精确矩阵多项式恒等式**；连续噪声区间只使用严格端点包络和物理后处理关系。二者均与依靠单个噪声点猜测全参数命题不同。

内部证书复核不等于外部同行评审，也不证明未覆盖的主命题 M。
