import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, RisingEdge

from valid_ready_bfm import ValidReadyDriver, ValidReadyMonitor, random_ready


@cocotb.test(timeout_time=5, timeout_unit="us")
async def stream_with_backpressure(dut):
    Clock(dut.clk, 10, "ns").start(start_high=False)
    dut.rst.value = 1
    dut.out_ready.value = 0
    for _ in range(3):
        await RisingEdge(dut.clk)
    await FallingEdge(dut.clk)
    dut.rst.value = 0

    driver = ValidReadyDriver(dut)
    monitor = ValidReadyMonitor(dut)
    cocotb.start_soon(monitor.run())
    cocotb.start_soon(random_ready(dut, dut.clk))

    expected = list(range(50))
    for value in expected:
        await driver.send(value)

    for _ in range(2000):
        if len(monitor.items) >= len(expected):
            break
        await RisingEdge(dut.clk)

    assert monitor.items == expected, monitor.items
