# 阅读说明与结果分级

这份报告记录单向 noisy-EPR 任务 tight \(\sup m/n\) 的第十七轮研究。本轮按四个分支推进：有限近最优性、真实重数核、局部重优化与独立反例审查。记录日期为 UTC 2026 年 10 月 20 日。

**最终 tight rate 仍开放。没有得到新的容量数值区间，也没有证明有效的 \(\mathcal G_n\) 衰减速度。** 本轮新增内容是可核查的有限信息不等式、真实量子反向过程及其交换生成元、优化见证的正部面积接口，以及排除过强比较的实际近最优反例。它们的完整推导均收录在后文。

## 先定义物理模型

噪声采用总非恒等 Pauli 概率
\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\quad p\in I\Subset(0,1/4).
\]
不以单个 \(p=1/5\) 作为定理判据。令偶数 \(n\) 的完整 singlet 输入空间为 \(A_n=M_{n,0}\)，物理嵌入为 \(V_n\)，
\[
K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\]
对输入 \(\tau\)，\(R\) 是其完整纯化，\(E\) 是真实完整互补，
\[
\ell_p(\tau)=I(R:E),\qquad
t_{n,p}(\tau)=2I_c(\tau,K_{n,p})-S(\tau)=S(\tau)-2\ell_p(\tau).
\]
定义
\[
a_n(p)=\max_{\tau\in\mathcal S(A_n)}t_{n,p}(\tau),\qquad
b_n(p)=\max_{\tau\in\mathcal S(A_n\otimes A_n)}t_{K_{n,p}^{\otimes2}}(\tau),
\quad\mathcal G_n=b_n-2a_n.
\]
完整 \(A_{2n}\) 比 \(A_n\otimes A_n\) 大，二者的融合代价不能忽略。

沿用的操作与极限归约为
\[
R(p):=\sup m/n=D_\to(\rho_p)=Q(\mathcal N_p)=\lim_n a_n(p)/n.
\]
这是此前固定任务中的前提，不是本轮新证明。因此 \(\mathcal G_n/n\to0\) 已经定性成立；真正缺少的是不借用未知 \(Q\) 的显式收敛模，以及与可达率的匹配。

## 本轮最重要的三个正面结果

**一，任意外部量子条件下，目标接近输入条件熵的程度直接由泄漏控制。** 对同一输入的纯化 \(CWA\)，
\[
\boxed{t_K(A|C)-S(A|C)=2[I(C:E)-I(W:E)],\qquad
|t_K(A|C)-S(A|C)|\le2\ell.}
\]
其中 \(t_K(A|C)=2S(B|C)-2S(E|C)-S(A|C)\)，\(\ell=I(CW:E)\)。对任意外部扩张 \(CYA\)，若 \(u=I(Y:A|C)\)，则
\[
0\le t_K(A|CY)-t_K(A|C)+u\le4\ell,
\]
\[
\boxed{t_K(A|CY)-t_K(A|C)\le\min\{3u,4\ell-u\}\le3\ell.}
\]
这无需全态迹距离解耦。对于此前 \(\ell=o(n)\) 的原近最优序列，所有兼容外部条件的误差都统一为 \(o(n)\)，但其有效速度尚未知。它不允许把局部边缘的完整泄漏替换为整个联合输入的泄漏。

**二，真实重数跃迁具有量子详细平衡；均匀参考 Petz 回流产生明确的交换噪声。** 设总自旋载体维数 \(d_j=2j+1\)，重数维数 \(m_j\)，则
\[
(Q^h_{k\leftarrow j})^*=\frac{d_k}{d_j}Q^h_{j\leftarrow k},\qquad
\Lambda^h_{j\leftarrow k}=\frac{m_k}{m_j}(\Lambda^h_{k\leftarrow j})^*.
\]
右式是保持均匀重数参考的真实 CPTP Petz 反向。令 \(\mathcal R_s\) 为完整 Bob 到合法 singlet 输入的均匀参考 Petz map，\(\mathcal P_s=\mathcal R_s K_s\)，则
\[
\boxed{\left.\frac{d\mathcal P_s}{ds}\right|_0
=\frac2{n+4}\sum_{i<j}(\operatorname{Ad}_{U_{ij}}-\mathrm{id}),}
\]
\[
\boxed{\|\mathcal P_s-\mathrm{id}-s\mathscr G_n\|_\diamond
\le\frac{45n^2-33n}{16}s^2.}
\]
\(U_{ij}\) 是物理交换在完整 singlet 重数空间上的表示；\(s=-\ln(1-4p/3)\)。它给出真实非交换逻辑噪声的局部几何。误差要求 \(ns\) 足够小；\(\mathcal P_s\) 本身不是有限时间交换半群。实际高秩单错误纠正码进一步校准：均匀参考 Petz 与码参考自适应恢复可能具有不同的一阶 fidelity 损失，不能互相替代。

**三，推进有效增益界不必先控制随噪声变化的最优态族。** 在 \(x=h_4(p)\) 坐标，对固定联合输入定义
\[
f_\tau(x)=\frac{t_{K_{n,p(x)}^{\otimes2}}(\tau)-2a_n(p(x))}{n}.
\]
每个 \(f_\tau\) 都是 4-Lipschitz。若对每个查询点所需的一族固定 \(\varepsilon\)-近最优见证，能独立证明
\[
\sup_{\tau\in W}\int_J[f_\tau(x)]_+dx\le A_n,
\]
则在距离边界为 \(d>0\) 的内部区间，只要 \(A_n\le4d^2\)，
\[
\boxed{\mathcal G_n(p)/n\le\varepsilon/n+2\sqrt{A_n}.}
\]
这项条件性桥梁已经证明；实际衰减的面积预算没有证明。正部不可删除，也没有交换最大值与积分。

## 对核心困难的修正定位

“外部量子记忆难以控制”不是足够精确的表述。上面的泄漏定理已经控制兼容的外部量子条件。局部 reduction 面对的另一块 Bob 输出，是从被共同优化的输入内部产生的因果条件；局部边缘的纯化包括另一块输入，故其泄漏可以广延。

本轮把得分差精确展开为：未被测量记录提取的输入相关、条件环境相关、Bob 保留相干的负项，以及合法局部重优化信用。不能分别把这些量都要求为次线性；它们可以各自广延而在总目标中抵消。详见主控整合和 C 分支的因果分解。

## 两条严格排除的捷径

1. 全输入域的统一 tilted 比较会迫使 \(t\) 凹并把最优点平均到均匀 singlet。实际均匀输入的得分率为 \(1-2h_4(p)+O(\log n/n)\)，它在明确参数区间、明确有限块长就与最大值相差线性规模。故只能考虑受控支持、实际可达族或带重优化信用的比较。
2. 即使绝对得分缺口趋于0，相关 Petz 滤波器的最坏范数仍可指数大。本报告给出实际 \(A_n\otimes A_n\) 中的构造，其得分缺口不超过 \(2/n+3h_2(n^{-2})\)，但
\[
D_{\max}(\tau\Vert\tau_1\otimes\tau_2)\ge2n-O(\log n).
\]
因此不能从近最优性直接支付最坏滤波范数。概率权重、平滑和有符号补偿仍未被排除。

## 文献与验证的归属

本轮查阅量子信道比较、observable shadows、熵增益与恢复、完全熵不等式、量子 Brascamp-Lieb、量子信息 combining、纠缠与经典相关互补、调谐半群，以及对称群 Kronecker 分解的一手材料。报告列明实际读取位置与不能迁移的假设，不声称穷尽文献。

特别区分：近期 entanglement cost 的精确结果不等于本任务 distillation/capacity 的精确结果；完全物理置换不变输入的定理不覆盖任意 singlet 重数输入；已知 Kronecker 公式的引用不算本轮新定理。

三个标准库精确脚本分别检查真实四-qubit矩阵与交换生成元、实际近最优障碍的基础证书、以及完整有限 Kronecker 字符与谱维数。全块长命题由解析证明支持，不由有限数值外推。

## 本轮仍明确开放的三个问题

- 对实际近最优输入，证明有符号因果条件项能够由合法局部重新优化支付，并具有显式可累计误差。
- 得到上述固定见证正部面积的衰减预算，或等价强度的有效噪声缓冲界。
- 将有效 converse 与同一物理模型中的可达结构匹配，识别最终 tight rate。

报告后续依次给出主控整合、四分支完整证明、谱接口、严格近最优滤波障碍、独立审查及一手文献核对。所有未证明的候选界均明确标为开放。


\clearpage

# 主控整合：从外部条件控制到内部因果比较

## M17.1 本轮对原瓶颈的实质性修正

单向、渐近 noisy-EPR 任务和 t=2Ic-S 归约保持不变。第十六轮给完整噪声增量的实际信息 reduction；本轮证明，兼容外部量子条件可直接以全局泄漏预算控制。余下困难不是抽象地“所有量子记忆都不受控”，而是联合编码中产生的内部条件系统，及其相对于合法局部输入的得分。

对任意输入 tau_A 及纯化 CWA，channel Stinespring 后 CWBE 纯。按定义
\[
t_K(A|C)=2S(B|C)-2S(E|C)-S(A|C).
\]
由 S(BC)=S(EW)、S(AC)=S(W)，
\[
S(B|C)-S(A|C)=S(EW)-S(W)=S(E|W).
\]
故
\[
\boxed{t_K(A|C)-S(A|C)=2[S(E|W)-S(E|C)]
=2[I(C:E)-I(W:E)].}
\tag{M17.1}
\]
完整泄漏 ell=I(CW:E) 对各边缘 MI 都给上界，故绝对值<=2ell。这里任何 C 的维数都不进入常数。

## M17.2 加入外部量子信息的精确带符号代价

令 C Y W A 纯，u=I(Y:A|C)。Stinespring 不改变 A 与外部的相关，且 CMI duality 给
\[
v:=u-I(Y:B|C)=I(Y:E|CB)=I(Y:E|W),
\quad e=I(Y:E|C).
\]
若 R=CYW 是完整纯化，则e,v<=ell=I(R:E)；条件 DPI 又给 e,v<=u。展开条件 t，
\[
\boxed{d_K(Y|C):=t_K(A|CY)-t_K(A|C)
=-u+2(e+v).}
\tag{M17.2}
\]
因此0<=d+u<=4ell，且 d<=min(3u,4ell-u)<=3ell。最后一步分u<=ell或u>=ell两种情况即可。A、D给出不同推导；常数校准及完整量词在各分支证明中。

实际 singlet 输入的初始 spin 只有0。利用纯度，
\[
e=u-I(Y:B|W),\qquad v=u-I(Y:B|C),
\]
二者均为原输入到真实输出的条件信息损失。旧 spin 确定，故两条实际核分解没有历史余项：
\[
\boxed{d_{K_p}(Y|C)
=-u+2\mathcal L_{0\to p}(Y|C)+2\mathcal L_{0\to p}(Y|W).}
\tag{M17.3}
\]
对于测量 U->XF，取Y=F、C=X；被丢弃的相干信息不能简单用其无符号大小上界，因为 M17.3 中的 -u 可与两项损失抵消。

## M17.3 为什么全局泄漏控制仍不能直接支付局部比较

设 tau_12 完整纯化为 R，局部真实输出为 B_i E_i。局部边缘 tau_1 的完整纯化是 R A_2。一个独立展开给
\[
\boxed{I(RA_2:E_1)
=I(E_1:E_2)+I(E_1:B_2|B_1)+I(R:E_1|E_2).}
\tag{M17.4}
\]
证明可用第二块 Stinespring 把RA2换为RB2E2，并用全纯态熵互补逐项抵消；A分支A9-A10及D独立审查给完整算式。只有最后一项自动小于全局ell12。前两项主要描述块内/块间可被环境看到的结构，不一定是参考R中的逻辑信息。

原联合近最优输入 ell12=o(n)，所以 M17.1/M17.2 对整个联合信道的外部扩张统一有零 rate 误差；但局部使用它们时，必须使用左端 ell_loc，不能偷换为 ell12。

## M17.4 因果条件、量子相干和局部信用的共同补偿

先把第二块经 K 送到 B2E2，再把 B2 测量为经典记录X，保留其 Stinespring 环境F。全纯化 R A1 X F E2 在第一块处理前为纯态；X A1 边缘是 cq，全纯态本身不必关于X经典。

设 tau_i 为输入边缘，sigma_(1,x) 为测量在 A1 上诱导的合法条件输入，概率为p_x。写
\[
\delta_2=a_n-t_K(\tau_2)\ge0,\qquad
C_X=a_n-\sum_xp_xt_K(\sigma_{1,x})\ge0,
\]
\[
A_X=I(A_1:A_2)-I(A_1:X)=I(A_1:FE_2|X)\ge0.
\tag{M17.5}
\]
完整熵展开给
\[
\boxed{\begin{aligned}
t_{K^{\otimes2}}(\tau)-2a_n
={}&A_X+2I(E_1:E_2|X)-2I(E_1:X|E_2)\\
&-2I(B_1:F|X)-\delta_2-C_X.
\end{aligned}}
\tag{M17.6}
\]
其证明路线是先写
Xi=I(A1:A2)+2I(E1:E2)-2I(B1:B2)，
然后将B2的相关分成X与F，用 I(E1:E2)-I(E1:X)=I(E1:E2|X)-I(E1:X|E2)，以及 ensemble 恒等式替换局部缺口。C17.30-44给全展开并由D独立核对。

条件 DPI 给 I(E1:E2|X)<=I(A1:E2|X)<=A_X，故有有效但一般不tight的
\[
t_{K^{\otimes2}}(\tau)-2a_n\le3A_X-\delta_2-C_X.
\tag{M17.7}
\]
它已经提供一个受限类结论：若在某一联合近最优见证上，可以测量B2使AX次线性，就能控制该处G。但是本轮没有证明所有必要见证都属于该类；严格端点例子显示AX和局部信用可以同时广延。完整M17.6中的负项与信用应保留为主机制，而不是把每个正项分别压到小量。

## M17.5 有限见证正部面积：不要求最优态随噪声闭合

设x=h4(p)，固定tau，f_tau(x)=[t12,p(tau)-2a_n(p)]/n。实际连续性给|f_tau(x)-f_tau(y)|<=4|x-y|。若在查询x0取一个epsilon近最优tau，则f_tau(x0)>=G/n-epsilon/n。

任意4-Lipschitz曲线在高度z处必须包含三角形下界[z-4|x-x0|]_+。当整个三角形位于内部区间，其面积z²/4。因此若同一个固定tau在噪声区间上的正部面积<=A_n，就有G/n<=epsilon/n+2sqrt(A_n)。C分支给出边界、一侧及截断公式。

这避免了把 max与积分交换；也避免先假设最优态平滑依赖p。它仍然需要一个真正的物理面积估计。本轮只有桥梁，尚无衰减预算。

一对固定局部比较态sigma1,sigma2可将f上界为完全物理的三元组得分曲线Theta。有限窗口的Theta变化与三个实际重数损失之差相差至多4log(n/2+1)。从无噪声锚点起则余项精确为0；若局部总熵与联合输入熵匹配，Theta=-2(ell12-ell1-ell2)。这一熵匹配提取是充分而非必要条件，不能把定义一个最小泄漏前沿当成已经控制它。

## M17.6 真正使用实际算子结构的新对象

B 的量子详细平衡给每条重数跃迁的 CPTP 反向。均匀参考下完整 Petz 回流的真实小时间行为为交换共轭跳跃，具有 explicit diamond 误差45n²s²/16。主控结合已知无重数Kronecker公式，将整个算子空间上的谱和均匀输入BKM Hessian按O(n³)个模式对角化。它们都保留完整算子阶，超出只研究spin标量概率。

然而，这个固定参考的局部描述不能代替最优码参考：B给实际高秩码的恢复fidelity对照；A给均匀输入与最大值之间的线性缺口；root给绝对近最优下最坏相关滤波范数的指数障碍。三者共同说明，下一条有效比较须依赖实际态、支持、概率权重或局部重优化补偿。

## M17.7 对最终tight结论的准确含义

沿用 R=lim a_n/n 可得G/n->0，本轮不把这个定性事实算新结果。最终还缺有效r_I(n,eta)或有效正部面积预算A_n。若独立证明b_n(p)<=2a_n(p-eta)+r，并有r<=C n^(1-alpha0)eta^-beta，则连续性和平衡eta给显式幂次G尾；若证明A_n<=C n^-alpha，则得到G<=2sqrt(C)n^(1-alpha/2)。两条物理估计均仍开放。

已有完整融合定理随后把这些尾转换为可认证的有限块rate区间。即便如此，解析tight rate还需匹配可达构造；有限优化区间的存在不等于高效计算，更不等于单字母公式。

本轮没有证明任意剩余项是次线性的有效函数。新增结论的价值在于：把外部条件问题与内部因果问题分开，给出真实反向量子过程、完整算子谱接口和正确的固定输入面积目标，并严格排除几种会损失核心抵消的证明方式。


\clearpage

# A 分支：外部量子条件、内部因果条件与实际重数损失

全部对数以 2 为底。本文中有限恒等式独立从熵展开证明；不将恒等式本身误报为有效容量界。最终 tight rate 与有效 G_n 尾界均未闭合。

## A1. 对象、两种近最优性及经典标签检验

设 K:A\ensuremath{\to}B 为有限维 CPTP 信道，V:A\ensuremath{\to}BE 为真正 Stinespring 等距嵌入，K^c:A\ensuremath{\to}E 为整个互补。对输入 τ_A 和其完整纯化 ψ_RA，令

\[
\ell_K(\tau)=I(R:E),\quad
t_K(\tau)=2S(B)-2S(E)-S(A)=S(A)-2\ell_K(\tau),
\quad a(K)=\max_\tau t_K(\tau).
\tag{A1}
\]

这些定义对 K=K_(n,p) 和 K=K_(n,p)^tensor2 使用不同的完整输入域；后者最大值为 b_n，不能以 a_(2n) 直接替换。

有限 ε-近最优表示 a(K)-t_K(τ)\ensuremath{\le}ε。它不包含未知 Q，也不自动意味着一个显式小泄漏。原渐近近最优序列的 ℓ=o(n) 则依赖此前已建立的操作/极限归约。

对任何 τ=Σ_x r_xσ_x，令 X 为经典标签。对三个熵使用 S(Σrσ)=ΣrS(σ)+χ，逐项得

\[
t_K(\tau)-\sum_xr_xt_K(\sigma_x)
=2I(X:B)-2I(X:E)-I(X:A).
\tag{A2}
\]

因为每个 t_K(σ_x)\ensuremath{\le}a(K)，有限近最优性给出

\[
I(X:A)+2I(X:E)-2I(X:B)\le\varepsilon.
\tag{A3}
\]

A2/A3 是继承 Round13/16 的恒等式，此处重推以核查方向。X 不作为免费发送的物理资源。

## A2. 量子条件得分与纯化对偶 [有限、一般信道]

令 ω_UA 为任意 τ_A 的量子扩张，纯化为 |ψ>_UWA。定义

\[
t_K(A|U)=2S(B|U)-2S(E|U)-S(A|U),
\]
\[
d_K(U)=t_K(A|U)-t_K(\tau)
=I(U:A)+2I(U:E)-2I(U:B).
\tag{A4}
\]

证明 A4：分别代入 S(Z|U)=S(Z)-I(U:Z)，三个条件熵中 S(U) 的系数正确抵消。

V 作用后 U W B E 为纯态，故 S(BU)=S(EW)、S(EU)=S(BW)，输入端 S(AU)=S(W)、S(AW)=S(U)。直接代入：

\[
\begin{aligned}
t_K(A|U)
&=2S(EW)-2S(BW)-S(W)+S(U)\\
&=-t_K(A|W).
\end{aligned}
\tag{A5}
\]

因此
\[
d_K(U)+d_K(W)=-2t_K(\tau).
\tag{A6}
\]

这是一条带符号对偶，不是 d_K(U) 的正性。把两个互补条件系统都替换成同一个经典 ensemble 会丢失这个结构。

**相对于源条件熵的精确偏差。** 主控提出、A 直接熵展开核查：若 C W A 纯，最终 C W B E 纯，则
\[
\begin{aligned}
t_K(A|C)-S(A|C)
&=2[S(EW)-S(BW)-S(W)+S(C)]\\
&=2[I(C:E)-I(W:E)].
\end{aligned}
\tag{A6b}
\]
完整纯化为 CW，所以 I(CW:E)=ℓ。两个互信息均在 [0,ℓ]，故
\[
\boxed{|t_K(A|C)-S(A|C)|\le2\ell.}
\tag{A6c}
\]
C 为空时偏差为-2ℓ，C 为整个纯化时偏差为+2ℓ，常数2尖锐。此式同时控制同一输入的所有外部条件 score，不引入记忆维数或迹距离近似。

## A3. 整体外部量子扩张的无维数泄漏界 [有限、一般信道]

**定理。** 对任意 ω_UA，记 u=I(U:A) 和 ℓ=ℓ_K(τ)，则
\[
0\le I(U:A)-I(U:B)\le\ell,
\qquad I(U:E)\le\min\{u,\ell\},
\tag{A7}
\]
\[
\boxed{d_K(U)\le\min\{3u,\,4\ell-u\}\le3\ell.}
\tag{A8}
\]

**证明。** U W 是 τ 的一个完整纯化，与原 R 差参考等距嵌入，所以 I(UW:E)=ℓ。由输入等距不变性、链式法则和纯态 CMI 对偶，
\[
I(U:A)-I(U:B)=I(U:E|B)=I(U:E|W).
\]
此量非负，且 I(U:E|W)\ensuremath{\le}I(UW:E)=ℓ。另由 E 为 A 的局部信道和丢弃 W 的 DPI，I(U:E)\ensuremath{\le}u、I(U:E)\ensuremath{\le}ℓ。写 l_U=I(U:A)-I(U:B)，则
\[
d_K(U)=-u+2l_U+2I(U:E)\le4\ell-u.
\]
也有 d_K(U)\ensuremath{\le}u+2I(U:E)\ensuremath{\le}3u。若 u\ensuremath{\le}ℓ 用 3u\ensuremath{\le}3ℓ；若 u\ensuremath{\ge}ℓ 用 4ℓ-u\ensuremath{\le}3ℓ，得 A8。□

**一般情形系数 3 尖锐。** 取 A=A_0 A_1，K=R_(A0)\ensuremath{\otimes}id_(A1)，τ=I_(A0)/d\ensuremath{\otimes}τ_(A1)，U 为 A0 的完整纯化，W 为 A1 的完整纯化。环境保留 A0，Bob 的 A0 输出固定，则 u=I(U:E)=ℓ=2log d、I(U:B)=0，从而 d_K(U)=3ℓ。此例不属于实际退极化模型，也不是近最优反例。

**实际结论的作用域。** 对整个原渐近近最优输入，若已知 ℓ=o(n)，则所有外部扩张的正条件得分增益至多 3ℓ=o(n)，即使全态迹距离完全不解耦。这不产生有效收敛速度，也不能用于局部边缘 τ_i，后者的完整参考是 R A_(other)，其泄漏可能广延。

**任意外部量子条件的强化。** D 分支提出、A 独立核查：对任意扩张 ρ_CYA，纯化为 C Y W A，令
\[
u=I(Y:A|C),\quad e=I(Y:E|C),
\quad v=I(Y:A|C)-I(Y:B|C).
\]
等距不变性、链式法则与最终纯态对偶给
\[
v=I(Y:E|CB)=I(Y:E|W)\ge0.
\]
由条件 DPI 和 e,v 分别嵌入全参考环境信息 I(CYW:E)=ℓ，
\[
0\le e,v\le\min\{u,\ell\}.
\]
于是定义 d_K(Y|C)=t_K(A|CY)-t_K(A|C)，有精确式与无维数界
\[
\boxed{d_K(Y|C)=-u+2(e+v)
\le\min\{3u,4\ell-u\}\le3\ell,}
\tag{A8b}
\]
\[
\boxed{0\le d_K(Y|C)+I(Y:A|C)\le4\ell.}
\tag{A8c}
\]
所以当整个输入的泄漏率为零时，增添任意外部量子条件对 tilted 得分的影响，在 rate 层面与对源熵 S(A|C) 的影响一致；并不要求联合态在迹距离上接近乘积。对局部块使用此式时，右端必须是该局部块带完整参考的 ℓ_loc，不能换成联合 ℓ_12。

## A4. 局部边缘的完整参考与内部因果相关 [实际双块]

对纯 ψ_RA1A2 施加两个实际信道，最终 R B1 E1 B2 E2 纯。第 1 块作为单独输入 τ_1 时，其完整参考 R A2 经过第二块等距嵌入后为 R B2 E2。因而

\[
\ell^{loc}_1=I(RB_2E_2:E_1)
=S(E_1)+S(B_1E_1)-S(B_1).
\tag{A9}
\]

