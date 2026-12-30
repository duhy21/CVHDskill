# CVHDskill

A Codex skill for diagnosing collective variable-driven hyperdynamics (CVHD) in LAMMPS/ReaxFF with custom PLUMED actions. The worked example tracks methane dehydrogenation near nickel.

## 使用方法

将本仓库的 cvhd-tune 文件夹复制到用户目录下的 .codex/skills/，在新会话中输入

> $cvhd-tune 对比两轮 CH₄/Ni 模拟，区分近表面和远处缺氢，给出一组有计算依据的参数对照。只分析，不改文件。

也可在仓库根目录独立运行分析脚本。Python 3.10 及以上，无第三方运行依赖。

```sh
python cvhd-tune/scripts/audit.py RUN_DIRECTORY --dt-fs 0.05 --sigma 0.015
```

Replace the two example values with the actual timestep and Gaussian width. See [input assumptions and output fields](cvhd-tune/SKILL.md) before running. The script reads colvar, bonds_1000.reaxc and dumpreaxc_1000.lammpstrj from the same directory. It prints JSON without editing the run. Carbon keys are atom IDs. Convert steps to production ps by subtracting the production start step and multiplying by dt_fs/1000.

[Calibration notes](cvhd-tune/references/calibration.md) document the parameter equations, an unsuccessful independent-bias trial and two 50-molecule comparisons. The examples are exploratory. Raw trajectories, force fields and custom PLUMED sources are not distributed. The skill cannot validate a kinetic clock from event counts.

MIT license. For reproducibility cite the exact Git commit used with your simulation inputs and software versions.
