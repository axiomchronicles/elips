---
agent: audit-cpu-perf
phase: 3
role: auditor
status: needs-verify
source_base: 852008d7529eca5082550797f4649605748e3f8e
source_root: /Users/kuroyami/TuboxLabProject/ellips/.agentic/worktrees/audit-cpu-perf
faiss_base: f777f7d82d30a444febaa29654296738d85b3f7a
faiss_root: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss
claims:
  - claim: "CP-C01 Flat and IVF store compact fp32/code rows separately from 16-byte RecordIDs; contiguous storage is already represented."
    evidence_level: E2
    evidence: "include/elips/index_engine/IndexFlat.hpp:54-67; include/elips/index_engine/IndexIVFFlat.hpp:59-70; include/elips/domain/RecordID.hpp:15,31"
  - claim: "CP-C02 Flat materializes N hits before partial_sort; IVFPQ/IVFSQ reserve at least N hit slots even when only C postings are scanned."
    evidence_level: E2
    evidence: "src/IndexFlat.cpp:60-86; src/IndexIVFPQ.cpp:164-199; src/IndexIVFScalarQuantizer.cpp:127-143"
  - claim: "CP-C03 CPU bf_knn owns a Q*N score matrix plus a fresh N-element uint32 index array per selected query; it has no checked N<=2^32 limit."
    evidence_level: E2
    evidence: "src/gpu_engine/BruteForceKnn.cpp:18-30,41-62,68-94; include/elips/gpu_engine/BruteForceKnn.hpp:15-35"
  - claim: "CP-C04 Retained independent E0: signed finite 2^100 and 2^-100 give wrong true L2, magnitude and normalization although each required answer is representable."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/devil-core-api/commands.jsonl:2; numeric.txt:10-26; probe numeric exited 1; not rerun here"
  - claim: "CP-C05 Retained independent E0: authored finite PQ centers select code0 instead of code1 and return infinite finite-distance ADC; mean of two finite 3e38 rows is infinite."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/audit-quantizers/commands.jsonl:2; math-probe.txt:6-10; math_probe exited 1; not rerun here"
  - claim: "CP-C06 Retained independent E0: Q=2^63,d=2,k=2 accepts empty query storage through wrapped products; mixed-k flush drops required hits and reversed mixed-k flush over-returns."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/audit-search-semantics/commands.jsonl:2,4; retained_probe.txt:13,16-17; supplement.txt:22-23; both probes exited 1; not rerun here"
  - claim: "CP-C07 Native Index add/search accepts one row; Python batch add/search loops over rows and its Index binding installs no GIL-release guard."
    evidence_level: E2
    evidence: "include/elips/index_engine/Index.hpp:41-47; bindings/python/elips_python.cpp:432-490,3046-3062"
  - claim: "CP-C08 Distance has explicit four-lane NEON plus scalar tails, or scalar source fallback; CMake selects one ISA baseline and deliberately reserves a no-op BLAS option."
    evidence_level: E2
    evidence: "src/Metrics.cpp:39-99; CMakeLists.txt:43-50,70-81,89-98; emitted x86 instructions not examined"
  - claim: "CP-C09 FAISS direct Flat streams into top1/heap/reservoir handlers; default reservoir threshold100 and capacity round16(2k) are implementation choices."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:300-320,705-708; faiss/impl/ResultHandler.h:484-485,724-733"
  - claim: "CP-C10 FAISS generic Flat BLAS dispatch uses Q*d>=128000 and tiles4096*1024; an earlier database-parallel override handles few queries and a large database."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:380-419,641-665,705-708,731-777,857-869,962-969"
  - claim: "CP-C11 Retained FAISS CPU1.16.0 E0 common-offset BLAS scores are all zero and top3=[0,1,2], while math/direct scores select [4,3,2]; the installed binary is distinct from checkout source."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f4-search/cpu-oracle-command.json; cpu-oracle-summary.json:characterizations/common_offset_cancellation; not rerun here"
  - claim: "CP-C12 PQ builds M*K fp32 LUT entries using d*K component contributions and scans M gathers per row; SQ builds 256*d entries and scans d gathers."
    evidence_level: E2
    evidence: "src/quant_engine/ProductQuantizer.cpp:118-180; src/quant_engine/ScalarQuantizer.cpp:83-124; source-loop counts, not measured time"
  - claim: "CP-C13 IVFPQ L2 rebuilds a residual LUT for each probe, IP/cosine shares a raw-query LUT plus list offset, and IVFSQ shares one global raw-vector LUT."
    evidence_level: E2
    evidence: "src/IndexIVFPQ.cpp:152-190; src/IndexIVFScalarQuantizer.cpp:45-48,123-134"
  - claim: "CP-C14 FAISS has optional residual-PQ precomputed tables, transposed centroid/norm caches, batched SIMD/BLAS tables and PQ4 block scans; elips's inspected CPU codecs expose one-row float LUT scanning."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVFPQ.cpp:377-455; faiss/impl/ProductQuantizer.cpp:523-603,949-964; faiss/IndexPQFastScan.h:17-24; include/elips/quant_engine/Quantizer.hpp:47-58"
  - claim: "CP-C15 FAISS packs PQ into ceil(M*b/8) bytes; elips PQ/IVFPQ use M bytes for b=4..8."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ProductQuantizer.cpp:65-75; include/elips/quant_engine/ProductQuantizer.hpp:45-46; src/IndexIVFPQ.cpp:36-42"
  - claim: "CP-C16 Elips HNSW creates a visited hash set and heaps for each layer, scores neighbors individually and makes one query LUT; FAISS reuses per-thread visited/scanner state and supports four-distance calls."
    evidence_level: E2
    evidence: "src/IndexHNSW.cpp:40-54,86-131,344-365; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexHNSW.cpp:450-468; faiss/impl/VisitedTable.h:52-62; faiss/impl/HNSW.cpp:529"
  - claim: "CP-C17 Elips Lloyd assignment is a serial row/centroid loop and PQ gathers one subspace into scratch; OPQ applies dense matrices per row. FAISS clustering assigns through a batched Index."
    evidence_level: E2
    evidence: "src/quant_engine/KMeans.cpp:198-245,257-266,295-318; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.cpp:337-371; faiss/impl/ProductQuantizer.h:50-52"
  - claim: "CP-C18 FAISS uses query/database/IVF OpenMP modes and per-worker scanners; elips's inspected CPU scan bodies are serial and its design requests query parallelism while keeping OpenMP optional."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:300-320,750; faiss/IndexIVF.h:229-240; faiss/IndexIVF.cpp:618; src/IndexFlat.cpp:68-78; docs/_redesign/_gap_4C.md:72-76"
  - claim: "CP-C19 Per-call selectors, scan budgets and interrupt callbacks are absent from the native Index search port; FAISS exposes these controls with concrete route restrictions."
    evidence_level: E2
    evidence: "include/elips/index_engine/Index.hpp:45-59; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.h:96-120; faiss/IndexFlat.cpp:36; faiss/utils/distances.cpp:515; faiss/Clustering.cpp:447"
  - claim: "CP-C20 Existing Flat add writes IDs before row allocation/encoding, so a subsequent exception has no local rollback of parallel storage."
    evidence_level: E2
    evidence: "src/IndexFlat.cpp:25-35; subsequent row addressing src/IndexFlat.cpp:68-77; no allocation-fault execution here"
  - claim: "CP-C21 FAISS linear transforms select GEMV for n1 and GEMM for batches, with an explicit accumulation-order caveat; elips OPQ applies a row matrix loop."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/VectorTransform.cpp:185-240; src/quant_engine/KMeans.cpp:295-318"
