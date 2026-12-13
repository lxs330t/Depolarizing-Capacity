# Round 28 独立审查：高阶 parity 的实际价格提取与适用边界

日期：2026-10-24。角色：D，独立审查与反例检验。本文没有证明完整 `G_n` 有效尾界，没有计算新的容量最优值，不声称文献优先权或形式化验证。

本文件的新增推导与 A 的实际浴实现相互核对：一个高阶 parity 约束虽然在小环境边缘及 Bob/环境输出上不可见，却能被作用于一个固定 singlet 模块的真实相干环境切割提取。完整参考系统在此不可省略。结论只覆盖明确构造的实际 parity 族，不覆盖全局优化器。

## D28.1 固定模型与记号

取
\[
\mathcal N_p=\lambda\operatorname{id}+q\mathcal R_2,
\qquad q=4p/3,\quad\lambda=1-q,\quad0<p<1/4,
\]
其中 \(\mathcal R_2(X)=\operatorname{Tr}(X)I_2/2\)。令
\[
K=K_{4,p}=\mathcal N_p^{\otimes4}\operatorname{Ad}_{V_4},
\qquad A_4\cong\mathbb C^2.
\tag{D28.1}
\]
选任意逻辑正交基 \(|0\rangle,|1\rangle\)，并定义
\[
\alpha=I_2/2,\qquad Z=|0\rangle\langle0|-|1\rangle\langle1|,
\qquad v=\alpha Z=Z/2.
\]
用 \(M=2L\) 个四-spin singlet 模块，其中前 \(L\) 个属于第一大块，后 \(L\) 个属于第二大块。定义
\[
\beta_L=\alpha^{\otimes 2L},\qquad
\tau_L=\alpha^{\otimes 2L}+v^{\otimes 2L}
=2^{-2L}(I+Z^{\otimes 2L}).
\tag{D28.2}
\]
\(\tau_L\) 是全局正 parity 子空间上的平坦态，秩 \(2^{2L-1}\)。它与 \(\beta_L\) 的任意少于 \(2L\) 模块的边缘完全相同，且
\[
S(\beta_L)=2L,\quad S(\tau_L)=2L-1,\quad
(\tau_L)_1=(\tau_L)_2=\alpha^{\otimes L},\quad
c(\tau_L)=I(A_1:A_2)=1.
\tag{D28.3}
\]
经模块嵌入后，这些输入属于
\(A_4^{\otimes L}\otimes A_4^{\otimes L}\subseteq A_{4L}\otimes A_{4L}\)，因而是原始全 singlet 问题中的合法输入。这里只选一个合法族，不把大块优化域限制为模块乘积域。

对信道 \(F\)，始终使用输入的完整纯化定义
\[
\ell_F(\rho)=I(R:E),\qquad t_F(\rho)=S(\rho)-2\ell_F(\rho).
\]

## D28.2 同一真实浴中的模块仪器

单物理 qubit 的非最小 Stinespring 等距可写为
\[
U|\psi\rangle
=\sqrt\lambda\,|\psi\rangle_B|\mathrm{id}\rangle_E
+\sqrt q\,|\Phi_2\rangle_{B E_a}|\psi\rangle_{E_b},
\tag{D28.4}
\]
第二项所在环境子空间与第一项正交。环境维数为 \(1+4=5\)。它与原 Pauli 真互补之间只相差固定等距，不是向 Bob 免费提供额外经典信息。

在四个物理位置都落入第二项的浴子空间，概率为
\[
s=q^4=(4p/3)^4.
\tag{D28.5}
\]
该事件的效应为 \(sI_{A_4}\)，Bob 得到固定 \(I_{16}/16\)，环境精确持有原物理输入，故能在 singlet 像上读取逻辑输入。取逻辑
\[
P_\pm=(I\pm X)/2,
\qquad X=|0\rangle\langle1|+|1\rangle\langle0|.
\]
将“全替换且逻辑 X 为 \(+/-\)”记为两个成功结果，余下所有浴子空间记为一次失败。使用相应浴投影，每个保留结果是一个 Kraus 算子，逻辑效应为
\[
M_+=sP_+,\qquad M_-=sP_-,\qquad M_0=(1-s)I.
\tag{D28.6}
\]
这些仪器只作用于一个模块的四个真实环境位置。失败的规范后验输入恰为原输入；失败的规范分支信道 \(K_0\) 是真实后选择后的 CPTP 信道，并保留全部剩余环境。

