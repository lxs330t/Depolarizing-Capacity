# Round 10 D：一般噪声参数的合法编码基线与目标 twirl 的精确局限

本文件不证明全码覆盖，不证明最终 tight rate，也不将任何单点正性证书作为 converse 的前提。下面分别标明已知编码事实、独立重建的证明、实际 singlet 参数恒等式，以及仍然开放的主问题。所有对数取底 2，除非写作 `ln`。

## 0. 对象与结论范围

物理信道约定为
\[
\mathcal N_p(H)=(1-p)H+\frac p3\sum_{a=x,y,z}\sigma_aH\sigma_a
=\eta H+(1-\eta)\operatorname{Tr}(H)I/2.
\qquad \eta=1-\frac{4p}{3}.
\tag{0.1}
\]
主参数域是 \(0\le p\le1/4\)。\(p\) 是总非单位 Pauli 错误概率，不是每一种 Pauli 的概率，也不是最大混态替换概率。

对完整参考 \(R\)、实际 Bob 输出 \(B\) 与真实互补输出 \(E\)，
\[
I_c=S(B)-S(RB)=S(B)-S(E),\qquad
t=2I_c-S(\tau)=S(\tau)-2I(R:E).
\tag{0.3}
\]
物理 singlet 输入空间是 \(A_n=M_{n,0}\)，\(K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}\)。本文件交付：

1. 任意固定稳定子内码的精确参数化相干信息 \(k-H(L\mid S)\)，以及 repetition 的闭式有限和。这是已知编码机制的独立重建，不声称新颖。
2. 完整四-spin singlet 空间 \(A_4\) 的一个合法 flagged receiver 的一般参数 Pauli-erasure 恒等式；全参数多项式恒等式由精确有理数证明认证。
3. 不含浮点误差的连续区间下界证书。区间成立依赖解析信道降级关系，而不是若干参数点的插值。
4. 对目标 isotropic twirl 的固定 decoder 精确公式：它把相对熵成本化为二元散度，但剩余的合法产品前像成功概率正是核心优化量，不能无结构地宣布成本次线性。

这些编码基线用于审查量词、检验候选 converse 和构造合法下界。它们没有识别全局最优码。

## 1. 先检索的原始文献与适用性审查

查阅日期：2026-10-19。这里不使用综述或搜索摘要替代具体数学证明。

| 原始来源 | 可用事实与范围 | 本项目不能直接导入的结论 |
|---|---|---|
| Shor–Smolin, *Quantum Error-Correcting Codes Need Not Completely Reveal the Error Syndrome*, arXiv:quant-ph/9604006 | 简并内码可以保留不完整错误标签，超越非简并 hashing 思路 | 并不证明任意实际 singlet 码都等价于 repetition |
| DiVincenzo–Shor–Smolin, *Quantum Channel Capacity of Very Noisy Channels*, arXiv:quant-ph/9706061 | cat 内码加外随机码；内码相干信息给可达率 | 是下界构造，不是最终容量公式；正文存在已发表 erratum，故本文件独立推导所用公式 |
| Smith–Smolin, *Degenerate Quantum Codes for Pauli Channels*, arXiv:quant-ph/0604107 | 一般 Pauli 参数与简并码结构；连接编码可提升可达率 | 不能从小码性能推出全码 converse |
| Devetak, *The private classical capacity and quantum capacity of a quantum channel*, arXiv:quant-ph/0304127 | 固定块相干信息正部除以块长给不辅助量子通信可达率 | 该可达率不等于固定块最优值，更不自动给有效 regularization 模量 |
| Kann–Bloch–Kudekar–Urbanke, *Stabilizer-Code Channel Transforms Beyond Repetition Codes for Improved Hashing Bounds*, arXiv:2601.15505v2 | §III 和 Appendix A：完整 symplectic tableau 聚合逻辑错误与 syndrome，rate \([k-H(L\mid S)]/m\) | 数值例子主要是偏置独立 Pauli family；不能直接声称对本项目的各向同性信道有新的最优下界；原文 §IV-D 明确提醒离散参数网格 envelope 不能证明中间参数 |
| Agarwal et al., *Enhanced quantum capacity thresholds from symmetry*, arXiv:2605.09138v2 | §3：对全对称输入的 Schur-Weyl 块对角化；§4：rank-two symmetric 输入的可达阈值；§5：简并机制 | 全对称输入不是完整 singlet multiplicity 输入；该文的 depolarizing \(p\) 是每个非单位 Pauli 的概率，读数必须乘 3 才能与本文件的总错误概率比较；阈值下界不等于 tight rate |
| Ahmed et al., *A depolarizing choir sings in Gaussian harmony*, arXiv:2609.39747v2，用户已上传原文 | 原文 Theorem 6：\(\eta\)-参数下 emergence 到 \(\mathcal A_{(1+\eta)/(2\eta)}\circ\mathcal L_{2\eta^2/(1+\eta)}\)，带有限 cutoff 误差 | 固定能量 cutoff 的 CV 正性可给下界；不是全 singlet 输入的正规形或 converse。原网页当前无法直接读取，所用参数已与本地上传原文核对 |
| Vollbrecht–Werner, *Entanglement Measures under Symmetry*, arXiv:quant-ph/0010095 | 群 twirl 可简化不变状态的相对熵优化 | 简化后的比较集合必须保留原本合法前像；不能把任意 isotropic 态宣布为实际产品输出 |

