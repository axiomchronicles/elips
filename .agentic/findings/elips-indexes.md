---
agent: a2-indexes
phase: 1
status: needs-verify
claims:
  - claim: Five concrete CPU indexes share the noncopyable Index port: Flat, HNSW, IVFFlat, IVFPQ and IVFScalarQuantizer.
    evidence_level: E2
    evidence: include/elips/index_engine/Index.hpp:18-27; IndexFlat.hpp:26; IndexHNSW.hpp:39; IndexIVFFlat.hpp:26; IndexIVFPQ.hpp:31; IndexIVFScalarQuantizer.hpp:33
  - claim: Flat stores parallel IDs and fp32 rows or quantizer codes, with exhaustive distance/LUT scanning and inclusive range search.
    evidence_level: E2
    evidence: IndexFlat.hpp:53-67; src/IndexFlat.cpp:56-118
  - claim: HNSW owns layered adjacency and tombstones, traverses min/max heaps and rebuilds live records during vacuum.
    evidence_level: E2
    evidence: IndexHNSW.hpp:122-134; src/IndexHNSW.cpp:86-132,246-337
  - claim: IVFFlat stores fp32 postings, IVFPQ encodes residuals, and IVFSQ deliberately encodes raw vectors using a global SQ codec.
    evidence_level: E2
    evidence: src/IndexIVFFlat.cpp:62-71; src/IndexIVFPQ.cpp:56-70,97-109; src/IndexIVFScalarQuantizer.cpp:45-48,76-81
  - claim: Each CPU IVF implementation trains coarse centroids, clamps native nprobe and retains learned training during reset while clearing postings.
    evidence_level: E2
    evidence: src/IndexIVFFlat.cpp:35-47,106,173-179; src/IndexIVFPQ.cpp:46-75,146,203-209; src/IndexIVFScalarQuantizer.cpp:35-52,117,147-152
  - claim: Native IndexFlat reset retains old records, demonstrated by a stale old nearest hit after adding a new-only expected database.
    evidence_level: E0
    evidence: logs/a2-indexes/native-reset-run.txt (exit 1); build/a2-indexes/native_reset_probe.cpp
  - claim: Factory PQ subspace counts can wrap through uint32 narrowing, accepting M=4294967298 for dimension 2 instead of ConfigError.
    evidence_level: E0
    evidence: logs/a2-indexes/factory-count-run.txt (exit 1); src/IndexFactory.cpp:89-91; src/IndexIVFPQ.cpp:37-39
  - claim: Python PyIndex owns integer-label mapping, pads results with -1 and positive infinity, and rebuilds Flat/HNSW to implement reset.
    evidence_level: E2
    evidence: bindings/python/elips_python.cpp:432-502,553-580
  - claim: CPU Flat/HNSW implement snapshot transfer; CPU IVF classes do not implement IndexTransferPort, and GPU IVF clone methods reject a non-transfer CPU index.
    evidence_level: E2
    evidence: IndexFlat.hpp:26,48-51; IndexHNSW.hpp:39,62-65; IndexIVFFlat.hpp:26; IndexIVFPQ.hpp:31; IndexIVFScalarQuantizer.hpp:33; src/gpu_engine/GpuIVFFlatIndex.cpp:229-236; GpuIVFPQIndex.cpp:294-301
  - claim: GpuGraphIndex search delegates to CPU HNSW and search_batch ignores its ef_search parameter; no GPU graph-search execution is established here.
    evidence_level: E2
    evidence: src/gpu_engine/GpuGraphIndex.cpp:115-118,146-157
  - claim: GPU brute-force errors can become empty results, and the hybrid wrapper can then search its CPU child without logging in that path.
    evidence_level: E2
    evidence: src/gpu_engine/GpuBruteForceIndex.cpp:101-117; src/gpu_engine/GpuHybridIndex.cpp:62-68
  - claim: HNSW constructor entropy comes from time, random_device and thread ID, without a seed parameter in the public HnswParams structure.
    evidence_level: E2
    evidence: src/IndexHNSW.cpp:28-38; include/elips/Config.hpp:45-53
