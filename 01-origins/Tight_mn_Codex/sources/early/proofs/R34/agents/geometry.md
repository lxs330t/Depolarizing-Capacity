# B：共同价格的完整路径几何、无扩展依赖的曲率税与忠实化

日期：2026-10-25。全部信息量用 log₂；BKM 型使用自然对数，因此出现 ln2。以下为第34轮解析研究报告，无优化扫描、不猜尾部幂律。最终 tight m/n 与有效共同小价格仍未闭合。主要新增交付是三个全维数解析工具：共同价格的无辅助维数忠实化；对所有可降级扩展都成立的原信道负曲率税；以及 image-restricted 比较与二元统计实验的精确对应。文献已有的充分性、BKM 单调性与收缩系数框架分别归属，不声称首创。

## B1. 对象、实际模型及同一输入

固定任意 0<p<1/4、偶数 n。A=A_n 为完整 singlet，d=dim A，pi=I/d，K=K_n=N_p^⊗n Ad_V，E=K^c。V:A→BE 是完整实际 Stinespring。选择实际浴等距 J:E→FG，扩展 M=Ktilde:A→BF，补输出 L:A→G，满足 Tr_F M=K、E等距于FG；且有 CPTP D:BF→G 满足 DM=L。

取经不可约S_n群对称化的扩展，使 pi 优化 M 的相干信息，
\[
U=Q(M)=I_c(M,\pi),\qquad
h(\rho)=I(R:F|B)_\rho,
\]
\[
t(\rho)=D(M\rho\Vert M\pi)-D(L\rho\Vert L\pi)\ge0,
\qquad g(\rho)=h(\rho)+t(\rho)=U-I_c(K,\rho).
\tag{B1}
\]
R为各输入的完整纯化，未删除码内参考。所有输出对数限于 Y(pi) 的固定支持；rho的输出支持始终包含于该支持。

M可降级使Ic(M,rho)凹且非负（纯输入Ic=0，再用凹性），因此
\[
0\le t(\rho)=U-I_c(M,\rho)\le U\le\log_2d.
\tag{B2}
\]
对原信道 |Ic(K,rho)|≤S(rho)≤logd，且 h(pi)=U−Ic(K,pi)，所以
\[
0\le h(\pi),g(\rho)\le2\log_2d.
\tag{B3}
\]
后文不以旗标维数或环境维数替换这些界。

## B2. 无辅助维数损失的共同价格忠实化

对任意rho与0<delta<1，令rho_delta=(1−delta)rho+delta pi。对输出映射Y∈{K,E,M,L}，定义二元ensemble的Holevo信息
\[
\chi_Y=S(Y\rho_\delta)-(1-\delta)S(Y\rho)-\delta S(Y\pi),
\qquad0\le\chi_Y\le h_2(\delta).
\tag{B4}
\]
直接分解两个输出熵，得到
\[
I_c(K,\rho_\delta)
=(1-\delta)I_c(K,\rho)+\delta I_c(K,\pi)+\chi_K-\chi_E.
\tag{B5}
\]
因此
\[
\boxed{g(\rho_\delta)=(1-\delta)g(\rho)
+\delta h(\pi)+\chi_E-\chi_K.}
\tag{B6}
\]
特别有
\[
\boxed{g(\rho_\delta)\le(1-\delta)g(\rho)
+2\delta\log_2d+h_2(\delta),\qquad
\rho_\delta\succeq\delta\pi.}
\tag{B7}
\]
还得到绝对差界
\[
|g(\rho_\delta)-g(\rho)|\le2\delta\log_2d+h_2(\delta).
\tag{B8}
\]
证明最后式：B6减g(rho)，使用|h(pi)−g(rho)|≤2logd及|chi_E−chi_K|≤h2。

**同一次操作的额外抵消。** 单独分解两个价格有
\[
t(\rho_\delta)=(1-\delta)t(\rho)-\chi_M+\chi_L
\le(1-\delta)t(\rho),
\tag{B9}
\]
其中chi_M≥chi_L由D的数据处理。另一方面
\[
h(\rho_\delta)=(1-\delta)h(\rho)+\delta h(\pi)
+(\chi_M-\chi_K)+(\chi_E-\chi_L).
\tag{B10}
\]
两个括号均非负，因K由M丢弃F、L由E丢弃F得到。各自上界h2，故仅分开估计会付2h2；B9、B10相加后留下chi_E−chi_K，精确恢复B6，仅付一次h2。

