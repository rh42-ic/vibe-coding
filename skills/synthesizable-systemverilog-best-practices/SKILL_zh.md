---
name: synthesizable-systemverilog-best-practices
description: "编写可综合、现代化且结构化的 SystemVerilog RTL 代码的最佳实践。当用户要求编写新的 Verilog RTL 模块、重构或审查现有 SystemVerilog RTL 时，触发此技能。注意：编写验证代码（如 testbench）时，此技能**不适用**。"
---

# 可综合的 SystemVerilog 最佳实践

本技能旨在推行一种现代化、高度抽象且结构化的 SystemVerilog RTL 编码风格。
它明确摒弃过时的 Verilog-2001 习惯，转而利用先进的 SystemVerilog 特性，编写出优雅、高内聚且自文档化的硬件代码。

在编写或审查 RTL 时，优先遵循以下原则。

## 1. 现代 SystemVerilog

## 1.1 结构化开发，架构先行

在编写核心逻辑之前，采用自顶向下的方法：

1. **先设计 `package`（包）和 `interface`（接口）。**
2. **搭建主模块原型**，确立其架构边界。
3. **测试与编码并行**：
   1. **填充逻辑**（控制通路、数据通路、状态机）。
   2. **编写并发断言（`assert property`）**。
   3. **冒烟测试**：针对子模块快速搭建轻量级测试环境，通常使用简单的 testbench。
4. **集成测试**：使用 UVM / cocotb 等现代验证方法学进行完备验证。

## 1.2 编写优雅的可综合 SystemVerilog

**澄清一个常见误解**：

- **误区**：Verilog 才是可综合的硬件描述语言（HDL），而 SystemVerilog 严格来说是一种验证语言。
- **事实**：Verilog 和 SystemVerilog 都是为硬件设计（HDL）与 RTL 验证双重目的而设计的混合语言。
  SystemVerilog 是 Verilog 合法且自然的演进与继任者。事实上，SystemVerilog 规范的早期版本几乎完全专注于改进可综合的 RTL 设计结构；先进的验证特性是在后来的修订版中才逐步引入的。

在确保 100% 可综合的前提下，我们应最大化代码的抽象程度。你可能听说过一些遗留的编码规范，要求端口使用 `_i` 和 `_o` 后缀，寄存器输出使用 `_q` 后缀。忘掉这些丑陋的“补丁”吧——它们只是早期 Verilog 缺乏表现力时代的产物。

1. 信号声明无需指明其物理实现方式；物理实现应由过程块（procedural block）决定。
2. 多位宽类型、数据结构和枚举常量应在声明信号之前先定义，多用 `typedef`。
3. 信号声明和类型定义的目的是尽可能准确地反映其语义；命名、前缀和后缀都应服务于这一目标。
4. 使用打包数据结构（packed data structure）和接口（interface）来捆绑信号，减少散落的零碎连线。
5. 控制子模块规模：除非有充分理由，禁止创建超过 1,000 行的模块。
6. 控制子模块的端口数量，善用接口和结构体（`struct`）来精简端口列表。
7. 专注于语义正确性，将空格与对齐等格式问题交给自动化 Lint 和格式化工具处理。

## 1.3 硬件思维与参数化

### 1.3.1 可综合 SystemVerilog **不是**命令式编程

这并非 SystemVerilog 独有的特性——从 Verilog 诞生起，硬件描述语言就与命令式编程相去甚远。
硬件描述语言更接近“函数式 + 声明式”风格。许多软件工程中的好习惯，直接照搬到硬件设计中反而会适得其反。

相比于软件领域中严格的 “Don't Hardcode”、“Don't Repeat Yourself (DRY)”、“Avoid Magic Numbers” 等教条，可综合 RTL 开发并不存在绝对的禁忌，一切应结合实际电路场景进行权衡。

### 1.3.2 恰到好处的参数化

与软件编程语言不同，硬件描述语言在综合阶段就会展开成确定性的实体电路。其参数化通常有两种思路：

- **加法**：生成式展开。利用生成语法让代码在综合时按需展开。HDL 中的 `for` 循环有诸多限制，必须在综合前能够静态完全展开。
- **减法**：剪枝。直接按最大规格描述完整电路，通过将部分输入固定为常数、舍弃部分输出，让综合器在逻辑优化阶段自动裁剪冗余电路。

两种做法并无绝对优劣，实际工程中往往结合使用，目标是以**最佳的可读性**完成参数化。

更详细的参数化语法，请参见第 2.7 节。

### 1.3.3 强内聚

一种常见的反模式是把软件思维带入硬件，试图“一次处理一个数组”（Struct of Arrays，SoA）。
这在软件开发中确实有性能收益——能够有效提高 cache line 命中率并利于向量化。
但在 HDL 中，这却是一种反模式。它唯一的收益或许只是让软件仿真稍微快一点点——几乎没有实际意义。
在 HDL 中，这种写法没有任何性能或面积优势，最终综合出的电路拓扑完全相同；而在多处反复编写 `for` 循环，只会带来可读性的灾难。

```systemverilog
// 反模式：将 `for` 循环散落在各个 `always` 块中
// DON'T do this
logic      [NUM_CH-1:0][CNT_W-1:0] beat_cnt;
ch_state_t [NUM_CH-1:0]            ch_state;

always_ff @(posedge clk) begin
    for (int k = 0; k < NUM_CH; k++) begin
        beat_cnt[k] ...
    end
end

always_comb begin
    for (int k = 0; k < NUM_CH; k++) begin
        if (ch_state[k].last)
            ...
    end
end
```

硬件是空间并行（Spatial Parallelism）的。按通道/单元把信号与逻辑包在一起（Array of Structs，AoS / Lane-based）才是正确的模式。

正模式：强调逻辑内聚，在子模块（submodule）或 `generate` 块中完成内聚的功能：

