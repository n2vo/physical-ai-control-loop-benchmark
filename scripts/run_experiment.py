# scripts/run_experiment.py

import argparse
import yaml

from loop.control_loop import ControlLoop
from simulator.actuation_sim import ActuationSimulator


def perception_stub():
    return 1


def decision_stub(x):
    return x + 1


def load_config(path: str) -> dict:
    with open(path, "r") as f:
        return yaml.safe_load(f)


def main(config_path: str) -> None:
    config = load_config(config_path)

    iterations = config["experiment"]["iterations"]
    deadline_ns = config["experiment"]["deadline_ns"]

    sim = ActuationSimulator()
    loop = ControlLoop(
        perception_fn=perception_stub,
        decision_fn=decision_stub,
        actuation_sim=sim,
    )

    timings_ns: list[int] = []
    deadline_misses = 0

    for _ in range(iterations):
        timing = loop.step()
        elapsed = timing.elapsed_ns()
        timings_ns.append(elapsed)

        if elapsed > deadline_ns:
            deadline_misses += 1

    print(f"Experiment: {config['experiment']['name']}")
    print(f"Iterations: {iterations}")
    print(f"Deadline (ns): {deadline_ns}")
    print(f"Deadline misses: {deadline_misses}")
    print(f"Miss rate: {deadline_misses / iterations:.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--config",
        required=True,
        help="Path to experiment YAML file",
    )
    args = parser.parse_args()

    main(args.config)

