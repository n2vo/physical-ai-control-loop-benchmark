### Physical AI Control Loop Benchmark

**TL;DR:** A minimal benchmark that demonstrates how control-loop correctness in physical AI systems fails due to scheduling nondeterminism and tail latency—*even when computation is trivial and accuracy is irrelevant*.

#### Purpose

This repository contains a **minimal experimental harness** for studying **control-loop correctness under real-time constraints**.

The benchmark is intentionally designed to answer a narrow systems question:

> **What governs correctness when AI systems interact with the physical world under deadlines, independent of model accuracy or accelerator performance?**

---

#### Key Design Principle

##### Deadline Adherence Is Correctness

A result that arrives late is treated as *wrong*, even if it is otherwise accurate.

Accordingly, the benchmark focuses on:

* Control-loop latency
* Jitter
* Tail behavior
* Deadline misses

not throughput, utilization, or average performance.

---

#### Why This Is Intentionally Minimal

This benchmark deliberately uses:

* Trivial computation
* Simulated data
* A single-threaded control loop
* Python on a general-purpose OS

These are **methodological choices**, not shortcuts.

The goal is to **isolate nondeterminism introduced by scheduling, runtime behavior, and system interference**, without confounding factors such as:

* Model complexity
* Sensor noise
* Accelerator kernels
* Framework overhead

If correctness collapses under these conditions, it will fail more severely once real sensors, GPUs, interrupts, DMA, and orchestration layers are introduced.

This benchmark therefore probes the **lower bound** of the problem.

---

#### Unit Of Analysis

##### The Control Loop

The smallest meaningful unit of analysis is a **control loop**, not:

* A model
* A service
* A pipeline
* A deployment

Each iteration executes a strict sequence:

```
perception → decision → actuation
```

with explicit timing instrumentation at loop boundaries.

There is:

* No batching
* No speculative execution
* No background concurrency

This preserves causality and makes deadline violations attributable to the system, not the workload.

---

#### What This Benchmark Is (and Is Not)

##### This Is

* A diagnostic instrument for physical / real-time AI systems
* A way to expose scheduler-induced nondeterminism
* A tool for studying tail latency and deadline misses
* A foundation for controlled follow-on experiments (OS isolation, RT scheduling, language/runtime comparisons)

##### This Is Not

* A performance benchmark (e.g., MLPerf)
* A robotics simulator
* A runtime or framework
* A GPU utilization demo
* A product or reference architecture

---

#### Metrics Captured

Each run records:

* Per-iteration latency
* Deadline miss counts
* Jitter
* Distribution statistics (p50 / p95 / p99 / max)

Averages are insufficient; **tail behavior determines correctness** in physical systems.

---

#### Intended Audience

This repository is intended for:

* Systems and infrastructure architects
* Robotics and physical AI engineers
* Platform and control-plane designers
* Researchers studying real-time behavior

It assumes familiarity with:

* Real-time constraints
* Scheduling effects
* Control-loop semantics
* Tail latency as a failure mode

---

#### Expected Reader Takeaway

Even with trivial compute and no accelerators, **correctness can fail due to nondeterminism alone**.

This implies that:

* Faster hardware is necessary but insufficient
* Control, scheduling, and orchestration are first-class design problems
* Physical AI is fundamentally a **systems problem**, not just a modeling problem