```systemverilog
ch_state_t [NUM_CH-1:0] ch_state; // 外部暴露信号

for (genvar k = 0; k < NUM_CH; k++) begin : g_ch

    cnt_t      beat_cnt;  // 内部局部信号，无需暴露
    ch_state_t cur_state;

    assign cur_state = ch_state[k];

    always_ff @(posedge clk) begin
        beat_cnt ...
    end

    always_comb begin
        if (cur_state.last)
            ...
    end
end
```

## 1.4 可读性优先

HDL 有其自身的可读性评判标准。一些在 Verilog 时代就被反复强调的纪律依然非常重要：

- 编写状态机时，采用“三段式状态机”。
- 不要在一个 `always_ff` 块中处理过多不相关的触发器。
- 不要写出 `if` 或三目运算符的嵌套地狱；如果条件分支确实很多，可以考虑使用 `case ({...}) inside` 来表达它们的组合。
- 如果组合逻辑较为复杂，不要试图塞进单个表达式中，应拆出有意义的中间逻辑，多声明中间变量或函数。

SystemVerilog 新语法下的新规范：

- 不要写出深嵌套索引：
  ```systemverilog
  always_ff @(posedge clk)
      rd_data <= mem_bank[bank_sel[req_id]][entry_idx]; // 🙅‍♂️ 不要写这种 [] 嵌套地狱

  // 无硬件代价，起一个自文档化的中间信号名
  assign target_bank = bank_sel[req_id];
  always_ff @(posedge clk)
      rd_data <= mem_bank[target_bank][entry_idx];
  ```
- 在 `generate for` 中先做预处理，避免满屏 `[]`：
  ```systemverilog
  for (genvar i = 0; i < NUM_PORTS; i++) begin : g_port
      // 提前提取干净的本地参数
      localparam int BUS_ID = ID_TABLE[i];

      // 多声明这类中间信号，提高可读性
      // 在 HDL 中，多一次 assign 没有硬件代价
      port_state_t cur_state;
      assign cur_state = port_state[i];

      // 干净的引用
      assign req_valid = cur_state.valid;
      assign req_is_wr = cur_state.is_write;
      ...
  end
  ```

### 1.4.1 短小精悍的模块

在 Verilog 时代，受限于语法能力，很难写出既短小精悍又兼具高可读性的代码——如果模块拆分得太细，代码中就会充斥着大量的端口声明与连线。

到了 SystemVerilog 时代，`package`、`struct`、`interface` 等特性的补齐，使模块的集成与互连变得更加轻松，代码的信息密度也显著提升。
此时就应当重视控制模块规模。原则很简单——控制代码行数的目的是提升可读性，而非教条式的硬性指标：

- 单个子模块的逻辑行数不宜过大，应及时拆分子模块和函数。
- 同一逻辑若存在多种写法，应优先选择简洁直观的表达，避免在一行内堆砌过多逻辑。
- 善用 `interface` 和 `struct packed` 等语法，消除机械重复的信号声明。

### 1.4.2 停止滥用 `for`

SystemVerilog 在验证代码中会大量使用 `for` 循环；但在编写可综合 RTL 时，通常只使用 `generate for`，很少在 `always` 过程块中直接使用 `for`。

- 在硬件描述语言中，`for` 循环会被展开成实体电路，其循环次数必须在综合阶段确定。从这个角度看，所有 `for` 循环本质上都可以手动展开，因此 `for` 仅在以下两种场景有使用价值：
  - 逻辑重复次数由 `parameter` 参数控制。
  - 逻辑重复次数较大，手动展开会严重影响可读性。
- 单个 `always` 块难以承载复杂的重复电路。重复电路往往由大量信号声明、触发器和组合逻辑共同构成，此时应使用 `generate for`，而不是在 `always` 块中硬写 `for`。
- SystemVerilog 更强大的位运算以及向量/流操作符，进一步降低了简单逻辑使用 `for` 的必要性。
- 电路中大量复用的基础单元（cell）通常存在专用的电路级优化，一般应调用标准 RTL 库（如 DesignWare、ChipWare 等）或直接使用宏单元（macro cell）。
- 在硬件描述语言中滥用 `for` 不仅会降低可读性，还会给后端流程带来额外负担。

遇到重复逻辑时，可按以下原则判断是否使用 `for`：

- 复杂且内聚性强 → 拆分为子 `module`
- 复杂且外部连线多 → 使用 `generate for`
- 经典通用电路 → 调用标准 RTL 库
- 简单逻辑，重复次数多或随参数变化 → 使用过程 `for`，并优先封装在 `function` 中
- 简单逻辑，重复次数确定且较少 → 直接手动展开

## 1.5 注释规范

高质量的注释应当补充代码背后的意图，而不是逐行翻译代码。核心原则包括以下四点：

1. **代码即注释**：避免为每个信号或过程块添加显而易见的冗余注释。
   优先通过精确的命名和合理的数据结构让代码“自文档化”。
   注释应留给解释复杂算法、特殊的设计权衡或高层架构意图。
2. **模块头注释**：每个 `module` 都必须包含头部注释，清晰说明模块的整体功能、设计意图和使用约束。
3. **端口与参数注释**：所有 `parameter` 和 `port` 声明都必须附带简洁注释，说明其用途、有效范围或协议关联。
4. **逻辑分区**：内部逻辑应合理分区，并为每个分区添加醒目的分隔符和标题，以提高代码的可读性和结构性。

## 2. 语法

### 2.1 结构示例

