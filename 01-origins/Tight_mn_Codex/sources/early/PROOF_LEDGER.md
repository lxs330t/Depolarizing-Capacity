# 关键证明台账与依赖

这份台账抓住主证明链，不代替[609份原研究文件目录](PROOF_CATALOG.md)。标记“有原证明”表示已归档证明及原审查，不表示此次逐行重证或外部审定。“认证”表示原材料有明确接受证书；“障碍”必须在写明的模板与量词内使用。

## A. 原任务、数值与合法输入域

| ID | 结论/节点 | 状态与作用 | 原文入口 |
|---|---|---|---|
|A01|单向noisy-EPR率等于Q(N_p)|标准操作接口；须保留前向通信、全局误差及实际噪声参数|[总纲§1](MASTER_RESEARCH_NOTE.md#1-原任务先冻结操作模型)、[第1轮](evidence/reports/round01.tex)|
|A02|CV输入回到有限物理spin并给真实下界|认证；物理块长度与全部噪声计费|[第1轮](evidence/reports/round01.tex)、[数值台账](NUMERICAL_RESULTS.md)|
|A03|p=1/5的750-qubit下界及rank-8环境上界|认证；当前原率端点7/187500000000与0.09719|[第2轮](evidence/reports/round02.tex)、[证书定位](NUMERICAL_RESULTS.md#6-复现入口)|
|A04|单个最大自旋块速率至多log(M+1)/M|解析限制；应固定内块再重复，不能把CV极限当最优物理率|[第1轮](evidence/reports/round01.tex)、[总纲§2](MASTER_RESEARCH_NOTE.md)|
|A05|完整singlet重数空间保持渐近容量|有原证明；保留指数逻辑维数和全参考，补入spins须实际受噪|[第3轮](evidence/reports/round03.tex)、[第10轮](evidence/reports/round10.tex)、[第32轮](evidence/reports/round32.md)|
|A06|实际Stinespring载体配对与完整量子重数核|有原证明；载体熵抵消，不得把重数改成经典标签|[第3轮](evidence/reports/round03.tex)、[第16轮](evidence/reports/round16.md)|
|A07|输出自旋概率输入无关及完整参考尾控制|有原证明；有限自旋标签不压缩量子重数维数|[第3轮](evidence/reports/round03.tex)、[第10轮](evidence/reports/round10.tex)、[第34轮](evidence/reports/round34.md)|
|A08|K4的Ic≤−S/50，p=1/5|有原全输入证明/核查；限完整4-spin singlet信道|[第4轮](evidence/reports/round04.tex)|
|A09|重复K4的t≤−S/140，次数1—59|原认证；第60次只有小上界；不能扩大到完整A_(4k)|[第5轮](evidence/reports/round05.tex)、[第6轮](evidence/reports/round06.tex)、[第7轮](evidence/reports/round07.tex)|
|A10|完整K8核与部分分支|结构进展；完整a8=0仍开放|[第6轮](evidence/reports/round06.tex)、[第9轮](evidence/reports/round09.tex)|

## B. 正规形与原G结构

| ID | 结论/节点 | 状态与作用 | 原文入口 |
|---|---|---|---|
|B01|精确谱分层ρ=Σk(λ_k−λ_(k+1))P_k/k，χ_A≤log(1+ln d)|有原证明；任意谱低成本归约到任意平坦码，非高效枚举|[第7轮](evidence/reports/round07.tex)，corpus查询`EXACT_LAYERED_NORMAL_FORM`|
|B02|熵受控标量压缩分割与exact-KL代表码|有原证明；低权码正规形付O(klog n)，不控制典型pn权重|[第10轮](evidence/reports/round10.tex)|
|B03|固定有限μ的T_μ=S−μI(R:E)率极限|有原证明；μ不可无代价随块长增长|[第10轮](evidence/reports/round10.tex)、[历史审计](evidence/Historical_Tools_Audit_20261025.md)|
|B04|F_n=a_(2n)−b_n，G_n=b_n−2a_n及精确望远镜|有原证明；F、G非负但来自不同优化域|[第18轮](evidence/reports/round18.md)、[总纲§6](MASTER_RESEARCH_NOTE.md)|
|B05|融合F尾显式O(√(log n/n))|有原预算；并未控制G尾|[第18轮](evidence/reports/round18.md)|
|B06|误差次数Gaussian转移O(log n/n)|有原预算；只是经典计数转移，不使条件量子态Gaussian化|[第18轮](evidence/reports/round18.md)|
|B07|Ξ=I(A1:A2)+2I(E1:E2)−2I(B1:B2)，G=max(Ξ−δ1−δ2)|严格代数；更正旧总回顾第9节的反号，必须保留局部完整参考|[更正表](CORRECTIONS.md)、[机制回顾](evidence/Gn_Mechanism_Research_Review_20261023.md)、[总纲§6](MASTER_RESEARCH_NOTE.md)|
|B08|G=Γ+2β_n−β_(n,n)|有原证明；分开容量正则化与t得分转换，后两项差不定号|[第30轮](evidence/reports/round30.md)|
|B09|G_n≤Cn^(1−η)可推出有效尾界|仅条件推论；实际K_n未证明该前提，不应作为无依据主猜想|[总纲§6](MASTER_RESEARCH_NOTE.md)、[下一轮主线](NEXT_RESEARCH.md)|

## C. 真实核、响应与局部支付

| ID | 结论/节点 | 状态与作用 | 原文入口 |
|---|---|---|---|
|C01|完整参考加权Pauli Gram核|精确恒等式；保留√(w_Pw_Q)、L_QP及全部参考|[第7轮](evidence/reports/round07.tex)、[第11轮](evidence/reports/round11.tex)|
|C02|泄漏=C_E(RE)−C_E(E)|精确恒等式；环境总相干不是逻辑泄漏|[第7轮](evidence/reports/round07.tex)、[机制回顾](evidence/Gn_Mechanism_Research_Review_20261023.md)|
|C03|真实环境边缘为p^sharp=f(p)，响应面积恒等式|有原证明；t近最优输入的广延响应集中[p,p^sharp]|[第15轮](evidence/reports/round15.md)|
|C04|响应窗口的近最优误差|含未知nR−a_n；不能循环用作待证尾部预算；c近最优不自动适用|[第15轮](evidence/reports/round15.md)、[更正表](CORRECTIONS.md)|
|C05|量子重数CPTP增量与自旋birth-death概率|有原证明；合并完整窗口的经典历史价格O(log n)|[第16轮](evidence/reports/round16.md)|
|C06|真实Petz反向与初始swap生成元|有原结构；不等于有限时间最优恢复或交换半群|[第17轮](evidence/reports/round17.md)|
|C07|单方向条件互信息的正测度表示与同输入测度序|有原证明；固定背景、同输入有效，不比较独立优化器|[第20轮](evidence/reports/round20.md)、[第30轮](evidence/reports/round30.md)|
|C08|实际加权正/负检验锥的损失下界|有原算子证明；真实RLD−BKM消去必须保留|[第25轮](evidence/reports/round25.md)|
|C09|Xi的有限hockey-stick检验带|有原证明；转移误差O(logΓ+1)，主体未被局部信用控制|[第25轮](evidence/reports/round25.md)|
|C10|常数删除32/64，后加强为8/16|有原证明；是t目标的a、b；任意旁观信道Ic的32为另一量词|[第18轮](evidence/reports/round18.md)、[第19轮](evidence/reports/round19.md)、[第32轮](evidence/reports/round32.md)|
|C11|pair共同背景相消，G增量由局部/联合信用之差给出|精确恒等式；尚缺跨优化输入信用比较|[第19轮](evidence/reports/round19.md)|
|C12|实际仪器的价格I(R:H)+2I(R:H|B)|精确恒等式；保留失败分支与匹配后验；不能套准备系综公式|[第21轮](evidence/reports/round21.md)、[第22轮](evidence/reports/round22.md)|
|C13|低信息实际Pauli记录的整树共同支付|有原证明；按I(P:H)一次付费，O(log n)信息成本给显式次线性代价|[第23轮](evidence/reports/round23.tex)|
|C14|k物理位点实际仪器的共同支付≤3k+11log(k+1)|有原证明；按相容物理支撑并集计费，不是任意小维边界定理|[第27轮](evidence/reports/round27.md)|
|C15|成功保像弱滤波、首次失败即停止，记录参考信息≤2bit|有独立推导并依赖C14；特殊有界危险率结构，可不含深度/支撑并集|[精读探索§3以后](evidence/literature/Tight_Rate_Focused_Exploration_20261024.md)|
|C16|同记忆处理的三个信息损失分别望远镜|有原证明；不覆盖变化根输入、信道及长度的所有历史|[第26轮](evidence/reports/round26.md)、[第27轮](evidence/reports/round27.md)|
|C17|检验实现、失败去卷积、同方向信用和响应packing|有原局部结果；多方向/跨剖面净收益可提取性仍开放|[第28轮](evidence/reports/round28.md)、[第29轮](evidence/reports/round29.md)、[第30轮](evidence/reports/round30.md)|

## D. 独立终端随机化定理

| ID | 结论/节点 | 状态与作用 | 原文入口 |
|---|---|---|---|
|D01|完整singlet共轭类shuffle的Choi重排与精确diamond有限式|独立报告有完整证明；保留全部重数、任意参考；最大纠缠输入饱和|[独立完整报告](evidence/Singlet_Class_Randomization_Sharp_20261023.md)|
|D02|均匀置换平均误差=(0.7414897623…+o(1))/n|独立报告锐渐近；非共轭类等概率平均，本次未重证精细渐近|同D01|
|D03|长循环误差=(√(8/π)+o(1))n^(−3/2)|独立报告锐渐近|同D01|
|D04|(n−3,3)类误差≤(6+o(1))n^(−2)|独立报告上界；不是全部共轭类中的最优定理|同D01|
|D05|Poisson swap终端控制保留任意量子边界|有原混合/边界论证；终端混合不控制途中signed熵流|[第23轮](evidence/reports/round23.tex)、同D01|

## E. 容量证书与可降级扩展

| ID | 结论/节点 | 状态与作用 | 原文入口 |
|---|---|---|---|
|E01|a_(kn)/(kn)≥c_n/n−15/√k−1/(kn)|有原长度转换；下值可用明确合法输入替代|[第31轮](evidence/reports/round31.md)|
|E02|任意完整Q上证书接回原率，显式E_cap(n)|有原证明；可计算无界子序列的有效小差足够|[第32轮](evidence/reports/round32.md)|
|E03|Udeg可行域为真实Choi兼容见证+二份对称扩张见证|精确有限维刻画；不要求同一四方态，不要求所有k份扩张|[第34轮](evidence/reports/round34.md)|
|E04|Udeg=log d−sup I(R:G)，复合ΛE须反降级|有原证明及合法对称化；Λ自身不必反降级，无一般辅助维截断|[第34轮](evidence/reports/round34.md)|
|E05|U_J−Ic(ω)=h_J(ω)+tfrak_J(ω)|有原恒等式，两项非负；同输入记账|[第33轮](evidence/reports/round33.md)、[第34轮](evidence/reports/round34.md)|
|E06|总价格的最优输入就是Ic最大化器，与扩展J无关|有原证明；不是额外双线性搜索难题|[第34轮](evidence/reports/round34.md)、[第35轮](evidence/reports/round35.md)|
|E07|真实完整singlet的P与Q_ss容量转移|第35轮有原证明；任意有限对称辅助，物理块比较误差有效|[私有转移详证](evidence/latest_round35/root/private_transfer.md)、[审查](evidence/latest_round35/agents/audit.md)|
|E08|liminf(Udeg−c)/n≥max(P,Q_ss)−Q|第35轮有原证明；趋紧Udeg必须推出P=Q_ss=Q；未证明实际严格分离|[障碍详证](evidence/latest_round35/agents/obstruction.md)、[第35轮](evidence/reports/round35.md)|
|E09|Choi点h_J(π_n)至少线性|有原full-Choi/private优势机制；必须减alpha_n，不能当Udeg−c的线性下界|[第34轮](evidence/reports/round34.md)、[第35轮](evidence/reports/round35.md)|
|E10|共同通道L0产生精确反降级完整浴旗标半混合|第35轮有原构造；所有同L0处理后半混合均被支配|[构造详证](evidence/latest_round35/agents/construction.md)|
|E11|canonical半混合额外支付非负Markov gap|第35轮有原比较；停止这族单纯谱细算，不排除其他全局构造|同E10|
|E12|忠实qubit残差反例与实际加权正性修复SDP|第35轮反例+正面接口；实际修复价格渐近仍开放|[修复详证](evidence/latest_round35/agents/repair.md)|
|E13|相干旗标价格由I(P:F)账本描述|第35轮有原推导；须与真实alpha_n匹配并保留全局反降级|[保留相关详证](evidence/latest_round35/agents/retention.md)|
|E14|固定q的Schur形状熵转换O(log n)|第35轮有原转换；仍保留指数重数；实际形状有效渐近未证明|同E13|

## F. 必须带着走的反例与未解桥梁

| 对象 | 已经知道什么 | 尚不能推出什么 |
|---|---|---|
|边缘得分驱动分解、指定无权范数转换|已有实际高秩/核反例与方法间隙，见第7—14轮及历史审计|不否定外部重新优化，也不否定原容量率|
|完整误差代数中心|实际代数为全矩阵，精确非平凡中心路线失败|不否定带权近似结构|
|BS/RLD代替Umegaki|实际近最优族上可有广延差；完整RLD精确保留|不说明真实Umegaki泄漏没有更强比较|
|任意量子记忆无损lifting|第26轮给反例|不否定小支撑、低信息记录及特定弱滤波支付|
|驻点、终端混合、核精确|各自不够推出全局最优或累计signed流小|不能据此声称只剩暴力计算|
|近似可降级的原K_n|实际diamond缺陷常数下界，见第33—34轮|不排除加辅助输出的所有精确扩展|
|小迹残差精确修复|普适小参数推理被第35轮qubit例子否定|不否定特定实际残差的加权修复或值连续性|
|G尾、(Udeg−c)/n、有效主证书差|均未闭合|不能给出最终tight m/n或新的原率端点|

## 可直接检查的主链

1. 实际信道与单向任务，经完整singlet归约、正规形和真实加权核，得到可操作的优化对象。
2. 两个可选接口：F尾已控，再补上G净收益的有效累计比较；或构造完整Q上证书与明确Ic下值的有效率级相遇。两处新比较均仍缺失。
3. 若其中一条闭合，使用已有长度/容量转换，把有限块认证结果接到最终操作率，并给出有效误差。

后两处“缺”是研究问题，不是本包里的隐含定理。精确原证明可先从本页轮次链接读起，再用corpus工具恢复所需完整依赖。
