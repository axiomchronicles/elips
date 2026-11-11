---
phase: 1
status: synthesized-source-map
claims:
  - claim: Elips is a record-oriented database with replaceable CPU indexes and a distinct GPU backend layer.
    evidence_level: E2
    evidence: findings/elips-core.md; findings/elips-indexes.md; findings/elips-gpu-common.md
  - claim: Collections own records and indexes, while the database owns collection, WAL and backend lifetimes.
    evidence_level: E2
    evidence: include/elips/elips.hpp:326,419; findings/elips-persistence.md
  - claim: Metrics are lower-is-better, including true L2, negated inner product and normalized-input cosine.
    evidence_level: E2
    evidence: include/elips/vector_engine/Metrics.hpp:10; findings/elips-search.md
  - claim: Python label mapping, padding and reset behavior differs from the native Index port.
    evidence_level: E2
    evidence: bindings/python/elips_python.cpp:432; findings/elips-indexes.md
  - claim: Current GPU implementations retain CPU stages and contain unproved error, allocation and lifecycle paths.
    evidence_level: E2
    evidence: findings/elips-gpu-common.md; findings/elips-metal.md; findings/elips-cuda.md; findings/elips-hip.md
---

# Elips architecture

This is an audited source map, not a correctness or parity certificate. All ten area reports
are present; their sampled claims were checked against source and captured commands.
Production source and existing tests remain unchanged.

```mermaid
flowchart TD
    P[Python database API] --> D[Database / Collection]
    I[Python Index API and minimal C ABI] --> F[Index constructors and factories]
    U[Python raw GPU API] --> B[Backend / buffers / pools / transfer]
    E[EQL parser and executor] --> D
    D --> R[Authoritative records and metadata]
    D --> F
    D <--> W[WAL, snapshot, segments and manifest]
    R --> MF[Metadata filter acceleration]
    MF --> S[Query planning and candidate selection]
    S --> C
    S --> G
    S --> R
    F --> C[Flat, HNSW, IVF Flat, IVF PQ, IVF SQ]
    F --> G[GPU indexes and hybrid]
    Q[PQ, OPQ, SQ8 / KMeans] --> C
    Q --> G
    G --> B
    Z[Explicit native distribution wrapper] --> G
    B --> M[Metal]
    B --> N[CUDA]
    B --> H[HIP]
    G -. CPU graph and fallback paths .-> C
```

The domain stores 128-bit RecordIDs and payload-bearing records. Native Index methods
consume one vector at a time and return up to k ascending `(RecordID, distance)` hits.
Python adds integer-label mapping, row-major batched arrays and `-1/+inf` padding. Native
Flat/HNSW reset omissions are obscured by Python's rebuilding workaround. [Core](findings/elips-core.md)
and [index families](findings/elips-indexes.md) document these boundaries.

The collection record map is authoritative; indexes are search structures over it.
Collection preparation checks dimension/nonfinite input and optionally normalizes vectors.
Metadata plans can select exact candidate sets or overfetch index hits before filtering.
The current dimension representation is uint16. These choices make wrapper and native
validation, identity and ownership contracts important. [Search](findings/elips-search.md)
records the candidate flow and independently reproduced failures.

Codecs hold shared immutable training state and expose encode/decode and asymmetric lookup
tables. PQ/OPQ use one byte per subspace; SQ8 uses one byte per dimension. OPQ includes a
rotation; IVF PQ adds coarse-cell residuals. Local scratch enables const use, but output
buffers, streams and borrowed model references remain caller-owned. [Quantization](findings/elips-quantization-training.md)
describes the exact invariants and captured corruption/range failures.

Persistence separates record versions, segment publication/manifest, WAL replay and index
rebuilding. The current open path constructs an owning persistent Database before loading;
its destructor can checkpoint after a rejected load. The independent future-version probe
shows destructive behavior in both storage modes. [Persistence](findings/elips-persistence.md)
is the authoritative source/reproduction map, not an endorsement of that lifecycle.

GPU index objects sit above expected-returning backend operations. Buffers are movable
non-owning descriptors requiring explicit owner cleanup. CPU coarse/training/selection
stages, CPU graph delegation, host transfers, fallback and backend kernels must be
reported separately. Metal has real kernels and executed baselines; CUDA/HIP have static
reviews only. Kernel initialization/caching, error propagation, pool views and explicit
allocation release remain open safety areas. [GPU common](findings/elips-gpu-common.md),
[Metal](findings/elips-metal.md), [CUDA](findings/elips-cuda.md) and [HIP](findings/elips-hip.md)
provide exact source citations.

Python vault lifetimes rely on database ownership and keep-alive relationships. Vault and
selected GPU operations release the GIL; NumPy Index methods retain it. The optional C ABI
uses opaque handles and coarse status/null failures. Build and packaging are separate
surfaces: a current checkout configuring successfully does not prove a vendored source
package works. [Bindings/build/tests](findings/elips-bindings-build-tests.md) records both
packaging and exception-class failures.

The design principles visible in source are record/index separation, explicit ordering
conventions, layered persistence, caller/owner lifetime contracts and backend portability.
Existing weak tests, silent error/fallback paths and raw-pointer lifetime gaps contradict
parts of the intended contract; they remain gaps, not accepted design exceptions.

E0 baseline: CPU C++ 256/0/0, CPU Python 241/6/17; Metal C++ 306/0/1, Metal Python 263/0/1
on each of three recorded runs. Doctests and typing still fail. E0 selected independent
probes expose real defects; E2 source maps do not establish all-feature behavior.
CUDA/HIP execution is NOT VERIFIED. No T0/T1 source fix, scope adjudication, mutation gate,
coverage, sanitizer sweep or final parity gate has been completed.
