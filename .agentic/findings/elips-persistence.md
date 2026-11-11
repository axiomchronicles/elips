---
agent: a5-persistence-recovery1
phase: 1
area: elips persistence and recovery
source_commit: f0d28ee68ac70f0a77fb966775f3b62a61c6da79
status: needs-verify
claims:
  - claim: "Durable state stores collection records and codebooks; reopening rebuilds indexes, separately from the CPU/GPU in-memory IndexSnapshot transfer format."
    evidence_level: E2
    evidence: "src/Database.cpp:592; src/Database.cpp:704; src/Database.cpp:741; src/Database.cpp:1016; include/elips/index_engine/IndexSnapshot.hpp:48"
  - claim: "Snapshot/segment/manifest writers use native byte order and version 3; snapshot readers gate document extras at version 2 and codec sections at version 3."
    evidence_level: E2
    evidence: "include/elips/storage/Serialization.hpp:17; src/Database.cpp:45; src/Database.cpp:588; src/Database.cpp:619; src/Database.cpp:642; src/Database.cpp:704; src/Database.cpp:713"
  - claim: "Open takes an advisory shared/exclusive directory lock, reads identity, loads manifest before snapshot, replays WAL without a live WAL, then attaches the writer and applies read-only mode."
    evidence_level: E2
    evidence: "src/Database.cpp:1816; src/Database.cpp:1827; src/Database.cpp:1857; src/Database.cpp:1864; src/Database.cpp:1882; src/LockManager.cpp:45"
  - claim: "Checkpoint publishes synced temporary snapshot or segments followed by manifest, prunes old artifacts, then truncates and syncs WAL; directory synchronization errors are ignored."
    evidence_level: E2
    evidence: "src/Database.cpp:609; src/Database.cpp:1713; src/Database.cpp:1718; src/Database.cpp:1728; src/Database.cpp:1748; src/WAL.cpp:166; include/elips/storage/FileSync.hpp:110"
  - claim: "WAL records contain magic/op/collection/ID and op-specific fields plus CRC32C; replay reads the entire log, stops at the first malformed or CRC-invalid record, and drops pending uncommitted transaction entries."
    evidence_level: E2
    evidence: "src/WAL.cpp:28; src/WAL.cpp:112; src/WAL.cpp:230; src/WAL.cpp:294; src/WAL.cpp:308; src/WAL.cpp:315"
  - claim: "Standard and paranoid both sync each WAL append, relaxed disables per-append sync, ephemeral attaches no WAL; persistent ephemeral databases still checkpoint."
    evidence_level: E2
    evidence: "include/elips/Config.hpp:33; src/Database.cpp:1882; src/WAL.cpp:120; src/Database.cpp:1689"
  - claim: "Add with an existing ID replaces its logical record; add/remove log before in-memory changes, get reconstructs compressed vectors, and coded placement preserves record codes while rebuilding index data from decoded vectors."
    evidence_level: E2
    evidence: "src/Database.cpp:912; src/Database.cpp:917; src/Database.cpp:942; src/Database.cpp:952; src/Database.cpp:989; src/Database.cpp:1016; src/Database.cpp:1368; src/Database.cpp:1389"
  - claim: "Database training installs a codebook, compresses existing records and checkpoints; ordinary later add logs prepared fp32 while coded place_record logs insert_q."
    evidence_level: E2
    evidence: "src/Database.cpp:913; src/Database.cpp:999; src/Database.cpp:1540; src/Database.cpp:1551; src/Database.cpp:1564"
  - claim: "Database owns collections/WAL/lock/backend; collections own record maps and indexes but borrow WAL/backend pointers, and Database explicitly destroys collections before its GPU backend."
    evidence_level: E2
    evidence: "include/elips/elips.hpp:326; include/elips/elips.hpp:425; src/Database.cpp:1614"
  - claim: "Transaction commit uses the database mutex and reverse best-effort undo for operation failures; commit-marker append is outside that catch, and direct collection writes use only their collection mutex."
    evidence_level: E2
    evidence: "src/Database.cpp:896; src/Database.cpp:1925; src/Database.cpp:1938; src/Database.cpp:1977; src/Database.cpp:1984"
  - claim: "CPU Flat/HNSW transfer validates dimension/metric/row-major length, decodes compressed exports and re-encodes imports; HNSW exports live vectors and rebuilds graph topology. CPU IVF classes do not implement IndexTransferPort."
    evidence_level: E2
    evidence: "src/IndexFlat.cpp:133; src/IndexFlat.cpp:154; src/IndexFlat.cpp:172; src/IndexHNSW.cpp:394; src/IndexHNSW.cpp:427; src/IndexHNSW.cpp:441; include/elips/index_engine/IndexIVFFlat.hpp:26; include/elips/index_engine/IndexIVFPQ.hpp:31; include/elips/index_engine/IndexIVFScalarQuantizer.hpp:33"
  - claim: "Transfer manager propagates string errors in generic/GPU-to-CPU cloning but reduces CPU-to-GPU failures to IndexBuildFailed; GPU imports can return success after device staging failures are discarded."
    evidence_level: E2
    evidence: "src/gpu_engine/GpuIndexTransferManager.cpp:5; src/gpu_engine/GpuIndexTransferManager.cpp:15; src/gpu_engine/GpuBruteForceIndex.cpp:44; src/gpu_engine/GpuBruteForceIndex.cpp:229; src/gpu_engine/detail/IvfIndexState.cpp:85; src/gpu_engine/detail/IvfIndexState.cpp:367"
  - claim: "The owned bounded CPU persistence probe compiled and linked against the Phase0 CPU static library."
    evidence_level: E1
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a5-persistence-recovery1/commands.jsonl:1 (exact compiler argv, exit 0)"
  - claim: "In both storage modes, two original fixed-ID records roundtripped with exact vectors/payloads and independently known true-L2 distances 5 and 10."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a5-persistence-recovery1/commands.jsonl:2; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a5-persistence-recovery1/run.txt:1; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a5-persistence-recovery1/run.txt:5; /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/a5-persistence-recovery1/persistence_probe.cpp:28"
  - claim: "A future-version open throws exact StorageError in both modes, then changes/removes the rejected file and loses both original records; the preservation diagnostic exits 1."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a5-persistence-recovery1/commands.jsonl:2; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a5-persistence-recovery1/run.txt:2; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a5-persistence-recovery1/run.txt:6"
  - claim: "Recovery exceptions unwind through an already-persistent Database whose destructor attempts checkpoint; identity validation ignores its version and does not check final stream state."
    evidence_level: E2
    evidence: "src/Database.cpp:565; src/Database.cpp:1603; src/Database.cpp:1850; src/Database.cpp:1857"
  - claim: "Manifest count is reserved without a remaining-input bound, segment paths directly join the stored filename, and unknown CRC-valid WAL op tags reach open's erase branch."
    evidence_level: E2
    evidence: "src/Database.cpp:673; src/Database.cpp:723; src/WAL.cpp:258; src/WAL.cpp:334; src/Database.cpp:1877"
  - claim: "Checkpoint copies collections under separate collection locks and later resets WAL without an all-writers barrier; WAL has no internal mutex and Collection::set_wal is an unlocked raw-pointer assignment."
    evidence_level: E2
    evidence: "src/Database.cpp:886; src/Database.cpp:1684; src/Database.cpp:1707; src/Database.cpp:1748; include/elips/storage/WAL.hpp:88; include/elips/elips.hpp:180"
