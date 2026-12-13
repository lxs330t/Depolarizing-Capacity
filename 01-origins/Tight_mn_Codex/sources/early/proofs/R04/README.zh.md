# 单向 noisy-EPR tight rate：第四轮结果与复现入口

本轮完成了新的有限块定理与可控 reduction，但没有求出 tight 容量，也没有缩小已有容量数值区间。

固定模型是总 Pauli 错误率 q=1/5、Bloch 系数 η=11/15 的 qubit depolarizing channel。目标始终是 Alice→Bob 单向 LOCC、全局误差渐近为零时的 R*=sup m/n=D→(ρq)=Q(Dq)。已有严格区间仍为

\[
7/187500000000<R_*<0.09719.
\]

PDF 是 10 页英文公式稿；本文件给出中文阅读路线。每个完整推导、解析边界、标准库证书与独立审查均在本目录中。

## 本轮真正闭合的结果

1. **最小非平凡 singlet 核的单次优化已完全闭合。** 对 K4 的所有逻辑 qubit 输入，严格证明 Ic(ρ,K4)≤−S(ρ)/50。因此 max Ic(K4)=0，最大值恰由纯态取得；所有固定 λ≥1 均有 a4,λ=0。证明把精确 Pauli/trine/constant instrument 变成合法的一维熵上包络，再用 990 个有理区间覆盖 [0,.99]，以解析 atanh 比值处理 [.99,1]。不依赖数值最优输入假设，也不证明 Q(K4)=0。

2. **完整 coherent fusion 与更强 singlet 正规形。** 保留 j,j′ 的 CP 融合核已写明。任意全局 singlet 都能免费选择一个物理置换，使 half-spin 的高尾由精确秩比 Σm(n,j)²/Cat(n) 控制。可取 j=O(√(n log n))；低 spin coherent 投影的误差可到 O(1/n)，选择单个 fusion spin 的成本为 O(log n)。一般物理输入到全 singlet 的转换成本则由旧 O(n^(2/3)) 改进为 Oλ(√(n log n)+log²n)。multiplicity 算子没有被丢弃。

3. **全输入有限块环境泄露界。** δn(ρ)≥ℓn S(ρ)，其中 ℓn=2P[Bin(n,4/15)>n/2]+P[=n/2]。它比只保留全 replacement 事件强得多，系数规模为 (4√11/15)^n/√n。精确递推与有理证书均完成。若 λℓn≥1，该有限块 Tλ 最大值严格等于零；这不能推出容量为零，也不能交换 λ 与 n 的极限。

4. **原对数命题的通用版本被严格排除。** 对另一个已知容量的 qubit 擦除信道 p=1/4，固定 λ=2 的全输入最优值满足 A_n=n/2−√(3n/(2π))+o(√n)。singlet 版本也至少有 √n 量级的有限块差距。因此仅靠共同的 SU(2) 协变和融合结构，不能推出 O(log n) 余项。此反例没有否定固定退极化信道的 M。擦除模型还得到显式的平方根级正向 dyadic 上界。

5. **tight 证明链条中的长度问题已条件性闭合。** 若能证明剩余核心 H：

\[
\widetilde a^{(2)}_{m,\lambda}-2a_{m,\lambda}
\le G\sqrt{m\log_2(m+1)}\quad\text{对所有偶数 }m,
\]

那么所有偶数 N≥16 都有

\[
R_N\le Q\le R_N+(70\lambda+95+10G)
\sqrt{\log_2(N+1)/N},
\quad R_N=\max_{N\le r\le2N,\ r\text{偶}}a_{r,\lambda}/r.
\]

这是已证的条件性定理，H 本身尚未证明。强归纳已经处理物理长度增加，无需另加未证的相邻 singlet 块长 Lipschitz 假设。有限块 a_r 上下证书可直接代入这个窗口界。

## 还缺的核心到底是什么

令 s_m(τ_A)=a_m−Tλ(τ_A,K_m) 为边缘距最优值的差。H 等价于控制

\[
\lambda[I(E:F)-I(B:D)]+(\lambda-1)I(A:C)
-s_m(\tau_A)-s_m(\tau_C).
\]

需要控制的是这个扣除了边缘次优损失的净收益。原始相关项本身可线性增长：甚至两半都处于 j=0，纯逻辑 Bell 输入也给出严格线性反例。负边缘截为零同样不能修复点态递推。这些例子不反驳优化后的 H。

因此下一步应集中一个核心不等式 H，围绕它分配解析熵/算子证书、较大 K6/K8 核、编码相关结构与对抗审查。单模 Gaussian 极限、spin 标签数目少、Schmidt number 小，均不自动控制完整 multiplicity 的熵。只知道 b(n)=o(n) 也不够，必须控制 dyadic 误差和的尾部。

## 阅读顺序

- `report/round4.pdf`：本轮整体结论与主要证明。
- `codes/K4_ZERO_COHERENT_INFORMATION.md`：新的严格单次零值定理。
- `fusion/fusion_reduction.md`：精确融合、rank tail、coherent 截断与剩余逻辑问题。
- `root/IMPROVED_SINGLET_NORMAL_FORM.md`：一般输入的平方根尺度 reduction。
- `audit/ERASURE_SQRT_BACKOFF.md`：通用对数模量反例与匹配的擦除模型结论。
- `root/WINDOW_CONVERSE_REDUCTION.md`：H 到可计算有限窗口界的完整证明。
- `root/CV_AND_PROOF_ARCHITECTURE.md`：与 9.30 论文、CV 极限及函数—表示—算子框架的关系。
- `audit/FINAL_REPORT_AUDIT.md`、`audit/AUDIT_STATUS.json`：最终量词、常数与审查哈希。

## 复现

只需要 Python 3 标准库，在解压后的本目录运行

```bash
python reproduce_round4.py
```

8 个新验证器在各自新的临时副本中运行，冻结源证书不被覆盖；输出日志和 fresh 证书写入 `reproducibility/`。主线程已重算并全部通过。上一轮 9 项验证也已由审查线重新通过，其日志保留在 `audit/round3_reproduction/reproducibility/`。

990 个区间是严格覆盖证书；有限矩阵/组合检查补充解析证明，而不是从有限块数值外推全块长结论。`explore_*.py` 与相应 discovery JSON 不是证明步骤。

## 基线与完整性

总包的 `baseline/research_round3/` 保留上一轮 93 个主证明文件；恢复时逐文件验证了 ZIP local-entry CRC，冻结 TeX 的 SHA256 也与前轮一致。旧总包中的大型内嵌 Round2 ZIP 不完整，未复制进本轮包；它不影响已恢复的 Round3 主文件。旧数值端点本轮只继承，不声称重新验证了缺失的昂贵 Round2 材料。前轮原始 README 中对该内嵌包的相对链接在此精简基线内不适用。

本轮包有新的完整中央目录，构建时校验每个 ZIP entry 与 MANIFEST.json 的 SHA256。报告与本轮所有证明、代码、证书均完整包含；不需要该大型旧嵌套包即可重算本轮 8 项验证。
