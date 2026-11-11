---
agent: a4-search
phase: 1
status: needs-verify
claims:
  - claim: The native Index port returns up to k RecordID/distance hits in ascending order; range_search uses an inclusive radius and explicitly throws for unsupported index types.
    evidence_level: E2
    evidence: include/elips/index_engine/Index.hpp:20,45-59
  - claim: Collection search routes through exact metadata candidates, full scans or index search with iterative post-filter overfetch while holding a shared collection lock.
    evidence_level: E2
    evidence: src/Database.cpp:1150-1275
  - claim: Flat and IVF use partial sorting, while HNSW uses a visited set, closest-first frontier and farthest-first result heap followed by tombstone filtering.
    evidence_level: E2
    evidence: src/IndexFlat.cpp:56-87; src/IndexIVFFlat.cpp:90-128; src/IndexHNSW.cpp:87-131,339-378
  - claim: bf_knn exposes a row-major matrix result with row-index tie breaking and -1/+infinity padding, unlike the native up-to-k RecordID result port.
    evidence_level: E2
    evidence: include/elips/gpu_engine/BruteForceKnn.hpp:15-30; src/gpu_engine/BruteForceKnn.cpp:18-36,52-95
  - claim: A synchronous QueryBatcher flush using an actual CPU IndexFlat callback loses two required nearest neighbors when the second request has k=3 and the first has k=1.
    evidence_level: E0
    evidence: logs/a4-search/search-probe-run.txt mixed_k_detail; src/gpu_engine/QueryBatcher.cpp:23-26,47-58
  - claim: Distinct int64 metadata values 9007199254740992 and 9007199254740993 incorrectly compare equal.
    evidence_level: E0
    evidence: logs/a4-search/search-probe-run.txt int64_distinct_equality_preserved; src/Filter.cpp:12-25
  - claim: Accelerated filtering loses the independently known id1/distance0 hit for stored int64 1234567 and equal double 1234567.0.
    evidence_level: E0
    evidence: logs/a4-search/search-probe-run.txt accelerated_mixed_numeric_filter_detail; src/MetadataFilterIndex.cpp:22-38; src/Database.cpp:1217-1220
  - claim: bf_knn accepts an empty query payload with nq=2^63, dim=2 and k=2 because size_t products wrap; ordinary mismatched input returns the specific IndexBuildFailed error.
    evidence_level: E0
    evidence: logs/a4-search/search-probe-run.txt overflow_payload_detail and bf_knn_bad_payload_specific_error; src/gpu_engine/BruteForceKnn.cpp:45-58
  - claim: An EQL threshold query without k drops the known id1/distance0 match from 100001 exact-IP matches despite documented unbounded behavior.
    evidence_level: E0
    evidence: logs/a4-search/search-probe-run.txt EQL_unbounded_threshold_detail; docs/eql.md:67-68; src/QueryExecutor.cpp:14,83-87
  - claim: The Metal top-k running buffer is capped at 1024 and uses a finite 1e38 pad; the host path lacks a corresponding k-limit rejection.
    evidence_level: E2
    evidence: src/gpu_engine/backends/metal/MetalBackend.mm:248-276; src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal:139-157,183-185
  - claim: GPU single-query failures can become empty result sets; hybrid search may then use CPU, and GPU graph search directly delegates to its CPU graph.
    evidence_level: E2
    evidence: src/gpu_engine/GpuBruteForceIndex.cpp:109-117; src/gpu_engine/GpuHybridIndex.cpp:62-68; src/gpu_engine/GpuGraphIndex.cpp:115-118
  - claim: QueryBatcher copies pending vectors and protects the queue with a mutex, but start has no running guard and the callback setter is not synchronized with callback reads.
    evidence_level: E2
    evidence: src/gpu_engine/QueryBatcher.cpp:11-13,23-33,42-56,85-92,119-122
  - claim: The deterministic CPU diagnostic captured nine passing checks and five distinct failures; no production or existing test source changed and no GPU execution occurred.
    evidence_level: E0
    evidence: logs/a4-search/search-probe-compile.txt; search-probe-run.txt; source-preservation.txt; artifact-hashes.json
---

