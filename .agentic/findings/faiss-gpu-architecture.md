---
agent: f7-gpu
phase: 2
status: needs-verify
source_root: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss
source_revision: f777f7d82d30a444febaa29654296738d85b3f7a
gpu_status: REVIEWED_NOT_EXECUTED
compilation_status: NOT_EXECUTED
claims:
  - claim: G01 resources separate index algorithms from device memory, streams, BLAS and optional RAFT handles; providers return shared ownership.
    evidence_level: E2
    evidence: 'faiss/gpu/GpuResources.h:200,207,240,291; faiss/gpu/StandardGpuResources.h:196; faiss/gpu/GpuIndex.h:58'
  - claim: G02 StandardGpuResources lazily creates per-device compute, copy and two alternate streams, BLAS handles and a temporary stack, with 256 MiB default pinned host memory.
    evidence_level: E2
    evidence: 'faiss/gpu/StandardGpuResources.cpp:46,49,337,404,414,420,431,449'
  - claim: G03 temporary allocation rounds to 256 bytes, spills to device allocation when exhausted, and reuses stack ranges only after cross-stream ordering; frees must be LIFO.
    evidence_level: E2
    evidence: 'faiss/gpu/StandardGpuResources.cpp:519,526; faiss/gpu/utils/StackDeviceMemory.cpp:80,99,131'
  - claim: G04 reservations release memory through their resource owner, and resource destruction asserts that no allocations remain before destroying owned streams.
    evidence_level: E2
    evidence: 'faiss/gpu/GpuResources.cpp:141,152; faiss/gpu/StandardGpuResources.cpp:110,130,137'
  - claim: G05 GpuIndex stages inputs and outputs to its configured device, pages large host queries, and brackets work with a device guard that restores the previous device.
    evidence_level: E2
    evidence: 'faiss/gpu/GpuIndex.cu:382,395,414,582; faiss/gpu/utils/DeviceUtils.cu:414'
  - claim: G06 IVF composes a coarse quantizer with device inverted lists rather than inheriting the full CPU IndexIVF implementation; external coarse quantizers are borrowed by default.
    evidence_level: E2
    evidence: 'faiss/gpu/GpuIndexIVF.h:43,58; faiss/gpu/GpuIndexIVF.cu:84,92,107,116'
  - claim: G07 CPU/GPU clones cover Flat, IVF Flat, IVF SQ and IVF PQ, with binary Flat and cuVS CAGRA paths; multi-GPU cloning selects replicas or owning shards.
    evidence_level: E2
    evidence: 'faiss/gpu/GpuCloner.cpp:140,187,210,241,420,443,534,557'
  - claim: G08 Flat L2 uses tiled GEMM and norms, fuses centroid norms with selection, then adds query norms and clamps negative roundoff; IP selects the largest dot products.
    evidence_level: E2
    evidence: 'faiss/gpu/impl/Distance.cu:172,190,286,302,356,381; faiss/gpu/impl/DistanceUtils.cuh:389'
  - claim: G09 WarpSelect keeps per-thread and warp queues in registers; BlockSelect merges warp queues through shared memory and requires collective participation.
    evidence_level: E2
    evidence: 'faiss/gpu/utils/Select.cuh:171,445,476,494,527,543; faiss/gpu/utils/BlockSelectKernel.cuh:29,49'
  - claim: G10 IVF supports CPU, pair-only, signed 32-bit and 64-bit ID storage; interleaving groups same-dimension values across vectors, and scan selection switches to 64-bit offsets for large candidate spans.
    evidence_level: E2
    evidence: 'faiss/gpu/GpuIndicesOptions.h:14; faiss/gpu/impl/IVFFlat.cu:309; faiss/gpu/impl/IVFFlatScan.cu:351'
  - claim: G11 residual PQ add computes coarse residuals and subquantizer assignments; optional precomputed L2 terms separate index-dependent and query-dependent work.
    evidence_level: E2
    evidence: 'faiss/gpu/impl/IVFBase.cu:657,684; faiss/gpu/impl/IVFPQ.cu:129,179,450,631,687'
  - claim: G12 native k and nprobe limits are 1024 or 2048 by SDK/backend build; cuVS validation permits 16384; PQ checks bit widths, divisibility and actual device shared-memory demand.
    evidence_level: E2
    evidence: 'faiss/gpu/impl/IndexUtils.cu:21; faiss/gpu/utils/DeviceDefs.cuh:39,62; faiss/gpu/GpuIndexIVFPQ.cu:544'
  - claim: G13 Flat rejects explicit IDs; GPU IVF rejects nonzero max_codes and range search, while native Flat receives a selector but does not forward it to bfKnnOnDevice.
    evidence_level: E2
    evidence: 'faiss/gpu/GpuIndexFlat.cu:204,227; faiss/gpu/impl/FlatIndex.cu:120,137,163; faiss/gpu/GpuIndexIVF.cu:365,492'
  - claim: G14 allocation failures throw descriptive exceptions; CUDA_VERIFY asserts runtime success and CUDA_TEST_ERROR checks the last error or synchronizes in its debug mode.
    evidence_level: E2
    evidence: 'faiss/gpu/StandardGpuResources.cpp:549,557; faiss/gpu/utils/DeviceUtils.h:154,167'
  - claim: G15 Flat half storage and PQ half LUTs are distinct choices; GEMM accumulates in float32, and initialization restricts reduced-precision reduction because of precision loss.
    evidence_level: E2
    evidence: 'faiss/gpu/GpuClonerOptions.h:25; faiss/gpu/utils/MatrixMult-inl.cuh:123,147; faiss/gpu/StandardGpuResources.cpp:437; faiss/gpu/impl/IVFPQ.cu:675'
  - claim: G16 cuVS is opt-in because it changes numerical implementation; adapters use RAFT/RMM and 64-bit IVF IDs, and cuVS PQ/SQ convert selectors to bitsets with bounded deterministic selection options.
    evidence_level: E2
    evidence: 'faiss/gpu/GpuIndex.h:42; faiss/gpu/GpuIndex.cu:47; faiss/gpu/StandardGpuResources.cpp:478,549; faiss/gpu/impl/CuvsIVFPQ.cu:78,388,407; faiss/gpu/impl/CuvsIVFSQ.cu:189'
  - claim: G17 ROCm is a HIP/hipBLAS build of the GPU sources with wave-size branches; its configure-time hipify script writes into the reference source tree.
    evidence_level: E2
    evidence: 'CMakeLists.txt:109; faiss/gpu/hipify.sh:20,47,57; faiss/gpu/utils/DeviceDefs.cuh:21; faiss/gpu/StandardGpuResources.cpp:388; faiss/gpu/utils/MatrixMult-inl.cuh:85'
  - claim: G18 Metal has its own resources and Index-derived hierarchy, one default Metal device/queue and shared-storage buffers; deallocBuffer is a no-op justified by an ARC comment, while CMake explicitly applies ARC only to BinaryFlat.
    evidence_level: E2
    evidence: 'faiss/gpu_metal/MetalResources.mm:14,26,41; faiss/gpu_metal/MetalIndex.h:37; faiss/gpu_metal/CMakeLists.txt:28'
  - claim: G19 Metal clones floating Flat, IVF Flat and IVF PQ on device zero and has a separate binary Flat implementation; Metal IVF trains and encodes through a CPU mirror before uploading buffers.
    evidence_level: E2
    evidence: 'faiss/gpu_metal/MetalCloner.mm:30,36,41,76; faiss/gpu_metal/MetalIndexBinaryFlat.h:24; faiss/gpu_metal/MetalIndexIVFFlat.mm:590,612; faiss/gpu_metal/MetalIndexIVFPQ.mm:235,277'
  - claim: G20 Metal Flat materializes a full distance matrix and uses bitonic top-k variants; Metal IVF uses coarse assignment, list scanning and merge, and PQ also has a precomputed running-top-k path.
    evidence_level: E2
    evidence: 'faiss/gpu_metal/MetalFlatKernels.mm:45,56; faiss/gpu_metal/MetalKernels.mm:27,222; faiss/gpu_metal/MetalDistance.mm:273,340,605,640; faiss/gpu_metal/MetalDistance.metal:1715'
  - claim: G21 Metal Flat advertises k up to 2048; IVF Flat scan guards d up to 512 and candidate envelopes; PQ requires 8-bit codes, M up to 64 and divisible d, with precomputed dispatch additionally limiting k to 512 and d/M to 256.
    evidence_level: E2
    evidence: 'faiss/gpu_metal/MetalKernels.h:30; faiss/gpu_metal/MetalIndexIVFFlat.mm:300; faiss/gpu_metal/MetalIndexIVFPQ.mm:45,475; faiss/gpu_metal/MetalDistance.mm:573'
  - claim: G22 Metal IVF Flat can log or prohibit CPU fallback; PQ routes unsupported parameters, unavailable buffers and unsuccessful GPU paths to its CPU mirror.
    evidence_level: E2
    evidence: 'faiss/gpu_metal/MetalIndexIVFFlat.mm:108,120,747; faiss/gpu_metal/MetalIndexIVFPQ.mm:357,377,423,588'
  - claim: G23 Metal completion/error behavior differs by family; IVF and BinaryFlat check completed status, but Flat returns true after waiting without that check; IVF float comparisons use a 1e-6 tie window.
    evidence_level: E2
    evidence: 'faiss/gpu_metal/MetalDistance.mm:677; faiss/gpu_metal/MetalIndexBinaryFlat.mm:212; faiss/gpu_metal/MetalFlatKernels.mm:62; faiss/gpu_metal/MetalDistance.metal:437'
  - claim: G24 concurrent calls sharing mutable resource stacks or Metal index scratch require external serialization or separate instances; pipeline-cache locking alone does not establish index thread safety.
    evidence_level: E3
    evidence: 'Inference from faiss/gpu/StandardGpuResources.h:135; faiss/gpu/utils/StackDeviceMemory.cpp:80,131; faiss/gpu_metal/MetalIndexIVFPQ.h:78; faiss/gpu_metal/MetalIndexIVFFlat.h:144; faiss/gpu_metal/MetalKernels.mm:513'
