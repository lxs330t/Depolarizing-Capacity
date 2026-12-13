# E：第34轮独立核查与解析筛选

日期：2026-10-25，Asia/Shanghai。全部信息使用log₂，BKM使用自然对数时显式除ln2。本文区分已有定理、本轮自证的模型/方法推论和未闭合项。没有数值优化扫描、低阶包络或尾幂猜测；不声称文献优先权。

## E1. 对象与审核范围

固定任意0<p<1/4，偶数n≥2。A_n为完整n-spin singlet，d_n=Catalan(n/2)，K_n=N_p^⊗n Ad_Vn，E_n=K_n^c为完整实际补信道。对浴等距J:E→FG，记M=Ktilde_J:A→BF、L=M^c:A→G，原K=Tr_F M。若存在CPTPD:BF→G使DM=L，M可降级。经实际S_n不可约协变对称化后pi=I_A/d优化M的Ic，U=Q(M)=Ic(M,pi)。

\[
h(\rho)=I(R:F|B)_\rho,\qquad
t(\rho)=D(M\rho\Vert M\pi)-D(L\rho\Vert L\pi),\qquad
g(\rho)=h(\rho)+t(\rho)=U-I_c(K,\rho)\ge0.
\tag{E34.1}
\]

固定J时g只把Ic的原输入优化减去一个常数。全局common-price目标并没有因符号分拆而自动简化。以下检查可用接口以及容易误读的地方。

## E2. 全路径BKM恒等式：通过

取X=omega−pi，rho_s=pi+sX，0≤s<1。任意输出映射Y都有Yrho_s≥(1−s)Ypi，所以固定输出支持内部忠实；不要求omega本身满秩。令

\[
Q_\sigma(Z)=\operatorname{Tr}\bigl[Z\,D\log(\sigma)[Z]\bigr]
=\int_0^\infty\operatorname{Tr}[Z(\sigma+uI)^{-1}Z(\sigma+uI)^{-1}]\,du.
\tag{E34.2}
\]

F_Y(s)=D(Yrho_s||Ypi)满足F_Y(0)=F_Y'(0)=0，因为TrYX=0，且F_Y''=Q_(Yrho_s)(YX)/ln2。Taylor积分余项给

\[
D(Y\omega\Vert Y\pi)=\frac1{\ln2}\int_0^1(1-s)Q_{Y\rho_s}(YX)\,ds.
\tag{E34.3}
\]

若端点有零谱，先积分到r<1，再令r↑1；相对熵相对于固定忠实参考在有限维连续，给对应反常积分。各Q正项本身有有限加权积分，故差项无需非法交换不绝对收敛积分。

降级D给Q_M(MX)−Q_L(LX)≥0；两次实际部分迹给(Q_M−Q_K)+(Q_E−Q_L)≥0。因此共同合同的A_s、B_s积分及方向全部正确。因为输入路径线性、所有输出线性，此处没有噪声参数二阶演化中的额外加速度项。

只检查s=0的Hessian不能控制E34.3。特别是输入端点开秩、输出条件数变化和整个积分权重都不能省略。

## E3. 筛选不等式的方向：通过

若某固定候选族对全部rho满足h(pi)−h(rho)≤C t(rho)，C≥0，则

\[
h(\pi)\le h(\rho)+Ct(\rho)
\le\max\{1,C\}[h(\rho)+t(\rho)],
\]
\[
\boxed{g(\rho)\ge h(\pi)/\max\{1,C\}.}
\tag{E34.4}
\]

如果h(pi)≥cn且C不随n增长，该族有广延间隙。证明这种统一强比较会排除候选，不会给所需上界。若允许加性r_n，右侧改为[h(pi)−r_n]_+/max{1,C}。

实际h4(p)>1时，U≥0与Ic(K_n,pi_n)≤n[1−h4(p)]+Ologn给

\[
h(\pi_n)=U-I_c(K_n,\pi_n)
\ge n[h_4(p)-1]-O(\log n).
\tag{E34.5}
\]

这只证明原始pi价格大，不能证明最优g大；边界p=1/4的自补扩展可以t恒0而h下降到0，显示必须允许高度非对称的损失结构。

## E4. 无界块长子序列已经足够：通过

继承Round31–32接口。若可计算偶数n_j→∞、明确完整容量上证书U_j和明确输入omega_j满足

