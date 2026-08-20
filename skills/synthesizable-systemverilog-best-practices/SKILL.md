---
name: synthesizable-systemverilog-best-practices
description: "Best practices for writing synthesizable, modern, well-structured SystemVerilog RTL. Trigger this skill whenever the user asks to write a new Verilog RTL module, refactor, or review existing SystemVerilog RTL. Note: this skill does **not** apply when writing verification code such as testbenches."
---

# Synthesizable SystemVerilog Best Practices

This skill enforces a modern, highly abstract, and well-structured SystemVerilog RTL coding style. It explicitly discards outdated Verilog-2001 habits in favor of advanced SystemVerilog features to write elegant, highly cohesive, and self-documenting code.

When writing or reviewing RTL, follow these principles in order of priority.

## 1. Modern SystemVerilog

## 1.1 Structured Development, Architecture First

Take a top-down approach before writing the core logic:

1. **Design the `package`s and `interface`s first.**
2. **Prototype the top module** to establish its architectural boundaries.
3. **Fill in the logic** (control, datapath, state machine).
4. **Write concurrent `assert` statements.**
5. **Automated formatting**: focus on semantic correctness. Let automated lint and formatting tools (e.g., Verible) handle whitespace and alignment.

## 1.2 Write Elegant, Synthesizable SystemVerilog

**Clarifying a common misconception**:

- **Myth**: Verilog is the synthesizable hardware description language (HDL), whereas SystemVerilog is strictly a verification language.
- **Fact**: Both Verilog and SystemVerilog are hybrid languages designed for the dual purpose of hardware design (HDL) and RTL verification. SystemVerilog is the legitimate evolution and successor of Verilog. In fact, the early revisions of the SystemVerilog specification focused almost entirely on improving synthesizable RTL design constructs; the advanced verification features were only introduced in later revisions.

While guaranteeing 100% synthesizability, we should maximize the level of abstraction in our code. You may have heard of legacy coding guidelines that require `_i` and `_o` suffixes on ports and a `_q` suffix on register outputs. Forget these ugly "patches"; they are relics of an era when early Verilog lacked expressiveness.

1. Signal declarations do not need to state their physical implementation; the implementation is determined by the procedural block.
2. Multi-bit types, data structures, and enumerated constants should be defined first with `typedef` before use.
3. The purpose of signal declarations and type definitions is to reflect their semantics as faithfully as possible. Naming, prefixes, and suffixes should all serve that goal.
4. Use packed data structures and interfaces to bundle signals, reducing scattered loose wires.
5. Keep submodule sizes in check: modules exceeding 1,000 lines are prohibited unless there is a justified reason.
6. Control the number of ports on submodules; use interfaces and structs to reduce the port count.

## 1.3 Parameterization Done Right

Unlike software languages, an HDL is expanded/unrolled into a deterministic circuit at synthesis time. Parameterization has always had two approaches:

- **Additive**: use syntax that makes the code unroll at synthesis time. HDL `for` loops are heavily restricted; they must be statically fully unrollable before runtime.
- **Subtractive**: describe the full circuit directly for the maximum case, and let the synthesizer trim it during logic optimization by tying some inputs to constants and discarding some outputs.

Neither approach is inherently superior; they are often used together, with the goal of parameterizing with **the best readability**. This means that, unlike the strict "Don't Hardcode", "Don't Repeat Yourself", and "Avoid Magic Numbers" principles of the software world, **no** such absolute taboos exist in the synthesizable-design world — each case must be judged on its merits.

For example, the same functionality can be written either as a directly unrolled `case` or as a `for` loop; this requires engineering judgment. For instance:

- A `for` loop with a very long `if` nested directly inside: if the iterations differ greatly in form from one another, a `for` loop is probably not a good fit.
- A `case` with a manageable number of entries, whose unused entries can be trimmed: `case` is more readable, more intuitive, and easier to debug and to collect coverage on.
- A `for` loop where each iteration's condition depends on the results of other iterations: the `for` form becomes obscure and hard to debug.

Principle: parameterize for functionality and good readability — **do not parameterize for the sake of parameterizing**. Choose flexibly between the additive and subtractive approaches.

## 1.4 Commenting Guidelines

