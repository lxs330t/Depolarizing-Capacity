# 第二十八轮证明审查记录

2026-10-24。本记录描述实际完成的核查范围，不是外部同行审稿、形式化证明或文献优先权认证。

## 核查结果

- extraction/PROOFS.md 的熵减少、同切割曲率、任务 SDP 与对偶、sharp CP 分解、实际 pair 测量：主控逐式阅读，audit28 另行推导复核。
- converse/ROBUST_EXTRACTION.md 的完整参考效应误差、等平均 cq-CMI 连续性及一次误差支付：主控提出初始转移目标，converse28 独立证明并改进，audit28 复核。连续性理论归属 Winter–Shirokov；没有把已知模量称为新定理。
- audit/PROOFS.md 的普通 parity 和 erasure-private parity：extraction28 独立复核；主控阅读完整证明并检查每个支撑、参考和分支概率条件。
- closure/INTERFACE.md 的平铺比较、净增益排除和任务秩代价：audit28 独立复核，主控逐式核查其实际优化域与量词。
- closure/PROOFS.md 的 Choi 秩定量降解障碍：audit28 独立推导，主控检查实际固定辅助嵌入与半 diamond 因子。
- root/LOCAL_EFFECT_RANK.md：extraction28 与 audit28 分别独立检查完整重数、低 spin 边界及尖锐性。
- root/GRAM_PINCHING_CERTIFICATE.md：extraction28 独立检查可行证书、二值归一化块公式及成功信道与物理支撑的区别。
- 两个不同信道的方法示例由 audit28 核查，但它们不是实际 K_n 的反例。
- 辅助 Stinespring 支撑恢复由 closure28 给完整证明，主控核查条件熵 telescoping；不将其当作 singlet 恢复定理或容量证书。

## 明确修正及归属

1. 根效应秩定理中的非零必须指非零压缩逻辑效应 M_D，不能对任意物理 D≠0 无条件表述；k>n/2 时有不匹配 spin 扇区。正文已修正。
2. 受保护码上的后验不变是在该码的规范坐标中成立；完整 singlet 分支坐标只需局部等距等价。主报告已明确。
3. 普通局部记录分布相同不蕴含完整参考价格相同；普通 parity 是反例，受保护 parity 另用 scalar logical effect 和真实分支 CPTP 才证明价格盲性。
4. 可降解乃至 Hadamard 不保证 t=2Ic−S 可加，在第十六轮已经知道。第二十八轮三-qutrit 擦除例子只作更短示例。
5. 完整输入的实际浴 heralded recovery 与指数限制来自第二十五轮；本轮新增的是指定测量、状态加权和价格支付的连接。
6. 近最优 t 输入泄漏 o(n) 使用继承的 R=Q 与 Ic≤nQ；其误差含未知 nR−a_n，只能作定性必要条件，不能代入有效尾界。
7. 指定成功信道 KΔ 的 s_pin 不等于整个任务的最优 s_D。全局 Gram 解不自动局域。

## 数值范围

audit/verify_parity.py：一次实际 K4×K4 的熵公式检查。
verification/verify_interfaces.py：14 个实际压缩秩检查、9 个实际效应稳健传递检查和一个实际 Gram 可行证书。

均为双精度诊断。没有求解或认证 a_n、b_n、G_n 的全局最优值，没有拟合尾部包络，没有宣称改善原操作率区间。

## 未核查或未证明

- 未重新证明全部前轮操作归约、受噪 singlet 补全及所有历史数值区间。
- 未证明廉价任务证书对全部净增益竞争输入充分。
- 未证明一般剩余带符号泄漏曲率被信用支付。
- 未建立跨尺度独立优化输入的统一有效预算。
- 未证明完整 G_n 有效尾界或最终 tight rate。