\[
U_j-I_c(K_{n_j},\omega_j)\le\epsilon_j,
\quad \epsilon_j/n_j\to0\text{具有可计算模数},
\tag{E34.6}
\]

则对任意k≥1，

\[
R-a_{kn_j}/(kn_j)
\le\epsilon_j/n_j+E_F(n_j)+15/\sqrt k+1/(kn_j).
\tag{E34.7}
\]

先按目标误差选j，再选k，给有效操作率认证。无需先证明每个偶数n同一个形式，也无需全扩展族统一维数上界。每个构造的辅助空间和全部参数必须有限、可描述；固定J的模拟器SDP不能被误称为全局J优化已解决。

## E5. 恢复定理的率级局限

从h_n/n→0或t_n/n→0不能推出h_n→0、t_n→0。若h_n=sqrt(n)，Fawzi–Renner的平方fidelity下界2^(−h_n)仍趋零。类似地，DPI损失t控制一对边缘态的恢复，不是完整R放大的通道恢复。精确t=0时Petz充分性适用于{M rho,M pi}两态，不允许据此让环境恢复未知码内量子参考。

这些点依赖标准恢复定理；本文仅说明逻辑量词和尺度，不把恢复下界当小价格上界。

## E6. 不可约协变HP映射：diamond恰等于归一化Choi迹范数

此结论由D路发现，E独立证明并已通知root。设Delta:M_d→M_e Hermiticity-preserving，满足

\[
\Delta(U_g XU_g^\dagger)=W_g\Delta(X)W_g^\dagger,
\tag{E34.8}
\]

其中有限群的输入表示U不可约、输出W酉。令未归一化Choi为J_Delta。Choi变换规则给[J_Delta,bar(U_g)⊗W_g]=0，故|J_Delta|同样不变。部分迹后由Schur引理

\[
\operatorname{Tr}_{\rm out}|J_\Delta|
=\frac{\|J_\Delta\|_1}{d}I_A.
\tag{E34.9}
\]

HP diamond SDP的对偶允许Z≥J_Delta且Z≥−J_Delta，目标||Tr_outZ||∞；Z=|J_Delta|可行。因此diamond≤||J_Delta||1/d。反向用归一化最大纠缠态直接测试得到≥同值，所以

\[
\boxed{\|\Delta\|_\diamond
=\|(\mathrm{id}\otimes\Delta)(\Phi_d)\|_1
=\|J_\Delta\|_1/d.}
\tag{E34.10}
\]

对本题协变M:A_n→BF和L:A_n→G，任意模拟器D可群平均为

\[
\overline D(Y)=|S_n|^{-1}\sum_g W_G(g)^\dagger
D(W_{BF}(g)YW_{BF}(g)^\dagger)W_G(g).
\tag{E34.11}
\]

直接换群变量证overlineD协变；L−overlineD M是L−DM的输入/输出共轭平均。因此归一化Choi迹误差与diamond误差均不增加。平均后Delta=L−overlineD M满足E34.8，故

\[
\boxed{\inf_D\|L-DM\|_\diamond
=\inf_D\|(\mathrm{id}_R\otimes[L-DM])(\Phi_d)\|_1.}
\tag{E34.12}
\]

必须保留“共同输出表示”和输入不可约两个条件；一般Choi误差没有这个等式。仅在一个低秩码输入上模拟也不够。精确或近似covariance本身的误差不能免费删除。

E34.12应用到原实际K_n也给e_pi(K_n)=epsilon_deg(K_n)。故Round33状态检验恢复下界在pi处可加强为

\[
h_J(\pi_n)\ge-\log_2(1-\epsilon_{\rm deg}(K_n)^2/16).
\tag{E34.13}
\]

这是维数无关的正必要价格，但仍通常仅O(1)，并非广延下界或有效尾上界。它不反驳h/n→0。

## E7. 非正交Pauli旗标的条件秩筛选

设物理Pauli旗标J|P>=|phi_P>_F|P>_G，r=dimspan{phi_P}，H_PQ=<phi_Q|phi_P>。原E(pi)的秩为bd。对任意PSD矩阵A,H且H_ii>0，

\[
\operatorname{rank}(A\circ H)\ge\operatorname{rank}A.
\tag{E34.14}
\]

