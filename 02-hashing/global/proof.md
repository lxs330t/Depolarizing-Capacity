# 一般去极化信道在一个非零区间上的精确容量

对单比特退极化信道 \(N\) 取 Pauli 概率 \(w=(1-p,p/3,p/3,p/3)\)，并记
\[
 \eta=1-4p/3,\qquad \nu=2\sqrt{(1-p)p/3}+2p/3,\qquad
 R_h=1-H_2(w),
\]
其中 \(H_2\) 用二底。若 \(0<p<3/4\) 且
\[
 3\nu\le \left(\frac{\eta}{1+\sqrt{1-\eta^2}}\right)^2,\tag{1}
\]
则对任意物理块长 \(n\) 与任意输入 \(\rho\)，
\[
 I_c(\rho,N^{\otimes n})\le nR_h,\qquad Q(N)=R_h .
\]
(1) 左端随噪声增加而增大，右端递减，交点约为 \(p=0.02507805274852\)。\(p=0\) 显然成立。下文的相对熵用 nat，最后一步换算为 bit。

## 1. 二元逆 Jensen 不等式

在二元立方体上，用 \(T_r\) 表示独立比特翻转概率 \((1-r)/2\) 的经典噪声算子。若 \(0\le\kappa\le(1+\sqrt{1-\eta^2})^{-1}\)，对任意严格正的标量函数 \(f\)，
\[
 (T_{\eta\kappa} f)^2\le [T_\eta (T_\kappa f^2)^{-1}]^{-1}.\tag{2}
\]
函数倒数都逐点取。单比特时归一化成 \(f=(1+x,1-x)\)，则 \(T_\kappa f^2=(1+x^2\pm 2\kappa x)\)。在第一点，(2) 化为
\[
 (1+x^2)^2-4\kappa^2 x^2-(1+\eta\kappa x)^2(1+x^2-2\eta\kappa x)\ge0.
\]
左端正好为
\[
 x^2\left[(1-\eta^2\kappa^2)(x-\eta\kappa)^2
 +(1+\eta^2\kappa^2)^2-4\kappa^2\right]\ge0.
\]
第二点取 \(-x\)。令 \(J\) 是逐点取倒数，\(F_i=JT_{\eta,i}J\) 是第 \(i\) 位上的加权调和平均。它单调且凹，例如由
\((\sum p_j/z_j)^{-1}=\min_{\sum p_j a_j=1}\sum p_j z_j a_j^2\)
可见。由于不同位置的翻转与 \(F_i\) 可交换，\(F_iT_{\kappa,j}\ge T_{\kappa,j}F_i\) 对 \(i\ne j\) 成立。故
\[
 JT_\eta J T_\kappa f^2=\Big(\prod_i F_i\Big)\Big(\prod_i T_{\kappa,i}\Big) f^2
 \ge \Big(\prod_i (F_i T_{\kappa,i})\Big) f^2
 \ge (T_{\eta\kappa} f)^2,
\]
最后逐位用单点不等式与单调性。这一步只涉及经典正函数。写 \(G=\sqrt{T_\kappa f^2}\)，再用 Cauchy 得
\[
 (T_{\eta\kappa} f)(x)\,(T_\eta (1/G))(x)\le1.\tag{3}
\]

## 2. 非对易振幅的平方范数传递