另一方面，展开右端三个互信息：
\[
\begin{aligned}
&I(E_1:E_2)+I(E_1:B_2|B_1)+I(R:E_1|E_2)\\
={}&S(E_1)+S(E_2)-S(E_1E_2)\\
&+S(E_1B_1)+S(B_1B_2)-S(B_1)-S(E_1B_1B_2)\\
&+S(RE_2)+S(E_1E_2)-S(E_2)-S(RE_1E_2).
\end{aligned}
\]
纯态性给 S(RE2)=S(E1B1B2)、S(RE1E2)=S(B1B2)，故
\[
\boxed{\ell^{loc}_1
=I(E_1:E_2)+I(E_1:B_2|B_1)+I(R:E_1|E_2).}
\tag{A10}
\]
同理得到第 2 块。末项\ensuremath{\le}ℓ_12=I(R:E1E2)，前两项不由 ℓ_12 单独控制。

**一般信道精确最大点的校准例。** 令每块 A_i=L_iG_i，K_i=id_(Li)\ensuremath{\otimes}R_(Gi)，dim L_i=d、dim G_i=g。单块 t(ρ_LG)=2S(L)-2S(G)-S(LG)\ensuremath{\le}S(L)-S(G)\ensuremath{\le}log d，第一步由 S(LG)\ensuremath{\ge}S(L)-S(G)。故 a=log d，由 I_L/d\ensuremath{\otimes}|0><0|_G 达到。取
\[
\tau_{12}=I_{L_1}/d\otimes I_{L_2}/d\otimes|\Phi_g\rangle\langle\Phi_g|_{G_1G_2}.
\]
整个两块信道同样只传 L1L2，故 b=2log d，且该 τ 正好达到。完整 R 只纯化 L1L2，因此 ℓ_12=0。却有
\[
\ell^{loc}_i=2\log g,\quad t(\tau_i)=\log d-3\log g,
\quad\delta_i=3\log g.
\]
又 c=I(A1:A2)=2log g、ζ=I(E1:E2)=2log g、χ=I(B1:B2)=0，所以 Xi=c-2χ+2ζ=6log g=δ1+δ2，净联合增益为零。

此例说明：即使精确联合最大、全参考泄漏为零，内部相关和局部泄漏也不必小；局部重优化信用可以精确支付它们。它是补偿型不等式的校准，不是实际退极化模型反例。

## A5. 将经典化的有符号余项完全写成实际 Bob 重数损失 [有限、实际模型]

从任意扩张 ω_UA 出发，选择量子到经典测量通道 M:U\ensuremath{\to}X，令 W_M:U\ensuremath{\to}XF 为其 Stinespring 等距嵌入。X A 边缘为经典-量子态；保留 F 时 X 不一定在整个态中经典。再以 W 纯化 X F A，使 |ψ>_XFWA 纯。所有这些寄存器都在 A 的物理信道外部。

定义有符号测量余项
\[
r_p=d_{K_p}(U)-d_{K_p}(X).
\]
由 isometry U≃XF 及链式法则，精确地
\[
\boxed{r_p=I(F:A|X)+2I(F:E_p|X)-2I(F:B_p|X).}
\tag{A11}
\]
由于 XFAW 纯，CMI 对偶给
\[
\alpha:=I(F:A|X)=I(F:A|W)=S(F|X)+S(F|W)\ge0.
\tag{A12}
\]
最终 X F W Bp Ep 亦纯。展开两个 CMI 并用互补熵逐项抵消，得到
\[
I(F:E_p|X)+I(F:B_p|W)=S(F|X)+S(F|W)=\alpha.
\tag{A13}
\]
因此
\[
\boxed{r_p=3\alpha-2I(F:B_p|X)-2I(F:B_p|W).}
\tag{A14}
\]
定义真实 Bob 损失
\[
D_{0p}^{C}=I(F:A|C)-I(F:B_p|C),\quad C=X,W.
\]
则
\[
\boxed{r_p=-\alpha+2(D_{0p}^{X}+D_{0p}^{W}).}
\tag{A15}
\]

现在令 A=A_n 为完整 singlet，K_p=K_(n,p)。Round16 的实际 instrument 定理适用任意外部 X,W,F。对起点 p=0，旧总自旋 J_old=0 确定，历史合并项 I(F:J_old|...) 精确为零。因此
\[
D_{0p}^{C}=\mathcal L_{0\to p}(F|C),\quad C=X,W,
\]
从而得到 **零历史误差的锚定公式**
\[
\boxed{
r_p=-\alpha+2\mathcal L_{0\to p}(F|X)
                 +2\mathcal L_{0\to p}(F|W).
}
\tag{A16}
\]
这是对实际量子重数核的精确 reduction，不使用辅助经典误差标签。它把经典到量子条件的差额定位为：两个互补外部条件下的实际重数损失，相对于输入条件相关 α 的平衡。

若 τ 为有限 ε-近最优，则 A3 适用测量标签 X：
\[
\boxed{d_{K_p}(U)\le\varepsilon-\alpha
+2\mathcal L_{0\to p}(F|X)+2\mathcal L_{0\to p}(F|W).}
\tag{A17}
\]
要从此得到有用 quantum-conditioned 比较，需要证明两个损失之和\ensuremath{\le}α/2加上可支付的局部重优化信用/显式余项；该补偿不等式尚未证明。

对一般有限 p<q，A14 给
\[
r_q-r_p=2\{D_{pq}^{X}+D_{pq}^{W}\}\ge0.
\tag{A18}
\]
套 Round16 单完整区间定理，d_n=log2(n/2+1)，有
\[
2(\mathcal L_{p\to q}^{X}+\mathcal L_{p\to q}^{W})
\le r_q-r_p
\le2(\mathcal L_{p\to q}^{X}+\mathcal L_{p\to q}^{W})+4d_n.
\tag{A19}
\]
没有对本块环境做旋转不变假设；环境项由纯化对偶转成 Bob 项后才使用实际核定理。

**泄漏控制与符号校准。** 由 A13 和对称式，D_0p^X=I(F:E_p|W)、D_0p^W=I(F:E_p|X)。二者均\ensuremath{\le}min{α,ℓ}，所以
\[
r_p\le-\alpha+4\min\{\alpha,\ell\}\le3\ell.
\tag{A20}
\]
对 U=完整纯化 R，采用 Schmidt 基复制测量，W 平凡，α=Sτ。测量条件输入纯，故 A2 给 d(X)=-tτ；纯态互补直接给 d(U)=-2tτ，因此 r_p=-tτ。故在正的广延得分输入上，有符号余项可以为负广延量，即使 α 广延。不能要求每个扩张的 α=o(n) 来证明所需结论。

**统一写法。** A16 不只适用于测量余项。对任意纯化 C Y W A，u=I(Y:A|C)=I(Y:A|W)，同样的纯态熵展开给
\[
\boxed{d_{K_p}(Y|C)=3u-2I(Y:B_p|C)-2I(Y:B_p|W)
=-u+2\mathcal L_{0\to p}(Y|C)+2\mathcal L_{0\to p}(Y|W).}
\tag{A20b}
\]
两损失分别等于 e,v，均\ensuremath{\le}min{u,ℓ}，复得 A8b。测量经典化的余项只是 Y=F、C=X 的情形。这一写法将“量子条件得分如何偏离源条件熵”与两个互补记忆下的真实重数信息流直接对应，零历史误差仍依赖原始 singlet 起点。

## A6. 实际全输入域的统一 tilted 条件序为何过强

本节给实际 K_(n,p) 的全域方法障碍，而非近最优类反例。

令 d_n=dim A_n=Cat_(n/2)，ω_n=I_(A_n)/d_n，q_n=n-log d_n。物理输入 ρ_n=V_nω_nV_n† 满足
\[
D(\rho_n\Vert I/2^n)=q_n.
\]
对标准 Pauli 互补，完全混合物理输入的环境输出是 ζ_p=diag(w_p^tensor n)，且任何输入的该环境对角均为 w_p^tensor n。令
\[
D_B=D(K_p\omega_n\Vert I/2^n)=n-S(B),
\quad D_E=D(K_p^c\omega_n\Vert\zeta_p)=nh_4(p)-S(E),
\]
其中 h_4(p)=h_2(p)+p log 3。DPI 给 0\ensuremath{\le}D_B,D_E\ensuremath{\le}q_n。代入得精确式
\[
t_{n,p}(\omega_n)=n[1-2h_4(p)]+q_n-2D_B+2D_E,
\]
故
\[
\boxed{
n[1-2h_4(p)]-q_n\le t_{n,p}(\omega_n)
\le n[1-2h_4(p)]+3q_n.
}
\tag{A21}
\]
由 central binomial coefficient 是 n+1 个二项式系数中的最大者，binom(n,n/2)\ensuremath{\ge}2^n/(n+1)，故
\[
q_n\le\log[(n+1)(n/2+1)]\le2\log(n+1).
\tag{A22}
\]

S_n 在完整 singlet 重数 A_n 上为不可约 Specht 表示；这是 Schur-Weyl 双中心化分解的标准内容。因而任意输入的置换平均为 ω_n。实际物理 Pauli 噪声置换协变，故置换不改变 t。

若 t_K 在全域凹，则对任意最大点 τ_* 的有限置换 orbit ensemble，
t_K(ω_n)\ensuremath{\ge}average t_K(U_πτ_*U_π†)=a_n。
所以平坦态必须最优。

更一般地，若要求所有 τ、其所有经典 ensemble 都满足 dτ(X)\ensuremath{\le}r_n，则对最大点的 orbit ensemble，其平均 ω_n 上由 A2 得
\[
\boxed{r_n\ge a_n-t_{n,p}(\omega_n).}
\tag{A23}
\]

**全有限、统一参数区间证书。** 取 p\ensuremath{\in}[1/8,1/4)。因为 h_4 单调增加，而
\[
h_4(1/8)=3/8+(7/8)\log(8/7)+(1/8)\log3>39/64,
\]
其中 ln(8/7)\ensuremath{\ge}1/8、ln2<1、log3>1，故 2h_4(p)-1>7/32。由 A21/A22，
\[
t_{n,p}(\omega_n)<-(7/32)n+6\log(n+1).
\tag{A24}
\]
函数 log(n+1)/n 严格递减，n=256 时 6log257<54<56=(7/32)256。因此对所有偶数 n\ensuremath{\ge}256、所有 p\ensuremath{\in}[1/8,1/4)，平坦态得分严格为负。纯输入 t=0，故
\[
\boxed{a_n-t_{n,p}(\omega_n)>(7/32)n-6\log(n+1)>0.}
\tag{A25}
\]
因此覆盖全部输入的 dτ(U)\ensuremath{\le}o(n) 比较甚至在经典 U=X 上就失败，且有显式线性障碍。这个平均态 ω_n 不是近最优输入，所以不否定近最优支持或实际可达条件族的补偿比较。

**低噪声的定性补充。** A21 给平坦率极限 1-2h_4(p)。继承 a_n/n\ensuremath{\to}Q(N_p)，并引用已知 coding lower bound Q(N_p)\ensuremath{\ge}max{0,1-h_4(p)}，则
\[
\liminf_n\frac{a_n-t_{n,p}(\omega_n)}n
\ge\max\{0,1-h_4(p)\}-(1-2h_4(p))>0
\tag{A26}
\]
对所有 p>0 成立。A26 依赖继承操作极限和已知编码定理，没有有效起始 n，不当作本轮有效增益尾。A25 则是独立的全有限显式障碍。

## A7. 一手文献中的 signed-shadow 证书与本问题的接口

已读 Zhu-Wang arXiv:2607.24693v3，5 Oct 2026，现题 Quantum incapacity from observable shadows。通用充分条件是：同输入信道 M:A\ensuremath{\to}E、N:A\ensuremath{\to}B 存在一个固定的复线性、保持伴随映射 J:L(B)\ensuremath{\to}L(E)，满足 J†M=N，且外层映射
\[
\Delta_J(\rho)=L_{N\rho}-J^\dagger L_{M\rho}J,
\quad L_\theta(X)=\theta X,
\]
作为 A\ensuremath{\to}L(HS(B)) 的映射是 CP。Proposition S4 将其等价于任意量子参考下的方差收缩；Theorem S5/Lemma S6 转成全参考、全 faithful 输入的 BKM 比较；Lemma S2 用仿射路径积分转成 reference-complete 相对熵序；Lemma S7 处理输出支撑。该一般定理不是只对 qutrit，但 rank-three 因子分解是其特定 qutrit 例子的证书。

可将当前 tilted 比较写成一对合法 flagged 信道。选择固定 replacement R_ω，并令
\[
M_K=(2/3)K\oplus(1/3)R_\omega,
\quad N_K=(1/3)id_A\oplus(2/3)K^c.
\tag{A27}
\]
由于旗标概率与输入无关，对任意参考 U，
\[
I(U:M_K(A))=(2/3)I(U:B),
\quad I(U:N_K(A))=(1/3)I(U:A)+(2/3)I(U:E).
\]
所以若 M_K \ensuremath{\succeq}_cRE N_K，则 d_K(U)\ensuremath{\le}0 对全部输入和扩张成立。对任意参考输入对 ρ_UA,σ_UA，其精确 RE 差是
\[
3[D(M_K\rho\Vert M_K\sigma)-D(N_K\rho\Vert N_K\sigma)]
=2D(K\rho\Vert K\sigma)+D(\rho_U\Vert\sigma_U)
-D(\rho\Vert\sigma)-2D(K^c\rho\Vert K^c\sigma).
\tag{A28}
\]
注意 reference marginal 的 D(ρ_U||σ_U) 项，不能丢掉。无参考、固定参考 τ 的 Hessian 恰是 2g_K-g_A-2g_E，与最大点必要条件相接，但后者只在一个输入参考、无放大、支撑内成立，不能替代该文要求的全部量词。

A25/A26 进一步说明：在实际大块 K_n 的整个输入域上，不能期待这种精确全域证书或次线性误差版本。可探索的是最大支持、近最优可达方向或带显式补偿的较弱证书；这些仍未建立。

**归一化方向不能严格收缩。** 若 source M、target N 的输出支撑已压缩为 faithful，shadow 的目标恒等可观测量 I_B 方差为零。无偏和方差收缩强制 J(I_B)=I_E。因此
\[
\Delta_J(\tau)|I_B\rangle\!\rangle
=|N\tau-J^\dagger(M\tau)\rangle\!\rangle=0.
\]
不能在整个 HS 空间上要求 J† L_(Mτ)J\ensuremath{\le}c L_(Nτ)、c<1：取 I_B 的二次型即 1\ensuremath{\le}c。严格系数只能作用于正确中心化的方向，或采用 A27 这样归一化一致的 flagged 比较。不能遗漏恒等方向后仍声称外层 CP 全域严格收缩。

## A8. 有限近最优性同时约束整个反向噪声区间 [Q-free]

固定输入 τ 及其任意一个 ensemble，X 为该经典标签。令 0\ensuremath{\le}u\ensuremath{\le}v<3/4，Bob 有真实退化 K_v=D_h K_u，完整互补在逆向有真实后处理 K_u^c=T K_v^c（由连接 Stinespring 并丢弃新 bath 得到，差等距嵌入不影响信息）。因此
\[
I(X:B_v)\le I(X:B_u),\quad I(X:E_v)\ge I(X:E_u),
\]
即
\[
d_{K_u}(X)\le d_{K_v}(X).
\tag{A29}
\]
所以若 τ 在 p 为有限 ε-近最优，则
\[
\boxed{d_{K_u}(X)\le\varepsilon\quad
\text{对所有 }0\le u\le p\text{ 及所有 }\tau\text{ 的 ensemble}.}
\tag{A30}
\]
它没有断言 τ 在较低噪声处近最优。

为把这个约束接到实际核，令 |ψ>_XWA 为该 cq 扩张的一个纯化。X A 边缘经典，整个 XWA 不必对 X 对角。输入纯态 CMI 对偶给
\[
I(X:A|W)=I(X:A)=:\chi_A.
\]
最终 X W B_u E_u 纯，展开熵得
\[
I(X:E_u)+I(X:B_u|W)=\chi_A.
\]
故
\[
d_{K_u}(X)=-\chi_A
+2\{I(X:A)-I(X:B_u)\}
+2\{I(X:A|W)-I(X:B_u|W)\}.
\]
对完整 singlet 采用确定旧自旋 0 的锚定实际增量，有零历史误差：
\[
\boxed{
\mathcal L_{0\to u}(X|\varnothing)
+\mathcal L_{0\to u}(X|W)
\le\frac{\chi_A+\varepsilon}{2},
\qquad0\le u\le p.
}
\tag{A31}
\]
这是一组使用同一输入、同一 ensemble 的真实核累计预算，完整保留 W 的量子性。它可用于检验固定 witness 的噪声轨迹，而不交换 max 与积分。量子标签 U 的对应预算或局部重优化补偿仍待证明。

等价地，定义上凹包接触缺口
\[
\mathcal C_u(\tau)=\sup_{\tau=\sum r_x\sigma_x}
\left[\sum_xr_xt_{K_u}(\sigma_x)-t_{K_u}(\tau)\right].
\]
由单点 ensemble 它非负；A29 说明它随噪声不减；A30 说明近最优 τ 满足整个区间 \(\mathcal C_u(\tau)\le\varepsilon\)。此定义仅组织已有有限限制，不作为已得到有效容量界的新量。

## A9. 对本轮主桥梁的具体结论

1. 整个输入的外部量子扩张可由 3ℓ 控制；原近最优 ℓ=o(n) 已给定性信息控制。这不需要迹距离解耦。
2. 内部 reduction 将另一块输出用作局部条件时，完整参考扩大，A10 中内部两项可能广延；这才是剩余因果接口。
3. 经典到量子差额可由 A16 精确定位到两个互补外部条件下的实际重数损失，起点0时零历史误差。负的输入相关项必须保留。
4. 全域 complete/t-concavity 路线有实际有限线性障碍 A25；必须保留近最优性、最大支持或合法局部重优化补偿。
5. A31 将有限近最优的全部经典 ensemble 检验写成整个反向噪声区间上的实际核累计预算。它没有把局部边缘当成近最优，也没有交换优化与积分。
6. 尚缺一个能支付内部重数条件损失的有效补偿不等式。C 的 fixed-witness positive-excursion 接口允许只控制固定近最优 witness 的有限噪声区域，不必先证明全输入 complete order；本分支未证明该 excursion 的有效面积界。

本文没有给出 r_I(n,η) 的次线性显式上界，也没有缩小最终容量数值区间。

## A10. 一个可直接验收的条件信息证书接口 [充分条件，实际证书未构造]

本节把文献的 signed-shadow 定理转为当前 weighted 条件量的一个明确充分条件。它不是新的实际通道序断言。

对任意有限维 K:A\ensuremath{\to}B，定义 A27 的合法 flagged 信道 M_K,N_K。对 c\ensuremath{\ge}1，再令
\[
N_{K,c}=c^{-1}N_K\oplus(1-c^{-1})R_{\omega_0}.
\tag{A32}
\]
所有旗标的概率均与输入无关，replacement 的固定输出可以取一维。

**充分证书。** 若存在固定的复线性保持伴随映射 J 从 N_(K,c) 的可观测量空间到 M_K 的可观测量空间，满足
\[
J^\dagger M_K=N_{K,c},\quad
\tau\longmapsto L_{N_{K,c}(\tau)}-J^\dagger L_{M_K(\tau)}J\ \text{为外层CP映射},
\tag{A33}
\]
则对任意输入扩张 ρ_YCA、任意外部量子系统 C,Y，
\[
\boxed{
I(Y:A|C)+2I(Y:E|C)\le2c I(Y:B|C),
}
\tag{A34}
\]
从而
\[
\boxed{I(Y:A|C)+2I(Y:E|C)-2I(Y:B|C)
\le4(c-1)\log\dim A.}
\tag{A35}
\]

**证明。** 由文献中的 PropositionS4、TheoremS5/LemmaS7、LemmaS2，A33 给 M_K\ensuremath{\succeq}_cRE N_(K,c)。将全参考 RE 比较应用于支持相容输入对
\[
\rho_{YCA},\quad \rho_Y\otimes\rho_{CA},
\]
参考取 YC，可得 I(Y:C M_K(A))\ensuremath{\ge}I(Y:C N_(K,c)(A))。这些互信息的支撑条件自动成立：任意双系统态支撑于其两个边缘支撑的张量积。

输入无关的 direct-sum 旗标满足精确平均公式，且 replacement 的条件 MI 为零，故
\[
I(Y:C M_K(A))=I(Y:C)+(2/3)I(Y:B|C),
\]
\[
I(Y:C N_{K,c}(A))
=I(Y:C)+(1/(3c))I(Y:A|C)+(2/(3c))I(Y:E|C).
\]
同一个 I(Y:C) 精确抵消，得 A34。再减 2I(Y:B|C)，并用条件 DPI 与有限维 CMI 界
\[
I(Y:B|C)\le I(Y:A|C)\le2\log\dim A,
\]
得 A35。□

**为何采用 erasure 旗标而不是直接给 BKM 比较乘 c。** 只有 D_M\ensuremath{\ge}c^(-1)D_N 的乘法比较时，应用上述输入对后会得到一个额外的 -(1-1/c)I(Y:C) 项。对任意外部记忆，该共同参考相关可任意大；A32 将 reference-only 部分以相同归一化保留，使其恰好抵消。这里不是给物理 LOCC 协议免费分支信息，而是用虚拟 flagged 信道的精确熵恒等式证明实际 K 输出的不等式。

**固定信道对的有限 SDP 形式。** 对 source M:A\ensuremath{\to}S、target N:A\ensuremath{\to}T，令 H_S=L(S)、H_T=L(T) 为 Hilbert-Schmidt 空间。外层 maps τ\ensuremath{\to}L_(Mτ)、τ\ensuremath{\to}L_(Nτ) 本身 CP：在标准列向量化下 vec(θX)=(I\ensuremath{\otimes}θ)vec(X)，故其 Choi 矩阵是 channel Choi 与恒等的张量积（差固定排列）。记它们的 Choi 为 C_M^L,C_N^L，令 D_J=I_A\ensuremath{\otimes}J，Q=(C_M^L)^(1/2)。则外层CP条件等价于
\[
C_N^L-D_J^\dagger C_M^L D_J\succeq0,
\]
又由恒等下角块的 Schur 补，等价于线性矩阵不等式
\[
\boxed{
\begin{pmatrix}
C_N^L&D_J^\dagger Q\\
Q D_J&I
\end{pmatrix}\succeq0.
}
\tag{A36}
\]
复线性保持伴随、J†M=N 都是 J 的实线性约束，因此对固定 M,N 这是一个有限 SDP 可行性证书问题。它的矩阵规模仍可指数大；这是比较证书的 SDP，绝不是非凸 t 最大化已变为 SDP。

可对候选最大支持 P 限制 K 的输入后尝试 A33/A36；若对实际全部需要的输入有 c-1 的显式小上界，则 A35 给全外部量子条件一致的误差。当前尚未构造这种实际近最优/支持证书，也未证明它支付局部重优化。A25 说明，在完整 A_n 全域上不能以 c\ensuremath{\to}1 来绕过线性障碍；证书不可行也只否定这个充分路线，不等于否定 tight bound。

更定量地，在完整 A_n 全域把 A34 应用于最大点置换 orbit 的经典 ensemble，d(X)=a_n-t(ω_n)，且 I(X:B)\ensuremath{\le}I(X:A)\ensuremath{\le}log d_n。因此任何这样的全域证书都必须满足
\[
\boxed{c-1\ge\frac{a_n-t(\omega_n)}{2\log d_n}.}
\tag{A37}
\]
对 A25 的显式区间和 n，右端至少大于 \([7n/32-6\log(n+1)]/(2n)\)。这为实际证书搜索提供一个不能越过的校准，而不是把证书参数趋于1当作无条件合理的目标。

**已知 erasure 信道的精确校准（不属于实际退极化模型）。** 取 K_ε(ρ)=(1-ε)ρ\ensuremath{\oplus}ε|e><e|、K_ε^c(ρ)=ερ\ensuremath{\oplus}(1-ε)|e'><e'|。对任意外部 Y,C，记 u=I(Y:A|C)，输入无关旗标使
\[
I(Y:B|C)=(1-\epsilon)u,\quad I(Y:E|C)=\epsilon u,
\quad d_K(Y|C)=(4\epsilon-1)u.
\]
M_K 是总未擦除概率 2(1-ε)/3 的带细分旗标 erasure；N_(K,c) 的总未擦除概率为 (1+2ε)/(3c)。当 ε<1 时，通过对 source 未擦除分支继续擦除并重新分配输入无关旗标，可以物理退化到 target，当且仅当
\[
c\ge c_*(\epsilon):=\max\{1,(1+2\epsilon)/(2-2\epsilon)\}.
\tag{A38}
\]
充分性是这个显式 CPTP 退化，J=D† 即满足 shadow；必要性由 A34 对任意 u>0 的输入直接给出。于是 ε\ensuremath{\le}1/4 时 c=1，恢复 d\ensuremath{\le}0 与 t_K(τ)=(1-4ε)Sτ；ε>1/4 时，全域需要固定正 slack，而最优输入为纯态，限制到其一维支持则 c=1 平凡成立。这个校准同时核查了 flagged 比例、c 的位置及“全域”和“最大支持”之间的区别，不能作为退极化 K_n 的证书。


