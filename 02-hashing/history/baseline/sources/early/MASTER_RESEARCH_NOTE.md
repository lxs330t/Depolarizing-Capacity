# 单向 noisy-EPR tight m/n：完整研究接续总纲

截至 2026-10-26，第35轮之后。本文按证明依赖重组整个 Work 的研究，不启动新一轮容量优化。

**当前状态：没有证明最终 tight m/n；没有证明实际 G_n 的有效消失尾界；没有证明 U_deg(K_n)-c_n=o(n)。** 可定位材料中的主要原率认证端点仍是 p=1/5 时
\[
\frac7{187500000000}<R_\to(1/5)<0.09719.
\tag{M0}
\]
后来的大量结果改善了结构理解、合法归约和方法边界，没有再次改善这个原率端点。下面的“已有证明”表示保留了推导和原声明范围内的核查，不表示外部同行评审、证明助手形式化或本次重算了全部历史证书。

## 1. 原任务：先冻结操作模型

物理信道、资源态和参数统一为
\[
\mathcal N_p(\rho)=(1-p)\rho+\frac p3\sum_{a=x,y,z}\sigma_a\rho\sigma_a,
\quad\lambda_p=1-4p/3,
\quad\rho_p=(\mathrm{id}\otimes\mathcal N_p)(\Phi_2).
\tag{M1}
\]
p 是总非恒等 Pauli 概率，白噪声替换概率是 4p/3。Bell 态 Phi_2 归一化。

定义单向操作率
\[
R_\to(p)=\sup\left\{\liminf_{n\to\infty}\frac{m_n}{n}:
\Lambda_n^\to\in\mathrm{LOCC}_{A\to B},\quad
\tfrac12\|\Lambda_n^\to(\rho_p^{\otimes n})-\Phi_2^{\otimes m_n}\|_1\to0\right\}.
\tag{M2}
\]
允许跨全部资源的编码和 Alice 向 Bob 的经典通信；没有免费反向消息、无噪 qubit、环境记录或输入参考。误差约束是整个输出的渐近全局误差，不是每对边缘误差。后选择成功概率必须付费。

Choi 态生成、前向 teleportation 模拟以及前向经典辅助不提高量子容量，给出项目采用的标准操作接口
\[
R_\to(p)=D_\to(\rho_p)=Q(\mathcal N_p)
=\sup_L\frac1L\max_\omega I_c(\mathcal N_p^{\otimes L},\omega).
\tag{M3}
\]
后续 singlet 与 t 目标的容量保持还需要项目自己的编码/长度论证，不能仅靠维数接近或一般 LSD 公式代替。

主要研究区间为固定 0<p<1/4，或预先声明 I 紧含于该区间。p=0 是恒等信道端点；p=1/4 反降级且单向率为零。双向任务另有 recurrence 加 hashing 的正率结果，它不属于本主命题。p=1/5 只作历史数值校准，不能成为一般证明判据。

## 2. 起始研究思想，以及它们的真实帮助

用户最初强调函数—群表示—算子嵌入框架：把自然函数、群作用和物理算子接成同一个精确字典，再研究其真正的信息约束。
\[
\mathsf E T_g=\operatorname{Ad}_{U_g}\mathsf E,
\qquad \mathsf E Q_\lambda=P_\lambda\mathsf E,
\qquad \mathsf E^\dagger\mathsf E=G.
\tag{M4}
\]
GBS 的函数估计工作提供关联阶和表示分解的研究思维；其特定输入/函数的高阶抑制不是任意信道输入的熵不等式。

对本题，Pauli 噪声乘子非常简单：N_p^tensor L(P)=lambda_p^|P| P；环境却是完整带权误差 Gram 矩阵
\[
[\mathcal E(\omega)]_{P,Q}=\sqrt{w_Pw_Q}\operatorname{Tr}(Q^\dagger P\omega),
\quad w_P=(1-p)^{L-|P|}(p/3)^{|P|}.
\tag{M5}
\]
熵需要其对数谱与完整参考相关，个别低阶乘子或纯度不决定目标。

对话中的“9.30论文”按原归档定位为 Ahmed 等的 *A depolarizing choir sings in Gaussian harmony*，arXiv:2609.39747v2；所保留版本标注 October 1, 2026。它在最大自旋对称输入、固定低激发截断下导出 Gaussian 极限，并把 CV 码转回 qubit，研究正容量噪声阈值。本 Work 借其机制发现内码，再直接认证有限物理 qubit 下界。阈值正性和给定 p 的最优物理速率是不同目标。

