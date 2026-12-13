# 本轮结论：工具链已补齐数段，最终 tight rate 尚未闭合

本轮按照四路合作方案进行了两遍推导，并先检索了量子容量、非凸信息几何、经典 Gaussian 因子化、量子 Brascamp--Lieb、完全有界范数、量子统计散度与熵收缩等方向的一手文献。**最终单向 tight $\sup m/n$ 仍未证明；没有得到新的最优容量数值括区或解析公式。**

本轮最实质的收获有三类：一是对真实全块长通道建立无损谱正规形和全部支持方向的合法改进；二是把外部局部重优化推进到一类含纠缠核心的输入，并写出剩余的精确参考相关项；三是证明固定真实边缘的 BS 替换在**所有正率近最优输入**上都会留下线性误差，因而不能直接成为最终熵桥梁。后两项使“哪里还缺一条不等式”比之前更具体。

全文区分：本轮已证明、继承前提、条件性结论和未证目标。有限有理数证书只验证其明确编码的有限代数步骤；全参数、全块长结论还使用文中解析证明。交叉审查属于内部数学核查，不是外部同行评审；本报告不主张文献优先权。

## 对象和符号

所有信息量以 bit 计，$\log=\log_2$；$\ln$ 是自然对数。

| 符号 | 含义 |
|---|---|
| $p$ | 总非单位 Pauli 错误概率，非单个 Pauli 概率 |
| $A_n=M_{n,0}$ | 完整 $n$-spin singlet 重数空间 |
| $d_n=\mathrm{Cat}_{n/2}$ | $A_n$ 的维数 |
| $K_{n,p}$ | $\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}$ |
| $R,B,E$ | 完整纯化参考、Bob 输出、真实互补输出 |
| $\delta_K(\tau)$ | 目标泄漏 $I(R:E)$ |
| $t_K(\tau)$ | $2I_c(\tau,K)-S(\tau)=S(\tau)-2\delta_K(\tau)$ |
| $a_n$ | $\max_{\tau\in\mathcal D(A_n)}t_K(\tau)$ |
| $\widetilde a_n^{(2)}$ | 在 $A_n\otimes A_n$ 上的联合最优值 |
| $\mathcal G_n$ | $\widetilde a_n^{(2)}-2a_n$ |
| $L,d,\beta$ | 一般物理长度、输入维数、$(2p/3)^L$ |
| $\widehat I_{\rm marg}$ | 对固定真实边缘乘积定义的 BS 相关散度，非操作泄漏 |

噪声约定始终为
\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a.
\]
参数以一般可计算紧区间 $I\Subset(0,1/4)$ 为主；没有把 $p=1/5$ 或其他单点采样当成最终证明依据。局部物理长度为 $n$，联合物理长度为 $2n$，但联合输入域始终是 $A_n\otimes A_n$，不扩大为整个 $A_{2n}$。

由输出 $RBE$ 的纯性，
\[
\delta_K=S(\tau)+S(E)-S(B),\qquad
t_K=2S(B)-2S(E)-S(\tau).
\tag{O1}
\]
因此秩 $D$ 的平坦码 $\pi_P=P/D$ 有 $t=\log D-2\delta$。

继承已审查的操作归约给
\[
R(p)=\sup m/n=D_\to(\rho_p)=Q(\mathcal N_p)
=\lim a_n(p)/n.
\tag{O2}
\]
本轮保留这些历史归约为前提，没有重新声称核验所有原始论文中的完整证明。此前已知 $\mathcal G_n/n\to0$，真正缺的是有效收敛尺度及最终可计算尾界。

## 第一项正面成果：任意输入可无损排除极小谱分量

先取一般物理等距嵌入 $V:\mathbb C^d\to(\mathbb C^2)^{\otimes L}$，$K=\mathcal N_p^{\otimes L}\operatorname{Ad}_V$。真实全部 Pauli Kraus 为
\[
F_\mu=\sqrt{w_\mu}U_\mu V,\qquad
w_\mu=(1-p)^{L-|\mu|}(p/3)^{|\mu|}.
\]

全 reset 项给完全正序
\[
K\ge_{\rm CP}(4p/3)^L\,[X\mapsto\operatorname{Tr}(X)I/2^L],
\]
故所有 Bob 输出均满足
\[
K(\sigma)\ge\beta I,\qquad \beta=(2p/3)^L.
\tag{O3}
\]

设 $\tau=(1-\lambda)\sigma+\lambda v$，其中 $v$ 为 $\tau$ 的一个特征向量投影，$\sigma v=0$。对这项实际无旗标混合，精确熵式为
\[
t(\tau)=(1-\lambda)t(\sigma)+2\chi_B-2\chi_E-h_2(\lambda).
\]
纯输入 $v$ 的得分为零。由 Donald 恒等式及 (O3)，
\[
\chi_B=\lambda D(Kv\Vert K\sigma)-D(K\tau\Vert K\sigma)
\le\lambda\log(1/\beta),\qquad \chi_E\ge0.
\]
所以
\[
\boxed{
(1-\lambda)\,[t(\sigma)-t(\tau)]
\ge h_2(\lambda)+\lambda t(\tau)-2\lambda\log(1/\beta).
}
\tag{O4}
\]
若 $t(\tau)\ge0$、$0<\lambda\le\beta^2$，右侧严格为正。逐个删除这类分量、重新归一化，至多 $d-1$ 次便终止；负得分输入可先由纯态零基线支付。得到
\[
\boxed{
t(\tau^\sharp)\ge\max\{t(\tau),0\},\qquad
\lambda_{\min}^+(\tau^\sharp)>\beta^2.
}
\tag{O5}
\]

真实互补通道还能写成
\[
K^c(X)=M(X\otimes I_B)M^\dagger,\quad
M_{\mu,(a,b)}=(F_\mu)_{ba},
\quad M^\dagger M\ge\beta I,\quad
\operatorname{Tr}_B(M^\dagger M)=I.
\tag{O6}
\]
因此
\[
\operatorname{rank}K^c(\tau)=2^L\operatorname{rank}\tau,\qquad
\lambda_{\min}^+(K^c\tau)\ge\beta\lambda_{\min}^+(\tau).
\tag{O7}
\]
清理后的非零环境谱大于 $\beta^3$。所有支持、对数和微分的对象因此有明确边界。

精确谱选择是数学规则，不假设任意可计算实数的相等关系可判定。熵附录给了带缓冲的可计算实现：任意声明损失 $\zeta>0$ 下，输入／环境地板分别为 $\beta^2/4,\beta^3/4$，得分损失至多 $\zeta$。

**对大命题的意义和局限。** 不再需要未知的极小正特征值作为分析常数；但 $\beta$ 随长度指数小。所有平坦码本来就满足更强的 $1/D\ge2^{-L}>\beta^2$，所以这项正规形没有排除最终最困难的高秩平坦码，更没有直接给 $\mathcal G_n$ 次线性界。

## 第二项成果：合法改进及全部支持方向的最优性条件

在 $\operatorname{supp}\tau=P$ 上定义
\[
G_\tau=P[\log\tau-2K^*\log K\tau+2(K^c)^*\log K^c\tau]P.
\]
取
\[
T(\tau)=
\frac{2^{\log\tau+G_\tau}}
     {\operatorname{Tr}_P2^{\log\tau+G_\tau}}.
\]
精确相对熵展开和数据处理给
\[
\begin{aligned}
t(T)-t(\tau)
={}&D(\tau\Vert T)\\
&+2[D(T\Vert\tau)-D(KT\Vert K\tau)+D(K^cT\Vert K^c\tau)]\\
\ge{}&D(\tau\Vert T).
\end{aligned}
\tag{O8}
\]
因此共同方案中的“存在实际有限改进量 $V$”这一半已经有显式实现。必要时先用 $x=(1-\lambda)\tau+\lambda I/d$ 处理全秩，其损失至多
\[
4\lambda\log d+3h_2(\lambda).
\]
联合域取 $\lambda=(n+1)^{-3}$ 时，损失不超过 $17/(n+1)^2$。

主控进一步处理了改变支持取向的方向。令
\[
H_\tau=-2K^*\log_2 B+2(K^c)^*(\log_EE),
\]
其中环境对数在实际支持上取值、在核上延拓为零。设
\[
\Gamma(\tau)=\|i[\tau,H_\tau]\|_1,\qquad
\mathsf L_{L,p}
=8\left[4\log_2(1/\beta)+
\frac{\beta^{-1}+\beta^{-3}}{\ln2}\right].
\]
对满足 (O5) 的状态，可以明确选择一个输入酉旋转 $\mathfrak U$，使
\[
\boxed{
t(\mathfrak U\tau)-t(\tau)\ge\frac{\Gamma(\tau)^2}{2\mathsf L_{L,p}}.
}
\tag{O9}
\]
证明使用环境非零谱的固定维 Gram，而非在移动支持之间写可能无限大的相对熵。迹保持条件消去了额外的输入／输出维数因子。数值实现还可用连续正则化代替精确 $\operatorname{sign}$。

所以精确全局最大点 $\tau_*$ 必须满足
\[
\boxed{
[\tau_*,H_{\tau_*}]=0,\qquad
\log_2\tau_*+P H_{\tau_*}P=t(\tau_*)P.
}
\tag{O10}
\]
等价地，$P$ 为 $H_{\tau_*}$ 的不变子空间，且
\[
\tau_*=
\frac{P2^{-H_{\tau_*}}P}{\operatorname{Tr}(P2^{-H_{\tau_*}})}.
\]
完整 Pauli 对展开见主控 (R14)，保留输入相关的环境对数系数。

**不能推出的结论。** 平稳性不是全局最优。本轮在实际 $n=4m$ 的完整 singlet 中构造了
$\omega_m=I_{A_4^{\otimes m}}/2^m$。对整个 $0<p\le1/4096$，
\[
31m/32<t(\omega_m)\le m,\qquad
a_n-t(\omega_m)>31m/32-1.
\tag{O11}
\]
它同时满足支持内镜像固定条件和 $\Gamma=0$，却有线性次优间隙；谱清理也不会改变它。外部输入 $\Omega_n$ 已能支付这一族，因此它没有反驳最终补偿命题。它严格反驳把两个小残差直接当作全局最优证书的做法。

## 本轮最直接触及近最优类别的结论：BS 替换有线性误差

这是从量子统计散度文献获得、并对实际通道直接推导的结构。定义 maximal $f$-divergence
\[
\widehat D_f(\rho\Vert\sigma)
=\operatorname{Tr}\sigma f(\sigma^{-1/2}\rho\sigma^{-1/2}),
\]
逆取在支持上；$f(x)=x\log_2x$ 给 BS 相对熵。它与目标 Umegaki 相对熵不是同一个量。

由 (O6)，对任意量子参考和支持相容的两态，实际互补通道满足
\[
\boxed{
\widehat D_f((\operatorname{id}\otimes K^c)\rho
\Vert(\operatorname{id}\otimes K^c)\sigma)
=\widehat D_f(\rho\Vert\sigma),\qquad p>0.
}
\tag{O12}
\]
一个关键步骤是：
\[
V_\sigma=(K^c\sigma)^{-1/2}M(\sqrt\sigma\otimes I)
\]
在相关支持之间是酉；相对算子经它变成
$(\sigma^{-1/2}\rho\sigma^{-1/2})\otimes I$。最后用
$\operatorname{Tr}_BM^\dagger M=I$ 消去辅助因子。这是一个完整参考结论，不是标量收缩或无参考近似。

对 $\tau$ 的完整纯化，定义**固定真实边缘乘积**的 BS 相关量
\[
\widehat I_{\rm marg}(R:E)
=\widehat D(\rho_{RE}\Vert\rho_R\otimes\rho_E).
\]
由 (O12) 及秩一输入算子的唯一非零相对特征值，
\[
\boxed{
\widehat I_{\rm marg}(R:E)=
\log_2\sum_{\lambda_i(\tau)>0}\lambda_i(\tau)^{-1}.
}
\tag{O13}
\]
平坦秩 $D$ 时，它对所有 $p>0$ 都等于 $2\log D$。Jensen 不等式给
$\widehat I_{\rm marg}\ge2S(\tau)$，因此
\[
\boxed{
\widehat I_{\rm marg}(R:E)-I(R:E)
\ge\frac{3S(\tau)+t(\tau)}2
\ge2t(\tau).
}
\tag{O14}
\]
若已知某实际块长的最优值 $a_L\ge cL$，则**每个** $\varepsilon$ 近最优输入均满足
\[
\widehat I_{\rm marg}-I(R:E)\ge2cL-2\varepsilon.
\tag{O15}
\]
熵附录在整个 $p\in[1/8192,1/4096]$ 上用实际六-spin 输入给出
$a_{6m}>61m/64$，使上述线性障碍具有明确全块长常数。

这比一个低得分反例更强：近最优性不能让这种替换误差变小。它排除的是把该固定真实边缘的 BS 量（以及这里同值的 $D_{\max}$ 量）以 $o(n)$ 误差替换操作泄漏的路线；不排除优化比较态的其他 Rényi 量、sandwiched 工具或真正保留 BKM 权重的方法。RLD 是局部二次型，其与 BKM 的差在下一节被明确保留，不能概括成排除全部 RLD 工具。也不能由 maximal divergence 守恒推断 Eve 能确定性恢复输入。

## 真实熵级核已经写出，但尚未获得所需不等式

对一个 $D$ 维码的平坦输入，令 $J=M^\dagger M=\sum_i h_i\Pi_i$ 为该码的实际加权 Gram，$X=\Delta\otimes I_B$，$\Delta$ 为逻辑无迹 Hermitian 变化。定义自然对数 BKM 形式 $g$，则
\[
Q_E=g_E^{\rm RLD}-g_E^{\rm BKM}
=D\sum_{i,j}k(h_i,h_j)\|\Pi_iX\Pi_j\|_2^2,
\]
\[
k(a,b)=\frac{a+b}{2}-ab\frac{\ln a-\ln b}{a-b}
=(a-b)^2\int_0^1\frac{s(1-s)}{(1-s)a+sb}\,ds.
\tag{O16}
\]
这是全阶、保留对数谱权重的交换子核。它不是把 HS 衰减指数当作熵收缩指数。真实目标曲率恰为
\[
\boxed{\ln2\,t''=3g_A-2g_B-2Q_E.}
\tag{O17}
\]
若平坦输入是其支持上的局部最大点，必要地
$Q_E\ge\tfrac32g_A-g_B\ge\tfrac12g_A$。

更进一步，令 $\pi=I_D/D$、$\Delta=\rho-\pi$、$\tau_s=\pi+s\Delta$，则
\[
D(\rho\Vert\pi)-D(K^c\rho\Vert K^c\pi)
=\frac1{\ln2}\int_0^1(1-s)
 Q_{K^c\tau_s}(K^c\Delta)\,ds.
\tag{O18}
\]
这给出了函数—算子框架中应处理的真实非交换熵缺陷。但 (O16)--(O18) 目前是精确字典及必要条件；没有证明其与外部局部比较相接的有效上界。把它们算得更精确，并不自动降低 $\mathcal G_n$。

## 第三项正面成果：含量子核心的外部局部比较

考虑可明确给出以下表示的输入：
\[
\tau=(U_1\otimes U_2)
(\omega_{C_1C_2}\otimes\sigma_{D_1}\otimes\sigma_{D_2})
(U_1\otimes U_2)^\dagger,
\tag{O19}
\]
其中 $U_i$ 是任意合法局部输入等距编码，允许混合核心与数据。$\omega$ 可含纠缠；不假设信道在编码后分离为核心和数据通道。

把 $\omega_{C_i}$ 的谱纯态分量与同一个 $\sigma_{D_i}$ 经 $U_i$ 编码，得到显式有限局部候选列表。选较好者作为 $\xi_i$，得分和为 $u=t(\xi_1)+t(\xi_2)$。设 $R_i$ 是独立数据的纯化，$R_0$ 是混态核心的额外参考。C 完整推导了
\[
\boxed{
t_{12}(\tau)-u\le2(\Lambda-c_1-c_2)+J_0,
}
\tag{O20}
\]
\[
\Lambda=I(R_1B_1:R_2B_2)-I(B_1:B_2),\quad
c_i=I(J_i:R_i|B_i)\ge0,
\]
\[
J_0=-2S(R_0|R_1R_2B_1B_2)-S(\omega).
\]
$c_i$ 是确实能由局部候选选择获得的增益；$J_i$ 只作数学标签，没有免费发给 Bob。$J_0$ 保留完整参考，不能删掉。

纯核心时 $J_0=0$，若 Schmidt 秩为 $\chi$，有
\[
t_{12}(\tau)\le u+4\log_2\chi.
\tag{O21}
\]
若核心仅是与数据通道分离的纯纠缠旁观因子，则
$\Lambda=c_i=0$，可以零余项支付，即使输入距离所有可分态接近一。这比要求原输入近似 CQ 更合适。

对近似表示，额外的迹距离 $\delta\le1/2$ 及有限列表选择误差 $\zeta$ 给
\[
t_{12}(\tau)\le u+4\log\chi+14n\delta+5h_2(\delta)+\zeta.
\tag{O22}
\]
需要回到平坦 exact-KL 局部码时，再支付已知 $O(\sqrt n)$ 正规形代价。

**覆盖缺口。** 一般混态不一定有受控纯核心表示；若把整个 $\tau$ 都塞进混态核心，(O20) 只变成 $t\le t$。目前没有证明每个尚未支付的绝对近最优输入都能以小代价归入 (O19)，也没有证明其精确残项由同一个合法改进量 $V$ 控制。

### 一个跨领域基准：退化性也不够

C 给出擦除通道的严格基准。令局部通道为 $K=\mathcal E_e^{\otimes2}$。对任意两-qubit 输入，
\[
I_c(\sigma,K)=(1-2e)S(\sigma),\qquad
\max_\sigma t_K(\sigma)=0,\quad e\ge1/4.
\]
然而在四次使用中，纯纠缠核心、一个独立混态数据及局部 CNOT 编码得到
\[
t_{K\otimes K}=1-2e-6e^2+4e^3
\ge2261/15625>0,\quad e\in[1/4,13/50].
\tag{O23}
\]
这段区间的通道是 degradable，普通 coherent information 的已知可加性没有消去本题额外的 $-S$ 项。证明包含全部擦除分支、精确边缘谱和有理数证书。它是原领域外的范围检验，**不是实际退极化 singlet 问题的反例，也不是渐近线性增益声明**。

## 这对最终 tight bound 究竟意味着什么

| 环节 | 本轮状态 | 对最终证明的作用 |
|---|---|---|
| 支持、极小正谱、真实环境对数 | 已闭合明确正规形与有效缓冲 | 技术误差可显式支付 |
| 支持内、支持取向的有限合法改进 | 已闭合 | 提供近最优性的必要约束 |
| 小残差推出全局近最优 | 已有实际反例 | 不能单独作主桥梁 |
| BS 以次线性误差替换 Umegaki | 已在正率近最优类别上排除 | 真实 BKM／非交换缺陷必须保留 |
| 含量子核心的外部局部比较 | 类定理已闭合 | 留下明确的 $\Lambda-c_1-c_2,J_0$ |
| 所有未支付近最优输入的覆盖及补偿 | 未闭合 | 当前核心难点 |
| 实际 fusion 的有效累计余项 | 未闭合 | 决定能否得到最终可计算括区 |
| 匹配解析可达率与 converse | 未闭合 | 决定解析 tight 公式 |

核心尚未证明的式子仍是
\[
t_{12}(\tau)-u(\tau)\le C_nV(\tau)+r_n(p).
\tag{O24}
\]
我们现在有真实构造的 $V$，也对受控核心类有真实构造的 $u$。缺的是把两者在**全部尚未支付的潜在最优输入**上接起来，而不是再补一个记号整理。

若此式成立，对 $\varepsilon_n$ 近最优输入便给
\[
\mathcal G_n\le r_n+(C_n+1)\varepsilon_n.
\]
技术精度、缓冲等可选择为总误差 $(n+1)^{-2}$；沿真实 fusion 路径的累计成本已证明不超过 $3/N^3$。但真正的 $r_n$ 仍须满足
\[
\sup_{p\in I}\sup_{\text{实际 fusion 路径}}
\sum_i\frac{r_{m(L_i)}(p)}{L_i}\longrightarrow0
\quad\text{有效}.
\tag{O25}
\]
只有取得它，才能把已有下界层级闭合为同一单向容量的有效上括区。主控附录给出全部常数；C 还证明受控核心覆盖若成立会带来显式 $O(N^{-1/2})$ 尾，且明确标为条件性结论。

## 下一轮应真正集中在哪个命题

更合适的 focus 是：**利用实际对数加权压缩，在自洽平稳支持上证明外部局部补偿；若先做核心表示，则必须同时支付其覆盖成本。** (O10) 已给该平稳类的精确定义，(O16)--(O18) 给正确熵核，(O20) 给可用的局部比较机制。

四路后续任务应接在同一个对象上：

| 分支 | 直接任务 | 可验收交付 |
|---|---|---|
| 支持与有限重编码 | 对未被基线支付的平稳支持选择乘积终点 | 有符号有限熵代价界，不能只有初始梯度 |
| 全阶熵核 | 比较真实 BKM／RLD 差与局部选择增益 | 保留广延非交换缺陷、可进入 (O24) 的不等式 |
| 外部局部编码 | 控制核心残项或构造付费正规形 | 合法比较态、覆盖范围和显式总成本 |
| 独立审查 | 检查最大点覆盖与实际域、参考、误差 | 严格反例／证明和 fusion 累计检查 |

本轮没有理由放弃函数—表示—算子框架；需要把它从精确表示推进为**带正确熵权重的有限比较定理**。CV 化若只保留集体自旋、丢弃全部置换重数，会把实际通道变成输入无关的常值通道；主控另给了精确检验及其操作误差下界。保留重数、量子参考和对数权重是必要要求，形式上出现 Gaussian 或群卷积还不足以证明 (O24)。

## 验证与完整推导的位置

本报告随后按 B（谱与真实熵结构）、B 第二遍（近最优 BS 障碍及完整交换子核）、主控（支持旋转）、A（合法更新与有限重编码）、C（局部比较与量子核心）、D（反例与独立审查）、主控（尾界与跨领域范围）收录完整证明。

源码包包含三个标准库有理数证书：实际 $K_4$ 的加权 BKM 曲率、实际四-spin 交换与 Casimir、擦除基准。另含一个明确标为 NumPy 诊断的复数非交换输入检查，用于核对真实 Gram 的转置约定、完整参考 BS 值与对数核；它不承担全参数证明。独立重放脚本及审查记录一并保留，历史第十二轮包完整附入以恢复前提。



\clearpage

# B: lossless spectral pruning and the true mixed-state entropy geometry

**Status.** This branch proves a constructive, score-preserving restriction of the mixed-state optimization to states with an explicit positive spectral floor on their own support. It also supplies the actual complement factorization and the full-reference mixed-state Pauli dictionary needed to differentiate the score. The floor is exponentially small in physical block length. Flat hard codes already satisfy a much stronger floor. No effective sublinear bound on the optimized joint advantage is established, and the final tight rate remains open.

All logarithms in information quantities are base two. The notation \(\ln\) denotes the natural logarithm. The arguments below apply to any physical isometry \(W:A\to (\mathbb C^2)^{\otimes L}\), hence in particular to the complete local singlet isometry \(V_n\) with \(L=n\), and to \(V_n\otimes V_n\) with \(L=2n\). The joint input remains \(A_n\otimes A_n\); we never enlarge it to the full singlet space on \(2n\) sites.

## Literature first and exact scope

The primary-source search covered quantum less-noisy orders, entropy contraction, nonconvex wiretap optimization, and quantum mirror/Arimoto--Blahut methods. Its usable conclusion is a separation of hypotheses, not an imported additivity theorem.

* Hirche--Rouze--Franca, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, arXiv:2011.05949v4, Sections 2--4 and 6.2: ordinary, complete and fully quantum information orders are distinct; a reference-sensitive order cannot be inferred from a scalar contraction coefficient. URL: https://arxiv.org/html/2011.05949v4 .
* Gao--Zhao, *Tight Entropy Contraction of Generalized Quantum Depolarization*, arXiv:2608.19685v1, Section 3.4, Corollary 3.10: complete reset-relative entropy is controlled by the complete conditional-expectation index. Its reference is a conditional expectation of the same state. It does not give the signed Bob/environment comparison required here. URL: https://arxiv.org/html/2608.19685v1 .
* Salek--Hayashi, *Relative-Entropy Geometry and Convergence in Nonconvex Wiretap Optimization*, arXiv:2610.18785v1, Theorem 2.3, Example 2.5 and Sections 3--4: relative-entropy descent can be monotone and converge to support-face stationarity; global convergence requires additional structure. URL: https://arxiv.org/html/2610.18785v1 .
* Liu--Hayashi, *Conditions for Global Optimality in Quantum Arimoto--Blahut Algorithms*, arXiv:2609.09731v1, Theorems 12, 15--16: the stated global-optimality/error certificates assume a convex differentiable objective. Applying them to the negative of our generally nonconcave score would require an additional theorem. URL: https://arxiv.org/html/2609.09731v1 .

The matrix identities and pruning theorem below are derived in full. We make no priority claim for basic channel/Choi or entropy-mixture identities. The contribution to this project is their combined, lossless optimizer normal form for the actual channel, together with its precise limitations.

## Physical channel, positive output floor, and actual complement

Write \(d_B=2^L\), \(d_A=\dim A\). Let \(P\) range over all Hermitian phase-free Pauli words and put

\[
w_P=(1-p)^{L-|P|}(p/3)^{|P|},\qquad
F_P=\sqrt{w_P}\,PW,
\qquad 0<p\le1/4.
\tag{B1}
\]

Thus \(K(X)=\sum_P F_PXF_P^\dagger\). Fix the genuine Pauli Stinespring isometry

\[
U_K|a\rangle=\sum_{P,b}F_P(b,a)|b\rangle_B|P\rangle_E,
\qquad
K^c(X)_{PQ}=\operatorname{Tr}(F_PXF_Q^\dagger).
\tag{B2}
\]

