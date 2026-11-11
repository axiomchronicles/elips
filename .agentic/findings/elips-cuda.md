---
agent: a8-cuda
phase: 1
status: needs-verify
source_snapshot: 90b484bdea6d5292e83a3f1fcf53c7fee534b655
cuda_status: REVIEWED_NOT_EXECUTED
claims:
  - claim: "C01: The executed non-GPU inventory reports Darwin/arm64 and command -v nvcc exits 1; no CUDA compilation or execution was performed for this report."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a8-cuda/tool-inventory.txt (uname -s; uname -m); /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a8-cuda/inventory-and-preservation.txt (/bin/zsh -c 'command -v nvcc', exit 1)"
  - claim: "C02: CudaBackend implements lifecycle, device metadata, allocation/copy, distance, top-k and synchronization through one device ordinal, stream and cuBLAS handle."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/CudaBackend.hpp:27-69; include/elips/gpu_engine/GpuBackend.hpp:40-110"
  - claim: "C03: Initialization substitutes ordinal 0 for an invalid requested ordinal, creates a stream and BLAS handle, and records experimental metadata; discovery initializes one default CUDA instance."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/CudaBackend.cu:42-94; src/gpu_engine/GpuDeviceManager.cpp:74-82"
  - claim: "C04: Distance dispatch stages complete host spans, forms a dot matrix with cublasSgemm, optionally computes norms, finalizes on the stream, waits and copies the full matrix back."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/CudaBackend.cu:140-194"
  - claim: "C05: Three implemented kernels compute row norms, finalize metric distances and select top-k; norms/finalization use 256-thread blocks and top-k uses one 256-thread block per query with 2048 bytes of shared scratch."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/kernels/elips_cuda_kernels.cu:21-105,110-129"
  - claim: "C06: Metric finalization is cosine 1-dot on assumed normalized inputs, negated dot product, or sqrt(max-by-comparison(normQ+normDB-2dot,0)); metric codes depend on enum order."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/kernels/elips_cuda_kernels.cu:31-47; src/gpu_engine/backends/cuda/kernels/elips_cuda_kernels.cuh:12-13; include/elips/Config.hpp:27; include/elips/vector_engine/Metrics.hpp:10-22"
  - claim: "C07: Top-k rescans all candidates in k serial iterations, orders by distance then candidate-row ordinal, and uses uniform shared-memory reduction barriers."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/kernels/elips_cuda_kernels.cu:50-105,125-129"
  - claim: "C08: Selection starts at -FLT_MAX, tests ordinary float relations, and writes FLT_MAX with uint32(-1) when no eligible candidate exists; no explicit nonfinite policy is implemented."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/kernels/elips_cuda_kernels.cu:65-100"
  - claim: "C09: Backend methods do not check initialization, span/count consistency, copy bounds, multiplication overflow, int narrowing or k<=nb; zero counts return success without filling output."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/CudaBackend.cu:106-133,140-194,198-226; src/gpu_engine/backends/cuda/kernels/elips_cuda_kernels.cuh:26-30"
  - claim: "C10: DeviceScratch frees temporary allocations on return; GpuBuffer has a default destructor, and CUDA free_device must explicitly consume and cudaFree its pointer."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/CudaBackend.cu:31-35,106-115; include/elips/gpu_engine/GpuBuffer.hpp:13-39"
  - claim: "C11: CUDA selection does not reuse the retained flat/IVF device database copies; each distance/top-k invocation allocates new scratch and transfers its host inputs/results."
    evidence_level: E2
    evidence: "src/gpu_engine/GpuBruteForceIndex.cpp:44-53,108-117,165-169; src/gpu_engine/detail/IvfIndexState.cpp:85-115,404-418; src/gpu_engine/backends/cuda/CudaBackend.cu:146-156,190-192,202-224"
  - claim: "C12: CUDA ivf_scan is an inherited BackendUnavailable result; IVFFlat gathers host candidates then retries through generic distance/top-k on every IVF error."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/CudaBackend.hpp:56-57; include/elips/gpu_engine/GpuBackend.hpp:84-106; src/gpu_engine/GpuIVFFlatIndex.cpp:93-116,137-149"
  - claim: "C13: PQ training/encoding and approximate decoded-candidate ranking use CPU code, followed by CUDA exact reranking; graph search delegates to CPU HNSW."
    evidence_level: E2
    evidence: "src/gpu_engine/GpuQuantizationPipeline.cpp:17-52; src/gpu_engine/GpuIVFPQIndex.cpp:132-147,196-236; src/gpu_engine/GpuGraphIndex.cpp:115-118,145-157"
  - claim: "C14: Runtime capability flags advertise CAGRA/IVFPQ/batching/half search, but CUDA computation uses float/SGEMM and initialization consumes only device_index from GpuConfig."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/CudaBackend.cu:42-94,161-186; src/gpu_engine/backends/cuda/kernels/elips_cuda_kernels.cu:21-55; include/elips/gpu_engine/GpuConfig.hpp:72-90"
  - claim: "C15: Return codes are checked for main allocation/copies/SGEMM and batch stream waits, but discarded for cublasSetStream, cudaMemGetInfo, resource destruction and public synchronize; wrappers return void without immediate launch-error checks."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/CudaBackend.cu:20-35,57-68,97-131,146-192,203-234; src/gpu_engine/backends/cuda/kernels/elips_cuda_kernels.cu:110-129"
  - claim: "C16: Only initialize selects the device; there is no local mutex, repeated-initialize guard or deleted copy constructor, and default_stream exposes the owned stream."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/CudaBackend.hpp:27-69; src/gpu_engine/backends/cuda/CudaBackend.cu:39-104,106-234"
  - claim: "C17: Single-query flat/IVF/PQ ranking can turn backend errors into empty hits; hybrid search then uses its CPU child without logging in that path."
    evidence_level: E2
    evidence: "src/gpu_engine/GpuBruteForceIndex.cpp:108-117; src/gpu_engine/GpuIVFFlatIndex.cpp:52-70; src/gpu_engine/GpuIVFPQIndex.cpp:47-59; src/gpu_engine/GpuHybridIndex.cpp:62-68"
  - claim: "C18: The CUDA target requires Toolkit>=12, C++20 with the project's expected polyfill, default architectures 70/80/90 and fast math; missing-toolkit return does not guard parent links/definitions/install targets."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/CMakeLists.txt:8-45; include/elips/gpu_engine/GpuBackend.hpp:8; include/elips/domain/Expected.hpp:9-35,68-75; src/gpu_engine/CMakeLists.txt:53-56; CMakeLists.txt:320-323,456-457"
  - claim: "C19: CUDA CI is nonblocking and builds only elips_gpu_cuda, without a consumer executable or runtime tests; source comments asserting past compile checks supply no local E1 evidence."
    evidence_level: E2
    evidence: ".github/workflows/test.yml:149-161; scripts/ci/compile_cuda.sh:44-57; src/gpu_engine/backends/cuda/CudaBackend.hpp:4-8"
  - claim: "C20: Existing CUDA tests cover one allocation roundtrip and one basis-vector query; distance truth calls elips itself, selection checks only first ID and ascending values, and Auto selection can choose another available backend."
    evidence_level: E2
    evidence: "tests/gpu/cuda/CudaBackendTest.cpp:26-34,43-88; src/gpu_engine/GpuDeviceManager.cpp:118-146"