---

Summary:
- E2 source map of actual FAISS HEAD, including tracked Metal, CUDA, cuVS and ROCm paths.
- GPU architecture keeps index metadata separate from backend resource ownership and resident storage.
- Native distance search combines tiled matrix multiplication with bounded register/shared-memory selection.
- IVF limits work to coarse-selected lists; PQ trades decoded vectors for codebook lookup sums.
- CPU/GPU cloning preserves explicit index-family and ownership boundaries; replicas and shards differ.
- Precision, limits, selector handling, CPU stages and fallback policy vary by implementation.
- Metal is a separate design with CPU IVF mirrors, reusable shared buffers and path-specific envelopes.
- E3 concurrency requirements are inferred from mutable state, not hardware race evidence.
- CUDA/ROCm/cuVS/Metal reference compilation and execution NOT EXECUTED; no E1 or GPU correctness claim.
- Needs independent claim review; grants no phase gate, parity status, scope reduction or T3 disposition.

All source citations resolve under `source_root`. Administrative source inventory and preservation hashes are in
`/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f7-gpu/source-snapshot.json`.
The Phase1 elips synthesis and GPU report headers supplied comparison context only. This report describes
FAISS reference design, including implementation boundaries; it does not assert elips code parity.

The public floating API consumes row-major batches and returns float distances with signed `idx_t` labels.
`GpuIndex` owns shared resources and index metadata (`d`, `ntotal`, metric, training state); implementations
own their vector/code buffers. Search stages or borrows device addresses before calling `searchImpl_`,
then copies outputs when necessary. Large host inputs are paged; outputs still require `n*k` device space.
Pinned memory is divided into two staging halves to overlap copies and computation (G01–G05).

