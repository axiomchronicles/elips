---
agent: phase2-synthesis-verifier
phase: 2
status: needs-verify
source_root: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss
source_commit: f777f7d82d30a444febaa29654296738d85b3f7a
verdict: ACCEPT_SCOPED_SOURCE_MAPS_AFTER_ROOT_CLARIFICATION
sample_seed: 2026111205
claims:
  - claim: "Nine reference reports contain 193 claims and 44 logged samples; every count, sampled claim text and seeded index matches, and each report meets ceil(20%). Both syntheses contain four claims; seed 2026111205 selects CPU claim 1 and GPU claim 4."
    evidence_level: E0
    evidence: "python3 /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/phase2-synthesis-verifier/audit_receipts.py; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/phase2-synthesis-verifier/nine-report-audit.json:1"
  - claim: "Sampled CPU synthesis claim 1 maps distinct Index, Clustering/ProductQuantizer, result-handler and object-IO interfaces."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:99; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.h:96; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ProductQuantizer.h:24; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ResultHandler.h:53; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/io.h:27"
  - claim: "Sampled GPU synthesis claim 4 maps a distinct Metal hierarchy, CPU IVF mirrors, shared buffers and family-specific completion/ownership paths."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu_metal/MetalIndex.h:37; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu_metal/MetalIndexIVFFlat.mm:590; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu_metal/MetalIndexIVFPQ.mm:235; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu_metal/MetalFlatKernels.mm:62; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu_metal/CMakeLists.txt:28"
  - claim: "Root corrected CPU claim 4 to concrete E2 worker confinement and per-thread DistanceComputer instances, removing a generic concurrency inference labeled E2."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/faiss-architecture.md:14; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ThreadedIndex.h:18; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/DistanceComputer.h:18"
  - claim: "Native scratch overflow/ordered reuse, distinct precision controls, explicit cuVS choice and allocator-specific deallocation support the GPU synthesis's stated boundaries."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu/StandardGpuResources.cpp:525; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu/utils/StackDeviceMemory.cpp:99; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu/GpuClonerOptions.h:21; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu/utils/MatrixMult-inl.cuh:147; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu/GpuIndex.h:41"
  - claim: "The retained Metal candidate-loss construction and native scratch-target byte calculation are source-plus-math inferences, without GPU execution evidence."
    evidence_level: E3
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu_metal/MetalDistance.metal:150; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu_metal/MetalKernels.mm:222; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu/impl/DistanceUtils.cuh:406; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu/impl/Distance.cu:207"
  - claim: "The synthesis retains limited CPU-oracle scope and reference arithmetic weaknesses; the reports distinguish installed-wheel execution from checked-source provenance."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/faiss-architecture.md:54; /Users/kuroyami/TuboxLabProject/ellips/.agentic/findings/faiss-quantizers.md:98; /Users/kuroyami/TuboxLabProject/ellips/.agentic/findings/faiss-search.md:92; /Users/kuroyami/TuboxLabProject/ellips/.agentic/findings/faiss-io.md:66"
---

Summary:
- ACCEPT the corrected CPU and unchanged GPU syntheses as scoped source maps.
- Seed 2026111205: CPU claim 1 and GPU claim 4, each 1/4 (25%); zero false sampled claims.
- One additional CPU evidence-label defect was corrected by the root author and independently reread.
- Nine reports: 193 claims, 44 samples (22.80%); all per-report counts/seeds/indices reconcile.
- Diagrams preserve index, wrapper, training, IO and distinct GPU backend boundaries.
- Arithmetic, scratch, candidate-loss, error and ownership weaknesses remain visible.
- GPU reference compilation/execution NOT EXECUTED; CPU observations apply only to their fixtures.
- This accepts understanding only: no parity, T3 disposition, correctness or phase-gate approval.
- Root review of this report and current CPU/Metal post-integration regression remain required.

Reviewed root revisions (SHA-256):

| Synthesis | Reviewed SHA-256 |
|---|---|
| `.agentic/faiss-architecture.md` | `8ab40d9bbdfe3dfc907512e5a3f48644031163570a9b47edf1eb460ed1cfc125` |
| `.agentic/faiss-gpu-architecture.md` | `68ac8d81c9c450a5d9a101d327c1909a32bffaea22324e96b0e53f302d8bd0fa` |

Initial CPU hash `54a68ef1d0afbcaeebdf3dbe0f6abbddefe786f65a68a24c5bc51bb98257926b`
was rejected for nonsampled claim 4's E2 labeling of general caller isolation. The final claim names
the actual ThreadedIndex and DistanceComputer contracts; prose lines 50–52 avoids universal thread
safety. The sampled claim 1 and the GPU document did not change. Initial/final receipts are retained
in `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/phase2-synthesis-verifier/`.