---

Summary:
- E2 five CPU families plus six concrete GPU index/wrapper classes are mapped below.
- E0 ELIPS-INDEX-001: native Flat reset leaves stale searchable data; full ID/distance repro fails.
- E0 ELIPS-INDEX-002: factory count narrowing accepts an impossible PQ subspace count.
- E2 native HNSW/GPU reset omission, transfer gaps, raw-span boundaries and fallback paths remain open.
- E2 exact versus exhaustive-quantized behavior is explicit; quantized Flat is not independent truth.
- E2 CPU IVF training clears prior postings; reset retains trained centroids/codecs.
- E2 low-level native indexes require external synchronization and valid/normalized vector inputs.
- E2 Python reset/padding behavior differs from native C++; current tests can conceal that split.
- E2 GPU graph search is CPU HNSW; GPU execution and CUDA/HIP are NOT VERIFIED by A2.
- No source or existing test changed; findings await separate verification and Phase3 classification.

## Scope and interpretation

Source baseline is unchanged from f0d28ee68ac70f0a77fb966775f3b62a61c6da79.
The report uses targeted class/method navigation, not baseline green summaries as correctness
proof. Relative source citations resolve against elips root; artifact paths resolve against
root .agentic. CPU probes link the existing CPU archive built from that unchanged source.
E0 probe inputs and IDs are deterministic and logged; no HNSW entropy or GPU call was invoked.
E2 GPU mapping is a source review only. Metal, CUDA and HIP index paths were NOT EXECUTED by A2.

## Public family and control-flow map

| Family | Owned state and principal flow | Mutation / query / boundary | Evidence |
|---|---|---|---|
| Flat | Parallel RecordID array and fp32 rows; optional shared immutable quantizer replaces rows with fixed-width codes. Raw distance per row or one query LUT plus code gathers; partial_sort ascending. | No training needed; eager first-match remove; up-to-k result; inclusive radius scan; snapshot transfer. Native reset inherited no-op. | E2 IndexFlat.hpp:28-67; IndexFlat.cpp:25-118 |
| HNSW | fp32/code rows, IDs, deleted bitmap, per-node levels, nested adjacency, ID-to-node map, entry point, deleted count and RNG. Greedy upper-layer descent then level-0 beam. | Insert adds bidirectional/pruned connections; delete tombstones remain routing waypoints; vacuum rebuilds live rows. No native reset/range override or public reconstruction. | E2 IndexHNSW.hpp:67-134; IndexHNSW.cpp:86-188,195-378 |
| IVFFlat | nlist coarse centroids; one parallel ID/fp32 posting list per centroid. Train k-means, assign by configured metric; rank centroids and scan selected lists. | Train required; native nprobe clamped [1,nlist]; eager remove; inclusive radius uses same probed lists; reset clears postings, retains training. | E2 IndexIVFFlat.hpp:28-71; IndexIVFFlat.cpp:29-179 |
| IVFPQ | Coarse centroids, unique ProductQuantizer trained on residuals, ID/code postings and total count. Euclidean query residual LUT per list; IP/cosine raw-query LUT plus -dot(query,centroid) offset. | M divides dimension, bits4..8; one byte per subspace even for sub-8-bit code choices; no range override; reset retains centroid/PQ training. | E2 IndexIVFPQ.cpp:29-74,90-111,152-209; IndexIVFPQ.hpp:67-84 |
| IVFSQ | Coarse centroids, unique global SQ8 codec learned on raw vectors, ID/byte postings. One query LUT reused across probed lists. | Dimension bytes per posting; train required; no range override; eager remove and posting-only reset. Residual avoidance has explicit intent comments. | E2 IndexIVFScalarQuantizer.hpp:18-32,66-79; IndexIVFScalarQuantizer.cpp:35-152 |