No error label is supplied to Bob. An environment processing below is used only for data processing inequalities.

Set

\[
q=4p/3,\qquad \eta=1-q,\qquad
\beta=\beta_{L,p}=(2p/3)^L=q^L/d_B.
\tag{B3}
\]

Since \(\mathcal N_p=\eta\operatorname{id}+q\mathcal R\), where \(\mathcal R(X)=\operatorname{Tr}(X)I_2/2\), the all-reset term in the tensor expansion gives the CP inequality

\[
K\succeq_{\rm CP}q^L\bigl[X\mapsto\operatorname{Tr}(X)I_B/d_B\bigr].
\tag{B4}
\]

Consequently every state \(\tau\) obeys

\[
\boxed{K(\tau)\succeq\beta I_B.}
\tag{B5}
\]

This is uniform over all legal input orientations, all ranks and all references. On a compact \(I=[p_-,p_+]\subset(0,1/4)\), use the smaller common constant \(\beta_I=(2p_-/3)^L\).

Define a rectangular matrix \(M:A\otimes B\to E\) by

\[
M_{P,(a,b)}=F_P(b,a).
\tag{B6}
\]

Direct entrywise multiplication yields

\[
\boxed{K^c(\tau)=M(\tau\otimes I_B)M^\dagger.}
\tag{B7}
\]

Indeed its \((P,Q)\) entry is
\(\sum_{a,c,b}F_P(b,a)\tau_{ac}\overline{F_Q(b,c)}
=\operatorname{Tr}(F_P\tau F_Q^\dagger)\).
There is **no transpose on \(\tau\)** in convention (B6). With a different vectorization one may move transposes to \(M\), but they must move consistently. Let \(J_K\) denote the unnormalized Choi matrix in the basis \(|a\rangle_A|b\rangle_B\). Then

\[
M^\dagger M=J_K^T\succeq\beta I_{A\otimes B}.
\tag{B8}
\]

Trace preservation also gives the exact Choi marginal

\[
\operatorname{Tr}_B(M^\dagger M)=I_A.
\tag{B8a}
\]

This identity is useful when rotating the support: it avoids spurious input/output dimension factors in the trace-norm derivatives of the nonzero environment Gram matrix. For example, if \(\tau_\theta=U_\theta W_0sW_0^\dagger U_\theta^\dagger\), \(U_\theta=e^{i\theta Z}\), set \(A_\theta=(U_\theta W_0\sqrt s)\otimes I_B\) and \(Y_\theta=(M^\dagger M)^{1/2}A_\theta\). Then

\[
\|Y_\theta\|_2^2=1,\quad
\|Y_\theta'\|_2^2=\operatorname{Tr}(\tau_\theta Z^2)\le\|Z\|_\infty^2,
\quad
\|Y_\theta''\|_2^2=\operatorname{Tr}(\tau_\theta Z^4)\le\|Z\|_\infty^4.
\tag{B8b}
\]