---

Persistence rebuilds runtime indexes from durable records; CPU/GPU clone snapshots are separate.
E0: rejected future-version open loses original data in both monolithic and segmented modes.
E0: the tiny original two-record fixture satisfies exact ID/vector/payload/math truth before corruption.
E2: publication order is data files, manifest, cleanup, then WAL reset; directory fsync is best effort.
E2: transaction-marker failure, checkpoint/write coordination, recovery cleanup and format validation need audit.
E2: compressed durable codes are retained, but cross-index transfer can decode/re-encode and rebuild topology.
All other architecture statements are static; no power-loss, race, sanitizer or GPU behavior was executed here.
CUDA/HIP NOT EXECUTED; no CUDA/HIP compilation evidence or parity/T3 approval is supplied.
No source or repository tests changed; report awaits a different verifier.

**Purpose, files and public surface (E2).** `Database.cpp` owns directory persistence/recovery;
`WAL.cpp` owns append/replay; `Serialization.hpp` supplies native scalar/string/payload/extras framing;
`FileSync.hpp` supplies file sync and temp-file rename; `LockManager.cpp` owns the advisory process lock.
`open(path, Config)`, `Database::{checkpoint,compact,vacuum,close,abandon,train,begin_transaction}`
are the lifecycle API (`include/elips/elips.hpp:349,367`). `compact` rebuilds indexes then checkpoints;
`vacuum` reclaims tombstones without rewriting disk (`src/Database.cpp:1753,1765`).
There is no native update operation in the reviewed Index port: Collection replacement is `add(..., id)`;
native reconstruction is not exposed by that port, while `Collection::get` hydrates records
(`include/elips/index_engine/Index.hpp:42`; `src/Database.cpp:917,1368`).