E2 all native hits are `(RecordID, ordering-normalized distance)` and sorted smaller-first
(Index.hpp:20,45-47). Cosine assumes prior L2 normalization; true L2 and negated IP are
explicit metric intent (vector_engine/Metrics.hpp:10-22). These magnitudes must not be silently
compared to FAISS squared-L2/raw-IP values. Phase3 decides any justified divergence.

E2 approximate versus exact distinctions matter: IVFFlat becomes exhaustive when all lists
are probed, but PQ/SQ and quantized Flat/HNSW score compressed representations. Header
IndexFlat.hpp:18-25 explicitly warns that quantized Flat is not a distance ground-truth oracle.
A source-level matching algorithm is not executed recall evidence in this report.

## Invariants, errors and lifetime

E2 core storage invariants are one ID per fixed-width row/code, and posting total equal to
membership across lists. HNSW adds corresponding entries in IDs/deleted/levels/links and
maps IDs to uint32 node indices (IndexHNSW.cpp:195-211); tombstone count must remain <= IDs.
E2 public dimension is uint16 throughout these classes. HNSW additionally narrows node
count to uint32 and entry point to int (IndexHNSW.cpp:197,214,240-242); large-count guards
are absent in those paths, a static capacity-safety candidate rather than an executed limit.

E2 Flat and IVF add/search validate span dimension, raising DimensionMismatch
(IndexFlat.cpp:14-19,26,58; IndexIVFFlat.cpp:19-24,67,92; IVFPQ.cpp:95,132; IVFSQ.cpp:74,104).
IVF add/search before train raises NotTrainedError (IVFFlat.cpp:64-65,93-94;
IVFPQ.cpp:92-94,133-134; IVFSQ.cpp:71-72,105-106). IVF training rejects empty/non-row-major
input but computes n*dimension and nlist*dimension without checked multiplication
(IVFFlat.cpp:37-40; IVFPQ.cpp:47-58; IVFSQ.cpp:37-41). HNSW add/search have no equivalent
span-length check (IndexHNSW.cpp:195-208,339-344). Index.hpp:41 documents prevalidated write
inputs; the raw native boundary must be distinguished from Collection/Vector validation.

E2 train is a no-op/is_trained true for Flat/HNSW (Index.hpp:29-36). CPU IVF retraining clears
postings intentionally (IVFFlat.cpp:43-46; IVFPQ.cpp:72-74; IVFSQ.cpp:50-52), unlike reset
which retains learned structures. Native range is inclusive `distance <= radius`; unsupported
families throw ElipsError with type_name (Index.hpp:49-59). Radius units follow elips metrics.

E2 storage vectors own their data; input spans are borrowed during calls and copied on add.
Flat/HNSW retain a shared quantizer pointer; IVF PQ/SQ uniquely own codecs. HNSW Probe
borrows query storage for traversal; the rvalue-vector overload is deleted to prevent dangling
queries (IndexHNSW.hpp:79-93). Quantized vacuum actually decodes then re-encodes live codes
(IndexHNSW.cpp:315-326); the earlier no-reencoding comment at272-273 is stronger than the
implementation and needs codec-specific loss/idempotence proof.

E2 CPU index fields and mutators have no internal mutex or lock; headers expose owned
vectors and mutable nprobe (Flat.hpp:61-67; HNSW.hpp:122-134; IVFFlat.hpp:32,65-71;
IVFPQ.hpp:40,74-84; IVFSQ.hpp:39,71-79). Callers must serialize mutation and preserve stable
buffers for reads. This is an ownership/concurrency model, not a verified thread-safety claim.
Shared quantizer retraining or concurrent nprobe writes are separate audit concerns.

E2 exception safety needs review: Flat appends ID before row/code insertion; HNSW appends
parallel metadata before encoding/graph allocation; IVFFlat appends ID before row data.
An allocation/codec exception can leave a partial row or graph (IndexFlat.cpp:27-35;
IndexHNSW.cpp:199-211; IVFFlat.cpp:69-71). No injected allocation failure was executed here.

## Python adapter and factory

