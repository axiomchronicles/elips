---
agent: f4-search
phase: 2
status: needs-verify
source_root: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss
source_commit: f777f7d82d30a444febaa29654296738d85b3f7a
claims:
  - claim: "Flat search writes n*k caller-owned score/label slots, rejects k<=0, uses maximum IP or squared L2, and has no explicit k<=ntotal check."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:206-223; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlat.cpp:29-58"
  - claim: "The generic k-NN dispatcher chooses top-1 for k=1, heaps for 1<k<100 and reservoirs for k>=100 at the default configurable threshold."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ResultHandler.h:714-749; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:705-708"
  - claim: "Heap initialization and finalization pad missing labels with -1 and finite float maximum for L2 or lowest for IP; valid results are compacted before padding."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/Heap.h:318-342,427-455; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/ordered_key_value.h:39-78"
  - claim: "Heap admission and top-1 replacement compare scores strictly, while heap restructuring compares score then label; these are separate decisions."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ResultHandler.h:216-222,281-286,362-366; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/ordered_key_value.h:46-75; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/Heap.h:107-110"
  - claim: "Reservoir capacity is round16(2*k); full buffers use fuzzy partitioning to retain between k and (capacity+k)/2 candidates, then finalize through heaps."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ResultHandler.h:407-458,484-485; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/partitioning.h:19-31"
  - claim: "The default BLAS threshold is nx*d=128000, with query/database tiles 4096/1024; remaining selectors and empty databases force the sequential driver."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.h:372-381; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:630-667,705-708"
  - claim: "An earlier unfiltered database-parallel path selects nt>1, nx<nt and ny>=max(10000,nt*database_bs), computes segment-local BLAS/heaps and merges them."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:710-869,896-915,962-969"
  - claim: "Direct L2 accumulates squared differences, while generic BLAS L2 uses norm(x)^2+norm(y)^2-2*dot(x,y) and clamps negative roundoff to zero."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/simd_impl/distances_autovec-inl.h:44-64; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:450-456,474-508"
  - claim: "The k=1 L2 BLAS specialization first tries a fused kernel, then dispatches specialized AVX2/AVX512/SVE or generic code; fused dimensions depend on register-budget tuning."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:560-587; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances_fused/simdlib_based.cpp:25-67; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances_fused/simdlib_based_neon.cpp:35-49"
  - claim: "SIMD dispatch intersects selected level, compiled variants and function availability; dynamic mode detects the CPU, static mode follows a compile-time fallback chain. FAISS_SIMD_LEVEL may force a CPU-unsupported compiled level."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/simd_dispatch.h:115-198; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/simd_levels.cpp:195-233,344-354"
  - claim: "Flat k-NN narrows IDSelectorRange to a contiguous span and restores label offsets; IDSelectorArray calls by-index kernels; other selectors use membership checks before computing direct scores."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:313-318,352-357,883-893,917-920,950-959,972-975"
  - claim: "By-index k-NN stops at the first negative or out-of-range listed ID, uses score-only heap admission, and does not deduplicate listed IDs."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:1258-1278,1298-1316"
  - claim: "SearchParameters fields belong to callers; IDSelectorArray borrows its ID buffer, whereas IDSelectorBatch stores a hash set plus Bloom prefilter."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:87-96; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/IDSelector.h:93-129"
  - claim: "Range search keeps strict L2<radius or IP>radius results, returns unsorted per-query slices via lims, and uses fixed temporary blocks to support parallel collection."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ResultHandler.h:580-585,680-688,766-778; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/AuxIndexStructures.h:36-58"
  - claim: "RangeSearchResult owns its arrays by default; allocation converts counts into prefix offsets and requires fresh null result arrays. Result-handler destructors catch FaissException during finalize/merge."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/AuxIndexStructures.cpp:38-56; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ResultHandler.h:629-640,693-703"
  - claim: "Float16 Flat queries use tiled widening for eligible BLAS searches; selectors, small dimensions and other routes widen bounded chunks and invoke Float32 k-NN."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlat.cpp:62-92; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:998-1027,1043-1105"
  - claim: "Generic IVF validates parameter type/readiness/nprobe, clamps nprobe to nlist, supports code budgets in modes 0/3 and makes ensure_topk_full a soft post-selector budget; iterable lists and store_pairs impose additional restrictions."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:442-451,549-598,769-787; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.h:96-120"
  - claim: "Sequential Flat partitions queries over at most min(nx,max_threads) workers; IVF offers four parallel modes, per-worker scanners and captured exceptions rethrown after OpenMP regions. DistanceComputer requires one instance per thread."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:300-323,341-362; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.h:229-240; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:611-619,883-887; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/DistanceComputer.h:18-28"
  - claim: "Generic BLAS checks interruption after each query tile; IVF mode 0/3 checks after each query. InterruptCallback::check calls want_interrupt without its own lock, while is_interrupted locks."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:419-422,512-515; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:750-795; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/AuxIndexStructures.cpp:218-240"
  - claim: "Installed FAISS CPU 1.16.0 passes 180 exact integer diagnostic cases with complete tie-aware IDs/distances, poisoned padding, selector sets, strict ranges, reservoir capacity crossing and two-thread large-database fixtures."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f4-search/cpu-oracle-command.json; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f4-search/cpu-oracle-result.json: exit_code=0; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f4-search/cpu-oracle-summary.json; /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/f4-search/search_oracle_probe.py"
  - claim: "On the logged common-offset fixture, direct L2 top-3 is IDs [4,3,2] with scores [0,1,4]; forced BLAS returns IDs [0,1,2] with all scores zero, despite independent squared distances [16,9,4,1,0,256]."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f4-search/cpu-oracle-summary.json: characterizations/common_offset_cancellation; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f4-search/cpu-oracle-output.txt"
  - claim: "The logged nonfinite fixtures return no NaN-query neighbors, omit NaN scores and positive-infinite L2, retain positive-infinite IP, and omit negative-infinite IP; missing slots use finite score extrema."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f4-search/cpu-oracle-summary.json: characterizations/nonfinite; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f4-search/cpu-oracle-output.txt"
  - claim: "BLAS cancellation calls for input-scale absolute error bounds; universal relative-distance bounds or universal smallest-ID tie promises do not follow from these paths. Shared mutable settings/parameters need caller coordination."
    evidence_level: E3
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:497-505,705-708,839-848; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ResultHandler.h:216-222,281-286; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/simd_levels.cpp:226-232; derivation below"
---

