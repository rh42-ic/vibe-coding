# Chapter 10.1.1–10.1.4: Env Vars, I/O & Kernel Commands

## Section Contents

- [Command line reference (p.409)](#command-line-reference-p409)
- [10.1 Command reference (p.410)](#101-command-reference-p410)
  - [10.1.1 Yosys environment variables (p.410)](#1011-yosys-environment-variables-p410)
  - [10.1.2 Reading input files (p.411)](#1012-reading-input-files-p411)
    - [connect_rpc - connect to RPC frontend (p.411)](#connect_rpc---connect-to-rpc-frontend-p411)
    - [read - load HDL designs (p.412)](#read---load-hdl-designs-p412)
    - [read_aiger - read AIGER file (p.413)](#read_aiger---read-aiger-file-p413)
    - [read_blif - read BLIF file (p.413)](#read_blif---read-blif-file-p413)
    - [read_json - read JSON file (p.414)](#read_json---read-json-file-p414)
    - [read_liberty - read cells from liberty file (p.414)](#read_liberty---read-cells-from-liberty-file-p414)
    - [read_rtlil - read modules from RTLIL file (p.415)](#read_rtlil---read-modules-from-rtlil-file-p415)
    - [read_slang - read SystemVerilog (slang) (p.416)](#read_slang---read-systemverilog-slang-p416)
    - [read_verilog - read modules from Verilog file (p.425)](#read_verilog---read-modules-from-verilog-file-p425)
    - [read_verilog_file_list - parse a Verilog file list (p.429)](#read_verilog_file_list---parse-a-verilog-file-list-p429)
    - [slang_defaults - set default options for read_slang (p.429)](#slang_defaults---set-default-options-for-read_slang-p429)
    - [slang_version - display revision of slang frontend (p.429)](#slang_version---display-revision-of-slang-frontend-p429)
    - [test_slangdiag - test diagnostics emission by the slang frontend (p.430)](#test_slangdiag---test-diagnostics-emission-by-the-slang-frontend-p430)
    - [test_slangexpr - test expression evaluation within slang frontend (p.430)](#test_slangexpr---test-expression-evaluation-within-slang-frontend-p430)
    - [verific - load Verilog and VHDL designs using Verific (p.430)](#verific---load-verilog-and-vhdl-designs-using-verific-p430)
    - [verilog_defaults - set default options for read_verilog (p.436)](#verilog_defaults---set-default-options-for-read_verilog-p436)
    - [verilog_defines - define and undefine verilog defines (p.437)](#verilog_defines---define-and-undefine-verilog-defines-p437)
  - [10.1.3 Writing output files (p.437)](#1013-writing-output-files-p437)
    - [dump - print parts of the design in RTLIL format (p.437)](#dump---print-parts-of-the-design-in-rtlil-format-p437)
    - [jny - write design and metadata (p.438)](#jny---write-design-and-metadata-p438)
    - [json - write design in JSON format (p.439)](#json---write-design-in-json-format-p439)
    - [write_aiger - write design to AIGER file (p.439)](#write_aiger---write-design-to-aiger-file-p439)
    - [write_aiger2 - (experimental) write design to AIGER file (p.440)](#write_aiger2---experimental-write-design-to-aiger-file-p440)
    - [write_blif - write design to BLIF file (p.441)](#write_blif---write-design-to-blif-file-p441)
    - [write_btor - write design to BTOR file (p.443)](#write_btor---write-design-to-btor-file-p443)
    - [write_cxxrtl - convert design to C++ RTL simulation (p.443)](#write_cxxrtl---convert-design-to-c-rtl-simulation-p443)
    - [write_edif - write design to EDIF netlist file (p.448)](#write_edif---write-design-to-edif-netlist-file-p448)
    - [write_firrtl - write design to a FIRRTL file (p.449)](#write_firrtl---write-design-to-a-firrtl-file-p449)
    - [write_functional_cxx - convert design to C++ using the functional backend (p.449)](#write_functional_cxx---convert-design-to-c-using-the-functional-backend-p449)
    - [write_functional_rosette - Generate Rosette compatible Racket from Functional IR (p.450)](#write_functional_rosette---generate-rosette-compatible-racket-from-functional-ir-p450)
    - [write_functional_smt2 - Generate SMT-LIB from Functional IR (p.450)](#write_functional_smt2---generate-smt-lib-from-functional-ir-p450)
    - [write_intersynth - write design to InterSynth netlist file (p.450)](#write_intersynth---write-design-to-intersynth-netlist-file-p450)
    - [write_jny - generate design metadata (p.451)](#write_jny---generate-design-metadata-p451)
    - [write_json - write design to a JSON file (p.451)](#write_json---write-design-to-a-json-file-p451)
    - [write_rtlil - write design to RTLIL file (p.456)](#write_rtlil---write-design-to-rtlil-file-p456)
    - [write_simplec - convert design to simple C code (p.457)](#write_simplec---convert-design-to-simple-c-code-p457)
    - [write_smt2 - write design to SMT-LIBv2 file (p.457)](#write_smt2---write-design-to-smt-libv2-file-p457)
    - [write_smv - write design to SMV file (p.461)](#write_smv---write-design-to-smv-file-p461)
    - [write_spice - write design to SPICE netlist file (p.461)](#write_spice---write-design-to-spice-netlist-file-p461)
    - [write_table - write design as connectivity table (p.462)](#write_table---write-design-as-connectivity-table-p462)
    - [write_verilog - write design to Verilog file (p.462)](#write_verilog---write-design-to-verilog-file-p462)
    - [write_xaiger - write design to XAIGER file (p.465)](#write_xaiger---write-design-to-xaiger-file-p465)
    - [write_xaiger2 - write module to XAIGER file (p.466)](#write_xaiger2---write-module-to-xaiger-file-p466)
  - [10.1.4 Yosys kernel commands (p.466)](#1014-yosys-kernel-commands-p466)
    - [echo - turning echoing back of commands on and off (p.466)](#echo---turning-echoing-back-of-commands-on-and-off-p466)
    - [help - display help messages (p.467)](#help---display-help-messages-p467)
    - [history - show last interactive commands (p.467)](#history---show-last-interactive-commands-p467)
    - [license - print license terms (p.467)](#license---print-license-terms-p467)
    - [script - execute commands from file or wire (p.468)](#script---execute-commands-from-file-or-wire-p468)
    - [shell - enter interactive command mode (p.468)](#shell---enter-interactive-command-mode-p468)
    - [tcl - execute a TCL script file (p.469)](#tcl---execute-a-tcl-script-file-p469)

---


# Command line reference (p.409)

```
Usage:
yosys [OPTION...] [<infile> [..]]
operation options:
    -b, --backend <backend>
        use <backend> for the output file specified on the
command line
    -f, --frontend <frontend>
        use <frontend> for the input files on the command line
-s, --scriptfile <scriptfile>
        execute the commands in <scriptfile>
-c, --tcl-scriptfile <tcl_scriptfile>
        execute the commands in the TCL <tcl_scriptfile> (see
'help tcl' for details)
    -C, --tcl-interactive
        enters TCL interactive shell mode
    -p, --commands <commands>
        execute <commands> (to chain commands, separate them
with semicolon + whitespace: 'cmd1; cmd2')
    -r, --top <top>
        elaborate the specified HDL <top> module
    -m, --plugin <plugin>
        load the specified <plugin> module
-D, --define <define>[=<value>]
        set the specified Verilog define to <value> if supplied
via command "read -define"
    -S, --synth
        shortcut for calling the "synth" command, a default
script for transforming the Verilog input to a gate-level netlist. For example: yosys -
o output.blif -S input.v For more complex synthesis jobs it is recommended to use the
read_* and write_* commands in a script file instead of specifying input and output
files on the command line.
    -H
        print the command list
    -h, --help [<command>]
        print this help message. If given, print help for
<command>.
    -V, --version
        print version information and exit
    --git-hash
        print git commit hash and exit
logging options:
    -Q
        suppress printing of banner (copyright, disclaimer,
version)
    -T
        suppress printing of footer (log hash, version, timing
statistics)
    --no-version
        suppress writing out Yosys version anywhere excluding -V,
--version
    -q, --quiet
        quiet operation. Only write warnings and error messages
to console. Use this option twice to also quiet warning messages
```

```
    -v, --verbose <level>
        print log headers up to <level> to the console. Implies -
q for everything except the 'End of script.' message.
    -t, --timestamp
        annotate all log messages with a time stamp
    -d, --detailed-timing
        print more detailed timing stats at exit
    -l, --logfile <logfile>
        write log messages to <logfile>
-L, --line-buffered-logfile <logfile>
        like -l but open <logfile> in line buffered mode
    -o, --outfile <outfile>
        write the design to <outfile> on exit
-P, --dump-design <header_id>[:<filename>]
        dump the design when printing the specified log header
to a file. yosys_dump_<header_id>.il is used as filename if none is specified. Use 'ALL
' as <header_id> to dump at every header.
-W, --warning-as-warning <regex>
        print a warning for all log messages matching <regex>
-w, --warning-as-message <regex>
        if a warning message matches <regex>, it is printed as
regular message instead
-e, --warning-as-error <regex>
        if a warning message matches <regex>, it is printed as
error message instead
    -E, --deps-file <depsfile>
        write a Makefile dependencies file <depsfile> with input
and output file names
    --no-color
        disable colored output
developer options:
    -X, --trace
        enable tracing of core data structure changes. for
debugging
    -M, --randomize-pointers
        will slightly randomize allocated pointer addresses. for
debugging
    -A, --abort
        will call abort() at the end of the script. for debugging
-x, --experimental <feature> do not print warnings for the experimental <feature>
    -g, --debug
        globally enable debug log messages
    --perffile <perffile>
        write a JSON performance log to <perffile>
```


## 10.1 Command reference (p.410)

List of all commands

### 10.1.1 Yosys environment variables (p.410)

```
HOME
```

Yosys command history is stored in `$HOME/.yosys_history`. Graphics (from `show` and `viz` com-
mands) will output to this directory by default. This environment variable is also used in some cases
for resolving filenames with `~`.
```
PATH
```

May be used in OpenBSD builds for finding the location of Yosys executable.
```
TMPDIR
```

Used for storing temporary files.
```
ABC
```

When compiling Yosys with out-of-tree ABC using `YOSYS_ABC_EXECUTABLE`, this variable can be used
to override the external ABC executable.
```
YOSYS_NOVERIFIC
```

If Yosys was built with Verific, this environment variable can be used to temporarily disable Verific
support.
`YOSYS_COVER_DIR` and `YOSYS_COVER_FILE`
When using code coverage, these environment variables control the output file name/location.
```
YOSYS_ABORT_ON_LOG_ERROR
```

Can be used for debugging Yosys internals. Setting it to 1 causes abort() to be called when Yosys
terminates with an error message.

### 10.1.2 Reading input files (p.411)


#### connect_rpc - connect to RPC frontend (p.411)

`yosys> help connect_rpc`

```
connect_rpc -exec <command> [args...]
connect_rpc -path <path>
Load modules using an out-of-process frontend.
    -exec <command>
        [args...run <command> with arguments [args...]. send requests]
        on stdin, read
        responses from stdout.
    -path <path>
        connect to Unix domain socket at <path>. (Unix)
        connect to bidirectional byte-type named pipe at <path>.
        (Windows)
A simple JSON-based, newline-delimited protocol is used for communicating with
the frontend. Yosys requests data from the frontend by sending exactly 1 line
of JSON. Frontend responds with data or error message by replying with exactly
1 line of JSON as well.
    -> {"method": "modules"}
    <- {"modules": ["<module-name>", ...]}
    <- {"error": "<error-message>"}
        request for the list of modules that can be derived by this frontend.
        the 'hierarchy' command will call back into this frontend if a cell
        with type <module-name> is instantiated in the design.
    -> {"method": "derive", "module": "<module-name">, "parameters": {
        "<param-name>": {"type": "[unsigned|signed|string|real]",
        "value": "<param-value>"}, ...}}
    <- {"frontend": "[rtlil|verilog|...]","source": "<source>"}}
    <- {"error": "<error-message>"}
        request for the module <module-name> to be derived for a specific set of
        parameters. <param-name> starts with \ for named parameters, and with $
        for unnamed parameters, which are numbered starting at 1.<param-value>
```

```
for integer parameters is always specified as a binary string of
unlimited precision. the <source> returned by the frontend is
hygienically parsedby a built-in Yosys <frontend>, allowing the RPC
frontend to return anyconvenient representation of the module. the
derived module is cached,so the response should be the same whenever the
same set of parameters is provided.
```

**Note:**
Help text automatically generated from `frontends/rpc/rpc_frontend.cc:347`

#### read - load HDL designs (p.412)

`yosys> help read`

```
read {-vlog95|-vlog2k|-sv2005|-sv2009|-sv2012|-sv2017|-sv2023|-sv|-formal} <verilog-file>.
.
Load the specified Verilog/SystemVerilog files. (Full SystemVerilog support
is only available via Verific.)
Additional -D<macro>[=<value>] options may be added after the option indicating
the language version (and before file names) to set additional verilog defines.
read {-vhdl87|-vhdl93|-vhdl2k|-vhdl2008|-vhdl2019|-vhdl} <vhdl-file>..
Load the specified VHDL files. (Requires Verific.)
read {-edif} <edif-file>..
Load the specified EDIF files. (Requires Verific.)
read {-liberty} <liberty-file>..
Load the specified Liberty files.
    -lib
        only create empty blackbox modules
read {-f|-F} <command-file>
Load and execute the specified command file.
Check verific command for more information about supported commands in file.
read -define <macro>[=<value>]..
Set global Verilog/SystemVerilog defines.
read -undef <macro>..
Unset global Verilog/SystemVerilog defines.
read -incdir <directory>
Add directory to global Verilog/SystemVerilog include directories.
read -verific
read -noverific
Subsequent calls to 'read' will either use or not use Verific. Calling 'read'
with -verific will result in an error on Yosys binaries that are built without
Verific support. The default is to use Verific if it is available.
```

**Note:**
Help text automatically generated from `frontends/verific/read.cc:28`

#### read_aiger - read AIGER file (p.413)

`yosys> help read_aiger`

```
read_aiger [options] [filename]
Load module from an AIGER file into the current design.
    -module_name <module_name>
        name of module to be created (default: <filename>)
    -clk_name <wire_name>
        if specified, AIGER latches to be transformed into $_
        DFF_P_ cells
        clocked by wire of this name. otherwise, $_FF_ cells
        will be used
    -map <filename>
        read file with port and latch symbols
    -xaiger
        read XAIGER extensions
```

**Note:**
Help text automatically generated from `frontends/aiger/aigerparse.cc:976`

#### read_blif - read BLIF file (p.413)

`yosys> help read_blif`

```
read_blif [options] [filename]
Load modules from a BLIF file into the current design.
    -sop
        Create $sop cells instead of $lut cells
    -wideports
        Merge ports that match the pattern 'name[int]' into a
        single
        multi-bit port 'name'.
```

**Note:**
Help text automatically generated from `frontends/blif/blifparse.cc:663`

#### read_json - read JSON file (p.414)

`yosys> help read_json`

```
read_json [filename]
Load modules from a JSON file into the current design See "help write_json"
for a description of the file format.
```

**Note:**
Help text automatically generated from `frontends/json/jsonparse.cc:631`

#### read_liberty - read cells from liberty file (p.414)

`yosys> help read_liberty`

```
read_liberty [filename]
Read cells from liberty file as modules into current design.
    -lib
        only create empty blackbox modules
    -wb
        mark imported cells as whiteboxes
    -nooverwrite
        ignore re-definitions of modules. (the default behavior
        is to
        create an error message if the existing module is not a
        blackbox
        module, and overwrite the existing module if it is a
        blackbox module.)
    -overwrite
        overwrite existing modules with the same name
    -ignore_miss_func
        ignore cells with missing function specification of
        outputs
    -ignore_miss_dir
        ignore cells with a missing or invalid direction
        specification on a pin
    -ignore_miss_data_latch
        ignore latches with missing data and/or enable pins
    -ignore_buses
        ignore cells with bus interfaces (wide ports)
    -setattr <attribute_name>
        set the specified attribute (to the value 1) on all
        loaded modules
    -unit_delay
        import combinational timing arcs under the unit delay
        model
```

**Note:**
Help text automatically generated from `frontends/liberty/liberty.cc:439`

#### read_rtlil - read modules from RTLIL file (p.415)

`yosys> help read_rtlil`

```
read_rtlil [filename]
Load modules from an RTLIL file to the current design. (RTLIL is a text
representation of a design in yosys's internal format.)
    -nooverwrite
        ignore re-definitions of modules. (the default behavior
        is to
        create an error message if the existing module is not a
        blackbox
        module, and overwrite the existing module if it is a
        blackbox module.)
    -overwrite
        overwrite existing modules with the same name
    -lib
        only create empty blackbox modules
    -legalize
        prevent semantic errors (e.g. reference to unknown wire,
        redefinition of wire/cell)
        by deterministically rewriting the input into something
        valid. Useful when using
        fuzzing to generate random but valid RTLIL.
```

**Note:**
Help text automatically generated from `frontends/rtlil/rtlil_frontend.cc:1108`

#### read_slang - read SystemVerilog (slang) (p.416)

`yosys> help read_slang`

```
read_slang [options] [filename]
Read SystemVerilog sources and elaborate a design hierarchy into word-level
netlist form.
    --std (1364-2005 | 1800-2017 | 1800-2023 | latest)
        The version of the Verilog or SystemVerilog language to
        use
    -j, --threads <count>
        The number of threads to use to parallelize parsing
    --single-unit
        Treat all input files as a single compilation unit
    -v, --libfile < file-pattern
        One or more library files, which are separate > [, . . .]
        compilation units where
        modules are not automatically instantiated
    --libmap < file-pattern
        One or more library map files to parse for library name > [, . . .]
        mappings and
        file lists
    -y, --libdir < dir-pattern
        Library search paths, which will be searched for > [, . . .]
        missing modules
    --dir-prefix <prefix>
        Directory prefix to prepend to source file paths when
        the file is not
        found at the listed path. Multiple prefixes are tried
        in the order
        they are specified. Must be specified before the source
        files that may
        need it.
    -Y, --libext, + libext <ext>
        Additional library file extensions to search
    --exclude-ext <ext>
        Exclude provided source files with these extensions
    -f < file-pattern
        > [, One or more command files containing additional program . . .]
        options. Paths
        in the file are considered relative to the current
        directory.
    -F < file-pattern
        > [, One or more command files containing additional program . . .]
        options. Paths
        in the file are considered relative to the file itself.
    -C < file-pattern
        > [, One or more files containing independent compilation . . .]
        unit listings.
```

```
    The files accept a subset of options that pertain
    specifically to
    parsing that unit and optionally including it in a
    library.
--show-parsed-files
    Print the name and kind of each file as it is parsed.
-I, --include-directory
    Additional include search paths, + incdir < dir-pattern > [, . . .]
--isystem < dir-pattern
    Additional system include search paths > [, . . .]
--disable-local-includes
    Disables "local" include path lookup, where include
    directives search
    relative to the file containing the directive first
--incdir-first
    Search user-specified include directories (+incdir/-I)
    before the
    local directory of the file containing the include
    directive. This
    matches the behavior of VCS and similar simulators
-D, --define-macro
    , Define <macro> to <value> (or 1 if <value> ommitted) in + define <macro>= <value>
    all source
    files
-U, --undefine-macro
    Undefine macro name at the start of all source files <macro>
--max-include-depth
    Maximum depth of nested include files allowed <depth>
--libraries-inherit-macros
    If true, library files will inherit macro definitions
    from the primary
    source files. --single-unit must also be passed when
    this option is
    used.
--enable-legacy-protect
    If true, the preprocessor will support legacy protected
    envelope
    directives, for compatibility with old Verilog tools
--translate-off-format
    Set a format for comment directives that mark a region <common>, <start>, <end>
    of disabled
    source text. The format is a common keyword, a start
    word, and an end
    word, each separated by commas. For example,
    'pragma,translate_off,translate_on'
--map-keyword-version
    Indicates that any files used during parsing which < keyword-version >+ < file-pattern > [, . . .].
    match the given
```

```
    patterns should be parsed using the provided language
    keywords
    version, as if they contained a `begin_keywords
    directive. For example
    '1364-2005+*.v,*.vh'
--allow-macro-trailing-space
    If true, the preprocessor will allow trailing
    whitespaces after the
    continuation character in a macro definition
--allow-missing-protected-scope-end
    If true, the preprocessor will assume that a missing
    end of scope
    keyword for a module/program/package/class inside an
    include file with
    protected code has the end of scope keyword inside the
    protected code.
    This only works if the include file with protected code
    does not
    include any other files.
--max-parse-depth
    Maximum depth of nested language constructs allowed <depth>
--max-lexer-errors
    Maximum number of errors that can occur during lexing <count>
    before the rest
    of the file is skipped
--top <name>
    One or more top-level modules to instantiate (instead
    of figuring it
    out automatically)
-G <name>= <value>
    One or more parameter overrides to apply when
    instantiating top-level
    modules
-L <library>
    A list of library names that controls the priority
    order for module
    lookup
--defaultLibName
    <name> Sets the name of the default library
--define-system-task
    Define a custom system task or function. The subroutine <prototype>
    name must
    start with '$'. Optionally include a port list and, for
    functions, a
    return type using standard SystemVerilog syntax (e.g.
    'function int
    $my_func(int a, string b)'). If neither a port list nor
    a return type
    is specified the subroutine accepts any number of
```

```
    arguments and is
    treated as a task.
--max-hierarchy-depth
    Maximum depth of the design hierarchy <depth>
--max-generate-steps
    Maximum number of steps that can occur during generate <steps>
    block
    evaluation before giving up
--max-constexpr-depth
    Maximum depth of a constant evaluation call stack <depth>
--max-constexpr-steps
    Maximum number of steps that can occur during constant <steps>
    evaluation
    before giving up
--max-constant-size
    Maximum number of bits a single constant value can <bits>
    occupy during
    constant evaluation before giving up
--constexpr-backtrace-limit
    Maximum number of frames to show when printing a <limit>
    constant evaluation
    backtrace; the rest will be abbreviated
--max-instance-array
    Maximum number of instances allowed in a single <limit>
    instance array
--max-enum-values
    Maximum number of members allowed in a single enum <limit>
    declaration
--max-udp-coverage-notes
    Maximum number of UDP coverage notes that will be <limit>
    generated for a
    single warning about missing edge transitions
-T, --timing min |
    typ Select which value to consider in min:typ:max | max
    expressions. Valid
    options: 'min', 'typ', 'max'
--timescale <base>
    Default time scale to use for design elements that don / <precision>
    't specify one
    explicitly
--compat <mode>
    Attempt to increase compatibility with the specified
    tool. Valid
    options: 'default', 'vcs', 'all'
--allow-use-before-declare
    Don't issue an error for use of names before their
    declarations
--relax-enum-conversions
    Allow all integral types to convert implicitly to enum
    types
--relax-string-conversions
    Allow string types to convert implicitly to integral
    types
--allow-hierarchical-const
    Allow hierarchical references in constant expressions
--allow-toplevel-iface-ports
    Allow top-level modules to have interface ports
--allow-recursive-implicit-call
    Allow implicit call expressions to be recursive
    function calls
--allow-bare-value-param-assigment
    Allow module parameter assignments to elide the
    parentheses
--allow-self-determined-stream-concat
    Allow self-determined streaming concatenation
    expressions
--allow-merging-ansi-ports
    Allow merging ANSI port declarations with nets and
    variables declared
    in the instance body
--allow-genblk-reference
    Allow references to unnamed generate blocks via their
    external names
    (e.g. genblk1)
--allow-virtual-iface-with-override
    Allow interface instances that are bind/defparam
    targets to be
    assigned to virtual interfaces
--allow-array-concat-assign-pattern
    Allow assignment pattern expressions to be used in
    unpacked array
    concatenations. The LRM states that these are not
    assignment-like
    contexts but some tools allow it anyway.
--allow-lib-module-redef
    Allow multiple definitions of the same module,
    interface, program, or
    primitive at the root scope within the same library
    when the
    conflicting definition comes from a library file (-v / -
    -libfile); the
    first definition is kept and subsequent library-file
    redefinitions are
    silently discarded
--allow-cross-auto-bin-max
    Allow the legacy SystemVerilog 3.1a cross_auto_bin_max
    coverage option
```

```
    to be set on covergroups and crosses. The option is
    accepted and
    ignored.
--infer-input-ports-as-vars
    Infer ANSI input ports that have an explicit data type
    as variables
    instead of nets. By default such ports are treated as
    nets, following
    the LRM.
--lint-only
    Only perform linting of code, don't try to elaborate a
    full hierarchy
--disable-instance-caching
    Disable the use of instance caching, which normally
    allows skipping
    duplicate instance bodies to save time when elaborating
--ignore-unknown-modules
    Don't issue an error for instantiations of unknown
    modules, interface,
    and programs
--disallow-refs-to-unknown-instances
    When using --ignore-unknown-modules, explicitly
    disallow references to
    ignored module instances by issuing an error
--color-diagnostics
    Always print diagnostics in color. If this option is
    unset, colors
    will be enabled if a color-capable terminal is detected.
--diag-column
    Show column numbers in diagnostic output
--diag-column-unit
    Unit for column numbers in diagnostics. Valid options: <unit>
    'byte',
    'display'
--diag-location
    Show location information in diagnostic output
--diag-source
    Show source line or caret info in diagnostic output
--diag-option
    Show option names in diagnostic output
--diag-include-stack
    Show include stacks in diagnostic output
--diag-macro-expansion
    Show macro expansion backtraces in diagnostic output
--diag-abs-paths
    Display absolute paths to files in diagnostic output
--diag-hierarchy
    always Show hierarchy locations in diagnostic output. Valid | never | auto
    options: 'auto',
    'always', 'never'
--diag-json <file>
    Dump all diagnostics in JSON format to the specified
    file, or '-' for
    stdout
--error-limit <limit>
    Limit on the number of errors that will be printed.
    Setting this to
    zero will disable the limit.
--suppress-warnings
    One or more paths in which to suppress warnings < file-pattern > [, . . .]
--suppress-macro-warnings
    One or more paths in which to suppress warnings that < file-pattern > [, . . .]
    originate in
    macro expansions
-W <warning>
    Control the specified warning
--waiver-file <file>
    Path to TOML file containing diagnostic waiver rules
    (repeatable)
--print-unused-waivers
    Print detailed information about unused diagnostic
    waivers
--depfile-target
    Output depfile lists in makefile format, creating the
    file with
    `<target>:` as the make target
--Mall, --all-deps
    Generate dependency file list of all files used during <file>
    parsing
--Minclude, --include-deps
    Generate dependency file list of just include files <file>
    that were used
    during parsing
--Mmodule, --module-deps
    Generate dependency file list of source files parsed, <file>
    excluding
    include files
--depfile-trim
    Trim unreferenced files before generating dependency
    lists (also
    implies --depfile-sort)
--depfile-sort
    Topologically sort the emitted files in dependency lists
--dfa-unique-priority
    Respect the 'unique' and 'priority' keywords when
    analyzing data flow
    through case statements
--dfa-four-state
    Require that case items cover X and Z bits to assume
    full coverage in
    data flow analysis
--max-case-analysis-steps
    Maximum number of steps that can occur during case <steps>
    analysis before
    giving up
--max-loop-analysis-steps
    Maximum number of steps that can occur during loop <steps>
    analysis before
    giving up
--allow-multi-driven-locals
    Allow subroutine local variables to be driven from
    multiple
    always_comb/_ff blocks
--allow-dup-initial-drivers
    Allow signals driven in an always_comb or always_ff
    block to also be
    driven by initial blocks
--cmd-ignore <vendor_cmd>
    Define rule to ignore vendor command <vendor_cmd> with, <N>
    its following
    <N> parameters. A command of the form +xyz will also
    match any vendor
    command of the form +xyz+abc, as +abc is the command's
    argument, and
    doesn't need to be matched.
--cmd-rename <vendor_cmd>
    Define rule to rename vendor command <vendor_cmd> into, <slang_cmd>
    existing
    <slang_cmd>
--ignore-directive
    Ignore preprocessor directive and all its arguments <directive>
    until EOL
--dump-ast
    Dump the AST
--no-proc
    Disable lowering of processes
--keep-hierarchy
    Keep hierarchy (experimental; may crash)
--best-effort-hierarchy
    Keep hierarchy in a 'best effort' mode
--ignore-timing
    Ignore delays for synthesis
--ignore-initial
    Ignore initial blocks for synthesis
--ignore-assertions
    Ignore assertions and formal statements in input
--unroll-limit <limit>
    Set unrolling limit (default: 4000)
--no-implicit-memories
    Disable implicit memory inference. Without this option
    used, all
    variables with at least one unpacked dimension are
    candidates for
    memory inference. With this option used, inference will
    be restricted
    to those variables annotated with one of the following
    memory style
    attributes: ram_block, rom_block, ram_style, rom_style,
    ramstyle,
    romstyle, syn_ramstyle, syn_romstyle
--empty-blackboxes
    Assume empty modules are blackboxes
--ast-compilation-only
    For developers: stop after the AST is fully compiled
--no-default-translate-off-format
    Do not interpret any comment directives marking
    disabled input unless
    specified with '--translate-off-format'
--allow-dual-edge-ff
    Allow synthesis of dual-edge flip-flops (@(edge))
--no-synthesis-define
    Don't add implicit -D SYNTHESIS
--blackboxed-module
    Mark the named module for blackboxing. Whenever an
    instance of the
    given module is found in the designhierarchy, its
    content will not be
    elaborated and instead the instance will be imported as
    a black box.
--udp-handling
    Set the processing mode for user defined primitives.
    When set to
    'blackboxes' the UDP is treated as a blackboxed
    instance. When set to
    'error', an error is emitted if a UDP is encountered.
    By default, the
    frontend emits an error.. Valid options: 'error',
    'blackboxes'
--compat-mode
    Deprecated option which is effectively always on. The
    old help message
    was "Be relaxed about the synthesis semantics of some
```

```
    language
    constructs"
--extern-modules
    Deprecated option which is effectively always on. The
    old help message
    was "Import as an instantiable blackbox any module
    which was
    previously loaded into the current design with a Yosys
    command; this
    allows composing hierarchy of SystemVerilog and non-
    SystemVerilog
    modules"
```

**Note:**
Help text automatically generated from `frontends/slang/lib/src/yosys_plugin/driver.`
```
cc:363
```


#### read_verilog - read modules from Verilog file (p.425)

`yosys> help read_verilog`

```
read_verilog [options] [filename]
Load modules from a Verilog file to the current design. A large subset of
Verilog-2005 is supported.
    -sv
        enable support for SystemVerilog features. (only a
        small subset
        of SystemVerilog is supported)
    -formal
        enable support for SystemVerilog assertions and some
        Yosys extensions
        replace the implicit -D SYNTHESIS with -D FORMAL
    -nosynthesis
        don't add implicit -D SYNTHESIS
    -noassert
        ignore assert() statements
    -noassume
        ignore assume() statements
    -norestrict
        ignore restrict() statements
    -assume-asserts
        treat all assert() statements like assume() statements
    -assert-assumes
        treat all assume() statements like assert() statements
    -nodisplay
        suppress output from display system tasks ($display et.
        al).
        This does not affect the output from a later 'sim'
        command.
    -debug
        alias for -dump_ast1 -dump_ast2 -dump_vlog1 -dump_vlog2
        -yydebug
    -dump_ast1
        dump abstract syntax tree (before simplification)
    -dump_ast2
        dump abstract syntax tree (after simplification)
    -no_dump_ptr
        do not include hex memory addresses in dump (easier to
        diff dumps)
    -dump_vlog1
        dump ast as Verilog code (before simplification)
    -dump_vlog2
        dump ast as Verilog code (after simplification)
    -dump_rtlil
        dump generated RTLIL netlist
    -yydebug
        enable parser debug output
    -nolatches
        usually latches are synthesized into logic loops
        this option prohibits this and sets the output to 'x'
        in what would be the latches hold condition
        this behavior can also be achieved by setting the
        'nolatches' attribute on the respective module or
        always block.
    -nomem2reg
        under certain conditions memories are converted to
        registers
        early during simplification to ensure correct handling
        of
        complex corner cases. this option disables this
        behavior.
        this can also be achieved by setting the 'nomem2reg'
        attribute on the respective module or register.
        This is potentially dangerous. Usually the front-end
        has good
        reasons for converting an array to a list of registers.
        Prohibiting this step will likely result in incorrect
        synthesis
        results.
    -mem2reg
        always convert memories to registers. this can also be
        achieved by setting the 'mem2reg' attribute on the
```

```
    respective
    module or register.
-nomeminit
    do not infer $meminit cells and instead convert
    initialized
    memories to registers directly in the front-end.
-ppdump
    dump Verilog code after pre-processor
-nopp
    do not run the pre-processor
-nodpi
    disable DPI-C support
-noblackbox
    do not automatically add a (* blackbox *) attribute to
    an
    empty module.
-lib
    only create empty blackbox modules. This implies -
    DBLACKBOX.
    modules with the (* whitebox *) attribute will be
    preserved.
    (* lib_whitebox *) will be treated like (* whitebox *).
-nowb
    delete (* whitebox *) and (* lib_whitebox *) attributes
    from
    all modules.
-specify
    parse and import specify blocks
-noopt
    don't perform basic optimizations (such as const
    folding) in the
    high-level front-end.
-icells
    interpret cell types starting with '$' as internal cell
    types
-pwires
    add a wire for each module parameter
-nooverwrite
    ignore re-definitions of modules. (the default behavior
    is to
    create an error message if the existing module is not a
    black box
    module, and overwrite the existing module otherwise.)
-overwrite
    overwrite existing modules with the same name
-defer
    only read the abstract syntax tree and defer actual
    compilation
```

```
        to a later 'hierarchy' command. Useful in cases where
        the default
        parameters of modules yield invalid or not
        synthesizable code.
    -noautowire
        make the default of `default_nettype be "none" instead
        of "wire".
    -unroll-limit < limit
        set the limit for how many loop unrolls occur by default (default= 4000 ) >
    -setattr <attribute_name>
        set the specified attribute (to the value 1) on all
        loaded modules
    -Dname [= definition
        define the preprocessor symbol 'name' and set its]
        optional value
        'definition'
    -Idir
        add 'dir' to the directories which are used when
        searching include
        files
    -relativeshare
        use paths relative to share directory for source
        locations
        where possible (experimental).
The command 'verilog_defaults' can be used to register default options for
subsequent calls to 'read_verilog'.
Note that the Verilog frontend does a pretty good job of processing valid
verilog input, but has not very good error reporting. It generally is
recommended to use a simulator (for example Icarus Verilog) for checking
the syntax of the code, rather than to rely on read_verilog for that.
Depending on if read_verilog is run in -formal mode, either the macro
SYNTHESIS or FORMAL is defined automatically, unless -nosynthesis is used.
In addition, read_verilog always defines the macro YOSYS.
See the Yosys README file for a list of non-standard Verilog features
supported by the Yosys Verilog front-end.
```

**Note:**
Help text automatically generated from `frontends/verilog/verilog_frontend.cc:73`

#### read_verilog_file_list - parse a Verilog file list (p.429)

`yosys> help read_verilog_file_list`

```
read_verilog_file_list [options]
Parse a Verilog file list, and pass the list of Verilog files to read_verilog
command
    -F file_list_path
        File list file contains list of Verilog files to be
        parsed, any path is
        treated relative to the file list file
    -f file_list_path
        File list file contains list of Verilog files to be
        parsed, any path is
        treated relative to current working directroy
```

**Note:**
Help text automatically generated from `frontends/verilog/verilog_frontend.cc:762`

#### slang_defaults - set default options for read_slang (p.429)

`yosys> help slang_defaults`

```
slang_defaults -add [options]
Add default options for subsequent calls to read_slang.
slang_defaults -clear
Clear the list of default options to read_slang.
slang_defaults -push
slang_defaults -pop
Push or pop the default option list to a stack. On -push the list isn't cleared.
```

**Note:**
Help text automatically generated from `frontends/slang/lib/src/yosys_plugin/driver.`
```
cc:704
```


#### slang_version - display revision of slang frontend (p.429)

`yosys> help slang_version`

```
slang_version
Display git revisions of the slang frontend.
```

**Note:**
Help text automatically generated from `frontends/slang/lib/src/yosys_plugin/driver.`
```
cc:245
```


#### test_slangdiag - test diagnostics emission by the slang frontend (p.430)

`yosys> help test_slangdiag`

```
Perform internal test of the slang frontend.
```

**Note:**
Help text automatically generated from `frontends/slang/lib/src/yosys_plugin/driver.`
```
cc:760
```


#### test_slangexpr - test expression evaluation within slang frontend (p.430)

`yosys> help test_slangexpr`

```
Perform internal test of the slang frontend.
```

**Note:**
Help text automatically generated from `frontends/slang/lib/src/yosys_plugin/driver.`
```
cc:810
```


#### verific - load Verilog and VHDL designs using Verific (p.430)

`yosys> help verific`

```
verific {-vlog95|-vlog2k|-sv2005|-sv2009|-sv2012|-sv2017|-sv2023|-sv} <verilog-file>.
.
Load the specified Verilog/SystemVerilog files into Verific.
Note that -sv option will use latest supported SystemVerilog standard.
All files specified in one call to this command are one compilation unit.
Files passed to different calls to this command are treated as belonging to
different compilation units.
Additional -D<macro>[=<value>] options may be added after the option indicating
the language version (and before file names) to set additional verilog defines.
The macros YOSYS, SYNTHESIS, and VERIFIC are defined implicitly.
verific -formal <verilog-file>..
Like -sv, but define FORMAL instead of SYNTHESIS.
verific {-vhdl87|-vhdl93|-vhdl2k|-vhdl2008|-vhdl2019|-vhdl} <vhdl-file>..
Load the specified VHDL files into Verific.
verific {-edif} <edif-file>..
Load the specified EDIF files into Verific.
verific {-liberty} <liberty-file>..
Load the specified Liberty files into Verific.
Default library when -work is not present is one specified in liberty file.
To use from SystemVerilog or VHDL use -L to specify liberty library.
    -lib
        only create empty blackbox modules
verific {-f|-F} [-vlog95|-vlog2k|-sv2005|-sv2009|-vhdl87|-vhdl93|-vhdl2k|-vhdl2008|-vhdl2019|-vhdl|-sv2012|-sv2017|-sv2023|-sv|-formal] <command-file>
Load and execute the specified command file.
Override verilog parsing mode can be set.
The macros YOSYS, SYNTHESIS/FORMAL, and VERIFIC are defined implicitly.
Command file parser supports following commands in file:
    +define+<MACRO>=<VALUE> - defines macro
    -u
        - upper case all identifier (makes Verilog parser
        case insensitive)
    -v <filepath>
        - register library name (file)
    -y <filepath>
        - register library name (directory)
    +incdir+<filepath> - specify include dir
    +libext+<filepath> - specify library extension
    +liborder+<id> - add library in ordered list
    +librescan - unresolved modules will be always searched
        starting with the first library specified
        by -y/-v options.
    -f/-file <filepath>
        - nested -f option
    -F <filepath>
        - nested -F option (relative path)
    parse files:
        <filepath>
        +systemverilogext+<filepath>
        +verilog1995ext+<filepath>
        +verilog2001ext+<filepath>
    analysis mode:
        -ams
        +v2k
        -sverilog
verific [-work <libname>] {-sv|-vhdl|...} <hdl-file>
Load the specified Verilog/SystemVerilog/VHDL file into the specified library.
(default library when -work is not present: "work")
verific [-L <libname>] {-sv|-vhdl|...} <hdl-file>
Look up external definitions in the specified library.
(-L may be used more than once)
verific -vlog-incdir <directory>..
Add Verilog include directories.
verific -vlog-libdir <directory>..
Add Verilog library directories. Verific will search in this directories to
find undefined modules.
verific -vlog-libext <extension>..
Add Verilog library extensions, used when searching in library directories.
verific -vlog-define <macro>[=<value>]..
Add Verilog defines.
verific -vlog-undef <macro>..
Remove Verilog defines previously set with -vlog-define.
verific -set-error <msg_id>..
verific -set-warning <msg_id>..
verific -set-info <msg_id>..
verific -set-ignore <msg_id>..
Set message severity. <msg_id> is the string in square brackets when a message
is printed, such as VERI-1209.
Also errors, warnings, infos and comments could be used to set new severity for
all messages of certain type.
verific -cleanup
Discard all files read so far without importing them and reset the internal
state of Verific.
verific -import [options] <top>..
Elaborate the design for the specified top modules or configurations, import to
Yosys and reset the internal state of Verific.
Import options:
    -all
        Elaborate all modules, not just the hierarchy below the
        given top
        modules. With this option the list of modules to import
        is optional.
    -gates
        Create a gate-level netlist.
    -flatten
        Flatten the design in Verific before importing.
    -extnets
        Resolve references to external nets by adding module
        ports as needed.
    -no-split-complex-ports
        Complex ports (structs or arrays) are not split and
        remain packed as a single port.
    -autocover
        Generate automatic cover statements for all asserts
    -fullinit
        Keep all register initializations, even those for non-
        FF registers.
    -cells
        Import all cell definitions from Verific loaded
        libraries even if they are
        unused in design. Useful with "-edif" and "-liberty"
        option.
    -chparam name value
        Elaborate the specified top modules (all modules when -
        all given) using
        this parameter value. Modules on which this parameter
        does not exist will
        cause Verific to produce a VERI-1928 or VHDL-1676
        message. This option
        can be specified multiple times to override multiple
        parameters.
        String values must be passed in double quotes (").
    -v, -vv
        Verbose log messages. (-vv is even more verbose than -v.
        )
    -pp <filename>
        Pretty print design after elaboration to specified file.
The following additional import options are useful for debugging the Verific
bindings (for Yosys and/or Verific developers):
    -k
        Keep going after an unsupported verific primitive is
        found. The
        unsupported primitive is added as blackbox module to
        the design.
        This will also add all SVA related cells to the design
```

```
        parallel to
        the checker logic inferred by it.
    -V
        Import Verific netlist as-is without translating to
        Yosys cell types.
    -nosva
        Ignore SVA properties, do not infer checker logic.
    -sva-continue-on-err
        Turns unsupported SVA from an error into a warning.
        Properties are imported
        with their trigger condition replaced with 'x and with
        an `unsupported_sva'
        attribute to produce a later error in SBY if they
        remain in the design.
    -L <int>
        Maximum number of ctrl bits for SVA checker FSMs
        (default=16).
    -n
        Keep all Verific names on instances and nets. By
        default only
        user-declared names are preserved.
    -d <dump_file>
        Dump the Verific netlist as a verilog file.
verific [-work <libname>] -pp [options] <filename> [<module>]..
Pretty print design (or just module) to the specified file from the
specified library. (default library when -work is not present: "work")
Pretty print options:
    -verilog
        Save output for Verilog/SystemVerilog design modules
        (default).
    -vhdl
        Save output for VHDL design units.
verific -cfg [<name> [<value>]]
Get/set Verific runtime flags.
verific -target <target> [-family <family>]]
Loads required cell definitions for specified <target> and <family>.
verific -assert-all-invariants
Executes code rewriter to assert all invariants.
verific -assert-used-properties-and-sequences
Executes code rewriter to assert all properties and sequences used in proofs.
verific -delete-all-invariants
Executes code rewriter to delete all invariants.
verific -delete-all-proofs
Executes code rewriter to delete all proofs.
verific [-work <libname>] -elaborate [options]..
Execute elaboration step and all registered rewriters.
    -work <libname>
        Use verilog sources from given library.
        (default library when -work is not present: "work")
        verific [-work <libname>] -ivy-json-export <filename>
        [options]..
Export IVY specific data to json file.
    -work <libname>
        Use verilog sources from given library.
        (default library when -work is not present: "work")
    -top <top>
        Specify top module.
verific [-work <libname>] -rewrite [-clear][-list] <name> [options]..
Register rewriter for execution on elaboration step.
    -help
        Displays help for specific rewriter.
    -clear
        Remove all rewriters from list, including default
        rewriters.
    -list
        Displays all rewriter in list in order of execution.
    -module <module>
        Run rewriter only on specified module.
    -work <libname>
        Use verilog sources from given library.
        (default library when -work is not present: "work")
    -blacklist < filename
        Do not run rewriter on modules from files that match [: lineno] >
        the filename
```

```
        or filename and line number if provided in such format.
        Parameter can also contain comma separated list of file
        locations.
    -blfile <file>
        Do not run rewriter on locations specified in file,
        they can
        represent filename or filename and location in file.
    -whitelist < filename
        Run rewriter on modules from files that match the [: lineno] >
        filename
        or filename and line number if provided in such format.
        Parameter can also contain comma separated list of file
        locations.
    -wlfile <file>
        Run rewriter on locations specified in file, they can
        represent filename or filename and location in file.
Available rewriters:
  bound-check - Generate array out-of-bounds checks
  clear-formal - Removes formal related AST
  gen-witness-covers - Generate witness covers
  initial-assertions - Generate initial block assertions (automatically added)
  remove-initial - Remove initial blocks
Use YosysHQ Tabby CAD Suite if you need Yosys+Verific.
https://www.yosyshq.com/
Contact office@yosyshq.com for free evaluation
binaries of YosysHQ Tabby CAD Suite.
```

**Note:**
Help text automatically generated from `frontends/verific/verific_pass.cc:52`

#### verilog_defaults - set default options for read_verilog (p.436)

`yosys> help verilog_defaults`

```
verilog_defaults -add [options]
Add the specified options to the list of default options to read_verilog.
verilog_defaults -clear
Clear the list of Verilog default options.
verilog_defaults -push
verilog_defaults -pop
Push or pop the list of default options to a stack. Note that -push does
not imply -clear.
```

**Note:**
Help text automatically generated from `frontends/verilog/verilog_frontend.cc:594`

#### verilog_defines - define and undefine verilog defines (p.437)

`yosys> help verilog_defines`

```
verilog_defines [options]
Define and undefine verilog preprocessor macros.
    -Dname [= definition
        define the preprocessor symbol 'name' and set its]
        optional value
        'definition'
    -Uname [= definition
        undefine the preprocessor symbol 'name']
    -reset
        clear list of defined preprocessor symbols
    -list
        list currently defined preprocessor symbols
```

**Note:**
Help text automatically generated from `frontends/verilog/verilog_frontend.cc:652`

### 10.1.3 Writing output files (p.437)


#### dump - print parts of the design in RTLIL format (p.437)

`yosys> help dump`

```
dump [options] [selection]
Write the selected parts of the design to the console or specified file in
RTLIL format.
    -m
        also dump the module headers, even if only parts of a
        single
        module is selected
    -n
        only dump the module headers if the entire module is
        selected
    -o <filename>
        write to the specified file.
    -a <filename>
        like -outfile but append instead of overwrite
    -readable
        print human-readable names. Loses twine id information,
        breaking perfect replayability.
    -small
        like the default replayable form but omit the `# name`
        comments, for smaller output.
Without -readable or -small the output is fully replayable (the same
form write_rtlil produces): twine handles plus a `twines` pool section
and `# name` comments.
```

**Note:**
Help text automatically generated from `backends/rtlil/rtlil_backend.cc:583`

#### jny - write design and metadata (p.438)

`yosys> help jny`

```
jny [options] [selection]
Write JSON netlist metadata for the current design
    -o <filename>
        write to the specified file.
    -no-connections
        Don't include connection information in the netlist
        output.
    -no-attributes
        Don't include attributed information in the netlist
        output.
    -no-properties
        Don't include property information in the netlist
        output.
See 'help write_jny' for a description of the JSON format used.
```

**Note:**
Help text automatically generated from `backends/jny/jny.cc:483`

#### json - write design in JSON format (p.439)

`yosys> help json`

```
json [options] [selection]
Write a JSON netlist of all selected objects.
    -o <filename>
        write to the specified file.
    -aig
        also include AIG models for the different gate types
    -compat-int
        emit 32-bit or smaller fully-defined parameter values
        directly
        as JSON numbers (for compatibility with old parsers)
    -noscopeinfo
        don't include $scopeinfo cells in the output
See 'help write_json' for a description of the JSON format used.
```

**Note:**
Help text automatically generated from `backends/json/json.cc:639`

#### write_aiger - write design to AIGER file (p.439)

`yosys> help write_aiger`

```
write_aiger [options] [filename]
Write the current design to an AIGER file. The design must be flattened and
must not contain any cell types except $_AND_, $_NOT_, simple FF types,
$assert and $assume cells, and $initstate cells.
$assert and $assume cells are converted to AIGER bad state properties and
invariant constraints.
    -ascii
        write ASCII version of AIGER format
    -zinit
        convert FFs to zero-initialized FFs, adding additional
        inputs for
        uninitialized FFs.
    -miter
        design outputs are AIGER bad state properties
    -symbols
        include a symbol table in the generated AIGER file
    -no-sort
        don't sort input/output ports
    -map <filename>
        write an extra file with port and latch symbols
    -vmap <filename>
        like -map, but more verbose
    -no-startoffset
        make indexes zero based, enable using map files with
        smt solvers.
    -ywmap <filename>
        write a map file for conversion to and from yosys
        witness traces,
        also allows for mapping AIGER bad-state properties and
        invariant
        constraints back to individual formal properties by
        name.
    -I, -O, -B, -L
        If the design contains no input/output/assert/flip-flop
        then create one
        dummy input/output/bad_state-pin or latch to make the
        tools reading the
        AIGER file happy.
```

**Note:**
Help text automatically generated from `backends/aiger/aiger.cc:901`

#### write_aiger2 - (experimental) write design to AIGER file (p.440)

`yosys> help write_aiger2`

**Warning:**
This command is experimental
```
write_aiger2 [options] [filename]
Write the selected module to an AIGER file.
    -strash
        perform structural hashing while writing
    -flatten
        allow descending into submodules and write a flattened
        view of the design
        hierarchy starting at the selected top
This command is able to ingest all combinational cells except for:
    $slice, $lut, $sop, $div, $mod, $divfloor, $modfloor, $pow, $concat,
    $macc, $bweqx, $demux, $lcu, $alu, $macc_v2,
```

```
And all combinational gates except for:
    $_MUX4_, $_MUX8_, $_MUX16_,
```

**Note:**
Help text automatically generated from `backends/aiger2/aiger.cc:1826`

#### write_blif - write design to BLIF file (p.441)

`yosys> help write_blif`

```
write_blif [options] [filename]
Write the current design to an BLIF file.
    -top top_module
        set the specified module as design top module
    -buf < cell-type > <
        use cells of type <cell-type> with the specified port in-port > < out-port >
        names for buffers
    -unbuf < cell-type
        > < replace buffer cells with the specified name and port in-port > < out-port >
        names with
        a .names statement that models a buffer
    -true < cell-type
        > < out-port >
    -false < cell-type
        > < out-port >
    -undef < cell-type
        > < use the specified cell types to drive nets that are out-port >
        constant 1, 0, or
        undefined. when '-' is used as <cell-type>, then <out-
        port> specifies
        the wire name to be used for the constant signal and no
        cell driving
        that wire is generated. when '+' is used as <cell-type>,
        then <out-port>
        specifies the wire name to be used for the constant
        signal and a .names
        statement is generated to drive the wire.
    -noalias
        if a net name is aliasing another net name, then by
        default a net
        without fanout is created that is driven by the other
        net. This option
        suppresses the generation of this nets without fanout.
The following options can be useful when the generated file is not going to be
read by a BLIF parser but a custom tool. It is recommended not to name the
output file *.blif when any of these options are used.
    -icells
        do not translate Yosys's internal gates to generic BLIF
        logic
        functions. Instead create .subckt or .gate lines for
        all cells.
    -gates
        print .gate instead of .subckt lines for all cells that
        are not
        instantiations of other modules from this design.
    -conn
        do not generate buffers for connected wires. instead
        use the
        non-standard .conn statement.
    -attr
        use the non-standard .attr statement to write cell
        attributes
    -param
        use the non-standard .param statement to write cell
        parameters
    -cname
        use the non-standard .cname statement to write cell
        names
    -iname, -iattr
        enable -cname and -attr functionality for .names
        statements
        (the .cname and .attr statements will be included in
        the BLIF
        output after the truth table for the .names statement)
    -blackbox
        write blackbox cells with .blackbox statement.
    -impltf
        do not write definitions for the $true, $false and
        $undef wires.
    -gatesi
        write initial bit(s) with .gateinit for gates that
        needs to be initialized.
```

**Note:**
Help text automatically generated from `backends/blif/blif.cc:534`

#### write_btor - write design to BTOR file (p.443)

`yosys> help write_btor`

```
write_btor [options] [filename]
Write a BTOR description of the current design.
    -v
        Add comments and indentation to BTOR output file
    -s
        Output only a single bad property for all asserts
    -c
        Output cover properties using 'bad' statements instead
        of asserts
    -i <filename>
        Create additional info file with auxiliary information
    -x
        Output symbols for internal netnames (starting with '$')
    -ywmap <filename>
        Create a map file for conversion to and from Yosys
        witness traces
```

**Note:**
Help text automatically generated from `backends/btor/btor.cc:1590`

#### write_cxxrtl - convert design to C++ RTL simulation (p.443)

`yosys> help write_cxxrtl`

```
write_cxxrtl [options] [filename]
Write C++ code that simulates the design. The generated code requires a driver
that instantiates the design, toggles its clock, and interacts with its ports.
The following driver may be used as an example for a design with a single clock
driving rising edge triggered flip-flops:
    #include "top.cc"
    int main() {
      cxxrtl_design::p_top top;
      top.step();
      while (1) {
        /* user logic */
        top.p_clk.set(false);
        top.step();
        top.p_clk.set(true);
        top.step();
      }
```

```
    }
Note that CXXRTL simulations, just like the hardware they are simulating, are
subject to race conditions. If, in the example above, the user logic would run
simultaneously with the rising edge of the clock, the design would malfunction.
This backend supports replacing parts of the design with black boxes implemented
in C++. If a module marked as a CXXRTL black box, its implementation is ignored,
and the generated code consists only of an interface and a factory function.
The driver must implement the factory function that creates an implementation of
the black box, taking into account the parameters it is instantiated with.
For example, the following Verilog code defines a CXXRTL black box interface for
a synchronous debug sink:
    (* cxxrtl_blackbox *)
    module debug(...);
      (* cxxrtl_edge = "p" *) input clk;
      input en;
      input [7:0] i_data;
      (* cxxrtl_sync *) output [7:0] o_data;
    endmodule
For this HDL interface, this backend will generate the following C++ interface:
    struct bb_p_debug : public module {
      value<1> p_clk;
      bool posedge_p_clk() const { /* ... */ }
      value<1> p_en;
      value<8> p_i_data;
      wire<8> p_o_data;
      bool eval(performer *performer) override;
      virtual bool commit(observer &observer);
      bool commit() override;
      static std::unique_ptr<bb_p_debug>
      create(std::string name, metadata_map parameters, metadata_map attributes);
    };
The `create' function must be implemented by the driver. For example, it could
always provide an implementation logging the values to standard error stream:
    namespace cxxrtl_design {
    struct stderr_debug : public bb_p_debug {
      bool eval(performer *performer) override {
        if (posedge_p_clk() && p_en)
          fprintf(stderr, "debug: %02x\n", p_i_data.data[0]);
        p_o_data.next = p_i_data;
        return bb_p_debug::eval(performer);
      }
```

```
    };
    std::unique_ptr<bb_p_debug>
    bb_p_debug::create(std::string name, cxxrtl::metadata_map parameters,
        cxxrtl::metadata_map attributes) {
      return std::make_unique<stderr_debug>();
    }
    }
For complex applications of black boxes, it is possible to parameterize their
port widths. For example, the following Verilog code defines a CXXRTL black box
interface for a configurable width debug sink:
    (* cxxrtl_blackbox, cxxrtl_template = "WIDTH" *)
    module debug(...);
      parameter WIDTH = 8;
      (* cxxrtl_edge = "p" *) input clk;
      input en;
      (* cxxrtl_width = "WIDTH" *) input [WIDTH - 1:0] i_data;
      (* cxxrtl_width = "WIDTH" *) output [WIDTH - 1:0] o_data;
    endmodule
For this parametric HDL interface, this backend will generate the following C++
interface (only the differences are shown):
    template<size_t WIDTH>
    struct bb_p_debug : public module {
      // ...
      value<WIDTH> p_i_data;
      wire<WIDTH> p_o_data;
      // ...
      static std::unique_ptr<bb_p_debug<WIDTH>>
      create(std::string name, metadata_map parameters, metadata_map attributes);
    };
The `create' function must be implemented by the driver, specialized for every
possible combination of template parameters. (Specialization is necessary to
enable separate compilation of generated code and black box implementations.)
    template<size_t SIZE>
    struct stderr_debug : public bb_p_debug<SIZE> {
      // ...
    };
    template<>
    std::unique_ptr<bb_p_debug<8>>
    bb_p_debug<8>::create(std::string name, cxxrtl::metadata_map parameters,
        cxxrtl::metadata_map attributes) {
      return std::make_unique<stderr_debug<8>>();
    }
```

```
The following attributes are recognized by this backend:
    cxxrtl_blackbox
        only valid on modules. if specified, the module contents are ignored,
        and the generated code includes only the module interface and a factory
        function, which will be called to instantiate the module.
    cxxrtl_edge
        only valid on inputs of black boxes. must be one of "p", "n", "a".
        if specified on signal `clk`, the generated code includes edge detectors
        `posedge_p_clk()` (if "p"), `negedge_p_clk()` (if "n"), or both (if
        "a"), simplifying implementation of clocked black boxes.
    cxxrtl_template
        only valid on black boxes. must contain a space separated sequence of
        identifiers that have a corresponding black box parameters. for each
        of them, the generated code includes a `size_t` template parameter.
    cxxrtl_width
        only valid on ports of black boxes. must be a constant expression, which
        is directly inserted into generated code.
    cxxrtl_comb, cxxrtl_sync
        only valid on outputs of black boxes. if specified, indicates that every
        bit of the output port is driven, correspondingly, by combinatorial or
        synchronous logic. this knowledge is used for scheduling optimizations.
        if neither is specified, the output will be pessimistically treated as
        driven by both combinatorial and synchronous logic.
The following options are supported by this backend:
    -print-wire-types
        , enable additional debug logging, for pass developers.-print-debug-wire-types
    -header
        generate separate interface (.h) and implementation (.
        cc) files.
        if specified, the backend must be called with a
        filename, and filename
        of the interface is derived from filename of the
        implementation.
        otherwise, interface and implementation are generated
        together.
    -namespace < ns-name
        place the generated code into namespace <ns-name>. if >
        not specified,
        "cxxrtl_design" is used.
    -print-output <stream>
        $print cells in the generated code direct their output
        to <stream>.
        must be one of "std::cout", "std::cerr". if not
        specified,
```

```
    "std::cout" is used. explicitly provided performer
    overrides this.
-nohierarchy
    use design hierarchy as-is. in most designs, a top
    module should be
    present as it is exposed through the C API and has
    unbuffered outputs
    for improved performance; it will be determined
    automatically if absent.
-noflatten
    don't flatten the design. fully flattened designs can
    evaluate within
    one delta cycle if they have no combinatorial feedback.
    note that the debug interface and waveform dumps use
    full hierarchical
    names for all wires even in flattened designs.
-noproc
    don't convert processes to netlists. in most designs,
    converting
    processes significantly improves evaluation performance
    at the cost of
    slight increase in compilation time.
-O <level>
    set the optimization level. the default is -O6. higher
    optimization
    levels dramatically decrease compile and run time, and
    highest level
    possible for a design should be used.
-O0
    no optimization.
-O1
    unbuffer internal wires if possible.
-O2
    like -O1, and localize internal wires if possible.
-O3
    like -O2, and inline internal wires if possible.
-O4
    like -O3, and unbuffer public wires not marked (*keep*)
    if possible.
-O5
    like -O4, and localize public wires not marked (*keep*)
    if possible.
-O6
    like -O5, and inline public wires not marked (*keep*)
    if possible.
-g <level>
    set the debug level. the default is -g4. higher debug
    levels provide
```

```
    more visibility and generate more code, but do not
    pessimize evaluation.
-g0
    no debug information. the C API is disabled.
-g1
    include bare minimum of debug information necessary to
    access all design
    state. the C API is enabled.
-g2
    like -g1, but include debug information for all public
    wires that are
    directly accessible through the C++ interface.
-g3
    like -g2, and include debug information for public
    wires that are tied
    to a constant or another public wire.
-g4
    like -g3, and compute debug information on demand for
    all public wires
    that were optimized out.
```

**Note:**
Help text automatically generated from `backends/cxxrtl/cxxrtl_backend.cc:3481`

#### write_edif - write design to EDIF netlist file (p.448)

`yosys> help write_edif`

```
write_edif [options] [filename]
Write the current design to an EDIF netlist file.
    -top top_module
        set the specified module as design top module
    -nogndvcc
        do not create "GND" and "VCC" cells. (this will produce
        an error
        if the design contains constant nets. use "hilomap" to
        map to custom
        constant drivers first)
    -gndvccy
        create "GND" and "VCC" cells with "Y" outputs. (the
        default is
        "G" for "GND" and "P" for "VCC".)
    -attrprop
        create EDIF properties for cell attributes
    -keep
        create extra KEEP nets by allowing a cell to drive
        multiple nets.
    -pvector { par | bra
        | sets the delimiting character for module port rename ang }
        clauses to
        parentheses, square brackets, or angle brackets.
    -lsbidx
        use index 0 for the LSB bit of a net or port instead of
        MSB.
Unfortunately there are different "flavors" of the EDIF file format. This
command generates EDIF files for the Xilinx place&route tools. It might be
necessary to make small modifications to this command when a different tool
is targeted.
```

**Note:**
Help text automatically generated from `backends/edif/edif.cc:94`

#### write_firrtl - write design to a FIRRTL file (p.449)

`yosys> help write_firrtl`

```
write_firrtl [options] [filename]
Write a FIRRTL netlist of the current design.
The following commands are executed by this command:
        pmuxtree
        bmuxmap
        demuxmap
        bwmuxmap
```

**Note:**
Help text automatically generated from `backends/firrtl/firrtl.cc:1207`

#### write_functional_cxx - convert design to C++ using the functional backend (p.449)

`yosys> help write_functional_cxx`

```
TODO: add help message
```

**Note:**
Help text automatically generated from `backends/functional/cxx.cc:243`

#### write_functional_rosette - Generate Rosette compatible Racket from Functional IR (p.450)

`yosys> help write_functional_rosette`

```
write_functional_rosette [options] [filename]
Functional Rosette Backend.
    -provides
        include 'provide' statement(s) for loading output as a
        module
    -assoc-list-helpers
        provide helper functions which convert inputs/outputs
        from/to association lists
```

**Note:**
Help text automatically generated from `backends/functional/smtlib_rosette.cc:324`

#### write_functional_smt2 - Generate SMT-LIB from Functional IR (p.450)

`yosys> help write_functional_smt2`

```
Functional SMT Backend.
```

**Note:**
Help text automatically generated from `backends/functional/smtlib.cc:276`

#### write_intersynth - write design to InterSynth netlist file (p.450)

`yosys> help write_intersynth`

```
write_intersynth [options] [filename]
Write the current design to an 'intersynth' netlist file. InterSynth is
a tool for Coarse-Grain Example-Driven Interconnect Synthesis.
    -notypes
        do not generate celltypes and conntypes commands. i.e.
        just output
        the netlists. this is used for postsilicon synthesis.
    -lib <verilog_or_rtlil_file>
        Use the specified library file for determining whether
        cell ports are
        inputs or outputs. This option can be used multiple
        times to specify
        more than one library.
    -selected
        only write selected modules. modules must be selected
        entirely or
        not at all.
http://bygone.clairexen.net/intersynth/
```

**Note:**
Help text automatically generated from `backends/intersynth/intersynth.cc:48`

#### write_jny - generate design metadata (p.451)

`yosys> help write_jny`

```
jny [options] [selection]
Write JSON netlist metadata for the current design
    -no-connections
        Don't include connection information in the netlist
        output.
    -no-attributes
        Don't include attributed information in the netlist
        output.
    -no-properties
        Don't include property information in the netlist
        output.
The JSON schema for JNY output files is located in the "jny.schema.json" file
which is located at "https://raw.githubusercontent.com/YosysHQ/yosys/main/misc/jny.
  schema.json"
```

**Note:**
Help text automatically generated from `backends/jny/jny.cc:414`

#### write_json - write design to a JSON file (p.451)

`yosys> help write_json`

```
write_json [options] [filename]
Write a JSON netlist of the current design.
    -aig
        include AIG models for the different gate types
    -compat-int
        emit 32-bit or smaller fully-defined parameter values
        directly
        as JSON numbers (for compatibility with old parsers)
    -selected
        output only select module
    -noscopeinfo
        don't include $scopeinfo cells in the output
The general syntax of the JSON output created by this command is as follows:
    {
      "creator": "Yosys <version info>",
      "modules": {
        <module_name>: {
          "attributes": {
            <attribute_name>: <attribute_value>,
            ...
          },
          "parameter_default_values": {
            <parameter_name>: <parameter_value>,
            ...
          },
          "ports": {
            <port_name>: <port_details>,
            ...
          },
          "cells": {
            <cell_name>: <cell_details>,
            ...
          },
          "memories": {
            <memory_name>: <memory_details>,
            ...
          },
          "netnames": {
            <net_name>: <net_details>,
            ...
          }
        }
      },
      "models": {
        ...
      },
    }
Where <port_details> is:
    {
      "direction": <"input" | "output" | "inout">,
      "bits": <bit_vector>
      "offset": <the lowest bit index in use, if non-0>
```

```
      "upto": <1 if the port bit indexing is MSB-first>
      "signed": <1 if the port is signed>
    }
The "offset" and "upto" fields are skipped if their value would be 0.
They don't affect connection semantics, and are only used to preserve original
HDL bit indexing.
And <cell_details> is:
    {
      "hide_name": <1 | 0>,
      "type": <cell_type>,
      "model": <AIG model name, if -aig option used>,
      "parameters": {
        <parameter_name>: <parameter_value>,
        ...
      },
      "attributes": {
        <attribute_name>: <attribute_value>,
        ...
      },
      "port_directions": {
        <port_name>: <"input" | "output" | "inout">,
        ...
      },
      "connections": {
        <port_name>: <bit_vector>,
        ...
      },
    }
And <memory_details> is:
    {
      "hide_name": <1 | 0>,
      "attributes": {
        <attribute_name>: <attribute_value>,
        ...
      },
      "width": <memory width>
      "start_offset": <the lowest valid memory address>
      "size": <memory size>
    }
And <net_details> is:
    {
      "hide_name": <1 | 0>,
      "bits": <bit_vector>
      "offset": <the lowest bit index in use, if non-0>
      "upto": <1 if the port bit indexing is MSB-first>
      "signed": <1 if the port is signed>
```

```
    }
The "hide_name" fields are set to 1 when the name of this cell or net is
automatically created and is likely not of interest for a regular user.
The "port_directions" section is only included for cells for which the
interface is known.
Module and cell ports and nets can be single bit wide or vectors of multiple
bits. Each individual signal bit is assigned a unique integer. The <bit_vector>
values referenced above are vectors of this integers. Signal bits that are
connected to a constant driver are denoted as string "0", "1", "x", or
"z" instead of a number.
Bit vectors (including integers) are written as string holding the binary
representation of the value. Strings are written as strings, with an appended
blank in cases of strings of the form /[01xz]* */.
For example the following Verilog code:
    module test(input x, y);
      (* keep *) foo #(.P(42), .Q(1337))
          foo_inst (.A({x, y}), .B({y, x}), .C({4'd10, {4{x}}}));
    endmodule
Translates to the following JSON output:
    {
      "creator": "Yosys 0.9+2406 (git sha1 fb1168d8, clang 9.0.1 -fPIC -Os)",
      "modules": {
        "test": {
          "attributes": {
            "cells_not_processed": "00000000000000000000000000000001",
            "src": "test.v:1.1-4.10"
          },
          "ports": {
            "x": {
              "direction": "input",
              "bits": [ 2 ]
            },
            "y": {
              "direction": "input",
              "bits": [ 3 ]
            }
          },
          "cells": {
            "foo_inst": {
              "hide_name": 0,
              "type": "foo",
              "parameters": {
                "P": "00000000000000000000000000101010",
                "Q": "00000000000000000000010100111001"
```

```
              },
              "attributes": {
                "keep": "00000000000000000000000000000001",
                "module_not_derived": "00000000000000000000000000000001",
                "src": "test.v:3.1-3.55"
              },
              "connections": {
                "A": [ 3, 2 ],
                "B": [ 2, 3 ],
                "C": [ 2, 2, 2, 2, "0", "1", "0", "1" ]
              }
            }
          },
          "netnames": {
            "x": {
              "hide_name": 0,
              "bits": [ 2 ],
              "attributes": {
                "src": "test.v:1.19-1.20"
              }
            },
            "y": {
              "hide_name": 0,
              "bits": [ 3 ],
              "attributes": {
                "src": "test.v:1.22-1.23"
              }
            }
          }
        }
      }
    }
The models are given as And-Inverter-Graphs (AIGs) in the following form:
    "models": {
      <model_name>: [
        /* 0 */ [ <node-spec> ],
        /* 1 */ [ <node-spec> ],
        /* 2 */ [ <node-spec> ],
        ...
      ],
      ...
    },
The following node-types may be used:
    [ "port", <portname>, <bitindex>, <out-list> ]
      - the value of the specified input port bit
    [ "nport", <portname>, <bitindex>, <out-list> ]
      - the inverted value of the specified input port bit
```

```
    [ "and", <node-index>, <node-index>, <out-list> ]
      - the ANDed value of the specified nodes
    [ "nand", <node-index>, <node-index>, <out-list> ]
      - the inverted ANDed value of the specified nodes
    [ "true", <out-list> ]
      - the constant value 1
    [ "false", <out-list> ]
      - the constant value 0
All nodes appear in topological order. I.e. only nodes with smaller indices
are referenced by "and" and "nand" nodes.
The optional <out-list> at the end of a node specification is a list of
output portname and bitindex pairs, specifying the outputs driven by this node.
For example, the following is the model for a 3-input 3-output $reduce_and cell
inferred by the following code:
    module test(input [2:0] in, output [2:0] out);
      assign in = &out;
    endmodule
    "$reduce_and:3U:3": [
      /* 0 */ [ "port", "A", 0 ],
      /* 1 */ [ "port", "A", 1 ],
      /* 2 */ [ "and", 0, 1 ],
      /* 3 */ [ "port", "A", 2 ],
      /* 4 */ [ "and", 2, 3, "Y", 0 ],
      /* 5 */ [ "false", "Y", 1, "Y", 2 ]
    ]
Future version of Yosys might add support for additional fields in the JSON
format. A program processing this format must ignore all unknown fields.
```

**Note:**
Help text automatically generated from `backends/json/json.cc:339`

#### write_rtlil - write design to RTLIL file (p.456)

`yosys> help write_rtlil`

```
write_rtlil [filename]
Write the current design to an RTLIL file. (RTLIL is a text representation
of a design in yosys's internal format.)
    -selected
        only write selected parts of the design.
    -sort
        sort design in-place (used to be default).
    -readable
        print human-readable names. Loses twine id information,
        breaking perfect replayability.
    -small
        like the default replayable form but omit the `# name`
        comments, for smaller files.
```

**Note:**
Help text automatically generated from `backends/rtlil/rtlil_backend.cc:516`

#### write_simplec - convert design to simple C code (p.457)

`yosys> help write_simplec`

```
write_simplec [options] [filename]
Write simple C code for simulating the design. The C code written can be used to
simulate the design in a C environment, but the purpose of this command is to
generate code that works well with C-based formal verification.
    -verbose
        this will print the recursive walk used to export the
        modules.
    -i8, -i16, -i32,
        -i64 set the maximum integer bit width to use in the
        generated code.
THIS COMMAND IS UNDER CONSTRUCTION
```

**Note:**
Help text automatically generated from `backends/simplec/simplec.cc:760`

#### write_smt2 - write design to SMT-LIBv2 file (p.457)

`yosys> help write_smt2`

```
write_smt2 [options] [filename]
Write a SMT-LIBv2 [1] description of the current design. For a module with name
'<mod>' this will declare the sort '<mod>_s' (state of the module) and will
define and declare functions operating on that state.
The following SMT2 functions are generated for a module with name '<mod>'.
```

```
Some declarations/definitions are printed with a special comment. A prover
using the SMT2 files can use those comments to collect all relevant metadata
about the design.
    ; yosys-smt2-module <mod>
    (declare-sort |<mod>_s| 0)
        The sort representing a state of module <mod>.
    (define-fun |<mod>_h| ((state |<mod>_s|)) Bool (...))
        This function must be asserted for each state to establish the
        design hierarchy.
    ; yosys-smt2-input <wirename> <width>
    ; yosys-smt2-output <wirename> <width>
    ; yosys-smt2-register <wirename> <width>
    ; yosys-smt2-wire <wirename> <width>
    (define-fun |<mod>_n <wirename>| (|<mod>_s|) (_ BitVec <width>))
    (define-fun |<mod>_n <wirename>| (|<mod>_s|) Bool)
        For each port, register, and wire with the 'keep' attribute set an
        accessor function is generated. Single-bit wires are returned as Bool,
        multi-bit wires as BitVec.
    ; yosys-smt2-cell <submod> <instancename>
    (declare-fun |<mod>_h <instancename>| (|<mod>_s|) |<submod>_s|)
        There is a function like that for each hierarchical instance. It
        returns the sort that represents the state of the sub-module that
        implements the instance.
    (declare-fun |<mod>_is| (|<mod>_s|) Bool)
        This function must be asserted 'true' for initial states, and 'false'
        otherwise.
    (define-fun |<mod>_i| ((state |<mod>_s|)) Bool (...))
        This function must be asserted 'true' for initial states. For
        non-initial states it must be left unconstrained.
    (define-fun |<mod>_t| ((state |<mod>_s|) (next_state |<mod>_s|)) Bool (...))
        This function evaluates to 'true' if the states 'state' and
        'next_state' form a valid state transition.
    (define-fun |<mod>_a| ((state |<mod>_s|)) Bool (...))
        This function evaluates to 'true' if all assertions hold in the state.
    (define-fun |<mod>_u| ((state |<mod>_s|)) Bool (...))
        This function evaluates to 'true' if all assumptions hold in the state.
    ; yosys-smt2-assert <id> <filename:linenum>
    (define-fun |<mod>_a <id>| ((state |<mod>_s|)) Bool (...))
        Each $assert cell is converted into one of this functions. The function
        evaluates to 'true' if the assert statement holds in the state.
    ; yosys-smt2-assume <id> <filename:linenum>
```

```
    (define-fun |<mod>_u <id>| ((state |<mod>_s|)) Bool (...))
        Each $assume cell is converted into one of this functions. The function
        evaluates to 'true' if the assume statement holds in the state.
    ; yosys-smt2-cover <id> <filename:linenum>
    (define-fun |<mod>_c <id>| ((state |<mod>_s|)) Bool (...))
        Each $cover cell is converted into one of this functions. The function
        evaluates to 'true' if the cover statement is activated in the state.
Options:
    -verbose
        this will print the recursive walk used to export the
        modules.
    -stbv
        Use a BitVec sort to represent a state instead of an
        uninterpreted
        sort. As a side-effect this will prevent use of arrays
        to model
        memories.
    -stdt
        Use SMT-LIB 2.6 style datatypes to represent a state
        instead of an
        uninterpreted sort.
    -nobv
        disable support for BitVec (FixedSizeBitVectors theory).
        without this
        option multi-bit wires are represented using the BitVec
        sort and
        support for coarse grain cells (incl. arithmetic) is
        enabled.
    -nomem
        disable support for memories (via ArraysEx theory).
        this option is
        implied by -nobv. only $mem cells without merged
        registers in
        read ports are supported. call "memory" with -nordff to
        make sure
        that no registers are merged into $mem read ports. '
        <mod>_m' functions
        will be generated for accessing the arrays that are
        used to represent
        memories.
    -wires
        create '<mod>_n' functions for all public wires. by
        default only ports,
        registers, and wires with the 'keep' attribute are
        exported.
    -tpl <template_file>
        use the given template file. the line containing only
```

```
        the token '%%'
        is replaced with the regular output of this command.
    -solver-option <option> <value>
        emit a `; yosys-smt2-solver-option` directive for yosys-
        smtbmc to write
        the given option as a `(set-option ...)` command in the
        SMT-LIBv2.
[1] For more information on SMT-LIBv2 visit http://smt-lib.org/ or read David
R. Cok's tutorial: https://smtlib.github.io/jSMTLIB/SMTLIBTutorial.pdf
    ---------------------------------------------------------------------------
        Example:
        Consider the following module (test.v). We want to
        prove that the output can
        never transition from a non-zero value to a zero value.
        module test(input clk, output reg [3:0] y);
        always @(posedge clk)
        y <= (y << 1) | ^y;
        endmodule
        For this proof we create the following template (test.
        tpl).
        ; we need QF_UFBV for this proof
        (set-logic QF_UFBV)
        ; insert the auto-generated code here
        %%
        ; declare two state variables s1 and s2
        (declare-fun s1 () test_s)
        (declare-fun s2 () test_s)
        ; state s2 is the successor of state s1
        (assert (test_t s1 s2))
        ; we are looking for a model with y non-zero in s1
        (assert (distinct (|test_n y| s1) #b0000))
        ; we are looking for a model with y zero in s2
        (assert (= (|test_n y| s2) #b0000))
        ; is there such a model?
        (check-sat)
        The following yosys script will create a 'test.smt2'
        file for our proof:
```

```
read_verilog test.v
hierarchy -check; proc; opt; check -assert
write_smt2 -bv -tpl test.tpl test.smt2
Running 'cvc4 test.smt2' will print 'unsat' because y
can never transition
from non-zero to zero in the test design.
```

**Note:**
Help text automatically generated from `backends/smt2/smt2.cc:1606`

#### write_smv - write design to SMV file (p.461)

`yosys> help write_smv`

```
write_smv [options] [filename]
Write an SMV description of the current design.
    -verbose
        this will print the recursive walk used to export the
        modules.
    -tpl <template_file>
        use the given template file. the line containing only
        the token '%%'
        is replaced with the regular output of this command.
THIS COMMAND IS UNDER CONSTRUCTION
```

**Note:**
Help text automatically generated from `backends/smv/smv.cc:721`

#### write_spice - write design to SPICE netlist file (p.461)

`yosys> help write_spice`

```
write_spice [options] [filename]
Write the current design to an SPICE netlist file.
    -big_endian
        generate multi-bit ports in MSB first order
        (default is LSB first)
    -neg net_name
        set the net name for constant 0 (default: Vss)
    -pos net_name
        set the net name for constant 1 (default: Vdd)
    -buf DC | subckt_name
        set the name for jumper element (default: DC)
        (used to connect different nets)
    -nc_prefix
        prefix for not-connected nets (default: _NC)
    -inames
        include names of internal ($-prefixed) nets in outputs
        (default is to use net numbers instead)
    -top top_module
        set the specified module as design top module
```

**Note:**
Help text automatically generated from `backends/spice/spice.cc:135`

#### write_table - write design as connectivity table (p.462)

`yosys> help write_table`

```
write_table [options] [filename]
Write the current design as connectivity table. The output is a tab-separated
ASCII table with the following columns:
  module name
  cell name
  cell type
  cell port
  direction
  signal
module inputs and outputs are output using cell type and port '-' and with
'pi' (primary input) or 'po' (primary output) or 'pio' as direction.
```

**Note:**
Help text automatically generated from `backends/table/table.cc:31`

#### write_verilog - write design to Verilog file (p.462)

`yosys> help write_verilog`

```
write_verilog [options] [filename]
Write the current design to a Verilog file.
    -sv
        with this option, SystemVerilog constructs like always_
        comb are used
    -norename
        without this option all internal object names (the ones
        with a dollar
        instead of a backslash prefix) are changed to short
        names in the
        format '_<number>_'.
    -renameprefix <prefix>
        insert this prefix in front of auto-generated instance
        names
    -noattr
        with this option no attributes are included in the
        output
    -attr2comment
        with this option attributes are included as comments in
        the output
    -noexpr
        without this option all internal cells are converted to
        Verilog
        expressions.
    -noparallelcase
        With this option no parallel_case attributes are used.
        Instead, a case
        statement that assigns don't-care values for priority
        dependent inputs
        is generated.
    -siminit
        add initial statements with hierarchical refs to
        initialize FFs when
        in -noexpr mode.
    -nodec
        32-bit constant values are by default dumped as decimal
        numbers,
        not bit pattern. This option deactivates this feature
        and instead
        will write out all constants in binary.
    -nodec_attr
        attribute values of up to 32 bits are by default dumped
        in decimal and
        without size and radix, except for 32-bit values
        outside of
        range -(2**31-1)..2**31-1 and the values of the init
        and defaultvalue
        attributes. This option dumps them with size and radix
        instead.
    -dec_param
        signed 32-bit parameter values between -(2**31-1) and
        2**31-1 are by
        default dumped in decimal and without size and radix.
        This option
        also dumps unsigned values between 0 and 2**31-1 this
        way. This is
```

```
        unsafe: a decimal number without size and radix is
        signed, so an
        untyped parameter that receives it becomes signed.
    -decimal
        alias for -dec_param.
    -nohex
        constant values that are compatible with hex output are
        usually
        dumped as hex values. This option deactivates this
        feature and
        instead will write out all constants in binary.
    -nostr
        Parameters and attributes that are specified as strings
        in the
        original input will be output as strings by this back-
        end. This
        deactivates this feature and instead will write string
        constants
        as binary numbers.
    -simple-lhs
        Connection assignments with simple left hand side
        without
        concatenations.
    -extmem
        instead of initializing memories using assignments to
        individual
        elements, use the '$readmemh' function to read
        initialization data
        from a file. This data is written to a file named by
        appending
        a sequential index to the Verilog filename and
        replacing the extension
        with '.mem', e.g. 'write_verilog -extmem foo.v' writes
        'foo-1.mem',
        'foo-2.mem' and so on.
    -defparam
        use 'defparam' statements instead of the Verilog-2001
        syntax for
        cell parameters.
    -default_params
        emit module parameter declarations from
        parameter_default_values.
    -blackboxes
        usually modules with the 'blackbox' attribute are
        ignored. with
        this option set only the modules with the 'blackbox'
        attribute
        are written to the output file.
    -selected
        only write selected modules. modules must be selected
        entirely or
        not at all.
    -v
        verbose output (print new names of all renamed wires
        and cells)
Note that RTLIL processes can't always be mapped directly to Verilog
always blocks. This frontend should only be used to export an RTLIL
netlist, i.e. after the "proc" pass has been used to convert all
processes to logic networks and registers. A warning is generated when
this command is called on a design with RTLIL processes.
```

**Note:**
Help text automatically generated from `backends/verilog/verilog_backend.cc:2604`

#### write_xaiger - write design to XAIGER file (p.465)

`yosys> help write_xaiger`

```
write_xaiger [options] [filename]
Write the top module (according to the (* top *) attribute or if only one module
is currently selected) to an XAIGER file. Any non $_NOT_, $_AND_, (optionally
$_DFF_N_, $_DFF_P_), or non (* abc9_box *) cells will be converted into psuedo-
inputs and pseudo-outputs. Whitebox contents will be taken from the equivalent
module in the '$abc9_holes' design, if it exists.
    -ascii
        write ASCII version of AIGER format
    -map <filename>
        write an extra file with port and box symbols, as
        opaque name
        references that 'abc_ops_reintegrate' resolves. They
        are only
        valid within the run of yosys that wrote them.
    -map-strings
        write strings into the -map file instead of internal ID
        integers.
        Not readable with read_xaiger, for debugging only.
    -dff
        write $_DFF_[NP]_ cells
```

**Note:**
Help text automatically generated from `backends/aiger/xaiger.cc:727`

#### write_xaiger2 - write module to XAIGER file (p.466)

`yosys> help write_xaiger2`

```
write_xaiger2 [options] [filename]
Write the selected module to a XAIGER file including the 'h' and 'a' extensions
with box information for ABC.
    -strash
        perform structural hashing while writing
    -flatten
        allow descending into submodules and write a flattened
        view of the design
        hierarchy starting at the selected top
    -mapping_prep
        after the file is written, prepare the module for
        reintegration of
        a mapping in a subsequent command. all cells which are
        not blackboxed nor
        whiteboxed are removed from the design as well as all
        wires which only
        connect to removed cells
        (conflicts with -flatten)
    -map2 <file>
        write a map2 file which 'abc_ops_reintegrate' can read
        to
        reintegrate a mapping
        (conflicts with -flatten)
```

**Note:**
Help text automatically generated from `backends/aiger2/aiger.cc:1932`

### 10.1.4 Yosys kernel commands (p.466)


#### echo - turning echoing back of commands on and off (p.466)

`yosys> help echo`

```
echo on
Print all commands to log before executing them.
echo off
Do not print all commands to log before executing them. (default)
```

**Note:**
Help text automatically generated from `kernel/register.cc:1183`

#### help - display help messages (p.467)

`yosys> help help`

```
help ................list all commands
help <command> ......print help message for given command
help -all ...........print complete command reference
help -cells .......... list all cell types
    help <celltype> ..... print help message for given cell type
    help <celltype>+ .... print verilog code for given cell type
```

**Note:**
Help text automatically generated from `kernel/register.cc:762`

#### history - show last interactive commands (p.467)

`yosys> help history`

```
history
This command prints all commands in the shell history buffer. This are
all commands executed in an interactive session, but not the commands
from executed scripts.
```

**Note:**
Help text automatically generated from `kernel/yosys.cc:1110`

#### license - print license terms (p.467)

`yosys> help license`

```
license
This command produces the following notice.
 /----------------------------------------------------------------------------\
 | |
 | yosys -- Yosys Open SYnthesis Suite |
 | |
 | Copyright (C) 2012 - 2026 Claire Xenia Wolf <claire@yosyshq.com> |
 | |
 | Permission to use, copy, modify, and/or distribute this software for any |
 | purpose with or without fee is hereby granted, provided that the above |
 | copyright notice and this permission notice appear in all copies.|
 | |
 | THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES |
 | WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF |
```

```
| MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR |
| ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES |
| WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN |
| ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF |
| OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.|
| |
\----------------------------------------------------------------------------/
```

**Note:**
Help text automatically generated from `kernel/register.cc:1228`

#### script - execute commands from file or wire (p.468)

`yosys> help script`

```
script <filename> [<from_label>:<to_label>]
script -scriptwire [selection]
This command executes the yosys commands in the specified file (default
behaviour), or commands embedded in the constant text value connected to the
selected wires.
In the default (file) case, the 2nd argument can be used to only execute the
section of the file between the specified labels. An empty from label is
synonymous with the beginning of the file and an empty to label is synonymous
with the end of the file.
If only one label is specified (without ':') then only the block
marked with that label (until the next label) is executed.
In "-scriptwire" mode, the commands on the selected wire(s) will be executed
in the scope of (and thus, relative to) the wires' owning module(s). This
'-module' mode can be exited by using the 'cd' command.
```

**Note:**
Help text automatically generated from `kernel/yosys.cc:1134`

#### shell - enter interactive command mode (p.468)

`yosys> help shell`

```
shell
This command enters the interactive command mode. This can be useful
in a script to interrupt the script at a certain point and allow for
interactive inspection or manual synthesis of the design at this point.
```

```
The command prompt of the interactive shell indicates the current
selection (see 'help select'):
    yosys>
        the entire design is selected
    yosys*>
        only part of the design is selected
    yosys [modname]>
        the entire module 'modname' is selected using 'select -module modname'
    yosys [modname]*>
        only part of current module 'modname' is selected
When in interactive shell, some errors (e.g. invalid command arguments)
do not terminate yosys but return to the command prompt.
This command is the default action if nothing else has been specified
on the command line.
Press Ctrl-D or type 'exit' to leave the interactive shell.
```

**Note:**
Help text automatically generated from `kernel/yosys.cc:1069`

#### tcl - execute a TCL script file (p.469)

`yosys> help tcl`

```
tcl <filename> [args]
This command executes the tcl commands in the specified file.
Use 'yosys cmd' to run the yosys command 'cmd' from tcl.
The tcl command 'yosys -import' can be used to import all yosys
commands directly as tcl commands to the tcl shell. Yosys commands
'proc' and 'rename' are wrapped to tcl commands 'procs' and 'renames'
in order to avoid a name collision with the built in commands.
If any arguments are specified, these arguments are provided to the script via
the standard $argc and $argv variables.
Note, tcl will not receive the output of any yosys command. If the output
of the tcl commands are needed, use the yosys command 'tee -s result.string'
to redirect yosys's output to the 'result.string' scratchpad value.
The 'result.string' value is then used as the tcl output value of the command.
```

