# 二元自适应平均给出的无辅助 hashing 等号区间

独立研究稿，2026-12-13。本文给出任意量子输入的一段充分条件，以及输入在各个物理比特的某一乘积基中对角时更强的一段充分条件。后者允许任意相关的经典分布、任意混合谱及任意 Z 型校验。所有熵及散度使用 nat，容量和相干信息用 bit。

## 一　两个判据

退极化信道的总非恒等 Pauli 错误概率为 \(p\)。定义
\[
q=p/3,\quad \eta=1-4q,\quad \nu=2\sqrt{(1-p)q}+2q,
\qquad a=(1+\eta)/2,\quad b=(1-\eta)/2,
\]
\[
\lambda(t)=\tfrac12[(1+t)\ln(1+t)+(1-t)\ln(1-t)],\quad
R_h=1-h_2(p)-p\log_2 3 .
\]
\(\lambda(0)=0,\lambda(1)=\ln 2\)。以下均取 \(0<p<1/4\)，零噪声情形直接由无噪容量得到。

**量子判据。** 若
\[
 (1+3\nu)(a^{2/3}+b^{2/3})^3\le 2 ,\tag{A}
\]
则对任意 \(n\) 位输入都有 \(I_c\le nR_h\)，从而 \(Q=R_h\)。判据的上端约为 \(0.0315832758935584\)。这里的主要改进是按照每个坐标的两项数值分别优化调和平均。振幅筛选和 Pauli 展开使用同轮一般证明的办法，下面给出自含推导。

**对角判据。** 假定输入在某个乘积正交基中对角。由协变性可以逐位旋转到计算基。若
\[
 b\ln2+a\ln\left(1+\frac{2\sqrt{(1-p)q}}{a}\right)
 \le\lambda(\eta),\tag{B}
\]
则对任意块长的此类输入均有 \(I_c\le nR_h\)。若 (B) 严格成立，等号只允许完全混合输入。判据的上端约为 \(0.1351577437378117\)。这里先将环境的碰撞上界改进为具有两个相同边缘的耦合优化，再用几何平均的逐位比较，最后保留物理环境中的经典标签。

(A)、(B) 左端均随 \(p\) 严格增加，(A) 的右端固定，(B) 的右端递减，因此都只需一次一维检验。对于 (B)，记 \(v_0=2\sqrt{(1-p)q}/a\)。其随 \(q\) 增大而增大，因为它等于 \(2\sqrt{x(1-x)}\)，其中 \(x=q/a<1/2\)，且 \(\ln(1+v_0)\le\ln2\)。附录脚本给出精确向外的整数区间。

## 二　两个二元平均的共同结构

在均匀立方体上记 \(T_\eta\) 为乘子为 \(\eta\) 的二元独立翻转算子，单坐标的保持和翻转概率分别为 \(a,b\)。设
\[
 G_\eta h=\exp(T_\eta\ln h),\qquad
 J_\eta h=(T_\eta h^{-1})^{-1}.
\]
幂、倒数和指数均逐点计算，范数用均匀概率归一化。固定一种平均 \(U\in\{G,J\}\)。若对单个坐标的每个非负函数 \(f\) 有非负 \(h\) 满足
\[
 T_r f\le U_\eta h,\qquad \|h\|_2\le\|f\|_2,\tag{C}
\]
则 (C) 对任意块长仍然成立，各位的参数可以不同。

证明时可先取严格正函数。两种均值均单调、凹且齐次，故 \(T_{r_j,j}U_{\eta_i,i} \le U_{\eta_i,i}T_{r_j,j}\) 对不同坐标成立。调和平均的凹性可由变分式
\((\sum_j w_j/z_j)^{-1}=\min_{\sum_j w_j c_j=1}\sum_j w_j c_j^2 z_j\)
直接得到。几何平均的凹性可由加权算术几何平均不等式写成线性函数的下确界。对原函数的每条第一坐标切片应用 (C)，得到一个整体函数 \(h_1\) 且二范数不增。余下的 \(T_j\) 可以依次移入 \(U_1\) 右侧再作上界。对 \(h_1\) 的每条第二坐标切片重新选择 \(h_2\)，重复。最终同类的均值在不同坐标上的复合正是联合均值，逐步范数不增。这一论证允许每步的 \(h_i\) 非线性地依赖全部其余坐标。