浴操作仅用于数学分析与支付恒等式，不能解释成原始单向 LOCC 协议拥有环境访问能力。

## D28.3 成功会消去 parity，失败保留输入

由 \(P_\pm ZP_\pm=0\)，在任一模块成功后
\[
P_\pm\tau_LP_\pm=P_\pm\beta_LP_\pm.
\tag{D28.7}
\]
成功概率均为 \(s/2\)，规范后验均为
\[
\eta_\pm=P_\pm\otimes\alpha^{\otimes(2L-1)}.
\tag{D28.8}
\]
这不仅令经典 parity 标签不再可见，而是将同一规范后验输入变成精确的模块乘积态；其全局 parity 约束被非对易滤波消除。失败效应为标量，所以
\(\eta_0(\tau_L)=\tau_L\)、\(\eta_0(\beta_L)=\beta_L\)。

在第一大块依次检查不同模块，第一次成功即停止，或最多检查 \(r\le L\) 次。设
\[
w_r=(1-s)^r.
\tag{D28.9}
\]
两根输入的详细历史分布完全相同：第 \(j\) 次成功且符号为 \(+/-\) 的概率为 \((1-s)^{j-1}s/2\)，全失败的概率为 \(w_r\)。任一成功历史的两个规范后验完全相同，全失败历史的两后验仍分别为 \(\tau_L,\beta_L\)。

## D28.4 相同记录分布不意味着零参考价格

令 \(J\) 为全部详细历史记录，分别在两根输入各自的完整纯化下计算 \(I(R:J)\)。高效仪器的谱恒等式给
\[
I(R:J)_\rho=S(\rho)-\sum_hq_h S(\eta_h(\rho)).
\tag{D28.10}
\]
两根输入的初始熵差为 1；成功历史的后验熵差为 0；全失败历史的熵差为 1。因此
\[
\boxed{I(R:J)_{\beta_L}-I(R:J)_{\tau_L}=1-w_r.}
\tag{D28.11}
\]
这是精确公式，不含极限。两根输入的 \(J\) 分布完全相同，且每次实际触及的模块边缘也相同，但它们的参考敏感价格仍有非零差。

因此，标准“局部状态不可区分”不能直接推出本问题中 \(B_{\mathcal P}\) 或 \(B_{\mathcal W}\) 小。把完整参考去掉后再用数据隐藏图像，会漏掉 (D28.11)。

## D28.5 未触及模块给出显式输出相关误差

对原始单模块 Bob 与完整环境信道 \(K_B=K,K_E=K^c\)，定义
\[
\epsilon_X=\|K_X(v)\|_1,\quad X=B,E.
\tag{D28.12}
\]
两者严格小于 1，且有完全显式的保守界
\[
\epsilon_B\le1-q^4<1,
\qquad\epsilon_E\le\sqrt{1-\lambda^8}<1.
\tag{D28.13}
\]

第一个界来自 Bob 输出中共同的全替换分量 \(q^4 I_{16}/16\)。为证明第二个，令 \(|\psi_i\rangle=V_4|i\rangle\)。互补保真度与交叉算子迹范数的标准等式及 Fuchs--van de Graaf 不等式给
\[
\begin{aligned}
F(K_E(|0\rangle\langle0|),K_E(|1\rangle\langle1|))
&=\|\mathcal N_p^{\otimes4}(|\psi_0\rangle\langle\psi_1|)\|_1\\
&\ge\|\mathcal N_p^{\otimes4}(|\psi_0\rangle\langle\psi_1|)\|_2\\
&\ge\lambda^4.
\end{aligned}
\tag{D28.14}
\]
最后一步按物理 Pauli 权展开：每个权不超过 4 的分量收缩 \(\lambda^{|P|}\ge\lambda^4\)，且原交叉算子的 HS 范数为 1。

全失败历史中，前 \(r\) 个模块经历 \(K_0\)，其余模块经历 \(K\)。记两个大块输出的互信息为
\(I_X^{(r)}\)，其中 \(X=B,E\)；\(r=0\) 表示原始未切割实验。由于 \(K_{0,X}\) 是 CPTP，
\(\|K_{0,X}(v)\|_1\le1\)。由张量积迹范数乘法，parity 输出与其乘积边缘的迹距离不超过
\[
x_X(L,r)=\tfrac12\epsilon_X^{2L-r}.
\tag{D28.15}
\]
这里不是以未知输入谱作分母，也没有假设相对熵反向 DPI。

