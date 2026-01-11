# loop/control_loop.py

import time

from typing import Any, Callable

from physical_ai_control_loop_benchmark.loop.timing import TimingRecord
from physical_ai_control_loop_benchmark.simulator.actuation_sim import ActuationSimulator

class ControlLoop:
    """
    Single-iteration perception → decision → actuation control loop.
    """

    def __init__(
        self,
        perception_fn: Callable[[], Any],
        decision_fn: Callable[[Any], Any],
        actuation_sim: ActuationSimulator,
        inject_delay_ns: int = 0,
    ) -> None:
        self.perception_fn = perception_fn
        self.decision_fn = decision_fn
        self.actuation_sim = actuation_sim
        self.inject_delay_ns = inject_delay_ns

    def step(self) -> TimingRecord:
        """
        Execute one control-loop iteration and return timing information.
        """
        timing = TimingRecord()

        timing.mark_start()

        perception_output = self.perception_fn()
        decision_output = self.decision_fn(perception_output)

        self._inject_delay()

        self.actuation_sim.apply(decision_output)

        timing.mark_end()

        return timing

    def _inject_delay(self) -> None:
        if self.inject_delay_ns <= 0:
            return

        start = time.perf_counter_ns()
        while (time.perf_counter_ns() - start) < self.inject_delay_ns:
            pass
