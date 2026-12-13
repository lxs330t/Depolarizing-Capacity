# C：共同价格的谱正规形、同参考信息损失与资源解释

日期：2026-10-25。固定任意 0<p<1/4、偶数 n≥4。所有熵与相对熵为 log₂。本文件给出解析结构与严格正规形，不含小块优化扫描，不声称文献优先权。原 tight m/n、有效 G/Gamma 尾及共同小价格的存在性仍未证明。

## C1. 对象与本轮范围

令 A=A_n 为完整 singlet，d=dim A≤2^n，B 为 n 个实际物理 qubit，K=K_n=N_p^⊗n AdVn，E=K^c 为完整实际补信道。取实际 bath 等距 J:E→FG，得到 M=Ktilde:A→BF 和补信道 L:A→G。假定 M 精确可降级，且已按不可约 S_n 输入表示对称化，使
\[
U=Q(M)=I_c(M,\pi),\qquad \pi=I_A/d.
\tag{C34.1}
\]
原物理环境可取维数4^n，或限制到固定支持维数2^n d≤4^n。故
\[
\log_2\dim B+\log_2\dim E\le3n.
\tag{C34.2}
\]
所有新输入都保持完整纯化参考。定义
\[
h_J(\rho)=I(R:F|B)_\rho,\quad
\mathfrak t_J(\rho)=D(M\rho\Vert M\pi)-D(L\rho\Vert L\pi),
\]
\[
g_J(\rho)=h_J(\rho)+\mathfrak t_J(\rho)
=U-I_c(K,\rho)\ge0.
\tag{C34.3}
\]
末等式为上轮已证的同输入共同价格恒等式；非负由U≥Q(K)≥max Ic(K)。本文件所有正规形均保持同一个 J、同一个降级器及同一个 U。

## C2. 任意经典分解的精确共同价格账本

设 rho=sum_x p_x rho_x 为任何有限分解，chi_Y=S(Yrho)−sum_x p_x S(Yrho_x)。输出ensemble来自同一通道K或E，标准Holevo数据处理给0≤chi_Y≤H(p)。逐项展开相干信息，
\[
I_c(K,\rho)=\sum_xp_xI_c(K,\rho_x)+\chi_B-\chi_E,
\]
\[
\boxed{\sum_xp_xg_J(\rho_x)
=g_J(\rho)+\chi_B-\chi_E
\le g_J(\rho)+H(p).}
\tag{C34.4}
\]
因所有g非负，至少有一支满足
\[
g_J(\rho_x)\le g_J(\rho)+H(p).
\tag{C34.5}
\]
更定量地，对任意a>0，
\[
\Pr_x\{g_J(\rho_x)>a\}\le\frac{g_J(\rho)+H(p)}a.
\tag{C34.6}
\]
这是同一扩展上的平均/分支规律，不能任意将每支输入换成各自不同的扩展。它只是产生合法比较输入的数学构造，不是原协议中免费的后选择资源。

## C3. 正面定理：共同小价格可规约到严格平坦输入

设
\[
\delta_n=\Delta_n=n^{-2},\quad
L_n=\left\lceil n^2[n+2\log_2n]\right\rceil+1,
\quad v_n=\frac{2^{1/n^2}-1}{2},
\]
\[
B_n=\frac{2n\delta_n+h_2(\delta_n)}{1-\delta_n}
+\log_2L_n+3nv_n+2h_2(v_n)=O(\log n).
\tag{C34.7}
\]

**定理 C1（同扩展平坦正规形）。** 对任意合法输入rho，存在非零正交投影P⊂A_n，令omega=P/rankP，则
\[
\boxed{g_J(\omega)\le g_J(\rho)+B_n.}
\tag{C34.8}
\]
该误差不依赖扩展F,G的维数、输入最小本征值或原相干信息优化器。证明给出谱分解与至多L_n个谱箱的数学构造，并只需比较原信道的输出熵，不需要原最优值c_n或证书U的数值oracle。若输入矩阵为明确代数矩阵，或谱箱边界具有已认证的谱间隙，可把该构造实现为任意指定额外精度eta>0的有限认证计算，误差增加至多eta。对任意仅给出可计算实数条目的矩阵，精确判断本征值是否等于谱箱边界可能不可判定，因此这里不主张无条件的精确有限算法，也不主张高效算法。

