# 满 Choi 信道的补信道：相对算子嵌入、最大 f-散度与模结构

日期：2026-10-25。主控推导，C/E 独立核查。此处不给文献优先权声明；标准最大 f-散度定义参照 Matsumoto 1311.4722，近期参考态变分观点参照 Buscemi 2610.29696v2。以下全部代数在正文自证。它是实际模型的一般结构与方法边界，不是容量 converse。

## G1. 固定约定与 Gram 因子

令 K:M_d→M_b 为 CPTP，未归一化 Choi C_K 严格正。选最小 Kraus {A_e}_{e=1}^{bd}，采用向量化坐标 (u,i)，u 为 Bob 基、i 为输入基。定义

\[
L_{e,(u,i)}=(A_e)_{ui},\qquad G=L^\dagger L>0.
\tag{G1}
\]

在此约定 C_K=G^T，所以二者本征值相同。TP 条件为

\[
\operatorname{Tr}_B G=I_A.
\tag{G2}
\]

直接计算补信道矩阵元素，

\[
\begin{aligned}
[\mathcal E(\rho)]_{ef}
&=\operatorname{Tr}A_e\rho A_f^\dagger\\
&=\sum_{u,i,j}(A_e)_{ui}\rho_{ij}\overline{(A_f)_{uj}},
\end{aligned}
\]

故

\[
\boxed{\mathcal E(\rho)=L(I_B\otimes\rho)L^\dagger.}
\tag{G3}
\]

这里没有 rho transpose。C_K>0 使 L 为可逆 bd×bd 矩阵。若使用非最小物理浴，则 L 是满列秩矩形矩阵；后续所有结论限制到 range L，或者通过固定浴等距识别到最小浴。

立刻得到 rank E(rho)=b rank rho，且 supp E(rho)⊂supp E(sigma) 当且仅当 supp rho⊂supp sigma。Gram 不是一个免费确定性恢复：L^(-1) 过滤一般不保持迹。

## G2. 固定参考下的精确 *-嵌入

取输入忠实 sigma>0，令 eta_sigma=E(sigma)。定义

\[
U_\sigma=\eta_\sigma^{-1/2}L(I_B\otimes\sigma^{1/2}).
\tag{G4}
\]

由 G3 有 U_sigma U_sigma†=I；最小浴方阵故 U_sigma 为 unitary。非最小浴时它是在固定 range L 上的等距。对任意输入 rho，令 X=sigma^(-1/2)rho sigma^(-1/2)，则

\[
\boxed{\eta_\sigma^{-1/2}\mathcal E(\rho)\eta_\sigma^{-1/2}
=U_\sigma(I_B\otimes X)U_\sigma^\dagger.}
\tag{G5}
\]

因此固定 sigma 的相对输入算子嵌入

\[
\mathcal J_\sigma(X)=U_\sigma(I_B\otimes X)U_\sigma^\dagger
\tag{G6}
\]

是 unital *-homomorphism。输入相对算子的每个本征值在环境相对算子中复制 b 次。U_sigma 依赖参考 sigma，不能把它当作同一个输入无关的 CPTP 逆操作。

## G3. 所有最大 f-泛函与 Dmax 的完全保持

对实连续 f（在涉及的谱上有定义；有零本征值时用适当边界极限），定义

\[
\widehat D_f(\rho\Vert\sigma)
=\operatorname{Tr}\sigma f(\sigma^{-1/2}\rho\sigma^{-1/2}).
\tag{G7}
\]

当 f 是标准 operator-convex generator，这就是 maximal quantum f-divergence。G5 的函数演算及 G2 给

\[
\begin{aligned}
\widehat D_f(\mathcal E\rho\Vert\mathcal E\sigma)
&=\operatorname{Tr}\eta_\sigma U_\sigma(I_B\otimes f(X))U_\sigma^\dagger\\
&=\operatorname{Tr}[(I_B\otimes\sqrt\sigma)G(I_B\otimes\sqrt\sigma)(I_B\otimes f(X))]\\
&=\operatorname{Tr}\sigma f(X)
=\widehat D_f(\rho\Vert\sigma).
\end{aligned}
\tag{G8}
\]

第三步把 Bob 部分迹并用 Tr_B G=I。特别地，对 f(x)=x log₂x（f(0)=0），Belavkin–Staszewski 散度精确保持；由相对密度本征值完全相同，

