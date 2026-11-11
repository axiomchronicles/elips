---
phase: 2
status: synthesized-source-map
claims:
  - claim: Native CUDA/ROCm GPU resources separate persistent allocations and stream-ordered temporary stacks.
    evidence_level: E2
    evidence: findings/faiss-gpu-architecture.md; findings/faiss-gpu-principles.md
  - claim: GPU distance and selection use tiling, GEMM/reductions and fused candidate selection under resource limits.
    evidence_level: E2
    evidence: tmp/faiss/faiss/gpu/impl/Distance.cu; tmp/faiss/faiss/gpu/utils/Select.cuh
  - claim: Storage precision, accumulation precision, coarse precision and PQ table precision are separate choices.
    evidence_level: E2
    evidence: findings/faiss-gpu-principles.md; tmp/faiss/faiss/gpu/GpuClonerOptions.h:21-28
  - claim: The checked reference contains a distinct Metal backend with CPU mirrors and family-specific error/ownership paths.
    evidence_level: E2
    evidence: findings/faiss-gpu-architecture.md; findings/faiss-gpu-principles.md
---

# FAISS GPU architecture and design

All GPU material here is source/design evidence (E2/E3), NOT GPU execution or compilation.

```mermaid
flowchart TD
  CPU[CPU indexes] <--> CL[Clone policies and configuration]
  CL --> GI[GPU index implementations]
  GI --> NR[CUDA / ROCm resources, streams and temp stack]
  GI --> MR[Metal resources / CPU mirror / buffers]
  NR --> KE[Distance / selection / residual / PQ kernels]
  MR --> MK[Metal matrix / IVF / PQ / selection kernels]
  NR --> CV[Opt-in cuVS / RAFT / RMM]
```

WHY temporary pooling: frequent scratch allocation is avoided while persistent indexes retain
storage. LIFO reuse and stream waits constrain when reused memory is safe. Pool exhaustion can
spill; a configured memory target is not a proof of a hard total-byte ceiling.

WHY tiling/fusion: GEMM must be large enough to be efficient while matrices and scratch remain
manageable. Candidate selection can consume tiles without retaining a full global distance matrix.
Register/warp/block queues trade throughput against register/shared memory. k/nprobe and PQ lookup
bounds represent concrete implementation/resource envelopes. Norm-dot algebra reduces work but
can lose small differences through cancellation; negative clamping does not restore precision.

WHY separate precision knobs: fp16 storage reduces memory, but conversion, accumulation and
coarse/PQ table precision change different calculations. cuVS is explicitly selected because it
changes the numerical implementation; RMM resource ownership is recorded for deallocation.

Metal uses shared buffers, per-device kernel caches and per-index scratch with CPU-backed IVF
training/encoding. Its clone and fast-path limits differ from CUDA. Completion/error checks and
ARC assumptions differ by family; source-only candidate-loss and scratch-budget observations
remain unproved runtime weaknesses. A cache mutex or shared pointer does not establish index
thread safety. These facts inform elips design review, not code-copy or correctness approval.

Detailed source citations and WHY tables: findings/faiss-gpu-architecture.md and
findings/faiss-gpu-principles.md. Test templates: faiss-test-patterns.md. No CUDA/HIP/Metal reference
execution is claimed, no elips T3 divergence approved, and all elips source gaps remain open.
