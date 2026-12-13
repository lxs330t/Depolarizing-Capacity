# tight m/n 第29轮：平衡真实检验、失败去卷积与同方向局部信用

日期：2026-10-24。研究对象：完整 singlet、实际独立退极化噪声、单向 LOCC 操作率。所有熵和相对熵以 2 为底；积分核中的 ln 为自然对数。

**状态：没有证明最终 tight 操作率，没有得到 G_n 的有效消失尾界，也没有改进原操作率的认证数值上下界。** 本轮得到一组直接针对原瓶颈的解析结果：把真实过滤的失败概率降到二次阶；对置换 involution 精确识别失败为同一相干方向的少噪分支；用一层二元随机酉噪声返回原信道，以二元熵支付，避免通用 O(k) 补全；同一检验同时给出局部比较信用、steering 信用、两基价格差，以及联合近最优输入的二阶响应窗口。有限首次失败停止树允许全部正负成功分叉，仍有显式、深度无关的预算。

这里的“本轮证明”指以下有限维数学推导及 agent 交叉核查，不等于外部同行评审或形式化验证。标准 CP Radon–Nikodym、Gibbs 更新、随机酉熵界与熵奇异性有既有文献；不声称组合构造具有文献优先权。继承的操作归约和此前全部历史证明没有在本轮重新审定。

## 1. 模型、符号与最终目标

\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad0<p<\frac14,\qquad\lambda=1-\frac{4p}{3}.
\tag{1.1}
\]

\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),
\quad d_n=\frac1{n/2+1}\binom n{n/2},
\quad K_n=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\tag{1.2}
\]

n 为偶数，V_n 保留整个 A_n 的全部重数。W:A_n→BE 是实际 Stinespring 等距，完整环境不免费去相干。对任意信道 F 和输入 rho，R 为完整纯化，定义

\[
\ell_F(\rho)=I(R:E),\qquad
t_F(\rho)=S(\rho)-2\ell_F(\rho)
=2S(F\rho)-2S(F^c\rho)-S(\rho)=2I_c(F,\rho)-S(\rho).
\tag{1.3}
\]

\[
a_n=\max_\rho t_{K_n}(\rho),\quad
b_n=\max_{\tau\in\mathcal S(A_n\otimes A_n)}t_{K_n\otimes K_n}(\tau),
\quad G_n=b_n-2a_n.
\tag{1.4}
\]

联合输入域是 A_n⊗A_n，不能换成更大的 A_2n。沿用既有归约

\[
R_\to(p)=\lim a_n/n,\qquad
R_\to(p)-a_n/n=T_f(n,p)+T_G(n,p),
\]
\[
T_G(n,p)=\sum_{j\ge0}\frac{G_{2^jn}(p)}{2^{j+1}n}.
\tag{1.5}
\]

T_f 已有显式消失界。本轮不从定性收敛推断有效模数。

对任意两信道 F_1,F_2，记

\[
\Xi_{F_1,F_2}(\omega)
=t_{F_1\otimes F_2}(\omega)-t_{F_1}(\omega_1)-t_{F_2}(\omega_2)
=I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2).
\tag{1.6}
\]

若 delta_i=a_n−t_K(tau_i)，则 g_n(tau):=t_KK(tau)−2a_n=Xi_KK(tau)−delta_1−delta_2。联合竞争者的边缘不必分别近最优。

## 2. 首先核查：历史证书到底改善了什么

对同一个实际块局部环境仪器历史，叶子 h 的概率、规范输入、产品分支信道记为 q_h、omega_h、F_1h⊗F_2h。匹配价格恒等式为

\[
t_{K\otimes K}(\tau)=\sum_hq_ht_{F_{1h}\otimes F_{2h}}(\omega_h)-\mathcal P_{\mathcal T},
\quad\mathcal P_{\mathcal T}=I(R:H)+2I(R:H\mid B_1B_2)\ge0.
\tag{2.1}
\]

对每个分支明确给出比较输入 sigma_ih 和合法根输入 zeta_ih，使

\[
c_{ih}=t_{F_{ih}}(\sigma_{ih})-t_{F_{ih}}(\omega_{ih}),\qquad
t_{F_{ih}}(\sigma_{ih})\le t_K(\zeta_{ih})+e_{ih}.
\]

定义转换松弛

\[
s_{ih}=e_{ih}-t_{F_{ih}}(\sigma_{ih})+t_K(\zeta_{ih})\ge0.
\]

把原证书 E_T+U_T 展开，逐项相消得

\[
\boxed{
\mathcal E_{\mathcal T}+\mathcal U_{\mathcal T}
=t_{K\otimes K}(\tau)
-\sum_hq_h[t_K(\zeta_{1h})+t_K(\zeta_{2h})]
+\sum_hq_h(s_{1h}+s_{2h}).
}
\tag{2.2}
\]

等价地

\[
\mathcal E_{\mathcal T}+\mathcal U_{\mathcal T}-g_n(\tau)
=\sum_hq_h\sum_{i=1}^2[a_n-t_K(\zeta_{ih})+s_{ih}].
\tag{2.3}
\]

证明只用 (2.1) 和 Xi 的定义；中间分支比较输入与价格全部抵消。这说明仪器本身不能自动改善总证书。必须真正构造高得分根比较态，或减少实际转换松弛。后文的新构造针对的正是这两点。

外部局部重新优化还允许每块独立选择最好的明确比较叶：max_h t_K(zeta_ih)≥sum_h q_h t_K(zeta_ih)。因此稀有叶的比较得分不必按概率打折。但枚举全部巨大历史寻找最优叶，只会重新编码原优化；它不构成新的统一选择定理。

## 3. 平衡的实际检验：失败成本从线性变为二次阶

### 3.1 真实加权右乘

在 k 个物理位置 S 上，实际 Pauli 等距为

\[
W_S=\sum_a\sqrt{w_a}P_a\otimes|a\rangle,
\quad D=\operatorname{diag}(\sqrt{w_a}).
\]

对 Hermitian 物理算子 X_phys，定义

