# 真实噪声下的相关提取与局部重优化

日期：2026-10-24。第二十八轮。研究范围：原始单向 LOCC 任务、完整 singlet 空间、实际独立退极化噪声及完整互补环境。所有对数以 2 为底。

本轮建立了从“输入相关如何被测量破坏”，到“真实环境能否实现该测量”，再到“相同切割下的局部重优化支付”的具体联系；给出其精确和稳健版本、实际加权算子核上的 SDP 与解析证书。与此同时，证明固定物理支撑不足以统一提取所有合法输入的原始曲率，但显式局部比较可以排除一类这样的不可提取输入成为净增益竞争者。

**完整 \(G_n\) 的有效消失尾界仍未证明，最终 tight \(m/n\) 仍未闭合，本轮没有改进原操作率的数值上下界。** 下面区分一般信息恒等式、实际物理实现定理、已知方法的适用障碍，以及仍缺的统一比较关系。多 agent 的交叉复核不是外部同行审稿或形式化证明认证；不声称这些重构具有文献优先权。

## 1 问题与已有操作归约

令
\[
\mathcal N_p=(1-p)\operatorname{id}
+\frac p3\sum_{\alpha=x,y,z}\operatorname{Ad}_{\sigma_\alpha},
\qquad 0<p<\frac14,
\tag{28.1}
\]
\[
\rho_p=(\operatorname{id}\otimes\mathcal N_p)(\Phi_2).
\]

这里 \(p\) 是三个非恒等 Pauli 错误的总概率，\(\Phi_2\) 是一个理想 EPR 对。单向操作率是：Alice 只向 Bob 发送经典消息，双方实施局部量子操作，将 \(N\) 份 \(\rho_p\) 变成 \(m_N\) 份近理想 EPR 对，误差随 \(N\) 消失时的最大渐近 \(m_N/N\)。本轮沿用已固定的操作归约
\[
R_\to(p)=D_\to(\rho_p)=Q(\mathcal N_p)
=\lim_{\substack{n\to\infty\\n\ {\rm even}}}\frac{a_n(p)}n.
\tag{28.2}
\]
其中涉及完整 singlet 的受噪补全与无损率归约，属于前轮证明链；本轮没有重新核验其全部历史构造。

对偶数 \(n\)，定义完整空间与真实信道
\[
A_n=\operatorname{Inv}_{SU(2)}
\bigl((\mathbb C^2)^{\otimes n}\bigr),
\quad d_n=\frac1{n/2+1}\binom n{n/2},
\quad K_n=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n},
\tag{28.3}
\]
其中 \(V_n\) 是完整 singlet 的等距嵌入。所有重数均保留。对信道 \(F\) 的输入 \(\rho\)，其完全纯化为 \(R\)，真实环境为 \(E\)，记
\[
\ell_F(\rho)=I(R:E),\quad
t_F(\rho)=S(\rho)-2\ell_F(\rho)
=2S(B)-2S(E)-S(\rho).
\tag{28.4}
\]
输入改变时，其完整纯化也相应改变，不能保留不完整参考来比较。

定义
\[
a_n=\max_{\rho\in\mathcal S(A_n)}t_{K_n}(\rho),\quad
b_n=\max_{\tau\in\mathcal S(A_n\otimes A_n)}
t_{K_n\otimes K_n}(\tau),
\]
\[
G_n=b_n-2a_n,\qquad f_n=a_{2n}-b_n.
\tag{28.5}
\]
注意 \(A_n\otimes A_n\subsetneq A_{2n}\)。已有恒等式为
\[
R_\to-\frac{a_n}{n}
=T_f(n)+T_G(n),\qquad
T_G(n)=\sum_{j\ge0}\frac{G_{2^jn}}{2^{j+1}n}.
\tag{28.6}
\]
\(T_f\) 有前轮显式消失界。非负望远镜恒等式证明 \(T_G(n)\to0\)，但不给出可计算收敛模数；本轮没有将两者混同。

## 2 直接面对净联合增益

给定任意联合输入 \(\tau_{A_1A_2}\)，设
\[
c=I(A_1:A_2)_\tau,\quad
\delta_i=a_n-t_{K_n}(\tau_i),\quad
\Delta\ell=\ell_{K_n}(\tau_1)+\ell_{K_n}(\tau_2)
-\ell_{K_n\otimes K_n}(\tau).
\]
局部泄漏的完整参考包含另一输入块和全局参考。熵展开给出
\[
\Delta\ell=c+I(E_1:E_2)-I(B_1:B_2),
\]
\[
\boxed{
g_n(\tau):=t_{K_n\otimes K_n}(\tau)-2a_n
=2\Delta\ell-c-\delta_1-\delta_2,\quad
G_n=\max_\tau g_n(\tau).
}
\tag{28.7}
\]
证明：联合输入熵为 \(S(\tau_1)+S(\tau_2)-c\)，两个真实输出的熵也分别以互信息修正。代入 (28.4) 即得上述两式。

记未扣除局部亏损的相互作用为
\[
\Xi=c+2I(E_1:E_2)-2I(B_1:B_2).
\]
实际输出是输入的局部 CPTP 像，因而
\[
0\le I(E_1:E_2)\le c,\quad I(B_1:B_2)\ge0,
\quad \Xi\le3c,\quad
g_n\le3c-\delta_1-\delta_2.
\tag{28.8}
\]
后一粗界的用途是与明确的局部比较态连接，不是用 \(c\) 代替原优化。联合最优输入的两个边缘不必分别接近 \(a_n\)，所以不能预先删掉 \(\delta_i\)。

## 3 输入测量如何产生实际价格曲率

### 3.1 定义输入相关的破坏量