不能让单个对称块无限增大来保持正率，因为其维数只有 M+1，I_c/M<=log(M+1)/M->0。固定好内块后重复并作外层编码可以给正率。为研究最终 converse，后来转向保留指数逻辑维数的完整 singlet 重数空间。

本包保留原 O-G-f 框架归档、其方法论稿、原始9.30论文及用户提供的 CV-to-DV 材料。框架中其他项目的例子是方法背景，不是本题定理。Deng 等的历史树/碰撞树思想曾用于启发共同账本，但本模型没有自动继承稀薄气体的几何小参数或 recollision 概率界。

## 3. 已有数值端点、解析见证与证据等级

详表和复算路径见 NUMERICAL_RESULTS.md；所有 payload、区间日志与探索文件保留在去重语料中。

| 项目 | 已有结果 | 必须保留的范围 |
|---|---|---|
| 第一轮原率 | 2e-12 < Q(N_1/5) < 0.10698 | 千份真实 qubit 下界；全块长上证书 |
| 第二轮原率 | 7/187500000000 < Q(N_1/5) < 0.09719 | 750-qubit 区间认证及 rank-8 环境上证书 |
| 单次与多次 | C_1(1/5)=0<C_1000(1/5) | 真实相干信息超加性见证 |
| 固定 comb 浮点扫描 | M=400,500,600,750,1500,3000 等 | 未认证点不替代严格端点 |
| K4 的单块零值 | I_c(K4,rho)<=-S(rho)/50，在 p=1/5 | 完整二维 singlet 逻辑信道，不是全部物理输入 |
| K4 的重复块 | t<=-S/140，重复次数1至59；第60次仅有小上界 | 域 A4^tensor k，不能换成完整 A_(4k) |
| K8 的完整优化 | 核、谱及部分分支已分析 | 完整 a8=0 没有闭合 |
| 辅助随机化 | 精确 diamond 与锐渐近，见第10节 | 终端边界结论，不是累计 G 尾 |

早期上界由固定态近似降解定理认证，含不同 Bell 错误扇区之间相干；不能把它缩成每个 Pauli 错误附纯旗标。下界通过真实 Dicke 输入、完整扇区处理和 CPTP 输出旗标截断认证。截断后的相干信息下端可经数据处理传回原信道；上端不是原信道的 converse。

“数值发现”“向外舍入区间接受”“全输入数学定理”“方法族成本下限”“开放猜想”在台账中分别标记。私有 parent 成本下限0.00884506等不是量子容量下界。

## 4. 完整 singlet：真正保留广延逻辑信息的归约

\[
(\mathbb C^2)^{\otimes n}=\bigoplus_jV_j\otimes M_{n,j},
\quad \dim V_j=2j+1,
\quad \dim M_{n,j}=\binom n{n/2-j}-\binom n{n/2-j-1}.
\]
对偶数 n，
\[
A_n=M_{n,0},\quad d_n=\frac1{n/2+1}\binom n{n/2},
\quad\log_2d_n=n-\tfrac32\log_2n+O(1),
\quad K_n=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{M6}
\]
这是整个 singlet，不是一条 singlet 向量，不是两两 singlet 的固定乘积空间，也不是最大自旋空间。实际 Stinespring 精确分解为配对载体与真正互补的重数核；两边载体熵抵消。原始版本第3轮已给出这一结构。

容量保持机制：低熵旋转/随机化，集体 SU(2) twirl，选择低自旋，加入真正受噪 spins 完成 singlet，且新增长度计入分母。后续误差已达到显式次线性；所有量子重数及任意参考保留。

对 n=2m，设
\[
[a+b(z+z^{-1})]^m=\sum_ra_rz^r,\quad
a=(1+\lambda_p^2)/2,\quad b=(1-\lambda_p^2)/4.
\]
实际输出自旋概率严格为
\[
q_j=(2j+1)(a_j-a_{j+1}),\qquad T_j^\dagger T_j=q_jI.
\tag{M7}
\]
它与输入、参考无关。第10轮已有显式尾界与完整参考截断误差，第34轮又将它接入全局反降级约束。概率规律本身不是第34轮新发现。少数自旋标签不等于少量物理位置，不等于小量子重数，不能每支独立重选输入或强迫每支分别反降级。

