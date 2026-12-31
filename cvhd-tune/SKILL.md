---
name: cvhd-tune
description: Set up collective variable-driven hyperdynamics (CVHD), research initial values from structures, bond lengths and pathways, and tune parameters from simulation results. Diagnose rare or spurious transitions, recrossing, bias growth, CV saturation, reset behavior and competing channels. Recommend parameter directions and controlled comparisons for chemical reactions, diffusion, adsorption and structural changes. Use for CVHD, not standalone metadynamics or unconditional recovery of physical time.
---

# CVHD 调参工作流

使用用户的语言。保留用户选择的偏置框架。默认只分析，明确要求编辑时才备份并修改指定输入，核对重复参数与标签。

## 按任务取用资料

先识别研究目标、偏置对象和独立事件判据。缺少这些信息时参照[对象与过程](references/targets.md)。用户只问一个参数时直接解释其定义、单位、作用方向和适用条件。

| 任务 | 读取 | 交付 |
|---|---|---|
| 新体系、环境检查或初值估算 | [初始化](references/initialization.md) | 带来源、单位和待测项的初值表 |
| 运行异常、事件太少、过度加速、比较轨迹 | [诊断表](references/tuning.md) | 观测、替代解释、优先对照、验收与撤回条件 |
| 速率或时间恢复 | [诊断表末节](references/tuning.md#动力学与时间恢复) | 说明哪些阶段有验证，哪些仅能报告积分时间 |
| 指定 C–H 与四键对照 | [单甲烷输入](examples/single-ch4/README.md) | 说明候选对、温控与输出限制 |
| 复查 CH₄/Ni 实验 | [历史案例](references/calibration.md) | 对齐实验条件和统计口径 |

## 分析约定

1. 从实际日志核对版本、步长、单位、加载的内核、温控、种子、偏置激活和重启时间。输入与日志冲突时标明差异。确认 CV 公式、作用方向、导数、沉积与重置规则后再对应关键词。
2. 有结构数据时按时间对齐结构、CV、偏置和力。只有标量时限定结论为采样行为。给出最小缺失证据和提取方式。
3. 每轮优先选择一个可验证的改动，解释当前值、方向、幅度、计算依据和风险。联动必须说明依赖。证据不足可建议保持原值。区分文献值、实际观测、离线估算和未验证假设。

## 脚本入口

从 Skill 根目录运行 Python 3.10+。对带 `#! FIELDS` 的文件使用 `python scripts/profile_cv.py FILE --cv FIELD`。可选参数见 `--help`。每个标量单独统计，联合事件按实现另算。其他格式先明确字段及单位。仅在符合案例输入约束时使用 `scripts/audit.py`。
