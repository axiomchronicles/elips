---
agent: a6-gpu-common
phase: 1
status: needs-verify
revision: a1b5b7145ba17bed4daefc844738cf33ec4abb40
claims:
  - claim: GpuBackend combines lifecycle, allocation, copies, host-span distance/top-k/IVF operations and synchronization; separate kernel/stream ports have no source implementers.
    evidence_level: E2
    evidence: include/elips/gpu_engine/GpuBackend.hpp:40-110; include/elips/gpu_engine/GpuKernelPort.hpp:12-35; include/elips/gpu_engine/GpuStreamPort.hpp:9-15; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a6-gpu-common/vestigial-ports.txt
  - claim: Backend selection ranks CUDA/HIP/Metal, probes one default instance per compiled backend and initializes only the chosen candidate, returning nullopt without its initialization error.
    evidence_level: E2
    evidence: src/gpu_engine/BackendSelector.cpp:8-62; src/gpu_engine/GpuDeviceManager.cpp:60-93,118-174
  - claim: Database startup logs permitted CPU demotion and throws BackendUnavailableError for unavailable RequireGpu/Specific requests without allow_cpu_fallback.
    evidence_level: E2
    evidence: src/Database.cpp:754-804; include/elips/gpu_engine/GpuConfig.hpp:62-66
  - claim: The collection factory selects direct GPU brute force only for its explicit GPU-serve mode; other GPU configurations create a hybrid whose search always tries its GPU child first.
    evidence_level: E2
    evidence: src/IndexFactory.cpp:107-119; src/gpu_engine/GpuHybridIndex.cpp:14-38,43-68
  - claim: GpuBuffer and PinnedBuffer are movable noncopyable descriptors with default destructors; actual device release requires the backend or pool owner.
    evidence_level: E2
    evidence: include/elips/gpu_engine/GpuBuffer.hpp:13-39; include/elips/gpu_engine/PinnedBuffer.hpp:13-34; src/gpu_engine/backends/metal/MetalBackend.mm:144-158; src/gpu_engine/backends/cuda/CudaBackend.cu:106-115; src/gpu_engine/backends/hip/HipBackend.hip:132-145
  - claim: GpuMemoryManager lazily retains root allocations and best-fit suballocates them; GpuMemoryPool independently allocates one initial buffer and uses first-fit blocks.
    evidence_level: E2
    evidence: src/gpu_engine/GpuMemoryManager.cpp:26-97,100-136,182-196; src/gpu_engine/GpuMemoryPool.cpp:6-41
  - claim: GpuMemoryPool retains a Block reference across vector push_back, splits at the unrounded byte count and recursively locks its mutex through used-to-available.
    evidence_level: E2
    evidence: src/gpu_engine/GpuMemoryPool.cpp:27-38,67-78; include/elips/gpu_engine/GpuMemoryPool.hpp:40-41
  - claim: Pooled views discard the backend handle needed by private Metal blits; the pinned allocation entry uses aligned_alloc/free rather than a page-locking API.
    evidence_level: E2
    evidence: src/gpu_engine/GpuMemoryManager.cpp:67,97,139-156; src/gpu_engine/GpuMemoryPool.cpp:38; src/gpu_engine/backends/metal/MetalBackend.mm:146-151,170-171,188-189
  - claim: IVF state owns two device-buffer descriptors but its destructor and both IVF index destructors are default, without explicit teardown release.
    evidence_level: E2
    evidence: src/gpu_engine/detail/IvfIndexState.hpp:120-121; src/gpu_engine/detail/IvfIndexState.cpp:47,85-115; src/gpu_engine/GpuIVFFlatIndex.cpp:33; src/gpu_engine/GpuIVFPQIndex.cpp:86; include/elips/gpu_engine/GpuBuffer.hpp:16
  - claim: Clone exports/imports host snapshots; Flat/HNSW implement the CPU transfer port, while CPU IVFFlat/IVFPQ/IVFScalarQuantizer do not inherit it and GPU clone entry points reject absent ports.
    evidence_level: E2
    evidence: src/gpu_engine/GpuIndexTransferManager.cpp:5-28; include/elips/index_engine/IndexFlat.hpp:26; include/elips/index_engine/IndexHNSW.hpp:39; include/elips/index_engine/IndexIVFFlat.hpp:26; include/elips/index_engine/IndexIVFPQ.hpp:31; include/elips/index_engine/IndexIVFScalarQuantizer.hpp:33; src/gpu_engine/GpuIVFFlatIndex.cpp:216-235
  - claim: GPU brute-force and IVF search supply host vectors to backend kernels despite retained device copies; staging failures are discarded by best-effort synchronization.
    evidence_level: E2
    evidence: src/gpu_engine/GpuBruteForceIndex.cpp:44-53,108-117,165-169; src/gpu_engine/detail/IvfIndexState.cpp:85-115,404-411; src/gpu_engine/GpuIVFFlatIndex.cpp:52-62,109-116
  - claim: QueryBatcher owns copied query vectors and futures, but invokes the callback with only the first request's k in both flush and worker paths.
    evidence_level: E2
    evidence: src/gpu_engine/QueryBatcher.cpp:23-33,36-63,67-104; include/elips/gpu_engine/QueryBatcher.hpp:49-70
  - claim: Single-query kernel errors can become empty hits, hybrid then searches CPU without a local log/counter, and GPU graph search delegates directly to CPU HNSW.
    evidence_level: E2
    evidence: src/gpu_engine/GpuBruteForceIndex.cpp:109-117; src/gpu_engine/GpuHybridIndex.cpp:62-68; src/gpu_engine/GpuGraphIndex.cpp:115-118,146-156; src/gpu_engine/GpuIVFFlatIndex.cpp:61-70,141-143
  - claim: Distribution is an owning local child-index wrapper with round-robin placement/replica selection, sequential shard calls and CPU partial-sort merging; shard snapshots discard IVF/PQ payloads.
    evidence_level: E2
    evidence: include/elips/gpu_engine/GpuDistributedIndex.hpp:59-62; src/gpu_engine/GpuDistributedIndex.cpp:41-102,128-152,173-203,274-290,310-320
  - claim: Ingestion normalization/quantization and PQ codebook training/encoding run CPU code without backend calls; ingestion quantization hashes magnitudes rather than assigning trained centroids.
    evidence_level: E2
    evidence: src/gpu_engine/GpuIngestionPipeline.cpp:6-46; src/gpu_engine/GpuQuantizationPipeline.cpp:17-52; src/quant_engine/KMeans.cpp:166-179,249-284; docs/internals/gpu-engine.md:744-764
  - claim: Database GPU statistics are a default member returned unchanged, and the profiler records supplied durations; no production source consumes the listed pool/precision/batching/profiling configuration fields.
    evidence_level: E2
    evidence: include/elips/elips.hpp:433; src/Database.cpp:2005; src/gpu_engine/GpuProfiler.cpp:5-22; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a6-gpu-common/unused-config.txt
  - claim: Source and test diffs against the mission base are empty for the inspected production trees.
    evidence_level: E0
    evidence: /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a6-gpu-common/commands.jsonl; source-preservation.txt (git diff --exit-code f0d28ee68ac70f0a77fb966775f3b62a61c6da79 -- include src tests bindings CMakeLists.txt, exit 0)