```systemverilog
// Header
// 模块说明：介绍模块功能、设计意图与约束条件

module dma_ctrl import dma_pkg::*; #(
    // 类型参数说明：定义与用途
    type data_t = logic [7:0],
    // 参数说明：定义、用途与取值范围
    parameter data_t INIT_VAL = DEFAULT_INIT_VAL, // 可直接使用 dma_pkg 中的参数
    // 结构选择参数化：为兼容 Verilog 例化，使用向量存储字符串
    // "IMPL_ONE" : 实现 1 说明
    // "IMPL_TWO" : 实现 2 说明
    parameter bit [255:0] IMPL_MODE = "IMPL_ONE"
) (
    // 信号组 0：时钟与复位
    input   logic               clk      ,  // 若存在协议标准名（如 aclk），优先使用标准名
    input   logic               rst_n    ,  // 若存在协议标准名（如 aresetn），优先使用标准名

    // 信号组说明
    input   logic               req_en   ,  // 信号详细说明
    output  data_t              data_out ,  // 信号说明

    // interface 说明
    // bus_if 的例化 parameter 约束（如有）
    bus_if.subordinate_mp       cfg_bus     // 信号说明
);

// ============================ Define ============================
// 定义区域：存放宏定义、localparam、typedef 三类定义

// ============================ Declare ============================
// 信号声明区域：信号按其服务的功能分组

// ============================ Functions ============================
// 函数定义区域（如存在）
// function automatic data_t calc_next_val(...);

// ============================ 分区 A ============================
// 按功能逻辑组织分区

// ============================ 分区 B ============================

// ============================ 断言 ============================
// 添加用于仿真调试与形式验证的断言

endmodule
```

### 2.2 类型定义、声明与过程块

传统 Verilog 缺乏类型抽象，大量使用裸 `wire [W-1:0]` 的代码可读性差且难以维护。

- **`logic` 类型**：所有标准信号一律使用 `logic`。仅在遇到三态总线或多驱动信号时，才少量使用 `wire`。禁止使用 `reg`。
- **过程块**：SystemVerilog 新增了专用的过程块关键字，应按语义明确区分：
  - `always_comb`：用于组合逻辑。
  - `always_ff`：用于触发器（时序逻辑）。
  - `always_latch`：用于锁存器。
  - `always`：仅用于不可综合的调试代码，如断言检查、调试探针等。

配合 `typedef` 关键字和类型参数（`type` parameter），坚持“先定义、再声明”，能有效提高代码可读性。

#### 2.2.1 静态类型转换

传统 Verilog 中存在一个令人头疼的问题：在下面的例子中，如果不确定参数 `DST_W` 和 `SRC_W` 会被如何重载，但确定赋值在语义上是安全的，该如何将 `src_data` 赋值给 `dst_data`？

```verilog
wire [DST_W-1:0] dst_data;
wire [SRC_W-1:0] src_data;

assign dst_data = src_data;            // 当 SRC_W > DST_W 时，触发 Lint 严重警告
assign dst_data = src_data[DST_W-1:0]; // 当 SRC_W < DST_W 时，直接报错

always @(posedge clk)
    src_data <= src_data + 3;          // 3 默认为 32 位宽，导致 Lint 位宽不匹配警告
```

在 SystemVerilog 中的正确做法：

```systemverilog
typedef logic [DST_W-1:0] dst_data_t;
typedef logic [SRC_W-1:0] src_data_t; // 好习惯：定义先行

dst_data_t dst_data;
src_data_t src_data;

assign dst_data = dst_data_t'(src_data); // 明确表达转换意图，多截少补

always_ff @(posedge clk) begin
    src_data <= src_data + src_data_t'(3); // 明确表达位宽意图
end
```

对于不同位宽的比较和计算，类型转换也更加优雅。

```systemverilog
data8_t  val_8b;
data10_t val_10b;

// 停止写丑陋的 { 2'b0, val_8b }
// 也不要直接比较，会产生 Lint 噪音
assign is_less = val_10b < data10_t'(val_8b);
```

### 2.3 打包数据结构

现代 SystemVerilog 鼓励使用结构化类型进行数据操作。

- **鼓励使用打包结构体**：对于逻辑相关的信号（如包头、命令包），使用 `typedef struct packed`。请注意位序：结构体中第一个声明的成员位于 MSB（最高有效位）。
- **鼓励使用打包数组**：优先使用多维打包数组（如 `[ROW-1:0][WIDTH-1:0] array_a`），而不是旧式的扁平位向量（如 `[WIDTH*ROW-1:0] vector_b`）。
- **位等价性**：打包类型与扁平位向量在物理上完全等价，可直接互相赋值（`array_a = vector_b`）或连接端口。
- **自然索引**：避免手动计算位偏移（如 `data[i*WIDTH +: WIDTH]`），直接使用打包数组或结构体的字段名访问元素。

#### 2.3.1 `packed struct`

```verilog
// 不推荐的传统写法
assign payload = { awid, awaddr };
assign mask    = { 8'hff, 32'h0000_0000 };
assign bid     = payload[39:32];
```

使用 `packed struct` 编写可靠且易读的代码：

```systemverilog
// 先定义结构
typedef struct packed {
    logic [ID_WIDTH  -1:0] id;
    logic [ADDR_WIDTH-1:0] addr;
} payload_s;

// 再声明变量
payload_s payload, mask;

// 由编译器自动计算位偏移，并由 Lint 检查位宽
assign payload.id   = awid;
assign payload.addr = awaddr;
assign mask.id      = '1;
assign mask.addr    = '0;
assign bid          = payload.id;

// packed struct 可直接当作位向量进行位运算，完全合规
assign masked_payload = payload & mask;
```

#### 2.3.2 `packed array`

```verilog
// 不推荐的传统写法
assign wdata[i*8+:8] = 0;
```

使用 `packed array` 编写可靠且易读的代码：

```systemverilog
// 更优雅的多维数组索引，告别 [i*8+:8]
logic [DATA_BYTES-1:0][7:0] wdata;
```

