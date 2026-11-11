---
agent: f1-core
phase: 2
status: needs-verify
source_commit: f777f7d82d30a444febaa29654296738d85b3f7a
source_root: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss
claims:
  - claim: "Index is a polymorphic vector index: compact row-major float32 batches, float scores, int dimension, signed int64 labels/ntotal, metric type/argument and training state. IndexBinary is a separate byte-input/int32-score hierarchy."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:37-47,99-127; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/MetricType.h:51-52; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexBinary.h:29-45,106-121"
  - claim: "MetricType declares maximum inner product and squared L2; IP and Jaccard are similarity metrics, the other enumerated metrics use the distance orientation. Flat supports extra metrics; the enum does not promise every index supports them."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/MetricType.h:21-58; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlat.cpp:40-58; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/extra_distances.h:117-123"
  - claim: "The mandatory base operations are add/search/reset; base float training is a no-op and defaults to trained, while IVF derives readiness from its quantizer and runs coarse/encoder training before setting is_trained."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:113-127,171,217-223,277; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.cpp:26-28; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:303-309,1543-1575"
  - claim: "Search writes n*k score/label slots and documents -1 missing labels. Flat chooses a min-heap for IP and max-heap for L2; heap padding is finite float lowest/max respectively, rather than infinity."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:206-223; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlat.cpp:39-45; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/ordered_key_value.h:39-78; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/Heap.h:339-341,427-454"
  - claim: "Concrete range-search comparison follows orientation: strict score<radius for distances and score>radius for similarities. The base comment's distance<radius wording is not an IP contract."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:246-250; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ResultHandler.h:684-687,767-774; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/ordered_key_value.h:46-47,69-70"
  - claim: "Sequential FlatCodes IDs are storage offsets and shift after removal; IndexIDMap translates application labels through its id_map, preserving surviving labels while compacting its sub-index/map."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:163-165,184-193; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlatCodes.h:43-46; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlatCodes.cpp:61-80; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIDMap.cpp:114-123,220-224,278-295"
  - claim: "IndexIDMap2 reconstruction uses a reverse label map; additions assign rev_map[label]=offset without rejecting duplicates, and check_consistency requires a bijection. Generic Index does not enforce label uniqueness."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:184-193; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIDMap.cpp:114-123,335-343,382-389,420-426"
  - claim: "Reconstruction can be approximate for lossy indexes; residuals are x-reconstruct(key). Base search_and_reconstruct fills missing reconstructed vectors with all-0xff bytes, commented as NaNs."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:284-310; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.cpp:100-123,174-179"
  - claim: "FlatCodes reset clears owned codes or detaches a view and sets ntotal=0; IVF reset clears direct_map/lists and sets ntotal=0. Neither implementation clears is_trained."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlatCodes.cpp:47-55; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:1385-1388"
  - claim: "SearchParameters is polymorphic, caller-owned and holds an optional selector; IVF parameters override per-call probe/budget controls and forward nested quantizer parameters, with runtime type validation."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:87-96; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.h:96-122; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:444-470"
  - claim: "IDSelector offers membership plus range/array/batch/bitmap and boolean composition: Array/Bitmap/composition borrow buffers or child pointers; Batch copies IDs into a hash set and Bloom prefilter."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/IDSelector.h:20-23,94-155,160-214; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/IDSelector.cpp:73-82,89-112,119-127"
  - claim: "Selector design includes fast paths: Flat can bound a range or directly visit an ID array; sorted ranges expose bounded list spans; contextual selectors receive scan locality with one dynamic_cast per scan and no context path for store_pairs."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/utils/distances.cpp:883-893,950-959; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/IDSelector.h:26-66,70-88; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/IDSelector.cpp:27-69"
  - claim: "Filtered IndexIDMap search/range_search may const_cast caller parameters, temporarily replace sel with a translated selector and restore it by RAII; const search does not imply immutable parameter objects."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIDMap.cpp:172-225,247-264"
  - claim: "Unsupported optional APIs throw FaissException by default, including explicit IDs/removal/reconstruction/range/subset/codec/merge/Dataset methods; base train/add accept Float32 and base search_ex additionally widens Float16 in bounded blocks."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.cpp:30-35,46-73,126-170,192-205,249-254; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:155-160,176-202"
  - claim: "FAISS_ASSERT aborts; FAISS_THROW reports user errors through FaissException with function/file/line. Worker exceptions are aggregated, and the OpenMP helpers capture under a critical section then rethrow after the region."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/FaissAssert.h:24-36,67-99; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/FaissException.cpp:21-46,49-77; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/FaissException.h:62-107"
  - claim: "ThreadedIndex explicitly lacks a thread-safe interface and reserves managed indexes to their owning worker; runOnIndex waits on futures. DistanceComputer requires one instance per thread, and HNSW forbids concurrent add."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ThreadedIndex.h:18-43,64-78; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ThreadedIndex-inl.h:121-133,175-193; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/DistanceComputer.h:14-28; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexHNSW.h:69-70"
  - claim: "IVF internally partitions queries and makes scanners per OpenMP worker; search also updates global indexIVF_stats. There is no generic Index mutex, and the Python SWIG wrapper releases the GIL during native calls."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Index.h:105-127; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:492-525,609-619; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/python/swigfaiss.swig:244-268"
  - claim: "C++ composite ownership is explicit: own_fields controls sub-index/quantizer deletion, own_indices controls ThreadedIndex deletion after worker shutdown. MaybeOwnedVector distinguishes owned storage from views with an optional shared owner. Python wrappers retain selected borrowed dependencies in referenced_objects."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIDMap.h:25-27; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIDMap.cpp:320-323; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexPreTransform.cpp:53-59; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:54-57; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ThreadedIndex-inl.h:26-42; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/maybe_owned_vector.h:24-46,138-149; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/python/__init__.py:245-274,333-379"
  - claim: "Validation belongs to concrete layers: Python search checks dimension/k/output shapes; Flat reconstruct checks only key<ntotal, whereas FlatCodes reconstruct_n checks a nonnegative bounded interval. Python translates native exceptions to RuntimeError/MemoryError."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/python/class_wrappers.py:644-658; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlat.cpp:318-320; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlatCodes.cpp:83-89; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/python/swigfaiss.swig:249-265"
  - claim: "The installed FAISS CPU 1.16.0 oracle passes 218 independent integer-exact scenarios covering L2/IP/L1/Linf, complete tie-aware top-k, finite sentinels, strict range sets, selectors, remove/reconstruct/reset, mapped IDs, IVF all-list search and eight expected error cases."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f1-core/core-oracle-command.json; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f1-core/core-oracle-result.json: exit_code=0; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f1-core/core-oracle-probe.txt; /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/f1-core/core_oracle_probe.py"
  - claim: "Caller isolation of mutating operations, mutable parameters, selector state and borrowed buffers is necessary; internal OpenMP and const methods do not establish universal safe concurrent use. This is a design inference, not an executed race result."
    evidence_level: E3
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexFlatCodes.cpp:28-35,61-80; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIDMap.cpp:172-225; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ThreadedIndex.h:18-31; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:518-525"
---

