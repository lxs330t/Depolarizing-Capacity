# 反可降解端点的平方根指数上界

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

