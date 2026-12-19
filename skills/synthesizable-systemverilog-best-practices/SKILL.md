---

name: synthesizable-systemverilog-best-practices
description: "Best practices for writing synthesizable, modern, well-structured SystemVerilog RTL. Trigger this skill whenever the user asks to write a new Verilog RTL module, refactor, or review existing SystemVerilog RTL. Note: this skill does **not** apply when writing verification code such as testbenches."
---

# Synthesizable SystemVerilog Best Practices

This skill promotes a modern, highly abstract, and well-structured SystemVerilog RTL coding style.
It explicitly discards outdated Verilog-2001 habits in favor of advanced SystemVerilog features to write elegant, highly cohesive, and self-documenting code.

When writing or reviewing RTL, follow these principles in order of priority.

## 1. Modern SystemVerilog

## 1.1 Structured Development, Architecture First

Take a top-down approach before writing the core logic:

1. **Design the `package`s and `interface`s first.**
2. **Prototype the top module** to establish its architectural boundaries.
3. **Develop and test in parallel**:
   1. **Fill in the logic** (control, datapath, state machine).
   2. **Write concurrent assertions (`assert property`)**.
   3. **Smoke testing**: rapidly build a lightweight test environment for submodules, typically using a simple testbench.
4. **Integration testing**: perform thorough verification using modern verification methodologies such as UVM or cocotb.

## 1.2 Write Elegant, Synthesizable SystemVerilog

**Clarifying a common misconception**:

- **Myth**: Verilog is the synthesizable hardware description language (HDL), whereas SystemVerilog is strictly a verification language.
- **Fact**: Both Verilog and SystemVerilog are hybrid languages designed for the dual purpose of hardware design (HDL) and RTL verification.
  SystemVerilog is the legitimate evolution and successor of Verilog. In fact, the early revisions of the SystemVerilog specification
  focused almost entirely on improving synthesizable RTL design constructs; the advanced verification features were only introduced in later revisions.

While guaranteeing 100% synthesizability, we should maximize the level of abstraction in our code. You may have heard of legacy coding guidelines
that require `_i` and `_o` suffixes on ports and a `_q` suffix on register outputs.
Forget these ugly "patches"; they are relics of an era when early Verilog lacked expressiveness.

1. Signal declarations do not need to state their physical implementation; the implementation is determined by the procedural block.
2. Multi-bit types, data structures, and enumerated constants should be defined first before declaration — make heavy use of `typedef`.
3. The purpose of signal declarations and type definitions is to reflect their semantics as faithfully as possible. Naming, prefixes, and suffixes should all serve that goal.
4. Use packed data structures and interfaces to bundle signals, reducing scattered loose wires.
5. Keep submodule sizes in check: modules exceeding 1,000 lines are prohibited unless there is a justified reason.
6. Control the number of ports on submodules; use interfaces and structs to reduce the port count.
7. Focus on semantic correctness. Let automated lint and formatting tools handle whitespace and alignment.

## 1.3 Hardware Mindset and Parameterization

### 1.3.1 Synthesizable SystemVerilog Is **Not** Imperative Programming

This is not unique to SV — ever since Verilog, hardware description languages have been far removed from imperative programming.
An HDL is much closer to a "functional + declarative" style. Many good habits from imperative programming turn into bad habits when carried over to hardware design.

Compared with strict software principles like "Don't Hardcode", "Don't Repeat Yourself (DRY)", and "Avoid Magic Numbers",
synthesizable RTL development does not treat these as dogmatic taboos; everything should be weighed against the actual circuit scenario.

### 1.3.2 Parameterization Done Right

Unlike software languages, an HDL is expanded/unrolled into a deterministic circuit at synthesis time. Parameterization has always had two approaches:

- **Additive**: generative expansion. Use syntax that makes the code unroll at synthesis time. HDL `for` loops are heavily restricted; they must be statically fully unrollable before runtime.
- **Subtractive**: pruning. Describe the full circuit directly for the maximum case, and let the synthesizer trim redundant logic during optimization by tying some inputs to constants and discarding some outputs.

Neither approach is inherently superior; they are often used together, with the goal of parameterizing with **the best readability**.

For more detailed parameterization syntax, see Section 2.7.

### 1.3.3 Strong Cohesion

A common anti-pattern is carrying software habits into hardware by trying to "process one array at a time" (Struct of Arrays, SoA).
In software development this has real performance value — it improves cache-line hit rates and aids vectorization.
In an HDL, however, this is an anti-pattern. Its only benefit is making software simulation slightly faster — which is practically meaningless.
In an HDL, this pattern offers zero PPA advantage and yields the exact same synthesized circuit topology; scattering `for` loops across multiple places only turns readability into a disaster.

```systemverilog
// Anti-pattern: scattering `for` loops across separate `always` blocks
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

Hardware is spatially parallel. Bundling signals and logic together per channel or unit (Array of Structs, AoS / lane-based encapsulation) is the right pattern.

Correct pattern: emphasize logical cohesion by completing cohesive functionality inside a submodule or a `generate` block:

```systemverilog
ch_state_t [NUM_CH-1:0] ch_state; // Exposed external signal

for (genvar k = 0; k < NUM_CH; k++) begin : g_ch

    cnt_t      beat_cnt;  // Internal local signal, no need to expose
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

## 1.4 Readability First