E2 PyIndex uniquely owns native Index and a RecordID->int64 map. add creates IDs and stores
labels before native add; add_with_ids accepts caller labels, generating distinct RecordIDs
(elips_python.cpp:415-458,553-558). Search allocates full `(nq,k)` float/int arrays, looks up
labels and pads missing rows with +inf/-1; k0 raises ValueError (460-490). No general public
remove, range_search or reconstruct is registered on PyIndex (3046-3072). nprobe only exists
for IVF, rejects zero in Python, while native IVF clamps zero (510-521 vs IVF search clamp).

E2 PyIndex reset rebuilds Flat/HNSW and clears labels, while IVF calls native reset
(493-501,563-580). That workaround explains why Python reset tests do not exercise the
broken native Flat reset. Python array shape checking occurs at as_rows (533-550), but
no normalization/finiteness check is performed there or add/search. Metrics.hpp:12 assumes
normalized cosine input; the public array API preprocessing contract needs adjudication.
Shared Vector overflow/dimension boundaries reported by A1 are not duplicated as A2 fixes.

E2 string factory grammar is Flat, HNSW<M>, IVF<nlist>,Flat / PQ<M> / SQ8
(IndexFactory.cpp:59-98). Config-driven Database factory selects CPU Flat/HNSW, optional
trained quantizer, or GPU brute-force/hybrid based on policy/build mode (22-35,100-119).
Malformed strings raise ConfigError. Counts parse as size_t, but PQ M narrows unchecked
at89-91. Native nlist0 silently becomes1 (IVF constructor std::max), a documented code
behavior whose desired API treatment is still pending the capability audit.

## Snapshot and GPU wrapper surface

E2 IndexTransferPort is a separate snapshot interface, not disk serialization. Flat/HNSW
implement it; snapshot vectors are owned fp32 interchange rows and compressed payloads
may carry codec codes (IndexSnapshot.hpp:26-55; Flat.cpp:121-149; HNSW.cpp:382-423).
Flat import validates metric/dimension/payload width, copies raw vectors or re-encodes with
the receiver's codec (153-182). HNSW import validates then rebuilds graph from vectors,
not saved adjacency/RNG state (427-461); topology/approximate ranking is not guaranteed
bit-identical by this format. Full persistence safety is the A5 report's scope.

E2 CPU IVF classes lack IndexTransferPort. GPU IVF import/export type-check that port and
return IndexBuildFailed when absent (GpuIVFFlatIndex.cpp:215-236;
GpuIVFPQIndex.cpp:280-301). Therefore a direct CPU-IVF-to-corresponding-GPU clone is an
unimplemented surface gap, not a round-trip that was verified here.

| GPU index/wrapper | Principal state/path | Evidence; execution status |
|---|---|---|
| GpuBruteForceIndex | Borrowed backend reference, host rows/IDs plus owned device buffer; backend distance/top-k dispatch, errors yield empty hits; destructor frees buffer. | E2 GpuBruteForceIndex.hpp:57-64; cpp:26-117; NOT EXECUTED by A2 |
| GpuGraphIndex | Host rows/IDs/map, CPU HNSW and device graph_data buffer. search is CPU HNSW; batch loops it and ignores ef_search. | E2 GpuGraphIndex.hpp:61-71; cpp:115-118,146-157; NOT GPU-EXECUTED by A2 |
| GpuIVFFlatIndex | Borrowed backend, unique IvfIndexState; inserts/removes through state, coarse probing and ranked candidate path. | E2 GpuIVFFlatIndex.hpp:71-76; cpp:24-41,130-149; NOT EXECUTED by A2 |
| GpuIVFPQIndex | Borrowed backend and unique IVF state; CPU decoded PQ candidates, up-to-4k candidate reranking through backend distance/top-k. | E2 GpuIVFPQIndex.hpp:61-70; cpp:37-70,161-224; NOT EXECUTED by A2 |
| GpuHybridIndex | Owns CPU and GPU children chosen by algorithm; writes CPU then GPU, and silently takes CPU search when GPU is empty but populated. | E2 GpuHybridIndex.hpp:56-57; cpp:14-68; NOT EXECUTED by A2 |
| GpuDistributedIndex | Owns child GPU indexes; replicate/shard mode, atomic round-robin selector; replicate reads one child, shard reads all then merges. | E2 GpuDistributedIndex.hpp:15-62; cpp:45-117; NOT EXECUTED by A2 |

