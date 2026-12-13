# E：第33轮独立审查、显式降级障碍与证书范围

日期：2026-10-25。以下均以 log₂ 计信息量。审查针对实际完整 singlet 信道，不声称外部同行审查或文献优先权；没有数值扫描。

## E1. 对象和已核验的精确公式

固定 0<p<1/4，偶数 n，A_n=Inv_SU(2)((C²)^⊗n)，d_n=dim A_n，b_n=2^n。K_n=N_p^⊗n Ad_Vn，E_n 为实际补信道。令 c_n=max Ic(K_n,rho)、q_n=Q(K_n)。所有联合态都保留完整纯化参考。

对任意 m 和 rho∈S(A_n^⊗m)，令 rho_i 为边缘、kappa_i=c_n−Ic(K_n,rho_i)≥0，总相关 TC(X^m)=sum_i S(X_i)−S(X^m)。逐项熵展开给

\[
I_c(K_n^{\otimes m},\rho)-mc_n
=\operatorname{TC}(E^m)-\operatorname{TC}(B^m)-\sum_i\kappa_i.
\tag{E1}
\]

在同一实际 Stinespring 输出上令 M_i=B_<i E_>i，混合输出的相邻熵差是

\[
S(B_{\le i}E_{>i})-S(B_{<i}E_{\ge i})
=S(B_i|M_i)-S(E_i|M_i).
\tag{E2}
\]

求和望远镜，得

\[
I_c(K_n^{\otimes m},\rho)-mc_n
=\sum_i[I(E_i:M_i)-I(B_i:M_i)-\kappa_i].
\tag{E3}
\]

这里 M_i 是真实部分输出，不是未定的自由参考。E1/E3 并不是新增小上界。

若 Ktilde:A_n→BF 满足 Tr_F Ktilde=K_n，则对输入纯化 psi_RA

\[
I_c(\widetilde K,\rho)-I_c(K_n,\rho)
=-S(R|BF)+S(R|B)=I(R:F|B).
\tag{E4}
\]

若进一步证明 Q(Ktilde)=max Ic(Ktilde)，取 U_n=该最大值，才有

\[
U_n-c_n=\max_\rho[I(R:F|B)-\kappa_n(\rho)].
\tag{E5}
\]

没有可加性证明的 max Ic(Ktilde) 不是全容量上证书。任意合法 U_n≥q_n 则精确分解

\[
\frac{U_n-c_n}{n}=\frac{U_n-q_n}{n}+\frac{q_n-c_n}{n}.
\tag{E6}
\]

两项各非负。由 inherited R−c_n/n=T_f^c+T_Gamma、0≤T_f^c≤EF，以及 0≤R−q_n/n≤EF，确有

\[
\left|\frac{q_n-c_n}{n}-T_\Gamma(n)\right|\le E_F(n).
\tag{E7}
\]

因此新证书路线没有消除真实正则化收益；它允许通过一个全使用次数定理覆盖该收益。

## E2. 显式、固定块长继承的近似降级障碍

使用未归一化 Choi C_K，Tr_B C_K=I_A。若 C_K>0，设 b=dim B、d=dim A>1、pi=I_A/d。满列秩 Gram 形式 E(rho)=L(I_B⊗rho)L† 给

\[
\operatorname{rank}E(\psi)=b\quad(\psi\text{ 纯}),\qquad
\operatorname{rank}E(\pi)=bd.
\tag{E8}
\]

所有环境运算限制在固定 H_E^0=supp E(pi)，维数 bd。对固定纯态 psi，令 Q 是该固定支持内 E(psi) 的核投影，q=Tr Q E(pi)>0。选 t>0 满足 K(psi)≥t K(pi)。对任意 CPTP D，记 epsilon=||E−D K||diamond。因为二者都保持迹，任意投影效果的输出差至多 epsilon/2，故

\[
\frac\epsilon2\ge\operatorname{Tr}Q D K(\psi)
\ge t\operatorname{Tr}Q D K(\pi)
\ge t\left(q-\frac\epsilon2\right).
\tag{E9}
\]

由此得到一般显式证书

\[
\boxed{\epsilon_{\rm deg}(K):=\inf_D\|E-DK\|_\diamond
\ge\frac{2tq}{1+t}>0.}
\tag{E10}
\]

只要有一个纯输入的 Bob 输出忠实，这一 t 就存在。非最小实际浴的额外零支持不影响证明。E10 比紧性给的非构造正距离更强；不声称常数最优。

对实际 K_l（l≥4 偶数），令 mu=(2p/3)^l。保留独立噪声 all-replacer 项给