**证明第一步：去除极小谱质量。** 写rho=sum_i lambda_i|i><i|。把lambda_i<delta_n/d的本征向量归为low，其总概率t≤delta_n。令rho_hi、rho_lo为两支归一化输入，则rho=(1−t)rho_hi+t rho_lo。若t=0直接取rho_hi=rho。由C34.4和g_lo≥0，
\[
(1-t)g_J(\rho_{\rm hi})\le g_J(\rho)+h_2(t),
\]
\[
g_J(\rho_{\rm hi})\le
\frac{g_J(\rho)+h_2(\delta_n)}{1-\delta_n}.
\tag{C34.9}
\]
因为delta_n≤1/4，h2在该区间递增。任意量子信道输入维数d给U≤logd，且Ic(K,rho)≥−S(rho)≥−logd，故g_J(rho)≤2logd≤2n。因此
\[
g_J(\rho_{\rm hi})\le g_J(\rho)
+\frac{2n\delta_n+h_2(\delta_n)}{1-\delta_n}.
\tag{C34.10}
\]
rho_hi的非零谱在[delta_n/d,1]，因为归一化只会增大被保留本征值。

**第二步：低熵谱箱选择。** 在上述非零谱上按−log₂lambda划分宽度Delta_n的箱。范围长度≤log₂(d/delta_n)≤n+2log₂n，故箱数≤L_n。每个非空箱支持投影P_x、归一化箱态rho_x、概率p_x给精确分解rho_hi=sum_xp_xrho_x。C34.5给某箱x满足
\[
g_J(\rho_x)\le g_J(\rho_{\rm hi})+\log_2L_n.
\tag{C34.11}
\]
归一化不改变该箱内部本征值比，故lambda_max(rho_x)/lambda_min(rho_x)≤2^Delta_n。

**第三步：将箱态换成严格平坦态。** 令r=rankP_x、omega=P_x/r。箱态与omega对角于同一基，且r lambda_i∈[2^(-Delta_n),2^Delta_n]。所以
\[
\frac12\|\rho_x-\omega\|_1
\le\frac{2^{\Delta_n}-1}{2}=v_n.
\tag{C34.12}
\]
通道不增加此半迹距。Audenaert熵连续性分别用于实际Bob和完整实际环境，给
\[
|I_c(K,\rho_x)-I_c(K,\omega)|
\le3nv_n+2h_2(v_n).
\tag{C34.13}
\]
这里v_n<1/2且所有相关输出维数满足C34.2。由于U不变，g变化正好是Ic的反向变化。组合C34.10–13即得C34.8。证毕。

E路已独立核查全部符号、截断归一化、混合差符号、箱数和维数独立性，确认通过。此为标准谱粗粒化思路在共同价格接口上的自包含重构，不声称此前文献或旧轮次未有平坦码思想。

**推论。** 令c_flat=max_P Ic(K_n,P/rankP)，则
\[
0\le c_n-c_{n,\rm flat}\le B_n.
\tag{C34.14}
\]
对全部可降级扩展同时取inf，
\[
U_{\rm deg}(K_n)-c_n
\le\inf_{J,P}g_J(P/\operatorname{rank}P)
\le U_{\rm deg}(K_n)-c_n+B_n.
\tag{C34.15}
\]
故共同小价格的率级存在性可以严格规约到平坦输入，且附加误差B_n/n有效趋零。不需要先建立“最优输入本来平坦”的错误结论。

## C4. 幂次秩参考与必要熵窗口

