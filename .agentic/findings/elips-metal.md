---
agent: a7-metal
phase: 1
status: needs-verify
source_snapshot: a1b5b7145ba17bed4daefc844738cf33ec4abb40
claims:
  - claim: "C01: MetalBackend implements the GpuBackend lifecycle, device, allocation, transfer, distance, top-k, IVF and synchronization API through a unique Impl."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/MetalBackend.hpp:21-61; include/elips/gpu_engine/GpuBackend.hpp:40-110"
  - claim: "C02: Initialization ignores GpuConfig, selects devices[0], loads an offline metallib, and caches pipelines lazily by kernel name."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/MetalBackend.mm:24-44,51-70,81-128; src/gpu_engine/backends/metal/CMakeLists.txt:34-56"
  - claim: "C03: The shader contains five actual entry points: elips_l2_matrix, elips_ip_matrix, topk_select, elips_ivf_scan_list and elips_ivf_merge_lists."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal:21,70,130,238,284"
  - claim: "C04: Distance kernels use true L2, cosine 1-dot on assumed normalized inputs, and negated dot; selection sorts smaller distances first with smaller candidate-row tie breaks."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal:54-66,109-115,167-170,202-210,223-226; include/elips/vector_engine/Metrics.hpp:10-22"
  - claim: "C05: Matrix dispatch uses 16x16 threads for 32x32 output tiles and 4 KiB static threadgroup storage; each selector uses P threads and 16 KiB static storage."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/MetalBackend.mm:234-237,250-253,285-286,350-363; src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal:29-36,139-142,249-252,293-296"
  - claim: "C06: allocate_device selects shared storage on unified devices and private storage otherwise; all compute and staging buffers explicitly use shared storage."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/MetalBackend.mm:144-151,163-193,215-222,266-272,317-333"
  - claim: "C07: GpuBuffer is move-only with a default destructor; Metal allocation bridge-retains MTLBuffer and free_device consumes the buffer and CFReleases its handle."
    evidence_level: E2
    evidence: "include/elips/gpu_engine/GpuBuffer.hpp:13-46; src/gpu_engine/backends/metal/MetalBackend.mm:151-158; src/gpu_engine/backends/metal/CMakeLists.txt:18"
  - claim: "C08: Submitted blit/compute paths commit and wait, then return success or copy results without checking command-buffer status/error; synchronize submits an empty buffer and is_idle always returns true."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/MetalBackend.mm:173-176,191-195,239-243,288-294,366-383"
  - claim: "C09: The pipeline map, initialized flag and shutdown mutations have no local mutex or other synchronization."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/MetalBackend.mm:24-44,127-142; src/gpu_engine/backends/metal/MetalBackend.hpp:59-61"
  - claim: "C10: Metal methods do not validate span sizes, transfer bounds, ordered IVF offsets or arithmetic overflow before size_t products and uint32 narrowing."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/MetalBackend.mm:162-193,199-224,258-276,299-338; src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal:42-46,63-66,145,255-268"
  - claim: "C11: P is capped at 1024 but original k remains in parameters; all selection kernels write padding for output positions i>=P instead of rejecting larger k."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/MetalBackend.mm:250-253,275-276,335-338; src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal:183-185,276-278,316-318"
  - claim: "C12: Selection initializes padding to finite 1e38 and signed index -1, and compares using ordinary float relations without a NaN policy."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal:148,156-170,223-226,259-270,301-310"
  - claim: "C13: All five kernels compute with float; precision config is ignored by initialization and offline MSL compilation has no precise-math override."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/MetalBackend.mm:81; src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal:22-25,34,71-74,131-133,202-210,239-243,285-288; src/gpu_engine/backends/metal/CMakeLists.txt:36; docs/adr/ADR-GPU-007-precision-strategy.md:26-38"
  - claim: "C14: Explicit errors cover no device, missing/unloadable library, standalone allocation nil and pipeline nil; compute/staging allocations and command encoders have no nil checks."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/MetalBackend.mm:83-89,114-125,149-150,166-174,184-193,212-242,262-291,305-370"
  - claim: "C15: bf_knn and GpuSearchPipeline run distance then top-k with a full host distance matrix between calls; flat/IVFPQ ranking maps candidate-row indices to IDs."
    evidence_level: E2
    evidence: "src/gpu_engine/BruteForceKnn.cpp:61-89; src/gpu_engine/GpuSearchPipeline.cpp:14-21; src/gpu_engine/GpuBruteForceIndex.cpp:106-123; src/gpu_engine/GpuIVFPQIndex.cpp:47-68"
  - claim: "C16: IVFFlat gathers contiguous candidate-list runs, creates offsets, dispatches IVF, and falls back to generic GPU distance/top-k on every IVF error without distinguishing unsupported from launch failure."
    evidence_level: E2
    evidence: "src/gpu_engine/GpuIVFFlatIndex.cpp:52-70,93-125,137-149; src/gpu_engine/backends/metal/MetalBackend.mm:305-307"
  - claim: "C17: Reported free memory is half the recommended working set, and device capability metadata advertises half-precision search although the current Metal kernels use FP32."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/metal/MetalBackend.mm:97-112; src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal:22-25,71-74,131-133,202-210,239-243,285-288; docs/adr/ADR-GPU-007-precision-strategy.md:26-31"
  - claim: "C18: The internals guide describes embedded shaders, squared/positive metrics, no-copy allocation, no-op transfers and FP16 compute that conflict with the inspected source."
    evidence_level: E2
    evidence: "docs/internals/gpu-engine.md:297-300,308,314-315,330-331; src/gpu_engine/backends/metal/MetalBackend.mm:109,122,149,164,182; src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal:63,109-115"
  - claim: "C19: Existing Phase0 executions recorded C++ 306 passed/0 failed/1 skipped and Python 263/0/1 on each of three runs; these are inherited baseline results."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-metal-resume/baseline-summary.json; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-metal-resume/commands.jsonl; findings/phase0-metal-verification.md:19-24"
  - claim: "C20: The separate independent NumPy diagnostic passed 132 scoped cases with a separately reviewed integer-family fast-sqrt bound; it is not generic FP32 correctness proof."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-metal-verifier/numpy-bf-spec-bound-probe.txt; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-metal-verifier/bounded-probe-summary.json; findings/phase0-bounded-probe.md:44-57"
  - claim: "C21: Earlier real-device execution measured Apple M4 unified memory, maxBufferLength 9534832640 bytes, threadgroup memory 32768 bytes and primitive-pipeline SIMD width 32."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-oracle/metal-device-probe.txt:5,22,24,109,111; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-oracle/commands.jsonl; findings/phase0-verification.md:56"