| Types | Resident data and control flow | Purpose / WHY |
|---|---|---|
| `GpuIndexFlat`, `FlatIndex` | FP32/FP16 vectors and cached norms; distance tiles → select → tile merge | Exhaustive candidate evaluation; GEMM reuses vector data and fusion reduces distance-matrix traffic (G08, G15). |
| `GpuIndexIVF`, `IVFBase` | Coarse quantizer plus list data, lengths, pointers and optional IDs | Restrict search to nprobe cells while keeping quantizer ownership explicit; CPU IVF members cannot all map directly to GPU (G06, G10). |
| `GpuIndexIVFFlat`, `IVFFlat` | Original vectors in contiguous or interleaved lists | Scan only selected lists; same-dimension interleaving aligns neighboring lanes with neighboring values (G10; E3 coalescing rationale). |
| `GpuIndexIVFScalarQuantizer` | Scalar codes decoded by the shared IVFFlat scanner, optionally residual | Reduce storage/bandwidth while retaining the scanner metric accumulation (`faiss/gpu/GpuIndexIVFScalarQuantizer.h:130`; `faiss/gpu/impl/IVFFlatScan.cu:54`). |
| `GpuIndexIVFPQ`, `IVFPQ` | Coarse residual PQ codes, codebooks and optional precomputed tables | Evaluate encoded vectors by table sums rather than reconstructing every vector (G11). |
| `GpuIndexBinaryFlat` | Packed bytes; Hamming distances and signed labels | Separate integer distance/storage contract; bit dimension must divide by eight (`faiss/gpu/GpuIndexBinaryFlat.cu:30`). |
| `GpuIndexCagra`, binary CAGRA | cuVS graph and attached dataset | Graph search/build is a distinct implementation; graph-only import lacks searchable vectors. Supplied dataset storage is borrowed through queued work (`faiss/gpu/GpuIndexCagra.h:334`; `faiss/gpu/GpuIndexBinaryCagra.h:73`). |

