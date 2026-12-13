# 主控整合：从响应窗口到真实重数量子过程

## M1. 原始目标和本轮状态

令 p 为总非恒等 Pauli 概率，p 位于任意声明的紧区间 I 内，I 严格包含于(0,1/4)。偶数 n，完整 singlet 空间 A_n=M_(n,0)，实际信道 K_(n,p)=N_p^tensor n Ad_Vn。始终使用完整输入纯化 R 与真实完整互补 E。定义
\[
t_{n,p}(\tau)=2I_c(\tau,K_{n,p})-S(\tau)=S(\tau)-2I(R:E),
\quad a_n=\max_\tau t_{n,p},
\]
\[
b_n=\max_{\tau\in\mathcal S(A_n\otimes A_n)}t_{K_{n,p}^{\otimes2}}(\tau),
\quad\mathcal G_n=b_n-2a_n.
\tag{M1}
\]
最终 tight sup(m/n) 仍 OPEN。继承的操作归约 R(p)=Q(N_p)=lim a_n/n 不是本轮新证明；未知误差 nQ-a_n=o(n) 没有被当成有效尾。所有新有限恒等式先在合法实际状态上证明，再说明其极限用途。

## M2. 三种二维正信息响应

对固定输入 tau_12 和完整纯化 R，让两块分别经历真实噪声时间 s,t。定义 M=I(B1:B2)、M_R=I(B1:B2|R)、H=I(E1:E2)，c=I(A1:A2)。A 的全量词证明给出三个正有限测度，三者总质量均为 c：
\[
M(s,t)=\mu_B((s,\infty)\times(t,\infty)),\quad
M_R(s,t)=\mu_{B|R}((s,\infty)\times(t,\infty)),
\]
\[
H(s,t)=\mu_E((0,s]\times(0,t]).
\tag{M2}
\]
正矩形质量恰是新噪声 bath 的 CMI：Delta1Delta2 I(X1:X2|C)=I(F1:F2|CB1B2)。完整参考 F(s,t)=I(R:B1B2) 的混合响应则为 mu_(B|R)-mu_B。它不是正测度；D 的实际 A4 tensor A4 例子严格证实两种符号都出现。

设 q=f(p)，s_p=s(p)，s_q=s(q)，C_(u,v)=I(R:discarded Bell halves|kept halves)。真实互补折叠给精确限制
\[
[\mu_{B|R}-\mu_B]((s_p,s_q]^2)=C_{p,q}-C_{p,p}\ge-\ell_{p,p}.
\tag{M3}
\]
所以原联合近最优输入在整个折叠方窗上满足渐近非负的有符号面积约束；没有得到逐点正号。

## M3. 真实 K_n 的闭合对象是带量子重数的自旋过程

输出 Schur 分支满足
\[
K_{n,p}(\tau)=\bigoplus_j\gamma_j(p)\frac{I_{H_j}}{2j+1}\otimes\Phi_{j,p}(\tau),
\tag{M4}
\]
gamma_j 与输入、其参考完全无关。但所有 Phi_j 使用同一个输入 tau，不能分别优化。

B 证明了比静态 M4 更强的动态结构：一个实际噪声增量 h 作用在分支 j 时，进入 k 的概率 beta_(k|j)(h) 与逻辑输入无关，且条件重数变换 Lambda^h_(k<-j) 是 CPTP。它们满足精确 quantum-instrument composition；beta 为自主 birth--death semigroup，而不是给归一化 Phi_j(s) 强加 semigroup。

对 j>=1，其速率为
\[
r_+(j)=\frac{(n/2-j)(2j+3)}{2(2j+1)},\quad
r_-(j)=\frac{(n/2+j+1)(2j-1)}{2(2j+1)};
\tag{M5}
\]
r_-(0)=0，r_+(0)=3n/4。全部指数大、非交换重数均保留。

这给“函数--表示--算子”一个直接物理对象：矩阵值函数 X_j(s)=gamma_j(s)Phi_(j,s)(tau)，在 direct-sum 重数代数上按实际 CP transition 演化。其 trace 部分闭合为经典自旋过程，量子信息位于矩阵内容中。

## M4. 任意量子条件系统下，一次完整噪声增量只需对标签历史付对数成本

设 \(Y,C\) 是任意外部量子系统，且 \(\rho_{CYB}\) 是实际 singlet 信道的联合输出，因而具有 B 的 O43 中的完整 direct-sum 形状：carrier 已与 \(CY\)、重数解耦，旧 spin 旗标 \(J\) 与 \(CY\) 精确独立。仅对任意抽象态假设标签独立还不够。对上述实际输出，B 的精确分解为
\[
I(Y:B_s|C)-I(Y:B_{s+h}|C)=\mathcal L_h(Y|C)+\mathcal M_h(Y|C),
\tag{M6}
\]
\[
\mathcal L_h=\sum_{j,k}\gamma_j\beta_{k|j}
[I(Y:M_j|C)-I(Y:M_k|C)_{\Lambda_{k\leftarrow j}}]\ge0,
\]
\[
\mathcal M_h=I(Y:J|CKM_k),\qquad
0\le\mathcal M_h\le H(J|K)\le\log_2(n/2+1).
\tag{M7}
\]
M6/M7 对完整参考和任意大条件记忆一致。辅助旧旗标仅用于计算，丢弃它的真实代价由 M7 明确支付，不作为免费 LOCC 资源。

因此有已证明的有限比较
\[
\boxed{\mathcal L_h\le I(Y:B_s|C)-I(Y:B_{s+h}|C)
\le\mathcal L_h+\log_2(n/2+1).}
\tag{M8}
\]
这是一条真正有用的信息 reduction：把完整物理噪声区间的条件信息差，转为实际重数 transition channels 的平均损失，误差对参考维数无关且仅为 O(log n)。它仍保留完整量子重数，不是低维态模拟。