Summary:
- E2: FAISS indexes vectors and signed integer labels; records/payloads are outside the base API.
- E2: row-major batched float32 input, metric-oriented float scores, independent training/storage state.
- E2: L2 is squared distance; IP is larger-is-better; missing labels are -1 and Flat uses finite score extrema.
- E2: add/search/reset are mandatory; many other methods explicitly throw when unsupported.
- E2: selectors filter IDs during search/removal, with representation-specific speed/lifetime tradeoffs.
- E2: Flat removal shifts positional IDs; IDMap preserves application labels and IDMap2 adds reverse lookup.
- E2: ownership flags/views/wrapper references determine lifetimes; search parameters belong to callers.
- E2/E3: internal workers synchronize their own execution; mutable external state needs caller isolation.
- E0: installed CPU 1.16.0 passes 218 exact, tie-aware contract scenarios, seed 2026111101.
- Source-only report pending independent audit; no source/test fixes, GPU run or parity disposition. CUDA/HIP NOT EXECUTED.

## Purpose, data and control flow

E2: `Index` separates vector storage from algorithms through virtual operations. `d`,
`ntotal`, `is_trained`, `metric_type` and `metric_arg` describe the index; `ntotal` is
the reported vector count, not the largest application label. Inputs/outputs are caller buffers.
The compact `x[i*d+j]` contract explicitly enables optimized batched processing
(`faiss/Index.h:37-47,105-127,184-223`). Base `Index` stores no payload or record map.