可进一步把P拆成至多n+1个互相正交、秩为2的幂的P_j，使rankP=sum_j2^{k_j}。则P/rankP=sum_j[2^{k_j}/rankP](P_j/2^{k_j})。再次用C34.5，存在某j使
\[
\boxed{g_J(P_j/2^{k_j})\le g_J(P/\operatorname{rank}P)+\log_2(n+1).}
\tag{C34.16}
\]
因此再付O(logn)即可令参考系统为k个逻辑qubit的最大混合态纯化。并不限制P_j的几何或物理编码结构。

对任意输入omega，Ic(K,omega)≤S(omega)，而实际不可约协变固定参考关系给
\[
I_c(K,\omega)-I_c(K,\pi)
=D(E\omega\Vert E\pi)-D(K\omega\Vert K\pi)
\le D(\omega\Vert\pi)=\log_2d-S(\omega).
\tag{C34.17}
\]
因此共同价格满足
\[
\boxed{g_J(\omega)\ge
\max\{U-S(\omega),\ h_J(\pi)-\log_2d+S(\omega)\}.}
\tag{C34.18}
\]
特别对幂次秩平坦输入omega=P/2^k，若g_J(omega)≤epsilon，则
\[
\boxed{U-\epsilon\le k\le\log_2d-h_J(\pi)+\epsilon.}
\tag{C34.19}
\]
这给所有候选输入的必要熵窗口；若U/n保持正，则小价格见证自动有线性逻辑qubit数，不可能只靠纯输入h=0完成。将窗口相容条件合并，恢复已有half-entanglement-assisted型筛选下界
\[
g_J(\omega)\ge\frac{[U+h_J(\pi)-\log_2d]_+}{2}.
\tag{C34.20}
\]
这是必要条件，非足够条件。它不能推出任何候选最优投影。

## C5. 完整参考的链式率解释

对C34.16的幂次秩输入，取R=R1...Rk为完整最大纠缠逻辑参考。链式法则精确给
\[
h_J(\omega)=I(R^k:F|B)
=\sum_{j=1}^kI(R_j:F|BR_{<j}).
\tag{C34.21}
\]
若k≥r n且h_J(omega)≤epsilon_n=o(n)，则对任意eta>0，
\[
\frac1k\#\{j:I(R_j:F|BR_{<j})>\eta\}
\le\frac{\epsilon_n}{\eta k}\to0.
\tag{C34.22}
\]
这是真正的平均/密度结论，与上轮全历史逐项包络障碍相容。条件系统含完整参考的先前部分，不能据此赋予Bob访问R_<j的权限，也不能将这些有参考条件的恢复器当原协议局部操作。

## C6. 实际自旋carrier可在所有输入上零价格交出

本节以A路证明、E路独立核查的实际SU(2)全重数正规形为前提，不假定误差代数存在精确中心。令B_j、E_j为真实Bob和环境的重数空间，V_j^B、V_j^E为spin-j载体。实际Stinespring可在相应支持上写成
\[
V=\bigoplus_j\sqrt{q_j}\,|s_j\rangle_{V_j^B V_j^E}\otimes W_j,
\qquad W_j:A\longrightarrow B_jE_j,
\tag{C34.23}
\]
其中W_j为等距、q_j为不依赖输入的实际扇区权重，|s_j>是两个spin-j载体间的归一化singlet。所有乘法重数保留。因而
\[
K\rho=\bigoplus_jq_j\pi_{V_j^B}\otimes K_j\rho,
\quad
\mathcal E\rho=\bigoplus_jq_j\pi_{V_j^E}\otimes L_j\rho.
\tag{C34.24}
\]
这些是包括任意参考R的完全信道恒等式，而不只是无参考输出态关系。

