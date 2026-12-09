---

name: yosys
description: Set up Yosys RTL synthesis environments, run ASIC/generic/FPGA synthesis flows, generate and interpret synthesis reports (area, cell counts, latches, topological depth, check diagnostics), perform equivalence checking, and query the full Yosys 0.71 official documentation knowledge base. Make sure to use this skill whenever the user mentions Yosys, RTL synthesis, Liberty (.lib) mapping, ABC, dfflibmap, read_slang/read_verilog, .ys or Tcl synthesis scripts, gate-level netlist export, synthesis area/timing report analysis, equiv_* equivalence checking, or looking up Yosys commands and RTLIL internal cells.
---

# Yosys Synthesis & Knowledge Base

快速搭建可运行的 Yosys RTL 综合环境（ASIC 标准单元 / 通用 RTL / 等价性检查），自动输出并解读综合报告，并提供可分级检索的 Yosys 0.71 官方文档全量知识库。

**Scope**: Yosys 0.71+（含 `yosys-abc`、`read_slang`、Tcl），面向任意标准单元 Liberty (`.lib`) 与通用/FPGA 综合（文中实测样例采用 Nangate45 作为参考测试库）。

## Start here

| 场景                                  | 直接执行 / 查阅                                                                     |
| ------------------------------------- | ----------------------------------------------------------------------------------- |
| 检查本机 Yosys 与库环境               | `python3 <skill>/scripts/check_env.py --lib <path.lib>`                             |
| 搭建 ASIC 综合（`.ys` + Python/Make） | `python3 <skill>/scripts/scaffold.py asic-ys <dir>`                                 |
| 搭建 ASIC 综合（Tcl / `yosys -c`）    | `python3 <skill>/scripts/scaffold.py asic-tcl <dir>`                                |
| 搭建通用 SystemVerilog/Verilog 综合   | `python3 <skill>/scripts/scaffold.py generic-rtl <dir>`                             |
| 搭建 RTL/网表等价性检查（`equiv_*`）  | `python3 <skill>/scripts/scaffold.py equiv-check <dir>`                             |
| 解析日志与 `stat.json` 生成诊断报告   | `python3 <skill>/scripts/parse_report.py --stat-json <stat.json> --log <synth.log>` |
| 学习如何解读与排查综合报告            | 读 `references/report-guide.md` 与 `assets/asic-ys/sample_report/`                  |
| 了解 ASIC 流程细节与 Tcl/路径坑点     | 读 `references/asic-synthesis-flow.md`                                              |
| 分级查阅 Yosys 710 页官方文档         | 从 Tier 1 入口 `references/docs/INDEX.md` 开始                                      |

---

## 5-Minute ASIC Synthesis Path

> 还没有 nangate45 库文件？用 **nangate45 skill**（`skills/nangate45/`）：从
> OpenROAD-flow-scripts 稀疏克隆获取 `NangateOpenCellLibrary_typical.lib` 等
> 后端资源，并用 OpenRAM 生成 SRAM 宏单元——获取命令与 yosys 集成示例都在该 skill。

```bash
# 1. 验证环境与 Liberty 库
python3 <skill>/scripts/check_env.py --strict --lib /path/to/cells.lib

# 2. 脚手架生成可运行综合工程（默认带 Nangate45 与 acc_pipe 示例）
python3 <skill>/scripts/scaffold.py asic-ys my_synth
cd my_synth

# 3. 运行综合并自动生成报告 (build/stat.txt, build/stat.json, build/summary.md)
python3 run.py
# 自定义 RTL / 顶层 / 库 / 时钟周期 (ps)：
python3 run.py --top my_top --rtl rtl/a.v rtl/b.v --lib /path/to/cells.lib --delay-ps 1200
```

---

## Standard ASIC Synthesis Flow (`.ys` & Why Order Matters)

以下标准 Pass 顺序已在 Nangate45 上完整验证，**不要随意调换顺序**：

```text
read_liberty -lib <lib>            # 先加载标准单元定义与黑盒接口
read_verilog / read_slang          # 读入 RTL（SystemVerilog 优先用 read_slang --top <top>）
hierarchy -check -top <top>        # 展开参数化子模块并检查缺失模块
flatten                            # 展平层次以便跨模块优化与端到端深度统计（需保留层次则省略）
proc; opt; fsm; opt; memory; opt   # 进程/FSM/存储器降级与常规优化
check -nolatches                   # 映射前拦截意外推断的锁存器（此时信号名最清晰）
techmap; opt                       # 粗粒度单元 ($add/$mux/$alu) 转为精细门级 ($_)
ltp -noff                          # 在 dfflibmap 前统计组合逻辑深度（避免黑盒 FF 误报环路）
dfflibmap -liberty <lib>           # 映射触发器到标准单元
abc -liberty <lib> [-dont_use ...] -D <ps>  # 组合逻辑优化与标准单元映射（-D 单位为 ps）
hilomap -hicell ... -locell ...    # 常量 1/0 映射到 TIEHI/TIELO 单元
setundef -zero                     # 消除未定态 x
opt_clean -purge                   # 彻底清理悬空线与无用单元
check -mapped -assert              # 强校验：0 环路、0 多驱动、0 悬空、0 未映射内部单元
tee -o build/stat.txt  stat -liberty <lib>
tee -o build/stat.json stat -json -liberty <lib>
write_verilog -noattr -noexpr build/<top>_synth.v
write_json build/<top>_synth.json
```

**关键易错点：**

