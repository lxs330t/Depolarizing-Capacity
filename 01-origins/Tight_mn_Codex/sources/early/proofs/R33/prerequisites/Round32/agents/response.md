# B：多方向实际响应、共同噪声记录与有符号条件交互

日期：2026-10-25。所有熵用 log₂；BKM 积分用自然对数。本报告没有证明原实际 K_n 的有效 Gamma_n/G_n 尾界或最终 tight m/n。不声称优先权；来源已有工具、直接恒等式、范围反例和待证比较严格分开。

本轮先检索完整熵不等式、广义退极化收缩、条件期望、补信道序和量子条件熵几何，再转向同一实际输入的多方向有限结构。主要新增交付不是再次宣布矩阵半正定，而是：全部子集噪声剖面可由同一个实际 Pauli 记录态生成；二阶响应恰是两个输出条件错误相关之差；该项与实际环境相关之间还有不可删除的完整量子残余。

## B1. 固定模型与两种必须区分的信息几何

固定 0<p<1/4、偶数 n、完整 singlet A_n；K=N_p^⊗n Ad_Vn，实际补信道为 E，W:A_n→BE。任意输入的完整纯化为 R。令

\[
I_c(K,\rho)=S(K\rho)-S(E\rho)=-S(R|B),\qquad
c_n=\max_\rho I_c(K,\rho).
\tag{B1}
\]

实际共同输入 tau 上

\[
\gamma_n(\tau)=I_c(K\otimes K,\tau)-2c_n
=I(E_1:E_2)-I(B_1:B_2)-\kappa_1-\kappa_2,
\quad\kappa_i=c_n-I_c(K,\tau_i).
\tag{B2}
\]

联合近最优不蕴含边缘局部近最优。R 的局部版本必须包含另一输入。

下文噪声方向保持同一 rho 和同一 R，只改变实际 Bob 噪声。此时参考敏感 BKM 缺陷半正定。输入方向改变 rho 时则出现 Q_(Erho)(EX)−Q_(Krho)(KX)，一般有符号。这两种几何不能无证明互换。

## B2. 同一实际态的多方向 BKM 矩阵及真实乘积项

记 sigma_RB=(id_R⊗K)psi_rho，beta=Tr_Rsigma。对于真实 p>0，在 R 的支持上 sigma 忠实：物理完全替换项给 sigma≥(4p/3)^n rho_R⊗I_B/2^n。因而下式无需输入最小本征值假设，先限制 R 支持即可。

定义自然对数双线性型

\[
\mathcal Q_\omega(X,Y)=\int_0^\infty
\operatorname{Re}\operatorname{Tr}[X(\omega+sI)^{-1}Y(\omega+sI)^{-1}]ds.
\tag{B3}
\]

取同一 sigma 上一组物理 Hermitian 无迹切向量 X_alpha，X_alpha,B=Tr_RX_alpha，令

\[
M_{\alpha\beta}=\mathcal Q_\sigma(X_\alpha,X_\beta)
-\mathcal Q_\beta(X_{\alpha,B},X_{\beta,B}).
\tag{B4}
\]

对任意实 v，令 X=sum v_alpha X_alpha。对 rho_t=sigma+tX 与固定 sigma 的相对熵应用部分迹 DPI，并在 t=0 二阶展开，得到

\[
v^TMv=\mathcal Q_\sigma(X)-\mathcal Q_\beta(\operatorname{Tr}_RX)\ge0,
\qquad \boxed{M\succeq0.}
\tag{B5}
\]

这里 t 可在0附近双向取小值，因为 sigma 在选定支持上忠实。相对熵二阶系数为 Q/(2ln2)。这也说明一般 CPTP 映射下所需的 BKM 单调性；参考维数没有进入。

若所有方向只作用块1，同一联合输入的 local−joint 矩阵同样半正定。局部完整参考 RA2 经实际 K2 处理给 joint RB2，因此

\[
M_{\rm loc}-M_{\rm joint}
=(Q_{RA_2B_1}-Q_{RB_1B_2})+(Q_{B_1B_2}-Q_{B_1})\succeq0.
\tag{B6}
\]

该式按每个共同线性组合理解；两项分别是实际 K2 和部分迹 B2 的 BKM 缺陷。不能由 (B6) 推各非对角元非负，亦不能比较不同输入的极值矩阵。

对一条真实多参数状态 sigma(p⃗)，固定输入直接微分 I_c=S(beta)−S(sigma) 得

\[
\partial_i\partial_jI_c
=\frac1{\ln2}M_{ij}
+\operatorname{Tr}[(\partial_i\partial_j\sigma)
(\log_2\sigma-I_R\otimes\log_2\beta)].
\tag{B7}
\]

