# Converse 工作报告：全块数损失证书与完整算子扩展

日期：2026-10-16。模型为 total-Pauli-error 参数
\[
\mathcal D_q(X)=(1-q)X+\frac q3\sum_{\alpha=x,y,z}\sigma_\alpha X\sigma_\alpha,
\qquad \rho_q=(1-q)\Phi_2+\frac q3(I-\Phi_2).
\]
所有熵取 bit，前向 LOCC 是 Alice→Bob。

## 已经闭合的核心结论

本轮产生了一个新的有限维物理扩展/降解器 witness，并用向外舍入的区间算术独立验证。最终冻结文件为 `geometry_F4_final_witness_2000.json`，不再进行优化或覆盖：
\[
\boxed{Q(\mathcal D_{1/5})=D_\to(\rho_{1/5})<0.10698.}
\]
因此，对于任意块长 n 和任意编码输入 ω，上一轮定义的显式非负损失满足
\[
\boxed{\mathcal L_n(\omega)>0.09302\,n.}
\]
这是覆盖全部块长的 converse，不是把 n 限制到计算使用的 2、3 或 4。最终 F=4、Bob 的 BF 维度为 8、纯化环境维度为 4；这些是单个上界 witness 的辅助维度。

本轮没有闭合 tight capacity：尚无达到 0.10698 的编码序列，亦没有全局最优性证明。该数值的文献优先级尚未穷尽核验；可以称为“本轮独立验证的全块数上界证书”，不能直接称为世界最佳或首次结果。

可独立运行的交付：

- `geometry_F4_final_witness_2000.json`：最终冻结的精确有理矩阵及有理上界 metadata。
- `verify_geometry_general_interval.py`：仅依赖 mpmath；不依赖 CVXPY、求解器、原始论文数据或优化器。60 位 interval arithmetic；本 agent 与 root 已分别重跑最终文件通过。
- 复现命令：`python research_round/verify_geometry_general_interval.py research_round/geometry_F4_final_witness_2000.json`。
- `geometry_general_sqp.py`、`geometry_general_long.py`：联合 Stiefel SQP 搜索，60 个非平凡实降解条件；仅用于发现 witness。
- `geometry_general_long_F4_best_2000.npz`：最终浮点搜索输出；它本身不作为证书。
- `analytic_flag_family.md`、`certify_analytic_flag_family.py`：B agent 从先前 F=2 witness 抽出的可解释 exact-degradable 两角 family，独立给出较弱但解析的 Q<.119965。

原始 reduction 中 a=1−4q，随机 T 指出 identity sites，其余 sites 是 D_{1/4}。精确关系为
\[
I_c(\omega,D_q^{\otimes n})=na-\mathcal L_n(\omega),\qquad
\mathcal L_n=\mathbb E_T[|T|-I_c(\omega,N_T)]+I(R:T|B^n).
\]
若 S=T^c，则分支 deficit 还有分解
\[
|T|-I_c(\omega,N_T)=|T|-S(A_T|B_S)-I_c(\omega_S,D_{1/4}^{\otimes|S|}),
\]
右端两项均非负。最终证书下界控制的是三类损失的总和；没有假设它们分别张量化。

## 1. 为什么一个小 witness 可以给所有 n 的上界

使用 Zhu–Mao–Fang–Wang, *Geometric optimization for quantum communication*, arXiv:2509.15106v1 Theorem 1 的状态近似降解上界。

设 σ_AB 是一个状态，ψ_ABE 是其纯化；D:B→E' 是任意真正的 CPTP map，E'≅E。令
\[
\varepsilon=\frac12\|\sigma_{AE}-(\operatorname{id}_A\otimes D)(\sigma_{AB})\|_1,
\quad U_D(\sigma)=S(\sigma_B)-S(D(\sigma_B)).
\]
则
\[
D_\to(\sigma)\le U_D(\sigma)+\varepsilon\log_2(|E|^2-1)+h_2(\varepsilon).
\tag{1}
\]
D 可以不是最小化 ε 的降解器；对任何物理降解器，式 (1) 都成立。这里使用的是 fixed-state trace distance，不把它误称为 all-input diamond approximation。

