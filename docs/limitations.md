### Limitations

This document enumerates known limitations of the benchmark. These limitations are intentional and reflect deliberate scope boundaries rather than implementation deficiencies.

---

#### Execution Scope Limitations

##### Single-Node Execution

All experiments are conducted on a single node within a single process.

Distributed execution, multi-node coordination, and network-induced effects are out of scope.

---

##### Fixed Control-Loop Structure

The benchmark models a fixed perception → decision → actuation loop.

Dynamic reconfiguration, adaptive loop structures, and multi-rate control loops are not represented.

---

#### Modeling Limitations

##### Simulated Actuation

Actuation is simulated and does not incorporate:
- physical device variability,
- mechanical latency,
- or sensor feedback noise.

As a result, timing behavior reflects computational and scheduling effects only.

---

##### Simplified Perception and Decision Stages

Perception and decision components are intentionally lightweight and representative rather than exhaustive.

The benchmark does not attempt to model:
- high-fidelity perception pipelines,
- complex planning algorithms,
- or learning-based adaptation during execution.

---

#### Measurement Limitations

##### In-Process Timing Only

All timing measurements are collected within a single process using monotonic clocks.

Effects introduced by:
- inter-process communication,
- kernel scheduling across processes,
- or remote services

are not captured.

---

##### Finite Observation Windows

Latency and jitter are measured over finite experiment durations.

Rare or long-horizon timing pathologies may not be observed.

---

#### Interpretation Limitations

##### No Performance Optimization Claims

The benchmark does not attempt to identify optimal configurations, hardware, or frameworks.

Observed behavior should not be interpreted as best-case or worst-case performance.

---

##### No Generalization Guarantees

Results obtained under this benchmark may not generalize to:
- different hardware,
- different workloads,
- or different execution models.

The benchmark is designed to expose timing behavior, not to predict deployment outcomes.

---

#### Non-Goals (Restated)

This benchmark does not aim to:
- certify real-time behavior,
- establish safety guarantees,
- or validate production readiness.

Its purpose is to make timing behavior observable under explicitly stated constraints.