## 5. 目标泛函、任意谱正规形与 exact-KL

对完整输入纯化定义
\[
\ell_K(\rho)=I(R:E)=S(\rho)-I_c(K,\rho),\quad
T_\mu=S-\mu\ell,\quad t=T_2=2I_c-S.
\tag{M8}
\]
固定有限 mu>=1 时，singlet 最优 T_mu/n 有同一操作容量极限；mu 不得随 n 增长而不付费。

冻结当前符号：
\[
a_n=\max_{\rho\in A_n}t_{K_n}(\rho),\quad
b_n=\max_{\tau\in A_n\otimes A_n}t_{K_n\otimes K_n}(\tau),\quad
c_n=\max_{\rho\in A_n}I_c(K_n,\rho).
\tag{M9}
\]
旧文 b_n 有时表示局部平坦码最优值；本包不沿用这一重名。

第7轮的精确谱分层是
\[
\rho=\sum_kq_kP_k/k,\quad q_k=k(\lambda_k-\lambda_{k+1}),
\quad\chi_A\le\log_2Z_d\le\log_2(1+\ln d),
\quad Z_d=1+\sum_{k=2}^d\frac{(k-1)^{k-1}}{k^k}.
\tag{M10}
\]
因 I_c(rho)-sum q I_c(rho_k)=chi_B-chi_E，和 t 的精确混合公式，可以低成本改用任意全局平坦码。成本是输入 Holevo 信息，不必假设分解标签熵小。这不是高效码搜索或全态模拟定理。

第10轮对 s 维算子系统构造熵受控的正交标量压缩分割，标签熵至多 s^2 h2(s^-2)<=2 log s+log e。对 weight<=2k 的压缩 Pauli 系统，得到纠正 weight<=k 的 exact-KL 代表码，得分成本 O(k log n)，可令 k 以 sqrt(n)/log(n) 增长。这是近最优输入正规形，不是枚举全部码。它只控制低权逻辑隐私，不能宣布已纠正典型 pn 重量误差。

代表码对小物理集合 C 满足 Omega_(R A_C)=pi_R tensor Omega_(A_C)；条件于余下环境后仍可能出现高阶逻辑泄漏。平坦 exact-KL 核和混入全支持噪声的状态必须区分。

## 6. 原 G_n 尾部路线：精确结构与正确符号

为避免和双噪声函数 f(p) 混淆，本总纲把原 f_n 改记 F_n：
\[
G_n=b_n-2a_n\ge0,\qquad F_n=a_{2n}-b_n\ge0.
\tag{M11}
\]
产品 singlet 可嵌入完整 A_(2n)，但两者不是同一个优化域。逐尺度精确有
\[
a_{2n}-2a_n=F_n+G_n.
\]
除以2n后望远镜求和得到
\[
\boxed{R_\to-\frac{a_n}{n}
=\sum_{j\ge0}\frac{F_{2^jn}}{2^{j+1}n}
+\sum_{j\ge0}\frac{G_{2^jn}}{2^{j+1}n}.}
\tag{M12}
\]
融合尾已可显式支付为 O(sqrt(log n/n))；真实 G 尾仍缺有效消失模数。误差次数 Gaussian 规约另有 O(log n/n) 转移预算，近似的是噪声次数/经典标签，未把任意条件量子重数态变成 Gaussian。

对联合输入，完整环境输出记 B1,B2,E1,E2，delta_i=a_n-t_K(tau_i)。正确的净相关修正为
\[
\Xi(\tau)=t_{K\otimes K}(\tau)-t_K(\tau_1)-t_K(\tau_2)
=I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2),
\]
\[
G_n=\max_\tau[\Xi-\delta_1-\delta_2].
\tag{M13}
\]
旧总回顾第9节显示式曾写成其相反数；这里覆盖该错误。恒等信道上的纯最大纠缠两块输入给 Xi=-2 log d，是直接符号检验。

若用泄漏节省，必须用局部完整参考：
\[
\Delta\ell=\ell_K(\tau_1)+\ell_K(\tau_2)-\ell_{K\otimes K}(\tau)
=I(A_1:A_2)+I(E_1:E_2)-I(B_1:B_2),
\quad g_n(\tau)=2\Delta\ell-I(A_1:A_2)-\delta_1-\delta_2.
\tag{M14}
\]
不能把局部参考 RA_other 换成较小全局 R。

