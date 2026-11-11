---
phase: 1
area: elips quantization and training
source_base: 92a3dc2649f403aec01b03d5aead7127304f5d19
status: needs-verify
claims:
  - claim: "The saved CPU quantizer probe compiled and linked with ASan/UBSan."
    evidence_level: E1
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/commands.jsonl:1 (exact xcrun clang++ command, exit 0)"
  - claim: "Six deterministic, zero-tolerance arithmetic/IO/error checks passed in the saved valid run."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/commands.jsonl:2; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/valid.txt:1; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/quant_probe.cpp:38"
  - claim: "A 4-bit PQ decoder read beyond its codebook when given code byte 255."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/commands.jsonl:3; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/pq-invalid-code.txt:5 (ASan heap-buffer-overflow; ProductQuantizer.cpp:103 at log line 15; exit -6)"
  - claim: "SQ8 trained on finite endpoints -3e38F/+3e38F encoded zero as 0 and decoded NaN despite a finite float64 bin reference."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/commands.jsonl:4; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/sq-range.txt:3 (exit 1)"
  - claim: "SQ loading accepted serialized metric tag 255 instead of rejecting it with StorageError."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/commands.jsonl:5; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/invalid-metric-load.txt:3 (exit 1)"
  - claim: "Quantizer exposes const encode/decode/LUT/serialization methods and shared const ownership; output spans are caller-owned."
    evidence_level: E2
    evidence: "include/elips/quant_engine/Quantizer.hpp:30; include/elips/quant_engine/QuantParams.hpp:17"
  - claim: "PQ/OPQ store one byte per subspace even below eight bits; SQ8 stores one unsigned byte per dimension."
    evidence_level: E2
    evidence: "include/elips/quant_engine/ProductQuantizer.hpp:45; include/elips/quant_engine/ScalarQuantizer.hpp:41; src/quant_engine/ProductQuantizer.cpp:63; src/quant_engine/ScalarQuantizer.cpp:66"
  - claim: "The public factory validates nonzero dimensions, PQ divisibility/bits, nonempty training and minimum row span; it clamps iteration counts to at least one."
    evidence_level: E2
    evidence: "src/quant_engine/Quantizer.cpp:63; src/quant_engine/Quantizer.cpp:98"
  - claim: "KMeans uses strided deterministic seeds, squared-L2 assignment, float sums/means, empty-cluster row reseeding and an exact centroid-change stop."
    evidence_level: E2
    evidence: "src/quant_engine/KMeans.cpp:182"
  - claim: "OPQ alternates rotated PQ fitting/reconstruction with a Procrustes solve and leaves its final codebook paired with its fitted rotation."
    evidence_level: E2
    evidence: "src/quant_engine/ProductQuantizer.cpp:276; src/quant_engine/KMeans.cpp:323"
  - claim: "PQ and SQ ADC tables contain squared-L2 or negative-dot terms; final scores are sqrt(sum), -dot, or 1-dot for euclidean/dot_product/cosine."
    evidence_level: E2
    evidence: "src/quant_engine/ProductQuantizer.cpp:118; src/quant_engine/ProductQuantizer.cpp:162; src/quant_engine/ScalarQuantizer.cpp:83; src/quant_engine/ScalarQuantizer.cpp:112"
  - claim: "Codec IO dispatches on a leading codec byte; loaders check dimensions, payload lengths and PQ codebook/rotation sizes but cast metric bytes without validation."
    evidence_level: E2
    evidence: "src/quant_engine/Quantizer.cpp:126; src/quant_engine/ProductQuantizer.cpp:185; src/quant_engine/ProductQuantizer.cpp:203; src/quant_engine/ScalarQuantizer.cpp:130; src/quant_engine/ScalarQuantizer.cpp:140"
  - claim: "IndexFlat stores attached-codec codes and scans one LUT; IVFPQ trains PQ on coarse-cell residuals and uses metric-specific ADC offsets."
    evidence_level: E2
    evidence: "src/IndexFlat.cpp:25; src/IndexFlat.cpp:63; src/IndexIVFPQ.cpp:46; src/IndexIVFPQ.cpp:152"
  - claim: "LUT scoring is noexcept and indexes spans directly without checking their sizes or PQ centroid-byte range."
    evidence_level: E2
    evidence: "src/quant_engine/ProductQuantizer.cpp:162; src/quant_engine/ScalarQuantizer.cpp:112"
  - claim: "Public concrete constructors and direct training functions expose paths that do not apply the factory's full invariant checks."
    evidence_level: E2
    evidence: "include/elips/quant_engine/ProductQuantizer.hpp:32; include/elips/quant_engine/ProductQuantizer.hpp:76; src/quant_engine/ProductQuantizer.cpp:255; include/elips/quant_engine/ScalarQuantizer.hpp:73; src/quant_engine/ScalarQuantizer.cpp:26"
  - claim: "refine_fraction is explicitly reserved and unimplemented; this report assigns no deliberate-divergence disposition."
    evidence_level: E2
    evidence: "include/elips/quant_engine/QuantParams.hpp:45"