\[
K_l(\rho)\succeq\mu I_B,\qquad C_{K_l}\succeq\mu I_{B\otimes A}.
\tag{E11}
\]

物理 N_p^⊗l 是 unital，V pi V†=P_singlet/d≤I/d，所以 K_l(pi)≤I_B/d。可取 t=d mu。E(pi) 的固定支持内最小本征值≥mu/d，Q 秩=b(d−1)，因此

\[
q\ge\frac{b(d-1)\mu}{d},\qquad
\epsilon_{\rm deg}(K_l)\ge\frac{2b(d-1)\mu^2}{1+d\mu}.
\tag{E12}
\]

特别 l=4 时 b=16,d=2，故

\[
\boxed{\epsilon_{\rm deg}(K_4)
\ge\frac{32(2p/3)^8}{1+2(2p/3)^4}>0.}
\tag{E13}
\]

对任意 n≥l 偶数，取合法等距 J:A_l→A_n，将其余 n−l 个物理 spins 置于固定纯 singlet 对。实际独立 Stinespring 精确分解

\[
K_n J(\rho)=K_l(\rho)\otimes\beta_{\rm anc},\quad
E_n J(\rho)=E_l(\rho)\otimes\eta_{\rm anc}.
\tag{E14}
\]

若 D_n 近似降级 K_n，构造 D_l=Tr_Eanc∘D_n∘(id_B_l⊗prepare beta_anc)。diamond 范数经 CPTP 前后处理收缩，得

\[
\boxed{\epsilon_{\rm deg}(K_n)\ge\epsilon_{\rm deg}(K_l)
\ge\epsilon_{\rm deg}(K_4)>0.}
\tag{E15}
\]

这排除的是完整信道、全输入 diamond 降级误差随 n 趋零的机制；它不排除带局部得分价格、限制输入族或精细熵误差的容量证书。E13 是精确固定子块对全块长的障碍，不是低阶数值外推。p→0 时常数趋零，与无噪声边界一致。

## E3. 完整 Pauli 旗标的严格广延间隙

实际 Pauli Kraus 为 sqrt(w_P) P V。若 Bob 获得完整经典 P 标签，控制 P† 将旗标扩展输出变为 V rho V†⊗w。因此该扩展可逆，

\[
Q(\widetilde K_n^{\rm full})=\log_2d_n.
\tag{E16}
\]

完整 S_n 在 A_n 上不可约，K_n 与 E_n 协变，固定参考身份给

\[
I_c(K_n,\rho)-I_c(K_n,\pi_n)
=D(E_n\rho\|E_n\pi_n)-D(K_n\rho\|K_n\pi_n)
\le\log_2d_n-S(\rho).
\tag{E17}
\]

另一边 Ic≤S(rho)，合并两直线交点得

\[
c_n\le\frac{\log_2d_n+I_c(K_n,\pi_n)}2.
\tag{E18}
\]

Pauli 浴对角为 w_p^⊗n，物理 Bob 参考为 I/2^n。相对熵展开与 DPI 给 inherited

\[
|I_c(K_n,\pi_n)-n[1-h_4(p)]|\le n-\log_2d_n=O(\log n).
\tag{E19}
\]

因为 log d_n/n→1，对所有固定 p>0，

\[
\boxed{\liminf_n\frac{Q(\widetilde K_n^{\rm full})-c_n}{n}
\ge\frac{h_4(p)}2>0.}
\tag{E20}
\]

这只排除完整 Pauli 标签扩展。粗粒化旗标若仍是合法扩展，未必保持降级性；优化其他 Kraus 分解可能显著改善 E16，但仍需独立量化方法松弛。

## E4. 新文献与压缩 Choi 的关键范围检验

Kun Fang, *Entanglement cost of quantum depolarization*, arXiv:2610.00187v1，读取原文 §2、§3.1、§3.2 的定义与 supporting-line 推导。

其 Theorem1 给任意双 qubit 态 EC(rho)≥W(F(rho))，W(c)=h2((1+sqrt(1−c²))/2)，F=2 max_ME Tr rho Phi−1；Theorem7 对 Bell-diagonal 态取等。关键 Lemma3 对任意跨 n 对的纯 psi 证明

\[
S(\psi_{B^n})\ge\sum_i\{W(c)-cW'(c)+W'(c)[2\operatorname{Tr}(\psi_{A_iB_i}\Phi_0)-1]\}.
\tag{E21}
\]

