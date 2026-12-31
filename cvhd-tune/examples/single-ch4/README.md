# 单个甲烷在 Ni/YSZ 上的 C–H 拉伸

来自用户提供的单甲烷分享示例。保留结构、LAMMPS 输入、四键 PLUMED 文件和控制文件。启动脚本移除了集群个人路径。新增单键对照。示例用于展示输入组织方式，未附生产结果。

## 运行条件

需支持 REAXFF、QEq 和 fix plumed 的 LAMMPS，并实际加载包含 GLOBALDISTORTION、CVHD 以及支持 CVHD_RESETTIME、event 的定制 METAD 的 PLUMED 内核。仅安装标准 PLUMED 不足。本地测试读入9,659个原子、完成两步无偏积分后，所用 PLUMED 2.8 内核未识别 GLOBALDISTORTION。尚未验证完整加偏置运行。

同目录须有匹配的 ffield.reax.CHONZrNiY，类型映射为 C H Zr Y O Ni。原始文件 SHA-256 为 9bf41b3dbcd9cb2d921dfb9b09946393d4063f776953ad8deaabbcdb860d188c。校验值按原始字节计算。力场来源与再分发条款需单独确认。

## 两种对照分别在空白工作目录运行

将整个示例复制到两个独立目录。默认 in.cvhd_single_ch4 读取 cvhd-plumed.dat，C1 与 H2–5 构成四个候选对。单键对照只在第二个目录将主输入的 plumedfile 参数改为 cvhd-single-bond.dat，偏置候选仅 C1–H2。每次只加载一份。指定键退出筛选后不会自动选择另一根键。其余氢仍参与真实相互作用。单键试验须另查键表 ID 1 和 2，不能仅凭碳缺氢判定指定键已断。

在所选副本目录运行 CPU 命令 `lmp -in in.cvhd_single_ch4`，或在 Bash 中运行 `bash run.sh`。可通过 LMP 指定程序路径。GPU 示例为 `LMP=lmp_kokkos_cuda_mpi bash run.sh -k on g 1 t 1 -sf kk -pk kokkos newton on neigh half comm no`，仅适用对应构建。多进程时按集群调度要求直接启动 LAMMPS。

## 参数与诊断

- 初始数据含速度。甲烷组使用 NVE 积分和 Langevin 热浴，基底组使用 NVT。五原子瞬时温度波动大，应比较时间分布和阻尼敏感性。初始组成员固定，脱离的 H 仍受原组热浴作用。检查其对能量传递的影响。
- 0.1 fs 步长下，无偏2 ps，生产100 ps。PACE=400 对应40 fs，HEIGHT=0.4 对应名义10 kcal/mol/ps。1000 K、γ=8.2 对应 ΔT=7200 K。两种等待各100 fs。SIGMA=0.035 对应停止沉积边界0.86。单键主导饱和约1.705 Å。四键同幅时每键约1.609 Å即可共同饱和。两个设置的实际推动强度可能不同。
- CV 每5 fs输出，键表和轨迹每200 fs输出，可能遗漏短暂断键。需要解析100 fs内的回跳时，在短试跑中同步将 bonds 和 dump 的间隔缩至100步即10 fs，再核对采样敏感性。mtd.event 仅统计历史重置。LAMMPS restart 文件本身不能证明偏置状态连续。
- 从 Skill 根目录执行 `python scripts/audit.py RUN --dt-fs 0.1 --sigma 0.035`，RUN 指向结果副本。保留默认温度文件名、dump_1000.lammpstrj 及匹配时间步。统计全部 H，核对过渡附近 H 的去向。详细选择见[对象指南](../../references/targets.md)。
