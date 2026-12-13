# 退极化信道的两个临界端点

2026-12-13 · 独立研究交接稿。解析推导尚待外部核查。包内验证程序检查有理数证书、代数恒等式与若干非对易矩阵实例，所有块长的解析结论仍须独立验证。

## 本轮最重要的修正

令 \(\mathcal N_p(\rho)=(1-p)\rho+(p/3)\sum_{j=1}^3 P_j\rho P_j\)。\(P_j=X,Y,Z\) 为标准 Pauli 矩阵，p 是总非恒等错误率。\(R(p)=\mathsf R_\to(p)\) 定义为在 \((\mathrm{id}\otimes\mathcal N_p)(\Phi_2)\) 的独立副本上、只允许 Alice 向 Bob 作经典通信的渐近 Bell 对蒸馏率。由 Pauli 信道传态模拟和前向辅助不增加量子容量，\(R(p)=Q(\mathcal N_p)\)。写
\[
 H(p)=1-h_2(p)-p\log_2 3,\quad
 \eta=1-4p/3,\quad \nu=2\sqrt{(1-p)p/3}+2p/3 .
\]

**旧式（★）的右端二次律被本轮推导排除。** 记 \(\epsilon=1/4-p\)，则在 \(0<\epsilon\le512^{-2}\)，
\[
 \boxed{0\le R(p)\le Q_{\rm ss}(\mathcal N_p)
 \le48000\epsilon\,\exp[-1/(1024\sqrt\epsilon)].}
\]
无辅助上界已在 第1篇 中对任意 n 和任意输入给出，不需要假设哈希区间的端点，也不依赖先前的研究稿。取 \(p=0.2499999999\)，旧式大于 \(10^{-20}\)，此上界小于 \(2\times10^{-48}\)。没有用真实容量数据拟合。



第2篇 得到反向的辅助可达性
\[
 -\ln Q_{\rm ss}(\mathcal N_{1/4-\epsilon})=\Theta(\epsilon^{-1/2}).
\]
\(Q_{\rm ss}\) 允许额外的对称侧信道，Q 不允许。上式的下界方向尚未传回真实 Q。平方根指数在右端来自一个可计算的对数谱窗口和指数频率尾。这里不主张发现了标准二维 XY 模型的普适类。

第3篇 给出另一条真实编码的精确零结论。若 \(0<\epsilon\le(16384n)^{-2}\)，则 \(N_p^{\otimes n}\) 的最大相干信息和单次私密信息均为零。要以至少 \(0.9\) 的纠缠保真度传一个逻辑比特，所需使用次数至少为 \(0.3725\,e^{1/(1024\sqrt\epsilon)}/(48000\epsilon)\)。固定 n 的等号不得换成无界正则化等号。

## 左端与整个区间

取 \(p_\times=0.18384175031498\ldots\) 满足 \(\nu=\eta^2\)，等价于 \(\eta^3+\eta^2=1\)。第4篇 说明对于某个与 n 无关的常数 \(\tau_*>0\)，满足 \(2^n\|\rho\|_\infty\le1+\tau_*\) 的一切输入在 \(p\le p_\times\) 都不能超过 hashing。这个邻域允许跨位纠缠和一般非稳定子输入。在任意固定的更小正邻域中，对所有块长的最佳每位超额 G 有
\[
 \ln G=
 \frac{\ln\nu_\times}{2g}
 [\ln(1/g)+\ln\ln(1/g)+O(1)],\qquad
 g=\ln(\nu/\eta^2)\downarrow0 .
\]
这严格小于上一轮无限制多层码所达的平方根指数尺度。受限族的临界点精确，完整函数仍然未知。

| 位置 | 无辅助容量目前可用的信息 |
|---|---|
| \(0\le p\le p_L=0.0315832758935584\ldots\) | 上一轮研究稿的全输入等号 \(R=H\)，上轮证明在 previous.zip 中 |
| \(p_L<p\le p_\times\) | 一般输入仍开放，本轮给出谱受限精确等号 |
| \(p_\times<p<p_h=0.189289624915\ldots\) | 上轮真实校验说明 \(R>H>0\) |
| \(p=p_h\) | \(H=0\)，真实编码严格正 |
| \(p_h<p<1/4\) | \(H<0\)，文献有正容量点，最大正容量阈值尚未知。靠近 1/4 的新上界排除了所有非零幂律 |
| \(p=1/4\) | 反可降解给 \(R=0\) |

最值得检验的新版猜想可以写成 \(p_{\rm on}=p_\times\) 与 \(p_0=1/4\)，并在两端分别对 \(R-H\) 和 \(R\) 猜测平方根指数。现有左端是一般下界，右端是一般上界，二者不能拼成双侧等价式。若真实容量提前消失，右端上界仍全部成立。第5篇 列出文献状态、证据强弱、已有未审稿构造的来源以及优先复核点。


配套交接压缩包包含独立验证脚本、英文 LaTeX 稿、全部上轮证明和数值检查。英文稿在当前环境只检查了源码结构，尚未编译。


---

# 第1篇　反可降解端点的平方根指数上界

2026-12-13，研究推导，尚未外部复核。本文的相对熵以 nat 计，容量以 bit/次计。所有参考系统有限维且维数任意。本文不依赖此前低噪声定理、左端猜想或右端正容量假设。

## 1　命题与应用范围

取
\[
 N_p(X)=(1-p)X+\frac p3\sum_{j=1}^3\sigma_j X\sigma_j,\quad
 q=p/3,\quad w=1-p,\quad\eta=1-4q,\quad
 \nu=2\sqrt{wq}+2q,\quad \epsilon=\tfrac14-p.
\]
\(\sigma_j\) 依次为 \(X,Y,Z\) 三个标准 Pauli 矩阵。写 \(B=N_p,E=N_p^c\)。本文证明，若 \(0<\epsilon\le 512^{-2}\)，则
\[
 \boxed{
 Q(N_p)\le Q_{\rm ss}(N_p)
 \le 48000\,\epsilon\,\exp[-1/(1024\sqrt{\epsilon})].}
 \tag{U}
\]
常数是为易于复核而选的宽松值。可与普通线性上界取小。实际结论是任意 \(\rho_{UFA}\) 经一次等距 \(A\to BE\) 后
\[
 I(U:BF)-I(U:EF)
 \le 48000\,\epsilon\,\exp[-1/(1024\sqrt{\epsilon})] . \tag{1}
\]
[Smith–Smolin–Winter](https://arxiv.org/pdf/quant-ph/0607039) 引理 1、定理 2 给 \(Q_{\rm ss}=\sup [I(U:BF)-I(U:EF)]/(2\ln 2)\)，辅助系统的优化与 (1) 的量词相同。因 \(2\ln2>1\)，(1) 推出 (U)。

对无辅助容量也可直接使用 (1)。任取纯化输入 \(UA^n\)，完整输出 \(UB^nE^n\) 纯，故
\[
 2I_c=I(U:B^n)-I(U:E^n)
 =\sum_i[I(U:B_iF_i)-I(U:E_iF_i)],\quad F_i=B_{<i}E_{>i}.
\]
取每一项时其余位置先过等距再取所需边缘，符合 (1)。除以 \(2n\ln2\) 再对所有块取上确界即可。这样，任意非稳定子编码也在覆盖范围内。

## 2　把相对熵写成对数尺度下的二次优化

可先将 \(\rho_{UFA}\) 混入正比例的全混态以保证满秩，最后对每个固定维数取极限。记 \(D_0=UF\) 为参考空间，在 \(A D_0\) 上取态对
\[
 \rho=\rho_{UFA},\qquad \sigma=\rho_U\otimes\rho_{FA}
\]
（按需重排张量因子）。设 \(R=\rho_{D_0},S=\sigma_{D_0}\)。用 \(B_1,B_2\) 和 \(E_1,E_2\) 表示 \(B,E\) 作用于这对态的输出，参考腿保持原样。(1) 左端就是 \(D(B_1\Vert B_2)-D(E_1\Vert E_2)\)。

给任意正定态对 \(P,Q\) 及 \(t=e^u>0\)，定义
\[
 K_{P,Q}=L_P+tR_Q,\quad
 L_P Y=PY,\quad R_QY=YQ,\qquad
 Y_{P,Q}=K_{P,Q}^{-1}P .
\]
以下内积为未归一化 Hilbert–Schmidt 内积，\(\|Y\|_K^2=\langle Y,KY\rangle\)。对所有复矩阵 Y，有
\[
 {\cal F}_{P,Q}(Y)=2\operatorname{Re}\langle P,Y\rangle-\|Y\|_{K_{P,Q}}^2,
 \quad
 f_{P,Q}=\max_Y{\cal F}_{P,Q}(Y)
 =\langle P,K_{P,Q}^{-1}P\rangle,\qquad
 f_{P,Q}-{\cal F}_{P,Q}(Y)=\|Y-Y_{P,Q}\|_{K_{P,Q}}^2 .
 \tag{2}
\]
这里 Y 一般不自伴。以两矩阵各自的谱基作行、列基，则
\[
 (Y_{P,Q})_{ab}=\frac{p_a}{p_a+tq_b}\langle a|b\rangle,\quad
 f_{P,Q}=\sum_{ab}p_a|\langle a|b\rangle|^2\frac{p_a}{p_a+tq_b}.
\]
因为 \(\int_0^\infty [v/(v+t)-1/(1+t)]dt/t=\ln v\)，
\[
 D(P\Vert Q)=\int_{\mathbb R}[f_{P,Q}(e^u)-(1+e^u)^{-1}]\,du . \tag{3}
\]
这与 Petz 相对模算子积分及 Kosaki 变分表示有关。上式的推导直接适用于非对易态。

下文用 \(K_B,f_B,Y_B\) 等简写，令 \(K=L_R+tR_S\) 作用于参考矩阵。取 \(Y_0=I_2\otimes K^{-1}R\)，写
\[
 Y_B=I_2\otimes H_0+\sum_{j=1}^3\sigma_j\otimes H_j,\qquad H=(H_1,H_2,H_3).
\]
把 (2) 限制到所有 \(I_2\otimes J\)，恰好得到参考态对的优化。故 \(Y_B-Y_0\) 对该子空间为 \(K_B\) 正交，且
\[
 \|Y_B-Y_0\|_{K_B}^2=f_B-f_{R,S},
 \quad \int_{\mathbb R}\|Y_B-Y_0\|_{K_B}^2\,du
 =I(U:B|F)\le2\ln2 . \tag{4}
\]
最后一个上界只用 B 的维数。它消去了可能随参考维数增大的 \(I(U:F)\)。

## 3　互补端的一次精确配方

取环境为两比特 \(A'G\)，\(A'\simeq A\)，令 \(\mathbb S\) 交换它们，定义
\[
 V=\sqrt{2w}\,\Pi_-+\sqrt{2q}\,\Pi_+
   =c(I-k\mathbb S),\quad
 \Pi_\pm=(I\pm\mathbb S)/2,\quad
 c=(\sqrt{2w}+\sqrt{2q})/2,\quad
 k=\frac{\sqrt w-\sqrt q}{\sqrt w+\sqrt q}.
\]
可取
\[
 E(X)=V(X\otimes I_G)V,\qquad
 C(X):=\operatorname{Tr}_G E(X)=\nu X+(1-\nu)\operatorname{Tr}(X)I/2. \tag{5}
\]
为验证互补性，可用等距 \(|\psi\rangle\mapsto \sqrt2\,V_{A'G}(|\psi\rangle_{A'}|\Psi^-\rangle_{GB})\)，\(\Psi^-\) 为 singlet。其 B 边缘只用 \(V^2=2qI+2(w-q)\Pi_-\)。恒等项给 \(2qI_B\operatorname{Tr}X\)，singlet 项由两次 singlet 收缩给 \((w-q)X\)。两项合为 \(N_p(X)\)，迹保持也证明了等距性。另由 \(\operatorname{Tr}_G[\mathbb S(X\otimes I)]=X\) 得 (5)。所有等式可张量一个参考恒等映射。

