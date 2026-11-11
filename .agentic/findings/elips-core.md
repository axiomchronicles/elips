---
agent: a1-core
phase: 1
status: needs-verify
claims:
  - claim: "Index is a noncopyable/nonmovable polymorphic record-oriented port with one-vector add/search, ascending variable-length hits, optional training defaults and explicit unsupported-range exceptions."
    evidence_level: E2
    evidence: "include/elips/index_engine/Index.hpp:18-72"
  - claim: "All three metrics use smaller-is-more-similar scores; true L2 versus FAISS squared L2 is explicitly intentional and cosine assumes normalized inputs."
    evidence_level: E2
    evidence: "include/elips/vector_engine/Metrics.hpp:10-25; src/Metrics.cpp:104-118"
  - claim: "Database-facing configuration stores a 16-bit dimension, defaults to cosine/HNSW, carries HNSW parameters and optional shared quantizer/embedder state, and excludes GPU fields in CPU-only builds."
    evidence_level: E2
    evidence: "include/elips/Config.hpp:27-53,60-75,184-219"
  - claim: "Collection preparation compares the narrowed Vector dimension and rejects nonfinite inputs before optional normalization, without checking the normalized output."
    evidence_level: E2
    evidence: "src/Database.cpp:842-853; include/elips/domain/Vector.hpp:20-43"
  - claim: "A deterministic CPU probe records incorrect normalization of finite 1D vectors and a 65536-element Vector reporting dimension zero."
    evidence_level: E0
    evidence: "logs/a1-core/domain-boundary-probe.txt; build/a1-core/core_probe.cpp"
  - claim: "ASan detects a heap-buffer-overflow when the public low-level metric helper receives a shorter second span; whether that input violates an intended unchecked contract remains unresolved."
    evidence_level: E0
    evidence: "logs/a1-core/short-span-asan.txt; src/Metrics.cpp:65,94-110"
  - claim: "Selected valid true-L2, negated-IP, normalized-cosine and fixed RecordID roundtrip/error checks execute with independent exact arithmetic and exit zero."
    evidence_level: E0
    evidence: "logs/a1-core/valid-core-probe.txt; build/a1-core/core_probe.cpp"
  - claim: "RecordID is a 128-bit byte value; generation lays down a 48-bit millisecond prefix plus version7/variant bits, while parsing ignores hyphens and accepts any 32 hex digits."
    evidence_level: E2
    evidence: "include/elips/domain/RecordID.hpp:12-31; src/RecordID.cpp:46-105"
  - claim: "Database owns collections/WAL and the optional GPU backend; collections own indexes/records but borrow WAL/backend pointers and use their own shared mutex."
    evidence_level: E2
    evidence: "include/elips/elips.hpp:115-121,326-338,419-442; src/Database.cpp:1603-1616"
  - claim: "The unguarded Collection WAL setter is used by close and attach_wal while write methods read its raw pointer under only the collection lock."
    evidence_level: E2
    evidence: "include/elips/elips.hpp:180; src/Database.cpp:896,912-914,1664-1669,1776-1792"
  - claim: "Transaction commit holds the database mutex between operations but direct Collection mutation takes only its collection mutex, contradicting the claimed writer-interleaving exclusion."
    evidence_level: E2
    evidence: "src/Database.cpp:891-899,1938-1975; include/elips/elips.hpp:492-497"
  - claim: "The core Index interface exposes neither generic per-search parameters/selectors nor batch/reconstruct methods; snapshot transfer is a separate expected-returning port."
    evidence_level: E2
    evidence: "include/elips/index_engine/Index.hpp:29-72; IndexTransferPort.hpp:11-19; IndexSnapshot.hpp:45-55"
---
Summary:
- E2: record/database domain rather than FAISS's bare vector-label API; Index hits are `(RecordID,float)`.
- E2: all scores ascend; true L2 is intentional, IP is negated, cosine normalization is external to distance().
- E2: Config stores uint16 dimensions; Index implementations receive prevalidated spans by convention.
- E2: Collection owns an authoritative record map and an Index; Database owns collections, WAL and backend.
- E2: shared collection locks plus a recursive registry/lifecycle mutex; raw borrowed pointers need owner stability.
- E0: deterministic valid metric/ID checks exit0; domain boundary probe exits1 with three retained failures.
- E0: unequal low-level metric spans trigger ASan heap-buffer-overflow; API-precondition classification pending.
- E2: WAL-pointer locking and transaction interleaving have exact safety citations, not execution evidence.
- E2: generic SearchParameters/IDSelector/batch/reconstruct are absent from the base port; scope not adjudicated.
- No source/test changes, GPU execution or parity certification. CUDA/HIP NOT EXECUTED.

