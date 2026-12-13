# R19.1　停止删除的精确算子与真实可见的慢模式

本节是独立于熵账目的全块长算子推导。所有信道先作用在完整 singlet 空间 \(A_n=M_{n,0}\)，\(n\ge4\) 为偶数。它刻画的信道保留成功的二粒子 singlet 在原来的 \(n\) 个位置，但抹去整个经典停止记录。因此它不是已经缩短到 \(A_{n-2}\) 的有记录信道，也不是对该有记录信道的免费替换。

## 1　从真实投影到随机换位

令 \(U_{ij}\) 是物理粒子交换在 \(A_n\) 上的限制，
\[
P_{ij}=\frac{I-U_{ij}}2,\qquad Q_{ij}=\frac{I+U_{ij}}2,
\qquad M_n=\binom n2.
\]
自旋算子 \(\mathbf s_i=\boldsymbol\sigma_i/2\) 给出
\[
P_{ij}=\frac14I-\mathbf s_i\cdot\mathbf s_j.
\]
对每个 \(v\in A_n\)，总自旋 \(\sum_i\mathbf s_i\) 消去 \(v\)。故
\[
\sum_{j\ne i}P_{ij}
=\frac{n-1}{4}I-\mathbf s_i\cdot
 \Bigl(\sum_j\mathbf s_j-\mathbf s_i\Bigr)
=\frac{n+2}{4}I.
\tag{R19.1}
\]
求和得到
\[
\sum_{i<j}P_{ij}=\frac{n(n+2)}8I,
\quad \frac1{M_n}\sum_{i<j}U_{ij}
=\frac{n-4}{2(n-1)}I,
\quad \pi_n=\frac{n+2}{4(n-1)}.
\tag{R19.2}
\]
定义随机换位信道
\[
\mathsf T_n(X)=\frac1{M_n}\sum_{i<j}U_{ij}XU_{ij}.
\]
单步成功、失败的非归一化完全正映射分别为
\[
\begin{aligned}
\mathsf S_n^0(X)
&=\frac1{M_n}\sum_{i<j}P_{ij}XP_{ij}
 =\frac{3}{4(n-1)}X+\frac14\mathsf T_n(X),\\
\mathsf F_n^0(X)
&=\frac1{M_n}\sum_{i<j}Q_{ij}XQ_{ij}
 =\frac{2n-5}{4(n-1)}X+\frac14\mathsf T_n(X).
\end{aligned}
\tag{R19.3}
\]
例如展开 \(PXP=(X-UX-XU+UXU)/4\)，再用式（R19.2）即得第一式；第二式同理。它们满足
\[
(\mathsf S_n^0)^*(I)=\pi_n I,\qquad
(\mathsf F_n^0)^*(I)=q_n I,\qquad q_n=1-\pi_n.
\tag{R19.4}
\]
因而 \(\mathsf S_n^0/\pi_n\)、\(\mathsf F_n^0/q_n\) 均为信道。尤其 \(\|\mathsf F_n^0\|_\diamond=q_n<1\)，不依赖输入或参考维数。

## 2　停止过程的 resolvent

先失败 \(k\) 次再成功、最后抹去所有记录，得到
\[
\begin{aligned}
\Phi_n
&=\sum_{k=0}^{\infty}\mathsf S_n^0(\mathsf F_n^0)^k\\
&=\mathsf S_n^0(\mathsf{id}-\mathsf F_n^0)^{-1}\\
&=\bigl[3\mathsf{id}+(n-1)\mathsf T_n\bigr]
 \bigl[(2n+1)\mathsf{id}-(n-1)\mathsf T_n\bigr]^{-1}.
\end{aligned}
\tag{R19.5}
\]
Neumann 级数在 diamond 范数收敛。保留前 \(L\) 项的剩余映射完全正，且伴随作用于 \(I\) 为 \(q_n^LI\)，故剩余 diamond 范数恰为 \(q_n^L\)。因此完整和为保迹完全正映射。

式（R19.3）还表明 
\(\mathsf S_n^0\)、\(\mathsf F_n^0\) 是恒等信道和随机换位信道的非负组合。因而 
\(\Phi_n\) 是物理置换的随机酉混合；这只是抹记录后信道的表示，不允许把所有分支参考系统或停止记录丢出熵比较。

## 3　完整 singlet 上显式的慢模式

