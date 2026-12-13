# 实际完整 singlet 与物理私有信息：有效的等块长转移

2026-10-26。主控推导，D 提出私有容量转移，主控将二阶矩尾估计替换成实际 Pauli 平均的直接尾估计，并加入等块长停止公式；E 独立核查。这里的证明不使用小块数值计算。

## 1. 对象与结论

固定 `0<p<1/4`，令 `N=N_p` 为单 qubit 退极化信道；为避免信道名与长度混淆，下文记物理信道为 `mathcal N`，总长度为偶数 `N`。令
\[
A_N=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes N}),\qquad
K_N=\mathcal N^{\otimes N}\circ\operatorname{Ad}_{V_N}.
\]
对任意信道 `T` 定义其单块私有信息
\[
P^{(1)}(T)=\sup_{\{p_x,\rho_x\}}
\{I(X:B)-I(X:E)\},
\]
其中 `E` 是完整互补输出，输入允许混态；有限字母的上确界即可。`P(T)=lim_m P^{(1)}(T^{\otimes m})/m` 为无辅助私有容量。所有熵以 bit 为单位。

对偶数 `N>=256`，置
\[
J=\left\lceil\sqrt{3N\ln(N+1)}\right\rceil,\qquad
n=N-2J,
\]
\[
B_N=6\log_2(n+1)+1+\log_2(n/2+1)
+2\log_2(2J+1)+\frac{N}{(N+1)^5},
\qquad D_N=4J+B_N.
\]
此时 `n` 为正偶数。我们证明
\[
\boxed{
P^{(1)}(\mathcal N^{\otimes N})-D_N
\le P^{(1)}(K_N)
\le P(K_N)\le NP(\mathcal N).
}
\tag{P1}
\]
其中
\[
D_N=O(\sqrt{N\ln N}),\qquad D_N/N\longrightarrow0
\tag{P2}
\]
具有上述显式模数。于是
\[
\boxed{
\lim_{N\to\infty,\;N\text{ even}}
\frac{P^{(1)}(K_N)}N
=\lim_{N\to\infty,\;N\text{ even}}\frac{P(K_N)}N
=P(\mathcal N).
}
\tag{P3}
\]
这不是对 `P(N_p)` 的数值计算，也不证明 `P(N_p)=Q(N_p)`。

## 2. 等块长停止公式

任取 `N` 个物理输入上的经典混态系综，并只保留前 `n` 个输入的约化系综。因为物理噪声是乘积信道，保留端的 `B^n,E^n` 边缘恰好等于这份约化系综的实际输出。链式法则给出
\[
\begin{aligned}
&[I(X:B^N)-I(X:E^N)]-[I(X:B^n)-I(X:E^n)]\\
&=I(X:B_{n+1}^N\mid B^n)-I(X:E_{n+1}^N\mid E^n)
\le2(N-n).
\end{aligned}
\tag{P4}
\]
这里使用 `I(A:C|B)<=2 log dim C` 和条件互信息非负。取上确界，
\[
P^{(1)}(\mathcal N^{\otimes n})
\ge P^{(1)}(\mathcal N^{\otimes N})-4J.
\tag{P5}
\]
无需知道私有容量正则化的收敛速度。

## 3. 同一系综的直接自旋尾控制

固定任意 `n` 输入系综，均值为 `bar rho`。对 `n` 个位置的 Pauli 独立平均，
\[
4^{-n}\sum_{g\in\{I,X,Y,Z\}^{\otimes n}}g\bar\rho g^\dagger
=I/2^n.
\tag{P6}
\]
每个固定的乘积 Pauli 变换，在 Bob 与完整实际环境上均由输出酉实现，因此保持该系综的私有信息。设 `Pi_{>J}` 是总自旋 `j>J` 的投影。由平均原理存在同一个固定 `g`，使
\[
\operatorname{Tr}(\Pi_{>J}g\bar\rho g^\dagger)
\le t_{n,J}:=2^{-n}\operatorname{Tr}\Pi_{>J}.
\tag{P7}
\]
这不是把随机 Pauli 标签泄露给任何一方；我们选定一个合法确定性变换。