原始链接：

- https://arxiv.org/abs/quant-ph/9604006
- https://arxiv.org/abs/quant-ph/9706061
- https://arxiv.org/abs/quant-ph/0604107
- https://arxiv.org/abs/quant-ph/0304127
- https://arxiv.org/html/2601.15505v2
- https://arxiv.org/html/2605.09138v2
- https://arxiv.org/abs/2609.39747v2
- https://arxiv.org/abs/quant-ph/0010095

检索向本轮提供两个直接启发：编码端应计算保留 syndrome 的条件逻辑熵；表示论上的极大简并可以改善下界，但不允许把受限输入优化写成全输入上界。下面均给出所需推导。

## 2. 一般稳定子内码：相干信息精确等于条件逻辑熵

固定任意 \([[m,k]]\) 稳定子码，投影为 \(Q\)，输入为 \(\pi_Q=Q/2^k\)。将 Pauli 群除去相位，分解为
\[
e=tH+\ell_XL_X+\ell_ZL_Z+sG,
\tag{2.1}
\]
其中 \(t\in\mathbb F_2^{m-k}\) 是稳定子标签，\(s\in\mathbb F_2^{m-k}\) 是 syndrome，\(\ell=(\ell_X,\ell_Z)\in\mathbb F_2^{2k}\) 是逻辑 Pauli 标签。定义
\[
P_p(\ell,s)=\sum_t
(1-p)^{m-|e(t,\ell,s)|}(p/3)^{|e(t,\ell,s)|}.
\tag{2.2}
\]
每项非负，且 \(\sum_{\ell,s}P_p(\ell,s)=1\)。这是有限个显式 \(p\)-多项式，或者等价的非负 Bernstein 形式。

取编码最大纠缠纯化 \(|\Phi_Q\rangle\)。不同 syndrome 对应正交物理码空间。给定 syndrome 后，任意逻辑 Pauli 都保持 Bob 的编码最大混态不变，因此
\[
S(B)=H(S)+k.
\tag{2.3}
\]
在 \(RB\) 上，同一稳定子 coset 只产生相同纯态，不同 \((\ell,s)\) 产生正交的编码 Bell 态。故
\[
S(RB)=H(L,S).
\tag{2.4}
\]
于是精确地
\[
\boxed{I_c(\pi_Q,\mathcal N_p^{\otimes m})=k-H_p(L\mid S).}
\tag{2.5}
\]
固定 syndrome 后的 Pauli correction 仅置换逻辑错误标签，不改变式 (2.5)。外层标准随机码给合法可达率
\[
\boxed{R_Q(p)=\frac{[k-H_p(L\mid S)]_+}{m}\le Q(\mathcal N_p).}
\tag{2.6}
\]
这不要求接收方把所有物理错误识别出来；简并改善来自将许多物理错误聚合到同一逻辑 coset。另一方面，普通稳定子码的物理码空间一般不包含于 \(A_m\)。因此不能将式 (2.5) 的值直接记作 \(b_m(p)\)；要么只作为 \(Q(\mathcal N_p)\) 的编码下界，要么另外给出合法 singlet 编译及其成本。

