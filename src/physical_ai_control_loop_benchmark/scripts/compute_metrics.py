# src/physical_ai_control_loop_benchmark/scripts/compute_metrics.py

import argparse
import json
import statistics
from pathlib import Path
from typing import Dict, List


def percentile(values: List[int], p: float) -> float:
    """
    Compute percentile using linear interpolation between closest ranks.

    Parameters
    ----------
    values : List[int]
        Sorted list of values.
    p : float
        Percentile in [0, 100].

    Returns
    -------
    float
        Percentile value.
    """
    if not values:
        raise ValueError("Empty value list")

    if p <= 0:
        return float(values[0])
    if p >= 100:
        return float(values[-1])

    k = (len(values) - 1) * (p / 100.0)
    f = int(k)
    c = min(f + 1, len(values) - 1)

    if f == c:
        return float(values[f])

    return values[f] + (values[c] - values[f]) * (k - f)

def compute_metrics(raw: Dict) -> Dict:
    records = raw["records"]

    if not records:
        raise ValueError("No records found in raw results")

    iterations = len(records)

    deadlines = {r["deadline_ns"] for r in records}
    if len(deadlines) != 1:
        raise ValueError(f"Inconsistent deadlines found: {deadlines}")
    deadline_ns = deadlines.pop()

    latencies_ns = [r["elapsed_ns"] for r in records]
    latencies_ns_sorted = sorted(latencies_ns)

    deadline_misses = sum(1 for r in records if r["miss"])

    metrics = {
        "iterations": iterations,
        "deadline_ns": deadline_ns,
        "deadline_misses": deadline_misses,
        "deadline_miss_rate": deadline_misses / iterations,
        "latency_ns": {
            "min": latencies_ns_sorted[0],
            "mean": statistics.mean(latencies_ns_sorted),
            "p50": percentile(latencies_ns_sorted, 50),
            "p95": percentile(latencies_ns_sorted, 95),
            "p99": percentile(latencies_ns_sorted, 99),
            "max": latencies_ns_sorted[-1],
        },
        "jitter_ns": latencies_ns_sorted[-1] - latencies_ns_sorted[0],
    }

    return metrics

def compute_metrics_ori(raw: Dict) -> Dict:
    iterations = raw["iterations"]
    deadline_ns = raw["deadline_ns"]
    latencies_ns = raw["latencies_ns"]
    deadline_misses = raw["deadline_misses"]

    latencies_ns_sorted = sorted(latencies_ns)

    metrics = {
        "iterations": iterations,
        "deadline_ns": deadline_ns,
        "deadline_misses": deadline_misses,
        "deadline_miss_rate": deadline_misses / iterations,
        "latency_ns": {
            "min": latencies_ns_sorted[0],
            "mean": statistics.mean(latencies_ns_sorted),
            "p50": percentile(latencies_ns_sorted, 50),
            "p95": percentile(latencies_ns_sorted, 95),
            "p99": percentile(latencies_ns_sorted, 99),
            "max": latencies_ns_sorted[-1],
        },
        "jitter_ns": max(latencies_ns_sorted) - min(latencies_ns_sorted),
    }

    return metrics


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute control-loop timing metrics")
    parser.add_argument(
        "--input",
        required=True,
        type=Path,
        help="Path to raw results JSON file",
    )
    args = parser.parse_args()

    with args.input.open("r") as f:
        raw = json.load(f)

    metrics = compute_metrics(raw)
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
