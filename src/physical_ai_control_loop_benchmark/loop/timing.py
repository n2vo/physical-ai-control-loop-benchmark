# loop/timing.py

import time
from typing import Callable, Any


def now_ns() -> int:
    """
    Return a monotonic timestamp in nanoseconds.
    """
    return time.monotonic_ns()


class TimingRecord:
    """
    Container for timestamps collected during a single control-loop iteration.
    """

    def __init__(self) -> None:
        self.start_ns: int | None = None
        self.end_ns: int | None = None

    def mark_start(self) -> None:
        self.start_ns = now_ns()

    def mark_end(self) -> None:
        self.end_ns = now_ns()

    def elapsed_ns(self) -> int:
        if self.start_ns is None or self.end_ns is None:
            raise RuntimeError("TimingRecord is incomplete")
        return self.end_ns - self.start_ns

