# 联合可降解扩展的最优上界可加，及 Pauli 旗标的完备化

下文限于有限维信道。允许每个候选使用任意有限维辅助系统，维数没有统一上限。熵均以 bit 计。

## 1. 任意有限维目标信道

对信道 \(N:A\to D\)，记 \(\mathcal A(N)\) 为所有可降解 \(F:A\to B\)，要求有 CPTP 恢复 \(\mathcal R:B\to D\) 满足 \(\mathcal R F=N\)。令 \(E\) 为 \(F\) 的 Stinespring 环境。定义
\[
 u_N(\rho)=\inf_{F\in\mathcal A(N)}I_c(F,\rho),\qquad
 U(N)=\inf_{F\in\mathcal A(N)}Q(F).
\]
恒等信道可作扩展，以上量有限。可降解信道的相干信息关于输入凹，且 \(Q(F)=\max_\rho I_c(F,\rho)\)。前者由混合前后的差 \(I(X:B)-I(X:E)\ge0\)，后者由张量积时两端总相关的数据处理及量子编码定理。

**定理 1。** 对所有有限维信道 \(N_1,N_2\) 及任意输入 \(\rho_i\)，
\[
\begin{aligned}
 U(N)&=\max_\rho u_N(\rho),\\
 u_{N_1\otimes N_2}(\rho_1\otimes\rho_2)
 &=u_{N_1}(\rho_1)+u_{N_2}(\rho_2),\\
 U(N_1\otimes N_2)&=U(N_1)+U(N_2).
\end{aligned}
\]

**第一步，交换优化顺序。** \(u_N\) 是连续凹函数族的下确界，上半连续且凹，在紧致态空间上取到最大值 \(m\)。给定 \(\epsilon>0\)，开集 \(\{\rho:I_c(F,\rho)<m+\epsilon\}\) 覆盖全部态，取有限子覆盖 \(F_j\)。对输入态和有限概率单纯形用凹－线性极小极大定理，
\[
 \min_q\max_\rho \sum_j q_j I_c(F_j,\rho)
 =\max_\rho\min_j I_c(F_j,\rho)<m+\epsilon.
\]
把第 \(j\) 个等距乘 \(\sqrt{q_j}\)，附上两端各一份正交标签 \(|j\rangle\) 后相加。迹掉任一端会消去所有跨标签相干。新信道可按标签恢复和降解，其相干信息恰为上式的加权平均。故 \(U\le m+\epsilon\)，另向由弱对偶，令 \(\epsilon\downarrow0\)。此处不需要扩展集合紧致，也未假定某个有限维候选达到下确界。

**第二步，拆联合扩展。** 取 \(F:A_1A_2\to B\) 为 \(N_1\otimes N_2\) 的任意联合可降解扩展。对 \(\rho_i\) 取纯化 \(|\varphi_i\rangle_{R_i A_i}\)。两份纯化经过 \(F\) 的等距后得到纯态 \(\psi_{R_1R_2 B E}\)，本步的熵都在此态上算。