**结论。** 若g_n(rho_n)/n→0，则任意明确delta_n→0都给g_n((1−delta_n)rho_n+delta_n pi_n)/n→0，并有有效增量2delta_n+h2(delta_n)/n，因为logd_n≤n。可以不失率地将候选输入忠实化，最小本征值至少delta_n/d_n。无需截断输入支持、证明未知最优态的谱下界，亦无logdimF价格。此结论不是产生好输入的定理；它只说明好输入存在时，可用显式微扰消除端点支持障碍。

## B3. 完整线性路径与精确积分

取X=omega−pi、rho_s=pi+sX，0≤s<1。对任意输出Y，rho_s≥(1−s)pi使Yrho_s在Ypi支持上忠实。定义自然对数BKM型
\[
\mathcal Q_\sigma(Z)=\int_0^\infty
\operatorname{Tr}[Z(\sigma+uI)^{-1}Z(\sigma+uI)^{-1}]\,du.
\tag{B11}
\]
相对熵二阶微分与迹守恒给
\[
\frac{d^2}{ds^2}D(Y\rho_s\Vert Y\pi)
=\frac1{\ln2}\mathcal Q_{Y\rho_s}(YX),
\quad D(Y\rho_0\Vert Y\pi)=D'(0)=0.
\tag{B12}
\]
Taylor积分余项遂给
\[
D(Y\omega\Vert Y\pi)
=\frac1{\ln2}\int_0^1(1-s)\mathcal Q_{Y\rho_s}(YX)\,ds.
\tag{B13}
\]
若omega不满秩，先取s≤1−delta，然后delta→0；有限维相对熵对固定忠实参考连续，非负积分单调收敛，故反常积分成立。

定义
\[
\mathcal A(s)=\mathcal Q_{M\rho_s}(MX)-\mathcal Q_{L\rho_s}(LX)\ge0,
\]
\[
\mathcal B(s)=\mathcal Q_{M\rho_s}(MX)-\mathcal Q_{K\rho_s}(KX)
+\mathcal Q_{E\rho_s}(EX)-\mathcal Q_{L\rho_s}(LX)\ge0.
\tag{B14}
\]
非负性分别由D:M→L、Tr_F:M→K、Tr_F:E→L的BKM单调性；该单调性也可直接由每个固定基态的相对熵DPI取二阶得到。于是
\[
t(\omega)=\frac1{\ln2}\int_0^1(1-s)\mathcal A(s)ds,
\]
\[
b(\omega):=h(\pi)-h(\omega)
=\frac1{\ln2}\int_0^1(1-s)\mathcal B(s)ds.
\tag{B15}
\]
这要求整条路径，而非只看pi处Hessian。线性输入路径没有物理噪声路径的二阶加速度项，不能将两类参数导数混同。

## B4. 所有可降级扩展都必须支付的原信道负曲率税

令
\[
f(s)=I_c(K,\rho_s),\qquad
\mathcal C(s)=\mathcal Q_{E\rho_s}(EX)-\mathcal Q_{K\rho_s}(KX)
=\ln2\,f''(s).
\tag{B16}
\]
相干信息的输入曲率仅依赖实际K，不依赖J；B14精确满足
\[
\mathcal B(s)=\mathcal A(s)+\mathcal C(s).
\tag{B17}
\]
因A≥0及B≥0，点态必有A≥[−C]_+。定义
\[
\mathcal V_K(\omega)
:=\int_0^1(1-s)[-f''(s)]_+ds
=\frac1{\ln2}\int_0^1(1-s)
[\mathcal Q_{K\rho_s}(KX)-\mathcal Q_{E\rho_s}(EX)]_+ds.
\tag{B18}
\]
则得到
\[
\boxed{t_J(\omega)\ge\mathcal V_K(\omega),\qquad
g_J(\omega)\ge\mathcal V_K(\omega)
\quad\text{对所有对称化可降级扩展J}.}
\tag{B19}
\]
进而
\[
\boxed{U_{\rm deg}(K)\ge I_c(K,\omega)+\mathcal V_K(\omega)
\quad\forall\omega.}
\tag{B20}
\]
量V有限：负部分不超过Q_K/ln2，故V≤D(Komega||Kpi)≤D(omega||pi)≤logd。也可用|f''|≤(Q_K+Q_E)/ln2与B13证明绝对可积。