Summary:
- E2 three layers: native Index hits, Collection planning/filtering/hydration, GPU matrix/batching adapters.
- E2 all metrics ascend: true L2, negated IP, normalized-input cosine; no raw FAISS magnitude claim.
- E2 native search truncates to up to k; bf_knn pads row-major matrices with -1/+inf.
- E2 filtering is a Boolean metadata tree; acceleration supports equality/IN conjunctions.
- E2 Flat/IVF select with partial_sort; HNSW traverses a beam and removes tombstones afterward.
- E0 five failures: mixed-k batching, integer equality collapse, accelerated false negative, size overflow, EQL range truncation.
- E0 nine baseline checks include full ID/distance truth for L2/IP/cosine, tie-aware duplicates and radius boundary.
- E2 GPU cap/padding, error/fallback and callback-lifetime gaps have citations, not execution proof.
- No source/test fixes, GPU performance measurements, CUDA/HIP execution or parity certification.

## Purpose, key types and public API

E2 `Index::Hit` is `(RecordID,float)` rather than a bare integer label; search is one
query span plus k (`Index.hpp:20,46-47`). There is no per-search parameter/IDSelector
argument in that base signature. `range_search` defaults to a typed `ElipsError`, with
Flat/IVFFlat overriding it (`Index.hpp:49-59`; `IndexFlat.hpp:40`; `IndexIVFFlat.hpp:41`).
E2 generic CPU batch search is absent from this port; `GpuIndex::search_batch` instead
adds a flat span, k and ef_search and returns `expected<vector<vector<SearchResult>>,GpuError>`
(`include/elips/gpu_engine/GpuIndex.hpp:30-34`). Python batching is outside this report's
execution scope; its public binding surface belongs to A10.

E2 Collection adds payload filtering, optional inclusive distance threshold, text search,
hybrid fusion and query-plan explanation (`include/elips/elips.hpp:149-163`). Its hits carry
record payload/document/chunk/lineage and a codec marker (`domain/SearchResult.hpp:15-25`).
`QueryPlan` reports strategy, candidate count, metadata/GPU flags, index type and codec
(`elips.hpp:98-112`). EQL resolves literals or named query bindings and then applies
metadata ranking/projection to the already selected results (`QueryExecutor.cpp:16-25,78-100`).

E2 metric orientation is lower-is-better for every path: Euclidean is sqrt(sum squared
differences), IP is negated dot product, cosine is 1-dot for normalized inputs
(`include/elips/vector_engine/Metrics.hpp:10-24`). Collection prepares queries, rejects
nonfinite input and normalizes when required (`Database.cpp:842-853,1214`). Direct raw
index/knn callers remain responsible for normalized cosine inputs; bf_knn explicitly
states this (`BruteForceKnn.hpp:30`). FAISS magnitude/boundary divergences need Phase3
scope adjudication; none is approved T3 here.

## Control flow and data structures

E2 Collection search acquires a shared lock (`Database.cpp:1203`) and:

1. Returns empty for top0 or an empty record store before preparing the query (:1210-1214).
2. Uses a metadata subset if equality/IN conjunctions produce exact candidates (:1217-1230).
3. Otherwise scans if a threshold exists, records<=128 or top covers at least half the store (:1170-1192).
4. Otherwise searches the chosen index and post-filters/hydrates hits by the authoritative record map
   (:1251-1265), increasing fetch by four until satisfied or considered exhausted (:1270-1275).

E2 filter syntax supports comparisons, IN, substring, AND/OR/NOT (`metadata/Filter.hpp:31-56`;
`Filter.cpp:56-98`). The immutable shared-pointer node graph is cheap to copy. Equality,
IN and conjunction can become exact constraints; inequalities/OR/NOT/substring decline
acceleration (`Filter.cpp:197-230`). `MetadataFilterIndex` stores field/value-key to a set
of RecordIDs and intersects constraint sets (`MetadataFilterIndex.cpp:41-99`). Candidate
pointers are borrowed from records_ while Collection's shared lock remains held.

E2 IndexFlat keeps row-major floats or quantized codes, builds all scores/one ADC LUT,
then partial-sorts to min(k,n) (`IndexFlat.cpp:56-87`; header:54-67). Its range scan keeps
all scores <= radius and sorts them (:90-118); an attached quantizer makes distances
approximate despite the exhaustive scan (header:23-25).
E2 IVFFlat ranks centroids, clamps nprobe to [1,nlist], scans probed postings and selects
min(k,candidate_count) (`IndexIVFFlat.cpp:100-128`). Range only covers that same coarse
probe set (:143-170). IVFPQ uses per-list residual L2 LUTs or a raw-query dot/cosine LUT
plus centroid offset (`IndexIVFPQ.cpp:152-190`); IVFSQ uses a shared raw-vector LUT
(`IndexIVFScalarQuantizer.cpp:123-142`). These are approximate candidate/score paths,
not independent truth. HNSW uses min/max heaps and a visited set (:87-131), greedily
traverses upper layers, widens the beam for tombstones and filters dead nodes (:339-378).

