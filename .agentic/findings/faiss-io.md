---
agent: f6-io
phase: 2
area: FAISS IO, serialization, inverted lists, mmap and ownership
status: needs-verify
faiss_source_commit: f777f7d82d30a444febaa29654296738d85b3f7a
claims:
  - claim: "Public readers offer owning unique_ptr and legacy caller-deleted raw-pointer results; filename, FILE and abstract sequential IO media are supported."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/index_io.h:18; tmp/faiss/faiss/impl/io.h:13; tmp/faiss/faiss/impl/index_read.cpp:3432"
  - claim: "Index serialization starts with a per-type fourcc, writes parent/child state using native scalar sizes and size_t-prefixed raw vectors, and supports old tags through reader branches."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/impl/index_write.cpp:79; tmp/faiss/faiss/impl/io_macros.h:101; tmp/faiss/faiss/impl/index_read.cpp:2165"
  - claim: "Array inverted lists store full or sparse list sizes followed by contiguous per-list codes and IDs; reader validation checks size framing, sparse pairs and IVF nlist/code_size agreement."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/impl/index_write.cpp:308; tmp/faiss/faiss/impl/index_read.cpp:501; tmp/faiss/faiss/impl/index_read.cpp:724"
  - claim: "InvertedListsIOHook dispatches by fourcc on read and RTTI classname on write; registered hooks transfer ownership to a table that deletes them."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/invlists/InvertedListsIOHook.h:16; tmp/faiss/faiss/invlists/InvertedListsIOHook.cpp:33; tmp/faiss/faiss/invlists/InvertedListsIOHook.cpp:78"
  - claim: "IO_FLAG_MMAP maps serialized ArrayInvertedLists through the on-disk hook; IO_FLAG_MMAP_IFC creates shared-owner mapped vector views via a different reader."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/index_io.h:65; tmp/faiss/faiss/impl/index_read.cpp:700; tmp/faiss/faiss/impl/index_read.cpp:3452; tmp/faiss/faiss/impl/index_read.cpp:200"
  - claim: "Mapped views retain shared mapping ownership, whereas ZeroCopyIOReader views use a null owner and depend on the caller's buffer lifetime."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/impl/maybe_owned_vector.h:43; tmp/faiss/faiss/impl/index_read.cpp:200; tmp/faiss/faiss/impl/index_read.cpp:236; tmp/faiss/faiss/impl/zerocopy_io.h:16"
  - claim: "Reviewed deserialization paths hold partially built objects in unique_ptr and install owned nested quantizers/lists/wrappers, whose destructors delete those resources."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/impl/index_read.cpp:1587; tmp/faiss/faiss/impl/index_read.cpp:724; tmp/faiss/faiss/impl/index_read.cpp:2517; tmp/faiss/faiss/IndexIVF.cpp:54; tmp/faiss/faiss/IndexIVF.cpp:1658"
  - claim: "The ordinary allocating path checks canonical bool bytes, configurable per-vector bytes, dimensions/counts and selected overflow/shape invariants; loop and lattice-radius limits default to disabled."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/impl/io_macros.h:38; tmp/faiss/faiss/impl/io_macros.h:69; tmp/faiss/faiss/impl/index_read.cpp:92; tmp/faiss/faiss/impl/index_read.cpp:286; tmp/faiss/faiss/impl/index_read.cpp:1817"
  - claim: "Mapped/zero-copy view accounting uses unchecked multiplication/addition and rounds partial bytes up to items; view reads bypass READVECTOR's allocation cap."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/impl/mapped_io.cpp:288; tmp/faiss/faiss/impl/zerocopy_io.cpp:18; tmp/faiss/faiss/impl/index_read.cpp:182; tmp/faiss/faiss/impl/index_read.cpp:260"
  - claim: "The external on-disk metadata reader checks list count but has no offset/capacity/file-length validation in that path; ArrayInvertedLists-to-on-disk conversion checks overflow and mapped-file bounds."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/invlists/OnDiskInvertedLists.cpp:716; tmp/faiss/faiss/invlists/OnDiskInvertedLists.cpp:269; tmp/faiss/faiss/invlists/OnDiskInvertedLists.cpp:805"
  - claim: "PQ persists dimensions, M, nbits and centroids; IVF persists coarse index, nlist/nprobe and direct map, while IVFPQ precomputed tables are recomputed unless skipped."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/impl/index_write.cpp:186; tmp/faiss/faiss/impl/index_write.cpp:491; tmp/faiss/faiss/impl/index_read.cpp:736; tmp/faiss/faiss/impl/index_read.cpp:1688"
  - claim: "Flags are type/path-specific: HNSW's writer can omit storage, while wrapper child writes and IVF quantizer reads shown here do not forward their outer flags."
    evidence_level: E2
    evidence: "tmp/faiss/faiss/index_io.h:50; tmp/faiss/faiss/impl/index_write.cpp:934; tmp/faiss/faiss/impl/index_write.cpp:867; tmp/faiss/faiss/impl/index_write.cpp:892; tmp/faiss/faiss/impl/index_read.cpp:1591"
  - claim: "The bounded installed-FAISS CPU diagnostic passes exact original-vector/label/squared-L2/metadata checks for Flat default/mmap, IDMap2 bytes, and IVF default/mmap, after original objects are released."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f6-io/commands.jsonl:1; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f6-io/io-probe.txt:2; /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/f6-io/io_probe.py:10"
  - claim: "The bounded CPU standalone-PQ roundtrip passes exact specified centroid/dimension/nearest-centroid-code checks."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f6-io/io-probe.txt:7; /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/f6-io/io_probe.py:85"
  - claim: "Ordinary CPU filename reads reject unknown tag and truncated header/body with exact captured RuntimeErrors and preserve every owned build file byte-for-byte."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f6-io/io-probe.txt:8; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f6-io/io-probe.txt:10; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f6-io/io-probe.txt:12"
  - claim: "Cross-ABI/endian interchange and crash-atomic publication require caller-level contracts beyond these native object codecs and direct file writers."
    evidence_level: E3
    evidence: "Inference from tmp/faiss/faiss/impl/io_macros.h:101; tmp/faiss/faiss/impl/index_write.cpp:1330; tmp/faiss/faiss/impl/io.cpp:100"