这是实质性必要条件：若一个输入族的V_Kn(omega_n)为Omega(n)，则不论如何选择可降级浴分裂，该输入都不可能有共同次线性价格。本轮未证明任何实际近最优输入族的V有这种规模，也未证明其为o(n)。不能把B19当作原Gamma或R的上界。

### B4a. 标量层面的下界恰好可达，但不保证CP可实现

为了精确识别B19还缺什么，考虑只有一条路径f(s)的抽象问题。假设f'(0)=0、f(1)≥0，f''按上述加权可积。令a(s)=[−f''(s)]_+、b(s)=[f''(s)]_+，定义
\[
t_*(s)=\int_0^s(s-u)a(u)du,
\]
\[
h_*(s)=\int_0^1(1-u)b(u)du-\int_0^s(s-u)b(u)du,
\quad U_*=f(1)+\mathcal V_K(\omega).
\tag{B21}
\]
则t_*≥0、t_*凸，h_*≥0、h_*凹，二者在0处一阶导数为0；且h_*(1)=0、t_*(1)=V。由Taylor公式与f'(0)=0，
\[
f(s)=U_*-h_*(s)-t_*(s),\qquad
U_*-t_*(s)\ge f(1)\ge0.
\tag{B22}
\]
后一不等式使用t_*随s单调、t_*(s)≤t_*(1)=V。于是仅依据沿路径h凹、扩展Ic凹及非负这些标量条件，端点共同价格的最小值正好是V。

但B21的正负曲率分解未必来自任何同一个物理J和CPTP降级器；对不同路径分别作正部分，也不保证同一多方向算子核和同一通道可实现。实际full-Choi混态输入h>0还已排除某些h_*(1)=0的精确实现。因此这不是构造性容量证书，反而隔离出剩余的全局CP相容要求。

### B4b. 有界二元混合余项不能控制曲率税

任何信道的线性混合路径都有
\[
|f(s)-[(1-s)f(0)+sf(1)]|\le h_2(s).
\tag{B23}
\]
这由B5只换混合权重得到，不能推出V=O(1)。一个真正信道的反例：取d维擦除信道Er，擦除概率r<1/2，其Ic(Er,rho)=(1−2r)S(rho)。取pi_d到pure omega的路径，则f''≤0、f'(0)=0、f(1)=0，所以
\[
\mathcal V_{\mathrm{Er}}(\omega)
=f(0)-f(1)=(1-2r)\log_2d.
\tag{B24}
\]
同时B23仍成立，余项至多1bit。d=2^n时V线性增长。这个反例只否定“二元混合余项有界⇒曲率税有界”的一般推理，非实际singlet模型反例。

## B5. Image-restricted 比较的二元统计实验字典

固定pi参考，并假设M包含实际单射K，故rho≠pi时D(Mrho||Mpi)>0。定义仅在真实输出像上优化的收缩系数
\[
\eta_{M\to L}(\pi)
=\sup_{\rho\ne\pi}
\frac{D(L\rho\Vert L\pi)}{D(M\rho\Vert M\pi)}\le1.
\tag{B25}
\]
它一般不同于降级器D在所有BF输入上的普通或完全收缩系数。

**命题。** 对所有有限输入ensemble且平均态pi，有
\[
\boxed{\eta_{M\to L}(\pi)
=\sup_{\{p_z,\rho_z\}:\sum p_z\rho_z=\pi}
\frac{I(Z:G)}{I(Z:BF)},}
\tag{B26}
\]
且右侧上确界可只取二元经典Z。

证明上界：固定平均pi时I(Z:Y)=sum_z p_z D(Yrho_z||Ypi)，逐项用B25。证明下界：固定任意rho，取足够小epsilon>0，使
\[
\sigma_\epsilon=\frac{\pi-\epsilon\rho}{1-\epsilon}\succeq0,
\quad\pi=\epsilon\rho+(1-\epsilon)\sigma_\epsilon.
\tag{B27}
\]
在固定输出支持上，Ysigma_epsilon=Ypi+O(epsilon)，其D=O(epsilon²)，故该二元ensemble的I(Z:Y)=epsilon D(Yrho||Ypi)+O(epsilon²)。比值取epsilon→0逼近任意B25比值。忠实pi保证sigma_epsilon合法，没有选用rho谱下界。

