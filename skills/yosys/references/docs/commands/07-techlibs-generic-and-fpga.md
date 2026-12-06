# Chapter 10.1.7: Generic & FPGA Technology Library Commands

## Section Contents

  - [10.1.7 Technology libraries (p.616)](#1017-technology-libraries-p616)
    - [Generic (p.616)](#generic-p616)
    - [Achronix (p.622)](#achronix-p622)
    - [Analog Devices (p.623)](#analog-devices-p623)
    - [Anlogic (p.626)](#anlogic-p626)
    - [eASIC (p.629)](#easic-p629)
    - [Efinix (p.630)](#efinix-p630)
    - [FABulous (p.633)](#fabulous-p633)
    - [Gatemate (p.636)](#gatemate-p636)
    - [Gowin (p.640)](#gowin-p640)
    - [iCE40 (p.643)](#ice40-p643)
    - [Intel (MAX10, Cyclone IV) (p.648)](#intel-max10-cyclone-iv-p648)
    - [Intel ALM (Cyclone V, Arria V, Cyclone 10 GX) (p.651)](#intel-alm-cyclone-v-arria-v-cyclone-10-gx-p651)
    - [Lattice (p.653)](#lattice-p653)
    - [Microchip (p.658)](#microchip-p658)
    - [Microchip - SmartFusion2/IGLOO2 (p.662)](#microchip---smartfusion2igloo2-p662)
    - [NanoXplore (p.664)](#nanoxplore-p664)
    - [QuickLogic (p.668)](#quicklogic-p668)
    - [Xilinx (p.673)](#xilinx-p673)
  - [10.1.8 Internal commands for developers (p.678)](#1018-internal-commands-for-developers-p678)
    - [example_dt - drivertools example (p.678)](#example_dt---drivertools-example-p678)

---

```
    -a
        Append to output file (instead of overwriting)
Inside a script the input file can also can a here-document:
    write_file hello.txt <<EOT
    Hello World!
    EOT
```

**Note:**
Help text automatically generated from `passes/cmds/write_file.cc:28`

### 10.1.7 Technology libraries (p.616)

Listed in alphabetical order.

#### Generic (p.616)


#### opensta - run OpenSTA (p.616)

`yosys> help opensta`

```
opensta [options]
Expand SDC file with OpenSTA.
Internal command like abc. Requires a well-formed design.
For general SDC expansion with OpenSTA, use the sdc_expand command.
    -exe <command>
        use <command> to run OpenSTA instead of "sta"
    -sdc-in <filename>
        expand SDC input file <filename>
    -sdc-out <filename>
        expand SDC file to output file <filename>
     -nocleanup
```

**Note:**
Help text automatically generated from `techlibs/common/opensta.cc:11`

#### prep - generic synthesis script (p.616)

`yosys> help prep`

```
prep [options]
This command runs a conservative RTL synthesis. A typical application for this
is the preparation stage of a verification flow. This command does not operate
on partly selected designs.
    -top <module>
        use the specified module as top module (default='top')
    -auto-top
        automatically determine the top of the design hierarchy
    -flatten
        flatten the design before synthesis. this will pass '-
        auto-top' to
        'hierarchy' if no top module is specified.
    -ifx
        passed to 'proc'. uses verilog simulation behavior for
        verilog if/case
        undef handling. this also prevents 'wreduce' from being
        run.
    -memx
        simulate verilog simulation behavior for out-of-bounds
        memory accesses
        using the 'memory_memx' pass.
    -nomem
        do not run any of the memory_* passes
    -rdff
        call 'memory_dff'. This enables merging of FFs into
        memory read ports.
    -nokeepdc
        do not call opt_* with -keepdc
    -barriers
        add optimization barriers to all public wires to
        preserve their structure
        (experimental).
        this limits the optimizations that can be applied to
        the design to only
        those involving private wires.
    -formal [multiclock] [memmap]
        preserve formal semantics before performing other
        optimizations;
        replaces undefined bits and undriven signals with
        anyseq sources
        for formal verification. run 'async2sync' by default, or
        'clk2fflogic' when multiclock is specified.
        memmap runs 'memory_map -formal', memories are not
        mapped by default.
    -run <from_label>
        [only run the commands between the labels (see below).: <to_label>]
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
```

The following commands are executed by this synthesis command:
```
begin:
    hierarchy -check
        [-top <top> | -auto-top]
```

```
    optbarriers (if -barriers)
    proc [-ifx]
formal: (if -formal)
    setundef -undriven -anyseq
        a: anyseq
    setundef -undriven -anyconst
        a: anyconst
    setundef -undriven -allseq
        a: allseq
    setundef -undriven -allconst
        a: allconst
    peepopt -formalclk
    check
    setundef -undriven -anyseq
    check -assert
    memory_nordff
    async2sync (if -formal without multiclock)
    clk2fflogic -nopeepopt -nolower
        (if -formal multiclock)
    chformal -lower
    memory_map -formal
        (if -formal memmap)
    formalff -setundef -ff2anyinit -hierarchy
coarse:
    check
    flatten [-barriers
        ] (if -flatten)
    future
    opt_expr -keepdc
    check
    opt_clean
    opt -noff -keepdc
    wreduce -keepdc [
        -memx]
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

**Note:**
Help text automatically generated from `techlibs/common/prep.cc:30`

#### sdc_expand - expand SDC design with opensta (p.618)

`yosys> help sdc_expand`

```
sdc_expand [options]
Expand SDC file with opensta based on arbitrary current design.
Changes the design but only temporarily.
    -exe <command>
        use <command> to run OpenSTA instead of "sta"
    -sdc-in <filename>
        expand SDC file <filename>
    -nocleanup
        The following commands are executed by this synthesis
        command:
        design -save pre_expand
        proc
        memory
        write_verilog -norename -noexpr -attr2comment -
        defparam <tmp_dir>/elaborated.v
        read_verilog -setattr whitebox -defer -DSIMLIB_
        NOCHECKS +/simlib.v
        proc
        hierarchy -auto-top
        chtype -publish_icells
        icell_liberty <tmp_dir>/yosys.lib
        opensta -sdc-in <sdc-in> -sdc-out <sdc-out> -
        verilog <verilog> -liberty <tmp_dir>/yosys.lib -
        nocleanup
        design -load pre_expand
```

**Note:**
Help text automatically generated from `techlibs/common/sdc_expand.cc:10`

#### synth - generic synthesis script (p.619)

`yosys> help synth`

```
synth [options]
This command runs the default synthesis script. This command does not operate
on partly selected designs.
    -top <module>
        use the specified module as top module (default='top')
    -auto-top
        automatically determine the top of the design hierarchy
    -flatten
        flatten the design before synthesis. this will pass '-
        auto-top' to
        'hierarchy' if no top module is specified.
    -hieropt
        enable hierarchical optimization. this option is useful
        when `-flatten'
        is not used, or when selected modules are marked with
        'keep_hierarchy'
        to prevent their dissolution.
    -encfile <file>
        passed to 'fsm_recode' via 'fsm'
    -lut <k>
        perform synthesis for a k-LUT architecture.
    -nofsm
        do not run FSM optimization
    -noabc
        do not run abc (as if yosys was compiled without ABC
        support)
    -booth
        run the booth pass to map $mul to Booth encoded
        multipliers
    -arith_tree
        run the arith_tree pass to convert $add/$sub chains and
        $macc cells to
        carry-save adder trees.
    -noalumacc
        do not run 'alumacc' pass. i.e. keep arithmetic
        operators in
        their direct form ($add, $sub, etc.).
    -nordff
        passed to 'memory'. prohibits merging of FFs into
        memory read ports
    -latches < info | warn
        controls how the inference of a latch is reported.| error >
    -noshare
        do not run SAT-based resource sharing
    -run <from_label>
        [only run the commands between the labels (see below).: <to_label>]
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -no-rw-check
        marks all recognized read ports as "return don't-care
        value on
        read/write collision" (same result as setting the no_rw_
        check
        attribute on all memories).
    -extra-map filename
        source extra rules from the given file to complement
        the default
        mapping library in the `techmap` step. this option can
        be
        repeated.
    -relativeshare
        use paths relative to share directory for source
        locations
        where possible (experimental).
```

The following commands are executed by this synthesis command:
```
begin:
    hierarchy -check
        [-top <top> | -auto-top]
coarse:
    proc
    check
    flatten (if -flatten)
    opt_expr
    check
    opt_clean
    opt -nodffe -nosdff
    fsm (unless -nofsm)
    opt [-hier]
    wreduce
    peepopt
    opt_clean
    techmap -map +/cmp2lut.v
        -map +/cmp2lcu.v (if -lut)
    booth (if -booth)
    alumacc (unless -noalumacc)
    arith_tree (if -arith_tree)
    share (unless -noshare)
    opt [-hier]
    memory -nomap
    opt_clean
fine:
    opt -fast -full [
        -hier]
    memory_map
    opt -full
    techmap (unless -extra-map)
    techmap -map +/techmap.v
        -map <inject> (if -extra-map)
    techmap -map +/gate2lut.v
        (if -noabc and -lut)
    clean; opt_lut (if -noabc and -lut)
    opt -fast [-hier]
    abc (unless -noabc, unless -lut)
    abc -lut k (unless -noabc, if -lut)
    opt -fast
        (unless -noabc)
check:
    hierarchy -check
    stat
    check
```

**Note:**
Help text automatically generated from `techlibs/common/synth.cc:29`

#### Achronix (p.622)


#### synth_achronix - synthesis for Achronix Speedster22i FPGAs. (p.622)

`yosys> help synth_achronix`

```
synth_achronix [options]
This command runs synthesis for Achronix Speedster eFPGAs. This work is still
  experimental.
    -top <module>
        use the specified module as top module (default='top')
    -vout <file>
        write the design to the specified Verilog netlist file.
        writing of an
        output file is omitted if this parameter is not
        specified.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -noflatten
        do not flatten design before synthesis
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -sv -lib
        +/achronix/speedster22i/cells_sim.v
    hierarchy -check -top
        <top>
flatten: (unless -noflatten)
    proc
    check
    flatten
    tribuf -logic
    deminout
coarse:
    synth -run coarse
fine:
    opt -fast -mux_undef -undriven -fine -full
    memory_map
    opt -undriven -fine
    opt -fine
    techmap -map +/techmap.v
    opt -full
    clean -purge
    setundef -undriven -zero
    dfflegalize -cell
        $_DFF_P_ x
```

```
map_luts:
    abc9 -lut 4
    clean
map_cells:
    iopadmap -bits -outpad
        $__outpad I:O -inpad $__inpad O:I A: top
    techmap -map +/achronix/speedster22i/cells_map.v
    clean -purge
check:
    hierarchy -check
    stat
    check -noinit
    blackbox= A: whitebox
vout:
    write_verilog -nodec -attr2comment -defparam -renameprefix
        syn_ < file-name >
```

**Note:**
Help text automatically generated from `techlibs/achronix/synth_achronix.cc:29`

#### Analog Devices (p.623)


#### synth_analogdevices - synthesis for Analog Devices FPGAs (p.623)

`yosys> help synth_analogdevices`

```
synth_analogdevices [options]
This command runs synthesis for Analog Devices FPGAs. This command does not operate
  on
partly selected designs.
    -top <module>
        use the specified module as top module
    -tech <tech>
        run synthesis for the specified ADI technology process
        currently only affects the type of BRAM used.
        supported values:
        - t40lp (RBRAM)
        - t16ffc (RBRAM2, default)
    -edif <file>
        write the design to the specified edif file. writing of
        an output file
        is omitted if this parameter is not specified.
    -nobram
        do not use block RAM cells in output netlist
    -nolutram
        do not use distributed RAM cells in output netlist
    -nosrl
        do not use distributed SRL cells in output netlist
    -nocarry
        do not use XORCY/MUXCY/CARRY4 cells in output netlist
    -nowidelut
        do not use MUXF[7-8] resources to implement LUTs larger
        than native for
        the target
    -nodsp
        do not use DSP48*s to implement multipliers and
        associated logic
    -noiopad
        disable I/O buffer insertion (useful for hierarchical or
        out-of-context flows)
    -noclkbuf
        disable automatic clock buffer insertion
    -widemux <int>
        enable inference of hard multiplexer resources
        (MUXF[78]) for muxes at
        or above this number of inputs (minimum value 2,
        recommended value >= 5)
        default: 0 (no inference)
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -noflatten
        do not flatten design before synthesis
    -dff
        run 'abc9' with -dff option
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -lib -specify -DTIMING
        = 1 -D IS_T16FFC +/analogdevices/cells_sim.v
    hierarchy -check -auto-top
prepare:
    proc -latches error
    check
    flatten (with '-flatten')
    tribuf -logic
    deminout
    opt_expr
    check
    opt_clean
```

```
    opt -nodffe -nosdff
    fsm
    opt
    wreduce [-keepdc]
        (option for '-widemux')
    peepopt
    opt_clean
    muxpack ('-widemux' only)
    pmux2shiftx (skip if '-nosrl' and '-widemux=0')
    clean (skip if '-nosrl' and '-widemux=0')
map_dsp: (skip if '-nodsp')
    memory_dff
    alumacc -macc-only
    maccmap -unmap
    opt_clean
    techmap -map +/mul2dsp.v
        -map +/analogdevices/{family}_dsp_map.v { options }
    techmap -map +/mul2dsp.v
        -map +/analogdevices/dsp_map.v -D DSP_A_MAXWIDTH= 22 -D
    DSP_B_MAXWIDTH= 22 -D
        DSP_A_MAXWIDTH_PARTIAL= 18 -D DSP_A_MINWIDTH= 2 -D DSP_B_
    MINWIDTH= 2 -D DSP_Y_MINWIDTH
        = 9 -D DSP_SIGNEDONLY= 1 -D DSP_NAME= $__MUL22X22
    select a: mul2dsp
    setattr -unset mul2dsp
    opt_expr -fine
    wreduce
    select -clear
    xilinx_dsp -family
        <family>
    chtype -set $mul
        t: $__soft_mul
coarse:
    techmap -map +/cmp2lut.v
        -map +/cmp2lcu.v -D LUT_WIDTH= 6
    alumacc
    share
    opt
    memory -nomap
    opt_clean
map_memory:
    memory_libmap [. . .]
    techmap -map +/analogdevices/lutrams_map.v
    techmap -map +/analogdevices/brams_map.v
map_ffram:
    opt -fast -full
    memory_map
fine:
    simplemap t: $mux ('-widemux' only)
    muxcover < internal options > ('-widemux' only)
    opt -full
    xilinx_srl -variable -minlen
        3 (skip if '-nosrl')
    techmap -map +/techmap.v
        -D LUT_SIZE= 6 [-map +/analogdevices/mux_map.v] -map +/
  analogdevices/arith_map.v
    opt -fast
```

```
map_cells:
    iopadmap -bits -outpad
        OUTBUF I:O -inpad INBUF O:I A: top (skip if '-noiopad')
    techmap -map +/techmap.v
        -map +/analogdevices/cells_map.v
    clean
map_ffs:
    check -latchonly -assert
    dfflegalize -cell
        $_DFFE_ ? P ? P_ r -cell $_SDFFE_ ? P ? P_ r
    zinit -all w: * t:
        $_SDFFE_ * ('-dff' only)
    techmap -map +/analogdevices/ff_map.v
map_luts:
    opt_expr -mux_undef -noclkinv
    read_verilog -icells -lib -specify -DTIMING
        = 1 +/analogdevices/abc9_model.v
    abc9 -W 300
    clean
    xilinx_srl -fixed -minlen
        3 (skip if '-nosrl')
    techmap -map +/analogdevices/lut_map.v
        -map +/analogdevices/cells_map.v -D LUT_
  WIDTH= 6
    xilinx_dffopt
    opt_lut_ins -tech
        analogdevices
finalize:
    clean
check:
    hierarchy -check
    stat -tech analogdevices
    check -noinit
    blackbox= A: whitebox
edif:
    delete t: $assert t: $scopeinfo
    write_edif
```

**Note:**
Help text automatically generated from `techlibs/analogdevices/synth_analogdevices.cc:31`

#### Anlogic (p.626)


#### anlogic_eqn - Anlogic: Calculate equations for luts (p.626)

`yosys> help anlogic_eqn`

```
anlogic_eqn [selection]
Calculate equations for luts since bitstream generator depends on it.
```

**Note:**
Help text automatically generated from `techlibs/anlogic/anlogic_eqn.cc:27`

#### anlogic_fixcarry - Anlogic: fix carry chain (p.627)

`yosys> help anlogic_fixcarry`

```
anlogic_fixcarry [options] [selection]
Add Anlogic adders to fix carry chain if needed.
```

**Note:**
Help text automatically generated from `techlibs/anlogic/anlogic_fixcarry.cc:100`

#### synth_anlogic - synthesis for Anlogic FPGAs (p.627)

`yosys> help synth_anlogic`

```
synth_anlogic [options]
This command runs synthesis for Anlogic FPGAs.
    -top <module>
        use the specified module as top module
    -edif <file>
        write the design to the specified EDIF file. writing of
        an output file
        is omitted if this parameter is not specified.
    -json <file>
        write the design to the specified JSON file. writing of
        an output file
        is omitted if this parameter is not specified.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -noflatten
        do not flatten design before synthesis
    -nolutram
        do not use EG_LOGIC_DRAM16X4 cells in output netlist
    -nobram
        do not use EG_PHY_BRAM or EG_PHY_BRAM32K cells in
        output netlist
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -lib
        +/anlogic/cells_sim.v +/anlogic/eagle_bb.v
    hierarchy -check -top
        <top>
flatten: (unless -noflatten)
    proc
    check
    flatten
    tribuf -logic
    deminout
coarse:
    synth -run coarse
map_ram:
    memory_libmap -lib
        +/anlogic/lutrams.txt -lib +/anlogic/brams.txt [-no-auto-
    block ] [-no-auto-distributed
        ] (-no-auto-block if -nobram, -no-auto-distributed
  if -nolutram)
    techmap -map +/anlogic/lutrams_map.v
        -map +/anlogic/brams_map.v
map_ffram:
    opt -fast -mux_undef -undriven -fine
    memory_map
    opt -undriven -fine
map_gates:
    techmap -map +/techmap.v
        -map +/anlogic/arith_map.v
    opt -fast
map_ffs:
    dfflegalize -cell
        $_DFFE_P ? ? P_ r -cell $_SDFFE_P ? ? P_ r -cell $_DLATCH_N ? ? _ r
    techmap -D NO_LUT
        -map +/anlogic/cells_map.v
    opt_expr -mux_undef
    simplemap
map_luts:
    abc9 -lut 4: 6
    clean
map_cells:
    techmap -map +/anlogic/cells_map.v
    clean
map_anlogic:
    anlogic_fixcarry
    anlogic_eqn
check:
    hierarchy -check
    stat
    check -noinit
    blackbox= A: whitebox
```

```
edif:
    write_edif < file-name >
json:
    write_json < file-name >
```

**Note:**
Help text automatically generated from `techlibs/anlogic/synth_anlogic.cc:31`

#### eASIC (p.629)


#### synth_easic - synthesis for eASIC platform (p.629)

`yosys> help synth_easic`

```
synth_easic [options]
This command runs synthesis for eASIC platform.
    -top <module>
        use the specified module as top module
    -vlog <file>
        write the design to the specified structural Verilog
        file. writing of
        an output file is omitted if this parameter is not
        specified.
    -etools <path>
        set path to the eTools installation. (default=/opt/
        eTools)
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -noflatten
        do not flatten design before synthesis
    -retime
        run 'abc' with '-dff -D 1' options
```

The following commands are executed by this synthesis command:
```
begin:
    read_liberty -lib
        <etools_phys_clk_lib>
    read_liberty -lib
        <etools_logic_lut_lib>
    hierarchy -check -top
        <top>
```

```
flatten: (unless -noflatten)
    proc
    check
    flatten
coarse:
    synth -run coarse
fine:
    opt -fast -mux_undef -undriven -fine
    memory_map
    opt -undriven -fine
    techmap
    opt -fast
    abc -dff -D 1
        (only if -retime)
    opt_clean (only if -retime)
map:
    dfflibmap -liberty
        <etools_phys_clk_lib>
    abc -liberty <etools_logic_lut_lib>
    opt_clean
check:
    hierarchy -check
    stat
    check -noinit
    blackbox= A: whitebox
vlog:
    write_verilog -noexpr -attr2comment
        < file-name >
```

**Note:**
Help text automatically generated from `techlibs/easic/synth_easic.cc:30`

#### Efinix (p.630)


#### efinix_fixcarry - Efinix: fix carry chain (p.630)

`yosys> help efinix_fixcarry`

```
efinix_fixcarry [options] [selection]
Add Efinix adders to fix carry chain if needed.
```

**Note:**
Help text automatically generated from `techlibs/efinix/efinix_fixcarry.cc:92`

#### synth_efinix - synthesis for Efinix FPGAs (p.631)

`yosys> help synth_efinix`

```
synth_efinix [options]
This command runs synthesis for Efinix FPGAs.
    -top <module>
        use the specified module as top module
    -edif <file>
        write the design to the specified EDIF file. writing of
        an output file
        is omitted if this parameter is not specified.
    -json <file>
        write the design to the specified JSON file. writing of
        an output file
        is omitted if this parameter is not specified.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -noflatten
        do not flatten design before synthesis
    -nobram
        do not use EFX_RAM_5K cells in output netlist
    -latches < info | warn
        select the behaviour for latches that cannot be mapped | error >
        to a
        dedicated hardware primitive and are implemented using
        LUTs
        instead. 'error' (the default) aborts synthesis, 'warn'
        only
        prints a warning, and 'info' permits them with an info-
        level message.
        Latches explicitly requested with 'always_latch' are
        always permitted.
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -lib
        +/efinix/cells_sim.v
    hierarchy -check -top
        <top>
flatten: (unless -noflatten)
    proc -latches error
    check
    flatten
    tribuf -logic
    deminout
```

```
coarse:
    synth -run coarse
map_ram:
    memory_libmap -lib
        +/efinix/brams.txt [-no-auto-block] (-no-auto-block if -
  nobram)
    techmap -map +/efinix/brams_map.v
map_ffram:
    opt -fast -mux_undef -undriven -fine
    memory_map
    opt -undriven -fine
map_gates:
    techmap -map +/techmap.v
        -map +/efinix/arith_map.v
    opt -fast
map_ffs:
    dfflegalize -cell
        $_DFFE_ ? ? ? ? _ 0 -cell $_SDFFE_ ? ? ? ? _ 0 -cell $_SDFFCE_ ? ? ? ? _
  0 -cell $_DLATCH_ ? _ x
    check -latchonly -assert
        (only if -latches error, the default)
    techmap -D NO_LUT
        -map +/efinix/cells_map.v
    opt_expr -mux_undef
    simplemap
map_luts:
    abc9 -lut 4
    clean
map_cells:
    techmap -map +/efinix/cells_map.v
    clean
map_gbuf:
    clkbufmap -buf $__EFX_GBUF
        O:I
    techmap -map +/efinix/gbuf_map.v
    efinix_fixcarry
    clean
check:
    hierarchy -check
    stat
    check -noinit
    blackbox= A: whitebox
edif:
    write_edif < file-name >
json:
    write_json < file-name >
```

**Note:**
Help text automatically generated from `techlibs/efinix/synth_efinix.cc:32`

#### FABulous (p.633)


#### synth_fabulous - FABulous synthesis script (p.633)

`yosys> help synth_fabulous`

```
synth_fabulous [options]
This command runs synthesis for FPGA fabrics generated with FABulous. This command
  does not operate
on partly selected designs.
    -top <module>
        use the specified module as top module (default='top')
    -auto-top
        automatically determine the top of the design hierarchy
    -json <file>
        write the design to the specified JSON file. writing of
        an output file
        is omitted if this parameter is not specified.
    -lut <k>
        perform synthesis for a k-LUT architecture (default 4).
    -ff <cell_type_pattern> <init_values>
        convert FFs to cell types via dfflegalize (can be
        specified multiple times).
    -cells-map <cells_map>
        map luts to corresponding cells.
    -arith-map <arith_map>
        mapping file for arithmetic operations.
    -clkbuf-map <clkbuf_map>
        insert clock buffers using clkbufmap and map to the
        specified Verilog file.
    -multiplier-map
        <multiplier_map> <a_max> <b_max> <a_min> <b_min> <y_min> convert multiplications to multiplier primitives and
        map to the specified Verilog file.
    -extra-plib < primitive_library.v
        use the specified Verilog file for extra primitives >
        (can be specified multiple
        times).
    -extra-map < techmap.v
        use the specified Verilog file for extra techmap rules >
        (can be specified multiple
        times).
    -extra-mlibmap <
        memory_map.txt use the provided library convert memory into hardware >
        supported memory (can be specified
        multiple times).
    -nofsm
        do not run FSM optimization
    -noalumacc
        do not run 'alumacc' pass. i.e. keep arithmetic
        operators in
        their direct form ($add, $sub, etc.).
    -carry < none | ha >
        carry mapping style (none, half-adders, ...)
        default=none
    -noiopad
        disable I/O buffer insertion (useful for hierarchical or
        out-of-context flows).
    -noflatten
        do not flatten design after elaboration
    -nordff
        passed to 'memory'. prohibits merging of FFs into
        memory read ports
    -noshare
        do not run SAT-based resource sharing
    -run <from_label>
        [only run the commands between the labels (see below).: <to_label>]
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -no-rw-check
        marks all recognized read ports as "return don't-care
        value on
        read/write collision" (same result as setting the no_rw_
        check
        attribute on all memories).
    -latches < info | warn
        select the behaviour for latches that cannot be mapped | error >
        to a
        dedicated hardware primitive and are implemented using
        LUTs
        instead. 'error' (the default) aborts synthesis, 'warn'
        only
        prints a warning, and 'info' permits them with an info-
        level message.
        Latches explicitly requested with 'always_latch' are
        always permitted.
The following commands are executed by this synthesis command:
        read_verilog -icells -lib +/fabulous/cells_bb.v
        read_verilog -lib <extra_plib.v> (for each -extra-plib)
    begin:
        hierarchy -check
        proc -latches error
```

```
  flatten: (unless -noflatten)
      check
      flatten
      tribuf -logic
      deminout
  coarse:
      tribuf -logic
      deminout
      opt_expr
      check
      opt_clean
      opt -nodffe -nosdff
      fsm (unless -nofsm)
      opt
      wreduce
      peepopt
      opt_clean
      techmap -map +/cmp2lut.v -map +/cmp2lcu.v (if -lut)
      wreduce t:$mul
      techmap -map +/mul2dsp.v -map <multiplier_map> -D DSP_A_MAXWIDTH=<a_max> -D
DSP_B_MAXWIDTH=<b_max> -D DSP_A_MINWIDTH=<a_min> -D DSP_B_MINWIDTH=<b_min> -D DSP_
Y_MINWIDTH=<y_min> -D DSP_NAME=$__FABULOUS_MUL (if -multiplier-map)
      select a:mul2dsp (if -multiplier-map)
      setattr -unset mul2dsp (if -multiplier-map)
      opt_expr -fine (if -multiplier-map)
      wreduce (if -multiplier-map)
      select -clear (if -multiplier-map)
      chtype -set $mul t:$__soft_mul (if -multiplier-map)
      alumacc (unless -noalumacc)
      share (unless -noshare)
      opt
      memory -nomap
      opt_clean
  map_memory:
      memory_libmap -lib <memory_map.txt> (for each -extra-mlibmap)
  map_ffram:
      opt -fast -mux_undef -undriven -fine
      memory_map
      opt -undriven -fine
  map_arith:
      techmap -map <arith_map.v> -D ARITH_<carry>
      clean
  map_gates:
      opt -full
      techmap -map +/techmap.v
      opt -fast
```

```
  map_iopad: (skip if -noiopad)
      opt -full
      iopadmap -bits -inpad $__FABULOUS_IBUF OUT:PAD -outpad $__FABULOUS_OBUF
IN:PAD -toutpad $__FABULOUS_TBUF EN:IN:PAD -tinoutpad $__FABULOUS_IOBUF
EN:OUT:IN:PAD
  map_ffs:
      dfflegalize -cell <cell_type_pattern> <init_values>...(for each -ff)
      check -latchonly -assert (only if -latches error, the default)
      opt_merge
  map_extra:
      techmap -map <extra_map.v>...(for each -extra-map)
      simplemap
      clean
  map_luts:
      abc9 -lut 4
      clean
  map_cells:
      techmap -D LUT_K=<lut> -map <cells_map.v>
      clean
  map_clkbufs:
      clkbufmap -buf $__FABULOUS_GBUF OUT:IN (if -clkbuf-map <clkbuf_map.v>)
      techmap -map <clkbuf_map.v> (if -clkbuf-map <clkbuf_map.v>)
  check:
      hierarchy -check
      stat
  json:
      write_json <file-name>
```

**Note:**
Help text automatically generated from `techlibs/fabulous/synth_fabulous.cc:30`

#### Gatemate (p.636)


#### gatemate_foldinv - fold inverters into Gatemate LUT trees (p.636)

`yosys> help gatemate_foldinv`

```
gatemate_foldinv [selection]
This pass searches for $__CC_NOT cells and folds them into CC_LUT2, CC_L2T4
and CC_L2T5 cells as created by LUT tree mapping.
```

**Note:**
Help text automatically generated from `techlibs/gatemate/gatemate_foldinv.cc:195`

#### synth_gatemate - synthesis for Cologne Chip GateMate FPGAs (p.637)

`yosys> help synth_gatemate`

```
synth_gatemate [options]
This command runs synthesis for Cologne Chip AG GateMate FPGAs.
    -top <module>
        use the specified module as top module.
    -vlog <file>
        write the design to the specified verilog file. Writing
        of an output
        file is omitted if this parameter is not specified.
    -json <file>
        write the design to the specified JSON file. Writing of
        an output file
        is omitted if this parameter is not specified.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        An empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -noflatten
        do not flatten design before synthesis.
    -scopename
        create 'scopename' attributes when flattening the
        netlist.
    -nobram
        do not use CC_BRAM_20K or CC_BRAM_40K cells in output
        netlist.
    -noaddf
        do not use CC_ADDF full adder cells in output netlist.
    -nomult
        do not use CC_MULT multiplier cells in output netlist.
    -nomx8, -nomx4
        do not use CC_MX{8,4} multiplexer cells in output
        netlist.
    -luttree
        use LUT tree mapping for output to nextpnr. Do not use
        this if targeting
        legacy p_r.
    -dff
        run 'abc9' with -dff option
    -abc_new
        use 'abc_new' instead of 'abc -genlib' for mapping.
        (EXPERIMENTAL)
    -noiopad
        disable I/O buffer insertion (useful for hierarchical or
        out-of-context flows).
    -noclkbuf
        disable automatic clock buffer insertion.
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -lib -specify -DTIMING
        = 1 +/gatemate/cells_sim.v +/gatemate/cells_
  bb.v
    hierarchy -check -top
        <top>
prepare:
    proc
    check
    flatten
    tribuf -logic
    deminout
    opt_expr
    check
    opt_clean
    opt -nodffe -nosdff
    fsm
    opt
    wreduce
    peepopt
    opt_clean
    muxpack
    pmux2shiftx
    opt_clean
    share
    techmap -map +/cmp2lut.v
        -D LUT_WIDTH= 4
    opt_expr
    opt_clean
map_mult: (skip if '-nomult')
    techmap -map +/gatemate/mul_map.v
coarse:
    alumacc
    opt
    memory -nomap
    opt_clean
map_bram: (skip if '-nobram')
    memory_libmap -lib
        +/gatemate/brams.txt
    techmap -map +/gatemate/brams_map.v
map_ffram:
```

```
    opt -fast -mux_undef -undriven -fine
    memory_map
    opt -undriven -fine
map_gates:
    techmap -map +/techmap.v
        -map +/gatemate/arith_map.v
    opt -fast
map_io: (skip if '-noiopad')
    iopadmap -bits -inpad
        CC_IBUF Y:I -outpad CC_OBUF A: O -toutpad CC_TOBUF ~ T:A:O -
  tinoutpad CC_IOBUF ~ T:Y:A:IO A: top
    clean
map_regs:
    opt_clean
    dfflegalize -cell
        $_DFFE_ ? ? ? ? _ 01 -cell $_DLATCH_ ? ? ? _ 01
    techmap -map +/gatemate/reg_map.v
    opt_expr -mux_undef
    simplemap
    opt_clean
map_muxs:
    muxcover -mux4 -mux8
    opt -full
    simplemap
    techmap -map +/gatemate/mux_map.v
map_luts:
    abc -genlib +/gatemate/lut_tree_cells.genlib
        (with -luttree, without -abc_
  new)
    techmap -map +/gatemate/lut_tree_map.v
        (with -luttree)
    gatemate_foldinv (with -luttree)
    techmap -map +/gatemate/inv_map.v
        (with -luttree)
    abc9 -lut 4 (without -luttree)
    clean
map_cells:
    techmap -map +/gatemate/lut_map.v
    clean
map_bufg: (skip if '-noclkbuf')
    clkbufmap -buf CC_BUFG O:I
    clean
check:
    hierarchy -check
    stat -width
    check -noinit
    blackbox= A: whitebox
vlog:
    opt_clean -purge
```

```
    write_verilog -noattr
        < file-name >
json:
    write_json < file-name >
```

**Note:**
Help text automatically generated from `techlibs/gatemate/synth_gatemate.cc:30`

#### Gowin (p.640)


#### synth_gowin - synthesis for Gowin FPGAs (p.640)

`yosys> help synth_gowin`

```
synth_gowin [options]
This command runs synthesis for Gowin FPGAs. This work is experimental.
    -top <module>
        use the specified module as top module (default='top')
    -vout <file>
        write the design to the specified Verilog netlist file.
        writing of an
        output file is omitted if this parameter is not
        specified.
    -json <file>
        write the design to the specified JSON netlist file.
        writing of an
        output file is omitted if this parameter is not
        specified.
        This disables features not yet supported by nexpnr-
        gowin.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -nodffe
        do not use flipflops with CE in output netlist
    -strict-gw5a-dffs
        use only DFFSE/DFFRE/DFFPE/DFFCE flipflops for the GW5A
        family
    -nobram
        do not use BRAM cells in output netlist
    -nolutram
        do not use distributed RAM cells in output netlist
    -noflatten
        do not flatten design before synthesis
    -nowidelut
        do not use muxes to implement LUTs larger than LUT4s
    -noiopads
        do not emit IOB at top level ports
    -noalu
        do not use ALU cells
    -no-rw-check
        marks all recognized read ports as "return don't-care
        value on
        read/write collision" (same result as setting the no_rw_
        check
        attribute on all memories).
    -family <family>
        sets the gowin family to the specified value. The
        default is 'gw1n'.
        The following families are supported:
        'gw1n', 'gw2a', 'gw5a'.
    -setundef
        set undriven wires and parameters to zero
    -nodsp
        do not infer DSP multipliers
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -specify -DTIMING
        = 1 -lib +/gowin/cells_sim.v
    read_verilog -specify -DTIMING
        = 1 -lib +/gowin/cells_xtra_<family>.v
    hierarchy -check -top
        <top>
coarse:
    proc
    check
    flatten (unless -noflatten)
    tribuf -logic
    deminout
    opt_expr
    check
    opt_clean
    opt -nodffe -nosdff
    fsm
    opt
    wreduce
    peepopt
    opt_clean
    share
    techmap -map +/mul2dsp.v
        [. . .] (unless -nodsp and if -family gw1n or gw2a)
    techmap -map +/gowin/dsp_map.v
        (unless -nodsp and if -family gw1n or gw2a)
    alumacc
    opt
```

```
    memory -nomap [-no-rw-check
        ]
    opt_clean
map_ram:
    memory_libmap -lib
        +/gowin/lutrams.txt -lib +/gowin/brams.txt [-no-auto-block]
    [-no-auto-distributed
        ] (-no-auto-block if -nobram, -no-auto-distributed if -
  nolutram)
    techmap -map +/gowin/lutrams_map.v
        -map +/gowin/brams_map.v
map_ffram:
    opt -fast -mux_undef -undriven -fine
    memory_map
    opt -undriven -fine
map_gates:
    techmap -map +/techmap.v
        -map +/gowin/arith_map.v
    opt -fast
    iopadmap -bits -inpad
        IBUF O:I -outpad OBUF I:O -toutpad TBUF ~ OEN:I:O -
  tinoutpad IOBUF ~ OEN:O:I:IO A: top (unless -noiopads)
map_ffs:
    opt_clean
    dfflegalize -cell
        $_DFF_ ? _ 0 -cell $_DFFE_ ? P_ 0 -cell $_SDFF_ ? P ? _ r -cell $_
    SDFFE_ ? P ? P_ r -cell
        $_DFF_ ? P ? _ r -cell $_DFFE_ ? P ? P_ r -cell $_DLATCH_ ? _ x -cell
  $_DLATCH_ ? P ? _ x
    techmap -map +/gowin/cells_map.v
    techmap -map +/gowin/cells_latch.v
    opt_expr -mux_undef
    simplemap
map_luts:
    sort
    read_verilog -icells -lib -specify -DTIMING
        = 1 +/abc9_model.v
    abc9 -maxlut 8 -W
        500
    clean
map_cells:
    techmap -map +/gowin/cells_map.v
    opt_lut_ins -tech
        gowin
    setundef -undriven -params -zero
        (only if -setundef)
    hilomap -singleton -hicell
        VCC V -locell GND G
    splitnets -ports
        (only if -vout)
    clean
    autoname
check:
    hierarchy -check
    stat
    check -noinit
    blackbox= A: whitebox
vout:
```

```
  write_verilog -simple-lhs -decimal -attr2comment -defparam -renameprefix
      gen
< file-name >
  write_json < file-name >
```

**Note:**
Help text automatically generated from `techlibs/gowin/synth_gowin.cc:30`

#### iCE40 (p.643)


#### ice40_braminit - iCE40: perform SB_RAM40_4K initialization from file (p.643)

`yosys> help ice40_braminit`

```
ice40_braminit
This command processes all SB_RAM40_4K blocks with a non-empty INIT_FILE
parameter and converts it into the required INIT_x attributes
```

**Note:**
Help text automatically generated from `techlibs/ice40/ice40_braminit.cc:130`

#### ice40_dsp - iCE40: map multipliers (p.643)

`yosys> help ice40_dsp`

```
ice40_dsp [options] [selection]
Map multipliers ($mul/SB_MAC16) and multiply-accumulate ($mul/SB_MAC16 + $add)
cells into iCE40 DSP resources.
Currently, only the 16x16 multiply mode is supported and not the 2 x 8x8 mode.
Pack input registers (A, B, {C,D}; with optional hold), pipeline registers
({F,J,K,G}, H), output registers (O -- full 32-bits or lower 16-bits only; with
optional hold), and post-adder into the SB_MAC16 resource.
Multiply-accumulate operations using the post-adder with feedback on the {C,D}
input will be folded into the DSP. In this scenario only, resetting the
the accumulator to an arbitrary value can be inferred to use the {C,D} input.
```

**Note:**
Help text automatically generated from `techlibs/ice40/ice40_dsp.cc:279`

#### ice40_opt - iCE40: perform simple optimizations (p.644)

`yosys> help ice40_opt`

```
ice40_opt [options] [selection]
This command executes the following script:
    do
        <ice40 specific optimizations>
        opt_expr -mux_undef -undriven [-full]
        opt_merge
        opt_dff
        opt_clean
    while <changed design>
```

**Note:**
Help text automatically generated from `techlibs/ice40/ice40_opt.cc:212`

#### ice40_wrapcarry - iCE40: wrap carries (p.644)

`yosys> help ice40_wrapcarry`

```
ice40_wrapcarry [selection]
Wrap manually instantiated SB_CARRY cells, along with their associated SB_LUT4s,
into an internal $__ICE40_CARRY_WRAPPER cell for preservation across technology
mapping.
Attributes on both cells will have their names prefixed with 'SB_CARRY.' or
'SB_LUT4.' and attached to the wrapping cell.
A (* keep *) attribute on either cell will be logically OR-ed together.
    -unwrap
        unwrap $__ICE40_CARRY_WRAPPER cells back into SB_CARRYs
        and SB_LUT4s,
        including restoring their attributes.
```

**Note:**
Help text automatically generated from `techlibs/ice40/ice40_wrapcarry.cc:75`

#### synth_ice40 - synthesis for iCE40 FPGAs (p.644)

`yosys> help synth_ice40`

```
synth_ice40 [options]
This command runs synthesis for iCE40 FPGAs.
    -device < hx | lp
        optimise timing for the specified device. default: hx | u >
        (irrelevant if -noabc)
    -top <module>
        use the specified module as top module
    -blif <file>
        write the design to the specified BLIF file. writing of
        an output file
        is omitted if this parameter is not specified.
    -edif <file>
        write the design to the specified EDIF file. writing of
        an output file
        is omitted if this parameter is not specified.
    -json <file>
        write the design to the specified JSON file. writing of
        an output file
        is omitted if this parameter is not specified.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -noflatten
        do not flatten design before synthesis
    -dff
        run 'abc9' with -dff option
    -nocarry
        do not use SB_CARRY cells in output netlist
    -nodffe
        do not use SB_DFFE* cells in output netlist
    -dffe_min_ce_use
        <min_ce_use> do not use SB_DFFE* cells if the resulting CE line
        would go to less
        than min_ce_use SB_DFFE* in output netlist
    -nobram
        do not use SB_RAM40_4K* cells in output netlist
    -spram
        enable automatic inference of SB_SPRAM256KA
    -dsp
        use iCE40 UltraPlus DSP cells for large arithmetic
    -noabc
        use built-in Yosys LUT techmapping instead of abc9
    -vpr
        generate an output netlist (and BLIF file) suitable for
        VPR
        (this feature is experimental and incomplete)
    -no-rw-check
        marks all recognized read ports as "return don't-care
        value on
        read/write collision" (same result as setting the no_rw_
        check
        attribute on all memories).
    -latches < info | warn
        select the behaviour for latches that cannot be mapped | error >
        to a
        dedicated hardware primitive and are implemented using
        LUTs
        instead. 'error' (the default) aborts synthesis, 'warn'
        only
        prints a warning, and 'info' permits them with an info-
        level message.
        Latches explicitly requested with 'always_latch' are
        always permitted.
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -D ICE40_HX
        -lib -specify -DTIMING= 1 +/ice40/cells_sim.v
    hierarchy -check -top
        <top>
    proc -latches error
flatten: (unless -noflatten)
    check
    flatten
    tribuf -logic
    deminout
coarse:
    opt_expr
    check
    opt_clean
    opt -nodffe -nosdff
    fsm
    opt
    wreduce
    peepopt
    opt_clean
    share
    techmap -map +/cmp2lut.v
        -D LUT_WIDTH= 4
    opt_expr
    opt_clean
    memory_dff [-no-rw-check
        ]
    alumacc -macc-only
        (if -dsp)
    maccmap -unmap
        (if -dsp)
    opt_clean (if -dsp)
    wreduce t: $mul
    techmap -map +/mul2dsp.v
        -map +/ice40/dsp_map.v -D DSP_A_MAXWIDTH= 16 -D DSP_B_
    MAXWIDTH= 16 -D DSP_A_MINWIDTH
        = 2 -D DSP_B_MINWIDTH= 2 -D DSP_Y_MINWIDTH= 11 -D DSP_
  NAME= $__MUL16X16 (if -dsp)
```

```
    select a: mul2dsp (if -dsp)
    setattr -unset mul2dsp
        (if -dsp)
    opt_expr -fine
        (if -dsp)
    wreduce (if -dsp)
    select -clear
        (if -dsp)
    ice40_dsp (if -dsp)
    chtype -set $mul
        t: $__soft_mul (if -dsp)
    alumacc
    opt
    memory -nomap [-no-rw-check
        ]
    opt_clean
map_ram:
    memory_libmap -lib
        +/ice40/brams.txt -lib +/ice40/spram.txt [-no-auto-huge ] [-
  no-auto-block] (-no-auto-huge unless -spram, -no-auto-block if -nobram)
    techmap -map +/ice40/brams_map.v
        -map +/ice40/spram_map.v
    ice40_braminit
map_ffram:
    opt -fast -mux_undef -undriven -fine
    memory_map
    opt -undriven -fine
map_gates:
    ice40_wrapcarry
    techmap -map +/techmap.v
        -map +/ice40/arith_map.v
    opt -fast
    ice40_opt
map_ffs:
    dfflegalize -cell
        $_DFF_ ? _ 0 -cell $_DFFE_ ? P_ 0 -cell $_DFF_ ? P ? _ 0 -cell $_
    DFFE_ ? P ? P_ 0 -cell
        $_SDFF_ ? P ? _ 0 -cell $_SDFFCE_ ? P ? P_ 0 -cell $_DLATCH_ ? _ x -
  mince -1
    techmap -map +/ice40/ff_map.v
    opt_expr -mux_undef
    simplemap
    ice40_opt -full
map_luts:
    check -latchonly -assert
        (only if -latches error, the default)
    techmap -map +/ice40/latches_map.v
    simplemap (if -noabc)
    techmap -map +/gate2lut.v
        -D LUT_WIDTH= 4 (only if -noabc)
    read_verilog -D ICE40_HX
        -icells -lib -specify -DTIMING= 1 +/ice40/abc9_model.v
    abc9 -W 250
    ice40_wrapcarry -unwrap
    techmap -map +/ice40/ff_map.v
    clean
    opt_lut -tech ice40
map_cells:
    techmap -map +/ice40/cells_map.v
        (skip if -vpr)
```

```
    clean
check:
    autoname
    hierarchy -check
    stat
    check -noinit
    blackbox= A: whitebox
blif:
    opt_clean -purge
        (vpr mode)
    write_blif -attr -cname -conn -param
        < file-name > (vpr mode)
    write_blif -gates -attr -param
        < file-name > (non-vpr mode)
edif:
    write_edif < file-name >
json:
    write_json < file-name >
```

**Note:**
Help text automatically generated from `techlibs/ice40/synth_ice40.cc:31`

#### Intel (MAX10, Cyclone IV) (p.648)


#### synth_intel - synthesis for Intel (Altera) FPGAs. (p.648)

`yosys> help synth_intel`

**Warning:**
This command is experimental
```
synth_intel [options]
This command runs synthesis for Intel FPGAs.
    -family < max10 |
        cyclone10lp generate the synthesis netlist for the specified family.| cycloneiv | cycloneive >
        MAX10 is the default target if no family argument
        specified.
        For Cyclone IV GX devices, use cycloneiv argument; for
        Cyclone IV E, use
        cycloneive. For Cyclone V and Cyclone 10 GX, use the
        synth_intel_alm
        backend instead.
    -top <module>
        use the specified module as top module (default='top')
    -vqm <file>
        write the design to the specified Verilog Quartus
        Mapping File. Writing
        of an output file is omitted if this parameter is not
        specified.
        Note that this backend has not been tested and is
        likely incompatible
        with recent versions of Quartus.
    -vpr <file>
        write BLIF files for VPR flow experiments. The
        synthesized BLIF output
        file is not compatible with the Quartus flow. Writing
        of an
        output file is omitted if this parameter is not
        specified.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -dff
        pass DFFs to ABC to perform sequential logic
        optimisations
        (EXPERIMENTAL)
    -iopads
        use IO pad cells in output netlist
    -nobram
        do not use block RAM cells in output netlist
    -nodsp
        do not map multipliers to MUL18/MUL9 cells
    -noflatten
        do not flatten design before synthesis
```

The following commands are executed by this synthesis command:
```
begin:
family:
    read_verilog -sv -lib
        +/intel/max10/cells_sim.v
    read_verilog -sv -lib
        +/intel/common/m9k_bb.v
    read_verilog -sv -lib
        +/intel/common/altpll_bb.v
    hierarchy -check -top
        <top>
coarse:
    proc
    check
    flatten (skip if -noflatten)
    tribuf -logic
    deminout
    opt_expr
```

```
    check
    opt_clean
    opt -nodffe -nosdff
    fsm
    opt
    wreduce
    peepopt
    opt_clean
    techmap -map +/cmp2lut.v
        -D LUT_WIDTH= 4
    opt_expr
    opt_clean
    techmap -map + mul2dsp.v
        [. . .] (unless -nodsp)
    opt
    memory -nomap
    opt_clean
map_bram: (skip if -nobram)
    memory_bram -rules
        +/intel/common/brams_m9k.txt (if applicable for family)
    techmap -map +/intel/common/brams_map_m9k.v
        (if applicable for family)
map_ffram:
    opt -fast -mux_undef -undriven -fine -full
    memory_map
    opt -undriven -fine
    techmap -map +/techmap.v
    opt -full
    clean -purge
    setundef -undriven -zero
map_ffs:
    dfflegalize -cell
        $_DFFE_PN0P_ 01
    techmap -map +/intel/common/ff_map.v
map_luts:
    abc9 -lut 4 -W 300
    clean
    opt -fast
    autoname
    clean
map_cells:
    iopadmap -bits -outpad
        $__outpad I:O -inpad $__inpad O:I A: top (if -iopads)
    techmap -map +/intel/max10/cells_map.v
    clean -purge
check:
    hierarchy -check
    stat
    check -noinit
    blackbox= A: whitebox
vqm:
```

```
    write_verilog -attr2comment -defparam -nohex -decimal -renameprefix
        syn_ < file-
  name >
vpr:
    opt_clean -purge
    write_blif < file-name >
```

**Note:**
Help text automatically generated from `techlibs/intel/synth_intel.cc:30`

#### Intel ALM (Cyclone V, Arria V, Cyclone 10 GX) (p.651)


#### synth_intel_alm - synthesis for ALM-based Intel (Altera) FPGAs. (p.651)

`yosys> help synth_intel_alm`

```
synth_intel_alm [options]
This command runs synthesis for ALM-based Intel FPGAs.
    -top <module>
        use the specified module as top module
    -family <family>
        target one of:
        "cyclonev" - Cyclone V (default)
    -noflatten
        do not flatten design before synthesis; useful for per-
        module area
        statistics
    -dff
        pass DFFs to ABC to perform sequential logic
        optimisations
        (EXPERIMENTAL)
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -nolutram
        do not use LUT RAM cells in output netlist
    -nobram
        do not use block RAM cells in output netlist
    -nodsp
        do not map multipliers to MISTRAL_MUL cells
    -noiopad
        do not instantiate IO buffers
    -noclkbuf
        do not insert global clock buffers
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -specify -DTIMING
        = 1 -lib -D <family> +/intel_alm/common/alm_sim.v
    read_verilog -specify -DTIMING
        = 1 -lib -D <family> +/intel_alm/common/dff_sim.v
    read_verilog -specify -DTIMING
        = 1 -lib -D <family> +/intel_alm/common/dsp_sim.v
    read_verilog -specify -DTIMING
        = 1 -lib -D <family> +/intel_alm/common/mem_sim.v
    read_verilog -specify -DTIMING
        = 1 -lib -D <family> +/intel_alm/common/misc_sim.v
    read_verilog -specify -DTIMING
        = 1 -lib -D <family> -icells +/intel_alm/common/
  abc9_model.v
    read_verilog -lib
        +/intel/common/altpll_bb.v
    read_verilog -lib
        +/intel_alm/common/megafunction_bb.v
    hierarchy -check -top
        <top>
coarse:
    proc -latches error
    check
    flatten (skip if -noflatten)
    tribuf -logic
    deminout
    opt_expr
    check
    opt_clean
    opt -nodffe -nosdff
    fsm
    opt
    wreduce
    peepopt
    opt_clean
    share
    techmap -map +/cmp2lut.v
        -D LUT_WIDTH= 6
    opt_expr
    opt_clean
    techmap -map +/mul2dsp.v
        [. . .] (unless -nodsp)
    alumacc
    iopadmap -bits -outpad
        MISTRAL_OB I:PAD -inpad MISTRAL_IB O:PAD -toutpad
  MISTRAL_IO OE:O:PAD -tinoutpad MISTRAL_IO OE:O:I:PAD A: top (unless -noiopad)
    techmap -map +/intel_alm/common/arith_alm_map.v
        -map +/intel_alm/common/dsp_map.
  v
    opt
    memory -nomap
    opt_clean
map_bram: (skip if -nobram)
    memory_bram -rules
        +/intel_alm/common/bram_<bram_type>.txt
    techmap -map +/intel_alm/common/bram_<bram_type>_map.v
map_lutram: (skip if -nolutram)
    memory_bram -rules
        +/intel_alm/common/lutram_mlab.txt (for Cyclone V)
```

```
map_ffram:
    memory_map
    opt -full
map_ffs:
    check -latchonly -assert
    techmap
    dfflegalize -cell
        $_DFFE_PN0P_ 0 -cell $_SDFFCE_PP0P_ 0
    techmap -map +/intel_alm/common/dff_map.v
    opt -full -undriven -mux_undef
    clean -purge
    clkbufmap -buf MISTRAL_CLKBUF Q:A
        (unless -noclkbuf)
map_luts:
    techmap -map +/intel_alm/common/abc9_map.v
    abc9 [-dff] -maxlut
        6 -W 600
    techmap -map +/intel_alm/common/abc9_unmap.v
    techmap -map +/intel_alm/common/alm_map.v
    opt -fast
    autoname
    clean
check:
    hierarchy -check
    stat
    check
    blackbox= A: whitebox
```

**Note:**
Help text automatically generated from `techlibs/intel_alm/synth_intel_alm.cc:30`

#### Lattice (p.653)


#### lattice_dsp_nexus - Lattice Nexus DSP inference (p.653)

`yosys> help lattice_dsp_nexus`

```
lattice_dsp_nexus [options] [selection]
Infer Lattice Nexus sysDSP macrocells (MULTADDSUB18X18, MULTADDSUB36X36,
MULTPREADD18X18, MULTADDSUB9X9WIDE) from MAC and dot-product patterns, and
absorb the pipeline flip-flops around bare MULT18X18 / MULT36X36 multipliers
into the hardened DSP input and output registers.
```

**Note:**
Help text automatically generated from `techlibs/lattice/lattice_dsp_nexus.cc:42`

#### lattice_gsr - Lattice: handle GSR (p.654)

`yosys> help lattice_gsr`

```
lattice_gsr [options] [selection]
Trim active low async resets connected to GSR and resolve GSR parameter,
if a GSR or SGSR primitive is used in the design.
If any cell has the GSR parameter set to "AUTO", this will be resolved
to "ENABLED" if a GSR primitive is present and the (* nogsr *) attribute
is not set, otherwise it will be resolved to "DISABLED".
```

**Note:**
Help text automatically generated from `techlibs/lattice/lattice_gsr.cc:28`

#### synth_ecp5 - synthesis for ECP5 FPGAs (p.654)

`yosys> help synth_ecp5`

```
synth_ecp5 [options]
This command runs synthesis for ECP5 FPGAs.
This is a wrapper pass, for details take a look at help message for synth_lattice.
```

**Note:**
Help text automatically generated from `techlibs/lattice/synth_lattice.cc:687`

#### synth_lattice - synthesis for Lattice FPGAs (p.654)

`yosys> help synth_lattice`

```
synth_lattice [options]
This command runs synthesis for Lattice FPGAs (excluding iCE40).
    -top <module>
        use the specified module as top module
    -family <family>
        run synthesis for the specified Lattice architecture
        generate the synthesis netlist for the specified family.
        supported values:
        - ecp5: ECP5
        - xo2: MachXO2
        - xo3: MachXO3L/LF
        - xo3d: MachXO3D
        - lifcl: CrossLink-NX
        - lfd2nx: Certus-NX
    -edif <file>
        write the design to the specified EDIF file. writing of
        an output file
        is omitted if this parameter is not specified.
    -json <file>
        write the design to the specified JSON file. writing of
        an output file
        is omitted if this parameter is not specified.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -noflatten
        do not flatten design before synthesis
    -dff
        run 'abc9' with -dff option
    -noccu2
        do not use CCU2 cells in output netlist
    -nodffe
        do not use flipflops with CE in output netlist
    -nobram
        do not use block RAM cells in output netlist
    -nolutram
        do not use LUT RAM cells in output netlist
    -nowidelut
        do not use PFU muxes to implement LUTs larger than LUT4s
        (by default enabled on MachXO2/XO3/XO3D)
    -widelut
        force use of PFU muxes to implement LUTs larger than
        LUT4s
    -asyncprld
        use async PRLD mode to implement ALDFF (EXPERIMENTAL)
    -iopad
        insert IO buffers
        (by default enabled on Nexus FPGAs)
    -noiopad
        do not insert IO buffers
    -nodsp
        do not infer DSP multipliers
    -no-rw-check
        marks all recognized read ports as "return don't-care
        value on
        read/write collision" (same result as setting the no_rw_
        check
        attribute on all memories).
    -cmp2softlogic
        implement constant comparisons in soft logic, do not
        involve
        hard carry chains
    -latches < info | warn
        select the behaviour for latches that cannot be mapped | error >
        to a
        dedicated hardware primitive and are implemented using
        LUTs
        instead. 'error' (the default) aborts synthesis, 'warn'
        only
        prints a warning, and 'info' permits them with an info-
        level message.
        Latches explicitly requested with 'always_latch' are
        always permitted.
        (ignored with -asyncprld, which has a latch primitive)
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -lib -specify -DTIMING
        = 1 +/lattice/cells_sim.v +/lattice/cells_bb.v
    hierarchy -check -top
        <top>
coarse:
    proc -latches error
    check
    flatten
    tribuf -logic
    deminout
    opt_expr
    check
    opt_clean
    opt -nodffe -nosdff
    fsm
    opt
    wreduce
    peepopt
    opt_clean
    share
    techmap -map +/cmp2lut.v
        -D LUT_WIDTH= 4
    opt_expr
    opt_clean
    alumacc -macc-only
        (only if -family lifcl/lfd2nx and unless -nodsp)
    maccmap -unmap
        (only if -family lifcl/lfd2nx and unless -nodsp)
    opt_clean (only if -family lifcl/lfd2nx and unless -nodsp)
    lattice_dsp_nexus (only if -family lifcl/lfd2nx and unless -nodsp)
    techmap -map +/mul2dsp.v
        [. . .] (unless -nodsp)
    techmap -map +/lattice/dsp_map.v
        (unless -nodsp)
    booth (only if '-family xo3')
    alumacc
    opt
    memory -nomap [-no-rw-check
        ]
    opt_clean
```

```
map_ram:
    memory_libmap -lib
        +/lattice/lutrams.txt -lib +/lattice/brams.txt [-no-auto-
    block ] [-no-auto-distributed
        ] (-no-auto-block if -nobram, -no-auto-distributed
  if -nolutram)
    techmap -map +/lattice/lutrams_map.v
        -map +/lattice/brams_map.v
map_ffram:
    opt -fast -mux_undef -undriven -fine
    memory_map
    opt -undriven -fine -mux_undef
map_gates:
    techmap -map +/techmap.v
        -map +/lattice/arith_map.v
    iopadmap -bits -outpad
        OB I:O -inpad IB O:I -toutpad OBZ ~ T:I:O -tinoutpad BB ~
  T:O:I:B A: top (only if '-iopad')
    attrmvcp -attr src
        -attr LOC t: OB %x :+[O] t: OBZ %x :+[O] t: BB %x :+[B]
    attrmvcp -attr src
        -attr LOC -driven t: IB %x :+[I]
    opt -fast
map_ffs:
    opt_clean
    dfflegalize -cell
        $_DFF_ ? _ 01 -cell $_DFF_ ? P ? _ r -cell $_SDFF_ ? P ? _ r [-cell $_
    DFFE_ ? ? _ 01 -cell $_DFFE_
        ? P ? ? _ r -cell $_SDFFE_ ? P ? ? _ r ] [-cell $_ALDFF_ ? P_ x -
  cell $_ALDFFE_ ? P ? _ x ] [-cell $_DLATCH_ ? _ x] ($_ALDFF_*_ only if -asyncprld, $_
  DLATCH_* only if not -asyncprld, $_*DFFE_* only if not -nodffe)
    opt_merge
    zinit -all w: * t:
        $_DFF_ ? _ t: $_DFFE_ ? ? _ t: $_SDFF * (only if -dff)
    techmap -D NO_LUT
        -map +/lattice/cells_map.v
    opt_expr -undriven -mux_undef
    simplemap
    lattice_gsr
    attrmvcp -copy -attr
        syn_useioff
    opt_clean
map_luts:
    check -latchonly -assert
        (skip if -asyncprld; only if -latches error, the
  default)
    techmap -map +/lattice/latches_map.v
        (skip if -asyncprld)
    abc9 -W 300
    clean
map_cells:
    techmap -map +/lattice/cells_map.v
    opt_lut_ins -tech
        lattice
    clean
check:
    autoname
    hierarchy -check
    stat
    check -noinit
```

```
    blackbox= A: whitebox
edif:
    write_edif < file-name >
json:
    write_json < file-name >
```

**Note:**
Help text automatically generated from `techlibs/lattice/synth_lattice.cc:32`

#### synth_nexus - synthesis for Nexus FPGAs (p.658)

`yosys> help synth_nexus`

```
synth_nexus [options]
This command runs synthesis for Nexus FPGAs.
This is a wrapper pass, for details take a look at help message for synth_lattice.
```

**Note:**
Help text automatically generated from `techlibs/lattice/synth_lattice.cc:660`

#### Microchip (p.658)


#### microchip_dffopt - MICROCHIP: optimize FF control signal usage (p.658)

`yosys> help microchip_dffopt`

```
microchip_dffopt [options] [selection]
Converts hardware clock enable and set/reset signals on FFs to emulation
using LUTs, if doing so would improve area. Operates on post-techmap LUT, DFF
cells.
```

**Note:**
Help text automatically generated from `techlibs/microchip/microchip_dffopt.cc:102`

#### microchip_dsp - MICROCHIP: pack resources into DSPs (p.658)

`yosys> help microchip_dsp`

```
microchip_dsp [options] [selection]
Pack input registers 'A', 'B', 'C', and 'D' (with optional enable/reset),
output register 'P' (with optional enable/reset), pre-adder and/or post-adder into
Microchip DSP resources.
Multiply-accumulate operations using the post-adder with feedback on the 'C'
input will be folded into the DSP. In this scenario only, the 'C' input can be
used to override the current accumulation result with a new value. This will
be added to the multiplier result to form the next accumulation result.
Use of the dedicated 'PCOUT' -> 'PCIN' cascade path is detected for 'P' -> 'C'
connections (optionally, where 'P' is right-shifted by 17-bits and used as an
input to the post-adder. This pattern is common for summing partial products to
implement wide multipliers). Cascade chains are limited to a mazimum length
of 24 cells, corresponding to PolarFire (pf) devices.
This pass is a no-op if the scratchpad variable 'microchip_dsp.multonly' is set
to 1.
    -family { polarfire
        select the family to target }
        default: polarfire
```

**Note:**
Help text automatically generated from `techlibs/microchip/microchip_dsp.cc:268`

#### synth_microchip - synthesis for Microchip FPGAs (p.659)

`yosys> help synth_microchip`

```
synth_microchip [options]
This command runs synthesis for Microchip FPGAs. This command creates
netlists that are compatible with Microchip PolarFire devices.
    -top <module>
        use the specified module as the top module
    -family <family>
        Run synthesis for the specified Microchip architecture.
        Generate the synthesis netlist for the specified family.
        supported values:
        - polarfire: PolarFire
    -edif <file>
        Write the design to the specified edif file. Writing of
        an output file
        is omitted if this parameter is not specified.
    -blif <file>
        Write the design to the specified BLIF file. Writing of
        an output file
        is omitted if this parameter is not specified.
    -vlog <file>
        write the design to the specified Verilog file. writing
        of an output
        file is omitted if this parameter is not specified.
    -nobram
        Do not use block RAM cells in output netlist
    -nocarry
        Do not use ARI1 cells in output netlist
    -nodsp
        Do not use MATH blocks to implement multipliers and
        associated logic
    -noiopad
        Disable I/O buffer insertion (useful for hierarchical or
        out-of-context flows)
    -noclkbuf
        Disable automatic clock buffer insertion
    -run <from_label>
        : Only run the commands between the labels (see below).<to_label>
        an empty
        'from_label' is synonymous to 'begin', and empty 'to_
        label' is
        synonymous to the end of the command list.
    -noflatten
        do not flatten design before synthesis
    -dff
        Run 'abc9' with -dff option
    -discard-ffinit
        discard FF init value instead of emitting an error
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -lib -specify -DTIMING
        = 1 +/microchip/cells_sim.v
    hierarchy -check -auto-top
prepare:
    proc
    check
    flatten (with '-flatten')
    tribuf -logic
    deminout
    opt_expr
    check
    opt_clean
    opt -nodffe -nosdff
    fsm
    opt
    wreduce
    peepopt
    opt_clean
```

```
map_dsp: (skip if '-nodsp')
    memory_dff
    alumacc -macc-only
    maccmap -unmap
    opt_clean
    techmap -map +/mul2dsp.v
        -map +/microchip/{family}_dsp_map.v { options }
    select a: mul2dsp
    setattr -unset mul2dsp
    opt_expr -fine
    wreduce
    select -clear
    microchip_dsp -family
        <family>
    chtype -set $mul
        t: $__soft_mul
coarse:
    techmap -map +/cmp2lut.v
        -map +/cmp2lcu.v -D LUT_WIDTH= [4]
    alumacc
    share
    opt
    memory -nomap
    opt_clean
    attrmap -remove init
        (only if -discard-ffinit)
map_memory:
    memory_libmap [. . .]
    techmap -map +/microchip/LSRAM_map.v
    techmap -map +/microchip/uSRAM_map.v
map_ffram:
    opt -fast -full
    memory_map
fine:
    opt -full
    simplemap t: $mux
    simplemap t: $xor
    extract_reduce
    muxcover -nodecode -mux4
        = 220
    techmap -map +/microchip/arith_map.v
    techmap -map +/techmap.v
    opt -fast
map_cells:
    iopadmap -bits -inpad
        INBUF Y:PAD -outpad OUTBUF D:PAD -toutpad TRIBUFF E:D:PAD
    -tinoutpad BIBUF E:Y:D:PAD
        A: top (unless -noiobs)
    techmap -map +/techmap.v
        -map +/microchip/cells_map.v
    clean
map_ffs:
    dfflegalize -cell
        $_DFFE_PN ? P_ x -cell $_SDFFCE_PN ? P_ x -cell $_DLATCH_PN ? _ x
    (Converts FFs to supported types)
    zinit -all w: * t:
        $_SDFFCE_ * ('-dff' only)
```

```
    techmap -D NO_LUT
        -map +/microchip/cells_map.v
map_luts:
    opt_expr -mux_undef -noclkinv
    abc9 -W 300
    clean
    techmap -map +/microchip/cells_map.v
        -D FINAL_MAP -D LUT_WIDTH= [4]
    microchip_dffopt
    clkbufmap -buf CLKINT Y:A
        -inpad CLKBUF Y:PAD
    clean -purge
check:
    hierarchy -check
    stat
    check -noinit
    blackbox= A: whitebox
edif:
    write_edif -pvector
        bra
blif:
    write_blif
vlog:
    write_verilog < file-name >
```

**Note:**
Help text automatically generated from `techlibs/microchip/synth_microchip.cc:28`

#### Microchip - SmartFusion2/IGLOO2 (p.662)


#### synth_sf2 - synthesis for SmartFusion2 and IGLOO2 FPGAs (p.662)

`yosys> help synth_sf2`

```
synth_sf2 [options]
This command runs synthesis for SmartFusion2 and IGLOO2 FPGAs.
    -top <module>
        use the specified module as top module
    -edif <file>
        write the design to the specified EDIF file. writing of
        an output file
        is omitted if this parameter is not specified.
    -vlog <file>
        write the design to the specified Verilog file. writing
        of an output
        file is omitted if this parameter is not specified.
    -json <file>
        write the design to the specified JSON file. writing of
        an output file
        is omitted if this parameter is not specified.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -noflatten
        do not flatten design before synthesis
    -noiobs
        run synthesis in "block mode", i.e. do not insert IO
        buffers
    -clkbuf
        insert direct PAD->global_net buffers
    -discard-ffinit
        discard FF init value instead of emitting an error
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -lib
        +/sf2/cells_sim.v
    hierarchy -check -top
        <top>
flatten: (unless -noflatten)
    proc
    check
    flatten
    tribuf -logic
    deminout
coarse:
    attrmap -remove init
        (only if -discard-ffinit)
    synth -run coarse
fine:
    opt -fast -mux_undef -undriven -fine
    memory_map
    opt -undriven -fine
    techmap -map +/techmap.v
        -map +/sf2/arith_map.v
    opt -fast
map_ffs:
    dfflegalize -cell
        $_DFFE_PN ? P_ x -cell $_SDFFCE_PN ? P_ x -cell $_DLATCH_PN ? _ x
    techmap -D NO_LUT
        -map +/sf2/cells_map.v
    opt_expr -mux_undef
    simplemap
map_luts:
    abc9 -lut 4
```

```
    clean
map_cells:
    techmap -map +/sf2/cells_map.v
    clean
map_iobs:
    clkbufmap -buf CLKINT Y:A
        [-inpad CLKBUF Y:PAD] (unless -noiobs, -inpad only
  passed if -clkbuf)
    iopadmap -bits -inpad
        INBUF Y:PAD -outpad OUTBUF D:PAD -toutpad TRIBUFF E:D:PAD
    -tinoutpad BIBUF E:Y:D:PAD
        A: top (unless -noiobs)
    clean -purge
check:
    hierarchy -check
    stat
    check -noinit
    blackbox= A: whitebox
edif:
    write_edif -gndvccy
        < file-name >
vlog:
    write_verilog < file-name >
json:
    write_json < file-name >
```

**Note:**
Help text automatically generated from `techlibs/sf2/synth_sf2.cc:30`

#### NanoXplore (p.664)


#### nx_carry - NanoXplore: create carry cells (p.664)

`yosys> help nx_carry`

```
nx_carry [options] [selection]
Fixes carry chain if needed, break it on 24 elements and group by 4 into NX_CY.
```

**Note:**
Help text automatically generated from `techlibs/nanoxplore/nx_carry.cc:138`

#### synth_nanoxplore - synthesis for NanoXplore FPGAs (p.665)

`yosys> help synth_nanoxplore`

```
synth_nanoxplore [options]
This command runs synthesis for NanoXplore FPGAs.
    -top <module>
        use the specified module as top module
    -family <family>
        run synthesis for the specified NanoXplore architecture
        generate the synthesis netlist for the specified family.
        supported values:
        - medium: NG-Medium
        - large: NG-Large
        - ultra: NG-Ultra
    -json <file>
        write the design to the specified JSON file. writing of
        an output file
        is omitted if this parameter is not specified.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -noflatten
        do not flatten design before synthesis
    -nocy
        do not map adders to CY cells
    -nodffe
        do not use flipflops with L in output netlist
    -min_ce_use <min_ce_use>
        do not use flip-flops with load signal if the resulting
        count is less
        than min_ce_use in output netlist
    -min_srst_use <min_srst_use>
        do not use flip-flops with async reset signal if the
        resulting count is less
        than min_srst_use in output netlist
    -norfram
        do not use Register File RAM cells in output netlist
    -nobram
        do not use block NX_RAM cells in output netlist
    -noiopad
        do not insert IO buffers
    -no-rw-check
        marks all recognized read ports as "return don't-care
        value on
```

```
    read/write collision" (same result as setting the no_rw_
    check
    attribute on all memories).
-latches < info | warn
    select the behaviour for latches that cannot be mapped | error >
    to a
    dedicated hardware primitive and are implemented using
    LUTs
    instead. 'error' (the default) aborts synthesis, 'warn'
    only
    prints a warning, and 'info' permits them with an info-
    level message.
    Latches explicitly requested with 'always_latch' are
    always permitted.
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -lib -specify -DTIMING
        = 1 +/nanoxplore/cells_sim.v +/nanoxplore/
  cells_sim.v +/nanoxplore/cells_bb.v +/nanoxplore/cells_bb.v
    techmap -map +/nanoxplore/cells_wrap.v
    techmap -map +/nanoxplore/cells_wrap.v
    hierarchy -check -top
        <top>
coarse:
    proc -latches error
    check
    flatten (skip if -noflatten)
    tribuf -logic
    deminout
    opt_expr
    check
    opt_clean
    opt -nodffe -nosdff
    fsm
    opt
    wreduce
    peepopt
    opt_clean
    share
    techmap -map +/cmp2lut.v
        -D LUT_WIDTH= 4
    opt_expr
    opt_clean
    alumacc
    opt
    memory -nomap [-no-rw-check
        ]
    opt_clean
map_ram:
    memory_libmap -lib
        +/nanoxplore/rf_rams.txt -lib +/nanoxplore/brams.txt [-no-
    auto-block ] [-no-auto-distributed
        ] (-no-auto-block if -nobram, -no-auto-
```

```
  distributed if -norfram)
    techmap -map +/nanoxplore/rf_rams_map.v
        -map +/nanoxplore/brams_map.v
    techmap -map +/nanoxplore/cells_wrap.v
        t: NX_RAM *
    techmap -map +/nanoxplore/cells_wrap.v
        t: NX_XRFB * t: NX_RFB *
map_ffram:
    opt -fast -mux_undef -undriven -fine
    memory_map
    opt -undriven -fine -mux_undef
map_gates:
    techmap -map +/techmap.v
        -map +/nanoxplore/arith_map.v
    nx_carry
    iopadmap -bits -outpad
        $__BEYOND_OBUF I:PAD -toutpad $__BEYOND_TOBUF C:I:PAD -
  inpad $__BEYOND_IBUF O:PAD -tinoutpad $__BEYOND_IOBUF C:O:I:PAD A: top (skip if
  '-noiopad')
    techmap -map +/nanoxplore/io_map.v
    opt -fast
map_ffs:
    dfflegalize -cell
        $_DFF_ ? _ 01 -cell $_DFF_ ? P ? _ r -cell $_SDFF_ ? P ? _ r [-cell $_
    DFFE_ ? P_ 01 -cell $_DFFE_
        ? P ? P_ r -cell $_SDFFE_ ? P ? P_ r] -cell $_DLATCH_ ? _ x -
    mince 8 -minsrst 8
        ($_*DFFE_* only if not -nodffe)
    opt_merge
    check -latchonly -assert
        (only if -latches error, the default)
    techmap -map +/nanoxplore/latches_map.v
    techmap -map +/nanoxplore/cells_map.v
    opt_expr -undriven -mux_undef
    clean -purge
map_luts:
    abc9 -lut 4 -W 300
    techmap -map +/nanoxplore/cells_map.v
        t: $lut
    opt -fast
    clean
check:
    autoname
    hierarchy -check
    stat
    check -noinit
    blackbox= A: whitebox
    setundef -zero -undriven
json:
    write_json < file-name >
```

**Note:**
Help text automatically generated from `techlibs/nanoxplore/synth_nanoxplore.cc:32`

#### QuickLogic (p.668)


#### ql_bram_merge - Infers QuickLogic k6n10f BRAM pairs that can operate independently (p.668)

`yosys> help ql_bram_merge`

```
ql_bram_merge [selection]
This pass identifies k6n10f 18K BRAM cells and packs pairs of them together
    into a TDP36K cell operating in split mode
```

**Note:**
Help text automatically generated from `techlibs/quicklogic/ql_bram_merge.cc:184`

#### ql_bram_types - Change TDP36K type to subtypes (p.668)

`yosys> help ql_bram_types`

```
ql_bram_types [selection]
This pass changes the type of TDP36K cells to different types based on the
    configuration of the cell.
```

**Note:**
Help text automatically generated from `techlibs/quicklogic/ql_bram_types.cc:33`

#### ql_dsp_io_regs - change types of QL_DSP2 depending on configuration (p.668)

`yosys> help ql_dsp_io_regs`

```
ql_dsp_io_regs [options] [selection]
This pass looks for QL_DSP2 cells and changes their cell type depending on their
configuration.
```

**Note:**
Help text automatically generated from `techlibs/quicklogic/ql_dsp_io_regs.cc:37`

#### ql_dsp_macc - infer QuickLogic multiplier-accumulator DSP cells (p.668)

`yosys> help ql_dsp_macc`

```
ql_dsp_macc [selection]
This pass looks for a multiply-accumulate pattern based on which it infers a
QuickLogic DSP cell.
```

**Note:**
Help text automatically generated from `techlibs/quicklogic/ql_dsp_macc.cc:185`

#### ql_dsp_simd - merge QuickLogic K6N10f DSP pairs to operate in SIMD mode (p.669)

`yosys> help ql_dsp_simd`

```
ql_dsp_simd [selection]
This pass identifies K6N10f DSP cells with identical configuration and pack pairs
of them together into other DSP cells that can perform SIMD operation.
```

**Note:**
Help text automatically generated from `techlibs/quicklogic/ql_dsp_simd.cc:32`

#### ql_ioff - Infer I/O FFs for qlf_k6n10f architecture (p.669)

`yosys> help ql_ioff`

```
ql_ioff [selection]
This pass promotes qlf_k6n10f registers directly connected to a top-level I/O
port to I/O FFs.
```

**Note:**
Help text automatically generated from `techlibs/quicklogic/ql_ioff.cc:10`

#### synth_quicklogic - Synthesis for QuickLogic FPGAs (p.669)

`yosys> help synth_quicklogic`

```
synth_quicklogic [options]
This command runs synthesis for QuickLogic FPGAs
    -top <module>
        use the specified module as top module
    -family <family>
        run synthesis for the specified QuickLogic architecture
        generate the synthesis netlist for the specified family.
        supported values:
        - pp3: PolarPro 3
        - qlf_k6n10f: K6N10f
    -nodsp
        do not use dsp_t1_* to implement multipliers and
        associated logic
        (qlf_k6n10f only).
    -nocarry
        do not use adder_carry cells in output netlist.
    -nobram
        do not use block RAM cells in output netlist.
    -bramtypes
        Emit specialized BRAM cells for particular address and
        data width
        configurations.
    -blif <file>
        write the design to the specified BLIF file. writing of
        an output file
        is omitted if this parameter is not specified.
    -verilog <file>
        write the design to the specified verilog file. writing
        of an output
        file is omitted if this parameter is not specified.
    -latches < info | warn
        select the behaviour for latches that cannot be mapped | error >
        to a
        dedicated hardware primitive and are implemented using
        LUTs
        instead. 'error' (the default) aborts synthesis, 'warn'
        only
        prints a warning, and 'info' permits them with an info-
        level message.
        Latches explicitly requested with 'always_latch' are
        always permitted.
        (only applies to the pp3 family)
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -lib -specify -DTIMING
        = 1 +/quicklogic/common/cells_sim.v +/
  quicklogic/<family>/cells_sim.v
    hierarchy -check -top
        <top>
prepare:
    proc -latches info
    check
    flatten (unless -noflatten)
    tribuf -logic
        (for pp3)
    deminout
    opt_expr
    check
    opt_clean
    opt -nodffe -nosdff
    fsm
    opt
    wreduce
    peepopt
    opt_clean
    share
```

```
map_dsp: (for qlf_k6n10f, skip if -nodsp)
    wreduce t: $mul
    ql_dsp_macc
    techmap -map +/mul2dsp.v
        -D DSP_A_MAXWIDTH= 20 -D DSP_B_MAXWIDTH= 18 -D DSP_A_
    MINWIDTH= 11 -D DSP_B_MINWIDTH
        = 10 -D DSP_NAME= $__QL_MUL20X18
    chtype -set $mul
        t: $__soft_mul
    techmap -map +/mul2dsp.v
        -D DSP_A_MAXWIDTH= 10 -D DSP_B_MAXWIDTH= 9 -D DSP_A_
    MINWIDTH= 4 -D DSP_B_MINWIDTH
        = 4 -D DSP_NAME= $__QL_MUL10X9
    chtype -set $mul
        t: $__soft_mul
    techmap -map +/quicklogic/<family>/dsp_map.v
        -D USE_DSP_CFG_PARAMS= 0
    ql_dsp_simd
    techmap -map +/quicklogic/<family>/dsp_final_map.v
    ql_dsp_io_regs
coarse:
    techmap -map +/cmp2lut.v
        -D LUT_WIDTH= 4
    opt_expr
    opt_clean
    alumacc
    pmuxtree
    opt
    memory -nomap
    opt_clean
map_bram: (for qlf_k6n10f, skip if -no_bram)
    memory_libmap -lib
        +/quicklogic/<family>/libmap_brams.txt
    ql_bram_merge
    techmap -map +/quicklogic/<family>/libmap_brams_map.v
    techmap -autoproc -map
        +/quicklogic/<family>/brams_map.v
    ql_bram_types (if -bramtypes)
map_ffram:
    opt -fast -mux_undef -undriven -fine
    memory_map -iattr -attr
        ! ram_block -attr !rom_block -attr logic_block -attr syn_
  ramstyle= auto -attr syn_ramstyle= registers -attr syn_romstyle= auto -attr syn_
  romstyle= logic
    opt -undriven -fine
map_gates:
    techmap
    opt -fast
    muxcover -mux8 -mux4
        (for pp3)
map_ffs:
    opt_expr
    shregmap -minlen
        <min> -maxlen <max> (for qlf_k6n10f)
    dfflegalize -cell
        < supported FF types >
    techmap -map +/quicklogic/<family>/cells_map.v
        (for pp3)
    techmap -map +/quicklogic/<family>/ffs_map.v
        (for ql_k6n10f)
    opt
```

```
map_luts: (for pp3)
    check -latchonly -assert
        (only if -latches error, the default)
    techmap -map +/quicklogic/<family>/latches_map.v
    read_verilog -lib -specify -DTIMING
        = 1 -icells +/quicklogic/<family>/abc9_model.v
    techmap -map +/quicklogic/<family>/abc9_map.v
    abc9 -maxlut 4 -dff
    techmap -map +/quicklogic/<family>/abc9_unmap.v
    clean
map_luts: (for qlf_k6n10f)
    abc9 -maxlut 6
    clean
    opt_lut
map_cells: (for pp3)
    techmap -map +/quicklogic/<family>/lut_map.v
    clean
    opt_lut
iomap: (for qlf_k6n10f, skip if -noioff)
    ql_ioff
    opt_clean
check:
    autoname
    hierarchy -check
    stat
    check -noinit
iomap: (for pp3)
    clkbufmap -inpad
        ckpad Q:P
    iopadmap -bits -outpad
        outpad A: P -inpad inpad Q:P -tinoutpad bipad EN:Q:A:P
  A: top
finalize:
    setundef -zero -params -undriven
        (for pp3)
    opt_clean -purge
    check
    blackbox= A: whitebox
blif: (if -blif)
    write_blif -attr -param -auto-top
verilog: (if -verilog)
    write_verilog -noattr -nohex
        < file-name >
```

**Note:**
Help text automatically generated from `techlibs/quicklogic/synth_quicklogic.cc:31`

#### Xilinx (p.673)


#### synth_xilinx - synthesis for Xilinx FPGAs (p.673)

`yosys> help synth_xilinx`

```
synth_xilinx [options]
This command runs synthesis for Xilinx FPGAs. This command does not operate on
partly selected designs. At the moment this command creates netlists that are
compatible with 7-Series Xilinx devices.
    -top <module>
        use the specified module as top module
    -family <family>
        run synthesis for the specified Xilinx architecture
        generate the synthesis netlist for the specified family.
        supported values:
        - xcup: Ultrascale Plus
        - xcu: Ultrascale
        - xc7: Series 7 (default)
        - xc6s: Spartan 6
        - xc6v: Virtex 6
        - xc5v: Virtex 5 (EXPERIMENTAL)
        - xc4v: Virtex 4 (EXPERIMENTAL)
        - xc3sda: Spartan 3A DSP (EXPERIMENTAL)
        - xc3sa: Spartan 3A (EXPERIMENTAL)
        - xc3se: Spartan 3E (EXPERIMENTAL)
        - xc3s: Spartan 3 (EXPERIMENTAL)
        - xc2vp: Virtex 2 Pro (EXPERIMENTAL)
        - xc2v: Virtex 2 (EXPERIMENTAL)
        - xcve: Virtex E, Spartan 2E (EXPERIMENTAL)
        - xcv: Virtex, Spartan 2 (EXPERIMENTAL)
    -edif <file>
        write the design to the specified edif file. writing of
        an output file
        is omitted if this parameter is not specified.
    -blif <file>
        write the design to the specified BLIF file. writing of
        an output file
        is omitted if this parameter is not specified.
    -ise
        generate an output netlist suitable for ISE
    -nobram
        do not use block RAM cells in output netlist
    -nolutram
        do not use distributed RAM cells in output netlist
    -nosrl
        do not use distributed SRL cells in output netlist
    -nocarry
        do not use XORCY/MUXCY/CARRY4 cells in output netlist
    -nowidelut
        do not use MUXF[5-9] resources to implement LUTs larger
        than native for
        the target
    -nodsp
        do not use DSP48*s to implement multipliers and
        associated logic
    -noiopad
        disable I/O buffer insertion (useful for hierarchical or
        out-of-context flows)
    -noclkbuf
        disable automatic clock buffer insertion
    -uram
        infer URAM288s for large memories (xcup only)
    -widemux <int>
        enable inference of hard multiplexer resources
        (MUXF[78]) for muxes at
        or above this number of inputs (minimum value 2,
        recommended value >= 5)
        default: 0 (no inference)
    -json <file>
        write the design to the specified JSON file. writing of
        an output file
        is omitted if this parameter is not specified.
    -run <from_label>
        : only run the commands between the labels (see below).<to_label>
        an empty
        from label is synonymous to 'begin', and empty to label
        is
        synonymous to the end of the command list.
    -flatten
        flatten design before synthesis
    -dff
        run 'abc9' with -dff option
```

The following commands are executed by this synthesis command:
```
begin:
    read_verilog -lib -specify -DTIMING
        = 1 +/xilinx/cells_sim.v
    read_verilog -lib
        +/xilinx/cells_xtra.v
    hierarchy -check -auto-top
prepare:
    proc
    check
    flatten (with '-flatten')
    tribuf -logic
    deminout
    opt_expr
    check
    opt_clean
```

```
    opt -nodffe -nosdff
    fsm
    opt
    wreduce [-keepdc]
        (option for '-widemux')
    peepopt
    opt_clean
    muxpack ('-widemux' only)
    pmux2shiftx (skip if '-nosrl' and '-widemux=0')
    clean (skip if '-nosrl' and '-widemux=0')
    sort
map_dsp: (skip if '-nodsp')
    memory_dff
    alumacc -macc-only
    maccmap -unmap
    opt_clean
    techmap -map +/mul2dsp.v
        -map +/xilinx/{family}_dsp_map.v { options }
    select a: mul2dsp
    setattr -unset mul2dsp
    opt_expr -fine
    wreduce
    select -clear
    xilinx_dsp -family
        <family>
    chtype -set $mul
        t: $__soft_mul
coarse:
    techmap -map +/cmp2lut.v
        -map +/cmp2lcu.v -D LUT_WIDTH= [46]
    alumacc
    share
    opt
    memory -nomap
    opt_clean
map_memory:
    memory_libmap [. . .]
    techmap -map +/xilinx/lutrams_<family>_map.v
    techmap -map +/xilinx/brams_<family>_map.v
map_ffram:
    opt -fast -full
    memory_map
fine:
    simplemap t: $mux ('-widemux' only)
    muxcover < internal options > ('-widemux' only)
    opt -full
    xilinx_srl -variable -minlen
        3 (skip if '-nosrl')
    techmap -map +/techmap.v
        -D LUT_SIZE= [46] [-map +/xilinx/mux_map.v] -map +/
  xilinx/arith_map.v
    opt -fast
map_cells:
```

```
    iopadmap -bits -outpad
        OBUF I:O -inpad IBUF O:I -toutpad OBUFT ~ T:I:O -
  tinoutpad IOBUF ~ T:O:I:IO A: top (skip if '-noiopad')
    techmap -map +/techmap.v
        -map +/xilinx/cells_map.v
    clean
map_ffs:
    dfflegalize -cell
        $_DFFE_ ? P ? P_ 01 -cell $_SDFFE_ ? P ? P_ 01 -cell $_DLATCH_ ? P ? _
  01 (for xc6v, xc7, xcu, xcup)
    zinit -all w: * t:
        $_SDFFE_ * ('-dff' only)
    techmap -map +/xilinx/ff_map.v
map_luts:
    opt_expr -mux_undef -noclkinv
    abc9 -luts 2: 2, 3,
        6: 5 [, 10, 20 ] [-dff ] [-D 1] (option for '-nowidelut', '-dff')
    clean
    xilinx_srl -fixed -minlen
        3 (skip if '-nosrl')
    techmap -map +/xilinx/lut_map.v
        -map +/xilinx/cells_map.v -D LUT_WIDTH= [46]
    xilinx_dffopt [-lut4
        ]
    opt_lut_ins -tech
        xilinx
finalize:
    clkbufmap -buf BUFG O:I
        (skip if '-noclkbuf')
    extractinv -inv INV O:I
        (only if '-ise')
    clean
check:
    hierarchy -check
    stat -tech xilinx
    check -noinit
    blackbox= A: whitebox
edif:
    write_edif -pvector
        bra
blif:
    write_blif
json:
    write_json < file-name >
```

**Note:**
Help text automatically generated from `techlibs/xilinx/synth_xilinx.cc:31`

#### xilinx_dffopt - Xilinx: optimize FF control signal usage (p.676)

`yosys> help xilinx_dffopt`

```
xilinx_dffopt [options] [selection]
Converts hardware clock enable and set/reset signals on FFs to emulation
using LUTs, if doing so would improve area. Operates on post-techmap Xilinx
cells (LUT*, FD*).
    -lut4
        Assume a LUT4-based device (instead of a LUT6-based
        device).
```

**Note:**
Help text automatically generated from `techlibs/xilinx/xilinx_dffopt.cc:101`

#### xilinx_dsp - Xilinx: pack resources into DSPs (p.677)

`yosys> help xilinx_dsp`

```
xilinx_dsp [options] [selection]
Pack input registers (A2, A1, B2, B1, C, D, AD; with optional enable/reset),
pipeline registers (M; with optional enable/reset), output registers (P; with
optional enable/reset), pre-adder and/or post-adder into Xilinx DSP resources.
Multiply-accumulate operations using the post-adder with feedback on the 'C'
input will be folded into the DSP. In this scenario only, the 'C' input can be
used to override the current accumulation result with a new value, which will
be added to the multiplier result to form the next accumulation result.
Use of the dedicated 'PCOUT' -> 'PCIN' cascade path is detected for 'P' -> 'C'
connections (optionally, where 'P' is right-shifted by 17-bits and used as an
input to the post-adder -- a pattern common for summing partial products to
implement wide multipliers). Limited support also exists for similar cascading
for A and B using '[AB]COUT' -> '[AB]CIN'. Currently, cascade chains are limited
to a maximum length of 20 cells, corresponding to the smallest Xilinx 7 Series
device.
This pass is a no-op if the scratchpad variable 'xilinx_dsp.multonly' is set
to 1.
Experimental feature: addition/subtractions less than 12 or 24 bits with the
'(* use_dsp="simd" *)' attribute attached to the output wire or attached to
the add/subtract operator will cause those operations to be implemented using
the 'SIMD' feature of DSPs.
Experimental feature: the presence of a `$ge' cell attached to the registered
P output implementing the operation "(P >= <power-of-2>)" will be transformed
into using the DSP48E1's pattern detector feature for overflow detection.
    -family { xcup | xcu
        | select the family to target xc7 | xc6v | xc5v | xc4v | xc6s | xc3sda }
        default: xc7
```

**Note:**
Help text automatically generated from `techlibs/xilinx/xilinx_dsp.cc:746`

#### xilinx_srl - Xilinx shift register extraction (p.678)

`yosys> help xilinx_srl`

```
xilinx_srl [options] [selection]
This pass converts chains of built-in flops (bit-level: $_DFF_[NP]_, $_DFFE_*
and word-level: $dff, $dffe) as well as Xilinx flops (FDRE, FDRE_1) into a
$__XILINX_SHREG cell. Chains must be of the same cell type, clock, clock
polarity, enable, and enable polarity (where relevant).
Flops with resets cannot be mapped to Xilinx devices and will not be inferred.
    -minlen N
        min length of shift register (default = 3)
    -fixed
        infer fixed-length shift registers.
    -variable
        infer variable-length shift registers (i.e. fixed-
        length shifts where
        each element also fans-out to a $shiftx cell).
```

**Note:**
Help text automatically generated from `techlibs/xilinx/xilinx_srl.cc:188`

### 10.1.8 Internal commands for developers (p.678)


#### example_dt - drivertools example (p.678)

`yosys> help example_dt`

**Warning:**
This command is intended for internal developer use only
```
TODO: add help message
```

**Note:**
Help text automatically generated from `passes/cmds/example_dt.cc:24`
