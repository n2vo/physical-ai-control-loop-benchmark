# scripts/smoke_test.py

from loop.control_loop import ControlLoop
from simulator.actuation_sim import ActuationSimulator


def perception_stub():
    return 1


def decision_stub(x):
    return x + 1


if __name__ == "__main__":
    sim = ActuationSimulator()
    loop = ControlLoop(perception_stub, decision_stub, sim)

    timing = loop.step()
    print(f"Elapsed (ns): {timing.elapsed_ns()}")