\[
P_aX_{\rm phys}=\sum_b(R_X)_{ab}P_b,\quad
(R_X)_{ab}=2^{-k}\operatorname{Tr}(P_b^\dagger P_aX_{\rm phys}),\quad T=D R_XD^{-1}.
\tag{3.1}
\]

直接比较每个环境分量，得

\[
(I_B\otimes T)W_S=W_SX_{\rm phys},\qquad
\|T\|\le r_p^k\|X_{\rm phys}\|,
\quad r_p=\sqrt{3(1-p)/p}>3.
\tag{3.2}
\]

若 X_phys 与共同 SU(2) 旋转交换，则它保持整个 singlet。记限制为 X，于完整 W 上仍有 (I⊗T)W=WX。此处保留实际权重，没有用无权误差代数代替噪声。

### 3.2 三分支构造

取 M≥||T||、M>||X||，以及 epsilon||X||<1。置 c=(1+epsilon²M²)^−1/2，定义实际环境 Kraus

\[
\boxed{
A_\pm=\frac c{\sqrt2}(I\pm\varepsilon T),\qquad
A_f=c\varepsilon\sqrt{M^2I-T^\dagger T}.
}
\tag{3.3}
\]

因为

\[
A_+^\dagger A_++A_-^\dagger A_-=c^2(I+\varepsilon^2T^\dagger T),
\]

加上 A_f†A_f 恰为 I，所以是完整实际仪器。两成功分支满足

\[
(I\otimes A_\pm)W=\frac c{\sqrt2}W(I\pm\varepsilon X).
\tag{3.4}
\]

I±epsilonX 正定，因此两支的规范信道都精确是 K，后验为

\[
\rho_\pm=\frac{(I\pm\varepsilon X)\rho(I\pm\varepsilon X)}
{1\pm2\varepsilon m+\varepsilon^2z},
\quad m=\operatorname{Tr}\rho X,\quad z=\operatorname{Tr}\rho X^2.
\tag{3.5}
\]

失败效应与概率为

\[
\boxed{
D_f=c^2\varepsilon^2(M^2I-X^2),\qquad
\eta=c^2\varepsilon^2(M^2-z).
}
\tag{3.6}
\]

这是真实 O(epsilon²) 失败质量，匹配对称熵响应的二阶尺度。它替代此前单个成功 I+epsilonT 所需的 O(epsilon) 归一化损失。固定 p,k 时常数与 n 无关；若 k 增长，M 的真实增长必须保留。

令 Y=M²I−X²>0，则失败规范对象为

\[
W_f=(I\otimes\sqrt{M^2I-T^\dagger T})W Y^{-1/2},\qquad
\rho_f=Y^{1/2}\rho Y^{1/2}/(M^2-z).
\tag{3.7}
\]

W_f†W_f=I。特别是 F_f 与 rho_f **精确独立于 epsilon**；变小的只是其概率，没有消除困难失败态。

通用 SU(2) 不变 Hermitian X 仍可使用继承 R27 的全支撑比较 alpha_f≤a_n+C_k，C_k≤3k+11log₂(k+1)，得到

\[
\bar\delta^{\rm br}+\mathcal P\le\delta(\rho)+\eta C_k.
\tag{3.8}
\]

下一节在真正置换对称方向上进一步消除这个通用 O(k) 成本。

## 4. 核心结构：失败是明确的对称性去卷积

由 (3.3) 的原始基 Kraus {cI,c epsilon T,A_f}，或直接用完备性，得到所有输入上的精确 CP 恒等式

\[
\boxed{M^2K(\rho)=K(X\rho X)+F_f(Y^{1/2}\rho Y^{1/2}).}
\tag{4.1}
\]

故 K∘Ad_X≤_CP M²K。这不是从差映射外观猜正性；CP 余项由实际浴构造给出。

现在专取物理置换 involution：X_phys²=I，X²=I。实际 Bob 置换为 U，U²=I，且

\[
K\circ\operatorname{Ad}_X=\operatorname{Ad}_U\circ K.
\tag{4.2}
\]

此时失败效应为 eta I，规范失败输入恰为 rho，且

\[
F_f=\frac{M^2K-K\circ\operatorname{Ad}_X}{M^2-1}.
\tag{4.3}
\]

定义 Delta_X=(id+Ad_X)/2，则

\[
F_f=K\circ[\Delta_X+\gamma(id-\Delta_X)],
\quad\gamma=\frac{M^2+1}{M^2-1}>1.
\tag{4.4}
\]

括号内一般不是 CP；与实际 K 的复合由 (4.1) 保证 CP。成功平均的相同相干系数则是 (1−epsilon²)/(1+epsilon²)。相干守恒逐项成立：

\[
q_s\frac{1-\varepsilon^2}{1+\varepsilon^2}+\eta\gamma=1,
\quad q_s=c^2(1+\varepsilon^2),\quad\eta=c^2\varepsilon^2(M^2-1).
\tag{4.5}
\]

失败确实放大成功平均所压低的同一跨扇区相干。小失败概率不能单独成为丢弃它的理由。

更强的是，定义一个真正的二元随机酉 Bob 信道

\[
\mathcal D_U=(1-q)id+q\operatorname{Ad}_U,
\qquad q=\frac1{M^2+1}.
\tag{4.6}
\]

利用 (Ad_U)²=id，相乘得

\[
\boxed{K=\mathcal D_U\circ F_f.}
\tag{4.7}
\]

因此 F_f 是明确的少噪信道；一层二元随机酉噪声即可返回原 K。

## 5. 维数无关的失败支付：同一个输入即可返回

**定理 5.1。** 对任何输入 rho 和任意保持实际输出的旁观信道 L，

\[
\boxed{
0\le t_{F_f\otimes L}(\rho)-t_{K\otimes L}(\rho)
\le e(M):=2h_2\!\left(\frac1{M^2+1}\right).
}
\tag{5.1}
\]

证明：令 nu_RB' 是 F_f⊗L 的参考—全部 Bob 输出，R 完全纯化输入。对 B' 的第一个因子施加 D_U。因两个 ensemble 成员由同一个 Bob 酉相联，记其 Holevo 量为 chi_RB、chi_B，则