---

Summary:
- E2 one active host-input/backend-output contract; standalone kernel/stream ports are declarations.
- E2 device policy is enforced at Database open; query fallback has weaker observability.
- E2 manual buffer ownership, two unrelated allocators, synchronous copy/kernel entry points.
- E2 pool locking/reference hazards, private-Metal subview mismatch and IVF teardown release gap.
- E2 clones transfer host snapshots; CPU IVF transfer ports are absent.
- E2 batching drops per-request k; distribution runs children sequentially and merges on CPU.
- E2 graph traversal, ingestion and PQ training/encoding use CPU implementations.
- E2 advertised counters/configuration exceed their production integration.
- E0 source/test preservation only; no new behavioral probe or backend compile was performed.
- CUDA/HIP reviewed NOT EXECUTED, no E1; Phase0 suite counts establish no additional GPU semantics.

## Purpose, files, types and API

Paths below are relative to `/Users/kuroyami/TuboxLabProject/ellips/.agentic/worktrees/a6-gpu-common`.
E2 the common layer provides vendor dispatch, index adapters, snapshot interchange and
optional resource/batching helpers. `src/gpu_engine/CMakeLists.txt:5-24,52-70` selects the
common static library and compiled Metal/CUDA/HIP backends. There is no CPU GpuBackend;
CPU fallback uses native Index implementations (`src/gpu_engine/GpuDeviceManager.cpp:23-33`; `src/IndexFactory.cpp:119`).