E2 GpuIndex adds expected<GpuError> batch/build/clone APIs and backend/device-byte metadata
(GpuIndex.hpp:20-44). Index single-search still returns an ordinary vector; error-to-empty
conversion can erase a real backend failure. GPU Index subclasses have no reset or range
implementation, inheriting base no-op reset and default range exception. Backend references
must outlive these objects and destruction (BruteForceIndex.cpp:35-41).

## Findings for paired audit (not approved final tiers)

| ID | Finding | Candidate priority/tier | Evidence |
|---|---|---|---|
| ELIPS-INDEX-001 | Native Flat reset retains stale searchable data. HNSW and GPU reset omissions share the source pattern. | P1 T0/T1 | E0 Flat probe; E2 other classes/base default |
| ELIPS-INDEX-002 | Large PQ factory M silently wraps to a small valid M. | P1 T0 | E0 count probe; Factory.cpp:89-91 |
| ELIPS-INDEX-003 | CPU IVF snapshot transfer and public PyIndex remove/range/reconstruct absent. | P1 T1 candidate | E2 CPU inheritance and GPU clone type checks; Python registration |
| ELIPS-INDEX-004 | Native HNSW raw-span dimension check absent; uint32/int node narrowing and unchecked IVF allocation products. | P1 T0 candidate | E2 HNSW.cpp:197,214,339; IVF training locations above; NOT stress-executed |
| ELIPS-INDEX-005 | No public HNSW seed; snapshot rebuild changes graph topology; compressed vacuum re-encodes despite stronger comment. | P2 T1/T2 candidates | E2 HNSW.cpp:28-38,315-326,427-461 |
| ELIPS-INDEX-006 | GPU graph CPU search, ignored ef_search and GPU error-to-empty/hybrid CPU fallback. | P1 T1/T0 candidates | E2 GPU paths above; no GPU execution evidence |
| ELIPS-INDEX-007 | Partial mutation on allocation/codec error can break parallel-storage invariants. | P1 T0 candidate | E2 Flat.cpp:27-35; HNSW.cpp:199-211; IVFflat.cpp:69-71; no fault injection |
| ELIPS-INDEX-008 | Existing ANN tests use elips Flat as truth, empirical floors and even forbid perfect PQ recall. | P1 T1 test coverage | E2 tests/unit/index_ivfpq_test.cpp:61,82,111-114; index_ivfflat_test.cpp:73,97,123-125 |

E2 test declarations cover Flat ordering/remove/dimensions/empty/k, IVF train/remove/reset/
recall, quantized snapshots and Python wrapper basics. That is existing coverage shape,
not independent semantic proof. Test source anchors: index_flat_test.cpp:18-68;
index_flat_edge_cases_test.cpp:20-91; index_ivfflat_test.cpp:113-190;
index_ivfpq_test.cpp:98-197; index_ivfsq_test.cpp:94-184; test_index_api.py:76-141.
No tests were deleted, weakened, skipped or changed in this task.

## Exact E0 reproductions

```sh
STATE=/Users/kuroyami/TuboxLabProject/ellips/.agentic
OWN="$STATE/worktrees/a2-indexes"
xcrun clang++ -std=c++23 -I"$OWN/include" "$STATE/build/a2-indexes/native_reset_probe.cpp" "$STATE/build/p0-build/cpu/libelips_core.a" -o "$STATE/build/a2-indexes/native_reset_probe"
"$STATE/build/a2-indexes/native_reset_probe"   # actual exit1; stale oldID distance0 instead of NEW-only ID distance5
xcrun clang++ -std=c++23 -I"$OWN/include" "$STATE/build/a2-indexes/native_factory_count_probe.cpp" "$STATE/build/p0-build/cpu/libelips_core.a" -o "$STATE/build/a2-indexes/native_factory_count_probe"
"$STATE/build/a2-indexes/native_factory_count_probe"  # actual exit1; oversized nondivisor count accepted
```