\[
I_c(F_f\otimes L,\rho)-I_c(K\otimes L,\rho)=\chi_{RB}-\chi_B.
\]

部分迹数据处理给 chi_RB≥chi_B≥0，而 chi_RB≤h₂(q)。t=2I_c−S(input)，故 (5.1) 成立。等价地差值是 2I(R:E_D|B_after)，但不能使用一般不成立的 CMI≤S(E_D)；上述随机酉结构正是 h₂(q) 上界的理由。

这是对整个输入支撑、完整参考、任意实际旁观信道成立的同输入比较。无需 Schur 载体完成，无额外自旋标签，也没有将旁观系统变成免费资源。相应最大值满足

\[
a_n\le a(F_f)\le a_n+e(M),\qquad
b_n\le b(F_f,K)\le b_n+e(M).
\tag{5.2}
\]

具体失败比较态直接取 rho；实际损失

\[
\ell_f=t_{F_f}(\rho)-t_K(\rho)\in[0,e(M)].
\tag{5.3}
\]

相比通用 eta C_k，这里 eta e(M) 在大 M 时满足

\[
\eta e(M)=2\alpha(M^2-1)h_2(1/(M^2+1))
\le2\alpha[\log_2(M^2+1)+\log_2e],
\quad\alpha=c^2\varepsilon^2.
\tag{5.4}
\]

证明用 h₂(q)≤q log₂(1/q)+q log₂e 以及 (M²−1)q≤1。若 M=r_p^k，这一成本为 O(alpha k)，而非 O(alpha M² C_k)。这来自真实输出退化结构，不是调小一个辅助常数。

同一退化还给原始相互作用的精确符号。对联合 tau，经 F_f⊗L 再施加 D_U，链式法则给

\[
\boxed{
\Xi_{K,L}(\tau)-\Xi_{F_f,L}(\tau)
=2I(B_2:E_D\mid B_1)+2I(E_2:E_D\mid B_1B_2R)\ge0.
}
\tag{5.5}
\]

证明：单块得分提升是 2I(A_2R:E_D|B_1)，联合提升是 2I(R:E_D|B_1B_2)。把 A_2 通过其实际等距换成 B_2E_2，展开前者并相减即得。没有同时保留 A_2 的副本。

不能由 (5.5) 推断净 G 单调；a(F_f) 同时变化，必须保留 (5.2) 中的局部重优化。
事实上同输入提升还给 0≤Xi_K,L−Xi_Ff,L≤e(M)。所以单个失败分支虽然使原始相互作用向好变化，也不能据此消除一个广延相互作用；它只改变了一个有明确预算的对称相干方向。

## 6. 同一检验的有限局部信用、steering 和两基价格

### 6.1 完整有限比较

继续用置换 involution。记 m=Tr rhoX，

\[
p_\pm=\frac{1\pm2\varepsilon m+\varepsilon^2}{2(1+\varepsilon^2)},\qquad
\mathscr D_K(\rho;X,\varepsilon)=\sum_\pm p_\pm t_K(\rho_\pm)-t_K(\rho).
\tag{6.1}
\]

成功平均为 bar rho=(rho+epsilon²XrhoX)/(1+epsilon²)，一般不等于 rho。直接准备分解给

\[
\mathscr D_K=t_K(\bar\rho)-t_K(\rho)+\chi_A+2\chi_E-2\chi_B.
\tag{6.2}
\]

漂移项不能删除。选择原 rho 和两个明确成功后验中得分最高者，实际信用至少 [D_K]_+。

完整匹配恒等式以及同输入失败返回给

\[
\boxed{
\mathcal P_{\rm bal}=q_s\mathscr D_K+\eta\ell_f,
\qquad\mathcal P_{\rm bal}-\eta\ell_f=q_s\mathscr D_K.
}
\tag{6.3}
\]

右侧是同一物理方向产生的真实有限得分信用。它可以为负；加入原输入后取正部，不隐含正信用必定存在。

### 6.2 两个测量基，失败精确相消

原始实际仪器 {cI,c epsilonT,A_f} 的成功输入为 rho 与 XrhoX。因置换协变，它们得分均为 t_K(rho)。平衡仪器只对前两个 Kraus 作 Hadamard 旋转，失败保持不变。故

\[
\boxed{\mathcal P_{\rm bal}-\mathcal P_{\rm prim}=q_s\mathscr D_K,\qquad
\mathcal P_{\rm prim}=\eta\ell_f.}
\tag{6.4}
\]

这把两基条件信息的方法落实为同一实际噪声控制、同一失败分支的价格差；没有由“互补基”名称推断正下界。

### 6.3 同一个 X 读取的跨块关系

在块1检验，令 T_2=Tr_1[(X⊗I)tau]、m=TrT_2、r_epsilon=2epsilon/(1+epsilon²)。块2成功后验恰为

\[
p_\pm=(1\pm r_\varepsilon m)/2,\qquad
\tau_{2\pm}=\frac{\tau_2\pm r_\varepsilon T_2}{1\pm r_\varepsilon m}.
\tag{6.5}
\]

由于 X²=I，sum p_±tau_2±=tau_2。于是同一实际检验给出块2信用

\[
\mathscr D_2=\sum_\pm p_\pm t_K(\tau_{2\pm})-t_K(\tau_2)
=\chi_{A_2}+2\chi_{E_2}-2\chi_{B_2}.
\tag{6.6}
\]

这里读取的是明确算子 T_2−m tau_2，不是任意免费 HJW 分解。与块1响应 D_1、联合响应 D_12 合并，严格有

\[
\boxed{\Xi(\tau)-\sum_\pm p_\pm\Xi(\tau_\pm)=\mathscr D_1+\mathscr D_2-\mathscr D_{12}.}
\tag{6.7}
\]

### 6.4 联合近最优性，而非边缘近最优性

令 Delta_12=b_n−t_KK(tau)。原始基价格对联合输入满足 0≤P_prim,12≤eta e(M)，这是 (5.1) 的同输入界，不需 Delta_12。平衡价格非负，而每个成功输入合法，所以

