# Chapter 2: Getting Started with Yosys

## Section Contents

- [Getting started with Yosys (p.13)](#getting-started-with-yosys-p13)
- [2.1 Installation (p.13)](#21-installation-p13)
  - [2.1.1 CAD suite(s) (p.13)](#211-cad-suites-p13)
    - [Targeted architectures (p.13)](#targeted-architectures-p13)
  - [2.1.2 Building from source (p.14)](#212-building-from-source-p14)
    - [Supported platforms (p.14)](#supported-platforms-p14)
    - [Build prerequisites (p.14)](#build-prerequisites-p14)
    - [Build configuration (p.15)](#build-configuration-p15)
    - [Running the build system (p.16)](#running-the-build-system-p16)
  - [2.1.3 Source tree and build system (p.17)](#213-source-tree-and-build-system-p17)
- [2.2 Synthesis starter (p.17)](#22-synthesis-starter-p17)
  - [2.2.1 Demo design (p.18)](#221-demo-design-p18)
  - [2.2.2 Loading the design (p.19)](#222-loading-the-design-p19)
  - [2.2.3 Elaboration (p.20)](#223-elaboration-p20)
    - [The addr_gen module (p.20)](#the-addr_gen-module-p20)
    - [The full example (p.23)](#the-full-example-p23)
  - [2.2.4 Flattening (p.25)](#224-flattening-p25)
  - [2.2.5 The coarse-grain representation (p.27)](#225-the-coarse-grain-representation-p27)
    - [Part 1 (p.27)](#part-1-p27)
    - [Part 2 (p.28)](#part-2-p28)
    - [Part 3 (p.31)](#part-3-p31)
    - [Part 4 (p.32)](#part-4-p32)
    - [Final note (p.33)](#final-note-p33)
  - [2.2.6 Hardware mapping (p.33)](#226-hardware-mapping-p33)
    - [Memory blocks (p.34)](#memory-blocks-p34)
    - [Arithmetic (p.38)](#arithmetic-p38)
    - [Flip-flops (p.39)](#flip-flops-p39)
    - [LUTs (p.40)](#luts-p40)
    - [Other cells (p.41)](#other-cells-p41)
  - [2.2.7 Final steps (p.41)](#227-final-steps-p41)
    - [Synthesis output (p.43)](#synthesis-output-p43)
- [2.3 Scripting in Yosys (p.43)](#23-scripting-in-yosys-p43)
  - [2.3.1 Script parsing (p.43)](#231-script-parsing-p43)
  - [2.3.2 The synthesis starter script (p.44)](#232-the-synthesis-starter-script-p44)
    - [Selections intro (p.45)](#selections-intro-p45)
    - [Displaying schematics (p.46)](#displaying-schematics-p46)

---


# Getting started with Yosys (p.13)

This section covers how to get started with Yosys, from installation to a guided walkthrough of synthesizing
a design for hardware, and finishing with an introduction to writing re-usable Yosys scripts.

## 2.1 Installation (p.13)

This document will guide you through the process of installing Yosys.

### 2.1.1 CAD suite(s) (p.13)

Yosys is part of the Tabby CAD Suite and the OSS CAD Suite ! The easiest way to use yosys is to install
the binary software suite, which contains all required dependencies and related tools.
- Contact YosysHQ for a Tabby CAD Suite Evaluation License and download link
- OR go to https://github.com/YosysHQ/oss-cad-suite-build/releases to download the free OSS CAD
Suite
- Follow the Install Instructions on GitHub
Make sure to get a Tabby CAD Suite Evaluation License if you need features such as industry-grade Sys-
temVerilog and VHDL parsers!
For more information about the difference between Tabby CAD Suite and the OSS CAD Suite, please visit
https://www.yosyshq.com/tabby-cad-datasheet
Many Linux distributions also provide Yosys binaries, some more up to date than others. Check with your
package manager!

#### Targeted architectures (p.13)

The OSS CAD Suite releases nightly builds for the following architectures:
- linux-x64 - Most personal Linux based computers
- darwin-x64 - macOS 12 or later with Intel CPU
- darwin-arm64 - macOS 12 or later with M1/M2 CPU
- windows-x64 - Targeted for Windows 10 and 11
- linux-arm64 - Devices such as Raspberry Pi with 64bit OS
For more information about the targeted architectures, and the current build status, check the OSS CAD
Suite git repository.

### 2.1.2 Building from source (p.14)

The Yosys source files can be obtained from the YosysHQ/Yosys git repository. ABC and some of the other
libraries used are included as git submodules. To clone these submodules at the same time, use e.g.:
```
git clone --recurse-submodules https://github.com/YosysHQ/yosys.git # ..or..
git clone https://github.com/YosysHQ/yosys.git
cd yosys
git submodule update --init --recursive
```

**Note:**
As of Yosys v0.47, releases include a `yosys.tar.gz` file which includes all source code and all sub-modules
in a single archive. This can be used as an alternative which does not rely on `git`.

#### Supported platforms (p.14)

The following platforms are supported and regularly tested:
- Linux
- macOS
Other platforms which may work, but instructions may not be up to date and are not regularly tested:
- FreeBSD
- WSL
- Windows with (e.g.) Cygwin

#### Build prerequisites (p.14)

A C++ compiler with C++20 support is required as well as some standard tools such as GNU Flex, GNU
Bison (>=3.8), CMake (>=3.28), Make (or other CMake generator such as Ninja), and Python (>=3.11).
Some additional tools: readline, libffi, Tcl and zlib; will be used if available but are optional. Graphviz and
Xdot are used by the `show` command to display schematics.
Installing all prerequisites:
```
sudo apt-get install gawk git make python3 lld bison clang flex \
   libffi-dev libfl-dev libreadline-dev pkg-config tcl-dev zlib1g-dev \
   graphviz xdot
sudo snap install cmake --classic
sudo apt-get install gawk git cmake make python3 lld bison clang flex \
   libffi-dev libfl-dev libreadline-dev pkg-config tcl-dev zlib1g-dev \
   graphviz xdot
brew tap Homebrew/bundle && brew bundle
sudo port install bison cmake flex readline gawk libffi graphviz \
   pkgconfig python311 zlib tcl
pkg install bison cmake-core flex readline gawk libffi graphviz \
   pkgconf python311 tcl-wrapper
nix-shell
```

enters a shell with all prerequisites, using the nixpkgs revision pinned in `flake.lock`. To have direnv load
it automatically, put `use nix` in`.envrc`. `nix develop` gives the same shell, but first copies the source tree
including all submodules into the Nix store.
Use the following command to install all prerequisites, or select these additional packages:
```
setup-x86_64.exe -q --packages=bison,flex,gcc-core,gcc-g++,git,libffi-devel,libreadline-
  devel,cmake,make,pkg-config,python3,tcl-devel,zlib-devel
```

**Warning:**
As of this writing, Cygwin only supports up to Python 3.9.16 while the minimum required version of
Python is 3.11. This means that Cygwin is not compatible with many of the Python-based frontends.
While this does not currently prevent Yosys itself from working, no guarantees are made for continued
support. You may also need to specify `CXXSTD=gnu++20` to resolve missing `strdup` function when using
gcc. It is instead recommended to use Windows Subsystem for Linux (WSL) and follow the instructions
for Ubuntu.

#### Build configuration (p.15)

The Yosys build is configured via CMake, and uses a number of variables which influence the build process.
When setting one-off variables, CMake provides the `-D <var>=<value>` command line option. For example,
disabling zlib support:
```
cmake -B build . -DYOSYS_WITHOUT_ZLIB=ON
```

**Warning:**
Yosys does not support in-tree builds. If calling `cmake` from the root `yosys` directory the `-B` option must
be provided.
For a more persistent configuration, we recommend creating and using a `CMakeUserPresets.json` file
in the root `yosys` directory. Below is an example file which has two configurations, one enables ccache
and sets the default compiler to clang when calling `cmake --preset clang`, and the other disables zlib
support when calling `cmake --preset without_zlib` This can be used instead of manually specifying
`-DYOSYS_WITHOUT_ZLIB=ON`:
Listing 2.1: CMakeUserPresets.json
```
{
   "version": 1,
   "configurePresets" : [
      {
                     "name": "clang",
                     "inherits": "default",
                     "generator": "Unix Makefiles",
                     "cacheVariables" : {
                            "CMAKE_C_COMPILER": "clang",
                            "CMAKE_CXX_COMPILER": "clang++",
```

```
                            "YOSYS_COMPILER_LAUNCHER": "ccache"
                     }
             },
             {
                     "name": "without_zlib",
                     "inherits": "clang",
                     "cacheVariables" : {
                            "YOSYS_WITHOUT_ZLIB": "ON"
                     }
             }
   ]
}
```

Once generated, available build variables can be inspected and modified with `ccmake` or opening the generated
`build/CMakeCache.txt` file:
```
ccmake build #..or..
vi build/CMakeCache.txt
```

If you have clang, and (a compatible version of) `ld.lld` available in PATH, it’s recommended to speed up
incremental builds with lld by enabling LTO with `CMAKE_INTERPROCEDURAL_OPTIMIZATION=ON`. On macOS,
LTO requires using clang from homebrew rather than clang from xcode. For example:
```
cmake -B build . -DCMAKE_INTERPROCEDURAL_OPTIMIZATION=ON \
   -DCMAKE_C_COMPILER=$(brew --prefix)/opt/llvm/bin/clang \
   -DCMAKE_CXX_COMPILER=$(brew --prefix)/opt/llvm/bin/clang++
```

This is also available with a preset:
```
cmake --preset lto
```

By default, building (and installing) Yosys will build (and install) ABC, using `yosys-abc` as the executable
name. To use an existing ABC executable instead, set the `YOSYS_ABC_EXECUTABLE` CMake variable to point
to the desired executable.

#### Running the build system (p.16)

To quickly install Yosys with default settings, call the following commands from the root `yosys` directory:
```
cmake --preset release --fresh
cmake --build build-rel --config Release --parallel $(nproc)
sudo cmake --install build-rel --strip
```

To use an existing configuration, use the `--build` option, e.g:
```
cmake --preset default
ccmake build # modify configuration
cmake --build build
```

**See also:**
Refer to Testing Yosys for details on testing Yosys once compiled.

### 2.1.3 Source tree and build system (p.17)

The Yosys source tree is organized into the following top-level directories:
```
backends/
```

This directory contains a subdirectory for each of the backend modules.
```
cmake/
```

Additional`.cmake` files used by CMake during build generation.
```
docs/
```

Contains the source for this documentation, including images and sample code.
```
examples/
```

Contains example code for using Yosys with some other tools including a demo of the Yosys Python
api, and synthesizing for various toolchains such as Intel and Anlogic.
```
frontends/
```

This directory contains a subdirectory for each of the frontend modules.
```
kernel/
```

This directory contains all the core functionality of Yosys. This includes the functions and definitions
for working with the RTLIL data structures (`rtlil. h|cc`), the `main()` function (`driver.cc`), the
internal framework for generating log messages (`log. h|cc`), the internal framework for registering and
calling passes (`register. h|cc`), some core commands that are not really passes (`select.cc`, `show.cc`,
. . . ) and a couple of other small utility libraries.
```
libs/
```

Libraries packaged with Yosys builds are contained in this folder. See Auxiliary libraries.
```
misc/
```

Other miscellany which doesn’t fit anywhere else.
```
passes/
```

This directory contains a subdirectory for each pass or group of passes. For example as of this writ-
ing the directory `passes/hierarchy/`contains the code for three passes: `hierarchy`, `submod`, and
`uniquify`.
```
pyosys/
```

Contains the scripts and wrappers necessary for building Pyosys.
```
techlibs/
```

This directory contains simulation models and standard implementations for the cells from the internal
cell library.
```
tests/
```

This directory contains the suite of unit tests and regression tests used by Yosys. See Testing Yosys.

## 2.2 Synthesis starter (p.17)

This page will be a guided walkthrough of the prepackaged iCE40 FPGA synthesis script - `synth_ice40`.
We will take a simple design through each step, looking at the commands being called and what they do
to the design. While `synth_ice40` is specific to the iCE40 platform, most of the operations we will be
discussing are common across the majority of FPGA synthesis scripts. Thus, this document will provide a
good foundational understanding of how synthesis in Yosys is performed, regardless of the actual architecture
being used.
**See also:**
Advanced usage docs for Synth commands

### 2.2.1 Demo design (p.18)

First, let’s quickly look at the design we’ll be synthesizing:
Listing 2.2: `fifo.v`
```verilog
// address generator/counter
module addr_gen
#(parameter MAX_DATA= 256,
        localparam AWIDTH= $clog2(MAX_DATA)
) (input en, clk, rst,
        output reg [AWIDTH -1: 0 ] addr
);
        initial addr= 0;
        // async reset
        // increment address when enabled
        always @(posedge clk or posedge rst)
                if (rst)
                        addr <= 0;
                else if (en) begin
                        if ({ '0 , addr} == MAX_DATA -1)
                               addr <= 0;
                        else
                               addr <= addr + 1;
                end
endmodule //addr_gen
// Define our top level fifo entity
module fifo
#(parameter MAX_DATA= 256,
        localparam AWIDTH= $clog2(MAX_DATA)
) (input wen, ren, clk, rst,
        input [7: 0 ] wdata,
        output reg [7: 0 ] rdata,
        output reg [AWIDTH: 0 ] count
);
        // fifo storage
        // sync read before write
        wire [AWIDTH -1: 0 ] waddr, raddr;
        reg [7: 0 ] data [MAX_DATA -1: 0 ];
        always @(posedge clk) begin
                if (wen)
                        data[waddr] <= wdata;
                rdata <= data[raddr];
        end // storage
        // addr_gen for both write and read addresses
        addr_gen #(.MAX_DATA(MAX_DATA))
```

```
        fifo_writer (
                .en (wen),
                .clk (clk),
                .rst (rst),
                .addr (waddr)
        );
        addr_gen #(.MAX_DATA(MAX_DATA))
        fifo_reader (
                .en (ren),
                .clk (clk),
                .rst (rst),
                .addr (raddr)
        );
        // status signals
        initial count= 0;
        always @(posedge clk or posedge rst) begin
                if (rst)
                        count <= 0;
                else if (wen && ! ren)
                        count <= count + 1;
                else if (ren && ! wen)
                        count <= count -1;
        end
endmodule
```

While the open source `read_verilog` frontend generally does a pretty good job at processing valid Verilog
input, it does not provide very good error handling or reporting. Using an external tool such as verilator
before running Yosys is highly recommended. We can quickly check the Verilog syntax of our design by
calling `verilator --lint-only fifo.v`.

### 2.2.2 Loading the design (p.19)

Let’s load the design into Yosys. From the command line, we can call `yosys fifo.v`. This will open an
interactive Yosys shell session and immediately parse the code from fifo.v and convert it into an Abstract
Syntax Tree (AST). If you are interested in how this happens, there is more information in the document,
The Verilog and AST frontends. For now, suffice it to say that we do this to simplify further processing of
the design. You should see something like the following:
```
$yosys fifo.v
-- Parsing `fifo.v' using frontend ` -vlog2k' --
1. Executing Verilog-2005 frontend: fifo.v
Parsing Verilog input from `fifo.v' to AST representation.
Storing AST representation for module `$abstract\addr_gen'.
Storing AST representation for module `$abstract\fifo'.
Successfully finished Verilog frontend.
```

**See also:**
Advanced usage docs for Loading a design

### 2.2.3 Elaboration (p.20)

Now that we are in the interactive shell, we can call Yosys commands directly. Our overall goal is to call
`synth_ice40 -top fifo`, but for now we can run each of the commands individually for a better sense of
how each part contributes to the flow. We will also start with just a single module; `addr_gen`.
At the bottom of the `help` output for `synth_ice40` is the complete list of commands called by this script.
Let’s start with the section labeled `begin`:
Listing 2.3: `begin` section
```
read_verilog -D ICE40_HX -lib -specify -DTIMING= 1 +/ice40/cells_sim.v
hierarchy -check -top <top>
proc
```

`read_verilog -D ICE40_HX -lib -specify -DTIMING = 1 +/ice40/cells_sim.v` loads the iCE40 cell
models which allows us to include platform specific IP blocks in our design. PLLs are a common exam-
ple of this, where we might need to reference `SB_PLL40_CORE` directly rather than being able to rely on
mapping passes later. Since our simple design doesn’t use any of these IP blocks, we can skip this command
for now. Because these cell models will also be needed once we start mapping to hardware we will still need
to load them later.
**Note:**
`+/`is a dynamic reference to the Yosys `share` directory. By default, this is `/usr/local/share/yosys`. If
using a locally built version of Yosys from the source directory, this will be the `share` folder in the same
directory.

#### The addr_gen module (p.20)

Since we’re just getting started, let’s instead begin with `hierarchy -top addr_gen`. This command declares
that the top level module is `addr_gen`, and everything else can be discarded.
Listing 2.4: `addr_gen` module source
```
module addr_gen
#(parameter MAX_DATA= 256,
        localparam AWIDTH= $clog2(MAX_DATA)
) (input en, clk, rst,
        output reg [AWIDTH -1: 0 ] addr
);
        initial addr= 0;
        // async reset
        // increment address when enabled
        always @(posedge clk or posedge rst)
                if (rst)
                        addr <= 0;
                else if (en) begin
```

```
                        if ({ '0 , addr} == MAX_DATA -1)
                               addr <= 0;
                        else
                               addr <= addr + 1;
                end
endmodule //addr_gen
```

**Note:**
`hierarchy` should always be the first command after the design has been read. By specifying the top
module, `hierarchy` will also set the `(* top *)` attribute on it. This is used by other commands that
need to know which module is the top.
Listing 2.5: `hierarchy -top addr_gen` output
```
yosys> hierarchy -top addr_gen
2. Executing HIERARCHY pass (managing design hierarchy).
3. Executing AST frontend in derive mode using pre-parsed AST for module `\addr_gen'.
Generating RTLIL representation for module `\addr_gen'.
3.1. Analyzing design hierarchy..
Top module: \addr_gen
3.2. Analyzing design hierarchy..
Top module: \addr_gen
Removing unused module `$abstract\fifo'.
Removing unused module `$abstract\addr_gen'.
Removed 2 unused modules.
```

Our `addr_gen` circuit now looks like this:
Simple operations like `addr + 1` and `addr == MAX_DATA-1` can be extracted from our `always @` block in
addr_gen module source. This gives us the highlighted `$add` and `$eq` cells we see. But control logic (like
the `if .. else`) and memory elements (like the `addr <= 0`) are not so straightforward. These get put into
“processes”, shown in the schematic as `PROC`. Note how the second line refers to the line numbers of the
start/end of the corresponding `always @` block. In the case of an `initial` block, we instead see the `PROC`
referring to line 0.
To handle these, let us now introduce the next command: proc - translate processes to netlists. `proc` is a
macro command like `synth_ice40`. Rather than modifying the design directly, it instead calls a series of
other commands. In the case of `proc`, these sub-commands work to convert the behavioral logic of processes
into multiplexers and registers. Let’s see what happens when we run it. For now, we will call `proc -noopt`
to prevent some automatic optimizations which would normally happen.
There are now a few new cells from our `always @`, which have been highlighted. The `if` statements are now
modeled with `$mux` cells, while the register uses an `$adff` cell. If we look at the terminal output we can
also see all of the different `proc_*` commands being called. We will look at each of these in more detail in
Converting process blocks.
Notice how in the top left of addr_gen module after proc -noopt we have a floating wire, generated from the
initial assignment of 0 to the `addr` wire. However, this initial assignment is not synthesizable, so this will
0 -> 31:8
A $2
7:0 - 7:0 Y
B $eq
255
rst
clk
PROC $1
en
ﬁ fo.v:12.2-20.6
PROC $4
addr
ﬁ fo.v:8.9-8.9
A $3
Y 7:0 - 7:0
1 B $add
Fig. 2.1: `addr_gen` module after `hierarchy`
8'00000000 $1 ╲ addr[7:0]
addr rst A $reduce_or $10 Y ARST
A $3 CLK $12 Q
1 B $add Y 7:0 - 7:0 D $ad ﬀ
A A clk
8'00000000 B $6 Y B $8 Y $0 ╲ addr[7:0]
0 -> 31:8 A S $mux $mux
7:0 - 7:0 $eq $2 Y S
B
255 en
Fig. 2.2: `addr_gen` module after `proc -noopt`
need to be cleaned up before we can generate the physical hardware. We can do this now by calling `clean`.
We’re also going to call `opt_expr` now, which would normally be called at the end of `proc`. We can call
both commands at the same time by separating them with a colon and space: `opt_expr``; clean`.
rst
ARST
CLK $12 Q
$ad ﬀ
addr clk D
A $3 7:0 - 7:0
$add Y A A
1 B $6 $8
B $mux Y B $mux Y
8'00000000 S S
A $2
$eq Y
8'11111111 B en
Fig. 2.3: `addr_gen` module after `opt_expr``; clean`
You may also notice that the highlighted `$eq` cell input of `255` has changed to `8'11111111`. Constant values
are presented in the format `<bit_width>'<bits>`, with 32-bit values instead using the decimal number.
This indicates that the constant input has been reduced from 32-bit wide to 8-bit wide. This is a side-effect
of running `opt_expr`, which performs constant folding and simple expression rewriting. For more on why
this happens, refer to Optimization passes and the section on opt_expr.
**Note:**
clean - remove unused cells and wires can also be called with two semicolons after any command, for
example we could have called `opt_expr``;;` instead of `opt_expr``; clean`. You may notice some scripts will
end each line with`;;`. It is beneficial to run `clean` before inspecting intermediate products to remove
disconnected parts of the circuit which have been left over, and in some cases can reduce the processing
required in subsequent commands.
**See also:**
Advanced usage docs for
- Converting process blocks
- Optimization passes

#### The full example (p.23)

Let’s now go back and check on our full design by using `hierarchy -check -top fifo`. By passing the
`-check` option there we are also telling the `hierarchy` command that if the design includes any non-blackbox
modules without an implementation it should return an error.
Note that if we tried to run this command now then we would get an error. This is because we already
removed all of the modules other than `addr_gen`. We could restart our shell session, but instead let’s use
two new commands:
- design - save, restore and reset current design, and
- read_verilog - read modules from Verilog file.
Listing 2.6: reloading `fifo.v` and running `hierarchy -check`
```verilog
                 -top fifo
yosys> design -reset
yosys> read_verilog fifo.v
11. Executing Verilog-2005 frontend: fifo.v
Parsing Verilog input from `fifo.v' to AST representation.
Generating RTLIL representation for module `\addr_gen'.
Generating RTLIL representation for module `\fifo'.
Successfully finished Verilog frontend.
yosys> hierarchy -check -top fifo
12. Executing HIERARCHY pass (managing design hierarchy).
12.1. Analyzing design hierarchy..
Top module: \fifo
Used module: \addr_gen
Parameter \MAX_DATA = 256
12.2. Executing AST frontend in derive mode using pre-parsed AST for module `\addr_gen'.
Parameter \MAX_DATA = 256
Generating RTLIL representation for module `$paramod\addr_gen\MAX_DATA=s32
  '00000000000000000000000100000000'.
Parameter \MAX_DATA = 256
Found cached RTLIL representation for module `$paramod\addr_gen\MAX_DATA=s32
  '00000000000000000000000100000000'.
12.3. Analyzing design hierarchy..
Top module: \fifo
Used module: $paramod\addr_gen\MAX_DATA=s32'00000000000000000000000100000000
12.4. Analyzing design hierarchy..
Top module: \fifo
Used module: $paramod\addr_gen\MAX_DATA=s32'00000000000000000000000100000000
Removing unused module `\addr_gen'.
Removed 1 unused modules.
```

Notice how this time we didn’t see any of those `$abstract` modules? That’s because when we ran `yosys`
`fifo.v`, the first command Yosys called was `read_verilog -defer fifo.v`. The `-defer` option there
tells `read_verilog` only read the abstract syntax tree and defer actual compilation to a later `hierarchy`
command. This is useful in cases where the default parameters of modules yield invalid code which is not
synthesizable. This is why Yosys defers compilation automatically and is one of the reasons why hierarchy
should always be the first command after loading the design. If we know that our design won’t run into this
issue, we can skip the `-defer`.
**Note:**
The number before a command’s output increments with each command run. Don’t worry if your numbers
don’t match ours! The output you are seeing comes from the same script that was used to generate the
images in this document, included in the source as `fifo.ys`. There are extra commands being run which
you don’t see, but feel free to try them yourself, or play around with different commands. You can always
start over with a clean slate by calling `exit` or hitting `ctrl` + `d` (i.e. EOF) and re-launching the Yosys
interactive terminal. `ctrl` + `c` (i.e. SIGINT) will also end the terminal session but will return an error
code rather than exiting gracefully.
We can also run `proc` now to finish off the full begin section. Because the design schematic is quite large,
we will be showing just the data path for the `rdata` output. If you would like to see the entire design for
yourself, you can do so with show - generate schematics using graphviz. Note that the `show` command only
works with a single module, so you may need to call it with `show fifo`. Displaying schematics section in
Scripting in Yosys has more on how to use `show`.
clk
clk CLK $48 Q rdata
ren en ﬁ fo_reader addr raddr ADDR D $d ﬀ
$paramod ╲ addr_gen ╲ MAX_DATA=s32'00000000000000000000000100000000 $ ╲ data
rst CLK $memrd DATA
rst 1'x EN
1'x
Fig. 2.4: `rdata` output after `proc`
The highlighted `fifo_reader` block contains an instance of the addr_gen module after proc -noopt that we
looked at earlier. Notice how the type is shown as `$paramod\\addr_gen\\MAX_DATA=s32'...`. This is a
“parametric module”: an instance of the `addr_gen` module with the `MAX_DATA` parameter set to the given
value.
The other highlighted block is a `$memrd` cell. At this stage of synthesis we don’t yet know what type of
memory is going to be implemented, but we do know that `rdata <= data[raddr];` could be implemented
as a read from memory. Note that the `$memrd` cell here is asynchronous, with both the clock and enable
signal undefined; shown with the `1'x` inputs.
**See also:**
Advanced usage docs for Converting process blocks

### 2.2.4 Flattening (p.25)

At this stage of a synthesis flow there are a few other commands we could run. In `synth_ice40` we get
these:
Listing 2.7: `flatten` section
```
check
flatten
tribuf -logic
deminout
```

We start by runnning `check`. This doesn’t affect the design, but it can identify a few obvious problems
which will cause errors later. Calling it here lets us fail faster rather than wasting time on something we
know is impossible. Next up is `flatten`. Flattening the design like this can allow for optimizations between
modules which would otherwise be missed. Let’s run `flatten``;;` on our design.
Listing 2.8: output of `flatten``;;`
```
yosys> flatten
15. Executing FLATTEN pass (flatten design).
Deleting now unused module $paramod\addr_gen\MAX_DATA=s32
  '00000000000000000000000100000000.
<suppressed ~2 debug messages>
yosys> clean
Removed 3 unused cells and 28 unused wires.
```

rst
ARST
CLK $54 Q
$ad ﬀ
ﬁ fo_reader.addr D
A
A $24 7:0 - 7:0 A B $43 Y
$add Y $41 $mux
1 B B $mux Y S
8'00000000 S
A $23 Y
8'11111111 B $eq ren
clk
ADDR CLK $48 Q
1'x $ ╲ data D $d ﬀ rdata
CLK $memrd DATA
EN
1'x
Fig. 2.5: `rdata` output after `flatten``;;`
The pieces have moved around a bit, but we can see addr_gen module after proc -noopt from earlier has
replaced the `fifo_reader` block in rdata output after proc. We can also see that the `addr` output has been
renamed to `fifo_reader.addr` and merged with the `raddr` wire feeding into the `$memrd` cell. This wire
merging happened during the call to `clean` which we can see in the output of flatten;;.
**Note:**
`flatten` and `clean` would normally be combined into a single `yosys> flatten;;` output, but they
appear separately here as a side effect of using `echo` for generating the terminal style output.
Depending on the target architecture, this stage of synthesis might also see commands such as `tribuf` with
the `-logic` option and `deminout`. These remove tristate and inout constructs respectively, replacing them
with logic suitable for mapping to an FPGA. Since we do not have any such constructs in our example
running these commands does not change our design.

### 2.2.5 The coarse-grain representation (p.27)

At this stage, the design is in coarse-grain representation. It still looks recognizable, and cells are word-
level operators with parametrizable width. This is the stage of synthesis where we do things like const
propagation, expression rewriting, and trimming unused parts of wires.
This is also where we convert our FSMs and hard blocks like DSPs or memories. Such elements have to be
inferred from patterns in the design and there are special passes for each. Detection of these patterns can
also be affected by optimizations and other transformations done previously.
**Note:**
While the iCE40 flow had a flatten section and put `proc` in the begin section, some synthesis scripts will
instead include these in this section.

#### Part 1 (p.27)

In the iCE40 flow, we start with the following commands:
Listing 2.9: `coarse` section (part 1)
```
opt_expr
check
opt_clean
opt -nodffe -nosdff
fsm
opt
```

We’ve already come across `opt_expr` and `check`, and `opt_clean` is the same as `clean` but with more
verbose output. Next up is `opt -nodffe -nosdff` performing a set of simple optimizations on the design.
This command also ensures that only a specific subset of FF types are included, in preparation for the next
command: fsm - extract and optimize finite state machines. Both `opt` and `fsm` are macro commands which
are explored in more detail in Optimization passes and FSM handling respectively.
Up until now, the data path for `rdata` has remained the same since rdata output after flatten;;. However
the next call to `opt` does cause a change. Specifically, the call to `opt_dff` without the `-nodffe -nosdff`
options is able to fold one of the `$mux` cells into the `$adff` to form an `$adffe` cell; highlighted below:
Listing 2.10: output of `opt_dff`
```
yosys> opt_dff
17. Executing OPT_DFF pass (perform DFF optimizations).
Adding EN signal on $procdff$47 ($adff) from module fifo (D = $0\count[8:0], Q = \count).
Adding EN signal on $flatten\fifo_writer.$procdff$54 ($adff) from module fifo (D =
  $flatten\fifo_writer.$procmux$41_Y, Q = \fifo_writer.addr).
Adding EN signal on $flatten\fifo_reader.$procdff$54 ($adff) from module fifo (D =
  $flatten\fifo_reader.$procmux$41_Y, Q = \fifo_reader.addr).
```

**See also:**
Advanced usage docs for
- FSM handling
rst
clk
1'x ADDR CLK $48
$ ╲ data $d ﬀ Q rdata
CLK $memrd DATA D
1'x EN ARST
CLK $62
$ad ﬀ e Q
ﬁ fo_reader.addr D
A $24 7:0 - 7:0 A EN
$add Y $41
1 B B Y
$mux
8'00000000 S
A $23
$eq Y
8'11111111 B ren
Fig. 2.6: `rdata` output after `opt_dff`
- Optimization passes

#### Part 2 (p.28)

The next group of commands performs a series of optimizations:
Listing 2.11: `coarse` section (part 2)
```
wreduce
peepopt
opt_clean
share
techmap
opt_expr
opt_clean
memory_dff
```

First up is wreduce - reduce the word size of operations if possible. If we run this we get the following:
Listing 2.12: output of `wreduce`
```
yosys> wreduce
19. Executing WREDUCE pass (reducing word size of cells).
Removed top 1 bits (of 2) from port B of cell fifo.$auto$simple.cc:214:make_patterns_
  logic$60 ($ne).
Removed top 31 bits (of 32) from port B of cell fifo.$fifo.v:66$add$17 ($add).
Removed top 23 bits (of 32) from port Y of cell fifo.$fifo.v:66$add$17 ($add).
Removed top 31 bits (of 32) from port B of cell fifo.$fifo.v:68$sub$20 ($sub).
Removed top 23 bits (of 32) from port Y of cell fifo.$fifo.v:68$sub$20 ($sub).
Removed top 31 bits (of 32) from port B of cell fifo.$flatten\fifo_writer.$fifo.v:19$add
  $24 ($add).
```

```
Removed top 24 bits (of 32) from port Y of cell fifo.$flatten\fifo_writer.$fifo.v:19$add
  $24 ($add).
Removed cell fifo.$flatten\fifo_writer.$procmux$43 ($mux).
Removed top 31 bits (of 32) from port B of cell fifo.$flatten\fifo_reader.$fifo.v:19$add
  $24 ($add).
Removed top 24 bits (of 32) from port Y of cell fifo.$flatten\fifo_reader.$fifo.v:19$add
  $24 ($add).
Removed cell fifo.$flatten\fifo_reader.$procmux$43 ($mux).
Removed top 24 bits (of 32) from wire fifo.$flatten\fifo_writer.$fifo.v:19$add$24_Y.
Removed top 23 bits (of 32) from wire fifo.$fifo.v:68$sub$20_Y.
Removed top 23 bits (of 32) from wire fifo.$fifo.v:66$add$17_Y.
Removed top 24 bits (of 32) from wire fifo.$flatten\fifo_reader.$fifo.v:19$add$24_Y.
yosys> show -notitle -format dot -prefix rdata_wreduce o:rdata %ci*
20. Generating Graphviz representation of design.
Writing dot description to `rdata_wreduce.dot'.
Dumping selected parts of module fifo to page 1.
yosys> opt_clean
21. Executing OPT_CLEAN pass (remove unused cells and wires).
Finding unused cells or wires in module \fifo..
Removed 0 unused cells and 6 unused wires.
<suppressed ~1 debug messages>
yosys> memory_dff
22. Executing MEMORY_DFF pass (merging $dff cells to $memrd).
Checking read port `\data'[0] in module `\fifo':
    merging output FF to cell.
    Write port 0: non-transparent.
```

Looking at the data path for `rdata`, the most relevant of these width reductions are the ones affecting `fifo.`
`$flatten\fifo_reader.$add$fifo.v`. That is the `$add` cell incrementing the fifo_reader address. We can
look at the schematic and see the output of that cell has now changed.
The next two (new) commands are peepopt - collection of peephole optimizers and share - perform sat-based
resource sharing. Neither of these affect our design, and they’re explored in more detail in Optimization
passes, so let’s skip over them. `techmap -map +/cmp2lut.v -D LUT_WIDTH = 4` optimizes certain comparison
operators by converting them to LUTs instead. The usage of `techmap` is explored more in Technology
mapping.
Our next command to run is memory_dff - merge input/output DFFs into memory read ports.
rst
clk
1'x ADDR CLK $48
$ ╲ data DATA $d ﬀ Q rdata
CLK $memrd D
1'x EN ARST
CLK $62
$ad ﬀ e Q
ﬁ fo_reader.addr D
A $24 7:0 - 7:0 A EN
$add Y 7:0 - 7:0 $41
1'1 B B Y
$mux
8'00000000 S
A $23
8'11111111 B $eq Y ren
Fig. 2.7: `rdata` output after `wreduce`
rst
clk
ADDR
1'0 ARST
CLK $ ╲ data DATA rdata
$memrd_v2
1'1 EN
SRST ARST
1'0 CLK $62
$ad ﬀ e Q
D
ﬁ fo_reader.addr A $24 7:0 - 7:0 A EN
Y 7:0 - 7:0
B $add B $41 Y
1'1 $mux
8'00000000 S
A $23
8'11111111 $eq Y ren
B
Fig. 2.8: `rdata` output after `memory_dff`
Listing 2.13: output of `memory_dff`
```
yosys> memory_dff
22. Executing MEMORY_DFF pass (merging $dff cells to $memrd).
Checking read port `\data'[0] in module `\fifo':
    merging output FF to cell.
    Write port 0: non-transparent.
```

As the title suggests, `memory_dff` has merged the output `$dff` into the `$memrd` cell and converted it to a
`$memrd_v2` (highlighted). This has also connected the `CLK` port to the `clk` input as it is now a synchronous
memory read with appropriate enable (`EN=1'1`) and reset (`ARST=1'0` and `SRST=1'0`) inputs.
**See also:**
Advanced usage docs for
- Optimization passes
- Technology mapping
- Memory handling

#### Part 3 (p.31)

The third part of the `synth_ice40` flow is a series of commands for mapping to DSPs. By default, the
iCE40 flow will not map to the hardware DSP blocks and will only be performed if called with the `-dsp`
flag: `synth_ice40 -dsp`. While our example has nothing that could be mapped to DSPs we can still take
a quick look at the commands here and describe what they do.
Listing 2.14: `coarse` section (part 3)
```
alumacc -macc-only
maccmap -unmap
opt_clean
wreduce t: $mul
techmap
select a: mul2dsp
setattr -unset mul2dsp
opt_expr -fine
wreduce
select -clear
ice40_dsp
chtype -set $mul t: $__soft_mul
```

The first three commands reassociate sums of products. `alumacc -macc-only` collects each chain of `$mul`
and `$add` cells into a single `$macc_v2` cell, and `maccmap -unmap` lowers it straight back to `$mul` and `$add`
cells, but as a chain with the plain addends first, so that every multiplier has an adder of its own for
`ice40_dsp` to absorb. `opt_clean` then removes the original cells.
`wreduce t: $mul` performs width reduction again, this time targetting only cells of type `$mul`. `techmap -map`
`+/mul2dsp.v -map + /``ice40 /``dsp_map.v``. . . -D DSP_NAME = $__MUL16X16` uses `techmap` to map `$mul`
cells to `$__MUL16X16` which are, in turn, mapped to the iCE40 `SB_MAC16`. Any multipliers which aren’t
compatible with conversion to `$__MUL16X16` are relabelled to `$__soft_mul` before `chtype` changes them
back to `$mul`.
During the mul2dsp conversion, some of the intermediate signals are marked with the attribute `mul2dsp`.
By calling `select a: mul2dsp` we restrict the following commands to only operate on the cells and wires
used for these signals. `setattr` removes the now unnecessary `mul2dsp` attribute. `opt_expr` we’ve already
come across for const folding and simple expression rewriting, the `-fine` option just enables more fine-grain
optimizations. Then we perform width reduction a final time and clear the selection.
Finally we have `ice40_dsp`: similar to the `memory_dff` command we saw in the previous section, this
merges any surrounding registers into the `SB_MAC16` cell. This includes not just the input/output registers,
but also pipeline registers and even a post-adder where applicable: turning a multiply + add into a single
multiply-accumulate.
**See also:**
Advanced usage docs for Technology mapping

#### Part 4 (p.32)

That brings us to the fourth and final part for the iCE40 synthesis flow:
Listing 2.15: `coarse` section (part 4)
```
alumacc
opt
memory -nomap [-no-rw-check]
opt_clean
```

Where before each type of arithmetic operation had its own cell, e.g. `$add`, we now want to extract these
into `$alu` and `$macc_v2` cells which can help identify opportunities for reusing logic. We do this by running
`alumacc`, which we can see produce the following changes in our example design:
Listing 2.16: output of `alumacc`
```
yosys> alumacc
24. Executing ALUMACC pass (create $alu and $macc cells).
Extracting $alu and $macc cells in module fifo:
  creating $macc model for $flatten\fifo_writer.$fifo.v:19$add$24 ($add).
  creating $macc model for $flatten\fifo_reader.$fifo.v:19$add$24 ($add).
  creating $macc model for $fifo.v:68$sub$20 ($sub).
  creating $macc model for $fifo.v:66$add$17 ($add).
  creating $alu model for $macc $fifo.v:66$add$17.
  creating $alu model for $macc $fifo.v:68$sub$20.
  creating $alu model for $macc $flatten\fifo_reader.$fifo.v:19$add$24.
  creating $alu model for $macc $flatten\fifo_writer.$fifo.v:19$add$24.
  creating $alu cell for $flatten\fifo_writer.$fifo.v:19$add$24: $auto$alumacc.
  cc:578:replace_alu$76
  creating $alu cell for $flatten\fifo_reader.$fifo.v:19$add$24: $auto$alumacc.
  cc:578:replace_alu$79
  creating $alu cell for $fifo.v:68$sub$20: $auto$alumacc.cc:578:replace_alu$82
  creating $alu cell for $fifo.v:66$add$17: $auto$alumacc.cc:578:replace_alu$85
  created 4 $alu and 0 $macc cells.
```

Once these cells have been inserted, the call to `opt` can combine cells which are now identical but may have
been missed due to e.g. the difference between `$add` and `$sub`.
1'1 A $81
CO
B $79
1'0 $alu X $80
BI
CI Y
1'0 rst
ﬁ fo_reader.addr ARST
7:0 - 7:0
A $23 CLK $62 Q
$eq Y 7:0 - 7:0 D $ad ﬀ e
8'11111111 B
A EN
clk 8'00000000 B $41 Y
$mux
ADDR S
1'0 ARST
CLK $ ╲ data DATA rdata ren
$memrd_v2
1'1 EN
SRST
1'0
Fig. 2.9: `rdata` output after `alumacc`
The other new command in this part is memory - translate memories to basic cells. `memory` is another
macro command which we examine in more detail in Memory handling. For this document, let us focus
just on the step most relevant to our example: `memory_collect`. Up until this point, our memory reads
and our memory writes have been totally disjoint cells; operating on the same memory only in the abstract.
`memory_collect` combines all of the reads and writes for a memory block into a single cell.
Looking at the schematic after running `memory_collect` we see that our `$memrd_v2` cell has been replaced
with a `$mem_v2` cell named `data`, the same name that we used in fifo.v. Where before we had a single set of
signals for address and enable, we now have one set for reading (`RD_*`) and one for writing (`WR_*`), as well
as both `WR_DATA` input and `RD_DATA` output.
**See also:**
Advanced usage docs for
- Optimization passes
- Memory handling

#### Final note (p.33)

Having now reached the end of the the coarse-grain representation, we could also have gotten here by running
`synth_ice40 -top fifo -run``: map_ram` after loading the design. The `-run <from_label>``: <to_label>`
option with an empty `<from_label>` starts from the begin section, while the `<to_label>` runs up to but
including the map_ram section.

### 2.2.6 Hardware mapping (p.33)

The remaining sections each map a different type of hardware and are much more architecture dependent
than the previous sections. As such we will only be looking at each section very briefly.
If you skipped calling `read_verilog -D ICE40_HX -lib -specify -DTIMING = 1 + /``ice40 /``cells_sim.v`
earlier, do it now.
1'1 A CO $81
B $79 X
1'0 BI $alu $80
CI Y rst
1'0
ﬁ fo_reader.addr 7:0 - 7:0 7:0 - 7:0 ARST
A $23 A CLK $62
Y $41 $ad ﬀ e Q
8'11111111 B $eq 8'00000000 B $mux Y D
S EN
1'0
clk RD_ADDR ren
RD_ARST
1'1 RD_CLK
RD_EN
1'0 RD_SRST data RD_DATA rdata
$mem_v2
WR_ADDR
$7 WR_CLK
WR_DATA
$8 WR_EN
$9
Fig. 2.10: `rdata` output after `memory_collect`

#### Memory blocks (p.34)

Mapping to hard memory blocks uses a combination of `memory_libmap` and `techmap`.
Listing 2.17: `map_ram` section
```
memory_libmap
techmap
ice40_braminit
```

The map_ram section converts the generic `$mem_v2` into the iCE40 `SB_RAM40_4K` (highlighted). We can also
see the memory address has been remapped, and the data bits have been reordered (or swizzled). There is
also now a `$mux` cell controlling the value of `rdata`. In fifo.v we wrote our memory as read-before-write,
however the `SB_RAM40_4K` has undefined behaviour when reading from and writing to the same address in
the same cycle. As a result, extra logic is added so that the generated circuit matches the behaviour of the
verilog. Synchronous SDP with undefined collision behavior describes how we could change our verilog to
match our hardware instead.
If we run `memory_libmap` under the `debug` command we can see candidates which were identified for
mapping, along with the costs of each and what logic requires emulation.
```
yosys> debug memory_libmap -lib +/ice40/brams.txt -lib +/ice40/spram.txt -no-auto-huge
4. Executing MEMORY_LIBMAP pass (mapping memories to cells).
Memory fifo.data mapping candidates (post-geometry):
- logic fallback
  - cost: 2048.000000
- $__ICE40_RAM4K_:
  - option HAS_BE 0
```

1'1 A CO $764
B $762 X
1'0 BI $alu $763
CI Y rst
1'0
0 -> 10:9 7:0 - 7:0 7:0 - 7:0 ARST
ﬁ fo_reader.addr 0:0 - 8:8 A CLK $754
0 -> 7:7 8'00000000 B $733 Y D $ad ﬀ e Q
7:1 - 6:0 S $mux EN
A $715 Y
8'11111111 B $eq
$techmap797 ╲ data.0.0.MASK ren
clk MASK
RADDR 14:14 - 7:7
RCLK 6:6 - 6:6
1'1 RCLKE 10:10 - 5:5
RE data.0.0 RDATA 2:2 - 4:4
1'1 WADDR SB_RAM40_4K 12:12 - 3:3 A $795
WCLK 4:4 - 2:2 $786 B $mux Y rdata
$techmap797 ╲ data.0.0.WADDR WCLKE 8:8 - 1:1 S
WDATA 0:0 - 0:0 $793
$782 WE
$techmap797 ╲ data.0.0.WDATA
1'1
Fig. 2.11: `rdata` output after map_ram section
```
  - emulation score: 7
  - replicates (for ports): 1
  - replicates (for data): 1
  - mux score: 0
  - demux score: 0
  - cost: 78.000000
  - abits 11 dbits 2 4 8 16
  - chosen base width 8
  - swizzle 0 1 2 3 4 5 6 7
  - emulate read-first behavior
  - write port 0: port group W
    - widths 2 4 8
  - read port 0: port group R
    - widths 2 4 8 16
    - emulate transparency with write port 0
- $__ICE40_RAM4K_:
  - option HAS_BE 1
  - emulation score: 7
  - replicates (for ports): 1
  - replicates (for data): 1
  - mux score: 0
  - demux score: 0
  - cost: 78.000000
  - abits 11 dbits 2 4 8 16
  - byte width 1
  - chosen base width 8
  - swizzle 0 1 2 3 4 5 6 7
  - emulate read-first behavior
  - write port 0: port group W
```

```
    - widths 16
  - read port 0: port group R
    - widths 2 4 8 16
    - emulate transparency with write port 0
Memory fifo.data mapping candidates (after post-geometry prune):
- logic fallback
  - cost: 2048.000000
- $__ICE40_RAM4K_:
  - option HAS_BE 0
  - emulation score: 7
  - replicates (for ports): 1
  - replicates (for data): 1
  - mux score: 0
  - demux score: 0
  - cost: 78.000000
  - abits 11 dbits 2 4 8 16
  - chosen base width 8
  - swizzle 0 1 2 3 4 5 6 7
  - emulate read-first behavior
  - write port 0: port group W
    - widths 2 4 8
  - read port 0: port group R
    - widths 2 4 8 16
    - emulate transparency with write port 0
mapping memory fifo.data via $__ICE40_RAM4K_
```

The `$__ICE40_RAM4K_` cell is defined in the file `techlibs/ice40/brams.txt`, with the mapping to
`SB_RAM40_4K` done by `techmap` using `techlibs/ice40/brams_map.v`. Any leftover memory cells are then
converted into flip flops (the `logic fallback`) with `memory_map`.
Listing 2.18: `map_ffram` section
```
opt -fast -mux_undef -undriven -fine
memory_map
opt -undriven -fine
```

**Note:**
The visual clutter on the `RDATA` output port (highlighted) is an unfortunate side effect of `opt_clean` on
the swizzled data bits. In connecting the `$mux` input port directly to `RDATA` to reduce the number of
wires, the `$techmap579\data.0.0.RDATA` wire becomes more visually complex.
**See also:**
Advanced usage docs for
- Technology mapping
- Memory handling
$764
1'1 A CO
B $762 X $763
1'0 BI $alu
CI Y 7:0 - 7:0 7:0 - 7:0 rst
1'0
8'00000000 A $733
A $715 Y B $mux Y
8'11111111 B $eq S ARST
CLK $754 Q
ﬁ fo_reader.addr D $ad ﬀ e
16'x EN
0 -> 10:9 ren
0:0 - 8:8
0 -> 7:7 15:15 - 15:15
7:1 - 6:0 14:14 - 7:7
13:13 - 13:13
clk MASK 12:12 - 3:3
RADDR 11:11 - 11:11
1'1 RCLK 10:10 - 5:5
RCLKE 9:9 - 9:9
1'1 RE data.0.0 RDATA 8:8 - 1:1 7:7 - 7:7 7:7 - 14:14
WADDR SB_RAM40_4K 7:7 - 7:7 3:3 - 6:6 6:6 - 12:12
0 -> 10:9 WCLK 6:6 - 6:6 5:5 - 5:5 5:5 - 10:10
$781 [0] 0:0 - 8:8 WCLKE 5:5 - 5:5 1:1 - 4:4 4:4 - 8:8 $techmap797 ╲ data.0.0.RDATA
0 -> 7:7 WDATA 4:4 - 2:2 6:6 - 3:3 3:3 - 6:6
$781 [7:1] 7:1 - 6:0 WE 3:3 - 3:3 2:2 - 2:2 2:2 - 4:4
2:2 - 4:4 4:4 - 1:1 1:1 - 2:2
$782 1:1 - 1:1 0:0 - 0:0 0:0 - 0:0
0:0 - 0:0
$780 [7] X -> 15:15
7:7 - 14:14
$780 [3] X -> 13:13
3:3 - 12:12
X -> 11:11 A
$780 [5] 5:5 - 10:10 $786 $795
X -> 9:9 B $mux Y rdata
$780 [1] 1:1 - 8:8 $793 S
X -> 7:7
$780 [6] 6:6 - 6:6
X -> 5:5
$780 [2] 2:2 - 4:4
X -> 3:3
$780 [4] 4:4 - 2:2
X -> 1:1
$780 [0] 0:0 - 0:0
1'1
Fig. 2.12: `rdata` output after map_ffram section

#### Arithmetic (p.38)

Uses `techmap` to map basic arithmetic logic to hardware. This sees somewhat of an explosion in cells as
multi-bit `$mux` and `$adffe` are replaced with single-bit `$_MUX_` and `$_DFFE_PP0P_` cells, while the `$alu` is
replaced with primitive `$_OR_` and `$_NOT_` gates and a `$lut` cell.
Listing 2.19: `map_gates` section
```
ice40_wrapcarry
techmap
opt -fast
ice40_opt
```

D C $824 Q 0:0 - 6:6
E R $_DFFE_PP0P_
clk 6:6 - 0:0
D C $825 Q 0:0 - 7:7
E R $_DFFE_PP0P_
C D $818 Q
E R $_DFFE_PP0P_ 0 -> 3:3 1'0
6:6 - 0:0 A $_NOT_ $1101 Y A B $_OR_ $955 Y 0:0 - 3:3 0:0 - 0:0 2'10 0:0 - 2:2 1:0 - 1:0 6:6 - 0:0 A B $_MUX_ $969 Y
7:7 - 0:0 A $_NOT_ $1103 Y A B $_OR_ $952 Y 0:0 - 0:0 2:2 - 0:0 A $762.slice[0].carry $lut Y 1'0 S 0:0 - 6:6 0:0 - 0:0
0:0 - 0:0 0:0 - 0:0 A $_NOT_ $1089 Y 0:0 - 0:0 3:3 - 0:0 A B $_OR_ $958 Y 0:0 - 0:0 7:7 - 0:0 A B $_MUX_ $970 Y
7:1 - 6:0 6:0 - 7:1 A $1004 $_NOT_ Y 0:0 - 0:0 0:0 - 1:1 1'0 S 0:0 - 7:7 0:0 - 5:5
ﬁ fo_reader.addr 1:1 - 0:0 0:0 - 0:0 A 1:1 - 0:0 A $_OR_ $957 Y 0:0 - 0:0 0:0 - 0:0 0:0 - 0:0 A B $963 Y 7:7 - 0:0
4:4 - 0:0 A $_NOT_ $1097 Y A B $_OR_ $954 Y 0:0 - 2:2 $786 [0] B $_MUX_ $899 Y B A $960 1'0 S $_MUX_ 0:0 - 0:0
5:5 - 0:0 A $_NOT_ $1008 Y $793 S 1:1 - 0:0 B $_OR_ Y A
2:2 - 0:0 $1093 0:0 - 1:1 5:5 - 0:0 0:0 - 0:0 1:1 - 0:0 B S $_MUX_ $964 Y 0:0 - 1:1
A $_NOT_ Y A B $_OR_ $953 Y $786 [5] A $904 1'0 A C
3:3 - 0:0 A $_NOT_ $1095 Y $793 B S $_MUX_ Y 2:2 - 0:0 B S $_MUX_ $965 Y 0:0 - 2:2 5:5 - 0:0 D E $_DFFE_PP0P_ $823 Q
16'x 1:1 - 0:0 0:0 - 5:5 1'0 A 0:0 - 3:3 R
0 -> 10:9 0:0 - 8:8 A 3:3 - 0:0 B S $_MUX_ $966 Y
0 -> 7:7 7:1 - 6:0 $786 [1] B S $_MUX_ $900 Y A 0:0 - 4:4
$793 0:0 - 1:1 1'0 B S $_MUX_ $967 Y
2:2 - 0:0 4:4 - 0:0
$786 [2] A B $_MUX_ $901 Y 1'0 A B $_MUX_ $968 Y 0:0 - 5:5
$793 S 0:0 - 2:2 5:5 - 0:0 S
6:6 - 0:0 A $905 0:0 - 6:6 rdata
$786 [6] B S $_MUX_ Y
$793 0:0 - 7:7
7:7 - 0:0 A B $906 Y
$786 [7] S $_MUX_
$793 0:0 - 3:3
MASK RADDR 3:3 - 0:0 A $902
1'1 RCLKE RCLK $786 [3] B S $_MUX_ Y
1'1 WADDR RE SB_RAM40_4K data.0.0 RDATA $793 0:0 - 4:4
$782 WCLK WCLKE 4:4 - 0:0 A
1'1 WDATA WE $786 [4] B S $_MUX_ $903 Y
15:15 - 15:15 $793
13:13 - 13:13 14:14 - 7:7
$780 [7] X -> 15:15 7:7 - 14:14 11:11 - 11:11 12:12 - 3:3
$780 [3] X -> 13:13 3:3 - 12:12 10:10 - 5:5 9:9 - 9:9 7:7 - 7:7 7:7 - 14:14
$780 [5] X -> 11:11 5:5 - 10:10 8:8 - 1:1 7:7 - 7:7 3:3 - 6:6 5:5 - 5:5 6:6 - 12:12 5:5 - 10:10
$780 [1] X -> 9:9 1:1 - 8:8 6:6 - 6:6 5:5 - 5:5 1:1 - 4:4 4:4 - 8:8 $techmap797 ╲ data.0.0.RDATA
$780 [6] X -> 7:7 6:6 - 6:6 4:4 - 2:2 3:3 - 3:3 6:6 - 3:3 2:2 - 2:2 3:3 - 6:6 2:2 - 4:4
$780 [2] X -> 5:5 2:2 - 4:4 2:2 - 4:4 1:1 - 1:1 4:4 - 1:1 0:0 - 0:0 1:1 - 2:2 0:0 - 0:0
$780 [4] X -> 3:3 4:4 - 2:2 0:0 - 0:0
$780 [0] X -> 1:1 0:0 - 0:0
2:2 - 0:0 0:0 - 2:2
$781 [0] 0 -> 10:9 0:0 - 8:8 3:3 - 0:0
$781 [7:1] 0 -> 7:7 7:1 - 6:0
D C $820 Q 0:0 - 3:3
1:1 - 0:0 E R $_DFFE_PP0P_
rst C
D E $_DFFE_PP0P_ $821 Q
ren R
4:4 - 0:0
0:0 - 1:1
D C $819 Q 0:0 - 4:4
E R $_DFFE_PP0P_
D C $822 Q
E R $_DFFE_PP0P_
Fig. 2.13: `rdata` output after map_gates section
**See also:**
Advanced usage docs for Technology mapping

#### Flip-flops (p.39)

Convert FFs to the types supported in hardware with `dfflegalize`, and then use `techmap` to map them.
In our example, this converts the `$_DFFE_PP0P_` cells to `SB_DFFER`.
We also run `simplemap` here to convert any remaining cells which could not be mapped to hardware into
gate-level primitives. This includes optimizing `$_MUX_` cells where one of the inputs is a constant `1'0`,
replacing it instead with an `$_AND_` cell.
Listing 2.20: `map_ffs` section
```
dfflegalize
techmap
opt_expr -mux_undef
simplemap
ice40_opt -full
```

C D $824 0:0 - 6:6
E R SB_DFFER Q
6:6 - 0:0
C D $825 Q 0:0 - 7:7
E R SB_DFFER
4:4 - 0:0 A $_NOT_ $1097 Y A B $954 $_OR_ Y 0:0 - 2:2 2:2 - 0:0 A $958 A $_AND_ $969 Y
5:5 - 0:0 A $_NOT_ $1008 Y 0:0 - 1:1 A $952 3:3 - 0:0 B $_OR_ Y 0:0 - 1:1 6:6 - 0:0 B 0:0 - 6:6
$1093 B $_OR_ Y 0:0 - 0:0 0:0 - 0:0 A $957 1:1 - 0:0 A B $_AND_ $964 Y 0:0 - 1:1 0:0 - 0:0
2:2 - 0:0 A $_NOT_ Y A B $953 $_OR_ Y 0:0 - 0:0 1:1 - 0:0 B $_OR_ Y 0:0 - 0:0 0:0 - 0:0 A $960 A $965 Y 0:0 - 1:1
3:3 - 0:0 A $_NOT_ $1095 Y 0:0 - 3:3 1:1 - 0:0 B $_OR_ Y 2:2 - 0:0 B $_AND_ 0:0 - 2:2 7:7 - 0:0
1:1 - 0:0 A $_NOT_ $1004 Y 0:0 - 0:0 0:0 - 0:0 A B $_AND_ $970 Y 0:0 - 7:7
6:6 - 0:0 A $1101 Y A $955 7:7 - 0:0 A C
$_NOT_ B $_OR_ Y 7:7 - 0:0 0:0 - 0:0 3:3 - 0:0 B $_AND_ $966 Y 0:0 - 3:3 1:1 - 0:0 D E SB_DFFER $819 Q
ﬁ fo_reader.addr 7:7 - 0:0 A $_NOT_ $1103 Y 6:0 - 7:1 $786 [7] A 4:4 - 0:0 A $967 Y 0:0 - 4:4 R
7:1 - 6:0 B S $_MUX_ $906 Y B $_AND_
0:0 - 0:0 A $_NOT_ $1193 Y 0:0 - 0:0 $793 5:5 - 0:0 A B $_AND_ $968 Y 0:0 - 5:5
clk 0:0 - 0:0 0:0 - 7:7 A $_AND_ $963 Y 0:0 - 0:0
16'x $786 [0] A B $_MUX_ $899 Y B
0 -> 10:9 $793 S
0:0 - 8:8 0 -> 7:7 4:4 - 0:0 0:0 - 0:0
0:0 - 0:0 7:1 - 6:0 $786 [4] A $903
$793 B S $_MUX_ Y
C D $818 Q 1:1 - 0:0 0:0 - 4:4
E R SB_DFFER
$786 [1] A B $_MUX_ $900 Y
$793 S 0:0 - 1:1
2:2 - 0:0 rdata
$786 [2] A B $_MUX_ $901 Y 0:0 - 2:2
$793 S
5:5 - 0:0 A 0:0 - 5:5
$786 [5] B S $_MUX_ $904 Y
$793 0:0 - 6:6
MASK RADDR 6:6 - 0:0 A
1'1 RCLKE RCLK $786 [6] B S $_MUX_ $905 Y
1'1 WADDR RE SB_RAM40_4K data.0.0 RDATA $793 0:0 - 3:3
$782 WCLK WCLKE 3:3 - 0:0 A
1'1 WDATA WE $786 [3] B S $_MUX_ $902 Y
15:15 - 15:15 $793
13:13 - 13:13 14:14 - 7:7
rst $780 [7] X -> 15:15 7:7 - 14:14 11:11 - 11:11 12:12 - 3:3
$780 [3] X -> 13:13 3:3 - 12:12 10:10 - 5:5 9:9 - 9:9
$780 [5] X -> 11:11 5:5 - 10:10 8:8 - 1:1 7:7 - 7:7 7:7 - 7:7 3:3 - 6:6 7:7 - 14:14 6:6 - 12:12
$780 [1] X -> 9:9 1:1 - 8:8 6:6 - 6:6 5:5 - 5:5 5:5 - 5:5 1:1 - 4:4 5:5 - 10:10 4:4 - 8:8
$780 [6] X -> 7:7 4:4 - 2:2 6:6 - 3:3 2:2 - 2:2 3:3 - 6:6 2:2 - 4:4 $techmap797 ╲ data.0.0.RDATA
6:6 - 6:6 X -> 5:5 3:3 - 3:3 2:2 - 4:4 4:4 - 1:1 1:1 - 2:2
$780 [2] 2:2 - 4:4 X -> 3:3 1:1 - 1:1 0:0 - 0:0 0:0 - 0:0 0:0 - 0:0
$780 [4] 4:4 - 2:2 X -> 1:1
$780 [0] 0:0 - 0:0 2:2 - 0:0
3:3 - 0:0 0:0 - 2:2
$781 [0] 0 -> 10:9 0:0 - 8:8 C
$781 [7:1] 0 -> 7:7 7:1 - 6:0 D E SB_DFFER $820 Q
4:4 - 0:0 R 0:0 - 3:3
C D $821 Q
ren E R SB_DFFER
5:5 - 0:0
0:0 - 4:4
C D $822 Q
E R SB_DFFER 0:0 - 5:5
C D $823 Q
E R SB_DFFER
Fig. 2.14: `rdata` output after map_ffs section
**See also:**
Advanced usage docs for Technology mapping

#### LUTs (p.40)

`abc` and `techmap` are used to map LUTs; converting primitive cell types to use `$lut` and `SB_CARRY` cells.
Note that the iCE40 flow uses `abc9` rather than `abc`. For more on what these do, and what the difference
between these two commands are, refer to The ABC toolbox.
Listing 2.21: `map_luts` section
```
check
techmap
simplemap
techmap
read_verilog
abc9
ice40_wrapcarry -unwrap
techmap
clean
opt_lut -tech ice40
```

16'0000000000000000
clk
A $3326 $lut Y C D E SB_DFFER $824 Q
C 0:0 - 3:3 R
rst A $3334 $lut Y C D SB_DFFER $821 Q $3332 C D $822 Q 0:0 - 3:3 A $3328 $lut Y D E R SB_DFFER $823 Q 0:0 - 2:2 0 -> 1:0 CI 0:0 - 3:3 0:0 - 2:2 A $3302 $lut Y D C E SB_DFFER $825 Q $793
C D E SB_DFFER $818 Q A $120 $lut Y 1'0 CI I0 I1 $762.slice[1].carry SB_CARRY CO E R 0:0 - 3:3 A $lut Y E R SB_DFFER CI 0:0 - 2:2 0 -> 1:0 1'0 CI I0 I1 $762.slice[5].carry SB_CARRY CO 1'0 I0 I1 $762.slice[6].carry SB_CARRY CO 0 -> 1:0 R 0 -> 10:9 0:0 - 8:8 $2707 0:0 - 2:2 0:0 - 1:1 0:0 - 0:0 A $3241 Y
R 0:0 - 3:3 0:0 - 3:3 1'0 CI I0 I1 $762.slice[2].carry SB_CARRY CO 0:0 - 3:3 1'0 CI I0 I1 $762.slice[3].carry SB_CARRY CO 0:0 - 2:2 0 -> 1:0 1'0 I0 I1 $762.slice[4].carry SB_CARRY CO 0 -> 7:7 0:0 - 6:6 0:0 - 5:5 0:0 - 4:4 $793 8:8 - 2:2 0:0 - 1:1 $lut
0:0 - 2:2 0 -> 1:0 A $3294 $lut Y C D E SB_DFFER $819 Q 0:0 - 2:2 0 -> 1:0 A $3330 $lut Y C D E SB_DFFER $820 Q 0:0 - 2:2 0 -> 1:0 0:0 - 3:3 0:0 - 2:2 0:0 - 1:1 $2708 $793 0:0 - 0:0 4:4 - 2:2 A $3240 $lut Y 0:0 - 0:0
R R 0:0 - 0:0 1'1 RADDR MASK RCLK $2709 0:0 - 1:1 0:0 - 0:0 A $3239 $lut Y 0:0 - 1:1
1'1 WADDR RCLKE RE SB_RAM40_4K data.0.0 RDATA $793 12:12 - 2:2 0:0 - 1:1 0:0 - 0:0 A $3238 $lut Y 0:0 - 2:2 0:0 - 3:3
ren $o341 $o339 0 -> 15:15 0:0 - 14:14 0 -> 13:13 WCLKE WCLK WDATA WE $2710 $793 2:2 - 2:2 0:0 - 1:1 A $3237 $lut Y 0:0 - 4:4 rdata
$o337 0:0 - 12:12 0 -> 11:11 0:0 - 10:10 $2711 10:10 - 2:2 0:0 - 0:0 A $3236 $lut Y 0:0 - 5:5
$o335 $o333 0 -> 9:9 0:0 - 8:8 0 -> 7:7 $2712 $793 14:14 - 2:2 0:0 - 1:1 0:0 - 0:0 A $3234 $lut Y 0:0 - 7:7
$o331 0:0 - 6:6 0 -> 5:5 0:0 - 4:4 $793 0:0 - 1:1 0:0 - 0:0 $3235 0:0 - 6:6
$o329 0 -> 3:3 0:0 - 2:2 0 -> 1:1 0:0 - 0:0 $2714 $793 6:6 - 2:2 0:0 - 1:1 0:0 - 0:0 A $lut Y
$o327 $o322 0 -> 10:9 $2713
$o320 0:0 - 8:8 0 -> 7:7 0:0 - 6:6
$o319 $o318 0:0 - 5:5 0:0 - 4:4 0:0 - 3:3
$o317 0:0 - 2:2 0:0 - 1:1 0:0 - 0:0
$o316 $o315 $techmap3244 ╲ 1'1 data.0.0.WCLKE
$o314
Fig. 2.15: `rdata` output after map_luts section
Finally we use `techmap` to map the generic `$lut` cells to iCE40 `SB_LUT4` cells.
Listing 2.22: `map_cells` section
```
techmap
clean
```

**See also:**
Advanced usage docs for
- Technology mapping
- The ABC toolbox
16'0000000000000000 1:1 - 0:0 1:1 - 0:0 0:0 - 0:0 1'0 I0 I1 rdata_SB_LUT4_O 1:1 - 0:0 0:0 - 1:1 1:1 - 0:0 0:0 - 1:1 O data.0.0_RDATA_8 data.0.0_RDATA_4 1'0 2:2 - 0:0 0:0 - 0:0 1'0 2:2 - 0:0 0:0 - 0:0 1'0 I0 I1 I2 I3 rdata_SB_LUT4_O_4 I0 I1 I2 I3 rdata_SB_LUT4_O_5 SB_LUT4 0:0 - 7:7 SB_LUT4 O O 0:0 - 3:3
clk 1'0 1'0 1'0 I0 I1 I2 I3 data.0.0_RADDR_2_SB_DFFER_Q_D_SB_LUT4_O SB_LUT4 O data.0.0_RADDR_2_SB_DFFER_Q_D 1'0 CI I0 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CO SB_CARRY CO data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3 0:0 - 2:2 2:2 - 0:0 1'0 CI I0 I1 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI SB_CARRY CO data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO 1'0 1'0 I0 I1 I2 I3 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_LUT4_I3 SB_LUT4 O data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_LUT4_I3_O C D E R data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_LUT4_I3_O_SB_DFFER_D SB_DFFER Q 1'0 I0 I1 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3 O data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O 1'0 1'0 I0 I1 I2 I3 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3 SB_LUT4 O 1'0 1'0 I0 I1 I2 I3 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3 SB_LUT4 O data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O C D E data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O_SB_DFFER_D R SB_DFFER Q 2:2 - 0:0 data.0.0_RDATA 1:1 - 0:0 2:2 - 0:0 1:1 - 0:0 1:1 - 0:0 1:1 - 0:0 I2 I3 SB_LUT4 1:1 - 0:0 1:1 - 0:0 0:0 - 1:1 0:0 - 1:1 0:0 - 1:1 1:1 - 0:0 data.0.0_RDATA_6 data.0.0_RDATA_7 0:0 - 0:0 2:2 - 0:0 2:2 - 7:7 2:2 - 6:6 2:2 - 5:5 2:2 - 4:4 2:2 - 3:3 2:2 - 2:2 2:2 - 1:1 2:2 - 0:0 0:0 - 0:0 1'0 I0 I1 rdata_SB_LUT4_O_6 I2 I3 7:7 - 14:14 6:6 - 12:12 5:5 - 10:10 I0 I1 rdata_SB_LUT4_O_2 SB_LUT4 4:4 - 8:8 3:3 - 6:6 2:2 - 4:4 1:1 - 2:2 0:0 - 0:0 O 0:0 - 2:2 0:0 - 1:1 data.0.0_RDATA_2 0:0 - 5:5 rdata
rst C D E R C D E R data.0.0_RADDR_2_SB_DFFER_Q data.0.0_RADDR_1_SB_DFFER_Q SB_DFFER SB_DFFER Q Q data.0.0_RADDR_2 0:0 - 2:2 0 -> 1:0 0:0 - 2:2 2:2 - 3:3 1:0 - 1:0 data.0.0_RADDR_1 2:2 - 0:0 1'0 2:2 - 0:0 1'0 I1 I0 I1 I2 data.0.0_RADDR_1_SB_DFFER_Q_D_SB_LUT4_O I3 SB_LUT4 O data.0.0_RADDR_1_SB_DFFER_Q_D 0 -> 1:0 2:2 - 3:3 1:0 - 1:0 data.0.0_RADDR 1'0 1'0 2:2 - 0:0 I0 I1 I2 I3 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O SB_LUT4 O data.0.0_RADDR_SB_DFFER_Q_D C D E R data.0.0_RADDR_SB_DFFER_Q 0:0 - 2:2 0 -> 1:0 SB_DFFER Q 0:0 - 2:2 0:0 - 2:2 2:2 - 3:3 1:0 - 1:0 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_LUT4_I3_O_SB_DFFER_D_Q 2:2 - 0:0 1'0 2:2 - 0:0 CI I0 I1 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI SB_CARRY CO data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO 1'0 I2 I3 SB_LUT4 0:0 - 2:2 0 -> 1:0 C D data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O_SB_DFFER_D E R SB_DFFER Q 0:0 - 2:2 2:2 - 3:3 1:0 - 1:0 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O_SB_DFFER_D_Q 2:2 - 0:0 1'0 2:2 - 0:0 CI I0 I1 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI SB_CARRY CO data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO 0:0 - 2:2 0 -> 1:0 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O C D E R data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O_SB_DFFER_D SB_DFFER 2:2 - 3:3 1:0 - 1:0 Q 0:0 - 2:2 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O_SB_DFFER_D_Q 2:2 - 0:0 1'0 2:2 - 0:0 CI I0 I1 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI SB_CARRY CO data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO 0:0 - 2:2 0 -> 1:0 0:0 - 2:2 2:2 - 3:3 1:0 - 1:0 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O_SB_DFFER_D_Q 1'0 2:2 - 0:0 CI I0 I1 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI SB_CARRY CO data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO 1'0 1'0 I0 I1 I2 I3 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3 0:0 - 2:2 0 -> 1:0 SB_LUT4 O data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O C D E R data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O_SB_DFFER_D SB_DFFER Q 2:2 - 3:3 1:0 - 1:0 0:0 - 2:2 data.0.0_RADDR_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O_SB_DFFER_D_Q data.0.0_WDATA_7 data.0.0_WDATA_6 0 -> 10:9 data.0.0_WCLKE 0 -> 15:15 0:0 - 14:14 0 -> 13:13 0:0 - 12:12 0:0 - 8:8 0 -> 7:7 2:2 - 6:6 2:2 - 5:5 2:2 - 4:4 2:2 - 3:3 2:2 - 2:2 2:2 - 1:1 2:2 - 0:0 1'1 1'1 MASK RADDR RCLK RCLKE RE WADDR WCLK WCLKE WDATA WE data.0.0 SB_RAM40_4K RDATA 15:15 - 15:15 14:14 - 2:2 13:13 - 13:13 12:12 - 2:2 11:11 - 11:11 10:10 - 2:2 9:9 - 9:9 8:8 - 2:2 7:7 - 7:7 6:6 - 2:2 5:5 - 5:5 4:4 - 2:2 3:3 - 3:3 2:2 - 2:2 1:1 - 1:1 0:0 - 2:2 1:1 - 0:0 1:1 - 0:0 0:0 - 1:1 0:0 - 1:1 data.0.0_RDATA_5 1:1 - 0:0 data.0.0_RDATA_1 1:1 - 0:0 2:2 - 0:0 0:0 - 0:0 1'0 2:2 - 0:0 1'0 0:0 - 0:0 2:2 - 0:0 1'0 I2 I3 I0 I1 rdata_SB_LUT4_O_1 I2 I3 I0 I1 I2 I3 rdata_SB_LUT4_O_7 I0 SB_LUT4 SB_LUT4 SB_LUT4 O O O 0:0 - 6:6 0:0 - 0:0 0:0 - 4:4
ren data.0.0_WADDR_SB_DFF_Q_D_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CO_CI_SB_CARRY_CO_CI_SB_CARRY_CO_CI_SB_LUT4_I3_O_SB_DFFER_D_Q_SB_DFF_D_Q [0] data.0.0_WADDR_SB_DFF_Q_D_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CI_CO_SB_CARRY_CI_CO_SB_LUT4_I3_O_SB_DFFER_D_Q_SB_DFF_D_Q [1:0] data.0.0_WDATA_5 data.0.0_WDATA_4 data.0.0_WDATA_3 data.0.0_WDATA_2 data.0.0_WDATA_1 data.0.0_WDATA data.0.0_WADDR [1] 0 -> 11:11 0:0 - 10:10 0 -> 10:9 0 -> 9:9 0:0 - 8:8 0 -> 7:7 0:0 - 6:6 0 -> 5:5 0:0 - 4:4 0 -> 3:3 0:0 - 2:2 0 -> 1:1 0:0 - 0:0 1'1 2:2 - 0:0 0:0 - 8:8 0 -> 7:7 1:0 - 6:5 data.0.0_RDATA_3 2:2 - 0:0 0:0 - 0:0 I1 I2 I3 rdata_SB_LUT4_O_3 SB_LUT4 O
data.0.0_WADDR_SB_DFF_Q_D_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CO_CI_SB_CARRY_CO_CI_SB_CARRY_CO_CI_SB_LUT4_I3_O_SB_DFFER_D_Q_SB_DFF_D_Q [1] data.0.0_WADDR_SB_DFF_Q_D_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CO_CI_SB_LUT4_I3_O_SB_DFFER_D_Q_SB_DFF_D_Q [1] data.0.0_WADDR_SB_DFF_Q_D_SB_DFFER_Q_D_SB_LUT4_O_I3_SB_CARRY_CO_CI_SB_LUT4_I3_O_SB_DFFER_D_Q_SB_DFF_D_Q [0] data.0.0_WADDR_1 [1] 1:1 - 4:4 1:1 - 3:3 1:1 - 2:2 1:1 - 1:1 0:0 - 0:0
Fig. 2.16: `rdata` output after map_cells section

#### Other cells (p.41)

The following commands may also be used for mapping other cells:
```
hilomap
```

Some architectures require special driver cells for driving a constant hi or lo value. This command
replaces simple constants with instances of such driver cells.
```
iopadmap
```

Top-level input/outputs must usually be implemented using special I/O-pad cells. This command
inserts such cells to the design.
These commands tend to either be in the map_cells section or after the check section depending on the flow.

### 2.2.7 Final steps (p.41)

The next section of the iCE40 synth flow performs some sanity checking and final tidy up:
Listing 2.23: `check` section
```
autoname
hierarchy -check
stat
check -noinit
blackbox= A: whitebox
```

The new commands here are:
- autoname - automatically assign names to objects,
- stat - print some statistics, and
- blackbox - convert modules into blackbox modules.
The output from `stat` is useful for checking resource utilization; providing a list of cells used in the design
and the number of each, as well as the number of other resources used such as wires and processes. For this
design, the final call to `stat` should look something like the following:
```
yosys> stat -top fifo
17. Printing statistics.
=== fifo ===
        +----------Local Count, excluding submodules.
        |
      114 wires
      254 wire bits
```

```
114 public wires
254 public wire bits
  7 ports
 29 port bits
140 cells
  2 $scopeinfo
 26 SB_CARRY
 26 SB_DFF
 25 SB_DFFER
 60 SB_LUT4
  1 SB_RAM40_4K
```

Note that the `-top fifo` here is optional. `stat` will automatically use the module with the `top` attribute
set, which `fifo` was when we called `hierarchy`. If no module is marked `top`, then stats will be shown for
each module selected.
The `stat` output is also useful as a kind of sanity-check: Since we have already run `proc`, we wouldn’t
expect there to be any processes. We also expect `data` to use hard memory; if instead of an `SB_RAM40_4K`
saw a high number of flip-flops being used we might suspect something was wrong.
If we instead called `stat` immediately after `read_verilog fifo.v` we would see something very different:
```
yosys> stat
2. Printing statistics.
=== fifo ===
        +----------Local Count, excluding submodules.
        |
       28 wires
      219 wire bits
        9 public wires
       45 public wire bits
        7 ports
       29 port bits
        1 memories
     2048 memory bits
        3 processes
        7 cells
        1 $add
        2 $logic_and
        2 $logic_not
        1 $memrd
        1 $sub
        2 submodules
        2 addr_gen
=== addr_gen ===
        +----------Local Count, excluding submodules.
        |
        8 wires
```

```
60 wire bits
 4 public wires
11 public wire bits
 4 ports
11 port bits
 2 processes
 2 cells
 1 $add
 1 $eq
```

Notice how `fifo` and `addr_gen` are listed separately, and the statistics for `fifo` show 2 `addr_gen` modules.
Because this is before the memory has been mapped, we also see that there is 1 memory with 2048 memory
bits; matching our 8-bit wide `data` memory with 256 values (8 * 256 = 2048).

#### Synthesis output (p.43)

The iCE40 synthesis flow has the following output modes available:
- `write_blif`,
- `write_edif`, and
- `write_json`.
As an example, if we called `synth_ice40 -top fifo -json fifo.json`, our synthesized `fifo` design will
be output as `fifo.json`. We can then read the design back into Yosys with `read_json`, but make sure you
use `design -reset` or open a new interactive terminal first. The JSON output we get can also be loaded
into nextpnr to do place and route; but that is beyond the scope of this documentation.
**See also:**
synth_ice40 - synthesis for iCE40 FPGAs

## 2.3 Scripting in Yosys (p.43)

On the previous page we went through a synthesis script, running each command in the interactive Yosys
shell. On this page, we will be introducing the script file format and how you can make your own synthesis
scripts.
Yosys script files typically use the`.ys` extension and contain a set of commands for Yosys to run sequentially.
These commands are the same ones we were using on the previous page like `read_verilog` and `hierarchy`.

### 2.3.1 Script parsing (p.43)

As with the interactive shell, each command consists of the command name, and an optional whitespace
separated list of arguments. Commands are terminated with the newline character, and anything after a
hash sign `#` is a comment (i.e. it is ignored).
It is also possible to terminate commands with a semicolon`;`. This is particularly useful in conjunction
with the `-p <command>` command line option, where `<command>` can be a string with multiple commands
separated by semicolon. In-line comments can also be made with the colon`:`, where the end of the comment
is a semicolon`;` or a new line.
Listing 2.24: Using the `-p` option
```
$ yosys -p 'read_verilog fifo.v; :this is a comment; prep'
```

**Warning:**
The space after the semicolon is required for correct parsing. `log a;log b;` for example will display
`a;log b` instead of `a` and `b` as might be expected.
Another special character that can be used in Yosys scripts is the bang `!`. Anything after the bang will be
executed as a shell command. This can only be terminated with a new line. Any semicolons, hashes, or other
special characters will be passed to the shell. If an error code is returned from the shell it will be raised by
Yosys. `exec` provides a much more flexible way of executing commands, allowing the output to be logged
and more control over when to generate errors.
**Warning:**
Take care when using the `yosys -p` option. Some shells such as bash will perform substitution options
inside of a double quoted string, such as `!` for history substitution and `$` for variable substitution; single
quotes should be used instead to pass the string to Yosys without substitution.

### 2.3.2 The synthesis starter script (p.44)

All of the images and console output used in Synthesis starter were generated by Yosys, using Yosys script
files found in `docs/source/code_examples/fifo`. If you haven’t already, let’s take a look at some of those
script files now.
Listing 2.25: A section of `fifo.ys`, generating the images used for
The addr_gen module
```
echo on
hierarchy -top addr_gen
select -module addr_gen
select -list
select t: *
select -list
select -set new_cells %
select -clear
show -format dot -prefix addr_gen_show addr_gen
show -format dot -prefix new_cells_show -notitle @ new_cells
show -color maroon3 @ new_cells -color cornflowerblue p: * -notitle -format dot -prefix
  addr_gen_hier
# ========================================================
proc -noopt
select -set new_cells t: $mux t: * dff
show -color maroon3 @ new_cells -notitle -format dot -prefix addr_gen_proc
# ========================================================
opt_expr; clean
```

```
select -set new_cells t: $eq
show -color cornflowerblue @ new_cells -notitle -format dot -prefix addr_gen_clean
# ========================================================
```

The first command there, `echo on`, uses `echo` to enable command echoes on. This is how we generated the
code listing for hierarchy -top addr_gen output. Turning command echoes on prints the `yosys> hierarchy`
`-top addr_gen` line, making the output look the same as if it were an interactive terminal. `hierarchy -top`
`addr_gen` is of course the command we were demonstrating, including the output text and an image of the
design schematic after running it.
We briefly touched on `select` when it came up in `synth_ice40`, but let’s look at it more now.

#### Selections intro (p.45)

The `select` command is used to modify and view the list of selected objects:
```
yosys> select -module addr_gen
yosys [addr_gen]> select -list
addr_gen
addr_gen/$fifo.v:19$add$3
addr_gen/$fifo.v:16$eq$2
addr_gen/$1\addr[7:0]
addr_gen/$fifo.v:19$add$3_Y
addr_gen/$fifo.v:16$eq$2_Y
addr_gen/$0\addr[7:0]
addr_gen/addr
addr_gen/rst
addr_gen/clk
addr_gen/en
addr_gen/$fifo.v:8$proc$4
addr_gen/$fifo.v:12$proc$1
yosys [addr_gen]> select t:*
yosys [addr_gen]*> select -list
addr_gen/$fifo.v:19$add$3
addr_gen/$fifo.v:16$eq$2
yosys [addr_gen]*> select -set new_cells %
yosys [addr_gen]*> select -clear
```

When we call `select -module addr_gen` we are changing the currently active selection from the whole
design, to just the `addr_gen` module. Notice how this changes the `yosys` at the start of each command
to `yosys [addr_gen]` ? This indicates that any commands we run at this point will only operate on the
`addr_gen` module. When we then call `select -list` we get a list of all objects in the `addr_gen` module,
including the module itself, as well as all of the wires, inputs, outputs, processes, and cells.
Next we perform another selection, `select t: *`. The `t:` part signifies we are matching on the cell type,
and the `*` means to match anything. For this (very simple) selection, we are trying to find all of the cells,
regardless of their type. The active selection is now shown as `[addr_gen]*`, indicating some sub-selection of
the `addr_gen` module. This gives us the `$add` and `$eq` cells, which we want to highlight for the addr_gen
module after hierarchy image.
We can assign a name to a selection with `select -set`. In our case we are using the name `new_cells`,
and telling it to use the current selection, indicated by the `%` symbol. We can then use this named selection
by referring to it as `@new_cells`, which we will see later. Then we clear the selection so that the following
commands can operate on the full design. While we split that out for this document, we could have done
the same thing in a single line by calling `select -set new_cells addr_gen/t: *`. If we know we only
have the one module in our design, we can even skip the `addr_gen/`part. Looking further down the fifo.ys
code we can see this with `select -set new_cells t: $mux t: * dff`. We can also see in that command that
selections don’t have to be limited to a single statement.
Many commands also support an optional `[selection]` argument which can be used to override the currently
selected objects. We could, for example, call `clean addr_gen` to have `clean` operate on just the `addr_gen`
module.
Detailed documentation of the select framework can be found under Selections or in the command reference
at select - modify and view the list of selected objects.

#### Displaying schematics (p.46)

While the `select` command is very useful, sometimes nothing beats being able to see a design for yourself.
This is where `show` comes in. Note that this document is just an introduction to the `show` command, only
covering the basics. For more information, including a guide on what the different symbols represent, see A
look at the show command and the Interactive design investigation page.
0 -> 31:8
A $2
7:0 - 7:0 Y
B $eq
255
rst
clk
PROC $1
en
ﬁ fo.v:12.2-20.6
PROC $4
addr
ﬁ fo.v:8.9-8.9
A $3
Y 7:0 - 7:0
1 B $add
addr_gen
Fig. 2.17: Calling `show addr_gen` after `hierarchy`
**Note:**
The `show` command requires a working installation of GraphViz and xdot for displaying the actual circuit
diagrams.
This is the first `show` command we called in `fifo.ys`, as we saw above. If we look at the log output for this
image we see the following:
```
yosys> show -format dot -prefix addr_gen_show addr_gen
4. Generating Graphviz representation of design.
Writing dot description to `addr_gen_show.dot'.
Dumping module addr_gen to page 1.
```

Calling `show` with `-format dot` tells it we want to output a`.dot` file rather than opening it for display. The
`-prefix addr_gen_show` option indicates we want the file to be called `addr_gen_show. *`. Remember, we
do this in `fifo.ys` because we need to store the image for displaying in the documentation you’re reading.
But if you just want to display the images locally you can skip these two options. The `-format` option
internally calls the `dot` command line program from GraphViz to convert to formats other than`.dot`. Check
GraphViz output docs for more on available formats.
**Note:**
If you are using a POSIX based version of Yosys (such as for Mac or Linux), xdot will be opened in the
background and Yosys can continue to be used. If it it still open, future calls to `show` will use the same
xdot instance.
The `addr_gen` at the end tells it we only want the `addr_gen` module, just like when we called `select`
`-module addr_gen` in Selections intro. That last parameter doesn’t have to be a module name, it can be
any valid selection string. Remember when we assigned a name to a selection and called it `new_cells` ? We
saw in the `select -list` output that it contained two cells, an `$add` and an `$eq`. We can call `show` on that
selection just as easily:
We could have gotten the same output with `show -notitle t: $add t: $eq` if we didn’t have the named
selection. By adding the `-notitle` flag there we can also get rid of the `addr_gen` title that would have been
automatically added. The last two images were both added for this introduction. The next image is the first
one we saw in Synthesis starter: showing the full `addr_gen` module while also highlighting `@new_cells` and
the two `PROC` blocks. To achieve this highlight, we make use of the `-color` option:
As described in the the `help` output for `show` (or by clicking on the `show` link), colors are specified as
`-color <color> <object>`. Color names for the `<color>` portion can be found on the GraphViz color docs.
Unlike the final `show` parameter which can have be any selection string, the `<object>` part must be a single
selection expression or named selection. That means while we can use `@new_cells`, we couldn’t use `t:$eq`
`t:$add`. In general, if a command lists `[selection]` as its final parameter it can be any selection string.
Any selections that are not the final parameter, such as those used in options, must be a single expression
instead.
For all of the options available to `show`, check the command reference at show - generate schematics using
graphviz.
**See also:**
A look at the show command on the Interactive design investigation page.
0 -> 31:8
addr 7:0 - 7:0
A $2
Y $2_Y
B $eq
255
addr
A $3
Y $3_Y
B $add
1
Fig. 2.18: Calling `show -notitle @ new_cells`
0 -> 31:8
A $2
7:0 - 7:0 Y
B $eq
255
rst
clk
PROC $1
en
ﬁ fo.v:12.2-20.6
PROC $4
addr
ﬁ fo.v:8.9-8.9
A $3
Y 7:0 - 7:0
1 B $add
Fig. 2.19: Calling `show -color maroon3 @ new_cells -color cornflowerblue p: * -notitle`