证明：写A,H为向量a_i、h_i的Gram矩阵；Hadamard积是a_i⊗h_i的Gram。选择线性泛函f使f(h_i)≠0对有限全部i成立（有限个真超平面之外存在选择）。线性映射I⊗f把张量向量映为非零倍数a_i，故span维数不下降到rankA以下。

于是rankL(pi)=rank[H∘E(pi)]≥bd。若某纯输入psi使M(psi)在B⊗F上满秩br，则M(psi)≥tM(pi)对某t>0成立；精确降级要求L(psi)≥tL(pi)。另一方面pureinput的BFG态纯，所以rankL(psi)=rankM(psi)=br。得到

\[
\boxed{\text{若 }r<d\text{ 且某纯输入的BF输出满秩，则该旗标扩展不可降级。}}
\tag{E34.15}
\]

这不是所有小维数旗标的no-go：某些结构化扩展的每个纯输入输出始终秩亏。不能未经证明宣称generic/fullrank，也不能把r<d独自当不可行判据。本条件可在候选明确时精确排除，不需要数值包络。

## E8. C路平坦输入正规形：独立审核通过

令固定可降级扩展的U≤logd≤n，g(rho)=U−Ic(K,rho)≥0，且g≤2n。对任意ensemble rho=sum p_xrho_x，

\[
\sum_xp_xg(\rho_x)=g(\rho)+\chi_B-\chi_E\le g(\rho)+H(p).
\tag{E34.16}
\]

取delta=n^(-2)。丢弃输入谱中小于delta/d的特征值，总质量t≤delta。高谱归一化态rho_hi满足

\[
g(\rho_{\rm hi})\le\frac{g(\rho)+h_2(\delta)}{1-\delta}.
\tag{E34.17}
\]

因为低谱分支g≥0，E34.16的两分支式给(1−t)g_hi≤g(rho)+h2(t)。对n≥2，delta≤1/4，h2(t)≤h2(delta)成立。

剩余归一化特征值≥delta/d，log₂谱范围≤n+2log₂n。以Delta=n^-2为log宽分箱，箱数

\[
L\le\lceil n^2(n+2\log_2n)\rceil+1.
\tag{E34.18}
\]

E34.16给某个箱归一化态rho_x满足g(rho_x)≤g(rho_hi)+log₂L。箱内谱比≤2^Delta，故距平坦P/rankP的半迹距v≤(2^Delta−1)/2。实际Bob/最小bath的log维数和≤3n，分别应用熵连续性给

\[
g(P/\operatorname{rank}P)\le g(\rho_x)+3nv+2h_2(v).
\tag{E34.19}
\]

因此同一个扩展下存在精确平坦输入omega_flat满足

\[
\boxed{g(\omega_{\rm flat})\le g(\rho)+B_n,\quad
B_n=\frac{2n\delta+h_2(\delta)}{1-\delta}+\log_2L+3nv+2h_2(v)=O(\log n).}
\tag{E34.20}
\]

价格分量h,t均非负，故和的控制同时控制二者。此正规形不依赖扩展维数，因为只对原实际K的两个熵使用连续性。它不找出最优P，不把全部投影几何归为某类特殊码，也不授权对低秩/小块枚举。C路负责最终独立书面证明。

## E9. 一手文献读取与范围

- Watrous, *Simpler semidefinite programs for completely bounded norms*, https://arxiv.org/pdf/1207.5726 ：核查HP diamond SDP对偶所用规范；E34.8–12按协变直接自证，不作优先权声明。
- Junge et al., *Universal recovery maps and approximate sufficiency of quantum relative entropy*, https://arxiv.org/pdf/1509.07127 ：读取引言的充分性/Petz及恢复定理范围。率小不等于迹误差小是本轮逻辑检查。
- Smith–Smolin, *Additive extensions of a quantum channel*, https://arxiv.org/pdf/0712.2471 ：读取§II Theorem3及§III，核查全可降级扩展覆盖privatecapacity；不把Q₂障碍扩大到全部扩展。
- Mori等通道兼容性论文和quantum channel marginal问题只用于检索潜在结构；未导入未全文核查的定理，也不把一般Choi边缘相容性当作degradability充分性。

## E10. 根主控的反降级浴压缩/线性锚证书：审核通过

任意J:E→FG的剩余浴通道L=Lambda E，Lambda=Tr_F AdJ。M=L^c精确可降级，当且仅当L反降级。反过来任意CPTPLambda都可Stinespring实现J，因此没有扩大浴分裂的物理可行域。不可约输入对称化给