---

Summary:
- E2: one synchronous Objective-C++ backend dispatches five offline MSL kernels.
- E2: inputs/results use fresh shared buffers; reusable allocation has shared/private paths.
- E2: matrix → host → top-k is separate from IVF's two encoders in one command buffer.
- E2: math is FP32, true L2 / 1-dot / -dot; ties use candidate-row index.
- E2: k>1024, finite padding, unchecked shape/overflow, completion errors and cache locking need audit.
- E2: source/doc and advertised-precision differences are recorded, not correctness approvals.
- E0: inherited baseline 306/0/1 C++ and 263/0/1 Python, each three runs.
- E0: prior independent 132-case diagnostic has a strictly scoped mathematical bound.
- E3: broad correctness, races, exhaustion, nonfinite inputs and performance remain unproved.
- E2: no CUDA/HIP review or execution, source/test changes, new GPU wave or parity/T3 gate here.

## Source and API map

Paths below are relative to the repository. `M` denotes `src/gpu_engine/backends/metal/MetalBackend.mm`;
`S` denotes `src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal`.
E2 citations describe implementation structure, not behavioral verification.

| Component | Purpose and types | Evidence |
|---|---|---|
| `MetalBackend.hpp` | Final `GpuBackend`; expected-valued operations, void shutdown/sync, bool availability/idle; unique PImpl. | E2 C01, header:21-61 |
| `MetalBackend.mm` | ARC-owned device/queue/library/pipelines; `GpuDeviceInfo`, initialized/unified flags; lazy name→pipeline map. | E2 C02, M:24-44 |
| `CMakeLists.txt` | ARC host compilation; xcrun `.metal`→`.air`→`.metallib`; install beside library. | E2 C02/C07/C13, CMake:18,34-56 |
| `GpuBuffer` | Raw CPU-accessible pointer, byte count, opaque retained Metal handle; ownership moves, explicit backend free. | E2 C07, `include/elips/gpu_engine/GpuBuffer.hpp`:13-46 |
| GPU frontends | `bf_knn`, flat, IVF flat, IVFPQ reranking, batch pipeline consume spans and row indices. | E2 C15/C16 |

