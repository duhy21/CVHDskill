<a id="zh"></a>

[English](#english) · 中文

# 环境选择与第一组 CVHD 参数

先明确本次研究要提高哪种跃迁的采样效率，以及是否需要恢复物理时间。每个初值标注来源，区分基线测量、源码约束、同体系历史和待验证假设。以下关键词沿用本项目自定义 PLUMED 实现，其他实现先按作用映射。

## 0. 先按体系检索，再估初值

新体系先记录物相、局部配位或键级、反应通道、温压、势函数、体系规模与 CV 公式。以“材料或分子 + 目标过程 + CVHD / collective variable-driven hyperdynamics + bond distortion / transition state / NEB + 势函数名”检索原始论文、补充材料和实现文档。优先同体系同势函数，再找同配位类似物。逐条记录来源链接、表号、单位、原定义及可迁移限制。缺少直接证据时标明类比。不得把孤立分子平衡键长当成表面反应过渡距离。

**三档数据。** 仅有结构时，用目标键在初态的最小镜像距离估计参考尺度，检查优化前后差异。有无偏轨迹时按键型与环境分别校准。有过渡路径时将所有出口投影到实际 CV，校验撤偏点。只有键长时也可以先给 REF 候选，不能据此唯一确定高度、等待时间或动力学安全的截止值。

### 可查证的估算实例

- [Bal 和 Neyts，JCTC 2015](https://doi.org/10.1021/acs.jctc.5b00597) 在表面迁移案例中以平衡段逐键平均长度确定起点，用 cNEB 比较不同出口，选取最早需保护的断键尺度。该例的配对距离为3.0 Å，撤偏尺度为3.3 Å，P=8，等待5 ps，峰高0.005 eV、宽度0.025、间隔1 ps。[作者版，表面迁移参数段](https://medialibrary.uantwerpen.be/oldcontent/container2642/files/jctc15merging.pdf#page=6)。这些数值不能直接移给气相或表面化学反应。
- [PNNL-34731，表1与式1–2](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-34731.pdf) 在分子碎裂研究中区分列表下限、参考尺度与上限，P=6。下表前三列距离来自该报告，最后一列是本项目的条件换算，非报告原参数。

| 键型 | 列表下限 Å | 参考 Å | 上限 Å | 假设上限为目标饱和距离时的 c |
|---|---:|---:|---:|---:|
| C–C | 1.40 | 1.55 | 2.00 | 0.290 |
| C–N | 0.90 | 1.40 | 1.90 | 0.357 |
| C–O | 1.00 | 1.30 | 1.90 | 0.462 |
| C–H | 0.60 | 1.10 | 1.60 | 0.455 |
| O–H | 0.50 | 1.00 | 1.50 | 0.500 |
| N–H | 0.50 | 1.00 | 1.50 | 0.500 |

换算只在固定 REF、单侧相对拉伸、单键主导且目标是匹配饱和距离时成立。令 c=(r_sat−REF)/REF，例如 C–C 为 (2.00−1.55)/1.55≈0.290。不同映射的坡度和偏置力不等价。多个键共同贡献时应直接重算路径上的 G。若各键型所需 c 不同，单一全局 CUTOFF 无法分别满足，先分通道核查，不能简单取平均。

[AMS 官方 CVHD 教程](https://www.scm.com/doc.2026/Tutorials/MolecularDynamicsAndMonteCarlo/CVHD.html) 的 C–C 例子将上限从2.20调至2.10 Å，C–H 使用1.05和1.65 Å。其 Rmin/Rmax 的作用需按公式识别。教程中初态偏高、长期停留零附近、频繁触顶返回和突然越界可作为排查信号。先排除采样过稀、其他通道触发或诱导副反应，再调整对应尺度。

## 1. 推荐运行环境与开跑检查

| 项目 | 首轮建议 | 过去踩过的坑与检查方法 |
|---|---|---|
| 软件和硬件 | 锁定 MD 引擎、PLUMED 内核、定制源码版本、单位、势函数文件与并行设置。先在目标机器短跑，再扩到生产规模 | 文件夹名未必等于运行版本。1029 日志为 LAMMPS 2 Aug 2023 Update 3，启用了 KOKKOS。该组合是案例记录，GPU 不是必要条件。核对实际加载的内核能识别 GLOBALDISTORTION、CVHD 和 METAD 的定制选项 |
| 势函数和边界 | 反应问题先确认势函数覆盖目标成键、断键及竞争通道。扩散问题验证稳定位点和缺陷结构。按研究对象选择周期性、真空层和固定区域 | 检查周期镜像、跨边界距离、重叠和可接近位点。固定盒子由20个分子增至50个，数密度变为2.5倍，不能把碰撞次数变化全归于偏置 |
| 温度和系综 | 新模拟初始化速度，先无偏平衡。检查总温、分组温度、能量和结构的分段均值。按热浴物理位置选择整体或分组控温 | 曾见总温接近目标而气体严重偏冷。先排查速度、自由度、固定原子和重复积分。分组恒温可作诊断，研究热传递时需验证它对动力学的影响。续跑不重新赋速 |
| 时间步和邻居更新 | 用最快自由度决定步长。短跑比较原步长与半步长下的稳定性和结构分布，保持以时间计的输出、沉积和等待间隔 | ReaxFF 案例使用 real 单位、0.05 fs、每步 QEq，邻居每步允许检查。曾遇物种统计影响重建间隔，检查日志的实际设置、QEq 收敛及危险重建。MD 邻居表与 CV 配对列表分开查 |
| 分析与续跑 | 分目录保存输入快照、种子和输出。附带脚本用 Python 3.10+ 标准库。记录原子类型、步号、时间单位、偏置历史与重启边界 | 只读末帧坐标会丢失速度、恒温器或偏置历史。验证重启前后能量、CV、历史和累计量连续，未验证则分段分析 |

**启动验收**　先用平衡构型只算 CV，再做可丢弃的短偏置试跑。覆盖全部局部输入为零、单通道主导、多通道共同畸变、跨周期及饱和构型。检查值和力有限，远离分段点时用有限差分核对导数。过去外部 `x^0.125` 在零点存在导数奇点。本实现可直接传多个局部输入给含零点分支的 CVHD。先检查求导链，再决定是否调整 REF。

## 2. 没有成功轨迹时怎样定初值

**采样基线。** 在目标温度和载荷下取得无偏稳定段。分别按物种、位点和初态统计中位数、四分位距、尾部分位数、相关时间及短暂越界时长。分块比较，若仍有漂移就继续平衡或分态分析。若无偏段仅有初态，用独立路径、受控扫描或已验证的转变样本定位出口。仅凭热振动不能确定过渡态。

| 参数 | 初值的可复算选法 | 首轮检查 |
|---|---|---|
| REF | 对单侧拉伸，可用同类初态键长的稳定段中位数作为候选。压缩或成键先确认激活方向。配位数、位移或构象按各自初态定义零点 | 多峰先分态。排除跨周期伪长键。建模时的几何键长可能与平衡分布不同 |
| REF_MIN / REF_MAX | 在实际构建列表的时刻分别看目标对和非目标对的分布。选择能覆盖目标主体、能排除邻近非目标壳层的区间，列出漏选和误选比例 | 若分布重叠，单一距离窗不足。重建筛选窗与实时偏置截止含义不同，不机械地令 REF_MAX 等于饱和键长 |
| NL_STRIDE | 固定追踪初始配对且只在事件后重建时，可在本实现试0。需捕获新配对时，正更新间隔应短于最短有意义接触时间，试减半看漏检率 | 检查旧配对重新进入及新配对遗漏。候选集合不含新对象时提高更新频率也无效 |
| 局部和全局 P | 先分别确定是否希望单个最大畸变主导。非负 p 范数下，畸变比 q>1、希望广义力比为 K 时，P=1+ln(K)/ln(q)。例如 q=2、K=8 得4，K=128 得8 | N个等幅输入使范数放大 N^(1/P)。改变分子数或 P 后重算全局分布。曾经直接降低 P 并未稳定增加反应 |
| CUTOFF | 对 G 增大至饱和的实现，离线扫描候选 c。候选应高于初态常见波动，且在需要保护的最早出口前已撤偏。对每个出口检查 CV、偏置和力 | 只有初态时，可用初态 G 的高分位数作排除过小 c 的参考。若两区重叠或没有出口证据，标为探索值，不宣称动力学有效 |
| RESET_MAXDIST | 按局部 gᵢ 的短时波动和稳定转变分布选阈值。单通道主导时才考虑与 c 同值作对照 | 多个通道可使 G≥c 而所有 gᵢ 仍低于局部阈值。分别统计两种越界 |
| RESET_TIME / CVHD_RESETTIME | 分别测局部和全局连续越界时长。在短暂返回事件的上尾与稳定产物驻留的下尾之间选等待时间，然后按实际计数步距换算 | 若没有分离区间，先补采或修改事件判据。检查加偏置起始步非零时的计数器初值，不把一次重置当一次反应 |
| SIGMA | 在最终输出 CV 空间估计盆地宽度。可把稳定段标准差的0.5倍和1倍作为两档探索候选，结合盆地间距、局部力和停止沉积边界筛选 | 近零方差时查失敏或饱和，勿设零宽度。归一化实现中若停止边界为 1−4σ，需高于希望沉积的区间。改变 c 后重新估宽 |
| TEMP / BIASFACTOR | TEMP 使用实际目标温度。良温模式选代表性偏置 V* 和希望保留的峰高比例 f，0<f<1，令 γ=1+V*/[RT ln(1/f)]。V* 与 RT 用同一摩尔能量单位 | 用试跑的盆地偏置分布修正。γ 并非时间加速倍数。带重置的轨迹不能直接套用标准良温收敛分布 |
| PACE / HEIGHT | 先按盆地松弛、过渡时长和计算预算选沉积间隔 τ，再取 PACE≈τ/Δt。若希望在 t 内名义新增峰高之和为 B，则 HEIGHT≈Bτ/t。没有先验时可从每峰0.1 RT 的弱偏置试跑，核查峰值力与稳定性 | 该起点仅供探索。沉积高度之和不能代表局部偏置或实际做功。间隔不能保证避开过渡，检查每次沉积位置。历史上把峰高平均分给20套独立偏置未能保持原效果 |

**时间换算。** 若模拟每步检查一次，0.05 fs 下 25 fs 对应 PACE=500，100 fs 对应2000步。步长减半后分别改成1000和4000步才保持物理间隔。若代码按更新调用累计，另计调用间隔。等待时间和采样长度均用积分时间。

**最小输出。** 同步保存步号、局部量、全局 CV、偏置、事件计数、分组温度、构型和独立结构判据。需要分析偏置竞争时加存广义力。首次短跑加密输出，使最短关注事件有多个采样点。1029 每5 fs输出 CV、每25 fs输出结构和键表，100 fs 仅跨4个结构间隔。不能从这些帧断言更短过程的精确先后。

## 3. 首次交付

输出初值表，列出值、单位、来源、关键假设和验收条件。缺少数据时保留待测项并说明采样方法。参阅[无偏样本复算](calibration.md)或进入[结果诊断](tuning.md)。

---

<a id="english"></a>

English · [中文](#zh)

# Environment and initial CVHD parameters

Define the transitions to sample and whether physical time is required. Label each value as a baseline measurement, implementation constraint, previous observation or hypothesis. Keywords here refer to a custom PLUMED build. Map by function in other implementations.

## 0. Research the system before choosing values

Record phase, coordination or bond order, channels, temperature, pressure, force field, system size and CV formula. Search primary articles, supplements and implementation manuals using material, process, CVHD, bond distortion, transition state or NEB and force-field name. Prefer the same system and potential, then similar coordination environments. Record source, table, units, definition and transfer limits. Label analogies explicitly. Isolated equilibrium bond lengths do not establish surface transition distances.

With a structure alone, start from minimum-image distances and compare before and after relaxation. With unbiased trajectories, calibrate by bond type and environment. With pathways, project all exits onto the actual CV and check withdrawal. A bond length can suggest REF but cannot determine height, waiting time or a kinetically safe cutoff.

### Published examples and conversions

- [Bal and Neyts, JCTC 2015](https://doi.org/10.1021/acs.jctc.5b00597) used equilibrium mean lengths and cNEB comparisons across surface migration exits. Their pair cutoff was 3.0 Å, withdrawal scale 3.3 Å, P=8, wait 5 ps, height 0.005 eV, width 0.025 and interval 1 ps. See the [author manuscript](https://medialibrary.uantwerpen.be/oldcontent/container2642/files/jctc15merging.pdf#page=6). Recalibrate for gas or surface chemistry.
- [PNNL-34731, Table 1 and Eqs. 1–2](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-34731.pdf) distinguishes lower list bounds, reference lengths and upper bounds in fragmentation simulations with P=6. The three distances below come from that report. The final column is our conditional conversion.

| Bond | Lower bound Å | Reference Å | Upper bound Å | c if upper bound is the target saturation length |
|---|---:|---:|---:|---:|
| C–C | 1.40 | 1.55 | 2.00 | 0.290 |
| C–N | 0.90 | 1.40 | 1.90 | 0.357 |
| C–O | 1.00 | 1.30 | 1.90 | 0.462 |
| C–H | 0.60 | 1.10 | 1.60 | 0.455 |
| O–H | 0.50 | 1.00 | 1.50 | 0.500 |
| N–H | 0.50 | 1.00 | 1.50 | 0.500 |

For fixed REF, one-sided relative stretch and one dominant bond, match saturation via c=(r_sat−REF)/REF. For C–C, (2.00−1.55)/1.55≈0.290. Slopes and forces need not match. Recompute G along the path when several bonds contribute. If bond types require different c values, one global cutoff cannot satisfy them all. Inspect channels individually before combining them.

The [AMS CVHD tutorial](https://www.scm.com/doc.2026/Tutorials/MolecularDynamicsAndMonteCarlo/CVHD.html) changes the C–C upper bound from 2.20 to 2.10 Å and uses 1.05 and 1.65 Å for C–H. Check the meaning of Rmin/Rmax in the equations. High initial CV, prolonged near-zero values, frequent returns from saturation or abrupt crossings warrant checking sparse output, competing triggers and induced side reactions before adjusting distances.

## 1. Environment and preflight

| Item | First run | Checks from experience |
|---|---|---|
| Software and hardware | Record MD engine, PLUMED kernel, custom source version, units, force field and parallel settings. Run briefly on the intended machine. | Directory names may mislead. Run 1029 logged LAMMPS 2 Aug 2023 Update 3 with KOKKOS. GPU use is optional. Verify GLOBALDISTORTION, CVHD and custom METAD options in the loaded kernel. |
| Potential and boundaries | Confirm reaction and competing channels or stable diffusion sites and defects. Choose periodicity, vacuum and constraints for the system. | Check images, overlaps, accessible sites and boundary distances. Increasing loading from 20 to 50 at fixed volume raises number density 2.5-fold. |
| Temperature and ensemble | Initialize fresh runs and equilibrate without bias. Compare block means of total and subgroup temperatures, energy and structure. Select baths by physical location. | Total temperature once masked cold gas. Check velocities, degrees of freedom, constraints and double integration. Validate heat-transfer effects of separate baths. Preserve restart velocities. |
| Timestep and neighbours | Resolve the fastest modes. Compare baseline and half-step runs at fixed physical output, deposition and wait intervals. | The ReaxFF case used real units, 0.05 fs, QEq every step and neighbour checks allowed every step. Species output can change rebuild timing. Inspect logs, QEq convergence and dangerous builds. Check CV lists separately. |
| Analysis and restart | Separate runs, input snapshots, seeds and histories. The supplied scripts use Python 3.10+ and the standard library. Record types, steps, units and restart boundaries. | Coordinates alone may omit velocities, thermostat state and bias history. Check continuity of energy, CV, history and cumulative quantities. Analyse unverified segments separately. |

Evaluate CVs on equilibrated structures, then perform a disposable short biased run. Test zero inputs, one dominant channel, simultaneous distortion, periodic crossings and saturation. Check finite values and forces, and compare derivatives with finite differences away from branch points. An external `x^0.125` has a singular derivative at zero. This implementation accepts multiple inputs directly with a zero branch. Inspect the derivative chain before changing REF.

## 2. Initial values without successful trajectories

Sample a stationary unbiased segment at the target temperature and loading. Group by species, site and initial state. Estimate medians, interquartile ranges, tails, correlation times and brief crossing durations. If blocks drift, equilibrate longer or separate states. Use independent paths, controlled scans or validated transitions to locate exits. Thermal fluctuations alone cannot identify transition states.

| Parameter | Candidate | First check |
|---|---|---|
| REF | For one-sided stretch try the stable median for equivalent bonds. Confirm activation direction for contraction or formation. Define a suitable origin for coordination, displacement or conformation. | Separate modes and remove periodic artefacts. Initial geometry may differ from equilibrium. |
| REF_MIN / REF_MAX | Inspect desired and undesired distances at list builds. Include the main target population and exclude unrelated shells. Report missed and false inclusions. | Overlap may preclude a distance-only filter. A rebuild window and instantaneous bias boundary serve different functions. |
| NL_STRIDE | Try zero for original pairs updated only after events in this build. For new partners try an interval shorter than the shortest meaningful contact and halve it to assess missed contacts. | Check re-entry and missed new partners. Faster refresh cannot add excluded candidates. |
| Local and global P | For nonnegative p-norms, distortion ratio q>1 and desired generalized force ratio K give P=1+ln(K)/ln(q). At q=2, K=8 gives 4 and K=128 gives 8. | N equal inputs amplify the norm by N^(1/P). Recalculate after changing P or system size. Lowering P alone did not consistently increase reactions. |
| CUTOFF | For saturation with increasing G, scan c above common thermal fluctuations and withdraw before the earliest protected exit. Check bias and force on every path. | High initial quantiles can rule out small c. Label unresolved or overlapping exits exploratory. |
| RESET_MAXDIST | Compare local gᵢ excursions with stable changes. Match c only as a trial when one input dominates. | G can reach c while all local values remain below threshold. Count crossings separately. |
| RESET_TIME / CVHD_RESETTIME | Measure continuous local and global excursions separately. Choose a wait between the upper tail of returns and lower tail of product residence. Convert using actual counter cadence. | If distributions overlap, collect more data or revise event criteria. Check counters at nonzero starts. Resets do not establish reactions. |
| SIGMA | Estimate basin width in output CV space. Try 0.5 and 1 times its stable standard deviation, checking separation, local force and blocking. | Investigate near-zero variance. Never use zero width. Where the stop boundary is 1−4σ, keep it above the intended deposition region. Re-estimate after changing c. |
| TEMP / BIASFACTOR | Use the physical target T. With representative bias V* and retained fraction 0<f<1, choose γ=1+V*/[RT ln(1/f)] in consistent molar units. | Refine from pilot biases. γ is not a time multiplier. Resets limit equilibrium well-tempered interpretations. |
| PACE / HEIGHT | Choose interval τ from relaxation, crossing times and budget. PACE≈τ/Δt. For nominal total heights B over t, HEIGHT≈Bτ/t. Without prior data, try weak hills of 0.1 RT and inspect peak forces. | Exploratory only. Summed heights cannot determine work or local bias. Check actual deposit locations. Sharing height across 20 independent biases failed to preserve performance. |

**Time conversion.** With checks every 0.05 fs, 25 fs gives PACE=500 and 100 fs gives 2000 steps. Halving the timestep gives 1000 and 4000 steps. Account for update-call cadence where relevant. Use integration time.

**Minimum output.** Align steps, local and global CVs, bias, counters, subgroup temperatures, structures and independent event evidence. Save generalized forces for competition. Resolve each short event with multiple samples. In 1029, CVs were saved every 5 fs and structural data every 25 fs. A 100 fs interval spans only four structural intervals.

## 3. First report

List values, units, sources, assumptions and acceptance checks. Identify missing measurements and how to collect them. See the [baseline calculation](calibration.md) and [diagnostics](tuning.md).
