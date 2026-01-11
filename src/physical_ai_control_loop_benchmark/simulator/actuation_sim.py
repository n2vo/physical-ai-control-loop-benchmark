# src/physical_ai_control_loop_benchmark/simulator/actuation_sim.py

from typing import Any


class ActuationSimulator:
    """
    Deterministic actuation simulator.

    This simulator updates internal state based on the provided action.
    It intentionally does not model physical noise, delays, or variability.
    """

    def __init__(self) -> None:
        self.state: Any = None

    def reset(self) -> None:
        """
        Reset simulator state.
        """
        self.state = None

    def apply(self, action: Any) -> None:
        """
        Apply an action to the simulated system.

        Parameters
        ----------
        action : Any
            Control action produced by the decision stage.
        """
        # Deterministic placeholder: overwrite state
        self.state = action
