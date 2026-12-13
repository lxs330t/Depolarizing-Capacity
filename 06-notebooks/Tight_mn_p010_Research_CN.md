# 单向 noisy-EPR 蒸馏率与一般编码的核心尾界

**2026 年 12 月 12 日 · 研究接续稿**

> 这是单文件汇编。全文依次为主要结论、文献更新、主证明、原尾与六篇附录。配套 ZIP 保留逐篇路径、验证脚本、计算输出及旧稿选录。式号按各篇独立编号。

本轮从原包 cmi_next.md 式 (4a) 出发。参数 $p$ 是三个非恒等 Pauli 的总概率，每种占 $p/3$。主试点 $p=.10$ 等价于以 $2/15$ 的概率完全替换为 $I/2$。允许任意相关输入与非稳定子编码。产率以每输入 Bell 对的 ebit 计。以下新结论为本轮推导，尚未经同行评议。计算只认证文中标出的数值步骤。

## 主要结果

记 $Q=\mathsf R_\to$ 为相应退极化信道的无辅助量子容量，也是题设的单向渐近蒸馏率，$R_h=1-h_2(p)-p\log_2 3$。在试点得到
$$
 \boxed{0.372508156338603160<Q(0.10)<0.374559468631865.}
$$
下端沿用 hashing。上端来自完全相干信息的直接估计，覆盖任意块长及任意有限维量子旁信息。下表前一轮使用原包 sector_pilot 的最终数字。

|量|前一轮上界|本轮上界|
|---|---:|---:|
| $Q(.10)$ |0.410917907119177|0.374559468631865|
| $Q(.10)-R_h(.10)$ |0.038409750780573840|0.002051312293262|
| $T_G(2^{48})+T_\lambda(2^{48})$ |0.038409818632950|0.002051380145638|

超过 hashing 的允许宽度缩小约 **94.66%**。沿用单块可行下端 $a_n/n>0.372508088486227$ 及 $T_\lambda(n)<2.66\cdot10^{-11}$（此处 $n=2^{48}$）。新上端来自独立的未舍入计算。总尾的上界也约束 $T_G$，不能从中再减去 $T_\lambda$ 的上界。

**固定噪声的核心尾仍未闭合。** 本轮的常数上界没有给出一般近容量序列上显式的 $r(k)\to0$，也未证明 $Q(.10)=R_h(.10)$ 或存在超 hashing 的无辅助码。原域有限块 $K_4,K_4^{\otimes2}$ 的相干信息结论和秩二平坦根结果仍沿用前一轮，未把它们外推到任意 $k$。

在整个 $0<p\le.10$，
$$
 0\le Q-R_h\le
 \min\!\left\{.002051312293262,\,
 .01000344(10p)^3
 \left[\frac{1-\ln(4p/3)}{1-\ln(2/15)}\right]^2\right\}.
$$
对 $0<p\le.04$ 进一步得到主证明（main/proof_CN.md）式 (11) 的显式指数界，
$$
 \limsup_{p\downarrow0} p\ln(Q-R_h)\le-3/4,\qquad \ln 0=-\infty.
$$
这给出低噪声下超出 hashing 的部分小于任意固定幂的量级。$p=0$ 时 $Q=R_h=1$，原域上 $a_n=\log_2\dim A_n$，$G_n=0$。上述低噪声极限未涉及私有容量。

## 这次怎样处理 (4a)

对同一个 $M=kt$ 位输入，在同一物理顺序上取 $Z_i=B_{<i}E_{>i}$。把第 $i$ 位的 Bob 和真实互补输出各自对全混合基准的相对熵记为 $D_{B,i},D_{E,i}$（nat）。用 $c_k$ 表示所选完整单块域的最大相干信息（bit），则 (4a) 按真实 $K$ 计的分子正好等于
$$
 I_c(\rho)-t c_k
 = \frac1{\ln2}\sum_{i=1}^M (D_{E,i}-D_{B,i}) -t(c_k-kR_h).
$$
物理域和原 singlet 域各用自己的 $c_k$。验收有限偏置上包络时另加每位 $4/(k^2\ln2)$。完整输入的自由度保留在同一批 $Z_i$ 及其相对本征基中，未对条件支单独选码。

- **环境端。** Pauli 表示在 Bell 基中是一个带二维重数的矩阵表示。环境行列式相对乘积基准的比值只需再计算恒等 Pauli 标签上的压缩。把压缩差按本征基重叠展开后，问题变成谱比 $y$ 的一维估计，且 $\mathbb E y=1,\ \mathbb E(y-1)^2\le3$。不要求两组本征向量相同。
- **Bob 端。** 先证明相对熵的径向下界，再借助同一谱比建立两分支纯化。用第一条标量不等式限制失败概率，第二条支付纯化产生的熵。试点只需 3,832 个有限有理区间与一个解析无穷区间。
- **剩余正贡献。** 当 $y\le31$ 时基础上界非正，$y>K_0=\max(32,k)$ 的正贡献至多每位 $3\mathcal L\ln K_0/(K_0\ln2)$，其中 $\mathcal L=(4p/3)[1-\ln(4p/3)]$。核心尾式 (T5)（02_TAIL_CN.md） 指明要用同一输入的负项和外部原单块竞争控制 $31<y\le K_0$ 内的正贡献。31 仅是本次上界的安全分界值。原模型两位算例展示了极小概率可承载很大的二阶矩。
- **逐项舍弃负贡献的代价。** 若要求所有原域输入上完整块净项的正部平均趋零，定性上已经等价于 $Q=I_{\rm cc}$。单个真实切割正反序平均的上确界则由 $Q_{\rm ss}$ 刻画。两个辅助量在试点都有严格超 hashing 的见证。该结论解释了为什么必须追踪提供量子旁信息的其他块付出了什么。
- **可降解扩展的限制。** 令 $U_{\rm deg}$ 为所有有限维可降解扩展容量的下确界。对 $0<p\le .10$ 得 $Q\le Q_{\rm ss}\le I_{\rm cc}<U_{\rm deg}$，且 $U_{\rm deg}$ 对任意有限维信道可加。试点 $U_{\rm deg}>.382347095222419$。这个数字只能约束该类上界方法。

## 阅读和复算

|文件|用途|
|---|---|
|文献更新（01_LITERATURE_CN.md）|先看 11 月 21 日之后的进展、参数换算、可迁移工具与适用条件|
|主证明（main/proof_CN.md） · 基础推导（logdet/proof.md）|一般上端、试点区间、低噪声指数界与全区间三次界|
|核心尾（02_TAIL_CN.md）|同切割恒等式、典型分支、R52、条件模量、物理反例和原尾数值|
|逐块正部（icc/icc.md） · 正反顺序（ss/NOTE_CN.md）|辅助量在真实切割上的实现、其他块的补偿、精确数值见证|
|扩展可加性（extension/extension_additivity_CN.md） · 扩展下限（extension/extension_floor_CN.md） · 全区间比较（extension/comparison_CN.md）|联合扩展、保持边缘的恢复和有理对偶见证|
|原模型（baseline/notes/01_model.md） · 原式 (4a)（baseline/continuation/cmi_next.md） · 净收益（baseline/continuation/sector_payment.md） · R52（baseline/sources/rounds/R52.tex） · 前轮试点（baseline/continuation/sector_pilot/REPORT.md）|原包选录，保留历史数字与原相对路径，未收录的早期原稿可由原交接包查阅|

解压到新目录，在包根用 Python 3.9 或以上运行。默认复核只用标准库，不要关闭断言。

~~~sh
python3 -B verify_all.py
python3 -B verify_all.py --numpy
~~~

第二行可选，需要 NumPy，增加真实切割的矩阵诊断和扩展代数检验。一次完整运行输出（VERIFY.txt） 包含这两项。浮点矩阵试验与低噪声小数表用于检查和展示。主上端、原尾、两项辅助见证及扩展下限均按整数或有理区间验收。程序会先检查 SHA256SUMS。若自行改动文件，原校验和自然不再匹配，仍可直接运行各篇对应的脚本。baseline 为旧包节选，不参与本轮验证器的数值运算。

## 下轮接续

> 从 02_TAIL_CN.md 的 (T2)、(T5) 继续，取 $p=.10$。先在原域 $A_k^{\otimes t}$ 的一列近容量输入上，对同一顺序和反向顺序的中间谱比区间作联合估计。保留实际的 $\Gamma_{\rm s}$ 和全部负项，优先检验能否由其他块提供旁信息时的相干信息损失来补偿。参考 icc/icc.md 式 (V) 的精确抵消，但须去掉目标块乘积的假设。若使用 R52 平坦根，先注明哪些位置可在物理域操作，哪些可合法调用原单块竞争。目标是固定噪声的显式消失速度，并将结果接回 $T_G+T_\lambda$。

---

# 第一篇　文献更新与哪些工具能接入式 (4a)

检索截至 2026 年 12 月 12 日。以原记录 11 月 21 日为时间分界，分别查了新提交、修订、项目公开计算及可用的早期定理。检索覆盖 arXiv、论文全文检索、期刊页面、Zenodo 与公开项目页。下列记录按与本问题的联系取舍。没有检索到在 $p=.10$ 对所有编码证明 hashing 紧性或给出 $Q-c_k/k$ 显式趋零速度的论文。该判断限于能核对的公开资料。主证明的新上界是本轮推导，未作首创性或同行评议结论。

## 1　先统一参数和问题

本文 $p$ 是三个非恒等 Pauli 的总概率。试点 $p=.10$ 对应单轴 $1/30$、完全替换率 $4p/3=2/15$、Bloch 乘子 $13/15$、Bell 保真度 $0.9$，同基比特错误率为 $2p/3=1/15$。在本文约定下 $R_h=1-h_2(p)-p\log_2 3$。