证明的可复用部分：对不同的 ε_i-degradable states 的张量积，同一 telescoping 证明直接给出
\[
D^{(1)}_\to\!\left(\bigotimes_i\sigma_i\right)
\le\sum_i\left[U_{D_i}(\sigma_i)+\varepsilon_i\log_2(d_{E_i}^2-1)+h_2(\varepsilon_i)\right].
\tag{2}
\]
细化 Alice 的 instrument 到每 outcome 单 Kraus operator，纯化其 classical outcome；对每 Bob 系统应用降解 isometry B_i→E_i'G_i。coherent information 精确拆成
\[
H(G^N|ME'^N)+S(ME'^N)-S(ME^N).
\]
第一项由 SSA 和输入乘积态不超过 Σ_i H(G_i|E_i')=Σ_i U_i。第二项按 i telescope；每次两状态在 conditioning register 上边缘相同，trace distance≤ε_i，故付出对应 continuity penalty。此证明允许 Alice 对所有副本作任意联合 instrument。

当 σ_ABF 是 ρ_AB 的 Bob-side extension，先丢弃 F 是合法 Bob 操作，所以
\[
D_\to(\rho)\le D_\to(\sigma).
\]
对 depolarizing Choi state，teleportation covariance 给出 Q(D_q)=D_→(ρ_q)。因此只要构造一个 extension 和降解器，就获得覆盖任意 n 的上界。没有把未知 Q 藏进 g。

## 2. 最终 F=4 witness 的精确定义与数值证书

取 q=1/5，固定实 Bell 正交基 Φ⁺、Ψ⁺、Ψ⁻、Φ⁻。canonical purification 的权重是
\[
(w_0,w_1,w_2,w_3)=(4/5,1/15,1/15,1/15).
\]
JSON 存储 V₀∈C^{16×4} 和 W₀∈C^{128×8}，每个实部/虚部都是整数除以 10^12。真正物理的矩阵定义为
\[
V=V_0(V_0^\dagger V_0)^{-1/2},\qquad
W=W_0(W_0^\dagger W_0)^{-1/2}.
\]
这是精确定义，不是容许不满足约束的浮点解。

- V 把 canonical environment E₀≅C⁴ 嵌入 F≅C⁴ 与 R≅C⁴，保持 V†V=I。作用于 canonical purification 后 trace R 得到 σ_ABF，且 trace F σ=ρ_{1/5} 精确成立。
- W 是 BF≅C⁸ 到 E'≅C⁴ 与 K≅C^{32} 的 Stinespring isometry；trace K 给真正的 CPTP 降解器。目标纯化环境为 R，故式 (1) 的 penalty 仍是 log₂15，而不是 log₂63。

区间验证得到
\[
\|V_0^\dagger V_0-I\|_F<2.220\times10^{-12},\quad
\|W_0^\dagger W_0-I\|_F<4.624\times10^{-12}.
\]
验证器通过 scalar polar perturbation bound 控制 exact polar 修正对状态与降解器的影响，不数值假定 V₀ 或 W₀ 已经是 isometry。

最终物理 witness 的严格包络为
\[
\varepsilon\le 5.2\times10^{-11}<2\times10^{-9},
\]
\[
0.10697931202143<U_D<0.10697932818703<0.10697933.
\]
最终 JSON 中保存的保守有理 metadata 是
\[
\bar\varepsilon=\frac2{10^9},\qquad
\bar U=\frac{10697933}{10^8},\qquad
\bar Q=\frac{10698}{10^5}.
\]
式 (1) 给出
\[
B=\bar U+\bar\varepsilon\log_2 15+h_2(\bar\varepsilon)
\in[0.1069793984938769780820960513321956351,
0.1069793984938769780820960513321956352]
<0.10698.
\tag{3}
\]
谱验证使用 rational eigenvalue/eigenvector hints，但通过残差、hint-unitary 的 exact polar 修正、Weyl inequality 认证每个物理 eigenvalue 的区间；不信任浮点 eigensolver 返回值。ε 的 trace norm 同样用 8×8 Hermitian difference 的区间谱包络计算。

由于 C_n/n≤Q（coherent information 可用相同输入按块重复），式 (3) 立即给出全部 n、ω 的主命题实例
\[
\mathcal L_n(\omega)=n/5-I_c(\omega,D_{1/5}^{\otimes n})
>n(1/5-0.10698)=0.09302n.
\]

检查的最终 PASS 摘要：Δ 的谱残差及 polar/physical 修正总和 <9.650×10⁻¹²，Bob 谱对应总误差 <6.457×10⁻¹²，降解输出谱对应总误差 <9.527×10⁻¹²；均严格小于预先选定的谱区间半径。不是根据优化器自报的可行性宣告通过。

前序 F=2 的 `geometry_new_witness_2000.json` 给出 .1199646，F=3 的 `geometry_F3_witness_2000.json` 给出 .11321，第一份 F=4 的 `geometry_F4_witness_2000.json` 给出 .1096。这些均已独立区间验证，但最终主结论只使用上述冻结 F=4 文件。搜索终点梯度尚非零，故不能以本次停止位置暗示局部或全局最优。

## 3. 新 witness 来自何处、为何比 Pauli flags 丰富

先读取 Kianvash–Fanizza–Giovannetti 2022 的 full Pauli-flag family。该 family 的矩阵形式为
\[
M_{xy}=(-1)^{[x,y]}M_{yx},\qquad \sum_y|M_{xy}|^2=w_x,
\]
并通过 entropy S(M†M) 给 degradable-extension bound。root 对其完整 n=1/n=2 real/complex family 做了多启动计算，q=.2 回到该已知 family 的数值基线。

本轮改为优化固定 R≅C⁴ 下的完整 canonical-environment isometry V 和完整降解 Stinespring W。目标是 U=S(BF)−S(E')，同时用 augmented Lagrangian / SQP 控制 ρ_AR−D(ρ_ABF)，最后用真实 ε penalty 给合法上界。这允许 auxiliary extension 在 Bell error sectors 之间存在相干。这里的“完整”指所选有限维 Stiefel 可行域，并不等于所有可能维度和 rank 的扩展。

初始化使用 ZMFW25 公开 q=.1775 state extension；随后实际改变了 V/W 并 continuation 到 q=.2，再扩张 F=2→3→4。公开数据本身没有 q=.2 point。首先得到的 F=2 witness 的 Bell-block off-diagonal Frobenius norm 约 .15989，明显不属于“每个原始 Pauli error 附一个纯 flag”的 Bell-block-diagonal family。因此，root 的 KFG 搜索停滞不说明完整算子扩展方法已经停滞。

B agent 随后把 F=2 解化为两角 analytic family；经 Bob 的 CZ_{BF} 处理，它成为另一 Pauli channel 的 pure-flag extension，原 D_q 由 Bob 后处理恢复。故关键区别是允许在更大的算子 parent cone 中先优化再后处理，而不是仅优化原 D_q 的固定 Pauli weights。B 的 exact-degradability 证明与有理根隔离见 `analytic_flag_family.md`；它是结构清楚的独立结果，数值上仍弱于最终 F=4 证书。

这与 O/G/f 框架的直接关系：固定 noise 的 symmetry 并不授权把辅助可行 cone 限定为 Pauli-diagonal flag ansatz。精确 intertwining/metric 之外，还必须允许足够丰富的 auxiliary operator structure。完整上界 witness 比 scalar flag overlap 更适合作为下一轮的研究对象。

## 4. 可用的 weighted approximate-degradable convexification lemma

设 τ 是 Bob-2-extendible，σ 是任意带物理降解器的近似可降解状态，ρ=tσ+(1−t)τ。则
\[
D_\to(\rho)\le t\left[U_D(\sigma)+\varepsilon\log(d_E^2-1)+h_2(\varepsilon)\right].
\tag{4}
\]
这不是一般量子容量凸性。

证明：τ 的 symmetric extension Ω_ABB' 与 swap_BB' 对易，可选共同 eigenbasis ψ_j（swap eigenvalue 允许 ±1）。令 τ_j=Tr_B' ψ_j，则 τ_j 的 pure purification 环境就是 B'，且 τ_{j,AB}=τ_{j,AB'}。故每 τ_j 用 identity B→B' 精确 degradable，同时 antidegradable，U_j=Ic_j=0。给双方 j flag 可以上界 τ。再给双方 good/bad branch flags；n copies 每 branch 是 σ^k 与若干 τ_j 的 product。式 (2) 仅对 k 个 good sites 付 cost，随后平均 k=nt，得到式 (4)。

因此式 (3) 还可延伸到 q∈[1/5,1/4]：
\[
Q(D_q)\le\frac{1/4-q}{1/4-1/5}\,B
=5B(1-4q)<0.5349(1-4q)
\]
（q=1/4 使用等号零；strict 号仅在 q<1/4）。相应显式 g(q) 可取 0.4651(1−4q)，边界使用非严格 ≥。这是整个区间的 all-n 证书，不是对两个容量值作未经证明的线性插值。

旧公开 witness 的独立认证也已完成：`geometry_witness_1775.json` + `verify_geometry_interval.py` 给 B_.1775<.18586304214；用 t=20/29 可得 q=.2 upper .128182。它现在只是备份，已被本轮新 witness 的 .10698 支配。

## 5. 不依赖几何优化的 entropy-transport 定理

令
\[
H_4(q)=h_2(q)+q\log_2 3.
\]
对任意固定输入 ω、任意 n，以及 0≤q≤q'≤3/4：
\[
I_c(\omega,D_q^{\otimes n})-I_c(\omega,D_{q'}^{\otimes n})
\le n[H_4(q')-H_4(q)].
\tag{5}
\]
等价地，对固定输入，“coherent information 减去未截断 hashing expression”随噪声 q 单调不减。

证明：取 ω 的纯化 ψ，记 Pauli-labelled pure-state ensemble
\[
\sum_x p_q^{\otimes n}(x)|x\rangle\langle x|\otimes P_x\psi P_x^\dagger.
\]
设 F_n(q)=H(X|RB)=nH_4(q)−S(RB)_q。conditional entropy 对 classical distribution p 凹；Pauli translation 改变 p 时，F 不变。由于更强 depolarization 的分布是原分布与另一个 Pauli distribution 的 convolution，F_n(q')≥F_n(q)。Bob 熵又在 unital 后处理中不减。把二者相减即式 (5)。

取 q'=1/4，因 endpoint antidegradable，得
\[
Q(D_q)\le H_4(1/4)-H_4(q).
\]
q=.2 数值为 .16859815460782834，弱于本轮几何证书与已知 KFG bound，但它有完整的 n-independent 解析证明。

更精确的第二层非负损失为
\[
I_c(q)=n[H_4(1/4)-H_4(q)]-
\{ -I_c(1/4)+S_B(1/4)-S_B(q)+F_n(1/4)-F_n(q)\}.
\tag{6}
\]
大括号中三项分别非负。由此得到原损失 L 的解析下界 g_ent(q)=1−4q−H_4(1/4)+H_4(q)，在 q=.2 是 .0314018453921716。不要假设大括号各项单独 tensorize。

B agent 已通过 conditional de Bruijn / teleportation-programmed Jeffreys-divergence DPI 路线独立得到完全相同的式 (5) 上界；可作为函数—表示—算子框架与连续噪声时间的第二个证明。

## 6. 一个排除错误加强的全 n 反例

不能证明对于某个 κ>0 总有
\[
-I_c(\omega,D_{1/4}^{\otimes n})\ge\kappa S(\omega).
\]
取 quarter depolarizing 的高效 classical product-state code，ω 为 codewords 的等权混合，rate 低于其 classical capacity。codewords 可选 computational-basis words，因而正交，S(ω)=Θ(n)。Bob 可以以 vanishing error 区分 label；环境由 antidegradability 至少具有同样的区分能力。每个 pure codeword 的 coherent information 为 0，混合后的 coherent information 等于 Bob 与环境 Holevo information 差；二者都趋近 code entropy，所以 Ic=o(n)。因此 endpoint 的负 coherent information 不能单独强迫正比例 loss，必须控制它与随机分支 conditional-entropy deficit / hidden-branch CMI 的 tradeoff。

## 7. 已核对的主要文献与比较范围

1. Leditzky–Datta–Smith, arXiv:1701.03081v4, *Useful states and entanglement distillation*. 精确 degradable/antidegradable convex-roof upper 早已存在；不要把线性 a 或 exact useful/useless decomposition 当新结果。按其 Eq.(4.2) 三参数 normal-form 数值复算，q=.2 得 .15880676186；只是数值基线，不是 global-optimal proof。
2. Kianvash–Fanizza–Giovannetti, arXiv:2008.02461v2, *Bounding the quantum capacity with flagged extensions*. 本轮完整读取；Prop 5.1 是上述 M family。root 的凸化基线约 .14150904 at q=.2。
3. Zhu–Mao–Fang–Wang, arXiv:2509.15106v1, *Geometric optimization for quantum communication*. 本轮 Theorem 1 所依赖的已知全块数原理。公开代码 https://github.com/Chengkai-Zhu/qcapacity-rieopt 。图/数据 q 范围止于 .1875，代码确认文件名就是 total-Pauli q；论文 Eq.(73) 与 caption 的 3p/4 使用有符号不一致，计算以实际 Choi state 为准。本轮先复算数据，再产生新 V/W。
4. Kondra et al., arXiv:2608.01308v1, *Sharp Quantum Capacity Thresholds...*. 它的 depolarizing capacity curve 仍是旧 a=1−4q；重点是把已知上界提升为 exponential strong converse，不改变本轮 numerical-capacity baseline。
5. Wang–Wang–Wilde, arXiv:1911.07433v3, *Quantifying the unextendibility of entanglement*. 主要应用是 exact/probabilistic-exact distillation；不能未经连续性/误差论证拿其 monotone 作为本任务 vanishing-error rate 的上界。普通相对熵到 fixed-k extendible set ≤log k，也不能产生 extensive converse。

已核验文献足以证明所用 inequalities 合法，也足以确认新 witness 超过本轮具体复算的旧基线；仍不足以宣称已穷尽所有 2026 年文献或所有既有 upper-bound family。

## 8. 与 O/G/f 的进一步对应：恢复协变性需要保留辅助群标签

Pauli-pure-flag 的常用结构是 V|i⟩=|φ_i⟩_F⊗|i⟩_R，canonical error basis 在 R 中仍然正交。完整 V 只要求四个向量在 F⊗R 中正交，允许对四个 error sectors 作完整 isometric mixing。本轮优化是在后者上下降，并非更精细地调整前者的 scalar overlaps。

也不必将新 witness 解读成“群方法无用”。可对任意有限 Clifford group G，构造更大的 Bob extension
\[
\widetilde\sigma=|G|^{-1}\sum_g (\bar U_g\otimes U_g\otimes I_F)\sigma(\bar U_g\otimes U_g\otimes I_F)^\dagger\otimes|g\rangle\langle g|_C.
\]
trace FC 仍精确给 depolarizing Choi ρ_q。降解器读出 Bob 的 orthogonal group flag，先撤去 U_g，再运行原 D，并将 g 一并输出给 complementary flag。由每分支的 unitary equivalence，U_D 与 ε 均保持原值（熵中的 H(g) 相消，trace-norm error 按分支平均）。该扩展对 Clifford action 加 C 的 regular permutation action 协变。

因此可以拥有“函数—群表示—算子嵌入”的协变描述，同时保留本轮上界；代价是必须保留辅助 group labels / multiplicities，不能把协变性误压缩成 F=2 且 Bell-diagonal 的狭小 ansatz。这里给出了一个对下一轮 formalization 可直接使用的具体例子。

## 9. Exact single-copy degradable-extension 方法的严格 cost barrier

本节是方法的下限，不是 Q 的可达率下界。它只覆盖 exact-degradable single-copy extensions；不把结论外推给一般近似降解扩展。

**命题。** 设 0≤q≤1/4，σ_ABF 是 ρ_q 的任意有限维 Bob-side extension，X=BF。若存在真正 CPTP map D:X→E，使其某个纯化 ψ_AXE 满足
\[
(\operatorname{id}_A\otimes D)(\sigma_{AX})=\psi_{AE},
\]
则其 exact-degradable extension cost 满足
\[
\boxed{
I_c(A\rangle X)_\sigma
\ge -\frac12\log_2\!\left[1-4(1/4-q)^2\right].
}
\tag{7}
\]
q=1/5 时右端为 .0072497848475575383…。这意味着任意增大 F 仍不能把这种 exact single-copy cost 压到零；它并不证明真实容量大于该数值。

**证明。** 记 c=I_c(A⟩X)_σ=S(X)−S(E)，δ(α,β)=½‖α−β‖₁，根保真度 f(α,β)=‖√α√β‖₁。取参考态 ξ=σ_A⊗σ_X，对 channel id_A⊗D 使用相对熵 DPI。由 ψ_AXE 纯性，其损失恰为
\[
D(\sigma_{AX}\|\xi)-D(\psi_{AE}\|\sigma_A\otimes\psi_E)
=I(A:X)-I(A:E)=2c.
\]

所用 primary recovery 原理是 Junge–Renner–Sutter–Wilde–Winter,
[*Universal recovery maps and approximate sufficiency of quantum relative entropy*](https://arxiv.org/abs/1509.07127v3)，Theorem 2.1、Remark 2.2，及 Remark 2.4 的 stabilization property。它给出对 ξ 与 id_A⊗D 的平均 rotated-Petz map，使 DPI loss ≥−2log₂ f；由于参考态是乘积，该恢复映射分解为 id_A⊗R，R:E→X'、X'≅X。在所需 support 外可补成 CPTP map。因此
\[
f\bigl(\sigma_{AX},(\operatorname{id}_A\otimes R)(\psi_{AE})\bigr)
\ge 2^{-c}.
\]
这一步的 locality 是必要的：一个可任意作用于 A 的恢复器不能构造下面的 Bob extension。

令 σ'_{AX'}=(id_A⊗R)(ψ_AE)。在原纯化 ψ_AXE 的 E 上应用 R，同时保留原 X，得到 Ω_AXX'。两边缘分别是 σ_AX 与 σ'_{AX'}。把 Ω 与 swap_{XX'}Ωswap_{XX'} 平均，得到 symmetric extension，其 A:X 边缘为
\[
\tau_{AX}=\frac12(\sigma_{AX}+\sigma'_{AX}).
\]
故 τ_AX 是 Bob-2-extendible，且 Fuchs–van de Graaf inequality 给出
\[
\delta(\sigma_{AX},\tau_{AX})
=\frac12\delta(\sigma_{AX},\sigma'_{AX})
\le\frac12\sqrt{1-2^{-2c}}.
\]
丢弃 F 后仍是 Bob-2-extendible；trace distance 在该操作下不增。因此
\[
\operatorname{dist}_1(\rho_q,\mathrm{EXT}_2)
\le\frac12\sqrt{1-2^{-2c}},
\]
其中 dist₁ 采用 half-trace-distance convention。

最后，对 qubit isotropic state，有精确距离
\[
\operatorname{dist}_1(\rho_q,\mathrm{EXT}_2)=1/4-q.
\]
下界可直接由 Bell projector 测试证明：任何 Bob-2-extendible τ 的 Bell overlap 至多 3/4。事实上设 P=Φ_{AB₁}⊗I_{B₂}、Q=Φ_{AB₂}⊗I_{B₁}，则 ‖P+Q‖∞=3/2；对 symmetric extension，2Tr(Φτ)≤3/2。于是 Bell measurement 给 δ(ρ_q,τ)≥(1−q)−3/4。上界由 τ=ρ_{1/4} 达到，因为 ρ_{1/4} 具有 symmetric extension，且其与 ρ_q 的 half-trace distance 正好为 1/4−q。代入并整理即式 (7)。证毕。

**适用范围。** 本证明对任意有限辅助维数的 exact 单副本扩展成立，未假设 F=2、3、4。它没有证明一般 approximate-degradable cost
\(U_D+\varepsilon\log(d_E^2-1)+h_2(\varepsilon)\)
也满足相同下界：当 ε≠0 时，上述 exact mutual-information identity 和 recovery reference 需要另付误差。固定维度的 ε→0 极限可以用紧性和连续性处理；维度随序列增长时，不可未经维数一致的误差分析直接取极限。本节也不对多副本 parent optimization 宣称同一 per-copy barrier。

## 10. 本轮仍未闭合的最小缺口

最终 .10698 是有全块数证明的可计算上界；B 的两角 F=2 family 给 exact-degradability 的可解释解析结构。二者不能推出 tight sup，因为没有匹配的编码率，也没有证明辅助扩展优化等于容量。

若继续本轮最有效的路线，应把“parent cone 逐步变大但单份成本下降”与“单副本 exact parent 存在严格 cost barrier”同时纳入设计。F=3/4 的结构化协变乘重空间、允许 Bob 后处理的 Pauli parent，以及 k-copy extension 的 regularization，都是明确的可行域变化。要达到 tight，最终仍须找到跨副本稳定的 tradeoff 或匹配的编码构造；不能把这次 2000 步搜索的停止值当作最终答案。
