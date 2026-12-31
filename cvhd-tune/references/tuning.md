<a id="zh"></a>

[English](#english) · 中文

# 根据模拟结果调整 CVHD 参数

箭头表示数值变化。下列步幅是初次试探的工程建议，未经跨体系标定。先核实本地实现的单位和方向。只采用与已观测症状及核查条件同时吻合的行。

## 先定位限制

先按[对象与过程](targets.md)确认独立事件。在相同积分时间窗内比较，列出暴露量和机会数。检查密度、温度和初态差异。先用相同初态做对照，再更换种子。统计单位是独立轨迹，不能把相邻帧当成独立重复。

1. 排除数值异常、温控失衡、缺少相遇和输出过稀。按早期、后期及重置区间检查。若两组观察时间不同，先截取共同窗口。
2. 对齐跃迁前、过渡区和产物区的结构与广义力。仅比较同尺度坐标的力份额，排除总力接近零的帧。用 Fᵣ=Fₛ ∂s/∂r 判断单个通道的推动方向。多通道贡献需相加。正广义力不必然推动目标过程。
3. 区分达到停止沉积条件的采样帧、实际错过的沉积步、饱和帧及重置事件。用沉积计划与实际历史核对，不从帧比例推算跳过的峰数。多通道按源码的任一触发或联合触发逐帧计算，不相加各列比例。
4. 若初态与多个出口在同一 CV 上严重重叠，标明参数可调范围的限制。优先补充独立指标；改变偏置框架需与用户确认。

## 调参表

| 模拟结果 | 必须核查的证据 | 优先微调及原因 | 撤回或换方向的信号 |
|---|---|---|---|
| 温度分组失衡、能量突跳、NaN | 对比无偏积分、梯度、单位、时间步、邻居表 | 冻结调参，先检查零点导数和积分稳定性。必要时减半步长做短对照并保持物理沉积间隔 | 无偏也异常时处理模型或积分 |
| 目标事件少，几乎没有接触或可跃迁初态 | 有效机会数和暴露时间 | 保持偏置，增加独立初态或采样时长 | 改密度、压力或边界需单列新条件 |
| 有机会且结构在变，CV 长期为零 | 检查配对、单位、方向、截断及导数 | 单侧拉伸定义下，参考值过高才将 REF 下调至基线分布附近。压缩型若在 r<REF 激活则方向相反 | 热噪声主导或初态已大幅激活 |
| 平衡波动频繁激活 | 目标与非目标盆地的 CV 分布 | 单侧拉伸可略升 REF，压缩可略降。先离线重算映射 | 真实前驱构型同时失去灵敏度 |
| 初期偏置增长慢，允许沉积且有有效梯度 | 统计真实沉积、盆地内梯度和重置次数 | HEIGHT ↑10% 或 PACE ↓约10%，二选一 | 非目标通道增多或过渡期间沉积 |
| 初期正常，后期高斯高度明显衰减 | 同一盆地内看实际 hill 高度，排除频繁清空和机会减少 | 良温模式下将 BIASFACTOR−1 ↑10%，减缓衰减 | 偏置延伸至过渡区或出现新副反应 |
| 非目标事件、异常远处反应或过强激发增加 | 对照无偏路径和事件前局部力 | HEIGHT ↓10% 或 PACE ↑10–25%。若只在大畸变末端异常，另试较早撤偏 | 目标事件同步减少且选择性无改善，检查 CV 是否能区分通道 |
| 力在很小的 CV 区间剧烈反转 | 检查采样分辨率、单个峰宽及数值噪声 | 窄峰造成时 SIGMA ↑约10%，使局部梯度更平滑 | 峰尾进入过渡区或停止沉积范围扩大 |
| 相邻盆地被宽峰覆盖 | 比较峰宽、盆地间距和过渡区残余偏置 | SIGMA ↓约10%，缩小峰的覆盖 | 峰值力增大，出现强烈振荡 |
| 未到反应前驱就饱和，多次返回 | 用独立结构指标定位饱和点，区分其他通道触发 | 若增大 CUTOFF 会延后饱和，可 ↑约5% 做路径探索 | 过渡区受力、远端伪事件增加 |
| 偏置持续进入过渡区 | 对齐成功跃迁前后偏置与梯度 | 若增大 CUTOFF 会延迟撤偏，则将 CUTOFF ↓约5%，检查是否需要更早停止沉积 | 盆地内大量提前饱和，回到原值复查映射 |
| 单个通道长期占据偏置 | 在有效机会内比较各通道绝对广义力占比，剔除总力近零帧 | 仅在有多个非负输入的竞争层降低 P（组内调局部、组间调全局），其余层保持。先重算分布 | 许多小波动叠加触发全局饱和 |
| 众多小波动累积触发饱和 | 比较最大局部值和全局值，核对通道数量 | 在小波动累积的层级提高 P，使该层范数接近最大值 | 作用集中于少数无关对象 |
| 短暂越界反复清空历史 | 对比短暂越界持续时间与稳定产物驻留 | 若连续越界触发重置，优先延长对应等待时间约20%。局部列表用 RESET_TIME，全局历史用 CVHD_RESETTIME | 确认转变后仍长时间锁定 |
| 稳定产物后局部列表迟迟不更新 | 区分从未越阈与越阈持续不足 | 前者在增大型触发定义下略降 RESET_MAXDIST，后者缩短 RESET_TIME。全局等待另查 | 反应物盆地内误删有效配对 |
| 新配对漏计、旧配对反复重入 | 按重建时刻核查候选距离与真实配对 | 距离窗漏短配对则 REF_MIN ↓，漏长配对则 REF_MAX ↑，错误纳入则反向。刷新确实滞后才缩短正的 NL_STRIDE | 清单跳变引发假事件。先核实 0 是否关闭周期刷新 |

## 定量推算

- 名义沉积率 R₀=HEIGHT/(PACE × Δt)。例如 Δt=0.05 fs，HEIGHT=1 kcal/mol，PACE 500→450，R₀ 从 40 升至 44.44 kcal/mol/ps。比较实际沉积时计入衰减、暂停和重置。PACE 还改变过渡期间沉积的机会。
- 良温高斯高度 h=HEIGHT exp[−V/(kBT(γ−1))]，摩尔能量使用气体常数 R。γ=8 时按上表试探得到 γ′=1+1.1×7=8.7。保持真实温度不变。单峰最大斜率为 h exp(−1/2)/SIGMA，原子力还取决于 CV 梯度和其他峰。
- 若 g=max(0,(r−REF)/REF)，单键主导时 r_sat≈REF(1+CUTOFF)。增大 REF 同时推迟激活与饱和。对配位数、角度、位移或周期变量重新推导，不能沿用该换算。
- 等待步数乘实际检查间隔得到时间，先核对源码按积分步还是更新调用计数。若实现以 CV≥1−4 SIGMA 暂停沉积，改变 SIGMA 会同时移动暂停边界。暂停沉积仍可能有历史偏置力。
- 在历史构型上重算新阈值、导数与越界比例只检验映射。新轨迹中的路径、历史和速率需要实跑验证。

## 动力学与时间恢复

核对所有相关出口的偏置与力、过渡期间的沉积、时钟起点、更新频率、历史清空和重启连续性。用无偏参照检验驻留时间分布及通道分支，分阶段报告。若只有 CV 和累计加速量，无法据此验证真实动力学。多套偏置的平均加速因子不可直接相加或相乘。

检查偏置时钟起点。本项目 MetaD.cpp 的平均加速量以绝对 getStep() 为分母。预平衡后才启用偏置时，累计区间可能与分母不一致。应检查激活首步、局部 reset_wait 初值、历史清空与重启状态，不能直接用打印平均值乘生产时长恢复物理时间。

---

<a id="english"></a>

English · [中文](#zh)

# Tuning CVHD from simulation outcomes

Arrows indicate numerical changes. The increments are exploratory engineering choices without cross-system validation. Verify units, sign and keyword semantics in your build. Apply a row only when its evidence matches the observed symptom.

## Locate the limitation

Define independent events using [targets and processes](targets.md). Match integration windows and report exposure and opportunities. Check density, temperature and initial state. Use matched starts for a controlled comparison, then vary seeds. Independent trajectories are the statistical units.

1. Exclude numerical instability, poor thermal control, insufficient encounters and sparse output. Compare early, late and between-reset intervals. Truncate unequal runs to a common window.
2. Align structures and generalized forces before, during and after transitions. Compare force fractions only on commensurate coordinates, excluding frames with negligible total force. For one channel use Fᵣ=Fₛ ∂s/∂r. Sum contributions across channels. Positive generalized force need not promote the target process.
3. Separate frames satisfying the deposition boundary, missed deposition attempts, saturated frames and resets. Compare scheduled and recorded deposits. Evaluate joint conditions frame by frame according to the implementation.
4. If the initial basin and exits overlap strongly on the CV, explain the limits of tuning and request independent evidence. Confirm redesign with the user.

## Diagnostic table

| Observation | Evidence to inspect | First trial | Reconsider when |
|---|---|---|---|
| Temperature imbalance, energy jumps or NaNs | Unbiased integration, gradients, units, timestep and neighbours | Pause tuning. Check zero derivatives and stability. Try half the timestep at fixed physical intervals. | Unbiased runs also fail. Check the underlying model or integrator. |
| Few events and few opportunities | Encounter counts and exposure | Keep bias fixed. Add independent starts or sampling time. | Density, pressure or boundaries change. Treat as a new condition. |
| Structures change but CV stays zero | Pairs, units, direction, cutoff and derivatives | Lower an excessive REF for one-sided stretch. Reverse for contraction activated at r<REF. | Thermal noise dominates or the initial state is already strongly active. |
| Thermal motion repeatedly activates CV | Target and competing basin distributions | Raise REF slightly for stretch or lower it for contraction. Remap offline first. | Genuine precursors lose sensitivity. |
| Slow initial growth despite permitted deposition and useful gradients | Actual deposits, basin gradients and resets | Raise HEIGHT 10% or lower PACE about 10%. Change one. | Side events increase or deposition overlaps transitions. |
| Late hill heights decay after normal growth | Compare actual heights in the same basin, excluding resets and reduced exposure | In well-tempered mode increase BIASFACTOR−1 by 10%. | Bias reaches transition regions or creates competing events. |
| Unwanted events, distant reactions or excessive excitation | Unbiased paths and local forces before loss | Lower HEIGHT 10% or raise PACE 10–25%. Test earlier withdrawal separately for large-distortion failures. | Target events also decline without better selectivity. Check channel resolution. |
| Force reverses over a narrow interval | Sampling resolution, peak width and noise | If sharp hills are responsible, raise SIGMA about 10%. | Tails reach exits or the blocked region expands. |
| Wide hills span adjacent basins | Width, separation and residual bias | Lower SIGMA about 10%. | Peak forces or oscillations increase. |
| Saturation precedes precursors with frequent returns | Independent structural markers and other triggers | If larger CUTOFF delays saturation, test a 5% increase for exploration. | Transition forces or distant artefacts increase. |
| Bias persists into the transition | Bias and gradients around confirmed events | If larger CUTOFF delays withdrawal, lower it about 5%. Check deposition timing. | Frequent early saturation in the basin calls for remapping. |
| One channel dominates | Force shares during opportunities, excluding near-zero totals | Reduce P only at the competing nonnegative multi-input level. Recompute global values. | Many small fluctuations cause saturation. |
| Small fluctuations accumulate | Maximum local versus global values and channel count | Raise P at the affected level to approach a maximum. | Force concentrates on irrelevant objects. |
| Brief crossings repeatedly erase history | Crossing durations versus product residence | For continuous triggers raise the relevant wait about 20%. RESET_TIME governs local lists, CVHD_RESETTIME global history. | Confirmed transitions remain locked. |
| Local list remains stale after conversion | Distinguish absent from short crossings | For upward triggers lower RESET_MAXDIST slightly if never reached, or shorten RESET_TIME for insufficient duration. Check global waiting separately. | Reactant pairs disappear prematurely. |
| New pairs missed or old pairs re-enter | Candidate distances and actual pairs at rebuilds | Lower REF_MIN for missing short pairs or raise REF_MAX for long ones. Reverse for false inclusions. Shorten positive NL_STRIDE only for delayed refresh. | List changes trigger false events. Verify what zero means. |

## Quantitative checks

- Nominal rate R₀=HEIGHT/(PACE × Δt). With Δt=0.05 fs and HEIGHT=1 kcal/mol, changing PACE from 500 to 450 raises R₀ from 40 to 44.44 kcal/mol/ps. Account for tempering, blocking, resets and deposition during transitions.
- Well-tempered height h=HEIGHT exp[−V/(kBT(γ−1))]. Use R for molar energies. At fixed temperature, increasing γ−1 by 10% from γ=8 gives γ′=1+1.1×7=8.7. Maximum slope of one hill is h exp(−1/2)/SIGMA. Atomic forces also depend on gradients and other hills.
- For g=max(0,(r−REF)/REF) with one dominant bond, r_sat≈REF(1+CUTOFF). Increasing REF delays activation and saturation. Re-derive for coordination, angles, displacement and periodic variables.
- Convert wait counts using the actual counting interval. Check whether integration steps or update calls are counted. If deposition stops at CV≥1−4 SIGMA, changing SIGMA also moves this boundary. Earlier hills may still exert forces.
- Offline remapping tests thresholds and derivatives on existing configurations only. New pathways, histories and rates require new runs.

## Kinetics and time recovery

Check bias and forces at all relevant exits, deposition during crossings, clock origin, updates, resets and restart continuity. Compare residence distributions and branching against unbiased references by stage. CVs and cumulative acceleration alone cannot validate physical kinetics. Do not add or multiply mean acceleration factors from separate biases.

In this project's MetaD.cpp, mean acceleration uses absolute getStep() as the denominator. If bias starts after equilibration, the denominator and accumulation interval may disagree. Inspect activation, initial reset_wait, clearing and restart state before converting production time.