E0 all exact argv/output/exits are in logs/a2-indexes/commands.jsonl and individual .txt files.
The reset oracle is independent fixed geometry: old[0,0] is dropped; new[3,4] remains;
query[0,0] has exactly distance5 to the only remaining record. Full returned IDs/distances
are compared, not merely shape or ntotal. The count oracle uses integer divisor math:
4294967298 cannot divide dimension2; ConfigError is the specific required error type.
HNSW/GPU probes, full regressions, sanitizers, mutations, general floating-point and recall
bounds were not run by A2. Report awaits separate verifier; no phase gate is granted here.

### Retained standalone source: native_reset_probe.cpp

```cpp
#include "elips/index_engine/IndexFlat.hpp"
#include <iostream>
#include <memory>
#include <vector>

void show(const std::vector<elips::Index::Hit>& hits) {
  std::cout << "[";
  bool first=true;
  for(const auto& [id,d]:hits) {
    if(!first) std::cout << ",";
    std::cout << "{\"id\":\"" << id.to_string() << "\",\"distance\":" << d << "}";
    first=false;
  }
  std::cout << "]";
}
int main() {
  elips::RecordID::Bytes old_bytes{},new_bytes{};old_bytes[15]=1;new_bytes[15]=2;
  const elips::RecordID old_id(old_bytes),new_id(new_bytes);
  const std::vector<float> old_vector{0,0},new_vector{3,4},query{0,0};
  std::unique_ptr<elips::Index> index=std::make_unique<elips::IndexFlat>(elips::Metric::euclidean,2);
  std::cout << "{\"seed\":\"none: deterministic data and IDs\",\"backend\":\"CPU native IndexFlat through Index port\",\"oracle\":\"after reset database consists only of [3,4]; query [0,0]; true L2 sqrt(9+16)=5\"}\n";
  index->add_with_ids(old_id,old_vector);
  const auto before=index->search(query,4);
  if(before.size()!=1 || before[0].first!=old_id || before[0].second!=0) {
    std::cout << "{\"result\":\"PRECONDITION_FAIL\"}\n";return 2;
  }
  index->reset();
  index->add_with_ids(new_id,new_vector);
  const auto actual=index->search(query,4);
  std::cout << "{\"expected\":[{\"id\":\"" << new_id.to_string() << "\",\"distance\":5}],\"actual\":";
  show(actual);
  const bool correct=actual.size()==1 && actual[0].first==new_id && actual[0].second==5;
  std::cout << ",\"result\":\"" << (correct?"PASS":"FAIL") << "\"}\n";
  return correct?0:1;
}
```

### Retained standalone source: native_factory_count_probe.cpp

```cpp
#include "elips/index_engine/IndexFactory.hpp"
#include "elips/domain/Errors.hpp"
#include <iostream>
int main() {
  std::cout << "{\"seed\":\"none: deterministic count\",\"dimension\":2,\"requested_pq_subspaces\":4294967298,\"oracle\":\"4294967298 is greater than 2 and cannot divide dimension 2; ConfigError required\"}\n";
  try {
    auto index=elips::index_factory(2,elips::Metric::euclidean,"IVF1,PQ4294967298");
    std::cout << "{\"expected\":\"ConfigError\",\"actual\":\"accepted\",\"type\":\"" << index->type_name() << "\",\"result\":\"FAIL\"}\n";
    return 1;
  } catch(const elips::ConfigError& e) {
    std::cout << "{\"actual\":\"ConfigError\",\"result\":\"PASS\"}\n";return 0;
  } catch(const std::exception& e) {
    std::cout << "{\"actual\":\"wrong exception type\",\"result\":\"FAIL\"}\n";return 2;
  }
}
```
