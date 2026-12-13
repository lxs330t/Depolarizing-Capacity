# 后续接续约束

先读CURRENT_RESULTS.json、report/OVERVIEW.zh.md、root/INTEGRATED_FINITE_REDUCTION.md及audit/FINAL_AUDIT.md。不要从较早草稿误认尚未闭合的结论。

模型：p总Pauli错误概率，偶数n，完整A_n=M_(n,0)，实际K_(n,p)，完整参考R和真环境E，t=2Ic-S=S-2ell，a_n=max t，b_n=max t on A_n tensor A_n，G_n=b_n-2a_n。完整A_(2n)与双A_n严格区分。

已有可支付成本：常数长度删除32/64；同长度完整融合D_n/(2n)<=72sqrt(log2(n+1)/n)；同长度普通物理输入差80sqrt(nlog2(n+1))；Gaussian计数统一Z_n=7log2(3n)+2log2(n+1)；内部B2记忆谱正规形Eflat=9log2n+6+3h2(2/n²)+6/n，须n>=4且dimU,dimA<=2^n。量子shell、完整参考和强相关均未被压缩。

最终未知：Gaussian/fixed-count实际量子shell中，内部可达条件态的强相关与全局近最优性如何补偿合法局部重优化；没有有效G尾或物理r_I。目标仍可用buffer形式b_n(p)<=2a_n(q_delta)+r_I(n,delta)，但该式仅为验收标准，不能作为已证假设循环推导。

严格边界：

- fixed-cut spin权重并非任意输入无关；只在置换/子集平均后输入独立，随后选择一个保持score的单一置换。
- 不可把Bob后选择分支偷换成原联合输入的前向ensemble；局部输入重心可合法，但联合来源条件仍须保留。
- 平坦量子记忆不是经典记忆，也不保证相对弱相关sandwich。弱相关信用定理没有覆盖强部分。
- 纯态构成score零的非严格局部最大平台；KKT/Hessian不是全局证书。
- 不同p规范环境支持可旋转，直接cross-p环境D可无限；count pinching在有对数信息成本且配对Bobflag后修复。Petz跨参考障碍否定随n的poly-Hölder模，不是固定n不连续。
- BS不等于Umegaki；一般恢复余项必须保留内部相关预算。
- ROC保留实际ell_p依赖；sqrt-N定性推论弱于已有entropy transport，不能单独当新瓶颈突破。
- G的dyadic级数定性收敛已由输入包含及有界rate给出；仍无随n有效趋零尾。不能把已知技术误差求和冒充G求和速度。

下一轮若启动多agent，先围绕一个可证伪的内部强相关补偿命题共同工作。编码只用于饱和/反例，不穷举全部码。所有候选须保持真实Pauli权重、全部重数、参考与概率；严禁以p=1/5数值点裁决。