取每模块统一输出维数 \(d_B=16,d_E=5^4=625\)。各类分支的环境都可置于上述非最小固定空间。令
\[
A_X(L,r)=h_2(x_X(L,r))+2L\log_2(d_X)x_X(L,r).
\tag{D28.16}
\]
输出乘积中心正好是同一两个大块的边缘之积，故互信息等于输出熵缺口。Audenaert 连续性界因此给
\[
\boxed{0\le I_X^{(r)}\le A_X(L,r).}
\tag{D28.17}
\]
可用 (D28.13) 的显式上界替代 (D28.12) 中的实际范数。因为 \(x_X\le1/2\)，右侧对迹距离单调。对 \(r\le L\)，所有 \(A_X(L,r)\) 都以显式指数速度趋零（固定 \(p\)，或预先固定紧参数区间）。

## D28.6 完整价格曲率的精确公式

使用 R27 的
\[
\mathcal P=I(R:J)+2I(R:J|B),\quad
\mathcal W=\mathcal P+I(R:J),\quad
\mathcal L=2\sum_hq_h\ell_{F_h}(\eta_h),\quad
2\ell=\mathcal W+\mathcal L.
\tag{D28.18}
\]
切割只作用于第一大块，第二块为恒等分析仪器。因此针对同一联合输入及其乘积边缘的价格曲率是
\[
B_{\mathcal W}=\mathcal W(\beta_L)-\mathcal W(\tau_L),
\qquad B_{\mathcal L}=\mathcal L(\beta_L)-\mathcal L(\tau_L),
\]
\(B_{\mathcal P}\) 类似。所有局部纯化与联合纯化各自完整保留。

每个成功历史的后验输入跨大块精确乘积，分支信道也跨大块为乘积，所以成功历史对 \(B_{\mathcal L}\) 的贡献为零。全失败历史的输入相关仍为 1。一般不同两侧信道的同输入泄漏恒等式给
\[
\boxed{B_{\mathcal L}=2w_r[1+I_E^{(r)}-I_B^{(r)}].}
\tag{D28.19}
\]
原始完整泄漏曲率为
\[
B_{2\ell}=2[1+I_E^{(0)}-I_B^{(0)}].
\tag{D28.20}
\]
相减，并使用 (D28.11)，得到
\[
\boxed{
B_{\mathcal W}=2(1-w_r)
+2[I_E^{(0)}-I_B^{(0)}]
-2w_r[I_E^{(r)}-I_B^{(r)}],
}
\tag{D28.21}
\]
\[
\boxed{
B_{\mathcal P}=(1-w_r)
+2[I_E^{(0)}-I_B^{(0)}]
-2w_r[I_E^{(r)}-I_B^{(r)}].
}
\tag{D28.22}
\]
定义显式误差
\[
\mathcal E(L,r)=2[A_E(L,0)+A_B(L,0)]
+2w_r[A_E(L,r)+A_B(L,r)].
\tag{D28.23}
\]
则
\[
|B_{\mathcal W}-2(1-w_r)|\le\mathcal E(L,r),\quad
|B_{\mathcal P}-(1-w_r)|\le\mathcal E(L,r),
\]
\[
0\le B_{\mathcal L}\le2w_r[1+A_E(L,r)].
\tag{D28.24}
\]
特别取 \(r=L\)，则
\[
B_{\mathcal W}\to2,\qquad B_{\mathcal P}\to1,
\qquad B_{\mathcal L}\to0.
\tag{D28.25}
\]
这些极限具有上面的显式指数误差。

## D28.7 物理支撑只需有界期望

令 \(T\) 为实际检查模块数。它是参数 \(s\) 的几何停止时间截断于 \(r\)，所以
\[
\mathbb ET=\frac{1-w_r}{s}\le\frac1s,
\qquad \mathbb E|C_h|=4\mathbb ET\le4/s.
\tag{D28.26}
\]
不需要为最深路径的全部 \(4r\) 个物理位置收费。这里触及的子集都是确定前缀；按支撑标签聚合后，效应为标量乘 \(I\)，所以支撑标签 \(S\) 与完整参考精确独立：
\[
I(R:S)=0.
\tag{D28.27}
\]
R27 的可变支撑 \(\mathcal W\) 支付定理因此无需再加标签信息。用其保守包络 \(\widehat C_k\le4k+11\log_2(k+1)\)，得到同一真实历史的成本上界
\[
\boxed{
\mathbb E\widehat C_{|C_h|}
\le\frac{16}{s}+11\log_2(1+4/s).
}
\tag{D28.28}
\]
固定 \(p>0\) 时，右侧不依赖 \(L\)。在紧区间 \(p\in I\Subset(0,1/4)\) 上同样统一有界。这里不优化常数，重点是直接实现的有界期望支撑与确切残余量。