对偶数 `n`，均匀物理输入的自旋分布为
\[
q_j=\frac{(2j+1)m_j}{2^n},\qquad
m_j=\binom n{n/2-j}-\binom n{n/2-j-1},\qquad 0\le j\le n/2.
\]
故对整数 `J`，若 `J<n/2`，
\[
\begin{aligned}
t_{n,J}
&\le(n+1)2^{-n}\sum_{j>J}\binom n{n/2-j}\\
&=(n+1)\Pr\{\operatorname{Bin}(n,1/2)\le n/2-J-1\}\\
&\le(n+1)\exp[-2(J+1)^2/n].
\end{aligned}
\tag{P8}
\]
最后一步是二项分布的标准 Hoeffding 界；若 `J>=n/2` 则左侧为零。按本节的 `J,n`，
\[
t_{n,J}\le(N+1)^{-5},\qquad nt_{n,J}\le N/(N+1)^5.
\tag{P9}
\]
因此平方根乘对数的长度成本来自明确的自旋尾概率，不是猜测尾界形式。

## 4. 精确有限 SU(2) twirl 的信息价格

`n` 个 qubit 的表示分解为
\[
(\mathbb C^2)^{\otimes n}=\bigoplus_{j=0}^{n/2}V_j\otimes M_{n,j},
\quad\dim V_j=2j+1.
\]
集体旋转的线性算子空间
`span{U^{tensor n}:U in SU(2)}` 维数为
\[
L_n=\sum_j(2j+1)^2\le(n+1)^3.
\]
相应酉信道的 Choi 向量在 `L_n` 维空间内；其 Choi 密度矩阵在实维不超过 `L_n^2` 的 Hermitian 空间内。Caratheodory 定理给出一个与输入系综无关的精确 Haar twirl 分解
\[
\mathcal T_n=\sum_{s=1}^{M}r_s\operatorname{Ad}_{U_s^{\otimes n}},
\quad M\le L_n^2+1,
\quad H(S)\le6\log_2(n+1)+1.
\tag{P10}
\]
保守的 `+1` 足够，不必优化基数。对独立标签 `S`，有标签时每个条件系综均是原系综在实际输出端的酉变换。因此
\[
\chi_B^{\rm twirl}=\chi_B-I(X:S\mid B),\qquad
\chi_E^{\rm twirl}=\chi_E-I(X:S\mid E),
\]
\[
P^{\rm twirl}=P-I(X:S\mid B)+I(X:S\mid E)
\ge P-H(S).
\tag{P11}
\]
`S` 是经典系统，所以 `I(X:S|B)<=H(S)`。总自旋投影与集体旋转对易，故 (P7) 的尾控制在 twirl 后保持。

## 5. 自旋剖面选择：不向环境添加输入纯化

twirl 后，每个输入为
\[
\rho_x^{\rm twirl}
=\bigoplus_j q(j|x)\,\pi_{V_j}\otimes\xi_{xj}.
\tag{P12}
\]
只在数学分析中记录经典输入分支 `J_0=j`。对 Bob 与实际环境分别用链式法则，并相减，得
\[
P^{\rm twirl}
=\sum_jq_jP_j-I(X:J_0\mid B)+I(X:J_0\mid E)
\le\sum_jq_jP_j+\log_2(n/2+1).
\tag{P13}
\]
这里 `P_j` 是条件系综 `xi_xj tensor pi_Vj` 在原 `n` 个物理输入上的实际私有信息。尤其不能把 `pi_Vj` 的纯化无故交给 Eve；那会改变这一等式的对象。

