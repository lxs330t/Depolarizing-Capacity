# 精确总 Pauli 错误率 1/5 的独立正相干信息证书

本文件仅处理正容量存在性与可复现证书。它不证明跨块净增益主猜想，不给出可用的数值 tight rate，也不声称正容量结论具有文献优先性。

## 1. 对象与结论

令
\[
\mathcal N(\rho)=\tfrac45\rho+\tfrac1{15}\sum_{a=x,y,z}\sigma_a\rho\sigma_a,
\qquad \eta=11/15.
\]
这里 $1/5$ 是总的非恒等 Pauli 概率，不是替换概率 $4/15$。

对应单模 Gaussian 信道为
\[
\mathcal G=\mathcal A_G\circ\mathcal L_T,
\qquad G=13/11,\quad T=121/195.
\]
这与 Ahmed et al., *A depolarizing choir sings in Gaussian harmony*, arXiv:2609.39747v2 (2026-10-01), Theorem 6 的参数完全一致。

**证书定理。** 存在下面明确给出的 rank-two、Fock 截断 $K=90$ 输入 $\rho$，使
\[
I_c(\rho,\mathcal T_{140}\circ\mathcal G)
\in[3.4434753155583\times10^{-8},\ 3.476845464505968\times10^{-8}].
\tag{1}
\]
打印的小数是展示值，严格端点是 `seed_certificate.json` 中 `Ic_scaled` 的两个整数除以 $2^{180}$。
由输出数据处理，
\[
I_c(\rho,\mathcal G)\ge I_c(\rho,\mathcal T_{140}\circ\mathcal G)>0.
\tag{2}
\]
(1) 的上界仅适用于截断信道，不是完整 Gaussian 信道的上界。

如需上界，也可额外用尾迹证书 $p_{\rm tail}<2^{-107}$。把截断输出嵌入原输出空间加一个旗标，gentle measurement 给出半迹距
$\epsilon\le\sqrt{p_{\rm tail}}+p_{\rm tail}/2<2^{-52}$。
参考维数仅为 2，Winter 条件熵连续界遂给出
\[
|I_c(\rho,\mathcal G)-I_c(\rho,\mathcal T_{140}\circ\mathcal G)|
< (2+3+52)2^{-52}<2^{-46}.
\tag{2a}
\]
这也严格确认该 rank-two 输入的 $t=2I_c-S(\rho)$ 为负：两个逻辑权重都小于 $3/4$，故
$S(\rho)\ge-\log_2(3/4)>1/4$，而 $2I_c<2^{-23}$。


此外，由原文的显式收敛界可取
\[
M=2^{192},\qquad I_c(\rho_M,\mathcal N^{\otimes M})>2^{-25},
\qquad Q(\mathcal N)>2^{-217}.
\tag{3}
\]
$\rho_M$ 是将 $|m\rangle$ 换成 $M$ qubit Dicke 态 $|D_m^M\rangle$ 的明确有限维输入。长度极其巨大；(3) 只用于无条件正性，不用于提高有意义的数值容量下界。

## 2. 精确输入

读取 `exact_seed.json` 的 91 个整数 $a_0,\ldots,a_{90}$，并令
\[
Z=\sum_{m=0}^{90}a_m^2
=1329227995784915781030361928808234741.
\]
其模 3 等于 2 的分量严格为零。定义
\[
|v_j\rangle=Z^{-1/2}\!\sum_{\substack{0\le m\le90\\m\equiv j\pmod3}}a_m|m\rangle,
\quad j=0,1,
\qquad \rho=|v_0\rangle\langle v_0|+|v_1\rangle\langle v_1|.
\tag{4}
\]
两个向量支撑正交，$\operatorname{Tr}\rho=1$，均非零，故 rank $\rho=2$。
参考纯化为
\[
|\Psi\rangle_{RA}=|0\rangle_R|v_0\rangle_A+|1\rangle_R|v_1\rangle_A.
\]
输入混合权重约为 $0.5748303581895816$，平均光子数约为 $33.29657227070535$；这些小数不参与证明。