---

FAISS serializes runtime index/model state, including nested components and learned codebooks.
The format uses per-type tags and native field layouts, without a global version envelope here.
Two mmap routes have different storage, ownership and validation behavior.
Regular readers return owned graphs; explicit zero-copy readers borrow their input memory.
E0: five small index routes and one specified PQ model satisfy independent original-data truth.
E0: wrong tag and two truncations yield exact RuntimeErrors and preserve the fixture files.
E2: caps, bool checks, arithmetic checks and RAII cover reviewed paths, without universal safety proof.
E2: mapped item accounting, external on-disk metadata and flag propagation need later safety audit.
CPU execution used installed faiss 1.16.0; matching version does not establish matching source revision.
CUDA/HIP NOT EXECUTED; no GPU execution, compilation, leak/race/fuzz or power-loss evidence.
No source/tests changed; this report requires a different verifier and grants no parity/T3 approval.

YAML source citations resolve from repository root; prose basenames resolve in `tmp/faiss/faiss/impl`,
and other FAISS paths resolve within read-only `tmp/faiss`.
The E0 package location/options are captured at `logs/f6-io/io-probe.txt:1`; its embedded build paths
refer to `/Users/runner/work/faiss/...`, so E0 must not be treated as compilation of this checkout.

| Layer / entry points | State and contract (E2) |
|---|---|
| `Index`, `IndexBinary` | dimension, count, training state, metric/metric argument plus subtype payload (`faiss/impl/index_write.cpp:103`; binary checks `faiss/impl/index_read.cpp:3490`). |
| `read/write_index[_binary]` | Filename/borrowed FILE/IOReader-IOWriter; `_up` transfers a unique owner; raw readers release it to caller (`faiss/index_io.h:42`; `faiss/impl/index_read.cpp:3432`). |
| `read/write_VectorTransform` | Type tag, matrix/bias or transform-specific parameters, dimensions/training state; generic linear transform includes OPQ (`faiss/impl/index_write.cpp:116,144,180`). |
| `read/write_ProductQuantizer` | Standalone learned model, not an Index envelope; dimension/M/bits/centroids, derived values restored by reader (`faiss/impl/index_write.cpp:186`; `faiss/impl/index_read.cpp:736`). |
| `read/write_InvertedLists` | `il00` absent; `ilar` Array; `ilp2` Panorama; hooks include `ilod` OnDisk and Block (`faiss/impl/index_write.cpp:274`; `faiss/invlists/InvertedListsIOHook.cpp:35`). |
| Python arrays / pickle | NumPy uint8 via VectorIOWriter; deserialize copies into VectorIOReader. Pickle carries serialized `this`, then transfers the restored SWIG pointer (`faiss/python/__init__.py:590`; `faiss/python/class_wrappers.py:1243`). |