E2 C02: construction zeros Objective-C members; initialize enumerates all devices but only uses index zero.
Metallib lookup is existing `ELIPS_METALLIB_PATH`, then compiled build path, then `dladdr`-relative installed path
(M:51-70). Missing/unloadable files return `InitializationFailed` with NSLog; successful initialization
sets the flag. Destruction calls shutdown, clearing pipelines and dropping device/queue/library (M:73-79,114-138).

## Kernel parameters and control flow

| Actual kernel | Buffers in binding order; parameters | Host grid and algorithm | Evidence |
|---|---|---|---|
| `elips_l2_matrix` | q fp32, db fp32, output fp32, `[nq,nb,d,mode]` (mode unused) | ceil(nb/32)×ceil(nq/32), 16×16 threads; 2×2 results/thread, d tiles of 16; sqrt squared sum. | E2 C03-C05, M:208,223-237; S:21-66 |
| `elips_ip_matrix` | same; mode 0 cosine, 1 dot | same tiling/barriers; bias-dot, bias 1 or 0. | E2 C03-C05, M:209-210; S:70-115 |
| `topk_select` | distances, outDistances fp32, outIndices int32, `[nq,nb,k,P]` | nq groups of P threads; merge each P-wide chunk with running best P by full 2P bitonic sort. | E2 C03-C05/C11, M:264-286; S:130-185 |
| `elips_ivf_scan_list` | query, vectors, offsets uint32, perDist fp32, perIdx int32, `[nlists,d,k,P,metric]` | nlists groups of P; scan each offsets interval; metric 0 L2, 1 cosine, 2 dot; emit candidate-global row indices. | E2 C03-C05, M:335-352; S:238-278 |
| `elips_ivf_merge_lists` | perDist, perIdx, outDist, outIdx, `[nlists*k,k,P]` | one P-thread group; chunk/sort all per-list candidates. | E2 C03-C05, M:337-364; S:284-318 |

E2 C15/C16: matrix and top-k methods each allocate inputs/outputs, encode, commit, wait and memcpy.
Thus bf_knn/batch search materialize `nq*nb` distances on the host and upload them again for selection.
Flat retains a `database_buffer_` but its search passes `host_vectors_` (GpuBruteForceIndex.cpp:60-71,109-116).
IVF instead orders scan and merge encoders in the same command buffer before reading final outputs (M:340-370).
IVFFlat maps rows through gathered candidate IDs; IVFPQ exact_rank uses matrix/top-k, not a PQ-code MSL entry point.

## Ownership, visibility and invariants

E2 C06/C07: unified uploads/downloads are memcpy; private allocations use temporary shared buffers and blit copies
(M:162-195). No managed-storage path or explicit `synchronizeResource` appears in these methods.
Compute buffers are ARC local objects, with autorelease pools and completion waits; standalone allocations retain
their opaque handles beyond the local scope. `GpuBuffer` destruction alone does not release that retain.
Move assignment overwrites the existing handle without freeing it (GpuBuffer.hpp:30-37); callers must release
an occupied destination first. Backend references in indexes must remain valid through explicit buffer cleanup
(GpuBruteForceIndex.hpp:57-60; GpuBruteForceIndex.cpp:35-41); this lifetime obligation is E3 inference.

E2 C05/C10: matrix shaders assume tightly packed `[nq,d]` / `[nb,d]` and `[nq,nb]` output, no stride parameter.
Tile loads zero-fill dimension/row tails and writes guard row/column bounds (S:38-66,87-115).
Most matrix address products and chunk counts use uint32; IVF vector addressing widens gi to ulong (S:268),
but its offsets, output products and merge total remain uint32 (S:255-277; M:335-338).
Required span lengths, monotone offsets ending at ncand, representable counts/products, valid metric and
allocation limits are caller obligations inferred at E3 from these unchecked uses. `ncand` only controls
the host early return; it is not a shader limit. Empty matrix/IVF calls return success without initializing
outputs (M:203,303); bf_knn handles nb==0 separately and pads -1/+inf (BruteForceKnn.cpp:55-59).