Resource allocation has two lifetimes: persistent index storage and temporary per-call scratch. Stack
allocation avoids repeated runtime allocation, but its reuse depends on reverse-order release and stream
events. Crossing streams waits on the preceding user of the same memory range; changing the default
stream also orders new work after old work. Reservations release through the resource, and resources
assert outstanding-allocation cleanup before destruction. Default temp budgets are 512 MiB for <=4 GiB
devices, 1 GiB for <=8 GiB, otherwise at most 1.5 GiB (`faiss/gpu/StandardGpuResources.cpp:52,55,58,254`).
Tile sizing instead targets device-size-dependent GEMM efficiency and deliberately ignores user scratch
availability, so a small configured stack can spill without changing the chosen tiles (G03, G08).

For squared L2, `||q-x||² = ||q||² + ||x||² - 2q·x`. Query norms are constant across candidates, so selection
can precede their addition. Native search fuses centroid norms with min-selection and adds query norms
only to retained results; inner product uses max-selection. Two alternate streams and two tile buffers
overlap work, then the caller stream waits for both. Warp queues admit candidates better than their current
threshold, sort full thread queues and merge them into already sorted warp queues; BlockSelect performs
the final shared-memory merge. Whole-warp participation and power-of-two queue sizes are invariants,
including explicit remainder handling before the collective reduction (G08–G09).

IVF noninterleaved scanning decodes dimensions, reduces distances within a warp, selects in chunks and
selects the combined outputs again (`faiss/gpu/impl/IVFFlatScan.cu:54,298`). PQ add assigns coarse cells, computes
`x-c`, and finds each subvector code. PQ search can use per-query lookup tables or the decomposition
`||q-(c+p)||² = ||q-c||² + (||p||²+2c·p) - 2q·p`: term two is index-dependent and term three query-dependent.
Precomputation exchanges persistent table memory for avoiding repeated per-probe calculations; half
LUTs reduce table bytes but change represented distances (G11, G15). Native residual PQ training itself
has host residual arrays and a GPU assignment index for accelerating PQ clustering (`faiss/gpu/GpuIndexIVFPQ.cu:305,319`).

Limits are path contracts. Native `d` must be positive; GPU IVF verifies matching quantizer dimensions,
training state, nlist and device residency (`GpuIndex.cu:71`; `faiss/gpu/GpuIndexIVF.cu:116`). k/nprobe use G12 limits.
Native noninterleaved PQ accepts M in `{1,2,3,4,8,12,16,20,24,28,32,40,48,56,64,96}`
(`faiss/gpu/impl/IVFPQ.cu:80`); interleaved native PQ accepts 4/5/6/8-bit codes, while cuVS permits 4..8 with `M*bits`
divisible by eight. Native PQ requires `d%M==0` and `sizeof(LUT element)*M*2^bits` bytes within actual
shared memory. CPU import also requires residual encoding and no polysemous filter (`faiss/gpu/GpuIndexIVFPQ.cu:123`).
These checks justify fp16 for some large tables; they supply no measured accuracy bound (G12, G15).

`INDICES_CPU` maps returned list/offset pairs on the host; `INDICES_IVF` exposes those pairs without IDs.
32-bit storage widens outputs to `idx_t`; CPU import asserts its IDs fit the upper signed-int bound
(`faiss/gpu/impl/IVFBase.cu:408`). Selectors and ties need implementation-specific audit: native Flat forwards `sel` to
`FlatIndex`, which does not forward it to distance search; cuVS PQ/SQ build selector bitsets. Native IVF
deterministic ties are documented only for interleaved Flat/SQ k<=1024; cuVS PQ/SQ use stable selection
only for k/nprobe<=256 (`faiss/gpu/GpuIndexIVF.h:36`; G13, G16). IVF may reject invalid list assignments yet increments
`ntotal` by attempted additions, so ntotal need not equal resident valid codes (`faiss/gpu/GpuIndexIVF.cu:293`).
Default `Index::remove_ids` throws (`faiss/Index.cpp:67`); GPU IVF range search is explicitly unimplemented.

