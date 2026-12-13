# 第30轮 B：一般置换相位探针、真实返回与受控可见性的边界

日期：2026-10-25。以下结果在有限维、完整 singlet 输入和真实独立退极化噪声上陈述。所有熵用 log₂；矩阵集中式中的 ln 为自然对数。本文不证明 G_n 尾界；新增的正面结论为一般酉协变方向的完整检验与返回定理，及其记录/历史延拓。可见性结果区分代数完备、定量稳定和净得分相关性。

## B1. 对象与文献使用范围

令 A=A_n，d=dim A，K=K_n，W:A→B⊗E 为实际完整 Stinespring 等距。保持全部 singlet 重数。N_p=(1-p)id+(p/3)Σ_{a=x,y,z}Ad_{σ_a}，0<p<1/4。t_F(ρ)=2I_c(F,ρ)-S(ρ)。在 A⊗A 上令 a_n=max t_K，b_n=max t_{K⊗K}，g_n(τ)=t_{K⊗K}(τ)-2a_n。

本轮实际读取的原始资料：

- M. Raginsky, *Radon–Nikodym derivatives of quantum operations*, [math-ph/0303056v3](https://arxiv.org/html/math-ph/0303056v3)，§3.1 的 Theorem 3.1、Corollary 3.2、Theorem 3.3 及其证明，§3.2 的 Kraus 形式。采用的是 CP 支配和实际环境操作的对应；本文另给显式环境算子，不把形式差映射直接当成 CP。
- D’Ariano–Perinotti–Sacchi, *Informationally complete measurements and groups representation*, [quant-ph/0310013v2](https://arxiv.org/html/quant-ph/0310013v2)，§2 的算子 frame 和双 frame，§3 的群表示构造。作用是辨别 spanning 与稳定重构，下面的有限群正交式自行推导。未声称该文给出本题的物理成本界。
- J. Tropp, *User-friendly tail bounds for sums of random matrices*, [1004.4389v7](https://arxiv.org/html/1004.4389v7)，Theorem 6.1(ii)、Lemma 6.7 及其 Laplace 证明段落。只引用标准矩阵 Bernstein 不等式；下面的完整 singlet 输入族及其得分筛选为本题应用。没有以这个存在性构造替代联合近最优态分析。

## B2. 一般置换酉与两个相位的完整真实仪器

令 U 是物理置换 g 在 A 上的限制，Û 是相同置换在 Bob 的 n 个物理输出上的作用。实际噪声给精确协变

\[
K\operatorname{Ad}_U=\operatorname{Ad}_{\widehat U}K.
\tag{B2.1}
\]

实际 Pauli 加权右乘提供环境算子 T=T_U，使

\[
(I_B\otimes T)W=WU.
\tag{B2.2}
\]

若 g 只支撑在 k 个位置，取对应 k 位点加权右乘即可，且 ||T||≤[3(1-p)/p]^{k/2}。全局最小 CP 支配常数也可更小，但未验证其物理支持前不将它代入局部支持结论。

取 |z|=1、0<ε<1、M≥||T|| 且 M>1，c=(1+ε²M²)^(-1/2)。定义

\[
A_\pm=\frac c{\sqrt2}(I\pm\varepsilon zT),\qquad
A_f=c\varepsilon\sqrt{M^2I-T^\dagger T}.
\tag{B2.3}
\]

则

\[
\sum_{\pm}A_\pm^\dagger A_\pm+A_f^\dagger A_f
=c^2(I+\varepsilon^2T^\dagger T)+c^2\varepsilon^2(M^2I-T^\dagger T)=I.
\]

成功分支为

\[
(I\otimes A_\pm)W=\frac c{\sqrt2}W C_\pm,
\qquad C_\pm=I\pm\varepsilon zU.
\tag{B2.4}
\]

C_± 可逆，但一般不是正算子。保持完整过滤后纯化，即可将后验输入取为 C_±ρC_±†/Tr(C_±ρC_±†)，其后精确施加同一个实际 K；不需要把 C_± 的极分解酉免费实现到 Bob 上。若坚持规范正输入效应，将该酉明确吸收入合法输入比较态即可。

定义 Hermitian contraction

\[
X_{U,z}=\frac{zU+\bar zU^\dagger}{2},\qquad m=\operatorname{Tr}\rho X_{U,z}.
\]

则成功概率与条件概率为

\[
q_\pm=\frac{c^2}{2}(1+\varepsilon^2\pm2\varepsilon m),\quad
q_s=c^2(1+\varepsilon^2),\quad
p_\pm=\frac{1\pm r_\varepsilon m}{2},\quad r_\varepsilon=\frac{2\varepsilon}{1+\varepsilon^2}.
\tag{B2.5}
\]

因为 W†(I⊗T†T)W=U†U=I，失败效应和概率恰为

\[
D_f=\eta I,\qquad \eta=c^2\varepsilon^2(M^2-1),\qquad q_s+\eta=1.
\tag{B2.6}
\]

所以失败本身不改变输入或完整参考的归一化状态；其信道等距为

\[
W_f=\frac{(I\otimes\sqrt{M^2I-T^\dagger T})W}{\sqrt{M^2-1}}.
\]

从环境完备性或 W_f 的显式式子直接计算 Bob 输出，得

\[
\boxed{F_U=\frac{M^2K-K\operatorname{Ad}_U}{M^2-1}.}
\tag{B2.7}
\]

这是实际 CPTP 信道，且精确独立于 ε、z。非选择环境仪器仍保留原 K：

\[
c^2K(\rho+\varepsilon^2U\rho U^\dagger)+\eta F_U(\rho)=K(\rho).
\tag{B2.8}
\]

这也显示成功压低/旋转的同一相干会在失败分支中补偿。令 Ad_U 在一个算子模式上的特征值为 e^{iθ}，则 F_U 相对于 K 的该模式系数为 (M²-e^{iθ})/(M²-1)，其模≥1。一般方向具有相位，不能简单画成两个实扇区的单一放大系数。

## B3. 几何随机幂返回及维数无关的同输入支付

令 r=M^(-2)，V=Ad_Û。由协变性

\[
F_U=\frac{id-r\mathcal V}{1-r}K.
\]

定义一个真正的随机酉信道

\[
\mathcal D_U=(1-r)\sum_{\ell=0}^\infty r^\ell\mathcal V^\ell.
\tag{B3.1}
\]

级数在任意通道范数中绝对收敛，概率总和为1。几何级数相消给

\[
\boxed{K=\mathcal D_U F_U.}
\tag{B3.2}
\]

令 L 为原物理置换 g 的阶，因此 U^L=Û^L=I；按 ℓ mod L 合并

\[
\mathcal D_U=\sum_{j=0}^{L-1}q_j\mathcal V^j,
\qquad q_j=\frac{(1-r)r^j}{1-r^L}.
\tag{B3.3}
\]

对任意实际旁观信道 L′ 和任意完整输入 ρ（允许和旁观块纠缠），取完整纯化 R。将 D_U 作用在 F_U⊗L′ 的第一个 Bob 输出上。随机酉 ensemble 在 RB 全输出和 B 全输出上的 Holevo 量分别为 χ_RB、χ_B。因为每个成员由同一 Bob 酉产生，

\[
I_c(F_U\otimes L',\rho)-I_c(K\otimes L',\rho)=\chi_{RB}-\chi_B.
\]

部分迹数据处理给 0≤χ_RB−χ_B≤H(q)。从 t=2I_c−S(input) 得

\[
\boxed{0\le t_{F_U\otimes L'}(\rho)-t_{K\otimes L'}(\rho)\le e_U(M):=2H(q).}
\tag{B3.4}
\]

不使用一般不成立的 I(R:E_D|B)≤S(E_D)。此处上界来自随机酉标签的 Shannon 熵。

模 L 合并不会增加熵，原几何分布均值为 x=1/(M²-1)。故

\[
H(q)\le\mathfrak h(x),\qquad
\mathfrak h(x)=(x+1)\log_2(x+1)-x\log_2x.
\tag{B3.5}
\]

当 L=2，q_1=1/(M²+1)，恢复 R29 的二元返回。若取实际作用更小的周期，或将相同酉共轭合并，可进一步减小 H(q)，但不影响主结论。

原始 Kraus 基 {cI,cεzT,A_f} 的两成功输入为 ρ、UρU†，由协变性其 t_K 相同。对前两个环境 Kraus 作 Hadamard 变换得到 B2 的平衡仪器，失败保持不变。因此，令 ℓ_U=t_FU(ρ)-t_K(ρ)，D_K=Σp_±t_K(ρ_±)-t_K(ρ)，则完整参考价格仍精确满足

\[
\mathcal P_{prim}=\eta\ell_U,\qquad
\mathcal P_{bal}-\mathcal P_{prim}=q_s\mathscr D_K.
\tag{B3.6}
\]

这些是同一物理方向、同一失败态的有限比较，不保证 D_K>0。

## B4. 记录、有限树与不能被省略的曝光预算

给定成功，记录 POVM 是

\[
E_\pm^s=\frac{I\pm r_\varepsilon X_{U,z}}2.
\]

先执行二元 POVM (I±X)/2，再过相关系数 r_ε 的二元对称信道，得到同一记录。对任意量子参考，数据处理与该二元信道的容量给

\[
I(R:\pm|s)\le1-h_2((1+r_\varepsilon)/2)\le r_\varepsilon^2.
\]

失败效应为标量，故失败标志与参考独立。因此

\[
I(R:Z)\le q_s r_\varepsilon^2
=\frac{4\eta}{(M^2-1)(1+\varepsilon^2)}.
\tag{B4.1}
\]

有限首次失败停止树中，方向、相位与参数均可随历史改变。到达概率 s_v 和失败概率 η_v 满足 f=Σ_vs_vη_v≤1。若 M_v≥M_0>1，条件链式法则给

\[
I(R:H)\le\frac4{M_0^2-1}f.
\tag{B4.2}
\]

成功路径完整输入算子为各 C_v 的有序乘积；一般不交换，也不必为实矩阵。失败返回后的输入仍为该乘积过滤的后验。逐叶 B3.4 允许量子参考，因此 R29 的首次失败平均缺口支付延拓为 Σ_fail q_h e_Uh(M_h)。联合跨块自适应树仍不能不计 steering 地拆成两个单块缺口界。

把成功和返回后的失败在输入上合并，一步通道为

\[
\Lambda_v=(1-\alpha_v)id+\alpha_v\operatorname{Ad}_{U_v},\qquad
\alpha_v=c_v^2\varepsilon_v^2,\quad\eta_v=(M_v^2-1)\alpha_v.
\tag{B4.3}
\]

故任何有限树仍满足

\[
\frac12\|\mathcal R_T-id\|_\diamond
\le\sum_vs_v\alpha_v\le\frac{f}{M_0^2-1}.
\tag{B4.4}
\]

随机方向 iid、共同参数时，令 P=E Ad_U，S=c²(id+ε²P)，s=c²(1+ε²)，η=1-s，则

\[
\mathcal R_T=\eta\sum_{j<T}\mathcal S^j+\mathcal S^T,
\qquad
\mathcal R_\infty=(M^2-1)(M^2id-P)^{-1}.
\tag{B4.5}
\]

不需要 P 自伴。所有概率/成本必须同时保留：不能只利用大 M 使 e_U(M) 小，而忽略成功概率与累计有效曝光 Σs_vα_v 也受限制。

## B5. 相位修复代数盲区，但其稳定性带指数维数

S_n 在完整 A_n 上给不可约 Specht 表示 U_g。对任意算子 H，矩阵系数正交给

\[
\frac1{n!}\sum_g|\operatorname{Tr}(U_gH)|^2
=\frac{\operatorname{Tr}(H^\dagger H)}d.
\tag{B5.1}
\]

证明：展开 trace=Σ_ab(U_g)_ab H_ba，再用 E(U_g)_ab overline{(U_g)_cd}=δ_acδ_bd/d。

因此一般置换及两个相位的 X_g,0=(U_g+U_g†)/2、X_g,1=i(U_g-U_g†)/2 张成所有 Hermitian 算子。若所有这些方向上的 centered steering 都为0，则 τ=τ_1⊗τ_2。对 C=τ-τ_1⊗τ_2，令 Z_g=Tr_1[(U_g⊗I)C]。用同一矩阵系数正交，得

\[
\mathbb E_g\|Z_g\|_2^2=\frac{\|C\|_2^2}d.
\]

而两个 Hermitian quadrature 是 (Z+Z†)/2 和 i(Z-Z†)/2，其平方 HS 范数之和为 ||Z||₂²。于是

\[
\boxed{\mathbb E_{g,z\in\{1,i\}}\left\|\operatorname{Tr}_1[(X_{g,z}\otimes I)C]\right\|_2^2
=\frac{\|C\|_2^2}{2d}.}
\tag{B5.2}
\]

这说明无精确盲区，但平均二次可见性常数为1/(2d_n)，随 n 指数衰减。与实际 CP/曝光成本结合前，不能将该式称为足以控制 G_n 的有效 frame 界。一般 Hermitian contractions 的概率 frame 也有同类维数限制：在 d²-1 维 traceless HS 空间中，frame 算子的迹≤d，故其最小特征值≤d/(d²-1)。

一个边界核查：若 U 本身为 involution，则 z=i 时 X_(U,i)=0，成功归一化过滤是酉，并不增加记录可见方向。修复实对称盲区需要非自伴置换，例如非平凡三循环的反对称 quadrature；不能只给原交换探针加相位而声称完备。

## B6. 所有置换相位探针的一步信用也可同时很弱

以下构造在实际完整输入 A_n⊗A_n 内，不替换信道。但它不是正 G_n 或联合近最优反例。

**定理 B6.1（有限探针族的高秩隐藏相关）。** 令 X_1,…,X_N 为任意 d 维 Hermitian contractions。对任意整数 r≥1 和 x>0，存在 r 个酉 V_j，使状态

\[
\tau=\frac1r\sum_{j=1}^r|\Phi_{V_j}\rangle\langle\Phi_{V_j}|,
\quad |\Phi_{V}\rangle=(I\otimes V)\frac1{\sqrt d}\sum_a|a,a\rangle
\tag{B6.1}
\]

满足边缘 π=I/d，S(τ)≤log₂r，且同时对所有 ℓ 有

\[
\|Z_\ell\|_\infty\le s,
\quad Z_\ell=\frac1r\sum_jV_jX_\ell^T V_j^\dagger-m_\ell I,
\quad m_\ell=\operatorname{Tr}X_\ell/d,
\]
\[
s=\sqrt{\frac{2L}{r}}+\frac{4L}{3r},\qquad
L=\ln(2dN)+x.
\tag{B6.2}
\]

事实上 Haar 独立 V_j 满足该结论的概率≥1-e^{-x}。证明如下。对固定 X，令 Y_j=V_jX^TV_j†-mI，则 E Y_j=0、||Y_j||≤2，且

\[
\mathbb EY_j^2=(\operatorname{Tr}X^2/d-m^2)I\preceq I.
\]

矩阵 Bernstein 对正负最大特征值给

\[
\Pr\{\|(1/r)\sum_jY_j\|_\infty>s\}
\le2d\exp\left[-\frac{rs^2}{2(1+2s/3)}\right].
\]

所选 s 保证指数≥L（它不小于正根 (2L/3r)+sqrt(2L/r+4L²/9r²)）。对 N 个 X 作 union bound 完成。边缘由每个 maximally entangled 成员精确给出；entropy 由 r 个纯态混合界给出，因此

\[
I(A_1:A_2)_\tau=2\log_2d-S(\tau)\ge2\log_2d-\log_2r.
\tag{B6.3}
\]

对一个实际相位探针，其 centered steering 恰为

\[
T_2-m\pi=\frac{Z_X}{d}.
\tag{B6.4}
\]

因此即使只用输入层的 trace norm，也有 ||T_2-mπ||₁≤s。更强地，同一实际探针给块2后验

\[
\rho_{2\pm}=\frac{I\pm a_\pm Z_X}{d},\qquad
a_\pm=\frac{r_\varepsilon}{1\pm r_\varepsilon m},
\]

其中负号分支采用负的扰动。其 barycenter 恰为 π。与 π 的相对熵满足

\[
D(\rho_{2\pm}\|\pi)
\le\log_2\bigl(d\operatorname{Tr}\rho_{2\pm}^2\bigr)
\le \frac{a_\pm^2s^2}{\ln2}.
\]

第一步为 D≤D₂；此处 π 为标量，亦可直接用 log y≤y-1。条件 ensemble 的输入 Holevo 量因而有

\[
\chi_A\le\frac{r_\varepsilon^2s^2}{(1-r_\varepsilon^2m^2)\ln2}
\le\frac{r_\varepsilon^2s^2}{(1-r_\varepsilon^2)\ln2}.
\tag{B6.5}
\]

任意实际信道 K 的 Holevo 数据处理给 0≤χ_B,χ_E≤χ_A。故该探针的真正块2平均信用

\[
\mathscr D_2=\chi_A+2\chi_E-2\chi_B
\]

满足

\[
\boxed{|\mathscr D_2|\le\frac{3r_\varepsilon^2s^2}{(1-r_\varepsilon^2)\ln2}.}
\tag{B6.6}
\]

固定 ε<1，取所有置换相位探针 N≤2n!、r=d_n，可得

\[
I(A_1:A_2)\ge\log_2d_n=\Theta(n),
\quad \sup_{g,z}|\mathscr D_2|=O\!\left(\frac{n\log n}{d_n}\right).
\tag{B6.7}
\]

存在性为一般 n 的解析结论，没有低阶扫描或尾部拟合。它只限制一步（包括选择最佳单个探针）的 steering 信用；不限制任意长历史、稀有叶选择、块1本身的信用或完整联合响应。真实 lift 成本不会修复这个忽略成本时已存在的一步限制。

## B7. 近最优性筛选：为什么上述隐藏相关还没有击中核心猜想

对实际随机 Pauli 噪声，记 h₄(p)=h₂(p)+p log₂3。Bob 随机酉混合给 S(Kρ)≥S(ρ)，环境的对角误差分布给 S(K^cρ)≤nh₄(p)。故 a_n≥t_K(π)≥log₂d-2nh₄(p)。另一方面任何信道 t_F(ρ)≤S(ρ)。因此 B6 的 rank≤r 状态满足

\[
\boxed{g_n(\tau)\le\log_2r-2\log_2d+4nh_4(p).}
\tag{B7.1}
\]

若 r=d 且 h₄(p)<1/4，它们远离联合竞争区域，亏损至少 (1-4h₄(p))n-O(log n)。因此不能用 B6.7 否定“联合近最优态上的净收益可提取性”。

反过来，若 τ 是 Δ-联合近最优，t_joint≥b_n-Δ≥2a_n-Δ，必要的 entropy/rank 条件为

\[
S(\tau)\ge2\log_2d-4nh_4(p)-\Delta,
\quad \operatorname{rank}\tau\ge d^2 2^{-4nh_4(p)-\Delta}.
\tag{B7.2}
\]

取 r 约为 d²2^{-cn}，c≤4h₄(p)，B6 类隐藏族仍可具有 extensive I_A 且通过这个粗 entropy/rank 必要检验。是否能同时保持竞争 t_joint，必须用实际 Bob/环境的带符号熵关系判断，现有 frame/record 定理未给答案。

因此核心应缩到：在真实 joint-nearoptimal 类中，净得分相关模式是否受一种更强的、实际加权信息约束？普通信息完备性不足；只对所有相关态猜统一 steering 下界也不成立。

## B8. 本轮交付与未完成项

已闭合：一般置换与相位的真实三分支仪器；几何随机幂返回；完整参考、任意实际旁观下同输入 Shannon 熵支付；有限首次失败记录和曝光控制的延拓；全相位探针 HS frame 的精确维数因子；全置换一步信用隐藏族及实际 entropy-competitiveness 筛选。

未闭合：没有证明正净联合收益必定给足够强的有限局部信用；没有控制失败返回后的局部重优化响应与联合响应之差；没有 G_n 有效尾界。下一步必须把 joint near-optimality 与实际 weighted kernel 接起来；B6 是方法范围检查，不能成为远离竞争区的特殊例子研究主线。

