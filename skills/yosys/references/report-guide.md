# Yosys 综合报告解读与诊断指南 (Report Guide)

学会看懂 Yosys 输出的每一项指标与告警，是判断综合是否成功、面积/时序是否异常、RTL 是否存在隐性硬件 bug 的关键。

---

## 1. 标准输出报告示例（Nangate45 `acc_pipe` 实测）

以下是 `assets/asic-ys/sample_report/stat.txt` 的真实输出：

```text
=== acc_pipe ===

        +----------Local Count, excluding submodules.
        |        +-Local Area, excluding submodules.
        |        | 
      251        - wires
      331        - wire bits
       11        - public wires
       74        - public wire bits
        7        - ports
       37        - port bits
      257  434.378 cells
        3    3.192   AND2_X1
        3     3.99   AND3_X1
       37   39.368   AOI21_X1
        3    4.788   AOI221_X1
        2     2.66   AOI22_X1
       38   202.16   DFFR_X1
       14    7.448   INV_X1
       43   34.314   NAND2_X1
        5     5.32   NAND3_X1
        2     2.66   NAND4_X1
       27   21.546   NOR2_X1
        6    6.384   NOR3_X1
        2     2.66   NOR4_X1
       15    15.96   OAI21_X1
        1    1.596   OAI221_X1
        6   12.768   OAI222_X1
        8    10.64   OAI22_X1
       19   20.216   OR2_X1
       15    23.94   XNOR2_X1
        8   12.768   XOR2_X1

   Chip area for module '\acc_pipe': 434.378000
     of which used for sequential elements: 202.160000 (46.54%)
```

### 字段逐项解析

| 字段 | 含义 | 如何判断正常/异常 |
|---|---|---|
| `wires` / `wire bits` | 内部连线（含综合生成的临时网表线）数量及总比特位宽 | 若比 RTL 预期大几个数量级，通常意味着未映射到 SRAM 的大数组被展平为寄存器 |
| `public wires` / `bits` | RTL 中声明的具名信号（端口、`reg`/`wire`）及位宽 | 可用来核对关键总线是否被优化掉 |
| `ports` / `port bits` | 模块端口个数与总输入输出 bit 数 | 若输出端口为 0 或小于预期，说明逻辑被裁掉或选错 `-top` |
| `cells` | 该模块实例化的单元总数（第一列数量，第二列为 `.lib` 面积） | 正常 ASIC 综合后应全部为标准单元名（如 `NAND2_X1`），**不应出现 `$` 或 `$_` 开头的 Yosys 内部单元**（除非故意保留黑盒或未映射子模块） |
| `Chip area for module` | 按 `.lib` 中每个 cell 的 `area` 属性求和得到的总面积（单位通常为 $\mu\text{m}^2$） | 若未加 `-liberty` 参数，此处不会显示面积，只显示单元计数 |
| `sequential elements` | 时序单元（触发器/锁存器）总面积及占比 | 一般控制/流水线逻辑在 25%–65% 之间；若高达 90%+ 且出现大量 `DFF*`，检查是否把大存储器综合成了寄存器阵 |
| `Local Count, excluding submodules` | **重要陷阱**：若未执行 `flatten`，顶层统计**不含子模块内部单元**，只把子模块实例记作 1 个 cell（例如 `$paramod$...\sat_clamp`）。需要总面积时应先 `flatten`，或使用 `stat -hierarchy -liberty ...` | 建议 ASIC 流程默认在 `proc` 前或后 `flatten`，或使用 `-hierarchy` |

---

## 2. 机器学习可读报告：`stat -json`

脚本中使用：

```text
tee -o build/stat.json stat -json -liberty <lib>
```

生成的 `stat.json` 包含 `modules`（分模块统计）与 `design`（全设计汇总）：
- `design.area`：总面积
- `design.sequential_area`：时序单元面积
- `design.num_cells`：总单元数
- `design.num_cells_by_type`：每种 cell 的精确数量字典
- `design.num_memories`：若大于 0，说明尚有未映射/未降级的 `$mem` 单元

可直接用 `scripts/parse_report.py --stat-json build/stat.json --log build/synth.log` 生成诊断摘要，脚本会自动校验：
1. 是否残留 `$*` / `$_*` 未映射单元（同时排除用户子模块/`$paramod$`）；
2. 是否存在锁存器（`DLH_*`, `DLL_*`, `$dlatch`, `$_DLATCH_*`）；
3. `check` 是否为 `0 problems`；
4. ABC 是否放宽了 `-D` 时序目标。

---

## 3. 健康检查报告：`check`

在两个关键位置运行 `check`：

1. **映射前（`memory; opt` 后）**：`check -nolatches`
   - 捕获未意图锁存器（`always` 块缺 `else` 或 `case` 未写全导致推断出 `$dlatch`）。若设计确实需要显式锁存器，可在 RTL 上标 `(* always_latch *)` 或去掉 `-nolatches`。