第二项只有在状态关于这组参数联合仿射时才为0。实际独立噪声坐标是乘积流形，不能删除它。

该项还可明确写成真实二阶条件期望方向。令 T_j 为仅替换物理 qubit j 的 CPTP 映射，

\[
L_j=\sum_{a=x,y,z}(\operatorname{Ad}_{\sigma_{j,a}}-\operatorname{id})
=-4(\operatorname{id}-T_j),\qquad\lambda_j=1-4p_j/3.
\tag{B8}
\]

在实际输出上

\[
\partial_j\sigma=\frac{L_j\sigma}{3\lambda_j},\qquad
\partial_i\partial_j\sigma=\frac{L_iL_j\sigma}{9\lambda_i\lambda_j}
=\frac{16(\operatorname{id}-T_i)(\operatorname{id}-T_j)\sigma}{9\lambda_i\lambda_j}quad(i\ne j).
\tag{B9}
\]

因为 L_j²=−4L_j，自身参数的系数导数恰抵消，partial_jj sigma=0。这重现分别坐标凸性，却不给交叉曲率符号。不同物理 T_i,T_j 确实可交换；困难来自熵和参考条件交互，并非简单的物理通道不对易。

## B3. 全部方向的共同生成态：同一实际 Pauli 记录

固定一个真实根信道 K（可已经含实际噪声）。追加 m 个独立随机酉通道 C_j，记录 Z_j，概率 q_j(z_j)。假设这些酉共轭相互可交换；实际 Pauli 共轭满足此条件，即使酉本身只差相位对易。

令 sigma_RB 为根输出，定义最终旗标态

\[
\Omega_{RBZ_{[m]}}=
\sum_{\mathbf z}\left(\prod_jq_j(z_j)\right)|\mathbf z\rangle\langle\mathbf z|
\otimes(I_R\otimes U_{\mathbf z})\sigma(I_R\otimes U_{\mathbf z}^\dagger),
\quad U_{\mathbf z}=\prod_jU_{j,z_j}.
\tag{B10}
\]

这是同一实际追加环境上的 Pauli 测量记录；未测量原实际环境。Z 的先验互相独立，并与 R 独立。

对任意 S⊆[m]，令 K_S=(prod_(j∈S) C_j)K，只给这些方向追加噪声。则

\[
\boxed{I_c(K_S,\rho)=-S(R\mid BZ_{S^c})_\Omega.}
\tag{B11}
\]

**证明。** 给定 Z_(S^c)=z_(S^c)，所有未观察标签在 S 内独立。用已知 z_(S^c) 对 Bob 作受控逆酉，恰好消去 S^c 的作用；相互可交换的共轭确保不会改变 S 内噪声。变换后的态为 K_S 的根参考输出乘以独立的 q_(S^c)。条件熵在该受控 Bob 酉下不变，独立经典因子不改变条件熵，得 (B11)。证毕。

因此所有子集剖面的多方向有限差，都来自同一个实际 CQ 生成态的条件熵。无需假设不同单方向核可拼成一个共同标量测度，也无需把各方向的优化器分别选取后当成同一输入。

**操作范围。** (B11) 是信息量等式，不意味着原通信协议可免费获知 Z。若使用受控逆酉作为比较，记录和访问权限已明确保留在条件系统；不能把带记录得分当成原无记录得分。

## B4. 二阶交叉响应的精确物理量

取两个方向，最终全部 Bob 输出为 B′，新增标签 Z,W。记 f_00、f_10、f_01、f_11 分别为追加零、仅第一、仅第二、两者的相干信息。由 (B11)，

