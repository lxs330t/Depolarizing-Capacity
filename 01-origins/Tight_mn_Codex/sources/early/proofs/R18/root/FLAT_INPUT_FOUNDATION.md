# 平坦 singlet 输入的有限相对熵恒等式（继承基础的自含证明）

本节重述并证明前轮已经使用的恒等式，不计为本轮新的物理发现。它使本轮 A 的外部平坦记忆障碍无需依赖未附上的旧稿。所有 logarithms base two。

取偶数 n，完整 singlet 投影 Pi_0，维数 d_n=Cat_(n/2)，omega_n=Pi_0/d_n，zeta_n=I/2^n，c_n=n-log d_n。实际退极化 Bob 输出 B=N_p^n(omega_n)，完整规范环境输出 E=E_p(omega_n)。Pauli word P 的权重为 w_p(P)=(1-p)^(n-|P|)(p/3)^|P|。在 Pauli-label 环境基中
\[
(E_p(\rho))_{P,Q}=\sqrt{w_p(P)w_p(Q)}\operatorname{Tr}(Q^\dagger P\rho).
\]
因此 E_p(zeta_n)=diag w_p，且 E_p(rho) 的对角对每个 rho 都恰为 w_p。由 N_p^n(zeta_n)=zeta_n 及相对熵 DPI，
\[
D_B:=D(B\Vert\zeta_n)=n-S(B)\in[0,c_n],
\]
\[
D_E:=D(E\Vert\operatorname{diag}w_p)=nh_4(p)-S(E)\in[0,c_n],
\quad h_4(p)=h_2(p)+p\log_2 3.
\tag{F18.1}
\]
代入 t=2S(B)-2S(E)-S(omega_n) 给精确等式
\[
\boxed{t_{n,p}(\omega_n)=n[1-2h_4(p)]+c_n-2D_B+2D_E.}
\tag{F18.2}
\]
故上下界为 n[1-2h4]-c_n 与 n[1-2h4]+3c_n。

为给维数亏损一个无渐近常数界，中央二项式系数是 n+1 个二项式系数的最大项，因此 binom(n,n/2)>=2^n/(n+1)。由 Cat_(n/2)=binom(n,n/2)/(n/2+1)，
\[
d_n\ge\frac{2^n}{(n+1)^2},\qquad0\le c_n\le2\log_2(n+1).
\tag{F18.3}
\]
又 t=S-2ell<=S<=log d_n，故 a_n<=n-c_n。令 Q 与 A_n 为纯最大纠缠态，Q 边缘严格平坦；真 Stinespring 的纯化对偶给 t(A_n|Q)=-t(omega_n)。所以
\[
d_K(Q)-\delta_K(\omega_n)
=-t_K(\omega_n)-a_n\ge2n[h_4(p)-1]-2c_n.
\tag{F18.4}
\]
在 p∈[3/14,1/4) 上，h4 单调，h4(3/14)=log14-(11/14)log11>15/14；最后严格不等式等价于整数证书 14^14>2^15 11^11。因此 n>=256 偶数时 F18.4>n/7-4log(n+1)>0。n=256 时 log257<9 且256/7>36，之后 log(n+1)/n 递减。这是外部扩张的严格线性障碍，不声称该 Q 是另一个实际 Bob 块内部可达的近最优记忆。
