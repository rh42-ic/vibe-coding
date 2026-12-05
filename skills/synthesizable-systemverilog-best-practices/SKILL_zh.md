---

name: synthesizable-systemverilog-best-practices
description: "编写可综合、现代化且结构化的 SystemVerilog RTL 代码的最佳实践。当用户要求编写新的 Verilog RTL 模块、重构或审查现有 Systemverilog RTL 时，触发此技能。注意，编写验证代码，如 testbench 时，此 skill **不适用**"
---

# 可综合的 SystemVerilog 最佳实践

本技能意在推行一种现代化、高度抽象且结构化的 SystemVerilog RTL 编码风格。
它明确摒弃过时的 Verilog-2001 习惯，转而使用先进的 SystemVerilog 特性来编写优雅、高内聚且自文档化的代码。

在编写或审查 RTL 时，优先遵循以下原则。

## 1. 现代 SystemVerilog

## 1.1 结构化开发，架构先行

在编写核心逻辑之前，采用自顶向下的方法：

1. **先设计 `package`（包）和 `interface`（接口）。**
2. **搭建主模块原型**，确立其架构边界。
3. **测试与编程并行**：
   1. **填充逻辑**（控制、数据通路、状态机）。
   2. **编写并发的 `assert`（断言）语句**。
   3. **冒烟测试**：针对子模块快速搭建轻量级测试环境，一般使用简单的 testbench。
4. **集成测试**：使用 UVM / cocotb 等现代验证方法学进行完备验证。

## 1.2 编写优雅的可综合 SystemVerilog

**澄清一个常见误解**：

- **误区**：Verilog 才是可综合的硬件描述语言（HDL），而 SystemVerilog 严格来说是一种验证语言。
- **事实**：Verilog 和 SystemVerilog 都是为硬件设计（HDL）与 RTL 验证双重目的而设计的混合语言。
  SystemVerilog 是 Verilog 合理合法的演进与继任者。事实上，SystemVerilog 规范的早期版本，
  几乎完全专注于改进可综合的 RTL 设计结构；先进的验证特性是在后来的修订版中才引入的。

在确保 100% 可综合的前提下，我们应最大化代码的抽象程度。你可能听说过一些遗留的编码规范，
要求端口使用 `_i` 和 `_o` 后缀，寄存器输出使用 `_q` 后缀。
忘掉这些丑陋的"补丁"吧；它们只是早期 Verilog 缺乏表现力时代的遗留物。

1. 信号声明不需要指明其物理实现方式；实现方式应由过程块（procedural block）决定。
2. 多位宽类型、数据结构、枚举常量，应在声明之前先定义，多用 `typedef`。
3. 信号声明和类型定义的目的是尽可能反映其语义。命名、前缀和后缀都应为这一目标服务。
4. 使用打包数据结构（packed data structure）和接口来捆绑信号，减少散落的松散连线。
5. 控制子模块长度：除非有正当理由，禁止创建超过 1,000 行的模块。
6. 控制子模块的接口数量，使用接口和结构体（struct）来减少端口数量。
7. 专注于语义正确性。让自动化 Lint 和格式化工具处理空格与对齐。

## 1.3 硬件思维与参数化

### 1.3.1 可综合 SystemVerilog **不是**命令式编程

这并非 SV 独有的特性——从 Verilog 开始，硬件描述语言就与命令式编程相距甚远。
硬件描述语言更接近“函数式 + 声明式”风格。许多命令式编程中的好习惯，照搬到硬件设计中反而会变成糟糕的习惯。

比起软件领域那种严格的 "Don't Hardcode"、"Don't Repeat Yourself (DRY)"、"Avoid Magic Numbers" 等原则，
可综合 RTL 开发中并没有那么教条的绝对禁忌，一切应根据实际电路场景权衡判断。

### 1.3.2 恰到好处的参数化

与程序语言不同，硬件描述语言在综合阶段就会展开成确定性电路。其参数化一直存在两种途径：

- **加法**：使用语法，让代码在综合时展开。HDL 中的 `for` 有大量限制，其必须在运行前能够静态完全展开。
- **减法**：根据最大值，直接描述完整电路，通过将部分输入固定为常数，以及舍弃部分输出，让综合器在电路优化阶段进行裁剪。