---

CPU design audit; every row remains OPEN or a documented T3 candidate, with no fix or scope approval.
Retained E0 finite L2/normalization, PQ/training and batch failures remain T0, not optimization quirks.
New E2 width finding: CPU bf_knn cannot represent selected database rows >=2^32 despite int64 outputs.
Compact storage, NEON tails and LUT reuse already exist; performance deficiencies are specific mechanisms.
Missing native batches and bounded scan memory remain T1 recommendations; extended optimizations are T2 recommendations.
Intent proves only a T3 candidate; true L2 and a single ISA build still need independent adjudication.
No new product probe, benchmark, GPU execution, source/test change or measured speedup is claimed.
Phase4 M8 owns systematic performance measurement; this report needs a different Devil and claim audit.

Paths: E=source_root, F=faiss_root above; L=`/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/`. Header `faiss/` paths resolve under F; log sibling filenames resolve within the named worker's log directory; other source paths resolve under E. Table source siblings resolve within the preceding source directory. T0=existing correctness/safety bug; T1=serious core capability; T2=extended capability; T3 requires proven intent and later approval. P0/P1 recommendations below have exact E2 or retained independent E0 evidence. E2 source/algebra is not runtime verification; E3 conclusions are explicitly conditional. Matching design rows retain UNTESTED breadth, not an invented implementation defect.