Consequently, for \(F_\theta=Y_\theta^\dagger Y_\theta\),
\(\|F_\theta'\|_1\le2\|Z\|_\infty\) and
\(\|F_\theta''\|_1\le4\|Z\|_\infty^2\).
The root's orientation-improvement theorem uses this bound; its score curvature remains exponential through the spectral floor \(\beta^3\).

One may derive (B8) either from (B4), or directly from the Pauli frame. Since \(w_P\ge(p/3)^L\),

\[
\begin{aligned}
\sum_Pw_P\left|\sum_{a,b}F_P(b,a)z_{ab}/\sqrt{w_P}\right|^2
&\ge(p/3)^L
\sum_P\left|\sum_{a,b}(PW)_{ba}z_{ab}\right|^2\\
&=(p/3)^Ld_B\sum_{a,b}|z_{ab}|^2
=\beta\|z\|_2^2.
\end{aligned}
\tag{B9}
\]

The frame identity follows from
\(\sum_P\overline{P_{bj}}P_{d\ell}=d_B\delta_{bd}\delta_{j\ell}\)
and \(W^\dagger W=I_A\).

**Support and spectral lemma.** If \(S=\operatorname{supp}\tau\) has rank \(r\), then

\[
\operatorname{supp}K^c(\tau)=M(S\otimes B),\qquad
\operatorname{rank}K^c(\tau)=d_Br,
\tag{B10}
\]

\[
\boxed{\lambda_{\min}^{+}(K^c\tau)
\ge\beta\lambda_{\min}^{+}(\tau).}
\tag{B11}
\]

To prove this, \(M\) is injective by (B8). The nonzero eigenvalues of
\(M(\tau\otimes I)M^\dagger\) equal those of
\((\sqrt\tau\otimes I)M^\dagger M(\sqrt\tau\otimes I)\), restricted to \(S\otimes B\). The latter is bounded below by \(\beta(\tau\otimes I)\). This proves rank and the stated floor. In particular all true-environment logarithms on a fixed input face have a fixed, explicitly identified support.

## Lossless spectral pruning of arbitrary mixed inputs

Define

\[
t(\tau)=2S(K\tau)-2S(K^c\tau)-S(\tau).
\tag{B12}
\]

For a pure input \(v=|v\rangle\langle v|\), the outputs \(K(v)\) and \(K^c(v)\) have equal entropy, hence \(t(v)=0\).

**Theorem B1 (constructive lossless pruning).** For every input state \(\tau\), there is an explicitly defined input \(\tau^\#\) in the same legal Hilbert space such that

\[
\boxed{t(\tau^\#)\ge\max\{t(\tau),0\},\qquad
\lambda_{\min}^+(\tau^\#)>\beta^2.}
\tag{B13}
\]

The construction makes at most \(d_A-1\) one-eigenvector removals after a possible replacement of a negative-score input by a pure state. It uses no maximization oracle, no smoothing and no mixture flag. Its dependence on \(p\) is explicit. The same theorem holds uniformly over \(p\in I\) with \(\beta_I\).

**Proof.** If \(t(\tau)<0\), choose a pure state. Otherwise let \(\lambda\in(0,1)\) be a positive eigenvalue with eigenvector \(v\), and put

\[
\sigma=\frac{\tau-\lambda v}{1-\lambda},\qquad
\tau=(1-\lambda)\sigma+\lambda v,
\qquad \sigma v=0.
\tag{B14}
\]

For \(X=A,B,E\), let \(\chi_X\) be the Holevo information of this two-element, **unflagged** mixture after the indicated channel. The entropy identity gives exactly

\[
t(\tau)=(1-\lambda)t(\sigma)+\lambda t(v)
 +2\chi_B-2\chi_E-\chi_A.
\tag{B15}
\]

Since the input summands have orthogonal supports, \(\chi_A=h_2(\lambda)\). Also \(\chi_E\ge0\). Write \(B_v=K(v)\), \(B_\sigma=K(\sigma)\), \(B_\tau=(1-\lambda)B_\sigma+\lambda B_v\). Expanding relative entropies yields

\[
\chi_B=\lambda D(B_v\Vert B_\sigma)
 -D(B_\tau\Vert B_\sigma)
\le\lambda D(B_v\Vert B_\sigma)
\le\lambda\log(1/\beta).
\tag{B16}
\]

The last step uses \(B_\sigma\succeq\beta I\),
\(\operatorname{Tr}B_v\log B_v\le0\), and
\(-\operatorname{Tr}B_v\log B_\sigma\le\log(1/\beta)\).
Substituting \(t(v)=0\) into (B15) therefore proves the quantitative improvement

\[
\boxed{(1-\lambda)[t(\sigma)-t(\tau)]
\ge h_2(\lambda)+\lambda t(\tau)
 -2\lambda\log(1/\beta).}
\tag{B17}
\]

For \(0<\lambda<1\),
\(h_2(\lambda)>\lambda\log(1/\lambda)\). Thus whenever

\[
\lambda\le 2^{t(\tau)}\beta^2,
\tag{B18}
\]

the right side of (B17) is strictly positive. In particular, \(t(\tau)\ge0\) and \(\lambda\le\beta^2\) suffice. Remove a smallest eigenvalue whenever it violates the final strict floor. Every removal decreases rank by one, preserves the legal Hilbert space and strictly increases score. After finitely many steps, every remaining positive eigenvalue exceeds \(\beta^2\). This proves (B13). QED.

It follows immediately from (B5), (B11) and (B13) that the pruned state has

\[
K(\tau^\#)\succeq\beta I_B,\qquad
\lambda_{\min}^+(K^c\tau^\#)>\beta^3.
\tag{B19}
\]

The construction changes the support; it does not make the state full rank on the entire input space. In particular it does not evade the support-expansion barrier established by branch A.

**Effective implementation caveat and buffered variant.** The exact spectral rule in Theorem B1 is a mathematical construction. Exact sign or eigenvalue-equality decisions for arbitrary computable-real matrices are not uniformly decidable. Thus the lossless theorem is not a claim of an exactly branching, uniformly terminating numerical algorithm on such input descriptions.

There is a uniformly computable version with arbitrarily small declared loss. Fix a computable \(0<\zeta\le1/2\) and computable \(p,W,\tau\). Compute \(t(\tau)\) within additive \(\zeta\), and select either \(\tau\) or a fixed pure state according to which has the higher approximate score. The selected \(\rho\) satisfies

\[
t(\rho)\ge\max\{t(\tau),0\}-\zeta,
\qquad t(\rho)\ge-\zeta.
\tag{B19a}
\]

Choose a rational \(c\) strictly between \(\beta^2/4\) and \(\beta^2/2\), certified to be separated from the spectrum of \(\rho\). Such a choice is effective: enumerate rational candidates and eigenvalue-approximation precisions until a positive separation from all finitely many eigenvalues is certified. Some rational candidate is separated, so the search terminates. The spectral projection \(Q=1_{(c,1]}(\rho)\) is then computable without deciding whether any eigenvalue below \(c\) is exactly zero. Define

\[
\rho^\flat=\frac{Q\rho Q}{\operatorname{Tr}(Q\rho)}.
\tag{B19b}
\]

It has positive eigenvalues strictly above \(\beta^2/4\). We claim that the simultaneous removal does not decrease score. Let \(\alpha\) be the original mass below \(c\). Since \(d_A\le2^L\) and \(\beta^2\le36^{-L}\),

\[
\alpha\le d_Ac<\frac12(1/18)^L\le1/36.
\tag{B19c}
\]

In a mathematical sequence removing those eigencomponents one at a time, each current normalized removed eigenvalue is bounded by

\[
\frac{\beta^2/2}{1-\alpha}
\le\frac{18}{35}\beta^2
<2^{-1/2}\beta^2\le2^{-\zeta}\beta^2.
\tag{B19d}
\]

The strict scalar comparison follows by squaring: \(2\cdot18^2<35^2\). Starting with \(t(\rho)\ge-\zeta\), (B17)--(B18) therefore show that every removal increases score; the score lower bound persists. The final state is precisely (B19b), independently of a basis choice in degenerate eigenspaces. The eigenvectors in this proof need not be computed. The largest original eigenvalue is at least \(1/d_A>c\), so normalization is nonzero. Consequently

\[
\boxed{t(\rho^\flat)\ge\max\{t(\tau),0\}-\zeta,
\quad \lambda_{\min}^+(\rho^\flat)>\beta^2/4,
\quad\lambda_{\min}^+(K^c\rho^\flat)>\beta^3/4.}
\tag{B19e}
\]

There is no claim of efficient runtime. The exact optimizer normal form below remains lossless and uses the mathematical theorem; a numerical implementation must retain its declared \(\zeta\) and the buffered floors.

### Exact global optimizers satisfy a slightly stronger floor

An exact global maximizer exists by finite-dimensional compactness and entropy continuity. Its score is nonnegative because pure states have score zero. If \(\tau_*\) had a positive eigenvalue satisfying (B18), its removal would strictly improve score, a contradiction. Hence

\[
\boxed{\lambda_{\min}^+(\tau_*)>
2^{t(\tau_*)}\beta^2,\qquad
\lambda_{\min}^+(K^c\tau_*)>
2^{t(\tau_*)}\beta^3.}
\tag{B20}
\]

A weaker non-strict version follows independently from face stationarity. All logarithms are compressed to \(S=\operatorname{supp}\tau_*\) and \(M(S\otimes B)\). With

\[
G_{\tau_*}=\log\tau_*-2K^*(\log K\tau_*)
 +2(K^c)^*(\log K^c\tau_*),
\tag{B21}
\]

stationarity on trace-zero perturbations in \(S\) gives
\(\Pi_SG_{\tau_*}\Pi_S=t(\tau_*)\Pi_S\). For a positive eigenpair \((\lambda,v)\),

\[
\begin{aligned}
t(\tau_*)&=\log\lambda-2\operatorname{Tr}K(v)\log K\tau_*
 +2\operatorname{Tr}K^c(v)\log K^c\tau_*\\
&\le\log\lambda+2\log(1/\beta),
\end{aligned}
\tag{B22}
\]

because \(\log K^c\tau_*\preceq0\). The environment support of \(K^c(v)\) is contained in that of \(K^c\tau_*\), by (B10). Thus no undefined log-null term occurs. The scalar stationarity multiplier is exactly \(t(\tau_*)\), since \(\operatorname{Tr}\tau_*G_{\tau_*}=t(\tau_*)\).

### A nonvacuous actual positive-score family, on a whole interval

Take the actual six-site singlet channel \(K_{6,p}\); its input dimension is \(\mathrm{Cat}_3=5\). Choose any three orthonormal singlet basis vectors \(v_1,v_2,v_3\), set

\[
\lambda=2^{-200},\qquad
\sigma=(v_1+v_2)/2,\qquad
\tau=(1-\lambda)\sigma+\lambda v_3,
\qquad I=[1/8192,1/4096].
\tag{B23}
\]

Here \(v_i\) denotes its rank-one projection. For every physical input, random-unitary entropy concavity gives \(S(B)\ge S(\tau)\). The diagonal of the true Pauli environment state is the error law \(w\), so environment dephasing gives \(S(E)\le H(w)=6h_4(p)\), where \(h_4(p)=h_2(p)+p\log3\). Thus

\[
t(\tau)\ge S(\tau)-12h_4(p).
\tag{B24}
\]

For \(p\le1/4096\), using \(e<3\),

\[
h_4(p)\le p\log(3e/p)
\le\frac1{4096}\log(9\cdot4096)
<\frac1{256}.
\tag{B25}
\]

The monotonicity of \(p\log(3e/p)\) on this interval follows by differentiation. Also \(S(\tau)=h_2(\lambda)+(1-\lambda)>1-\lambda\). Therefore \(t(\tau)>15/16\). At the lower endpoint,

\[
\beta_I=(1/12288)^6,\qquad
\beta_I^2>2^{-168}>\lambda,
\qquad 2\log(1/\beta_I)<168.
\tag{B26}
\]

Since \(h_2(\lambda)>200\lambda\), (B17) proves

\[
\boxed{t(\sigma)-t(\tau)>32\lambda,\quad p\in I.}
\tag{B27}
\]

The gain is deliberately tiny, but the example shows the pruning theorem is not restricted to inputs already paid by the pure-state zero baseline. It is not asserted to be close to capacity optimal and supplies no new optimized capacity interval.

## Genuine environmental support expansion, with an explicit coefficient

Let \(\rho\) have support \(S\), and let \(\sigma\) be any other input. Put

\[
a=\operatorname{Tr}(\Pi_{S^\perp}\sigma),\qquad
e=\operatorname{Tr}\bigl(\Pi_{M(S\otimes B)^\perp}K^c\sigma\bigr).
\tag{B28}
\]

Then

\[
\boxed{e\ge q^L a.}
\tag{B29}
\]

To prove this, for every \(x\in A\otimes B\), (B8) gives

\[
\begin{aligned}
\|\Pi_{M(S\otimes B)^\perp}Mx\|_2^2
&=\inf_{y\in S\otimes B}\|M(x-y)\|_2^2\\
&\ge\beta\inf_{y\in S\otimes B}\|x-y\|_2^2
=\beta\|\Pi_{S^\perp\otimes B}x\|_2^2.
\end{aligned}
\tag{B30}
\]

Take the trace against \(\sigma\otimes I_B\), use (B7), and obtain \(e\ge\beta d_Ba=q^La\).

This identifies the true environment's rank change in the support-expansion entropy formula used by branch A. For \(\rho_s=(1-s)\rho+s\sigma\), finite-dimensional spectral perturbation gives

\[
S(\rho_s)=S(\rho)+a s\log(1/s)+O(s),
\quad
S(K^c\rho_s)=S(K^c\rho)+e s\log(1/s)+O(s).
\tag{B31}
\]

Bob has full support by (B5), so \(S(K\rho_s)=S(K\rho)+O(s)\). Therefore

\[
t(\rho_s)-t(\rho)=-(a+2e)s\log(1/s)+O(s),
\quad a+2e\ge(1+2q^L)a.
\tag{B32}
\]

For completeness, the logarithmic coefficient in (B31) is the sum of first-order eigenvalues emerging from the zero eigenspace. If \(P_0\) projects onto the kernel, those eigenvalues are \(s\mu_j+O(s^2)\), where \(\mu_j\) are the eigenvalues of \(P_0\sigma P_0\). Their entropy sum is \(s\operatorname{Tr}(P_0\sigma)\log(1/s)+O(s)\). The initially positive eigenvalues contribute \(O(s)\), since their logarithms are finite. The same argument applies to the actual environment support identified in (B10). This is a fixed-direction asymptotic, not a uniform step-size theorem.

Thus local support addition is initially unfavorable, while removing an extremely small eigencomponent can provably improve the same score. The two statements are compatible.

## The full-reference mixed-state Pauli dictionary

This section extends the flat-code formulas without replacing the full purification by an ensemble label. Let

\[
|\psi_\tau\rangle_{RA}
=\sum_a |a\rangle_R\sqrt\tau|a\rangle_A,
\qquad \rho_R=\tau^T.
\tag{B33}
\]

For Pauli words \(P,Q\), write \(L_{QP}=W^\dagger Q^\dagger PW\). The actual reference-environment output is

\[
\boxed{\rho_{RE}
=\sum_{P,Q}\sqrt{w_Pw_Q}
 (\sqrt\tau L_{QP}\sqrt\tau)^T
 \otimes |P\rangle\langle Q|.}
\tag{B34}
\]

Its product of marginals is \(\tau^T\otimes K^c\tau\). Thus the centered \((P,Q)\) block is

\[
\sqrt{w_Pw_Q}\left[
 (\sqrt\tau L_{QP}\sqrt\tau)^T
 -\tau^T\operatorname{Tr}(\tau L_{QP})\right].
\tag{B35}
\]

For a Hermitian Pauli word \(U\), define the centered matrix and nonnegative weight

\[
H_U(\tau)=\sqrt\tau W^\dagger UW\sqrt\tau
-\tau\operatorname{Tr}(\tau W^\dagger UW),\qquad
C_U(\tau)=\|H_U(\tau)\|_2^2.
\tag{B36}
\]

Here all Hilbert--Schmidt norms are unnormalized. Put \(C_w(\tau)=\sum_{|U|=w}C_U(\tau)\), and
\(s_p=2p-4p^2/3\). If
\(Z_B=\rho_{RB}-\tau^T\otimes K\tau\) and
\(Z_E=\rho_{RE}-\tau^T\otimes K^c\tau\), then exactly

\[
\boxed{\|Z_B\|_2^2
=\frac1{d_B}\sum_{w=0}^L\eta^{2w}C_w(\tau),}
\tag{B37}
\]

\[
\boxed{\|Z_E\|_2^2
=\sum_{w=0}^L(1-s_p)^{L-w}(s_p/3)^wC_w(\tau).}
\tag{B38}
\]

**Derivation.** Expanding the physical operator in the Pauli basis, the reference coefficient before the channel is \(H_U(\tau)^T/d_B\); Bob multiplies it by \(\eta^{|U|}\). Pauli orthogonality proves (B37). For (B38), square and sum the centered environment blocks (B35). The difference word \(Q^\dagger P\) contributes \(H_U\) up to an irrelevant unit phase. Two independent one-site Pauli errors have identical difference with probability
\((1-p)^2+p^2/3=1-s_p\), and each specified nonidentity difference with probability
\(2p(1-p)/3+2p^2/9=s_p/3\). Products over sites give (B38).

The all-order normalization is

\[
\boxed{\sum_U C_U(\tau)
=d_B\left[1-2\operatorname{Tr}\tau^3
 +(\operatorname{Tr}\tau^2)^2\right].}
\tag{B39}
\]

Indeed the squared first term in (B36) sums to \(d_B\); the two cross terms sum to \(-2d_B\operatorname{Tr}\tau^3\); the last term sums to \(d_B(\operatorname{Tr}\tau^2)^2\), using Pauli twirling and Parseval. This also equals \(d_B\|\psi_\tau-\tau^T\otimes\tau\|_2^2\), where \(\psi_\tau=|\psi_\tau\rangle\langle\psi_\tau|\).

If \(\tau\) is supported on an exact-\(k\) code, \(W^\dagger UW\) is scalar after compression to its support whenever \(|U|\le2k\). Then \(H_U(\tau)=0\) for those words. If \(\tau=I_D/D\) on a code of dimension \(D\), \(C_U(\tau)=D^{-2}C_U(P)\), exactly recovering Round12. These are exact all-order **second-moment** formulas. They do not determine Umegaki mutual information and do not supply an entropy contraction exponent.

## Actual entropy weights and the residual comparison

For a positive matrix \(X\) on a fixed support and a Hermitian perturbation \(H\), define the natural-log BKM form

\[
g_X(H)=\int_0^\infty\operatorname{Tr}
 [H(X+uI)^{-1}H(X+uI)^{-1}]\,du.
\tag{B40}
\]

For states \(\rho,\sigma\), with \(\sigma\) positive on their common containing support, let \(Z=\rho-\sigma\). Differentiating \(D_{\rm nat}(\sigma+sZ\Vert\sigma)\) twice gives

\[
\boxed{D(\rho\Vert\sigma)
=\frac1{\ln2}\int_0^1(1-s)g_{\sigma+sZ}(Z)\,ds.}
\tag{B41}
\]

At a singular endpoint use a limit from \(s<1\); the integral is finite precisely when the usual support condition holds. Applying (B41) with
\(\rho=\rho_{RE}\), \(\sigma=\tau^T\otimes K^c\tau\) retains every reference/environment block in (B34), as well as every noncommuting logarithmic weight. The product reference has support \(S^T\otimes M(S\otimes B)\), which contains the support of \(\rho_{RE}\).

For a pruned state, \(\lambda_{\min}^+(\sigma)>\beta^5\). The elementary integral bound
\(\sigma+sZ\succeq(1-s)\sigma\) and the order/homogeneity properties of \(g\) imply

\[
D(\rho_{RE}\Vert\tau^T\otimes K^c\tau)
\le\frac{g_\sigma(Z_E)}{\ln2}
\le\frac{\beta^{-5}}{\ln2}\|Z_E\|_2^2.
\tag{B42}
\]

This makes a finite entropy comparison explicit, but the coefficient is exponential and the inequality is an **upper** bound on leakage. It cannot be used as the desired leakage lower bound, nor as the effective compensation theorem. This is exactly where replacing logarithmic weights by an unweighted norm can lose the required scale.

For an input line \(\tau_s=\tau_0+sH\) inside a fixed support, (B10) identifies a fixed true-environment support and differentiation gives

\[
\boxed{\frac{d^2}{ds^2}t(\tau_s)
=\frac{g_{\tau_s}(H)-2g_{K\tau_s}(KH)
 +2g_{K^c\tau_s}(K^cH)}{\ln2}.}
\tag{B43}
\]

By data processing, each output BKM form is at most the input form. One may prove this directly by applying relative-entropy DPI to \(\tau_s+\varepsilon H\) and \(\tau_s\), dividing by \(\varepsilon^2\), and taking \(\varepsilon\to0\). Hence

\[
-g_{\tau_s}(H)\le\ln2\,t''(\tau_s)\le3g_{\tau_s}(H).
\tag{B44}
\]

Integrating yields the exact relative-entropy remainder used by branch A and its elementary bounds:

\[
\begin{aligned}
t(\sigma)-t(\tau)-\operatorname{Tr}G_\tau(\sigma-\tau)
&=D(\sigma\Vert\tau)-2D(K\sigma\Vert K\tau)
 +2D(K^c\sigma\Vert K^c\tau),\\
-D(\sigma\Vert\tau)&\le\text{remainder}\le3D(\sigma\Vert\tau).
\end{aligned}
\tag{B45}
\]

No sign is asserted for (B43). In particular the actual strictly positive curvature established independently by branch A on the whole interval \([11/100,3/25]\) excludes treating \(t\) as generally concave. Ordinary less-noisy or reset contraction results do not give the missing comparison of its three signed terms.

## Consequence for the shared near-optimality mechanism, and remaining gap

For the actual local or joint channel, the score maximum can now be taken over the union of faces with \(\lambda_{\min}^+(\tau)>\beta^2\), without score loss. The face's true-environment support and every logarithm are explicit. Branch A's mirror step is therefore well-defined there, and a support-reducing purge can be interleaved with it without decreasing score.

This does **not** establish

\[
t_{12}(\tau)-[t_K(\sigma_1)+t_K(\sigma_2)]
\le C_nD(\tau\Vert\mathfrak T\tau)+r_n
\tag{B46}
\]

with an effectively summable residual. A face-stationary state can have zero mirror residual without being a global optimum. The pruning theorem controls tiny positive eigenvalues, but neither the orientation of the surviving support nor its joint coding advantage. For a flat code of rank at most \(d_A\), the positive eigenvalue is at least \(1/d_A\ge2^{-L}\), whereas \(\beta^2\le(1/36)^L\) on \(p\le1/4\). Such hard flat codes are not removed or altered by the new floor.

Thus the branch closes the spectral regularity/support bookkeeping needed to formulate the remaining signed entropy comparison. It does not close that comparison or the final fusion-path tail. The next useful theorem must connect the complete weighted geometry in (B34), (B41), (B43) to actual external local comparators, and must pay a possible stationary joint advantage with an explicit residual of the required scale.


\clearpage

# B second pass: a maximal-divergence shortcut fails even on positive-rate nearoptimizers

**Result and limitation.** The actual positive-weight Pauli complement preserves all maximal \(f\)-divergences exactly, completely with arbitrary reference systems. Consequently its marginal-referenced Belavkin--Staszewski correlation divergence stays large even when the desired Umegaki leakage is small. In fact, every positive-score input satisfies an extensive lower bound on their difference. This rules out a small-error replacement by this otherwise natural weighted metric even on the class of positive-rate nearoptimizers. It does not prove a bound on the desired Umegaki leakage, the joint advantage \(\mathcal G_n\), or the final capacity.

This is the second-pass outcome requested after the support/spectral normal form: it attacks a proposed logarithmic/weighted replacement at the level of the actual channel and the nearoptimal class, rather than adding another low-order moment.

## Primary-source check and distinction between the entropies

The additional primary search checked Hiai--Mosonyi, *Different quantum \(f\)-divergences and the reversibility of quantum operations*, arXiv:1604.03089v4, Sections 3.3 and 4.2, especially Theorem 3.34 and Example 4.8. URL: https://arxiv.org/html/1604.03089v4 . The paper distinguishes preservation of maximal divergences from preservation of Umegaki relative entropy and physical recoverability. Our equality below is proved directly for the actual complement; we do not infer recoverability from it.

For states \(\rho,\sigma\) with \(\operatorname{supp}\rho\subseteq S=\operatorname{supp}\sigma\), define

\[
\widehat D_f(\rho\Vert\sigma)
=\operatorname{Tr}\sigma f(\sigma^{-1/2}\rho\sigma^{-1/2}).
\tag{S1}
\]

All inverses act on \(S\). For operator-convex \(f\) this is the maximal \(f\)-divergence; \(f(x)=x\log_2x\) gives the Belavkin--Staszewski (BS) relative entropy, denoted \(\widehat D\). For singular \(\rho\), use the continuous value \(0\log0=0\). The Umegaki quantity relevant to capacity is instead

\[
D(\rho\Vert\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma).
\tag{S2}
\]

They agree on commuting pairs, but generally differ. The following exact channel theorem explains why this distinction is decisive here.

## Complete preservation by the actual complement

Use the notation of B1--B11 in `PROOFS.md`: \(\Phi=K^c\),

\[
\Phi(X)=M(X\otimes I_B)M^\dagger,
\qquad M^\dagger M\succeq\beta I,
\qquad \operatorname{Tr}_B(M^\dagger M)=I_A,
\quad\beta=(2p/3)^L>0.
\tag{S3}
\]

**Theorem S1.** For every pair as in (S1),

\[
\boxed{\widehat D_f(\Phi\rho\Vert\Phi\sigma)
=\widehat D_f(\rho\Vert\sigma).}
\tag{S4}
\]

The equality holds for any continuous \(f\) for which the displayed expressions are finite; operator convexity is unnecessary for the algebraic equality. It holds after tensoring \(\Phi\) with the identity on an arbitrary reference. Also

\[
\boxed{D_{\max}(\Phi\rho\Vert\Phi\sigma)
=D_{\max}(\rho\Vert\sigma),}
\tag{S5}
\]

where \(D_{\max}(\rho\Vert\sigma)=\log\inf\{c:\rho\preceq c\sigma\}\).

**Proof.** Restrict \(M\) to \(S\otimes B\) and retain the same symbol. It is injective. Put \(\omega=\Phi\sigma\) and define

\[
V=\omega^{-1/2}M(\sqrt\sigma\otimes I_B).
\tag{S6}
\]

Then \(VV^\dagger\) is the identity on \(\operatorname{supp}\omega=M(S\otimes B)\). Both this space and \(S\otimes B\) have dimension \((\dim S)d_B\), so \(V\) is a unitary between the two spaces. Writing \(X=\sigma^{-1/2}\rho\sigma^{-1/2}\),

\[
\omega^{-1/2}(\Phi\rho)\omega^{-1/2}
=V(X\otimes I_B)V^\dagger.
\tag{S7}
\]

Functional calculus and cyclicity of trace give

\[
\begin{aligned}
\widehat D_f(\Phi\rho\Vert\Phi\sigma)
&=\operatorname{Tr}\bigl((V^\dagger\omega V)[f(X)\otimes I_B]\bigr)\\
&=\operatorname{Tr}\bigl((\sqrt\sigma\otimes I_B)M^\dagger M
 (\sqrt\sigma\otimes I_B)[f(X)\otimes I_B]\bigr)\\
&=\operatorname{Tr}_A[\sqrt\sigma(\operatorname{Tr}_BM^\dagger M)
 \sqrt\sigma f(X)]\\
&=\operatorname{Tr}\sigma f(X).
\end{aligned}
\tag{S8}
\]

This proves (S4). For (S5), congruence by injective \(M\) gives
\(M[(c\sigma-\rho)\otimes I]M^\dagger\succeq0\) if and only if
\((c\sigma-\rho)\otimes I\succeq0\). The converse uses the Moore--Penrose left inverse of \(M\). Thus the feasible scalars \(c\) are identical. For a reference \(R\), replace \(M\) by \(I_R\otimes M\) and use the marginal identity \(\operatorname{Tr}_B[I_R\otimes M^\dagger M]=I_{RA}\); restrict to the support of the second reference-input state as above. QED.

The strict positivity of \(p\) matters. At \(p=0\), the Choi matrix loses rank, \(M\) ceases to be injective and the theorem does not hold for the constant complement of an isometry. The equality for \(p>0\) concerns the listed divergences, not the Umegaki leakage and not deterministic physical transmission to Eve.

There is a concrete known-mechanism interpretation, which is not a new capacity gain. Let \(L_M=(M^\dagger M)^{-1}M^\dagger\) be the left inverse and define

\[
\mathcal R_{\rm suc}(Y)=\beta\operatorname{Tr}_B(L_MY L_M^\dagger).
\tag{S8a}
\]

The map is CP and trace nonincreasing, since
\(\mathcal R_{\rm suc}^*(I)=\beta L_M^\dagger L_M\preceq I\) by the least singular value bound \(M^\dagger M\succeq\beta I\). Direct substitution gives

\[
\mathcal R_{\rm suc}\circ\Phi(X)=\beta d_BX=q^LX.
\tag{S8b}
\]

Thus a processing of the environment can herald perfect input recovery with success probability \(q^L\), while its failure is assigned a separate flag. The success probability is exponentially small; it is not discarded in an operational protocol. The maximal-divergence identity is compatible with sensitivity to this small-probability sector, while Umegaki leakage still weighs the sector's actual probability. No flag is supplied to Bob.

## Exact reference-environment value for a canonical purification

Let \(\tau\) have positive eigenvalues \(\lambda_1,\ldots,\lambda_r\). Its canonical purification is
\(|\psi_\tau\rangle=\sum_i\sqrt{\lambda_i}|ii\rangle\) in its Schmidt basis. Define the **marginal-referenced** BS correlation divergence

\[
\widehat I_{\rm marg}(R:E)
:=\widehat D(\rho_{RE}\Vert\rho_R\otimes\rho_E).
\tag{S9}
\]

This notation specifies the reference product. It is not an optimization over auxiliary states and is not being assigned the operational meaning or chain rules of Umegaki mutual information.

By complete preservation, (S9) equals
\(\widehat D(\psi_\tau\Vert\tau^T\otimes\tau)\). Put \(\sigma=\tau^T\otimes\tau\). The rank-one positive operator
\(X=\sigma^{-1/2}\psi_\tau\sigma^{-1/2}\) has sole nonzero eigenvalue

\[
\kappa=\langle\psi_\tau|\sigma^{-1}|\psi_\tau\rangle
=\sum_{i=1}^r\lambda_i^{-1}.
\tag{S10}
\]

As \(X\log X=(\log\kappa)X\) and \(\operatorname{Tr}\sigma X=1\),

\[
\boxed{\widehat I_{\rm marg}(R:E)
=\log\sum_{i=1}^r\lambda_i^{-1}.}
\tag{S11}
\]

The marginal-referenced \(D_{\max}\) has the same value by (S5). In particular, for a flat rank-\(D\) input,

\[
\widehat I_{\rm marg}(R:E)=2\log D
\quad\text{for every }p>0.
\tag{S12}
\]

All actual Pauli weights are present in the environment state, yet this divergence's value is independent of them.

## The discrepancy is extensive precisely on positive-score inputs

Let the true operational leakage and tilted score be

\[
\delta(\tau)=I(R:E),\qquad t(\tau)=S(\tau)-2\delta(\tau).
\tag{S13}
\]

Jensen's inequality for the exponential, with probability weights \(\lambda_i\), gives

\[
\log\sum_i\lambda_i^{-1}
=\log\sum_i\lambda_i\,2^{2\log(1/\lambda_i)}
\ge2\sum_i\lambda_i\log(1/\lambda_i)=2S(\tau).
\tag{S14}
\]

Combining (S11), (S13) and (S14) proves

\[
\boxed{\widehat I_{\rm marg}(R:E)-I(R:E)
\ge\frac{3S(\tau)+t(\tau)}2
\ge2t(\tau).}
\tag{S15}
\]

The last step uses \(S(\tau)\ge t(\tau)\), since mutual information is nonnegative. Thus if \(\tau\) is \(\varepsilon\)-optimal at length \(L\), and a known local baseline proves \(a_L\ge cL\), then

\[
\boxed{\widehat I_{\rm marg}(R:E)-I(R:E)
\ge2cL-2\varepsilon.}
\tag{S16}
\]

This applies to the true optimizer normal form, including the spectral floor and all necessary stationarity conditions. The obstruction is not removed by discarding low-score examples.

An actual interval baseline makes the quantifiers concrete. For \(p\in[1/8192,1/4096]\), choose a flat rank-two input in \(K_{6,p}\). Equations (B24)--(B25) give
\(t>1-12/256=61/64\). Its \(m\)-fold product is a legal input in the complete \(6m\)-site singlet space, because a product of singlets is a singlet. Hence

\[
a_{6m}(p)>61m/64.
\tag{S17}
\]

Every \(\varepsilon\)-optimal input for the actual full \(K_{6m,p}\) therefore satisfies

\[
\boxed{\widehat I_{\rm marg}(R:E)-I(R:E)
>61m/32-2\varepsilon,\qquad p\in[1/8192,1/4096].}
\tag{S18}
\]

Equivalently the error is at least \((61/192)L-2\varepsilon\) for \(L=6m\). This continuous-parameter, all-block-length statement is derived from exact inequalities. It does not use \(p=1/5\), sampling, or a numerical nearoptimizer.

## Exact remaining entropy term, rather than a replacement theorem

For a pair \(\rho,\sigma\) on the same input support, define the discrepancy

\[
\mathfrak c(\rho,\sigma)=\widehat D(\rho\Vert\sigma)-D(\rho\Vert\sigma).
\tag{S19}
\]

The preservation theorem gives the exact identity

\[
D(\rho\Vert\sigma)-D(\Phi\rho\Vert\Phi\sigma)
=\mathfrak c(\Phi\rho,\Phi\sigma)-\mathfrak c(\rho,\sigma).
\tag{S20}
\]

If \(\rho\) commutes with \(\sigma\), the second term vanishes. In particular it vanishes for any \(\rho\) supported on a flat input \(\sigma=\pi_P\). Thus all Umegaki contraction of the true environment is then carried by the noncommuting output discrepancy \(\mathfrak c(\Phi\rho,\Phi\pi_P)\). The actual noise-dependent problem has not disappeared; it is concentrated in this term.

For a support-stationary state \(\tau\), the exact score remainder from B45 reduces to

\[
t(\rho)-t(\tau)
=D_A-2D_B+2D_E,
\tag{S21}
\]

where \(D_A=D(\rho\Vert\tau)\), and \(D_B,D_E\) are the output divergences with the corresponding \(\tau\) references. A global maximizer on that support must satisfy

\[
D_B-D_E\ge\tfrac12D_A\quad\text{for all supported }\rho.
\tag{S22}
\]

This is a necessary and, together with stationarity, sufficient face-optimality condition. It is not a newly proved channel comparison; it follows by substituting the optimizer condition into the exact identity.

If \(\tau=\pi_P\), then \(\widehat D_A=D_A\) and S20 gives \(D_E=D_A-\mathfrak c_E\). Equation (S21) becomes

\[
\boxed{t(\rho)-t(\pi_P)=3D_A-2D_B-2\mathfrak c_E.}
\tag{S23}
\]

Therefore the stationary face-optimality condition requires
\(\mathfrak c_E\ge\tfrac32D_A-D_B\ge\tfrac12D_A\). A maximal-divergence replacement that simply sets this discrepancy to zero gives the wrong sign even before the external-local comparison is addressed.

The genuine remaining research task is still a quantitative comparison of the **Umegaki/BKM** weights, now explicitly including this generally extensive discrepancy, with a legal external local reencoding or a finite joint improvement. The theorem in this note excludes a shortcut and locates a necessary term. It supplies no effectively summable upper bound for \(\mathcal G_n\), and it does not refute a route that estimates this discrepancy at its actual extensive scale and lets the local slack compensate it.

## An exact logarithmic commutator kernel for the remaining curvature

The equality theorem also identifies a genuine entropy-level kernel on a flat code. It must not be mistaken for an entropy bound obtained from an unweighted second moment.

For a positive state \(\omega\) and a Hermitian perturbation \(Y\) on its support, define the natural-log right-logarithmic-derivative quadratic form and its BKM difference by

\[
g^{\rm RLD}_\omega(Y)=\operatorname{Tr}(Y\omega^{-1}Y),
\qquad Q_\omega(Y)=g^{\rm RLD}_\omega(Y)-g_\omega(Y).
\tag{S24}
\]

The first form is the coefficient of \(s^2\) in the maximal quadratic divergence \(\widehat D_{f_2}(\omega+sY\Vert\omega)\), \(f_2(x)=(x-1)^2\). Hence complete maximal-divergence preservation gives

\[
g^{\rm RLD}_{\Phi\tau}(\Phi\Delta)
=g^{\rm RLD}_\tau(\Delta).
\tag{S25}
\]

Now restrict to a code of dimension \(D\), take \(\tau=I_D/D\), and reshape the restricted actual Kraus operators into \(M\) as before. Put \(J=M^\dagger M>0\), and let \(J=\sum_i h_i\Pi_i\). Its polar decomposition gives

\[
\Phi(\tau)\simeq J/D,\qquad
\Phi(\Delta)\simeq\sqrt J(\Delta\otimes I_B)\sqrt J.
\tag{S26}
\]

For a traceless Hermitian \(\Delta\), write \(X=\Delta\otimes I_B\). The BKM spectral formula gives

\[
g_{\Phi\tau}(\Phi\Delta)
=D\sum_{i,j}h_ih_j
\frac{\ln h_i-\ln h_j}{h_i-h_j}
\operatorname{Tr}(\Pi_iX\Pi_jX),
\tag{S27}
\]

with diagonal continuous value \(1/h_i\). By contrast,
\(g^{\rm RLD}_{\Phi\tau}(\Phi\Delta)
=D\operatorname{Tr}(JX^2)=D\operatorname{Tr}\Delta^2
=g_\tau(\Delta)\), where the Choi marginal \(\operatorname{Tr}_BJ=I_D\) was used. Thus

\[
\boxed{Q_E:=Q_{\Phi\tau}(\Phi\Delta)
=D\sum_{i,j}k(h_i,h_j)
\operatorname{Tr}(\Pi_iX\Pi_jX),}
\tag{S28}
\]

\[
\begin{aligned}
k(a,b)&=\frac{a+b}{2}
-ab\frac{\ln a-\ln b}{a-b}\\
&=(a-b)^2\int_0^1
\frac{s(1-s)}{(1-s)a+sb}\,ds\ge0,
\qquad k(a,a)=0.
\end{aligned}
\tag{S29}
\]

The integral identity follows by integrating the difference between the arithmetic interpolation and its reversed weighted harmonic mean; explicitly
\(((1-s)a+sb)-ab/((1-s)b+sa)
=s(1-s)(a-b)^2/((1-s)b+sa)\), followed by \(s\mapsto1-s\) where needed. Each matrix coefficient in (S28) is the squared Hilbert--Schmidt norm \(\|\Pi_iX\Pi_j\|_2^2\), hence nonnegative. The actual spectral weights, including all multiplicities, remain in \(k\).

The kernel is a weighted commutator form. In particular,

\[
Q_E=D\int_0^1s(1-s)
\left\langle[J,X],
\bigl[(1-s)L_J+sR_J\bigr]^{-1}[J,X]
\right\rangle_{\rm HS}\,ds,
\tag{S29a}
\]

where \(L_J(Y)=JY\), \(R_J(Y)=YJ\), and \(\langle Y,Z\rangle_{\rm HS}=\operatorname{Tr}Y^\dagger Z\). Both multiplication maps are positive and commute as superoperators. Their joint eigenvalues are \((h_i,h_j)\), so (S29a) is exactly (S28)--(S29), including the anti-Hermitian commutator's squared absolute matrix entries.

In particular,

\[
\frac{D}{6h_{\max}}\|[J,X]\|_2^2
\le Q_E\le
\frac{D}{6h_{\min}}\|[J,X]\|_2^2,
\tag{S30}
\]

because \(\int_0^1s(1-s)ds=1/6\). These coarse endpoint bounds can be exponentially loose; (S28), rather than (S30), is the exact logarithmic object.

Substituting \(g_E=g_A-Q_E\) into the true score Hessian (B43) yields

\[
\boxed{\ln2\,t''(\tau;\Delta)
=3g_A-2g_B-2Q_E.}
\tag{S31}
\]

If a flat input is a local maximizer on its support, every such direction must satisfy

\[
Q_E\ge\tfrac32g_A-g_B\ge\tfrac12g_A.
\tag{S32}
\]

The final inequality uses BKM DPI \(g_B\le g_A\). Thus a maximizing flat support requires a quantitative noncommutativity property of the actual full Gram matrix with every logical traceless observable. This is stronger information than the exact error algebra having a trivial center, but it is currently a **necessary optimizer condition**, not a proved upper bound on the size or rate of that support.

For a nonflat input, (S25) instead gives \(g_E=g_A+Q_A-Q_E\), and the signed Hessian is \(3g_A-2g_B+2Q_A-2Q_E\). Keeping the input discrepancy is essential. A future use of this representation would have to connect the allowed \(Q_E\) to external local reoptimization or a finite support change; mere evaluation of the kernel does not produce the missing summable compensation.

There is also an exact finite relative-entropy consequence, useful for identifying rather than bounding the remaining term. Let \(\pi=I_D/D\), let \(\rho\) be any state on this code, put \(\Delta=\rho-\pi\), and \(\tau_s=\pi+s\Delta\). For \(s<1\), \(\tau_s\) commutes with \(\Delta\), so \(Q_{\tau_s}(\Delta)=0\). Combining (S25) with the BKM integral (B41) gives

\[
\boxed{D(\rho\Vert\pi)-D(\Phi\rho\Vert\Phi\pi)
=\frac1{\ln2}\int_0^1(1-s)
 Q_{\Phi\tau_s}(\Phi\Delta)\,ds.}
\tag{S33}
\]

The integrand uses the actual varying output spectrum, not the fixed \(J\) at \(s=0\). It is nonnegative: in any state eigenbasis, RLD minus BKM has coefficient
\((a+b)/(2ab)-(\ln a-\ln b)/(a-b)\ge0\), by the same integral identity as (S29) divided by \(ab\). Moreover \(Q_{\Phi\tau_s}(\Phi\Delta)=g_{\tau_s}(\Delta)-g_{\Phi\tau_s}(\Phi\Delta)\le g_{\tau_s}(\Delta)\), so its weighted integral is finite, even if \(\rho\) is singular. This justifies the endpoint limit without separately integrating divergent terms.

Equation (S33) expresses the true Umegaki contraction defect as an integrated, fully weighted noncommutativity term. It is a dictionary at the correct entropy level, but is still an exact identity. A uniform effective estimate or a local coding comparison for this integral remains unproved.


\clearpage

# 主控补充：全阶支持方向的合法改进与自洽最优性条件

本节研究实际通道的全部输入支持方向。它给出可计算的一步增益和所有精确最优输入的必要条件，**没有给出 $\mathcal G_n$ 的有效次线性上界**。结论适用于任意物理等距嵌入，因而也适用于完整 singlet 和其两块乘积域。引用的 BKM、变分与流形工具属于已有数学；以下常数和接口为本轮自含重建，不主张文献优先权。

## R1. 符号与真实互补通道的正谱模型

令 $V:\mathbb C^d\to(\mathbb C^2)^{\otimes L}$ 为等距映射，$b=2^L$，
\[
K=\mathcal N_p^{\otimes L}\operatorname{Ad}_V,\qquad
\beta=(2p/3)^L,\quad 0<p<1/4.
\]
局部问题取 $L=n,d=d_n$；联合问题取 $L=2n,d=d_n^2$，没有改用整个 $A_{2n}$。

用全部 Pauli 错误的真实 Kraus 算子 $F_\mu=\sqrt{w_\mu}U_\mu V$，其中
\[
w_\mu=(1-p)^{L-|\mu|}(p/3)^{|\mu|}.
\]
定义互补通道
\[
K^c(X)_{\mu\nu}=\operatorname{Tr}(F_\mu X F_\nu^\dagger)
\]
和矩阵
\[
M_{\mu,(a,b_0)}=(F_\mu)_{b_0a},\qquad
H=M^\dagger M,\qquad 1\le b_0\le b.
\]
此约定直接给出
\[
K^c(X)=M(X\otimes I_b)M^\dagger.                         \tag{R1}
\]
$H$ 是未归一化 Choi 矩阵经过因子置换与全转置后的矩阵。因单 qubit 退极化 Choi 矩阵的四个特征值为 $2(1-p),2p/3,2p/3,2p/3$，张量积及等距压缩保序，故
\[
H\ge\beta I_{db},\qquad \operatorname{Tr}_B H=I_d,\quad \operatorname{Tr}H=d,\qquad
\|H\|_\infty\le d.                                      \tag{R2}
\]
等价的完全正序为 $K-\beta\operatorname{Tr}(\cdot)I_b\ge_{\rm CP}0$。特别地
\[
K(\tau)\ge\beta I_b                                      \tag{R3}
\]
对每个输入态成立。这里 $\beta$ 没有遗漏 Choi 的归一化因子。

设 $\tau=W sW^\dagger$，其中 $W:\mathbb C^r\to\mathbb C^d$ 等距，$s>0$、$\operatorname{Tr}s=1$。由 (R1)，$E=K^c(\tau)$ 的非零谱等于下述 $rb$ 维密度矩阵的谱：
\[
F=(\sqrt s\,W^\dagger\otimes I_b)\,H\,
             (W\sqrt s\otimes I_b).
\]
因此
\[
F\ge\beta(s\otimes I_b),\qquad
\operatorname{rank}E=rb,\qquad
\lambda_{\min}^+(E)\ge\beta\lambda_{\min}^+(\tau).         \tag{R4}
\]
证明使用 $CC^\dagger$ 和 $C^\dagger C$ 非零谱相等，其中
$C=M(W\sqrt s\otimes I_b)$；(R2) 使 $C$ 在其 $rb$ 维定义域上单射。环境使用完整真实互补输出；$F$ 是计算其正谱的矩阵，不是实际协议中的环境压缩操作。

## R2. 无损谱清理之后，支持旋转的二阶导数有显式界

熵分支已证明：任意输入可经有限次删除过小特征分量或以纯态替换，得到合法输入 $\tau^\sharp$，使
\[
t_K(\tau^\sharp)\ge t_K(\tau),\quad
t_K(\tau^\sharp)\ge0,\quad
\lambda_{\min}^+(\tau^\sharp)>\beta^2.                    \tag{R5}
\]
其完整证明见熵分支。这里不重复假设任意原始输入都有谱下界。若原输入是 $\varepsilon$ 近最优，清理后的输入仍是 $\varepsilon$ 近最优。

现在固定满足 $\lambda_{\min}(s)\ge\beta^2$ 的 $\tau=W sW^\dagger$。取任意 Hermitian $Z$，记 $h=\|Z\|_\infty$，定义
\[
U_\theta=e^{i\theta Z},\quad
\tau_\theta=U_\theta\tau U_\theta^\dagger,\quad
B_\theta=K(\tau_\theta).
\]
由对易子范数不等式与 CPTP 的 Hermitian 迹范数收缩，
\[
\|B_\theta'\|_1\le2h,\qquad \|B_\theta''\|_1\le4h^2.       \tag{R6}
\]
环境支持随 $\theta$ 改变，不能直接在一个错误的固定满秩环境空间上套用 $\log E$ 的二阶微分。正确做法是使用 (R4) 的正谱矩阵
\[
F_\theta=(\sqrt s\,W^\dagger U_\theta^\dagger\otimes I_b)
 H(U_\theta W\sqrt s\otimes I_b).
\]
所有 $\theta$ 都有 $\operatorname{Tr}F_\theta=1$ 和 $F_\theta\ge\beta^3 I_{rb}$。
利用迹保持条件可以避免额外的维数因子。设
$A_\theta=(U_\theta W\sqrt s\otimes I_b)$、
$Y_\theta=H^{1/2}A_\theta$，于是 $F_\theta=Y_\theta^\dagger Y_\theta$。由
$\operatorname{Tr}_B H=I_d$，
\[
\|Y_\theta\|_2^2=1,\quad
\|Y_\theta'\|_2^2
=\operatorname{Tr}H(Z\tau_\theta Z\otimes I_b)
=\operatorname{Tr}\tau_\theta Z^2\le h^2,\quad
\|Y_\theta''\|_2^2=\operatorname{Tr}\tau_\theta Z^4\le h^4.
\]
因此用 Schatten 范数的乘积不等式，
\[
\|F_\theta'\|_1
\le2\|Y_\theta'\|_2\|Y_\theta\|_2\le2h,\qquad
\|F_\theta''\|_1
\le2\|Y_\theta''\|_2\|Y_\theta\|_2+2\|Y_\theta'\|_2^2
\le4h^2.                                                \tag{R7}
\]

对任何二次可微的正定密度矩阵路径 $X_\theta\ge\alpha I$，
\[
S''(X_\theta)=
-\operatorname{Tr}X_\theta''\log_2X_\theta
-\frac1{\ln2}\operatorname{Tr}
 X_\theta'\,\mathrm D\ln(X_\theta)[X_\theta'].
\]
其中
\[
\mathrm D\ln(X)[Y]=\int_0^\infty(X+uI)^{-1}Y(X+uI)^{-1}\,du,
\]
且
\[
0\le\operatorname{Tr}Y\,\mathrm D\ln(X)[Y]
 \le \alpha^{-1}\|Y\|_2^2.
\]
最后不等式由 $\|(X+uI)^{-1}\|_\infty\le(\alpha+u)^{-1}$ 积分得到。故
\[
|S''(X_\theta)|\le
\|X_\theta''\|_1\log_2(1/\alpha)
+\frac{\|X_\theta'\|_2^2}{\alpha\ln2}.                    \tag{R8}
\]
输入熵 $S(\tau_\theta)$ 恒定；环境熵是 $S(F_\theta)$。令
\[
\ell=\log_2(1/\beta),\qquad
\mathsf L_{L,p,d}=
8\left[4\ell+\frac{\beta^{-1}+\beta^{-3}}{\ln2}\right].
\]
由 (R3)、(R6)--(R8)，对全部实数 $\theta$，
\[
\left|\frac{d^2}{d\theta^2}t_K(\tau_\theta)\right|
\le\mathsf L_{L,p,d}\|Z\|_\infty^2.                      \tag{R9}
\]
该常数随 $L$ 指数增长；它是有限块支持旋转的有效光滑常数，不是渐近容量余项。对紧区间 $p\in I$，以 $p_-=\inf I$ 替换 $p$ 即给统一常数。

## R3. 一步可计算的支持方向增益

在 $E=K^c(\tau)$ 的支持上取对数，并以零延拓至其核，记为 $\log_E E$。定义实际全阶算子
\[
H_\tau=-2K^*(\log_2B)+2(K^c)^*(\log_E E),\qquad B=K(\tau).
\]
$H_\tau$ 与 (R2) 的 Choi 矩阵 $H$ 不同；下标用于区分。

$\tau_\theta$ 的秩恒定，由 (R4) 环境秩也恒定。恒秩密度矩阵路径的熵导数是
$-\operatorname{Tr}X'\log_X X$：核上的对角导数为零，支持外的非对角导数不贡献此迹。因而
\[
\left.\frac d{d\theta}t_K(\tau_\theta)\right|_{\theta=0}
=\operatorname{Tr}\big(i[Z,\tau]H_\tau\big)
=\operatorname{Tr}\big(Z\,i[\tau,H_\tau]\big).
\]
令
\[
\Gamma(\tau)=\|i[\tau,H_\tau]\|_1.
\]
若 $\Gamma>0$，取 $Z=\operatorname{sign}(i[\tau,H_\tau])$；零特征空间取零。于是 $\|Z\|_\infty=1$，上述导数恰为 $\Gamma$。若 $\Gamma=0$，取 $Z=0$。用 (R9) 的 Taylor 下界，取
\[
\theta_*=\Gamma/\mathsf L_{L,p,d},\qquad
\mathfrak U(\tau)=e^{i\theta_*Z}\tau e^{-i\theta_*Z},
\]
得到完全合法、无优化器 oracle 的有限变化：
\[
\boxed{
t_K(\mathfrak U(\tau))-t_K(\tau)
\ge\frac{\Gamma(\tau)^2}{2\mathsf L_{L,p,d}}.
}                                                        \tag{R10}
\]
与谱清理组合，也给从任意原始输入出发的改进映射。若清理后的 $\tau$ 是 $\varepsilon$ 近最优，则
\[
\boxed{\Gamma(\tau)\le
\sqrt{2\mathsf L_{L,p,d}\varepsilon}.}                    \tag{R11}
\]
这是关于全部支持方向的量化必要条件。它比“某次算法看起来不再改变”精确，但没有逆命题；审查分支给出实际正得分而线性次优的支持内固定点。

### 有效数值版本避免不可判定的精确符号选择

上面的 $\operatorname{sign}$ 是有限维精确数学定义；不把精确实数的零特征值判定当成可计算黑箱。若需要对任意可计算矩阵统一实现，令 $J_\tau=i[\tau,H_\tau]$，取任意正有理数 $\kappa$，定义
\[
Z_\kappa=J_\tau(J_\tau^2+\kappa^2I)^{-1/2},\qquad
g_\kappa=\operatorname{Tr}(Z_\kappa J_\tau)\ge0.
\]
这些矩阵函数连续且可计算，$\|Z_\kappa\|_\infty\le1$。逐特征值使用
$0\le |x|-x^2/\sqrt{x^2+\kappa^2}\le\kappa$，得
\[
\Gamma-d\kappa\le g_\kappa\le\Gamma.
\]
选择 $\theta=g_\kappa/\mathsf L$，同一 Taylor 证明给合法增益
$g_\kappa^2/(2\mathsf L)$。故近最优状态满足
$\Gamma\le d\kappa+\sqrt{2\mathsf L\varepsilon}$。

谱清理的精确数学规则也不宣称可统一判定 $t(\tau)=0$ 或 $\lambda=\beta^2$。熵分支给出带缓冲的可计算版本：对任意 $0<\zeta\le1/2$，得分损失至多 $\zeta$，非零输入谱大于 $\beta^2/4$、非零环境谱大于 $\beta^3/4$。该版本只需把曲率常数替换为
\[
\mathsf L^{\rm eff}_{L,p}
=8\left[4\ell+2+\frac{\beta^{-1}+4\beta^{-3}}{\ln2}\right],
\]
并将近最优误差改为 $\varepsilon+\zeta$。因此本节的有限增益接口可以有效实现，同时明确支付每个判定缓冲误差。

## R4. 精确最优输入的自洽支持条件

令 $\tau$ 为精确全局最大点，$P=\operatorname{supp}\tau$。纯态给 $t=0$，故最大值非负。熵分支给 $\lambda_{\min}^+(\tau)\ge2^{t(\tau)}\beta^2$，所以以下支持内对数有显式控制。

任意支持内无迹 Hermitian 变化的导数为
\[
\operatorname{Tr}X\big(\log_2\tau+P H_\tau P\big).
\]
它必须为零，于是括号等于一个标量乘 $P$；与 $\tau$ 取迹识别标量为 $t(\tau)$。同时，由 (R10)，$\Gamma(\tau)=0$。因此
\[
\boxed{
\log_2\tau+P H_\tau P=t(\tau)P,\qquad
[\tau,H_\tau]=0.
}                                                        \tag{R12}
\]
第二式结合 $\tau|_P>0$，蕴含 $P^\perp H_\tau P=0$。所以 $P$ 是 $H_\tau$ 的不变子空间，且
\[
\tau=
\frac{P\,2^{-H_\tau}P}{\operatorname{Tr}(P\,2^{-H_\tau})},
\qquad
t(\tau)=-\log_2\operatorname{Tr}(P\,2^{-H_\tau}).           \tag{R13}
\]
注意 $H_\tau$ 本身依赖未知 $\tau$，这不是一个已经求解的 Gibbs 模型。尤其 (R12) 没有说 $P$ 必须是某个已知 Hamiltonian 的最低能级空间，也没有比较不同秩、不同支持上的全局最优值。支持扩张的熵障碍正是这些条件没有自动解决的部分。

### 真实全部误差对进入哪个最优性算子

由 Kraus 表达式，可把上述算子直接写为
\[
\begin{aligned}
H_\tau={}&-2\sum_\mu w_\mu
 V^\dagger U_\mu^\dagger(\log_2B)U_\mu V\\
&+2\sum_{\mu,\nu}\sqrt{w_\mu w_\nu}
 (\log_EE)_{\nu\mu}\,
 V^\dagger U_\nu^\dagger U_\mu V.
\end{aligned}
\tag{R14}
\]
例如第二项由
$(K^c)^*(Y)=\sum_{\mu,\nu}Y_{\nu\mu}F_\nu^\dagger F_\mu$
逐项推出。式 (R14) 保留全部误差阶、物理权重、简并、重数与依赖输入的非交换环境对数。
因此下一步要约束的是这些**依赖输入的对数加权压缩**如何选择 $P$ 并决定 (R13) 的值，而不只是原始无权误差代数的跨度，或某个二阶矩。
本轮尚未用 singlet 特性证明足以限制这项非线性全阶算子的跨块比较。

## R5. 与主命题的精确距离

本轮给出了两个不同的合法增益：支持面内的相对熵镜像增益、(R10) 的支持旋转增益；谱清理还排除了可被显式删除的小特征分量。三者均由实际输入和通道直接计算，保留完整 $R,E$。

然而，为得到最终 tight bound，仍需在经过这些改进后、接近最优的联合输入上证明一个**外部局部比较**：
\[
t_{K^{\otimes2}}(\tau)
-t_K(\sigma_1)-t_K(\sigma_2)
\le C_n V(\tau)+r_n(p),
\]
其中 $\sigma_i$ 必须实际构造，$r_n$ 要满足真实 fusion 路径的有效累计尾。我们尚未证明这一式。真实最优点的所有上述增益均为零；在这些点上，该式要求的恰是新的结构性补偿，不能用一阶或二阶平稳性取代。

故本节推进的是**输入正规形、全部支持方向的可检验必要条件及数值搜索接口**，没有缩小最终容量括区，没有覆盖所有尚未支付的潜在近最优平坦码。所有平坦码的非零特征值 $1/D\ge2^{-L}>\beta^2$，所以谱清理不会消去这批核心困难对象。

## R6. 可比照的一手工具与范围

- Berta--Sutter--Walter, *Quantum Brascamp--Lieb Dualities*, https://arxiv.org/html/1909.02383v3 ，Theorem II.1、Fact II.2、Section II.3：熵的对偶、矩阵指数与一般量子张量化范围。其定理的非负系数结构不能直接代入本题带符号目标。
- He--Saunderson--Fawzi, *A Bregman Proximal Perspective on Classical and Quantum Blahut--Arimoto Algorithms*, https://arxiv.org/abs/2306.04492 ：相对光滑及镜像方法的优化背景，不能自动给非凹目标全局收敛。
- Zhu--Mao--Fang--Wang, *Geometric Optimization for Quantum Communication*, https://arxiv.org/html/2509.15106v2 ，Section 4.2：用流形变化搜索编码状态的相关工作；其有限块优化和扩展上界不证明本题有效正则化尾。
- Salek--Hayashi, https://arxiv.org/html/2610.18785v1 ，Sections 2.2--2.7、4.1--4.3：相对熵更新、支持和非凸全局保证的边界。本节 (R9)--(R13) 另给完整推导。



\clearpage

# Round 13 A：可认证的有限更新、支持处理与实际熵曲率

## 状态、用途与限制

本分支闭合候选机制的第一半：对任意输入给出不调用联合最优化 oracle 的合法有限更新及其非负改进证书。它还证明一个实际退极化 singlet 通道上的完整 BKM 曲率结论，说明最新的凸优化全局证书不能直接套到本目标。

**尚未闭合第二半**：没有证明外部局部比较得分可以由同一个改进证书支付，没有得到实际 $\mathcal G_n$ 的新有效尾界，没有改进最终容量区间。下述镜像步是相对熵几何的自含重建，不主张算法优先权。$K_4$ 仅用于严格检验候选熵曲率，不作为最终容量判据。

## 统一记号与支持约定

所有 $\log$ 均以 $2$ 为底，$\ln$ 为自然对数。对有限维信道 $K:A\to B$，固定真正的互补信道 $K^c:A\to E$，定义

\[
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho),\qquad
D(\sigma\Vert\rho)=\operatorname{Tr}\sigma(\log\sigma-\log\rho).
\tag{A1}
\]

实际问题取 $K=K_{n,p}$ 或 $K_{n,p}^{\otimes2}$，后者输入域仍是 $A_n\otimes A_n$。混态变化合法；exact-KL 是继承的优化正规形，不是要求每个中间混态都满足的附加资源限制。

设 $P=\operatorname{supp}\rho$。先在矩阵代数 $P M_A P$ 上工作。对任何 $\sigma$ 满足 $\operatorname{supp}\sigma\subseteq P$，正性给

\[
\operatorname{supp}K\sigma\subseteq\operatorname{supp}K\rho,
\qquad
\operatorname{supp}K^c\sigma\subseteq\operatorname{supp}K^c\rho.
\]

因此所有相对熵有限。输出对数取在其相关支持上，最后用 $P$ 压回输入。记

\[
G_\rho=P\bigl[\log\rho-2K^*(\log K\rho)
                       +2(K^c)^*(\log K^c\rho)\bigr]P.
\tag{A2}
\]

这是 $t$ 在该面上关于无迹方向的梯度；省略的标量项不影响更新，且

\[
\operatorname{Tr}\rho G_\rho=t_K(\rho).
\tag{A3}
\]

## 精确相对熵余项

由定义直接展开

\[
S(\sigma)-S(\rho)
=-\operatorname{Tr}(\sigma-\rho)\log\rho-D(\sigma\Vert\rho).
\tag{A4}
\]

分别对输入、Bob 与真实环境使用 (A4)，得到完全非交换的恒等式

\[
\boxed{
\begin{aligned}
t_K(\sigma)-t_K(\rho)
={}&\operatorname{Tr}(\sigma-\rho)G_\rho+D(\sigma\Vert\rho)\\
&-2D(K\sigma\Vert K\rho)+2D(K^c\sigma\Vert K^c\rho).
\end{aligned}}
\tag{A5}
\]

数据处理不等式给 $0\le D(K\sigma\Vert K\rho)\le D(\sigma\Vert\rho)$，环境同样成立。因此余项 $\mathcal R$ 满足

\[
-D(\sigma\Vert\rho)\le\mathcal R(\sigma,\rho)
\le3D(\sigma\Vert\rho).
\tag{A6}
\]

这不是 $t$ 的凹性：余项没有统一的非正符号。特别不能把切平面当作普适上界。

## 显式镜像更新与严格有限改进

### 定理 A1：支持面上的无 oracle 更新

对 $\gamma\ge1$ 定义

\[
T_\gamma(\rho)=
\frac{2^{\log\rho+G_\rho/\gamma}}
     {\operatorname{Tr}_P 2^{\log\rho+G_\rho/\gamma}},
\tag{A7}
\]

指数与迹都在 $P$ 上计算，然后嵌回 $A$。它是合法输入，且与 $\rho$ 具有同一支持。令 $T=T_\gamma(\rho)$，则

\[
\boxed{
\begin{aligned}
t_K(T)-t_K(\rho)
={}&\gamma D(\rho\Vert T)+(\gamma+1)D(T\Vert\rho)\\
&-2D(KT\Vert K\rho)+2D(K^cT\Vert K^c\rho)\\
\ge{}&\gamma D(\rho\Vert T)+(\gamma-1)D(T\Vert\rho).
\end{aligned}}
\tag{A8}
\]

**证明。** 从 (A7) 的矩阵对数得到

\[
\log T-\log\rho=G_\rho/\gamma-(\log Z)P.
\]

乘以 $T-\rho$ 并取迹，标量项消失：

\[
\operatorname{Tr}(T-\rho)G_\rho
=\gamma[D(T\Vert\rho)+D(\rho\Vert T)].
\]

代入 (A5) 即得等式；再用 $D(KT\Vert K\rho)\le D(T\Vert\rho)$ 得不等式。没有假设矩阵对易，也没有遗漏环境或参考。证毕。

默认取 $\gamma=1$，得到尤其清楚的式子

\[
t_K(T)-t_K(\rho)=D(\rho\Vert T)
 +2\{D(T\Vert\rho)-D(KT\Vert K\rho)+D(K^cT\Vert K^c\rho)\}
\ge D(\rho\Vert T).
\tag{A9}
\]

所以 $V(\rho)=D(\rho\Vert T(\rho))$ 是有限、非负、可直接计算的改进证书。这严格实现候选机制的式 (1)。

### 固定点与近最优必要条件

由 (A7)，

\[
T(\rho)=\rho\quad\Longleftrightarrow\quad
G_\rho=t_K(\rho)P.
\tag{A10}
\]

这只是支持面上的一阶驻定，不是全局最优。若 $a=\max_\sigma t_K(\sigma)$，且 $a-t_K(\rho)\le\varepsilon$，则合法性和 (A9) 仅推出

\[
D(\rho\Vert T(\rho))\le\varepsilon,
\qquad
\|\rho-T(\rho)\|_1\le\sqrt{2\ln2\,\varepsilon}.
\tag{A11}
\]

后一式为以 bit 计相对熵的 Pinsker 不等式。反向估计 $a-t(\rho)\le C V(\rho)$ 需要额外全局结构，后文给实际固定点障碍。

迭代 (A7) 的所有状态保持最初支持。由于 $-3\log d_A\le t_K(\rho)\le\log d_A$，(A8) 望远镜相加给

\[
\sum_{j=0}^{N-1}D(\rho_j\Vert\rho_{j+1})\le4\log d_A.
\tag{A12}
\]

这个有限总改进界不是容量误差证书；它只控制所选轨道的累计变化。

### 好码在自身支持上本来就接近最优

对秩 $D$ 的投影 $P$，$\pi_P=P/D$，以及任意 $\operatorname{supp}\sigma\subseteq P$，总有

\[
t_K(\sigma)\le S(\sigma)\le\log D,
\qquad
t_K(\pi_P)=\log D-2\delta_K(\pi_P).
\]

所以

\[
0\le\max_{\operatorname{supp}\sigma\subseteq P}t_K(\sigma)-t_K(\pi_P)
\le2\delta_K(\pi_P).
\tag{A12a}
\]

因此可靠的平坦码自动具有很小的支持内改进空间；其镜像残差也至多 $2\delta_K(\pi_P)$。这说明“小支持内残差”并不是全局近最优性的独有结构，也没有自动发现新的外部局部码。若要靠输入变化闭合最终 converse，支持的取向、秩的有限变化或外部重编码仍然重要。

## 任意秩输入的有代价正规化

### 精确混合公式

对任意 $\rho,\omega$ 和 $0<\lambda<1$，置 $x=(1-\lambda)\rho+\lambda\omega$。令 $J$ 为这两个输入分支的辅助数学标签，$\chi_A=I(J:A)$，输出类似定义。只把它们用于恒等式，不把标签送给 Bob。对任一线性信道 $C$，

\[
S(Cx)=(1-\lambda)S(C\rho)+\lambda S(C\omega)+\chi_C,
\quad0\le\chi_C\le h_2(\lambda).
\]

因此实际无旗标得分满足

\[
t_K(x)=(1-\lambda)t_K(\rho)+\lambda t_K(\omega)
                +2\chi_B-2\chi_E-\chi_A.
\tag{A13}
\]

从 $t=S-2I(R:E)$ 及 $0\le I(R:E)\le2S$，有

\[
-3\log d_A\le t_K\le\log d_A.
\]

所以

\[
t_K(x)\ge t_K(\rho)-L_\lambda,
\qquad
L_\lambda=4\lambda\log d_A+3h_2(\lambda).
\tag{A14}
\]

也可用可计算的更小损失 $\lambda[t_K(\rho)-t_K(\omega)]_++3h_2(\lambda)$。这不需要估计巨大的输出或环境维数。

### 定理 A2：支持安全的显式有限改进

取 $\omega=I_A/d_A$，则 $x\ge\lambda I_A/d_A$。对 $x$ 作 (A7) 的 $\gamma=1$ 更新，记 $Y=T(x)$；再定义

\[
\mathfrak T_\lambda(\rho)=
\begin{cases}Y,&t_K(Y)\ge t_K(\rho),\\\rho,&t_K(Y)<t_K(\rho),\end{cases}
\qquad
V_\lambda(\rho)=[D(x\Vert Y)-L_\lambda]_+.
\tag{A15}
\]

则两分支都是合法实际输入，且

\[
\boxed{t_K(\mathfrak T_\lambda(\rho))-t_K(\rho)
\ge V_\lambda(\rho)\ge0.}
\tag{A16}
\]

**证明。** (A9)、(A14) 给 $t(Y)-t(\rho)\ge D(x\Vert Y)-L_\lambda$。如果右侧为正，选择较高分支必为 $Y$；否则选择较高分支至少得零。证毕。

从而任意 $\varepsilon$ 近最优输入满足

\[
D(x\Vert T(x))\le\varepsilon+L_\lambda.
\tag{A17}
\]

式 (A15) 仅需要矩阵对数、指数、有限得分比较；没有用未知最优值定义 $V$ 或搜索新的联合最优输入。在精确相等无法数值决定时，可以用有理误差的得分区间实现：只有下界显示改进时才移动，并从 $V$ 扣除该显式评估误差。

### 本项目的显式误差规模

在联合域 $A_n\otimes A_n$，$d=d_n^2\le2^{2n}$。取

\[
\lambda_n=(n+1)^{-3}.
\]

利用 $h_2(z)\le z\log(e/z)$、$\log(n+1)\le n$ 与 $3\log e<5$，

\[
\begin{aligned}
L_{\lambda_n}
&\le\frac{8n+9\log(n+1)+3\log e}{(n+1)^3}\\
&\le\frac{17n+5}{(n+1)^3}
\le\boxed{\frac{17}{(n+1)^2}}.
\end{aligned}
\tag{A18}
\]

因此任意近最优输入都能移到输入谱地板

\[
x\ge\frac{I}{d_n^2(n+1)^3}
\]

以上，得分只损失 $17/(n+1)^2$。这足以让全秩对数/BKM 分析合法，归一化后的几何累计误差也显式可求和。**这项小正规化损失不等于未知补偿余项 $r_n$ 已被控制。**

实际物理长度 $L$ 时，Bob 维数是 $2^L$，标准 Pauli 环境维数至多 $4^L$；本证明始终使用真实互补输出。环境可以有公共零空间；输出对数依前述支持约定处理。全秩逻辑输入固定了相关输出支持，因而不会把公共零空间误当成正特征值。

## 向外部局部乘积混合为何尚未给出上界

给定合法局部 $\sigma_1,\sigma_2$，记 $\sigma=\sigma_1\otimes\sigma_2$，$u=t_K(\sigma_1)+t_K(\sigma_2)$。联合取 $K^{\otimes2}$。输入 $\rho_s=(1-s)\rho+s\sigma$ 的实际得分精确为

\[
t_{12}(\rho_s)=(1-s)t_{12}(\rho)+s u+2\chi_B-2\chi_E-\chi_A.
\tag{A19}
\]

若 $\rho$ 为 $\varepsilon$ 近最优输入，则 $t_{12}(\rho_s)-t_{12}(\rho)\le\varepsilon$。整理只得到

\[
t_{12}(\rho)-u\ge
\frac{2\chi_B-2\chi_E-\chi_A-\varepsilon}{s}.
\tag{A20}
\]

这是关于联合优势的**下界方向**，而最终需要上界。要把混合路线推进为 converse，必须另外证明真实加权熵使某个有限混合点产生足够的超越，或者给出另一种能够改进联合输入的变化。单独使用“已近最优”和混合恒等式不会自动提供该结论。

## 退化损失的全局凹性与实际曲率单调性

### 定理 A3：退化使目标沿输入方向变得更凸

设 $K_2=\mathcal D\circ K_1$。对 $K_1$ 固定 Stinespring 输出 $B_1E_1$；对 $\mathcal D$ 取等距嵌入 $B_1\to B_2F$。则 $K_2$ 的互补可取 $E_1F$。对所有输入，

\[
\begin{aligned}
t_{K_1}(\rho)-t_{K_2}(\rho)
&=2[S(B_1)-S(B_2)+S(E_1F)-S(E_1)]\\
&=\boxed{2[S(F|B_2)+S(F|E_1)]}.
\end{aligned}
\tag{A21}
\]

这里 $S(B_1)=S(B_2F)$。两项条件熵各自关于输入凹，因为对应输出态线性依赖输入，条件熵由强次可加性满足凹性。因此 $t_{K_1}-t_{K_2}$ 在整个输入态集上凹，$t_{K_2}-t_{K_1}$ 凸。这个证明包括边界态，不依赖 Hessian 存在。

在光滑支持面上定义自然对数 BKM 二次型

\[
g_\rho(X)=\operatorname{Tr}X\left[\int_0^\infty
 (\rho+sI)^{-1}X(\rho+sI)^{-1}\,ds\right].
\tag{A22}
\]

熵 Hessian 为 $S''(\rho;X)=-g_\rho(X)/\ln2$，所以

\[
t_K''(\rho;X)=
\frac{g_\rho(X)-2g_{K\rho}(KX)+2g_{K^c\rho}(K^cX)}{\ln2}.
\tag{A23}
\]

(A21) 意味着固定 $\rho,X$ 时，$t''$ 随信道退化单调增加。也可分别用 BKM 数据处理证明：Bob 的二次型降低，反向互补退化使真实环境的二次型升高。

对退极化参数 $p_2\ge p_1$ 且 $\eta_i=1-4p_i/3>0$，

\[
\mathcal N_{p_2}=\mathcal N_{p'}\circ\mathcal N_{p_1},
\qquad 1-4p'/3=\eta_2/\eta_1.
\]

因此 (A21)--(A23) 适用于实际 $K_{n,p}$，也适用于其固定联合输入域。

## 实际完整 $K_4$ 的严格全区间 BKM 曲率证书

### 定理 A4：全秩镜像固定点可以是严格局部极小点

令 $C_p=K_{4,p}$，$\Omega=I_2/2$，$\rho(r)=\frac12(I+r_xX+r_yY+r_zZ)$。对整个

\[
I_0=[11/100,3/25],
\]

有

\[
\boxed{\left.\frac{d^2}{ds^2}t_{C_p}(\rho(sv))\right|_{s=0}
>\frac18\|v\|_{\mathbb R^3}^2.}
\tag{A24}
\]

与此同时，$\Omega$ 是 (A7) 的全秩固定点，继承的严格谱证书给 $t_{C_p}(\Omega)<-1/8$，而所有纯输入的 $t$ 都为零。因此该固定点是严格局部最小且非全局最优。

这不是依靠一个数值采样点作最终判据：下述有理证书在一个有理端点核验严格余量，(A21) 将它解析推广到整个连续区间。它只检验优化几何，不能替代全块长 converse。

### 对称性消去交叉项

完整四-spin singlet 是 $S_4$ 的二维不可约表示。物理置换与独立同分布退极化相容，故 $t_{C_p}(U_g\rho U_g^\dagger)=t_{C_p}(\rho)$。在 $\Omega$ 处，梯度与全部 $U_g$ 对易，由 Schur 引理为标量，得到 (A10)。

可选两个换位的逻辑表示为

\[
U_{12}=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\qquad
U_{23}=\begin{pmatrix}1/2&\sqrt3/2\\\sqrt3/2&-1/2\end{pmatrix}
\]

（第二个矩阵的整体符号不影响共轭）。其共轭作用使 Bloch 空间分解为二维 $\operatorname{span}\{X,Z\}$ 与一维 $\operatorname{span}\{Y\}$。不变实二次型在前一空间为标量，两块没有交叉项。因此只需检验 $Z/2$、$Y/2$ 两个方向。

### 完整环境的极分解公式

设 $W$ 为两个正交 singlet 基向量组成的等距嵌入，Pauli 误差字权重为 $w_P$。令 $A_P=PW$，组成矩阵

\[
M_{P,(a,b)}=\sqrt{w_P}(A_P)_{ba}.
\]

那么 $C_p^c(\rho)=M(\rho\otimes I_{16})M^\dagger$。记 $H=M^\dagger M$，其极分解为 $M=U\sqrt H$；在当前实基中 $H=2\Gamma^T$，$\Gamma$ 是完整参考 Choi 态。由于 $\Gamma$ 为实对称，可以写作 $H=2\Gamma$；若采用共轭的 Kraus 索引约定，仅把输入方向转置，下面的两个二次型不变。

故真实环境在公共支持上等距等价于

\[
C_p^c(\Omega)\simeq\Gamma,\qquad
C_p^c(\Delta)\simeq2\sqrt\Gamma(\Delta\otimes I_{16})\sqrt\Gamma.
\tag{A25}
\]

没有把环境去相干成错误标签。$\Gamma$ 有 $32$ 个严格正特征值，完整保留。

### 固定谱投影给有理 BKM 系数

对本轮随附的继承源码 `inherited_k4_spectrum.py`，$\beta=C_p(\Omega)$、$\Gamma$ 的完整全参数谱与固定谱投影已经由有理矩阵多项式证明。记其正特征值为 $\beta_i,\gamma_j$，谱投影为 $B_i,E_j$。定义

\[
\ell_2(a,b)=
\begin{cases}(\log_2a-\log_2b)/(a-b),&a\ne b,\\
1/(a\ln2),&a=b.
\end{cases}
\tag{A26}
\]

则

\[
\frac{g_\beta(C_p\Delta)}{\ln2}
=\sum_{i,j}\ell_2(\beta_i,\beta_j)
\operatorname{Tr}(B_i C_p\Delta B_j C_p\Delta),
\tag{A27}
\]

由 (A25)，

\[
\frac{g_{C_p^c\Omega}(C_p^c\Delta)}{\ln2}
=4\sum_{i,j}\gamma_i\gamma_j\ell_2(\gamma_i,\gamma_j)
\operatorname{Tr}[E_i(\Delta\otimes I)E_j(\Delta\otimes I)].
\tag{A28}
\]

每项迹均非负。虽然 singlet 正交基含 $\sqrt3$，继承的固定相似变换使所有投影有理；对 $Y$ 方向两个虚因子与两个 $\sqrt3$ 因子恰好相消，系数仍为有理数。脚本逐项精确验证这些系数非负，并将全表写入证书。

对任何正有理数 $x$，写 $x=2^k y$、$1\le y\le2$，$z=(y-1)/(y+1)$。使用严格有理余项

\[
\ln y=2\sum_{j=0}^{47}\frac{z^{2j+1}}{2j+1}+R,
\qquad0\le R\le\frac{2z^{97}}{97(1-z^2)}.
\tag{A29}
\]

这给所有 $\ell_2$ 的上下界。端点 $p_-=11/100$ 的严格结果为

\[
\begin{aligned}
h_{XZ}(p_-)&\in[0.13690827241757326408,\ 0.13690827241757326409],\\
h_Y(p_-)&\in[0.15405543169491689690,\ 0.15405543169491689691].
\end{aligned}
\tag{A30}
\]

两者严格大于 $1/8$。由 (A21) 的退化损失凹性，Hessian 随 $p$ 单调增加，故 (A24) 在整个 $I_0$ 成立。$\Omega$ 梯度为零且 Hessian 正定，有限维 Taylor 定理说明它是严格局部极小。定理得证。

复核只需标准库：`python3 research_round13/variation/certify_k4_curvature.py`。浮点特征值没有参与该证书。证书不是独立同行评审；全区间结论还依赖文中已展示的解析单调性与对称性论证。

## 与最终闭合命题的精确接口

从 (A16) 可选一个实际、无 oracle 的共同对象 $\mathfrak T_\lambda,V_\lambda$。如果未来对所有相关近最优输入能构造外部局部 $\sigma_i$，并证明

\[
t_{12}(\rho)-t_K(\sigma_1)-t_K(\sigma_2)
\le C_n V_\lambda(\rho)+r_n(p),
\tag{A31}
\]

则 $\varepsilon_n$ 近最优性与 $u\le2a_n$ 确实推出

\[
\mathcal G_n(p)\le r_n(p)+(C_n+1)\varepsilon_n.
\tag{A32}
\]

(A31) 未被本分支证明。特别，不能用“镜像算法会增加分数”代替 (A31)，也不能从小 $V$ 推导小优化间隙。定理 A4 已反驳一个面向全部输入的无条件全局残差误差界；独立审查分支还给出正得分的大块支持固定点，说明只删掉负得分输入也不足以排除支持陷阱。

真正剩余的数学任务是：在外部局部基线尚未支付、且可能决定联合最优值的输入上，利用实际权重和完整算子结构证明 (A31)，或者构造另一种有限重编码并给相应支付定理。当前有限改进及谱正规化为这项任务提供了合法接口，但没有替代它。


\clearpage

# A 第二遍：有限支持重编码能否支付全部尚未覆盖的码？

**结论。** 本次直接攻实际缺口，没有得到全覆盖补偿或新的 $r_n$。可以去掉一个真实的技术障碍：高秩平坦码可在显式极小损失下修剪到可写成两局部秩之积的维数，随后存在合法的全局输入旋转把它映到任意指定的局部乘积码。真正失败之处不是维数或合法性，而是沿这次有限支持变化的真实 Bob／环境熵曲率没有所需控制。下面给精确公式；它们是失败项的定位，不算对最终上界的证明。

所有 $\log$ 以 $2$ 为底。固定实际联合域 $A_n\otimes A_n$，$d=\dim A_n$，物理长度 $L=2n$，真正联合信道记 $K$。本文件的有限变化允许任意合法输入制备，不额外要求中间输入满足 exact-KL；若原码满足 KL，下述取子码仍保留它。

## 可因子化秩的修剪引理

**引理 S1。** 任意 $1\le D\le d^2$ 都存在整数 $r_1,r_2\le d$，使

\[
D'=r_1r_2\le D,\qquad0\le D-D'\le\lfloor\sqrt D\rfloor.
\tag{S1}
\]

**证明。** 令 $h=\lfloor\sqrt D\rfloor$，$r_1=h$，$r_2=\min\{d,\lfloor D/h\rfloor\}$。若未触发 $d$ 上限，余数 $D-h\lfloor D/h\rfloor<h$。若触发，必有 $h\le d-1$；又 $D\le(h+1)^2-1=h^2+2h$，所以 $D-hd\le h$。两种情况都成立。证毕。

给秩 $D$ 的联合投影 $P$，任意选秩 $D'$ 的 $P'\le P$，则

\[
\tfrac12\|\pi_P-\pi_{P'}\|_1
=1-D'/D\le D^{-1/2}.
\tag{S2}
\]

对 $D\ge4$，实际维数的熵连续性（Bob $2^{2n}$、真实环境至多 $4^{2n}$、输入至多 $2^{2n}$）给

\[
|t_K(\pi_P)-t_K(\pi_{P'})|
\le14nD^{-1/2}+5h_2(D^{-1/2}).
\tag{S3}
\]

若 $\log D\ge cn$ 且 $c>0$，该成本在 $n$ 上指数小。若低秩代码已被某外部基线支付，则这个修剪成本不会成为剩余高率部分的主要困难。若没有那项筛选，(S3) 本身并不统一趋于零。

任意给定局部投影 $Q_i\subseteq A_n$、$\operatorname{rank}Q_i=r_i$，都存在输入域中的酉 $U$，使

\[
UP'U^\dagger=Q_1\otimes Q_2.
\tag{S4}
\]

构造方法是先把两个投影的任意正交基一一对应，再把该等距映射扩张到整个输入空间的酉。因此目标输入为实际合法的外部局部乘积，

\[
U\pi_{P'}U^\dagger=\pi_{Q_1}\otimes\pi_{Q_2},\quad
t_K(U\pi_{P'}U^\dagger)=t_{K_n}(\pi_{Q_1})+t_{K_n}(\pi_{Q_2}).
\tag{S5}
\]

这没有假设编码器必须是局部酉。它是重新制备一个合法输入的方法，而非让原协议免费执行跨 Alice/Bob 的操作。当前混态比较接口允许局部任意输入；若最终需 exact-$k_n$ 的局部比较码，仍须支付继承的局部正规形抽取误差。不能从联合 KL 条件自动推断指定秩的局部 KL 码存在。

## 必须使用移动支持的正谱 Gram，而非无限的环境相对熵

写 $\tau=WsW^\dagger$，在平坦情形 $s=I_{D'}/D'$。沿任意酉 $U$ 定义 $\tau_U=UW sW^\dagger U^\dagger$。采用 B 与主控的真实加权矩阵

\[
K^c(X)=M(X\otimes I_b)M^\dagger,\qquad
H=M^\dagger M\ge\beta I,\quad
\operatorname{Tr}_B H=I,
\quad\beta=(2p/3)^{2n}.
\]

记

\[
B_U=K(\tau_U),\qquad
F_U=(\sqrt s\,W^\dagger U^\dagger\otimes I_b)
H(UW\sqrt s\otimes I_b).
\tag{S6}
\]

$F_U$ 是固定的 $D'b$ 维正定密度矩阵，非零谱恰为真实环境谱。若 $\lambda_{\min}(s)\ge\beta^2$，有 $F_U\ge\beta^3 I$。而直接写 $D(K^c\tau_U\Vert K^c\tau)$ 通常为无限大，因为两环境支持不同；不能把这个无限量当成有限支持旋转的余项。

固定 $U=I$ 的正谱坐标为参考，令 $\Delta B=B_U-B_0$、$\Delta F=F_U-F_0$。输入谱不变，精确熵展开给

\[
\boxed{\begin{aligned}
t_K(\tau_U)-t_K(\tau)
={}&-2\operatorname{Tr}\Delta B\log B_0
   +2\operatorname{Tr}\Delta F\log F_0\\
&-2D(B_U\Vert B_0)+2D(F_U\Vert F_0).
\end{aligned}}
\tag{S7}
\]

所有量有限且使用同一个实际 $H$，保留真正权重和全部重数。该式随选定 $W,s,U$ 的坐标规范写出，整体得分差与规范无关。

**失败点。** 支持内镜像驻定和主控全方向驻定只消去 (S7) 在 $U=I$ 的一阶变化，没有给它对有限 $U$ 的符号。$H\ge\beta I$ 与 TP 边缘控制曲率的绝对值，但没有比较两个相对熵项。单独舍弃其中一个有符号项会失去可能为体积量级的代价。

## 一阶条件之后，剩下的是有限路径曲率

任取酉对数 $U=e^{iZ}$、$\|Z\|_\infty\le\pi$，令 $f(\theta)=t_K(e^{i\theta Z}\tau e^{-i\theta Z})$。若输入已满足支持方向驻定，则 $f'(0)=0$，从而

\[
f(1)-f(0)=\int_0^1(1-\theta)f''(\theta)\,d\theta.
\tag{S8}
\]

用 (S6) 的正谱模型，完整实际二阶导数是

\[
\begin{aligned}
f''(\theta)={}&-2\operatorname{Tr}B_\theta''\log B_\theta
 +2\operatorname{Tr}F_\theta''\log F_\theta\\
&+\frac2{\ln2}
 \bigl[g_{F_\theta}(F_\theta')-g_{B_\theta}(B_\theta')\bigr].
\end{aligned}
\tag{S9}
\]

主控已证明的 TP 改进常数为

\[
|f''(\theta)|\le\mathsf L\|Z\|_\infty^2,\qquad
\mathsf L=8\left[4\ell+
\frac{\beta^{-1}+\beta^{-3}}{\ln2}\right],\quad
\ell=\log(1/\beta).
\]

它仅给

\[
f(0)-f(1)\le\tfrac12\pi^2\mathsf L,
\tag{S10}
\]

随后最多用得分总范围把它截成 $O(n)$。指数曲率界没有推出所需的有效次线性余项。要由有限支持重编码闭合，需要证明对每个尚未支付的相关输入，**存在某个乘积终点**使 (S8) 的负累计成本至多 $r_n$，或以同一已定义改进 $V$ 支付。当前没有该定理。

这也说明为什么全方向驻定不是一个剩余的小技术问题：在真正的联合全局最大点，所有合法改进证书都为零，乘积终点的得分差本身就是必须控制的联合优势。把它称为“有限重编码最小能量”不会消去原难度。

## 尝试 Jensen／Gibbs 压缩也停在同一处

本次还检查了把 (S6) 视为正乘积 Choi 算子的压缩，使用 $x\log x$ 的算子凸性。Hansen–Pedersen 的 Jensen 算子不等式（arXiv:math/0204049，https://arxiv.org/abs/math/0204049 ）确实给压缩熵的单边界，但对任意联合码只给一个非负的压缩缺陷。它不比较联合最优压缩和两个重新优化的局部压缩。

更明确地，对具有不可约输入置换协变性的实际 $K_n$，记 $\Omega=I_d/d$、$B_\Omega=K_n\Omega$、$E_\Omega=K_n^c\Omega$。协变性使 $K_n^*\log B_\Omega$ 和 $(K_n^c)^*\log E_\Omega$ 都为标量，故

\[
S(B_\tau)=S(B_\Omega)-D(B_\tau\Vert B_\Omega),\quad
S(E_\tau)=S(E_\Omega)-D(E_\tau\Vert E_\Omega).
\tag{S11}
\]

这里可以明确核查压缩与数据处理缺陷的关系，而不把二者未经定义地等同。令 $P=WW^\dagger$、$W:\mathbb C^D\to A_n$ 等距，并记

\[
\mathsf H=M^\dagger M,\quad
\mathsf H_P=(W^\dagger\otimes I_b)\mathsf H(W\otimes I_b),\quad
f(x)=x\log_2x,
\quad c=\frac1d\operatorname{Tr}f(\mathsf H),\quad
c_P=\frac1D\operatorname{Tr}f(\mathsf H_P).
\tag{S11a}
\]

$\operatorname{Tr}\mathsf H=d$、$\operatorname{Tr}\mathsf H_P=D$。互补分解说明 $E_\Omega$ 与 $\mathsf H/d$ 非零谱相同，$E_{\pi_P}$ 与 $\mathsf H_P/D$ 非零谱相同，故

\[
S(E_\Omega)=\log d-c,\qquad
S(E_{\pi_P})=\log D-c_P.
\tag{S11b}
\]

实际通道的置换协变性使 $\mathsf H$ 在输入表示与相应 Bob 表示的张量作用下不变。函数演算后取 Bob 偏迹，Schur 引理给 $\operatorname{Tr}_B f(\mathsf H)=cI_A$。定义具体的 unital CP 压缩 $\Phi_W(X)=(W^\dagger\otimes I_b)X(W\otimes I_b)$。其归一化迹 Jensen 缺陷为

\[
\frac1D\operatorname{Tr}\bigl[\Phi_W(f(\mathsf H))-f(\Phi_W(\mathsf H))\bigr]
=c-c_P\ge0.
\tag{S11c}
\]

非负性来自 $f$ 的算子凸性与 Jensen 不等式。另一方面，(S11) 与 (S11b) 给

\[
D_E=S(E_\Omega)-S(E_{\pi_P})
=\log d-\log D-c+c_P.
\]

因此只有在上述明确压缩和归一化约定下，才得到其与互补相对熵数据处理缺陷的精确等式

\[
J:=D_A-D_E=c-c_P,\qquad D_A=\log d-\log D.
\tag{S11d}
\]

于是精确得分式只是

\[
t(\pi_P)=t(\Omega)+3D_A-2(D_B+J).
\tag{S12}
\]

这恢复此前已有的协变相对熵恒等式，没有产生新上界。用“压缩缺陷非负”代替它的定量局部比较，会舍弃可能为 $\Theta(n)$ 的实际信息。普通相对熵恢复定理控制的是平均输入状态相对于 $\Omega$ 的恢复，不自动控制完整参考泄漏或构造外部局部量子码；没有在本次尝试中找到补足这一点的工具。

## 对主控问题的直接回答

有限支持重编码在合法性、秩因子化与真实环境支持方面可以完全写清，(S1)--(S7) 已闭合这些问题；B 的无损谱处理和主控旋转增益也可兼容。但对**全部尚未支付、全方向驻定且可能近最优的支持**，当前没有证明外部局部支付。剩余项明确为 (S7) 的有符号完整熵差，或等价的 (S8)--(S9) 有限路径曲率。谱地板和 TP 只给有效有限常数，没有所需渐近尺度。

本次第二遍不应记成最终容量上界的进展。它排除了把维数因子化、支持对数或一阶驻定误当作最后桥梁，并给下一次真正的结构定理保留了同一实际加权对象。


\clearpage

# C branch: external comparison with paid classicalization

**Status.** The tight rate and the all-nearoptimizer compensation remain open. This branch establishes a noncircular class certificate using externally prepared conditional inputs; an exact symmetry/concave-envelope identity showing where local optimization remains hidden; and a precise obstruction to demanding approximate classicality from normalized nearoptimality alone. These results apply to the actual singlet channel, not just an abstract entropy functional. The coverage theorem required to finish the main problem is not proved.

All logarithms are base 2. For any finite-dimensional channel K:A→B with a fixed true complement K^c:A→E, write

\[
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho),\qquad
a(K)=\max_{\rho\in\mathcal D(A)}t_K(\rho).
\tag{C1}
\]

The definition retains the entire reference: \(t=S(A)-2I(R:E)\) for a purification RA. In the actual model \(A=A_n=M_{n,0}\), \(dim A=d_n=Cat_{n/2}\), \(K=K_{n,p}\). Its true Pauli environment can be chosen to have dimension 4^n. A local state in this file always means a new input on \(A_n\), not a postselected fragment of a previously transmitted reference.

## An exact conditional-state certificate

Let \(\{|x\rangle \}_{x=1}^r\) be orthonormal vectors in \(A_1\), \(p_x>0\), and let \(\sigma _x\) be arbitrary density operators on \(A_2\). Consider the actual unflagged input

\[
\rho_{12}=\sum_{x=1}^r p_x|x\ensuremath{\rangle}\ensuremath{\langle}x|\otimes\sigma_x,
\qquad \rho_1=\sum_xp_x|x\ensuremath{\rangle}\ensuremath{\langle}x|.
\tag{C2}
\]

Let X be an auxiliary classical register used only in the proof, and define

\[
\zeta_{XB_1B_2}=\sum_xp_x|x\ensuremath{\rangle}\ensuremath{\langle}x|_X\otimes K_1(|x\ensuremath{\rangle}\ensuremath{\langle}x|)\otimes K_2(\sigma_x),
\]

with the analogous state on \(XE_1E_2\) using the true complements. Then

\[
\boxed{
t_{K_1\otimes K_2}(\rho_{12})-t_{K_1}(\rho_1)-\sum_xp_xt_{K_2}(\sigma_x)
=2I(X:B_2|B_1)_\zeta-2I(X:E_2|E_1)_\zeta.
}
\tag{C3}
\]

**Proof.** For an arbitrary ensemble \(\{p_x,\omega _x\}\), define \(\chi _C=S(\sum p_x\omega _{C,x})-\sum p_xS(\omega _{C,x})=I(X:C)\). Expanding (C1) gives the exact mixture identity

\[
t(\bar\omega)=\sum_xp_xt(\omega_x)+2\chi_B-2\chi_E-\chi_A.
\tag{C4}
\]

Each pure first input |x\ensuremath{\rangle} has \(t_{K_1}(|x\rangle )=0\), since its Stinespring output \(B_1E_1\) is pure. Product additivity of all three entropies therefore gives \(t_{12}(|x\rangle \langle x|\otimes \sigma _x)=t_{K_2}(\sigma _x)\). Orthogonality implies

\[
S(\rho_{12})=H(p)+\sum_xp_xS(\sigma_x),\quad
\chi_{A_1A_2}=H(p)=\chi_{A_1}.
\tag{C5}
\]

Subtract the instance of (C4) for \(\rho _1\) from its instance for \(\rho _{12}\). The two input Holevo terms cancel. The chain rules \(\chi _{B_1B_2}-\chi _{B_1}=I(X:B_2|B_1)\) and \(\chi _{E_1E_2}-\chi _{E_1}=I(X:E_2|E_1)\) prove (C3). No label has been sent to Bob. \ensuremath{\square}

Select \(x_*\) with \(t_{K_2}(\sigma _{x_*})\ge \sum p_xt_{K_2}(\sigma _x)\), and set

\[
\sigma_1^{\rm ext}=\rho_1,\quad \sigma_2^{\rm ext}=\sigma_{x_*},\quad
u=t_{K_1}(\sigma_1^{\rm ext})+t_{K_2}(\sigma_2^{\rm ext}).
\tag{C6}
\]

Both states are legal external local preparations. Either comparison can also be replaced by a fixed pure local state whenever its score is negative; this only increases u. Strong subadditivity gives \(I(X:E_2|E_1)\ge 0\). For any cq state, its average \(\omega _Q\) obeys \(\omega _Q\ge p_x\omega _{Q|x}\); operator monotonicity of log gives \(D(\omega _{Q|x}\Vert \omega _Q)\le -log p_x\), and summation gives I(X:Q)≤H(X). Thus H(X|Q)≥0, and classicality of X implies

\[
I(X:E_2|E_1)\ge0,\qquad
I(X:B_2|B_1)=H(X|B_1)-H(X|B_1B_2)\le H(X|B_1).
\]

Consequently

\[
\boxed{t_{K_1\otimes K_2}(\rho_{12})\le u+2H(X|B_1).}
\tag{C7}
\]

This pays a label that Bob does not yet know. If a specified POVM on \(B_1\) gives a classical estimate \(\hat X\) with error ε≤1−1/r, data processing and the classical Fano inequality give

\[
H(X|B_1)\le H(X|\hat X)\le h_2(\varepsilon)+\varepsilon\log(r-1).
\tag{C8}
\]

For completeness, let Z indicate an erroneous estimate. The chain rule for the pair (X,Z), conditioned on the estimate, gives an error-bit entropy at most \(h_2(\epsilon )\), followed by at most \(\epsilon log(r-1)\) bits: on a correct estimate X is determined, while on an error at most r−1 values remain. For r=1 the conditional entropy and the bound are zero. Thus a certified local decoder gives the fully explicit residual

\[
t_{12}(\rho_{12})\le u+2h_2(\varepsilon)+2\varepsilon\log(r-1).
\tag{C9}
\]

The decoder is used to prove an entropy bound; the comparison inputs (C6) require no communication, shared entanglement, or free environment record. If ε=0, the class is paid with zero remainder. Exact ε=0 is generally unavailable for distinct inputs through nonzero full-support depolarizing noise; the approximate version is the relevant one.

**Constructive selection.** Given explicit finite matrices and p, entropy can be bounded by rational intervals. For any rational ζ>0, choose one \(\sigma _x\) whose certified score is within ζ of the greatest score. This is a finite search even if several exact scores coincide. Add ζ to (C9). This avoids an optimizer oracle and any equality test between unknown real numbers.

### General separable ensembles retain an additional input term

If |x\ensuremath{\rangle} in (C2) is replaced by arbitrary normalized, possibly nonorthogonal |\(\psi _x\)\ensuremath{\rangle}, then exactly the same expansion gives

\[
\begin{aligned}
t_{12}(\rho)-t_{K_1}(\rho_1)-\sum_xp_xt_{K_2}(\sigma_x)
={}&2I(X:B_2|B_1)-2I(X:E_2|E_1)\\
&-I(X:A_2|A_1).
\end{aligned}
\tag{C10}
\]

The last term is nonpositive after its sign, but (C10) does not make the remaining first term small. In particular, separability by itself is not a proved coverage criterion. Keeping the exact signed expression may certify more cases than its Fano upper bound.

## Robustness for the actual joint channel

Let τ be any input on \(A_n\otimes A_n\), and suppose an explicit state ρ of form (C2) satisfies

\[
\tfrac12\|\tau-\rho\|_1\le\delta\le\tfrac12.
\tag{C11}
\]

Trace distance contracts under \(K^{\otimes 2}\) and \((K^c)^{\otimes 2}\). Audenaert's sharp continuity theorem (arXiv:quant-ph/0610146, Theorem 1) gives |S(α)−S(β)|≤Tlog(D−1)+\(h_2\)(T). Consequently the weaker bound |S(α)−S(β)|≤δ log D+\(h_2\)(δ), valid here with all actual output distances ≤δ≤1/2, gives

\[
\begin{aligned}
|t_{12}(\tau)-t_{12}(\rho)|
&\le2[2n\delta+h_2(\delta)]
 +2[4n\delta+h_2(\delta)]
 +[2\log d_n\,\delta+h_2(\delta)]\\
&\le14n\delta+5h_2(\delta),
\end{aligned}
\tag{C12}
\]

where dim \(B_1B_2\)=2^{2n}, dim \(E_1E_2\)≤4^{2n}, and \(d_n\)≤2^n. No dimension of a fictitious classical error record has replaced E. Combining (C9) and (C12), with the same lawful external preparations (C6), proves

\[
\boxed{
t_{12}(\tau)\le u+r_n,\quad
r_n=14n\delta+5h_2(\delta)+2h_2(\varepsilon)
 +2\varepsilon\log(r-1)+\zeta.
}
\tag{C13}
\]

This is already the desired compensation on this **certified input class**, without any improvement step V. Taking V=0 is valid because a noncircular direct comparison has been supplied. It does not establish that every nearoptimizer lies in this class.

For example, if all potentially optimizing inputs admitted such certificates with \(\delta \le n^{-1/2}\), \(\epsilon \le n^{-1}\), \(r\le d_n\le 2^n\), and ζ≤1, then \(r_n=O(√n)\). Its normalized geometric tail would be summable. The antecedent is **unproved**, and §5 shows why a plain rate-nearoptimality assumption cannot imply it.

### Returning to flat exact-KL local codes

The following standard flattening step is included to make the comparison loss explicit. Write a state σ on a d-dimensional input as \(\sigma =\sum _{i=1}^d\lambda _i|i\rangle \langle i|\), \(\lambda _1\ge ⋯\ge \lambda _d\ge 0\), \(\lambda _{d+1}=0\). Define

\[
\alpha_j=j(\lambda_j-\lambda_{j+1}),\quad
\pi_j=\frac1j\sum_{i=1}^j|i\ensuremath{\rangle}\ensuremath{\langle}i|.
\tag{C14}
\]

Then \(\sum \alpha _j\)=1 and \(\sigma =\sum \alpha _j\pi _j\). Let \(H_d=\sum _{i=1}^d1/i\) and \(q_i=1/(iH_d)\). Directly,

\[
D(\pi_j\|q)=\log H_d+\frac1j\sum_{i=1}^j\log i-\log j\le\log H_d.
\]

The relative entropy mixture identity gives

\[
\chi_A=\sum_j\alpha_jD(\pi_j\|q)-D(\sigma\|q)\le\log H_d.
\tag{C15}
\]

By output data processing, \(\chi _B\le \chi _A\); \(\chi _E\ge 0\). Thus (C4) implies \(t(\sigma )\le \sum \alpha _jt(\pi _j)+\chi _A\), so at least one flat \(\pi _j\) satisfies

\[
t(\pi_j)\ge t(\sigma)-\log H_d\ge t(\sigma)-\log(1+\ln d).
\tag{C16}
\]

Apply this to both comparisons in (C6). If exact-\(k_n\) comparison codes are wanted, use the **inherited** score-preserving scalar-compression extraction, which loses at most g(\(B_{n,k_n}\)) on each flat input. It yields local legal \(Q_1\),\(Q_2\) with

\[
t(Q_1)+t(Q_2)\ge u-2\log(1+\ln d_n)-2g(B_{n,k_n}).
\tag{C17}
\]

Consequently the same input class satisfies the original flat-code compensation with residual \(r_n+2log(1+ln d_n)+2g(B_{n,k_n})\), an additional explicit \(O(√n)\) cost. The exact-KL extraction is an inherited theorem, not re-proved here.

## What symmetry actually does for external comparison

Let \(U_\pi\) be the action of \(\pi \in S_n\) on \(A_n\). Schur–Weyl decomposition identifies \(A_n\) with the irreducible Specht representation of shape (n/2,n/2). Physical permutations commute with \(N_p^{\otimes n}\); hence \(K(U_\pi \sigma U_\pi †)\) is related to Kσ by the corresponding physical output unitary. The true complement is similarly covariant: relabel each Pauli error word by the same permutation. Therefore

\[
t_K(U_\pi\sigma U_\pi^\dagger)=t_K(\sigma),\qquad
\frac1{n!}\sum_{\pi\in S_n}U_\pi\sigma U_\pi^\dagger=\Omega_n:=I_{d_n}/d_n.
\tag{C18}
\]

The second identity follows from Schur's lemma and unit trace. Define the upper concave envelope over all finite input ensembles by

\[
\widehat t_K(\rho)=\sup_{\{p_j,\sigma_j\}:\,\sum_jp_j\sigma_j=\rho}
\sum_jp_jt_K(\sigma_j).
\tag{C19}
\]

Every term is ≤\(a_n\), so \(\widehat t_K(\Omega_n)\le a_n\). Conversely, compactness and entropy continuity give an actual maximizer \(\sigma _*\); its orbit ensemble in (C18) has mean \(\Omega _n\) and average score \(a_n\). Hence

\[
\boxed{\widehat t_K(\Omega_n)=a_n.}
\tag{C20}
\]

Exactly the same argument for \(S_n×S_n\), whose product action is irreducible on \(A_n\otimes A_n\), gives

\[
\widehat t_{K^{\otimes2}}(\Omega_n\otimes\Omega_n)=\widetilde a_n^{(2)},
\quad
\boxed{\mathcal G_n=\widehat t_{K^{\otimes2}}(\Omega_n^{\otimes2})-2\widehat t_K(\Omega_n).}
\tag{C21}
\]

This is an exact reformulation, not an evaluation or a new bound. It shows why a proposed algorithm that calls the optimized envelope at Ω as a cheap local primitive has retained the full local optimization. A **known** witness σ, in contrast, gives the noncircular certified lower bound \(\widehat t_K(\Omega_n)\ge t_K(\sigma)\); its orbit states are actual local inputs and can be selected without sending the orbit label.

### The symmetry label can have a linear entropy cost

Carathéodory's theorem compresses the orbit ensemble to at most \(d_n²\) orbit states with the same mean \(\Omega _n\) and the same score. This does not imply a logarithmic label cost. For any orbit ensemble with mean \(\Omega _n\),

\[
I(J:A_n)=S(\Omega_n)-\sum_jp_jS(U_j\sigma U_j^\dagger)
=\log d_n-S(\sigma)\le H(J).
\tag{C22}
\]

For σ=\(\pi _Q\), this is \(log d_n-log rank Q\). The elementary central-binomial estimate

\[
d_n=\frac{\binom n{n/2}}{n/2+1}\ge\frac{2^n}{(n+1)(n/2+1)}
\tag{C23}
\]

follows because the central coefficient is the largest among n+1 coefficients summing to 2^n. Thus if \(log rank Q\le rn\) with fixed r<1, every such orbit label obeys

\[
H(J)\ge(1-r)n-2\log(n+1).
\tag{C24}
\]

The exact entropy effect of forgetting the label is still signed:

\[
t_K(\Omega_n)-t_K(\sigma)=2\chi_B-2\chi_E-\chi_A.
\tag{C25}
\]

A small SU(2) representation carrier cannot be used to assert an O(log n) orbit-label cost on the exponentially large singlet multiplicity space.

## Why classical concave-envelope factorization needs a new quantum bridge

For any state \(\omega _{QA}\), define the conditional score

\[
t_K(A|Q)_\omega=2S(B|Q)-2S(E|Q)-S(A|Q),
\tag{C26}
\]

with Q untouched by both channel maps. If Q=J is classical, then

\[
t_K(A|J)=\sum_jp_jt_K(\omega_{A|j})\le a_n.
\tag{C27}
\]

For quantum Q no such conclusion holds. Take ω=\(\Phi _{QA}\), a maximally entangled state of Schmidt rank \(d_n\). Since QBE is pure,

\[
S(B|Q)=S(E)-\log d_n,\quad
S(E|Q)=S(B)-\log d_n,\quad S(A|Q)=-\log d_n,
\]

and therefore

\[
\boxed{t_K(A|Q)_\Phi=-t_K(\Omega_n).}
\tag{C28}
\]

For an explicit actual-model separation, use the inherited no-cloning bound \(Q(\mathcal N_p)\le1-4p\) for \(p\le1/4\). Primary provenance is Smith–Smolin–Winter, arXiv:quant-ph/0607039v3, Section IV, Eq. (35); the prior project archive reconstructs it directly with a flagged antidegradable comparison in Round12 `coverage/PPT_METHOD_GAP.md`, Eq. (P15), or Round11 `leakage/PROOFS.md`, Section 9. For every input, \(I_c(\sigma,K)\le Q(K)\le nQ(\mathcal N_p)\); also \(I_c(\sigma,K)\le S(\sigma)\), whence \(t_K(\sigma)\le I_c(\sigma,K)\). Consequently

\[
a_n\le n(1-4p),\qquad
t_K(A|Q)_\Phi\ge\log d_n-2n(1-4p),
\]

\[
\boxed{t_K(A|Q)_\Phi-a_n\ge\log d_n-3n(1-4p).}
\tag{C29}
\]

On the already inherited interval \(I_*\)=[1999/8000,19999/80000]⊂(0,1/4), 1−4p≤1/2000. Combining (C23) and (C29) yields a lower bound 1997n/2000−2log(n+1), which is linear for large n.

This is a scope obstruction, not a positive joint-gain counterexample: Φ itself is a pure joint input with score zero. It shows precisely why one cannot copy the classical factorization proof, condition on the other quantum channel's output, and then replace that conditional score by \(a_n\). A further property of the relevant nearoptimizers, or an explicitly paid residual, is indispensable.

## Coverage: rate-nearoptimality does not imply approximate classicality

The following actual-model example prevents overinterpreting (C13).

Fix p and any sequence of even n→∞. Choose even s=s(n)→∞ with s/n→0 and let ℓ=n−s. The physical product of two singlets is a singlet, hence there is a natural isometric embedding

\[
A_s\otimes A_\ell\hookrightarrow A_n
\tag{C30}
\]

on each local side. Let \(\sigma_\ell\) maximize \(a_\ell\), and define the lawful mixed input

\[
\tau_n=\Phi_{A_s^{(1)}A_s^{(2)}}\otimes\sigma_\ell^{(1)}\otimes\sigma_\ell^{(2)}
\quad\text{on }A_n\otimes A_n.
\tag{C31}
\]

The first factor is pure, so its score through \(K_s\)⊗\(K_s\) is zero for every p. On the product singlet subspace the physical channel is exactly the tensor product of the s- and ℓ-site channels. Entropy additivity gives

\[
t_{12,n}(\tau_n)=2a_\ell.
\tag{C32}
\]

By inherited superadditivity and R=lim \(a_n\)/n, one has \(a_m\)/m≤R for every m, and \(\widetilde a_n^{(2)}\le a_{2n}\le2nR\). Thus

\[
0\le\widetilde a_n^{(2)}-t_{12,n}(\tau_n)
\le2nR-2a_\ell
=2sR+2\ell\left(R-\frac{a_\ell}{\ell}\right)=o(n).
\tag{C33}
\]

So \(\tau _n\) is rate-nearoptimal: its absolute gap need not vanish, but its gap divided by n does.

For any separable state \(\omega\) across \(A_n:A_n\), its local compression onto the product subspace in (C30), followed by discarding \(A_\ell\), produces a positive separable subnormalized state on \(A_s:A_s\) with trace at most one. Equivalently, define a physical projector \(F\) that tests the encoded maximally entangled factor and is zero on the orthogonal complement of the product subspace. For a product local vector, local compression and partial trace give positive subnormalized states \(\alpha_s\) and \(\beta_s\) on \(A_s\), each of trace at most one. The expectation is
\[
\operatorname{Tr}[\Phi(\alpha_s\otimes\beta_s)]
=\operatorname{Tr}(\alpha_s^T\beta_s)/d_s
\le\operatorname{Tr}(\alpha_s)\operatorname{Tr}(\beta_s)/d_s
\le1/d_s.
\]
Convexity then gives

\[
\operatorname{Tr}(F\tau_n)=1,\qquad \operatorname{Tr}(F\omega)\le1/d_s.
\tag{C34}
\]

The variational characterization of trace distance now yields

\[
\boxed{\inf_{\omega\ {\rm separable}}\tfrac12\|\tau_n-\omega\|_1\ge1-1/d_s\longrightarrow1.}
\tag{C35}
\]

Every CQ state is separable, so the same lower bound applies to every possible basis and every CQ approximation. Nevertheless, external local comparison pays \(\tau_n\) exactly: replace the entangled \(A_s:A_s\) factor by arbitrary local pure singlets \(|\alpha\rangle\) and \(|\beta\rangle\), retaining \(\sigma_\ell\) on each side. The legal local states have scores \(a_\ell\) and \(a_\ell\), so their sum equals (C32).

This example shows why the correct structural target should permit removing or paying for score-neutral entangled factors before demanding a classical description. It does **not** refute a structural theorem for absolute \(\epsilon _n\)-nearoptimizers with \(\epsilon _n\)→0, nor the proposed external-local compensation. A proof that uses only normalized nearoptimality to assert \(\delta _n\)→0 in (C11) would be false.

### The Round12 all-subcode family is also almost maximally far from separable

The inherited Round12 family \(P_m\) has every normalized vector |ψ\ensuremath{\rangle} in its range supported on \(C^{2^m}\)⊗\(C^{2^m}\), with S(\(\psi _1\))≥m−3. If q is its largest Schmidt probability, elementary entropy maximization with that largest probability gives

\[
S(\psi_1)\le h_2(q)+(1-q)\log(2^m-1)\le1+(1-q)m.
\]

Thus \(q\le4/m\). For a unit product vector \(|uv\rangle\), if \(P_m|uv\rangle\ne0\), put \(|\psi\rangle=P_m|uv\rangle/\|P_m|uv\rangle\|\). Then

\[
\langle uv|P_m|uv\rangle=|\langle uv|\psi\rangle|^2\le q\le4/m.
\tag{C36}
\]

Product vectors outside the supporting \(C^{2^m}\) factors only reduce the expectation. Therefore every separable ω on the full \(A_n\):\(A_n\) obeys Tr(\(P_m\omega\))≤4/m. Since Tr(\(P_m\pi _{P_m}\))=1,

\[
\boxed{\inf_{\omega\ {\rm separable}}\tfrac12\|\pi_{P_m}-\omega\|_1\ge1-4/m.}
\tag{C37}
\]

The family is externally paid by inherited local codes, so this does not refute a hybrid scheme that first screens such inputs using external baselines. It does exclude an unqualified approximate-CQ coverage claim even for the already studied positive-score physical family.

## What remains for the final tight bound

The noncircular quantity supplied by this branch is the actual residual in (C3), or the explicit class upper bound (C13), with explicit legal local states. The branch has not connected that residual to the mirror improvement V from A, nor shown that it has an effective summable tail over all nearoptimizers. There is no newly certified final capacity interval.

An actionable combined target is: after any **paid** removal or replacement of structures such as (C31), either produce (C13) with a summable normalized error, or bound the surviving signed conditional-information residual by \(C_nV\)+\(r_n\) using the true weighted channel. The word “paid” matters: an exact entropy identity, a concave envelope at Ω, or conditioning on a quantum output does not supply this theorem.

This retains the advantage of the Gaussian concave-envelope viewpoint—study extremizers and factorization—while identifying the missing quantum inequality rather than assuming it.


\clearpage

# C second pass: local reencoding of a quantum correlated core

**Outcome.** There is a useful exact conditional lemma beyond CQ inputs. It permits arbitrary local code isometries, constructs legal external local inputs, removes a pure spectator exactly when its output correlations do not involve the data references, and leaves an explicit signed quantum residual in the general case. It does not show that every unpaid support-stationary optimizer has the required representation or that its residual is small.

This pass uses only the entropy chain rule, conditional-entropy concavity, and mutual-information data processing. The relevant primary context is Geng–Nair/Nair concave-envelope factorization (classical conditioning), and Hirche–Rouzé–Stilck França's distinction between classical and complete quantum comparisons; sources are listed in LITERATURE.md. No classical factorization theorem is imported as a quantum theorem.

All logarithms are base 2. \(K_i\) is the actual local \(K_{n,p}\), including its full physical embedding. Every quantum input below is prepared on the same \(A_n\) as in the main problem.

## S1. Arbitrarily encoded pure core: exact lawful local witnesses

Suppose that an input is supplied in the form

\[
\tau=(U_1\otimes U_2)
  (\omega_{C_1C_2}\otimes\sigma_{D_1}\otimes\sigma_{D_2})
  (U_1\otimes U_2)^\dagger,
\tag{S1}
\]

where ω is pure, \(U_i:C_i\otimes D_i\to A_n\) are local isometries, and \(\sigma _{D_i}\) are arbitrary mixed states. The \(U_i\) may mix the core and data in any way. In particular we do **not** assume that \(K_i\circ Ad_{U_i}\) factorizes over \(C_i\) and \(D_i\), or that \(U_i\) is a physical permutation.

Let \(R_i\) purify \(\sigma _{D_i}\). Since ω is pure, the independent pair \(R_1R_2\) is the entire purification reference of τ. Send the encoded input through the actual \(K_1\)⊗\(K_2\) and call its reference/output state \(\Omega _{R_1R_2B_1B_2}\). Define the data coherent information

\[
\iota_i=-S(R_i|B_i)_\Omega,
\qquad
\Lambda=I(R_1B_1:R_2B_2)_\Omega-I(B_1:B_2)_\Omega.
\tag{S2}
\]

The distinction in terminology is essential: the full local input marginal contains the mixed core \(\omega _{C_i}\). The quantity \(\iota _i\) uses only its data reference \(R_i\) and need not equal \(I_c\) of that mixed local input with a full purification. We will compare it with actual fully purified inputs next.

Diagonalize each core marginal,

\[
\omega_{C_i}=\sum_j q_{ij}|\alpha_{ij}\rangle\langle\alpha_{ij}|,
\quad q_{ij}>0,
\]

and prepare the finite list of genuine local inputs

\[
\xi_{ij}=U_i
 (|\alpha_{ij}\rangle\langle\alpha_{ij}|\otimes\sigma_{D_i})U_i^\dagger.
\tag{S3}
\]

The reference \(R_i\) now purifies each whole input \(\xi _{ij}\), because its core is pure. Thus

\[
t_{K_i}(\xi_{ij})=-2S(R_i|B_i)_{ij}-S(\sigma_{D_i}).
\tag{S4}
\]

Introduce a proof-only classical label \(J_i\) for the list (S3), and define

\[
c_i=I(J_i:R_i|B_i)\ge0.
\tag{S5}
\]

Its unflagged average \(R_iB_i\) state is exactly the \(R_iB_i\) marginal of Ω. Conditional entropy gives the exact identity

\[
\begin{aligned}
c_i&=S(R_i|B_i)_\Omega
 -\sum_jq_{ij}S(R_i|B_i)_{ij},\\
\sum_jq_{ij}t_{K_i}(\xi_{ij})
&=2\iota_i+2c_i-S(\sigma_{D_i}).
\end{aligned}
\tag{S6}
\]

Select a greatest-score member \(\xi _i^{\rm ext}\) of each finite list. It follows that the two legal, fully purified local comparison inputs have total score

\[
u=\sum_i t_{K_i}(\xi_i^{\rm ext})
\ge2\iota_1+2\iota_2+2c_1+2c_2
 -S(\sigma_{D_1})-S(\sigma_{D_2}).
\tag{S7}
\]

A fixed pure state can replace a negative-score member to increase u further. The list and its output matrices are explicit from ω,\(U_i\),\(\sigma _i\). As in C13, a finite interval search can select a score within any prescribed ζ>0 of the best, adding ζ to the eventual residual. No local optimizer oracle or free transmitted label is used.

The joint input entropy is \(S(\sigma _{D_1})+S(\sigma _{D_2})\). The complete reference is \(R_1R_2\), so

\[
t_{K_1\otimes K_2}(\tau)
=-2S(R_1R_2|B_1B_2)_\Omega
 -S(\sigma_{D_1})-S(\sigma_{D_2}).
\tag{S8}
\]

Expanding four entropies gives

\[
-S(R_1R_2|B_1B_2)+S(R_1|B_1)+S(R_2|B_2)=\Lambda.
\tag{S9}
\]

Combining (S7)–(S9) proves the promised direct output-score comparison:

\[
\boxed{
t_{K_1\otimes K_2}(\tau)-u
\le2[\Lambda-c_1-c_2].
}
\tag{S10}
\]

This is a genuine external reencoding statement. The nonnegative \(c_i\) quantify an actual local gain obtained by choosing a pure core component. They can compensate a quantum joint advantage even when the raw marginal score is negative.

### S1.1 An explicit upper bound in terms of core entropy

There is a useful exact expansion

\[
\Lambda=I(R_1:B_2|B_1)+I(B_1:R_2|B_2)
 +I(R_1:R_2|B_1B_2)\ge0.
\tag{S11}
\]

Before local encoding/noise, the two laboratories \(R_1D_1C_1\) and \(R_2D_2C_2\) have mutual information \(I(C_1:C_2)_\omega\). Local isometries and channels, followed by local discarding, therefore give

\[
I(R_1B_1:R_2B_2)\le I(C_1:C_2)_\omega
=2S(\omega_{C_1}).
\tag{S12}
\]

As \(I(B_1:B_2)\ge 0\) and \(c_i\ge 0\), (S10) implies

\[
\boxed{
t_{12}(\tau)\le u+4S(\omega_{C_1})
\le u+4\log\chi,
}
\tag{S13}
\]

where χ is the Schmidt rank of the pure core. The exact residual (S10) can be much smaller than this entropy budget.

For example, if a certified representation has \(\chi \le n^c\), the bound costs at most \(4c log n\), regardless of how entangled the physical input looks or how \(U_i\) mix its local logical factors. This is beyond approximate-CQ comparison. It remains a class theorem because a representation with polynomial χ has not been established for all unpaid nearoptimizers.

### S1.2 Pure spectators are eliminated without an entropy-of-entanglement penalty

Suppose \(K_i\circ Ad_{U_i}\) actually factorizes into a core channel and a data channel. Then Ω is a tensor product of its correlated core outputs and the independent data/reference outputs. In that case

\[
I(R_1B_1:R_2B_2)=I(B_{C_1}:B_{C_2})
=I(B_1:B_2),\qquad c_1=c_2=0.
\tag{S14}
\]

Thus Λ=0 and (S10) pays the input exactly, even if the core has volume-law entanglement and its distance from every separable state tends to one. This includes C31. It also includes a pure joint state with no data factors, since \(R_1\) and \(R_2\) are then trivial. Therefore the conditional lemma avoids the false demand that raw rate-nearoptimal inputs be approximately classical.

For arbitrary local \(U_i\), however, Λ measures core correlations that have become correlations involving the data references. There is no proved inequality forcing \(\Lambda \le c_1+c_2\) on all support-stationary inputs. That is the precise surviving quantum part.

## S2. Mixed correlated core, with the full additional reference paid

Now allow arbitrary mixed \(\omega _{C_1C_2}\) in (S1), purified by \(R_0\). The full reference of the joint input is \(R_0R_1R_2\). Keep the same Ω,\(\iota _i\),Λ,\(c_i\) and the same legal local witnesses (S3), tracing out \(R_0\) only when defining the displayed data-reference marginal.

The input entropy is S(ω)+\(S(\sigma _{D_1})+S(\sigma _{D_2})\). The conditional-entropy chain rule gives

\[
\begin{aligned}
I_c(\tau,K_1\otimes K_2)
&=-S(R_0R_1R_2|B_1B_2)\\
&=-S(R_1R_2|B_1B_2)
 -S(R_0|R_1R_2B_1B_2).
\end{aligned}
\]

Hence exactly the same local construction proves

\[
\boxed{
t_{12}(\tau)-u
\le2[\Lambda-c_1-c_2]+J_0,
\quad
J_0=-2S(R_0|R_1R_2B_1B_2)-S(\omega).
}
\tag{S15}
\]

The Araki–Lieb inequality implies \(-S(R_0|Q)\le S(R_0)=S(\omega )\), so \(J_0\le S(\omega )\). Mutual-information data processing still gives \(I(R_1B_1:R_2B_2)\le I(C_1:C_2)_\omega\). Consequently

\[
\boxed{
t_{12}(\tau)\le u+2I(C_1:C_2)_\omega+S(\omega).
}
\tag{S16}
\]

In particular, a known mixed-core representation with
\(2I(C_1:C_2)+S(\omega )=O(log n)\) yields a summable normalized class bound. Dropping \(R_0\) from (S15) would be an incorrect purification reduction; the term \(J_0\) is precisely its correction.

If the physical channel factorizes into core and data channels, \(\Lambda =c_1=c_2=0\) and \(J_0\) equals the actual joint core score \(t_{core}(\omega )\). This recovers the elementary core-plus-independent-data comparison and shows that a mixed core generally cannot be removed for free.

## S3. Approximate representations and exact-KL local comparisons

If the actual input τ is within trace distance δ≤1/2 of a state η with representation (S1), C12 gives the additional cost

\[
|t_{12}(\tau)-t_{12}(\eta)|\le14n\delta+5h_2(\delta).
\]

For a pure core, the fully explicit result is therefore

\[
\boxed{
t_{12}(\tau)\le u+4\log\chi+14n\delta+5h_2(\delta)+\zeta.
}
\tag{S17}
\]

The more accurate residual \(2[\Lambda -c_1-c_2]\) may replace \(4log\chi\). The mixed-core version replaces it by the signed S15 expression or by the upper budget \(2I(C_1:C_2)+S(\omega )\).

The local \(\xi _i^{\rm ext}\) are actual states on \(A_n\). If the original flat exact-KL formulation is required, apply C14–C17: add \(2log(1+ln d_n)+2g(B_{n,k_n})\) to the residual and obtain legal flat exact-\(k_n\) local codes. All these errors are explicit; the new comparison did not assume that arbitrary logical \(U_i\) preserve a physical product decomposition.

## S4. Coverage and the precise remaining obstruction

The pure-core class (S1) is not a universal normal form for bipartite mixed inputs. For a pure core of Schmidt rank χ, restrict \(C_i\) to its support and \(D_i\) to the support of \(\sigma _i\). An isometry requires \(\chi  rank(\sigma _i)\le d_n\) on each side. Therefore

\[
\operatorname{rank}\tau=\operatorname{rank}(\sigma_1)\operatorname{rank}(\sigma_2)
\le d_n^2/\chi^2.
\tag{S18}
\]

In particular a full-rank entangled state on \(A_n\otimes A_n\) has no such pure-core representation: full rank forces \(\chi =1\), and (S1) is then a product state. A spectral floor alone therefore cannot imply this pure-core normal form. The self-consistent Gibbs equations involve the actual input-dependent \(H_\tau\) and have not been shown to add the missing localizable-encoding property.

The mixed-core extension does admit a universal **trivial** representation, but it gives no reduction: choose \(C_i=A_n\), \(D_i\) one-dimensional, \(U_i\) the identity and ω=τ. Then \(R_1\),\(R_2\) are trivial, \(c_i=\Lambda =0\), every local candidate is pure so u=0, and the full-reference correction is exactly \(J_0=-2S(R_0|B_1B_2)-S(\tau )=t_{12}(\tau )\). Equation (S15) then reads \(t_{12}(\tau )\le t_{12}(\tau )\). A useful mixed-core theorem therefore needs an actual compressed core, a small certified core budget, or another paid structure; bare existence of a mixed-core representation is not progress.

For a general joint encoder W from logical factors to \(A_n\otimes A_n\), a low operator-Schmidt expansion is not enough to declare \(W=(U_1\otimes U_2)(|\omega \rangle \otimes I)\). Local contractions or postselection in such an expansion can change both the input spectrum and its true reference; their success probability and score loss would require a separate theorem. This branch does not assume such a conversion.

There are now two exact places for a substantive next bridge:

1. Construct a **paid** representation or decomposition of each unpaid absolute nearoptimizer into classes controlled by S15/S17, with a summable accumulated cost.
2. On a supported class for which S1 is known, prove

\[
2[\Lambda-c_1-c_2]+J_0
\le C_nV(\tau)+r_n(p)
\tag{S19}
\]

using the actual weighted channel and the explicit lawful improvement V. At a genuine optimizer V=0, this requires a new bound on data-reference correlations after local encoding; Gibbs stationarity by itself supplies no such estimate.

The S15 residual is directly computable from the actual encoded state and its true complete reference. It is not the unknown optimal gap renamed: the finite local witness lists are displayed, the Jensen gains \(c_i\) are actual local reencoding gains, and each remaining correlation has an explicit output-state definition. Nevertheless, no all-nearoptimizer inequality S19 or effective fusion tail has been proved.

## S5. An exact erasure-channel benchmark: the residual can be genuinely positive

This is an **outside-model benchmark**, not a counterexample for \(K_{n,p}\). It proves that one cannot discard the S10 residual using only conditional-entropy identities or degradability. The channel family is the standard qubit erasure channel; primary provenance is Bennett–DiVincenzo–Smolin, *Capacities of Quantum Erasure Channels*, arXiv:quant-ph/9701015v2. The small tilted-score example is derived completely below and is not claimed as a new capacity result.

Use a distinct parameter e for erasure probability:

\[
\mathcal E_e(X)=(1-e)X\oplus e\operatorname{Tr}(X)|\mathrm{er}\rangle\langle\mathrm{er}|.
\tag{S20}
\]

Erasure patterns are physically visible in this channel. Orthogonal branch entropies cancel between Bob and the true complement, giving for every input σ on L qubits

\[
I_c(\sigma,\mathcal E_e^{\otimes L})
=\sum_{G\subseteq[L]}(1-e)^{|G|}e^{L-|G|}
 [S(\sigma_G)-S(\sigma_{G^c})].
\tag{S21}
\]

For L=2, the one-survivor terms cancel identically for **every** two-qubit state:

\[
I_c(\sigma,\mathcal E_e^{\otimes2})=(1-2e)S(\sigma),
\qquad t(\sigma)=(1-4e)S(\sigma).
\tag{S22}
\]

Thus \(a(\mathcal E_e^{\otimes2})=0\) for all \(e\ge 1/4\), with a pure input attaining zero.

Now take a shared pure core \(\Phi _{12}\), independent data \(I_3/2\), and a fixed pure padding qubit 4. The local blocks are {1,3} and {2,4}. Use local \(U_1=CNOT\) from core qubit 1 to data qubit 3, and \(U_2\) the identity. The resulting three-active-qubit density operator is the flat rank-two code state

\[
\tau_{123}=\tfrac12(|v_0\rangle\langle v_0|+|v_1\rangle\langle v_1|),
\quad
|v_0\rangle=(|000\rangle+|111\rangle)/\sqrt2,
\quad
|v_1\rangle=(|001\rangle+|110\rangle)/\sqrt2.
\tag{S23}
\]

It is exactly of the pure-core form (S1), with Schmidt rank \(\chi =2\) and only one nontrivial independent data source. Direct partial traces give

\[
S(\tau_{123})=1,\quad S(\tau_i)=1\ (i=1,2,3),\quad
[S(\tau_{12}),S(\tau_{13}),S(\tau_{23})]=[1,2,2].
\tag{S24}
\]

For example, \(\tau _{12}\) is the equal mixture of |00\ensuremath{\rangle} and |11\ensuremath{\rangle}, while \(\tau _{13}=\tau _{23}=I_4/4\). Substituting in (S21) yields

\[
\begin{aligned}
I_c(\tau_{123},\mathcal E_e^{\otimes3})
&=(1-e)^3-e^3+2e(1-e)(1-2e)\\
&=(1-2e)(1+e-e^2),\\
t(\tau_{123})&=1-2e-6e^2+4e^3.
\end{aligned}
\tag{S25}
\]

The fourth qubit is pure and product, so its score is zero. Hence (S25) is also the four-use joint score for the two identical local channels \(K=E_e^{\otimes 2}\). The derivative of the last polynomial is −2−12e(1−e)<0 on [0,1]. At e=13/50 its exact value is 2261/15625. We therefore have the **whole-interval** strict separation

\[
\boxed{
\max_{\sigma}t_{K}(\sigma)=0,
\qquad
t_{K\otimes K}(\tau_{123}\otimes|0\rangle\langle0|_4)
\ge\frac{2261}{15625}>0,
\quad e\in[1/4,13/50].
}
\tag{S26}
\]

The channel is degradable throughout this interval. Its complement is \(\mathcal E_{1-e}\). With \(q=1-e\), define the CPTP map on the Bob direct sum by
\[
\mathcal D_e(X\oplus z|\mathrm{er}\rangle\langle\mathrm{er}|)
=(e/q)X\oplus[z+(1-e/q)\operatorname{Tr}X]|\mathrm{er}\rangle\langle\mathrm{er}|.
\]
The coefficients are nonnegative for \(e\le1/2\), and direct composition gives
\[
\mathcal D_e\mathcal E_e(\rho)
=e\rho\oplus q|\mathrm{er}\rangle\langle\mathrm{er}|
=\mathcal E_{1-e}(\rho).
\]
Here \(e/(1-e)\) is the probability that an unerased qubit is retained by the degrading map; its additional erasure probability is \((1-2e)/(1-e)\). This does not contradict coherent-information additivity: \(t=2I_c-S\) is a different objective. At \(e=1/4\), the local two-use objective is even identically zero, while the four-use objective already has a positive value.

For a numerical-scale illustration that is still exact rational arithmetic, at e=13/50 the S2–S6 quantities for the displayed core spectral lists are

\[
\iota_1=719/2500,\quad c_1=481/2500,\quad
\Lambda=17797/62500,\quad c_2=\iota_2=0.
\]

The list-selected local score is −1/25 on the first block and zero on the other. Then \(2(\Lambda -c_1)\)=2886/15625 exactly equals the joint score minus that list baseline. Replacing the first local input by a pure state raises its score to zero and still leaves the positive joint score in (S26). Thus no choice of external local inputs can universally make the S10 residual zero for arbitrary channels.

Compactness also guarantees a genuine global joint maximizer. Its value is at least the positive quantity in (S26), whereas every external local score is at most zero. Thus an assertion with zero residual and V=0 at global optima would fail for this erasure benchmark on the actual global optimizer, not merely on the displayed trial code. This is a fixed-block statement: tensoring the example does not keep the reoptimized larger local optimum equal to zero, so no asymptotic linear gain is asserted.

The certificate `\(certify_erasure_core\).py` uses rational density matrices, exact partial-trace flat-spectrum identities, and polynomial coefficients. It verifies (S23)–(S26) without numerical eigenvalues or parameter sampling. The interval statement follows from the analytic derivative sign and exact endpoint value. This benchmark identifies a real remaining quantum-coding mechanism; the actual weighted depolarizing/singlet structure must supply additional information if it is to rule out or compensate an analogous mechanism asymptotically.

## S6. A conditional fusion-tail corollary with explicit constants

This paragraph quantifies the value of the class result **if its missing optimizer coverage were proved**. It does not assert that coverage. Suppose a specified computable threshold \(n_0\) is given, and uniformly in p in a fixed compact interval, for every even \(n\ge n_0\) and every ε>0 there exists an ε-optimal joint input with an S17 certificate satisfying \(\chi \le n^c\), \(\delta \le n^{-1/2}\), and ζ≤1, for a fixed known c. Then \(h_2(\delta )\le 1\) and S17 give

\[
\mathcal G_n(p)\le g(n):=14\sqrt n+4c\log(n+1)+6.
\tag{S27}
\]

Indeed, its local score is at most \(2a_n\), the optimization gap adds ε, and taking \(\epsilon \downarrow 0\) proves (S27).

For \(N\ge max(4096,n_0)\), follow the inherited real shifted-fusion descent \(L_{i+1}=m(L_i)\), with parent steps \(L_i>2N\), terminal \(L_q\in [N,2N]\), and \(L_{i+1}\le 3L_i/4\), and put j=q−i≥1. Then \(L_i\ge (4/3)^jN\) and

\[
\frac{g(m(L_i))}{L_i}
\le\frac{14}{\sqrt{L_i}}+
  \frac{4c\log(L_i+1)+6}{L_i}.
\]

The functions \(x^{-1/2}\) and log(x+1)/x decrease for x>0. Also (4/3)^jN+1≤(4/3)^j(N+1). Summing the three geometric series gives the effective path bound

\[
\boxed{
\sum_{i<q}\frac{g(m(L_i))}{L_i}
\le
\frac{14(3+2\sqrt3)}{\sqrt N}
+\frac{4c}{N}\left[3\log(N+1)+12\log(4/3)\right]
+\frac{18}{N}.
}
\tag{S28}
\]

Here \(\sum _{j\ge 1}\)(3/4)^{j/2}=3+2√3, \(\sum _{j\ge 1}\)(3/4)^j=3, and \(\sum _{j\ge 1}\)j(3/4)^j=12. The bound is independent of the number of fusion steps and the initial block length. It can be inserted directly into the already inherited capacity bracket \(R_N\le R\le R_N+E_fus(N)+E_g(N)\).

This makes the payoff of a genuine controlled-core coverage theorem precise. A large pure spectator may instead be paid by S14 with zero residual, so requiring a small Schmidt rank of every raw input would be an unnecessary and false strengthening. The actual goal is a paid reduction or a small signed S15 residual on the remaining inputs. Neither is established here for all relevant nearoptimizers.


\clearpage

# Round 13 D: actual entropy barriers and the precise force of the proposed bridge

Status: all statements labelled D13.1–D13.6 below are proved here. They are an independent audit of the new proof architecture, not a proof of the final effective capacity tail. The full Pauli channel, complete singlet input, true complement, and complete purification are retained. All logarithms are base two.

## D13.1. A uniform rank-expansion barrier in the actual channel

Let `W:C^d -> (C^2)^{tensor L}` be any isometry and

\[
K=\mathcal N_p^{\otimes L}\circ\operatorname{Ad}_W,
\qquad 0<p\le1/4,
\qquad t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho).
\]

No code assumption is needed. The local singlet channel has `L=n,d=d_n`; the actual joint channel has `L=2n,d=d_n^2`, with the product singlet embedding. Write

\[
q=4p/3,\qquad \mu_{L,p}=(q/2)^L=(2p/3)^L.
\tag{D1}
\]

The one-site channel is `(1-q)id+q R`, where `R(X)=Tr(X)I_2/2`. In the product expansion the all-reset term is `q^L R^{tensor L}`; all other terms are completely positive. Consequently

\[
K(\rho)\succeq \mu_{L,p}I_{2^L}
\quad\hbox{for every input state }\rho.
\tag{D2}
\]

Let `rho,sigma` have orthogonal supports and put `rho_s=(1-s)rho+s sigma`, `0<s<1`. Let `chi_A,chi_B,chi_E` be the Holevo quantities of the two-element ensembles at the respective systems. Entropy of an orthogonal direct sum gives

\[
\chi_A=h_2(s),
\]

while linearity of both output maps gives the exact identity

\[
t_K(\rho_s)-t_K(\rho)
=s[t_K(\sigma)-t_K(\rho)]+2\chi_B-2\chi_E-h_2(s).
\tag{D3}
\]

The label in this identity is a mathematical ensemble label. It is not supplied to Bob in the physical score.

Here is a useful completely explicit bound on `chi_B`. Set `b=K(rho)`, `c=K(sigma)`, `b_s=(1-s)b+s c`. Expanding all relative entropies directly gives Donald's identity

\[
\begin{aligned}
\chi_B
&=(1-s)D(b\Vert b_s)+sD(c\Vert b_s)\\
&=sD(c\Vert b)-D(b_s\Vert b)\\
&\le sD(c\Vert b)\le s\log(1/\mu_{L,p}).
\end{aligned}
\tag{D4}
\]

The last inequality follows from `S(c)>=0` and `log b >=log(mu) I`. This calculation is finite because of (D2). Also `chi_E>=0`, and `t_K(sigma)<=S(sigma)<=log d`: the first inequality is `I_c<=S`, or equivalently `t=S-2I(R:E)<=S`.

Combining these facts proves

\[
\boxed{
t_K(\rho_s)-t_K(\rho)
\le s C(\rho)-h_2(s),\qquad
C(\rho)=\log d-t_K(\rho)+2L\log\frac3{2p}.
}
\tag{D5}
\]

The number `C(rho)` is nonnegative since `t(rho)<=log d`. Since `h_2(s)>=s log(1/s)`,

\[
0<s\le 2^{-C(\rho)-1}
\quad\Longrightarrow\quad
t_K(\rho_s)\le t_K(\rho)-s.
\tag{D6}
\]

This proves a rank-expansion barrier for **every** input, including positive-score inputs: adding a sufficiently small, orthogonally supported component decreases the tilted score. The statement concerns this legal mixing direction; it does not assert that a general rank-deficient input is a local maximum against rotations within its rank stratum.

### Pure-state local-maximum manifold

For a pure input `psi`, the isometric output `BE` is pure, so `t(psi)=0`. For any mixed `tau`, choose an eigenvector `psi` of its largest eigenvalue and write

\[
\tau=(1-s)\psi+s\sigma,\qquad
s=1-\lambda_{\max}(\tau),\qquad \psi\sigma=0.
\]

The preceding bound gives, uniformly over the orientation of `psi`,

\[
0<1-\lambda_{\max}(\tau)\le
\varepsilon_{L,p,d}:=
2^{-\log d-2L\log(3/(2p))-1}
\quad\Longrightarrow\quad
t_K(\tau)\le-[1-\lambda_{\max}(\tau)]<0.
\tag{D7}
\]

Thus every pure state is a local maximum, with strict negativity at nearby mixed inputs. It is not an isolated strict local maximum: other pure states arbitrarily close have the same score zero. On a compact noise interval `p>=p_->0`, replace `p` in the displayed radius by `p_-` for a common explicit radius. The radius may be exponentially small in physical length; positivity, rather than a rate claim, is its use here.

## D13.2. Actual positive-score witnesses on a whole parameter interval

The traps above are not merely global maxima of a useless channel. A self-contained actual-channel lower bound demonstrates positive scores.

For any input `rho`, the physical Bob output is a mixture of unitary conjugates of `W rho W^dagger`, hence entropy concavity implies

\[
S(K\rho)\ge S(\rho).
\tag{D8}
\]

Take the physical Pauli Stinespring isometry with Kraus operators `F_e=sqrt(w_e) U_e W`. The diagonal entries of its actual environment state are

\[
\langle e|K^c(\rho)|e\rangle
=\operatorname{Tr}(F_e\rho F_e^\dagger)=w_e.
\]

Dephasing this environment in the Pauli-index basis can only increase entropy, so

\[
S(K^c\rho)\le H(w)=L H_4(p),\qquad
H_4(p)=h_2(p)+p\log3.
\tag{D9}
\]

There is no replacement of the true environment by a readable error label: (D9) is an entropy upper bound obtained by mathematical dephasing. Equations (D8)–(D9) yield

\[
\boxed{t_K(\rho)\ge S(\rho)-2L H_4(p).}
\tag{D10}
\]

For `0<p<=1/4096` the elementary bound `h_2(x)<=x log(e/x)` gives

\[
H_4(p)\le p\log(3e/p)
\le \frac1{4096}\log(3e\cdot4096)
<\frac{16}{4096}=\frac1{256}.
\tag{D11}
\]

The middle monotonicity follows by differentiation of `x ln(3e/x)`, whose derivative is `ln(3/x)>0` in this range. For the strict inequality, `e<3` and `9*4096=36864<65536=2^16`. For example `e<=49/18<3` follows by bounding the tail of its exponential series geometrically. These are whole-interval analytic inequalities, not pointwise numerical tests.

In the actual `n`-spin singlet space, `d_n=Cat_{n/2}` and the full maximally mixed input `Omega_n=I_{d_n}/d_n` satisfies

\[
t_{K_{n,p}}(\Omega_n)>\log d_n-n/128.
\tag{D12}
\]

For `j>=1`, `Cat_{j+1}/Cat_j=(4j+2)/(j+2)>=2`, hence `Cat_j>=2^{j-1}`. For even `n>=4`, therefore `log d_n>=n/2-1>=n/4`, and

\[
\boxed{a_n(p)\ge t(\Omega_n)>31n/128>0,
\quad 0<p\le1/4096.}
\tag{D13}
\]

These conservative feasible scores are not claims of improved known capacity rates. They show that the pure-state local maxima in (D7) are strictly suboptimal on an entire actual parameter interval.

## D13.3. Extensive positive-score face-fixed points can also be suboptimal

This strengthens the audit beyond pure inputs and beyond zero scores.

Let `n=4m`, `m>=2`. Product singlets on `m` groups of four physical spins span a legal subspace

\[
\mathcal S_m=A_4^{\otimes m}\subseteq A_{4m},
\qquad \dim\mathcal S_m=2^m.
\]

Let `P_m` be its projection in the full input `A_n` and define

\[
\omega_m=P_m/2^m.
\tag{D14}
\]

The channel restricted to this face is exactly `K_{4,p}^{tensor m}`. Thus additivity of entropy on the product state gives `t(omega_m)=m t_{K4}(I_2/2)`.

### Symmetry gives face stationarity, with no assumed logical-Pauli covariance

In the standard real four-spin singlet basis

\[
\begin{aligned}
s_0&=(0101-0110-1001+1010)/2,\\
s_1&=(2\,0011+2\,1100-0101-0110-1001-1010)/(2\sqrt3),
\end{aligned}
\]

the physical swaps `(12)` and `(23)` act by

\[
D_{12}=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\qquad
D_{23}=\begin{pmatrix}1/2&\sqrt3/2\\\sqrt3/2&-1/2\end{pmatrix}.
\tag{D15}
\]

An operator commuting with `D12` is diagonal; commuting also with `D23` makes its two diagonal entries equal. Thus the commutant is scalar. For independent permutations in the `m` four-spin blocks, repeated application of the same fact shows that the commutant on `S_m` is scalar. This is an explicit proof of the needed irreducibility.

The physical tensor depolarizing channel is covariant under these physical permutations: they permute Pauli words without changing their weights. In the physical Stinespring representation the same permutation merely permutes the actual environmental Pauli-index basis. Thus `t` is invariant under the corresponding input representation on `S_m`.

At `omega_m` the score is differentiable relative to the face. Indeed the input is positive on `S_m`, Bob is positive by (D2), and the environment has fixed support on this face: if `X` is a state on `S_m`, then `X<=2^m omega_m`, hence `K^c(X)<=2^m K^c(omega_m)`. The entropy logarithm is therefore taken on this fixed output support. Invariance makes the restricted derivative commute with every block permutation; the preceding commutant calculation makes it scalar. Consequently

\[
Dt(\omega_m)[H]=0
\quad\hbox{for every Hermitian }H=P_mHP_m,\ \operatorname{Tr}H=0.
\tag{D16}
\]

In particular, an exact entropic mirror step restricted to this face fixes `omega_m`, for any finite positive step coefficient. If the step has form `exp(log omega_m+gamma G)/Tr exp(...)`, a scalar restricted `G` cancels on normalization.

There is a stronger first-order statement: the **full support-orientation commutator also vanishes**. Define the actual operator from the root's orientation normal form,

\[
\mathsf H_\tau=-2K^*(\log B)+2(K^c)^*(\log_E E),
\quad B=K\tau,\ E=K^c\tau,
\tag{D16a}
\]

where the environment logarithm is restricted to its support and extended by zero. Since `omega_m` is invariant under independent physical permutations within each block, covariance shows that both terms of `mathsf H_{omega_m}` commute with those permutations on the entire input `A_n`.

To see directly that this preserves `S_m`, let `J_j` be the total physical spin in block `j`. For four spin-one-half particles,

\[
J_j^2=\sum_{1\le a<b\le4}\Pi_{ab}^{(j)},\qquad
P_{j,0}=\frac{(J_j^2-2I)(J_j^2-6I)}{12}.
\tag{D16b}
\]

The first equality follows from `Pi_ab=2 S_a dot S_b+I/2`; the possible eigenvalues of `J_j^2` are `0,2,6`, so the polynomial is precisely the block spin-zero projection. Thus any operator commuting with all the swaps commutes with `P_{j,0}`, and hence with `P_m=product_j P_{j,0}` restricted to the global singlet input. On `P_m`, its action is scalar by (D15). It follows that

\[
[\omega_m,\mathsf H_{\omega_m}]=0.
\tag{D16c}
\]

Therefore these examples obey both the support-face first-order condition and the root's full support-orientation first-order condition. They are still not asserted to be ambient local maxima: second-order orientation changes may matter. The point is that even both first-order residuals vanishing does not certify global near-optimality.

### Positive score and a rigorous linear gap to an explicit external input

Apply (D10) first to `omega_m`, with `S=m,L=4m`, and then to `Omega_n`, with `S=log Cat_{2m}`. Using (D11),

\[
31m/32<t(\omega_m)\le m,
\tag{D17}
\]

\[
t(\Omega_n)>\log\mathrm{Cat}_{2m}-m/32
\ge63m/32-1.
\tag{D18}
\]

It follows that

\[
\boxed{
a_n-t(\omega_m)\ge t(\Omega_n)-t(\omega_m)
>31m/32-1>0,
\quad m\ge2,\quad 0<p\le1/4096.
}
\tag{D19}
\]

The right side is linear in physical length. Every object here belongs to the actual full singlet model.

There is also a finite rank-expansion barrier toward this **explicitly better** input. Write `r=2^m`, `d=d_n`, and

\[
\Omega_n=\frac rd\omega_m+\left(1-\frac rd\right)\omega_m^\perp,
\qquad
\omega_m^\perp=\frac{I-P_m}{d-r}.
\]

For `m>=2`, `d>r`: `Cat_{2m}>=2^{2m-1}>2^m` for `m>1`. The path

\[
(1-s)\omega_m+s\Omega_n
=(1-u)\omega_m+u\omega_m^\perp,
\quad u=s(1-r/d),
\tag{D20}
\]

starts by decreasing the score by (D5)–(D6), even though its endpoint improves it by (D19). A small-step monotone rank-enlargement rule cannot escape along this path. A genuine finite global line search can jump over the barrier; this theorem does not exclude it.

For the actual joint domain `A_n tensor A_n`, use `omega_m tensor omega_m` and the legal comparator `Omega_n tensor Omega_n`. The support-group argument repeats, and

\[
\widetilde a_n^{(2)}-t_{12}(\omega_m\otimes\omega_m)
>31m/16-2.
\tag{D21}
\]

This avoids substituting the larger full `A_{2n}` for the allowed joint domain. Independent permutations on all `2m` inner blocks give the vanishing full orientation commutator in the joint problem too.

The examples are **not** counterexamples to the proposed compensation interface: external local choices `sigma_1=sigma_2=Omega_n` already pay the joint score. Their force is that a small mirror residual, even for extensive positive scores, is not a global near-optimality certificate. They also show why a support-sensitive theorem needs a coverage argument, not merely differentiability and a good spectral floor.

## D13.4. What the candidate improvement-to-compensation bridge really requires

Freeze `n,p` and abbreviate `F=t_{K tensor K}`, `A=max F`, `a=max t_K`. Suppose that for every input in a class containing a global maximizer there are legal local comparison states, a legal joint change, and numbers `V>=0,C>=0,r>=0` with

\[
u=t_K(\sigma_1)+t_K(\sigma_2)\le2a,
\quad F(\mathfrak T\tau)-F(\tau)\ge V(\tau),
\quad F(\tau)-u\le CV(\tau)+r.
\tag{D22}
\]

At a global maximizer `tau_*`, legality forces `V(tau_*)=0`; therefore

\[
\boxed{\mathcal G_n=A-2a\le A-u(\tau_*)\le r.}
\tag{D23}
\]

Conversely, if `G_n<=r`, choose two actual local maximizers (which exist by finite-dimensional continuity), set `u=2a`, `T=id`, `V=0`. Then (D22) holds for every joint input. Thus the purely existential interface (D22), with unrestricted comparison-state selection, is equivalent to the original bound `G_n<=r`.

This observation is a logical audit, not an objection to a constructive proof. The desired new content must be an explicit noncircular construction of `T,V,sigma_i` from actual channel structure with an independently proved small residual. Smoothness of `F`, finite ascent, symmetry stationarity, or a formal renaming of the joint optimum gap does not supply it.

For an `epsilon`-optimal input, legality gives `V<=epsilon`. Consequently

\[
\mathcal G_n=A-2a
\le\epsilon+[F(\tau)-u]
\le(C+1)\epsilon+r.
\tag{D24}
\]

If `C_n` is computable, even large growth can be paid by an effective choice of `epsilon_n`. This does not pay the physical residual `r_n` or establish its accumulated fusion tail.

There is an essential distinction between two proposed statements:

1. A global optimization error bound `A-F(tau)<=C V(tau)` fails for local-improvement residuals that vanish at the pure traps of (D7), and also for a support-restricted mirror residual at the positive-score face traps of (D19).
2. The weaker compensation bound `F(tau)-u(tau)<=C V(tau)+r` is **not** refuted by these examples, because an external comparator can already pay their scores. The remaining hard inputs are those not paid by an explicit external baseline and not globally improvable by the chosen lawful search.

## D13.5. Coverage and resource audit rules used for the other branches

The operational object under examination is one-way noisy-EPR transmission with the inherited rate equality to unassisted depolarizing quantum capacity. The following checks are mathematical necessities for any claimed closure.

* A theorem on low scores or known-good-code examples is credited as a coverage gain only if it eliminates previously uncovered candidates that could determine the maximum. The traps here clarify a failure of a proposed certificate; they do not bound the difficult near-optimal class.
* A classical ensemble label in an entropy identity is not a free flag in the physical score. All scores in this file use the unflagged mixture and its actual purification. No protocol with two-way selection is used.
* A legal mixed-state variation need not remain in the exact-KL projector variety. Conversely, any later appeal to a KL normal form must include the inherited score/entropy extraction error.
* `A_n tensor A_n` and full `A_{2n}` have different optimizations. Statement (D21) explicitly stays in the former.
* `G_n/n ->0` is already known qualitatively from the inherited operational limit. Neither a stationarity certificate nor fixed-block computability supplies an effective accumulated error along the shifted fusion path.
* A summable normalized residual, or a direct effective accumulated-path certificate with the same fixed noise parameter along each path, is required to obtain a genuine effective capacity bracket.

## D13.6. Result classification

Established in this branch: uniform actual rank-expansion entropy barriers; a pure local-maximum manifold on every positive-noise block; explicit whole-interval positive witnesses; extensive positive support-face fixed points with vanishing full orientation residual and an explicit linear global optimization gap; and the exact logical equivalence of a purely existential compensation interface to the bound it is intended to prove.

Not established: a counterexample to the final sublinear compensation target; a new all-near-optimizer bound; an effective modulus for the physical fusion tail; a new optimized capacity interval; or the final tight rate. The stronger support traps are paid by external local reoptimization, so they sharpen the design requirements without closing the main converse.


\clearpage

# 主控整合：哪些步骤已经闭合，哪些仍等价于核心难题

## I1. 继承目标与本轮成功判据

仍研究单向 Alice 到 Bob 的 noisy-EPR rate。噪声参数为总非单位 Pauli 概率，不使用 $p=1/5$ 作为证明判据。
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad p\in I\Subset(0,1/4).
\]
$A_n=M_{n,0}$、$d_n=\mathrm{Cat}_{n/2}$、$K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}$，联合输入是 $A_n\otimes A_n$。

保留之前经过审查、但本轮未逐项重新证明的操作归约：
\[
R(p)=\sup m/n=D_\to(\rho_p)=Q(\mathcal N_p)
=\lim_{n\to\infty}a_n(p)/n,
\]
\[
a_n=\max_\tau t_{K_{n,p}}(\tau),\qquad
\widetilde a_n^{(2)}=\max_{\tau\in\mathcal D(A_n\otimes A_n)}
t_{K_{n,p}^{\otimes2}}(\tau),\qquad
\mathcal G_n=\widetilde a_n^{(2)}-2a_n.
\]
本轮没有重新声称核验原始 9.30 文章和全部历史压缩包中的所有底层证明。继承档案完整保留在随附源码包中。

$\mathcal G_n/n\to0$ 已由继承极限与
$0\le\mathcal G_n\le a_{2n}-2a_n$ 定性推出。因此本轮只把以下内容算作正面闭合：所有潜在最优输入的**有效**补偿，或同一容量的完备有效上括区。本轮没有达到这一成功判据。谱正规形、合法比较类和严格路线排除分别计入，不能混称新的 tight converse。

## I2. 新的精确支持正规形

本轮 B 和主控共同证明，真实联合通道长度 $L=2n$ 时，令
$\beta=(2p/3)^{2n}$。每个精确最大点 $\tau_*$ 具有
\[
\lambda_{\min}^+(\tau_*)>\beta^2,\qquad
\lambda_{\min}^+(E_*)>\beta^3.
\]
并满足主控 (R12)：
\[
P^\perp H_{\tau_*}P=0,\qquad
\log_2\tau_*+P H_{\tau_*}P=t_{12}(\tau_*)P,
\]
\[
H_\tau=-2(K^{\otimes2})^*\log_2B
+2((K^c)^{\otimes2})^*(\log_EE).
\]
它将全部实际误差对的输入相关对数权重写清，并给出了非循环的必要条件。

因此，一个更窄而仍足够的待证目标可定义为以下**平稳类补偿命题**。令 $\mathfrak S_{n,p}$ 是满足上述谱地板、支持不变性及自洽式的全部输入。若能从每个 $\tau\in\mathfrak S_{n,p}$ 明确构造两个局部输入，使
\[
t_{12}(\tau)\le t_K(\sigma_1)+t_K(\sigma_2)+r_n(p),       \tag{I1}
\]
且 $r_n$ 有所需累计尾，则 $\mathcal G_n\le r_n$。这是因为 $\mathfrak S_{n,p}$ 包含实际最大点，不需要先分类全部平坦码。

(I1) **尚未证明**。D 的正率、线性次优族也在此类中，且可由显式外部局部基线支付；这说明必须保留外部比较，不可把平稳类等同于最优类。正规形对所有物理嵌入成立，尚未提供 singlet 特性所需的跨块补偿。

## I3. 共同有限改进接口闭合到哪一步

A 给出支持内镜像改进，主控给出支持旋转改进，B 给出支持缩减改进。它们可以顺序组合为合法的有限输入变化；每一项使用实际通道，无全局优化器调用。

若对相关输入已有
\[
t_{12}(\mathfrak T\tau)-t_{12}(\tau)\ge V(\tau)\ge0
\]
以及真正新的比较不等式
\[
t_{12}(\tau)-u(\tau)\le C_nV(\tau)+r_n,\qquad
u=t(\sigma_1)+t(\sigma_2)\le2a_n,
\]
那么对 $\varepsilon_n$ 近最优输入确有
\[
\mathcal G_n\le r_n+(C_n+1)\varepsilon_n.                 \tag{I2}
\]
第二条仍开放。D 已证明：若只要求存在 $u,\mathfrak T,V$，这一说法与原 $\mathcal G_n\le r_n$ 等价。新内容只能来自明确构造和结构估计，不能来自对未证优化量的重新命名。

谱缓冲和数值选择可以加入显式 $\zeta_n$。只要 $C_n$ 是明确可计算的有限常数，可以取足够小的 $\varepsilon_n,\zeta_n$，把所有这类技术误差之和控制为
\[
e_n\le(n+1)^{-2}.
\]
这只是说明技术精度可支付，绝不说明物理余项 $r_n$ 已小。

## I4. 这些技术误差确实可以接入真实 fusion 尾

继承的移位 fusion 在 $N\ge4096$、$L>2N$ 时给子长度 $m(L)$，满足
\[
L/2\le m(L)\le3L/4,
\quad
a_L\le2a_{m(L)}+27\sqrt{L\log_2(L+1)}+\mathcal G_{m(L)}.
\]
沿 $L_{i+1}=m(L_i)$ 下降，终点 $L_q\in[N,2N]$。若
$\mathcal G_n\le r_n+e_n$ 且 $e_n\le(n+1)^{-2}$，则
\[
\sum_{i<q}\frac{e_{m(L_i)}}{L_i}
\le\sum_{i<q}\frac4{L_i^3}
\le\frac4{N^3}\sum_{j\ge1}(3/4)^{3j}
=\frac{108}{37N^3}<\frac3{N^3}.                          \tag{I3}
\]
因为倒推 $L_i\ge(4/3)^{q-i}L_q\ge(4/3)^{q-i}N$。此界不逐尺度改变 $p$。

所以若将来真正证明
\[
\sup_{p\in I}\sup_{\text{fusion paths}}
\sum_{i<q}\frac{r_{m(L_i)}(p)}{L_i}
\le E_r(N)\to0
\quad\hbox{有效},                                      \tag{I4}
\]
便有
\[
R_N(p)\le R(p)\le R_N(p)+E_{\rm fus}(N)+E_r(N)+3/N^3,   \tag{I5}
\]
\[
R_N=\max_{\substack{N\le r\le2N\\r\ {\rm even}}}a_r/r.
\]
为使历史常数可直接复核，令 $x=2N$，
\[
E_{\rm fus}(N)=37\sqrt{\frac{\log_2(x+1)}x}
\left[
1+\frac2{\ln(4/3)}
 \left(1+\frac1{\ln(x+1)}\right)
\right].
\]
这是继承的终端归一化与 fusion 求和界。技术误差 (I3) 已闭合，真实 $E_r$ 仍未构造；(I5) 目前是条件性括区，不能报告为新容量区间。

## I5. 外部重优化的新正面比较及未覆盖部分

C 已显示：对编码表示
\[
\tau=(U_1\otimes U_2)
(\omega_{C_1C_2}\otimes\sigma_{D_1}\otimes\sigma_{D_2})
(U_1\otimes U_2)^\dagger,
\]
可把每个核心边缘的谱纯态分量与同一个数据态编码，形成显式有限局部候选列表。择其较好者得到合法外部输入，且
\[
t_{12}(\tau)-u
\le2(\Lambda-c_1-c_2)+J_0.                              \tag{I6}
\]
$\Lambda=I(R_1B_1:R_2B_2)-I(B_1:B_2)$，
$c_i=I(J_i:R_i|B_i)\ge0$ 是实际局部选择增益；
$J_0=-2S(R_0|R_1R_2B_1B_2)-S(\omega)$ 保留混态核心的完整参考。

纯核心时 $J_0=0$，若其 Schmidt 秩为 $\chi$，
\[
t_{12}(\tau)-u\le4\log_2\chi.
\]
纯纠缠旁观因子与数据的物理通道若分离，$\Lambda=c_i=0$，故无须支付其纠缠熵。一般混态核心可取整个原输入，但那时 $J_0=t_{12}(\tau)$，恒等式变成同义反复。真正缺口是：为尚未支付的平稳／近最优输入找到受控表示，或直接控制 (I6) 的有符号参考相关项。

这比强行要求所有输入近似 CQ 更合适。C 的旁观纠缠构造已严格证明：仅由 $o(n)$ 的 rate deficit，不能推出到可分或 CQ 集的距离趋零。绝对 $\varepsilon_n\to0$ 近最优情形没有被该反例否定。

## I6. 真正推进近最优研究的负面结论

B 第二遍证明：
\[
\widehat D_f((\operatorname{id}_R\otimes K^c)\rho
\Vert(\operatorname{id}_R\otimes K^c)\sigma)
=\widehat D_f(\rho\Vert\sigma).
\]
这里是 maximal $f$-divergence，非 Umegaki 量。对固定真实边缘的 BS 相关散度，
\[
\widehat I_{\rm marg}(R:E)
=\log_2\sum_{\lambda_i(\tau)>0}\lambda_i(\tau)^{-1},
\qquad
\widehat I_{\rm marg}-I(R:E)\ge2t(\tau).
\]
因此在任意已认证正率区间上，每个绝对近最优输入都留下线性差；不是一个可由近最优性去掉的坏例子。任何主张该 BS 量能以 $o(n)$ 误差替换目标泄漏的路线已被否定。它没有排除真正估计 Umegaki/BKM、保留广延非交换缺陷的路线，也没有排除优化比较态的其他 Rényi 构造。

## I7. 下一次集中研究的具体交付标准

四路仍应围绕同一未证比较，而不是各自再增加低阶例子：

| 分支 | 具体对象 | 必须交付 |
|---|---|---|
| 支持与重编码 | (R12)--(R14) 的实际自洽平稳支持；有限乘积终点变化 | 对尚未支付类别的有限代价上界或严格反例，不能只有初始梯度 |
| 全阶熵核 | B 的实际 BKM／RLD 差及非交换对数核 | 与同一个外部局部得分连接的有符号比较；不能把广延缺陷丢掉 |
| 外部局部比较 | (I6) 的候选列表、$\Lambda,c_i,J_0$ | 全覆盖的付费正规形，或对剩余参考相关项的有效上界 |
| 独立审查 | 最大点覆盖、实际域、参考与累计尾 | 精确量词、常数和资源审查；近最优结论须直接针对该类 |

主控用 (I4) 检查每一个余项。若结果仅是更准确的 Choi 表示、更多平稳条件或一个已被外部基线支付的例子，就不能记作最终 converse 的正面收紧。有效容量括区仍需 (I4)；解析 tight 公式还需匹配可达构造。



\clearpage

# 跨领域工具的最后核查：哪些转换保留目标

本节给出工具适用范围和一个与 CV 化直接相关的精确检验。它不新增容量上界。

## X1. 完全有界多指标范数：有用的新工具，尚缺目标字典

Fawzi--Kochanowski--Rouze--Van Himbeeck,
*Additivity and Chain Rules for Quantum Entropies via Multi-index Schatten Norms*,
https://arxiv.org/html/2502.01611v2 ，Theorems 4.7、4.11、4.16 及 Corollaries 4.6、4.9，证明了相关完全有界范数的乘法性，以及带任意量子辅助系统和特定线性约束的优化 sandwiched 条件 Rényi 熵可加性。这里的辅助系统必须保留在公式中。

本轮没有找到把
\[
2S(B)-2S(E)-S(A)
\]
在**同一个完整输入纯化**下的优化，等价地写成该文一个已满足全部前提的范数优化的字典。不能把输出条件熵优化中的辅助系统删掉，再把所剩量识别为 $a_n$。C 的量子条件分数反例和擦除通道基准说明这类目标替换会改变问题。

另一方面，B 的 BS 障碍针对 maximal divergence 和固定边缘比较，**并未排除**该文 sandwiched Rényi / operator-valued Schatten 工具。若下一步使用它，应直接展示：输入域、辅助系统、正负熵系数、$\alpha\to1$ 极限以及相对于真正 $t$ 的比较误差。当前只将其记录为值得进一步研究的工具，没有导入一个未经证明的 tight 结论。

## X2. 只保留集体模式会把本题变成常值信道

该结论解释为什么 CV 化必须分辨全部 singlet 重数，而不能只保留总自旋或置换平均后的变量。

令 $U_\pi^A$ 是 $S_n$ 在 $A_n=M_{n,0}$ 上的不可约 Specht 作用，$U_\pi^B$ 为物理输出上的置换。定义对应 twirl
\[
\mathcal T_A(X)=\frac1{n!}\sum_\pi U_\pi^A X(U_\pi^A)^\dagger,\quad
\mathcal T_B(Y)=\frac1{n!}\sum_\pi U_\pi^B Y(U_\pi^B)^\dagger.
\]
由 Schur 引理和通道协变性，
\[
\mathcal T_A(\tau)=I_{d_n}/d_n=\Omega_n,\qquad
\boxed{\mathcal T_B\circ K_{n,p}(\tau)=K_{n,p}(\Omega_n).} \tag{X1}
\]
因此任何仅依赖置换 twirl 后输出的转换 $C_n$ 都满足
\[
C_n\circ K_{n,p}(\tau)=C_n(K_{n,p}(\Omega_n)),
\]
是输入无关的 replacement channel。这样的有效模型对传输未知量子态的容量为零。

特别，总自旋 $J_x,J_y,J_z$ 的多项式均与全部物理置换对易；其统计属于上述不可分辨输入的集体信息。在 singlet 输入上 $J_\alpha V_n=0$。一个只从这类集体可观测量建立的 Gaussian/CV 模型，没有保留指数维的重数自由度。该结论不针对包含其他、能分辨重数的 CV 编码。

错误转换的近似代价也能严格量化。设某有效模型已经是 replacement channel，后续接任意合法确定性解码到一个 $D$ 维目标输入，仍是 replacement channel $\mathcal R_\sigma$。以 $D$ 维最大纠缠态测试，理想输出为 $\Phi_D$，实际为 $I_R/D\otimes\sigma$，其与 $\Phi_D$ 的重叠为
\[
\operatorname{Tr}\left[\Phi_D(I_R/D\otimes\sigma)\right]=1/D^2.
\]
故
\[
\frac12\|\Phi_D-I_R/D\otimes\sigma\|_1\ge1-1/D^2,\qquad
\frac12\|\operatorname{id}_D-\mathcal R_\sigma\|_\diamond
\ge1-1/D^2.                                             \tag{X2}
\]
当 $D$ 随块长增长时，误差趋向一，而不是零。结合 D/B 在实际连续低噪声区间的正率编码，(X1) 类型模型不可能以 vanishing operational error 描述那些编码。

(X1) 使用的不可约性正是 C18--C20；不是新增关于某种未指定 CV 方法的普适不可能性结论。它只排除一个明确的丢重数转换。真正的函数—表示—算子迁移应保留 $M_{n,0}$ 的逻辑算子、全部噪声压缩，以及 BKM 对数权重；这一要求比总自旋的中心极限图像更强。

## X3. 文献中的 Gaussian 因子化为什么值得借鉴，为什么尚不能导入

Geng--Nair, https://arxiv.org/html/1202.0097v1 ，Section 2 的倍增、旋转与上凹包络方法，研究极值分布在可控变换下的因子化。这个研究策略适合本题的“近最优输入 + 有限重编码”视角。然而其经典条件分布仍是合法局部输入；量子输出条件化后不自动具有这项性质。C28--C29 给出实际 Kn 的线性条件得分超越，C 第二遍则把需要支付的量明确为 $\Lambda-c_1-c_2$ 与 $J_0$。

Berta--Sutter--Walter, https://arxiv.org/html/1909.02383v3 ，Section II.3 也明确说明一般量子 Brascamp--Lieb 数据不自动张量化。De Palma--Trevisan, https://arxiv.org/html/2105.05627v2 ，Theorem 1 则是在特定 bosonic quadrature 数据、正系数和能量/有限熵条件下的量子记忆定理。不能仅凭“条件熵”或“Gaussian”名称把本题带符号、任意码输入的目标归入其中。

本轮的可操作判断是：保留这些跨领域工具；下一步只接受具有精确目标字典与显式比较代价的迁移。没有找到字典时，工具相关性应标作启发，而非已经完成的证明。



\clearpage

# 一手文献检索与使用范围索引

检索日期：2026-10-20。本轮先检索，后提出各分支证明。表中是实际核查过的相关章节、定理或摘要，不声称逐页精读全部论文，也不声称完成穷尽的新颖性检索。分支的 LITERATURE.md 保留更详细检索记录；本表不用会话内检索 ID 作为永久引用。

| 方向／一手来源 | 核查位置 | 实际使用与不能越过的边界 |
|---|---|---|
| Salek--Hayashi, *Relative-Entropy Geometry and Convergence in Nonconvex Wiretap Optimization*, https://arxiv.org/html/2610.18785v1 | Sections 1.3、2.2--2.7、4 | 相对熵余项、有限更新、支持面收敛；一般非凸情形没有全局容量保证 |
| Liu--Hayashi, *Conditions for Global Optimality in Quantum Arimoto--Blahut Algorithms*, https://arxiv.org/html/2609.09731v1 | Theorem 12、Theorems 15--16 | 全局误差证书的凸目标前提必须保留，本题没有自动满足 |
| Ramakrishnan--Iten--Scholz--Berta, *Computing Quantum Channel Capacities*, https://arxiv.org/abs/1905.01286 | 原文 BA 框架与 less-noisy coherent information | 不同于 $2I_c-S$，也不自动处理正则化尾 |
| He--Saunderson--Fawzi, *A Bregman Proximal Perspective on Classical and Quantum Blahut--Arimoto Algorithms*, https://arxiv.org/abs/2306.04492 | 官方摘要、相对光滑框架；全文 HTML 访问失败的分支未导入其定理 | 作为几何背景，本轮有限更新另给自含证明 |
| Fatkhullin--He, *Taming Nonconvex Stochastic Mirror Descent with General Bregman Divergence*, https://arxiv.org/abs/2402.17722 | A 分支核查非凸镜像及 PL 条件 | 全局误差界是额外结构，不能把它当作任意容量目标性质 |
| Hirche--Rouze--Stilck Franca, *On Contraction Coefficients, Partial Orders and Approximation of Capacities for Quantum Channels*, https://arxiv.org/html/2011.05949v4 | Sections 2--4、6.2 | 普通、完整、全量子排序的量词区别；未证实际 $K_n$ 的所需排序 |
| Gao--Zhao, *Tight Entropy Contraction of Generalized Quantum Depolarization*, https://arxiv.org/html/2608.19685v1 | Section 3.4、Corollary 3.10 | reset 相对条件期望的熵收缩，不等于 Bob／环境的有符号比较 |
| Hiai--Mosonyi, *Different Quantum f-divergences and the Reversibility of Quantum Operations*, https://arxiv.org/html/1604.03089v4 | Section 3.3、Theorem 3.34、Section 4.2、Example 4.8 | maximal 与 Umegaki 的支持和可恢复性区别；本轮实际通道守恒定理另行推导 |
| Geng--Nair, *The Capacity Region of the Two-receiver Vector Gaussian Broadcast Channel with Private and Common Messages*, https://arxiv.org/html/1202.0097v1 | Section 2 因子化、倍增与旋转 | 借鉴极值研究策略；经典条件分布不是任意量子条件系统 |
| Nair, *Upper Concave Envelopes and Auxiliary Random Variables*, https://chandra.ie.cuhk.edu.hk/pub/papers/manuscripts/concenve.pdf | C 核查 Section 4.1 因子化链 | 本轮显式保留量子条件残项，没有导入同一因子化 |
| Winter--Yang, *Potential Capacities of Quantum Channels*, https://arxiv.org/abs/1505.00907 | contextual 任务与 Hadamard lift | 辅助任务上界未证明收敛到同一单向量子容量 |
| Berta--Sutter--Walter, *Quantum Brascamp--Lieb Dualities*, https://arxiv.org/html/1909.02383v3 | Theorem II.1、Fact II.2、Section II.3 | 指数对偶有用；一般量子张量化失败，非负系数前提须核对 |
| De Palma--Trevisan, *The Generalized Strong Subadditivity of the von Neumann Entropy for Bosonic Quantum Systems*, https://arxiv.org/html/2105.05627v2 | Theorem 1、quadrature 数据及有限能量条件 | CV／量子记忆工具；未建立当前任意 singlet 码的精确字典 |
| Fawzi--Kochanowski--Rouze--Van Himbeeck, *Additivity and Chain Rules for Quantum Entropies via Multi-index Schatten Norms*, https://arxiv.org/html/2502.01611v2 | Theorems 4.7、4.11、4.16，Corollaries 4.6、4.9 | 完全有界多指标范数与受约束优化条件熵；辅助系统与目标不同，尚缺到 $t$ 的比较 |
| Zhu--Mao--Fang--Wang, *Geometric Optimization for Quantum Communication*, https://arxiv.org/html/2509.15106v2 | Sections 4.2、4.5 | 实际有限块编码搜索和 amortization 范围；不自动给 tilted 目标的可加性 |
| Wu--Ma--Fullwood, *On Small Perturbations of Coherent Information*, https://arxiv.org/abs/2507.16920 | D 核查 Section III、Criteria 1--3 | 支持敏感扰动的相关工作；当前还须保留负输入熵项 |
| Audenaert, *A Sharp Fannes-type Inequality for the von Neumann Entropy*, https://arxiv.org/abs/quant-ph/0610146 | Theorem 1 | 实际输入、Bob、环境维数下的连续性；本轮取 $\delta\le1/2$ |
| Smith--Smolin--Winter, *The Quantum Capacity with Symmetric Side Channels*, https://arxiv.org/html/quant-ph/0607039v3 | Section IV、Eq.35 | 已知 no-cloning 直线，概率约定与本项目相同 |
| Bennett--DiVincenzo--Smolin, *Capacities of Quantum Erasure Channels*, https://arxiv.org/abs/quant-ph/9701015 | 原始擦除分支模型 | 本轮另证有限 tilted 基准；没有把旗标擦除模型当作无旗标退极化 |
| Hansen--Pedersen, *Jensen's Operator Inequality*, https://arxiv.org/abs/math/0204049 | 算子凸压缩形式 | A 第二遍完整推导其特定归一化缺陷等于实际环境 DPI 缺陷；该精确字典不是新上界 |
| Koashi--Winter, *Monogamy of Entanglement and Other Correlations*, https://arxiv.org/abs/quant-ph/0310037 | C 核查纠缠与优化经典相关的取舍 | 提醒量子条件化要付费，没有借此声称全码局部化 |

额外检索线索 arXiv:2610.04831 的全文未成功取回，本轮未使用其中定理。原始 9.30 资料与更早 zip 的底层归约仍作为继承前提，已保留在第十二轮完整包，而非声称本轮全部重新验证。

本轮所有关键新公式都有附录自含推导。文献工具的项目化重建与新的范围检验不等于原创优先权声明；没有查到一项结果，也不等于证明文献中从未出现。