| E2 key surface | Data and responsibility | Exact source |
|---|---|---|
| GpuConfig / GpuDeviceInfo | policy, backend/index selector, memory/batch/precision settings; capability/device facts | `include/elips/gpu_engine/GpuConfig.hpp:11-90`; `include/elips/gpu_engine/GpuDeviceInfo.hpp:9-37` |
| GpuBackend / GpuError | initialize/shutdown; allocate/free/upload/download; full host matrices, ordinal top-k, optional IVF scan; eight coarse errors | `include/elips/gpu_engine/GpuBackend.hpp:15-24,40-110` |
| GpuIndex | Index + IndexTransferPort; expected batch build/search, CPU import/export, device-byte/backend getters | `include/elips/gpu_engine/GpuIndex.hpp:20-44` |
| IndexSnapshot | metric, uint16 dimension, owned IDs/fp32 vectors, optional IVF centroids/assignments and PQ payload | `include/elips/index_engine/IndexSnapshot.hpp:26-55` |
| IvfIndexState | owned host rows, IDs/map, centroids, list memberships, two device copies; CandidateSet owns gathered rows/ordinals | `src/gpu_engine/detail/IvfIndexState.hpp:23-27,105-121` |
| QueryBatcher / profiler | copied pending queries/promises, mutex/CV/thread, atomic counts; supplied timing vector | `include/elips/gpu_engine/QueryBatcher.hpp:49-70`; `src/gpu_engine/GpuProfiler.cpp:5-22` |

## Control flow and actual integration

E2 startup probes one default instance of each enabled backend, suppresses probe exceptions,
then ranks CUDA100/HIP90/Metal80, CAGRA support and memory. The selector filters Specific;
manager filtering also honors preference/index for other policies. Only the selected candidate
is initialized, with no retry of the next backend (`src/gpu_engine/BackendSelector.cpp:19-62`;
`src/gpu_engine/GpuDeviceManager.cpp:60-174`). Metal ignores GpuConfig and chooses devices[0]; CUDA/HIP
initialize a requested valid ordinal but probes always use defaults (`src/gpu_engine/backends/metal/MetalBackend.mm:81-98`;
`src/gpu_engine/backends/cuda/CudaBackend.cu:42-49`; `src/gpu_engine/backends/hip/HipBackend.hip:57-67`). Thus the probe inventory cannot enumerate
nonzero ordinals for Specific selection. `can_fit_index` is only an unchecked raw-vector/
graph estimate and has no caller in scanned source (`src/gpu_engine/GpuDeviceManager.cpp:177-185`; navigation log).

E2 Database owns one backend and lends it to all Collections; destruction clears collections
first (`include/elips/elips.hpp:435-439`; `src/Database.cpp:1614-1616`). Collection uses its shared
search lock (`src/Database.cpp:1203`), but direct GPU index state has no internal mutex. Multiple
Collections therefore share backend resources without a cross-collection backend lock.
Metal caches pipelines in an unguarded unordered_map (`src/gpu_engine/backends/metal/MetalBackend.mm:24-43`); CUDA/HIP
each own one stream and BLAS handle (`src/gpu_engine/backends/cuda/CudaBackend.cu:57-65`; `src/gpu_engine/backends/hip/HipBackend.hip:102-110`).

E2 backend math entry points receive host spans, allocate scratch, dispatch and return host
outputs. BF/IVF retained device copies are not arguments to these searches. Metal copies
shared-memory contents or performs private-buffer blits; kernel paths create fresh shared
buffers (`src/gpu_engine/backends/metal/MetalBackend.mm:144-195,215-242`). CUDA upload/download use synchronous cudaMemcpy,
compute waits on its stream; HIP similarly exposes synchronous copies and waits for async
kernel download (`src/gpu_engine/backends/cuda/CudaBackend.cu:119-133,187-194`; `src/gpu_engine/backends/hip/HipBackend.hip:149-161,231-239`).
No common events, nondefault-stream selection, async transfer token or cancellation API exists in GpuBackend. Metal synchronize commits an empty command buffer and is_idle returns true;
CUDA/HIP synchronize discard runtime status (`src/gpu_engine/backends/metal/MetalBackend.mm:375-383`;
`src/gpu_engine/backends/cuda/CudaBackend.cu:229-234`; `src/gpu_engine/backends/hip/HipBackend.hip:277-283`). Those are source facts, not concurrency proof.