## D28.8 此结果说明什么、没有说明什么

该构造证明：高阶 parity 及低阶边缘相同，不足以否定真实相干切割路线。价格衡量的是相对于完整参考的逻辑约束如何被后选择改变；它不等于只看浴记录分布能否识别两根输入。

它也没有证明 \(G_{4L}\) 的任何新统一上界。对本族
\[
\Xi(\tau_L)=1+2I_E^{(0)}-2I_B^{(0)}\to1,
\]
但净收益仍是
\[
g_{4L}(\tau_L)=\Xi(\tau_L)
-2[a_{4L}-L\,t_K(\alpha)].
\tag{D28.29}
\]
括号中的大块外部亏损没有被本构造计算，可能广延。故正的原始 \(\Xi\) 不能升级为正的 \(G_{4L}\) 证书。

更一般输入具有许多共同约束时，逐个破坏约束可能触及线性数量的实际位置。本文件没有证明约束总数或提取预算可由一个对所有优化器统一有效的资源支付。单个真实历史的常数成本也不能直接跨越不同块长的独立最优根态。

## D28.9 R27 核心证明的独立核对

以下为本次按原始公式重推的范围，而非整份历史材料的形式化认证。

1. **载体补全。** 对纯 \(RXT\) 且 \(R:T\) 独立，链式法则确实给
   \(\ell_{old}-\ell_{new}=I(T:E_X)+\mathcal D_T\ge0\)。结合输入熵差 \(-\log r\) 得到 R27 的精确得分恒等式。对任意相关扩张不能省略独立性。
2. **匹配价格。** 对实际高效仪器的 cq 状态，
   \(I_c(root)=-S(R|B)\)、\(\sum q I_c(branch)=-S(R|BJ)\)，故差为 \(I(R:J|B)\)；再使用输入熵亏损 \(I(R:J)\)，得到 \(t(root)=\sum q t(branch)-\mathcal P\)。
3. **价格凹性。** 把记录复制到完整互补中后，全局纯态为 \(RBJE'\)，这里 \(E'\) 必须包含记录副本。由纯性展开为
   \(I(R:J)=S(J)+S(J|BE')\)、\(I(R:J|B)=S(J|B)+S(J|E')\)。各状态是输入的固定线性像，普通熵与条件熵凹性成立。记录虽在 \(RBJ\) 边缘为经典，在 \(JBE'\) 中仍可有跨记录副本的相干，不能误认为 \(S(J|BE')=0\)。
4. **产品切平面。** 在局部边缘支撑乘积面上，乘积中心忠实；固定 CP 输出在其自身支撑上忠实，相关方向边缘为零。因此产品输出对数分裂与一阶项消去合法，不需要全空间谱地板或局部近最优假设。
5. **可变支撑。** 对支撑标签 \(S=C_h\) 分组后，总效应是该子集上的局部效应。条件于 \(S\) 的后验可由先滤波再测量实现，故 \(I(R:J|S=s)\le |s|\)。必须保留 \(I(R:S)\)；本文件的特殊停止仪器通过标量效应额外证明它为零。

## D28.10 C 的近降解候选界的独立复核

