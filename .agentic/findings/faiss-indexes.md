---
agent: f2-indexes
phase: 2
status: needs-verify
source_commit: f777f7d82d30a444febaa29654296738d85b3f7a
source_root: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss
claims:
  - claim: "Float indexes use compact row-major float32 vector/score batches, int dimensions and signed int64 labels/counts; binary indexes form a separate byte-input/int32-score hierarchy with dimensions divisible by eight."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:37-47,99-127; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinary.h:29-45; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinary.cpp:19-23"
  - claim: "Plain IndexFlat stores original float rows in FlatCodes storage, dispatches exhaustive metric scans and supports range/reconstruction; FlatCodes removal compacts positional IDs and reset clears or detaches its code storage."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlat.cpp:26-58,96-115,318-332; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlatCodes.cpp:28-55,61-89"
  - claim: "IVF separates Level1Quantizer/coarse assignment, inverted-list ID/code storage and subclass scanners; training runs coarse training and an optional raw/residual encoder before marking the index trained."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.h:27-47,202-248; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:318-323,365-414,1543-1575"
  - claim: "IVFFlat stores raw rows with by_residual=false; IVFPQ stores product codes, and IVFSQ supports raw/residual scalar codes with decoded approximate scoring rather than original-vector truth."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVFFlat.h:20-35; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVFFlat.cpp:39-57,100-123,172-188; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVFPQ.h:31-56; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexScalarQuantizer.h:60-85"
  - claim: "IVF k-NN validates IVF parameter type, clamps nprobe to nlist, passes nested quantizer parameters and scans preassigned lists; scan budgets and range empty-bucket stopping are explicit work/recall controls."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:444-486,590-619; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.h:96-122"
  - claim: "IVF direct maps distinguish no map, sequential Array and arbitrary-ID Hashtable; Array rejects explicit IDs/removal, Hashtable removal requires IDSelectorArray, and NoMap removal scans and compacts lists without renumbering surviving stored IDs."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/invlists/DirectMap.h:35-82; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/invlists/DirectMap.cpp:109-113,155-230; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:1184-1198,1385-1394"
  - claim: "HNSW owns routing levels/offsets/neighbors separately from sequential storage; add first appends storage then invokes this checkout's deterministic forward/reverse-link construction, while graph training delegates only to storage."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexHNSW.h:27-38,69-73; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/HNSW.h:113-148; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexHNSW.cpp:197-207,316-354,407-413,562-595"
  - claim: "HNSW query flow is greedy upper-layer descent then bounded/unbounded level-zero exploration with efSearch controls; selectors filter results while rejected nodes remain traversal routes, and range search uses the same approximate traversal."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/HNSW.cpp:1571-1595,1752-1794; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexHNSW.cpp:512-545; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/HNSW.h:55-60"
  - claim: "NSG builds once over initially empty storage from a supplied KNN graph, storage search or NNDescent; pruning caps degree, reciprocal links use node locks, and tree growth attaches unreachable nodes before graph search."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexNSG.h:24-47; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexNSG.cpp:119-164,191-242; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/NSG.cpp:340-383,424-443,537-557"
  - claim: "NNDescent joins neighbors of each node to improve a KNN graph, then searches a seeded candidate pool; repeated add rebuilds over all storage. Ordinary build requires n>100 and L>=K; its optional deterministic route has different bounds and ignores S/R/L."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/NNDescent.cpp:200-214,435-467,474-523; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexNNDescent.cpp:161-198; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/NNDescent.h:141-159"
  - claim: "BinaryFlat scans complete bit rows with Hamming heap/counting selection and defaults to EXACT_TOPK; removal shifts positional IDs. Binary range semantics are strict integer distance<radius."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinaryFlat.h:22-34; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinaryFlat.cpp:33-114; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinary.h:142-150"
  - claim: "BinaryIVF trains binary centroids through float clustering/bit conversion, stores full bytes and arbitrary IDs in lists, and reuses direct maps. k-NN accepts IVF parameters but rejects selectors; range search rejects all parameters."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinaryIVF.cpp:70-105,128-174,178-180,278-347,546-564"
  - claim: "BinaryHNSW defaults to owned BinaryFlat storage, shares HNSW link construction, validates HNSW query parameters and converts internal float distances back to int32; reset/reconstruction delegate to storage."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinaryHNSW.cpp:50-100,129-165"
  - claim: "BinaryHash uses leading bits for buckets and enumerates up to nflip hash-bit changes; MultiHash unions deduplicated candidates from consecutive bit blocks and scores their full Hamming distance in owned BinaryFlat storage."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinaryHash.cpp:43-74,170-205; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinaryHash.h:83-96; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/binary_hamming/IndexBinaryHash_impl.h:105-138,146-200"
  - claim: "BinaryFromFloat maps bits to {-1,+1} and delegates storage/search; it converts float scores to Hamming with (d-IP)/2, L1/2 or squared-L2/4, without adding missing optional binary methods."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinaryFromFloat.cpp:24-103; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinaryFromFloat.h:26-55; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinary.cpp:40-65"
  - claim: "Refine requires children with equal dimensions/metric/count and matching positional labels; it trains/adds/resets both, retrieves floor(k*k_factor) base candidates, recomputes child scores and sorts L2/IP results. Reconstruction uses the refinement child."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexRefine.cpp:24-58,61-139,211-212,255-271"
  - claim: "Refine range search scales the base radius, recomputes candidate scores and strictly filters by the final radius/orientation; widening is metric-dependent and cannot recover candidates absent from the base result set."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexRefine.cpp:159-208"
  - claim: "PreTransform composes dimension-compatible transforms, trains untrained stages using outputs of preceding stages, applies the chain before child operations and reverses it for reconstruction; reverse transforms may be unsupported or approximate."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexPreTransform.cpp:46-50,62-119,122-166,183-203,220-250; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/VectorTransform.h:58-60; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/VectorTransform.cpp:324-330"
  - claim: "IDMap requires an empty child, rejects ordinary add, maps child positions to application IDs and translates selectors/removals. IDMap2 adds a reverse map; duplicates overwrite reverse entries while consistency requires a bijection, and inherited reset clears only the forward map."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIDMap.cpp:52-77,106-123,172-225,247-295,335-343,382-426; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIDMap.h:99-131"
  - claim: "Shards train all children on the same data, partition additions, run every query on every shard and merge metric-oriented top-k results. successive_ids shifts nonnegative labels by cumulative shard counts, allows only a single initial add and forbids explicit IDs/removal."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexShards.cpp:28-37,87-108,113-203,207-275"
  - claim: "Replicas duplicate training/additions/explicit IDs/removals across children, partition query rows and reconstruct through the first child; synchronization checks equal dimensions/metric/training/count, while search rejects per-call parameters."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexReplicas.cpp:79-139,146-218"
  - claim: "ThreadedIndex's interface is explicitly not thread-safe; managed children belong to their worker. runOnIndex waits for all futures and aggregates errors, destruction stops workers before optional child deletion, and reset sets wrapper is_trained=false even if children retain training."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ThreadedIndex.h:18-43,65; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ThreadedIndex-inl.h:26-42,121-158,162-165,175-193"
  - claim: "Serialization dispatches recognized concrete types and recursively persists graph storage/wrapper children; readers take child ownership and rebuild IDMap2 reverse maps. Shards/replicas have no writer branches and reach unsupported-type errors."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/index_write.cpp:518-525,764-769,857-965,1002-1013,1321,1420-1496; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/index_read.cpp:2450-2452,2541-2569,2679-2692,2790-2819,3707-3729; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f2-indexes/io-dispatch-map.txt"
  - claim: "Heap result handlers use strict score admission, ID tie comparators and -1/finite score-extreme padding; these do not establish a universal equal-score ID subset or identical padding across all families. NNDescent rejects candidate pools larger than ntotal."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ResultHandler.h:280-287; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/ordered_key_value.h:39-78; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/Heap.h:339-341; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/NNDescent.cpp:114-119,481-490"
  - claim: "For IVFFlat, all-list probing is exhaustive only if coarse search returns every list containing assigned data and scanning has no stopping/filter budget. Lossy codecs or approximate candidate selection remain separate error sources; refinement changes scores only within the retrieved candidate set."
    evidence_level: E3
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.h:202-220; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:444-486; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVFFlat.cpp:100-123; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexRefine.cpp:101-139"
  - claim: "External mutation/lifetimes and mutable query parameters need caller isolation; internal workers do not imply atomic multi-child updates or universal concurrent API safety."
    evidence_level: E3
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexHNSW.h:69-70; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexRefine.cpp:48-52; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIDMap.cpp:172-216; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ThreadedIndex.h:18-31"
---