## M5. 上一轮近最优响应窗口现在可接到明确的量子核上

对一个固定 singlet 输入 \(\tau\)，令 \(q=f(p)\)、\(h=s(q)-s(p)\)，并在 M6 取 \(Y=R\)、\(C\) 为空。上一轮精确恒等式是
\[
I(R:B_p)-I(R:B_q)=2S(\tau)-2\ell_p+C_p.
\]
结合 M8，得到无需极限的
\[
\boxed{
2S-2\ell_p+C_p-\log_2(n/2+1)
\le\mathcal L_{p\to q}(R)
\le2S-2\ell_p+C_p.
}
\tag{M9}
\]
若 \(\tau_n\) 是原问题的 \(o(n)\)-近最优序列，则 \(S/n\to Q\)、\(\ell_p/n\to0\)、\(C_p/n\to0\)，所以
\[
\boxed{\mathcal L_{p\to f(p)}(R)/n\longrightarrow2Q(N_p).}
\tag{M10}
\]
于是上一轮的宏观响应窗口不再只描述一个标量曲线：其主导信息流，精确到零 rate 的 O(log n) 历史成本，发生在已定义的非交换重数 transition kernels 上。这仍是必要结构，不是独立求出了右端 Q。

## M6. 两参数折叠限制也可转入实际重数比较

对 \(\tau_{12}\)，先固定第二块的噪声 \(v\)。在第一块从 \(p\) 增至 \(q\) 时，
\[
F(p,v)-F(q,v)
=I(R:B_1(p)|B_2(v))-I(R:B_1(q)|B_2(v)).
\]
M6 可取 \(Y=R\)、\(C=B_2(v)\)。记其内部损失为 \(L(v)\)、历史项为 \(M(v)\)。则
\[
F(p,p)-F(q,p)-F(p,q)+F(q,q)
=L(p)-L(q)+M(p)-M(q).
\]
两项 \(M(v)\) 均在同一个区间 \([0,\log_2(n/2+1)]\)，故
\[
\boxed{|[L(p)-L(q)]-[C_{p,q}-C_{p,p}]|
\le\log_2(n/2+1).}
\tag{M11}
\]
尤其 \(L(p)-L(q)\ge-\ell_{p,p}-\log_2(n/2+1)\)。这将有符号二维窗口约束连接到明确的实际 CPTP 重数核，而不是未经定义的连续类比。它没有证明 \(L(v)\) 的逐点单调或最优化增益有次线性尾。

## M7. CV 化的正面结果与其边界

D 给出实际全输入统一标签分布：若 W 为 n/2 个独立 ternary 变量之和，Pr(Z=+-1)=(1-e^-2s)/4，则 gamma_j=(2j+1)[Pr(W=j)-Pr(W=j+1)]。主控由离散分部求和与 Lindeberg 替换证明，对满足指定 C4 正则性的平滑标量 phi，
\[
|E\phi(J_n/\sqrt n)-E\phi(\|G_v\|)|\le C_\phi(v)/\sqrt n,
\quad v=(1-e^{-2s})/4,
\tag{M12}
\]
其中 G_v 为三维每坐标方差 v 的 Gaussian，常数全部显式，见 CONTROLLED_SPIN_CV.md V8。平方半径 generator 逼近也给出包括零边界的显式误差。

CV 化目前严格覆盖标签的平滑观测；没有证明重数量子核或条件熵对缩放标签具有统一正则性。M8 则直接保留这些量子核，并以任意量子条件系统成立的熵恒等式处理它们。两条工具互补，不能将标签的 Gaussian 结构误报为全信道 Gaussian 最优性。

## M8. 对最终 tight bound 的准确影响

已闭合的技术接口是 C 的完整 shifted fusion：对偶数 L>=8192，存在显式 m(L)，
\[
a_L\le2a_{m(L)}+\mathcal G_{m(L)}+9\sqrt{L\log_2(L+1)},
\quad L/2\le m(L)\le L/2+3\sqrt{L\log_2(L+1)}<3L/4.
\tag{M13}
\]
因此完整融合域没有被忽略；已知归一化技术尾系数由37降至15。这是技术误差改进，不是容量上界的新纪录。

新建立的信息 reduction M8/M11 将实际多体噪声响应精确地定位到 quantum multiplicity transitions。尚缺的是：利用有限近最优性，证明这些量子条件损失与合法局部重新优化之间的有效比较。C 的噪声平均到逐点定理和缓冲噪声推论表明，只要得到相应实际物理估计，就可以进入显式 fusion 尾；该估计本轮未得到。

因此本轮没有数值缩小最终容量上下界，也没有证明候选 r_I(n,eta) 次线性。它新增的是：真实闭合的量子--经典动力学对象、有限 O(log n) 条件信息约化、与先前窗口相接的实际算子核，以及有显式误差的标签 CV 极限。

## M9. 下一条可检验的核心命题

下一阶段应直接针对 M6 中真实 Lambda_(k<-j)，在全部原近最优输入和完整量子条件系统上，证明一种能支付外部局部重优化的比较。允许一次有限噪声缓冲；误差必须显式且可累计。不能以 I(R:E)=o(n) 推出整体 trace decoupling（D 已给原近最优类内的严格障碍），也不能仅凭 Hadamard/Ic 可加性推 t 可加性（C 已给五 qubit 严格有限反例）。

研究重点因此是实际 noncommuting transition kernel 的条件信息不等式，而不是继续细化标签分布或给一般响应曲线再加抽象参数。