---

Elips compresses stored fp32 vectors through shared trained codecs and scores full-precision queries with asymmetric distance tables.
PQ, OPQ and SQ8 share the Quantizer API; IVFPQ additionally trains coarse centroids and residual PQ.
Saved CPU evidence contains six passing exact checks and three failures, including an ASan out-of-bounds read.
The architecture below is static evidence, not general correctness, recall, concurrency or performance proof.
No new probes were run during report recovery. CUDA/HIP NOT EXECUTED; no quantizer Metal execution is claimed.
This is a Phase1 report awaiting independent audit; source and tests remain unchanged.

Source citations are repository-relative at the source_base above, read in `/Users/kuroyami/TuboxLabProject/ellips/.agentic/worktrees/a3-report-recovery`. E0 means saved execution with command/output; E1 means compilation/linking only; E2 means source inspection; E3 means inference. The earlier writer's captured probe source is evidence provenance, not a repository test change. `docs/_redesign` is unverified background/intent, not current behavior proof.

The key types are `CodecId` (persisted tags none=0, pq=1, opq=2, sq8=3), `QuantParams`, abstract noncopyable/nonmovable `Quantizer`, `ProductQuantizer`, `ScalarQuantizer`, and detail KMeans/matrix helpers (E2: QuantParams.hpp:21, Quantizer.hpp:30, detail/KMeans.hpp:22). The public surface includes codec string conversion, validation, default subspace selection, width estimation, factory `train`/`load`, metric/dimension/codec queries, span encode/decode, allocating convenience wrappers, LUT construction/scoring, and serialization (E2: Quantizer.hpp:39, :65, :87, :102; Quantizer.cpp:13).

| Codec/data | Current representation and control flow (E2) |
| --- | --- |
| PQ | For dimension D, M subspaces and K=2^bits, each subvector has D/M floats. Codebook is subspace → centroid → component, K·D floats; code is M bytes, not packed bits. Each byte is the nearest squared-L2 centroid ID; decode concatenates selected centroids. ProductQuantizer.hpp:91; ProductQuantizer.cpp:59, :88; KMeans.cpp:166. |
| OPQ | PQ plus a row-major D·D float rotation. Encode/query LUT apply R; decode applies Rᵀ. Training starts with identity, rotates all rows, trains/codes/reconstructs PQ, then updates R except after the last fit. ProductQuantizer.cpp:41, :50, :127, :276. |
| SQ8 | Owns D minima and D scales `(max-min)/255`; constant columns use scale 1. Encode rounds a clamped level to uint8; decode is `min + code·scale`. ScalarQuantizer.hpp:77; ScalarQuantizer.cpp:26, :52, :70. |
| KMeans | Row-major input, caller output K·D; temporary K·D sums and K counts. Seeds row min(n−1,c·max(1,n/K)); ties keep the first winning centroid. Empty clusters select row c%n, which can repeat when K>n. KMeans.cpp:182. |