**Format, compatibility and why (E2 unless marked E3).** Fourcc selects the class, then parent
fields precede child fields; empty constructors supply defaults. The format comment explicitly
calls for replacing tags when layouts change and retaining old readers (`index_write.cpp:79`).
Examples: Flat `IxFI/IxF2/IxFl`; IDMap/IDMap2 `IxMp/IxM2`; PreTransform `IxPT`; HNSW `IHNf`;
IVFFlat legacy `IvFl/IvFL` versus current `IwFl` (`index_write.cpp:518,766,859,887,894`;
`index_read.cpp:2165,2244`). PCA accepts several historical tags (`index_read.cpp:312`).
`WRITE1` writes sizeof(field), `WRITEVECTOR` writes size_t plus raw storage; Flat's special
vector length counts floats while its stored vector uses bytes (`io_macros.h:101,110`).
E3: neither package semantic version nor fourcc alone proves cross-platform wire compatibility.
The reviewed top-level framing has no checksum, endian marker or universal file-version field.

Persisted state is operational: IDs, codes/vectors, coarse quantizer, direct map, search settings,
transforms and graph topology. HNSW saves levels/offsets/neighbors and efConstruction/efSearch
(`index_write.cpp:360`); reader derives similarity direction from saved metric because failing
to do so would invert IP rankings (`index_read.cpp:2673`). IDMap2 rebuilds its reverse map from
the persisted forward map (`index_write.cpp:889`; `index_read.cpp:2568`). IVFPQ explicitly
recomputes precomputed tables because it is cheaper than storing them (`index_read.cpp:1688`).
E3: learned model reload supports search continuation; it is not a promise to restore every
training parameter, transient cache, caller payload, database transaction or training RNG.

**Lists, mmap and why (E2).** Level1Quantizer separates training/coarse assignment from list
storage (`IndexIVF.h:25`). Array lists choose sparse size pairs when at most half are nonempty,
then emit one contiguous data region for mmap (`index_write.cpp:312,340`). Codes precede IDs.
The ordinary reader resizes and reads one list at a time, so replacing it with a mapped view
releases that allocation before the next list and bounds peak heap to one list (`index_read.cpp:665`).
OnDisk list layout is codes[capacity*code_size] followed by IDs[capacity], with size<=capacity.
Free slots and power-of-two capacities enable resizing; comments recommend Array lists plus
merge for incremental ingestion because direct on-disk add is slow (`OnDiskInvertedLists.h:32`).
Prefetch uses threads; returned code/ID pointers still require release hooks or Scoped wrappers
(`OnDiskInvertedLists.h:56`; `InvertedLists.h:79,219`). InvertedLists permits concurrent reads
and updates, but resize/add concurrency only across different lists (`InvertedLists.h:51`).
This is not a serializer snapshot or concurrent write/checkpoint guarantee.

| Flag / route | Behavior and lifetime (E2) |
|---|---|
| `MMAP` = `SKIP_IVF_DATA \| 0x646f0000` | Upper tag bits route `ilar` to `ilod`; FileIOReader only. Maps the serialized file read-only, stores compact offsets, checks arithmetic/file bounds, owns munmap (`index_read.cpp:700`; `OnDiskInvertedLists.cpp:772`). |
| `MMAP_IFC` = 1<<9 | Filename/FILE wrappers create MappedFileIOReader. MaybeOwnedVector views retain shared mapping owner beyond reader lifetime; mapping uses PROT_READ/MAP_SHARED on this platform (`index_read.cpp:3452,200`; `mapped_io.cpp:60`). |
| `READ_ONLY`, `ONDISK_SAME_DIR` | OnDisk `ilod` maps external backing file read-only or read/write; same-dir rebases the stored basename against FileIOReader.name (`OnDiskInvertedLists.cpp:719,739`; `index_io.h:50`). |
| `SKIP_IVF_DATA`, cache/storage flags | Type-specific. OnDisk can omit actual mapping; `ilar` dispatch needs suitable upper hook bits. SKIP_PRECOMPUTE_TABLE avoids IVFPQ table rebuild; PQ_SKIP_SDC_TABLE prevents graph-distance/build operations documented in header; HNSW writer SKIP_STORAGE emits `null` (`index_io.h:55`; `index_read.cpp:700,1693`; `index_write.cpp:934`). |
| Explicit `ZeroCopyIOReader` | Raw caller pointer, no owner. View vectors must not outlive buffer; standard Python deserialize instead copies its byte array (`zerocopy_io.h:16`; `index_read.cpp:236`; `python/__init__.py:597`). |

View size-changing operations assert that storage is owned (`maybe_owned_vector.h:261`);
the container also exposes mutable T pointers (`maybe_owned_vector.h:40,48`). E3: read-only
mapped mutation requires caller discipline; a view is not a writable copy-on-write container.
`ilod` index files store metadata/path/totsize, not external codes/IDs (`OnDiskInvertedLists.cpp:693`).
E3: distributing such an index requires preserving its backing file and path relationship.