早期拟攻的泄漏不等式
\[
I(R:E_1E_2)_\tau\ge\frac{S(\tau)-2a_n-e_n}{2}
\tag{M15}
\]
等价于 b_n<=2a_n+e_n；平坦版本把 S 替为 log rank P。尚缺真实物理机制给出有效可累计 e_n。不能因为希望尾部可和就猜 G_n<=C n^(1-eta)。若另行证明此界，才有
\[
T_G(n)\le\frac{C}{2(1-2^{-\eta})}n^{-\eta}.
\tag{M16}
\]
这是条件推论，不是关于实际 K_n 的已有定理。

第30轮进一步分离
\[
\beta_n=c_n-a_n,\quad\Gamma_n=c_{n,n}-2c_n,\quad
\beta_{n,n}=c_{n,n}-b_n,
\quad G_n=\Gamma_n+2\beta_n-\beta_{n,n}.
\tag{M17}
\]
最后两项差无固定符号。某个可加容量模型也能产生 sqrt(n) 的 G，其来源是得分转换阈值的真实波动；它不证明实际 K_n 有相同尺度。最终率可以绕过逐项 G 渐近，分别控制容量正则化和转换亏损。

## 7. 已经掌握的真实物理量：相干差、响应、检验与信用

### 7.1 泄漏是参考敏感相干差

设 L_QP=V_n^dagger Q^dagger P V_n。完整参考环境核为
\[
{}_E\langle P|\omega_{RE}|Q\rangle_E
=\sqrt{w_Pw_Q}(\sqrt\rho L_{QP}\sqrt\rho)^T.
\]
Pauli 标签退相干 Delta_E 后为 rho_R tensor diag(w)，因此
\[
\boxed{I(R:E)=C_E(\omega_{RE})-C_E(\omega_E),
\quad C_E(\xi)=D(\xi\Vert\Delta_E\xi).}
\tag{M18}
\]
环境总相干不是逻辑泄漏。泄漏可能藏在条件高阶相关，测量错误标签会改变目标本身。

### 7.2 实际噪声响应与近最优窗口

令 s(p)=-ln(lambda_p)，有非负响应密度 J_n(s)=sum_i kappa_i(s)：
\[
\ell_u-\ell_v=\int_{s(v)}^{s(u)}J_n(s)\,ds,\qquad
\int_0^\infty J_n(s)\,ds=2S(\rho).
\tag{M19}
\]
完整环境拆分一边缘恰为 p^sharp=f(p) 的退极化输出，
\[
p^\sharp=\frac{3-2p-2\sqrt{3p(1-p)}}4,\quad
\ell_p=I(R:B_{p^\sharp})+C_p,\quad C_p\ge0.
\tag{M20}
\]
对 t 近最优输入，ell_p=o(n)、S/n->R，所以响应广延面积集中在 [p,p^sharp]；窗口外面积/n->0。误差含未知 nR-a_n，不能循环用它支付待证尾部。c_n 近最优不自动满足这个低泄漏结论。

第16轮实际 Schur 噪声增量是输入无关的自旋 birth-death 概率与完整重数 CPTP 跃迁。自旋历史合并的 CMI 价格至多 log(n/2+1)，可以一次处理完整窗口。第17轮有真实 Petz 反向及其初始 swap 生成元，但不等于有限时间交换半群或最优恢复。

### 7.3 同输入响应已经有正测度约束

固定条件和其余操作、改变一个物理 qubit 的保留率 lambda 时，已有
\[
I(V:Q_\lambda|C)=\lambda^2\int_{-3}^{1}\frac{d\nu(x)}{1-\lambda x},\quad\nu\ge0.
\tag{M21}
\]
对同一联合输入的局部完整参考和联合参考，还有测度分解 nu_L=nu_J+nu_B2+nu_E2。它约束同输入的共同可实现性，但不比较各尺度独立优化器或同步变化的条件系统。

### 7.4 实际检验损失与有限检验带