---

Summary:
- E2 optional experimental NVIDIA backend: one stream, one BLAS handle, manual buffer ownership.
- E2 complete host distance matrices use SGEMM plus norm/finalization kernels; top-k rescans k times.
- E2 metrics match the declared elips ordering convention; CUDA numerical accuracy is unmeasured.
- E2 IVF scan is unsupported; PQ approximation/training and graph traversal run CPU code.
- E2 dimensions, strides, span sizes, overflow and nonfinite behavior lack backend validation.
- E2 lifecycle/device affinity, unchecked return codes and fallback observability need later audit.
- E2 capability flags exceed the implemented CUDA kernel surface; compute is FP32 with fast math.
- E2 CI archive builds and limited self-reference tests do not establish CUDA runtime correctness.
- E0 non-GPU inventory only: Darwin arm64, native nvcc absent; Docker executable presence is not a toolkit check.
- CUDA REVIEWED, NOT COMPILED, NOT EXECUTED; no E1, hardware/parity gate or T3 disposition granted.

## Scope and API map

Paths are relative to `/Users/kuroyami/TuboxLabProject/ellips/.agentic/worktrees/a8-cuda` at the source snapshot above. E2 is source review, not execution evidence. Sources/tests were not edited; inventory/preservation receipts are in root `logs/a8-cuda/`. FAISS was not modified. A separate verifier must audit this report.

| E2 component | Purpose, types and public contract | Citation |
|---|---|---|
| CudaBackend | Final GpuBackend adapter; cudaStream_t, cublasHandle_t, int ordinal, bool lifecycle, cached GpuDeviceInfo; public default_stream is a borrowed handle. | CudaBackend.hpp:27-69 |
| GpuBackend/GpuError | Host spans/counts with expected<void,error>; ordinal uint32 top-k outputs; eight coarse error codes; void synchronize/free/shutdown. | include/elips/gpu_engine/GpuBackend.hpp:15-24,40-110 |
| GpuBuffer/DeviceScratch | Move-only pointer/size/handle descriptor needing explicit free; private scope scratch uses cudaMalloc/cudaFree. No CUDA allocation registry or pinned/unified allocation path appears. | include/elips/gpu_engine/GpuBuffer.hpp:13-52; CudaBackend.cu:31-35,106-133 |
| CUDA target | Two .cu translation units; cudart/cuBLAS public dependencies; ELIPS_ENABLE_CUDA defaults OFF, legacy ELIPS_GPU_CUDA aliases it. | cuda/CMakeLists.txt:27-45; CMakeLists.txt:115-125 |

