# Chapters 3.2–3.5: Scripting, Debugging, Verilog Support & Pyosys

## Section Contents

- [3.2 More scripting (p.100)](#32-more-scripting-p100)
  - [3.2.1 Loading a design (p.100)](#321-loading-a-design-p100)
    - [Input files on the command line (p.100)](#input-files-on-the-command-line-p100)
    - [The read command (p.100)](#the-read-command-p100)
    - [Yosys frontends (p.101)](#yosys-frontends-p101)
    - [Externally maintained plugins (p.102)](#externally-maintained-plugins-p102)
  - [3.2.2 Selections (p.102)](#322-selections-p102)
    - [The selection framework (p.102)](#the-selection-framework-p102)
    - [How to make a selection (p.103)](#how-to-make-a-selection-p103)
    - [Operations on selections (p.104)](#operations-on-selections-p104)
    - [Storing and recalling selections (p.113)](#storing-and-recalling-selections-p113)
  - [3.2.3 Interactive design investigation (p.114)](#323-interactive-design-investigation-p114)
    - [A look at the show command (p.114)](#a-look-at-the-show-command-p114)
    - [Navigating the design (p.121)](#navigating-the-design-p121)
    - [Design Investigation (p.123)](#design-investigation-p123)
    - [Advanced investigation techniques (p.125)](#advanced-investigation-techniques-p125)
  - [3.2.4 Symbolic model checking (p.132)](#324-symbolic-model-checking-p132)
    - [General Advice (p.132)](#general-advice-p132)
    - [Checking techmap (p.133)](#checking-techmap-p133)
    - [AXI4 Stream Master (p.134)](#axi4-stream-master-p134)
    - [Witness framework and per-property tracking (p.136)](#witness-framework-and-per-property-tracking-p136)
  - [3.2.5 Dataflow tracking (p.136)](#325-dataflow-tracking-p136)
    - [Example use cases (p.137)](#example-use-cases-p137)
    - [Semantics of dataflow tracking cells (p.137)](#semantics-of-dataflow-tracking-cells-p137)
    - [Tag groups (p.138)](#tag-groups-p138)
- [3.3 Minimizing failing (or bugged) designs (p.138)](#33-minimizing-failing-or-bugged-designs-p138)
  - [3.3.1 Before you start (p.138)](#331-before-you-start-p138)
  - [3.3.2 Minimizing RTLIL designs with bugpoint (p.139)](#332-minimizing-rtlil-designs-with-bugpoint-p139)
    - [Can I use bugpoint? (p.139)](#can-i-use-bugpoint-p139)
    - [How do I use bugpoint? (p.140)](#how-do-i-use-bugpoint-p140)
    - [What do I do with the minimized design? (p.141)](#what-do-i-do-with-the-minimized-design-p141)
  - [3.3.3 Minimizing Verilog designs (p.141)](#333-minimizing-verilog-designs-p141)
    - [C-Reduce (p.142)](#c-reduce-p142)
    - [sv-bugpoint (p.142)](#sv-bugpoint-p142)
    - [Doing it manually (p.143)](#doing-it-manually-p143)
  - [3.3.4 Identifying issues (p.144)](#334-identifying-issues-p144)
- [3.4 Notes on Verilog support in Yosys (p.144)](#34-notes-on-verilog-support-in-yosys-p144)
  - [3.4.1 Unsupported Verilog-2005 Features (p.144)](#341-unsupported-verilog-2005-features-p144)
  - [3.4.2 Verilog Attributes and non-standard features (p.144)](#342-verilog-attributes-and-non-standard-features-p144)
  - [3.4.3 Non-standard or SystemVerilog features for formal verification (p.148)](#343-non-standard-or-systemverilog-features-for-formal-verification-p148)
  - [3.4.4 Supported features from SystemVerilog (p.149)](#344-supported-features-from-systemverilog-p149)
- [3.5 Scripting with Pyosys (p.150)](#35-scripting-with-pyosys-p150)
  - [3.5.1 Getting Pyosys (p.150)](#351-getting-pyosys-p150)
  - [3.5.2 Scripting and Database Inspection (p.150)](#352-scripting-and-database-inspection-p150)
  - [3.5.3 Modifying the Database (p.152)](#353-modifying-the-database-p152)
  - [3.5.4 Encapsulating as Passes (p.153)](#354-encapsulating-as-passes-p153)

---

clk
C $75 Q
D DFF
count[0] A $7 Y A $9 Y
B NOR B NOR
A $0 Y A $8 Y
NOT B NAND C $76
rst A $6 Y D DFF Q
en B NOR
A $1 Y
B NAND A $2 count[1]
B NAND Y
A $3 Y A $5 Y A
NOT B NOR $4 Y
B NOR
Fig. 3.10: `counter` after hardware cell mapping
Listing 3.37: `counter.ys` - write synthesized design
```
# write synthesized design
write_verilog synth.v
```


## 3.2 More scripting (p.100)


### 3.2.1 Loading a design (p.100)


#### Input files on the command line (p.100)

- guesses frontend based on file extension
–`.v` -> `read -vlog2k`
–`.sv` -> `read -sv`
–`.vhd` and`.vhdl` -> `read -vhdl`
–`.blif` and`.eblif` -> `read_blif`
–`.json` -> `read_json`
–`.il` -> `read_rtlil` (direct textual representation of Yosys internal state)
- command line also supports
–`.ys` -> `script`
–`.tcl` -> `tcl`
– `-` -> reads stdin and treats it as a script

#### The read command (p.100)

- standard method of loading designs
- also for defining macros and include directories
- uses `verific` command if available
– `-verific` and `-noverific` options to enforce with/without Verific
– check `help read` for more about the options available and the filetypes supported
– elaborate designs with `verific -import [options] <top>` (or use `hierarchy`)
- fallback to `read_verilog` with `-defer` option
– does not compile design until `hierarchy` command as discussed in Synthesis starter
– more similar to `verific` behaviour
- `read -define` et al mapped to `verific` or `verilog_defines`
- similarly, `read -incdir` et al mapped to `verific` or `verilog_defaults`
**Note:**
The Verific frontend for Yosys, which provides the `verific` command, requires Yosys to be built with
Verific. For full functionality, custom modifications to the Verific source code from YosysHQ are required,
but limited useability can be achieved with some stock Verific builds. Check Compiling with Verific library
for more.

#### Yosys frontends (p.101)

- Reading input files
- typically start with `read_`
- built-in support for heredocs
– in-line code with `<<EOT`
– can use any eot marker, but EOT (End-of-Transmission) and EOF (End-of-File) are most common
- built-in support for reading multiple files in the same command
– executed as multiple successive calls to the frontend
- compatible with `-f` command line option, e.g. `yosys -f verilog design.txt` will use the
`read_verilog` frontend with the input file `design.txt`
- `verific` and `read` commands are technically not ‘Frontends’, but their behaviour is kept in sync
**Note:**
‘Frontend’ here means that the command is implemented as a sub-class of `RTLIL::Frontend`, as opposed
to the usual `RTLIL::Pass`.

#### The read_verilog command (p.101)

- read_verilog - read modules from Verilog file; also
– verilog_defaults - set default options for read_verilog,
– verilog_defines - define and undefine verilog defines, and
– read_verilog_file_list - parse a Verilog file list
- supports most of Verilog-2005
- limited support for SystemVerilog
- some non-standard features/extensions for enabling formal verification
- please do not rely on `read_verilog` for syntax checking
– recommend using a simulator (for example Icarus Verilog) or linting with another tool (such as
verilator) first
```
read_verilog file1.v
read_verilog -I include_dir -D enable_foo -D WIDTH= 12 file2.v
read_verilog -lib cell_library.v
verilog_defaults -add -I include_dir
read_verilog file3.v
read_verilog file4.v
verilog_defaults -clear
verilog_defaults -push
verilog_defaults -add -I include_dir
read_verilog file5.v
read_verilog file6.v
verilog_defaults -pop
```


#### Other built-in read_* commands (p.102)

- read_rtlil - read modules from RTLIL file
- read_aiger - read AIGER file
- read_blif - read BLIF file
- read_json - read JSON file
- read_liberty - read cells from liberty file

#### Externally maintained plugins (p.102)

- GHDL plugin for VHDL (check `help ghdl`)
- yosys-slang plugin for more comprehensive SystemVerilog support (check `help read_slang`)
– yosys-slang is implemented as a ‘ Frontend,’ with all the built-in support that entails
- both plugins above are included in OSS CAD Suite
- Synlig, which uses Surelog to provide SystemVerilog support
– also implemented as a ‘ Frontend ’

### 3.2.2 Selections (p.102)


#### The selection framework (p.102)

The `select` command can be used to create a selection for subsequent commands. For example:
```
select foobar # select the module foobar
delete # delete selected objects
```

Normally the `select` command overwrites a previous selection. The commands `select -add` and `select`
`-del` can be used to add or remove objects from the current selection.
The command `select -clear` can be used to reset the selection to the default, which is a complete selection
of everything in the current module.
This selection framework can also be used directly in many other commands. Whenever a command has
`[selection]` as last argument in its usage help, this means that it will use the engine behind the `select`
command to evaluate additional arguments and use the resulting selection instead of the selection created
by the last `select` command.
For example, the command `delete` will delete everything in the current selection; while `delete foobar` will
only delete the module foobar. If no `select` command has been made, then the “current selection” will be
the whole design.
**Note:**
Many of the examples on this page make use of the `show` command to visually demonstrate the effect of
selections. For a more detailed look at this command, refer to A look at the show command.

#### How to make a selection (p.103)


#### Selection by object name (p.103)

The easiest way to select objects is by object name. This is usually only done in synthesis scripts that are
hand-tailored for a specific design.
```
select foobar # select module foobar
select foo * # select all modules whose names start with foo
select foo * / bar * # select all objects matching bar* from modules matching foo*
select * / clk # select objects named clk from all modules
```


#### Module and design context (p.103)

Commands can be executed in module/or design/context. Until now, all commands have been executed
in design context. The `cd` command can be used to switch to module context.
In module context, all commands only effect the active module. Objects in the module are selected without
the `<module_name>/`prefix. For example:
```
cd foo # switch to module foo
delete bar # delete object foo/bar
cd mycpu # switch to module mycpu
dump reg_ * # print details on all objects whose names start with reg_
cd . .# switch back to design
```

Note: Most synthesis scripts never switch to module context. But it is a very powerful tool which we explore
more in Interactive design investigation.

#### Selecting by object property or type (p.103)

Special patterns can be used to select by object property or type. For example:
- select all wires whose names start with `reg_`: `select w: reg_ *`
- select all objects with the attribute `foobar` set: `select a: foobar`
- select all objects with the attribute `foobar` set to 42: `select a: foobar=42`
- select all modules with the attribute `blabla` set: `select A: blabla`
- select all `$add` cells from the module foo: `select foo/t: $add`
A complete list of pattern expressions can be found in select - modify and view the list of selected objects.

#### Operations on selections (p.104)


#### Combining selections (p.104)

The `select` command is actually much more powerful than it might seem at first glance. When it is called
with multiple arguments, each argument is evaluated and pushed separately on a stack. After all arguments
have been processed it simply creates the union of all elements on the stack. So `select t: $add a:foo` will
select all `$add` cells and all objects with the `foo` attribute set:
Listing 3.38: Test module for operations on selections
```
module foobaraddsub(a, b, c, d, fa, fs, ba, bs);
  input [7: 0 ] a, b, c, d;
  output [7: 0 ] fa, fs, ba, bs;
  assign fa= a + (* foo * ) b;
  assign fs= a -(* foo * ) b;
  assign ba= c + (* bar * ) d;
  assign bs= c -(* bar * ) d;
endmodule
```

Listing 3.39: Output for command `select t:$add a:foo -list`
on Listing 3.38
```
yosys> select t:$add a:foo -list
foobaraddsub/$add$foobaraddsub.v:6$3
foobaraddsub/$sub$foobaraddsub.v:5$2
foobaraddsub/$add$foobaraddsub.v:4$1
```

In many cases simply adding more and more stuff to the selection is an ineffective way of selecting the
interesting part of the design. Special arguments can be used to combine the elements on the stack. For
example the `%i` arguments pops the last two elements from the stack, intersects them, and pushes the result
back on the stack. So `select t: $add a: foo %i` will select all `$add` cells that have the `foo` attribute set:
Listing 3.40: Output for command `select t:$add a:foo %i`
`-list` on Listing 3.38
```
yosys> select t:$add a:foo %i -list
foobaraddsub/$add$foobaraddsub.v:4$1
```

Some of the special `%` -codes:
- `%u`: union of top two elements on stack – pop 2, push 1
- `%d`: difference of top two elements on stack – pop 2, push 1
- `%i`: intersection of top two elements on stack – pop 2, push 1
- `%n`: inverse of top element on stack – pop 1, push 1
See select - modify and view the list of selected objects for the full list.

#### Expanding selections (p.105)

Listing 3.41 uses the Yosys non-standard `{... *}` syntax to set the attribute `sumstuff` on all cells generated
by the first assign statement. (This works on arbitrary large blocks of Verilog code and can be used to mark
portions of code for analysis.)
Listing 3.41: Another test module for operations on selections
```
module sumprod(a, b, c, sum, prod);
  input [7: 0 ] a, b, c;
  output [7: 0 ] sum, prod;
  { * sumstuff * }
  assign sum= a + b + c;
  { * * }
  assign prod= a * b * c;
endmodule
```

Selecting `a:sumstuff` in this module will yield the following circuit diagram:
$1_Y
A $2
Y sum
B $add
c
a
A $1
Y $1_Y
B $add
b
sumprod
Fig. 3.11: Output of `show a:sumstuff` on Listing 3.41
As only the cells themselves are selected, but not the temporary wire `$1_Y`, the two adders are shown as
two disjunct parts. This can be very useful for global signals like clock and reset signals: just unselect them
using a command such as `select -del clk rst` and each cell using them will get its own net label.
In this case however we would like to see the cells connected properly. This can be achieved using the `%x`
action, that broadens the selection, i.e. for each selected wire it selects all cells connected to the wire and
vice versa. So `show a: sumstuff %x` yields the diagram shown in Fig. 3.12:
a
A $1
Y
B $add
A $2
b Y sum
B $add
c
sumprod
Fig. 3.12: Output of `show a:sumstuff %x` on Listing 3.41

#### Selecting logic cones (p.106)

Fig. 3.12 shows what is called the `input cone` of `sum`, i.e. all cells and signals that are used to generate
the signal `sum`. The `%ci` action can be used to select the input cones of all object in the top selection in the
stack maintained by the `select` command.
As with the `%x` action, these commands broaden the selection by one “step”. But this time the operation
only works against the direction of data flow. That means, wires only select cells via output ports and cells
only select wires via input ports.
The following sequence of diagrams demonstrates this step-wise expansion:
prod
sumprod
Fig. 3.13: Output of `show prod` on Listing 3.41
Notice the subtle difference between `show prod %ci` and `show prod %ci %ci`. Both images show the `$mul`
cell driven by some inputs `$3_Y` and `c`. However it is not until the second image, having called `%ci` the
second time, that `show` is able to distinguish between `$3_Y` being a wire and `c` being an input. We can see
this better with the `dump` command instead:
$3_Y
A $4
Y prod
B $mul
c
sumprod
Fig. 3.14: Output of `show prod %ci` on Listing 3.41
$3_Y
A $4
Y prod
B $mul
c
sumprod
Fig. 3.15: Output of `show prod %ci %ci` on Listing 3.41
a
A $3
Y
B $mul
A $4
b Y prod
B $mul
c
sumprod
Fig. 3.16: Output of `show prod %ci %ci %ci` on Listing 3.41
Listing 3.42: Output of `dump prod %ci`
```
attribute \src "sumprod.v:4.21-4.25"
wire width 8 output 5 $pub@1058 # \prod
attribute \src "sumprod.v:10.17-10.26"
cell $mul $priv@1067 # $sumprod.v:10$mul$4
  parameter \Y_WIDTH 8
  parameter \B_WIDTH 8
  parameter \B_SIGNED 0
  parameter \A_WIDTH 8
  parameter \A_SIGNED 0
  connect \Y $pub@1058 # \Y \prod
  connect \B \c
  connect \A $priv@1066 # \A $sumprod.v:10$mul$3_Y
end
```

Listing 3.43: Output of `dump prod %ci %ci`
```
attribute \src "sumprod.v:4.21-4.25"
wire width 8 output 5 $pub@1058 # \prod
attribute \src "sumprod.v:3.21-3.22"
wire width 8 input 3 \c
attribute \src "sumprod.v:10.17-10.22"
wire width 8 $priv@1066 # $sumprod.v:10$mul$3_Y
attribute \src "sumprod.v:10.17-10.26"
cell $mul $priv@1067 # $sumprod.v:10$mul$4
  parameter \Y_WIDTH 8
```

```
  parameter \B_WIDTH 8
  parameter \B_SIGNED 0
  parameter \A_WIDTH 8
  parameter \A_SIGNED 0
  connect \Y $pub@1058 # \Y \prod
  connect \B \c
  connect \A $priv@1066 # \A $sumprod.v:10$mul$3_Y
end
```

When selecting many levels of logic, repeating `%ci` over and over again can be a bit dull. So there is a
shortcut for that: the number of iterations can be appended to the action. So for example the action `%ci3`
is identical to performing the `%ci` action three times.
The action `%ci*` performs the `%ci` action over and over again until it has no effect anymore.

#### Advanced logic cone selection (p.109)

In most cases there are certain cell types and/or ports that should not be considered for the `%ci` action, or
we only want to follow certain cell types and/or ports. This can be achieved using additional patterns that
can be appended to the `%ci` action.
Lets consider Listing 3.44. It serves no purpose other than being a non-trivial circuit for demonstrating some
of the advanced Yosys features. This code is available in `docs/source/code_examples/selections` of the
Yosys source repository.
Listing 3.44: `memdemo.v`
```verilog
module memdemo(clk, d, y);
input clk;
input [3: 0 ] d;
output reg [3: 0 ] y;
integer i;
reg [1: 0 ] s1, s2;
reg [3: 0 ] mem [0: 3 ];
always @(posedge clk) begin
    for (i= 0 ; i < 4 ; i= i + 1)
        mem[i] <= mem[(i + 1) % 4] + mem[(i + 2) % 4 ];
    { s2, s1 }= d ? { s1, s2 } ^ d: 4'b0;
    mem[s1] <= d;
    y <= mem[s2];
end
endmodule
```

The script `memdemo.ys` is used to generate the images included here. Let’s look at the first section:
Listing 3.45: Synthesizing memdemo.v
```verilog
read_verilog memdemo.v
prep -top memdemo; memory; opt
```

This loads Listing 3.44 and synthesizes the included module. Note that this code can be copied and run
directly in a Yosys command line session, provided `memdemo.v` is in the same directory. We can now change
to the `memdemo` module with `cd memdemo`, and call `show` to see the diagram in Fig. 3.17.
CLK D $rdreg[2] $d ﬀ Q y
clk 1:1 - 0:0 A B $mux $87 Y
0:0 - 0:0 A S
CLK D $37 $d ﬀ Q s1 1:0 - 3:2 4'0000 CLK D $38 $d ﬀ Q s2 B S $mux $90 Y
1:0 - 1:0 A $31 Y A CLK D $70 $d ﬀ Q mem[0]
B $xor B S $mux $33 Y 3:2 - 1:0 CLK D $72 $d ﬀ Q mem[1] A B $add $30 Y
A $reduce_bool $32 Y 1:0 - 1:0 A $21 Y
d B $add A B $112 $mux Y
A 0:0 - 0:0 S
1:1 - 0:0 $108 0:0 - 0:0 B $124 $and Y A B $126 Y
A $not Y A $110 Y S $mux A B $mux $93 Y
0:0 - 0:0 A $106 $not Y B $and S
0:0 - 0:0 A $148 A B $add $27 Y A CLK
1:1 - 0:0 B $and Y A B $136 $and Y B $150 $mux Y D $d $76 ﬀ Q mem[2]
1:1 - 0:0 A $24 S
B $add Y
mem[3] A B $138 $mux Y CLK D $d $74 ﬀ Q
S
memdemo
Fig. 3.17: Complete circuit diagram for the design shown in Listing 3.44
There’s a lot going on there, but maybe we are only interested in the tree of multiplexers that select the
output value. Let’s start by just showing the output signal, `y`, and its immediate predecessors. Remember
Selecting logic cones from above, we can use `show y %ci 2`:
clk
CLK $rdreg[2]
Q y
D $d ﬀ
$d
memdemo
Fig. 3.18: Output of `show y %ci 2`
From this we would learn that `y` is driven by a `$dff` cell, that `y` is connected to the output port `Q`, that the
`clk` signal goes into the `CLK` input port of the cell, and that the data comes from an auto-generated wire
into the input `D` of the flip-flop cell (indicated by the `$` at the start of the name). Let’s go a bit further now
and try `show y %ci 5`:
mem[0]
mem[1] A
B $90 Y
$mux
S
0:0 - 0:0
clk
mem[2] CLK $rdreg[2]
A A $d ﬀ Q y
D
mem[3] B $93 Y B $87 Y
4'0000 $mux $mux
S S
A 3:2 - 1:0 0:0 - 0:0
$31_Y B $33 Y
$mux 1:0 - 1:0 $16 1:1 - 0:0
S
$32_Y
memdemo
Fig. 3.19: Output of `show y %ci 5`
That’s starting to get a bit messy, so maybe we want to ignore the mux select inputs. To add a pattern we
add a colon followed by the pattern to the `%ci` action. The pattern itself starts with `-` or `+`, indicating if it
is an include or exclude pattern, followed by an optional comma separated list of cell types, followed by an
optional comma separated list of port names in square brackets. In this case, we want to exclude the `S` port
of the `$mux` cell type with `show y %ci 5``: - $mux [``S``]`:
mem[0]
A
mem[1] $90
B Y
$mux
S
$0 ╲ s2[1:0] [0]
clk
CLK $rdreg[2]
mem[2] Q y
A A D $d ﬀ
$93 $87
B Y B Y
mem[3] $mux $mux
S S
$0 ╲ s2[1:0] [0] $0 ╲ s2[1:0] [1]
memdemo
Fig. 3.20: Output of `show y %ci 5``: - $mux [``S``]`
We could use a command such as `show y %ci 2``:+ $dff [``Q``, D``] % ci * : - $mux [S]``: - $dff` in which the first `%ci`
jumps over the initial d-type flip-flop and the 2nd action selects the entire input cone without going over
multiplexer select inputs and flip-flop cells:
Or we could use `show y %ci *``: - [``CLK``, S``]:+ $dff``:+ $mux` instead, following the input cone all the way but
only following `$dff` and `$mux` cells, and ignoring any ports named `CLK` or `S`:
mem[0]
A
mem[1] $90
B Y
$mux
S
$0 ╲ s2[1:0] [0]
clk
CLK $rdreg[2]
mem[2] Q y
A A D $d ﬀ
$93 $87
B Y B Y
mem[3] $mux $mux
S S
$0 ╲ s2[1:0] [0] $0 ╲ s2[1:0] [1]
memdemo
Fig. 3.21: Output of `show y %ci2:+$dff[Q,D] %ci*:-$mux[S]:-$dff`
clk
$8 A CLK $70
$112 $d ﬀ Q
B $mux Y D
$111 S mem[0]
clk
$10 CLK $72 A
A $d ﬀ Q mem[1] $90
$126 D B $mux Y
d B $mux Y
S S
$0 ╲ s2[1:0] [0]
$125 clk
clk
CLK $74 CLK $rdreg[2]
D $d ﬀ Q mem[2] $d ﬀ Q y
$12 A A A D
$138 B $93 Y B $87 Y
B $mux Y mem[3] $mux $mux
$137 S S S
clk CLK $0 ╲ s2[1:0] [0] $0 ╲ s2[1:0] [1]
$76 Q
D $d ﬀ
$14 A
B $150 Y
$mux
$149 S
memdemo
Fig. 3.22: Output of `show y %ci *``: - [``CLK``, S``]:+ $dff``, $mux`
Similar to `%ci` exists an action `%co` to select output cones that accepts the same syntax for pattern and
repetition. The `%x` action mentioned previously also accepts this advanced syntax.
These actions for traversing the circuit graph, combined with the actions for boolean operations such as
intersection (`%i`) and difference (`%d`) are powerful tools for extracting the relevant portions of the circuit
under investigation.
Again, see select - modify and view the list of selected objects for full documentation of these expressions.

#### Incremental selection (p.113)

Sometimes a selection can most easily be described by a series of add/delete operations. As mentioned
previously, the commands `select -add` and `select -del` respectively add or remove objects from the
current selection instead of overwriting it.
```
select -none # start with an empty selection
select -add reg_ * # select a bunch of objects
select -del reg_42 # but not this one
select -add state %ci # and add more stuff
```

Within a select expression the token `%` can be used to push the previous selection on the stack.
```
select t: $add t: $sub # select all $add and $sub cells
select % %ci % %d # select only the input wires to those cells
```


#### Storing and recalling selections (p.113)

The current selection can be stored in memory with the command `select -set <name>`. It can later be
recalled using `select @<name>`. In fact, the `@<name>` expression pushes the stored selection on the stack
maintained by the `select` command. So for example `select @ foo @ bar %i` will select the intersection
between the stored selections `foo` and `bar`.
In larger investigation efforts it is highly recommended to maintain a script that sets up relevant selections,
so they can easily be recalled, for example when Yosys needs to be re-run after a design or source code
change.
The `history` command can be used to list all recent interactive commands. This feature can be useful for
creating such a script from the commands used in an interactive session.
Remember that select expressions can also be used directly as arguments to most commands. Some com-
mands also accept a single select argument to some options. In those cases selection variables must be used
to capture more complex selections.
Example code from `docs/source/code_examples/selections`:
Listing 3.46: `select.v`
```verilog
module test(clk, s, a, y);
    input clk, s;
    input [15: 0 ] a;
    output [15: 0 ] y;
    reg [15: 0 ] b, c;
    always @(posedge clk) begin
        b <= a;
        c <= b;
    end
```

```
    wire [15: 0 ] state_a= (a ^ b) + c;
    wire [15: 0 ] state_b= (a ^ b) -c;
    assign y = ! s ? state_a: state_b;
endmodule
```

Listing 3.47: `select.ys`
```
read_verilog select.v
prep -top test
cd test
select -set cone_a state_a %ci *: -$dff
select -set cone_b state_b %ci *: -$dff
select -set cone_ab @ cone_a @ cone_b %i
show -prefix select -format dot -notitle \
     -color red @ cone_ab -color magenta @ cone_a \
     -color blue @ cone_b
```

clk CLK $9 A $3
$d ﬀ Q $add Y state_a
CLK $8 D B
$d ﬀ Q b
D A
a A $4 c A $5 $7
Y Y state_b B $mux Y y
B $xor B $sub
S
s
Fig. 3.23: Circuit diagram produced by Listing 3.47

### 3.2.3 Interactive design investigation (p.114)


#### A look at the show command (p.114)

This section explores the `show` command and explains the symbols used in the circuit diagrams generated
by it. The code used is included in the Yosys code base under `docs/source/code_examples/show`.

#### A simple circuit (p.114)

example.v below provides the Verilog code for a simple circuit which we will use to demonstrate the usage
of `show` in a simple setting.
Listing 3.48: `example.v`
```verilog
module example(input clk, a, b, c,
               output reg [1: 0 ] y);
    always @(posedge clk)
        if (c)
            y <= c ? a + b: 2'd0;
endmodule
```

The Yosys synthesis script we will be running is included as Listing 3.49. Note that `show` is called with the
`-pause` option, that halts execution of the Yosys script until the user presses the Enter key. Using `show`
`-pause` also allows the user to enter an interactive shell to further investigate the circuit before continuing
synthesis.
Listing 3.49: `example_show.ys`
```
read_verilog example.v
show -pause # first
proc
show -pause # second
opt
show -pause # third
```

This script, when executed, will show the design after each of the three synthesis commands. We will now
look at each of these diagrams and explain what is shown.
**Note:**
The images uses in this document are generated from the `example.ys` file, rather than `example_show.`
`ys`. `example.ys` outputs the schematics as`.dot` files rather than displaying them directly. You can view
these images yourself by running `yosys example.ys` and then `xdot example_first.dot` etc.
y
2'00
a A
A $2 $3 PROC $1
Y B Y
B $add $mux example.v:3.5-5.35
b S
c
clk
example
Fig. 3.24: Output of the first `show` command in Listing 3.49
The first output shows the design directly after being read by the Verilog front-end. Input and output ports
are displayed as octagonal shapes. Cells are displayed as rectangles with inputs on the left and outputs on
the right side. The cell labels are two lines long: The first line contains a unique identifier for the cell and
the second line contains the cell type. Internal cell types are prefixed with a dollar sign. For more details
on the internal cell library, see Internal cell library.
Constants are shown as ellipses with the constant value as label. The syntax `<bit_width>'<bits>` is used
for constants that are not 32-bit wide and/or contain bits that are not 0 or 1 (i.e. `x` or `z`). Ordinary 32-bit
constants are written using decimal numbers.
Single-bit signals are shown as thin arrows pointing from the driver to the load. Signals that are multiple
bits wide are shown as thick arrows.
Finally processes are shown in boxes with round corners. Processes are Yosys’ internal representation of the
decision-trees and synchronization events modelled in a Verilog `always` -block. The label reads `PROC` followed
by a unique identifier in the first line and contains the source code location of the original `always` -block
in the second line. Note how the multiplexer from the `?:` -expression is represented as a `$mux` cell but the
multiplexer from the `if` -statement is yet still hidden within the process.
The `proc` command transforms the process from the first diagram into a multiplexer and a d-type flip-flop,
which brings us to the second diagram:
clk
CLK $6
y Q
2'00 D $d ﬀ
a A A
A $2 $3 $4 $0 ╲ y[1:0]
$add Y B Y B $mux Y
B $mux
b S S
c
example
Fig. 3.25: Output of the second `show` command in Listing 3.49
The Rhombus shape to the right is a dangling wire. (Wire nodes are only shown if they are dangling or
have “public” names, for example names assigned from the Verilog input.) Also note that the design now
contains two instances of a `BUF` -node. These are artefacts left behind by the `proc` command. It is quite
usual to see such artefacts after calling commands that perform changes in the design, as most commands
only care about doing the transformation in the least complicated way, not about cleaning up after them.
The next call to `clean` (or `opt`, which includes `clean` as one of its operations) will clean up these artefacts.
This operation is so common in Yosys scripts that it can simply be abbreviated with the`;;` token, which
doubles as separator for commands. Unless one wants to specifically analyze this artefacts left behind some
operations, it is therefore recommended to always call `clean` before calling `show`.
In this script we directly call `opt` as the next step, which finally leads us to the third diagram:
Here we see that the `opt` command not only has removed the artifacts left behind by `proc`, but also
determined correctly that it can remove the first `$mux` cell without changing the behavior of the circuit.

#### Break-out boxes for signal vectors (p.116)

The code listing below shows a simple circuit which uses a lot of spliced signal accesses.
Listing 3.50: `splice.v`
```verilog
module splice_demo(a, b, c, d, e, f, x, y);
input [1:0] a, b, c, d, e, f;
```

clk
a CLK
A $2 $7
Y D Q y
B $add $d ﬀ e
b EN
c
example
Fig. 3.26: Output of the third `show` command in example_show.ys
```
output [1:0] x;
assign x = {a[0], a[1]};
output [11:0] y;
assign {y[11:4], y[1:0], y[3:2]} =
                {a, b, -{c, d}, ~{e, f}};
endmodule
```

Notice how the output for this circuit from the `show` command (Fig. 3.27) appears quite complex. This is
an unfortunate side effect of the way Yosys handles signal vectors (aka. multi-bit wires or buses) as native
objects. While this provides great advantages when analyzing circuits that operate on wide integers, it also
introduces some additional complexity when the individual bits of of a signal vector are accessed.
The key elements in understanding this circuit diagram are of course the boxes with round corners and rows
labeled `<MSB_LEFT>:<LSB_LEFT> - <MSB_RIGHT>:<LSB_RIGHT>`. Each of these boxes have one signal per
row on one side and a common signal for all rows on the other side. The `<MSB>:<LSB>` tuples specify which
bits of the signals are broken out and connected. So the top row of the box connecting the signals `a` and `x`
indicates that the bit 0 (i.e. the range 0:0) from signal `a` is connected to bit 1 (i.e. the range 1:1) of signal `x`.
Lines connecting such boxes together and lines connecting such boxes to cell ports have a slightly different
look to emphasise that they are not actual signal wires but a necessity of the graphical representation. This
distinction seems like a technicality, until one wants to debug a problem related to the way Yosys internally
represents signal vectors, for example when writing custom Yosys commands.
c
1:0 - 3:2 $4
A Y
$neg 3:0 - 7:4
1:0 - 1:0
d
0:0 - 1:1
x
a 1:1 - 0:0
1:0 - 3:2
3:0 - 11:8
b 1:0 - 1:0
y
e 3:2 - 1:0
1:0 - 3:2 $5
A Y
$not 1:0 - 3:2
1:0 - 1:0
f
splice_demo
Fig. 3.27: Output of `yosys -p 'prep -top splice_demo; show' splice.v`

#### Gate level netlists (p.119)

Fig. 3.28 shows two common pitfalls when working with designs mapped to a cell library:
Listing 3.51: Generating Fig. 3.28
```
read_verilog cmos.v
prep -top cmos_demo
techmap
abc -liberty . ./ intro/mycells.lib ;;
show -format dot -prefix cmos_00
```

First, Yosys did not have access to the cell library when this diagram was generated, resulting in all cell
ports defaulting to being inputs. This is why all ports are drawn on the left side the cells are awkwardly
arranged in a large column. Secondly the two-bit vector `y` requires breakout-boxes for its individual bits,
resulting in an unnecessary complex diagram.
Listing 3.52: Generating Fig. 3.29
```
read_verilog cmos.v
prep -top cmos_demo
techmap
splitnets -ports
abc -liberty . ./ intro/mycells.lib ;;
show -lib . ./ intro/mycells.v -format dot -prefix cmos_01
```

For Fig. 3.29, Yosys has been given a description of the cell library as Verilog file containing blackbox
modules. There are two ways to load cell descriptions into Yosys: First the Verilog file for the cell library
can be passed directly to the `show` command using the `-lib <filename>` option. Secondly it is possible to
load cell libraries into the design with the `read_verilog -lib <filename>` command. The second method
has the great advantage that the library only needs to be loaded once and can then be used in all subsequent
calls to the `show` command.
In addition to that, Fig. 3.29 was generated after `splitnet -ports` was run on the design. This command
splits all signal vectors into individual signal bits, which is often desirable when looking at gate-level circuits.
The `-ports` option is required to also split module ports. Per default the command only operates on interior
signals.

#### Miscellaneous notes (p.119)

Per default the `show` command outputs a temporary dot file and launches `xdot` to display it. The options
`-format`, `-viewer` and `-prefix` can be used to change format, viewer and filename prefix. Note that the
`pdf` and `ps` format are the only formats that support plotting multiple modules in one run. The `dot` format
can be used to output multiple modules, however `xdot` will raise an error when trying to read them.
In densely connected circuits it is sometimes hard to keep track of the individual signal wires. For these cases
it can be useful to call `show` with the `-colors <integer>` argument, which randomly assigns colors to the
nets. The integer (> 0) is used as seed value for the random color assignments. Sometimes it is necessary it
try some values to find an assignment of colors that looks good.
The command `help show` prints a complete listing of all options supported by the `show` command.
1:1 - 0:0 A
$4
B
NOR
$new_n8 Y
A
y 0:0 - 0:0
$3
B
NOR
Y
b
A $0
Y NOT
a
A $1
$new_n5
Y NOT
$new_n6
A
$2
B
NOR
1:1 - 0:0 Y
cmos_demo
Fig. 3.28: A half-adder built from simple CMOS gates, demonstrating common pitfalls when using `show`
$0
A Y A $2
NOT Y
NOR y[1]
B A
b $4
Y y[0]
A B NOR
$3
Y
B NOR
a
$1
A Y
NOT
cmos_demo
Fig. 3.29: Effects of `splitnets` command and of providing a cell library on design in Fig. 3.28

#### Navigating the design (p.121)

Plotting circuit diagrams for entire modules in the design brings us only helps in simple cases. For complex
modules the generated circuit diagrams are just stupidly big and are no help at all. In such cases one first
has to select the relevant portions of the circuit.
In addition to what to display one also needs to carefully decide when to display it, with respect to the
synthesis flow. In general it is a good idea to troubleshoot a circuit in the earliest state in which a problem
can be reproduced. So if, for example, the internal state before calling the `techmap` command already fails to
verify, it is better to troubleshoot the coarse-grain version of the circuit before `techmap` than the gate-level
circuit after `techmap`.
**Note:**
It is generally recommended to verify the internal state of a design by writing it to a Verilog file using
`write_verilog -noexpr` and using the simulation models from `simlib.v` and `simcells.v` from the
Yosys data directory (as printed by `yosys-config --datdir`).

#### Interactive navigation (p.121)

Once the right state within the synthesis flow for debugging the circuit has been identified, it is recommended
to simply add the `shell` command to the matching place in the synthesis script. This command will stop the
synthesis at the specified moment and go to shell mode, where the user can interactively enter commands.
For most cases, the shell will start with the whole design selected (i.e. when the synthesis script does
not already narrow the selection). The command `ls` can now be used to create a list of all modules. The
command `cd` can be used to switch to one of the modules (type `cd ..` to switch back). Now the `ls` command
lists the objects within that module. This is demonstrated below using `example.v` from A simple circuit:
Listing 3.53: Output of `ls` and `cd` after running `yosys example.v`
```verilog
yosys> ls
1 modules:
  example
```

```
yosys> cd example
yosys [example]> ls
8 wires:
  $0\y[1:0]
  $example.v:5$add$2_Y
  $example.v:5$ternary$3_Y
  a
  b
  c
  clk
  y
2 cells:
  $example.v:5$add$2
  $example.v:5$ternary$3
1 processes:
  $example.v:3$proc$1
```

When a module is selected using the `cd` command, all commands (with a few exceptions, such as the `read_`
and `write_` commands) operate only on the selected module. This can also be useful for synthesis scripts
where different synthesis strategies should be applied to different modules in the design.
We can see that the cell names from Fig. 3.26 are just abbreviations of the actual cell names, namely the
part after the last dollar-sign. Most auto-generated names (the ones starting with a dollar sign) are rather
long and contains some additional information on the origin of the named object. But in most cases those
names can simply be abbreviated using the last part.
Usually all interactive work is done with one module selected using the `cd` command. But it is also possible to
work from the design-context (`cd ..`). In this case all object names must be prefixed with `<module_name>/`.
For example `a*/b*` would refer to all objects whose names start with `b` from all modules whose names start
with `a`.
The `dump` command can be used to print all information about an object. For example, calling `dump $2`
after the `cd example` above:
Listing 3.54: Output of `dump $2` after Listing 3.53
```
attribute \src "example.v:5.22-5.27"
cell $add $priv@1060 # $example.v:5$add$2
  parameter \A_SIGNED 0
  parameter \B_SIGNED 0
  parameter \A_WIDTH 1
  parameter \B_WIDTH 1
  parameter \Y_WIDTH 2
  connect \A \a
  connect \B \b
  connect \Y $priv@1061 # \Y $example.v:5$add$2_Y
end
```

This can for example be useful to determine the names of nets connected to cells, as the net-names are
usually suppressed in the circuit diagram if they are auto-generated. Note that the output is in the RTLIL
representation, described in The RTL Intermediate Language (RTLIL).

#### Design Investigation (p.123)

Yosys can also be used to investigate designs (or netlists created from other tools).
- The selection mechanism, especially patterns such as `%ci` and `%co`, can be used to figure out how parts
of the design are connected.
- Commands such as `submod`, `expose`, and `splice` can be used to transform the design into an equivalent
design that is easier to analyse.
- Commands such as `eval` and `sat` can be used to investigate the behavior of the circuit.
- show - generate schematics using graphviz.
- dump - print parts of the design in RTLIL format.
- add - add objects to the design and delete - delete objects in the design can be used to modify and
reorganize a design dynamically.
The code used is included in the Yosys code base under `docs/source/code_examples/scrambler`.

#### Changing design hierarchy (p.123)

Commands such as `flatten` and `submod` can be used to change the design hierarchy, i.e. flatten the hierarchy
or moving parts of a module to a submodule. This has applications in synthesis scripts as well as in reverse
engineering and analysis. An example using `submod` is shown below for reorganizing a module in Yosys and
checking the resulting circuit.
Listing 3.55: `scrambler.v`
```verilog
module scrambler(
        input clk, rst, in_bit,
        output reg out_bit
);
    reg [31: 0 ] xs;
    always @(posedge clk) begin
            if (rst)
            xs= 1;
        xs= xs ^ (xs << 13 );
        xs= xs ^ (xs >> 17 );
        xs= xs ^ (xs << 5 );
        out_bit <= in_bit ^ xs[0 ];
    end
endmodule
```

Listing 3.56: `scrambler.ys`
```
read_verilog scrambler.v
hierarchy; proc ;;
cd scrambler
submod -name xorshift32 xs %c %ci %D %c %ci :+[D] %D %ci *: -$dff xs %co %ci %d
```

Analyzing the resulting circuit with eval - evaluate the circuit given an input:
17'00000000000000000 16:0 - 31:15 14:0 - 14:0 14:0 - 31:17 $3_Y
clk
CLK $13 Q CLK
xs D $d ﬀ $12 Q out_bit
D $d ﬀ
A
1 B $10 Y n2 xorshift32 n1 in_bit A $8
$mux xorshift32 B $xor Y
S
rst 0:0 - 0:0
n2 A $3 31:17 - 14:0 14:0 - 31:17
$xor Y 16:0 - 16:0
18:0 - 31:13 B 16:0 - 16:0 A $5
Y A $7 Y n1
0 -> 12:0 B $xor B $xor
0 -> 31:15 26:0 - 31:5
14:0 - 14:0 0 -> 4:0
```
> cd xorshift32
> rename n2 in
> rename n1 out
> eval -set in 1 -show out
Eval result: \out = 270369.
> eval -set in 270369 -show out
Eval result: \out = 67634689.
> sat -set out 632435482
Signal Name Dec Hex Bin
-------------------- ---------- ---------- -------------------------------------
\in 745495504 2c6f5bd0 00101100011011110101101111010000
\out 632435482 25b2331a 00100101101100100011001100011010
```


#### Behavioral changes (p.124)

Commands such as `techmap` can be used to make behavioral changes to the design, for example changing
asynchronous resets to synchronous resets. This has applications in design space exploration (evaluation of
various architectures for one circuit).
The following techmap map file replaces all positive-edge async reset flip-flops with positive-edge sync reset
flip-flops. The code is taken from the example Yosys script for ASIC synthesis of the Amber ARMv2 CPU.
```
(* techmap_celltype= "$adff" *)
module adff2dff (CLK, ARST, D, Q);
    parameter WIDTH= 1;
    parameter CLK_POLARITY= 1;
    parameter ARST_POLARITY= 1;
```

```
    parameter ARST_VALUE= 0;
    input CLK, ARST;
    input [WIDTH -1: 0 ] D;
    output reg [WIDTH -1: 0 ] Q;
    wire [1023: 0 ] _TECHMAP_DO_= "proc";
    wire _TECHMAP_FAIL_ = ! CLK_POLARITY || ! ARST_POLARITY;
    always @(posedge CLK)
        if (ARST)
            Q <= ARST_VALUE;
        else
            Q <= D;
endmodule
```

For more on the `techmap` command, see the page on Techmap by example.

#### Advanced investigation techniques (p.125)

When working with very large modules, it is often not enough to just select the interesting part of the module.
Instead it can be useful to extract the interesting part of the circuit into a separate module. This can for
example be useful if one wants to run a series of synthesis commands on the critical part of the module and
wants to carefully read all the debug output created by the commands in order to spot a problem. This kind
of troubleshooting is much easier if the circuit under investigation is encapsulated in a separate module.
Recall the `memdemo` design from Advanced logic cone selection:
CLK D $rdreg[2] $d ﬀ Q y
clk 1:1 - 0:0 A B $mux $87 Y
0:0 - 0:0 A S
CLK D $37 $d ﬀ Q s1 1:0 - 3:2 4'0000 CLK $38 $d ﬀ Q s2 B S $mux $90 Y
1:0 - 1:0 A $31 A D CLK D $70 $d ﬀ Q mem[0]
B $xor Y B $mux $33 Y CLK $72 Q mem[1] A B $add $30 Y
A $reduce_bool $32 Y S 3:2 - 1:0 1:0 - 1:0 D $d ﬀ A $21
B $add Y A $112
d 0:0 - 0:0 B S $mux Y
$108 0:0 - 0:0 A B $124 $and Y A $126
1:1 - 0:0 A $not Y A $110 B S $mux Y A B $93 Y
0:0 - 0:0 A $106 $not Y B $and Y S $mux
0:0 - 0:0 A $148 A B $add $27 Y A CLK $76
1:1 - 0:0 B $and Y A B $136 $and Y B $150 $mux Y D $d ﬀ Q mem[2]
1:1 - 0:0 A $24 S
B $add Y
mem[3] A B $138 $mux Y CLK D $d $74 ﬀ Q
S
memdemo
Fig. 3.30: `memdemo`
Because this produces a rather large circuit, it can be useful to split it into smaller parts for viewing and
working with. Listing 3.57 does exactly that, utilising the `submod` command to split the circuit into three
sections: `outstage`, `selstage`, and `scramble`.
Listing 3.57: Using `submod` to break up the circuit from `memdemo.v`
```verilog
select -set outstage y %ci 2 :+ $dff [Q, D] %ci *: -$mux [S ]: -$dff
select -set selstage y %ci 2 :+ $dff [Q, D] %ci *: -$dff @ outstage %d
select -set scramble mem * %ci 2 %ci *: -$dff mem * %d @ selstage %d
submod -name scramble @ scramble
submod -name outstage @ outstage
submod -name selstage @ selstage
```

The `-name` option is used to specify the name of the new module and also the name of the new cell in the
current module. The resulting circuits are shown below.
mem[0]
A
mem[1] $90
B Y
$mux
S
0:0 - 0:0
clk
mem[2] CLK
$rdreg[2]
Q y
A A D $d ﬀ
$93 $87
mem[3] B Y B Y
$mux $mux
S S
n1 0:0 - 0:0
1:1 - 0:0
outstage
Fig. 3.31: `outstage`
4'0000
s1
1:0 - 3:2 A n1
A $31 $33 3:2 - 1:0
1:0 - 1:0 Y B Y
s2 B $xor $mux 1:0 - 1:0
S n2
d $32
A Y
$reduce_bool
selstage
Fig. 3.32: `selstage`
A B $add $30 Y
A $150 A B $add $24 Y
A CLK $72 B S $mux Y CLK D $76 $d ﬀ Q mem[3]
B $mux $126 Y D $d ﬀ Q mem[1] A B $add $27 Y mem[0]
0:0 - 0:0 A $124 Y S
0:0 - 0:0 A B $and A $21
B $148 $and Y CLK $74 Q mem[2] B $add Y
1:1 - 0:0 clk A D $d ﬀ
n1 d B $mux $138 Y
1:1 - 0:0 A $108 $not Y S
0:0 - 0:0 A $106 Y A $110 CLK D $70 $d ﬀ Q
$not B $and Y A $112
A $136 B S $mux Y
1:1 - 0:0 B $and Y
scramble
Fig. 3.33: `scramble`

#### Evaluation of combinatorial circuits (p.127)

The `eval` command can be used to evaluate combinatorial circuits. As an example, we will use the `selstage`
subnet of `memdemo` which we found above and is shown in Fig. 3.32.
```
yosys [selstage]> eval -set s2,s1 4'b1001 -set d 4'hc -show n2 -show n1
1. Executing EVAL pass (evaluate the circuit given an input).
Full command line: eval -set s2,s1 4'b1001 -set d 4'hc -show n2 -show n1
Eval result: \n2 = 2'10.
Eval result: \n1 = 2'10.
```

So the `-set` option is used to set input values and the `-show` option is used to specify the nets to evaluate.
If no `-show` option is specified, all selected output ports are used per default.
If a necessary input value is not given, an error is produced. The option `-set-undef` can be used to instead
set all unspecified input nets to undef (`x`).
The `-table` option can be used to create a truth table. For example:
```
yosys [selstage]> eval -set-undef -set d[3:1] 0 -table s1,d[0]
10. Executing EVAL pass (evaluate the circuit given an input).
Full command line: eval -set-undef -set d[3:1] 0 -table s1,d[0]
  \s1 \d [0] | \n1 \n2
 ---- ------ | ---- ----
 2'00 1'0 | 2'00 2'00
 2'00 1'1 | 2'xx 2'00
 2'01 1'0 | 2'00 2'00
 2'01 1'1 | 2'xx 2'01
 2'10 1'0 | 2'00 2'00
 2'10 1'1 | 2'xx 2'10
 2'11 1'0 | 2'00 2'00
 2'11 1'1 | 2'xx 2'11
Assumed undef (x) value for the following signals: \s2
```

Note that the `eval` command (as well as the `sat` command discussed in the next sections) does only operate
on flattened modules. It can not analyze signals that are passed through design hierarchy levels. So the
`flatten` command must be used on modules that instantiate other modules before these commands can be
applied.

#### Solving combinatorial SAT problems (p.128)

Often the opposite of the `eval` command is needed, i.e. the circuits output is given and we want to find the
matching input signals. For small circuits with only a few input bits this can be accomplished by trying all
possible input combinations, as it is done by the `eval -table` command. For larger circuits however, Yosys
provides the `sat` command that uses a SAT solver, MiniSAT, to solve this kind of problems.
**Note:**
While it is possible to perform model checking directly in Yosys, it is highly recommended to use SBY
or EQY for formal hardware verification.
The `sat` command works very similar to the `eval` command. The main difference is that it is now also
possible to set output values and find the corresponding input values. For Example:
```
yosys [selstage]> sat -show s1,s2,d -set s1 s2 -set n2,n1 4'b1001
11. Executing SAT pass (solving SAT problems in the circuit).
Full command line: sat -show s1,s2,d -set s1 s2 -set n2,n1 4'b1001
Setting up SAT problem:
Import set-constraint: \s1 = \s2
Import set-constraint: { \n2 \n1 } = 4'1001
Final constraint equation: { \n2 \n1 \s1 } = { 4'1001 \s2 }
Imported 3 cells to SAT database.
Import show expression: { \s1 \s2 \d }
Solving problem with 81 variables and 207 clauses..
SAT solving finished - model found:
  Signal Name Dec Hex Bin
  -------------------- ---------- ---------- ---------------
  \d 9 9 1001
  \s1 0 0 00
  \s2 0 0 00
```

Note that the `sat` command supports signal names in both arguments to the `-set` option. In the above
example we used `-set s1 s2` to constraint `s1` and `s2` to be equal. When more complex constraints are
needed, a wrapper circuit must be constructed that checks the constraints and signals if the constraint was
met using an extra output port, which then can be forced to a value using the `-set` option. (Such a circuit
that contains the circuit under test plus additional constraint checking circuitry is called a `miter` circuit.)
Listing 3.58: `primetest.v`, a simple miter circuit for testing if a
number is prime. But it has a problem.
```
module primetest(p, a, b, ok);
input [15: 0 ] p, a, b;
output ok= p != a * b || a == 1 || b == 1;
endmodule
```

Listing 3.58 shows a miter circuit that is supposed to be used as a prime number test. If `ok` is 1 for all input
values `a` and `b` for a given `p`, then `p` is prime, or at least that is the idea.
Listing 3.59: Experiments with the miter circuit from `primetest.`
`v`.
```
yosys [primetest]> sat -prove ok 1 -set p 31
1. Executing SAT pass (solving SAT problems in the circuit).
Full command line: sat -prove ok 1 -set p 31
Setting up SAT problem:
Import set-constraint: \p = 16'0000000000011111
Final constraint equation: \p = 16'0000000000011111
Imported 6 cells to SAT database.
Import proof-constraint: \ok = 1'1
Final proof equation: \ok = 1'1
Solving problem with 2790 variables and 8241 clauses..
SAT proof finished - model found: FAIL!
   ______ ___ ___ _ _ _ _
  (_____ \/ __) / __) (_) | | | |
   _____) )___ ___ ___ _| |__ _| |__ _____ _| | _____ __| | |
  | ____/ ___) _ \ / _ (_ __) (_ __|____ | | || ___ |/ _ |_|
  | | | | | |_| | |_| || | | | / ___ | | || ____( (_| |_
  |_| |_| \___/ \___/ |_| |_| \_____|_|\_)_____)\____|_|
  Signal Name Dec Hex Bin
  -------------------- ---------- ---------- ---------------------
  \a 15029 3ab5 0011101010110101
  \b 4099 1003 0001000000000011
  \ok 0 0 0
  \p 31 1f 0000000000011111
```

The Yosys shell session shown in Listing 3.59 demonstrates that SAT solvers can even find the unexpected
solutions to a problem: Using integer overflow there actually is a way of “factorizing” 31. The clean solution
would of course be to perform the test in 32 bits, for example by replacing `p != a*b` in the miter with `p !=`
`{16'd0,a}b`, or by using a temporary variable for the 32 bit product `a*b`. But as 31 fits well into 8 bits (and
as the purpose of this document is to show off Yosys features) we can also simply force the upper 8 bits of
`a` and `b` to zero for the `sat` call, as is done below.
Listing 3.60: Miter circuit from `primetest.v`, with the upper 8
bits of `a` and `b` constrained to prevent overflow.
```
yosys [primetest]> sat -prove ok 1 -set p 31 -set a[15:8],b[15:8] 0
1. Executing SAT pass (solving SAT problems in the circuit).
Full command line: sat -prove ok 1 -set p 31 -set a[15:8],b[15:8] 0
Setting up SAT problem:
Import set-constraint: \p = 16'0000000000011111
Import set-constraint: { \a [15:8] \b [15:8] } = 16'0000000000000000
Final constraint equation: { \a [15:8] \b [15:8] \p } = { 16'0000000000000000 16
  '0000000000011111 }
```

```
Imported 6 cells to SAT database.
Import proof-constraint: \ok = 1'1
Final proof equation: \ok = 1'1
Solving problem with 2790 variables and 8257 clauses..
SAT proof finished - no model found: SUCCESS!
                  /$$$$$$/$$$$$$$$/$$$$$$$
                 /$$__ $$| $$_____/ | $$__ $$
                | $$ \ $$| $$| $$ \ $$
                | $$ | $$| $$$$$| $$ | $$
                | $$ | $$| $$__/ | $$ | $$
                | $$/$$ $$| $$| $$ | $$
                | $$$$$$/ /$$| $$$$$$$$ /$$| $$$$$$$//$$
                 \____ $$$|__/|________/|__/|_______/|__/
                      \__/
```

The `-prove` option used in Listing 3.60 works similar to `-set`, but tries to find a case in which the two
arguments are not equal. If such a case is not found, the property is proven to hold for all inputs that satisfy
the other constraints.
It might be worth noting, that SAT solvers are not particularly efficient at factorizing large numbers. But
if a small factorization problem occurs as part of a larger circuit problem, the Yosys SAT solver is perfectly
capable of solving it.

#### Solving sequential SAT problems (p.130)

The SAT solver functionality in Yosys can not only be used to solve combinatorial problems, but can also
solve sequential problems. Let’s consider the `memdemo` design from Advanced logic cone selection again, and
suppose we want to know which sequence of input values for `d` will cause the output y to produce the sequence
1, 2, 3 from any initial state. Let’s use the following command:
```
sat -seq 6 -show y -show d -set-init-undef \
  -max_undef -set-at 4 y 1 -set-at 5 y 2 -set-at 6 y 3
```

The `-seq 6` option instructs the `sat` command to solve a sequential problem in 6 time steps. (Experiments
with lower number of steps have show that at least 3 cycles are necessary to bring the circuit in a state from
which the sequence 1, 2, 3 can be produced.)
The `-set-init-undef` option tells the `sat` command to initialize all registers to the undef (`x`) state. The
way the `x` state is treated in Verilog will ensure that the solution will work for any initial state.
The `-max_undef` option instructs the `sat` command to find a solution with a maximum number of undefs.
This way we can see clearly which inputs bits are relevant to the solution.
Finally the three `-set-at` options add constraints for the `y` signal to play the 1, 2, 3 sequence, starting with
time step 4.
This produces the following output:
Listing 3.61: Solving a sequential SAT problem in the `memdemo`
module.
```
yosys [memdemo]> sat -seq 6 -show y -show d -set-init-undef \
    -max_undef -set-at 4 y 1 -set-at 5 y 2 -set-at 6 y 3
```

```
1. Executing SAT pass (solving SAT problems in the circuit).
Full command line: sat -seq 6 -show y -show d -set-init-undef
    -max_undef -set-at 4 y 1 -set-at 5 y 2 -set-at 6 y 3
Setting up time step 1:
Final constraint equation: { } = { }
Imported 29 cells to SAT database.
Setting up time step 2:
Final constraint equation: { } = { }
Imported 29 cells to SAT database.
Setting up time step 3:
Final constraint equation: { } = { }
Imported 29 cells to SAT database.
Setting up time step 4:
Import set-constraint for timestep: \y = 4'0001
Final constraint equation: \y = 4'0001
Imported 29 cells to SAT database.
Setting up time step 5:
Import set-constraint for timestep: \y = 4'0010
Final constraint equation: \y = 4'0010
Imported 29 cells to SAT database.
Setting up time step 6:
Import set-constraint for timestep: \y = 4'0011
Final constraint equation: \y = 4'0011
Imported 29 cells to SAT database.
Setting up initial state:
Final constraint equation: { \y \s2 \s1 \mem[3] \mem[2] \mem[1]
            \mem[0] } = 24'xxxxxxxxxxxxxxxxxxxxxxxx
Import show expression: \y
Import show expression: \d
Solving problem with 10322 variables and 27881 clauses..
SAT model found. maximizing number of undefs.
SAT solving finished - model found:
  Time Signal Name Dec Hex Bin
  ---- -------------------- ---------- ---------- ---------------
  init \mem[0] ----xxxx
  init \mem[1] ----xxxx
  init \mem[2] ----xxxx
  init \mem[3] ----xxxx
  init \s1 ----xx
  init \s2 ----xx
  init \y ----xxxx
```

```
---- -------------------- ---------- ---------- ---------------
   1 \d 0 0 0000
   1 \y ----xxxx
---- -------------------- ---------- ---------- ---------------
   2 \d 1 1 0001
   2 \y ----xxxx
---- -------------------- ---------- ---------- ---------------
   3 \d 2 2 0010
   3 \y 0 0 0000
---- -------------------- ---------- ---------- ---------------
   4 \d 3 3 0011
   4 \y 1 1 0001
---- -------------------- ---------- ---------- ---------------
   5 \d ----001x
   5 \y 2 2 0010
---- -------------------- ---------- ---------- ---------------
   6 \d ----xxxx
   6 \y 3 3 0011
```

It is not surprising that the solution sets `d = 0` in the first step, as this is the only way of setting the `s1` and
`s2` registers to a known value. The input values for the other steps are a bit harder to work out manually,
but the SAT solver finds the correct solution in an instant.
There is much more to write about the `sat` command. For example, there is a set of options that can be
used to performs sequential proofs using temporal induction [EenSorensson03]. The command `help sat` can
be used to print a list of all options with short descriptions of their functions.

### 3.2.4 Symbolic model checking (p.132)

**Note:**
While it is possible to perform model checking directly in Yosys, it is highly recommended to use SBY
or EQY for formal hardware verification.
Symbolic Model Checking (SMC) is used to formally prove that a circuit has (or has not) a given property.
One application is Formal Equivalence Checking: Proving that two circuits are identical. For example this
is a very useful feature when debugging custom passes in Yosys.
Other applications include checking if a module conforms to interface standards.
The `sat` command in Yosys can be used to perform Symbolic Model Checking.

#### General Advice (p.132)

When running symbolic model checking from within yosys, there are a few things to keep in mind.
1. Add `async2sync; chformal -lower` (or replace `async2sync` with `clk2fflogic`) after running hier-
archy. `async2sync` does what it’s name suggests and synchronizes asynchronous cells. That trans-
formation should be used when the async signals are actually synchronized to a clock. `clk2fflogic`
should be used if the assertions are on multiple different clocks. `chformal -lower` transforms `$check`
cells into the appropriate `$assert` or `$cover` cells.
2. Some frontends such as `read_slang` have different semantics regarding how they handle undriven bits.
To canonicalize them you may want to run `setundef -undriven -anyseq`. This replaces all wires
that are undriven or explicitly set as X with `$anyseq` cells.
These are transformations that SBY and EQY performs for you so are only needed if you are not using
them. Another solution is to use SBY with the none engine and use the generated model file manually.

#### prep -formal (p.133)

The `prep` command provides an experimental `-formal` flag to replace most manual preparation scripts of this
kind. Use `prep -formal -top <top>` which runs `async2sync` by default. Use `prep -formal multiclock`
`-top <top>` to run `clk2fflogic` instead when designs use multiple clocks. Add `memmap` to run `memory_map`
`-formal`, which maps memory to registers and address logic.

#### Checking techmap (p.133)

Let’s take a look at an example included in the Yosys code base under `docs/source/code_examples/`
`synth_flow`:
Listing 3.62: `techmap_01_map.v`
```verilog
module \$add (A, B, Y);
parameter A_SIGNED= 0;
parameter B_SIGNED= 0;
parameter A_WIDTH= 1;
parameter B_WIDTH= 1;
parameter Y_WIDTH= 1;
input [A_WIDTH -1: 0 ] A;
input [B_WIDTH -1: 0 ] B;
output [Y_WIDTH -1: 0 ] Y;
generate
  if ((A_WIDTH == 32) && (B_WIDTH == 32 ))
    begin
      wire [16: 0 ] S1= A[15: 0] + B[15: 0 ];
      wire [15: 0 ] S2= A[31: 16] + B[31: 16] + S1[16 ];
      assign Y= {S2[15: 0 ], S1[15: 0 ]};
    end
  else
    wire _TECHMAP_FAIL_= 1;
endgenerate
endmodule
```

Listing 3.63: `techmap_01.v`
```verilog
module test(input [31: 0 ] a, b,
            output [31: 0 ] y);
assign y= a + b;
endmodule
```

Listing 3.64: `techmap_01.ys`
```
read_verilog techmap_01.v
hierarchy -check -top test
techmap -map techmap_01_map.v ;;
```

To see if it is correct we can use the following code:
```
# read test design
read_verilog techmap_01.v
hierarchy -top test
# create two version of the design: test_orig and test_mapped
copy test test_orig
rename test test_mapped
# apply the techmap only to test_mapped
techmap -map techmap_01_map.v test_mapped
# create a miter circuit to test equivalence
miter -equiv -make_assert -make_outputs test_orig test_mapped miter
flatten miter
# run equivalence check
sat -verify -prove-asserts -show-inputs -show-outputs miter
```

Result:
```
Solving problem with 945 variables and 2505 clauses..
SAT proof finished - no model found: SUCCESS!
```


#### AXI4 Stream Master (p.134)

The code used in this section is included in the Yosys code base under `docs/source/code_examples/axis`.
The following AXI4 Stream Master has a bug. But the bug is not exposed if the slave keeps `tready` asserted
all the time. (Something a test bench might do.)
Symbolic Model Checking can be used to expose the bug and find a sequence of values for `tready` that yield
the incorrect behavior.
Listing 3.65: `axis_master.v`
```verilog
module axis_master(aclk, aresetn, tvalid, tready, tdata);
    input aclk, aresetn, tready;
    output reg tvalid;
    output reg [7: 0 ] tdata;
    reg [31: 0 ] state;
    always @(posedge aclk) begin
        if (! aresetn) begin
            state <= 314159265;
            tvalid <= 0;
            tdata <= 'bx;
```

```
        end else begin
            if (tvalid && tready)
                    tvalid <= 0;
            if (! tvalid || ! tready) begin
            // ^- should not be inverted!
                state= state ^ state << 13;
                state= state ^ state >> 7;
                state= state ^ state << 17;
                if (state[9: 8] == 0) begin
                    tvalid <= 1;
                    tdata <= state;
                end
            end
        end
    end
endmodule
```

Listing 3.66: `axis_test.v`
```verilog
module axis_test(aclk, tready);
    input aclk, tready;
    wire aresetn, tvalid;
    wire [7: 0 ] tdata;
    integer counter= 0;
    reg aresetn= 0;
    axis_master uut (aclk, aresetn, tvalid, tready, tdata);
    always @(posedge aclk) begin
            if (aresetn && tready && tvalid) begin
            if (counter == 0 ) assert(tdata == 19 );
            if (counter == 1 ) assert(tdata == 99 );
            if (counter == 2 ) assert(tdata == 1 );
            if (counter == 3 ) assert(tdata == 244 );
            if (counter == 4 ) assert(tdata == 133 );
            if (counter == 5 ) assert(tdata == 209 );
            if (counter == 6 ) assert(tdata == 241 );
            if (counter == 7 ) assert(tdata == 137 );
            if (counter == 8 ) assert(tdata == 176 );
            if (counter == 9 ) assert(tdata == 6 );
            counter <= counter + 1;
        end
        aresetn <= 1;
    end
endmodule
```

Listing 3.67: `test.ys`
```
read_verilog -sv axis_master.v axis_test.v
hierarchy -top axis_test
async2sync
```

```
chformal -lower
proc; flatten ;;
sat -seq 50 -prove-asserts
```

Result with unmodified `axis_master.v`:
```
Solving problem with 159344 variables and 442126 clauses..
SAT proof finished - model found: FAIL!
```

Result with fixed `axis_master.v`:
```
Solving problem with 159144 variables and 441626 clauses..
SAT proof finished - no model found: SUCCESS!
```


#### Witness framework and per-property tracking (p.136)

When using AIGER-based formal verification flows (such as the `abc` engine in SBY), Yosys provides infras-
tructure for tracking individual formal properties through the verification pipeline.
The `rename -witness` pass assigns public names to all cells that participate in the witness framework:
- Witness signal cells: `$anyconst`, `$anyseq`, `$anyinit`, `$allconst`, `$allseq`
- Formal property cells: `$assert`, `$assume`, `$cover`, `$live`, `$fair`, `$check`
These public names allow downstream tools to refer to individual properties by their hierarchical path rather
than by anonymous internal identifiers.
The `write_aiger -ywmap` option generates a map file for conversion to and from Yosys witness traces,
and also allows for mapping AIGER bad-state properties and invariant constraints back to individual for-
mal properties by name. This enables features like per-property pass/fail reporting (e.g. `abc pdr` with
`--keep-going` mode).
The `write_smt2` backend similarly uses the public witness names when emitting SMT2 comments. Cells
whose `hdlname` attribute contains the `_witness_` marker are treated as having private names for comment
purposes, keeping solver output clean.

### 3.2.5 Dataflow tracking (p.136)

Yosys can be used to answer questions such as “can this signal affect this other signal?” via its dataflow
tracking support. For this, four special cells, `$get_tag`, `$set_tag`, `$overwrite_tag` and `$original_tag`
are inserted into the design (e.g. by a custom Yosys pass) and then the `dft_tag` is run, which converts these
cells into ordinary logic. Typically, one would then use SBY to prove assertions involving these cells.
Ordinarily in Yosys, the state of a bit is simply `0` or `1` (or one of the special values, `z` and `x`). During dataflow
tracking they are augmented with a set of tags. For example, the state of a bit could be `0` and the set of
tags `"KEY"` and `"OVERFLOW"`.
In addition to their usual operations on the logical bits, Yosys operations must now also process the status
of the tags. For this, tags are simply forwarded or propagated (i.e. copied) from inputs to outputs, according
to the following general rule:
A tag is forwarded from an input to an output if the input can affect the output, for that
particular state of all other inputs.
For example, XOR, AND and OR cells propagate tags as follows:
1. XOR simply forwards all tags from its inputs to its output, because inputs to XOR can always affect
the output.
2. AND forwards tags on a given input only if the other input is `1`. Because if one input is `0`, the other
input can never affect the output.
3. Similarly, OR forwards tags only if the other input is `0`.
There are two exceptions to this rule:
1. In general, propagation is only determined approximately. For example, unless the `dft_tag` code knows
about a cell, it simply assumes the worst-case behaviour that all inputs can affect all outputs. Further,
the code also does not consider that, when a signal affects multiple inputs of a cell, the resulting
simultaneous changes of the inputs can cancel each other out, for example `A ^ A` or `A ^ (B ^ A)` is
independent of `A`, but its tags would be propagated nonetheless.
2. If tag groups are used, the rules are modified (see below).
Because of this propagation behaviour, we can answer questions about what signals are affected by a certain
signal, by injecting a tag at that point in the circuit, and observing where the tag is visible.

#### Example use cases (p.137)

As an example use case, consider a cryptographic processor which is not supposed to expose its secret keys
to the outside world. We can tag all key bits with the `"KEY"` tag and use SBY to formally verify that no
external signal ever carries the `"KEY"` tag, meaning that key information is not visible to the outside. As
a caveat, we have to manually clear the `"KEY"` tag during cryptographic operations, as proving that the
cryptographic operations themselves do not leak key information is beyond the ability of Yosys. However
we can still easily detect, if e.g. an engineer forgot to remove debugging code that allows reading back key
data.
As a different use case, we can modify all adders in the design to set the `"OVERFLOW"` tag on their output
bits, if the addition overflowed, and then add asserts to all flip-flop inputs and output signals that they do
not carry the `"OVERFLOW"` tag, i.e. that the results of overflowed additions never affect system state. Note
that in this particular example we use the ability of tag insertion to be conditional on logic, in this case the
overflow condition of an adder.

#### Semantics of dataflow tracking cells (p.137)

`$set_tag` has inputs `A`, `SET`, `CLR`, an output `Y` and a string parameter `TAG`. The logic value of `A` and all tags
other than the one named by the `TAG` parameter are simply copied to `Y`. If `SET` is `1`, then the named tag is
added to `Y`. Otherwise, if `CLR` is `1`, then the named tag is removed. Otherwise, the tag is unchanged, i.e. it
is present in `Y` if it is present in `A`.
`$get_tag` has an input `A` and an output `Y` and a string parameter `TAG`. `$get_tag` inspects `A` for the presence
or absence of a tag of the given name and sets `Y` to `1` if the tag is present. The logical value of `A` is completely
ignored.
`$overwrite_tag` functions like `$set_tag`, but lacks the `Y` output. Instead of providing a modified version
of the input signal, it modifies the signal `A` “in-place”, i.e. if a signal is input to `$overwrite_tag`, that is
equivalent to interposing a `$set_tag` between its driver and all cells it is connected to. The main purpose of
`$overwrite_tag` is adding tags to signals produced within a module that cannot or should not be modified
itself.
`$original_tag` functions identically to `$get_tag`, but ignores `$overwrite_tag`, i.e. when converting the
`$overwrite_tag` to `$set_tag` as described above, it is equivalent to inserting the `$get_tag` before the
`$set_tag`.

#### Tag groups (p.138)

Tag groups are an advanced feature that modify the propagation rule discussed above. To use tag groups,
simply name tags according to the schema `"group:name"`. For example, `"key:0"`, `"key:a"`, `"key:b"` would
be three tags in the `"key"` group.
The propagation rule is then amended by
Inputs cannot block the propagation of each other’s tags for tags of the same group.
For example, an AND gate will propagate a given tag on one input, if the other input is either 1 or carries
a tag of the same group. So if one input is `0, "key:a"` and the other is `0, "key:b"` the result would be
`0, "key:a", "key:b"`, rather than simply `0`. Note that if we add an unrelated `"overflow"` tag to the first
input, it would still not be propagated.

## 3.3 Minimizing failing (or bugged) designs (p.138)

This document is a how-to guide for reducing problematic designs to the bare minimum needed for repro-
ducing the issue. This is a Yosys specific alternative to the Stack Overflow article: How to create a Minimal,
Reproducible Example, and is intended to help when there’s something wrong with your design, or with
Yosys itself.
**Note:**
This guide assumes a moderate degree of familiarity with Yosys and requires some amount of problem
solving ability.

### 3.3.1 Before you start (p.138)

The first (and often overlooked) step, is to check for and read any error messages or warnings. Passing the
`-q` flag when running Yosys will make it so that only warnings and error messages are written to the console.
Don’t just read the last message either, there may be warnings that indicate a problem before it happens.
While some things may only be regarded as warnings, such as multiple drivers for the same signal or logic
loops, these can cause problems in some synthesis flows but not others.
A Yosys error (one that starts with `ERROR:`) may give you a line number from your design, or the name of
the object causing issues. If so, you may already have enough information to resolve the problem, or at least
understand why it’s happening.
**Note:**
If you’re not already, try using the latest version from the Yosys GitHub. You may find that your issue
has already been fixed! And even if it isn’t, testing with two different versions is a good way to ensure
reproducibility.
Another thing to be aware of is that Yosys generally doesn’t perform rigorous checking of input designs to
ensure they are valid. This is especially true for the `read_verilog` frontend. It is instead recommended
that you try load it with iverilog or verilator first, as an invalid design can often lead to unexpected issues.
If you’re using a custom synthesis script, try take a bit of time to figure out which command is failing.
Calling `echo on` at the start of your script will `echo` each command executed; the last echo before the error
should then be where the error has come from. Check the help message for the failing command; does it
indicate limited support, or mention some other command that needs to be run first? You can also try to
call `check` and/or `hierarchy -check` before the failure to see if they report and errors or warnings.

### 3.3.2 Minimizing RTLIL designs with bugpoint (p.139)

Yosys provides the `bugpoint` command for reducing a failing design to the smallest portion of that design
which still results in failure. While initially developed for Yosys crashes, `bugpoint` can also be used for
designs that lead to non-fatal errors, or even failures in other tools that use the output of a Yosys script.
**Note:**
Make sure to back up your code (design source and yosys script(s)) before making any modifications.
Even if the code itself isn’t important, this can help avoid “losing” the error while trying to debug it.

#### Can I use bugpoint? (p.139)

The first thing to be aware of is that `bugpoint` is not available in every build of Yosys. Because the
command works by invoking external processes, it requires that Yosys can spawn executables. Notably this
means `bugpoint` is not able to be used in WebAssembly builds such as that available via YoWASP. The
easiest way to check your build of Yosys is by running `yosys -h bugpoint`. If Yosys displays the help text
for `bugpoint` then it is available for use.
Listing 3.68: `bugpoint` is unavailable
```
$yosys -h bugpoint
-- Running command `help bugpoint' --
No such command or cell type: bugpoint
```

Next you need to separate loading the design from the failure point; you should be aiming to reproduce the
failure by running `yosys -s <load.ys> -s <failure.ys>`. If the failure occurs while loading the design,
such as during `read_verilog` you will instead have to minimize the input design yourself. Check out the
instructions for Minimizing Verilog designs below.
**Note:**
You should also be able to run the two scripts separately, calling first `yosys -s <load.ys> -p`
`'write_rtlil design.il'` and then `yosys -s <failure.ys> design.il`. If this doesn’t work then
it may mean that the failure isn’t reproducible from RTLIL and `bugpoint` won’t work either.
When we talk about failure points here, it doesn’t just mean crashes or errors in Yosys. The `<failure.ys>`
script can also be a user-defined failure such as the `select` command with one of the `-assert-*` options;
an example where this might be useful is when a pass is supposed to remove a certain kind of cell, but there
is some edge case where the cell is not removed. Another use-case would be minimizing a design which fails
with the `equiv_opt` command, suggesting that the optimization in question alters the circuit in some way.
It is even possible to use `bugpoint` with failures external to Yosys, by making use of the `exec` command
in `<failure.ys>`. This is especially useful when Yosys is outputting an invalid design, or when some other
tool is incompatible with the design. Be sure to use the `exec -expect-*` options so that the pass/fail can
be detected correctly. Multiple calls to `exec` can be made, or even entire shell scripts:
```
exec -expect-return 1 --bash < script.sh >
```

Our final failure we can use with `bugpoint` is one returned by a wrapper process, such as `valgrind` or
`timeout`. In this case you will be calling something like `<wrapper> yosys -s <failure.ys> design.il`.
Here, Yosys is run under a wrapper process which checks for some failure state, like a memory leak or
excessive runtime.

#### How do I use bugpoint? (p.140)

At this point you should have:
1. either an RTLIL file containing the design to minimize (referred to here as `design.il`), or a Yosys
script, `<load.ys>`, which loads it; and
2. a Yosys script, `<failure.ys>`, which produces the failure and returns a non-zero return status.
Now call `yosys -qq -s <failure.ys> design.il` and take note of the error(s) that get printed. A template
script, `<bugpoint.ys>`, is provided here which you can use. Make sure to configure it with the correct
filenames and use only one of the methods to load the design. Fill in the `-grep` option with the error
message printed just before. If you are using a wrapper process for your failure state, add the `-runner`
`"<wrapper>"` option to the `bugpoint` call.
Listing 3.69: `<bugpoint.ys>` template script
```
# Load design
read_rtlil design.il
## OR
script < load.ys >
# Call bugpoint with failure
bugpoint -script < failure.ys > -grep "<string>"
# Save minimized design
write_rtlil min.il
```

The `-grep` option is used to search the log file generated by the Yosys under test. If the error message is
generated by something else, such as a wrapper process or compiler sanitizer, then you should instead use
`-err_grep`. For an OS error, like a SEGFAULT, you can also use `-expect-return` to check the error code
returned.
**Note:**
Checking the error message or return status is optional, but highly recommended. `bugpoint` can quite
easily introduce bugs by creating malformed designs that commands were not intended to handle. By
having some way to check the error, `bugpoint` can ensure that it is the right error being reproduced.
This is even more important when `<failure.ys>` contains more than one command.
By default, `bugpoint` is able to remove any part of the design. In order to keep certain parts, for instance
because you already know they are related to the failure, you can use the `bugpoint_keep` attribute. This
can be done with `(* bugpoint_keep *)` in Verilog, `attribute \bugpoint_keep 1` in RTLIL, or `setattr`
`-set bugpoint_keep 1 [selection]` from a Yosys script. It is also possible to limit `bugpoint` to only
removing certain kinds of objects, such as only removing entire modules or cells (instances of modules). For
more about the options available, check `help bugpoint` or bugpoint - minimize testcases.
In some situations, it may also be helpful to use `setenv` before `bugpoint` to set environment variables for
the spawned processes. An example of this is `setenv UBSAN_OPTIONS halt_on_error=1` for where you are
trying to raise an error on undefined behaviour but only want the child process to halt on error.
**Note:**
Using `setenv` in this way may or may not affect the current process. For instance the `UBSAN_OPTIONS`
`halt_on_error` here only affects child processes, as does the Yosys environment variable `ABC` because
they are only read on start-up. While others, such as `YOSYS_NOVERIFIC` and `HOME`, are evaluated each
time they are used.
Once you have finished configuration, you can now run `yosys <bugpoint.ys>`. The first thing `bugpoint`
will do is test the input design fails. If it doesn’t, make sure you are using the right `yosys` executable;
unless the `-yosys` option is provided, it will use whatever the shell defaults to, not the current `yosys`. If you
are using the `-runner` option, try replacing the `bugpoint` command with `write_rtlil test.il` and then
on a new line, `!<wrapper> yosys -s <failure.ys> test.il` to check it works as expected and returns a
non-zero status.
**See also:**
For more on script parsing and the use of `!`, check out Script parsing.
Depending on the size of your design, and the length of your `<failure.ys>`, `bugpoint` may take some time;
remember, it will run `yosys -s <failure.ys>` on each iteration of the design. The bigger the design, the
more iterations. The longer the `<failure.ys>`, the longer each iteration will take. As the design shrinks and
`bugpoint` converges, each iteration should take less and less time. Once all simplifications are exhausted
and there are no more objects that can be removed, the script will continue and the minimized design can
be saved.

#### What do I do with the minimized design? (p.141)

First off, check the minimized design still fails. This is especially important if you’re not using `write_rtlil`
to output the minimized design. For example, if you ran example bugpoint minimizer below, then calling
`yosys -s <failure.ys> min.v` should still fail in the same way.
Listing 3.70: example `bugpoint` minimizer
```
read_verilog design.v
bugpoint -script < failure.ys >
write_verilog min.v
```

The `write_rtlil` command is generally more reliable, since `bugpoint` will have run that exact code through
the failing script. Other `write_*` commands convert from the RTLIL and then back again during the `read_*`
which can result in differences which mean the design no longer fails.
**Note:**
Simply calling Yosys with the output of `write_*`, as in `yosys -s <failure.ys> min.v`, does not guar-
antee that the corresponding `read_*` will be used. For more about this, refer to Loading a design, or
load the design explicitly with `yosys -p 'read_verilog min.v' -s <failure.ys>`.
Once you’ve verified the failure still happens, check out Identifying issues for more on what to do next.

### 3.3.3 Minimizing Verilog designs (p.141)

**See also:**
This section is not specific to Yosys, so feel free to use another guide such as Stack Overflow’s How to
create a Minimal, Reproducible Example.
Be sure to check any errors or warnings for messages that might identify source lines or object names that
might be causing the failure, and back up your source code before modifying it. If you have multiple source
files, you should start by reducing them down to a single file. If a specific file is failing to read, try removing
everything else and just focus on that one. If your source uses the `include` directive, replace it with the
contents of the file referenced.
Unlike RTLIL designs where we can use `bugpoint`, Yosys does not provide any tools for minimizing Verilog
designs. Instead, you should use an external tool like C-Reduce (with the `--not-c` flag) or sv-bugpoint.

#### C-Reduce (p.142)

As a very brief overview for using C-Reduce, you want your failing source design (`test.v`), and some shell
script which checks for the error being investigated (`test.sh`). Below is an Example test.sh for C-Reduce
which uses `logger` and the `-expect error "<string>" 1` option to perform a similar role to `bugpoint`
`-grep`, along with `verilator` to lint the code and make sure it is still valid.
Listing 3.71: Example test.sh for C-Reduce
```
#!/usr/bin/env bash
verilator --lint-only test.v && /
yosys -p 'logger -expect error "unsupported" 1; read_verilog test.v'
```

Listing 3.72: input test.v
```verilog
module top(input clk, a, b, c, output x, y, z);
   always @(posedge clk) begin
      if (a == 1'b1)
         $stop;
   end
   assign x= a;
   assign y= a ^ b;
   assign z= c;
endmodule
```

In this example `read_verilog test.v` is giving an error message that contains the string “unsupported”
because the `$stop` system task is only supported in `initial` blocks. By calling `creduce ./test.sh test.v`
`--not-c` we can minimize the design to just the failing code, while still being valid Verilog.
Listing 3.73: output test.v
```verilog
module a;
always begin $stop;
end endmodule
```


#### sv-bugpoint (p.142)

sv-bugpoint works quite similarly to C-Reduce, except it requires an output directory to be provided and the
check script needs to accept the target file as an input argument: `sv-bugpoint outDir/ test.sh test.v`
Listing 3.74: Example test.sh for sv-bugpoint
```
#!/usr/bin/env bash
verilator --lint-only $1 && /
yosys -p "logger -expect error \"unsupported\" 1; read_verilog $1 "
```

Notice that the commands for `yosys -p` are now in double quotes (`"`), and the quotes around the error string
are escaped (`\"`). This is necessary for the `$1` argument subsitution to work correctly.

#### Doing it manually (p.143)

If for some reason you are unable to use a tool to minimize your code, you can still do it manually. But it
can be a time consuming process and requires a lot of iteration. At any point in the process, you can check
for anything that is unused or totally disconnected (ports, wires, etc) and remove them. If a specific module
is causing the problem, try to set that as the top module instead. Any parameters should have their default
values changed to match the failing usage.
As a rule of thumb, try to split things roughly in half at each step; similar to a “binary search”. If you have
10 cells (instances of modules) in your top module, and have no idea what is causing the issue, split them
into two groups of 5 cells. For each group of cells, try remove them and see if the failure still happens. If
the error still occurs with the first group removed, but disappears when the second group is removed, then
the first group can be safely removed. If a module has no more instances, remove it entirely. Repeat this for
each remaining group of cells until each group only has 1 cell in it and no more cells can be removed without
making the error disappear. You can also repeat this for each module still in your design.
After minimizing the number of cells, do the same for the process blocks in your top module. And again
for any generate blocks and combinational blocks. Remember to check for any ports or signals which are no
longer used and remove those too. Any signals which are written but never read can also be removed.
**Note:**
Depending on where the design is failing, there are some commands which may help in identifying unused
objects in the design. `hierarchy` will identify which modules are used and which are not, but check for
`$paramod` modules before removing unused ones. `debug clean` will list all unused wires in each module,
as well as unused cells which were automatically generated (giving the line number of the source that
generated them). Adding the `-purge` flag will also include named wires that would normally be ignored
by `clean`. Though when there are large numbers of unused wires it is often easier to just delete sections
of the code and see what happens.
Next, try to remove or reduce assignments (`a = b`) and operations (`a + b`). A good place to start is by
checking for any wires/registers which are read but never written. Try removing the signal declaration and
replacing references to it with`'0` or`'x`. Do this with any constants too. Try to replace strings with numeric
values, and wide signals with smaller ones, then see if the error persists.
Check if there are any operations that you can simplify, like replacing `a & '0` with`'0`. If you have enable
or reset logic, try removing it and see if the error still occurs. Try reducing `if .. else` and `case` blocks to
a single case. Even if that doesn’t work, you may still be able to remove some paths; start with cases that
appear to be unreachable and go from there.
**Note:**
When sharing code on the Yosys GitHub, please try to keep things in English. Declarations and strings
should stick to the letters a-z and numbers 0-9, unless the error is arising because of the names/characters
used.

### 3.3.4 Identifying issues (p.144)

When identifying issues, it is quite useful to understand the conditions under which the issue is occurring.
While there are occasionally bugs that affect a significant number of designs, Yosys changes are tested on a
variety of designs and operating systems which typically catch any such issues before they make it into the
main branch. So what is is it about your situation that makes it unusual?
**Note:**
If you have access to a different platform you could also check if your issue is reproducible there. Some
issues may be specific to the platform or build of Yosys.
Try to match the minimized design back to its original context. Could you achieve the same thing a different
way, and if so, does this other method have the same issue? Try to change the design in small ways and see
what happens; while `bugpoint` can reduce and simplify a design, it doesn’t change much. What happens if
you change operators, for example a left shift (or `$shl`) to a right shift (or `$shr`)? Try to see if the issue is
tied to specific parameters, widths, or values.
Search the existing issues and see if someone has already made a bug report. This is where changing the
design and finding the limits of what causes the failure really comes in handy. If you’re more familiar with
how the problem can arise, you may be able to find a related issue more easily. If an issue already exists for
one case of the problem but you’ve found other cases, you can comment on the issue and help get it solved.
If there are no existing or related issues already, then check out the steps for Reporting bugs.
**Warning:**
If you are using a fuzzer to find bugs, follow the instructions for Identifying the root cause of bugs. Do
not open more than one fuzzer generated issue at a time if you can not identify the root cause. If you
are found to be doing this, your issues may be closed without further investigation.

## 3.4 Notes on Verilog support in Yosys (p.144)


### 3.4.1 Unsupported Verilog-2005 Features (p.144)

The following Verilog-2005 features are not supported by Yosys and there are currently no plans to add
support for them:
- Non-synthesizable language features as defined in IEC 62142(E):2005 / IEEE Std. 1364.1(E):2002
- The `tri`, `triand` and `trior` net types
- The `config` and `disable` keywords and library map files

### 3.4.2 Verilog Attributes and non-standard features (p.144)

- The `full_case` attribute on case statements is supported (also the non-standard `// synopsys`
`full_case` directive)
- The `parallel_case` attribute on case statements is supported (also the non-standard `// synopsys`
`parallel_case` directive)
- The `// synopsys translate_off` and `// synopsys translate_on` directives are also supported (but
the use of  ifdef .. `endif ` is strongly recommended instead).
- The `nomem2reg` attribute on modules or arrays prohibits the automatic early conversion of arrays to
separate registers. This is potentially dangerous. Usually the front-end has good reasons for converting
an array to a list of registers. Prohibiting this step will likely result in incorrect synthesis results.
- The `mem2reg` attribute on modules or arrays forces the early conversion of arrays to separate registers.
- The `nomeminit` attribute on modules or arrays prohibits the creation of initialized memories. This
effectively puts `mem2reg` on all memories that are written to in an `initial` block and are not ROMs.
- The `no_rw_check` attribute on registers indicates that inferred memories can have undefined behavior
when read and write target the same address. See the chapter on memory handling.
- The `nolatches` attribute on modules or always-blocks prohibits the generation of logic-loops for latches.
Instead all not explicitly assigned values default to x-bits. This does not affect clocked storage elements
such as flip-flops.
- The `nosync` attribute on registers prohibits the generation of a storage element. The register itself
will always have all bits set to ‘x’ (undefined). The variable may only be used as blocking assigned
temporary variable within an always block. This is mostly used internally by Yosys to synthesize
Verilog functions and access arrays.
- The `nowrshmsk` attribute on a register prohibits the generation of shift-and-mask type circuits for
writing to bit slices of that register.
- The `onehot` attribute on wires mark them as one-hot state register. This is used for example for
memory port sharing and set by the fsm_map pass.
- The `blackbox` attribute on modules is used to mark empty stub modules that have the same ports
as the real thing but do not contain information on the internal configuration. This modules are only
used by the synthesis passes to identify input and output ports of cells. The Verilog backend also
does not output blackbox modules on default. `read_verilog`, unless called with `-noblackbox` will
automatically set the blackbox attribute on any empty module it reads.
- The `noblackbox` attribute set on an empty module prevents `read_verilog` from automatically setting
the blackbox attribute on the module.
- The `whitebox` attribute on modules triggers the same behavior as `blackbox`, but is for whitebox
modules, i.e. library modules that contain a behavioral model of the cell type.
- The `lib_whitebox` attribute overwrites `whitebox` when `read_verilog` is run in `-lib` mode. Otherwise
it’s automatically removed.
- The `dynports` attribute is used by the Verilog front-end to mark modules that have ports with a width
that depends on a parameter.
- The `hdlname` attribute is used by some passes to document the original (HDL) name of a module when
renaming a module. It should contain a single name, or, when describing a hierarchical name in a
flattened design, multiple names separated by a single space character.
- The `keep` attribute on cells and wires is used to mark objects that should never be removed by the
optimizer. This is used for example for cells that have hidden connections that are not part of the
netlist, such as IO pads. Setting the `keep` attribute on a module has the same effect as setting it on
all instances of the module.
- The `keep_hierarchy` attribute on cells and modules keeps the `flatten` command from flattening the
indicated cells and modules.
- The `gate_cost_equivalent` attribute on a module can be used to specify the estimated cost of the
module as a number of basic gate instances. See the help message of command `keep_hierarchy` which
interprets this attribute.
- The `init` attribute on wires is set by the frontend when a register is initialized “FPGA-style” with
`reg foo = val`. It can be used during synthesis to add the necessary reset logic.
- The `top` attribute on a module marks this module as the top of the design hierarchy. The `hierarchy`
command sets this attribute when called with `-top`. Other commands, such as `flatten` and various
backends use this attribute to determine the top module.
- The `src` attribute is set on cells and wires created by to the string `<hdl-file-name>:<line-number>`
by the HDL front-end and is then carried through the synthesis. When entities are combined, a new
|-separated string is created that contains all the strings from the original entities.
- The `defaultvalue` attribute is used to store default values for module inputs. The attribute is attached
to the input wire by the HDL front-end when the input is declared with a default value.
- The `parameter` and `localparam` attributes are used to mark wires that represent module parameters
or localparams (when the HDL front-end is run in `-pwires` mode).
- Wires marked with the `hierconn` attribute are connected to wires with the same name (format
`cell_name.identifier`) when they are imported from sub-modules by `flatten`.
- The `clkbuf_driver` attribute can be set on an output port of a blackbox module to mark it as a clock
buffer output, and thus prevent `clkbufmap` from inserting another clock buffer on a net driven by such
output.
- The `clkbuf_sink` attribute can be set on an input port of a module to request clock buffer insertion
by the `clkbufmap` pass.
- The `clkbuf_inv` attribute can be set on an output port of a module with the value set to the name
of an input port of that module. When the `clkbufmap` would otherwise insert a clock buffer on this
output, it will instead try inserting the clock buffer on the input port (this is used to implement clock
inverter cells that clock buffer insertion will “see through”).
- The `clkbuf_inhibit` is the default attribute to set on a wire to prevent automatic clock buffer insertion
by `clkbufmap`. This behaviour can be overridden by providing a custom selection to `clkbufmap`.
- The `invertible_pin` attribute can be set on a port to mark it as invertible via a cell parameter. The
name of the inversion parameter is specified as the value of this attribute. The value of the inversion
parameter must be of the same width as the port, with 1 indicating an inverted bit and 0 indicating a
non-inverted bit.
- The `iopad_external_pin` attribute on a blackbox module’s port marks it as the external-facing pin
of an I/O pad, and prevents `iopadmap` from inserting another pad cell on it.
- The module attribute `abc9_lut` is an integer attribute indicating to `abc9` that this module describes
a LUT with an area cost of this value, and propagation delays described using `specify` statements.
- The module attribute `abc9_box` is a boolean specifying a black/white-box definition, with propagation
delays described using `specify` statements, for use by `abc9`.
- The port attribute `abc9_carry` marks the carry-in (if an input port) and carry-out (if output port) ports
of a box. This information is necessary for `abc9` to preserve the integrity of carry-chains. Specifying
this attribute onto a bus port will affect only its most significant bit.
- The module attribute `abc9_flop` is a boolean marking the module as a flip-flop. This allows `abc9` to
analyse its contents in order to perform sequential synthesis.
- The frontend sets attributes `always_comb`, `always_latch` and `always_ff` on processes derived from
SystemVerilog style always blocks according to the type of the always. These are checked for correctness
in `proc_dlatch`. Latches inferred from `always_latch` processes are exempt from the `proc -latches`
`<info|warn|error>` reporting policy, and the generated latch cells carry the `always_latch` attribute,
which also exempts them from `check -nolatches`.
- The cell attribute `wildcard_port_conns` represents wildcard port connections (SystemVerilog`.*`).
These are resolved to concrete connections to matching wires in `hierarchy`.
- In addition to the `(* ... *)` attribute syntax, Yosys supports the non-standard `{* ... *}` attribute
syntax to set default attributes for everything that comes after the `{* ... *}` statement. (Reset by
adding an empty `{* *}` statement.)
- In module parameter and port declarations, and cell port and parameter lists, a trailing comma is
ignored. This simplifies writing Verilog code generators a bit in some cases.
- Modules can be declared with `module mod_name(...);` (with three dots instead of a list of module
ports). With this syntax it is sufficient to simply declare a module port as ‘input’ or ‘output’ in the
module body.
- When defining a macro with \`define, all text between triple double quotes is interpreted as macro
body, even if it contains unescaped newlines. The triple double quotes are removed from the macro
body. For example:
```
`define MY_MACRO(a, b) """
   assign a= 23;
   assign b= 42;
"""
```

- The attribute `via_celltype` can be used to implement a Verilog task or function by instantiating the
specified cell type. The value is the name of the cell type to use. For functions the name of the output
port can be specified by appending it to the cell type separated by a whitespace. The body of the task
or function is unused in this case and can be used to specify a behavioral model of the cell type for
simulation. For example:
```
module my_add3(A, B, C, Y);
  parameter WIDTH= 8;
  input [WIDTH -1: 0 ] A, B, C;
  output [WIDTH -1: 0 ] Y;
  ...
endmodule
module top;
  ...
  (* via_celltype= "my_add3 Y" *)
  (* via_celltype_defparam_WIDTH= 32 *)
  function [31: 0 ] add3;
    input [31: 0 ] A, B, C;
    begin
      add3= A + B + C;
    end
  endfunction
  ...
endmodule
```

- The `wiretype` attribute is added by the verilog parser for wires of a typedef’d type to indicate the
type identifier.
- Various `enum_value_{value}` attributes are added to wires of an enumerated type to give a map of
possible enum items to their values.
- The `enum_base_type` attribute is added to enum items to indicate which enum they belong to (enums
– anonymous and otherwise – are automatically named with an auto-incrementing counter). Note that
enums are currently not strongly typed.
- A limited subset of DPI-C functions is supported. The plugin mechanism (see `help plugin`) can
be used to load .so files with implementations of DPI-C routines. As a non-standard extension it is
possible to specify a plugin alias using the `<alias>:` syntax. For example:
```
module dpitest;
  import "DPI-C" function foo: round= real my_round (real );
  parameter real r= my_round(12.345 );
endmodule
$ yosys -p 'plugin -a foo -i /lib/libm.so; read_verilog dpitest.v'
```

- Sized constants (the syntax `<size>'s?[bodh]<value>`) support constant expressions as `<size>`. If
the expression is not a simple identifier, it must be put in parentheses. Examples: `WIDTH'd42`,
```
(4+2)'b101010
```

- The system tasks `$finish`, `$stop` and `$display` are supported in initial blocks in an unconditional
context (only if/case statements on expressions over parameters and constant values are allowed). The
intended use for this is synthesis-time DRC.
- There is limited support for converting `specify`.. `endspecify` statements to special `$specify2`,
`$specify3`, and `$specrule` cells, for use in blackboxes and whiteboxes. Use `read_verilog -specify`
to enable this functionality. (By default these blocks are ignored.)
- The `reprocess_after` internal attribute is used by the Verilog frontend to mark cells with bindings
which might depend on the specified instantiated module. Modules with such cells will be reprocessed
during the `hierarchy` pass once the referenced module definition(s) become available.
- The `smtlib2_module` attribute can be set on a blackbox module to specify a formal model directly
using SMT-LIB 2. For such a module, the `smtlib2_comb_expr` attribute can be used on output ports
to define their value using an SMT-LIB 2 expression. For example:
```
(* blackbox *)
(* smtlib2_module *)
module submod(a, b);
  input [7: 0 ] a;
  (* smtlib2_comb_expr= "(bvnot a)" *)
  output [7: 0 ] b;
endmodule
```


### 3.4.3 Non-standard or SystemVerilog features for formal verification (p.148)

- Support for `assert`, `assume`, `restrict`, and `cover` is enabled when `read_verilog` is called with
`-formal`.
- The system task `$initstate` evaluates to 1 in the initial state and to 0 otherwise.
- The system function `$anyconst` evaluates to any constant value. This is equivalent to declaring a reg
as `rand const`, but also works outside of checkers. (Yosys also supports `rand const` outside checkers.)
- The system function `$anyseq` evaluates to any value, possibly a different value in each cycle. This is
equivalent to declaring a reg as `rand`, but also works outside of checkers. (Yosys also supports `rand`
variables outside checkers.)
- The system functions `$allconst` and `$allseq` can be used to construct formal exist-forall problems.
Assumptions only hold if the trace satisfies the assumption for all `$allconst/$allseq` values. For
assertions and cover statements it is sufficient if just one `$allconst/$allseq` value triggers the property
(similar to `$anyconst/$anyseq`).
- Wires/registers declared using the `anyconst/anyseq/allconst/allseq` attribute (for example `(*`
`anyconst *) reg [7:0] foobar;`) will behave as if driven by a `$anyconst/$anyseq/$allconst/`
`$allseq` function.
- The SystemVerilog tasks `$past`, `$stable`, `$rose` and `$fell` are supported in any clocked block.
- The syntax `@($global_clock)` can be used to create FFs that have no explicit clock input (`$ff`
cells). The same can be achieved by using `@(posedge <netname>)` or `@(negedge <netname>)` when
`<netname>` is marked with the `(* gclk *)` Verilog attribute.

### 3.4.4 Supported features from SystemVerilog (p.149)

When `read_verilog` is called with `-sv`, it accepts some language features from SystemVerilog:
- The `assert` statement from SystemVerilog is supported in its most basic form. In module context:
`assert property (<expression>);` and within an always block: `assert(<expression>);`. It is
transformed to an `$assert` cell.
- The `assume`, `restrict`, and `cover` statements from SystemVerilog are also supported. The same
limitations as with the `assert` statement apply.
- The keywords `always_comb`, `always_ff` and `always_latch`, `logic` and `bit` are supported.
- Declaring free variables with `rand` and `rand const` is supported.
- Checkers without a port list that do not need to be instantiated (but instead behave like a named
block) are supported.
- SystemVerilog packages are supported. Once a SystemVerilog file is read into a design with
`read_verilog`, all its packages are available to SystemVerilog files being read into the same design
afterwards.
– nested packages are currently not supported (i.e. calling `import` inside a `package`.. `endpackage`
block)
- typedefs are supported (including inside packages)
– type casts are currently not supported
- enums are supported (including inside packages)
– but are currently not strongly typed
- packed structs and unions are supported
– arrays of packed structs/unions are currently not supported
– structure literals are currently not supported
- multidimensional arrays are supported
– array assignment of unpacked arrays is currently not supported
– array literals are currently not supported
- SystemVerilog interfaces (SVIs), including modports for specifying whether ports are inputs or outputs,
are partially supported.
– interfaces must be provided as named arguments, not positional arguments. i.e. `foo bar(.`
`intf(intf0), .x(x));` is supported but `foo bar(intf0, x);` is not.
- Assignments within expressions are supported.
- The `unique`, `unique0`, and `priority` SystemVerilog keywords are supported on `if` and `case` con-
ditionals. (The Verilog frontend will process conditionals using these keywords by annotating their
representation with the appropriate `full_case` and/or `parallel_case` attributes, which are described
above.)
- SystemVerilog string literals are supported (triple-quoted strings and escape sequences such as line
continuations and hex escapes).

## 3.5 Scripting with Pyosys (p.150)

Pyosys is a limited subset of the Yosys C++ API (aka “libyosys”) made available using the Python pro-
gramming language.
Like`.ys` and`.tcl` scripts, Pyosys provides an interface to write Yosys scripts in the Python programming
language, giving you the benefits of a type system, control flow, object-oriented programming, and more;
especially that the other options lack a type system and control flow/OOP in Tcl is limited.
Though unlike these two, Pyosys goes a bit further, allowing you to use the Yosys API to implement advanced
functionality that would otherwise require custom passes written in C++.
**Note:**
It is recommended to install `uv` for managing python environments:
```
curl -LsSf https://astral.sh/uv/install.sh | sh
```


### 3.5.1 Getting Pyosys (p.150)

Pyosys supports CPython 3.8 or higher. You can access Pyosys using one of two methods:
1. Compiling Yosys with the CMake flag `-DYOSYS_WITH_PYTHON=ON`
This adds the flag `-y` to the Yosys binary, which allows you to execute Python scripts using an
interpreter embedded in Yosys itself:
```
yosys -y ./my_pyosys_script.py
```

Do note this requires some build-time dependencies to be available to Python, namely, `pybind11` and
`cxxheaderparser`. `uv` may be used to create an ephemeral environment with the correct versions of
the tools installed if the current python environment doesn’t provide them.
2. Installing the Pyosys wheels
On macOS and GNU/Linux you can install pre-built wheels of Yosys using `pip`:
```
python3 -m pip install pyosys
```

Which then allows you to run your scripts as follows:
```
python3 ./my_pyosys_script.py
```


### 3.5.2 Scripting and Database Inspection (p.150)

To start with, you have to import libyosys as follows:
```
from pyosys import libyosys
```

As a reminder, Python allows you to alias imported modules and objects, so this import may be preferable
for terseness:
```
from pyosys import libyosys as ys
```

Now, scripting is actually quite similar to`.ys` and`.tcl` script in that you can provide mostly text commands.
Albeit, you can construct your scripts to use Python’s amenities like conditional execution, loops, and
functions:
```
do_flatten= True
ys.run_pass("read_verilog tests/simple/fiedler-cooley.v")
ys.run_pass("hierarchy -check -auto-top")
if do_flatten:
   ys.run_pass("flatten")
```

. . . but this does not strictly provide anything that Tcl scripts do not provide you with. The real power
of using Pyosys comes from the fact you can manually instantiate, manage, and interact with the design
database.
As an example, here is the same script with a manually instantiated design.
```
design= ys.Design()
ys.run_pass("read_verilog tests/simple/fiedler-cooley.v" , design)
ys.run_pass("hierarchy -check -auto-top" , design)
```

What’s new here is that you can manually inspect the design’s database. This gives you access to a huge
chunk of the design database API as declared in the `kernel/rtlil.h` header.
For example, here’s how to list the input and output ports of the top module of your design:
```
top_module= design.top_module()
for id , wire in top_module.wires_.items():
        if not wire.port_input and not wire.port_output:
                continue
        description= "input" if wire.port_input else "output"
        description += " " + wire.name.str()
        if wire.width != 1:
                frm= wire.start_offset
                to= wire.start_offset + wire.width
                if wire.upto:
                        to, frm= frm, to
                description += f" [{ to }: { frm } ]"
        print (description)
```

**Tip:**
C++ data structures in Yosys are bridged to Python such that they have a pretty similar API to Python
objects, for example:
- `std::vector` supports the same methods as iterables in Python.
- `std::set` and hashlib `pool` support the same methods as `set` s in Python. While `set` is ordered,
`pool` is not and modifications may cause a complete reordering of the set.
- `dict` supports the same methods as `dict` s in Python, albeit it is unordered, and modifications may
cause a complete reordering of the dictionary.
- `idict` uses a custom set of methods because it doesn’t map very cleanly to an existing Python data
structure. See `pyosys/hashlib.h` for more info.
For most operations, the Python equivalents are also supported as arguments where they will automat-
ically be cast to the right type, so you do not have to manually instantiate the right underlying C++
object(s) yourself.

### 3.5.3 Modifying the Database (p.152)

**Warning:**
Any modifications to the database may invalidate previous references held by Python, just as if you were
writing C++. Pyosys does not currently attempt to keep deleted objects alive if a reference is held by
Python.
You are not restricted to inspecting the database either: you have the ability to modify it, and introduce
new elements and/or changes to your design.
As a demonstrative example, let’s assume we want to add an enable line to all flip-flops in our fiedler-cooley
design.
First of all, we will run `synth` to convert all of the logic to Yosys’s internal cell structure (see Gate-level
cells):
```
ys.run_pass("synth" , design)
```

Next, we need to add the new port. The method for this is `Module::addWire`.
**Tip:**
IdString is Yosys’s internal representation of strings used as identifiers within Verilog designs. They are
efficient as only integers are stored and passed around, but they can be translated to and from normal
strings at will.
Pyosys will automatically cast Python strings to IdStrings for you, but the rules around IdStrings apply,
namely that broadly:
- Identifiers for internal cells must start with `$`.
- All other identifiers must start with `\`.
```
enable_line= top_module.addWire(" \\enable")
enable_line.port_input= True
top_module.fixup_ports()
```

Notice how we modified the wire then called a method to make Yosys re-process the ports.
Next, we can iterate over all constituent cells, and if they are of the type `$_DFF_P_`, we do two things:
1. Change their type to `$_DFFE_PP_` to enable hooking up an enable signal.
2. Hooking up the enable signal.
```
for cell in top_module.cells_.values():
        if cell.type != "$_DFF_P_":
                continue
        cell.type= "$_DFFE_PP_"
        cell.setPort(" \\E" , ys.SigSpec(enable_line))
```

To verify that you did everything correctly, it is prudent to call`.check()` on the module you’re manipulating
as follows after you’re done with a set of changes:
```
top_module.check()
ys.run_pass("stat" , design)
```

And then finally, write your outputs. Here, I choose an intermediate Verilog file and `synth_ice40` to map
it to the iCE40 architecture.
```
ys.run_pass("write_verilog out.v" , design)
ys.run_pass("synth_ice40 -json out.json" , design)
```

And voilà, you will note that in the intermediate output, all `always @` statements should have an `if`
`(enable)`.

### 3.5.4 Encapsulating as Passes (p.153)

Just like when writing C++, you can encapsulate routines in terms of “passes”, which adds your Pass to a
global registry of commands accessible using `run_pass`.
```
from pyosys import libyosys as ys
class AllEnablePass (ys.Pass):
        def __init__ (self ):
                super ().__init__ (
                        "all_enable",
                        "makes all _DFF_P_ registers require an enable signal"
                )
        def execute (self , args, design):
                ys.log_header(design, "Adding enable signals \n ")
                ys.log_push()
                top_module= design.top_module()
                if " \\enable" not in top_module.wires_:
                        enable_line= top_module.addWire(" \\enable")
                        enable_line.port_input= True
```

```
                        top_module.fixup_ports()
                for cell in top_module.cells_.values():
                        if cell.type != "$_DFF_P_":
                               continue
                        cell.type= "$_DFFE_PP_"
                        cell.setPort(" \\E" , ys.SigSpec(enable_line))
                ys.log_pop()
p= AllEnablePass() # register the pass
# using the pass
design= ys.Design()
ys.run_pass("read_verilog tests/simple/fiedler-cooley.v" , design)
ys.run_pass("hierarchy -check -auto-top" , design)
ys.run_pass("synth" , design)
ys.run_pass("all_enable" , design)
ys.run_pass("write_verilog out.v" , design)
ys.run_pass("synth_ice40 -json out.json" , design)
```

In general, abstract classes and virtual methods are not really supported by Pyosys due to their complexity,
but there are two exceptions which are:
- `Pass` in `kernel/register.h`
- `Monitor` in `kernel/rtlil.h`