完整互补可写为
\[
\mathcal E_n(H)=L(I_B\otimes H)L^\dagger,\qquad C=L^\dagger L>0,\quad\operatorname{Tr}_BC=I.
\]
对 H=H_+-H_-，
\[
\operatorname{Tr}H_+-\operatorname{Tr}[\mathcal E_n(H)]_+
\ge\frac{\|(I\otimes\sqrt{H_+})C(I\otimes\sqrt{H_-})\|_1^2}
{\operatorname{Tr}H_++\operatorname{Tr}H_-}.
\tag{M22}
\]
第25轮把 Xi 的 hockey-stick 表示局限到 gamma 属于 [Gamma,Gamma d_n^2] 的有限检验带，转移误差 O(log Gamma+1)。主体来自同一似然铅笔的 Bob/环境检验锥。未证明该主体被外部局部信用支付。

完整互补精确保留 maximal f/RLD，但不保留 Umegaki。真实曲率需要先取 RLD 与 BKM 的差，再估计；分别压成两个大范数会丢掉关键消去。最优 HS 标量缩率和完整精确恢复成功质量已经显示指数小，不能继续靠优化这些标量解决熵目标。

### 7.5 常数长度 reduction 与非负信用

第18轮得到 t 目标删除2 spins 的32/64常数；第19轮加强为
\[
0\le a_n-a_{n-2}\le8,\qquad0\le b_n-b_{n-2}\le16.
\tag{M23}
\]
机制是随机选择物理 pair，singlet 成功概率 (n+2)/(4(n-1))，用几何停止平均控制失败。更细的共同背景 kappa_(n,p) 可写为真实 pair 浴信息；非负信用 F_local,F_joint 满足
\[
G_n-G_{n-2}=2(\mathcal F_L+D_L)-(\mathcal F_J+D_J).
\tag{M24}
\]
共同标量背景已经相消，所以只改善 pair 浴标量熵界不能自动控制 G。尚缺不同优化器产生的信用比较。

## 8. 相容历史、有限支付与局部重优化

对同一实际环境仪器及匹配后验信道/输入，t 的精确价格为
\[
\mathcal P=I(R:H)+2I(R:H|B)\ge0.
\]
对一般 T_mu，价格是 (mu-1)I(R:H)+mu I(R:H|B)；对 I_c 只有 I(R:H|B)。准备系综与环境后选仪器的公式不能混用。

第23轮：若 H 是真实 Pauli 字 P 的经典记录，整个披露树只付一次 I(P:H)；它和外部局部重优化可共同支付。I(P:H)=O(log n) 时成本为显式 O(sqrt(n)(log n)^(3/2))。

第27轮：真正只作用于 k 个物理噪声位置的高效仪器，有 t 的共同价格/外部亏损界，附加成本至多 3k+11 log(k+1)。同一原始实验的相容历史按实际支撑并集付费，不乘深度。少自旋扇区、小输出维数或量子处理不自动满足物理小支撑假设。

另一个不能漏掉的工具来自2026-10-24精读探索：利用实际Pauli右乘表示，把近恒等、保持singlet的输入滤波补成真实环境instrument。成功分支仍是原K_n作用于合法滤波输入，失败分支才调用上述局部分支比较。对特定有界危险率、首次失败即停止的历史，参考—记录信息至多2 bit，支付界可以不依赖历史深度或访问支撑并集。这比一般小支撑工具更细，但有成功保像等专门假设，不能推广成任意历史树定理。完整构造在 evidence/literature/Tight_Rate_Focused_Exploration_20261024.md。

