# D17 交叉核查记录

最终综合结论见 FINAL_AUDIT.md。以下按接口记录独立核查的关键步骤；未发现这些明确作用域内的剩余数学错误。有效物理预算仍开放。

## C17.1–C17.7：固定见证与优化值

1. 4-Lipschitz 常数正确：T_tau 与 2a 的递减差都在同一区间 [0,4n dx]，相减取 4 而非 8。同理适用于近最优管、固定三元组和局部缺口。
2. 正部面积选择查询点处的一个见证，并把它固定贯穿区间。对称三角形面积为 z²/4 或 2rz−4r²；故系数 2sqrt(A) 和阈值 4d² 正确。单侧系数 sqrt(8A) 正确。没有 max 与积分交换。
3. 缓冲面积经过平方根，平衡指数为 alpha/(beta+2)，不同于直接余项路线的 alpha/(beta+1)。
4. 固定局部比较对需要支付 D_sigma。半径平方的漂移与检测信号同阶，连续性本身不完成比较对选择。
5. 擦除信道例中两个单擦除分支的 coherent information 互相抵消，因此 Ic12=(1−2e)S12，t12=(1−4e)S12，G=0。选定比较对只在锚点最优，未被称作熵匹配；反例作用域正确。
6. t=2I(R:B)−3S 对每条轨迹使用自己的完整纯化。联合增噪的条件分别是 B2(u)、B1(v)，均为外部条件。两个历史和都在 [0,2d_n]，故误差为 4d_n。
7. 起点 0 时，两块的旧 spin 都确定为 0；即便第二块的条件包含 B1(v)，其历史项仍为零。L_joint=ell_joint，L_i=ell_sigma_i；熵匹配后 Theta=−2netL，精确无余项。
8. 固定输入互补输出 D_p G_tau D_p 在正噪声邻域恒秩，支撑上的熵可微。在优化值可微点，每个活跃见证与值函数相切，故斜率一致；无需光滑最优态路径。

## A7–A8、A16、A20、A29–A31：外部条件与前缀预算

1. 纯 UWA 及 UWBE 给 l_U=I(U:E|B)=I(U:E|W)<=ell，同时 I(U:E)<=min(u,ell)。因此 d(U)<=min(3u,4ell−u)<=3ell。擦去输入子系统的例子饱和系数 3，但不属于实际近最优输入反例。
2. 对纯 XFWA，alpha=I(F:A|X)=I(F:A|W)=S(F|X)+S(F|W)。纯度给 I(F:E|X)+I(F:B|W)=alpha。因此有符号余项 r=3alpha−2(b_X+b_W)。
3. X、W 都在被噪声作用的块之外，故可以用实际 Bob 核定理；未假设环境输出满足错误的旋转不变结构。初始 spin 确定使 0->p 余项精确为零。
4. 经典 ensemble 标签 X 的 d_u(X) 随真实噪声单调，近最优性只需在终点 p。纯化 X A 后 I(X:A|W)=chi_A，双 Bob 损失和不超过 (chi_A+epsilon)/2 的整个低噪声前缀预算正确。
5. 完整纯化的 Schmidt 测量给 alpha=S、r=−t。在实际正得分最大点上，unsigned alpha 可广延，signed r 可负广延；符号不能丢弃。

## A21–A28、A32–A37：平坦态障碍与条件证书

1. 全物理完全混合输入的互补输出是对角 Pauli 权重。两个相对熵均由 DPI 上界 q，所以 tflat=n(1−2h4)+q−2DB+2DE 的符号与常数正确。
2. Catalan 缺口 q<=2log(n+1)，h4(1/8)>39/64，以及 n=256 的整数阈值给明确线性负得分；对所有更大 n 由 log(n+1)/n 递减推广。
3. 完整 singlet 的不可约置换轨道平均为平坦态，orbit ensemble 的经典 debt 正好为 a−tflat。这是全输入域障碍，不是近最优平均态反例。
4. flagged source 的 replacement 分支保留参考边缘，故相对熵差中必须有 +D(rho_U||sigma_U)。其系数正确。
5. 独立打开 2607.24693v3 的主文 Eq.(3)–(4)，确认 outer-CP 证书是全参考相对熵序的充分条件。擦除旗标使共同 I(Y:C) 在两侧精确抵消，产生条件系数 2c 及 4(c−1)log dim A 的 debt 上界。
6. Schur 补 LMI 对 J 是仿射的；保持伴随和插值约束为实线性。它是固定比较证书的 SDP，不是非凸全局 t 优化的 SDP。列向量化记号已改为标准 I⊗theta。

## B K3–K36：量子平衡、熵流和手性证书