### 二元调和平均

若
\[
 (1+r^2)(a^{2/3}+b^{2/3})^3\le2 ,\tag{D}
\]
则 (C) 对调和平均成立。由齐次性与坐标交换，只需考虑 \(f_\pm=1\pm s,0\le s\le1\)。令 \(z=rs\)，
\[
 d=\eta\tanh\left(\frac{\operatorname{atanh}\eta}{3}\right).
\]
若 \(z\ge d\)，取
\[
 (h_+,h_-)=(1+z)(a^{2/3}+b^{2/3})(a^{1/3},b^{1/3}).
\]
其正向调和均值恰为 \(1+z\)，而反向调和均值与正向均值的比为 \((1-d)/(1+d)\)，故不小于要求的比值 \((1-z)/(1+z)\)。由 Cauchy 不等式
\[
 \|h\|_2^2=\frac{(a^{2/3}+b^{2/3})^3}2(1+rs)^2
 \le 1+s^2.
\]
若 \(z\le d\)，取 \(h_\pm=(1-z^2)/(1\mp z/\eta)\)，两个方向均精确取等。写 \(x=z^2/\eta^2\)，则
\[
 \frac{\|h\|_2^2-1}{x}
 =\frac{(3-2\eta^2)+(\eta^4-2\eta^2-1)x+\eta^4 x^2}{(1-x)^2}.
\]
右端对 \(x\) 的导数为
\[
 \frac{(1-\eta^2)[5-\eta^2-(3\eta^2+1)x]}{(1-x)^3}\ge0.
\]
因此只需在 \(z=d\) 检验 \(\|h\|_2^2\le1+z^2/r^2\)。此时两种解一致。上一支的 Cauchy 检验对任意 \(s\ge0\) 均成立，包括 \(d/r>1\) 的情形，证毕。\(r=0\) 时直接取常数函数。条件 (D) 对该单点问题也是必要的，因仅要求正向均值达到 \(1+z\) 时，Hölder 给 \(\|h\|_2^2\ge(1+z)^2(a^{2/3}+b^{2/3})^3/2\)。取 \(s=r\) 即得。

### 二元几何平均

若
\[
 \ln(1+r^2)\le\lambda(\eta),\tag{E}
\]
则 (C) 对几何平均成立。仍取 \(f_\pm=1\pm s\)，记 \(z=rs\)，\(u=\operatorname{atanh}z\)，\(d=\eta\operatorname{atanh}(\eta)/2\)。若 \(u\ge d\)，取
\[
 h_\pm=(1+z)e^{-d}\exp\left(\pm\frac{\operatorname{atanh}\eta}2\right).
\]
两方向的几何均值为 \(1+z\) 和 \((1+z)e^{-2d}\ge 1-z\)，且
\[
 \|h\|_2^2=(1+z)^2 e^{-\lambda(\eta)}\le1+s^2.
\]
若 \(u\le d\)，取 \(h_\pm=\sqrt{1-z^2}\,e^{\pm u/\eta}\)，两方向均精确取等。范数界等价于
\[
 \frac{\sinh(u/\eta)}{\sinh u}\le \sqrt{\frac{1+1/r^2}{2}} .
\]
左侧递增，因为 \(x\coth x\) 递增。在 \(u=d\) 处两组解重合，上一支的范数估计对全部 \(s\ge0\) 成立。连续处理零端点即可。必要性同样由只看正向均值并取 \(s=r\) 得到，此时在固定 \(\|h\|_2\) 下 \(h_+^a h_-^b\) 的最大值为 \(e^{\lambda(\eta)/2}\|h\|_2\)。

