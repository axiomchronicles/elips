---
phase: 2
status: synthesized-source-map
claims:
  - claim: FAISS separates vector indexes, training/quantizers, search result machinery and object IO.
    evidence_level: E2
    evidence: findings/faiss-core.md; findings/faiss-indexes.md; findings/faiss-quantizers.md; findings/faiss-io.md
  - claim: Floating indexes use compact fp32 batches and signed int64 labels; binary indexes use byte input and int32 scores.
    evidence_level: E2
    evidence: tmp/faiss/faiss/Index.h:37-47,99-127; tmp/faiss/faiss/IndexBinary.h:29-45
  - claim: Metric orientation, range membership and finite padding are concrete-layer contracts.
    evidence_level: E2
    evidence: findings/faiss-core.md; findings/faiss-search.md
  - claim: Training and wrapper ownership are explicit; ThreadedIndex confines managed children to owning workers and DistanceComputer requires per-thread instances.
    evidence_level: E2
    evidence: findings/faiss-training-factory.md; findings/faiss-indexes.md; tmp/faiss/faiss/impl/ThreadedIndex.h:18-43; tmp/faiss/faiss/impl/DistanceComputer.h:14-28
---

# FAISS architecture

This is an audited source synthesis, not a guarantee that every reference implementation is correct.

```mermaid
flowchart TD
  API[Index API and factory] --> IX[Flat / IVF / graphs / binary]
  API --> WR[IDMap / PreTransform / Refine / shards / replicas]
  WR --> IX
  TR[Clustering and train parameters] --> Q[PQ / OPQ / SQ / additive quantizers]
  TR --> IX
  Q --> IX
  IX --> SE[Distances / heaps / result handlers / SIMD / BLAS]
  IO[Readers / writers / invlists / mmap] <--> IX
  IX --> GPU[GPU clone / resources / backend indexes]
```

Index is a vector-oriented port: compact row-major fp32 batches, float scores, int dimensions,
int64 labels/counts, metric and readiness. Binary indexing has a separate input/score hierarchy.
Flat, inverted lists, graphs and compressed codecs represent storage differently; wrappers compose
identity mapping, transforms, reranking and distribution. These are distinct from elips's
record/payload/database lifecycle. See findings/faiss-core.md and faiss-indexes.md.

Training selects centroid/codebook state, with explicit initialization, seeding, sampling,
iteration/restart and metric options. PQ bit packing and fast-scan block layouts are implementation
contracts, not interchangeable opaque formats. Search dispatch chooses scalar/SIMD/BLAS paths,
heaps/reservoirs and selectors according to shape and options. L2 is squared/lower; IP is
higher-is-better. Range comparisons are strict. See training-factory, quantizers and search reports.

WHY the separation matters: indexes can reuse distance/result machinery and replace storage;
wrappers can compose behavior; training can fit model state once; IO can instantiate type-specific
state. E2: Explicit ownership flags, workers and caller buffers express specific lifetime/threading contracts,
not an assertion of universal thread safety. Readers/writers use native fourcc/version branches
and do not by themselves promise transactional publication or hostile-file safety.

CPU oracle probes are E0 for their captured fixtures only. Retained arithmetic limitations include
norm-dot cancellation and cached PQ assignment differences on prescribed large-value codebooks.
Reference GPU paths are NOT EXECUTED. Independent math takes priority over reproducing known
bad reference results. No elips capability tier or final parity decision is made by this synthesis.