设一般信道 \(F:M_d\to M_b\) 的非归一化 Choi 矩阵满足 \(C\succeq\beta I_{bd}\)、\(\beta>0\)。最小环境维数为 \(bd\)。令 \(\sigma=I_d/d\)，则
\[
F^c(\sigma)\succeq(\beta/d)I_{bd}.
\]
任一纯输入 \(\psi\) 满足 \(F(\psi)\succeq\beta I_b\)，因此环境输出秩恰为 \(b\)。令 \(Q\) 投影到其环境核，秩 \(b(d-1)\)，则
\[
m=\operatorname{Tr}QF^c(\sigma)\ge b(d-1)\beta/d.
\]
对任意 CPTP 降解候选 \(D\)，令 \(\delta=\tfrac12\|F^c-D\circ F\|_\diamond\)。由于 \(F(\sigma)\preceq I_b\)，有
\[
F(\psi)\succeq\beta F(\sigma),
\]
并由测量事件的迹距离界得到
\[
\delta\ge\operatorname{Tr}QD(F\psi)
\ge\beta\operatorname{Tr}QD(F\sigma)
\ge\beta(m-\delta).
\]
故
\[
\boxed{\delta\ge\frac{b(d-1)}d\frac{\beta^2}{1+\beta}.}
\tag{D28.30}
\]
对 \(K_{4,p}\)，\(d=2,b=16,\beta=(2p/3)^4\)，得到 C 报告的
\(\delta_{deg}\ge8\beta^2/(1+\beta)\)。给四-spin 输入填充固定纯 singlet 对后，任意 \(K_n\) 降解候选通过插入固定受噪 Bob 辅助、再丢弃额外环境，会导出同样精度的 \(K_4\) 降解候选。因此该正下界适用于所有偶数 \(n\ge4\)。

该结论是已知 full-rank 纯输出/环境维数障碍的定量版本；不能据此声称排除了所有逐率近似方法或所有带旗标扩张。

## D28.11 操作归约与 dyadic 恒等式检查范围

一般信道有 \(t=I_c-\ell\le I_c\)，可靠量子码的平坦输入满足 \(S=\log d_{code}\)、\(\ell=o(n)\)，因而 \(t=\log d_{code}-o(n)\)。这核对了固定有限泄漏惩罚正则化与量子容量的一般接口。限制到 full singlet 的无损率归约仍依赖原有真实受噪补全定理，本次没有重新证明其全部构造。

给定 \(a_{2N}-2a_N=f_N+G_N\)，有限阶望远镜恒等式为
\[
\frac{a_{2^Jn}}{2^Jn}-\frac{a_n}{n}
=\sum_{j=0}^{J-1}\frac{f_{2^jn}+G_{2^jn}}{2^{j+1}n}.
\tag{D28.31}
\]
各项非负；在继承的极限存在与操作归约成立时，单调极限给原无限尾恒等式。它本身没有提供有效尾部模数。

## D28.12 一个实际有限块的浮点交叉检查

`verify_parity.py` 使用显式四-spin singlet 正交基，逐 Pauli word 构造真实 \(K_{4,p}\) 的 Choi 矩阵，并以
\[
J_{K_0}=\frac{J_K-sI_{32}/16}{1-s}
\]
重构实际失败分支。对 \(p=0.137,L=r=1\) 的真实 \(K_4\otimes K_4\) 输入，直接熵计算得到
\[
B_{\mathcal P}=0.0029499102826620605,
\quad B_{\mathcal W}=0.004063274386563296,
\quad B_{\mathcal L}=1.4546988265572252.
\]
与 (D28.19)--(D28.22) 的误差分别小于 \(9\times10^{-18}\)，且完整分解残差在该次浮点运行中为 0。两分支的迹保持残差均小于 \(4\times10^{-15}\)。这是一次有针对性的诊断，不是区间证书，不是最优值计算，也没有外推小块数值包络。

## D28.13 受保护的 parity：任意固定物理支撑切割的统一障碍

下面不是再选择一个有趣码族计算数值，而是排除一个全称推断：**不存在固定物理支撑预算，能对所有实际合法输入提取固定比例的原始泄漏曲率。** 证明始终保留完整参考和切割后的真实分支。

### D28.13.1 定义：物理 erasure-private 模块

给定整数 \(k\ge1\)，取一个等距
\[
W_k:\mathbb C^2\longrightarrow A_{m_k}
\]
满足对每个物理子集 \(C\subseteq[m_k]\)、\(|C|\le k\)，以及任意其上的算子 \(O_C\)，
\[
\boxed{W_k^\dagger(O_C\otimes I_{\bar C})W_k
=\omega_C(O_C)I_2.}
\tag{D28.32}
\]
这正是任意 \(k\) 个物理位置的 erasure 对逻辑参考完全私密的条件；\(\omega_C\) 是一个正归一化线性泛函。条件不是小范数近似。

这样的 full singlet 模块对任意固定 \(k\) 都存在。一个完全明确的构造是：先用五-qubit 稳定子码，生成元为
\[
XZZXI,\quad IXZZX,\quad XIXZZ,\quad ZXIXZ.
\tag{D28.33}
\]
四个生成元两两对易，X 支持向量线性独立，故共同 \(+1\) 子空间维数为 2。单位置的 X/Z/Y syndrome（依次按四个生成元）为