\[
\boxed{U_{\rm deg}(K)=\inf_{\Lambda:\Lambda E\ \rm anti}S(R|G)_{(\mathrm{id}_R\otimes\Lambda)\Omega_{RE}}.}
\tag{E34.21}
\]

L反降级当且仅当其归一化Choi tau_RG可对称扩展为Theta_RGG'。必要性：从L的Stinespring环境经反降级器复制一个G'边缘，再交换平均。充分性：忠实R边缘pi使Theta定义A→GG'广播channel，其一边缘L；L的完整补环境包含G'及广播的其余环境，丢弃后可产生同一L，故L反降级。

固定g=dimG，变量C_Lambda、Theta的CPTP/positive/swap/marginal条件均线性SDP。目标S(R|G)为凹函数，最小化它仍非凸。给任意忠实sigma_RG，定义

\[
C_\sigma(\tau)=-\operatorname{Tr}\tau(\log_2\sigma_{RG}-I_R\otimes\log_2\sigma_G).
\]
\[
\boxed{C_\sigma(\tau)-S(R|G)_\tau
=D(\tau\Vert\sigma)-D(\tau_G\Vert\sigma_G)\ge0.}
\tag{E34.22}
\]

固定sigma后的线性目标最小化确为SDP；任何primal可行点的目标值都上界Q(K)，不要求最优。对偶下值只下界该最小化最优值，不能单独作容量上界。若sigma=(1−nu)tau+nu pi_R⊗pi_G，则tau参考的交叉熵松弛≤−log₂(1−nu)。锚迭代仅给可行上界改进，没有全局收敛或tight保证。

## E11. D路近似反降级证书：书面D34.1–27审核通过

给实际tau=(idLambda)Omega_RE，以及严格可行的对称Theta_RGG'、Theta_R=pi，令tau'=Tr_G'Theta且delta=||tau−tau'||1。它们分别定义真实L=Lambda E和反降级L'。对二者作相同S_n输入轨道平均并将群标签复制到环境与补输出，归一化Choi残差是R局部共轭的正交直和，迹范数仍为delta；E34.10给diamond=delta。

反降级性在这种广播旗标平均下保留。KSW Stinespring连续性将补信道嵌到共同输出Z，距离≤gamma=min{2,2sqrt(delta)}。真实补信道仍输出原物理B；其在Z上的后处理P可先投影到原输出子空间、施加原Tr_F，正交补制备固定B态，从而得到合法TP后处理。比较K'=P(M')与原K，diamond≤gamma。M'是反降级L'的可降级补信道，轨道对称和输入不可约性使

\[
Q(M')=I_c(M',\pi)=S(R|G)_\tau'.
\tag{E34.23}
\]

对K,K':A→B，逐次替换m个channel。每步两态其余边缘相同，coherent信息差分解为B_i|B_rest和B_i|R B_rest两个条件熵差。若b=dimB，则

