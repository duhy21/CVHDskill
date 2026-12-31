# CVHDskill

根据结构和轨迹选择 CVHD 参数，检查失败原因并设计一轮可验证的对照。适合反应、扩散、吸附和构象跃迁。通用脚本分析标量序列，具体物理事件需要独立结构判据。

## 使用 Skill

把整个 cvhd-tune 目录复制到用户目录的 .codex/skills/，在新会话中调用 [cvhd-tune](cvhd-tune/SKILL.md)。

- **新体系**　$cvhd-tune 根据材料、势函数和无偏轨迹估算初值，分开列出文献值、换算值和待测项。
- **已有轨迹**　$cvhd-tune 空位迁移后频繁回跳，请结合占位和重置记录判断该调哪个参数，说明如何验证。

[选择对象](cvhd-tune/references/targets.md) · [估算初值](cvhd-tune/references/initialization.md) · [诊断结果](cvhd-tune/references/tuning.md)

## 独立运行脚本

在仓库根目录使用 Python 3.10+，仅需标准库。保留两个脚本在同一目录。输入为包含 `#! FIELDS` 的连续序列，输出为 JSON。

```sh
python cvhd-tune/scripts/profile_cv.py COLVAR --cv displacement --bias metad.bias
python cvhd-tune/scripts/profile_cv.py COLVAR --cv angle_deg --period 360 --origin 180 --stop 30
python cvhd-tune/scripts/profile_cv.py colvar --cv cv --bias mtd.bias --counter mtd.event --saturation 1 --stop 0.94
```

按实际列名和实现替换参数。第二行对相对180°的最短绝对角距统计，30表示偏离参考角30°，不保留方向。第三行仅适用于对应的归一化输出及停止条件。上下界分别使用 `--side upper` 或 `--side lower`，默认上界。两个阈值共用同一方向。比例以采样行数为分母，非均匀采样时不代表时间比例。

## 示例与范围

[单甲烷输入](cvhd-tune/examples/single-ch4/README.md)展示单键和四键对照，需要定制 PLUMED 和匹配力场。[多甲烷历史案例](cvhd-tune/references/calibration.md)提供 audit.py 的输入约束和两条轨迹的汇总。两项使用不同体系和参数。未分发原始轨迹、力场或 PLUMED 源码。

MIT license. Cite the exact version used and report simulation settings and event definitions.