令浴等距J_car把V_j^E载体交给F，保留j标签及E_j重数于G；F可用共同直和空间容纳各j，不同j的G支持保持正交，故这是原浴上的等距，而不是额外测量或舍弃。在RBF边缘有
\[
\rho_{RBF}=\bigoplus_jq_j\,\sigma^{(j)}_{RB_j}
\otimes |s_j\rangle\langle s_j|_{V_j^B F_j},
\tag{C34.25}
\]
且原RB边缘相应把载体纯态换成pi_{V_j^B}。直接计算同一输入的条件互信息，
\[
\begin{aligned}
I(R:F|B)
&=S(RB)+S(BF)-S(B)-S(RBF)\\
&=\sum_jq_j\{S(\sigma^{(j)}_{RB_j})+\log(2j+1)
+S(\sigma^{(j)}_{B_j})\\
&\qquad-S(\sigma^{(j)}_{B_j})-\log(2j+1)
-S(\sigma^{(j)}_{RB_j})\}=0.
\end{aligned}
\tag{C34.26}
\]
四个直和熵的H(q)也逐项抵消。因此整个实际载体可对所有输入、所有参考以精确零参考价格交给Bob。**此扩展一般仍不可降级。**非平凡难点已精确定位到重数信道，而不是spin-j载体上。

令
\[
\widehat K\rho=\bigoplus_jq_j K_j\rho.
\tag{C34.27}
\]
去除B的载体与条件制备pi_{V_j^B}分别给互为输出后处理的CPTP映射，因此K和Khat输出等价。相干信息由C34.24直接得
\[
I_c(K,\rho)=\sum_jq_j I_c(K_j,\rho)=I_c(\widehat K,\rho),
\tag{C34.28}
\]
对任意块数亦成立，故量子容量相等。整个可降级扩展最优上界也相等：
\[
U_{\rm deg}(K)=U_{\rm deg}(\widehat K).
\tag{C34.29}
\]
证明一般事实：若N_1=T N_2，取N_2任一可降级输出扩展M_2，令W_T:B_2→B_1H_T为T的Stinespring，把H_T全部保留给Bob，和原F_2合为新辅助。M_1=Ad_{W_T}M_2与M_2输出等距等价，因此容量及可降级性不变，且Tr_{H_TF_2}M_1=N_1。取下确界给Udeg(N_1)≤Udeg(N_2)；两向输出后处理给相等。

不可把C34.29加强成Udeg(Khat)=sum_jq_jUdeg(K_j)：一般扩展可能联合保留不同j的相干信息；在Bob侧测量j并不自动保留该扩展的可降级性。逐扇区扩展仅给一个合法候选上界族。若实际选择这样的候选族，C1仍对其**同一输入、同一扩展**生效，不能为每个j分别挑选不同输入后再当作一个合法共同见证。

## C7. 无关辅助纠缠规范与CMI通信解释

