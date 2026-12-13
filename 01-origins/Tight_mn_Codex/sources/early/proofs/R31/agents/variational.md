# Agent A — 实际前向噪声的有限价格、优化器切换与积分正规形

日期：2026-10-25。熵、相对熵用 \(\log_2\)，BKM 核用自然对数。以下是内部研究推导；不声称文献优先权。原实际 \(K_n\) 的有效 \(G_n\) 尾界仍未闭合。

本文件的主要交付：

1. 原模型全部输入、全部参考下的精确有限前向加噪价格，保留外部局部重优化亏损；没有微分或谱地板误差。
2. 一般块长的有序有限响应线性化，余项是 \(O(nq^2)\)，归一化后对 \(n\) 统一。所有响应在正确的有序噪声剖面上计算。
3. 对原规划积分式的完整审查：全局包络选择 minimum、优化器可切换、无噪端点可积；有限分割与连续式一致。
4. 与 Agent B 的同一仪器条件缺陷相接，得到“条件相关节省减去边缘亏损漂移”的精确净收益增量。
5. 完全退极化端点的系数修正：总条件响应面积是 \(2I(A_1:A_2)\)，不是 \(I(A_1:A_2)\)。

这些结果提供严格接口，不把未知优化值的重写称为尾部证书。

内部交叉核查：Agent E 已逐项复核 (A9)、(A11)、(A34)—(A41)、(A59)—(A64) 并确认公式和系数；Agent B 与 A 对 (A51)—(A53) 的同一仪器链式分解相互核对。该过程不是外部同行评审或形式化验证。

## 1. 模型和完整参考

\[
\mathcal N_p=(1-p)\operatorname{id}
+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad 0<p<\frac14.
\tag{A1}
\]

\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),\quad
d_n=\frac1{n/2+1}\binom n{n/2},\quad
K_n=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{A2}
\]

\(n\) 偶，\(V_n\) 保留完整 singlet 空间。对任意输入 \(\rho\)，固定完整纯化 \(\psi_{RA_n}\)，不对参考维数或输入秩加额外限制。记

\[
I_c(K,\rho)=-S(R|B),\quad
t_K(\rho)=2I_c(K,\rho)-S(\rho),\quad
\ell_K(\rho)=I(R:E).
\tag{A3}
\]

纯 \(RBE\) 给

\[
I_c=S(\rho)-\ell_K,\qquad
t_K=S(\rho)-2\ell_K.
\tag{A4}
\]

\[
a_n=\max_\rho t_{K_n}(\rho),\quad
b_n=\max_{\tau\in\mathcal S(A_n\otimes A_n)}
t_{K_n\otimes K_n}(\tau),\quad G_n=b_n-2a_n.
\tag{A5}
\]

以下所有联合信道都保留两个真实有噪声块；无噪坐标仅出现为明确的比较路径。

## 2. 精确有限前向噪声价格

