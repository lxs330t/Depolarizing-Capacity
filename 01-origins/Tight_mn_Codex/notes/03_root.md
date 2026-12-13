# 3　同一实际根上，什么需要被覆盖

下文每个量均在原问题的一个固定 \(p,n\) 上；\(K=K_n,T=K^{\otimes2}\)。本篇将 R45–52 的结论和上一次对话提出的精化条件写为可独立核对的推导。凡涉及新的全尺度不等式均明确给出量词。

## 双块有符号量

对任一 \(\rho_{A_1A_2}\)，令 \(g_i=a_n-t_K(\rho_{A_i})\ge0\)。将 \(t=2S(B)-2S(E)-S(A)\) 在联合态和两边缘之差展开，有
\[
\mathcal F_n(\rho)=t_T(\rho)-2a_n
= I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2)-g_1-g_2 .
\tag{1}
\]
代入恒等信道和两块纯纠缠态，未扣 \(g_i\) 的互信息部分为 \(-2\log d\)（最大纠缠、两边各维 \(d\)）。这是旧综述符号更正的快速检查。对于最优平坦根，\(G_n=\mathcal F_n(\tau)+\epsilon_b\)。若单块最优平坦根秩为 \(r\)、泄漏为 \(\ell_1\)，则
\[
G_n=\log s-2\log r+4\ell_1-2\ell_\tau+\epsilon_b-2\epsilon_a .
\]
秩差的正部和 \(G_n\) 在已受控尾内互相约束；它们都包含跨块最优化问题。[R45](../sources/rounds/R45.pdf)、[R46](../sources/rounds/R46.pdf)

## 真实切割和实际可行输入

取等距 \(W:\mathbb C^s\to A_i\otimes A_j\)，\(WW^\dagger=P\)。在 \(A_j\) 选正交基 \(X\)，写
\[
F_x=(I\otimes\langle x|)W=U_x\sqrt{M_x},\quad p_x=\operatorname{Tr}M_x/s,\quad
\eta_x=M_x/\operatorname{Tr}M_x,\quad\sigma_x=U_x\eta_xU_x^\dagger .
\]
零概率项可略。因为 \(\sum_xM_x=I_s\)，完整参考的条件态为 \(\eta_x^\mathsf T\)，有
\[
h_X=I(R:X)=\log s-\sum_xp_x S(\sigma_x).
\tag{2}
\]
存在 \(h_X\le\tfrac12\log s\) 的切割。纯化给 \(I(R:A_1)+I(R:A_2)=2\log s\)；在互信息较小一侧，取边缘本征基及其 Fourier 基。对一基去相干后再对另一基去相干，在支持上成为 \(I/d\)；将相对熵数据处理应用到两次去相干，得到 \(I(R:X)+I(R:Z)\le I(R:A_j)\)，取较小值。[R52 式 (14)–(16)](../sources/rounds/R52.pdf)

虚拟双块态 \(W\eta_x W^\dagger\) 和真实单块态 \(\sigma_x\) 有相同参考边缘。记 \(v_x=\ell_T(W\eta_xW^\dagger)\)，\(u_x=\ell_K(\sigma_x)\)，\(\bar t_X=\sum p_xt_K(\sigma_x)\)。由 R52 的码内界 \(v_x\le\ell_\tau+c_s\)，\(c_s=\tfrac{s-1}{2}\log[s/(s-1)]<1/(2\ln2)\)（\(c_1=0\)）。由 \(\ell\) 的凹性或 R52 式 (15) 还有 \(\sum p_xv_x\le\ell_\tau\)。写
\[
C_X=\sum_xp_x(u_x-v_x),\quad\Pi_X=\ell_\tau-\sum_xp_xv_x,\quad
\mathcal A_X=\log s-2h_X,\quad g_X=a_n-\bar t_X .
\]
则 \(\bar t_X=\log s-h_X-2\sum p_xu_x\)，代回得
\[
\mathcal F_n(\tau)=2\ell_\tau+4C_X-4\Pi_X-\mathcal A_X-2g_X .
\tag{3}
\]
\(u_x\) 对应物理切割后真正经历 \(K\) 的输入；码内保护只直接控制 \(v_x\)。R52 的重复编码例子表明两者差可以随逻辑维数的对数增长。

## 怎样把降维得到的局部增益加回去

对每个物理单块输入选有限个合法分解 \(\sigma_x=\sum_z q_{z|x}\sigma_{xz}\)。例如可用一组 \(M_z\succeq0,\sum M_z=I\)，取 \(q_z\sigma_z=\sqrt\sigma M_z\sqrt\sigma\)。这保证重心为 \(\sigma\)；对一般不对易的效应，直接用物理 Lüders 后态会改变重心，须重算。所有末端 \(\sigma_{xz}\) 均为 \(A_n\) 上可制备的竞争输入。此处用的是静态优化；若将分解解释为原项目的仪器协议，须另证该 CP 实现、失败返回和固定价格成立。

