import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, NextTimeStep, ReadOnly, RisingEdge


async def reset_dut(dut, cycles=3):
    dut.rst.value = 1
    dut.en.value = 0
    for _ in range(cycles):
        await RisingEdge(dut.clk)
    # Release reset away from the active edge, so the next rising edge sees
    # a stable, deasserted reset and the flops update exactly once.
    await FallingEdge(dut.clk)
    dut.rst.value = 0


@cocotb.test(timeout_time=1, timeout_unit="us")
async def counter_counts(dut):
    Clock(dut.clk, 10, "ns").start(start_high=False)
    await reset_dut(dut)

    dut.en.value = 1
    for expected in range(1, 6):
        await RisingEdge(dut.clk)
        await ReadOnly()                 # let synchronous logic settle
        assert int(dut.count.value) == expected, (
            f"expected {expected}, got {int(dut.count.value)}"
        )


@cocotb.test(timeout_time=1, timeout_unit="us")
async def counter_holds_when_disabled(dut):
    Clock(dut.clk, 10, "ns").start(start_high=False)
    await reset_dut(dut)

    dut.en.value = 1
    await RisingEdge(dut.clk)
    await RisingEdge(dut.clk)
    await ReadOnly()
    frozen = int(dut.count.value)

    # ReadOnly forbids writes; move to the next time step before changing en.
    await NextTimeStep()
    dut.en.value = 0
    for _ in range(3):
        await RisingEdge(dut.clk)
    await ReadOnly()
    assert int(dut.count.value) == frozen