\[
\boxed{-\frac{\eta e(M)}{q_s}\le\mathscr D_{12}\le\Delta_{12}.}
\tag{6.8}
\]

因此

\[
\mathscr D_1+\mathscr D_2-\Delta_{12}
\le\Xi(\tau)-\sum_\pm p_\pm\Xi(\tau_\pm)
\le\mathscr D_1+\mathscr D_2+\frac{\eta e(M)}{q_s}.
\tag{6.9}
\]

在精确联合优化器上，联合负向响应只需支付

\[
\frac{2\varepsilon^2(M^2-1)}{1+\varepsilon^2}h_2(1/(M^2+1)).
\tag{6.10}
\]

这是一条同方向、同输入、同操作的有限比较，正是本轮所要求的共同机制。它还没有证明某个 X 使左侧收缩为正，更没有证明收缩能够累计。

## 7. 任意有限首次失败停止树：真正的成功二叉分支

每个活节点 v 可以按此前全部成功记录选择不同实际置换 involution、epsilon_v、M_v，继续两个成功结果，第一次失败即停止。记到达概率 s_v、条件失败概率 eta_v；f=sum_v s_v eta_v≤1。

### 7.1 正确保留全部量子参考的记录界

单步失败效应 eta I，因此失败标志对任意参考独立。条件成功的记录 POVM 为

\[
D_\pm^{s}=\frac12(I\pm r_\varepsilon X),\quad r_\varepsilon=\frac{2\varepsilon}{1+\varepsilon^2}.
\]

它等价于先测量 X，再通过二元对称信道。对量子参考的 cq 记录，Markov 分解和数据处理给

\[
I(R:\pm\mid s)\le\phi(r_\varepsilon):=1-h_2((1+r_\varepsilon)/2)\le r_\varepsilon^2.
\]

最后一步可由 phi 的正偶次幂级数证明：系数非负且总和 phi(1)=1。故

\[
I(R:Z_v)\le q_s r_\varepsilon^2
=\frac{4}{(M^2-1)(1+\varepsilon^2)}\eta_v
\le\frac4{M^2-1}\eta_v.
\tag{7.1}
\]

若 M_v≥M_0>1，则停止记录的条件链式法则给

\[
\boxed{I(R:H_{\mathcal T})\le\kappa f,\qquad\kappa=\frac4{M_0^2-1}.}
\tag{7.2}
\]

可取 M_v≥3，此时 kappa≤1/2。该界允许非交换方向、变化支持和所有正负成功分叉。有限性保证没有发散旗标熵相减；不在此免费断言任意无限树极限。

### 7.2 叶子规范形与维数无关支付

沿成功路径，实际映射始终为 W A_v，A_v 是合法可逆输入过滤乘积。失败时为 W_f A_v 乘一个标量。将 A_v=U_h|A_v| 极分解，则叶信道为 F_f∘Ad_Uh，规范输入为 |A_v|rho|A_v|/Tr(A_v rhoA_v†)。同一个输入酉 U_h 合入合法根比较态，(5.1) 仍成立；全成功叶同理是 K∘Ad_Uh，成本为0。

若 alpha_h 为叶信道的全支撑最优值，bar delta=sum q_h[alpha_h−t_h]，则

\[
\boxed{
\bar\delta^{\rm leaf}+\mathcal P_{\mathcal T}
\le\delta_{\rm root}+\sum_{h\in\mathrm{fail}}q_h e(M_h),
}
\tag{7.3}
\]
\[
\boxed{
\bar\delta^{\rm leaf}+\mathcal W_{\mathcal T}
\le\delta_{\rm root}+\sum_{h\in\mathrm{fail}}q_he(M_h)+\kappa f,
\quad\mathcal W=\mathcal P+I(R:H).
}
\tag{7.4}
\]

证明是 alpha_h≤a_n+e(M_h) 与匹配恒等式直接合并。成本不依赖 n、k、访问位置并集、深度或叶子数。M≥3 时 e(M)≤2h₂(1/10)。实际可提取量对 M 的依赖仍不能删掉。

对联合输入，以 beta_h=max t_joint,h，Delta_12=b_n−troot，同样有

\[
\boxed{\sum_hq_h[\beta_h-t_h(\omega_h)]+\mathcal P_{\mathcal T}
\le\Delta_{12}+\sum_{h\in\mathrm{fail}}q_he(M_h).}
\tag{7.5}
\]

它不要求边缘近最优。若两个独立局部树各自首次失败后停止，至多两块失败，成本相加。若全局在任一块首次失败即停止，则联合式 (7.5) 只收一次失败成本；但跨块自适应记录会产生 steering，不能未经证明拆成两个局部缺口支付。

### 7.3 深度不收费不等于可以免费完成随机化

返回原 K 的单步非选择输入通道为

\[
\Lambda_v=(1-\alpha_v)id+\alpha_v\operatorname{Ad}_{X_v},
\quad\alpha_v=c_v^2\varepsilon_v^2,\quad\eta_v=(M_v^2-1)\alpha_v.
\tag{7.6}
\]

在共同物理输入坐标中，把每个活节点的平均变化望远镜相加，得任意参考扩张上的

\[
\frac12\|\mathcal R_{\mathcal T}-id\|_\diamond
\le\sum_vs_v\alpha_v
\le\frac{f}{M_0^2-1}.
\tag{7.7}
\]

更严格的 diamond 结论用“对任意参考—输入态逐态应用同一节点界，再取上确界”；若策略固定，各状态的 f 可不同，但仍≤1。自适应树的返回通道不必是随机酉混合，所以不额外声称全局随机酉结构。

证明节点差的半迹范数≤alpha_v，因为 Ad_X−id 的 diamond 范数≤2；sum s_v eta_v 是互斥首次失败事件总概率。于是更多树深度不能自动增加平均有效随机化强度。另一方面，(7.7) 不限制外部选择某个稀有高得分叶子的能力；两者不能混淆。

### 7.4 一类完整历史可以精确闭合到 shuffle 的 resolvent

进一步取相同 epsilon、M，逐步独立从有限 involution 集合按 mu 选 X；符号记录和选择标签都保留。令

