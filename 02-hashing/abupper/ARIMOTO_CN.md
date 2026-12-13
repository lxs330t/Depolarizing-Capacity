# 矩阵二元 Rényi 比较与乘积基任意对角谱的更强判据

2026-12-13。本附录接续 `AB_CN.md`，记号相同。熵和散度采用 nat。主要增量是一个允许任意矩阵旁信息的二元夹心 Rényi 比较，以及一个将其转回 Shannon 熵的典型化论证。

**定理。** 设 \(t=7/4, d=t-1, q=p/3, a=1-2q, b=2q, \eta=1-4q\)，定义
\[
 x_0=(1-p)/a,\quad x_1=q/a,\quad
 \alpha=x_0^{1/t}x_1^{d/t}+x_1^{1/t}x_0^{d/t},\qquad
 L=\frac{\ln(1+\alpha(2^d-1))}{d}.
\]
记 \(p_t\) 为方程
\[
 \lambda(\eta)=b\ln2+aL
 \tag{1}
\]
在 \((0,1/4)\) 内的根。此根唯一，因为 \(x_1\) 向 1/2 增加时 \(\alpha\) 严格增加（两项是凹的加权几何平均，和为对称函数），且 \(L\le\ln2\)。有
\[
 0.13777856457022<p_t<0.13777856457023.
\]
对任意块长和任意在某一逐比特乘积正交基中对角的输入，若 \(0\le p\le p_t\)，则 \(I_c\le nR_h\)。当 \(p<p_t\) 时，只有全混态取等。本篇只需在 \(p=p_t\) 处验证，由信道串联的数据处理和 Bob 熵的严格凹性，较小噪声情形随即成立。详见同目录 `FOUR_CN.md` 末尾。

## 一　允许矩阵旁信息的比较

设 \(1<t<2\)，给定 \(c_0,c_1>0\) 满足 \(c_0^t+c_1^t=1\)，记 \(\alpha=c_0 c_1^{t-1}+c_1 c_0^{t-1}\)。对任意同型矩阵 \(A\ge\pm B\)，有
\[
 \operatorname{Tr}\left[
 \begin{pmatrix}
 c_0 A & \sqrt{c_0 c_1} B\\
 \sqrt{c_0 c_1} B & c_1 A
 \end{pmatrix}^{t}\right]
 \le (1-\alpha)\operatorname{Tr}A^t+
 \tfrac{\alpha}{2}\operatorname{Tr}[(A+B)^t+(A-B)^t].\tag{2}
\]
这里 A、B 无需对易。以下给出基于矩阵正部的积分证明。

任取半正定 X、Y，令
\[
 G(a,b)=\operatorname{Tr}(aX+bY)^t-a^t\operatorname{Tr}X^t-b^t\operatorname{Tr}Y^t.
\]
我们先证明
\[
 G(c_0,c_1)+G(c_1,c_0)\le\alpha G(1,1).\tag{3}
\]
记 \(k_u(r)=u/[r(r+u)]\)。存在常数 \(C_t>0\) 使
\[
 G(1,u)=C_t\int_0^\infty k_u(r)H(r)\,dr,
 \qquad H(r)=r^t\operatorname{Tr}Y^t-\operatorname{Tr}(rY-X)_+^t.\tag{4}
\]
验证时从标量恒等式
\[
 z^t=t C_t\int_0^\infty s^{t-1}[z/s-\ln(1+z/s)]\,ds
\]
出发，常数由 z=1 确定。两端收敛恰由 \(1<t<2\) 保证。应用到三个矩阵，线性项消去，剩下的对数之差为
\[
 \ln\det(I+uY/s)-
 \ln\det[I+u(X+sI)^{-1/2}Y(X+sI)^{-1/2}].
\]
用 \(\ln(1+u\zeta)=\int_{1/\zeta}^\infty k_u(r)dr\) 展开每个本征值。第二项超过门槛 \(1/r\) 的本征值计数，按惯性定律恰为 \(rY-X\) 大于 s 的本征值计数。第一项则对应 \(rY\)。计数差非负，可交换积分。对 s 先积分就得到 (4)，包括奇异矩阵情形。

