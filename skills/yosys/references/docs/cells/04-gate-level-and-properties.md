# Chapter 9.2–9.3: Gate-Level Cells & Cell Properties

## Section Contents

- [9.2 Gate-level cells (p.328)](#92-gate-level-cells-p328)
  - [9.2.1 Combinatorial cells (simple) (p.329)](#921-combinatorial-cells-simple-p329)
  - [9.2.2 Combinatorial cells (combined) (p.333)](#922-combinatorial-cells-combined-p333)
  - [9.2.3 Flip-flop cells (p.339)](#923-flip-flop-cells-p339)
  - [9.2.4 Latch cells (p.394)](#924-latch-cells-p394)
  - [9.2.5 Other gate-level cells (p.406)](#925-other-gate-level-cells-p406)
  - [Other gate-level cells (p.406)](#other-gate-level-cells-p406)
- [9.3 Cell properties (p.407)](#93-cell-properties-p407)

---

Listing 9.103: simlib.v
```verilog
module \$connect (A, B);
    parameter WIDTH= 0;
    inout [WIDTH -1: 0 ] A;
    inout [WIDTH -1: 0 ] B;
    tran connect[WIDTH -1: 0 ] (A, B);
endmodule
```


#### `$input_port` (p.328)

`yosys> help $input_port`

```
Simulation model (verilog)
```

Listing 9.104: simlib.v
```verilog
module \$input_port (Y);
    parameter WIDTH= 0;
    inout [WIDTH -1: 0 ] Y;
endmodule
```


#### `$slice` (p.328)

`yosys> help $slice`

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.105: simlib.v
```verilog
module \$slice (A, Y);
    parameter OFFSET= 0;
    parameter A_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    output [Y_WIDTH -1: 0 ] Y;
    assign Y= A >> OFFSET;
endmodule
```


## 9.2 Gate-level cells (p.328)

For gate level logic networks, fixed function single bit cells are used that do not provide any parameters.
Simulation models for these cells can be found in the file `techlibs/common/simcells.v` in the Yosys source
tree.
In most cases gate level logic networks are created from RTL networks using the techmap pass. The flip-flop
cells from the gate level logic network can be mapped to physical flip-flop cells from a Liberty file using the
dfflibmap pass. The combinatorial logic cells can be mapped to physical cells from a Liberty file via ABC
using the abc pass.

### 9.2.1 Combinatorial cells (simple) (p.329)

Table 9.4: Cell types for gate level combinatorial cells (simple)
Verilog Cell Type
```
Y= A $_BUF_
Y = ~ A $_NOT_
Y= A & B $_AND_
Y = ~ (A & B) $_NAND_
Y= A | B $_OR_
Y = ~ (A | B) $_NOR_
Y= A ^ B $_XOR_
Y = ~ (A ^ B) $_XNOR_
Y= S ? B: A $_MUX_
```


#### `$_AND_` (p.329)

`yosys> help $_AND_`

A 2-input AND gate.
```
Truth table: A B | Y
              -----+---
               0 0 | 0
               0 1 | 0
               1 0 | 0
               1 1 | 1
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.106: simcells.v
```verilog
module \$_AND_ (A, B, Y);
    input A, B;
    output Y;
    assign Y= A & B;
endmodule
```


#### `$_BUF_` (p.329)

`yosys> help $_BUF_`

A buffer. This cell type is always optimized away by the opt_clean pass.
```
Truth table: A | Y
              ---+---
```

```
0 | 0
1 | 1
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.107: simcells.v
```verilog
module \$_BUF_ (A, Y);
    input A;
    output Y;
    assign Y= A;
endmodule
```


#### `$_MUX_` (p.330)

`yosys> help $_MUX_`

A 2-input MUX gate.
```
Truth table: A B S | Y
              -------+---
               a - 0 | a
               - b 1 | b
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.108: simcells.v
```verilog
module \$_MUX_ (A, B, S, Y);
    input A, B, S;
    output Y;
    assign Y= S ? B: A;
endmodule
```


#### `$_NAND_` (p.330)

`yosys> help $_NAND_`

A 2-input NAND gate.
```
Truth table: A B | Y
              -----+---
               0 0 | 1
               0 1 | 1
               1 0 | 1
               1 1 | 0
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.109: simcells.v
```verilog
module \$_NAND_ (A, B, Y);
    input A, B;
    output Y;
    assign Y = ~ (A & B);
endmodule
```


#### `$_NOR_` (p.331)

`yosys> help $_NOR_`

A 2-input NOR gate.
```
Truth table: A B | Y
              -----+---
               0 0 | 1
               0 1 | 0
               1 0 | 0
               1 1 | 0
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.110: simcells.v
```verilog
module \$_NOR_ (A, B, Y);
    input A, B;
    output Y;
    assign Y = ~ (A | B);
endmodule
```


#### `$_NOT_` (p.331)

`yosys> help $_NOT_`

An inverter gate.
```
Truth table: A | Y
              ---+---
               0 | 1
               1 | 0
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.111: simcells.v
```verilog
module \$_NOT_ (A, Y);
    input A;
    output Y;
    assign Y = ~ A;
endmodule
```


#### `$_OR_` (p.332)

`yosys> help $_OR_`

A 2-input OR gate.
```
Truth table: A B | Y
              -----+---
               0 0 | 0
               0 1 | 1
               1 0 | 1
               1 1 | 1
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.112: simcells.v
```verilog
module \$_OR_ (A, B, Y);
    input A, B;
    output Y;
    assign Y= A | B;
endmodule
```


#### `$_XNOR_` (p.332)

`yosys> help $_XNOR_`

A 2-input XNOR gate.
```
Truth table: A B | Y
              -----+---
               0 0 | 1
               0 1 | 0
               1 0 | 0
               1 1 | 1
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.113: simcells.v
```verilog
module \$_XNOR_ (A, B, Y);
    input A, B;
    output Y;
    assign Y = ~ (A ^ B);
endmodule
```


#### `$_XOR_` (p.332)

`yosys> help $_XOR_`

A 2-input XOR gate.
```
Truth table: A B | Y
              -----+---
               0 0 | 0
```

```
0 1 | 1
1 0 | 1
1 1 | 0
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.114: simcells.v
```verilog
module \$_XOR_ (A, B, Y);
    input A, B;
    output Y;
    assign Y= A ^ B;
endmodule
```


### 9.2.2 Combinatorial cells (combined) (p.333)

These cells combine two or more combinatorial cells (simple) into a single cell.
Table 9.5: Cell types for gate level combinatorial cells (combined)
Verilog Cell Type
```
Y= A & ~ B $_ANDNOT_
Y= A | ~ B $_ORNOT_
Y = ~ ((A & B) | C) $_AOI3_
Y = ~ ((A | B) & C) $_OAI3_
Y = ~ ((A & B) | (C & D)) $_AOI4_
Y = ~ ((A | B) & (C | D)) $_OAI4_
Y = ~ (S ? B: A) $_NMUX_
```

(see below) `$_MUX4_`
(see below) `$_MUX8_`
(see below) `$_MUX16_`
The `$_MUX4_`, `$_MUX8_` and `$_MUX16_` cells are used to model wide muxes, and correspond to the following
Verilog code:
```
// $_MUX4_
assign Y= T ? (S ? D: C):
               (S ? B: A);
// $_MUX8_
assign Y= U ? T ? (S ? H: G):
                   (S ? F: E):
               T ? (S ? D: C):
                   (S ? B: A);
// $_MUX16_
assign Y= V ? U ? T ? (S ? P: O):
                      (S ? N: M):
                   T ? (S ? L: K):
                      (S ? J: I):
```

```
U ? T ? (S ? H: G):
       (S ? F: E):
    T ? (S ? D: C):
       (S ? B: A);
```


#### `$_ANDNOT_` (p.334)

`yosys> help $_ANDNOT_`

A 2-input AND-NOT gate.
```
Truth table: A B | Y
              -----+---
               0 0 | 0
               0 1 | 0
               1 0 | 1
               1 1 | 0
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.115: simcells.v
```verilog
module \$_ANDNOT_ (A, B, Y);
    input A, B;
    output Y;
    assign Y= A & (~ B);
endmodule
```


#### `$_AOI3_` (p.334)

`yosys> help $_AOI3_`

A 3-input And-Or-Invert gate.
```
Truth table: A B C | Y
              -------+---
               0 0 0 | 1
               0 0 1 | 0
               0 1 0 | 1
               0 1 1 | 0
               1 0 0 | 1
               1 0 1 | 0
               1 1 0 | 0
               1 1 1 | 0
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.116: simcells.v
```verilog
module \$_AOI3_ (A, B, C, Y);
    input A, B, C;
    output Y;
    assign Y = ~ ((A & B) | C);
endmodule
```


#### `$_AOI4_` (p.335)

`yosys> help $_AOI4_`

A 4-input And-Or-Invert gate.
```
Truth table: A B C D | Y
              ---------+---
               0 0 0 0 | 1
               0 0 0 1 | 1
               0 0 1 0 | 1
               0 0 1 1 | 0
               0 1 0 0 | 1
               0 1 0 1 | 1
               0 1 1 0 | 1
               0 1 1 1 | 0
               1 0 0 0 | 1
               1 0 0 1 | 1
               1 0 1 0 | 1
               1 0 1 1 | 0
               1 1 0 0 | 0
               1 1 0 1 | 0
               1 1 1 0 | 0
               1 1 1 1 | 0
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.117: simcells.v
```verilog
module \$_AOI4_ (A, B, C, D, Y);
    input A, B, C, D;
    output Y;
    assign Y = ~ ((A & B) | (C & D));
endmodule
```


#### `$_MUX16_` (p.335)

`yosys> help $_MUX16_`

A 16-input MUX gate.
```
Truth table: A B C D E F G H I J K L M N O P S T U V | Y
              -----------------------------------------+---
               a - - - - - - - - - - - - - - - 0 0 0 0 | a
               - b - - - - - - - - - - - - - - 1 0 0 0 | b
               - - c - - - - - - - - - - - - - 0 1 0 0 | c
               - - - d - - - - - - - - - - - - 1 1 0 0 | d
```

```
- - - - e - - - - - - - - - - - 0 0 1 0 | e
- - - - - f - - - - - - - - - - 1 0 1 0 | f
- - - - - - g - - - - - - - - - 0 1 1 0 | g
- - - - - - - h - - - - - - - - 1 1 1 0 | h
- - - - - - - - i - - - - - - - 0 0 0 1 | i
- - - - - - - - - j - - - - - - 1 0 0 1 | j
- - - - - - - - - - k - - - - - 0 1 0 1 | k
- - - - - - - - - - - l - - - - 1 1 0 1 | l
- - - - - - - - - - - - m - - - 0 0 1 1 | m
- - - - - - - - - - - - - n - - 1 0 1 1 | n
- - - - - - - - - - - - - - o - 0 1 1 1 | o
- - - - - - - - - - - - - - - p 1 1 1 1 | p
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.118: simcells.v
```verilog
module \$_MUX16_ (A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, S, T, U, V, Y);
    input A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, S, T, U, V;
    output Y;
    assign Y= V ? U ? T ? (S ? P: O):
                          (S ? N: M):
                      T ? (S ? L: K):
                          (S ? J: I):
                  U ? T ? (S ? H: G):
                          (S ? F: E):
                      T ? (S ? D: C):
                          (S ? B: A);
endmodule
```


#### `$_MUX4_` (p.336)

`yosys> help $_MUX4_`

A 4-input MUX gate.
```
Truth table: A B C D S T | Y
              -------------+---
               a - - - 0 0 | a
               - b - - 1 0 | b
               - - c - 0 1 | c
               - - - d 1 1 | d
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.119: simcells.v
```verilog
module \$_MUX4_ (A, B, C, D, S, T, Y);
    input A, B, C, D, S, T;
    output Y;
    assign Y= T ? (S ? D: C):
                  (S ? B: A);
endmodule
```


#### `$_MUX8_` (p.337)

`yosys> help $_MUX8_`

An 8-input MUX gate.
```
Truth table: A B C D E F G H S T U | Y
              -----------------------+---
               a - - - - - - - 0 0 0 | a
               - b - - - - - - 1 0 0 | b
               - - c - - - - - 0 1 0 | c
               - - - d - - - - 1 1 0 | d
               - - - - e - - - 0 0 1 | e
               - - - - - f - - 1 0 1 | f
               - - - - - - g - 0 1 1 | g
               - - - - - - - h 1 1 1 | h
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.120: simcells.v
```verilog
module \$_MUX8_ (A, B, C, D, E, F, G, H, S, T, U, Y);
    input A, B, C, D, E, F, G, H, S, T, U;
    output Y;
    assign Y= U ? T ? (S ? H: G):
                      (S ? F: E):
                  T ? (S ? D: C):
                      (S ? B: A);
endmodule
```


#### `$_NMUX_` (p.337)

`yosys> help $_NMUX_`

A 2-input inverting MUX gate.
```
Truth table: A B S | Y
              -------+---
               0 - 0 | 1
               1 - 0 | 0
               - 0 1 | 1
               - 1 1 | 0
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.121: simcells.v
```verilog
module \$_NMUX_ (A, B, S, Y);
    input A, B, S;
    output Y;
    assign Y= S ? ! B : ! A;
endmodule
```


#### `$_OAI3_` (p.338)

`yosys> help $_OAI3_`

A 3-input Or-And-Invert gate.
```
Truth table: A B C | Y
              -------+---
               0 0 0 | 1
               0 0 1 | 1
               0 1 0 | 1
               0 1 1 | 0
               1 0 0 | 1
               1 0 1 | 0
               1 1 0 | 1
               1 1 1 | 0
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.122: simcells.v
```verilog
module \$_OAI3_ (A, B, C, Y);
    input A, B, C;
    output Y;
    assign Y = ~ ((A | B) & C);
endmodule
```


#### `$_OAI4_` (p.338)

`yosys> help $_OAI4_`

A 4-input Or-And-Invert gate.
```
Truth table: A B C D | Y
              ---------+---
               0 0 0 0 | 1
               0 0 0 1 | 1
               0 0 1 0 | 1
               0 0 1 1 | 1
               0 1 0 0 | 1
               0 1 0 1 | 0
               0 1 1 0 | 0
               0 1 1 1 | 0
               1 0 0 0 | 1
               1 0 0 1 | 0
               1 0 1 0 | 0
```

```
1 0 1 1 | 0
1 1 0 0 | 1
1 1 0 1 | 0
1 1 1 0 | 0
1 1 1 1 | 0
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.123: simcells.v
```verilog
module \$_OAI4_ (A, B, C, D, Y);
    input A, B, C, D;
    output Y;
    assign Y = ~ ((A | B) & (C | D));
endmodule
```


#### `$_ORNOT_` (p.339)

`yosys> help $_ORNOT_`

A 2-input OR-NOT gate.
```
Truth table: A B | Y
              -----+---
               0 0 | 1
               0 1 | 0
               1 0 | 1
               1 1 | 1
```

**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.124: simcells.v
```verilog
module \$_ORNOT_ (A, B, Y);
    input A, B;
    output Y;
    assign Y= A | (~ B);
endmodule
```


### 9.2.3 Flip-flop cells (p.339)

The cell types `$_DFF_N_` and `$_DFF_P_` represent d-type flip-flops.
Table 9.6: Cell types for basic flip-flops
Verilog Cell Type
```
always @(negedge C) Q <= D $_DFF_N_
always @(posedge C) Q <= D $_DFF_P_
```

The cell types `$_DFFE_[NP][NP]_` implement d-type flip-flops with enable. The values in the table for these
cell types relate to the following Verilog code template.
```
always @(CLK_EDGE C)
   if (EN == EN_LVL)
      Q <= D;
```

Table 9.7: Cell types for gate level logic networks (FFs with enable)
𝐶𝑙𝑘𝐸𝑑𝑔𝑒 𝐸𝑛𝐿𝑣𝑙 Cell Type
```
negedge 0 $_DFFE_NN_
negedge 1 $_DFFE_NP_
posedge 0 $_DFFE_PN_
posedge 1 $_DFFE_PP_
```

The cell types `$_DFF_[NP][NP][01]_` implement d-type flip-flops with asynchronous reset. The values in
the table for these cell types relate to the following Verilog code template, where `RST_EDGE` is `posedge` if
`RST_LVL` if `1`, and `negedge` otherwise.
```
always @(CLK_EDGE C, RST_EDGE R)
   if (R == RST_LVL)
      Q <= RST_VAL;
   else
      Q <= D;
```

The cell types `$_SDFF_[NP][NP][01]_` implement d-type flip-flops with synchronous reset. The values in
the table for these cell types relate to the following Verilog code template:
```
always @(CLK_EDGE C)
   if (R == RST_LVL)
      Q <= RST_VAL;
   else
      Q <= D;
```

Table 9.8: Cell types for gate level logic networks (FFs with reset)
𝐶𝑙𝑘𝐸𝑑𝑔𝑒 𝑅𝑠𝑡𝐿𝑣𝑙 𝑅𝑠𝑡𝑉 𝑎𝑙 Cell Type
`negedge 0 0 $_DFF_NN0_`, `$_SDFF_NN0_`
`negedge 0 1 $_DFF_NN1_`, `$_SDFF_NN1_`
`negedge 1 0 $_DFF_NP0_`, `$_SDFF_NP0_`
`negedge 1 1 $_DFF_NP1_`, `$_SDFF_NP1_`
`posedge 0 0 $_DFF_PN0_`, `$_SDFF_PN0_`
`posedge 0 1 $_DFF_PN1_`, `$_SDFF_PN1_`
`posedge 1 0 $_DFF_PP0_`, `$_SDFF_PP0_`
`posedge 1 1 $_DFF_PP1_`, `$_SDFF_PP1_`
The cell types `$_DFFE_[NP][NP][01][NP]_` implement d-type flip-flops with asynchronous reset and enable.
The values in the table for these cell types relate to the following Verilog code template, where `RST_EDGE` is
`posedge` if `RST_LVL` if `1`, and `negedge` otherwise.
```
always @(CLK_EDGE C, RST_EDGE R)
   if (R == RST_LVL)
```

```
   Q <= RST_VAL;
else if (EN == EN_LVL)
   Q <= D;
```

The cell types `$_SDFFE_[NP][NP][01][NP]_` implement d-type flip-flops with synchronous reset and enable,
with reset having priority over enable. The values in the table for these cell types relate to the following
Verilog code template:
```
always @(CLK_EDGE C)
   if (R == RST_LVL)
      Q <= RST_VAL;
   else if (EN == EN_LVL)
      Q <= D;
```

The cell types `$_SDFFCE_[NP][NP][01][NP]_` implement d-type flip-flops with synchronous reset and enable,
with enable having priority over reset. The values in the table for these cell types relate to the following
Verilog code template:
```
always @(CLK_EDGE C)
   if (EN == EN_LVL)
      if (R == RST_LVL)
         Q <= RST_VAL;
      else
         Q <= D;
```

Table 9.9: Cell types for gate level logic networks (FFs with reset
and enable)
𝐶𝑙𝑘𝐸𝑑𝑔𝑒 𝑅𝑠𝑡𝐿𝑣𝑙 𝑅𝑠𝑡𝑉 𝑎𝑙 𝐸𝑛𝐿𝑣𝑙 Cell Type
`negedge 0 0 0 $_DFFE_NN0N_`, `$_SDFFE_NN0N_`, `$_SDFFCE_NN0N_`
`negedge 0 0 1 $_DFFE_NN0P_`, `$_SDFFE_NN0P_`, `$_SDFFCE_NN0P_`
`negedge 0 1 0 $_DFFE_NN1N_`, `$_SDFFE_NN1N_`, `$_SDFFCE_NN1N_`
`negedge 0 1 1 $_DFFE_NN1P_`, `$_SDFFE_NN1P_`, `$_SDFFCE_NN1P_`
`negedge 1 0 0 $_DFFE_NP0N_`, `$_SDFFE_NP0N_`, `$_SDFFCE_NP0N_`
`negedge 1 0 1 $_DFFE_NP0P_`, `$_SDFFE_NP0P_`, `$_SDFFCE_NP0P_`
`negedge 1 1 0 $_DFFE_NP1N_`, `$_SDFFE_NP1N_`, `$_SDFFCE_NP1N_`
`negedge 1 1 1 $_DFFE_NP1P_`, `$_SDFFE_NP1P_`, `$_SDFFCE_NP1P_`
`posedge 0 0 0 $_DFFE_PN0N_`, `$_SDFFE_PN0N_`, `$_SDFFCE_PN0N_`
`posedge 0 0 1 $_DFFE_PN0P_`, `$_SDFFE_PN0P_`, `$_SDFFCE_PN0P_`
`posedge 0 1 0 $_DFFE_PN1N_`, `$_SDFFE_PN1N_`, `$_SDFFCE_PN1N_`
`posedge 0 1 1 $_DFFE_PN1P_`, `$_SDFFE_PN1P_`, `$_SDFFCE_PN1P_`
`posedge 1 0 0 $_DFFE_PP0N_`, `$_SDFFE_PP0N_`, `$_SDFFCE_PP0N_`
`posedge 1 0 1 $_DFFE_PP0P_`, `$_SDFFE_PP0P_`, `$_SDFFCE_PP0P_`
`posedge 1 1 0 $_DFFE_PP1N_`, `$_SDFFE_PP1N_`, `$_SDFFCE_PP1N_`
`posedge 1 1 1 $_DFFE_PP1P_`, `$_SDFFE_PP1P_`, `$_SDFFCE_PP1P_`
The cell types `$_DFFSR_[NP][NP][NP]_` implement d-type flip-flops with asynchronous set and reset. The
values in the table for these cell types relate to the following Verilog code template, where `RST_EDGE` is
`posedge` if `RST_LVL` if `1`, `negedge` otherwise, and `SET_EDGE` is `posedge` if `SET_LVL` if `1`, `negedge` otherwise.
When both set and reset are active, the state and output is undefined. The Verilog code model does not
correspond to this due to limitations of synthesizable Verilog.
```
always @(CLK_EDGE C, RST_EDGE R, SET_EDGE S)
   if (R == RST_LVL)
      Q <= 0;
   else if (S == SET_LVL)
      Q <= 1;
   else
      Q <= D;
```

Table 9.10: Cell types for gate level logic networks (FFs with set
and reset)
𝐶𝑙𝑘𝐸𝑑𝑔𝑒 𝑆𝑒𝑡𝐿𝑣𝑙 𝑅𝑠𝑡𝐿𝑣𝑙 Cell Type
```
negedge 0 0 $_DFFSR_NNN_
negedge 0 1 $_DFFSR_NNP_
negedge 1 0 $_DFFSR_NPN_
negedge 1 1 $_DFFSR_NPP_
posedge 0 0 $_DFFSR_PNN_
posedge 0 1 $_DFFSR_PNP_
posedge 1 0 $_DFFSR_PPN_
posedge 1 1 $_DFFSR_PPP_
```

The cell types `$_DFFSRE_[NP][NP][NP][NP]_` implement d-type flip-flops with asynchronous set and reset
and enable. The values in the table for these cell types relate to the following Verilog code template, where
`RST_EDGE` is `posedge` if `RST_LVL` if `1`, `negedge` otherwise, and `SET_EDGE` is `posedge` if `SET_LVL` if `1`, `negedge`
otherwise.
When both set and reset are active, the state and output is undefined. The Verilog code model does not
correspond to this due to limitations of synthesizable Verilog.
```
always @(CLK_EDGE C, RST_EDGE R, SET_EDGE S)
   if (R == RST_LVL)
      Q <= 0;
   else if (S == SET_LVL)
      Q <= 1;
   else if (E == EN_LVL)
      Q <= D;
```

Table 9.11: Cell types for gate level logic networks (FFs with set
and reset and enable)
𝐶𝑙𝑘𝐸𝑑𝑔𝑒 𝑆𝑒𝑡𝐿𝑣𝑙 𝑅𝑠𝑡𝐿𝑣𝑙 𝐸𝑛𝐿𝑣𝑙 Cell Type
```
negedge 0 0 0 $_DFFSRE_NNNN_
negedge 0 0 1 $_DFFSRE_NNNP_
negedge 0 1 0 $_DFFSRE_NNPN_
negedge 0 1 1 $_DFFSRE_NNPP_
negedge 1 0 0 $_DFFSRE_NPNN_
negedge 1 0 1 $_DFFSRE_NPNP_
negedge 1 1 0 $_DFFSRE_NPPN_
negedge 1 1 1 $_DFFSRE_NPPP_
posedge 0 0 0 $_DFFSRE_PNNN_
posedge 0 0 1 $_DFFSRE_PNNP_
posedge 0 1 0 $_DFFSRE_PNPN_
posedge 0 1 1 $_DFFSRE_PNPP_
posedge 1 0 0 $_DFFSRE_PPNN_
posedge 1 0 1 $_DFFSRE_PPNP_
posedge 1 1 0 $_DFFSRE_PPPN_
posedge 1 1 1 $_DFFSRE_PPPP_
```


#### `$_ALDFFE_NNN_` (p.343)

`yosys> help $_ALDFFE_NNN_`

A negative edge D-type flip-flop with negative polarity async load and negative polarity clock enable.
```
Truth table: D C L AD E | Q
              ------------+---
               - - 0 a - | a
               d \ - - 0 | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.125: simcells.v
```verilog
module \$_ALDFFE_NNN_ (D, C, L, AD, E, Q);
    input D, C, L, AD, E;
    output reg Q;
    always @(negedge C or negedge L) begin
       if (L == 0)
           Q <= AD;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_ALDFFE_NNP_` (p.343)

`yosys> help $_ALDFFE_NNP_`

A negative edge D-type flip-flop with negative polarity async load and positive polarity clock enable.
```
Truth table: D C L AD E | Q
              ------------+---
               - - 0 a - | a
```

```
               d \ - - 1 | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.126: simcells.v
```verilog
module \$_ALDFFE_NNP_ (D, C, L, AD, E, Q);
    input D, C, L, AD, E;
    output reg Q;
    always @(negedge C or negedge L) begin
       if (L == 0)
           Q <= AD;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_ALDFFE_NPN_` (p.344)

`yosys> help $_ALDFFE_NPN_`

A negative edge D-type flip-flop with positive polarity async load and negative polarity clock enable.
```
Truth table: D C L AD E | Q
              ------------+---
               - - 1 a - | a
               d \ - - 0 | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.127: simcells.v
```verilog
module \$_ALDFFE_NPN_ (D, C, L, AD, E, Q);
    input D, C, L, AD, E;
    output reg Q;
    always @(negedge C or posedge L) begin
       if (L == 1)
           Q <= AD;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_ALDFFE_NPP_` (p.344)

`yosys> help $_ALDFFE_NPP_`

A negative edge D-type flip-flop with positive polarity async load and positive polarity clock enable.
```
Truth table: D C L AD E | Q
              ------------+---
               - - 1 a - | a
               d \ - - 1 | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.128: simcells.v
```verilog
module \$_ALDFFE_NPP_ (D, C, L, AD, E, Q);
    input D, C, L, AD, E;
    output reg Q;
    always @(negedge C or posedge L) begin
       if (L == 1)
           Q <= AD;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_ALDFFE_PNN_` (p.345)

`yosys> help $_ALDFFE_PNN_`

A positive edge D-type flip-flop with negative polarity async load and negative polarity clock enable.
```
Truth table: D C L AD E | Q
              ------------+---
               - - 0 a - | a
               d / - - 0 | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.129: simcells.v
```verilog
module \$_ALDFFE_PNN_ (D, C, L, AD, E, Q);
    input D, C, L, AD, E;
    output reg Q;
    always @(posedge C or negedge L) begin
       if (L == 0)
           Q <= AD;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_ALDFFE_PNP_` (p.345)

`yosys> help $_ALDFFE_PNP_`

A positive edge D-type flip-flop with negative polarity async load and positive polarity clock enable.
```
Truth table: D C L AD E | Q
              ------------+---
               - - 0 a - | a
               d / - - 1 | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.130: simcells.v
```verilog
module \$_ALDFFE_PNP_ (D, C, L, AD, E, Q);
    input D, C, L, AD, E;
    output reg Q;
```

```
    always @(posedge C or negedge L) begin
       if (L == 0)
           Q <= AD;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_ALDFFE_PPN_` (p.346)

`yosys> help $_ALDFFE_PPN_`

A positive edge D-type flip-flop with positive polarity async load and negative polarity clock enable.
```
Truth table: D C L AD E | Q
              ------------+---
               - - 1 a - | a
               d / - - 0 | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.131: simcells.v
```verilog
module \$_ALDFFE_PPN_ (D, C, L, AD, E, Q);
    input D, C, L, AD, E;
    output reg Q;
    always @(posedge C or posedge L) begin
       if (L == 1)
           Q <= AD;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_ALDFFE_PPP_` (p.346)

`yosys> help $_ALDFFE_PPP_`

A positive edge D-type flip-flop with positive polarity async load and positive polarity clock enable.
```
Truth table: D C L AD E | Q
              ------------+---
               - - 1 a - | a
               d / - - 1 | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.132: simcells.v
```verilog
module \$_ALDFFE_PPP_ (D, C, L, AD, E, Q);
    input D, C, L, AD, E;
    output reg Q;
    always @(posedge C or posedge L) begin
       if (L == 1)
           Q <= AD;
       else if (E == 1)
```

```
           Q <= D;
    end
endmodule
```


#### `$_ALDFF_NN_` (p.347)

`yosys> help $_ALDFF_NN_`

A negative edge D-type flip-flop with negative polarity async load.
```
Truth table: D C L AD | Q
              ----------+---
               - - 0 a | a
               d \ - - | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.133: simcells.v
```verilog
module \$_ALDFF_NN_ (D, C, L, AD, Q);
    input D, C, L, AD;
    output reg Q;
    always @(negedge C or negedge L) begin
       if (L == 0)
           Q <= AD;
       else
           Q <= D;
    end
endmodule
```


#### `$_ALDFF_NP_` (p.347)

`yosys> help $_ALDFF_NP_`

A negative edge D-type flip-flop with positive polarity async load.
```
Truth table: D C L AD | Q
              ----------+---
               - - 1 a | a
               d \ - - | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.134: simcells.v
```verilog
module \$_ALDFF_NP_ (D, C, L, AD, Q);
    input D, C, L, AD;
    output reg Q;
    always @(negedge C or posedge L) begin
       if (L == 1)
           Q <= AD;
       else
           Q <= D;
    end
endmodule
```


#### `$_ALDFF_PN_` (p.348)

`yosys> help $_ALDFF_PN_`

A positive edge D-type flip-flop with negative polarity async load.
```
Truth table: D C L AD | Q
              ----------+---
               - - 0 a | a
               d / - - | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.135: simcells.v
```verilog
module \$_ALDFF_PN_ (D, C, L, AD, Q);
    input D, C, L, AD;
    output reg Q;
    always @(posedge C or negedge L) begin
       if (L == 0)
           Q <= AD;
       else
           Q <= D;
    end
endmodule
```


#### `$_ALDFF_PP_` (p.348)

`yosys> help $_ALDFF_PP_`

A positive edge D-type flip-flop with positive polarity async load.
```
Truth table: D C L AD | Q
              ----------+---
               - - 1 a | a
               d / - - | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.136: simcells.v
```verilog
module \$_ALDFF_PP_ (D, C, L, AD, Q);
    input D, C, L, AD;
    output reg Q;
    always @(posedge C or posedge L) begin
       if (L == 1)
           Q <= AD;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFFE_NN0N_` (p.348)

`yosys> help $_DFFE_NN0N_`

A negative edge D-type flip-flop with negative polarity reset and negative polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
```

```
               - - 0 - | 0
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.137: simcells.v
```verilog
module \$_DFFE_NN0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C or negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_NN0P_` (p.349)

`yosys> help $_DFFE_NN0P_`

A negative edge D-type flip-flop with negative polarity reset and positive polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 0 - | 0
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.138: simcells.v
```verilog
module \$_DFFE_NN0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C or negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_NN1N_` (p.349)

`yosys> help $_DFFE_NN1N_`

A negative edge D-type flip-flop with negative polarity set and negative polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 0 - | 1
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.139: simcells.v
```verilog
module \$_DFFE_NN1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C or negedge R) begin
       if (R == 0)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_NN1P_` (p.350)

`yosys> help $_DFFE_NN1P_`

A negative edge D-type flip-flop with negative polarity set and positive polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 0 - | 1
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.140: simcells.v
```verilog
module \$_DFFE_NN1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C or negedge R) begin
       if (R == 0)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_NN_` (p.350)

`yosys> help $_DFFE_NN_`

A negative edge D-type flip-flop with negative polarity enable.
```
Truth table: D C E | Q
              -------+---
               d \ 0 | d
               - - - | q
Simulation model (verilog)
```

Listing 9.141: simcells.v
```verilog
module \$_DFFE_NN_ (D, C, E, Q);
    input D, C, E;
    output reg Q;
    always @(negedge C) begin
```

```
       if (! E) Q <= D;
    end
endmodule
```


#### `$_DFFE_NP0N_` (p.351)

`yosys> help $_DFFE_NP0N_`

A negative edge D-type flip-flop with positive polarity reset and negative polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 1 - | 0
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.142: simcells.v
```verilog
module \$_DFFE_NP0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C or posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_NP0P_` (p.351)

`yosys> help $_DFFE_NP0P_`

A negative edge D-type flip-flop with positive polarity reset and positive polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 1 - | 0
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.143: simcells.v
```verilog
module \$_DFFE_NP0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C or posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_NP1N_` (p.352)

`yosys> help $_DFFE_NP1N_`

A negative edge D-type flip-flop with positive polarity set and negative polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 1 - | 1
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.144: simcells.v
```verilog
module \$_DFFE_NP1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C or posedge R) begin
       if (R == 1)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_NP1P_` (p.352)

`yosys> help $_DFFE_NP1P_`

A negative edge D-type flip-flop with positive polarity set and positive polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 1 - | 1
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.145: simcells.v
```verilog
module \$_DFFE_NP1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C or posedge R) begin
       if (R == 1)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_NP_` (p.352)

`yosys> help $_DFFE_NP_`

A negative edge D-type flip-flop with positive polarity enable.
```
Truth table: D C E | Q
              -------+---
```

```
               d \ 1 | d
               - - - | q
Simulation model (verilog)
```

Listing 9.146: simcells.v
```verilog
module \$_DFFE_NP_ (D, C, E, Q);
    input D, C, E;
    output reg Q;
    always @(negedge C) begin
       if (E) Q <= D;
    end
endmodule
```


#### `$_DFFE_PN0N_` (p.353)

`yosys> help $_DFFE_PN0N_`

A positive edge D-type flip-flop with negative polarity reset and negative polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 0 - | 0
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.147: simcells.v
```verilog
module \$_DFFE_PN0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C or negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_PN0P_` (p.353)

`yosys> help $_DFFE_PN0P_`

A positive edge D-type flip-flop with negative polarity reset and positive polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 0 - | 0
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.148: simcells.v
```verilog
module \$_DFFE_PN0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C or negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_PN1N_` (p.354)

`yosys> help $_DFFE_PN1N_`

A positive edge D-type flip-flop with negative polarity set and negative polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 0 - | 1
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.149: simcells.v
```verilog
module \$_DFFE_PN1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C or negedge R) begin
       if (R == 0)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_PN1P_` (p.354)

`yosys> help $_DFFE_PN1P_`

A positive edge D-type flip-flop with negative polarity set and positive polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 0 - | 1
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.150: simcells.v
```verilog
module \$_DFFE_PN1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
```

```
    always @(posedge C or negedge R) begin
       if (R == 0)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_PN_` (p.355)

`yosys> help $_DFFE_PN_`

A positive edge D-type flip-flop with negative polarity enable.
```
Truth table: D C E | Q
              -------+---
               d / 0 | d
               - - - | q
Simulation model (verilog)
```

Listing 9.151: simcells.v
```verilog
module \$_DFFE_PN_ (D, C, E, Q);
    input D, C, E;
    output reg Q;
    always @(posedge C) begin
       if (! E) Q <= D;
    end
endmodule
```


#### `$_DFFE_PP0N_` (p.355)

`yosys> help $_DFFE_PP0N_`

A positive edge D-type flip-flop with positive polarity reset and negative polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 1 - | 0
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.152: simcells.v
```verilog
module \$_DFFE_PP0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C or posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_PP0P_` (p.356)

`yosys> help $_DFFE_PP0P_`

A positive edge D-type flip-flop with positive polarity reset and positive polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 1 - | 0
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.153: simcells.v
```verilog
module \$_DFFE_PP0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C or posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_PP1N_` (p.356)

`yosys> help $_DFFE_PP1N_`

A positive edge D-type flip-flop with positive polarity set and negative polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
               - - 1 - | 1
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.154: simcells.v
```verilog
module \$_DFFE_PP1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C or posedge R) begin
       if (R == 1)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_PP1P_` (p.356)

`yosys> help $_DFFE_PP1P_`

A positive edge D-type flip-flop with positive polarity set and positive polarity clock enable.
```
Truth table: D C R E | Q
              ---------+---
```

```
               - - 1 - | 1
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.155: simcells.v
```verilog
module \$_DFFE_PP1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C or posedge R) begin
       if (R == 1)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFE_PP_` (p.357)

`yosys> help $_DFFE_PP_`

A positive edge D-type flip-flop with positive polarity enable.
```
Truth table: D C E | Q
              -------+---
               d / 1 | d
               - - - | q
Simulation model (verilog)
```

Listing 9.156: simcells.v
```verilog
module \$_DFFE_PP_ (D, C, E, Q);
    input D, C, E;
    output reg Q;
    always @(posedge C) begin
       if (E) Q <= D;
    end
endmodule
```


#### `$_DFFSRE_NNNN_` (p.357)

`yosys> help $_DFFSRE_NNNN_`

A negative edge D-type flip-flop with negative polarity set, negative polarity reset and negative polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 0 0 - - | x
               - - 0 - - | 0
               - 0 - - - | 1
               \ - - 0 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.157: simcells.v
```verilog
module \$_DFFSRE_NNNN_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(negedge C, negedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
           else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_NNNP_` (p.358)

`yosys> help $_DFFSRE_NNNP_`

A negative edge D-type flip-flop with negative polarity set, negative polarity reset and positive polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 0 0 - - | x
               - - 0 - - | 0
               - 0 - - - | 1
               \ - - 1 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.158: simcells.v
```verilog
module \$_DFFSRE_NNNP_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(negedge C, negedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
           else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_NNPN_` (p.358)

`yosys> help $_DFFSRE_NNPN_`

A negative edge D-type flip-flop with negative polarity set, positive polarity reset and negative polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 0 1 - - | x
               - - 1 - - | 0
               - 0 - - - | 1
```

```
               \ - - 0 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.159: simcells.v
```verilog
module \$_DFFSRE_NNPN_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(negedge C, negedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
           else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_NNPP_` (p.359)

`yosys> help $_DFFSRE_NNPP_`

A negative edge D-type flip-flop with negative polarity set, positive polarity reset and positive polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 0 1 - - | x
               - - 1 - - | 0
               - 0 - - - | 1
               \ - - 1 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.160: simcells.v
```verilog
module \$_DFFSRE_NNPP_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(negedge C, negedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
           else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_NPNN_` (p.359)

`yosys> help $_DFFSRE_NPNN_`

A negative edge D-type flip-flop with positive polarity set, negative polarity reset and negative polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 1 0 - - | x
               - - 0 - - | 0
               - 1 - - - | 1
               \ - - 0 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.161: simcells.v
```verilog
module \$_DFFSRE_NPNN_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(negedge C, posedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
           else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_NPNP_` (p.360)

`yosys> help $_DFFSRE_NPNP_`

A negative edge D-type flip-flop with positive polarity set, negative polarity reset and positive polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 1 0 - - | x
               - - 0 - - | 0
               - 1 - - - | 1
               \ - - 1 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.162: simcells.v
```verilog
module \$_DFFSRE_NPNP_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(negedge C, posedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
           else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_NPPN_` (p.361)

`yosys> help $_DFFSRE_NPPN_`

A negative edge D-type flip-flop with positive polarity set, positive polarity reset and negative polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 1 1 - - | x
               - - 1 - - | 0
               - 1 - - - | 1
               \ - - 0 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.163: simcells.v
```verilog
module \$_DFFSRE_NPPN_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(negedge C, posedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
           else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_NPPP_` (p.361)

`yosys> help $_DFFSRE_NPPP_`

A negative edge D-type flip-flop with positive polarity set, positive polarity reset and positive polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 1 1 - - | x
               - - 1 - - | 0
               - 1 - - - | 1
               \ - - 1 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.164: simcells.v
```verilog
module \$_DFFSRE_NPPP_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(negedge C, posedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
```

```
           else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_PNNN_` (p.362)

`yosys> help $_DFFSRE_PNNN_`

A positive edge D-type flip-flop with negative polarity set, negative polarity reset and negative polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 0 0 - - | x
               - - 0 - - | 0
               - 0 - - - | 1
               / - - 0 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.165: simcells.v
```verilog
module \$_DFFSRE_PNNN_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(posedge C, negedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
           else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_PNNP_` (p.362)

`yosys> help $_DFFSRE_PNNP_`

A positive edge D-type flip-flop with negative polarity set, negative polarity reset and positive polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 0 0 - - | x
               - - 0 - - | 0
               - 0 - - - | 1
               / - - 1 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.166: simcells.v
```verilog
module \$_DFFSRE_PNNP_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
```

```
    output reg Q;
    always @(posedge C, negedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
           else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_PNPN_` (p.363)

`yosys> help $_DFFSRE_PNPN_`

A positive edge D-type flip-flop with negative polarity set, positive polarity reset and negative polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 0 1 - - | x
               - - 1 - - | 0
               - 0 - - - | 1
               / - - 0 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.167: simcells.v
```verilog
module \$_DFFSRE_PNPN_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(posedge C, negedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
           else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_PNPP_` (p.363)

`yosys> help $_DFFSRE_PNPP_`

A positive edge D-type flip-flop with negative polarity set, positive polarity reset and positive polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 0 1 - - | x
               - - 1 - - | 0
               - 0 - - - | 1
               / - - 1 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.168: simcells.v
```verilog
module \$_DFFSRE_PNPP_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(posedge C, negedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
           else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_PPNN_` (p.364)

`yosys> help $_DFFSRE_PPNN_`

A positive edge D-type flip-flop with positive polarity set, negative polarity reset and negative polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 1 0 - - | x
               - - 0 - - | 0
               - 1 - - - | 1
               / - - 0 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.169: simcells.v
```verilog
module \$_DFFSRE_PPNN_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(posedge C, posedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
           else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_PPNP_` (p.364)

`yosys> help $_DFFSRE_PPNP_`

A positive edge D-type flip-flop with positive polarity set, negative polarity reset and positive polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 1 0 - - | x
               - - 0 - - | 0
               - 1 - - - | 1
```

```
               / - - 1 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.170: simcells.v
```verilog
module \$_DFFSRE_PPNP_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(posedge C, posedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
           else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_PPPN_` (p.365)

`yosys> help $_DFFSRE_PPPN_`

A positive edge D-type flip-flop with positive polarity set, positive polarity reset and negative polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 1 1 - - | x
               - - 1 - - | 0
               - 1 - - - | 1
               / - - 0 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.171: simcells.v
```verilog
module \$_DFFSRE_PPPN_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(posedge C, posedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
           else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DFFSRE_PPPP_` (p.365)

`yosys> help $_DFFSRE_PPPP_`

A positive edge D-type flip-flop with positive polarity set, positive polarity reset and positive polarity
clock enable.
```
Truth table: C S R E D | Q
              -----------+---
               - 1 1 - - | x
               - - 1 - - | 0
               - 1 - - - | 1
               / - - 1 d | d
               - - - - - | q
Simulation model (verilog)
```

Listing 9.172: simcells.v
```verilog
module \$_DFFSRE_PPPP_ (C, S, R, E, D, Q);
    input C, S, R, E, D;
    output reg Q;
    always @(posedge C, posedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
           else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DFFSR_NNN_` (p.366)

`yosys> help $_DFFSR_NNN_`

A negative edge D-type flip-flop with negative polarity set and negative polarity reset.
```
Truth table: C S R D | Q
              ---------+---
               - 0 0 - | x
               - - 0 - | 0
               - 0 - - | 1
               \ - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.173: simcells.v
```verilog
module \$_DFFSR_NNN_ (C, S, R, D, Q);
    input C, S, R, D;
    output reg Q;
    always @(negedge C, negedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFFSR_NNP_` (p.366)

`yosys> help $_DFFSR_NNP_`

A negative edge D-type flip-flop with negative polarity set and positive polarity reset.
```
Truth table: C S R D | Q
              ---------+---
               - 0 1 - | x
               - - 1 - | 0
               - 0 - - | 1
               \ - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.174: simcells.v
```verilog
module \$_DFFSR_NNP_ (C, S, R, D, Q);
    input C, S, R, D;
    output reg Q;
    always @(negedge C, negedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFFSR_NPN_` (p.367)

`yosys> help $_DFFSR_NPN_`

A negative edge D-type flip-flop with positive polarity set and negative polarity reset.
```
Truth table: C S R D | Q
              ---------+---
               - 1 0 - | x
               - - 0 - | 0
               - 1 - - | 1
               \ - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.175: simcells.v
```verilog
module \$_DFFSR_NPN_ (C, S, R, D, Q);
    input C, S, R, D;
    output reg Q;
    always @(negedge C, posedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
       else
           Q <= D;
```

```
    end
endmodule
```


#### `$_DFFSR_NPP_` (p.368)

`yosys> help $_DFFSR_NPP_`

A negative edge D-type flip-flop with positive polarity set and positive polarity reset.
```
Truth table: C S R D | Q
              ---------+---
               - 1 1 - | x
               - - 1 - | 0
               - 1 - - | 1
               \ - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.176: simcells.v
```verilog
module \$_DFFSR_NPP_ (C, S, R, D, Q);
    input C, S, R, D;
    output reg Q;
    always @(negedge C, posedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFFSR_PNN_` (p.368)

`yosys> help $_DFFSR_PNN_`

A positive edge D-type flip-flop with negative polarity set and negative polarity reset.
```
Truth table: C S R D | Q
              ---------+---
               - 0 0 - | x
               - - 0 - | 0
               - 0 - - | 1
               / - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.177: simcells.v
```verilog
module \$_DFFSR_PNN_ (C, S, R, D, Q);
    input C, S, R, D;
    output reg Q;
    always @(posedge C, negedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
```

```
       else if (S == 0)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFFSR_PNP_` (p.369)

`yosys> help $_DFFSR_PNP_`

A positive edge D-type flip-flop with negative polarity set and positive polarity reset.
```
Truth table: C S R D | Q
              ---------+---
               - 0 1 - | x
               - - 1 - | 0
               - 0 - - | 1
               / - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.178: simcells.v
```verilog
module \$_DFFSR_PNP_ (C, S, R, D, Q);
    input C, S, R, D;
    output reg Q;
    always @(posedge C, negedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFFSR_PPN_` (p.369)

`yosys> help $_DFFSR_PPN_`

A positive edge D-type flip-flop with positive polarity set and negative polarity reset.
```
Truth table: C S R D | Q
              ---------+---
               - 1 0 - | x
               - - 0 - | 0
               - 1 - - | 1
               / - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.179: simcells.v
```verilog
module \$_DFFSR_PPN_ (C, S, R, D, Q);
    input C, S, R, D;
```

```
    output reg Q;
    always @(posedge C, posedge S, negedge R) begin
       if (R == 0)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFFSR_PPP_` (p.370)

`yosys> help $_DFFSR_PPP_`

A positive edge D-type flip-flop with positive polarity set and positive polarity reset.
```
Truth table: C S R D | Q
              ---------+---
               - 1 1 - | x
               - - 1 - | 0
               - 1 - - | 1
               / - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.180: simcells.v
```verilog
module \$_DFFSR_PPP_ (C, S, R, D, Q);
    input C, S, R, D;
    output reg Q;
    always @(posedge C, posedge S, posedge R) begin
       if (R == 1)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFF_NN0_` (p.370)

`yosys> help $_DFF_NN0_`

A negative edge D-type flip-flop with negative polarity reset.
```
Truth table: D C R | Q
              -------+---
               - - 0 | 0
               d \ - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.181: simcells.v
```verilog
module \$_DFF_NN0_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(negedge C or negedge R) begin
       if (R == 0)
           Q <= 0;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFF_NN1_` (p.371)

`yosys> help $_DFF_NN1_`

A negative edge D-type flip-flop with negative polarity set.
```
Truth table: D C R | Q
              -------+---
               - - 0 | 1
               d \ - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.182: simcells.v
```verilog
module \$_DFF_NN1_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(negedge C or negedge R) begin
       if (R == 0)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFF_NP0_` (p.371)

`yosys> help $_DFF_NP0_`

A negative edge D-type flip-flop with positive polarity reset.
```
Truth table: D C R | Q
              -------+---
               - - 1 | 0
               d \ - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.183: simcells.v
```verilog
module \$_DFF_NP0_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
```

```
    always @(negedge C or posedge R) begin
       if (R == 1)
           Q <= 0;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFF_NP1_` (p.372)

`yosys> help $_DFF_NP1_`

A negative edge D-type flip-flop with positive polarity set.
```
Truth table: D C R | Q
              -------+---
               - - 1 | 1
               d \ - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.184: simcells.v
```verilog
module \$_DFF_NP1_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(negedge C or posedge R) begin
       if (R == 1)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFF_N_` (p.372)

`yosys> help $_DFF_N_`

A negative edge D-type flip-flop.
```
Truth table: D C | Q
              -----+---
               d \ | d
               - - | q
Simulation model (verilog)
```

Listing 9.185: simcells.v
```verilog
module \$_DFF_N_ (D, C, Q);
    input D, C;
    output reg Q;
    always @(negedge C) begin
       Q <= D;
    end
endmodule
```


#### `$_DFF_PN0_` (p.373)

`yosys> help $_DFF_PN0_`

A positive edge D-type flip-flop with negative polarity reset.
```
Truth table: D C R | Q
              -------+---
               - - 0 | 0
               d / - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.186: simcells.v
```verilog
module \$_DFF_PN0_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(posedge C or negedge R) begin
       if (R == 0)
           Q <= 0;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFF_PN1_` (p.373)

`yosys> help $_DFF_PN1_`

A positive edge D-type flip-flop with negative polarity set.
```
Truth table: D C R | Q
              -------+---
               - - 0 | 1
               d / - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.187: simcells.v
```verilog
module \$_DFF_PN1_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(posedge C or negedge R) begin
       if (R == 0)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFF_PP0_` (p.373)

`yosys> help $_DFF_PP0_`

A positive edge D-type flip-flop with positive polarity reset.
```
Truth table: D C R | Q
              -------+---
```

```
               - - 1 | 0
               d / - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.188: simcells.v
```verilog
module \$_DFF_PP0_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(posedge C or posedge R) begin
       if (R == 1)
           Q <= 0;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFF_PP1_` (p.374)

`yosys> help $_DFF_PP1_`

A positive edge D-type flip-flop with positive polarity set.
```
Truth table: D C R | Q
              -------+---
               - - 1 | 1
               d / - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.189: simcells.v
```verilog
module \$_DFF_PP1_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(posedge C or posedge R) begin
       if (R == 1)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_DFF_P_` (p.374)

`yosys> help $_DFF_P_`

A positive edge D-type flip-flop.
```
Truth table: D C | Q
              -----+---
               d / | d
               - - | q
Simulation model (verilog)
```

Listing 9.190: simcells.v
```verilog
module \$_DFF_P_ (D, C, Q);
    input D, C;
    output reg Q;
    always @(posedge C) begin
       Q <= D;
    end
endmodule
```


#### `$_FF_` (p.375)

`yosys> help $_FF_`

A D-type flip-flop that is clocked from the implicit global clock. (This cell type is usually only used in
netlists for formal verification.)
```
Simulation model (verilog)
```

Listing 9.191: simcells.v
```verilog
module \$_FF_ (D, Q);
    input D;
    output reg Q;
    always @($global_clock) begin
       Q <= D;
    end
endmodule
```


#### `$_SDFFCE_NN0N_` (p.375)

`yosys> help $_SDFFCE_NN0N_`

A negative edge D-type flip-flop with negative polarity synchronous reset and negative polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 0 0 | 0
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.192: simcells.v
```verilog
module \$_SDFFCE_NN0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (E == 0) begin
           if (R == 0)
               Q <= 0;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_NN0P_` (p.375)

`yosys> help $_SDFFCE_NN0P_`

A negative edge D-type flip-flop with negative polarity synchronous reset and positive polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 0 1 | 0
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.193: simcells.v
```verilog
module \$_SDFFCE_NN0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (E == 1) begin
           if (R == 0)
               Q <= 0;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_NN1N_` (p.376)

`yosys> help $_SDFFCE_NN1N_`

A negative edge D-type flip-flop with negative polarity synchronous set and negative polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 0 0 | 1
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.194: simcells.v
```verilog
module \$_SDFFCE_NN1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (E == 0) begin
           if (R == 0)
               Q <= 1;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_NN1P_` (p.377)

`yosys> help $_SDFFCE_NN1P_`

A negative edge D-type flip-flop with negative polarity synchronous set and positive polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 0 1 | 1
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.195: simcells.v
```verilog
module \$_SDFFCE_NN1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (E == 1) begin
           if (R == 0)
               Q <= 1;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_NP0N_` (p.377)

`yosys> help $_SDFFCE_NP0N_`

A negative edge D-type flip-flop with positive polarity synchronous reset and negative polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 1 0 | 0
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.196: simcells.v
```verilog
module \$_SDFFCE_NP0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (E == 0) begin
           if (R == 1)
               Q <= 0;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_NP0P_` (p.378)

`yosys> help $_SDFFCE_NP0P_`

A negative edge D-type flip-flop with positive polarity synchronous reset and positive polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 1 1 | 0
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.197: simcells.v
```verilog
module \$_SDFFCE_NP0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (E == 1) begin
           if (R == 1)
               Q <= 0;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_NP1N_` (p.378)

`yosys> help $_SDFFCE_NP1N_`

A negative edge D-type flip-flop with positive polarity synchronous set and negative polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 1 0 | 1
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.198: simcells.v
```verilog
module \$_SDFFCE_NP1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (E == 0) begin
           if (R == 1)
               Q <= 1;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_NP1P_` (p.379)

`yosys> help $_SDFFCE_NP1P_`

A negative edge D-type flip-flop with positive polarity synchronous set and positive polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 1 1 | 1
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.199: simcells.v
```verilog
module \$_SDFFCE_NP1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (E == 1) begin
           if (R == 1)
               Q <= 1;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_PN0N_` (p.379)

`yosys> help $_SDFFCE_PN0N_`

A positive edge D-type flip-flop with negative polarity synchronous reset and negative polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 0 0 | 0
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.200: simcells.v
```verilog
module \$_SDFFCE_PN0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (E == 0) begin
           if (R == 0)
               Q <= 0;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_PN0P_` (p.380)

`yosys> help $_SDFFCE_PN0P_`

A positive edge D-type flip-flop with negative polarity synchronous reset and positive polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 0 1 | 0
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.201: simcells.v
```verilog
module \$_SDFFCE_PN0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (E == 1) begin
           if (R == 0)
               Q <= 0;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_PN1N_` (p.380)

`yosys> help $_SDFFCE_PN1N_`

A positive edge D-type flip-flop with negative polarity synchronous set and negative polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 0 0 | 1
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.202: simcells.v
```verilog
module \$_SDFFCE_PN1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (E == 0) begin
           if (R == 0)
               Q <= 1;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_PN1P_` (p.381)

`yosys> help $_SDFFCE_PN1P_`

A positive edge D-type flip-flop with negative polarity synchronous set and positive polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 0 1 | 1
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.203: simcells.v
```verilog
module \$_SDFFCE_PN1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (E == 1) begin
           if (R == 0)
               Q <= 1;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_PP0N_` (p.381)

`yosys> help $_SDFFCE_PP0N_`

A positive edge D-type flip-flop with positive polarity synchronous reset and negative polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 1 0 | 0
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.204: simcells.v
```verilog
module \$_SDFFCE_PP0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (E == 0) begin
           if (R == 1)
               Q <= 0;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_PP0P_` (p.382)

`yosys> help $_SDFFCE_PP0P_`

A positive edge D-type flip-flop with positive polarity synchronous reset and positive polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 1 1 | 0
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.205: simcells.v
```verilog
module \$_SDFFCE_PP0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (E == 1) begin
           if (R == 1)
               Q <= 0;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_PP1N_` (p.382)

`yosys> help $_SDFFCE_PP1N_`

A positive edge D-type flip-flop with positive polarity synchronous set and negative polarity clock
enable (with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 1 0 | 1
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.206: simcells.v
```verilog
module \$_SDFFCE_PP1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (E == 0) begin
           if (R == 1)
               Q <= 1;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFCE_PP1P_` (p.383)

`yosys> help $_SDFFCE_PP1P_`

A positive edge D-type flip-flop with positive polarity synchronous set and positive polarity clock enable
(with clock enable having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 1 1 | 1
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.207: simcells.v
```verilog
module \$_SDFFCE_PP1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (E == 1) begin
           if (R == 1)
               Q <= 1;
           else
               Q <= D;
       end
    end
endmodule
```


#### `$_SDFFE_NN0N_` (p.383)

`yosys> help $_SDFFE_NN0N_`

A negative edge D-type flip-flop with negative polarity synchronous reset and negative polarity clock
enable (with reset having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 0 - | 0
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.208: simcells.v
```verilog
module \$_SDFFE_NN0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (R == 0)
           Q <= 0;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_NN0P_` (p.383)

`yosys> help $_SDFFE_NN0P_`

A negative edge D-type flip-flop with negative polarity synchronous reset and positive polarity clock
enable (with reset having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 0 - | 0
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.209: simcells.v
```verilog
module \$_SDFFE_NN0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (R == 0)
           Q <= 0;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_NN1N_` (p.384)

`yosys> help $_SDFFE_NN1N_`

A negative edge D-type flip-flop with negative polarity synchronous set and negative polarity clock
enable (with set having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 0 - | 1
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.210: simcells.v
```verilog
module \$_SDFFE_NN1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (R == 0)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_NN1P_` (p.384)

`yosys> help $_SDFFE_NN1P_`

A negative edge D-type flip-flop with negative polarity synchronous set and positive polarity clock
enable (with set having priority).
```
Truth table: D C R E | Q
              ---------+---
```

```
               - \ 0 - | 1
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.211: simcells.v
```verilog
module \$_SDFFE_NN1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (R == 0)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_NP0N_` (p.385)

`yosys> help $_SDFFE_NP0N_`

A negative edge D-type flip-flop with positive polarity synchronous reset and negative polarity clock
enable (with reset having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 1 - | 0
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.212: simcells.v
```verilog
module \$_SDFFE_NP0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (R == 1)
           Q <= 0;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_NP0P_` (p.385)

`yosys> help $_SDFFE_NP0P_`

A negative edge D-type flip-flop with positive polarity synchronous reset and positive polarity clock
enable (with reset having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 1 - | 0
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.213: simcells.v
```verilog
module \$_SDFFE_NP0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (R == 1)
           Q <= 0;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_NP1N_` (p.386)

`yosys> help $_SDFFE_NP1N_`

A negative edge D-type flip-flop with positive polarity synchronous set and negative polarity clock
enable (with set having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 1 - | 1
               d \ - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.214: simcells.v
```verilog
module \$_SDFFE_NP1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (R == 1)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_NP1P_` (p.386)

`yosys> help $_SDFFE_NP1P_`

A negative edge D-type flip-flop with positive polarity synchronous set and positive polarity clock
enable (with set having priority).
```
Truth table: D C R E | Q
              ---------+---
               - \ 1 - | 1
               d \ - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.215: simcells.v
```verilog
module \$_SDFFE_NP1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(negedge C) begin
       if (R == 1)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_PN0N_` (p.387)

`yosys> help $_SDFFE_PN0N_`

A positive edge D-type flip-flop with negative polarity synchronous reset and negative polarity clock
enable (with reset having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 0 - | 0
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.216: simcells.v
```verilog
module \$_SDFFE_PN0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (R == 0)
           Q <= 0;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_PN0P_` (p.387)

`yosys> help $_SDFFE_PN0P_`

A positive edge D-type flip-flop with negative polarity synchronous reset and positive polarity clock
enable (with reset having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 0 - | 0
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.217: simcells.v
```verilog
module \$_SDFFE_PN0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (R == 0)
           Q <= 0;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_PN1N_` (p.388)

`yosys> help $_SDFFE_PN1N_`

A positive edge D-type flip-flop with negative polarity synchronous set and negative polarity clock
enable (with set having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 0 - | 1
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.218: simcells.v
```verilog
module \$_SDFFE_PN1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (R == 0)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_PN1P_` (p.388)

`yosys> help $_SDFFE_PN1P_`

A positive edge D-type flip-flop with negative polarity synchronous set and positive polarity clock
enable (with set having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 0 - | 1
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.219: simcells.v
```verilog
module \$_SDFFE_PN1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (R == 0)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_PP0N_` (p.389)

`yosys> help $_SDFFE_PP0N_`

A positive edge D-type flip-flop with positive polarity synchronous reset and negative polarity clock
enable (with reset having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 1 - | 0
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.220: simcells.v
```verilog
module \$_SDFFE_PP0N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (R == 1)
           Q <= 0;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_PP0P_` (p.389)

`yosys> help $_SDFFE_PP0P_`

A positive edge D-type flip-flop with positive polarity synchronous reset and positive polarity clock
enable (with reset having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 1 - | 0
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.221: simcells.v
```verilog
module \$_SDFFE_PP0P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (R == 1)
           Q <= 0;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_PP1N_` (p.390)

`yosys> help $_SDFFE_PP1N_`

A positive edge D-type flip-flop with positive polarity synchronous set and negative polarity clock
enable (with set having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 1 - | 1
               d / - 0 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.222: simcells.v
```verilog
module \$_SDFFE_PP1N_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (R == 1)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_SDFFE_PP1P_` (p.390)

`yosys> help $_SDFFE_PP1P_`

A positive edge D-type flip-flop with positive polarity synchronous set and positive polarity clock enable
(with set having priority).
```
Truth table: D C R E | Q
              ---------+---
               - / 1 - | 1
               d / - 1 | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.223: simcells.v
```verilog
module \$_SDFFE_PP1P_ (D, C, R, E, Q);
    input D, C, R, E;
    output reg Q;
    always @(posedge C) begin
       if (R == 1)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_SDFF_NN0_` (p.391)

`yosys> help $_SDFF_NN0_`

A negative edge D-type flip-flop with negative polarity synchronous reset.
```
Truth table: D C R | Q
              -------+---
               - \ 0 | 0
               d \ - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.224: simcells.v
```verilog
module \$_SDFF_NN0_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(negedge C) begin
       if (R == 0)
           Q <= 0;
       else
           Q <= D;
    end
endmodule
```


#### `$_SDFF_NN1_` (p.391)

`yosys> help $_SDFF_NN1_`

A negative edge D-type flip-flop with negative polarity synchronous set.
```
Truth table: D C R | Q
              -------+---
               - \ 0 | 1
               d \ - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.225: simcells.v
```verilog
module \$_SDFF_NN1_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
```

```
    always @(negedge C) begin
       if (R == 0)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_SDFF_NP0_` (p.392)

`yosys> help $_SDFF_NP0_`

A negative edge D-type flip-flop with positive polarity synchronous reset.
```
Truth table: D C R | Q
              -------+---
               - \ 1 | 0
               d \ - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.226: simcells.v
```verilog
module \$_SDFF_NP0_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(negedge C) begin
       if (R == 1)
           Q <= 0;
       else
           Q <= D;
    end
endmodule
```


#### `$_SDFF_NP1_` (p.392)

`yosys> help $_SDFF_NP1_`

A negative edge D-type flip-flop with positive polarity synchronous set.
```
Truth table: D C R | Q
              -------+---
               - \ 1 | 1
               d \ - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.227: simcells.v
```verilog
module \$_SDFF_NP1_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(negedge C) begin
       if (R == 1)
           Q <= 1;
       else
```

```
           Q <= D;
    end
endmodule
```


#### `$_SDFF_PN0_` (p.393)

`yosys> help $_SDFF_PN0_`

A positive edge D-type flip-flop with negative polarity synchronous reset.
```
Truth table: D C R | Q
              -------+---
               - / 0 | 0
               d / - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.228: simcells.v
```verilog
module \$_SDFF_PN0_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(posedge C) begin
       if (R == 0)
           Q <= 0;
       else
           Q <= D;
    end
endmodule
```


#### `$_SDFF_PN1_` (p.393)

`yosys> help $_SDFF_PN1_`

A positive edge D-type flip-flop with negative polarity synchronous set.
```
Truth table: D C R | Q
              -------+---
               - / 0 | 1
               d / - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.229: simcells.v
```verilog
module \$_SDFF_PN1_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(posedge C) begin
       if (R == 0)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


#### `$_SDFF_PP0_` (p.394)

`yosys> help $_SDFF_PP0_`

A positive edge D-type flip-flop with positive polarity synchronous reset.
```
Truth table: D C R | Q
              -------+---
               - / 1 | 0
               d / - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.230: simcells.v
```verilog
module \$_SDFF_PP0_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(posedge C) begin
       if (R == 1)
           Q <= 0;
       else
           Q <= D;
    end
endmodule
```


#### `$_SDFF_PP1_` (p.394)

`yosys> help $_SDFF_PP1_`

A positive edge D-type flip-flop with positive polarity synchronous set.
```
Truth table: D C R | Q
              -------+---
               - / 1 | 1
               d / - | d
               - - - | q
Simulation model (verilog)
```

Listing 9.231: simcells.v
```verilog
module \$_SDFF_PP1_ (D, C, R, Q);
    input D, C, R;
    output reg Q;
    always @(posedge C) begin
       if (R == 1)
           Q <= 1;
       else
           Q <= D;
    end
endmodule
```


### 9.2.4 Latch cells (p.394)

The cell types `$_DLATCH_N_` and `$_DLATCH_P_` represent d-type latches.
Table 9.12: Cell types for basic latches
Verilog Cell Type
```
always @ * if (! E) Q <= D $_DLATCH_N_
always @ * if (E) Q <= D $_DLATCH_P_
```

The cell types `$_DLATCH_[NP][NP][01]_` implement d-type latches with reset. The values in the table for
these cell types relate to the following Verilog code template:
```
always @ *
   if (R == RST_LVL)
      Q <= RST_VAL;
   else if (E == EN_LVL)
      Q <= D;
```

Table 9.13: Cell types for gate level logic networks (latches with
reset)
𝐸𝑛𝐿𝑣𝑙 𝑅𝑠𝑡𝐿𝑣𝑙 𝑅𝑠𝑡𝑉 𝑎𝑙 Cell Type
```
0 0 0 $_DLATCH_NN0_
0 0 1 $_DLATCH_NN1_
0 1 0 $_DLATCH_NP0_
0 1 1 $_DLATCH_NP1_
1 0 0 $_DLATCH_PN0_
1 0 1 $_DLATCH_PN1_
1 1 0 $_DLATCH_PP0_
1 1 1 $_DLATCH_PP1_
```

The cell types `$_DLATCHSR_[NP][NP][NP]_` implement d-type latches with set and reset. The values in the
table for these cell types relate to the following Verilog code template:
```
always @ *
   if (R == RST_LVL)
      Q <= 0;
   else if (S == SET_LVL)
      Q <= 1;
   else if (E == EN_LVL)
      Q <= D;
```

Table 9.14: Cell types for gate level logic networks (latches with
set and reset)
𝐸𝑛𝐿𝑣𝑙 𝑆𝑒𝑡𝐿𝑣𝑙 𝑅𝑠𝑡𝐿𝑣𝑙 Cell Type
```
0 0 0 $_DLATCHSR_NNN_
0 0 1 $_DLATCHSR_NNP_
0 1 0 $_DLATCHSR_NPN_
0 1 1 $_DLATCHSR_NPP_
1 0 0 $_DLATCHSR_PNN_
1 0 1 $_DLATCHSR_PNP_
1 1 0 $_DLATCHSR_PPN_
1 1 1 $_DLATCHSR_PPP_
```

The cell types `$_SR_[NP][NP]_` implement sr-type latches. The values in the table for these cell types relate
to the following Verilog code template:
```
always @ *
   if (R == RST_LVL)
      Q <= 0;
   else if (S == SET_LVL)
      Q <= 1;
```

Table 9.15: Cell types for gate level logic networks (SR latches)
𝑆𝑒𝑡𝐿𝑣𝑙 𝑅𝑠𝑡𝐿𝑣𝑙 Cell Type
```
0 0 $_SR_NN_
0 1 $_SR_NP_
1 0 $_SR_PN_
1 1 $_SR_PP_
```


#### `$_DLATCHSR_NNN_` (p.396)

`yosys> help $_DLATCHSR_NNN_`

A negative enable D-type latch with negative polarity set and negative polarity reset.
```
Truth table: E S R D | Q
              ---------+---
               - - 0 - | 0
               - 0 - - | 1
               0 - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.232: simcells.v
```verilog
module \$_DLATCHSR_NNN_ (E, S, R, D, Q);
    input E, S, R, D;
    output reg Q;
    always @ * begin
       if (R == 0)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DLATCHSR_NNP_` (p.396)

`yosys> help $_DLATCHSR_NNP_`

A negative enable D-type latch with negative polarity set and positive polarity reset.
```
Truth table: E S R D | Q
              ---------+---
               - - 1 - | 0
               - 0 - - | 1
```

```
               0 - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.233: simcells.v
```verilog
module \$_DLATCHSR_NNP_ (E, S, R, D, Q);
    input E, S, R, D;
    output reg Q;
    always @ * begin
       if (R == 1)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DLATCHSR_NPN_` (p.397)

`yosys> help $_DLATCHSR_NPN_`

A negative enable D-type latch with positive polarity set and negative polarity reset.
```
Truth table: E S R D | Q
              ---------+---
               - - 0 - | 0
               - 1 - - | 1
               0 - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.234: simcells.v
```verilog
module \$_DLATCHSR_NPN_ (E, S, R, D, Q);
    input E, S, R, D;
    output reg Q;
    always @ * begin
       if (R == 0)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DLATCHSR_NPP_` (p.397)

`yosys> help $_DLATCHSR_NPP_`

A negative enable D-type latch with positive polarity set and positive polarity reset.
```
Truth table: E S R D | Q
              ---------+---
```

```
               - - 1 - | 0
               - 1 - - | 1
               0 - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.235: simcells.v
```verilog
module \$_DLATCHSR_NPP_ (E, S, R, D, Q);
    input E, S, R, D;
    output reg Q;
    always @ * begin
       if (R == 1)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DLATCHSR_PNN_` (p.398)

`yosys> help $_DLATCHSR_PNN_`

A positive enable D-type latch with negative polarity set and negative polarity reset.
```
Truth table: E S R D | Q
              ---------+---
               - - 0 - | 0
               - 0 - - | 1
               1 - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.236: simcells.v
```verilog
module \$_DLATCHSR_PNN_ (E, S, R, D, Q);
    input E, S, R, D;
    output reg Q;
    always @ * begin
       if (R == 0)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DLATCHSR_PNP_` (p.398)

`yosys> help $_DLATCHSR_PNP_`

A positive enable D-type latch with negative polarity set and positive polarity reset.
```
Truth table: E S R D | Q
              ---------+---
               - - 1 - | 0
               - 0 - - | 1
               1 - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.237: simcells.v
```verilog
module \$_DLATCHSR_PNP_ (E, S, R, D, Q);
    input E, S, R, D;
    output reg Q;
    always @ * begin
       if (R == 1)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DLATCHSR_PPN_` (p.399)

`yosys> help $_DLATCHSR_PPN_`

A positive enable D-type latch with positive polarity set and negative polarity reset.
```
Truth table: E S R D | Q
              ---------+---
               - - 0 - | 0
               - 1 - - | 1
               1 - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.238: simcells.v
```verilog
module \$_DLATCHSR_PPN_ (E, S, R, D, Q);
    input E, S, R, D;
    output reg Q;
    always @ * begin
       if (R == 0)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DLATCHSR_PPP_` (p.399)

`yosys> help $_DLATCHSR_PPP_`

A positive enable D-type latch with positive polarity set and positive polarity reset.
```
Truth table: E S R D | Q
              ---------+---
               - - 1 - | 0
               - 1 - - | 1
               1 - - d | d
               - - - - | q
Simulation model (verilog)
```

Listing 9.239: simcells.v
```verilog
module \$_DLATCHSR_PPP_ (E, S, R, D, Q);
    input E, S, R, D;
    output reg Q;
    always @ * begin
       if (R == 1)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DLATCH_NN0_` (p.400)

`yosys> help $_DLATCH_NN0_`

A negative enable D-type latch with negative polarity reset.
```
Truth table: E R D | Q
              -------+---
               - 0 - | 0
               0 - d | d
               - - - | q
Simulation model (verilog)
```

Listing 9.240: simcells.v
```verilog
module \$_DLATCH_NN0_ (E, R, D, Q);
    input E, R, D;
    output reg Q;
    always @ * begin
       if (R == 0)
                   Q <= 0;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DLATCH_NN1_` (p.400)

`yosys> help $_DLATCH_NN1_`

A negative enable D-type latch with negative polarity set.
```
Truth table: E R D | Q
              -------+---
```

```
               - 0 - | 1
               0 - d | d
               - - - | q
Simulation model (verilog)
```

Listing 9.241: simcells.v
```verilog
module \$_DLATCH_NN1_ (E, R, D, Q);
    input E, R, D;
    output reg Q;
    always @ * begin
       if (R == 0)
                   Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DLATCH_NP0_` (p.401)

`yosys> help $_DLATCH_NP0_`

A negative enable D-type latch with positive polarity reset.
```
Truth table: E R D | Q
              -------+---
               - 1 - | 0
               0 - d | d
               - - - | q
Simulation model (verilog)
```

Listing 9.242: simcells.v
```verilog
module \$_DLATCH_NP0_ (E, R, D, Q);
    input E, R, D;
    output reg Q;
    always @ * begin
       if (R == 1)
                   Q <= 0;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DLATCH_NP1_` (p.401)

`yosys> help $_DLATCH_NP1_`

A negative enable D-type latch with positive polarity set.
```
Truth table: E R D | Q
              -------+---
               - 1 - | 1
               0 - d | d
               - - - | q
Simulation model (verilog)
```

Listing 9.243: simcells.v
```verilog
module \$_DLATCH_NP1_ (E, R, D, Q);
    input E, R, D;
    output reg Q;
    always @ * begin
       if (R == 1)
                   Q <= 1;
       else if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DLATCH_N_` (p.402)

`yosys> help $_DLATCH_N_`

A negative enable D-type latch.
```
Truth table: E D | Q
              -----+---
               0 d | d
               - - | q
Simulation model (verilog)
```

Listing 9.244: simcells.v
```verilog
module \$_DLATCH_N_ (E, D, Q);
    input E, D;
    output reg Q;
    always @ * begin
       if (E == 0)
           Q <= D;
    end
endmodule
```


#### `$_DLATCH_PN0_` (p.402)

`yosys> help $_DLATCH_PN0_`

A positive enable D-type latch with negative polarity reset.
```
Truth table: E R D | Q
              -------+---
               - 0 - | 0
               1 - d | d
               - - - | q
Simulation model (verilog)
```

Listing 9.245: simcells.v
```verilog
module \$_DLATCH_PN0_ (E, R, D, Q);
    input E, R, D;
    output reg Q;
    always @ * begin
       if (R == 0)
                   Q <= 0;
```

```
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DLATCH_PN1_` (p.403)

`yosys> help $_DLATCH_PN1_`

A positive enable D-type latch with negative polarity set.
```
Truth table: E R D | Q
              -------+---
               - 0 - | 1
               1 - d | d
               - - - | q
Simulation model (verilog)
```

Listing 9.246: simcells.v
```verilog
module \$_DLATCH_PN1_ (E, R, D, Q);
    input E, R, D;
    output reg Q;
    always @ * begin
       if (R == 0)
                   Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DLATCH_PP0_` (p.403)

`yosys> help $_DLATCH_PP0_`

A positive enable D-type latch with positive polarity reset.
```
Truth table: E R D | Q
              -------+---
               - 1 - | 0
               1 - d | d
               - - - | q
Simulation model (verilog)
```

Listing 9.247: simcells.v
```verilog
module \$_DLATCH_PP0_ (E, R, D, Q);
    input E, R, D;
    output reg Q;
    always @ * begin
       if (R == 1)
                   Q <= 0;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DLATCH_PP1_` (p.404)

`yosys> help $_DLATCH_PP1_`

A positive enable D-type latch with positive polarity set.
```
Truth table: E R D | Q
              -------+---
               - 1 - | 1
               1 - d | d
               - - - | q
Simulation model (verilog)
```

Listing 9.248: simcells.v
```verilog
module \$_DLATCH_PP1_ (E, R, D, Q);
    input E, R, D;
    output reg Q;
    always @ * begin
       if (R == 1)
                   Q <= 1;
       else if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_DLATCH_P_` (p.404)

`yosys> help $_DLATCH_P_`

A positive enable D-type latch.
```
Truth table: E D | Q
              -----+---
               1 d | d
               - - | q
Simulation model (verilog)
```

Listing 9.249: simcells.v
```verilog
module \$_DLATCH_P_ (E, D, Q);
    input E, D;
    output reg Q;
    always @ * begin
       if (E == 1)
           Q <= D;
    end
endmodule
```


#### `$_SR_NN_` (p.404)

`yosys> help $_SR_NN_`

A set-reset latch with negative polarity SET and negative polarity RESET.
```
Truth table: S R | Q
              -----+---
               - 0 | 0
               0 - | 1
               - - | q
Simulation model (verilog)
```

Listing 9.250: simcells.v
```verilog
module \$_SR_NN_ (S, R, Q);
    input S, R;
    output reg Q;
    always @ * begin
       if (R == 0)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
    end
endmodule
```


#### `$_SR_NP_` (p.405)

`yosys> help $_SR_NP_`

A set-reset latch with negative polarity SET and positive polarity RESET.
```
Truth table: S R | Q
              -----+---
               - 1 | 0
               0 - | 1
               - - | q
Simulation model (verilog)
```

Listing 9.251: simcells.v
```verilog
module \$_SR_NP_ (S, R, Q);
    input S, R;
    output reg Q;
    always @ * begin
       if (R == 1)
           Q <= 0;
       else if (S == 0)
           Q <= 1;
    end
endmodule
```


#### `$_SR_PN_` (p.405)

`yosys> help $_SR_PN_`

A set-reset latch with positive polarity SET and negative polarity RESET.
```
Truth table: S R | Q
              -----+---
               - 0 | 0
               1 - | 1
               - - | q
Simulation model (verilog)
```

Listing 9.252: simcells.v
```verilog
module \$_SR_PN_ (S, R, Q);
    input S, R;
```

```
    output reg Q;
    always @ * begin
       if (R == 0)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
    end
endmodule
```


#### `$_SR_PP_` (p.406)

`yosys> help $_SR_PP_`

A set-reset latch with positive polarity SET and positive polarity RESET.
```
Truth table: S R | Q
              -----+---
               - 1 | 0
               1 - | 1
               - - | q
Simulation model (verilog)
```

Listing 9.253: simcells.v
```verilog
module \$_SR_PP_ (S, R, Q);
    input S, R;
    output reg Q;
    always @ * begin
       if (R == 1)
           Q <= 0;
       else if (S == 1)
           Q <= 1;
    end
endmodule
```


### 9.2.5 Other gate-level cells (p.406)


### Other gate-level cells (p.406)


#### `$_TBUF_` (p.406)

`yosys> help $_TBUF_`

A tri-state buffer.
```
Truth table: A E | Y
               -----+---
               a 1 | a
               - 0 | z
Simulation model (verilog)
```

Listing 9.254: simcells.v
```verilog
module \$_TBUF_ (A, E, Y);
```

473
```
input A, E;
```

474
```
output Y;
```

475
```
assign Y= E ? A: 1 'bz;
```

476
477 `endmodule`

## 9.3 Cell properties (p.407)

```
is_evaluable
```

These cells are able to be used in conjunction with the `eval` command. Some passes, such as `opt_expr`,
may also be able to perform additional optimizations on cells which are evaluable.
```
x-aware
```

Some passes will treat these cells as the non ‘x’ aware cell. For example, during synthesis `$eqx` will
typically be treated as `$eq`.
```
x-output
```

These cells can produce ‘x’ output even if all inputs are defined. For example, a `$div` cell with divisor
(`B`) equal to zero has undefined output.
Refer to the propindex for the list of cells with a given property.