E2 C05/C11: intended selection invariant is power-of-two `32<=P<=1024` with `k<=P`, twoP within 2048 slots.
Static storage is 4096 bytes for either matrix and 16384 for each selector, below C21's measured 32768-byte
device limit. Every sort stage has a threadgroup barrier. There are no SIMD intrinsics or explicit SIMD-width
assumptions in S; host constants are not checked against pipeline `maxTotalThreadsPerThreadgroup` or
`threadExecutionWidth` (M:234-237,285-286,350-363). C21's SIMD value is from a primitive pipeline, not these PSOs.

E2 C13: ordinary float multiply/add and unqualified sqrt are used; no half/int8 compute entry point or config
precision branch exists. The signed precision adjudication's E1 actual AIR calls `air.fast_sqrt.f32`
(`findings/phase0-precision-adjudication.md`:10-12). Its E2 beta=6u+8u², u=2^-24, applies only to the proved
finite integer/Pythagorean family with exact accumulation; zero stays exact. It supplies no generic rtol,
correctly-rounded sqrt guarantee, arbitrary-dimension error bound or NaN/denormal policy.

## Source candidates for independent Phase3/4 audit

| Candidate | Exact source fact (E2) and consequence requiring further proof (E3) |
|---|---|
| ELIPS-METAL-001 completion/errors | M:173-176,191-195,239-243,288-294,366-383: waits without status/error inspection, always-true idle; E3 failures may return success and concurrent idle reporting may be misleading. |
| ELIPS-METAL-002 cache/lifecycle concurrency | M:24-44,127-142: unsynchronized lazy unordered_map insertion and shutdown; E3 shared-backend first dispatch/shutdown needs race/lifetime probes. Synchronous waits do not serialize these CPU mutations. |
| ELIPS-METAL-003 k/overflow/shape | M:250-253,275-276,335-338; S:183-185,276-278: k>1024 pads tail; unchecked products/narrowing/offsets in C10. E3 wrong large-k results and memory-access failures require independent repro. The width loop shifts before capping and can wrap for extreme size_t k. |
| ELIPS-METAL-004 sentinel/nonfinite ordering | S:148,167-170,259-270: 1e38/-1 and ordinary comparisons; E3 finite distances >= sentinel can lose to padding, NaNs have no total ordering, and signed candidate IDs constrain representable rows. |
| ELIPS-METAL-005 allocation/error suppression | M:215-242,266-291,317-370: compute buffers/encoders unchecked; standalone allocate alone handles nil. GpuIVFFlatIndex.cpp:114-116 retries generic GPU scan on all IVF errors; GpuBruteForceIndex.cpp:112,117 returns empty on backend errors. E3 callers may confuse failure with empty results. |
| ELIPS-METAL-006 metadata/docs | M:97-112: estimated free memory and half-search flag; docs/internals/gpu-engine.md:297-300,308,314-315,330-331 disagree with C02/C04/C06/C13. E3 capability consumers/documentation may overstate available behavior. |
| ELIPS-METAL-007 residency/copies | GpuBruteForceIndex.cpp:60-71,109-116; M:215-242,266-291: retained database allocation is bypassed during search, full matrix copied CPU→GPU again. E3 peak memory/throughput costs need measurement. |

## Baseline and limits of evidence

E0 C19-C21 are inherited executed evidence, not new A7 GPU runs. E2 existing tests include literal known-buffer
round trips and 64 cleanup cycles (MetalBackendTest.cpp:63-80,87-118), distance/top-k differentials, bf_knn,
flat and clustered IVF comparisons. MetalRealKernelParityTest.cpp uses elips CPU `distance` (94), selector truth from
GPU distances (113-117), tolerance 6e-3 (25), d2/64/128/384 and k1/10/100 (150-152); padding tests stay below
1024 (167-168). BfKnn/IVF files use elips CPU truth and 6e-3 tolerances (MetalBruteForceKnnParityTest.cpp:28,74;
MetalIvfParityTest.cpp:34,133-143), not independent mathematical truth. This retains GAP-P0-M-901.
E3 cache races, status/error faults, private-storage behavior, large-k/overflow/exhaustion, nonfinite/denormal
ordering, broad precision and performance remain unproved. Independent later probes must preserve existing
tests and original failed diagnostic. Report awaits a different-agent claim audit; no fixes or gate approval.
