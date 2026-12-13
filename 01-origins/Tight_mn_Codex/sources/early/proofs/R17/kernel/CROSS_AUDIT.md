# B 独立核查记录

## A 分支条件得分与两记忆余项

已独立从熵展开核查 optimality/PROOFS.md A6b/A6c、A7–A8c、A10、A11–A17。

- 纯 CWA 输入满足 t_K(A|C)-S(A|C)=2[I(C:E)-I(W:E)]，绝对值<=2ell。
- 任意外部条件 C,Y 的 d(Y|C)=-u+2(e+v)，u=I(Y:A|C)，e=I(Y:E|C)，v=I(Y:E|W)。e,v 都在[0,min(u,ell)]，故 d<=min(3u,4ell-u)<=3ell。量子条件维数不进入常数。
- 局部 ell_1 的完整参考是 RA2≃RB2E2，不能以 joint ell_12 替换。
- pure X F W A 下 alpha=I(F:A|X)=I(F:A|W)，alpha=I(F:E|X)+I(F:B|W)，故 signed residual=-alpha+2(loss^X+loss^W)。从原 singlet spin0 出发历史项精确为0。
- X 在 XA 边缘可以经典，但完整纯化 XFWA 不可同时当成 cq 去相干；当前 A/B 文本已保留正确作用域。

结论：上述接口 PASS，不意味着有效容量界已闭合。

## C 分支有限增量与熵匹配接口

已独立核查 bridge/PROOFS.md 的有限增量式。固定合法输入 triple tau12,sigma1,sigma2 时，Theta=t12-t1-t2，

Theta(v)-Theta(u)=-2(net L+net M)。joint 两次历史成本合计位于[0,2d_n]，两个 local 成本之和也位于同一区间，所以二者差绝对值<=2d_n；乘2得4d_n，总误差不是8d_n。

从 u=0 开始，两块原始 spin 都确定为0，即使第二个增量条件在第一块 Bob 输出上，初始旧 spin 仍确定。因此全部历史成本为0，L_joint=ell_joint、L_i=ell_local_i。若 S(sigma1)+S(sigma2)=S(tau12)，则 Theta=-2[ell_joint-ell_local1-ell_local2] 精确成立。所有 local reference 必须各自完整纯化 sigma_i。

结论：PASS。该式将任务化为熵约束下的局部泄漏比较，并未给出这个比较的有效误差。

## 主控完整算子模式与均匀输入曲率

已核查 root/SPECTRAL_RETURN_AND_FLAT_CURVATURE.md S1–S15 的应用代数（Kronecker 平方公式作为明确引用的已知定理）：

- multiplicity-free conjugation decomposition 与实际物理 spin 分解不同；Schur 引理给 Petz normal return 的非负 scalar eigenvalues。
- exchange generator 的 content-sum eigenvalue及最小非零率4(n-1)/(n+4)正确。
- n4 chiral mu(s)=lambda6/gamma0，mu'(0)=-3、mu''(0)=7，均与直接微分一致。
- omega_B 的每个 j 块为标量，故 BKM Hessian 中 g_B=d<X,P_sX>；环境 BKM 保留完整权重，Hessian系数1-2mu+2nu及1/ln2因子正确。
- 这些结论仅适于 uniform reference；不能宣称一般 maximizer 支持仍对称或其 entropy 可由多项式数 eigenvalues 决定。

结论：应用代数 PASS。

## 主控 nearoptimal correlation-filter 障碍：发现并修正一个非必要上界

F3 的 exact Holevo mixture error、F4 的低边缘谱子空间选择、F6/F7 的 Dmax 下界已独立核查，均正确。低谱子空间由 Omega_i 的谱子空间构成，因此混合后的边缘无跨子空间相干，测试 Phi_r 的边缘乘积上界合法。

独立核查时发现旧草稿曾附一句不需要的通用上界 Dmax(rho_AB||rho_A tensor rho_B)<=2logd；此句错误。d=2 的 classical rho=(1-epsilon)|00><00|+epsilon|11><11| 有 Dmax>=-logepsilon，可无界。已即时通知主控；主控删除该句并加入此反例。F6/F7 只用下界，不受影响。

修正后结论：PASS。nearoptimal filter lowerbound保留全部实际模型和绝对最优得分误差。

## B 自身的交叉审查状态

D 已独立核查并确认 K3–K35 的所有维数因子、Petz CPTP 性、熵耗散三项分解、chiral all-p 证书和 complete entropy contraction。K37–K54 的新 generator、显式 diamond remainder、adaptive filter factorization及high-rank code calibration已由 D 独立展开并确认 PASS；主控也已从实际 Pauli mixture/Gram 压缩重算。D 特别复核了6r、(45n²−33n)/16、77/16系数，K50的两个Dmax方向，以及6B² fidelity损失求和。

完整物理 n4 rational certificate已通过8组，其中 generator 检查用真实“恰一个 Pauli error”通道构造 Phi1*Phi1，再与 Wigner–Eckart 压缩导出的换位公式比较，避免只代入同一公式验证自身。