E2 factory Auto picks IVFFlat when supports_ivf_pq is advertised, otherwise BF; explicit
CagraGraph creates GpuGraphIndex, whose traversal is CPU HNSW. GPU-build/CPU-serve is an enum
without corresponding factory serving behavior (`src/gpu_engine/GpuHybridIndex.cpp:14-38,62-68`;
`src/IndexFactory.cpp:107-116`; `docs/adr/ADR-GPU-003-gpu-build-cpu-serve.md:34-40`). IVF coarse
training is CPU loops, probing uses GPU distance/top-k, and candidates are host-gathered
(`src/gpu_engine/detail/IvfIndexState.cpp:118-190,395-422,485-500`). IVFPQ trains/encodes CPU residual PQ, CPU-scores
decoded candidates, then GPU-reranks up to4k originals (`src/gpu_engine/GpuIVFPQIndex.cpp:100-125,194-236`).
IVFFlat retries generic GPU distance/top-k on any ivf_scan error, not only unsupported
(`src/gpu_engine/GpuIVFFlatIndex.cpp:109-116`); IVFPQ uses all candidates on probe failure (:172-177).

E2 snapshot clone is export followed by import, without device-to-device copies or transaction
rollback (`src/gpu_engine/GpuIndexTransferManager.cpp:5-28`). Graph rebuilds CPU topology from vectors;
IVF restores shape-compatible centroids/assignments or retrains (`src/gpu_engine/GpuGraphIndex.cpp:209-235`;
`src/gpu_engine/detail/IvfIndexState.cpp:339-373`). Compressed CPU Flat exports decoded vectors, so snapshot fp32
does not imply original exact rows (`src/IndexFlat.cpp:133-148`). Hybrid mirrors CPU then GPU
on import, GPU then CPU on build (`src/gpu_engine/GpuHybridIndex.cpp:80-97,122-136,163-175`). Sharding
splits contiguous batch/snapshot rows, places incremental rows round-robin, broadcasts removes,
queries children sequentially and concatenates/partial-sorts local top-k by distance. Replication
round-robins whole queries and reports first-child logical count (`src/gpu_engine/GpuDistributedIndex.cpp:12-36,45-113,128-203`).

## Ownership, invariants and errors

E2 GpuBuffer moves clear the source descriptor; assignment overwrites the destination without
freeing it. Owners must release before replacement and outlive all borrowed views. Managers
retain root descriptors; pooled views carry `(ptr, requested_bytes, nullptr)` and must return
to that allocator, never directly to backend free. `deallocate/release(GpuBuffer&&)` does not
clear pooled callers' descriptors (`include/elips/gpu_engine/GpuBuffer.hpp:21-39`; `src/gpu_engine/GpuMemoryManager.cpp:67,97,126-136`;
`src/gpu_engine/GpuMemoryPool.cpp:38,44-64`). Shutdown frees manager roots even if views remain outstanding
(:182-196); no active-GPU-use fence appears there. GpuMemoryManager initialize sets a ceiling,
default80% of reported total, with no allocation or lock (:26-32). Memory statistics count
rounded reservations; available sums free blocks plus uncommitted budget (:159-174).

E2 correctness requires validated shape products, nonzero dimensions before modulo/division,
ordinal width/limits, IDs length>=nb, compatible metrics/dimensions across children, valid
codec/assignment payloads and producer completion before freeing buffers. bf_knn checks span
products but multiplies without overflow guards (`src/gpu_engine/BruteForceKnn.cpp:45-58`);
GpuSearchPipeline checks ordinal<nb but not db_ids length (`src/gpu_engine/GpuSearchPipeline.cpp:14-30`).
Index metric orientation is Euclidean sqrt, negative IP, normalized-input cosine
(`include/elips/vector_engine/Metrics.hpp:10-24`; `include/elips/gpu_engine/BruteForceKnn.hpp:30`). The expected backend
error port preserves fewer details than native exceptions/string snapshot errors: clone-to-GPU
maps every string to IndexBuildFailed (:15-20), while single-query BF/IVFFlat/IVFPQ drop kernel
errors into empty hits. Batch BF preserves expected errors, IVF batch ranking can still emit
empty rows, and hybrid batch simply delegates (`src/gpu_engine/GpuBruteForceIndex.cpp:153-169`;
`src/gpu_engine/GpuIVFFlatIndex.cpp:186-208`; `src/gpu_engine/GpuHybridIndex.cpp:100-102`).