\[
\boxed{\widehat D(\mathcal E\rho\Vert\mathcal E\sigma)=\widehat D(\rho\Vert\sigma),\qquad
D_{\max}(\mathcal E\rho\Vert\mathcal E\sigma)=D_{\max}(\rho\Vert\sigma).}
\tag{G9}
\]

把 L 换成 L⊗I_M 并重排坐标，证明逐项适用于任意保留量子记忆 M。它不是把 Umegaki 散度改成 BS 后仍保留实际噪声收缩的理由；恰恰相反，所有正满 Choi 噪声都满足 G9。

在 sigma=pi_A 时，输入 rho 与 sigma 对易，所以 BS_input=D_input。于是

\[
\boxed{D(\rho\Vert\pi_A)-D(\mathcal E\rho\Vert\mathcal E\pi_A)
=\widehat D(\mathcal E\rho\Vert\mathcal E\pi_A)-D(\mathcal E\rho\Vert\mathcal E\pi_A).}
\tag{G10}
\]

右侧是环境 BS–Umegaki 差。真正的环境信息损失在这部分；G9 不给它的有效上界或下界。Bob 输出仍依赖物理噪声，不能说整个容量表达与噪声无关。

## G4. 模不变性何时成立：精确分类

对 sigma=pi_A=I/d，取 L=UG^(1/2)，则

\[
\eta_\pi=UGU^\dagger/d,\qquad
\mathscr A_\pi=U(I_B\otimes M_A)U^\dagger.
\tag{G11}
\]

以下条件等价：

1. eta_pi^(it) A_pi eta_pi^(-it)=A_pi 对所有实 t 成立。
2. G=G_B⊗I_A，G_B>0，Tr G_B=1。
3. K 是一个 faithful replacer 信道。

**证明 1⇒2。** 共轭 U 后，对 t 微分得到

\[
[\log G,I_B\otimes X]\in I_B\otimes M_A\qquad\forall X.
\tag{G12}
\]

乘以 i 后，该限制给 M_A 的 *-derivation。有限全矩阵代数的每个 *-derivation 为 inner（可由矩阵单位直接构造生成元），故存在 Hermitian H_A 使 logG−I_B⊗H_A 与整个 I_B⊗M_A 对易。其 commutant 恰为 M_B⊗I_A，所以

\[
\log G=H_B\otimes I_A+I_B\otimes H_A.
\]

指数两项对易，G=e^HB⊗e^HA。TP 的 Tr_B G=I_A 强迫 e^HA 为标量 I_A，得到2。2⇒1显然。因 C_K=G^T，2 对应 Choi=G_B^T⊗I_A，恰为3；逆向同理。证毕。

也可以不用模理论证明不存在相容的态保持条件期望。任何 onto I_B⊗M_A 的 unital 双模条件期望满足

\[
\mathcal P(X_B\otimes Y_A)=\varphi_B(X_B)I_B\otimes Y_A
\tag{G13}
\]

（先取 Y=I，双模性迫结果与所有输入矩阵对易，再乘 Y）。若它保持 G/d 态，则

\[
\operatorname{Tr}G(X_B\otimes Y_A)=\varphi_B(X_B)\operatorname{Tr}Y_A
\qquad\forall X,Y,
\]

因 Tr_B G=I。这强迫 G=G_B⊗I_A，仍只可能 replacer。

实际 K_n 在 n≥4 时输入维数>1，Np^⊗n 作为线性映射可逆（lambda>0），故 K_n 不是 replacer。它有正 Choi，因此其环境相对逻辑代数虽然精确存在，却不满足上述参考态兼容性。n=2 输入一维为平凡例外。

**研究含义。** 精确算子嵌入与散度的代数保持不等于实际 Umegaki 信息的可恢复性或张量化。若想调用态保持条件期望、完整熵收缩或近似张量化，需要新的近似模兼容性及其误差证明；这里不猜其块长尺度，也不据此推断原 tight 猜想错误。

## G5. 来源与阅读范围

- Matsumoto, *A new quantum version of f-divergence*, arXiv:1311.4722v4：主控核查定义范围的摘要，不声称阅读全文；G7–G13 完全自证。
- Buscemi, *Quantum f-divergences from retrodictive tests*, arXiv:2610.29696v2：主控读取 §2 的共同参考、§3 的两次 operator Jensen 谱最优证明及 §4 的标准／最大散度区分。用作参考态与散度不能混淆的文献启发，不把该文谱最优定理算作本轮成果。
- 本文件关键G3/G5/G8/G12–13已由C/E独立重算。尚未经过外部同行评审或形式化验证。