| Structure / format | Static contract and location (E2) |
|---|---|
| Directory | `IDENTITY`, `LOCK`, `wal.log`, optional `TEXT_EMBEDDER.manifest`, plus default `elips.manifest`/`segments/*.segment` or `elips.snapshot` (`src/Database.cpp:63`; `include/elips/Config.hpp:211`). |
| Identity | Magic/version/dimension16/metric8/index8; persisted metric/index replace supplied configuration, nonzero dimension conflicts throw (`src/Database.cpp:549,1826`). |
| Snapshot / segment | Header then collection codebook and records; ID16, codec8, vector-dimension16+fp32 or code-length16+bytes, typed payload and document/chunk/lineage extras (`src/Database.cpp:433,578,612`). Snapshot/segment writers include no CRC field. |
| Codebook | Outer codec8, blob-length32, quantizer serialization; installed before records and checked for collection dimension (`src/Database.cpp:517,530,1470`). |
| WAL::Entry | Owning strings/ID/vector/codes/payload/extras; op tags 1/3/4/5/6/7; per-record CRC32C rather than a format-version header (`include/elips/storage/WAL.hpp:23`; `src/WAL.cpp:28,112`). |
| IndexSnapshot | Owning ID/fp32 vectors plus optional IVF centroids/assignments/nprobe and codec metadata/codes; no durable file codec is defined here (`include/elips/index_engine/IndexSnapshot.hpp:26,36,48`). |
| Text embedder | Versioned identity/path manifest; runtime embedding engine/artifacts are resolved separately during open (`src/Database.cpp:206,235,1842`). |

**Control flow and invariants (E2).** Writer acknowledgment follows WAL write/sync, then index/metadata/map
changes; a later index/allocation failure can therefore leave a WAL operation ahead of memory
(`src/Database.cpp:912,925`). `add_many` is a locked loop, without transaction framing/undo
(`src/Database.cpp:1072`). Missing removal returns false without appending (`src/Database.cpp:1385`).
Compressed records retain original codes; reconstruction needs a matching codebook, while index rebuild
consumes decoded vectors (`src/Database.cpp:952,994,1016,1447`). `Database::train` checkpoints compressed state
after training, whereas calling Collection training directly lacks that database-level checkpoint wrapper
(`src/Database.cpp:1492,1551`). Ordinary compressed `add` still logs fp32; `insert_q` belongs to coded placement.

Transactions own queued vectors and borrow Database lifetime. Commit writes begin, captures prior records,
applies operations, writes commit, then clears its queue. Failed operations invoke reverse best-effort undo;
rollback only discards pending operations (`include/elips/elips.hpp:497,519`; `src/Database.cpp:1957,1964,1977,1984`).
Replay collects a CRC-valid prefix and filters unterminated transaction windows before applying operations.
These are source contracts, not proof of atomic visibility, crash durability or serializable isolation.

**Errors, memory and lifetime (E2).** Storage faults throw `StorageError`; configuration conflicts throw
`ConfigError`; invalid vectors/dimensions use `InvalidVector`/`DimensionMismatch`; lock conflicts use
`LockConflict` (`include/elips/domain/Errors.hpp:15,27,33,55`; `include/elips/kernel/LockManager.hpp:11`). Length helpers reject impossible remaining
input before field allocation, with a 64 MiB cap only for nonseekable streams; scalar `get<T>` itself does
not throw/check stream success (`include/elips/storage/Serialization.hpp:27,54,60`). WAL returns a valid prefix on malformed tails
and returns empty when its input file cannot open (`src/WAL.cpp:226,294`). Filesystem operations can also throw
`std::filesystem::filesystem_error` (`include/elips/storage/FileSync.hpp:128`; `src/Database.cpp:1694`).

The reviewed durable IO uses streams/file descriptors; WAL reads a whole owning string and parses views
through `SpanBuf`, without mmap in these paths (`src/WAL.cpp:191,230`; `src/Database.cpp:583,724`). Recovery temporarily
holds decoded entries, while checkpoint copies each record map (`src/Database.cpp:886`). Collection references,
transaction Database pointers, and borrowed WAL/backend pointers must not outlive their owners. Close
checkpoints, detaches WAL, seals collections and releases WAL/lock; abandon only sets closed; destruction
silently catches checkpoint exceptions (`src/Database.cpp:1603,1619,1776`).

