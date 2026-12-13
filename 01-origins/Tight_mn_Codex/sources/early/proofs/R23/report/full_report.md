# 第二十三轮：支付条件化的代价，定位联合收益的曲率缺口

本轮完成四路推导、原始文献核查和交叉审查，得到三项全块长正面结构及几项实际模型中的障碍。**尚未证明实际 \(G_n\) 的有效消失尾界，也没有闭合最终 tight \(\sup m/n\)**。本轮没有新增经过全局优化认证的容量数值区间。下面的结果依靠解析证明；有限矩阵与整数证书用于核对实现和常数。

最关键的推进是：真实环境条件化具有一个非负凹的逻辑价格，其梯度给出能沿真实历史树累计的正算子预算。低信息量的经典噪声记录还可同时支付完整逻辑价格与外部局部重优化。这些结果解决了此前若干条件化接口问题。**剩余困难已能准确写成：逻辑价格的曲率，在两个真实噪声块联合使用时，能比两个局部曲率多出多少。**梯度正性本身不能限制这部分额外收益。

## 1．固定问题、符号与依赖

所有熵与相对熵以 bit 为单位，\(\ln\) 是自然对数。保留原来的单向任务。物理信道是
\[
\mathcal N_p=(1-p)\mathrm{id}
       +\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
 \qquad 0<p<\tfrac14.
 \tag{O23.1}
\]
这里 \(p\) 是三个非平凡 Pauli 误差的**总概率**。参数一致性结论在任意事先声明的紧区间 \(I=[p_-,p_+]\Subset(0,1/4)\) 上陈述。\(p=1/5\) 不承担任何证明作用。

偶数 \(n\) 下，\(A_n=M_{n,0}\) 表示完整物理 singlet 空间，\(V_n\) 为其实际嵌入，
\[
d_n=\frac1{n/2+1}\binom n{n/2},\qquad
 K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
 \tag{O23.2}
\]
\(B\) 是接收端，\(E\) 是**完整真实互补环境**，\(R\) 完全纯化输入。定义
\[
\begin{aligned}
 t_K(\rho)&=2S(B)-2S(E)-S(\rho)\\
 &=S(\rho)-2I(R:E)=2I(R:B)-3S(\rho),\\
 a_n&=\max_{\rho\in\mathcal D(A_n)}t_K(\rho),\\
 b_n&=\max_{\tau\in\mathcal D(A_n\otimes A_n)}t_{K\otimes K}(\tau),\\
 G_n&=b_n-2a_n\ge0,\qquad f_n=a_{2n}-b_n\ge0.
 \end{aligned}
 \tag{O23.3}
\]
\(A_n\otimes A_n\) 是 \(A_{2n}\) 的合法子空间，不与完整后者相等。

沿用已建立的操作归约与极限，而不把它们计为本轮新证明：
\[
R_\to(p)=Q(\mathcal N_p)=\lim_n a_n/n,
 \tag{O23.4}
\]
\[
R_\to(p)-a_n/n
 =\sum_{j\ge0}\frac{f_{2^jn}}{2^{j+1}n}
  +\underbrace{\sum_{j\ge0}\frac{G_{2^jn}}{2^{j+1}n}}_{T_G(n,p)}.
 \tag{O23.5}
\]
第一项已有显式融合误差控制。\(T_G\to0\) 的定性结论已知；本轮仍要求一个**不依赖未知容量的、可计算且趋零的上界**。重新证明极限存在或只得到一个精确表示，不能完成这个目标。

## 2．真实环境切割的准确价格

给任意实际信道 \(F:A\to B\) 的 Stinespring 等距 \(W:A\to BE\)，用环境上的正交投影 \(\Pi_j\) 作分析切割。令
\[
E_j=W^\dagger(I_B\otimes\Pi_j)W,\quad
 L_j=\sqrt{E_j},\quad
 W_j=(I_B\otimes\Pi_j)WE_j^{-1/2}.
 \tag{O23.6}
\]
逆只取于支撑上。概率与输入后验为 \(q_j=\operatorname{Tr}E_j\rho\)、\(\eta_j=L_j\rho L_j/q_j\)。同一个 \(W_j\) 定义分支接收端 \(F_j\) 及其完整互补信道，不能分别拼凑两者。

非选择切割不改变 \(RB\)，每个条件分支仍纯。于是三个熵差依次是
\[
\begin{aligned}
 S(\rho)-\sum_jq_jS(\eta_j)&=I(J:R),\\
 S(B)-\sum_jq_jS(B_j)&=I(J:B),\\
 S(E)-\sum_jq_jS(E_j)&=I(J:RB).
 \end{aligned}
 \tag{O23.7}
\]
代回目标函数得严格恒等式
\[
\boxed{t_F(\rho)=\sum_jq_jt_{F_j}(\eta_j)-\mathcal P(\rho),
 \quad\mathcal P=I(J:R)+2I(J:R|B)\ge0.}
 \tag{O23.8}
\]
\(\mathcal P\le3H(J)\)。旗标只用于证明记账；将其免费送给 Bob 会改变容量任务。

量子边界 \(C\) 必须另算。对
\(t_{F|C}=2S(B|C)-2S(E|C)-S(A|C)\)，修正是
\(\mathcal P_R-\mathcal P_C\)，没有统一正号。D 给出真实 \(K_4\) 模块及其任意多次合法平铺，使这项为负且广延。以下正算子结论指未条件化、完整纯化下的 \(\mathcal P\)，不偷换成该差值。

## 3．本轮最直接的支付定理：低信息噪声记录

真实 Pauli 误差字 \(P\) 服从乘积分布
\(w(P)=(1-p)^{n-|P|}(p/3)^{|P|}\)。令 \(J\) 是从 \(P\) 得到的任意经典随机记录，\(\nu_j=\operatorname{Law}(P|J=j)\)，并定义
\[
\mathcal I=I(P:J)=\sum_jq_jD(\nu_j\|w).
 \tag{O23.9}
\]
加入独立随机位可使 \(H(J)\) 任意大，故主定理使用 \(\mathcal I\)，不错误地假设 \(H(J)\le H(P)\)。

逐坐标最大耦合、Pinsker 与经典链式法则给
\[
\mathbb E d_H(P,Q)\le
 \sqrt{\frac{n\ln2}{2}D(\nu_j\|w)}.
 \tag{O23.10}
\]
Pauli 位移 \(\Delta=P^{-1}Q\) 的熵满足
\(H(\Delta)\le n\phi(\mathbb E d_H/n)\)，其中
\[
\phi(x)=h_2(\min\{x,3/4\})
              +\min\{x,3/4\}\log_2 3.
 \tag{O23.11}
\]
保留完整参考、通过受控 Pauli 位移比较两端，已知熵输运机制给 \(|t_{\nu_j}(\rho)-t_w(\rho)|\le2H(\Delta)\)。先平均再用 Jensen，得到全输入一致的
\[
\boxed{\mathbb E_j\sup_\rho|t_{\nu_j}(\rho)-t_w(\rho)|
 \le C_{\rm flag}(n,\mathcal I)
 :=2n\phi\left(\sqrt{\frac{\ln2\,\mathcal I}{2n}}\right).}
 \tag{O23.12}
\]
分支效应为 \(q_jI\)，所以输入后验正好仍是 \(\rho\)。设 \(a=\max t_w\)、\(a_j=\max t_{\nu_j}\)，\(\delta(\rho)=a-t_w(\rho)\)。由匹配恒等式立刻有
\[
\boxed{\mathbb E_j[a_j-t_{\nu_j}(\rho)]+\mathcal P(\rho)
 =\mathbb E_j a_j-t_w(\rho)
 \le\delta(\rho)+C_{\rm flag}(n,\mathcal I).}
 \tag{O23.13}
\]
这是对**外部局部重优化与逻辑价格的共同支付**。整个逐步披露记录只计一次 \(I(P:J)\)，没有树深因子，也没有除以小分支概率。

\(\mathcal I=O(\log n)\) 时，成本为
\(O(\sqrt n(\log n)^{3/2})\)，归一化后可沿 dyadic 尺度有效求和。固定误差重量、Pauli type、Gaussian 计数规约本身在第十八轮已有；本轮新增的是包括重优化的共同支付，不能重复计算旧成果。

两块的精确后续接口如下。外部局部最优态为 \(\alpha_i\)，原联合最优态为 \(\tau_*\)，局部旗标独立。令
\[
A_{jk}(\tau)=t_{F_{1j}\otimes F_{2k}}(\tau)-a_{1j}-a_{2k}.
\]
完整记账得到
\[
\boxed{G_n\le\mathbb E_{jk}A_{jk}(\tau_*)
       -\mathcal P_{12}(\tau_*)+C_1+C_2.}
 \tag{O23.14}
\]
\(A_{jk}\) 包含两个分支边缘的实际 regret，不能丢弃后再要求其它量补偿。取平凡旗标成本为零，但剩余项就是原问题；因此 (O23.14) 是有代价的规约接口，尚不是尾界。

## 4．从标量价格到历史树的正算子预算