## Purpose, types and public surface

E2 `Index` separates storage/search implementations from callers using a virtual port. It cannot
be copied or moved, and has a virtual destructor (`Index.hpp:18-27`). Its identity-bearing
`Hit` is `pair<RecordID,float>` rather than an implicit row offset (`:20`). `add_with_ids`
accepts one record/vector; `remove` accepts one identity; `search` accepts one query and
returns up to k ascending hits (`:41-47`). `ntotal/type_name` are abstract (`:62-63`).

E2 train is an optional no-op and `is_trained()` defaults true (`:29-36`); `reset/vacuum`
also have no-op defaults, and eager-delete indexes inherit zero pending-removals (`:38-39,65-72`).
These defaults express a capability convention, not runtime proof every subclass implements
reset/training correctly. Range results use `distance <= radius`; unsupported types throw
an `ElipsError` naming `type_name()` (`:49-59`). No generic batch, selector, per-call parameter,
update or reconstruct function is declared in the base (`:29-72`). Concrete/index-area
reports must adjudicate their supported paths separately.

E2 `index_factory(uint16_t,Metric,spec)` declares Flat, IVF Flat/PQ/SQ8 and HNSW strings;
`make_index(Config,dimension,backend?)` abstracts database index selection
(`IndexFactory.hpp:19-37`). Config's own IndexType covers only graph/exact
(`Config.hpp:29-31`); the broader factory is a separate entry point. `make_cpu_index` passes
shared trained quantizer state into Flat/HNSW; invalid enum values fall through to Flat
(`src/IndexFactory.cpp:22-35`).

E2 `Collection` adds metadata filtering, optional thresholds, text/hybrid search, explain,
scan/get/remove, bulk add and persistence-load insertion (`elips.hpp:130-178`). Its metadata
plan reports strategy/candidate count/GPU/index/codec information (`:98-113`). `Database`
creates named collections and adds EQL query, transactions, checkpoint/compact, training,
vacuum and close (`:358-386`). Returned Collection references borrow the owning Database.
Deprecated aliases/shims preserve the older names (`:401-417,524-528`); no claim of FAISS
API compatibility follows from those names.

## Domain layout and ownership

| Type | E2 data model / invariant | Exact source |
|---|---|---|
| Vector | owns `vector<float>`; returns a borrowed const span; dimension narrows size to uint16 | domain/Vector.hpp:12-22,46-47 |
| RecordID | 16 bytes, byte-lexicographic comparison and FNV-style hash; default bytes all zero | domain/RecordID.hpp:12-43 |
| Record | owns vector, typed payload, document/chunk/lineage, codes and codec; approximate means codec != none | domain/Record.hpp:16-20,42-65 |
| SearchResult | value copy of identity/float score/hydrated metadata/codec, with explicit approximate flag | domain/SearchResult.hpp:9-25 |
| Config | copied fluent configuration; shared quantizer/embedder handles may be attached during runtime resolution | Config.hpp:57-75,100-110,171-197 |
| Collection | owns Index, authoritative `map<RecordID,Record>`, metadata index; borrows WAL/backend | elips.hpp:326-338 |
| Database | owns registry/WAL/backend, process lock and lifecycle flags | elips.hpp:419-442 |
| Transaction | borrows Database; owns pending operations and undo-entry value copies; proxy borrows Transaction | elips.hpp:466-521 |

E2 GPU backend ownership is explicitly documented to outlive collection teardown
(`elips.hpp:435-437`). The Database destructor clears collections before member teardown
(`Database.cpp:1614-1616`). All of these are source lifetime intentions, not a complete
thread-safety, shutdown or leak certification.

## Metric and ID semantics

E2 `distance()` assumes cosine vectors were normalized externally; it returns `1-dot`,
`sqrt(sum squared differences)` or `-dot` (`Metrics.hpp:10-25`, `Metrics.cpp:104-118`).
The header explicitly retains true L2 “on purpose” for interpretable magnitudes and
explains squared-radius conversion (`Metrics.hpp:16-22`). This is evidence of intent,
not an approved T3 disposition. Negated IP shares the ascending-score convention; raw
FAISS score equality must not be asserted without an explicit convention conversion.