两种做法没有优劣，它们经常一起使用，目的是以**最好的可读性**完成参数化。

更详细的参数化语法，请参照 2.7 节。

### 1.3.3 强调内聚

一种常见的错误做法，是把写软件的习惯带入硬件，试图“一次处理一个数组”。
这在软件开发中是有性能意义的——它能有效提高 cache line 命中率、利于编译优化。

反模式：把 `for` 散落在各个 `always` 块中。**不要这么做**：

```systemverilog
// DON'T do this
logic [KN-1:0][W1-1:0] sig1;
logic [KN-1:0][W2-1:0] sig2;

always_ff @(posedge clk) begin 
    for (int k = 0; k < KN; k++) begin 
        // sig1[k] ...
    end
end

always_comb begin 
    for (int k = 0; k < KN; k++) begin 
        // sig2[k] ...
    end
end
```

但在 HDL 中，这种做法没有任何意义，其最终构成的电路拓扑并没有任何区别。
而在多个不同的地方一遍又一遍地写 `for`，最终会造成可读性的灾难。

正模式：强调逻辑内聚，在子模块（sub module）或 generate block 中完成内聚的功能：

```systemverilog
type1_t [KN-1:0] sig1; // 需要暴露的

for (genvar k = 0; k < KN; k++) begin : g_blk1
    type2_t sig2; // 不需要暴露的
    
    always_ff @(posedge clk) begin 
        // sig1[k] ...
    end
    
    always_comb begin 
        // sig2 ...
    end
end
```

### 1.3.4 停止滥用 for

SV 作为验证语言时会大量使用 `for` 循环；但在编写可综合代码时，基本上只使用 `generate for`，
很少会在 `always` 过程块中直接使用 `for`。

- 在硬件描述语言中，`for` 循环会被展开成实体电路，其数量必须在综合阶段就被确定。
  此时，一切 `for` 都可以直接手动展开，`for` 的存在意义大打折扣。其意义一般仅限于以下两种场景：
  - 逻辑重复次数引入了 `parameter` 硬件参数
  - 逻辑重复次数很大，手动展开编写会影响可读性
- 单个 `always` 块中的逻辑难以实现复杂电路。重复电路往往由大量信号声明、触发器和组合逻辑共同构成。
  此时一般使用 `generate for`，而不是在 `always` 块中直接使用 `for`。
- SV 更强大的位运算和向量/流操作，降低了简单逻辑使用 `for` 的必要性。
- 电路中大量复制的 cell 一般会有专用电路优化，通常会要求使用标准 RTL 库（如 DesignWare、ChipWare 等），或者直接使用 mega cell。
- 在硬件描述语言中滥用 `for`，会导致可读性下降，并给后端流程带来额外困难。

遇到重复逻辑时，按以下原则判断是否使用 `for`：

- 复杂，内聚强 -> 拆分为子 `module`
- 复杂，外部连接多 -> 使用 `generate for`
- 经典电路 -> 调用标准 RTL 库
- 简单逻辑，重复次数多或随参数变化 -> 使用过程 `for`，优先封装在 `function` 中实现
- 简单逻辑，重复次数确定且数量少 -> 直接手动展开

## 1.4 注释规范

高质量的注释应当补充代码，而不是逐行翻译代码。核心原则包括以下四点：

1. **代码即注释**：避免为每个信号或过程块添加无意义、显而易见的重复注释。
   优先通过精确的命名和符合逻辑的数据结构让代码"自文档化"。
   注释应留给解释复杂算法、特殊的设计权衡或高层架构意图。
2. **模块头注释**：每个 `module` 都必须包含一段头部注释，清晰说明模块的整体功能、设计意图和使用约束。
3. **端口与参数注释**：所有 `parameter` 和 `port` 声明都必须附带简洁注释，说明其用途、有效范围或协议关联。
4. **逻辑分区**：内部逻辑应合理分区，并为每个分区添加醒目的分隔符和标题，以提高代码的可读性和结构性。

## 2. 语法

### 2.1 结构示例