在大部分仿真器中，波形导出功能默认**不会记录 unpacked array（在 EDA 工具中常称为 MDA，多维数组）**的波形。这在设计上是合理的——RAM 通常使用 unpacked array 声明，记录它们会大幅拖慢仿真速度并占用大量磁盘空间；且 RAM 本质上是纯存储阵列，写入后其值不会自发变化，默认不记录并无不妥。在 SystemVerilog 中，你依然应当使用 unpacked array 来描述 RAM。但在传统 Verilog 时代，只要使用数组就会被这条规则波及，即便你写的根本不是 RAM。在 SystemVerilog 中，如果你希望数组信号被默认记录到波形中，应当使用 `packed array`：

```systemverilog
bank_state_t [NUM_BANKS-1:0][ENTRIES_PER_BANK-1:0] bank_state; // 会被默认记录，并在波形浏览器中正确展开
```

#### 2.3.3 无用的 `packed union`

SystemVerilog 语法要求 `packed union` 的所有成员必须具有完全相同的位宽，这使得它的适用场景极其有限；若为此手动填充 dummy bits，更是本末倒置。
此外，在 HDL 中，`assign a = b;` 综合后是**零硬件代价**的（仅代表连线重命名或视图映射）。因此 `packed union` 在可综合 RTL 中几乎没有存在意义，**不要**使用它。
需要以不同视图解析同一份数据时，应当这样写：

```systemverilog
// 正确的“联合体”替代写法
logic [15:0][7:0] raw_word;
data_s            word_as_data;
cmd_s             word_as_cmd;

assign word_as_data = data_s'(raw_word);
assign word_as_cmd  = cmd_s'(raw_word);

always_comb begin
    wstrb = word_as_data.strb;
    addr  = word_as_cmd.addr;
end
```

### 2.4 包管理与参数化

包（`package`）是共享类型、常量和函数的“单一事实来源”，对综合器的 elaboration（细化）阶段非常友好。

- **集中计算参数**：在包内集中计算跨模块共享的位宽和深度，无论是直接表达式计算还是使用静态 `function`，都是非常好的做法。
  - _端口宽度管理_：当子模块不需要全局参数重载时，考虑在包中定义与端口相关的位宽。
  - _包导入（头文件式导入）_：`package` 的 `import` 可以直接放在模块头部，而不必放在模块体内。
    例如：`module my_module import my_pkg::*; ( input my_struct_t data_in );`
- **分层设计**：避免将原始配置与派生逻辑混杂在一起。将项目级静态常量放在**配置包（Config Package）**中，将派生的位宽、类型和函数放在**派生包（Derived Package）**中（后者 `import` 或 `export` 前者）。
- **数据抽象**：封装逻辑的一个巧妙方法是在同一个包内将 `typedef struct packed` 与可综合的 `function` 配对使用，实现类似“方法”的轻量级封装。
- **重载策略**：由于包内容在编译期静态固定、无法被外部重载：
  - _大型 SoC_：考虑使用外部脚本和配置文件来生成 SystemVerilog 代码。
  - _原生语法_：使用“结构体类型参数化”进行结构化模块配置（`parameter my_pkg::cfg_t CFG = my_pkg::DEFAULT_CFG`）。
- **例外**：在以下场景中，`package` 存在局限性：
  - _子模块极少_：此时无需共享定义，强行引入 `package` 并无收益。
  - _需要以不同参数多次例化_：`package` 无法重载 `parameter`。如果同一参数需要在芯片中多次重载为不同值，仅靠 `package` 无法满足需求。

### 2.5 接口封装

- **外部总线**：优先使用 SoC RTL 库中已有的标准 `interface` 定义（尤其是 AXI、APB 等 AMBA/SoC 总线）。
- **Modport（端口模式）**：在 `interface` 内定义 `modport`（如 `manager`、`subordinate`）。模块连接接口时，必须在端口列表中显式指定 `modport`（例如 `my_bus_if.subordinate bus`）。
- **数据捆绑**：对于数据密集型接口，在接口内导入 `packed struct` 定义，保持 `modport` 整洁并按逻辑分组（结合前文的类型定义原则）。
- **内部通信**：对于子模块间全局复用的信号束，创建专用的内部 `interface` 并通过 `modport` 分发，避免在顶层散布零碎连线。
- **无逻辑接口**：接口应专注于线束捆绑与协议定义，避免在 `interface` 内放置复杂的组合控制逻辑（并发断言语句是允许的）。
- **例外**：`interface` 也有其适用边界：
  - _无法直接与非 interface 信号对接_：因此**非标准**总线的 `interface` 绝不应出现在交付模块的顶层（top）端口上，否则只会徒增集成负担。
  - _不利于硬核化（hard macro）_：`interface` 综合展开后信号名会发生变化。如果它出现在硬核（hard macro）IP 的顶层端口，会给后端物理实现带来麻烦。若确有此需求，必须额外提供一层 wrapper 模块，将顶层接口转为扁平（flattened）端口。

- **语法禁止在模块端口声明处指定接口参数**：`interface` 的 `parameter` 是在上层例化时被重载的，模块端口声明 `modport` 时无法指定。这是 SystemVerilog 本身的语法限制。对此，应在端口注释中与上层集成者明确约定，并配合断言在仿真初始化阶段进行检查。

  ```systemverilog
  module dma_engine (
      // m_axi parameters 约定:
      //   AXI_ID_WIDTH   >= 7
      //   AXI_ADDR_WIDTH >= 32
      //   AXI_DATA_WIDTH == 64
      axi4_if.manager_mp m_axi
  );

      // 仿真初始化时检查 m_axi 参数合法性（断言不参与综合，允许提取参数）
      initial begin
          assert ($bits(m_axi.awid) >= 7 && $bits(m_axi.awaddr) >= 32 && $bits(m_axi.wdata) == 64)
              else $fatal(1, "m_axi parameter constraint violated!");
      end
  endmodule
  ```

### 2.6 语法糖