\[
P=\mathbb E_{X\sim\mu}\operatorname{Ad}_X,\qquad
\mathcal S=c^2(id+\varepsilon^2P),\quad s=c^2(1+\varepsilon^2),\quad\eta=1-s.
\]

两成功符号相加恰为 S；失败返回的输入映射为 eta id。最多 T 步的返回输入通道因而精确是

\[
\boxed{\mathcal R_T=\eta\sum_{j=0}^{T-1}\mathcal S^j+\mathcal S^T.}
\tag{7.8}
\]

这里没有交换熵与条件化，只是合并实际输入 CP 映射。因 s<1，有显式终止尾 s^T。极限为

\[
\boxed{
\mathcal R_\infty=(M^2-1)(M^2id-P)^{-1}
=(1-M^{-2})\sum_{\ell\ge0}M^{-2\ell}P^\ell.
}
\tag{7.9}
\]

而半 diamond 距离 ||R_T−R_infty||/2≤s^T。它是几何长度的真实 shuffle 混合，不是已经混合到 Haar/完全混合。

还可控制保留全部量子记忆时的非线性得分误差。设 zeta_h 是第7.2节同输入返回得到的实际详细后验，不作外部重新优化。令 f_T=1−s^T，m_T=f_T/(M²−1)。随机酉表示中的平均实际 shuffle 次数恰为 m_T：每个活节点的 shuffle 权重 alpha=c²epsilon²，求和 alpha sum_{j<T}s^j 即得。

非负整数中均值 m 的最大 Shannon 熵为几何熵

\[
g(m)=(m+1)\log_2(m+1)-m\log_2m,\quad g(0)=0.
\]

因此用“长度、逐次方向”作为随机酉路径标签，有 H(path)≤g(m_T)+m_TH(mu)。随机酉平均的输入熵增加至多此值；高效输入仪器又给

\[
S(\rho)-\sum_hq_hS(\zeta_h)=I(R:H)\le\kappa f_T.
\]

于是实际后验 ensemble 的输入 Holevo 量满足

\[
\chi_A=S(\mathcal R_T\rho)-\sum_hq_hS(\zeta_h)
\le g(m_T)+m_TH(\mu)+\kappa f_T.
\tag{7.10}
\]

对任意固定信道 Q，用准备恒等式和 Holevo 数据处理：

\[
t_Q(\mathcal R_T\rho)-\sum_hq_ht_Q(\zeta_h)
=2\chi_B-2\chi_E-\chi_A\in[-3\chi_A,\chi_A].
\]

故

\[
\boxed{
\left|t_Q(\mathcal R_T\rho)-\sum_hq_ht_Q(\zeta_h)\right|
\le3[g(m_T)+m_TH(\mu)+\kappa f_T].
}
\tag{7.11}
\]

整个证明可对 rho 的任意量子旁观系统张量恒等，误差不含该系统维数。独立选择标签的记录也必须保留；其在每个活节点与当前参考独立，不增加节点信息成本。

若 mu 均匀选全部物理 transposition，H(mu)=log₂[n(n−1)/2]，而其两位点 lift 可用同一个只依赖 p 的 M，所以 (7.11) 为 O_p(log n)，与树深度无关。这闭合了一个真实的“条件历史→明确线性 resolvent→带误差得分”接口。

限制同样具体：M≥3 时 m_T≤1/8，平均返回只经历很少 shuffle，不能直接使用此前长时间随机化终端定理。式 (7.11) 只适用于实际后验，不能替换外部重优化后的 sigma_h。这个 O(log n) 接口误差本身可在 dyadic 尾中累计成 O(log n/n)，但 resolvent 后的联合收益没有被证明消失，因此它不是 G_n 的尾界。

## 8. 同一个归一化核决定 CP 预算

令 C_K>0 为一致 Choi 约定下的实际核，R_X=I_B⊗X^T。最小 CP 支配常数为

\[
m_X=\inf\{m:K\circ\operatorname{Ad}_X\le_{CP}mK\}
=\|C_K^{-1/2}R_XC_KR_XC_K^{-1/2}\|_\infty.
\tag{8.1}
\]

这直接来自 mC_K≥R_XC_KR_X。最小完整 Kraus 坐标中，它等于唯一右乘 lift 的 ||T_X||²。

按 X 的两个输入本征扇区分块

\[
C_K=\begin{pmatrix}A&Z\\Z^\dagger&B\end{pmatrix},\quad
r=\|A^{-1/2}ZB^{-1/2}\|<1.
\]

失败 Choi 的跨块为 gamma Z；正性等价于 gamma r≤1。解 gamma=(M²+1)/(M²−1)，得

\[
\boxed{m_X=\frac{1+r}{1-r}.}
\tag{8.2}
\]

这和此前 pinching 证书 s_pin=1−r 是同一个实际归一化块。实际 injective K 对非平凡 X 有 r>0，否则它消灭所有跨扇区输入算子。

全局最优浴算子可能非局部；通用 C_k 支付时必须验证物理支持。第5节置换协变返回则不依赖 C_k，但小 M 带来的记录预算 kappa=4/(M²−1) 可很大。不能同时使用全局最小 M 与保守 M≥3 的常数记录界而不检查条件。

## 9. 精确二阶价格：不遗漏真实失败项

这一节是逐态展开，不是统一输入谱误差界；有限式 (6.3) 始终优先。

令 psi_RA 完全纯化 rho，sigma_RB=(id⊗K)psi，sigma_R、sigma_B 为边缘。对一般 Hermitian 平衡 X，m=Tr rhoX，z=Tr rhoX²，v=M²−z。成功一阶变化为

\[
\Delta_{RB}=(id_R\otimes K)(\{I_R\otimes X,\psi\})-2m\sigma_{RB},
\quad\Delta_B=K(\{X,\rho\}-2m\rho),
\]
\[
\Delta_R=2(\sqrt\rho X\sqrt\rho)^T-2m\rho^T.
\tag{9.1}
\]

失败归一化参考—Bob 态 f_RB 由第3节实际失败仪器给出，精确独立于 epsilon，f_R、f_B 为其边缘。定义自然对数 BKM 二次型