\clearpage

# B：真实重数信道的量子反向过程与条件熵耗散

本文始终采用 Round17 TARGET.md 的实际退极化模型、完整 singlet 输入和真实完整参考。全部对数以 2 为底。以下 K1-K8 为本轮对实际通道独立推导的结构；其中用到的熵增益-伴随恢复不等式是已知结果，见 Buscemi-Das-Wilde, arXiv:1601.01207v3, Theorem 1 / Corollary 2，本文给出所需有限维证明与维数修正，不声称该一般不等式是新发现。最终有效 G_n 上界仍未证明。

## K1. 对象与嵌入

写 n 个物理 qubit 的 Schur 分解为
\[
\mathcal H_n=\bigoplus_{j=0}^{n/2}H_j\otimes M_j,
\quad d_j=\dim H_j=2j+1,\quad m_j=\dim M_j.
\tag{K1}
\]
Pi_j 是对应正交投影。物理噪声时间 h 的通道为 T_h=D_h^{tensor n}，D_h=e^{-h}id+(1-e^{-h})T，T(X)=Tr(X)I_2/2。T_h 保迹、保幺、完全正，并对通常 Hilbert-Schmidt 内积自伴。

重数密度矩阵的 trace-preserving 物理嵌入为
\[
\iota_j(X)=I_{H_j}/d_j\otimes X.
\]
实际重数 CP map 为
\[
Q^h_{k\leftarrow j}(X)=\operatorname{Tr}_{H_k}
\left[\Pi_kT_h(\iota_jX)\Pi_k\right].
\tag{K2}
\]
Round16 已证明 Tr Q^h_{k<-j}(X)=beta_{k|j}(h)Tr X；当 beta>0 时 Lambda^h_{k<-j}=Q/beta 为 CPTP。本文每次都保留完整矩阵 M_j，绝不只研究其 trace。

## K2. 有限步量子详细平衡：维数因子必须保留

对任意 X in B(M_j)、Y in B(M_k)，使用物理 T_h 的自伴性，
\[
\begin{aligned}
\operatorname{Tr}[Y^*Q_{k\leftarrow j}(X)]
&=d_j^{-1}\operatorname{Tr}_{\mathcal H_n}
[(I_{H_k}\otimes Y^*)\Pi_kT_h(\Pi_j(I_{H_j}\otimes X)\Pi_j)]\\
&=d_j^{-1}\operatorname{Tr}_{\mathcal H_n}
[\Pi_jT_h(\Pi_k(I_{H_k}\otimes Y^*)\Pi_k)\Pi_j(I_{H_j}\otimes X)]\\
&=\frac{d_k}{d_j}\operatorname{Tr}[Q_{j\leftarrow k}(Y)^*X].
\end{aligned}
\]
故通常矩阵 trace 下的伴随满足
\[
\boxed{(Q^h_{k\leftarrow j})^*=\frac{d_k}{d_j}Q^h_{j\leftarrow k}.}
\tag{K3}
\]
输入 I_{M_j} 在 S_n 下不变，Q 协变，且 M_k 上的 S_n 表示不可约。因此 Q_{k<-j}(I_{M_j}) 为 I_{M_k} 的标量倍；取 trace 得
\[
Q_{k\leftarrow j}(I_{M_j})
=\beta_{k|j}\frac{m_j}{m_k}I_{M_k}.
\tag{K4}
\]
设 omega_j=I_{M_j}/m_j，则
\[
\boxed{\Lambda_{k\leftarrow j}(\omega_j)=\omega_k.}
\tag{K5}
\]
将 K3 作用于 I_{M_k} 再用 trace effect，得到
\[
\beta_{k|j}d_jm_j=\beta_{j|k}d_km_k.
\tag{K6}
\]
特别 beta_{k|j}>0 iff beta_{j|k}>0。归一化 K3 并代入 K6，得
\[
\boxed{\Lambda^h_{j\leftarrow k}
=\frac{m_k}{m_j}(\Lambda^h_{k\leftarrow j})^*.}
\tag{K7}
\]
右端正是 Lambda_{k<-j} 相对于 omega_j 的 Petz 反向信道：
\[
\omega_j^{1/2}\Lambda_{k\leftarrow j}^*
(\omega_k^{-1/2}X\omega_k^{-1/2})\omega_j^{1/2}
=\frac{m_k}{m_j}\Lambda_{k\leftarrow j}^*(X).
\]
这里“反向”不表示逆映射；正反向复合一般仍会丢失信息。K7 给出实际跨重数通道的量子详细平衡，比仅有经典 spin detailed balance 更强。

## K3. 完整 direct-sum 量子过程的 Petz 反向就是自身

在代数 A=direct_sum_j B(M_j) 上，把 Q_h 看作保迹 CP map，(Q_h X)_k=sum_j Q^h_{k<-j}(X_j)。其 faithful stationary density 为
\[
\Omega=\bigoplus_j \frac{d_j}{2^n}I_{M_j}
=\bigoplus_j\pi_j\omega_j,\quad
\pi_j=\frac{d_jm_j}{2^n}.
\tag{K8}
\]
物理 T_h 保幺给 Q_h(Omega)=Omega。对任意 block density X，Petz map 的第 j 块为
\[
\begin{aligned}
(R_\Omega X)_j
&=\frac{d_j}{2^n}\sum_k(Q_{k\leftarrow j})^*
\left(\frac{2^n}{d_k}X_k\right)\\
&=\sum_k Q_{j\leftarrow k}(X_k)=(Q_hX)_j.
\end{aligned}
\tag{K9}
\]
所以 Q_h 是其 stationary reference 下自身的 Petz reverse。这是矩阵值过程的可逆性，不会把 M_j 经典化。对任意外部 Z 的 amplification 仍成立。

## K4. 分支完整熵耗散与严格的伴随恢复界

取任意外部量子系统 Z，rho in S(Z tensor M_j)，sigma=(id_Z tensor Lambda_{k<-j})(rho)。Z 的边缘保持不变。定义
\[
\begin{aligned}
\mathcal E^Z_{kj}(\rho)
&=D(\rho\Vert\rho_Z\otimes\omega_j)
-D(\sigma\Vert\rho_Z\otimes\omega_k)\\
&=\log\frac{m_j}{m_k}+S(M_k|Z)_\sigma-S(M_j|Z)_\rho.
\end{aligned}
\tag{K10}
\]
K5 与相对熵 DPI 立即给 E^Z>=0。设 R=Lambda_{j<-k}=(m_k/m_j)Lambda^*。完整 Jensen 给
\[
\log[(id_Z\otimes\Lambda^*)(\sigma)]
\succeq(id_Z\otimes\Lambda^*)(\log\sigma),
\]
因为 Lambda^* 是 unital CP。于是
\[
\begin{aligned}
D(\rho\Vert(id_Z\otimes R)(\sigma))
&=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}\rho\log[(id\otimes\Lambda^*)\sigma]
-\log\frac{m_k}{m_j}\\
&\le -S(\rho)+S(\sigma)+\log\frac{m_j}{m_k}
=\mathcal E^Z_{kj}(\rho).
\end{aligned}
\]
因此
\[
\boxed{\mathcal E^Z_{kj}(\rho)
\ge D\!\left(\rho\middle\Vert
(id_Z\otimes\Lambda_{j\leftarrow k}\Lambda_{k\leftarrow j})(\rho)\right).}
\tag{K11}
\]
奇异态用 sigma+epsilon I 的 operator Jensen 后取 epsilon down0；若右端 support 缺失则由下半连续性解释为 infinity，K10 有限时 K11 同时排除此情况。rho_Z 的支撑也可先限制。所有维数因素均显式；任意 Z 维数不进入常数。

K11 是已知 entropy gain/adjoint remainder 的实际归一化分支版本，不能把一般 Jensen 不等式算作本轮新文献定理。

## K5. 条件互信息损失是两种完整耗散之差

取 rho_CYM_j。写 rho_CM_j 为其 Y partial trace；对同一 Lambda 定义
\[
L_{kj}(Y|C)
=I(Y:M_j|C)_\rho-I(Y:M_k|C)_\sigma.
\]
将 K10 的两条条件熵式相减，维数修正精确抵消：
\[
\boxed{L_{kj}(Y|C)
=\mathcal E^{CY}_{kj}(\rho_{CYM_j})
-\mathcal E^C_{kj}(\rho_{CM_j})\ge0.}
\tag{K12}
\]
因此 K11 只推出
\[
\boxed{
D(\rho_{CYM_j}\Vert(id_{CY}\otimes R\Lambda)\rho_{CYM_j})
\le L_{kj}(Y|C)+\mathcal E^C_{kj}(\rho_{CM_j}).}
\tag{K13}
\]
背景耗散 E^C 不能丢弃。两项分别有下界，不意味着其差大于两个下界之差。对实际 nearoptimal-window 的应用，正是这个背景抵消问题仍需额外物理不等式；从完整 CLSI、spectral gap 或 Petz 恢复直接跳到条件损失界是不合法的。

## K6. 一次完整增噪的三项非负熵流分解

