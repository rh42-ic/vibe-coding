# Chapters 6–8: RTLIL Text Representation & Auxiliary Tools

## Section Contents

- [RTLIL text representation (p.235)](#rtlil-text-representation-p235)
- [6.1 Lexical elements (p.235)](#61-lexical-elements-p235)
  - [6.1.1 Characters (p.235)](#611-characters-p235)
  - [6.1.2 Identifiers (p.235)](#612-identifiers-p235)
  - [6.1.3 Values (p.235)](#613-values-p235)
  - [6.1.4 Strings (p.236)](#614-strings-p236)
  - [6.1.5 Comments (p.236)](#615-comments-p236)
- [6.2 File (p.236)](#62-file-p236)
  - [6.2.1 Autoindex statements (p.236)](#621-autoindex-statements-p236)
  - [6.2.2 Modules (p.237)](#622-modules-p237)
  - [6.2.3 Attribute statements (p.237)](#623-attribute-statements-p237)
  - [6.2.4 Signal specifications (p.237)](#624-signal-specifications-p237)
  - [6.2.5 Connections (p.237)](#625-connections-p237)
  - [6.2.6 Wires (p.237)](#626-wires-p237)
  - [6.2.7 Memories (p.238)](#627-memories-p238)
  - [6.2.8 Cells (p.238)](#628-cells-p238)
  - [6.2.9 Processes (p.238)](#629-processes-p238)
  - [6.2.10 Switches (p.239)](#6210-switches-p239)
  - [6.2.11 Syncs (p.239)](#6211-syncs-p239)
- [Auxiliary libraries (p.241)](#auxiliary-libraries-p241)
- [7.1 BigInt (p.241)](#71-bigint-p241)
- [7.2 dlfcn-win32 (p.241)](#72-dlfcn-win32-p241)
- [7.3 ezSAT (p.241)](#73-ezsat-p241)
- [7.4 fst (p.241)](#74-fst-p241)
- [7.5 json11 (p.241)](#75-json11-p241)
- [7.6 MiniSAT (p.242)](#76-minisat-p242)
- [SHA1 (p.242)](#sha1-p242)
- [7.8 SubCircuit (p.242)](#78-subcircuit-p242)
- [Auxiliary programs (p.243)](#auxiliary-programs-p243)
- [8.1 yosys-config (p.243)](#81-yosys-config-p243)
- [8.2 yosys-filterlib (p.244)](#82-yosys-filterlib-p244)
- [8.3 yosys-abc (p.244)](#83-yosys-abc-p244)
- [8.4 yosys-smtbmc (p.244)](#84-yosys-smtbmc-p244)
- [8.5 yosys-witness (p.248)](#85-yosys-witness-p248)

---


# RTLIL text representation (p.235)

This appendix documents the text representation of RTLIL in extended Backus-Naur form (EBNF).
The grammar is not meant to represent semantic limitations. That is, the grammar is “permissive”, and
later stages of processing perform more rigorous checks.
The grammar is also not meant to represent the exact grammar used in the RTLIL frontend, since that gram-
mar is specific to processing by lex and yacc, is even more permissive, and is somewhat less understandable
than simple EBNF notation.
Finally, note that all statements (rules ending in `-stmt`) terminate in an end-of-line. Because of this, a
statement cannot be broken into multiple lines.

## 6.1 Lexical elements (p.235)


### 6.1.1 Characters (p.235)

An RTLIL file is a stream of bytes. Strictly speaking, a “character” in an RTLIL file is a single byte. The
lexer treats multi-byte encoded characters as consecutive single-byte characters. While other encodings may
work, UTF-8 is known to be safe to use. Byte order marks at the beginning of the file will cause an error.
ASCII spaces (32) and tabs (9) separate lexer tokens.
A `nonws` character, used in identifiers, is any character whose encoding consists solely of bytes above ASCII
space (32).
An `eol` is one or more consecutive ASCII newlines (10) and carriage returns (13).

### 6.1.2 Identifiers (p.235)

There are two types of identifiers in RTLIL:
- Publically visible identifiers
- Auto-generated identifiers
```
< id > ::= < public-id > | < autogen-id >
< public-id > ::= \ < nonws >+
< autogen-id > ::= $ < nonws >+
```


### 6.1.3 Values (p.235)

A value consists of a width in bits and a bit representation, most significant bit first. Bits may be any of:
- `0`: A logic zero value
- `1`: A logic one value
- `x`: An unknown logic value (or don’t care in case patterns)
- `z`: A high-impedance value (or don’t care in case patterns)
- `m`: A marked bit (internal use only)
- `-`: A don’t care value
When the bit representation has fewer bits than the width, it is padded to the width with the most significant
explicit bit, or `0` if the most significant explicit bit is `1`, or `x` if there are no explicit bits.
An integer is simply a signed integer value in decimal format. Warning: Integer constants are limited to 32
bits. That is, they may only be in the range [− 2147483648, 2147483648). Integers outside this range will
result in an error.
```
< value > ::= < decimal-digit >+ ' < binary-digit >*
< decimal-digit > ::= 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9
< binary-digit > ::= 0 | 1 | x | z | m | -
< integer > ::= -? < decimal-digit >+
```


### 6.1.4 Strings (p.236)

A string is a series of characters delimited by double-quote characters. Within a string, any character except
ASCII NUL (0) may be used. In addition, certain escapes can be used:
- `\n`: A newline
- `\t`: A tab
- `\ooo`: A character specified as a one, two, or three digit octal value
All other characters may be escaped by a backslash, and become the following character. Thus:
- `\\`: A backslash
- `\"`: A double-quote
- `\r`: An ‘r’ character

### 6.1.5 Comments (p.236)

A comment starts with a `#` character and proceeds to the end of the line. All comments are ignored.

## 6.2 File (p.236)

A file consists of an optional autoindex statement followed by zero or more modules.
```
< file > ::= < autoidx-stmt >? < module >*
```


### 6.2.1 Autoindex statements (p.236)

The autoindex statement raises the design’s autoindex value used by Yosys when it needs to generate a unique
name, e.g. `flattenN`. The N part is filled with the autoindex value, which is subsequently incremented. Each
design has its own autoindex value. It has to be dumped into RTLIL, otherwise e.g. dumping and running
a pass would have different properties than just running a pass on a warm design.
```
< autoidx-stmt > ::= autoidx < integer > < eol >
```


### 6.2.2 Modules (p.237)

Declares a module, with zero or more attributes, consisting of zero or more wires, memories, cells, processes,
and connections.
```
< module > ::= < attr-stmt >* < module-stmt > < module-body > < module-end-stmt >
< module-stmt > ::= module < id > < eol >
< module-body > ::= (< param-stmt >
                     | < conn-stmt >
                     | < wire >
                     | < memory >
                     | < cell >
                     | < process >)*
< param-stmt > ::= parameter < id > < constant >? < eol >
< constant > ::= < value > | < integer > | < string >
< module-end-stmt > ::= end < eol >
```


### 6.2.3 Attribute statements (p.237)

Declares an attribute with the given identifier and value.
```
< attr-stmt > ::= attribute < id > < constant > < eol >
```


### 6.2.4 Signal specifications (p.237)

A signal is anything that can be applied to a cell port, i.e. a constant value, all bits or a selection of bits
from a wire, or concatenations of those.
Warning: When an integer constant is a sigspec, it is always 32 bits wide, 2’s complement. For example, a
constant of − 1 is the same as `32'11111111111111111111111111111111`, while a constant of 1 is the same
as `32'1`.
See RTLIL::SigSpec for an overview of signal specifications.
```
< sigspec > ::= < constant >
           | < wire-id >
           | < sigspec > [ < integer > (:< integer >)? ]
           | { < sigspec >* }
```

When a `<wire-id>` is specified, the wire must have been previously declared.
When a signal slice is specified, the left-hand integer must be greather than or equal to the right-hand
integer.

### 6.2.5 Connections (p.237)

Declares a connection between the given signals.
```
< conn-stmt > ::= connect < sigspec > < sigspec > < eol >
```


### 6.2.6 Wires (p.237)

Declares a wire, with zero or more attributes, with the given identifier and options in the enclosing module.
See RTLIL::Cell and RTLIL::Wire for an overview of wires.
```
< wire > ::= < attr-stmt >* < wire-stmt >
< wire-stmt > ::= wire < wire-option >* < wire-id > < eol >
< wire-id > ::= < id >
< wire-option > ::= width < integer >
                 | offset < integer >
                 | input < integer >
                 | output < integer >
                 | inout < integer >
                 | upto
                 | signed
```


### 6.2.7 Memories (p.238)

Declares a memory, with zero or more attributes, with the given identifier and options in the enclosing
module.
See RTLIL::Memory for an overview of memory cells, and Memories for details about memory cell types.
```
< memory > ::= < attr-stmt >* < memory-stmt >
< memory-stmt > ::= memory < memory-option >* < id > < eol >
< memory-option > ::= width < integer >
                 | size < integer >
                 | offset < integer >
```


### 6.2.8 Cells (p.238)

Declares a cell, with zero or more attributes, with the given identifier and type in the enclosing module.
Cells perform functions on input signals. See Internal cell library for a detailed list of cell types.
```
< cell > ::= < attr-stmt >* < cell-stmt > < cell-body-stmt >* < cell-end-stmt >
< cell-stmt > ::= cell < cell-type > < cell-id > < eol >
< cell-id > ::= < id >
< cell-type > ::= < id >
< cell-body-stmt > ::= parameter (signed | real)? < id > < constant > < eol >
                     | connect < id > < sigspec > < eol >
< cell-end-stmt > ::= end < eol >
```


### 6.2.9 Processes (p.238)

Declares a process, with zero or more attributes, with the given identifier in the enclosing module. The body
of a process consists of zero or more assignments followed by zero or more switches and zero or more syncs.
See RTLIL::Process for an overview of processes.
```
< process > ::= < attr-stmt >* < proc-stmt > < process-body > < proc-end-stmt >
< proc-stmt > ::= process < id > < eol >
< process-body > ::= < assign-stmt >* < switch >* < sync >*
< assign-stmt > ::= assign < dest-sigspec > < src-sigspec > < eol >
< dest-sigspec > ::= < sigspec >
< src-sigspec > ::= < sigspec >
< proc-end-stmt > ::= end < eol >
```


### 6.2.10 Switches (p.239)

Switches test a signal for equality against a list of cases. Each case specifies a comma-separated list of signals
to check against. If there are no signals in the list, then the case is the default case. The body of a case
consists of zero or more assignments followed by zero or more switches. Both switches and cases may have
zero or more attributes.
```
< switch > ::= < switch-stmt > < case >* < switch-end-stmt >
< switch-stmt > ::= < attr-stmt >* switch < sigspec > < eol >
< case > ::= < attr-stmt >* < case-stmt > < case-body >
< case-stmt > ::= case < compare >? < eol >
< compare > ::= < sigspec > (, < sigspec >)*
< case-body > ::= < assign-stmt >* < switch >*
< switch-end-stmt > ::= end < eol >
```


### 6.2.11 Syncs (p.239)

Syncs update signals with other signals when an event happens. Such an event may be:
- An edge or level on a signal
- Global clock ticks
- Initialization
- Always
```
< sync > ::= < sync-stmt > < update-stmt >*
< sync-stmt > ::= sync < sync-type > < sigspec > < eol >
                 | sync global < eol >
                 | sync init < eol >
                 | sync always < eol >
< sync-type > ::= low | high | posedge | negedge | edge
< update-stmt > ::= update < dest-sigspec > < src-sigspec > < eol >
                 | < attr-stmt >* memwr < id > < sigspec > < sigspec > < sigspec > < constant >
  < eol >
```


# Auxiliary libraries (p.241)

The Yosys source distribution contains some auxiliary libraries that are compiled into Yosys and can be used
in plugins.

## 7.1 BigInt (p.241)

The files in `libs/bigint/`provide a library for performing arithmetic with arbitrary length integers. It is
written by Matt McCutchen.
The BigInt library is used for evaluating constant expressions, e.g. using the ConstEval class provided in
kernel/consteval.h.
See also: http://mattmccutchen.net/bigint/

## 7.2 dlfcn-win32 (p.241)

The `dlfcn` library enables runtime loading of plugins without requiring recompilation of Yosys. The files in
`libs/dlfcn-win32` provide an implementation of `dlfcn` for Windows.
See also: https://github.com/dlfcn-win32/dlfcn-win32

## 7.3 ezSAT (p.241)

The files in `libs/ezsat` provide a library for simplifying generating CNF formulas for SAT solvers. It also
contains bindings of MiniSAT. The ezSAT library is written by C. Wolf. It is used by the `sat` pass.

## 7.4 fst (p.241)

`libfst` files from gtkwave are included in `libs/fst` to support reading/writing signal traces from/to the
GTKWave developed FST format. This is primarily used in the `sim` command.

## 7.5 json11 (p.241)

For reading/writing designs from/to JSON, `read_json` and `write_json` should be used. For everything
else there is the json11 library:
json11 is a tiny JSON library for C++11, providing JSON parsing and serialization.
This library is used for outputting machine-readable statistics (`stat` with `-json` flag), using the RPC
frontend (`connect_rpc`), and the yosys-witness `yw` format.

## 7.6 MiniSAT (p.242)

The files in `libs/minisat` provide a high-performance SAT solver, used by the `sat` command.

## SHA1 (p.242)

The files in `libs/sha1/`provide a public domain SHA1 implementation written by Steve Reid, Bruce
Guenter, and Volker Grabsch. It is used for generating unique names when specializing parameterized
modules.

## 7.8 SubCircuit (p.242)

The files in `libs/subcircuit` provide a library for solving the subcircuit isomorphism problem. It is written
by C. Wolf and based on the Ullmann Subgraph Isomorphism Algorithm [Ull76]. It is used by the `extract`
pass.

# Auxiliary programs (p.243)

Besides the main yosys executable, the Yosys distribution contains a set of additional helper programs.

## 8.1 yosys-config (p.243)

The `yosys-config` tool (an auto-generated shell-script) can be used to query compiler options and other
information needed for building loadable modules for Yosys. See Writing extensions for details.
```
Usage: yosys-config [--exec] [--prefix pf] args..
       yosys-config --build modname.so cppsources..
Replacement args:
    --cxx /usr/bin/clang++
    --cxxflags -std=c++20 -fPIC -D_YOSYS_ -DYOSYS_VER="0.71+" -DYOSYS_MAJOR=0 \
                      -DYOSYS_MINOR=71 -DYOSYS_COMMIT= -I/work/_work/yosys/yosys/build/
  share/include
    --linkflags -fPIC -L/work/_work/yosys/yosys/build
    --ldflags (alias of --linkflags)
    --libs
    --ldlibs (alias of --libs)
    --bindir /work/_work/yosys/yosys/build
    --datdir /work/_work/yosys/yosys/build/share
All other args are passed through as they are.
Use --exec to call a command instead of generating output. Example usage:
  yosys-config --exec --cxx --cxxflags --ldflags -o plugin.so -shared plugin.cc --libs
The above command can be abbreviated as:
  yosys-config --build plugin.so plugin.cc
Use --prefix to change the prefix for the special args from '--' to
something else. Example:
  yosys-config --prefix @ bindir: @bindir
The args --bindir and --datdir can be directly followed by a slash and
additional text. Example:
```

```
yosys-config --datdir/simlib.v
```


## 8.2 yosys-filterlib (p.244)

The `yosys-filterlib` tool is a small utility that can be used to strip or extract information from a Liberty
file. This can be useful for removing sensitive or proprietary information such as timing or other trade
secrets.
```
Usage: yosys-filterlib [rules-file [liberty-file]]
   or: yosys-filterlib -verilogsim [liberty-file]
```


## 8.3 yosys-abc (p.244)

This is a fork of ABC with a small set of custom modifications that have not yet been accepted upstream.
Not all versions of Yosys work with all versions of ABC. So Yosys comes with its own yosys-abc to avoid
compatibility issues between the two.
```
usage: yosys-abc [-c cmd] [-q cmd] [-C cmd] [-Q cmd] [-f script] [-h] [-o file] [-s] [-t
  type] [-T type] [-x] [-b] [file]
    -c cmd execute commands `cmd'
    -q cmd execute commands `cmd' quietly
    -C cmd execute commands `cmd', then continue in interactive mode
    -Q cmd execute commands `cmd' quietly, then continue in interactive mode
    -F script execute commands from a script file and echo commands
    -f script execute commands from a script file
    -h print the command usage
    -o file specify output filename to store the result
    -s do not read any initialization file
    -t type specify input type (blif_mv (default), blif_mvs, blif, or none)
    -T type specify output type (blif_mv (default), blif_mvs, blif, or none)
    -x equivalent to '-t none -T none'
    -b running in bridge mode
```


## 8.4 yosys-smtbmc (p.244)

The `yosys-smtbmc` tool is a utility used by SBY for interacting with smt solvers.
```
yosys-smtbmc [options] <yosys_smt2_output>
    -h, --help
            show this message
    -t <num_steps>
    -t <skip_steps>:<num_steps>
    -t <skip_steps>:<step_size>:<num_steps>
        default: skip_steps=0, step_size=1, num_steps=20
```

```
-g
    generate an arbitrary trace that satisfies
    all assertions and assumptions.
-i
    instead of BMC run temporal induction
-c
    instead of regular BMC run cover analysis
-m <module_name>
    name of the top module
--smtc <constr_filename>
    read constraints file
--cex <cex_filename>
    read cex file as written by ABC's "write_cex -n"
--aig <prefix>
    read AIGER map file (as written by Yosys' "write_aiger -map")
    and AIGER witness file. The file names are <prefix>.aim for
    the map file and <prefix>.aiw for the witness file.
--aig <aim_filename>:<aiw_filename>
    like above, but for map files and witness files that do not
    share a filename prefix (or use different file extensions).
--aig-noheader
    the AIGER witness file does not include the status and
    properties lines.
--yw <yosys_witness_filename>
    read a Yosys witness.
--btorwit <btor_witness_filename>
    read a BTOR witness.
--noinfo
    only run the core proof, do not collect and print any
    additional information (e.g. which assert failed)
--presat
    check if the design with assumptions but without assertions
    is SAT before checking if assertions are UNSAT. This will
    detect if there are contradicting assumptions. In some cases
    this will also help to "warm up" the solver, potentially
    yielding a speedup.
--final-only
    only check final constraints, assume base case
```

```
--assume-skipped <start_step>
    assume asserts in skipped steps in BMC.
    no assumptions are created for skipped steps
    before <start_step>.
--dump-vcd <vcd_filename>
    write trace to this VCD file
    (hint: use 'write_smt2 -wires' for maximum
    coverage of signals in generated VCD file)
--dump-yw <yw_filename>
    write trace as a Yosys witness trace
--dump-vlogtb <verilog_filename>
    write trace as Verilog test bench
--vlogtb-top <hierarchical_name>
    use the given entity as top module for the generated
    Verilog test bench. The <hierarchical_name> is relative
    to the design top module without the top module name.
--dump-smtc <constr_filename>
    write trace as constraints file
--smtc-init
    write just the last state as initial constraint to smtc file
--smtc-top <old>[:<new>]
    replace <old> with <new> in constraints dumped to smtc
    file and only dump object below <old> in design hierarchy.
--noinit
    do not assume initial conditions in state 0
--dump-all
    when using -g or -i, create a dump file for each
    step. The character '%' is replaced in all dump
    filenames with the step number.
--append <num_steps>
    add <num_steps> time steps at the end of the trace
    when creating a counter example (this additional time
    steps will still be constrained by assumptions)
--binary
    dump anyconst values as raw bit strings
--keep-going
    continue BMC after the first failed assertion and report
    further failed assertions. To output multiple traces
    covering all found failed assertions, the character '%' is
    replaced in all dump filenames with an increasing number.
```

```
    In cover mode, don't stop when a cover trace contains a failed
    assertion.
--check-witness
    check that the used witness file contains sufficient
    constraints to force an assertion failure.
--detect-loops
    check if states are unique in temporal induction counter examples
    (this feature is experimental and incomplete)
--incremental
    run in incremental mode (experimental)
--track-assumes
    track individual assumptions and report a subset of used
    assumptions that are sufficient for the reported outcome. This
    can be used to debug PREUNSAT failures as well as to find a
    smaller set of sufficient assumptions.
--minimize-assumes
    when using --track-assumes, solve for a minimal set of sufficient assumptions.
-s <solver>
    set SMT solver: z3, yices, boolector, bitwuzla, cvc4, cvc5, mathsat, dummy
    default: yices
-S <opt>
    pass <opt> as command line argument to the solver
--timeout <value>
    set the solver timeout to the specified value (in seconds).
--logic <smt2_logic>
    use the specified SMT2 logic (e.g. QF_AUFBV)
--dummy <filename>
    if solver is "dummy", read solver output from that file
    otherwise: write solver output to that file
--smt2-option <option>=<value>
    enable an SMT-LIBv2 option.
-v
    enable debug output
--unroll
    unroll uninterpreted functions
--noincr
    don't use incremental solving, instead restart solver for
    each (check-sat). This also avoids (push) and (pop).
```

```
--noprogress
    disable timer display during solving
    (this option is set implicitly on Windows)
--dump-smt2 <filename>
    write smt2 statements to file
--info <smt2-info-stmt>
    include the specified smt2 info statement in the smt2 output
--nocomments
    strip all comments from the generated smt2 code
```


## 8.5 yosys-witness (p.248)

`yosys-witness` is a new tool to inspect and convert yosys witness traces. This is used in SBY and SCY for
producing traces in a consistent format independent of the solver.
```
Usage: yosys-witness [OPTIONS] COMMAND [ARGS]...
Options:
  --help Show this message and exit.
Commands:
  aiw2yw Convert an AIGER witness trace into a Yosys witness trace.
  display Display a Yosys witness trace in a human readable format.
  stats Display statistics of a Yosys witness trace.
  wit2yw Convert a BTOR witness trace into a Yosys witness trace.
  yw2aiw Convert a Yosys witness trace into an AIGER witness trace.
  yw2yw Transform a Yosys witness trace.
```

**Note:**
`yosys-witness` requires click Python package for use.