Summary:
- E2 search separates score computation from metric-oriented selection and result storage.
- E2 Flat emits squared L2 ascending or IP descending with finite-extrema/-1 padding.
- E2 k=1, heaps and reservoirs have different work/storage paths; admission is score-strict.
- E2 this checkout switches at nx*d=128000 and also has an earlier database-parallel path.
- E2 batching enables BLAS reuse and bounded temporary matrices; small dimensions may fuse top-1.
- E2 selector representation changes traversal, cost and borrowed-buffer lifetime.
- E2 ranges are strict and unsorted; IVF budgets and parallel modes have explicit restrictions.
- E0 180 exact CPU cases completed with seed 2026111204; nonfinite/cancellation outcomes are separate.
- E3 numerical routes and boundary ties require explicit comparison contracts.
- Needs independent claim audit. No fixes, parity/T3 disposition or GPU execution. CUDA/HIP NOT EXECUTED.

Paths in prose are relative to source_root; CPU logs/build paths resolve under root STATE
(/Users/kuroyami/TuboxLabProject/ellips/.agentic). The installed oracle is a separate
1.16.0 binary, advertising OPTIMIZE DD ARM_NEON MAC_METAL; no checkout compilation or
binary/source identity is claimed. Only CPU IndexFlat was executed; no E1 is claimed.

