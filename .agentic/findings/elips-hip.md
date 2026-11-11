---
agent: a9-hip
phase: 1
status: needs-verify
source_snapshot: 90b484bdea6d5292e83a3f1fcf53c7fee534b655
claims:
  - claim: "C01: HipBackend implements GpuBackend behind a HIP-type-free unique Impl; it inherits the default unsupported ivf_scan."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/HipBackend.hpp:17-64; include/elips/gpu_engine/GpuBackend.hpp:84-106"
  - claim: "C02: ROCm is opt-in; the HIP static target contains two .hip units and links hip::host and roc::hipblas with -O3 -ffast-math."
    evidence_level: E2
    evidence: "CMakeLists.txt:119-126; src/gpu_engine/backends/hip/CMakeLists.txt:21-46"
  - claim: "C03: Missing HIP/hipBLAS returns from the backend subdirectory, but parent links, defines, test registration and install selection still follow ELIPS_ENABLE_ROCM."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/CMakeLists.txt:8-18; src/gpu_engine/CMakeLists.txt:60-63; CMakeLists.txt:328-331,459-460"
  - claim: "C04: Initialization defaults an invalid device index to zero, creates one stream/BLAS handle, and ignores hipMemGetInfo and hipblasSetStream status."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/HipBackend.hip:57-114"
  - claim: "C05: Initialization has no already-initialized guard; lifecycle fields have no local lock, and later operations do not reselect the stored device_index."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/HipBackend.hip:46-52,57-126,132-160,178-283"
  - claim: "C06: GpuBuffer release is manual; HIP uses the device pointer as its backend handle, while per-call DevScratch destructors free nonnull allocations."
    evidence_level: E2
    evidence: "include/elips/gpu_engine/GpuBuffer.hpp:13-39; src/gpu_engine/backends/hip/HipBackend.hip:132-174"
  - claim: "C07: Distance calls stage contiguous host rows, form row-major dots[q*nb+b] through SGEMM transpose/leading dimensions, finalize, copy back, then synchronize."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/HipBackend.hip:185-239"
  - claim: "C08: HIP uses FP32 norms/dots/finalization with cosine 1-dot, negated IP and true L2; normalization is a caller invariant."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/HipBackend.hip:203-223; src/gpu_engine/backends/hip/kernels/cosine_fp32.hip:22-58; src/gpu_engine/backends/hip/kernels/distance_kernels.hpp:24-28"
  - claim: "C09: HIP hardcodes FP16/BF16/INT8 and half-search capability flags although its implemented compute/selection path uses float and initialization consumes only device_index from config."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/HipBackend.hip:63-100,178-274; include/elips/gpu_engine/GpuConfig.hpp:79-84"
  - claim: "C10: HIP top-k is one independent thread per query scanning nb rows with insertion into global output; finite ties keep ascending input indices, and no 1024 cap is enforced."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/kernels/cosine_fp32.hip:61-104,134-139; src/gpu_engine/backends/hip/HipBackend.hip:243-263"
  - claim: "C11: HIP writes only min(k,nb) top-k slots but downloads nq*k slots; bf_knn masks the tail, while direct GpuSearchPipeline loops through k."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/kernels/cosine_fp32.hip:77-102; src/gpu_engine/backends/hip/HipBackend.hip:248-268; src/gpu_engine/BruteForceKnn.cpp:79-89; src/gpu_engine/GpuSearchPipeline.cpp:18-31"
  - claim: "C12: CUDA selection instead assigns one 256-thread block per query with shared-memory power-of-two reduction; HIP kernels contain no warp/wave-width constant, shuffle, ballot or collective reduction."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/cuda/kernels/elips_cuda_kernels.cu:54-129; src/gpu_engine/backends/hip/kernels/cosine_fp32.hip:20-139"
  - claim: "C13: HIP has unchecked size_t allocation/copy products, int BLAS narrowing, uint32 kernel narrowing, uint32 nq*nb finalization and uint32 grid rounding."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/HipBackend.hip:185-208,218-232,248-268; src/gpu_engine/backends/hip/kernels/cosine_fp32.hip:25,52-54,104,117-119"
  - claim: "C14: HIP does not validate span lengths or transfer bytes against buffer size; after its initialization guard, distance zero nq/nb/dim or selection zero nq/nb/k returns success without filling outputs."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/HipBackend.hip:148-160,178-196,231-246,255-268"
  - claim: "C15: HIP checks copies and final stream synchronization, but launch helpers return void without launch-status checks, and synchronize discards status."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/HipBackend.hip:192-237,255-278; src/gpu_engine/backends/hip/kernels/cosine_fp32.hip:108-139"
  - claim: "C16: Nonfinite handling differs in source: HIP clamps only s<0 before sqrt; CUDA selects zero unless v>0, and CUDA selection starts after -FLT_MAX. Neither HIP comparator nor metric switch specifies NaN policy."
    evidence_level: E2
    evidence: "src/gpu_engine/backends/hip/kernels/cosine_fp32.hip:56-58,79-99,120-131; src/gpu_engine/backends/cuda/kernels/elips_cuda_kernels.cu:43-44,65-75"
  - claim: "C17: HIP IVF queries use backend distance/top-k for centroid probing and generic candidate ranking; nprobe is min(nprobe, active lists), initialized from default_ef_search_gpu."
    evidence_level: E2
    evidence: "src/gpu_engine/detail/IvfIndexState.cpp:39-45,395-422,426-454; src/gpu_engine/GpuIVFFlatIndex.cpp:52-70,109-116,137-149"
  - claim: "C18: HIP CI is non-blocking compile-only with tests disabled; the three HIP test cases skip on null selection, compare distances to elips CPU and assert only first ID plus value ordering for selection."
    evidence_level: E2
    evidence: ".github/workflows/test.yml:163-170; scripts/ci/compile_hip.sh:62-75; tests/gpu/hip/HipBackendTest.cpp:43-89"
  - claim: "C19: The executed host inventory reports Darwin arm64/Apple M4, no hipcc/rocminfo/nvcc on PATH, and absent /opt/rocm and checked hipcc paths."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a9-hip/host-inventory.json; commands.jsonl; exact argv and output retained"
