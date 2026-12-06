# Chapter 10.1.6 (Part 4): Design Mod, Equivalence, Sim & Status Passes

## Section Contents

    - [Design modification (p.565)](#design-modification-p565)
    - [Equivalence checking (p.585)](#equivalence-checking-p585)
    - [Simulating circuits (p.592)](#simulating-circuits-p592)
    - [Design status (p.595)](#design-status-p595)

---

**Note:**
Help text automatically generated from `passes/techmap/tribuf.cc:179`

#### zinit - add inverters so all FF are zero-initialized (p.565)

`yosys> help zinit`

```
zinit [options] [selection]
Add inverters as needed to make all FFs zero-initialized.
    -all
        also add zero initialization to uninitialized FFs
```

**Note:**
Help text automatically generated from `passes/techmap/zinit.cc:29`

#### Design modification (p.565)


#### abstract - replace signals with abstract values during formal verification (p.565)

`yosys> help abstract`

```
abstract [mode] [options] [selection]
Perform abstraction of signals within the design. Abstraction replaces a signal
with an unconstrained abstract value that can take an arbitrary concrete value
during formal verification. The mode and options control when a signal should
be abstracted and how it should affect FFs present in the design.
Modes:
    -state
        The selected FFs will be modified to load a new
        abstract value on every
        active clock edge, async reset or async load. This is
        independent of any
        clock enable that may be present on the FF cell.
        Conditional abstraction
        is supported with the -enable/-enabeln options. If
        present, the condition
        is sampled at the same time as the FF would smaple the
        correspnding data
        or async-data input whose value will be replaced with
        an abstract value.
        The selection can be used to specify which state bits
        to abstract. For
        each selected wire, any state bits that the wire is
```

```
    driven by will be
    abstracted. For a selected FF cell, all of its state is
    abstracted.
    Individual bits of a single wire can be abtracted using
    the -slice and
 -rtlilslice options.
-init
    The selected FFs will be modified to have an abstract
    initial value.
    The -enable/-enablen options are not supported in this
    mode.
    The selection is used in the same way as it is for the -
    state mode.
-value
    The drivers of the selected signals will be replaced
    with an abstract
    value. In this mode, the abstract value can change at
    any time and is
    not synchronized to any clock or other signal.
    Conditional abstraction
    is supported with the -enable/-enablen options. The
    condition will
    combinationally select between the original driver and
    the abstract
    value.
    The selection can be used to specify which output bits
    of which drivers
    to abtract. For a selected cell, all its output bits
    will be abstracted.
    For a selected wire, every output bit that is driving
    the wire will be
    abstracted. Individual bits of a single wire can be
    abstracted using the
-slice and -rtlilslice
    options.
-enable < wire-name
    >
-enablen < wire-name
    Perform conditional abstraction with a named single bit >
    wire as
    condition. For -enable the wire is used as an active-
    high condition and
    for -enablen as an active-low condition. See the
    description of the
-state and -value
    abstractions performed by either mode. This option is modes for details on how the condition affects the
    not supported in
    the -init mode.
-initstates <n>
    Perform conditional abstraction for the first <n> time
    steps. See the
    description of the -state and -value modes for details
    on how the
    condition affects the abstractions performed by either
    mode. This option
    is not supported in the -init mode.
 -slice <lhs>: <rhs>
 -slice <index>
-rtlilslice <lhs>
    : <rhs>
-rtlilslice <index>
    Limit the abstraction to a slice of a single selected
    wire. The targeted
    bits of the wire can be given as an inclusive range of
    indices or as a
    single index. When using the -slice option, the indices
    are interpreted
    following the source level declaration of the wire.
    This means the
-slice option will respect declarations with a non-zero-based index range
    or with reversed bitorder. The -rtlilslice options will
    always use
    zero-based indexing where index 0 corresponds to the
    least significant
    bit of the wire.
```

**Note:**
Help text automatically generated from `passes/cmds/abstract.cc:320`

#### add - add objects to the design (p.567)

`yosys> help add`

```
add <command> [selection]
This command adds objects to the design. It operates on all fully selected
modules. So e.g. 'add -wire foo' will add a wire foo to all selected modules.
add {-wire|-input|-inout|-output} <name> <width> [selection]
Add a wire (input, inout, output port) with the given name and width. The
command will fail if the object exists already and has different properties
than the object to be created.
add -global_input <name> <width> [selection]
Like 'add -input', but also connect the signal between instances of the
selected modules.
add {-assert|-assume|-live|-fair|-cover} <name1> [-if <name2>]
Add an $assert, $assume, etc. cell connected to a wire named name1, with its
enable signal optionally connected to a wire named name2 (default: 1'b1).
add -mod <name[s]>
Add module[s] with the specified name[s].
```

**Note:**
Help text automatically generated from `passes/cmds/add.cc:121`

#### autoname - automatically assign names to objects (p.568)

`yosys> help autoname`

```
autoname [selection]
Assign auto-generated public names to objects with private names (the ones
with $-prefix).
```

**Note:**
Help text automatically generated from `passes/cmds/autoname.cc:264`

#### blackbox - convert modules into blackbox modules (p.568)

`yosys> help blackbox`

```
blackbox [options] [selection]
Convert modules into blackbox modules (remove contents and set the blackbox
module attribute).
```

**Note:**
Help text automatically generated from `passes/cmds/blackbox.cc:26`

#### box_derive - derive box modules (p.568)

`yosys> help box_derive`

```
box_derive [-base <base_module>] [-naming_attr <attr>] [selection]
As part of the assembly of the design hierarchy done by the 'hierarchy' command,
specializations of parametric modules are derived on demand: for each choice of
parameter values appearing in the design, a copy of the parametric module is
derived which is specialized to that choice.
```

```
This derivation process ignores blackboxes and whiteboxes (boxes). To supplement,
this 'box_derive' command can be used to request the derivation of modules based
on box instances appearing in the design, which is desirable in certain use
cases. Only the selected cells are considered as the instances that steer the
derivation process.
    -base <base_module>
        instead of deriving the module that directly
        corresponds to each box
        instance, derive a specialization of <base_module>
        (this option applies
        to all selected box cells)
    -naming_attr <attr>
        once a specialization is derived, use the value of the
        module attribute
        <attr> for a name which should be used for the derived
        module (this
        replaces the internal Yosys naming scheme in which the
        names of derived
        modules start with '$paramod$')
    -apply_derived_type
        use the derived modules
```

**Note:**
Help text automatically generated from `passes/cmds/box_derive.cc:25`

#### bugpoint - minimize testcases (p.569)

`yosys> help bugpoint`

```
bugpoint [options] [-script <filename> | -command "<command>"]
This command minimizes the current design that is known to crash Yosys with the
given script into a smaller testcase. It does this by removing an arbitrary part
of the design and recursively invokes a new Yosys process with this modified
design and the same script, repeating these steps while it can find a smaller
design that still causes a crash. Once this command finishes, it replaces the
current design with the smallest testcase it was able to produce.
In order to save the reduced testcase you must write this out to a file with
another command after `bugpoint` like `write_rtlil` or `write_verilog`.
    -script <filename>
        use this script file or command to crash Yosys.| -command "<command>"
        required.
    -yosys <filename>
        use this Yosys binary. if not specified, `yosys` is
        used.
    -grep "<string>"
        only consider crashes that place this string in the log
        file.
    -expect-return <int>
        only consider crashes that return the specified value.
        e.g. SEGFAULT
        returns a value of 139.
    -fast
        run `proc_clean; clean -purge` after each minimization
        step. converges
        faster, but produces larger testcases, and may fail to
        produce any
        testcase at all if the crash is related to dangling
        wires.
    -clean
        run `proc_clean; clean -purge` before checking testcase
        and after
        finishing. produces smaller and more useful testcases,
        but may fail to
        produce any testcase at all if the crash is related to
        dangling wires.
    -runner "<prefix>"
        child process wrapping command, e.g., "timeout 30", or
        valgrind.
    -err-grep "<string>"
        only consider crashes that print this string on stderr.
        useful for
        errors outside of yosys.
    -suffix "<string>"
        add suffix to generated file names. useful when running
        more than one
        instance of bugpoint in the same directory. limited to
        8 characters.
It is possible to constrain which parts of the design will be considered for
removal. Unless one or more of the following options are specified, all parts
will be considered.
    -modules
        try to remove modules. modules with a (* bugpoint_keep
        *) attribute
        will be skipped.
    -ports
        try to remove module ports. ports with a (* bugpoint_
        keep *) attribute
        will be skipped (useful for clocks, resets, etc.)
    -cells
        try to remove cells. cells with a (* bugpoint_keep *)
        attribute will
        be skipped.
    -connections
        try to reconnect ports to 'x.
    -processes
        try to remove processes. processes with a (* bugpoint_
        keep *) attribute
        will be skipped.
    -assigns
        try to remove process assigns from cases.
    -updates
        try to remove process updates from syncs.
    -wires
        try to remove wires. wires with a (* bugpoint_keep *)
        attribute will be
        skipped.
```

**Note:**
Help text automatically generated from `passes/cmds/bugpoint.cc:40`

#### chparam - re-evaluate modules with new parameters (p.571)

`yosys> help chparam`

```
chparam [ -set name value ]... [selection]
Re-evaluate the selected modules with new parameters. String values must be
passed in double quotes (").
chparam -list [selection]
List the available parameters of the selected modules.
```

**Note:**
Help text automatically generated from `passes/cmds/setattr.cc:189`

#### chtype - change type of cells in the design (p.571)

`yosys> help chtype`

```
chtype [options] [selection]
Change the types of cells in the design.
    -set <type>
        set the cell type to the given type
    -map <old_type> <new_type>
        change cells types that match <old_type> to <new_type>
    -publish_icells
        change internal cells types to public types
```

**Note:**
Help text automatically generated from `passes/cmds/chtype.cc:49`

#### clean_zerowidth - clean zero-width connections from the design (p.572)

`yosys> help clean_zerowidth`

```
clean_zerowidth [selection]
Fixes the selected cells and processes to contain no zero-width connections.
Depending on the cell type, this may be implemented by removing the connection,
widening it to 1-bit, or removing the cell altogether.
```

**Note:**
Help text automatically generated from `passes/cmds/clean_zerowidth.cc:28`

#### connect - create or remove connections (p.572)

`yosys> help connect`

```
connect [-nomap] [-nounset] -set <lhs-expr> <rhs-expr> [selection]
Create a connection. This is equivalent to adding the statement 'assign
<lhs-expr> = <rhs-expr>;' to the Verilog input. Per default, all existing
drivers for <lhs-expr> are unconnected. This can be overwritten by using
the -nounset option.
connect [-nomap] -unset <expr> [selection]
Unconnect all existing drivers for the specified expression.
connect [-nomap] [-assert] -port <cell> <port> <expr> [selection]
Connect the specified cell port to the specified cell port.
Per default signal alias names are resolved and all signal names are mapped
the the signal name of the primary driver. Using the -nomap option deactivates
this behavior.
The connect command operates in one module only. Either only one module must
be selected or an active module must be set using the 'cd' command.
The -assert option verifies that the connection already exists, instead of
making it.
This command does not operate on module with processes.
```

**Note:**
Help text automatically generated from `passes/cmds/connect.cc:45`

#### connwrappers - match width of input-output port pairs (p.573)

`yosys> help connwrappers`

```
connwrappers [options] [selection]
Wrappers are used in coarse-grain synthesis to wrap cells with smaller ports
in wrapper cells with a (larger) constant port size. I.e. the upper bits
of the wrapper output are signed/unsigned bit extended. This command uses this
knowledge to rewire the inputs of the driven cells to match the output of
the driving cell.
     -signed <cell_type> <port_name> <width_param>
    -unsigned <cell_type> <port_name> <width_param>
        consider the specified signed/unsigned wrapper output
    -port <cell_type> <port_name> <width_param> <sign_param>
        use the specified parameter to decide if signed or
        unsigned
The options -signed, -unsigned, and -port can be specified multiple times.
```

**Note:**
Help text automatically generated from `passes/cmds/connwrappers.cc:147`

#### copy - copy modules in the design (p.573)

`yosys> help copy`

```
copy old_name new_name
Copy the specified module. Note that selection patterns are not supported
by this command.
```

**Note:**
Help text automatically generated from `passes/cmds/copy.cc:28`

#### delete - delete objects in the design (p.573)

`yosys> help delete`

```
delete [selection]
Deletes the selected objects. This will also remove entire modules, if the
whole module is selected.
delete {-input|-output|-port} [selection]
Does not delete any object but removes the input and/or output flag on the
selected wires, thus 'deleting' module ports.
```

**Note:**
Help text automatically generated from `passes/cmds/delete.cc:26`

#### design - save, restore and reset current design (p.574)

`yosys> help design`

```
design -reset
Clear the current design. This also restarts the numbering of generated
names.
design -save <name>
Save the current design under the given name.
design -stash <name>
Save the current design under the given name and then clear the current design.
design -push
Push the current design to the stack and then clear the current design.
design -push-copy
Push the current design to the stack without clearing the current design.
design -pop
Reset the current design and pop the last design from the stack.
design -load <name>
Reset the current design and load the design previously saved under the given
name.
design -copy-from <name> [-as <new_mod_name>] <selection>
Copy modules from the specified design into the current one. The selection is
evaluated in the other design.
design -copy-to <name> [-as <new_mod_name>] [selection]
Copy modules from the current design into the specified one.
design -import <name> [-as <new_top_name>] [selection]
Import the specified design into the current design. The source design must
either have a selected top module or the selection must contain exactly one
module that is then used as top module for this command.
design -reset-vlog
The Verilog front-end remembers defined macros and top-level declarations
between calls to 'read_verilog'. This command resets this memory.
    design -delete <name>
Delete the design previously saved under the given name.
```

**Note:**
Help text automatically generated from `passes/cmds/design.cc:130`

#### design_equal - check if two designs are the same (p.575)

`yosys> help design_equal`

```
design_equal <name>
Compare the current design with the design previously saved under the given
name. Abort with an error if the designs are different.
```

**Note:**
Help text automatically generated from `passes/cmds/design_equal.cc:354`

#### expose - convert internal signals to module ports (p.575)

`yosys> help expose`

```
expose [options] [selection]
This command exposes all selected internal signals of a module as additional
outputs.
    -dff
        only consider wires that are directly driven by
        register cell.
    -cut
        when exposing a wire, create an input/output pair and
        cut the internal
        signal path at that wire.
    -input
        when exposing a wire, create an input port and
        disconnect the internal
        driver.
    -shared
        only expose those signals that are shared among the
        selected modules.
        this is useful for preparing modules for equivalence
        checking.
    -evert
        also turn connections to instances of other modules to
        additional
        inputs and outputs and remove the module instances.
    -evert-dff
        turn flip-flops to sets of inputs and outputs.
    -sep <separator>
        when creating new wire/port names, the original object
        name is suffixed
        with this separator (default: '.') and the port name or
        a type
        designator for the exposed signal.
```

**Note:**
Help text automatically generated from `passes/sat/expose.cc:224`

#### icell_liberty - write Liberty interfaces for used internal cells (p.576)

`yosys> help icell_liberty`

```
icell_liberty <liberty_file>
Write Liberty files modeling the interfaces of used internal cells.
Models are not guaranteed to be logically sound.
```

**Note:**
Help text automatically generated from `passes/cmds/icell_liberty.cc:151`

#### linecoverage - report coverage information (p.576)

`yosys> help linecoverage`

```
linecoverage [options] [selection]
This command prints coverage information on the design based on the current
selection, where items in the selection are considered covered and items not in
the selection are considered uncovered. If the same source location is found
both on items inside and out of the selection, it is considered uncovered.
    -lcov <filename>
        write coverage information in lcov format to this file
```

**Note:**
Help text automatically generated from `passes/cmds/linecoverage.cc:32`

#### optbarriers - (experimental) insert optimization barriers (p.577)

`yosys> help optbarriers`

**Warning:**
This command is experimental
```
optbarriers [options] [selection]
Insert optimization barriers to drivers of selected public wires.
    -nocells
        don't add optimization barriers to the outputs of cells
    -noprocs
        don't add optimization barriers to the outputs of
        processes
    -noconns
        don't add optimization barriers to the left hand sides
        of connections
    -private
        also add optimization barriers to private wires driven
        by cells and
        connections, excluding private wires driven by processes
    -remove
        replace selected optimization barriers with connections
```

**Note:**
Help text automatically generated from `passes/cmds/optbarriers.cc:185`

#### rename - rename object in the design (p.578)

`yosys> help rename`

```
rename old_name new_name
Rename the specified object. Note that selection patterns are not supported
by this command.
rename -output old_name new_name
Like above, but also make the wire an output. This will fail if the object is
not a wire.
rename -src [selection]
Assign names auto-generated from the src attribute to all selected wires and
cells with private names.
rename -wire [selection] [-move-to-cell] [-suffix <suffix>]
Assign auto-generated names based on the wires they drive to all selected
cells with private names. Ignores cells driving privatly named wires.
By default, the cell is named after the wire with the cell type as suffix.
The -suffix option can be used to set the suffix to the given string instead.
The -move-to-cell option can be used to name the cell after the wire without
any suffix. If this would lead to conflicts, the suffix is added to the wire
instead. For cells driving ports, the -move-to-cell option is ignored.
rename -enumerate [-pattern <pattern>] [selection]
Assigns auto-generated names to objects used in formal verification
that do not have a public name. This applies to all formal property
cells, $any*/$all* output wires, and their containing cells.
rename -witness
Assigns auto-generated names to objects used in formal verification
that do not have a public name. This applies to all formal property
cells ($assert, $assume, $cover, $live, $fair, $check), $any*/$all*
output wires, and their containing cells.
rename -hide [selection]
Assign private names (the ones with $-prefix) to all selected wires and cells
with public names. This ignores all selected ports.
rename -top new_name
Rename top module.
rename -scramble-name [-seed <seed>] [selection]
Assign randomly-generated names to all selected wires and cells. The seed option
can be used to change the random number generator seed from the default, but it
must be non-zero.
rename -unescape [selection]
Rename all selected public wires and cells that have to be escaped in Verilog.
Replaces characters with underscores or adds additional underscores and numbers.
```

**Note:**
Help text automatically generated from `passes/cmds/rename.cc:225`

#### scatter - add additional intermediate nets (p.579)

`yosys> help scatter`

```
scatter [selection]
This command adds additional intermediate nets on all cell ports. This is used
for testing the correct use of the SigMap helper in passes. If you don't know
what this means: don't worry -- you only need this pass when testing your own
extensions to Yosys.
Use the opt_clean command to get rid of the additional nets.
```

**Note:**
Help text automatically generated from `passes/cmds/scatter.cc:29`

#### setattr - set/unset attributes on objects (p.579)

`yosys> help setattr`

```
setattr [ -mod ] [ -set name value | -unset name ]... [selection]
Set/unset the given attributes on the selected objects. String values must be
passed in double quotes (").
When called with -mod, this command will set and unset attributes on modules
instead of objects within modules.
```

**Note:**
Help text automatically generated from `passes/cmds/setattr.cc:50`

#### setparam - set/unset parameters on objects (p.580)

`yosys> help setparam`

```
setparam [ -type cell_type ] [ -set name value | -unset name ]... [selection]
Set/unset the given parameters on the selected cells. String values must be
passed in double quotes (").
The -type option can be used to change the cell type of the selected cells.
```

**Note:**
Help text automatically generated from `passes/cmds/setattr.cc:137`

#### setundef - replace undef values with defined constants (p.580)

`yosys> help setundef`

```
setundef [options] [selection]
This command replaces undef (x) constants with defined (0/1) constants.
    -undriven
        also set undriven nets to constant values
    -expose
        also expose undriven nets as inputs (use with -undriven)
    -zero
        replace with bits cleared (0)
    -one
        replace with bits set (1)
    -undef
        replace with undef (x) bits, may be used with -undriven
    -anyseq
        replace with $anyseq drivers (for formal)
    -anyconst
        replace with $anyconst drivers (for formal)
    -allseq
        replace with $allseq drivers (for formal)
    -allconst
        replace with $allconst drivers (for formal)
    -random <seed>
        replace with random bits using the specified integer as
        seed
        value for the random number generator.
    -init
        also create/update init values for flip-flops
    -params
        replace undef in cell parameters
```

**Note:**
Help text automatically generated from `passes/cmds/setundef.cc:131`

#### shuffle - deterministically reorder design objects (p.581)

`yosys> help shuffle`

```
shuffle [-seed <seed>] [selection]
Deterministically reorder design objects.
    -seed <seed>
        use the given random number generator seed (default: 1)
```

**Note:**
Help text automatically generated from `passes/cmds/shuffle.cc:28`

#### sort - sort the design objects (p.581)

`yosys> help sort`

```
sort
Sorts the design objects.
```

**Note:**
Help text automatically generated from `passes/cmds/sort.cc:7`

#### splice - create explicit splicing cells (p.581)

`yosys> help splice`

```
splice [options] [selection]
This command adds $slice and $concat cells to the design to make the splicing
of multi-bit signals explicit. This for example is useful for coarse grain
synthesis, where dedicated hardware is needed to splice signals.
    -sel_by_cell
        only select the cell ports to rewire by the cell. if
        the selection
        contains a cell, than all cell inputs are rewired, if
        necessary.
    -sel_by_wire
        only select the cell ports to rewire by the wire. if
        the selection
        contains a wire, than all cell ports driven by this
        wire are wired,
        if necessary.
    -sel_any_bit
        it is sufficient if the driver of any bit of a cell
        port is selected.
        by default all bits must be selected.
    -wires
        also add $slice and $concat cells to drive otherwise
        unused wires.
    -no_outputs
        do not rewire selected module outputs.
    -port <name>
        only rewire cell ports with the specified name. can be
        used multiple
        times. implies -no_output.
    -no_port <name>
        do not rewire cell ports with the specified name. can
        be used multiple
        times. can not be combined with -port <name>.
By default selected output wires and all cell ports of selected cells driven
by selected wires are rewired.
```

**Note:**
Help text automatically generated from `passes/cmds/splice.cc:248`

#### splitcells - split up multi-bit cells (p.582)

`yosys> help splitcells`

```
splitcells [options] [selection]
This command splits multi-bit cells into smaller chunks, based on usage of the
cell output bits.
This command operates only in cells such as $or, $and, and $mux, that are easily
cut into bit-slices.
    -format char1 [char2[char3]
        the first char is inserted between the cell name and]
        the bit index, the
        second char is appended to the cell name. e.g. -format
        () creates cell
        names like 'mycell(42)'. the 3rd character is the range
        separation
```

```
character when creating multi-bit cells. the default is
'[]:'.
```

**Note:**
Help text automatically generated from `passes/cmds/splitcells.cc:203`

#### splitnets - split up multi-bit nets (p.583)

`yosys> help splitnets`

```
splitnets [options] [selection]
This command splits multi-bit nets into single-bit nets.
    -format char1 [char2[char3]
        the first char is inserted between the net name and the]
        bit index, the
        second char is appended to the netname. e.g. -format ()
        creates net
        names like 'mysignal(42)'. the 3rd character is the
        range separation
        character when creating multi-bit wires. the default is
        '[]:'.
    -ports
        also split module ports. per default only internal
        signals are split.
    -driver
        don't blindly split nets in individual bits. instead
        look at the driver
        and split nets so that no driver drives only part of a
        net.
```

**Note:**
Help text automatically generated from `passes/cmds/splitnets.cc:98`

#### test_select - call internal selection methods on design for testing purposes (p.583)

`yosys> help test_select`

```
test_select [options]
Test semantics of internal 'RTLIL::Design::selected_modules()' by modifying the
current selection to only include the results of the call.
Includes partially selected modules by default, use one of the following options
to remove them instead:
     -whole_only
     -whole_warn
     -whole_err
    -whole_cmderr
        remove partially selected modules, raising warning,
        error, or cmd error
        test_select -unboxed_only [options]
Remove boxed modules from selection.
    -include_wb
        don't remove white boxes from selection
     -warn_boxes
     -err_boxes
    -cmderr_boxes
        raise warning, error, or cmd error if a box is removed
```

**Note:**
Help text automatically generated from `passes/cmds/test_select.cc:8`

#### timeest - estimate timing (p.584)

`yosys> help timeest`

```
timeest [-clk <clk_signal>] [options] [selection]
Estimate the critical path by counting AIG nodes.
    -all_paths
        Print or select nodes from all critical paths instead
        of focusing on
        a single illustratory path.
    -select
        Select the nodes of a critical path
```

**Note:**
Help text automatically generated from `passes/cmds/timeest.cc:378`

#### wbflip - flip the whitebox attribute (p.584)

`yosys> help wbflip`

```
wbflip [selection]
Flip the whitebox attribute on selected cells. I.e. if it's set, unset it, and
vice-versa. Blackbox cells are not effected by this command.
```

**Note:**
Help text automatically generated from `passes/cmds/setattr.cc:106`

#### wrapcell - wrap individual cells into new modules (p.585)

`yosys> help wrapcell`

```
wrapcell -name <format> [selection]
This command wraps the selected cells individually into modules. The name for
each wrapper module is derived from the template <format> by substituting
parameter values as specified in curly brackets. If the named module already
exists, it is reused.
If the template contains the special string '{%unused}', the command tracks
unused output ports -- specialized wrapper modules will be generated per every
distinct set of unused port bits as appearing on any selected cell.
    -setattr < attribute-name
        set the given boolean attribute on each created wrapper >
        module
    -formatattr < attribute-name
        set a string attribute on the created wrapper module by > <format>
        substituting
        parameter values into <format>
Currently this command only supports wrapping internal cell types.
```

**Note:**
Help text automatically generated from `passes/cmds/wrapcell.cc:132`

#### Equivalence checking (p.585)


#### equiv_add - add a $equiv cell (p.585)

`yosys> help equiv_add`

```
equiv_add [-try] gold_sig gate_sig
This command adds an $equiv cell for the specified signals.
equiv_add [-try] -cell gold_cell gate_cell
This command adds $equiv cells for the ports of the specified cells.
```

**Note:**
Help text automatically generated from `passes/equiv/equiv_add.cc:27`

#### equiv_induct - proving $equiv cells using temporal induction (p.586)

`yosys> help equiv_induct`

```
equiv_induct [options] [selection]
Uses a version of temporal induction to prove $equiv cells.
Only selected $equiv cells are proven and only selected cells are used to
perform the proof.
    -undef
        enable modelling of undef states
    -seq <N>
        the max. number of time steps to be considered (default
        = 4)
    -set-assumes
        set all assumptions provided via $assume cells
    -ignore-unknown-cells
        ignore all cells that can not be matched to a SAT model
This command is very effective in proving complex sequential circuits, when
the internal state of the circuit quickly propagates to $equiv cells.
However, this command uses a weak definition of 'equivalence': This command
proves that the two circuits will not diverge after they produce equal
outputs (observable points via $equiv) for at least <N> cycles (the <N>
specified via -seq).
Combined with simulation this is very powerful because simulation can give
you confidence that the circuits start out synced for at least <N> cycles
after reset.
```

**Note:**
Help text automatically generated from `passes/equiv/equiv_induct.cc:165`

#### equiv_make - prepare a circuit for equivalence checking (p.586)

`yosys> help equiv_make`

```
equiv_make [options] gold_module gate_module equiv_module
This creates a module annotated with $equiv cells from two presumably
equivalent modules. Use commands such as 'equiv_simple' and 'equiv_status'
to work with the created equivalent checking module.
    -inames
        Also match cells and wires with $... names.
    -blacklist <file>
        Do not match cells or signals that match the names in
        the file.
    -encfile <file>
        Match FSM encodings using the description from the file.
        See 'help fsm_recode' for details.
    -make_assert
        Check equivalence with $assert cells instead of $equiv.
        $eqx (===) is used to compare signals.
Note: The circuit created by this command is not a miter (with something like
a trigger output), but instead uses $equiv cells to encode the equivalence
checking problem. Use 'miter -equiv' if you want to create a miter circuit.
```

**Note:**
Help text automatically generated from `passes/equiv/equiv_make.cc:431`

#### equiv_mark - mark equivalence checking regions (p.587)

`yosys> help equiv_mark`

```
equiv_mark [options] [selection]
This command marks the regions in an equivalence checking module. Region 0 is
the proven part of the circuit. Regions with higher numbers are connected
unproven subcricuits. The integer attribute 'equiv_region' is set on all
wires and cells.
```

**Note:**
Help text automatically generated from `passes/equiv/equiv_mark.cc:206`

#### equiv_miter - extract miter from equiv circuit (p.587)

`yosys> help equiv_miter`

```
equiv_miter [options] miter_module [selection]
This creates a miter module for further analysis of the selected $equiv cells.
    -trigger
        Create a trigger output
    -cmp
        Create cmp_* outputs for individual unproven $equiv
        cells
    -assert
        Create a $assert cell for each unproven $equiv cell
    -undef
        Create compare logic that handles undefs correctly
```

**Note:**
Help text automatically generated from `passes/equiv/equiv_miter.cc:262`

#### equiv_opt - prove equivalence for optimized circuit (p.588)

`yosys> help equiv_opt`

```
equiv_opt [options] [command]
This command uses temporal induction to check circuit equivalence before and
after an optimization pass.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to the start of the command
        list, and empty to
        label is synonymous to the end of the command list.
    -map <filename>
        expand the modules in this file before proving
        equivalence. this is
        useful for handling architecture-specific primitives.
    -blacklist <file>
        Do not match cells or signals that match the names in
        the file
        (passed to equiv_make).
    -assert
        produce an error if the circuits are not equivalent.
    -multiclock
        run clk2fflogic before equivalence checking.
    -async2sync
        run async2sync before equivalence checking.
    -undef
        enable modelling of undef states during equiv_induct.
    -nocheck
        disable running check before and after the command
        under test.
    -ignore-unknown-cells
        ignore all cells that can not be matched to a SAT model
        during
        equiv_induct.
The following commands are executed by this verification command:
    run_pass:
        hierarchy -auto-top
        design -save preopt
        check -assert (unless -nocheck)
        [command]
        check -assert (unless -nocheck)
        design -stash postopt
    prepare:
        design -copy-from preopt -as gold A:top
        design -copy-from postopt -as gate A:top
    techmap: (only with -map)
        techmap -wb -D EQUIV -autoproc -map <filename> ...
    prove:
        clk2fflogic (only with -multiclock)
        async2sync (only with -async2sync)
        equiv_make -blacklist <filename> ... gold gate equiv
        equiv_induct [-undef] [-ignore-unknown-cells] equiv
        equiv_status [-assert] equiv
    restore:
        design -load preopt
```

**Note:**
Help text automatically generated from `passes/equiv/equiv_opt.cc:27`

#### equiv_purge - purge equivalence checking module (p.589)

`yosys> help equiv_purge`

```
equiv_purge [options] [selection]
This command removes the proven part of an equivalence checking module, leaving
only the unproven segments in the design. This will also remove and add module
ports as needed.
```

**Note:**
Help text automatically generated from `passes/equiv/equiv_purge.cc:178`

#### equiv_remove - remove $equiv cells (p.590)

`yosys> help equiv_remove`

```
equiv_remove [options] [selection]
This command removes the selected $equiv cells. If neither -gold nor -gate is
used then only proven cells are removed.
    -gold
        keep gold circuit
    -gate
        keep gate circuit
```

**Note:**
Help text automatically generated from `passes/equiv/equiv_remove.cc:26`

#### equiv_simple - try proving simple $equiv instances (p.590)

`yosys> help equiv_simple`

```
equiv_simple [options] [selection]
This command tries to prove $equiv cells using a simple direct SAT approach.
    -undef
        enable modelling of undef states
    -seq <N>
        the max. number of time steps to be considered (default
        = 1)
    -set-assumes
        set all assumptions provided via $assume cells
    -ignore-unknown-cells
        ignore all cells that can not be matched to a SAT model
    -v
        verbose output
    -short
        create shorter input cones that stop at shared nodes.
        This yields
        simpler SAT problems but sometimes fails to prove
        equivalence.
    -nogroup
        disabling grouping of $equiv cells by output wire
```

**Note:**
Help text automatically generated from `passes/equiv/equiv_simple.cc:425`

#### equiv_status - print status of equivalent checking module (p.591)

`yosys> help equiv_status`

```
equiv_status [options] [selection]
This command prints status information for all selected $equiv cells.
    -assert
        produce an error if any unproven $equiv cell is found
```

**Note:**
Help text automatically generated from `passes/equiv/equiv_status.cc:26`

#### equiv_struct - structural equivalence checking (p.591)

`yosys> help equiv_struct`

```
equiv_struct [options] [selection]
This command adds additional $equiv cells based on the assumption that the
gold and gate circuit are structurally equivalent. Note that this can introduce
bad $equiv cells in cases where the netlists are not structurally equivalent,
for example when analyzing circuits with cells with commutative inputs. This
command will also de-duplicate gates.
    -fwd
        by default this command performans forward sweeps until
        nothing can
        be merged by forwards sweeps, then backward sweeps
        until forward
        sweeps are effective again. with this option set only
        forward sweeps
        are performed.
    -fwonly <cell_type>
        add the specified cell type to the list of cell types
        that are only
        merged in forward sweeps and never in backward sweeps.
        $equiv is in
        this list automatically.
    -icells
        by default, the internal RTL and gate cell types are
        ignored. add
        this option to also process those cell types with this
        command.
    -maxiter <N>
        maximum number of iterations to run before aborting
```

**Note:**
Help text automatically generated from `passes/equiv/equiv_struct.cc:283`

#### Simulating circuits (p.592)


#### eval - evaluate the circuit given an input (p.592)

`yosys> help eval`

```
eval [options] [selection]
This command evaluates the value of a signal given the value of all required
inputs.
    -set <signal> <value>
        set the specified signal to the specified value.
    -set-undef
        set all unspecified source signals to undef (x)
    -table <signal>
        create a truth table using the specified input signals
    -show <signal>
        show the value for the specified signal. if no -show
        option is passed
        then all output ports of the current module are used.
```

**Note:**
Help text automatically generated from `passes/sat/eval.cc:366`

#### fst2tb - generate testbench out of fst file (p.592)

`yosys> help fst2tb`

```
fst2tb [options] [top-level]
This command generates testbench for the circuit using the given top-level
module and simulus signal from FST file
    -tb <name>
        generated testbench name.
        files <name>.v and <name>.txt are created as result.
    -r <filename>
        read simulation FST file
    -clock <portname>
        name of top-level clock input
    -clockn <portname>
        name of top-level clock input (inverse polarity)
    -scope <name>
        scope of simulation top model
    -start <time>
        start co-simulation in arbitary time (default 0)
    -stop <time>
        stop co-simulation in arbitary time (default END)
    -n <integer>
        number of clock cycles to simulate (default: 20)
```

**Note:**
Help text automatically generated from `passes/sat/sim.cc:3042`

#### sim - simulate the circuit (p.593)

`yosys> help sim`

```
sim [options] [top-level]
This command simulates the circuit using the given top-level module.
    -vcd <filename>
        write the simulation results to the given VCD file
    -fst <filename>
        write the simulation results to the given FST file
    -aiw <filename>
        write the simulation results to an AIGER witness file
        (requires a *.aim file via -map)
    -hdlname
        use the hdlname attribute when writing simulation
        results
        (preserves hierarchy in a flattened design)
    -x
        ignore constant x outputs in simulation file.
    -date
        include date and full version info in output.
    -clock <portname>
        name of top-level clock input
    -clockn <portname>
        name of top-level clock input (inverse polarity)
    -multiclock
        mark that witness file is multiclock.
    -reset <portname>
        name of top-level reset input (active high)
    -resetn <portname>
        name of top-level inverted reset input (active low)
    -rstlen <integer>
        number of cycles reset should stay active (default: 1)
    -zinit
        zero-initialize all uninitialized regs and memories
    -timescale <string>
        include the specified timescale declaration in the vcd
    -n <integer>
        number of clock cycles to simulate (default: 20)
    -noinitstate
        do not activate $initstate cells during the first cycle
    -a
        use all nets in VCD/FST operations, not just those with
        public names
    -w
        writeback mode: use final simulation state as new init
        state
    -r <filename>
        read simulation or formal results file
        File formats supported: FST, VCD, AIW, WIT and .yw
        Yosys witness (.yw) replay is preferred when possible.
        VCD support requires vcd2fst external tool to be present
    -no-undriven-check
        skip undriven-signal checks for FST/VCD replay (can be
        expensive for large designs)
    -undriven-warn
        downgrade undriven-signal replay errors to warnings
    -width <integer>
        cycle width in generated simulation output (must be
        divisible by 2).
    -append <integer>
        number of extra clock cycles to simulate for a Yosys
        witness input
    -summary <filename>
        write a JSON summary to the given file
    -map <filename>
        read file with port and latch symbols, needed for AIGER
        witness input
    -scope <name>
        scope of simulation top model
    -at <time>
        sets start and stop time
    -start <time>
        start co-simulation in arbitary time (default 0)
    -stop <time>
        stop co-simulation in arbitary time (default END)
    -sim
        simulation with stimulus from FST (default)
    -sim-cmp
        co-simulation expect exact match
    -sim-gold
        co-simulation, x in simulation can match any value in
        FST
    -sim-gate
        co-simulation, x in FST can match any value in
        simulation
    -assert
        fail the simulation command if, in the course of
        simulating,
        any of the asserts in the design fail
    -fst-noinit
        do not initialize latches and memories from an input
        FST or VCD file
        (use the initial defined by the design instead)
    -q
        disable per-cycle/sample log message
    -d
        enable debug output
```

**Note:**
Help text automatically generated from `passes/sat/sim.cc:2681`

#### Design status (p.595)


#### cd - a shortcut for ‘select -module <name>’ (p.595)

`yosys> help cd`

```
cd <modname>
This is just a shortcut for 'select -module <modname>'.
cd <cellname>
When no module with the specified name is found, but there is a cell
with the specified name in the current module, then this is equivalent
to 'cd <celltype>'.
cd ..
Remove trailing substrings that start with '.' in current module name until
the name of a module in the current design is generated, then switch to that
module. Otherwise clear the current selection.
cd
This is just a shortcut for 'select -clear'.
```

**Note:**
Help text automatically generated from `passes/cmds/select.cc:1679`

#### check - check for obvious problems in the design (p.596)

`yosys> help check`

```
check [options] [selection]
This pass identifies the following problems in the current design:
  - combinatorial loops
  - two or more conflicting drivers for one wire
  - used wires that do not have a driver
  - cells of an internal ($-prefixed) type that is neither a known cell type
    nor a module in the design
Options:
    -noinit
        also check for wires which have the 'init' attribute set
    -initdrv
        also check for wires that have the 'init' attribute set
        and are not
        driven by an FF cell type
    -mapped
        also check for internal cells that have not been mapped
        to cells of the
        target architecture
    -nolatches
        also check for latch cells ($dlatch, $adlatch,
        $dlatchsr and their
        $_DLATCH_*/$_DLATCHSR_* mappings) remaining in the
        design. Use this
        before techmapping in flows that must not emit latches.
        Cells marked
        with the 'always_latch' attribute are not reported.
    -latchonly
        check only for latch cells (as listed under -nolatches),
        skipping all
        other checks.
    -allow-tbuf
        modify the -mapped behavior to still allow $_TBUF_ cells
    -assert
        produce a runtime error if any problems are found in
        the current design
    -force-detailed-loop-check
        for the detection of combinatorial loops, use a
        detailed connectivity
```

```
model for all internal cells for which it is available.
This disables
falling back to a simpler overapproximating model for
those cells for
which the detailed model is expected costly.
```

**Note:**
Help text automatically generated from `passes/cmds/check.cc:32`

#### check_mem - check for obvious memory problems in the design (p.597)

`yosys> help check_mem`

```
check_mem [selection]
```

This pass identifies the following problems in the current design: addressing invalid memory.
`-non-const` also check non-const address signals (may produce false-positives)
`-assert` produce a runtime error if any problems are found in the current
design
**Note:**
Help text automatically generated from `passes/cmds/check.cc:515`

#### debug - run command with debug log messages enabled (p.597)

`yosys> help debug`

```
debug cmd
Execute the specified command with debug log messages enabled
    debug -on
    debug -off
Enable or disable debug log messages globally
```

**Note:**
Help text automatically generated from `passes/cmds/trace.cc:104`

#### edgetypes - list all types of edges in selection (p.597)

`yosys> help edgetypes`

```
edgetypes [options] [selection]
This command lists all unique types of 'edges' found in the selection. An 'edge'
is a 4-tuple of source and sink cell type and port name.
```

**Note:**
Help text automatically generated from `passes/cmds/edgetypes.cc:28`

#### exec - execute commands in the operating system shell (p.598)

`yosys> help exec`

```
exec [options] -- [command]
Execute a command in the operating system shell. All supplied arguments are
concatenated and passed as a command to popen(3). Whitespace is not guaranteed
to be preserved, even if quoted. stdin and stderr are not connected, while
stdout is logged unless the "-q" option is specified.
    -q
        Suppress stdout and stderr from subprocess
    -expect-return <int>
        Generate an error if popen() does not return specified
        value.
        May only be specified once; the final specified value
        is controlling
        if specified multiple times.
    -expect-stdout <regex>
        Generate an error if the specified regex does not match
        any line
        in subprocess's stdout. May be specified multiple
        times.
    -not-expect-stdout
        Generate an error if the specified regex matches any <regex>
        line
        in subprocess's stdout. May be specified multiple
        times.
        Example: exec -q -expect-return 0 -- echo "bananapie" |
        grep "nana"
```

**Note:**
Help text automatically generated from `passes/cmds/exec.cc:41`

#### log - print text and log files (p.599)

`yosys> help log`

```
log [options] string
log [ -push | -pop ]
Print the given string to the screen and/or the log file. This is useful for TCL
scripts, because the TCL command "puts" only goes to stdout but not to
logfiles.
    -stdout
        Print the output to stdout too. This is useful when all
        Yosys is
        executed with a script and the -q (quiet operation)
        argument to notify
        the user.
    -stderr
        Print the output to stderr too.
    -nolog
        Don't use the internal log() command. Use either -
        stdout or -stderr,
        otherwise no output will be generated at all.
    -n
        do not append a newline
    -header
        log a pass header
    -push
        push a new level on the pass counter
    -pop
        pop from the pass counter
```

**Note:**
Help text automatically generated from `passes/cmds/logcmd.cc:28`

#### logger - set logger properties (p.599)

`yosys> help logger`

```
logger [options]
This command sets global logger properties, also available using command line
options.
    -[no] time
        enable/disable display of timestamp in log output.
    -warn regex
        print a warning for all log messages matching the regex.
    -nowarn regex
        if a warning message matches the regex, it is printed
        as regular
        message instead.
    -werror regex
        if a warning message matches the regex, it is printed
        as error
        message instead and the tool terminates with a nonzero
        return code.
    -[no] debug
        globally enable/disable debug log messages.
    -experimental <feature>
        do not print warnings for the specified experimental
        feature
    -expect <type> <regex> <expected_count>
        expect log, warning or error to appear. matched errors
        will terminate
        with exit code 0.
        Types prefix-log, prefix-warning and prefix-error match
        the entire
        logged string, including filename if present.
    -expect-no-warnings
        gives error in case there is at least one warning that
        is not expected.
    -check-expected
        verifies that the patterns previously set up by -expect
        have actually
        been met, then clears the expected log list. If this
        is not called
        manually, the check will happen at yosys exit time
        instead.
```

**Note:**
Help text automatically generated from `passes/cmds/logger.cc:28`

#### ls - list modules or objects in modules (p.600)

`yosys> help ls`

```
ls [selection]
When no active module is selected, this prints a list of modules.
When an active module is selected, this prints a list of objects in the module.
```

**Note:**
Help text automatically generated from `passes/cmds/select.cc:1802`

#### ltp - print longest topological path (p.601)

`yosys> help ltp`

```
ltp [options] [selection]
This command prints the longest topological path in the design. (Only considers
paths within a single module, so the design must be flattened.)
    -noff
        automatically exclude FF cell types
    -select
        select the path elements instead of printing
```

**Note:**
Help text automatically generated from `passes/cmds/ltp.cc:174`

#### plugin - load and list loaded plugins (p.601)

`yosys> help plugin`

```
plugin [options]
Load and list loaded plugins.
    -i <plugin_filename>
        Load (install) the specified plugin.
    -a <alias_name>
        Register the specified alias name for the loaded plugin
    -l
        List loaded plugins
```

**Note:**
Help text automatically generated from `passes/cmds/plugin.cc:149`

#### portarcs - derive port arcs for propagation delay (p.601)

`yosys> help portarcs`

```
portarcs [options] [selection]
This command characterizes the combinational content of selected modules and
derives timing arcs going from module inputs to module outputs representing the
propagation delay of the module.
    -draw
        plot the computed delay table to the terminal
    -icells
        assign unit delay to gates from the internal Yosys cell
        library
    -write
        write the computed arcs back into the module as
        $specify2 instances
```

**Note:**
Help text automatically generated from `passes/cmds/portarcs.cc:41`

#### portlist - list (top-level) ports (p.602)

`yosys> help portlist`

```
portlist [options] [selection]
This command lists all module ports found in the selected modules.
If no selection is provided then it lists the ports on the top module.
    -m
        print verilog blackbox module definitions instead of
        port lists
```

**Note:**
Help text automatically generated from `passes/cmds/portlist.cc:28`

#### printattrs - print attributes of selected objects (p.602)

`yosys> help printattrs`

```
printattrs [selection]
Print all attributes of the selected objects.
```

**Note:**
Help text automatically generated from `passes/cmds/printattrs.cc:27`

#### scc - detect strongly connected components (logic loops) (p.602)

`yosys> help scc`

```
scc [options] [selection]
This command identifies strongly connected components (aka logic loops) in the
design.
    -expect <num>
        expect to find exactly <num> SCCs. A different number
        of SCCs will
        produce an error.
    -max_depth <num>
        limit to loops not longer than the specified number of
        cells. This
        can e.g. be useful in identifying small local loops in
        a module that
        implements one large SCC.
    -nofeedback
        do not count cells that have their output fed back into
        one of their
        inputs as single-cell scc.
    -all_cell_types
        Usually this command only considers internal non-memory
        cells. With
        this option set, all cells are considered. For unknown
        cells all ports
        are assumed to be bidirectional 'inout' ports.
    -set_attr <name> <value>
        set the specified attribute on all cells that are part
        of a logic
        loop. the special token {} in the value is replaced
        with a unique
        identifier for the logic loop.
    -select
        replace the current selection with a selection of all
        cells and wires
        that are part of a found logic loop
    -specify
        examine specify rules to detect logic loops in whitebox/
        blackbox cells
```

**Note:**
Help text automatically generated from `passes/cmds/scc.cc:252`

#### scratchpad - get/set values in the scratchpad (p.603)

`yosys> help scratchpad`

```
scratchpad [options]
This pass allows reading and modifying values from the scratchpad of the current
design. Options:
    -get <identifier>
        print the value saved in the scratchpad under the given
        identifier.
    -set <identifier> <value>
        save the given value in the scratchpad under the given
        identifier.
    -unset <identifier>
        remove the entry for the given identifier from the
        scratchpad.
    -copy <identifier_from> <identifier_to>
        copy the value of the first identifier to the second
        identifier.
    -assert <identifier> <value>
        assert that the entry for the given identifier is set
        to the given
        value.
    -assert-set <identifier>
        assert that the entry for the given identifier exists.
    -assert-unset <identifier>
        assert that the entry for the given identifier does not
        exist.
The identifier may not contain whitespace. By convention, it is usually prefixed
by the name of the pass that uses it, e.g. 'opt.did_something'. If the value
contains whitespace, it must be enclosed in double quotes.
```

**Note:**
Help text automatically generated from `passes/cmds/scratchpad.cc:28`

#### select - modify and view the list of selected objects (p.604)

`yosys> help select`

```
select [ -add | -del | -set <name> ] {-read <filename> | <selection>}
select [ -unset <name> ]
select [ <assert_option> ] {-read <filename> | <selection>}
select [ -list | -list-mod | -write <filename> | -count | -clear ]
select -module <modname>
Most commands use the list of currently selected objects to determine which part
of the design to operate on. This command can be used to modify and view this
list of selected objects.
Note that many commands support an optional [selection] argument that can be
used to override the global selection for the command. The syntax of this
optional argument is identical to the syntax of the <selection> argument
described here.
    -add, -del
        add or remove the given objects to the current
        selection.
        without this options the current selection is replaced.
    -set <name>
        do not modify the current selection. instead save the
        new selection
        under the given name (see @<name> below). to save the
        current selection,
        use "select -set <name> %"
    -unset <name>
        do not modify the current selection. instead remove a
        previously saved
        selection under the given name (see @<name> below).
    -assert-none
        do not modify the current selection. instead assert
        that the given
        selection is empty. i.e. produce an error if any object
        or module
        matching the selection is found.
    -assert-any
        do not modify the current selection. instead assert
        that the given
        selection is non-empty. i.e. produce an error if no
        object or module
        matching the selection is found.
    -assert-mod-count
        do not modify the current selection. instead assert N
        that the given
        selection contains exactly N modules (partially or
        fully selected).
    -assert-count N
        do not modify the current selection. instead assert
        that the given
        selection contains exactly N objects.
    -assert-max N
        do not modify the current selection. instead assert
        that the given
        selection contains less than or exactly N objects.
    -assert-min N
        do not modify the current selection. instead assert
        that the given
        selection contains at least N objects.
    -list
        list all objects in the current selection
    -write <filename>
        like -list but write the output to the specified file
    -read <filename>
        read the specified file (written by -write)
    -count
        count all objects in the current selection
    -clear
        clear the current selection. this effectively selects
        the whole
        design. it also resets the selected module (see -
        module). use the
        command 'select *' to select everything but stay in the
        current module.
    -none
        create an empty selection. the current module is
        unchanged.
    -module <modname>
        limit the current scope to the specified module.
        the difference between this and simply selecting the
        module
        is that all object names are interpreted relative to
        this
        module after this command until the selection is
        cleared again.
When this command is called without an argument, the current selection
is displayed in a compact form (i.e. only the module name when a whole module
is selected).
The <selection> argument itself is a series of commands for a simple stack
machine. Each element on the stack represents a set of selected objects.
After this commands have been executed, the union of all remaining sets
on the stack is computed and used as selection for the command.
Pushing (selecting) object when not in -module mode:
    <mod_pattern>
        select the specified module(s)
    <mod_pattern>/<obj_pattern>
        select the specified object(s) from the module(s)
Pushing (selecting) object when in -module mode:
    <obj_pattern>
        select the specified object(s) from the current module
By default, patterns will not match black/white-box modules or their
contents. To include such objects, prefix the pattern with '='.
A <mod_pattern> can be a module name, wildcard expression (*, ?, [..])
matching module names, or one of the following:
    A:<pattern>, A:<pattern>=<pattern>
        all modules with an attribute matching the given pattern
        in addition to = also <, <=, >=, and > are supported
```

```
    N:<pattern>
        all modules with a name matching the given pattern
        (i.e. 'N:' is optional as it is the default matching rule)
An <obj_pattern> can be an object name, wildcard expression, or one of
the following:
    w:<pattern>
        all wires with a name matching the given wildcard pattern
    i:<pattern>, o:<pattern>, x:<pattern>
        all inputs (i:), outputs (o:) or any ports (x:) with matching names
    s:<size>, s:<min>:<max>
        all wires with a matching width
    m:<pattern>
        all memories with a name matching the given pattern
    c:<pattern>
        all cells with a name matching the given pattern
    t:<pattern>
        all cells with a type matching the given pattern
    t:@<name>
        all cells with a type matching a module in the saved selection <name>
    p:<pattern>
        all processes with a name matching the given pattern
    a:<pattern>
        all objects with an attribute name matching the given pattern
    a:<pattern>=<pattern>
        all objects with a matching attribute name-value-pair.
        in addition to = also <, <=, >=, and > are supported
    r:<pattern>, r:<pattern>=<pattern>
        cells with matching parameters. also with <, <=, >= and >.
    n:<pattern>
        all objects with a name matching the given pattern
        (i.e. 'n:' is optional as it is the default matching rule)
    @<name>
        push the selection saved prior with 'select -set <name> ...'
The following actions can be performed on the top sets on the stack:
    %
```

```
    push a copy of the current selection to the stack
%%
    replace the stack with a union of all elements on it
%n
    replace top set with its invert
%u
    replace the two top sets on the stack with their union
%i
    replace the two top sets on the stack with their intersection
%d
    pop the top set from the stack and subtract it from the new top
%D
    like %d but swap the roles of two top sets on the stack
%c
    create a copy of the top set from the stack and push it
%x[<num1>|*][.<num2>][:<rule>[:<rule>..]]
    expand top set <num1> num times according to the specified rules.
    (i.e. select all cells connected to selected wires and select all
    wires connected to selected cells) The rules specify which cell
    ports to use for this. the syntax for a rule is a '-' for exclusion
    and a '+' for inclusion, followed by an optional comma separated
    list of cell types followed by an optional comma separated list of
    cell ports in square brackets. a rule can also be just a cell or wire
    name that limits the expansion (is included but does not go beyond).
    select at most <num2> objects. a warning message is printed when this
    limit is reached. When '*' is used instead of <num1> then the process
    is repeated until no further object are selected.
%ci[<num1>|*][.<num2>][:<rule>[:<rule>..]]
%co[<num1>|*][.<num2>][:<rule>[:<rule>..]]
    similar to %x, but only select input (%ci) or output cones (%co)
%xe[...] %cie[...] %coe
    like %x, %ci, and %co but only consider combinatorial cells
%a
    expand top set by selecting all wires that are (at least in part)
    aliases for selected wires.
%s
    expand top set by adding all modules that implement cells in selected
    modules
%m
```

```
        expand top set by selecting all modules that contain selected objects
    %M
        select modules that implement selected cells
    %C
        select cells that implement selected modules
    %R[<num>]
        select <num> random objects from top selection (default 1)
Example: the following command selects all wires that are connected to a
'GATE' input of a 'SWITCH' cell:
    select */t:SWITCH %x:+[GATE] */t:SWITCH %d
```

**Note:**
Help text automatically generated from `passes/cmds/select.cc:1091`

#### setenv - set an environment variable (p.609)

`yosys> help setenv`

```
setenv name value
Set the given environment variable on the current process. Values containing
whitespace must be passed in double quotes (").
```

**Note:**
Help text automatically generated from `passes/cmds/setenv.cc:26`

#### show - generate schematics using graphviz (p.609)

`yosys> help show`

```
show [options] [selection]
Create a graphviz DOT file for the selected part of the design and compile it
to a graphics file (usually SVG or PostScript).
    -viewer <viewer>
        Run the specified command with the graphics file as
        parameter.
        On Windows, this pauses yosys until the viewer exits.
        Use "-viewer none" to not run any command.
    -format <format>
        Generate a graphics file in the specified format. Use
        'dot' to just
        generate a .dot file, or other <format> strings such as
        'svg' or 'ps'
        to generate files in other formats (this calls the 'dot
        ' command).
    -pack [col | row <count>
        Pack modules into one graph. Requires the Graphviz tools]
        'dot', 'gvpack', and 'neato'. Allows multiple modules
        in output.
        By default, arrange modules in an automatically sized
        grid.
        Use col <count> for <count> columns or row <count> for
        <count> rows.
        The count must be positive.
    -lib <verilog_or_rtlil_file>
        Use the specified library file for determining whether
        cell ports are
        inputs or outputs. This option can be used multiple
        times to specify
        more than one library.
        note: in most cases it is better to load the library
        before calling
        show with 'read_verilog -lib <filename>'. it is also
        possible to
        load liberty files with 'read_liberty -lib <filename>'.
    -prefix <prefix>
        generate <prefix>.* instead of ~/.yosys_show.*
    -color <color> <object>
        assign the specified color to the specified object. The
        object can be
        a single selection wildcard expressions or a saved set
        of objects in
        the @<name> syntax (see "help select" for details).
    -label <text> <object>
        assign the specified label text to the specified object.
        The object can
        be a single selection wildcard expressions or a saved
        set of objects in
        the @<name> syntax (see "help select" for details).
    -colors <seed>
        Randomly assign colors to the wires. The integer
        argument is the seed
        for the random number generator. Change the seed value
        if the colored
        graph still is ambiguous. A seed of zero deactivates
        the coloring.
    -colorattr <attribute_name>
        Use the specified attribute to assign colors. A unique
        color is
```

```
        assigned to each unique value of this attribute.
    -wireshape <graphviz_shape>
        Use the specified shape for wire nodes. E.g. plaintext.
    -width
        annotate buses with a label indicating the width of the
        bus.
    -signed
        mark ports (A, B) that are declared as signed (using
        the [AB]_SIGNED
        cell parameter) with an asterisk next to the port name.
    -stretch
        stretch the graph so all inputs are on the left side
        and all outputs
        (including inout ports) are on the right side.
    -pause
        wait for the user to press enter to before returning
    -enum
        enumerate objects with internal ($-prefixed) names
    -long
        do not abbreviate objects with internal ($-prefixed)
        names
    -notitle
        do not add the module name as graph title to the dot
        file
    -nobg
        don't run viewer in the background, IE wait for the
        viewer tool to
        exit before returning
    -href
        adds href attribute to all items representing cells and
        wires, using
        src attribute of origin
When no <format> is specified, 'dot' is used. When no <format> and <viewer> is
specified, 'xdot' is used to display the schematic (POSIX systems only).
The generated output files are '~/.yosys_show.dot' and '~/.yosys_show.<format>',
unless another prefix is specified using -prefix <prefix>.
Yosys on Windows and YosysJS use different defaults: The output is written
to 'show.dot' in the current directory and new viewer is launched each time
the 'show' command is executed.
```

**Note:**
Help text automatically generated from `passes/cmds/show.cc:683`

#### sta - perform static timing analysis (p.612)

`yosys> help sta`

```
sta [options] [selection]
This command performs static timing analysis on the design. (Only considers
paths within a single module, so the design must be flattened.)
```

**Note:**
Help text automatically generated from `passes/cmds/sta.cc:278`

#### stat - print some statistics (p.612)

`yosys> help stat`

```
stat [options] [selection]
Print some statistics (number of objects) on the selected portion of the
design.
Extracts the area of cells from a liberty file, if provided.
    -top <module>
        print design hierarchy with this module as top. if the
        design is fully
        selected and a module has the 'top' attribute set, this
        module is used
        default value for this option.
    -liberty <liberty_file>
        use cell area information from the provided liberty file
    -tech <technology>
        print area estimate for the specified technology.
        Currently supported
        values for <technology>: xilinx, analogdevices, cmos
    -width
        annotate internal cell types with their word width.
        e.g. $add_8 for an 8 bit wide $add cell.
    -json
        output the statistics in a machine-readable JSON format.
        this is output to the console; use "tee" to output to a
        file.
    -hierarchy
        print hierarchical statistics, i.e. The area and number
        of cells include submodules.
        this changes the format of the json output.
```

**Note:**
Help text automatically generated from `passes/cmds/stat.cc:898`

#### tee - redirect command output to file (p.613)

`yosys> help tee`

```
tee [-q] [-o logfile|-a logfile] cmd
Execute the specified command, optionally writing the commands output to the
specified logfile(s).
    -q
        Do not print output to the normal destination (console
        and/or log file).
    -o logfile
        Write output to this file, truncate if exists.
    -a logfile
        Write output to this file, append if exists.
    -s scratchpad
        Write output to this scratchpad value, truncate if it
        exists.
        +INT, -INT
        Add/subtract INT from the -v setting for this command.
```

**Note:**
Help text automatically generated from `passes/cmds/tee.cc:28`

#### torder - print cells in topological order (p.613)

`yosys> help torder`

```
torder [options] [selection]
This command prints the selected cells in topological order.
    -stop <cell_type> <cell_port>
        do not use the specified cell port in topological
        sorting
    -noautostop
        by default Q outputs of internal FF cells and memory
        read port outputs
        are not used in topological sorting. this option
        deactivates that.
```

**Note:**
Help text automatically generated from `passes/cmds/torder.cc:30`

#### trace - redirect command output to file (p.614)

`yosys> help trace`

```
trace cmd
Execute the specified command, logging all changes the command performs on
the design in real time.
```

**Note:**
Help text automatically generated from `passes/cmds/trace.cc:63`

#### viz - visualize data flow graph (p.614)

`yosys> help viz`

```
viz [options] [selection]
Create a graphviz DOT file for the selected part of the design, showing the
relationships between the selected wires, and compile it to a graphics
file (usually SVG or PostScript).
    -viewer <viewer>
        Run the specified command with the graphics file as
        parameter.
        On Windows, this pauses yosys until the viewer exits.
    -format <format>
        Generate a graphics file in the specified format. Use
        'dot' to just
        generate a .dot file, or other <format> strings such as
        'svg' or 'ps'
        to generate files in other formats (this calls the 'dot
        ' command).
    -prefix <prefix>
        generate <prefix>.* instead of ~/.yosys_viz.*
    -pause
        wait for the user to press enter to before returning
    -nobg
        don't run viewer in the background, IE wait for the
        viewer tool to
        exit before returning
    -set-vg-attr
        set their group index as 'vg' attribute on cells and
        wires
    -g <selection>
        manually define a group of terminal signals. this group
        is not being
        merged with other terminal groups.
    -u <selection>
        manually define a unique group for each wire in the
        selection.
    -x <selection>
        manually exclude wires from being considered. (usually
        this is
        used for global signals, such as reset.)
    -s <selection>
        like -g, but mark group as 'special', changing the
        algorithm to
        preserve as much info about this groups connectivity as
        possible.
    -G <selection_expr>
        .
    -U <selection_expr>
        .
    -X <selection_expr>
        .
    -S <selection_expr>
        like -u, -g, -x, and -s, but parse all arguments up to.
        a terminating .
        as a single select expression. (see 'help select' for
        details)
    -0, -1, -2, -3,
        -4 select effort level. each level corresponds to an, -5, -6, -7, -8, -9
        incresingly more
        aggressive sequence of strategies for merging nodes of
        the data flow
        graph. (default: 9)
When no <format> is specified, 'dot' is used. When no <format> and <viewer> is
specified, 'xdot' is used to display the schematic (POSIX systems only).
The generated output files are '~/.yosys_viz.dot' and '~/.yosys_viz.<format>',
unless another prefix is specified using -prefix <prefix>.
Yosys on Windows and YosysJS use different defaults: The output is written
to 'show.dot' in the current directory and new viewer is launched each time
the 'show' command is executed.
```

**Note:**
Help text automatically generated from `passes/cmds/viz.cc:820`

#### write_file - write a text to a file (p.615)

`yosys> help write_file`

```
write_file [options] output_file [input_file]
Write the text from the input file to the output file.
```

