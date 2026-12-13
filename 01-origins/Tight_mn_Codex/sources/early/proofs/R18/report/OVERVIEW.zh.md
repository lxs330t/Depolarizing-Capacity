# 第十八轮集中研究：结果、机制与未闭合部分

**最终 tight rate 仍未证明。本轮取得了三个带显式误差的有限规约、一条真实泄漏响应约束，以及一段保留局部重优化信用的弱相关补偿定理。** 没有得到新的数值容量区间；没有把已知的定性极限、文献中的通用定理或有限算术检查当作最终 converse。

我们保持单向 LOCC、完整 singlet、全部参考和真实互补。噪声参数 p 始终指非恒等 Pauli 的总概率：N_p=(1-p)id+(p/3)sum Ad_sigma。不存在以 p=1/5 为最终判据的步骤。

## 1. 本轮最直接回答原始 reduction 问题的结果

设 a_n 是完整 n-spin singlet 的最优得分，b_n 是两个 n-spin singlet 块允许任意联合输入时的最优得分。得分 t=2I_c-S(input)=S(input)-2I(R:E)。新证明在全部偶数 n>=2 上给
\[
\boxed{0\le a_n-a_{n-2}\le32,\qquad0\le b_n-b_{n-2}\le64.}
\]
实际常数可改进为 gamma_n=min{2H_n,32(n-1)/(n+2)}，详细 H_n 见正文。删除必须以两个物理 qubit 为单位，才能保持完整 singlet 输入域。

机制不是穷举编码：被动丢弃一对 Bob 输出只损失有限 CMI；剩余输入只能处于总自旋0或1。前者直接落到长度 n-2，后者用两个真实 noisy spins 完成后回到同一 n。平均对的 singlet 概率由总角动量恒等式固定为 (n+2)/[4(n-1)]，于是可以消去右侧的同长度自项。完整参考和跨块纠缠均保留。

这进一步把完整 singlet 与双 singlet 的融合变成同一子块长度：
\[
\boxed{0\le a_{2n}-b_n\le D_n,
\qquad \frac{D_n}{2n}\le72\sqrt{\frac{\log_2(n+1)}n}.}
\]
同长度的 unrestricted physical score u_n 与 singlet score 也满足
\[
0\le u_n-a_n\le80\sqrt{n\log_2(n+1)}.
\]
这些是全输入、有限长度的技术误差；不使用未知容量 Q 或未知的近最优泄漏收敛模。它们解决了块长和输入域的转换，尚未限制同长度联合输入的全部收益。

## 2. 有误差保证的 Gaussian 噪声计数规约

保留固定 Pauli 错误数 k 中的完整量子信道 F_(N,k)。两个相邻 shell 可通过增加一个 Pauli 耦合，因此对任意兼容量子条件系统 C,Y，
\[
|I(Y:B_{k+1}|C)-I(Y:B_k|C)|\le\log_2(3N).
\]
实际错误数服从 Bin(N,p)。把它换成均值 Np、方差 Np(1-p) 的 Gaussian 变量，再裁剪到[0,N]并四舍五入，得到一个正的量子信道混合 K^G。Stein 方法提供两个计数分布 W1<=7/2 的显式界；计数旗标的有符号成本至多 log(N+1)。因此对所有输入、全参考一致有
\[
\boxed{|t_{N,p}(\tau)-t^G_{N,p}(\tau)|
\le Z_N:=7\log_2(3N)+2\log_2(N+1).}
\]
任意 quantum CMI，包括各自完整真环境的 CMI，误差至多 Z_N/2。这里 Gaussian 化的是一个经典噪声统计量；shell 内指数大的量子重数和相干完整保留。它没有把量子态假定为 Gaussian，也没有声称 diamond 范数近似。

令 G_n=b_n-2a_n，G_n^G 为 Gaussian 计数信道在同一合法域上的对应增益，则
\[
|G_n-G_n^G|\le4Z_n.
\]
另有固定计数 k=round(Np) 的统一 O(sqrt N log N) 规约。这说明计数涨落不是未解决的 extensive gain 的必要来源，但 fixed shell 内的量子兼容性仍可能承载全部困难。

## 3. 真实响应曲线现在多了一条可检验约束

完整环境按总 Pauli count pinching 后，具有与 p 无关的非负泄漏剖面 ell_k：
\[
\ell_p=\sum_k\mathrm{Bin}(N,p)(k)\ell_k+\theta_p,
\qquad0\le\ell_k\le2S(\tau),\quad0\le\theta_p\le\log_2(N+1).
\]
这不是任意一族响应曲线都能满足的条件。对同一输入、q>p，Neyman-Pearson 阈值比较给一个显式二项尾 ROC 上界；一个较简单的推论为
\[
\boxed{\ell_q\le
\sqrt{2S(\tau)\ell_p
\left(1+\frac{(q-p)^2}{p(1-p)}\right)^N}
+H(\mathrm{Bin}(N,q)).}
\]
其价值在于保留对实际 ell_p 的显式依赖，特别是在 ell_p 极小时。它的 sqrt-N 尺度定性推论已被已有熵连续性涵盖：q>p 时 N_q=N_eta compose N_p，eta=(q-p)/(1-4p/3)，且0<=ell_q-ell_p<=N h4(eta)。因此任何趋零的噪声增量都保持次线性泄漏，不能把较弱的 sqrt-N 推论单独算作新突破。

