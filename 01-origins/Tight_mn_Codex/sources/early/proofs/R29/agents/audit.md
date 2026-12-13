# E：独立审查、真实噪声的方差支付与两类边界

日期：2026-10-24，Round 29。所有熵以 2 为底。本文没有证明 G_n 的有效尾界，也没有构造正净 G_n 的反例。核心新增推导是：真实 k 位点浴的任何 Hermitian 估计量，其均值算子的方差必须支付一个与 n 无关的局部噪声代价。这个二次型结论仍不等于本题所需的 signed 有限熵或局部信用不等式。

## 1 文献核查及使用范围

先检索信息锁定、量子统计充分性、单调度量、测量噪声与扰动以及通道可逆性，以下只列一手来源。

- Gao–Li–Marvian–Rouzé, [Sufficient statistic and recoverability via Quantum Fisher Information metrics](https://arxiv.org/html/2302.02341v1)。读取引言、regular QFI 定义相关段落、SLD/RLD 不充分性讨论及全文结构；未逐行审定全部恢复界。用途：严格区分物理 Hermitian 方差/SLD 结构与 Umegaki/BKM 的充分性要求。
- Hiai–Mosonyi, [Different quantum f-divergences and the reversibility of quantum operations](https://arxiv.org/html/1604.03089v4)。读取 §4.2、Example 4.8 及 preservation conditions 的相关论述。用途：最大 f 散度的等号不蕴含普通相对熵可逆，不能用广义似然谱保持补上本题缺口。
- DiVincenzo–Horodecki–Leung–Smolin–Terhal, [Locking classical correlation in quantum states](https://arxiv.org/abs/quant-ph/0303088)。本轮只读取摘要。其任务是可访问信息/经典相关，不作为本题互信息差或实际 K_n 的反例。
- Terashima, [Optimal quantum measurements for additive information and disturbance measures](https://arxiv.org/html/2507.03346v1)。读取定义、§4 的物理可达区及完全未知纯态的任务设定。其对数保真度/可逆率指标不同于本题完整参考得分，不迁移其 tradeoff。
- Ozawa, [Universally valid reformulation of the Heisenberg uncertainty principle on noise and disturbance in measurement](https://arxiv.org/abs/quant-ph/0207121)。本轮只核对摘要与出版元数据；HTML 正文不可用。下文噪声算子证明是可直接核查的独立重构，不依赖未读正文，也不声称该思想首创。

## 2 对共同证书的审查：价格与曲率的精确消去

记根得分 t_0=t_(K tensor K)(tau)。对同一实际历史，令

\[
c_{ih}=t_{F_{ih}}(\sigma_{ih})-t_{F_{ih}}(\omega_{ih}),\qquad
d_{ih}=t_{F_{ih}}(\sigma_{ih})-t_K(\zeta_{ih}),
\]

其中 zeta_ih 为合法根 singlet 比较态，e_ih>=d_ih，松弛 s_ih=e_ih-d_ih>=0。

共同证书为

\[
E_T=\sum_hq_h(e_{1h}+e_{2h}),\qquad
U_T=\sum_hq_h(\Xi_h-c_{1h}-c_{2h})-P_T.
\]

因为 Xi_h-c_1h-c_2h=t_joint,h(omega_h)-t_F1h(sigma_1h)-t_F2h(sigma_2h)，而 t_0=sum q t_joint,h-P_T，所以严格有

\[
\boxed{E_T+U_T=t_0-\sum_hq_h[t_K(\zeta_{1h})+t_K(\zeta_{2h})]+\sum_hq_h(s_{1h}+s_{2h}).}
\tag{E.1}
\]

令 g=t_0-2a_n，则

\[
\boxed{E_T+U_T-g=\sum_hq_h[(a_n-t_K(\zeta_{1h}))+(a_n-t_K(\zeta_{2h}))+s_{1h}+s_{2h}]\ge0.}
\tag{E.2}
\]

这与 terminal29 的 D1 独立核对一致。它没有否定检验构造的作用：检验可以帮助选出更好的 zeta。但任何真正改善总证书的步骤，必须改善这些合法比较态的平均得分或减少比较松弛；仅增加记录/提取曲率并不自动减少证书。

## 3 非交换成功历史的独立核查

### 3.1 真实历史仍可在原 W 坐标中逐步分析

设每步实际成功浴算子满足

\[
(I_B\otimes A_{s,j})W=c_jWL_j,\qquad
L_j=I+\varepsilon_jX_j>0.
\]

X_j 可不交换，物理支持也可随步数变化。连续成功后未归一化等距作用为

\[
W A^{(j)},\qquad A^{(j)}=c_jL_j\cdots c_1L_1.
\]

所有 A^(j) 可逆。因此到达第 j 步时，可以把当前态写成原 W 作用于更新后的输入态，并把更新同样作用到其完整参考纯化；不需要假定成功算子交换。

第 j 步失败的输入效应为 D_f,j=I-c_j^2L_j^2>0，记 M_f,j=sqrt(D_f,j)。当前失败的物理映射可写 W_f,j M_f,j A^(j-1)。极分解

\[
M_{f,j}A^{(j-1)}=U_j|M_{f,j}A^{(j-1)}|
\]

中 U_j 是整个 A_n 上的酉，故根规范叶信道是 F_f,j 的输入酉重参数化。根规范输入由可逆正因子 |M_f,j A^(j-1)| 更新。全成功叶同理。

所以每个叶后验保持原输入秩，并且首次失败叶的最优值比较只需支付该次失败支持的成本。这里吸收的是允许重新优化的输入酉；不是声称根物理浴操作的支持并集变小。

### 3.2 记录互信息不超过 2 比特

记 alpha_j=r_p^(k_j)>=3，c_j=(1+alpha_j epsilon_j)^-1。由谱界

\[
a_jI\preceq D_{f,j}\preceq b_jI,
\]

\[
a_j=1-\frac{(1+\varepsilon_j)^2}{(1+\alpha_j\varepsilon_j)^2},\qquad
b_j=1-\frac{(1-\varepsilon_j)^2}{(1+\alpha_j\varepsilon_j)^2},
\]

有 b_j/a_j<=2。条件于到达该步，失败概率 eta_j>=a_j。二值效应 D<=bI 的独立硬币表示给对任意参考扩张

\[
I(R:Z_j\mid\text{到达})\le b_jh_2(\eta_j/b_j)\le b_j\le2\eta_j.
\]

若 s_j 为到达概率，完整首次失败记录可等价为补齐停止后常量的有限二值序列。链式法则给

\[
I(R:H_T)\le\sum_js_j2\eta_j\le2,
\tag{E.3}
\]

因为 sum s_j eta_j 为首次失败的总概率，至多 1。根参考条件态的变化已包含在每步条件互信息中，无需参考维数界。

### 3.3 双块熵及平均输入相关的限制

先作第一块历史 H1，再作第二块历史 H2。条件于 H1 后，第二块的当前完整参考包含第一块后验和原 R，所以由 E.3 和数据处理

\[
I(R:H_1H_2)=I(R:H_1)+I(R:H_2\mid H_1)\le4.
\]

整体 instrument 高效，故

\[
S(\tau)-\sum_hq_hS(\omega_h)=I(R:H_1H_2)\le4.
\tag{E.4}
\]

这不授权对 P_T=I(R:H)+2I(R:H|B) 给同样的 4 比特界；条件信息可能不同，必须使用真实价格支付。

另一个直接结果：单块仪器若对其完整输入参考的信息至多 C，则它造成的平均两块输入互信息下降至多 2C。事实上对单边记录 Z，设 J1=I(A2R:Z)，J12=I(R:Z)，则

\[
I(A_1:A_2)-\sum_zq_zI(A'_1:A_2)_{\omega_z}
=J_1+I(A_2:Z)-J_{12}\le2C.
\]

相减公式来自三个输入熵的 ensemble 展开；两个上界由 I(A2:Z)<=J1<=C。双块首次失败历史因此最多降低 8 比特的平均输入互信息。此结论只限制输入相关，不能替代输出 signed Xi 的比较。

## 4 可观测量重构的噪声与正交缺陷

设实际 Stinespring 等距 W:A->B tensor E，E通道记为 mathcal E。对 Hermitian J_E，令

\[
H=\mathcal E^\dagger(J),\qquad
S=(I_B\otimes J)W-WH.
\]

则 W^dagger S=0，直接展开得到

\[
\boxed{S^\dagger S=\mathcal E^\dagger(J^2)-H^2\succeq0.}
\tag{E.5}
\]

所以状态加权噪声为

\[
\nu_\rho(J)=\operatorname{Tr}\rho S^\dagger S
=\operatorname{Var}_{\mathcal E(\rho)}(J)-\operatorname{Var}_\rho(H).
\tag{E.6}
\]

可将它对所有均值重构 J 优化；下文下界对每个 J 成立，因此也对最优值成立。

## 5 新的一般量化关系：Bob 的保留相干迫使 Hermitian 浴估计付费

### 5.1 一般有限维定理

假设 Bob 信道 K 在 Hilbert–Schmidt 范数上满足

\[
\|K(X)\|_2\ge\kappa\|X\|_2
\quad\text{对所有输入算子 }X.
\tag{E.7}
\]

则对任意状态 rho、任意 Hermitian J 和 H=E^dagger(J)，有

\[
\boxed{\nu_\rho(J)\ge\frac{\kappa^2}{2}\operatorname{Var}_\rho(H).}
\tag{E.8}
\]

不要求 rho 忠实，也不使用最小谱地板。

**纯态证明。** 令 psi 为单位输入向量，w=Wpsi，s=Spsi，h=<psi,Hpsi>，chi=(H-h)psi。于是 chi 与 psi 正交，||chi||^2=Var_psi(H)。因为 J Hermitian 且仅作用 E，部分迹消去其交换子，得到

\[
K(|\psi\rangle\langle\chi|-|\chi\rangle\langle\psi|)
=\operatorname{Tr}_E(|s\rangle\langle w|-|w\rangle\langle s|).
\tag{E.9}
\]

输入反 Hermitian 算子的 Hilbert–Schmidt 范数为 sqrt(2)||chi||。另一方面，对任意 u,v，||Tr_E|u><v|||_1<=||u||||v||，由迹范数对偶和 Cauchy–Schwarz 即得。结合 E.7、||w||=1 及 ||X||_2<=||X||_1：

\[
\sqrt2\kappa\|\chi\|
\le\|K(|\psi\rangle\langle\chi|-|\chi\rangle\langle\psi|)\|_2
\le2\|s\|.
\]

平方即 E.8 的纯态版本。

**混态证明：同均值纯分解。** 令 h=Tr rho H，在 rho 的支撑上取 A=sqrt(rho)(H-hI)sqrt(rho)，其迹为零。先取 A 的正交特征基，再作离散 Fourier 变换，得到每个对角元 <e_j,A e_j>=0 的正交基。置

\[
q_j=\langle e_j,\rho e_j\rangle,\qquad
|\psi_j\rangle=\sqrt\rho|e_j\rangle/\sqrt{q_j}.
\]

则 rho=sum q_j|psi_j><psi_j|，且每个 <psi_j,Hpsi_j>=h。因此

\[
\sum_jq_j\operatorname{Var}_{\psi_j}(H)
=\operatorname{Var}_\rho(H).
\]

对纯态下界求平均，左侧正好为 Tr rho S^dagger S，证明 E.8。

### 5.2 实际退极化 K_n

令 lambda=1-4p/3>0。Pauli 字是 Hilbert–Schmidt 正交基，N_p^tensor n 的乘子为 lambda^(weight)，均至少 lambda^n。V_n 等距嵌入保持输入算子的 Hilbert–Schmidt 范数，故 E.7 可取 kappa=lambda^n。因此

\[
\boxed{\nu_\rho(J)\ge\tfrac12\lambda^{2n}\operatorname{Var}_\rho(H).}
\tag{E.10}
\]

这个全块常数随 n 指数小，单独不能给出有用的 G_n 尾界。

### 5.3 真正局部版本：常数依赖 k，不依赖 n

physical29 提出了下列压缩扩展，我独立核查如下。若 J 只作用 k 个物理浴位置 C，令 E_C 为完整 k 位点物理互补信道，H_C=E_C^dagger(J)。实际逻辑均值为

\[
H=V_n^\dagger(I_{\bar C}\otimes H_C)V_n.
\]

令 rho_C 为实际物理输入 V_n rho V_n^dagger 的 C 边缘，并记

\[
D=\operatorname{Tr}\rho_C H_C^2-\operatorname{Tr}\rho H^2
=\|(I-V_nV_n^\dagger)(I\otimes H_C)V_n\sqrt\rho\|_2^2\ge0.
\tag{E.11}
\]

则恰有

\[
\nu_{\rm log}=\nu_{\rm phys}(\rho_C,J)+D,\qquad
\operatorname{Var}_{\rho_C}(H_C)=\operatorname{Var}_{\rho}(H)+D.
\]

对完整 k 位点物理信道使用 E.8，取 kappa=lambda^k，得到

\[
\boxed{
\nu_{\rm log}
\ge\tfrac12\lambda^{2k}\operatorname{Var}_\rho(H)
+(1+\tfrac12\lambda^{2k})D
\ge\tfrac12\lambda^{2k}\operatorname{Var}_\rho(H).
}
\tag{E.12}
\]

这对所有 n、所有输入谱、所有重数都成立。若物理 H_C 保持 singlet 像，D=0；不保持时 D 是额外正代价。

E.12 是真实物理支持的量化限制：浴侧 Hermitian 估计若对逻辑输入有非零方差，必须付出同阶噪声。它与无权代数可逆性不同。其方向是一个噪声下界，尚未转成局部 t 得分信用或 signed BKM 上界；不能据此宣称 G_n 下降。

## 6 最优缺陷的零空间：独立核查及记忆限定

physical29 的最优估计公式设 rho>0、sigma=E(rho)>0（最小浴支撑）。令 L_sigma(J)=(sigma J+J sigma)/2，M_rho=E^dagger L_sigma^-1 E。E 在实际 Gram 坐标中单射，因此 M_rho 正定。约束 E^dagger J=H 的严格凸二次最小化给

\[
J_*=L_\sigma^{-1}E(M_\rho^{-1}H),\qquad
\nu_\rho(H)=\operatorname{Tr}H M_\rho^{-1}(H)-\operatorname{Tr}\rho H^2.
\tag{E.13}
\]

用拉格朗日乘子可直接核对：L_sigma J=E(X)，约束给 M_rho X=H。

若最优缺陷为零，rho 忠实使 S=0。对每个 Bob observable O，

\[
[H,K^\dagger(O)]
=W^\dagger(O\otimes I)S-S^\dagger(O\otimes I)W=0.
\]

K 单射意味着 K^dagger 满射到 B(A_n)，故 H 为标量。反向标量取 J=cI。所以 faithful 单块输入的最优缺陷为零当且仅当 H 标量。

非最小浴支撑的 off-support blocks 不改变均值，并给二阶矩增加正项 J_01J_10，因此压缩到最小支撑不会劣化最优值。唯一性仅对该最小支撑成立。

**量子记忆限定。** 若比较的是 E tensor id_C，零缺陷空间包含 I_A tensor B(C)，不再仅是标量。其互补信道为 K tensor Tr_C，相关可观测量交换子的范围为 K^dagger(O) tensor I_C，交换子零空间为 I_A tensor B(C)。所以不能把单块的“仅标量”结论无损提升成完整记忆下的绝对方差间隙。

## 7 一个真实 K_n 上的谱边界族：绝对间隙不能统一

取 n>=4，d_A=dim A_n>=2，d_B=2^n。在最小浴坐标，C_n>0，E(rho)=C_n^(1/2)(I_B tensor rho)C_n^(1/2)。实际 Bob 输出满足 K(psi)>=beta I_B，beta=(2p/3)^n。因此纯输入 psi 的 E(psi) 秩为 d_B，而最小浴维数为 d_B*d_A。

令 Q 为 E(psi) 的核投影，H=E^dagger(Q)。则 0<=H<=I，且 <psi,Hpsi>=0，所以 Hpsi=0。另一方面 E(I/d_A)=C_n/d_A>0，故 H 非零，进而 H 不是标量。

J=Q 是可行 Hermitian 均值重构，J^2=Q，因此

\[
\nu_\psi(J)=\operatorname{Tr}\psi(H-H^2)=0.
\]

令 faithful rho_delta=(1-delta)psi+delta I/d_A。对最优缺陷有

\[
0<\nu_{\rho_\delta}(H)
\le\delta\operatorname{Tr}(I/d_A)(H-H^2)
\le\delta/4\longrightarrow0.
\tag{E.14}
\]

可将 H 平移并按固定非标量范数归一化，上述趋零结论仍成立。这排除与输入谱无关的绝对缺陷间隙。它不排除 E.8/E.12 的状态加权间隙：此族 Var_(rho_delta)(H) 也趋零。

这个例子没有证明正净 G_n，不能用于否定有效尾界。

## 8 其他 agent 关键结论的独立检查

### 8.1 A 的 rank barrier

令 h4=h2(p)+p log2 3，beta=(2p/3)^n。对 rho 的 top-r 谱截断 rho_r，尾质量 epsilon，正交残差 sigma，有

\[
\rho=(1-\epsilon)\rho_r+\epsilon\sigma.
\]

Bob 侧由 D(Krho||Krho_r)>=0 和 Krho_r>=beta I 给

\[
S(K\rho)-S(K\rho_r)\le\epsilon\log_2\beta^{-1}.
\]

环境熵凹性及固定 Pauli 标签对角元给 S(E rho_r)<=n h4，故环境熵差>=-epsilon n h4。正交输入分解给输入熵差>=h2(epsilon)-epsilon log2 r。于是

\[
t_K(\rho)\le t_K(\rho_r)
+\epsilon[2\log_2\beta^{-1}+2nh4+\log_2r]-h_2(\epsilon).
\tag{E.15}
\]

令 M_r=max_(rank<=r)t_K。紧性与连续性保证极值达到。设 rho_* 达到 M_r。其邻域内任意 rho 的 top-r 尾质量 epsilon 不超过 trace distance(rho,rho_*)，因为 rho_* 的支持秩至多 r。取该距离小于 2^(-C-1)，C 为 E.15 中方括号，则 epsilon C-h2(epsilon)<0（epsilon>0）。因此 rho_* 是整个状态空间上的非严格局部最大值。严格性不成立于所有 rank<=r 方向，必须保留“非严格”。

由实际噪声单向性（unital）与环境熵界，任意 rank-r 平坦输入有 t>=log2r-2nh4，而 t<=S<=log2r。又 a_n>=log2d_n-2nh4。因此固定 h4<1/4、r=floor 2^(n/2) 时，M_r>0，且 a_n-M_r>=(1/2-2h4)n-O(log n)>0。达到 M_r 的输入秩至少 2^(M_r)，为指数级。这是实际模型中局部得分优化不能替代全局比较的解析障碍，不是新的操作率界。

### 8.2 D 的 spectator completion

独立检查 terminal29 D3/D4：把旁观输入 Z 保留在 multiplicity 状态 xi_(M_s Z) 中，twirl 熵增加的条件系统成为 M_s Z，2log r_s 界不变。完整 R 纯化 xi_(M_s Z)，新增载体 T 与 R 独立，故 R27 载体补全仍有效。实际旁观信道 J 始终保留，常数不含其维数。

因此每个真实 k-site 分支 F 满足 A(F,J)<=A(K_n,J)+C_k，其中 A 是保留 J 的联合最优值，不能替换成 a_n。对双块实际叶，beta_h<=b_n+e1h+e2h；联合根近最优缺口 epsilon12 给

\[
\sum_hq_h[\beta_h-t_{F_{1h}\otimes F_{2h}}(\omega_h)]+P_T
\le\epsilon_{12}+E_T.
\tag{E.16}
\]

这为联合优化器给出受控条件化稳定性，即使两个边缘各自不近最优。它仍含 b_n 对近最优性的定义，没有给出 b_n 或 G_n 的上界。

### 8.3 B 的有限弱探针与四阶余项

独立检查 physical29 B4。实际浴根 A_±=sqrt((I±epsilon J)/2)，理想输入根 M_±=sqrt((I±epsilon H)/2)，Delta_±=(I tensor A_±)W-W M_±。平方根恒等式严格给

\[
(I\otimes A_\pm)\Delta_\pm+\Delta_\pm M_\pm
=\pm\epsilon S_J/2.
\]

若 z=epsilon||J||<1，写 sqrt(1+x)=sum b_m x^m。偶数 m>=2 的 b_m 均为负，奇数 m>=3 的 b_m 均为正。定义

\[
a_2=1-\tfrac12(\sqrt{1+z}+\sqrt{1-z}),\qquad
a_3=\tfrac12(\sqrt{1+z}-\sqrt{1-z}-z).
\]

Delta_± 的偶部分 E_2 范数<=sqrt2 a2，奇部分 O=epsilon S_J/(2sqrt2)+O3，其中 ||O3||<=sqrt2 a3。两个分支平方相加使奇偶交叉项完全抵消。由于 ||epsilon S_J/(2sqrt2)||<=z/sqrt2，主项恰为 epsilon² nu_rho(J)/4，余项不超过

\[
R(z)=4za_3+4a_3^2+4a_2^2=O(z^4).
\]

所以

\[
\left|\sum_\pm\|\Delta_\pm\sqrt\rho\|_2^2-\epsilon^2\nu_\rho(J)/4\right|\le R(z).
\]

实际与理想的相干旗标映射都为等距；完整参考下纯输出的 trace distance 不超过两向量之差的范数，因此该不归一化分支和给出 trace-distance 上界，不出现 1/q_h。它不是 trace-distance 下界。

二值记录的 cq Petz-2 矩上界也核对正确：I(R:Z)<=epsilon² Var_rho(H)/(ln2(1-z²))。结合 E.12，得到同一探针的 mismatch 下界 lambda^(2k) ln2(1-z²) I(R:Z)/8-R(z)。这不是有限 t 得分信用定理，仍不能上界 U_T。

## 9 平衡的精确非 Hermitian 滤波：高优先级独立核查

这是 physical29 在本轮后半提出的新构造。与旧单一成功方向相比，正负两个成功方向的线性范数代价互相抵消，失败概率从 O(epsilon) 改成 O(epsilon²)。以下核查包括全部正负成功历史，而非只分析一条成功路径。

### 9.1 单步 instrument 与实际规范分支

设实际 k 位点浴算子 T 满足 (I tensor T)W=WX，X=X^dagger 为保持完整 singlet 的合法输入方向。取 x=||X||，M>=||T|| 且 M>x，epsilon x<1，令

\[
c=(1+\epsilon^2M^2)^{-1/2},\qquad
A_\pm=c(I\pm\epsilon T)/\sqrt2,
\]

\[
A_f=\sqrt{I-c^2(I+\epsilon^2T^\dagger T)}.
\tag{E.17}
\]

因为 sum A_±^dag A_±=c²(I+epsilon²T^dag T)<=I，这是真实高效浴仪器。成功物理映射严格为

\[
(I\otimes A_\pm)W=\frac c{\sqrt2}W(I\pm\epsilon X).
\]

两个 I±epsilon X 正定可逆，所以每个详细成功分支的规范信道都是原 K。输入效应为

\[
D_\pm=\frac{c^2}2(I\pm\epsilon X)^2,
\quad D_s=c^2(I+\epsilon^2X^2),
\]

\[
\boxed{D_f=c^2\epsilon^2(M^2I-X^2)>0.}
\tag{E.18}
\]

因此失败概率 eta=c²epsilon²(M²-Tr rho X²)，为 O(epsilon²)。失败规范信道仍只改变相同的 k 位点实际噪声，完整剩余环境保留。

### 9.2 同一步完整参考记录的二次预算

把三值记录 Z 分成成功/失败标志 F 和成功时的正负号。令

\[
v=c^2\epsilon^2M^2,\qquad
\Gamma=\frac{M^2}{M^2-x^2},\qquad
\eta\in[v/\Gamma,v].
\]

旗标效应 D_f<=vI 的稀薄记录界给

\[
I(R:F)\le v h_2(\eta/v)
\le\eta\Gamma h_2(1/\Gamma).
\tag{E.19}
\]

最后一步使用 h2(t)/t 随 t 单调下降，eta/v>=1/Gamma。

条件成功的参考—正负记录 cq 态，可由规范粗成功后验 sqrt(D_s)rho sqrt(D_s)/(1-eta) 上的 POVM

\[
\frac12(I\pm Y),\qquad
Y=\frac{2\epsilon X}{I+\epsilon^2X^2}
\]

精确重建。这里只重建 reference–record cq 态，不把实际粗成功的量子输出误认成单一 K 分支。令

\[
y=\|Y\|\le\frac{2\epsilon x}{1+\epsilon^2x^2}<1.
\]

POVM (I±Y)/2 可由 (I±Y/y)/2 后接 crossover probability (1-y)/2 的二元对称信道产生。因此对任意量子参考扩张，其记录互信息不超过该经典信道容量

\[
I(R:\pm\mid F=s)\le\phi(y),\qquad
\phi(y)=1-h_2((1+y)/2)\le y^2.
\tag{E.20}
\]

第一步由 classical-to-quantum channel 的数据处理及二元对称信道容量得到；phi(y)<=y² 可由 phi 的非负偶幂级数及 phi(1)=1 直接证明。

记 m2=Tr rho X²。由 1-eta=c²(1+epsilon²m2)，有

\[
\frac{(1-\eta)y^2}{\eta}
\le\frac{4x^2}{(M^2-x^2)(1+\epsilon^2x^2)}
\le4(\Gamma-1).
\]

合并 E.19–E.20 得

\[
\boxed{I(R:Z)\le K_\Gamma\eta,\qquad
K_\Gamma=\Gamma h_2(1/\Gamma)+4(\Gamma-1).}
\tag{E.21}
\]

这对实际原输入的完整纯化和任意参考扩张都成立。若 M>=3x，则 Gamma<=9/8，K_Gamma 随 Gamma 单调增加，所以

\[
K_\Gamma\le K_0=\frac94\log_2 3-\frac52<1.067.
\tag{E.22}
\]

实际 Pauli 右乘实现可以取 M=r_p^k||X_phys||，r_p>=3，因 ||X_log||<=||X_phys||，自然满足此条件。X=0 的平凡情形记录不携带输入信息，可单独取零预算。

### 9.3 全部正负成功分支形成的有限树

允许每个成功符号后自适应选择下一方向、位置和强度，首次失败则停止。每个成功节点 v 的原 W 表示为 W A_v，其中 A_v 是之前所有正负成功算子的可逆乘积；不要求它们交换。

第 v 个节点条件失败概率为 eta_v，到达概率为 p_v。对其当前完整参考应用 E.21。只要各节点 M_v>=3||X_v||，有限树链式法则给

\[
\boxed{I(R:H_T)\le K_0\sum_{v\in\mathrm{alive}}p_v\eta_v\le K_0.}
\tag{E.23}
\]

求和等于截至终端的首次失败总概率，不超过 1。正负成功路径数可以指数增长；它没有进入最终参考信息上界。

每个首次失败叶仍可写 W_f M_f A_v，再极分解 M_f A_v=U|M_f A_v|，所以它是当前 k 位点失败信道的输入酉重参数化。其余所有过去成功支持都吸收到允许重新优化的输入中。这给与旧历史同样的比较支付，但单步失败质量为二次小量。所有叶后验仍保持原输入秩。

这不是沿用旧两比特记录界；它是一个有正负分支的新历史定理。它尚未证明 U_T 变小。特别是，在保留完整比较的总证书中，E.1 的消去仍然成立，不能只因失败成本变成二次就声称 G_n 的上界已经改善。

### 9.4 A 的同探针二次价格与有限比较信用

独立核对 entropy29 A7。平衡探针的失败根恰为 epsilon c sqrt(M²-T^dagger T)，所以其规范失败信道与后验不依赖 epsilon。记 sigma_RB=(id tensor K)(psi_RA)，m=Tr rho X，s=Tr rho X²，v=M²-s；Gamma_1=(id tensor K)({X,psi})，Gamma_2=(id tensor K)(XpsiX)，Delta_Q=Gamma_1,Q-2m sigma_Q。非选择性浴操作保持 RB，因此归一化失败状态严格为

\[
f_Q=(M^2\sigma_Q-\Gamma_{2,Q})/v,\qquad Q=R,B,RB.
\]

实际 K 的 Choi 矩阵严格正，故 sigma_RB 在 supp rho_R tensor B 上严格正；sigma_R 和 sigma_B 在其相应支撑上同样忠实。于是相对熵的二阶展开可以在固定输入与固定 n 下使用，不要求输入本身全秩。

由 I(Q:Z)=sum q_z D(sigma_Q,z||sigma_Q)，成功两支的中心化一阶变化为 ±epsilon Delta_Q，失败概率 eta=epsilon²c²v，得

\[
\lim_{\epsilon\to0}\frac{I(Q:Z)}{\epsilon^2}
=\frac{Q_{\sigma_Q}(\Delta_Q)}{2\ln2}+vD(f_Q\|\sigma_Q).
\]

所以 P=I(R:Z)+2I(R:Z|B) 的系数为

\[
p_X=\frac{Q_R+2Q_{RB}-2Q_B}{2\ln2}
+v[D(f_R\|\sigma_R)+2D(f_{RB}\|\sigma_{RB})-2D(f_B\|\sigma_B)].
\]

两个方括号群分别由 BKM 和普通相对熵的数据处理为非负。成功 ensemble 相对原输入的二阶重心漂移不能忽略；本公式用正确的 cq 相对熵展开，且保留失败项。这里仅断言 pointwise 极限，不断言跨谱、跨 n 的统一余项。

若具体失败比较态 zeta_f 的实际补全损失 ell_f=t_Ff(rho_f)-t_K(zeta_f)，并取成功比较 zeta_±=rho_±，则精确匹配给

\[
\sum_zq_z[t_K(\zeta_z)-t_K(\rho)]=P_\epsilon-\eta\ell_f.
\]

这是有限参数下真实同探针信用，正部分可由 root 与三个候选中的最高得分态实现；p_X>v ell_f 为二次阶严格改善的充分条件。它仍没有证明每个正净联合收益都产生这样的方向。精确优化器给 p_X<=v C_k；对固定近最优缺口 delta，不得把 P<=delta+eta C_k 除以 epsilon²后删掉 delta。

### 9.5 D 的 crossed-boundary 返回关系

对只在第二块实施仪器的联合输入，theta_L=2S(B2|B1)-2S(E2|E1)-S(A2|B1E1) 满足 t_joint=t_K(tau1)+theta_L。第一块的 steering ensemble 曲率严格为

\[
M_K=2I(B_1:H)-2I(E_1:H)-I(B_1E_1:H)\in[-3\chi,\chi],
\quad\chi=I(A_1:H).
\]

于是 theta_root=sum q theta_leaf-P_T-M_K。平衡树给 chi<=K0 f_T，联合近最优性给 P_T<=epsilon12+C_k f_T，所以平均 theta 漂移位于 [-3K0 f_T, epsilon12+(C_k+K0)f_T]。对 Schur 返回必须保留所有自旋标签的真实权重；这个 ensemble 保持 spectator 第一块边缘的平均值，且其新增标签信息至多 sum_fail q log2(k_h+1)。因此 terminal29 D43–D45 的二阶、全块长返回关系正确。

这些等式运送同一个 crossed-CMI 差到分支或同类合法输入，并不控制它的绝对大小。该差为 2[I(B2:E1|B1)-I(E2:B1|E1)]；同记忆完整熵比较不能自动支付它。

## 10 置换 involution 的失败分支：显式少噪信道与真实信息增量

本节将平衡仪器的失败从一个未知叶信道，进一步识别成一个有明确 Bob 降解关系的实际信道。它适用于实际物理置换 involution 方向（例如 transposition），不扩展到任意非酉 X。

### 10.1 从同一原始 Kraus 基解出失败信道

设 X²=I 是逻辑置换，Bob 上相应的物理置换为 U，U²=I。实际噪声的置换协变给

\[
K\circ\operatorname{Ad}_X=\operatorname{Ad}_U\circ K.
\]

使用与平衡基仅差一个 Hadamard 旋转的原始浴仪器

\[
B_0=cI,\qquad B_1=c\epsilon T_X,\qquad B_f=A_f.
\]

其输入效应为 c²I、c²epsilon²I、eta I，eta=c²epsilon²(M²-1)。因此失败后输入仍为原 rho；无选择浴操作不改变 Bob，严格有

\[
K=c^2K+c^2\epsilon^2K\circ\operatorname{Ad}_X+\eta F_f.
\]

解得与 epsilon 无关的实际失败信道

\[
\boxed{F_f=\frac{M^2K-K\circ\operatorname{Ad}_X}{M^2-1}
=\frac{M^2\operatorname{id}-\operatorname{Ad}_U}{M^2-1}\circ K.}
\tag{E.24}
\]

F_f 的完全正性来自前面的实际仪器构造；不声称右侧括号本身是完全正映射。

定义 Bob 随机酉信道

\[
\mathcal D_B=\frac{M^2\operatorname{id}+\operatorname{Ad}_U}{M^2+1}.
\]

两项系数非负且和为一。由 Ad_U²=id，直接相乘得到

\[
\boxed{K=\mathcal D_B\circ F_f.}
\tag{E.25}
\]

所以失败分支在这个精确意义下比原 K 少噪，而不是一个可随意忽略的擦除或无信息分支。

### 10.2 失败得分改善是完整参考的条件信息

取 F_f 的实际完整等距 A->B_tilde E_f，再接 D_B 的等距 B_tilde->B E_D。对完整纯化 R，有纯态 R B E_D E_f。输入不变时

\[
t_F(\rho)=2I_c(F,\rho)-S(\rho),\quad
I_c(F,\rho)=I(R:B_F)-S(\rho).
\]

因此由 D_B 的等距与链式法则，

\[
\boxed{t_{F_f}(\rho)-t_K(\rho)
=2[I(R:\widetilde B)-I(R:B)]
=2I(R:E_D\mid B)\ge0.}
\tag{E.26}
\]

E_f 始终保留；K 在此等距下的完整环境为 E_f E_D，与原 K 的实际互补只差合法 Stinespring 环境等距。纯态 CMI 对偶也给 I(R:E_D|B)=I(R:E_D|E_f)，但证明不需删除 E_f。

原始仪器的两个成功得分都等于 t_K(rho)：一个输入为 rho，另一个为 XrhoX，后者由实际置换协变等分。精确匹配式于是给

\[
\boxed{P_{\rm prim}(\rho)
=\eta[t_{F_f}(\rho)-t_K(\rho)]
=2\eta I(R:E_D\mid B).}
\tag{E.27}
\]

这是同一实际控制的失败增强基线。平衡基与原始基失败完全相同，而 physical/credit agent 的 P_bal-P_prim=q_s mathscr D 正是超出这个基线的局部得分信用。

### 10.3 原始联合相互作用在 Bob 降解下的严格单调性

以下论证更一般：若 K=D_B F 是任意实际 Bob 后处理，另一输入块仍通过实际 L，所有环境完整保留，则

\[
\boxed{\Xi_{K,L}(\tau)-\Xi_{F,L}(\tau)\ge0.}
\tag{E.28}
\]

证明给出精确余项。令 R 完全纯化 tau_A1A2，在同一个 F tensor L 后接 D_B 的实验中，输出为 R B1 E_D E_f1 B2 E2。局部第一块的完整参考可取 B2E2R，因为 L 的完整等距保持 A2。由 E.26，局部得分改善与联合得分改善分别为

\[
\Delta_1=2I(B_2E_2R:E_D\mid B_1),\qquad
\Delta_{12}=2I(R:E_D\mid B_1B_2).
\]

而 Xi_KL-Xi_FL=Delta1-Delta12。对第一项先展开 B2，再展开 R、E2，得到

\[
\boxed{
\Xi_{K,L}-\Xi_{F,L}
=2I(B_2:E_D\mid B_1)
+2I(E_2:E_D\mid B_1B_2R)\ge0.
}
\tag{E.29}
\]

所以对上面的实际 permutation 失败分支，Xi_Ff,L<=Xi_K,L。原始仪器局部与联合价格之差正好为

\[
P_{1,\rm prim}-P_{12,\rm prim}
=\eta[\Xi_{K,L}(\tau)-\Xi_{F_f,L}(\tau)]\ge0.
\tag{E.30}
\]

这里比较的是同一个输入的原始 Xi。不能推出净 G 的单调性，因为 a(F) 与 a(K) 会同时改变，外部重优化缺口仍需保留。它也没有给出 E.29 正项的统一下界；某个方向可对当前相关无效。

E.24–E.30 为失败叶给出实际物理解释和有利的原始相互作用方向。能否由足够多方向的这种实际信息增量得到可累计的净收益限制，仍是需要新共同约束的主问题。

### 10.4 随机酉降解的熵成本：同输入比较即可，无需 Schur 标签

credit29 随后提出的 sharper bound 经独立核查成立。写 q=1/(M²+1)，则 D_B=(1-q)id+q Ad_U。其 Stinespring 新环境 E_D 为二值量子系统，固定对角元为 (1-q,q)，故 S(E_D)<=h2(q)。Bob 随机酉输出熵不会下降，因此

\[
I_c(F_f,\rho)-I_c(K,\rho)
=[S(\widetilde B)-S(B)]+S(E_D\mid E_f)
\le S(E_D)\le h_2(q).
\]

数据处理给左侧非负。任意实际旁观信道也成立，因为 Bob 的随机酉只需写成 U tensor I，熵凹性与固定 E_D 对角元不变。所以

\[
\boxed{0\le t_{F_f\otimes L}(\omega)-t_{K\otimes L}(\omega)
\le e_M:=2h_2(1/(M^2+1)).}
\tag{E.31}
\]

这是实际 Bob 降解及其环境熵的结论，不是用测量记录位数支付事后重新优化的泛化。对任意首次失败叶 F_f Ad_V 和输入 omega_h，根比较输入可直接取 V omega_h V^dagger；同一实际 K 的得分损失至多 e_M。无需 R27 Schur completion，也无额外自旋标签信息成本。

单步返回的 K 输入仪器为 {c(I±epsilon X)/sqrt2, sqrt(eta)I}，其非选择性平均是

\[
\Lambda(\rho)=(1-\alpha)\rho+\alpha X\rho X,
\qquad\alpha=c^2\epsilon^2.
\tag{E.32}
\]

成功与失败的全部返回态都在原完整 singlet 域中；eta=(M²-1)alpha。其实际失败平均比较成本满足

\[
\eta e_M=2\alpha(M^2-1)h_2(1/(M^2+1))
\le2\alpha[\log_2(M^2+1)+\log_2e].
\tag{E.33}
\]

最后一步用 h2(q)<=q log2(1/q)+q log2 e，以及 (M²-1)q<=1。取物理上界 M=r_p^k，可见成本按返回随机化强度 alpha 计为 O(alpha k)，而非先前 eta C_k 的 O(alpha r_p^(2k) C_k)。这是支持依赖的实质改善。

但不能忽略生存概率：固定 M 的首次失败树严格有

\[
\sum_vp_v\alpha_v=\frac{\sum_vp_v\eta_v}{M^2-1}\le\frac1{M^2-1}.
\tag{E.34}
\]

所以大支持方向在首次失败之前不能免费积累 order-one 的平均返回随机化。稀有叶的外部确定性比较选择不同于这个平均，不受此式直接限制。E.31–E.34 仍不是一个 G_n 尾界。

## 11 最终审查判断

本轮没有发现共同证书、R27 支撑比较、首次失败支付、新 spectator completion 或平衡正负滤波的数学错误。发现的关键限制是 E.1 的精确消去、绝对方差缺陷的谱边界以及完整记忆下非标量零空间。

新增可用结构为 E.12：真实固定 k 位点 Hermitian 检验具有状态加权、无最小谱地板、与总块长 n 无关的噪声下界；以及 E.17–E.23：平衡正负精确滤波把失败成本降到二次阶，全部成功符号树仍有常数参考信息预算。二者值得作为下一条 finite entropy/local-credit 比较的输入，但不能代替该比较。E.15 则要求下一轮避免把滤波方向驻点或局部最优性作为全局根比较态选择的判据。

未做小块扫描、数值包络或容量数值优化。所有本文件数学结论由给出的解析推导支持；交叉核查只覆盖本轮列出的命题，不声称审定整个历史研究。