`exact_seed.json` SHA256:
`8e3b0e8f19a93011a8d30c5246e951094b62a39b9f43ef7644d603d915f22d8f`。
输入只依赖此整数表，不依赖优化器、浮点求本征值或原文未公开的 codeword 系数。

## 3. 输出截断是 CPTP 下界

令 $\Pi_D=\sum_{r=0}^D|r\rangle\langle r|$，
\[
\mathcal T_D(X)=\Pi_DX\Pi_D+\operatorname{Tr}[(I-\Pi_D)X]|\perp\rangle\langle\perp|.
\]
因此整个输出是有限维密度算符；无需估计无限尾部的熵。
Gauge covariance 保持矩阵元的激发数差。由于参考码支撑模 3 为 0、1，丢弃部分的参考态没有非对角元，故尾部参考块精确为
\[
\operatorname{diag}(q_0-\operatorname{Tr}X_{00},\ q_1-\operatorname{Tr}X_{11}),
\quad q_j=\langle v_j|v_j\rangle.
\tag{5}
\]
参考未被抛弃，(5) 精确计入 $S(RB)$。

有限 Gaussian 输出 $B$ 分成三个 $r\bmod3$ 块；$RB$ 分成三个 $(r-j)\bmod3$ 块。$D=140$ 时，三个 $B$ 块均为 47 维，三个 $RB$ 块均为 94 维，外加 (5) 的旗标。

## 4. 所有矩阵元的严格整数区间

纯损耗作用为
\[
\mathcal L_T(|m\rangle\langle n|)
=\sum_{\ell=0}^{\min(m,n)}\sqrt{\binom m\ell\binom n\ell}
(1-T)^\ell T^{(m+n)/2-\ell}|m-\ell\rangle\langle n-\ell|.
\tag{6}
\]
量子极限放大作用为
\[
\mathcal A_G(|r\rangle\langle s|)
=\sum_{a\ge0}\sqrt{\binom{r+a}a\binom{s+a}a}
\frac{(G-1)^a}{G^{(r+s)/2+a+1}}|r+a\rangle\langle s+a|.
\tag{7}
\]
对非负矩阵偏移 $d$，损耗将 $(m,m+d)$ 送到 $(r,r+d)$，$r\le m$，其系数平方是精确有理数
\[
\ell_{r,m;d}^{\,2}
=\binom mr\binom{m+d}{r+d}
\frac{74^{2(m-r)}121^{2r+d}}{195^{2m+d}}.
\tag{8}
\]
放大将 $(m,m+d)$ 送到 $(r,r+d)$，$r\ge m$，系数平方为
\[
a_{r,m;d}^{\,2}
=\binom rm\binom{r+d}{m+d}
\frac{2^{2(r-m)}11^{2m+d+2}}{13^{2r+d+2}}.
\tag{9}
\]
这些公式使所有系数无须调用非严格的浮点指数函数。

置 $S=2^{180}$。对有理数 $x=u/v\ge0$，整数
\[
c=\operatorname{isqrt}\!\left(\left\lfloor uS^2/v\right\rfloor\right)
\]
满足
\[
c/S\le\sqrt x<(c+1)/S.
\tag{10}
\]
所有输入矩阵元 $a_ma_n/Z$ 也用整除得到上下界。每次区间乘法取四端点乘积的最小、最大值，然后用整数向下、向上除法；加法精确。即使某些高 Fock 系数为负，区间也仍有效。

(8)、(9) 分两次作用在每条矩阵对角线上，产生最终矩阵每项的严格区间。不存在 Kraus 尾部近似：输出超过 140 的部分由迹差精确进入 (5)。

## 5. 本征值无需信任数值库

SciPy 只提供候选基和候选本征值。将其量化为精确有理数
\[
\widehat Q=Q_{\rm int}/2^{60},\qquad
\widehat\Lambda=\operatorname{diag}(\lambda_{\rm int})/2^{60}.
\]
因此 $\widehat Q\widehat\Lambda\widehat Q^T$ 的分母正好为 $2^{180}$，与矩阵元区间一致，以下残差均由整数精确求和。