| Capability | FAISS | elips | Gap type / disposition | Tier | Severity | Evidence | Exact citation / repro |
|---|---|---|---|---|---|---|---|
| CP01 finite true L2 | Squared score has its own fp32 range limits | ±2^100 -> Inf, ±2^-100 ->0; true answer representable | INCORRECT; OPEN CORE-API-001 | T0 | P1 | Retained E0/E2 | L/devil-core-api/numeric.txt:10-25; E/src/Metrics.cpp:56-68,110; 1D abs-value math |
| CP02 finite normalization | Normalization is separate from score route | Same extremes become zero or remain nonunit | INCORRECT; OPEN CORE-002 | T0 | P1 | Retained E0/E2 | L/devil-core-api/numeric.txt:10-25; E/include/elips/domain/Vector.hpp:25-43; signed-unit math |
| CP03 PQ finite assignment/ADC | Direct/cache routes also need independent truth | Finite centers3e20/2e20 choose wrong code; authored code1 scoreInf | BROKEN; OPEN quantizer overlap | T0 | P1 | Retained E0/E2 | L/audit-quantizers/math-probe.txt:6; E/src/quant_engine/KMeans.cpp:169-175; ProductQuantizer.cpp:151-180 |
| CP04 finite centroid mean | Clustering fits centroids | Two3e38 rows average toInf | BROKEN; OPEN training overlap | T0 | P1 | Retained E0/E2 | L/audit-quantizers/math-probe.txt:7; E/src/quant_engine/KMeans.cpp:220,234-240; arithmetic mean3e38 |
| CP05 checked count products | Selected PQ/precompute allocations use checked multiplication; not a universal FAISS safety claim | bf Q*d/Q*k/Q*N and IVF n*d/L*d unchecked | UNSAFE; OPEN SEARCH-004/index overlap | T0 | P0 | Retained E0/E2 | L/audit-search-semantics/retained_probe.txt:16-17; E/src/gpu_engine/BruteForceKnn.cpp:48-62; IndexIVFFlat.cpp:37-40; F/faiss/impl/ProductQuantizer.cpp:75 |
| CP06 CPU top-k row width | Flat labels/row traversal int64/size_t | N-element uint32 iota wraps; row2^32 cannot appear in output | INCORRECT; OPEN | T0 | P1 | E2 | E/src/gpu_engine/BruteForceKnn.cpp:21-30; E/include/elips/gpu_engine/BruteForceKnn.hpp:32-35; conceptual N=2^32+1, final row uniquely nearest; not allocated/executed |
| CP07 mixed-k batching | Each search call has one explicit k | All coalesced requests use first k | BROKEN; OPEN SEARCH-001 | T0 | P1 | Retained E0/E2 | L/audit-search-semantics/retained_probe.txt:13; supplement.txt:22; E/src/gpu_engine/QueryBatcher.cpp:56,92 |
| CP08 allocation/encode exception consistency | No universal strong-exception promise assumed | Flat ID pushed before row allocation/encode, no rollback | UNSAFE; OPEN INDEX-007 | T0 | P1 | E2 | E/src/IndexFlat.cpp:25-35,68-77; allocation or encode throw leaves storage lengths unequal; fault injection unexecuted |
| CP09 metric score semantics / sqrt work | Squared L2, maximum IP | True L2, negative IP; root computed per L2 candidate | DIVERGES-ON-PURPOSE; T3 candidate | T3 candidate | P3 | E2 | E/include/elips/vector_engine/Metrics.hpp:10-22; E/src/Metrics.cpp:110-112; F/faiss/MetricType.h:30-31; reason: interpretable magnitudes and common ascending order |
| CP10 L1/Linf core distances | Flat extra-metric dispatch | Three-value Metric only | MISSING; OPEN | T1 | P2 | E2 | F/faiss/MetricType.h:32-33; F/faiss/IndexFlat.cpp:46-58; E/include/elips/Config.hpp:27 |
| CP11 extended metrics | Lp/Canberra/BrayCurtis/JS/Jaccard and others | No corresponding metric/parameter | MISSING; OPEN | T2 | P2 | E2 | F/faiss/MetricType.h:34-45; E/include/elips/Config.hpp:27; E/include/elips/index_engine/Index.hpp:46-47 |
| CP12 contiguous row storage | Compact row-major arrays/code rows | Flat/IVF/HNSW compact rows plus UUID arrays | UNTESTED wider storage/lifecycle matrix; OPEN | T1 | P2 | E2 | F/faiss/Index.h:37-47; E/include/elips/index_engine/IndexFlat.hpp:54-67; E/src/IndexHNSW.cpp:57-66; no claim that all rows are separately allocated |
| CP13 native batch search | n queries and caller n*k outputs | Index one query; Python serial loop; bf is separate matrix API | PARTIAL; OPEN | T1 | P2 | E2 | F/faiss/IndexFlat.cpp:29-35; E/include/elips/index_engine/Index.hpp:45-47; E/bindings/python/elips_python.cpp:463-490; intent to add batches:docs/_redesign/_gap_4A.md:72 |
| CP14 native batch add / codec encode | Bulk reserve/encode plus blocked PQ compute_codes | Per-row Index mutation/codec encode; Python loop | PARTIAL; OPEN | T1 | P2 | E2 | F/faiss/IndexFlatCodes.cpp:28-35; F/faiss/impl/ProductQuantizer.cpp:433-443; E/bindings/python/elips_python.cpp:432-457; E/include/elips/quant_engine/Quantizer.hpp:47-50 |
| CP15 bounded pairwise score scratch | Generic BLAS tiles then selection; norms remain O(Q+N) | CPU bf retains Q*N scores plus outputs | PARTIAL; OPEN bounded-memory batching | T1 | P2 | E2 | F/faiss/utils/distances.cpp:383,446-455,512; E/src/gpu_engine/BruteForceKnn.cpp:55-62; Q=N=100000 needs40GB score payload, source algebra only |
| CP16 bounded index selection scratch | Direct top1/heap/reservoir O(k) retained candidates | Flat N hits; IVFPQ/IVFSQ reserve N even when C<<N | PARTIAL; OPEN bounded-memory scan | T1 | P2 | E2 | F/faiss/impl/ResultHandler.h:724-733; E/src/IndexFlat.cpp:60-86; IndexIVFPQ.cpp:165; IndexIVFScalarQuantizer.cpp:128; capacity, not measured resident memory |
| CP17 k/dynamic selection tuning | k1 specialization, heap/reservoir threshold, fused top1 variants | partial_sort for every k; Flat even scans k0 | MISSING tuned variants; OPEN | T2 | P2 | E2 | F/faiss/impl/ResultHandler.h:724-733; F/faiss/utils/distances.cpp:560-587; E/src/IndexFlat.cpp:56-86; no proof partial_sort is slower for every workload |
| CP18 CPU BLAS / shape dispatch | Tiled GEMM, Q*d threshold, database-parallel override | Only pairwise distance calls; BLAS knob deliberate no-op | SLOWER-BY-DESIGN mechanism gap; OPEN | T2 | P2 | E2 | F/faiss/utils/distances.cpp:404,641-665,857-869; E/CMakeLists.txt:89-98; documented future path, no measured speed ranking |
| CP19 explicit x86 distance kernels | Compiled SIMD variants/function-level dispatch | Scalar source fallback; AVX compile flags can still enable compiler vectorization | MISSING explicit variants; OPEN | T2 | P2 | E2 | E/src/Metrics.cpp:73-85; E/CMakeLists.txt:70-81; F/faiss/impl/simd_dispatch.h:115-143; emitted instructions unverified |
| CP20 portable multi-tier library | Dynamic dispatch when compiled/enabled | One selected ISA tier | DIVERGES-ON-PURPOSE; T3 candidate | T3 candidate | P3 | E2 | E/CMakeLists.txt:43-50; F/faiss/CMakeLists.txt:581-588; reason: build simplicity until a wheel must cover multiple x86 CPUs; no approval |
| CP21 NEON tails / dimension variability | Scalar/SIMD dispatch depends on function and shape | Four-lane loop and scalar tail; dimension is dynamic | UNTESTED exhaustive tail/precision matrix; OPEN | T1 | P2 | E2 | E/src/Metrics.cpp:43-68; F/faiss/impl/simd_dispatch.h:115-118; explicit SIMD exists, not a missing-SIMD blanket finding |
| CP22 fp32 reduction/cancellation policy | Direct differences or norm-dot with negative clamp; retained bad BLAS oracle fixture | Direct differences avoid that norm-dot decomposition, but fp32 dot/LUT sums remain scale-sensitive | UNTESTED supported numeric bounds; OPEN | T1 | P2 | E2 + retained E0 reference limit | E/src/Metrics.cpp:43-68; ProductQuantizer.cpp:144-180; F/faiss/utils/distances.cpp:497-505; L/f4-search/cpu-oracle-summary.json:characterizations/common_offset_cancellation |
| CP23 SQ8 query setup memory | SIMD distance computer/scanner, query set per worker | Allocate256*d float LUT; d scalar gathers per row | SLOWER-BY-DESIGN mechanism tradeoff; OPEN | T2 | P2 | E2 | E/src/quant_engine/ScalarQuantizer.cpp:88-117 purpose: gather/add avoids row decoding; F/faiss/IndexScalarQuantizer.cpp:65-83; d768 LUT=768KiB algebra; no time claim |
| CP24 PQ table batching / SIMD | dsub2 specialization, dsub<16 direct, larger BLAS tables | Single-query nested scalar source loops and scalar gathers | MISSING extended kernels; OPEN | T2 | P2 | E2 | F/faiss/impl/ProductQuantizer.cpp:523-603; E/src/quant_engine/ProductQuantizer.cpp:138-168; compiler vectorization unverified |
| CP25 residual L2 precompute | Optional L*M*K tables with byte budget and per-list combination | Fresh residual LUT per probe; no cache; IP/cosine already shares LUT | MISSING extended cache; OPEN | T2 | P2 | E2 | F/faiss/IndexIVFPQ.cpp:386-455; F/faiss/impl/pq_code_distance/IVFPQ_QueryTables.cpp:129-144; E/src/IndexIVFPQ.cpp:158-183; memory/precision tradeoff, no blanket recommendation |
| CP26 low-bit PQ storage | ceil(M*b/8) bytes | M bytes for b4..8 | PARTIAL; OPEN quantizer overlap | T1 | P2 | E2 | F/faiss/impl/ProductQuantizer.cpp:73; E/include/elips/quant_engine/ProductQuantizer.hpp:45-46; 4-bit even-M payload is twice packed width |
| CP27 PQ4 fastscan / centroid caches | Rearranged blocks/register lookup; optional transposed/norm cache | Sequential row codes/float gathers; no counterpart | MISSING; OPEN | T2 | P2 | E2 | F/faiss/IndexPQFastScan.h:17-24; F/faiss/impl/ProductQuantizer.h:58-64; E/include/elips/index_engine/IndexFlat.hpp:54-67; E/src/quant_engine/ProductQuantizer.cpp:138-168 |
| CP28 query/scan parallel execution | OpenMP query/DB/IVF modes with local scanners | Native scans serial; Python Index keeps GIL; Collection shared lock only permits callers to share reads | PARTIAL; OPEN batch execution | T1 | P2 | E2 | F/faiss/utils/distances.cpp:300-320,750; F/faiss/IndexIVF.h:229-240; E/bindings/python/elips_python.cpp:475-490,3060-3062; E/src/Database.cpp:1203; docs/_redesign/_gap_4C.md:72 |
| CP29 OpenMP dependency specifically | Reference uses OpenMP | Documented preference to stay OpenMP-free and add std pool | DIVERGES-ON-PURPOSE; T3 candidate | T3 candidate | P3 | E2 | E/docs/_redesign/_gap_4C.md:72,76; F/faiss/CMakeLists.txt:774-779; reason: dependency/wheel simplicity; CP28 stays OPEN |
| CP30 thread controls / IVF scheduling | Ambient max threads; parallel_mode0..3; per-thread DistanceComputer | No CPU Index scheduling/thread-count parameters | MISSING extended controls; OPEN | T2 | P2 | E2 | F/faiss/IndexIVF.h:229-240; F/faiss/impl/DistanceComputer.h:18-20; E/include/elips/index_engine/Index.hpp:45-47; E/docs/_redesign/_gap_4C.md:73; no blanket concurrent-mutation promise |
| CP31 HNSW scratch reuse / batched distances | Reusable per-thread visited tables; four-neighbor distance calls | New layer hash set/heaps and one neighbor distance at a time | MISSING extended mechanisms; OPEN | T2 | P2 | E2 | F/faiss/impl/VisitedTable.h:52-62; F/faiss/impl/HNSW.cpp:529; E/src/IndexHNSW.cpp:89-113; memory/speed must be measured |
| CP32 coarse assignment / training dispatch | Replaceable assignment Index; clustering batch search | Coarse linear centroid scan; serial Lloyd; contiguous subspace scratch reused across M | PARTIAL; OPEN core training scalability | T1 | P2 | E2 | F/faiss/Clustering.cpp:337-371; E/src/IndexIVFFlat.cpp:49-59,100-110; E/src/quant_engine/KMeans.cpp:205-221,257-266; no claim training is unimplemented |
| CP33 OPQ matrix batching | n1 GEMV; batched GEMM | Row-wise O(d²) matrix multiply and per-query rotated storage | MISSING extended batch mechanism; OPEN | T2 | P2 | E2 | F/faiss/VectorTransform.cpp:185-240; E/src/quant_engine/KMeans.cpp:295-318; E/src/quant_engine/ProductQuantizer.cpp:127-132; no measured BLAS benefit |
| CP34 selectors / candidate and scan budgets / interruption | Selector fast routes, max_codes, interrupt checks | Collection metadata plans/post-filter retries; no same-port per-call controls/cancellation | PARTIAL; OPEN extended controls | T2 | P2 | E2 | F/faiss/utils/distances.cpp:883-893,515; F/faiss/IndexIVF.h:96-120; E/include/elips/index_engine/Index.hpp:45-59; E/src/Database.cpp:1174-1180,1258-1275; no fabricated equivalent selector |
| CP35 training sample/compute budget | k*max_points_per_centroid cap and selectable sampling | Collection caps100000; raw quantizer train delegates sampling to caller | PARTIAL; OPEN training controls | T1 | P2 | E2 | F/faiss/Clustering.cpp:170-187; E/src/Database.cpp:1516-1535; E/include/elips/quant_engine/Quantizer.hpp:81-98; intention to delegate does not prove codebook-quality comment or grant exemption |