设
\[
c_X=\sum_x p_x\!\left[S(\sigma_x)-\sum_zq_{z|x}S(\sigma_{xz})\right],\quad
\bar\ell=\sum_{xz}p_xq_{z|x}\ell_K(\sigma_{xz}),\quad
\bar t=\sum_{xz}p_xq_{z|x}t_K(\sigma_{xz}).
\]
由 (2) 有 \(\bar t=\log s-h_X-c_X-2\bar\ell\)。取可认证的原单块竞争态 \(\zeta\)；也可只用纯态，得分 0。令
\[
g_{\rm out}=[t_K(\zeta)-\bar t]_+,\qquad
L=\bar t+g_{\rm out}=\max\{\bar t,t_K(\zeta)\}\le a_n .
\tag{4}
\]
外部竞争态可离开切割所得叶子的支持，但始终在 \(A_n\) 中。多个候选取最高得分亦可。具体目标为
\[
c_X+2\bar\ell-g_{\rm out}\le\tfrac12\log s-h_X+\ell_\tau+u(n).
\tag{5}
\]
将 \(\bar t\) 代入，(5) 等价于 \(\tfrac12\log s-\ell_\tau-L\le u(n)\)。若将 \(a_n\) 填作候选得分，则只是重写原题。

**可执行版本。** 把有限精化写成一棵树，节点 \(v\) 的无条件到达概率为 \(p_v\)，局部原输入为 \(\sigma_v\)，子节点条件概率为 \(q_{z|v}\)。在同一原噪声下取
\[
\gamma_v=\sum_z q_{z|v}t_K(\sigma_{vz})-t_K(\sigma_v)
       =\chi_A-2\chi_B+2\chi_E .
\tag{6}
\]
这里 \(\chi_D=S(\sum_zq_z\rho^D_z)-\sum_zq_z S(\rho^D_z)=I(Z:D)\)，\(\rho^A_z=\sigma_{vz}\)，另两者取原信道两输出。等式由 \(t=2S(B)-2S(E)-S(A)\) 逐项展开。二元检验只需给 \(\underline\gamma_v\le\gamma_v\)。将 (6) 乘 \(p_v\) 在树上求和，所有内部得分恰好消去；故
\[
L_{\rm cert}=\max\left\{\bar t_X+\sum_{v\ {\rm internal}}p_v\underline\gamma_v,\ t_K(\zeta)\right\}\le a_n .
\tag{7}
\]
未分裂是允许的另一个方案。已选树中的负收益、返回分支和实际概率一并入账；在看见子结果后丢弃不利项会破坏 (7)。如有经核验的各根节点 \(\bar t_X\) 下界或联合均值下界，可相应代入。

**开放的覆盖命题。** 固定 \(p\)，对每个偶数 \(n\) 找至少一个双块最优平坦根及根依赖的切割、精化和可行单块竞争态，或用静态对偶直接给出原单块分数下界，使
\[
\boxed{\left[\tfrac12\log s-\ell_\tau-L_{\rm cert}\right]_+\le u_p(n),
\qquad
T_{u_p}(n)\le U_p(n)\longrightarrow 0 .}
\tag{8}
\]
原目标只需要一个达到双块最佳平坦分数的根。若声称对全部高分根成立，应另列量词及近最优代价。(7) 和 (8) 同用一个实际根。允许不同 \(n\) 用不同证书；保留 R48 发现的受限局部化缺口。对固定近似根，若能另证 \(b_n-t_T(\tau)\le\epsilon\)，可在最终式中以 \(\epsilon\) 替代平坦误差。

## 可用于排除伪最优根的物理检验

取 \(2n\) 个物理位置的任一子集 \(G\)，余下为 \(H\)。R52 的推导表明，先过 \(H\) 再过 \(G\) 的完整等距时，
\[
t_{GH}-t_H=S(G)+I(G:H)-2I(G:B_H)-2I(R:E_G|E_H).
\]
选择一份在 \(G\) 上独立的物理竞争输入，与原 \(\tau_H\) 拼接，项目同长度比较给
\[
A^{\rm phys}_{|G|}+2I(G:B_H)+2I(R:E_G|E_H)
\le S(G)+I(G:H)+2E_n+\omega_{d_n^2}.
\tag{9}
\]
在原域内部合法的竞争若得分已知，可用其真实价格；离开双 singlet 域使用上述一次转换费。(9) 是实际最优根的必要条件，可以否定某类坏例子是最优的；它单独没有构造出 (8) 所需的 \(\zeta\)。[R52 定理 1–2](../sources/rounds/R52.pdf)