## 三　调和平均用于非交换量子振幅

以下说明判据 (A) 的全部步骤。将任意 \(m\) 位 Pauli 字记为 \(P_e\)，噪声概率 \(w_e\) 是独立四元概率的乘积。用 \(D=2^m,\tau=\operatorname{Tr}/D\)。对任意同尺寸矩阵族 \(L_e\) 定义
\[
 S=\sum_e\sqrt{w_e}P_e L_e,\qquad
 Z=SS^\dagger,\qquad V=\sum_e L_e L_e^\dagger.
\]
在逐位任选的 Pauli 乘积本征基中，令 \(z,v\) 为 \(Z,V\) 的对角函数。每个 \(P_e\) 把行指标 \(x\) 置换至 \(x\oplus b_e\)，只附带相位。按 \(w_e\) 取样时 \(b_e\) 各位独立且翻转率为 \(b\)。取 \(r=\sqrt{3\nu}\)，条件 (A) 正好给出 (D)。故每个严格正测试 \(f\) 都有正函数 \(h\) 满足 \((T_r f)T_\eta(1/h)\le1\) 及二范数界。对 \(S\) 的每行用加权 Cauchy 得
\[
 z(x)\le T_\eta(1/h)(x)\sum_e h(x\oplus b_e)
 \|L_e(x\oplus b_e,:)\|^2 .
\]
所有概率已留在第一因子。乘 \(T_r f\) 后均匀平均，有
\[
 \langle T_r z,f\rangle\le\langle v,h\rangle\le\|v\|_2\|f\|_2.
\]
故 \(\|T_r z\|_2^2\le\tau V^2\)。各位独立均匀选择 Pauli 轴时，一个非恒等 Pauli 字 \(P\) 的对角保留概率为 \(3^{-|P|}\)，保留下来的字相互 Walsh 正交。于是
\[
 \sum_P\nu^{|P|}|\tau(PZ)|^2
 =\mathbb E_{\rm axes}\|T_r z\|_2^2\le\tau V^2.\tag{F}
\]

对物理退极化信道的环境映射 \(\Phi\)，基准为 \(W=\operatorname{diag}(w_e)\)，其矩阵元为
\[
 [\Phi(Z/D)]_{ef}=\sqrt{w_e w_f}\,\tau(P_f P_e Z).
\]
故 \(\operatorname{Tr}[W^{-1/4}\Phi(Z/D)W^{-1/4}]^2\) 正是 (F) 左端，每个非平凡 Pauli 差分的权重为 \(\nu\)。