对同一记忆处理 C->C'D，令 L_X=I(X:D|C')，
\[
T_K(A|C)-T_K(A|C')=L_A+2L_E-2L_B,
\quad -L_A\le\Delta T\le3L_A.
\tag{M25}
\]
三个量分别望远镜，不能因此覆盖变化信道、变化长度或不同根优化器的历史。

第28—30轮把同一实际检验、失败去卷积、同方向局部信用及有序响应 CP packing 接起来。已经得到单方向参考敏感响应的有限支付，但还缺多方向/跨剖面/跨优化输入的共同约束。共同预算有限不等于能提取全部净联合收益。

## 9. 不能忘记的反例与停止规则

| 被排除的推理/模板 | 已有障碍的正确范围 |
|---|---|
| 只看低阶响应、纯度或 weight enumerator | 不决定完整参考熵；反例未必近最优 |
| 用边缘得分作全码正交分解 | 实际高秩 exact-KL 族留下广延模板间隙；外部局部重优化可另行支付 |
| 完整误差代数的非平凡中心分解 | 实际压缩误差代数为全矩阵代数 |
| BS/Dmax 量无损替代 Umegaki 泄漏 | 正率近最优输入上也可有广延失真 |
| 驻定性/梯度小推出全局接近最优 | 实际高秩、广延次优驻点/局部极大存在 |
| 任意量子记忆无损提升单块最优性 | 稀有相干记忆/full-Choi 机制反驳普适提升，不反驳原 G 命题 |
| 终端混合推出累计有符号熵流小 | 中间 signed 流和根优化器比较尚缺 |
| 原 K_n 随块长趋于可降级 | 实际 diamond 缺陷有常数正下界 |
| 所有双向有效证书都能趋紧于单向率 | 实际高噪声内部区间已有方法族间隙；不能扩大到全部一般扩展 |
| 一般 CPTP 延拓由 Arveson 自动给出 | CP 延拓不自动满足所需 TP 约束 |
| 小迹范数残差推出小精确正性修复参数 | 第35轮忠实 qubit 反例否定；不等于否定归一化值连续性 |

本包逐项保留反例是否属于实际 K_n、是否近最优、限制的究竟是某一模板还是主命题。不能把“反例多”当作所有路线失败，也不能在下一轮重新提出已经被严格否定的强引理。

## 10. 独立支线：完整 singlet 的锐共轭类随机化

独立文件 evidence/Singlet_Class_Randomization_Sharp_20261023.md 保留全部定义、Choi 核、证明和复算程序。

对物理置换在完整 singlet 上的不可约表示 U_g，定义
\[
\mathcal P_{[g]}(X)=|C(g)|^{-1}\sum_{h\in C(g)}U_hXU_h^\dagger,
\quad T(X)=\operatorname{Tr}(X)I/d_n.
\]
历史结论包括
\[
\mathbb E_{g\sim\mathrm{Unif}(S_n)}\|\mathcal P_{[g]}-T\|_\diamond
=\frac{c_{\rm av}+o(1)}n,\quad c_{\rm av}=0.741489762309813\ldots,
\]
\[
\|\mathcal P_{(n)}-T\|_\diamond
=(\sqrt{8/\pi}+o(1))n^{-3/2},\qquad
\|\mathcal P_{(n-3,3)}-T\|_\diamond\le(6+o(1))n^{-2}.
\tag{M26}
\]
最后一式不是全共轭类最优常数或全局最小误差定理。长循环精确有限式是完整 Choi 重排后块谱的有理数有限和；最大纠缠输入饱和。平均是均匀置换诱导的共轭类分布，不是所有共轭类等概率。

它保留任意量子参考，闭合的是终端量子边界。其精细渐近是独立报告的历史证明声明；本次归档未重新逐行审查完整渐近论证，不把它升级成 G 尾界。

## 11. 容量上证书路线：不必先求 G_n 最优渐近

第31—32轮把完整容量证书接回原操作率。对任意 U_n>=Q(K_n) 和明确合法输入 omega_n，
\[
R_*-\frac{a_{kn}}{kn}
\le\frac{U_n-I_c(K_n,\omega_n)}n
+\mathscr E_{\rm cap}(n)+\frac{15}{\sqrt k}+\frac1{kn},
\]
\[
\mathscr E_{\rm cap}(n)=\frac{32(1+\sqrt2)}{\sqrt n}
+\frac{9[\log_2(n+1)+1]}n.
\tag{M27}
\]
这是完整 I_c 任意旁观信道/记忆下的接口，32常数不能替换成旧 t 目标的8。只要有可计算无界子序列的有效小证书差，就足以闭合操作率，不必先证明全部 n 的统一幂律。

### 11.1 精确可降级扩展的实际可行域

令 Omega_RBE 为实际 pi_n Choi 纯化，J=Omega_RB。取有限 G 及两份 PSD 见证
\[
\chi_{RBG},\Theta_{RGG'},\quad
\chi_{RB}=J,\quad\chi_{RG}=\Theta_{RG}=\tau,\quad
F_{GG'}\Theta F_{GG'}=\Theta.
\tag{M28}
\]
所有 chi 来自实际浴 CPTP 处理 Lambda，Theta 刻画复合残余 Lambda E_n 反降级。Lambda 自身不必反降级；不要求单一四方态或任意多份扩张。合法不可约群对称化后
\[
U_{\rm deg}(K_n)=\inf_{\chi,\Theta}S(R|G)_\tau
=\log d_n-\sup_{\Lambda:\Lambda\mathcal E_n\ \mathrm{anti}}I(R:G).
\tag{M29}
\]
没有一般辅助维数截断，目标仍是凹函数的最小化。

### 11.2 共同价格，但目标优化器严格分离

对同一对称化扩展值 U_J，
\[
U_J-I_c(K_n,\omega)=h_J(\omega)+\mathfrak t_J(\omega),\quad
h_J=I(R:F|B)\ge0,
\]
\[
\mathfrak t_J=D(M_J\omega\Vert M_J\pi_n)
-D(L_J\omega\Vert L_J\pi_n)\ge0.
\tag{M30}
\]
其中
\[
h_J=\ell_K(\omega)-I(R:G)_\omega,\quad
\mathfrak t_J=U_J-S(\omega)+I(R:G)_\omega.
\tag{M31}
\]
低泄漏码上 h 对所有浴分裂都小，仍可能有大 tfrak。必须在同一个输入核算两项，但最小化总价格的输入集合对所有 J 都相同，恰为 I_c 最大化器：
\[
\inf_{J,\omega}[h_J+\mathfrak t_J]=U_{\rm deg}(K_n)-c_n.
\tag{M32}
\]
这不是额外的双线性联合搜索难题；真正困难是两种优化值能否率级相遇。

## 12. 第35轮对整条路线的新增判断

详证完整保留在 evidence/latest_round35；这里说明它怎样改变后续重点。

### 12.1 私有/对称辅助转移与方法族必要条件

对 N 偶数且 N>=256，取 J_N=ceil(sqrt(3N ln(N+1)))、m=N-2J_N。实际私有信息转移为
\[
0\le P^{(1)}(\mathcal N_p^{\otimes N})-P^{(1)}(K_N)
\le D_N=4J_N+6\log_2(m+1)+1+\log_2(m/2+1)
+2\log_2(2J_N+1)+\frac{N}{(N+1)^5}.
\tag{M33}
\]
其证明使用同一系综的停止、确定性 Pauli 尾选择、精确有限 twirl、低 spin 剖面和实际 singlet 完成。私有容量正则化本身仍没有有效模数，但物理块和 singlet 块的比较误差是有效的。

同样保留任意有限对称量子辅助的维数无关控制，得到
\[
P(K_N)/N\to P(\mathcal N_p),\qquad
Q_{ss}(K_N)/N\to Q_{ss}(\mathcal N_p).
\]
每个可降级扩展都上界这两种容量，所以
\[
\boxed{\liminf_N\frac{U_{\rm deg}(K_N)-c_N}{N}
\ge\max\{P(\mathcal N_p),Q_{ss}(\mathcal N_p)\}-Q(\mathcal N_p).}
\tag{M34}
\]
因此精确扩展趋紧，即使仅在无界子序列上，也必须推出 P=Q_ss=Q。**没有证明实际 P>Q 或 Q_ss>Q；不能宣布全部扩展路线已失败。** 原 tight m/n 并不必须先证明这些相等；这是此上界族额外承担的要求。

通常的消失残差 robust 证书也保留这一限制：以物理 Bob 维数计费的连续性界分别上界 Q_ss 和 P，误差为2beta和4beta，而不只是 Q。

### 12.2 Choi 价格必须线性，但净缺口仍未决定

full-Choi 开秩负 I_c 机制，加上真实 A4 的张量嵌入和不可约轨道，给每个可行扩展
\[
h_J(\pi_n)\ge\lfloor n/4\rfloor\delta_4(p),\quad
\delta_4=2^{-[(\log_2(16/q^4)+1)/q^4+2]},\quad q=4p/3.
\tag{M35}
\]
还可用单物理 qubit 私有优势和(M33)得到更强渐近常数。必须从中减去真实优化优势 alpha_n=c_n-I_c(K_n,pi_n)。该优势可能线性，故这不是 Udeg-c 的广延下界证明。

### 12.3 精确集体构造与 canonical 半混合的停止规则

若找到同一个实际共同通道 L0=D K_n=Lambda0 E_n，把完整浴和 L0 放入正交输出标签，交换并平均便给精确反降级残余
\[
\tfrac12(\mathcal E_n\oplus L_0),\quad
U_{\rm full}=\tfrac12[I_c(K_n,\pi_n)+S(R|G_0)].
\tag{M36}
\]
对任意浴处理 T=Lambda E_n，以同一个 L0 作的半混合都是上述信道的后处理，所以条件熵价格不更低。

canonical 压缩的价格为 U_can=S_ref(J)-log d，其超过 I_c(pi) 的部分是非负 Markov gap。因此在这个半混合机制内，继续计算 canonical 谱不会改善完整浴构造。物理 clone 的 L0 又恢复旧领先阶 [H4(f(p))-H4(p)]/2。更好的共同通道或不同构造仍可能有效；仅更换第一支浴压缩或对同一共同通道重命名比例没有用。

### 12.4 精确修复的真实对象与普适反例

小 Choi 迹残差不保证小正性修复参数。忠实 qubit 例子给
eta>=delta/sqrt(2epsilon-epsilon^2)-1，取epsilon=delta^4即发散。它否定普适引理，不否定归一化值连续性或实际特定缺陷的修复。

正面接口：Q_J(H)=d Tr_B[sqrt(J)(H tensor I)sqrt(J)] 是可逆自伴 CP/TP/unital 映射。对对称目标tau'，令rho'=(Q_J^-1 tensor id)(tau')；其加权提升同时满足实际RB和目标RG边缘。正性价格等价于
\[
\eta_{\rm can}^{\rm opt}=min_{W\ge0}\{\operatorname{Tr}W:
\rho'+\pi_R\otimes W\ge0\}.
\tag{M37}
\]
困难是实际反卷积负性的块长规模；本轮没有控制它。

### 12.5 同一真实 Pauli 记录的旗标信息账本

对 commuting 陪集分支及非正交纯旗标的实际构造，有
\[
S(R|G)=n[1-H_4(p)]+I(P:F)+O(\log n).
\tag{M38}
\]
所以趋紧需要 I(P:F)=alpha_n+o(n)，同时保留残余的全局反降级性。真实陪集质量界给I(P:X)>=-n log(1-2p/3)，相干预算I(P:X)-I(P:F)<=H(X|F)。子指数 factor-width 的旗标族在高噪声内部区间仍有方法族间隙；不能扩大成所有全局浴处理的 no-go。

## 13. 现在最有价值的研究感觉

我们已经有精确物理量、同输入正性、合法操作的预算及可用终端工具；缺少的不是再写一个更完整字典，而是**把真实联合优势强制变成同一次合法操作可提取、可补偿的量**，或者构造真正接近下值的全局 Q 上证书。

两条路线应保持区别：

1. 原 G 路线：比较同一加权似然/响应关系产生的泄漏节省、实际检验损失和外部局部信用，保留 signed 负项，得到可以跨尺度累计的净比较。它不要求覆盖所有码的显式分类。
2. 上证书路线：先识别证书是否也上界 P 或 Q_ss；若是，必须正视(M34)的额外任务。若只需解决量子传输，可以研究 Q 专属 converse，避免把本不必要的更强容量相等偷偷作为目标。

没有一条已经证明但被遗忘的现成引理能立即补上最终缺口。下一轮成功的可审查标准应是新的一般物理比较、一个实际有效小净证书差，或一个精确限定的方法族障碍。新增正规形、终端混合或数值包络不单独计为原率推进。

## 14. 本包的使用与可信边界

先读 START_HERE.md、CORRECTIONS.md、CURRENT_STATE.md，再按 PROOF_LEDGER.md 定位原证明。evidence/reports 是按轮整理的主要报告；evidence/latest_round35 是完整最新证明链；corpus 保留所有可读源文件、代码、证书、日志、图和原始资料的去重字节。

一份第3轮旧ZIP本身损坏：已按本地条目头与CRC恢复93个条目，包含主要研究证明；损坏点是所附嵌套第2轮基线。独立有效第2轮和第4轮/总回顾的第3轮副本都在本包。原损坏字节也保留；无法证明缺失尾部从未有其他条目，因此不声称无条件逐字覆盖全部历史聊天。第24轮独立报告未定位，明确保留空缺。

此次没有逐行重证近两千份文件或重新运行所有历史长任务。源材料、原核查、后续修正与当前开放状态分层保留，使新 Work 能在没有旧聊天记忆的情况下继续检验和研究。