E2 operation/memory model: Q queries, N database rows, d dimensions, L coarse lists, p probes, C scanned postings, M PQ subspaces, K=2^b. Flat computes N*d component contributions and retains N Hit slots before selection (partial_sort has O(N log k) comparisons for k>1). IVF-flat adds L*d coarse contributions, O(L log p) coarse selection and C*d fine contributions; compressed IVF has M gathers per PQ posting or d per SQ posting. These are source/algorithm counts, not machine instruction counts or latency predictions. A PQ LUT is M*K floats and d*K contributions; SQ is256*d floats. IVFPQ L2 setup repeats p*d*K contributions plus residual subtraction; IP/cosine shares one d*K table and restores the coarse dot constant. OPQ adds row-wise O(d²) rotation.

E2 scratch distinctions: Flat query scratch is O(N); IVFPQ/IVFSQ reserve O(N) despite C selected candidates. CPU bf score payload is sizeof(float)*Q*N plus N uint32 selection entries and Q*k outputs. FAISS direct handlers retain O(k) candidates per worker; generic BLAS distance tile is4096*1024 floats (16MiB for fp32), with separate O(Q+N) L2 norms. Its database-parallel route also owns O(T*Q*k) results and per-segment tiles, so this is not a universal constant-total-memory claim. PQ4 packed width and a 16-byte UUID are payload facts; do not infer cache misses, total resident bytes or speed from them alone.