## 3. repetition 内码的闭式参数公式

固定 \(m\ge1\)，取码
\[
Q_m=|0^m\rangle\langle0^m|+|1^m\rangle\langle1^m|.
\tag{3.1}
\]
它编码一个 qubit，稳定子可取 \(Z_iZ_{i+1}\)。将单点 Pauli 记成 \(X^xZ^z\)，有
\[
P(0,0)=1-p,\quad
P(1,0)=P(0,1)=P(1,1)=p/3.
\tag{3.2}
\]
设
\[
r=2p/3,\qquad s=1-2p/3,\qquad \eta=1-4p/3.
\tag{3.3}
\]
对比特翻转串 \(x\in\{0,1\}^m\)，\(|x|=w\)，其总概率和相位奇偶 character 分别是
\[
\begin{aligned}
\Pr(X=x)&=s^{m-w}r^w,\\
\sum_z(-1)^{|z|}\Pr(X=x,Z=z)
&=\begin{cases}\eta^m,&w=0,\\0,&w>0.\end{cases}
\end{aligned}
\tag{3.4}
\]
第二式中只要存在一个 \(x_i=1\)，该点的 \(X\) 和 \(Y\) 概率相同，相位 character 就抵消。

syndrome 确定二元类 \(\{x,\bar x\}\)。选代表满足 \(x_1=0\)，令其重量为 \(j\in\{0,\ldots,m-1\}\)，共有 \(\binom{m-1}{j}\) 个此类。定义
\[
A_j=s^{m-j}r^j,\qquad B_j=s^jr^{m-j},\qquad C_j=A_j+B_j.
\tag{3.5}
\]
对于 \(j>0\)，给定这一个 syndrome，四个逻辑 Pauli 的未归一概率为
\[
(A_j/2,A_j/2,B_j/2,B_j/2).
\tag{3.6}
\]
零 syndrome 对应 \(j=0\)，其四个概率为
\[
\bigl((A_0+\eta^m)/2,(A_0-\eta^m)/2,B_0/2,B_0/2\bigr).
\tag{3.7}
\]
直接计算条件熵，得到
\[
\boxed{
c_m(p):=I_c(\pi_{Q_m},\mathcal N_p^{\otimes m})
=s^m\left[1-h_2\!\left(\frac{1+(\eta/s)^m}{2}\right)\right]
-\sum_{j=0}^{m-1}\binom{m-1}{j}C_jh_2(A_j/C_j).
}
\tag{3.8}
\]
在零概率端点用 \(0\log0=0\) 连续延拓。

推导可逐项核对：逻辑比特翻转的条件熵为式 (3.8) 的求和项；除 \(x=0^m\) 外，相位奇偶完全均匀；\(x=0^m\) 部分的相位熵下降恰为第一个正项。因此
\[
R_{\rm cat,m}(p)=[c_m(p)]_+/m
\tag{3.9}
\]
是合法量子容量下界。\(m=1\) 时退化为
\[
c_1(p)=1-h_2(p)-p\log3.
\tag{3.10}
\]

### 连续参数区间无需数值插值

对 \(0\le p\le p_0<3/4\)，令
\[
q=\frac34\left(1-\frac{1-4p_0/3}{1-4p/3}\right).
\tag{3.11}
\]
则 \(0\le q\le3/4\)，并且 Bloch 收缩率相乘给出精确恒等式
\[
\mathcal N_{p_0}=\mathcal N_q\circ\mathcal N_p.
\tag{3.12}
\]
固定输入的相干信息在 Bob 后处理下不增加，因此
\[
c_m(p)\ge c_m(p_0).
\tag{3.13}
\]
这证明的是整个区间，而不是检查有限个 \(p\) 值。

