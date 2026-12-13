# A 分支交叉核查记录

下列核查来自独立熵展开、实际 Pauli 输出参考和显式整数/对数不等式；不是把多个 agent 同意作为证明。

## D 对 A 的独立核查

- A7/A8：以 UWA 纯化，信息损失 I(U:A)−I(U:B)=I(U:E|B)=I(U:E|W)≤ℓ；I(U:E)≤min{I(U:A),ℓ}。两条上界给 min{3u,4ℓ−u}≤3ℓ。一般 erasesubsystem 的系数3饱和有效；不属于实际近最优反例。
- A16：两个互补外部条件 X/W 的纯态 CMI 对偶成立；起点完整 singlet 的旧自旋恒为0，故 history 项精确为0。
- A21–A25：物理 maximallymixed 输入的完整 Pauli 环境确为 diag(w)；相对熵 DPI 对 Bob 和完整环境均给≤q_n；tflat 中的维数差系数为 q_n−2D_B+2D_E。Catalan 粗界、h4(1/8)>39/64、n=256 推所有更大 n 的单调证书均通过。
- A28：replacement 分支保留参考边缘，故 +D(ρ_U||σ_U) 系数必须为1，核查通过。
- A29–A31：固定输入与 ensemble 下的债务随物理噪声不减。纯化 cq 边缘时 XWA 不全局经典，但 I(X:A|W)=I(X:A) 仍由纯态对偶严格成立；随后两个实际锚定核损失的累计预算成立。无需较低噪声处的近最优假设。
- A8b/A8c 的全条件强化由 D 提出，A 用纯化 CYWA 和 CMI 对偶独立核查；任意外部 C,Y 的量词成立，右端是同一完整输入的 ℓ。
- A32–A37：D 读取一手 shadow 主文后，独立核查 conditional-flag 证书、参考相关抵消、4(c−1)logdimA 及 Schur LMI；通过。标准列向量化中的 I⊗θ 次序已按核查修正，CP 结论不变。

## Root 的独立核查

- 全球外部扩张债务的 −I(U:A)+4ℓ 界与局部边缘不可替换的范围。
- 锚定0→p 的负输入相关项和零 history 性。
- 平坦态双边界 n(1−2h4)−q ≤ tflat ≤ n(1−2h4)+3q。
- 统一全输入域 tilted concavity 路线过强；近最优支持或补偿仍可能有效。
- A6b/A6c 的统一条件 score=源条件熵+两个环境互信息之差由主控提出，A 独立展开确认；常数2由空条件/整个纯化分别饱和。

## 尚未证明

实际内部 causal memory 的补偿不等式、fixed-witness 正 excursion 的有效面积预算、r_I(n,η) 的次线性显式上界，均未因以上核查而被视为已证。