原问题是全局误差趋零、Alice 向 Bob 允许前向通信的 noisy-EPR 单向蒸馏率。Pauli 协变性使任意 $k$ 位输入的 Pauli 轨道平均为全混合，Alice 可在 Choi 输入的参考端制备这个系综并告知标签，所有分支给相同相干信息。反过来，单向蒸馏的单方仪器细分至单 Kraus 后，条件态由某一输入纯化产生，细分因条件熵凹性不会降低平均相干信息。正则化得到 $D_\to=Q(N_p)$。参见 [Devetak–Winter，单向蒸馏与 hashing](https://arxiv.org/abs/quant-ph/0306078) 与 [Devetak，量子信道编码](https://arxiv.org/abs/quant-ph/0304127)。

## 2　11 月 21 日以后出现的直接相关动向

|资料|核对到的结果|对当前尾界的作用|
|---|---|---|
|[Shaya、Baghali Khanian，11 月 24 日](https://arxiv.org/abs/2611.32514)|把编码器限制为固定基下的非相干操作时，任意正退极化噪声使该容量为零。替换率 $\varepsilon\le1/2$ 时保真度上界为 $1-\varepsilon/2$，试点为 $14/15$。|限制针对实现编码的操作，不能据此排除具有对角平均输入的量子码，更不能排除一般非稳定子编码。可借鉴其根据环境能否分辨输入基标签来分类的方法。|
|[Polloreno，11 月 30 日，Theorem 3 和讨论](https://arxiv.org/pdf/2611.40660)|在有前向通信价格的支持函数问题中，集体增益迫使单输入量子记忆在遗忘密钥后提高信息分数，反向命题一般不成立。|最接近原 (4a) 的是保留同一记忆以及同一操作前后两个信息量。其资源价格和输入独立性与本题不同。下文改用 $I_{\rm cc},Q_{\rm ss}$ 精确刻画原物理切割，避免把单步改进当总率。|
|[Sun、Bhatti、Elkouss，11 月 27 日，v2 于 12 月 8 日](https://arxiv.org/pdf/2611.37185) 与 [Mishra、Senthilkumar，12 月 3 日](https://arxiv.org/abs/2612.06566)|六态与 BB84 测量后经典密钥蒸馏的界。前者借助给定辅助变量后的条件独立、交互通信的矩形性质和 Eve 的可观测量。|可用于检查某种完全经典化的替换策略是否丢掉信息。真实 $B_{<i}E_{>i}$ 是量子记忆，不具有该经典矩形分解。QBER 门槛也不按本文 $p$ 计。|
|[Mao Lin，12 月 3 日，附录 S5](https://arxiv.org/pdf/2612.04887)|加性高斯噪声信道的猫码构造、可降解扩展上界及这类上界何时能为零。|与退极化对称极限的热衰减器参数不同。最有用的是反过来问一种上界方法的理论下限。本轮在有限维用保持边缘的恢复和二可扩态得到严格的非零差额，并证明最优联合可降解扩展可加。|
|[公开计算记录，12 月 2–6 日](https://www.gokhanmergen.com/agentic-information-theory/problems/quantum-capacity-depolarizing.html)|项目页报告 $p=.2031396$ 的振子见证区间计算、有限 85 位 $p=.1961$、带参考与不带参考的信息序分离。|可借参考系扰动方法。网页的各次尝试证据强度不同，本轮未重跑其证书，未用这些数推导上界。|
|[Kias Henry，12 月 9 日，Zenodo v1](https://zenodo.org/records/24990550)|作者报告模 3 Fock 码在 $p=.2072$ 时截断输出相干信息约 $6.34\times10^{-96}$，90 位秩二 Dicke 码在 $p=.19675$ 时约 $3.32\times10^{-8}$。|属于正性门槛搜索。前一数值极小，需独立验证全部谱误差与截断。本轮按作者报告列出，不计作自行认证纪录。|

### 为什么近月的正容量推进不能直接转成试点正率

[Ahmed 等，v3，11 月 17 日，Theorem 6](https://arxiv.org/pdf/2609.39747) 在固定 Dicke 激发截止下证明对称输入的相干信息向一个玻色热衰减器收敛，展示 $p=.2029161$ 时约 $10^{-12}$ 的数值正性。早期有 [Agarwal 等的置换对称优化](https://arxiv.org/abs/2605.09138) 与 [Krohn-Grimberghe 的 45 位证书](https://arxiv.org/abs/2608.15870)，后者的单轴 $.064956$ 对应本文总概率 $.194868$。

对任意 $m$ 位对称子空间，即便将 $t$ 个这样的块任意纠缠，仍有 $I_c\le S(\rho)\le t\log_2(m+1)$。在 $m\ge9$ 时归一率小于试点 hashing。若每块只使用固定秩二子空间，则 $m\ge3$ 即排除。这个维数论证只约束限定支撑的用法。原域 $A_m$ 是自旋零的重数空间，对称子空间是最大自旋空间，二者的指数规模完全不同。

## 3　直接参与本轮证明的旧工具

1. [Cross、Li、Smith，Uniform Additivity in Classical and Quantum Information](https://arxiv.org/pdf/1601.05434) 研究完全相干信息 $I_{\rm cc}=\sup_{\xi_{AZ}}[S(BZ)-S(EZ)]$。式 (4a) 按顺序展开后，每一步恰为这一泛函减单块竞争。这里用其可加性作为入口，针对退极化求出不依赖量子旁系统维数的数值界。[Smith、Smolin、Winter，Lemma 1、Theorem 2、Lemma 3、Theorem 6 和第 V 节](https://arxiv.org/pdf/quant-ph/0607039) 给出正反顺序平均的自然上界 $Q_{\rm ss}$。本轮另证单个实际物理切割可逼近上述两种辅助优化，并给出同一输入的总量抵消。
2. [Leditzky、Leung、Smith，Theorem 14](https://arxiv.org/pdf/1705.04335) 对低噪声退极化信道给出 $Q-R_h=O(p^2\log(1/p))$ 的经典比较基准，也研究私有容量。本轮仅对量子容量及其上述辅助界证明更小的误差，没有给私有容量作同样推广。
3. [Sutter、Tomamichel、Harrow，Corollary 3.7](https://arxiv.org/pdf/1507.00303) 的测量相对熵恢复同时保持指定边缘。这对限制扩展类至关重要。若只用保真度和一个投影，试点下限约高出 hashing $0.0086020$ bit。加上固定边缘的对偶试验可提升到 $0.009838938883816$ bit。相关可降解扩展路线见 [Kianvash、Fanizza、Giovannetti](https://arxiv.org/abs/2008.02461) 与 [Zhu 等的几何优化，v2](https://arxiv.org/abs/2509.15106)。
4. [Zhu、Wang，v3](https://arxiv.org/abs/2607.24693) 用带任意参考、无偏且不增方差的可观测量重建排除通信。[Hirche](https://arxiv.org/pdf/2610.03706) 把测量 $\chi^2$、量子估计和完全信息序相联。值得借用的是对同一实验作定量比较，而直接要求对所有旁系统的零差额会碰到本包的 $I_{\rm cc}>R_h$ 见证。
5. [Frenkel 的相对熵积分](https://arxiv.org/abs/2208.12194) 是包内二元偏置法的基础。本轮改用对环境 Gram 的行列式积分，保留非交换旁信息，最后才通过两组本征基的重叠概率变成一维统计。两种表示的上界误差不需要相加，只有专门验收 $\widehat K$ 时才加偏置费用。

## 4　另外三条值得后续检验的路线

- [Dong 等的 PODS 半群张量化，v3](https://arxiv.org/abs/2606.17729) 在 qubit 情形有精确张量化。[Fang 的纠缠成本](https://arxiv.org/abs/2610.00187) 用可调半群给两比特 Bell 对角态的纠缠成本作支撑线。可尝试为本包 (T2) 中的两组谱比构造配对的 Dirichlet 形式，验证常数能否随切割累加。直接照搬其制备成本界不能给所需蒸馏率。
- [Mandal 等的量子纠错面积定理](https://arxiv.org/abs/2610.22710) 对稳定子码的联合四元 Pauli 错误给 GEXIT 面积公式。可改问从 $B_{<i}E_{>i}$ 到相反顺序的整条路径能否得到一个守恒量，抵消 (T2) 里的中间谱比。该资料的稳定子假设尚不能省掉。
- [Cheng–Tomamichel](https://arxiv.org/abs/2609.08998) 与 [Beigi–Tomamichel，v2](https://arxiv.org/abs/2609.11771) 给一般信道在正则化容量以上的指数强逆。它们能协助从低保真码导出限制，但定理中的阈值本身是 $Q$。[Tomamichel 的稳定子专门结果](https://arxiv.org/abs/2607.23450) 允许限定码空间上的任意等距，仍需稳定子联合本征空间。[Bhattacharyya、Mehta、Zhao，v3](https://arxiv.org/abs/2601.22471) 证明一般输入问题的 QMA 困难性和另一受限零误差问题的不可计算性，不排除固定 qubit 信道的有效模量。

**建议的研究顺序。** 先以单个原域输入的正反切割共同约束 (T2)，在真实权重下计算两方向的负项。再试验能否用六段重耦合后的辅助块熵和外部单块竞争给中间窗口付费。有限维上界的复核可与此并行。若只增加可降解扩展的块长，即使允许联合降解器，也无法逼近本包已有的一般率上界。

---

# 第二篇　一般退极化编码的上界与低噪声极限

2026-12-12 研究稿。以下为本轮推导的可复核证明，未经同行评审。前半段的行列式恒等式详见基础推导第 2–3 节。本篇列出试点证明需要的全部公式。主要上界不使用可降解扩展，也不假定编码稳定、输入平坦、块间独立或可交换。认证只涉及一个实变量。

## 一、从式 (4a) 到单个物理位

令 $N=\mathcal N_p,\ q=p/3,\ v=4q,\ \eta=1-v,\ w=\operatorname{diag}(1-p,q,q,q)$，$\pi=I/2$。$N(\rho)=\eta\rho+v\pi$，互补信道使用四个带相干振幅的 Pauli 错误。定义以 bit 计的
$$
 R_h=1-h_2(p)-p\log_2 3,\qquad
 I_{\rm cc}(N)=\sup_{\xi_{AZ}}\{S_{\rm bit}(B|Z)-S_{\rm bit}(E|Z)\}.
$$
本篇 $S_{\rm bit}$ 表示以 2 为底的 von Neumann 熵。下文无下标的 $S,D$ 用自然对数，所有 $I_c,Q$ 用 bit。辅助 $Z$ 是任意有限维量子系统。量 $I_{\rm cc}$ 取自 [Cross、Li、Smith](https://arxiv.org/pdf/1601.05434)，下述针对退极化的估计由本轮推导。

在任意 $M$ 位物理输入上，按原分块顺序逐位把 $E_i$ 换成 $B_i$，记 $Z_i=B_{<i}E_{>i}$。令 $\xi_i$ 为第 $i$ 位未施噪、其他位已产生上述真实输出时的联合态。对任一如此得到的 $\xi_{AZ}$ 写 $R=\xi_Z,\ \sigma=\pi\otimes R$，置
$$
 D_A=D(\xi\Vert\sigma),\quad D_B=D(BZ\Vert\sigma),\quad
 D_E=D(EZ\Vert w\otimes R),\quad \Delta=D_E-D_B .
$$
因 $EZ$ 的每个对角块为 $w_jR$，严格有
$$
 S_{\rm bit}(B|Z)-S_{\rm bit}(E|Z)=R_h+\Delta/\ln2,\qquad
 I_c(N^{\otimes M},\rho)=MR_h+\sum_i\Delta_i/\ln2. \tag{1}
$$
各项都包含同一输入上的两端。允许全部 $Z$ 用于上界，不向协议赠送 $Z$。所以
$Q(N)\le I_{\rm cc}(N)$。取 $M=kt$，任一单块域的最优相干信息记作 $c_k$，须另减 $t(c_k-kR_h)$，即得到 (4a) 使用真实 $K$ 的分子。精确的原域和典型扇区处理见核心尾。

**结果。** 在 $p=1/10$，
$$
 I_{\rm cc}(N)-R_h < 0.002051312293262,\qquad
 Q(N)\le I_{\rm cc}(N)<0.374559468631865. \tag{2}
$$
对 $0<p\le0.10$ 取以下两个上界的较小者，$p=0$ 取连续值零，
$$
 I_{\rm cc}(N)-R_h \le
 \min\left\{0.002051312293262,\;
 0.01000344(10p)^3\left(\frac{1-\ln(4p/3)}{1-\ln(2/15)}\right)^2\right\}. \tag{3}
$$
第六节还证明对 $0<p\le0.04$ 有更强的显式界，特别是
$$
 \limsup_{p\downarrow0}p\ln\big(I_{\rm cc}(N_p)-R_h(p)\big)\le -3/4. \tag{4}
$$
因此 $Q-R_h$ 也比任意固定幂更快趋零，允许差为零，约定 $\ln 0=-\infty$。这里的极限变量是物理噪声 $p$。固定 $p$ 而令块长 $k$ 增大是另外一个问题。

## 二、环境的精确行列式与标量上界

在 $R$ 的支撑内令 $X=2\xi,\ T=2\sigma=I\otimes R,\ \mathcal E_0=\operatorname{Tr}_A/2$。写 $P_0=I,P_1=X_{\rm P},P_2=Y_{\rm P},P_3=Z_{\rm P}$ 为四个 Pauli 代表。映射 $\phi(X)_{ij}=\mathcal E_0(P_i X P_j)$ 是 $X$ 张量一个二维恒等再转到 Bell 基的表示。于是 $EZ=W^{1/2}\phi(X)W^{1/2}$，$W=w\otimes I_Z$。令
$$
 c=\eta/q,\quad H=R(R+uI)^{-1},\quad K=\mathcal E_0[X(X+uI)^{-1}],\quad u>0 .
$$
矩阵逆的算子凸性给 $0\preceq K\preceq H$。在 $\phi(X)+quW^{-1}$ 内，$quW^{-1}$ 与 $uI$ 只在恒等 Pauli 标签上相差一个标量乘投影。用矩阵行列式引理得
$$
 \det(EZ+quI)=\det W\,\det(X+uI)^2\,
 \det\!\left[\frac{q}{1-p}(I+cK)\right].
$$
将 $X$ 换成 $T$ 即得参考式。对同迹的 $L,J$，逐本征值积分给
$\operatorname{Tr}(L\ln L-J\ln J)=\int_0^\infty\ln[\det(J+tI)/\det(L+tI)]dt$。零本征值用极限。故
$$
 D_E=vD_A+q\int_0^\infty\operatorname{Tr}[\ln(I+cH)-\ln(I+cK)]du. \tag{5}
$$
沿 $K+s(H-K)\succeq sH$ 积分，迹内差至多
$\operatorname{Tr}[(H-K)H^{-1}\ln(I+cH)]$。此处只对迹取导，没有要求两者可交换。

取 $T$ 的乘积本征基 $|i\rangle$、本征值 $r_i>0$，以及 $X$ 的本征基 $|j'\rangle$、本征值 $\lambda_j\ge0$。定义
$$
 U_{ij}=\langle i|j'\rangle,\quad
 \mu_{ij}=\tfrac12r_i|U_{ij}|^2,\quad y=\lambda_j/r_i,\quad
 \varphi(y)=\frac{y\ln y-y+1}{(y-1)^2}.
$$
$\varphi(0)=1,\varphi(1)=1/2$。$\mu$ 是谱计算的概率，非协议的读出。$\mathbb E y=1$，$D_A=\mathbb E[(y-1)^2\varphi(y)]$。Pauli 平均给 $X\preceq4T$，故
$$
 \mathbb E y^2=\tfrac12\operatorname{Tr}XT^{-1}X\le4,\qquad
 \mathbb E(y-1)^2\le3. \tag{6}
$$
这里不能推断 $y\le4$，因为比较的是不同本征基。固定 $Z$ 的每个本征向量后对 $A$ 的两个标签平均，有 $\mathbb E[\lambda\mid Z\text{ 标签}]=r$。对 $g(x)=x/(x+u)$ 使用
$$
 g(r)-g(\lambda)+g'(r)(\lambda-r)=u(\lambda-r)^2/[(r+u)^2(\lambda+u)] .
$$
线性项平均为零，代入 (5) 的上界并取 $s=r/(r+u)$ 得
$$
 D_E\le \mathbb E[(y-1)^2(v\varphi(y)+qJ(y))],\quad
 J(y)=\int_0^1\frac{(1-s)\ln(1+cs)}{s[1+(y-1)s]}\,ds. \tag{7}
$$

Bob 端先使用基础比较 $D_B\ge bD_A,\ b=\eta+v\ln v$。为核对方向，取 $F(t)=D(\sigma+t(\xi-\sigma)\Vert\sigma)$。由于
$\sigma_t\succeq\frac{1-t}{1-r}\sigma_r$ 对 $t\ge r$ 成立，在负熵 Hessian 的逆矩阵积分中使用张量序并缩放积分变量得到 $(1-t)F''(t)$ 单调下降。将它与同为递减函数的 $(\eta-t)_+/(1-t)$ 积分，正相关给 $F(\eta)\ge bF(1)$，详见基础推导第 3 节。于是
$$
 \Delta\le\mathbb E[(y-1)^2G_0(y)],\qquad
 G_0=qJ-(b-v)\varphi. \tag{8}
$$

## 三、用同一个谱比构造 Bob 端的纯化

下文至第五节固定 $p=.10$。Bob 输出为 $\eta\xi+v\sigma$。令 $\mathcal J=S(\eta\xi+v\sigma)-\eta S(\xi)-vS(\sigma)$ 是二元系综的 Holevo 信息。精确有 $D_B=\eta D_A-\mathcal J$。需要从上方控制 $\mathcal J$。

定义
$$
 h(y)=0.53+0.47\frac{2y^{1/3}}{1+y^{2/3}},\quad
 L(y)=\frac{1-h(y)^2}{(y-1)^2},\quad
 P(y)=\frac{(\sqrt y-h(y))^2}{(y-1)^2}.
$$
在 1 处取连续值。令矩阵 $C_{ij}=U_{ij}\sqrt{\lambda_j/2}$ 与 $M_{ij}=\sqrt{r_i/2}h(y_{ij})U_{ij}$。有 $CC^\dagger=\xi,\ MM^\dagger\preceq\sigma$。后一个不等式可直接从 Gram 表示验证。对 $a>0$ 令 $g_a(t)=\sqrt{2a}\exp(-at)$ 为 $L^2([0,\infty))$ 上的单位向量，则
$$
 \frac{2y^{1/3}}{1+y^{2/3}}
 =\langle g_{r_i^{2/3}},g_{\lambda_j^{2/3}}\rangle \quad(\lambda_j>0).
$$
给两端向量都直和一个相同的一维分量，权重分别取 $\sqrt{.47},\sqrt{.53}$，即表示 $h(y_{ij})=\langle a_i,b_j\rangle$。对零特征值用与全部 $g_{r_i^{2/3}}$ 正交的新增单位向量，保留 $0.53$。定义两个等距 $|i\rangle\mapsto |i\rangle a_i, |j\rangle\mapsto|j\rangle b_j$，则矩阵 $(h(y_{ij})U_{ij})$ 是 $U\otimes I$ 在这两个等距之间的压缩，算子范数至多 1。由此得证。

把 $C,M$ 向量化。将 $\xi$ 扩展为带成功标签的纯态 $|C\rangle$，将 $\sigma$ 扩展为成功支的次归一纯态 $|M\rangle$ 和失败支 $\sigma-MM^\dagger$ 的任一纯化。分支之间去相干。丢标记和纯化空间后准确得到原系综，故 Holevo 信息按此扩展只增不减。记
$$
 f=1-\|M\|_2^2=\mathbb E[(y-1)^2L(y)],\qquad m=1-vf ,
$$
其中范数为 Hilbert–Schmidt 范数。失败总概率 $vf$，该支类别确定。标签互信息精确为 $h_{\rm nat}(vf)-v h_{\rm nat}(f)$，其对 $f$ 的导数为 $v\ln((1-vf)/(v(1-f)))$。积分并用 $-\ln(1-x)\le x/(1-f)$ 对 $0\le x\le f<1$ 得上界
$$
 -vf\ln v+\frac{vf^2}{2(1-f)}.
$$
成功支的平均态未归一，两个非零本征值等于列 $\sqrt\eta\,|C\rangle,\sqrt v\,|M\rangle$ 的 Gram 矩阵谱。以单位向量 $(\sqrt v,-\sqrt\eta)$ 做 Rayleigh 测试，较小本征值满足
$$
 \lambda_-\le v\eta\|C-M\|_2^2=v\eta\mathbb E[(y-1)^2P(y)].
$$
用 $h_{\rm nat}(a)\le s a+\ln(1+e^{-s})$，取 $\gamma=.799,\ s=\gamma/(v\eta)$，得真实成功支的加权信息
$$
 m h_{\rm nat}(\lambda_-/m)
 \le\gamma\mathbb E[(y-1)^2P(y)]+\ln(1+e^{-\gamma/(v\eta)}).
$$
两支权重已经计入。辅助纯化用于数据处理，未把这个标志交给原模型中的任何一方。

## 四、两个标量不等式合用

整数与有理验收程序 对全体 $y\in[0,\infty)$ 同时验证
$$
\begin{split}
 G_0(y)+L(y)/4&\le0.0024,\\
 qJ(y)-(\eta-v)\varphi(y)+0.271L(y)+0.799P(y)&\le0.000143 . \tag{9}
\end{split}
$$
若 $\Delta<0$，本步已经满足所需上界，求和时保留其实际负值。若 $\Delta\ge0$，则由 (6)、(8) 和第一行有 $f\le4\cdot3\cdot0.0024=0.0288$，所以
$-v\ln v+vf/[2(1-f)]<0.271$。代入第三节两支信息，再用 (7) 和第二行得
$$
 \Delta\le3(0.000143)+\ln(1+e^{-.799/(v\eta)}).
$$
除以 $\ln 2$ 即得 (2)。这是对任意 $Z$ 的界，推到 $M$ 位只用 (1) 的望远镜。它也控制任意 $K_k$ 嵌入物理位后的相干信息。第一个优化域含有任意量子辅助，所以不能反过来把它的可行分数当成原协议的下端。

## 五、如何认证连续的谱比

取 $z=y^{1/6}$，$d=.47$，有
$$
 L=\frac{d(1+h)}{(1+z^4)(1+z^2+z^4)^2},\qquad
 P=\left(\frac1{1+z^3}+\frac{d(z^2-1)}{(1+z^4)(1+z^2+z^4)}\right)^2 .
$$
这两式在 $z=1$ 无奇性。$\varphi=\int_0^1(1-s)/(1+(y-1)s)\,ds$ 与 $J$ 均递减。对 $z\in[a,b]$，正的 $J$ 取左端，负的 $\varphi$ 取右端。$L$ 的分母取左端，$h$ 在最靠近 1 的位置最大。$P$ 先对括号两项按分子符号和分母单调性作有理外包，再取两端平方的最大值。区间 $[0,8]$ 从整段开始二分，两式都通过才结束，计 3832 段。$z\ge8$ 时去掉两项负数，取 $J(8^6)$，加 $L\le2d/8^8,\ P\le(8^{-3}+d8^{-6})^2$ 即可。

计算 $J$ 时令 $B=-\operatorname{Li}_2(-26)$。有 $J(0)=B,\ J(1)=B+1-(27/26)\ln27$。其余点写 $J=B-yT_y/(y-1)$，其中
$$
 T_y=\int_1^y\ln(1+26(x-1)/(y-1))\frac{dx}{x}.
$$
$0<y<1$ 取 $r=26/(27-y)$，则 $T_y=\ln((27-y)/(1-y))\ln y-\operatorname{Li}_2(ry)+\operatorname{Li}_2(r)$。
$y>1$ 取 $r=(27-y)/26$，则 $T_y=\ln(26/(y-1))\ln y+\tfrac12\ln^2y+\operatorname{Li}_2(r/y)-\operatorname{Li}_2(r)$。由展开对数或求导得式。负自变量用
$\operatorname{Li}_2(x)=-\operatorname{Li}_2(x/(x-1))-\ln^2(1-x)/2$，正的 $x>1/2$ 用反射公式；常数为 $\operatorname{Li}_2(1)=2\operatorname{Li}_2(1/2)+\ln^2 2$。余下自变量在 $[0,1/2]$，级数前 128 项以尺度 $10^{36}$ 向下取整，幂递推误差小于 2 个末位，整除再加 1 个末位，尾部小于 1 个末位，总外包 385 个末位。对数使用基础验证器的有理级数。指数以正指数的 68 阶下截断后取倒数。程序中转浮点只为显示，所有断言均为有理比较。

## 六、在零噪声端比任意固定幂更小的误差

本节不需要第三节的优化。记 $\mathcal L=1-b=v(1-\ln v)$，$a(x)=1-\ln(1+x)/x$ 且 $a(0)=0$。由 (8) 有
$$
 G_0(y)=\int_0^1\frac{1-s}{1+(y-1)s}\,[\mathcal L-\eta a(cs)]\,ds. \tag{10}
$$
同一 $y$ 下被积括号随 $p$ 增大，因为 $\mathcal L$ 增、$\eta,c$ 减，$a$ 增。对固定 $p$ 该括号随 $s$ 降。若 $G_0(Y)\le0$，则每个 $0\le y\le Y$ 也满足 $G_0(y)\le0$，因为权重比 $[1+(Y-1)s]/[1+(y-1)s]$ 递增，较大的权重落在非正部分。$y=0$ 取极限。

对 $0<p\le.04$，有 $c=4\eta/v\ge71$。取 $Y=c^2$，定义
$$
 A(c)=\ln c-2-\frac{\ln(1+c^2)}{2c},\quad D_*=\eta A(c)/\mathcal L .
$$
对 $y\ge Y$，正部分系数 $y\varphi(y)\le\ln y$，因为 $(2y-1)\ln y\le y(y-1)$ 在 $y\ge4$ 成立。负部分系数满足
$$
\begin{aligned}
 \int_0^1\frac{y(1-s)a(cs)}{1+(y-1)s}ds
 &\ge \int_0^1 (1-s)\frac{a(cs)}s ds-\frac{c}{2y}\ln(1+y)\\
 &\ge \ln c-2-\frac{\ln(1+c^2)}{2c}.
\end{aligned}
$$
首步将分母除以 $y$ 后用 $s+1/y$ 替换，损失用 $a(cs)\le cs/2$ 控制。第二步使用
$\int_0^1 a(cs)ds/s=\int_0^1\ln(1+ct)dt\ge\ln c-1$ 及 $\int_0^1a(cs)ds\le1$。于是 $yG_0(y)\le\mathcal L(\ln y-D_*)$。在 $c=71$ 时 $\eta/\mathcal L>4.5,\ \ln71>4.26,\ \ln(1+71^2)<8.53$。$\eta/\mathcal L$ 与 $A(c)/\ln c$ 在此后递增，后者由 $\ln(1+c^2)/c$ 递减可见。因此 $D_*>2\ln c=\ln Y$。由过零比较，所有 $y\le Y$ 的 $G_0$ 均非正。对剩下的 $y$ 最大化 $(\ln y-D_*)/y$ 并用 (6)，得到
$$
 \boxed{0\le Q-R_h\le I_{\rm cc}-R_h
 \le \frac{3\mathcal L}{e\ln2}\exp(-D_*)\quad(0<p\le.04).} \tag{11}
$$
因为 $pD_*\to3/4$，这证明 (4)。例如 $p=.01$ 时 (11) 的右侧约为 $7.33\times10^{-24}$ bit。该式只关乎量子容量，本文未将它推广到私有容量。

最后，(3) 的第二项由基础推导第 5 节对 (10) 缩放得到。第一项也可直接由物理串接得出。固定 $\xi_{AZ}$ 与 $\pi\otimes R$，增大 $p$ 时 $D_B$ 由数据处理下降。后续噪声的环境可被丢弃，原环境是复合互补输出的后处理，故 $D_E$ 随 $p$ 不减。辅助系统不改变这两条信道等式。因此同一输入的 $\Delta$ 和它的上确界均随 $p$ 不减。

---

# 第三篇　式 (4a) 的同切割估计与剩余谱比区间

$M=kt$。$c_k^{\rm ph}$ 和 $c_k^{\rm s}$ 分别是 $N_p^{\otimes k}$ 与完整 singlet 域 $K_k$ 上的最大相干信息。$a_n$ 仍是原域 $2I_c-S$ 的最大值。相干信息和条件熵用 bit，相对熵用 nat。提醒原符号如下。对偶数 $n$，令 $A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n})$，$K_n$ 为 $N^{\otimes n}$ 限制到 $A_n$ 的信道。对 $K_n$ 和 $K_n^{\otimes2}$ 分别在全输入域最大化 $2I_c-S(\rho)$，得 $a_n,b_n$。按原包的容量接口，
$$
 G_n=b_n-2a_n,\qquad \lambda_n=a_{2n}-b_n,\qquad
 T_f(n)=\sum_{j\ge0}\frac{f(2^jn)}{2^{j+1}n},\qquad
 Q=\frac{a_n}n+T_G(n)+T_\lambda(n).
$$
两项非负分别来自乘积输入与 $A_n^{\otimes2}\subseteq A_{2n}$。末式来自有限望远镜及 $a_m/m\to Q$。

## 1　保留原域竞争与全部负项

在每个块内再固定一种物理位顺序。令 $Z_i=B_{<i}E_{>i}$ 为真实混合输出，此处 $i$ 是物理位序号。按主证明计算 $\xi_i,\mu_i,y_i,\Delta_i$。两种域任选一种，$\Gamma_{\mathscr D}=c_k^{\mathscr D}-kR_h$。逐位换输出，再把同块内的熵差合并，得
$$
 \mathcal A_{\mathscr D}=I_c(N^{\otimes M},\rho)-t c_k^{\mathscr D}
 =\frac1{\ln2}\sum_i\Delta_i-t\Gamma_{\mathscr D}. \tag{T1}
$$
因为 $K+\Phi_{\rm cross}=\operatorname{TC}_E$，这恰为交接包 cmi_next.md 式 (4a) 使用真实值的分子
$$
 K+\Phi_{\rm cross}-\operatorname{TC}_B
 -\sum_{j=1}^t[c_k^{\mathscr D}-I_c(\rho_{G_j})]
 =L_E-L_B+\sum_j(\delta_{B,j}-\delta_{E,j}-H_j).
$$
没有按条件分支各选一个码。若要控制 $\widehat K$，每位向上另加 $4/(k^2\ln2)$。回到真实容量无须再付这笔近似费。

$\Gamma_{\rm ph}\ge0$，原域不保证同一符号。取原单块 $\omega_k=I_{A_k}/\dim A_k$ 竞争，Bob 混合酉、环境 Pauli 对角固定，故
$$
 \Gamma_{\rm s}\ge-\kappa_k,\qquad
 \kappa_k=k-\log_2\!\left[\binom{k}{k/2}/(k/2+1)\right]\le2\log_2(k+1).
$$
所以 (T1) 每位至多 $\epsilon_p-\Gamma_{\mathscr D}/k$，原域至多 $\epsilon_p+\kappa_k/k$。$\epsilon_p$ 取主证明 (2)、(3)、(11) 中适用上界的最小值。

## 2　只保留一个有限的谱比区间和所有负项

令 $q=p/3,v=4q,\eta=1-v,c=4\eta/v,\mathcal L=v(1-\ln v)$。对 $0<p\le.10$ 定义
$$
 G_p(y)=\int_0^1\frac{1-s}{1+(y-1)s}
 \left[\mathcal L-\eta\left(1-\frac{\ln(1+cs)}{cs}\right)\right]ds,\qquad
 F_p(y)=(y-1)^2G_p(y).
$$
该标量函数与 dyadic 尾内的 $G_n$ 区分。主证明 (8) 给 $\Delta_i\le\mathbb E_{\mu_i}F_p(y_i)$。在 $p=.10$，有理验收给 $G_p(31)<-0.000093,\ G_p(32)>0$。由主证明 (10) 的单次变号和噪声单调性，
$$
 G_p(y)\le0\qquad(0\le y\le31,\ 0<p\le.10).
$$
任取 $K_0\ge32$。对 $y>K_0$ 有 $G_p(y)\le\mathcal L\,\varphi(y)\le\mathcal L\ln K_0/K_0$，用到了 $y\varphi(y)\le\ln y$ 及 $(\ln y)/y$ 递减。结合 $\mathbb E(y-1)^2\le3$，即使旁信息维数任意，远端正贡献每位也至多 $3\mathcal L\ln K_0/K_0$ nat。

定义非负余量
$$
 b_i^*=D_{B,i}-(1-\mathcal L)D_{A,i},\qquad
 e_i^*=vD_{A,i}+q\mathbb E_{\mu_i}[(y_i-1)^2J(y_i)]-D_{E,i}.
$$
两项分别来自 Bob 径向比较与环境行列式压缩。任选已证下界 $0\le\underline b_i\le b_i^*,\ 0\le\underline e_i\le e_i^*$。例如主证明第三节的纯化给
$$
 \underline b_i=\left[(\eta-1+\mathcal L)D_{A,i}
 +vf_i\ln v-\frac{vf_i^2}{2(1-f_i)}
 -\gamma\mathbb E_{\mu_i}[(y_i-1)^2P(y_i)]-\ln(1+e^{-\gamma/(v\eta)})\right]_+
$$
对任意 $\gamma>0$ 有效，不需预判 $\Delta_i$ 的符号。也可两项都取零，得到只依赖输入和旁信息的谱及相对本征基的判据。

取 $K_0=\max(32,k)$，用真实谱权重定义
$$
 W_i=\mathbb E_{\mu_i}\!\left([F_p(y_i)]_+\mathbf 1_{31<y_i\le K_0}\right),\quad
 C_i=\mathbb E_{\mu_i}\!\left[ \max(0,-F_p(y_i))\right]+\underline b_i+\underline e_i .
$$
于是
$$
 \frac{\mathcal A_{\mathscr D}}{M}\le
 \frac{\sum_i(W_i-C_i)}{M\ln2}-\frac{\Gamma_{\mathscr D}}k
 +\frac{3\mathcal L\ln K_0}{K_0\ln2}. \tag{T2}
$$
取精确余量时上界和左端相差至多最后一项。只取廉价下界时为充分条件。这里 $31$ 是标量上界的符号分界附近的安全整数，高于它并不保证有正增益。

**一族有显式模量的非稳定子输入。** 令
$$
 m_k(\rho)=\frac1M\sum_i\mathbb E_{\mu_i}
           [(y_i-1)^2\mathbf1_{31<y_i\le K_0}].
$$
若某族上 $m_k(\rho)\le h(k)$，则由基础推导的 $G_p\le0.002311285$，原域净余量每位至多
$$
 \frac{0.002311285\,h(k)}{\ln2}
 +\frac{3\mathcal L\ln K_0}{K_0\ln2}+\frac{\kappa_k}k . \tag{T3}
$$
允许在 $t\to\infty$ 后以上极限形式解释。只要求中间谱比的二阶权重有显式消失速度，允许任意大维数量子记忆以及 $K_0$ 以上的尖峰。若每个 $\xi_i$ 与 $\pi\otimes R_i$ 对易，就可同时对角化，$X_i\le4T_i$ 保证有权重的 $y_i\le4$。即使不对易，只要每个 $R_i$ 在支撑上的条件数至多 $31/4$，亦有 $y_i\le4\lambda_{\max}(R_i)/\lambda_{\min}(R_i)\le31$。这两种情形均直接有 $I_c\le MR_h$。未证明一般近容量序列满足任一条件。

## 3　真实典型分支与实际平坦根

在 $A_k^{\otimes t}$ 上对每个当前块 $j$，取块外真实旁系统 $Z=B_{<j}E_{>j}$，纯化为 $RA_j Z$。用原包形状与重数投影 $P_z$，回拉为 $q_z I$。对每个非零支取等距 $V_z=(I\otimes P_z)V/\sqrt{q_z}$。若给两侧都标记 $z$，则
$$
 \sum_z q_z [S(B_z|Z)-S(E_z|Z)]-[S(B|Z)-S(E|Z)]
       =H(z|BZ)-H(z|BR).
$$
这是纯态上 $S(EZ)=S(BR)$ 及每一分支同一等式的结果。两条件熵均在 $[0,H(q)]$。坏支总概率至多 $(k+1)^{-3}$，每一条件得分绝对值至多 $k$，与 $c_k^{\rm s}$ 之差的绝对值至多 $2k$。故把原净项换为好支按 $q_z$ 加权的净项，归一化改变量至多
$$
 9\log_2(k+1)/k+2/(k+1)^3 . \tag{T4}
$$
若对全部块环境同时做读出，改用总相关恒等式。去相干使联合环境熵增至多 $tH(q)$，故总相关损失在 0 与 $tH(q)$ 之间。将坏位置重置的附加总相关损失至多每次 $4k$ bit 乘该位置的真实坏概率，因为损失至多该位置与其余位置的互信息。两种估计对应不同实验。(T2) 先在原态上作，投影后不将 $V_z$ 冒充逐位 Pauli 信道。

对于 R52 的实际双块最优平坦根 $\tau=P/s$，$\ell=I(R:E)$，有
$\ell(\xi)+D_\tau(\xi)\le\ell(\tau)+c_s$ 对每个支撑在 $P$ 的 $\xi$ 成立，$c_s<1/(2\ln2)$，这里沿用原文的 bit 单位。此式控制换码字时的条件环境相对熵。(T2) 的 $y_i$ 却比较同一码态内 $2\xi_{A_i Z_i}$ 与 $I\otimes R_i$ 的谱，$Z_i$ 是前 Bob 和后环境。还没有从 R52 导出对 $m_k$ 的控制。对这些根取物理域分块时，不能把任意 $k$ 位边缘强制压入 $A_k$。沿 $2n$ 为 $k$ 倍数的根序列可用 (T2) 物理域版，因为 $t(\tau)/(2n)\to Q$ 且 $t(\tau)\le I_c(\tau)\le2nQ$。原域版须另取 $K_k^{\otimes t}$ 的近容量输入。

**尚未证明的具体一步。** 对每个偶数 $k\ge6$，只需在一列原域近容量输入上证明
$$
 \limsup_{t\to\infty}\frac1{kt}\sum_i(W_i-C_i)
 \le (\ln2)\,[\Gamma_{\rm s}/k+\varepsilon_k],\quad
 \varepsilon_k\to0\ \text{且有显式模量}. \tag{T5}
$$
则 $r_{\rm s}(k)=\varepsilon_k+3\mathcal L\ln K_0/(K_0\ln2)$ 可用于真实式。若在当前块典型读出上工作，加 (T4) 的费用。若验收偏置上包络，再加 $4/(k^2\ln2)$。无条件的 $\epsilon_p$ 在固定 $p>0$ 时仍是常数。

## 4　原模型检验

复用交接包 rate_bridge.md 的两位物理态
$$
 \rho=\tfrac12\sum_{a=0,1}|a\rangle\langle a|\otimes|v_a\rangle\langle v_a|,
 \quad |v_a\rangle=\frac{(1-z^2)|0\rangle+(-1)^a2z|1\rangle}{1+z^2},
 \quad z=1/512 .
$$
这是实际秩二平坦输入。第一步用 $A_1E_2$，第二步用 $A_2B_1$。两步净增益的符号及区间见原包 average_gain.md，谱比列由矩阵实验复算，后两列为浮点诊断。

|步骤|净增益（bit）|谱比超过 31 的概率|此区域的中心二阶矩贡献|
|---|---:|---:|---:|
|第一步|约 $+1.241480114\cdot10^{-6}$|$5.884\cdot10^{-11}$|0.999981|
|第二步|约 $-0.372511442169$|0|0|

首位边缘恰为 $\pi$。稀有事件负担接近 1 的二阶矩，支付第一步正收益的是另一位的负收益。完整两位 $I_c$ 约为 $0.372506112$ bit，低于两份 hashing。它不是全域最优根。原包另有 $A_4^{\otimes2}$ 的对应正单步例，及每个四位实际最优平坦根由外部单块竞争付清的结果。此处未假设其重复态在更大块继续最优。

令 $d_j=S(B_j|Z_j)-S(E_j|Z_j)-c_k^{\rm s}$，这次下标表示完整块。由辅助量的真实实现与反向顺序检验，
$$
 \sup_{t,\rho,j}d_j= I_{\rm cc}(K_k)-c_k^{\rm s},\qquad
 \sup_{t,\rho,j}\tfrac12(d_j+d_j^{\rm rev})=Q_{\rm ss}(K_k)-c_k^{\rm s}.
$$
两者除 $k$ 后的极限分别为 $I_{\rm cc}(N)-Q(N)$ 与 $Q_{\rm ss}(N)-Q(N)$。若将每个 $d_j$ 取正部再求和，所有输入上的每位上确界趋零当且仅当 $Q=I_{\rm cc}$。显式两侧对称振幅的辅助分数高于 $0.372544878254736706117$，单侧试探分数高于 $0.372544971834301874253$。故若证明对所有输入逐项正部都能消掉，就已迫使存在严格超 hashing 的无辅助码。辅助下界本身没有这个推论。

## 5　回到两条 dyadic 尾

沿用同长度重耦合与有限种子转换。若 (T5) 得证，则对于 $6\le k\le n/6$ 的偶数 $k$ 有
$$
 T_G(n)+T_\lambda(n)\le C(n,k)+\frac{10+(462/13)\log_2(1+k/6)}k+r_{\rm s}(k).
$$
物理域直接证明可省中项。$C(n,k)$ 见原 rate_bridge.md 式 (4)，随 $n/k\to\infty$ 趋零。对目前的无条件结论，直接使用原恒等式与单块竞争更紧。设
$$
 B_n=\frac{\log_2(3(1-p)/p)\,\mathbb E|W-np|+5/2+30+(1038/13)\log_2(1+n/6)}n,\quad W\sim\mathrm{Bin}(n,p).
$$
由原 cmi_next.md 式 (8)、spin_recoupling.md 式 (4a)，偶数 $n\ge6$ 时
$$
 T_G+T_\lambda\le\epsilon_p+B_n,\qquad
 T_\lambda\le\frac2n[30+(1038/13)(\log_2(1+n/6)+1)] .
$$
$p=0$ 直接用 $a_n=\log_2\dim A_n,\ G_n=0$。对 $p>0$，第一式使用可行下界，并未求解 $a_n$。以主证明的有理上端代入复算程序得到

| $p=.10$ 的 $n$ | $a_n/n$ 下界 | $T_G+T_\lambda$ 上界 |
|---:|---:|---:|
| $2^{16}$ | 0.351221686720441 | 0.023337781911424 |
| $2^{22}$ | 0.371575066953479 | 0.002984401678386 |
| $2^{30}$ | 0.372471353658186 | 0.002088114973679 |
| $2^{48}$ | 0.372508088486227 | 0.002051380145638 |

$T_\lambda(2^{48})<2.66\times10^{-11}$。两条尾非负，上界不能直接相减。若取 $0<p\le k^{-1/2}$ 且 $k\ge625$，则主证明 (11) 在 $p=k^{-1/2}$ 处的值控制该整段的物理域每位净增益。原域加 $\kappa_k/k$。

---

# 附录 A　一般量子旁信息下退极化互补的相对熵比较

> 本篇记录未加入纯化改进时的中间上界。第五节用于推导全区间的三次界，最终试点上端见主证明。

这里用整个物理输入域，允许非稳定子、非平坦、任意跨块纠缠。总非恒等 Pauli 错误概率为 $p$。本节中 $D,S,\ln$ 以 nat 计，$I_c,R_h,Q$ 以 bit 计。令 $R_h=1-h_2(p)-p\log_2 3$。

## 1. 结论和证明接口

对每个 $M$ 和每个 $M$ 位输入有
$$
 \frac{I_c(\mathcal N_p^{\otimes M},\rho)}M-R_h(p)
 \le U(p),\qquad
 U(.10)=0.009913529467795 .
$$
另有全区间上界（在试点稍宽）
$$
 \frac{I_c(\mathcal N_p^{\otimes M},\rho)}M-R_h(p)
 \le 0.01000344\left(\frac{p}{.10}\right)^3
 \left(\frac{1-\ln(4p/3)}{1-\ln(2/15)}\right)^2,
 \qquad 0\le p\le.10,
$$
零点取连续极限。因而试点 $Q<0.382421685806399$。连同包内已证的 $a_{2^{48}}/2^{48}>0.372508088486227$，给
$$
 0\le T_G(2^{48})+T_\lambda(2^{48})<0.009913597320172 .
$$
固定噪声时，这个估计本身还没有给出随 $k$ 趋零的模量。

令 $q=p/3$, $a=1-p$, $\eta=1-4q=a-q$, $w=\operatorname{diag}(a,q,q,q)$，$\pi=I_2/2$。对任意单 qubit 和任意有限维量子旁系统 $Z$ 的联合输入 $\xi_{AZ}$，设 $R=\xi_Z$，$D_A=D(\xi\Vert\pi\otimes R)$，$D_B=D(BZ\Vert\pi\otimes R)$，$D_E=D(EZ\Vert w\otimes R)$，后两者用同一输入的真实输出。环境在四个 Pauli 标签上的对角块是 $w_i R$。于是
$$
 S(B|Z)-S(E|Z)=(\ln2)R_h+D_E-D_B.
$$
按固定顺序在总输出的联合熵中把环境换成 Bob，第 $i$ 次取真实 $Z_i=B_{<i}E_{>i}$，当前位暂不施噪。各次相加恰为总相干信息乘 $\ln2$。故只需给 $D_E-D_B$ 一致上界。此计算不作后选，不给任何一方新信息。

## 2. 精确的环境行列式

假设 $p>0$，在 $R$ 支撑中计算。令 $X=2\xi$，$T=I_2\otimes R$，$\mathcal E_0=\operatorname{tr}_A/2$。对四个厄米 Pauli $P_i$（$P_0=I$）定义
$$
 \phi(X)_{ij}=\mathcal E_0(P_i X P_j).
$$
这是保持恒等的星同态。具体地，将 $X$ 作用于 $A\otimes Z$，另加一个静止的二维寄存器 $A'$。在 $AA'$ 选正交基 $(P_i\otimes I)|\Phi_2\rangle$，就得到上述矩阵。因此 $\operatorname{Tr}\phi(X)=2\operatorname{Tr}X$，且 $EZ=\sqrt W\phi(X)\sqrt W$，其中 $W=w\otimes I_Z$。对 $u>0$，写 $\alpha=1-q/a$，$c=a/q-1=\eta/q$。用矩阵行列式引理有
$$
 \det(EZ+quI)=\det W\,\det(X+uI)^2
 \det\big[I-\alpha u\,\mathcal E_0((X+uI)^{-1})\big].
$$
因为 $quW^{-1}=uI-\alpha u |0\rangle\langle0|\otimes I_Z$，这只需压缩至恒等标签对应的块。参考 $w\otimes R$ 由 $X$ 换为 $T$ 即得。设
$$
 H=R(R+uI)^{-1},\qquad K=\mathcal E_0(X(X+uI)^{-1}).
$$
末个行列式内矩阵即 $(q/a)(I+cK)$，参考则为 $(q/a)(I+cH)$。因矩阵逆的算子凸性，$0\preceq K\preceq H$。

同迹正矩阵 $L,J$ 的 $\operatorname{Tr}(L\ln L-J\ln J)$ 等于 $\int_0^\infty[\ln\det(J+tI)-\ln\det(L+tI)]dt$，逐本征值积分即可，零本征值处取极限。用 $t=qu$，以及 $\operatorname{Tr}(X\ln X-T\ln T)=2D_A$，得到
$$
 D_E=4qD_A+q\int_0^\infty
 \operatorname{Tr}\big[\ln(I+cH)-\ln(I+cK)\big]du .                \tag{1}
$$
沿 $K+s(H-K)$ 从 $s=0$ 积到 $1$，因其大于等于 $sH$，逆序给
$$
 \operatorname{Tr}\big[\ln(I+cH)-\ln(I+cK)\big]
 \le \operatorname{Tr}\big[(H-K)H^{-1}\ln(I+cH)\big].                \tag{2}
$$
无需假设 $H,K$ 对易。上式是本估计的一处松弛。

## 3. 将压缩差化为带两个矩约束的标量问题

取 $T$ 的乘积本征基 $|i\rangle$ 与本征值 $r_i>0$，及 $X$ 的本征基 $|j'\rangle$ 与本征值 $\lambda_j$。定义
$$
 \mu_{ij}=\tfrac12 r_i |\langle i|j'\rangle|^2,\qquad
 y_{ij}=\lambda_j/r_i,\qquad f(y)=y\ln y-y+1 .
$$
$\mu$ 是概率，$\mathbb E y=1$，$\mathbb E f(y)=D_A$。四个局部 Pauli 共轭的和是 $4T$，故 $X\preceq4T$，从而
$$
 \mathbb E y^2=\tfrac12\operatorname{Tr}XT^{-1}X\le4,
 \qquad \mathbb E(y-1)^2\le3 .                                         \tag{3}
$$
这里并不要求每个 $y\le4$。给定 $Z$ 的某个本征向量并平均其两个 $A$ 标签，有 $\mathbb E[\lambda\mid Z\text{ 的该本征向量}]=r$，因为 $\mathcal E_0(X)=R$。对函数 $g(v)=v/(v+u)$，精确有
$$
 g(r)-g(\lambda)+g'(r)(\lambda-r)
 =\frac{u(\lambda-r)^2}{(r+u)^2(\lambda+u)}.
$$
把这个等式代入 (2) 的对角元，线性项平均为零。取 $u=rt$，再取 $s=(1+t)^{-1}$，得
$$
 D_E\le4qD_A+q\mathbb E\big[(y-1)^2 J_1(y)\big],\quad
 J_j(y)=\int_0^1\frac{(1-s)\ln(1+cs)}{s[1+(y-1)s]^j}\,ds .               \tag{4}
$$
$J_1(0)$ 有有限极限。

Bob 端用 $D_B\ge bD_A$，$b=\eta+(1-\eta)\ln(1-\eta)$。为完整起见，令 $\sigma=\pi\otimes R$，$Y=\xi-\sigma$，$V(t)=D(\sigma+tY\Vert\sigma)$。有 $V(0)=V'(0)=0$。在 $0\le r\le t<1$ 时有 $\sigma+tY\succeq(1-t)(\sigma+rY)/(1-r)$。由
$$
 V''(t)=\int_0^\infty\operatorname{Tr}\big[Y(\sigma+tY+uI)^{-1}Y(\sigma+tY+uI)^{-1}\big]du
$$
及正算子的张量序，积分变量按该比例缩放，得 $(1-t)V''(t)$ 递减。这个量与 $(\eta-t)_+/(1-t)$ 同序，积分乘积下界给 $V(\eta)\ge b V(1)$。奇异终点用连续延拓。

因此最终只需控制
$$
 D_E-D_B\le\mathbb E F_p(y),\qquad
 F_p(y)=q(y-1)^2J_1(y)-(b-4q)f(y).                                   \tag{5}
$$

## 4. 试点的一维全域验收

在 $p=.10$，$c=26$。对所有 $y\ge0$ 同时有以下两行系数对应的上界
$$
 F_p(y)\le A(y-1)^2+B(y-1)+C .
$$

|用途|$A$|$B$|$C$|
|---|---:|---:|---:|
|试点|0.002269991|0.00460367|0.000061562|
|统一延拓|0.002311285|0|0|

由 (3) 及均值约束即得 $\mathbb E F_p\le 3A+C$。除以 $\ln 2$ 给出所述常数。以下说明如何验收无穷区间。令 $H_*(y)=F_p(y)-A(y-1)^2-B(y-1)-C$，$d=b-4q$。在 $y>0$ 有
$$
 F_p'=q(y-1)(J_1+J_2)-d\ln y,\qquad
 F_p''=2qJ_3-d/y.
$$
对 $J_3$ 作 $s=(1+yv)^{-1}$ 代换得
$$
 yH_*''(y)=q\int_0^\infty \frac{2v}{(1+v)^3}
 (1+yv)\ln\left(1+\frac c{1+yv}\right)dv-d-2Ay .
$$
因 $x\ln(1+c/x)$ 严格凹，右端严格凹，并在无穷远趋于负无穷。于是二阶导数大于零的区域是单区间，$H_*$ 至多有两个内部极大点。$H_*'(0^+)=+\infty$（$J_2=O(1+|\ln y|)$，其对数首项为 $\ln(1+c)|\ln y|$，且 $d>q\ln(1+c)$），另端 $H_*\to-\infty$。也可直接用下表两端的导数符号和凹性推知区间外的单调方向。

|行|左端|中心|右端|
|---|---:|---:|---:|
|试点|0.9734|0.97344|0.9735|
|试点|113.94|113.95|113.96|
|统一延拓|1|1|1|
|统一延拓|111.064|111.065|111.066|

在单点 $1$ 处用 $H_*(1)=H_*'(1)=0$ 且 $H_*''(1)<0$。其余三段由 bound.py 验收左正右负的一阶导数、靠近 25 的一端的负二阶导数以及 $H_*''(25)>0$。用上述凹性，三段内均有 $H_*''<0$。用中心切线控制整段最大值，向外舍入后仍分别低于 $-1.24\times10^{-9},-6.89\times10^{-6},-8.73\times10^{-6}$。

**求积误差。** 程序只以浮点数显示结果，断言均为整数或有理比较。用 $2\operatorname{atanh}((x-1)/(x+1))$ 对 $[1,2]$ 内实数的对数作 44 项下截，工作尺度 $10^{36}$ 上幂递推每次下取整，累积每个幂的误差小于 $9/8$ 个末位。44 次乘二并作整除后的总误差加几何尾小于 160 个末位。其余正数先按二次幂缩放。

对 $J_j$，将 $[0,1]$ 在 $1/128,1/64,\ldots,1/2$ 处分段，每段等分 $N=1024$ 后作复合 Simpson 求积。令某段长 $h$，则在此段
$$
 M=\max\{1,26/(1+26s),|y-1|/(1+(y-1)s)\}\le1/h
$$
对所用 $0.9\le y\le128$ 成立。用 $\ln(1+26s)/s=\int_0^{26}(1+ts)^{-1}dt$，其第 $l$ 阶导数除 $l!$ 后绝对值至多 $26M^l$。另一因子 $[1+(y-1)s]^{-j}$ 相应界为 $0.9^{-3}\binom{j+l-1}l M^l$。含因子 $1-s$ 在内，四阶导数绝对值至多 $24\cdot26\cdot0.9^{-3}(35+20)M^4<50400/h^4$。每段 Simpson 余项至多 $280h/N^4$，总余项至多 $280/N^4$。

## 5. 把试点上界延拓到低噪声区间

写 $m=4q$，$L=1-b=m(1-\ln m)$，$\kappa=L/\eta$，$h(x)=1-\ln(1+x)/x$。以下 0 下标表示 $p_0=.10$ 的数值。由 $f(y)/(y-1)^2=\int_0^1(1-s)/(1+(y-1)s)\,ds$ 得
$$
 G_p(y):=\frac{F_p(y)}{(y-1)^2}
 =L\int_0^1\frac{1-s}{1+(y-1)s}\left(1-\frac{h(cs)}\kappa\right)ds .
$$
在 $y=1$ 取连续值。令 $\lambda=(\kappa/c)/(\kappa_0/c_0)\le1$，$y'=1+\lambda(y-1)$。因 $h(x)/x=\int_0^1 t/(1+tx)dt$ 递减且 $c\lambda=\kappa c_0/\kappa_0$，代换 $s=\lambda u$ 后，括号至多 $1-h(c_0 u)/\kappa_0$。该函数严格递减，且在 $u_*=s_*<1/10$ 过零，等价的有理验收是 $10\ln(18/5)<30(b_0-4q_0)$。于是 $u>1$ 对应的积分非正。在 $0\le u\le1$，$(1-\lambda u)/(1-u)$ 递增。正段用其在过零处的上界，负段用同一值作下界，得到
$$
 G_p(y)\le\lambda\frac{L}{L_0}\frac{1-\lambda s_*}{1-s_*}G_0(y')
 \le\lambda\frac{L}{L_0}[1+(1-\lambda)/9]\cdot0.002311285 .
$$
最后一步先代入试点统一行的正上界，故不要求 $G_0$ 为正。若 $p=p_0,y=0$，直接取原式即可。

由 $\lambda=(m/m_0)(L/L_0)(\eta_0/\eta)^2\ge(m\eta_0/(m_0\eta))^2$，得 $1-\lambda\le 2(m_0-m)/(m_0\eta)$。又 $1/9<m_0$，所以
$$
 (\eta_0/\eta)^2[1+(1-\lambda)/9]\le1.
$$
故 $G_p(y)$ 至多为 $0.002311285(m/m_0)(L/L_0)^2$。由 (3) 与 (5) 即得第 1 节的全区间结果。试点的另一行含一次项和常数，在此延拓未用到。

---

# 附录 B　同一物理切割上，逐项正部路线的精确等价条件

本节研究式 (4a) 中的量子旁信息。对任一固定 $0\le p\le0.10$，写 $N=\mathcal N_p$，$K_k=N^{\otimes k}|_{A_k}$，$c_k=\max_\sigma I_c(K_k,\sigma)$，本节的 $c_k$ 始终指原 singlet 域。$k$ 为偶数且 $k\ge4$。全篇以 bit 计。用 $Z_i=B_{<i}E_{>i}$ 记实际的混合输出，对 $K_k^{\otimes t}$ 的任一输入定义
$$
 d_i=S(B_i|Z_i)-S(E_i|Z_i)-c_k,\qquad
 P_k=\sup_{t,\rho}\frac1{kt}\sum_i [d_i]_+ .
$$
由原包 sector_payment.md 命题 1，用当前块外任一合法 POVM 都有 $d_i=D_{E,i}-D_{B,i}-H_i$，其中 $H_i$ 已扣除了真实的原单块最优竞争。总和 $\sum_i d_i=I_c(\rho)-tc_k$ 也就是局部经典读出后的 $L_E-L_B+\sum_i(\delta_{B,i}-\delta_{E,i}-H_i)$。**这里取正部的是每个混合输出的条件熵差减去单块最优值**，不是只对互信息之差取正部，也不是在扇区中另选输入。

## 1. 结论和量词

记
$$
 u_M(\chi_{AZ})=S(BZ)-S(EZ),\qquad
 U_D(M)=\max_{\dim Z\le D,\chi}u_M(\chi),\qquad U(M)=\sup_D U_D(M).
$$
$U$ 即 [Cross、Li、Smith 的 completely coherent information](https://arxiv.org/abs/1601.05434)，亦见 [PRL 118, 040501 式 (8)](https://doi.org/10.1103/PhysRevLett.118.040501)。不假定辅助维数的统一上界。

**本节推论。** 对每个固定 $p$ 都有
$$
 \sup_{t,\rho,i} d_i=U(K_k)-c_k,\qquad
 \lim_{k\to\infty,\;2\mid k} P_k=0
 \quad\Longleftrightarrow\quad Q(N)=U(N).                              \tag{I}
$$
更精确地，对任一固定有限维辅助输入 $\chi_{AZ}$（单个物理 qubit 和辅助 $Z$）有
$$
 \frac{Q(N)}{Q(N)+S(Z)_\chi}\,[u_N(\chi)-Q(N)]_+
 \ \le\ \liminf_{k\to\infty,\;2\mid k}P_k
 \ \le\ \limsup_{k\to\infty,\;2\mid k}P_k
 \ \le\ U(N)-Q(N).                                                   \tag{II}
$$
左侧构造中的同一完整输入可让 $\sum_i d_i\le0$ **精确成立**。因此逐项取正部会丢掉真实的抵消。右侧为零也只给定性收敛，未给显式模量。若只需在某列近容量输入上证明有符号和的上界，(I) 不构成反例。

试点 $p=.10$ 的显式辅助输入给 $u_N>0.3725449594361449524$，对应的系数大于 $0.9956392496200200787$。所以若企图以任意输入的逐项正部和证明原尾，则其定性结论就已要求 $Q-R_h>0.0000368030975417918$。反之，若 $Q=R_h$，则该正部和每位至少留下显式正常数。**这个二择结论没有提高无辅助量子容量的下界。**

## 2. 有限辅助维数的重耦合

取 $\chi_{AZ}$ 的纯化 $RAZ$，把 $A$ 送入信道的等距扩张，余下为纯态 $RBEZ$。恒等式
$$
 u_M=S(BZ)-S(BR)
     =S(A)-I(B:Z)-I(E:R|B)
$$
来自 $I(A:R)=I(BE:R)$。交换 $R,Z$ 会把 $u$ 变号，故 $|u_M|\le S(A)\le\log_2\dim A$，不能以任意信道的输出 Bob 维数代替输入维数。把两块的 $E$ 依次换成 $B$，将未换的 $E$、已换的 $B$ 和原来的 $Z$ 一起视为旁信息，即得 $U(M_1\otimes M_2)\le U(M_1)+U(M_2)$，反向取乘积输入。特别 $U(N^{\otimes k})=kU(N)$。

原包 spin_recoupling.md 命题 2 的六段重耦合给出下述有限维版本，对偶数 $k\ge6$ 记
$$
 e_I(k)=10+\frac{462}{13}\log_2(1+k/6).
$$
则
$$
 U_D(N^{\otimes k})\le U_{2^{20}D}(K_k)+e_I(k),\qquad
 U_D(N^{\otimes k})\le U_D(K_k)+e_I(k)+20.                             \tag{III}
$$
证明中要留意删去物理位时的辅助维数。

1. 取 $m$ 为不超过 $k/6$ 的最大奇数，保留 $H$ 的 $6m$ 位，余下 $r=k-6m\le10$ 位。将原 $u$ 加减 $S(B_HE_r Z)$，第一项差为 $u_{N^{\otimes r}}$ 取旁信息 $B_H Z$，至多 $r$。第二项差是保留通道取旁信息 $E_r Z$ 的 $u$，故辅助维数最多变为 $4^rD$。若不允许增维，直接丢掉余下位置并保持 $Z$，则差为 $S(B_r|B_HZ)-S(E_r|E_HZ)\le3r$。两种做法都不用解码实际的 $E_r$，它在前一种比较中只是候选输入的辅助系统。

2. 在 $6m$ 位和相应维数限制的辅助系统上取最优态。对六段选 Pauli 取向使好自旋组概率至少 $s=13/16$，再各自作集体 $SU(2)$ 旋转平均。好组指六段自旋的张量积包含零自旋。概率下界来自原包 spin_recoupling.md 命题 2 的完全混合计数，因为确定 Pauli 变换保持 $u$，平均后物理边缘完全混合。令 $L=6\log_2(m+1)$。对 $BZ,EZ$ 的轨道 Holevo 信息分别不超过整个输入（含 $Z$）上的 $3L$，由各段旋转平均的 Kraus 数上界 $(m+1)^3$ 即得。取联合自旋标签的平均另付至多 $L$。各条件输入对相同维数下的全域最优值的缺口非负，所以有一个好组缺口至多 $4L/s$。把六个自旋表示因子重耦合为纯 singlet 至多再付 $L$，理由是独立旋转平均回原条件态的熵增至多 $L$。最后补回 $r/2$ 个独立纯 singlet 对，贡献恰为零。总费用至多 $r+(4/s+1)L$ 或 $3r+(4/s+1)L$。挑选条件态只为证明原域上存在竞争输入，真正传输并不获得这些标签。

对 (III) 取辅助维数上确界，结合原域包含关系和 $U$ 可加性，得到
$$
 0\le kU(N)-U(K_k)\le e_I(k).
$$
同样，原包的普通相干信息重耦合及超可加性给 $c_k/k\to Q(N)$。因此 $0\le P_k\le[U(K_k)-c_k]/k$ 给出 (II) 的上侧。

## 3. 真实旁系统可同时实现一批辅助输入

这一步只用原信道的等距编码，不允许另加无噪声链路。对固定 $k$，令 $M=K_k$，$c=c_k>0$。正性来自原四位输入与独立纯 singlet 对的乘积。取一个有限维的目标输入 $\xi_{AZ}$，$D=\dim Z\ge2$，令 $h=\log_2D$。取 $0<a<c$，对任意大 $\ell$ 个辅助块使用等距量子码，逻辑维数 $m_\ell$ 满足 $\log_2m_\ell/\ell\to a$，最大纠缠态的传输误差趋零。可将 $m_\ell$ 取到 $\log_2m_\ell\le\ell c$。这是 [Devetak 的量子信道编码定理，式 (58)–(59)](https://arxiv.org/pdf/quant-ph/0304127) 直接应用到 $M$。

令 $b=\lfloor\log_2m_\ell/h\rfloor$。取 $\xi^{\otimes b}$ 的 $b$ 个目标输入，辅助系统 $Z^{\otimes b}$ 等距编码进排在最前的 $\ell$ 块 $G$，目标的 $A$ 放进其后的 $b$ 块 $H$。全部物理输入在 $A_k^{\otimes(\ell+b)}$ 内。

**为何可用原始 $B_G$ 而非仅解码后的某个子系统。** 令逻辑有效信道为 $\Omega$，最大纠缠保真度（平方约定）至少 $1-\epsilon$。若没有任意态传输保证，可在逻辑端预先作一个固定酉及相应的逆后处理。对该酉作 Haar 平均所得信道为退极化映射，保留系数至少 $1-m_\ell^2\epsilon/(m_\ell^2-1)\ge1-4\epsilon/3$，因为该平均保持最大纠缠保真度。规定的 $Z^{\otimes b}$ 边缘嵌入逻辑空间后，纠缠保真度对信道线性，故至少有一个确定酉在该边缘的完整纯化上达到 $1-4\epsilon/3$。编码前使用此酉。对解码使用等距扩张并保留全部垃圾寄存器 $J$。由 Uhlmann 定理和半迹距的单调性，解码后的 $B_G$ 连同 $A_H$ 距离
$\xi_{AZ}^{\otimes b}\otimes\zeta_J$
至多 $x=\sqrt{4\epsilon/3}$ 的半迹距，嵌入逻辑空间的等距在此省略。独立余态这一点十分重要，单单丢掉解码垃圾不能推出两个条件熵差的比较。

对每个目标 $i\in H$，在同一个编码态上把其他目标送到真实的 $B_{<i},E_{>i}$。因数据处理，半迹距仍至多 $x$。在理想比较态中，除本身 $Z$ 之外的所有旁信息与当前输入独立。原始 $B_G$ 的等距解码不改条件熵，故 [条件熵连续性](https://arxiv.org/abs/1507.07775) 给出同一组界
$$
 \left|d_i-\left(u_M(\xi)-c\right)\right|
 \le w_{2^k}(x)+w_{4^k}(x),\qquad
 w_d(x)=2x\log_2 d+(1+x)h_2(x/(1+x)).
$$
实际只须取 $\epsilon<3/4$。先固定 $k$ 再让 $\ell\to\infty$。只取一个目标、遍历有限 $Z$ 便得 (I) 第一式。使用上述全部 $b$ 个目标、取 $a\uparrow c$ 则有
$$
 P_k\ge \frac{c}{c+\log_2D}\,
         \frac{[u_M(\xi)-c]_+}{k}.                                     \tag{IV}
$$

**同一构造中的抵消可以在有限块精确核对。** $A_H$ 边缘为乘积，$S(A_G)=bS(Z)_\xi\le\log_2m_\ell\le\ell c$。对总输入的纯化 $R$ 用原包 R52 的物理删除恒等式（亦见 average_gain.md 式 (1)），恰有
$$
 \sum_{i=1}^{\ell+b} d_i =
 b S(Z)_\xi-\ell c-I(A_G:B_H)-I(R:E_G|E_H)
 -b[c-I_c(M,\xi_A)]\le0.                                               \tag{V}
$$
这里 $I(A_G:B_H)$ 在 $G$ 施噪前计算。使用的等距编码只影响 $G$，没有改变 $H$ 的真实乘积边缘。此式不需要解码近似或渐近假设。若目标步有大量正贡献，它们全部由同一输入上辅助块的负贡献补偿。该例并非全域最优平坦根的构造。

## 4. 从固定辅助输入到典型扇区

给定单物理位试探 $\chi_{AZ}$，取其 $k$ 次张量积。对任意 $\gamma>0$，将 $Z^k$ 的谱典型子空间等距压到至多 $2^{k(S(Z)+\gamma)}$ 维，保留一个额外失败符号。具体可选所有本征概率至少 $2^{-k(S(Z)+\gamma)}$ 的字。若坏质量为 $\epsilon_k$，压缩并等距放回加一个额外维度时，完整输入与初始态的半迹距至多 $\sqrt{\epsilon_k}+\epsilon_k/2$，由温和测量引理及坏支质量得出。坏支替为失败标记而不重新归一。大数律给 $\epsilon_k\to0$。条件熵连续性遂给压缩后的 $u\ge k u_N(\chi)-o(k)$。再用 (III) 对此固定维数的最大值作比较，得到实际 $\xi_k$ 位于 $A_k\otimes Z_k$，满足
$$
 \log_2\dim Z_k\le k(S(Z)+\gamma)+21,\qquad
 u_{K_k}(\xi_k)\ge k u_N(\chi)-e_I(k)-o(k).
$$
代入 (IV)，让 $k\to\infty$，最后取 $\gamma\downarrow0$，得到 (II) 的下侧。若 $U(N)>Q(N)$，可取某个有限 $Z$ 的 $u_N(\chi)>Q(N)$，故下侧严格为正。这证明 (I)。

**当前块环境按真实典型标签读出以后。** 使用原包 cmi_sectors.md 的投影 $P_z$，令 $V_z=(I\otimes P_z)V/\sqrt{q_z}$ 为原 $K_k$ 在非零概率支的条件等距，输出为 $B_z,E_z$。以 $z$ 同时标记 Bob 和环境仅用于计算。给定任一 $\chi_{AZ}$ 及纯化 $R$，
$$
 \sum_z q_z u_{V_z}(\chi)-u_{K_k}(\chi)
   =H(z|BZ)-H(z|BR).
$$
这是由 $u=S(BZ)-S(BR)$ 和忘掉 Bob 标签后精确返回原 Bob 输出得到。两项都在 $[0,H(q)]$ 内。对原典型集 $\mathcal T_k$ 定义
$d_i^{\rm typ}=\sum_{z\in\mathcal T_k}q_z[u_{V_z}(\chi_{A_i Z_i})-c_k]$，仅对**当前块**作投影，$Z_i=B_{<i}E_{>i}$ 保持为真实信道的同一混合输出。由 $|u_{V_z}|\le k$，$0\le c_k\le k$ 及原坏概率界，
$$
 |d_i^{\rm typ}-d_i|\le 9\log_2(k+1)+2k/(k+1)^3 .
$$
每个分支用同一输入、同一单块竞争值，无任何逐支重优化。由正部函数的 1-Lipschitz 性，(I) 第二式及 (II) 对这一典型加权版本仍成立。这一步没有证明在全部外围块同时执行不可逆读出后，旁信息仍可当成完美量子寄存器。

## 5. 每个有限块的严格分离

若信道 $M$ 输入维数至少 2，输出维数为 $D_B$，并满足
$M=\lambda\mathcal R+(1-\lambda)M_0$，其中 $\mathcal R(X)=\operatorname{Tr}(X)I/D_B$、$0<\lambda\le1$、$M_0$ 为信道，则
$$
 U_2(M)>\max_\sigma I_c(M,\sigma)=c.
$$
这对满 Choi 秩信道成立，因为可从 Choi 矩阵减去小的完全替换分量。对 $p>0$ 的 $K_k$ 可直接取 $\lambda=(4p/3)^k$。该结论是对辅助优化而非实际多块最优值的分离。

取一真实最优 $\tau$，在其本征基中取循环移位 $W$，使 $\operatorname{Tr}W\tau=0$。以等距
$$
 J_\delta=\sqrt{1-\delta}\,I\otimes|0\rangle_Z+
          \sqrt{\delta}\,W\otimes|1\rangle_Z,\qquad 0<\delta<1/2
$$
将 $\tau$ 变为 $\chi=J_\delta\tau J_\delta^\dagger$。设 $X=M(\tau)$。输出 $BZ$ 左上主块为 $(1-\delta)X$，且整个矩阵至少为 $\lambda\,\pi_B\otimes\operatorname{diag}(1-\delta,\delta)$。由特征值交错，最大的 $D_B$ 个特征值逐个不低于 $(1-\delta)X$ 对应特征值，多出的总质量至多 $\delta$。对 $-x\log_2 x$ 用导数下界 $-\log_2 e$。剩下的 $D_B$ 个特征值之和介于 $\lambda\delta$ 与 $\delta$ 之间。因此
$$
 S(BZ)-S(X)\ge
 \lambda\delta\log_2(1/\delta)-\delta(\log_2D_B+\log_2e).
$$
取 $R$ 纯化 $\tau$，记 $BR$ 输出为 $(1-\delta)\rho_0+\delta\rho_1$，对应不旋转及 $W$ 旋转输入。两者的 $R$ 边缘相同，且 $\rho_0\ge\lambda\,\pi_B\otimes\tau_R$。相对熵非负、对数的算子单调性与 Araki–Lieb 不等式依次给
$$
 S(BR)-S(\rho_0)
 \le\delta[-\operatorname{Tr}\rho_1\log_2\rho_0-S(\rho_0)]
 \le\delta[2\log_2D_B+\log_2(1/\lambda)] .
$$
对数在 $B\otimes\operatorname{supp}\tau_R$ 上取。两式相减，可令
$$
 \delta=2^{-[3\log_2D_B+\log_2(1/\lambda)+3]/\lambda}
$$
得到 $u_M(\chi)-c>\delta$。这一保守分离随 $k$ 很快变小。没有由此证明 $U(N)>Q(N)$。在 $p=0$，纯环境给 $U(K_k)=c_k=\log_2\dim A_k$，于是 $P_k=0$。

## 6. 试点的独立有理核对

在原物理单 qubit 上令 $v=4p/3,\ \eta=1-v$，取 $w=(1-q,q/3,q/3,q/3)$，$q=1/10000$。用
$W_q=\sum_{j=0}^3\sqrt{w_j}P_j\otimes|j\rangle_Z$
作用于完全混合 qubit，$P_j=I,X,Y,Z_{\rm Pauli}$。这是 [Smith、Smolin、Winter 第 V 节式 (41)–(47)](https://arxiv.org/pdf/quant-ph/0607039) 对称侧信道辅助构造中的试探态。此处只取它的 $u$，不使用辅助容量作为无辅助下界。

对 $BZ$ 做由 $Z$ 控制的 Pauli 共轭，得到
$\pi_B\otimes A$，其中 $A=\eta|\sqrt w\rangle\langle\sqrt w|+v\operatorname{diag}w$。其本征值有两份 $vq/3$，另外两份是矩阵
$$
 \begin{pmatrix}
 1-q&\eta\sqrt{(1-q)q}\\
 \eta\sqrt{(1-q)q}&q(\eta+v/3)
 \end{pmatrix}
$$
的本征值。另一方面 $BR$ 是两次 Pauli 卷积得到的 Bell 对角态。记 $H_4(x)=h_2(x)+x\log_2 3$，遂有
$$
 u_N=1+S(A)-H_4(p+\eta q),\qquad S(Z)=H_4(q).
$$
取 $p=1/10$，同目录 icc_check.py 用整数开方、有理反双曲正切级数及其几何余项验收
$$
\begin{aligned}
 0.372544959436144952442 &< u_N < 0.372544959436144952443,\\
 0.000036803097541791841 &< u_N-R_h < 0.000036803097541791842,\\
 0.995639249620020078785 &< R_h/(R_h+S(Z)) < 0.995639249620020078786 .
\end{aligned}
$$
执行命令为 python3 icc_check.py，仅需 Python 标准库。系数可理解为 (IV) 构造中目标块比例的渐近下确保证，允许先取码率和典型窗口任意接近极限。未证明这些目标块在所有大 $k$ 上有正收益，符号还取决于 $Q(N)$。

---

# 附录 C　正反两个顺序合看一个块，会保留多少旁信息

本节给出原域上逐块证明的一条必要条件，并以有理振幅认证它与哈希率的差。所有熵用 bit。$N_p$ 表示非恒等 Pauli 总概率为 $p$ 的退极化信道，$K_k$ 是其 $k$ 次使用限制在完整 singlet 输入 $A_k$ 上。文中的 $Q_{\rm ss}$ 是对称旁信道辅助量子容量。它是原任务的上界。本文计算的**辅助容量下界不能加在原量子率下端**。

## 1　相反顺序的同一步

固定任一信道 $N:A\to B$，互补输出为 $E$，令
$$
 c(N)=\max_\rho I_c(N,\rho),\qquad F_N(X)=S(B|X)-S(E|X).
$$
$F_N(X)$ 取决于送入 $N$ 前的同一联合态 $\rho_{AX}$。对 $t$ 块任意原域输入和某一位置 $i$，在其余块使用完整等距，写
$$
 X=B_{<i}E_{>i},\qquad Y=E_{<i}B_{>i}.
$$
将整个块顺序反过来正好交换 $X,Y$。由交接包 `sector_payment.md` 命题 1，正向净项为 $F_N(X)-c(N)$，其中已包括全部可行单块竞争。它与选择哪一个块外 POVM 无关。定义
$$
 g_i=\tfrac12[F_N(X)+F_N(Y)]-c(N).
$$
望远镜求和给出 $\sum_i g_i=I_c(N^{\otimes t},\rho)-t c(N)$，仍为交接式 (4a) 采用真实 $K$ 的分子。

**命题 1。** 若 $Q(N)>0$，则
$$
 \sup_{t,i,\rho} g_i=Q_{\rm ss}(N)-c(N).
 \tag{S1}
$$
上界无须 $Q(N)>0$。对于 $0\le p\le0.10$，$K_k$ 在每个偶数 $k\ge4$ 满足正容量条件，因为可嵌入 $K_4$ 并补纯 singlet 对，四位均匀输入的相干信息在该区间内至少为 $0.4808041321565$ bit。

**证明。** [Smith、Smolin、Winter，Lemma 1、Theorem 2、Lemma 3](https://arxiv.org/pdf/quant-ph/0607039) 给出下式及其可加性。对含辅助系统 $X,Y$ 的任意输入 $\rho_{AXY}$，令 $R$ 是纯化系统。完整输出 $RBEXY$ 纯，因此
$$
 \tfrac12[I(R:B|X)-I(R:E|X)]
 =\tfrac12[F_N(X)+F_N(Y)].
$$
对所有 $\rho_{AXY}$ 取上确界得到 $Q_{\rm ss}(N)$。也可在 $X,Y$ 同维、输入纯化在交换 $X,Y$ 下对称时逼近此值。于是任何真实切割都满足上界。

反向取固定有限维候选 $\rho_{AXY}$，在中央块送入 $A$，用足够多前置块将 $X$ 编给 Bob，等量后置块将 $Y$ 编给 Bob，两个编码相互独立。这是原 $N^{\otimes(2m+1)}$ 上的合法相关输入。正容量保证固定有限维量子系统能任意可靠地传送。具体地，对任意固定维度 $d$ 可选收敛于恒等的编解码，纠缠保真度趋于 1 时，归一化 Choi 半迹距趋零，其乘 $d$ 控制半钻石距离。若初始编码维度为 $D\ge d$，将解码后的通道写为 Kraus 族 $L_j$。取均匀随机秩 $d$ 投影 $P$，在该子空间编解码，越界结果替换为固定态。新纠缠保真度至少为 $\sum_j|\operatorname{Tr}(P L_j)/d|^2$，对 $P$ 平均后用 Jensen 不等式即不低于原 $\sum_j|\operatorname{Tr}(L_j)/D|^2$。所以存在固定子空间可用。

记实际正向旁信息 $X_m=B_{\rm pre}E_{\rm post}$。对 $V=B_i,E_i$ 均有
$$
 I(V:\widehat X)\le I(V:X_m)\le I(V:XE_{\rm post}).
$$
左侧是丢弃后置环境、解码前置 Bob，右侧是前置编码和信道前的系统，均由数据处理得到。左端收敛到 $I(V:X)$。在对 $Y$ 的可靠传输中，用参考纯化 $Y$，再用解码等距。由于解码后 $Y$ 与参考接近纯态，包含 $E_{\rm post}$ 在内的其余寄存器与该纯态解耦。由纯化保真度或直接投影到目标纯态可得
$\|\rho_{VXE_{\rm post}}-\rho_{VX}\otimes\rho_{E_{\rm post}}\|_1\to0$。
$V$ 维度固定，按 $S(V|\cdot)$ 的连续性，右端也收敛到 $I(V:X)$。对 $Y_m=E_{\rm pre}B_{\rm post}$ 同理。因此正反两向用的正是同一物理输入，极限达到所选的理论分数。再取候选上确界即证。这里编码开销没有被忽略，所有前、后置块都参与原总分。该论证只对指定一个中央净项取上确界。

## 2　同长度转入 singlet 域

**命题 2。** 对偶数 $k\ge6$，交接包 `spin_recoupling.md` 的六段费用也适用于 $Q_{\rm ss}$。
$$
 0\le k Q_{\rm ss}(N_p)-Q_{\rm ss}(K_k)
 \le e_I(k)=10+\tfrac{462}{13}\log_2(1+k/6).
 \tag{S2}
$$
证明如下。把辅助输入 $\rho_{AXY}$ 的得分写为
$\tfrac12[S(BX)-S(EX)+S(BY)-S(EY)]$。
每个带旁信息的熵差对物理 Pauli 及各段集体旋转都不变。令 $m$ 为不超过 $k/6$ 的最大奇数，先在 $6m$ 个位置使用该得分的任意近最优输入。每少一位至多损失 $Q_{\rm ss}(N_p)\le1$，这由可加性及上节条件互信息公式 $I(R:B|X)\le2$ 得到。余下至多 10 位最后补纯 singlet。

在六段上用原证明的确定 Pauli 帧，取好自旋组概率至少 $s=13/16$，记 $L=6\log_2(m+1)$。分段集体旋转平均有至多 $2^{3L}$ 个 Kraus 算子。因而完整输入含 $X,Y$ 的轨道 Holevo 信息至多 $3L$，四个输出熵增都在 $0$ 到 $3L$ 之间，得分损失至多 $3L$。分出自旋标签后平均得分再损失至多 $L$。取初始距上确界 $\epsilon$，各分支对上确界的缺口非负，故可选好支的缺口不超过 $(4L+\epsilon)/s$。这一步使用全部分支的真实概率。把该支的自旋因子换为 singlet，独立旋转平均可返回原分支，输入 Holevo 信息至多 $L$，故再付 $L$。令 $\epsilon\to0$，总费用至多 $10+(4/s+1)L$。限制输入只会降低上确界，这给出另一方向。该证明沿用六段好支概率，允许任意有限维 $X,Y$。

记 $c_k=c(K_k)$，由于 $c_k/k\to Q(N_p)$，(S1) 和 (S2) 给出
$$
 \lim_{k\to\infty,\ 2\mid k}
 \frac{\sup_{t,i,\rho}g_i}{k}
 =Q_{\rm ss}(N_p)-Q(N_p).
 \tag{S3}
$$
更具体地，任何通用于全部真实输入和全部中央位置的 $g_i\le kr(k)$ 都强迫
$$
 Q(N_p)\ \ge\ Q_{\rm ss}(N_p)-e_I(k)/k-r(k).
$$
该推论的假设远强于 (4a) 的总和条件。在构造 (S1) 的输入中，单步得分可能由其他步的负贡献支付。也没有要求这些特别构造是实际最优平坦根。

## 3　双侧弱 Pauli 振幅见证

取 $w=(1-p,p/3,p/3,p/3)$，$\eta=1-4p/3$，$Z,Z'$ 各四维。令 $P_i$ 为四个厄米 Pauli，$P_0=I$，其模相位乘法记为 $\oplus$。取实数 $t,r$ 并定义
$$
 M=\begin{pmatrix}
 1&t&t&t\\
 t&r&0&0\\
 t&0&r&0\\
 t&0&0&r
 \end{pmatrix},\quad D=1+6t^2+3r^2,\quad G=MM^{\mathsf T}/D .
$$
输入纯化为
$$
 |\Psi\rangle_{ARZZ'}
 =D^{-1/2}\sum_{ij}M_{ij}(P_iP_j\otimes I_R)|\Phi^+\rangle_{AR}|i,j\rangle_{ZZ'}.
$$
每一非零振幅上 $P_i,P_j$ 对易，故交换 $Z,Z'$ 保持该向量。$A$ 的边缘为 $I/2$。这给出合法的对称旁信道使用，$Z,Z'$ 的联合支撑在十维对称子空间。对称得分为 $S(BZ)-S(EZ')=S(BZ)-S(EZ)$。写 $D_l=\operatorname{diag}(\sqrt{w_{l\oplus i}})_i$ 和 ${\cal D}$ 为 Pauli 标签去相干，则
$$
 U_{\rm sym}(p;t,r)
 =1+S\big(\eta G+(1-\eta){\cal D}G\big)
    -S\left(\bigoplus_{l=0}^3 D_l G D_l\right).
 \tag{S4}
$$
确实，输入 $AZ$ 的 $i,k$ 元为 $G_{ik}P_iP_k/2$。Bob 施噪后，以 $Z$ 控制 $P_i$ 共轭，输出分解成 $I/2$ 乘上 (S4) 的第一个矩阵。环境 $EZ$ 的 $(a,i),(b,k)$ 元为
$\sqrt{w_a w_b}G_{ik}\operatorname{Tr}(P_aP_iP_kP_b)/2$。
仅在 $a\oplus i=b\oplus k=l$ 时非零。写 $P_aP_i=\zeta_{ai}P_l$，相位因子即 $\zeta_{ai}\overline{\zeta_{bk}}$，用对角酉消去就得到 (S4) 的第二个矩阵。四块取直和计算熵，已包含全部概率。

取 $p=.10,t=.00583625,r=.00003616$，有理外包得到

| 量 | 严格下端 | 严格上端 |
|---|---:|---:|
| $R_h$ | 0.372508156338603160601 | 0.372508156338603160602 |
| $U_{\rm sym}$ | 0.372544878254736706117 | 0.372544878254736706118 |
| $U_{\rm sym}-R_h$ | 0.000036721916133545516 | 0.000036721916133545517 |

因而 $Q_{\rm ss}(.10)>0.372544878254736706117$。这一数值在 (S3) 中有两种可能的用途。

- 若确有 $Q(.10)=R_h(.10)$，则逐块、正反两个顺序同取平均的最坏净项，每位渐近至少仍有 $0.000036721916133545516$ bit。若能证明这种逐项上界趋零，反过来就证明原 $Q$ 严格超过 hashing。
- 对任何可降解信道 $T$，若其 Bob 后处理给出 $N_p^{\otimes n}$，则由旁辅助容量的数据处理、可加性和 [Smith、Smolin、Winter，Theorem 6](https://arxiv.org/pdf/quant-ph/0607039) 得 $Q(T)/n=Q_{\rm ss}(T)/n\ge Q_{\rm ss}(N_p)$。这是该类方法的下限。它不会给原 $Q$ 同样的下界。

**对所有 $0<p\le.10$ 的严格版本。** 在 (S4) 中令 $r=0$，$t\to0$。$G$ 在三非零标签的零和方向上为零，剩下二维块的迹为一，行列式 $9t^4/(1+6t^2)^2$。故 $G$ 距一个纯态的半迹距为 $O(t^4)$。映射 $G\mapsto\bigoplus_l D_lGD_l$ 保迹，最近纯态的四块概率为 $w_l+O(t^2)$，因为 $G$ 的非零标签总权重为 $O(t^2)$。在固定 $p>0$ 下 $w$ 满支撑，故第二熵为 $H(w)+O_p(t^2)$，其中连续性余项 $O(t^4\log(1/t))$ 已包含。第一矩阵在零和方向的两个特征值均为 $(1-\eta)t^2/(1+6t^2)$。在 $e_0,(e_1+e_2+e_3)/\sqrt3$ 上的二维块，小特征值为 $(1+2\eta-3\eta^2)t^2+O(t^4)$。合计
$$
 U_{\rm sym}(p;t,0)-R_h(p)
 =3(1-\eta^2)t^2\log_2(1/t^2)+O_p(t^2)>0
$$
对每个固定 $p>0$ 取足够小 $t\ne0$ 成立。这里未要求余项在 $p\downarrow0$ 一致。在 $p=0$ 有 $Q=Q_{\rm ss}=R_h=1$。

## 4　与不对称量子旁信息的差别

[Cross、Li、Smith](https://arxiv.org/pdf/1601.05434) 的 completely coherent information 是 $I_{\rm cc}(N)=\sup_{\rho_{AZ}}F_N(Z)$。在 (S4) 取 $G=|\sqrt{w_q}\rangle\langle\sqrt{w_q}|$，$w_q=(1-q,q/3,q/3,q/3)$，来源为单列 $M_{i0}=\sqrt{(w_q)_i}$ 而其他列全零的输入。该输入通常不对称，所得 (S4) 只直接计算单向 $F_N(Z)$。取 $q=.000102654$ 得
$$
 0.372544971834301874253<F_N(Z)<0.372544971834301874254.
$$
因此该试探值仅比上面独立构造的对称得分高出不到 $0.000000093579565168137$ bit。这里比较的是两个合法试探值，并未证明两个优化值相隔这么近。由 $F_N(Z')=R_h$ 和第 1 节的公式，不对称候选配合交换平均只给 $[F_N(Z)+R_h]/2$。[Smith、Smolin、Winter，第 V 节式 (41)–(47)](https://arxiv.org/pdf/quant-ph/0607039) 已给出此类单侧 Pauli 预处理和对称化方法，(S4) 的具体改动是令两侧同时携带弱 Pauli 振幅。

## 5　复核

运行 `python3 verify_ss.py`，标准输出应与 `certificate.json` 一致。程序仅用 Python 标准库，禁止关闭断言。利用对角相似把 $D_l G D_l$ 换为 $G D_l^2$。对非对称候选还可用相似把 $G$ 换成每行都等于 $w_q$ 的有理矩阵。各矩阵按相同标签的坐标分组，零和向量给直接特征值，常值子空间得到二次或三次特征多项式。程序逐项验证不变子空间，给足与次数相等的互不相交变号区间，再各二分 122 次。对数归一化到 $[1,2]$，以 $z=(x-1)/(x+1)\le1/3$ 的 $2\operatorname{arctanh} z$ 取 36 项，逐项向下舍入并加舍入和几何尾上界。整个验证没有浮点特征值，也没有使用数值优化器的全局性。

---

# 附录 D　联合可降解扩展的最优上界可加，及 Pauli 旗标的完备化

下文限于有限维信道。允许每个候选使用任意有限维辅助系统，维数没有统一上限。熵均以 bit 计。

## 1. 任意有限维目标信道

对信道 $N:A\to D$，记 $\mathcal A(N)$ 为所有可降解 $F:A\to B$，要求有 CPTP 恢复 $\mathcal R:B\to D$ 满足 $\mathcal R F=N$。令 $E$ 为 $F$ 的 Stinespring 环境。定义
$$
 u_N(\rho)=\inf_{F\in\mathcal A(N)}I_c(F,\rho),\qquad
 U(N)=\inf_{F\in\mathcal A(N)}Q(F).
$$
恒等信道可作扩展，以上量有限。可降解信道的相干信息关于输入凹，且 $Q(F)=\max_\rho I_c(F,\rho)$。前者由混合前后的差 $I(X:B)-I(X:E)\ge0$，后者由张量积时两端总相关的数据处理及量子编码定理。

**定理 1。** 对所有有限维信道 $N_1,N_2$ 及任意输入 $\rho_i$，
$$
\begin{aligned}
 U(N)&=\max_\rho u_N(\rho),\\
 u_{N_1\otimes N_2}(\rho_1\otimes\rho_2)
 &=u_{N_1}(\rho_1)+u_{N_2}(\rho_2),\\
 U(N_1\otimes N_2)&=U(N_1)+U(N_2).
\end{aligned}
$$

**第一步，交换优化顺序。** $u_N$ 是连续凹函数族的下确界，上半连续且凹，在紧致态空间上取到最大值 $m$。给定 $\epsilon>0$，开集 $\{\rho:I_c(F,\rho)<m+\epsilon\}$ 覆盖全部态，取有限子覆盖 $F_j$。对输入态和有限概率单纯形用凹－线性极小极大定理，
$$
 \min_q\max_\rho \sum_j q_j I_c(F_j,\rho)
 =\max_\rho\min_j I_c(F_j,\rho)<m+\epsilon.
$$
把第 $j$ 个等距乘 $\sqrt{q_j}$，附上两端各一份正交标签 $|j\rangle$ 后相加。迹掉任一端会消去所有跨标签相干。新信道可按标签恢复和降解，其相干信息恰为上式的加权平均。故 $U\le m+\epsilon$，另向由弱对偶，令 $\epsilon\downarrow0$。此处不需要扩展集合紧致，也未假定某个有限维候选达到下确界。

**第二步，拆联合扩展。** 取 $F:A_1A_2\to B$ 为 $N_1\otimes N_2$ 的任意联合可降解扩展。对 $\rho_i$ 取纯化 $|\varphi_i\rangle_{R_i A_i}$。两份纯化经过 $F$ 的等距后得到纯态 $\psi_{R_1R_2 B E}$，本步的熵都在此态上算。

构造 $N_1$ 的扩展 $F_1$。固定注入 $|\varphi_2\rangle$，将 $R_2$ 通过对称擦除等距
$$
 |r\rangle\longmapsto
 \frac{|r\rangle_{D_2}|\perp\rangle_{D'_2}
        +|\perp\rangle_{D_2}|r\rangle_{D'_2}}{\sqrt2},
$$
其中擦除标记与整个输入空间正交。Bob 得 $BD_2$，环境得 $ED'_2$。Bob 丢弃 $D_2$，做原恢复再丢目标的第二输出，就得到 $N_1$。旧降解器作用于 $B$，保留 $D_2$ 并重标为 $D'_2$，就得到新降解器。理由是旧降解关系为信道等式，对带任意参考的输入也成立，且擦除等距到两端的边缘信道完全相同。两种擦除结果各有概率 $1/2$，没有后选择。于是
$$
 I_c(F_1,\rho_1)=\tfrac12[S(B)+S(BR_2)-S(E)-S(ER_2)].
$$
同法构造 $F_2$，把上式中的 $R_2$ 换成 $R_1$。由 $S(BR_2)=S(ER_1)$ 与 $S(BR_1)=S(ER_2)$，
$$
 I_c(F_1,\rho_1)+I_c(F_2,\rho_2)=S(B)-S(E)=I_c(F,\rho_1\otimes\rho_2).
$$
每一项均至少为相应 $u_{N_i}(\rho_i)$。对联合扩展取下确界给出一向不等式，反向由独立扩展张量积得到。联合扩展的可降解性无需分别成立于两块。

**第三步，回到容量上界。** 用前两步在各自最大化 $u_{N_i}$ 的乘积输入上得到 $U(N_1\otimes N_2)\ge U(N_1)+U(N_2)$。反向由独立可降解扩展张量积的容量可加性，取极限即证。对任意相关输入 $\tau$，独立扩展上有 $I_c(F_1\otimes F_2,\tau)\le I_c(F_1,\tau_1)+I_c(F_2,\tau_2)$，故 $u_{N_1\otimes N_2}(\tau)\le u_{N_1}(\tau_1)+u_{N_2}(\tau_2)$。

## 2. 完全 less-noisy 扩展也满足定理 1

将 $\mathcal A(N)$ 中的可降解要求改为对任意有限经典 $X$、量子 $Y$ 和联合输入 $\omega_{XYA}$ 满足
$$
 I(X:B\mid Y)\ge I(X:E\mid Y). \tag{CLN}
$$
这里明确给定义，因为文献也使用不同强度的命名。可降解信道由数据处理满足此式。取 $Y$ 平凡给相干信息凹性。同标签随机混合仍满足 (CLN)，因为两边标签独立于 $XY$ 且两端皆可见。两信道的张量积也满足 (CLN)，依次把 $E_1 E_2$ 替换为 $B_1 E_2$、$B_1 B_2$，每步把另一端的输出并入 $Y$。对称擦除拆分后，两端各自的条件互信息分别是保留参考 $R_j$ 与丢失参考两支的平均。保留时两边共有 $I(X:R_j\mid Y)$，再取 (CLN) 的旁系统 $YR_j$，丢失时直接取 $Y$，故该类对上述拆分封闭。

还需检验 $Q(F)=\max I_c(F,\rho)$ 和张量积可加。对任意 $\rho_{YA}$，令 $\sigma=\rho_Y\otimes\rho_A$。让经典位 $X$ 按概率 $\eta,1-\eta$ 选择 $\rho,\sigma$。两者 $Y$ 边缘相同。(CLN) 等价于比较此实验的两侧 Holevo 信息 $I(X:YB)$ 与 $I(X:YE)$。除以 $\eta$ 后令 $\eta\downarrow0$，得到
$$
 I(Y:B)_\rho\ge I(Y:E)_\rho.
$$
极限来自 $\chi=\eta D(\rho'\Vert\sigma')-D((1-\eta)\sigma'+\eta\rho'\Vert\sigma')$，其中撇号表示任一输出。$\rho'$ 支撑在其边缘乘积 $\sigma'$ 的支撑内，第二项为 $O(\eta^2)$。因此可以在任意输入上逐块替换，得到 $\operatorname{TC}(B_1,\ldots,B_t)\ge\operatorname{TC}(E_1,\ldots,E_t)$，每步把其余块的混合输出作为 $Y$。由相干信息的总相关恒等式及产品输入，得单字母容量及张量积容量可加。第 1 节三步证明遂全部适用。

这也限制了进一步压紧上界的能力。对该类扩展，私有信息 $I(X:B)-I(X:E)=I_c(F,\rho)-\sum_x p_xI_c(F,\rho_x)\le I_c(F,\rho)$，因为相干信息凹且纯态得零。各张量幂同理，所以它们仍上界目标私有容量。

## 3. 任意多 qubit Pauli 目标的扩展均可化成带重数的 Pauli 旗标

设 $d=2^m$，$\mathcal P=\mathbb F_2^{2m}$，$L=d^2$，$P_x$ 为 Hermitian Pauli 代表，$P_xP_y=\alpha(x,y)P_{x+y}$，$\chi(x,y)=\pm1$ 为对易符号。目标为 $N(\rho)=\sum_x p_x P_x\rho P_x$。取任何可降解扩展，吸收恢复等距到 Bob 后，原等距可以展开为
$$
 V=\sum_x P_x\otimes |w_x\rangle_{TE},\qquad
 \langle w_y|w_x\rangle=p_x\mathbf 1_{x=y}.
$$
Bob 得物理输出及 $T$，环境为 $E$。后一式由恢复即丢弃 $T$ 后的 Choi 态在 Bell 基上对角得到。对 $V$ 作 Pauli 随机共轭并复制标签，得到
$$
 W=L^{-1/2}\sum_g |g\rangle_b|g\rangle_e
       \sum_x \chi(g,x)P_x\otimes |w_x\rangle.
$$
每个标签的实际物理边缘均为 $N$。新信道仍可降解，$I_c$ 为各标签上旧扩展相干信息的均值，故由凹性在全混合输入最大，值为旧扩展全混合输入的相干信息。对 $b,e$ 都施字符 Fourier 变换 $|g\rangle\mapsto L^{-1/2}\sum_t\chi(g,t)|t\rangle$。正交性迫使 $x=t+u$，其中 $t$ 是 Bob 标签，$u$ 是环境标签。Bob 再按 $t$ 控制施 $P_t$。在环境 $E$ 基 $|a\rangle$ 展开后，等距化为
$$
 \sum_{u,a} P_u\otimes |v_{u,a}\rangle_{bT}|u,a\rangle_{eE},\qquad
 |v_{u,a}\rangle=L^{-1/2}\sum_t\alpha(t,t+u)|t\rangle
             (I_T\otimes\langle a|)w_{t+u}.
$$
这就是索引 $i=(u,a)$、标签 $x_i=u$ 可重复的 Pauli 旗标。恢复时只需读 $t$，施 $P_t$ 并丢旗标。因 $\sum_a\|\langle t|v_{u,a}\rangle\|^2=p_{t+u}/L$，满足精确目标。反过来，任何符合上述物理恢复条件的可降解 Pauli 旗标都是合法扩展。这证明对此类旗标取下确界无损，允许任意有限重数至关重要。

### 完全用半正定变量描述可行域

取 $J$ 为索引集，$G_{ij}=\langle v_j|v_i\rangle$，$\Pi_x$ 投影到标签 $x$，$\mathcal D G=\sum_x\Pi_x G\Pi_x$，$\Gamma|i,j\rangle=\chi(x_i,x_j)|j,i\rangle$。固定 $J$ 时，可行域由下列线性约束和正半定约束给出
$$
\begin{gathered}
 H\succeq0,\quad\Gamma H\Gamma=H,\quad
 G=\operatorname{Tr}_2 H=\sum_t G_t,\quad G_t\succeq0,\quad\operatorname{Tr}G=1,\\
 \sum_t\operatorname{Tr}(\Pi_{z+t}G_t)=p_z\quad (z\in\mathcal P).
\end{gathered}
$$

确实，$G_{t,ij}=\langle v_j|M_t|v_i\rangle$ 代表真实读出效果 $M_t$。反向由 $\sum_t G_t=G$ 可视 $G_t$ 为旗标支撑上的正二次型，自动得到一组 POVM，在支撑外随意补全。对 $H$ 的约束为交接包 continuation/precision26/REPORT.md 第 1 节判据。为核实其多 qubit 适用性，以下给出简证。

旗标信道的互补 $ik$ 元为 $G_{ik}\operatorname{Tr}(P_kP_i\rho)$。对降解器做 Pauli 群平均，可取输入表示 $P_g\otimes I$、输出表示 $\operatorname{diag}_i\chi(x_i,g)$ 的协变降解器。Choi 矩阵经 $\sum_i|i\rangle\langle i|\otimes\overline P_i\otimes I$ 共轭后与全部 $I\otimes\overline P_g\otimes I$ 对易。Pauli 张成全部矩阵，故在该物理输入因子上为恒等，余因子为正矩阵。对后者作秩一分解，并对恒等因子取基，便得到降解等距
$$
 |b,f\rangle\longmapsto\sum_{i,\ell}|i,\ell\rangle P_i|b\rangle\langle r_{\ell i}|f\rangle,
 \qquad\sum_{i,\ell}|r_{\ell i}\rangle\langle r_{\ell i}|=I.
$$
令 $M^\ell_{ji}=\langle r_{\ell i}|v_j\rangle$。其行 Gram 之和为 $G$，且由 $P_jP_kP_iP_j=\chi(x_j,x_k)\chi(x_j,x_i)P_kP_i$，降解条件恰为 $\Gamma M^\ell$ 的行 Gram 之和也是 $G$。对 $\sum_\ell|M^\ell\rangle\langle M^\ell|$ 作 $\Gamma$ 平均即给出 $H$。反向将 $H$ 在 $\Gamma$ 的正负特征空间内分别分解为秩一项，取各 $M^\ell$ 的行向量直和作旗标，以坐标基作 $r_{\ell i}$ 即可，Gram 相同保证原旗标支撑上的等距等价。

Pauli 共轭凹性及全混合输入的两端熵于是给出
$$
 U(N)=m-\sup_{J,H,(G_t)} D(G\Vert\mathcal DG).
$$
这里 $D(G\Vert\mathcal DG)=S(\mathcal DG)-S(G)$。即使固定 $J$，最大化凸函数也不能当作一次普通 SDP 最优化。仅取单个实数正对称振幅 $M$（满足 $\Gamma M=M$）只是充分子族。本结论未给这类纯实见证的完备性，也未给维数截断模量。

## 4. 对试点与式 (4a) 的意义

* 联合 $k$ 次使用的所有可降解扩展给出的最优每位上界严格等于 $U(N_p)$。增加块长可能改善某个受限族的记录，改进也必可由更一般的单块扩展任意逼近。对 (CLN) 扩展，最优值亦各自可加，其单块值可低于可降解族。
* 更强的局限直接来自交接包的真实私有信息见证。取二元等概率输入 $\operatorname{diag}(1-2^{-15},2^{-15})$ 与其交换态，平均为全混合。在 $p=.10$，该私有信息超过 $R_h+0.000008496939981$。故上述两类联合扩展的容量除以块长均超过此数。若实际量子容量等于 hashing，单靠此类上证书不能给出所需趋零尾界。此为条件陈述，没有认定 $Q=R_h$。
* $U$ 的可加性不意味着 $Q$ 可加，亦不限制一般非稳定子编码所能取得的正则化增益。上面各等式针对扩展，未把辅助标签当作式 (4a) 可用的原域读出，也未将 $u_N$ 误当作单块真实竞争项。

## 5. 文献位置与复核

[Ouyang, QIC 2014](https://arxiv.org/abs/1106.2337) 用群平均控制可降解信道的优化输入。[Kianvash、Fanizza、Giovannetti, Quantum 2022](https://arxiv.org/abs/2008.02461) 给出旗标的充分判据，并提出通过张量幂放宽其判据寻找更好上界。[Hirche, 2026](https://arxiv.org/abs/2610.03706) 讨论完全比较及其与估计和私有容量的关系。[Lin, 2026](https://arxiv.org/abs/2612.04887) 在加性高斯噪声问题中研究可降解扩展上界何时可降至零。上述有限维下确界结论由本节独立推导，未据检索主张首创，也不直接外推至无限维信道。

运行 python3 verify_extension.py 可在小维度验证对称擦除的熵等式、具体降解映射、Pauli 变换以及含复数相位的真实恢复。浮点检验仅作代数复核。

---

# 附录 E　退极化量子容量的可降解扩展上界至少会高出 hashing 多少？

记 $p$ 为三个非恒等 Pauli 的总概率，$p_0=1-p$，$p_1=p_2=p_3=p/3$，$N_p$ 为物理信道。记 $U(N)$ 为所有可降解扩展容量的下确界，每个候选可使用任意有限维辅助空间。由联合扩展可加性，每个联合 $k$ 次使用的可降解扩展 $F_k$ 必有 $Q(F_k)/k\ge U(N_p)$。下文给出
$$
 \boxed{U(N_{.10})-R_h(.10)>0.009838938883816,\qquad
 U(N_{.10})>0.382347095222419.}
$$
这是**某类上界本身的下限**。它既不提供 $Q(N_p)$ 的新下界，也没有表明真实量子码能超过 hashing。在完全 less-noisy 但不可降解的扩展中，本证明所用的双份环境未必存在。

## 1. 由恢复定理得到边缘固定的二可扩态

把任一扩展的恢复作成等距，令 $Q$ 为物理输出，$T$ 为恢复余项，$E$ 为扩展环境。扩展的 Bob 可等价看成 $QT$，丢 $T$ 后得到 $N_p$。取全混合输入的标准纯化，得到纯态 $\psi_{RQTE}$，其中 $R$ 为输入参考，$D=ET$ 为原物理互补的环境。相干信息之差恰为
$$
 d=I_c(F,I/2)-R_h(p)=I(R:T\mid Q)_\psi=I(R:T\mid E)_\psi .
$$
第一式来自相干信息等于负条件熵，第二式来自纯态对偶。由于 $F$ 可降解，在 $QT$ 上实施其真实降解器得到 $E'$，保留 $RE$，便有 $\psi_{RE}=\psi_{RE'}$。这给 $RE$ 在环境侧的二可扩展，必要时交换平均。

对 $R,E,T$ 用 [Sutter、Tomamichel、Harrow, Corollary 3.7 及式 (29)](https://arxiv.org/pdf/1507.00303)。存在一条 CPTP 恢复 $\mathcal L:E\to D$ 使得
$$
 \mathcal L(\psi_E)=\psi_D,\qquad
 d\ge D_{\rm M}(\psi_{RD}\Vert\tau_{RD}),\qquad
 \tau_{RD}=({\rm id}_R\otimes\mathcal L)(\psi_{RE}).
$$
$D_{\rm M}$ 为对共同 POVM 取上确界的经典相对熵。对 $E,E'$ 各施同一 $\mathcal L$，故 $\tau$ 在 $D$ 侧仍有二可扩展，记作 $\Omega_{RDD'}$，并且 $\tau_D=\psi_D$ 精确成立。

由 Stinespring 唯一性，原物理互补在 $D$ 上只差一个等距。用其在输出支撑上的逆，并在支撑外补 CPTP 返回，就能把 $\psi,\tau,\Omega$ 的各个环境都回到四维 Pauli 标准表示。测量相对熵的数据处理保持上述下界方向。以下所有投影都在这个四维环境上算。$p=0$ 可直接用 $d\ge0$。

## 2. 整段 $0\le p\le0.10$ 的解析下限

取 Hermitian Pauli 代表 $P_a$。令 $V:\mathbb C^2\to R\otimes D$ 的矩阵元为
$$
 V_{(r,a),b}=\sqrt{p_a}(P_a)_{br},\qquad \Pi=VV^\dagger .
$$
由 $N_p$ 幺正混合，$V^\dagger V=I$。归一化的互补 Choi 态就是 $\psi_{RD}=\Pi/2$。用二元测试 $\{\Pi,I-\Pi\}$，可得
$$
 d\ge-\log_2\operatorname{Tr}(\Pi\tau)
 \ge -\log_2\frac{1+s(p)}2,\quad
 s(p)=\frac{1-4p/3+\sqrt{(1-2p/3)^2+4p(1-p)}}{2}.                  \tag{1}
$$
证明如下。令 $A=\Pi_{RD}\otimes I_{D'}$，$B=\Pi_{RD'}\otimes I_D$，按相同顺序排列。二可扩展性给
$$
 \operatorname{Tr}(\Pi\tau)=\operatorname{Tr}[(A+B)\Omega/2]
 \le(1+\|AB\|_\infty)/2 .
$$
事实上若 $A=UU^\dagger,B=WW^\dagger$ 为两个等距的像投影，$[U\ W]^\dagger[U\ W]$ 的两对角块是恒等，两非对角块为 $U^\dagger W$ 与其伴随，故最大特征值为 $1+\|U^\dagger W\|_\infty=1+\|AB\|_\infty$。本例中两个等距分别将 $V$ 嵌入 $RD$ 与 $RD'$，保留另一环境。重排指标后 $U^\dagger W$ 的 $(c,a)$ 块为 $\sqrt{p_a p_c}\,\overline{P_a P_c}$。左乘分块 $\overline P_c$、右乘分块 $\overline P_a$，即化为 $\chi(a,c)\sqrt{p_a p_c}I_2$。对应四维实矩阵在非零标签的和为零子空间上本征值 $2p/3$，余下二维块为
$$
 \begin{pmatrix}1-p&\sqrt{p(1-p)}\\\sqrt{p(1-p)}&-p/3\end{pmatrix}.
$$
在指定区间最大奇异值就是 (1) 的 $s(p)$，证毕。$p=.10$ 时该解析代价约为 $0.008602007464$ bit，$p\downarrow0$ 时为 $2p^2/(3\ln2)+O(p^3)$。

## 3. 试点的有理对偶测试

进一步使用 $\tau_D=\operatorname{diag}(p_0,p_1,p_2,p_3)$。为使投影完全实有理，选取错误代表 $U_a=I,X,iY,Z$。这只重定环境基矢相位。对实数 $t>0$ 令
$$
 V(t)_{(r,a),b}=\frac{(1,t,t,t)_a(U_a)_{br}}{\sqrt{1+3t^2}},\quad
 \Pi(t)=V(t)V(t)^\top,\quad C(t)=\Pi(-1/(3t)).
$$
$V(t)^\top V(-1/(3t))=0$，两个像正交。真实的 $\psi_{RD}$ 支撑在其直和内，对 $C(t)$ 的真实概率为
$$
 r=\frac{p+3(1-p)t^2-2t\sqrt{3p(1-p)}}{1+3t^2}.
$$
这是两个归一权重向量在二维平面上投影的平方，直接相乘也给出该式。取共同三元测量 $\{\Pi(t),C(t),I-\Pi(t)-C(t)\}$，为三个结果赋权 $(1,w,0)$，记 $W=\Pi(t)+w C(t)$。零权的结果在真实态上概率为零。将备择态的分布按这些权重归一化，用经典相对熵非负性可得
$$
 d\ge r\log_2 w-\log_2\operatorname{Tr}(W\tau).                  \tag{2}
$$
令 $J=|0\rangle\langle0|$ 为恒等错误投影。给定有理数 $\lambda$，构造 $RDD'$ 上的实对称矩阵
$$
 B=\tfrac12(W_{RD}+W_{RD'})
    +\lambda\left((1-p)I-\tfrac12(J_D+J_{D'})\right)
$$
（省略未写寄存器上的恒等）。二可扩与固定边缘保证 $\operatorname{Tr}(B\Omega)=\operatorname{Tr}(W\tau)$。取以下有理数，十进制写法均为精确输入，
$$
 t=0.1933712994,\quad w=0.000481673,\quad
 \lambda=0.100996763,\quad\beta=0.99318774039861 .
$$
精确验证器 用有理 Schur 补逐枢轴验收 $32\times32$ 矩阵 $\beta I-B\succ0$。于是 (2) 大于 $r\log_2 w-\log_2\beta$。用整数平方根给 $r$ 作上包络，取对数时把自变量缩至 $[1,2]$ 并用
$$
 0\le\ln x-2\sum_{j=0}^{41}\frac{z^{2j+1}}{2j+1}
 \le\frac{2z^{85}}{85(1-z^2)},\qquad z=(x-1)/(x+1).
$$
这些步骤给 $d>0.009838938883816$ bit。所有扩展满足 $Q(F)\ge I_c(F,I/2)$，且验证器给出的有理下界严格超过上述向下截断数，故取下确界后仍有题首的不等式。加上交接包的 hashing 下界 $0.372508156338603160$ 即得试点第二个数。

复核只需 Python 标准库，执行 python3 verify_floor.py，不要关闭断言。试探参数的数值优化及其全局最优性均不参与证明。

---

# 附录 F　整段比较与扩展路线的极限

在这里 $U_{\rm deg}(N)$ 表示使 $N$ 成为其输出后处理的全部有限维可降解信道中，量子容量的下确界。两篇扩展附录均以 $U$ 记它。完全相干信息记 $I_{\rm cc}$，在逐项正部附录中以 $U$ 记它。为避免混淆，本篇总写下标。

对 $0<p\le .10$ 有
$$
 R_h(p)\le Q(N_p)\le Q_{\rm ss}(N_p)\le I_{\rm cc}(N_p)
       < U_{\rm deg}(N_p).
$$
前三个不等式来自 hashing、允许对称旁信道辅助、以及正反切割公式中每个条件熵差至多为完全相干信息。下证最后一个严格不等式。由扩展下限式 (1)，其中的 $s=s(p)$ 满足 $s\le1$ 且 $(1-s)(s+4p/3)=4p^2/3$。所以
$$
 U_{\rm deg}(N_p)-R_h(p)\ge-\log_2((1+s)/2)
 \ge \frac{2p^2}{3\ln2(1+4p/3)}.
$$
当 $0<p\le .05$ 时，右边严格大于 $.90p^2$。令 $x=10p$，$L_0=1-\ln(2/15)>3$。由主证明式 (3)，
$$
 \frac{I_{\rm cc}-R_h}{p^2}
 \le 1.000344\,x(1-\ln x/L_0)^2 < .759.
$$
最后一步用 $x(1-\ln x/L_0)^2$ 在 $0<x\le1/2$ 上递增，代 $x=1/2$ 和 $\ln2<.694$。当 $.05\le p\le.10$ 时，扩展差额下界随 $p$ 递增，故大于 $.00225$，而完全相干信息超过 hashing 的部分小于 $.002051313$。两段合并即证。$p=0$ 时取恒等扩展，以上各量均为 1。

在试点还有更强的对偶测试。它给出 $U_{\rm deg}>0.382347095222419$，而 $I_{\rm cc}<0.374559468631865$，两类上界严格相差超过 $0.007787626590554$ bit。由联合扩展可加性，即使允许联合扩展覆盖任意多个信道并使用一个联合降解器，该下限仍逐位成立。这个比较只限制这种上界方法，不能推高物理信道的可达率。