- 简化 `function`：在现代 SystemVerilog 标准中，函数体内部不再需要额外的 `begin` / `end` 块。
- 简化 `generate`：在现代 SystemVerilog 标准中，不再强制要求 `generate` / `endgenerate` 关键字（若为兼容旧风格而保留也是可接受的）。
- 直接使用 `for (genvar i = 0; ...)`，无需单独预先声明 `genvar`。
- 在状态机开发中，使用 `state inside {ST_IDLE, ST_RUN}` 是表达多状态判断的优雅方式。
- 使用 `signal ==? 3'b1??` 可以优雅地匹配无关位（don't-care bit）。
- **`case` 的高级匹配技巧**：技巧本身并非 SystemVerilog 的新特性，但结合 `inside` 与反向 `case (1'b1)`，可以写出比深层 `if` 嵌套清晰得多的分支逻辑：

  ```systemverilog
  logic       is_idle, is_bypass;
  logic [7:0] opcode;

  // 正向匹配：每个分支的条件一目了然，替代深层嵌套
  always_comb begin
      case ({ is_idle, is_bypass, opcode }) inside
          { 2'b00, 8'h?? } : use_fast_path = 1'b1; // 注释：解释分支意义
          { 2'b1?, 8'h00 } : use_fast_path = 1'b0;
          default          : use_fast_path = 1'b0;
      endcase
  end

  // 反向匹配：适合优先级译码电路
  always_ff @(posedge clk) begin
      priority case (1'b1)
          is_idle        : req_accept <= 1'b1;
          is_bypass      : req_accept <= 1'b0;
          opcode == 8'h00: req_accept <= 1'b0;
          default        : begin end // 避免触发 Lint 假阳性警告的权宜写法，仅限于 always_ff
      endcase
  end
  ```

### 2.7 参数化语法

在 Verilog / SystemVerilog 中，参数化存在多种实现途径。

**Parameters**

Verilog 早已支持使用 `parameter` 关键字为模块添加编译期参数，SystemVerilog 则进一步扩展了参数类型，使其表现力更加强大。
在硬件开发中，如果希望同一份代码以不同参数在设计中多次例化，最常用的方式就是 `parameter`。它非常适合用来调整位宽和深度，也能配合 `generate if/case` 实现编译期分支。

在细化（elaboration）阶段，综合器会先将 `parameter`、`localparam`、`type` 等全部求解完毕，从而生成多个不同配置的模块实例。

当参数数量非常多时，层层传递会导致大量重复代码。工程中常见的做法是在 `package` 里先定义一个 `packed struct` 来打包所有参数，然后每一层只需传递并重载这一个结构体。但这种做法也有局限：结构体成员的维度必须在定义时固定，如果参数中某个数组的长度本身也需要随配置重载，就无能为力了。

`parameter` 的另一个局限是无法传递 `function`，因此无法直接把一段逻辑作为参数传入模块。

**宏定义**

Verilog 继承了 C 语言的宏定义（`` `define ``）。由于宏定义是纯文本替换，它是唯一一种能直接控制端口（port）是否存在的参数化手段。它几乎可以参数化任意语法结构——你可以直接把一整段代码封装成一个宏，甚至通过 ``` `` ``` 运算符拼接标识符名称：

```systemverilog
// 通过 `` 拼接标识符，批量生成带统一前缀的握手信号与打拍逻辑
`define PIPE_STAGE(PREFIX, WIDTH)                           \
    logic             PREFIX``_valid_d1;                    \
    logic [WIDTH-1:0] PREFIX``_data_d1;                     \
    always_ff @(posedge clk or negedge rst_n) begin         \
        if (!rst_n) begin                                   \
            PREFIX``_valid_d1 <= 1'b0;                      \
        end else begin                                      \
            PREFIX``_valid_d1 <= PREFIX``_valid;            \
        end                                                 \
    end                                                     \
    always_ff @(posedge clk) begin                          \
        if (PREFIX``_valid) begin                           \
            PREFIX``_data_d1 <= PREFIX``_data;              \
        end                                                 \
    end

// 使用宏：展开后生成 req_valid_d1 / req_data_d1 及其对应的寄存器逻辑
`PIPE_STAGE(req, 32)
```

**Verilog 宏定义的缺陷**

IEEE 标准对于宏的作用域——“编译单元”（compilation unit）——存在模糊性，导致编译器衍生出两种处理模式：

- 多文件编译单元（MFCU）：所有编译文件共享全局宏，本质上等同于把文件列表中的所有文件拼接成一个大源码文件。
- 单文件编译单元（SFCU）：每个文件相互独立，宏的作用域随文件结束而失效。

这种差异最终导致宏文件（`.vh`/`.svh`）的管理出现了多种流派：

- **文件列表**：通过编译命令中的文件列表按顺序定义与清理宏。

  ```text
  def.vh
  mod.sv
  undef.vh
  ```

- **源码 `include`**：在源码中直接 `` `include ``，编译器会在 `incdir` 列表中按顺序查找。

  ```verilog
  `include "def.vh"
  module mod;
  endmodule
  `include "undef.vh"
  ```

- **单文件拼装**：综合器看到的本质上是一个拼装后的源码文件。

  ```verilog
  `include "def.vh"
  `include "mod.sv"
  `include "undef.vh"
  ```

多种方式共存造成的混乱至今仍困扰着工程师。多文件 `include` 用法更为常见，但无法妥善处理文件重名问题。
总的来说，**不推荐使用 `` `define ``**。对于不需要使用的端口，一般通过 tie（接固定电平）或 floating（悬空）来处理。

**Packages**