HDLs have their own criteria for readability. Several disciplines emphasized since the Verilog era remain essential:

- When writing a state machine, use a three-block FSM.
- Do not handle too many unrelated flip-flops inside a single `always_ff` block.
- Do not write nested `if` or ternary-operator hell; when there are many conditional branches, consider expressing their combinations with `case ({...}) inside`.
- If combinational logic is complex, do not try to cram it into a single expression; factor out meaningful intermediate logic and declare more intermediate variables or functions.

New rules under modern SystemVerilog syntax:

- Do not write deeply nested indexing:
  ```systemverilog
  always_ff @(posedge clk)
      rd_data <= mem_bank[bank_sel[req_id]][entry_idx]; // 🙅‍♂️ Do not write [] nesting hell like this

  // Zero hardware cost; give it a self-documenting intermediate signal name
  assign target_bank = bank_sel[req_id];
  always_ff @(posedge clk)
      rd_data <= mem_bank[target_bank][entry_idx];
  ```
- Preprocess inside `generate for` to avoid `[]` clutter across the block:
  ```systemverilog
  for (genvar i = 0; i < NUM_PORTS; i++) begin : g_port
      // Extract clean local parameters up front
      localparam int BUS_ID = ID_TABLE[i];

      // Declare intermediate signals like this to improve readability
      // In an HDL, an extra assign has zero hardware cost
      port_state_t cur_state;
      assign cur_state = port_state[i];

      // Clean references
      assign req_valid = cur_state.valid;
      assign req_is_wr = cur_state.is_write;
      ...
  end
  ```

### 1.4.1 Concise, Compact Modules

In the Verilog era, syntax limitations made it difficult to write code that was both concise and highly readable — splitting modules too finely filled the code with port declarations and wiring.

In the SystemVerilog era, features such as `package`, `struct`, and `interface` make module integration and interconnection much easier while significantly increasing code density. We should therefore keep module sizes under control. The principle is simple — the goal of limiting line counts is to improve readability, not to enforce a dogmatic rule:

- Keep the logic line count of each submodule reasonable; split out submodules and functions in time.
- When the same logic can be written in multiple ways, prefer the concise and intuitive expression instead of cramming too much logic onto one line.
- Leverage `interface` and `struct packed` to eliminate mechanical, repetitive signal declarations.

### 1.4.2 Stop Abusing `for`

When SV is used as a verification language, `for` loops are used extensively; however, when writing synthesizable code, you should almost exclusively use `generate for`,
and rarely use a procedural `for` directly inside an `always` block.

- In an HDL, a `for` loop is unrolled into physical hardware, and its iteration count must be fixed at synthesis time.
  Consequently, any `for` loop could in principle be unrolled by hand, which greatly diminishes the reason for `for` to exist. Its value is generally limited to two scenarios:
  - The number of logic repetitions is parameterized by a hardware `parameter`.
  - The number of repetitions is large enough that manual unrolling would hurt readability.
- Logic inside a single `always` block can rarely express a complex circuit. Repeated hardware structures typically consist of numerous signal declarations, flip-flops, and combinational logic together.
  In such cases, `generate for` should be used instead of a `for` loop directly inside an `always` block.
- Stronger bitwise, vector, and streaming operations in SV reduce the need to use `for` for simple logic.
- Heavily replicated cells in a circuit usually require dedicated circuit optimizations — typically by instantiating standard RTL library components (such as DesignWare or ChipWare) or using macro cells directly.
- Abusing `for` in an HDL degrades readability and creates extra difficulties for the back-end flow.

When encountering repetitive logic, decide whether to use `for` according to these rules:

- Complex and highly cohesive -> extract into a submodule (`module`)
- Complex with many external connections -> use `generate for`
- Classic / standard circuit building block -> call a standard RTL library
- Simple logic with many or parameterized repetitions -> use a procedural `for`, preferably encapsulated inside a `function`
- Simple logic with a small, fixed number of repetitions -> unroll manually

## 1.5 Commenting Guidelines

High-quality comments should supplement the code, not translate it line by line. The core principles are the following four:

1. **Code as comments**: avoid meaningless, obvious, repetitive comments for every signal or procedural block.
   Prefer precise naming and logically structured data types to make the code "self-documenting".
   Reserve comments for explaining complex algorithms, special design trade-offs, or high-level architectural intent.
2. **Module header comment**: every `module` must include a header comment clearly stating the module's overall functionality, design intent, and usage constraints.
3. **Port and parameter comments**: every `parameter` and `port` declaration must be accompanied by a concise comment describing its purpose, valid range, or protocol association.
4. **Logic partitioning**: internal logic should be partitioned sensibly, with a prominent separator and title for each partition to improve code readability and structure.

## 2. Syntax

### 2.1 Structural Example

