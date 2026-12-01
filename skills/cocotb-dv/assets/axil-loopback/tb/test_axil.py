import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, RisingEdge
from cocotbext.axi import AxiLiteBus, AxiLiteMaster, AxiLiteRam


@cocotb.test(timeout_time=5, timeout_unit="us")
async def axil_write_read(dut):
    Clock(dut.clk, 10, "ns").start(start_high=False)
    dut.rst.value = 1
    for _ in range(3):
        await RisingEdge(dut.clk)
    await FallingEdge(dut.clk)
    dut.rst.value = 0
    for _ in range(2):
        await RisingEdge(dut.clk)

    master = AxiLiteMaster(AxiLiteBus.from_prefix(dut, "s_axil"), dut.clk, dut.rst)
    ram = AxiLiteRam(
        AxiLiteBus.from_prefix(dut, "s_axil"), dut.clk, dut.rst, size=2**16
    )

    payload = b"\x12\x34\x56\x78"
    await master.write(0x20, payload)
    result = await master.read(0x20, len(payload))

    assert bytes(result.data) == payload, result
    assert int(result.resp) == 0