E2 data/control flow: IndexFlat.search -> knn_{L2sqr,inner_product} -> selector fast path
or database-parallel override -> generic result-handler dispatch -> direct/BLAS score
kernel -> begin/add/end -> caller score/label buffers (IndexFlat.cpp:29-58;
utils/distances.cpp:872-979). Extra metrics dispatch separately (:47-58); the optimized
L2/IP route is not a promise that every metric/index supports every search option.
Input is compact row-major float32; caller allocates n*d inputs and n*k outputs
(Index.h:37-47,206-223). The raw API has no array-capacity parameter. Python validates
dimension, k and supplied output shapes (python/class_wrappers.py:644-658); its nearby
padding doc says +/-Inf (:634-641), while these CPU Flat handlers use finite extrema.

E2/E3 selection WHY: the worst retained score stays at the heap root, so admitting a
better candidate costs logarithmic adjustment rather than sorting every database row
(ordered_key_value.h:39-78; Heap.h:107-151). Reservoirs amortize selection by appending
cheaply and partitioning larger buffers, then recover sorted k results at the end;
the capacity's multiple of 16 is explicitly for SIMD alignment (ResultHandler.h:413-458,
484-485). Threshold 100 is a tuning choice visible in code, not a proven optimal value.
Top-1 avoids heap maintenance (ResultHandler.h:208-228). Strict score admission can keep
an earlier encountered boundary tie; cmp2 orders already retained ties. For L2 heaps
that final order favors smaller IDs, and IP heaps the reverse ordering, but selector
array order, reservoir partitioning, fused reductions and segment merges can change
which equal-score boundary rows survive (distances.cpp:1242-1318,839-853). Compare all
selected IDs to independent truth and require every strictly better row, allowing valid
boundary ties; do not validate only a first ID. Invalid/repeated selector-array IDs are
source-mapped above, not executed contract cases. Out-of-domain/reversed ranges are also
unprobed; the fast path subtracts clipped endpoints without a nonnegative-span check
(distances.cpp:883-888,950-955), so this report grants no malformed-range safety promise.

E2 batching/BLAS WHY: generic BLAS computes an sgemm dot-product tile and immediately
feeds selection; it allocates bs_x*bs_y floats rather than nx*ny scores (distances.cpp:
380-419,442-446). L2 additionally owns query norms and, unless provided, database norms
(:447-456). Sequential processing checks selectors before computing a score. An empty
database is deliberately routed through per-query begin/end so every output slot gets
neutral padding; BLAS would return before initialization (:637-645). Database-parallel
processing addresses too few queries to occupy workers (:710-711), allocating O(nt*nx*k)
local results and per-segment dot-product tiles (:731-777); its earlier dispatch means
the nominal BLAS threshold alone does not determine arithmetic. Range search uses the
generic driver without the k-NN range/array fast paths (:1113-1138), so any retained
selector forces direct processing. Float16 has no half-precision result contract: eligible
queries widen tile by tile; fallback chunks target roughly 8 MiB, rounded to tile multiples
(:998-1027). Very large dimensions can exceed that target because at least one tile is kept.

E2/E3 precision WHY: direct L2 subtracts first; BLAS subtracts large norm/dot quantities.
With u=2^-24, gamma_m=m*u/(1-m*u), ordinary round-to-nearest normal arithmetic bounds
dot error by gamma_(2d)*sum(abs(x_j*y_j)). Let A=sum(x_j^2), B=sum(y_j^2),
P=sum(abs(x_j*y_j)). Accounting for norm/dot accumulation and final addition/subtraction
gives a conservative absolute L2 bound gamma_(2d+3)*(A+B+2P), conditional on that arithmetic
model, no overflow/underflow, and an established BLAS/compiler route. It is an E3 design
derivation, not a universal runtime guarantee; source uses imprecise vectorization pragmas
(simd_impl/distances_autovec-inl.h:27-66). Dividing by true L2 near zero makes the relative
bound unbounded. The clamp handles negative roundoff, not lost positive differences.
The E0 fixture has d=33, q_j=65536, and database first-coordinate offsets [4,3,2,1,0,16].
Direct scores equal math; forced BLAS returns six zeros, losing the exact nearest row
from top-3. All six IDs/scores and errors are captured, with no fitted/widened tolerance.
The 180 exact cases instead use small integer coordinates: all products, norms and
squared-difference sums remain integers below 2^24 in every accumulation order, proving
a zero error bound for these finite fixtures. This proof does not extend to nonfinite
values or the common-offset norm/dot cancellation fixture.