纯有理数加严格 logarithm 余项证书给出
\[
\begin{aligned}
c_5(3807/20000)
&\in[0.0000132827633602258085,\,
       0.0000132827633602258086],\\
c_5(3807/20000)/5
&\in[0.0000026565526720451617,\,
       0.0000026565526720451618].
\end{aligned}
\tag{3.14}
\]
特别地
\[
\boxed{
\forall p\in[0,3807/20000],\qquad
Q(\mathcal N_p)>2.65\times10^{-6}.
}
\tag{3.15}
\]
此外
\[
c_1(1893/10000)
\in[-0.0000382166766229821732,\,
     -0.0000382166766229821731].
\tag{3.16}
\]
由于 \(h_4'(p)=\log[3(1-p)/p]>0\) 于 \(0<p<3/4\)，整个
\[
p\in[1893/10000,3807/20000]
\tag{3.17}
\]
上，简单 hashing 正部为零，而五-cat 下界严格为正。这只是经典已知机制的严格区间复现，不是新的阈值纪录。

## 4. 直接位于实际 \(A_4\) 的一般参数合法编码

### 4.1 完整 singlet 逻辑基

在四个物理 qubit 上取
\[
\begin{aligned}
|s_0\rangle&=(|0101\rangle-|0110\rangle-|1001\rangle+|1010\rangle)/2,\\
|s_1\rangle&=(2|0011\rangle+2|1100\rangle-|0101\rangle-|0110\rangle
-|1001\rangle-|1010\rangle)/(2\sqrt3).
\end{aligned}
\tag{4.1}
\]
两者正交归一，均被 \(J_z,J_+,J_-\) 湮灭。四 spin 的 singlet multiplicity 为 2，因此这正好是完整 \(A_4\)。令 \(V|i\rangle=|s_i\rangle\)，\(P_0=VV^\dagger\)。

Bob 的合法 CPTP 接收映射为：测量 \(P_0,I-P_0\)；成功时用 \(V^\dagger\) 解码；失败时输出独立正交 erasure 旗标 \(|e\rangle\)。所有结果都被保留，没有后选择、没有环境访问、没有 Bob 到 Alice 通信。

### 4.2 完整参数通道恒等式

定义未归一成功分支
\[
\mathcal S_\eta(H)=V^\dagger\mathcal N_p^{\otimes4}(VHV^\dagger)V.
\tag{4.2}
\]
直接物理重建得到
\[
\boxed{\mathcal S_\eta(H)=\sum_{\ell\in\{I,X,Y,Z\}}a_\ell(\eta)\sigma_\ell H\sigma_\ell,}
\tag{4.3}
\]
其中
\[
\begin{aligned}
a_I(\eta)&=\frac{1+10\eta^2+8\eta^3+13\eta^4}{32},\\
a_X(\eta)=a_Z(\eta)&=\frac{(1-\eta)^2(5\eta^2+2\eta+1)}{32},\\
a_Y(\eta)&=\frac{(1-\eta)^3(1+3\eta)}{32},\\
a(\eta):=\sum_\ell a_\ell(\eta)&=\frac{1+2\eta^2+5\eta^4}{8}.
\end{aligned}
\tag{4.4}
\]
在 \(0\le\eta\le1\)，全部权重非负，且 \(a\le1\)。因此成功概率与逻辑输入无关，完整解码信道为
\[
\boxed{
\mathcal E_\eta(H)
=\sum_\ell a_\ell(\eta)\sigma_\ell H\sigma_\ell
\oplus(1-a(\eta))\operatorname{Tr}(H)|e\rangle\langle e|.
}
\tag{4.5}
\]

这里的通道恒等式由有限精确检查认证，但其证明不是参数插值假设：每个物理单点 map 在 \(\eta\) 上一次，所以式 (4.2) 每个矩阵元在 \(\mathbb Q(\sqrt3)[\eta]\) 中次数不超过 4。对四个矩阵单位 \(|i\rangle\langle j|\)，在五个不同有理值
\[
\eta\in\{0,1/4,1/2,3/4,1\}
\tag{4.6}
\]
分别以精确有理数和 \(\sqrt3\) 系数重建全部物理矩阵元。结果与式 (4.3) 一致，故差多项式有五个根而次数不超过 4，恒等于零。这是所有 \(\eta\) 的代数证明。证书还验证了式 (4.1) 的 spin-zero 条件。

### 4.3 相干信息、平坦分数与连续区间种子

对逻辑最大混态 \(I/2\)，成功分支 Bob 输出为 \(I/2\)，归一化 Bell 概率为 \(w_\ell=a_\ell/a\)。失败分支 \(RB\) 状态为 \(I_R/2\otimes|e\rangle\langle e|\)。因此
\[
\begin{aligned}
S(B)&=h_2(a)+a,\\
S(RB)&=h_2(a)+aH(w)+(1-a),\\
\boxed{c_{\rm sg}(p):=I_c(I/2,\mathcal E_\eta)
&=a[1-H(w)]-(1-a).}
\end{aligned}
\tag{4.7}
\]
因为 \(\mathcal E_\eta\) 是 \(K_{4,p}\) 的合法 Bob 后处理，
\[
I_c(\pi_{A_4},K_{4,p})\ge c_{\rm sg}(p),\qquad
b_4(p)\ge 2c_{\rm sg}(p)-1.
\tag{4.8}
\]
此外，可在逻辑 qubit 上使用外层码，得到
\[
\boxed{Q(\mathcal N_p)\ge[c_{\rm sg}(p)]_+/4.}
\tag{4.9}
\]
外层编码输入在 \((A_4)^{\otimes k}\subseteq A_{4k}\) 内，因此这一构造从头至尾保持实际 singlet 输入。它不是把普通 repetition 码未经证明地塞入 singlet。

严格证书在 \(p_0=1/20\) 给出
\[
\begin{aligned}
c_{\rm sg}(1/20)&\in
[0.6112477363496831236335,\,
 0.6112477363496831236336],\\
2c_{\rm sg}(1/20)-1&\in
[0.2224954726993662472671,\,
 0.2224954726993662472672].
\end{aligned}
\tag{4.10}
\]
对整个 \(0\le p\le1/20\)，Bob 可以先在物理四 qubit 输出上补加式 (3.11) 的噪声，将实际信道精确变成 \(\mathcal N_{1/20}^{\otimes4}\)，再应用固定 flagged decoder。因此
\[
\boxed{
\forall p\in[0,1/20],\qquad
b_4(p)>0.2224.
}
\tag{4.11}
\]
这里没有假设已解码的 Pauli-erasure family 随 \(p\) 单调。只使用物理噪声的精确后处理关系，所以连续区间结论合法。物理 singlet 张量嵌入与 \(t\) 的产品可加性还给出
\[
b_{4k}(p)>0.2224\,k,
\qquad p\in[0,1/20],\ k\ge1.
\tag{4.12}
\]
这些常数远非最优。该结果的用途是给一个不依赖指定内部噪声点的、实际 singlet 空间中的合法参数区间基线；它不建立困难高噪声区的正性，也不作为 converse 前提。

## 5. 目标 isotropic twirl：精确二元化，但未降低主问题难度

这一节不局限于 Pauli 信道或 \(p\)，因此可检验候选方法是否真正使用了实际 \(K_{n,p}\) 的结构。

### 5.1 固定 decoder 与真正合法的比较集合

令 \(K_i:A_i\to B_i\) 为任意有限维信道，\(\dim R_i=M_i\)，\(M=M_1M_2\ge2\)。定义产品合法输出凸包
\[
\mathfrak P_K=\operatorname{conv}\{\sigma_1\otimes\sigma_2:
\sigma_i=(\operatorname{id}_{R_i}\otimes K_i)(\xi_i),\ 
\xi_i\in\mathcal D(R_iA_i)\}.
\tag{5.1}
\]
取固定合法 Bob decoder \(\mathcal D:B_1B_2\to C_1C_2\)，目标 \(\Phi_M=\Phi_{M_1}\otimes\Phi_{M_2}\)。对一个合法联合输入，设
\[
\omega_{\mathcal D}=(\operatorname{id}_R\otimes\mathcal D)(\omega),
\qquad F=\operatorname{Tr}(\Phi_M\omega_{\mathcal D}).
\tag{5.2}
\]
同一 decoder 对比较态的成功概率形成一个紧区间
\[
\mathcal Q_{\mathcal D}
=\{\operatorname{Tr}[\Phi_M(\operatorname{id}\otimes\mathcal D)(\sigma)]
:\sigma\in\mathfrak P_K\}
=[q_{\min},q_{\mathcal D}^*].
\tag{5.3}
\]
紧性来自有限维密度矩阵集合紧、映射连续与凸包有限维紧性。特别地，取各 \(R_i\) 为最大混态并与物理输入独立，则任意 \(\mathcal D\) 下的目标重叠为 \(1/M^2\)。故
\[
q_{\min}\le1/M^2\le q_{\mathcal D}^*.
\tag{5.4}
\]

### 5.2 精确二元相对熵

令
\[
\mathcal T_M(H)
=\operatorname{Tr}(\Phi_M H)\Phi_M
+\frac{\operatorname{Tr}[(I-\Phi_M)H]}{M^2-1}(I-\Phi_M).
\tag{5.5}
\]
这既是一个 CPTP 测量制备映射，也是 \(U\otimes\bar U\) 的 isotropic twirl。它保持目标重叠，并将任意状态变成
\[
\rho_F=F\Phi_M+\frac{1-F}{M^2-1}(I-\Phi_M).
\tag{5.6}
\]
两个这样的态在两个正交块上均匀，故直接求谱得
\[
\boxed{D(\rho_F\Vert\rho_q)=d_2(F\Vert q).}
\tag{5.7}
\]
于是，若将原解码后成本放松为共同 twirl 之后的成本，其精确值为
\[
u_{\mathcal D}^{\rm iso}(F)
=\inf_{q\in[q_{\min},q_{\mathcal D}^*]}d_2(F\Vert q).
\tag{5.8}
\]
由于
\[
\frac{\partial}{\partial q}d_2(F\Vert q)
=\frac{q-F}{q(1-q)\ln2},
\tag{5.9}
\]
当 \(F\ge q_{\mathcal D}^*\)，
\[
\boxed{u_{\mathcal D}^{\rm iso}(F)=d_2(F\Vert q_{\mathcal D}^*).}
\tag{5.10}
\]
当 \(F\in[q_{\min},q_{\mathcal D}^*]\)，成本为零。在主应用中 \(F\ge f_0>0\)，大目标维数保证 \(1/M^2\le f_0\)；因此只需上述两个分支。

相对熵数据处理只给
\[
u_{\mathcal D}^{\rm iso}(F)
\le\inf_{\sigma\in\mathfrak P_K}
D\bigl(\omega_{\mathcal D}\Vert(\operatorname{id}\otimes\mathcal D)(\sigma)\bigr),
\tag{5.11}
\]
不能反向将两个成本视为相等。特别地，\(\mathcal T_M\) 也作用于参考系统，通常不是一个 Bob-only decoder。若将它加入证明，应明确这是保留合法前像标签的共同后处理放松；不能声称 twirl 后任意 isotropic 比较态都属于原来的 Bob 解码后凸包。

### 5.3 二元化后还剩什么？

对一个固定状态 \(\sigma_{R_iB_i}\)，令
\[
f_{M_i}(\sigma_i)
=\max_{\mathcal D_i}\operatorname{Tr}\bigl[\Phi_{M_i}
(\operatorname{id}\otimes\mathcal D_i)(\sigma_i)\bigr].
\tag{5.12}
\]
上一轮的合法 decoder SDP 已证明
\[
f_{M_1M_2}(\sigma_1\otimes\sigma_2)
=f_{M_1}(\sigma_1)f_{M_2}(\sigma_2).
\tag{5.13}
\]
为使该依赖可直接核查，其原始和对偶分别是
\[
f_M(\sigma)
=\max_{Q\succeq0,\ \operatorname{Tr}_RQ=I_B/M}\operatorname{Tr}(Q\sigma)
=\min_{I_R\otimes Y\succeq\sigma}\operatorname{Tr}(Y)/M.
\]
严格对偶可行点 \(Y=cI\) 保证强对偶。对偶可行 \(Y\) 自动非负。产品原始解给乘法性的下界，产品对偶解由
\(\sigma_1\otimes\sigma_2\preceq(I\otimes Y_1)\otimes(I\otimes Y_2)\)
给上界；两界相等即式 (5.13)。这里包含任意纠缠联合 decoder，没有预设其可分解。
定义真正局部生成最优重叠
\[
g_i(K_i,M_i)
=\max_{\xi_i\in\mathcal D(R_iA_i)}
f_{M_i}\bigl((\operatorname{id}\otimes K_i)(\xi_i)\bigr).
\tag{5.14}
\]
由线性目标和式 (5.13)，任意固定联合 decoder 都有
\[
\boxed{q_{\mathcal D}^*\le g_1(K_1,M_1)g_2(K_2,M_2).}
\tag{5.15}
\]
反过来，选局部最优输入与产品最优 decoder 后达到等号，因此
\[
\boxed{\max_{\mathcal D}q_{\mathcal D}^*
=g_1(K_1,M_1)g_2(K_2,M_2).}
\tag{5.16}
\]
右边正是需要提取的局部编码能力，不是只由目标维数决定的平凡量。

对于 \(F\ge f_0\) 且 \(F\ge q_{\mathcal D}^*\)，展开二元散度：
\[
\begin{aligned}
u_{\mathcal D}^{\rm iso}(F)
&=-h_2(F)+F\log(1/q_{\mathcal D}^*)
+(1-F)\log[1/(1-q_{\mathcal D}^*)]\\
&\ge f_0\log(1/q_{\mathcal D}^*)-1\\
&\ge f_0\log\frac1{g_1(K_1,M_1)g_2(K_2,M_2)}-1.
\end{aligned}
\tag{5.17}
\]
另一方面，\(d_2(F\Vert q)\) 在 \(F\in[q,1]\) 上为凸函数，端点值为 \(0,\log(1/q)\)，故
\[
d_2(F\Vert q)\le\log(1/q),\qquad F\ge q.
\tag{5.18}
\]
于是固定 decoder 的 relaxed 成本与 \(-\log q_{\mathcal D}^*\) 在常数因子与加法常数内等价。

**结论。** 目标 twirl 的确使量子相对熵计算精确变成二元计算，但不能凭借“成功重叠是常数”便得到 \(u=o(n)\)。若合法产品前像在该目标上的重叠为 \(2^{-cn}\)，成本仍是线性的。要得到次线性成本，必须另外证明 \(q_{\mathcal D}^*\ge2^{-o(n)}\)，或者通过合法重优化寻找达到此性质的 decoder。这已经要求接近本项目的局部生成性能核心。独立 E 分支给出了混合 good decoder 与 product-optimal decoder 后的进一步优化等价性；请与其证明交叉检查。

这也说明若候选“覆盖定理”完全不使用实际 \(K_{n,p}\) 的算子结构，而只使用式 (5.5)，它很可能只是以新成本记号重述所需局部成功概率下界。

## 6. 证书算法、复跑与适用范围

运行：

```bash
python3 -S research_round10/coding/certify_general_p_codes.py
```

脚本不依赖 NumPy、SciPy、SymPy 或外部精度库。

对正有理数 \(x\)，先精确分解 \(x=2^k y\)，\(1\le y<2\)。令 \(z=(y-1)/(y+1)\in[0,1/3)\)，使用
\[
\ln y=2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1}+R_N,
\qquad
0\le R_N\le
\frac{2z^{2N+1}}{(2N+1)(1-z^2)}.
\tag{6.1}
\]
同样计算 \(\ln2\)，并在正分母区间上做严格有理数除法，得到 \(\log_2x\) 的上下界。熵以正系数逐项累加，负号交换区间端点。最终小数全部向外取整；JSON 内的小数区间是证书的可读输出，权威验证由脚本里的 exact inequalities 给出。