设
\[
\theta\ge\|\widehat Q^T\widehat Q-I\|_F,\qquad
r\ge\|A-\widehat Q\widehat\Lambda\widehat Q^T\|_F,
\qquad L=\|\widehat\Lambda\|_\infty.
\]
两者均以整数平方和、向上整数平方根得到，且验证 $\theta<1/2$。令 $U$ 为 $\widehat Q$ 的正交极分解部分。则
\[
\|\widehat Q-U\|_\infty\le\theta,\qquad
\|\widehat Q\|_\infty\le\sqrt{1+\theta},
\]
从而
\[
\|\widehat Q\widehat\Lambda\widehat Q^T-U\widehat\Lambda U^T\|_\infty
\le (1+\sqrt{1+\theta})\theta L\le3\theta L.
\]
Weyl 不等式遂给出排序后的每个本征值
\[
|\lambda_i(A)-\widehat\lambda_i|\le r+3\theta L.
\tag{11}
\]
本证书六个块的最大本征值区间半径小于 $2.35\times10^{-14}$。这是检验所得的上界，不是假定的 LAPACK 误差。

## 6. 熵的严格对数区间

对正有理数 $x$，先写 $x=2^ky$，$1\le y<2$，并置
\[
z=\frac{y-1}{y+1}\in[0,1/3).
\]
采用
\[
\ln y=2\sum_{j=0}^{J-1}\frac{z^{2j+1}}{2j+1}+R_J,
\quad
0\le R_J\le\frac{2z^{2J+1}}{(2J+1)(1-z^2)},\quad J=70.
\tag{12}
\]
每项仍用 $2^{-180}$ 整数区间计算。$\ln2$ 用 $z=1/3$ 的同一公式计算。
将 (11) 与正性 $0\le\lambda_i\le1$ 相交，再用 $h(x)=-x\log_2x$ 的单调区间和导数上界，得到每项熵上下界；零附近使用 $h(0)=0$ 与 $h$ 在 $[0,1/4]$ 递增，完全不需对数下截断。

输出的严格熵整数区间为
\[
S(B)\in[3676541389117513381903307284401012220243702870234446016,
3676541389228438600977804206607333548606511598142234140]/2^{180},
\]
\[
S(RB)\in[3676541335945936894625948848352705730101690638605491261,
3676541336346407720153387332404176355832414584438318468]/2^{180}.
\]
因此相干信息的严格分子区间为
\[
[52771105661749919951996835864411288285796127548,
53282501706351855358254627818504820959536742879].
\tag{13}
\]
下端严格大于 $17\cdot2^{151}$，即
\[
I_c(\rho,\mathcal T_{140}\circ\mathcal G)>2^{-25}+2^{-29}.
\tag{14}
\]

## 7. 显式有限 qubit 长度