1. **`.ys` 不展开环境变量**（如 `$LIB`）：请使用 `run.py` / `Makefile` 渲染模板，或改用 `asic-tcl`。
2. **Tcl (`yosys -c`) 非 ASCII 路径与 `proc` 冲突**：必须在 `.tcl` 首行写 `encoding system utf-8`（防止中文路径乱码），且必须写 **`yosys proc`**（`proc` 为 Tcl 内置关键字，`yosys -import` 不会覆盖它；同理注意 `cd`/`eval`/`exec`/`read`/`trace`）。
3. **等价性检查含异步复位触发器**：在 `equiv_make` 之前务必对 gold 与 gate 都执行 `async2sync`（或 `clk2fflogic`），否则 `equiv_simple` 会因缺少异步 FF 的 SAT 模型报错。

---

## Reading Yosys Synthesis Reports (Quick Checklist)

详细逐字段讲解与 Nangate45 示例见 `references/report-guide.md`。拿到综合输出后，按以下 4 步快速审查：

1. **映射完整性与电路健康（最重要）**：
   - `check -mapped` 必须报告 `Found and reported 0 problems.`。
   - `stat` 中所有 cell 应为目标库单元；若残留 `$` 或 `$_` 开头的单元（且不是用户子模块/`$paramod$`），说明映射漏掉（常见于库缺少某种复位/使能极性的触发器，需先 `dfflegalize`）。
   - 检查是否出现 `DLH_*` / `DLL_*` / `$dlatch`（意外锁存器）。
2. **面积与资源结构（`stat -liberty` / `stat.json`）**：
   - 关注 `Chip area`、`sequential elements` 面积占比（典型控制/流水线约 25%–65%）、以及 `num_memories`（若内存未映射成 SRAM macro 而被展平，会导致 `DFF*` 暴增）。
   - 未执行 `flatten` 时，顶层 `stat` 只显示 `Local Count, excluding submodules`——查看全芯片面积需用 `flatten` 或 `stat -hierarchy -liberty`。
3. **逻辑深度与 ABC 时序（`ltp -noff` + `abc` 日志）**：
   - `ltp -noff`（映射前）反映组合关键路径逻辑级数。
   - 若日志出现 `ABC: Warning: Relaxing user-specified delay target`，说明 `-D <ps>` 过紧，ABC 已自动放宽至能达到的最快路径；Yosys 不做带寄生/SDC 的签核 STA，后续应交给 OpenSTA。
4. **运行 `parse_report.py` 自动化汇总**：
   - `python3 <skill>/scripts/parse_report.py --stat-json build/stat.json --log build/synth.log --out build/summary.md` 直接输出 `PASS/WARN/FAIL`、面积拆解、异常单元与告警聚类。

---

## Tiered Knowledge Base (官方文档分级检索)

官方 710 页手册（_YosysHQ Yosys 0.71-dev_）已全量转录并按三层结构索引在 `references/docs/`。**禁止一次性整文件读取大章节**，按以下三级路径按需精确查阅：

1. **Tier 1 — 总索引**：先读 [`references/docs/INDEX.md`](references/docs/INDEX.md)，定位所属板块或任务路由表。
2. **Tier 2 — 分类目录**：
   - 命令字母索引（310 条命令）：[`references/docs/commands/INDEX.md`](references/docs/commands/INDEX.md)
   - 内部单元索引（254 个 `$*`/`$_*` 单元）：[`references/docs/cells/INDEX.md`](references/docs/cells/INDEX.md)
   - 用户与内核指南目录（Ch. 1–8）：[`references/docs/guide/INDEX.md`](references/docs/guide/INDEX.md)
3. **Tier 3 — 精准定位正文**：根据 Tier 2 中的文件名与页码/标题锚点，使用 `grep`/`rg` 或指定 `StartLine`/`EndLine` 局部读取目标章节（如 `commands/05-passes-techmap.md` 中的 `abc`、`dfflibmap`）。

---

## Templates (`assets/`) & Scripts (`scripts/`)

| 资产 / 脚本               | 说明                                                                       |
| ------------------------- | -------------------------------------------------------------------------- |
| `assets/asic-ys/`         | `.ys` 原生模板 + `acc_pipe.v` + `run.py`/`Makefile` + `sample_report/`     |
| `assets/asic-tcl/`        | Tcl 流程模板（含 UTF-8 与 `yosys proc` 修复）                              |
| `assets/generic-rtl/`     | SystemVerilog (`read_slang`) + `synth` 无库通用综合模板                    |
| `assets/equiv-check/`     | `equiv_make` / `async2sync` / `equiv_simple` / `equiv_status -assert` 模板 |
| `scripts/check_env.py`    | 环境与 Liberty 文件校验（支持 `--json`、`--strict`、`--lib`）              |
| `scripts/scaffold.py`     | 一键复制工程模板到新目录（支持 `--list`、`--force`、`--lib`）              |
| `scripts/parse_report.py` | 解析 `stat.json` + `synth.log` 生成诊断摘要                                |

**Non-negotiable rules:**

- 不要直接修改 `assets/` 内的模板，应使用 `scaffold.py` 复制后在目标工程目录运行与修改。
- 不要仅看 `yosys` 返回码 0 就判定综合通过——必须检查 `check -mapped`、`stat` 中无意外 `$`/`$_` 单元与锁存器。
- 汇报综合结果时，只引用真实运行产生的 `stat.txt`/`stat.json`/`synth.log` 中的数值，不估算或编造面积与门数。