\[
Q_\sigma(Y)=\int_0^\infty\operatorname{Tr}[Y(\sigma+uI)^{-1}Y(\sigma+uI)^{-1}]du.
\]

因为非选择环境操作保留 RB，价格可以精确写成三个 Holevo 量：P=chi_R+2chi_RB−2chi_B。展开得

\[
\boxed{
\begin{aligned}
p_X(\rho):=\lim_{\varepsilon\to0}\frac{\mathcal P_\varepsilon}{\varepsilon^2}
={}&\frac{Q_{\sigma_R}(\Delta_R)+2Q_{\sigma_{RB}}(\Delta_{RB})-2Q_{\sigma_B}(\Delta_B)}{2\ln2}\\
&+v\{D(f_R\|\sigma_R)+2D(f_{RB}\|\sigma_{RB})-2D(f_B\|\sigma_B)\}.
\end{aligned}}
\tag{9.2}
\]

证明：每个 chi_X=sum q_z D(sigma_X,z||sigma_X)。两个成功项的一阶中心化为 ±epsilonDelta_X，给 epsilon²Q/(2ln2)；失败项 q_f=c²epsilon²v 给 epsilon²vD(f_X||sigma_X)。这保留了概率倾斜和二阶漂移，其余项见 agents/entropy.md A7。实际 K 的严格正 Choi 保证 sigma_RB 在参考支持上严格正；奇异输入先限制到其参考支持。因此这里没有被遗漏的 epsilon²log epsilon。

两个大括号/二次组合各自非负：Q_RB≥Q_B，D_RB≥D_B，且 Q_R、D_R≥0。局部 finite selector 至少有 [P−eta ell_f]_+ 信用，逐态二阶充分条件是 p_X>v ell_f。尚未证明所有正净联合收益必定提供这种 X。

## 10. 真正需要控制的是交叉物理边界

先让块1经过实际 K，得到 omega_B1E1A2；再让块2经过实际 L。定义

\[
\theta_L(\omega)=2S(B_2|B_1)-2S(E_2|E_1)-S(A_2|B_1E_1).
\tag{10.1}
\]

熵链式法则和第一块等距性给

\[
t_{K\otimes L}(\tau)=t_K(\tau_1)+\theta_L(\omega),\qquad
\theta_L-t_L(\tau_2)=\Xi_{K,L}(\tau).
\tag{10.2}
\]

令 M_mem=B1E1，则

\[
\theta_L=
\underbrace{2S(B_2|M_{\rm mem})-2S(E_2|M_{\rm mem})-S(A_2|M_{\rm mem})}_{T_L(A_2|M_{\rm mem})}
+\underbrace{2I(B_2:E_1|B_1)-2I(E_2:B_1|E_1)}_{X_{K\to L}}.
\tag{10.3}
\]

共同记忆下的统计比较不能直接控制最后这个交叉 CMI 差。其记忆两侧来自同一个真实 Stinespring，不是任意免费辅助系统。

为严格辨别方法范围，A 用不同信道的解析例子证明：即便对任意量子记忆 C 和参考 rho_A 有共同记忆的 anchored reverse-SDPI，也不足以张量化本 t。对 qutrit 擦除概率 u≤1/4，任意 omega_CA 都有 D_B=(1−u)D_A、D_E=uD_A，故 D_A+2D_E≤2D_B。但三-qutrit 一处擦除可恢复码在 u=2/9 给

\[
t_3=\frac{361}{729}\log_2 3,
\qquad3a_1=\frac{243}{729}\log_2 3,
\quad t_3-3a_1=\frac{118}{729}\log_2 3>0.
\tag{10.4}
\]

码基为 |s_L>=3^−1/2 sum_j |j,j+s,j+2s>（模3）。零/一处 erasure 时 I_c=log3，两/三处时 I_c=−log3；二项概率平均得 t_3=(1−12u²+8u³)log3。单次 t=(1−4u)S。以上只否定一条一般方法推理，不是实际 K_n 的正 G 反例。

对实际平衡历史，D 还给出交叉增量的必要平均稳定性。若只检验块2，则

\[
\theta_{\rm root}=\sum_hq_h\theta_h-\mathcal P_{\mathcal T}-M_K(H),
\quad M_K=2I(B_1:H)-2I(E_1:H)-I(B_1E_1:H).
\tag{10.5}
\]

令 chi=I(A1:H)=I(B1E1:H)，则 −3chi≤M_K≤chi。由 (7.2)、(7.5) 得近联合最优输入上

\[
-3\kappa f\le\sum_hq_h\theta_h-\theta_{\rm root}
\le\Delta_{12}+\sum_{\rm fail}q_he(M_h)+\kappa f.
\tag{10.6}
\]

这是同一实际边界的平均稳定性，不是 theta 的绝对上界。稀有选择叶也不能用平均稳定性直接排除。

## 11. 明确局部比较工具与不能忽略的优化障碍

### 11.1 有限 Gibbs 信用，不假装全局收敛

对任意信道 F，E=F^c，rho 在其输入支持面上忠实。令

\[
A_F(\rho)=\log_2\rho-2F^\dagger\log_2(F\rho)+2E^\dagger\log_2(E\rho).
\]

有限熵恒等式给

\[
t_F(\sigma)-t_F(\rho)=\operatorname{Tr}(\sigma-\rho)A_F(\rho)
+D(\sigma\|\rho)+2D(E\sigma\|E\rho)-2D(F\sigma\|F\rho).
\tag{11.1}
\]

取明确状态 sigma_*=2^{log₂rho+A_F(rho)}/Z，利用 Bob 数据处理，得到

\[
\boxed{
t_F(\sigma_*)-t_F(\rho)
=D(\rho\|\sigma_*)+2\{D(\sigma_*\|\rho)-D(F\sigma_*\|F\rho)+D(E\sigma_*\|E\rho)\}
\ge D(\rho\|\sigma_*).
}
\tag{11.2}
\]

证明用 log sigma_*−log rho=A_F−log Z，且 TrrhoA_F=t_F(rho)。这是既有 quantum BA/Gibbs 变分方法的本得分特化，不声称首创。没有用于本题的全局收敛结论。