E2 CPU kernels select ARM NEON at compile time and a function table once; other builds
use scalar functions (`Metrics.cpp:39-99`). The table is a function-local const static
(`:89-91`). The file comment mentions future x86 kernels, but the implementation shown
contains no x86 CPUID/AVX dispatch (`:73-85`). Both kernels use a.size() and do not inspect
b.size() (`:94-99`). Direct metric calls do not normalize, reject nonfinite values or
reject invalid Metric enum values (`:104-118`); invalid enum values return zero (`:114`).

E2 UUID generation writes a big-endian 48-bit wall-clock millisecond prefix and random
remaining bits, forcing UUIDv7 version and variant (`RecordID.cpp:46-71`). Random state
is thread-local, seeded from clocks/random_device/thread-id (`:16-28`). The source does
not impose a per-millisecond sequence counter or repair backwards wall-clock movement;
strict generation-order monotonicity is therefore not established (E3). Parsing drops
all hyphens, requires 32 hex digits and accepts arbitrary bytes, without checking UUID
version/variant (`:89-105`). Whether permissive parsing is intended requires later scope review.

## Parameters, validation and error model

E2 Config dimension is uint16; default dimension0 requires resolution, metric cosine and
index graph are defaults (`Config.hpp:60-75,203-219`). HNSW defaults are M16,
ef_construction200, ef_search50 and compaction_ratio0.2 (`:45-53`). Setter methods store
values; Config itself performs no validation at each setter (`:60-98`). Database open
requires nonzero dimension for memory/new databases, reconciles existing stored dimension/
metric/index, and rejects conflicting requested dimensions (`Database.cpp:1797-1839`).

E2 Collection::prepare compares Vector.dimension(), rejects input NaN/Inf, then normalizes
cosine vectors; no post-normalization validity/unit check appears (`Database.cpp:842-853`).
Collection add locks exclusively, prepares the vector, appends WAL, handles identity
replacement, then updates index/metadata/records (`:891-928`). Direct IndexFlat validates
span.size() against its configured dimension (`IndexFlat.cpp:14-26`), which differs from
Collection's narrowed dimension comparison. E3 a wrapped length can pass prepare and
subsequently fail index insertion after the WAL append; IO consequences are not executed here.

E2 Errors derive from ElipsError/runtime_error: DimensionMismatch, InvalidVector,
ConfigError, NotFound, StorageError and BackendUnavailableError. NotTrainedError derives
from ConfigError; DimensionMismatchError is a same-type alias (`Errors.hpp:8-66`).
Snapshot transfer instead returns `expected<IndexSnapshot,string>` or `expected<void,string>`
(`IndexTransferPort.hpp:11-19`). Its canonical value snapshot owns UUIDs, raw vectors,
metric/uint16 dimension and optional IVF/PQ state (`IndexSnapshot.hpp:26-55`). The polyfill
under missing `__cpp_lib_expected` adds templates in namespace std and substitutes a
runtime_error for value-access failure (`Expected.hpp:9-90`): static portability/contract
smell, not an executed fallback result on this Mac.

## Control flow and concurrency

```text
E2 Database::open -> effective Config + process lock/WAL -> Database registry
   Database::collection -> Collection(Config, borrowed backend) -> make_index
   Collection::add -> unique collection lock -> prepare -> WAL -> index + record map
   Collection::search -> shared collection lock -> prepare -> plan -> index/scan -> hydrate
   Transaction::commit -> database registry lock -> per-operation collection locks -> WAL commit
```

E2 public reads share the collection mutex and writes hold it exclusively; `_locked`
helpers avoid recursive shared_mutex acquisition (`elips.hpp:301-338`,
`Database.cpp:891-899,1200-1215`). `records()` returns a copy under shared lock
(`:886-889`). Search with top0 or an empty collection returns before query validation
(`:1210-1214`), so error behavior depends on index contents/top; classification is pending.

E2 Database uses a recursive instance mutex for registry/WAL/lifecycle operations
(`elips.hpp:440-442`), and close detaches WAL, seals collections, resets owners and marks
closed (`Database.cpp:1776-1792`). This ordering has the cited pointer race below.
Explicit close propagates checkpoint errors; the destructor catches checkpoint exceptions
(`:1603-1611`) and transaction undo catches restoration exceptions (`:1925-1934`).
These are source error policies; data-loss/rollback outcomes are not executed here.

## Preserved findings requiring independent audit