由于 `P_j<=n`，且高自旋总概率不超过 `t_{n,J}`，存在某个 `j<=J` 的条件系综，其私有信息至少为
\[
P-H(S)-\log_2(n/2+1)-nt_{n,J},
\tag{P14}
\]
若右边为负，则用零私有信息的单元素系综替代。形式上取低分支最优值与零的最大值 `L>=0`，由 (P13) 有
`P-H(S)-log(n/2+1)<=L+nt`，即得结论。

## 6. 合法 singlet 完成及完整环境的价格

在额外 `2j` 个实际物理 qubit 的对称子空间实现另一个 `V_j`。令
\[
|s_j\rangle=(2j+1)^{-1/2}
\sum_{m=-j}^j(-1)^{j-m}|j,m\rangle|j,-m\rangle.
\]
把 `xi_xj tensor pi_Vj` 提升为
`xi_xj tensor |s_j><s_j|`，得到 `n+2j` 个物理 qubit 上的合法完整 singlet 输入。Bob 丢弃新输出可恢复原 Bob 边缘，故其 Holevo 信息不会下降。

新增环境是 `2j` 个真正有噪声 qubit 的浴。它来自完成前维数只有 `2j+1` 的载体 `T` 的一个局部信道，所以
\[
I(X:E_{\rm new}\mid E_{\rm old})
\le I(X:T\mid E_{\rm old})\le2\log_2(2j+1).
\tag{P15}
\]
因此私有信息损失至多 `2 log(2j+1)`，而非按新环境的整个物理维数计费。剩余 `N-(n+2j)=2(J-j)` 个 qubit 填充固定纯 singlet；其 Bob 与环境输出均独立于 `X`，不改变信息。

结合 (P14)–(P15)，
\[
P^{(1)}(K_N)\ge P^{(1)}(\mathcal N^{\otimes n})-B_N.
\tag{P16}
\]
取近最优有限系综并令其误差趋零即可，无需假设最优系综存在。再代入 (P5) 得 (P1) 左侧。右侧来自输入限制与标准私有容量单调性。

## 7. 对可降级扩展路线的精确影响

所有可降级输出扩展 `M` 均有
`P(K_N)<=P(M)=Q(M)`，所以
\[
U_{\rm deg}(K_N)\ge P(K_N).
\]
沿用项目已建立的 `c_N/N -> Q(mathcal N)`，由 (P3) 得
\[
\boxed{
\liminf_{N\to\infty,\;N\text{ even}}
\frac{U_{\rm deg}(K_N)-c_N}{N}
\ge P(\mathcal N)-Q(\mathcal N)\ge0.
}
\tag{P17}
\]
因此，即使只在一个可计算的无界偶数子序列上证明 `Udeg(K_N)-c_N=o(N)`，也必须推出
\[
\boxed{P(\mathcal N_p)=Q(\mathcal N_p).}
\tag{P18}
\]
这是该路线的必要条件，不是原 tight `m/n` 本身的必要条件。原目标仍可经只约束量子容量的 converse 闭合。`P=Q` 又不是可降级扩展趋紧的充分条件。这里没有证明退极化信道存在 `P>Q`，所以不能宣称全部 `Udeg` 路线已经被否定。

## 8. 反事实与适用边界

`p=0` 时 `P=Q=1`，(P17) 允许零归一化缺口，和恒等信道一致。对固定正噪声，未计算出的 `P-Q` 可能为零；定理并不预设符号严格为正。

证明依赖真实乘积噪声及输入旋转在 Bob 与完整环境上的酉协变性。一般非协变信道不能照搬 Pauli 选位与 SU(2) twirl。更强的扩展约束（如要求同一四方态）从未加入证明。

## 9. 文献地位

私有容量正则化、可降级扩展同时上界私有容量、Schur 分解、Caratheodory 与二项分布尾界均为已有工具。本轮新增于项目的是把它们接成实际完整 singlet 的等块长有效私有信息转移 (P1)，并识别 (P17) 对当前证明路线的必要含义。尚未确认这份组合是否已有文献中的同等表述，不能声称首次发现。