该文调用 Dong 等 arXiv:2606.17729 Theorem3.14 的 PODS log-Sobolev 精确张量化；不将该外部定理算作本轮成果。E21 通过任意纯分解平均后才得到 EC 下界，故并非逐对纠缠忽略跨对相关。

但是，令 |Omega_n>=(conj(V_n)⊗V_n)|Phi_dn>，在两个物理 n-spin 阵列上实现 singlet Choi 输入。因为两个阵列分别处于总 spin0，独立 global SU2 旋转在 |Omega_n> 上都作用为恒等。任取 reference spin i 与 input spin j，其边缘因 SU2×SU2 不变而为 I_4/4。实际 SU2 协变且 unital 噪声不改变这一乘积边缘，故

\[
(\Omega_{K_n})_{R_iB_j}=I_4/4\qquad\forall i,j.
\tag{E22}
\]

所以将 E21 直接施于物理 pair 得不到正下界；其 normalized overlap为 −1/2。这不表示大 Choi 无纠缠，而是逻辑纠缠完全非局部。不能从 full input 相对物理 pi 的 O(log n) 维数亏损，或 rare singlet filtering 的多项式成功率，免费推出 EC/E_F 每物理位点不变。

## E5. A 路实际记忆 universality 的独立核查

A 提出的证明架构已核查：actual rank-opening 使 E_n 有正相干信息，从而 Q(E_n)>0。对任何固定有限 M，可用 E_n^⊗r 的 isometric code J_M 和 CPTP decoder D 达到任意 diamond 恢复误差 delta。取 decoder dilation W_D:E^r→M F，KSW 连续性给 composite isometry

\[
\|(W_D\otimes I_{B^r})V_n^{\otimes r}J_M-I_M\otimes|\zeta\rangle_{F B^r}\|_\infty\le\sqrt\delta
\tag{E23}
\]

（可扩充固定环境，不改变原信道）。输入任意 xi_AM 后，trace B^r，raw E^r 在 W_D 等距下接近 xi_AM⊗zeta_F，半 trace distance t≤sqrt(delta)。条件熵只依赖被条件系统的局部维数，故实际 hybrid 单步 Theta 与任意 xi 的 Theta 差至多

\[
2t(\log_2 b+\log_2 e)+2(1+t)h_2(t/(1+t)).
\tag{E24}
\]

这里 e 可取固定 n 的实际浴维数4^n。不能只取 decoder 输出 M 后宣称原条件量近似；E23 同时保留了 junk F，因此修复了该潜在错误。编码/解码用于证明可实现态集合，不是授予原任务额外通信。

记 Theta=S(B|M)−S(E|M)。若目标 xi_AM 为 pure，则 Theta=−Ic(K_n,xi_A)。必须注意实际 priced increment 是 Theta−c_n，而不是 Theta−kappa；Theta 已包含局部 Ic。E 初次口头核验在此混用了两种 quantity，A 及时指出，现更正为

\[
I(E:M)-I(B:M)-\kappa_n(\rho)=\Theta-c_n
=-I_c(K_n,\rho)-c_n\quad(\xi_{AM}\text{ pure}).
\tag{E25}
\]

因此 A 的高噪声实际反例成立。为避免误用“Q 凸性”，相应简单全容量上界应如此证明：Np=(1−4p)id+4p N_(1/4)，后者 anti-degradable。可直接验证其 symmetric broadcast extension 为 C(rho)=(2/3)P_sym(rho⊗I_2)P_sym，P_sym=(I+SWAP)/2；C 保持迹，两边缘均为 (2/3)rho+I/6=N_(1/4)(rho)。Stinespring 浴包含另一个相同 clone，故由浴 trace-out 可模拟 Bob，证明 anti-degradability。

给 Bob 和环境同一个分支旗标后，任意 m 次旗标剖面对应 r 个 identity 与 m−r 个 antidegradable 通道。identity 强可加，因为 S(BC)−S(E)≤log dim C+Ic(K,rho_A)；antidegradable 张量积 c=0。逐剖面 coherent info≤r，故

\[
Q(N_p)\le1-4p,\qquad c_n\le n(1-4p).
\tag{E26}
\]

取 rho=pi_n，结合 E19 得实际可实现的单步 priced increment 下界

\[
\sup_{\text{actual hybrid memories}}(\Theta-c_n)
\ge n[h_4(p)+4p-2]-O(\log n).
\tag{E27}
\]

