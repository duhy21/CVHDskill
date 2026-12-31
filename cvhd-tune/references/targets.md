<a id="zh"></a>

[English](#english) · 中文

# 先区分偏置对象和物理过程

先回答两个问题。要让哪几个自由度获得偏置？要用什么独立证据确认过程完成？先确定对象范围，再确定机制。单分子有多根键，多个分子也可以只指定一根键。原子组的笛卡尔积可能包含跨分子的错误配对，先列出实际候选对。

## 选择对象

| 目标 | 建立 CV 和初值 | 判断与调整 |
|---|---|---|
| 指定单键 | 仅指定两个 ID，按该键无偏分布估 REF，用出口路径估截止 | 跟踪该对键级与产物驻留。若其他键先断，查能量转移及通道竞争。单个非负输入的 p 范数等于自身，调 P 不能增强该键 |
| 单分子任一等价键 | 一个中心和候选邻居构成局部范数，整组输入一个 CV | 检查每根键贡献及最先断裂者。只调局部 P 才会改变组内竞争。仅一个 gd 时外层 P 无分配作用 |
| 多分子同类键 | 按原子归属建多个局部量，再按研究目标聚合。分别统计各分子的活跃时间与反应机会 | 局部 P 决定组内竞争，全局 P 决定组间竞争。先离线重算全局分布及共同饱和比例。不要按分子数直接倍增或均分 HEIGHT |
| 异类键、协同或连续过程 | 按化学环境分别标定基线与出口，检查量纲。沿候选路径同时查看各分量 | 最大畸变不能证明多个动作协同发生。若一个通道掩盖其他通道，先分开诊断。固定原始配对无法自动发现交换后的新键 |

**算例。** 对 N 根同幅拉伸键，局部 g=N^(1/p)(r−REF)/REF。只有一个局部量时，饱和距离为 REF(1+c/N^(1/p))。用[单甲烷示例](../examples/single-ch4/README.md)的 p=8、c=0.55、REF=1.10 Å，N=1 和4分别得到1.705和1.609 Å。一般构型按每根键的实际伸长计算。拆分独立历史会改变沉积与重置，需另行验证。

## 选择物理过程

| 过程 | 独立判据及基线 | 根据失败现象选择方向 |
|---|---|---|
| 断键、成键或交换 | 用反应物与产物配位、键级和驻留识别。成键先确认压缩方向有效及新对可进入列表 | 拉伸已发生但迅速复合，核查过渡处受力和受体构型。压缩过程不能直接沿用拉伸 REF 方向。恒定零导数优先检查定义 |
| 表面或晶格扩散 | 用占位、邻居拓扑或相对位移描述初态。去除整体漂移，按连续展开轨迹检测跳迁。用热振动幅度和不同迁移路径定位边界 | 若振动触发假跳迁，检查参考系与驻留窗。若真实到达新位点却仍追踪初始位点，检查参考更新。不能把仅重建配对当成位移原点已更新 |
| 吸附与脱附 | 同时观察到表面的法向距离、局部配位和驻留。校验表面移动、跨周期与上下两个界面 | 入射少先按暴露时间比较。频繁反弹先查位点和朝向。若偏置本身改变入射或脱附概率，单列评估 |
| 构象或结构转变 | 按二面角、局部配位或序参量识别初末盆地，用另一指标交叉核查 | 周期角用最短圆周差。跨越 ±π 不一定发生转变。若多个结构投影重合，先验证坐标分辨能力 |
| 扩散后反应 | 建立相遇、驻留、化学转变和返回的时间线。分别统计相遇次数和相遇后转化概率 | 相遇充足而转化少，再查反应坐标。远离目标处副反应增多时先降低沉积强度或检查撤偏范围。只偏置化学坐标不能默认恢复扩散时间 |

**扩散例。** 设位点 A 和 B 相距2.5 Å。沿最小能量路径投影到相对位移，假定两个出口的鞍点投影分别为1.0和1.3 Å，初态热波动上尾为0.3 Å。若实现以位移直接触发饱和，可试在0.3与1.0 Å间扫描并验证两个出口的偏置及导数。若输入是归一化量，先通过映射换算。以上是假设数据，不能直接写入本例的无量纲 CUTOFF。当前示例仅实现 C–H 拉伸，不提供通用扩散输入。

## 定义可比较的事件

- 预先指定进入、退出和最短驻留判据，用两套合理阈值复核敏感性。将首次越界、确认跃迁、返回和末帧状态分列。末端驻留不足记为未决，长时间缺帧不能当成连续驻留。
- 对指定键报告目标对，对多键同时报告独立对象数和总事件数。扩散按粒子暴露时间统计跳迁和回跳，保留方向信息。吸附和耦合反应按入射或接触机会计算转化比例，零机会时比例未定义。
- 路径探索、提高采样效率和恢复物理动力学有不同的验收标准。报告目标通道和竞争通道，不能以单一事件总数替代。

---

<a id="english"></a>

English · [中文](#zh)

# Choosing the biased object and physical process

Identify which degrees of freedom receive bias and which independent observations confirm an event. A single molecule can contain several eligible bonds. A system with many molecules can have just one selected pair. Enumerate actual candidate pairs to detect unintended cross-molecule combinations.

## Objects

| Target | Construction and initialization | Diagnosis |
|---|---|---|
| One bond | Specify two IDs. Estimate REF from unbiased lengths and the cutoff from an exit path. | Track pair bond order and product residence. If another bond breaks first, check energy transfer and competition. The p-norm of one nonnegative scalar equals that scalar for every p. |
| Any equivalent bond in one molecule | Aggregate the central atom and candidate neighbours into one local norm. | Inspect individual contributions and the first bond lost. Only local P changes competition when the outer norm has one input. |
| Similar bonds across molecules | Define local groups by ownership and aggregate according to the objective. Record opportunities and active times per molecule. | Local P controls within-group competition and global P controls between-group competition. Recompute the global distribution and simultaneous saturation. Avoid scaling HEIGHT directly by molecule count. |
| Mixed, concerted or sequential channels | Calibrate each environment and check dimensions. Inspect all components along candidate paths. | A maximum alone cannot establish concerted motion. Diagnose masked channels separately. Fixed original pairs cannot discover new partners after exchange. |

For N equally stretched bonds, g=N^(1/p)(r−REF)/REF. With one local input, saturation occurs at REF(1+c/N^(1/p)). The [methane example](../examples/single-ch4/README.md) uses p=8, c=0.55 and REF=1.10 Å, giving 1.705 Å for one bond and 1.609 Å for four. For unequal lengths use the actual stretches. Independent histories change deposition and reset behaviour and require separate validation.

## Processes

| Process | Baseline and independent evidence | What to check |
|---|---|---|
| Breaking, formation or exchange | Use coordination, bond order and residence. Confirm that contraction activates the CV and new pairs are eligible. | On recombination inspect transition-region forces and acceptor geometry. Recheck REF direction for contraction. A vanishing derivative calls for checking the formula first. |
| Surface or lattice diffusion | Use site occupancy, neighbourhood or relative displacement. Remove drift, unwrap trajectories and compare vibrational amplitudes to several paths. | Check reference frame and residence criteria for false hops. If the original site remains active after arrival, check reference updates. Rebuilding a pair list need not move the displacement origin. |
| Adsorption or desorption | Track surface-normal distance, coordination and residence, accounting for surface motion, periodicity and both interfaces. | Normalize rare arrivals by exposure. For rebounds inspect site and orientation. Assess bias effects on arrival and departure separately. |
| Conformational or structural change | Identify basins by dihedrals, coordination or order parameters. Cross-check with another observable. | Use shortest angular differences across ±π. Check whether different structures project onto the same CV. |
| Reaction after diffusion | Align encounters, residence, conversion and returns. Separate encounter counts from conversion per encounter. | With enough encounters inspect the reaction coordinate. For distant side reactions reduce deposition or inspect withdrawal. A chemical bias alone does not establish a diffusion clock. |

**Illustrative diffusion case.** Suppose two sites are 2.5 Å apart, saddle projections along two exits are 1.0 and 1.3 Å and the upper thermal tail reaches 0.3 Å. For direct displacement saturation, scan between 0.3 and 1.0 Å and check bias and derivatives at both exits. Convert through the actual mapping for a normalized CV. These hypothetical distances cannot be inserted as dimensionless cutoffs. The supplied inputs cover C–H stretching only.

## Comparable events

- Predefine entry, exit and minimum residence. Repeat with a second reasonable threshold set. Separate first crossing, confirmed transition, return and endpoint state. Mark insufficient follow-up as unresolved. Missing frames cannot establish continuity.
- Report selected pairs or distinct objects alongside total events. For diffusion normalize hops and returns by particle exposure and retain direction. For adsorption and coupled reactions use incident or contact opportunities. Conversion is undefined with zero opportunities.
- Evaluate pathway discovery, sampling efficiency and physical kinetics separately. Report competing as well as desired channels.