```systemverilog
// Header
// Module description: functionality, design intent, and usage constraints

module dma_ctrl import dma_pkg::*; #(
    // Type parameter description: definition and purpose
    type data_t = logic [7:0],
    // Parameter description: definition, purpose, and valid range
    parameter data_t INIT_VAL = DEFAULT_INIT_VAL, // Parameters from dma_pkg can be used directly
    // Structural-selection parameterization; a bit vector stores the string for compatibility with Verilog callers
    // "IMPL_ONE" : description of implementation 1
    // "IMPL_TWO" : description of implementation 2
    parameter bit [255:0] IMPL_MODE = "IMPL_ONE"
) (
    // Signal group 0: clock and reset
    input   logic               clk      ,  // If the clock has a standard protocol name (e.g., aclk), prefer the standard name
    input   logic               rst_n    ,  // If the reset has a standard protocol name (e.g., aresetn), prefer the standard name

    // Signal group description
    input   logic               req_en   ,  // Detailed signal description
    output  data_t              data_out ,  // Signal description

    // interface description
    // Constraints on bus_if instantiation parameters (if any)
    bus_if.subordinate_mp       cfg_bus     // Signal description
);

// ============================ Define ============================
// Definition section: holds macro definitions, localparams, and typedefs

// ============================ Declare ============================
// Signal declaration section; signals are grouped by the function they serve

// ============================ Functions ============================
// Function definition section (if any)
// function automatic data_t calc_next_val(...);

// ============================ Section A ============================
// Partitions organized by functional logic

// ============================ Section B ============================

// ============================ Assertions ============================
// Add assertions for simulation debugging and formal verification

endmodule
```

### 2.2 Type Definitions, Declarations, and Procedural Blocks

Legacy Verilog code that lacks type abstraction and is littered with bare `wire [W-1:0]` declarations has poor readability and is difficult to maintain.

- **`logic` type**: use `logic` for all standard signals. Use `wire` sparingly, only for tri-state or multi-driver signals. The use of `reg` is prohibited.
- **Procedural blocks**: SystemVerilog introduces dedicated procedural block keywords that should be used strictly by intent:
  - `always_comb`: for combinational logic.
  - `always_ff`: for flip-flops (sequential logic).
  - `always_latch`: for latches.
  - `always`: reserved strictly for unsynthesizable debug code (such as assertion checks and debug probes).

Combined with the `typedef` keyword and `type` parameters, defining types before declaring signals significantly improves code readability.

#### 2.2.1 Static Type Casting

Legacy Verilog has an annoying problem: in the example below, if you do not know how parameters `DST_W` and `SRC_W` will be overridden, yet you know the assignment is semantically safe, how do you assign `src_data` to `dst_data`?

```verilog
wire [DST_W-1:0] dst_data;
wire [SRC_W-1:0] src_data;

assign dst_data = src_data;            // Triggers a severe lint warning when SRC_W > DST_W
assign dst_data = src_data[DST_W-1:0]; // Syntax/elaboration error when SRC_W < DST_W

always @(posedge clk)
    src_data <= src_data + 3;          // 3 defaults to 32-bit wide, causing a lint width-mismatch warning
```

The right approach in SystemVerilog:

```systemverilog
typedef logic [DST_W-1:0] dst_data_t;
typedef logic [SRC_W-1:0] src_data_t; // Good habit: define types first

dst_data_t dst_data;
src_data_t src_data;

assign dst_data = dst_data_t'(src_data); // Clearly expresses intent: truncate upper bits or zero-extend

always_ff @(posedge clk) begin
    src_data <= src_data + src_data_t'(3); // Clearly expresses bit-width intent
end
```

Static type casting is also much cleaner for comparisons and arithmetic across different bit widths:

```systemverilog
data8_t  val_8b;
data10_t val_10b;

// Stop writing ugly { 2'b0, val_8b }
// And do not compare directly, which produces lint noise
assign is_less = val_10b < data10_t'(val_8b);
```

### 2.3 Packed Data Structures

Modern SystemVerilog encourages the use of structured types for data manipulation.

- **Packed structs are encouraged**: for logically related signals (e.g., packet headers, command packets), use `typedef struct packed`. Remember the ordering: the first signal declared in the struct occupies the MSB position.
- **Packed arrays are encouraged**: prefer multidimensional packed arrays (e.g., `[ROW-1:0][WIDTH-1:0] array_a`) over old-style flat bit vectors (e.g., `[WIDTH*ROW-1:0] vector_b`).
- **Bit equivalence**: packed types are physically equivalent to flat bit vectors. Direct assignment (`array_a = vector_b`) or interface connection works directly.
- **Natural indexing**: avoid manually computing bit offsets (e.g., `data[i*WIDTH +: WIDTH]`). Index elements of packed arrays or structs directly.

#### 2.3.1 `packed struct`

```verilog
// Legacy Verilog pattern (discouraged)
assign payload = { awid, awaddr };
assign mask    = { 8'hff, 32'h0000_0000 };
assign bid     = payload[39:32];
```

Use `packed struct` to write reliable, readable code:

```systemverilog
// Define the structure first
typedef struct packed {
    logic [ID_WIDTH  -1:0] id;
    logic [ADDR_WIDTH-1:0] addr;
} payload_s;

// Declare signals
payload_s payload, mask;

// Let the compiler compute offsets and let lint check bit widths
assign payload.id   = awid;
assign payload.addr = awaddr;
assign mask.id      = '1;
assign mask.addr    = '0;
assign bid          = payload.id;

// A packed struct can be used directly just like a vector, fully legal
assign masked_payload = payload & mask;
```

#### 2.3.2 `packed array`

```verilog
// Legacy Verilog pattern (discouraged)
assign wdata[i*8+:8] = 0;
```

Use `packed array` to write reliable, readable code:

```systemverilog
// Cleaner multidimensional array indexing; stop writing [i*8+:8]
logic [DATA_BYTES-1:0][7:0] wdata;
```

In most simulators, waveform dumping **does not capture unpacked arrays (often referred to as MDAs, multi-dimensional arrays, in EDA tools)** by default. This makes sense because RAMs are typically declared as unpacked arrays: dumping them slows down simulation and consumes huge amounts of disk space, and since a RAM is fundamentally a pure storage array whose contents do not change spontaneously after being written, omitting them by default is reasonable. In SystemVerilog, you should still use unpacked arrays to model RAMs. However, in the Verilog era, any array was caught by this rule even when it was not a RAM at all. In SystemVerilog, if you want an array signal to be captured in waveforms by default, use a `packed array`:

```systemverilog
bank_state_t [NUM_BANKS-1:0][ENTRIES_PER_BANK-1:0] bank_state; // Captured by default and properly expanded in the waveform viewer
```

#### 2.3.3 Useless `packed union`

SystemVerilog syntax requires every member of a `packed union` to have the exact same bit width, which makes it rarely usable; manually padding dummy bits just to satisfy this rule defeats the purpose.
Furthermore, in an HDL, `assign a = b;` has **zero hardware cost** after synthesis (it is simply wire aliasing or a view mapping). Consequently, `packed union` has no real reason to exist in synthesizable RTL — **do not** use it.
When you need to interpret the same data through different views, write it like this instead:

```systemverilog
// The right way to express a union-like view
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

### 2.4 Package Management and Parameterization

Packages are the "single source of truth" for shared types, constants, and logic; they are very friendly to the synthesizer's elaboration stage.

- **Centralize parameter computation**: compute cross-module widths and depths centrally inside a package. Both direct computation and static `function`s are excellent approaches.
  - _Port width management_: when submodules do not need global parameter overrides, consider defining port-related widths in the package.
  - _Package import (header-file-style import)_: a package `import` can be placed directly in the module header rather than inside the module body.
    For example: `module my_module import my_pkg::*; ( input my_struct_t data_in );`
- **Hierarchical design**: avoid mixing raw configuration with derived logic. Put project-level static constants in a **config package**,
  and put derived widths, types, and functions in a **derived package** (the latter `import`s or `export`s the former).
- **Data abstraction**: a neat way to encapsulate logic is to pair `typedef struct packed` with synthesizable "methods" (`function`s) in the same package, achieving lightweight logic encapsulation.
- **Override strategy**: since package contents are statically fixed and cannot be overridden:
  - _Large SoCs_: consider generating the SystemVerilog code with external scripts and configuration files.
  - _Native syntax_: use "struct-typed parameterization" for structured module configuration (`parameter my_pkg::cfg_t CFG = my_pkg::DEFAULT_CFG`).
- **Exceptions**: in some situations, `package`s hit their limits:
  - _Few submodules_: with only a few submodules, there is no need for shared definitions; adding a `package` brings no benefit.
  - _Multiple instantiations with different parameters_: a `package` cannot override `parameter`s. If a parameter must be overridden to different values multiple times across the chip, a `package` cannot solve the problem.

### 2.5 Interface Encapsulation

- **External buses**: prefer the standard `interface` definitions already available in the SoC RTL library (especially AMBA/SoC buses such as AXI and APB).
- **Modports**: define `modport`s inside the `interface` (e.g., `manager`, `subordinate`).
  When a module connects to an interface, specify the `modport` in its port list (e.g., `my_bus_if.subordinate bus`).
- **Data bundling**: for data-intensive interfaces, import the `packed struct` definitions inside the interface to keep the modports clean and logically grouped (leveraging the type-definition principles above).
- **Internal communication**: for signal bundles shared globally between submodules, create dedicated internal `interface`s and distribute them via `modport`s. Avoid scattering loose wires at the top level.
- **Logic-free interfaces**: interfaces should focus on wire bundles and protocol definitions. Avoid placing complex combinational control logic inside an `interface` (concurrent assertion statements are allowed).
- **Exceptions**: `interface`s have their limitations:
  - _As a port, cannot connect directly to non-interface signals_: this means **non-standard** bus `interface`s should never appear on the top-level ports of a deliverable module; otherwise they only add integration burden with no benefit.
  - _Not convenient for hardening into a hard macro_: after an `interface` is expanded, signal names change. If it appears at the top level of an IP intended to be hardened as a hard macro, it will cause trouble for the back-end flow.
    If this is truly needed, a wrapper module must be provided to convert its top-level interface into a flattened port style.

- **Syntax prohibits specifying interface parameters at module port declarations**: an `interface`'s `parameter`s are overridden when instantiated at the upper level and cannot be specified when declaring a `modport` port on a module.
  This is an inherent syntax limitation of SystemVerilog. Therefore, you should document the parameter constraints clearly in the port comments for upper-level integrators, and pair them with assertions to check validity at simulation initialization.

  ```systemverilog
  module dma_engine (
      // m_axi parameter constraints:
      //   AXI_ID_WIDTH   >= 7
      //   AXI_ADDR_WIDTH >= 32
      //   AXI_DATA_WIDTH == 64
      axi4_if.manager_mp m_axi
  );

      // Check m_axi parameter validity at simulation initialization (assertions are unsynthesizable, so extracting parameters is allowed)
      initial begin
          assert ($bits(m_axi.awid) >= 7 && $bits(m_axi.awaddr) >= 32 && $bits(m_axi.wdata) == 64)
              else $fatal(1, "m_axi parameter constraint violated!");
      end
  endmodule
  ```

### 2.6 Syntactic Sugar

- Simplified `function`: in modern SystemVerilog standards, `function`s no longer need nested `begin`/`end` blocks.
- Simplified `generate`: in modern SystemVerilog standards, the `generate`/`endgenerate` keywords are no longer required, though keeping them for compatibility with legacy styles is acceptable.
- Use `for (genvar i = 0; ...)` instead of declaring a `genvar` separately.
- In state machine development, constructs like `state inside {ST_IDLE, ST_RUN}` are an elegant way to express outputs.
- `signal ==? 3'b1??` elegantly implements don't-care bits.
- **Advanced `case` matching techniques**: while technique itself is not new, combining `case ... inside` with reverse `case (1'b1)` produces far more readable branching logic than deeply nested `if` statements:

  ```systemverilog
  logic       is_idle, is_bypass;
  logic [7:0] opcode;

  // Forward matching: each branch condition is crystal clear, replacing deep nesting
  always_comb begin
      case ({ is_idle, is_bypass, opcode }) inside
          { 2'b00, 8'h?? } : use_fast_path = 1'b1; // Comment explaining the branch intent
          { 2'b1?, 8'h00 } : use_fast_path = 1'b0;
          default          : use_fast_path = 1'b0;
      endcase
  end

  // Reverse matching: ideal for priority-encoded logic
  always_ff @(posedge clk) begin
      priority case (1'b1)
          is_idle        : req_accept <= 1'b1;
          is_bypass      : req_accept <= 1'b0;
          opcode == 8'h00: req_accept <= 1'b0;
          default        : begin end // Practical workaround to silence lint noise, for always_ff only
      endcase
  end
  ```