E2 path abbreviations: `CudaBackend.*` and `cuda/CMakeLists.txt` are under `src/gpu_engine/backends/cuda/`; `kernels.*` is `src/gpu_engine/backends/cuda/kernels/elips_cuda_kernels.cu`. Other bare GPU `.cpp` names and `detail/` paths are under `src/gpu_engine/`; `GpuBuffer.hpp` means `include/elips/gpu_engine/GpuBuffer.hpp`.

## Data flow and kernel invariants

| E2 entry point | Layout and control flow | Citation |
|---|---|---|
| compute_distances_batch | Contiguous FP32 Q[nq,dim], DB[nb,dim], D[nq,nb], no stride parameter. Transpose interpretation lets column-major SGEMM C[nb,nq] land at row-major D[q*nb+j]. H2D Q/DB -> SGEMM -> optional norms -> finalize -> stream wait -> D2H D. | CudaBackend.cu:140-194 |
| l2_norms_sq_kernel | One thread per row serially sums dim squares; row>=rows returns, no shared state or barrier. Wrapper ceil(rows/256) blocks. | kernels.*:21-28,110-114 |
| finalize_kernel | One thread per matrix entry; bounds guard, metric switch, row/column norm lookup for Euclidean. Wrapper ceil(nq*nb/256) narrows grid to int. | kernels.*:31-47,117-122 |
| top_k/topk_kernel | H2D D -> one block per query -> k scans/reductions -> stream wait -> D2H two nq*k arrays. Candidate order is (value,row index), not RecordID. Fixed block is power-of-two; barriers are outside conditional reduction work and all threads run the same k iterations. | CudaBackend.cu:198-226; kernels.*:54-105,125-129 |

E2 there is no 1024-k cap or dimension divisibility requirement in these kernels; norm cost is serial in dim per row and top-k rescans nb for every selected result (C05/C07). Counts narrow to signed int for BLAS/kernel arguments while allocation products remain unchecked size_t (C09). Launch wrappers supply no per-device block/grid/shared-memory limit check (kernels.*:110-129).

E2 generic callers materialize a host matrix between distance and top-k (src/gpu_engine/GpuSearchPipeline.cpp:14-21; BruteForceKnn.cpp:61-82). Flat clamps k to count; bf_knn validates row-span lengths but sends original k to the backend, then retains only min(k,nb) results and public -1/+inf padding (GpuBruteForceIndex.cpp:103-117; BruteForceKnn.cpp:45-89). Neither direct CUDA entry point enforces the wrapper declaration's k<=nb precondition (C09).

E2 collection preparation rejects NaN/Inf and normalizes cosine vectors (src/Database.cpp:849-853); direct backend/native GPU APIs retain their own unchecked contract. True L2 and negated dot are declared elips metric semantics (C06), not a parity disposition. All arithmetic here uses float; --use_fast_math is enabled and no explicit BLAS math-mode/precision selection is present (C14/C18).

## Resources, errors and threading

E2 initialize creates resources after device selection; BLAS-create failure destroys the new stream. Destruction calls shutdown, which destroys BLAS then stream and clears initialized, leaving cached device metadata (CudaBackend.cu:39-104). DeviceScratch scope cleanup covers normal and early returns, but cudaFree failures are discarded. GpuBuffer move assignment overwrites a prior descriptor without freeing it; freeing is the owner's responsibility (GpuBuffer.hpp:30-39; C10).

E2 flat destructor explicitly releases its retained buffer (GpuBruteForceIndex.cpp:35-41). IVF state retains vector/centroid buffers with a default destructor, so teardown has no explicit CUDA release in that state (detail/IvfIndexState.hpp:120-121; detail/IvfIndexState.cpp:47,85-115). Database clears collections before destroying its borrowed backend owner (src/Database.cpp:1614-1616; include/elips/elips.hpp:435-439).

E2 CUDA runtime errors map memory allocation to InsufficientMemory, absent/invalid device/driver to DeviceNotFound, initialization to InitializationFailed, and everything else to KernelLaunchFailed; scratch allocation failure always becomes InsufficientMemory. Transfer entry points collapse failures to TransferFailed, SGEMM/stream waits to KernelLaunchFailed, with no retained vendor diagnostic (CudaBackend.cu:20-28,106-133,146-192,203-224). is_idle returns false for both not-ready and stream-query errors; public synchronize discards status (CudaBackend.cu:229-234). Beyond borrowed default_stream, no caller stream-management/event/request API, asynchronous copy path or backend-local synchronization guard exists in this CUDA implementation (CudaBackend.hpp:27-69; CudaBackend.cu:106-234).