**Errors, resource bounds and cleanup (E2).** READANDCHECK/WRITEANDCHECK require exact item counts
and throw FaissException messages containing reader/writer name and errno text (`io_macros.h:24,89`).
Unknown Index tags throw an explicit type error (`index_read.cpp:3422`); unsupported writer
types/transforms throw (`index_write.cpp:1320,177`). Native file open errors throw; owned FILEs
close on wrapper destruction, borrowed FILEs remain caller-owned. Close errors only print to
stderr (`io.cpp:64,74,98,108`). Vector readers own byte storage; buffered wrappers borrow their
underlying IO object and aggregate small calls (`io.h:53,102`). Neither direct filename writer
nor these wrappers provides transactional publish, rename/fsync or writer locking (`io.cpp:100`).

Ordinary READVECTOR caps each allocation at the configured limit (default 1 TiB), checks
element-size overflow, resizes before attempting body read (`io_macros.h:69`). Bool input is
validated through a byte to avoid undefined noncanonical loads (`io_macros.h:38`). Index header
checks d in [0,2^20], ntotal>=0 and metric conversion; Flat verifies ntotal*code_size via
mul_no_overflow (`index_read.cpp:286,1817`). PQ checks M/bits, codebook sizes and derived-table
allocation before restoring centroids (`index_read.cpp:736`). Float nested Index recursion is
thread-local bounded at 50; loop/radius caps are configurable globals, not thread-safe to mutate
during readers (`index_read.cpp:1726`; `index_io.h:120`). These are individual limits, not a
remaining-input or total-memory/work budget; allocation failures may still propagate.

RAII holds local Index/transform/list objects through errors; ownership flags are installed for
deserialized child components. IVF list agreement is checked before releasing its temporary;
Refine holds both children until validation completes (`index_read.cpp:724,2517`). Reviewed
destructors delete quantizer/lists (`IndexIVF.cpp:54,1658`). The old write-file TODO about read
leaks (`index_write.cpp:94`) is not proof that current readers leak or that all paths are safe.
No destructor-count, sanitizer or allocation-failure execution was performed here.

**Source weaknesses / unresolved caller contracts.** These remain for independent Phase3 audit.

- E2/E3: Mapped and zero-copy view reads use ceil(bytes/element_size), unchecked size*nitems
  and position additions (`mapped_io.cpp:293`; `zerocopy_io.cpp:23`). Partial elements can be
  reported complete; mapped copy can exceed remaining bytes. READVECTOR cap is bypassed for
  views (`index_read.cpp:260`); hostile multiplication wrap is a separate unexecuted candidate.
- E2/E3: `ilod` validates list count, but stored size/capacity/offset/slots/totsize are not checked
  against file length/layout before do_mmap; backing-file path is accepted directly unless
  rebased (`OnDiskInvertedLists.cpp:716,269`). Invalid layout/truncated or concurrently truncated
  backing files may fault upon later access. No hostile mmap/path probe was run.
- E2/E3: plain SKIP_IVF_DATA on `ilar` routes to a synthesized hook key; absent matching callback
  throws, so it is not universally a list-size-only loader (`index_read.cpp:700`; InvertedListsIOHook.cpp:53).
  Flag forwarding is selective at nested writers/IVF quantizer reader; validate the concrete
  composition before relying on skip or storage policy (`index_write.cpp:867,892`; `index_read.cpp:1591`).
- E3: native format/authenticity, aggregate allocation budget, stable error codes, concurrent
  serialization and crash durability are caller contracts beyond the reviewed codec.

**Bounded CPU evidence.** Exact argv/environment/45-second bound/exit0 are in absolute
`/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f6-io/commands.jsonl:1`.
Original fixture vectors (0,0),(3,4),(6,8), labels101/7/55, query(0,0) give exact squared-L2
0/25/100; k5 pads every missing ID with -1 and score with fp32 max. Every record is reconstructed.
Specified IVF/PQ centroids (0,0),(6,8) are the truth, not a reloaded model's own output; nprobe2
searches both lists. PQ inputs (0,0),(1,0),(6,8) have independently unambiguous codes0/0/1.
Source index and byte buffer release/byte mutation is exercised for regular IDMap2 decoding.
Errors preserved verbatim in `io-probe.txt:8,10,12`: unknown `0x7a7a7a7a ("zzzz")`,
truncated header `0 != 1`, truncated body `23 != 24`; RuntimeError type and all fixture hashes
remain unchanged after rejection. This does not establish malicious-input or mmap-error safety.
Copyable broader IO/ownership/error patterns are `.agentic/faiss-test-patterns.md:257`;
source tests include truncation (`tests/test_io.py:28`) and counted ownership
(`tests/test_read_index_deserialize.cpp:82`), neither executed by this report.
Elips Phase1 persistence saves collection records/codebooks and rebuilds indexes
(`.agentic/findings/elips-persistence.md`); FAISS object snapshots require a separate comparison
from elips's WAL/manifest durability contract. No source fix or T3 disposition is proposed.
