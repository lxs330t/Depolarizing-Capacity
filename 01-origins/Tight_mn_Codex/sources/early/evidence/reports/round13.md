# 本轮结论：工具链已补齐数段，最终 tight rate 尚未闭合

本轮按照四路合作方案进行了两遍推导，并先检索了量子容量、非凸信息几何、经典 Gaussian 因子化、量子 Brascamp--Lieb、完全有界范数、量子统计散度与熵收缩等方向的一手文献。**最终单向 tight $\sup m/n$ 仍未证明；没有得到新的最优容量数值括区或解析公式。**

本轮最实质的收获有三类：一是对真实全块长通道建立无损谱正规形和全部支持方向的合法改进；二是把外部局部重优化推进到一类含纠缠核心的输入，并写出剩余的精确参考相关项；三是证明固定真实边缘的 BS 替换在**所有正率近最优输入**上都会留下线性误差，因而不能直接成为最终熵桥梁。后两项使“哪里还缺一条不等式”比之前更具体。

全文区分：本轮已证明、继承前提、条件性结论和未证目标。有限有理数证书只验证其明确编码的有限代数步骤；全参数、全块长结论还使用文中解析证明。交叉审查属于内部数学核查，不是外部同行评审；本报告不主张文献优先权。

## 1. 对象和符号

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

## 2. 第一项正面成果：任意输入可无损排除极小谱分量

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

## 3. 第二项成果：合法改进及全部支持方向的最优性条件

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

## 4. 本轮最直接触及近最优类别的结论：BS 替换有线性误差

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

## 5. 真实熵级核已经写出，但尚未获得所需不等式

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

## 6. 第三项正面成果：含量子核心的外部局部比较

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

## 7. 这对最终 tight bound 究竟意味着什么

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

## 8. 下一轮应真正集中在哪个命题

更合适的 focus 是：**利用实际对数加权压缩，在自洽平稳支持上证明外部局部补偿；若先做核心表示，则必须同时支付其覆盖成本。** (O10) 已给该平稳类的精确定义，(O16)--(O18) 给正确熵核，(O20) 给可用的局部比较机制。

四路后续任务应接在同一个对象上：

| 分支 | 直接任务 | 可验收交付 |
|---|---|---|
| 支持与有限重编码 | 对未被基线支付的平稳支持选择乘积终点 | 有符号有限熵代价界，不能只有初始梯度 |
| 全阶熵核 | 比较真实 BKM／RLD 差与局部选择增益 | 保留广延非交换缺陷、可进入 (O24) 的不等式 |
| 外部局部编码 | 控制核心残项或构造付费正规形 | 合法比较态、覆盖范围和显式总成本 |
| 独立审查 | 检查最大点覆盖与实际域、参考、误差 | 严格反例／证明和 fusion 累计检查 |

本轮没有理由放弃函数—表示—算子框架；需要把它从精确表示推进为**带正确熵权重的有限比较定理**。CV 化若只保留集体自旋、丢弃全部置换重数，会把实际通道变成输入无关的常值通道；主控另给了精确检验及其操作误差下界。保留重数、量子参考和对数权重是必要要求，形式上出现 Gaussian 或群卷积还不足以证明 (O24)。

## 9. 验证与完整推导的位置

本报告随后按 B（谱与真实熵结构）、B 第二遍（近最优 BS 障碍及完整交换子核）、主控（支持旋转）、A（合法更新与有限重编码）、C（局部比较与量子核心）、D（反例与独立审查）、主控（尾界与跨领域范围）收录完整证明。

源码包包含三个标准库有理数证书：实际 $K_4$ 的加权 BKM 曲率、实际四-spin 交换与 Casimir、擦除基准。另含一个明确标为 NumPy 诊断的复数非交换输入检查，用于核对真实 Gram 的转置约定、完整参考 BS 值与对数核；它不承担全参数证明。独立重放脚本及审查记录一并保留，历史第十二轮包完整附入以恢复前提。