E3 numerical design consequence, not runtime verification: subtract-first L2 and norm-dot L2 are algebraically equal over reals, but fp32 cancellation depends on input scale; clamping negative values cannot restore lost distances. The retained FAISS fixture makes math the primary truth. True-L2 sqrt semantics do not excuse CP01/CP03, whose required results are finite and representable. Any future BLAS/cache/fastscan comparison needs logged shape/route, float64 or authored math truth, all IDs/scores, tie-aware optimum checks and derived input-scale bounds; this report approves no tolerance or backend change.

Verification handoff: Phase4 M8 should measure shape-dependent latency/throughput and allocations for batch1..large, k1/near100/large, odd dimensions, sparse/dense probes and codec modes using warmup, ten runs, med/p95 and environment/thread/thermal records. CPU source inspection establishes neither a measured slowdown nor an optimal dispatch threshold. No new benchmark or GPU execution was needed in this source wave; CUDA/HIP remain NOT EXECUTED. Pure tuning rows are T2 recommendations while the underlying batching, metric, training and bounded-memory T1 rows remain open; intent never grants a final T3 exemption.

Provenance: L/audit-cpu-perf/provenance.json records18 elips and22 read-only FAISS file hashes, revisions and six byte-equality checks against the worktrees that produced retained E0 evidence. Those checks establish source correspondence, not independent verification of this report. Prior exact commands/outputs remain at L/devil-core-api/commands.jsonl:2, L/audit-quantizers/commands.jsonl:2 and L/audit-search-semantics/commands.jsonl:2,4; no probe was rerun, test weakened, source edited or FAISS modified. Status remains needs-verify for a different Devil and root claim audit.
