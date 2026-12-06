# Chapter 9.1.1–9.1.3: Word-Level Unary, Binary & Mux Cells

## Section Contents

- [Internal cell library (p.249)](#internal-cell-library-p249)
- [9.1 Word-level cells (p.249)](#91-word-level-cells-p249)
  - [9.1.1 Unary operators (p.249)](#911-unary-operators-p249)
  - [9.1.2 Binary operators (p.255)](#912-binary-operators-p255)
  - [9.1.3 Multiplexers (p.275)](#913-multiplexers-p275)

---


# Internal cell library (p.249)

The intermediate language used by Yosys (RTLIL) represents logic and memory with a series of cells. This
section provides details for those cells, breaking them down into two major categories: coarse-grain word-
level cells; and fine-grain gate-level cells. An additional section contains a list of properties which may be
shared across multiple cells.

## 9.1 Word-level cells (p.249)

Most of the RTL cells closely resemble the operators available in HDLs such as Verilog or VHDL. Therefore
Verilog operators are used in the following sections to define the behaviour of the RTL cells.
Note that all RTL cells have parameters indicating the size of inputs and outputs. When passes modify RTL
cells they must always keep the values of these parameters in sync with the size of the signals connected to
the inputs and outputs.
Simulation models for the RTL cells can be found in the file `techlibs/common/simlib.v` in the Yosys source
tree.

### 9.1.1 Unary operators (p.249)

All unary RTL cells have one input port `A` and one output port `Y`. They also have the following parameters:
```
A_SIGNED
```

Set to a non-zero value if the input `A` is signed and therefore should be sign-extended when needed.
```
A_WIDTH
```

The width of the input port `A`.
```
Y_WIDTH
```

The width of the output port `Y`.
Table 9.1: Cell types for unary operators with their corresponding
Verilog expressions.
Verilog Cell Type
```
Y = ~ A $not
Y = + A $pos
Y = -A $neg
Y = & A $reduce_and
Y = | A $reduce_or
Y = ^ A $reduce_xor
Y = ~^ A $reduce_xnor
Y = | A $reduce_bool
Y = ! A $logic_not
```

For the unary cells that output a logical value (`$reduce_and`, `$reduce_or`, `$reduce_xor`, `$reduce_xnor`,
`$reduce_bool`, `$logic_not`), when the `Y_WIDTH` parameter is greater than 1, the output is zero-extended,
and only the least significant bit varies.
Note that `$reduce_or` and `$reduce_bool` generally represent the same logic function. But the
`read_verilog` frontend will generate them in different situations. A `$reduce_or` cell is generated when the
prefix `|` operator is being used. A `$reduce_bool` cell is generated when a bit vector is used as a condition
in an `if` -statement or `?:` -expression.

#### `$barrier` (p.250)

`yosys> help $barrier`

A coarse-grain buffer cell type that acts as a barrier for optimizations. Optimization passes are for-
bidden from rewriting patterns that include this cell (by merging, constant propagation etc) with the
exception of opt_clean that can remove it if the output is unused.
```
Simulation model (verilog)
```

Listing 9.1: simlib.v
```verilog
module \$barrier (A, Y);
    parameter WIDTH= 0;
    input [WIDTH -1: 0 ] A;
    output [WIDTH -1: 0 ] Y;
    assign Y= A;
endmodule
```


#### `$buf` (p.250)

`yosys> help $buf`

A simple coarse-grain buffer cell type for the experimental buffered-normalized mode. Note this cell
does’t get removed by ‘opt_clean’ and is not recommended for general use.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.2: simlib.v
```verilog
module \$buf (A, Y);
    parameter WIDTH= 0;
    input [WIDTH -1: 0 ] A;
    output [WIDTH -1: 0 ] Y;
    assign Y= A;
endmodule
```


#### `$logic_not` (p.250)

`yosys> help $logic_not`

A logical inverter. This corresponds to the Verilog unary prefix ‘!’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.3: simlib.v
```verilog
module \$logic_not (A, Y);
    parameter A_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y = ! $signed(A);
       end else begin: BLOCK2
           assign Y = ! A;
       end
    endgenerate
endmodule
```


#### `$neg` (p.251)

`yosys> help $neg`

An arithmetic inverter. This corresponds to the Verilog unary prefix ‘-’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.4: simlib.v
```verilog
module \$neg (A, Y);
    parameter A_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y = -$signed(A);
       end else begin: BLOCK2
           assign Y = -A;
       end
    endgenerate
endmodule
```


#### `$not` (p.252)

`yosys> help $not`

Bit-wise inverter
This corresponds to the Verilog unary prefix ‘~’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.5: simlib.v
```verilog
module \$not (A, Y);
    parameter A_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y = ~ $signed(A);
       end else begin: BLOCK2
           assign Y = ~ A;
       end
    endgenerate
endmodule
```


#### `$pos` (p.252)

`yosys> help $pos`

A buffer. This corresponds to the Verilog unary prefix ‘+’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.6: simlib.v
```verilog
module \$pos (A, Y);
    parameter A_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y= $signed(A);
       end else begin: BLOCK2
           assign Y= A;
       end
```

```
    endgenerate
endmodule
```


#### `$reduce_and` (p.253)

`yosys> help $reduce_and`

An AND reduction. This corresponds to the Verilog unary prefix ‘&’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.7: simlib.v
```verilog
module \$reduce_and (A, Y);
    parameter A_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y = & $signed(A);
       end else begin: BLOCK2
           assign Y = & A;
       end
    endgenerate
endmodule
```


#### `$reduce_bool` (p.253)

`yosys> help $reduce_bool`

An OR reduction. This cell type is used instead of $reduce_or when a signal is implicitly converted
to a boolean signal, e.g. for operands of ‘&&’ and ‘||’.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.8: simlib.v
```verilog
module \$reduce_bool (A, Y);
    parameter A_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    output [Y_WIDTH -1: 0 ] Y;
    generate
```

```
       if (A_SIGNED) begin: BLOCK1
           assign Y = ! (! $signed(A));
       end else begin: BLOCK2
           assign Y = ! (! A);
       end
    endgenerate
endmodule
```


#### `$reduce_or` (p.254)

`yosys> help $reduce_or`

An OR reduction. This corresponds to the Verilog unary prefix ‘|’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.9: simlib.v
```verilog
module \$reduce_or (A, Y);
    parameter A_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y = | $signed(A);
       end else begin: BLOCK2
           assign Y = | A;
       end
    endgenerate
endmodule
```


#### `$reduce_xnor` (p.254)

`yosys> help $reduce_xnor`

A XNOR reduction. This corresponds to the Verilog unary prefix ‘~^’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.10: simlib.v
```verilog
module \$reduce_xnor (A, Y);
    parameter A_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter Y_WIDTH= 0;
```

```
    input [A_WIDTH -1: 0 ] A;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y = ~^ $signed(A);
       end else begin: BLOCK2
           assign Y = ~^ A;
       end
    endgenerate
endmodule
```


#### `$reduce_xor` (p.255)

`yosys> help $reduce_xor`

A XOR reduction. This corresponds to the Verilog unary prefix ‘^’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.11: simlib.v
```verilog
module \$reduce_xor (A, Y);
    parameter A_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y = ^ $signed(A);
       end else begin: BLOCK2
           assign Y = ^ A;
       end
    endgenerate
endmodule
```


### 9.1.2 Binary operators (p.255)

All binary RTL cells have two input ports `A` and `B` and one output port `Y`. They also have the following
parameters:
```
A_SIGNED
```

Set to a non-zero value if the input `A` is signed and therefore should be sign-extended when needed.
```
A_WIDTH
```

The width of the input port `A`.
```
B_SIGNED
```

Set to a non-zero value if the input `B` is signed and therefore should be sign-extended when needed.
```
B_WIDTH
```

The width of the input port `B`.
```
Y_WIDTH
```

The width of the output port `Y`.
Table 9.2: Cell types for binary operators with their corresponding
Verilog expressions.
Verilog Cell Type Verilog Cell Type
```
Y= A & B $and Y= A ** B $pow
Y= A | B $or Y= A < B $lt
Y= A ^ B $xor Y= A <= B $le
Y= A ~^ B $xnor Y= A == B $eq
Y= A << B $shl Y= A != B $ne
Y= A >> B $shr Y= A >= B $ge
Y= A <<< B $sshl Y= A > B $gt
Y= A >>> B $sshr Y= A + B $add
Y= A && B $logic_and Y= A -B $sub
Y= A || B $logic_or Y= A * B $mul
Y= A === B $eqx Y= A / B $div
Y= A !== B $nex Y= A % B $mod
N/A $shift N/A $divfloor
N/A $shiftx N/A $modfloor
```

The `$shl` and `$shr` cells implement logical shifts, whereas the `$sshl` and `$sshr` cells implement arithmetic
shifts. The `$shl` and `$sshl` cells implement the same operation. All four of these cells interpret the second
operand as unsigned, and require `B_SIGNED` to be zero.
Two additional shift operator cells are available that do not directly correspond to any operator in Verilog,
`$shift` and `$shiftx`. The `$shift` cell performs a right logical shift if the second operand is positive (or
unsigned), and a left logical shift if it is negative. The `$shiftx` cell performs the same operation as the
`$shift` cell, but the vacated bit positions are filled with undef (x) bits, and corresponds to the Verilog
indexed part-select expression.
For the binary cells that output a logical value (`$logic_and`, `$logic_or`, `$eqx`, `$nex`, `$lt`, `$le`, `$eq`, `$ne`,
`$ge`, `$gt`), when the `Y_WIDTH` parameter is greater than 1, the output is zero-extended, and only the least
significant bit varies.
Division and modulo cells are available in two rounding modes. The original `$div` and `$mod` cells are based
on truncating division, and correspond to the semantics of the verilog `/`and `%` operators. The `$divfloor`
and `$modfloor` cells represent flooring division and flooring modulo, the latter of which corresponds to the
`%` operator in Python. See the following table for a side-by-side comparison between the different semantics.
Table 9.3: Comparison between different rounding modes for divi-
sion and modulo cells.
Division Result Truncating Flooring
$div $mod $divfloor $modfloor
-10 / 3 -3.3 -3 -1 -4 2
10 / -3 -3.3 -3 1 -4 -2
-10 / -3 3.3 3 -1 3 -1
10 / 3 3.3 3 1 3 1

#### `$add` (p.257)

`yosys> help $add`

Addition of inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘+’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.12: simlib.v
```verilog
module \$add (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) + $signed(B);
       end else begin: BLOCK2
           assign Y= A + B;
       end
    endgenerate
endmodule
```


#### `$and` (p.257)

`yosys> help $and`

A bit-wise AND. This corresponds to the Verilog ‘&’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.13: simlib.v
```verilog
module \$and (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
```

```
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) & $signed(B);
       end else begin: BLOCK2
           assign Y= A & B;
       end
    endgenerate
endmodule
```


#### `$bweqx` (p.258)

`yosys> help $bweqx`

Bit-wise case equality
A bit-wise version of `$eqx`.
**Properties:**
- `is_evaluable`
- `x-aware`
```
Simulation model (verilog)
```

Listing 9.14: simlib.v
```verilog
module \$bweqx (A, B, Y);
    parameter WIDTH= 0;
    input [WIDTH -1: 0 ] A, B;
    output [WIDTH -1: 0 ] Y;
    genvar i;
    generate
       for (i= 0 ; i < WIDTH; i= i + 1) begin: slices
           assign Y[i]= A[i] === B[i];
       end
    endgenerate
endmodule
```


#### `$div` (p.258)

`yosys> help $div`

Divider
This corresponds to the Verilog ‘/’ operator, performing division and truncating the result (rounding
towards 0).
**Properties:**
- `is_evaluable`
- `x-output`
```
Simulation model (verilog)
```

Listing 9.15: simlib.v
```verilog
module \$div (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) / $signed(B);
       end else begin: BLOCK2
           assign Y= A / B;
       end
    endgenerate
endmodule
```


#### `$divfloor` (p.259)

`yosys> help $divfloor`

Division with floored result (rounded towards negative infinity).
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.16: simlib.v
```verilog
module \$divfloor (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           localparam WIDTH=
                   A_WIDTH >= B_WIDTH && A_WIDTH >= Y_WIDTH ? A_WIDTH:
                   B_WIDTH >= A_WIDTH && B_WIDTH >= Y_WIDTH ? B_WIDTH: Y_WIDTH;
           wire [WIDTH: 0 ] A_buf, B_buf, N_buf;
           assign A_buf= $signed(A);
           assign B_buf= $signed(B);
```

```
           assign N_buf= (A[A_WIDTH -1] == B[B_WIDTH -1 ]) || A == 0 ? A_buf:
  $signed(A_buf -(B[B_WIDTH -1] ? B_buf + 1: B_buf -1 ));
           assign Y= $signed(N_buf) / $signed(B_buf);
       end else begin: BLOCK2
           assign Y= A / B;
       end
    endgenerate
endmodule
```


#### `$eq` (p.260)

`yosys> help $eq`

An equality comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘==’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.17: simlib.v
```verilog
module \$eq (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) == $signed(B);
       end else begin: BLOCK2
           assign Y= A == B;
       end
    endgenerate
endmodule
```


#### `$eqx` (p.260)

`yosys> help $eqx`

Case equality
An exact equality comparison between inputs ‘A’ and ‘B’. Also known as the case equality operator.
This corresponds to the Verilog ‘===’ operator. Unlike equality comparison that can give ‘x’ as
output, an exact equality comparison will strictly give ‘0’ or ‘1’ as output, even if input includes ‘x’ or
‘z’ values.
**Properties:**
- `is_evaluable`
- `x-aware`
```
Simulation model (verilog)
```

Listing 9.18: simlib.v
```verilog
module \$eqx (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) === $signed(B);
       end else begin: BLOCK2
           assign Y= A === B;
       end
    endgenerate
endmodule
```


#### `$ge` (p.261)

`yosys> help $ge`

A greater-than-or-equal-to comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog
‘>=’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.19: simlib.v
```verilog
module \$ge (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) >= $signed(B);
       end else begin: BLOCK2
           assign Y= A >= B;
```

```
       end
    endgenerate
endmodule
```


#### `$gt` (p.262)

`yosys> help $gt`

A greater-than comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘>’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.20: simlib.v
```verilog
module \$gt (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) > $signed(B);
       end else begin: BLOCK2
           assign Y= A > B;
       end
    endgenerate
endmodule
```


#### `$le` (p.262)

`yosys> help $le`

A less-than-or-equal-to comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘<=’
operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.21: simlib.v
```verilog
module \$le (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
```

```
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) <= $signed(B);
       end else begin: BLOCK2
           assign Y= A <= B;
       end
    endgenerate
endmodule
```


#### `$logic_and` (p.263)

`yosys> help $logic_and`

A logical AND. This corresponds to the Verilog ‘&&’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.22: simlib.v
```verilog
module \$logic_and (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) && $signed(B);
       end else begin: BLOCK2
           assign Y= A && B;
       end
    endgenerate
endmodule
```


#### `$logic_or` (p.263)

`yosys> help $logic_or`

A logical OR. This corresponds to the Verilog ‘||’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.23: simlib.v
```verilog
module \$logic_or (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) || $signed(B);
       end else begin: BLOCK2
           assign Y= A || B;
       end
    endgenerate
endmodule
```


#### `$lt` (p.264)

`yosys> help $lt`

A less-than comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘<’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.24: simlib.v
```verilog
module \$lt (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) < $signed(B);
       end else begin: BLOCK2
           assign Y= A < B;
       end
```

```
    endgenerate
endmodule
```


#### `$mod` (p.265)

`yosys> help $mod`

Modulo
This corresponds to the Verilog ‘%’ operator, giving the module (or remainder) of division and trun-
cating the result (rounding towards 0).
Invariant: $div(A, B) * B + $mod(A, B) == A
**Properties:**
- `is_evaluable`
- `x-output`
```
Simulation model (verilog)
```

Listing 9.25: simlib.v
```verilog
module \$mod (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) % $signed(B);
       end else begin: BLOCK2
           assign Y= A % B;
       end
    endgenerate
endmodule
```


#### `$modfloor` (p.265)

`yosys> help $modfloor`

Modulo/remainder of division with floored result (rounded towards negative infinity).
Invariant: $divfloor(A, B) * B + $modfloor(A, B) == A
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.26: simlib.v
```verilog
module \$modfloor (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           localparam WIDTH= B_WIDTH >= Y_WIDTH ? B_WIDTH: Y_WIDTH;
           wire [WIDTH -1: 0 ] B_buf, Y_trunc;
           assign B_buf= $signed(B);
           assign Y_trunc= $signed(A) % $signed(B);
           // flooring mod is the same as truncating mod for positive division
  results (A and B have
           // the same sign), as well as when there's no remainder.
           // For all other cases, they behave as `floor - trunc = B`
           assign Y= (A[A_WIDTH -1] == B[B_WIDTH -1 ]) || Y_trunc == 0 ? Y_trunc:
  $signed(B_buf) + $signed(Y_trunc);
       end else begin: BLOCK2
           // no difference between truncating and flooring for unsigned
           assign Y= A % B;
       end
    endgenerate
endmodule
```


#### `$mul` (p.266)

`yosys> help $mul`

Multiplication of inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘*’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.27: simlib.v
```verilog
module \$mul (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
```

```
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) * $signed(B);
       end else begin: BLOCK2
           assign Y= A * B;
       end
    endgenerate
endmodule
```


#### `$ne` (p.267)

`yosys> help $ne`

An inequality comparison between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘!=’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.28: simlib.v
```verilog
module \$ne (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) != $signed(B);
       end else begin: BLOCK2
           assign Y= A != B;
       end
    endgenerate
endmodule
```


#### `$nex` (p.267)

`yosys> help $nex`

Case inequality
This corresponds to the Verilog ‘!==’ operator.
Refer to `$eqx` for more details.
**Properties:**
- `is_evaluable`
- `x-aware`
```
Simulation model (verilog)
```

Listing 9.29: simlib.v
```verilog
module \$nex (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) !== $signed(B);
       end else begin: BLOCK2
           assign Y= A !== B;
       end
    endgenerate
endmodule
```


#### `$or` (p.268)

`yosys> help $or`

A bit-wise OR. This corresponds to the Verilog ‘|’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.30: simlib.v
```verilog
module \$or (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) | $signed(B);
       end else begin: BLOCK2
           assign Y= A | B;
       end
```

```
    endgenerate
endmodule
```


#### `$pow` (p.269)

`yosys> help $pow`

Exponentiation of an input (Y = A ** B). This corresponds to the Verilog ‘**’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.31: simlib.v
```verilog
module \$pow (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) ** $signed(B);
       end else if (A_SIGNED) begin: BLOCK2
           assign Y= $signed(A) ** B;
       end else if (B_SIGNED) begin: BLOCK3
           assign Y= A ** $signed(B);
       end else begin: BLOCK4
           assign Y= A ** B;
       end
    endgenerate
endmodule
```


#### `$shift` (p.269)

`yosys> help $shift`

Variable shifter
Performs a right logical shift if the second operand is positive (or unsigned), and a left logical shift if
it is negative.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.32: simlib.v
```verilog
module \$shift (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           if (B_SIGNED) begin: BLOCK2
               assign Y= $signed(B) < 0 ? $signed(A) << -B: $signed(A) >> B;
           end else begin: BLOCK3
               assign Y= $signed(A) >> B;
           end
       end else begin: BLOCK4
           if (B_SIGNED) begin: BLOCK5
               assign Y= $signed(B) < 0 ? A << -B: A >> B;
           end else begin: BLOCK6
               assign Y= A >> B;
           end
       end
    endgenerate
endmodule
```


#### `$shiftx` (p.270)

`yosys> help $shiftx`

Indexed part-select
Same as the `$shift` cell, but fills with ‘x’.
**Properties:**
- `is_evaluable`
- `x-output`
```
Simulation model (verilog)
```

Listing 9.33: simlib.v
```verilog
module \$shiftx (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
```

```
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (Y_WIDTH > 0)
           if (B_SIGNED) begin: BLOCK1
               assign Y= A[$signed(B) +: Y_WIDTH];
           end else begin: BLOCK2
               assign Y= A[B +: Y_WIDTH];
           end
    endgenerate
endmodule
```


#### `$shl` (p.271)

`yosys> help $shl`

A logical shift-left operation. This corresponds to the Verilog ‘<<’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.34: simlib.v
```verilog
module \$shl (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y= $signed(A) << B;
       end else begin: BLOCK2
           assign Y= A << B;
       end
    endgenerate
endmodule
```


#### `$shr` (p.271)

`yosys> help $shr`

A logical shift-right operation. This corresponds to the Verilog ‘>>’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.35: simlib.v
```verilog
module \$shr (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y= $signed(A) >> B;
       end else begin: BLOCK2
           assign Y= A >> B;
       end
    endgenerate
endmodule
```


#### `$sshl` (p.272)

`yosys> help $sshl`

An arithmatic shift-left operation. This corresponds to the Verilog ‘<<<’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.36: simlib.v
```verilog
module \$sshl (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y= $signed(A) <<< B;
       end else begin: BLOCK2
           assign Y= A <<< B;
       end
    endgenerate
```

```
endmodule
```


#### `$sshr` (p.273)

`yosys> help $sshr`

An arithmatic shift-right operation. This corresponds to the Verilog ‘>>>’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.37: simlib.v
```verilog
module \$sshr (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED) begin: BLOCK1
           assign Y= $signed(A) >>> B;
       end else begin: BLOCK2
           assign Y= A >>> B;
       end
    endgenerate
endmodule
```


#### `$sub` (p.273)

`yosys> help $sub`

Subtraction between inputs ‘A’ and ‘B’. This corresponds to the Verilog ‘-’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.38: simlib.v
```verilog
module \$sub (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
```

```
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) -$signed(B);
       end else begin: BLOCK2
           assign Y= A -B;
       end
    endgenerate
endmodule
```


#### `$xnor` (p.274)

`yosys> help $xnor`

A bit-wise XNOR. This corresponds to the Verilog ‘~^’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.39: simlib.v
```verilog
module \$xnor (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) ~^ $signed(B);
       end else begin: BLOCK2
           assign Y= A ~^ B;
       end
    endgenerate
endmodule
```


#### `$xor` (p.274)

`yosys> help $xor`

A bit-wise XOR. This corresponds to the Verilog ‘^’ operator.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.40: simlib.v
```verilog
module \$xor (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    parameter Y_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    generate
       if (A_SIGNED && B_SIGNED) begin: BLOCK1
           assign Y= $signed(A) ^ $signed(B);
       end else begin: BLOCK2
           assign Y= A ^ B;
       end
    endgenerate
endmodule
```


### 9.1.3 Multiplexers (p.275)

Multiplexers are generated by the Verilog HDL frontend for `?:` -expressions. Multiplexers are also generated
by the proc pass to map the decision trees from RTLIL::Process objects to logic.
The simplest multiplexer cell type is `$mux`. Cells of this type have a `WITDH` parameter and data inputs `A` and
`B` and a data output `Y`, all of the specified width. This cell also has a single bit control input `S`. If `S` is 0 the
value from the input `A` is sent to the output, if it is 1 the value from the `B` input is sent to the output. So
the `$mux` cell implements the function `Y = S ? B``: A`.
The `$pmux` cell is used to multiplex between many inputs using a one-hot select signal. Cells of this type
have a `WIDTH` and a `S_WIDTH` parameter and inputs `A`, `B`, and `S` and an output `Y`. The `S` input is `S_WIDTH`
bits wide. The `A` input and the output are both `WIDTH` bits wide and the `B` input is `WIDTH*S_WIDTH` bits
wide. When all bits of `S` are zero, the value from `A` input is sent to the output. If the 𝑛 ‘th bit from `S` is
set, the value 𝑛 ‘th `WIDTH` bits wide slice of the `B` input is sent to the output. When more than one bit from
`S` is set the output is undefined. Cells of this type are used to model “parallel cases” (defined by using the
`parallel_case` attribute, the `unique` or `unique0` SystemVerilog keywords, or detected by an optimization).
The `$tribuf` cell is used to implement tristate logic. Cells of this type have a `WIDTH` parameter and inputs
`A` and `EN` and an output `Y`. The `A` input and `Y` output are `WIDTH` bits wide, and the `EN` input is one bit wide.
When `EN` is 0, the output is not driven. When `EN` is 1, the value from `A` input is sent to the `Y` output.
Therefore, the `$tribuf` cell implements the function `Y = EN ? A``:``'bz`.
Behavioural code with cascaded if-then-else- and case-statements usually results in trees of multiplexer cells.
Many passes (from various optimizations to FSM extraction) heavily depend on these multiplexer trees to
understand dependencies between signals. Therefore optimizations should not break these multiplexer trees
(e.g. by replacing a multiplexer between a calculated signal and a constant zero with an `$and` gate).

#### `$bmux` (p.275)

`yosys> help $bmux`

Binary-encoded multiplexer
Selects between ‘slices’ of A where each value of S corresponds to a unique slice.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.41: simlib.v
```verilog
module \$bmux (A, S, Y);
    parameter WIDTH= 0;
    parameter S_WIDTH= 0;
    input [(WIDTH << S_WIDTH) -1: 0 ] A;
    input [S_WIDTH -1: 0 ] S;
    output [WIDTH -1: 0 ] Y;
    wire [WIDTH -1: 0 ] bm0_out, bm1_out;
    generate
       if (S_WIDTH > 1) begin: muxlogic
           \$bmux #(.WIDTH(WIDTH), .S_WIDTH(S_WIDTH -1 )) bm0 (.A(A[(WIDTH << (S_
  WIDTH -1 )) -1: 0 ]), .S(S[S_WIDTH -2: 0 ]), .Y(bm0_out));
           \$bmux #(.WIDTH(WIDTH), .S_WIDTH(S_WIDTH -1 )) bm1 (.A(A[(WIDTH << S_
  WIDTH) -1: WIDTH << (S_WIDTH -1 )]), .S(S[S_WIDTH -2: 0 ]), .Y(bm1_out));
           assign Y= S[S_WIDTH -1] ? bm1_out: bm0_out;
       end else if (S_WIDTH == 1) begin: simple
           assign Y= S ? A[2 * WIDTH -1: WIDTH]: A[WIDTH -1: 0 ];
       end else begin: passthru
           assign Y= A;
       end
    endgenerate
endmodule
```


#### `$bwmux` (p.276)

`yosys> help $bwmux`

Bit-wise multiplexer
Equivalent to a series of 1-bit wide `$mux` cells.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.42: simlib.v
```verilog
module \$bwmux (A, B, S, Y);
    parameter WIDTH= 0;
    input [WIDTH -1: 0 ] A, B;
    input [WIDTH -1: 0 ] S;
    output [WIDTH -1: 0 ] Y;
```

```
    genvar i;
    generate
       for (i= 0 ; i < WIDTH; i= i + 1) begin: slices
           assign Y[i]= S[i] ? B[i]: A[i];
       end
    endgenerate
endmodule
```


#### `$demux` (p.277)

`yosys> help $demux`

Demultiplexer i.e routing single input to several outputs based on select signal. Unselected outputs
are driven to zero.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.43: simlib.v
```verilog
module \$demux (A, S, Y);
    parameter WIDTH= 1;
    parameter S_WIDTH= 1;
    input [WIDTH -1: 0 ] A;
    input [S_WIDTH -1: 0 ] S;
    output [(WIDTH << S_WIDTH) -1: 0 ] Y;
    genvar i;
    generate
       for (i= 0 ; i < (1 << S_WIDTH); i= i + 1) begin: slices
           assign Y[i * WIDTH +: WIDTH]= (S == i) ? A: 0;
       end
    endgenerate
endmodule
```


#### `$mux` (p.277)

`yosys> help $mux`

Multiplexer i.e selecting between two inputs based on select signal.
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.44: simlib.v
```verilog
module \$mux (A, B, S, Y);
    parameter WIDTH= 0;
    input [WIDTH -1: 0 ] A, B;
    input S;
```

```
    output [WIDTH -1: 0 ] Y;
    assign Y= S ? B: A;
endmodule
```


#### `$pmux` (p.278)

`yosys> help $pmux`

Priority-encoded multiplexer
Selects between ‘slices’ of B where each slice corresponds to a single bit of S. Outputs A when all bits
of S are low.
**Properties:**
- `is_evaluable`
- `x-output`
```
Simulation model (verilog)
```

Listing 9.45: simlib.v
```verilog
module \$pmux (A, B, S, Y);
    parameter WIDTH= 0;
    parameter S_WIDTH= 0;
    input [WIDTH -1: 0 ] A;
    input [WIDTH * S_WIDTH -1: 0 ] B;
    input [S_WIDTH -1: 0 ] S;
    output reg [WIDTH -1: 0 ] Y;
    integer i;
    reg found_active_sel_bit;
    always @ * begin
       Y= A;
       found_active_sel_bit= 0;
       for (i= 0 ; i < S_WIDTH; i= i + 1)
           case (S[i])
               1'b1: begin
                   Y= found_active_sel_bit ? 'bx: B >> (WIDTH * i);
                   found_active_sel_bit= 1;
               end
               1'b0:;
               1 ' bx: begin
                   Y= 'bx;
                   found_active_sel_bit= 'bx;
               end
           endcase
    end
endmodule
```


#### `$tribuf` (p.278)

`yosys> help $tribuf`