函数 \(H(r)/r^{t-1}=r[\operatorname{Tr}Y^t-\operatorname{Tr}(Y-X/r)_+^t]\) 单调不减。这是凸函数 \(z\mapsto\operatorname{Tr}(Y-zX)_+^t\) 的负割线斜率在 \(z=1/r\) 的值。凸性可由标量正部 t 次幂的凸性及迹凸性得到。另一方面定义
\[
 K(r)=c_0^t k_{c_1/c_0}(r)+c_1^t k_{c_0/c_1}(r)-\alpha k_1(r).
\]
直接换元得 \(\int_0^\infty r^{t-1}K(r)dr=0\)。通分到分母 \(r(r+1)(r+c_1/c_0)(r+c_0/c_1)\) 后分子至多为一次式，因为二次系数正好消去，常数项为 \(1-\alpha\ge0\)。若 \(c_0=c_1\) 则 K 恒零，否则 K 先正后负且只有一次翻转。于是 \(\int K(r)H(r)dr\le0\)，与 (4) 结合就是 (3)。

最后令
\[
 M=\begin{pmatrix}A&B\\B&A\end{pmatrix},\quad
 X=M^{1/2}\Pi_0M^{1/2},\qquad Y=M^{1/2}\Pi_1M^{1/2},
\]
两个投影分别取上下块。X 和 Y 的非零谱都与 A 相同，和为 M。交换上下块使 X、Y 互换。\(c_0X+c_1Y\) 的非零谱与 (2) 左侧括号内的矩阵相同，代入 (3) 即得 (2)。

## 二　从量子到经典擦除

按照 `AB_CN.md` 第六节，环境可先按物理比特是否翻转取经典标签。完美分支概率 b，其余分支概率 a，传递两种纯态
\[
 |\psi_j\rangle=\sqrt{x_0}|0\rangle+(-1)^j\sqrt{x_1}|1\rangle.
\]
先固定整串标签。记由此得到的经典到量子映射为 \(\Phi\)，均匀输入律为 u，\(W=\Phi(u)\)。记 T 为对应的经典擦除信道，完美位照传，纯态位独立地以概率 \(\alpha\) 照传、其余擦除。其输出参考律为 \(v=Tu\)。用同一符号 T 表示将输入密度 f 送到输出密度 \(T(fu)/v\) 的算子，其伴随 \(T^*\) 为给定输入后的输出函数条件平均。

对每个非负函数 f，有
\[
 \operatorname{Tr}\!\left[\left(W^{-d/(2t)}\Phi(fu)W^{-d/(2t)}\right)^t\right]
 \le\|Tf\|_{t,v}^{t}.\tag{5}
\]
左端表示先取矩阵 t 次幂再求迹。证明时考察一个纯态位。把其余位经夹心变换后的两个切片记作 \(A+B,A-B\)，均半正定。此位展开后恰为 (2) 左边，取 \(c_i=x_i^{1/t}\) 即可。右边是擦除该位和照传该位的加权取和，剩余切片仍是同类输入。依次消去纯态位即可。完美位只涉及正交直和，全程等号。独立复制任意次仍有 (5)。

## 三　一般 t 阶几何张量化

用 \(t'=t/(t-1)\)。令 R 为给定的二元对称信道，参考律均匀。若每个单位置对任意正输出测试 f、\(\|f\|_{t',v}=1\)，都有正函数 h 满足
\[
 T^* f\le \exp(R^*\ln h),\qquad \|h\|_{t',u}=1,\tag{6}
\]
那么与 `AB_CN.md` 的 (C) 相同的切片归纳和几何平均凹性给出任意乘积版本，输入、输出字母数不同亦可。完美位取 R 为恒等。

由 (6) 和范数对偶，对所有实函数 g 有
\[
 \ln\|Te^g\|_{t,v}
 \le \sup_{P}\left\{\mathbb E_P g-D(P\Vert u)+\frac{1}{t'}D(RP\Vert u)\right\}.
 \tag{7}
\]
具体地，以所有这样的 f 作对偶测试，使用 (6) 后对 h 取上确界。再用 Gibbs 公式，给定 P 时 \(\mathbb E_P R^*\ln h\) 的最大值为 \(D(RP\Vert u)/t'\)。

现对任意固定 P 作 l 份独立复制，输入条件到关于整个块标签的经验分布在 P 的 \(l^{-1/4}\) 邻域且留在其支撑的事件。其概率趋于 1。该条件输入相对于 \(u^{\otimes l}\) 的密度逐点不超过
\[
 \exp\{l[D(P\Vert u)-\mathbb E_P g+o(1)]\}\,(e^g)^{\otimes l}
\]
对任意固定 g 成立。用夹心 t 阶散度给通常相对熵作上界，再用 (5) 和 T 的正性。由于条件前后迹距离趋零，交叉熵不变，熵差为 \(o(l)\)。除以 l 得
\[
 D(\Phi(P)\Vert W)\le
 t'[D(P\Vert u)-\mathbb E_P g+\ln\|Te^g\|_{t,v}].
\]
函数 \(D(P\Vert u)-D(RP\Vert u)/t'\) 在单纯形上闭凸，由数据处理即可验证。代入 (7) 后对 g 取下确界，用闭凸对偶即得
\[
 D(\Phi(P)\Vert W)\le D(RP\Vert u).\tag{8}
\]

## 四　单位置只需检验一条曲线

对单个擦除位，取 R 的收缩为 e，满足 \(\lambda(e)=L\)。要证明 (6)，只需对每个二元先验 P 和所有范数为 1 的 f 有
\[
 t'\mathbb E_P\ln T^* f\le D(RP\Vert u).\tag{9}
\]
确实，取使右侧减左侧最小的 \(P_*\)，令 \(h^{t'}=RP_*/u\)。在该最小点向每个单点质量求非负单侧导数即得 (6)。因为 \(e<1\) 导数均存在。

给定 \(0\le x\le1\)，令 \(g_\pm=1\pm x\)，
\[
 C_\pm=1-\alpha+\alpha(1\pm x)^d,\quad
 M=\|Tg\|_t^t=\tfrac12\sum_\pm (1\pm x) C_\pm,\quad
 P_\pm=\frac{(1\pm x)C_\pm}{2M}.
\]
其偏置 \(z=P_+-P_-\) 从 0 严格增加至 1，由交换对称已覆盖所有先验。测试 \(f_*=(Tg)^d/M^{1/t'}\) 的范数为 1，且 \(T^* f_*=C/M^{1/t'}\)。它使 (9) 左边最大，因为
\[
 \mathbb E_P\ln\frac{T^* f}{T^* f_*}\le
 M^{-1/t}\langle Tg,f\rangle_v-1\le0.
\]
包含零项时取连续极限。这个最大值记为 \(L_t(z)=t'\sum P_\pm\ln C_\pm-\ln M\)。求导时 \(t'\sum P_\pm d\ln C_\pm=d\ln M\)，所以
\[
 L_t'(z)=\frac{t'}{2}\ln(C_+/C_-).
\]
端点 \(L_t(0)=0, L_t(1)=L\)。因此只需证明 \(F(z)=\lambda(ez)-L_t(z)\) 在中间非负。

## 五　t 等于 7/4 的符号证书

令
\[
 w=\left(\frac{1-x}{1+x}\right)^{1/4},\quad
 v=(1+w^4)^{1/4},\quad k=\frac{1-\alpha}{2^{3/4}\alpha},
\quad A=1+kv^3,\quad B=w^3+kv^3,\quad C=1+k(1+w)/v .
\]
于是 \(C_-/C_+=B/A,\ z=(A-w^4B)/(A+w^4B)\)，且 \((B/A)'=3w^2 C/A^2\)。记
\[
 J(w)=F'(z(w))= e\operatorname{atanh}(ez)+\tfrac76\ln(B/A).
\]
在 \(0<w\le1\)，\(J'(w)\) 的符号同下式
\[
 U=C\{7(1-e^2)(A-w^4 B)^2+(28-12e^2)w^4 AB\}
 -16e^2w(AB)^2.
\]
这可将 \(J'(w)\) 乘以正因子
\(2 AB[(A+w^4 B)^2-e^2(A-w^4 B)^2]/w^2\)
得到。由同目录 `certify_t.py` 的有理数区间计算，有
\[
 U>0\quad(0\le w\le0.77),\qquad
 U'<0\quad(0.77\le w\le0.80),\qquad
 U<0\quad(0.80\le w\le1).
\]
脚本分别细分为 27、2、46 个有理闭区间，在整段上用区间运算估计。参数取根的外包围区间，\(0.78822151824<e<0.78822151825\)。脚本依赖同目录的 `certify_four.py` 和 `certify_ab.py`。输出见 `CERTIFIED_T.txt`。

因此 J 先升后降，且 \(J(1)=0\)。当 z 从 0 增到 1 时，w 反向从 1 降至 0，所以 F 的导数先非负，至多再转为负一次。端点 F 均为零，故全程非负。这证明 (9)，进而得 (8)。

最后按物理标签平均。此时每个比特的比较信道以概率 b 完美传递、以概率 a 使用收缩 e。由 `AB_CN.md` 第六节的经典条件替换，因 \(\lambda(\eta)=b\ln 2+a\lambda(e)\)，此带标签信道相对独立均匀律的输出散度不超过真实 Bob 的散度。因此 \(D_E\le D_B\)，完成定理。

该增量保留了纯态分支中二阶碰撞界丢失的部分谱信息。矩阵比较本身允许旁信息，后续由 (6) 到 (8) 的转换仍依赖经典输入。它不直接覆盖任意纠缠谱的物理编码。