Summary:
- E2: storage, candidate selection, scoring, labels and transforms are independently composable layers.
- E2: plain Flat is exhaustive; IVF and graph traversal restrict candidates; coded storage changes scoring.
- E2: HNSW supports incremental additions; NSG builds once; NNDescent rebuilds after another addition.
- E2: binary indexes use full bit rows/Hamming, distinct score types and family-specific optional APIs.
- E2: Refine, PreTransform and IDMap preserve different positional/vector-space contracts.
- E2: shards split vectors and merge hits; replicas duplicate vectors and split query batches.
- E2: ownership flags, worker confinement and persisted derived state are part of the architecture.
- E3: exhaustive candidates, exact stored values and score ordering must be assessed independently.
- Source understanding only; pending independent audit. No runtime, GPU, compile or parity claim.

## Scope and reading convention

FAISS citations resolve against `source_root` at the recorded commit. Targeted definitions
and call graphs only: no FAISS source/tests/build/cache changes, CPU diagnostic or GPU call.
CUDA/HIP NOT EXECUTED; no E1 GPU claim. Elips Phase1 reports provide context only; no T3
exception, implementation or parity gate. Detailed codecs/training/search/IO have other
Phase2 reports. Architecture statements below are E2 unless E3 is stated.

## Families, state and control flow

