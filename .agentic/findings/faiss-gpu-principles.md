---
agent: f8-gpu-principles
phase: 2
status: needs-verify
source_root: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss
source_revision: f777f7d82d30a444febaa29654296738d85b3f7a
gpu_status: REVIEWED_NOT_EXECUTED
compilation_status: NOT_EXECUTED
claims:
  - claim: "P01: Native temporary storage is per device, capped by device memory and user request, aligned to 256 bytes, and spills to separately tracked device allocations when the stack cannot fit a request."
    evidence_level: E2
    evidence: "faiss/gpu/StandardGpuResources.cpp:180-206,448-455,518-545; faiss/gpu/StandardGpuResources.h:55-64"
  - claim: "P02: Stack release must be LIFO; reusing a range on another stream waits for its previous user, and changing the default stream orders the new stream after the old one."
    evidence_level: E2
    evidence: "faiss/gpu/utils/StackDeviceMemory.cpp:86-101,131-148; faiss/gpu/StandardGpuResources.cpp:254-282; faiss/gpu/StandardGpuResources.h:70-74"
  - claim: "P03: Native distance tiles deliberately ignore available scratch, target device-size-dependent usage, prefer 512 query rows or 1024 for d<=32, and double-buffer work on alternate streams."
    evidence_level: E2
    evidence: "faiss/gpu/impl/DistanceUtils.cuh:389-430; faiss/gpu/impl/Distance.cu:207-238,397-401"
  - claim: "P04: Native L2 fuses centroid-norm addition with min-selection to reduce matrix traffic; query norms are added afterward with a nonnegative clamp, while IP uses max-selection."
    evidence_level: E2
    evidence: "faiss/gpu/impl/Distance.cu:286-305,320-352,355-394"
  - claim: "P05: WarpSelect declares thread/warp queue arrays consumed by register sort/merge helpers with a current admission threshold; BlockSelect declares shared queues, and whole-warp participation and remainder handling are explicit invariants."
    evidence_level: E2
    evidence: "faiss/gpu/utils/Select.cuh:325-335,447-460,477-541,544-548,590-592; faiss/gpu/utils/BlockSelectKernel.cuh:29-64"
  - claim: "P06: Native k and nprobe validation share the selection ceiling: CUDA<=9.0 uses 1024, newer CUDA and ROCm use 2048, and cuVS validation uses 16384; the CUDA comment attributes the larger ceiling to improved register allocation."
    evidence_level: E2
    evidence: "faiss/gpu/impl/IndexUtils.cu:18-41; faiss/gpu/utils/DeviceDefs.cuh:39,61-67; faiss/gpu/impl/IVFPQ.cu:499-527"
  - claim: "P07: Flat FP16 storage converts database and queries; coarse-quantizer precision and PQ half lookup tables are separate choices. GEMM accumulates in FP32, with CUDA-specific precision restrictions and a documented half-input compatibility workaround."
    evidence_level: E2
    evidence: "faiss/gpu/impl/FlatIndex.cu:123-126,240-258; faiss/gpu/GpuClonerOptions.h:21-28; faiss/gpu/GpuCloner.cpp:143,223-224; faiss/gpu/utils/MatrixMult-inl.cuh:85-112,115-148; faiss/gpu/StandardGpuResources.cpp:436-442"
  - claim: "P08: Native PQ validates shared LUT demand as sizeof(entry)*M*2^bits against the device's per-block capacity; precomputed scanning separates reusable index terms from per-query terms, with optional half conversion."
    evidence_level: E2
    evidence: "faiss/gpu/GpuIndexIVFPQ.cu:594-617; faiss/gpu/impl/IVFPQ.cu:631-692; faiss/gpu_metal/MetalDistance.metal:1715-1727"
  - claim: "P09: Native search guards/restores the selected device, gives implementations device-resident pointers, and pages host queries with two pinned staging halves and completion events; output n*k storage is still assumed to fit."
    evidence_level: E2
    evidence: "faiss/gpu/GpuIndex.cu:382-417,593-600,647-686,773-776; faiss/gpu/utils/DeviceUtils.cu:414-432"
  - claim: "P10: Multi-GPU cloning constructs owning replicas or shards; replicas partition queries, shards partition stored Flat vectors and merge each shard's n*k results, and a common IVF quantizer is optional."
    evidence_level: E2
    evidence: "faiss/gpu/GpuCloner.cpp:409-438,453-461; faiss/gpu/GpuClonerOptions.h:55-66; faiss/IndexReplicas.cpp:161-171; faiss/IndexShards.cpp:218-219,238-273"
  - claim: "P11: ThreadedIndex explicitly says its own interface is not thread safe and that managed child indexes must be touched through their managing thread or runOnIndex."
    evidence_level: E2
    evidence: "faiss/impl/ThreadedIndex.h:18-42"
  - claim: "P12: GpuIndex retains shared resources, but temporary reservations retain a raw resource pointer and release through it; internally constructed IVF coarse quantizers set own_fields, and resource destruction asserts all allocation records are gone before stream cleanup."
    evidence_level: E2
    evidence: "faiss/gpu/GpuIndex.h:280; faiss/gpu/GpuResources.h:171-195; faiss/gpu/GpuResources.cpp:141-155; faiss/gpu/GpuIndexIVF.cu:92-108; faiss/gpu/StandardGpuResources.cpp:110-141"
  - claim: "P13: Native allocation failures throw with allocation/error context; runtime/free contracts use assertions, while CUDA_TEST_ERROR normally checks the last error and only its debug option synchronizes the device."
    evidence_level: E2
    evidence: "faiss/gpu/StandardGpuResources.cpp:557-576,627-658; faiss/gpu/utils/DeviceUtils.h:153-176"
  - claim: "P14: cuVS is an explicit numerical-implementation choice, not a build-dependent default; its allocation path uses per-device RMM resources and records the allocating resource for later deallocation."
    evidence_level: E2
    evidence: "faiss/gpu/GpuIndex.h:41-45; faiss/gpu/GpuIndex.cu:47-53; faiss/gpu/StandardGpuResources.cpp:547-554,649-650"
  - claim: "P15: ROCm has wave-size branches and FP32 hipBLAS accumulation; a separate per-device staging pool avoids a documented MI350X pageable-copy fault and deliberately survives process exit to avoid HIP shutdown destructor crashes."
    evidence_level: E2
    evidence: "faiss/gpu/utils/DeviceDefs.cuh:21-39; faiss/gpu/utils/MatrixMult-inl.cuh:85-112; faiss/gpu/utils/DeviceUtils.cu:159-167,225-235"
  - claim: "P16: Metal selects the system default device, supports clone device zero, allocates shared buffers for CPU/GPU access, caches per-device kernel objects under a mutex, and keeps lazily grown per-index scratch; Flat materializes a full FP32 distance matrix."
    evidence_level: E2
    evidence: "faiss/gpu_metal/MetalResources.mm:14-37; faiss/gpu_metal/MetalCloner.mm:29-39; faiss/gpu_metal/MetalKernels.mm:513-521; faiss/gpu_metal/MetalIndexIVFPQ.h:78-102; faiss/gpu_metal/MetalIndexIVFPQ.mm:137-152; faiss/gpu_metal/MetalIndexIVFFlat.h:144-157; faiss/gpu_metal/MetalFlatKernels.mm:45-60"
  - claim: "P17: Metal distance kernels reuse 32x16 query/vector tiles with four accumulators per thread; precomputed PQ combines index/query terms in threadgroup memory and merges per-list top-k in bounded ping-pong groups, with k<=512, M<=64 and d/M<=256 host guards."
    evidence_level: E2
    evidence: "faiss/gpu_metal/MetalDistance.metal:26-65,1715-1731; faiss/gpu_metal/MetalDistance.mm:500-503,573-580,605-651"
  - claim: "P18: Metal PQ preserves CPU semantics through fallback for unsupported selectors/budgets/filters, absent storage, failed growth or unsuccessful GPU paths; completion checks and ARC ownership comments differ across Metal families."
    evidence_level: E2
    evidence: "faiss/gpu_metal/MetalIndexIVFPQ.mm:356-385,423-431,587-589; faiss/gpu_metal/MetalFlatKernels.mm:62-66; faiss/gpu_metal/MetalDistance.mm:677-678; faiss/gpu_metal/MetalResources.mm:40-45; faiss/gpu_metal/CMakeLists.txt:28-31"
  - claim: "P19: Concurrent calls sharing native resource maps/stacks or Metal index scratch require a separate serialization/lifetime argument; a cache mutex and shared ownership alone do not establish index thread safety."
    evidence_level: E3
    evidence: "Inference from faiss/gpu/StandardGpuResources.h:136-157; faiss/gpu/utils/StackDeviceMemory.cpp:122-148; faiss/gpu_metal/MetalIndexIVFPQ.h:78-102; faiss/gpu_metal/MetalKernels.mm:513-521; reservation owner lifetime from faiss/gpu/GpuResources.h:191 and GpuResources.cpp:152-155"
  - claim: "P20: The tile usage target is not a strict scratch-byte ceiling: two FP32 distance tiles alone occupy approximately B for FP32 inputs or 2B for half inputs at full chosen tile sizes, plus intermediate selection/norm buffers."
    evidence_level: E3
    evidence: "Math from faiss/gpu/impl/DistanceUtils.cuh:406-430 and faiss/gpu/impl/Distance.cu:207-233: C≈B/(2*E*preferredRows), two distance buffers=8*R*C bytes, with R=preferredRows and E=input element bytes"
  - claim: "P21: Metal Flat variants for k<=1024 retain only four candidates per thread; partition-top-k math implies strict candidate loss is possible for k>4 when more than four global winners belong to one thread's stride."
    evidence_level: E3
    evidence: "faiss/gpu_metal/MetalDistance.metal:150-188,237-242; faiss/gpu_metal/MetalKernels.mm:40-45,222-231; exact non-executed construction and proof below"