把真实切割记录相干复制到 \(J\)，得到实际等距
\(U:A\to BJE'\)。\(E'\) 单独是被 pinching 后的环境，\(JE'\) 联合保留原相干。纯化给出
\[
I(R:J|B)=S(J|B)+S(J|E'),\quad
 I(R:J)=S(J)+S(J|BE').
 \tag{O23.15}
\]
右侧状态均为输入的固定线性像。条件熵凹性证明 \(\mathcal P(\rho)\) 是输入上的非负凹函数。作一次齐次延拓，并在合法支撑上取忠实参考 \(\beta\)。定义
\[
Z_{F,\beta}=\log\beta
       +2F^{c\dagger}(\log F^c\beta)
       -2F^\dagger(\log F\beta).
 \tag{O23.16}
\]
直接微分匹配恒等式得到
\[
\mathcal L_{\beta}=\nabla\widehat{\mathcal P}(\beta)
 =\sum_jL_j^\dagger Z_{F_j,\beta_j}L_j-Z_{F,\beta}.
 \tag{O23.17}
\]
凹函数的切平面在其上方，齐次性给 Euler 恒等式；因价格非负，故
\[
\boxed{\mathcal L_\beta\ge0,\quad
 \mathcal P(\rho)\le\operatorname{Tr}\rho\mathcal L_\beta,
 \quad\operatorname{Tr}\beta\mathcal L_\beta=\mathcal P(\beta).}
 \tag{O23.18}
\]
对一棵**真正逐次组成的高效匹配 instrument 树**，\(K_h\) 为根到节点的输入算子，\(\beta_h\) 为其参考后验。链式微分给
\[
\boxed{\mathcal L_{\rm tree,\beta}
    =\sum_{h\text{ 内部}}K_h^\dagger\mathcal L_{h,\beta_h}K_h\ge0,
 \quad\operatorname{Tr}\beta\mathcal L_{\rm tree,\beta}
       =\mathcal P_{\rm tree}(\beta).}
 \tag{O23.19}
\]
若 \(\beta\ge q\rho\)，则总预算
\[
\operatorname{Tr}\rho\mathcal L_{\rm tree,\beta}
       \le\mathcal P_{\rm tree}(\beta)/q
 \tag{O23.20}
\]
只支付一次。它保留了真实权重和全参考系统，解决的是历史树的梯度预算。\(\mathcal P_{\rm tree}(\beta)\) 仍需独立有效上界；用未知 \(nQ-a_n\) 代替，会把原尾界重新带回来。

## 5．真正剩下的是曲率的联合增益

定义非负的凹价格切平面差
\[
\mathcal B_{\mathcal P}(\rho\|\beta)
 :=\operatorname{Tr}\rho\mathcal L_\beta-\mathcal P(\rho).
 \tag{O23.21}
\]
它有一个完全显式的相对熵表达。记 \(D_X\) 为同一等距 \(U\) 下 \(\rho,\beta\) 的 \(X\) 输出相对熵，则
\[
\boxed{\mathcal B_{\mathcal P}
 =D_A+D_J-D_{BE'}
       +2(D_{BJ}-D_B)+2(D_{JE'}-D_{E'})\ge0.}
 \tag{O23.22}
\]
每个符号均由数据处理支持：\(D_A-D_{BE'}\ge0\)、\(D_J\ge0\)，另外两项也是取偏迹的相对熵损失。这比一条抽象凹性更具体，但其正号可以贡献联合优化优势。

任意两个局部匹配切割满足
\[
\mathcal B_{\mathcal P_{12}}(\tau\|\beta_1\otimes\beta_2)
 -\sum_i\mathcal B_{\mathcal P_i}(\tau_i\|\beta_i)
 =\sum_i\mathcal P_i(\tau_i)-\mathcal P_{12}(\tau)\ge0.
 \tag{O23.23}
\]
对 scalar-effect 的 Pauli 旗标，该差精确为
\[
2\{I(B_1J_1:B_2J_2)-I(B_1:B_2)\}
 +2\{I(E_1:E_2)-I(E_1':E_2')\}.
 \tag{O23.24}
\]
联合解码能降低揭噪的逻辑价格；这里的两个数据处理差描述它的来源。它们需要被上界，不能当成自动提供补偿的负项。

把全部 Pauli 误差揭出时，叶子信道为等距，\(t_j(\rho)=S(\rho)\)，所以 \(\mathcal P=2\ell\)，\(\ell=I(R:E)\)。设 \(\alpha\) 为局部精确最优态，\(\sigma=\alpha\otimes\alpha\)。在明确的支撑面 \(\operatorname{supp}\alpha\otimes\operatorname{supp}\alpha\) 内，局部最优性给 \(Z_{K\otimes K,\sigma}=2a_n I\)。从而
\[
\boxed{t_{K\otimes K}(\tau)-2a_n
 =\mathcal B_{2\ell}(\tau\|\sigma)-D(\tau\|\sigma).}
 \tag{O23.25}
\]
于是这个支撑面内的缺口准确缩为
\[
\boxed{\mathcal B_{2\ell}(\tau\|\alpha\otimes\alpha)
        \le D(\tau\|\alpha\otimes\alpha)+h_n.}
 \tag{O23.26 OPEN}
\]
单块版本的 \(h_n=0\) 正是局部最优性；**双块的有效近似张量化尚未证明**。若 \(\alpha\) 不满秩，这不覆盖面外联合输入。满秩修复会产生仿射项与参考 regret，必须继续支付；本报告保留这一边界问题，不将 (O23.26) 声称为无条件等价于全部 \(G_n\) 的结论。

有一个更适合作为全局验收标准的支撑安全版本。改取
\(\beta=\tau_1\otimes\tau_2\)，其支撑总包含 \(\tau\)；仿射项因为边缘相同而消失，无需最优性。于是对每个联合输入严格有
\[
\begin{aligned}
 t_{K\otimes K}(\tau)-2a_n
 ={}&\mathcal B_{2\ell}(\tau\|\tau_1\otimes\tau_2)
       -I(A_1:A_2)_\tau\\
 &-\sum_{i=1}^2[a_n-t_K(\tau_i)].
 \end{aligned}
 \tag{O23.26a}
\]
全输入目标应保留这些局部缺口：
\[
\boxed{\mathcal B_{2\ell}(\tau\|\tau_1\otimes\tau_2)
 \le I(A_1:A_2)_\tau
       +\sum_i[a_n-t_K(\tau_i)]+h_n.}
 \tag{O23.26b OPEN}
\]
这恢复原有 interaction-minus-deficit 恒等式，不凭改名增加一个上界。它的作用是让新的正算子与 DPI 曲率分解对准全局问题，并避免把支撑面假设藏掉。

若面内曲率界、面外支付及块长一致性最终给出 \(G_n\le C_In^\beta(\log n)^r\)、\(\beta<1\)，就可显式求和 (O23.5)。更慢但 dyadic 可求和的模量也足够。当前未得到上述任一无条件界。

## 6．利用完整表示结构得到量子边界的终端闭合

这一项使用所有 \(n\) 的完整算子模式，超出只研究低阶 \(K_4\)。实际 singlet 上的置换表示为 \((n/2,n/2)\)。已知 Kronecker 平方公式给
\[
\operatorname{End}(A_n)=\bigoplus_{\Lambda\in\mathscr L_n}V_\Lambda,
 \quad
 P_{[g]}=\sum_{\Lambda\in\mathscr L_n}
       \frac{\chi_\Lambda(g)}{f^\Lambda}\Pi_\Lambda,
 \tag{O23.27}
\]
其中 \(\mathscr L_n\) 是至多四行全偶分拆与恰四行全奇分拆，\(f^\Lambda=\dim V_\Lambda\)。它是文献已有的无重数分解，本轮不重复宣称发现。

本轮进一步证明，\(g\) 按**均匀随机置换**取样时
\[
\boxed{\mathbb E_g\|P_{[g]}-T\|_\diamond
    \le\sqrt{Q_n},\qquad
 Q_n=\sum_{\Lambda\in\mathscr L_n,\ \Lambda\ne(n)}\frac1{f^\Lambda}
    =O(n^{-2}),}
 \tag{O23.28}
\]
\(T(X)=\operatorname{Tr}(X)I/d_n\)。不是给每个分拆相同概率。关键证明有三步：

1. 不可约输入协变性使 Choi 绝对值的输出偏迹为标量，故 \(\|D\|_\diamond=\|J_D\|_1/d_n\)，没有一般估计中的指数维数损失。
2. Choi/超算子的 HS 重排和字符正交给平均平方 \(\sum_{\Lambda\ne(n)}1/f^\Lambda\)。
3. 以 \(k=n-\Lambda_1\) 分开小 \(k\) 与大 \(k\)，用首行 hook 公式和四行维数公式证明，对 \(n\ge48\)，
\[
Q_n\le e\sum_{k=2}^{11}\frac{p_{\le3}(k)}{\binom nk}
        +\frac{(n+1)^3(n+3)^6}{\binom n{12}}.
 \tag{O23.29}
\]
这提供显式有效包络；精确有限和通常明显更强。详细推导在 R23 章。

直接整维数计算得到以下辅助数值。它们验证有限维公式，不是容量优化结果：

| \(n\) | 完整模式数 | \(\sqrt{Q_n}\) | \(n\sqrt{Q_n}\) |
|--:|--:|--:|--:|
| 16 | 24 | 0.1195002660 | 1.91200426 |
| 32 | 111 | 0.0492851648 | 1.57712527 |
| 64 | 648 | 0.0232388858 | 1.48728869 |
| 128 | 4367 | 0.0113201490 | 1.44897907 |
| 256 | 31944 | 0.0055905578 | 1.43118281 |

它还能与**实际** rate-one Poisson swap walk 接起来。A 用内容公式、首行 tableau 注入与全群 Fourier 求和证明
\[
\eta_n(t):=\operatorname{TV}(\mu_t,\mathrm{Unif}(S_n))
 \le\frac12\sqrt{\exp[n^2e^{-2t/(n-1)}]-1}.
 \tag{O23.30}
\]
取 \(t=3(n-1)\ln n\) 得 \(\eta_n(t)\le\tfrac12\sqrt{e-1}\,n^{-2}\)。故按照真实终点 cycle type 条件化，平均 diamond 误差仍为 \(O(1/n)\)，即使保留任意量子记忆也成立。正确 fresh-input score 的终端误差于是为显式 \(O(1)\)，归一化为 \(O(1/n)\)，可沿尺度求和。

**这闭合了该终端的量子边界近似，尚未闭合历史主体。**原恒等式
\(W_n(t)=[t(\tau)-t(\tau_t)]-[t(\sigma)-t(\sigma_t)]\)
中，终端接近只会给 \(W_n(t)=G_n+\text{小误差}\)。不能反过来由此得到 \(G_n\) 小。此处使用 \(t_K(P_t\rho)\)，不改成具有额外 shuffle 环境的 \(t_{K\circ P_t}(\rho)\)。

## 7．三个实际障碍，确定下一步应避免什么

**原输入最优，不代表条件信道下 regret 小。**完整透露 Pauli 字后，每个输入后验均不变、所有叶子都共享同一个平坦最优输入。但原精确最优 \(\alpha_n\) 的终端 regret 为
\[
\log d_n-S(\alpha_n).
 \tag{O23.31}
\]
所有 singlet 单自旋边缘为 \(I/2\)。互信息链式法则给
\(I(R:B^n)\le n[2-h_4(p)]\)，其中 \(h_4=h_2+p\log_2 3\)。结合 \(t(\alpha_n)\ge0\) 可在整个 \([1/8,1/4)\) 得
\[
\log d_n-S(\alpha_n)>n/8-2\log_2(n+1).
 \tag{O23.32}
\]
此前操作极限还给 \(I(R:E)_{\alpha_n}=o(n)\)，但 (O23.31) 仍广延。这否定只靠原 regret、输入相对熵或小逻辑价格支付全部叶子重优化；不否定共同支付 (O23.13)。

**低信息旗标无法免费制造可降解结构。**考虑精确定义的误差依赖量子旗标扩张
\[
\widehat K(\rho)=\sum_Pw_PPV_n\rho V_n^\dagger P^\dagger
                          \otimes\sigma_P^F.
 \tag{O23.33}
\]
对任意输入，
\[
I_c(\widehat K,\rho)-I_c(K,\rho)
   =I(R:F|B)\le I(RB:F)\le I(P:F).
 \tag{O23.34}
\]
最后一步保留 \(RB\leftarrow P\to F\) 的 cq Markov 结构。

令 \(r_-=4p_-/3\)、\(\delta_-=r_-^4\)、\(C_I=\log_2(16/\delta_-)\)，选
\[
q_I=2^{-(C_I+1)/\delta_-}>0.
 \tag{O23.35}
\]
实际 \(K_4\) 含概率至少 \(\delta_-\) 的完全替换支，该支的环境完整保留逻辑输入。对两个正交逻辑纯态的 \(q_I\) 混合，环境 Holevo 信息至少 \(\delta_-h_2(q_I)\)，Bob 的至多 \(q_IC_I\)，故 \(I_c\le-q_I\)。平铺 \(m=\lfloor n/4\rfloor\) 个模块得到合法完整 singlet 输入，\(I_c(K_n)\le-mq_I\)。可降解信道必须对任意输入 \(I_c\ge0\)，因而
\[
\boxed{I(P:F)\ge\lfloor n/4\rfloor q_I.}
 \tag{O23.36}
\]
若某 degrading map 的 half-diamond 误差不超过 \(\epsilon\)，以维数 \(2^m\) 的见证参考用条件熵连续性，得
\[
I(P:F)\ge m(q_I-\epsilon)
       -\tfrac12(1+\epsilon)h_2\!\left(\frac\epsilon{1+\epsilon}\right).
 \tag{O23.37}
\]
常数可能很小，但对任意固定正噪声紧区间显式且严格。它约束上述 error-controlled 扩张，不覆盖任意带跨 Pauli 相干的扩张，也不意味着其它条件结构规约不可能。可降解性本身也不自动推出目标 \(t=2I_c-S\) 单字母可加。

**一个经典位不代表一个简单量子切口。**D 在实际替换支中用线性擦除码构造一个二值全局环境切割：\(H(J)\le1\)、根输入是两块乘积纯态、\(\mathcal P_R=0\)，但概率加权的后验块间互信息为 \(\Omega(n)\)，效应的跨块 operator Schmidt rank 指数大。满秩乘积修复后仍保留广延互信息，而逻辑价格趋零。这严格属于**非局部、非乘积切割**，也不声称根是大块精确最优；它说明一般量子切割须保留效应几何，不能只记录旗标熵。详细构造、子空间不变性和整数证书见 D23.7。

## 8．文献提供的操作与未提供的桥梁

本轮阅读范围包括环境观测与 flagged extension、形成纠缠势函数与 potential capacity、经典熵输运、量子相对熵链式法则、Bregman 优化及有限群表示。原始材料的具体读取位置与假设逐项列在文献章。主要迁移是：

- Wilde 的形成纠缠势函数和 Winter-Yang 的 potential capacity 提醒我们保留**同一优化中的信息与资源支付**。其任务和本题的量子容量不同，现成定理不能直接替代本题 converse。
- 经典乘积输运可严格支付低信息误差记录；其结论不包含完整量子边界的熵曲率张量化。本轮后者仍未证明。
- 单字母量子相对熵链式结果有参考依赖的 ensemble、恢复迹条件等假设，不能把它改写成免费共同输入后验。
- 有限群无重数分解与实际 singlet 不可约协变性确实提供了全量子记忆的终端 diamond 控制。它解决了一个真实接口，但不能丢弃此前累计的 signed 熵流。

## 9．对最终目标的推进与下一步的严格验收标准

本轮明确推进的是：条件化成本可支付、历史树梯度能闭合、终端量子边界能以显式小误差处理；同时排除了低信息旗标直接降解和无几何记录的全局二值切割这两条捷径。**尚缺的主体是不等式 (O23.26) 及其面外扩展，或能替代它的真实带符号累计定理。**

具体应优先以全输入 (O23.26b) 为共同目标；(O23.26) 适合作为保留支撑条件的局部试验。若这些估计与已知融合尾最终给出有效消失包络，再配合有限块全局优化的上下证书，就能得到任意给定精度的率区间。这不自动等于一个单字母闭式公式；本轮既没有该包络，也没有新增该数值区间。

下一步应围绕一个定量判据集中资源：能否在原噪声权重、完整参考与完整 singlet 几何下，证明“联合价格的额外曲率”不超过输入相对熵预算加上显式、dyadic 可求和的次线性项。可以先证明近最优输入或实际可达条件信道上的版本，但必须给出从该版本覆盖全优化的误差证明。

四路分工宜以此共同目标组织：A 处理支撑面外的统一合法比较；B 估计同一真实切割下的 DPI 曲率损失；C 将它与正算子树预算接成 signed 全局不等式；D 攻击近纯态、高秩和量子秘密共享式反例，并将候选不等式转成可证伪的有限证书。完整类随机化结果现已可作为终端工具，暂不再把主要算力投到重复证明终端混合。编码只作为饱和与反例测试，不作为穷举 converse 的主体。

只有当所得 \(h_n\) 连同支撑修复误差能给出
\(\sum_j h_{2^jn}/(2^{j+1}n)\) 的显式消失包络时，才计为对最终有效尾界的闭合。本轮未达到这一验收线。



\clearpage

# Round 23 A: paid conditioning and actual shuffle classes

All logarithms and entropies are in bits. Every supremum below is over the stated common legal input domain; no decoder receives an environment flag for free. The main positive results are A23.4 (a depth-free paid external-regret bound for low-information classical Pauli flags), A23.8 (a sublinear reduction of the actual fresh-input shuffle score to endpoint conjugacy classes), and A23.10-11 (an explicit full-group mixing bound and an `O(1)` long-endpoint score closure, using root's average-class diamond theorem, with arbitrary quantum boundary). None bounds the remaining root signed gain. An effective vanishing bound on the actual `T_G` remains open.

The classical transport estimate, random-unitary displacement identity, and fixed-weight Pauli application have antecedents already proved in Round 18, `root/ENTROPIC_ERROR_TRANSPORT.md`. The arbitrary diagonal-flag adaptation inequality and actual history class-conditioning application are derived here. The full operator representation used in A23.9 is inherited from Round 17, not a new representation-theoretic theorem.

## A23.1. Model, the matched branch identity, and the quantum boundary

Let `F:A -> B` have a fixed complete Stinespring isometry `W:A -> B E`. For an efficient environment instrument `C_j:E -> E_j` satisfying

\[
\sum_j C_j^\dagger C_j=I_E,
\qquad L_j=(I_B\otimes C_j)W,
\qquad D_j=L_j^\dagger L_j,
\tag{A1}
\]

put `q_j=Tr(D_j rho)`. If `q_j>0`, define, with inverses only on support,

\[
\eta_j=\frac{\sqrt{D_j}\rho\sqrt{D_j}}{q_j},
\qquad W_j=L_jD_j^{-1/2}.
\tag{A2}
\]

`W_j` is an isometry on `supp D_j`. The SAME `W_j` defines the receiver branch `F_j` and its complement. If `R` purifies `rho`, `(I_R L_j)|psi>` is a purification of the actual branch input `eta_j`, up to an isometry on its purifying system. All zero-probability terms have their usual zero subnormalized interpretation.

Let `omega_JRB` be the post-instrument cq state with the residual environment traced out. Its `RB` marginal is the original `RB` state, since `sum C_j^dagger C_j=I`. Write

\[
\chi_X=I(J:X)_\omega=S(X)-\sum_jq_jS(X_j).
\tag{A3}
\]

Full branch purity gives `S(eta_j)=S(R_j)` and `S(E_j)=S(RB_j)`. Consequently

\[
\begin{aligned}
\sum_jq_jt_{F_j}(\eta_j)-t_F(\rho)
&=-2\chi_B+2\chi_{RB}+\chi_R\\
&=I(J:R)+2I(J:R\mid B)=:\mathcal P_R.
\end{aligned}
\tag{A4}
\]

Thus

\[
\boxed{t_F(\rho)=\sum_jq_jt_{F_j}(\eta_j)-\mathcal P_R,
\qquad 0\le\mathcal P_R\le3H(J).}
\tag{A5}
\]

The upper bound follows because `J` is classical: each mutual information or conditional mutual information in (A4) lies between zero and `H(J)`. This argument is valid for the efficient instrument (A1), not only orthogonal projectors. An inefficient instrument must retain its additional Kraus index coherently in the residual environment, or refine the outcome; otherwise branch purity and the score are changed.

Now retain an arbitrary untouched quantum system `C`, with `R` purifying `CA`. Define the helper functional, with the TRUE matched environment,

\[
t_{F\mid C}(\rho_{CA})
=2S(B\mid C)-2S(E\mid C)-S(A\mid C).
\tag{A6}
\]

Global purity gives the useful exact expression

\[
t_{F\mid C}
=2S(BC)-2S(RB)-S(R)+S(C)
=2[I(R:B)-I(C:B)]-3[S(R)-S(C)].
\tag{A7}
\]

Substituting branch entropies, as in (A3), yields

\[
\boxed{
t_{F\mid C}(\rho)
=\sum_jq_jt_{F_j\mid C}(\eta_j)
-[\mathcal P_R-\mathcal P_C].}
\tag{A8}
\]

The quantum boundary correction can have either sign. It cannot be replaced by the nonnegative quantity `P_R`. If all effects `D_j=q_j I`, then the branch `RC` state is unchanged, `I(J:R)=I(J:C)=0`, and

\[
\mathcal P_R-\mathcal P_C
=2[I(J:R\mid B)-I(J:C\mid B)],
\qquad |\mathcal P_R-\mathcal P_C|\le2H(J).
\tag{A9}
\]

These are analysis identities. They do not turn the instrument into an allowed resource in the original one-way protocol.

## A23.2. Exact composition and the common-root constraint

For a nested efficient instrument, an entire history `h` has an unnormalized map

\[
L_h=(I_B\otimes C_h)W,
\qquad M_h=C_h^\dagger C_h,
\qquad 0\le M_h\le I_E.
\tag{A10}
\]

At a refinement `h -> hk`, the effects satisfy

\[
M_{hk}=C_h^\dagger D_{k\mid h}^\dagger D_{k\mid h}C_h,
\qquad \sum_kM_{hk}=M_h.
\tag{A11}
\]

The unnormalized receiver subchannel is therefore a CP map dominated by the original channel in CP order. For a minimal Kraus list `A_i` of `F`, write the full-column-rank Choi factor `V=[|A_1>> ... |A_r>>]`, so `J_F=VV^dagger`. Every CP subchannel `S <=_CP F` satisfies

\[
J_S=VQV^\dagger,\qquad 0\le Q\le I_r.
\tag{A12}
\]

Proof: the order implies `supp J_S subset ran V`; apply the inverse congruence by the left inverse `(V^dagger V)^{-1}V^dagger`. Conversely (A12) immediately gives `0 <= J_S <= J_F`. For `W=sum_i A_i tensor |i>`, an environment effect `M` gives

\[
F_M(X)=\sum_{i,k}\langle k|M|i\rangle A_iXA_k^\dagger,
\qquad J_{F_M}=VM^{\mathsf T}V^\dagger.
\tag{A13}
\]

Thus (A12) is precisely the finite-dimensional CP Radon-Nikodym theorem, with `Q=M^T` in this convention. The environment effect is unique in minimal coordinates. This is an exact dictionary, not an entropy bound.

One cannot compose normalized posterior inputs while discarding noncommutative polar factors. If the first input effect is `D_h` and the normalized child effect is `G_hk`, then the root effect is

\[
D_{hk}=\sqrt{D_h}G_{hk}\sqrt{D_h},
\qquad \sqrt{G_{hk}}\sqrt{D_h}=U_{hk}\sqrt{D_{hk}}.
\tag{A14}
\]

The sequential posterior is `U_hk eta_hk U_hk^dagger`. The residual matched channel must absorb the inverse polar isometry. Formula (A14) is just polar decomposition, and is generally not a commuting Bayes update.

There is an exact way to retain the nonanticipativity constraint for a fixed whole instrument. For its root input effects `D_h`, let

\[
V_D=\sum_h|h\rangle\otimes\sqrt{D_h},\qquad V_D^\dagger V_D=I.
\tag{A15}
\]

The compatible coherent input state is

\[
\Omega=V_D\rho V_D^\dagger,
\qquad \Omega_{hk}=\sqrt{D_h}\rho\sqrt{D_k}.
\tag{A16}
\]

Conversely, every density matrix supported on `ran V_D` has this form, uniquely, with `rho=V_D^dagger Omega V_D`. In particular, if `D_h=q_hI`, then

\[
\Omega=|\sqrt q\rangle\langle\sqrt q|\otimes\rho,
\qquad \eta_h=\rho\quad(q_h>0).
\tag{A17}
\]

Independent branchwise input optimization drops exactly this common-root restriction, even when all Bayesian input divergences are zero.

For product channels `F_1 tensor F_2` in minimal product environment coordinates, a nonzero dominated branch CP map factors as `S_1 tensor S_2` if and only if its environment effect factors as `M_1 tensor M_2`, up to the harmless reciprocal scalar rescaling of the two factors. To prove necessity, apply the two local inverse Choi congruences in (A12) to `J_S1 tensor J_S2`; sufficiency follows from (A13). Domination implies the factor supports are contained in the corresponding local Choi supports. Since `||M_1|| ||M_2||<=1`, the factors can be rescaled so that each is an effect. Thus product environment cuts preserve product posterior/comparison structure; an arbitrary coherent global cut need not. The actual global-cut counterexamples and the signed product-cut interaction identity are treated independently by D and B.

## A23.3. Product transport and entropy of the physical displacement

Let `w=product_i w_i` be a product law on the four Pauli labels (modulo phase), and let `nu` be any law with `D(nu||w)<infinity`. Sequentially, given the entire past, maximally couple

\[
Q_i\sim\nu_i(\cdot\mid Q_{<i}),\qquad P_i\sim w_i.
\tag{A18}
\]

The coupling kernel depends on `Q_<i`, but its `P_i` marginal is always `w_i`, independent of the entire past. Hence `P` has product law `w`, while `Q` has law `nu`. Binary Pinsker in bits and the relative-entropy chain rule give

\[
\begin{aligned}
d:=\mathbb E\,d_H(P,Q)
&=\sum_i\mathbb E_\nu\operatorname{TV}(\nu_i(\cdot\mid Q_{<i}),w_i)\\
&\le\sum_i\sqrt{\frac{\ln2}{2}\,\mathbb E_\nu
D(\nu_i(\cdot\mid Q_{<i})\Vert w_i)}\\
&\le\sqrt{\frac{n\ln2}{2}D(\nu\Vert w)}.
\end{aligned}
\tag{A19}
\]

Let `Delta=QP^{-1}` modulo Pauli phase. At coordinate `i`, set `delta_i=Pr(Delta_i != I)`. Defining the increasing concave saturated function

\[
\phi(x)=h_2(\min\{x,3/4\})+
\min\{x,3/4\}\log_2 3,\qquad x\ge0,
\tag{A20}
\]

we obtain

\[
H(\Delta)\le\sum_i[h_2(\delta_i)+\delta_i\log_2 3]
\le\sum_i\phi(\delta_i)\le n\phi(d/n).
\tag{A21}
\]

Saturation matters: the unsaturated four-letter expression decreases above `3/4`, so substituting an upper bound on `d` there is invalid. The function in (A20) has value `2` beyond `3/4` and is increasing on its whole domain.

For the SAME input `rho`, a full purifier `R`, and any fixed physical isometric embedding, consider the two coupled receiver states with `Delta` retained. They are related by the controlled physical Pauli unitary specified by `Delta`, and `Delta` is independent of the input and hence of `R`. Therefore

\[
I(R:B\Delta)_w=I(R:B\Delta)_\nu,
\tag{A22}
\]

and the chain rule implies

\[
I(R:B)_\nu-I(R:B)_w
=I(R:\Delta\mid B)_w-I(R:\Delta\mid B)_\nu.
\tag{A23}
\]

Each CMI is in `[0,H(Delta)]`. Since

\[
t_K(\rho)=2I(R:B)-3S(\rho),
\tag{A24}
\]

the full matched score, without any environment identification, satisfies

\[
\boxed{\sup_\rho|t_\nu(\rho)-t_w(\rho)|\le2H(\Delta).}
\tag{A25}
\]

This is the Round 18 random-unitary displacement mechanism, supplied here with the product coupling needed for arbitrary low-information flags.

For the quantum helper score (A6), use (A7) and apply (A23) separately to `I(R:B)` and `I(C:B)`. The safe bound is

\[
\boxed{\sup_{\rho_{CA}}|t_{\nu\mid C}(\rho)-t_{w\mid C}(\rho)|\le4H(\Delta).}
\tag{A26}
\]

The factor `2` from (A25) cannot be imported into this helper. A sharp generic Pauli-pair test is `Bell(R,A_1) tensor Bell(C,A_2)`, with one channel dephasing `A_1` and the other dephasing `A_2`. Coupling both dephasings by one common fair bit gives `H(Delta)=1`; their helper scores are `-2` and `+2`. This tests the claimed general helper extension; it is not presented as the iid actual-singlet root channel.

## A23.4. Low-information Pauli flags pay external local adaptation

Take the actual Pauli Stinespring isometry on any fixed legal physical input space,

\[
W_w=\sum_P\sqrt{w(P)}\,PV\otimes|P\rangle_E.
\tag{A27}
\]

A stochastic classical flag is a kernel `kappa(j|P)`. Apply the efficient diagonal environment filter

\[
C_j=\sum_P\sqrt{\kappa(j\mid P)}|P\rangle\langle P|.
\tag{A28}
\]

Its root input effect is EXACTLY scalar:

\[
D_j=W_w^\dagger(I\otimes C_j^\dagger C_j)W_w
=\sum_Pw(P)\kappa(j\mid P)I_A=q_jI_A.
\tag{A29}
\]

The branch input remains the same `rho`. The normalized matched branch is the correlated Pauli channel with error law

\[
\nu_j(P)=\frac{w(P)\kappa(j\mid P)}{q_j}.
\tag{A30}
\]

All coherences inside this law are retained in the branch complement. Only the recorded flag has been classicalized. Set

\[
\mathcal I_J=I(P:J)=\sum_jq_jD(\nu_j\Vert w)\le H(J),
\qquad
\varepsilon(n,J)=2n\phi\!\left(\sqrt{\frac{\ln2\,\mathcal I_J}{2n}}\right).
\tag{A31}
\]

For each branch construct (A18). First apply Jensen in (A21), and then average the actual mismatch means:

\[
\sum_jq_jH(\Delta_j)
\le n\phi\!\left(\frac{\sum_jq_jd_j}{n}\right)
\le n\phi\!\left(\sqrt{\frac{\ln2}{2n}\sum_jq_jD(\nu_j\Vert w)}\right).
\tag{A32}
\]

This order of averaging avoids any unjustified monotonicity substitution in an unsaturated entropy. Equations (A25) and (A32) prove the uniform estimate

\[
\sum_jq_j\sup_\rho|t_{\nu_j}(\rho)-t_w(\rho)|\le\varepsilon(n,J).
\tag{A33}
\]

Let `a=max t_w`, `a_j=max t_nu_j` on one common legal input domain, and `delta(rho)=a-t_w(rho)`. The upper bound

\[
\sum_jq_ja_j-a\le\varepsilon(n,J)
\tag{A34}
\]

follows by taking each supremum only after (A33). At an exact root optimizer `alpha`, (A5) and (A29) give

\[
\sum_jq_jt_{\nu_j}(\alpha)=a+\mathcal P_R^J(\alpha)\ge a,
\tag{A35}
\]

so the inflation in (A34) is nonnegative. For ANY legal comparison input `rho`, (A5) further yields the paid external-regret inequality

\[
\boxed{
\sum_jq_j[a_j-t_{\nu_j}(\rho)]+\mathcal P_R^J(\rho)
=\sum_jq_ja_j-t_w(\rho)
\le\delta(\rho)+\varepsilon(n,J).}
\tag{A36}
\]

Here `P_R^J=2I(J:R|B)>=0`, because `I(J:R)=0`. Both the average terminal local regret and the whole-flag logical price are paid, once, by the root local regret plus an explicit classical-transport cost. There is no inverse branch probability, root minimum eigenvalue, unknown gain, assumed optimizer structure, or growing quantum-boundary dimension in (A36).

For a sequential diagonal transcript `J=(J_1,...,J_L)`, the whole transcript is still one kernel `kappa(J|P)`. Formula (A36) applies once, with the single number `I(P:J)`. Its logical price telescopes:

\[
\mathcal P_R^J=2\sum_{\ell=1}^L I(J_\ell:R\mid BJ_{<\ell}).
\tag{A37}
\]

There is no factor `L`. Charging every prefix separately would throw away this conclusion.

For an untouched quantum helper `C`, on any common legal domain of `CA` states, equations (A26), (A8), and (A9) give the signed statement

\[
\sum_jq_j[a_{j,C}-t_{\nu_j\mid C}(\rho)]
+[\mathcal P_R^J-\mathcal P_C^J](\rho)
\le\delta_C(\rho)+2\varepsilon(n,J).
\tag{A38}
\]

Removing the signed correction gives the weaker but safe

\[
\sum_jq_j[a_{j,C}-t_{\nu_j\mid C}(\rho)]
\le\delta_C(\rho)+2\varepsilon(n,J)+2H(J).
\tag{A39}
\]

There is no positivity assertion for `P_R-P_C`.

Natural physical flags include total Pauli weight (`H(J)<=log_2(n+1)`) and complete Pauli type (`H(J)<=log_2 binom(n+3,3)`). Conditional laws are the corresponding exact microcanonical laws. Thus `epsilon=O(sqrt(n log n) log n)=o(n)`, and `epsilon(n,J)/n` is dyadically summable. The sharper deterministic-weight comparison itself is already in Round 18. For full Pauli-word revelation, `I(P:J)=H(P)=n h_4(p)` and the bound is extensive. This agrees with C's actual exact-optimizer counterexample: scalar effects and zero Bayesian input tilt do NOT permit costless independent branch reoptimization.

## A23.5. Robustness of matched cuts without inverse conditioning

This optional finite stability lemma clarifies what an approximate product-cut argument would have to prove. Let two environment POVMs on the SAME fixed bath be `M_j,N_j`, both summing to `I`, and use efficient square-root filters. Put

\[
\epsilon=\sum_j\|M_j-N_j\|_\infty,
\qquad d=\min\{1,\sqrt\epsilon\}.
\tag{A40}
\]

The square-root Holder bound `||sqrt M-sqrt N||_infty^2<=||M-N||_infty` follows directly from operator monotonicity: if `||M-N||<=a`, then `M<=N+aI`, so `sqrt M<=sqrt(N+aI)<=sqrt N+sqrt(a)I`; swap the two operators for the opposite inequality. Operator monotonicity of the square root also follows from its resolvent integral. If `U_M=sum_j |j> tensor sqrt(M_j)` is the coherent instrument isometry, then

\[
\|U_M-U_N\|_\infty^2
\le\sum_j\|\sqrt{M_j}-\sqrt{N_j}\|_\infty^2\le\epsilon.
\tag{A40a}
\]

Therefore the full flagged states, for every input and arbitrary reference, are at trace distance at most `d`. The induced input effects satisfy the same norm-sum bound; applying the same argument to their input-filter instruments shows that their subnormalized posterior cq states are also within trace distance `d`. No division by `q_j` is performed.

Let `u(d)=(1+d)h_2(d/(1+d))`. A direct Jordan-decomposition mixing argument gives, for states classical on `J`,

\[
|S(X\mid J)_\omega-S(X\mid J)_{\omega'}|
\le d\log_2\dim X+u(d).
\tag{A41}
\]

To see (A41), write the Jordan decomposition `omega-omega'=d(gamma_+-gamma_-)` and compare the two decompositions of `(omega+d gamma_-)/(1+d)=(omega'+d gamma_+)/(1+d)`. Conditional entropy's mixing correction lies between zero and the binary entropy of the mixing bit. The range of `S(X|J)` for classical `J` is `[0,log dim X]`; multiplying out the two decompositions gives (A41). With an additional arbitrary quantum conditioning system `C`, replace the first term by `2d log dim X`; this follows from the range `[-log dim X,+log dim X]`. For `n` physical qubits, `log dim A<=n`, `log dim B=n`, and the complete Pauli environment has `log dim E=2n`. Thus the averaged matched branch scores satisfy

\[
|\bar t_M-\bar t_N|\le7nd+5u(d),
\tag{A42}
\]

and the helper version is bounded by `14nd+5u(d)`. If `r` is the number of outcomes, expansion

\[
\mathcal P_Z=H(J)+2H(J\mid B)-H(J\mid Z)-2H(J\mid BZ)
\tag{A43}
\]

gives `|P_Z^M-P_Z^N|<=6d log_2 r+6u(d)`. The same bound holds for the DIFFERENCE `P_R-P_C`, where the first two terms cancel. Such a result becomes useful only after proving a quantitative small `epsilon` for a physically appropriate approximating cut; no such approximation is asserted here. Receiver-only diamond closeness alone is not a substitute for this matched-bath comparison.

## A23.6. Fresh shuffled input is a different functional

Return now to the actual complete singlet `A_n`, its fixed embedding `V_n`, and `K=K_(n,p)`. For `g in S_n` let `U_g` be the physical permutation and `U_g^A=V_n^dagger U_gV_n`. Complete singlet invariance makes `U_g^A` unitary. In the full canonical Pauli environment let

\[
\Gamma_g|P\rangle=|U_gPU_g^\dagger\rangle.
\tag{A44}
\]

Identical site weights imply the EXACT Stinespring covariance

\[
W_wU_g^A=(U_g\otimes\Gamma_g)W_w.
\tag{A45}
\]

For a probability law `mu` on `S_n`, define the physical shuffle

\[
P_\mu(\rho)=\sum_g\mu(g)U_g^A\rho(U_g^A)^\dagger,
\qquad F_\mu(\rho)=t_K(P_\mu\rho).
\tag{A46}
\]

`F_mu` uses a fresh purifier of the shuffled input. It is NOT the channel score `t_(K o P_mu)(rho)`, whose complete bath contains the shuffle record and whose input entropy is `S(rho)`. The following comparison is proved directly on the three entropy arguments of (A46), so it avoids that distinction being lost.

Couple `g~mu` and `h~nu`, and put `Delta=h g^{-1}`. Conditional on `Delta`, the `A` states of the two laws are related by `U_Delta^A`; by (A45), the corresponding `B` and complete `E` states are related by `U_Delta` and `Gamma_Delta`. In the presence of an untouched `C`, the flagged conditional entropies at the two endpoints are equal. Removing the flag changes each one by

\[
S(X\mid C)-S(X\mid C\Delta)=I(X:\Delta\mid C)\in[0,H(\Delta)],
\quad X=A,B,E.
\tag{A47}
\]

The coefficient sum in the score is `2+2+1=5`. Hence

\[
\boxed{
\sup_{\rho_{CA}}
|t_{K\mid C}(P_\mu\rho)-t_{K\mid C}(P_\nu\rho)|
\le5H(\Delta).}
\tag{A48}
\]

The no-helper version is included. No restriction on input rank, entropy, reference dimension, or optimizer is used.

## A23.7. Fixed-length actual word conditioning

Let a word consist of `N` independent uniform transpositions from the `M=binom(n,2)` unordered pairs, with endpoint law `mu_N`. Let `J` be any word flag, including a stochastic flag. For each outcome `j`, the product coupling (A18)-(A19), now on the `M`-letter transposition alphabet, couples an unconditional word `P` and a conditioned word `Q`. If `K_j` letters mismatch, then

\[
d_j=\mathbb E K_j\le
\sqrt{\frac{N\ln2}{2}D(\operatorname{Law}(Q\mid j)\Vert\operatorname{Law}(P))}.
\tag{A49}
\]

Replacing one letter changes the endpoint displacement by a product of two conjugated transpositions. Consequently the endpoint relative permutation is a product of at most `2K_j` transpositions. Its parity is even (both endpoints come from length `N` words), so a minimal decomposition can be padded by repeated equal transposition pairs to have EXACTLY `2K_j` letters. The endpoint displacement can thus be encoded by `K_j` and `2K_j` pair indices. Therefore

\[
H(\Delta_j)\le H(K_j)+2d_j\log_2M
\le g(d_j)+2d_j\log_2M=:\psi_n(d_j),
\tag{A50}
\]

where

\[
g(d)=(d+1)\log_2(d+1)-d\log_2d,
\quad g(0)=0.
\tag{A51}
\]

The last entropy bound follows from relative entropy to the geometric law of mean `d`: it maximizes entropy over nonnegative integer variables with that mean. Both `g` and `psi_n` are increasing and concave. Averaging (A49), applying Cauchy-Schwarz, and then Jensen proves

\[
\boxed{
\sum_jq_j\sup_{\rho_{CA}}
|t_{K\mid C}(P_{\mu_{N,j}}\rho)-t_{K\mid C}(P_{\mu_N}\rho)|
\le5\psi_n\!\left(\sqrt{\frac{N\ln2}{2}I(\mathrm{word}:J)}\right).}
\tag{A52}
\]

Unlike an assumed bounded-memory closure, (A52) is an actual quantitative conditioning statement. It does not assert that conditioned branches are the original semigroup, or discard the input averaging entropy.

## A23.8. Actual Poisson shuffle reduces to endpoint cycle type at sublinear cost

Let `lambda(g)` denote a permutation's cycle partition. The fixed-word endpoint law is central, because simultaneous conjugation permutes the uniform transposition alphabet. Conditional on the endpoint cycle type `lambda`, the endpoint is therefore UNIFORM on its conjugacy class. Denote that exact shuffle by `P_lambda`. The conditional shuffle is independent of the word length once the class is specified.

There are `p(n)` partitions of `n`. A convenient explicit upper bound is

\[
\log_2p(n)\le L_n:=\frac\pi{\ln2}\sqrt{\frac{2n}{3}}.
\tag{A53}
\]

For completeness, for `s>0` the Euler product gives

\[
\begin{aligned}
\ln p(n)&\le sn+\sum_{m\ge1}-\ln(1-e^{-sm})\\
&=sn+\sum_{k\ge1}\frac1k\frac1{e^{sk}-1}
\le sn+\frac1s\sum_{k\ge1}\frac1{k^2}
=sn+\frac{\pi^2}{6s}.
\end{aligned}
\tag{A54}
\]

Choose `s=pi/sqrt(6n)` and divide by `ln2`. Taking `J=lambda` in (A52) shows the fixed-`N` conditioning cost is at most

\[
5\psi_n\!\left(\sqrt{\frac{N\ln2 L_n}{2}}\right).
\tag{A55}
\]

The actual rate-one continuous-time shuffle has `N~Pois(t)` and endpoint law `mu_t`. To compare `mu_m` with `mu_t`, couple two endpoints by the SAME infinite iid transposition sequence, stopped at `m` and an independent `N'~Pois(t)`. Their displacement can be encoded by `D=|m-N'|` and `D` transposition indices. Thus

\[
H(\Delta_m)\le H(|m-N'|)+
\mathbb E|m-N'|\log_2M.
\tag{A56}
\]

Averaging an independent `N~Pois(t)` gives

\[
\mathbb E|N-N'|\le\sqrt{\mathbb E(N-N')^2}=\sqrt{2t}.
\tag{A57}
\]

The entropy of each nonnegative integer `|m-N'|` is at most `g(E|m-N'|)`. Concavity gives `E_N H(|N-N'| | N)<=g(sqrt(2t))`. Alternatively `|m-N'|` is a deterministic function of `N'` for each FIXED `m`, so the same average is also at most `H(Pois(t))`. No unconditioned displacement is assigned a conditional entropy for free.

For the cycle-conditioning part, average (A55) and use concavity of `psi_n` and `E sqrt N<=sqrt t`. Combining this with (A48), (A56), and the triangle inequality yields the entirely explicit bound

\[
\boxed{
\begin{aligned}
&\mathbb E_{\lambda\sim\mu_t}\sup_{\rho_{CA}}
|t_{K\mid C}(P_\lambda\rho)-t_{K\mid C}(P_{\mu_t}\rho)|
\le B_n(t),\\
B_n(t)&:=5\left[
\psi_n\!\left(\sqrt{\frac{t\ln2 L_n}{2}}\right)
+g(\sqrt{2t})+\sqrt{2t}\log_2\binom n2\right].
\end{aligned}}
\tag{A58}
\]

One may replace `g(sqrt(2t))` in this formula by the smaller of that number and `H(Pois(t))`. The latter is itself an explicit convergent scalar sum, or can be bounded by `0.5 log_2[2 pi e (t+1/12)]` by adding an independent uniform variable on `[-1/2,1/2]` and using Gaussian maximum differential entropy. The displayed choice needs no evaluation of a Poisson entropy.

In particular, for fixed `c>0` and `t<=c n ln n`, (A51) and `g(d)<=log_2[e(d+1)]` give

\[
B_n(t)=O_c\!\left(n^{3/4}(\ln n)^{3/2}\right)=o(n).
\tag{A59}
\]

All constants can be taken from the explicit expression (A58); there is no unknown leakage speed or capacity in it. Moreover

\[
\sum_{j\ge0}\frac{B_{2^jn}(c(2^jn)\ln(2^jn))}{2^jn}<\infty.
\tag{A60}
\]

For example, the dominant normalized summand is a constant times
`n^(-1/4) 2^(-j/4) (ln n+j ln2)^(3/2)`; its sum is explicit, finite, and tends to zero as `n` grows. Thus this reduction has an effective dyadically summable rate cost.

The actual two-block signed interface can be kept without separate assumptions on the root optimizers. For independent endpoint types `lambda_1,lambda_2`, define

\[
\bar W_n(t)=t_{K\otimes K}(\tau)-t_{K\otimes K}(\sigma)
-\mathbb E_{\lambda_1,\lambda_2}
\left[t_{K\otimes K}((P_{\lambda_1}\otimes P_{\lambda_2})\tau)
-t_{K\otimes K}((P_{\lambda_1}\otimes P_{\lambda_2})\sigma)\right],
\tag{A61}
\]

where `tau` is the actual joint optimizer and `sigma=alpha tensor alpha` is the external local comparison. Directly applying the coefficient-five entropy comparison to the two-block `A/B/E`, with independent displacement flags on the two blocks, gives

\[
|W_n(t)-\bar W_n(t)|\le4B_n(t).
\tag{A62}
\]

Consequently the inherited mixing comparison implies

\[
|G_n-\bar W_n(t)|\le8n e^{-t/(n-1)}+4B_n(t).
\tag{A63}
\]

For `t=c(n-1) ln n`, both errors are explicit and sublinear for every fixed `c>0`. Equation (A63) is an approximation of the UNKNOWN signed quantity by an actual conjugacy-class signed quantity, NOT a bound on either one's value. It is not a closure of `T_G`.

## A23.9. What centrality retains, and the first remaining physical inequality

On the complete singlet, `S_n` acts by the irreducible shape `(n/2,n/2)`. The already-established rectangular Kronecker-square theorem gives

\[
\operatorname{End}(A_n)=\bigoplus_{\Lambda\in\mathscr L_n}\mathcal V_\Lambda,
\tag{A64}
\]

where `mathscr L_n` is the inherited set of partitions of `n` with at most four rows and all row lengths even, together with exactly four all-odd row lengths. The decomposition is multiplicity free. Write `Pi_Lambda` for its Hilbert-Schmidt orthogonal projectors and `f^Lambda=dim V_Lambda`. Character orthogonality and Schur's lemma give the EXACT class-shuffle spectrum

\[
\boxed{
P_\lambda=\sum_{\Lambda\in\mathscr L_n}
\frac{\chi_\Lambda(\lambda)}{f^\Lambda}\,\Pi_\Lambda.}
\tag{A65}
\]

Although the number of labels `Lambda` is `O(n^3)`, the ranks `f^Lambda` can be exponential. These projectors do not make an arbitrary input classical or polynomial-dimensional. Centrality only diagonalizes a linear superoperator; the score contains nonlinear entropies of sums of all these modes.

There is no universal constant contraction for every nonidentity class. The actual operator mode `Lambda=(n-2,2)` occurs for all even `n>=4`. For the single-transposition class, the content formula gives

\[
\frac{\chi_{(n-2,2)}((2,1^{n-2}))}{f^{(n-2,2)}}
=1-\frac4n\longrightarrow1.
\tag{A66}
\]

Indeed its content sum is `[(n-2)(n-3)-2]/2`, whose difference from `binom(n,2)` is `2(n-1)`. At `n=4`, the complete `(2,2)` input representation has the double-transposition subgroup in its kernel: its character is `2=dim A_4` on that class and the representation matrices are identity. Thus its nonidentity double-transposition class shuffle is exactly the identity even on the whole actual `A_4`. These facts rule out flattening from the word 'central' alone. They do NOT rule out a stronger theorem for suitably typical endpoint classes at `t~n log n`.

The first genuinely missing estimate after (A63) is a SIGNED, common-root control of the actual class average `bar W_n(t)`, for example an independently paid bound `bar W_n(t)<=C n^beta (log n)^k`, `beta<1`, or a composable version with a root physical potential and summable defects. The low-entropy classical label has now been paid. The coherent conditional states inside a class, their full reference and full true bath, and the joint-minus-external-local cancellation have not. B's exact product-cut identity shows that joint decoder savings can have the favorable sign for joint coding, rather than automatically providing the needed compensation. Proving a new joint compatibility inequality remains necessary.

Root has subsequently derived a stronger AVERAGE-class statement using the same exact spectrum: if `g` is uniform on `S_n`, irreducible input covariance and the Choi SDP imply `E_g ||P_(class(g))-T||_diamond <= sqrt(sum_(Lambda != (n)) 1/f^Lambda)`, with an explicit `O(1/n)` bound from the four-row hook formula for sufficiently large `n`. A independently checked the covariance/Choi/character argument and root's elementary reciprocal-degree envelope. See root's separate theorem for its full proof, finite-n qualifications, and actual endpoint-law comparison. This average statement is consistent with (A66); it is not a bound for every class and, by itself, does not bound the root signed gain.

## A23.10. An elementary full-group mixing envelope, with the correct clock

The preceding average-class result concerns uniform `g in S_n`, so the gap of the singlet operator representation alone is insufficient to apply it to an actual history endpoint. The following direct estimate uses ALL irreducible representations of `S_n` and the actual rate-one distinct-transposition clock.

Let `mu_t` be that endpoint probability law, `u_n` uniform on `S_n`, and `eta_n(t)=TV(mu_t,u_n)`. If `theta` is any partition of `n`, let `f^theta` denote its degree and `r_theta=chi_theta((12))/f^theta`. Fourier Parseval on the regular representation and Cauchy-Schwarz give

\[
4\eta_n(t)^2\le
\sum_{\theta\ne(n)}(f^\theta)^2
e^{-2t(1-r_\theta)}.
\tag{A67}
\]

For the continuous-time walk, the Fourier block is exactly `exp[-t(1-r_theta)] I_(f^theta)`. This includes negative transposition eigenvalues and automatically accounts for parity; no discrete-time parity convergence is assumed.

Set `k=n-theta_1`. The standard content formula, with its elementary upper bound, yields

\[
\begin{aligned}
\varkappa_\theta
&=\frac12\sum_i\theta_i(\theta_i-2i+1)
\le\frac12\sum_i\theta_i(\theta_i-1)
\le\frac{n(\theta_1-1)}2,\\
1-r_\theta&=1-\frac{\varkappa_\theta}{\binom n2}
\ge\frac{k}{n-1}.
\end{aligned}
\tag{A68}
\]

Removing the first row of a standard Young tableau of shape `(n-k,mu)` injects it into a choice of its first-row entries and a standard tableau of shape `mu`. Thus

\[
f^{(n-k,\mu)}\le\binom nk f^\mu.
\tag{A69}
\]

The regular representation identity for `S_k` is `sum_(mu |- k) (f^mu)^2=k!`. Dropping the first-row compatibility restriction therefore gives

\[
\sum_{\theta:\,n-\theta_1=k}(f^\theta)^2
\le\binom nk^2 k!\le\frac{n^{2k}}{k!}.
\tag{A70}
\]

Equations (A67)-(A70) imply the explicit all-`n>=2`, all-`t>=0` bound

\[
\boxed{\eta_n(t)\le\min\!\left\{1,
\frac12\sqrt{\exp[n^2e^{-2t/(n-1)}]-1}\right\}.}
\tag{A71}
\]

For fixed `s>0`, take `t=(1+s)(n-1) ln n`. Since `e^x-1<=(e-1)x` for `0<=x<=1`,

\[
\boxed{\eta_n((1+s)(n-1)\ln n)
\le\frac{\sqrt{e-1}}2\,n^{-s}.}
\tag{A72}
\]

This is a loose sufficient mixing time, not the sharp random-transposition cutoff theorem. In particular, the choice `s=2` supplies a fully explicit `O(n^-2)` full-`S_n` endpoint error at `3(n-1) ln n` without importing a cutoff result.

## A23.11. Root's average-class diamond estimate strengthens the long-endpoint reduction

For clarity, the exact finite quantum-boundary mechanism is recorded here, independently audited by A. Let `d=dim A_n`, `T(X)=Tr(X) I/d`, and `Phi_g=P_(class(g))-T`. Its unnormalized Hermitian Choi matrix commutes with `bar U_h tensor U_h`. Since the input representation is irreducible,

\[
\operatorname{Tr}_B|J_{\Phi_g}|
=\frac{\|J_{\Phi_g}\|_1}{d}I_A.
\tag{A73}
\]

This implies

\[
\|\Phi_g\|_\diamond=\frac{\|J_{\Phi_g}\|_1}{d}.
\tag{A74}
\]

One can prove the upper bound directly, without an SDP assumption. Any pure reference-input state is obtained by a rectangular operator `M` on one half of the unnormalized maximally entangled vector, with `Tr(M^dagger M)=1`. Its output `H=(M tensor I)J_Phi(M^dagger tensor I)` obeys `-A<=H<=A`, where `A=(M tensor I)|J_Phi|(M^dagger tensor I)`. For Hermitian `H`, these inequalities give `||H||_1<=Tr A=||J_Phi||_1/d` by testing the positive and negative spectral projectors. Convexity handles mixed states, and the usual Hermitian block dilation plus Jordan decomposition handles arbitrary trace-class test operators. The normalized maximally entangled input attains the opposite inequality. Thus arbitrary quantum reference dimensions are included.

The Hilbert-Schmidt norm is unchanged by Choi reshuffling. Using (A65), `||J||_1<=d||J||_2`, Jensen, and character orthogonality yields

\[
\begin{aligned}
\mathbb E_{g\sim u_n}\|\Phi_g\|_\diamond
&\le\mathbb E_g\sqrt{\sum_{\Lambda\in\mathscr L_n\setminus\{(n)\}}
\frac{|\chi_\Lambda(g)|^2}{f^\Lambda}}\\
&\le\sqrt{Q_n},\qquad
Q_n:=\sum_{\Lambda\in\mathscr L_n\setminus\{(n)\}}\frac1{f^\Lambda}.
\end{aligned}
\tag{A75}
\]

Root proves the following explicit hook-formula envelope, which A checked independently. For even `n>=48`,

\[
Q_n\le e\sum_{k=2}^{11}\frac{p_{\le3}(k)}{\binom nk}
+\frac{(n+1)^3(n+3)^6}{\binom n{12}}
=O(n^{-2}).
\tag{A76}
\]

Here `p_(<=3)(k)` counts partitions of `k` with at most three rows. For small `k=n-Lambda_1`, split the first-row hook product to get

\[
f^{(n-k,\mu)}=\binom nk f^\mu
\prod_{j\le\mu_1}\frac{n-k-j+1}{n-k-j+1+\mu'_j}
\ge e^{-k/(n-2k+1)}\binom nk
\ge e^{-1}\binom nk.
\tag{A77}
\]

This holds for `2<=k<=11,n>=48`. For `k>=12`, four-row Frobenius gives `f^Lambda>=multinomial(n;Lambda)/(n+3)^6>=binom(n,k)/(n+3)^6`. Since `Lambda_1>=n/4`, also `k<=3n/4`; for `n>=48`, both `k` and `n-k` are at least `12`, so `binom(n,k)>=binom(n,12)`. There are at most `(n+1)^3` four-row shapes. This proves (A76). The exact finite sum `Q_n` can be computed by the hook formula over only `O(n^3)` shapes; the crude envelope is useful for a rigorous effective asymptotic rate. The small-`n` sign exceptions are retained in that exact sum.

Let

\[
e_n(t)=\min\{1,\tfrac12\sqrt{Q_n}+\eta_n(t)\},
\qquad u(x)=(1+x)h_2(x/(1+x)).
\tag{A78}
\]

Because `.5||P_lambda-T||_diamond` lies in `[0,1]`, changing the class law from uniform endpoints to `mu_t` changes its expectation by at most `eta_n(t)`. Equations (A75) and (A78) therefore bound the average trace-distance error, uniformly over any input with arbitrary memory, by `e_n(t)`. The class-averaged input approaches `rho_C tensor I/d`. True receiver and true complement are channels of that same input, so both are at most the same trace distance away from their corresponding product states. Conditional-entropy continuity gives

\[
\begin{aligned}
\mathbb E_{\lambda\sim\mu_t}\sup_\rho
|t_K(P_\lambda\rho)-t_K(I/d)|
&\le7ne_n(t)+5u(e_n(t)),\\
\mathbb E_{\lambda\sim\mu_t}\sup_{\rho_{CA}}
|t_{K\mid C}(P_\lambda\rho)-t_K(I/d)|
&\le14ne_n(t)+5u(e_n(t)).
\end{aligned}
\tag{A79}
\]

The coefficient `7n=2 log dim B+2 log dim E+log dim A` uses the full physical Pauli bath. The helper doubles the dimension term, and does not bound or discard `C`. The input twirl with arbitrary `C` is exactly the product `rho_C tensor I/d`, so its helper score is indeed `t_K(I/d)`.

The unconditional shuffle is at diamond distance at most `2 eta_n(t)` from `T`. A triangle inequality strengthens the no-helper version of (A58) to

\[
\boxed{
\mathbb E_\lambda\sup_\rho|t_K(P_\lambda\rho)-t_K(P_{\mu_t}\rho)|
\le C_n(t):=7n[e_n(t)+\eta_n(t)]
+5[u(e_n(t))+u(\eta_n(t))].}
\tag{A80}
\]

For arbitrary quantum helper, replace `7n` by `14n`. At `t=3(n-1) ln n`, (A72), (A76), and (A78) give `C_n(t)=O(1)` with an explicit, effectively computable envelope. Thus (A62)-(A63) hold with `B_n(t)` replaced by the smaller of `B_n(t)` and `C_n(t)`. The normalized cost is now `O(1/n)` at that long endpoint and is dyadically summable.

This improvement must not be turned into a circular converse. Once all shuffled endpoints are close to `I/d`, their joint and external-local scores are close to one another, and `bar W_n(t)` is close to the ROOT difference `t(tau)-t(sigma)=G_n`. Endpoint flatness alone has not bounded that root difference. A new signed increment or independently paid physical potential is still required.

## Verification scope

`verify_conditioning.py` and `VERIFICATION.json` provide floating finite-dimensional diagnostics of the actual complete `A_4` embedding, complete coherent Pauli bath, exact matched identities, general quantum-helper sign/factor tests, arbitrary classical flags, and conjugacy-class covariance/transport. Analytic proofs above carry the all-parameter/all-block claims. No finite code search, optimizer certificate, new numerical capacity interval, or effective `T_G` tail is claimed.


\clearpage

# Round 23 B: signed information, paid flags, and the cost of degradable structure

All logarithms are base two unless `ln` is written. This file uses the frozen model in `../TARGET.md`. The new all-block structural theorem is B23.6: a flag correlated only with the actual physical Pauli error must contain a positive linear amount of information to make the complete-singlet channel degradable, uniformly on every compact noise interval inside `(0,1/4)`. It includes nonorthogonal quantum flags and an explicit approximate version. This narrows a possible simplification route; it is **not** an upper bound on the actual `G_n` or its tail. The other positive interface, B23.3, applies A's paid-conditioning theorem to the signed two-block gain.

The proofs use the full reference and a complete complementary channel. Changes between Stinespring dilations below are fixed environment isometries, never a replacement of the reference by the environment. Analysis outcomes are not free resources for the original protocol.

## B23.1. The actual scalar-effect flag class

Let `A` be any fixed legal subspace of `n` physical qubits, with isometric embedding `V`, and let

\[
F_w(\rho)=\sum_{P\in\mathcal P_n}w_PPV\rho V^\dagger P^\dagger,
 \qquad
 W_w=\sum_P\sqrt{w_P}\,PV\otimes|P\rangle_E.
 \tag{B1}
\]

Here `P_n={I,X,Y,Z}^n` is the physical Pauli label set, with phases suppressed. For the actual channel, `w_P=(1-p)^{n-|P|}(p/3)^{|P|}`. A stochastic error flag is a kernel `kappa(j|P)`. Its efficient bath filter is

\[
C_j=\sum_P\sqrt{\kappa(j\mid P)}|P\rangle\langle P|,
 \quad
 q_j=\sum_Pw_P\kappa(j\mid P),
 \quad
 \nu_j(P)=q_j^{-1}w_P\kappa(j\mid P).
 \tag{B2}
\]

The input effect is exactly

\[
W_w^\dagger(I_B\otimes C_j^\dagger C_j)W_w=q_jI_A.
 \tag{B3}
\]

Consequently the branch input remains the original `rho`, even if it has an arbitrary quantum reference. The SAME normalized branch Stinespring isometry gives the receiver channel `F_{nu_j}` and its full complement. In particular, the branch complement keeps the Pauli coherences inside the conditional law. For a whole sequential diagonal transcript, the product of the diagonal filters is again (B2); it can be charged once.

For the cq output `JRB` and a purifier `R` of `rho`, put

\[
\mathcal P^J(\rho)=2I(J:R\mid B).
 \tag{B4}
\]

The ordinary term `I(J:R)` vanishes by (B3). Direct entropy subtraction, using `S(E_j)=S(RB_j)`, gives

\[
t_{F_w}(\rho)=\sum_jq_jt_{F_{\nu_j}}(\rho)-\mathcal P^J(\rho),
 \qquad 0\le\mathcal P^J(\rho)\le2H(J).
 \tag{B5}
\]

With an untouched quantum boundary `C`, `R` purifying `CA`, the analogous helper score instead has the correction

\[
\mathcal P_R^J-\mathcal P_C^J
 =2[I(J:R\mid B)-I(J:C\mid B)].
 \tag{B6}
\]

There is no positivity claim for (B6). The efficient-filter and quantum-boundary derivations are given in A23.1; (B3) specializes them to a real physical error flag.

## B23.2. Exact signed interaction under local error flags

Take a product channel `F_1 tensor F_2`, an arbitrary joint input `tau`, and independent local flags of the form (B2). The two flag probabilities are `q_j r_k`, independent of `tau`. Write the interaction

\[
\Xi_F(\tau):=
 t_{F_1\otimes F_2}(\tau)-t_{F_1}(\tau_1)-t_{F_2}(\tau_2)
 =I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2).
 \tag{B7}
\]

Let `E_i'` denote the result of the LOCAL efficient instrument with its classical outcome retained; for an orthogonal partition this is just pinching the complete physical bath. Define

\[
\begin{aligned}
 U_B&=I(B_1J_1:B_2J_2)-I(B_1:B_2),\\
 C_E&=I(E_1:E_2)-I(E_1':E_2').
 \end{aligned}
 \tag{B8}
\]

Both quantities are nonnegative by local data processing. The scalar effects also imply that each local flag is independent of the entire remote block and that `J_1,J_2` are independent. Entropy expansion therefore gives

\[
\begin{aligned}
 I(B_1J_1:B_2J_2)
 &=\sum_{j,k}q_jr_k I(B_1:B_2)_{j,k},\\
 I(E_1':E_2')
 &=\sum_{j,k}q_jr_k I(E_1:E_2)_{j,k}.
 \end{aligned}
 \tag{B9}
\]

For example, the two marginal flag entropies in the first line cancel the joint flag entropy; the `B_1` marginal conditioned on `j,k` depends only on `j`, because the remote channel is trace preserving. The same argument holds for the bath with its flag included. It follows exactly that

\[
\boxed{
 \Xi_F(\tau)-\sum_{j,k}q_jr_k\Xi_{F_{1,j},F_{2,k}}(\tau)
 =2U_B+2C_E\ge0.}
 \tag{B10}
\]

The receiver term has the useful equivalent form

\[
U_B=I(J_1J_2:B_1B_2)-I(J_1:B_1)-I(J_2:B_2).
 \tag{B11}
\]

Applying (B5) to the joint and the two marginals gives the same sign identity in leakage language:

\[
\mathcal P^{J_1}(\tau_1)+\mathcal P^{J_2}(\tau_2)
 -\mathcal P^{J_1J_2}(\tau)=2(U_B+C_E).
 \tag{B12}
\]

In particular,

\[
0\le\Xi_F-\mathbb E\Xi_{\rm branch}
 \le2[H(J_1)+H(J_2)].
 \tag{B13}
\]

This sign matters. A joint decoder can save part of the cost of learning the noise, and the local bath instrument can remove correlated coherence. These are positive sources of joint advantage. Neither is an automatic negative compensation term. Equation (B13) pays a low-entropy WHOLE flag, but does not bound the interaction remaining inside its branches.

### B23.2a. The same favorable sign is universal for product matched cuts

The scalar-effect hypothesis is needed for (B9)-(B10), but the nonnegative price DEFECT has a stronger general form. Take ANY local efficient matched bath cuts, including coherent effects. Copy the local analysis outcome into two registers so that a complete isometry is

\[
U_i|\psi\rangle
 =\sum_j[(I_{B_i}\otimes C_{i,j})W_i|\psi\rangle]
 \otimes|j\rangle_{J_i}\otimes|j\rangle_{K_i},
 \quad E_i'=E_{i,\mathrm{res}}K_i.
 \tag{B13a}
\]

Padding residual spaces by fixed isometries if necessary makes this notation literal. The state on `R_i B_i J_i` is the actual cq post-cut state. `E_i'` is its COMPLETE complementary output. Put `L_i=B_i E_i'`, the complementary output of the outcome-only channel `A_i -> J_i`. For a purifier of a legal input, purity gives

\[
\begin{aligned}
 \mathcal P_i(\rho_i)
 &=I(R_i:J_i)+2I(R_i:J_i\mid B_i)\\
 &=I(\rho_i,\mathcal J_i)
 +2S(J_i\mid B_i)+2S(J_i\mid E_i'),
 \end{aligned}
 \tag{B13b}
\]

where `I(rho,Jchannel)=S(rho)+S(J)-S(L)` denotes channel mutual information. In the second line the two conditional entropies may separately be negative or positive. Their sum is the nonnegative CMI; no individual term is discarded.

Use the product isometry `U_1 tensor U_2` on an arbitrary joint input `tau`. All mutual informations below refer to this SAME induced state. Entropy expansion now yields the exact decomposition

\[
\begin{aligned}
 &\mathcal P_1(\tau_1)+\mathcal P_2(\tau_2)
 -\mathcal P_{12}(\tau)\\
 &=\underbrace{I(A_1:A_2)+I(J_1:J_2)-I(L_1:L_2)}_{D_{\rm out}}\\
 &\quad+2\underbrace{[I(B_1J_1:B_2J_2)-I(B_1:B_2)]}_{D_B}\\
 &\quad+2\underbrace{[I(J_1E_1':J_2E_2')-I(E_1':E_2')]}_{D_E}.
 \end{aligned}
 \tag{B13c}
\]

Each bracket has a definite sign. `A_i -> L_i` is a local CPTP map, so `I(L_1:L_2)<=I(A_1:A_2)` and `D_out>=I(J_1:J_2)>=0`. Tracing out `J_i` locally proves `D_B,D_E>=0`. Thus

\[
\boxed{
 0\le\mathcal P_1(\tau_1)+\mathcal P_2(\tau_2)-\mathcal P_{12}(\tau)
 \le3[H(J_1)+H(J_2)].}
 \tag{B13d}
\]

The upper bound follows from `P_i<=3H(J_i)` and `P_12>=0`; it keeps the actual input-dependent flag distributions. This proves POINTWISE subadditivity of the matched-cut price, without assuming that the posterior channels are the original channels or that joint branch inputs are independent. For scalar Pauli flags, (B12) identifies the same price defect more specifically as `2(U_B+C_E)` and improves the coefficient from three to two. The theorem does not cover a single COHERENT GLOBAL cut that fails to factor across the blocks.

C23's concavity/Bregman formula supplies a further exact dictionary. The expression (B13b) is concave in the input: channel mutual information is concave, and the two conditional entropies are concave in their channel-output states. The first assertion can be checked directly on any input ensemble: its concavity difference is `chi_A+chi_J-chi_L>=0`, since data processing gives `chi_L<=chi_A`. Extend the nonnegative function homogeneously to positive inputs and let `L_beta=grad P(beta)` at a faithful reference. Fixed output supports are understood for the logarithms. Concavity and homogeneity imply

\[
L_\beta\ge0,\quad
 \mathfrak B_{\mathcal P}(\rho\Vert\beta)
 :=\operatorname{Tr}(\rho L_\beta)-\mathcal P(\rho)\ge0.
 \tag{B13e}
\]

For example, superadditivity of a concave homogeneous function gives
`P(beta+sX)>=P(beta)+sP(X)` for `X>=0`; differentiation implies `Tr(X L_beta)>=P(X)>=0`, proving positivity. At a PRODUCT reference the modular logarithms split, so

\[
L_{\beta_1\otimes\beta_2}
 =L_{\beta_1}\otimes I+I\otimes L_{\beta_2}.
 \tag{B13f}
\]

The exact signed Bregman tensorization remainder is consequently

\[
\boxed{
 \mathfrak B_{\mathcal P_{12}}(\tau\Vert\beta_1\otimes\beta_2)
 -\sum_{i=1}^2\mathfrak B_{\mathcal P_i}(\tau_i\Vert\beta_i)
 =D_{\rm out}+2D_B+2D_E\ge0.}
 \tag{B13g}
\]

C23 also resolves each individual Bregman remainder into actual relative-entropy DPI deficits; no branch ceiling is used here. These identities clarify an obstacle: product-cut logical prices systematically favor the joint input relative to two marginal comparisons. Their sign alone supplies no negative payment for the unknown joint gain. A new restriction using the actual weighted channel, not merely the general information identities, remains necessary. With an untouched quantum boundary the correction is still `P_R-P_C`; subtracting two such subadditivity statements does not give a sign.

## B23.3. Paid two-block gain and external local reoptimization

Let `a=max_rho t_F(rho)` and `b=max_tau t_(F tensor F)(tau)` on the actual single and product input domains; `G=b-2a`. For the branch channels define

\[
a_j=\max_\rho t_{F_j}(\rho),\quad
 b_{jk}=\max_\tau t_{F_j\otimes F_k}(\tau),\quad
 \bar a=\sum_jq_ja_j,\quad
 \bar b=\sum_{j,k}q_jq_kb_{jk},\quad
 \bar G=\bar b-2\bar a.
 \tag{B14}
\]

The branch domain is the SAME entire legal input space, not the support of an assumed branch optimizer. Let `alpha` and `tau` be independent exact local and joint root optimizers. Put

\[
L=\bar a-a,\quad J=\bar b-b,
 \quad d_j=a_j-t_{F_j}(\alpha),
 \quad d_{jk}=b_{jk}-t_{F_j\otimes F_k}(\tau).
 \tag{B15}
\]

All `d` are nonnegative. The actual matched identities give

\[
\boxed{
 L=\mathbb E_jd_j+\mathcal P^J(\alpha),
 \quad
 J=\mathbb E_{j,k}d_{jk}+\mathcal P^{J_1J_2}(\tau),
 \quad
 \bar G-G=J-2L.}
 \tag{B16}
\]

These are external comparisons: no marginal of the joint optimizer is assumed optimal. In particular, (B16) retains ceiling inflation, regret, and logical price together, with their actual signs.

For completeness, the needed quantitative transport from A23.3-4 is

\[
\begin{gathered}
 \mathcal I=I(P:J)=\sum_jq_jD(\nu_j\Vert w),\\
 \phi(x)=h_2(\min\{x,3/4\})+
 \min\{x,3/4\}\log_2 3,\\
 \varepsilon_n(J)=2n\phi\!\left(\sqrt{\frac{\ln2\,\mathcal I}{2n}}\right),\\
 \sum_jq_j\sup_\rho|t_{F_j}(\rho)-t_F(\rho)|
 \le\varepsilon_n(J).
 \end{gathered}
 \tag{B17}
\]

The proof maximally couples conditional Pauli words to the true product law, obtains expected Hamming distance at most `sqrt(n ln(2)D/2)`, and bounds the physical displacement entropy by `n phi(distance/n)`. A controlled physical unitary with the displacement retained preserves `I(R:B Delta)`. Removing its classical flag changes `I(R:B)` by at most its entropy; since `t=2I(R:B)-3S(rho)`, this yields (B17), with the full true bath score. The complete derivation, including saturation of `phi`, is A23.3. It is the Round 18 displacement mechanism, adapted to arbitrary flags.

The same argument on the two blocks, with `2n` physical qubits and two independent flags of information `2 I`, has cost `2 epsilon_n`. Maximizing only after the uniform bounds in (B17) proves

\[
0\le L\le\varepsilon_n(J),\qquad
 0\le J\le2\varepsilon_n(J),\qquad
 \boxed{|G-\bar G|\le2\varepsilon_n(J).}
 \tag{B18}
\]

Moreover the SAME exact root joint input satisfies

\[
\mathbb E_{j,k}d_{jk}+\mathcal P^{J_1J_2}(\tau)
 \le2\varepsilon_n(J),
 \quad
 \Pr\{d_{jk}\ge un\}\le\frac{2\varepsilon_n(J)}{un}\quad(u>0).
 \tag{B19}
\]

Thus a low-information cut forces simultaneous average near-optimality for its actual conditional channels. It does not allow independent inputs in the original problem. In general neither local nor joint regrets can be paid by a root Bayesian input divergence alone; full Pauli revelation has scalar effects and zero input tilt but can have extensive regret (C23).

If `H(J_n)<=c log(n+1)`, the normalized cost is
`epsilon_n/n=O(n^(-1/2)(log n)^(3/2))`, explicitly dyadically summable. Hence, defining the conditional-gain tail by the actual flag law at every scale,

\[
\left|T_G(n,p)-\sum_{r\ge0}
 \frac{\bar G_{2^rn}(p)}{2^{r+1}n}\right|
 \le\sum_{r\ge0}\frac{\varepsilon_{2^rn}(J_{2^rn})}{2^rn}.
 \tag{B20}
\]

The right side is explicit and tends to zero. The conditional gains on the left are STILL unknown. Fixed Pauli-weight shell versions, with sharper costs, were already proved in Round 18; (B20) is not counted as a new fixed-weight reduction or a closure of the gain tail.

## B23.4. The classical information cost of reducing bath dimension

Now specialize to the COMPLETE physical singlet `A_n=M_(n,0)`. Set

\[
d_n=\dim A_n=\frac1{n/2+1}{n\choose n/2},\quad
 \Lambda_n=\log_2\frac{2^n}{d_n},\quad
 h_4(p)=h_2(p)+p\log_2 3.
 \tag{B21}
\]

In particular `Lambda_n=O(log n)`; for an elementary bound, the central binomial coefficient is at least `2^n/(n+1)`, so
`Lambda_n<=log_2[(n+1)(n/2+1)]`.

Let `omega=I_A/d_n`, `omega_phys=V omega V^dagger`, and `pi=I_(2^n)/2^n`. Then

\[
D(\omega_{\rm phys}\Vert\pi)=\Lambda_n.
 \tag{B22}
\]

For ANY conditional Pauli law `nu_j`, take the full physical Pauli complementary channel before restriction to `A_n`. At `pi`, Pauli orthogonality gives its bath state `diag(nu_j)`. At `omega_phys`, its diagonal is still `nu_j`. Relative entropy therefore takes the exact form

\[
D(F_{\nu_j}^c(\omega)\Vert\operatorname{diag}\nu_j)
 =H(\nu_j)-S(F_{\nu_j}^c(\omega)).
 \tag{B23}
\]

Data processing in (B22) yields

\[
S(F_{\nu_j}^c(\omega))\ge H(\nu_j)-\Lambda_n.
 \tag{B24}
\]

Zero-probability labels are omitted; all supports remain matched. The bath output rank is at most the Choi/Kraus rank `r_j` of the branch channel, hence `log r_j>=S(F_{nu_j}^c(omega))`. Averaging (B24) proves the exact information-dimension tradeoff

\[
\boxed{
 \mathbb E_j\log_2 r_j
 \ge n h_4(p)-I(P:J)-\Lambda_n.}
 \tag{B25}
\]

In particular, all branches having polynomial Kraus rank would require linear error information. This does not rule out a compact mathematical representation of exponentially large matrices. It also does not rule out channels of large Kraus rank with another tractable structure. The next theorem treats degradability separately and allows quantum flags.

## B23.5. Quantum error flags: a dimension-free coherent-information payment

For arbitrary finite-dimensional states `sigma_P` on a flag `F`, possibly mixed and nonorthogonal, consider the WHOLE flagged extension

\[
\widehat K(\rho)=\sum_P w_PPV\rho V^\dagger P^\dagger\otimes\sigma_P^F.
 \tag{B26}
\]

Discarding `F` gives the actual `K`. Define its classical-quantum error information

\[
\mathcal I_F=I(P:F)
 =S\!\left(\sum_Pw_P\sigma_P\right)-\sum_Pw_PS(\sigma_P).
 \tag{B27}
\]

For any input `rho` and a purifier `R`, introduce the latent classical error `P`. Conditional on `P`, its `RB` state is independent of `F`. Thus `F <- P -> RB` is an exact quantum Markov chain. Since `I_c(K,rho)=-S(R|B)`,

\[
\begin{aligned}
 I_c(\widehat K,\rho)-I_c(K,\rho)
 &=I(R:F\mid B)\\
 &=I(RB:F)-I(B:F)\\
 &\le I(RB:F)\le I(P:F)=\mathcal I_F.
 \end{aligned}
 \tag{B28}
\]

The final inequality is data processing from the latent `P` to `RB`. It is valid for globally correlated flag encodings of an entire `n`-site error word. No assumption about flag orthogonality, product flags, root optimizer, or environment dimension enters.

Suppose `hat K` is degradable. For a complete dilation with output `BF` and bath `E_hat`, a degrading map sends `BF` to `E_hat`. Purity and data processing give

\[
2I_c(\widehat K,\rho)
 =I(R:BF)-I(R:\widehat E)\ge0.
 \tag{B29}
\]

Combining (B28)-(B29), for EVERY legal input,

\[
\boxed{\mathcal I_F\ge-I_c(K,\rho).}
 \tag{B30}
\]

This concerns the WHOLE extension, rather than requiring every conditional channel in a classical flag to be degradable. The distinction avoids an incorrect branchwise inference.

There is a robust version without a hidden bath-dimension factor. Suppose a CPTP map `D:BF -> E_hat` has recovery error at this particular purified input

\[
\frac12\|\rho_{R\widehat E}
 -(\mathrm{id}_R\otimes D)(\rho_{RBF})\|_1\le\epsilon\le1,
 \qquad r=\operatorname{rank}\rho.
 \tag{B31}
\]

A half-diamond error at most `epsilon` implies (B31). Both states in (B31) have the same `R` marginal. Winter's conditional entropy bound, on the measured subsystem `R` of dimension `r`, is

\[
|S(R\mid\widehat E)_\theta-S(R\mid\widehat E)_{\theta'}|
 \le2\epsilon\log_2r+g(\epsilon),\qquad
 g(\epsilon)=(1+\epsilon)h_2\!\left(\frac\epsilon{1+\epsilon}\right).
 \tag{B32}
\]

Writing `E_hat'` for the degraded output, data processing and (B32) imply

\[
\begin{aligned}
 I(R:\widehat E)-I(R:BF)
 &\le I(R:\widehat E)-I(R:\widehat E')\\
 &\le2\epsilon\log_2r+g(\epsilon).
 \end{aligned}
 \tag{B33}
\]

Consequently

\[
\boxed{\mathcal I_F
 \ge-I_c(K,\rho)-\epsilon\log_2r-\tfrac12g(\epsilon).}
 \tag{B34}
\]

Only the input reference dimension appears. The entire true environment remains present, with no estimate involving its dimension or smallest eigenvalue. The use of Winter's bound is precisely Lemma 2 of arXiv:1507.07775; the assumptions match (B31).

## B23.6. A uniform all-noise, all-block linear information obstruction

Fix a compact interval `I=[p_-,p_+]` with `0<p_-<=p_+<1/4`. Define explicit constants

\[
\delta_I=\left(\frac{4p_-}{3}\right)^4,\qquad
 C_I=\log_2\frac{16}{\delta_I},\qquad
 q_I=2^{-(C_I+1)/\delta_I}>0.
 \tag{B35}
\]

Choose any two orthonormal vectors `|0>,|1>` of the COMPLETE four-spin singlet `A_4` (which has dimension two), and set

\[
\rho_q=(1-q)|0\rangle\langle0|+q|1\rangle\langle1|.
 \tag{B36}
\]

We first prove, uniformly for every `p in I`,

\[
\boxed{I_c(K_{4,p},\rho_{q_I})\le-q_I.}
 \tag{B37}
\]

The physical one-qubit channel has the exact replacement decomposition

\[
\mathcal N_p=(1-r)\operatorname{id}+r\mathcal R_2,
 \quad r=\frac{4p}{3},\qquad
 \mathcal R_2(X)=\operatorname{Tr}(X)I_2/2.
 \tag{B38}
\]

Taking four tensor factors and then the actual embedding gives a legitimate channel decomposition

\[
K_{4,p}=\delta_I\mathcal R_{16}
 +(1-\delta_I)\mathcal L_p,
 \qquad \mathcal R_{16}(X)=\operatorname{Tr}(X)I_{16}/16,
 \tag{B39}
\]

where `L_p` is CPTP. Indeed the all-replacement term has coefficient `(4p/3)^4>=delta_I`, and any surplus can be retained in `L_p`. The input of `R_16` here is the logical two-dimensional singlet; its output is the physical sixteen-dimensional Bob system.

Let `B_a=K(|a><a|)` and `E_a=K^c(|a><a|)`. They have equal entropies because each arises from a pure channel input. Define the binary ensemble Holevo informations

\[
\chi_B=S((1-q)B_0+qB_1)-(1-q)S(B_0)-qS(B_1),
 \tag{B40}
\]

and similarly `chi_E`. It follows EXACTLY that

\[
I_c(K,\rho_q)=\chi_B-\chi_E.
 \tag{B41}
\]

From (B39), `B_0>=delta_I I_16/16`; hence

\[
\begin{aligned}
 \chi_B
 &=qD(B_1\Vert B_0)-D((1-q)B_0+qB_1\Vert B_0)\\
 &\le qD(B_1\Vert B_0)
 \le q\log_2(16/\delta_I)=qC_I.
 \end{aligned}
 \tag{B42}
\]

The environment lower bound retains the complete true bath. Choose a Stinespring dilation of the channel decomposition (B39), with the mixture label stored coherently in its bath. This is a dilation of the SAME actual channel and is related to its minimal complement by a fixed environment isometry. Dephase that bath label as an analysis map. In the replacement branch, a dilation is

\[
|a\rangle_A\longmapsto
 |\Phi_{16}\rangle_{BB'}\otimes|a\rangle_{A'},
 \tag{B43}
\]

so the replacement bath contains the ENTIRE input, along with `I_(B')/16`. The classical mixture label has probability `delta_I` independently of the input. Local data processing of the binary Holevo information, followed by block-diagonal entropy evaluation, therefore gives

\[
\chi_E\ge\delta_I h_2(q)
 +(1-\delta_I)\chi_{\mathcal L_p^c}\ge\delta_I h_2(q).
 \tag{B44}
\]

No decoder is given this label. Equation (B44) is only a lower bound on information ALREADY present in the true bath. Combining (B41)-(B44), and using `h_2(q)>=q log_2(1/q)`, yields

\[
I_c(K_{4,p},\rho_q)
 \le q[C_I-\delta_I\log_2(1/q)].
 \tag{B45}
\]

The choice (B35) proves (B37). The constant is very small and is not proposed as a numerically sharp bound; its strict positivity and parameter-uniform explicitness are what this structural argument needs.

For general even `n`, let `m=floor(n/4)`. Tensor `m` copies of (B36), and for `n=4m+2` tensor one fixed pure two-spin singlet. Every tensor factor is spin zero, so the resulting physical state lies in the COMPLETE `A_n`. Denote its logical state by `Omega_n`; this is a legal subspace inclusion, not the false identification `A_4^tensor m=A_n`. Its rank is `2^m`. Physical product noise and product input imply

\[
I_c(K_{n,p},\Omega_n)
 =m I_c(K_{4,p},\rho_{q_I})+0
 \le-mq_I.
 \tag{B46}
\]

Apply (B30) to this actual legal input. For ANY global quantum error flag of the form (B26),

\[
\boxed{
 \widehat K_{n,p}\text{ degradable}
 \quad\Longrightarrow\quad
 I(P:F)\ge\lfloor n/4\rfloor q_I,
 \qquad p\in I.}
 \tag{B47}
\]

For approximate degradability satisfying (B31) on this witness, (B34) instead gives

\[
\boxed{
 I(P:F)\ge m(q_I-\epsilon)-\tfrac12g(\epsilon).}
 \tag{B48}
\]

In particular any error-controlled flagged extension whose degrading error tends to zero requires positive linear Holevo information, uniformly on `I`. Since a cq Holevo information is at most `S(F)<=log dim F`, no sublinear-entropy or polynomial-dimensional flag of this type can make these channels exactly degradable, or asymptotically degradable with vanishing error. Classical stochastic flags are included by taking `sigma_P=sum_j kappa(j|P)|j><j|`. Hadamard channels are a subclass of degradable channels, so the same restriction applies to that proposed simplification.

There is also a probability-one branch version. For a classical stochastic error flag `J`, the extension is

\[
\widehat K_J(\rho)=\sum_jq_jF_j(\rho)\otimes|j\rangle\langle j|.
 \tag{B48a}
\]

A complete complement may be chosen as `direct_sum_j q_j F_j^c(rho)`: the receiver's orthogonal flag kills cross-flag coherences when the receiver is traced out. Suppose a set of branches of total probability at least `1-eta` has half-diamond degrading errors `epsilon_j`. Measuring the output `J`, applying its branch degrader, and writing a matching environmental flag gives a whole-channel degrader with half-diamond error at most

\[
e=\min\{1,\eta+\sum_{j\ \mathrm{good}}q_j\epsilon_j\}.
 \tag{B48b}
\]

On a bad branch any replacement map suffices; the half-distance between two states is at most one. Convexity of the trace norm proves (B48b), uniformly with arbitrary references. Thus

\[
I(P:J)\ge m(q_I-e)-\tfrac12g(e).
 \tag{B48c}
\]

If `I(P:J)=o(n)`, it is impossible for a probability-one set of branches to become degradable, or to have vanishing mean degrading error. This remains a restriction on the error-flag simplification class, not a statement that the original residual gain is extensive.

The theorem does not forbid a tensor description with exponentially large TOTAL flag dimension, a different analytically tractable class, or useful degradable extensions with a linear flag information budget. It does not cover arbitrary coherent extensions that are not of the error-controlled form (B26). Most importantly, it does not establish the additivity of `t=2I_c-S` even for a degradable extension.

## B23.7. The stronger high-noise flat-input bound and its exact limitation

For the flat complete-singlet input `omega`, (B23) without a flag gives

\[
S(K^c\omega)\ge nh_4(p)-\Lambda_n.
 \tag{B49}
\]

Since Bob has `n` qubits,

\[
I_c(K,\omega)\le n[1-h_4(p)]+\Lambda_n.
 \tag{B50}
\]

Thus any degradable quantum error-flag extension also satisfies

\[
\boxed{I(P:F)\ge n[h_4(p)-1]-\Lambda_n.}
 \tag{B51}
\]

The derivative `h_4'(p)=log_2[3(1-p)/p]` is positive on `(0,1/4)`. Since `h_4(0)=0` and `h_4(1/4)>1`, there is a unique `p_hash` in this interval with `h_4(p_hash)=1`. The flat bound is linear on every compact interval strictly above that root. A numerical approximation to the root is optional and is not used in the proof. In this range (B51) is much stronger quantitatively than (B47).

The limitation of the flat witness can also be proved, rather than guessed. A mixture of physical unitaries has output entropy at least the input entropy, so

\[
n-\Lambda_n\le S(K\omega)\le n.
 \tag{B52}
\]

The environment diagonal is the true `w`, hence dephasing gives `S(K^c omega)<=n h_4(p)`. Together with (B49),

\[
\boxed{
 |I_c(K,\omega)-n[1-h_4(p)]|\le\Lambda_n.}
 \tag{B53}
\]

Consequently the flat-input negativity argument cannot yield a positive linear cost at a fixed noise below `p_hash`: its coherent information there is positive for all sufficiently large `n`. This is a limitation of that witness, not a quantum-capacity threshold. The near-pure tiled witness (B46) bypasses it and proves (B47) throughout the stated compact noise interval.

## B23.8. What remains unproved for the actual gain tail

The actual completed steps are: exact signed flag interaction (B10), an external local-regret and joint-regret ledger (B16), explicitly paid low-information conditioning (B18)-(B20), the average Kraus-rank information tradeoff (B25), and the all-noise obstruction to cheaply producing degradable structure (B47)-(B48). None is an effective estimate on the residual conditional joint gains or the actual signed shuffle class average.

The first missing physical inequality remains a COMMON-ROOT signed compatibility bound: the actual conditional joint benefit must be paid by true logical leakage plus external local reoptimization, with an explicit sublinear, dyadically summable whole-slab cost. The operators must stay inside their actually reachable matched conditional channels; one cannot use only covariance, low label entropy, nonanticipativity, or a replacement of a fresh-input shuffle score by a composed-channel score. A23.8 supplies a new actual conjugacy-class reduction for the fresh-input shuffle; that requires its own new signed information theorem. The Pauli-flag theorem above must not be silently applied to that different functional.

Accordingly `T_G` and the final tight `m/n` remain **OPEN**. These results restrict and clarify a proof route, rather than converting the remaining structural inequality into a numerical calculation.

## Verification scope

`verify_compensation.py` constructs the actual complete four-spin singlet and physical weighted Pauli Kraus operators. It checks (i) scalar effects and retained coherent baths for classical flags, (ii) the matched score identity, (iii) the information-dimension inequality, (iv) the exact quantum-flag coherent-information gain and its Holevo upper bound, (v) the actual replacement-channel component and binary-ensemble entropy ledger. It samples several noise parameters; its floating residuals are diagnostics, not optimizer, capacity, or all-block certificates. The analytic proofs above establish the all-block claims. The extremely small explicit `q_I` in (B35) is manipulated logarithmically in the verifier rather than underflowed or falsely tested by floating entropy subtraction.


\clearpage

# C23 - external regret, modular transport, and the cost of revealing noise

All logarithms are base two. We keep the actual complete-singlet channel
and whole true bath of `../TARGET.md`. This chapter proves quantitative
regret interfaces and an actual all-block obstruction. It does not prove
the actual effective gain tail. The new positive low-information flag
estimate was developed by A and independently reconstructed here; it is
credited as a joint interface, not an independent originality claim.

## C23.1. A fixed-channel modular identity without an optimizer assumption

Let F:A->B have complementary channel F^c:A->E. Let beta be faithful on
an allowed input support P, and let rho be supported in P. Restrict output
logarithms to the supports of F(beta) and F^c(beta). Positivity guarantees
that all corresponding rho outputs have smaller support, so these
logarithms and relative entropies are well-defined. Define the modular
score operator on P by
\[
Z_{F,\beta}=\log_2\beta
 +2F^{c\dagger}(\log_2F^c\beta)
 -2F^\dagger(\log_2F\beta).
 \tag{C23.1}
\]
Output logarithms can be extended arbitrarily outside their indicated
supports before applying the adjoints; their compression back to P is
independent of that extension. Trace preservation gives
\[
\operatorname{Tr}\beta Z_{F,\beta}=t_F(\beta).
 \tag{C23.2}
\]
The derivative of t on trace-zero directions is Tr(delta rho Z). Its
identity-multiple derivative term therefore never enters the formulas.
Expanding the three relative entropies directly proves
\[
\boxed{
 \begin{aligned}
 t_F(\rho)-t_F(\beta)
 -\operatorname{Tr}(\rho-\beta)Z_{F,\beta}
 &=D(\rho\|\beta)+2D(F^c\rho\|F^c\beta)
                 -2D(F\rho\|F\beta)\\
 &=:\mathfrak d_{F,\beta}(\rho).
 \end{aligned}}
 \tag{C23.3}
\]
For example `S(rho)-S(beta)=-D(rho||beta)-Tr(rho-beta)log beta`;
substitution, with coefficients `2,-2,-1`, proves every sign in (C23.3).
Data processing bounds each output divergence between zero and the input
divergence. Therefore
\[
\boxed{-D(\rho\|\beta)\le\mathfrak d_{F,\beta}(\rho)
                  \le3D(\rho\|\beta).}
 \tag{C23.4}
\]
No dimension, minimum eigenvalue, covariance or optimizer appears in these
constants. This is a relative-entropy remainder estimate, not a trace-norm
Lipschitz estimate for the possibly large modular operator Z.

Let a_F be any valid score ceiling on the declared domain, and put
`d_F(rho)=a_F-t_F(rho)`. Rearranging gives the useful transport inequality
\[
\boxed{d_F(\rho)\le d_F(\beta)
 -\operatorname{Tr}(\rho-\beta)Z_{F,\beta}
 +D(\rho\|\beta).}
 \tag{C23.5}
\]
Its reverse lower bound has `-3D` in place of `+D`.
If beta attains the declared ceiling, so `a_F=t_F(beta)` is the exact
optimum value, stationarity on its support face gives
`P Z P=a_F P`, and (C23.5) reduces to the inherited face theorem
`0<=d_F(rho)<=D(rho||beta)`. Without that stationarity the affine term in
(C23.5) cannot be dropped.

## C23.2. The same constants survive an arbitrary quantum boundary

Let C be untouched quantum memory and work with the helper score
\[
t_{F|C}(\rho_{CA})=2S(CB)-2S(CE)-S(CA)+S(C).
 \tag{C23.6}
\]
The maps to CB and CE both retain C; they are not asserted to be each
other's complementary channels on CA. The modular operator is
\[
\begin{aligned}
 Z_{F|C,\beta}={}&\log\beta_{CA}
 +2(\mathrm{id}_C\otimes F^c)^\dagger\log\beta_{CE}\\
 &-2(\mathrm{id}_C\otimes F)^\dagger\log\beta_{CB}
 -\log\beta_C\otimes I_A,
\end{aligned}
 \tag{C23.7}
\]
where tensor ordering in the last term means the natural embedding on CA.
The same entropy expansion yields
\[
\begin{aligned}
 \mathfrak d_{F|C,\beta}(\rho)
 &=D_{CA}+2D_{CE}-2D_{CB}-D_C\\
 &=(D_{CA}-D_C)+2[(D_{CE}-D_C)-(D_{CB}-D_C)].
\end{aligned}
 \tag{C23.8}
\]
Here every D is the relative entropy of the rho and beta marginal on its
subscript. Since both channels retain C, DPI gives
\[
0\le D_{CB}-D_C,\ D_{CE}-D_C\le D_{CA}-D_C.
\]
Consequently
\[
\boxed{-\mathcal D_C\le\mathfrak d_{F|C,\beta}(\rho)
                   \le3\mathcal D_C,\qquad
 \mathcal D_C=D_{CA}-D_C\ge0.}
 \tag{C23.9}
\]
Thus a complete quantum boundary does not worsen the modular remainder
constants. This does not restore positivity of the raw cut penalty
`P_R-P_C` in the target; it controls a different, explicitly centered
quantity. Every support qualification in C23.1 remains necessary.

## C23.3. A common instrument isolates the exact unpaid affine regret witness

Let `{L_j:A->A_j}` be an efficient input instrument,
`sum_j L_j^dagger L_j=I`. Let F_j:A_j->B_j be the same declared residual
channel for the two roots rho and beta. They may be the matched channels
constructed from a true bath cut. Define
\[
\begin{aligned}
 q_j&=\operatorname{Tr}L_j\rho L_j^\dagger,&
 \eta_j&=L_j\rho L_j^\dagger/q_j,\\
 r_j&=\operatorname{Tr}L_j\beta L_j^\dagger,&
 \beta_j&=L_j\beta L_j^\dagger/r_j.
 \end{aligned}
 \tag{C23.10}
\]
Assume `D(rho||beta)<infinity`. Then `q_j>0` implies `r_j>0` and the
reference-support hypotheses hold in every populated branch. The flagged
instrument channel and its direct-sum logarithm give
\[
\sum_jq_jD(\eta_j\|\beta_j)
 \le D(\rho\|\beta)-D(q\|r)=:\mathcal D\ge0.
 \tag{C23.11}
\]
Set `E_j=L_j^dagger L_j`, `Z_j=Z_(F_j,beta_j)`. For any declared valid
branch ceiling a_j, define the input operator
\[
\boxed{H_{\mathcal I,\beta}
 =\sum_j\bigl[a_jE_j-L_j^\dagger Z_jL_j\bigr].}
 \tag{C23.12}
\]
The operator is not asserted positive. From (C23.2)-(C23.3),
\[
\begin{aligned}
 \sum_jq_j[a_j-t_{F_j}(\eta_j)]
 &=\operatorname{Tr}\rho H_{\mathcal I,\beta}
        -\sum_jq_j\mathfrak d_{F_j,\beta_j}(\eta_j).
 \end{aligned}
 \tag{C23.13}
\]
Combining (C23.4) and (C23.11) proves the dimension-free affine witness
bound
\[
\boxed{\operatorname{Tr}\rho H_{\mathcal I,\beta}-3\mathcal D
 \le\mathbb E_q d_{F_j}(\eta_j)
 \le\operatorname{Tr}\rho H_{\mathcal I,\beta}+\mathcal D.}
 \tag{C23.14}
\]
This is useful when the conditional comparator is not an optimizer:
all nonlinear remainder is paid by the actual root divergence, while
the exact missing nonstationarity/ceiling cost is exposed as one operator.
If every beta_j attains its declared ceiling on the relevant face, the
compressed witness vanishes and the inherited logarithmic-regret theorem
is recovered. Being optimal only inside a smaller face does not imply
that it attains a ceiling defined on a larger domain.
The complete-memory version follows from C23.9 and the same instrument
on CA. In its upper bound one can retain the smaller average conditional
surplus, or conservatively use the same root budget in (C23.11).

For a genuinely composed efficient instrument tree, apply (C23.14) once
to its leaf instrument and leaf channels. This has no tree-depth factor.
It is **not** legitimate to apply the remaining budget (C23.11) at every
intermediate level and add the upper bounds: posterior divergences are
remaining budgets, not disjoint DPI decrements. Nor do repeated endpoint
measurements automatically constitute one nondisturbing physical tree.

## C23.4. Actual exact-root optimizers can have extensive terminal channel regret

This theorem is about the actual Pauli bath and actual optimizing inputs,
not a generic replacement channel. Write
\[
W_{n,p}=\sum_{P}\sqrt{w_P}\,PV_n\otimes|P\rangle_E,
 \qquad w_P=(1-p)^{n-|P|}(p/3)^{|P|}.
 \tag{C23.15}
\]
Reveal the physical Pauli error label one site at a time. Each step has
four outcomes. A prefix h has an input-independent probability w_h and
input effect `E_h=w_h I`. Its efficient input operator is
`L_h=sqrt(w_h)I`, so for **every** root rho
\[
\eta_h=\rho.
 \tag{C23.16}
\]
At a complete leaf P the residual channel is the isometry
`rho -> PV_n rho V_n^dagger P^dagger`; its environment is fixed and
\[
t_{F_P}(\rho)=S(\rho),\qquad a_{F_P}=\log_2d_n.
 \tag{C23.17}
\]
Choose any exact original optimizer alpha_n. Its original regret is zero,
and the input comparison rho=beta=alpha_n has zero relative entropy at
every node. Nevertheless its terminal expected branch regret is exactly
\[
\boxed{\mathcal R_n^{\rm reveal}
 =\log_2d_n-S(\alpha_n).}
 \tag{C23.18}
\]
The modular witness in (C23.12) has this same expectation; its nonlinear
remainder is zero. Thus the witness cannot be omitted even at an exact
root optimizer.

### An explicit all-n lower bound, uniform on an actual noise interval

Put `H_4(p)=h_2(p)+p log_2 3`. For any full-singlet input and full
purifier, every individual physical spin has marginal I/2. This follows
from global SU(2) invariance and irreducibility of the one-spin action.
For the product physical channel, the mutual-information chain rule and
data processing yield
\[
\begin{aligned}
 I(R:B^n)
 &=\sum_{i=1}^n I(R:B_i|B_{<i})\\
 &\le\sum_{i=1}^n I(RB_{<i}:B_i)\\
 &\le\sum_{i=1}^n I(RA_{\ne i}:B_i)
 =n[2-H_4(p)].
 \end{aligned}
 \tag{C23.19}
\]
For the second inequality, before all other local physical channels
`RA_(ne i)` purifies A_i; processing and tracing parts of that reference
produces `RB_<i`. The final equality uses A_i=I/2: its reference-output
state is isometric to a Bell pair sent through N_p, whose four Bell
eigenvalues are `1-p,p/3,p/3,p/3`.

The score also equals `2I(R:B)-3S(alpha)`. Since every pure legal input
has score zero, `a_n>=0`. Applying (C23.19) at an exact optimizer gives
\[
S(\alpha_n)\le\frac{2n}{3}[2-H_4(p)].
 \tag{C23.20}
\]
H_4 is increasing for `0<p<3/4`, because its derivative is
`log_2[3(1-p)/p]`. At p=1/8,
\[
h_2(1/8)=3-\tfrac78\log_27>\tfrac12,
 \qquad\tfrac18\log_23>\tfrac3{16},
 \tag{C23.21}
\]
where the two strict inequalities follow from the exact integer facts
`7^7<2^20` and `9>8`. Therefore `H_4(p)>11/16` for every
`p in [1/8,1/4)`, and
\[
S(\alpha_n)<7n/8.
 \tag{C23.22}
\]
The central binomial coefficient is the largest of the n+1 binomial
coefficients, so
\[
d_n=\binom n{n/2}/(n/2+1)
 \ge\frac{2^n}{(n+1)(n/2+1)}.
 \tag{C23.23}
\]
Consequently
\[
\boxed{\mathcal R_n^{\rm reveal}
 >\frac n8-\log_2(n+1)-\log_2(n/2+1).}
 \tag{C23.24}
\]
This is a linear asymptotic lower bound for every exact optimizer, every
even n, and the whole stated p interval. The conservative lower bound is
positive for even n>=128. More generally a root with score at least
`-delta` satisfies the same bound minus `delta/3`.

This refutes any universal transport claim that small original regret,
constant-outcome local cuts and a small input-divergence ledger alone
force sublinear **conditional-channel** regret. It does not contradict
the old face theorem, which requires an exact optimizer for the same
terminal channel. Nor is it a counterexample to the G tail.

### The positive regret can be extensive even when the actual logical price is sublinear

This strengthening uses the inherited regularized operational equality
`a_n/n -> Q(N_p)` and the standard/inherited inequality
`I_c(K_n,rho)<=n Q(N_p)`. Let `ell_n=I(R:E)_alpha`. Since
`a_n=I_c-ell_n` and `S(alpha_n)=a_n+2ell_n`,
\[
0\le\ell_n\le nQ-a_n=o(n),\qquad
 S(\alpha_n)/n\longrightarrow Q.
 \tag{C23.25}
\]
The full Pauli record has input-independent probabilities, so the exact
matched identity gives its logical price
\[
\mathcal P_R^{\rm reveal}(\alpha_n)=2\ell_n=o(n),\qquad
 \mathcal R_n^{\rm reveal}/n\longrightarrow1-Q.
 \tag{C23.26}
\]
Here `log d_n/n ->1`. Also C23.25 gives both `a_n/n ->Q` and
`S(alpha_n)/n ->Q`, so `a_n=2I(R:B)-3S(alpha_n)` implies
`I(R:B)/n ->2Q`. Dividing C23.19 by n therefore gives
`Q<=1-H_4(p)/2<1`, using only the inherited operational equality.
Thus a positive branch regret
cannot be paid by this small logical price alone. The extensive branch
ceiling increase and extensive regret must cancel each other.

There is no purely clairvoyant input-choice explanation for this example:
all isometry branches have the **same** flat optimizing input. Even
requiring a common input across branches does not permit moving the
state-dependent logical price outside the root optimization. Exactly,
\[
\log d_n-a_n
 =[\log d_n-S(\alpha_n)]+\mathcal P_R^{\rm reveal}(\alpha_n).
 \tag{C23.27}
\]

## C23.5. A positive paid-regret theorem for low-information diagonal flags

This is A's paid closure specialized and strengthened to external regret.
We reproduce its proof to expose exactly which budget is paid. Let the
actual n-site Pauli error string X have product law w. Let J be a
classical record obtained from X by a stochastic rule independent of the
input. Diagonal projective bath cuts are a special case. For a stochastic
rule retain the extra measurement ancilla in the whole environment.
Write `q_j=Pr(J=j)` and `nu_j=law(X|J=j)`; the conditional receiver
channel is the actual Pauli mixture K_(nu_j) with the same full-singlet
embedding. Its input effect is `q_j I`, so all posteriors equal rho.

Let the error-information budget be
\[
D_J:=I(X:J)=\sum_jq_jD(\nu_j\|w)\le H(J).
 \tag{C23.28}
\]
Define the concave nondecreasing function
\[
\phi(x)=h_2(u)+u\log_23,\qquad u=\min\{x,3/4\}.
 \tag{C23.29}
\]
For a single conditioned law nu, sequential maximal coupling to the
product w, Pinsker in bits and Cauchy-Schwarz construct a coupling with
mean Hamming displacement
\[
d(\nu,w)\le\sum_i\mathbb E\operatorname{TV}
          (\nu(X_i|X_{<i}),w_i)
 \le\sqrt{\frac{n\ln2}{2}D(\nu\|w)}.
 \tag{C23.30}
\]
The second coupled marginal remains w because its conditional law given
the entire past is w_i. Let Delta be the Pauli displacement of the two
coupled error strings, ignoring irrelevant scalar phases. It has
\[
H(\Delta)\le n\phi(d(\nu,w)/n).
 \tag{C23.31}
\]
Indeed sum the site entropies, maximize each with fixed nonidentity
probability, use concavity, and use the absolute ceiling `2n` when the
mean bound exceeds 3n/4.

For any fixed purified input, the two Bob outputs are related by a
Delta-controlled Pauli. Its reference R is independent of Delta, and the
conditional mutual information `I(R:B|Delta)` is unchanged. The chain
rule therefore bounds the change of `I(R:B)` by `H(Delta)`, not twice
that quantity. Since `t=2I(R:B)-3S(rho)`, uniformly for all inputs
\[
|t_{\nu}(\rho)-t_w(\rho)|
 \le2n\phi\!\left(\sqrt{\frac{\ln2}{2n}D(\nu\|w)}\right).
 \tag{C23.32}
\]
The composition of phi with sqrt is concave and nondecreasing.
Averaging and using (C23.28) gives
\[
\boxed{\sum_jq_j\sup_\rho|t_{\nu_j}(\rho)-t_w(\rho)|
 \le C_{\rm flag}(n,D_J)
 :=2n\phi\!\left(\sqrt{\frac{\ln2\,D_J}{2n}}\right).}
 \tag{C23.33}
\]
Let `a_j=max t_(nu_j)` and `a_w=max t_w`. Their domains are the same
complete legal input space, so
\[
\sum_jq_j a_j-a_w\le C_{\rm flag}(n,D_J).
 \tag{C23.34}
\]
For the actual matched flag, let
`P_R^J(rho)=I(J:R)+2I(J:R|B)>=0`. The exact identity in the target says
`sum q_j t_(nu_j)(rho)=t_w(rho)+P_R^J(rho)`. Hence
\[
\boxed{\mathbb E_J[a_j-t_{\nu_j}(\rho)]
       +\mathcal P_R^J(\rho)
 \le[a_w-t_w(\rho)]+C_{\rm flag}(n,D_J).}
 \tag{C23.35}
\]
There is no hidden optimized joint gap on the right. For an external
exact local optimizer alpha, the initial regret vanishes. Both terms on
the left are nonnegative, so this controls their sum. If
`D_J=O(log n)`, the explicit cost is
`O(sqrt(n log n) log n)=o(n)`; for a fixed constant budget it is
`O(sqrt n log n)`. If `D_J=o(n)` it is still explicitly `o(n)`, though
its eventual dyadic use requires the appropriate quantitative rate.

The same theorem applies once to the **entire** classical error record
of a sequential diagonal-flag tree: replace J by its complete transcript.
Thus the terminal regret and total matched logical price have no extra
tree-depth factor. Independent random bits in the transcript have no
cost because D_J is mutual information with X, not transcript entropy.
Full Pauli revelation has `D_J=nH_4(p)`, so the linear cost allowed here
is fully consistent with the obstruction C23.24-27.

For product flags on independent actual blocks, this theorem supplies the
sum of the two local costs. It has not been extended here to arbitrary
coherent bath cuts: a diagonal classical error posterior is essential to
the coupling proof. Keeping that restriction visible is part of the result.

## C23.6. A true paid reduction that preserves the external local comparator

Take two independent local diagonal flags, with branch probabilities
`q_j=q_(1,j1)q_(2,j2)`, independent of every input. Their residual channel
is `F_j=K_(nu1,j1) tensor K_(nu2,j2)`. Let
\[
A_j(\tau):=t_{F_j}(\tau)-a_{1,j_1}-a_{2,j_2},\qquad
 \sigma=\alpha\otimes\alpha,
 \tag{C23.36}
\]
where alpha is an external exact original local optimizer. The conditional
input is unchanged because all effects are scalar. Applying the matched
identity separately to tau and sigma gives the **exact** relation
\[
\begin{aligned}
 t_F(\tau)-2a_n
 ={}&\mathbb E_j A_j(\tau)-\mathcal P_R^J(\tau)\\
 &+\sum_{i=1}^2\left\{
   \mathbb E_{j_i}[a_{i,j_i}-t_{i,j_i}(\alpha)]
                  +\mathcal P_{R_i}^{J_i}(\alpha)\right\}.
 \end{aligned}
 \tag{C23.37}
\]
For the product comparator the joint logical penalty is the sum of local
penalties. The branch ceiling is additive on that comparator, not asserted
to be the joint optimum. Applying C23.35 to each local brace proves
\[
\boxed{G_n\le\mathbb E_j A_j(\tau_*)
              -\mathcal P_R^J(\tau_*)
              +C_{\rm flag}(n,D_{J_1})+C_{\rm flag}(n,D_{J_2}),}
 \tag{C23.38}
\]
where tau_* is the actual exact joint optimizer. No joint-marginal
optimality assumption was made. The quantity A_j keeps both conditional
marginal regrets: if Xi_j is the conditional interaction score, then
\[
A_j(\tau)=\Xi_j(\tau)-\sum_{i=1}^2
                  [a_{i,j_i}-t_{i,j_i}(\tau_i)].
 \tag{C23.39}
\]
Dropping these positive regrets may lose an essential cancellation.

This is an actual paid-conditioning interface with a computable local
comparison cost. It still does not establish the tail. With a trivial
record, its unknown part is exactly the initial gap; with the complete
Pauli record, the branches are isometries but the explicit flag cost is
linear. A useful cut must achieve a genuine simplification of the
residual signed term at a sublinear error-information cost, or support an
amortized reduction in which these costs telescope. Existence of such a
cut/sequence for the actual optimizing family is the first remaining
physical estimate.

## C23.7. An exact operator certificate with no independent branch maxima

We next give a fully specified operator target. This is a certificate
interface, not a proof that its bound is small. It prevents us from
replacing the actual optimization by independent conditional optimizers.

Let F be any finite-dimensional channel with its declared whole
complement F^c. Faithful density operators x, y, z below act on A, E, B,
respectively, after removing fixed null output supports. Set
\[
\mathcal W_F(x,y,z)
 =\log x+2F^{c\dagger}(\log y)-2F^\dagger(\log z).
 \tag{C23.40}
\]
The finite-channel maximum has the exact variational expression
\[
\boxed{a_F=
 \sup_{x>0,\,y>0}\ \inf_{z>0}\
       \lambda_{\max}\mathcal W_F(x,y,z),}
 \qquad \operatorname{Tr}x=\operatorname{Tr}y=\operatorname{Tr}z=1.
 \tag{C23.41}
\]
To prove this, Gibbs' variational principle, including singular-state
limits, says
\[
-S(\rho)=\sup_{x>0}\operatorname{Tr}\rho\log x,
 \qquad
 S(\omega)=\inf_{z>0}-\operatorname{Tr}\omega\log z.
\]
Therefore, for fixed x and y,
\[
\begin{aligned}
 &\sup_\rho\left\{
    \operatorname{Tr}\rho[\log x+2F^{c\dagger}\log y]
                          +2S(F\rho)\right\}\\
 &\hspace{8mm}=
 \inf_{z>0}\sup_\rho
          \operatorname{Tr}\rho\mathcal W_F(x,y,z)
 =\inf_{z>0}\lambda_{\max}\mathcal W_F(x,y,z).
 \end{aligned}
 \tag{C23.42}
\]
The minimax interchange here is legitimate: rho ranges over a compact
convex state space; the objective is affine in rho and convex continuous
in faithful z because minus the matrix logarithm is operator convex.
An infimum at the boundary is taken as a faithful limit. Taking the
supremum over x,y now proves C23.41. No exchange between x,y and z is
made, and the order of these quantifiers cannot be reversed freely.

For the actual product channel `F=K_n tensor K_n`, an effective gain
bound `G_n<=h_n` is consequently equivalent to the following operator
statement, with an arbitrarily small eta for unattained infima:
\[
\boxed{
 \begin{gathered}
 \forall x>0,\ y>0,\ \forall\eta>0,\ \exists z>0:\\
 \mathcal W_{K_n\otimes K_n}(x,y,z)
      \le(2a_n+h_n+\eta)I.
 \end{gathered}}
 \tag{C23.43}
\]
This uses the entire actual bath and a common input optimization. There
is no independent branch maximum. Any representation-theoretic or
potential argument would have to construct this adapted z, or prove a
comparably strong entropy inequality. The equivalence itself is not a
new upper bound and does not reduce the outer dimension automatically.

There is a concrete numerical falsification target for a proposed
construction: fixing x,y leaves the convex optimization C23.42. A primal
state rho supplies a lower certificate for its optimum; a z with a
certified operator upper bound supplies an upper certificate. Thus a
specific x,y and primal rho with value greater than `2a_n+h_n` falsify a
claimed universal bound when `a_n` has an independent upper certificate.
A positive eigenvalue for one proposed z only falsifies that proposed
choice of z; it does not falsify the infimum or the capacity bound.

### Fixing Bob's logarithm at the external optimizer is already false

The quantifier allowing z to adapt is essential, even in the simplest
actual one-block setting whose optimum is known. Use the inherited K4
theorem `a_4=0` for `p in [63/256,1/4)`, and choose as exact optimizer
alpha the pure product of physical singlets `(12)(34)`. Let psi be the
orthogonal pure four-spin singlet obtained by coupling the two triplets
of `(12)` and `(34)` to total spin zero. At positive p Bob's output of
alpha is faithful. Put `z=K_4(alpha)` independently of x,y. Taking x to
psi and y to `K_4^c(psi)` by faithful limits, and evaluating the maximum
eigenvalue at psi, gives
\[
\begin{aligned}
 \sup_{x,y}\lambda_{\max}\mathcal W_{K_4}(x,y,K_4\alpha)
 &\ge2D(K_4\psi\|K_4\alpha)>0.
 \end{aligned}
 \tag{C23.44}
\]
Indeed the expectation of log x tends zero, the environment entropy of
pure psi equals its Bob entropy, and the expression reduces exactly to
the indicated relative entropy. For a quantitative certificate use the
physical observable `Z_1 Z_2` of norm one. Its expectations on alpha and
psi are -1 and 1/3, respectively. Depolarizing noise multiplies this
two-spin Pauli observable by `lambda_p^2`, where
`lambda_p=1-4p/3`. Hence their noisy outputs have trace distance at least
`2 lambda_p^2/3`. Quantum Pinsker in bits proves
\[
\boxed{2D(K_4\psi\|K_4\alpha)
 \ge\frac{16}{9\ln2}\left(1-\frac{4p}{3}\right)^4>0.}
 \tag{C23.45}
\]
This strictly positive lower bound contradicts the desired fixed-z
operator ceiling `a_4=0`. It does not contradict the exact optimized
certificate C23.41: choosing the correct adapted z repairs the bound.
The obstruction is not numerical and holds on the whole stated interval.
Root support-face stationarity alone cannot replace that adaptation.

The related Bregman literature does not remove this obstruction. Our
score has exact remainder C23.3 of either sign; global concavity of t
is not available. In particular a relative-smoothness estimate or an
exponentiated-gradient stationary point is not a certified global
converse. A claimed automatic extension of convex Blahut-Arimoto
convergence to the present t would need an additional hypothesis.

## C23.8. Interface to entanglement-of-formation potentials and earlier count reduction

Wilde's primary-source one-step formation-potential theorem controls
an increment of `I(W:B')+E_F(A'A:B'|W)` for arbitrary mixed states and
classical W. Its proof uses compatible pure decompositions and a
formation-relocation inequality. Importantly it keeps the chosen
decomposition and its payment in the same optimization; it does not
make the decomposition label a free resource. Winter-Yang's potential
capacity construction likewise controls an amortized resource task.
Their tasks and potentials are not the score t or the quantum capacity
under study here.

A useful adaptation must prove an actual one-step signed inequality for
the matched conditional channel and full boundary, and give a small
initial potential plus summable forcing. It must pay the affine witness
C23.12 or otherwise retain its cancellation, rather than declaring
posterior inputs to remain optimizers. C23.24-27 show that the original
logical price by itself cannot pay the conditional optimizer regret.
C23.43 specifies a universal operator certificate which such a theorem
would have to imply at the endpoint. We have not constructed such a
sublinear potential.

For a concrete low-cost cut one may disclose only the full Pauli type
`T=(n_I,n_X,n_Y,n_Z)`. It has at most `binom(n+3,3)` values, hence
\[
I(X:T)=H(T)\le3\log_2(n+1).
 \tag{C23.46}
\]
The conditional channel is exactly the permutation average of one Pauli
pattern of that type. C23.35 pays its entire external regret and logical
price at an explicit sublinear cost. This is a new payment interface to
an existing structure, not a new canonical-to-microcanonical reduction:
Round18 already proved stronger uniform fixed-weight and Gaussian-count
functional reductions with `O(sqrt(n)log n)` and `O(log n)` errors,
respectively. Those arguments retain arbitrary quantum memory. The
present theorem adds a depth-free optimizer-regret-plus-price budget
for the actual whole flag. None of these classical count reductions
controls the coherent joint compatibility inside a shell; that missing
operator/entropy constraint is still required.

## C23.9. The true cut price is concave and has a positive modular gradient

This is a stronger operator interface than the scalar bound alone. It
holds for an arbitrary actual efficient matched bath cut, including a
coherent cut. It does not require diagonal Pauli posteriors.

Let the original isometry be W:A->BE. Copy the cut outcome coherently
into J, defining
\[
U=\sum_j|j\rangle_J\otimes(I_B\otimes\Pi_j)W:
       A\longrightarrow BJE'.
 \tag{C23.47}
\]
Here E' is the retained whole original environment after the copy; its
marginal is pinched, whereas JE' jointly retains the original coherence
by an isometry. Do not identify E' alone with the original complement.
Let R fully purify the input. The enhanced receiver channel is G:A->BJ;
forgetting J recovers F. For its pure joint output RBJE',
\[
\begin{aligned}
 I(R:J|B)&=S(J|B)+S(J|E'),\\
 I(R:J)&=S(J)+S(J|BE').
 \end{aligned}
 \tag{C23.48}
\]
Every state appearing in these conditional entropies is a fixed linear
image of the input rho. Conditional entropy and ordinary entropy are
concave. Hence the actual cut price
\[
\mathcal P(\rho):=I(R:J)+2I(R:J|B)
 \tag{C23.49}
\]
is a nonnegative concave function of the input rho. The assertion refers
to the full-purifier, unconditioned price; it makes no concavity or sign
claim for the helper difference `P_R-P_C`.

Extend any normalized score to a degree-one function on positive inputs:
\[
\begin{aligned}
 \widehat t_F(X)&=(\operatorname{Tr}X)
           t_F(X/\operatorname{Tr}X)\\
 &=2S(FX)-2S(F^cX)-S(X)
           -(\operatorname{Tr}X)\log_2\operatorname{Tr}X.
 \end{aligned}
 \tag{C23.50}
\]
The unnormalized entropy here is `S(X)=-Tr X log X`. Its derivative at a
normalized faithful beta is exactly Z_(F,beta), including the identity
term: the derivative constants in the three entropies cancel that of
the trace-log-trace term. For the efficient common input instrument,
\[
\widehat{\mathcal P}(X)
 =\sum_j\widehat t_{F_j}(L_jXL_j^\dagger)-\widehat t_F(X).
 \tag{C23.51}
\]
The chain rule therefore gives the exact gradient
\[
\boxed{\mathcal L_{\mathcal I,\beta}
 :=\nabla\widehat{\mathcal P}(\beta)
 =\sum_jL_j^\dagger Z_{F_j,\beta_j}L_j-Z_{F,\beta}.}
 \tag{C23.52}
\]
All references and output logarithms obey C23.1's support conventions.
The degree-one extension of a concave normalized function is concave.
Its tangent majorizes it, and Euler's identity gives
\[
\widehat{\mathcal P}(X)
 \le\operatorname{Tr}X\mathcal L_{\mathcal I,\beta},\qquad
 \operatorname{Tr}\beta\mathcal L_{\mathcal I,\beta}
     =\mathcal P(\beta).
 \tag{C23.53}
\]
Since the left side is nonnegative for every positive X in the declared
input face, the gradient has the rigorous operator sign
\[
\boxed{\mathcal L_{\mathcal I,\beta}\ge0.}
 \tag{C23.54}
\]
This is an actual physical operator majorant of the logical price. A
small beta-expectation of this positive operator is not a dimension-free
operator-norm bound; a nearly singular reference remains a real issue.

### Its nonlinear remainder is an explicit sum of DPI deficits

Write D_Z for the relative entropy between the rho and beta output on
Z under the same U in C23.47, and D_A for the input divergence. Direct
entropy expansion in C23.48 proves
\[
\begin{aligned}
 \mathcal B_{\mathcal P}(\rho\|\beta)
 &:={\operatorname{Tr}\rho\mathcal L_{\mathcal I,\beta}
                         -\mathcal P(\rho)}\\
 &=D_A+D_J-D_{BE'}
   +2(D_{BJ}-D_B)+2(D_{JE'}-D_{E'})\ge0.
 \end{aligned}
 \tag{C23.55}
\]
Indeed `D_A-D_BE'>=0` by the partial trace of the isometric input, D_J
is nonnegative, and each displayed pair is a partial-trace DPI deficit.
This proves the sign independently of the concavity argument. Combining
the score expansions also gives the useful exact identity
\[
\mathcal B_{\mathcal P}(\rho\|\beta)
 =\mathfrak d_{F,\beta}(\rho)
  -\sum_jq_j\mathfrak d_{F_j,\beta_j}(\eta_j).
 \tag{C23.56}
\]
C23.4 and C23.11 thus imply, without asserting these are sharp constants,
\[
0\le\mathcal B_{\mathcal P}(\rho\|\beta)
 \le4D(\rho\|\beta)-D(q\|r).
 \tag{C23.57}
\]
The positive nonlinear remainder is not an extra payment source. In a
joint-minus-local comparison it can be the positive decoder saving that
still needs to be bounded.

### A genuine efficient tree has one depth-free positive-operator ledger

Consider an actually composed efficient matched tree, not repeated
endpoint conditionings with incompatible experiments. Let K_h map the
root input to the unnormalized input at node h, q_h=Tr K_h rho K_h^dagger,
and beta_h be its normalized beta posterior. At each internal node use
the actual residual channel and its actual next bath cut. Telescoping
the weighted matched identities yields
\[
\mathcal P_{\rm tree}(\rho)
 =\sum_{h\ {\mathrm{internal}}}q_h\mathcal P_h(\eta_h).
 \tag{C23.58}
\]
Differentiating the degree-one perspectives once at the root gives
\[
\boxed{\mathcal L_{\rm tree,\beta}
 =\sum_{h\ {\mathrm{internal}}}
    K_h^\dagger\mathcal L_{h,\beta_h}K_h\ge0,\qquad
 \operatorname{Tr}\beta\mathcal L_{\rm tree,\beta}
                   =\mathcal P_{\rm tree}(\beta).}
 \tag{C23.59}
\]
There is no tree-depth multiplicity. If the independently specified root
reference satisfies beta>=q rho, with q>0, positivity gives a true total
operator budget
\[
\boxed{\operatorname{Tr}\rho\mathcal L_{\rm tree,\beta}
 \le\mathcal P_{\rm tree}(\beta)/q.}
 \tag{C23.60}
\]
It is necessary to bound the numerator independently and quantitatively.
Replacing it by an unknown capacity deficit merely imports the original
tail. Softening an unknown joint optimizer also does not make its
original optimization regret free.

One universal comparison to actual leakage is available. Write
ell(rho)=I(R:E) for the original full complement. Since every conditional
score is at most its conditional input entropy,
\[
\begin{aligned}
 \mathcal P(\rho)
 &=2\ell(\rho)-I(R:J)
        -2\sum_jq_jI(R_j:E_j)\\
 &\le2\ell(\rho).
 \end{aligned}
 \tag{C23.61}
\]
The first equality also follows from the input entropy decrease
`S(rho)-sum qS(eta)=I(R:J)`. Full Pauli disclosure saturates this bound.
At inherited asymptotically optimal roots it is sublinear, but no new
effective modulus follows from that fact alone.

### Signed tensorization and the exact full-disclosure curvature target

For product cuts and product reference `beta=beta_1 tensor beta_2`, all
modular logarithms split on the reference outputs. Consequently
\[
\mathcal L_{{\rm joint},\beta}
 =\mathcal L_{1,\beta_1}\otimes I
          +I\otimes\mathcal L_{2,\beta_2}.
 \tag{C23.62}
\]
The entire affine part cancels in the signed comparison:
\[
\mathcal B_{\mathcal P_{\rm joint}}(\tau\|\beta)
 -\sum_i\mathcal B_{\mathcal P_i}(\tau_i\|\beta_i)
 =\sum_i\mathcal P_i(\tau_i)-\mathcal P_{\rm joint}(\tau).
 \tag{C23.63}
\]
B independently proved this right side nonnegative for arbitrary product
matched cuts; C checked the proof. With Q_i=B_iE_i', its three positive
mechanisms are
\[
\begin{aligned}
 &I(A_1:A_2)+I(J_1:J_2)-I(Q_1:Q_2),\\
 &2[I(B_1J_1:B_2J_2)-I(B_1:B_2)],\\
 &2[I(E_1'J_1:E_2'J_2)-I(E_1':E_2')].
 \end{aligned}
 \tag{C23.64}
\]
The first is nonnegative by `I(Q_1:Q_2)<=I(A_1:A_2)`; the last two are
partial-trace DPI. The total is at most `3[H(J_1)+H(J_2)]`, sharpened to
`2[H(J_1)+H(J_2)]` for scalar-effect flags. Thus this operator structure
extends beyond the classical diagonal case, while the sign identifies a
positive joint advantage rather than automatic compensation.

For full Pauli disclosure, the price is simply `P=2ell` and all leaf
scores equal S(rho). Hence
\[
\mathcal L_{\mathcal P,\beta}=-\log\beta-Z_{F,\beta},\qquad
 \mathcal B_{\mathcal P}(\rho\|\beta)
       =2D_A+2D_E-2D_B.
 \tag{C23.65}
\]
Take `F=K_n tensor K_n`, let alpha be an exact local optimizer, and
restrict the domain in this paragraph to `supp(alpha) tensor supp(alpha)`.
The reference sigma=alpha tensor alpha is faithful on this domain and
support-face stationarity gives `Z_(F,sigma)=2a_n I` there. Exactly,
\[
\boxed{t_F(\tau)-2a_n
       =\mathcal B_{2\ell}(\tau\|\sigma)-D(\tau\|\sigma).}
 \tag{C23.66}
\]
The first still-missing curvature lemma on this face is therefore
\[
\boxed{\mathcal B_{2\ell}(\tau\|\alpha\otimes\alpha)
       \le D(\tau\|\alpha\otimes\alpha)+h_n.}
 \tag{C23.67 OPEN}
\]
For a single local block the same inequality with h_n=0 follows from
exact local optimality; the unresolved part is its approximate
tensorization for actual physical noise. This is an explicit Bregman
curvature criterion with certified finite countertests, not a proof.
If alpha is not full rank, it only covers the declared face: handling
joint inputs outside that face remains essential. A faithful repair
reintroduces an affine term and reference regret which must be paid.
Positivity of the gradient C23.54 neither implies C23.67 nor resolves
that boundary issue.

For a support-safe statement covering every joint tau, choose instead
`beta=tau_1 tensor tau_2`, which always contains its support. The affine
term vanishes because all its terms are local and tau and beta have the
same marginals, without any stationarity hypothesis. Thus
\[
\begin{aligned}
 t_F(\tau)-2a_n
 ={}&\mathcal B_{2\ell}(\tau\|\tau_1\otimes\tau_2)
      -I(A_1:A_2)_\tau\\
   &-\sum_{i=1}^2[a_n-t_{K_n}(\tau_i)].
 \end{aligned}
 \tag{C23.68}
\]
The Bregman term equals `2I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2)`.
Equation C23.68 recovers the known interaction-minus-local-deficit
formula and is not an additional bound. It makes clear how a universal
curvature estimate must preserve the local deficits when the external
optimizer face does not cover the joint input.

## C23.10. Disposition

Positive results: dimension-free modular remainder and affine regret
transport with full quantum boundary; a sharp identification of the unpaid
modular witness; an actual low-information diagonal-flag regret/price
budget with no transcript-depth factor; and a paid two-block reduction
that retains the external local optimizer and all branch marginal regrets.
The strongest added operator structure is C23.47-64: arbitrary true
matched-cut prices are concave with PSD modular gradients, genuine trees
have an exact root pullback ledger, and the nonlinear remainder is an
explicit sum of same-experiment DPI deficits. This exposes a positive
joint decoder discount rather than bounding it away.

Negative result: original exact optimality, even zero input-divergence
budget at every node, does not imply small conditional-channel regret.
For actual fixed positive noise this regret can be linear, while logical
price at exact asymptotically optimal roots is sublinear. Keeping a common
input alone does not fix this relaxation.

The actual effective T_G upper envelope remains OPEN. The paid estimate
C23.38 and the exact curvature criteria C23.66-68 specify what remains
to be bounded; neither proves that the signed residual decreases under
a useful low-cost cut. A gradient budget and an endpoint flattening
estimate do not replace that nonlinear compatibility theorem.


\clearpage

# D23 - independent audit, low-entropy disclosure, and actual conditioning obstructions

All entropies and divergences use base-two logarithms; `ln` is natural.
The actual effective `G_n` tail remains OPEN. This chapter distinguishes
actual-singlet counterexamples from generic channel tests and from
conditional sufficient estimates. No environment record is free in the
operational protocol.

## D23.1. Independent derivation of the matched-branch identity

Let `F:A -> B` have an actual Stinespring isometry `W:A -> B E`.
For mutually orthogonal projectors `Pi_j` summing to the full actual bath
support, set
\[
E_j=W^\dagger(I_B\otimes\Pi_j)W,\qquad
 W_j=(I_B\otimes\Pi_j)WE_j^{-1/2}.
 \tag{D23.1}
\]
The inverse is on `supp E_j`. The last map is an isometry from that support,
because `W_j^dagger W_j=I_supp E_j`. For any state `rho`, let
\[
q_j=\operatorname{Tr}E_j\rho,\qquad
 \eta_j=E_j^{1/2}\rho E_j^{1/2}/q_j.
 \tag{D23.2}
\]
Zero-probability branches are omitted. The same `W_j` defines the receiver
`F_j` and its whole complement. In particular no independent choice of a
receiver reconstruction and a bath reconstruction is made.

Purify the input by `R`. The unnormalized conditional vector obtained by
projecting the actual bath equals the vector obtained by first applying
`sqrt E_j` to the input and then `W_j`. Hence its reference marginal has
the spectrum of `eta_j`. The nonselective projection on E leaves RB,
and therefore R and B, unchanged. Every conditional RBE branch is pure.
Consequently, in the actual post-cut cq state,
\[
\begin{aligned}
 S(\rho)-\sum_jq_jS(\eta_j)&=I(J:R),\\
 S(B)-\sum_jq_jS(B_j)&=I(J:B),\\
 S(E)-\sum_jq_jS(E_j)&=I(J:RB).
 \end{aligned}
 \tag{D23.3}
\]
The third equality uses purity before and within every branch, not an
assertion that dephasing E leaves E unchanged. Substituting into
`t=2S(B)-2S(E)-S(A)` gives
\[
\boxed{t_F(\rho)=\sum_jq_jt_{F_j}(\eta_j)-\mathcal P_R,\qquad
 \mathcal P_Z:=I(J:Z)+2I(J:Z|B).}
 \tag{D23.4}
\]
For classical J both mutual informations are nonnegative and at most H(J),
so `0<=P_R<=3H(J)`. The bound is not a statement that H(J) is the only
relevant geometric complexity of the induced branch channel.

### Untouched quantum memory changes the correction's sign

Now keep a quantum system C untouched, purify CA by R, and use the helper
\[
t_{F|C}=2S(B|C)-2S(E|C)-S(A|C).
 \tag{D23.5}
\]
The actual input posterior is on CA, using `I_C tensor sqrt E_j`.
Purity and the unchanged marginals give
\[
\begin{aligned}
 S(B|C)-\sum_jq_jS(B_j|C_j)&=I(J:BC)-I(J:C),\\
 S(E|C)-\sum_jq_jS(E_j|C_j)&=I(J:RB)-I(J:C),\\
 S(A|C)-\sum_jq_jS(A_j|C_j)&=I(J:R)-I(J:C).
 \end{aligned}
 \tag{D23.6}
\]
Thus
\[
\boxed{t_{F|C}(\rho_{CA})
 =\sum_jq_jt_{F_j|C}(\eta_j)-[\mathcal P_R-\mathcal P_C].}
 \tag{D23.7}
\]
Each P is nonnegative but their difference need not be. An old reference
which no longer purifies the conditional state cannot be substituted for R.

## D23.2. Actual memory corrections can be negative and extensive

Take the actual K4 channel and the maximally entangled state of its
two-dimensional complete singlet input A4 with a memory qubit C. Then
CA is pure and R is trivial. Reveal the entire actual Pauli error word,
either at once or successively one physical site at a time. Every effect
is scalar, so each input posterior on CA is unchanged. Each fully revealed
receiver branch is an isometric copy of the input. Therefore
\[
t_{K_P|C}=-1,\qquad
 t_{K_4|C}=-t_{K_4}(\omega_4),\qquad
 \omega_4=I_{A_4}/2.
 \tag{D23.8}
\]
Alternatively the direct penalty has `I(J:C)=0` and
\[
I(J:C|B)=S(\omega_4)-I_c(\omega_4,K_4)=I(C:E).
\]
It follows exactly that
\[
\boxed{\sum_Pw_Pt_{K_P|C}-t_{K_4|C}=-2I(C:E).}
 \tag{D23.9}
\]
The independently certified actual spectrum in D22.1 proves
`t_K4(omega4)<-1/4` on the whole interval `p in [1/8,1/4)`.
Since `I_c=(t+1)/2`, the actual leakage is greater than 5/8, giving
\[
\boxed{\sum_Pw_Pt_{K_P|C}-t_{K_4|C}<-5/4.}
 \tag{D23.10}
\]
Repeat m such modules, with their full purifying memory C, in the legal
subspace `A4^tensor m subset A_(4m)`. Entropies add under the actual noise,
and the correction is less than `-5m/4`. This is an actual model example
showing why the helper's correction cannot be treated as a positive
leakage budget. The input is not claimed to be a global score optimizer.

## D23.3. Exact root optimality does not survive clairvoyant branch optimization

In the actual Pauli dilation
\[
W_n=\sum_P\sqrt{w_P}\,PV_n\otimes|P\rangle_E,
 \tag{D23.11}
\]
full label disclosure gives `E_P=w_P I`. Thus every input posterior is
exactly the original input, while every terminal channel `K_P` is an
isometry. Its optimal score is `log_2 d_n` because
\[
t_{K_P}(\rho)=S(\rho).
 \tag{D23.12}
\]
For an exact original optimizer alpha the average terminal regret is
therefore
\[
\boxed{\mathfrak R_{\rm terminal}=\log_2d_n-S(\alpha).}
 \tag{D23.13}
\]
The posterior relative entropy between alpha and itself is zero at every
node. A posterior-state ledger alone cannot see this change of optimizer.

### An all-n actual lower bound

For an arbitrary complete-singlet input, each physical qubit is maximally
mixed. Chain rule and receiver processing imply
\[
\begin{aligned}
 I(R:B^n)
 &=\sum_i I(R:B_i|B_{<i})\\
 &\le\sum_i I(RB_{<i}:B_i)\\
 &\le\sum_i I(RA_{\ne i}:B_i)
 =n[2-H_4(p)],
 \end{aligned}
 \tag{D23.14}
\]
where `H_4(p)=h2(p)+p log_2 3`. The last equality follows because
`RA_(not i)` purifies a maximally mixed physical qubit: its channel state
is an isometric copy of the Bell-diagonal Pauli Choi state with entropy
H4(p). This proves the needed bound directly; no general additivity
theorem is silently imported.

Since `t(alpha)=2I(R:B)-3S(alpha)>=0`,
\[
S(\alpha)\le\frac{2n}{3}[2-H_4(p)].
 \tag{D23.15}
\]
H4 is increasing up to p=3/4. At p=1/8, elementary integer inequalities
`7^7<2^20` and `3^2>2^3` imply
\[
h_2(1/8)>1/2,\qquad (\log_2 3)/8>3/16,
 \qquad H_4(1/8)>11/16.
 \tag{D23.16}
\]
Thus `S(alpha)<7n/8` for every p in `[1/8,1/4)`. The Catalan dimension
satisfies `d_n>=2^n/(n+1)^2`: the largest binomial coefficient is at least
the mean `2^n/(n+1)`, and `n/2+1<=n+1`. Combining gives
\[
\boxed{\mathfrak R_{\rm terminal}
 >n/8-2\log_2(n+1).}
 \tag{D23.17}
\]
This is an extensive leaf regret for actual exact optimizers, despite
unchanged posteriors and zero input-comparison divergence.

### A minimal exact-optimizer test with zero logical penalty

The inherited physical erasure comparison gives, with d=4p/3,
\[
t_{K_4}(\rho)\le(1-12d^2+8d^3)S(\rho).
 \tag{D23.18}
\]
For clarity its ingredients are: `N_p` is a receiver-degraded erasure
channel of erasure probability d; the one-site marginal of every A4 state
is I/2; its three-site marginal is isometric to `(I2/2) tensor rho`.
The erasure coherent information sums over retained subsets. Two-site
terms cancel with their complements; the remaining terms yield
`(1-6d^2+4d^3)S(rho)` before converting to t. At d=21/64 the coefficient
in (D23.18) is exactly `-307/32768`, and it decreases thereafter.
Consequently every pure A4 state is an exact optimizer with a4=0 for
\[
p\in[63/256,1/4).
 \tag{D23.19}
\]
Start from such a pure alpha. Reveal the true Pauli labels successively,
using four-outcome cuts. The input stays alpha; R is trivial, so every
logical penalty P_R is zero; root regret and all input divergences are
zero. Yet terminal isometric-channel regret is exactly one. This sharply
refutes paying a reoptimized branch's regret solely by those quantities.
It does not refute a bound charging the entropy or geometry of disclosure.

## D23.4. Product scalar cuts have the compensation direction stated by root/B

For two blocks define the interaction score
\[
\Xi=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2).
 \tag{D23.20}
\]
For local Pauli-label cuts with scalar effects, the labels J1,J2 are
independent of the input and of one another. Conditional input states
remain the initial state. Marginal outputs at one block do not depend
on the other block's record. Therefore the flagged receiver mutual
information equals the average branch receiver mutual information, and
the locally pinched bath mutual information equals its average branch
counterpart. Set
\[
U_B=I(B_1J_1:B_2J_2)-I(B_1:B_2)\ge0,
\]
\[
C_E=I(E_1:E_2)-I(\mathcal D_1E_1:\mathcal D_2E_2)\ge0.
 \tag{D23.21}
\]
Both signs are data processing. Direct substitution gives
\[
\boxed{\Xi-\sum_{j_1,j_2}q_{j_1}q_{j_2}\Xi_{j_1j_2}
 =2U_B+2C_E\ge0.}
 \tag{D23.22}
\]
Equivalently this is the sum of marginal disclosure penalties minus the
joint disclosure penalty. In the full-Pauli case, each branch is locally
isometric and each pinched bath is input-independent, so
\[
\overline\Xi=-I(A_1:A_2),\quad
 U_B=I(A_1:A_2)-I(B_1:B_2),\quad
 C_E=I(E_1:E_2).
 \tag{D23.23}
\]
These equalities independently check the direction. This positive term
does not automatically supply an upper bound on joint advantage. A
candidate proof must keep its actual sign and the joint/local regrets.

## D23.5. Independent proof of low-entropy Pauli-disclosure paid closure

This is a positive audit of A's main transport estimate, not a G-tail
theorem. Let w be the actual product Pauli law on n physical sites, let
J be an input-independent classical coarsening of the error word, and
write `q_j=P(J=j)`, `nu_j=P(Pauli word | J=j)`. Then
\[
\sum_jq_jD(\nu_j\Vert w)=\mathcal I:=I(P:J)\le H(J),\qquad \mathcal I\le H(P)=nH_4(p).
 \tag{D23.24}
\]
Stochastic coarsenings are also allowed; only classical noise-label
conditioning is used here, not arbitrary coherent bath projectors.

For each nu construct a coupling with `Q~nu`, `P~w` sequentially.
Conditional on the full past, maximally couple `Q_i~nu_i(.|Q_<i)` and
`P_i~w_i`. The P_i marginal is w_i independently of the full past, so
the P word is genuinely product. Pinsker in bits, Cauchy-Schwarz and
the classical KL chain rule give
\[
d:=\mathbb E d_H(P,Q)
 \le\sum_i\mathbb E\operatorname{TV}(\nu_i(.|Q_{<i}),w_i)
 \le\sqrt{\frac{n\ln2}{2}D(\nu\Vert w)}.
 \tag{D23.25}
\]
This is a direct proof of the needed Marton-type estimate.

Let Delta be the Pauli difference `P^(-1)Q`, modulo global phases.
Its i-th label is nonidentity exactly when P_i differs from Q_i. Hence
\[
H(\Delta)\le\sum_i[h_2(x_i)+x_i\log_2 3]
 \le n\phi(d/n),\quad
 \phi(x)=h_2(x)+x\log_2 3.
 \tag{D23.26}
\]
Use the common coupling to flag Delta at the receiver. The two flagged
receiver states, arising from P and Q, are related by controlled Pauli
Delta. Pauli phases disappear in conjugation. Their flagged coherent
informations are equal. Removing the flag reduces coherent information
by `I(R:Delta|B)` in each experiment, a number in `[0,H(Delta)]`.
For every fixed legal input, including arbitrary purifying reference,
\[
\boxed{|t_{K_\nu}(\rho)-t_{K_w}(\rho)|\le2H(\Delta).}
 \tag{D23.27}
\]
This is a uniform input bound, hence also compares the optimized scores.
It retains the whole actual complements via the coherent-information
identity, without dephasing the original bath in the score.

First average (D23.26) over j using concavity of phi, then use (D23.25)
and (D23.24). Phi is increasing only up to 3/4, so the universal statement
uses its increasing concave envelope `bar phi(x)=phi(min(x,3/4))`. For the
actual p<1/4, `I(P:J)<=nH4(p)<3n/2`, and the argument below is smaller
than 3/4, so the envelope coincides with phi. A stochastic record may
contain independent random bits; H(J) need not be bounded by H(P).
We obtain
\[
\boxed{\mathbb E_j\sup_\rho|t_{K_{\nu_j}}(\rho)-t_{K_w}(\rho)|
 \le C_{\rm flag}(n,\mathcal I):=
 2n\bar\phi\!\left(\sqrt{\frac{\ln2}{2n}\mathcal I}\right).}
 \tag{D23.28}
\]
For deterministic records, `I(P:J)=H(J)`, recovering the entropy form.
For stochastic records the information form can be strictly stronger.
Do not substitute the square-root bound inside phi separately at rare
branches with large D.

Write a for the original optimum, a_j for branch optima, and choose an
original exact optimizer alpha. Scalar effects leave alpha unchanged,
and the exact matched identity gives `E_j t_j(alpha)>=t(alpha)=a`.
Also `a_j<=a+sup_rho|t_j(rho)-t(rho)|`, so
\[
\boxed{\mathbb E_j[a_j-t_j(\alpha)]+\mathcal P_R
 =\mathbb E_j a_j-a\le C_{\rm flag}(n,\mathcal I).}
 \tag{D23.29}
\]
Both terms on the left are nonnegative. For any original rho the exact
identity instead gives
\[
\mathbb E_j[a_j-t_j(\rho)]+\mathcal P_R(\rho)
 \le [a-t(\rho)]+C_{\rm flag}(n,\mathcal I).
\]
A fixed final transcript may gather many sequential classical disclosure
steps; this bound charges its total information once. Repeatedly paying
H(J) at every node is unnecessary.

When `mathcal I=o(n)`, the cost is explicitly
`O(sqrt(n mathcal I) log(n/mathcal I))`. This is a genuine quantitative statement about
actual branch reoptimization, in contrast to a root input-D ledger.
It does not show that a low-entropy transcript also simplifies the
remaining joint optimization. Taking J constant gives cost zero and
leaves the original G problem unchanged.

### Quantum-memory helper: the factor is four, and it can be sharp

For the helper (D23.5), the same controlled-Pauli coupling preserves the
flagged values of `2S(BC)-2S(RB)`. Inserting the flag changes the score by
\[
2[I(R:\Delta|B)-I(C:\Delta|B)].
 \tag{D23.30}
\]
Each difference lies in `[-H(Delta),H(Delta)]`, giving the safe bound
\[
\boxed{|t_{K_\nu|C}(\rho)-t_{K_w|C}(\rho)|\le4H(\Delta).}
 \tag{D23.31}
\]
The unconditioned factor two remains valid when arbitrary untouched
memory is included in the receiver and the unconditioned score is used.
It must not be silently reused for the different conditional helper.

There is a sharp generic Pauli example. Let A=A1A2 and prepare
`Bell(R,A1) tensor Bell(C,A2)`. Let mu fairly dephase A1 in Z while
leaving A2 unchanged; let nu fairly dephase A2 instead. Couple both by
one fair bit D, so `P=Z1^D`, `Q=Z2^D`, and `H(Delta)=1`. Direct entropy
evaluation gives
\[
t_{\mu|C}=-2,\qquad t_{\nu|C}=+2.
 \tag{D23.32}
\]
Thus a universal `2H(Delta)` helper bound is false, while (D23.31) is
sharp. This is a generic nonidentical-noise Pauli test, not falsely
presented as the original iid full-singlet root model. The actual
negative-memory example (D23.10) is separate.

## D23.6. Minimal actual nonproduct cut from an exact external product optimizer

Use two actual complete A4 blocks and p in `[63/256,1/4)`. Start from
the exact local product optimizer `|0_L0_L>`. Put d=4p/3. The actual
eight-site channel has a convex decomposition with an all-replacement
branch of probability d^8. Its Bob output is maximally mixed and its
whole environment contains the original physical input coherently.
This is a valid Stinespring dilation of the same channel. On the minimal
common bath support it is a fixed isometric embedding, and any further
projective implementation uses a clean Naimark ancilla. The construction
is a physically valid bath instrument; it need not be a projector in
the bare Pauli-label basis and is not a local-product cut.

Inside that branch, project the retained input copy onto
`|Phi_L>=(|0_L0_L>+|1_L1_L>)/sqrt2`. Group this successful outcome into
J=0 and all other outcomes into J=1. The actual input effect on the
two-block singlet is
\[
E_0=d^8|\Phi_L\rangle\langle\Phi_L|,\qquad
 q_0=d^8/2,\qquad \eta_0=|\Phi_L\rangle\langle\Phi_L|.
 \tag{D23.33}
\]
The root R is trivial, so its logical disclosure penalty is exactly
zero. Both root local regrets are also zero by (D23.19). Nevertheless
the conditional input marginals are omega4, and their scores in the
original local channel obey
\[
\begin{aligned}
 &\mathbb E_J\{[a_4-t_{K_4}((\eta_J)_1)]
                +[a_4-t_{K_4}((\eta_J)_2)]\}\\
 &\qquad\ge q_0[-2t_{K_4}(\omega_4)]
 \ge (21/64)^8\,(307/32768)>0.
 \end{aligned}
 \tag{D23.34}
\]
All branch local regrets are nonnegative, so the other outcome may be
dropped in this lower bound. This refutes paying original-channel
posterior local regrets solely by the root local regret and P_R.

The matched J=0 receiver is a channel on a one-dimensional input support;
it is not the tensor product of the original K4 channels applied to the
two posterior marginals. Its score on the pure posterior is zero, just
as required by (D23.4). There is no contradiction to the matched
identity. The example precisely locates the lost residual-channel
compatibility in an overstrong regret shortcut. It does not refute
product-effect cuts or an estimate paying cut geometry and real weights.

## D23.7. One actual binary global cut can have extensive quantum geometry

The following construction improves the first repetition-code test: a
linear erasure code reduces its physical length from `O(m log m)` to
`O(m)`. It is an actual-channel obstruction to bounding arbitrary global
cut geometry by the number of exposed classical bits. It is not a
counterexample to a local-product cut theorem or to a theorem restricted
to original global optimizers.

Fix a compact noise interval I with positive lower endpoint, and fix any
explicit rational number
\[
0<c_0\le\inf_{p\in I}(4p/3)^4.
 \tag{D23.35}
\]
Every physical four-spin module is in its complete two-dimensional
singlet. In the replacement decomposition
\[
\mathcal N_p=\eta\,\mathrm{id}+(1-\eta)\mathcal R_2,
 \qquad\eta=1-4p/3,
\]
its true environment has an all-replacement flag with probability
`c_p=(4p/3)^4`. Conditional on this flag, the original four-spin input
is coherently present in the environment, while Bob is maximally mixed.
A dilation with an orthogonal mixture flag is an isometric realization
of the same actual channel. Measuring its retained input in the logical
basis therefore reads a logical bit without error with probability c_p.
The flag is independent of the logical input.

### A deterministic finite construction of a suitable linear code

Let `m>=3` and `L=ceil(8m/c_0)`. There is a full-rank binary matrix
`G in F_2^(L times m)` such that retaining each row independently with
probability c_p leaves rank m with probability at least 7/8, simultaneously
for all p in I. To prove existence, first choose all rows independently
and uniformly in `F_2^m`. For each nonzero v, a row is both retained and
has `g dot v=1` with probability `c_0/2`. A union bound gives
\[
\begin{aligned}
 \mathbb E_G\Pr(\operatorname{rank}G_{\rm retained}<m)
 &\le (2^m-1)(1-c_0/2)^L\\
 &\le 2^m e^{-4m}<1/8.
 \end{aligned}
 \tag{D23.36}
\]
The last strict bound follows already from `e>2`. Any matrix with failure
probability below one has full rank before erasure. Success probability
is increasing in the row-retention probability, so a witness for c_0
works throughout I.

This existence claim also has a deterministic, finite selection rule.
For partial rows `g_1,...,g_l`, put
\[
B_l=\sum_{v\ne0}(1-c_0)^{\#\{r\le l:g_r\cdot v=1\}}.
\]
Averaging the next row multiplies B_l by `1-c_0/2`; select the
lexicographically first row whose B is no larger than this average.
After L steps,
`B_L<1/8`; a union bound over nonzero kernel vectors certifies the
claimed erasure-decoding success. All comparisons are rational when
c_0 is rational. Thus the theorem does not require treating a random
numerical code as an existence certificate.

### The actual binary bath instrument and its exact effect

Encode an m-bit string x into L logical four-spin modules as
\[
|x\rangle_G=\bigotimes_{r=1}^{L}|(Gx)_r\rangle_L.
 \tag{D23.37}
\]
These are orthonormal legal vectors in the complete singlet of
`n=4L` physical spins. On each of two such blocks, observe only the
all-replacement flags. If the retained rows have full rank, the bath
can read the retained logical bits and determine x exactly. Declare
J=0 when both blocks decode successfully and `x dot y=0 mod 2`; group
all other outcomes into J=1. The classical fine outcomes may remain
inside the bath; only J is exposed in this analysis.

The encoded code spaces are invariant for this valid bath instrument's
input effects. On their tensor product its exact effect is
\[
E_0=s_p P_+,\qquad
 P_+=\sum_{x\cdot y=0}|x,y\rangle_G\langle x,y|,
 \qquad s_p\ge(7/8)^2>1/2.
 \tag{D23.38}
\]
Indeed success depends only on the independent flags. Given successful
flag patterns, the retained logical bits distinguish all x and y, so
coarse graining the resulting orthogonal bath readouts gives precisely
the diagonal parity projector P_+. More than a compressed-effect claim
is needed here: every fine input effect is a scalar times a product of
logical-basis projectors on retained four-spin modules, with identity
on the other modules. Each encoded computational codeword is therefore
an eigenvector of every fine effect. These module-singlet projectors
commute with total spin, so restriction to the complete singlet does
not change this invariance. Consequently the full E_0, and hence its
square root, acts on the encoded space exactly as stated.

This is generally a global,
nonproduct bath POVM. A projective realization can use a clean Naimark
ancilla; it is not falsely identified with a bare Pauli-label projector.

Let `d=2^m` and take the root input
\[
|u\rangle_G\otimes|u\rangle_G,\qquad
 |u\rangle_G=d^{-1/2}\sum_x|x\rangle_G.
 \tag{D23.39}
\]
It is a pure product across the two actual blocks. Thus R is trivial,
`P_R=0`, and the exposed record has at most one bit of entropy. Nevertheless
\[
q_0=s_p\frac{d+1}{2d}\ge1/4,
 \qquad
 |\psi_+\rangle=\frac1{\sqrt{d(d+1)/2}}
       \sum_{x\cdot y=0}|x,y\rangle_G.
 \tag{D23.40}
\]
The state in the second expression is the matched Lueders input
posterior. It is not claimed to be a pure state in Bob's two outputs.
The matched residual channel can retain its correlations in the bath.

### Exact entropy and operator-Schmidt witnesses

Let `H_(xy)=(-1)^(x dot y)` be the d-dimensional real Walsh matrix and
let J_d be the all-ones matrix. The coefficient matrix of the pure
posterior is
\[
A=(J_d+H)/\sqrt{2d(d+1)},\qquad
 AA^T=\frac{I+J_d+\mathbf1 e_0^T+e_0\mathbf1^T}{2(d+1)}.
 \tag{D23.41}
\]
Here `HH^T=dI`. Every vector perpendicular to both 1 and e_0 is an
eigenvector of the reduced density matrix with eigenvalue
`1/[2(d+1)]`, giving that eigenvalue multiplicity at least d-2. Therefore
\[
S((\psi_+)_1)
 \ge\frac{d-2}{2(d+1)}\log_2[2(d+1)]\ge m/3
 \quad(m\ge3).
 \tag{D23.42}
\]
The other eigenvalues have nonnegative entropy contribution. Purity
and nonnegativity of the J=1 branch's mutual information imply
\[
\boxed{\mathbb E_J I(A_1:A_2)_{\eta_J}\ge m/6.}
 \tag{D23.43}
\]
Since `n=4 ceil(8m/c_0)`, this lower bound is linear in physical block
length along the constructed sequence; specifically it is at least
`c_0(n-4)/192`.

The operator-Schmidt rank of E_0 on the encoded tensor product is d:
the diagonal projector's coefficient matrix is `(J_d+H)/2`, and
\[
\det(H+\mathbf1\mathbf1^T)
 =\det H\,[1+\mathbf1^T H^{-1}\mathbf1]=2\det H\ne0,
 \quad H^{-1}=H/d.
 \tag{D23.44}
\]
Local compression cannot increase operator-Schmidt rank. Thus the
original two-block actual bath effect has operator-Schmidt rank at
least `2^m`, despite the single binary exposed record.

### Faithful product roots do not remove the obstruction

Replace each pure root by
\[
\sigma_{i,\epsilon}=(1-\epsilon)|u\rangle\langle u|
                +\epsilon I_{A_n}/d_n,
 \qquad \sigma_\epsilon=\sigma_{1,\epsilon}\otimes
                              \sigma_{2,\epsilon}.
 \tag{D23.45}
\]
This input is faithful on the complete external tensor-product domain
and still a product across the blocks. Its purifying reference obeys
\[
S(R)\le2h_2(\epsilon)+2\epsilon\log_2d_n,
 \qquad\mathcal P_R\le5S(R)
 \le10h_2(\epsilon)+10\epsilon\log_2d_n.
 \tag{D23.46}
\]
For the first inequality use entropy concavity in its elementary
mixture upper-bound form; for the second use `I(J:R)<=S(R)` and
`I(J:R|B)<=2S(R)`.

The input trace distance from the pure root is at most `2 epsilon`.
CP trace contraction and normalization of the J=0 branch, whose root
probability is at least 1/4, imply posterior trace distance at most
`32 epsilon` for `epsilon<=1/64`. Entropy continuity on the two input
blocks consequently gives
\[
\left|I(A_1:A_2)_{\eta_{0,\epsilon}}
               -I(A_1:A_2)_{\psi_+}\right|
 \le128n\epsilon+3h_2(32\epsilon).
 \tag{D23.47}
\]
The J=0 probability changes by at most `2 epsilon`; its ideal mutual
information is at most `2n`. Dropping the other branch therefore gives
the explicit lower bound
\[
\mathbb E_J I(A_1:A_2)_{\eta_{J,\epsilon}}
 \ge m/6-132n\epsilon-3h_2(32\epsilon).
\]
Taking `epsilon=n^-3` makes the logical penalty tend to zero while
preserving the extensive lower bound (D23.43), up to an o(1) error.

This is a geometric witness, not a global score-optimizer witness.
The original local optimizer deficits are not asserted to be small.
Its precise conclusion is that low classical record entropy, even
with a vanishing logical-reference penalty and faithful product roots,
does not control a general global bath cut's conditional input quantum
correlations. A useful proof interface must preserve local-product
geometry, pay a stronger quantity, or exploit genuine optimizer
information beyond this ledger.

## D23.8. Independent audit of the quantum-flag degradability obstruction

The following results were developed by B/root and independently
rederived here. Let an error-dependent quantum-flag extension have the
specific form
\[
\widehat K(\rho)=\sum_Pw_P PV_n\rho V_n^\dagger P^\dagger
                     \otimes\sigma_P^F,
 \qquad\operatorname{Tr}_F\widehat K=K.
 \tag{D23.48}
\]
Mixed, nonorthogonal flags are allowed. The assumption is a fixed flag
state conditional on a classical Pauli label, independent of the input;
it is not an assumption about every possible coherent bath extension.
For a fixed input purification the actual RBF state has the Markov
preparation `RB <- P -> F`. Thus
\[
\begin{aligned}
 I_c(\widehat K,\rho)-I_c(K,\rho)
 &=I(R:F|B)\\
 &\le I(RB:F)\le I(P:F).
 \end{aligned}
 \tag{D23.49}
\]
The last information is the Holevo quantity of `{w_P,sigma_P}`. The
Markov assertion is about the explicit cq preparation, not about a
jointly measured true complementary bath.

A degradable channel has nonnegative coherent information on every
input. For completeness, let its degrading channel have an isometric
extension `B -> E G`. Then `I_c=S(G|E)`, a concave function of the input.
It vanishes on pure inputs by purity of the original channel dilation.
A pure-state decomposition therefore proves nonnegativity. In
particular, if (D23.48) is degradable,
\[
I(P:F)\ge-I_c(K,\rho)\quad\hbox{for every input rho}.
 \tag{D23.50}
\]

### The simple hash-threshold obstruction

For the flat complete-singlet input omega, put
`L_n=n-log_2 d_n`. The true Pauli bath has the same diagonal w for
all inputs. At the maximally mixed physical input its state is exactly
`diag w`. Hence DPI gives
\[
\begin{aligned}
 nH_4(p)-S(K^c\omega)
 &=D(K^c\omega\|\operatorname{diag}w)\\
 &\le D(V_n\omega V_n^\dagger\|I/2^n)=L_n.
 \end{aligned}
 \tag{D23.51}
\]
Since Bob's entropy is at most n,
\[
\boxed{I(P:F)\ge n[H_4(p)-1]-L_n.}
 \tag{D23.52}
\]
The unique root of `H_4(p)=1` in `(0,1/4)` is the usual hash point
(approximately 0.1892896 in our total-Pauli-error convention). Only
above that point does (D23.52) alone imply linear flag information.
This limitation disappears with the following stronger actual input.

### An explicit rare-mixture witness works on every nonzero compact interval

Write `delta_p=(4p/3)^4` and fix a positive lower bound
`delta_0<=inf_I delta_p`. On A4 choose orthogonal logical pure inputs
`|0_L>,|1_L>` and let `rho_q=(1-q)|0_L><0_L|+q|1_L><1_L|`.
The actual channel has the exact receiver decomposition
\[
K_4=\delta_p\mathcal R_{16}+(1-\delta_p)\mathcal L_p,
 \qquad K_4(|0_L\rangle\langle0_L|)\succeq\delta_p I_{16}/16.
 \tag{D23.53}
\]
The map L_p is CPTP because all remaining terms in the replacement
mixture are CPTP. The coherent information of each pure endpoint is
zero. Thus the mixture's coherent information is the difference of
the receiver and bath Holevo quantities. Donald's relative-entropy
identity and (D23.53) give
\[
\chi_B\le q D(B_1\|B_0)\le q\log_2(16/\delta_p).
 \tag{D23.54}
\]
In the actual bath, measuring only the mixture flag is allowed. In its
all-replacement branch the complete input is available; the two
orthogonal logical inputs are distinguishable without error. Bath
data processing and the classical flag chain rule therefore give
\[
\chi_E\ge\delta_p h_2(q).
 \tag{D23.55}
\]
No environment readout has been added to Bob in this estimate. It is
an information lower bound inside the true complementary channel.
Set the explicit, possibly extremely small, positive constant
\[
q_0=2^{-[\log_2(16/\delta_0)+1]/\delta_0}.
 \tag{D23.56}
\]
Since `h2(q)>=q log_2(1/q)`, throughout I we have
\[
\begin{aligned}
 I_c(K_4,\rho_{q_0})
 &=\chi_B-\chi_E\\
 &\le q_0[\log_2(16/\delta_p)
                  -\delta_p\log_2(1/q_0)]\le-q_0.
 \end{aligned}
 \tag{D23.57}
\]
For any even n, let `m=floor(n/4)`. Tile m legal A4 modules with the
same state; if `n=4m+2`, append a pure two-spin singlet. Their product
is a legal input in the complete A_n. The actual physical noise is a
product, so coherent information adds and the pure appended pair
contributes zero. Consequently (D23.50) yields
\[
\boxed{\widehat K_{n,p}\ \hbox{degradable}
 \quad\Longrightarrow\quad I(P:F)\ge\lfloor n/4\rfloor q_0}
 \quad(p\in I).
 \tag{D23.58}
\]
This rules out an exact degradable extension of form (D23.48) with
sublinear Pauli-flag Holevo information on every fixed compact interval
of strictly positive noise. The constant is small and should not be
confused with an optimized capacity bound. It is a structural obstruction
to a low-information degrader shortcut.

### Approximate degradability uses the small reference, not Bob's dimension

Suppose a degrading map has half-diamond error at most epsilon in [0,1]. On the
tiled witness, the purifying reference has dimension `2^m`. Winter's
conditional-entropy continuity bound gives, with
`g(epsilon)=(1+epsilon)h2(epsilon/(1+epsilon))`,
\[
I(R:\widehat E)\le I(R:\widehat B)
                      +2m\epsilon+g(\epsilon).
 \tag{D23.59}
\]
To see the direction, the reconstructed bath is obtained from the
receiver, and its R joint state is within epsilon of the true bath's
joint state. DPI followed by continuity of `S(R|E)` proves (D23.59).
Purity gives `I(R:widehat E)-I(R:widehat B)=-2I_c(widehat K)`, so
\[
I_c(\widehat K,\rho_{q_0}^{\otimes m})
 \ge-m\epsilon-g(\epsilon)/2.
\]
Combining this with (D23.49) and (D23.57) proves
\[
\boxed{I(P:F)\ge m(q_0-\epsilon)-g(\epsilon)/2.}
 \tag{D23.60}
\]
Thus a vanishing-error version still needs linear flag information.
The definition of the error must include the correct true complement
of the flagged channel; using the original unflagged complement as
that target would be a different assertion.

## D23.9. Current disposition

The exact matched identity, the low-information classical-Pauli paid
regret theorem, and the stated error-dependent quantum-flag obstruction
pass independent audit. The quantum-memory helper needs its signed
correction and a factor four in the general coupling bound. Exposing
all errors can create extensive clairvoyant terminal regret even at an
actual exact optimizer. Arbitrary global cuts can hide extensive quantum
input geometry in a single classical bit. These facts constrain the
legitimate next proof interface; they do not establish an effective
actual G_n tail.

The remaining theorem needs a cut which both simplifies the same
remaining joint optimization and has a genuinely sublinear cumulative
transport/disclosure cost. It must preserve local-product residual
geometry or explicitly pay its failure, retain common inputs before
reoptimization, and control the unrevealed remainder. No such complete
actual construction has been proved here. The actual effective tail is
OPEN.


\clearpage

# R23 - actual conjugacy-class randomization with an arbitrary quantum boundary

This is an all-even-block theorem for the actual complete singlet
representation. It is an endpoint randomization theorem, **not** an upper
bound on the root joint gain. All diamonds use the full norm, not half of
it. All logarithms in entropic statements are base two.

The representation-theoretic input is the known rectangular Kronecker
square formula, explicitly used and checked in Round17, from Manivel,
arXiv:0809.3710, and Bessenrodt-Bowman, arXiv:1609.03596v1,
Proposition3.3(ii). Its use is not claimed as a new representation theorem.
The diamond comparison and the elementary effective reciprocal-degree
estimate below are derived here from that input. A independently checked
both arguments. No priority claim is made.

## R23.1. The exact object and its multiplicity-free modes

Let n be even, A=A_n the COMPLETE n-spin singlet, d=dim A, and U the
irreducible S_n representation of shape (n/2,n/2) on A. For a permutation
g, write C(g) for its conjugacy class and define
\[
P_{[g]}(X)=\frac1{|C(g)|}\sum_{h\in C(g)}U_hXU_h^\dagger,
 \qquad T(X)=\operatorname{Tr}(X)I_A/d.
 \tag{R23.1}
\]
The cited Kronecker theorem gives
\[
\operatorname{End}(A)=\bigoplus_{\Lambda\in\mathscr L_n}V_\Lambda,
 \qquad
 \mathscr L_n=\{\Lambda\vdash n:\ell(\Lambda)\le4,
      \text{all parts even}\}
 \cup\{\Lambda\vdash n:\ell(\Lambda)=4,
      \text{all parts odd}\}.
 \tag{R23.2}
\]
Every summand has multiplicity one. Zero-padded parts in the first set
are even. Let f^Lambda=dim V_Lambda, and Pi_Lambda its HS-orthogonal
projector. Schur's lemma and a class-character trace give
\[
P_{[g]}=\sum_{\Lambda\in\mathscr L_n}
      \frac{\chi_\Lambda(g)}{f^\Lambda}\Pi_\Lambda,
 \qquad T=\Pi_{(n)}.
 \tag{R23.3}
\]
The number of labels is polynomial but the projector ranks need not be.
Nothing in (R23.3) asserts that a quantum input becomes classical.

## R23.2. Covariance removes the usual input-dimension loss in the diamond norm

Let D=P_[g]-T, a Hermiticity-preserving covariant map on this irreducible
input. Use the UNNORMALIZED Choi matrix
\[
J_D=(\mathrm{id}\otimes D)(|\Omega\rangle\langle\Omega|),
 \quad |\Omega\rangle=\sum_{a=1}^d|a a\rangle.
 \tag{R23.4}
\]
Covariance implies J_D and |J_D| commute with every
bar U_h tensor U_h. Therefore Schur's lemma on the input factor gives
\[
\operatorname{Tr}_{\rm out}|J_D|
 =\frac{\|J_D\|_1}{d}I_A.
 \tag{R23.5}
\]
For any pure normalized input on an arbitrary reference and A, write
|psi>=(M tensor I)|Omega>, with Tr M^dagger M=1. Its output under id tensor D
is H=(M tensor I)J_D(M^dagger tensor I). Since
-|J_D| <= J_D <= |J_D|, one has -Y<=H<=Y with Y>=0 the corresponding
congruence of |J_D|. The elementary trace bound ||H||_1<=Tr Y follows by
testing the positive and negative spectral projectors of H. Equation
(R23.5) then gives
\[
\|H\|_1\le\operatorname{Tr}Y=\|J_D\|_1/d.
 \tag{R23.6}
\]
Mixed density inputs follow by convexity. For completeness, this also
bounds the full diamond norm: an arbitrary operator X can be embedded as
the off-diagonal block of a Hermitian operator of the same trace norm;
Jordan decomposition reduces the Hermitian case to positive inputs.
The reference may grow in this argument, and (R23.6) is independent of it.
The maximally entangled input attains ||J_D||_1/d. Thus
\[
\boxed{\|D\|_\diamond=\|J_D\|_1/d
        \le\|J_D\|_2=\|D\|_{\rm HS,super}.}
 \tag{R23.7}
\]
The last equality is the entry-reshuffling isometry between Choi and
superoperator matrices. The inequality uses rank J_D<=d^2. This special
covariance argument is what prevents an exponential factor d from
appearing in the final bound.

## R23.3. Average over a uniform permutation, not uniform partition labels

Let g be uniform on S_n. Its cycle type has probability |C(g)|/n!;
partition labels are NOT assigned equal probability. From (R23.3),
\[
\|P_{[g]}-T\|_{\rm HS,super}^2
 =\sum_{\Lambda\ne(n)}
   \frac{|\chi_\Lambda(g)|^2}{f^\Lambda}.
 \tag{R23.8}
\]
Character orthogonality gives E_g|chi_Lambda(g)|^2=1. Jensen and (R23.7)
prove the fully effective finite-block theorem
\[
\boxed{\mathbb E_{g\sim\mathrm{Unif}(S_n)}
       \|P_{[g]}-T\|_\diamond
       \le q_n:=\sqrt{Q_n},\qquad
       Q_n:=\sum_{\substack{\Lambda\in\mathscr L_n\\\Lambda\ne(n)}}
                  \frac1{f^\Lambda}.}
 \tag{R23.9}
\]
One may cap the right side by 2. The sum is explicitly computable using
O(n^3) hook-length evaluations, without optimizing over an input or
knowing a capacity. Because the norm is diamond, arbitrary quantum
boundary systems and even an input selected as a function of the class
are covered. Within each class, however, the random permutation must be
independent of that selected input. A state correlated with the precise
unobserved permutation is not licensed by this statement.

## R23.4. An elementary all-n estimate Q_n=O(n^-2)

For n>=48 write k=n-Lambda_1. Nontrivial allowed shapes have k>=2; the
standard shape (n-1,1) is absent. Also k<=3n/4 because there are at most
four rows.

First consider 2<=k<=11, and write Lambda=(n-k,mu), where mu has k boxes
in at most three rows. Hooks below the first row are exactly those of
mu. Let mu'_j be the column lengths of mu. The hook formula therefore
gives the exact identity
\[
f^{(n-k,\mu)}
 =\binom nk f^\mu
 \prod_{j=1}^{\mu_1}
 \frac{n-k-j+1}{n-k-j+1+\mu'_j}.
 \tag{R23.10}
\]
Using log(1+x)<=x in natural logarithms and sum_j mu'_j=k yields
\[
\prod_j\frac{n-k-j+1}{n-k-j+1+\mu'_j}
 \ge\exp\left[-\frac{k}{n-2k+1}\right]\ge e^{-1},
 \tag{R23.11}
\]
since n>=3k. As f^mu>=1, the low-k reciprocal sum is bounded by
\[
e\sum_{k=2}^{11}\frac{p_{\le3}(k)}{\binom nk}.
 \tag{R23.12}
\]
Here p_<=3(k) is the explicit number of partitions of k into at most
three parts; using all these partitions only enlarges the allowed set.

For k>=12 pad Lambda to four rows. The four-row dimension formula is
\[
f^\Lambda=
 n!\frac{\prod_{1\le i<j\le4}(\Lambda_i-\Lambda_j+j-i)}
             {\prod_{i=1}^4(\Lambda_i+4-i)!}.
 \tag{R23.13}
\]
Its Vandermonde numerator is at least one. Comparing the shifted
factorials with the unshifted ones incurs at most six factors n+3. Thus
\[
f^\Lambda\ge\frac{\binom n{\Lambda_1,\Lambda_2,\Lambda_3,\Lambda_4}}
                        {(n+3)^6}
 \ge\frac{\binom nk}{(n+3)^6}
 \ge\frac{\binom n{12}}{(n+3)^6}.
 \tag{R23.14}
\]
For the last inequality use 12<=k<=3n/4<=n-12 and binomial unimodality.
There are at most (n+1)^3 four-row shapes. Hence
\[
\boxed{Q_n\le
 e\sum_{k=2}^{11}\frac{p_{\le3}(k)}{\binom nk}
 +\frac{(n+1)^3(n+3)^6}{\binom n{12}},\qquad n\ge48.}
 \tag{R23.15}
\]
The first term is O(n^-2), the second O(n^-3), proving q_n=O(1/n).
This estimate is deliberately conservative. The exact finite sum Q_n
is normally much sharper. Even its coarse constants can be made entirely
elementary: binom(n,12)>=(n/12)^12, and, for 2<=k<=11 and n>=48,
binom(n,k)>=binom(n,2). Neither the proof nor the exact formula uses a
single numerical noise parameter.

## R23.5. Transfer to the actual heat law and entropic endpoint scores

For any central law mu on S_n let
eta(mu)=TV(mu,Unif(S_n)). Since every channel difference has full diamond
norm at most two, (R23.9) immediately implies
\[
\mathbb E_{g\sim\mu}\frac12\|P_{[g]}-T\|_\diamond
 \le z_n(\mu):=\min\{1,q_n/2+\eta(\mu)\}.
 \tag{R23.16}
\]
For a central law, the endpoint conditioned on its type is exactly uniform
on its conjugacy class. This applies to the actual Poisson transposition
walk, but its full-group total variation must be bounded separately;
the old spectral gap on End(A_n) alone is not such a full-group bound.

Here is a direct endpoint consequence which retains the original
fresh-input functional. Let omega=I_A/d, K=K_(n,p), and
u(x)=(1+x)h2(x/(1+x)). If z=z_n(mu), entropy continuity and Jensen give
\[
\begin{aligned}
 \mathbb E_{g\sim\mu}\sup_\rho
 |t_K(P_{[g]}\rho)-t_K(\omega)|
 &\le7nz+5u(z),\\
 \mathbb E_{g\sim\mu}\sup_{\rho_{CA}}
 |t_{K|C}(P_{[g]}\rho_{CA})
     -t_{K|C}(\rho_C\otimes\omega)|
 &\le14nz+5u(z).
 \end{aligned}
 \tag{R23.17}
\]
The coefficients use log dim A<=n, log dim B=n, log dim E<=2n;
the entropy coefficients in t are 1,2,2. The helper uses conditional
entropy continuity in those small systems, so its bound is independent
of dim C. With uniform mu these bounds are O(1); with eta(mu)<=n^-2
they remain O(1). Whole true Pauli complements are used throughout.

These statements use t_K(P rho). They do NOT replace it by
t_(K composed with P)(rho), which has a different input entropy and an
extra shuffle bath.

## R23.6. Why this is still not the gain-tail converse

For the actual root optimizers tau and sigma=alpha tensor alpha,
the existing signed history identity reads
\[
W_n(t)=[t(\tau)-t(\tau_t)]-[t(\sigma)-t(\sigma_t)].
 \tag{R23.18}
\]
Proving both shuffled endpoints nearly equal only proves
W_n(t)=t(tau)-t(sigma)+small=G_n+small, which was already the purpose
of terminal mixing. It provides no upper bound on the initial difference.
Likewise, revealing a class at small cost cannot be used to discard the
entropy flux accumulated before that endpoint. The new theorem is a
complete quantum-boundary randomization tool and a potential way to
justify terminal closure inside a future argument; the needed signed
bulk estimate still has to be proved.



\clearpage

# Root23 - independent mathematical audit and claim boundaries

Date: 2026-10-22. This records actual checks performed by the root, not
an external peer review. Agreement between agents does not replace the
proofs. The effective actual gain tail and the final tight rate are OPEN.

## 1. Frozen target and operation conventions

Checked the difference between A_n tensor A_n and complete A_(2n),
whole-purifier score t=2S(B)-2S(E)-S(A), and input-shuffle score
t_K(P rho) versus t_(K composed with P)(rho). The operational equality
R=Q=lim a_n/n, the exact f/G series and old fusion estimate are explicitly
inherited dependencies, not newly proved here. No change of the one-way
resource convention is made.

## 2. Matched physical cuts and quantum boundary - PASS

Reconstructed the polar matched isometry W_j from the same original bath
cut. Rechecked all three entropy deficits by pure conditional branches.
In particular the original E entropy is not that of the nonselectively
pinched E. It instead equals S(RB), which proves the third deficit.
The unconditioned price is P_R>=0; with quantum helper the correction is
P_R-P_C, so no sign is imported. For a general efficient tree the actual
composition and residual channel are kept; repeated incompatible endpoint
measurements cannot be declared a single nondisturbing tree.

## 3. Product-source transport and paid local adaptation - PASS

Independently reconstructed the sequential maximal coupling: conditional
on the full two-word past, one marginal of the next coupled pair is the
fixed reference-coordinate law, so the reference word remains iid.
Pinsker in bits gives sqrt(ln2/2) and chain rule gives the total D.
Checked the displacement-entropy entropy coefficient 2 in the ordinary
full-reference score; the conditional helper requires 4. These core
transport identities were already proved in Round18.

For stochastic noise records the invariant is I(P:J), not H(J). The
increasing concave saturation of h2(x)+x log3 at 3/4 prevents a false
branchwise monotonicity step. The order is to average mismatch means,
then apply Jensen. This holds uniformly in the input and thus pays the
optimized ceiling. The exact paid ledger retains average branch regret
PLUS the logical price; neither is silently granted for free.

## 4. Product-price sign and operator curvature - PASS

Read and checked B23.2a and C23.47-68. Copying J coherently yields the
linear-image conditional-entropy formulas. They prove nonnegative
concavity of the unconditioned cut price. Its degree-one perspective
has modular gradient L. Tangency and nonnegativity on every PSD input
in the declared face imply L>=0. The unnormalized trace-log-trace term
is essential for cancellation of derivative identity constants.

Direct relative-entropy expansion checked:

    B_P = D_A + D_J - D_BE'
          + 2(D_BJ-D_B) + 2(D_JE'-D_E') >= 0.

There is no missing classical D(q||r) in this expression. The alternative
score-remainder formula has exactly the same value. For a genuine
efficient tree, differentiating its leaf/root equality once gives the
sum of pulled-back PSD node operators. It does not multiply an unchanged
root budget by the depth. Positivity transfers its expectation under
beta>=q rho with the explicit factor 1/q; it does not bound the price
of beta without another argument.

Checked product-reference gradient additivity and the general three-DPI
nonnegative price discount, without a scalar-effect assumption. In the
Pauli scalar case it reduces to receiver noise unlocking plus bath
correlation loss with the POSITIVE sign. The affine part cancels while
the nonlinear joint curvature remains. An exact local optimizer only
controls its support face. C23.68 is the correct all-input variant with
the actual marginal deficits retained; it is an identity, not an upper
bound on them.

## 5. All-positive-noise quantum flag obstruction - PASS

Independently reconstructed a faithful-Choi newborn-support witness,
then adopted B's simpler, stronger replacement-component witness.
For delta=(4p/3)^4, K4=delta R16+(1-delta)L is the SAME actual channel.
Changing to this valid dilation preserves the original whole bath by
a fixed support isometry. Dephasing its mixture flag is used only to
LOWER-bound the information already in E. It is not receiver access.

For orthogonal logical pure inputs, the environment Holevo information
of their q mixture is at least delta h2(q); Bob's is at most
q log2(16/delta). The explicit compact-uniform q_I then gives Ic<=-q_I.
Tiling floor(n/4) modules plus a pure two-spin singlet when needed is
legal inside the COMPLETE A_n, not a replacement of it by that code.

For the precise error-controlled quantum flag class, the Markov chain
RB<-P->F gives Ic gain<=I(P:F). Degradability gives Ic>=0 directly by
DPI I(R:receiver)>=I(R:complement). Winter continuity on the rank-2^m
reference, not on the bath, gives the stated approximate constant. No
hidden flag or environment dimension enters. Arbitrary cross-P coherent
extensions are not covered. The constants may be extremely small; the
theorem is structural, not a sharp capacity inequality.

## 6. Class randomization with quantum memory - PASS

Derived R23.1-18 from the explicitly inherited rectangular Kronecker
formula. A, C and D independently checked the Choi normalization,
covariant diamond identity, character average and four-row hook bound.
The full-group heat estimate supplied by A was independently checked:
content gives gap>=k/(n-1), deleting the first tableau row gives
level dimension sum<=binom(n,k)^2 k!<=n^(2k)/k!, and continuous Fourier
Parseval gives exp(n^2 exp(-2t/(n-1)))-1. This is the actual rate-one
Poisson walk; parity and identity-step conventions are not borrowed
from a discrete walk.

Checked the use of UNIFORM PERMUTATIONS rather than uniform partition
labels. Arbitrary quantum boundaries are allowed by diamond distance.
A class-dependent input is allowed, but an input correlated with the
specific hidden permutation inside its class is not implicitly
independent. At a sufficiently long actual endpoint the score error is
O(1). Endpoint flattening leaves the initial root difference equal to
G, so it cannot be recycled into a proof that G is small.

## 7. Adversarial examples and certificates

Read D's actual erasure/Bell/Walsh constructions and C's actual terminal
regret and fixed-Bob-log examples. The global binary Walsh cut is
explicitly nonproduct, not a counterexample to local product cuts, and
its root is not claimed to optimize the large complete-singlet score.
Preservation of the code subspace by the full effect, not merely a
compressed-effect equality, is included before taking its square root.
The exact code existence/failure and Walsh ranks use integer/rational
certificates; continuous-state checks remain floating diagnostics.

All all-n claims rely on the analytic arguments. Five rerunnable
verifiers cover physical K4 with the complete bath, quantum boundary,
two-level coherent trees, product cuts, exact symmetric-group dimensions
and full-group heat samples. They do not certify a global a_n/b_n maximum
or any new capacity interval.

## 8. First unproved statement

The all-input criterion is a quantitative upper bound on

    B_(2 leakage)(tau || tau_1 tensor tau_2)
      - I(A1:A2)_tau - sum_i [a_n-t_K(tau_i)]

uniformly for the actual full-singlet inputs, with an explicit dyadic-
summable normalized envelope. Equivalently one needs a truly composable
signed bulk potential inequality which pays this quantity without
charging an unknown future gain or unknown capacity deficit. Neither
the new PSD gradient nor terminal class randomization proves it.



\clearpage

# A23 independent cross-audit

Performed on 2026-10-22. These are mathematical cross-checks within the collaboration, not external peer review. No actual gain-tail or capacity certificate is inferred.

## Root R23.1-18: average class randomization with quantum memory - PASS

Read `root/CLASS_RANDOMIZATION_WITH_QUANTUM_MEMORY.md` in full. The following checks are independent derivations.

1. **Diamond/Choi convention.** For unnormalized Hermitian `J`, irreducible input covariance gives `Tr_out |J|=(||J||_1/d)I`. Pure reference-input states have output `(M tensor I)J(M^dagger tensor I)`, `Tr M^dagger M=1`. Order by the positive congruence of `|J|` bounds its trace norm by `||J||_1/d`; the maximally entangled state attains this. Hermitian block dilation and Jordan decomposition extend the bound to the full diamond norm. Thus no extra factor `d` is missing in R23.7.

2. **HS spectrum and averaging.** The complete singlet conjugation representation is the inherited multiplicity-free rectangular Kronecker square. A class channel acts with scalar `chi_Lambda(g)/f^Lambda` on a rank-`f^Lambda` operator block. Hence its squared superoperator HS norm is `sum |chi|^2/f`. Uniform PERMUTATION averaging, not uniform partition averaging, gives `E|chi|^2=1`. Jensen yields the stated `sqrt(Q_n)` bound, including a supremum over class-selected inputs through the diamond norm.

3. **Reciprocal-degree tail.** For `2<=k<=11`, the first-row hook correction has logarithm at least `-k/(n-2k+1)>=-1`, since `sum mu'_j=k`. For `k>=12`, four-row Frobenius has six shifted-factorial factors bounded by `n+3`, so `f>=multinomial/(n+3)^6`. At `n>=48`, `12<=k<=3n/4<=n-12`, so binomial unimodality gives `binom(n,k)>=binom(n,12)`. The number of shapes is at most `(n+1)^3`. The resulting tail is `O(n^-3)`; the leading small-`k` terms are `O(n^-2)`. Small-`n` sign exceptions are left in the exact finite sum, as required.

4. **Actual law and entropy.** Half the diamond distance lies in `[0,1]`, so transferring its expectation to the actual endpoint law costs exactly at most total variation. Entropy continuity uses the true `A/B/E` dimensions; the no-helper coefficient is `7n`, the helper coefficient `14n`, and both have correction `5u`. The latter does not depend on the dimension of `C`. The fresh-input score and composed-channel score are correctly distinguished.

5. **What is open.** R23.18 correctly observes that endpoint flattening recovers `W=G+small` rather than bounding the initial `G`. A full-group endpoint estimate is separately necessary. A independently supplied and proved A67-72, which root audited: at `t=3(n-1) ln n`, full-group TV is explicitly `O(n^-2)`, so the actual endpoint helper-score cost is `O(1)`.

## C23.1-14 and C23.47-66: modular/Bregman structure - PASS

Read `regret/PROOFS.md` through the indicated formulas; independently expand the entropies.

For a fixed faithful reference `beta`, the modular remainder is exactly

\[
t_F(\rho)-\operatorname{Tr}\rho Z_{F,\beta}
=D_A+2D_E-2D_B\in[-D_A,3D_A].
\]

Here `Tr beta Z=t(beta)`. With quantum boundary `C`, the remainder becomes `D_CA+2D_CE-2D_CB-D_C`. Both `D_CE-D_C` and `D_CB-D_C` lie in `[0,D_CA-D_C]`, so the same `[-1,3]` constants apply to the conditional surplus. No assertion of automatic complementary channels on `CA` is needed.

For one actually shared instrument, the relative entropy of its flagged output is `D(q||r)+sum q D(eta_j||beta_j)<=D(root||beta)`. Inserting the preceding remainder into each branch yields C23.12-14 with the exact affine witness retained. It would be false to omit that witness just because the root is optimal for a different channel.

For the actual full-purifier cut price, the isometry copying its outcome gives

\[
\mathcal P=I(R:J)+2I(R:J\mid B)
=S(J)+S(J\mid BE')+2S(J\mid B)+2S(J\mid E').
\]

Every state in these four terms is a fixed linear image of the same input, proving concavity. Its homogeneous extension is concave and nonnegative. The support-face gradient therefore majorizes it and is a positive operator. The derivative constants cancel exactly in the perspective of `t`, so

\[
\mathcal L_{\mathcal I,\beta}
=\sum_j L_j^\dagger Z_{F_j,\beta_j}L_j-Z_{F,\beta}
\]

is the correct gradient, without an omitted identity term. The corresponding Bregman remainder is

\[
\mathcal B_{\mathcal P}
=D_A+D_J-D_{BE'}
+2(D_{BJ}-D_B)+2(D_{JE'}-D_{E'})\ge0.
\]

Each sign follows from actual DPI: `A -> BE'` is CPTP, and each of the last two differences is a partial-trace deficit. Expanding the matched score identity also gives `B_P=d_parent-sum q d_branch`, so the stated `4D_root-D(q||r)` upper bound follows. One genuine composed efficient tree has one leaf instrument; differentiating its degree-one identities produces a depth-free sum of positive pulled-back gradients. Root dominance `beta>=q rho` then legitimately bounds the total expectation by `P_tree(beta)/q`. The numerator still needs an independent quantitative bound.

Full Pauli disclosure has `P=2 I(R:E)` and branch score `S(rho)`, so its Bregman remainder is `2D_A+2D_E-2D_B`. On the product support of an exact local optimizer, support-face stationarity gives `Z_(K tensor K,sigma)=2a_n I` there. Consequently C23.66,

\[
t_{K\otimes K}(\tau)-2a_n
=\mathcal B_{2\ell}(\tau\Vert\sigma)-D(\tau\Vert\sigma),
\]

has the correct sign and domain. Extending this face statement to arbitrary joint inputs or bounding its positive curvature remains an unproved extra step, explicitly retained in C's text.

## B23.2a: product-cut price and signed Bregman tensorization - PASS

Read the current general efficient-product-cut extension in `compensation/PROOFS.md`. Let `L_i=B_iE_i'` be the complement of the actual outcome-only channel. Expanding the price difference gives exactly

\[
\begin{aligned}
\mathcal P_1+\mathcal P_2-\mathcal P_{12}
={}&I(A_1:A_2)+I(J_1:J_2)-I(L_1:L_2)\\
&+2[I(B_1J_1:B_2J_2)-I(B_1:B_2)]\\
&+2[I(J_1E_1':J_2E_2')-I(E_1':E_2')].
\end{aligned}
\]

The first line is nonnegative by local CPTP processing, the next two by local partial trace. At a product faithful reference the homogeneous logarithmic gradients split. Therefore the signed Bregman remainder equals this same nonnegative price difference. This is a positive source of joint advantage, not a negative gain payment. The proof does not apply to a nonfactorizing global coherent cut or give a sign to the helper difference `P_R-P_C`.

## Shared low-information theorem and finite diagnostics

C23.28-39 agrees exactly with A31-39, including saturation of `phi`, the mutual-information budget `I(P:J)` rather than raw transcript entropy, whole-transcript charging without a depth factor, and retention of external local marginal regrets. A's verifier independently tests matched quantum-boundary identities, generic helper factor four, scalar Pauli flags, actual noncommuting polar updates, subnormalized cut stability, full-bath permutation covariance, and actual full-`S_4` Poisson mixing. It passes. These are floating diagnostics and finite-mesh maxima, not all-input optimizer certificates.

B23.5-7's new degradability obstruction is NOT audited by A in this file; root and D own that separate check. The claimed audit scope is deliberately narrower than all team results.


\clearpage

# B23 independent cross-audit

Checked against the current A23/C23 files on 2026-10-22. An agent cross-check is an internal proof check, not outside peer review. No effective actual `T_G` bound is claimed.

## C23.1-2: modular score transport - PASS

Expanding `S(rho)-S(beta)=-D(rho||beta)-Tr(rho-beta)log beta` with coefficients `2,-2,-1` gives exactly `D_A+2D_E-2D_B`, so the interval `[-D_A,3D_A]` has the correct signs. For an untouched quantum boundary, subtracting `D_C` from each divergence gives the same constants with `D_CA-D_C`. Keeping `C` in both output maps is essential. The affine modular term cannot be removed without stationarity on the declared support face.

## C23.3: common-instrument transport - PASS with the stated composition scope

For the single ROOT-to-leaf input instrument, relative-entropy data processing gives `sum_h q_h D(eta_h||beta_h)<=D(rho||beta)-D(q||r)`. Hence the nonlinear remainders can be paid once. Applying this bound separately to every prefix would repeat a remaining budget rather than telescope DPI decrements. The unbounded affine operator and branch-ceiling inflation remain unpaid; small root divergence is not a gain converse. The same caution applies if endpoint conditionings do not form a genuinely composed experiment.

## C23.9: concavity and the positive price gradient - PASS

For the complete copied-cut isometry `U:A->BJE'`, purity gives

\[
I(R:J|B)=S(J|B)+S(J|E'),\qquad
 I(R:J)=S(J)+S(J|BE').
\]

All right-side output states depend linearly on the input, so conditional-entropy concavity proves input concavity of `P`. The expression is nonnegative. Its degree-one perspective has gradient `L_beta` that majorizes it, and Euler's identity yields `Tr(beta L_beta)=P(beta)`. Since `Tr(X L_beta)>=P_hat(X)>=0` for every positive input in the declared face, `L_beta>=0`. For general efficient nonprojective filters, one must keep an additional outcome copy in `E'` to make `JRB` genuinely classical; B13a makes this explicit. Orthogonal projectors already encode the copy in orthogonal residual bath sectors, as in C23.47.

The exact Bregman remainder in C23.55 has been independently re-expanded:

\[
B_P=D_A+D_J-D_{BE'}+2(D_{BJ}-D_B)+2(D_{JE'}-D_{E'}).
\]

Every displayed difference has the claimed DPI sign. Comparing with the score remainders gives `B_P=d_root-sum q d_branch`, and the safe upper bound `4D_A-D(q||r)` follows from their already checked intervals. There is no output-dimension factor.

## C23.58-61: one actual tree ledger - PASS

For a genuine efficient matched tree, telescoping the weighted node score identities gives `P_tree(rho)=sum_h q_h P_h(eta_h)`. Taking the derivative of the degree-one perspectives at the ROOT gives exactly `L_tree,beta=sum_h K_h^dagger L_h,beta_h K_h>=0`, without a depth factor. If `beta>=q rho`, operator positivity gives `Tr(rho L_tree,beta)<=P_tree(beta)/q`. This is a real payment ONLY if the numerator and domination constant are independently controlled. An unknown joint regret or unknown leakage modulus cannot be called known by this identity.

The leakage relation is also correct:

\[
P(\rho)=2I(R:E)-I(R:J)-2\sum_jq_jI(R_j:E_j)\le2I(R:E).
\]

The input entropy decrease is precisely `I(R:J)`, and each conditional environment is the matched true bath. Full Pauli disclosure attains equality. This supplies a physical majorant but does not give an effective leakage speed at near-optimal roots.

## C23.62-68 and B23.2a: signed tensorization - PASS

At a product reference all modular logarithms split, so the affine gradient cancels against the marginals for arbitrary joint variations. The signed Bregman difference equals `P1(tau1)+P2(tau2)-P12(tau)`. B independently derived its three-term nonnegative decomposition for ALL product matched cuts, and C independently checked it; the formula is now unified as B13c / C23.64. Scalar Pauli flags reduce it to `2(U_B+C_E)`.

For full Pauli disclosure `P=2ell`, and its exact Bregman remainder is `2D_A+2D_E-2D_B`. At a product exact optimizer, stationarity on its support face gives `t(tau)-2a=B_(2ell)(tau||alpha tensor alpha)-D(tau||alpha tensor alpha)`. The proposed curvature estimate is still OPEN and only covers that face. The support-safe comparator `tau1 tensor tau2` correctly restores the local deficits and covers all joint inputs; its resulting identity is equivalent to the known interaction-minus-deficits formula, not an additional upper bound.

## A23.3-4 / B23.3: low-information Pauli flags - PASS

The sequential coupling preserves the unconditional product Pauli marginal. Bits-to-natural-log Pinsker yields the factor `ln(2)/2`. The saturated four-letter entropy `phi` is necessary above `3/4`. The displacement-controlled-unitary identity holds with the ENTIRE reference retained, and gives score cost `2H(displacement)`; the quantum helper needs `4H(displacement)`. Averaging BEFORE maximizing controls branch ceiling inflation, and the matched identity makes local regret plus logical price nonnegative and jointly paid. The two-block physical dimension and flag information both double, yielding cost `2 epsilon`; thus `|G-bar G|<=2epsilon`, with no missing factor two or repeated tree-depth payment.

## Independent checks received for B's main obstruction

Root independently derived a negative-coherent-information four-spin witness via newborn bath support. B's simpler replacement-mixture bath proof was then independently checked by D: the actual complementary channel can be represented with a coherent mixture flag and then locally dephased for a lower bound; this does not give a free flag to Bob. D also checked the Markov-chain direction in the quantum-flag CMI upper bound and the Winter continuity estimate on the rank-`2^m` tiled reference. D reports PASS for B28-B48. Its proof notes are in `../audit/PROOFS.md`, D23.8. The theorem's classical-error-controlled extension scope is essential.

The finite B verifier additionally checks scalar and nonscalar actual product bath cuts, the three-term signed price formula, nonorthogonal pure/mixed quantum flags, and the physical replacement component. Maximum algebraic residual in its four noise cases is `3.81e-14`; this is diagnostic evidence only.


# C23 cross-audit and scope register

This records independent internal proof checks, not external peer review.
All actual gain-tail and tight-rate conclusions remain open.

## C's results checked by other agents

| Result | Independent check | Scope |
|--|--|--|
| C23.1-9 modular identity and full-memory surplus | D | Correct signs, constants, support restrictions |
| C23.28-35 classical-flag transport and regret-plus-price | A and D | Same constant as A; stochastic flag ancilla and I(error:record) budget valid |
| C23.40-45 minimax certificate and fixed-Bob-log failure | D | Compact rho side suffices for Sion; z may be open/noncompact; no forbidden exchange of outer quantifiers |
| C23.47-67 concavity, PSD modular gradient, positive Bregman remainder, tree pullback and optimizer-face curvature | Root and D; B checked the operator/Bregman core | All same-experiment whole baths retained; no effective tail inferred |
| C23.62-64 arbitrary product-cut price subadditivity | B derived the extension; C checked independently | Positive decoder discount; helper difference and nonproduct global cuts have no inferred sign |

The verifier checks actual K4 with the entire 32-dimensional minimal
complement at five p values, coherent bath cuts, a genuine two-level
efficient refinement, retained quantum memory, PSD gradients and the
root domination ledger. It reports floating identity diagnostics, not
an optimizer or gain certificate. The analytic claims above do not use
p=1/5 as a proof criterion.

## B's all-noise information-cost obstruction

C read and checked B23.5-6, including the interval-uniform witness,
the whole quantum flag convention and the approximate constants.
For every compact `I=[p_-,p_+]` inside `(0,1/4)`, B explicitly chooses
\[
\delta_I=(4p_-/3)^4,\qquad
 C_I=\log_2(16/\delta_I),\qquad
 q_I=2^{-(C_I+1)/\delta_I}>0.
\]
The actual K4 has a replacement-channel component of weight delta_I.
Its faithful Bob output bounds the binary Holevo gain by q C_I, while
the true bath contains at least delta_I h2(q) of the binary input label.
Thus an actual legal mixed K4 input has coherent information <=-q_I.
Tiling that spin-zero state inside the complete A_n gives
`I_c<=-floor(n/4)q_I`; no equality of the tiled subspace with A_n is used.

For an arbitrary error-controlled quantum flag F, the exact Markov chain
`F <- error -> RB` gives
\[
I_c(\widehat K,\rho)-I_c(K,\rho)
 =I(R:F|B)\le I(\mathrm{error}:F).
\]
A degradable whole extension has nonnegative coherent information for
every input, so it must have error-flag information at least
`floor(n/4)q_I`. Winter's conditional-entropy continuity estimate gives
the approximate version with subtraction
`epsilon floor(n/4)+g(epsilon)/2`; the reference dimension is the witness
rank, not the bath dimension. C checked these constants directly.

This is an all-noise, all-block obstruction to cheaply forcing
degradable/Hadamard structure in that specific error-controlled extension
class. It does not cover arbitrary coherent extensions, or imply
additivity of the score even when a degradable extension exists. It is
not evidence of an extensive original G_n.

## A/root actual class reduction

C read A23.6-11 and checked the mechanism, clock, quantifier order and
the root covariance/Choi argument as reproduced there.

The fresh-input functional `t_K(P_mu rho)` is distinct from the score
of a composed channel whose bath retains a shuffle record. A's coupling
works on all three actual entropy arguments and keeps arbitrary quantum
memory. It reduces the actual rate-one Poisson transposition shuffle to
uniform conjugacy-class shuffles at an explicit sublinear cost. This is
not an application of the Pauli-error flag theorem to a different task.

For uniform g, root's irreducible covariance implies
`||P_class(g)-T||_diamond=||J||_1/d`. Choi reshuffling preserves the
Hilbert-Schmidt norm, and character orthogonality gives
\[
\mathbb E_g\|P_{\mathrm{class}(g)}-T\|_\diamond
 \le\sqrt{\sum_{\Lambda\ne(n)}1/f^\Lambda}.
\]
C checked the finite four-row hook envelope: low first-row defect uses
`f^(n-k,mu)>=exp[-k/(n-2k+1)] binom(n,k)`; the remaining shapes use
the four-row factorial denominator bounded by `(n+3)^6`. There are at
most `(n+1)^3` shapes. This proves the displayed `O(n^-2)` reciprocal
degree sum with the stated `n>=48` qualification. The exact finite sum
retains low-n sign exceptions.

A's full-group endpoint mixing uses the actual rate-one distinct-pair
continuous clock, including negative character ratios and parity. At
`t=3(n-1) ln n`, the resulting averaged class-to-flat score comparison
has an explicit O(1) cost, also with arbitrary quantum helper. Its
normalized O(1/n) error is dyadically summable.

Endpoint flattening makes both endpoint scores close to the same flat
score; the signed LOSS difference therefore approaches the unknown ROOT
gain. It does not bound that root gain. This endpoint theorem and C's
PSD price ledger meet at a precise remaining need: an actual quantitative
signed increment/curvature inequality with all local deficits retained.

## First remaining mathematical burden

On a covered external optimizer product face, C23.66 shows exactly
`joint gain=B_(2 true leakage)-D_input`. C23.67 needs a sublinear bound
on the excess Bregman curvature, not merely a positive tangent operator.
Outside that face, C23.68 keeps the two original local deficits.
Neither the class-to-flat endpoint approximation nor a cheap classical
flag establishes this curvature/compatibility constraint.


# D23 cross-audit of the final positive interfaces

Disposition: **PASS under the explicitly declared domains and resource
conventions. Actual effective G-tail: OPEN.** This audit independently
reconstructs the signs, reference dimensions and support restrictions.
It is not a new priority claim for A/B/C/root's results.

## C23.47-67: concave cut price, positive gradient and exact curvature ledger

Let U:A->BJE' be the same coherent outcome-copy isometry used in C23.47.
The full JE' jointly retains the original environment; E' alone is its
pinching. If R purifies the input, purity gives
\[
I(R:J|B)=S(BJ)-S(B)+S(JE')-S(E'),
\]
\[
I(R:J)=S(A)+S(J)-S(BE').
\]
Both can equivalently be written as sums of conditional entropies of
linear images of the input, proving concavity of their nonnegative
combination P. This does not assert concavity or nonnegativity of the
quantum-helper difference P_R-P_C.

For a normalized faithful beta on the declared input face, the derivative
of the homogeneous score is Z_(F,beta), with the trace-log-trace correction
canceling the entropy derivative's scalar term. Therefore
\[
L=\sum_jL_j^\dagger Z_{F_j,\beta_j}L_j-Z_{F,\beta}
\]
is exactly the homogeneous cut-price gradient. Concavity and homogeneity
give `P(X)<=Tr XL` and `Tr beta L=P(beta)`. Since P(X)>=0 for every
positive X in the declared face, this is an operator proof of L>=0.
The claim is not a bound on its norm from one small expectation.

The positive nonlinear remainder is independently checked by expanding
the seven entropies above. With divergences under the same U,
\[
\begin{aligned}
 B_P(\rho\|\beta)
 &=D_A+D_J-D_{BE'}\\
 &\quad+2(D_{BJ}-D_B)+2(D_{JE'}-D_{E'}).
 \end{aligned}
\]
Each sign is correct: `D_A=D_BJE'` by the original isometry, so the first
pair is a partial-trace DPI deficit; the other two pairs are also DPI
deficits. No record has been treated as free. Inserting the homogeneous
score expansion on root and branches gives exactly
\[
B_P=\mathfrak d_{F,\beta}
           -\sum_jq_j\mathfrak d_{F_j,\beta_j}.
\]
There is no additional missing classical `D(q||r)` in this equality.
That divergence enters only when bounding the conditional input
remainders by instrument DPI. This proves C23.55-57 with the stated
constant `4D_A-D(q||r)`.

For an actually composed efficient matched tree, the weighted price
identities telescope once. Differentiating their homogeneous
perspectives yields
\[
L_{\rm tree,\beta}=\sum_{h\ {\rm internal}}
             K_h^\dagger L_{h,\beta_h}K_h\ge0.
\]
This is not an assumption about repeated incompatible endpoint
experiments. The root expectation is P_tree(beta). If beta>=q rho,
then positivity indeed gives `Tr rho L_tree<=P_tree(beta)/q`. A small
numerator or a nonnegligible q still needs an independent estimate.
Thus C23.58-60 are a genuine depth-free ledger, rather than an automatic
sublinear bound.

For product cuts and a product reference, all branch and root logarithms
split. Completeness of the other block's instrument gives
`L_joint=L_1 tensor I+I tensor L_2`. The affine terms therefore cancel
exactly in the joint-minus-local Bregman difference. The resulting
quantity is `P_1+P_2-P_joint`. Expanding it gives the three terms in
C23.64: input/record information minus retained Q information, receiver
record savings, and bath record savings. Their signs are all DPI signs.
They identify a positive joint advantage, not an automatically paid
converse defect.

For full Pauli disclosure, each leaf is an input isometry and the cut
price is exactly 2ell. Hence
\[
L=-\log\beta-Z_{F,\beta},\qquad
 B_{2\ell}=D_A+\mathfrak d_{F,\beta}
          =2D_A+2D_E-2D_B.
\]
On the explicitly declared face `supp(alpha) tensor supp(alpha)`, support
stationarity of the exact local optimizer gives `Z_(F,alpha tensor alpha)
=2a_n I`. Consequently
\[
t_F(\tau)-2a_n=B_{2\ell}(\tau\|\alpha\otimes\alpha)
                      -D(\tau\|\alpha\otimes\alpha).
\]
C23.66-67 therefore have the right coefficient and sign. They expose an
approximate tensorization problem for an actual positive curvature
quantity. If alpha is not faithful on the whole input, the stated face
restriction is essential and does not cover all joint inputs. The
OPEN label and faithful-repair warning must remain.

## B23.5-6: exact and approximate quantum-flag obstruction

The detailed independent derivation is D23.8 in `PROOFS.md`. The receiver
extension must have the stated form
`sum_P w_P Ad_(PV_n)(rho) tensor sigma_P`: fixed possibly mixed quantum
flags conditioned on a classical error. For each purified input the
preparation has `RB <- P -> F`, so
\[
I_c(\widehat K,\rho)-I_c(K,\rho)
 =I(R:F|B)\le I(P:F).
\]
The rare mixture has negative original coherent information because
Bob's faithful output makes its rare-branch Holevo information O(q),
whereas the actual replacement branch lets the bath read the orthogonal
logical alternative and supplies `delta h2(q)`. Tiling legal A4 modules
is a valid complete-singlet input; a remaining pure pair contributes
zero. Exact degradability makes coherent information nonnegative.
Approximate degradability is controlled by Winter on the rank-2^m
reference and gives the stated `m epsilon+g(epsilon)/2` cost. No large
bath dimension is hidden. These checks pass throughout every fixed
compact interval of positive noise, with an explicit small constant.
This is not a theorem for arbitrary coherent extensions across different
Pauli labels, or a direct effective G-tail bound.

## Root/A: average conjugacy-class randomization with a quantum boundary

The Choi matrix of a class-shuffle difference commutes with the covariant
input-output representation. Irreducibility of the actual input makes
the partial trace of its absolute value scalar. This proves
`||Phi||diamond=||J_Phi||_1/d`, including arbitrary reference dimensions.
For the upper bound use `-|J|<=J<=|J|` on a general purified input; testing
the positive and negative spectral projectors bounds its trace norm by
the trace of the corresponding absolute-value majorant. The normalized
maximally entangled input attains equality.

Hilbert-Schmidt Choi reshuffling and character orthogonality then prove
\[
\mathbb E_g\|P_{\mathrm{class}(g)}-T\|_\diamond
 \le\sqrt{\sum_{\Lambda\ne(n)}1/f^\Lambda}.
\]
The input tensor-square decomposition used here is multiplicity free;
it is an inherited actual representation fact, not merely covariance.
The finite four-row hook-formula envelope is checked as follows. For
`2<=k<=11`, the first-row hook ratio is at least
`exp[-k/(n-2k+1)]>=e^-1` when n>=48. For k>=12, the four-row Frobenius
formula loses at most `(n+3)^6`, while `12<=k,n-k` gives
`binom(n,k)>=binom(n,12)`. At most `(n+1)^3` shapes occur. This proves
the declared `Q_n=O(n^-2)` effective bound, with finite small-n exceptions
retained in the exact sum.

Conditional-entropy continuity on the actual input, receiver and whole
Pauli environment consequently survives an arbitrary quantum boundary.
At the declared long mixing endpoint the total score error is O(1),
so its normalized dyadic error is summable. This positive result passes
independent audit. It still does not control the root signed gain:
flattening both endpoints can make the residual integrated gain equal
to that same unknown root difference. A new signed curvature or
optimizer-sensitive potential estimate is still required.


# Primary-source index and transfer limits

Read during Round23 on 2026-10-22. The list records mechanisms actually
checked, not an exhaustive literature review or a priority claim. All
Round23 mathematical results have their own proofs in the included
chapters. Original papers are linked, not redistributed in the archive.

## Potentials and resource accounting

1. Mark M. Wilde, *Entanglement-of-formation potentials for feedback-assisted
classical communication and randomness distillation*,
[arXiv:2610.04831v1](https://arxiv.org/html/2610.04831v1).
Root read Sections3-4, Lemma4.1, Theorem4.2 and Section8.5; C checked
additional appendices. The applicable design principle is to compare
information and retained-entanglement increments in the SAME optimization.
A virtual decomposition record is paid rather than made a free resource.
The tasks concern classical feedback and net randomness, so no operational
rate is imported into our quantum-capacity score. The present tree price
is derived separately, not identified with formation entanglement.

2. Andreas Winter and Dong Yang, *Potential capacities of quantum channels*,
[arXiv:1505.00907v5](https://arxiv.org/pdf/1505.00907v5).
Root read Theorem17, the Hadamard-lifting proof and discussion; C also
checked Theorem10 and Proposition14. A Kraus-flag lift is a genuinely
different channel with extra receiver information. The strongly additive
Hadamard case does not give a cost-free reduction of a general channel.
The potential task need not be easier to compute merely because it has
been given that name. This motivated the explicit flag-information bill.

## Real flags, dilation and continuity

3. Howard Barnum, M. A. Nielsen and Benjamin Schumacher,
*Information transmission through a noisy quantum channel*,
[quant-ph/9702049](https://arxiv.org/abs/quant-ph/9702049), SectionXI.
A, B and D read the original environment-observer construction and its
Pauli example. Sending an observed bath record to a decoder is a resource
change. Round23's analysis flags are removed with the exact logical price;
the observed-channel capacity is never substituted for the original one.

4. Farzad Kianvash, Marco Fanizza and Vittorio Giovannetti,
*Bounding the quantum capacity with flagged extensions*, Quantum6,647(2022),
[arXiv:2008.02461v2](https://arxiv.org/html/2008.02461v2).
A, B and D checked Proposition3.1, its overlap hypotheses and dilation,
and the nonorthogonal quantum flags. The whole extension, not each
unqualified residual branch, must meet its stated structural conditions.
Our lower bound on I(P:F) applies to the precise error-controlled flag
class stated in B23, including arbitrary states conditional on P. It does
not claim to classify all coherent cross-error extensions.

5. Andreas Winter, *Tight uniform continuity bounds for quantum entropies:
conditional entropy, relative entropy distance and energy constraints*,
[arXiv:1507.07775v6](https://arxiv.org/pdf/1507.07775v6), Lemma2.
B and D read the original proof. For half trace distance epsilon the
general conditional-entropy bound uses the dimension of its unconditioned
system. Our approximate-degradability proof chooses the small reference R,
not the potentially large bath or flag. No infinite-dimensional or
energy-constrained statement is needed.

6. Igor Devetak and Peter W. Shor, *The capacity of a quantum channel for
simultaneous transmission of classical and quantum information*,
[quant-ph/0311131v3](https://arxiv.org/abs/quant-ph/0311131), AppendixB.
B read the degradability definition and coherent-information argument.
Only the direct DPI consequence Ic>=0 is used in the new obstruction and
is re-proved there. Coherent-information additivity is not additivity of
our different score 2Ic-S.

7. Maxim Raginsky, *Radon-Nikodym derivatives of quantum operations*,
[math-ph/0303056](https://arxiv.org/abs/math-ph/0303056), TheoremIII.1 and
CorollaryIII.2. A checked the original finite-dimensional environment
representation of CP maps dominated by a common channel. A23 reproves
the needed Choi version. This fixes a residual-channel class; it is not
an entropy or regret estimate.

## Transport, conditional information and optimization

8. Katalin Marton, *Logarithmic Sobolev inequalities in discrete product
spaces: a proof by a transportation cost distance*,
[arXiv:1507.02803v1](https://arxiv.org/abs/1507.02803), Introduction and
product-space hypotheses. A and D read the original text. The new iid
word bound is proved directly by maximal coupling, Pinsker and the KL
chain rule. The dependent-reference hypotheses in the paper do not
supply a quantum conditional tensorization theorem. The original 1996
article was identified but did not load; we do not claim to have read it.

9. Kun Fang, Omar Fawzi, Renato Renner and David Sutter,
*A chain rule for the quantum relative entropy*,
[arXiv:1909.05826v1](https://arxiv.org/pdf/1909.05826v1).
Root read the chain theorem and its regularization/nonadditivity remarks.
A general channel-relative-entropy term cannot be silently replaced by
a single-letter Umegaki divergence. The state-instrument DPI budget in
our proof is derived for the same actual instrument instead.

10. Giulio Gasbarri and Matt Hoogsteder-Riera,
*Single-letter Chain Rule for Quantum Relative Entropy*,
[arXiv:2510.16918v2](https://arxiv.org/pdf/2510.16918v2), Theorem1,
Corollary6 and their hypotheses. Root read the original May2026 version.
Its measurement-induced ensemble partitions depend on the input/reference
state, unlike a common physical Lüders instrument. The eigenstate
corollary also has a recovery-trace condition. Neither may be used to
discard our unpaid affine witness or to claim a common posterior for free.

11. Kerry He, James Saunderson and Hamza Fawzi,
*A Bregman Proximal Perspective on Classical and Quantum Blahut-Arimoto
Algorithms*, [arXiv:2306.04492v3](https://arxiv.org/pdf/2306.04492v3).
C read Definitions3.8-9, Proposition3.10, Theorem4.7 and Section6.1.
Those convergence results need stated convexity and relative-curvature
conditions. Our nonconcave t has a signed remainder. Numerical stationarity
or exponentiated-gradient iteration is not a certified global converse.
The new positive Bregman quantity belongs to the cut PRICE, not to t.

12. Chengkai Zhu, Hongyu Mao, Kun Fang and Xin Wang,
*Geometric optimization for quantum communication*,
[arXiv:2509.15106v2](https://arxiv.org/pdf/2509.15106v2), Section4.5,
Theorem2 and Remark4. Root checked the exact channel-divergence pair
and the unstabilized amortization convention. The result is not an
unrestricted quantum-memory increment identity for our score and does
not establish additivity of its joint optimization. No current-best-bound
claim from its numerical applications is needed here.

## Exact representation input, and what is newly derived from it

13. Laurent Manivel, *A note on certain Kronecker coefficients*,
[arXiv:0809.3710](https://arxiv.org/abs/0809.3710), Theorem1; and
Christine Bessenrodt and Christopher Bowman, *Multiplicity-free Kronecker
products of characters of the symmetric groups*,
[arXiv:1609.03596v1](https://arxiv.org/abs/1609.03596), Proposition3.3(ii).
The exact two-row rectangular-square formula is an inherited Round17
primary-source theorem; root/D previously read the original formula and
checked its application. This round reuses it explicitly. The new
consequence is the averaged class diamond bound with an elementary
effective reciprocal-degree estimate. Neither that consequence nor
centrality is advertised as a quantum-capacity formula.

14. Marek Mozrzymas, Micha\latinchar{ł} Studziński and Nilanjana Datta,
*Structure of irreducibly covariant quantum channels for finite groups*,
[arXiv:1610.05657v2](https://arxiv.org/abs/1610.05657).
Root inspected the primary metadata/abstract as a related source, not its
full proof. No theorem is imported from it. The norm identity needed in
R23 has a self-contained Choi/order proof, and the actual heat bound has
a self-contained Fourier/tableau proof; no unverified cutoff constant is
borrowed.

## Earlier tree inspiration, with a strict limit

The Deng-Hani-Ma Boltzmann-history and Deng-Hani wave-turbulence papers
were read and indexed in Round22. This round retains the useful discipline:
group histories before taking absolute values, keep compatible filtrations,
and pay singular branches with their real weights. No kinetic recollision
estimate is asserted for our quantum process. In particular neither a
classical history count nor a terminal mixing result proves the missing
signed quantum curvature bound.