Training factory invariants are D>0 for compression, bits∈[4,8], explicit M dividing D, n>0 and at least n·D input floats. Extra floats are accepted. Default M is the largest divisor at or below max(1,D/8). The factory rejects codec none, chooses SQ directly, or invokes PQ with at least one Lloyd iteration and OPQ with at least one alternation when selected (E2: Quantizer.cpp:46, :63, :98). `train_sample_cap=100000` is advisory to callers; factory training itself does not sample (E2: Quantizer.hpp:95; Quantizer.cpp:98).

PQ training gathers each subspace into n·(D/M) scratch floats and calls KMeans independently (E2: KMeans.cpp:249). OPQ additionally retains two n·D float matrices, n·M codes, rotation and matrix-solve temporaries (E2: ProductQuantizer.cpp:280; KMeans.cpp:334). The Procrustes implementation uses scaled Newton–Schulz, up to 32 iterations, then orthonormalizes; zero/nonfinite bounds or nonfinite iterates return identity. Budget exhaustion repairs the matrix rather than always returning identity, despite the header's broader fallback description (E2: KMeans.cpp:336, :346, :375; detail/KMeans.hpp:50). Monotonic OPQ convergence and platform-wide byte reproducibility are not established by the saved executions.

ADC keeps the query in fp32 and allocates a query table: PQ has M·K floats; SQ has D·256. For euclidean, per-component squared differences are summed and square-rooted; dot_product returns negative dot; cosine returns 1−dot and performs no normalization inside these codec methods. PQ nearest-centroid encoding remains squared-L2 regardless of the stored scoring metric (E2: ProductQuantizer.cpp:135, :170; ScalarQuantizer.cpp:91, :119; KMeans.cpp:166). The loop structure gives O(K·D) LUT construction and O(M) PQ/O(D) SQ gathers per candidate, plus O(D²) OPQ rotation; no speedup benchmark is claimed (E2: ProductQuantizer.cpp:118; ScalarQuantizer.cpp:83; KMeans.cpp:295).

`IndexFlat` owns a shared const codec and stores codes instead of fp32 rows when attached. Add encodes; search/range search build one query LUT and scan; snapshot export decodes fp32 interchange rows, while import re-encodes those rows through its attached codec (E2: IndexFlat.hpp:29; IndexFlat.cpp:25, :63, :96, :133, :172). `IndexIVFPQ` owns its PQ through unique_ptr: train fits coarse KMeans, subtracts assigned centroids, trains residual PQ, clears postings and marks trained. Euclidean search builds q−centroid LUTs per probed list; dot/cosine share a raw-q LUT and add −dot(q,centroid) (E2: IndexIVFPQ.hpp:82; IndexIVFPQ.cpp:46, :152). These callers were not exercised by the saved codec probe.

Codec lifetime follows owning vectors and shared/unique pointers; input/output spans are borrowed for the call, and const vector accessors borrow codec-owned codebooks/minima/scales/rotation (E2: Quantizer.hpp:47, :79; ProductQuantizer.hpp:66; ScalarQuantizer.hpp:66). Methods use local scratch and read codec state; there is no codec mutex or mutable cache in the inspected fields. The API promises concurrent const use, but callers must coordinate shared output buffers/streams and retain the codec while borrowed references are used (E2: Quantizer.hpp:20; ProductQuantizer.hpp:98; ScalarQuantizer.hpp:77; E3: caller synchronization/lifetime implication). No concurrency, race or lifetime execution proof is claimed.

Encode requires exact input dimension and sufficient code output; decode requires sufficient code and float output; query LUT requires exact dimension. Violations throw DimensionMismatch or InvalidVector (E2: ProductQuantizer.cpp:71, :88, :118; ScalarQuantizer.cpp:52, :70, :83). Factory parameter/empty-set errors use ConfigError, short training input uses InvalidVector, and codec IO uses StorageError for unknown tags, truncation and checked header/size inconsistencies (E2: Quantizer.cpp:63, :98, :126; ProductQuantizer.cpp:203; ScalarQuantizer.cpp:140).