---

Summary:
- Source-backed principles for temporary storage, ordered reuse, tiling, selection, precision and cloning.
- Native CUDA/ROCm resources and Metal resources implement different memory and scheduling designs.
- WHY comes from cited implementation comments or explicitly labeled algebra/inference.
- Limits express implementation/resource envelopes; accepting a parameter is not correctness evidence.
- Reduced storage precision does not imply reduced accumulation precision or numerical equivalence.
- Reference weaknesses include output paging limits, path-specific error/ownership contracts and candidate loss.
- CUDA/ROCm/cuVS/Metal compilation and execution NOT EXECUTED; no E1 or GPU correctness claim.
- Requires independent claim audit; no elips parity, Phase3 gap disposition or T3 approval.

All citations resolve under `source_root`. Common principles below name a goal and its cost;
the backend-specific implementation and numerical contract must be established separately.

| Principle | Source/comment or mathematical WHY | Tradeoff / boundary |
|---|---|---|
| Separate persistent storage and scratch (P01) | Reusing the temporary stack replaces per-use malloc/free; 256-byte rounding explicitly reduces transaction overhead. | Reservation consumes device capacity; overflow allocates elsewhere. Zero pool size disables reservation, not scratch demand. |
| Order reuse by its last user (P02) | A host free can precede completion of queued device work; reuse on a different stream waits for the prior stream. | LIFO constrains temporary lifetimes; more streams require explicit dependencies. Ordering on return does not mean CPU completion. |
| Tile and double-buffer (P03, P20) | The comment balances sufficiently large GEMM with efficiency lost when one GEMM is too large; alternate streams overlap tiles. | Small configured pools can spill; dimensional heuristics are comments/code, not measurements on this host. |
| Fuse matrix traffic and defer constants (P04) | `||q-x||²=||q||²+||x||²-2q·x`; query norm is constant across candidates. Source says fusion needs only GEMM-write plus selector-read passes. | Norm-dot cancellation remains possible (E3 algebra); clamping negative results cannot recover lost significance. |
| Keep only competitive candidates (P05) | Thresholded register queues sort/merge when full; block-wide shared queues combine warp results. | Queue sizes increase register/shared storage; collectives require all lanes. Special k=1 reductions have a separate implementation. |
| Make limits explicit (P06, P08) | Register-allocation comments explain 1024/2048 selection builds; nprobe coarse search itself requests nprobe selected centroids. LUT bytes are checked against actual device capacity. | k and nprobe maxima are backend/build-specific; there is no universal GPU limit or automatic CPU semantic equivalence. |
| Distinguish precision choices (P07, P08) | E3 byte math: FP16 vector/LUT storage uses half the FP32 bytes. FP32 accumulation and restricted tensor-core math address different errors. | Input/LUT conversion changes represented values; half LUTs may enable larger M without preserving FP32 rankings. Native IVFFlat storage ignores the cloner half flag. |
| Hoist reusable PQ terms (P08, P17) | Source decomposition: `||q-(c+p)||²=||q-c||²+(||p||²+2c·p)-2q·p`; middle term is index-only, last term query-only. | Persistent `nlist*M*2^bits` table entries trade capacity for avoided repeated computation; direct tables and precomputed terms have distinct rounding. |
| Stage only when needed (P09) | Device-resident kernel contract isolates pointer-location handling; pinned halves/event waits overlap CPU copy, device copy and compute. | Native output allocations still require `n*k*(4+8)` bytes (E3 size math), despite paged input. |
| Choose replicas versus shards (P10, P11) | Replicas distribute query rows; shards distribute database rows and merge each shard's best k. | E3 math: replicas multiply database storage by device count; shards add all-device query fanout and `devices*n*k` host intermediates. Shared IVF coarse quantization is a separate option. |
| Make owners and errors explicit (P12-P15, P18-P19) | RAII releases through the allocator; destruction checks ownership records; backend comments explain differing cleanup/error choices. | Raw reservation owners must outlive reservations (E3); assertion-based cleanup is not a recoverable-error guarantee; shutdown workarounds can retain process-lifetime memory. |

