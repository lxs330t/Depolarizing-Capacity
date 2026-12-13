# 下一轮研究入口

先读 TARGET.md、CURRENT_RESULTS.json、root/MAIN_BRIDGE_AND_REMAINING_GAP.md，之后读 operator/PROOFS.md O29-O54 和 audit/FINAL_AUDIT.md。不要重新启动低阶感觉、普通曲线优化或穷举所有编码。

固定模型为单向 LOCC noisy-EPR tight sup(m/n)，p 是总非恒等 Pauli 概率。A_n=M_(n,0) 完整 singlet，t=2Ic-S，a_n 单块，b_n 在 A_n tensor A_n 上联合优化，G_n=b_n-2a_n。继承 R=Q=lim a_n/n。最终 rate 未闭合。

本轮新增可直接用的接口：

1. 三种实际二维正测度，总质量同为输入跨块 MI；完整参考混合响应为两个正测度之差。全窗口 folding 约束不允许提升为逐点符号。
2. 真实局部退极化在 SU(2) commutant 上为 quantum instrument。spin 标签自主 birth-death；每次 k<-j 都有 CPTP 重数 Lambda，保留全部指数大非交换内容。
3. 一次完整有限噪声增量：Delta I(Y:B|C)=L_h+M_h，L_h 是实际重数 CPTP 通道 CMI 损失平均，0<=M_h<=log2(n/2+1)。外部任意量子条件系统有效；不能随意把本块完整过去环境加入并假设同样的联合旋转不变形状。
4. p->f(p) 的原近最优响应面积转为 L/n->2Q，有限比较误差只有一个 log。两噪声方窗也已转为 L(p)-L(q) 的一个 log 误差。
5. spin law 有精确 lazy walk/character 公式；主控 V8 给平滑标量观测 O(1/sqrt n) Gaussian-radius 误差。未证明重数核或条件熵具有对应正则性。
6. 完整 shifted fusion 已重推，已知成本9 sqrt(L log(L+1))、偏移3 sqrt(...)、归一化尾15。实际 G 上界仍缺。

下一轮真正应攻：在原最大点或含全部原近最优输入的明确类上，利用真实 weighted multiplicity transitions，证明量子条件信息比较能支付合法外部局部重优化，并有显式可累计误差。可以走 noise-buffer 比较或有效噪声平均界；二者都不能以未知Q收敛当oracle。

已排除的过强推断：普通ensemble/固定参考最优性不自动变成complete quantum条件序；全域整块replacement系数最多指数小；原近最优零泄漏率不意味着全态trace解耦；Hadamard Ic强可加不意味着t可加；相同标签或二阶响应不确定量子重数熵。

详细证明和六个标准库精确回放脚本全部在包内。异源证明、实际矩阵证书与模型作用域是证据；多个同源agent同意本身不是证明。