High-quality comments should supplement the code, not translate it line by line. The core principles are the following four:

1. **Module header comment**: every `module` must include a header comment clearly stating the module's overall functionality, design intent, and usage constraints.
2. **Port and parameter comments**: every `parameter` and `port` declaration must be accompanied by a concise comment describing its purpose, valid range, or protocol association.
3. **Logic partitioning**: internal logic should be partitioned sensibly, with a prominent separator and title for each partition to improve code readability and structure.
4. **Self-documenting code**: avoid meaningless, obvious, repetitive comments for every signal or procedural block. Prefer precise naming and logically structured data types to make the code "self-documenting". Reserve comments for explaining complex algorithms, special design trade-offs, or high-level architectural intent.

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

### 2.1 Declarations and Procedural Blocks

- **`logic` type**: use `logic` for all standard signals. Use `wire` sparingly, only for tri-state or multi-driver signals. The use of `reg` is prohibited.
- **Procedural blocks**: use `always_comb`, `always_ff`, and `always_latch`.

### 2.2 Packed Data Structures

Modern SystemVerilog encourages the use of structured types for data manipulation.

- **Packed structs are encouraged**: for logically related signals (e.g., packet headers, command packets), use `typedef struct packed`. Remember the ordering: the first signal declared in the struct occupies the MSB position.
- **Packed arrays are encouraged**: prefer multidimensional packed arrays (e.g., `[ROW-1:0][WIDTH-1:0] array_a`) over old-style flat bit vectors (e.g., `[WIDTH*ROW-1:0] vector_b`).
- **Bit equivalence**: packed types are physically equivalent to flat bit vectors. Direct assignment (`array_a = vector_b`) or interface connection works directly.
- **Natural indexing**: avoid manually computing bit offsets (e.g., `data[i*WIDTH +: WIDTH]`). Index elements of packed arrays or structs directly.

### 2.3 Package Management and Parameterization

Packages are the "single source of truth" for shared types, constants, and logic; they are very friendly to the synthesizer's elaboration stage.

- **Centralize parameter computation**: compute cross-module widths and depths centrally inside a package. Both direct computation and static `function`s are excellent approaches.
  - _Port width management_: when submodules do not need global parameter overrides, consider defining port-related widths in the package.
  - _Package import (header-file-style import)_: a package `import` can be placed directly in the module header rather than inside the module body. For example: `module my_module import my_pkg::*; ( input my_struct_t data_in );`
- **Hierarchical design**: avoid mixing raw configuration with derived logic. Put project-level static constants in a **config package**, and put derived widths, types, and functions in a **derived package** (the latter `import`s or `export`s the former).
- **Data abstraction**: a neat way to encapsulate logic is to pair `typedef struct packed` with synthesizable "methods" (`function`s) in the same package, achieving lightweight logic encapsulation.
- **Override strategy**: since package contents are statically fixed and cannot be overridden:
  - _Large SoCs_: consider generating the SystemVerilog code with external scripts and configuration files.
  - _Native syntax_: use "struct-typed parameterization" for structured module configuration (`parameter my_pkg::cfg_t CFG = my_pkg::DEFAULT_CFG`).
- **Exceptions**: in some situations, packages hit their limits:
  - _Few submodules_: with only a few submodules, there is no need for shared definitions; adding a package brings no benefit.
  - _Multiple instantiations with different parameters_: a package cannot override parameters. If a parameter must be overridden to different values multiple times across the chip, a package cannot solve the problem.

### 2.4 Interface Encapsulation