### 2.7 Parameterization Syntax

In Verilog / SystemVerilog, there are several ways to achieve parameterization.

**Parameters**

Verilog already supports the `parameter` keyword for adding parameters to a module that can be changed at compile time; SystemVerilog extends its types, making it even more powerful.
In hardware development, if you want the same source code to be instantiated multiple times with different parameters in a design, using `parameter` is the most common approach.
It works very well for changing widths and depths, and can also be combined with `generate if/case` to implement compile-time branches.

During elaboration, the synthesizer first resolves all `parameter` / `localparam` / `type` values, then produces multiple versions of the module code.

When there are many parameters, passing them down through every hierarchy level creates heavy boilerplate. A common engineering practice is to define a `packed struct` in a `package` to bundle all parameters, and pass/override that single struct at each level. However, this approach has a limitation: the dimensions of struct members must be fixed at type-definition time, so it cannot handle cases where the length of a parameter array itself needs to be overridden.

Another limitation of `parameter` is that it cannot pass a `function`, so custom logic cannot be passed directly into a module as a parameter.

**Macros**

Verilog inherits C-style macro definitions (`` `define ``). Because macros are pure text substitution, they are the only parameterization mechanism that can directly control whether a port exists. They can parameterize almost any syntax construct — you can wrap an entire block of code into a macro and even concatenate identifier names using the ``` `` ``` token-pasting operator:

```systemverilog
// Use `` to paste identifiers and generate prefixed handshake signals & pipeline registers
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

// Macro usage: expands to req_valid_d1 / req_data_d1 and their register logic
`PIPE_STAGE(req, 32)
```

**Drawbacks of Verilog Macros**

The IEEE standard is ambiguous about the scope of macros — the "compilation unit" — which has led compilers to adopt two behaviors:

- Multiple-file compilation unit (MFCU): all compiled files share global macros, essentially concatenating all files in the file list into one large source file.
- Single-file compilation unit (SFCU): each file is independent, and macros expire when the file ends.

This in turn leads to multiple ways of managing macro header files (vh/svh):

- **File list**: define/clean up macros in order through the file list in the compile command.

  ```
  def.vh
  mod.sv
  undef.vh
  ```
- **Source `include`**: `include` the macros directly in the source, searched in order within the incdir list.

  ```verilog
  `include "def.vh"
  module mod;
  endmodule
  `include "undef.vh"
  ```
- **Single source file**: the synthesizer sees one assembled source file.

  ```verilog
  `include "def.vh"
  `include "mod.sv"
  `include "undef.vh"
  ```

The confusion caused by these coexisting approaches still troubles engineers today. Multi-file `include` is more common, but it cannot handle duplicate file names.
In general, **using `define` is not recommended**. For ports that are not needed, they are usually handled by tying off and floating.

**Packages**

The `package` keyword is a good replacement for `define` and is recommended.

Note that inside a package you should use `localparam`, because a package has no upper-level module, so these parameters **cannot be overridden**.
Like macros, the package imported by a given source file is fixed, so the same source code cannot be instantiated multiple times with different parameters.

In practical engineering experience, if you truly need to "instantiate the same module multiple times with different parameters" while also organizing the parameters via package/define,
you generally have to rely on scripts and additional tools to "pre-compile" and generate different versions of the source code.

**Splitting Config and Internal Packages (`import` + `export`)**

For IP delivery or team collaboration, you can split **integrator-configurable parameters** and **internal, read-only derived constants/types** into two separate `package`s. The internal package `import`s the config package and re-`export`s the required configuration items. This isolates edit permissions while allowing submodules to get all definitions via a single `import`:

```systemverilog
// my_ip_cfg_pkg.sv: integrator-facing config package (safe to modify)
package my_ip_cfg_pkg;
    localparam int DATA_W = 64;
    localparam int DEPTH  = 16;
endpackage

// my_ip_pkg.sv: internal IP package (do not modify during integration)
package my_ip_pkg;
    import my_ip_cfg_pkg::*;

    // Explicitly re-export config parameters needed by downstream submodules
    // Note: with wildcard `export my_ip_cfg_pkg::*;`, IEEE 1800 only exports
    // symbols that are actually referenced (or explicitly imported) in this package
    export my_ip_cfg_pkg::DATA_W;
    export my_ip_cfg_pkg::DEPTH;

    // Derived internal constants and types
    localparam int STRB_W = DATA_W / 8;
    localparam int PTR_W  = $clog2(DEPTH);

    typedef struct packed {
        logic [DATA_W-1:0] data;
        logic [STRB_W-1:0] strb;
    } my_ip_beat_t;
endpackage

// Submodules only need to import the internal package to access both config and derived items
module my_ip_sub import my_ip_pkg::*; (
    input  my_ip_beat_t      in_beat,
    output logic [PTR_W-1:0] rd_ptr
);
    // DATA_W / DEPTH as well as STRB_W / PTR_W / my_ip_beat_t are all directly visible
endmodule
```

## 3. Naming Style

Code should be self-documenting through precise signal naming, while discarding dogmatic prefix/suffix rules. The ultimate goal is readability and abstraction.

Do not overuse abbreviations. Use them only in the following cases:

1. Common domain knowledge: `clk`, `rst`, `qos`, `addr`, `en`, `_n`, etc.
2. Names defined by a standard bus.
3. Shared prefixes or suffixes for a related group of signals that communicate their relationship. Their meaning must be explained in a block comment.

### 3.1 Module Definitions

- **Prefix grouping**: submodules of a large module should inherit the logical prefix of their parent module.
- **One module per file**: except for cell libraries, each file should contain exactly one module.
- **Top level**: use the `_top` suffix when declaring the top-level module.
- `package`:
  - Use the `_pkg` suffix when declaring the package.
- `interface`:
  - Use the `_if` suffix when declaring the interface.
  - Do not use the `_if` suffix when declaring a port.
  - Do not use the `_if` suffix when instantiating it.

### 3.2 Type Definitions

- `type`:
  - Use the `_t` suffix when declaring the type.
  - Do not use the `_t` suffix when declaring a port.
  - Do not use the `_t` suffix when instantiating it.
- `modport`:
  - Use the `_mp` suffix when declaring the modport.
  - Do not use the `_mp` suffix when declaring a port.
- `enum`:
  - Define it via `typedef` and use the `_e` suffix when declaring it.
  - Do not use the `_e` suffix when declaring a port.
- `struct packed`:
  - Define it via `typedef` and use the `_t` or `_s` suffix when declaring it.
  - Do not use the `_t` or `_s` suffix when declaring a port.

### 3.3 Constants and Macros

- **Constants**: use only `localparam` and `parameter`. They should be named in `ALL_CAPS_WITH_UNDERSCORES`.
  - **Explicit types**: it is strongly recommended to give constants explicit data types (e.g., `parameter int WIDTH = 8` or `parameter bit [7:0] VAL = 8'hFF`) to reinforce strong type checking and prevent unintended implicit truncation during synthesis.
  - **Do not use the `string` type**: for parameters that store strings, **do not use SystemVerilog's `string` type**, because legacy Verilog modules cannot override it at instantiation.
    Use a sufficiently wide logic vector instead (e.g., `parameter logic [8*16-1:0] MODE = "DEFAULT"`).
- **Macros (`define`)**: also use `ALL_CAPS_WITH_UNDERSCORES`. They are discouraged for general constants.
  - _Allowed exception 1_: global control macros (e.g., `` `ifdef FPGA ``, assertion switches).
  - _Allowed exception 2_: large-scale, irregular repetitive code generation. Clean up with `` `undef `` at the end of the module.
- **Enumeration values**: also use `ALL_CAPS_WITH_UNDERSCORES`, and all enum names within the same enum must share the same prefix; `ST_` is the default.

### 3.4 Signal Naming

Always remember the key principle: signal names should reflect logical semantics, not attempt to dictate the hardware implementation. Avoid letting procedural refactors drive signal renaming.

- **Hierarchical consistency**: keep signal names consistent across hierarchy levels. Minimize renaming signals merely because they cross module boundaries.
- **Signal grouping**: discrete signals with strong functional correlation (e.g., `tx_valid`, `tx_ready`, `tx_data`) should share the same prefix or be collected into a `struct`.
- **Active-low**: any active-low signal should end with `_n`.
- **Clocks**: conventionally named `clk`.
- **Resets**: conventionally named `rst_n`, unless the protocol specifies otherwise, such as AMBA's `aresetn` or `presetn`.
- **Single-stage delaying (registering)**: to simply indicate a signal delayed by a fixed number of flip-flop cycles, use a suffix like `_d1`. When too many such markers accumulate in a design, switch to a consistent pipeline-stage numbering scheme instead.
- **Pipeline stages**: for long pipelines, use `_s{n}` to denote the stage at which a signal is computed or used, forming a clean regularity:
  - Combinational logic: `yyy_s{k} = f(xxx_s{k})`.
  - Registers: `zzz_s{k+1} <= zzz_s{k}`.
  - RAM: `read_addr_s{k}` -> `read_data_s{k+1}`

Avoid practices that Verilog-style code glorifies but that are not good ideas:

- **Avoid IO suffixes**: it is recommended to avoid adding `_i` and `_o` suffixes to module ports. This practice conflicts with hierarchical consistency.
- **Avoid `_d` / `_q` / `_reg` / `_ff`**: avoid mechanically appending `_d`, `_q`, `_ff`, etc. to signals to denote their physical implementation.
  - Some engineers append `_reg` to denote a software-configurable register (CSR). However, `reg` is ambiguous and can easily cause confusion or naming conflicts with flip-flop registers in the back-end flow — avoid it (prefer clearer tags such as `cfg_` or `csr_`).

### 3.5 Instance Naming

- Module instance names should use the `U_`, `u_`, `i_`, or `inst_` prefix.
- Generate block labels should use the `G_`, `g_`, or `gen_` prefix.

## 4. State Machines and Logic Separation

### 4.1 Sequential Logic and Combinational Logic

- **Cohesive merging**: for simple logic (a few `if` or `case` statements), write the combinational logic directly inside the `always` block.
- **More decision logic**: extract logic with more conditions (many `if`s, large `case` statements, mixed decisions) into standalone `always_comb` or `assign` blocks.
- **Reusable combinational logic**: extract frequently used complex logic into standalone `function`s, then call them from sequential or combinational logic.

### 4.2 Three-Block State Machine

When implementing a genuine FSM, follow the three-block structure:

1. **State type**: define the state with a typed enum: `typedef enum logic [x:0] {ST_IDLE, ST_RUN} state_e;`
2. **State variables**: use `state_e state;` and `state_e state_next;`.
3. **Structure**:
   - _Block 1 (sequential)_: `always_ff` updates `state <= state_next;`.
   - _Block 2 (combinational)_: `always_comb` computes `state_next` with `case (state)`.
   - _Block 3 (outputs)_: logic that computes the outputs based on `state`.

## 5. Simulation/Synthesis Consistency

### 5.1 always_comb

**`always_comb` is mandatory; `always @*` is prohibited**. `always @*` carries a risk of simulation/synthesis mismatch. For example, `always @* a = 1'b1;` may not trigger in some simulators.

### 5.2 case Statements and Qualifiers

- **`casex`/`casez` are prohibited**: they can cause severe **simulation/synthesis mismatches**. For example, in `casex(a)`, an `x` in signal `a` (e.g., an uninitialized state) is treated as a wildcard, causing dangerous unintended matches in simulation that do not exist in hardware. Use `case (...) inside` combined with `?` to express don't-care bits.
- **Explicit qualifiers**: use `unique` (exactly 1 match), `priority` (at least 1 match), or `unique0` (0 or 1 match) to catch logic errors through tool warnings/errors rather than debugging simulation results.

### 5.3 X Propagation

Beware of simulation/synthesis mismatches caused by control signals entering the X state in `case` and `if` constructs. Even SystemVerilog has no perfect solution at the language level. When simulating with EDA tools, make sure X-propagation options are enabled and select X-pessimism mode.

### 5.4 CDC

Clock domain crossing (CDC) requires asynchronous sampling circuits. In zero-delay RTL simulation, asynchronous sampling always appears ideal. Detecting CDC bugs relies on:

1. Formal verification. Some lint tools can check the CDC circuit architecture directly.
2. Metastability injection in simulation.

At the same time, CDC imposes additional requirements in the back-end flow:

1. Adjust the number of stages according to the device and speed grade.
2. Check that the constraints are correctly added.
3. Other manual intervention.

The latter means that "hand-writing CDC circuits inline in the code" is prohibited. CDC circuits should instantiate modules from a mature CDC library, leveraging their standard structures and metastability-injection capabilities. If no such CDC library is available, at minimum the asynchronous sampling should be written as a standalone module.

## 6. ASIC PPA Optimization

For ASIC design, many of these best practices may differ significantly from earlier FPGA-oriented advice.

- **Asynchronous reset**: use asynchronous reset by default in ASICs (`or negedge rst_n`). This allows direct use of standard-cell flip-flops with asynchronous reset pins (avoiding the extra D-input MUX area of synchronous resets) and significantly eases back-end physical design and reset-tree timing closure.
  ```systemverilog
  always_ff @(posedge clk or negedge rst_n) begin
      if (!rst_n)          // The async reset condition MUST be written separately, never merged with sync conditions
          req_valid <= '0;
      else if (soft_clear) // If a soft reset exists
          req_valid <= '0;
      else ...
  end
  ```
- **No reset needed**: non-control data signals whose validity is qualified by a control flag such as `valid` (e.g., `data` or `payload`) usually **do not need a reset**, which saves significant ASIC area.
  - Storage cells inside RAMs cannot be directly reset.
  - Top-level module output ports should still be given deterministic reset values unless the protocol explicitly marks them as "don't-care" when idle/invalid.
  - Weigh the trade-off: if removing a reset leaves functionality completely intact, it is a worthwhile area optimization; if removing it forces you to add extra logic to maintain correctness, be cautious — the saved reset overhead rarely outweighs the cost of the added logic.
- **Fan-out**: in large module designs, avoid creating super control signals (such as soft resets/enables) that directly drive all registers, because such enormous fan-out causes routing congestion.
  - The correct approach is to generate local, secondary control signals from these global signals through a small number of local registers.
  - Another correct approach is to let the control signals propagate along with the datapath and pipeline.

## 7. Lint Cleanliness

- Always use `localparam` inside a `package`.
- The Lint dilemma of using `case` in `always_ff`: an "incomplete case" triggers a warning, but adding `default: b <= b;` triggers a "missing enable" warning during low-power analysis.
  1. `unique0`: in an `always_ff` block, if the register is only updated on specific matches (0 or 1 match), use `unique0 case`.
  2. `default: ;`: for scenarios where zero or more matches are allowed, write an empty default like this, or use `default: begin end`.
  3. Alternatively, implement it with an `if` statement.
- `function`s should be explicitly declared with `automatic` lifetime.
- Pre-process the signals involved in computations with static casts to unify their widths and signedness. This avoids many false-positive lint warnings.

### 7.1 Do Not Use `-Wall`

**Unless explicitly required by project guidelines, never turn on `-Wall` on your own.**

In RTL development, lint rule sets are full of mutually contradictory and overly pedantic checks. The noise produced by `-Wall` (or similar "enable-all-warnings" flags) is only a secondary annoyance; the truly fatal problem is the mountain of junk code and anti-patterns written solely to appease those warnings.
Many lint rules effectively get in the way of writing clean, readable code. Well-crafted RTL does not endlessly chase over-engineering by introducing an unbounded number of parameters and types; instead, it smartly relies on the language's own conversion rules and trusts the synthesizer's automatic pruning.

## 8. Syntax Compatibility

Support for SystemVerilog syntax is already quite mature across both commercial and open-source compilers. However, because some hardware emulators and legacy tool flows still rely on older compiler front-ends, the following practices must still be explicitly prohibited.

### 8.1 No Extracting Parameters from Interface Instances for Synthesizable Code

Defining and using `parameter`s *inside* an `interface` is completely legal. However, **extracting parameters from an interface instance in external synthesizable logic** is strictly forbidden. This pattern has poor compatibility across synthesis tools and frequently causes serious bugs by conflicting with the compiler's elaboration order.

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
    logic [rx_bus.DATA_W-1:0] local_data;       // Forbidden!
    localparam int DATA_W = $bits(rx_bus.data); // Forbidden!
    // DATA_W depends on an interface instance parameter; this poses compatibility hazards in synthesizable code and must be avoided
endmodule
```

### 8.2 Wrap Unsynthesizable Debug Code in Preprocessor Macros

Synthesizers are normally expected to ignore unsynthesizable debug constructs, yet some synthesis tools will still abort with an error. Always guard such code with preprocessor macros.
If the project already defines global macros such as `SIMULATION` or `SYNTHESIS`, follow the project convention. If there is no established project convention, take the conservative `` `ifdef SIMULATION `` approach so that debug code is only compiled during simulation:

```systemverilog
`ifdef SIMULATION
    // 1. Concurrent assertion: check protocol invariants with property + assert property
    property p_req_stable;
        @(posedge clk) disable iff (!rst_n)
        (req_valid && !req_ready) |=> req_valid;
    endproperty
    a_req_stable : assert property (p_req_stable)
        else $error("req_valid dropped before req_ready!");

    // 2. Parameter check block: validate configuration constraints at simulation startup
    initial begin
        assert (DEPTH >= 2 && (DEPTH & (DEPTH - 1)) == 0)
            else $fatal(1, "DEPTH (%0d) must be a power of 2 and >= 2!", DEPTH);
    end

    // 3. Debug probe: count handshakes in an `always` block for waveform observation only
    int unsigned dbg_req_cnt;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            dbg_req_cnt <= 0;
        else if (req_valid && req_ready)
            dbg_req_cnt <= dbg_req_cnt + 1;
    end
`endif
```

### 8.3 Do Not Use Array Manipulation / Reduction Methods

IEEE 1800 (§7.12) defines a set of built-in array manipulation and reduction methods, such as:

- Reduction methods: `.sum()`, `.product()`, `.and()`, `.or()`, `.xor()`
- Locator and ordering methods: `.min()`, `.max()`, `.find()`, `.unique()`, `.sort()`, etc.

These methods are **generally unsynthesizable** in RTL. Although a few newer synthesizers permit calling `.sum()` or `.max()` inside compile-time constant expressions (`parameter` / `localparam`), many synthesis tools and older compiler front-ends reject them outright with an error.

Therefore, unless explicitly permitted by project guidelines and verified across the entire tool flow, **do not use array methods in RTL**. Instead, write a small `function automatic` to solve the problem — it is portable and fully synthesizable in both constant expressions and combinational logic:

```systemverilog
localparam int CH_WEIGHTS [4] = '{ 1, 2, 4, 8 };

// Discouraged: synthesizer support for .sum() varies wildly and often errors out
// localparam int TOTAL_WEIGHT = CH_WEIGHTS.sum();

// Recommended: write a concise `function automatic` — 100% portable for both constants and combinational logic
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