Cloning builds index-specific objects and transfers metadata/training data/vectors or codes through
`copyFrom`/`copyTo`. Unknown GPU families throw; IDMap/PreTransform use the CPU cloner to preserve wrapper
structure. The coarse CPU fallback is explicit and defaults off. Replicas retain complete copies; IVF
shards partition by ID range/modulo or list range, and Flat shards use consecutive local ID offsets.
Both wrappers own their child indexes; common-quantizer sharding has separate owned coarse state
(`faiss/gpu/GpuCloner.cpp:248,290,420`; G07). These distinctions separate query parallelism from capacity partitioning.

cuVS dispatch is explicit and also gated by device properties (`GpuIndex.cu:47`). Its adapters replace
native kernels/training with library implementations, use RAFT stream-bound handles and RMM allocation,
and require 64-bit IVF IDs. Half storage and float32 accumulation are separate contracts: Native GEMM
uses float32 accumulation and, for half input on CUDA>=11, pedantic float32 compute. Initialization's
comment explains why automatically reducing FP32 input precision was unacceptable (G15–G16).
ROCm builds HIP sources linked to hipBLAS with compile/runtime wave32/64 branches. Configuring it
invokes a source-mutating hipify script, so no reference configure/build was attempted (G17).

Metal resources are separate from `GpuResources`; the floating cloner accepts device zero. Shared
storage gives CPU/GPU access to Apple Silicon buffers. Resource comments describe ARC ownership but
`deallocBuffer` does nothing; only BinaryFlat has an explicit ARC compile property in the target. This
source inconsistency requires a later lifetime audit and establishes no executed leak result (G18–G19).
Metal IVF owns a CPU index mirror for training, encoding, parameter semantics and fallback, plus GPU
codes/IDs/offsets/lengths and reusable search scratch. Buffer growth commits a replacement only after
successful allocation (`faiss/gpu_metal/MetalIndexIVFPQ.mm:137`). BinaryFlat has checked byte arithmetic and maxBufferLength
guards (`faiss/gpu_metal/MetalIndexBinaryFlat.mm:30,43`); equivalent guards must be assessed per other path.

Metal Flat computes the whole float distance matrix, then dispatches one 256-thread top-k group per
query with a size variant chosen from 32..2048. IVF Flat uses GPU coarse/full-search or CPU coarse
assignment followed by scan/merge; its guarded scan envelope includes d<=512, interleaved d%4==0 and
candidate retention bounds. PQ normally computes coarse assignments on CPU, then scans GPU codebook
tables. Legacy half LUT scans convert each half entry to float for accumulation (`faiss/gpu_metal/MetalDistance.metal:1426,1495`).
Precomputed PQ stages index/query terms in threadgroup memory and maintains segmented running
top-k with grouped ping-pong merges; its k<=512 envelope differs from the public 2048 limit (G20–G21).
Legacy PQ LUT/scan paths reject cases exceeding their retained-candidate envelope
(`faiss/gpu_metal/MetalDistance.mm:397`); that guard explains fallback without establishing runtime correctness.

Metal PQ's unsupported selector/budget/polysemous parameters use the CPU mirror to retain the intended
CPU behavior. IVF Flat fallback is configurable and logged by default; disallowing it throws the reason.
Flat and binary paths differ further: Flat throws pre-dispatch failures but its helper returns success
after waiting without checking command status; IVF and BinaryFlat check completed status. Flat empty
search sets labels only (`faiss/gpu_metal/MetalIndexFlat.mm:100`), and IVF floating comparison uses a 1e-6 tie window.
These are source facts requiring adversarial tests, not correctness or parity guarantees (G22–G23).

Concurrency inference (E3): CUDA resource maps/stack heads and Metal per-index search buffers are mutable.
Sharing their instances across overlapping host calls needs caller serialization or independent instances.
The Metal pipeline-cache mutex protects creation of per-device kernel objects, not those index buffers.
Device guards restore host device context and stream events order device work; neither supplies a host
mutex for resource/index mutation (G24). CAGRA attached datasets retain an additional caller lifetime
obligation through queued work, even though copying the CPU import completes before return.

No FAISS GPU operation or compiler was run. No FAISS code is copied into elips here; FAISS source is
copyright Meta Platforms, Inc. and affiliates under its root MIT LICENSE. Future literal adaptations
must preserve attribution and the license; this report is an architecture reference only.