对任意精确可降级扩展，额外向F,G附加一份与输入无关的纯纠缠态|psi>_{F_0G_0}，仍是同一个原信道的合法输出扩展：Bob丢弃F_0后使用原降级器，再独立制备G_0的边缘即可降级。对每个输入rho，
\[
h_{J'}(\rho)=h_J(\rho),\quad
\mathfrak t_{J'}(\rho)=\mathfrak t_J(\rho),\quad
g_{J'}(\rho)=g_J(\rho).
\tag{C34.30}
\]
第一式由F_0与RBF独立，第二式由相对熵在共同张量态下不变，第三式由相干信息的附加等熵抵消。故任何试图只由h+t控制F/G的裸维数、裸熵或辅助纠缠量的命题均有规范冗余。维数压缩必须控制输入相关部分，或先明确去除这类无关辅助因子。

Yard–Devetak的量子state-redistribution定理可对固定输入的纯态RBF G应用：持有FG的发送方把F传给持有B的接收方，每个独立同分布宏块所需量子通信Q满足
\[
Q\ge\tfrac12 I(R:F|B)=\tfrac12h_J(\rho),
\quad Q+E\ge S(F|B).
\tag{C34.31}
\]
这里E为所消耗的预共享纠缠率，允许为负表示生成。h=o(n)因而是宏块的量子通信率o(n)，并不自动给原任务的合法环境操作、纠缠资源或统一有限块误差。C34.30可把S(F|B)任意向上增加而保持h+t不变，说明对这些资源条件的区分不可省略。

## C8. 后续解析节点（仍开放）

谱正规形消除了任意极小本征值和连续谱轮廓对共同价格见证的额外困难，但保留全部码空间投影P。不能把本结果当作通过枚举平坦码即可得到tight的理由。

真正剩余的是为同一实际J,D找到投影或其他等价输入结构，使其降级相对熵损失t次线性，而其h相比h(pi)下降足够大。当前尚无该实际加权核的强制相容定理。

一个无需猜测尾部形式的诊断是把两个极端环境操作放在同一输入上比较。对任意浴压缩Lambda:E→G及其等距J，原RBE纯态和后续RBF G纯态给
\[
\boxed{h_J(\rho)=I(R:E)_\rho-I(R:G)_\rho.}
\tag{C34.32}
\]
这仅是同输入的数据处理损失，尚未施加剩余信道Lambda E反降级条件。如果Lambda为常值信道，则把整个实际E交给Bob，扩展是原Stinespring的可逆输出，U=logd且Ic(M,rho)=S(rho)，所以
\[
h_J(\rho)=I(R:E)_\rho=S(\rho)-I_c(K,\rho),
\qquad \mathfrak t_J(\rho)=\log_2d-S(\rho).
\tag{C34.33}
\]
因此即使一个高秩好码使原泄漏I(R:E)=o(n)，该合法可降级扩展仍可能因输入熵亏损而付出线性的t。反过来，Lambda=id_E使h=0、M=K，但它只有在原K本来可降级时才可行。C6的载体零价格操作给另一个实际h=0而尚不可降级的例子。

所以需要的新机制准确地是：在同一高秩输入上压低C34.32的信息损失，并使剩余环境信道可广播/反降级，同时在pi参考上保留足够相关以避免C34.33的熵亏损税。好码的原环境脱耦、h本身的小量、或单独一个恢复不等式都不能代替这条共同可实现性要求。这里不把它预设为必然成立的猜想。

## C9. 一手文献与实际读取范围

- Audenaert, *A Sharp Fannes-type Inequality for the von Neumann Entropy*, quant-ph/0610146, https://arxiv.org/pdf/quant-ph/0610146：读取Theorem1及维数/半迹距约定；C34.13使用该标准熵连续性。谱箱和共同价格提取由本文自证。
- Datta–Hirche–Winter, *Convexity and Operational Interpretation of the Quantum Information Bottleneck Function*,1810.03644v3, https://arxiv.org/pdf/1810.03644：读取§II、Theorem1、§V Proposition3及非加性讨论。相同参考上时间共享的凸性有用；其无约束bottleneck/privacy-funnel可行域不是本题的精确降级约束，不能直接套其优化或单字母结论。
- Yard–Devetak,*Optimal quantum source coding with quantum side information at the encoder and decoder*,0706.2907, https://arxiv.org/pdf/0706.2907：读取Theorem1及Q,E率区域。CMI的量子通信代价解释有用，但预共享纠缠/发送方控制环境不是原容量任务的免费资源。
- Brandão–Harrow–Oppenheim–Strelchuk,*Quantum Conditional Mutual Information, Reconstructed States, and State Redistribution*,1411.4921v4, https://arxiv.org/html/1411.4921v4：读取Proposition3及Proposition9；regularized recovery relative entropy是CMI下方的量，并不反向上界h。也不能交换两个不同的大块极限。
- 2609.40054 *Transmitting algebras through quantum channels*：检索摘要，HTML获取失败；未使用其零误差代数定理证明本文件任何结果。
- Zhu–Zhu–Wang,*Estimate distillable entanglement and quantum capacity by squeezing useless entanglement*,2303.07228v4, https://arxiv.org/html/2303.07228v4：读取Theorem7及相关反降级剥离公式。形如N=(1−a)S+aN_ADG的构造保留单向区分，但用可降级S扩展及反降级分支的零容量可降级扩展组合后，仍属于一般Udeg家族；不是绕开Udeg/private-capacity方法间隙的独立路线。本文件未将其算法结论作为渐近趋紧定理。

阶段状态：C34.4–22为解析已证并经E核查的接口；C34.23–29以A路实际全重数分解为前提并经E核查carrier推论。未证明有效共同小价格、未新增原操作率认证数值、无数值优化扫描。