---

Summary:
- E2 HIP is a host-input/output FP32 SGEMM adapter with manual buffers and per-call scratch.
- E2 scalar HIP selection diverges from CUDA block reduction; no literal wave32/64 assumption found.
- E2 unchecked bounds/narrowing, unwritten top-k tails and lifecycle/error observability need audit.
- E2 native IVF scan is unsupported; centroid probing and generic GPU candidate ranking remain available paths.
- E2 precision/capability and kernel comments describe more than the actual implementation.
- E2 non-blocking CI and small self-reference tests supply no hardware semantics evidence.
- E0 host inventory only; no HIP/CUDA compile, device execution, source changes or test changes.
- HIP/CUDA REVIEWED, NOT EXECUTED; no E1 and no parity/gap-tier decision in this report.

Scope: source citations resolve against `/Users/kuroyami/TuboxLabProject/ellips/.agentic/worktrees/a9-hip`.
All source/control-flow statements below are E2. Risks beyond those statements are explicitly E3.
The source header's historical “compile-checked” comments are not compilation evidence here.

E2 API/control flow: `GpuDeviceManager.cpp:85-93,151-159` constructs/probes HIP only when
`ELIPS_HIP_ENABLED`; `BackendSelector.cpp:8-11` ranks CUDA/HIP/Metal 100/90/80.
`HipBackend.hpp:31-60` exposes initialize/shutdown/info/availability, allocate/free,
upload/download, batch distances, top-k, synchronize/idle. `Impl` owns stream and BLAS
handle plus copied metadata; no external stream port, pinned allocator, precision dispatch,
graph kernel, training kernel or fused distance-plus-selection entry point appears in this backend.