| Family | State, training/add path and query flow | Why this structure exists |
|---|---|---|
| Plain Flat | `code_size=4*d`, contiguous original rows; default training no-op; append/scan with metric dispatch, optional selectors and subset scoring. | Exhaustive original-row baseline; compact batches support optimized distance kernels (`IndexFlat.cpp:26-58,119-134`). |
| IVF | Borrowed/owned coarse Index, posting lists with parallel IDs/fixed-size codes, optional DirectMap. Coarse train → encoder train; assign → encode → list append; quantize query → prefetch → scan. | Coarse partition avoids visiting every vector; `nprobe` relaxes the non-exhaustive restriction (`IndexIVF.h:202-248`). |
| IVF storage variants | IVFFlat retains raw rows; PQ/SQ codecs train and encode raw/residual values as supported. Scanner owns per-query/list scoring state. | Candidate reduction and compressed scoring can be chosen separately; residual reconstruction adds the centroid when needed (`IndexScalarQuantizer.cpp:400-420`). |
| HNSW | Sequential Index storage plus int32 graph neighbors, levels, offsets, entry/max level; storage training only. Add storage first, then level-bucket/snapshot forward links and regrouped reverse links. | Sparse exponentially distributed upper layers route queries before a larger level-zero search; `M`, `efConstruction`, `efSearch` trade links/work for candidate quality (`impl/HNSW.cpp:62-90,1752-1794`). |
| NSG | Flat/PQ/SQ storage plus shared final int32 graph, entry point and R/L/C/search_L. Empty-storage KNN build → candidate pruning → reverse links → connectivity repair; bounded graph search. | Degree cap and occlusion pruning retain useful directions; tree growth makes previously unreachable nodes accessible (`impl/NSG.cpp:424-443,537-557`). |
| NNDescent | Storage plus temporary neighbor pools and final `ntotal*K` int adjacency. Random initialization → repeated local joins/update → compact graph; seeded query candidates expand neighbors. | A neighbor's neighbors supply candidates without exhaustively constructing every pair; repeated add trades rebuilding work for a refreshed graph (`impl/NNDescent.cpp:200-214,435-523`). |
| BinaryFlat | `ntotal*d/8` bytes; exhaustive Hamming scan, heap or counting selection, optional approximate top-k mode. | Binary distances have integer bounded values, enabling counting selection as an alternative to heaps (`IndexBinaryFlat.h:22-34`). |
| BinaryIVF / HNSW | Full bit storage with coarse lists/direct maps or HNSW graph respectively. IVF clusters bit-decoded floats then thresholds centroids; HNSW trains/appends its child. | Reuse partition/graph routing while preserving binary input and integer Hamming output (`IndexBinaryIVF.cpp:305-347`; `IndexBinaryHNSW.cpp:72-165`). |
| BinaryHash / MultiHash | Leading-bit buckets or several consecutive bit-block maps; enumerate nearby hash keys and score full codes, deduplicating multi-map candidates. | Hash-bit locality reduces candidate work; increasing `nflip` visits more buckets (`impl/binary_hamming/IndexBinaryHash_impl.h:105-138,163-200`). |
| BinaryFromFloat | Borrowed float Index and bounded conversion buffers; train/add/query map bits to signs, then rescale scores. | For sign vectors, each differing bit contributes squared-L2=4, L1=2, and reduces IP by 2, hence the documented Hamming conversions (`IndexBinaryFromFloat.cpp:63-103`). |
| Refine / RefineFlat | Two equal-count, equal-dimension/metric indexes; add/train/reset both; base candidates → refinement DistanceComputer (Flat subset kernel for RefineFlat) → top-k. | Spend accurate scoring work on an expanded candidate set; RefineFlat owns original rows so scores can use them (`IndexRefine.cpp:24-139,255-271,325-342`). |
| PreTransform | Ordered borrowed transforms plus child Index; dimension chain determines outer d. Train stages on preceding outputs; apply for add/search, reverse for reconstruction. | Vector preprocessing is reusable around different children; scores describe the transformed space (`IndexPreTransform.cpp:46-50,62-166,183-250`). |
| IDMap / IDMap2 | Forward application-ID vector; IDMap2 also has an ID→position hash map. Append via child positional add, translate query labels/selectors, compact after removal. | Separate stable application labels from movable storage positions; reverse map buys direct reconstruction (`IndexIDMap.cpp:114-123,220-224,278-295,404-426`). |
| Shards / Replicas | ThreadedIndex children; shards count total=sum children and merge each child's sorted hits; replicas require matching count/training/metric/dimension and distribute query rows. | Shards partition storage capacity; replicas distribute query work against duplicated data (`IndexShards.cpp:87-108,172-275`; `IndexReplicas.cpp:161-218`). |