下文逐点估计只需 \(1/5\le p\le1/4\)。此时 \(1/2\le k<1\)，令 \(d=1-\nu/\eta\)。由 \(\nu(1/4)=\eta(1/4)=2/3\)，
\(\nu'=(1-2p)/\sqrt{3p(1-p)}+2/3<1.6\)，得 \(0\le d\le5\epsilon\)。

令 \(O\) 表示完全退极化，所以 \(C=(1-d)B+dO\)。在 E 端以 \(\widetilde Y=Y_B\otimes I_G\) 作候选，环境残差为
\[
 r_E=E_1-K_E\widetilde Y .
\]
由于 \({\cal F}_E(\widetilde Y)={\cal F}_C(Y_B)\)，(2) 给出精确恒等式
\[
 \boxed{
 f_B-f_E
 =d\|Y_B-Y_0\|_{K_B+K_O}^2
   -\|r_E\|_{K_E^{-1}}^2 .}
 \tag{6}
\]
确实 \(Y_O=Y_0\)，\(f_O=f_{R,S}\)，故
\({\cal F}_B(Y_B)-{\cal F}_O(Y_B)=f_B-f_{R,S}+\|Y_B-Y_0\|_{K_O}^2\)。

对任意第一子系统为 qubit 的二体态（参考系统维数任意），有 \(\rho\le2 I_2\otimes R\)。这由对第一腿做二块 pinching 再逐块放宽到 R 得到。故
\[
 K_O/4\preceq K_B\preceq4K_O,\qquad
 \|Y_B-Y_0\|_{K_B}^2\le
 \left\|\sum_j\sigma_j\otimes H_j\right\|_{K_B}^2\le4\sum_j\|H_j\|_K^2.
\]
左侧下界使用 \(1-\eta\ge1/4\)。于是 (6) 中的正项至多 \(100\epsilon\,\sum_j\|H_j\|_K^2\)。

## 4　从环境残差提取一个固定的正算子对

写 \(\rho=(I\otimes R+\sum_l\sigma_l\otimes X_l)/2\)，
\(\sigma=(I\otimes S+\sum_l\sigma_l\otimes Z_l)/2\)。有 \(-R\preceq X_l\preceq R\)，\(-S\preceq Z_l\preceq S\)。记 \(e_{ijl}\) 为 Levi-Civita 符号，\(\beta=(1-k)/2\)。在三个参考矩阵的直和上定义两个与 t 无关的算子
\[
 \begin{aligned}
 (\mathcal A H)_i&=RH_i-\mathrm i\beta\sum_{jl}e_{ijl}X_lH_j,\\
 (\mathcal B H)_i&=H_i S+\mathrm i\beta\sum_{jl}e_{ijl}H_j Z_l .
 \end{aligned}\tag{7}
\]
这两个算子都自伴正定。以第一式为例，用 \(L_R^{-1/2}\) 作两边合同变换后，非对角每块范数至多 \(\beta\)，每行每列仅两块，故偏离恒等的算子范数至多 \(2\beta\le1/2\)。第二式以 \(R_S^{-1/2}\) 同理，特别有
\[
 \tfrac12 K^{\oplus3}\preceq\mathcal A+t\mathcal B
 \preceq\tfrac32 K^{\oplus3} . \tag{8}
\]

现在证明
\[
 \|r_E\|_{K_E^{-1}}^2\ge
 \frac1{40}\|(\mathcal A-t\mathcal B)H\|_{(\mathcal A+t\mathcal B)^{-1}}^2 .
 \tag{9}
\]
这一步决定了临界指数。令 \(\mathcal V(Y)=V^{-1}YV^{-1}\)，参考恒等省略。则
\[
 \mathcal V K_E \mathcal V
 =L_{\rho\otimes I_G}R_{V^{-2}}+t L_{V^{-2}} R_{\sigma\otimes I_G}
 \preceq 15\,K^{\mathrm{ext}} .
\]
这里 \(K^{\mathrm{ext}}\) 只作用于参考的行列，物理两比特矩阵空间上取恒等。用到 \(\|V^{-2}\|=1/(2q)\le15/2\)，以及上节的 \(\rho\le2I\otimes R\) 与 \(\sigma\le2I\otimes S\)。因而
\(\|r_E\|_{K_E^{-1}}^2\ge\|\mathcal V r_E\|_{(K^{\mathrm{ext}})^{-1}}^2/15\)。

为复核交叉项符号，写
\[
 \mathcal V r_E=\rho\otimes I_G
 -(\rho\otimes I_G)V\widetilde Y V^{-1}
 -t V^{-1}\widetilde Y V(\sigma\otimes I_G),
\]
\[
 V\widetilde Y V^{-1}
 =\frac{\widetilde Y-k^2\mathbb S\widetilde Y\mathbb S+
 k[\widetilde Y,\mathbb S]}{1-k^2}.
\]
反向共轭只把交换子前的符号反过来。
\(\mathbb S=(I+\sum_j\sigma_j\otimes\sigma_j)/2\)，
\([\sigma_i\otimes I,\mathbb S]=\mathrm i\sum_{ja}e_{ija}\sigma_a\otimes\sigma_j\)。
定义 \(U_{lj}=X_l H_j+t H_j Z_l\)，\(T_i=RH_i-tH_iS\)。
则 \(\mathcal V r_E\) 在 \(\sigma_l\otimes\sigma_j\) 上的系数（\(l,j\in\{1,2,3\}\)）为
\[
 -\frac{D_{lj}}{2(1-k^2)},\qquad
 D_{lj}=-k^2 U_{lj}-k U_{jl}+k\delta_{lj}\sum_i U_{ii}
 +\mathrm i k\sum_i e_{ijl}T_i .
 \tag{10}
\]
其中乘积项用 \(\sum_a e_{ija}e_{mal}=\delta_{il}\delta_{jm}-\delta_{im}\delta_{jl}\)。
因此
\[
 \sum_{jl}e_{ijl}D_{lj}=2\mathrm i k[(\mathcal A-t\mathcal B)H]_i .
\]
每个反对称差只涉及两个矩阵元，三个差使用互不相交的项。由 Pauli 正交性（平方范数为 4）和 Cauchy，
\[
 \begin{aligned}
 \|r_E\|_{K_E^{-1}}^2
 &\ge \frac{\sum_{lj}\|D_{lj}\|_{K^{-1}}^2}{15(1-k^2)^2}\\
 &\ge \frac{2k^2}{15(1-k^2)^2}
 \sum_i\|[(\mathcal A-t\mathcal B)H]_i\|_{K^{-1}}^2.
 \end{aligned}
\]
用 (8) 及 \(k\ge1/2\)，最后系数转成 (9) 后至少 \(4/135>1/40\)。这里舍掉了环境的其余非负残差，等号没有被假定。

## 5　每个方向只有一个中心

令 \(\mathcal T=\mathcal B^{-1/2}\mathcal A\mathcal B^{-1/2}\)，其谱投影为 \(P_\lambda\) 且 \(\lambda>0\)。定义向量值函数
\[
 h_\lambda(u)=\sqrt{\lambda+e^u}\ P_\lambda\mathcal B^{1/2} H(e^u),
 \qquad h=\bigoplus_\lambda h_\lambda .
\]
将 \(\mathcal A\pm t\mathcal B=\mathcal B^{1/2}(\mathcal T\pm t)\mathcal B^{1/2}\) 代入 (6)–(9)，得到
\[
 \boxed{\displaystyle
 f_B-f_E\le\sum_\lambda
 \left[200\epsilon-\frac1{40}
 \tanh^2\left(\frac{u-\ln\lambda}{2}\right)\right]\|h_\lambda(u)\|^2 .}
 \tag{11}
\]
具体地 \(\|h(u)\|^2=\|H\|_{\mathcal A+t\mathcal B}^2\)，负项中相应乘子为 \(((\lambda-t)/(\lambda+t))^2\)。这里固定的是参考态对与信道，谱投影根本不依赖 u。可有任意多的中心，但每个正交方向只能在自己的中心附近获益。

## 6　对数尺度的解析性及维数无关的频率尾

沿用 \(H(e^z)\) 的矩阵定义，即把 Bob 优化解的分式及其 Pauli 系数解析延拓，绝不延拓其共轭。取主支 \(\sqrt{\lambda+e^z}\)。在 \(|\mathrm{Im}\,z|<\pi\) 内解析。我们证明
\[
 \sup_{|v|\le1}\int_{\mathbb R}\|h(u+\mathrm i v)\|^2du\le30. \tag{12}
\]
因为 \(|\lambda+t e^{\mathrm i v}|\le\lambda+t\)，由 (8)、Pauli 正交性及第 3 节的比较，
\[
 \|h(u+\mathrm iv)\|^2\le
 6\|Y_B(t e^{\mathrm iv})-Y_0(t)\|_{K_B(t)}^2 .
\]
注意这里减去的是实轴上的参考优化解，只为控制范数，不改变三个非平凡 Pauli 系数。由 (4) 和三角平方估计，只须证明
\[
 \int_{\mathbb R}\|Y_B(t e^{\mathrm iv})-Y_B(t)\|_{K_B(t)}^2du\le1.
\]
对 (3) 前的谱基逐项算，令 \(y=tq_b/p_a\)，则 \(|1+ye^{\mathrm i v}|\ge(1+y)\cos(v/2)\)。对应每项除去 \(p_a|\langle a|b\rangle|^2\) 后至多
\[
 \frac{|e^{\mathrm i v}-1|^2}{\cos^2(v/2)}
 \int_0^\infty\frac{y}{(1+y)^3}dy
 =2\tan^2(v/2)<1.
\]
故 (12) 左边至多 \(12(2\ln2+1)<30\)。没有使用参考谱的条件数。

作酉归一化 Fourier 变换，变量 \(\omega\)。对每个固定满秩态对，\(u\to-\infty\) 时 \(Y_B=I+O(e^u)\)，非平凡 H 为 \(O(e^u)\)。当 \(u\to+\infty\)，\(Y_B=O(e^{-u})\)，故 h 为 \(O(e^{-u/2})\)。这些衰减对虚部在闭子带上一致，常数只在移线合法性中使用。沿 \(v=\pm1\) 移线，Plancherel 给
\[
 \int_{|\omega|>\Omega}\|\widehat h(\omega)\|^2d\omega
 \le60e^{-2\Omega}. \tag{13}
\]

## 7　窄窗不等式和指数上界

令 \(M=\int\|h\|^2du\)，\(M_{\rm in}=\sum_\lambda\int_{|u-\ln\lambda|<w_*}\|h_\lambda(u)\|^2du\)，
\(w_*=512\sqrt\epsilon\le1,\ \Omega=1/(4w_*)\)。
对低频部分 \(h^{\rm lo}\)，逆 Fourier 变换和 Cauchy 给
\[
 \sup_u\|h_\lambda^{\rm lo}(u)\|^2
 \le(\Omega/\pi)\|h_\lambda^{\rm lo}\|_{L^2}^2.
\]
将每一项在自己的窗口积分再求和，结合 (13) 及 \(\|a+b\|^2\le2\|a\|^2+2\|b\|^2\)，得
\[
 M_{\rm in}\le(4w_*\Omega/\pi)M+120e^{-2\Omega}
 =M/\pi+120e^{-2\Omega} . \tag{14}
\]
这里从未用窗口个数控制总宽度。各分量正交是维数一致性的关键。

窗口外 \(\tanh(w_*/2)\ge w_*/4\)，故 (11) 的方括号至多
\(200\epsilon-w_*^2/640\le-200\epsilon\)。积分给
\[
 D(B_1\Vert B_2)-D(E_1\Vert E_2)
 \le200\epsilon(2M_{\rm in}-M)
 \le48000\epsilon\,e^{-1/(1024\sqrt\epsilon)} .
\]
这就是 (1)。从满秩去掉正则化时只对固定有限维互信息使用熵连续性。得到 (U)。

## 8　一个可直接证伪的噪声点

按前一轮定义，\(H=1-h_2(p)-p\log_2 3\)，\(p_\times=\tfrac34(1-\eta_\times)\)，\(\eta_\times^3+\eta_\times^2=1\)。记 \(a=H(p_\times), b=-H(1/4),r=a/b,L=a+b,x=(a-H(p))/L\)。旧式为
\[
 R_\star(p)=a-Lx+bx\exp[-2r(x^{-1/2}-1)] .
\]
其在 \(x=1\) 的函数值和一阶导为零，二阶导为
\(b e^{-2r(x^{-1/2}-1)}(r/(2x^{3/2})+r^2/x^2)\)。
当 \(p\to1/4^-\)，
\[
 R_\star(p)\sim b(r/4+r^2/2)(\log_2(9)/L)^2\epsilon^2
 =1.169540358\ldots\,\epsilon^2 .
\]
单凭这一渐近式和 (U) 已可否定完整闭式。

还可取精确有理点 \(p_0=2499999999/10^{10}\)，\(\epsilon=10^{-10}\)。由
\(0.020<a<0.021,\ 0.207<b<0.208,\ 0.096<r<0.102,\ 0.999<x(p_0)<1\)，在 \([x(p_0),1]\) 上二阶导严格大于 \(0.207\cdot0.999\cdot(0.048+0.096^2)>0.0118\)。
又 \(1-x(p_0)\ge\epsilon\log_2(9)/L>13.7\epsilon\)，故
\[
 \boxed{
 R_\star(p_0)>10^{-20},\qquad
 Q(N_{p_0})\le 4.8\cdot10^{-6} e^{-97.65625}< 2\cdot10^{-48}.}
\]
这些标量不等式另附有理数验算。证伪不需要假设 \(p_{\rm on}=p_\times\)，也不需要假设 \(Q>0\) 可一直维持到 \(1/4\)。

## 9　另一条可检验后果

若对某态对 (1) 左边严格为正，由 (11)、(14) 得
\[
 M<\frac{240}{1-2/\pi}e^{-1/(1024\sqrt\epsilon)}.
\]
而 \(\|Y_B-Y_0\|_{K_B}^2\le 8\|h\|^2\)。所以任何给出正净收益的辅助或实际单步切割，必须满足
\[
 0\le I(U:E|F)< I(U:B|F)
 <\frac{1920}{1-2/\pi}\,e^{-1/(1024\sqrt\epsilon)}.
\]
这里比较的是每一项本身，不仅是差。这允许用额外的物理可实现性条件排除某些切割，但还没有排除所有真实输入。


---

# 第2篇　对称侧信道辅助容量的匹配下界

2026-12-13，研究推导，尚未外部复核。本篇给出同一平方根指数的可达侧，适用于 \(Q_{\rm ss}\)。**辅助信道没有被消除，故以下下界不适用于无辅助 \(Q\)。**

## 1　来源和命题

[Smith–Smolin–Winter](https://arxiv.org/pdf/quant-ph/0607039) 引理 1、定理 2 给出
\[
 2\ln2\, Q_{\rm ss}=\sup_{\rho_{UFA}}\{ I(U:BF)-I(U:EF)\}.
 \tag{1}
\]
其中 A 为信道输入，B、E 为主信道与互补信道输出，互信息以 nat 计算。本文取经典二元 U 和量子 F。

**来源分界。** [Agentic Information Theory 项目退极化条目](https://www.gokhanmergen.com/agentic-information-theory/problems/quantum-capacity-depolarizing.html) 中 2026-12-12 的未审稿尝试（codex-serial-r1）已提出下文的二比特中点见证、扩大参考空间的二阶扰动和多项式集中思路，得到辅助正性。相关基础见 [Hirche](https://arxiv.org/abs/2610.03706) 和 [Zhu–Wang](https://arxiv.org/abs/2607.24693)。其有限差分逼近没有给出这里需要的统一码率。本文重算上述步骤，直接构造分母受控的有理函数，令系数只指数增长，给出含扰动代价的可达率。没有依赖该未审稿项目的其他命题。

**结论。** 存在绝对常数 \(C,\epsilon_0>0\)，对 \(0<\epsilon=1/4-p<\epsilon_0\)，
\[
 \boxed{\quad Q_{\rm ss}(N_p)\ge e^{-C/\sqrt\epsilon}.\quad} \tag{2}
\]
结合上界稿，\(-\ln Q_{\rm ss}(N_p)=\Theta(\epsilon^{-1/2})\)。这仅确定对数尺度，不声称已知极限常数或前因子。

## 2　一个宽度为平方根量级的中点优势

对正定 W、自伴 D 与 \(0\le s\le1\) 定义
\[
 K_s(W)Y=(1-s)WY+sYW,\qquad f_s(W,D)=\langle D,K_s(W)^{-1}D\rangle.
\]
未归一化熵取 \(-\operatorname{Tr}W\ln W\)，沿 D 的负二阶导等于 \(\int_0^1 f_s\,ds\)。在特征基逐项积分倒数恰得对数的一阶差商，包括重根。中点满足
\[
 f_{1/2}(W,D)=\max_{G=G^\dagger}
 \{2\operatorname{Tr}(DG)-\operatorname{Tr}(WG^2)\}.
\]
由对偶映射的 Schwarz 不等式，这个量对信道收缩。

在参考 qubit 和物理 qubit 上取
\[
 \omega=(I+Z\otimes Z/2)/4,\qquad
 D=|00\rangle\langle11|+|11\rangle\langle00|,
\]
定义 \(F(s)=f_s(B\omega,BD)-f_s(E\omega,ED)\)，参考恒等省略。写 \(x=2s-1\)。则
\[
 F(s)\ge \tfrac{28}{3}\epsilon-\tfrac83\frac{x^2}{1-x^2},\qquad |x|<1. \tag{3}
\]

证明如下。Bob 耦合的两个本征值相等，第一项恰为 \(8\eta^2/(1+\eta/2)\)，在 \(\epsilon=0\) 取值 \(8/3\)，由凸性在右侧至少增加 \((28/3)\epsilon\)。在 \(p=1/4\) 取等距
\[
 |0\rangle\longmapsto |0\rangle u+|1\rangle v,\qquad
 |1\rangle\longmapsto |1\rangle w'+|0\rangle z .
\]
这里 \(u=(\sqrt a,\sqrt b),w'=(\sqrt a,-\sqrt b)\)，\(a=3/4,b=1/12\)。\(v,z\) 相互正交且垂直于这个平面，平方范数均为 \(2b\)。直接取迹可验主信道。Eve 的非对角参考块为 \(uz^\dagger+v(w')^\dagger\)，在参考 0 块中平面上是 \(M=(3uu^\dagger+w'(w')^\dagger)/8\)，v 方向特征值为 \(3b/4\)，参考 1 块交换 \(u,w'\) 和 \(v,z\)。故中点值为
\[
 16b\, u^\dagger(M+3bI/4)^{-1}u=32b=8/3.
\]
在 \(p<1/4\)，将 Bob 再退极化至边界，得到的联合环境丢掉新增部分就回到原来的 Eve。由等距唯一性及中点收缩，原中点不超过 \(8/3\)。在一般 s，把 W 谱基中正反两个方向配对，其相对于中点的倍数为
\[
 [1-x^2((w_i-w_j)/(w_i+w_j))^2]^{-1}\le(1-x^2)^{-1}.
\]
此即 (3)。

## 3　指数代价的精确有理窗口

取奇数 \(m\ge3\)，置 \(d=4m\)。以
\(\{\alpha_j\}_{j=1}^d=\{\pm(1/4+i/(8m)):1\le i\le2m\}\)
为极点倒数。记
\[
 P_m(x)=(1-x^2)^m\left(\frac{\sin(m\arcsin x)}{mx}\right)^2,\quad
 D_m(x)=\prod_{j=1}^d(1-\alpha_j x),\qquad
 g(s)=P_m(2s-1)/D_m(2s-1).
 \tag{4}
\]
在零点取连续值。m 奇数使正弦项除 x 后为次数 \(m-1\) 的多项式，故 \(\deg P_m=4m-2\)。成对取极点给
\(1\ge D_m(x)\ge(1-x^2/4)^{2m}\ge(1-x^2)^m\)。
由于 \(|\sin(m\theta)|\le m|\sin\theta|\)，
\[
 0\le g(s)\le\min(1,(m|x|)^{-2}).
\]
在 \(|x|\le1/(2m)\) 上，\((1-x^2)^m\ge3/4\) 且正弦商大于 \(1/2\)，故 \(g\ge3/16\)。于是存在 \(c_1,c_2>0\) 使
\[
 \int_0^1g^2ds\ge c_1/m,\qquad
 \int_0^1 g^2\,\frac{x^2}{1-x^2}\,ds\le c_2/m^3 .
 \tag{5}
\]
第二式可见于
\((1-x^2)^{2m-1}/D_m^2\le (1-x^2/4)^{-4}\le(4/3)^4\)，再于 \(1/m\) 处分开积分 \(x^2\min(1,(m|x|)^{-4})\)。例如取 \(c_1=9/512,c_2=5\) 足够。取 \(m\) 为不小于 \(20/\sqrt\epsilon\) 的最小奇数，(3)–(5) 给
\[
 J_m=\int_0^1g(s)^2 F(s)\,ds\ge c_3/m^3
 \tag{6}
\]
且可取 \(c_3=1\)，因为 \(\epsilon m^2\ge400\)。

关键是下式的系数有统一控制。取 \(a_j=(1+\alpha_j)/(1-\alpha_j)\in[1/3,3]\)，有
\[
 g(s)=\sum_{j=1}^d c_j\frac{1-s}{(1-s)a_j+s},
 \qquad \sum_j|c_j|\le e^{C_0 m}. \tag{7}
\]
实际上每个基函数等于 \((1-x)(1-\alpha_j)/[2(1-\alpha_j x)]\)。以 \(P_m(x)/(1-x)\) 为分子做部分分式，得到
\[
 c_j=\frac{2}{1-\alpha_j}
 \frac{P_m(1/\alpha_j)/(1-1/\alpha_j)}
 {\prod_{i\ne j}(1-\alpha_i/\alpha_j)} .
\]
这里多项式在 \(|x|\le4\) 上绝对值至多 \(e^{O(m)}\)，由正弦倍角的二项展开即得，极点离 1 至少 1。将 \(\alpha_j\) 递增排列，分母绝对值至少
\[
 (4m)^{-(d-1)}(j-1)!(d-j)!
 \ge \frac{(d-1)!}{(8m)^{d-1}}\ge e^{-O(m)}.
\]
这一步避免了用极小间距作高阶差分时的过大系数。各 \(c_j\) 可以取精确有理数。

## 4　从窗口到一个物理辅助态

另取寄存器 L，正交标号 \(i,j,1,\ldots,d\) 中 i、j 为两个额外标号。令 \(e_{ab}=|a\rangle\langle b|\)，
\[
 \begin{split}
 T&=e_{ii}+e_{jj}+\sum_k a_k e_{kk},\qquad
 G=\sum_k(e_{kj}+e_{jk}),\\
 V_1&=\sum_k c_k(e_{ik}+e_{ki})\otimes D,\quad
 X=G\otimes\omega,\quad
 W_\theta=T\otimes\omega+\theta V_1,\quad Z_0=\operatorname{Tr}T .
 \end{split}
\]
取等概率二元标签 U，条件输入为 \((W_\theta\pm\tau X)/Z_0\)。参考 F 包括 L 和原来的参考 qubit。下文保证这些态正定且迹为一。

对 \(M=B,E\) 设 \(W=M\omega,D_M=MD\)。写 \(K=K_s(T\otimes W)\)，\(L_1=K_s(M V_1)\)，\(Y=K^{-1}(G\otimes W)\)。
Y 的唯一非零块为
\[
 Y_{kj}=\frac I{(1-s)a_k+s},\qquad
 Y_{jk}=\frac I{(1-s)+s a_k}.
\]
\(L_1Y\) 的唯一非零块为 \(ij\) 的 \(g(s)D_M\) 和 \(ji\) 的 \(g(1-s)D_M\)。展开 \((K+\theta L_1)^{-1}\)，常数项不依赖 M，一阶内积为零，二阶项为 \(\theta^2\langle L_1Y,K^{-1}L_1Y\rangle\)。用 \(f_s=f_{1-s}\)（自伴方向）得到
\[
 \int_0^1 [f_s(B W_\theta,B X)-f_s(E W_\theta,E X)]ds
 =2\theta^2 J_m+O(\theta^3 e^{C_4m}). \tag{8}
\]
这里和下式均可取绝对常数。说明如下。对 \(p\in[1/5,1/4]\)，输入的 \(\omega\succeq I/8\)，B 保幺，E 由上界稿 (5) 给 \(E\omega\succeq(2q/8)I\)。因 \(T\succeq I/3\)，有 \(\|K^{-1}\|\le180\)。\(\|L_1\|\le\|M V_1\|_\infty\le2\|V_1\|_\infty\le 2\sum |c_k|\)（若用逐块三角界也可再乘 2）。\(\|G\otimes W\|_{\rm HS}^2\le2d\)。当 \(\theta\|K^{-1}\|\|L_1\|\le1/2\) 时，Neumann 级数自三阶起的绝对和至多
\(2\|G\otimes W\|_{\rm HS}^2\|K^{-1}\|(\theta\|K^{-1}\|\|L_1\|)^3\)。
因此可固定足够大 \(C_5\)，使 \(\theta=e^{-C_5m}\) 对所有充分大 m 既保证输入、两端输出最小本征值至少为未扰动下界的一半，又使 (8) 至少为 \(\theta^2/m^3\)。

最后把 \(\pm\tau X\) 加入。对 \(M=B,E\) 记 \(L_X=K_s(MX)\)。有 \(\|L_X\|\le2\sqrt{d}\)，而 \(K_s(MW_\theta)^{-1}\) 范数不超过 360。故在 \(|v|\le\tau\) 上只要 \(720\tau\sqrt d\le1/2\)，将 \(W_\theta\) 改为 \(W_\theta+v X\) 引起的 (8) 积分变化至多 \(O(\tau d^{3/2})\)，这是逆算子差恒等式与 \(\|M X\|_{\rm HS}^2\le2d\) 的直接结果。
取固定足够大 \(C_6>2C_5\)，令 \(\tau=e^{-C_6m}\)，在整个区间内输入正定、积分至少为 \(\theta^2/(2m^3)\)。因 \(\operatorname{Tr}V_1=\operatorname{Tr}X=0\)，归一化因子不变。对两端熵的中心二阶差积分，得到
\[
 \begin{split}
 I(U:BF)-I(U:EF)
 &=\frac1{2Z_0}\int_{-\tau}^{\tau}
  (\tau-|v|)\int_0^1
  [f_s(B(W_\theta+vX),BX)-f_s(E(W_\theta+vX),EX)]\,ds\,dv\\
 &\ge\frac{\tau^2\theta^2}{4Z_0m^3}\ge e^{-C_7m},
 \end{split}\tag{9}
\]
其中 \(Z_0\le2+3d\)。代入 (1)，\(m=O(1/\sqrt\epsilon)\) 即证 (2)。中间优化的参考维数 \(2(d+2)=O(1/\sqrt\epsilon)\)，指数小的是扰动强度和可达率。

## 5　结论的边界

迹掉 L 后，两种条件输入完全一致。信号必须与参考寄存器一起读取。这里的参考是辅助容量变分式的自由系统，而真实 n 次信道望远镜式的 \(F_i=B_{<i}E_{>i}\) 必须来自同一 n 体输入和所有物理信道。用这个试探态优化单个切割不能保证其余切割的净收益非负。特别地，不能把 (9) 除以一个假定多项式块长就视为无辅助码率。

辅助正性在足够靠近 \(1/4\) 的左邻域成立后，更小 p 可由 Bob 的后处理单调性继承。\(p=1/4\) 及其右侧，反可降解信道张量对称侧信道仍反可降解，故 \(Q_{\rm ss}=0\)。


---

# 第3篇　无辅助编码的有限块后果与剩余困难

本篇沿用上界稿定义。记 \(N=N_{1/4-\epsilon}\)。一切互信息用 nat，单次优化的相干信息和码率用 bit，按需写换算因子。结论适用于一般量子输入。

## 1　对任意态对的相对型估计

用上界稿 (2) 到 (14)，允许任意同一参考系统上的输入态对 \(\rho,\sigma\)。记 \(D_B,D_E\) 为该态对经主、互补信道并保留参考所得的相对熵。此时 (12) 可改进为
\[
 \int_{\mathbb R}\|h(u+\mathrm iv)\|^2du\le12D_B,\qquad |v|\le1. \tag{15}
\]
为此，从 \(Y_B(z)\) 减去标量 \(I/(1+z)\) 取 \(z=t e^{\mathrm i v}\)。它不改变 H。对谱基各项，
\[
 \frac{p_a}{p_a+z q_b}-\frac1{1+z}
 =\frac{z(p_a-q_b)}{(p_a+zq_b)(1+z)}.
\]
模平方至多为 \(z=t\) 时的 \(\sec^4(v/2)<2\) 倍。在实轴，\(\int\|Y_B(t)-I/(1+t)\|_{K_B(t)}^2du=D_B\)，因为把优化限制到纯标量给出 \(1/(1+t)\)。再用上界稿 (12) 前的因子 6 即得 (15)。

令 \(M=\int\|h\|^2du,\ \zeta=e^{-1/(1024\sqrt\epsilon)}\)。高频尾 (13) 的 60 换成 \(24D_B\)，(14) 的 120 换成 \(48D_B\)。用 \(1-2/\pi>0.36\)，得
\[
 D_B-D_E\le -72\epsilon M+19200\epsilon \zeta D_B.
\]
又 \(\|Y_B-Y_0\|_{K_B}^2\le8\|h\|^2\)。故有
\[
 \boxed{D_B-D_E\le \kappa D_B-9\epsilon (D_B-D_{\rm ref}),
 \quad \kappa=19200\epsilon\zeta.}
 \tag{16}
\]
这里 \(D_{\rm ref}=D(R\Vert S)\)。先取满秩即可，无需在奇异极限中直接使用积分。下文所有多块不等式先对满秩输入对证明。对支撑包含的态对，混入相同的均匀态后，输出相对熵由联合凸性和下半连续性收敛到原值。若 \(D_E=\infty\) 则本文的最终次序自动成立。若 \(D_E<\infty\)，由 E 的可逆合同表示可知输入支撑包含。

## 2　张量幂上的严格次序

令 \(D_n^B,D_n^E\) 为两个 n 体输入 \(\rho_n,\sigma_n\) 分别经过 \(B^{\otimes n}, E^{\otimes n}\) 后的相对熵。这里没有额外的量子参考。对任意顺序逐位从 E 替换为 B，\(D_i\) 表示第 i 步后的混合输出相对熵，\(D_{i,\rm ref}\) 表示去掉这一步物理位后的相对熵。由 (16)，
\[
 D_{i-1}\ge(1-\kappa)D_i+9\epsilon(D_i-D_{i,\rm ref}).
\]
在 \(0<\epsilon\le512^{-2}\) 时 \(0<\kappa<1\)。迭代，只保留最后一次替换给出的非负损失，然后对最后一个位置取均匀平均，
\[
 D_n^E\ge (1-\kappa)^n D_n^B+
 \frac{9\epsilon(1-\kappa)^{n-1}}{n}
 \sum_{j=1}^n(D_n^B-D_{-j}^B). \tag{17}
\]
\(D_{-j}^B\) 表示全 B 输出去掉 j 后的相对熵。

对任意输入，\(n\) 位 B 输出处在 \((4q)^n I/2^n\) 和 \((4w)^n I/2^n\) 之间，因为最小、最大 Pauli 错误概率与完全随机的 Pauli 平均给出这两个界。对两种输出，记上界稿 (2) 中的二次权为 \(K_t\)。于是
\[
 (4q)^n K_*\preceq K_t\preceq(4w)^n K_*,
 \quad K_*=(1+t)2^{-n}I_{\rm HS}.
\]
用 \(Y_t\) 记全 B 输出对的最优矩阵，\(\mathscr L_j\) 为在位置 j 上只含恒等的矩阵子空间。则 (2)–(3) 直接给
\[
 D_n^B-D_{-j}^B=\int\operatorname{dist}_{K_t}(Y_t,\mathscr L_j)^2du,
 \qquad
 D_n^B=\int\operatorname{dist}_{K_t}(Y_t,\mathbb C I)^2du .
\]
在 \(K_*\) 下逐项看 Pauli 展开，左侧距离求和时每个非平凡字最少出现一次。两次更换权即得
\[
 \sum_j(D_n^B-D_{-j}^B)\ge(q/w)^nD_n^B\ge12^{-n}D_n^B .\tag{18}
\]
注意最后一步只需 \(p\ge1/5\)。将 (18) 代入 (17)，得到一个完全显式、可以逐 n 验算的相对熵次序判据。

例如取
\[
 \boxed{\quad n\ge1,\quad 0<\epsilon\le (16384 n)^{-2}.
 \quad} \tag{19}
\]
则 \(\zeta\le e^{-16 n}\)，\(n\kappa<1/2\)。由 \((1-\kappa)^n\ge1-n\kappa\)，
\[
 D_n^E\ge
 \left(1-n\kappa+\frac{9\epsilon}{2n}12^{-n}\right)D_n^B
 \ \ge D_n^B .
\]
最后只需 \(19200 n^2(12/e^{16})^n<9/2\)，n=1 已严格成立且左侧递减。因此该条件下互补端比 Bob 更少噪（less noisy，通常意义，无外加量子参考）。当两输入不同且 \(D_n^E<\infty\) 时，由 B 可逆及严格系数，比较严格。

对任意输入系综逐个与均值比较，得到环境 Holevo 信息至少等于 Bob 的。用纯态系综分解任意混合输入，因每个纯输入两端熵相同，得到
\[
 \boxed{\quad \max_{\rho_n}I_c(\rho_n,N^{\otimes n})=0,\qquad
 P^{(1)}(N^{\otimes n})=0\qquad\text{在 (19) 下}.\quad} \tag{20}
\]
其中 \(P^{(1)}\) 指一次私密信息优化。任意真正混合输入的相干信息严格为负。若取单一纯输入则恰为零。结论使用了全部物理位都经由同一信道这一条件。它与辅助模型在相同参数下严格正并不冲突。

## 3　固定保真度需要指数级块长

设一个真实 n 次编码能传输一个逻辑 qubit，纠缠保真度 \(F_e\ge0.9\)。从半个 Bell 对出发，可在编码块后对两端做共同随机旋转 twirl，得到非平凡 Pauli 率至多 0.1 的 Bell 对。正向经典通信足以同步随机性。再用单向 hashing，正向通信不提高量子容量，故 \(nQ(N)\ge H(.1)>0.3725\) bit。也可对逻辑信道随机旋转，按固定输入相干信息对信道的凸性直接得同一正则化下界。结合 (U)，
\[
 \boxed{\quad n\ge
 \frac{0.3725}{48000\,\epsilon}\exp[1/(1024\sqrt\epsilon)] .\quad}
\]
该界只在非常接近端点时有数值优势，但渐近上超过每个 \(\epsilon^{-k}\)。上一轮基于 Pauli 错误统计区分的 \(\Omega(\epsilon^{-2})\) 是必要条件，不能据其推测有等量级可达编码。这里明确排除了那种饱和。

(20) 针对任意微小的严格正相干信息，只得 \(n=\Omega(1/\sqrt\epsilon)\)。固定保真度要求更强，因此可得指数块长下界。这两条不能混用。

## 4　为什么还不能断定有正长度零容量区间

保持 n 固定再令 \(\epsilon\to0\)，(20) 适用。保持 \(\epsilon>0\) 再令 \(n\to\infty\)，(18) 的 \(12^{-n}\) 使 (17) 不再够用。这个损失有物理原因。将一个经典标签重复 n 次，两端或只少一个位置的 Bob 都能以指数精度知道该标签。故在相对熵或互信息的比较中，不能普遍指望仅通过最后一步的 \(\sum_j I(U:B_j|B_{-j})\) 就恢复常数比例的 \(I(U:B^n)\)。例如等概输入 \(|0^n\rangle,|1^n\rangle\) 经 B 后为经典独立翻转条件分布，多数判决与 Fano 给出 \(I(U:B^n)\to\ln2\)，而上述和至多 \(nH(U|B^{n-1})\) 指数小。

有两条独立的继续路线。若能证明对真实全块的每条替换路径，可以把 (16) 的 \(\kappa D_B\) 换成只对非冗余信息收费的总量，并由所有切割中的损失吸收，则有希望获得严格提前的零区间。若能把辅助稿的有理窗口变成无外加参考的实体输入，并精算其余切割的总代价，则可能证明 \(p_0=1/4\)。本轮并未完成其中任一条。


---

# 第4篇　左端的局部等号定理与临界律

2026-12-13，研究推导，尚未外部同行复核。本文讨论一个与块长无关的全混态邻域。比较的是相干信息最大化中使用的候选输入，未对所有无限制输入证明等号。

## 1　结论

取总错误概率 p，\(q=p/3,w=1-p,\eta=1-4q,\nu=2\sqrt{wq}+2q\)。令 \(p_\times\) 是 \(\nu=\eta^2\) 在 \((0,1/4)\) 的唯一根，等价于 \(\eta^3+\eta^2=1\)。写 \(g=\ln(\nu/\eta^2)\)，\(H=1-h_2(p)-p\log_2 3\)。对 \(\tau_0>0\)，定义受限增益
\[
 G_{\tau_0}(p)=
 \sup_{\substack{n\ge1,\ \rho\ {\rm state}\\ 2^n\|\rho\|_\infty\le 1+\tau_0}}
 \left\{\frac{I_c(\rho,N_p^{\otimes n})}{n}-H(p)\right\}.
\]
这里 \(I_c\) 用 bit。存在与 n 无关的常数 \(\tau_*>0\)，使任取固定 \(0<\tau_0\le\tau_*\)，都有
\[
 \boxed{\begin{aligned}
 G_{\tau_0}(p)&=0 &&(0\le p\le p_\times),\\
 G_{\tau_0}(p)&>0 &&(p_\times<p\le1/4),\\
 \ln G_{\tau_0}(p)
 &=\frac{\ln\nu_\times}{2g}
 \left[\ln(1/g)+\ln\ln(1/g)+O(1)\right] &&(g\downarrow0).
 \end{aligned}} \tag{L}
\]
第一行中达到等号的有限块输入只有全混态。全混态邻域只要求上侧算子界，允许有零本征值，允许任意非交换 Pauli 展开，未要求稳定子、固定谱、乘积结构或低重量项消失。本证明只给 \(\tau_*\) 的存在性，不保证它有大的数值。因为该限制不在取张量幂时自动保持，\(G_{\tau_0}+H\) 是受限相干信息包络，不把它称为一个新的操作容量。

更一般地，定理给出一个在 Bob 输出上表述的排除判据。第二、三节的关键是把固定低重量部分的二阶系数恢复为一半，同时对任意高重量扰动保持一致。直接用二次型粗界会损失因子 2，不能保证重量 1 的符号。

## 2　两个二次型

下文熵和散度用 nat。设 \(d=2^n,\ \pi=I/d,\ \tau=\operatorname{Tr}/d\)。记
\[
 \rho=(I+A)/d,\quad A=\sum_{P\ne I} c_P P,\quad
 B=N_p^{\otimes n}\rho=(I+Y)/d,\quad
 Y=\sum_{P\ne I} \eta^{|P|}c_P P,
 \quad \chi=\tau Y^2 .
\]
环境为 \(W+U=(N_p^c)^{\otimes n}\rho\)，\(W=\operatorname{diag}(w,q,q,q)^{\otimes n}\)。环境对角恒为 W，故以 \(D_E=D(W+U\Vert W)\)，\(D_B=D(B\Vert \pi)\) 记，
\[
 (I_c-nH)\ln2=D_E-D_B . \tag{21}
\]
所有后续估计先只在 \(p_\times\) 附近的固定紧邻域做，故单位置的非零概率和 \(\eta\) 一致离零。

固定整数 m，以 L 表示重量 \(1,\ldots,m\) 的部分，以 T 表示其余项，应用到 \(A,Y,U\) 和平方量 \(\chi\) 上。定义
\[
 K_s(Z)=(1-s)L_Z+sR_Z,\qquad
 J(V)=\int_0^1\langle V,K_s(W)^{-1}V\rangle\,ds,\qquad
 J_L=J(U_L),\quad J_T=J(U_T).
\]
这里 \(L_Z,R_Z\) 为左右乘，内积是通常 Hilbert–Schmidt 内积。矩阵元按 Pauli 标签差分离，因此即使在每个固定 s，低重量与高重量也正交。令 \(\ell=\ln(w/q)\)，令 \(S_j\) 为独立对称步的 j 步和，每步在 \(\pm1\) 各有概率 \(\sqrt{wq}/\nu\)，在 0 有概率 \(2q/\nu\)。则
\[
 J(U)=J_L+J_T=\sum_{P\ne I}\nu^{|P|}c_P^2 b_{|P|},\qquad
 b_j=\mathbb E\frac{S_j\ell/2}{\sinh(S_j\ell/2)}. \tag{22}
\]
零点取连续值。事实上 \(U_{ef}=\sqrt{W_eW_f}\tau(P_fP_e A)\)，不同字在矩阵元上支撑不交。积分产生 \(W_eW_f(\ln W_e-\ln W_f)/(W_e-W_f)\)。按 \(\sqrt{W_eW_f}\) 重加权即得 (22)。

在本紧邻域存在 \(0<c<C\) 和 \(0<\gamma<1\)，使
\[
 c/\sqrt j\le b_j\le C/\sqrt j,\qquad \sup_{j\ge1}b_j\le1-\gamma . \tag{23}
\]
上界可用 Fourier 反演。单步特征函数 \(1-\alpha+\alpha\cos t\)，\(\alpha=2\sqrt{wq}/\nu\) 一致离开 0 和 1，在 \([-\pi,\pi]\) 的模至多 \(e^{-c' t^2}\)。故最大原子 \(O(j^{-1/2})\)，且核函数在整数格上一致可和。下界保留 \(S_j=0\)，条件于非零步数为偶数的概率有一致正下界，中心二项概率至少为 \(c''/\sqrt j\)。每个固定 j 有正概率离开 0，紧性与一致衰减给最后一条。

## 3　局部比较引理

假设 \(d\|B\|_\infty\le K\)（这里 K 为固定的实数上限，\(K\ge1\)）。对于 \(0<\chi\le1\)，存在不依赖块长和输入的常数，使
\[
 \begin{split}
 D_B&\ge\tfrac12\chi_L+\tfrac1{2K}\chi_T-C_{m,K}\chi^{5/4},\\
 D_E&\le\tfrac12 J_L+J_T+C_m\chi^{1/4}(\chi+J_T).
 \end{split} \tag{24}
\]
这里不假设 W 的最小特征值有与 n 无关的下界。

**Bob 端。** 用
\[
 D_B=\int_0^1(1-u)\int_0^1
 \langle Y,K_s(I+uY)^{-1}Y\rangle_\tau ds\,du,
\]
内积用归一化迹。公式来自负熵的二阶导，末端奇异时取极限。对任意正定算子 M 和任意测试 Z，
\[
 \langle V,M^{-1}V\rangle=
 2\Re\langle V,Z\rangle-\langle Z,MZ\rangle+
 \|V-MZ\|_{M^{-1}}^2 . \tag{25}
\]
令 \(M=K_s(I+uY)\)，\(Z=Y_L\)。由 qubit 超收缩（[King 2012](https://arxiv.org/abs/1210.8412) 的 \(2\to4\) 收缩），任意 Pauli 次数至多 m 的算子 \(L=L^\dagger\) 有
\(\|L\|_{4,\tau}\le3^{m/2}\|L\|_{2,\tau}\)。确实可先把每个 Pauli 系数乘 \(3^{|P|/2}\) 再应用收缩。
因此 \(\|Y_L\|_{4,\tau}\le C_m\sqrt\chi\)，\(\|Y\|_{4,\tau}\le C_K\chi^{1/4}\)，
\(\|K_s(Y)Y_L\|_{2,\tau}\le C_{m,K}\chi^{3/4}\)。
于是 (25) 的前两项为 \(\chi_L+O_{m,K}(\chi^{5/4})\)。因 \(M\preceq K I\)，余项至少为
\(K^{-1}(\chi_T-O_{m,K}(\chi^{5/4}))\)。积分得第一式。

**环境端的低重量测试。** 对 \(K_0'=K_s(W)\) 定义 \(Z_*= (K_0')^{-1}U_L\)。以下构造 \(\widetilde Z\)，对所有 s 一致满足
\[
 \|Z_*-\widetilde Z\|_{K_0'}\le C_m\chi^{3/4},\qquad
 \|K_s(U)\widetilde Z\|_{(K_0')^{-1}}\le
 C_m\chi^{1/4}\|U\|_{(K_0')^{-1}} . \tag{26}
\]
原因在于低重量矩阵只移动有限个环境谱层。写 \(U_L=W^{1/2} M_L W^{1/2}\)，其中
\((M_L)_{ef}=\tau(P_e A_L P_f)\)（迹循环）。这是把左乘 \(A_L\) 写在正交归一的 Hermitian Pauli 基中。特别有
\[
 \operatorname{Tr}W M_L^4=\tau A_L^4\le C_m\chi^2,
\]
因为每个对角元都等于 \(\tau A_L^4\)，并且 \(\tau A_L^2\le\eta^{-2m}\chi\)。

将 \(M_L\) 按行、列 Pauli 重量之差 \(j\in[-m,m]\) 分为 \(M_j\)。设 \(\Pi_k\) 投影到重量 k，\(\mathcal P\) 表示按重量压缩。则
\(M_j=\sum_k\Pi_{k+j}M_L\Pi_k\)，
\(M_j^\dagger M_j\preceq\mathcal P(M_L^2)\)，另一方向同理。在每一重量子空间上 W 是标量，平方的迹单调性和压缩 Schwarz 给
\[
 \operatorname{Tr}W (M_j^\dagger M_j)^2,\ 
 \operatorname{Tr}W (M_j M_j^\dagger)^2
 \le\operatorname{Tr} W M_L^4\le C_m\chi^2 .
\]
\(Z_*\) 就是 \(\sum_j d_j(s)M_j\)，其中 \(d_j(s)=\sqrt v/((1-s)v+s)\)，\(v=(q/w)^j\)，故系数绝对值一致有界。把每个 \(M_j\) 在每对谱块间的奇异值截在 \(\chi^{1/4}\)，得 \(\widetilde M_j\)，定义 \(\widetilde Z=\sum_j d_j(s)\widetilde M_j\)。由
\((z-\chi^{1/4})_+^2\le z^4/\sqrt\chi\) 和以上两个四阶界得到 (26) 第一式。

对任何矩阵 U，右乘 \(\widetilde M_j\) 只把列重量改变 j 的绝对值所给的层数。范数 \(\|\cdot\|_{(K_0')^{-1}}^2\) 在 \((e,f)\) 元上的权为
\(((1-s)W_e+sW_f)^{-1}\)，改变这列时权值比至多 \((w/q)^m\)。固定行并逐个列块应用奇异值上界，得到
\(\|U\widetilde M_j\|_{(K_0')^{-1}}\le (w/q)^{m/2}\chi^{1/4}\|U\|_{(K_0')^{-1}}\)。
左乘同理，求和证得第二式。这一步避免了对巨大条件数的直接估计。

**完成环境估计。** 写 \(j_s=\|U\|_{(K_0')^{-1}}^2,\ j_{s,L},j_{s,T}\) 类似，\(j_{s,L}\le C_m\chi\)，后者由固定谱层比及二阶矩得出。令 \(M=K_s(W+uU)\succeq(1-u)K_0'\)，在 (25) 取 \(V=U,Z=\widetilde Z\)。因 \(U_T\) 与 \(Z_*\) 正交，且 \(\|Z_*\|_{K_0'}^2=j_{s,L}\)，(26) 与加权 Cauchy 给
\[
 \begin{aligned}
 2\Re\langle U,\widetilde Z\rangle-\langle\widetilde Z,M\widetilde Z\rangle
 &\le j_{s,L}+C_m\chi^{1/4}(\chi+j_s),\\
 \|U-M\widetilde Z-U_T\|_{(K_0')^{-1}}
 &\le C_m(\chi^{3/4}+\chi^{1/4}\sqrt{j_s}).
 \end{aligned}
\]
具体地，第一行测试替换的交叉误差至多 \(C_m\chi^{3/4}\sqrt{j_s}\)，由 \(2\sqrt{\chi j_s}\le\chi+j_s\) 即可。第二行来自 \(K_0' Z_*=U_L\)。因此
\[
 (1-u)\|U-M\widetilde Z\|_{M^{-1}}^2
 \le j_{s,T}+C_m\chi^{1/4}(\chi+j_s).
\]
对 (25) 整体乘 \(1-u\) 在 \(s,u\in[0,1]\) 积分即得 (24)。只有低重量前两项保留了 \(\int_0^1(1-u)du=1/2\)，任意高重量尾无需能在算子范数下线性化。

## 4　从局部比较到真实增益上界

任意固定 K，先由 (23) 选充分大的固定 m，使 \(2C/\sqrt{m+1}\le1/(8K)\)。根处 \(\nu=\eta^2\)，在根的足够小右邻域 \(e^{gm}(1-\gamma)\le1-\gamma/2\)。于是 \(J_L\le(1-\gamma/2)\chi_L\)。对 \(g>0\) 充分小定义
\[
 L_g=\ln(1/g),\qquad
 J_-=\left\lfloor\frac{L_g+\ln L_g-C_-}{2g}\right\rfloor .
\]
取足够大的固定 \(C_->0\)。在 \(m+1\le j\le J_-\)，\(C e^{gj}/\sqrt j\le1/(8K)\)。其对数是凸函数，只需检查两端，右端极限 \(C\sqrt2 e^{-C_-/2}\) 可任意小。在 \(g=0\) 取 \(J_-=\infty\)。

将 \(J_T\) 在 \(J_-\) 处分开。由 (24)，存在 \(\delta_K>0,c_K>0,C_K'>0\)，只要
\[
 d\|B\|_\infty\le K,\qquad \chi\le\delta_K,
\]
就有
\[
 \boxed{\displaystyle
 D_E-D_B\le -c_K\chi+
 C_K'\sum_{|P|>J_-}\nu^{|P|} c_P^2 .}
 \tag{27}
\]
这里先固定 m 和 K，再缩小 \(\delta_K\) 使 \(\chi^{1/4}\) 各项能被主项余量吸收。在 \(p=p_\times\) 尾和为零，故这给出任意峰值常数 K、足够小二阶偏差下的符号结论。

取 \(K=2,\tau_*=\min(1,\delta_2)\)。如果 \(d\|\rho\|_\infty\le1+\tau_*\)，则由保幺性和迹归一化，
\[
 d\|B\|_\infty\le1+\tau_*,\quad
 \chi\le\tau A^2=d\operatorname{Tr}\rho^2-1\le\tau_* .
\]
由 (27) 在根处严格排除非全混输入，较小 p 利用对每个固定输入 \(D_E-D_B\) 随 p 非减。证明单调性只须把增噪写成 Bob 再过一层退极化，环境丢掉新增部分可恢复原环境，基准全混输入对应的状态也服从同一数据处理。对于 \(g>0\)，得到 \(G_{\tau_0}(p)\le C'\nu^{J_-}\)。

## 5　匹配下界与解释

取固定 \(0<z\le\min(\tau_0,1/2)\)，对恰好 j 位的全重量 Pauli 字 P 取
\(\rho=(I+zP)/2^j\)。则 \(-z W\preceq U\preceq z W\)，因为互补映射正。于是二阶积分下界给
\(D_E\ge z^2\nu^j b_j/[2(1+z)]\)，另一端由二阶散度给 \(D_B\le z^2\eta^{2j}\)。由 (23) 取足够大的固定 \(C_+\)，
\[
 J_+=\left\lceil\frac{L_g+\ln L_g+C_+}{2g}\right\rceil
\]
能使 \(c e^{g J_+}/\sqrt{J_+}>4(1+z)\)。因此
\[
 G_{\tau_0}(p)\ge c_z\,\nu^{J_+}/J_+^{3/2}.
\]
更大 p 由单调性继承正性。两端取对数，\(\ln\nu=\ln\nu_\times+O(g)\)，得到 (L)。

**对全体输入的意义。** 上轮多层稳定子构造在根右侧提供 \(\exp[-O(1/\sqrt g)]\) 量级的下界。若使用上轮结果，则任何固定在 (L) 输入邻域内的候选，即使长度任意，也无法在临界处达到真实最优增益。更一般地，若 \(d\|B\|_\infty\le K,\chi\le\delta_K\) 而每次使用增益至少 \(e^{-C/\sqrt g}\)，(27) 强迫
\[
 \ln(d\operatorname{Tr}\rho^2)\ge
 |\ln\nu|J_- -C/\sqrt g-O_K(1).
\]
对归一化投影码，左端就是按 nat 计的输入冗余度 \(\ln(d/\operatorname{rank}\rho)\)。因此两端同为平方根指数的可能图像对输入提出明确要求。左端真正最优的编码要么离开 Bob 的小二阶偏差或有界峰值区，要么使用随噪声剧烈增长的输入冗余。本推导不能排除在 \(p_\times\) 已有别的非局部最优解。


---

# 第5篇　相关工作、物理解释与复核重点

检索与整理日期 2026-12-13。以下统一采用三种非恒等 Pauli 错误的总概率 p。不同预印本的计算精度和证书状态有差异。此处不主张原创性已经过完整优先权调查。

## 1　哪些来自已有文献

| 资料 | 在本题中的作用与边界 |
|---|---|
| [Smith、Smolin、Winter，The quantum capacity with symmetric side channels](https://arxiv.org/abs/quant-ph/0607039) | 引理 1、定理 2 给出单次带任意参考系统的互信息差变分式。这个辅助上界对多个信道相加。这里的上界部分也用望远镜直接覆盖真实输入。 |
| [Smith、Yard，Quantum Communication With Zero-Capacity Channels](https://arxiv.org/abs/0807.4935) | 用半擦除信道将私密信息转为相干信息。辅助下界直接调用前一行的变分式，无需把这些辅助传输资源算成免费物理信道。 |
| [Brown、Fawzi、Fawzi，Device-independent lower bounds on the conditional von Neumann entropy](https://arxiv.org/abs/2106.13692) | 相对熵的变分表示和 Kosaki 公式的联系。上界稿第 2 节用谱基直接证明所需积分，保留整个连续参数。 |
| [Zhu、Wang，Quantum incapacity from observable shadows](https://arxiv.org/abs/2607.24693) | 通过任意参考下的观测统计量比较，给出反可降解与 PPT 以外的零容量机制。一般 qutrit 例子不自动适用 qubit 退极化信道。 |
| [Hirche，Quantum estimation, channel orders, and private capacity](https://arxiv.org/abs/2610.03706) | 完全测量型 \(\chi^2\) 比较与相对熵次序的联系。引发了筛选不同度量参数的思路。 |
| [Agentic Information Theory，2026-12-12 的 codex-serial-r1 未审稿尝试](https://www.gokhanmergen.com/agentic-information-theory/problems/quantum-capacity-depolarizing.html) | 已给出辅助正性到 \(1/4\) 的论证、\((I+ZZ/2)/4\) 的中点测试和参考寄存器的二阶构造。已注明有限差分系数未控。本文沿用并重算这些步骤，新增精确的受控有理分式及尺度估计。该网页是研究日志，可能继续更新。 |
| [Kondra 等，Sharp Quantum Capacity Thresholds](https://arxiv.org/abs/2608.01308) | 第 (49) 式的 Pauli 上界给 \(Q\le[1-4p]_+\)。超过固定传输速率时的保真度强逆指数，与本文研究容量本身随 p 的消失速度是两个不同极限。 |
| [King，Hypercontractivity for semigroups of unital qubit channels](https://arxiv.org/abs/1210.8412) | 左端局部证明只需要 qubit 退极化在归一化 Schatten 范数下的 \(2\to4\) 超收缩。 |
| [Pelissetto、Vicari，Renormalization-group flow and asymptotic behaviors at the BKT transitions](https://arxiv.org/abs/1212.2322) | 标准 BKT 的关联长度本质奇点、重整化流和修正项。本文的平方根指数来自解析集中，尚无二维涡旋、普适刚度跳跃或对应的微观 RG 定理。 |

## 2　可达性与 Gaussian 极限

- [Krohn-Grimberghe，arXiv:2608.15870](https://arxiv.org/abs/2608.15870) 给出 \(n=45\) 的有限算术证书，单种错误率 \(0.064956\)，换到本题为 \(0.194868\)。这是明确的无辅助正容量点。
- [Ahmed 等，arXiv:2609.39747v3](https://arxiv.org/abs/2609.39747v3) 的定理 6 用固定激发截断的对称子空间转到玻色热衰减信道，报告阈值下界约 \(0.2029\)。定理中的固定截断与有限点数值的精度应分别核验。
- [Henry，Zenodo 24990550，2026-12-09](https://zenodo.org/records/24990550) 报告通过 mod-3 Fock 编码将正容量下界推进到 \(0.2072\)，并有 \(n=90,\ p=0.19675\) 的显式数值见证。前一个点报告的量级约 \(10^{-96}\) 是 Gaussian 端的正相干信息。它不直接给出每次 qubit 使用的正速率大小。本轮未独立复跑其高精度源码。
- [Lin，arXiv:2612.04887](https://arxiv.org/abs/2612.04887) 对加性 Gaussian 噪声用三分量压缩猫态取得 \(\sigma=0.6304\) 的证书，提示应区分单模 Gaussian 试探态与一般非 Gaussian 编码。该参数不是本题的 p。

特别要注意固定低激发极限本身的限制。采用真空协方差为 I 的约定，Ahmed 等的极限信道是
\[
 \mathcal G_\eta
 =\mathcal A_{(1+\eta)/(2\eta)}\circ\mathcal L_{2\eta^2/(1+\eta)}
 =\mathcal L_T\circ\mathcal A_{\eta/T},\qquad
 T=\eta-\frac{1-\eta}{2\eta}.
\]
第二个等式由 \(\mathcal L_t(V)=tV+(1-t)I\) 与
\(\mathcal A_g(V)=gV+(g-1)I\) 复合后比较线性部分与噪声协方差即得。若
\(p\ge \tfrac34(1-1/\sqrt2)=0.2196699\ldots\) 且 \(p\le1/4\)，则 \(0<T\le1/2\)。此时纯损耗的环境端持有透过率 \(1-T\) 的输出，再施加损耗就能模拟透过率 T 的输出。因此此 Gaussian 极限反可降解。这个限制亦见前述 Agentic 项目。它允许有限块修正、随块长改变的截断或其他非对称输入绕过，不能用它断定真实信道零容量。

## 3　物理图像中的两个不同尺度

右端有两个效应。相对于完全对称的克隆点，主输出相对环境中那份近似副本的优势至多是 \(O(\epsilon)\)。环境还可以使用其余量子自由度，因而单看两份副本会漏掉一笔非负的收益。保留这笔收益的反对称分量，就得到 (11) 中的双曲正切平方。每个方向只在一个宽度 \(O(\sqrt\epsilon)\) 的对数谱窗口内可能让 Bob 获胜。要把大部分质量放在这么窄的区间，Fourier 变量必须达到 \(O(1/\sqrt\epsilon)\) 的量级或更高。复解析性把可用的高频质量约束在指数尾里。辅助下界反过来设计一个有理函数实现这种集中。

这给出 BKT 型尺度类比，支撑这个类比的数学对象是**谱分辨率**。可以将 \(\log(1/Q_{\rm ss})\) 与 \(\log\xi\) 的增长阶作比较，但没有从中推出同一普适类。对原容量，若它在 \(1/4\) 前已归零，所有超多项式上界仍然成立。若它一路为正，也可能比辅助率小得多。即使知道函数值比任意幂小，也不能在未证明正则性时直接宣称每阶通常导数都存在。

左端有不同的证据。单移位、局部谱受限的多体输入都受到 \(j^{-1/2}\) 的似然配对损失。对它们，第一批能抵偿这项损失的重量在 \([\ln(1/g)+\ln\ln(1/g)+O(1)]/(2g)\)。上轮的多层随机子空间通过集体选择重叠事件改变这个成本。左端的一般匹配上界仍缺失。右端的频率是对数似然参数的对偶量，左端的 j 是 Pauli 字的重量。把二者视为同一个变量没有依据。

## 4　优先复核和下一步

1. 独立核对上界稿 (10) 中 \(\mathrm i\) 和两个左右乘次序，然后核对 (12) 的参考商空间范数与 Fourier 移线。把 \(\lambda\) 的窗口直接合并会导致参考维数失控。
2. 下界稿应检查正定扰动的两个不同小参数。若把滤波器系数大小忽略，所得仅是正性陈述。将主结论改到无辅助容量的关键工作是为同一真实输入构造全部位置的切割，总和须严格为正。
3. 若尝试提前零容量，优先研究 (16) 中按切割求和的额外代价。只量化最后一位的冗余度会碰到重复经典标签的反例。另一方向是在 (10) 舍弃的对称和标量残差中寻找对物理切割更强的约束。
4. 左端可从 (27) 入手，尝试将高 Bob 谱峰用软截断和多层条件化分离。只把全混态附近的等号结论套在整个码空间上，会漏掉高冗余码。完整强猜想仍须在 \(p_\times\) 对任意输入证明 \(D_E\le D_B\)，或找出反例。
