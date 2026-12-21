# Recover the build, not the upload

> **Engineering case study** · Release engineering · Reproducible assets · Independent verification

A world-building pipeline can survive interrupted transfers without asking dozens of contributors to recreate their work. I designed the recovery approach around one rule: the restored build must match the expected file hashes exactly, not merely open successfully.

## A working, clean-room sample

| | Full snapshot | Incremental checkpoint |
| :--- | ---: | ---: |
| **Transfer size** | 1,583,354 bytes | **53,970 bytes** |
| **Reduction** | — | **96.59%** |
| Changed/additional assets | 3 | 3 |
| Removed assets | 1 | 1 |

Measured on 96 deterministic synthetic assets, including deliberately incompressible byte fixtures. The recovery is in memory; it is not a network throughput or GPU benchmark. **10/10 focused tests passed**. Across 25 recovery runs, median was 17.939 ms and p95 was 34.19 ms on the qualification host. Timing varies by device.

```mermaid
flowchart LR
  A[Pinned baseline] --> B[Changed assets]
  B --> C[Compact ZIP + expected hashes]
  C --> D[Restore into new candidate]
  A --> D
  D --> E{Exact target match?}
  E -->|Yes| F[Independent qualification]
  E -->|No| G[Quarantine candidate]
  F --> H[Promotion decision]
```

## What problem does this solve?

- **Requirement:** preserve tested scene work when the full build cannot be transported.
- **Design:** separate a stable baseline from additive changes, and retain a target manifest with deterministic hashes.
- **Implementation:** materialize only the changes into a new in-memory candidate. Verify the input baseline and exact output before returning it.
- **Verification:** reject incorrect baseline, truncated archive, changed bytes and missing or unexpected members; retain the unmodified baseline.
- **Trade-off:** the checkpoint is smaller because readers already possess the exact baseline. A recipient missing that baseline still needs it; hash matching does not establish visual fidelity, deployment readiness or business correctness.

## What this prototype demonstrates

```sh
python3 demo.py
```

The sample uses only the standard library (Python 3.10+). No network, accounts, external services, private data or real merchant assets. The original sample uses synthetic files rather than any production code. It is intentionally bounded to in-memory asset reconstruction and is not a generic archive extractor or a complete deployment system.

## What I would improve next

Add an authenticated artifact registry, retain an immutable release history, verify from a separate execution environment, and make a real browser/mobile qualification distinct from the successful CPU restoration.

The substantive engineering signal is the ability to trace a failed transport, redesign the handoff, test failure cases, and leave a candidate recoverable without treating a technical pass as a production release.

*The included numbers describe the runnable clean-room sample only. Any historical production-pipeline evidence requires separate release review.*
