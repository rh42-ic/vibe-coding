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
logic       [KN-1:0][W1-1:0] sig1;
my_struct_t [KN-1:0]         state;

always_ff @(posedge clk) begin
    for (int k = 0; k < KN; k++) begin
        sig1[k] ...
    end
end

always_comb begin
    for (int k = 0; k < KN; k++) begin
        if (state[k].last)
            ...
    end
end
```

Hardware is spatially parallel. Bundling signals and logic together per channel or unit (Array of Structs, AoS / lane-based encapsulation) is the right pattern.

Correct pattern: emphasize logical cohesion by completing cohesive functionality inside a submodule or a `generate` block:

```systemverilog
my_struct_t [KN-1:0] state; // Exposed external signal

for (genvar k = 0; k < KN; k++) begin : g_blk1

    type1_t sig1; // Internal local signal, no need to expose
    my_struct_t this_state;

    assign this_state = state[k];

    always_ff @(posedge clk) begin
        sig1 ...
    end

    always_comb begin
        if (this_state.last)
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
      a <= b[c[d]][e]; // 🙅‍♂️ Do not write [] nesting hell like this

  assign xxx_index = c[d]; // Zero hardware cost; give it a self-documenting signal name
  ...
  ```
- Preprocess inside `generate for` to avoid `[]` clutter across the block:
  ```systemverilog
  for (genvar i = 0; i < NUM; i++) begin : G_BLK
      // Extract clean local parameters up front
      localparam int BUS_ID = ID_TABLE[i];

      // Declare intermediate signals like this to improve readability
      // In an HDL, an extra assign has zero hardware cost
      my_struct_t this_state;
      assign this_state = state[i];

      // Clean references
      assign tran_valid = this_state.valid;
      assign tran_is_wr = this_state.is_write;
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

// Module description, explaining the module's role
//

module my_mod import my_pkg::*; #(
    // Type description: its definition and purpose
    type my_type = logic [7:0]  ,
    // Parameter description: its definition, purpose, and valid range
    parameter my_type my_param0 = 1 ,
    // Structural-selection parameterization; a bit vector stores the string for compatibility with Verilog callers
    // "IMPL_ONE" : description of implementation 1
    // "IMPL_TWO" : description of implementation 2
    parameter bit [255:0] my_param1 = "IMPL_ONE"
) (
    // Signal group 0, signal description
    input   logic               clk     ,   // If the clock has a standard protocol name (e.g., aclk), prefer the standard name
    input   logic               rst_n   ,   // If the reset has a standard protocol name (e.g., aresetn), prefer the standard name

    // Signal group description
    input   logic               my_port1,   // Detailed signal description
    output  my_type             my_port2,   // Signal description

    // interface description
    // Constraints on my_if instantiation parameters (if any)
    my_if.my_mp                 my_port3    // Signal description
);

// ============================ Define ============================
// Definition section: holds macro definitions, localparams, and typedefs

// ============================ Declare ============================
// Signal declaration section; signals are grouped by the function they serve
//

// ============================ functions ============================
// Function definition section, if any
// function automatic my_type fn_my_func;

// ============================ Section A ============================
// Partitions organized by functional logic

// ============================ Section B ============================

// ============================ Assertions ============================
// Add debug assertions

endmodule

```

### 2.2 Type Definitions, Declarations, and Procedural Blocks

Legacy Verilog code that lacks type abstraction and is littered with bare `wire [W-1:0]` declarations has poor readability and is difficult to maintain.

- **`logic` type**: use `logic` for all standard signals. Use `wire` sparingly, only for tri-state or multi-driver signals. The use of `reg` is prohibited.
- **Procedural blocks**: use `always_comb`, `always_ff`, and `always_latch`.

Combined with the `typedef` keyword and `type` parameters, defining types before declaring signals significantly improves code readability.

#### 2.2.1 Static Type Casting

Legacy Verilog has an annoying problem: in the example below, if you do not know how parameters `A` and `B` will be overridden, yet you know the assignment is semantically safe, how do you assign `b` to `a`?

```verilog
wire [A-1:0] a;
wire [B-1:0] b;

assign a = b;         // Triggers a severe lint warning when B > A
assign a = b[A-1:0];  // Syntax/elaboration error when B < A

always @(posedge clk)
    b <= b + 3;       // 3 defaults to 32-bit wide, causing a lint width-mismatch warning
```

The right approach in SystemVerilog:

```systemverilog
typedef logic [A-1:0] data_a_t;
typedef logic [B-1:0] data_b_t; // Good habit: define types first

data_a_t a;
data_b_t b;

assign a = data_a_t'(b); // Clearly expresses intent: truncate upper bits or zero-extend

always_ff @(posedge clk) begin
    b <= b + data_b_t'(3); // Clearly expresses bit-width intent
end
```

Static type casting is also much cleaner for comparisons and arithmetic across different bit widths:

```systemverilog
d8b_t  num8;
d10b_t num10;