先给一个不依赖 singlet 的引理。设 \(K:A\to B\) 是任意有限维信道，\(\mathcal D:B\to B'\) 是随机酉信道：

\[
\mathcal D(X)=\sum_zq_zU_zXU_z^\dagger.
\tag{A6}
\]

在 \(\sigma_{RB}=(\operatorname{id}_R\otimes K)(\psi)\) 上定义数学旗标态

\[
\Omega_{RB'Z}
=\sum_zq_z
(I_R\otimes U_z)\sigma(I_R\otimes U_z^\dagger)
\otimes|z\rangle\langle z|.
\tag{A7}
\]

所有条件分支都是同一个参考—Bob 态的 Bob 酉像，故

\[
-S(R|B'Z)_\Omega=-S(R|B)_\sigma=I_c(K,\rho).
\tag{A8}
\]

丢弃旗标得到真实 \(\mathcal DK\) 输出，于是

\[
\begin{aligned}
d_K^{\mathcal D}(\rho)
&:=t_K(\rho)-t_{\mathcal DK}(\rho)\\
&=2\{S(R|B')_\Omega-S(R|B'Z)_\Omega\}\\
&=\boxed{2I(R:Z|B')_\Omega}.
\end{aligned}
\tag{A9}
\]

特别地

\[
0\le d_K^{\mathcal D}(\rho)\le2H(q).
\tag{A10}
\]

上界用 \(Z\) 经典：
\(I(R:Z|B')=H(Z|B')-H(Z|RB')\le H(Z)\)。

**实际实现与范围。** 追加噪声有实际等距
\(W_{\mathcal D}=\sum_z\sqrt{q_z}U_z\otimes|z\rangle_E\)。
测量新环境的该正交基产生 (A7)。这里将 \(Z\) 放在 Bob 条件系统中只用于精确计算已损失的得分；没有给原通信任务免费提供旗标，也没有将原环境任意去相干后当作仍等价的环境泄漏。式 (A9) 仅比较原 Bob 输出与真实追加噪声后的 Bob 输出。

由于纯化后的追加等距还给

\[
I_c(K,\rho)-I_c(\mathcal DK,\rho)
=I(R:E_{\rm new}|B'),
\tag{A11}
\]

本随机酉结构恰有
\(I(R:E_{\rm new}|B')=I(R:Z|B')_\Omega\)。
这来自旗标允许逐支撤销随机酉的数学等价，不是把任意量子环境换成经典标签的一般规则。

### 2.1 对实际退极化半群应用

令

\[
p(u)=\frac34(1-e^{-4u}),\quad
K_{n,u}=\mathcal N_{p(u)}^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{A12}
\]

退极化保留参数相乘，因此

\[
K_{n,u+h}=\mathcal N_{p(h)}^{\otimes n}K_{n,u}.
\tag{A13}
\]

取 \(Z\) 为新增 \(n\) 个独立 Pauli 标签，写

\[
h_4(q)=h_2(q)+q\log_2 3.
\]

式 (A9) 给全输入的精确前向损失：

\[
\boxed{
d_n(u,h;\rho)
:=
t_{K_{n,u}}(\rho)-t_{K_{n,u+h}}(\rho)
=2I(R:Z|B')
\in[0,2n h_4(p(h))].
}
\tag{A14}
\]

所有实际旁观输出可加入 \(B'\)，参考仍完整。两个块同时加噪的同式记为 \(d_{n,n}\)，其上界为 \(4n h_4(p(h))\)。

## 3. 外部重优化的精确有限价格

定义当前根亏损

\[
\delta_{n,u}(\rho)=a_n(u)-t_{K_{n,u}}(\rho)\ge0.
\tag{A15}
\]

由 (A14) 直接整理有限最大值：

\[
\begin{aligned}
a_n(u+h)
&=\max_\rho[t_{K_{n,u}}(\rho)-d_n(u,h;\rho)]\\
&=a_n(u)-\min_\rho[\delta_{n,u}(\rho)+d_n(u,h;\rho)].
\end{aligned}
\tag{A16}
\]

因此定义

\[
\boxed{
\Pi_n(u,h)
:=
\min_\rho[\delta_{n,u}(\rho)+d_n(u,h;\rho)]
=a_n(u)-a_n(u+h).
}
\tag{A17}
\]

最小值在紧状态空间上取到。它同时支付根信道次优性和实际新增噪声价格。

取当前根优化器作候选，并使用 (A14)，得到

\[
0\le\Pi_n(u,h)\le2n h_4(p(h)).
\tag{A18}
\]

任何下一剖面的全局优化输入 \(\rho_+\) 都严格满足

\[
\delta_{n,u}(\rho_+)+d_n(u,h;\rho_+)=\Pi_n(u,h),
\qquad
\boxed{\delta_{n,u}(\rho_+)\le\Pi_n(u,h).}
\tag{A19}
\]

这是真正有误差尺度的近最优窗口；它没有假定优化器连续，也没有假定联合边缘近最优。

联合域 \(A_n\otimes A_n\) 上令
\(\Delta_{n,u}(\tau)=b_n(u)-t_{K_{n,u}^{\otimes2}}(\tau)\)，则

\[
\Pi_{n,n}(u,h)
:=
\min_\tau[\Delta_{n,u}(\tau)+d_{n,n}(u,h;\tau)]
=b_n(u)-b_n(u+h).
\tag{A20}
\]

于是

\[
\boxed{
G_n(u+h)-G_n(u)=2\Pi_n(u,h)-\Pi_{n,n}(u,h).
}
\tag{A21}
\]

对于任意固定联合输入 \(\tau\)，其净得分则满足

\[
\boxed{
g_n(\tau;u+h)-g_n(\tau;u)
=2\Pi_n(u,h)-d_{n,n}(u,h;\tau).
}
\tag{A22}
\]

式 (A17)—(A22) 是精确有限比较，非线性谱边界和优化器切换均已纳入。它们没有给出 \(\Pi_n\) 的新上界，更不能单独充当 \(G_n\) 尾证书。

### 3.1 任意分割下零截断误差的净收益账本

对分割 \(0=u_0<\cdots<u_M=u_p\)，无噪声时
\(a_n(0)=\log_2d_n\)，
\(t_{K_{n,0}^{\otimes2}}(\tau)=S(\tau)\)。
故 (A22) 望远镜给

\[
\boxed{
g_n(\tau;p)
=-D(\tau\Vert\pi_n\otimes\pi_n)
+\sum_{r=0}^{M-1}
[2\Pi_n(u_r,u_{r+1}-u_r)
-d_{n,n}(u_r,u_{r+1}-u_r;\tau)].
}
\tag{A23}
\]

\(\tau\) 在整个分割中固定；每个 \(\Pi_n\) 允许局部比较输入外部重优化。这是规划积分式的无近似版本，尤其适合将同一实际噪声标签交给其他比较引理。

### 3.2 有限局部信用如何进入同一价格

给任意局部比较起点 \(\rho_0\)，若在下一实际信道上构造合法 \(\omega\)，且认证

\[
t_{K_{n,u+h}}(\omega)-t_{K_{n,u+h}}(\rho_0)\ge L,
\]

则把 \(\omega\) 的分数代入最大值立即得

\[
\boxed{
\Pi_n(u,h)
\le\delta_{n,u}(\rho_0)+d_n(u,h;\rho_0)-L.
}
\tag{A24}
\]

这就是 Agent C 的有限秩打开重优化证书进入前向噪声价格的方式。\(L\) 必须来自明确合法比较态和可核查得分差，不能写成未知局部最优值减当前分数。

## 4. 有序单位置响应与对块长统一的有限余项

对某个物理 Bob 位置，记三 Pauli 输出酉态为 \(\sigma^a\)，其 Bob 边缘为 \(\beta^a\)，并令

\[
Y=\frac13\sum_a\sigma^a,\quad
\delta=Y-\sigma,\quad
\sigma_q=(1-q)\sigma+qY.
\tag{A25}
\]

假设该位置原来已有噪声 \(p\ge p_*>0\)，其他位置、完整参考与所有旁观块任意。比较实际 Pauli 权重可得

\[
\operatorname{Ad}_{\sigma_a}\mathcal N_p
\le_{\rm CP}M\,\mathcal N_p,\qquad
M=\frac{3(1-p_*)}{p_*}.
\tag{A26}
\]

在本题 \(p<1/4\) 范围这个 \(M>1\)。张量、压缩及任意参考稳定地保留 CP 次序。因此

\[
0\le Y\le M\sigma,\qquad
\|\sigma^{-1/2}\delta\sigma^{-1/2}\|
\le a:=\max\{1,M-1\}.
\tag{A27}
\]

限制到 \(\sigma\) 支持即可，不需 \(\rho\) 谱地板。

定义

\[
J_a=D(\sigma^a\Vert\sigma)-D(\beta^a\Vert\beta)\ge0,
\quad
F(q)=t_{\mathcal N_q\circ K}(\rho)-t_K(\rho).
\tag{A28}
\]

因为每个 \(\sigma^a\) 与 \(\sigma\) 等熵，

\[
F'(0)=-\frac23\sum_aJ_a.
\tag{A29}
\]

自然对数 BKM 二次型为

\[
\mathcal Q_\omega(X)
=\int_0^\infty
\operatorname{Tr}[X(\omega+sI)^{-1}X(\omega+sI)^{-1}]\,ds.
\tag{A30}
\]

对固定输入的负条件熵微分给

\[
F(q)
=-\frac{2q}{3}\sum_aJ_a
+\frac2{\ln2}\int_0^q(q-v)
[\mathcal Q_{\sigma_v}(\delta)
-\mathcal Q_{\beta_v}(\delta_B)]\,dv.
\tag{A31}
\]

BKM 在部分迹下单调，故余项非负。另一方面

\[
\mathcal Q_\sigma(\delta)
\le\operatorname{Tr}(\delta\sigma^{-1}\delta)
\le a^2.
\tag{A32}
\]

第一步在谱基中由对数平均与算术平均不等式给出；第二步写
\(\delta=\sigma^{1/2}H\sigma^{1/2}\)，\(\|H\|\le a\)，则
\(\operatorname{Tr}(\delta\sigma^{-1}\delta)=\operatorname{Tr}(\sigma H^2)\le a^2\)。

又 \(\sigma_v\ge(1-q)\sigma\) 对 \(0\le v\le q<1\) 成立，故 resolvent 次序给

\[
\mathcal Q_{\sigma_v}(\delta)
\le\frac1{1-q}\mathcal Q_\sigma(\delta).
\tag{A33}
\]

解释该二次型次序时不能直接对不定 \(\delta\) 使用标量乘法：若 \(P\preceq Q\) 为正算子，则
\(P^{\mathsf T}\otimes P\preceq Q^{\mathsf T}\otimes Q\)，从而
\(\operatorname{Tr}(\delta P\delta P)\le\operatorname{Tr}(\delta Q\delta Q)\)；
再对 resolvent 积分并做尺度变量替换得到 (A33)。

所以单物理位置的实际有限前向损失满足

\[
\boxed{
0\le
\frac{2q}{3}\sum_aJ_a-d_{\rm site}(q;\rho)
\le Cq^2,\qquad
C=\frac{a^2}{(1-q)\ln2}.
}
\tag{A34}
\]

这对全部输入秩、参考和旁观维数统一。

### 4.1 完整块按位置顺序追加噪声

取 \(q=p(h)\)。从 \(K_{n,u}\) 开始，每个物理位置依次追加 \(\mathcal N_q\)。在更新位置 \(j\) 之前，记当前实际比较剖面为 \(\mathcal K_{u,h}^{[j-1]}\)；前 \(j-1\) 个位置噪声已是 \(p(u+h)\)，其余仍是 \(p(u)\)。

定义有序线性价格

\[
\Lambda_n(u,h;\rho)
=\frac{2q}{3}\sum_{j=1}^n\sum_a
J_{j,a}(\rho;\mathcal K_{u,h}^{[j-1]}).
\tag{A35}
\]

对每个位置应用 (A34) 并望远镜得到

\[
\boxed{
0\le\Lambda_n(u,h;\rho)-d_n(u,h;\rho)
\le nCq^2.
}
\tag{A36}
\]

两个真实块用 \(2n\) 个位置顺序追加，得到

\[
0\le\Lambda_{n,n}(u,h;\tau)-d_{n,n}(u,h;\tau)
\le2nCq^2.
\tag{A37}
\]

**不可替换的量词：** (A35) 的 \(J\) 在不同有序剖面上计算。当前没有证明可以把全部 \(J\) 替换成起点的 \(K_{n,u}\)，同时仍保持相同的 \(O(nq^2)\) 余项。若忽略这个问题，跨位置误差可能重新产生额外 \(n\) 因子。

### 4.2 有限亏损包络和统一归一化误差

定义

\[
\widehat\Pi_n(u,h)
=\min_\rho[\delta_{n,u}(\rho)+\Lambda_n(u,h;\rho)],
\quad
\widehat\Pi_{n,n}(u,h)
=\min_\tau[\Delta_{n,u}(\tau)+\Lambda_{n,n}(u,h;\tau)].
\tag{A38}
\]

由统一余项，

\[
0\le\widehat\Pi_n-\Pi_n\le nCq^2,\qquad
0\le\widehat\Pi_{n,n}-\Pi_{n,n}\le2nCq^2.
\tag{A39}
\]

两个误差各自位于上述正区间，故

\[
\boxed{
\left|
G_n(u+h)-G_n(u)
-[2\widehat\Pi_n(u,h)-\widehat\Pi_{n,n}(u,h)]
\right|\le2nCq^2.
}
\tag{A40}
\]

归一化除以 \(2n\) 后，余项仅 \(Cq^2\)，不依赖块长。对噪声区间 \(u\in[u_*,u_p]\)、\(u_*>0\)，取有限分割 \(h_r\)，\(q_r=p(h_r)\)，并用统一 \(p_*=p(u_*)\)、\(q_r\le q_{\max}<1\)，累积归一化误差至多

\[
\frac{a^2}{(1-q_{\max})\ln2}\sum_rq_r^2
\le
\frac{9a^2(u_p-u_*)}{(1-q_{\max})\ln2}\max_rh_r,
\tag{A41}
\]

最后一步用 \(p(h)\le3h\)。

这给出真实净收益有限价格的统一噪声离散化，而不是对某个固定 \(n\) 导数的形式近似。但 \(\widehat\Pi\) 中的全局最小化仍未受控，(A40) 本身不是容量数值算法或 \(G_n\) 尾界。

## 5. 连续响应与最优包络的严格核查

### 5.1 固定输入导数

生成元是

\[
\mathcal L=\sum_{j=1}^n\sum_a
(\operatorname{Ad}_{\sigma_{j,a}}-\operatorname{id}).
\tag{A42}
\]

对 \(\omega(u)\) 在 \(u>0\) 的实际参考—Bob 态，熵微分为

\[
\frac d{du}S(\omega(u))
=\sum_{j,a}D(\omega(u)^{j,a}\Vert\omega(u)).
\tag{A43}
\]

因为
\(-\operatorname{Tr}[(\omega^V-\omega)\log_2\omega]
=D(\omega^V\Vert\omega)\)。
Bob 边缘同式相减给

\[
\boxed{
\frac d{du}t_{K_{n,u}}(\rho)
=-2\mathscr J_n(u,\rho),\qquad
\mathscr J_n(u,\rho)=\sum_{j,a}J_{j,a}(\rho;K_{n,u}).
}
\tag{A44}
\]

各 \(J\ge0\)，但不据此断言它随 \(u\) 单调；每个方向的参考敏感性本身可被其他坐标噪声重排。

### 5.2 任意秩与全局包络

在任意紧区间 \(u\in[u_*,u^*]\subset(0,\infty)\)，Pauli CP 支配常数统一有界。单方向有限差商及 (A34) 表明 \(J_{j,a}\) 对输入态连续，不依赖某个不连续的纯化选择：可采用连续的规范纯化 \(|\sqrt{\rho}\rangle\rangle\)，并把 \(J\) 写成连续得分有限差商的一致极限。

对固定 \(n\)，全局状态域紧，故导数关于输入局部一致。令

\[
\underline{\mathscr J}_n(u)
=\min_{\rho\in\operatorname{Opt}(a_n(u))}
\mathscr J_n(u,\rho).
\tag{A45}
\]

自证包络公式：对每个当前优化器 \(\rho\)，
\[
a_n(u+h)-a_n(u)\ge
t_{u+h}(\rho)-t_u(\rho),
\]
所以右导数下极限至少为
\(\max_{\operatorname{Opt}}[-2\mathscr J]=-2\underline{\mathscr J}\)。
反过来取 \(u+h\) 优化器 \(\rho_h\)：
\[
a_n(u+h)-a_n(u)
\le t_{u+h}(\rho_h)-t_u(\rho_h).
\]
紧性给任意趋零序列中的收敛子列 \(\rho_h\to\rho_*\)，连续性和得分的局部一致变化保证 \(\rho_*\in\operatorname{Opt}(a_n(u))\)。取极限得反向不等式。因此

\[
\boxed{a'_{n,+}(u)=-2\underline{\mathscr J}_n(u).}
\tag{A46}
\]

局部 Lipschitz 性给几乎处处普通导数及绝对连续性。这里全局最优集合允许不唯一、切换或跨秩。固定 \(n\) 的一致性不自动给整个 \(n\) 族的优化器稳定率；(A36)—(A41) 是额外保留正确剖面后才得到的统一有限估计。

### 5.3 无噪端点

对每个 Pauli 方向

\[
\sigma^{j,a}\le m(u)\sigma,\qquad
m(u)=\frac{3[1-p(u)]}{p(u)},
\]

从而

\[
0\le J_{j,a}\le\log_2m(u),\qquad
0\le\mathscr J_n\le3n\log_2m(u).
\tag{A47}
\]

当 \(u\downarrow0\)，\(p(u)\sim3u\)，所以该包络为
\(O(n\log(1/u))\)，可积。联合 \(2n\) 位点同理。加上 \(u=0\) 得分的熵连续性，所有积分可取反常端点。

也可完全避免端点微分：用 (A14)、(A18) 控制初段 \(0\to u_*\)。例如

\[
0\le G_n(u_*)\le4n h_4(p(u_*)),
\tag{A48}
\]

因为 \(b_n(u_*)\le2\log d_n\)，
\(a_n(u_*)\ge\log d_n-2n h_4(p(u_*))\)。
归一化后初段误差显式且与 \(n\) 无关。

### 5.4 规划积分式成立

\[
a_n(u_p)=\log d_n-2\int_0^{u_p}\underline{\mathscr J}_n(u)\,du,
\]
\[
t_{K_{n,u_p}^{\otimes2}}(\tau)
=S(\tau)-2\int_0^{u_p}\mathscr J_{n,n}(u,\tau)\,du.
\tag{A49}
\]

相减得到

\[
\boxed{
g_n(\tau;p)
=-D(\tau\Vert\pi_n\otimes\pi_n)
+2\int_0^{u_p}
[2\underline{\mathscr J}_n(u)-\mathscr J_{n,n}(u,\tau)]\,du.
}
\tag{A50}
\]

该公式是精确变分重组；其中的局部最优响应曲线仍未知，不能称为已解形式。

## 6. 同一实际标签的条件节省与边缘亏损漂移

本节采用 Agent B 的同一仪器分解，并独立核查链式法则。只给第一块追加随机酉噪声，第二块仍经过其实际信道 \(L:A_2\to B_2E_2\)。追加噪声标签为 \(Z\)，第一块新 Bob 输出为 \(B_1'\)。

第一块局部完整参考是 \(RA_2\)，经 \(L\) 的实际等距可写成 \(RB_2E_2\)。因此

\[
d_{\rm loc}/2=I(RB_2E_2:Z|B_1'),\qquad
d_{\rm joint}/2=I(R:Z|B_1'B_2).
\]

按顺序 \(B_2,R,E_2\) 展开第一式：

\[
\boxed{
\frac{d_{\rm loc}-d_{\rm joint}}2
=I(B_2:Z|B_1')
+I(E_2:Z|RB_1'B_2)
=:\mathcal C_Z\ge0.
}
\tag{A51}
\]

这里两项均在同一个实际仪器状态中计算。第二项包含完整参考和实际环境，不是一个可由 Bob 免费操作的恢复增益。

令旧局部最优值 \(a\)、新局部最优值 \(a_+=a-\Pi\)。同一边缘 \(\tau_1\) 的亏损满足

\[
\boxed{\delta_+(\tau_1)-\delta(\tau_1)=d_{\rm loc}(\tau_1)-\Pi.}
\tag{A52}
\]

若混合剖面的净得分使用两块各自的局部最优值作基准，则

\[
\begin{aligned}
g_+(\tau)-g(\tau)
&=\Pi-d_{\rm joint}(\tau)\\
&=\boxed{2\mathcal C_Z-
[\delta_+(\tau_1)-\delta(\tau_1)]}.
\end{aligned}
\tag{A53}
\]

两个块按序追加噪声，对各步骤应用同式。于是参考敏感条件节省与外部局部重优化的亏损漂移已在同一有限仪器中精确配对；不是分别找到几个不对应的正量。

但 (A53) 仍是账本。若只证明 \(\mathcal C_Z\) 大或小，而不研究其在有限噪声窗口中的累计分配和末端 \(\delta_i\)，不能推出 \(G_n\) 上界。

## 7. 全时总面积审查：正确系数为 \(2I_A\)

对固定联合输入 \(\tau\)，记

\[
\Xi(u)=t_{K_{n,u}^{\otimes2}}(\tau)
-t_{K_{n,u}}(\tau_1)-t_{K_{n,u}}(\tau_2),
\]
\[
\mathscr D(u)=\mathscr J_n(u,\tau_1)
+\mathscr J_n(u,\tau_2)-\mathscr J_{n,n}(u,\tau)\ge0.
\tag{A54}
\]

非负性由局部／联合同输入响应顺序给出，也可由有限式 (A51) 取导数。故

\[
\Xi'(u)=2\mathscr D(u).
\tag{A55}
\]

无噪声时 \(t=S\)，所以 \(\Xi(0)=-I_A\)，
\(I_A=I(A_1:A_2)_\tau\)。

当 \(u\to\infty\)，Bob 为完全 replacer，参考与 Bob 独立。此时

\[
I_c(K_{\infty},\rho)=-S(\rho),\quad
\ell_\infty(\rho)=2S(\rho),\quad
t_{K_\infty}(\rho)=-3S(\rho).
\tag{A56}
\]

因此

\[
\Xi(\infty)=3I_A,\qquad
\boxed{\int_0^\infty\mathscr D(u)\,du=2I_A.}
\tag{A57}
\]

这是 A 与 E 交叉审查后纠正的端点系数。把 \(t\) 当成相干信息本身会误得 \(I_A\)。

也可直接由互信息表示验证：

\[
\Xi(u)=I_A+2I(E_1:E_2)_u-2I(B_1:B_2)_u,
\]
\[
\Xi(u)=-I_A+
2\{I_A-I(B_1:B_2)_u+I(E_1:E_2)_u\}.
\tag{A58}
\]

Bob 相关损失与环境相关增长均非负、随独立追加噪声单调累计，末端各为 \(I_A\)。总面积给出了物理总量，却不能限制它在目标窗口之前分配多少；更不能去掉末端边缘亏损。

注意 \(u\to\infty\) 是审查用比较路径，超过原问题的 \(p<1/4\) 参数区间；没有使用这些大噪声信道作为额外资源。

## 8. 尚缺什么，以及本轮明确没有证明什么

1. (A17)、(A20) 中的变分价格仍依赖实际全局亏损。它们使问题可对接，但不构成可计算的容量证书。
2. (A40) 的归一化离散化误差对 \(n\) 统一；其价值是避免错误地使用固定 \(n\) little-o。它不控制变分主项随 \(n\) 的规模。
3. (A53) 说明一次条件节省会与边缘亏损漂移精确配对。需要新增的是它们在目标噪声窗口及尺寸 reduction 中的真实比较，而非再证明正性。
4. (A57) 是全时总量；它不排除目标窗口内发生广延响应，不给有效 \(G_n\) 尾部。
5. 本文件没有证明原信道净收益猜想错误；也没有证明所有竞争输入满足平坦、低秩、高熵或稳定优化器假设。
6. 无限 dyadic 和中的积分含有符号主项。有限分割和有限尺度和可自由相加；在未给出可积支配或绝对可求和控制前，不交换无限和与积分。

最直接的下一桥梁现在可用无微分形式表达：对具有显著正净得分的实际联合竞争输入，能否从同一新增噪声标签的 (A51) 两项，构造式 (A24) 的合法局部信用，或者产生一个可经尺寸 reduction 望远镜累计的真实剩余量？这不是预先猜测幂律的问题。

## 9. 进一步的普遍结构：单坐标价格有序，跨坐标共同优化仍缺

把实际噪声参数推广为向量 \(\mathbf p=(p_1,\ldots,p_n)\)，

\[
K_{\mathbf p}
=\bigotimes_{j=1}^n\mathcal N_{p_j}\circ\operatorname{Ad}_{V_n},
\qquad
a(\mathbf p)=\max_\rho t_{K_{\mathbf p}}(\rho).
\tag{A59}
\]

只改变一个 \(p_j\)，固定所有其他实际噪声。信道关于该坐标仿射；对固定 \(\rho\)，
\[
t_K(\rho)=-2S(R|B)-S(\rho)
\]
关于信道凸，因为条件熵关于状态凹。因此最大值 \(a(\mathbf p)\) 对每个噪声坐标分别凸。相同结论适用于联合最优值 \(b\)。当 \(0\le p_j<3/4\) 时，增加 \(p_j\) 可由额外随机酉退极化实现，故 \(a,b\) 对该坐标单调不增。

令 \(\lambda_j=1-4p_j/3>0\)，
\[
J_j(\rho;\mathbf p)=\sum_{a=x,y,z}J_{j,a}(\rho;K_{\mathbf p}),\qquad
\underline J_j(\mathbf p)
=\min_{\rho\in\operatorname{Opt}(a(\mathbf p))}
J_j(\rho;\mathbf p).
\tag{A60}
\]

因该坐标的噪声时间满足 \(dp_j/du_j=3\lambda_j\)，全局包络给

\[
\partial_{p_j,+}a(\mathbf p)
=-\frac{2\underline J_j(\mathbf p)}{3\lambda_j}.
\tag{A61}
\]

凸性意味着右导数随自身 \(p_j\) 单调不减。因此，在其他坐标固定时，
\[
\frac{\underline J_j(\mathbf p)}{\lambda_j}
\quad\text{随 }p_j\text{ 单调不增}.
\]
因 \(\lambda_j\) 也非负且单调不增，得到

\[
\boxed{\underline J_j(\mathbf p)\text{ 随自身噪声 }p_j\text{ 单调不增}.}
\tag{A62}
\]

这允许优化器切换与跨秩。它表明单坐标价格并非完全失控。未受控的是其他坐标加噪对该价格的改变，以及能否在各坐标采用同一个优化输入。

具体地，在对称剖面 \(p_j=p(u)\)，真正的统一加噪包络是

\[
\underline{\mathscr J}_n(u)
=\min_{\rho\in\operatorname{Opt}(a_n(u))}
\sum_jJ_j(\rho;u),
\]

而单坐标包络之和为
\(\sum_j\min_{\rho\in\operatorname{Opt}(a_n(u))}J_j(\rho;u)\)。
二者的共同优化器缺口

\[
\boxed{
\mathfrak F_n(u)
:=
\min_{\rho\in\operatorname{Opt}(a_n(u))}\sum_jJ_j(\rho;u)
-\sum_j\min_{\rho\in\operatorname{Opt}(a_n(u))}J_j(\rho;u)
\ge0
}
\tag{A63}
\]

可能被错误地漏掉。紧性给出一个精确判据：等号成立当且仅当存在一个根全局优化器同时最小化所有 \(J_j\)。证明是每个单坐标差均非负，其和为零当且仅当逐项为零。

完整物理置换协变性使各单坐标最小值相等，但不保证存在同一输入同时达到它们；\(t\) 对输入非凹，不能靠输入 twirl 免费获得这一性质。式 (A63) 没有有效上界时仍然只是明确的结构缺口，不是尾部证书。

最后，所有有限最优价格还有路径一致性。若 \(T_j,T_k\) 分别增加不同位置的噪声，定义
\(\Pi_j(\mathbf p)=a(\mathbf p)-a(T_j\mathbf p)\)，则

\[
\boxed{
\Pi_j(\mathbf p)+\Pi_k(T_j\mathbf p)
=\Pi_k(\mathbf p)+\Pi_j(T_k\mathbf p).
}
\tag{A64}
\]

两条路径终点相同，故差值望远镜直接证明。每个固定输入的真实损失也有同样一致性。未来若使用单位置正核表示，其核随其他位置噪声改变；(A64) 是必须保留的兼容性条件之一。只把 \(a\) 重新命名成势函数并不会自动产生上界。

## 10. 一手文献检索与实际读取范围

本轮先检索非凸包络、量子相对熵链式、量子侧信息组合和顺序熵累计。以下来源只承担所述范围；正文的有限价格和包络公式均完整自证。

- Fang–Fawzi–Renner–Sutter, *A chain rule for the quantum relative entropy*, [arXiv:1909.05826v1](https://arxiv.org/html/1909.05826v1)。已打开正文；其研究 channel relative entropy 的链式与正则化，以及非加性。它不能把本题带符号得分的多个熵项直接合并成一个无误差单字母界。
- Hirche–Reeb, *Bounds on Information Combining With Quantum Side Information*, [arXiv:1706.09752v2](https://arxiv.org/html/1706.09752v2)。已打开正文并检索信息组合主定理范围；其对象是具有独立结构的 binary/cq 信息组合。可学习同时控制同一组合的熵、保真度和恢复量；不把其近最优 quantum Mrs Gerber 下界或 conjecture 当作任意跨块量子输入的已证规律。
- Arqand–Tan, *Marginal-constrained entropy accumulation theorem*, [arXiv:2502.02563v4](https://arxiv.org/html/2502.02563v4)。实际读取 §1、§3 的定义、Theorem 3.1、Corollary 3.3 及 Appendix A 的反例陈述。它证明一类带稳定参考的 channel conditional entropy 的组合链式与强加性，不是本题 signed \(t\) 的直接定理。其 Appendix A 特别说明：把实际历史的边缘态约束逐步塞入带 secret memory 的 GEAT 式单轮最小值，存在反例；不能未经核查在我们的量子边界上采用这种混合条件化。
- Danskin/envelope 的检索仅用于定位标准思想；正文 (A46) 给出本有限维问题所需的直接紧性证明，不依赖非一手网页中的额外凸性假设。

没有做低阶优化扫描、数值包络或 \(p=1/5\) 校准。本报告的所有主要公式为一般块长解析推导。