这里引用原文 SM 的 (IV.32)、(IV.43)、(IV.48)，不把数值收敛当成证明。它们给出
\[
|I_c(\rho_M,\mathcal N^{\otimes M})-I_c(\rho,\mathcal G)|\le\Delta_{M,90},
\]
\[
\Delta_{M,90}=f(\varepsilon_{M,90})+f(\varepsilon^{\rm att}_{M,90})
+\frac{4(1+\eta)\log_2(91)}{\eta M},
\quad f(x)=2x\log_2(91)+(1+x)h_2\!\left(\frac{x}{1+x}\right).
\tag{15}
\]
取 $M=2^{192}$。原文使用的自然对数或底 2 对数均有 $\log M\le256$。粗略上界
\[
\eta>1/2,\quad3\eta-1>1,\quad1-\eta>1/4,\quad1+\eta<2,\quad K+2<128
\]
和 $c=e^{8/13}<3$ 使 (IV.32) 的三个项分别满足
\[
\varepsilon^{\rm cloning}<2^{-38},\qquad
\varepsilon^{\rm loss}<2^{-85},\qquad
\varepsilon^{\rm tail}<2^{-185}.
\tag{16}
\]
具体而言，cloning 根号内第一项小于 $2^{17}/M=2^{-175}$；第二项系数小于 $2^{12}$，而其内部括号小于
\[
\sqrt{512/M}+2/M<2^{-91}.
\]
总根号内小于 $2^{-78}$，再乘 2 得 (16)。loss 根号内小于
\[
2^{15}/M^2+2^{18}/M<2^{-173},
\]
再乘 2 得 $2^{-85}$ 的更松上界。尾项小于 $2^7/M$。故
\[
\varepsilon_{M,90}<2^{-37}.
\]
由 (IV.43)，
\[
\varepsilon^{\rm att}_{M,90}
\le4\sqrt{90}\left(2\log M/M\right)^{1/4}
<2^6(512/M)^{1/4}<2^{-39}.
\tag{17}
\]
所有先决条件也可直接核查：令 $\delta=\sqrt{2\log M/M}$，则
\[
\delta<2^{-91}<\min\{\eta,1-\eta,1/2\},\qquad K\delta<2^{-84}<1/2.
\]
因此典型扇区 $N/M\in[(3\eta-1)/2,(1+\eta)/2]$，特别有 $N>M/2=2^{191}$。原文 (IV.25) 的
\[
N_0=\frac83\left(\frac{1+\eta}{\eta}\right)^2
\log\left(\frac{2+2\eta}{\eta}\right)<72<128,
\]
且 $(1+\eta)K/\eta<3\cdot128<512$。所以 cloning 引理的规模条件均成立。
损耗引理中 $s\le N\le(1+\eta)M/2$，故 $M-s\ge(1-\eta)M/2>M/8>90$。
Theorem 5 的显式 $M$ 阈值 $[16/(1-\eta)^2]\log[16/(1-\eta)^2]<2^{11}$，也远小于所取 $M$。

$f$ 递增；对 $0<x\le2^{-37}$，
\[
f(x)=2x\log_2(91)+(1+x)\log_2(1+x)-x\log_2x
\le(14+3+37)2^{-37}<2^{-31}.
\]
这里 $(1+x)\log_2(1+x)<3x$，且 $-x\log_2x$ 在该区间递增。最后一项小于 $2^7/M=2^{-185}$，故
\[
\Delta_{M,90}<2^{-30}+2^{-185}<2^{-29}.
\tag{18}
\]
将 (14)、(18) 相减，得到 (3)。最后一步 $Q\ge I_c/M$ 是标准相干信息编码定理。

## 8. 对主研究的准确含义

1. 这恢复了 **exact qPauli=1/5 的无条件正容量存在性**，并给出可由纯标准库核验的证书；原论文已经有更强的阈值主张，故不应宣传为阈值新纪录。
2. 该 rank-two seed 只有极小正 $I_c$，而其 $t=2I_c-S(\rho)$ 仍为负。不能把它直接用于要求正 $t$ 的平坦 singlet 种子构造。
3. 若使用此前已证明的 singlet 正则化恒等式 $Q(\mathcal N)=\lim b_n/n$，它推出某些有限块存在正平坦分数 $b_n>0$。但这不是一个显式给出全部系数、长度实用的平坦 singlet 投影证书。
4. 本结果不约束 $\mathcal G_n$，不能替代真正的全码 converse。
5. **Independent audit:** 对抗审查 agent 在独立目录复制输入与证书并重算，通过；这是内部交叉复核，不是外部同行审查或形式化证明助手验证。

## 9. 复现

严格核验（无 NumPy、SciPy 依赖，`-S` 禁用 site-packages）：

```bash
python -S research_round9/seed/certify_seed.py --reuse
```

它读取公开的精确输入和候选有理本征基，重新构造所有矩阵区间、正交与重构残差、对数级数和最终熵证书。已在纯标准库模式通过，约 2.4 秒。

`search_seed.py` 与 `opt_full.py` 仅说明如何找到输入；不参与证书逻辑。`certify_seed.py` 不带 `--reuse` 时可以调用 NumPy/SciPy 产生新候选基，但仍由相同的整数逻辑核验。