1. Q_kj^*=(d_k/d_j)Q_jk，beta_kj d_jm_j=beta_jk d_km_k，归一化反向 Lambda_jk=(m_k/m_j)Lambda_kj^* 全部正确。
2. 平稳 direct-sum Omega_j=d_j I_Mj/2^n 使 Petz 反向等于 Q_h 本身。
3. 熵耗散含 log(m_j/m_k)。unital Lambda^* 的 operator Jensen 给正确归一化恢复界；奇异极限可在参考支撑上处理。
4. 条件 MI 损失为 E^{CY}−E^C，保留背景是必要的。三个完整熵流的自旋项恰用维数修正恢复 carrier 因子；历史差为 I(Y:J|CKM)。
5. 完整 Bob 到 singlet 的 Petz map 是 CP、TP。所有 gamma_j 在正噪声下严格正。合成 P=RK 保幺、HS 自伴、HS 半正定。
6. Petz return 的 gamma_j 权重不同于真实双倍噪声条件返回的 gamma_j beta_0j 权重；不能把二者相等。
7. n=4 的手性算符纯 Pauli weight 3，A²=−3Pi0。gamma0=(1+2lambda²+5lambda⁴)/8，P 的特征值 eta=lambda6/gamma0 在 (0,1)，故不幂等。
8. 独立信息寄存器使条件 MI 损失为零，但完整 Petz 状态误差严格正。若针对归一化 j0->j0 分支，其误差用 b² 而非全通道 eta，二者均给严格证书。
9. 完整熵收缩的生成元导数是 replacement Jeffreys 和；SSA 给总条件熵比较，常数 e^-h 正确。它不允许把两个收缩量相减得到 MI 收缩。

## B K37–K54：实际生成元、滤波和高秩码

1. W_i^*W_j 展开先给 identity 系数 n(16−n)/9，再给交换共轭系数。归一化后恰为 2/(n+4) 的交换 Lindblad 生成元。
2. 零、单、多错误分解给 6r+2|3ns/4−w1|，因此 Taylor 常数为 (45n²−33n)/16；半群比较 77n²/16 正确。只在 ns 很小时误差自动小。
3. 自适应 Petz 的输入逆支撑和 Bob 全秩条件合法，关联滤波因子分解精确；两个 Dmax 的方向均正确。固定 t 的 rotated 分解成立，积分后不能抽出固定滤波器。
4. 外层偶数 B 个逻辑 qubit 的两个稳定子相容、独立并检测每个单逻辑 Pauli；内层四-spin singlet 的物理双误差压缩使所有单物理错误满足 exact KL。
5. 恢复的 syndrome Kraus 构造是 CP、TP，得到 Fe>=1−choose(n,2)p²。均匀 Petz 的 fidelity 导数中，同块 6B 个 swap 的 trace 为 0，跨块 8B(B−1) 个为 1/2，给导数 −3B²/(B+1)。diamond 余项控制 fidelity 余项。
6. 以上仅是固定 n、小噪声恢复校准，不是固定正噪声的渐近近最优码结论。

## C17.30–44：因果条件与局部信用

实际 A2->XFE2 等距给 AX=c−I(A1:X)=I(A1:FE2|X)。精确相消 B2 项后，r1+Tcaus=AX+2I(E1:E2|X)−2I(E1:X|E2)−2I(B1:F|X)。条件 DPI 给环境正项不超过 AX；合法 steered 输入给 C_X>=0。因此 gain<=3AX−delta2−C_X 及受限 kappa 结论有效，类包含关系仍未知。

替换端点中，X 可能关联 E2 的 carrier 纯化，但该部分与输入关联无关，所以所写两个零/常数 CMI 正确。两份 3log d 的局部信用精确抵消 6log d 的因果 mismatch。反退化边界的纯 Phi_d 精确最大、kappa>=log d 的校准正确。均明确标出在紧目标区间之外。

## 主控的完整谱、平坦 BKM 和近最优滤波障碍

独立读取 Bessenrodt–Bowman 1609.03596 Proposition 3.3(ii)，无重数公式与引用一致。P 的协变性、HS 半正定性和保幺性给 0<=mu<=1；content 和第一谱隙正确。n=4 手性二阶导数 7 与半群 9 的差异独立验证。

互补输出的 Pauli 词置换协变性保证 BKM 拉回算符按同一模式分解。Bob 平坦输出在 Schur 块上为标量，因此 gB=d<X,PX>，Hessian 因子与符号正确。严格局部与全局结论分开。

实际近最优 Dmax 反例的低权重子空间、r>=d/3、纯混合最优缺口和 2n−O(log n) 下界均通过。最终版本不假设真实边缘乘积参考的 Dmax 有维数上界；两个非 TP 滤波器可能相互补偿。

## 三个脚本与最终整合

D 已运行三个最终脚本，均通过：D 的实际 singlet/整数熵证书，B 的 8 组完整物理证书，root 的 38 组字符与谱检查。全 n 证明不从有限脚本外推。

主控 M17.1–M17.7 与概要再次核查通过：外部条件 3ell、条件理想熵偏差 2ell、零历史双记忆式、内部局部完整参考及因果信用分解保持一致。有效 G 尾、实际正部面积预算和解析 tight rate 匹配均明确开放。