2. **映射后（`opt_clean -purge` 后）**：`check -mapped -assert`
   - 检查 5 类致命问题，发现任意一项即退出报错：
     - **Combinatorial loops**（组合逻辑环路）
     - **Conflicting drivers**（多驱动冲突，如两个 `always` 对同一信号赋值）
     - **Undriven wires**（悬空输入/未驱动连线，常见于信号拼写错误或端口未连）
     - **Unmapped internal cells**（`-mapped` 模式下检查是否还留有 `$` / `$_` 单元）

---

## 4. 逻辑级数与时序估算：`ltp` 与 `abc` 日志

### 4.1 为什么 `ltp -noff` 要在 `dfflibmap` **之前** 运行？

实测 Nangate45 发现：当使用 `read_liberty -lib` 导入标准单元库并在 `dfflibmap` 后再运行 `ltp`，由于 `DFFR_X1` 在 Yosys 视角下是外部黑盒模块，Yosys 的图遍历可能把 `Q -> 组合逻辑 -> D -> CK/RN` 误判为环路并打印大量 `Warning: Detected loop at ...`。

因此在 `techmap; opt` 之后、`dfflibmap` 之前运行：

```text
ltp -noff
```

此时触发器仍为 Yosys 已知的内部类型（`$_DFF_*` / `$dff`），`-noff` 会准确在触发器边界截断，给出真实的**预映射最长组合逻辑级数**（例如 `Longest topological path in acc_pipe (length=21)`）。

### 4.2 如何看 `abc -liberty <lib> -D <ps>` 日志

- **`ABC RESULTS: ... cells: N`**：ABC 映射出的组合逻辑单元分布（不会包含 `dfflibmap` 映射的触发器，除非加了 `-dff`）。
- **`ABC: Warning: Relaxing user-specified delay target from X to Y.`**：说明指定的 `-D` 周期（单位 **ps**，如 `1000` = 1ns = 1GHz）比当前组合路径最快能达到的延迟更紧，ABC 自动放宽并继续按最小延迟映射。
- **注意**：Yosys + ABC 的 `-D` 仅做无互连线负载的逻辑映射估算，**不替代 OpenSTA 的带 SDC/寄生参数的静态时序分析（STA）**。如果安装了 `opensta`，可在 Yosys 中配合 `opensta` 或在下游 PnR 阶段做真实签核。

---

## 5. 常见报告异常速查表

| 报告现象 | 根因排查 | 修复方向 |
|---|---|---|
| `Chip area: 0.000` 或 `cells: 0` | 顶层输出悬空/常量，被 `opt` 全部优化掉；或未用 `hierarchy -top <top>` 指定正确顶层 | 检查模块端口连接、`hierarchy -check -top <top>` |
| 面积突然暴增 + 大量 `DFF*` | 大容量 RAM/ROM 被 `memory_map` 展成了寄存器阵列 | 若流向后续 PnR，应例化目标工艺的 SRAM macro 并标记为 blackbox |
| 出现 `DLH_X1` / `DLL_X1` | 组合 `always` 块未覆盖所有分支导致推断锁存器 | 补全默认赋值 / `default` 分支，并用 `check -nolatches` 把关 |
| `dfflibmap` 输出 `unmapped dff/dlatch cell: $_DFF_...` | 正常提示库里没有某种极少见触发器变体；**但若设计实际用到了该变体**，最终 `stat` 会残留 `$_DFF_*` 并导致 `check -mapped` 失败 | 先跑 `dfflegalize` 将触发器转换为目标库支持的复位/使能极性组合 |
| `Warning: Wire ... is used but has no driver` | RTL 信号未赋值或端口拼写错误（Verilog 隐式 wire 陷阱） | 在 RTL 顶部加 `` `default_nettype none `` 或用 Verible lint 检查 |

---

## 6. Nangate45 参考单元面积速查（`NangateOpenCellLibrary_typical.lib`）

可用于快速心算门数（1 GE ≈ `NAND2_X1` = `0.798`）：

| 单元 | 用途 | 面积 |
|---|---|---|
| `INV_X1` | 反相器 | `0.532` |
| `NAND2_X1` / `NOR2_X1` | 二输入与非/或非门 | `0.798` |
| `AND2_X1` / `OR2_X1` | 二输入与/或门 | `1.064` |
| `AOI21_X1` / `OAI21_X1` | 复合逻辑门 | `1.064` |
| `XOR2_X1` / `XNOR2_X1` | 异或/同或门 | `1.596` |
| `MUX2_X1` | 二选一多路器 | `1.862` |
| `DFF_X1` | 边沿触发器（无复位） | `4.522` |
| `DFFR_X1` / `DFFS_X1` | 带异步复位/置位触发器 | `5.320` |
| `DLH_X1` / `DLL_X1` | 高/低电平锁存器 | `2.660` |