| Candidate | Evidence | Exact finding / scope |
|---|---|---|
| GAP-A1-001, P1/T0 candidate | E0 | Finite 1D Vector `[1e20F]` normalizes to `[0]`; `[1e-30F]` remains tiny, whereas independent exact unit truth is `[1]`. Vector.hpp:25-43; Database.cpp:849-852. |
| GAP-A1-002, P1/T0 candidate | E0 | A 65,536-element Vector reports dimension0, due to uint16 narrowing without constructor rejection. Vector.hpp:17-21. |
| GAP-A1-003, P1 safety candidate | E0/E2 | Unequal low-level metric spans produce ASan heap-buffer-overflow at Metrics.cpp:65. Resolve whether exposed API requires rejection or an explicitly documented unchecked precondition; normal index calls validate lengths. |
| GAP-A1-004, P1/T0 candidate | E2 | set_wal writes wal_ without collection lock; close uses it before seal, and attach_wal destroys/replaces owner before raw-pointer updates. elips.hpp:180; Database.cpp:896,912-914,1664-1669,1785-1788. |
| GAP-A1-005, P1/T0 candidate | E2 | Commit's claimed writer-interleaving exclusion uses only Database mutex, while direct Collection add/remove uses only collection mutex. Database.cpp:1938-1975 versus891-899/1073. Isolation/undo consequences need execution and contract adjudication. |
| GAP-A1-006, P2 safety candidate | E2 | closed() reads a non-atomic lifecycle flag without its advertised instance mutex while close writes it. elips.hpp:344-346,386,428; Database.cpp:1777,1792. |
| GAP-A1-007, P2 input-contract candidate | E2 | Invalid Metric enum values silently score0 and stringify cosine; invalid IndexType falls back Flat. Metrics.cpp:114,130; IndexFactory.cpp:27-35; Config.hpp:64-70. |
| Core parity surface, classification pending | E2 | No generic SearchParameters/IDSelector/batch/reconstruct in Index; per-concrete capabilities and desired Tier1/Tier2/Tier3 scope await paired audit. Index.hpp:29-72. |

None is represented as fixed or independently verified. No source, test, tolerance, skip,
backend path or public contract was changed. These are phase-one facts/candidates, not a
complete side-by-side audit or a phase-five fix proposal.

## E0 probe commands and reproduction

All logs and argv receipts are in `.agentic/logs/a1-core/commands.jsonl`. Sources are
retained in `.agentic/build/a1-core/core_probe.cpp`; logs are absolute-root artifacts.
Deterministic fixed inputs are logged; no random data/generation was used.

```sh
A1_SOURCE=/Users/kuroyami/TuboxLabProject/ellips/.agentic/worktrees/a1-core
A1_STATE=/Users/kuroyami/TuboxLabProject/ellips/.agentic
xcrun clang++ -std=c++23 -O1 -g -I"$A1_SOURCE/include" \
  "$A1_STATE/build/a1-core/core_probe.cpp" \
  "$A1_SOURCE/src/Metrics.cpp" "$A1_SOURCE/src/RecordID.cpp" \
  -o "$A1_STATE/build/a1-core/core_probe"
"$A1_STATE/build/a1-core/core_probe" valid
"$A1_STATE/build/a1-core/core_probe"
xcrun clang++ -std=c++23 -O1 -g -fsanitize=address,undefined \
  -fno-omit-frame-pointer -I"$A1_SOURCE/include" \
  "$A1_STATE/build/a1-core/core_probe.cpp" \
  "$A1_SOURCE/src/Metrics.cpp" "$A1_SOURCE/src/RecordID.cpp" \
  -o "$A1_STATE/build/a1-core/core_probe_asan"
"$A1_STATE/build/a1-core/core_probe_asan" short_span
```

E1 normal and ASan/UBSan probe builds compiled/linked. E0 valid mode exits0 with exact
L2=5, negated IP=-4 and normalized-cosine distance1, fixed byte-ID roundtrip and specific
ConfigError message. E0 boundary mode exits1 with the three retained failures above.
E0 short_span mode aborts with ASan heap-buffer-overflow; that is negative safety evidence,
not a crash-only success test or a clean sanitizer result. All output and return codes
are preserved. An initial diagnostic compile omitted Errors.hpp; the setup mistake was
fixed before numeric execution and its log remains `compile-core-probe.txt`.

E3 complete core/index parity, concurrency/races, full sanitizers/coverage/mutations,
CUDA/HIP and GPU execution are NOT VERIFIED in this report. GPU lock was never acquired;
only CPU diagnostics executed. The orchestrator must audit this report and adjudicate
candidate scope/severity before any fix or gate claim.
