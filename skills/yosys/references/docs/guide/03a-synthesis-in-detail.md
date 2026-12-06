# Chapter 3.1: Synthesis in Detail

## Section Contents

- [Using Yosys (advanced) (p.49)](#using-yosys-advanced-p49)
- [3.1 Synthesis in detail (p.49)](#31-synthesis-in-detail-p49)
  - [3.1.1 Synth commands (p.49)](#311-synth-commands-p49)
    - [Packaged synth_* commands (p.49)](#packaged-synth_-commands-p49)
    - [General synthesis (p.49)](#general-synthesis-p49)
  - [3.1.2 Converting process blocks (p.50)](#312-converting-process-blocks-p50)
    - [Example (p.51)](#example-p51)
  - [3.1.3 FSM handling (p.53)](#313-fsm-handling-p53)
    - [FSM detection (p.54)](#fsm-detection-p54)
    - [FSM extraction (p.55)](#fsm-extraction-p55)
    - [FSM optimization (p.55)](#fsm-optimization-p55)
    - [FSM recoding (p.56)](#fsm-recoding-p56)
  - [3.1.4 Memory handling (p.56)](#314-memory-handling-p56)
    - [The memory command (p.56)](#the-memory-command-p56)
    - [Memory mapping (p.59)](#memory-mapping-p59)
    - [Supported memory patterns (p.59)](#supported-memory-patterns-p59)
  - [3.1.5 Optimization passes (p.71)](#315-optimization-passes-p71)
    - [The opt macro command (p.71)](#the-opt-macro-command-p71)
    - [Other optimizations (p.76)](#other-optimizations-p76)
  - [3.1.6 Technology mapping (p.76)](#316-technology-mapping-p76)
    - [Cell substitution (p.76)](#cell-substitution-p76)
    - [Subcircuit substitution (p.77)](#subcircuit-substitution-p77)
    - [Gate-level technology mapping (p.77)](#gate-level-technology-mapping-p77)
  - [3.1.7 The extract pass (p.78)](#317-the-extract-pass-p78)
    - [The wrap-extract-unwrap method (p.80)](#the-wrap-extract-unwrap-method-p80)
    - [Example: DSP48_MACC (p.83)](#example-dsp48_macc-p83)
  - [3.1.8 The ABC toolbox (p.92)](#318-the-abc-toolbox-p92)
    - [ABC: the unit delay model, simple and efficient (p.92)](#abc-the-unit-delay-model-simple-and-efficient-p92)
    - [ABC9: the generalised delay model, realistic and flexible (p.93)](#abc9-the-generalised-delay-model-realistic-and-flexible-p93)
    - [Setting up a flow for ABC9 (p.94)](#setting-up-a-flow-for-abc9-p94)
  - [3.1.9 Mapping to cell libraries (p.95)](#319-mapping-to-cell-libraries-p95)
    - [A simple counter (p.95)](#a-simple-counter-p95)
    - [Loading the design (p.96)](#loading-the-design-p96)
    - [Coarse-grain representation (p.96)](#coarse-grain-representation-p96)
    - [Logic gate mapping (p.98)](#logic-gate-mapping-p98)
    - [Mapping to hardware (p.98)](#mapping-to-hardware-p98)

---


# Using Yosys (advanced) (p.49)

While much of Yosys is focused around synthesis, there are also a number of other useful things that can
be accomplished with Yosys scripts or in an interactive shell. As such this section is broken into two parts:
Synthesis in detail expands on the Synthesis starter and goes into further detail on the major commands
used in synthesis; More scripting covers the ways Yosys can interact with designs for a deeper investigation.

## 3.1 Synthesis in detail (p.49)

Synthesis can generally be broken down into coarse-grain synthesis, and fine-grain synthesis. We saw this in
Synthesis starter where a design was loaded and elaborated and then went through a series of coarse-grain
optimizations before being mapped to hard blocks and fine-grain cells. Most commands in Yosys will target
either coarse-grain representation or fine-grain representation, with only a select few compatible with both
states.
Commands such as `proc`, `fsm`, and `memory` rely on the additional information in the coarse-grain repre-
sentation, along with a number of optimizations such as `wreduce`, `share`, and `alumacc`. `opt` provides
optimizations which are useful in both states, while `techmap` is used to convert coarse-grain cells to the
corresponding fine-grain representation.
Single-bit cells (logic gates, FFs) as well as LUTs, half-adders, and full-adders make up the bulk of the
fine-grain representation and are necessary for commands such as `abc` /`abc9`, `simplemap`, `dfflegalize`,
and `memory_map`.

### 3.1.1 Synth commands (p.49)


#### Packaged synth_* commands (p.49)

A list of all synth commands included in Yosys for different platforms can be found under Technology libraries.
Each command runs a script of sub commands specific to the platform being targeted. Note that not all of
these scripts are actively maintained and may not be up-to-date.

#### General synthesis (p.49)

In addition to the above hardware-specific synth commands, there is also prep - generic synthesis script.
This command is limited to coarse-grain synthesis, without getting into any architecture-specific mappings
or optimizations. Among other things, this is useful for design verification.
The following commands are executed by the `prep` command:
```
begin:
    hierarchy -check [-top <top> | -auto-top]
    optbarriers (if -barriers)
    proc [-ifx]
```

```
formal: (if -formal)
    setundef -undriven -anyseq a:anyseq
    setundef -undriven -anyconst a:anyconst
    setundef -undriven -allseq a:allseq
    setundef -undriven -allconst a:allconst
    peepopt -formalclk
    check
    setundef -undriven -anyseq
    check -assert
    memory_nordff
    async2sync (if -formal without multiclock)
    clk2fflogic -nopeepopt -nolower (if -formal multiclock)
    chformal -lower
    memory_map -formal (if -formal memmap)
    formalff -setundef -ff2anyinit -hierarchy
coarse:
    check
    flatten [-barriers] (if -flatten)
    future
    opt_expr -keepdc
    check
    opt_clean
    opt -noff -keepdc
    wreduce -keepdc [-memx]
    memory_dff (if -rdff)
    memory_memx (if -memx)
    opt_clean
    memory_collect
    opt -noff -keepdc -fast
    sort
check:
    stat
    check
```

Synthesis starter covers most of these commands and what they do.

### 3.1.2 Converting process blocks (p.50)

The Verilog frontend converts `always` -blocks to RTL netlists for the expressions and “processess” for the
control- and memory elements. The `proc` command then transforms these “processess” to netlists of RTL
multiplexer and register cells. It also is a macro command that calls the other `proc_*` commands in a sensible
order:
Listing 3.1: Passes called by `proc`
```
proc_clean # removes empty branches and processes
proc_rmdead # removes unreachable branches
proc_prune
proc_init # special handling of “initial” blocks
```

```
proc_arst # identifies modeling of async resets
proc_rom
proc_mux # converts decision trees to multiplexer networks
proc_dlatch
proc_dff # extracts registers from processes
proc_memwr
proc_clean # this should remove all the processes, provided all went fine
opt_expr -keepdc
```

After all the `proc_*` commands, `opt_expr` is called. This can be disabled by calling `proc -noopt`. For more
information about `proc`, such as disabling certain sub commands, see Converting process blocks.
Many commands can not operate on modules with “processess” in them. Usually a call to `proc` is the first
command in the actual synthesis procedure after design elaboration.

#### Example (p.51)

`docs/source/code_examples/synth_flow`.
Listing 3.2: `proc_01.v`
```verilog
module test(input D, C, R, output reg Q);
    always @(posedge C, posedge R)
        if (R)
            Q <= 0;
        else
            Q <= D;
endmodule
```

Listing 3.3: `proc_01.ys`
```
read_verilog proc_01.v
hierarchy -check -top test
proc ;;
```

Listing 3.4: `proc_02.v`
```verilog
module test(input D, C, R, RV,
            output reg Q);
    always @(posedge C, posedge R)
        if (R)
            Q <= RV;
        else
            Q <= D;
endmodule
```

Listing 3.5: `proc_02.ys`
```
read_verilog proc_02.v
hierarchy -check -top test
proc ;;
```

R
ARST
$4
C CLK Q Q
$ad ﬀ
D
D
RV
AD
R
ALOAD $4
Q Q
CLK $ald ﬀ
C
D
D
A
A
$2
C B Y
$mux
S
A
B
$4
E B Y Y
$mux
S
D
Listing 3.6: `proc_03.ys`
```
read_verilog proc_03.v
hierarchy -check -top test
proc ;;
```

Listing 3.7: `proc_03.v`
```verilog
module test(input A, B, C, D, E,
            output reg Y);
    always @ * begin
        Y <= A;
        if (B)
            Y <= C;
        if (D)
            Y <= E;
    end
endmodule
```


### 3.1.3 FSM handling (p.53)

The `fsm` command identifies, extracts, optimizes (re-encodes), and re-synthesizes finite state machines. It
again is a macro that calls a series of other commands:
Listing 3.8: Passes called by `fsm`
```
# Identify and extract FSMs:
fsm_detect
```

```
fsm_extract
# Basic optimizations:
fsm_opt
opt_clean
fsm_opt
# Expanding to nearby gate-logic (if called with -expand):
fsm_expand
opt_clean
fsm_opt
# Re-code FSM states (unless called with -norecode):
fsm_recode
# Print information about FSMs:
fsm_info
# Export FSMs in KISS2 file format (if called with -export):
fsm_export
# Map FSMs to RTL cells (unless called with -nomap):
fsm_map
```

See also FSM handling.
The algorithms used for FSM detection and extraction are influenced by a more general reported technique
[STGR10].

#### FSM detection (p.54)

The `fsm_detect` pass identifies FSM state registers. It sets the `fsm_encoding = "auto"` attribute on any
(multi-bit) wire that matches the following description:
- Does not already have the `fsm_encoding` attribute.
- Is not an output of the containing module.
- Is driven by single `$dff` or `$adff` cell.
- The `D` -Input of this `$dff` or `$adff` cell is driven by a multiplexer tree that only has constants or the
old state value on its leaves.
- The state value is only used in the said multiplexer tree or by simple relational cells that compare the
state value to a constant (usually `$eq` cells).
This heuristic has proven to work very well. It is possible to overwrite it by setting `fsm_encoding = "auto"`
on registers that should be considered FSM state registers and setting `fsm_encoding = "none"` on registers
that match the above criteria but should not be considered FSM state registers.
Note however that marking state registers with `fsm_encoding` that are not suitable for FSM recoding can
cause synthesis to fail or produce invalid results.

#### FSM extraction (p.55)

The `fsm_extract` pass operates on all state signals marked with the (`fsm_encoding != "none"`) attribute.
For each state signal the following information is determined:
- The state registers
- The asynchronous reset state if the state registers use asynchronous reset
- All states and the control input signals used in the state transition functions
- The control output signals calculated from the state signals and control inputs
- A table of all state transitions and corresponding control inputs- and outputs
The state registers (and asynchronous reset state, if applicable) is simply determined by identifying the
driver for the state signal.
From there the `$mux` -tree driving the state register inputs is recursively traversed. All select inputs are
control signals and the leaves of the `$mux` -tree are the states. The algorithm fails if a non-constant leaf that
is not the state signal itself is found.
The list of control outputs is initialized with the bits from the state signal. It is then extended by adding
all values that are calculated by cells that compare the state signal with a constant value.
In most cases this will cover all uses of the state register, thus rendering the state encoding arbitrary. If
however a design uses e.g. a single bit of the state value to drive a control output directly, this bit of the
state signal will be transformed to a control output of the same value.
Finally, a transition table for the FSM is generated. This is done by using the ConstEval C++ helper class
(defined in kernel/consteval.h) that can be used to evaluate parts of the design. The ConstEval class can be
asked to calculate a given set of result signals using a set of signal-value assignments. It can also be passed
a list of stop-signals that abort the ConstEval algorithm if the value of a stop-signal is needed in order to
calculate the result signals.
The `fsm_extract` pass uses the ConstEval class in the following way to create a transition table. For each
state:
1. Create a ConstEval object for the module containing the FSM
2. Add all control inputs to the list of stop signals
3. Set the state signal to the current state
4. Try to evaluate the next state and control output
5. If step 4 was not successful:
- Recursively goto step 4 with the offending stop-signal set to 0.
- Recursively goto step 4 with the offending stop-signal set to 1.
6. If step 4 was successful: Emit transition
Finally a `$fsm` cell is created with the generated transition table and added to the module. This new cell is
connected to the control signals and the old drivers for the control outputs are disconnected.

#### FSM optimization (p.55)

The `fsm_opt` pass performs basic optimizations on `$fsm` cells (not including state recoding). The following
optimizations are performed (in this order):
- Unused control outputs are removed from the `$fsm` cell.
- Control inputs that are connected to the same driver are merged.
- When a control input is driven by a control output, the control input is removed and the transition
table altered to give the same performance without the external feedback path.
- Entries in the transition table that yield the same output and only differ in the value of a single control
input bit are merged and the different bit is removed from the sensitivity list (turned into a don’t-care
bit).
- Constant inputs are removed and the transition table is altered to give an unchanged behaviour.
- Unused inputs are removed.

#### FSM recoding (p.56)

The `fsm_recode` pass assigns new bit pattern to the states. Usually this also implies a change in the width
of the state signal. At the moment of this writing only one-hot encoding with all-zero for the reset state is
supported.
The `fsm_recode` pass can also write a text file with the changes performed by it that can be used when
verifying designs synthesized by Yosys using Synopsys Formality.

### 3.1.4 Memory handling (p.56)


#### The memory command (p.56)

In the RTL netlist, memory reads and writes are individual cells. This makes consolidating the number of
ports for a memory easier. The `memory` pass transforms memories to an implementation. Per default that is
logic for address decoders and registers. It also is a macro command that calls the other common `memory_*`
passes in a sensible order:
Listing 3.9: Passes called by `memory`
```
opt_mem
opt_mem_priority
opt_mem_feedback
memory_bmux2rom
memory_dff
opt_clean
memory_share
opt_mem_widen
memory_memx (when called with -memx)
opt_clean
memory_collect
memory_bram -rules <bram_rules> (when called with -bram)
memory_map (skipped if called with -nomap)
```

Some quick notes:
- `memory_dff` merges registers into the memory read- and write cells.
- `memory_collect` collects all read and write cells for a memory and transforms them into one multi-port
memory cell.
- `memory_map` takes the multi-port memory cell and transforms it to address decoder logic and registers.
For more information about `memory`, such as disabling certain sub commands, see Memory handling.

#### Example (p.57)

`docs/source/code_examples/synth_flow`.
CLK CLK CLK $rdreg[0]
$d ﬀ Q DOUT
D $36 Q D
$d ﬀ e
EN mem[0]
A
DIN $25
B $mux Y
CLK
$37 mem[1] S
D $d ﬀ e Q
ADDR EN
Listing 3.10: `memory_01.ys`
```
read_verilog memory_01.v
hierarchy -check -top test
proc ;; memory; opt
```

Listing 3.11: `memory_01.v`
```verilog
module test(input CLK, ADDR,
            input [7: 0 ] DIN,
            output reg [7: 0 ] DOUT);
    reg [7: 0 ] mem [0: 1 ];
    always @(posedge CLK) begin
        mem[ADDR] <= DIN;
        DOUT <= mem[ADDR];
    end
endmodule
```

Listing 3.12: `memory_02.v`
```verilog
module test(
    input WR1_CLK, WR2_CLK,
    input WR1_WEN, WR2_WEN,
    input [7: 0 ] WR1_ADDR, WR2_ADDR,
    input [7: 0 ] WR1_DATA, WR2_DATA,
    input RD1_CLK, RD2_CLK,
    input [7: 0 ] RD1_ADDR, RD2_ADDR,
    output reg [7: 0 ] RD1_DATA, RD2_DATA
);
reg [7: 0 ] memory [0: 255 ];
always @(posedge WR1_CLK)
    if (WR1_WEN)
        memory[WR1_ADDR] <= WR1_DATA;
```

RD2_CLK
0:0 - 1:1
RD1_CLK 0:0 - 0:0
RD2_ADDR 7:0 - 15:8
7:0 - 7:0
RD1_ADDR RD_ADDR
2'00 RD_ARST
RD_CLK
2'11 RD_EN RD2_DATA
memory 15:8 - 7:0
RD_SRST $mem_v2 RD_DATA
7:0 - 7:0
WR1_WEN 2'00 WR_ADDR RD1_DATA
WR_CLK
WR2_WEN 8x 0:0 - 15:8 WR_DATA
8x 0:0 - 7:0 WR_EN
WR1_DATA
7:0 - 15:8
7:0 - 7:0
WR2_DATA
WR1_CLK 0:0 - 1:1
0:0 - 0:0
WR2_CLK
WR1_ADDR 7:0 - 15:8
7:0 - 7:0
WR2_ADDR
```
always @(posedge WR2_CLK)
    if (WR2_WEN)
        memory[WR2_ADDR] <= WR2_DATA;
always @(posedge RD1_CLK)
    RD1_DATA <= memory[RD1_ADDR];
always @(posedge RD2_CLK)
    RD2_DATA <= memory[RD2_ADDR];
endmodule
```

Listing 3.13: `memory_02.ys`
```
read_verilog memory_02.v
hierarchy -check -top test
proc ;; memory -nomap
opt -mux_undef -mux_bool
```


#### Memory mapping (p.59)

Usually it is preferred to use architecture-specific RAM resources for memory. For example:
```
memory -nomap
memory_libmap -lib my_memory_map.txt
techmap -map my_memory_map.v
memory_map
```

`memory_libmap` attempts to convert memory cells (`$mem_v2` etc) into hardware supported memory using a
provided library (`my_memory_map.txt` in the example above). Where necessary, emulation logic is added to
ensure functional equivalence before and after this conversion. `techmap -map my_memory_map``. v` then uses
`techmap` to map to hardware primitives. Any leftover memory cells unable to be converted are then picked
up by `memory_map` and mapped to DFFs and address decoders.
**Note:**
More information about what mapping options are available and associated costs of each can be found
by enabling debug outputs. This can be done with the `debug` command, or by using the `-g` flag when
calling Yosys to globally enable debug messages.
For more on the lib format for `memory_libmap`, see passes/memory/memlib.md

#### Supported memory patterns (p.59)

Note that not all supported patterns are included in this document, of particular note is that combinations
of multiple patterns should generally work. For example, wbe could be used in conjunction with any of
the simple dual port (SDP) models. In general if a hardware memory definition does not support a given
configuration, additional logic will be instantiated to guarantee behaviour is consistent with simulation.

#### Notes (p.60)


#### Memory kind selection (p.60)

The memory inference code will automatically pick target memory primitive based on memory geometry
and features used. Depending on the target, there can be up to four memory primitive classes available for
selection:
- FF RAM (aka logic): no hardware primitive used, memory lowered to a bunch of FFs and multiplexers
– Can handle arbitrary number of write ports, as long as all write ports are in the same clock
domain
– Can handle arbitrary number and kind of read ports
- LUT RAM (aka distributed RAM): uses LUT storage as RAM
– Supported on most FPGAs (with notable exception of ice40)
– Usually has one synchronous write port, one or more asynchronous read ports
– Small
– Will never be used for ROMs (lowering to plain LUTs is always better)
- Block RAM: dedicated memory tiles
– Supported on basically all FPGAs
– Supports only synchronous reads
– Two ports with separate clocks
– Usually supports true dual port (with notable exception of ice40 that only supports SDP)
– Usually supports asymmetric memories and per-byte write enables
– Several kilobits in size
- Huge RAM:
– Only supported on several targets:
∗ Some Xilinx UltraScale devices (UltraRAM)
· Two ports, both with mutually exclusive synchronous read and write
· Single clock
· Initial data must be all-0
∗ Some ice40 devices (SPRAM)
· Single port with mutually exclusive synchronous read and write
· Does not support initial data
∗ Nexus (large RAM)
· Two ports, both with mutually exclusive synchronous read and write
· Single clock
– Will not be automatically selected by memory inference code, needs explicit opt-in via ram_style
attribute
In general, you can expect the automatic selection process to work roughly like this:
- If any read port is asynchronous, only LUT RAM (or FF RAM) can be used.
- If there is more than one write port, only block RAM can be used, and this needs to be a hardware-
supported true dual port pattern
–. . . unless all write ports are in the same clock domain, in which case FF RAM can also be used,
but this is generally not what you want for anything but really small memories
- Otherwise, either FF RAM, LUT RAM, or block RAM will be used, depending on memory size
This process can be overridden by attaching a ram_style attribute to the memory:
- `(* ram_style = "logic" *)` selects FF RAM
- `(* ram_style = "distributed" *)` selects LUT RAM
- `(* ram_style = "block" *)` selects block RAM
- `(* ram_style = "huge" *)` selects huge RAM
It is an error if this override cannot be realized for the given target.
Many alternate spellings of the attribute are also accepted, for compatibility with other software.

#### Initial data (p.61)

Most FPGA targets support initializing all kinds of memory to user-provided values. If explicit initialization
is not used the initial memory value is undefined. Initial data can be provided by either initial statements
writing memory cells one by one of `$readmemh` or `$readmemb` system tasks. For an example pattern, see
sr_init.

#### Write port with byte enables (p.61)

- Byte enables can be used with any supported pattern
- To ensure that multiple writes will be merged into one port, they need to have disjoint bit ranges, have
the same address, and the same clock
- Any write enable granularity will be accepted (down to per-bit write enables), but using smaller
granularity than natively supported by the target is very likely to be inefficient (eg. using 4-bit bytes
on ECP5 will result in either padding the bytes with 5 dummy bits to native 9-bit units or splitting
the RAM into two block RAMs)
```
reg [31: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable[0 ])
                mem[write_addr][7: 0] <= write_data[7: 0 ];
        if (write_enable[1 ])
                mem[write_addr][15: 8] <= write_data[15: 8 ];
        if (write_enable[2 ])
                mem[write_addr][23: 16] <= write_data[23: 16 ];
        if (write_enable[3 ])
                mem[write_addr][31: 24] <= write_data[31: 24 ];
        if (read_enable)
                read_data <= mem[read_addr];
end
```


#### Simple dual port (SDP) memory patterns (p.62)


#### Asynchronous-read SDP (p.62)

- This will result in LUT RAM on supported targets
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk)
        if (write_enable)
                mem[write_addr] <= write_data;
assign read_data= mem[read_addr];
```


#### Synchronous SDP with clock domain crossing (p.62)

- Will result in block RAM or LUT RAM depending on size
- No behavior guarantees in case of simultaneous read and write to the same address
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge write_clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
end
always @(posedge read_clk) begin
        if (read_enable)
                read_data <= mem[read_addr];
end
```


#### Synchronous SDP read first (p.62)

- The read and write parts can be in the same or different processes.
- Will result in block RAM or LUT RAM depending on size
- As long as the same clock is used for both, yosys will ensure read-first behavior. This may require
extra circuitry on some targets for block RAM. If this is not necessary, use one of the patterns below.
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
        if (read_enable)
                read_data <= mem[read_addr];
end
```


#### Synchronous SDP with undefined collision behavior (p.62)

- Like above, but the read value is undefined when read and write ports target the same address in the
same cycle
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
        if (read_enable) begin
                read_data <= mem[read_addr];
        if (write_enable && read_addr == write_addr)
                // this if block
                read_data <= 'x;
        end
end
```

- Or below, using the no_rw_check attribute
```
(* no_rw_check *)
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
        if (read_enable)
                read_data <= mem[read_addr];
end
```


#### Synchronous SDP with write-first behavior (p.63)

- Will result in block RAM or LUT RAM depending on size
- May use additional circuitry for block RAM if write-first is not natively supported. Will always use
additional circuitry for LUT RAM.
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
        if (read_enable) begin
                read_data <= mem[read_addr];
                if (write_enable && read_addr == write_addr)
                        read_data <= write_data;
        end
end
```


#### Synchronous SDP with write-first behavior (alternate pattern) (p.63)

- This pattern is supported for compatibility, but is much less flexible than the above
```
reg [ADDR_WIDTH -1: 0 ] read_addr_reg;
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
        read_addr_reg <= read_addr;
end
assign read_data= mem[read_addr_reg];
```


#### Single-port RAM memory patterns (p.64)


#### Asynchronous-read single-port RAM (p.64)

- Will result in single-port LUT RAM on supported targets
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk)
        if (write_enable)
                mem[addr] <= write_data;
assign read_data= mem[addr];
```


#### Synchronous single-port RAM with mutually exclusive read/write (p.64)

- Will result in single-port block RAM or LUT RAM depending on size
- This is the correct pattern to infer ice40 SPRAM (with manual ram_style selection)
- On targets that don’t support read/write block RAM ports (eg. ice40), will result in SDP block RAM
instead
- For block RAM, will use “NO_CHANGE” mode if available
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[addr] <= write_data;
        else if (read_enable)
                read_data <= mem[addr];
end
```


#### Synchronous single-port RAM with read-first behavior (p.64)

- Will only result in single-port block RAM when read-first behavior is natively supported; otherwise,
SDP RAM with additional circuitry will be used
- Many targets (Xilinx, ECP5, . . . ) can only natively support read-first/write-first single-port RAM (or
TDP RAM) where the write_enable signal implies the read_enable signal (ie. can never write without
reading). The memory inference code will run a simple SAT solver on the control signals to determine
if this is the case, and insert emulation circuitry if it cannot be easily proven.
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[addr] <= write_data;
        if (read_enable)
                read_data <= mem[addr];
end
```


#### Synchronous single-port RAM with write-first behavior (p.65)

- Will result in single-port block RAM or LUT RAM when supported
- Block RAMs will require extra circuitry if write-first behavior not natively supported
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[addr] <= write_data;
        if (read_enable)
                if (write_enable)
                        read_data <= write_data;
                else
                        read_data <= mem[addr];
end
```


#### Synchronous read port with initial value (p.65)

- Initial read port values can be combined with any other supported pattern
- If block RAM is used and initial read port values are not natively supported by the target, small
emulation circuit will be inserted
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
reg [DATA_WIDTH -1: 0 ] read_data;
initial read_data= 'h1234;
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
        if (read_enable)
                read_data <= mem[read_addr];
end
```


#### Read register reset patterns (p.65)

Resets can be combined with any other supported pattern (except that synchronous reset and asynchronous
reset cannot both be used on a single read port). If block RAM is used and the selected reset (synchronous
or asynchronous) is used but not natively supported by the target, small emulation circuitry will be inserted.

#### Synchronous reset, reset priority over enable (p.66)

```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
        if (read_reset)
                read_data <= 'h1234;
        else if (read_enable)
                read_data <= mem[read_addr];
end
```


#### Synchronous reset, enable priority over reset (p.66)

```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
        if (read_enable)
                if (read_reset)
                        read_data <= 'h1234;
                else
                        read_data <= mem[read_addr];
end
```


#### Synchronous read port with asynchronous reset (p.66)

```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
end
always @(posedge clk, posedge read_reset) begin
        if (read_reset)
                read_data <= 'h1234;
        else if (read_enable)
                read_data <= mem[read_addr];
end
```


#### Asymmetric memory patterns (p.66)

To construct an asymmetric memory (memory with read/write ports of differing widths):
- Declare the memory with the width of the narrowest intended port
- Split all wide ports into multiple narrow ports
- To ensure the wide ports will be correctly merged:
– For the address, use a concatenation of actual address in the high bits and a constant in the low
bits
– Ensure the actual address is identical for all ports belonging to the wide port
– Ensure that clock is identical
– For read ports, ensure that enable/reset signals are identical (for write ports, the enable signal
may vary — this will result in using the byte enable functionality)
Asymmetric memory is supported on all targets, but may require emulation circuitry where not natively
supported. Note that when the memory is larger than the underlying block RAM primitive, hardware
asymmetric memory support is likely not to be used even if present as it is more expensive.

#### Wide synchronous read port (p.67)

```
reg [7: 0 ] mem [0: 255 ];
wire [7: 0 ] write_addr;
wire [5: 0 ] read_addr;
wire [7: 0 ] write_data;
reg [31: 0 ] read_data;
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
        if (read_enable) begin
                read_data[7: 0] <= mem[{read_addr, 2'b00 }];
                read_data[15: 8] <= mem[{read_addr, 2'b01 }];
                read_data[23: 16] <= mem[{read_addr, 2'b10 }];
                read_data[31: 24] <= mem[{read_addr, 2'b11 }];
        end
end
```


#### Wide asynchronous read port (p.67)

- Note: the only target natively supporting this pattern is Xilinx UltraScale
```
reg [7: 0 ] mem [0: 511 ];
wire [8: 0 ] write_addr;
wire [5: 0 ] read_addr;
wire [7: 0 ] write_data;
wire [63: 0 ] read_data;
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
end
assign read_data[7: 0]= mem[{read_addr, 3'b000 }];
assign read_data[15: 8]= mem[{read_addr, 3'b001 }];
assign read_data[23: 16]= mem[{read_addr, 3'b010 }];
assign read_data[31: 24]= mem[{read_addr, 3'b011 }];
assign read_data[39: 32]= mem[{read_addr, 3'b100 }];
assign read_data[47: 40]= mem[{read_addr, 3'b101 }];
```

```
assign read_data[55: 48]= mem[{read_addr, 3'b110 }];
assign read_data[63: 56]= mem[{read_addr, 3'b111 }];
```


#### Wide write port (p.68)

```
reg [7: 0 ] mem [0: 255 ];
wire [5: 0 ] write_addr;
wire [7: 0 ] read_addr;
wire [31: 0 ] write_data;
reg [7: 0 ] read_data;
always @(posedge clk) begin
        if (write_enable[0 ])
                mem[{write_addr, 2'b00 }] <= write_data[7: 0 ];
        if (write_enable[1 ])
                mem[{write_addr, 2'b01 }] <= write_data[15: 8 ];
        if (write_enable[2 ])
                mem[{write_addr, 2'b10 }] <= write_data[23: 16 ];
        if (write_enable[3 ])
                mem[{write_addr, 2'b11 }] <= write_data[31: 24 ];
        if (read_enable)
                read_data <= mem[read_addr];
end
```


#### True dual port (TDP) patterns (p.68)

- Many different variations of true dual port memory can be created by combining two single-port RAM
patterns on the same memory
- When TDP memory is used, memory inference code has much less maneuver room to create requested
semantics compared to individual single-port patterns (which can end up lowered to SDP memory
where necessary) — supported patterns depend strongly on the target
- In particular, when both ports have the same clock, it’s likely that “undefined collision” mode needs
to be manually selected to enable TDP memory inference
- The examples below are non-exhaustive — many more combinations of port types are possible
- Note: if two write ports are in the same process, this defines a priority relation between them (if both
ports are active in the same clock, the later one wins). On almost all targets, this will result in a bit
of extra circuitry to ensure the priority semantics. If this is not what you want, put them in separate
processes.
– Priority is not supported when using the verific front end and any priority semantics are ignored.

#### TDP with different clocks, exclusive read/write (p.68)

```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk_a) begin
        if (write_enable_a)
                mem[addr_a] <= write_data_a;
        else if (read_enable_a)
```

```
                read_data_a <= mem[addr_a];
end
always @(posedge clk_b) begin
        if (write_enable_b)
                mem[addr_b] <= write_data_b;
        else if (read_enable_b)
                read_data_b <= mem[addr_b];
end
```


#### TDP with same clock, read-first behavior (p.69)

- This requires hardware inter-port read-first behavior, and will only work on some targets (Xilinx,
Nexus)
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable_a)
                mem[addr_a] <= write_data_a;
        if (read_enable_a)
                read_data_a <= mem[addr_a];
end
always @(posedge clk) begin
        if (write_enable_b)
                mem[addr_b] <= write_data_b;
        if (read_enable_b)
                read_data_b <= mem[addr_b];
end
```


#### TDP with multiple read ports (p.69)

- The combination of a single write port with an arbitrary amount of read ports is supported on all
targets — if a multi-read port primitive is available (like Xilinx RAM64M), it’ll be used as appropriate.
Otherwise, the memory will be automatically split into multiple primitives.
```
reg [31: 0 ] mem [0: 31 ];
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr] <= write_data;
end
assign read_data_a= mem[read_addr_a];
assign read_data_b= mem[read_addr_b];
assign read_data_c= mem[read_addr_c];
```


#### Patterns only supported with Verific (p.70)

The following patterns are only supported when the design is read in using the Verific front-end.

#### Synchronous SDP with write-first behavior via blocking assignments (p.70)

- Use sdp_wf for compatibility with Yosys Verilog frontend.
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr]= write_data;
        if (read_enable)
                read_data <= mem[read_addr];
end
```


#### Asymmetric memories via part selection (p.70)

- Build wide ports out of narrow ports instead (see wide_sr) for compatibility with Yosys Verilog fron-
tend.
```
reg [31: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
wire [1: 0 ] byte_lane;
wire [7: 0 ] write_data;
always @(posedge clk) begin
        if (write_enable)
                mem[write_addr][byte_lane * 8 +: 8] <= write_data;
        if (read_enable)
                read_data <= mem[read_addr];
end
```


#### Undesired patterns (p.70)


#### Asynchronous writes (p.70)

- Not supported in modern FPGAs
- Not supported in yosys code anyhow
```
reg [DATA_WIDTH -1: 0 ] mem [2 ** ADDR_WIDTH -1: 0 ];
always @ * begin
        if (write_enable)
                mem[write_addr]= write_data;
end
assign read_data= mem[read_addr];
```


### 3.1.5 Optimization passes (p.71)

Yosys employs a number of optimizations to generate better and cleaner results. This chapter outlines these
optimizations.

#### The opt macro command (p.71)

The Yosys pass `opt` runs a number of simple optimizations. This includes removing unused signals and cells
and const folding. It is recommended to run this pass after each major step in the synthesis script. This
macro command calls the following `opt_*` commands:
Listing 3.14: Passes called by `opt`
```
opt_expr
opt_merge -nomux
do
    opt_muxtree
    opt_reduce
    opt_merge
    opt_share (-full only)
    opt_dff (except when called with -noff)
    opt_hier (-hier only)
    opt_clean
    opt_expr
while <changed design>
```


#### Constant folding and simple expression rewriting - opt_expr (p.71)

This pass performs constant folding on the internal combinational cell types described in Internal cell library.
This means a cell with all constant inputs is replaced with the constant value this cell drives. In some cases
this pass can also optimize cells with some constant inputs.
Table 3.1: Const folding rules for `$_AND_` cells as used in `opt_expr`.
A-Input B-Input Replacement
any 0 0
0 any 0
1 1 1
X/Z X/Z X
1 X/Z X
X/Z 1 X
any X/Z 0
X/Z any 0
𝑎 1 𝑎
1 𝑏 𝑏
Table 3.1 shows the replacement rules used for optimizing an `$_AND_` gate. The first three rules implement
the obvious const folding rules. Note that ‘any’ might include dynamic values calculated by other parts of
the circuit. The following three lines propagate undef (X) states. These are the only three cases in which it
is allowed to propagate an undef according to Sec. 5.1.10 of IEEE Std. 1364-2005 [A+06].
The next two lines assume the value 0 for undef states. These two rules are only used if no other substitutions
are possible in the current module. If other substitutions are possible they are performed first, in the hope
that the ‘any’ will change to an undef value or a 1 and therefore the output can be set to undef.
The last two lines simply replace an `$_AND_` gate with one constant-1 input with a buffer.
Besides this basic const folding the `opt_expr` pass can replace 1-bit wide `$eq` and `$ne` cells with buffers or
not-gates if one input is constant. Equality checks may also be reduced in size if there are redundant bits in
the arguments (i.e. bits which are constant on both inputs). This can, for example, result in a 32-bit wide
constant like `255` being reduced to the 8-bit value of `8'11111111` if the signal being compared is only 8-bit
as in addr_gen module after opt_expr; clean of Synthesis starter.
The `opt_expr` pass is very conservative regarding optimizing `$mux` cells, as these cells are often used to
model decision-trees and breaking these trees can interfere with other optimizations.
Listing 3.15: example verilog for demonstrating `opt_expr`
```verilog
module uut(
    input a,
    output y, z
);
    assign y= a == a;
    assign z= a != a;
endmodule
```

A $2
Y z
B $ne
a
A $1
a Y y
B $eq
1'1 y
1'0 z
Fig. 3.1: Before and after `opt_expr`

#### Merging identical cells - opt_merge (p.72)

This pass performs trivial resource sharing. This means that this pass identifies cells with identical inputs
and replaces them with a single instance of the cell.
The option `-nomux` can be used to disable resource sharing for multiplexer cells (`$mux` and `$pmux`.) This
can be useful as it prevents multiplexer trees to be merged, which might prevent `opt_muxtree` to identify
possible optimizations.
Listing 3.16: example verilog for demonstrating `opt_merge`
```verilog
module uut(
    input [3: 0 ] a, b,
    output [3: 0 ] y, z
);
    assign y= a + b;
    assign z= b + a;
endmodule
```

A $2
b Y z
B $add
a A
$1
Y y
B $add
b
A $2
Y y z
B $add
a
Fig. 3.2: Before and after `opt_merge`

#### Removing never-active branches from multiplexer tree - opt_muxtree (p.73)

This pass optimizes trees of multiplexer cells by analyzing the select inputs. Consider the following simple
example:
Listing 3.17: example verilog for demonstrating `opt_muxtree`
```verilog
module uut(
    input a, b, c, d,
    output y
);
    assign y= a ? (a ? b: c): d;
endmodule
```

The output can never be `c`, as this would require `a` to be 1 for the outer multiplexer and 0 for the inner
multiplexer. The `opt_muxtree` pass detects this contradiction and replaces the inner multiplexer with a
constant 1, yielding the logic for `y = a ? b : d`.
d
c
A A
$1 $2
B Y B Y y
b $mux $mux
S S
a
c
d
A
$2
b B Y y
$mux
S
a
Fig. 3.3: Before and after `opt_muxtree`

#### Simplifying large MUXes and AND/OR gates - opt_reduce (p.74)

This is a simple optimization pass that identifies and consolidates identical input bits to `$reduce_and`
and `$reduce_or` cells. It also sorts the input bits to ease identification of shareable `$reduce_and` and
`$reduce_or` cells in other passes.
This pass also identifies and consolidates identical inputs to multiplexer cells. In this case the new shared
select bit is driven using a `$reduce_or` cell that combines the original select bits.
Lastly this pass consolidates trees of `$reduce_and` cells and trees of `$reduce_or` cells to single large
`$reduce_and` or `$reduce_or` cells.
These three simple optimizations are performed in a loop until a stable result is produced.

#### Merging mutually exclusive cells with shared inputs - opt_share (p.75)

This pass identifies mutually exclusive cells of the same type that:
a. share an input signal, and
b. drive the same `$mux`, `$_MUX_`, or `$pmux` multiplexing cell,
allowing the cell to be merged and the multiplexer to be moved from multiplexing its output to multiplexing
the non-shared input signals.
Listing 3.18: example verilog for demonstrating `opt_share`
```verilog
module uut(
    input [15: 0 ] a, b,
    input sel,
    output [15: 0 ] res,
);
    assign res= {sel ? a + b: a -b};
endmodule
```

A $2
a Y
B $sub
A
A $1 $3
b Y B Y res
B $add $mux
S
sel
a
$4
A Y
$neg
b A A $1
$7 Y
B Y B $add A
$mux
S $3 Y
B res
$mux
sel S
Fig. 3.4: Before and after `opt_share`
When running `opt` in full, the original `$mux` (labeled `$3`) is optimized away by `opt_expr`.

#### Performing DFF optimizations - opt_dff (p.75)

This pass identifies single-bit d-type flip-flops (`$_DFF_`, `$dff`, and `$adff` cells) with a constant data input
and replaces them with a constant driver. It can also merge clock enables and synchronous reset multiplexers,
removing unused control inputs.
Called with `-nodffe` and `-nosdff`, this pass is used to prepare a design for FSM handling.

#### Hierarchical optimization - opt_hier pass (p.76)

This pass considers the design hierarchy and propagates unused signals, constant signals, and tied-together
signals across module boundaries to facilitate optimization by other passes.

#### Removing unused cells and wires - opt_clean pass (p.76)

This pass identifies unused signals and cells and removes them from the design.

#### When to use opt or clean (p.76)

Usually it does not hurt to call `opt` after each regular command in the synthesis script. But it increases the
synthesis time, so it is favourable to only call `opt` when an improvement can be achieved.
It is generally a good idea to call `opt` before inherently expensive commands such as `sat` or `freduce`, as
the possible gain is much higher in these cases as the possible loss.
The `clean` command, which is an alias for `opt_clean` with fewer outputs, on the other hand is very fast
and many commands leave a mess (dangling signal wires, etc). For example, most commands do not remove
any wires or cells. They just change the connections and depend on a later call to clean to get rid of the
now unused objects. So the occasional`;;`, which itself is an alias for `clean`, is a good idea in every synthesis
script, e.g:
```
hierarchy; proc; opt; memory; opt_expr ;; fsm ;;
```


#### Other optimizations (p.76)

- Check Optimization passes for more.
- `abc` and `abc9`, see also: The ABC toolbox.

### 3.1.6 Technology mapping (p.76)

Previous chapters outlined how HDL code is transformed into an RTL netlist. The RTL netlist is still based
on abstract coarse-grain cell types like arbitrary width adders and even multipliers. This chapter covers how
an RTL netlist is transformed into a functionally equivalent netlist utilizing the cell types available in the
target architecture.
Technology mapping is often performed in two phases. In the first phase RTL cells are mapped to an
internal library of single-bit cells (see Gate-level cells). In the second phase this netlist of internal gate types
is transformed to a netlist of gates from the target technology library.
When the target architecture provides coarse-grain cells (such as block ram or ALUs), these must be mapped
to directly form the RTL netlist, as information on the coarse-grain structure of the design is lost when it is
mapped to bit-width gate types.

#### Cell substitution (p.76)

The simplest form of technology mapping is cell substitution, as performed by the techmap pass. This pass,
when provided with a Verilog file that implements the RTL cell types using simpler cells, simply replaces
the RTL cells with the provided implementation.
When no map file is provided, techmap uses a built-in map file that maps the Yosys RTL cell types to
the internal gate library used by Yosys. The curious reader may find this map file as `techlibs/common/`
`techmap.v` in the Yosys source tree.
Additional features have been added to techmap to allow for conditional mapping of cells (see Technology
mapping). This can for example be useful if the target architecture supports hardware multipliers for certain
bit-widths but not for others.
A usual synthesis flow would first use the techmap pass to directly map some RTL cells to coarse-grain cells
provided by the target architecture (if any) and then use techmap with the built-in default file to map the
remaining RTL cells to gate logic.

#### Subcircuit substitution (p.77)

Sometimes the target architecture provides cells that are more powerful than the RTL cells used by Yosys.
For example a cell in the target architecture that can calculate the absolute-difference of two numbers does
not match any single RTL cell type but only combinations of cells.
For these cases Yosys provides the extract pass that can match a given set of modules against a design and
identify the portions of the design that are identical (i.e. isomorphic subcircuits) to any of the given modules.
These matched subcircuits are then replaced by instances of the given modules.
The extract pass also finds basic variations of the given modules, such as swapped inputs on commutative
cell types.
In addition to this the extract pass also has limited support for frequent subcircuit mining, i.e. the process
of finding recurring subcircuits in the design. This has a few applications, including the design of new
coarse-grain architectures [GW13].
The hard algorithmic work done by the extract pass (solving the isomorphic subcircuit problem and frequent
subcircuit mining) is performed using the SubCircuit library that can also be used stand-alone without Yosys
(see SubCircuit).

#### Gate-level technology mapping (p.77)

On the gate-level the target architecture is usually described by a “Liberty file”. The Liberty file format is
an industry standard format that can be used to describe the behaviour and other properties of standard
library cells .
Mapping a design utilizing the Yosys internal gate library (e.g. as a result of mapping it to this representation
using the techmap pass) is performed in two phases.
First the register cells must be mapped to the registers that are available on the target architectures. The
target architecture might not provide all variations of d-type flip-flops with positive and negative clock edge,
high-active and low-active asynchronous set and/or reset, etc. Therefore the process of mapping the registers
might add additional inverters to the design and thus it is important to map the register cells first.
Mapping of the register cells may be performed by using the dfflibmap pass. This pass expects a Liberty file
as argument (using the -liberty option) and only uses the register cells from the Liberty file.
Secondly the combinational logic must be mapped to the target architecture. This is done using the external
program ABC via the abc pass by using the -liberty option to the pass. Note that in this case only the
combinatorial cells are used from the cell library.
Occasionally Liberty files contain trade secrets (such as sensitive timing information) that cannot be shared
freely. This complicates processes such as reporting bugs in the tools involved. When the information
in the Liberty file used by Yosys and ABC are not part of the sensitive information, the additional tool
yosys-filterlib (see yosys-filterlib) can be used to strip the sensitive information from the Liberty file.

### 3.1.7 The extract pass (p.78)

- Like the `techmap` pass, the `extract` pass is called with a map file. It compares the circuits inside the
modules of the map file with the design and looks for sub-circuits in the design that match any of the
modules in the map file.
- If a match is found, the `extract` pass will replace the matching subcircuit with an instance of the
module from the map file.
- In a way the `extract` pass is the inverse of the techmap pass.
Example code can be found in `docs/source/code_examples/macc`.
```
read_verilog macc_simple_test.v
hierarchy -check -top test ;;
```

a
A $1
Y
B $mul
A $2
b Y
B $add
A $3
c Y y
B $add
d
Fig. 3.5: before `extract`
```
extract -constports -map macc_simple_xmap.v ;;
```

Listing 3.19: `macc_simple_test.v`
```verilog
module test(a, b, c, d, y);
input [15: 0 ] a, b;
input [31: 0 ] c, d;
output [31: 0 ] y;
assign y= a * b + c + d;
endmodule
```

Listing 3.20: `macc_simple_xmap.v`
```verilog
module macc_16_16_32(a, b, c, y);
input [15: 0 ] a, b;
input [31: 0 ] c;
output [31: 0 ] y;
assign y= a * b + c;
endmodule
```

A $3
d
Y y
B $add
a
a
b b
$4
c macc_16_16_32
$2_Y y
c
Fig. 3.6: after `extract`
Listing 3.21: `macc_simple_test_01.v`
```verilog
module test(a, b, c, d, x, y);
input [15: 0 ] a, b, c, d;
input [31: 0 ] x;
output [31: 0 ] y;
assign y= a * b + c * d + x;
endmodule
```

a
A $1
Y
b B $mul
A $3
Y
B $add
A $4
c A $2 Y y
Y B $add
B $mul
x
d
Listing 3.22: `macc_simple_test_02.v`
```verilog
module test(a, b, c, d, x, y);
input [15: 0 ] a, b, c, d;
input [31: 0 ] x;
output [31: 0 ] y;
assign y= a * b + (c * d + x);
endmodule
```


#### The wrap-extract-unwrap method (p.80)

Often a coarse-grain element has a constant bit-width, but can be used to implement operations with a smaller
bit-width. For example, a 18x25-bit multiplier can also be used to implement 16x20-bit multiplication.
A way of mapping such elements in coarse grain synthesis is the wrap-extract-unwrap method:
wrap
Identify candidate-cells in the circuit and wrap them in a cell with a constant wider bit-width using
`techmap`. The wrappers use the same parameters as the original cell, so the information about the
original width of the ports is preserved. Then use the `connwrappers` command to connect up the
bit-extended in- and outputs of the wrapper cells.
extract
Now all operations are encoded using the same bit-width as the coarse grain element. The `extract`
command can be used to replace circuits with cells of the target architecture.
unwrap
The remaining wrapper cell can be unwrapped using `techmap`.
x A $4
Y y
B $add
c
a
d b
$5
c macc_16_16_32
$3_Y y
a
A $1
Y
B $mul
b
a
A $1
Y
b B $mul
A $4
c Y y
B $add
A $2
Y A $3
B $mul Y
B $add
d
x
a
a
b
b $5
c macc_16_16_32
$3_Y
y
y
c
a
b $6
d
c macc_16_16_32
y
x

#### Example: DSP48_MACC (p.83)

This section details an example that shows how to map MACC operations of arbitrary size to MACC cells
with a 18x25-bit multiplier and a 48-bit adder (such as the Xilinx DSP48 cells).
Preconditioning: `macc_xilinx_swap_map.v`
Make sure `A` is the smaller port on all multipliers
Listing 3.23: `macc_xilinx_swap_map.v`
```verilog
(* techmap_celltype= "$mul" *)
module mul_swap_ports (A, B, Y);
parameter A_SIGNED= 0;
parameter B_SIGNED= 0;
parameter A_WIDTH= 1;
parameter B_WIDTH= 1;
parameter Y_WIDTH= 1;
input [A_WIDTH -1: 0 ] A;
input [B_WIDTH -1: 0 ] B;
output [Y_WIDTH -1: 0 ] Y;
wire _TECHMAP_FAIL_= A_WIDTH <= B_WIDTH;
\$mul #(
        .A_SIGNED(B_SIGNED),
        .B_SIGNED(A_SIGNED),
        .A_WIDTH(B_WIDTH),
        .B_WIDTH(A_WIDTH),
        .Y_WIDTH(Y_WIDTH)
) _TECHMAP_REPLACE_ (
        .A(B),
        .B(A),
        .Y(Y)
);
endmodule
```

Wrapping multipliers: `macc_xilinx_wrap_map.v`
Listing 3.24: `macc_xilinx_wrap_map.v`
```verilog
(* techmap_celltype= "$mul" *)
module mul_wrap (A, B, Y);
parameter A_SIGNED= 0;
parameter B_SIGNED= 0;
parameter A_WIDTH= 1;
parameter B_WIDTH= 1;
parameter Y_WIDTH= 1;
input [A_WIDTH -1: 0 ] A;
input [B_WIDTH -1: 0 ] B;
```

```
output [Y_WIDTH -1: 0 ] Y;
wire [17: 0 ] A_18= A;
wire [24: 0 ] B_25= B;
wire [47: 0 ] Y_48;
assign Y= Y_48;
wire [1023: 0 ] _TECHMAP_DO_= "proc; clean";
reg _TECHMAP_FAIL_;
initial begin
        _TECHMAP_FAIL_ <= 0;
        if (A_SIGNED || B_SIGNED)
                _TECHMAP_FAIL_ <= 1;
        if (A_WIDTH < 4 || B_WIDTH < 4)
                _TECHMAP_FAIL_ <= 1;
        if (A_WIDTH > 18 || B_WIDTH > 25)
                _TECHMAP_FAIL_ <= 1;
        if (A_WIDTH * B_WIDTH < 100)
                _TECHMAP_FAIL_ <= 1;
end
\$__mul_wrapper #(
        .A_SIGNED(A_SIGNED),
        .B_SIGNED(B_SIGNED),
        .A_WIDTH(A_WIDTH),
        .B_WIDTH(B_WIDTH),
        .Y_WIDTH(Y_WIDTH)
) _TECHMAP_REPLACE_ (
        .A(A_18),
        .B(B_25),
        .Y(Y_48)
);
endmodule
```

Wrapping adders: `macc_xilinx_wrap_map.v`
Listing 3.25: `macc_xilinx_wrap_map.v`
```verilog
(* techmap_celltype= "$add" *)
module add_wrap (A, B, Y);
parameter A_SIGNED= 0;
parameter B_SIGNED= 0;
parameter A_WIDTH= 1;
parameter B_WIDTH= 1;
parameter Y_WIDTH= 1;
input [A_WIDTH -1: 0 ] A;
input [B_WIDTH -1: 0 ] B;
output [Y_WIDTH -1: 0 ] Y;
```

```
wire [47: 0 ] A_48= A;
wire [47: 0 ] B_48= B;
wire [47: 0 ] Y_48;
assign Y= Y_48;
wire [1023: 0 ] _TECHMAP_DO_= "proc; clean";
reg _TECHMAP_FAIL_;
initial begin
        _TECHMAP_FAIL_ <= 0;
        if (A_SIGNED || B_SIGNED)
                _TECHMAP_FAIL_ <= 1;
        if (A_WIDTH < 10 && B_WIDTH < 10)
                _TECHMAP_FAIL_ <= 1;
end
\$__add_wrapper #(
        .A_SIGNED(A_SIGNED),
        .B_SIGNED(B_SIGNED),
        .A_WIDTH(A_WIDTH),
        .B_WIDTH(B_WIDTH),
        .Y_WIDTH(Y_WIDTH)
) _TECHMAP_REPLACE_ (
        .A(A_48),
        .B(B_48),
        .Y(Y_48)
);
endmodule
```

Extract: `macc_xilinx_xmap.v`
Listing 3.26: `macc_xilinx_xmap.v`
```verilog
module DSP48_MACC (a, b, c, y);
input [17: 0 ] a;
input [24: 0 ] b;
input [47: 0 ] c;
output [47: 0 ] y;
assign y= a * b + c;
endmodule
```

. . . simply use the same wrapping commands on this module as on the design to create a template for the
`extract` command.
Unwrapping multipliers: `macc_xilinx_unwrap_map.v`
Listing 3.27: `$__mul_wrapper` module in
```
                 macc_xilinx_unwrap_map.v
module \$__mul_wrapper (A, B, Y);
parameter A_SIGNED= 0;
parameter B_SIGNED= 0;
parameter A_WIDTH= 1;
parameter B_WIDTH= 1;
parameter Y_WIDTH= 1;
input [17: 0 ] A;
input [24: 0 ] B;
output [47: 0 ] Y;
wire [A_WIDTH -1: 0 ] A_ORIG= A;
wire [B_WIDTH -1: 0 ] B_ORIG= B;
wire [Y_WIDTH -1: 0 ] Y_ORIG;
assign Y= Y_ORIG;
\$mul #(
        .A_SIGNED(A_SIGNED),
        .B_SIGNED(B_SIGNED),
        .A_WIDTH(A_WIDTH),
        .B_WIDTH(B_WIDTH),
        .Y_WIDTH(Y_WIDTH)
) _TECHMAP_REPLACE_ (
        .A(A_ORIG),
        .B(B_ORIG),
        .Y(Y_ORIG)
);
endmodule
```

Unwrapping adders: `macc_xilinx_unwrap_map.v`
Listing 3.28: `$__add_wrapper` module in
```
                 macc_xilinx_unwrap_map.v
module \$__add_wrapper (A, B, Y);
parameter A_SIGNED= 0;
parameter B_SIGNED= 0;
parameter A_WIDTH= 1;
parameter B_WIDTH= 1;
parameter Y_WIDTH= 1;
input [47: 0 ] A;
input [47: 0 ] B;
output [47: 0 ] Y;
wire [A_WIDTH -1: 0 ] A_ORIG= A;
wire [B_WIDTH -1: 0 ] B_ORIG= B;
```

```
wire [Y_WIDTH -1: 0 ] Y_ORIG;
assign Y= Y_ORIG;
\$add #(
        .A_SIGNED(A_SIGNED),
        .B_SIGNED(B_SIGNED),
        .A_WIDTH(A_WIDTH),
        .B_WIDTH(B_WIDTH),
        .Y_WIDTH(Y_WIDTH)
) _TECHMAP_REPLACE_ (
        .A(A_ORIG),
        .B(B_ORIG),
        .Y(Y_ORIG)
);
endmodule
```

Listing 3.29: `test1` of `macc_xilinx_test.v`
```verilog
module test1(a, b, c, d, e, f, y);
    input [19: 0 ] a, b, c;
    input [15: 0 ] d, e, f;
    output [41: 0 ] y;
    assign y= a * b + c * d + e * f;
endmodule
```

a
A $1
Y
b B $mul
A $3
c A $2 Y
Y B $add
B $mul
A $5
Y y
d B $add
e A $4
Y
B $mul
f
a
A $1
Y
b B $mul
A $3
d A $2 Y
Y B $add
B $mul
A $5
Y y
c B $add
e A $4
Y
B $mul
f
Listing 3.30: `test2` of `macc_xilinx_test.v`
```verilog
module test2(a, b, c, d, e, f, y);
    input [19: 0 ] a, b, c;
    input [15: 0 ] d, e, f;
    output [41: 0 ] y;
    assign y= a * b + (c * d + e * f);
endmodule
```

Wrapping in `test1`:
```
techmap -map macc_xilinx_wrap_map.v
connwrappers -unsigned $__mul_wrapper Y Y_WIDTH \
             -unsigned $__add_wrapper Y Y_WIDTH ;;
```

Wrapping in `test2`:
```
techmap -map macc_xilinx_wrap_map.v
connwrappers -unsigned $__mul_wrapper Y Y_WIDTH \
             -unsigned $__add_wrapper Y Y_WIDTH ;;
```

Extract in `test1`:
```
design -push
read_verilog macc_xilinx_xmap.v
techmap -map macc_xilinx_swap_map.v
techmap -map macc_xilinx_wrap_map.v ;;
design -save __macc_xilinx_xmap
```

a
A $6
Y
b B $mul
c A $10
Y y
B $add
A $7
Y A $9
d B $mul Y
B $add
e A $8
Y
B $mul
f
a
A $6
Y
b B $mul
d A $10
Y y
B $add
A $7
Y A $9
c B $mul Y
B $add
e A $8
Y
B $mul
f
a
A $1
Y
b B $mul
A $3
d A $2 Y
Y B $add
B $mul
A $5
Y y
c B $add
e A $4
Y
B $mul
f
a 0 -> 47:42
b A $mul $1 Y 41:0 - 41:0
0 -> 17:16 B
d 15:0 - 15:0 A $2 Y 47:42 - 47:42 47:42 - 47:42 A $3 Y 47:42 - 47:42
0 -> 24:20 B $__mul_wrapper 41:0 - 41:0 41:0 - 41:0 41:0 - 41:0 B $__add_wrapper 41:0 - 41:0 41:0 - 41:0
c 19:0 - 19:0 47:42 - 47:42
0 -> 17:16 41:0 - 41:0 A $5 Y 47:42 - 47:42 $5.Y_48
e 15:0 - 15:0 A 47:42 - 47:42 B $__add_wrapper 41:0 - 41:0 y 41:0 - 41:0
B $__mul_wrapper $4 Y 41:0 - 41:0 41:0 - 41:0 47:42 - 47:42
0 -> 24:16 41:0 - 41:0
f 15:0 - 15:0
a
A $6
Y
b B $mul
d A $10
Y y
B $add
A $7
Y A $9
c B $mul Y
B $add
e A $8
Y
B $mul
f
d 15:0 - 15:0 0 -> 17:16
A $7 Y 47:42 - 47:42 a
c 19:0 - 19:0 0 -> 24:20 B $__mul_wrapper 41:0 - 41:0 41:0 - 41:0 b A B $mul $6 Y 0 -> 47:42
47:42 - 47:42 41:0 - 41:0 A 47:42 - 47:42
0 -> 17:16 41:0 - 41:0 A 47:42 - 47:42 B $__add_wrapper $10 Y 41:0 - 41:0 $10.Y_48
e 15:0 - 15:0 B $__add_wrapper $9 Y 41:0 - 41:0 47:42 - 47:42 y 41:0 - 41:0
A $8 Y 47:42 - 47:42 47:42 - 47:42 41:0 - 41:0 41:0 - 41:0
0 -> 24:16 B $__mul_wrapper 41:0 - 41:0 41:0 - 41:0 41:0 - 41:0
f 15:0 - 15:0
a 0 -> 47:42
A $mul $1 Y 41:0 - 41:0
0 -> 17:16 b B
d 15:0 - 15:0 A $2 Y 47:42 - 47:42 47:42 - 47:42 A $3 Y 47:42 - 47:42
0 -> 24:20 B $__mul_wrapper 41:0 - 41:0 41:0 - 41:0 41:0 - 41:0 B $__add_wrapper 41:0 - 41:0
c 19:0 - 19:0 41:0 - 41:0 47:42 - 47:42
0 -> 17:16 41:0 - 41:0 A $5 Y 47:42 - 47:42 $5.Y_48
e 15:0 - 15:0 A 47:42 - 47:42 B $__add_wrapper 41:0 - 41:0 y 41:0 - 41:0
B $__mul_wrapper $4 Y 41:0 - 41:0 41:0 - 41:0 47:42 - 47:42
0 -> 24:16 41:0 - 41:0
f 15:0 - 15:0
```
design -pop
extract -constports -ignore_parameters \
        -map % __macc_xilinx_xmap \
        -swap $__add_wrapper A, B ;;
```

0 -> 17:16
0 -> 17:16 e 15:0 - 15:0
d 15:0 - 15:0 0 -> 24:16 a 47:42 - 47:42
a b DSP48_MACC $22 y $5.Y_48
0 -> 24:20 b $23 y 47:42 - 47:42 f 15:0 - 15:0 c 41:0 - 41:0 y 41:0 - 41:0
c 19:0 - 19:0 c DSP48_MACC 41:0 - 41:0 41:0 - 41:0 47:42 - 47:42
a A 0 -> 47:42 41:0 - 41:0
$mul $1 Y 41:0 - 41:0
b B
Extract in `test2`:
```
design -push
read_verilog macc_xilinx_xmap.v
techmap -map macc_xilinx_swap_map.v
techmap -map macc_xilinx_wrap_map.v ;;
design -save __macc_xilinx_xmap
design -pop
extract -constports -ignore_parameters \
        -map % __macc_xilinx_xmap \
        -swap $__add_wrapper A, B ;;
```

Unwrap in `test2`:
d 15:0 - 15:0 0 -> 17:16
A $7 Y 47:42 - 47:42 a
c 19:0 - 19:0 0 -> 24:20 B $__mul_wrapper 41:0 - 41:0 41:0 - 41:0 b A B $mul $6 Y 0 -> 47:42
47:42 - 47:42 41:0 - 41:0 A 47:42 - 47:42
0 -> 17:16 41:0 - 41:0 A 47:42 - 47:42 B $__add_wrapper $10 Y 41:0 - 41:0 $10.Y_48
e 15:0 - 15:0 B $__add_wrapper $9 Y 41:0 - 41:0 47:42 - 47:42 y 41:0 - 41:0
A $8 Y 47:42 - 47:42 47:42 - 47:42 41:0 - 41:0 41:0 - 41:0
0 -> 24:16 B $__mul_wrapper 41:0 - 41:0 41:0 - 41:0 41:0 - 41:0
f 15:0 - 15:0
a
b A B $mul $6 Y 0 -> 47:42
0 -> 17:16 0 -> 17:16 41:0 - 41:0 A 47:42 - 47:42
d 15:0 - 15:0 A $7 Y 47:42 - 47:42 e 15:0 - 15:0 a 47:42 - 47:42 B $__add_wrapper $10 Y 41:0 - 41:0 $10.Y_48
0 -> 24:20 B $__mul_wrapper 41:0 - 41:0 41:0 - 41:0 47:42 - 47:42 b DSP48_MACC $24 y 41:0 - 41:0 47:42 - 47:42 y 41:0 - 41:0
c 19:0 - 19:0 41:0 - 41:0 c 41:0 - 41:0 41:0 - 41:0
f 0 -> 24:16 15:0 - 15:0
```
techmap -map macc_xilinx_unwrap_map.v ;;
```


### 3.1.8 The ABC toolbox (p.92)

ABC, from the University of California, Berkeley, is a logic toolbox used for fine-grained optimisation and
LUT mapping.
Yosys has two different commands, which both use this logic toolbox, but use it in different ways.
The `abc` pass can be used for both ASIC (e.g. `abc -liberty`) and FPGA (`abc -lut`) mapping, but this
page will focus on FPGA mapping.
The `abc9` pass generally provides superior mapping quality due to being aware of combination boxes and
DFF and LUT timings, giving it a more global view of the mapping problem.

#### ABC: the unit delay model, simple and efficient (p.92)

The `abc` pass uses a highly simplified view of an FPGA:
- An FPGA is made up of a network of inputs that connect through LUTs to a network of outputs.
These inputs may actually be I/O pins, D flip-flops, memory blocks or DSPs, but ABC is unaware of
this.
- Each LUT has 1 unit of delay between an input and its output, and this applies for all inputs of a
LUT, and for all sizes of LUT up to the maximum LUT size allowed; e.g. the delay between the input
of a LUT2 and its output is the same as the delay between the input of a LUT6 and its output.
a
A $mul $6 Y 0 -> 47:42
0 -> 17:16 0 -> 17:16 b B 41:0 - 41:0
d 15:0 - 15:0 A $7 Y 47:42 - 47:42 e 15:0 - 15:0 a A B $__add_wrapper $10 Y 47:42 - 47:42 41:0 - 41:0 $10.Y_48
0 -> 24:20 B $__mul_wrapper 41:0 - 41:0 41:0 - 41:0 47:42 - 47:42 b DSP48_MACC $24 y 47:42 - 47:42 41:0 - 41:0 47:42 - 47:42 y 41:0 - 41:0
c 19:0 - 19:0 41:0 - 41:0 c 41:0 - 41:0 41:0 - 41:0
f 0 -> 24:16 15:0 - 15:0
a
0 -> 17:16 A $6
$mul Y A $10
e 15:0 - 15:0 b B $add Y y
B
a
0 -> 24:16 $24 47:42 - 47:42
b DSP48_MACC y $9.Y_48
f 15:0 - 15:0 41:0 - 41:0
c 41:0 - 41:0
d 0 -> 47:42
A $7
$mul Y 41:0 - 41:0
B
c
- A LUT may take up a variable number of area units. This is constant for each size of LUT; e.g. a
LUT4 may take up 1 unit of area, but a LUT5 may take up 2 units of area, but this applies for all
LUT4s and LUT5s.
This is known as the “unit delay model”, because each LUT uses one unit of delay.
From this view, the problem ABC has to solve is finding a mapping of the network to LUTs that has the
lowest delay, and then optimising the mapping for size while maintaining this delay.
This approach has advantages:
- It is simple and easy to implement.
- Working with unit delays is fast to manipulate.
- It reflects some FPGA families, for example, the iCE40HX/LP fits the assumptions of the unit delay
model quite well (almost all synchronous blocks, except for adders).
But this approach has drawbacks, too:
- The network of inputs and outputs with only LUTs means that a lot of combinational cells (multipliers
and LUTRAM) are invisible to the unit delay model, meaning the critical path it optimises for is not
necessarily the actual critical path.
- LUTs are implemented as multiplexer trees, so there is a delay caused by the result propagating
through the remaining multiplexers. This means the assumption of delay being equal isn’t true in
physical hardware, and is proportionally larger for larger LUTs.
- Even synchronous blocks have arrival times (propagation delay between clock edge to output changing)
and setup times (requirement for input to be stable before clock edge) which affect the delay of a path.

#### ABC9: the generalised delay model, realistic and flexible (p.93)

ABC9 uses a more detailed and accurate model of an FPGA:
- An FPGA is made up of a network of inputs that connect through LUTs and combinational boxes to
a network of outputs. These boxes have specified delays between inputs and outputs, and may have
an associated network (“white boxes”) or not (“black boxes”), but must be treated as a whole.
- Each LUT has a specified delay between an input and its output in arbitrary delay units, and this
varies for all inputs of a LUT and for all sizes of LUT, but each size of LUT has the same associated
delay; e.g. the delay between input A and output is different between a LUT2 and a LUT6, but is
constant for all LUT6s.
- A LUT may take up a variable number of area units. This is constant for each size of LUT; e.g. a
LUT4 may take up 1 unit of area, but a LUT5 may take up 2 units of area, but this applies for all
LUT4s and LUT5s.
This is known as the “generalised delay model”, because it has been generalised to arbitrary delay units.
ABC9 doesn’t actually care what units you use here, but the Yosys convention is picoseconds. Note the
introduction of boxes as a concept. While the generalised delay model does not require boxes, they naturally
fit into it to represent combinational delays. Even synchronous delays like arrival and setup can be emulated
with combinational boxes that act as a delay. This is further extended to white boxes, where the mapper is
able to see inside a box, and remove orphan boxes with no outputs, such as adders.
Again, ABC9 finds a mapping of the network to LUTs that has the lowest delay, and then minimises it to
find the lowest area, but it has a lot more information to work with about the network.
The result here is that ABC9 can remove boxes (like adders) to reduce area, optimise better around those
boxes, and also permute inputs to give the critical path the fastest inputs.

#### Setting up a flow for ABC9 (p.94)

Much of the configuration comes from attributes and `specify` blocks in Verilog simulation models.

#### specify syntax (p.94)

Since `specify` is a relatively obscure part of the Verilog standard, a quick guide to the syntax:
```
specify // begins a specify block
  (A => B)= 123; // simple combinational path from A to B with a delay
  of 123.
  (A *> B)= 123; // simple combinational path from A to all bits of B
  with a delay of 123 for all.
  if (FOO) (A => B)= 123; // paths may apply under specific conditions.
  (posedge CLK => (Q: D))= 123; // combinational path triggered on the positive edge
  of CLK; used for clock-to-Q arrival paths.
  $setup(A, posedge CLK, 123 ); // setup constraint for an input relative to a clock.
endspecify // ends a specify block
```

By convention, all delays in `specify` blocks are in integer picoseconds. Files containing `specify` blocks
should be read with the `-specify` option to `read_verilog` so that they aren’t skipped.

#### LUTs (p.94)

LUTs need to be annotated with an `(* abc9_lut=N *)` attribute, where `N` is the relative area of that LUT
model. For example, if an architecture can combine LUTs to produce larger LUTs, then the combined LUTs
would have increasingly larger `N`. Conversely, if an architecture can split larger LUTs into smaller LUTs, then
the smaller LUTs would have smaller `N`.
LUTs are generally specified with simple combinational paths from the LUT inputs to the LUT output.

#### DFFs (p.94)

DFFs should be annotated with an `(* abc9_flop *)` attribute, however ABC9 has some specific require-
ments for this to be valid: - the DFF must initialise to zero (consider using `dfflegalize` to ensure this). -
the DFF cannot have any asynchronous resets/sets (see the simplification idiom and the Boxes section for
what to do here).
It is worth noting that in pure `abc9` mode, only the setup and arrival times are passed to ABC9 (specifically,
they are modelled as buffers with the given delay). In `abc9 -dff`, the flop itself is passed to ABC9, permitting
sequential optimisations.
Some vendors have universal DFF models which include async sets/resets even when they’re unused. There-
fore the simplification idiom exists to handle this: by using a `techmap` file to discover flops which have a
constant driver to those asynchronous controls, they can be mapped into an intermediate, simplified flop
which qualifies as an `(* abc9_flop *)`, ran through `abc9`, and then mapped back to the original flop. This
is used in `synth_intel_alm` and `synth_quicklogic` for the PolarPro3.
DFFs are usually specified to have setup constraints against the clock on the input signals, and an arrival
time for the `Q` output.

#### Boxes (p.95)

A “box” is a purely-combinational piece of hard logic. If the logic is exposed to ABC9, it’s a “whitebox”,
otherwise it’s a “blackbox”. Carry chains would be best implemented as whiteboxes, but a DSP would be
best implemented as a blackbox (multipliers are too complex to easily work with). LUT RAMs can be
implemented as whiteboxes too.
Boxes are arguably the biggest advantage that ABC9 has over ABC: by being aware of carry chains and
DSPs, it avoids optimising for a path that isn’t the actual critical path, while the generally-longer paths
result in ABC9 being able to reduce design area by mapping other logic to slower cells with greater logic
density.

### 3.1.9 Mapping to cell libraries (p.95)

While much of this documentation focuses on the use of Yosys with FPGAs, it is also possible to map to
cell libraries which can be used in designing ASICs. This section will cover a brief example project, available
in the Yosys source code under `docs/source/code_examples/intro/`. The project contains a simple ASIC
synthesis script (`counter.ys`), a digital design written in Verilog (`counter.v`), and a simple CMOS cell
library (`mycells.lib`). Many of the early steps here are already covered in more detail in the Synthesis
starter document.
**Note:**
The `counter.ys` script includes the commands used to generate the images in this document. Code
snippets in this document skip these commands; including line numbers to allow the reader to follow
along with the source.
To learn more about these commands, check out A look at the show command.

#### A simple counter (p.95)

First, let’s quickly look at the design:
Listing 3.31: `counter.v`
```verilog
module counter (clk, rst, en, count);
        input clk, rst, en;
        output reg [1: 0 ] count;
        always @(posedge clk)
                if (rst)
                        count <= 2'd0;
                else if (en)
                        count <= count + 2'd1;
endmodule
```

This is a simple counter with reset and enable. If the reset signal, `rst`, is high then the counter will reset to
0. Otherwise, if the enable signal, `en`, is high then the `count` register will increment by 1 each rising edge of
the clock, `clk`.

#### Loading the design (p.96)

Listing 3.32: `counter.ys` - read design
```
# read design
read_verilog counter.v
hierarchy -check -top counter
```

Our circuit now looks like this:
count
A $2
Y
2'01 B $add
PROC $1
counter.v:6.2-10.26
clk
en
rst
Fig. 3.7: `counter` after `hierarchy`

#### Coarse-grain representation (p.96)

clk
A $2
2'01 Y
B $add
CLK
D $10
count Q
EN $sd ﬀ e
SRST
en
rst
Fig. 3.8: Coarse-grain representation of the `counter` module
Listing 3.33: `counter.ys` - the high-level stuff
```
# the high-level stuff
proc; opt
memory; opt
fsm; opt
```


#### Logic gate mapping (p.98)

Listing 3.34: `counter.ys` - mapping to internal cell library
```
# mapping to internal cell library
techmap; opt
```

A $81
Y
B $_XOR_
C count[1]
clk D
$76
Q
E $_SDFFE_PP0P_
$112 R
count[0] A Y
$_NOT_
C
D $75
Q
E $_SDFFE_PP0P_
en
R
rst
Fig. 3.9: `counter` after `techmap`

#### Mapping to hardware (p.98)

For this example, we are using a Liberty file to describe a cell library which our internal cell library will be
mapped to:
Listing 3.35: `mycells.lib`
```
library(demo) {
  cell(BUF) {
    area: 6;
    pin(A) { direction: input; }
    pin(Y) { direction: output;
              function: "A"; }
```

```
  }
  cell(NOT) {
    area: 3;
    pin(A) { direction: input; }
    pin(Y) { direction: output;
              function: "A'"; }
  }
  cell(NAND) {
    area: 4;
    pin(A) { direction: input; }
    pin(B) { direction: input; }
    pin(Y) { direction: output;
             function: "(A*B)'"; }
  }
  cell(NOR) {
    area: 4;
    pin(A) { direction: input; }
    pin(B) { direction: input; }
    pin(Y) { direction: output;
             function: "(A+B)'"; }
  }
  cell(DFF) {
    area: 18;
    ff(IQ, IQN) { clocked_on: C;
                  next_state: D; }
    pin(C) { direction: input;
                 clock: true; }
    pin(D) { direction: input; }
    pin(Q) { direction: output;
              function: "IQ"; }
  }
}
```

Recall that the Yosys built-in logic gate types are `$_NOT_`, `$_AND_`, `$_OR_`, `$_XOR_`, and `$_MUX_` with an
assortment of dff memory types. mycells.lib defines our target cells as `BUF`, `NOT`, `NAND`, `NOR`, and `DFF`. Mapping
between these is performed with the commands `dfflibmap` and `abc` as follows:
Listing 3.36: `counter.ys` - mapping to hardware
```
dfflibmap -liberty mycells.lib
# mapping logic to mycells.lib
abc -liberty mycells.lib
# cleanup
clean
```

The final version of our `counter` module looks like this:
Before finally being output as a verilog file with `write_verilog`, which can then be loaded into another
tool:
