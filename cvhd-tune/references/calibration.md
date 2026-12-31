<a id="zh"></a>

[English](#english) · 中文

# 多甲烷 CH₄/Ni 实验记录

以下数据用于复核特定实现。另有[单甲烷输入示例](../examples/single-ch4/README.md)，其步长、温控和沉积设置不同。

## 1029 无偏基线

本实现对原始配对取 x=max(0,(r−REF)/REF)，先按分子再对全体系取八范数，得到 G。令 u=min(G/CUTOFF,1)，输出 CV=[1−cos(πu²)]/2。局部越界控制配对列表，全局饱和控制偏置重置。

1029 的初始几何 C–H 约1.14 Å。取无偏时间 [10,20) ps，按输入配对和周期最小镜像算400帧 × 50分子 × 4键。80,000条距离的中位数为1.09974 Å，1%和99%分位为0.99599和1.20827 Å。故 REF=1.10 Å 有热平衡依据。分位数只描述原配对，不能直接决定列表窗，更不能代表转变阈值。样本相关，不能当成80,000次独立实验。

用全部原配对、两层 P=8 重算 G，中位数0.12675，99%分位0.16933。取历史候选 c=0.55，饱和约1.705 Å，输出 CV 标准差约0.00626。历史 SIGMA=0.015 比这个尺度更大，需结合沉积位置和跃迁区检查。该回算没有用未来的断键帧来定义平衡键长。

## 早期试验

- 两条100 ps试验均取 HEIGHT=1、CUTOFF=0.60。PACE 从250变为500时，名义沉积率从80降到40 kcal/mol/ps，末帧缺氢数分别为11和6。快沉积试验中4个分子在远离基底处开始持续缺失原始配对。氢交换使原配对缺失与全部H计数可能不同。
- 20个分子各用一套 HEIGHT=0.025 的独立偏置，在一条100 ps轨迹中未观察到缺氢。保持总峰高不能保持单个通道的偏置历史。

## 200 ps 对照

50个分子，1000 K，无偏20 ps，步长0.05 fs。REF=1.10 Å，配对窗0.8–1.75 Å，NL_STRIDE=0，两个等待均为2000步。HEIGHT=1 kcal/mol，PACE=500，SIGMA=0.015，BIASFACTOR=8。按键表输出阈值0.300统计全部H。

| 运行 | CUTOFF 与 RESET_MAXDIST | 曾缺氢 | 末帧缺氢 | 末帧无氢 | 重置 | 饱和帧 % | 停止沉积条件帧 % |
|---|---:|---:|---:|---:|---:|---:|---:|
|1025|0.60|18|9|6|30|2.00|2.88|
|1029|0.55|15|7|4|29|2.70|5.11|

在末帧缺氢对象中，首次缺氢时距 Ni 不超过3.0、3.5、4.0 Å 的数量依次为1025组的6、6、7和1029组的6、7、7。首次缺氢时距基底超过7 Å 的分别有2和0个。中间距离保留未分类。每组仅一条轨迹，无法断言最优。

## 脚本适用范围

在 Skill 根目录运行 `python scripts/audit.py RUN --dt-fs 0.05 --sigma 0.015`，按实际输入替换数值。

- 单套全局 CVHD，colvar 含绝对时间 time（fs）、cv、mtd.bias、mtd.event，生产期连续且均匀采样。
- bonds_1000.reaxc 首帧完整，末步与 colvar 一致。固定类型1为碳、2为氢、3–6为基底、6为Ni，所有碳初始属于甲烷。
- 正交三向周期盒，轨迹使用 dumpreaxc_1000.lammpstrj 或 dump_1000.lammpstrj 其中之一。前五列为 id type x y z，坐标单位 Å，事件步须精确匹配。

JSON 以碳原子 ID 为键。first 为首次缺氢步，since 为保持至末帧的最后一段缺氢起步，恢复后为 null。两者均为绝对步号。距离按最小镜像计算。该脚本不确认指定键、受氢原子、驻留或催化机制。

---

<a id="english"></a>

English · [中文](#zh)

# Multi-methane CH₄/Ni case study

These results concern one custom implementation. The [single-methane example](../examples/single-ch4/README.md) uses different integration, thermostat and deposition settings.

## Unbiased baseline for run 1029

For each original pair use x=max(0,(r−REF)/REF). Take the eighth norm within each molecule and then across molecules to obtain G. Set u=min(G/CUTOFF,1) and CV=[1−cos(πu²)]/2. Local crossings govern pair lists. Global saturation governs bias resets.

Initial C–H lengths were about 1.14 Å. Minimum-image distances over [10,20) ps gave 400 frames × 50 molecules × 4 bonds. The median of 80,000 correlated distances was 1.09974 Å, supporting REF=1.10 Å. The 1st and 99th percentiles were 0.99599 and 1.20827 Å. These describe original pairs only and cannot determine the list window or transition boundary alone.

With both powers set to 8, median G was 0.12675 and its 99th percentile 0.16933. At c=0.55 the single-bond saturation length was about 1.705 Å. The output CV standard deviation was about 0.00626. Historical SIGMA=0.015 exceeded that scale, so inspect deposition sites and transition regions. No subsequent dissociation frames entered this baseline.

## Pilot runs

- Two 100 ps runs with HEIGHT=1 and CUTOFF=0.60 used PACE=250 and 500. Nominal rates were 80 and 40 kcal/mol/ps and endpoint H deficits involved 11 and 6 carbons. In the faster run four molecules began sustained loss of original partners far from the solid. Exchange can separate this measure from total H counts.
- In one 100 ps trial with 20 independent biases of HEIGHT=0.025, no H deficit was observed. Matching summed heights did not preserve individual histories.

## Comparison over 200 ps

50 molecules at 1000 K, 20 ps equilibration, 0.05 fs timestep, REF=1.10 Å, list window 0.8–1.75 Å, NL_STRIDE=0 and waits of 2000 steps. HEIGHT=1 kcal/mol, PACE=500, SIGMA=0.015 and BIASFACTOR=8. Count all H with the reported bond-order threshold of 0.300.

| Run | CUTOFF and RESET_MAXDIST | Ever deficient | End deficient | End zero H | Resets | Saturated frames % | Deposition boundary reached % |
|---|---:|---:|---:|---:|---:|---:|---:|
|1025|0.60|18|9|6|30|2.00|2.88|
|1029|0.55|15|7|4|29|2.70|5.11|

Among endpoint-deficient carbons, first loss within 3.0, 3.5 and 4.0 Å of Ni involved 6, 6 and 7 carbons in 1025 versus 6, 7 and 7 in 1029. First loss more than 7 Å from the solid occurred for two and zero, respectively. Leave intermediate distances unclassified. One trajectory per condition cannot establish optimality.

## Analysis requirements

From the skill directory run `python scripts/audit.py RUN --dt-fs 0.05 --sigma 0.015`, substituting actual values.

- One global CVHD, uniformly sampled continuous production, and colvar columns time (absolute fs), cv, mtd.bias and mtd.event.
- A complete first frame in bonds_1000.reaxc and final step matching colvar. Fixed types 1 C, 2 H, 3–6 solid, 6 Ni. All carbon starts in methane.
- One orthogonal fully periodic trajectory, dumpreaxc_1000.lammpstrj or dump_1000.lammpstrj. The first five fields are id type x y z in Å. Match event steps exactly.

JSON keys are carbon IDs. first and since are absolute steps for the first deficit and start of the final uninterrupted deficit. A recovered carbon has null since. Distances use the minimum image. The script does not establish specific bond identity, H acceptors, residence or catalysis.