`package` 关键字是替代 `` `define `` 的理想选择，强烈推荐使用。

注意，`package` 内部应使用 `localparam`，因为 `package` 没有上层例化结构，其中的参数**无法被重载**。
与宏定义类似，同一份代码 `import` 的 `package` 是固定的，无法以不同的参数在设计中多次例化。

在实际工程中，如果既要“以不同参数在设计中多次例化”，又需要用 `package` 或宏来组织复杂参数，通常需要借助外部脚本或代码生成工具先进行预处理，产出不同版本的源码。

**拆分配置包与内部包（`import` + `export`）**

在 IP 交付或团队协作中，可以把**允许集成者修改的配置参数**与**内部使用、不应修改的派生常量和类型**拆分为不同的 `package`，并在内部包中通过 `import` 引入、再用 `export` 透传配置项。这样既隔离了修改权限，又让子模块只需 `import` 一个包即可获取全部定义：

```systemverilog
// my_ip_cfg_pkg.sv：对外开放的配置包（集成者可按需修改）
package my_ip_cfg_pkg;
    localparam int DATA_W = 64;
    localparam int DEPTH  = 16;
endpackage

// my_ip_pkg.sv：IP 内部包（集成者不应修改）
package my_ip_pkg;
    import my_ip_cfg_pkg::*;

    // 显式导出需要透传给下游模块的配置参数
    // 注意：若改用通配符 export my_ip_cfg_pkg::*;，IEEE 1800 仅会导出
    // 在本 package 中实际被引用（或显式 import）过的符号，未引用的符号不会被导出
    export my_ip_cfg_pkg::DATA_W;
    export my_ip_cfg_pkg::DEPTH;

    // 基于用户配置推导的内部常量与类型
    localparam int STRB_W = DATA_W / 8;
    localparam int PTR_W  = $clog2(DEPTH);

    typedef struct packed {
        logic [DATA_W-1:0] data;
        logic [STRB_W-1:0] strb;
    } my_ip_beat_t;
endpackage

// 子模块只需 import 内部包，即可同时使用配置参数与派生类型
module my_ip_sub import my_ip_pkg::*; (
    input  my_ip_beat_t      in_beat,
    output logic [PTR_W-1:0] rd_ptr
);
    // 既可使用 DATA_W / DEPTH，也可使用 STRB_W / PTR_W / my_ip_beat_t
endmodule
```

## 3. 命名风格

代码应通过精准的信号命名实现自文档化，同时摒弃教条式的前缀/后缀规则。最终目标是提升可读性与抽象程度。

不要滥用缩写，仅在以下情况使用：

1. 领域通用缩写：`clk`、`rst`、`qos`、`addr`、`en`、`_n` 等。
2. 标准总线协议中的既定命名。
3. 公共前后缀：若要表达一组相关信号的从属或关联关系，可以为其添加统一的前后缀，但必须在块注释中明确说明其含义。

### 3.1 模块定义

- **前缀分组**：大模块的子模块应继承其父模块的逻辑前缀。
- **一文件一模块**：除标准单元库（cell lib）外，每个文件应只包含一个模块。
- **顶层**：顶层声明时使用 `_top` 后缀。
- `package`：
  - 声明时，使用 `_pkg` 后缀。
- `interface`：
  - 声明时，使用 `_if` 后缀。
  - 作为端口声明时，不使用 `_if` 后缀。
  - 例化时，不使用 `_if` 后缀。

### 3.2 类型定义

- `type`：
  - 声明时，使用 `_t` 后缀。
  - 作为端口声明时，不使用 `_t` 后缀。
  - 例化时，不使用 `_t` 后缀。
- `modport`：
  - 声明时，使用 `_mp` 后缀。
  - 作为端口声明时，不使用 `_mp` 后缀。
- `enum`：
  - 声明时，应通过 `typedef` 定义并使用 `_e` 后缀。
  - 作为端口声明时，不使用 `_e` 后缀。
- `struct packed`：
  - 声明时，应通过 `typedef` 定义并使用 `_t` 或 `_s` 后缀。
  - 作为端口声明时，不使用 `_t` 或 `_s` 后缀。

### 3.3 常量与宏

- **常量**：只使用 `localparam` 和 `parameter`，命名采用全大写加下划线（`UPPER_SNAKE_CASE`）。
  - **显式类型**：强烈建议为常量显式指定数据类型（例如 `parameter int WIDTH = 8` 或 `parameter bit [7:0] VAL = 8'hFF`），以加强强类型检查，防止综合期间发生意外的隐式截断。
  - **不要使用 `string` 类型**：对于存储字符串的参数，**不要使用 SystemVerilog 的 `string` 类型**，因为旧版 Verilog 模块在例化时无法重载它。应改用足够宽的 `logic` 向量（例如 `parameter logic [8*16-1:0] MODE = "DEFAULT"`）。