E2 ties in Flat/IVF/Collection compare distance only; there is no documented stable
RecordID tiebreak (`IndexFlat.cpp:85`; `IndexIVFFlat.cpp:126`; `Database.cpp:1136-1137`).
HNSW heap/sort pairs add internal node IDs as secondary order. bf_knn CPU instead orders
(distance,row index) explicitly (`BruteForceKnn.cpp:25-27`). Metal's comparator uses
(distance,signed row index) (:167-170). No universal tie order was assumed by the probe.

E2 bf_knn allocates a full nq*nb distance matrix, runs backend distance/top-k or explicit
CPU work, then pads output to nq*k (`BruteForceKnn.cpp:52-95`). `GpuSearchPipeline` also
allocates full matrices but hydrates valid backend ordinal IDs into ragged RecordID
results (`GpuSearchPipeline.cpp:14-40`). GPU Flat batched search computes nq from span
length and clamps k to the stored count (`GpuBruteForceIndex.cpp:153-169`). GPU IVFPQ
CPU-scores decoded candidate vectors, overfetches k*4 and exact-reranks selected originals
(`GpuIVFPQIndex.cpp:196-236`); graph batching loops CPU graph search (:115-118,146-156).

## Invariants, errors, threading and lifetime

E2 correctness requires dimensions/shape products to be checked before allocation, all
returned ordinal IDs to fit both nb and db_ids, codec/list ownership to stay stable during
search, and comparison inputs to be finite or ordered by an explicit NaN policy. Native
Flat/IVF dimension guards throw DimensionMismatch; IVF pretraining search throws
NotTrainedError (`IndexFlat.cpp:14-20`; `IndexIVFFlat.cpp:92-97`). HNSW's direct raw-query
entry has no corresponding guard (:339-344); base write prevalidation is documented,
but query boundary enforcement needs separate classification, not a fabricated crash claim.

E2 native search/range helpers have no general per-query cancellation or selector object.
Collection protects its record map/index access; native Index implementations do not
provide the same shared-lock facade. E2 ANN filtered search stops if hits.size()<fetch,
which does not prove all relevant postings/components were scanned for an approximate
index (`Database.cpp:1271`); the comment's full-scan claim at:1247 needs recall/repro review.
E2 threshold checks and Flat sort paths have no explicit NaN threshold/comparison policy;
Collection input normalization issues are separately reported by A1.

E2 QueryBatcher enqueue copies input spans into PendingQuery-owned vectors (:23-25),
returns a future, and guards pending_ with a mutex (:28-31). flush swaps pending into a
local batch (:36-41); the worker consumes at most max_batch items after a timed condition
variable wait (:67-79). The callback sees borrowed spans valid until its synchronous
return; result vectors are moved into promises. Atomic counters track queries/launches,
while p99_latency_us stays at its default zero (header:36; source:108-116).
E2 callback exceptions propagate through promises (:60-63,99-102). An unset callback in
flush destroys promises (:42), and short callback output yields broken promises there,
but the worker fills missing rows with empty values (:96-97). No documented callback
shape/lifecycle contract resolves that inconsistency. Repeated start assigns to a joinable
thread (:11-13), stop does not specify/drain all pending futures (:16-19,67-72), and setter
writes the function without synchronization (:119-122). These are unexecuted lifetime/
concurrency candidates, not proof of GPU races. The timed CV wait is batching policy,
not a sleep introduced into a test to conceal races.

## Findings for paired audit/implementation

