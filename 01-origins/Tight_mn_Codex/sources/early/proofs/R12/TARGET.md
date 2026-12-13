# 本轮后准确保留的研究目标

单向 Alice→Bob noisy-EPR tight supm/n，p为总Pauli错误概率，N_p=(1-p)id+(p/3)sumAdsigma。主参数为可计算紧区间I⊂(0,1/4)，不依赖p=1/5判据。A_n=M_n,0，K=N_p^n AdV_n，联合输入A_n⊗A_n，完整参考、真实环境、全部重数和简并保留。

t=2Ic−S=S−2δ，平坦码t=logrank−2δ。k_n=floor(sqrt(n)/(8ceil log2(6n)))。local exactk最优b_n^k，joint exactk最优T_n^k，F_n^k=T_n^k−2b_n^k。a_n=maxmixedt，G_n=maxjointmixedt−2a_n。已证G_n≤F_n^k+η_n，η_n≤.5sqrt(n)+3log2(n+1)+3。

原全码补偿M：∀p∈I∀jointlegalP∃locallegalQ1,Q2，使2δ(P)+t(Q1)+t(Q2)≥logrankP−r_I(n)。比较码可依赖p,P；r_I独立于二者。若r_I有可计算可求和归一化尾，则足以闭合有效正则化。M尚未证明。

本轮证明边缘驱动的分解覆盖模板并不普适：真实exactk正得分码P_m的每个子码两边缘得分均负，所有边缘/纯零基线分解预算均linear，但外部局部码使M余项0。因此下一轮必须允许外部局部重优化，不能仅增加内部划分复杂度。

更弱的充分目标：在实际shifted fusion L→m(L)的整个下降路径上，构造明确g(n,p)≥G_n(p)，证明sup_p sup_paths Σ g(m(L_i),p)/L_i≤E_g(N)→0有效。sup_p应保留在累计和外面；逐尺度先最坏化是更强充分要求，不是由现有一般结构推出的必要条件。一个可用但尚未构造的接口为g(m(L),p)/L≤W(m(L),p)−W(L,p)，W≥0且sup_(p,n≥N) W→0有效。不得用未知容量差定义W作为证明。

算子任务：真实全阶中心化Pauli压缩C_w虽有精确Bob/环境HS双核，但必须保留对数/BKM谱权重才能进入熵目标。普通高次数HS衰减+无参考超收缩+秩转换路线已经被严格排除；完整精确误差代数中心恒trivial，也不能自动产生分解。

替代路线：构造完备的可计算上界层级，证明其极限等于同一个单向R。若每层还上界双向Choi蒸馏，则在I_*有已证>1/500方法间隙，不能完备。该排除不泛指所有SDP。

成功判据：首次给出所有潜在近最优输入的有效次线性/累计补偿，或同一单向容量的完备上括区。解析tight公式还需匹配构造。本轮无新的最终容量区间或解析公式。
