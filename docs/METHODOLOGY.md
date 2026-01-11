### Methodology

This document defines the measurement methodology for evaluating end-to-end timing behavior in a closed-loop physical AI system. The goal is to make latency and jitter observable and reproducible under clearly stated assumptions and constraints.

---

#### System Definition

The system under test is a single, closed control loop composed of three sequential stages:

1. **Perception**
   - Ingests sensor or simulated sensor input.
   - Produces a structured representation suitable for downstream decision-making.
   - Implemented as a fixed model or deterministic transform.

2. **Decision**
   - Consumes the perception output.
   - Produces a control decision or action vector.
   - Implemented as a lightweight policy, planner, or rule-based model.

3. **Actuation**
   - Applies the decision output to a simulated physical system.
   - Produces the next system state.
   - Implemented as a deterministic simulator, not a physical device.

The loop executes repeatedly at a fixed cadence. Each iteration of the loop is treated as an independent control step for measurement purposes.

---

#### Measurement Boundaries

All measurements are taken within a single process on a single node.

##### Start Timestamp
- Recorded immediately before perception-stage execution begins.

##### End Timestamp
- Recorded immediately after actuation-stage execution completes.

##### Included in Measurement
- Perception computation
- Decision computation
- Actuation simulation
- In-process scheduling and queuing effects
- Framework and runtime overhead within the process

##### Explicitly Excluded
- Sensor I/O from physical devices
- Network communication
- Cross-process or cross-node scheduling
- Visualization or logging not required for control execution
- Initialization and warm-up time

---

#### Metrics

The following primary metrics are reported:

##### End-to-End Latency
- Definition: Time elapsed from start timestamp to end timestamp for a single control-loop iteration.
- Reported as distribution statistics (e.g., p50, p95, p99).

##### Jitter
- Definition: Variability of end-to-end latency across consecutive iterations.
- Computed over a sliding window of fixed size.
- Reported as dispersion (e.g., standard deviation or percentile spread).

##### Deadline Miss Rate
- Definition: Fraction of iterations whose end-to-end latency exceeds a predefined control deadline.
- Deadline is specified per experiment configuration.

##### Optional Secondary Metrics
- Stage-level latency (perception, decision, actuation)
- Queue wait time (if applicable)

Secondary metrics are reported only when they do not alter the interpretation of the primary metrics.

---

#### Execution Model

- Single-node execution
- Single-process control loop
- Fixed batch size of one
- No dynamic autoscaling or elastic resource management
- No distributed execution

The execution model is intentionally constrained to isolate timing behavior rather than maximize throughput.

---

#### Scheduling and Timing Assumptions

- Monotonic clocks are used for all timing measurements.
- Clock source is consistent across all stages.
- Measurements are taken on the same thread unless otherwise specified.
- Any deviation from these assumptions is documented per experiment.

---

#### Experimental Conditions

Each experiment is defined by an explicit configuration that specifies:

##### Baseline Condition
- Minimal background load
- Stable resource availability
- Fixed control-loop cadence

##### Stress Conditions
- Introduced CPU and/or GPU contention
- Increased background workload
- Modified scheduling pressure

##### Repetition
- Each experiment is run multiple times.
- Results are reported only when distributions are stable across runs.

---

#### Reproducibility

To support reproducibility:
- All experiment parameters are configuration-driven.
- Model versions and runtime dependencies are pinned.
- Randomness is controlled or eliminated where possible.
- Raw measurement data is retained for post hoc analysis.

---

#### Non-Goals

This benchmark explicitly does **not** aim to:

- Compare or rank vendors, hardware, or frameworks.
- Maximize throughput or utilization.
- Serve as a production-ready control system.
- Demonstrate application-level correctness or task success.
- Make claims about real-world safety or certification.

The benchmark is limited to measuring timing behavior under the stated constraints.

---

#### Limitations

- Actuation is simulated and does not capture physical device variability.
- Results may not generalize beyond the specified execution model.
- Networked or distributed control loops are out of scope.

These limitations are intentional and aligned with the benchmark’s focus on observability and falsifiability.