由于 h4(1/4)+1>2，条件 h4(p)+4p>2 在 (0,1/4) 内有非空区间。这严格排除该区间全输入、全实际记忆的逐步 o(n) 上界。编码总输入可取 pure，整条链总 Ic=0，其余步骤抵消第一步的正增量；故 E27 不反驳累计全容量界，也不反驳原 tight 目标。已逐项复核 A 最终 A1–A28，证明通过。A28 在任意 asymptotic 近最优输入序列后附加固定纯 witness，坏增量由独立过去 Bob 边界不变，总率仍趋 q_n；它排除由全局近最优性推导“每一步都好”，不排除密度或累计支付结论。

## E6. 文献与审查范围

- Smith–Smolin, *Additive extensions of a quantum channel*, https://arxiv.org/pdf/0712.2471 ，读取定义与上证书原理。加性扩展原理是文献已知。
- Winter–Yang, *Potential capacities of quantum channels*, https://arxiv.org/pdf/1505.00907 ，读取 Hadamard lift 与 strong additivity 部分。B 路负责 canonical Kraus lift=E_F(Choi) 的具体对称化证明。
- Fang, https://arxiv.org/html/2610.00187v1 ，阅读范围如 E4；原文 exact Bell-diagonal EC 是外部输入，必须与本 singlet 压缩量分离。
- E1–E20 的代数与证明本轮独立重算；E21 是准确复述外部 theorem；E22–E24 为范围核验与 A 架构的独立重算。

最终 tight 率、有效 Gamma/G 尾及趋紧 U_n 族尚未由此闭合。下节给出已完成的逐路审核及关键范围。

## E7. 最终逐路审核与关键范围

### E7a. B 路全部扩展族

已审核 agents/certificates.md B1–B42。canonical lift 是文献已有 Hadamard 扩展；本轮的不可约协变群平均、任意可降级扩展的群平均，以及固定忠实 Choi CP 模拟器条件，均完整核验通过。

对 canonical lift，Kraus family 与 Choi 纯分解一一对应，symmetrized family B_(g,x)=|G|^(−1/2)W_gA_xU_g† 保持实际 K，branch entropy 凹性使 pi 达到扩展最大值，所以最优 canonical certificate=E_F(Omega_K)。对任意可降级扩展，复制群标签到 Bob 和环境，branchwise 撤销 W_g 再应用原降级器，确实保留可降级性；两侧群标签熵相消，故

\[
U_{\rm deg}(K)=I_c(K,\pi)+z_{\rm deg}(K),\qquad
U_{\rm deg}(K)-c=z_{\rm deg}(K)-[c-I_c(K,\pi)].
\tag{E28}
\]

这里 inf 遍历任意有限扩展维数，不声称取得或有效维数界。固定 bath isometry 后，id_R D(omega_RBF)=omega_RG 是精确全信道降级条件：忠实 Choi 的每个 R 矩阵元分别给出每个输入 matrix unit 的等式。它不是完整三体 Markov 恢复条件。

B31–B35 的 antidegradable 零容量可降级扩展也通过：将 U 与 swap U 用复制标签对称叠加产生 self-complementary T；antidegrader Bob 后处理把 T 变回 K。保留后处理的完整 Stinespring 输出，将它转成严格 Tr_F 扩展而不改变容量0。故一般可降级扩展可以保留单向任务，不能由下述双向证书 no-go 排除。

已核查 private-capacity 方向为原环境 FG→扩展环境 G（丢弃 F）；B 原草稿一处 prose 曾反向，现已更正。相应不等式始终正确：

\[
Q(K)\le P(K)\le U_{\rm deg}(K),\qquad
Q(K)\le Q_{\rm ss}(K)\le U_{\rm deg}(K).
\tag{E29}
\]

Qss 的可降级等号及无辅助维数上界来自原始 quant-ph/0607039v3；E 独立打开原文核验引言所述范围。不声称 Udeg=Qss，也不声称实际退极化 P−Q 或 Qss−Q 已有广延分离。

### E7b. C 路价格与恢复

已审核 agents/prices.md C1–C37。协变固定参考下定义 b=D_BF−D_B、e=D_FG−D_G、t=D_BF−D_G，三者确实由相同参考的 DPI 非负；h(rho)=h(pi)−b−e，且 U−Ic(K,rho)=h(rho)+t(rho)。同输入 BKM 分解的正负号及保持完整参考的 discord/KW 字典均核查通过。

状态检验 e_rho(K)=inf_D||(id_R⊗[E−DK])psi_rho||₁ 的定量定理为

\[
e_\rho(K)\le4\sqrt{1-2^{-h(\rho)}},\qquad
h(\rho)\ge-\log_2[1-e_\rho(K)^2/16].
\tag{E30}
\]

