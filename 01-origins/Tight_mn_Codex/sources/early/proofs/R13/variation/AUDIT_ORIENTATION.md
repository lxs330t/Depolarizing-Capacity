# A 独立审查主控支持方向正规形

对象：`../root/ORIENTATION_NORMAL_FORM.md` 当前 TP 改进版。结论：R1--R13 代数与常数核查通过，未发现缺失维数或 $\ln2$ 因子。

- R2 的 $\operatorname{Tr}_B H=I$ 与 B 的向量化一致；所有 $F_\theta$ 都是迹一密度矩阵。
- 对 $Y_\theta=H^{1/2}(U_\theta W\sqrt s\otimes I)$，$\|Y_\theta'\|_2^2=\operatorname{Tr}(\tau_\theta Z^2)$，$\|Y_\theta''\|_2^2=\operatorname{Tr}(\tau_\theta Z^4)$。用 $\|AB\|_1\le\|A\|_2\|B\|_2$，恰得 $\|F'\|_1\le2h$、$\|F''\|_1\le4h^2$，没有额外 $d$ 或 $b$。
- Bob 熵二阶导数绝对值至多 $4h^2\ell+4h^2/(\beta\ln2)$；真实环境的正谱模型给 $12h^2\ell+4h^2/(\beta^3\ln2)$。乘得分中的两个系数 $2$，总计恰为 $8h^2[4\ell+(\beta^{-1}+\beta^{-3})/\ln2]$。
- $\operatorname{Tr}(i[Z,\tau]H_\tau)=\operatorname{Tr}(Z i[\tau,H_\tau])$ 的符号正确，取 Hermitian 符号矩阵可达迹范数。Taylor 下界与 $\theta_*=\Gamma/\mathsf L$ 给 $\Gamma^2/(2\mathsf L)$。
- 环境支持旋转时，使用正谱 $F_\theta$ 计算曲率是必要的。恒秩路径的一阶导数仍可用核上零延拓的 $\log_E E$，与正谱导数一致。
- 精确最优点的支持内梯度标量及全方向对易条件确实蕴含 $P^\perp H_\tau P=0$，随后 Gibbs 自洽式及 $t=-\log Z$ 正确。它们不声称比较不同支持的全局最优，原文限制必要且准确。

审查仅验证这些正规形与有限改进；不证明缺失的外部局部补偿，也不是外部同行评审。
