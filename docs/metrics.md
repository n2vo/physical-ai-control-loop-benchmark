### Metrics

This document defines the metrics reported by the benchmark and clarifies how they are interpreted. All metrics are derived from timestamps collected during control-loop execution, as defined in `METHODOLOGY.md`.

---

#### Primary Metrics

##### End-to-End Latency

End-to-end latency is defined as the elapsed time between:
- the start of perception-stage execution, and
- the completion of actuation-stage execution,

for a single control-loop iteration.

Latency is reported as a distribution rather than a single value. At minimum, percentile statistics (e.g., p50, p95, p99) are used to characterize typical and tail behavior.

End-to-end latency is the primary indicator of whether a control loop can meet its timing contract.

---

##### Jitter

Jitter represents the variability of end-to-end latency across consecutive control-loop iterations.

Jitter is computed over a fixed-size sliding window and captures temporal instability that may not be visible in aggregate latency statistics.

High jitter is treated as a risk factor even when average latency remains within deadline bounds.

---

##### Deadline Miss Rate

Deadline miss rate is defined as the fraction of control-loop iterations whose end-to-end latency exceeds a configured deadline.

The deadline is externally specified per experiment and is not derived from observed performance.

Deadline misses are treated as binary failures for the purposes of this metric.

---

#### Secondary Metrics

Secondary metrics may be collected to aid diagnosis but are not used to assess overall system suitability.

##### Stage-Level Latency

Stage-level latency measures the time spent in:
- perception,
- decision, and
- actuation

individually.

These measurements are used to attribute end-to-end latency but are not interpreted in isolation.

---

##### Scheduling and Queueing Effects

When applicable, time spent waiting for scheduled execution or resource availability may be recorded.

These measurements are intended to explain observed jitter or tail latency, not to serve as optimization targets.

---

#### Reporting Conventions

- All metrics are reported using consistent units.
- Percentile statistics are preferred over averages.
- Raw measurement data is retained to support reanalysis.
- Metric definitions remain stable across experiments unless explicitly revised.

---

#### Interpretation Notes

Metrics reported by this benchmark describe timing behavior under constrained, single-node execution.

They do not imply:
- application correctness,
- task success,
- or operational readiness.

Metrics should be interpreted only within the assumptions stated in `METHODOLOGY.md`.

