# 第35轮：直接研究可降级扩展上界的成果、障碍与路线判断

日期：2026-10-26。固定任意 `0<p<1/4`；所有对数默认以 2 为底，`ln` 为自然对数。

**本轮没有证明最终 tight `m/n`，也没有证明 `U_deg(K_n)-c_n=o(n)`。** 本轮得到的最重要结果，是实际完整 singlet 的有效私有信息与对称辅助容量转移。它揭示：把可降级扩展上界做得渐近趋紧，隐含着原来没有充分显露的容量相等要求。本轮还构造了严格合法的集体扩展，并证明其中一条看似有希望的 canonical 压缩路线被一个更简单的完整环境构造支配，可以停止沿这条支线继续付出计算。

全文区分：项目已有工具、本轮接出的定理、条件性推论、尚未解决的问题。没有把模型间的类比、有限维 SDP 的存在、或数值现象当作渐近证明；没有开展低阶优化扫描。

## 1. 问题与符号

物理退极化信道采用 Pauli 错误概率参数：
\[
\mathcal N_p(\rho)=(1-p)\rho+\frac p3\sum_{a=x,y,z}\sigma_a\rho\sigma_a,
\qquad \lambda_p=1-\frac{4p}{3}.
\tag{R1}
\]
对偶数 `n`，完整 singlet 输入空间及其维数为
\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\quad
d_n=\frac1{n/2+1}\binom n{n/2},\quad \pi_n=I_{A_n}/d_n.
\]
`V_n` 是完整空间的嵌入；保留全部重数。实际信道与完整互补环境为
\[
K_n=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n},\qquad
\mathcal E_n=K_n^c.
\]
记实际归一化 Choi 纯态为 `Omega_RBE`，`J_n=Omega_RB`，其中 `J_R=pi_n`。

| 符号 | 定义及作用 |
|---|---|
| `I_c(K,rho)` | `S(Krho)-S(K^c rho)`，相干信息 |
| `c_n` | `max_rho I_c(K_n,rho)`，单块最优值 |
| `a_n` | `max_rho [2 I_c(K_n,rho)-S(rho)]`，原操作率的项目目标量 |
| `U_deg(K_n)` | 所有有限维可降级输出扩展容量的下确界 |
| `P^(1)(K)` | `sup_{ensemble}[I(X:B)-I(X:E)]`，允许混态输入的单块私有信息 |
| `P(K)` | 无辅助私有容量，单块私有信息的正则化 |
| `Q_ss(K)` | 允许对称量子边信道时的量子容量，仅用于检测上界方法 |
| `alpha_n` | `c_n-I_c(K_n,pi_n)`，真实输入优化优势 |

原任务仍是此前固定的单向操作任务。私有通信与对称辅助不是给原任务增加的免费资源；它们在这里用于检验上界族能否趋紧。

沿用项目已有操作归约及长度转换：
\[
R_*=Q(\mathcal N_p)=\lim_n\frac{a_n}{n}
=\lim_n\frac{c_n}{n},
\]
\[
R_*-\frac{a_{kn}}{kn}
\le\frac{U_n-I_c(K_n,\omega_n)}n
+E_F(n)+\frac{15}{\sqrt k}+\frac1{kn},
\tag{R2}
\]
只要 `U_n>=Q(K_n)`。这里已知
\[
E_F(n)=\frac{32(1+\sqrt2)}{\sqrt n}
+\frac{9[\log_2(n+1)+1]}n.
\]
本轮不重新声称证明最初 noisy-EPR 到该容量任务的全部操作等价。当前目标是构造同一族合法对象，使 `(U_n-I_c(K_n,omega_n))/n` 有效趋零。

## 2. 精确可行域：仍然保留两份相容见证

项目已有的精确变换是
\[
U_{\rm deg}(K_n)
=\inf_{\Lambda:\Lambda\mathcal E_n\ \mathrm{anti}}
S(R|G)_{(\mathrm{id}\otimes\Lambda)\Omega_{RE}}.
\tag{R3}
\]
这里要求复合残余信道反降级，不要求浴处理 `Lambda` 自身反降级。辅助输出维数有限但不预设统一上限。