脚本共独立枚举 109220 个物理 Pauli 模式，核对 \(m\le7\) 的公式；这部分是有限实例校验。式 (3.8) 的全 \(m\) 结论由 §3 的逐项组合证明给出。五个节点认证 §4 的 degree-4 恒等式则是有界次数代数证明，可以严格推出连续参数结论。这两种有限检查的逻辑地位不同。

区间下界始终使用式 (3.12) 的解析信道降级关系，没有从浮点曲线推测中间参数。

## 7. 对最终 tight 问题的精确意义

已交付的编码下界可以作为一般参数的合法 lower-bound family；它们可用于反驳过强候选 converse，并校准边界区域的正规化。没有任何步骤使用指定内部噪声点的正性来支持全区间结论。

尚未交付：

- 所有近最优实际 \(A_n\otimes A_n\) 输入的低成本代表；
- 对成本高的输入，由真实泄漏或局部重优化统一补偿的定理；
- 任一紧参数区间上的有效全码 regularization 模量；
- \(R_*(p)\) 的最终 tight 函数或解析最优码。

目标 twirl 分析让下一步更集中：必须使用实际 \(w_\mu(p)\) 和共同压缩算子 \(L_{\nu\mu}\) 约束局部生成重叠、或者直接控制净增益。仅仅进一步对目标做 twirl，不会产生这种约束。
