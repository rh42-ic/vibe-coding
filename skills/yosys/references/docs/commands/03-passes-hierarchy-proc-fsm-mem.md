# Chapter 10.1.6 (Part 1): Hierarchy, Processes, FSM & Memory Passes

## Section Contents

  - [10.1.6 Passes (p.491)](#1016-passes-p491)
    - [Working with hierarchy (p.491)](#working-with-hierarchy-p491)
    - [Converting process blocks (p.496)](#converting-process-blocks-p496)
    - [FSM handling (p.500)](#fsm-handling-p500)
    - [Memory handling (p.504)](#memory-handling-p504)

---

```
    -formal
        Produce a runtime error if any encoded cell uses a
        signal that is
neither known to be non-x nor driven by another encoded cell.
    -debug-asserts
        Add assertions checking that the encoding used by this
        pass never
        produces x values within the encoded signals.
```

**Note:**
Help text automatically generated from `passes/cmds/xprop.cc:1108`

### 10.1.6 Passes (p.491)


#### Working with hierarchy (p.491)


#### flatten - flatten design (p.491)

`yosys> help flatten`

```
flatten [options] [selection]
This pass flattens the design by replacing cells by their implementation. This
pass is very similar to the 'techmap' pass. The only difference is that this
pass is using the current design as mapping library.
Cells and/or modules with the 'keep_hierarchy' attribute set will not be
flattened by this command.
    -wb
        Ignore the 'whitebox' attribute on cell implementations.
    -noscopeinfo
        Do not create '$scopeinfo' cells that preserve
        attributes of cells and
        modules that were removed during flattening. With this
        option, the
        'src' attribute of a given cell is merged into all
        objects replacing
        that cell, with multiple distinct 'src' locations
        separated by '|'.
        Without this option these 'src' locations can be found
        via the
        cell_src' and 'module_src' attribute of '$scopeinfo'
        cells.
    -scopename
        Create 'scopename' attributes for objects with a
        private name. This
        attribute records the 'hdlname' of the enclosing scope.
```

```
    For objects
    with a public name the enclosing scope can be found via
    their
    'hdlname' attribute.
-separator <char>
    Use this separator char instead of '.' when
    concatenating design levels.
-nocleanup
    Don't remove unused submodules, leave a flattened
    version of each
    submodule in the design.
-barriers
    Introduce an optimization barrier (a $barrier cell)
    when a flattened
    module drives a public wire (experimental).
```

**Note:**
Help text automatically generated from `passes/hierarchy/flatten.cc:403`

#### hierarchy - check, expand and clean up design hierarchy (p.492)

`yosys> help hierarchy`

```
hierarchy [-check] [-top <module>]
hierarchy -generate <cell-types> <port-decls>
In parametric designs, a module might exists in several variations with
different parameter values. This pass looks at all modules in the current
design and re-runs the language frontends for the parametric modules as
needed. It also resolves assignments to wired logic data types (wand/wor),
resolves positional module parameters, unrolls array instances, and more.
    -check
        also check the design hierarchy. this generates an
        error when
        an unknown module is used as cell type.
    -simcheck
        like -check, but also throw an error if blackbox
        modules are
        instantiated, and throw an error if the design has no
        top module.
    -smtcheck
        like -simcheck, but allow smtlib2_module modules.
    -purge_lib
        by default the hierarchy command will not remove
        library (blackbox)
```

```
    modules. use this option to also remove unused blackbox
    modules.
-libdir <directory>
    search for files named <module_name>.v in the specified
    directory
    for unknown modules and automatically run read_verilog
    for each
    unknown module.
-keep_positionals
    per default this pass also converts positional
    arguments in cells
    to arguments using port names. This option disables
    this behavior.
-keep_portwidths
    per default this pass adjusts the port width on cells
    that are
    module instances when the width does not match the
    module port. This
    option disables this behavior.
-nodefaults
    do not resolve input port default values
-nokeep_prints
    per default this pass sets the "keep" attribute on all
    modules
    that directly or indirectly display text on the
    terminal.
    This option disables this behavior.
-nokeep_asserts
    per default this pass sets the "keep" attribute on all
    modules
    that directly or indirectly contain one or more formal
    properties.
    This option disables this behavior.
-top <module>
    use the specified top module to build the design
    hierarchy. Modules
    outside this tree (unused modules) are removed.
    when the -top option is used, the 'top' attribute will
    be set on the
    specified top module. otherwise a module with the 'top'
    attribute set
    will implicitly be used as top module, if such a module
    exists.
-auto-top
    automatically determine the top of the design hierarchy
    and mark it.
-chparam name value
    elaborate the top module using this parameter value.
    Modules on which
```

```
        this parameter does not exist may cause a warning
        message to be output.
        This option can be specified multiple times to override
        multiple
        parameters. String values must be passed in double
        quotes (").
In -generate mode this pass generates blackbox modules for the given cell
types (wildcards supported). For this the design is searched for cells that
match the given types and then the given port declarations are used to
determine the direction of the ports. The syntax for a port declaration is:
    {i|o|io}[@<num>]:<portname>
Input ports are specified with the 'i' prefix, output ports with the 'o'
prefix and inout ports with the 'io' prefix. The optional <num> specifies
the position of the port in the parameter list (needed when instantiated
using positional arguments). When <num> is not specified, the <portname> can
also contain wildcard characters.
This pass ignores the current selection and always operates on all modules
in the current design.
```

**Note:**
Help text automatically generated from `passes/hierarchy/hierarchy.cc:820`

#### keep_hierarchy - selectively add the keep_hierarchy attribute (p.494)

`yosys> help keep_hierarchy`

```
keep_hierarchy [options] [selection]
Add the keep_hierarchy attribute.
    -min_cost <min_cost>
        only add the attribute to modules estimated to have
        more than <min_cost>
        gates after simple techmapping. Intended for tuning
        trade-offs between
        quality and yosys runtime.
        When evaluating a module's cost, gates which are within
        a submodule
        which is marked with the keep_hierarchy attribute are
        not counted
        towards the upper module's cost. This applies to both
        when the attribute
        was added by this command or was pre-existing.
```

**Note:**
Help text automatically generated from `passes/hierarchy/keep_hierarchy.cc:82`

#### submod - moving part of a module to a new submodule (p.495)

`yosys> help submod`

```
submod [options] [selection]
This pass identifies all cells with the 'submod' attribute and moves them to
a newly created module. The value of the attribute is used as name for the
cell that replaces the group of cells with the same attribute value.
This pass can be used to create a design hierarchy in flat design. This can
be useful for analyzing or reverse-engineering a design.
This pass only operates on completely selected modules with no processes
or memories.
    -copy
        by default the cells are 'moved' from the source module
        and the source
        module will use an instance of the new module after
        this command is
        finished. call with -copy to not modify the source
        module.
    -name <name>
        don't use the 'submod' attribute but instead use the
        selection. only
        objects from one module might be selected. the value of
        the -name option
        is used as the value of the 'submod' attribute instead.
    -hidden
        instead of creating submodule ports with public names,
        create ports with
        private names so that a subsequent 'flatten; clean'
        call will restore
        the original module with original public names.
```

**Note:**
Help text automatically generated from `passes/hierarchy/submod.cc:323`

#### uniquify - create unique copies of modules (p.495)

`yosys> help uniquify`

```
uniquify [selection]
By default, a module that is instantiated by several other modules is only
kept once in the design. This preserves the original modularity of the design
and reduces the overall size of the design in memory. But it prevents certain
optimizations and other operations on the design. This pass creates unique
modules for all selected cells. The created modules are marked with the
'unique' attribute.
This commands only operates on modules that by themself have the 'unique'
attribute set (the 'top' module is unique implicitly).
```

**Note:**
Help text automatically generated from `passes/hierarchy/uniquify.cc:26`

#### Converting process blocks (p.496)


#### proc - translate processes to netlists (p.496)

`yosys> help proc`

```
proc [options] [selection]
This pass calls all the other proc_* passes in the most common order.
    proc_clean
    proc_rmdead
    proc_prune
    proc_init
    proc_arst
    proc_rom
    proc_mux
    proc_dlatch
    proc_dff
    proc_memwr
    proc_clean
    opt_expr -keepdc
This replaces the processes in the design with multiplexers,
flip-flops and latches.
The following options are supported:
    -nomux
        Will omit the proc_mux pass.
    -norom
        Will omit the proc_rom pass.
    -global_arst [!]
        <netname> This option is passed through to proc_arst.
    -ifx
        This option is passed through to proc_mux. proc_rmdead
        is not
        executed in -ifx mode.
    -noopt
        Will omit the opt_expr pass.
    -latches < info | warn
        controls how the inference of a latch is reported.| error >
```

**Note:**
Help text automatically generated from `passes/proc/proc.cc:29`

#### proc_arst - detect asynchronous resets (p.497)

`yosys> help proc_arst`

```
proc_arst [-global_arst [!]<netname>] [selection]
This pass identifies asynchronous resets in the processes and converts them
to a different internal representation that is suitable for generating
flip-flop cells with asynchronous resets.
    -global_arst [!]
        <netname> In modules that have a net with the given name, use
        this net as async
        reset for registers that have been assign initial
        values in their
        declaration ('reg foobar = constant_value;'). Use the '!
        ' modifier for
        active low reset signals. Note: the frontend stores the
        default value
        in the 'init' attribute on the net.
```

**Note:**
Help text automatically generated from `passes/proc/proc_arst.cc:247`

#### proc_clean - remove empty parts of processes (p.497)

`yosys> help proc_clean`

```
proc_clean [options] [selection]
    -quiet
        do not print any messages.
This pass removes empty parts of processes and ultimately removes a process
if it contains only empty structures.
```

**Note:**
Help text automatically generated from `passes/proc/proc_clean.cc:180`

#### proc_dff - extract flip-flops from processes (p.498)

`yosys> help proc_dff`

```
proc_dff [selection]
This pass identifies flip-flops in the processes and converts them to
d-type flip-flop cells.
```

**Note:**
Help text automatically generated from `passes/proc/proc_dff.cc:293`

#### proc_dlatch - extract latches from processes (p.498)

`yosys> help proc_dlatch`

```
proc_dlatch [options] [selection]
This pass identifies latches in the processes and converts them to
d-type latches.
    -latches < info | warn
        controls how the inference of a latch is reported.| error >
        Alternatively, one
        can use the 'proc.latches' scratchpad variable.
        Defaults to 'warn'.
        Latches requested explicitly with 'always_latch'
        processes are exempt
        from this policy and always reported at info level. The
        generated
        latch cells carry the 'always_latch' attribute.
```

**Note:**
Help text automatically generated from `passes/proc/proc_dlatch.cc:719`

#### proc_init - convert initial block to init attributes (p.498)

`yosys> help proc_init`

```
proc_init [selection]
This pass extracts the 'init' actions from processes (generated from Verilog
'initial' blocks) and sets the initial value to the 'init' attribute on the
respective wire.
```

**Note:**
Help text automatically generated from `passes/proc/proc_init.cc:74`

#### proc_memwr - extract memory writes from processes (p.499)

`yosys> help proc_memwr`

```
proc_memwr [selection]
This pass converts memory writes in processes into $memwr cells.
```

**Note:**
Help text automatically generated from `passes/proc/proc_memwr.cc:87`

#### proc_mux - convert decision trees to multiplexers (p.499)

`yosys> help proc_mux`

```
proc_mux [options] [selection]
This pass converts the decision trees in processes (originating from if-else
and case statements) to trees of multiplexer cells.
    -ifx
        Use Verilog simulation behavior with respect to undef
        values in
        'case' expressions and 'if' conditions.
```

**Note:**
Help text automatically generated from `passes/proc/proc_mux.cc:440`

#### proc_prune - remove redundant assignments (p.499)

`yosys> help proc_prune`

```
proc_prune [selection]
This pass identifies assignments in processes that are always overwritten by
a later assignment to the same signal and removes them.
```

**Note:**
Help text automatically generated from `passes/proc/proc_prune.cc:112`

#### proc_rmdead - eliminate dead trees in decision trees (p.499)

`yosys> help proc_rmdead`

```
proc_rmdead [selection]
This pass identifies unreachable branches in decision trees and removes them.
```

**Note:**
Help text automatically generated from `passes/proc/proc_rmdead.cc:133`

#### proc_rom - convert switches to ROMs (p.500)

`yosys> help proc_rom`

```
proc_rom [selection]
This pass converts switches into read-only memories when appropriate.
```

**Note:**
Help text automatically generated from `passes/proc/proc_rom.cc:229`

#### FSM handling (p.500)


#### fsm - extract and optimize finite state machines (p.500)

`yosys> help fsm`

```
fsm [options] [selection]
This pass calls all the other fsm_* passes in a useful order. This performs
FSM extraction and optimization. It also calls opt_clean as needed:
    fsm_detect unless got option -nodetect
    fsm_extract
    fsm_opt
    opt_clean
    fsm_opt
    fsm_expand if got option -expand
    opt_clean if got option -expand
    fsm_opt if got option -expand
    fsm_recode unless got option -norecode
    fsm_info
    fsm_export if got option -export
    fsm_map unless got option -nomap
Options:
    -expand, -norecode
        enable or disable passes as indicated above, -export, -nomap
    -fullexpand
        call expand with -full option
     -encoding type
    -fm_set_fsm_file
        file
    -encfile file
        passed through to fsm_recode pass
This pass uses a subset of FF types to detect FSMs. Run 'opt -nosdff -nodffe'
before this pass to prepare the design.
The Verific frontend may merge multiplexers in a way that interferes with FSM
detection. Run 'verific -cfg db_infer_wide_muxes_post_elaboration 0' before
reading the source, and 'bmuxmap' after 'proc' for best results.
```

**Note:**
Help text automatically generated from `passes/fsm/fsm.cc:29`

#### fsm_detect - finding FSMs in design (p.501)

`yosys> help fsm_detect`

```
fsm_detect [options] [selection]
This pass detects finite state machines by identifying the state signal.
The state signal is then marked by setting the attribute 'fsm_encoding'
on the state signal to "auto".
    -ignore-self-reset
        Mark FSMs even if they are self-resetting
Existing 'fsm_encoding' attributes are not changed by this pass.
Signals can be protected from being detected by this pass by setting the
'fsm_encoding' attribute to "none".
This pass uses a subset of FF types to detect FSMs. Run 'opt -nosdff -nodffe'
before this pass to prepare the design for fsm_detect.
The Verific frontend may optimize the design in a way that interferes with FSM
detection. Run 'verific -cfg db_infer_wide_muxes_post_elaboration 0' before
reading the source, and 'bmuxmap -pmux' after 'proc' for best results.
```

**Note:**
Help text automatically generated from `passes/fsm/fsm_detect.cc:290`

#### fsm_expand - expand FSM cells by merging logic into it (p.502)

`yosys> help fsm_expand`

```
fsm_expand [-full] [selection]
The fsm_extract pass is conservative about the cells that belong to a finite
state machine. This pass can be used to merge additional auxiliary gates into
the finite state machine.
By default, fsm_expand is still a bit conservative regarding merging larger
word-wide cells. Call with -full to consider all cells for merging.
```

**Note:**
Help text automatically generated from `passes/fsm/fsm_expand.cc:270`

#### fsm_export - exporting FSMs to KISS2 files (p.502)

`yosys> help fsm_export`

```
fsm_export [-noauto] [-o filename] [-origenc] [selection]
This pass creates a KISS2 file for every selected FSM. For FSMs with the
'fsm_export' attribute set, the attribute value is used as filename, otherwise
the module and cell name is used as filename. If the parameter '-o' is given,
the first exported FSM is written to the specified filename. This overwrites
the setting as specified with the 'fsm_export' attribute. All other FSMs are
exported to the default name as mentioned above.
    -noauto
        only export FSMs that have the 'fsm_export' attribute
        set
    -o filename
        filename of the first exported FSM
    -origenc
        use binary state encoding as state names instead of s0,
        s1, ...
```

**Note:**
Help text automatically generated from `passes/fsm/fsm_export.cc:122`

#### fsm_extract - extracting FSMs in design (p.502)

`yosys> help fsm_extract`

```
fsm_extract [selection]
This pass operates on all signals marked as FSM state signals using the
'fsm_encoding' attribute. It consumes the logic that creates the state signal
and uses the state signal to generate control signal and replaces it with an
FSM cell.
The generated FSM cell still generates the original state signal with its
original encoding. The 'fsm_opt' pass can be used in combination with the
'opt_clean' pass to eliminate this signal.
```

**Note:**
Help text automatically generated from `passes/fsm/fsm_extract.cc:455`

#### fsm_info - print information on finite state machines (p.503)

`yosys> help fsm_info`

```
fsm_info [selection]
This pass dumps all internal information on FSM cells. It can be useful for
analyzing the synthesis process and is called automatically by the 'fsm'
pass so that this information is included in the synthesis log file.
```

**Note:**
Help text automatically generated from `passes/fsm/fsm_info.cc:32`

#### fsm_map - mapping FSMs to basic logic (p.503)

`yosys> help fsm_map`

```
fsm_map [selection]
This pass translates FSM cells to flip-flops and logic.
```

**Note:**
Help text automatically generated from `passes/fsm/fsm_map.cc:324`

#### fsm_opt - optimize finite state machines (p.503)

`yosys> help fsm_opt`

```
fsm_opt [selection]
This pass optimizes FSM cells. It detects which output signals are actually
not used and removes them from the FSM. This pass is usually used in
combination with the 'opt_clean' pass (see also 'help fsm').
```

**Note:**
Help text automatically generated from `passes/fsm/fsm_opt.cc:316`

#### fsm_recode - recoding finite state machines (p.504)

`yosys> help fsm_recode`

```
fsm_recode [options] [selection]
This pass reassign the state encodings for FSM cells. At the moment only
one-hot encoding and binary encoding is supported.
    -encoding <type>
        specify the encoding scheme used for FSMs without the
        'fsm_encoding' attribute or with the attribute set to
        `auto'.
    -fm_set_fsm_file
        <file> generate a file containing the mapping from old to new
        FSM encoding
        in form of Synopsys Formality set_fsm_* commands.
    -encfile <file>
        write the mappings from old to new FSM encoding to a
        file in the
        following format:
        .fsm <module_name> <state_signal>
        .map <old_bitpattern> <new_bitpattern>
```

**Note:**
Help text automatically generated from `passes/fsm/fsm_recode.cc:129`

#### Memory handling (p.504)


#### memory - translate memories to basic cells (p.504)

`yosys> help memory`

```
memory [-norom] [-nomap] [-nordff] [-nowiden] [-nosat] [-memx] [-no-rw-check] [-bram <bram_rules>] [selection]
This pass calls all the other memory_* passes in a useful order:
    opt_mem
    opt_mem_priority
    opt_mem_feedback
    memory_bmux2rom (skipped if called with -norom)
    memory_dff [-no-rw-check] (skipped if called with -nordff or -memx)
    opt_clean
    memory_share [-nowiden] [-nosat]
```

```
    opt_mem_widen
    memory_memx (when called with -memx)
    opt_clean
    memory_collect
    memory_bram -rules <bram_rules> (when called with -bram)
    memory_map (skipped if called with -nomap)
This converts memories to word-wide DFFs and address decoders
or multiport memory blocks if called with the -nomap option.
```

**Note:**
Help text automatically generated from `passes/memory/memory.cc:29`

#### memory_bmux2rom - convert muxes to ROMs (p.505)

`yosys> help memory_bmux2rom`

```
memory_bmux2rom [options] [selection]
This pass converts $bmux cells with constant A input to ROMs.
```

**Note:**
Help text automatically generated from `passes/memory/memory_bmux2rom.cc:28`

#### memory_bram - map memories to block rams (p.505)

`yosys> help memory_bram`

```
memory_bram -rules <rule_file> [selection]
This pass converts the multi-port $mem memory cells into block ram instances.
The given rules file describes the available resources and how they should be
used.
The rules file contains configuration options, a set of block ram description
and a sequence of match rules.
The option 'attr_icase' configures how attribute values are matched. The value 0
means case-sensitive, 1 means case-insensitive.
A block ram description looks like this:
    bram RAMB1024X32 # name of BRAM cell
      init 1 # set to '1' if BRAM can be initialized
      abits 10 # number of address bits
      dbits 32 # number of data bits
      groups 2 # number of port groups
```

```
      ports 1 1 # number of ports in each group
      wrmode 1 0 # set to '1' if this groups is write ports
      enable 4 1 # number of enable bits
      transp 0 2 # transparent (for read ports)
      clocks 1 2 # clock configuration
      clkpol 2 2 # clock polarity configuration
    endbram
For the option 'transp' the value 0 means non-transparent, 1 means transparent
and a value greater than 1 means configurable. All groups with the same
value greater than 1 share the same configuration bit.
For the option 'clocks' the value 0 means non-clocked, and a value greater
than 0 means clocked. All groups with the same value share the same clock
signal.
For the option 'clkpol' the value 0 means negative edge, 1 means positive edge
and a value greater than 1 means configurable. All groups with the same value
greater than 1 share the same configuration bit.
Using the same bram name in different bram blocks will create different variants
of the bram. Verilog configuration parameters for the bram are created as
needed.
It is also possible to create variants by repeating statements in the bram block
and appending '@<label>' to the individual statements.
A match rule looks like this:
    match RAMB1024X32
      max waste 16384 # only use this bram if <= 16k ram bits are unused
      min efficiency 80 # only use this bram if efficiency is at least 80%
    endmatch
It is possible to match against the following values with min/max rules:
    words ........ number of words in memory in design
    abits ........ number of address bits on memory in design
    dbits ........ number of data bits on memory in design
    wports ....... number of write ports on memory in design
    rports ....... number of read ports on memory in design
    ports ........ number of ports on memory in design
    bits ......... number of bits in memory in design
    dups .......... number of duplications for more read ports
    awaste ....... number of unused address slots for this match
    dwaste ....... number of unused data bits for this match
    bwaste ....... number of unused bram bits for this match
    waste ........ total number of unused bram bits (bwaste*dups)
    efficiency ... total percentage of used and non-duplicated bits
    acells ....... number of cells in 'address-direction'
```

```
    dcells ....... number of cells in 'data-direction'
    cells ........ total number of cells (acells*dcells*dups)
A match containing the command 'attribute' followed by a list of space
separated 'name[=string_value]' values requires that the memory contains any
one of the given attribute name and string values (where specified), or name
and integer 1 value (if no string_value given, since Verilog will interpret
'(* attr *)' as '(* attr=1 *)').
A name prefixed with '!' indicates that the attribute must not exist.
The interface for the created bram instances is derived from the bram
description. Use 'techmap' to convert the created bram instances into
instances of the actual bram cells of your target architecture.
A match containing the command 'or_next_if_better' is only used if it
has a higher efficiency than the next match (and the one after that if
the next also has 'or_next_if_better' set, and so forth).
A match containing the command 'make_transp' will add external circuitry
to simulate 'transparent read', if necessary.
A match containing the command 'make_outreg' will add external flip-flops
to implement synchronous read ports, if necessary.
A match containing the command 'shuffle_enable A' will re-organize
the data bits to accommodate the enable pattern of port A.
```

**Note:**
Help text automatically generated from `passes/memory/memory_bram.cc:1215`

#### memory_collect - creating multi-port memory cells (p.507)

`yosys> help memory_collect`

```
memory_collect [selection]
This pass collects memories and memory ports and creates generic multiport
memory cells.
```

**Note:**
Help text automatically generated from `passes/memory/memory_collect.cc:27`

#### memory_dff - merge input/output DFFs into memory read ports (p.507)

`yosys> help memory_dff`

```
memory_dff [-no-rw-check] [selection]
This pass detects DFFs at memory read ports and merges them into the memory
port. I.e. it consumes an asynchronous memory port and the flip-flops at its
interface and yields a synchronous memory port.
    -no-rw-check
        marks all recognized read ports as "return don't-care
        value on
        read/write collision" (same result as setting the no_rw_
        check
        attribute on all memories).
```

**Note:**
Help text automatically generated from `passes/memory/memory_dff.cc:622`

#### memory_libmap - map memories to cells (p.508)

`yosys> help memory_libmap`

```
memory_libmap -lib <library_file> [-D <condition>] [selection]
This pass takes a description of available RAM cell types and maps
all selected memories to one of them, or leaves them to be mapped to FFs.
    -lib <library_file>
        Selects a library file containing RAM cell definitions.
        This option
        can be passed more than once to select multiple
        libraries.
        See passes/memory/memlib.md for description of the
        library format.
    -D <condition>
        Enables a condition that can be checked within the
        library file
        to eg. select between slightly different hardware
        variants.
        This option can be passed any number of times.
    -logic-cost-rom
        <num>
    -logic-cost-ram
        <num> Sets the cost of a single bit for memory lowered to
        soft logic.
     -no-auto-distributed
     -no-auto-block
    -no-auto-huge
        Disables automatic mapping of given kind of RAMs.
        Manual mapping
        (using ram_style or other attributes) is still
        supported.
    -force-params
        Always generate memories with WIDTH and ABITS
        parameters.
```

**Note:**
Help text automatically generated from `passes/memory/memory_libmap.cc:2160`

#### memory_map - translate multiport memories to basic cells (p.509)

`yosys> help memory_map`

```
memory_map [options] [selection]
This pass converts multiport memory cells as generated by the memory_collect
pass to word-wide DFFs and address decoders.
    -attr ! <name>
        do not map memories that have attribute <name> set.
    -attr <name> [= <value>
        for memories that have attribute <name> set, only map]
        them if its value
        is a string <value> (if specified), or an integer 1
        (otherwise). if this
        option is specified multiple times, map the memory if
        the attribute is
        to any of the values.
    -iattr
        for -attr, suppress case sensitivity in matching of
        <value>.
    -rom-only
        only perform conversion for ROMs (memories with no
        write ports).
    -keepdc
        when mapping ROMs, keep x-bits shared across read ports.
    -formal
        map memories for a global clock based formal
        verification flow.
        This implies -keepdc, uses $ff cells for ROMs and sets
        hdlname
        attributes. It also has limited support for async write
        ports
        as generated by clk2fflogic.
```

**Note:**
Help text automatically generated from `passes/memory/memory_map.cc:406`

#### memory_memx - emulate vlog sim behavior for mem ports (p.510)

`yosys> help memory_memx`

```
memory_memx [selection]
This pass adds additional circuitry that emulates the Verilog simulation
behavior for out-of-bounds memory reads and writes.
```

**Note:**
Help text automatically generated from `passes/memory/memory_memx.cc:27`

#### memory_narrow - split up wide memory ports (p.510)

`yosys> help memory_narrow`

```
memory_narrow [options] [selection]
This pass splits up wide memory ports into several narrow ports.
```

**Note:**
Help text automatically generated from `passes/memory/memory_narrow.cc:28`

#### memory_nordff - extract read port FFs from memories (p.510)

`yosys> help memory_nordff`

```
memory_nordff [options] [selection]
This pass extracts FFs from memory read ports. This results in a netlist
similar to what one would get from not calling memory_dff.
```

**Note:**
Help text automatically generated from `passes/memory/memory_nordff.cc:28`

#### memory_share - consolidate memory ports (p.510)

`yosys> help memory_share`

```
memory_share [-nosat] [-nowiden] [selection]
This pass merges share-able memory ports into single memory ports.
The following methods are used to consolidate the number of memory ports:
  - When multiple write ports access the same address then this is converted
```