固定任意原始 \(n\) 位输入 \(\rho\)，输出记为 \(B,E\)。取其 \(l\) 份复制，记 \(m=nl\)、\(X=D\rho^{\otimes l}\)、\(Y=DB^{\otimes l}\)，以及
\[
 d_B=D(B\Vert I/2^n),\quad s=e^{l(d_B+\varepsilon)},\quad
 Q=\mathbf1_{Y\le sI},\quad \alpha=\tau Y(I-Q)\to0.
\]
最后的收敛来自按 Bob 本征值分布取样的大数律。令
\[
 L_e=\sqrt{w_e}\, QP_e\sqrt X,\quad V=QYQ,\quad S=N^{\otimes m}(Q)\sqrt X.
\]
则 \(\tau V^2\le s\)，且 \(0\le N^{\otimes m}(Q)\le I\) 给
\[
 D^{-1}\|S-\sqrt X\|_{\rm HS}^2\le\tau X(I-N^{\otimes m}(Q))=\alpha .
\]
故 \(Z/D\) 距原复制态的迹范数至多为 \(2\sqrt\alpha\)，\(u=\tau Z\to1\)。归一态的环境输出 \(E'\) 与 \(E^{\otimes l}\) 迹范数趋零。以沙氏 Rényi 二阶散度控制相对熵，再用 (F)，得
\[
 D(E'\Vert W)\le\ln\operatorname{Tr}[W^{-1/4}E'W^{-1/4}]^2
 \le l(d_B+\varepsilon)-2\ln u .
\]
两输出对角都为 \(W\)，故将 \(E'\) 换成 \(E^{\otimes l}\) 的散度差只是熵差。有限维熵连续性和 \(\ln\dim E^{\otimes l}=2nl\ln2\) 给出误差 \(o(l)\)。先除以 \(l\) 取极限，再令 \(\varepsilon\to0\)，得到 \(D(E\Vert W_n)\le d_B\)。根据 \((I_c-nR_h)\ln2=D(E\Vert W_n)-d_B\) 和完全混合态取等，证明 (A)。

## 四　量子及经典的典型化上界

这一节先给不使用 Bob 谱的另一种一般上界，再给对角分布上的更强版本。以下所有算子只作用于固定的 \(n\) 位，取 \(d=2^n\)。记 \(T_\nu^{\rm q}\) 为各位 Bloch 收缩系数为 \(\nu\) 的量子退极化，其在 Pauli 展开中的特征值是 \(\nu^{|P|}\)。由 (F) 左端的恒等式，对任意状态有
\[
 \operatorname{Tr}[W^{-1/4}E W^{-1/4}]^2
 = d\operatorname{Tr}\rho T_\nu^{\rm q}(\rho).
\]
令 \(Y=d\sqrt\rho T_\nu^{\rm q}(\rho)\sqrt\rho\)，其支撑为 \(\rho\) 支撑。则
\[
 D(E\Vert W)\le-D(\rho\Vert Y)\le\ln\operatorname{Tr}Y,\tag{G}
\]
其中对未归一化第二变元规定 \(D(\rho\Vert Y)=\operatorname{Tr}\rho(\ln\rho-\ln Y)\)。

第二步即散度非负性应用于归一化的 \(Y\)。第一步可直接用量子 Stein 引理的可达性。对固定 \(\epsilon>0\) 和 \(l\to\infty\)，存在 \(0\le F_l\le I\) 使
\[
 t_l=\operatorname{Tr}F_l\rho^{\otimes l}\to1,
 \qquad \operatorname{Tr}F_lY^{\otimes l}\le\exp[l(-D(\rho\Vert Y)+\epsilon)] .
\]
这是对 \(Y/\operatorname{Tr}Y\) 应用后再补回归一化因子。取 \(\sigma=\sqrt{\rho^{\otimes l}} F_l\sqrt{\rho^{\otimes l}}\le\rho^{\otimes l}\)。利用量子噪声映射的正性，
\[
 d^l\operatorname{Tr}\sigma(T_\nu^{\rm q})^{\otimes l}(\sigma)
 \le d^l\operatorname{Tr}\sigma[T_\nu^{\rm q}(\rho)]^{\otimes l}
 =\operatorname{Tr}F_lY^{\otimes l}.
\]
对 \(\sigma/t_l\) 以碰撞散度作上界，归一化仅需加 \(-2\ln t_l\)。又 \(\|\sigma/t_l-\rho^{\otimes l}\|_1\le2(1-t_l)\)，故与第三节相同的熵连续性论证给出 (G)。

### 双边典型化与带边缘约束的耦合

若 \(\rho\) 在计算基对角，对应分布 \(P\)，参考分布记为均匀律 \(u\)，取密度 \(f=P/u\)。此时 (G) 给 \(D(E\Vert W)\le\mathbb E_P\ln T_\nu f\)。实际上可以把两个边缘均保留。以下允许每位有不同参数 \(s_i\)，取乘积翻转核 \(T_s\)，并记
\[
 M(x,y)=u(x)T_s(y|x),\quad
 C_s(P)=\min_{Q_X=Q_Y=P} D(Q\Vert M),\qquad
 L_s(P)=2D(P\Vert u)-C_s(P).
\]
若一条经典到量子映射 \(\Phi\) 满足所有输出相对于 \(W=\Phi(u)\) 的交叉熵恒定，且碰撞恒等式
\[
 \operatorname{Tr}[W^{-1/4}\Phi(P)W^{-1/4}]^2
 =\langle f,T_s f\rangle_u
\]
对所有 \(P\) 及其各阶张量版本均成立，则
\[
 D(\Phi(P)\Vert W)\le L_s(P)
 =\max_{Q_X=Q_Y=P}
 \left[\mathbb E_Q\ln\frac{T_s(Y|X)}{u(Y)}-I_Q(X:Y)\right].\tag{H}
\]
恒等式来自展开散度。去掉第二个边缘约束后右侧变成 \(\mathbb E_P\ln T_s f\)，因此 (H) 加强了对角输入上由 (G) 得到的值。\(C_s(P)\) 是有限状态空间上的静态 Schrödinger 桥代价。

证明时取 \(l\) 份，条件到经验分布在 \(P\) 的 \(l^{-1/4}\) 邻域且不离开其支撑的事件，概率 \(t_l\to1\)。两端均限制到此事件。归一化后碰撞恒等式的右端变为
\[
 t_l^{-2}\,\mathbb E_{M^{\otimes l}}
 [\mathbf1_{X\text{ 典型}}\mathbf1_{Y\text{ 典型}} f^{\otimes l}(X) f^{\otimes l}(Y)].
\]
在该事件上乘积密度各至多 \(\exp[l(D(P\Vert u)+o(1))]\)。联合类型至多 \((l+1)^{d^2}\) 个，每个概率至多 \(\exp[-lD(Q\Vert M)]\)，其中 \(Q\) 为该联合类型。由有限维紧性，允许两边缘在上述邻域时最小散度趋向 \(C_s(P)\)。再用第三节的连续性论证，得到 (H)。这里始终固定 \(n\)，因而类型数的代价是次线性的。包含 \(s_i=1\) 的核只须在 \(M\) 的支撑上取类型。

## 五　几何平均比较双边耦合与真实接收端

记 \(T_\zeta\) 为另一独立翻转核。若每位有
\[
 \ln(1+s_i)\le\lambda(\zeta_i),
\]
则对一切 \(P\)
\[
 L_s(P)\le D(T_\zeta P\Vert u).\tag{I}
\]
这里的 \(T_\zeta P\) 表示概率分布的推前。对于完美位 \(s_i=\zeta_i=1\) 允许恒等操作。

先由 (C)、(E) 知对任意实函数 \(g\)，
\[
 \|T_{\sqrt s}e^g\|_2
 =\sup_{v>0,\|v\|_2=1}\langle e^g,T_{\sqrt s}v\rangle_u
 \le\sup_{h>0,\|h\|_2=1}\mathbb E_u[e^g\exp(T_\zeta\ln h)] .
\]
第一步的上确界可以限制到正函数，因为被测试量处处正。两边取两倍对数。左侧等于 \(\ln\mathbb E_M\exp[g(X)+g(Y)]\)。右侧利用 Gibbs 变分公式并先取定分布 \(P\) 后优化 \(h^2\)，得到
\[
 \ln\mathbb E_M\exp[g(X)+g(Y)]
 \le\sup_{P}\{2\mathbb E_Pg-2D(P\Vert u)+D(T_\zeta P\Vert u)\}.\tag{J}
\]
具体地，\(2\mathbb E_PT_\zeta\ln h=\mathbb E_{T_\zeta P}\ln h^2\) 且 \(\mathbb E_u h^2=1\)，故上确界是右边最后一项。

定义 \(F(P)=2D(P\Vert u)-D(T_\zeta P\Vert u)\)。这是连续凸函数，因为 \(D(P\Vert u)-D(T_\zeta P\Vert u)\) 是同一信道下的条件相对熵，亦可由任意混合标签的互信息数据处理验证其凸性。对任意两边缘均为 \(P\) 的 \(Q\)，式 (J) 与 Gibbs 公式给
\[
 D(Q\Vert M)\ge\sup_g\{2\mathbb E_Pg-F^*(2g)\}=F(P),
\]
最后一步是有限维闭凸对偶，\(F\) 在概率单纯形外延为正无穷。两边取 \(Q\) 的下确界即得 (I)。

## 六　保留退极化环境的完美标签

对于计算基输入 \(x\)，互补输出按是否发生比特翻转分成两个正交分支。权重 \(b=2q\) 的分支在 \(X,Y\) 错误标签内给两种正交态，可视为完美传递。权重 \(a=1-2q\) 的分支在 \(I,Z\) 错误标签内给
\[
 |\psi_x\rangle=\sqrt{(1-p)/a}|0\rangle+(-1)^x\sqrt{q/a}|1\rangle.
\]
两分支的标签概率都与输入无关。对任意标签串，所得乘积经典到量子映射每个位置的交叉熵相对均匀输入恒定，碰撞恒等式的乘子在完美位为 1，在另一个分支为
\[
 s_0=2\sqrt{(1-p)q}/a .
\]
可直接以 \(\operatorname{diag}((1-p)/a,q/a)\) 为参考做二阶夹心计算，单位置两个输入标签的 Gram 元为 \(1+s_0(-1)^{x+y}\)。多位元直接相乘。因此按 (H)、(I)，若 \(t_0\in[0,1]\) 满足 \(\lambda(t_0)=\ln(1+s_0)\)，有
\[
 D(E\Vert W)\le \mathbb E_{J}D(T_{\zeta(J)}P\Vert u),
\quad \zeta_i(J)=
 \begin{cases}1,&J_i\text{ 为完美位},\\t_0,&\text{其他} .\end{cases}\tag{K}
\]
完美位独立以概率 \(b\) 出现。

最后，若 \(\lambda(\eta)\ge b\ln2+a\lambda(t_0)\)，则一切 \(x\in[-1,1]\) 有
\[
 \lambda(\eta x)\ge b\lambda(x)+a\lambda(t_0 x).
\]
一种验证是函数 \(y\mapsto \lambda(x\lambda^{-1}(y))\) 递增且凹。其导数在 \(y=\lambda(t)\) 时为 \(|x|\operatorname{atanh}(|x|t)/\operatorname{atanh}t\)，分子与分母展开为正系数幂级数，对应系数比 \(|x|^{2j+2}\) 随阶数下降，故比值递减。应用 Jensen 即得所述结论。若 (B) 严格且 \(x\ne0\)，则严格不等。按其他位输出取条件分布，将 Bob 上每个真实二元翻转依次替换为上述带标签的分支，KL 链式法则保证每一步不会增加散度。故 (K) 的右侧不超过 \(D(B\Vert I/2^n)\)，证毕。若 \(P\ne u\)，取傅里叶非空支撑中任一位置首先替换，其他位置的真实翻转乘子非零，于是该位的条件偏置有正概率不为零。因此当 (B) 严格时，完全混合态是此输入类内唯一最优者。

## 七　已覆盖范围及尚未解决的差距

对于 \(p=0.10\)，(B) 排除任意基于局域乘积正交基对角混合的非稳定子输入，包括整个 Z 型校验族。允许每位使用不同的旋转。这里没有将任意全局酉的共同本征基视为乘积正交基。对于量子输入，(A) 的随机轴步骤有每个非平凡 Pauli 坐标的因子 3。调和平均 (D) 已达到单点测试的极限。即使在对角输入上，(E) 的单点必要条件也说明单凭碰撞典型化和这个几何比较还达不到 \(p_\times\)。进一步改善需要减少轴投影损失，或利用环境完整的谱而非仅二阶量。所有上端是充分判据的上端，不是原容量的实际开启点。