构造 \(N_1\) 的扩展 \(F_1\)。固定注入 \(|\varphi_2\rangle\)，将 \(R_2\) 通过对称擦除等距
\[
 |r\rangle\longmapsto
 \frac{|r\rangle_{D_2}|\perp\rangle_{D'_2}
        +|\perp\rangle_{D_2}|r\rangle_{D'_2}}{\sqrt2},
\]
其中擦除标记与整个输入空间正交。Bob 得 \(BD_2\)，环境得 \(ED'_2\)。Bob 丢弃 \(D_2\)，做原恢复再丢目标的第二输出，就得到 \(N_1\)。旧降解器作用于 \(B\)，保留 \(D_2\) 并重标为 \(D'_2\)，就得到新降解器。理由是旧降解关系为信道等式，对带任意参考的输入也成立，且擦除等距到两端的边缘信道完全相同。两种擦除结果各有概率 \(1/2\)，没有后选择。于是
\[
 I_c(F_1,\rho_1)=\tfrac12[S(B)+S(BR_2)-S(E)-S(ER_2)].
\]
同法构造 \(F_2\)，把上式中的 \(R_2\) 换成 \(R_1\)。由 \(S(BR_2)=S(ER_1)\) 与 \(S(BR_1)=S(ER_2)\)，
\[
 I_c(F_1,\rho_1)+I_c(F_2,\rho_2)=S(B)-S(E)=I_c(F,\rho_1\otimes\rho_2).
\]
每一项均至少为相应 \(u_{N_i}(\rho_i)\)。对联合扩展取下确界给出一向不等式，反向由独立扩展张量积得到。联合扩展的可降解性无需分别成立于两块。

**第三步，回到容量上界。** 用前两步在各自最大化 \(u_{N_i}\) 的乘积输入上得到 \(U(N_1\otimes N_2)\ge U(N_1)+U(N_2)\)。反向由独立可降解扩展张量积的容量可加性，取极限即证。对任意相关输入 \(\tau\)，独立扩展上有 \(I_c(F_1\otimes F_2,\tau)\le I_c(F_1,\tau_1)+I_c(F_2,\tau_2)\)，故 \(u_{N_1\otimes N_2}(\tau)\le u_{N_1}(\tau_1)+u_{N_2}(\tau_2)\)。

## 2. 完全 less-noisy 扩展也满足定理 1

将 \(\mathcal A(N)\) 中的可降解要求改为对任意有限经典 \(X\)、量子 \(Y\) 和联合输入 \(\omega_{XYA}\) 满足
\[
 I(X:B\mid Y)\ge I(X:E\mid Y). \tag{CLN}
\]
这里明确给定义，因为文献也使用不同强度的命名。可降解信道由数据处理满足此式。取 \(Y\) 平凡给相干信息凹性。同标签随机混合仍满足 (CLN)，因为两边标签独立于 \(XY\) 且两端皆可见。两信道的张量积也满足 (CLN)，依次把 \(E_1 E_2\) 替换为 \(B_1 E_2\)、\(B_1 B_2\)，每步把另一端的输出并入 \(Y\)。对称擦除拆分后，两端各自的条件互信息分别是保留参考 \(R_j\) 与丢失参考两支的平均。保留时两边共有 \(I(X:R_j\mid Y)\)，再取 (CLN) 的旁系统 \(YR_j\)，丢失时直接取 \(Y\)，故该类对上述拆分封闭。

还需检验 \(Q(F)=\max I_c(F,\rho)\) 和张量积可加。对任意 \(\rho_{YA}\)，令 \(\sigma=\rho_Y\otimes\rho_A\)。让经典位 \(X\) 按概率 \(\eta,1-\eta\) 选择 \(\rho,\sigma\)。两者 \(Y\) 边缘相同。(CLN) 等价于比较此实验的两侧 Holevo 信息 \(I(X:YB)\) 与 \(I(X:YE)\)。除以 \(\eta\) 后令 \(\eta\downarrow0\)，得到
\[
 I(Y:B)_\rho\ge I(Y:E)_\rho.
\]
极限来自 \(\chi=\eta D(\rho'\Vert\sigma')-D((1-\eta)\sigma'+\eta\rho'\Vert\sigma')\)，其中撇号表示任一输出。\(\rho'\) 支撑在其边缘乘积 \(\sigma'\) 的支撑内，第二项为 \(O(\eta^2)\)。因此可以在任意输入上逐块替换，得到 \(\operatorname{TC}(B_1,\ldots,B_t)\ge\operatorname{TC}(E_1,\ldots,E_t)\)，每步把其余块的混合输出作为 \(Y\)。由相干信息的总相关恒等式及产品输入，得单字母容量及张量积容量可加。第 1 节三步证明遂全部适用。

这也限制了进一步压紧上界的能力。对该类扩展，私有信息 \(I(X:B)-I(X:E)=I_c(F,\rho)-\sum_x p_xI_c(F,\rho_x)\le I_c(F,\rho)\)，因为相干信息凹且纯态得零。各张量幂同理，所以它们仍上界目标私有容量。

## 3. 任意多 qubit Pauli 目标的扩展均可化成带重数的 Pauli 旗标

设 \(d=2^m\)，\(\mathcal P=\mathbb F_2^{2m}\)，\(L=d^2\)，\(P_x\) 为 Hermitian Pauli 代表，\(P_xP_y=\alpha(x,y)P_{x+y}\)，\(\chi(x,y)=\pm1\) 为对易符号。目标为 \(N(\rho)=\sum_x p_x P_x\rho P_x\)。取任何可降解扩展，吸收恢复等距到 Bob 后，原等距可以展开为
\[
 V=\sum_x P_x\otimes |w_x\rangle_{TE},\qquad
 \langle w_y|w_x\rangle=p_x\mathbf 1_{x=y}.
\]
Bob 得物理输出及 \(T\)，环境为 \(E\)。后一式由恢复即丢弃 \(T\) 后的 Choi 态在 Bell 基上对角得到。对 \(V\) 作 Pauli 随机共轭并复制标签，得到
\[
 W=L^{-1/2}\sum_g |g\rangle_b|g\rangle_e
       \sum_x \chi(g,x)P_x\otimes |w_x\rangle.
\]
每个标签的实际物理边缘均为 \(N\)。新信道仍可降解，\(I_c\) 为各标签上旧扩展相干信息的均值，故由凹性在全混合输入最大，值为旧扩展全混合输入的相干信息。对 \(b,e\) 都施字符 Fourier 变换 \(|g\rangle\mapsto L^{-1/2}\sum_t\chi(g,t)|t\rangle\)。正交性迫使 \(x=t+u\)，其中 \(t\) 是 Bob 标签，\(u\) 是环境标签。Bob 再按 \(t\) 控制施 \(P_t\)。在环境 \(E\) 基 \(|a\rangle\) 展开后，等距化为
\[
 \sum_{u,a} P_u\otimes |v_{u,a}\rangle_{bT}|u,a\rangle_{eE},\qquad
 |v_{u,a}\rangle=L^{-1/2}\sum_t\alpha(t,t+u)|t\rangle
             (I_T\otimes\langle a|)w_{t+u}.
\]
这就是索引 \(i=(u,a)\)、标签 \(x_i=u\) 可重复的 Pauli 旗标。恢复时只需读 \(t\)，施 \(P_t\) 并丢旗标。因 \(\sum_a\|\langle t|v_{u,a}\rangle\|^2=p_{t+u}/L\)，满足精确目标。反过来，任何符合上述物理恢复条件的可降解 Pauli 旗标都是合法扩展。这证明对此类旗标取下确界无损，允许任意有限重数至关重要。

### 完全用半正定变量描述可行域

取 \(J\) 为索引集，\(G_{ij}=\langle v_j|v_i\rangle\)，\(\Pi_x\) 投影到标签 \(x\)，\(\mathcal D G=\sum_x\Pi_x G\Pi_x\)，\(\Gamma|i,j\rangle=\chi(x_i,x_j)|j,i\rangle\)。固定 \(J\) 时，可行域由下列线性约束和正半定约束给出
\[
\begin{gathered}
 H\succeq0,\quad\Gamma H\Gamma=H,\quad
 G=\operatorname{Tr}_2 H=\sum_t G_t,\quad G_t\succeq0,\quad\operatorname{Tr}G=1,\\
 \sum_t\operatorname{Tr}(\Pi_{z+t}G_t)=p_z\quad (z\in\mathcal P).
\end{gathered}
\]

确实，\(G_{t,ij}=\langle v_j|M_t|v_i\rangle\) 代表真实读出效果 \(M_t\)。反向由 \(\sum_t G_t=G\) 可视 \(G_t\) 为旗标支撑上的正二次型，自动得到一组 POVM，在支撑外随意补全。对 \(H\) 的约束为交接包 continuation/precision26/REPORT.md 第 1 节判据。为核实其多 qubit 适用性，以下给出简证。

旗标信道的互补 \(ik\) 元为 \(G_{ik}\operatorname{Tr}(P_kP_i\rho)\)。对降解器做 Pauli 群平均，可取输入表示 \(P_g\otimes I\)、输出表示 \(\operatorname{diag}_i\chi(x_i,g)\) 的协变降解器。Choi 矩阵经 \(\sum_i|i\rangle\langle i|\otimes\overline P_i\otimes I\) 共轭后与全部 \(I\otimes\overline P_g\otimes I\) 对易。Pauli 张成全部矩阵，故在该物理输入因子上为恒等，余因子为正矩阵。对后者作秩一分解，并对恒等因子取基，便得到降解等距
\[
 |b,f\rangle\longmapsto\sum_{i,\ell}|i,\ell\rangle P_i|b\rangle\langle r_{\ell i}|f\rangle,
 \qquad\sum_{i,\ell}|r_{\ell i}\rangle\langle r_{\ell i}|=I.
\]
令 \(M^\ell_{ji}=\langle r_{\ell i}|v_j\rangle\)。其行 Gram 之和为 \(G\)，且由 \(P_jP_kP_iP_j=\chi(x_j,x_k)\chi(x_j,x_i)P_kP_i\)，降解条件恰为 \(\Gamma M^\ell\) 的行 Gram 之和也是 \(G\)。对 \(\sum_\ell|M^\ell\rangle\langle M^\ell|\) 作 \(\Gamma\) 平均即给出 \(H\)。反向将 \(H\) 在 \(\Gamma\) 的正负特征空间内分别分解为秩一项，取各 \(M^\ell\) 的行向量直和作旗标，以坐标基作 \(r_{\ell i}\) 即可，Gram 相同保证原旗标支撑上的等距等价。

Pauli 共轭凹性及全混合输入的两端熵于是给出
\[
 U(N)=m-\sup_{J,H,(G_t)} D(G\Vert\mathcal DG).
\]
这里 \(D(G\Vert\mathcal DG)=S(\mathcal DG)-S(G)\)。即使固定 \(J\)，最大化凸函数也不能当作一次普通 SDP 最优化。仅取单个实数正对称振幅 \(M\)（满足 \(\Gamma M=M\)）只是充分子族。本结论未给这类纯实见证的完备性，也未给维数截断模量。

## 4. 对试点与式 (4a) 的意义

* 联合 \(k\) 次使用的所有可降解扩展给出的最优每位上界严格等于 \(U(N_p)\)。增加块长可能改善某个受限族的记录，改进也必可由更一般的单块扩展任意逼近。对 (CLN) 扩展，最优值亦各自可加，其单块值可低于可降解族。
* 更强的局限直接来自交接包的真实私有信息见证。取二元等概率输入 \(\operatorname{diag}(1-2^{-15},2^{-15})\) 与其交换态，平均为全混合。在 \(p=.10\)，该私有信息超过 \(R_h+0.000008496939981\)。故上述两类联合扩展的容量除以块长均超过此数。若实际量子容量等于 hashing，单靠此类上证书不能给出所需趋零尾界。此为条件陈述，没有认定 \(Q=R_h\)。
* \(U\) 的可加性不意味着 \(Q\) 可加，亦不限制一般非稳定子编码所能取得的正则化增益。上面各等式针对扩展，未把辅助标签当作式 (4a) 可用的原域读出，也未将 \(u_N\) 误当作单块真实竞争项。

## 5. 文献位置与复核

[Ouyang, QIC 2014](https://arxiv.org/abs/1106.2337) 用群平均控制可降解信道的优化输入。[Kianvash、Fanizza、Giovannetti, Quantum 2022](https://arxiv.org/abs/2008.02461) 给出旗标的充分判据，并提出通过张量幂放宽其判据寻找更好上界。[Hirche, 2026](https://arxiv.org/abs/2610.03706) 讨论完全比较及其与估计和私有容量的关系。[Lin, 2026](https://arxiv.org/abs/2612.04887) 在加性高斯噪声问题中研究可降解扩展上界何时可降至零。上述有限维下确界结论由本节独立推导，未据检索主张首创，也不直接外推至无限维信道。

运行 python3 verify_extension.py 可在小维度验证对称擦除的熵等式、具体降解映射、Pauli 变换以及含复数相位的真实恢复。浮点检验仅作代数复核。