// Stop writing ugly { 2'b0, num8 }
// And do not compare directly, which produces lint noise
assign cmp = num10 < d10b_t'(num8);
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
assign masked_load = payload & mask;
```

#### 2.3.2 `packed array`

```verilog
// Legacy Verilog pattern (discouraged)
assign wdata[i*8+:8] = 0;
```

Use `packed array` to write reliable, readable code:

```systemverilog
// Cleaner multidimensional array indexing; stop writing [i*8+:8]
logic [WB-1:0][7:0] wdata;
```

In most simulators, waveform dumping **does not capture unpacked arrays (often referred to as MDAs, multi-dimensional arrays, in EDA tools)** by default. This makes sense because RAMs are typically declared as unpacked arrays: dumping them slows down simulation and consumes huge amounts of disk space, and since a RAM is fundamentally a pure storage array whose contents do not change spontaneously after being written, omitting them by default is reasonable. In SystemVerilog, you should still use unpacked arrays to model RAMs. However, in the Verilog era, any array was caught by this rule even when it was not a RAM at all. In SystemVerilog, if you want an array signal to be captured in waveforms by default, use a `packed array`:

```systemverilog
my_state_t [MAX_BANK-1:0][NUM_PER_BANK-1:0] state; // Captured by default and properly expanded in the waveform viewer
```

#### 2.3.3 Useless `packed union`

SystemVerilog syntax requires every member of a `packed union` to have the exact same bit width, which makes it rarely usable; manually padding dummy bits just to satisfy this rule defeats the purpose.
Furthermore, in an HDL, `assign a = b;` has **zero hardware cost** after synthesis (it is simply wire aliasing or a view mapping). Consequently, `packed union` has no real reason to exist in synthesizable RTL — **do not** use it.
When you need to interpret the same data through different views, write it like this instead:

```systemverilog
// The right way to express a union-like view
logic [15:0][7:0] the_word;
data_s the_word_as_data;
cmd_s  the_word_as_cmd;

assign the_word_as_data = data_s'(the_word);
assign the_word_as_cmd  = cmd_s'(the_word);

always_comb begin
    wstrb = the_word_as_data.strb;
    addr  = the_word_as_cmd.addr;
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

- **No extracting parameters from interface instances for synthesizable code**: defining and using `parameter`s _inside_ an `interface` is completely legal.
  However, **extracting parameters from an interface instance in external synthesizable logic** is strictly forbidden. This behavior has very poor compatibility across synthesis tools,
  and frequently causes serious bugs by conflicting with the compiler's elaboration order.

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
      logic [my_port.WIDTH-1:0] my_signal;          // Forbidden!
      localparam int WIDTH = $bits(my_port.my_vec); // Forbidden!
      // WIDTH depends on an interface instance parameter; this poses compatibility hazards in synthesizable code and must be avoided
  endmodule
  ```

- **Syntax prohibits specifying interface parameters at module port declarations**: an `interface`'s `parameter`s are overridden when instantiated at the upper level and cannot be specified when declaring a `modport` port on a module.
  This is an inherent syntax limitation of SystemVerilog. Therefore, you should document the parameter constraints clearly in the port comments for upper-level integrators, and pair them with assertions to check validity at simulation initialization.

  ```systemverilog
  module my_mod (
      // m_axi parameter constraints:
      //   AXI_ID_WIDTH   >= 7
      //   AXI_ADDR_WIDTH >= 32
      //   AXI_DATA_WIDTH == 64
      axi4_if.my_mp m_axi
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
  logic cond1, cond2;
  logic [7:0] cond3;

  // Forward matching: each branch condition is crystal clear, replacing deep nesting
  always_comb begin
      case ({ cond1, cond2, cond3 }) inside
          { 2'b00, 8'h?? } : out1 = 1'b1; // Comment explaining the branch intent
          { 2'b1?, 8'h00 } : out1 = 1'b0;
          default          : out1 = 1'b0;
      endcase
  end

  // Reverse matching: ideal for priority-encoded logic
  always_ff @(posedge clk) begin
      priority case (1'b1)
          cond1          : out2 <= 1'b1;
          cond2          : out2 <= 1'b0;
          cond3 == 8'h00 : out2 <= 1'b0;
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

**Macros**

Verilog inherits C-style macro definitions (`define`). Because macros are pure text processing, they are the only way to directly parameterize whether a port exists.

However, the IEEE standard is ambiguous about the scope of macros — the "compilation unit" — which has led compilers to adopt two behaviors:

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
- **Pipeline stages**: for long pipelines, use `_s{n}` to denote the stage at which a signal is computed or used, forming a clean regularity:
  - Combinational logic: `yyy_s{k} = f(xxx_s{k})`.
  - Registers: `zzz_s{k+1} <= zzz_s{k}`.
  - RAM: `read_addr{k}` -> `read_data{k+1}`

Avoid practices that Verilog-style code glorifies but that are not good ideas:

- **Avoid IO suffixes**: it is recommended to avoid adding `_i` and `_o` suffixes to module ports. This practice conflicts with hierarchical consistency.
- **Avoid `_d` / `_q` / `_reg`**: it is recommended to avoid mechanically appending `_d` and `_q` suffixes to signals. Declarations should not care about the physical implementation. The `_reg` suffix is prohibited to prevent conflicts with the back-end flow.

### 3.5 Instance Naming

- Module instance names should use the `U_`, `u_`, `i_`, or `inst_` prefix.
- Generate block labels should use the `G_`, `g_`, or `gen_` prefix.

## 4. State Machines and Logic Separation

### 4.1 Sequential Logic and Combinational Logic

- **Cohesive merging**: for simple logic (a few `if` or `case` statements), write the combinational logic directly inside the `always_ff` block.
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
- **No reset needed**: data signals whose validity is qualified by a control flag such as `valid` (e.g., `data` or `payload`) usually **do not need a reset**, which saves significant ASIC area and routing resources. Registers inside RAMs are also typically not reset.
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