**Smells for independent Phase3/4 audit.** Each row is scoped to the cited evidence; no fix is proposed here.

| Candidate | Evidence and implication |
|---|---|
| ELIPS-IO-001 (E0) | Future version 99 at offset4: exact `StorageError("unsupported snapshot version")` / `StorageError("unsupported segment version")`; rejected bytes and original records are lost. Destructor checkpoints during load exception unwinding (`src/Database.cpp:1603,1850`). Probe `run.txt:2,6`, exit1. |
| ELIPS-IO-002 (E2/E3) | No global collection-write barrier spans record copies to WAL reset; a write after its collection was copied can be excluded from the checkpoint and truncated from WAL (static schedule inference, `src/Database.cpp:886,1707,1748`). Raw WAL setter/lifetime also lacks collection locking (`include/elips/elips.hpp:180`; `src/Database.cpp:1664,1785`). |
| ELIPS-IO-003 (E2/E3) | Commit-marker append/sync is outside operation undo catch; memory can remain mutated if marker sync throws. WAL transaction windows have no transaction IDs, and direct Collection writes bypass Database mutex (static failure/interleaving inference, `src/Database.cpp:896,1977,1984`; `src/WAL.cpp:315`). |
| ELIPS-IO-004 (E2/E3) | Replay drops invalid suffix logically, but writable open appends to unchanged log without truncating that suffix. Later appended writes can remain beyond the next replay's stopping point (static inference, `src/WAL.cpp:77,308`; `src/Database.cpp:1885`). |
| ELIPS-IO-005 (E2) | Identity ignores version/final stream status; snapshot/manifest ignore stored dimension/metric; version zero is not explicitly rejected. Manifest reserve is not length-bounded and segment paths lack filename confinement (`src/Database.cpp:565,667,673,692,695,723`). No giant allocation/path probe executed. |
| ELIPS-IO-006 (E2) | Segment reader always requests extras even for v1 (`src/Database.cpp:747`); record placement checks codebook existence/code length but not record-codec equality or code-byte domain (`src/Database.cpp:994`). Unknown CRC-valid WAL op is treated as erase by open (`src/WAL.cpp:258`; `src/Database.cpp:1877`). |
| ELIPS-IO-007 (E2) | Device staging errors are discarded while import returns success; GPU PQ metadata changes before dimension/metric validation, so rejected import can modify destination (`src/gpu_engine/GpuBruteForceIndex.cpp:44,229`; `src/gpu_engine/GpuIVFPQIndex.cpp:329,339`). No GPU execution here. |
| ELIPS-IO-008 (E2/E3) | File sync propagates errors, directory sync discards errors; checkpoint removes prior segments after publishing manifest. Strong power-loss publication guarantees therefore need filesystem-specific execution (`include/elips/storage/FileSync.hpp:110`; `src/Database.cpp:1718,1735`). |

Existing tests cover basic roundtrip, WAL tails, operation rollback and v2/v3 codecs
(`tests/integration/roundtrip_test.cpp:68`; `tests/recovery/wal_recovery_test.cpp:91`; `tests/unit/m1_durability_atomicity_test.cpp:183`;
`tests/unit/m5_quantization_persistence_test.cpp:242`). Future-version test checks exception class only
(`tests/unit/m5_quantization_persistence_test.cpp:369`); corruption tests accept coarse counts or typed exceptions,
without post-failure original-data preservation (`tests/fuzz/parser_robustness_test.cpp:172`;
`tests/unit/m5_quantization_persistence_test.cpp:401`). Test presence is E2 coverage mapping, not independent proof.

Exact probe compiler/executable argv and exits are in absolute
`/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a5-persistence-recovery1/commands.jsonl:1,2`.
The executable uses literal IDs1/2, vectors(3,4)/(6,8), payload11/22, query(0,0), exact distances5/10;
no RNG/tolerances, GPU mocks, malicious allocation, sanitizer run or timeout occurred.
Underlying preservation diagnostic exit1 is retained; runner completion exit0 only means it captured both cases.
Production/test diff against source commit is empty (`commands.jsonl:3`; `source-preservation.txt`).
Source citations resolve relative to repository root; static claims require separate audit before acceptance.