类似地，令C是b(rho)≤C t(rho)的最小常数（若t=0但b>0则C=+infinity）。B15与输出Holevo分解给
\[
C=\sup_{\substack{\mathrm{binary}\ Z,\ \bar\rho=\pi}}
\frac{\chi_M-\chi_K+\chi_E-\chi_L}{\chi_M-\chi_L},
\tag{B28}
\]
所有分母正且有限；零分母正分子按infinity处理，B27极限也恢复该情形。证明逐项平均b、t及二元稀有分支同B26。每个chi均来自同一个ensemble，不可分别换优化器。

如果C为n无关常数，就有g(rho)≥h(pi)/max(1,C)，这是该扩展族的障碍。若要共同小价格且h(pi)=Omega(n)，需要沿实际输入族破除此统一比较；仅证明eta接近1不够，还须b达到h(pi)−o(n)。

### B5a. 为何不能直接调用新的全条件收缩定理

读取Hirche–George–Nuradha–Wilde2608.27171v1§2–4，其conditional coefficient定义为
\[
\eta_D^\Delta(\mathcal N)
=\sup_{R,\rho,\sigma}
\frac{D((\mathrm{id}\otimes\mathcal N)\rho\Vert(\mathrm{id}\otimes\mathcal N)\sigma)-D(\rho_R\Vert\sigma_R)}
{D(\rho\Vert\sigma)-D(\rho_R\Vert\sigma_R)}.
\tag{B29}
\]
其CMI对应是sup I(C:B|R)/I(C:A|R)，可取二元classical C；某些固定产品参考的stabilized conditional版本精确tensorize。它不是任意不同物理输出的signed差，也不自动约束B28。

A路controlled-Pauli降级器D=Tr_B Ad_Ucontrol本身具有eta_D=1：任取固定B态及两个正交旗标基态|Q>,|Q'>，D完美保留旗标区别。实际扩展M_C的F边缘却恒为sum_P wP|phiP><phiP|，不随输入rho改变；上述测试不在所需真实输出像中。这说明使用不受限收缩系数可能给平凡值，需明确保留B25的输出像约束。本文不把论文的全条件tensorization当成已证明的actual image-restricted tensorization。

## B6. 对A路实际候选与后续证明的接口

A路给出的加权旗标/controlled-Pauli降级器提供真正物理M、L，而非抽象正核。B7允许先把任意好候选输入忠实化，B13–B20要求在整个合法路径检验价格；B25–B28提供同ensemble的相对熵/统计实验对照。

目前还没有对该候选Γ或一般J证明：t_n=o(n)同时b_n≥h_n(pi_n)−o(n)。不受限的D收缩、局部Hessian、形式曲率正负分解都不足以填补全局CP相容与真实加权结构的缺口。若某候选只产生固定物理位点乘积扩展，先前O(logn)限制已经说明它不能改变已有每位点证书松弛，应及时更换。

本文件全部结果均不要求p=1/5、固定码型或数值包络；它们是一般全维数解析工具与方法筛选条件，不宣称原率有新的认证数值。

## B7. 与平坦输入规约连接后的两值谱结构

C路若已从共同价格好的输入抽取平坦态P/r（r=rankP）且只付o(n)价格，B7可进一步将其忠实化为
\[
\omega_\delta=(1-\delta)P/r+\delta\pi,
\quad\operatorname{spec}(\omega_\delta)
=\{(1-\delta)/r+\delta/d\text{ on }P,\ \delta/d\text{ on }P^\perp\}.
\tag{B30}
\]
因此可把未知输入谱控制为两个明确本征值，代价至多2delta logd+h2(delta)。这不消除未知投影P的方向，也不提供新的低价格输入。

先看未平滑P/r。对rho_s=(1−s)pi+sP/r，原实际补信道的满Choi Gram嵌入（第32轮已证）给固定酉/等距U，使eta_pi=Epi且
\[
\eta_\pi^{-1/2}E\rho_s\eta_\pi^{-1/2}
=U(I_B\otimes d\rho_s)U^\dagger
=a_sQ_P+b_s(I-Q_P),
\]
\[
Q_P=U(I_B\otimes P)U^\dagger,
\quad a_s=1-s+sd/r,\quad b_s=1-s.
\tag{B31}
\]
所有环境逆限于固定真实支持；Q_P为rank(br)投影。原环境态因此恰为
\[
E\rho_s=\eta_\pi^{1/2}[a_sQ_P+b_s(I-Q_P)]\eta_\pi^{1/2}.
\tag{B32}
\]
相对密度只有两个本征值，不意味着环境密度本身只有两个本征值：一般[eta_pi,Q_P]≠0。真实Umegaki熵、BKM积分与模相容性仍由这个非对易正算子对决定。若只把B31代入maximalf/BS散度，将丢掉正的BS–Umegaki差，不能得到实际价格。