- **External buses**: prefer the standard `interface` definitions already available in the SoC RTL library (especially AMBA/SoC buses such as AXI and APB).
- **Modports**: define `modport`s inside the `interface` (e.g., `manager`, `subordinate`). When a module connects to an interface, specify the `modport` in its port list (e.g., `my_bus_if.subordinate bus`).
- **Data bundling**: for data-intensive interfaces, import the `packed struct` definitions inside the interface to keep the modports clean and logically grouped (leveraging the types from Section 1.1).
- **Internal communication**: for signal bundles shared globally between submodules, create dedicated internal `interface`s and distribute them via `modport`s. Avoid scattering loose wires at the top level.
- **Logic-free interfaces**: interfaces should focus on wire bundles and protocol definitions. Avoid placing complex combinational control logic inside an `interface` (concurrent assertion statements are allowed).
- **No extracting parameters from interface instances**: defining and using `parameter`s _inside_ an `interface` is perfectly legal. However, **extracting parameters from an interface instance in external logic** (e.g., `my_if.PARAM`, or using `$bits()` to get the width of a parameterized interface) is strictly forbidden. This behavior has very poor compatibility with some synthesis tools and frequently causes serious bugs by conflicting with the compiler's elaboration order.
- **Exceptions**: in some situations, interfaces hit their limits:
  - _Cannot connect to non-interface ports_: interfaces for non-standard buses should absolutely never appear on the top-level port list of a module; otherwise they only add integration hassle with no benefit.
  - _Not convenient for hardening into a hard core_: after the interface is expanded/flattened, its names change. If an interface appears at the top level of an IP to be hardened into a hard core, it causes trouble for the back-end flow. If such a situation truly arises, a wrapper module must be provided to flatten the interface into a flat-style port list.

### 2.5 Syntactic Sugar

- Simplified `function`: in modern SystemVerilog standards, `function`s no longer need nested `begin`/`end` blocks.
- Simplified `generate`: in modern SystemVerilog standards, the `generate`/`endgenerate` keywords are no longer required, though keeping them for compatibility with older tools is acceptable.
- Use `for (genvar i = 0; ...)` instead of declaring a `genvar` separately.
- In state machine development, constructs like `state inside {ST_IDLE, ST_RUN}` are an elegant way to express outputs.
- `signal ==? 3'b1??` elegantly implements don't-care bits.

## 3. Naming Style

Code should be self-documenting through precise signal naming, while discarding dogmatic prefix/suffix rules. The ultimate goal is readability and abstraction.

### 3.1 Module Definitions

- **Prefix grouping**: submodules of a large module should inherit the logical prefix of their parent module.
- **One module per file**: except for cell libraries, each file should contain exactly one module.
- **Packages**: use the `_pkg` suffix.
- **Interfaces**: use the `_if` suffix.
- **Top level**: top-level modules use the `_top` suffix.

### 3.2 Type Definitions

- `type` should use the `_t` suffix.
- `modport` should use the `_mp` suffix.
- `enum` should be defined via `typedef` and use the `_e` suffix.
- `struct` should be defined via `typedef` and use the `_t` or `_s` suffix.

### 3.3 Constants and Macros

- **Constants**: use only `localparam` and `parameter`. They should be named in `ALL_CAPS_WITH_UNDERSCORES`.
  - **Explicit types**: it is strongly recommended to give constants explicit data types (e.g., `parameter int WIDTH = 8` or `parameter logic [7:0] VAL = 8'hFF`) to reinforce strong type checking and prevent unintended implicit truncation during synthesis.
  - **Do not use the `string` type**: for parameters that store strings, **do not use SystemVerilog's `string` type**, because legacy Verilog modules cannot override it at instantiation. Use a sufficiently wide logic vector instead (e.g., `parameter logic [8*16-1:0] MODE = "DEFAULT"`).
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

- Module instance names should use the `U_` prefix.
- Generate block instance names should use the `G_` prefix.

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
2. Injecting sampling faults in simulation.

At the same time, CDC imposes additional requirements in the back-end flow:

1. Adjust the number of stages according to the device and speed grade.
2. Check that the constraints are correctly added.
3. Other manual intervention.

The latter means that "hand-writing CDC circuits inline in the code" is prohibited. CDC circuits should instantiate modules from a mature CDC library, leveraging their standard structures and fault-injection sampling capabilities. If no such CDC library is available, at minimum the asynchronous sampling should be written as a standalone module.

## 6. ASIC PPA Optimization

For ASIC design, many of these best practices may differ significantly from earlier FPGA-oriented advice.

- **Asynchronous reset**: use asynchronous reset by default (`or negedge rst_n`). This not only significantly reduces the difficulty of ASIC back-end physical design and saves area, it is also strongly recommended in modern FPGA designs (asynchronous resets make false-path constraints easier to set and avoid consuming dedicated resources such as global clock buffers (GBUF)).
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
