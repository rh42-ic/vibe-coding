SIM ?= verilator
TOPLEVEL_LANG = verilog
WAVES ?= 0

VERILOG_SOURCES = $(CURDIR)/rtl/counter.sv
COCOTB_TOPLEVEL = counter
COCOTB_TEST_MODULES = test_counter

PYTHONPATH := $(CURDIR)/tb:$(PYTHONPATH)
export PYTHONPATH

# Keep cocotb's log readable when the Python install path contains non-ASCII
# characters; harmless on pure-ASCII systems.
export PYTHONIOENCODING = utf-8:surrogateescape

ifeq ($(SIM),verilator)
  ifeq ($(WAVES),1)
    VERILATOR_TRACE = 1
  endif
endif

include $(shell cocotb-config --makefiles)/Makefile.sim
