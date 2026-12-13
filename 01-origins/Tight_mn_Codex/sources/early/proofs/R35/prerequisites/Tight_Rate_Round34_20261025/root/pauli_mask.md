# 完整 singlet 上单个 Pauli 压缩的精确零集

日期2026-10-25。root提出并自证，A/E独立核查。所有n为偶数，保留整个singlet重数空间。本文不声称优先权，不使用数值扫描。

## P1. 定理

令V_n:A_n→(C²)^n为完整总自旋0等距嵌入。P为无相位Pauli string，标签I,X,Y,Z的个数分别为N_I,N_X,N_Y,N_Z。定义两比特syndrome
\[
s(P)=(N_Y+N_Z\pmod2,\ N_X+N_Y\pmod2).
\tag{P1}
\]
则
\[
\boxed{V_n^\dagger PV_n\ne0\iff s(P)=(0,0).}
\tag{P2}
\]
等价地：全部四个标签计数具有相同奇偶性。n偶数使N_I的奇偶性与其余三个同步。

## P2. 零方向

总spin0上collective π rotation为I；因此X^⊗n和Z^⊗n在A_n上都为标量(-1)^(n/2)I。若P与其中任一个反对易，将此标量插入V†PV两侧便给V†PV=−V†PV，故压缩为0。这给P2的必要方向，不足以说明所有可见Pauli之间的线性关系。

## P3. 全偶计数的非零见证

若每种标签数都为偶数，将相同标签的位置两两配对，在每对上输入物理singlet。该乘积态属于完整A_n。每对的P作用为I⊗I或同轴σ_a⊗σ_a，singlet期望分别为+1或−1。整个期望为±1，因此压缩非零。

## P4. 全奇计数的非零见证

若四种标签数都为奇数，抽出各一种标签形成四物理位点I,X,Y,Z，其余每种标签数均为偶数，可按P3配对。只需四位点的一个非零矩阵元。

令
\[
|a\rangle=|s_{12}\rangle|s_{34}\rangle
=\tfrac12(|0101\rangle-|0110\rangle-|1001\rangle+|1010\rangle),
\]
\[
|b\rangle=|s_{13}\rangle|s_{24}\rangle
=\tfrac12(|0011\rangle-|0110\rangle-|1001\rangle+|1100\rangle).
\tag{P3}
\]
二者都是singlet，且直接逐项作用给
\[
\boxed{\langle a|I_1X_2Y_3Z_4|b\rangle=i/2\ne0.}
\tag{P4}
\]
和剩余配对singlet张量积，即给所有全奇标签计数的非零见证。任意标签位置可由物理置换改到这个顺序，置换保留完整A_n。P2证毕。

这并未断言trace(V†PV)非零；例如P4的压缩是非零逻辑chirality，迹为0。用Choi标量矩代替完整压缩算符会遗漏这种结构。

## P5. 对A路Γ家族的精确影响

A路使用Γ_(QP,Q'P')≥0，定义
\[
T_{PP'}=\sum_Q\Gamma_{QP,QP'},\quad
S_{QQ'}=\sum_P\chi(P,Q)\chi(P,Q')\Gamma_{QP,Q'P},
\tag{P5}
\]
并要求T_PP=w_P。其controlled-Pauli降级器的精确条件为
\[
(S_{QQ'}-T_{QQ'})V_n^\dagger Q'^\dagger QV_n=0.
\tag{P6}
\]
由于syndrome为Pauli乘法同态，P2使P6等价于
\[
S_{QQ'}=T_{QQ'}\quad\text{当 }s(Q)=s(Q').
\tag{P7}
\]

对Γ同时pinch行Q和列P的四种syndrome：
\[
\Gamma'_{QP,Q'P'}=\mathbf1_{s(Q)=s(Q')}\mathbf1_{s(P)=s(P')}\Gamma_{QP,Q'P'}.
\tag{P8}
\]
这是两个交换的正交pinching，保留Γ'≥0、全部对角权重。P5给T'=pinch_s(T)、S'=pinch_s(S)，所以P7强迫S'=T'在所有pair上成立。这是完整物理输入空间上同一controlled-Pauli构造的降级条件。

而实际singlet补信道满足
\[
[\mathcal E_n(\rho)]_{PP'}
=\sqrt{w_Pw_{P'}}\operatorname{Tr}[V_n^\dagger P'^\dagger PV_n\rho]=0
\quad(s(P)\ne s(P')).
\tag{P9}
\]
故用T'代替T后，其剩余环境信道在整个A_n上**完全相同**。互补输出只差等距等价，不改变真实相干信息和限制后的扩展容量。

因此，这个Γ构造中看似singlet特有的“忽略零压缩”自由度，只是不可见的syndrome gauge。任何其singlet剩余环境，都可由一个完整物理Pauli-flag可降级扩展实现。它没有利用完整singlet压缩算符之间更丰富的线性关系。

## P6. 领先率比较与准确限制

将P8后的Γ用于全物理输入，所得M_phys是Pauli协变可降级扩展，故π_phys优化Ic，记U_phys=Ic(M_phys,π_phys)。令rho0=V_nπ_nV_n†，e_n=n−log₂d_n。

全物理Pauli不可约协变与DPI给
\[
U_{\rm phys}-I_c(M_{\rm phys},\rho_0)
=D(M_{\rm phys}\rho_0\Vert M_{\rm phys}\pi_{\rm phys})
-D(L_{\rm phys}\rho_0\Vert L_{\rm phys}\pi_{\rm phys})\in[0,e_n].
\tag{P10}
\]
因此限制An再按Sn对称化后的π证书，以及原始限制信道的完整容量，都在[U_phys−e_n,U_phys]内。这里不需要Γ本身已Sn协变，不可免费平均Γ的熵目标。

这不是“所有collective旗标都无用”的定理：collective完整物理Pauli旗标仍可能优于product。它说明该Γ子族无法仅靠singlet的个别Pauli零集获得新的领先率优势。更一般的bathΛ与一个全局对称Choi约束，仍保留完整线性关系和量子相容性，不受P8等价一概限制。

P2/P8/P10均经A/E独立核查。验证脚本仅精确检查n2/n4的零集及P4，不能代替上述全n见证证明。