\[
|Q(K)-Q(K')|\le2\beta_b(\gamma),\quad
\beta_b(\gamma)=\gamma\log_2b+(1+\gamma/2)h_2\!\left(\frac\gamma{2+\gamma}\right).
\tag{E34.24}
\]

因此

\[
\boxed{Q(K_n)\le S(R|G)_{\tau'}+2\beta_{2^n}(\min\{2,2\sqrt\delta\}).}
\tag{E34.25}
\]

它没有辅助维数或群标签log成本。线性锚上界Scond后得到D34.21–22的有限SDP-primal证书。delta→0仅使认证修正消失，不迫使Scond−Ic原输入小。

直接近似降级M,D的替代价格公式也通过：真实DPI损失必须比较M与DM，不能在q>0时免费换成补信道L。Audenaert的熵误差作为“距离≤epsilon”的函数时须用单调包络：epsilon≤1−1/g用epsilon log(g−1)+h2(epsilon)，更大时用logg。D已修正此点。

群标签免log成本的条件不能省略：在每一步hybrid替换中，两个局部map均满足Tr_G Psi_i(rho_AiRest)=pi_Hi⊗rho_Rest，因为每个轨道分支TP且输入酉不改变远端边缘。于是S(G_iH_i|Rest)=log|S_n|+S(G_i|H_iRest)，相同标签项精确抵消。否则直接使用G_iH_i维数会付额外代价。

## E12. B路负曲率税与一维锐性：审核通过

令f(s)=Ic(K,pi+s(omega−pi))，输入协变给f'(0)=0。全路径两个正核满足B_s=A_s+ln2 f''(s)，故A_s≥ln2[−f''(s)]_+。于是对所有可降级扩展

\[
t_J(\omega)\ge L_K(\omega):=\int_0^1(1-s)[-f''(s)]_+ds,
\]
\[
\boxed{U_{\rm deg}(K)\ge I_c(K,\omega)+L_K(\omega).}
\tag{E34.26}
\]

所有加权积分有限，因为|f''|≤(Q_K+Q_E)/ln2且两个单独DPI输入积分均有限。该税只用原K与同一完整输入路径，是对整个扩展族的必要价格，不证明它实际广延。

若f(1)≥0，形式标量分拆t''=[−f'']_+、h''=−[f'']_+、t(0)=t'(0)=h'(0)=0、h(0)=int(1−s)[f'']_+，可达到t(1)=L、h(1)=0、U=f(1)+L；h≥0、t≥0、扩展标量Ic=f+h=U−t凹且非负。这说明仅凭这些一维凹凸条件不能得到更强税。它不是CP浴等距的构造，也没有给实际最优扩展。

实际Gram正规形的另一个有限结论也通过：eta_pi=UGU†/d，Q_P=U(I_B⊗P)U†时，对非平凡投影P秩r，

\[
\|[\eta_\pi,Q_P]\|_2
=\frac1d\|[G,I_B\otimes P]\|_2
\ge\frac{\lambda^n\sqrt{2r(d-r)}}d>0.
\tag{E34.27}
\]
因为Choi交换子等于−J(K∘ad_P)（差转置/符号不影响HS范数），actualK的HS最小奇异值≥lambda^n，且sum_ij||[P,Eij]||₂²=2r(d−r)。这排除精确可交换的相对逻辑投影正规形，不给Umegaki或价格的广延下界。

## E13. A路实际输出自旋扇区：审核通过

完整singlet输入在SU(2)下平凡，实际噪声协变，所以所有Bob输出对collectiveSU(2)不变：

\[
K_n(\rho)=\bigoplus_j q_j\,\pi_{V_j}\otimes K_{n,j}(\rho).
\tag{E34.28}
\]

Pi_j与物理S_n置换可交换。K_n†Pi_j因此在不可约输入Specht上为q_jI；每个q_j是输入无关概率，归一化分支K_nj CPTP。Stinespring可取Bob/environment各持j，并准备独立Bell carrier V_jB V_jE，得到

\[
E_n(\rho)\simeq\bigoplus_jq_j\pi_{V_j'}\otimes E_{n,j}(\rho),\qquad
I_c(K_n,\rho)=\sum_jq_jI_c(K_{n,j},\rho).
\tag{E34.29}
\]

R的归一化条件边缘在每支都为同一rho_R。分支可降级扩展若均经S_n对称化，具有共同pi优化器，故其组合U、h、t都是同一个输入下的q_j加权和。这是一个合法上界家族，不声称它覆盖全部最优扩展。

总自旋Casimir给

\[
\nu_n:=\sum_jq_jj(j+1)=\frac{3n(1-\lambda^2)}4.
\tag{E34.30}
\]
对整数J≥0，q_tail(j>J)≤nu_n/[(J+1)(J+2)]。分支可逆fallback的共同价格≤2logd，故证书坏扇区代价≤2logd q_tail。它不在原输入上后选择。

更强的、保持全局反降级相容性版本：任意浴压缩都在实际环境像上等价于同一G上的CPTP族Lambda_j，L=sum_j q_jLambda_jE_j。将坏j改成固定replacer，记L_J，则

\[
\|L_J-L\|_\diamond\le2q_{\rm tail}.
\tag{E34.31}
\]

若原L反降级，保留它的同一个全局Theta作比较态，E34.25就给截断后有限证书相对原条件熵代价≤2beta_b(min{2,2sqrt(2q_tail)})。J=n^(3/4)的整数截断给q_tail=O(n^-1/2)，归一化修正O(n^-1/4)。这只证明受控截断不会显著损失任何既有证书，不证明主价格消失；Theta和G仍可能很复杂。

独立的输入无关carrier可以零价格移给Bob：直接把原Ecarrier交给F、j保留G，RBF每支多出的是Bob本地纯Bell pair，h=0。该扩展一般不可降级。K与保留j的multiplicity channel互相output后处理，所以Ic、Q、Udeg相同。

**不能要求每支Lambda_jE_j各自反降级。** 原K4在p=1/4反降级、Udeg=0，但j0成功分支的coherent信息经Bell twirl下界>17/50，概率>1/3，故分别给每支正容量上证书会付>17/150。内区间也有严格见证：原K4成功F(lambda)=N/D满足

\[
F'(\lambda)=\frac{32\lambda(1-\lambda)(5\lambda^4+11\lambda^3+9\lambda^2+5\lambda+2)}{D(\lambda)^2}\ge0,
\tag{E34.32}
\]
而成功概率s(lambda)递增。于是p≤1/4时独立扇区上界≥q0 c(K40)>17/150；全局Udeg(K4)≤4(1−4p)。当p>583/2400，两者严格分离。它反驳扇区逐支约束WLOG的说法，但单独不证明全部大n扇区家族的归一化广延间隙。

## E14. C路新增正规形与资源界：审核通过

平坦输入P/r可按rank的二进制展开分为≤n+1个秩2^k的投影，再付log(n+1)的分支熵可选同一扩展的一个幂次秩输入。必要熵窗口

\[
U-\epsilon\le k\le\log d-h(\pi)+\epsilon
\tag{E34.33}
\]
来自Ic≤S与Ic(omega)−Ic(pi)≤logd−Somega，符号正确。对完整逻辑参考R^k，h=sum_j I(R_j:F|BR_<j)只给坏参考增量的密度控制，不能给Bob访问R_<j的权限。

另一个合法性检查：附加与输入独立的纯纠缠F0G0，M'=M⊗eta_F0、L'=L⊗eta_G0。新degrader丢弃F0、制备eta_G0即可，h、t、g、U全部不变，但S(FF0|B)=S(F|B)+S(F0)可任意大。因此小h不限制裸辅助维数或状态重分配中的净纠缠消耗。标准redistribution同时要求Q≥h/2及Q+E_consume≥S(F|B)，不能只借第一个式子给原任务免费压缩。

## E15. 当前准确状态（新增审核见后文）

本轮以上检查不证明有效h+t=o(n)，也不证明原G/Gamma尾或tightR。平坦正规形、实际扇区受控截断、协变Choi误差认证、反降级浴压缩SDP和负曲率税均提供真实接口；仍需构造使主条件熵/原输入得分差次线性的实际可行对象。所有审核为内部数学检查，不是外部同行评审或形式化证明。

## E16. 实际Pauli压缩的精确零元：审核并独立证明

令Pi_0为完整偶数n的singlet投影，P为无相位Hermitian物理Pauli串，N_a是其中a∈{I,X,Y,Z}的数目。则

\[
\boxed{\Pi_0P\Pi_0\ne0\iff[P,X^{\otimes n}]=[P,Z^{\otimes n}]=0
\iff N_I,N_X,N_Y,N_Z\text{具有相同奇偶性}.}
\tag{E34.34}
\]

**必要性。** 全局pi旋转在singlet上平凡，故X^n和Z^n各在Pi_0空间上等于(−1)^(n/2)I。若P与其中之一反对易，压缩被其共轭变成自身负值，必为零。两个对易条件分别是N_Y+N_Z、N_X+N_Y为偶；结合n为偶得到四种计数同奇偶。

**充分性，全部为偶。** 将同类标签两两配对，在每对物理位点放置归一化二自旋singlet。所得乘积态属于完整n自旋singlet，每个I⊗I期望为1、每个sigma_a⊗sigma_a期望为−1，所以P的总期望为±1，非零。

**充分性，全部为奇。** 先抽出分别带X,Y,Z,I的四个位点，剩余同类标签仍均为偶，可按上段配对。只需证明四位点压缩X_1Y_2Z_3I_4非零。取

\[
u=s_{12}\otimes s_{34},\quad v=s_{13}\otimes s_{24},\quad
w=s_{14}\otimes s_{23},\quad v=u+w,\quad\langle u,v\rangle=1/2.
\]

相邻交换满足S_23u=v、S_12u=−u、S_12v=w，故[S_12,S_23]u=2v−u，范数为sqrt(3)。SU(2) Haar平均及SO(3)三阶矩给

\[
\Pi_0X_1Y_2Z_3\Pi_0=\frac16\Pi_0\chi_{123}\Pi_0,
\quad\chi_{123}=\sum_{abc}\epsilon_{abc}\sigma_1^a\sigma_2^b\sigma_3^c
=2i[S_{12},S_{23}].
\]

因此<v|Pi_0XYZPi_0|u>=i/2非零。把这两个四位点singlet与剩余配对singlet张量，即为原n位点的非零压缩矩阵元，证毕。注意该算子迹可以为零；证明从未用迹代替完整矩阵。

将两位全局对易syndrome记为s(P)∈F_2²。即使Q'Q含±i相位，非零性不受相位影响，E34.34给

\[
V_n^\dagger Q'QV_n\ne0\iff s(Q')=s(Q).
\tag{E34.35}
\]

这只刻画单个Pauli压缩是否为零，不刻画不同非零压缩之间的线性关系；后者仍可能携带大量完整重数信息。

## E17. Gamma家族的严格筛选：singlet逐对零元只增加不可见规范

A路Gamma≥0以(Q,P)为双指标，并定义

\[
T_{PP'}=\sum_Q\Gamma_{QP,QP'},\qquad
S_{QQ'}=\sum_P\chi(P,Q)\chi(P,Q')\Gamma_{QP,Q'P},
\]

diag T=w与(S_QQ'−T_QQ')V†Q'QV=0。A路显式J与controlled-Pauli降级器的完整边缘计算审核通过。尤其目标剩余环境是T_PP' Tr(PVrhoV†P')；这是全输入/全参考算子恒等，不是只在pi检验。

对Gamma分别按Q和P的syndrome作两个可交换正交分块pinching：

\[
\Gamma'_{QP,Q'P'}
=\delta_{s(Q),s(Q')}\delta_{s(P),s(P')}\Gamma_{QP,Q'P'}.
\tag{E34.36}
\]

所得Gamma'≥0、diag T'=w，且T'=pinch_s T、S'=pinch_s S。由E34.35，同syndrome内原约束强迫S=T，跨syndrome两者pinching后皆零，故S'=T'在所有物理Pauli对上成立。因而Gamma'不只在singlet上可降级，它定义整个物理n-qubit输入上的可降级Pauli旗标扩展。

同时实际E_n的跨syndrome矩阵元本来恒为零，故

\[
\boxed{L_{T'}\big|_{A_n}=L_T\big|_{A_n},\qquad
S(R|G)_{(\mathrm{id}\otimes L_{T'})(\Phi_{d_n})}
=S(R|G)_{(\mathrm{id}\otimes L_T)(\Phi_{d_n})}.}
\tag{E34.37}
\]

因此A路该Gamma家族利用singlet逐对零元得到的松弛，没有扩大可见剩余信道/目标值集合。每个可见候选都有一个完整物理Pauli旗标实现。此为**特定Gamma可行家族的解析障碍**，不是所有集体旗标或所有一般浴Lambda的排除定理。

还可精确比较该同一候选的两个参考。完整物理扩展M_phys对Pauli输入群不可约协变且可降级，故pi_phys优化，

\[
U_{\rm phys}=Q(M_{\rm phys})=n[1-h_4(p)]+S(T').
\tag{E34.38}
\]

令rho_0=V_n pi_n V_n†、e_n=n−log d_n。由固定参考散度恒等式和DPI，

\[
U_{\rm phys}-I_c(M_{\rm phys},\rho_0)
=D(M_{\rm phys}\rho_0\Vert M_{\rm phys}\pi_{\rm phys})
-D(L_{T'}\rho_0\Vert L_{T'}\pi_{\rm phys})\in[0,e_n].
\tag{E34.39}
\]

singlet候选按S_n轨道复制标签后，完整容量上证书正是U_Gamma=Ic(M_phys,rho_0)。所以U_phys−e_n≤U_Gamma≤U_phys，e_n=O(logn)，无需Gamma本身S_n不变。这不能证明任何固定单物理位点或固定块扩展最优，更不能排除集体物理Gamma本身改善S(T')的每位点值。

## E18. 实际自旋尾部的指数包络：进一步审核通过

q_j输入无关，因此可选n/2对物理singlet的乘积输入计算它。每对独立输出的总z自旋X_l∈{−1,0,1}满足

\[
\Pr(X_l=\pm1)=(1-\lambda^2)/4,
\quad\Pr(X_l=0)=(1+\lambda^2)/2,
\quad \mathbb E e^{tX_l}=1+\tfrac{1-\lambda^2}{2}(\cosh t-1).
\tag{E34.40}
\]

M=sum_l X_l，令r_m=Pr(M=m)。输出旋转不变给r_m=sum_{j≥|m|}q_j/(2j+1)，故q_j=(2j+1)(r_j−r_{j+1})。对整数0≤J<n/2，精确望远镜求和得

\[
q(j>J)=(2J+3)r_{J+1}+2\sum_{m\ge J+2}r_m
\le(2J+3)\Pr(M\ge J+1)
\le(2J+3)e^{-(J+1)^2/n}.
\tag{E34.41}
\]

最后一步为n/2个[−1,1]独立变量的Hoeffding界，平方范围之和为2n。取

\[
J_n=\min\{n/2,\lceil\sqrt{3n\ln n}\rceil\}.
\]

若clip到n/2，尾部精确为零；否则n≥3，2J+3≤n+3≤2n且指数≤n^−3，所以q_tail≤2/n²。n=2也属于clip情形。配合一般浴后处理的同一全局Theta保留、D路鲁棒证书，替换尾分支时delta≤2q_tail≤4/n²、gamma≤min{2,4/n}。b=2^n，w(x)=(1+x)h_2(x/(1+x))，归一化额外认证代价满足

\[
\frac{2\beta_{2^n}(\gamma)}n
\le\frac8n+\frac{2w(2/n)}n.
\tag{E34.42}
\]

这是O(sqrt(n logn))个自旋扇区的受控头部表示；每个扇区的全部重数和同一个全局Theta仍保留。它把结构尾截断的证书代价控制为O(1/n)，**不是原G_n尾上界，不是典型重数部分共同价格o(n)**。

## E19. 剩余书面检查与整体限定

B25–28的二元稀有分支字典通过：对任意rho，sigma_epsilon=(pi−epsilon rho)/(1−epsilon)合法且趋pi。所有输出支持上D(Ysigma_epsilon||Ypi)=O(epsilon²)，所以其同一二元ensemble的chi_Y/epsilon趋D(Yrho||Ypi)。这证明真实输出像上的DPI系数和带平均pi的二元信息比率等价；不提供跨n实际输出像的tensorization。

root的R1–R20完整书面证明已复核：环境CPTP压缩后的反降级条件、固定g的线性对称Choi可行性、条件熵忠实锚上切面、锚平滑代价和有限操作率接线均正确。特别是固定g的条件熵最小化仍非凸；SDP原始可行值提供容量上界，对偶下界单独不提供容量上界。所有g/锚的下确界表示Udeg并不带有效收敛模数。

最终目标的未闭合项仍是：构造实际可行压缩及同一输入使其条件熵上证书与原Ic的差次线性，或者证明这个扩展家族本身有实际模型上的广延障碍后转用更强一般证书。负曲率税、Gamma规范筛选与sector反例均是已证明的诊断，不能把它们读成已经证明一般家族可行或不可行。

## E20. 主报告最终整合定理审核：通过

已定点核查REPORT.zh.md第10、11、17节，特别是34.57、34.59和34.74。

34.59的组成保持同一个精确Lambda/Theta：U=S(R|G)_tau也正是用来定义被平坦化/忠实化价格g的扩展容量。仅对实际浴处理截去高自旋尾，原Theta及其边缘tau仍完整保留作鲁棒比较态。残差≤4/n²；锚对原比较态tau平滑，故锚余项≤−log₂(1−n^−2)。对n≥4，鲁棒容量修正2beta_(2^n)(4/n)=8+2w(2/n)。因此主报告34.59的全部代价可同时实现，没有分别换输入、换参考或换比较态。

34.57严格只给Q(K_n)≤Urob≤Udeg+已知修正。近似可达的全局比较态可能超出精确反降级浴压缩类，故没有证明反向Udeg≤Urob。

34.74所述可计算无界块长子序列、每个有限可认证原始对象、残差delta_j→0及归一化锚目标差趋零，在两者都具有有效误差模数时，确由34.36及34.5足以导出原操作率的有效任意精度夹逼。这是比精确共同价格更宽的充分目标，并非已经证明与精确共同价格小等价。本轮没有证明该充分目标实际成立。主报告的状态、量词、全参考、完整重数和原始/对偶方向均审核通过。