| ID | Proposed tier/severity | Evidence | Finding and exact reproduction/citation |
|---|---|---|---|
| ELIPS-SEARCH-001 | T0/P1 | E0 | Mixed k1/k3 flush loses required id2/d2 and id1/d3; real CPU callback; `search-probe-run.txt`, `QueryBatcher.cpp:56,92` |
| ELIPS-SEARCH-002 | T0/P1 | E0 | Stored int64 1234567 versus equal double1234567.0 gives accelerated [] instead of [(id1,0)]; `MetadataFilterIndex.cpp:27-30`, `Database.cpp:1217-1220` |
| ELIPS-SEARCH-003 | T0/P1 | E0 | Distinct int64 2^53 and 2^53+1 compare equal after double coercion; `Filter.cpp:12-25` |
| ELIPS-SEARCH-004 | T0/P1 | E0 | nq=2^63,dim2,k2,empty spans accepted after product wrap, unlike ordinary mismatch's exact IndexBuildFailed; `BruteForceKnn.cpp:45-58` |
| ELIPS-SEARCH-005 | T0/P1 | E0 | Documented unbounded threshold emits100000/100001 and omits known id1/d0; `QueryExecutor.cpp:14,83-87`, `docs/eql.md:67` |
| ELIPS-SEARCH-006 | T0 candidate/P1 | E2 | QueryBatcher unsynchronized setter/start lifecycle and inconsistent missing callback rows; `QueryBatcher.cpp:11-13,42,57-58,85-97,119-122`; contract/repro pending |
| ELIPS-SEARCH-007 | T0/T1 candidate/P1 | E2 | GpuSearchPipeline db_ids[idx] lacks span-length guard, GPU single failures become empty, hybrid CPU fallback has no notification in that function; `GpuSearchPipeline.cpp:12-30`, `GpuBruteForceIndex.cpp:112,117`, `GpuHybridIndex.cpp:68` |
| ELIPS-SEARCH-008 | T0/T1 candidate/P1 | E2 | Metal P capped1024 but no k>1024 rejection; extra valid k slots become pads, and finite1e38/-1 pads can outrank high valid distances; `MetalBackend.mm:248-276`, shader:148,156-157,183-185`; NOT EXECUTED |
| ELIPS-SEARCH-009 | T0 candidate/P1 | E2 | Matrix path waits/reads output without inspecting command status/error; `MetalBackend.mm:239-243`; failure-path NOT EXECUTED |

All proposed gap owners remain orchestrator until its adjudicator assigns them. E0
failures are retained diagnostics, not implementation fixes or author certification.
E2 findings must survive a different-agent audit/repro and scope classification.

## Executed evidence and reproduction

E1 CPU-only probe compiled with clang++ C++23 and the existing CPU core archive plus
unchanged QueryBatcher.cpp/BruteForceKnn.cpp. E0 execution exit1 records nine passing
checks and five different failures in 0.61s; this is not a benchmark. Dataset and all
expected IDs/distances are printed/embedded in the source; no RNG is used. L2 coordinates
0/1/3 have exact squared sums 0/1/4/9 and roots 0/1/2/3; IP products up to9 and cosine
axis dot products -1/0/1 are exact FP32. EQL uses negated-IP integers0..100000, below2^24,
so tolerance0 follows from arithmetic rather than fitting. Every EQL returned ID/distance
is checked against the independent full ordered integer sequence and the omitted id1/d0.
Metadata truths are exact integers or exactly representable double1234567.0.

The accelerated and unaccelerated cases each compare to [(id1,0)]; one implementation
is not used as the other's ground truth. Batcher uses an actual CPU index callback, not a
mock GPU backend; expected second result is [(id3,0),(id2,2),(id1,3)]. Overflow uses nb0
and wrapped output size0 to expose wrong acceptance safely, without giant allocations.

Exact argv/cwd/timestamps/exit/output paths: `logs/a4-search/commands.jsonl`.
Probe source: `build/a4-search/search_probe.cpp`; hashes in `artifact-hashes.json`.

```sh
STATE=/Users/kuroyami/TuboxLabProject/ellips/.agentic
SOURCE=$STATE/worktrees/a4-search
clang++ -std=c++23 -O1 -g -pthread -I"$SOURCE/include" \
  "$STATE/build/a4-search/search_probe.cpp" \
  "$SOURCE/src/gpu_engine/QueryBatcher.cpp" "$SOURCE/src/gpu_engine/BruteForceKnn.cpp" \
  "$STATE/build/p0-metal-resume/regression/cpu/libelips_core.a" \
  -o "$STATE/build/a4-search/search_probe"
"$STATE/build/a4-search/search_probe"
```

E0 own source/test diff is empty (`source-preservation.txt`). The linked archive and source
hashes are retained; production inputs are unchanged from f0d28ee6. CUDA/HIP NOT EXECUTED,
no E1 backend compilation evidence here. No Metal kernel or real GPU was executed by A4.
No recall threshold, arbitrary floating-point bound, sanitizer/race/leak/stress/performance
certification or final parity gate is claimed. Separate verification remains required.