| 位置 | X | Z | Y |
|---|---|---|---|
| 1 | 0001 | 1010 | 1011 |
| 2 | 1000 | 0101 | 1101 |
| 3 | 1100 | 0010 | 1110 |
| 4 | 0110 | 1001 | 1111 |
| 5 | 0011 | 0100 | 0111 |

它们是全部 15 个不同的非零 syndrome。因此任意 weight 1 或 2 非恒等 Pauli 都被检测，码距离至少为 3。迭代拼接 \(a\) 次，得到一个 \(5^a\)-qubit、维数 2、距离至少 \(3^a\) 的外码。距离的归纳证明：一个低层块若有 syndrome 则整体压缩为 0；否则它在低层码上为标量或逻辑 Pauli，每个非平凡逻辑块需要至少 \(3^{a-1}\) 个错误位置。总重量小于 \(3^a\) 时最多产生两个非平凡顶层逻辑位置，再被五-qubit 码检测。

选 \(3^a>k\)，再把这 \(5^a\) 个外码物理 qubit 各自编码进四-spin 完整 singlet \(A_4\)。得到
\[
m_k=4\cdot5^a.
\tag{D28.34}
\]
物理 weight 不超过 \(k\) 的 Pauli 经内层压缩，成为至多 \(k\) 个外码 qubit 上的算子；外码压缩为标量。Pauli 线性展开给出 (D28.32)。所有输入位于 \(A_4^{\otimes5^a}\subseteq A_{m_k}\)，完整实际退极化噪声没有被替换。

### D28.13.2 所有受预算限制的实际分支都具有标量逻辑效应

令
\[
\widetilde K_k=\mathcal N_p^{\otimes m_k}\operatorname{Ad}_{W_k}.
\]
仍取 \(M=2L\) 个这样的逻辑 qubit 模块和 (D28.2) 的 parity 输入。考虑任意两个大块各自的实际高效环境仪器之积，总物理支撑不超过 \(k\)。测量可在支撑内相干、非对角、跨模块联合，记录可有任意有限多个结果。

把一个支撑内的浴效应通过实际局部 Stinespring 拉回，所得是同一物理支撑上的输入算子。按触及的模块分组、再作 Pauli 线性展开，(D28.32) 给出每个结果的逻辑效应
\[
\boxed{M_h=q_h I_{2^M}.}
\tag{D28.35}
\]
因此所有结果概率与逻辑输入无关，且对两根输入及其任意完整纯化，
\[
\eta_h(\rho)=\rho,\qquad I(R:J)_\rho=0.
\tag{D28.36}
\]
这次不只是记录分布相同；完整参考与记录也精确独立。与 D28.11 的不同，正是 erasure-private 条件额外排除了非对易逻辑滤波。

令 \(r_h\) 为第 \(h\) 分支实际触及的逻辑模块数，则 \(r_h\le k\)。因为 (D28.35) 是标量，在触及模块上的规范分支映射是整个相应逻辑输入面上的 CPTP 信道；未触及的模块仍是原始 \(\widetilde K_k\)。这些结论对任意稀有分支都成立，没有以 \(1/q_h\) 作最坏估计。

### D28.13.3 完整价格曲率仍统一趋零

对原始模块定义
\[
\epsilon_{k,X}=\|\widetilde K_{k,X}(v)\|_1,
\quad X=B,E.
\]
与 D28.13--14 完全同样的推导给
\[
\epsilon_{k,B}\le1-q^{m_k}<1,
\qquad\epsilon_{k,E}\le\sqrt{1-\lambda^{2m_k}}<1.
\tag{D28.37}
\]
取每个模块的统一维数 \(d_{k,B}=2^{m_k},d_{k,E}=4^{m_k}\)。仪器输出环境即使被写入更大的空间，每个单 Kraus 的像仍可等距压缩到原环境维数，故此处无需随结果数扩大环境维数。