具体地，令Delta_P=widehatD(E(P/r)||eta_pi)−D(E(P/r)||eta_pi)≥0。第32轮maximal散度保持给widehatD=log(d/r)，于是精确有
\[
\boxed{g_J(P/r)=h_J(\pi)-\log_2(d/r)
+D(K(P/r)\Vert K\pi)+\Delta_P.}
\tag{B33}
\]
这把真实输入谱、Bob区分损失和环境模非对易损失分开；Delta_P的规模尚未知。该式仍等价于原价格，未把未知损失改名当成上界。它的作用是指出完整加权核/表示论要控制的算子对，而非再引入任意CV近似或数值包络。

### B7a. 实际单射性排除任何非平凡P的精确经典化

在B31的pi参考，L=UG^(1/2)为Gram因子的极分解，G=L†L=C_K^T；于是eta_pi=UGU†/d。若非平凡P满足[eta_pi,Q_P]=0，就有[G,I_B⊗P]=0，等价于[C_K,I_B⊗P^T]=0。按标准Choi矩阵单位展开，
\[
[C_K,I_B\otimes P^T]=-J(K\circ\operatorname{ad}_P),
\qquad\operatorname{ad}_P(X)=PX-XP.
\tag{B34}
\]
所以K([P,X])=0对所有X成立。实际K=Np^n AdV单射，故[P,X]=0对所有X，迫P=0或I，与非平凡性矛盾。

该结论还可量化为Hilbert–Schmidt下界。物理Np^n在Pauli权重w上的特征值lambda^w，故对任意输入矩阵X，||KX||₂≥lambda^n||X||₂。Choi的HS范数与超算子矩阵的HS范数相同，因此
\[
\boxed{\|[\eta_\pi,Q_P]\|_2
\ge\frac{\lambda^n}{d}\sqrt{2r(d-r)}>0\quad(0<r<d).}
\tag{B35}
\]
证明：将B34对任意HS正交矩阵单位Eij求平方范数，使用sum_ij||[P,Eij]||₂²=2r(d−r)，再除以d。这个正下界可能指数弱，不推出BS差或共同价格的广延下界。它排除的是“平坦输入有两值相对谱，故实际环境态可精确经典化”的捷径；近似模控制仍需独立证明。

## B8. 一手来源与读取范围

- Junge–Renner–Sutter–Wilde–Winter, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, [1509.07127v3](https://arxiv.org/pdf/1509.07127)：读取§1相对熵充分性、Petz与恢复余项；不以rate-small损失推绝对迹距离small。
- Hiai–Ruskai,*Contraction coefficients for noisy quantum channels*,[1508.03551v1](https://arxiv.org/html/1508.03551v1)：读取§1–2、§7.1的BKM/相对熵系数关系与定义；B11–B20在本文件自证。
- Hirche–George–Nuradha–Wilde,*Conditional contraction coefficients and their applications to quantum networks*,[2608.27171v1](https://arxiv.org/html/2608.27171v1)：读取§2定义、§3.1/3.5/3.6、§4的条件/完全/稳定化差别；未把不匹配的tensorization升级到本问题。
- Han–Li,*Convergence Analysis of the Quantum Blahut-Arimoto Algorithm and the Contraction Coefficient of Qubit Amplitude-Damping Channels*,[2610.29373v1](https://arxiv.org/html/2610.29373v1)：读取§2.2、§3.1；其算法结论需要injective degradable、严格降级收缩与忠实优化器。原K_n非降级，故不能直接应用。对扩展的严格收缩可以提高凹优化稳定性，但也可能使B28的共同价格目标更难，方向必须区分。

B7、B19–22已发E路独立审核，E确认公式、方向、加权积分和formal-CP边界正确。尚未经外部同行评议；不声称文献优先权。