本节取实际 singlet 输出的联合态
\[
\rho_{ZB}=\bigoplus_j\gamma_j\frac{I_{H_j}}{d_j}\otimes\rho^j_{ZM_j},
\qquad\rho_Z^j=\rho_Z.
\tag{K14}
\]
记 p_{jk}=gamma_j beta_{k|j}，gamma'_k=sum_j p_{jk}；保留旧标签 J 的中间态为
\[
\widetilde\rho_{ZJKM}
=\bigoplus_{j,k}p_{jk}(id_Z\otimes\Lambda_{k\leftarrow j})(\rho^j).
\]
J,K 与 Z 独立（可由各 branch TP 直接检验）。输出 B' 恢复 carrier 后为实际 T_h(rho)。直接写条件熵，
\[
S(B|Z)=H(\gamma)+\sum_j\gamma_j[\log d_j+S(M_j|Z)_{\rho^j}],
\]
\[
S(B'|Z)=H(\gamma')+\sum_{j,k}p_{jk}[\log d_k+S(M_k|Z)_{\sigma^{jk}}]
+I(J:ZM\mid K)_{\widetilde\rho}.
\]
第二式用条件 ensemble entropy 的 Holevo 恒等式；J 与 ZK 独立，所以 I(J:ZM|K)=I(J:M|ZK)。两式相减、插入 K10，得到
\[
\boxed{\begin{aligned}
S(B'|Z)-S(B|Z)
={}&D(\gamma\Vert\pi)-D(\gamma'\Vert\pi)\\
&+\sum_{j,k}p_{jk}\mathcal E^Z_{kj}(\rho^j)
+I(J:ZM\mid K)_{\widetilde\rho}.
\end{aligned}}
\tag{K15}
\]
其中 pi 为 K8 的 stationary spin law。核对纯标量部分：
\[
D(\gamma\Vert\pi)-D(\gamma'\Vert\pi)
=H(\gamma')-H(\gamma)+\sum_{j,k}p_{jk}\log\frac{d_km_k}{d_jm_j}.
\]
再与 E^Z 中 log(m_j/m_k) 相加，恰给 carrier log(d_k/d_j)。K15 的三个项全部非负：第一项为 classical beta 的 DPI，第二项逐支使用 K5，第三项为 CMI。历史项上界为 H(J|K)<=log(n/2+1)。

在 K15 分别取 Z=CY 与 Z=C，再相减，第一项完全抵消，第二项给 K12 的平均，第三项之差由链式法则给 I(Y:J|CKM)。因此独立恢复 Round16 完整信息 reduction：
\[
\Delta_h I(Y:B|C)=\sum_{j,k}p_{jk}L_{kj}(Y|C)+I(Y:J|CKM).
\tag{K16}
\]
这精确展示了：经典 spin 耗散不承担条件信息差的主导项；条件信息取决于量子耗散在两个不同外部记忆下的差。

## K7. 静态实际 K_(n,p) 的合法 Petz 回流到 singlet 输入

令 A_n=M_0，omega_0=I/m_0，Phi_j=Lambda^s_{j<-0}，gamma_j=beta_{j|0}(s)，s=s(p)。定义完整 Bob 上的 map
\[
\boxed{\mathcal R_{n,p}(X)
=\sum_{j:\gamma_j>0}\Lambda^s_{0\leftarrow j}
\left(\operatorname{Tr}_{H_j}[\Pi_jX\Pi_j]\right).}
\tag{K17}
\]
对 0<p<3/4，beta 的 irreducibility 给全部 gamma_j>0。投影、partial trace、各 Lambda_reverse 都为 CP，且各项 trace 之和为 Tr X，所以 R 为真正 CPTP，输出是合法 A_n 态。它无需 postselection，也没有把一个 branch flag 作为免费额外资源。

由 K5，
\[
K_{n,p}(\omega_0)=\bigoplus_j\gamma_j\frac{I_{H_j}}{d_j}\otimes\omega_j.
\]
把此状态代入 Petz 公式，利用 K7 与 K 的 block range，可直接算得 K17 正是 K 相对于 omega_0 的 Petz map。对任意 rho_ZA，定义
\[
\mathcal E^Z_{n,p}
=D(\rho_{ZA}\Vert\rho_Z\otimes\omega_0)
-D((id\otimes K)\rho\Vert\rho_Z\otimes K\omega_0).
\]
direct-sum 相对熵给
\[
\mathcal E^Z_{n,p}=\sum_j\gamma_j\mathcal E^Z_{j0}(\rho).
\]
逐 branch 使用 K11，再对第二个相对熵参数用联合凸性，得
\[
\boxed{\mathcal E^Z_{n,p}
\ge D(\rho_{ZA}\Vert(id_Z\otimes\mathcal R_{n,p}K_{n,p})\rho_{ZA}).}
\tag{K18}
\]
P=R K 是合法、保幺、通常 HS 自伴且 positive-semidefinite 的 A_n 信道，因为
\[
P=\sum_j\gamma_j\frac{m_j}{m_0}\Phi_j^*\Phi_j,
\quad\operatorname{Tr}X^*P(X)
=\sum_j\gamma_j\frac{m_j}{m_0}\|\Phi_j(X)\|_2^2\ge0.
\tag{K19}
\]
因此 sigma_i=P(tau_i) 是可供局部重优化检验的一个完全合法的比较输入。然而尚未证明这些特定 sigma_i 的得分足以支付 joint gain；P 也可能离开原最优态的 support，因此不能无条件将它代入 fixed-support KKT 不等式。

## K8. 纯化测量余项的两记忆精确式：从 singlet 出发无历史代价

令 psi_XFWA 为纯态，A 属于完整 singlet A_n。X 可以是某个测量在指定基中的记录寄存器，F 是保留的测量环境，W 是剩余纯化；公式只要求所写全态纯。在此纯化态中不能同时假设整个 XFWA 关于 X 已去相干；当 F 保留 outcome copy 时 XA 边缘可以是 cq。若只给出去相干后的态，必须先补全纯化后再使用下述 duality。记
\[
\alpha=I(F:A|X)=I(F:A|W).
\]
纯度与 CMI duality 给
\[
\alpha=I(F:E_p|X)+I(F:B_p|W).
\tag{K20}
\]
因此测量后处理常出现的 signed residual
\[
r_p=I(F:A|X)+2I(F:E_p|X)-2I(F:B_p|X)
\]
满足
\[
\boxed{r_p=-\alpha+2[L_{0\to p}(F|X)+L_{0\to p}(F|W)].}
\tag{K21}
\]
这里 0->p 从原 singlet 输入开始，旧 spin J=0 确定。因此没有任何 history merging；两个 L 都严格是实际静态 Phi_j 的平均损失：
\[
L_{0\to p}(F|C)
=\sum_j\gamma_j[\alpha-I(F:M_j|C)_{\Phi_j}],
\quad C=X,W.
\tag{K22}
\]
用 K12 还可写
\[
\boxed{r_p=-\alpha+2\sum_j\gamma_j
[\mathcal E^{XF}_{j0}-\mathcal E^X_{j0}
+\mathcal E^{WF}_{j0}-\mathcal E^W_{j0}].}
\tag{K23}
\]
输入纯度负责 alpha 的两种表示，不会自动使两个背景项 E^X+E^W 消失。K23 给 A/D 的 signed measurement bridge 一套明确实际核表达；要给 r_p 建立有用上界，仍需利用有限 nearoptimality / 合法测量结构。K21-K23 不预设 r_p>=0 或 <=0。

## K9. Petz 回流与一次实际物理返回 singlet 的区别

设 s>0，Psi_j=Lambda^s_{0<-j} Lambda^s_{j<-0} 为 M_0 上的 CPTP map。K19 的 normal Petz return 是
\[
P_s=\sum_j\gamma_j(s)\Psi_j.
\tag{K24}
\]
而实际物理增噪时间 2s 后条件在总 spin0 的归一化通道为
\[
S_{2s}=\frac{Q^{2s}_{0\leftarrow0}}{\gamma_0(2s)}
=\sum_j\frac{\gamma_j(s)\beta_{0|j}(s)}{\gamma_0(2s)}\Psi_j.
\tag{K25}
\]
等式来自真正 instrument composition，并且 trace effect gamma_0(2s) 与输入无关，所以 S_{2s} 也是 CPTP。两条通道的分量相同，但其混合权重不同，不能将 P_s 直接称作“再加一次相同物理噪声后返回”。由 K6，
\[
\beta_{0|j}(s)=\frac{\pi_0}{\pi_j}\gamma_j(s),
\quad
\gamma_0(2s)=\pi_0\sum_j\frac{\gamma_j(s)^2}{\pi_j}
=\pi_0[1+\chi^2(\gamma(s)\Vert\pi)].
\tag{K26}
\]
因此实际返回的 spin bridge 权重相对于 Petz 权重有 gamma_j/pi_j 的额外 tilt。即使这些 classical priors 的相对熵有常数界，也不能据此宣称对应的量子条件熵之差是 O(1)：条件分支中的量子熵仍可能为 O(n)。本节不作这种跃迁。

## K10. 实际四-qubit chiral 模式：Petz 回流不是条件期望，背景耗散不可删除

本节是全噪声区间 0<p<3/4 的一个实际有限证书；不声称所取输入 nearoptimal。令 n=4，Pi_0 是 rank2 singlet projector，U_(abc) 表示三个 site 的循环置换，C_(abc)=U_(abc)-U_(abc)^*。定义
\[
A=\Pi_0C_{(123)}\Pi_0
=\tfrac14[C_{(123)}-C_{(124)}+C_{(134)}-C_{(234)}].
\tag{K27}
\]
site 标签在本节从1起算。右端 alternating sum 在 S_4 下按 sign 表示变换；在 SU(2) commutant 的三个 M_j 中，只有 M_0 的 Young shape(2,2) 是 self-conjugate，故 sign operator 只可能位于 j=0。限制到这个二维实表示，任意 antisymmetric matrix 都是 sign operator；对 C_(123) 作 sign 平均给右端，因而等于左端。也可直接用
\[
J^2=\sum_{a<b}SWAP_{ab},\quad
\Pi_0=(J^2-2I)(J^2-6I)/12
\]
逐项检验 K27。所有矩阵元素有理数，完整独立检查见 verify_reversible_chiral.py。

在 M_0 上，3-cycle 的特征值是 exp(+-2pi i/3)，所以 A^*=-A、A^2=-3Pi_0。定义 Y=A/(i sqrt3)，则 Y=Y^*，Y^2=Pi_0，TrY=0。交换子
\[
C_{(abc)}=[SWAP_{ab},SWAP_{bc}]
=-\frac i2\sum_{u,v,w}\epsilon_{uvw}\sigma_a^u\sigma_b^v\sigma_c^w
\]
是纯 Pauli weight3，K27 也因此具有纯 weight3。因此物理局部退极化给出全参数等式
\[
\mathcal D_s^{\otimes4}(Y)=\lambda^3Y,\qquad\lambda=e^{-s}=1-4p/3.
\tag{K28}
\]
静态 gamma_0 可以从独立三值随机游走计算。取 v=(1-lambda²)/4，两个变量之和满足 Pr(W=0)=1-4v+6v²、Pr(W=1)=2v-4v²，故
\[
\gamma_0(s)=1-6v+10v^2
=\frac{1+2\lambda^2+5\lambda^4}{8}.
\tag{K29}
\]
K28 的输出只在 j=0，故
\[
\Phi_0(Y)=\frac{\lambda^3}{\gamma_0}Y,
\quad\Phi_j(Y)=0\ (j\ne0).
\]
Phi_0 自伴，K19 给
\[
\boxed{P_s(Y)=\eta_sY,\qquad
\eta_s=\lambda^6/\gamma_0(s).}
\tag{K30}
\]
对 0<lambda<1，
\[
\gamma_0-\lambda^6
=\frac{(1-\lambda^2)(8\lambda^4+3\lambda^2+1)}8>0,
\]
所以 0<eta_s<1。于是 P_s²(Y)=eta_s²Y !=eta_sY，P_s 不幂等，因而不是条件期望。不能将其直接代入“两个条件期望”的 approximate tensorization 定理，除非先另行构造并验证所需期望。

现在取两个实际纯 singlet rho_+=(Pi_0+Y)/2、rho_-=(Pi_0-Y)/2，均 rank1、trace1。令 C 为等概率保存 +- 的经典寄存器，另取与 CA 独立的信息寄存器 U（可以是一个均匀 bit）。则
\[
I(U:A|C)=I(U:B|C)=0,
\]
故其条件 MI 损失精确为0；而 K30 给
\[
D(\rho_{UCA}\Vert(id_{UC}\otimes P_s)\rho_{UCA})
=-\log_2\frac{1+\eta_s}2>0.
\tag{K31}
\]
因此在实际完整 K_4 上，不能删除 whole-channel 版 K13 的背景 E^C 并宣称完整状态的 Petz 恢复误差被条件 MI 损失控制。若要直接核对 K13 的单 branch 版本，取 j=k=0，b=lambda³/gamma0；因 gamma0-lambda³=(lambda-1)²(5lambda²+2lambda+1)/8>0，故0<b<1，branch reverse-forward 的 Y 特征值为b²；同一输入给 D_branch=-log2[(1+b²)/2]>0，而 L_branch=0。U 的独立性使这个必要性十分透明：通道损失的是 C 已持有的相关，不是 U 的条件信息。本例不否定近最优输入上可能成立的、更精细的 signed-residual 比较。

## K11. 完整熵收缩已经成立，但不会自动控制条件 MI 差

为避免把通用 entropy mixing 误当成最终机制，本节给一个自足的全参考熵收缩证明。它适用于任意 n-qubit 输入，不要求 singlet。定义
\[
D_Z(\rho)=D(\rho_{ZB}\Vert\rho_Z\otimes I_B/2^n)
=n-S(B|Z)_\rho.
\]
令 T_i 替换第 i 个 qubit，固定其余系统，包括任意量子 Z。对正定态，generator L=sum_i(T_i-id) 给
\[
-\frac d{ds}D_Z(\rho_s)
=\sum_i\{D(\rho_s\Vert T_i\rho_s)+D(T_i\rho_s\Vert\rho_s)\}.
\tag{K32}
\]
这是因为 log(T_i rho) 位于 T_i 固定代数，故 Tr(rho-T_i rho)log(T_i rho)=0。另一方面，
\[
\begin{aligned}
\sum_iD(\rho\Vert T_i\rho)
&=n-\sum_iS(B_i|ZB_{\bar i})\\
&\ge n-S(B|Z)=D_Z(\rho),
\end{aligned}
\tag{K33}
\]
最后由链式法则与 SSA：额外条件系统只降低条件熵。K32、K33 与 Gronwall 给
\[
\boxed{D_Z(\rho_{s+h})\le e^{-h}D_Z(\rho_s).}
\tag{K34}
\]
任意初态用正则化/连续性处理；s>0 时物理噪声中已有严格正的 full replacement 分量，故在 supp rho_Z 上无奇异日志问题。常数与 n、Z 维数无关。K34 通过物理嵌入也适用于 K3 的完整重数过程。

然而
\[
\boxed{I(Y:B|C)=D_{CY}(\rho)-D_C(\rho).}
\tag{K35}
\]
分别控制 D_CY 与 D_C 的上界，不产生它们差的同样上界。这正是 K12 的另一种表示。

## K12. 即使实际 singlet 输入，也没有全输入、块长一致的严格 MI 收缩

令 n=4M（可附加同一个 singlet pair 处理 n=4M+2）。取 Round16 的两个正交四-qubit singlet：v_0=s_(12) tensor s_(34)，v_1 为两个 pair-triplet 耦合成总 singlet。令 Y 为等概率bit，输入为 |v_Y>^(tensor M)。这是实际 A_n 内的 cq 态，I(Y:A_n)=1。

Bob 在每个四-qubit 块的 pair12 上测量 singlet projector。真实输出 Bernoulli 概率为
\[
a=(1+3\lambda^2)/4,\quad b=(1-\lambda^2)/4,
\quad a-b=\lambda^2.
\]
以样本均值和 (a+b)/2 比较作二元判别，Hoeffding 给
\[
P_e\le e^{-M\lambda^4/2}.
\]
定义 epsilon_M=min(1/2,e^{-Mlambda^4/2})，允许误差大的情形直接随机猜测。DPI 与二元 Fano 给
\[
\boxed{\frac{I(Y:B_p)}{I(Y:A_n)}
\ge1-h_2(\varepsilon_M)\longrightarrow1.}
\tag{K36}
\]
在任意 p 紧区间 I inside(0,1/4) 上 lambda 有严格正常数下界，所以收敛一致。于是任何试图对所有实际 singlet 输入建立块长一致 I(Y:B_p)<=c_I I(Y:A_n)、c_I<1 的路线都失败，尽管 K34 完整熵收缩成立。

本例的输入熵是1，rate为0；没有宣称它属于正rate原 nearoptimal族。它说明必须使用 nearoptimality 和实际量子条件结构，不能仅套用一般 mixing 常数。

## K13. Petz normal return 的真实小噪声生成元是交换跳跃，并有显式全矩阵误差

本节的演化对象是 K19 的 P_s=R_s K_s，**不是**物理噪声 Q_s 本身。P_s 一般不是 semigroup；只研究 s=0 的导数及其有误差保证的局部近似。以下 n>=2 偶数。

在完整 singlet 上，一次单 site Pauli 把 spin0 送入 spin1。取 spin1 的 Cartesian carrier basis |a>, a=x,y,z。Wigner-Eckart 分解（或向量算符的 SU(2) intertwining）给出 M_0->M_1 的 map W_i，满足
\[
\sigma_i^a V_0=|a\rangle_{H_1}\otimes W_i.
\tag{K37}
\]
singlet 压缩中的二点各向同性给
\[
W_i^*W_i=I,
\quad W_i^*W_j=\frac13V_0^*(\boldsymbol\sigma_i\cdot\boldsymbol\sigma_j)V_0
=\frac{2U_{ij}-I}{3}\quad(i\ne j),
\tag{K38}
\]
其中 U_ij=V_0^*SWAP_ij V_0。证明：V_0^*sigma_i^a sigma_j^b V_0 在 a,b 指标中 SU(2) invariant，故为 delta_ab 乘以总收缩的1/3；i=j 则由 Pauli 乘法和 V_0^*sigma_i^c V_0=0 得 delta_ab I。

给定“恰有一次非恒等 Pauli”的 normalized multiplicity channel 是
\[
\Phi_1^{(1)}(X)=\frac1n\sum_iW_iXW_i^*.
\tag{K39}
\]
其反向为 (m_1/m_0)(Phi_1^{(1)})^*，且 m_1/m_0=3n/(n+4)。因而单跳 normal return 为
\[
\begin{aligned}
\Psi_1(X)
&=\frac{m_1}{m_0}\frac1{n^2}\sum_{i,j}W_i^*W_jXW_j^*W_i\\
&=\frac{(16-n)X+(8/n)\sum_{i<j}U_{ij}XU_{ij}^*}{3(n+4)}.
\end{aligned}
\tag{K40}
\]
最后一步逐项展开 K38，并用
\[
\sum_{i<j}U_{ij}=\frac{n(n-4)}4 I_{M_0},
\tag{K41}
\]
后者由 J²=n(4-n)I/4+sum SWAP 在 singlet 上 J²=0 得到。K40 中可能出现负的 identity 系数，不是将其声称为 convex channel mixture；其 CP 性由第一行的 Kraus 表达保证。

记 p=p(s)=3(1-e^{-s})/4，真实 Pauli 噪声中零错误、单错误和多错误的概率分别为
\[
w_0=(1-p)^n,\quad w_1=np(1-p)^{n-1},\quad r=1-w_0-w_1.
\]
零错误只进入 spin0；单错误只进入 spin1；至少两个错误进入的 spin j 概率记 r_j，sum r_j=r。因此 gamma_0=w_0+r_0，gamma_1=w_1+r_1，gamma_j=r_j (j>=2)。每个 fixed Pauli-weight channel 都 SU(2)、S_n 协变，所以各 r_j normalized residual branch 同样保迹并保持 normalized identity。

若两个这样的 uniform-preserving channels A,B 组成 Phi=(1-epsilon)A+epsilon B，其 reverse 也按同样权重线性混合。因此 Psi_Phi=R_Phi Phi 中，Psi_A 的权重为 (1-epsilon)²，其余部分为 CPTP mixture。于是
\[
\|\Psi_\Phi-\Psi_A\|_\diamond\le2[1-(1-\varepsilon)^2]\le4\varepsilon.
\tag{K42}
\]
将 K42 用于 spin0 与 spin1，并将其余 spin 分支与 identity 比较，得到
\[
\begin{aligned}
\|P_s-[(1-w_1)id+w_1\Psi_1]\|_\diamond
&\le4r_0+4r_1+2r_1+2\sum_{j>=2}r_j\\
&\le6r.
\end{aligned}
\tag{K43}
\]
union bound 给 r<=binom(n,2)p²，且 p<=3s/4、0<=3s/4-p<=3s²/8，所以
\[
r\le\frac{9n(n-1)}{32}s^2,
\qquad
0\le\frac{3n}{4}s-w_1\le\frac{9n^2-3n}{16}s^2.
\tag{K44}
\]
结合 K40-K44，得到全参数、任意辅助参考下的显式局部近似
\[
\boxed{\left\|P_s-id-s\mathscr G_n\right\|_\diamond
\le\frac{45n^2-33n}{16}s^2
\le\frac{45}{16}n^2s^2,}
\tag{K45}
\]
其中真正导数为
\[
\boxed{\mathscr G_n=\left.\frac{dP_s}{ds}\right|_{s=0}
=\frac{2}{n+4}\sum_{i<j}(\operatorname{Ad}_{U_{ij}}-id).}
\tag{K46}
\]
这是 M_0 上随机 transposition conjugation 的 Lindblad generator，保留全部逻辑重数。若用 semigroup e^{sG_n} 比较，设 a=n(n-1)/(n+4)，则 ||G_n||diamond<=2a；CPTP semigroup 的二阶积分余项<=2a²s²。因此
\[
\|P_s-e^{s\mathscr G_n}\|_\diamond
\le\left[\frac{45n^2-33n}{16}+2\left(\frac{n(n-1)}{n+4}\right)^2\right]s^2
\le\frac{77}{16}n^2s^2.
\tag{K47}
\]
K45/K47 的误差只在 ns 很小时自动小，不能将这个局部描述直接用于 fixed positive physical noise 或宣称已得大窗口 entropy approximation。即使 G_n 有常数 spectral gap，后者也不控制任意最优输入的条件信息损失。

## K14. 参考自适应 Petz 与联合/局部解码器之间的精确关联滤波

本节适用于实际 K=K_(n,p)，0<p<3/4。任意非零输入的 Bob 输出严格正定，因为物理噪声包含正的 full replacement 成分。给定 rho_A，定义参考自适应 Petz map
\[
R_\rho(X)=\rho^{1/2}K^*((K\rho)^{-1/2}X(K\rho)^{-1/2})\rho^{1/2}.
\tag{K48}
\]
这是 CP 且保迹的，输出支撑于 supp rho，因 Tr R_rho(X)=Tr X (K rho)^(-1/2)(K rho)(K rho)^(-1/2)=Tr X。

对任意 tau_12，写 tau_cross=tau_1 tensor tau_2，sigma=(K tensor K)(tau_12)，sigma_cross=K(tau_1) tensor K(tau_2)。输入逆在各边缘支撑上取 pseudoinverse。定义
\[
A=\tau_{12}^{1/2}\tau_{\times}^{-1/2},
\qquad B=\sigma_{\times}^{1/2}\sigma^{-1/2}.
\]
直接代入 K48 并消去相邻逆矩阵，得到
\[
\boxed{R_{\tau_{12}}^{K\otimes K}
=\operatorname{Ad}_A\circ(R_{\tau_1}^K\otimes R_{\tau_2}^K)
\circ\operatorname{Ad}_B.}
\tag{K49}
\]
这里 supp tau_12 subset supp tau_cross，所以支撑投影的消去合法。关联的参考自适应解码器与两个局部解码器之差，精确由输入/输出的两个 noncommuting correlation filters 表达；滤波一般不保迹，不能作为免费确定性局部操作。

它们的最坏放大因子为
\[
\|\operatorname{Ad}_A\|_\diamond
=\|\tau_{\times}^{-1/2}\tau_{12}\tau_{\times}^{-1/2}\|_\infty
=2^{D_{\max}(\tau_{12}\Vert\tau_{\times})},
\]
\[
\|\operatorname{Ad}_B\|_\diamond
=\|\sigma^{-1/2}\sigma_{\times}\sigma^{-1/2}\|_\infty
=2^{D_{\max}(\sigma_{\times}\Vert\sigma)}.
\tag{K50}
\]
这些量不由普通 mutual information 或固定参考 BKM 条件自动控制。

ordinary Petz 的 K49 对每个 rotated Petz 也成立，只需
\[
A_t=\tau_{12}^{(1+it)/2}\tau_\times^{-(1+it)/2},
\quad B_t=\sigma_\times^{(1+it)/2}\sigma^{-(1+it)/2}.
\]
但对 t 求平均后，不能把不同 t 的 filters 提出积分成为同一对确定滤波。K18 的 ordinary Petz 相对熵余项依赖 central uniform branch reference；对一般 tau 不可直接搬用。一般恢复定理的 rotated/averaged Petz、fidelity 和支持条件均须另行保留。

K49/K50 本身不控制容量；它们给出 code/reference-adapted recovery 与产品局部比较之间具体的算子缺口。若要用于最终得分，必须控制输入、Bob、环境这些关联滤波的补偿关系，而不能分别假设滤波成本都次线性。

## K15. 一个实际高秩校准：uniform Petz 的交换混合不能替代 code-adapted 恢复

本节只校准恢复路线，不提出新容量 lower bound，也不声称所取输入 nearoptimal。取 B>=4 为偶数，将 B 个逻辑 qubit 各编码到一个完整四-qubit singlet A_4，得到物理 n=4B qubits。逻辑 B-qubit 上取两个 commuting stabilizers
\[
S_X=X^{\otimes B},\qquad S_Z=Z^{\otimes B},
\quad\overline P=(I+S_X)(I+S_Z)/4.
\]
两生成元独立，所以 rank Pbar=2^{B-2}。任一单逻辑 site 非恒等 Pauli 都与至少一个 stabilizer 反对易，因此
\[
\overline P O_b\overline P=\tfrac12\operatorname{Tr}(O_b)\overline P
\tag{K51}
\]
对每个单 site operator O_b 成立。物理 P=V_4^{tensor B} Pbar V_4^{*tensor B} 属于完整 A_n，tau=P/r，r=2^{B-2}。

对同一四-qubit 块内的 i!=j，singlet 压缩给 delta_ab(2U_ij-I)/3，而 M_(4,0) 上任意 transposition U_ij 的 trace 为0：例如 U_12 在 singlet-pair / triplet-pair singlet 两基矢上本征值为 -1,+1，其他 transposition 与其共轭。由 K51，
\[
P\sigma_i^a\sigma_j^bP=-\delta_{ab}P/3.
\]
同 site 则 P sigma_i^a sigma_i^b P=delta_ab P。不同四-qubit 块，V_4^*sigma_i^aV_4=0 使 pair compression 为0。再加 P sigma_i^a P=0，这些等式验证整个 {I,sigma_i^a} 集合的 exact Knill-Laflamme 条件。

为说明其充分性而不隐藏编码假设，把 Gram 矩阵 C_ab（P E_a^*E_bP=C_abP）对角化；正特征值方向归一化后得到 G_r，满足 G_r^*G_t=delta_rt P，故其 ranges Q_r=G_rG_r^* 两两正交。取
\[
\mathcal D(X)=\sum_rG_r^*XG_r
+\operatorname{Tr}[(I-\sum_rQ_r)X]\tau.
\]
这是 CP、TP map，并严格纠正零/单物理 Pauli 错误。真实独立 Pauli 噪声因此满足
\[
F_e(\tau,\mathcal D\mathcal N_p^{\otimes n})
\ge(1-p)^n+np(1-p)^{n-1}
\ge1-\tbinom n2p^2.
\tag{K52}
\]
这里 F_e 为完整输入纯化的 entanglement fidelity。

现在比较 uniform-singlet-reference Petz return P_s。K46 给
\[
\left.\frac d{ds}F_e(\tau,P_s)\right|_0
=-\frac2{n+4}\sum_{i<j}[1-|\operatorname{Tr}(\tau U_{ij})|^2].
\]
同一四-qubit 块内有6B对，Tr(tau U_ij)=0。不同块有8B(B-1)对，由 SWAP=(I+sigma_i dot sigma_j)/2 和单块 singlet 压缩，Tr(tau U_ij)=1/2。故
\[
\boxed{\left.\frac d{ds}F_e(\tau,P_s)\right|_0
=-\frac{3B^2}{B+1}.}
\tag{K53}
\]
K45 还给完全显式余项
\[
\left|F_e(\tau,P_s)-\left(1-\frac{3B^2}{B+1}s\right)\right|
\le\frac{45n^2-33n}{16}s^2.
\tag{K54}
\]
与 K52 相比，某个合法 code-adapted decoder 没有一阶 fidelity 损失，但 canonical uniform Petz 有非零一阶损失。输入是实际高秩 singlet 态，证明不依赖数值优化；结论只涉及固定 n 的小噪声校准，不推广为 fixed-positive-p 的渐近 nearoptimal 反例。它显示 K46 的漂亮交换 generator 与真正 code/reference-adapted 可恢复性之间仍有实质差别。

## 当前剩余任务

本分支已把实际重数核提升到可逆 quantum Markov 结构，并建立真实 reverse channels、完整参考熵耗散、三项非负熵流、合法 singlet 回流及其严格作用边界。最终缺口仍是 K12/K23 中两个不同量子记忆下的耗散差，如何受有限 nearoptimality 约束并支付局部得分。完整 CLSI 只控制每一项本身，不能通过相减自动控制这个差；K18 也不是 free physical recovery，更不是局部得分改善证书。


\clearpage

# C17: fixed-witness positive excursions and lawful local reoptimization

All entropies are in bits. The final tight rate and the preferred effective noise-buffer inequality remain **OPEN**. Sections C17.1-C17.8 are finite-dimensional theorems proved below. Their physical hypotheses are the frozen depolarizing/singlet model and the audited Round16 finite-increment theorem. None uses unknown capacity convergence. These are new research interfaces derived here, not a claim of priority or an achieved physical gain bound.

## C17.1 Objects and the exact Lipschitz constant

Let n be even, A_n=M_(n,0), K_(n,p)=N_p^tensor n Ad_Vn, and
\[
t_{n,p}(\sigma)=2I_c(\sigma,K_{n,p})-S(\sigma),\quad
a_n(p)=\max_{\sigma\in\mathcal S(A_n)}t_{n,p}(\sigma),
\]
\[
T_{n,p}(\tau)=t_{K_{n,p}^{\otimes2}}(\tau),\quad
b_n(p)=\max_{\tau\in\mathcal S(A_n\otimes A_n)}T_{n,p}(\tau),
\quad G_n(p)=b_n(p)-2a_n(p).
\tag{C17.1}
\]
The joint domain is A_n tensor A_n, not full A_(2n). All maxima exist: the state domains are compact and von Neumann entropy is continuous.

Use the increasing entropy coordinate
\[
x=h_4(p)=h_2(p)+p\log_2 3,\quad
p=p(x),\quad 0<p<1/4.
\tag{C17.2}
\]
Write a(x), b(x), T_tau(x), and t_sigma(x) for these functions. The actual finite-noise inequalities proved in Round16 are
\[
0\le t_\sigma(x)-t_\sigma(y)\le2n(y-x),\quad
0\le T_\tau(x)-T_\tau(y)\le4n(y-x),\quad x<y.
\tag{C17.3}
\]
Maximizing over fixed legal input domains preserves the same bounds for a and b. In particular, the two differences T_tau(x)-T_tau(y) and 2a(x)-2a(y) lie in the SAME interval [0,4n(y-x)]. Thus
\[
f_\tau(x):=\frac{T_\tau(x)-2a(x)}n
\quad\text{satisfies}\quad
|f_\tau(x)-f_\tau(y)|\le4|x-y|.
\tag{C17.4}
\]
The constant is 4, not 8. The same argument gives G/n=max_tau f_tau a 4-Lipschitz function. Lawful product maximizers give G>=0.

There is also a useful finite nearoptimality tube. Define
\[
\Delta_\tau(x)=b(x)-T_\tau(x)\ge0.
\]
Subtracting two numbers in [0,4n|x-y|] gives
\[
|\Delta_\tau(x)-\Delta_\tau(y)|\le4n|x-y|.
\tag{C17.5}
\]
Hence a witness that is epsilon-nearoptimal at x0 remains (epsilon+4n|x-x0|)-nearoptimal at x. This does not use Q or nQ-a_n.

## C17.2 A fixed-input positive-part area is sufficient

Let J_x=[u,v] be a closed coordinate interval inside h4((0,1/4)), and I_x a closed interior interval with
\[
d=\operatorname{dist}(I_x,\partial J_x)>0.
\]
Let W be any family of joint states containing at least one epsilon-nearoptimizer for b(x0) for every x0 in I_x. An exact maximizing family corresponds to epsilon=0. Assume the independently established estimate
\[
\sup_{\tau\in W}\int_{J_x}[f_\tau(x)]_+\,dx\le A_n,
\qquad [z]_+=\max(z,0).
\tag{C17.6 OPEN PHYSICAL HYPOTHESIS}
\]
Then, whenever A_n<=4d^2,
\[
\boxed{\sup_{x\in I_x}\frac{G_n(p(x))}n
\le\frac\epsilon n+2\sqrt{A_n}.}
\tag{C17.7}
\]
**Proof.** Fix x0 and choose tau in W with T_tau(x0)>=b(x0)-epsilon. Put
\[
z=[G_n(p(x0))/n-\epsilon/n]_+.
\]
If z=0 the claim is immediate. Otherwise f_tau(x0)>=z, so C17.4 gives
\[
[f_\tau(x0+t)]_+\ge[z-4|t|]_+.
\]
For any 0<r<=d the integral of this tent is
\[
\Phi_r(z):=\int_{-r}^r[z-4|t|]_+dt
=\begin{cases}z^2/4,&0\le z\le4r,\\2rz-4r^2,&z\ge4r.\end{cases}
\tag{C17.8}
\]
Set r=d. If z>4d then A_n>=Phi_d(z)>4d^2, a contradiction. Thus A_n>=z^2/4, proving z<=2sqrt(A_n). This proof selects one state at the queried point and follows THAT SAME state throughout J_x. It never interchanges a maximum with an integral. QED.

Without the smallness threshold, the universally valid bound for every 0<r<=d is
\[
G_n(p(x0))/n\le\epsilon/n+A_n/(2r)+2r.
\tag{C17.9}
\]
Indeed the integral of the possibly negative affine tent is 2rz-4r^2 and is no larger than its positive-part integral. The sharper piecewise inverse of C17.8 can also be used.

This is strictly a weaker sufficient target than bounding integral_J max_tau f_tau: pointwise [f_tau]_+<=G/n, but a small area for EACH fixed witness need not bound the integral of the optimized envelope by the same number. It is still a physical hypothesis requiring proof, not a capacity bound obtained in this round.

### Why the positive part cannot be omitted

On [-1,1], f(x)=1-2|x| has Lipschitz constant2<=4, maximum1, and signed integral zero. Therefore a bound on integral f_tau alone cannot control its positive excursion. One must bound a positive part, a localized positive contribution, or another quantity that prevents cancellation. This is an elementary functional counterexample, not a claim that this profile is realized by an actual singlet input.

## C17.3 Localized and one-sided versions

It is enough that C17.6 holds on [x0-r,x0+r] for the selected nearmaximizer at each query x0. The bound is the inverse of Phi_r in C17.8, plus epsilon/n. The witness need only be controlled in its finite nearoptimality tube C17.5, not along the whole noise domain.

If only one side of length r is available, the exact tent area is
\[
\Psi_r(z)=\int_0^r[z-4t]_+dt
=\begin{cases}z^2/8,&0\le z\le4r,\\rz-2r^2,&z\ge4r.\end{cases}
\tag{C17.10}
\]
Consequently an area bound A_n<=2r^2 implies
\[
G_n(p(x0))/n\le\epsilon/n+\sqrt{8A_n}.
\tag{C17.11}
\]
This handles boundary queries or allows different lawful comparison states on the two sides. It costs a square-root factor sqrt2 relative to a symmetric interval. All thresholds are explicit.

## C17.4 Entropy-coordinate noise buffer

Fix delta>0 with J_x-delta contained in the lawful coordinate domain and define
\[
f^\delta_\tau(x)=\frac{T_\tau(x)-2a(x-\delta)}n.
\tag{C17.12}
\]
Again this is4-Lipschitz: each of the two unnormalized decreasing differences belongs to [0,4n(y-x)]. If the positive-part area for the selected nearmax witnesses is at most A_n(delta), then on the same interior interval, provided A_n(delta)<=4d^2,
\[
b(x0)\le2a(x0-\delta)+\epsilon+2n\sqrt{A_n(\delta)}.
\tag{C17.13}
\]
The corresponding same-noise gain obeys
\[
\boxed{G_n(p(x0))\le4n\delta+\epsilon+2n\sqrt{A_n(\delta)}.}
\tag{C17.14}
\]
Suppose, independently, A_n(delta)<=C n^(-alpha) delta^(-beta), with alpha>0, beta>=0, explicit thresholds. Set delta=n^(-alpha/(beta+2)); then
\[
G_n\le(4+2\sqrt C)n^{1-\alpha/(\beta+2)}+\epsilon.
\tag{C17.15 CONDITIONAL}
\]
The exponent differs from the direct remainder tradeoff of Round16 because an area budget enters through a square root. Delta tending to zero is essential. The probability-coordinate buffer is p_delta=p(h4(p)-delta), with delta=h4(p)-h4(p_delta); on a declared compact interval its conversion to p-p_delta has explicit derivative bounds. No information is lost by using this parameterization.

## C17.5 One lawful local pair: physical usefulness and a selection burden

Fix one joint input tau and two arbitrary lawful local inputs sigma1,sigma2, all held fixed as noise varies. Define
\[
\Theta(x)=T_\tau(x)-t_{\sigma1}(x)-t_{\sigma2}(x),\quad
D_\sigma(x)=2a(x)-t_{\sigma1}(x)-t_{\sigma2}(x)\ge0.
\tag{C17.16}
\]
Both Theta/n and D_sigma/n are4-Lipschitz, and
\[
\Theta/n=f_\tau+D_\sigma/n\ge f_\tau.
\tag{C17.17}
\]
Thus the existence, for every needed joint nearmax witness, of ONE legal local pair with a small integral [Theta/n]_+ implies C17.7. This eliminates the local envelope from the physical integrand and allows direct use of actual noise trajectories. It is a SUFFICIENT, potentially stronger requirement. Selection of such a pair is not free.

In fact
\[
\int[f_\tau]_+\le\int[\Theta/n]_+
\le\int[f_\tau]_++\int D_\sigma/n.
\tag{C17.18}
\]
If D_sigma(x0)<=epsilon_loc, then C17.3 gives
\[
D_\sigma(x)/n\le\epsilon_{loc}/n+4|x-x0|,
\]
and over a symmetric radius r,
\[
\int_{x0-r}^{x0+r}D_\sigma(x)/n\,dx
\le2r\epsilon_{loc}/n+4r^2.
\tag{C17.19}
\]
The r^2 drift term is the SAME order as the tent area that detects a height of order r. Thus simply choosing local optimizers at x0 does not by itself establish a useful area bound. Stronger stability, a localized construction, or explicitly retained reoptimization credit is needed.

### Strict generic selection example, outside the frozen model

Let E_e be a qubit erasure channel, with erasure probability e. Its orthogonal flag formulas are
\[
S(B)=h_2(e)+(1-e)S(\rho),\quad
S(E)=h_2(e)+eS(\rho),
\]
so t_(E_e)(rho)=(1-4e)S(rho). For two independent uses, the both-kept and both-erased branches have weights (1-e)^2,e^2; the one-erasure entropy differences S(rho1)-S(rho2) cancel. Hence
\[
I_c(\tau,E_e^{\otimes2})=(1-2e)S(\tau),\quad
t_{E_e^{\otimes2}}(\tau)=(1-4e)S(\tau).
\]
Therefore a(e)=[1-4e]_+ and b(e)=2[1-4e]_+, so G(e)=0 for every e. At e0=1/4 EVERY state maximizes its objective. Choose tau=I4/4 and pure sigma_i. All three choices are optimal at the anchor, but Theta(e)=2(1-4e)>0 for e<1/4. A fixed-pair positive excursion can therefore be nonzero even when the actual optimized gain is identically zero. This does not refute the depolarizing/singlet bridge; it proves the exact scope of the pair-selection burden.

## C17.6 Exact finite-window comparison of one joint and two local trajectories

This section directly uses the actual Round16 multiplicity kernels. Let u<v denote two probability parameters. For a full purification R_tau of tau, first increase block1 from u to v, conditioned on the unchanged external B2(u); then increase block2 conditioned on B1(v). The chain rule gives
\[
I(R_\tau:B1(u)B2(u))-I(R_\tau:B1(v)B2(v))
=L_{12}(u,v)+M_{12}(u,v),
\tag{C17.20}
\]
where L12 is the SUM of the two genuine internal multiplicity losses and
\[
0\le M_{12}\le2d_n,\quad d_n=\log_2(n/2+1).
\]
For each local input sigma_i with its OWN full purifier R_i,
\[
I(R_i:B_i(u))-I(R_i:B_i(v))=L_i(u,v)+M_i(u,v),
\quad0\le M_i\le d_n.
\tag{C17.21}
\]
For ANY fixed input, t=2I(R:B)-3S(input), so its score drop is exactly twice the mutual-information drop. Consequently
\[
\Theta(v)-\Theta(u)
=-2[L_{12}(u,v)-L_1(u,v)-L_2(u,v)]
-2[M_{12}(u,v)-M_1(u,v)-M_2(u,v)].
\tag{C17.22}
\]
Both M12 and M1+M2 lie in the SAME interval [0,2d_n], so
\[
\boxed{|\Theta(v)-\Theta(u)+2[L_{12}-L_1-L_2]|\le4d_n.}
\tag{C17.23}
\]
It would be unnecessarily loose to add their separate absolute upper bounds and obtain8d_n. All external conditions are opposite-block Bob systems, so the actual joint-invariance scope of the finite-increment theorem is respected. No same-block past environment is inserted as free conditioning.

The buffered version is identical with local windows u_delta->v_delta instead of u->v, where p_delta=p(h4(p)-delta). Each local window remains an actual finite noise increment; the same4d_n comparison holds.

This is an exact physical representation of the witness-triple profile. Positivity of each L separately does NOT fix the sign or size of L12-L1-L2. The needed bound on the positive excursion is still absent.

### Integrated form and an entropy-matched anchor

Fix a left anchor u and an interval of coordinates [h4(u),v_x]. C17.23 and the 1-Lipschitz property of positive part give
\[
\int[\Theta(p(x))/n]_+dx
\le\int\left[\frac{\Theta(u)-2(L_{12}(u,p(x))-L_1(u,p(x))-L_2(u,p(x)))}n\right]_+dx
+\frac{4d_n(v_x-h4(u))}n.
\tag{C17.24}
\]
Each value inside this integral uses ONE COMPLETE finite increment from u, not an accumulating infinitesimal history. Its entire representation error is O(log n/n).

At u=0 the channel is a singlet isometry, so t_0(sigma)=S(sigma). For every joint tau there exist legal sigma1,sigma2 with
\[
S(\sigma1)+S(\sigma2)=S(\tau),
\tag{C17.25}
\]
because S(tau)<=2log(dim A_n) and the continuous path (1-r)|0><0|+r I/d attains every entropy between0 and log d. This is an existence statement with no claim that the pair has good noisy scores. For an entropy-matched pair Theta(0)=0, and C17.24 becomes
\[
\int[\Theta/n]_+dx
\le\frac2n\int[-(L_{12}(0,p(x))-L_1(0,p(x))-L_2(0,p(x)))]_+dx
+\frac{4d_n|J_x|}n.
\tag{C17.26}
\]
The finite-increment theorem includes the noiseless singlet branch J=0; it does not require differentiating entropy at p=0. If only a subinterval J is desired, the same anchored formula restricts the integrals to J and retains the same complete-increment constant.

There is an important tightening at this particular anchor: every old spin label is J=0 deterministically, in both joint sequential updates and in both local updates. Hence every history CMI is EXACTLY ZERO. In fact
\[
L_{12}(0,p)=I(R_\tau:A_1A_2)-I(R_\tau:B_1(p)B_2(p))=\ell_{12,p}(\tau),
\quad L_i(0,p)=\ell_{n,p}(\sigma_i).
\tag{C17.26a}
\]
The equality to leakage follows from purity: I(R:input)=2S(input) and I(R:B)+I(R:E)=2S(input). The arbitrary-size opposite Bob condition in the second joint update does not change the fact that its own old label is deterministic. Thus an entropy-matched triple obeys the stronger EXACT formulas
\[
\boxed{\Theta(p)=-2[L_{12}(0,p)-L_1(0,p)-L_2(0,p)],}
\]
\[
\boxed{\int_{J_x}[\Theta/n]_+dx
=\frac2n\int_{J_x}[-(L_{12}(0,p(x))-L_1(0,p(x))-L_2(0,p(x)))]_+dx.}
\tag{C17.26b}
\]
The 4log error in C17.26 is therefore unnecessary at the noiseless anchor. This sharpening is an exact identification, not a new lower bound on leakage.

C17.26b identifies an explicit remaining mechanism: select lawful local entropy allocations for which the joint input cannot have a large UNPAID CUMULATIVE INFORMATION-RETENTION ADVANTAGE under the actual quantum kernels. A generic entropy-matched selection alone does not control it.

### Entropy-constrained minimum leakage makes the selection problem precise

Let d=dim A_n. For0<=s<=log2 d define
\[
\lambda_n(p,s)=\min_{\sigma\in\mathcal S(A_n):S(\sigma)=s}\ell_{n,p}(\sigma).
\tag{C17.26c}
\]
The constraint is nonempty by the entropy path in C17.25, compact by continuity of entropy, and the minimum is attained because leakage is a continuous entropy expression. Exactly,
\[
a_n(p)=\max_{0\le s\le\log_2d}[s-2\lambda_n(p,s)].
\tag{C17.26d}
\]
For a joint witness tau with S(tau)=S, the following is a SUFFICIENT physical extraction hypothesis:
\[
\min_{s_1+s_2=S}
[\lambda_n(p-\eta,s_1)+\lambda_n(p-\eta,s_2)]
\le\ell_{12,p}(\tau)+r/2.
\tag{C17.26e OPEN}
\]
One can equivalently minimize over the compact set of actual legal state pairs with entropy sum S, so attainment requires no unproved continuity of lambda. The minimizing states sigma_i satisfy
\[
t_{n,p-\eta}(\sigma_1)+t_{n,p-\eta}(\sigma_2)
=S-2[\ell_{n,p-\eta}(\sigma_1)+\ell_{n,p-\eta}(\sigma_2)]
\ge T_{n,p}(\tau)-r.
\tag{C17.26f}
\]
If tau is epsilon-nearoptimal, this yields b_n(p)<=2a_n(p-eta)+r+epsilon. The local states are fully external reoptimizations, not marginal states or their postselected components. No classical label is made free.

This requirement is STRONGER than the preferred score comparison: entropy matching could be unnecessary, and a counterexample to C17.26e would not refute buffered tensorization. It is useful because it exposes exactly what globally small ell fails to provide: a legal local entropy allocation at which low leakage is achievable. The local marginal's purifier is RA_other, not just the global reference R; its leakage can be much larger.

Defining lambda is not itself new physical control and does not remove an optimization over states. A proof must bound this frontier using actual kernels/nearoptimality, or find a weaker extraction relation allowing a paid entropy mismatch. The exact mismatch formula is
\[
T_{n,p}(\tau)-\sum_i t_{n,p-\eta}(\sigma_i)
=[S(\tau)-\sum_i S(\sigma_i)]
-2\ell_{12,p}(\tau)+2\sum_i\ell_{n,p-\eta}(\sigma_i).
\tag{C17.26g}
\]

## C17.7 Optimized response envelopes without assuming smooth optimizer paths

For fixed tau, the function T_tau(p) is differentiable for every p>0. Bob output is strictly positive. A canonical complement has form D_p G_tau D_p with D_p diagonal invertible and analytic and G_tau fixed positive semidefinite; its rank is constant as p varies in a neighborhood of any p>0. Its positive spectrum is locally separated from zero, so entropy on this fixed-rank analytic curve is differentiable. The same holds for each local input.

The optimized values a,b are locally Lipschitz by C17.3 and hence absolutely continuous and differentiable almost everywhere. At a differentiability point p, EVERY exact active maximizer sigma obeys
\[
a_n'(p)=\partial_p t_{n,p}(\sigma).
\tag{C17.27}
\]
Indeed a(q)-t_q(sigma)>=0 with equality at q=p, so the differentiable difference has a local minimum and derivative zero. This argument also proves the analogous statement for b and avoids any assumption of a differentiable or unique maximizing state.

Define physical responses kappa_sigma(p)=-partial_p I(R_sigma:B_p)>=0. Then partial_p t=-2kappa. Thus, at almost every point, all active local maximizers share one response kappa_a(p)=-a'(p)/2, and all active joint maximizers share kappa_b(p)=-b'(p)/2. Consequently
\[
G_n'(p)=-2\kappa_b(p)+4\kappa_a(p)
\quad\text{a.e.}
\tag{C17.28}
\]
At p*=1/4, the inherited exact environment folding has f(p*)=p*, so the complement can reproduce Bob; the channel is antidegradable. For any input I_c<=0 (DPI between complementary outputs gives I(R:B)<=I(R:E), and their difference is2I_c), hence t<=-S<=0. Pure inputs have t=0. Thus a_n(p*)=b_n(p*)=0 and
\[
\boxed{G_n(p)=2\int_p^{1/4}[\kappa_b(u)-2\kappa_a(u)]du.}
\tag{C17.29}
\]
The responses are those of active finite-block maximizers, not a single physical input continued through the interval. No extra optimizer-drift term is required in this value identity, but the integrand need not have a universal sign. Applying the actual kernel theorem to one fixed input does NOT automatically bound this optimized integral. C17.2 is one way to reduce the requisite control to fixed witnesses instead.

## C17.8 Causal measurement comparison and indispensable compensation

This section checks a candidate interface proposed by root and derives a universal conditional inequality from it. It does not assume a measurement makes the whole state classical.

Fix tau_A1A2, a full purifier R, and two copies of K=K_(n,p). Process block2 first: A2->B2 E2. Quantities involving A1 are evaluated BEFORE block1 is processed; those involving B1 or E1 are evaluated AFTER its Stinespring isometry. They belong to this one compatible causal experiment; no copy of A1 is retained alongside its outputs. For any finite POVM {M_x} on B2, take a Stinespring isometry B2->X F for the classical measurement channel. For example
\[
W|\psi\rangle=\sum_x |x\rangle_X|x\rangle_{F_0}\sqrt{M_x}|\psi\rangle_{F_1},\quad F=F_0F_1.
\tag{C17.30}
\]
The marginals XA1, XE1 and XB1 are classical on X after discarding F; the full XFA1 state need NOT be classical on X. Conditional mutual informations involving F below must not be converted to a classical average without further justification.

Write c=I(A1:A2), delta_i=a_n-t_K(tau_i), and define the single-block quantum debt
\[
d_1(U)=I(U:A1)+2I(U:E1)-2I(U:B1)
\]
for U=B2 or its measured marginal X. Define the causal mismatch
\[
T_{\rm caus}=c-I(A1:B2)+2[I(E1:E2)-I(E1:B2)].
\tag{C17.31}
\]
The exact score interaction Xi=c+2I(E1:E2)-2I(B1:B2) satisfies Xi=d1(B2)+T_caus by direct cancellation. Isometric invariance and the CMI chain rule give
\[
r_1:=d_1(B2)-d_1(X)
=I(F:A1|X)+2I(F:E1|X)-2I(F:B1|X).
\tag{C17.32}
\]
Let p_x sigma1x be the lawful steered input on A1 obtained by applying the CP functional Tr[M_x K(.)] to A2. Its average is tau1, and the conditional B1/E1 outputs are K(sigma1x)/K^c(sigma1x). The cq entropy identity therefore gives
\[
d_1(X)=\sum_xp_x t_K(\sigma1x)-t_K(\tau1),
\]
\[
C_X:=\delta_1-d_1(X)=a_n-\sum_xp_x t_K(\sigma1x)\ge0.
\tag{C17.33}
\]
This uses only lawful local scores, not a free physical side-information resource. It follows that
\[
\boxed{T_{n,p}(\tau)-2a_n(p)=r_1+T_{\rm caus}-\delta_2-C_X.}
\tag{C17.34}
\]
Root's causal-debt identity is thus exact. Controlling r1 alone leaves T_caus unaccounted for.

### An exact conditional form of the combined residual

Define
\[
A_X:=c-I(A1:X)=I(A1:F E2|X)\ge0,
\tag{C17.35}
\]
where the equality follows from the actual isometry A2->XFE2 and the chain rule. Then
\[
\boxed{
r_1+T_{\rm caus}
=A_X+2I(E1:E2|X)-2I(E1:X|E2)-2I(B1:F|X).
}
\tag{C17.36}
\]
**Proof.** Expanding r1+T using C17.31-32 cancels I(A1:B2) and I(E1:B2), leaving
\[
c-I(A1:X)+2[I(E1:E2)-I(E1:X)]
-2[I(B1:B2)-I(B1:X)].
\]
The bracket in the final term equals I(B1:F|X) by the B2->XF isometry. The environment bracket equals I(E1:E2|X)-I(E1:X|E2) by evaluating I(E1:XE2) in the two orders. Substitution proves C17.36. QED.

The full actual causal structure now gives a nontrivial inequality:
\[
I(E1:E2|X)\le I(A1:E2|X)\le I(A1:F E2|X)=A_X.
\tag{C17.37}
\]
The first inequality is conditional DPI for the complementary channel A1->E1; the second discards F. Therefore
\[
\boxed{r_1+T_{\rm caus}\le3A_X,}
\]
\[
\boxed{T_{n,p}(\tau)-2a_n(p)\le3A_X-\delta_2-C_X.}
\tag{C17.38}
\]
This theorem applies to arbitrary finite-dimensional product channels with their actual whole complements. It is consequently valid in the frozen model. It introduces no rank, trace-decoupling, classical-memory, or optimizer-smoothness assumption.

### A restricted-class theorem and its exact limitation

Define, using a supremum over finite POVMs,
\[
\kappa_2(\tau,p)=I(A1:A2)-\sup_{B2\to X\,{\rm measurement}}I(A1:X)\ge0.
\tag{C17.39}
\]
No attainment assumption is needed: apply C17.38 to an arbitrarily accurate maximizing sequence and drop delta2,C_X. The symmetric construction defines kappa1. Thus
\[
\boxed{T_{n,p}(\tau)-2a_n(p)\le3\min\{\kappa_1(\tau,p),\kappa_2(\tau,p)\}.}
\tag{C17.40}
\]
If tau is epsilon-nearoptimal and min kappa_i<=k_n, then
\[
G_n(p)\le3k_n+\epsilon.
\tag{C17.41}
\]
This is an effective gain theorem for an explicitly described restricted input class. It is NOT proved that all actual nearmaximizers belong to that class. A positive gain requires correlations that are lost by the other block's noise or that cannot be made classical by measuring its output:
\[
\kappa_2=[I(A1:A2)-I(A1:B2)]
+[I(A1:B2)-\sup_X I(A1:X)].
\tag{C17.42}
\]
The two summands are nonnegative by data processing. Kappa can nevertheless be large when optimized gain is zero, because the discarded negative terms and local reoptimization credits can cancel it. C17.36-38 are the stronger statements to retain in a general proof.

A known dual interpretation follows from Koashi-Winter's theorem (quant-ph/0310037, Theorem1). Before block1, A1 B2 W with W=R E2 is pure. Rank-one POVMs on B2 generate the pure-state decompositions of A1W, so the minimal average S(A1|X=x) is E_F(A1:W). Refining a POVM can only lower this average by entropy concavity. Hence
\[
\sup_X I(A1:X)=S(A1)-E_F(A1:R E2),
\quad
\kappa_2=S(A2)-S(\tau)+E_F(A1:R E2).
\tag{C17.42a KNOWN DUALITY}
\]
This does not make the problem small: the entanglement cut is generally high dimensional. Making kappa small requires an upper control on this formation quantity; a lower bound on two-qubit entanglement cost is not that control.

### Actual-family endpoint tests: why compensation cannot be dropped

These tests lie OUTSIDE the declared compact0<p<1/4 target, and hence do not refute it. They are exact checks of the proposed physical mechanism.

Let d=dim A_n>=2 and choose the pure maximally entangled LOGICAL input tau=Phi_d on A_n tensor A_n. Then c=2log2 d, tau_i=I/d, and the full global reference is trivial. At p=3/4 the actual physical depolarizing channel is a replacement channel. Its complement contains an isometric copy of the input; for every sigma,
\[
I_c(\sigma,K)=-S(\sigma),\quad t_K(\sigma)=-3S(\sigma).
\]
Hence a_n=b_n=0, tau is an EXACT joint maximizer, and global ell=0. B2 is independent of A1, so d1(B2)=d1(X)=r1=0 and all steered sigma1x equal tau1. The residuals and credits are
\[
T_{\rm caus}=3c=6\log_2d,\quad
\delta_2=3\log_2d,\quad C_X=3\log_2d.
\tag{C17.43}
\]
Thus a large causal mismatch is cancelled EXACTLY by local credits even though the quantumization residual and global leakage both vanish. In C17.36, A_X=c, I(E1:E2|X)=c, and both negative CMIs vanish, saturating the coefficient3 in the upper bound for r1+T_caus. This proves that coefficient3 cannot be universally improved for that combined residual without retaining further compensation.

At p=1/4 the actual channel is antidegradable as proved in C17.7. Thus again a_n=b_n=0 and EVERY pure joint input is an exact maximizer. For Phi_d, every classical measurement outcome obeys I(A1:X)<=S(A1)=log2 d, so
\[
\kappa_i\ge\log_2d.
\tag{C17.44}
\]
Since d=Cat_(n/2)>=2^n/(n+1)^2, this is extensive in n. No theorem claiming kappa=o(n) for all nearmaximizers can extend uniformly to this boundary. The compact target may still admit a valid compensated estimate. The correct conclusion is to retain the negative conditional terms and local score credits, not to infer that the tight rate problem is false.

## C17.9 What has and has not been closed

Established here: fixed-witness positive-part area suffices (with sharp tent constants); finite-nearmax tubes; localized and one-sided interfaces; entropy-coordinate buffer tradeoff; one legal triple and its exact pair-selection burden; actual finite-window loss representation with4log error and ZERO history error at the noiseless anchor; entropy-matched cumulative-loss criterion; optimized response envelope identities without assuming smooth maximizing states; and an exact causal comparison yielding a restricted-class gain theorem plus sharp endpoint compensation tests.

Not established: any decaying A_n or A_n(delta) for the actual nearoptimal physical family; a legal pair-selection theorem with small cumulative loss advantage; an explicit r_I(n,eta); any new numerical or analytic final capacity interval. The all-n quantum information inequality needed for those remains open.

The most useful next physical target is C17.26 or its localized buffered version, together with an actual finite-nearoptimality restriction supplied by A/B. The positive-part interface genuinely removes adaptive optimizer quantification from one sufficient route, but does not solve the remaining common-input noncommutative constraint.


\clearpage

# D：有限近最优性的加权稳定性、后选择障碍与量子记忆余项

本文件区分以下层次：D1-D3 是适用于实际信道的有限定理；D4-D6 给出有完整量子参考的精确身份和校准；D7 是优化次序的解析反例，不声称来自实际退极化输入。最终有效的 noise-buffer 界与 tight rate 均未在本分支证明。

所有熵及相对熵以 bit 为单位。信道 \(K:A\to B\)，真实完整互补为 \(K^c:A\to E\)。
\[
t_K(\tau)=2S(B)-2S(E)-S(A),\qquad a(K)=\max_{\rho\in\mathcal S(A)}t_K(\rho).
\tag{D0}
\]
有限维紧性及熵连续性保证最大点存在。实际单块 \(A=A_n=M_{n,0}\)，或联合域 \(A=A_n\otimes A_n\)。本文不以未知容量或 \(nQ-a_n\) 控制误差。

## D1. 加权近最优稳定性：低熵经典标签可以处理

令 \(\tau=\sum_x r_x\sigma_x\)，\(X\) 是该分解的数学经典标签。定义
\[
\chi_A=I(X:A),\quad\chi_B=I(X:B),\quad\chi_E=I(X:E),\quad
\delta_x=a(K)-t_K(\sigma_x)\ge0.
\]
由三个输出熵的混合身份，
\[
t_K(\tau)-\sum_xr_xt_K(\sigma_x)=2\chi_B-2\chi_E-\chi_A.
\tag{D1}
\]
若 \(a(K)-t_K(\tau)\le\varepsilon\)，则
\[
\begin{aligned}
\sum_xr_x\delta_x
&=a(K)-t_K(\tau)+2\chi_B-2\chi_E-\chi_A\\
&\le\varepsilon+\chi_A
\le\varepsilon+H(X).
\end{aligned}
\tag{D2}
\]
第一步上界仅用 \(\chi_B\le\chi_A\)（DPI）和 \(\chi_E\ge0\)，所以常数是一个 \(\chi_A\)，不需要三个标签熵。特别地，任意 \(u>0\)，
\[
\boxed{\Pr\{\delta_X>u\}\le\frac{\varepsilon+\chi_A}{u}.}
\tag{D3}
\]
证明：\(u\Pr\{\delta_X>u\}\le\sum_xr_x\delta_x\)，再代入 D2。

结论适用于任意秩、任意经典分解；不用最小特征值。若标签有多项式多个取值，且 \(\varepsilon=o(n)\)，则平均分支得分缺口为 \(o(n)\)，并且线性差分支的总概率趋零。它不保证每一个非零概率分支近最优，也不允许把量子条件系统免费测量。

## D2. 原模型的显式低噪声正得分区间

设 \(\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\mathrm{Ad}_{\sigma_a}\)，定义
\[
h_4(p)=h_2(p)+p\log_2 3.
\]
对任意 \(N\) 个物理 qubit 的输入 \(\rho\)，Bob 是单位酉的混合，因此由熵凹性
\(S(B)\ge S(\rho)\)。标准 Pauli Stinespring 的环境对角为输入无关的独立 Pauli 权重。去相干增加熵，故 \(S(E)\le Nh_4(p)\)。若 \(R\) 纯化输入，则
\[
\ell_p=I(R:E)=S(\rho)+S(E)-S(B)\le Nh_4(p).
\tag{D4}
\]
这是有限维、全参考上界，没有使用容量。

完整四-spin singlet 空间 \(A_4\) 的维数为二。对 \(4\mid n\)，输入
\(\Omega_n=(I_{A_4}/2)^{\otimes n/4}\)
属于实际完整 \(A_n\)，且 \(S(\Omega_n)=n/4\)。因此
\[
a_n(p)\ge t_{n,p}(\Omega_n)\ge n[1/4-2h_4(p)].
\tag{D5}
\]

在整个区间 \(I_0=[1/1000,1/100]\) 上，\(h_4'(p)=\log_2[3(1-p)/p]>0\)。以下完全有理/整数证书给出
\[
h_4(1/100)=\frac1{100}\log_2 300+\frac{99}{100}\log_2(100/99)<\frac{39}{400}.
\tag{D6}
\]
确实，\(300^4=8100000000<2^{33}\)，故第一项小于 \(33/400\)。又
\(\ln(1+x)<x\) 对 \(x>0\)，以及
\(\ln2=2\sum_{k\ge0}(1/3)^{2k+1}/(2k+1)>2/3\)，故第二项小于 \(3/200\)。两者之和是 \(39/400\)。于是对所有 \(p\in I_0\)、\(4\mid n\)，
\[
\boxed{a_n(p)>11n/200,\qquad b_n(p)\ge2a_n(p)>11n/100.}
\tag{D7}
\]
这里使用合法产品输入得到 \(b_n\ge2a_n\)。该区间只是严谨校准例子，不是研究目标的全部参数区间，也不是新的最佳容量界。

## D3. 实际近最优类内的罕见坏分支：绝对误差也能趋零

先给一般有限混合定理。令 \(\tau_*\) 是 \(a(K)\) 的精确最大点，\(\sigma\) 是任何合法输入，\(0<q<1\)，
\[
\tau_q=(1-q)\tau_*+q\sigma.
\]
取混合标签 \(Z\)。由 D1 及 \(\chi_B\ge0\)、\(\chi_E\le\chi_A\le h_2(q)\)，
\[
\boxed{a(K)-t_K(\tau_q)\le q[a(K)-t_K(\sigma)]+3h_2(q).}
\tag{D8}
\]
另一方面 \(I(R:E)\le2S(A)\)，故 \(-3\log d\le t_K\le\log d\)，其中 \(d=\dim A\)。任意种子给出 \(a-t(\tau_q)\le4q\log d+3h_2(q)\)。若 \(\sigma\) 纯，则 \(t_K(\sigma)=0\)，从而有更强的
\[
a(K)-t_K(\tau_q)\le q\log d+3h_2(q).
\tag{D9}
\]

现在取实际联合信道 \(K_{n,p}^{\otimes2}\)，\(\tau_*\) 为其联合域上的精确 \(b_n(p)\)-最大点，\(\sigma=|v\rangle\langle v|\) 为任何合法纯联合 singlet 输入。令 \(q_n=n^{-2}\)。因为 \(\log\dim(A_n\otimes A_n)\le2n\)，D9 给出
\[
\boxed{
0\le b_n(p)-t_{12,p}(\tau_{q_n})
\le 2/n+3h_2(n^{-2})\longrightarrow0.
}
\tag{D10}
\]
对于 D2 的整个区间、\(4\mid n\)，罕见纯分支的得分缺口却为
\[
b_n(p)-t_{12,p}(\sigma)=b_n(p)>11n/100.
\tag{D11}
\]

这是真实输入域内的存在性反例，且近最优性由有限全局比较 D10 认证，而不是由低得分数值样本猜测。构造含有一个精确最大点，其存在由紧性保证；不声称计算出了该最大点矩阵。全纯化可取
\[
|\Psi_q\rangle_{ZRA}
=\sqrt{1-q}|0\rangle_Z|\psi_*\rangle_{RA}
+\sqrt q|1\rangle_Z|0\rangle_R|v\rangle_A.
\tag{D12}
\]
两个 \(Z\) 分支正交，迹掉 \(ZR\) 得到 \(\tau_q\)；测量参考中的 \(Z\) 得到上述分解。标签只用于数学分析，不向 LOCC 协议免费提供额外资源。

因此，即使绝对近最优误差趋零，也不能要求每一个非零概率后选择分支具有次线性缺口。必须保留概率权重或标签信息成本。D10-D11 不反驳 D2 的平均稳定性，不反驳实际 spin 旗标独立性，不直接反驳只对另一块 Bob 输出成立的条件比较。

## D4. 任意量子记忆相对经典测量的精确余项

固定扩张 \(\omega_{UA}\)，对 \(U\) 作 POVM \(\{M_x\}\)。使用 Stinespring 等距
\[
V:U\to XF_0F_1,\qquad
V=\sum_x|x\rangle_X|x\rangle_{F_0}\otimes\sqrt{M_x},\quad F=F_0F_1.
\tag{D13}
\]
\(V^\dagger V=I\)，迹掉 \(F\) 后 \(X\) 是经典测量结果，但联合 \(XFA\) 一般保留相干。定义
\[
d_p(U)=I(U:A)+2I(U:E_p)-2I(U:B_p),
\]
以及 \(d_p(X)\) 的同样表达。链式法则及等距不变性给出
\[
\boxed{
r_p:=d_p(U)-d_p(X)
=\alpha+2I(F:E_p|X)-2I(F:B_p|X),\quad
\alpha:=I(F:A|X).
}
\tag{D14}
\]
三个量都取自同一输入、同一真实 Stinespring。条件 DPI 给出 \(I(F:E_p|X)\le\alpha\)，故
\[
r_p\le3\alpha.
\tag{D15}
\]
若输入边缘 \(\tau_A\) 是 \(\varepsilon\)-近最大点，则测量给出的经典 ensemble 满足 \(d_p(X)\le\varepsilon\)，因此
\[
d_p(U)\le\varepsilon+r_p\le\varepsilon+3\alpha.
\tag{D16}
\]
任意边缘态则把 \(\varepsilon\) 换成 \(a(K)-t_K(\tau)\)。D16 是有效的正面条件转移，不证明 \(\alpha\) 或有符号 \(r_p\) 为次线性。

## D5. 有符号余项由两个实际 Bob 损失精确跟踪

将 \(XFA\) 纯化为 \(XFWA\)。等距演化后 \(XFWB_pE_p\) 仍纯。直接用互补熵：
\[
\begin{aligned}
\alpha&=I(F:A|X)=I(F:A|W)=S(F|X)+S(F|W),\\
I(F:E_p|X)+I(F:B_p|W)&=\alpha.
\end{aligned}
\tag{D17}
\]
例如第二行由
\(I(F:E|X)=S(F|X)+S(F|WB)\)
以及
\(I(F:B|W)=S(F|W)-S(F|WB)\)
逐项相加得到，不需要把环境假设为旋转不变输出。

令 \(b_X(p)=I(F:B_p|X)\)、\(b_W(p)=I(F:B_p|W)\)，则
\[
\boxed{r_p=3\alpha-2[b_X(p)+b_W(p)].}
\tag{D18}
\]
二者随真实增噪不增，故 \(r_p\) 不减。噪声端点为
\[
r_0=-\alpha,\qquad r_{3/4}=3\alpha.
\tag{D19}
\]
后一个端点是完整替换的校准，不是原 \(p<1/4\) 区间的容量结论。

对任意有限 \(p\to q\)，
\[
r_q-r_p
=2\{[b_X(p)-b_X(q)]+[b_W(p)-b_W(q)]\}.
\tag{D20}
\]
两项的条件系统 \(X,W\) 均在被噪声作用的物理块之外，满足 Round16 真实 singlet 输出的条件信息约化。因此
\[
2[\mathcal L_{p\to q}(F|X)+\mathcal L_{p\to q}(F|W)]
\le r_q-r_p
\]
\[
\le2[\mathcal L_{p\to q}(F|X)+\mathcal L_{p\to q}(F|W)]
+4\log_2(n/2+1).
\tag{D21}
\]

特别地，直接从噪声零时刻开始，旧自旋 \(J_{\rm old}=0\) 是确定变量，两个历史遗忘项均精确为零。由于 \(b_X(0)=b_W(0)=\alpha\)，得到
\[
\boxed{
r_p=-\alpha+2\bigl[\mathcal L_{0\to p}(F|X)+\mathcal L_{0\to p}(F|W)\bigr].
}
\tag{D22}
\]
这是精确、无对数误差的实际重数核表达。它不证明右端的正部或局部重优化差额小；该估计仍是开放的物理任务。

## D6. 原实际最大点上，丢弃量子记忆的无符号成本可以线性大

取任意 \(\tau_A=\sum_i\lambda_i|i\rangle\langle i|\)，\(U\) 为其完整纯化。采用 Schmidt 基测量，等距后
\[
|\Psi\rangle_{XFA}=\sum_i\sqrt{\lambda_i}|i\rangle_X|i\rangle_F|i\rangle_A,
\quad W\text{ 为平凡系统}.
\]
则
\[
\alpha=I(F:A|X)=S(\tau).
\tag{D23}
\]
更一般地，任何对纯化 \(U\) 的测量满足
\(\alpha=I(U:A)-I(X:A)=2S(\tau)-\chi_A\ge S(\tau)\)，
Schmidt 测量达到等号。因此即使优化所有测量，也不能使此例的 \(\alpha\) 小于 \(S(\tau)\)。

完整纯化给 \(I(U:B)=S(\tau)+I_c\)、\(I(U:E)=S(\tau)-I_c\)，故
\[
d_p(U)=-2t_p(\tau).
\tag{D24}
\]
Schmidt ensemble 的条件输入全部纯，得分为零；由 D1，
\[
d_p(X)=-t_p(\tau),\qquad \boxed{r_p=-t_p(\tau).}
\tag{D25}
\]
于是对 D2 区间内实际 \(a_n\)-精确最大点，
\[
\alpha=S(\tau_*)\ge a_n>11n/200,
\qquad r_p=-a_n<-11n/200.
\tag{D26}
\]
所以要求每个外部扩张的无符号 \(\alpha=o(n)\) 会被实际精确最大点否定。用 \(r_p\le3\alpha\) 代替 D14 中的正负相抵，会在线性尺度上丢失必要结构。D26 的 \(U\) 是完整纯化，不声称它已由另一块真实 Bob 输出实现。

## D7. 固定输入的有符号面积不足以控制优化包络

本节是纯解析证书，不声称构造了实际信道输入。令 \(x,z\in[0,1]\)，
\[
f_z(x)=\tfrac12-4|x-z|,\qquad f_*(x)=0.
\]
每个函数均为 4-Lipschitz，且包含零基线，匹配一般增益包络的必要解析性质。可是
\[
\int_0^1f_z(x)\,dx
=\tfrac12-2[z^2+(1-z)^2]\le-\tfrac12,
\]
所以 \(\sup_w\int f_w=0\)，而
\[
\max_w f_w(x)=\tfrac12\quad\text{对每个 }x,
\qquad \int_0^1\max_wf_w(x)\,dx=\tfrac12.
\tag{D27}
\]
因此对每个固定输入的有符号面积估计不能免费交换 max 与积分。正部面积是不同条件。

对于实际 \(f_\tau(x)=[t_{12,p(x)}(\tau)-2a_n(p(x))]/n\)，Round16 有限正则性给 4-Lipschitz。若独立证明 \(\sup_\tau\int[f_\tau]_+\le\epsilon_n\)，在一个内部点选择其最大化输入并保留为固定 witness，三角形面积 \(g^2/4\) 给出 \(g\le2\sqrt{\epsilon_n}\)（三角形半径 \(g/4\) 需落在积分区间内；一般半径版为 \(g\le\epsilon_n/(2r)+2r\)）。这一正部版本通过独立核验；实际正部面积估计本身仍开放。

## D8. 输出 spin 分支不是输入 ensemble：实际最大点也有线性坏分支

Round16 的精确静态分解是
\[
K_{n,p}=\bigoplus_j\gamma_j(p)\frac{I_{H_j}}{2j+1}\otimes\Phi_{j,p},
\qquad t_{K_{n,p}}(\tau)=\sum_j\gamma_j(p)t_{\Phi_{j,p}}(\tau).
\tag{D28}
\]
同一个 \(\tau\) 通过不同的 \(\Phi_j\)，并不是把输入分解为 \(\sum_j\gamma_j\sigma_j\) 后通过一个固定信道。因此 D2 的输入 ensemble 稳定性不能直接套在 D28 上。若令 \(a_j=\max_\sigma t_{\Phi_j}(\sigma)\)，则
\[
\sum_j\gamma_j[a_j-t_{\Phi_j}(\tau)]
=\sum_j\gamma_j a_j-t_K(\tau).
\tag{D29}
\]
全局近最大性仅控制右端中的 \(a(K)-t_K(\tau)\)，不控制额外的 \(\sum_j\gamma_ja_j-a(K)\)。后者正是允许分支分别换输入所引入的松弛，不可设为零。

最高自旋 \(j=n/2\) 的重数维数为一，因此 \(\Phi_{\rm top}\) 是常数输出信道，其真实互补完整保留输入。因此
\[
t_{\Phi_{\rm top}}(\tau)=-3S(\tau),\qquad a_{\rm top}=0.
\tag{D30}
\]
对 D2 区间内实际 \(a_n\)-精确最大点，
\[
\boxed{a_{\rm top}-t_{\Phi_{\rm top}}(\tau_*)=3S(\tau_*)>33n/200.}
\tag{D31}
\]
该分支概率严格为正且指数小：
\[
\gamma_{\rm top}(p)=(n+1)[(1-2p/3)(2p/3)]^{n/2}.
\tag{D32}
\]
为核查 D32，使用 \(\Pi_{\rm sym}=(n+1)\int dg\,[U_g|0\rangle\langle0|U_g^\dagger]^{\otimes n}\)。输出集体旋转不变，信道自伴，故
\(\gamma_{\rm top}=(n+1)\operatorname{Tr}\tau[\mathcal N_p(|0\rangle\langle0|)]^{\otimes n}\)。单点算符为 \(\operatorname{diag}(1-2p/3,2p/3)\)，而完整 singlet 位于 \(J_z=0\)，每个 computational 分量恰含 \(n/2\) 个零和一，得 D32。

这是真实输出分支上的严格反例，输入自身是精确全局最大点。它不排除保持概率权重及公共输入耦合的比较；它排除了逐分支无权近最优性要求。

## D9. 测量后丢失量子相关与纠缠形成量：已知对偶的适用范围

以下为 Koashi-Winter 已知定理的重构，非本轮新定理。对纯 \(UAW\)，定义 \(E_f(A:W)\) 为 \(\rho_{AW}\) 所有纯态分解中 \(\sum_xp_xS(\phi_A^x)\) 的最小值。则
\[
\sup_{\mathsf M:U\to X}I(X:A)=S(A)-E_f(A:W).
\tag{D33}
\]
证明：任意 POVM 可细化为 rank-one POVM；条件态 \(\rho_{AW}^x\) 此时纯，细化由熵凹性不能减小 \(I(X:A)\)。反过来，每个纯 ensemble 都由纯化系统上的 POVM 实现：写 \(\rho_{AW}=\sum_i\lambda_i|i\rangle\langle i|\)，任一分解满足 \(\sqrt{p_x}|\phi_x\rangle=\sum_i v_{xi}\sqrt{\lambda_i}|i\rangle\)，其中 \(v^\dagger v=I\)；在标准纯化上取相应 rank-one 测量向量即实现该分解。故最大 Holevo 量恰为 \(S(A)-\min\sum_xp_xS(\phi_A^x)\)，即 D33。

利用 D14 的 \(\alpha=I(U:A)-I(X:A)\)，得到
\[
\boxed{
\inf_{\mathsf M}\alpha
=I(U:A)-S(A)+E_f(A:W)
=S(U)-S(W)+E_f(A:W).
}
\tag{D34}
\]
这解释了为什么将全部量子条件经典化并非只需支付标签的 Shannon 熵。对实际 \(U=B_2\) 的情况，相应纯化 \(W\) 含原参考及另一块环境，尚没有证明 D34 的有效小量界。引入 \(E_f\) 不能被当成已经解决了原优化问题。

## D10. 任意外部量子条件下，同一个输入的 tilted 增益仍由 3ℓ 控制

**定理（有限维、全量子条件、维数无关）。** 固定 \(\tau_A\)、其最小完整纯化 \(\psi_{RA}\)，以及同一个 \(K:A\to B\) 的真实完整 Stinespring \(A\to BE\)。令 \(\omega_{CYA}\) 为 \(\tau_A\) 的任意扩张；\(C,Y\) 可以是任意维数量子系统，但都必须在 \(K\) 作用前作为该同一输入的外部扩张存在。定义
\[
u=I(Y:A|C),\qquad
d_K(Y|C)=I(Y:A|C)+2I(Y:E|C)-2I(Y:B|C),
\quad \ell=I(R:E).
\tag{D35}
\]
则
\[
0\le u-I(Y:B|C)\le\ell,\quad
I(Y:E|C)\le\min\{u,\ell\},
\tag{D36}
\]
\[
\boxed{d_K(Y|C)\le\min\{3u,4\ell-u\}\le3\ell.}
\tag{D37}
\]

**证明。** 首先解释外部扩张的精确作用域：纯化 \(\omega_{CYA}\) 为 \(|\omega\rangle_{CYWA}\)。最小纯化唯一性给一个等距 \(R\to CYW\)，其作用于 \(\psi_{RA}\) 后得到该纯态。迹掉 \(W\) 得到一个 CPTP map \(R\to CY\)，且它与作用于 \(A\) 的 \(K\) 对易。因此可对 \(R\to CY\) 使用保持 \(B,E\) 不变的数据处理。

由等距不变性和链式法则，
\[
v:=u-I(Y:B|C)=I(Y:E|BC)\ge0.
\]
链式法则、CMI DPI 和纯 \(RBE\) 的互补熵，依次给
\[
v\le I(CY:E|B)\le I(R:E|B)=I(R:E)=\ell.
\tag{D38}
\]
另有
\[
I(Y:E|C)\le I(CY:E)\le I(R:E)=\ell,
\]
且因为 \(E\) 由 \(A\) 的局部信道产生，条件 DPI 给 \(I(Y:E|C)\le u\)。最后
\[
d_K(Y|C)=-u+2v+2I(Y:E|C)\le4\ell-u,
\]
以及 \(d_K(Y|C)\le u+2I(Y:E|C)\le3u\)。按 \(u\le\ell\) 或 \(u\ge\ell\) 分情形取两上界的较小者，即得 D37。□

若定义 \(t_K(A|C)=2S(B|C)-2S(E|C)-S(A|C)\)，则熵展开还给
\[
\boxed{t_K(A|CY)-t_K(A|C)=d_K(Y|C)\le3\ell.}
\tag{D39}
\]
所以它控制加入一整个任意外部量子记忆的正得分增量，不必逐个小寄存器累计 \(3\ell\) 的误差。系数 3 对一般信道尖锐：取 \(C\) 平凡，擦去一个与 \(Y\) 最大纠缠的输入子系统并原样传送其余部分，即退化为 A 分支的擦除子系统饱和例。

还有一个更简洁的条件结构（由主控提出，本分支独立核验）。纯化 \(\rho_{CA}\) 为 \(CWA\)，输出 \(CWBE\) 纯，故
\(S(B|C)=S(E|W)+S(A|C)\)。逐项代入可得
\[
\boxed{
t_K(A|C)-S(A|C)
=2[I(C:E)-I(W:E)],\qquad
|t_K(A|C)-S(A|C)|\le2\ell.
}
\tag{D40}
\]
因为 \(CW\) 是 \(A\) 的完整纯化，两个环境互信息都属于 \([0,\ell]\)。常数 2 的绝对值界已在 \(C\) 平凡时由 \(t-S=-2\ell\) 达到；擦除子系统例中也能达到正号端点。不能把互补条件熵 \(S(B|C)\) 直接等同于 \(S(E|W)\)，二者之间的 \(S(A|C)\) 项不可漏掉。

**与近最优性的关系。** 对原渐近近最优类已经独立知道 \(\ell=o(n)\) 时，D39 给统一的外部量子条件信息控制；它不需要整体迹距离解耦。有限 \(\varepsilon\)-近最大性本身没有在此被证明可给一个有效小 \(\ell\)。此外，把 \(A=A_1A_2\) 作为同一个输入时，内部 \(B_2\) 不是其预先存在的外部扩张；把它当作 \(A_1\) 的外部条件时，所需 \(\ell\) 是局部边缘以 \(RA_2\) 为完整纯化的泄漏，而非联合 \(I(R:E_1E_2)\)。所以 D39 没有免费支付跨块局部重优化。

## 结论和剩余接口

本分支确立了：低熵经典分解的加权近最优稳定性；实际近最优类内不能作无权后选择的严格障碍；有符号量子记忆余项的完整参考双 Bob 表达；从确定初始自旋出发的零历史误差公式；以及实际最大点上无符号经典化成本必为线性大的校准。

它们没有给出 \(r_I(n,\eta)\) 的有效次线性界。D35-D39 说明，同一个输入的外部量子条件已可由完整泄漏直接控制；关键缺口应定位在内部因果条件和有效泄漏收敛。下一步的非平凡物理内容必须控制 D22 的有符号组合或其真正需要的局部重优化补偿，而不是把 \(\alpha\) 本身统一压成小量。D28-D32 还要求始终保留分支的公共输入耦合；分别优化分支会引入一个未支付的松弛。


\clearpage

# 主控：Petz 回流的完整算子模式与均匀输入的曲率

本节是实际信道的二次型工具，不是容量上界。其表示论输入是文献已有的两行矩形 Kronecker 平方公式；具体应用于本轮真实 Petz 回流和 BKM 曲率的步骤在此逐项推导。全部 log 为 bit，BKM 核的积分采用自然对数。

## S1. 固定对象与引用范围

n=2m，A=M_(n,0) 是完整 singlet，d=dim A=Cat_m，U_pi 为 S_n 在 A 上的不可约实酉表示，形状 (m,m)。K_s 是实际局部退极化限制，R_s 是 kernel/PROOFS.md K17 的 CPTP Petz 回流，P_s=R_s K_s。B 分支 K19 已证明 P_s 保幺、HS 自伴、HS 半正定；K40 以下给出真实小时间导数。

以下引用已知定理，而非宣称新发现：

Manivel, arXiv:0809.3710；Bessenrodt-Bowman, arXiv:1609.03596v1, Proposition 3.3(ii)。定义
\[
\mathscr L_n=\{\lambda\vdash n:\ell(\lambda)\le4,\ \lambda_i\text{ 全偶}\}
\ \cup\ \{\lambda\vdash n:\ell(\lambda)=4,\ \lambda_i\text{ 全奇}\}.
\tag{S1}
\]
则 S_n 的 Kronecker 平方是
\[
[(m,m)]\otimes[(m,m)]=\bigoplus_{\lambda\in\mathscr L_n}[\lambda],
\tag{S2}
\]
每项重数一。这是完整算子空间的表示分解，与物理 Hilbert 空间的总 spin 分支 j 是不同的分解。

## S2. 应用于真实 P_s：多项式数目的算子特征值

实表示自对偶，因此 conjugation 表示 End(A) 的 character 是 chi_(m,m)^2，S2 给
\[
\operatorname{End}(A)=\bigoplus_{\lambda\in\mathscr L_n}\mathcal V_\lambda.
\tag{S3}
\]
每个 V_lambda 的维数 f^lambda 可为指数大。HS 正交投影为
\[
\mathsf P_\lambda(X)=\frac{f^\lambda}{n!}
\sum_{\pi\in S_n}\chi_\lambda(\pi^{-1})U_\pi XU_\pi^*.
\tag{S4}
\]
K_s、均匀输入 omega=I/d 的输出，以及 R_s 均 S_n 协变，故 P_s 与 conjugation 表示交换。由复 Schur 引理和重数一，存在标量
\[
\boxed{P_s=\sum_{\lambda\in\mathscr L_n}\mu_\lambda(s)\mathsf P_\lambda,\qquad0\le\mu_\lambda(s)\le1.}
\tag{S5}
\]
下界由 K19 的 HS 半正定性给出；上界由 P_s 保迹保幺 CP 及 Kadison：
Tr[P_s(X)^*P_s(X)]<=Tr P_s(X^*X)=Tr X^*X。平凡表示由 I 生成，故 mu_(n)=1。

令 p_<=4(k) 为 k 的至多四部分划分数（k<0 时为0）。S1 的偶/奇参数化给
\[
|\mathscr L_n|=p_{\le4}(m)+p_{\le4}(m-2)
\le\binom{m+3}{3}+\binom{m+1}{3}=O(n^3).
\tag{S6}
\]
最后一式由去掉弱降序约束、改数四元非负 composition 得到。S4 的直接实现仍需 factorial 求和；S5/S6 既不声称高效构造全部投影，也不把任意输入态降为多项式维。

## S3. 随机换位初始生成元的完整谱

B 分支从真实单 Pauli 误差与 rest-spin recoupling 推导了
\[
\dot P_0=\frac2{n+4}\sum_{1\le i<j\le n}(\operatorname{Ad}_{U_{(ij)}}-\mathrm{id}).
\tag{S7}
\]
这里仅为 s=0 导数；P_s 不是由此生成元产生的有限时间半群。

中心群代数元素 C=sum_(i<j)(ij) 在 [lambda] 上作用为 content sum
\[
\varkappa_\lambda=\sum_{(a,b)\in\lambda}(b-a)
=\frac12\sum_a\lambda_a(\lambda_a-2a+1).
\tag{S8}
\]
这是标准 S_n 中心 character 恒等式，可由 Jucys-Murphy 元素沿 Young branching 的逐盒本征值 b-a 相加得到。将 S8 应用于 S7 的 conjugation 表示每个不可约块，得到
\[
\boxed{\dot\mu_\lambda(0)
=-\frac2{n+4}\left[\binom n2-\varkappa_\lambda\right].}
\tag{S9}
\]
对于 n>=4，S1 中除 (n) 外最大 content 在 (n-2,2) 达到。理由：content 随 dominance 严格递增（将一盒从较低行移动到更高行时增加 column-row），任意非平凡偶划分受 (n-2,2) 支配；全奇四行划分也受它支配。因此最小非零衰减率是
\[
\boxed{\frac{4(n-1)}{n+4}.}
\tag{S10}
\]
这只是均匀参考 Petz 回流的小时间二次型谱隙，不是实际逻辑信息损失率，也不是 code-adapted decoder 的容量约束。

## S4. 一条全参数反事实检验：有限时间确实不是换位半群

n=4 的 sign 模式为 B K27-K30 的 chiral Y，
\[
\mu_{(1,1,1,1)}(s)=\frac{\lambda^6}{\gamma_0(s)},\quad
\gamma_0(s)=\frac{1+2\lambda^2+5\lambda^4}{8},\quad\lambda=e^{-s}.
\tag{S11}
\]
S9 预测其初始导数 -3；直接微分 S11 也给 -3。然而
\[
\gamma_0(s)-\lambda^3
=\frac{(1-\lambda)^2(5\lambda^2+2\lambda+1)}8>0
\quad(0<\lambda<1),
\]
故 mu_sign(s)<lambda^3=e^(-3s)。若把 S7 错当作整个有限时间的半群生成元，就会得到错误的等号。初始二阶系数也不同：mu_sign''(0)=7，而 e^(-3s) 的二阶导数为9。

## S5. 均匀输入的完整 BKM Hessian 也按这些算子模式对角化

记 omega_B=K_s(I/d)，omega_E=K_s^c(I/d)。对 Hermitian X 定义自然对数 BKM 核
\[
\mathcal T_\rho(X)=\int_0^\infty(\rho+zI)^{-1}X(\rho+zI)^{-1}dz.
\tag{S12}
\]
全部逆都限制在 rho 的支撑内。由于 I/d 在整个 A 上正定，任意 X 的两个输出都位于相应参考的支撑，故积分二次型有限。

实际输出 omega_B 在每个 H_j tensor M_j 块内为标量，且 K_s(X) 具有相同块结构，故两者交换。K17 的 Petz 公式化为
\[
P_s(X)=\frac1dK_s^*(\omega_B^{-1}K_s(X)),
\]
从而
\[
g_{\omega_B}(K_sX)=d\langle X,P_sX\rangle_{HS}.
\tag{S13}
\]
再定义正自伴 superoperator
\[
F_s=\frac1d(K_s^c)^*\mathcal T_{\omega_E}K_s^c.
\tag{S14}
\]
K_s^c 的 S_n 协变及 omega_E 的相应不变性保证 F_s 与 input conjugation 表示交换（canonical Pauli Stinespring 中只是同时置换 Pauli 词）。由 S3，F_s=sum_lambda nu_lambda(s) P_lambda，nu_lambda>=0。

对于任意 traceless Hermitian X、tau_epsilon=I/d+epsilon X，熵 Hessian S''=-g/ln2 给
\[
\boxed{\left.\frac{d^2}{d\epsilon^2}t_{K_s}(\tau_\epsilon)\right|_{\epsilon=0}
=\frac d{\ln2}\sum_{\lambda\ne(n)}
[1-2\mu_\lambda(s)+2\nu_\lambda(s)]\|\mathsf P_\lambda X\|_2^2.}
\tag{S15}
\]
均匀输入的一阶梯度因 S_n 不可约协变性而正比于 I，故在无迹方向驻定。S15 将其二阶必要条件化为 O(n^3) 个 scalar 符号条件；若所有非平凡系数严格负，则有限维 Taylor 定理给严格局部最大。若仅为半负，仍需更高阶检查；本节不声称已高效算出所有 nu_lambda，也不把局部条件当成全局最大性证书。

## S6. 为什么它还不是 tight bound

A 分支独立证明均匀输入的得分是 n[1-2h4(p)]+O(log n)，而原优化可利用非均匀码态。全域 t-凹性甚至在实际模型上有线性反例。因此不能把最优输入平均到 I/d，再只检查 S15。

S3-S15 给的是保留全部算子阶的谱接口；它能检验均匀参考的曲率、识别不同不可约模式，并校准错误半群近似。要进入最终容量结论，还须控制最优态支持上的、依赖输入参考的非交换条件量。投影到最优码空间通常破坏 S_n 不变性，S3 的无重数性质不会自动传递给该投影。

## 可复核证书

verification/verify_kronecker_spectrum.py 用独立 Murnaghan-Nakayama 字符递归和 conjugacy-class 有理求和，核查有限 n 的完整 Kronecker 平方；以 hook-length 维数式核查更大 n 的全维数；另核查 content 最大值与 S10。全 n 定理的证明依赖明确引用的已知 S2，不由有限脚本外推。


\clearpage

# 主控：绝对近最优输入仍可需要指数大的相关滤波器

这是本轮实际 K_(n,p)^tensor2 输入域内的严格障碍。它不否定任何有效 G_n 界，也不否定有概率权重、平滑或带局部重优化补偿的比较；它只排除从近最优性直接推出 unsmoothed max-relative-entropy 相关滤波成本很小。

## F1. 对象

n 为偶数且 n>=4，A=A_n=M_(n,0)，d=Cat_(n/2)>=2。K=K_(n,p) 是本轮真实完整信道。记
\[
b=b_n(p)=\max_{\omega\in\mathcal S(A\otimes A)}t_{K^{\otimes2}}(\omega),\quad
t(\omega)=2S(B)-2S(E)-S(\omega).
\]
有限维紧性与熵的连续性保证最大点 Omega 存在。对任意纯输入 sigma，BE 纯，故 t(sigma)=0；任意输入 t=S-2I(R:E)<=S<=2log d。因此0<=b<=2log d<=2n。

## F2. 对每个实际最大点选择低边缘权重子空间

写 Omega_i 的特征值升序为 a_1<=...<=a_d。取 r=floor(d/2)。必有 a_r<=2/d：否则至少 d-r+1>d/2 个特征值大于2/d，迹大于1，矛盾。令 S_i 为最低 r 个本征向量的 span；在该子空间内
\[
\Omega_i|_{S_i}\preceq(2/d)I_{S_i}.
\tag{F1}
\]
选择任意正交基，定义 S_1 tensor S_2 上的最大纠缠纯态 Phi_r，其边缘为 I_(S_i)/r。

对0<theta<1，令
\[
\tau_\theta=(1-\theta)\Omega+\theta\Phi_r.
\tag{F2}
\]
这是完整 A_n tensor A_n 内的合法实际输入。

## F3. 无未知容量的绝对近最优证书

对二元混合采用精确 Holevo 恒等式
\[
t(\tau_\theta)-(1-\theta)t(\Omega)-\theta t(\Phi_r)
=2\chi_B-2\chi_E-\chi_A.
\]
每个 Holevo 量在[0,h2(theta)]，故右端>=-3h2(theta)。利用 t(Phi_r)=0 得
\[
\boxed{0\le b-t(\tau_\theta)
\le\theta b+3h_2(\theta)
\le2n\theta+3h_2(\theta).}
\tag{F3}
\]
取 theta=n^-2，右端2/n+3h2(n^-2)->0。此处是绝对误差趋于0，不仅是o(n)的 rate 误差；没有使用未知Q、未知收敛阈值或数值求出的近最大点。

## F4. 最大相对熵相关仍为广延

记 tau_i 为 tau_theta 的两个边缘。S_i 是 Omega_i 的谱子空间且 Phi_r 的边缘正比于其投影，因此
\[
\tau_i|_{S_i}\preceq(2/d+\theta/r)I_{S_i}\preceq(5/d)I_{S_i},
\tag{F4}
\]
最后用 r>=d/3（对所有整数d>=2成立）和 theta<=1。因此
\[
\langle\Phi_r|\tau_1\otimes\tau_2|\Phi_r\rangle\le25/d^2,
\quad
\langle\Phi_r|\tau_\theta|\Phi_r\rangle\ge\theta.
\tag{F5}
\]
由于任何双体态都支撑于其边缘支撑的张量积，Dmax(tau_theta||tau1 tensor tau2) 有限。若 tau_theta<=2^q tau1 tensor tau2，则用 F5 测试该算子不等式，必有 theta<=2^q 25/d²。因此
\[
\boxed{D_{\max}(\tau_\theta\Vert\tau_1\otimes\tau_2)
\ge2\log_2d+\log_2\theta-\log_2 25.}
\tag{F6}
\]
中央二项式系数是 n+1 项中最大的一项，故
\[
d=\frac{\binom n{n/2}}{n/2+1}
\ge\frac{2^n}{(n+1)(n/2+1)}.
\]
于是 theta=n^-2 给完全显式的
\[
\boxed{D_{\max}(\tau_{n^{-2}}\Vert\tau_1\otimes\tau_2)
\ge2n-2\log_2[(n+1)(n/2+1)]-2\log_2n-\log_2 25
=2n-O(\log n).}
\tag{F7}
\]
本定理只使用上述下界。不应假设这种以真实边缘乘积为参考的 Dmax 有维数上界：即使 d=2，概率为1-theta与theta的完全相关经典二元态也有 Dmax>=-log2(theta)。这与另一些采用自由优化参考态定义的 max-information 不同。

## F5. 对实际参考依赖 Petz 因子分解的意义

B 分支独立推导：对 tau=tau12、tau_cross=tau1 tensor tau2、sigma=K^tensor2(tau)、sigma_cross=K(tau1)tensorK(tau2)，
\[
R_\tau^{K^{\otimes2}}
=\operatorname{Ad}_{A_\tau}\circ(R_{\tau_1}^K\otimes R_{\tau_2}^K)
\circ\operatorname{Ad}_{B_\tau},
\quad
A_\tau=\tau^{1/2}\tau_\times^{-1/2},\quad
B_\tau=\sigma_\times^{1/2}\sigma^{-1/2}.
\tag{F8}
\]
逆在支撑内取；Bob 的 sigma 在正噪声下全秩。输入相关滤波器满足
\[
\|A_\tau\|_\infty^2
=2^{D_{\max}(\tau\Vert\tau_\times)}.
\tag{F9}
\]
F3/F7 因而证明：即使实际输入的绝对最优得分缺口趋于0，F9也可达到2^(2n-O(logn))。这不表示整个 R_tau 的实现有此资源代价；R_tau 本身是CPTP，两个非TP滤波器之间可能有抵消。它排除的是分别按最坏算子范数支付每个滤波器并期待由近最优性得到次线性log成本的路线。

余下可行方向包括：保持概率权重、在实际态上估计滤波而非最坏范数、带明确平滑代价的比较，或者让该项与局部得分信用抵消。本节没有证明其中任何一个足以控制G_n。


\clearpage

# 第十七轮最终独立数学审查

**结论：在明确声明的作用域内，通过。最终 tight rate、有效物理增益尾界、噪声缓冲余项和新的容量数值区间仍然开放。**

本次审查独立核对了熵展开、完整参考、真实互补、维数归一化、优化顺序、显式误差和文献适用条件。多个同源模型的一致意见本身不作为数学证据。

## 1. 外部量子条件的有限控制

D35-D40 与 A 分支相应结论通过。对同一个输入 A 的预先存在的任意外部扩张 CYA，条件得分增量 d(Y|C) 满足 min{3u,4ell-u} 上界，因此至多 3ell，其中 u=I(Y:A|C)。证明中通过完整纯化 R 到 CY 的通道使用条件数据处理，量子条件维数不进入常数。

若 CWA 为纯化，则 t(A|C)-S(A|C)=2[I(C:E)-I(W:E)]，绝对值至多 2ell。这里 S(B|C)=S(E|W)+S(A|C)，不能漏掉最后一项。

这些结果控制相容的外部量子条件，不把联合输入内部生成的 B2 当成预先存在的外部扩张。局部边缘的完整参考须扩大为 RA2，局部泄漏可以广延。有限 epsilon 近最大性尚未导出有效小泄漏。

量子测量有符号余项的双 Bob 损失表达通过。从确定总自旋 0 出发，历史成本精确为零。经典 ensemble 的低噪声前缀预算也成立，不要求同一输入在较低噪声处仍近最优。

## 2. 真实重数跃迁、反向信道和完整熵流

B 分支 K3-K23 通过。伴随因子 d_k/d_j、经典平衡权重 d_j m_j、归一化反向因子 m_k/m_j 均正确。完整矩阵值过程在平稳参考下的 Petz 反向是自身；这保留全部量子重数。

已知熵增益与伴随恢复不等式在实际分支上的维数修正正确。条件互信息损失是 E^{CY}-E^C，不能删除背景 E^C，也不能由两个分别的下界控制其差。一次完整增噪的三个非负熵流及其相减得到的历史项均正确。

完整 Bob 到合法 singlet 的平坦参考 Petz map 是 CPTP；其 normal return 保幺、HS 自伴、HS 半正定。但它一般不是幂等条件期望。

## 3. 交换生成元、完整谱及平坦曲率

B 分支 K37-K54 通过。真实均匀参考 Petz return 的初始生成元为 2/(n+4) 乘全部交换共轭跳跃之和。diamond Taylor 余项为 (45n²-33n)s²/16；与交换半群比较的 77n²s²/16 上界正确。误差仅在 ns 很小时自动小，不能由此替代固定正噪声窗口。

主控谱文件 S1-S15 通过。独立读取的一手文献 Bessenrodt-Bowman 1609.03596 Proposition 3.3(ii) 与所引用的无重数 Kronecker 平方公式一致。协变性与 HS 半正定性给出各模式特征值位于 [0,1]；content 公式给初始衰减率与第一谱隙 4(n-1)/(n+4)。n=4 手性模式的二阶导数为 7，区别于错误有限时间半群的 9。

平坦 BKM 核的互补输出协变性成立；Bob 的平坦输出在每个 Schur 块上为标量。因此 Hessian 的 1-2mu+2nu 系数及 d/ln2 因子正确。全严格负系数只保证严格局部最大；半负仅为必要条件，不是全局优化证书。

## 4. 局部重优化、固定见证和因果信用

C 分支的 4-Lipschitz 常数、近最优管、固定见证正部面积、双侧及单侧三角形常数、缓冲指数 alpha/(beta+2) 均通过。证明固定同一个见证贯穿积分，不交换 max 与积分；有符号面积不能替代正部面积。

三条得分轨迹各自使用自己的完整纯化。一般有限窗口误差是 4log2(n/2+1)；无噪声锚点时旧标签都确定，误差精确为零。熵匹配局部输入存在，但其有噪声得分质量尚未证明。

C17.30-44 的因果分解通过：联合得分差等于 AX、条件环境相关、两个负条件项及局部信用的精确组合。条件数据处理给增益至多 3AX-delta2-C_X。小 kappa 受限类定理有效；所有必要近最优输入属于该类这一点未证明。替换端点与反退化边界的严格校准正确，且均声明在紧目标区间之外。

优化值的几乎处处响应身份不要求最优态路径光滑。固定输入的互补输出秩在正噪声邻域不变，支撑上的熵可微性及活跃斜率论证正确。

## 5. 实际近最优障碍及作用域

- 输入 ensemble 的平均缺口至多 epsilon+chi_A，尾界正确；不能直接套到同一输入通过不同输出 spin 分支的情形。
- 实际输入可在绝对缺口趋零时含有罕见、线性坏得分的后选择分支；证书只用有限最大点存在性和纯态混合，不用未知 Q。
- 实际精确最大点也有正概率、指数小权重的最高 spin 替换分支，其分支得分缺口线性大。必须保留权重和公共输入耦合。
- 完整纯化的测量可以在实际最大点上丢失广延无符号相关，同时有符号余项为负广延量。因此不能要求所有外部记忆的无符号经典化成本很小。
- 主控 F1-F9 的实际相关滤波障碍通过：theta=n^-2 的纯纠缠混合将绝对最优缺口压到零，却仍给 Dmax 至少 2n-O(log n)。最终文本没有对以真实边缘乘积为参考的 Dmax 错设维数上界。它排除分别支付未平滑最坏滤波范数，不排除有权重、平滑或补偿的估计。
- 实际平坦输入的全域线性障碍及 flagged 证书参数的下界正确；用于该障碍的平坦态不是近最优态。
- 高秩内层四-spin singlet 加外层稳定子码满足全部单物理 Pauli 的 exact KL 条件。合法码自适应恢复没有一阶 fidelity 损失，均匀参考 Petz 则有。该结论只是固定 n、小噪声校准，不是原正噪声渐近近最优反例。

## 6. Observable-shadow 条件证书

A32-A37 通过。独立打开 2607.24693v3 并核对主文 Eq.(3)-(4) 的充分定理。虚拟旗标在两侧保留相同的 I(Y:C)，精确抵消后得到条件比较。相对熵差的参考边缘项 D(rho_U||sigma_U) 被保留。

固定信道对的 Schur 块约束确为关于 J 的 SDP；这不是把非凸 t 最大化变成 SDP。实际小参数证书尚未构造。列向量化的小记号问题已修正，不影响完全正性推导。

## 7. 三个精确脚本回放

三个最终脚本均由 D 运行并通过，使用标准库整数和有理数：

1. audit/certify_nearoptimal_obstructions.py：独立重建四-qubit singlet 核及纯输入；严格整数熵证书；解析包络恒等式。
2. kernel/verify_reversible_chiral.py：8 组，包括完整物理投影、纯 Pauli weight 手性、实际平衡及 Petz 模式、单物理错误生成元。
3. verification/verify_kronecker_spectrum.py：38 组，包括独立字符、维数和 content 检查。

全块长、全参数结论依赖完整解析证明和明确引用的已知定理，不从有限回放外推。

## 8. 主控整合及概要最终核查

root/INTEGRATED_CAUSAL_BRIDGE.md 的 M17.1-M17.7 与 report/OVERVIEW.zh.md 通过。条件理想熵身份、带符号双记忆损失、无历史误差、局部完整参考、精确因果信用分解及系数 3 均正确。概要区分固定参考局部结构、实际近最优范围、尚未证明的物理面积预算，以及有效 G 收敛与解析 rate 匹配。

**仍缺失的物理桥梁：** 对内部因果与量子重数损失的补偿组合，或固定近最优见证的正部面积，证明显式可累计预算；再与同一模型下的可达率匹配。上述审查没有将任何尚未证明的预算提升为结论。


\clearpage

# 主控一手文献核对与迁移边界

本轮检索日期为2026-10-20。以下是为本轮具体证明接口选择的文献，不声称穷尽整个领域。主控实际打开并核对的材料列于此；分支额外读取的源及详细范围见各分支 LITERATURE.md。

## 信道比较与量子参考

1. **Zhu-Wang, Quantum incapacity from observable shadows, arXiv:2607.24693v3 (2026-10-05).** 主控读取当前HTML主文§2及补充S2的结构和定理位置；A、D详细核查BKM、outer-CP与支撑定理。https://arxiv.org/html/2607.24693v3 。旧v1/v2题名不同，不能用旧摘要代替最新定理。可迁移的是可检查的完全比较证书思想；本轮未构造实际近最优支持上的证书。实际全输入tilted比较有独立线性障碍。
2. **Hirche-Rouzé-Stilck França, On contraction coefficients, partial orders and approximation of capacities for quantum channels, arXiv:2011.05949v4; Quantum6,862(2022).** 主控前置核查§2.1、Lemma3.1及容量定理量词；A、D再次核对。https://arxiv.org/html/2011.05949v4 。普通ensemble、单参考BKM条件不能替代complete比较。
3. **Winter-Yang, Potential capacities of quantum channels, arXiv:1505.00907v5.** 主控核查摘要与此前已读任务定义；C核读相关定理。https://arxiv.org/abs/1505.00907 。Hadamard coherent-information可加性不是本任务t=2Ic-S可加性，也不提供内部量子条件的免费消除。

## 熵流、恢复与完全不等式

4. **Buscemi-Das-Wilde, Approximate reversibility in the context of entropy gain, information gain, and complete positivity, arXiv:1601.01207v3; PRA93,062314(2016).** 主控核对一手摘要，B核读定理。https://arxiv.org/abs/1601.01207 。一般entropy-gain/adjoint remainder是已知结果；B对实际重数维数修正和Petz反向给自足Jensen推导。不能把完整熵耗散的恢复界直接用于其条件差。
5. **Gao-Rouzé, Complete entropic inequalities for quantum Markov chains, arXiv:2102.04146v3.** 主控核对一手摘要，B读取相关完整定理与条件。https://arxiv.org/abs/2102.04146 。环境维数无关的熵不等式很有用，但与本轮有符号条件耗散不是同一个量。
6. **Capel-Lucia-Pérez-García, Quantum conditional relative entropy and quasi-factorization of the relative entropy, arXiv:1804.09525v2.** 主控核对一手摘要，作为条件相对熵和张量化方向。https://arxiv.org/abs/1804.09525 。未引入未经核对的quasi-factorization常数。
7. **Berta-Sutter-Walter, Quantum Brascamp-Lieb Dualities, arXiv:1909.02383v3; CMP2023.** 主控读取全文HTML的主定理结构，B/C核查具体假设和proof。https://arxiv.org/html/1909.02383v3 。可借鉴熵不等式与算子指数不等式的对偶；不能把Bob当作自由变量，因K逆不自动为正映射；generic tensorization不成立。

## 量子/经典条件与纠缠

8. **Koashi-Winter, Monogamy of entanglement and other correlations, arXiv:quant-ph/0310037.** 主控打开一手PDF并定位§II；A/C/D核读Theorem1及测量纯化证明。https://arxiv.org/pdf/quant-ph/0310037 。给出经典提取与剩余纠缠的确切对偶。高维E_F值仍未知；不能把一个新的convex-roof优化定义当成已解决的补偿机制。
9. **Fawzi-Renner, Quantum conditional mutual information and approximate Markov chains, arXiv:1410.0664.** D核读相关定理。https://arxiv.org/abs/1410.0664 。小CMI与恢复的量词正确，但原问题ell=o(n)不等于全态trace解耦，且条件恢复映射不自动是合法局部输入提取。

## 近期跨任务线索

10. **Kun Fang, Entanglement cost of quantum depolarization, arXiv:2610.00187v1.** 主控核读PDF§3 Lemma2/3及其张量化步骤，C细读方法。https://arxiv.org/pdf/2610.00187 。有用方法是选取偏置参考与生成元，把Dirichlet形式调到目标凸函数的支撑线，再用已证张量化。这是制备cost，不能把其等式当作distillation或Q的精确值；本轮没有迁移其结果成为容量定理。
11. **Baghali Khanian-Leung-Smith, From Permutation Symmetry to Communication Bounds and Additivity, arXiv:2610.02176v1.** 主控读取主文引言和定理范围，C核查完整假设。https://arxiv.org/html/2610.02176v1 。该文对输入的全物理S_n置换不变性有要求，不能替换为集体SU(2)的singlet条件。任意重数输入正是必须保留的逻辑内容。
12. **Dong等, arXiv:2606.17729v3；Gao-Wang, arXiv:2609.20753v2.** B/C核查引用版本和定理条件。https://arxiv.org/abs/2606.17729 ，https://arxiv.org/abs/2609.20753 。调谐qubit semigroup的精确张量化是方法线索；two-conditional-expectation定理不能直接用于本轮不幂等的Petz normal return。详细读取范围以分支记录为准。

## 对称群与完整算子模式

13. **Manivel, A note on certain Kronecker coefficients, arXiv:0809.3710, Theorem1.** 主控打开一手PDF，核读定理与Schur-Weyl解释。https://arxiv.org/pdf/0809.3710 。两行矩形的Kronecker平方无重数是已知定理；本轮将其应用于实际Petz回流和均匀输入BKM谱。
14. **Bessenrodt-Bowman, Multiplicity-free Kronecker products of characters of the symmetric groups, arXiv:1609.03596v1, Proposition3.3(ii).** 主控及D独立核对全文中的精确公式。https://arxiv.org/html/1609.03596v1 。主控另用精确字符递归检验有限n，并明确不以有限检验代替文献中的全n定理。

## 没有完成的迁移

上述材料尚未提供实际最优态族的衰减正部面积、有效r_I(n,eta)、近最优支持上的小完全比较误差，或最终解析rate的饱和构造。没有查到某个现成定理不构成新颖性证明；多个分支的一致意见也不能代替解析推导和证书。


\clearpage

# A 分支一手文献核查

检索日期：UTC 2026-10-20。不是穷尽式综述；下列注明实际读取位置、可迁移结论与不满足的条件。所有新有限恒等式在 PROOFS.md 自行给出推导，不依赖二手摘要。

## 1. Zhu-Wang：可观测量 shadow 的参考完全证书

- **当前版本**：Chengkai Zhu, Xin Wang, *Quantum incapacity from observable shadows*, arXiv:2607.24693v3，2026-10-05。旧 v1 标题为 *Quantum Incapacity beyond No-Cloning and PPT Mechanisms*，检索摘要仍可能返回旧标题。
- **一手链接**：https://arxiv.org/abs/2607.24693 ，https://arxiv.org/pdf/2607.24693 。HTML 未能取得，PDF 已读。
- **实际读取**：主文 §2、§3；SM S2.1-S2.3，尤其 Proposition S4、Theorem S5、Lemma S6、Lemma S2、Lemma S7；qutrit 例子主文 Eq.(8) 与 SM 结论位置。未声称逐项重验全部38页的 activation 构造。
- **通用定理的准确内容**：同输入信道 M,N，固定复线性保持伴随 J，J†M=N；外层映射 Δ_J(τ)=L_(Nτ)-J† L_(Mτ)J 从输入代数到 HS(B) 上算子的代数为 CP。该 CP 性等价于所有有限量子参考下的方差收缩。由 left/right quadratic weights、逆算子变分和 BKM 积分得到全参考相对熵比较。支撑压缩和共同混合正规化处理边界。
- **可用之处**：显示“不可物理实现的 signed observable lift”可以给出真正 complete 的信息不等式；解释为何 BKM 矩阵的外层 CP 因子分解比单个数值 Hessian 正性强。
- **不能迁移之处**：我们的最大点条件只在一个输入参考及其支持、未量子放大后成立；不满足其 all-state/all-reference 假设。qutrit rank-three defect 不是退极化完整 singlet 的证书。其容量为零结论不直接针对当前 t=2Ic-S 最大化。
- **本分支的新应用/障碍**：用合法 flagged 比较信道写出 tilted 量（A27/A28），包含参考边缘相对熵项；实际全域 tilted 比较被 A25 的有限线性障碍排除。只保留近最优/支持/补偿方向的启发。


## 2. Hirche-Rouzé-Stilck França：普通、complete 与 fully quantum 比较

- *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, arXiv:2011.05949v4；Quantum 6,862 (2022)。
- 一手全文：https://arxiv.org/html/2011.05949v4 。
- 实际读取：§2.1 的 preorder 定义和 reference 量词；§3.1，尤其 Lemma3.1 tensorization；§4 的近似比较与容量适用范围。
- 可用：必须保留量子参考，固定参考必要条件不能直接成为 tensor-stable channel order。相对熵通过仿射 BKM 积分的比较需要沿路径每一点成立。
- 不能用：普通 ensemble 检验、一个最大点的 BKM 正性，均不是其 complete 量词；不能把本模型的互补某个边缘代替完整 complement。


## 3. Koashi-Winter：纠缠与经典相关的互补

- *Monogamy of entanglement and other correlations*, arXiv:quant-ph/0310037，PRA69,022309 (2004)。
- 一手 PDF：https://arxiv.org/pdf/quant-ph/0310037 。
- 实际读取：§II 定义 I^← 及 Theorem1 的 E_F+I^←=S 等式和其纯化/测量证明。
- 启发：测量保留的经典信息与未测余系统应成对处理；不能只要求一个正的“量子相关量”消失。A11-A16 保留了当前目标的有符号 Bob 项，并用纯态 CMI 对偶得到两个互补记忆下的实际损失。
- 未借用：没有把 E_F 或 discord 的优化值当成已知，也没有从其等式推出实际 nearmax 类的次线性 discord；A16 由基本熵展开自行证明。


## 4. Datta-Hirche-Winter：quantum information bottleneck

- *Convexity and Operational Interpretation of the Quantum Information Bottleneck Function*, arXiv:1810.03644v3 (2019)。
- 一手全文：https://arxiv.org/html/1810.03644v3 。
- 实际读取：模型 Eq.(4)/(5)，§III Theorem1 的 flagged convexification 思路，§V privacy-funnel 与非加性讨论。
- 启发：有量子 side information 的固定边缘优化应保留其物理来源；输入无关旗标给互信息的精确加权和，可构造 A27 的合法比较对象。
- 边界：优化曲线的凸性/凹性不推出多拷贝目标加性；该文的 bottleneck/privacy-funnel 任务不是当前 noisy-EPR task，未借用其 operational formula。


## 5. Devetak；Devetak-Winter：已知 coding lower bound

- Devetak, *The private classical capacity and quantum capacity of a quantum channel*, arXiv:quant-ph/0304127v6，IEEE TIT51,44-55 (2005)。
- 一手 PDF：https://arxiv.org/pdf/quant-ph/0304127 。读取 Theorem5 的直接编码部分及 §5 capacity equivalence；直接部分说明任意输入的 Ic 可达。
- Devetak-Winter, *Distillation of secret key and entanglement from quantum states*, arXiv:quant-ph/0306078；一手 PDF：https://arxiv.org/pdf/quant-ph/0306078 。读取 Theorem10 hashing inequality及邻近上下文。
- 在当前 Pauli 参数下，物理 I/2 输入 Bob 熵为1、完整环境熵为 h_4(p)，故已知 Q(N_p)\ensuremath{\ge}max{0,1-h_4(p)}。这只用于 A26 的全域 concavity 定性障碍；不是新可达率，也不供应任何未知的收敛速度。
- A25 的显式全有限障碍不使用该编码定理。


## 未直接使用的线索

- Quantum-information-bottleneck algorithm arXiv:2208.10342：查到一手摘要，HTML访问失败，没有引入算法收敛常数或将其当作非凸 t 全局证书。
- 全部证明都不以“未查到既有结果”作为原创性证据。


\clearpage

# B 分支一手文献核对：恢复、完整熵耗散与非交换对偶

本记录区分“读到主定理及证明”“只读摘要/检索入口”。没有以二手评述或搜索摘要代替定理的假设。下列一般结果归属既有文献；PROOFS.md 中实际 singlet/multiplicity 通道的具体公式在本轮独立推导，未作首次性声明。

## 1. Buscemi-Das-Wilde：entropy gain 的伴随余项

- 原文：https://arxiv.org/html/1601.01207v3
- 论文：Approximate reversibility in the context of entropy gain, information gain, and complete positivity；PRA 93, 062314 (2016).
- 实际阅读：Section II 的有限维记号；Section III Theorem1 (31) 及 proof (32)-(35)；Section III.3 Corollary2 (50)-(53)。未将 Section IV 的全部 measurement-compression 结果作为已核验输入。
- 已知结论：entropy gain 下界为到 adjoint-roundtrip 的相对熵；证明是 log 的 operator Jensen，并可保留任意量子 side information。
- 本轮使用：实际 Lambda_(k<-j) 的输入/输出维数不同，必须加入 log(m_j/m_k)，并把 adjoint 乘以 m_k/m_j 变成真正 CPTP reverse。见 K10/K11。
- 不能推出：条件 MI loss 是 E^(CY)-E^C，分别的 entropy-gain 下界不能直接相减成恢复界。K31 给实际全通道/分支反例说明背景项不可删除。

## 2. Gao-Rouzé：Complete Entropic Inequalities for Quantum Markov Chains

- 原文：https://link.springer.com/article/10.1007/s00205-022-01785-1
- arXiv：https://arxiv.org/abs/2102.04146
- 实际阅读：Theorem1.1/1.2/1.3 的 complete 量词；Section3 Theorem3.3 的 GNS symmetry 与 faithful fixed-point expectation；Section4 Theorem4.1 的 fixed-reference norm comparison；Section5 的 approximate tensorization；Section6.2 的 random-transposition 模型入口。未复制其所有 index 常数到本模型。
- 可用之处：本轮 K3 已证明实际重数 semigroup 相对于 Omega 是 Petz 自反的，满足严格量子可逆结构。CMLSI 是正确的“任意外部环境”语言；K34 还对实际独立退极化给出更直接、自足且维数无关的耗散界。
- 不足：这些结果控制的是 relative entropy to a fixed-point conditional expectation。我们的跨块目标是两个 conditioning backgrounds 下耗散之差。K35/K36 精确展示两者不同；不能从正 spectral gap 直接宣告 G_n 的有效界。
- 归属：random transposition Markov dynamics 是已有对象；K46 的新推导是它怎样以准确系数 2/(n+4) 出现在本实际 uniform-reference Petz normal return 的一阶项中。

## 3. Gao-Wang：Quantum Entropy Contraction and Factorization from Hypercontractivity

- 原文：https://arxiv.org/html/2609.20753v2 （无版本 URL 亦返回 v2）
- 实际阅读：TheoremA/B/C；Section2.1 的 KMS/Petz dual；Section3.2 Theorem3.2、3.3 的 norm/faithful-state 条件；Section4 Theorem4.1 及其 Jensen-Shannon proof (4.10)-(4.19)，以及 complete 版本说明。
- 可用之处：现代 entropy contraction -> approximate tensorization 的路径不必先做 crude CP-order mixing，提示保留熵结构比追全域 replacement 强。
- 关键前提：Theorem4.1 的 E_1,E_2 必须是真正保持共同 faithful state 的 conditional expectations；其平均的 entropy contraction 也必须独立成立。
- 本轮边界：K30 给实际 P_s 的特征值 eta in(0,1)，故 P_s 不幂等，不是条件期望。不能直接给 Petz return 命名为 E_i 后套 Theorem4.1；也不能把 t=2Ic-S 的 signed 组合直接等同单个 relative entropy。
- 没有据此声称新容量 bound。

## 4. Berta-Sutter-Walter：Quantum Brascamp-Lieb Dualities

- 原文：https://link.springer.com/article/10.1007/s00220-023-04678-w
- arXiv：https://arxiv.org/abs/1909.02383
- 实际阅读：Section2.1 Theorem2.1 的正权重 q_k、正 reference 和 TPP 假设；Fact2.2 的 Legendre 公式；Theorem2.1 完整双向 proof；Remark2.4 的 singular support 扩展；Corollary2.5；Section3 minimum output entropy 的应用入口。没有导入其 Gaussian optimality 常数。
- 可用之处：把 relative entropy 不等式转成 matrix exponential inequality，可作为实际 matrix-valued kernels 的函数-表示-算子接口。
- 不能直接套用：t<=C 写成2S(B)<=S(A)+2S(E)+C，但自由变量是输入 tau_A；把 Bob 当作 BL 的输入域需一个正的 inverse/extension of K。K^(-1) 通常不是正 map，K48 Petz 不是 inverse，K49 还保留非保迹 correlation filters。
- 因此该对偶提供证明语言，尚未给出实际所需不等式。

## 5. Carlen-Maas：Gradient flow and entropy inequalities for QMS with detailed balance

- 原文：https://arxiv.org/abs/1609.01254
- 实际阅读范围：一手摘要及模型定义说明；HTML/PDF未在本分支完整取得，所以不导入其具体 curvature/MLSI 定理或常数。
- 启发：量子 detailed balance 可以提供 relative entropy gradient-flow 解释。
- 本轮采用的是 K3-K9、K32 的自足有限维代数推导，不把该 abstract 当成实际核的 curvature 证明。

## 6. Gao-Guo：Relative Entropy Decay via BKM coercivity for QMS

- 原文：https://arxiv.org/abs/2609.15902
- 实际阅读范围：一手 abstract；HTML/PDF读取失败。只记录潜在线索，不导入 proof、equivalence 常数或 qubit-auxiliary 结论。
- 可能启发：把 complete entropy production 与 BKM coercivity 联系。
- 本模型边界：即使给每一个背景的耗散更好控制，K12 中的差仍需要独立论证。

## 7. Gao-Guo：Tight entropy contraction beyond detailed balance

- 原文：https://arxiv.org/abs/2609.24953
- 实际阅读范围：一手 abstract；正文读取失败。不声称已核查其 logarithmic dimension-factor 定理。
- 本轮实际核本就满足 K3/K9 的 symmetry，且 K34 有直接完整耗散估计；所以不依赖该新预印本关闭任何 proof gap。

## 8. Barnum-Knill：Reversing quantum dynamics with near-optimal quantum and classical fidelity

- 原文：https://arxiv.org/abs/quant-ph/0004088
- 实际阅读范围：一手摘要；不导入某个未经逐条核验的 transpose-recovery fidelity 常数。
- 启发：参考自适应恢复与 uniform-reference 恢复必须区分。
- K52 的恢复存在性由本轮 explicit KL Gram diagonalization 自足证明；K53 的 uniform Petz 一阶损失由实际 generator 算出，二者不依赖此文的 near-optimal recovery bound。

## 工具检索标识（供主控复核，不作为数学证明）

1601.01207：，/1；2022 Gao-Rouzé：，/1/2/3；2609.20753：，/2；1909.02383：，。其余只读摘要的 refs 见本分支消息/检索历史。

## 对本轮主目标的判断

这些文献使三条区分变得清楚：entropy production vs conditional loss；Petz normal return vs conditional expectation；uniform-reference reverse vs code/reference-adapted reverse。本分支已把实际核分别接到这些成熟语言，并给出严格有限校准，但未把它们升级成未知容量之外的有效 G_n 尾界。主要物理缺口仍是近最优输入上的 compensated quantum-conditioned comparison。


\clearpage

# C17 primary literature and exact transfer scope

This is a targeted cross-field search, not an exhaustive census. Only primary documents are used for mathematical claims. No result below is asserted to imply the missing effective gain bound. Direct quotes are avoided.

## 1. Quantum Brascamp-Lieb duality

Mario Berta, David Sutter, Michael Walter, *Quantum Brascamp-Lieb Dualities*, arXiv:1909.02383v3.

Primary full text: https://arxiv.org/html/1909.02383v3

Actually read: §II.1 Theorem II.1, Fact II.2 and proof, Remark II.4 support conditions, Corollary II.5; §II.3 tensorization; §III.4 minimum-output-entropy formulation.

Useful: entropy comparisons have matrix-exponential duals via the Gibbs/relative-entropy variational principle. This offers a route to certificates that avoids interpreting every comparison as an explicit code construction. Limits: the stated theorem has nonnegative entropy/divergence weights in a specified arrangement. Our objective contains a difference between two channel-output entropies and an input entropy. Rewriting it does not automatically fit those hypotheses. The paper explicitly explains why general quantum tensorization can fail. A dual formulation relocates the hard constant; it does not bound it.

Retrieval references: , , . Root should open the primary URL before any user-facing citation.

## 2. Potential capacity and strong contextual additivity

Andreas Winter, Dong Yang, *Potential Capacities of Quantum Channels*, arXiv:1505.00907v5.

Primary full text: https://arxiv.org/html/1505.00907v5

Actually read: §II definitions; §IV-C Definition12, Definition13, Proposition14 with proof, Corollary15, lifting discussion.

Useful: distinguishes ordinary regularization from an arbitrary contextual channel, and shows why a suitable additive extension can upper-bound contextual usefulness. The Hadamard proof supplies a legal common classical condition through measure-and-prepare degradation. Limits: the theorem concerns optimized coherent information, not t=2Ic-S. Round16 already supplies a strict generic counterexample to transferring that additivity to t. Our real multiplicity kernels have not been shown Hadamard, and a free measurement of their quantum memory is not legal. Arbitrary-context potential optimization can be harder than the original problem.

Retrieval references: , , .

## 3. A recent amortization collapse has a narrower meaning

Chengkai Zhu, Hongyu Mao, Kun Fang, Xin Wang, *Geometric optimization for quantum communication*, arXiv:2509.15106v2.

Primary full text: https://arxiv.org/html/2509.15106v2

Actually read: §4.5 Definitions6-7, Lemmas14-15, Remark4, Theorem2 and its proof, plus the methods overview.

Useful: the proof writes the change of a particular channel divergence as ordinary coherent information plus D(output marginals)-D(inputs), then applies data processing. This is a precise example of legitimate amortization cancellation. Limits: their quantity is an unstabilized relative-entropy amortization with two input states. Remark4 explicitly distinguishes another operational side-information definition. It does not prove our tilted entropy objective tensorizes, does not replace the three different causal conditioning systems, and does not select a lawful local state pair. Numerical extension searches in the paper are independent bounds, not a global certificate for our finite objective.

Retrieval references: , , .

## 4. Quantum information combining / Mrs. Gerber mechanisms

Christoph Hirche, David Reeb, *Bounds on Information Combining With Quantum Side Information*, arXiv:1706.09752v2.

Primary full text: https://arxiv.org/html/1706.09752v2

Actually read: introduction and §IV setup, §V/VI proof architecture, §VII conjecture/saturation overview.

Useful: entropy-constrained mixing with quantum memory can demand a separate noncommutative inequality; scalar conditional averaging is insufficient. Their use of fidelity, recoverability, and cq channel duality suggests ways to test a local entropy/leakage frontier. Limits: binary cq input combining and its independence structure are not the arbitrary quantum multiplicity transition problem. Neither the conjectured optimal bound nor the proved cq bounds can be assumed for our internal causal memory. This source motivates C17.26c-g, not a theorem transfer.

Retrieval references: , .

## 5. Tuned semigroups and supporting lines: a particularly relevant recent lead

Kun Fang, *Entanglement cost of quantum depolarization*, arXiv:2610.00187v1.

Primary PDF: https://arxiv.org/pdf/2610.00187 ; abstract: https://arxiv.org/abs/2610.00187 . Full HTML retrieval failed; the PDF was read instead.

Actually read: pp.1-6, §3.1 Lemma2, Lemma3 and Theorem1 proof; theorem scope and construction in §3.2. Not independently audited: every assertion in the rest of the17-page paper.

Useful mechanism: tune the reference state and a reversible qubit generator so its entropy/Dirichlet bound matches a supporting line of the desired one-pair entanglement curve; tensorization then supplies the many-pair statement. This suggests searching for a supporting-line certificate of the relevant entropy/leakage frontier, instead of applying an untuned positive entropy inequality. Limits: the operational quantity is entanglement COST. Equality with formation cost is not equality with one-way distillation or channel capacity. The relevant capacity inequality has signed output entropy terms and arbitrary quantum causal conditions. Those require a new argument. Its isotropic depolarizing parameter is4p/3 in our total-Pauli convention.

Retrieval references: , .

## 6. Exact qubit hypercontractive tensorization: applicability must be earned

Yangjing Dong, Li Gao, Fengning Ou, Penghui Yao, Haigang Zhou, *Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups*, arXiv:2606.17729v3.

Primary full text: https://arxiv.org/html/2606.17729v3

Actually read: introduction, precise Theorems1.1-1.3 and PODS discussion, qubit specialization overview; not a full independent proof audit of all1389HTML lines.

Useful: genuine dimension-independent inequalities and exact qubit tensorization require structural hypotheses such as a fixed full-rank invariant state, reversibility, and positive off-diagonal scaling in one basis. Limits: a trace-constant instrument on changing multiplicity spaces is not automatically a qubit PODS semigroup. Classical spin birth-death form does not verify PODS for the full noncommutative algebra. Even an ordinary log-Sobolev inequality is not yet the signed quantum-conditioned comparison required here.

Retrieval reference: .

## 7. Why a general regularization slogan is not an effective modulus

Toby Cubitt et al., *Unbounded number of channel uses are required to see quantum capacity*, arXiv:1408.5115.

Primary abstract read: https://arxiv.org/abs/1408.5115 . No detailed theorem imported.

Scope: for every prescribed number of uses, the source constructs channels whose coherent information vanishes through that blocklength but whose capacity is positive. This warns against extrapolating a generic finite-block criterion into a universal finite cutoff. It is not an obstruction proved for fixed qubit depolarizing channels or our complete singlet restriction, and it is not by itself an undecidability theorem for ordinary quantum capacity. C17 therefore seeks explicit actual-family constants rather than a general-channel convergence assertion.

Retrieval reference: .

## Search-only lead, not imported

arXiv:2609.11771, *Strong Converse for Quantum Capacity via a Fully Quantum Blowing-Up Lemma*, surfaced in a search result. Its proof was not read and no theorem is used. Even a converse threshold stated using an unknown regularized Q would need additional quantitative input to supply our finite gain modulus. It was communicated to root only as a lead for independent scrutiny.

## 8. A symmetry-restricted recent result is not an unrestricted singlet theorem

Zahra Baghali Khanian, Debbie Leung, Graeme Smith, *From Permutation Symmetry to Communication Bounds and Additivity*, arXiv:2610.02176v1.

Primary full text: https://arxiv.org/html/2610.02176v1

Actually read: introduction, precise symmetry restriction and normalized coherent-information statement; not a complete proof audit.

Scope: its controlled coherent-information excess assumes FULL permutation invariance of the entire physical input, not merely collective SU(2) singlet invariance. It explicitly distinguishes a code built from symmetric blocks from an entirely permutation-invariant input. Arbitrary quantum states in the singlet multiplicity space do not satisfy this restriction. Averaging over all S_n would erase the logical multiplicity and has the exponential cost already audited in Round16. Consequently the result cannot be transferred to a_n,b_n or G_n as defined here. Its postselection architecture is a methodological comparison only.

Retrieval references: , .

## 9. Classical correlations and the complementary entanglement cut

Masato Koashi, Andreas Winter, *Monogamy of entanglement and other correlations*, arXiv:quant-ph/0310037v1.

Primary full text: https://arxiv.org/html/quant-ph/0310037v1

Actually read: §II, definition of optimized one-way classical correlation, Theorem1 and HJW/rank-one-refinement proof.

Useful: for a pure A1 B2 W state, the classical correlation extracted by a POVM on B2 equals S(A1)-E_F(A1:W). C17.42a applies it with W=R E2 to interpret the residual kappa in C17.39. Limits: the formation cut is not a single pair of physical qubits. Its regularization or a cost theorem does not supply the required upper bound. The causal comparison C17.36 must also retain the local score credits, since kappa alone can be extensive at exact boundary nearmaxima.

Retrieval reference: .


\clearpage

# D17 primary-literature audit



## 1. Andreas Winter - tight continuity and mixtures

- Primary: https://arxiv.org/html/1507.07775v6 ; arXiv1507.07775v6, 12Jan2016.
- Read: Introduction Lemma1; SectionII mixture Eq(1), Lemma2 statement and coupling proof from Eq(2), in HTML lines39-61,85-119. Refs , , .
- Exact useful content: entropy mixing is between average entropy and average plus H(label); conditional-entropy continuity depends on the unconditioned system dimension, not the conditioning dimension.
- Transfer: the mixture property underlies D1/D8 directly, with elementary proofs included. Our rare-admixture score certificate is sharper than summing three generic entropy-continuity inequalities because it preserves the shared ensemble Holevo quantities.
- Does not transfer: small absolute or sublinear score deficit does not automatically give trace-distance proximity to a particular maximizing state, nor control every rare conditioned branch. No converse continuity or strong concavity is assumed.

## 2. Fawzi-Renner - recoverability, with the correct smallness scale

- Primary: https://arxiv.org/html/1410.0664v3 ; arXiv1410.0664v3, 21Jan2015.
- Read: introduction, main result Eqs(2)-(6), tightness Eqs(7)-(10), Theorem5.1 statement Eqs(102)-(103). Refs , .
- Exact theorem: some recovery map on the conditioning system attains fidelity at least 2^(-I(A:C|B)/2), with unsquared fidelity convention stated in the paper.
- Transfer: if an actual CMI is an explicit SMALL absolute number, it supplies a recovery certificate. The theorem is useful only after deriving that hypothesis from the physical problem.
- Does not transfer: I=o(n) can diverge; the fidelity lower bound can then tend to zero. The theorem neither turns an entropy-rate statement into global trace decoupling nor classicalizes arbitrary quantum conditioning, and a recovered state need not be an exact Markov state.
- Our proofs do not invoke this theorem to infer an effective r_I(n,eta).

## 3. Ibinson-Linden-Winter - exact Markov approximation is a distinct task

- Primary: https://arxiv.org/pdf/quant-ph/0611057 ; 14pages, 5Nov2006.
- Read: introduction, Theorem4 Eq(51) and proof pages9-10; Example6 Eqs(66)-(72). Refs , /4.
- Exact scope: minimum relative entropy to the set of exact quantum Markov chains is at least CMI, and example families separate the two scales.
- Transfer: forbids silently replacing small CMI by closeness to an exact block-Markov decomposition. This is consistent with Fawzi-Renner's different reconstructed-state guarantee.
- Does not transfer: these generic states are not actual singlet-channel nearoptimizers. They are not an actual-model counterexample to the desired buffered comparison.

## 4. Koashi-Winter - measurement loss is tied to a complementary entanglement problem

- Primary: https://arxiv.org/pdf/quant-ph/0310037 ; 7pages, 6Oct2003; PRA69,022309(2004).
- Read: definitions of entanglement of formation and one-way classical correlation, Theorem1 Eqs(2)-(5) and complete proof pages2-3; Corollary2. Refs , /2/3.
- Exact theorem: for complementary bipartite reductions of a pure tripartite state, E_f plus the optimized one-way classical correlation equals the shared marginal entropy.
- Transfer with symbols UAW: sup_measurement I(X:A)=S(A)-E_f(A:W), hence min discarded alpha=I(U:A)-S(A)+E_f(A:W). Full reconstruction given in D9.
- Does not transfer: E_f itself can be extensive and difficult; no sublinear estimate for actual U=B2 is supplied by this equality. The same-input and same-measurement constraints cannot be removed by optimizing the separate terms independently.

## 5. Earlier channel-order literature retained as scope guard

- Primary checked by root/A: Hirche-Rouzé-StilckFrança, https://arxiv.org/html/2011.05949v4 , Section2.1 and Lemma3.1.
- D uses only the reported quantifier distinction as a guard: a fixed-reference or classical-ensemble test is not a uniform quantum-reference comparison. No new tensorization theorem is imported by D.

## Newly derived here vs inherited

- Inherited from Round16: actual spin/multiplicity instrument, finite conditional-information loss with log history cost, static top-spin probability formula, and entropy-coordinate finite regularity. D independently reconstructs the top-spin probability and rechecks kernel scopes.
- Newly derived/reorganized for this round: weighted epsilon+chi_A nearmax stability and tail; actual absolute-epsilon rare-branch theorem with integer low-noise certificate; signed memory dual-Bob identities and their zero-history formula (shared root/A/D derivation); actual full-purifier and top-spin calibrations; optimization-order toy envelope certificate.
- Known structural identity reconstructed: D9 Koashi-Winter. No declaration of novelty is made.