## Optional API and identity boundaries

`child` delegates and can throw; `base throw` means no named-class override, so the base
raises `FaissException` (`Index.cpp:46-73`; `IndexBinary.cpp:40-65`). Training/reset are independent states.

| Family | Explicit IDs | Range | Remove | Reconstruct | Reset |
|---|---|---|---|---|---|
| Plain Flat / BinaryFlat | base throw | scan | compact; later positions shift | exact stored row/code | clear data, retain training |
| IVF / BinaryIVF | stored IDs; DirectMap rules | probed lists; scanner-dependent | DirectMap/list rules | direct map for key; offset/bulk paths also exist | clear maps/lists, retain training |
| HNSW / BinaryHNSW | base throw | HNSW graph / binary base throw | base throw | child | clear graph+child; graph parameters retained |
| NSG / NNDescent | base throw | base throw | base throw | child | clear graph+child; NSG also clears is_built |
| BinaryHash / MultiHash | Hash supports / MultiHash base throw | bucket candidates | base throw | base throw | clear buckets; MultiHash also clears child |
| BinaryFromFloat | base throw | base throw | base throw | base throw | child |
| Refine | base throw | refine base candidates, strictly filter rescored results | base throw | refinement child | both children |
| PreTransform | child | transformed-query child | child | child then reverse chain | child, transforms retained |
| IDMap / IDMap2 | required; ordinary add throws | translate child IDs | translated selector, then compact map | base throw / reverse-map child | child+forward map; inherited reset does not clear IDMap2 reverse map |
| Shards | only successive_ids=false | base throw | only successive_ids=false, then child | base throw | child reset; wrapper training=false |
| Replicas | every child | base throw | every child, assert equal counts | first child | child reset; wrapper training=false |

E2: graph rows follow `IndexHNSW.h:69-99`, `IndexNSG.h:54-72`, `IndexNNDescent.h:44-60`,
`IndexBinaryHNSW.cpp:72-165`; wrapper rows follow header overrides and cited implementations.
IVF does not renumber stored labels during removal. `ntotal` counts accepted add inputs,
including assignments of -1 that were not put in a posting list (`IndexIVF.cpp:371-414`),
so unconditional `ntotal=sum(list_sizes)` is not a universal invariant. IDMap2 requires
unique labels for bijective reverse lookup; construction/add do not reject duplicates.

E2: L2 means squared L2 and IP is larger-is-better (`MetricType.h:21-24`). Range uses
strict score orientation; Refine's radius scaling must widen the appropriate metric.
Heap ties compare IDs, but admission can reject equal scores: full tie-aware result sets
must not assume a universal chosen ID at the boundary. Missing heap hits use -1 plus
finite score extrema. NNDescent's candidate pool `max(search_L,k)` must be <=ntotal
(`impl/NNDescent.cpp:114-119,481-490`); base padding documentation alone does not prove
all families accept k>ntotal. `IndexFlat1D` is a named exception returning L1 magnitudes,
and requires a current sorted permutation (`IndexFlat.h:222-244`).

## Composition, ownership, errors and threading

