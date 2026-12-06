# Chapter 9.1.9–9.1.12: Specify, Formal, Debug & Wire Cells

## Section Contents

  - [9.1.9 Specify rules (p.313)](#919-specify-rules-p313)
  - [9.1.10 Formal verification cells (p.317)](#9110-formal-verification-cells-p317)
    - [Formal support cells (p.322)](#formal-support-cells-p322)
  - [9.1.11 Debugging cells (p.324)](#9111-debugging-cells-p324)
    - [Format string syntax (p.326)](#format-string-syntax-p326)
  - [9.1.12 Wire cells (p.327)](#9112-wire-cells-p327)

---


### 9.1.9 Specify rules (p.313)


#### `$specify2` (p.313)

`yosys> help $specify2`

```
Simulation model (verilog)
```

Listing 9.78: simlib.v
```verilog
module \$specify2 (EN, SRC, DST);
    parameter FULL= 0;
    parameter SRC_WIDTH= 1;
    parameter DST_WIDTH= 1;
    parameter SRC_DST_PEN= 0;
    parameter SRC_DST_POL= 0;
    parameter T_RISE_MIN= 0;
    parameter T_RISE_TYP= 0;
    parameter T_RISE_MAX= 0;
    parameter T_FALL_MIN= 0;
    parameter T_FALL_TYP= 0;
    parameter T_FALL_MAX= 0;
    input EN;
    input [SRC_WIDTH -1: 0 ] SRC;
    input [DST_WIDTH -1: 0 ] DST;
    localparam SD= SRC_DST_PEN ? (SRC_DST_POL ? 1: 2): 0;
    `ifdef SIMLIB_SPECIFY
    `define TIMING
    `endif // SIMLIB_SPECIFY
    `ifdef TIMING
    specify
       if (EN && SD == 0 && ! FULL) (SRC => DST)= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX,
   T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
       if (EN && SD == 0 && FULL) (SRC *> DST)= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX,
   T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
       if (EN && SD == 1 && ! FULL) (SRC +=> DST)= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX,
   T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
       if (EN && SD == 1 && FULL) (SRC +*> DST)= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX,
   T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
       if (EN && SD == 2 && ! FULL) (SRC -=> DST)= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX,
   T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
       if (EN && SD == 2 && FULL) (SRC -*> DST)= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX,
   T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
    endspecify
    `endif // TIMING
endmodule
```


#### `$specify3` (p.314)

`yosys> help $specify3`

```
Simulation model (verilog)
```

Listing 9.79: simlib.v
```verilog
module \$specify3 (EN, SRC, DST, DAT);
    parameter FULL= 0;
    parameter SRC_WIDTH= 1;
    parameter DST_WIDTH= 1;
    parameter EDGE_EN= 0;
    parameter EDGE_POL= 0;
    parameter SRC_DST_PEN= 0;
    parameter SRC_DST_POL= 0;
    parameter DAT_DST_PEN= 0;
    parameter DAT_DST_POL= 0;
    parameter T_RISE_MIN= 0;
    parameter T_RISE_TYP= 0;
    parameter T_RISE_MAX= 0;
    parameter T_FALL_MIN= 0;
    parameter T_FALL_TYP= 0;
    parameter T_FALL_MAX= 0;
    input EN;
    input [SRC_WIDTH -1: 0 ] SRC;
    input [DST_WIDTH -1: 0 ] DST, DAT;
    localparam ED= EDGE_EN ? (EDGE_POL ? 1: 2): 0;
    localparam SD= SRC_DST_PEN ? (SRC_DST_POL ? 1: 2): 0;
    localparam DD= DAT_DST_PEN ? (DAT_DST_POL ? 1: 2): 0;
    `ifdef TIMING
    specify
       // DD=0
       if (EN && DD == 0 && SD == 0 && ED == 0 && ! FULL) (SRC => (DST: DAT))
  = (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
       if (EN && DD == 0 && SD == 0 && ED == 0 && FULL) (SRC *> (DST: DAT))
  = (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
       if (EN && DD == 0 && SD == 0 && ED == 1 && ! FULL) (posedge SRC => (DST: DAT))
  = (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
       if (EN && DD == 0 && SD == 0 && ED == 1 && FULL) (posedge SRC *> (DST: DAT))
  = (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
       if (EN && DD == 0 && SD == 0 && ED == 2 && ! FULL) (negedge SRC => (DST: DAT))
  = (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
       if (EN && DD == 0 && SD == 0 && ED == 2 && FULL) (negedge SRC *> (DST: DAT))
  = (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
```

```
     if (EN && DD == 0 && SD == 1 && ED == 0 && ! FULL) (SRC +=> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 0 && SD == 1 && ED == 0 && FULL) (SRC +*> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 0 && SD == 1 && ED == 1 && ! FULL) (posedge SRC +=> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 0 && SD == 1 && ED == 1 && FULL) (posedge SRC +*> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 0 && SD == 1 && ED == 2 && ! FULL) (negedge SRC +=> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 0 && SD == 1 && ED == 2 && FULL) (negedge SRC +*> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 0 && SD == 2 && ED == 0 && ! FULL) (SRC -=> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 0 && SD == 2 && ED == 0 && FULL) (SRC -*> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 0 && SD == 2 && ED == 1 && ! FULL) (posedge SRC -=> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 0 && SD == 2 && ED == 1 && FULL) (posedge SRC -*> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 0 && SD == 2 && ED == 2 && ! FULL) (negedge SRC -=> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 0 && SD == 2 && ED == 2 && FULL) (negedge SRC -*> (DST: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     // DD=1
     if (EN && DD == 1 && SD == 0 && ED == 0 && ! FULL) (SRC => (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 0 && ED == 0 && FULL) (SRC *> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 0 && ED == 1 && ! FULL) (posedge SRC => (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 0 && ED == 1 && FULL) (posedge SRC *> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 0 && ED == 2 && ! FULL) (negedge SRC => (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 0 && ED == 2 && FULL) (negedge SRC *> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 1 && ED == 0 && ! FULL) (SRC +=> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 1 && ED == 0 && FULL) (SRC +*> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 1 && ED == 1 && ! FULL) (posedge SRC +=> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 1 && ED == 1 && FULL) (posedge SRC +*> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 1 && ED == 2 && ! FULL) (negedge SRC +=> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 1 && ED == 2 && FULL) (negedge SRC +*> (DST +: DAT))
```

```
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 2 && ED == 0 && ! FULL) (SRC -=> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 2 && ED == 0 && FULL) (SRC -*> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 2 && ED == 1 && ! FULL) (posedge SRC -=> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 2 && ED == 1 && FULL) (posedge SRC -*> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 2 && ED == 2 && ! FULL) (negedge SRC -=> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 1 && SD == 2 && ED == 2 && FULL) (negedge SRC -*> (DST +: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     // DD=2
     if (EN && DD == 2 && SD == 0 && ED == 0 && ! FULL) (SRC => (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 0 && ED == 0 && FULL) (SRC *> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 0 && ED == 1 && ! FULL) (posedge SRC => (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 0 && ED == 1 && FULL) (posedge SRC *> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 0 && ED == 2 && ! FULL) (negedge SRC => (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 0 && ED == 2 && FULL) (negedge SRC *> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 1 && ED == 0 && ! FULL) (SRC +=> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 1 && ED == 0 && FULL) (SRC +*> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 1 && ED == 1 && ! FULL) (posedge SRC +=> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 1 && ED == 1 && FULL) (posedge SRC +*> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 1 && ED == 2 && ! FULL) (negedge SRC +=> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 1 && ED == 2 && FULL) (negedge SRC +*> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 2 && ED == 0 && ! FULL) (SRC -=> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 2 && ED == 0 && FULL) (SRC -*> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 2 && ED == 1 && ! FULL) (posedge SRC -=> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 2 && ED == 1 && FULL) (posedge SRC -*> (DST -: DAT))
= (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
     if (EN && DD == 2 && SD == 2 && ED == 2 && ! FULL) (negedge SRC -=> (DST -: DAT))
```

```
  = (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
       if (EN && DD == 2 && SD == 2 && ED == 2 && FULL) (negedge SRC -*> (DST -: DAT))
  = (T_RISE_MIN:T_RISE_TYP: T_RISE_MAX, T_FALL_MIN:T_FALL_TYP: T_FALL_MAX);
    endspecify
    `endif // TIMING
endmodule
```


#### `$specrule` (p.317)

`yosys> help $specrule`

```
Simulation model (verilog)
```

Listing 9.80: simlib.v
```verilog
module \$specrule (SRC_EN, DST_EN, SRC, DST);
    parameter TYPE= "";
    parameter T_LIMIT= 0;
    parameter T_LIMIT2= 0;
    parameter SRC_WIDTH= 1;
    parameter DST_WIDTH= 1;
    parameter SRC_PEN= 0;
    parameter SRC_POL= 0;
    parameter DST_PEN= 0;
    parameter DST_POL= 0;
    input SRC_EN, DST_EN;
    input [SRC_WIDTH -1: 0 ] SRC;
    input [DST_WIDTH -1: 0 ] DST;
    `ifdef TIMING
    specify
       // TBD
    endspecify
    `endif // TIMING
endmodule
```


### 9.1.10 Formal verification cells (p.317)

**Note:**
Some front-ends may not support the generic `$check` cell, in such cases calling `chformal -lower` will
convert each `$check` cell into it’s equivalent. See `chformal` for more.

#### `$allconst` (p.317)

`yosys> help $allconst`

```
Simulation model (verilog)
```

Listing 9.81: simlib.v
```verilog
module \$allconst (Y);
    parameter WIDTH= 0;
    output [WIDTH -1: 0 ] Y;
    assign Y= 'bx;
endmodule
```


#### `$allseq` (p.318)

`yosys> help $allseq`

```
Simulation model (verilog)
```

Listing 9.82: simlib.v
```verilog
module \$allseq (Y);
    parameter WIDTH= 0;
    output [WIDTH -1: 0 ] Y;
    assign Y= 'bx;
endmodule
```


#### `$anyconst` (p.318)

`yosys> help $anyconst`

```
Simulation model (verilog)
```

Listing 9.83: simlib.v
```verilog
module \$anyconst (Y);
    parameter WIDTH= 0;
    output [WIDTH -1: 0 ] Y;
    assign Y= 'bx;
endmodule
```


#### `$anyinit` (p.318)

`yosys> help $anyinit`

```
Simulation model (verilog)
```

Listing 9.84: simlib.v
```verilog
module \$anyinit (D, Q);
    parameter WIDTH= 0;
```

```
    input [WIDTH -1: 0 ] D;
    output reg [WIDTH -1: 0 ] Q;
    initial Q= 'bx;
    always @(`SIMLIB_GLOBAL_CLOCK) begin
       Q <= D;
    end
endmodule
```


#### `$anyseq` (p.319)

`yosys> help $anyseq`

```
Simulation model (verilog)
```

Listing 9.85: simlib.v
```verilog
module \$anyseq (Y);
    parameter WIDTH= 0;
    output [WIDTH -1: 0 ] Y;
    assign Y= 'bx;
endmodule
```


#### `$assert` (p.319)

`yosys> help $assert`

```
Simulation model (verilog)
```

Listing 9.86: simlib.v
```verilog
module \$assert (A, EN);
    input A, EN;
    `ifndef SIMLIB_NOCHECKS
    always @ * begin
       if (A !== 1'b1 && EN === 1'b1) begin
           $display ("Assertion %m failed!" );
           $stop;
       end
    end
    `endif
endmodule
```


#### `$assume` (p.319)

`yosys> help $assume`

```
Simulation model (verilog)
```

Listing 9.87: simlib.v
```verilog
module \$assume (A, EN);
    input A, EN;
    `ifndef SIMLIB_NOCHECKS
    always @ * begin
       if (A !== 1'b1 && EN === 1'b1) begin
           $display ("Assumption %m failed!" );
           $stop;
       end
    end
    `endif
endmodule
```


#### `$cover` (p.320)

`yosys> help $cover`

```
Simulation model (verilog)
```

Listing 9.88: simlib.v
```verilog
module \$cover (A, EN);
    input A, EN;
endmodule
```


#### `$equiv` (p.320)

`yosys> help $equiv`

```
Simulation model (verilog)
```

Listing 9.89: simlib.v
```verilog
module \$equiv (A, B, Y);
    input A, B;
    output Y;
    assign Y= (A !== 1 'bx && A !== B) ? 1 'bx: A;
    `ifndef SIMLIB_NOCHECKS
    always @ * begin
       if (A !== 1 'bx && A !== B) begin
           $display ("Equivalence failed!" );
           $stop;
       end
    end
    `endif
endmodule
```


#### `$fair` (p.320)

`yosys> help $fair`

```
Simulation model (verilog)
```

Listing 9.90: simlib.v
```verilog
module \$fair (A, EN);
    input A, EN;
endmodule
```


#### `$ff` (p.321)

`yosys> help $ff`

```
Simulation model (verilog)
```

Listing 9.91: simlib.v
```verilog
module \$ff (D, Q);
    parameter WIDTH= 0;
    input [WIDTH -1: 0 ] D;
    output reg [WIDTH -1: 0 ] Q;
    always @(`SIMLIB_GLOBAL_CLOCK) begin
       Q <= D;
    end
endmodule
```


#### `$initstate` (p.321)

`yosys> help $initstate`

```
Simulation model (verilog)
```

Listing 9.92: simlib.v
```verilog
module \$initstate (Y);
    output reg Y= 1;
    reg [3: 0 ] cnt= 1;
    reg trig= 0;
    initial trig <= 1;
    always @(cnt, trig) begin
       Y <= | cnt;
       cnt <= cnt + | cnt;
    end
endmodule
```


#### `$live` (p.321)

`yosys> help $live`

```
Simulation model (verilog)
```

Listing 9.93: simlib.v
```verilog
module \$live (A, EN);
    input A, EN;
endmodule
```


#### Formal support cells (p.322)


#### `$future_ff` (p.322)

`yosys> help $future_ff`

```
Simulation model (verilog)
```

Listing 9.94: simlib.v
```verilog
module \$future_ff (A, Y);
    parameter WIDTH= 0;
    input [WIDTH -1: 0 ] A;
    output [WIDTH -1: 0 ] Y;
    assign Y= A;
endmodule
```


#### `$get_tag` (p.322)

`yosys> help $get_tag`

```
Simulation model (verilog)
```

Listing 9.95: simlib.v
```verilog
module \$get_tag (A, Y);
    parameter TAG= "";
    parameter WIDTH= 0;
    input [WIDTH -1: 0 ] A;
    output [WIDTH -1: 0 ] Y;
    assign Y= A;
endmodule
```


#### `$original_tag` (p.322)

`yosys> help $original_tag`

```
Simulation model (verilog)
```

Listing 9.96: simlib.v
```verilog
module \$original_tag (A, Y);
    parameter TAG= "";
    parameter WIDTH= 0;
    input [WIDTH -1: 0 ] A;
    output [WIDTH -1: 0 ] Y;
    assign Y= A;
endmodule
```


#### `$overwrite_tag` (p.323)

`yosys> help $overwrite_tag`

```
Simulation model (verilog)
```

Listing 9.97: simlib.v
```verilog
module \$overwrite_tag (A, SET, CLR);
    parameter TAG= "";
    parameter WIDTH= 0;
    input [WIDTH -1: 0 ] A;
    input [WIDTH -1: 0 ] SET;
    input [WIDTH -1: 0 ] CLR;
endmodule
```


#### `$set_tag` (p.323)

`yosys> help $set_tag`

```
Simulation model (verilog)
```

Listing 9.98: simlib.v
```verilog
module \$set_tag (A, SET, CLR, Y);
    parameter TAG= "";
    parameter WIDTH= 0;
    input [WIDTH -1: 0 ] A;
    input [WIDTH -1: 0 ] SET;
    input [WIDTH -1: 0 ] CLR;
    output [WIDTH -1: 0 ] Y;
    assign Y= A;
endmodule
```


### 9.1.11 Debugging cells (p.324)

The `$print` cell is used to log the values of signals, akin to (and translatable to) the `$display` and `$write`
family of tasks in Verilog. It has the following parameters:
```
FORMAT
```

The internal format string. The syntax is described below.
```
ARGS_WIDTH
```

The width (in bits) of the signal on the `ARGS` port.
```
TRG_ENABLE
```

True if triggered on specific signals defined in `TRG`; false if triggered whenever `ARGS` or `EN` change and
`EN` is 1.
If `TRG_ENABLE` is true, the following parameters also apply:
```
TRG_WIDTH
```

The number of bits in the `TRG` port.
```
TRG_POLARITY
```

For each bit in `TRG`, 1 if that signal is positive-edge triggered, 0 if negative-edge triggered.
```
PRIORITY
```

When multiple `$print` or `$check` cells fire on the same trigger, they execute in descending priority
order.
Ports:
```
TRG
```

The signals that control when this `$print` cell is triggered.
If the width of this port is zero and `TRG_ENABLE` is true, the cell is triggered during initial evaluation
(time zero) only.
```
EN
```

Enable signal for the whole cell.
```
ARGS
```

The values to be displayed, in format string order.

#### `$check` (p.325)

`yosys> help $check`

```
Simulation model (verilog)
```

Listing 9.99: simlib.v
```verilog
module \$check (A, EN, TRG, ARGS);
    parameter FLAVOR= "";
    parameter PRIORITY= 0;
    parameter FORMAT= "";
    parameter ARGS_WIDTH= 0;
    parameter TRG_ENABLE= 1;
    parameter TRG_WIDTH= 0;
    parameter TRG_POLARITY= 0;
    input A;
    input EN;
    input [TRG_WIDTH -1: 0 ] TRG;
    input [ARGS_WIDTH -1: 0 ] ARGS;
endmodule
```


#### `$print` (p.325)

`yosys> help $print`

```
Simulation model (verilog)
```

Listing 9.100: simlib.v
```verilog
module \$print (EN, TRG, ARGS);
    parameter PRIORITY= 0;
    parameter FORMAT= "";
    parameter signed ARGS_WIDTH= 0;
    parameter TRG_ENABLE= 1;
    parameter signed TRG_WIDTH= 0;
    parameter TRG_POLARITY= 0;
    input EN;
    input [TRG_WIDTH -1: 0 ] TRG;
    input [ARGS_WIDTH -1: 0 ] ARGS;
endmodule
```


#### `$scopeinfo` (p.325)

`yosys> help $scopeinfo`

```
Simulation model (verilog)
```

Listing 9.101: simlib.v
```verilog
module \$scopeinfo ();
    parameter TYPE= "";
endmodule
```


#### Format string syntax (p.326)

The format string syntax resembles Python f-strings. Regular text is passed through unchanged until a
format specifier is reached, starting with a `{`.
Format specifiers have the following syntax. Unless noted, all items are required:
```
{
```

Denotes the start of the format specifier.
size
Signal size in bits; this many bits are consumed from the `ARGS` port by this specifier.
```
:
```

Separates the size from the remaining items.
justify
`>` for right-justified, `<` for left-justified.
padding
`0` for zero-padding, or a space for space-padding.
width ?
(optional) The number of characters wide to pad to.
base
- `b` for base-2 integers (binary)
- `o` for base-8 integers (octal)
- `d` for base-10 integers (decimal)
- `h` for base-16 integers (hexadecimal)
- `c` for ASCII characters/strings
- `t` and `r` for simulation time (corresponding to `$time` and `$realtime`)
For integers, this item may follow:
`+` ?
(optional, decimals only) Include a leading plus for non-negative numbers. This can assist with sym-
metry with negatives in tabulated output.
signedness
`u` for unsigned, `s` for signed. This distinction is only respected when rendering decimals.
ASCII characters/strings have no special options, but the signal size must be divisible by 8.
For simulation time, the signal size must be zero.
Finally:
```
}
```

Denotes the end of the format specifier.
Some example format specifiers:
- `{8:>02hu}` - 8-bit unsigned integer rendered as hexadecimal, right-justified, zero-padded to 2 characters
wide.
- `{32:< 15d+s}` - 32-bit signed integer rendered as decimal, left-justified, space-padded to 15 characters
wide, positive values prefixed with `+`.
- `{16:< 10hu}` - 16-bit unsigned integer rendered as hexadecimal, left-justified, space-padded to 10
characters wide.
- `{0:>010t}` - simulation time, right-justified, zero-padded to 10 characters wide.
To include literal `{` and `}` characters in your format string, use `{{` and `}}` respectively.
It is an error for a format string to consume more or less bits from `ARGS` than the port width.
Values are never truncated, regardless of the specified width.
Note that further restrictions on allowable combinations of options may apply depending on the backend
used.
For example, Verilog does not have a format specifier that allows zero-padding a string (i.e. more than 1
ASCII character), though zero-padding a single character is permitted.
Thus, while the RTLIL format specifier `{8:>02c}` translates to `%02c`, `{16:>02c}` cannot be represented in
Verilog and will fail to emit. In this case, `{16:> 02c}` must be used, which translates to `%2s`.

### 9.1.12 Wire cells (p.327)


#### `$concat` (p.327)

`yosys> help $concat`

Concatenation of inputs into a single output ( Y = {B, A} ).
**Properties:**
```
       is_evaluable
Simulation model (verilog)
```

Listing 9.102: simlib.v
```verilog
module \$concat (A, B, Y);
    parameter A_WIDTH= 0;
    parameter B_WIDTH= 0;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [A_WIDTH + B_WIDTH -1: 0 ] Y;
    assign Y= {B, A};
endmodule
```


#### `$connect` (p.327)

`yosys> help $connect`

```
Simulation model (verilog)
```