- **宏（`` `define ``）**：同样使用全大写加下划线。不鼓励将其用于定义一般常量。
  - _允许的例外 1_：全局控制宏（例如 `` `ifdef FPGA ``、断言开关）。
  - _允许的例外 2_：大规模、不规则的重复代码生成，且必须在模块末尾使用 `` `undef `` 进行清理。
- **枚举值**：同样使用全大写加下划线，且同一枚举内的枚举值必须使用相同前缀（状态机默认使用 `ST_`）。

### 3.4 信号命名

始终牢记核心原则：信号命名应反映其逻辑语义，而不是试图决定硬件实现方式；避免因过程块的重构而反向修改信号命名。

- **层次一致性**：保持信号名在不同层次结构中的一致性，尽量避免仅因信号跨越模块边界就对其进行重命名。
- **信号分组**：对于功能相关性强的离散信号（如 `tx_valid`、`tx_ready`、`tx_data`），应共享相同前缀或封装进 `struct`。
- **低有效**：任何低有效信号应以 `_n` 结尾。
- **时钟**：通常命名为 `clk`。
- **复位**：通常命名为 `rst_n`；若协议另有规定（如 AMBA 的 `aresetn` 或 `presetn`），则遵循协议命名。
- **打拍**：若只需简单表达信号经触发器存储形成的固定延迟，可使用 `_d1` 这类后缀。当设计中此类标识过多时，则应改用一套一致的流水级标记来表示。
- **流水级**：对于长流水线，使用 `_s{n}` 后缀表示信号所属的流水级，遵循如下一致的规律：
  - 组合逻辑：`yyy_s{k} = f(xxx_s{k})`
  - 寄存器：`zzz_s{k+1} <= zzz_s{k}`
  - RAM：`read_addr_s{k}` → `read_data_s{k+1}`

避免一些虽常见于旧式 Verilog 代码但并不合理的命名习惯：

- **避免 IO 后缀**：避免为模块端口添加 `_i` 和 `_o` 后缀，这种做法与层次一致性原则相冲突。
- **避免 `_d` / `_q` / `_reg` / `_ff`**：避免机械地为信号添加 `_d`、`_q`、`_ff` 等后缀来标记其物理实现。
  - 有时为了表达软件配置寄存器（CSR），会有人使用 `_reg` 后缀；但 `reg` 属于多义词，容易与后端流程中的寄存器（flip-flop）产生歧义或命名冲突，应当避免（建议改用 `cfg_`、`csr_` 等更明确的标识）。

### 3.5 例化命名

- 模块例化名应使用 `U_`、`u_`、`i_` 或 `inst_` 前缀。
- `generate` 块标签名应使用 `G_`、`g_` 或 `gen_` 前缀。

## 4. 状态机与逻辑分离

### 4.1 时序逻辑与组合逻辑

- **内聚合并**：对于简单逻辑（少量 `if` 或 `case`），可直接在 `always` 块内编写。
- **复杂决策剥离**：将条件分支较多的逻辑（大量 `if`、庞大的 `case` 或混合决策）提取到独立的 `always_comb` 或 `assign` 块中。
- **复用组合逻辑**：将频繁使用的复杂组合逻辑提取为独立的 `function`，再在时序或组合逻辑中调用。

### 4.2 三段式状态机

实现真正的状态机（FSM）时，遵循三段式结构：

1. **状态类型**：使用类型化枚举定义状态：`typedef enum logic [x:0] {ST_IDLE, ST_RUN} state_e;`
2. **状态变量**：声明 `state_e state;` 和 `state_e state_next;`。
3. **结构**：
   - _第 1 段（时序）_：`always_ff` 更新 `state <= state_next;`。
   - _第 2 段（组合）_：`always_comb` 使用 `case (state)` 计算 `state_next`。
   - _第 3 段（输出）_：基于 `state` 计算输出逻辑。

## 5. 仿真与综合一致性

### 5.1 `always_comb`

**必须使用 `always_comb`，禁止使用 `always @*`**。`always @*` 存在仿真/综合不一致的风险（例如 `always @* a = 1'b1;` 在部分仿真器中可能根本不会触发）。

### 5.2 `case` 语句与修饰符

- **禁止 `casex` / `casez`**：它们会导致严重的**仿真/综合不一致**。例如在 `casex(a)` 中，信号 `a` 中的 `x`（如未初始化状态）会被当作通配符，导致仿真中出现硬件中并不存在的意外匹配。应改用 `case (...) inside` 配合 `?` 来表示无关位。
- **显式修饰符**：使用 `unique`（恰好 1 个匹配）、`priority`（至少 1 个匹配）或 `unique0`（0 或 1 个匹配），借助工具的告警或报错在早期捕获逻辑漏洞，而不是事后在仿真波形中艰难排查。

### 5.3 X 传播

警惕 `case` 和 `if` 结构中控制信号进入 X 状态所导致的仿真/综合不一致。即使 SystemVerilog 在语法层面也无法彻底消除这一隐患。使用 EDA 工具仿真时，务必启用 X 传播（X-Propagation）选项，并选择 X 悲观（X-Pessimism）模式。

### 5.4 CDC

跨时钟域（CDC）需要专门的异步采样电路。在零延迟 RTL 仿真中，异步采样总是表现得像理想状态。发现 CDC 隐患主要依赖：

1. 形式验证（部分 Lint 工具也能直接检查 CDC 电路结构）。
2. 在仿真中进行亚稳态注入（metastability injection）。

同时，CDC 在后端物理实现流程中还有以下特殊要求：

1. 根据工艺器件与时钟频率调整同步器级数。
2. 检查并确认相关时序约束已正确添加。
3. 其他必要的人工物理约束与干预。

因此，严禁“在业务代码中直接手写 CDC 电路”。CDC 电路应统一例化成熟 CDC 库中的标准模块，以利用其规范的电路结构与亚稳态注入能力；若条件所限无法提供此类库，至少应将异步采样逻辑独立封装成单独的模块。

## 6. ASIC PPA 优化

针对 ASIC 设计，以下许多最佳实践可能与早期 FPGA 的经验建议存在显著差异：

- **异步复位**：ASIC 中默认使用异步复位（`or negedge rst_n`）。这不仅能直接复用带异步复位端的标准单元触发器、省去同步复位在 D 端引入的额外 MUX 面积，也能显著降低后端物理设计与复位树时序收敛的难度。
  ```systemverilog
  always_ff @(posedge clk or negedge rst_n) begin
      if (!rst_n)          // 异步复位条件**必须**单独写，不能与同步条件合并
          req_valid <= '0;
      else if (soft_clear) // 如果存在软复位
          req_valid <= '0;
      else ...
  end
  ```
- **无需复位**：像 `data` 或 `payload` 这类由 `valid` 等控制标志限定有效性的数据信号（非控制信号），通常**不需要复位**，这样可以显著节省 ASIC 面积。
  - RAM 内部的存储单元无法直接复位。
  - 模块顶层的输出端口信号，除非协议明确说明在无效态下为“不关心”（don't-care），否则仍建议提供确定的复位值。
  - 权衡优化收益：如果移除复位后功能依然正常，这是值得考虑的面积优化；如果移除复位后反而需要增加额外逻辑才能保证功能正确，则应保持谨慎——节省的复位开销往往无法抵消新增逻辑的代价。