令
\[
X_n=P_{12}-\pi_n I.
\]
投影 \(P_{12}\) 的秩为 \(d_{n-2}=\dim A_{n-2}\)，而
\[
d_n=\frac1{n/2+1}\binom n{n/2},\qquad
\frac{d_{n-2}}{d_n}=\pi_n\in(0,1).
\]
故 \(X_n\ne0\)、\(\operatorname{Tr}X_n=0\)。对 \(P_{12}\) 的共轭中，只有恰与 \(\{1,2\}\) 相交一个位置的 \(2(n-2)\) 个换位改变它。因此
\[
\mathsf T_n(P_{12})
=\left(1-\frac{2(n-2)}{M_n}\right)P_{12}
+\frac1{M_n}\sum_{j=3}^n(P_{1j}+P_{2j}).
\]
由式（R19.1），后一个求和为 \((n+2)I/2-2P_{12}\)。代回得
\[
\mathsf T_n(P_{12})
=\left(1-\frac4n\right)P_{12}
+\frac{n+2}{n(n-1)}I,
\quad
\mathsf T_n(X_n)=\left(1-\frac4n\right)X_n.
\tag{R19.6}
\]
把此特征值代入 resolvent，得到
\[
\Phi_n(X_n)=r_nX_n,\qquad
r_n=\frac{n^2-2n+4}{n^2+6n-4}
=1-\frac{8(n-1)}{n^2+6n-4}.
\tag{R19.7}
\]
这给出一个显式慢模式，不需要假定已经求出整个伴随表示的谱隙。

## 4　模式不会被真实退极化噪声消去

固定任意 \(0<p<1/4\)，令 \(\lambda_p=1-4p/3>0\)。物理单 qubit 信道的伴随把每个 Pauli 算子乘以 \(\lambda_p\)。若 \(\widetilde P_{12}\) 为 Bob 物理输出上二粒子 singlet 投影，则
\[
K_{n,p}^*(\widetilde P_{12})
=\lambda_p^2P_{12}+\frac{1-\lambda_p^2}{4}I.
\tag{R19.8}
\]
于是
\[
\operatorname{Tr}\bigl[\widetilde P_{12}K_{n,p}(X_n)\bigr]
=\lambda_p^2\operatorname{Tr}(P_{12}X_n)
=\lambda_p^2d_n\pi_n(1-\pi_n)>0.
\tag{R19.9}
\]
特别地 \(K_{n,p}(X_n)\ne0\)。对 \(0<\varepsilon<1\)，定义合法全秩输入
\[
\tau_\pm=\frac1{d_n}(I\pm\varepsilon X_n).
\]
因为 \(X_n\) 的特征值为 \(1-\pi_n\) 和 \(-\pi_n\)，两输入严格正且归一化。由 \(\Phi_n(I)=I\)，有严格比值
\[
\frac{\|K_{n,p}\Phi_n(\tau_+-\tau_-)\|_1}
{\|K_{n,p}(\tau_+-\tau_-)\|_1}=r_n\longrightarrow1.
\tag{R19.10}
\]
而且它的实际输出振幅不随块长消失。由于输出差为迹零 Hermitian 算子，任意投影 \(\Pi\) 满足 \(\|Y\|_1\ge2|\operatorname{Tr}\Pi Y|\)。取 \(\Pi=\widetilde P_{12}\)，式（R19.9）给出
\[
\|K_{n,p}(\tau_+-\tau_-)\|_1
\ge4\varepsilon\lambda_p^2\pi_n(1-\pi_n)
\ge\frac34\varepsilon\lambda_p^2
>\frac{\varepsilon}{3}.
\tag{R19.11}
\]
最后一式使用 \(0<p<1/4\)，而 \(n\ge4\) 时 \(1/4<\pi_n\le1/2\)。因此这是一个有限可见度的物理慢模式。

因此不存在与 \(n\) 无关的 \(c<1\)，使这个真实域上的停止映射对所有输入的真实噪声输出迹距离都收缩至少 \(c\)。重复 \(k\) 次的比值为 \(r_n^k\)；固定幅度的衰减需要 \(k=\Omega(n)\)。

**范围。** 上述输入没有被证明在固定正噪声下近最优。因此（R19.10）只排除不区分输入、只靠此停止映射统一混合的证明，不否定带近最优性和局部信用的联合增益界，也不否定最终 tight rate。式（R19.11）排除了信号随块长消失的疑虑；迹距离比例是精确等式。