## Exact smells for independent audit

All rows are E2 static candidates, NOT executed failure reproductions or approved tier/disposition.

| ID | Source fact and consequence needing independent validation | Exact source |
|---|---|---|
| GPU-COMMON-001 | Pool used() locks mutex then available() locks the same nonrecursive mutex; allocation keeps Block& across vector growth and splits without alignment rounding. | `src/gpu_engine/GpuMemoryPool.cpp:27-38,67-78`; include/elips/gpu_engine/GpuMemoryPool.hpp:41 |
| GPU-COMMON-002 | IVF state and index destructors are default despite two explicitly allocated device buffers and nonfreeing descriptors; teardown release gap. | `src/gpu_engine/detail/IvfIndexState.cpp:47,85-115`; src/gpu_engine/detail/IvfIndexState.hpp:120-121; `src/gpu_engine/GpuIVFFlatIndex.cpp:33`; `src/gpu_engine/GpuIVFPQIndex.cpp:86`; `include/elips/gpu_engine/GpuBuffer.hpp:16` |
| GPU-COMMON-003 | Suballocators use Metal buffer.contents for private allocations and discard the retained MTLBuffer handle/offset, while private blits require that handle. | `src/gpu_engine/GpuMemoryManager.cpp:78-97`; `src/gpu_engine/GpuMemoryPool.cpp:11,32-38`; `src/gpu_engine/backends/metal/MetalBackend.mm:146-151,170-171,188-189` |
| GPU-COMMON-004 | Pinned entry uses aligned_alloc only; deallocate_pinned frees even an unknown/already-removed pointer. Pooled rvalue release does not invalidate stale descriptors. | `src/gpu_engine/GpuMemoryManager.cpp:126-156`; `src/gpu_engine/GpuMemoryPool.cpp:44-64`; `docs/adr/ADR-GPU-004-memory-management.md:15-23` |
| GPU-COMMON-005 | Buffer refresh/import can report success after discarded allocation/upload errors; persistent BF copies are unused by search. | `src/gpu_engine/GpuBruteForceIndex.cpp:44-53,108-111,229-234`; `src/gpu_engine/detail/IvfIndexState.cpp:85-115,367-373`; `src/gpu_engine/GpuGraphIndex.cpp:235-236` |
| GPU-COMMON-006 | Startup fallback is logged; query error-to-empty/hybrid CPU fallback has no local log/counter. ADR promises counted query fallback; Database stats are default-only. | `src/gpu_engine/GpuBruteForceIndex.cpp:112,117`; `src/gpu_engine/GpuHybridIndex.cpp:62-68`; `src/Database.cpp:2005`; `include/elips/elips.hpp:433`; docs/adr/ADR-GPU-008-fallback-chain.md:26-28 |
| GPU-COMMON-007 | Graph always uses CPU; batch ef_search is discarded by graph/BF/IVF, and GPU-build/CPU-serve enum lacks a factory branch. | `src/gpu_engine/GpuGraphIndex.cpp:115-118,146-148`; `src/gpu_engine/GpuBruteForceIndex.cpp:155`; `src/gpu_engine/GpuIVFFlatIndex.cpp:173`; `src/gpu_engine/GpuIVFPQIndex.cpp:261`; `src/IndexFactory.cpp:109-116` |
| GPU-COMMON-008 | Batcher drops heterogeneous k; setter/reader are unsynchronized, repeated start overwrites a joinable thread; flush missing rows break promises while worker fills empties. Stop can leave more than one batch pending. | `src/gpu_engine/QueryBatcher.cpp:11-19,42,56-58,68-79,85-104,119-122` |
| GPU-COMMON-009 | SearchPipeline has no db_ids-length/product guards. BF/graph/IVF batch methods divide/modulo dimension without rejecting0; memory/buffer products are unchecked. | `src/gpu_engine/GpuSearchPipeline.cpp:14-30`; `src/gpu_engine/GpuBruteForceIndex.cpp:156-160`; `src/gpu_engine/GpuGraphIndex.cpp:149-153`; `src/gpu_engine/detail/IvfIndexState.cpp:428-431`; `src/gpu_engine/GpuMemoryManager.cpp:14,41,71` |
| GPU-COMMON-010 | Partial hybrid/replica/shard updates remain after later child failure; constructor does not validate children, and shard export takes metric/dimension from the last child. | `src/gpu_engine/GpuHybridIndex.cpp:52-59,84-95,168-175`; `src/gpu_engine/GpuDistributedIndex.cpp:41-59,128-150,274-290,300-322` |
| GPU-COMMON-011 | Shard split divides by unchecked snapshot dimension; import clears IVF/PQ payloads and rebuilds; merge does not deduplicate IDs; batch nq narrows to unsigned. | `src/gpu_engine/GpuDistributedIndex.cpp:27,170,190-203,310-320` |
| GPU-COMMON-012 | PQ import mutates codebook before state validation and accepts PQ parameters/codes without validating codec, bit bounds, code values or exact codebook shape. Device bytes include host codebook/codes. | `src/gpu_engine/GpuIVFPQIndex.cpp:132-143,303-306,328-346`; include/elips/gpu_engine/GpuIVFPQIndex.hpp:67-68 |
| GPU-COMMON-013 | Ingestion CPU hash quantizer has no shape/divisibility/bit guards and can divide by0 for dim1/pq_dim0; it has no codebook. Docs call ingestion/PQ GPU-accelerated. | `src/gpu_engine/GpuIngestionPipeline.cpp:10-46`; `src/gpu_engine/GpuQuantizationPipeline.cpp:30-31,52`; `docs/internals/gpu-engine.md:744-764` |
| GPU-COMMON-014 | Capability flags/precision/pool/batching/profiling settings do not establish implemented dispatch; fit estimate is unchecked/unused. Profiler vector has no mutex and p99 batch latency is default-only. | `include/elips/gpu_engine/GpuConfig.hpp:72-90`; navigation log; `src/gpu_engine/GpuDeviceManager.cpp:177-185`; `src/gpu_engine/GpuProfiler.cpp:5-22`; `include/elips/gpu_engine/QueryBatcher.hpp:36`; `src/gpu_engine/QueryBatcher.cpp:108-116` |
| GPU-COMMON-015 | Backend public copies do not validate requested bytes against buffer length; Metal waits then reports success without inspecting command status/error, and pipeline cache has no lock. | `src/gpu_engine/backends/metal/MetalBackend.mm:33-43,162-195,239-243`; `src/gpu_engine/backends/cuda/CudaBackend.cu:119-133`; `src/gpu_engine/backends/hip/HipBackend.hip:149-161` |

## Evidence limits and review handoff

E2 existing common tests use a recording CPU backend for snapshot/shard checks and often
compare restored output to original output (`tests/unit/gpu/GpuAdvancedIndexTest.cpp:93-117,237-269`;
`tests/unit/gpu/TestRecordingBackend.hpp:85-112`). Batcher tests use synthetic callbacks and k1
(`tests/unit/gpu/QueryBatcherTest.cpp:15-29,48-64`). The pool test is an unconditional reported-hang skip
(`tests/unit/gpu/GpuMemoryManagerTest.cpp:113-115`); it was preserved, not executed or changed here.
Real Metal baseline inputs are `.agentic/findings/phase0-metal-build.md` and `phase0-metal-verification.md`;
this audit does not promote them to full lifecycle,
clone, multi-device, scheduling, race, leak or fallback proof.

Exact navigation/preservation argv, cwd, UTC and exits: `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a6-gpu-common/commands.jsonl`.
The empty vestigial-port source search exits1 by rg convention. Source/test preservation
diff exits0; no production source, existing tests or FAISS files were edited. No new tests,
GPU execution, CPU behavioral probe, compiler invocation, benchmark or parity gate.
Different-agent claim sampling and independent-truth reproductions remain required.