E2 contiguous layout invariants: queries have nq*dim floats, database nb*dim, distance matrix
nq*nb, top-k arrays nq*k; row strides are dim/nb/k with no explicit stride parameters.
SGEMM uses OP_T/OP_N, m=nb, n=nq, inner=dim, lda=ldb=dim, ldc=nb
(`HipBackend.hip:199-208`). Spans borrow host storage through the synchronous API call;
successful copies and kernels finish before return. L2 scratch holds
4*(nq*dim+nb*dim+nq*nb+nq+nb) bytes; separate top-k stages 4*(nq*nb+2*nq*k).
These formulas describe allocations, not measured peak memory or checked capacity.

E2 thread/ownership model: standalone buffers survive calls and require moved ownership to
`free_device`; shutdown destroys stream/BLAS only (`HipBackend.hip:117-145`). Scratch owns
device allocations until scope exit (`166-174`). Success paths explicitly drain the shared
stream; early error returns have no explicit drain before destructors. No local mutex protects
Impl, repeated initialize, shutdown or shared BLAS handle use. Device selection happens only
at initialization. E3 callers therefore need a separately audited lifecycle/device-affinity
and concurrency contract; no concurrent-device, race, leak or error-cleanup behavior was executed.

| E2 corresponding behavior | HIP | CUDA / Metal difference | Exact anchors |
|---|---|---|---|
| Distance input staging | Counts determine allocation/copy bytes; async copies on owned stream | CUDA uses input span byte counts and synchronous input copies | HIP HipBackend.hip:185-208; CUDA CudaBackend.cu:146-166 |
| Initialization precondition | Distance/top-k reject uninitialized backend | CUDA lacks corresponding initialized guard | HIP HipBackend.hip:182,245; CUDA CudaBackend.cu:140-149,198-205 |
| L2 arithmetic | SGEMM plus scalar row norms and cancellation clamp | CUDA same identity; Metal accumulates direct squared differences in tiles | HIP cosine_fp32.hip:22-58; CUDA elips_cuda_kernels.cu:21-44; Metal elips_distance_kernels.metal:49-65 |
| Selection parallelism | 256-thread blocks; one query/thread; global insertion prefix | CUDA one query/block, 2048-byte shared reduction, k passes; Metal bitonic merge with P<=1024 | HIP cosine_fp32.hip:67-139; CUDA elips_cuda_kernels.cu:54-129; Metal MetalBackend.mm:250-253; shader:139-185 |
| k above database size | No tail initialization | CUDA emits reduction's FLT_MAX/uint32(-1) when no eligible candidate; Metal initializes 1e38/-1 | HIP cosine_fp32.hip:77-102; CUDA elips_cuda_kernels.cu:68-100; Metal shader:148-157,183-185 |
| Matrix index width | uint32 total=nq*nb and grid_for addition | CUDA finalization uses size_t total/index, but still narrows host counts/grid to int | HIP cosine_fp32.hip:52-54,104,117; CUDA elips_cuda_kernels.cu:33-34,119-122; CudaBackend.cu:162 |
| Capability metadata | FP16/BF16/INT8/half-search true; CAGRA false | CUDA gates precision flags by compute capability but advertises CAGRA true | HIP HipBackend.hip:88-100; CUDA CudaBackend.cu:70-91 |

E2 warp/wave reasoning: HIP rows and query outputs belong to individual threads, with serial
dimension/insertion loops and no shared memory, barriers, lane IDs, shuffle masks, ballot or
subgroup reduction (`cosine_fp32.hip:20-139`). The block width 256 is launch granularity,
not a coded wave width. CUDA reduction requires a power-of-two block and block-wide
`__syncthreads`, not warp lockstep (`elips_cuda_kernels.cu:80-104,127-129`). Therefore this
port contains no specific 32-versus-64 lane correctness dependency to cite. E3 actual wave
mode, BLAS implementation, occupancy and throughput need real AMD compilation/device evidence.
No automated hipify step is present in the inspected HIP CMake or compile script;
the independently maintained selection algorithms are concrete drift, not evidence of a bad shuffle port.