Serialized codec state starts with codec/metric/D. SQ writes raw float minima then scales; PQ adds M/bits/codebook length and raw floats, followed by rotation length/raw floats. Codec payload functions have no local magic/version and do not check ostream success before returning. Load checks lengths and dimension/shape constraints, including OPQ tag versus rotation presence, but not metric membership, finite numeric payloads or rotation orthogonality (E2: ProductQuantizer.cpp:185, :203; ScalarQuantizer.cpp:130, :140). This describes local codec payloads only, not the outer database format.

The saved checks use deterministic arithmetic fixtures, seed=none and tolerance=0. Expected values come from known inputs/math, not code-under-test outputs: PQ code/decode 7 and L2 distance 2 for query 9; serialized PQ against those same known values; SQ integer bounds plus constant column and L2=2; SQ dot distance −372; KMeans pair means {1,11}; and the exact wrong-dimension exception (E0: absolute `valid.txt` above; fixture quant_probe.cpp:38–45). This narrow success does not cover OPQ, cosine, arbitrary floats, corrupted lengths, large datasets or index recall.

| Candidate finding | Evidence and current limit |
| --- | --- |
| ELIPS-QUANT-001: corrupted PQ byte | E0: `quant_probe pq-invalid-code`, captured command at `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/commands.jsonl:3`, output `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/pq-invalid-code.txt:5`; byte 255 with 4-bit K=16 triggers ASan read at ProductQuantizer.cpp:103, exit −6. Decode checks span widths, not centroid range. OPQ decode and LUT have analogous unchecked indexing statically, not separately executed. |
| ELIPS-QUANT-002: SQ finite-range overflow | E0: `quant_probe sq-range`, commands.jsonl:4 and `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/sq-range.txt:3`, exit 1. For finite ±3e38F, float64 reference has bin 128 and finite center ≈1.17647e36; actual code 0 decodes NaN. E2: float subtraction at ScalarQuantizer.cpp:42 overflows the representable range; decode at :79 combines zero with infinite scale. |
| ELIPS-QUANT-003: malformed metric accepted | E0: `quant_probe invalid-metric-load`, commands.jsonl:5 and `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/invalid-metric-load.txt:3`, exit 1. SQ byte 255 is accepted. E2: casts at ScalarQuantizer.cpp:141 and ProductQuantizer.cpp:205 lack membership checks; PQ case not executed. |
| Unchecked public/internal invariants | E2: concrete constructors accept vectors/shape fields without validation; direct PQ train divides by pq_dim before its limited bit guard (ProductQuantizer.hpp:76; ProductQuantizer.cpp:255). KMeans helper spans rely on caller lengths and silently return for selected zero/invalid dimensions (KMeans.cpp:182, :249). No direct-call failure probe is claimed. |
| LUT and numeric validation gaps | E2: noexcept scorers trust table/code spans (ProductQuantizer.cpp:162; ScalarQuantizer.cpp:112). Factory does not reject unknown CodecId values or nonfinite rows; numerical payloads are accepted without finite/scale checks (Quantizer.cpp:63, :98; ScalarQuantizer.cpp:140; ProductQuantizer.cpp:203). No extra execution outcome is inferred. |
| Reserved reranking | E2: refine_fraction is expressly unimplemented (QuantParams.hpp:45). The header's ADR reference/prior intent is not a Phase3 T3 adjudication. |

Exact full build and run commands are preserved in `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/commands.jsonl`; each output log includes its command and exit. Earlier source-preservation evidence is `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a3-quantization/source-preservation.txt:1` (`git diff --exit-code -- src include tests bindings CMakeLists.txt cmake scripts`, exit 0). Recovery authored only this report. Findings require independent claim audit and later phase adjudication; no fixes, GPU parity or T0/T1 completion is claimed.
