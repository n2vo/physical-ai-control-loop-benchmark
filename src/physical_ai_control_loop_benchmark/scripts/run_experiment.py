# scripts/run_experiment.py

import argparse
import json
from pathlib import Path
from time import time
import yaml

from physical_ai_control_loop_benchmark.loop.control_loop import ControlLoop
from physical_ai_control_loop_benchmark.simulator.actuation_sim import ActuationSimulator


# --- Stub implementations (explicit, minimal) ---

def perception_stub():
    """
    Minimal perception stub.
    Returns a constant placeholder value.
    """
    return 1


def decision_stub(x):
    """
    Minimal decision stub.
    Produces a deterministic transformation of perception output.
    """
    return x + 1


# --- Configuration loading ---

def load_config(path: str) -> dict:
    with open(path, "r") as f:
        return yaml.safe_load(f)


# --- Main execution ---

def main(config_path: str) -> None:
    config = load_config(config_path)

    experiment_cfg = config["experiment"]
    experiment_name = experiment_cfg["name"]

    iterations = config["iterations"]
    deadline_ns = config["deadline_ns"]
    inject_delay_ns = config.get("inject_delay_ns", 0)

    # Initialize simulator and control loop
    actuation_sim = ActuationSimulator()
    loop = ControlLoop(
        perception_fn=perception_stub,
        decision_fn=decision_stub,
        actuation_sim=actuation_sim,
        inject_delay_ns=inject_delay_ns,
    )

    # Prepare results directory
    results_dir = Path("results/raw")
    results_dir.mkdir(parents=True, exist_ok=True)

    records = []

    # --- Repeatable execution ---
    for i in range(iterations):
        timing = loop.step()
        elapsed = timing.elapsed_ns()

        records.append({
            "iteration": i,
            "elapsed_ns": elapsed,
            "deadline_ns": deadline_ns,
            "miss": elapsed > deadline_ns,
        })

    # --- Persist raw results (no interpretation) ---
    output = {
        "experiment": experiment_name,
        "timestamp": time(),
        "iterations": iterations,
        "records": records,
    }

    out_path = results_dir / f"{experiment_name}.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    # Minimal console summary (non-analytic)
    deadline_misses = sum(1 for r in records if r["miss"])
    print(f"Experiment: {experiment_name}")
    print(f"Iterations: {iterations}")
    print(f"Deadline (ns): {deadline_ns}")
    print(f"Deadline misses: {deadline_misses}")
    print(f"Miss rate: {deadline_misses / iterations:.6f}")
    print(f"Raw results written to: {out_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run control-loop timing experiment")
    parser.add_argument(
        "--config",
        required=True,
        help="Path to experiment YAML configuration",
    )
    args = parser.parse_args()

    main(args.config)
