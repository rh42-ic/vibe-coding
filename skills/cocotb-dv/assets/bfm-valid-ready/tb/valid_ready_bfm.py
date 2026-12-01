"""Small, reusable valid/ready BFM skeleton.

The driver owns in_valid/in_data; the monitor observes out_valid/out_data;
a separate ready driver exercises backpressure. Keeping those roles separate
makes it hard to accidentally "pass" by driving and checking the same signal.
"""
import random

from cocotb.triggers import FallingEdge, NextTimeStep, ReadOnly, RisingEdge


class ValidReadyDriver:
    def __init__(self, dut):
        self.clk = dut.clk
        self.data = dut.in_data
        self.valid = dut.in_valid
        self.ready = dut.in_ready
        self.valid.value = 0

    async def send(self, value):
        # Drive on the falling edge, then sample ready at the settled end of
        # that same (pre-edge) time step. This is the value the DUT will use
        # at the upcoming rising edge. Sampling after the edge is wrong for
        # combinational ready: a one-entry buffer can accept a beat and drop
        # ready in the same edge, so a post-edge sample misses the handshake.
        await FallingEdge(self.clk)
        self.data.value = value
        self.valid.value = 1
        while True:
            await ReadOnly()
            accepted = bool(self.ready.value)
            await RisingEdge(self.clk)
            await ReadOnly()
            await NextTimeStep()
            if accepted:
                self.valid.value = 0
                return
            await FallingEdge(self.clk)


class ValidReadyMonitor:
    def __init__(self, dut):
        self.clk = dut.clk
        self.data = dut.out_data
        self.valid = dut.out_valid
        self.ready = dut.out_ready
        self.items = []

    async def run(self):
        while True:
            # Sample the pair presented to the upcoming rising edge. This is
            # the transfer the DUT will commit; a post-edge sample can belong
            # to the next beat when enqueue and dequeue happen together.
            await FallingEdge(self.clk)
            await ReadOnly()
            if self.valid.value and self.ready.value:
                self.items.append(int(self.data.value))


async def random_ready(dut, clk, probability=0.5):
    """Drive out_ready with a new random value on every falling edge."""
    while True:
        await FallingEdge(clk)
        dut.out_ready.value = 1 if random.random() < probability else 0