```systemverilog
// Header

// 模块说明，介绍模块作用
// 

module my_mod import my_pkg::*; #(
    // 类型说明，其定义和用途
    type my_type = logic [7:0]  ,
    // 参数说明，其定义和用途，取值范围
    parameter my_type my_param0 = 1 ,
    // 结构选择参数化，为了兼容 verilog 调用，使用向量存储字符串
    // "IMPL_ONE" : 实现1说明
    // "IMPL_TWO" : 实现2说明
    parameter bit [255:0] my_param1 = "IMPL_ONE"
) (
    // 信号组0，信号说明
    input   logic               clk     ,   // 如果时钟存在协议标准定义，如 aclk ，则优先使用标准名
    input   logic               rst_n   ,   // 如果复位存在协议标准定义，如 aresetn ，则优先使用标准名

    // 信号组说明
    input   logic               my_port1,   // 信号详细说明
    output  my_type             my_port2,   // 信号说明 

    // interface 说明
    // my_if 的例化 parameter 的约束 （如果有）
    my_if.my_mp                 my_port3    // 信号说明 
);

// ============================ Define ============================
// 定义区域，存放 宏定义、localparam、typedef三类

// ============================ Declare ============================
// 信号声明区域，信号按其服务的功能分组
// 

// ============================ functions ============================
// 函数定义区域，如果存在
// function automatic my_type fn_my_func;

// ============================ 分区 A ============================
// 以功能逻辑组织分区

// ============================ 分区 B ============================

// ============================ 断言 ============================
// 添加 debug 用断言

endmodule

```
### 2.2 类型定义、声明与过程块

大量使用 `typedef`，先定义再声明，能有效提高代码可读性。
传统 Verilog 那种缺乏类型抽象、大量使用裸 `wire [W-1:0]` 的代码缺乏可读性，且难以维护。

- **logic 类型**：所有标准信号使用 `logic`。仅在遇到三态或多驱动信号时，才少量使用 `wire`。禁止使用 `reg`。
- **过程块**：使用 `always_comb`、`always_ff` 和 `always_latch`。

### 2.3 打包数据结构

现代 SystemVerilog 鼓励使用结构化类型进行数据操作。

- **鼓励使用打包结构体**：对于逻辑相关的信号（如包头、命令包），使用 `typedef struct packed`。记住顺序：结构体中第一个声明的信号位于 MSB 位置。
- **鼓励使用打包数组**：优先使用多维打包数组（如 `[ROW-1:0][WIDTH-1:0] array_a`），而不是旧式的扁平位向量（如 `[WIDTH*ROW-1:0] vector_b`）。
- **位等价**：打包类型与扁平位向量在物理上是等价的。直接赋值（`array_a = vector_b`）或接口连接即可。
- **自然索引**：避免手动计算位偏移（如 `data[i*WIDTH +: WIDTH]`）。直接使用打包数组或结构体的索引访问元素。

  ```systemverilog
  // 传统 Verilog 模式
  assign payload = { awid, awaddr };
  assign mask    = { 8'hff, 32'h0000_0000 };

  // 使用 packed struct 编写可靠易读的代码
  // 先定义结构
  typedef struct packed {
      logic [ID_WIDTH  -1:0] id;
      logic [ADDR_WIDTH-1:0] addr;
  } payload_s;

  // 声明
  payload_s payload, mask;

  // 让 lint 帮助检查位宽
  assign payload.id   = awid;
  assign payload.addr = awaddr;
  assign mask.id      = '1;
  assign mask.addr    = '0;

  // packed struct 可以直接当作 vector 一样使用，完全合规
  assign masked_load = payload & mask;
  ```

### 2.4 包管理与参数化

包（package）是共享类型、常量和逻辑的"单一事实来源"；它们对综合器的 elaboration（细化）阶段非常友好。

- **集中计算参数**：在包内集中计算跨模块的位宽和深度。使用直接计算或静态 `function` 都是极好的方法。
  - _端口宽度管理_：当子模块不需要全局参数覆盖时，考虑在包中定义与端口相关的宽度。
  - _包导入（头文件式导入）_：`package` 的 `import` 可以直接放在模块头部，而不必放在模块体内。
    例如：`module my_module import my_pkg::*; ( input my_struct_t data_in );`
- **分层设计**：避免将原始配置与派生逻辑混在一起。将项目级静态常量放在**配置包（Config Package）**中，
  将派生的宽度、类型和函数放在**派生包（Derived Package）**中（后者 `import` 或 `export` 前者）。
