# tight m/n 第32轮独立研究包

日期：2026-10-25。先读 REPORT.zh.md，再读 agents/fusion.md、agents/converse.md；多方向机制读 agents/response.md，算子嵌入与散度读 root/gram.md。

## 状态

原tight m/n、原G_n与相干信息Gamma_n的有效联合收益尾尚未证明；没有新增操作率认证数值。已闭合的是保留任意有限量子旁观的完整singlet融合、其O(n^-1/2)融合尾，以及完整有限块量子容量上证书对原率的合法转移。

## 主要结果

- C_2n(L)−C_nn(L)在[0,F_n]，F_n=O(sqrt n)，任意有限L统一，保全部j分支、无截断/后选择。
- 0≤R−Q(K_n)/n≤EF(n)，EF≤32(1+sqrt2)/sqrt n+9[log2(n+1)+1]/n。
- 若U_n≥完整Q(K_n)，则R≤U_n/n+EF。任何既有upper族是否趋紧仍需独立证明。
- 同一最终错误记录态生成全部子集噪声剖面；finite交叉响应是两个conditional error correlations之差，符号不固定。
- 满Choi补信道Eρ=L(I_B⊗ρ)L†，相对逻辑算子精确*-嵌入、maximal f/BS/Dmax精保持。指定参考态模兼容只可能replacer，不能免费套态保持条件期望。
- 任意显式局部比较态有带dual gap的有限净支付式；全局多方向支付仍缺。

## 内容

- REPORT.zh.md：主控综合报告及主要证明链。
- agents/fusion.md：A，载体补全、uniform32、全j融合与固定pi参考。
- agents/response.md：B，共同flag、多方向finite差、物理BKM加速度、输入与噪声区别。
- agents/anchors.md：C，有限局部信用、Gram支持、less-noisy与代理边界。
- agents/converse.md：D，合法递归、完整块Q证书转移和有效性量词。
- agents/audit.md：E，独立核查与解析范围反例。
- root/gram.md：主控完整相对*-嵌入、maximaldiv与模分类证明。
- prerequisites/Round31.md：上一轮完整报告，含统一15/sqrt k转换证明。
- COMMON.md：初始研究合同；最终报告优先于预研期待。
- KNOWN_GAPS.md：不可作出的推断。
- verification/：一个actual K4身份核对与文档检查，不是扫描/容量证书。

完整旧包已在本次研究中恢复核查，但本交付不声称囊括此前所有历史轮次。原资源任务到R的操作等价归约在此继承，未从头全部审定。所有证明是内部研究材料，尚未经外部同行评审或形式化验证，不主张文献优先权。

运行一次身份检查：

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verification/verify_round32.py

下一轮不应再仅改进单方向或重新猜幂律；应找趋紧的完整Q(K_n)上证书，或证明同一个实际输入/参考下多方向交互与量子浴残余的净支付。