取任意 \(m\) 比特，\(D=2^m,\ \tau=\operatorname{Tr}/D\)。Pauli 字 \(P_e\) 均取厄米相位，概率 \(w_e=\prod_j w_{e_j}\)。取任意一族 \(D\times d'\) 复矩阵 \(L_e\)，令
\[
 S=\sum_e\sqrt{w_e}P_e L_e,\quad V=\sum_e L_e L_e^\dagger,\quad Z=SS^\dagger .
\]
对任意逐位选自 \(X,Y,Z\) 的 Pauli 乘积本征基，取 \(z,v\) 为该基中 \(Z,V\) 的对角，基向量由 \(x\in\{0,1\}^m\) 编号。每个 \(P_e\) 以模一相位把 \(x\) 变为 \(x\oplus b_e\)，按 \(w_e\) 取样时 \(b_e\) 各位独立，翻转概率 \(2p/3=(1-\eta)/2\)。对任意 \(f>0\) 及 (3) 中的 \(G\)，在 \(S\) 的第 \(x\) 行上用带权 Cauchy 不等式，
\[
 z(x)\le (T_\eta(1/G))(x)\sum_e G(x\oplus b_e)\|L_e(x\oplus b_e,:)\|_2^2 .
\]
乘上 \(T_{\eta\kappa} f(x)\)，再对 \(x\) 均匀平均。用 (3) 以及每个 \(b_e\) 的平移都是双射，有
\[
 \langle T_{\eta\kappa} z,f\rangle
 =\langle z,T_{\eta\kappa} f\rangle\le\langle v,G\rangle
 \le\|v\|_2\|f\|_2 .
\]
函数范数按均匀概率归一化，且 \(\|G\|_2=\|f\|_2\)。取正函数的对偶上确界得 \(\|T_{\eta\kappa}z\|_2^2\le\|v\|_2^2\le\tau V^2\)。

各位独立均匀选 Pauli 轴。Pauli 字 \(P\) 对角化的概率为 \(3^{-|P|}\)，其余情况下对角为零。被保留的字对应正交的 Walsh 字符。因而
\[
 \sum_P \left(\frac{\eta^2\kappa^2}3\right)^{|P|}|\tau PZ|^2
 =\mathbb E_{\rm axes}\|T_{\eta\kappa} z\|_2^2
 \le \tau V^2.\tag{4}
\]
没有假设 \(Z\) 或 \(V\) 是对角阵，且 \(L_e\) 彼此可任意相关。

## 3. 环境碰撞二次型

对 \(W=\operatorname{diag}(w_e)\)，令 \(\Phi=(N^c)^{\otimes m}\) 为 Pauli 环境。对任意正半定 \(Z\)，环境矩阵元为
\[
 \Phi(Z/D)_{ef}=\sqrt{w_e w_f}\tau(P_f P_e Z).
\]
按字差分组，(1) 及 (4) 给
\[
 \operatorname{Tr}\left[W^{-1/4}\Phi(Z/D)W^{-1/4}\right]^2
 =\sum_P \nu^{|P|}|\tau PZ|^2\le\tau V^2
 \qquad(Z=SS^\dagger).\tag{5}
\]
其中单位置的非零差分系数为 \(\sum_e\sqrt{w_e w_{e+P}}=\nu\)。

## 4. 对真实输入先作独立复制，再按 Bob 的谱平滑

固定任意 \(n,\rho\)。记 \(B=N^{\otimes n}(\rho), E=(N^c)^{\otimes n}(\rho), W_n=\operatorname{diag}(w)^{\otimes n},\pi_n=I/2^n, d_B=D(B\Vert\pi_n)\)。对每个 \(l\) 令 \(m=nl, D=2^m, X=D\rho^{\otimes l}, Y=D B^{\otimes l}\)。对任意 \(\epsilon>0\) 取
\[
 s=e^{l(d_B+\epsilon)},\qquad Q=\mathbf1_{Y\le sI},\qquad
 a=\tau Y(I-Q).
\]
由 Bob 本征值的独立抽样大数律，\(a\to0\)。代入 (4) 的振幅取为
\[
 L_e=\sqrt{w_e}Q P_e\sqrt X,\qquad
 V=QYQ,\quad S=N^{\otimes m}(Q)\sqrt X.
\]
此时 \(\tau V^2\le s\)。又 \(0\le N^{\otimes m}(Q)\le I\) 及自伴性给
\[
 \frac1D\|S-\sqrt X\|_{\rm HS}^2
 \le\tau X[I-N^{\otimes m}(Q)]=a.
\]
所以 \(\|SS^\dagger/D-\rho^{\otimes l}\|_1\le2\sqrt a\)。令 \(u=\tau SS^\dagger\to1\)，\(\widetilde E=\Phi(SS^\dagger/(Du))\)。它与 \(E^{\otimes l}\) 的迹范数距离趋零。由 (5) 与沙氏 Rényi 二阶相对熵上界，
\[
 D(\widetilde E\Vert W_n^{\otimes l})
 \le\ln\operatorname{Tr}\left[(W_n^{\otimes l})^{-1/4}\widetilde E(W_n^{\otimes l})^{-1/4}\right]^2
 \le l(d_B+\epsilon)-2\ln u.
\]
每个归一化物理输入的环境对角均为 \(W_n^{\otimes l}\)，故两环境的相对熵之差仅为熵差。维数为 \(4^{nl}\)，有限维熵连续性给差值 \(o(l)\)，因为 \(n\) 固定。除以 \(l\) 先取极限再令 \(\epsilon\to0\)，得到
\[
 \boxed{D(E\Vert W_n)\le D(B\Vert\pi_n).}
\]
两边之差即 \((I_c-nR_h)\ln 2\)。全混态取等，由相干信息正则化公式得到容量等式。

这套论证在第 2 节通过随机乘积轴保留所有 Pauli 权重，第 4 节的平滑针对同一输入的 Bob 谱进行。独立复制的是任意给定的整块输入，所以不对块内的纠缠作限制。