- **数据抽象**：封装逻辑的一个巧妙方法是，在同一个包内将 `typedef struct packed` 与可综合的"方法"（`function`）配对使用，实现轻量级的逻辑封装。
- **覆盖策略**：由于包内容静态固定、无法被覆盖：
  - _大型 SoC_：考虑使用外部脚本和配置文件来生成 SystemVerilog 代码。
  - _原生语法_：使用"结构体类型参数化"进行结构化模块配置（`parameter my_pkg::cfg_t CFG = my_pkg::DEFAULT_CFG`）。
- **例外**：一些情况下，`package` 有其局限性：
  - _子模块少_：此时不需要考虑定义共享，增加 `package` 并没有收益。
  - _以不同的参数多次例化_：`package` 无法重载 `parameter`，如果一个参数需要在芯片中多次重载为不同的值，那么 `package` 并不能解决问题。

### 2.5 接口封装

- **外部总线**：优先使用 SoC RTL 库中已有的标准 `interface` 定义（尤其是 AXI、APB 等 AMBA/SoC 总线）。
- **Modport（端口模式）**：在 `interface` 内定义 `modport`（如 `manager`、`subordinate`）。
  模块连接接口时，在其端口列表中指定 `modport`（例如 `my_bus_if.subordinate bus`）。
- **数据捆绑**：对于数据密集的接口，在接口内导入 `packed struct` 定义，保持 modport 整洁并按逻辑分组（利用第 1.1 节的类型）。
- **内部通信**：对于子模块间全局使用的信号束，创建专用的内部 `interface`，并通过 `modport` 分发。避免在顶层散布松散连线。
- **无逻辑接口**：接口应专注于连线束和协议定义。避免在 `interface` 内放置复杂的组合控制逻辑（并发的断言语句是允许的）。
- **例外**：`interface` 有其局限性：
  - _作为 port 无法与非 interface 信号直接连接_：这意味着非标准总线的 `interface` 绝不应出现在交付模块顶层（top）的端口上，否则只会增加集成时的负担且毫无收益。
  - _不便于做 harden core_：`interface` 展开后名称会发生变化。如果它出现在一个作为硬核（hard macro）的 IP 顶层，会给后端流程带来麻烦。
    如果确实存在这种需求，必须额外提供一个 wrapper 模块，将其顶层接口转为扁平（flattened）风格。

- **禁止从接口实例提取参数用于可综合代码**：在 `interface` *内部*定义和使用 `parameter` 是完全合法的。
  但是，**在外部可综合逻辑中从接口实例提取参数**是严格禁止的。此行为在部分综合工具中的兼容性极差，
  并且经常因与编译器的 elaboration（细化）顺序冲突而导致严重 bug。

  ```systemverilog
  interface my_if #(
      parameter int WIDTH = 8
  );
      logic [WIDTH-1:0] my_vec;
      modport my_mp (input my_vec);
  endinterface

  module my_mod (
      my_if.my_mp my_port
  );
      logic [my_port.WIDTH-1:0] my_signal;          // 禁止！
      localparam int WIDTH = $bits(my_port.my_vec); // 禁止！
      // WIDTH 依赖接口实例参数，在可综合代码中存在兼容性隐患，必须避免
  endmodule
  ```

- **语法禁止在模块端口声明处指定接口参数**：`interface` 的 `parameter` 是在上层例化时被重载的，模块端口声明 `modport` 时无法指定。
  这是 SystemVerilog 本身的语法限制。对此，应在端口注释中与上层集成者明确约定，并配合断言在仿真初始化阶段进行检查。

  ```systemverilog
  module my_mod (
      // m_axi parameters 约定:
      //   AXI_ID_WIDTH   >= 7
      //   AXI_ADDR_WIDTH >= 32
      //   AXI_DATA_WIDTH == 64
      axi4_if.my_mp m_axi
  );

      // 仿真初始化时检查 m_axi 参数合法性（断言不参与综合，允许提取参数）
      initial begin
          assert ($bits(m_axi.awid) >= 7 && $bits(m_axi.awaddr) >= 32 && $bits(m_axi.wdata) == 64)
              else $fatal(1, "m_axi parameter constraint violated!");
      end
  endmodule
  ```

### 2.6 语法糖