E2: the Flat path is `add -> sa_encode -> codes` and
`search -> metric dispatch -> distance kernel -> result handler -> scores/labels`.
Flat stores `sizeof(float)*d` bytes per vector and encodes by copying full input vectors
(`faiss/IndexFlat.cpp:26-27,29-58,323-331`; `faiss/IndexFlatCodes.cpp:28-35`).
IVF illustrates the same interface with trained routing/storage: train the coarse
quantizer and residual encoder; search the quantizer, prefetch selected lists, then
scan them with query-local results (`faiss/IndexIVF.cpp:1543-1575,453-485,609-619`).

E2: generic conveniences compose optional primitives: `assign` discards scores;
`reconstruct_batch/n` call reconstruct; `compute_residual` subtracts reconstruction;
`search_and_reconstruct` searches before reconstruction. Their availability therefore
depends on the concrete primitives (`faiss/Index.cpp:55-57,76-123,174-190`).
They do not turn a search-only index into a reconstructing/removable/codec index.

## Metrics, identity and invariants

E2: score orientation determines the retained threshold and result ordering, rather
than globally negating similarities. The result-handler dispatch chooses top1, heap
or reservoir by k, then CMin/CMax by metric (`faiss/impl/ResultHandler.h:724-749`).
The Python docstring says +/-Inf padding, but the concrete Flat heap implementation
uses +/-FLT_MAX (`faiss/python/class_wrappers.py:635-641`; claim above). E0 confirms
the finite values for the tested Flat metrics/empty indexes and L2 IVF all-list case.
Tie ordering is not promoted to a universal API guarantee: the probe compares the
complete optimal score multiset, eligible/unique IDs and each ID's independent score.

E2: training readiness and database emptiness are distinct. Flat needs no training;
IVF refuses untrained search, checks k>0 and parameter type, and clamps per-call
nprobe to nlist (`faiss/IndexIVF.cpp:440-451`). The documented reset removes elements;
the reviewed FlatCodes/IVF resets retain training. Reconstruct can return a lossy
approximation, and reconstruction keys follow the concrete identity scheme.
`-1` is the missing-result sentinel, not a promise that arbitrary application IDs
are validated. IDMap copies supplied labels; its reverse map overwrites duplicate
keys, while `check_consistency` explicitly checks the bijection.

E2: C++ pointer/size APIs rely on valid readable/writable storage of the specified
extent. Do not infer comprehensive bounds/nonfinite checks from the base interface;
the cited Flat single-key/FlatCodes interval checks and Python shape checks differ.
No negative-key or nonfinite-input execution was attempted in this report.

## Selectors, search parameters and lifetimes

E2: `SearchParameters::sel` selects candidate IDs, not a post-search payload filter.
IVF exposes nprobe, scan budgets, nested quantizer parameters and list context;
HNSW exposes efSearch/relative-distance/bounded-queue controls
(`faiss/IndexIVF.h:96-122`; `faiss/impl/HNSW.h:55-60`). PreTransform unwraps optional
nested index parameters and owns temporary transformed query memory until the
sub-index search finishes (`faiss/IndexPreTransform.cpp:171-191`).

E2: Array membership linearly searches a borrowed array; Flat can use that array
directly. Batch copies a set and uses Bloom negatives to avoid hash lookup. Bitmap
borrows bytes and tests bit `id%8`; a negative signed ID becomes a large uint64 and
fails its range check. Boolean selectors borrow their children. Range is `[imin,imax)`;
`assume_sorted` is a precondition for its bounded-list optimization. Contextual
selectors receive surrounding IDs/position to support prefetch/locality, with an
explicit once-per-scan RTTI cost (`faiss/impl/IDSelector.h:26-66,70-156,160-214`;
`faiss/impl/IDSelector.cpp:23-32,73-127`).

