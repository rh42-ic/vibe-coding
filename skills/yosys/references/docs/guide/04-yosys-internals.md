# Chapter 4: Yosys Internals

## Section Contents

- [Yosys internals (p.155)](#yosys-internals-p155)
- [4.1 Internal flow (p.155)](#41-internal-flow-p155)
  - [4.1.1 Flow overview (p.155)](#411-flow-overview-p155)
  - [4.1.2 Control and data flow (p.156)](#412-control-and-data-flow-p156)
  - [4.1.3 The Verilog and AST frontends (p.157)](#413-the-verilog-and-ast-frontends-p157)
    - [Transforming Verilog to AST (p.157)](#transforming-verilog-to-ast-p157)
    - [Transforming AST to RTLIL (p.160)](#transforming-ast-to-rtlil-p160)
    - [Synthesizing Verilog always blocks (p.161)](#synthesizing-verilog-always-blocks-p161)
- [4.2 Internal formats (p.166)](#42-internal-formats-p166)
  - [4.2.1 The RTL Intermediate Language (RTLIL) (p.167)](#421-the-rtl-intermediate-language-rtlil-p167)
    - [RTLIL identifiers (p.168)](#rtlil-identifiers-p168)
    - [RTLIL::Design and RTLIL::Module (p.168)](#rtlildesign-and-rtlilmodule-p168)
    - [RTLIL::Cell and RTLIL::Wire (p.169)](#rtlilcell-and-rtlilwire-p169)
    - [RTLIL::SigSpec (p.170)](#rtlilsigspec-p170)
    - [RTLIL::Process (p.170)](#rtlilprocess-p170)
    - [RTLIL::Memory (p.172)](#rtlilmemory-p172)
- [4.3 Working with the Yosys codebase (p.173)](#43-working-with-the-yosys-codebase-p173)
  - [4.3.1 Writing extensions (p.173)](#431-writing-extensions-p173)
    - [Quick guide (p.173)](#quick-guide-p173)
    - [The “stubnets” example module (p.177)](#the-stubnets-example-module-p177)
  - [4.3.2 Compiling with Verific library (p.181)](#432-compiling-with-verific-library-p181)
    - [The Yosys-Verific patch (p.181)](#the-yosys-verific-patch-p181)
    - [Compile options (p.181)](#compile-options-p181)
  - [4.3.3 Writing a new backend using FunctionalIR (p.183)](#433-writing-a-new-backend-using-functionalir-p183)
    - [What is FunctionalIR (p.183)](#what-is-functionalir-p183)
    - [Example: A minimal functional backend (p.185)](#example-a-minimal-functional-backend-p185)
    - [Example: Adapting SMT-LIB backend for Rosette (p.187)](#example-adapting-smt-lib-backend-for-rosette-p187)
  - [4.3.4 Identifying the root cause of bugs (p.196)](#434-identifying-the-root-cause-of-bugs-p196)
    - [Finding the failing command (p.196)](#finding-the-failing-command-p196)
    - [Minimizing scripts (p.196)](#minimizing-scripts-p196)
    - [Why context matters (p.198)](#why-context-matters-p198)
  - [4.3.5 Contributing to Yosys (p.200)](#435-contributing-to-yosys-p200)
    - [LLM usage (p.200)](#llm-usage-p200)
    - [Reporting bugs (p.200)](#reporting-bugs-p200)
    - [Contributing code (p.202)](#contributing-code-p202)
    - [Reviewing PRs (p.205)](#reviewing-prs-p205)
  - [4.3.6 Testing Yosys (p.206)](#436-testing-yosys-p206)
    - [Running the included test suite (p.206)](#running-the-included-test-suite-p206)
    - [Automatic testing (p.207)](#automatic-testing-p207)
- [4.4 Techmap by example (p.207)](#44-techmap-by-example-p207)
  - [4.4.1 Mapping OR3X1 (p.207)](#441-mapping-or3x1-p207)
  - [4.4.2 Conditional techmap (p.210)](#442-conditional-techmap-p210)
  - [4.4.3 Scripting in map modules (p.211)](#443-scripting-in-map-modules-p211)
  - [4.4.4 Handling constant inputs (p.213)](#444-handling-constant-inputs-p213)
  - [4.4.5 Handling shorted inputs (p.214)](#445-handling-shorted-inputs-p214)
  - [4.4.6 Notes on using techmap (p.216)](#446-notes-on-using-techmap-p216)
- [4.5 Hashing and associative data structures in Yosys (p.216)](#45-hashing-and-associative-data-structures-in-yosys-p216)
  - [4.5.1 Container classes based on hashing (p.216)](#451-container-classes-based-on-hashing-p216)
  - [4.5.2 The hash function (p.217)](#452-the-hash-function-p217)
  - [4.5.3 Making a type hashable (p.218)](#453-making-a-type-hashable-p218)
  - [4.5.4 Porting plugins from the legacy interface (p.218)](#454-porting-plugins-from-the-legacy-interface-p218)
- [4.6 IdString (p.219)](#46-idstring-p219)
  - [4.6.1 Design (p.219)](#461-design-p219)
  - [4.6.2 Migration from globally interned IdStrings (p.219)](#462-migration-from-globally-interned-idstrings-p219)
    - [C++ core change (p.219)](#c-core-change-p219)
    - [C++ helpers (p.220)](#c-helpers-p220)
    - [Python helpers (p.221)](#python-helpers-p221)
    - [RTLIL (p.222)](#rtlil-p222)

---


# Yosys internals (p.155)

Yosys is an extensible open source hardware synthesis tool. It is aimed at designers who are looking for an
easily accessible, universal, and vendor-independent synthesis tool, as well as scientists who do research in
electronic design automation (EDA) and are looking for an open synthesis framework that can be used to
test algorithms on complex real-world designs.
Yosys can synthesize a large subset of Verilog 2005 and has been tested with a wide range of real-world
designs, including the OpenRISC 1200 CPU, the openMSP430 CPU, the OpenCores I2C master, and the
k68 CPU.
Yosys is written in C++, targeting C++20 at minimum. This chapter describes some of the fundamental
Yosys data structures. For the sake of simplicity the C++ type names used in the Yosys implementation are
used in this chapter, even though the chapter only explains the conceptual idea behind it and can be used
as reference to implement a similar system in any language.

## 4.1 Internal flow (p.155)

A (usually short) synthesis script controls Yosys.
These scripts contain three types of commands:
- Frontends, that read input files (usually Verilog);
- Passes, that perform transformations on the design in memory;
- Backends, that write the design in memory to a file (various formats are available: Verilog, BLIF,
EDIF, SPICE, BTOR, . . . ).

### 4.1.1 Flow overview (p.155)

Figure 4.1 shows the simplified data flow within Yosys. Rectangles in the figure represent program modules
and ellipses internal data structures that are used to exchange design data between the program modules.
Design data is read in using one of the frontend modules. The high-level HDL frontends for Verilog and
VHDL code generate an abstract syntax tree (AST) that is then passed to the AST frontend. Note that
both HDL frontends use the same AST representation that is powerful enough to cover the Verilog HDL and
VHDL language.
The AST Frontend then compiles the AST to Yosys’s main internal data format, the RTL Intermediate
Language (RTLIL). A more detailed description of this format is given in The RTL Intermediate Language
(RTLIL).
There is also a text representation of the RTLIL data structure that can be parsed using the RTLIL Frontend
which is described in RTLIL text representation.
The design data may then be transformed using a series of passes that all operate on the RTLIL representation
of the design.
Finally the design in RTLIL representation is converted back to text by one of the backends, namely the
Verilog Backend for generating Verilog netlists and the RTLIL Backend for writing the RTLIL data in the
same format that is understood by the RTLIL Frontend.
With the exception of the AST Frontend, which is called by the high-level HDL frontends and can’t be
called directly by the user, all program modules are called by the user (usually using a synthesis script that
contains text commands for Yosys).
By combining passes in different ways and/or adding additional passes to Yosys it is possible to adapt Yosys
to a wide range of applications. For this to be possible it is key that (1) all passes operate on the same data
structure (RTLIL) and (2) that this data structure is powerful enough to represent the design in different
stages of the synthesis.
Verilog Frontend VHDL Frontend RTLIL Frontend
AST
AST Frontend
RTLIL Passes
Verilog Backend RTLIL Backend Other Backends
Fig. 4.1: Yosys simplified data flow (ellipses: data structures, rectangles: program modules)

### 4.1.2 Control and data flow (p.156)

The data- and control-flow of a typical synthesis tool is very similar to the data- and control-flow of a typical
compiler: different subsystems are called in a predetermined order, each consuming the data generated by
the last subsystem and generating the data for the next subsystem (see Fig. 4.2).
The first subsystem to be called is usually called a frontend. It does not process the data generated by
another subsystem but instead reads the user input—in the case of a HDL synthesis tool, the behavioural
HDL code.
The subsystems that consume data from previous subsystems and produce data for the next subsystems
(usually in the same or a similar format) are called passes.
High-Level Low-Level
tend ass ass ass kend
P P P
ron
F Bac
HDL Internal Format(s) Netlist
Fig. 4.2: General data- and control-flow of a synthesis tool
The last subsystem that is executed transforms the data generated by the last pass into a suitable output
format and writes it to a disk file. This subsystem is usually called the backend.
In Yosys all frontends, passes and backends are directly available as commands in the synthesis script. Thus
the user can easily create a custom synthesis flow just by calling passes in the right order in a synthesis
script.

### 4.1.3 The Verilog and AST frontends (p.157)

This chapter provides an overview of the implementation of the Yosys Verilog and AST frontends. The
Verilog frontend reads Verilog-2005 code and creates an abstract syntax tree (AST) representation of the
input. This AST representation is then passed to the AST frontend that converts it to RTLIL data, as
illustrated in Fig. 4.3.

#### Transforming Verilog to AST (p.157)

The Verilog frontend converts the Verilog sources to an internal AST representation that closely resembles the
structure of the original Verilog code. The Verilog frontend consists of three components, the Preprocessor,
the Lexer and the Parser.
The source code to the Verilog frontend can be found in `frontends/verilog/`in the Yosys source tree.

#### The Verilog preprocessor (p.157)

The Verilog preprocessor scans over the Verilog source code and interprets some of the Verilog compiler
directives such as `include, `define and `ifdef.
It is implemented as a C++ function that is passed a file descriptor as input and returns the pre-processed
Verilog code as a `std::string`.
The source code to the Verilog Preprocessor can be found in `frontends/verilog/preproc.cc` in the Yosys
source tree.

#### The Verilog lexer (p.157)

The Verilog Lexer is written using the lexer generator flex. Its source code can be found in `frontends/`
`verilog/verilog_lexer.l` in the Yosys source tree. The lexer does little more than identifying all keywords
and literals recognised by the Yosys Verilog frontend.
The lexer keeps track of the current location in the Verilog source code with a `VerilogLexer::out_loc` and
uses it to construct parser-defined symbol objects.
Verilog Source
Preprocessor
Verilog Frontend Lexer
Parser
AST
Simplifier
AST Frontend
RTLIL Generator
RTLIL
Fig. 4.3: Simplified Verilog to RTLIL data flow
Finally the lexer identifies and handles special comments such as “ `// synopsys translate_off` ” and “ `/`
`/ synopsys full_case` ”. (It is recommended to use `ifdef constructs instead of the Synsopsys trans-
late_on/off comments and attributes such as `(* full_case *)` over “ `// synopsys full_case` ” whenever
possible.)

#### The Verilog parser (p.158)

The Verilog Parser is written using the parser generator bison. Its source code can be found in `frontends/`
`verilog/verilog_parser.y` in the Yosys source tree.
It generates an AST using the `AST::AstNode` data structure defined in `frontends/ast/ast.h`. An
`AST::AstNode` object has the following properties:
Table 4.1: AST node types with their corresponding Verilog
constructs.
AST Node Type Corresponding Verilog Construct
AST_NONE This Node type should never be used.
AST_DESIGN This node type is used for the top node of the AST
tree. It has no corresponding Verilog construct.
AST_MODULE, AST_TASK, AST_FUNCTION `module`, `task` and `function`
AST_WIRE `input`, `output`, `wire`, `reg` and `integer`
AST_MEMORY Verilog Arrays
AST_AUTOWIRE Created by the simplifier when an undeclared signal
name is used.
AST_PARAMETER, AST_LOCALPARAM `parameter` and `localparam`
AST_PARASET Parameter set in cell instantiation
continues on next page
Table 4.1 – continued from previous page
AST_ARGUMENT Port connection in cell instantiation
AST_RANGE Bit-Index in a signal or element index in array
AST_CONSTANT A literal value
AST_CELLTYPE The type of cell in cell instantiation
AST_IDENTIFIER An Identifier (signal name in expression or
cell/task/etc. name in other contexts)
AST_PREFIX Construct an identifier in the form <pre-
fix>[<index>].<suffix> (used only in advanced
generate constructs)
AST_FCALL, AST_TCALL Call to function or task
AST_TO_SIGNED, AST_TO_UNSIGNED The `$signed()` and `$unsigned()` functions
AST_CONCAT, AST_REPLICATE The `{...}` and `{...{...}}` operators
AST_BIT_NOT, AST_BIT_AND, The bitwise operators `~`, `&`, `|`, `^` and `~^`
AST_BIT_OR, AST_BIT_XOR,
AST_BIT_XNOR
AST_REDUCE_AND, AST_REDUCE_OR, The unary reduction operators `~`, `&`, `|`, `^` and `~^`
AST_REDUCE_XOR, AST_REDUCE_XNOR
AST_REDUCE_BOOL Conversion from multi-bit value to boolean value
(equivalent to AST_REDUCE_OR)
AST_SHIFT_LEFT, AST_SHIFT_RIGHT, The shift operators `<<`, `>>`, `<<<` and `>>>`
AST_SHIFT_SLEFT, AST_SHIFT_SRIGHT
AST_LT, AST_LE, AST_EQ, AST_NE, The relational operators `<`, `<=`, `==`, `!=`, `>=` and `>`
AST_GE, AST_GT
AST_ADD, AST_SUB, AST_MUL, AST_DIV, The binary operators `+`, `-`, `*`, `/`, `%` and `**`
AST_MOD, AST_POW
AST_POS, AST_NEG The prefix operators `+` and `-`
AST_LOGIC_AND, AST_LOGIC_OR, The logic operators `&&`, `||` and `!`
AST_LOGIC_NOT
AST_TERNARY The ternary `?:` -operator
AST_MEMRD AST_MEMWR Read and write memories. These nodes are gener-
ated by the AST simplifier for writes/reads to/from
Verilog arrays.
AST_ASSIGN An `assign` statement
AST_CELL A cell instantiation
AST_PRIMITIVE A primitive cell (`and`, `nand`, `or`, etc.)
AST_ALWAYS, AST_INITIAL Verilog `always` - and `initial` -blocks
AST_BLOCK A `begin` - `end` -block
AST_ASSIGN_EQ. AST_ASSIGN_LE Blocking (`=`) and nonblocking (`<=`) assignments
within an `always` - or `initial` -block
AST_CASE. AST_COND, AST_DEFAULT The `case` (`if`) statements, conditions within a case
and the default case respectively
AST_FOR A `for` -loop with an `always` - or `initial` -block
AST_GENVAR, AST_GENBLOCK, The `genvar` and `generate` keywords and `for` and
AST_GENFOR, AST_GENIF `if` within a generate block.
AST_POSEDGE, AST_NEGEDGE, Event conditions for `always` blocks.
AST_EDGE
- The node type
This enum (`AST::AstNodeType`) specifies the role of the node. Table 4.1 contains a list of all node
types.
- The child nodes
This is a list of pointers to all children in the abstract syntax tree.
- Attributes
As almost every AST node might have Verilog attributes assigned to it, the `AST::AstNode` has direct
support for attributes. Note that the attribute values are again AST nodes.
- Node content
Each node might have additional content data. A series of member variables exist to hold such data.
For example the member `std::string str` can hold a string value and is used e.g. in the
`AST_IDENTIFIER` node type to store the identifier name.
- Source code location
Each `AST::AstNode` is automatically annotated with the current source code location by the
`AST::AstNode` constructor. The `location` type is a manual reimplementation of the bison-provided
location type. This type is defined at `frontends/verilog/verilog_location.h`.
The `AST::AstNode` constructor can be called with up to 4 child nodes. This simplifies the creation of AST
nodes for simple expressions a bit. For example the bison code for parsing multiplications:
```
basic_expr TOK_ASTER attr basic_expr {
  $$ = std::make_unique<AstNode>(AST_MUL, std::move($1), std::move($4));
  SET_AST_NODE_LOC($$.get(), @1, @4);
  append_attr($$.get(), $3);
} |
```

The generated AST data structure is then passed directly to the AST frontend that performs the actual
conversion to RTLIL.
Note that the Yosys command `read_verilog` provides the options `-yydebug` and `-dump_ast` that can be
used to print the parse tree or abstract syntax tree respectively.

#### Transforming AST to RTLIL (p.160)

The AST frontend converts a set of modules in AST representation to modules in RTLIL representation and
adds them to the current design. This is done in two steps: simplification and RTLIL generation.
The source code to the AST frontend can be found in `frontends/ast/`in the Yosys source tree.

#### AST simplification (p.160)

A full-featured AST is too complex to be transformed into RTLIL directly. Therefore it must first be brought
into a simpler form. This is done by calling the `AST::AstNode::simplify()` method of all `AST_MODULE` nodes
in the AST. This initiates a recursive process that performs the following transformations on the AST data
structure:
- Inline all task and function calls.
- Evaluate all `generate` -statements and unroll all `for` -loops.
- Perform const folding where it is necessary (e.g. in the value part of `AST_PARAMETER`, `AST_LOCALPARAM`,
`AST_PARASET` and `AST_RANGE` nodes).
- Replace `AST_PRIMITIVE` nodes with appropriate `AST_ASSIGN` nodes.
- Replace dynamic bit ranges in the left-hand-side of assignments with `AST_CASE` nodes with `AST_COND`
children for each possible case.
- Detect array access patterns that are too complicated for the `RTLIL::Memory` abstraction and replace
them with a set of signals and cases for all reads and/or writes.
- Otherwise replace array accesses with `AST_MEMRD` and `AST_MEMWR` nodes.
In addition to these transformations, the simplifier also annotates the AST with additional information that
is needed for the RTLIL generator, namely:
- All ranges (width of signals and bit selections) are not only const folded but (when a constant value is
found) are also written to member variables in the AST_RANGE node.
- All identifiers are resolved and all `AST_IDENTIFIER` nodes are annotated with a pointer to the AST
node that contains the declaration of the identifier. If no declaration has been found, an `AST_AUTOWIRE`
node is created and used for the annotation.
This produces an AST that is fairly easy to convert to the RTLIL format.

#### Generating RTLIL (p.161)

After AST simplification, the `AST::AstNode::genRTLIL()` method of each `AST_MODULE` node in the AST is
called. This initiates a recursive process that generates equivalent RTLIL data for the AST data.
The `AST::AstNode::genRTLIL()` method returns an `RTLIL::SigSpec` structure. For nodes that represent
expressions (operators, constants, signals, etc.), the cells needed to implement the calculation described by
the expression are created and the resulting signal is returned. That way it is easy to generate the circuits
for large expressions using depth-first recursion. For nodes that do not represent an expression (such as
`AST_CELL`), the corresponding circuit is generated and an empty `RTLIL::SigSpec` is returned.

#### Synthesizing Verilog always blocks (p.161)

For behavioural Verilog code (code utilizing `always` - and `initial` -blocks) it is necessary to also generate
`RTLIL::Process` objects. This is done in the following way:
Whenever `AST::AstNode::genRTLIL()` encounters an `always` - or `initial` -block, it creates an instance of
`AST_INTERNAL::ProcessGenerator`. This object then generates the `RTLIL::Process` object for the block.
It also calls `AST::AstNode::genRTLIL()` for all right-hand-side expressions contained within the block.
First the `AST_INTERNAL::ProcessGenerator` creates a list of all signals assigned within the block. It then
creates a set of temporary signals using the naming scheme `$ <number> \ <original_name>` for each of the
assigned signals.
Then an `RTLIL::Process` is created that assigns all intermediate values for each left-hand-side signal to the
temporary signal in its `RTLIL::CaseRule` /`RTLIL::SwitchRule` tree.
Finally a `RTLIL::SyncRule` is created for the `RTLIL::Process` that assigns the temporary signals for the
final values to the actual signals.
A process may also contain memory writes. A `RTLIL::MemWriteAction` is created for each of them.
Calls to `AST::AstNode::genRTLIL()` are generated for right hand sides as needed. When blocking as-
signments are used, `AST::AstNode::genRTLIL()` is configured using global variables to use the temporary
signals that hold the correct intermediate values whenever one of the previously assigned signals is used in
an expression.
Unfortunately the generation of a correct `RTLIL::CaseRule` /`RTLIL::SwitchRule` tree for behavioural code
is a non-trivial task. The AST frontend solves the problem using the approach described on the following
pages. The following example illustrates what the algorithm is supposed to do. Consider the following
Verilog code:
```
always @(posedge clock) begin
    out1= in1;
    if (in2)
        out1 = ! out1;
    out2 <= out1;
```

```
    if (in3)
        out2 <= out2;
    if (in4)
        if (in5)
            out3 <= in6;
        else
            out3 <= in7;
    out1= out1 ^ out2;
end
```

This is translated by the Verilog and AST frontends into the following RTLIL code (attributes, cell parameters
and wire declarations not included):
```
cell $logic_not $logic_not$<input>:4$2
  connect \A \in1
  connect \Y $logic_not$<input>:4$2_Y
end
cell $xor $xor$<input>:13$3
  connect \A $1\out1[0:0]
  connect \B \out2
  connect \Y $xor$<input>:13$3_Y
end
process $proc$<input>:1$1
  assign $0\out3[0:0] \out3
  assign $0\out2[0:0] $1\out1[0:0]
  assign $0\out1[0:0] $xor$<input>:13$3_Y
  switch \in2
    case 1'1
      assign $1\out1[0:0] $logic_not$<input>:4$2_Y
    case
      assign $1\out1[0:0] \in1
  end
  switch \in3
    case 1'1
      assign $0\out2[0:0] \out2
    case
  end
  switch \in4
    case 1'1
      switch \in5
        case 1'1
          assign $0\out3[0:0] \in6
        case
          assign $0\out3[0:0] \in7
      end
    case
  end
  sync posedge \clock
    update \out1 $0\out1[0:0]
    update \out2 $0\out2[0:0]
    update \out3 $0\out3[0:0]
end
```

Note that the two operators are translated into separate cells outside the generated process. The signal
`out1` is assigned using blocking assignments and therefore `out1` has been replaced with a different signal in
all expressions after the initial assignment. The signal `out2` is assigned using nonblocking assignments and
therefore is not substituted on the right-hand-side expressions.
The `RTLIL::CaseRule` /`RTLIL::SwitchRule` tree must be interpreted the following way:
- On each case level (the body of the process is the root case), first the actions on this level are evaluated
and then the switches within the case are evaluated. (Note that the last assignment on line 13 of the
Verilog code has been moved to the beginning of the RTLIL process to line 13 of the RTLIL listing.)
I.e. the special cases deeper in the switch hierarchy override the defaults on the upper levels. The
assignments in lines 12 and 22 of the RTLIL code serve as an example for this.
Note that in contrast to this, the order within the `RTLIL::SwitchRule` objects within a
`RTLIL::CaseRule` is preserved with respect to the original AST and Verilog code.
- The whole `RTLIL::CaseRule` /`RTLIL::SwitchRule` tree describes an asynchronous circuit. I.e. the
decision tree formed by the switches can be seen independently for each assigned signal. Whenever one
assigned signal changes, all signals that depend on the changed signals are to be updated. For example
the assignments in lines 16 and 18 in the RTLIL code in fact influence the assignment in line 12, even
though they are in the “wrong order”.
The only synchronous part of the process is in the `RTLIL::SyncRule` object generated at line 35 in the RTLIL
code. The sync rule is the only part of the process where the original signals are assigned. The synchronization
event from the original Verilog code has been translated into the synchronization type (posedge) and signal
(`\clock`) for the `RTLIL::SyncRule` object. In the case of this simple example the `RTLIL::SyncRule` object
is later simply transformed into a set of d-type flip-flops and the `RTLIL::CaseRule` /`RTLIL::SwitchRule`
tree to a decision tree using multiplexers.
In more complex examples (e.g. asynchronous resets) the part of the `RTLIL::CaseRule` /`RTLIL::SwitchRule`
tree that describes the asynchronous reset must first be transformed to the correct `RTLIL::SyncRule` objects.
This is done by the `proc_arst` pass.

#### The ProcessGenerator algorithm (p.163)

The `AST_INTERNAL::ProcessGenerator` uses the following internal state variables:
- `subst_rvalue_from` and `subst_rvalue_to`
These two variables hold the replacement pattern that should be used by
`AST::AstNode::genRTLIL()` for signals with blocking assignments. After initialization of
`AST_INTERNAL::ProcessGenerator` these two variables are empty.
- `subst_lvalue_from` and `subst_lvalue_to`
These two variables contain the mapping from left-hand-side signals (`\ <name>`) to the current
temporary signal for the same thing (initially `$0\ <name>`).
- `current_case`
A pointer to a `RTLIL::CaseRule` object. Initially this is the root case of the generated
`RTLIL::Process`.
As the algorithm runs these variables are continuously modified as well as pushed to the stack and later
restored to their earlier values by popping from the stack.
On startup the ProcessGenerator generates a new `RTLIL::Process` object with an empty root case and
initializes its state variables as described above. Then the `RTLIL::SyncRule` objects are created using the
synchronization events from the AST_ALWAYS node and the initial values of `subst_lvalue_from` and
`subst_lvalue_to`. Then the AST for this process is evaluated recursively.
During this recursive evaluation, three different relevant types of AST nodes can be discovered:
`AST_ASSIGN_LE` (nonblocking assignments), `AST_ASSIGN_EQ` (blocking assignments) and `AST_CASE` (`if` or
`case` statement).

#### Handling of nonblocking assignments (p.164)

When an `AST_ASSIGN_LE` node is discovered, the following actions are performed by the ProcessGenerator:
- The left-hand-side is evaluated using `AST::AstNode::genRTLIL()` and mapped to a temporary signal
name using `subst_lvalue_from` and `subst_lvalue_to`.
- The right-hand-side is evaluated using `AST::AstNode::genRTLIL()`. For this call, the values of
`subst_rvalue_from` and `subst_rvalue_to` are used to map blocking-assigned signals correctly.
- Remove all assignments to the same left-hand-side as this assignment from the `current_case` and all
cases within it.
- Add the new assignment to the `current_case`.

#### Handling of blocking assignments (p.164)

When an `AST_ASSIGN_EQ` node is discovered, the following actions are performed by the ProcessGenerator:
- Perform all the steps that would be performed for a nonblocking assignment (see above).
- Remove the found left-hand-side (before lvalue mapping) from `subst_rvalue_from` and also remove
the respective bits from `subst_rvalue_to`.
- Append the found left-hand-side (before lvalue mapping) to `subst_rvalue_from` and append the found
right-hand-side to `subst_rvalue_to`.

#### Handling of cases and if-statements (p.164)

When an `AST_CASE` node is discovered, the following actions are performed by the ProcessGenerator:
- The values of `subst_rvalue_from`, `subst_rvalue_to`, `subst_lvalue_from` and `subst_lvalue_to` are
pushed to the stack.
- A new `RTLIL::SwitchRule` object is generated, the selection expression is evaluated using
`AST::AstNode::genRTLIL()` (with the use of `subst_rvalue_from` and `subst_rvalue_to`) and added
to the `RTLIL::SwitchRule` object and the object is added to the `current_case`.
- All lvalues assigned to within the `AST_CASE` node using blocking assignments are collected and saved
in the local variable `this_case_eq_lvalue`.
- New temporary signals are generated for all signals in `this_case_eq_lvalue` and stored in
`this_case_eq_ltemp`.
- The signals in `this_case_eq_lvalue` are mapped using `subst_rvalue_from` and `subst_rvalue_to`
and the resulting set of signals is stored in `this_case_eq_rvalue`.
Then the following steps are performed for each `AST_COND` node within the `AST_CASE` node:
- Set `subst_rvalue_from`, `subst_rvalue_to`, `subst_lvalue_from` and `subst_lvalue_to` to the values
that have been pushed to the stack.
- Remove `this_case_eq_lvalue` from `subst_lvalue_from` /`subst_lvalue_to`.
- Append `this_case_eq_lvalue` to `subst_lvalue_from` and append `this_case_eq_ltemp` to
`subst_lvalue_to`.
- Push the value of `current_case`.
- Create a new `RTLIL::CaseRule`. Set `current_case` to the new object and add the new object to the
`RTLIL::SwitchRule` created above.
- Add an assignment from `this_case_eq_rvalue` to `this_case_eq_ltemp` to the new `current_case`.
- Evaluate the compare value for this case using `AST::AstNode::genRTLIL()` (with the use of
`subst_rvalue_from` and `subst_rvalue_to`) modify the new `current_case` accordingly.
- Recursion into the children of the `AST_COND` node.
- Restore `current_case` by popping the old value from the stack.
Finally the following steps are performed:
- The values of `subst_rvalue_from`, `subst_rvalue_to`, `subst_lvalue_from` and `subst_lvalue_to` are
popped from the stack.
- The signals from `this_case_eq_lvalue` are removed from the `subst_rvalue_from` /`subst_rvalue_to` -
pair.
- The value of `this_case_eq_lvalue` is appended to `subst_rvalue_from` and the value of
`this_case_eq_ltemp` is appended to `subst_rvalue_to`.
- Map the signals in `this_case_eq_lvalue` using `subst_lvalue_from` /`subst_lvalue_to`.
- Remove all assignments to signals in `this_case_eq_lvalue` in `current_case` and all cases within it.
- Add an assignment from `this_case_eq_ltemp` to `this_case_eq_lvalue` to `current_case`.

#### Further analysis of the algorithm for cases and if-statements (p.165)

With respect to nonblocking assignments the algorithm is easy: later assignments invalidate earlier assign-
ments. For each signal assigned using nonblocking assignments exactly one temporary variable is generated
(with the `$0` -prefix) and this variable is used for all assignments of the variable.
Note how all the `_eq_` -variables become empty when no blocking assignments are used and many of the steps
in the algorithm can then be ignored as a result of this.
For a variable with blocking assignments the algorithm shows the following behaviour: First a new temporary
variable is created. This new temporary variable is then registered as the assignment target for all assignments
for this variable within the cases for this `AST_CASE` node. Then for each case the new temporary variable is
first assigned the old temporary variable. This assignment is overwritten if the variable is actually assigned
in this case and is kept as a default value otherwise.
This yields an `RTLIL::CaseRule` that assigns the new temporary variable in all branches. So when all cases
have been processed a final assignment is added to the containing block that assigns the new temporary vari-
able to the old one. Note how this step always overrides a previous assignment to the old temporary variable.
Other than nonblocking assignments, the old assignment could still have an effect somewhere in the design, as
there have been calls to `AST::AstNode::genRTLIL()` with a `subst_rvalue_from` /`subst_rvalue_to` -tuple
that contained the right-hand-side of the old assignment.

#### The proc pass (p.165)

The ProcessGenerator converts a behavioural model in AST representation to a behavioural model in
`RTLIL::Process` representation. The actual conversion from a behavioural model to an RTL representation
is performed by the `proc` pass and the passes it launches:
- `proc_clean` and `proc_rmdead`
These two passes just clean up the `RTLIL::Process` structure. The `proc_clean` pass removes empty
parts (eg. empty assignments) from the process and `proc_rmdead` detects and removes unreachable
branches from the process’s decision trees.
- `proc_arst`
This pass detects processes that describe d-type flip-flops with asynchronous resets and rewrites the
process to better reflect what they are modelling: Before this pass, an asynchronous reset has two
edge-sensitive sync rules and one top-level `RTLIL::SwitchRule` for the reset path. After this pass the
sync rule for the reset is level-sensitive and the top-level `RTLIL::SwitchRule` has been removed.
- `proc_mux`
This pass converts the `RTLIL::CaseRule` /`RTLIL::SwitchRule` -tree to a tree of multiplexers per
written signal. After this, the `RTLIL::Process` structure only contains the `RTLIL::SyncRule` s that
describe the output registers.
- `proc_dff`
This pass replaces the `RTLIL::SyncRule` s to d-type flip-flops (with asynchronous resets if necessary).
- `proc_memwr`
This pass replaces the `RTLIL::MemWriteAction` s with `$memwr` cells.
- `proc_clean`
A final call to `proc_clean` removes the now empty `RTLIL::Process` objects.
Performing these last processing steps in passes instead of in the Verilog frontend has two important benefits:
First it improves the transparency of the process. Everything that happens in a separate pass is easier to
debug, as the RTLIL data structures can be easily investigated before and after each of the steps.
Second it improves flexibility. This scheme can easily be extended to support other types of storage-elements,
such as sr-latches or d-latches, without having to extend the actual Verilog frontend.

## 4.2 Internal formats (p.166)

Yosys uses two different internal formats. The first is used to store an abstract syntax tree (AST) of a
Verilog input file. This format is simply called AST and is generated by the Verilog Frontend. This data
structure is consumed by a subsystem called AST Frontend 1. This AST Frontend then generates a design in
Yosys’ main internal format, the Register-Transfer-Level-Intermediate-Language (RTLIL) representation. It
does that by first performing a number of simplifications within the AST representation and then generating
RTLIL from the simplified AST data structure.
The RTLIL representation is used by all passes as input and outputs. This has the following advantages
over using different representational formats between different passes:
- The passes can be rearranged in a different order and passes can be removed or inserted.
- Passes can simply pass-thru the parts of the design they don’t change without the need to convert
between formats. In fact Yosys passes output the same data structure they received as input and
performs all changes in place.
- All passes use the same interface, thus reducing the effort required to understand a pass when reading
the Yosys source code, e.g. when adding additional features.
The RTLIL representation is basically a netlist representation with the following additional features:
- An internal cell library with fixed-function cells to represent RTL datapath and register cells as well
as logical gate-level cells (single-bit gates and registers).
- Support for multi-bit values that can use individual bits from wires as well as constant bits to represent
coarse-grain netlists.
- Support for basic behavioural constructs (if-then-else structures and multi-case switches with a sensi-
tivity list for updating the outputs).
1 In Yosys the term pass is only used to refer to commands that operate on the RTLIL data structure.
- Support for multi-port memories.
The use of RTLIL also has the disadvantage of having a very powerful format between all passes, even when
doing gate-level synthesis where the more advanced features are not needed. In order to reduce complexity
for passes that operate on a low-level representation, these passes check the features used in the input RTLIL
and fail to run when unsupported high-level constructs are used. In such cases a pass that transforms the
higher-level constructs to lower-level constructs must be called from the synthesis script first.

### 4.2.1 The RTL Intermediate Language (RTLIL) (p.167)

All frontends, passes and backends in Yosys operate on a design in RTLIL representation. The only exception
are the high-level frontends that use the AST representation as an intermediate step before generating RTLIL
data.
In order to avoid reinventing names for the RTLIL classes, they are simply referred to by their full C++
name, i.e. including the `RTLIL::` namespace prefix, in this document.
Figure 4.4 shows a simplified Entity-Relationship Diagram (ER Diagram) of RTLIL. In 1 : 𝑁 relationships
the arrow points from the 𝑁 side to the 1. For example one `RTLIL::Design` contains 𝑁 (zero to many)
instances of `RTLIL::Module`. A two-pointed arrow indicates a 1 : 1 relationship.
The `RTLIL::Design` is the root object of the RTLIL data structure. There is always one “current design” in
memory which passes operate on, frontends add data to and backends convert to exportable formats. But in
some cases passes internally generate additional `RTLIL::Design` objects. For example when a pass is reading
an auxiliary Verilog file such as a cell library, it might create an additional `RTLIL::Design` object and call
the Verilog frontend with this other object to parse the cell library.
RTLIL::Cell
RTLIL::Wire RTLIL::SyncRule
RTLIL::Design 1 N RTLIL::Module RTLIL::Process RTLIL::CaseRule
RTLIL::Memory RTLIL::SwitchRule
Fig. 4.4: Simplified RTLIL Entity-Relationship Diagram
There is only one active `RTLIL::Design` object that is used by all frontends, passes and backends called
by the user, e.g. using a synthesis script. The `RTLIL::Design` then contains zero to many `RTLIL::Module`
objects. This corresponds to modules in Verilog or entities in VHDL. Each module in turn contains objects
from three different categories:
- `RTLIL::Cell` and `RTLIL::Wire` objects represent classical netlist data.
- `RTLIL::Process` objects represent the decision trees (if-then-else statements, etc.) and synchronization
declarations (clock signals and sensitivity) from Verilog always and VHDL process blocks.
- `RTLIL::Memory` objects represent addressable memories (arrays).
Usually the output of the synthesis procedure is a netlist, i.e. all `RTLIL::Process` and `RTLIL::Memory`
objects must be replaced by `RTLIL::Cell` and `RTLIL::Wire` objects by synthesis passes.
All features of the HDL that cannot be mapped directly to these RTLIL classes must be transformed to
an RTLIL-compatible representation by the HDL frontend. This includes Verilog-features such as generate-
blocks, loops and parameters.
The following sections contain a more detailed description of the different parts of RTLIL and rationale
behind some of the design decisions.

#### RTLIL identifiers (p.168)

All identifiers in RTLIL (such as module names, port names, signal names, cell types, etc.) follow the
following naming convention: they must either start with a backslash (`\`) or a dollar sign (`$`).
Identifiers starting with a backslash are public visible identifiers. Usually they originate from one of the
HDL input files. For example the signal name `\sig42` is most likely a signal that was declared using the
name `sig42` in an HDL input file. On the other hand the signal name `$sig42` is an auto-generated signal
name. The backends convert all identifiers that start with a dollar sign to identifiers that do not collide with
identifiers that start with a backslash.
This has three advantages:
- First, it is impossible that an auto-generated identifier collides with an identifier that was provided by
the user.
- Second, the information about which identifiers were originally provided by the user is always available
which can help guide some optimizations. For example, `opt_clean` tries to preserve signals with a
user-provided name but doesn’t hesitate to delete signals that have auto-generated names when they
just duplicate other signals. Note that this can be overridden with the `-purge` option to also delete
internal nets with user-provided names.
- Third, the delicate job of finding suitable auto-generated public visible names is deferred to one central
location. Internally auto-generated names that may hold important information for Yosys developers
can be used without disturbing external tools. For example the Verilog backend assigns names in the
form `_123_`.
Whitespace and control characters (any character with an ASCII code 32 or less) are not allowed in RTLIL
identifiers; most frontends and backends cannot support these characters in identifiers.
In order to avoid programming errors, the RTLIL data structures check if all identifiers start with either a
backslash or a dollar sign, and contain no whitespace or control characters. Violating these rules results in
a runtime error.
All RTLIL identifiers are case sensitive.
Some transformations, such as flattening, may have to change identifiers provided by the user to avoid name
collisions. When that happens, attribute `hdlname` is attached to the object with the changed identifier. This
attribute contains one name (if emitted directly by the frontend, or is a result of disambiguation) or multiple
names separated by spaces (if a result of flattening). All names specified in the `hdlname` attribute are public
and do not include the leading `\`.

#### RTLIL::Design and RTLIL::Module (p.168)

The `RTLIL::Design` object is basically just a container for `RTLIL::Module` objects. In addition to a list of
`RTLIL::Module` objects the `RTLIL::Design` also keeps a list of selected objects, i.e. the objects that passes
should operate on. In most cases the whole design is selected and therefore passes operate on the whole
design. But this mechanism can be useful for more complex synthesis jobs in which only parts of the design
should be affected by certain passes.
Besides the objects shown in the ER diagram above, an `RTLIL::Module` object contains the following addi-
tional properties:
- The module name
- A list of attributes
- A list of connections between wires
- An optional frontend callback used to derive parametrized variations of the module
The attributes can be Verilog attributes imported by the Verilog frontend or attributes assigned by passes.
They can be used to store additional metadata about modules or just mark them to be used by certain part
of the synthesis script but not by others.
Verilog and VHDL both support parametric modules (known as “generic entities” in VHDL). The RTLIL
format does not support parametric modules itself. Instead each module contains a callback function into
the AST frontend to generate a parametrized variation of the `RTLIL::Module` as needed. This callback then
returns the auto-generated name of the parametrized variation of the module. (A hash over the parameters
and the module name is used to prohibit the same parametrized variation from being generated twice. For
modules with only a few parameters, a name directly containing all parameters is generated instead of a
hash string.)

#### RTLIL::Cell and RTLIL::Wire (p.169)

A module contains zero to many `RTLIL::Cell` and `RTLIL::Wire` objects. Objects of these types are used
to model netlists. Usually the goal of all synthesis efforts is to convert all modules to a state where the
functionality of the module is implemented only by cells from a given cell library and wires to connect these
cells with each other. Note that module ports are just wires with a special property.
An `RTLIL::Wire` object has the following properties:
- The wire name
- A list of attributes
- A width (buses are just wires with a width more than 1)
- Bus direction (MSb to LSb or vice versa)
- Lowest valid bit index (LSb or MSb depending on bus direction)
- If the wire is a port: port number and direction (input/output/inout)
As with modules, the attributes can be Verilog attributes imported by the Verilog frontend or attributes
assigned by passes.
In Yosys, busses (signal vectors) are represented using a single wire object with a width more than 1. So
Yosys does not convert signal vectors to individual signals. This makes some aspects of RTLIL more complex
but enables Yosys to be used for coarse grain synthesis where the cells of the target architecture operate on
entire signal vectors instead of single bit wires.
In Verilog and VHDL, busses may have arbitrary bounds, and LSb can have either the lowest or the highest
bit index. In RTLIL, bit 0 always corresponds to LSb; however, information from the HDL frontend is
preserved so that the bus will be correctly indexed in error messages, backend output, constraint files, etc.
An `RTLIL::Cell` object has the following properties:
- The cell name and type
- A list of attributes
- A list of parameters (for parametric cells)
- Cell ports and the connections of ports to wires and constants
The connections of ports to wires are coded by assigning an `RTLIL::SigSpec` to each cell port. The
`RTLIL::SigSpec` data type is described in the next section.

#### RTLIL::SigSpec (p.170)

A “signal” is everything that can be applied to a cell port. I.e.
- A bit from a wire (`RTLIL::SigBit`)
1em For example: `mywire[24]`
- A range of bits from a wire (wire variant of `RTLIL::SigChunk`)
1em For example: `mywire, mywire[15:8]`
- Any constant value of arbitrary bit-width (`std::vector<RTLIL::State>>` variant of
`RTLIL::SigChunk`)
1em For example: `1337, 16'b0000010100111001, 1'b1, 1'bx`
The `RTLIL::SigSpec` data type is used to represent signals. It contains a single `RTLIL::SigChunk` or a
vector of `RTLIL::SigBit`. The `RTLIL::Cell` object contains one `RTLIL::SigSpec` for each cell port.
In addition, connections between wires are represented using a pair of `RTLIL::SigSpec` objects. Such pairs
are needed in different locations. Therefore the type name `RTLIL::SigSig` was defined for such a pair.

#### RTLIL::Process (p.170)

When a high-level HDL frontend processes behavioural code it splits it up into data path logic (e.g. the
expression `a + b` is replaced by the output of an adder that takes a and b as inputs) and an `RTLIL::Process`
that models the control logic of the behavioural code. Let’s consider a simple example:
```
module ff_with_en_and_async_reset(clock, reset, enable, d, q);
input clock, reset, enable, d;
output reg q;
always @(posedge clock, posedge reset)
    if (reset)
        q <= 0;
    else if (enable)
        q <= d;
endmodule
```

In this example there is no data path and therefore the `RTLIL::Module` generated by the frontend only
contains a few `RTLIL::Wire` objects and an `RTLIL::Process`. The `RTLIL::Process` in RTLIL syntax:
```
process $proc$ff_with_en_and_async_reset.v:4$1
    assign $0\q[0:0] \q
    switch \reset
        case 1'1
            assign $0\q[0:0] 1'0
        case
            switch \enable
                case 1'1
                    assign $0\q[0:0] \d
                case
            end
    end
    sync posedge \clock
        update \q $0\q[0:0]
```

```
    sync posedge \reset
        update \q $0\q[0:0]
end
```

This `RTLIL::Process` contains two `RTLIL::SyncRule` objects, two `RTLIL::SwitchRule` objects and five
`RTLIL::CaseRule` objects. The wire `$0\q[0:0]` is an automatically created wire that holds the next value
of `\q`. The lines 2..12 describe how `$0\q[0:0]` should be calculated. The lines 13..16 describe how the value
of `$0\q[0:0]` is used to update `\q`.
An `RTLIL::Process` is a container for zero or more `RTLIL::SyncRule` objects and exactly one
`RTLIL::CaseRule` object, which is called the root case.
An `RTLIL::SyncRule` object contains an (optional) synchronization condition (signal and edge-type), zero
or more assignments (`RTLIL::SigSig`), and zero or more memory writes (`RTLIL::MemWriteAction`). The
always synchronization condition is used to break combinatorial loops when a latch should be inferred instead.
An `RTLIL::CaseRule` is a container for zero or more assignments (`RTLIL::SigSig`) and zero or
more `RTLIL::SwitchRule` objects. An `RTLIL::SwitchRule` objects is a container for zero or more
`RTLIL::CaseRule` objects.
In the above example the lines 2..12 are the root case. Here `$0\q[0:0]` is first assigned the old value `\q`
as default value (line 2). The root case also contains an `RTLIL::SwitchRule` object (lines 3..12). Such an
object is very similar to the C switch statement as it uses a control signal (`\reset` in this case) to determine
which of its cases should be active. The `RTLIL::SwitchRule` object then contains one `RTLIL::CaseRule`
object per case. In this example there is a case 1 for `\reset == 1` that causes `$0\q[0:0]` to be set (lines 4
and 5) and a default case that in turn contains a switch that sets `$0\q[0:0]` to the value of `\d` if `\enable`
is active (lines 6..11).
A case can specify zero or more compare values that will determine whether it matches. Each of the compare
values must be the exact same width as the control signal. When more than one compare value is specified,
the case matches if any of them matches the control signal; when zero compare values are specified, the case
always matches (i.e. it is the default case).
A switch prioritizes cases from first to last: multiple cases can match, but only the first matched case becomes
active. This normally synthesizes to a priority encoder. The parallel_case attribute allows passes to assume
that no more than one case will match, and full_case attribute allows passes to assume that exactly one case
will match; if these invariants are ever dynamically violated, the behavior is undefined. These attributes
are useful when an invariant invisible to the synthesizer causes the control signal to never take certain bit
patterns.
The lines 13..16 then cause `\q` to be updated whenever there is a positive clock edge on `\clock` or `\reset`.
In order to generate such a representation, the language frontend must be able to handle blocking and
nonblocking assignments correctly. However, the language frontend does not need to identify the correct
type of storage element for the output signal or generate multiplexers for the decision tree. This is done by
passes that work on the RTLIL representation. Therefore it is relatively easy to substitute these steps with
other algorithms that target different target architectures or perform optimizations or other transformations
on the decision trees before further processing them.
One of the first actions performed on a design in RTLIL representation in most synthesis scripts is identifying
asynchronous resets. This is usually done using the `proc_arst` pass. This pass transforms the above example
to the following `RTLIL::Process`:
1 The syntax `1'1` in the RTLIL code specifies a constant with a length of one bit (the first `1`), and this bit is a one (the
second `1`).
```
process $proc$ff_with_en_and_async_reset.v:4$1
    assign $0\q[0:0] \q
    switch \enable
        case 1'1
            assign $0\q[0:0] \d
        case
    end
    sync posedge \clock
        update \q $0\q[0:0]
    sync high \reset
        update \q 1'0
end
```

This pass has transformed the outer `RTLIL::SwitchRule` into a modified `RTLIL::SyncRule` object for the `\`
`reset` signal. Further processing converts the `RTLIL::Process` into e.g. a d-type flip-flop with asynchronous
reset and a multiplexer for the enable signal:
```
cell $adff $procdff$6
    parameter \ARST_POLARITY 1'1
    parameter \ARST_VALUE 1'0
    parameter \CLK_POLARITY 1'1
    parameter \WIDTH 1
    connect \ARST \reset
    connect \CLK \clock
    connect \D $0\q[0:0]
    connect \Q \q
end
cell $mux $procmux$3
    parameter \WIDTH 1
    connect \A \q
    connect \B \d
    connect \S \enable
    connect \Y $0\q[0:0]
end
```

Different combinations of passes may yield different results. Note that `$adff` and `$mux` are internal cell
types that still need to be mapped to cell types from the target cell library.
Some passes refuse to operate on modules that still contain `RTLIL::Process` objects as the presence of these
objects in a module increases the complexity. Therefore the passes to translate processes to a netlist of
cells are usually called early in a synthesis script. The proc pass calls a series of other passes that together
perform this conversion in a way that is suitable for most synthesis tasks.

#### RTLIL::Memory (p.172)

For every array (memory) in the HDL code an `RTLIL::Memory` object is created. A memory object has the
following properties:
- The memory name
- A list of attributes
- The width of an addressable word
- The size of the memory in number of words
All read accesses to the memory are transformed to `$memrd` cells and all write accesses to `$memwr` cells by
the language frontend. These cells consist of independent read- and write-ports to the memory. Memory
initialization is transformed to `$meminit` cells by the language frontend. The `\MEMID` parameter on these
cells is used to link them together and to the `RTLIL::Memory` object they belong to.
The rationale behind using separate cells for the individual ports versus creating a large multiport memory
cell right in the language frontend is that the separate `$memrd` and `$memwr` cells can be consolidated using
resource sharing. As resource sharing is a non-trivial optimization problem where different synthesis tasks
can have different requirements it lends itself to do the optimisation in separate passes and merge the
`RTLIL::Memory` objects and `$memrd` and `$memwr` cells to multiport memory blocks after resource sharing is
completed.
The memory pass performs this conversion and can (depending on the options passed to it) transform the
memories directly to d-type flip-flops and address logic or yield multiport memory blocks (represented using
`$mem` cells).
See Memories for details about the memory cell types.

## 4.3 Working with the Yosys codebase (p.173)

This section goes into additional detail on the Yosys source code and git repository. This information is not
needed for simply using Yosys, but may be of interest for developers looking to customise Yosys builds.

### 4.3.1 Writing extensions (p.173)

This chapter contains some bits and pieces of information about programming yosys extensions. Don’t be
afraid to ask questions on the YosysHQ Discourse.

#### Quick guide (p.173)

Code examples from this section are included in the `docs/source/code_examples/extensions` directory of
the Yosys source code.

#### Program components and data formats (p.173)

See The RTL Intermediate Language (RTLIL) document for more information about the internal data storage
format used in Yosys and the classes that it provides.
This document will focus on the much simpler version of RTLIL left after the commands `proc` and `memory`
(or `memory -nomap`):
RTLIL::Cell
RTLIL::Design 1 N RTLIL::Module RTLIL::Wire
Fig. 4.5: Simplified RTLIL entity-relationship diagram without memories and processes
It is possible to only work on this simpler version:
```
for (RTLIL :: Module * module: design -> selected_modules() {
    if (module -> has_memories_warn() || module -> has_processes_warn())
        continue;
    ....
}
```

When trying to understand what a command does, creating a small test case to look at the output of `dump`
and `show` before and after the command has been executed can be helpful. Selections has more information
on using these commands.

#### Creating a command (p.174)

Let’s create a very simple test command which prints the arguments we called it with, and lists off the
current design’s modules.
Listing 4.1: Example command `my_cmd` from `my_cmd.cc`
```
# include "kernel/yosys.h"
USING_YOSYS_NAMESPACE
struct MyPass: public Pass {
    MyPass(): Pass("my_cmd", "just a simple test" ) { }
    void execute(std :: vector < std :: string > args, RTLIL :: Design * design) override
    {
        log("Arguments to my_cmd: \n " );
        for (auto & arg: args)
            log(" %s \n " , arg);
        log("Modules in current design: \n " );
        for (auto mod: design -> modules())
            log(" %s (%d wires, %d cells) \n " , mod,
                    GetSize(mod -> wires()), GetSize(mod -> cells()));
    }
} MyPass;
```

Note that we are making a global instance of a class derived from `Yosys::Pass`, which we get by including
`kernel/yosys.h`.

#### Compiling to a plugin (p.174)

Yosys can be extended by adding additional C++ code to the Yosys code base, or by loading plugins into
Yosys. For maintainability it is generally recommended to create plugins.
The following command compiles our example `my_cmd` to a Yosys plugin:
```
yosys-config --exec --cxx --cxxflags --ldflags \
-o my_cmd.so -shared my_cmd.cc --ldlibs
```

Or shorter:
```
yosys-config --build my_cmd.so my_cmd.cc
```

Running Yosys with the `-m` option allows the plugin to be used. Here’s a quick example that also uses the
`-p` option to run `my_cmd foo bar`.
```
$yosys -m ./my_cmd.so -p 'my_cmd foo bar'
-- Running command `my_cmd foo bar' --
Arguments to my_cmd:
  my_cmd
  foo
  bar
Modules in current design:
```


#### Creating modules from scratch (p.175)

Let’s create the following module using the RTLIL API:
Listing 4.2: absval_ref.v
```verilog
module absval_ref(input signed [3: 0 ] a, output [3: 0 ] y);
        assign y= a[3] ? -a: a;
endmodule
```

We’ll do the same as before and format it as a a `Yosys::Pass`.
Listing 4.3: `test1` - creating the absval module, from `my_cmd.cc`
```
struct Test1Pass: public Pass {
    Test1Pass(): Pass("test1", "creating the absval module" ) { }
    void execute(std :: vector < std :: string > , RTLIL :: Design * design) override
    {
        if (design -> has(" \\absval") != 0)
            log_error("A module with the name absval already exists! \n " );
        RTLIL :: Module * module= design -> addModule(" \\absval" );
        log("Name of this module: %s \n ", module );
        RTLIL :: Wire * a= module -> addWire(" \\a", 4 );
        a -> port_input= true;
        a -> port_id= 1;
        RTLIL :: Wire * y= module -> addWire(" \\y", 4 );
        y -> port_output= true;
        y -> port_id= 2;
        RTLIL :: Wire * a_inv= module -> addWire(NEW_ID, 4 );
        module -> addNeg(NEW_ID, a, a_inv, true );
        module -> addMux(NEW_ID, a, a_inv, RTLIL :: SigSpec(a, 3 ), y);
        module -> fixup_ports();
    }
} Test1Pass;
$yosys -m ./my_cmd.so -p 'test1' -Q
-- Running command `test1' --
Name of this module: absval
```

And if we look at the schematic for this new module we see the following:
A
$2 $3
a A Y B Y y
$neg $mux
S
3:3 - 0:0
absval
Fig. 4.6: Output of `yosys -m ./my_cmd.so -p 'test1; show'`

#### Modifying modules (p.176)

Most commands modify existing modules, not create new ones.
When modifying existing modules, stick to the following DOs and DON’Ts:
- Do not remove wires. Simply disconnect them and let a successive `clean` command worry about
removing it.
- Use `module->fixup_ports()` after changing the `port_*` properties of wires.
- You can safely remove cells or change the `connections` property of a cell, but be careful when changing
the size of the `SigSpec` connected to a cell port.
- Use the `SigMap` helper class (see next section) when you need a unique handle for each signal bit.

#### Using the SigMap helper class (p.176)

Consider the following module:
Listing 4.4: `sigmap_test.v`
```verilog
module test(input a, output x, y);
        assign x= a, y= a;
endmodule
```

In this case `a`, `x`, and `y` are all different names for the same signal. However:
```
RTLIL :: SigSpec a(module -> wire(" \\a" )), x(module -> wire(" \\x" )),
                                      y(module -> wire(" \\y" ));
log("%d %d %d \n " , a == x, x == y, y == a); // will print "0 0 0"
```

The `SigMap` helper class can be used to map all such aliasing signals to a unique signal from the group
(usually the wire that is directly driven by a cell or port).
```
SigMap sigmap (module );
log("%d %d %d \n " , sigmap(a) == sigmap(x), sigmap(x) == sigmap(y),
                  sigmap(y) == sigmap(a)); // will print "1 1 1"
```


#### Printing log messages (p.177)

The `log()` function is a `printf()` -like function that can be used to create log messages.
Use `log_signal()` to create a C-string for a SigSpec object:
```
log("Mapped signal x: %s \n " , log_signal(sigmap(x)));
```

The pointer returned by `log_signal()` is automatically freed by the log framework at a later time.
Use `log_header()` and `log_push()` /`log_pop()` to structure log messages:
```
log_header(design, "Doing important stuff! \n " );
log_push();
for (int i= 0 ; i < 10 ; i ++)
    log("Log message #%d.\n " , i);
log_pop();
```


#### Error handling (p.177)

Use `log_error()` to report a non-recoverable error:
```
if (design -> modules.count(module -> name) != 0)
    log_error("A module with the name %s already exists! \n ", module );
```

Use `log_cmd_error()` to report a recoverable error:
```
if (design -> selection().empty())
    log_cmd_error("This command can't operator on an empty selection! \n " );
```

Use `log_assert()` and `log_abort()` instead of `assert()` and `abort()`.

#### The “stubnets” example module (p.177)

The following is the complete code of the “stubnets” example module. It is included in the Yosys source
distribution under `docs/source/code_examples/stubnets`.
Listing 4.5: `stubnets.cc`
```
// This is free and unencumbered software released into the public domain.
//
// Anyone is free to copy, modify, publish, use, compile, sell, or
// distribute this software, either in source code form or as a compiled
// binary, for any purpose, commercial or non-commercial, and by any
// means.
# include "kernel/yosys.h"
# include "kernel/sigtools.h"
# include <string>
```

```
# include <map>
# include <set>
USING_YOSYS_NAMESPACE
PRIVATE_NAMESPACE_BEGIN
// this function is called for each module in the design
static void find_stub_nets(RTLIL :: Design * design, RTLIL :: Module * module, bool report_
  bits)
{
        // use a SigMap to convert nets to a unique representation
        SigMap sigmap (module );
        // count how many times a single-bit signal is used
        std :: map < RTLIL :: SigBit, int > bit_usage_count;
        // count output lines for this module (needed only for summary output at the end)
        int line_count= 0;
        log("Looking for stub wires in module %s: \n ", module );
        // For all ports on all cells
        for (auto & cell_iter: module -> cells_)
        for (auto & conn: cell_iter.second -> connections())
        {
                // Get the signals on the port
                // (use sigmap to get a uniqe signal name)
                RTLIL :: SigSpec sig= sigmap(conn.second);
                // add each bit to bit_usage_count, unless it is a constant
                for (auto & bit: sig)
                        if (bit.wire != NULL)
                               bit_usage_count[bit] ++;
        }
        // for each wire in the module
        for (auto & wire_iter: module -> wires_)
        {
                RTLIL :: Wire * wire= wire_iter.second;
                // .. but only selected wires
                if (! design -> selected(module , wire))
                        continue;
                // add +1 usage if this wire actually is a port
                int usage_offset= wire -> port_id > 0 ? 1: 0;
                // we will record which bits of the (possibly multi-bit) wire are stub
  signals
                std :: set < int > stub_bits;
                // get a signal description for this wire and split it into separate bits
```

```
                RTLIL :: SigSpec sig= sigmap(wire);
                // for each bit (unless it is a constant):
                // check if it is used at least two times and add to stub_bits otherwise
                for (int i= 0 ; i < GetSize(sig); i ++)
                        if (sig[i].wire != NULL && (bit_usage_count[sig[i]] + usage_
  offset) < 2)
                               stub_bits.insert(i);
                // continue if no stub bits found
                if (stub_bits.size() == 0)
                        continue;
                // report stub bits and/or stub wires, don't report single bits
                // if called with report_bits set to false.
                if (GetSize(stub_bits) == GetSize(sig)) {
                        log(" found stub wire: %s \n " , wire);
                } else {
                        if (! report_bits)
                               continue;
                        std :: string bits;
                        for (int bit: stub_bits)
                               bits += stringf("%s%d" , bit == * stub_bits.begin() ? "":
  ", " , bit);
                        log(" found wire with stub bits: %s [%s] \n " , wire, bits);
                }
                // we have outputted a line, increment summary counter
                line_count ++;
        }
        // report summary
        if (report_bits)
                log(" found %d stub wires or wires with stub bits.\n " , line_count);
        else
                log(" found %d stub wires.\n " , line_count);
}
// each pass contains a singleton object that is derived from Pass
struct StubnetsPass: public Pass {
        StubnetsPass(): Pass("stubnets" ) { }
        void execute(std :: vector < std :: string > args, RTLIL :: Design * design) override
        {
                // variables to mirror information from passed options
                bool report_bits= 0;
                log_header(design, "Executing STUBNETS pass (find stub nets).\n " );
                // parse options
                size_t argidx;
                for (argidx= 1 ; argidx < args.size(); argidx ++ ) {
                        std :: string arg= args[argidx];
```

```
                        if (arg == "-report_bits" ) {
                               report_bits= true;
                               continue;
                        }
                        break;
                }
                // handle extra options (e.g. selection)
                extra_args(args, argidx, design);
                // call find_stub_nets() for each module that is either
                // selected as a whole or contains selected objects.
                for (auto & it: design -> modules_)
                        if (design -> selected_module(it.first))
                               find_stub_nets(design, it.second, report_bits);
        }
} StubnetsPass;
PRIVATE_NAMESPACE_END
```

Listing 4.6: `Makefile`
```
include ../../../common.mk
.PHONY: all dots examples
all: dots examples
dots:
examples: test
.PHONY: test
test: stubnets.so
        @ $(YOSYS) -ql test1.log -m ./stubnets.so test.v -p "stubnets" >/dev/null 2 >& 1
        @ $(YOSYS) -ql test2.log -m ./stubnets.so test.v -p "opt; stubnets" >/dev/null 2 >&
  1
        @ $(YOSYS) -ql test3.log -m ./stubnets.so test.v -p "techmap; opt; stubnets -
  report_bits" >/dev/null 2 >& 1
stubnets.so: stubnets.cc
        @ $(YOSYS_CONFIG) --exec --cxx --cxxflags --ldflags -o $@ -shared $^ --ldlibs >/
  dev/null 2 >& 1
.PHONY: clean
clean:
        @rm -f test1.log test2.log test3.log
        @rm -f stubnets.so stubnets.d
```

Listing 4.7: `test.v`
```verilog
module uut(in1, in2, in3, out1, out2);
input [8: 0 ] in1, in2, in3;
output [8: 0 ] out1, out2;
```

```
assign out1= in1 + in2 + (in3 >> 4 );
endmodule
```


### 4.3.2 Compiling with Verific library (p.181)

The easiest way to get Yosys with Verific support is to contact YosysHQ for a Tabby CAD Suite evaluation
license and download link. The TabbyCAD Suite includes additional patches and a custom extensions library
in order to get the most out of the Verific parser when using Yosys.
If you already have a license for the Verific parser, in either source or binary form, you may be able to
compile Yosys with partial Verific support yourself.

#### The Yosys-Verific patch (p.181)

YosysHQ maintains and develops a patch for Verific in order to better integrate with Yosys and to provide
features required by some of the formal verification front-end tools. To license this patch for your own Yosys
builds, contact YosysHQ.
**Warning:**
While synthesis from RTL may be possible without this patch, YosysHQ provides no guarantees of
correctness and is unable to provide support.
We recommend against using unpatched Yosys+Verific builds in conjunction with the formal verification
front-end tools unless you are familiar with their inner workings. There are cases where the tools will appear
to work, while producing incorrect results.
**Note:**
Some of the formal verification front-end tools may not be fully supported without the full TabbyCAD
suite. If you want to use these tools, including SBY, make sure to ask us if the Yosys-Verific patch is
right for you.

#### Compile options (p.181)

To enable Verific support, set the `YOSYS_VERIFIC_DIR` CMake variable to point to the location where the
library is located, e.g.
```
cmake -B build . -DYOSYS_VERIFIC_DIR="/usr/local/src/verific_lib"
```

During building, CMake will attempt to automatically detect available Verific library components to en-
able the corresponding compile-time option in Yosys. This can be overridden by manually setting the
`YOSYS_VERIFIC_FEATURES` CMake variable. This variable should contain a semi-colon separated list, e.g.
`-DYOSYS_VERIFIC_FEATURES="systemverilog;hier_tree"`. The table below lists the features available to
Yosys.
Feature Directory Description
systemverilog verilog SystemVerilog support
vhdl vhdl VHDL support
hier_tree hier_tree Hierarchy tree support
extensions extensions YosysHQ specific extensions support
edif edif EDIF support
liberty synlib Liberty file support
**Note:**
The YosysHQ specific extensions are only available with the TabbyCAD suite.

#### Required Verific features (p.182)

The following features, along with their corresponding Yosys build parameters, are required for the Yosys-
Verific patch:
- RTL elaboration with
– SystemVerilog with `systemverilog`, and/or
– VHDL support with `vhdl`.
- Hierarchy tree support and static elaboration with `hier_tree`.
Please be aware that the following Verific configuration build parameter needs to be enabled in order to
create the fully supported build:
```
database/DBCompileFlags.h:
    DB_PRESERVE_INITIAL_VALUE
```

**Note:**
Yosys+Verific builds may compile without these features, but we provide no guarantees and cannot offer
support if they are disabled or the Yosys-Verific patch is not used.

#### Optional Verific features (p.182)

The following Verific features are available with TabbyCAD and will be automatically enabled in Yosys
builds if the listed directory is included in the `YOSYS_VERIFIC_DIR`:
- EDIF support with `edif` directory, and
- Liberty file support with `synlib` directory.

#### Partially supported builds (p.182)

This section describes Yosys+Verific configurations which we have confirmed as working in the past, however
they are not a part of our regular tests so we cannot guarantee they are still functional.
To be able to compile Yosys with Verific, the Verific library must have support for at least one HDL language
with RTL elaboration enabled. The following table lists a series of build configurations which are possible,
but only provide a limited subset of features. Please note that support is limited without YosysHQ specific
extensions of Verific library.
Features `YOSYS_VERIFIC_FEATURES`
SystemVerilog + RTL elaboration systemverilog
VHDL + RTL elaboration vhdl
SystemVerilog + VHDL + RTL elaboration systemverilog;vhdl
SystemVerilog + RTL elaboration + Static elaboration + Hier tree systemver-
ilog;vhdl;hier_tree
VHDL + RTL elaboration + Static elaboration + Hier tree vhdl;hier_tree
SystemVerilog + VHDL + RTL elaboration + Static elaboration + Hier systemver-
tree ilog;vhdl;hier_tree
**Note:**
In case your Verific build has EDIF and/or Liberty support, you can enable those options. These are not
mentioned above for simplification.

### 4.3.3 Writing a new backend using FunctionalIR (p.183)


#### What is FunctionalIR (p.183)

To simplify the writing of backends for functional languages or similar targets, Yosys provides an alternative
intermediate representation called FunctionalIR which maps more directly on those targets.
FunctionalIR represents the design as a function `(inputs, current_state) -> (outputs, next_state)`.
This function is broken down into a series of assignments to variables. Each assignment is a simple operation,
such as an addition. Complex operations are broken up into multiple steps. For example, an RTLIL addition
will be translated into a sign/zero extension of the inputs, followed by an addition.
Like SSA form, each variable is assigned to exactly once. We can thus treat variables and assignments
as equivalent and, since this is a graph-like representation, those variables are also called “nodes”. Unlike
RTLIL’s cells and wires representation, this representation is strictly ordered (topologically sorted) with
definitions preceding their use.
Every node has a “sort” (the FunctionalIR term for what might otherwise be called a “type”). The sorts
available are
- `bit[n]` for an `n` -bit bitvector, and
- `memory[n,m]` for an immutable array of `2**n` values of sort `bit[m]`.
In terms of actual code, Yosys provides a class `Functional::IR` that represents a design in FunctionalIR.
`Functional::IR::from_module` generates an instance from an RTLIL module. The entire design is stored
as a whole in an internal data structure. To access the design, the `Functional::Node` class provides a
reference to a particular node in the design. The `Functional::IR` class supports the syntax `for(auto node`
`: ir)` to iterate over every node.
`Functional::IR` also keeps track of inputs, outputs and states. By a “state” we mean a pair of a “current
state” input and a “next state” output. One such pair is created for every register and for every memory.
Every input, output and state has a name (equal to their name in RTLIL), a sort and a kind. The kind
field usually remains as the default value `$input`, `$output` or `$state`, however some RTLIL cells such as
`$assert` or `$anyseq` generate auxiliary inputs/outputs/states that are given a different kind to distinguish
them from ordinary RTLIL inputs/outputs/states.
- To access an individual input/output/state, use `ir.input(name, kind)`, `ir.output(name, kind)` or
`ir.state(name, kind)`. `kind` defaults to the default kind.
- To iterate over all inputs/outputs/states of a certain kind, methods `ir.inputs`, `ir.outputs`, `ir.`
`states` are provided. Their argument defaults to the default kinds mentioned.
- To iterate over inputs/outputs/states of any kind, use `ir.all_inputs`, `ir.all_outputs` and `ir.`
`all_states`.
- Outputs have a node that indicate the value of the output, this can be retrieved via `output.value()`.
- States have a node that indicate the next value of the state, this can be retrieved via
`state.next_value()`. They also have an initial value that is accessed as either `state.`
`initial_value_signal()` or `state.initial_value_memory()`, depending on their sort.
Each node has a “function”, which defines its operation (for a complete list of functions and a specifica-
tion of their operation, see `functional.h`). Functions are represented as an enum `Functional::Fn` and
the function field can be accessed as `node.fn()`. Since the most common operation is a switch over the
function that also accesses the arguments, the `Node` class provides a method `visit` that implements the visi-
tor pattern. For example, for an addition node `node` with arguments `n1` and `n2`, `node.visit(visitor)`
would call `visitor.add(node, n1, n2)`. Thus typically one would implement a class with a method
for every function. Visitors should inherit from either `Functional::AbstractVisitor<ReturnType>` or
`Functional::DefaultVisitor<ReturnType>`. The former will produce a compiler error if a case is unhan-
dled, the latter will call `default_handler(node)` instead. Visitor methods should be marked as `override`
to provide compiler errors if the arguments are wrong.

#### Utility classes (p.184)

`functional.h` also provides utility classes that are independent of the main FunctionalIR representation but
are likely to be useful for backends.
`Functional::Writer` provides a simple formatting class that wraps a `std::ostream` and provides the fol-
lowing methods:
- `writer << value` wraps `os << value`.
- `writer.print(fmt, value0, value1, value2, ...)` replaces `{0}`, `{1}`, `{2}`, etc in the string `fmt`
with `value0`, `value1`, `value2`, resp. Each value is formatted using `os << value`. It is also possible to
write `{}` to refer to one past the last index, i.e. `{1} {} {} {7} {}` is equivalent to `{1} {2} {3} {7}`
`{8}`.
- `writer.print_with(fn, fmt, value0, value1, value2, ...)` functions much the same as `print`
but it uses `os << fn(value)` to print each value and falls back to `os << value` if `fn(value)` is not
legal.
`Functional::Scope` keeps track of variable names in a target language. It is used to translate between
different sets of legal characters and to avoid accidentally re-defining identifiers. Users should derive a class
from `Scope` and supply the following:
- `Scope<Id>` takes a template argument that specifies a type that’s used to uniquely distinguish variables.
Typically this would be `int` (if variables are used for `Functional::IR` nodes) or `IdString`.
- The derived class should provide a constructor that calls `reserve` for every reserved word in the target
language.
- A method `bool is_character_legal(char c, int index)` has to be provided that returns `true` iff
`c` is legal in an identifier at position `index`.
Given an instance `scope` of the derived class, the following methods are then available:
- `scope.reserve(std::string name)` marks the given name as being in-use
- `scope.unique_name(IdString suggestion)` generates a previously unused name and attempts to
make it similar to `suggestion`.
- `scope(Id id, IdString suggestion)` functions similar to `unique_name`, except that multiple calls
with the same `id` are guaranteed to retrieve the same name (independent of `suggestion`).
`sexpr.h` provides classes that represent and pretty-print s-expressions. S-expressions can be constructed with
`SExpr::list`, for example `SExpr expr = SExpr::list("add", "x", SExpr::list("mul", "y", "z"))`
represents `(add x (mul y z))` (by adding `using SExprUtil::list` to the top of the file, `list` can be used
as shorthand for `SExpr::list`). For prettyprinting, `SExprWriter` wraps an `std::ostream` and provides the
following methods:
- `writer << sexpr` writes the provided expression to the output, breaking long lines and adding appro-
priate indentation.
- `writer.open(sexpr)` is similar to `writer << sexpr` but will omit the last closing parenthesis. Further
arguments can then be added separately with `<<` or `open`. This allows for printing large s-expressions
without needing to construct the whole expression in memory first.
- `writer.open(sexpr, false)` is similar to `writer.open(sexpr)` but further arguments will not be
indented. This is used to avoid unlimited indentation on structures with unlimited nesting.
- `writer.close(n = 1)` closes the last `n` open s-expressions.
- `writer.push()` and `writer.pop()` are used to automatically close s-expressions. `writer.pop()` closes
all s-expressions opened since the last call to `writer.push()`.
- `writer.comment(string)` writes a comment on a separate-line. `writer.comment(string, true)`
appends a comment to the last printed s-expression.
- `writer.flush()` flushes any buffering and should be called before any direct access to the underlying
`std::ostream`. It does not close unclosed parentheses.
- The destructor calls `flush` but also closes all unclosed parentheses.

#### Example: A minimal functional backend (p.185)

At its most basic, there are three steps we need to accomplish for a minimal functional backend.
First, we need to convert our design into FunctionalIR. This is most easily done by calling the
`Functional::IR::from_module()` static method with our top-level module, or iterating over and converting
each of the modules in our design. Second, we need to handle each of the `Functional::Node` s in our design.
Iterating over the `Functional::IR` includes reading the module inputs and current state, but not writing
the results. So our final step is to handle the outputs and next state.
In order to add an output command to Yosys, we implement the `Yosys::Backend` class and provide an
instance of it:
Listing 4.8: Example source code for a minimal functional backend,
```
                 dummy.cc
# include "kernel/functional.h"
# include "kernel/yosys.h"
USING_YOSYS_NAMESPACE
PRIVATE_NAMESPACE_BEGIN
struct FunctionalDummyBackend: public Backend {
        FunctionalDummyBackend(): Backend("functional_dummy", "dump generated
  Functional IR" ) {}
```

```
        void execute(std :: ostream *& f, std :: string filename, std :: vector < std :: string >
  args, RTLIL :: Design * design) override
        {
                // backend pass boiler plate
                log_header(design, "Executing dummy functional backend.\n " );
                size_t argidx= 1;
                extra_args(f, filename, args, argidx, design);
                for (auto module: design -> selected_modules())
                {
                        log("Processing module `%s`.\n ", module -> name);
                        // convert module to FunctionalIR
                        auto ir= Functional :: IR :: from_module(module );
                        * f << "module " << module -> name.str() << " \n ";
                        // write node functions
                        for (auto node: ir)
                               * f << " assign " << node.name().unescape()
                                  << " = " << node.to_string() << " \n ";
                        * f << " \n ";
                        // write outputs and next state
                        for (auto output: ir.outputs())
                               * f << " " << output -> kind.unescape()
                                  << " " << output -> name.unescape()
                                  << " = " << output -> value().name().unescape() << " \n ";
                        for (auto state: ir.states())
                               * f << " " << state -> kind.unescape()
                                  << " " << state -> name.unescape()
                                  << " = " << state -> next_value().name().unescape() <<
  " \n ";
                }
        }
} FunctionalDummyBackend;
PRIVATE_NAMESPACE_END
```

Because we are using the `Backend` class, our `"functional_dummy"` is registered as the
`write_functional_dummy` command. The `execute` method is the part that runs when the user calls
the command, handling any options, preparing the output file for writing, and iterating over selected
modules in the design. Since we don’t have any options here, we set `argidx = 1` and call the `extra_args()`
method. This method will read the command arguments, raising an error if there are any unexpected ones.
It will also assign the pointer `f` to the output file, or stdout if none is given.
**Note:**
For more on adding new commands to Yosys and how they work, refer to Writing extensions.
For this minimal example all we are doing is printing out each node. The `node.name()` method returns an
`RTLIL::IdString`, which we convert for printing with `unescape()`. Then, to print the function of the node,
we use `node.to_string()` which gives us a string of the form `function(args)`. The `function` part is the
result of `Functional::IR::fn_to_string(node.fn())`; while `args` is the zero or more arguments passed to
the function, most commonly the name of another node. Behind the scenes, the `node.to_string()` method
actually wraps `node.visit(visitor)` with a private visitor whose return type is `std::string`.
Finally we iterate over the module’s outputs and states, using `Functional::IROutput::value()` and
`Functional::IRState::next_value()` respectively in order to get the results of the transfer function.

#### Example: Adapting SMT-LIB backend for Rosette (p.187)

This section will introduce the SMT-LIB functional backend (`write_functional_smt2`) and what changes
are needed to work with another s-expression target, Rosette (`write_functional_rosette`).

#### Overview (p.187)

Rosette is a solver-aided programming language that extends Racket with language constructs
for program synthesis, verification, and more. To verify or synthesize code, Rosette compiles it
to logical constraints solved with off-the-shelf SMT solvers.
— https://emina.github.io/rosette/
Rosette, being backed by SMT solvers and written with s-expressions, uses code very similar to the
`write_functional_smt2` output. As a result, the SMT-LIB functional backend can be used as a start-
ing point for implementing a Rosette backend.
Full code listings for the initial SMT-LIB backend and the converted Rosette backend are included in the
Yosys source repository under `backends/functional` as `smtlib.cc` and `smtlib_rosette.cc` respectively.
Note that the Rosette language is an extension of the Racket language; this guide tends to refer to Racket
when talking about the underlying semantics/syntax of the language.
The major changes from the SMT-LIB backend are as follows:
- all of the `Smt` prefixes in names are replaced with `Smtr` to mean `smtlib_rosette`;
- syntax is adjusted for Racket;
- data structures for input/output/state are changed from using `declare-datatype` with statically typed
fields, to using `struct` with no static typing;
- the transfer function also loses its static typing;
- sign/zero extension in Rosette use the output width instead of the number of extra bits, gaining static
typing;
- the single scope is traded for a global scope with local scope for each struct;
- initial state is provided as a constant value instead of a set of assertions;
- and the `-provides` option is introduced to more easily use generated code within Rosette based appli-
cations.

#### Scope (p.187)

Our first addition to the minimal backend above is that for both SMT-LIB and Rosette backends, we are
now targetting real languages which bring with them their own sets of constraints with what we can use
as identifiers. This is where the `Functional::Scope` class described above comes in; by using this class
we can safely rename our identifiers in the generated output without worrying about collisions or illegal
names/characters.
In the SMT-LIB version, the `SmtScope` class implements `Scope<int>`; provides a constructor that iterates
over a list of reserved keywords, calling `reserve` on each; and defines the `is_character_legal` method to
reject any characters which are not allowed in SMT-LIB variable names to then be replaced with underscores
in the output. To use this scope we create an instance of it, and call the `Scope::unique_name()` method to
generate a unique and legal name for each of our identifiers.
In the Rosette version we update the list of legal ascii characters in the `is_character_legal` method to
only those allowed in Racket variable names.
Listing 4.9: diff of `Scope` class
```
-struct SmtScope : public Functional::Scope<int> {
-SmtScope() {
+struct SmtrScope : public Functional::Scope<int> {
+ SmtrScope() {
                 for(const char **p = reserved_keywords; *p != nullptr; p++)
                        reserve(*p);
         }
         bool is_character_legal(char c, int index) override {
-return isascii(c) && (isalpha(c) || (isdigit(c) && index > 0) || strchr(
  "~!@$%^&*_-+=<>.?/", c));
+ return isascii(c) && (isalpha(c) || (isdigit(c) && index > 0) || strchr(
  "@$%^&_+=.", c));
         }
 };
```

For the reserved keywords we trade the SMT-LIB specification for Racket to prevent parts of our design
from accidentally being treated as Racket code. We also no longer need to reserve `pair`, `first`, and `second`.
In `write_functional_smt2` these are used for combining the `(inputs, current_state)` and `(outputs,`
`next_state)` into a single variable. Racket provides this functionality natively with `cons`, which we will see
later.
Listing 4.10: diff of `reserved_keywords` list
```
 const char *reserved_keywords[] = {
- // reserved keywords from the smtlib spec
- ...
+ // reserved keywords from the racket spec
+ ...
   // reserved for our own purposes
- "pair", "Pair", "first", "second",
- "inputs", "state",
+ "inputs", "state", "name",
   nullptr
 };
```

**Note:**
We skip over the actual list of reserved keywords from both the smtlib and racket specifications to save
on space in this document.

#### Sort (p.189)

Next up in `write_functional_smt2` we see the `Sort` class. This is a wrapper for the `Functional::Sort`
class, providing the additional functionality of mapping variable declarations to s-expressions with the
`to_sexpr()` method. The main change from `SmtSort` to `SmtrSort` is a syntactical one with signals rep-
resented as `bitvector` s, and memories as `list` s of signals.
Listing 4.11: diff of `Sort` wrapper
```
         SExpr to_sexpr() const {
                 if(sort.is_memory()) {
-return list("Array", list("_", "BitVec", sort.addr_width()),
  list("_", "BitVec", sort.data_width()));
+ return list("list", list("bitvector", sort.addr_width()), list(
  "bitvector", sort.data_width()));
                 } else if(sort.is_signal()) {
-return list("_", "BitVec", sort.width());
+ return list("bitvector", sort.width());
                 } else {
                        log_error("unknown sort\n");
                 }
         }
```


#### Struct (p.189)

As we saw in the minimal backend above, the `Functional::IR` class tracks the set of inputs, the set of out-
puts, and the set of “state” variables. The SMT-LIB backend maps each of these sets into its own `SmtStruct`,
with each variable getting a corresponding field in the struct and a specified Sort. `write_functional_smt2`
then defines each of these structs as a new `datatype`, with each element being strongly-typed.
In Rosette, rather than defining new datatypes for our structs, we use the native `struct`. We also only
declare each field by name because Racket provides less static typing. For ease of use, we provide the
expected type for each field as comments.
Listing 4.12: diff of `write_definition` method
```
         void write_definition(SExprWriter &w) {
-w.open(list("declare-datatype", name));
-w.open(list());
-w.open(list(name));
-for(const auto &field : fields)
-w << list(field.accessor, field.sort.to_sexpr());
-w.close(3);
+ vector<SExpr> field_list;
+ for(const auto &field : fields) {
+ field_list.emplace_back(field.name);
+ }
+ w.push();
+ w.open(list("struct", name, field_list, "#:transparent"));
+ if (field_names.size()) {
+ for (const auto &field : fields) {
+ auto bv_type = field.sort.to_sexpr();
+ w.comment(field.name + " " + bv_type.to_string());
+ }
```

```
+ }
+ w.pop();
         }
```

Each field is added to the `SmtStruct` with the `insert` method, which also reserves a unique name (or accessor)
within the Scope. These accessors combine the struct name and field name and are globally unique, being
used in the `access` method for reading values from the input/current state.
Listing 4.13: `Struct::access()` method
```
SExpr access (SExpr record, IdString name) {
        size_t i= field_names.at(PooledName(name));
        return list(fields[i].accessor, std :: move(record));
}
```

In Rosette, struct fields are accessed as `<struct_name>-<field_name>` so including the struct name in the
field name would be redundant. For `write_functional_rosette` we instead choose to make field names
unique only within the struct, while accessors are unique across the whole module. We thus modify the class
constructor and `insert` method to support this; providing one scope that is local to the struct (`local_scope`)
and one which is shared across the whole module (`global_scope`), leaving the `access` method unchanged.
Listing 4.14: diff of struct constructor
```
-SmtStruct(std::string name, SmtScope &scope) : scope(scope), name(name) {}
-void insert(PooledName field_name, SmtSort sort) {
+ SmtrStruct(std::string name, SmtrScope &scope) : global_scope(scope), local_
  scope(), name(name) {}
+ void insert(PooledName field_name, SmtrSort sort) {
                 field_names(field_name);
-auto accessor = scope.unique_name("\\" + name + "_" + field_name.
  unescape());
-fields.emplace_back(Field{sort, accessor});
+ auto base_name = local_scope.unique_name(field_name);
+ auto accessor = name + "-" + base_name;
+ global_scope.reserve(accessor);
+ fields.emplace_back(Field{sort, accessor, base_name});
         }
```

Finally, `SmtStruct` also provides a `write_value` template method which calls a provided function on each
element in the struct. This is used later for assigning values to the output/next state pair. The only change
here is to remove the check for zero-argument constructors since this is not necessary with Rosette `struct` s.
Listing 4.15: diff of `write_value` method
```
         template<typename Fn> void write_value(SExprWriter &w, Fn fn) {
-if(field_names.empty()) {
-// Zero-argument constructors in SMTLIB must not be called as
  functions.
-w << name;
-} else {
-w.open(list(name));
-for(auto field_name : field_names) {
-w << fn(field_name);
```

```
-w.comment(field_name.unescape(), true);
-}
-w.close();
+ w.open(list(name));
+ for(auto field_name : field_names) {
+ w << fn(field_name);
+ w.comment(field_name.unescape(), true);
                 }
+ w.close();
         }
```


#### PrintVisitor (p.191)

Remember in the minimal backend we converted nodes into strings for writing using the `node.to_string()`
method, which wrapped `node.visit()` with a private visitor. We now want a custom visitor which can
convert nodes into s-expressions. This is where the `PrintVisitor` comes in, implementing the abstract
`Functional::AbstractVisitor` class with a return type of `SExpr`. For most functions, the Rosette output
is very similar to the corresponding SMT-LIB function with minor adjustments for syntax.
Listing 4.16: portion of `Functional::AbstractVisitor` imple-
mentation diff showing similarities
```
         SExpr logical_shift_left(Node, Node a, Node b) override { return list("bvshl",
  n(a), extend(n(b), b.width(), a.width())); }
         SExpr logical_shift_right(Node, Node a, Node b) override { return list("bvlshr",
   n(a), extend(n(b), b.width(), a.width())); }
         SExpr arithmetic_shift_right(Node, Node a, Node b) override { return list(
  "bvashr", n(a), extend(n(b), b.width(), a.width())); }
-SExpr mux(Node, Node a, Node b, Node s) override { return list("ite", to_
  bool(n(s)), n(b), n(a)); }
-SExpr constant(Node, RTLIL::Const const &value) override { return smt_
  const(value); }
-SExpr memory_read(Node, Node mem, Node addr) override { return list("select",
  n(mem), n(addr)); }
-SExpr memory_write(Node, Node mem, Node addr, Node data) override { return list(
  "store", n(mem), n(addr), n(data)); }
+ SExpr mux(Node, Node a, Node b, Node s) override { return list("if", to_
  bool(n(s)), n(b), n(a)); }
+ SExpr constant(Node, RTLIL::Const const& value) override { return list("bv",
  smt_const(value), value.size()); }
+ SExpr memory_read(Node, Node mem, Node addr) override { return list("list-ref-bv
  ", n(mem), n(addr)); }
+ SExpr memory_write(Node, Node mem, Node addr, Node data) override { return list(
  "list-set-bv", n(mem), n(addr), n(data)); }
```

However there are some differences in the two formats with regards to how booleans are handled, with
Rosette providing built-in functions for conversion.
Listing 4.17: portion of `Functional::AbstractVisitor` imple-
mentation diff showing differences
```
SExpr from_bool(SExpr &&arg) {
```

```
-return list("ite", std::move(arg), "#b1", "#b0");
+ return list("bool->bitvector", std::move(arg));
         }
         SExpr to_bool(SExpr &&arg) {
-return list("=", std::move(arg), "#b1");
+ return list("bitvector->bool", std::move(arg));
         }
```

Of note here is the rare instance of the Rosette implementation gaining static typing rather than losing it.
Where SMT_LIB calls zero/sign extension with the number of extra bits needed (given by `out_width -`
`a.width()`), Rosette instead specifies the type of the output (given by `list("bitvector", out_width)`).
Listing 4.18: zero/sign extension implementation diff
```
-SExpr zero_extend(Node, Node a, int out_width) override { return list(list("_",
  "zero_extend", out_width - a.width()), n(a)); }
-SExpr sign_extend(Node, Node a, int out_width) override { return list(list("_",
  "sign_extend", out_width - a.width()), n(a)); }
+ SExpr zero_extend(Node, Node a, int out_width) override { return list("zero-
  extend", n(a), list("bitvector", out_width)); }
+ SExpr sign_extend(Node, Node a, int out_width) override { return list("sign-
  extend", n(a), list("bitvector", out_width)); }
```

**Note:**
Be sure to check the source code for the full list of differences here.

#### Module (p.192)

With most of the supporting classes out of the way, we now reach our three main steps from the minimal
backend. These are all handled by the `SmtModule` class, with the mapping from RTLIL module to Func-
tionalIR happening in the constructor. Each of the three `SmtStruct` s; inputs, outputs, and state; are also
created in the constructor, with each value in the corresponding lists in the IR being `insert` ed.
Listing 4.19: `SmtModule` constructor
```
      SmtModule(Module * module)
              : ir(Functional :: IR :: from_module(module ))
              , scope()
              , name(scope.unique_name(module -> name))
              , input_struct(scope.unique_name(module -> name.str() + "_Inputs" ), scope)
              , output_struct(scope.unique_name(module -> name.str() + "_Outputs" ),
scope)
              , state_struct(scope.unique_name(module -> name.str() + "_State" ), scope)
      {
              scope.reserve(name + "-initial" );
              for (auto input: ir.inputs())
                      input_struct.insert(input -> name, input -> sort);
              for (auto output: ir.outputs())
                      output_struct.insert(output -> name, output -> sort);
              for (auto state: ir.states())
```

```
                state_struct.insert(state -> name, state -> sort);
}
```

Since Racket uses the `-` to access struct fields, the `SmtrModule` instead uses an underscore for the name of
the initial state.
Listing 4.20: diff of `Module` constructor
```
-scope.reserve(name + "-initial");
+ scope.reserve(name + "_initial");
+ if (assoc_list_helpers) {
+ input_helper_name = scope.unique_name(module->name.str() + "_
  inputs_helper");
+ scope.reserve(*input_helper_name);
+ output_helper_name = scope.unique_name(module->name.str() + "_
  outputs_helper");
+ scope.reserve(*output_helper_name);
+ }
```

The `write` method is then responsible for writing the FunctionalIR to the output file, formatted for the
corresponding backend. `SmtModule::write()` breaks the output file down into four parts: defining the
three structs, declaring the `pair` datatype, defining the transfer function `(inputs, current_state) ->`
`(outputs, next_state)` with `write_eval`, and declaring the initial state with `write_initial`. The only
change for the `SmtrModule` is that the `pair` declaration isn’t needed.
Listing 4.21: diff of `Module::write()` method
```
         void write(std::ostream &out)
         {
                 SExprWriter w(out);
                 input_struct.write_definition(w);
                 output_struct.write_definition(w);
                 state_struct.write_definition(w);
-w << list("declare-datatypes",
-list(list("Pair", 2)),
-list(list("par", list("X", "Y"), list(list("pair", list("first",
   "X"), list("second", "Y"))))));
+ if (use_assoc_list_helpers) {
+ write_assoc_list_helpers(w);
+ }
```

The `write_eval` method is where the FunctionalIR nodes, outputs, and next state are handled. Just
as with the minimal backend, we iterate over the nodes with `for(auto n : ir)`, and then use the
`Struct::write_value()` method for the `output_struct` and `state_struct` to iterate over the outputs
and next state respectively.
Listing 4.22: iterating over FunctionalIR nodes in
```
 SmtModule::write_eval()
for (auto n: ir)
        if (! inlined(n)) {
```

```
                             w.open(list("let" , list(list(node_to_sexpr(n), n.
visit(visitor)))), false );
                             w.comment(SmtSort(n.sort()).to_sexpr().to_string(),
true );
                      }
```

The main differences between our two backends here are syntactical. First we change the `define-fun` for
the Racket style `define` which drops the explicitly typed inputs/outputs. And then we change the final
result from a `pair` to the native `cons` which acts in much the same way, returning both the `outputs` and
the `next_state` in a single variable.
Listing 4.23: diff of `Module::write_eval()` transfer function dec-
laration
```
-w.open(list("define-fun", name,
-list(list("inputs", input_struct.name),
-list("state", state_struct.name)),
-list("Pair", output_struct.name, state_struct.name)));
+ w.open(list("define", list(name, "inputs", "state")));
```

Listing 4.24: diff of output/next state handling
```
                 Module::write_eval()
-w.open(list("pair"));
+ w.open(list("cons"));
                 output_struct.write_value(w, [&](IdString name) { return node_to_
  sexpr(ir.output(name).value()); });
                 state_struct.write_value(w, [&](IdString name) { return node_to_
  sexpr(ir.state(name).next_value()); });
                 w.pop();
```

For the `write_initial` method, the SMT-LIB backend uses `declare-const` and `assert` s which must always
hold true. For Rosette we instead define the initial state as any other variable that can be used by external
code. This variable, `[name]_initial`, can then be used in the `[name]` function call; allowing the Rosette
code to be used in the generation of the `next_state`, whereas the SMT-LIB code can only verify that a
given `next_state` is correct.
Listing 4.25: diff of `Module::write_initial()` method
```
         void write_initial(SExprWriter &w)
         {
-std::string initial = name + "-initial";
-w << list("declare-const", initial, state_struct.name);
+ w.push();
+ auto initial = name + "_initial";
+ w.open(list("define", initial));
+ w.open(list(state_struct.name));
                 for (auto state : ir.states()) {
-if(state->sort.is_signal())
-w << list("assert", list("=", state_struct.
  access(initial, state->name), smt_const(state->initial_value_signal())));
-else if(state->sort.is_memory()) {
```

```
+ if (state->sort.is_signal())
+ w << list("bv", smt_const(state->initial_value_
  signal()), state->sort.width());
+ else if (state->sort.is_memory()) {
                                const auto &contents = state->initial_value_memory();
+ w.open(list("list"));
                                for(int i = 0; i < 1<<state->sort.addr_width(); i++) {
-auto addr = smt_const(RTLIL::Const(i, state->
  sort.addr_width()));
-w << list("assert", list("=", list("select",
  state_struct.access(initial, state->name), addr), smt_const(contents[i])));
+ w << list("bv", smt_const(contents[i]), state->
  sort.data_width());
                                }
+ w.close();
                        }
                 }
+ w.pop();
+ }
+
```


#### Backend (p.195)

The final part is the `Backend` itself, with much of the same boiler plate as the minimal backend. The main
difference is that we use the Module to perform the actual processing.
Listing 4.26: The `FunctionalSmtBackend`
```
struct FunctionalSmtBackend: public Backend {
        FunctionalSmtBackend(): Backend("functional_smt2", "Generate SMT-LIB from
  Functional IR" ) {}
        void help() override { log(" \n " ); log("Functional SMT Backend.\n " ); log(" \n " ); }
        void execute(std :: ostream *& f, std :: string filename, std :: vector < std :: string >
  args, RTLIL :: Design * design) override
        {
                log_header(design, "Executing Functional SMT Backend.\n " );
                size_t argidx= 1;
                extra_args(f, filename, args, argidx, design);
                for (auto module: design -> selected_modules()) {
                        log("Processing module `%s`.\n ", module -> name);
                        SmtModule smt (module );
                        smt.write(* f);
                }
        }
} FunctionalSmtBackend;
```

There are two additions here for Rosette. The first is that the output file needs to start with the `#lang`
definition which tells the compiler/interpreter that we want to use the Rosette language module. The second
is that the `write_functional_rosette` command takes an optional argument, `-provides`. If this argument
is given, then the output file gets an additional line declaring that everything in the file should be exported
for use; allowing the file to be treated as a Racket package with structs and mapping function available for
use externally.
Listing 4.27: relevant portion of diff of `Backend::execute()`
method
```
+ *f << "#lang rosette/safe\n";
+ if (provides) {
+ *f << "(provide (all-defined-out))\n";
+ }
```


### 4.3.4 Identifying the root cause of bugs (p.196)

This document references Yosys internals and is intended for people interested in solving or investigating
Yosys bugs. This also applies if you are using a fuzzing tool; fuzzers have a tendency to find many variations
of the same bug, so identifying the root cause is important for avoiding issue spam.
If you’re familiar with C/C++, you might try to have a look at the source code of the command that’s
failing. Even if you can’t fix the problem yourself, it can be very helpful for anyone else investigating if
you’re able to identify where the issue is arising.

#### Finding the failing command (p.196)

Using the `-L` flag can help here, allowing you to specify a file to log to, such as `yosys -L out.log -s`
`script.ys`. Most commands will print a header message when they begin; something like `2.48. Executing`
`HIERARCHY pass (managing design hierarchy).` The last header message will usually be the failing com-
mand. There are some commands which don’t print a header message, so you may want to add `echo on`
to the start of your script. The `echo` command echoes each command executed, along with any arguments
given to it. For the `hierarchy` example above this might be `yosys> hierarchy -check`.
**Note:**
It may also be helpful to use the `log` command to add messages which you can then search for either in
the terminal or the logfile. This can be quite useful if your script contains script-passes, like the Synth
commands, which call many sub-commands and you’re not sure exactly which script-pass is calling the
failing command.

#### Minimizing scripts (p.196)

**Warning:**
This section is intended as advanced usage, and generally not necessary for normal bug reports.
If you’re using a command line prompt, such as `yosys -p 'synth_xilinx' -o design.json design.v`,
consider converting it to a script. It’s generally much easier to iterate over changes to a script in a file rather
than one on the command line, as well as being better for sharing with others.
Listing 4.28: example script, `script.ys`, for prompt `yosys -p`
```
                 'synth_xilinx' -o design.json design.v
read_verilog design.v
synth_xilinx
write_json design.json
```

Next up you want to remove everything after the error occurs. If your final command calls sub-commands,
replace it with its contents first. In the case of the Synth commands, as well as certain other script-passes,
you can use the `-run` option to simplify this. For example we can replace `synth -top <top> -lut` with
the example replacement script for synth command. The options `-top <top> -lut` can be provided to each
`synth` step, or to just the step(s) where it is relevant, as done here.
Listing 4.29: example replacement script for `synth` command
```
synth -top <top> -run: coarse
synth -lut -run coarse:fine
synth -lut -run fine:check
synth -run check:
```

Say we ran example replacement script for synth command and were able to remove the `synth -run check:`
and still got our error, then we check the log and we see the last thing before the error was `7.2. Executing`
`MEMORY_MAP pass (converting memories to logic and flip-flops)`. By checking the output of `yosys`
`-h synth` (or the `synth` help page) we can see that the `memory_map` pass is called in the `fine` step. We can
then update our script to the following:
Listing 4.30: example replacement script for `synth` when
`memory_map` is failing
```
synth -top <top> -run: fine
opt -fast -full
memory_map
```

By giving `synth` the option `-run :fine`, we are telling it to run from the beginning of the script until the
`fine` step, where we then give it the exact commands to run. There are some cases where the commands
given in the help output are not an exact match for what is being run, but are instead a simplification. If
you find that replacing the script-pass with its contents causes the error to disappear, or change, try calling
the script-pass with `echo on` to see exactly what commands are being called and what options are used.
**Warning:**
Before continuing further, back up your code. The following steps can remove context and lead to over-
minimizing scripts, hiding underlying issues. Check out Why context matters to learn more.
When a problem is occurring many steps into a script, minimizing the design at the start of the script isn’t
always enough to identify the cause of the issue. Each extra step of the script can lead to larger sections of
the input design being needed for the specific problem to be preserved until it causes a crash. So to find the
smallest possible reproducer it can sometimes be helpful to remove commands prior to the failure point.
The simplest way to do this is by writing out the design, resetting the current state, and reading back the
design:
```
write_rtlil < design.il >; design -reset; read_rtlil < design.il >;
```

In most cases, this can be inserted immediately before the failing command while still producing the er-
ror, allowing you to minimize your RTLIL with the `<design.il>` output. For our previous example with
`memory_map`, if resetting the design immediately before failure still gives the same error, then we should now
be able to call `yosys design.il -p 'memory_map'` to reproduce it.
Listing 4.31: resetting the design immediately before failure
```
synth -top <top> -run: fine
opt -fast -full
write_rtlil design.il; design -reset; read_rtlil design.il;
memory_map
```

If that doesn’t give the error (or doesn’t give the same error), then you should try to move the write/reset/read
earlier in the script until it does. If you have no idea where exactly you should put the reset, the best way
is to use a “binary search” type approach, reducing the possible options by half after each attempt.
**Note:**
By default, `write_rtlil` doesn’t include platform specific IP blocks and other primitive cell models
which are typically loaded with a `read_verilog -lib` command at the start of the synthesis script. You
may have to duplicate these commands after the call to `design -reset`. It is also possible to write out
everything with `select =*; write_rtlil -selected <design.il>`.
As an example, your script has 16 commands in it before failing on the 17th. If resetting immediately before
the 17th doesn’t reproduce the error, try between the 8th and 9th (8 is half of the total 16). If that produces
the error then you can remove everything before the `read_rtlil` and try reset again in the middle of what’s
left, making sure to use a different name for the output file so that you don’t overwrite what you’ve already
got. If the error isn’t produced then you need to go earlier still, so in this case you would do between the
4th and 5th (4 is half of the previous 8). Repeat this until you can’t reduce the remaining commands any
further.
A more conservative, but more involved, method is to remove or comment out commands prior to the failing
command. Each command, or group of commands, can be disabled one at a time while checking if the error
still occurs, eventually giving the smallest subset of commands needed to take the original input through
to the error. The difficulty with this method is that depending on your design, some commands may be
necessary even if they aren’t needed to reproduce the error. For example, if your design includes `process`
blocks, many commands will fail unless you run the `proc` command. While this approach can do a better
job of maintaining context, it is often easier to recover the context after the design has been minimized for
producing the error. For more on recovering context, checkout Why context matters.

#### Why context matters (p.198)

Sometimes when a command is raising an error, you’re seeing a symptom rather than the underlying issue.
It’s possible that an earlier command may be putting the design in an invalid state, which isn’t picked up
until the error is raised. This is particularly true for the pre-packaged Synth commands, which rely on
a combination of generic and architecture specific passes. As new features are added to Yosys and more
designs are supported, the types of cells output by a pass can grow and change; and sometimes this leads to
a mismatch in what a pass is intended to handle.
If you minimized your script, and removed commands prior to the failure to get a smaller reproducer, try to
work backwards and find which commands may have contributed to the design failing. From the minimized
design you should have some understanding of the cell or cells which are producing the error; but where did
those cells come from? The name and/or type of the cell can often point you in the right direction:
```
# internal cell types start with a $
# lowercase for word-level, uppercase for bit-level
$and
$_AND_
# cell types with $__ are typically intermediate cells used in techmapping
$__MUL16X16
# cell types without a $ are either user-defined or architecture specific
my_module
SB_MAC16
# object names might give you the name of the pass that created them
$procdff$1204
$memory\rom$rdmux[0][0][0]$a$1550
# or even the line number in the Yosys source
$auto$muxcover.cc:557:implement_best_cover$2152
$auto$alumacc.cc:495:replace_alu$1209
```

Try running the unminimized script and search the log for the names of the objects in your minimized design.
In the case of cells you can also search for the type of the cell. Remember that calling `stat` will list all the
types of cells currently used in the design, and `select -list =*` will list the names of of all the current
objects. You can add these commands to your script, or use an interactive terminal to run each command
individually. Adding them to the script can be more repeatable, but if it takes a long time to run to the
point you’re interested in then an interactive shell session can give you more flexibility once you reach that
point. You can also add a call to the `shell` command at any point in a script to start an interactive session
at a given point; allowing you to script any preparation steps, then come back once it’s done.

#### The --dump-design option (p.199)

Yosys provides the `--dump-design` option (or `-P` for short) for dumping the design at specific steps of
the script based on the log header. If the last step before an error is `7.2. Executing MEMORY_MAP pass`
`(converting memories to logic and flip-flops)`, then calling Yosys with `--dump-design 7.2:bad.il`
will save the design before this command runs, in the file `bad.il`.
It is also possible to use this option multiple times, e.g. `-P2:hierarchy.il -P7 -P7.2:bad.il`, to get
multiple dumps in the same run. This can make it easier to follow the design through each step to find
where certain cells or connections are coming from. `--dump-design ALL` is also allowed, writing out the
design at each log header.

#### A worked example (p.199)

Say you did all the minimization and found that an error in `synth_xilinx` occurs when a call to `techmap`
`-map +/xilinx/cells_map.v` with `MIN_MUX_INPUTS` defined parses a `$_MUX16_` with all inputs set to `1'x`.
You could fix the bug in `+/xilinx/cells_map.v`, but that might only solve this one case while leaving other
problems that haven’t been found yet. So you step through the original script, calling `stat` after each step
to find when the `$_MUX16_` is added.
You find that the `$_MUX16_` is introduced by a call to `muxcover`, but all the inputs are defined, so calling
`techmap` now works as expected. From running `bugpoint` with the failing techmap you know that the cell
with index `2297` will fail, so you call `select top/*$2297` to limit to just that cell. This can then be saved
with `design -save pre_bug` or `write_rtlil -selected pre_bug.il`, so that you don’t have to re-run all
the earlier steps to get back here.
Next you step through the remaining commands and call `dump` after each to find when the inputs are
disconnected. You find that `opt -full` has optimized away portions of the circuit, leading to `opt_expr`
setting the undriven mux inputs to `x`, but failing to remove the now unnecessary `$_MUX16_`. Now you’ve
identified a problem in `opt_expr` that affects all of the wide muxes, and could happen in any synthesis flow,
not just `synth_xilinx`.
**See also:**
This example is taken from YosysHQ/yosys#4590 and can be reproduced with a version of Yosys between
0.45 and 0.51.

### 4.3.5 Contributing to Yosys (p.200)


#### LLM usage (p.200)

While we develop a complete policy around the usage of LLMs in Yosys, we have an Interim YosysHQ LLM
Policy. As a general rule: Please do not file pull requests to our GitHub projects containing LLM generated
code.

#### Reporting bugs (p.200)

We fix well-reported bugs the fastest. A good bug report is an issue on the issue tracker and includes the
following information:

#### Title (p.200)

briefly describe the issue, for example:
techmap of wide mux with undefined inputs raises error during synth_xilinx
- tells us what’s happening (“raises error”)
- gives the command affected (`techmap`)
- an overview of the input design (“wide mux with undefined inputs”)
- and some context where it was found (“during `synth_xilinx` ”)

#### Reproduction Steps (p.200)

The reproduction steps should be a minimal, complete and verifiable example MVCE. Providing an MVCE
with your bug report drastically increases the likelihood that someone will be able to help resolve your issue.
Make sure that your report input is free of any problems as reported by the `check` command. One way to
minimize a design is to use the `bugpoint` command. You can learn more in the how-to guide for bugpoint.
The reproduction steps are ideally a code-block (starting and ending with triple backquotes) containing the
minimized design (Verilog or RTLIL), followed by a code-block containing the minimized yosys script OR a
command line call to yosys with code-formatting (starting and ending with single backquotes).
```
min.v
```verilog
// minimized Verilog design
```
min.ys
```
```

```
read_verilog min.v
# minimum sequence of commands to reproduce error
```
OR
`yosys -p ': minimum sequence of commands;' min.v`
```

Alternatively, you can provide a single code-block which includes the minimized design as a “here document”
followed by the sequence of commands which reproduce the error:
```
```
read_rtlil <<EOF
# minimized RTLIL design
EOF
# minimum sequence of commands
```
```

**See also:**
See Loading a design for more on heredocs.
Don’t forget to mention:
- any important environment variables or command line options
- if the problem occurs for a range of values/designs, what is that range
- if you’re using an external tool, such as `valgrind`, to detect the issue, what version of that tool are
you using and what options are you giving it
**Warning:**
Please try to avoid the use of any external plugins/tools in the reproduction steps if they are not directly
related to the issue being raised. This includes frontend plugins such as GHDL or slang; use `write_rtlil`
on the minimized design instead. This also includes tools which provide a wrapper around Yosys such as
OpenLane; you should instead minimize your input and reproduction steps to just the Yosys part.

#### Expected Behaviour (p.201)

Describe what you’d expect to happen when we follow the reproduction steps if the bug was fixed.
If you have a similar design/script that doesn’t give the error, include it here as a reference. If the bug is
that an error should be raised but isn’t, note if there are any other commands with similar error messages.

#### Actual Behaviour (p.201)

Describe what you actually see when you follow the reproduction steps.
This can include:
- any error messages
- any details relevant to the crash that were found with `--trace` or `--debug` flags
- the part of the source code that triggers the bug
– if possible, use a permalink to the source on GitHub
– you can browse the source repository for a certain commit with the failure and open the source
file, select the relevant lines (click on the line number for the first relevant line, then while holding
shift click on the line number for the last relevant line), click on the`...` that appears and select
“Copy permalink”
– should look something like `https://github.com/YosysHQ/yosys/blob/<commit_hash>/path/`
```
to/file#L139-L147
```

– clicking on “Preview” should reveal a code block containing the lines of source specified, with a
link to the source file at the given commit

#### Additional Details (p.202)

Anything else you think might be helpful or relevant when verifying or fixing the bug.
Once you have created the issue, any additional details can be added as a comment on that issue. You can
include any additional context as to what you were doing when you first encountered the bug.
If this issue discovered through the use of a fuzzer, ALWAYS declare that. If you’ve minimized the script,
consider including the `bugpoint` script you used, or the original script, for example:
```
Minimized with
```
read_verilog design.v
# original sequence of commands prior to error
bugpoint -script <failure.ys> -grep "<string>"
write_rtlil min.il
```
OR
Minimized from
`yosys -p ': original sequence of commands to produce error;' design.v`
```

If possible, it may also help to share the original un-minimized design. If the design is too big for a comment,
consider turning it into a Gist

#### Contributing code (p.202)


#### Code that matters (p.202)

If you’re adding complex functionality, or modifying core parts of yosys, we highly recommend discussing
your motivation and approach ahead of time on the Discourse forum. Please, be as explicit and concrete as
possible when explaining the motivation for what you’re building. Additionally, if you do so on the forum
first before you starting hacking away at C++, you might solve your problem without writing a single line
of code!
PRs are considered for relevance, priority, and quality based on their descriptions first, code second.
Before you build or fix something, also search for existing issues.
We have open developer ‘jour fixe’ (Dev JF) meetings where developers from YosysHQ and the community
come together to discuss open issues and PRs. This is also a good place to talk to us about how to implement
larger PRs.

#### Making sense (p.203)

Given enough effort, the behavior of any code can be figured out to any desired extent. However, the author
of the code is by far in the best position to make this as easy as possible.
Yosys is a long-standing project and has accumulated a lot of C-style code that’s not written to be read,
just written to run. We improve this bit by bit when opportunities arise, but it is what it is. New additions
are expected to be a lot cleaner.
The purpose and behavior of the code changed should be described clearly. Your change should contain
exactly what it needs to match that description. This means:
- nothing more than that - no dead code, no undocumented features
- nothing missing - if something is partially built, that’s fine, but you have to make that clear. For
example, some passes only support some types of cells
Here are some software engineering approaches that help:
- Use abstraction to model the problem and hide details
– Maximize the usage of types (structs over loose variables), not necessarily in an object-oriented
way
– Use functions, scopes, type aliases
- In new passes, make sure the logic behind how and why it works is actually provided in coherent
comments, and that variable and type naming is consistent with the terms you use in the description.
- The logic of the implementation should be described in mathematical or algorithm theory terms.
Correctness, termination, computational complexity. Make it clear if you’re re-implementing a classic
data structure for logic synthesis or graph traversal etc.
- There’s various ways of traversing the design with use-def indices (for getting drivers and driven signals)
available in Yosys. They have advantages and sometimes disadvantages. Prefer not re-implementing
these
- Prefer references over pointers, and smart pointers over raw pointers
- Aggressively deduplicate code. Within functions, within passes, across passes, even against existing
code
- Prefer declaring things `const`
- Prefer range-based for loops over C-style

#### Common mistakes (p.203)

- Deleting design objects invalidates iterators. Defer deletions or hold a copy of the list of pointers to
design objects
- Deleting wires can get sketchy and is intended to be done solely by the `opt_clean` pass so just don’t
do it
- Iterating over an entire design and checking if things are selected is more inefficient than using the
`selected_*` methods
- Remember to call `fixup_ports` at the end if you’re modifying module interfaces

#### Testing your change (p.204)

Untested code can’t be maintained. Inevitable codebase-wide changes are likely to break anything untested.
Tests also help reviewers understand the purpose of the code change in practice.
Your code needs to come with tests. If it’s a feature, a test that covers representative examples of the added
behavior. If it’s a bug fix, it should reproduce the original isolated bug. But in some situations, adding a
test isn’t viable. If you can’t provide a test, explain this decision.
Prefer writing unit tests (`tests/unit`) for isolated tests to the internals of more serious code changes, like
those to the core of yosys, or more algorithmic ones.
The rest of the test suite is mostly based on running Yosys on various Yosys and Tcl scripts that manually call
Yosys commands. See Testing Yosys for more information about how our test suite is structured. The basic
test writing approach is checking for the presence of some kind of object or pattern with `-assert-count` in
Selections.
It’s often best to use equivalence checking with `equiv_opt -assert` or similar to prove that the changes done
to the design by a modified pass preserve equivalence. But some code isn’t meant to preserve equivalence.
Sometimes proving equivalence takes an impractically long time for larger inputs. Also beware, the `equiv_`
passes are a bit quirky and might even have incorrect results in unusual situations.

#### Coding style (p.204)

Yosys is written in C++20.
In general Yosys uses `int` instead of `size_t`. To avoid compiler warnings for implicit type casts, always use
`GetSize(foobar)` instead of `foobar.size()`. (`GetSize()` is defined in `kernel/yosys.h`)
For auto formatting code, a`.clang-format` file is present top-level. Yosys code is using tabs for indentation.
A tab is 8 characters wide, but prefer not relying on it. A continuation of a statement in the following line is
indented by two additional tabs. Lines are as long as you want them to be. A good rule of thumb is to break
lines at about column 150. Opening braces can be put on the same or next line as the statement opening the
block (if, switch, for, while, do). Put the opening brace on its own line for larger blocks, especially blocks
that contains blank lines. Remove trailing whitespace on sight.
Otherwise stick to the Linux Kernel Coding Style.

#### Pull requests (PRs) (p.204)

If you are working on something to add to Yosys, or fix something that isn’t working quite right, make a
pull request (PR).
An open PR, even as a draft, tells everyone that you’re working on it and they don’t have to. It can also be
a useful way to solicit feedback on in-progress changes.
We use labels to help categorise issues and PRs. If a label seems relevant to your work, please do add it; this
also includes the labels beginning with ‘status-’. The ‘merge-’ labels are used by maintainers for tracking
and communicating which PRs are ready and pending merge; please do not use these labels if you are not a
maintainer.

#### Git style (p.204)

We don’t have a strict commit message style.
Some style hints:
- Refactor and document existing code if you touch it, but in separate commits from your functional
changes
- Prefer smaller commits organized by good chunks. Git has a lot of features like fixup commits, inter-
active rebase with autosquash

#### Reviewing PRs (p.205)

Reviewing PRs is a totally valid form of external contributing to the project!

#### Who’s the reviewer? (p.205)

YosysHQ GmbH is a company with a mandate to make decisions for the good of YosysHQ open source
software. It was co-founded by Claire Xenia Wolf, the original author of Yosys. Within it, we allocate
reviews based on expertise with the topic at hand as well as member time constraints. However, decisions
including reviews are also contributed by people external to the company.
If you’re intimately acquainted with a part of the codebase, we will be happy to defer to your experience
and have you review PRs. The official way we like is our CODEOWNERS file in the git repository. What
we’re looking for in code owners is activity and trust. For activity, if you’re only interested in a yosys pass
for example for the time you spend writing a thesis, it might be better to focus on writing good tests and
docs in the PRs you submit rather than to commit to code ownership and therefore to be responsible for
fixing things and reviewing other people’s PRs at various unexpected points later. If you’re prolific in some
part of the codebase and not a code owner, we still value your experience and may tag you in PRs.
As a matter of fact, the purpose of code ownership is to avoid maintainer burnout by removing orphaned
parts of the codebase. If you become a code owner and stop being responsive, in the future, we might decide
to remove such code if convenient and costly to maintain. It’s simply more respectful of the users’ time
to explicitly cut something out than let it “bitrot”. Larger projects like LLVM or linux could not survive
without such things, but Yosys is far smaller, and there are implicit expectations of stability we aim to
respect within reason.
Sometimes, multiple maintainers may add review comments. This is considered healthy collaborative even if
it might create disagreement at times. If somebody is already reviewing a PR, others, even non-maintainers
are free to leave comments with extra observations and alternate perspectives in a collaborative spirit.

#### How to review (p.205)

First, read everything above about contributing. Those are the values you should gently enforce as a
reviewer. They’re ordered by importance, but explicitly, descriptions are more important than code, long-
form comments describing the design are more important than piecemeal comments, etc.
If a PR is poorly described, incomplete, tests are broken, or if the author is not responding, please don’t feel
pressured to take over their role by reverse engineering the code or fixing things for them, unless there are
good reasons to do so.
If a PR author submits LLM outputs they haven’t understood themselves, they will not be able to implement
feedback. Take this into consideration as well. We do not ban LLM code from the codebase, we ban bad
code.
Reviewers may have diverse styles of communication while reviewing - one may do one thorough review,
another may prefer a back and forth with the basics out the way before digging into the code. Generally,
PRs may have several requests for modifications and long discussions, but often they just are good enough
to merge as-is.
The CI is required to go green for merging. New contributors need a CI run to be triggered by a maintainer
before their PRs take up computing resources. It’s a single click from the github web interface. We test on
various platforms and compilers. Sanitizer builds are only tested on the main branch.

### 4.3.6 Testing Yosys (p.206)


#### Running the included test suite (p.206)

The Yosys source comes with a test suite to avoid regressions and keep everything working as expected.
Tests can be run by building the `test` target from the root Yosys directory. By default, this runs vanilla
and unit tests.
```
cmake --preset default
cmake --build build --target test --parallel $(nproc)
```

**Warning:**
There are limitations when using `Ninja` as generator, so we suggest using `Unix Makefiles` to make
running tests in parallel possible. However, it is possible to use it directly by running:
```
cd tests
make -j9
```

Please note that in this case default build directory is `build` but can be overwritten by providing `BUILD_DIR`
variable.

#### Vanilla tests (p.206)

These make up the majority of our testing coverage. They can be run with the `test-vanilla` CMake
target. Usually their structure looks something like this: you write a .ys file that gets automatically run,
which runs a frontend like `read_verilog` or `read_rtlil` with a relative path or a heredoc, then runs some
commands including the command under test, and then uses Selections with `-assert-count`. Usually it’s
unnecessary to “register” the test anywhere as if it’s being added to an existing directory, depending on how
the `run-test.sh` in that directory works.

#### Unit tests (p.206)

Running the unit tests requires the following additional packages:
```
sudo apt-get install libgtest-dev
```

No additional requirements.
Unit tests can be run with the `test-unit` CMake target.

#### Functional tests (p.206)

Testing functional backends (see Writing a new backend using FunctionalIR) has a few requirements in
addition to those listed in Build prerequisites:
```
sudo apt-get install racket
raco pkg install rosette
pip install pytest-xdist pytest-xdist-gnumake
brew install racket
raco pkg install rosette
pip install pytest-xdist pytest-xdist-gnumake
```

If you don’t have one of the CAD suite(s) installed, you should also install Z3 following their instructions.
Functional tests are disabled by default, to enable them use next code snippet and run tests as usual:
```
cmake -B build . -DYOSYS_ENABLE_FUNCTIONAL_TESTS=ON
cmake --build build --target test --parallel $(nproc)
```

Or run just functional tests with:
```
cmake --build build --target test-functional
```


#### Docs tests (p.207)

There are some additional tests for checking examples included in the documentation, which can be run with
the `test-docs` CMake target. This also includes checking some macro commands to ensure that descriptions
of them are kept up to date, and is mostly intended for CI.

#### Automatic testing (p.207)

The Yosys Git repo has automatic testing of builds and running of the included test suite on both Ubuntu
and macOS, as well as across range of compiler versions. For up to date information, including OS versions,
refer to the git actions page.

## 4.4 Techmap by example (p.207)

As a quick recap, the `techmap` command replaces cells in the design with implementations given as Verilog
code (called “map files”). It can replace Yosys’ internal cell types (such as `$or`) as well as user-defined cell
types.
- Verilog parameters are used extensively to customize the internal cell types.
- Additional special parameters are used by techmap to communicate meta-data to the map files.
- Special wires are used to instruct techmap how to handle a module in the map file.
- Generate blocks and recursion are powerful tools for writing map files.
Code examples used in this document are included in the Yosys code base under `docs/source/`
`code_examples/techmap`.

### 4.4.1 Mapping OR3X1 (p.207)

**Note:**
This is a simple example for demonstration only. Techmap shouldn’t be used to implement basic logic
optimization.
Listing 4.32: `red_or3x1_map.v`
```verilog
module \$reduce_or (A, Y);
    parameter A_SIGNED= 0;
    parameter A_WIDTH= 0;
    parameter Y_WIDTH= 0;
```

```
    input [A_WIDTH -1: 0 ] A;
    output [Y_WIDTH -1: 0 ] Y;
    function integer min;
        input integer a, b;
        begin
            if (a < b)
                min= a;
            else
                min= b;
        end
    endfunction
    genvar i;
    generate begin
        if (A_WIDTH == 0) begin
            assign Y= 0;
        end
        if (A_WIDTH == 1) begin
            assign Y= A;
        end
        if (A_WIDTH == 2) begin
            wire ybuf;
            OR3X1 g (.A(A[0 ]), .B(A[1 ]), .C(1'b0 ), .Y(ybuf));
            assign Y= ybuf;
        end
        if (A_WIDTH == 3) begin
            wire ybuf;
            OR3X1 g (.A(A[0 ]), .B(A[1 ]), .C(A[2 ]), .Y(ybuf));
            assign Y= ybuf;
        end
        if (A_WIDTH > 3) begin
            localparam next_stage_sz= (A_WIDTH + 2) / 3;
            wire [next_stage_sz -1: 0 ] next_stage;
            for (i= 0 ; i < next_stage_sz; i= i + 1) begin
                localparam bits= min(A_WIDTH -3 * i, 3 );
                assign next_stage[i] = | A[3 * i +: bits];
            end
            assign Y = | next_stage;
        end
    end endgenerate
endmodule
```

Listing 4.33: `red_or3x1_test.ys`
```
read_verilog red_or3x1_test.v
hierarchy -check -top test
techmap -map red_or3x1_map.v ;;
splitnets -ports
```

A[3]
A
A[4]
B $6.genblk0.genblk4.g
C OR3X1
A[5]
Y
$6.Y[0]
A
B $8.genblk0.genblk4.g
A[6]
C OR3X1
Y
Y
A[0]
A
A[1] B
$5.genblk0.genblk4.g
C OR3X1
$5.Y[0] Y
A[2]
```
show -prefix red_or3x1 -format dot -notitle -lib red_or3x1_cells.v
```

Listing 4.34: `red_or3x1_test.v`
```verilog
module test (A, Y);
    input [6: 0 ] A;
    output Y;
    assign Y = | A;
endmodule
```


### 4.4.2 Conditional techmap (p.210)

- In some cases only cells with certain properties should be substituted.
- The special wire `_TECHMAP_FAIL_` can be used to disable a module in the map file for a certain set of
parameters.
- The wire `_TECHMAP_FAIL_` must be set to a constant value. If it is non-zero then the module is disabled
for this set of parameters.
- Example use-cases:
– coarse-grain cell types that only operate on certain bit widths
– memory resources for different memory geometries (width, depth, ports, etc.)
Example:
A
A $2
Y Y2
B $mul
C
A
$1.g
B B
MYMUL
Y
Y1
Listing 4.35: `sym_mul_map.v`
```verilog
module \$mul (A, B, Y);
    parameter A_SIGNED= 0;
    parameter B_SIGNED= 0;
    parameter A_WIDTH= 1;
    parameter B_WIDTH= 1;
    parameter Y_WIDTH= 1;
    input [A_WIDTH -1: 0 ] A;
    input [B_WIDTH -1: 0 ] B;
    output [Y_WIDTH -1: 0 ] Y;
    wire _TECHMAP_FAIL_= A_WIDTH != B_WIDTH || B_WIDTH != Y_WIDTH;
    MYMUL #( .WIDTH(Y_WIDTH) ) g ( .A(A), .B(B), .Y(Y) );
endmodule
```

Listing 4.36: `sym_mul_test.v`
```verilog
module test(A, B, C, Y1, Y2);
    input [7: 0 ] A, B, C;
    output [7: 0 ] Y1= A * B;
    output [15: 0 ] Y2= A * C;
endmodule
```

Listing 4.37: `sym_mul_test.ys`
```
read_verilog sym_mul_test.v
hierarchy -check -top test
techmap -map sym_mul_map.v ;;
show -prefix sym_mul -format dot -notitle -lib sym_mul_cells.v
```


### 4.4.3 Scripting in map modules (p.211)

- The special wires `_TECHMAP_DO_*` can be used to run Yosys scripts in the context of the replacement
module.
- The wire that comes first in alphabetical oder is interpreted as string (must be connected to constants)
that is executed as script. Then the wire is removed. Repeat.
- You can even call techmap recursively!
- Example use-cases:
– Using always blocks in map module: call `proc`
– Perform expensive optimizations (such as `freduce`) on cells where this is known to work well.
– Interacting with custom commands.
**Note:**
PROTIP:
Commands such as `shell`, `show -pause`, and `dump` can be used in the `_TECHMAP_DO_*` scripts for de-
bugging map modules.
Example:
2'00
2'00 A $7 A
Y
B $add $14
B Y
$mux
S A
A[0] A $9 $11
B Y B Y Y
0:0 - 1:1 B $add $mux
S
0 -> 0:0
A[1]
Listing 4.38: `mymul_map.v`
```verilog
module MYMUL(A, B, Y);
    parameter WIDTH= 1;
    input [WIDTH -1: 0 ] A, B;
    output reg [WIDTH -1: 0 ] Y;
    wire [1023: 0 ] _TECHMAP_DO_= "proc; clean";
    integer i;
    always @ * begin
        Y= 0;
        for (i= 0 ; i < WIDTH; i= i + 1)
            if (A[i])
                Y= Y + (B << i);
    end
endmodule
```

Listing 4.39: `mymul_test.v`
```verilog
module test(A, B, Y);
    input [1: 0 ] A, B;
    output [1: 0 ] Y= A * B;
endmodule
```

Listing 4.40: `mymul_test.ys`
```
read_verilog mymul_test.v
hierarchy -check -top test
```

```
techmap -map sym_mul_map.v \
        -map mymul_map.v ;;
rename test test_mapped
read_verilog mymul_test.v
miter -equiv test test_mapped miter
flatten miter
sat -verify -prove trigger 0 miter
splitnets -ports test_mapped/A
show -prefix mymul -format dot -notitle test_mapped
```


### 4.4.4 Handling constant inputs (p.213)

- The special parameters `_TECHMAP_CONSTMSK_<port-name>_` and `_TECHMAP_CONSTVAL_<port-name>_`
can be used to handle constant input values to cells.
- The former contains 1-bits for all constant input bits on the port.
- The latter contains the constant bits or undef (x) for non-constant bits.
- Example use-cases:
– Converting arithmetic (for example multiply to shift).
– Identify constant addresses or enable bits in memory interfaces.
Example:
4:0 - 7:3
A Y
0 -> 2:0
A
8'00000110
$1.g
B
MYMUL
Y
X
Listing 4.41: `mulshift_map.v`
```verilog
module MYMUL(A, B, Y);
    parameter WIDTH= 1;
    input [WIDTH -1: 0 ] A, B;
    output reg [WIDTH -1: 0 ] Y;
    parameter _TECHMAP_CONSTVAL_A_= WIDTH'bx;
    parameter _TECHMAP_CONSTVAL_B_= WIDTH'bx;
    reg _TECHMAP_FAIL_;
    wire [1023: 0 ] _TECHMAP_DO_= "proc; clean";
    integer i;
    always @ * begin
            _TECHMAP_FAIL_ <= 1;
        for (i= 0 ; i < WIDTH; i= i + 1) begin
            if (_TECHMAP_CONSTVAL_A_ === WIDTH 'd1 << i) begin
                _TECHMAP_FAIL_ <= 0;
                Y <= B << i;
            end
            if (_TECHMAP_CONSTVAL_B_ === WIDTH 'd1 << i) begin
                _TECHMAP_FAIL_ <= 0;
                Y <= A << i;
            end
        end
    end
endmodule
```

Listing 4.42: `mulshift_test.v`
```verilog
module test (A, X, Y);
input [7: 0 ] A;
output [7: 0 ] X= A * 8 'd 6;
output [7: 0 ] Y= A * 8 'd 8;
endmodule
```

Listing 4.43: `mulshift_test.ys`
```
read_verilog mulshift_test.v
hierarchy -check -top test
techmap -map sym_mul_map.v \
        -map mulshift_map.v ;;
show -prefix mulshift -format dot -notitle -lib sym_mul_cells.v
```


### 4.4.5 Handling shorted inputs (p.214)

- The special parameters `_TECHMAP_BITS_CONNMAP_` and `_TECHMAP_CONNMAP_<port-name>_` can be used
to handle shorted inputs.
- Each bit of the port correlates to an `_TECHMAP_BITS_CONNMAP_` bits wide number in
`_TECHMAP_CONNMAP_<port-name>_`.
- Each unique signal bit is assigned its own number. Identical fields in the
`_TECHMAP_CONNMAP_<port-name>_` parameters mean shorted signal bits.
- The numbers 0-3 are reserved for `0`, `1`, `x`, and `z` respectively.
- Example use-cases:
– Detecting shared clock or control signals in memory interfaces.
– In some cases this can be used for for optimization.
Example:
A $4
1 Y Y
B $shl
A
A $1
Y X
B $add
B
Listing 4.44: `addshift_map.v`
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
  parameter _TECHMAP_BITS_CONNMAP_= 0;
  parameter _TECHMAP_CONNMAP_A_= 0;
  parameter _TECHMAP_CONNMAP_B_= 0;
  wire _TECHMAP_FAIL_= A_WIDTH != B_WIDTH || B_WIDTH < Y_WIDTH ||
                        _TECHMAP_CONNMAP_A_ != _TECHMAP_CONNMAP_B_;
```

```
  assign Y= A << 1;
endmodule
```

Listing 4.45: `addshift_test.v`
```verilog
module test (A, B, X, Y);
input [7: 0 ] A, B;
output [7: 0 ] X= A + B;
output [7: 0 ] Y= A + A;
endmodule
```

Listing 4.46: `addshift_test.ys`
```
read_verilog addshift_test.v
hierarchy -check -top test
techmap -map addshift_map.v ;;
show -prefix addshift -format dot -notitle
```


### 4.4.6 Notes on using techmap (p.216)

- Don’t use positional cell parameters in map modules.
- You can use the `$__` -prefix for internal cell types to avoid collisions with the user-namespace. But
always use two underscores or the internal consistency checker will trigger on these cells.
- Techmap has two major use cases:
– Creating good logic-level representation of arithmetic functions. This also means using dedicated
hardware resources such as half- and full-adder cells in ASICS or dedicated carry logic in FPGAs.
– Mapping of coarse-grain resources such as block memory or DSP cells.

## 4.5 Hashing and associative data structures in Yosys (p.216)


### 4.5.1 Container classes based on hashing (p.216)

Yosys uses `dict<K, T>` and `pool<T>` as main container classes. `dict<K, T>` is essentially a replacement
for `std::unordered_map<K, T>` and `pool<T>` is a replacement for `std::unordered_set<T>`. The main
characteristics are:
- `dict<K, T>` and `pool<T>` are about 2x faster than the std containers
(though this claim hasn’t been verified for over 10 years)
- references to elements in a `dict<K, T>` or `pool<T>` are invalidated by
insert and remove operations (similar to `std::vector<T>` on `push_back()`).
- some iterators are invalidated by `erase()`. specifically, iterators
that have not passed the erased element yet are invalidated. (`erase()` itself returns valid iterator
to the next element.)
- no iterators are invalidated by `insert()`. elements are inserted at
`begin()`. i.e. only a new iterator that starts at `begin()` will see the inserted elements.
- the method`.count(key, iterator)` is like`.count(key)` but only
considers elements that can be reached via the iterator.
- iterators can be compared. `it1 < it2` means that the position of `t2`
can be reached via `t1` but not vice versa.
- the method`.sort()` can be used to sort the elements in the container
the container stays sorted until elements are added or removed.
- `dict<K, T>` and `pool<T>` will have the same order of iteration across
all compilers, standard libraries and architectures.
In addition to `dict<K, T>` and `pool<T>` there is also an `idict<K>` that creates a bijective map from `K` to
incrementing integers. For example:
```
idict<string, 42> si;
log("%d\n", si("hello")); // will print 42
log("%d\n", si("world")); // will print 43
log("%d\n", si.at("world")); // will print 43
log("%d\n", si.at("dummy")); // will throw exception
log("%s\n", si[42])); // will print hello
log("%s\n", si[43])); // will print world
log("%s\n", si[44])); // will throw exception
```

It is not possible to remove elements from an idict.
Finally `mfp<K>` implements a merge-find set data structure (aka. disjoint-set or union-find) over the type `K`
(“mfp” = merge-find-promote).

### 4.5.2 The hash function (p.217)

The hash function generally used in Yosys is the XOR version of DJB2:
```
state = ((state << 5) + state) ^ value
```

This is an old-school hash designed to hash ASCII characters. Yosys doesn’t hash a lot of ASCII text, but
it still happens to be a local optimum due to factors described later.
Hash function quality is multi-faceted and highly dependent on what is being hashed. Yosys isn’t concerned
by any cryptographic qualities, instead the goal is minimizing total hashing collision risk given the data
patterns within Yosys. In general, a good hash function typically folds values into a state accumulator with
a mathematical function that is fast to compute and has some beneficial properties. One of these is the
avalanche property, which demands that a small change such as flipping a bit or incrementing by one in the
input produces a large, unpredictable change in the output. Additionally, the bit independence criterion
states that any pair of output bits should change independently when any single input bit is inverted. These
properties are important for avoiding hash collision on data patterns like the hash of a sequence not colliding
with its permutation, not losing from the state the information added by hashing preceding elements, etc.
DJB2 lacks these properties. Instead, since Yosys hashes large numbers of data structures composed of
incrementing integer IDs, Yosys abuses the predictability of DJB2 to get lower hash collisions, with regular
nature of the hashes surviving through the interaction with the “modulo prime” operations in the associative
data structures. For example, some most common objects in Yosys are interned `IdString` s of incrementing
indices. This is what makes DJB2 a local optimum. Similarly, `SigBit` s are often keys in a hash map and
represent a bit of a wire at an offset, and are hashed as incrementing indices by having each wire “reserve”
a range of consecutive indices of a size corresponding to the wire width when it is created.

### 4.5.3 Making a type hashable (p.218)

Let’s first take a look at the external interface on a simplified level. Generally, to get the hash for `T obj`, you
would call the utility function `run_hash<T>(const T& obj)`, corresponding to `hash_ops<T>::hash(obj)`,
the default implementation of which uses `hash_ops<T>::hash_into(Hasher(), obj)`. `Hasher` is the class
actually implementing the hash function, hiding its initialized internal state, and passing it out on `hash_t`
`yield()` with perhaps some finalization steps.
`hash_ops<T>` is the star of the show. By default it pulls the `Hasher h` through a `Hasher`
`T::hash_into(Hasher h)` method. That’s the method you have to implement to make a record (class
or struct) type easily hashable with Yosys hashlib associative data structures.
`hash_ops<T>` is specialized for built-in types like `int` or `bool` and treats pointers the same as integers, so it
doesn’t dereference pointers. Since many RTLIL data structures like `RTLIL::Wire` carry their own unique
index `Hasher::hash_t hashidx_;`, there are specializations for `hash_ops<Wire*>` and others in `kernel/`
`hashlib.h` that actually dereference the pointers and call `hash_into` on the instances pointed to. The index
comes from counters owned by the `RTLIL::Design` the object belongs to, so the hashes, and with them the
iteration order of hashlib containers of RTLIL objects, only depend on the history of that design. `design`
`-reset` restarts the counters. `RTLIL::Wire::hashidx_` specifically is the start of a range of hashes for
`RTLIL::SigBit` objects that index into the wire.
`hash_ops<T>` is also specialized for simple compound types like `std::pair<U>` by calling hash_into in
sequence on its members. For flexible size containers like `std::vector<U>` the size of the container is hashed
first. That is also how implementing hashing for a custom record data type should be - unless there is strong
reason to do otherwise, call `h.eat(m)` on the `Hasher h` you have received for each member in sequence and
`return h;`.
The `hash_ops<T>::hash(obj)` method is not indended to be called when context of implementing
the hashing for a record or other compound type. When writing it, you should connect it to
`hash_ops<T>::hash_into(Hasher h)` as shown below. If you have a strong reason to do so, and you have to
create a special implementation for top-level hashing, look at how `hash_ops<RTLIL::SigBit>::hash(...)`
is implemented in `kernel/rtlil.h`.

### 4.5.4 Porting plugins from the legacy interface (p.218)

Previously, the interface to implement hashing on custom types was just `unsigned int T::hash() const`.
This meant hashes for members were computed independently and then ad-hoc combined with the hash
function with some xorshift operations thrown in to mix bits together somewhat. A plugin can stay com-
patible with both versions prior and after the break by implementing both interfaces based on the existance
and value of `YS_HASHING_VERSION`.
Listing 4.47: Example hash compatibility wrapper
```
# ifndef YS_HASHING_VERSION
unsigned int T::hash () const {
   return mkhash(a, b);
}
# elif YS_HASHING_VERSION == 1
Hasher T::hash_into (Hasher h) const {
   h.eat(a);
   h.eat(b);
   return h;
}
Hasher T::hash () const {
   Hasher h;
   h.eat(* this );
```

```
   return h;
}
# else
# error "Unsupported hashing interface"
# endif
```

Feel free to contact Yosys maintainers with related issues.

## 4.6 IdString (p.219)


### 4.6.1 Design (p.219)

String interning is a practice that deduplicates strings held in memory. An integer then exactly represents
a unique string. This also allows string comparison to be replaced with integer comparison, which is faster.
For performance, memory efficiency, and future parallelism, `IdString` is an index into a per- `Design`
`TwinePool`, which deduplicates prefixes.
The killer feature is that it allows you to construct a new `IdString` by appending a suffix to an existing
`IdString` without copying its contents:
Listing 4.48: Example suffix node construction
```
Wire * enable= module -> addWire(TwineSpec :: Suffix{cell -> name, "_EN" }, 1 );
```

A `TwinePool` holds a slab of `TwineNode` s with free-list bump allocation by inheriting from `HashConsPool`
backed by an `std::deque`. `HashConsPool` provides deduplicating storage indexed by content hash.
`IdString`, being an interned string, is hashed as the underlying string.
`TwineSpec` models an uninterned temporary twine node, `TwineNode` models an interned one. `IdString`
then is an index into the vector of `TwineNode` s inside a `TwinePool`. More concretely, it is 32-bit, offset,
and publicity-tagged. The offset allows it to represent compilation-time allocated identifiers in `kernel/`
`constids.inc`. Tagging implements “publicity”, which historically was determined by the first character
being `$` or `\`, by stealing the top bit of the integer. User-specified names coming in from design sources are
public, while Yosys-created names are private.
`TwineNode` uses `SmallString` to store small strings inline and larger ones behind a pointer. This keeps
its own size at 24 bytes. `AutoSuffix` is a `TwineSpec` variant produced by `NEW_ID` and `NEW_ID_SUFFIX`
macros. These are TwineSpec``s which skip string hashing on the constant per-callsite prefix
when repeatedly interned. The ``TwinePool appends its own autoidx counter value when interning
them, so each `Design` numbers its generated names independently. The integer suffix fits the `SmallString`
inline storage.
Garbage collection traces a `Design` in parallel.

### 4.6.2 Migration from globally interned IdStrings (p.219)


#### C++ core change (p.219)

`IdString` <-> string conversion now requires accessing a per- `Design TwinePool`, accessible
with `design->twines()`, `module->twines()`, `wire->twines()`, `cell->twines()`, `memory->twines()`,
```
process->twines()
-IdString id = "hello";
+IdString id = design->twines().add("\\hello");
-void thing(IdString id) {
-std::string s = id;
-log("%s\n", id);
+void thing(Design* design, IdString id) {
+ std::string s = design->twines().str(id);
+ log("%s\n", s);
// ...
}
```


#### C++ helpers (p.220)

When passing an IdString around that should then be stringified/printed or assigned from string, you can
use a `PooledName` which is effectively this but with lots of convenient methods:
```
class PooledName { const TwinePool * pool_; IdString id_; }
```

so that you can
```
-void foo(IdString name) {
+void foo(PooledName name) {
    log("%s\n", name);
}
for (IdString name : names)
-foo(name);
+ foo({design, name});
// This then works without a change, since Cell::name
// can magically convert to PooledName
for (Cell* cell : cells)
    foo(cell->name);
```

In `name` fields on RTLIL objects and in `Cell::type`, a `Design*` is contextually available, so those fields are
magically wrapping an IdString for read access. That means you don’t need a change here:
```
log("Cell type %s, cell name %s \n " , cell -> type, cell -> name);
```

but not for write access, so you still have to do this:
```
-cell->type = "\\asdfghjk";
+cell->type = design->twines().add("\\asdfghjk");
```

Checking the first character of an `IdString` for publicity can now get expensive. Do this instead:
```
-if (wire->name[0] == '$')
+if (!wire->name.isPublic())
```

`ID(id)` now accepts only names in `kernel/constids.inc`
```
-auto w = miter_module->addWire(ID(asdfghjk));
+auto w = miter_module->addWire("\\asdfghjk");
```

`IdString` is valid only in its own `Design`: cross-design use requires `TwinePool::copy_from`,
`TwinePool::find_from`, `Module::clone(Design *)`, `RTLIL::copy_attr_dict`
`RTLIL::sort_by_id_str` takes a `TwinePool` reference. This is a good time to rethink whether you really
want to sort stuff by string contents!
```
-modules_.sort(sort_by_id_str());
+modules_.sort(sort_by_id_str(design->twines()));
```

`NEW_ID`, `NEW_ID_SUFFIX(suffix)` change type from `IdString` to `TwineSpec`.
But as long as you use them in the construction of RTLIL objects, magic happens:
```
SigSpec s= module -> And(NEW_ID, lhs, rhs);
```

`RTLIL::unescape_id(IdString)` and `log_id` have been removed, together with other things that have relied
on the old design.
If you are experiencing bugs while working multiple Design``s, enable extra checks with the
``YOSYS_ENABLE_TWINE_PROVENANCE CMake variable.
Attribute and parameter dictionaries copied between objects of different Design``s need to be done via
``copy_attr_dict to safetly re-intern twines.

#### Python helpers (p.221)

`pyosys` lies to you - `PooledName` is what you’re actually getting when you get an `IdString` in Python. This
is because we expect Python users to value convenience and simplicity more than unnecessary bytes here.
This is different from what we need for our core optimization passes in C++.
Strings still work as names in methods of `Design`, `Module`, `Cell`, `Wire`, `Memory` and `Process`, and as keys of
their `attributes`, `parameters`, `parameter_default_values`, `connections_`, `wires_`, `cells_`, `memories`,
`processes` and `modules_`, since those know their design.
Elsewhere only static names (`"\\A"`, `"$add"`) convert from strings. You may otherwise need to get an
`IdString` from the design:
```
my_idict = ys.IdstringIdict()
-my_idict("\\hello")
-print(my_idict[0])
+my_idict(design.id_add("\\hello"))
+print(design.str(my_idict[0]))
```

Use `id_find` instead of `id_add` to only look a name up, it returns `None` if absent:
```
-sel.selected_module("\\top")
+sel.selected_module(design.id_find("\\top"))
```

`connections_`, `wires_`, `cells_`, `memories`, `processes` and `modules_` can’t be assigned as a whole anymore,
use methods instead:
```
-cell.connections_ = {"\\A": sig}
+cell.setPort("\\A", sig)
```

Using a name after its design was deleted now raises `RuntimeError`, so convert it with `str()` while the
design is still alive if you want that.

#### RTLIL (p.222)

There is a new `metadata` section in the RTLIL textual format, holding a `twines` section. Older RTLIL
versions can still be read in, but older Yosys versions won’t be able to read this format.
To write out RTLIL in a format compatible with older Yosys versions, use `write_rtlil -readable`. This
will discards only prefix node structure, not string content. To remove human-readable comments to save
file size, use `write_rtlil -small`.