- 简化 `function`：在现代 SystemVerilog 标准中，函数内部不再需要嵌套的 `begin` 和 `end` 块。
- 简化 `generate`：在现代 SystemVerilog 标准中，不再需要 `generate` 和 `endgenerate` 关键字，不过为了兼容旧风格而保留它们也是可以接受的。
- 使用 `for (genvar i = 0; ...)` 而不是单独声明 `genvar`。
- 在状态机开发中，使用 `state inside {ST_IDLE, ST_RUN}` 之类的结构是表达输出的优雅方式。
- `signal ==? 3'b1??` 可以优雅地实现无关位（don't-care bit）。

### 2.7 参数化语法

在 Verilog / SystemVerilog 中，参数化存在多种途径。

**Parameters**

Verilog 就已经可以使用 `parameter` 关键字给模块添加可在编译期改变的参数，SystemVerilog 进一步扩展了它的类型，使其功能更加强大。
在硬件开发中，如果希望同一份代码以不同的参数在设计中多次例化，最常用的方法就是使用 `parameter`。
它在改变位宽和深度时非常好用，也能配合 `generate if/case` 实现编译期分支。

在编译阶段，综合器会先将 `parameter` / `localparam` / `type` 等全部求解完毕，从而产生多个版本的 module 代码。

**宏定义**

Verilog 继承了 C 语言的宏定义（`define`）。由于宏定义是纯文本处理，它是唯一一种能直接参数化端口（ports）是否存在的方法。

但 IEEE 标准对于宏的作用域——“编译单元”（compilation unit）——存在模糊性，导致编译器存在两种做法：

- 多文件编译单元（MFCU）：所有编译文件共享全局宏，本质上把文件列表中的所有文件拼接成一个大源码文件。
- 单文件编译单元（SFCU）：每个文件相互独立，宏随文件结束而失效。

这最终又导致宏文件（vh/svh）的管理存在多种方法：

- **文件列表**：通过编译命令中的文件列表按顺序定义/清理宏。

  ```
  def.vh
  mod.sv
  undef.vh
  ```
- **源码 include**：在源码中直接 `include`，会在 incdir 列表里按顺序查找。

  ```verilog
  `include "def.vh"
  module mod;
  endmodule
  `include "undef.vh"
  ```
- **单文件源码**：综合器看到的是一个拼装后的源码文件。

  ```verilog
  `include "def.vh"
  `include "mod.sv"
  `include "undef.vh"
  ```

多种方式共存造成的混乱至今仍困扰着工程师。多文件 include 用法更为常见，但无法处理文件重名问题。
总的来说，**并不推荐使用 `define`**。对于不需要使用的端口，一般通过 tie（接固定电平）和 floating（悬空）来处理。

**Packages**

`package` 关键字是替代 `define` 的好方法，推荐使用。

注意，package 内应使用 `localparam`，因为 package 没有上层模块，其中的参数**无法被重载**。
和宏定义一样，同一份代码 import 的 package 是固定的，不能以不同的参数在设计中多次例化。

在实际工程经验中，如果一定要实现“以不同的参数在设计中多次例化”，同时又需要用 package/define 组织参数，
一般需要依赖脚本和额外工具，先进行“预编译”，产生不同版本的源码。

## 3. 命名风格

代码应通过准确的信号命名实现自文档化，同时摒弃教条式的前缀/后缀规则。最终目标是提高可读性和抽象程度。

不要滥用缩写，只有以下情况用缩写：

1. 领域常识： `clk` `rst` `qos` `addr` `en` `_n` ...
2. 标准总线中的定义。
3. 公共前后缀。如果一系列相关信号，要表示他们的关系，可以给他们公共前后缀。但是必须在块注释里说明含义。

### 3.1 模块定义

- **前缀分组**：大模块的子模块应继承其父模块的逻辑前缀。
- **一文件一模块**：除单元库（cell lib）外，其他文件应只包含一个模块。
- **顶层**：顶层 Declaration 时使用 `_top` 后缀。
- `package`：
  - Package Declaration 时，使用 `_pkg` 后缀。
- `interface`：
  - Declaration 时，使用 `_if` 后缀。
  - Port Declaration 时，不使用 `_if` 后缀。
  - Instantiation 时，不使用 `_if` 后缀。

### 3.2 类型定义

- `type`：
  - Declaration 时，使用 `_t` 后缀。
  - Port Declaration 时，不使用 `_t` 后缀。
  - Instantiation 时，不使用 `_t` 后缀。
- `modport`:
  - Declaration 时，使用 `_mp` 后缀。
  - Port Declaration 时，不使用 `_mp` 后缀。
- `enum`:
  - Declaration 时，应通过 `typedef` 定义并使用 `_e` 后缀。
  - Port Declaration 时，不使用 `_e` 后缀。
- `struct packed`:
  - Declaration 时，应通过 `typedef` 定义并使用 `_t` 或 `_s` 后缀。
  - Port Declaration 时，不使用 `_t` 或 `_s` 后缀。

### 3.3 常量与宏

- **常量**：只使用 `localparam` 和 `parameter`。它们应使用 `全大写加下划线` 的方式命名。
  - **显式类型**：强烈建议为常量显式指定数据类型（例如 `parameter int WIDTH = 8` 或 `parameter bit [7:0] VAL = 8'hFF`），以加强强类型检查，防止综合期间发生意外的隐式截断。
  - **不要使用 `string` 类型**：对于存储字符串的参数，**不要使用 SystemVerilog 的 `string` 类型**，因为旧版 Verilog 模块在例化时无法覆盖它。
    应改用足够宽的 logic 向量（例如 `parameter logic [8*16-1:0] MODE = "DEFAULT"`）。