对 \(M>k\) 定义
\[
x_{k,X}(M,j)=\tfrac12\epsilon_{k,X}^{M-j},\qquad
A_{k,X}(M,j)=h_2(x_{k,X}(M,j))
+M\log_2d_{k,X}\,x_{k,X}(M,j).
\tag{D28.38}
\]
在任意分支，触及模块上的归一化 CPTP 映射对 Hermitian 算子的迹范数收缩，而剩下至少 \(M-k\) 个模块的缩率相乘，所以
\[
\tfrac12\|\rho_{X,h}^{\tau}-\rho_{X,h}^{\beta}\|_1
\le\tfrac12\epsilon_{k,X}^{M-k},
\qquad 0\le I_{X,h}\le A_{k,X}(M,k).
\tag{D28.39}
\]
产品仪器确保每个分支信道跨两个大块为乘积，因此 \(\rho_{X,h}^{\beta}\) 正好是 \(\rho_{X,h}^{\tau}\) 的两个大块边缘之积。未切割实验同样满足 \(0\le I_X^{(0)}\le A_{k,X}(M,0)\)。

对任一分支，输入熵差始终为 1。故匹配价格中的输入熵差精确消去，直接得到
\[
\boxed{
B_{\mathcal W}=B_{\mathcal P}
=2[I_E^{(0)}-I_B^{(0)}]
-2\sum_hq_h[I_{E,h}-I_{B,h}].
}
\tag{D28.40}
\]
于是对**所有**符合该固定物理预算的产品环境仪器，统一有
\[
\boxed{
0\le B_{\mathcal W}=B_{\mathcal P}
\le 2\sum_{X=B,E}[A_{k,X}(M,0)+A_{k,X}(M,k)]
\longrightarrow0.
}
\tag{D28.41}
\]
左边非负来自实际产品切割的价格曲率正性，右边由上述同输入展开独立控制。与此同时
\[
B_{2\ell}=2[1+I_E^{(0)}-I_B^{(0)}]\longrightarrow2,
\qquad B_{\mathcal L}\longrightarrow2.
\tag{D28.42}
\]
因而任何固定最大物理支撑预算，都不能统一提取所有真实合法输入原始泄漏曲率的一个固定正比例。

**量词与边界。** 对每个固定 \(k\)，先明确选择有限的 \(m_k\)，再令重复数 \(M\to\infty\)。这不是对所有增长 \(k_n\) 的障碍，也不排除具有可控期望支撑、但少量分支会使用超过 \(k\) 个位置的仪器。它更不排除外部局部亏损足以直接支付这些输入：本族的 \(a_{Lm_k}-L t_{\widetilde K_k}(\alpha)\) 尚未在这里认证。结论只否定忽略实际 erasure 隐私与外部亏损的固定支撑全称提取命题。

这一对实际结果给出更精确的图像：**相同的高阶 parity，可以因局部逻辑可访问性不同而廉价提取，也可以对所有给定预算内的切割保持完整参考价格盲性。** 关键约束是实际物理效应在码空间上的压缩，不是相关阶数、记录位数或普通局部状态可区分性。

## D28.14 本轮 B、C 候选证明的独立核查

- B28.1 的 qutrit erasure 例子成立：双用 erasure flags 的边缘熵项相消，\(a_1=a_2=0\)；三-qutrit erasure 码的 \(1-12q^2+8q^3\) 在 \(q=3/10\) 为 \(17/125\)，纯输入填充到四用得分不变。它否定“degradable 就使当前 \(2I_c-S\) 最大值可加”，不否定 ordinary coherent information 的 degradable converse。
- B28.2 的 self-complementary 标签切换例子成立：两输出的标签相干均由另一侧副本消去，分支 \(I_c=p_cS(\sigma_c)-p_{1-c}S(\sigma_{1-c})\)。对 L 的 rank-one 测量和完整纯化给 \(S(\rho)\ge\sum_l p_lS(\sigma_l)\)，因此分支最大值精确为 \(\log d\)。标量效应给 \(I(R:J)=0\)，Bob 可确定 J 给 \(I(R:J|B)=0\)，根纯态仍有平均分支外部亏损 \(\log d\)。该例与本题实际 \(K_n\) 明确分开。
- C28.I1--9 的显式比较态平铺合法，且全域 \(\Xi\le3c\) 由两个实际环境的局部 DPI 给出。输入本身无需在平铺子域内；外部比较域与真实优化域没有混淆。
- C28.I18 的显式 parity 激活条件由原 B21.66 的 \(\chi^2\le q_0^r\) 与 \(7mr\gamma_r\le14mr r_0^{r-1}\) 推出。其最终亏损排除只针对 fixed-background 家族，不是所有 \(G_n\) 优化输入。
- C28.I27--29 的局部任务界成立：成功输入效应秩至多 r 给 \(u_h\le S(\eta)\le\log r\)，失败分支由 R27 支付；根最优恒等式与 \(\mathcal P\ge0\) 得 \(s(a_n-\log r)\le(1-s)C_k\)。多失败结果可逐项求和，或保持一个相干合并的高效失败 Kraus，不能把隐藏非高效记录免费删除。