局限很明确：对常数距离的噪声窗口，似然比二阶矩可指数增长，ROC上界可能平凡。它也没有给 ell_p=o(N) 一个有效速度。因此它尚不能支付最终联合增益，但给出了依赖实际小泄漏值的有限可检验约束。

## 4. 平坦量子记忆可以合法获得，弱相关部分可以支付局部信用

对任意内部量子记忆，谱分箱与高效成功/失败仪器使高概率分支的记忆边缘精确平坦，保留全部量子系统。对本任务 U=B2、n>=4、dim U与dim A均不超过2^n，总代价
\[
E_n^{\rm flat}=9\log_2n+6+3h_2(2/n^2)+6/n.
\]
局部信用以正确重心保留：
\[
d_K(U)-\delta_K(\tau_A)
\le\sum_{z\in\mathrm{good}}p_z[d_K(Q)_z-\delta_K(\tau_A^z)]+E_n^{\rm flat},
\]
其中 delta=a(K)-t_K(tau)，d_K(U)=I(U:A)+2I(U:E)-2I(U:B)。失败分支和新仪器环境没有被删除。

在 flat 乘积参考 omega=I/m tensor tau 附近，若
\[
-\kappa\omega\preceq\rho-\omega\preceq\kappa\omega,
\]
本轮将有限局部重优化亏损通过矩阵 Gaussian series 提升到全部量子块，不含量子记忆维数因子。随后带符号 BKM 路径积分给一个完全显式的 d-delta 上界，并留下有利的 -delta/2。完整参数和常数见 A18.32-46。

这是一段非线性正面结果，但条件必须保留。平坦边缘不保证 weak sandwich；我们也证明了实际模型中外部平坦最大纠缠记忆的线性障碍。因此正确对象必须是内部可达且满足全局近最优约束的条件态，不能推广为所有平坦扩张。强相关部分仍未控制。

## 5. 这些结果对 tight rate 的精确意义

沿用前轮操作归约 R=Q(N_p)=lim a_n/n。令 f_n=a_(2n)-b_n；本轮已给显式 0<=f_n<=D_n。于是
\[
R(p)-\frac{a_n(p)}n
=\sum_{j\ge0}\frac{G_{2^jn}(p)+f_{2^jn}(p)}{2^{j+1}n}.
\]
取 Gaussian gain 后，得到已经闭合的结构接口
\[
\boxed{\left|R(p)-\frac{a_n(p)}n
-\sum_{j\ge0}\frac{G_{2^jn}^G(p)}{2^{j+1}n}\right|
\le E_{\rm fus}(n)+E_{\rm G}(n),}
\]
其中 E_fus=O(sqrt(log n/n))、E_G=O(log n/n)，完整显式公式见 I18.18-19。右侧没有隐藏的未知容量或未知泄漏模。

**没有闭合的恰是 Gaussian/fixed-shell 内部量子共同可实现性如何限制 G 的有效尾。** 如果获得 G_m^G<=C m^(1-alpha) 这样的真实物理估计，立即得到有计算阈值的容量上下区间。仅有定性极限、常数长度增量或局部 Hessian 都不够；本轮给出了相应的抽象障碍与实际态障碍。

## 6. 后续主线及本轮交付证据

最值得继续的问题已经缩到：对真实加权 operator-valued shell 产生的内部 flat-memory 条件态，全局近最优性与外部合法局部重优化，能否支付强相关部分及完整因果式中的正项？下一轮应先选这一条可证伪的候选不等式，允许跨 shell 使用相同输入的响应约束，并由对抗分支构造实际内部近最优反例。单独增加低阶矩或更精细表示精度不会自动推进这个缺口。

四路分工已经实际执行：A 负责正规形及有限曲率，B 负责完整环境和响应，C 负责合法长度 reduction 与 rate 连接，D 独立攻击和核查。文献覆盖统计比较、信息瓶颈、量子恢复、Bregman 几何、矩阵浓缩、Stein 正态逼近、microcanonical channels、近期容量及精确认证。每篇来源的实际读取范围和不可迁移条件均在文献附录列明。

验证脚本采用整数或有理数，检查真实有限 singlet、完整参考、Pauli shell、Petz 支撑及删除超算子恒等式；它们是解析证明的独立有限检查，不替代全 n 或全 p 的数学证明。最终审查记录保留了一个已修正的重要量词：G 的 dyadic 级数定性收敛来自已有输入包含关系，仍不能冒充有效衰减尾。
