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
|---:|---:|---:|---:|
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

- Wilde 的形成纠缠势函数和 Winter–Yang 的 potential capacity 提醒我们保留**同一优化中的信息与资源支付**。其任务和本题的量子容量不同，现成定理不能直接替代本题 converse。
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