## D28.15 任务 SDP、稳健传递与完整 singlet 秩障碍的独立核查

1. **A 的实际任务 SDP。** 对 \(X_j\succeq0\)、\(\sum X_j\preceq C\)、\(\operatorname{Tr}_B X_j=sD_j\)、\(s\ge0\)，拉格朗日函数在 \(X_j,s\) 上取上确界的有限性条件确实是 \(Y\succeq0\)、\(Y\succeq I_B\otimes Z_j\)、\(\sum_j\operatorname{Tr}Z_jD_j\ge1\)。取 \(Z_j=zI\)、\(z>1/\dim A\)、\(Y=(z+e)I\) 给严格对偶可行性。秩一部分迹迫使 \(X_j=G_j\otimes|v_j\rangle\langle v_j|\) 也成立。
2. **A 的 sharp 测量 CP 分解。** 若实际 Bob 子信道效应为 \(sD_j\)，且 \(D_j\) 为投影，任意 Kraus 均满足 \(A_{ja}=A_{ja}D_j\)。因此成功部分通过 \(\Delta_D\)；反向用 CP 子信道分解的 Stinespring 环境实现成立。CPTP 信道在所有矩阵上收缩迹范数：对偶为 unital CP 的算子范数收缩。因此 A 的非 Hermitian \(|j\rangle\langle k|\) 上界无需改成 Hermitian 矩阵。
3. **B 的稳健传递。** 对固定效应差 \(\Delta_h\)，完整参考--记录态的精确半迹距离为
   \[
   \epsilon_{\tau_1}=\tfrac12\sum_h\|\sqrt{\tau_1}\Delta_h\sqrt{\tau_1}\|_1
   \le\tfrac12\sum_h\|\Delta_h\|_\infty.
   \]
   这是 Schmidt 纯化展开和参考等距不变性，不需要最小谱或最小分支概率。两根 cq 态具有相同参考边缘。其 Jordan 正负部分归一化后也有相同参考边缘；对一个 m 值经典记录，CMI 的范围为 \([0,\log m]\)，两个 mixture remainder 各在 \([0,h_2]\) 内。所以一次误差 \(\epsilon\log m+(1+\epsilon)h_2(\epsilon/(1+\epsilon))\) 足够，不能无故多付一个参考维数或两倍误差。
4. **B 的单侧条件价格。** 链式法则直接给
   \[
   I(B_2E_2R:H|B_1)-I(R:H|B_1B_2)
   =I(B_2:H|B_1)+I(E_2:H|B_1B_2R)\ge0.
   \]
   这里用 block 2 的 Stinespring 把完整参考 \(A_2R\) 等距写成 \(B_2E_2R\)，没有保留额外 \(A_2\) 副本。由此得到的稳健 \(B_{\mathcal W}\) 下界和局部共同支付接口均成立。
5. **主控的完整 singlet 秩公式。** 对 \(m=n-k\)，完整空间分解为 \(\bigoplus_sM_{m,s}\otimes M_{k,s}\)，局域物理效应压缩为
   \[
   M_D=\bigoplus_s I_{M_{m,s}}\otimes
   \frac{\operatorname{Tr}_{V_s}(\Pi_{k,s}D\Pi_{k,s})}{2s+1}.
   \]
   因而秩公式、\(k<n/2\) 时无非零秩一逻辑效应的结论、\(k=n/2\) 用局域 fully symmetric 投影达到阈值，以及 fixed-k 渐近均成立。已向主控指出的唯一文字条件是：对任意 k 的最小非零秩界，必须写 \(M_D\ne0\)，不能仅写物理 \(D\ne0\)。若 \(k>n/2\)，D 可落在小侧不存在的 spin 扇区而压缩为零。这个修正不影响秩一阈值结论。

本轮交叉审查结果：未发现使当前全局任务归约或 R27 支付定理失效的反例；发现并明确了一项新路线障碍（D28.41），以及一个会造成错误 data-hiding 推断的完整参考效应（D28.11）。所有这些结论均与完整 G 尾界尚未闭合相容。