在 \(A_1\) 上给一个高效输入仪器
\(\mathcal M=\{M_j:A_1\to A'_1\}\)，即每个保留结果只有一个 Kraus 算子，
\[
D_j=M_j^\dagger M_j,\qquad \sum_jD_j=I.
\]
结果 \(J\) 保留，量子后验也保留。定义
\[
d_{\mathcal M}(\tau)
=I(A_1:A_2)_\tau
-I(A'_1J:A_2)_{(\mathcal M\otimes\operatorname{id})(\tau)}
\ge0.
\tag{28.9}
\]
非负性来自 DPI。它衡量包含记录在内的整个测量通道破坏了多少相关；不能把丢弃记录后的相关损失放到这里。

对任意输入 \(\rho\)，令 \(p_j=\operatorname{Tr}D_j\rho\)、
\(\rho_j=M_j\rho M_j^\dagger/p_j\)。完全纯化后的每个条件 \(RA'_1\) 态仍纯，所以
\[
\mathcal J_{\mathcal M}(\rho)
:=
S(\rho)-\sum_jp_jS(\rho_j)=I(R:J).
\tag{28.10}
\]
这是已知的高效测量熵减少恒等式。对同一仪器分别用于 \(\tau_1\) 与 \(\tau\)，展开熵得
\[
\begin{aligned}
\mathcal J_{\mathcal M}(\tau_1)
-\mathcal J_{\mathcal M\otimes{\rm id}}(\tau)
&=-S(A_2|A_1)_\tau
+\sum_jp_jS(A_2|A'_1)_{\tau_j}\\
&=d_{\mathcal M}(\tau).
\end{aligned}
\tag{28.11}
\]
等价地，在同一个全局纯化 \(\psi_{RA_1A_2}\) 上，
\[
d_{\mathcal M}=I(A_2R:J)-I(R:J)=I(A_2:J|R).
\tag{28.12}
\]
因此，记录在两个根输入下分布相同，并不意味着该量为零。

### 3.2 指定测量在真实环境中的实现

设实际完整环境有正效应 \(E_j\)，满足
\[
\sum_jE_j\preceq I_E,\qquad
K_n^{c\dagger}(E_j)=sD_j,\quad 0<s\le1.
\tag{28.13}
\]
用 \(\sqrt{E_j}\) 与失败算子
\(\sqrt{I-\sum_jE_j}\) 构造真实高效环境仪器；剩余环境完整保留。失败的输入效应为 \((1-s)I\)，成功总效应为 \(sI\)，故成功标志对任意完整参考都独立。

成功后验与理想输入仪器的后验同谱，失败的规范后验为原输入。由 (28.10)，真实记录 \(H\) 满足
\[
I(R:H)_\rho=s\mathcal J_{\mathcal M}(\rho).
\]
在同一单边切割上定义
\[
B_I=I(A_2R:H)-I(R:H).
\]
于是得到精确联系
\[
\boxed{B_I=s\,d_{\mathcal M}(\tau).}
\tag{28.14}
\]
这里没有在原协议中赋予 Alice 或 Bob 免费环境访问；这是对真实 Stinespring 输出实施的分析仪器。

### 3.3 直接保留条件信息的符号

真实切割的匹配价格为
\[
\mathcal P=I(R:H)+2I(R:H|B),\qquad
\mathcal W=\mathcal P+I(R:H).
\]
局部价使用完整参考 \(A_2R\)，联合价使用 \(R\)。在同一个实际联合输出上，令
\[
B_Q=I(A_2R:H|B_1)-I(R:H|B_1B_2).
\]
把第二块输入通过其真实等距映射换成 \(B_2E_2\)，链式法则给出
\[
\begin{aligned}
B_Q
&=I(B_2E_2R:H|B_1)-I(R:H|B_1B_2)\\
&=I(B_2:H|B_1)+I(E_2:H|B_1B_2R)\ge0.
\end{aligned}
\tag{28.15}
\]
这是两种等距描述的比较，不是同时保留输入 \(A_2\) 的副本及其输出。因此
\[
B_{\mathcal P}=B_I+2B_Q,\qquad
B_{\mathcal W}=2B_I+2B_Q,
\]
\[
\boxed{
B_{\mathcal P}\ge s\,d_{\mathcal M},\qquad
B_{\mathcal W}\ge2s\,d_{\mathcal M}.
}
\tag{28.16}
\]
这一推导也独立解释了前轮产品价格曲率的有利符号。

## 4 与同一实际切割的局部重优化接上

前轮已证明：若真实仪器只作用于固定 \(k\) 个物理噪声位置，令 \(F_h,\eta_h,q_h\) 为其规范分支，
\[
u_h=\max_\eta t_{F_h}(\eta),\quad
\bar\delta_1^{\rm br}
=\sum_hq_h[u_h-t_{F_h}(\eta_h)],
\]
则
\[
\bar\delta_1^{\rm br}+\mathcal W_1(\tau_1)
\le\delta_1+\widehat C_k,\qquad
\widehat C_k\le4k+11\log_2(k+1).
\tag{28.17}
\]
这里分支最优值在其整个合法输入支撑上重新优化。其关键前提是物理支撑，不是记录位数。

单边切割时
\(B_{\mathcal W}=\mathcal W_1(\tau_1)-\mathcal W_{12}(\tau)\)。
与 (28.16) 合并，保留所有符号，得到
\[
\boxed{
2s\,d_{\mathcal M}(\tau)
+\bar\delta_1^{\rm br}
+\mathcal W_{12}(\tau)
\le\delta_1+\widehat C_k.
}
\tag{28.18}
\]
这是一条实际支付关系：提取量、分支重优化亏损和联合价格来自同一实验，局部比较输入可外部重选。它没有假设边缘近最优。

该式没有自动控制 \(g_n\)：\(d_{\mathcal M}\) 是输入相关破坏量，尚未证明它覆盖了全部带权泄漏节省中的、扣除局部信用后仍有正收益的部分。

## 5 实现成本可由真实加权核认证

### 5.1 精确 SDP 及对偶

沿用第二十五轮建立的实际 Gram 坐标，
\[
K_n^c(H)=C_n^{1/2}(I_B\otimes H)C_n^{1/2},
\quad C_n\succ0,\quad \operatorname{Tr}_BC_n=I_A.
\tag{28.19}
\]
固定等距坐标不改变信息量。若使用带输入转置的另一 Choi 约定，所有输入算子须一致转置。

给定目标 POVM \(D=\{D_j\}\)，令 \(s_D(K_n)\) 为 (28.13) 的最大成功概率。换元 \(X_j=C_n^{1/2}E_jC_n^{1/2}\)，得到精确等价
\[
\boxed{
s_D(K_n)=\max\left\{
s:\ X_j\succeq0,\quad
\sum_jX_j\preceq C_n,\quad
\operatorname{Tr}_BX_j=sD_j,\quad s\ge0
\right\}.
}
\tag{28.20}
\]
反向由 \(E_j=C_n^{-1/2}X_jC_n^{-1/2}\) 构造真实仪器。约束相加给 \(s\le1\)，可行集紧，最优值达到；取足够小的 \(g>0\)，
\(X_j=gI_B\otimes D_j\) 给出正可行值。

对偶为
\[
\boxed{
s_D(K_n)=\inf\left\{
\operatorname{Tr}C_nY:\quad
Y\succeq0,\quad
Y\succeq I_B\otimes Z_j,\quad
\sum_j\operatorname{Tr}Z_jD_j\ge1
\right\},
}
\tag{28.21}
\]
其中 \(Z_j\) 为 Hermitian。拉格朗日函数是
\[
\operatorname{Tr}C_nY
+\sum_j\operatorname{Tr}X_j(I_B\otimes Z_j-Y)
+s\left(1-\sum_j\operatorname{Tr}Z_jD_j\right).
\]
对 \(X_j,s\ge0\) 取上确界正好给上述约束。取 \(Z_j=zI_A\)、\(z>1/d_A\)，再取 \(Y=(z+\varepsilon)I\)，得严格对偶可行；有限维 SDP 对偶给出强对偶。

若 \(D_j=d_j|v_j\rangle\langle v_j|\)，正性和秩一部分迹迫使
\[
X_j=G_j\otimes|v_j\rangle\langle v_j|,
\quad G_j\succeq0,\quad\operatorname{Tr}G_j=sd_j.
\tag{28.22}
\]
因为 \(B\otimes v_j^\perp\) 上期望为零，正算子必须消灭该整个子空间。与完整量子输入恢复不同，不要求各 \(j\) 使用同一个 \(G_j\)。

物理支撑限制须另外加入：
\[
E_j=E_{j,C}\otimes I_{E_{\bar C}},\quad |C|=k.
\tag{28.23}
\]
通过实际局部 Stinespring 拉回，这仍给有限 SDP。全局解的存在不能代替这个支撑条件。

### 5.2 锐测量的 Bob 侧含义

若 \(D_j\) 为正交投影，\(\Delta_D(X)=\sum_jD_jXD_j\)，则 (28.20) 等价于寻找最大 \(s\)，使
\[
K_n=sF_D+(1-s)F_f,\qquad F_D=F_D\circ\Delta_D,
\tag{28.24}
\]
其中两项均为信道。证明：成功子信道的效应为 \(sD_j\)，其所有 Kraus 算子右侧支撑在 \(D_j\) 上；相加后的成功信道必消灭跨扇区相干。反向把 \(F_D\) 按投影扇区分解，再用 CP 子信道的实际环境实现即可。

因此，对于 \(\Delta_D(X)=0\)，
\[
K_n(X)=(1-s)F_f(X),\qquad
s_D(K_n)\le1-\sup_X\frac{\|K_n(X)\|_1}{\|X\|_1}.
\tag{28.25}
\]
可先对 Hermitian \(X\) 取上确界，迹范数收缩直接成立。这个上界说明：若 Bob 几乎完整传输被该测量消灭的相干，则环境不能以常数成功率实现该测量。其逆命题尚未证明：Bob 相干很弱，不自动给出低成本实现。

### 5.3 归一化 Gram 块的解析证书

对锐测量，置 \(P_j=I_B\otimes D_j\)、
\[
C_D=\sum_jP_jC_nP_j,\quad
s_{\rm pin}=\lambda_{\min}(C_D^{-1/2}C_nC_D^{-1/2}).
\]
因为 \(C_D\succ0\)、\(\operatorname{Tr}C_D=\operatorname{Tr}C_n\)，有 \(0<s_{\rm pin}\le1\)。取
\(X_j=s_{\rm pin}P_jC_nP_j\) 即满足 (28.20)，故
\[
\boxed{s_D(K_n)\ge s_{\rm pin}.}
\tag{28.26}
\]
它对应指定成功信道 \(K_n\circ\Delta_D\)，不一定给出整个任务的最优成功率。

二值测量下，写
\[
C_n=\begin{pmatrix}A&X\\X^\dagger&B\end{pmatrix},
\qquad
C_D^{-1/2}C_nC_D^{-1/2}
=\begin{pmatrix}I&T\\T^\dagger&I\end{pmatrix},
\quad T=A^{-1/2}XB^{-1/2}.
\]
后一个矩阵的谱为 \(1\pm\) \(T\) 的奇异值及可能的附加 \(1\)，故
\[
\boxed{s_{\rm pin}=1-\|A^{-1/2}XB^{-1/2}\|_\infty.}
\tag{28.27}
\]
这样，可研究的是同一个真实带权核相对于目标测量的归一化跨扇区块，而非无权范数或整个 \(C_n\) 的最小本征值。仍需证明合适测量的该块可控。

公式构造的浴效应可能是全局的；要接 (28.17)，仍需独立认证物理支撑，或在实际 \(k\)-位置物理信道上先做该构造。

## 6 稳健版本无需指数大的参考维数或后验分母

### 6.1 用同一边缘加权的效应误差

目标效应包括成功 \(D_j^*=sD_j\) 与失败 \(D_f^*=(1-s)I\)。实际浴 POVM 为 \(\{E_h\}\)，诱导
\(\widetilde D_h=K_n^{c\dagger}(E_h)\)。定义
\[
\epsilon_{\tau_1}
=\frac12\sum_h
\left\|\sqrt{\tau_1}
(\widetilde D_h-D_h^*)
\sqrt{\tau_1}\right\|_1.
\tag{28.28}
\]
这是实际与目标完整参考—记录 cq 态的精确迹距离。证明：Schmidt 纯化中每个未归一化参考块为
\((\sqrt{\tau_1}D_h\sqrt{\tau_1})^T\)；任意完整纯化只多一个参考等距映射，故块对角迹范数恰为上式。

统一效应误差
\[
\epsilon_{\tau_1}\le
\frac12\sum_h\|\widetilde D_h-D_h^*\|_\infty
\tag{28.29}
\]
是充分但不必要的条件。证明使用
\(\|\sqrt\rho X\sqrt\rho\|_1\le\|X\|_\infty\operatorname{Tr}\rho\)。
状态加权版本不需求 \(\tau_1^{-1}\)，允许零谱；实际成功概率也不必严格等于目标 \(s\)。

### 6.2 一次 cq 条件互信息误差

令记录共有 \(m\) 个值，定义
\[
F_m(x)=x\log_2m+(1+x)h_2\left(\frac{x}{1+x}\right),\quad F_m(0)=0.
\tag{28.30}
\]
若两个 cq 态 \(\omega_{XCH},\sigma_{XCH}\) 有相同 \(XC\) 边缘，迹距离为 \(x\)，则
\[
|I(X:H|C)_\omega-I(X:H|C)_\sigma|
\le \min\{\log_2m,F_m(x)\}.
\tag{28.31}
\]
这是 Winter–Shirokov 连续性理论的等平均 cq 特例，不作为新的连续性定理宣称。

为完整起见，给出所需证明。将正负部分归一化为
\(\Delta_\pm=(\omega-\sigma)_\pm/x\)。它们均在 \(H\) 上经典，且
\((\Delta_+)_{XC}=(\Delta_-)_{XC}=\zeta\)。共同态
\[
\chi=\frac{\omega+x\Delta_-}{1+x}
=\frac{\sigma+x\Delta_+}{1+x}.
\]
任意二元混合的条件熵 \(S(X|CH)\) 与平均条件熵之差为
\(I(Z:X|CH)\in[0,h_2(x/(1+x))]\)。两个混合分解相减，其余项为
\(x[S(X|CH)_{\Delta_+}-S(X|CH)_{\Delta_-}]\)。
因为二者 \(XC\) 边缘相同，且经典记录的 CMI 在 \([0,\log_2m]\)，该差的绝对值至多 \(\log_2m\)。两个混合余项的差只需支付一次二元熵，得到 (28.31)。

在本题，局部与联合参考比较已经是同一态的
\(B_I=I(A_2:H|R)\)，不用将两个互信息差分别估计。于是
\[
\boxed{
B_I^{\rm act}\ge s\,d_{\mathcal M}-F_m(\epsilon_{\tau_1}),
\quad
B_{\mathcal W}^{\rm act}
\ge2s\,d_{\mathcal M}-2F_m(\epsilon_{\tau_1}).
}
\tag{28.32}
\]
接入同一固定 \(k\)-支撑实际切割，得本轮稳健支付定理
\[
\boxed{
2s\,d_{\mathcal M}(\tau)
+\bar\delta_1^{\rm br}
+\mathcal W_{12}^{\rm act}(\tau)
\le\delta_1+\widehat C_k
+2F_m(\epsilon_{\tau_1}).
}
\tag{28.33}
\]
误差只依赖记录数及效应匹配精度，不乘以输入或参考系统的维数。这里从未要求各个归一化后验逐支接近，因而没有 \(1/q_h\) 或最小谱地板。

固定 \(\tau_1,\epsilon\) 时，在 (28.28) 中用迹范数 epigraph 加入误差约束，最大化 \(s\) 仍为 SDP；统一范数版本使用
\(-e_hI\preceq\widetilde D_h-D_h^*\preceq e_hI\) 和 \(\sum_he_h\le2\epsilon\)。这些是有限认证接口，尚没有全输入覆盖定理。

## 7 可实现的粗测量与不可廉价实现的细测量

### 7.1 实际物理对给出常数成功率任务

置 \(q=4p/3\)。实际信道有分解
\[
\mathcal N_p=(1-q)\operatorname{id}+q\mathcal R_2.
\tag{28.34}
\]
替换分支的 Stinespring 实现中，Bob 得到固定 Bell 态的一半，环境包含完整原输入及另一半。实际最小浴通过固定等距映射即可实现这个非最小表示；这里没有把标签免费交给 Bob。

因此，恢复指定 \(k\) 个物理输入的真实浴事件概率为 \(q^k\)。恢复一个物理对后测量 pair singlet/triplet 投影，诱导
\[
D_0=V_n^\dagger P_{{\rm pair},0}V_n,\qquad D_1=I-D_0.
\]
这两个非平凡正交逻辑投影在所有 \(n\ge4\) 的完整 singlet 上存在，且
\[
\boxed{s_{\{D_0,D_1\}}(K_n;\ {\rm two\ physical\ sites})\ge q^2.}
\tag{28.35}
\]
所以完整输入恢复的高成本不能用来否定所有指定逻辑测量的低成本。是否足以破坏净增益所需的相关，仍是另一问题。

### 7.2 精确物理支撑与逻辑效应秩

将物理系统分成 \(n-k\) 与 \(k\) 个 spins，Schur 分解为
\[
\mathcal H_\ell=\bigoplus_s M_{\ell,s}\otimes V_s,\qquad
\mu_{\ell,s}=\binom\ell{\ell/2-s}-\binom\ell{\ell/2-s-1}.
\]
总 singlet 只允许两边相同 spin，载体之间的 invariant 向量唯一，因此
\[
A_n\simeq\bigoplus_s M_{n-k,s}\otimes M_{k,s}.
\]
对 \(k\)-位置物理效应 \(D\)，压缩后精确为
\[
V_n^\dagger(I\otimes D)V_n
=\bigoplus_s I_{M_{n-k,s}}\otimes
\frac{\operatorname{Tr}_{V_s}(\Pi_{k,s}D\Pi_{k,s})}{2s+1}.
\tag{28.36}
\]
证明：另一侧的恒等算子使不同 \(s\) 和其重数指标正交；载体 singlet 的约化为 \(I_{V_s}/(2s+1)\)。没有删掉任何重数。

记右侧第二因子为 \(D_s\)，则对非零压缩逻辑效应，
\[
\operatorname{rank}M_D
=\sum_s\mu_{n-k,s}\operatorname{rank}D_s
\ge\min_s\mu_{n-k,s}.
\tag{28.37}
\]
\(m\ge3\) 时，任何非最大 spin 的 multiplicity 至少为 2：\(s>0\) 用
\(\mu_{m,s}=\mu_{m-1,s-1/2}+\mu_{m-1,s+1/2}\)，两个项均正；\(s=0\) 用 \(\mu_{m,0}=\mu_{m-1,1/2}\)，边界 \(m=4\) 为 2。因此
\[
\boxed{
n\ge4,\ k<n/2
\ \Longrightarrow\
\text{任何非零压缩效应的秩至少为 2}.
}
\tag{28.38}
\]
阈值对“单个秩一效应的存在”尖锐：\(k=n/2\) 时，取该半边的完全对称 spin 投影；两边该最大 spin 的 multiplicity 都为 1，逻辑压缩恰为秩一。经 (28.34) 恢复该半边，也得到实际浴中的非零秩一效应，但不保证有用成功率或完整测量。

对固定 \(k\)，精确最小秩占 \(d_n\) 的渐近比例为
\[
\frac{\min_s\mu_{n-k,s}}{d_n}\longrightarrow
\begin{cases}2^{-k},&k\ {\rm even},\\2^{1-k},&k\ {\rm odd}.\end{cases}
\tag{28.39}
\]
这由中心二项式展开
\(\mu_{n-k,s}/d_n\to(2s+1)2^{-k}\) 及固定有限个 \(s\) 取最小值得到。固定支撑效应必然在完整逻辑空间上很粗，但粗测量仍可能破坏大量相关。对选定小码限制后成为秩一的效应，不受“完整逻辑秩一”排除。

### 7.3 泄漏与局部最优性给出的任务必要代价

由记录是实际环境的后处理，
\[
s\mathcal J_{\mathcal M}(\rho)=I(R:H)\le\ell_{K_n}(\rho).
\tag{28.40}
\]
完整秩一 POVM 的每个成功后验纯，故
\[
s_D(K_n)S(\rho)\le\ell_{K_n}(\rho).
\tag{28.41}
\]
这对任意混态输入成立。特别是可靠正率码的 \(S=\Theta(n)\)、\(\ell=o(n)\)，排除了完整秩一逻辑测量的常数成功率。若使用近最优 \(t\) 输入，也需明确推导：由
\(I_c(K_n,\rho)\le nQ(\mathcal N_p)=nR_\to\) 和
\(\ell=I_c-t\)，当 \(t\ge a_n-e_n\)、\(e_n=o(n)\) 时，
\(\ell\le nR_\to-a_n+e_n=o(n)\)。这里没有有效收敛模数，不能反用为尾界。

还有一个可由认证局部下界使用的有限版本。若实际 \(k\)-支撑仪器成功总概率为输入无关 \(s\)，各成功输入效应秩至多 \(r\)，失败效应为 \((1-s)I\)，那么成功分支
\(u_h\le\log_2r\)，前轮给失败分支 \(u_f\le a_n+C_k\)。在精确局部最优输入用匹配价格和非负性，
\[
a_n\le s\log_2r+(1-s)(a_n+C_k),
\]
\[
\boxed{
s(a_n-\log_2r)\le(1-s)C_k.
}
\tag{28.42}
\]
若认证 \(L_n\le a_n\) 且 \(L_n>\log_2r\)，便有
\(s\le C_k/(L_n-\log_2r+C_k)\)，右侧不含未知容量。

## 8 两个实际例子辨别提取机制及其边界

例子用于检验全称命题，不以低阶数值外推一般尾部。

### 8.1 普通 parity 可在有界平均支撑下提取

取 \(M=2L\) 个实际 \(K_4\) 模块，令
\[
\alpha=I_2/2,\quad v=Z/2,\quad
\tau_M=\alpha^{\otimes M}+v^{\otimes M},\quad
\beta_M=\alpha^{\otimes M}.
\tag{28.43}
\]
这是 rank \(2^{M-1}\) 的合法混态，位于
\(A_4^{\otimes M}\subset A_{4M}\)；两个大块各含 \(L\) 模块，边缘为 \(\alpha^{\otimes L}\)，跨块输入互信息恰为 1。

在第一大块依次尝试恢复单模块，再作逻辑 \(X\) 投影。每次实际恢复概率
\(s=q^4\)，失败效应 \((1-s)I\)。成功的 rank-one \(X\) 投影满足 \(P_XvP_X=0\)，所以第一次成功精确消掉全局 parity，所得两个大块输入为乘积；失败保留规范输入。

最多尝试 \(r\le L\) 个模块，置 \(w_r=(1-s)^r\)。局部乘积边缘在成功时输入熵减少 1，而全局 parity 输入的熵不变，故
\[
B_I=1-w_r.
\]
记原始和全失败分支的输出跨块互信息为 \(I_X^{(0)},I_X^{(r)}\)，\(X=B,E\)。同输入熵展开给
\[
B_{\mathcal L}=2w_r[1+I_E^{(r)}-I_B^{(r)}],
\]
\[
B_{\mathcal W}
=2(1-w_r)+2(I_E^{(0)}-I_B^{(0)})
-2w_r(I_E^{(r)}-I_B^{(r)}).
\tag{28.44}
\]
并且 \(B_{\mathcal P}=B_{\mathcal W}-(1-w_r)\)。

未触及模块给显式误差。设 \(\lambda=1-4p/3\)，
\[
\epsilon_B=\|K_4(v)\|_1\le1-q^4<1,\qquad
\epsilon_E=\|K_4^c(v)\|_1\le\sqrt{1-\lambda^8}<1.
\tag{28.45}
\]
Bob 界来自共同 replacer 成分；环境界由
\(F(E_0,E_1)=\|K_4(|0\rangle\langle1|)\|_1
\ge\|K_4(|0\rangle\langle1|)\|_2\ge\lambda^4\)
及 fidelity–trace-distance 关系给出。Pauli 展开中每项至少保留 \(\lambda^4\) 的 Hilbert–Schmidt 系数，故该下界不需任何码谱条件。

若剩余 \(M-r\) 个未触及模块，则条件输出与对应乘积输出的迹距离至多
\(\epsilon_X^{M-r}/2\)。有限维熵连续性给出
\[
I_X^{(r)}
\le h_2(x_X)+M\log_2d_X\,x_X,\qquad
x_X=\epsilon_X^{M-r}/2,
\quad d_B=16,\ d_E=256.
\tag{28.46}
\]
取 \(r=L\)，得
\[
B_{\mathcal W}\to2,\quad B_{\mathcal P}\to1,\quad
B_{\mathcal L}\to0.
\tag{28.47}
\]
停止规则的平均物理支撑
\[
\mathbb E k
=4\sum_{j=0}^{r-1}(1-s)^j\le4/s.
\tag{28.48}
\]
成功位置标签每个效应均为标量，故它对完整参考独立，\(I(R:S)=0\)。因此这里可以使用前轮的平均支撑支付；它不是默认忽略可变支撑的信息成本。

### 8.2 受 erasure 保护的 parity 否定固定支撑全称提取

对每个固定预算 \(k\)，存在显式等距
\[
W_k:\mathbb C^2\to A_{m_k},\qquad
W_k^\dagger(O_C\otimes I)W_k=\omega_C(O_C)I,
\quad |C|\le k.
\tag{28.49}
\]
构造：外层拼接五-qubit 距离 3 稳定子码，拼接 \(a\) 次使
\(3^a>k\)，再把其每个物理 qubit 编入一个 \(A_4\)。
长度 \(m_k=4\cdot5^a\)。外码生成元为
\(XZZXI,IXZZX,XIXZZ,ZXIXZ\)；全部单位置非恒等 Pauli 的 syndrome 恰为 15 个不同非零值，因而检测所有 weight \(\le2\) 错误。拼接距离的归纳给 \(3^a\)。物理 \(k\)-支撑算子经内层压缩仍作用于至多 \(k\) 个外码位置，所以压缩为标量。完整 syndrome 表及归纳细节见附带 D 证明。

在 \(2L\) 个这样的模块上仍用 (28.43)。考虑任何有限高效产品浴仪器，其最大总物理支撑不超过 \(k\)。每个真实浴效应拉回后仍在相同物理位置上，由 (28.49)，在该逻辑输入子空间内
\[
M_h=q_hI.
\tag{28.50}
\]
所以参考与记录精确独立，后验输入在受保护码的规范坐标中不变。若用完整 \(A_n\) 的规范分支坐标，后验只是该输入的一个局部等距像，不必在原环境嵌入中逐矩阵相等；熵和相关结论不变。

每个分支触及至多 \(k\) 个模块；其在触及逻辑输入上的规范映射为 CPTP，因而迹范数收缩，无需以稀有分支概率作分母。剩余模块照常收缩，(28.46) 的证明给出统一界
\[
I_{X,h}\le A_{k,X}(M,k)\to0
\quad(M=2L\to\infty,\ k,m_k\text{ 固定}),
\]
其中可显式取
\[
A_{k,X}(M,j)
=h_2(\epsilon_{k,X}^{M-j}/2)
+M\log_2d_{k,X}\,\epsilon_{k,X}^{M-j}/2,
\]
\[
\epsilon_{k,B}\le1-q^{m_k},\quad
\epsilon_{k,E}\le\sqrt{1-\lambda^{2m_k}},\quad
d_{k,B}=2^{m_k},\ d_{k,E}=4^{m_k}.
\tag{28.51}
\]
每个分支输入熵差仍为 1，因此直接相减匹配价格，
\[
B_{\mathcal W}=B_{\mathcal P}
=2(I_E^{(0)}-I_B^{(0)})
-2\sum_hq_h(I_{E,h}-I_{B,h}).
\]
于是对所有符合预算的这些仪器，
\[
\boxed{
0\le B_{\mathcal W}=B_{\mathcal P}
\le2\sum_{X=B,E}[A_{k,X}(M,0)+A_{k,X}(M,k)]\to0,
\quad B_{2\ell}\to2.
}
\tag{28.52}
\]
这严格否定“某个固定最大支撑预算，能统一提取所有合法输入原始曲率的固定正比例”。它没有否定增长预算、少量大支撑但期望成本受控的历史，或对净增益竞争输入才成立的提取命题。

## 9 局部比较态如何支付不可提取的固定背景

### 9.1 一个全输入有效的显式比较定理

固定合法 \(m\)-spin 模块及状态 \(\alpha\)，令
\(\nu_\alpha=t_{K_m}(\alpha)\)。假设已经明确构造一个 \(r\)-模块合法输入 \(\sigma\)，满足
\[
t(\sigma)\ge r\nu_\alpha+\gamma,\qquad\gamma>0.
\tag{28.53}
\]
平铺 \(\lfloor k/r\rfloor\) 份 \(\sigma\)，其余用 \(\alpha\)，得到完整 \(A_{km}\) 中的合法比较态，故
\[
a_{km}\ge k\nu_\alpha+\lfloor k/r\rfloor\gamma.
\]
这只是用一个明确输入给出下界，不要求求解 \(a_{km}\)。

对完整 \(A_{km}\otimes A_{km}\) 上任意 \(\tau\)，不要求其本身处在重复模块子空间，代入 (28.8) 得
\[
\boxed{
g_{km}(\tau)
\le3c(\tau)-2\lfloor k/r\rfloor\gamma
+\sum_{i=1}^2[t_{K_{km}}(\tau_i)-k\nu_\alpha].
}
\tag{28.54}
\]
右侧不含未知容量或未知最优值。若某个固定背景族的 \(c=o(k)\)，两个边缘相对 \(k\nu_\alpha\) 的得分超额也为 \(o(k)\)，则它最终不能有正净联合增益。

这个结论没有证明所有竞争者必须有广延输入相关：它们也可能通过广延边缘得分超额避开该固定背景，或者背景本身随块长变化。

### 9.2 上述受保护 parity 最终不再竞争

对任意固定的 \(W_k\) 模块，\(\alpha=I_2/2\)。\(r\)-模块平坦 parity 输入的输入熵比乘积少 1；记其 Bob、环境总相关为 \(J_B,J_E\ge0\)，则精确有
\[
t(\tau_r)-r\nu_\alpha=1-2J_B+2J_E\ge1-2J_B.
\]
由 (28.51) 的 Bob 界，
\[
J_B\le h_2(\epsilon_{k,B}^{r}/2)
+m_kr\,\epsilon_{k,B}^{r}/2.
\]
取一个显式可计算的偶数 \(r_*\ge2\)，使
\[
2h_2((1-q^{m_k})^{r_*}/2)
+m_kr_*(1-q^{m_k})^{r_*}\le\frac12.
\tag{28.55}
\]
这样的 \(r_*\) 存在，因为已知指数严格小于 1。于是 \(\gamma\ge1/2\)，可使用 (28.54)。原 \(2L\)-模块 parity 的 \(c=1\)，边缘恰为 \(\alpha^{\otimes L}\)，得
\[
\boxed{
g_{Lm_k}(\tau_{2L})\le3-\lfloor L/r_*\rfloor.
}
\tag{28.56}
\]
特别是 \(L\ge4r_*\) 时净增益严格为负。

因此，本轮出现的是一个一致的机制：某些实际原始曲率确实对固定支撑不可提取，但同一固定背景中可平铺的合法局部改善，使其亏损足以排除这些输入成为真正的 \(G_n\) 竞争者。不能把这种机制直接推广到随规模变化的模块、背景或任意跨块相关。

## 10 方法上的两类严格障碍

### 10.1 全信道近降解不会仅靠增大完整 singlet 块长变好

定义半 diamond 降解缺陷
\[
\eta(F)=\inf_{\mathcal D:B\to E\ {\rm CPTP}}
\frac12\|F^c-\mathcal D F\|_\diamond.
\]
若某纯输入 \(\psi\)、混态 \(\sigma\) 满足
\(F(\psi)\succeq\kappa F(\sigma)\)，环境投影 \(Q\) 消灭 \(F^c(\psi)\)，且
\(m_Q=\operatorname{Tr}QF^c(\sigma)\)，那么任何误差为 \(\delta\) 的降解候选满足
\[
\delta\ge\operatorname{Tr}Q\mathcal DF(\psi)
\ge\kappa\operatorname{Tr}Q\mathcal DF(\sigma)
\ge\kappa(m_Q-\delta).
\]
故 \(\eta(F)\ge\kappa m_Q/(1+\kappa)\)。

对 \(K_4\)，实际 Choi 下界为 \(C_4\succeq\beta I_{32}\)，
\(\beta=(2p/3)^4\)。纯 Bob 输出满足 \(K_4(\psi)\succeq\beta I_{16}\)，所以纯环境输出秩为 16；而 \(K_4^c(I_2/2)\succeq\beta I_{32}/2\)。取前者的 16 维核，\(m_Q\ge8\beta\)，可取 \(\kappa=\beta\)，得到
\[
\eta(K_4)\ge\frac{8\beta^2}{1+\beta}.
\]
给 \(A_4\) 补固定纯 singlet 对嵌入 \(A_n\)，任何 \(K_n\) 的降解候选经插入其固定 Bob 辅助、再丢弃额外环境，成为同样精度的 \(K_4\) 候选。因此
\[
\boxed{
\eta(K_{n,p})\ge\eta(K_{4,p})
\ge\frac{8(2p/3)^8}{1+(2p/3)^4}>0,
\quad n\ge4\ {\rm even}.
}
\tag{28.57}
\]
这是已知秩障碍的定量应用。它排除全信道 diamond 缺陷随块长消失的这条捷径，不排除带旗标扩展、特定输入族或状态加权比较。

### 10.2 小记录及可降解性都不能替代实际支付

本轮给出两个完全解析的通用示例，证明细节在 B 文件中。

第一，可降解擦除信道的 \(t=2I_c-S\) 单块最大值仍不必可加。对 qutrit 擦除概率 \(u=3/10\)，\(a_1=a_2=0\)，但显式三-qutrit 的任意一处 erasure 可恢复码给
\[
t_{\mathcal E_u^{\otimes3}}(\pi_{\rm code})
=(1-12u^2+8u^3)\log_2 3
=\frac{17}{125}\log_2 3>0.
\tag{28.58}
\]
零或一处 erasure 时 \(I_c=\log_2 3\)，两或三处时 \(I_c=-\log_2 3\)，直接以二项概率平均即得。可降解/Hadamard 非可加性障碍在第十六轮已经知道；这里是更短示例，不算新发现的障碍。

第二，一个自互补信道可具有真实输入无关的一位环境记录，
\(M_h=I/2\)、\(\mathcal P=0\)，在纯态精确最优根输入上却有
\[
\sum_hq_h\delta_h^{\rm br}=\log_2d.
\tag{28.59}
\]
构造是在经典二值标签上完全去相干，并对 \(d\)-维 payload 作半概率擦除，记录取标签 XOR 擦除事件。每个条件分支可针对不同标签选择无噪声子空间；根输入纯，所以各条件输入得分为 0，而各分支上界为 \(\log_2d\)。记录已由 Bob 输出确定，因此价格对所有输入都是 0。这个例子强化说明“事后重新选择输入”的代价不能由记录位数或标量输入效应支付。

两者都是不同信道上的方法范围检验，不是实际 \(K_n\) 的反例。可降解扩展仍可通过普通相干信息给合法 converse：
\[
t_{K_n}(\rho)\le I_c(K_n,\rho)
\le I_c(\widehat{\mathcal N}^{\otimes n},V_n\rho V_n^\dagger)
\le nQ(\widehat{\mathcal N}),
\tag{28.60}
\]
其中 \(\widehat{\mathcal N}\) 是可降解的实际物理信道扩展。错误的步骤是把它的 \(t\) 最大值直接当成可加容量。

## 11 文献检索的具体作用

本轮首先按机制搜索，涵盖容量上界、统计决策与测量模拟、量子 Boolean influence、信息隐藏、熵连续性、纠缠分配、CP-order 与开放系统信息衰减。下面只列一手原文。各 agent 的 SOURCES 文件记录更细的读取范围；没有把摘要阅读写成全文掌握。

| 原文 | 读取重点及本轮用途 | 适用边界 |
|---|---|---|
| Shirokov, [Entropy reduction of quantum measurements](https://arxiv.org/abs/1011.3127) | 摘要与已知熵减少恒等式；本报告独立推导所需有限维式 | 不把测量信息量作为本轮新定义 |
| Shirokov, [Tight continuity bounds](https://arxiv.org/pdf/1512.09047) | QCMI、Holevo 等平均 cq 连续性；本轮给完整 Jordan 证明 | 误差传递不证明有效提取的存在 |
| Buscemi–Gour–Kim, [Polygamy of Distributed Entanglement](https://arxiv.org/abs/0903.4413) | 两基信息排斥与 rank-one 测量的相关破坏；A 文件另给 DPI 证明 | 全局 rank-one 测量的存在不代表真实浴中廉价 |
| George–Hirche–Nuradha–Wilde, [Quantum Doeblin Coefficients](https://arxiv.org/html/2503.22823v3) | CP-order 与 SDP、替换成分及其解释 | 其允许 Hermitian 替换参数的主要系数，不等于本题正输出恢复系数或指定测量成功率 |
| Rouzé–Wirth–Zhang, [Quantum Talagrand KKL and Friedgut theorems](https://link.springer.com/article/10.1007/s00220-024-04981-0) | 定理 3.1、3.6、3.9、3.11；influence/junta 结构 | 本题真实加权似然效应所需 influence 界尚未建立，不能直接导出小支撑 |
| Matthews–Wehner–Winter, [Restricted measurements and data hiding](https://arxiv.org/abs/0810.2327) | 摘要层面的限制测量范数 | 普通记录 bias 不足以控制完整参考价格 |
| Akresh–Beckey–Leditzky, [Multipartite Werner data hiding](https://arxiv.org/html/2609.40332v1) | 引言、证明概要、定理 IV.1 | 其 PPT 测试对象和维数条件不能自动迁移到实际 \(K_n\) |
| LaRacuente–Smith, [Information Fragility or Robustness](https://arxiv.org/html/2312.17450v1) | 引言、定理 1.1–1.2；信息比率的失效条件 | 不从小噪声推断输入统一的互信息保留比例 |
| Datta–Hirche–Winter, [Quantum information bottleneck](https://arxiv.org/html/1810.03644v3) | 定义、凸性、privacy funnel 的非可加性提醒 | 不能由一个好看的信息 tradeoff 自动获得容量单字母化 |
| Cubitt–Ruskai–Smith, [Structure of degradable channels](https://arxiv.org/pdf/0802.1360) | 定理 3 与纯输出/环境秩障碍 | 本轮 (28.57) 是定量应用，不声称首创 |
| Sutter–Scholz–Winter–Renner, [Approximate degradability](https://arxiv.org/html/1412.0980v3) | 定义及容量误差界 | 整体缺陷不消失，不等于所有状态依赖 converse 不可能 |
| Cheng–Tomamichel, [No information transmission above capacity](https://arxiv.org/html/2609.08998v1) | 近期预印本的正则化 Rényi 容量、局部 Stinespring 支撑恢复 | 强 converse 的阈值仍含正则化容量，不自动给块长计算模数；未依赖其整个证明建立本轮结论 |
| Bhattacharyya–Mehta–Zhao, [Undecidability of quantum channel capacities](https://arxiv.org/html/2601.22471v3) | 各容量任务的量词与主定理范围 | 不把特定零误差任务的不可判定性误述成普通量子容量不可计算，更不能套到本信道 |
| Winter–Yang, [Potential capacities](https://arxiv.org/abs/1505.00907) | 上下文增益与可加提升 | 任意量子辅助上下文不免费简化原问题 |
| Berta–Sutter–Walter, [Quantum Brascamp–Lieb dualities](https://arxiv.org/abs/1909.02383) | 熵与矩阵指数对偶及正系数条件 | 不把混合符号目标的改写当成已完成张量化 |

这些原文没有替本题给出 tight bound。本轮实际证明采用可直接核查的链式法则、CP 子信道、完整 Schur 重数分解与显式比较态；CV 或 junta 等工具只有在推进同一加权比较时才值得进一步采用。

## 12 验证和复现

解析证明主要经过 A、B、C、D 与主控交叉复核，范围明确为本轮命题；没有宣称重跑全部历史证明。

- D 的实际 \(K_4\otimes K_4\) 单次诊断：\(p=0.137\)、\(L=r=1\)，直接熵计算
  \(B_{\mathcal P}=0.0029499102826620605\)、
  \(B_{\mathcal W}=0.004063274386563296\)、
  \(B_{\mathcal L}=1.4546988265572252\)。
  精确价格公式残差小于 \(9\times10^{-18}\)。
- 主控在实际 \(K_4,p=0.137\) 的逻辑 \(X\) 测量上构造归一化 Gram 可行证书，得到
  \(s_{\rm pin}\approx0.0220910016547565\)；
  效应等式最大矩阵残差约 \(2.6\times10^{-15}\)。
  这是可行证书的浮点诊断值，不是最优 \(s_D\) 的认证数值。
- 对随机混态、Bell 纯态、经典 parity 三个输入以及三种效应扰动，完成 9 个状态加权稳健传递检查；零扰动精确恒等式最大残差约 \(1.4\times10^{-15}\)。
- 对 \(n=4,6,8\) 的实际总自旋零基，14 个物理 spin 投影压缩秩与 (28.37) 的整数组合公式一致。

这些均为双精度交叉检查，不是有向区间证书、优化器全局证书或容量计算。没有拟合 \(G_n\) 包络，也没有把 \(p=1/5\) 当作证明判据。

复现命令使用 Python、NumPy、SciPy：

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verification/verify_interfaces.py
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 audit/verify_parity.py

## 13 对最终 tight bound 的实际意义及剩余主命题

本轮得到的可用链条是
\[
\text{指定输入仪器的相关破坏}
\ \xrightarrow[\text{真实 }C_n]{\text{任务及状态加权证书}}\
\text{实际价格曲率提取}
\ \xrightarrow{\text{同一切割的合法比较}}\
\text{外部重优化支付}.
\tag{28.61}
\]
这比只知道应控制哪个量更具体：每一个箭头都有操作、公式和误差界。完整秩一测量及固定支撑全称提取的捷径，也有明确范围障碍。

但最终还缺一个新的共同约束：

> 对所有扣除可构造局部信用后仍可能产生正净联合收益的输入，真实加权核是否允许足够有效、代价可累计的提取；若它不允许，能否直接证明未提取部分由输入相关成本与可回收局部信用支付？

本轮没有证明这个一般的“可提取或可支付”结论。两个 parity 例子只证明它在两种实际机制中如何发生，也证明不能忽略外部亏损要求所有原始曲率都可提取。

沿当前路线，要接到任意精度操作率，还需要控制同一切割后的
\[
B_{\mathcal L}-c-\bar\delta_1^{\rm br}
-\bar\delta_2^{\rm br}-\mathcal W_{12}
\tag{28.62}
\]
并为跨尺度、不同优化输入保留统一有效预算。单个实验内的有限平均支撑不等于跨尺度预算；每尺度 \(o(N)\) 也不足以单独证明 dyadic 可求和。

若未来得到 \(\varepsilon_G(n)\to0\) 及认证区间
\(\underline a_n\le a_n\le\overline a_n\)，才可输出
\[
\frac{\underline a_n}{n}
\le R_\to
\le\frac{\overline a_n}{n}
+E_f(n)+\varepsilon_G(n).
\tag{28.63}
\]
另一条合法闭合方式是直接建立全局 converse \(R_\to\le U(p)\)，再与可达率匹配；它无需另算 \(G_n\) 的尾部形状。有效尾界给任意精度逼近，也不自动给单字母解析公式。

下一轮最值得主攻的是状态加权证书与净收益支付的共同结构，而非再猜衰减幂次、增加固定预算示例、优化辅助常数或重新证明已知的可加性障碍。

## 附 交付内容

主报告给出所有核心论点的定义、证明和适用边界。压缩包另含：

- extraction：完整任务 SDP、对偶、相关破坏、两基信息排斥及锐测量 CP 分解。
- converse：稳健传递的完整 Jordan 证明，以及明确归为方法示例的两种不同信道。
- closure：显式比较态定理、近降解障碍、抽象有限观测推断障碍及辅助支撑恢复。
- audit：两类实际 parity 的完整证明、五-qubit 码 syndrome、交叉复核记录。
- root：完整物理支撑与逻辑秩定理、Gram 解析证书及总体证明审查。
- verification：针对性诊断脚本与 JSON 数据。
- prerequisites：本轮使用的前轮主报告及关键原始证明，不宣称包含全部历史档案。