等价地，取两个正半定态
\[
\chi_{RBG},\qquad\Theta_{RGG'},\quad G'\simeq G,
\]
满足
\[
\chi_{RB}=J_n,\quad
\chi_{RG}=\Theta_{RG}=\tau,\quad
F_{GG'}\Theta F_{GG'}=\Theta.
\tag{R4}
\]
则优化 `S(R|G)_tau`。实际 `Omega` 纯化 `J_n`，所以任意 `chi` 均由实际浴上的 CPTP 处理产生；忠实 Choi 参考将等式提升到全部输入。`Theta` 的对称扩张恰好刻画残余信道的自相容性，也就是反降级性。

这些对应是已知兼容性理论与项目已有规约。其意义是没有丢掉真实加权算子关系。**没有要求同一个四方态同时延拓这两份见证，也没有把两份输出扩张加强成任意多份扩张。** 后两种做法会改变优化问题。

同一个合法扩展和输入上的既有价格恒等式为
\[
U_J-I_c(K_n,\omega)
=h_J(\omega)+\mathfrak t_J(\omega),
\quad h_J,\mathfrak t_J\ge0.
\tag{R5}
\]
在 `pi_n` 上 `mathfrak t_J(pi_n)=0`，故
\[
h_J(\pi_n)=U_J-I_c(K_n,\pi_n).
\tag{R6}
\]
本轮将证明这个 Choi 价格一般必须是线性的；不能再把它单独次线性化当作合法目标。

## 3. 主定理一：私有信息以显式次线性代价转入完整 singlet

对偶数 `N>=256`，定义
\[
J=\left\lceil\sqrt{3N\ln(N+1)}\right\rceil,\qquad n=N-2J,
\]
\[
B_N=6\log_2(n+1)+1+\log_2(n/2+1)
+2\log_2(2J+1)+\frac{N}{(N+1)^5},\qquad D_N=4J+B_N.
\tag{R7}
\]
本轮证明
\[
\boxed{
0\le P^{(1)}(\mathcal N_p^{\otimes N})-P^{(1)}(K_N)
\le D_N=O(\sqrt{N\ln N}).
}
\tag{R8}
\]
因此
\[
\boxed{
\lim_{N\to\infty,\;N\text{ even}}\frac{P^{(1)}(K_N)}N
=\lim_{N\to\infty,\;N\text{ even}}\frac{P(K_N)}N
=P(\mathcal N_p).
}
\tag{R9}
\]

证明的六个关键操作如下，完整逐式推导收入本文附录 A。

1. **先停止部分实际噪声位置。** 对同一个混态系综，链式法则给出
   \[
   V_N-V_n=I(X:B_{\rm tail}|B^n)-I(X:E_{\rm tail}|E^n)
   \le2(N-n)=4J.
   \]
2. **直接选择低自旋尾的同一份输入。** 乘积 Pauli 平均把系综均值变成 `I/2^n`，而每个固定 Pauli 都保持实际私有信息。因此存在确定性旋转，使输入高自旋概率不超过均匀输入的高自旋概率。先求和再用二项尾界：
   \[
   q(j>J)\le(n+1)e^{-2(J+1)^2/n}\le(N+1)^{-5}.
   \]
3. **精确有限集体 twirl。** 集体旋转的算子空间维数不超过 `(n+1)^3`，Caratheodory 给出精确有限 twirl，标签熵至多 `6 log(n+1)+1`。丢弃标签的私有信息损失至多一份标签熵。
4. **选择一个低自旋剖面。** twirl 后输入为 `directsum_j q(j|x) pi_Vj tensor xi_xj`；数学分支标签的比较代价至多 `log(n/2+1)`。高自旋部分只支付 `n q(j>J)`。
5. **加入实际有噪声的自旋完成 singlet。** 用 `2j` 个新物理 qubit 在一个 `2j+1` 维载体上完成 singlet。Bob 丢弃新输出可恢复旧边缘；实际环境新增信息最多
   \[
   I(X:E_{\rm new}|E_{\rm old})\le I(X:T|E_{\rm old})
   \le2\log_2(2j+1).
   \]
6. **用纯 singlet 对填齐长度。** 填充与私有标签独立，不改变双方 Holevo 信息。

关键在于完成代价依赖载体的输入支持维数，不依赖完整实际浴的指数维数。没有免费提供输入载体纯化，也没有把数学分支标签免费发给接收方。

式 (R8) 给出的是**完整物理块与完整 singlet 块之间的有效误差**；它没有给出私有容量本身正则化的有效收敛速度。

## 4. 主定理二：任意量子对称辅助也能转移

定义 `Q_ss` 时，对所有有限对称辅助 `A:S->F` 取上确界，其互补输出 `G` 与 `F` 对称。已知对称辅助容量可由单块相干信息表示，且具有加性。

同样的实际输入转换，在保留任意量子辅助的情况下给出
\[
\boxed{
0\le NQ_{ss}(\mathcal N_p)-Q_{ss}(K_N)
\le 2J+B_N^{ss},
}
\tag{R10}
\]
其中可取
\[
B_N^{ss}=6\log_2(n+1)+1+\log_2(n/2+1)
+\log_2(2J+1)+\frac{3N}{(N+1)^5}.
\]
因此 `Q_ss(K_N)/N -> Q_ss(N_p)`，并且这一步的误差有显式模数。

这里不能用“辅助维数不大”来证明。真正的控制是：对每一个条件自旋剖面，辅助的两侧仍有 `S(F)=S(G)`，故
\[
I_c(\mathcal N_p^{\otimes n}\otimes\mathcal A,\rho)
\le S(F)+n-[S(G)-2n]=3n.
\tag{R11}
\]
这个高自旋支付界与辅助维数无关。两次混合均用精确恒等式
\[
I_c(\textstyle\sum_xp_x\rho_x)
=\sum_xp_x I_c(\rho_x)+\chi_B-\chi_E
\]
控制，损失各不超过相应经典标签熵。

载体完成时，纯化所选的 `xi_(M S)` 为 `R`，另有纯 singlet `V_j T`。旧输入的全参考是 `RT`，新输入的参考是 `R`；`R` 与 `T` 初始独立。令 `Y` 包含旧物理浴及辅助的环境，则
\[
\begin{aligned}
f_{\rm new}-f_{\rm old}
&=-\log_2 r+I(T:Y)
+I(R:YT)-I(R:YE_T)\\
&\ge-\log_2 r,\qquad r=2j+1,
\end{aligned}
\tag{R12}
\]
最后一步是 `T->E_T` 的条件数据处理。取任意有限辅助的上确界仍保持同一个误差界。长度从 `n` 变到 `N` 的额外损失至多 `2J`，因为 `Q_ss` 加性且 `Q_ss(N_p)<=1`。

详证见归档 `agents/obstruction.md` 第9节和独立审查 `agents/audit.md`。容量公式与加性属于 Smith–Smolin–Winter 的已有结果；本轮接出的是实际完整 singlet 的维数一致转移。

## 5. 对当前主目标的必要条件：这个上界族隐含更强的问题

任意可降级输出扩展 `M` 都满足
\[
P(K_N)\le P(M)=Q(M),\qquad
Q_{ss}(K_N)\le Q_{ss}(M)=Q(M).
\]
对全部扩展取下确界，再用 (R9)–(R10) 与项目已有 `c_N/N->Q(N_p)`，得到
\[
\boxed{
\liminf_{N\to\infty,\;N\text{ even}}
\frac{U_{\rm deg}(K_N)-c_N}{N}
\ge\max\{P(\mathcal N_p),Q_{ss}(\mathcal N_p)\}
-Q(\mathcal N_p).
}
\tag{R13}
\]
所以即使只在一个无界偶数子序列上闭合原定的扩展目标，也必须推出
\[
\boxed{
P(\mathcal N_p)=Q_{ss}(\mathcal N_p)=Q(\mathcal N_p).
}
\tag{R14}
\]

这是本轮最重要的路线判断。我们没有证明这两个辅助优势严格为正，因此**没有否定全部可降级扩展路线**。反过来，它们相等也不能自动提供趋紧的扩展构造。

式 (R14) 是**特定证明路线**的必要条件。原 tight `m/n` 并不要求私有容量等于量子容量；一个只约束量子传输的趋紧 converse 可以避开这个额外要求。

### 5.1 近似可行性通常也不能绕过这一要求

此前的 robust 证书令实际浴边缘与一个对称扩张边缘相距 `delta`，设
\[
\gamma=\min\{2,2\sqrt\delta\},\quad
\beta_b(\gamma)=\gamma\log_2 b
+(1+\gamma/2)h_2\!\left(\frac{\gamma/2}{1+\gamma/2}\right),\quad b=2^N.
\]
它给出 `Q(K_N)<=S(R|G)_(tau')+2 beta_b(gamma)`。本轮独立核查表明同样有
\[
Q_{ss}(K_N)\le S(R|G)_{\tau'}+2\beta_b(\gamma),\qquad
P(K_N)\le S(R|G)_{\tau'}+4\beta_b(\gamma).
\tag{R15}
\]
对称辅助版本的理由是：替换物理 Bob 信道时 `RF` 边缘不变，相干信息的变化是两个以物理 `B` 为被计熵系统的条件熵之差，分别用 Winter 连续性界；没有辅助维数价格。

因此在通常设想的 `delta_N->0` 且归一化总松弛趋零的用法中，(R14) 仍是必要条件。不能仅把“精确修复”换成“残差很小”就宣布避开了方法间隙。这里没有声称任意非零固定残差的最优 robust 证书都受同一个零误差结论约束。

## 6. 实际 Choi 参考信息确实必须损失线性量

令
\[
H_4(p)=h_2(p)+p\log_2 3,\qquad
s_n=\log_2(2^n/d_n)=O(\log n).
\]
本轮保留并明确证明
\[
|I_c(K_n,\pi_n)-n[1-H_4(p)]|\le s_n.
\tag{R16}
\]
证明：将 singlet 输入 `zeta=V pi V^dagger` 与物理均匀输入 `nu=I/2^n` 比较，`D(zeta||nu)=s_n`。Bob 的输出均匀熵亏损和完整 Pauli 浴相对 `diag(w)` 的熵亏损，各自处于 `[0,s_n]`；两者相减即得 (R16)。浴对角 `w_P` 与输入无关，这是实际权重的关键。

### 6.1 显式的开秩负相干信息见证

对任意具有 `K>=a R_b` 的信道、任意两个正交纯输入 `u,v`，若其未归一化 Choi `C_K>=beta I`、`beta=a/b`，则环境 `E(v)` 进入 `E(u)` 核的概率至少 `a`。具体地，写 Gram 的输入分块 `C_uu,C_uv,C_vv`，有
\[
\alpha=\operatorname{Tr}(C_{vv}-C_{vu}C_{uu}^{-1}C_{uv})\ge b\beta=a.
\tag{R17}
\]
这是正定 Gram 的 Schur 补，不是抽象环境替换。

对 `rho_epsilon=(1-epsilon)u+epsilon v`，纯输入两侧熵相等，故
\[
I_c(K,\rho_\epsilon)=\chi_B-\chi_E,
\]
\[
\chi_B\le\epsilon\log_2(1/\beta),\quad
\chi_E\ge h_2(\epsilon\alpha)-\epsilon h_2(\alpha)
\ge\epsilon\alpha[\log_2(1/\epsilon)-\log_2 e].
\tag{R18}
\]
取 `C=log(1/beta)`、`epsilon=2^{-[(C+1)/a+2]}` 即得 `I_c<=-epsilon`。

在实际 `K_4` 中，可取
\[
q=4p/3,\quad a=q^4,\quad C=\log_2(16/a),\quad
\delta_4(p)=2^{-[(C+1)/a+2]}>0.
\]
张量嵌入完整 singlet 并取 `S_n` 不可约轨道，平均输入恰为 `pi_n`；私有信息恒等式
\[
I(X:B)-I(X:E)=I_c(K,\bar\rho)-\sum_xp_x I_c(K,\rho_x)
\]
给出
\[
\boxed{
h_J(\pi_n)\ge\lfloor n/4\rfloor\delta_4(p)
}
\tag{R19}
\]
对每一个实际精确可行的扩展成立。

更强的渐近常数来自单个物理 qubit。令
\[
C_1=\log_2(2/q),\qquad
\epsilon_1(p)=2^{-[(C_1+1)/q+2]}>0.
\]
同样的证明给出 `P^(1)(N_p)>=1-H_4(p)+epsilon_1(p)`。结合私有信息转移 (R8)，
\[
\boxed{
h_J(\pi_N)\ge N\epsilon_1(p)-D_N-s_N.
}
\tag{R20}
\]

这些常数很小；它们的用途是排除错误的次线性目标，不是提供有竞争力的数值端点。开秩机制及物理单块私有优势已有文献基础；本轮的贡献是显式常数与实际 singlet 上的有效转移，不能声称发现了新的正则化 `P>Q` 分离。

对真正目标，必须保留
\[
U_{\rm deg}(K_N)-c_N
\ge N\epsilon_1(p)-D_N-s_N-\alpha_N.
\tag{R21}
\]
`alpha_N` 可以线性增长，抵消这份价格。其大小仍未知。于是本轮证明的是“Choi 信息保留存在必须支付的线性税”，并没有证明最终净缺口线性。

## 7. 一个严格合法的集体构造，以及随后的停止规则

令 `K` 为当前实际块信道，`E=K^c`。先找一个**共同通道**
\[
L_0=\mathcal D\circ K=\Lambda_0\circ E,
\tag{R22}
\]
其中两个处理均为 CPTP，输出为 `G_0`。对任意实际浴压缩 `T=Lambda_T E`，将输出放在带正交标签的公共空间
`G=G_T directsum G_0`。从实际 `chi_T` 对 Bob 施加 `D`，得到一个 `T,L_0` 的联合 Choi 态；将两输出交换并平均，得到对称 `Theta`。其边缘是
\[
L_{1/2}=\tfrac12(T\oplus L_0),
\tag{R23}
\]
而它又由实际浴的带标签随机处理产生。因此它是精确反降级残余，(R4) 的两份见证都严格可行；不需要数值残差或正定下界修补。

正交标签使条件熵恰好等于平均值：
\[
U_{1/2}=\tfrac12[S(R|G_T)_{\tau_T}+U_0],
\quad U_0=S(R|G_0)_{\tau_0}.
\tag{R24}
\]
这一步的相反标签对称化是已知对称辅助构造的工具；本轮把它落实到同一个实际 Choi 约束。

**关键的支配定理：固定同一个 `L_0`，在全部这种半混合中，应保留完整实际环境 `T=E`。** 因为 `T=Lambda_T E` 是其输出后处理，
\[
S(R|G_T)\ge S(R|E)=I_c(K,\pi),
\]
所以
\[
\boxed{
U_{\rm full}=\tfrac12[I_c(K,\pi)+U_0]
\le U_{1/2}.
}
\tag{R25}
\]
更直接地，全部处理后的半混合都是 `E directsum L_0` 的输出后处理；结论对全部参考成立。

### 7.1 为什么停止 canonical 半混合支线

对 canonical 纯化 `|sqrt(J_RB)>_(RBR'B')`，将 `R'` 留为残余，定义
\[
U_{\rm can}=S(R|R')
=S_{\rm ref}(R:B)_J-\log_2d,
\]
\[
M_{\rm can}=U_{\rm can}-I_c(K,\pi)
=S_{\rm ref}(R:B)_J-I(R:B)_J
=I(R:B'|R')\ge0.
\tag{R26}
\]
单独的 canonical 残余是否反降级，在实际任意块长上未证明。半混合可以修复其可行性，但相对 (R25) 必须额外支付 `M_can/2`；如果把标签擦除，还要再支付非负的 `I(R:label|G)`。

因此**在这个半混合机制内，继续精算 reflected entropy 不会打败完整环境构造**。本轮主动停止将这条支线当作上界改进主线。直接证明 canonical 残余反降级，仍是不同问题。若通过一条共享直线模拟声称保留比例大于一半，则必须检查它是否只是为同一个共同通道重新命名；只改变比例本身不能避开此支配关系，真正的改进须来自更好的共同通道或不同构造。

实际可取旧的物理 clone 边缘为共同通道：
\[
L_0=\mathcal N_{f(p)}^{\otimes n}\circ\operatorname{Ad}_{V_n},\quad
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.
\]
因 `lambda_(f)<=lambda_p`，它可由 Bob 的实际输出退化获得；实际浴的精确等距分裂也给出同一边缘。这时
\[
\frac{U_{\rm full}}n
=\frac{H_4(f(p))-H_4(p)}2+O(\log n/n).
\tag{R27}
\]
这是回到旧的响应窗口领先阶 converse；**不是本轮新的操作率数值突破**。

## 8. 为什么仅靠小 Choi 残差的精确修复不能闭合

本轮构造了一个全维数只有 qubit、实际 Choi 忠实的普适反例。它不是实际 `K_n` 的反例，但排除了所尝试的普适修复引理。

令
\[
J_\varepsilon=(1-\varepsilon)\Phi_{RB}+\varepsilon I_4/4,
\quad\chi=J_\varepsilon\otimes\pi_G,
\]
实际边缘为 `tau=pi_R tensor pi_G`。取经典且可对称扩张的目标
\[
\tau'_\delta=(I+\delta Z_RZ_G)/4,
\quad\|\tau'_\delta-\tau\|_1=\delta.
\]
若保留同一个实际 `RB=J_epsilon`，并希望通过与 `pi_R tensor gamma_G` 混合完成精确修复，其目标 `RG` 相关为 `delta/(1+eta)`。但
\[
A=X_RX_B,\qquad C=Z_RZ_G,\quad A^2=C^2=I,\quad AC=-CA.
\]
任意三方态必须满足 `expect(A)^2+expect(C)^2<=1`，从而
\[
(1-\varepsilon)^2+\frac{\delta^2}{(1+\eta)^2}\le1,
\quad
\boxed{\eta\ge\frac\delta{\sqrt{2\varepsilon-\varepsilon^2}}-1.}
\tag{R28}
\]
取 `epsilon=delta^4`，即使 `delta->0` 也有 `eta->infinity`。`gamma` 的选择不能改变该结论。它已经允许利用原 `chi` 的正性余量，故不是仅仅否定某个粗糙的最小特征值估计。

这不反驳值函数的适当归一化连续性：本例的条件熵价格本来就很接近。一般维数一致的精确 `U_deg` 值连续性仍开放。后续精确修复必须利用实际候选的加权缺陷方向，不能仅从迹范数误差趋零推出。

### 8.1 正面的加权修复对象：canonical 反卷积负性

反例之后并非只剩原始最小特征值界。本轮还得到如下精确结构。对忠实的归一化实际 `J_RB`，定义
\[
\mathcal Q_J(H)=d\operatorname{Tr}_B[\sqrt J(H\otimes I_B)\sqrt J].
\]
它是 TP、unital、Hilbert–Schmidt 自伴的 CP 映射，并且
\[
\langle H,\mathcal Q_J(H)\rangle
=d\|J^{1/4}(H\otimes I_B)J^{1/4}\|_2^2>0\quad(H\ne0),
\tag{R28a}
\]
故线性可逆；其逆不必保持正性。给定一个 `tau'_RG`，`tau'_R=pi`，置
\[
\rho'=(\mathcal Q_J^{-1}\otimes\mathrm{id}_G)(\tau'),\qquad
Y=d(\sqrt J\otimes I_G)(\rho'\otimes I_B)(\sqrt J\otimes I_G).
\]
直接取偏迹可得 `Y_RB=J`、`Y_RG=tau'`。唯一剩余问题是正性，而且忠实合同变换给出精确等价
\[
Y+\eta J\otimes\gamma\succeq0
\quad\Longleftrightarrow\quad
\rho'+\eta\pi\otimes\gamma\succeq0.
\tag{R28b}
\]
优化替换态的价格等于一个显式负性 SDP：
\[
\begin{aligned}
\eta_{\rm can}^{\rm opt}(\tau')
&=\min_{W\succeq0}\{\operatorname{Tr}W:
\rho'+\pi\otimes W\succeq0\}\\
&=\max_{Z\succeq0}\{-\operatorname{Tr}(\rho'Z):
\operatorname{Tr}_R Z\preceq d I_G\}.
\end{aligned}
\tag{R28c}
\]
对偶由单约束 Lagrangian 得到；足够大的 `W` 严格可行。这里没有显式的 `lambda_min(J)` 乘法因子，但困难没有消失：它转为实际 `Q_J^{-1}` 对给定缺陷方向产生多大负性。本轮没有证明这个负性在所需块长上趋零。该量是一个保留全部实际权重、可继续研究的修复对象，不能仅凭名字与“反卷积”类比宣布可控。

## 9. 真实 Pauli 关系的一个可量化机制：需要隐藏多少分支信息

本轮还严格处理了一个允许集体结构的候选族。设实际 Pauli 标签 `P` 的分布为 `w`。选择分支 `X`，满足 `sum_x q_x v_x(P)=w_P`；每个 `v_x` 的支持位于任意集体 commuting Pauli subgroup 的一个陪集内。此时各分支是可降级的退相位型信道；正交旗标给出实际完整 `chi,Theta`。

对任意最大 commuting 陪集 `a+S`，稳定子态与最大输出范数的乘法性给出
\[
w(a+S)\le(1-2p/3)^n.
\]
于是
\[
I(P:X)=\sum_xq_xD(v_x\Vert w)
\ge-n\log_2(1-2p/3).
\tag{R29}
\]
该族的实际 singlet 条件熵满足
\[
U_X\ge n f_{\rm com}(p)-s_n,
\quad f_{\rm com}=1-H_4(p)-\log_2(1-2p/3).
\tag{R30}
\]
`s_n=O(log n)` 来自实际输入相对物理均匀输入的两个输出相对熵，而不是去掉重数。

进一步允许非正交纯旗标 `|f_x>`，保留完整浴等距结构。记旗标系统为 `F`；在实际概率态 `P-X-F` 上，物理均匀输入的熵精确为
\[
I_c(M_\Gamma,I/2^n)=n-H(P)+I(P:F).
\tag{R31}
\]
证明：`M_Gamma(pi)=pi_B tensor rho_F`；互补态按真实 `P` 分块，其条件非零谱是 `rho_(F|P)`。相减即得。转入完整 singlet 后只改变至多 `s_n`。

由于
\[
I(P:X)-I(P:F)=I(P:X|F)\le H(X|F),
\tag{R32}
\]
要消除 (R30) 的价格，必须让接收方无法辨认的分支信息 `H(X|F)` 足够大。这是同一份真实加权误差记录的比较关系，不是分别估计几个互不关联的量。

若旗标 Gram `Gamma` 有一个正半定分解，每个分解向量只支持至多 `r` 个分支标签，则相干信息论的纯态分解与相对熵凸性给出
`H(X|F)<=log_2 r`。因此该更大的相干旗标族仍满足
\[
U_\Gamma\ge n f_{\rm com}(p)-s_n-\log_2r,
\tag{R33}
\]
前提是其实际残余确实反降级，才能作为 `U_deg` 证书。

令 `zeta=log_2(3 sqrt(3)/5)>0`。由 `f_com(1/4)=zeta`、其在该端点附近的单调性和旧的 no-cloning 界 `Q(N_p)<=1-4p`，在
\[
1/4-\zeta/8\le p<1/4
\]
有 `f_com(p)-Q(N_p)>=zeta/2`。故 `log r=o(n)` 的这个候选族仍然有线性间隙。

这属于历史上已知较大方法族障碍的一次更具体机制说明，不能扩大成“全部可降级扩展都有间隙”。它告诉我们：局部 commuting 分支，即使允许有限幅度的分支相干，也不足以解决困难区域；应研究完整非 commuting 误差关系及其全局可广播性。

## 10. 表示论带来的精确计算对象及边界

本轮把 canonical 实际态嵌入物理参考后，明确保留了同时置换的不变代数。`J,sqrt(J)` 及其 reflected 残余分别落在固定局部维数的 Schur 代数中。对任意 `S_n` 不变态 `X`，局部维数 `q` 固定，
\[
X=\bigoplus_{\nu\vdash n,\;\ell(\nu)\le q}a_\nu\otimes I_{f^\nu},
\quad p_\nu=f^\nu\operatorname{Tr}a_\nu,
\]
\[
S(X)=H(p)+\sum_\nu p_\nu[S(\widehat a_\nu)+\log_2 f^\nu].
\tag{R34}
\]
取
\[
L_q(n)=(q-1)\log_2(n+1)+\frac{q(q-1)}2\log_2(n+q),
\]
hook 公式与 multinomial type 界给出一致估计
\[
\left|S(X)-n\sum_\nu p_\nu H(\nu/n)\right|\le L_q(n).
\tag{R35}
\]
因此 canonical 值可转成一个实际 Young 图形状分布的平均熵加 `O(log n/n)`。每个矩阵块是多项式大小，但 `f^nu` 是指数重数，不能从熵里删除。这个结构不是辅助 Hilbert 空间维数多项式的假设。

它提供后续研究真实全局谱约束的对象；并没有证明形状分布的渐近规律。由于第7节的支配定理，继续计算 canonical 半混合的该分布不再是当前最优先的上界改进方向。一般反射熵不满足局部数据处理，不能用未证明的投影单调性直接把物理乘积结果搬过来。

## 11. 本轮究竟闭合了什么，没闭合什么

| 问题 | 本轮状态 |
|---|---|
| 物理私有信息到完整 singlet 的转移 | 已证，等块长有效误差 `O(sqrt(n ln n))` |
| 任意维数量子对称辅助的转移 | 已证，同阶显式边界成本 |
| 全部可降级扩展趋紧的必要条件 | 已证：要求 `P=Q_ss=Q` |
| Choi 输入的参考信息损失 | 已证必须线性，给出显式正系数 |
| 一类集体扩展的精确可行性 | 已构造两份正态见证，无残差 |
| canonical 半混合是否值得继续优化 | 已证被完整环境半混合支配，可停止该支线 |
| 只由小迹范数推出小精确修复价格 | 普适版本被反例否定 |
| 集体 commuting 分支与有限相干旗标 | 已给真实权重的信息价格及方法族障碍 |
| 实际 `P(N_p)>Q(N_p)` 或 `Q_ss(N_p)>Q(N_p)` | 未证明 |
| `U_deg(K_n)-c_n=o(n)` 及有效误差 | 未证明 |
| 原任务 tight `m/n` / 原 `G_n` 的有效尾界 | 未证明；没有新数值端点 |

“新定理”在这里表示本轮已完成的项目内证明，不表示已完成数学文献优先权核查。特别是开秩、私有单块优势、旗标对称化与 Schur–Weyl 工具都有明确先行工作。

## 12. 下一步应由本轮结果决定的分叉

若继续直接研究 `U_deg`，应将共同容量要求纳入主问题，而不是把所有困难归咎于残差修复。值得集中的是：实际加权环境是否允许一个全局共同通道/反降级压缩，其价格能与**同一实际输入**的 `alpha_n` 匹配；这种匹配为何同时消除私有与对称辅助优势？如果不能解释后者，不能预先许诺 `U_deg` 一定趋紧。

另一条可并行保留的主线，是直接寻找只针对量子相干传输的全局 converse，继续使用原来的净联合收益、真实检验损失和带记忆 reduction，但不把它限制成一个同时上界私有容量的证书。它必须给出实际可累计不等式，仍不能从目标需要某种尾界就猜一个幂律。

本轮的停止规则具体而明确：不再为已被支配的 canonical 半混合精算谱；不再对普适迹范数修复进行常数优化；不再扩展 commuting 分支的低阶枚举。计算资源应投向真正改变全局可实现性或净输入优势比较的定理。

## 13. 文献核查与来源

本轮跨量子兼容性、算子系统扩张、私有容量、对称辅助、信息 bottleneck、反射熵、Schur 分解与最大输出范数开展原始文献核查。没有声称穷尽全部 arXiv。下列为核心引用；各 agent 文件记录更细的定理编号、假设与不适用点。

1. Smith–Smolin, [Additive extensions of a quantum channel](https://arxiv.org/abs/0712.2471)，Theorem 3：可降级扩展也上界私有容量。
2. Smith–Smolin–Winter, [The quantum capacity with symmetric side channels](https://arxiv.org/abs/quant-ph/0607039)，容量公式、加性、可降级信道上的相等及交换旗标工具。
3. Devetak, [The private classical capacity and quantum capacity of a quantum channel](https://arxiv.org/abs/quant-ph/0304127)，私有容量正则化。
4. Heinosaari–Miyadera, [Incompatibility of quantum channels](https://arxiv.org/abs/1608.01794)，互补后处理与兼容性。
5. Haapasalo–Kraft–Miklin–Uola, [Quantum marginal problem and incompatibility](https://arxiv.org/abs/1909.02941)，固定忠实边缘的字典与 consistent robustness。
6. Hsieh–Lostaglio–Acín, [Quantum Channel Marginal Problem](https://arxiv.org/abs/2102.10926)，边缘约束与对偶见证。
7. Girard–Plavala–Sikora, [Jordan products of quantum channels and their compatibility](https://arxiv.org/abs/2009.03279)，Jordan 正性是相容性的充分工具，不能只由线性边缘推出正性。
8. Leung–Watrous, [On the complementary quantum capacity of the depolarizing channel](https://quantum-journal.org/papers/q-2017-09-19-28/)，近纯输入的环境开秩机制。
9. Singh–Datta, [Detecting positive quantum capacities of quantum channels](https://www.nature.com/articles/s41534-022-00550-2)，一般核质量/秩判据。
10. Watanabe, [Private and Quantum Capacities of More Capable and Less Noisy Quantum Channels](https://arxiv.org/abs/1110.5746)，私有与量子单块/正则化关系，不能反用充分条件。
11. Wu–Ma–Fullwood, [On small perturbations of coherent information](https://arxiv.org/abs/2507.16920)，§V 的单块私有优势；它不证明正则化 `P>Q`。
12. Leditzky–Leung–Smith, [Quantum and private capacities of low-noise channels](https://arxiv.org/abs/1705.04335)，低噪声领先阶接近不等于固定正噪声下完全相等。
13. King, [The capacity of the quantum depolarizing channel](https://arxiv.org/abs/quant-ph/0204172)，Theorem 3 的最大输出范数乘法性。
14. Hayden–Lemm–Sorce, [Reflected entropy is not a correlation measure](https://arxiv.org/abs/2302.10208)，禁止直接使用一般局部单调性。
15. Winter, [Tight uniform continuity bounds for quantum entropies](https://arxiv.org/abs/1507.07775)，连续性代价的被计熵维数。
16. Heinosaari 等，[Extending quantum operations](https://arxiv.org/abs/1205.0641)，CP 扩张不能自动满足所需 TP 条件；本轮未使用这一非法替换。

审查也发现 *Approximate Degradable Quantum Channels* 的原 Theorem 11 存在2026年更正。这里的 (R15) 由最终物理 Bob 上的条件熵连续性独立推导，不调用该原错误证明；更正来源及范围保存在审查文件。

## 附录 A：私有转移主定理的逐式完整证明

以下附录自动并入主控独立证明文件 `root/private_transfer.md` 的正文，以便本 Markdown 单独阅读时不依赖 ZIP 中的其他文件。


<!-- ROUND35_PRIVATE_APPENDIX_START -->

### A1. 对象与结论

固定 `0<p<1/4`，令 `N=N_p` 为单 qubit 退极化信道；为避免信道名与长度混淆，下文记物理信道为 `mathcal N`，总长度为偶数 `N`。令
\[
A_N=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes N}),\qquad
K_N=\mathcal N^{\otimes N}\circ\operatorname{Ad}_{V_N}.
\]
对任意信道 `T` 定义其单块私有信息
\[
P^{(1)}(T)=\sup_{\{p_x,\rho_x\}}
\{I(X:B)-I(X:E)\},
\]
其中 `E` 是完整互补输出，输入允许混态；有限字母的上确界即可。`P(T)=lim_m P^{(1)}(T^{\otimes m})/m` 为无辅助私有容量。所有熵以 bit 为单位。

对偶数 `N>=256`，置
\[
J=\left\lceil\sqrt{3N\ln(N+1)}\right\rceil,\qquad
n=N-2J,
\]
\[
B_N=6\log_2(n+1)+1+\log_2(n/2+1)
+2\log_2(2J+1)+\frac{N}{(N+1)^5},
\qquad D_N=4J+B_N.
\]
此时 `n` 为正偶数。我们证明
\[
\boxed{
P^{(1)}(\mathcal N^{\otimes N})-D_N
\le P^{(1)}(K_N)
\le P(K_N)\le NP(\mathcal N).
}
\tag{P1}
\]
其中
\[
D_N=O(\sqrt{N\ln N}),\qquad D_N/N\longrightarrow0
\tag{P2}
\]
具有上述显式模数。于是
\[
\boxed{
\lim_{N\to\infty,\;N\text{ even}}
\frac{P^{(1)}(K_N)}N
=\lim_{N\to\infty,\;N\text{ even}}\frac{P(K_N)}N
=P(\mathcal N).
}
\tag{P3}
\]
这不是对 `P(N_p)` 的数值计算，也不证明 `P(N_p)=Q(N_p)`。

### A2. 等块长停止公式

任取 `N` 个物理输入上的经典混态系综，并只保留前 `n` 个输入的约化系综。因为物理噪声是乘积信道，保留端的 `B^n,E^n` 边缘恰好等于这份约化系综的实际输出。链式法则给出
\[
\begin{aligned}
&[I(X:B^N)-I(X:E^N)]-[I(X:B^n)-I(X:E^n)]\\
&=I(X:B_{n+1}^N\mid B^n)-I(X:E_{n+1}^N\mid E^n)
\le2(N-n).
\end{aligned}
\tag{P4}
\]
这里使用 `I(A:C|B)<=2 log dim C` 和条件互信息非负。取上确界，
\[
P^{(1)}(\mathcal N^{\otimes n})
\ge P^{(1)}(\mathcal N^{\otimes N})-4J.
\tag{P5}
\]
无需知道私有容量正则化的收敛速度。

### A3. 同一系综的直接自旋尾控制

固定任意 `n` 输入系综，均值为 `bar rho`。对 `n` 个位置的 Pauli 独立平均，
\[
4^{-n}\sum_{g\in\{I,X,Y,Z\}^{\otimes n}}g\bar\rho g^\dagger
=I/2^n.
\tag{P6}
\]
每个固定的乘积 Pauli 变换，在 Bob 与完整实际环境上均由输出酉实现，因此保持该系综的私有信息。设 `Pi_{>J}` 是总自旋 `j>J` 的投影。由平均原理存在同一个固定 `g`，使
\[
\operatorname{Tr}(\Pi_{>J}g\bar\rho g^\dagger)
\le t_{n,J}:=2^{-n}\operatorname{Tr}\Pi_{>J}.
\tag{P7}
\]
这不是把随机 Pauli 标签泄露给任何一方；我们选定一个合法确定性变换。

对偶数 `n`，均匀物理输入的自旋分布为
\[
q_j=\frac{(2j+1)m_j}{2^n},\qquad
m_j=\binom n{n/2-j}-\binom n{n/2-j-1},\qquad 0\le j\le n/2.
\]
故对整数 `J`，若 `J<n/2`，
\[
\begin{aligned}
t_{n,J}
&\le(n+1)2^{-n}\sum_{j>J}\binom n{n/2-j}\\
&=(n+1)\Pr\{\operatorname{Bin}(n,1/2)\le n/2-J-1\}\\
&\le(n+1)\exp[-2(J+1)^2/n].
\end{aligned}
\tag{P8}
\]
最后一步是二项分布的标准 Hoeffding 界；若 `J>=n/2` 则左侧为零。按本节的 `J,n`，
\[
t_{n,J}\le(N+1)^{-5},\qquad nt_{n,J}\le N/(N+1)^5.
\tag{P9}
\]
因此平方根乘对数的长度成本来自明确的自旋尾概率，不是猜测尾界形式。

### A4. 精确有限 SU(2) twirl 的信息价格

`n` 个 qubit 的表示分解为
\[
(\mathbb C^2)^{\otimes n}=\bigoplus_{j=0}^{n/2}V_j\otimes M_{n,j},
\quad\dim V_j=2j+1.
\]
集体旋转的线性算子空间
`span{U^{tensor n}:U in SU(2)}` 维数为
\[
L_n=\sum_j(2j+1)^2\le(n+1)^3.
\]
相应酉信道的 Choi 向量在 `L_n` 维空间内；其 Choi 密度矩阵在实维不超过 `L_n^2` 的 Hermitian 空间内。Caratheodory 定理给出一个与输入系综无关的精确 Haar twirl 分解
\[
\mathcal T_n=\sum_{s=1}^{M}r_s\operatorname{Ad}_{U_s^{\otimes n}},
\quad M\le L_n^2+1,
\quad H(S)\le6\log_2(n+1)+1.
\tag{P10}
\]
保守的 `+1` 足够，不必优化基数。对独立标签 `S`，有标签时每个条件系综均是原系综在实际输出端的酉变换。因此
\[
\chi_B^{\rm twirl}=\chi_B-I(X:S\mid B),\qquad
\chi_E^{\rm twirl}=\chi_E-I(X:S\mid E),
\]
\[
P^{\rm twirl}=P-I(X:S\mid B)+I(X:S\mid E)
\ge P-H(S).
\tag{P11}
\]
`S` 是经典系统，所以 `I(X:S|B)<=H(S)`。总自旋投影与集体旋转对易，故 (P7) 的尾控制在 twirl 后保持。

### A5. 自旋剖面选择：不向环境添加输入纯化

twirl 后，每个输入为
\[
\rho_x^{\rm twirl}
=\bigoplus_j q(j|x)\,\pi_{V_j}\otimes\xi_{xj}.
\tag{P12}
\]
只在数学分析中记录经典输入分支 `J_0=j`。对 Bob 与实际环境分别用链式法则，并相减，得
\[
P^{\rm twirl}
=\sum_jq_jP_j-I(X:J_0\mid B)+I(X:J_0\mid E)
\le\sum_jq_jP_j+\log_2(n/2+1).
\tag{P13}
\]
这里 `P_j` 是条件系综 `xi_xj tensor pi_Vj` 在原 `n` 个物理输入上的实际私有信息。尤其不能把 `pi_Vj` 的纯化无故交给 Eve；那会改变这一等式的对象。

由于 `P_j<=n`，且高自旋总概率不超过 `t_{n,J}`，存在某个 `j<=J` 的条件系综，其私有信息至少为
\[
P-H(S)-\log_2(n/2+1)-nt_{n,J},
\tag{P14}
\]
若右边为负，则用零私有信息的单元素系综替代。形式上取低分支最优值与零的最大值 `L>=0`，由 (P13) 有
`P-H(S)-log(n/2+1)<=L+nt`，即得结论。

### A6. 合法 singlet 完成及完整环境的价格

在额外 `2j` 个实际物理 qubit 的对称子空间实现另一个 `V_j`。令
\[
|s_j\rangle=(2j+1)^{-1/2}
\sum_{m=-j}^j(-1)^{j-m}|j,m\rangle|j,-m\rangle.
\]
把 `xi_xj tensor pi_Vj` 提升为
`xi_xj tensor |s_j><s_j|`，得到 `n+2j` 个物理 qubit 上的合法完整 singlet 输入。Bob 丢弃新输出可恢复原 Bob 边缘，故其 Holevo 信息不会下降。

新增环境是 `2j` 个真正有噪声 qubit 的浴。它来自完成前维数只有 `2j+1` 的载体 `T` 的一个局部信道，所以
\[
I(X:E_{\rm new}\mid E_{\rm old})
\le I(X:T\mid E_{\rm old})\le2\log_2(2j+1).
\tag{P15}
\]
因此私有信息损失至多 `2 log(2j+1)`，而非按新环境的整个物理维数计费。剩余 `N-(n+2j)=2(J-j)` 个 qubit 填充固定纯 singlet；其 Bob 与环境输出均独立于 `X`，不改变信息。

结合 (P14)–(P15)，
\[
P^{(1)}(K_N)\ge P^{(1)}(\mathcal N^{\otimes n})-B_N.
\tag{P16}
\]
取近最优有限系综并令其误差趋零即可，无需假设最优系综存在。再代入 (P5) 得 (P1) 左侧。右侧来自输入限制与标准私有容量单调性。

### A7. 对可降级扩展路线的精确影响

所有可降级输出扩展 `M` 均有
`P(K_N)<=P(M)=Q(M)`，所以
\[
U_{\rm deg}(K_N)\ge P(K_N).
\]
沿用项目已建立的 `c_N/N -> Q(mathcal N)`，由 (P3) 得
\[
\boxed{
\liminf_{N\to\infty,\;N\text{ even}}
\frac{U_{\rm deg}(K_N)-c_N}{N}
\ge P(\mathcal N)-Q(\mathcal N)\ge0.
}
\tag{P17}
\]
因此，即使只在一个可计算的无界偶数子序列上证明 `Udeg(K_N)-c_N=o(N)`，也必须推出
\[
\boxed{P(\mathcal N_p)=Q(\mathcal N_p).}
\tag{P18}
\]
这是该路线的必要条件，不是原 tight `m/n` 本身的必要条件。原目标仍可经只约束量子容量的 converse 闭合。`P=Q` 又不是可降级扩展趋紧的充分条件。这里没有证明退极化信道存在 `P>Q`，所以不能宣称全部 `Udeg` 路线已经被否定。

### A8. 反事实与适用边界

`p=0` 时 `P=Q=1`，(P17) 允许零归一化缺口，和恒等信道一致。对固定正噪声，未计算出的 `P-Q` 可能为零；定理并不预设符号严格为正。

证明依赖真实乘积噪声及输入旋转在 Bob 与完整环境上的酉协变性。一般非协变信道不能照搬 Pauli 选位与 SU(2) twirl。更强的扩展约束（如要求同一四方态）从未加入证明。

### A9. 文献地位

私有容量正则化、可降级扩展同时上界私有容量、Schur 分解、Caratheodory 与二项分布尾界均为已有工具。本轮新增于项目的是把它们接成实际完整 singlet 的等块长有效私有信息转移 (P1)，并识别 (P17) 对当前证明路线的必要含义。尚未确认这份组合是否已有文献中的同等表述，不能声称首次发现。