奇异输入可先明确混合 rho_delta=(1−delta)rho+delta I/d。准备分解给

\[
t_F(\rho_\delta)-t_F(\rho)\ge-4\delta\log_2d-3h_2(\delta).
\tag{11.3}
\]

因此能构造信用至少 [D(rho_delta||sigma_*)−4delta log d−3h₂(delta)]_+，但它未必为正。

### 11.2 实际模型中存在高秩、广延得分的次优局部极大态

记 h4(p)=h₂(p)+p log₂3。实际随机 Pauli 噪声给 S(B)≥S(rho)、S(E)≤nh4(p)，故

\[
S(\rho)-2nh_4(p)\le t_K(\rho)\le S(\rho).
\tag{11.4}
\]

令 epsilon 为输入在前 r 个本征值外的质量，rho_r 为归一化截断。实际 Bob 输出≥beta I，beta=(2p/3)^n。Bob 熵变化由相对熵非负界≤epsilon log₂beta^−1；环境用凹性，输入用正交谱分解，得到

\[
\boxed{
t_K(\rho)\le t_K(\rho_r)+C_{n,r}(p)\varepsilon-h_2(\varepsilon),
\quad C_{n,r}=2n\log_2\frac3{2p}+2nh_4(p)+\log_2r.
}
\tag{11.5}
\]

所以任何 rank≤r 上的全局最大态，都是完整状态空间中的非严格局部最大态：近邻的尾质量足够小时 epsilon C−h₂(epsilon)<0；rank≤r 的邻态本来也不能超过该最大值。

固定 h4(p)<1/4、取 r_n=floor2^{n/2}，则大 n 时

\[
0<\log_2r_n-2nh_4(p)\le\max_{\operatorname{rank}\rho\le r_n}t_K(\rho)\le\log_2r_n,
\]
\[
a_n-\max_{\operatorname{rank}\rho\le r_n}t_K(\rho)
\ge(1/2-2h_4(p))n-O(\log n)>0.
\tag{11.6}
\]

因此问题不是只在纯态或小维度有驻点陷阱。这个解析族不证明有正净 G，也不否定有限、支撑改变的比较；它排除“局部驻点已足以认证全局近最优”的推理。邻域半径会随 n 变小，不能把它夸大成全局搜索复杂度定理。

完整 singlet 上最大混合态还因置换不可约性成为 Gibbs 固定点。C 给出 (4p)^n>1/2 时它严格次优的实际模型证明；详见 agents/credit.md §11，不作为容量新界使用。

## 12. 最优 Hermitian 重构：辅助几何的正确范围

此前非 Hermitian 右乘 lift 的对称化不是最优可观测量。对 E=K^c、忠实 rho、sigma=E rho，定义 L_sigma(J)=(sigmaJ+Jsigma)/2，M_rho=E†L_sigma^−1E。带约束 E†J=H 的最小二阶矩为

\[
\min_{J=J^\dagger,E^\dagger J=H}\operatorname{Tr}\sigma J^2
=\operatorname{Tr}H M_\rho^{-1}(H),
\quad J_*=L_\sigma^{-1}E(M_\rho^{-1}H).
\tag{12.1}
\]

证明是忠实加权内积下的法方程：可行增量 J−J_* 在约束核中，与 J_* 正交。超额方差 nu=TrsigmaJ²−TrrhoH²≥0，是实际不可忽略的重构噪声。

对 k 个实际浴位置的 J，物理 Bob 保留系数 lambda^k 和 Schatten 不等式给

\[
\nu_\rho(J)\ge\frac{\lambda^{2k}}2\operatorname{Var}_\rho(H).
\tag{12.2}
\]

完整证明（包括等 H 期望纯态分解及 singlet 压缩的额外正项）见 agents/audit.md、agents/physical.md。该式没有最小输入谱地板。但完整参考耦合版本的零噪声空间含 I_A⊗B(memory)，不能把普通方差界无条件提升。

原始 nu 也不能单独由局部得分亏损支付：实际低噪 K4 有忠实最优态，亏损为0，而非标量 H 的 nu 严格正。必须比较带 Bob 项的完整 signed 缺陷。正根/Lüders 弱探针的纯化距离定理只针对该指定实现，不是允许任意浴条件酉后的不变“物理扰动下界”。这些辅助结果没有替代第6节的有限得分比较。

## 13. 本轮到最终 tight bound 之间仍缺什么

本轮把此前模糊的共同操作明确为：

1. 实际加权右乘，构造两个成功均保持 K 的平衡检验。
2. 同一失败相干去卷积，明确随机酉 Bob 返回及二元熵成本。
3. 同一检验的成功局部信用、第二块 steering 信用与两基价格差。
4. 无需边缘近最优的联合响应窗口和任意有限分支历史预算。

但式 (2.2) 的证书消去仍在；(6.9) 不保证存在某个方向收缩 Xi；(7.7) 表明停在首次失败的平均返回可能仍很接近原输入。原始 Xi 的好符号也不控制局部最优值变化后的净 G。

因此还需要新的统一选择/比较规律：

> 对扣除明确局部信用后仍竞争的实际输入，真实归一化误差核为何允许选择置换控制、有限比较输入或更一般实际方向，使交叉边界收益被可回收信用支付；若不能有效选择，为何未选择部分有一个显式、可累计的上界？

这个量应由同一误差方向的 T_2−m tau2、实际双基价格差、失败去卷积及局部得分响应共同决定。不能只让普通熵核、RLD 谱、单点梯度或任意共同记忆比较变得精确。

还可以把残余困难直接写在新的、已精确识别的物理信道上。记 a_f=max t_Ff、b_f=max t_(Ff⊗K)、G_(f,K)=b_f−a_f−a_n。对任意 tau，有严格恒等式

\[
g_n(\tau)=\{t_{F_f\otimes K}(\tau)-a_f-a_n\}
+(a_f-a_n)
-\{t_{F_f\otimes K}(\tau)-t_{K\otimes K}(\tau)\}.
\tag{13.1}
\]