证明的全参考链已独立重算：Fawzi–Renner 给 recovery R:B→BF；Uhlmann 的等距从扩展环境 G 进入原环境 E 加 recovery junk H，扩充 idle ancilla解决维数；trace H 得 CPTP S:G→E，第一次误差≤2P；再用可降级器并替换扩展输出为 R K 给第二次≤2P。因此没有全信道恢复或无参考边缘替代的错误。

支持 S 上忠实 rho 的 Choi 滤波给 ||Lambda||diamond≤||J_Lambda||₁≤lambda_min(rho|S)^(−1)||(id⊗Lambda)psi_rho||₁，故

\[
h(\rho)\ge\frac{\lambda_{\min}(\rho|S)^2\epsilon_{\rm deg}(K|S)^2}{16\ln2}.
\tag{E31}
\]

这还证明：固定实际 n 若 c_n>0，选一个原 Ic 精确最大化混态 rho_*，则对全部任意维数可降级扩展取 inf，仍有 Udeg(K_n)>c_n。这个有限严格间隙不能变成归一化广延障碍；lambda_* 与随 n 的规模未知。C 已更正先前仅定性零价格引理后的一句过强 caveat，并加入此加强。

E30 本身的 lower bound 只有 O(1) 尺度，因为 e_rho≤2；不得声称它给有效 Gamma 尾或单向率。

### E7c. D/root 的双向证书整类障碍

已审核 agents/composition.md D33.1–30、root/irreversibility.md R1–R22。固定量子 squashing 的 f_W=Ic+P_W，P_W=[I(R:F|C)+I(R:C|B)]/2，及全部 m 的精确 ledger 与 TC 丢弃差非负，均正确。群双标签把 inf_W maxrho f_W 归到 E_sq(Omega_n)；maxinf equality 另由 elementary sandwich证明，未非法交换 minimax。

独立核查实际 K4 的全部常数：T0=4,T2=8,T4=20，

\[
s=\frac{1+2\lambda^2+5\lambda^4}{8},\quad
sF=(1-p)^4+2(1-p)^2(p/3)^2+5(p/3)^4.
\tag{E32}
\]

在 p=1/4 精确 s=233/648>1/3、F=841/932、error91/932<1/10。整数不等式 h2(1/10)<1/2、log₂3<8/5 给每成功份 hashing rate>17/50，所以两向辅助 Q2(K4)>17/150。成功集合反馈与大数律明确支付，不能当原单向下界。

对所有 even n≥4，合法产品 singlet padding 和 Bob 追加噪声给

\[
Q_2(K_n)>\frac{17}{150}\lfloor n/4\rfloor,
\quad
U_n\ge Q_2(K_n)\Longrightarrow
\liminf\frac{U_n-c_n}{n}\ge4p-\frac{583}{600}.
\tag{E33}
\]

故 p∈(583/2400,1/4) 有严格方法间隙；p≥199/800 时≥7/300>1/50。D 先前将 strict > 写到 n=2 的边界疏漏已更正：n2输入一维，Q2=0；主渐近定理不受影响。

精确 S_n teleport simulation 也已独立逐项核查：Bell orbit POVM M_g=d²/|G||Phi_(Ug)><Phi_(Ug)|，Schur 1-design 给sum M=I；root取Phi_(Ug)=(Ug⊗I)Phi，投影后输入为Ug†rhoUg，Bob施加Wg精确纠正；D使用逆元素的等价约定。完全保留外部参考。由任意自适应双向协议的 resource stretching得Q2(K_n)=D↔(Omega_n)。因此 E_F、其全部张量幂正则化 E_C、E_sq、已证明上界完整双向/PPT容量的Rains证书，都属于E33；任意SDP或一般Udeg不自动属于。

这是方法族的解析排除，不是 tight 单向猜想的反例，也没有新增原操作率的数值下界。root 的有限标准库有理数/Pauli符号核验仅检验上述代数，未作容量优化或外推。

## E8. 完成状态

本轮 E 审查已覆盖 A、B、C、D 与 root 关键书面定理。发现的记号混淆（E自身Theta价格）、一处 complement方向 prose、n2严格号边界均已修正，未余留阻断错误。所有检查仍属于内部数学核验，不能替代外部审稿。

**最终缺口保持明确：没有构造使 (U_n−c_n)/n 有效趋零的真正单向上证书；没有证明有效 Gamma/G 尾；没有求出原 tight m/n。** 本轮实质产物是实际模型中的单步方法障碍与整类双向证书障碍，以及保留单向性质的可降级浴补全的精确同Choi价格结构。
