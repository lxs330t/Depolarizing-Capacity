# 精确分层谱正规形：把全输入 T₂ 优化归约为任意码投影

日期：2026-10-19。状态：本文定理 1–5 为已证；最后的完整码投影 converse 为未证。本文不提高原始容量数值端点，也不证明 H。

## 1. 对象、约定与结论

所有对数除 `ln` 外均以 2 为底。令 `K:A→B` 为任意有限维 CPTP 信道，`Kᶜ:A→E` 为同一个 Stinespring 等距映射的真实互补信道。输入空间维数为 `d`。定义

\[
T_2(\rho,K)=2S(K\rho)-2S(K^c\rho)-S(\rho),
\qquad a(K)=\max_\rho T_2(\rho,K).
\]

对任意非零正交投影 `P`，记 `π_P=P/Tr P`，并定义

\[
b(K)=\max_{P=P^2=P^\dagger\ne0}T_2(\pi_P,K).
\]

不同秩的 Grassmann 流形为有限个紧集的并，且有限维熵连续，因此最大值存在。纯输入的 `BE` 输出纯、`S(B)=S(E)`，所以 `T₂=0`；秩一投影也被允许，故 `a(K)≥b(K)≥0`。所有码投影均被允许：不假定稳定子、置换不变、低秩、局域乘积或整空间最大混合。

定义完全显式常数

\[
z_1=1,\qquad z_k=\frac{(k-1)^{k-1}}{k^k}\quad(k\ge2),
\qquad Z_d=\sum_{k=1}^d z_k,\quad c_d=\log Z_d.
\tag{1}
\]

**主结论：**

\[
\boxed{0\le a(K)-b(K)\le c_d\le\log H_d\le\log(1+\ln d).}
\tag{2}
\]

若 `d≤2ᴸ`，则

\[
a(K)\le b(K)+\log(1+L\ln2)\le b(K)+\log(L+1).
\tag{3}
\]

没有小本征值 cutoff、近似纯化、连续性误差、输出维数因子或失败概率。特别地，它严格加强了原先候选的 `2 log(L+1)+20` 开销。

## 2. 文献归属及适用边界

核心经典对象是 Cheuk Ting Li 的 **discrete layered entropy**：

\[
\Lambda(\lambda)=\sum_{k=1}^d\lambda_k
 [k\log k-(k-1)\log(k-1)],\quad\lambda_1\ge\cdots\ge\lambda_d.
\tag{4}
\]