第5节控制了两个提升项各自位于 [0,e(M)]，却没有比较它们：第一个在重新选择的单块输入上最优化，第二个在原联合输入上计算。式 (13.1) 是缺口诊断，不是闭合证书；不能把未知 a_f 或 G_(f,K) 留在最终上界中。真正需要的新定理，是让这种**同一去卷积下的局部重优化响应**与**联合响应**发生可累计比较，或直接由明确候选态替代前者。

若将来从该规律推得 G_N≤B_N(p)，还须证明

\[
\varepsilon_G(n,p)=\sum_{j\ge0}\frac{B_{2^jn}(p)}{2^{j+1}n}
\]

具有可计算的消失模数。单独 B_N=o(N) 不够。另一种合法闭合是直接证明全局操作 converse 并与可达率匹配，不必强求某一种 G 尾形状。本轮没有完成其中任何一种。

## 14. 文献阅读如何影响了实际推导

本轮先按机制搜索，而非重做所有 arXiv 条目的筛查。覆盖量子统计重构、Gibbs/BA 与 Bregman 优化、热力学通道熵、反馈势与摊销、Markov 熵比较、量子纠错面积、谱端点奇异性。所有采用的文献是原始论文；每个 agent 报告记录实际读取范围与未读取内容。

| 文献 | 本轮核查位置/用途 | 不能移植的结论 |
|---|---|---|
| Ramakrishnan–Iten–Scholz–Berta, [1905.01286v4](https://arxiv.org/html/1905.01286v4) | Lemma III.2、Theorem III.3：有限 Gibbs 变分与额外收敛假设 | 本混合符号 t 不自动全局收敛 |
| He–Saunderson–Fawzi, [2306.04492v3](https://arxiv.org/pdf/2306.04492) | Bregman/relative smoothness 结构 | 凸优化全局速率不能免费用于非凹 t |
| Liu–Hayashi, [2601.09301v1](https://arxiv.org/pdf/2601.09301) | §II 的后验认证与单调性条件 | 单调更新不是全局认证 |
| Hirche, [2610.03706v1](https://arxiv.org/html/2610.03706v1) | Hermitian smoothing、complete channel order、BKM | 共同记忆阶不解决本题交叉边界 |
| Zhu–Wang, [2607.24693v3](https://arxiv.org/html/2607.24693v3) | S2–S6 的完整可观测量与正确权重 | 非 Hermitian 代数重构不等于物理方差比较 |
| D’Ariano–Perinotti, [quant-ph/0610058](https://arxiv.org/abs/quant-ph/0610058) | 加权最优重构/数据处理 | 重构误差不自动成为容量支付 |
| Faist–Berta–Brandão, [1911.05563v3](https://arxiv.org/html/1911.05563v3) | Proposition 4.1：共同条件熵与 SSA 的加性证明 | 本题 Bob/环境使用交叉条件，不能复制符号 |
| Wilde, [2610.04831v1](https://arxiv.org/html/2610.04831v1) | §3–4：实际保留纠缠与精确摊销 | 原任务为经典反馈通信/随机性，不是本量子容量 |
| Berta–Sutter–Walter, [1909.02383](https://arxiv.org/abs/1909.02383) | 熵—矩阵指数对偶及系数条件 | 混合正负系数不自动满足 BL 定理 |
| Mandal–Gökduman–Pfister, [2610.22710v1](https://arxiv.org/html/2610.22710v1) | §5.2：真实互补输出与面积 converse | stabilizer correction classes 不覆盖所有本输入 |
| Siddhu, [2003.10367](https://arxiv.org/abs/2003.10367) | 原文熵 log-singularity 机制，辅助辨认支撑边界 | 不把相干信息符号直接套给 t=2I_c−S |
| Datta–Hirche–Winter, [1810.03644v3](https://arxiv.org/html/1810.03644v3) | §V：隐私 funnel 的正则化与凸性区别 | 一个凸 tradeoff 不代表所需张量化 |

其他 agent 阅读的 operator/statistical 与高温 score-matching 材料见各报告，不宣称读过这些论文的全部证明。未成功读取的命中未用作依据。没有以文献类比代替上述实际构造。

## 15. 核查、数值诊断与文件使用

主要结果来自解析证明。A/B/C/D/E 及主控交叉核查了平衡仪器、完整参考记录、旁观比较、二元熵返回、两基/steering 恒等式与二阶价格。模型同源交叉核查不是外部独立验证。

仅运行一个实际 K4、p=0.137、两位置 swap、epsilon=0.003 的针对性诊断；没有扫描小块优化或拟合 G 包络。

- 仪器完备性残差约 5.15×10^−15；成功 intertwiner 残差约 2.69×10^−16。
- 新失败概率约 0.0031948763；此前同强度单成功构造的最坏失败包络约 0.1097903420。这个对照只检查已解析的尺度改进。
- 同输入失败得分提升约 0.01690775，二元熵通用上界约 0.05542727；Bob 返回残差约 8.48×10^−15。
- 两基信用恒等式残差约 1.95×10^−14；Gibbs 有限相对熵恒等式残差约 1.55×10^−15。
- 归一化核给的 CP 成本与最小右乘范数平方相差约 3.1×10^−12。
- 同一实际模型的两方向、两层返回树只用于核查有限 resolvent 与得分替换：26 个明确叶子，返回通道残差约 2.60×10^−16；实际后验 Holevo 约 4.55×10^−5，解析预算约 3.98×10^−4。没有据此外推 n。

这些是浮点实现检查，不是优化器全局证书、有向区间证书或容量数据。p=1/5 没有作为任何证明判据。

运行：

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verification/verify_round29.py

文件结构：本报告为主线；agents/ 保存五份完整推导、方法范围反例及后续精化；prerequisites/ 保存本轮实际使用的 R27、R28 与上一轮 focused 报告，不宣称含全部历史；verification/ 保存单次针对性脚本与结果。

**本轮结论：共同操作与失败支付机制已有实质改进，最终控制量与失败相干也已明确。有效 G_n 尾界和最终 tight m/n 仍是未解部分。**