\[
\begin{aligned}
f_{00}-f_{10}&=I(R:Z\mid B'W),\\
f_{01}-f_{11}&=I(R:Z\mid B').
\end{aligned}
\tag{B12}
\]

于是完整四角差为

\[
\boxed{\Delta I_c:=f_{00}-f_{10}-f_{01}+f_{11}
=I(Z:W\mid RB')-I(Z:W\mid B').}
\tag{B13}
\]

证明将 (B12) 相减，再使用条件互信息链式恒等式
I(R:Z|B′W)−I(R:Z|B′)=I(Z:W|RB′)−I(Z:W|B′)。

这一表达保留了共同错误记录、同一完整参考和同一最终输出；它直接识别了真实 product-noise cross-curvature，而不是只给仿射 Gram 的正性。两个条件相关各自非负，其差没有固定符号。

因为 Z,W 经典，条件熵 H(Z|quantum)非负且不超过 H(Z)，所以

\[
0\le I(Z:W|RB'),I(Z:W|B')\le\min\{H(Z),H(W)\},
\]
\[
\boxed{|\Delta I_c|\le\min\{H(Z),H(W)\}.}
\tag{B14}
\]

同一个完整块追加 Pauli 噪声给 H(Z)=nh4(p)，仅为线性尺度。不能把 (B14) 分别对所有成对方向绝对值求和后宣称可累计次线性代价；这会重复计算共同条件信息。

对于任意多个方向，(B11) 给所有高阶 Möbius 差。高阶项一般也是有符号条件交互信息。它们是同态的共同可实现数据，但没有因此获得统一块长尾部。

## B5. 与完整实际环境相关的精确桥梁和量子残余

此处 K1,K2 是两个实际完整块信道；输入 tau_A1A2 由 R 纯化。从两个干净块出发，分别追加全部实际 Pauli 噪声，记录 P1,P2。四角相干信息由纯 Stinespring 对偶性给

\[
f_{00}=S(R),\quad f_{10}=S(R|E_1),\quad
f_{01}=S(R|E_2),\quad f_{11}=S(R|E_1E_2).
\tag{B15}
\]

这里 E 是测量前的完整实际浴。将 (B15) 代入四角差，再用 (B13)，得到

\[
\boxed{I(E_1:E_2)-I(E_1:E_2|R)
=I(P_1:P_2|RB_1B_2)-I(P_1:P_2|B_1B_2).}
\tag{B16}
\]

左侧在实际纯 RBE 态计算；右侧在对同一实际 Pauli 浴读出记录后的 CQ 态计算。没有复制未知量子浴，也没有断言 E 与记录可以同时免费保留。

因而原联合净优势可精确整理为

\[
\boxed{\begin{aligned}
\gamma_n(\tau)={}&I(P_1:P_2|RB)-I(P_1:P_2|B)\\
&+I(E_1:E_2|R)-I(B_1:B_2)-\kappa_1-\kappa_2.
\end{aligned}}
\tag{B17}
\]

这是多方向物理记录与 C 路环境相关对数项之间的字典。即使读出全部 Pauli 记录，仍留下完整量子项 I(E1:E2|R)，不能以独立经典错误先验为由删去。输入 product 时这些相互作用消失；纯联合输入时 R 平凡，两个条件记录相关相同、四角差为0，也与 (B16) 一致。

此处从干净块起步只是四角比较路径，实际目标信道仍为 K1⊗K2，不能把干净块视为免费的额外通信资源。

## B6. 同一个完整参考输入上的交叉响应正负例

本节是证明方法的范围反例，不是实际 singlet K_n 的反例。它由 E 提出，B 独立核算，不用优化扫描。

取两 qubit 输入

\[
\rho=\tfrac12(|00\rangle\langle00|+|11\rangle\langle11|),\qquad
|\psi\rangle_{RA_1A_2}=(|000\rangle+|111\rangle)/\sqrt2.
\tag{B18}
\]

两个独立 Bernoulli 错误记录概率 x,y∈(0,1)，令 e=x+y−2xy=P(Z xor W=1)。

**X1、X2 方向。** 四个错误分支在完整 RB 上正交，故两错误环境熵为 h2(x)+h2(y)。Bob 输出只区分输入对的 parity，熵为1+h2(e)。单方向 Bob 熵1+h2(x)，环境熵h2(x)，故

\[
f_{00}=f_{10}=f_{01}=1,\qquad
f_{11}=1+h_2(e)-h_2(x)-h_2(y).
\]

所以

\[
\Delta_X=h_2(e)-h_2(x)-h_2(y)<0.
\tag{B19}
\]

**Z1、Z2 方向。** 它们在码上作用相同，双错误等价于 parity 一个错误；Bob 输入混态不变，输出熵始终1。环境熵分别为0、h2(x)、h2(y)、h2(e)。因此

\[
\Delta_Z=h_2(x)+h_2(y)-h_2(e)>0.
\tag{B20}
\]

严格性来自

\[
h_2(x)+h_2(y)-h_2(e)=H(Z,W|Z\oplus W)>0.
\tag{B21}
\]

两种方向都作用不同物理位置、共轭可交换、先验错误独立，并使用同一个完整纯化输入。各方向相干信息分别坐标凸，仍有相反交叉符号。张量重复此构造可使差广延。因此完整参考、独立噪声和仿射 Gram 半正定本身，不足以建立普适多方向次模性或单交叉原则。

严格符号在有限态熵连续性下稳定：若为根信道加入足够小的 full-rank replacer，符号仍保持。此观察只排除“正 Choi 自动修复交叉符号”的推理，不赋予该例完整 singlet 约束。

## B7. 为什么完整熵收缩文献不能直接支付此差

已实际读取 Gao–Zhao 2608.19685v1 的 Proposition1.1、条件期望设定、§3.4；Gao–Guo 2609.24953v1 的 Theorem1.1、§2.3 resolvent 与§3陈述；Gao–Rouzé2102.04146v3 的 Theorem1.1–1.3 与BKM主框架。

这些文献控制 D(Phi rho||T rho) 等单个正相对熵，具有任意旁观量子系统版本，适合用来避免裸Hilbert–Schmidt范数和输入谱地板。然而本题的 (B13)、(B16)、(B17) 是两个条件相关或两种输出比较之差。分别给两项收缩上界不能相减。还需证明某个共同条件期望或恢复结构控制同一个差。

尤其2609.24953要求 faithful conditional expectation T 与 Phi T=T Phi=T。把 T 取为原实际补信道、取为依赖输入的非交换Bayes后验、或取为仅保留噪声历史的非闭合边缘，都不自动满足该要求。原独立Pauli生成元的物理 replacer T_j 确实是可交换条件期望；但从两个正熵收缩转换到参考差时，(B7) 的加速度项与 (B13) 的 signed 交互仍在。

Hirche–Leditzky2202.11688 的补信道部分序观点可用于寻找附加假设，但 less-noisy/degradedness 本身必须证明，不能由本题噪声弱或共变性代入。本文没有借其摘要推断实际K_n满足这些性质。

## B8. 与输入方向和局部重优化的剩余缺口

对输入 rho_t=rho+tX，输出态线性变化，直接二阶微分

\[
\frac{d^2}{dt^2}I_c(K,\rho_t)
=\frac1{\ln2}\{\mathcal Q_{E\rho_t}(EX)-\mathcal Q_{K\rho_t}(KX)\}.
\tag{B22}
\]

这是环境减Bob的输入 Fisher 差，不是 (B4) 的部分迹参考缺陷。C 路局部代理和相关环境对数项主要受 (B22) 控制；多噪声响应的半正定性不能未经桥梁就转成 (B22) 的符号或全局比较。

当 rho=pi_n 时，完整置换协变性和singlet不可约性使相干信息梯度为标量，因此任意 rho 有

\[
I_c(K,\rho)-I_c(K,\pi_n)
=D(E\rho\Vert E\pi_n)-D(K\rho\Vert K\pi_n).
\tag{B23}
\]

沿 pi→rho 积分 (B22) 得精确带权输入 Fisher 积分。它一般有符号；这再次识别了从多noise正结构到c全局converse所缺的比较。

优化层还保留共同输入问题：min_Opt sum_j J_j 与 sum_j min_Opt J_j 不能交换。共同CQ态 (B10) 保留的是固定输入所有方向的兼容性；若每个方向换一个优化输入，这个共同生成态就不再存在。必须用有限亏损包络或同一个局部比较态来支付切换。

## B9. 本轮可交接结果与未闭合目标

已证并独立核查：BKM共同矩阵与真实乘积加速度；全部子集的共同Pauli生成态；有限两方向条件错误相关差；宏块记录交互与完整量子环境残余；同一full-reference输入的正负交叉例。E独核B9、B13/B14及B15–17通过，B与E双核B18–21。E特别确认测量前环境与测量后记录条件态必须保持操作区分。

这些结果比单方向核简单相加更精确，但没有提供原Gamma_n的有效上包络。需要新增的是：在实际净联合竞争区，用同一输入的多错误条件交互及量子残余控制C路环境相关对数项，并与可认证局部重优化/跨尺度比较配对。不能仅要求所有输入的普适相关可见性，也不能把一般范围例当作实际tight猜想失败。

## B10. 一手文献与实际读取范围

- Gao–Zhao, *Tight Entropy Contraction of Generalized Quantum Depolarization*, [2608.19685v1](https://arxiv.org/html/2608.19685v1)：Proposition1.1、条件期望与complete常数定义、§3.4 tensorization。只借方法与假设范围，未把其收缩结论套signed差。
- Gao–Guo, *Tight entropy contraction beyond detailed balance*, [2609.24953v1](https://arxiv.org/html/2609.24953v1)：Theorem1.1及§2.3、§3主要陈述；关注resolvent条件方差与 Phi T=T Phi=T。没有声称完整读完全部应用证明。
- Gao–Rouzé, *Complete entropic inequalities for Quantum Markov chains*, [2102.04146v3](https://arxiv.org/html/2102.04146v3)：Theorem1.1–1.3、BKM与complete张量化框架。
- Hirche–Leditzky, *Bounding quantum capacities via partial orders and complementarity*, [2202.11688v1](https://arxiv.org/html/2202.11688v1)：打开全文，核对摘要及部分序框架定位；未借用未核查的具体容量常数。
- Round31 prerequisites 中的 Beigi–Mehrabi2610.28902 scalar pinching 工具作为已交接材料；本轮没有再次声称逐篇审查旧文全部证明。

没有低n优化扫描、数值包络或p=1/5校准。原最终tight m/n及有效Gamma/G尾部仍未证明。