文献：[Li, arXiv:2501.13736v3](https://arxiv.org/html/2501.13736v3)，Definition 1、Proposition 2（均匀分布混合表征）、Proposition 3（凹性）、Proposition 5（与 Shannon 熵的对数间隙）。层分解、`Λ` 本身及经典对数间隙均不是本轮原创。这里给出对 `T₂` 的直接应用和逐步证明，并给出自含的有限维常数 `log Z_d`；未据此主张其公开文献优先权。

与量子通信的关系：[Buscemi–Datta, arXiv:0902.0158](https://arxiv.org/pdf/0902.0158)，Theorem 1 已用任意输入子空间的平坦输入及平滑零阶 coherent information 表述 one-shot 量子容量。本轮不声称首次用码子空间表述容量。我们的具体目标是有限块 von Neumann 熵泛函 `2 I_c−S`，其与平坦输入的显式加性比较不是该 one-shot 定理可直接替代的结论。

信息谱参考：[Nagaoka–Hayashi, quant-ph/0206185](https://arxiv.org/abs/quant-ph/0206185)。它提供不依赖 iid 假设的谱观点，不自动给出这里的 H 或容量收敛速度。

量子数据处理是标准结果，可参考 [Lindblad, Commun. Math. Phys. 40, 147–151 (1975)](https://doi.org/10.1007/BF01609396)。本文只使用相对熵在 CPTP 映射下的单调性及其 Holevo 推论。

## 3. 定理 1：精确嵌套均匀分解及其熵代价

令输入的谱分解为

\[
\rho=\sum_{i=1}^d\lambda_i|i\rangle\langle i|,
\quad\lambda_1\ge\cdots\ge\lambda_d\ge0,
\quad\lambda_{d+1}=0.
\]

取

\[
P_k=\sum_{i=1}^k|i\rangle\langle i|,
\quad\pi_k=P_k/k,
\quad q_k=k(\lambda_k-\lambda_{k+1}).
\tag{5}
\]

每个 `q_k≥0`，且

\[
\sum_{k=1}^dq_k
=\sum_{k=1}^dk\lambda_k-\sum_{k=2}^{d+1}(k-1)\lambda_k
=\sum_{k=1}^d\lambda_k=1.
\]

对第 `i` 个本征向量，

\[
\sum_{k=i}^d q_k/k
=\sum_{k=i}^d(\lambda_k-\lambda_{k+1})=\lambda_i,
\]

故有**精确恒等式**

\[
\boxed{\rho=\sum_{k=1}^dq_k\pi_k.}
\tag{6}
\]

零本征值产生的 `q_k=0` 可以删掉。简并本征值内部怎样选取基均可：对应的中间 `q_k=0`，不影响等式。故秩亏、纯态、简并端点均没有奇异性。

该输入 ensemble 的 Holevo 量为

\[
\begin{aligned}
\chi_A
&=S(\rho)-\sum_kq_kS(\pi_k)\\
&=H(\lambda)-\sum_kk(\lambda_k-\lambda_{k+1})\log k\\
&=H(\lambda)-\sum_k\lambda_k
 [k\log k-(k-1)\log(k-1)]\\
&=H(\lambda)-\Lambda(\lambda).
\end{aligned}
\tag{7}
\]

这里用到 `0 log 0=0`。

### 有限维间隙的精确最大值

记

\[
u_k=k\log k-(k-1)\log(k-1),\quad
z_k=2^{-u_k},\quad\nu_k=z_k/Z_d.
\]

直接展开经典相对熵得

\[
\begin{aligned}
D(\lambda\Vert\nu)
&=\sum_k\lambda_k\log\lambda_k+\sum_k\lambda_ku_k+\log Z_d\\
&=\log Z_d-[H(\lambda)-\Lambda(\lambda)].
\end{aligned}
\]

因此

\[
\boxed{\chi_A=\log Z_d-D(\lambda\Vert\nu)\le\log Z_d.}
\tag{8}
\]

函数 `x ln x` 在 `[0,∞)` 严格凸，所以其单位长度增量 `u_k` 递增，`z_k` 递减。故 `ν` 确实是合法的递减谱，并在 `λ=ν` 达到等号。这证明

\[
\max_{\lambda_1\ge\cdots\ge\lambda_d}
[H(\lambda)-\Lambda(\lambda)]=\log Z_d.
\tag{9}
\]

此外，对 `k≥2`，

\[
z_k=\frac1k\left(1-\frac1k\right)^{k-1}\le\frac1k,
\]

所以 `Z_d≤H_d≤1+ln d`。秩为 `r` 的输入只需用 `c_r`，无需用整个输入维数 `d`。

### 只依赖实际输入熵的替代预算

Li 的 Proposition 5 还允许不用输入维数。为使适用性明确，下面重现其 Gibbs/Jensen 论证的本问题写法。对 `t>0`，取无限分布

\[
\nu^{(t)}_k=\frac{z_k^{1+t}}{Z(1+t)},\quad
Z(1+t)=\sum_{k\ge1}z_k^{1+t}.
\]

把有限 `λ` 补零，由 `D(λ∥ν⁽ᵗ⁾)≥0` 有

\[
S(\rho)-\Lambda(\rho)\le t\Lambda(\rho)+\log Z(1+t).
\]

对 `k≥2`，利用单位区间上的 Jensen 不等式，

\[
z_k^{1+t}
=2^{-(1+t)\int_{k-1}^{k}\log(ex)\,dx}
\le\int_{k-1}^{k}(ex)^{-(1+t)}\,dx.
\]

从而 `Z(1+t)≤1+e⁻⁽¹⁺ᵗ⁾/t≤1+1/(et)`。取 `t=η/Λ(ρ)`（`Λ=0` 时输入纯且代价零），得到

\[
\boxed{
S(\rho)-\Lambda(\rho)
\le \eta+\log\left(1+\frac{\Lambda(\rho)}{e\eta}\right)
\le \eta+\log\left(1+\frac{S(\rho)}{e\eta}\right),\quad\eta>0.
}
\tag{9a}
\]

因此对于有额外熵约束的输入，可以使用 `c_rank` 与 (9a) 的较小者。该补充不允许把所有输入限制为低熵；它只是按实际谱支付更精细的正规形代价。

## 4. 定理 2：Holevo 恒等式将谱代价直接接到 T₂

暂时取任意 ensemble `ρ=Σ_z p_z ρ_z`，不要求不同 `ρ_z` 正交。令

\[
\chi_X=S\left(\sum_zp_z K_X(\rho_z)\right)
-\sum_zp_z S(K_X(\rho_z)),\quad
K_A=\mathrm{id},\ K_B=K,\ K_E=K^c.
\]

熵定义直接给出

\[
\boxed{
T_2(\rho,K)-\sum_zp_zT_2(\rho_z,K)
=2\chi_B-2\chi_E-\chi_A.
}
\tag{10}
\]

由相对熵表示

\[
\chi_X=\sum_zp_zD(K_X\rho_z\Vert K_X\rho),
\]

及 CPTP 数据处理，

\[
0\le\chi_B\le\chi_A,\qquad0\le\chi_E\le\chi_A.
\]

所以

\[
T_2(\rho,K)
\le\sum_zp_zT_2(\rho_z,K)+\chi_A.
\tag{11}
\]

代入定理 1 的平坦 ensemble：

\[
\boxed{
T_2(\rho,K)
\le\sum_kq_k T_2(\pi_k,K)
+S(\rho)-\Lambda(\rho)
\le\max_{k:q_k>0}T_2(\pi_k,K)+c_{\operatorname{rank}\rho}.
}
\tag{12}
\]

取最大值即得 (2)。注意，`S−Λ` 是该输入的可计算谱损失；`c_d` 只是与输入无关的最坏上界。

### 参考系统与真实环境

式 (10) 是同一 CPTP `K` 和同一真实互补 `Kᶜ` 上的输出熵恒等式，不是在物理演化中测量输入的谱标签。对每个输入重新选取纯化只是计算互补输出熵的方式，不要求不同纯化之间接近或共享固定参考维数。

对于任意纯化 `ψ_RA` 和 Stinespring 输出 `ω_RBE`，

\[
\delta(\rho):=I(R:E)_\omega
=S(\rho)+S(K^c\rho)-S(K\rho).
\]

同一 ensemble 上的精确关系是

\[
\boxed{
\delta(\rho)-\sum_zp_z\delta(\rho_z)
=\chi_A-\chi_B+\chi_E\ge0.
}
\tag{13}
\]

并且

\[
T_2(\rho)=\sum_zp_zT_2(\rho_z)+\chi_A
-2[(\chi_A-\chi_B)+\chi_E].
\tag{14}
\]

这既表明谱混合的潜在收益至多 `S−Λ`，也明确保留了 Bob 的 Holevo 损失和环境的 Holevo 收益。不能把两者分别用互不相容的 ensemble 优化。

### 一个精确的修改目标：用分层熵替代输入熵

定义

\[
\widehat T_2(\rho,K):=\Lambda(\rho)-2\delta(\rho)
=T_2(\rho,K)-[S(\rho)-\Lambda(\rho)].
\]

嵌套分解使 `Λ(ρ)=Σ_kq_k log k`，而 (13) 给出 `δ(ρ)≥Σ_kq_kδ(π_k)`，因此

\[
\widehat T_2(\rho,K)
\le\sum_kq_kT_2(\pi_k,K)\le b(K).
\]

在平坦最优输入上反向取等，故

\[
\boxed{\max_\rho[\Lambda(\rho)-2I(R:E)]=b(K).}
\tag{14a}
\]

这只是对目标作了显式至多 `c_d` 的修改，不是物理上测量输入或去相干；它给出一个精确以平坦输入为极值的代数表述。

同样证明对任意常数 `α≥β≥0` 成立：

\[
\max_\rho[\alpha I_c(\rho,K)-\beta S(\rho)]
\le\max_P[\alpha I_c(\pi_P,K)-\beta\log\operatorname{rank}P]
+(\alpha-\beta)c_d.
\tag{14b}
\]

因为相应 ensemble 差为 `αχ_B−αχ_E−βχ_A≤(α−β)χ_A`。因此不必为每个熵拉格朗日系数重新构造谱分箱。

## 5. 定理 3：常数谱代价不能由这一普适方法得到

这里的结论只针对**平坦分解＋普适 Holevo DPI**方法，不是否定实际 `K_n` 存在常数级加强。

首先，`log Z_d` 随 `d` 无界。由

\[
\ln(1-x)\ge-\frac{x}{1-x}\quad(0\le x<1)
\]

可得 `z_k≥1/(e k)`，于是

\[
Z_d\ge1+\frac{H_d-1}{e},\qquad c_d\to\infty.
\tag{15}
\]

更强地，即使允许非对易的平坦码投影分解，也不能降低给定输入的最小 ensemble Holevo 代价。把 `Λ` 扩张到密度矩阵的谱函数，有

\[
\Lambda(\rho)=u_d\operatorname{Tr}\rho
-\sum_{k=1}^{d-1}(u_{k+1}-u_k)
\sum_{i=1}^k\lambda_i(\rho).
\tag{16}
\]

Ky Fan 最大 `k` 本征值和有变分式 `Σ_{i≤k}λ_i(ρ)=max_{Q²=Q,Tr Q=k}Tr(Qρ)`，是线性函数的最大值，故为凸函数；且 `u_{k+1}−u_k≥0`，故 `Λ(ρ)` 为凹函数。任意分解 `ρ=Σ_zp_z π_{P_z}` 因而满足

\[
\sum_zp_z\log\operatorname{rank}P_z
=\sum_zp_z\Lambda(\pi_{P_z})\le\Lambda(\rho).
\]

嵌套分解达到等号，故

\[
\boxed{
\min_{\rho=\sum_zp_z\pi_{P_z}}\chi_A
=S(\rho)-\Lambda(\rho).
}
\tag{17}
\]

因此最坏谱上 `log Z_d` 是此类平坦分解的最佳输入 Holevo 代价。要进一步去掉它，必须利用实际通道导致的 `(χ_A−χ_B)+χ_E` 补偿；不能只改变谱分箱参数。

## 6. 定理 4：完整 singlet 的 H 与全码投影 H 在 O(log n) 内等价

取完整 singlet 输入 `A_n=M_{n,0}`，维数

\[
d_n=\frac1{n/2+1}\binom n{n/2}\le2^n.
\]

定义

\[
\begin{aligned}
b_n&=\max_{P\subseteq A_n}T_2(\pi_P,K_n),\\
\widetilde b_n^{(2)}&=
\max_{P\subseteq A_n\otimes A_n}T_2(\pi_P,K_n^{\otimes2}),\\
\mathcal F_n&=\widetilde b_n^{(2)}-2b_n.
\end{aligned}
\tag{18}
\]

乘积最优码投影给出 `F_n≥0`。由定理 2，

\[
b_n\le a_n\le b_n+c_{d_n},\quad
\widetilde b_n^{(2)}\le\widetilde a_n^{(2)}
\le\widetilde b_n^{(2)}+c_{d_n^2}.
\]

相减得到

\[
\boxed{
\mathcal F_n-2c_{d_n}\le\mathcal G_n
\le\mathcal F_n+c_{d_n^2}.
}
\tag{19}
\]

因此若能对任意完整联合码投影证明 `F_n≤e_n`，则原 H 的余项仅增加 `c_{d_n²}≤log(1+2n ln2)`；反方向则只增加 `2c_{d_n}`。

对 `n≥1`，`log(n+1)≤n`，所以

\[
2c_{d_n}\le2\log(n+1)
\le2\sqrt{n\log(n+1)},
\]

并且

\[
c_{d_n^2}\le\log(2n+1)
\le2\log(n+1)
\le2\sqrt{n\log(n+1)}.
\tag{20}
\]

故平方根尺度 H 的“存在显式有限常数”与全码投影版本完全等价，只需把常数增加至多 2。此 +2 是方便的普适预算，不是最优常数。

原始正规形 `a_n/n→R_*` 还蕴含

\[
\boxed{b_n/n\to R_*}
\tag{21}
\]

因为 `0≤a_n−b_n=O(log n)`。这不是新的容量公式，而是把其全输入优化缩到全码投影优化的显式等价。

### 困难输入必须对应高维码投影

对秩 `r` 的码投影，

\[
T_2(\pi_P,K_n^{\otimes2})-2a_n
=\log r-2I(R:EF)-2a_n\le\log r-2a_n.
\tag{22}
\]

若某原始输入的净增益超过 `e_n+c_{d_n²}`，定理 2 保证存在一个平坦联合码投影，其净增益超过 `e_n`。它必满足

\[
\boxed{\log r>2a_n+e_n.}
\tag{23}
\]

因此真正的渐近反例搜索可以直接集中到任意高维子空间；限制稳定子、局域乘积或全空间最大混合仍然没有理论依据。

## 7. 定理 5：直接 converse 和重优化命题的传递

若对所有码投影证明

\[
T_2(\pi_P,K_n)\le nr+\varepsilon_n,
\]

则对所有输入

\[
T_2(\rho,K_n)\le nr+\varepsilon_n+c_{d_n}.
\tag{24}
\]

因此 `ε_n=o(n)` 的平坦码 converse 就是全输入 converse。若以环境泄漏写出平坦码命题

\[
I(R:E)_{\pi_P}\ge
\frac{\log\operatorname{rank}P-nr-\varepsilon_n}{2},
\]

那么由 (13) 也直接得到全输入版本

\[
I(R:E)_\rho\ge
\frac{S(\rho)-nr-\varepsilon_n-c_{d_n}}2.
\tag{25}
\]

若对任意联合投影 `P⊆A_n⊗A_n`，能构造两个局部投影 `Q_1,Q_2⊆A_n` 满足

\[
T_2(\pi_P,K_n^{\otimes2})
\le T_2(\pi_{Q_1},K_n)+T_2(\pi_{Q_2},K_n)+e_n,
\tag{26}
\]

则 `F_n≤e_n`，因而由 (19) 得 `G_n≤e_n+c_{d_n²}`。这些比较投影不要求等于联合码的边缘支持投影；边缘态一般也不平坦。

## 8. 剩余的真实问题：任意大码投影的完整误差 Gram 熵

对未压缩物理实现，令 `J_C:C→A` 为任意秩 `r` 码空间的等距嵌入，`P_C=J_CJ_C†`。实际 Pauli Kraus 算子为 `√w_P PV_n`，定义

\[
L_{PQ}=V_n^\dagger Q^\dagger PV_n,\quad
M_{PQ}=J_C^\dagger L_{PQ}J_C.
\]

取码的最大纠缠纯化，参考维数恰为 `r`，则真实 `RE` 状态为

\[
\boxed{
\Omega^{\mathcal C}_{RE}
=\frac1r\sum_{P,Q}\sqrt{w_Pw_Q}\,
M_{PQ}^{\mathsf T}\otimes|P\rangle\langle Q|.
}
\tag{27}
\]

转置仅相对于选定码基。它的环境边缘为

\[
\Omega_E^{\mathcal C}
=\frac1r\sum_{P,Q}\sqrt{w_Pw_Q}\,
\operatorname{Tr}(M_{PQ})|P\rangle\langle Q|,
\]

并且

\[
I(R:E)=D\left(\Omega_{RE}^{\mathcal C}
\middle\Vert\frac{I_R}{r}\otimes\Omega_E^{\mathcal C}\right).
\tag{28}
\]

双块时 `L_total=L_{P_1Q_1}⊗L_{P_2Q_2}`，而 `P_C` 是任意联合投影。所有矩阵块必须来自同一个码等距嵌入，不可逐项独立优化。

本轮 A 的已证结果是：除至多 `O(log n)` 的误差，H 的全部困难已集中到 (27)–(28) 对任意高维联合码投影的下界。**我们没有证明这一下界，没有控制双块的全码投影增益，也没有获得 H。**

## 9. 可复算证书

`certify_layered_normal_form.py` 只用 Python 标准库的整数和 `Fraction`：

1. 对大量有零本征值、重复本征值、尖峰及重尾的精确有理谱，认证 (5)–(7) 的代数恒等式；
2. 对 `Z_d` 给出严格有理上下界和带余项的 `atanh` 对数区间；
3. 对代表谱验证 `0≤χ_A≤log Z_d` 的严格区间，等号情况由 (8) 的代数式和证明处理；
4. 对 singlet 物理维数及二块维数输出正规形误差区间；
5. 记录所有结论的证明状态。脚本只认证有限参数实例；全维数定理由上述解析证明承担，不能把数值枚举当成全块长证明。