The E0 receipt check independently parsed current YAML claim entries and recomputed Python
`random.Random(seed).sample(range(1,n+1),ceil(n/5))` in each receipt's report order. It compared every
logged sample index and corresponding claim text. Source-review acceptance of the nine area reports
is the root's earlier audit in `claims.md`; this review does not replay all 44 behavioral/source checks.

| Report | Claims | Seed | Sample indices (1-based) | Fraction |
|---|---:|---:|---|---:|
| core | 21 | 2026111201 | 1,5,15,16,19 | 5/21 |
| GPU architecture | 24 | 2026111201 | 11,16,19,20,23 | 5/24 |
| test patterns | 11 | 2026111201 | 3,4,9 | 3/11 |
| indexes | 26 | 2026111202 | 1,10,13,17,22,26 | 6/26 |
| quantizers | 27 | 2026111202 | 2,3,10,17,18,24 | 6/27 |
| search | 23 | 2026111202 | 1,8,17,18,20 | 5/23 |
| training/factory | 24 | 2026111203 | 1,10,11,12,22 | 5/24 |
| IO | 16 | 2026111203 | 2,4,9,16 | 4/16 |
| GPU principles | 21 | 2026111204 | 7,8,13,14,20 | 5/21 |

Cold source review also checked diagram scope beyond the two sampled claims. CPU composition is
supported by distinct virtual interfaces; arrows express selected compositions rather than support
for every index/codec/backend combination. GPU cloning remains family-specific (`MetalCloner.mm:29–77`);
cuVS is explicitly chosen (`GpuIndex.h:41–45`), and native/Metal resources are separate designs.

Compact FP32 input and signed labels follow `Index.h:37–47,105–119` and `MetricType.h:52`.
Flat's L2/IP dispatch is `IndexFlat.cpp:39–45`; strict range comparisons and finite neutral scores
are `ResultHandler.h:684–687,766–774` and `ordered_key_value.h:46–55,69–78`. These describe concrete
routes rather than a universal tie/padding contract. IDMap's temporary `const_cast` selector mutation
(`IndexIDMap.cpp:172–216`) and borrowed sub-index ownership (`IndexIDMap.h:25–27`) remain relevant.
Object readers/writers and explicit model fields (`impl/io.h:27–45`, `index_write.cpp:186–200`,
`index_read.cpp:736–748`) support the IO node without transactional or hostile-input guarantees.

Native temporary allocation can spill (`StandardGpuResources.cpp:525–541`); LIFO release and stream
waits are explicit (`StackDeviceMemory.cpp:99–101,141–148`). The tile heuristic ignores available
scratch (`DistanceUtils.cuh:397–430`) and allocates two FP32 distance tiles plus selection buffers
(`Distance.cu:207–234`). E3 byte math gives approximately B or 2B for those two tiles at full chosen
FP32/half-input sizes; a target is not a hard total ceiling. Storage/coarse/PQ precision knobs and
FP32 GEMM accumulation remain distinct, including IVFFlat's ignored half-storage flag.

Metal IVF delegates training/encoding to CPU mirrors (`MetalIndexIVFFlat.mm:590–612`,
`MetalIndexIVFPQ.mm:235–247,277–282`). Flat waits then returns true without a status check
(`MetalFlatKernels.mm:62–66`), whereas IVF and BinaryFlat check completion (`MetalDistance.mm:677–678`,
`MetalIndexBinaryFlat.mm:212–216`). The deallocation ARC comment and BinaryFlat-specific CMake ARC
flag differ (`MetalResources.mm:40–45`, `CMakeLists.txt:28–31`); this is not a verified leak finding.

E3 candidate-loss reasoning is retained: the Metal Flat variants keep four values per 256-thread
stride (`MetalDistance.metal:150–188`). Five strict winners on one stride cannot all enter the
shared candidate set; dispatch for k=5 still uses that path (`MetalKernels.mm:40–45,222–231`).
This is a source counterexample, not an executed Metal failure. Mutable index scratch and a cache
mutex (`MetalIndexIVFPQ.h:78–89`, `MetalKernels.mm:513–521`) do not prove concurrent index safety.
Raw reservation owners (`GpuResources.h:191`, `GpuResources.cpp:152–155`) require an E3 lifetime
argument. Native runtime-error macros can assert rather than recover (`DeviceUtils.h:153–176`).

CPU reference limitations remain material: retained PQ cache assignment differences and BLAS L2
cancellation are documented in quantizers lines 142–146 and search lines 92–94 plus the captured
F4 replay. A limited integer fixture passing is not a general floating-point oracle certificate;
independent math remains primary for known-unreliable routes. Test templates are proposals for
later authorized waves, with their source/CPU evidence limits preserved.

Only owned report/log/build/heartbeat files were written. FAISS/elips sources and existing tests
were read-only; no reference GPU build/run or product suite was invoked. Root owns integration,
independent review of this report and the required current CPU/Metal regression.