E2 unsupported/high-level paths: HIP inherits BackendUnavailable for `ivf_scan`; IVFFlat
falls back on every scan error to generic backend ranking (`GpuBackend.hpp:84-106`;
`GpuIVFFlatIndex.cpp:109-116`). Coarse probing caps nprobe by active lists and has no HIP
kernel-specific cap (`IvfIndexState.cpp:402-418,436-452`). PQ candidate reranking uses the
same distance/top-k pair (`GpuIVFPQIndex.cpp:47-68`). Graph search calls CPU HNSW
(`GpuGraphIndex.cpp:115-118`). Single-query backend errors become empty hits; hybrid can
then call CPU without a local error log (`GpuBruteForceIndex.cpp:109-117`; `GpuHybridIndex.cpp:62-68`).
These are shared wrapper paths, not observed HIP fallback behavior.

| Static smell ID | E2 observation and exact citation | E3 consequence requiring later proof |
|---|---|---|
| HIP-001 | Unwritten tail copied for k>nb; raw pipeline consumes k entries. C11. | Stale allocation contents may be consumed as indices/values; bf_knn masks tails and index wrappers clamp take. |
| HIP-002 | No span/transfer bound checks, product overflow guards or narrowing guards. C13-C14. | Short spans can expose out-of-bounds host/device accesses; large matrices can truncate or leave dots unfinalized. |
| HIP-003 | Reinitialize overwrites handle fields without releasing prior resources; no locks/device reselection. C05. | Repeated lifecycle, concurrent calls and changed current devices need independent resource/race probes. |
| HIP-004 | Ignored BLAS-stream setup, memory-info and void synchronize status; no direct launch-status check. C04/C15. | Failed stream association can break ordering; errors may be collapsed into TransferFailed/busy or lost. |
| HIP-005 | FP32 implementation with hardcoded precision flags; only device_index config consumed. C09. | Capability consumers can promise a precision route absent from this implementation. |
| HIP-006 | Header claims one block/query, one thread/output and k<=1024; actual thread/query insertion has no cap. distance_kernels.hpp:34-36; cosine_fp32.hip:61-104,134-139. | Advertised limits/performance need a clarified contract and real compile/device probes. |
| HIP-007 | Ordinary float comparisons; HIP NaN L2 branch differs from CUDA; metric switch lacks default/UnsupportedMetric. C16; GpuBackend.hpp:21. | No finite/NaN/Inf or invalid-enum output policy can be inferred under fast-math. |
| HIP-008 | Package-not-found returns but parent still enables HIP wiring. C03. HIP has no explicit HIP_STANDARD unlike CUDA's standard pin: hip/CMakeLists.txt:21-46; cuda/CMakeLists.txt:21-25; root CMakeLists.txt:14-15. | Missing-SDK configuration and HIP language-standard selection need a genuine toolchain check, not a fabricated compile result. |
| HIP-009 | CI continue-on-error, tests OFF; existing selection assertions are partial and use elips CPU truth. C18. Test selector uses Auto and can choose devices.front when preferred HIP absent: HipBackendTest.cpp:26-34; GpuDeviceManager.cpp:133-139. | No independent hardware contract or assurance that every test uses HIP; mixed-backend/no-AMD case needs later adversarial coverage. |

E0 availability only: exact `uname -sm`, `sysctl -n machdep.cpu.brand_string` and `zsh -c`
tool lookup argv/output appear in `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a9-hip/host-inventory.json`.
Docker is on PATH; hipcc is absent from PATH and the checked locations. No SDK installation, container build,
guessed-stub compile, GPU execution, test mutation or FAISS write was performed.
The script's historical development-compile comment (`compile_hip.sh:16-19`) is E2 documentation,
not E1 evidence. This report awaits separate claim audit; all hardware semantics remain NOT EXECUTED.