Metal does not inherit the native stack/stream architecture (P16-P18). Its shared-storage comment
explicitly favors CPU accessibility on unified memory and suggests private storage for large GPU-only data.
The Flat L2 shader accumulates squared coordinate differences, whereas native Flat uses norms/GEMM
(`MetalDistance.metal:57-65` versus P04). E3: equal real-number formulas permit different floating results.
Metal's 32x32 output tile reuses two 32x16 FP32 slabs: `2*32*16*4=4096` threadgroup bytes, plus four
per-thread accumulators (P17; E3 byte/count math). Flat nevertheless allocates `4*nq*nb` matrix bytes (P16).
Its selection variants advertise k through 2048 (`MetalKernels.h:209-211`), with different local retention sizes;
this public envelope alone is insufficient evidence that every candidate survives (P21).

Metal precomputed PQ avoids writing a per-(query,probe) LUT to device memory, according to the shader
comment. Its scan joins reusable tables in threadgroup memory; grouped merging keeps group candidates
bounded by 2048 through `groupSize=max(2,2048/k)` (P17). These limits belong to that path, rather than
the native CUDA/ROCm nprobe validator. Metal IVF comparisons also use a fixed `1e-6` tie window
(`MetalDistance.metal:438-449`); E3: that can reorder unequal close distances and needs its own oracle contract.