- **宏（`define`）**：同样使用 `全大写加下划线`。不鼓励将其用于一般常量。
  - _允许的例外 1_：全局控制宏（例如 `` `ifdef FPGA ``、断言开关）。
  - _允许的例外 2_：大规模、不规则的重码生成。在模块末尾使用 `` `undef `` 进行清理。
- **枚举值**：同样使用 `全大写加下划线`，且同一枚举内的枚举名必须使用相同前缀，默认使用 `ST_`。

### 3.4 信号例化

始终记住关键原则：信号命名应反映其逻辑语义，而不是试图决定硬件实现方式。避免让过程重构反过来影响信号命名。

- **层次一致性**：保持信号名在不同层次结构中的一致性。尽量减少仅因信号跨越模块边界就重命名的情况。
- **信号分组**：对于功能相关性强的离散信号（如 `tx_valid`、`tx_ready`、`tx_data`），它们应共享相同前缀或放入 `struct`。
- **低有效**：任何低有效信号应以 `_n` 结尾。
- **时钟**：通常命名为 `clk`。
- **复位**：通常命名为 `rst_n`。除非协议另有规定，如 AMBA 的 `aresetn` 或 `presetn`。
- **流水级**：对于长流水线，使用 `_s{n}` 表示信号被计算或使用的级数，形成良好的规则：
  - 组合逻辑：`yyy_s{k} = f(xxx_s{k})`。
  - 寄存器：`zzz_s{k+1} <= zzz_s{k}`。
  - RAM：`read_addr{k}` -> `read_data{k+1}`

避免一些被 Verilog 风格代码推崇但并非好主意的做法：

- **避免 IO 后缀**：建议避免为模块端口添加 `_i` 和 `_o` 后缀。这种做法与层次一致性相冲突。
- **避免 `_d` / `_q` / `_reg`**：建议避免机械地为信号添加 `_d` 和 `_q` 后缀。声明不应关心物理实现方式。禁止使用 `_reg` 后缀，以防止与后端流程发生冲突。

### 3.5 块例化

- 模块例化名应使用 `U_` 前缀。
- generate 块例化名应使用 `G_` 前缀。

## 4. 状态机与逻辑分离

### 4.1 时序逻辑与组合逻辑

- **内聚合并**：对于简单逻辑（少量 `if` 或 `case`），直接在 `always_ff` 块内编写组合逻辑。
- **更多决策逻辑**：将条件更多的逻辑（大量 `if`、庞大的 `case` 条件、混合决策）提取到独立的 `always_comb` 或 `assign` 块中。
- **复用组合逻辑**：将频繁使用的复杂逻辑提取为独立的 `function`，然后在时序或组合逻辑中调用它。

### 4.2 三段式状态机

实现真正的状态机（FSM）时，遵循三段式结构：