E2/E3 NaN/limits: ordinary comparisons reject NaN; strict admission rejects scores equal
to the neutral sentinel and scores worse than it (ordered_key_value.h:46-78;
ResultHandler.h:216-222,281-286,413-422). Thus mathematical infinity handling is not implied
by padding documentation. The E0 nonfinite outcomes are observations of two configured
routes, not an all-index nonfinite contract. Raw Flat rejects k<=0 and null range-result
objects (IndexFlat.cpp:37,102), but has no explicit positive upper k cap or blanket
nonfinite validation. Large k consumes caller output memory and reservoir/segment scratch;
size products, FINTEGER BLAS conversions, negative raw n and extreme dimensions were not
executed or proven safe. Range arrays are allocated/owned by RangeSearchResult; counts
become prefix sums. Fixed temporary blocks support several parallel query strategies
(AuxIndexStructures.h:54-58). Results are unsorted; no top-k truncation applies.
Destructor catches cover FaissException specifically, not every C++ allocation exception.

E2/E3 parameters/threading/errors: per-call selectors and IVF nprobe/max_codes avoid
changing index defaults, while ownership remains external. IVF max_empty_result_buckets
is explicitly a recall/work heuristic (IndexIVF.h:112-116), and ensure_topk_full scans
whole lists so excluded rows do not consume its soft budget (IndexIVF.cpp:769-787).
It gives candidates a chance, not a proof of k valid neighbors. Generic IVF rejects
selector+store_pairs, unsupported iterator/budget combinations, wrong parameter type
and unsupported budget modes at the cited checks. Mode 0 slices queries; mode 3 uses
finer query parallelism; modes 1/2 parallelize lists/both (IndexIVF.h:229-240). Scanners
and handlers are worker-local; inputs/selectors are borrowed through the synchronous call.
DistanceComputer also borrows its query until computations finish (DistanceComputer.h:26-28).
OpenMP exceptions are captured and rethrown, unlike an uncaught cross-thread exception
that would terminate (IndexIVF.cpp:611-616,883-887). Generic BLAS checks after a query tile;
shown sequential/database-parallel loops have no InterruptCallback check (:286-363,710-855).
There is no uniform cancellation-latency promise. Callback mutation/lifetime and its
thread-safe want_interrupt are caller concerns (AuxIndexStructures.h:142-159).
Global distance/SIMD settings and IVF statistics mutate shared state (distances.cpp:705-708;
simd_levels.cpp:226-232; IndexIVF.cpp:518-525). Internal workers do not establish universal
safe concurrent search/add/reset or setting mutation; no race/TSan/performance test ran.

E0 reproduction: exact argv/environment/hashes are in logs/f4-search/cpu-oracle-command.json
and cpu-oracle-result.json (exit 0); full outputs in cpu-oracle-output.txt and a readable
family/outcome summary in cpu-oracle-summary.json. Probe file is build/f4-search/search_oracle_probe.py.
Families: 48 handler, 48 poisoned-empty, 8 zero-query, 16 strict-range-boundary, 48 selector
k/range, 8 reservoir over-capacity and 4 two-thread large-database cases. Configurations use
thresholds 0/2^30, tiles 3/19, d=3/33, k=1/5/99/100/101/143 and nb=0/137/637/10021.
These configured inputs match source dispatch conditions; actual internal route tracing
was not performed. Existing source/tests were untouched; no GPU API/device test occurred.
The earlier 172-case receipt/output is retained under initial-172-*; the final source hash
and 180-case receipt are authoritative. Comparison to elips' true L2/negative IP,
up-to-k native results and inclusive ranges requires explicit adaptation (elips-search.md
header); this report provides reference semantics only and grants no T3/parity disposition.