E2: Refine candidates must address the refinement child's matching positions. Wrapping
an arbitrary-label child directly does not satisfy that requirement merely because counts
match; source checks labels in [-1,ntotal) (`IndexRefine.cpp:104-105`). PreTransform
forwards child parameters directly or unwraps `SearchParametersPreTransform.index_params`
(`IndexPreTransform.cpp:171-174`). Refine unwraps base parameters; IDMap preserves concrete
parameter types but temporarily replaces `sel` through const_cast/RAII (`IndexIDMap.cpp:172-216`).
Shards forwards the same params pointer to every child; replicas rejects params entirely.
`IndexShardsIVF` shares coarse assignment/centroids across compatible IVF children and
uses search_preassigned; its query path does not forward params into that child call
(`IndexShardsIVF.cpp:57-84,120-152,163-219`).

E2: C++ constructors generally borrow passed children (`own_fields=false`); allocated
concrete graph/refinement/binary storage sets ownership. IVF separates quantizer ownership
from `own_invlists`; ThreadedIndex uses `own_indices=false` by default and joins workers
before deletion. PreTransform owns both chain and child when own_fields=true; Refine has
separate base/refinement flags (`IndexPreTransform.cpp:53-59`; `IndexRefine.cpp:242-247`;
`IndexIVF.h:43,223-225`; `impl/ThreadedIndex-inl.h:26-42`). Query/output buffers and
SearchParameters remain caller-owned. Transform application returns owned scratch except
the empty-chain alias; callers release only transformed allocations (`IndexPreTransform.cpp:122-135,188-189`).

E2: concrete failures include untrained add, missing graph storage, wrong query-parameter
types, unavailable optional methods, incompatible dimensions/metrics and direct-map modes.
NNDescent ordinary build needs >100 rows; NSG rejects another build/add until reset.
HNSW prohibits concurrent add. Graph searches create per-worker DistanceComputers/visited
tables and capture worker exceptions; IVF assigns different lists to add workers and has
query/list OpenMP modes (`IndexHNSW.cpp:450-485`; `IndexNSG.cpp:76-108`;
`IndexNNDescent.cpp:119-150`; `IndexIVF.cpp:382-405,609-619`; `IndexIVF.h:229-240`).
These internal mechanisms support their algorithms; E3 they do not authorize concurrent
mutation, shared mutable selectors/parameters or atomic sibling updates after a child throws.

E2: seeds are explicit: HNSW levels=12345, insertion permutation=789; NSG construction
=0x0903 and query initialization=0x1234; NNDescent random_seed=2021 with ordinary builder
thread-dependent generators (`impl/HNSW.cpp:62-68`; `IndexHNSW.cpp:156-175`;
`impl/NSG.cpp:115,259`; `impl/NNDescent.h:146-150`; `impl/NNDescent.cpp:261,413`).
This checkout's HNSW forward/reverse phases and optional deterministic NNDescent route
have source intent for reproducibility; neither is an executed determinism claim here.

## Persistence and design implications

E2: Flat writes row codes; IVF writes coarse index/direct map/lists; graph types write
links and recursive storage; PreTransform writes chain+child, Refine two children+k_factor,
IDMap child+forward map. Binary writers have corresponding separate tags. Read paths
take ownership, validate structural sizes/dimensions and reconstruct reverse maps.
HNSW read re-derives similarity orientation from persisted metric type (`impl/index_read.cpp:2673-2692`). HNSW/NSG RNG state is absent from their written graph
fields; NNDescent stores random_seed but not its deterministic-build flag
(`impl/index_write.cpp:360-424`; `impl/NNDescent.h:147-150`). IO flags are family-specific;
skipping storage or PQ symmetric-distance tables can prevent search/build operations
(`index_io.h:39-71`). The writer recognizes concrete types, including NSG Flat/PQ/SQ and
NNDescentFlat; it does not serialize ThreadedIndex shards/replicas as a generic child list.
No round-trip or corrupt-input execution is claimed by this report.

E3: candidate coverage, stored representation, metric magnitude and identity form separate
contracts. A lossy code can remain approximate after visiting every list; exact rescoring
does not create unseen candidates; changing vector space need not preserve original-space
distance. Bias-free orthogonal full-dimension transforms preserve L2/IP mathematically, while
dimensional reduction need not be invertible (`VectorTransform.h:68-94`). These distinctions
explain the compositional architecture and provide later audits with explicit conditional
claims, rather than deriving correctness from a class name or matching control flow.