1. **状态类型**：使用类型化枚举定义状态：`typedef enum logic [x:0] {ST_IDLE, ST_RUN} state_e;`
2. **状态变量**：使用 `state_e state;` 和 `state_e state_next;`。
3. **结构**：
   - _第 1 段（时序）_：`always_ff` 更新 `state <= state_next;`。
   - _第 2 段（组合）_：`always_comb` 使用 `case (state)` 计算 `state_next`。
   - _第 3 段（输出）_：基于 `state` 计算输出的逻辑。

## 5. 仿真与综合一致性

### 5.1 always_comb

**必须使用 `always_comb`，禁止使用 `always @*`**。`always @*` 存在仿真/综合不一致的风险。例如，`always @* a = 1'b1;` 在某些仿真器中可能不会触发。

### 5.2 case 语句与修饰符

- **禁止 `casex`/`casez`**：它们会导致严重的**仿真/综合不一致**。例如，在 `casex(a)` 中，信号 `a` 中的 `x`（如未初始化状态）会被视为通配符，导致仿真中出现硬件中不存在的危险意外匹配。使用 `case (...) inside` 结合 `?` 来表示无关位。
- **显式修饰符**：使用 `unique`（恰好 1 个匹配）、`priority`（至少 1 个匹配）或 `unique0`（0 或 1 个匹配），通过工具的警告/错误来捕获逻辑错误，而不是去调试仿真结果。

### 5.3 X 传播

警惕 `case` 和 `if` 结构中控制信号进入 X 状态所导致的仿真/综合不一致。即使是 SystemVerilog 在语法层面也没有完美的解决方案。使用 EDA 工具仿真时，确保启用 X 传播选项，并选择 X 悲观（X-Pessimism）模式。

### 5.4 CDC

跨时钟域（CDC）需要异步采样电路。在零延迟 RTL 仿真中，异步采样总是处于理想状态。发现 CDC 错误依赖于：

1. 形式验证。部分 lint 工具可以直接检查 CDC 电路架构。
2. 在仿真中注入错误采样。

同时， CDC 在后端流程还具有要求：

1. 根据器件和速度调整级数。
2. 检查约束是否正确添加。
3. 其它人工干预。

后者要求禁止"在代码中现场手写 CDC 电路"。CDC 电路应例化成熟 CDC 库中的模块，利用其标准形式和错误采样注入能力。如果无法提供此类 CDC 库，至少应将异步采样单独写成一个模块。

## 6. ASIC PPA 优化

针对 ASIC 设计，这里的许多最佳实践可能与早期 FPGA 的建议有显著差异。

- **异步复位**：默认使用异步复位（`or negedge rst_n`）。这不仅显著降低了 ASIC 后端物理设计的难度并节省面积，在现代 FPGA 设计中也被强烈推荐（异步复位更容易设置 false path，避免消耗 GBUF 等专用资源）。
- **无需复位**：像 `data` 或 `payload` 这类由 `valid` 等控制标志限定有效性的数据信号，通常**不需要复位**，这样可以显著节省 ASIC 面积和布线资源。RAM 内部的寄存器通常也不复位。
- **扇出**：在大型模块设计中，避免创建直接驱动所有寄存器的超级控制信号（如软复位/开关），因为如此巨大的扇出会导致布线拥塞。
  - 正确的做法是通过少量本地寄存器，用这些全局信号生成本地次级控制信号。
  - 另一种正确的做法是让控制信号随数据流和流水线一起传播。

## 7. Lint 清洁度

- 在 `package` 内始终使用 `localparam`。
- 在 `always_ff` 中使用 `case` 语句的 Lint 困境："不完整的 case"会触发警告，但加上 `default: b <= b;` 又会在低功耗分析时触发"缺少使能"（missing enable）警告。
  1. `unique0`：在 `always_ff` 块中，如果寄存器仅在特定匹配时更新（0 或 1 个匹配），使用 `unique0 case`。
  2. `default: ;`：对于允许零个或多个匹配的场景，直接写一个这样的空 default，或者 `default: begin end`。
  3. 或者，用 `if` 语句实现。
- `function` 应显式将其生命周期标注为 `automatic`。
- 使用静态转换（static cast）预先处理参与计算的信号，统一它们的位宽和符号。这可以避免许多误报的 Lint 警告。
