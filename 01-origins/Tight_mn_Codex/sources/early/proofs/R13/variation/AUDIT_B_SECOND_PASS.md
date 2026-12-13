# A 对 B 第二遍 maximal-divergence 结果的审查

对象：`../entropy/SECOND_PASS.md`。结论：主要等式与全块长近最优范围核查通过，未发现正参考、转置或秩条件遗漏。

1. 在约定 $M_{P,(a,b)}=F_P(b,a)$ 下，$K^c(X)=M(X\otimes I)M^\dagger$ 且 $M$ 单射。给定 $\sigma$ 的支持 $S$，$\omega=K^c\sigma$ 的支持恰为 $M(S\otimes B)$。两空间维数相同，故 $V=\omega^{-1/2}M(\sqrt\sigma\otimes I)$ 不只是 coisometry，而是这两个有限维空间之间的酉。

2. 因此归一化相对密度矩阵满足

\[
\omega^{-1/2}K^c(\rho)\omega^{-1/2}
=V[(\sigma^{-1/2}\rho\sigma^{-1/2})\otimes I]V^\dagger.
\]

函数演算有效，即使 $\rho$ 奇异也可取连续 $f(0)$。循环迹及 $\operatorname{Tr}_B M^\dagger M=I$ 给完全相同的输入输出 maximal-$f$ 值。这里不曾声称 Umegaki 相对熵守恒或存在物理可恢复映射。

3. 加任意量子参考时，用 $I_R\otimes M$，其单射性、TP 边缘与限制到 $\operatorname{supp}\sigma_{RA}\otimes B$ 的维数论证仍成立。这不是只检查经典参考或乘积参考。

4. 规范纯化的 $\sigma=\tau^T\otimes\tau$ 在 Schmidt 支持上正定；$\sigma^{-1/2}\psi_\tau\sigma^{-1/2}$ 的唯一非零特征值为 $\kappa=\sum_i\lambda_i^{-1}$。故 BS 的边缘乘积参考值确为 $\log\kappa$，平坦时为 $2\log D$。不存在用 $\log D$ 替代 $2\log D$ 的归一化自由。

5. $\log\sum_i\lambda_i^{-1}\ge2S(\tau)$ 与 $\delta=(S-t)/2$ 给缺陷至少 $(3S+t)/2\ge2t$。所以已知正率下界直接把障碍提升到所有绝对 $\varepsilon$ 近最优输入；不依赖选择一个不相关的低得分反例。

6. 实际 $K_{6m,p}$ 基线 $a_{6m}>61m/64$ 推出缺陷 $>61m/32-2\varepsilon=(61/192)L-2\varepsilon$，$L=6m$。参数紧区间远离 $p=0$，符合单射性。$p\downarrow0$ 时等式的秩不连续与等式本身不矛盾。

7. S20--S23 的 Umegaki／BS 差值恒等式符号正确。在平坦输入参考上，输入对易差值确为零，而输出差值保留全部噪声依赖。这阻止“直接以 BS 替代 Umegaki、只付次线性误差”的捷径，但没有阻止在真实体积尺度上估计该差值并与局部 slack 共同补偿。

这是内部交叉审查，不证明最终补偿，也不是文献优先权或外部同行评审声明。