- **扇出控制**：在大型模块设计中，避免创建直接驱动所有寄存器的“超级控制信号”（如全局软复位或全局使能开关），过大的扇出会导致严重的布线拥塞。
  - 推荐做法一：通过少量本地寄存器，利用全局信号生成局部次级控制信号。
  - 推荐做法二：让控制信号随数据流和流水线逐级传播。

## 7. Lint 清洁度

- 在 `package` 内始终使用 `localparam`。
- 解决 `always_ff` 中 `case` 语句的 Lint 两难困境：“不完整的 `case`”会触发警告，但加上 `default: b <= b;` 又会在低功耗分析时触发“缺少使能（missing enable）”警告。推荐解法如下：
  1. `unique0`：在 `always_ff` 块中，如果寄存器仅在特定匹配时更新（0 或 1 个匹配），使用 `unique0 case`。
  2. `default: ;`：对于允许零个或多个匹配的场景，直接写空分支 `default: ;` 或 `default: begin end`。
  3. 或者直接改用 `if` 语句实现。
- `function` 应显式将生命周期标注为 `automatic`。
- 使用静态转换（static cast）预先统一参与计算的信号位宽和符号属性，可从源头上消除大量误报的 Lint 警告。

### 7.1 不要使用 `-Wall`

**除非项目规范另有要求，否则永远不要主动启用 `-Wall`。**

在 RTL 领域，Lint 规则中充斥着互相矛盾或过于严苛的检查。`-Wall` 或类似的全量告警开关造成的噪音还是次要的，真正致命的是为了回避这些警告而堆砌出的大量垃圾代码与反模式。
许多 Lint 规则本质上是在阻碍你写出可读的好代码。优秀的 RTL 不会无休止地追求过度精细化、引入无穷无尽的参数和类型；而是会聪明地借助语法规则转换数据，并信任综合器的自动剪枝。

## 8. 语法兼容性

无论是商业还是开源编译器，对 SystemVerilog 语法的支持都已经相对完善；但考虑到部分硬件仿真器仍在使用较老的编译器，仍需特别禁止以下做法。

### 8.1 禁止从接口实例提取参数用于可综合代码

在 `interface` *内部*定义和使用 `parameter` 是完全合法的；但**严禁在外部可综合逻辑中从接口实例提取参数**。这种写法在部分综合工具中兼容性极差，且极易因与编译器的 elaboration 顺序冲突而引发严重 bug。

```systemverilog
interface bus_if #(
    parameter int DATA_W = 8
);
    logic [DATA_W-1:0] data;
    modport rx_mp (input data);
endinterface

module rx_unit (
    bus_if.rx_mp rx_bus
);
    logic [rx_bus.DATA_W-1:0] local_data;       // 禁止！
    localparam int DATA_W = $bits(rx_bus.data); // 禁止！
    // DATA_W 依赖接口实例参数，在可综合代码中存在兼容性隐患，必须避免
endmodule
```

### 8.2 不可综合的调试代码应使用宏定义包裹

正常情况下综合器会自动忽略不可综合的调试代码，但仍有部分综合器会直接报错，因此必须确保这类代码受编译宏控制。
如果项目中已经约定了 `SIMULATION`、`SYNTHESIS` 等全局宏，应遵守项目规范；若无项目约定或惯例，可采用 `` `ifdef SIMULATION `` 这类保守写法，确保调试代码仅在仿真阶段生效：

```systemverilog
`ifdef SIMULATION
    // 1. 并发断言：使用 property 与 assert property 检查协议约束
    property p_req_stable;
        @(posedge clk) disable iff (!rst_n)
        (req_valid && !req_ready) |=> req_valid;
    endproperty
    a_req_stable : assert property (p_req_stable)
        else $error("req_valid dropped before req_ready!");

    // 2. 参数检查块：在仿真初始化阶段校验配置合法性
    initial begin
        assert (DEPTH >= 2 && (DEPTH & (DEPTH - 1)) == 0)
            else $fatal(1, "DEPTH (%0d) must be a power of 2 and >= 2!", DEPTH);
    end

    // 3. 调试探针：使用 always 块统计握手次数，仅用于仿真波形观测
    int unsigned dbg_req_cnt;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            dbg_req_cnt <= 0;
        else if (req_valid && req_ready)
            dbg_req_cnt <= dbg_req_cnt + 1;
    end
`endif
```

### 8.3 禁止使用数组操作/归约方法（Array Manipulation Methods）

IEEE 1800（§7.12）为数组提供了一系列内置操作与归约方法，例如：

- 归约方法：`.sum()`、`.product()`、`.and()`、`.or()`、`.xor()`
- 查找与排序方法：`.min()`、`.max()`、`.find()`、`.unique()`、`.sort()` 等

这类方法在可综合 RTL 中**普遍不可综合**。尽管个别较新的综合器允许在 `parameter` / `localparam` 等编译期常量表达式中调用 `.sum()`、`.max()` 等方法，但大量综合工具和较老的编译器前端见到这些语法就会直接报错。

因此，除非项目规范明确允许且已在全套工具链中验证通过，否则**不要在 RTL 中使用数组方法**；应直接编写一个简短的 `function automatic` 来替代，它在编译期常量计算与运行期组合逻辑中都能保证良好的兼容性：

```systemverilog
localparam int CH_WEIGHTS [4] = '{ 1, 2, 4, 8 };

// 不推荐：不同综合器对 .sum() 的支持极不一致，容易直接报错
// localparam int TOTAL_WEIGHT = CH_WEIGHTS.sum();

// 推荐：编写简短的 function automatic，在常量计算与组合逻辑中均完全可综合
function automatic int calc_weight_sum(input int weights [4]);
    int total;
    total = 0;
    for (int i = 0; i < 4; i++) begin
        total += weights[i];
    end
    return total;
endfunction

localparam int TOTAL_WEIGHT = calc_weight_sum(CH_WEIGHTS);
```