E2/E3: keep borrowed arrays/bitmaps/child selectors and the parameter object alive
through the operation. Flat's stored copy differs from a `MaybeOwnedVector` view:
a view may share an owner or require external lifetime management. Raw `get_xb()`
exposes storage, so mutations/reallocation/reset affect borrowed data pointers
(`faiss/IndexFlat.h:69-71`; `faiss/impl/maybe_owned_vector.h:24-49,138-155`).
Composite C++ ownership flags and Python retained references must be treated as
distinct mechanisms; Python's comments explicitly cite irregular C++ ownership as
the reason for manual retention (`faiss/python/__init__.py:245-252`).

## Error, threading and design rationale

E2: unsupported features return precise exceptions, not silent no-ops; base training
is an explicit exception to that rule. User-error throw macros preserve source
location, while invariant assertions terminate. IVF's comments explain why worker
exceptions must be captured inside OpenMP and rethrown afterwards: otherwise they
cannot cross thread boundaries and terminate (`faiss/IndexIVF.cpp:611-616`).
The reviewed batch reconstruction catches std::exception under a mutex; its
reconstruct_n convenience instead directly calls reconstruct inside its parallel
loop (`faiss/Index.cpp:76-97`), so error handling is not uniform across helpers.

E2: workers own scanner/distance-computer scratch and query slices, not a global
database lock. ThreadedIndex provides runOnIndex scheduling, waits for all futures,
stops workers before optional owned-index deletion and states its own interface is
not thread-safe. Python native calls release the GIL. Filtered IDMap may mutate the
parameters supplied to const search; restoration by RAII is a lifetime/error mechanism,
not mutual exclusion. E3: use separate parameter objects and isolate mutable
selectors/storage/lifecycle operations; concurrent searches were not executed here.

E2/E3 WHY: the source explicitly chooses compact batches for optimization, min/max
comparison traits for flexible metric orientation, per-scan selector dispatch to
amortize RTTI and exploit locality, and Bloom negatives to avoid set lookups.
E3 mathematical rationale: squared L2 preserves nearest-neighbor ranking because
sqrt is increasing on nonnegative distances; normalized dot product equals cosine,
and for unit vectors squared L2=2-2*IP. These derive from the declared metrics, not
an unimplemented cosine enum (`faiss/MetricType.h:29-58`). Optional virtual methods
let storage/search families expose only supported capabilities; caller-owned per-call
parameters allow different search budgets without changing index defaults, subject
to the wrapper mutation caveat. Training state permits reuse of learned routing and
encoders after the reviewed reset implementations empty their data.

## Executed evidence and limits

E0 command: `PYTHONDONTWRITEBYTECODE=1 TMPDIR=/Users/kuroyami/TuboxLabProject/ellips/.agentic/build/f1-core /Users/kuroyami/TuboxLabProject/ellips/.agentic/venv/faiss-oracle/bin/python /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/f1-core/core_oracle_probe.py`
with cwd `/Users/kuroyami/TuboxLabProject/ellips/.agentic/build/f1-core`; exact argv/environment, exit0 and output are retained in the cited absolute logs.
Seed 2026111101; d=3/17; integer components [-5,5]; scores fit float32 exactly
(L2<=1700, |IP|<=425, L1<=170); tolerance zero. The 218 scenarios and boundaries
are enumerated in the probe/log; they include ties and complete result validation.
E2 source is the read-only checkout above; E0 uses installed CPU 1.16.0, not a build
of that checkout. Other metrics/families, arbitrary floats, concurrency, mapped-memory
mutation, allocation failures and GPU behavior are outside executed evidence. No
GPU/device probes ran; CUDA/HIP NOT EXECUTED, no E1 claim, no source/test edits.