## Static candidate smells for later adversarial audit

| ID / level | Exact source-level observation and boundary | Evidence |
|---|---|---|
| ELIPS-CUDA-001 / E2 | Unchecked count/span/byte products and int casts can describe more memory than allocated spans. Zero dimensions/counts report success without initializing outputs; transfer bytes are not compared to GpuBuffer.bytes. | CudaBackend.cu:106-133,144-162,190-215,220-224; kernels.*:113,119-122 |
| ELIPS-CUDA-002 / E2 | Euclidean norm-minus-dot formulation permits cancellation; v>0?v:0 has no finite check. Negative infinity is below the initial -FLT_MAX threshold; NaN has no explicit ordering. Exhaustion writes FLT_MAX/UINT32_MAX, rather than the public bf_knn +inf/-1 format. No GPU repro or tolerance is established. | kernels.*:26-27,43-44,65-100; BruteForceKnn.cpp:55-56,83-89 |
| ELIPS-CUDA-003 / E2 | Repeated initialize is unguarded and overwrites raw stream/BLAS fields; the class does not prohibit shallow copying these handles. Operations and shutdown lack initialized/lifecycle checks, local locking and per-call device rebinding. Caller discipline is implicit. | CudaBackend.hpp:27-69; CudaBackend.cu:42-65,97-104,106-234 |
| ELIPS-CUDA-004 / E2 | Stream binding, memory-info retrieval, resource destruction and public synchronization discard error statuses; kernels have no immediate launch error check, though batch stream waits do check completion status. | CudaBackend.cu:61-68,97-99,115,187-188,217-218,229-234; kernels.*:110-129 |
| ELIPS-CUDA-005 / E2 | Capability metadata claims CAGRA and half search beyond this kernel map; CUDA has no IVF/PQ/graph kernels here, and precision config does not select another arithmetic type. | CudaBackend.cu:85-91,161-186; CudaBackend.hpp:56-57; kernels.*:21-129; GpuQuantizationPipeline.cpp:17-52; GpuGraphIndex.cpp:115-118 |
| ELIPS-CUDA-006 / E2 | Retained device index copies are bypassed by host-input CUDA search; scratch allocation and full-matrix host/device roundtrips repeat between stages. IVF default teardown omits explicit release. These are source observations, not measured latency/leaks. | GpuBruteForceIndex.cpp:108-117,165-169; CudaBackend.cu:146-156,190-192,202-224; detail/IvfIndexState.cpp:47,85-115,404-418; detail/IvfIndexState.hpp:120-121 |
| ELIPS-CUDA-007 / E2 | Index errors become empty hits and can trigger silent CPU search; IVFFlat retries every IVF error, PQ list-probe failure expands to all candidates. bf_knn/batch pipeline instead propagate backend errors. | C17; GpuIVFFlatIndex.cpp:109-116; GpuIVFPQIndex.cpp:172-186; BruteForceKnn.cpp:63-66,78-82; GpuSearchPipeline.cpp:14-21 |
| ELIPS-CUDA-008 / E2 | Discovery records only default CUDA ordinal; Specific nonzero device selection cannot find it in that inventory. Direct initialize substitutes zero for invalid ordinal. Missing Toolkit returns before target creation while parent still references target. | GpuDeviceManager.cpp:74-82,124-136; CudaBackend.cu:47-49; cuda/CMakeLists.txt:8-11; src/gpu_engine/CMakeLists.txt:53-56; CMakeLists.txt:456-457 |
| ELIPS-CUDA-009 / E2 | CUDA test Auto preference can demote to another backend; only metadata test asserts backend cuda. Distance is an elips self-reference; full tied ID/value truth, nonfinite/overflow/lifecycle/concurrency coverage is absent from these three tests. CI is nonblocking archive-only, with no actual NVIDIA execution evidence here. | tests/gpu/cuda/CudaBackendTest.cpp:26-34,43-88; GpuDeviceManager.cpp:118-146; .github/workflows/test.yml:149-161; scripts/ci/compile_cuda.sh:44-57 |

E2 implementation/stub distinction: three kernel bodies and SGEMM dispatch are present; IVF is explicitly inherited unsupported; FP16/int8/CAGRA support flags are declarations of capability, not corresponding CUDA implementations. No source fix, test weakening, CUDA execution, independent behavioral verification or parity gate approval is part of this Phase1 deliverable.