The P21 non-executed construction is `nq=1, d=1, q=0, nb=1025, k=5`, with database values
`x[0,256,512,768,1024]=[0,1,2,3,4]`, all other values `10`. Exact squared distances of the five strict
winners are `[0,1,4,9,16]`, versus `100` for every other candidate. The selector chooses the 32 variant
for k=5 (`MetalKernels.mm:40-45`); thread zero scans those five winners but retains only four (P21).
ID 1024 is absent from the shared candidate set, so the later bitonic sort cannot return the true strict
top five. This is an E3 source-plus-math counterexample, not an E0 Metal failure. General partition math:
retaining local top k suffices for global top k; retaining R<k cannot suffice under arbitrary winner placement.
The native tile pipeline keeps k per tile before its final merge (`Distance.cu:281-284,379-394`).

Reference weaknesses and review boundaries: native tile targeting ignores user scratch and, with half
inputs, the result buffers' FP32 byte size (P03/P20); input paging does not page output (P09). Metal Flat
waits but returns true without checking completion status, unlike the PQ helper (P18). `deallocBuffer`
relies on an ARC comment, while this CMake file explicitly enables ARC only for BinaryFlat; other build
flags/ownership behavior need separate review before asserting either correct cleanup or a leak (P18).
The native stack destructor itself retains a FIXME for outstanding suballocations
(`StackDeviceMemory.cpp:67-72`). No source-presence claim certifies error propagation or thread safety.

Source inventory hashes: `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f8-gpu-principles/source-snapshot.json`.
Method notes preserve two corrected exploratory missing-path errors in the same log directory.
Inputs included FAISS GPU/core/search/quantizer reports and elips GPU report headers for context;
their conclusions were not used as independent truth. No FAISS build, GPU run, benchmark, SDK install,
reference cache write, elips source/test edit or claim self-audit was performed.
