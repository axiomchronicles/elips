---
agent: a10-bindings
phase: 1
status: needs-verify
claims:
  - claim: The supported Python facade uses one automatically mirrored native seam, with lazy compatibility exports and explicit deprecation warnings.
    evidence_level: E2
    evidence: bindings/python/elips/_native.py:28,39,92; bindings/python/elips/__init__.py:82,124; bindings/python/elips/native.py:38
  - claim: Collection input coercion checks batch lengths and hashes arbitrary string IDs into native IDs while preserving originals in reserved metadata.
    evidence_level: E2
    evidence: bindings/python/elips/_internal/coercion.py:45,49; bindings/python/elips/collection/collection.py:139,153,208; bindings/python/elips/collection/_hydration.py:23,38
  - claim: The NumPy Index adapter owns its index and label map, accepts forced float32/int64 contiguous conversions, and creates padded two-dimensional output arrays.
    evidence_level: E2
    evidence: bindings/python/elips_python.cpp:408,415,445,463,485,533,553
  - claim: Python vaults borrow database-owned collections; transaction holders retain their Python database and transaction vaults keep their holder alive.
    evidence_level: E2
    evidence: bindings/python/elips_python.cpp:129,2441,2467,2902; bindings/python/elips/collection/collection.py:77
  - claim: Vault and selected GPU calls release the GIL around native work, Python embedder callbacks acquire it, and NumPy Index methods retain it.
    evidence_level: E2
    evidence: bindings/python/elips_python.cpp:249,1838,2420,2721,2746,2911,3032,3051,3158
  - claim: The optional minimal C ABI owns an opaque native index, encodes int64 IDs in RecordID bytes, and reports coarse null/status failures into caller-owned output buffers.
    evidence_level: E2
    evidence: include/elips/c_api/elips.h:7,14,28,53; src/c_api/elips_c_api.cpp:19,50,57,74,88,114
  - claim: CMake selects C++23, PIC, one SIMD baseline and flag-controlled backends; Python and C API are opt-in and Metal defaults to Apple only.
    evidence_level: E2
    evidence: CMakeLists.txt:14,19,56,94,124,134,194,371
  - claim: CTest discovers the explicit native corpus and a GPU lifecycle executable; Python, doctest and typing checks are separate CI steps.
    evidence_level: E2
    evidence: CMakeLists.txt:256,293,319,334,342,345; .github/workflows/test.yml:110,113,118
  - claim: The declared sdist vendor roots omit the CMake package template that configuration requires unconditionally.
    evidence_level: E2
    evidence: bindings/python/setup.py:34,68,77; CMakeLists.txt:481; tests/python/test_packaging.py:96
  - claim: A deterministic reconstruction of those vendor roots fails CPU-only configuration with the exact missing elipsConfig.cmake.in error; no complete sdist or wheel build was attempted.
    evidence_level: E0
    evidence: PYTHONDONTWRITEBYTECODE=1 python3 /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a10-bindings/vendor_config_probe.py; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a10-bindings/vendor-configure.txt (CMake exit 1); vendor-configure-receipt.json
  - claim: An untrained IVF search in the unchanged Phase0 CPU runtime raises native ConfigError and is not an instance of the exported Python NotTrainedError.
    evidence_level: E0
    evidence: /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a10-bindings/untrained-exception-receipt.json (exact argv/env); untrained-exception.txt (diagnostic exit 1)
  - claim: Existing independently captured baseline diagnostics retain missing CPU bf_knn/gpu_info, the scalar-text doctest failure and exactly five strict typing errors.
    evidence_level: E0
    evidence: /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-verifier/python-api-failures.txt; python-doctest-failure.txt; python-typecheck.txt
  - claim: Actual baseline skips have named gap/owner accounting, including the unconditional Metal memory-pool skip and the native-seam exemption.
    evidence_level: E0
    evidence: /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-verifier/python-skip-audit.json; /Users/kuroyami/TuboxLabProject/ellips/.agentic/findings/phase0-build.md:133; phase0-metal-build.md:106
  - claim: Existing test coverage includes fixed mathematical inputs and exact error classes alongside shape/count checks, elips self-oracles, recording backends and unbounded-by-derivation tolerances.
    evidence_level: E2
    evidence: tests/unit/metrics_test.cpp:24; tests/unit/typed_errors_test.cpp:28; tests/python/test_index_api.py:119; tests/unit/gpu/TestRecordingBackend.hpp:16; tests/integration/gpu/MetalBackendTest.cpp:179; tests/integration/gpu/MetalRealKernelParityTest.cpp:25,94,113
  - claim: Sanitizer and WAL fuzzer build entrypoints exist; fuzzer target flags alone do not instrument the linked core's separately compiled translation units.
    evidence_level: E2
    evidence: CMakeLists.txt:28,33,353,359,360; .github/workflows/test.yml:16,27,77
  - claim: CUDA/HIP CI scripts target vendor backend compilation in read-only-source containers and their jobs are non-blocking; this report supplies no CUDA/HIP compilation or execution proof.
    evidence_level: E2
    evidence: .github/workflows/test.yml:149,154,157,163,166; scripts/ci/compile_cuda.sh:33,44,54; scripts/ci/compile_hip.sh:50,61,72
---

Summary:
- E2 map of Python/native/C ABI, build, CI, packaging and existing tests; it is not behavioral verification.
- E0 new CPU diagnostics: missing declared-vendor configure template; untrained-IVF public exception mismatch.
- E0 prior baseline API/doctest/mypy failures and skips remain visible; no complete suite rerun here.
- E2 GIL release and owner retention are explicit but do not prove reentrancy or thread safety.
- E2 corpus mixes independent math, partial assertions, self-oracles, mocked backends and undeveloped tolerance rationale.
- E2 optional build intentions are cited; no optional feature receives a T3/parity disposition.
- CUDA/HIP NOT EXECUTED; no new E1 backend claim, GPU probe, benchmark or source/test edit.
- Report requires a different-agent claim audit; only the orchestrator merges and grants gates.

Source references resolve in `STATE/worktrees/a10-bindings`, branch `agent/a10-bindings`, initial HEAD `90b484bdea6d5292e83a3f1fcf53c7fee534b655`. STATE is `/Users/kuroyami/TuboxLabProject/ellips/.agentic`. Source understanding is E2 unless marked otherwise. Existing [core](elips-core.md), [indexes](elips-indexes.md), [search](elips-search.md), [quantization/training](elips-quantization-training.md) and [persistence](elips-persistence.md) reports own native algorithm/storage details. Historical `docs/_redesign` material is unverified background/intent, not runtime evidence.

| Public layer / key types | Purpose and control flow (E2) |
|---|---|
| `Client`, `PersistentClient`, `Engine` | Client requires dimension or embedder; connect builds Config, attaches embedding/quantization/device policy, calls native open, returns Engine. Explicit GPU config precedes device argument/environment; named unavailable devices reject or warn if fallback allowed. client.py:43,58,76; config/connect.py:218,222,233,247,252. |
| `Collection`, `RecordInput`, `Row`, `Hit`, `CollectionHealth`, `WalRecord` | Collection retains database/vault/embedder. add/upsert normalize scalar/column records, resolve embeddings, call place/place_document; get/delete/update/query delegate and hydrate typed results. Batch query returns one hit-list or a list of hit-lists based on input form. collection.py:69,139,408,477,486,504,528,569,601,683; records/models.py:81,89. |
| `elips.native`, compatibility `core`/`modern`/openers | Native escape hatch exposes Database/Vault/Transaction/Filter and value/enum/AST/WAL/config objects. `_native` derives exports from compiled `_core`; top-level `__all__` is curated, lazy native names remain reachable and demoted AST names warn. __init__.py:82,99,124; _native.py:55,92; core.py:19,28. |
| `Index`, Flat/IVFFlat/IVFPQ/IVFSQ/HNSW factories | train/add/add_with_ids/search/reset + d/ntotal/is_trained/nprobe. IDs map fresh 128-bit native IDs to positional or supplied labels; per-row mutation is not a batch transaction. IVF reset preserves training/nprobe; Flat/HNSW rebuild. cpp:426,434,445,493,563,3046,3074,3138. |
| `bf_knn`, vector/EQL helpers | normalize/magnitude/distance, IDs, tokenization/parse/validate and replay helpers; bf_knn accepts CPU/Metal/auto only, true-L2/negated-IP semantics remain native. Cosine Index/bf assumes normalized inputs. cpp:659,681,701,744,855,1120,3154,3207,3237; prior core/search reports. |
| Accelerator/GpuDevice/GpuMemory/GpuProfiler | Accelerator wraps selected device; metadata, distance/top-k/search/synchronize/telemetry/close. Raw void-pointer allocation/transfer stays C++ only. CPU build has metadata/error helpers and null selection, while device/config classes and Database.gpu_info/stats are conditional. gpu/accelerator.py:147,232,293,399,422; cpp:142,1762,2078,2116,2949. |
| C ABI `elips_index`, metric/status enums | create/add/search/ntotal/free only. Native index is unique-owned; int64 ID roundtrip uses first eight RecordID bytes. Null/invalid dimension/metric rejected; exceptions collapse to NULL/runtime status. No train/batch/range/persistence/metadata/database API; header explicitly records minimal intent and untrained IVF limitation. c_api/elips.h:7,14,37; elips_c_api.cpp:50,59,69,76,91,109,118. |

E2 invariants and conversion: RecordInput requires vector or text/document text and consistent text/document content (records/models.py:89). Column batches must be equal, nonzero length (_internal/coercion.py:45). Arbitrary string IDs use BLAKE2b-128, store `__elips_id__`, reject caller collisions with that reserved metadata key, and hide it on hydration (_hydration.py:23,38,54; collection.py:153). Native metadata conversion distinguishes bool before int and accepts bool/int64/double/string only; iterable vectors are copied into float storage (cpp:56,104). NumPy inputs force float32/int64 C-contiguous storage, potentially copying cast/strided inputs. as_rows checks rank/dimension, ids checks total size rather than rank, k=0 rejects; output owns float32/int64 `(nq,k)` arrays with `+inf/-1` padding (cpp:408,448,464,469,485,533). C pointers/spans and output capacities remain caller preconditions, with no lengths beyond dimension/k supplied; ID uniqueness is a caller precondition (c_api/elips.h:16,53).

E2 lifetime/GIL: nodelete Vault plus reference_internal Database.vault preserves database ownership; the high-level wrapper also retains `_db`. TransactionHolder declares db_ref before txn, and Transaction.vault uses keep_alive (cpp:129,2441,2467,2902). GpuDeviceHandle unique-owns backend/memory, closes on destruction, and telemetry references retain the handle (cpp:148,174,183,1798,1803). Outputs materialize copies rather than borrowing temporary input storage. Vault input conversion precedes GIL release; fetch/scan reacquire before Python objects are built (cpp:2417,2721,2746). PythonTextEmbedder owns a callable and acquires GIL for callback and output checks (cpp:227,249,256,265,302). This provides no reentrancy guarantee: callbacks can reenter the database, and lock/error/destruction interactions require distinct execution audit (E3). Index methods, bf_knn, native open/close retain GIL (E2 cpp:2926,3032,3051,3158). GpuDeviceHandle's plain closed flag and shutdown have no wrapper mutex while kernel calls release GIL; concurrent close/work merits audit, not an E0 race claim (E2 cpp:172,174,194,1838; E3 consequence).

E2 error/type seam: registered native subclasses derive from Python RuntimeError-backed ElipsError; local coercion/comparator errors use TypeError/ValueError, nprobe access on non-IVF uses AttributeError, GPU expected failures become StorageError (cpp:56,85,200,508,599). Compatibility `*Error` aliases preserve class identity, whereas CollectionNotFoundError and NotTrainedError are separately defined Python subclasses (exceptions.py:40,46,54). `_core.pyi` is hand-maintained; `py.typed`/`_core.pyi` are packaged. Index/bf arrays use `object` and `tuple[object,object]`, so typechecking cannot enforce array dtype/rank/output types. The stub declares GPU symbols and documents bf_knn's GPU-enabled-build restriction, while README/current GPU guide advertise CPU exact bf_knn. This contradiction stays open under baseline adjudication (_core.pyi:1022,1751,1783; pyproject.toml:72; README.md:86; docs/gpu/index.md:17).

| Build / CI path | Wiring and limits (E2; no success inferred from declarations) |
|---|---|
| Native core / dependencies | C++23/PIC, warning flags, single generic/neon/avx2/avx512 tier; BLAS flag is explicitly a warned no-op pending a consumer. CLI/bench/test default ON, Python/C/fuzzer OFF. GTest 1.15.2 and pybind11 2.13.6 use FetchContent; local pybind override exists. CMakeLists.txt:14,56,94,180,194,200,213,240,246,353,371,380,389. |
| Backend registration | elips_core publicly links elips_gpu when CUDA/ROCM or Apple Metal enabled. Native GPU tests append only then; real Metal/CUDA/HIP files are individually conditional. CTest gtest discovery plus lifecycle add_test; Python/doctest/mypy are not CTest tests. CMakeLists.txt:124,134,186,293,305,319,328,342,345. |
| Python packaging | setuptools CMakeBuild sets Release, Python ON, tests/CLI/bench OFF, current interpreter/output directory; Darwin ARCHFLAGS select architecture. Version originates in CMake project(VERSION); numpy runtime dependency and Python>=3.11 declared. sdist alone refreshes core_src; MANIFEST includes it. setup.py:83,116,134,163,180; pyproject.toml:14,34,72; MANIFEST.in:1. |
| Installed consumers / C | Export set includes enabled core/GPU/C libraries and headers, version/config targets. Separate find_package consumer and C demo are deliberately outside CTest; their assertions may disappear under NDEBUG, so executing a Release demo is insufficient semantic evidence. CMakeLists.txt:449,466,476,481; cmake/consumer_smoke/CMakeLists.txt:1,13; main.cpp:21; src/c_api/CMakeLists.txt:16; demo.cpp:16. |
| CI native/Python/lint | Ubuntu/macOS/Windows Debug/Release native+Python matrix; Python3.11/12/13 suite/doctest/mypy, Ruff check/format, Linux ASan+UBSan/TSan/default-no-GPU/clang-tidy/WAL fuzz. Python tooling installs pytest/mypy without explicitly installing declared NumPy dependency. .github/workflows/build.yml:29,43,51; test.yml:9,20,31,53,69,91,108. |
| CI release / docs / vendor checks | Wheels CPU Linux/Windows, CPU+Metal macOS, vendor GPU source-only intent is explicit in pyproject.toml:39. Release builds wheels/sdist/CLI and publishes, with no wheel-install test step declared. Docs seed/selftest gates but full tree uses --allow-fail and skips no-exec blocks. Vendor compile jobs continue-on-error; scripts build only backend target. release.yml:33,41,58,76,123; test.yml:141,145,149; scripts/run_doc_snippets.py:89,116. |

| Existing test families | Strength and practical limits (E2) |
|---|---|
| Native metric/error/index/IO | Known math 3-4-5 true-L2 and -6 dot, explicit dimension/untrained error classes, index/quantization/durability/roundtrip/recovery suites registered. Source asserts expected conditions; they do not establish all edge cases. metrics_test.cpp:24,30; typed_errors_test.cpp:28,54; CMakeLists.txt:256; prior area reports. |
| Python bindings/surface/string IDs/embedder | API/coercion/error/metadata/ID/IO/embedding/docstring coverage in tests/python. Index tests include dtype/shape/padding and sampled self-neighbor labels; IVF recall@1 >=0.95 uses elips Flat as truth, factory test mainly count/shape/dtype. test_index_api.py:22,51,63,109,119,133; test_string_ids.py; test_local_embedder.py; test_exposed_surface.py. |
| Independent NumPy bf oracle | Seed2024, squared-L2 known NumPy matrix; compares selected true-distance multisets to sorted optimum. Discards returned distances; lacks explicit label-domain/uniqueness checks and uses allclose atol1e-2 with default rtol, comment alone explains rounding. test_bf_knn_large.py:21,26,31,38,49. This is stronger than shape-only coverage but not a full contract oracle. |
| Real GPU vs test doubles | Metal kernel/IVF differential tests use elips CPU results; top-k selection uses GPU distances as selection truth, isolating selector correctness but not end-to-end metric correctness. RecordingBackend serves unit ownership/routing checks and receives no hardware credit. Count-only brute-force is GAP-P0-005; broader independent-truth deficit GAP-P0-M-901. MetalRealKernelParityTest.cpp:25,94,113; MetalBackendTest.cpp:179; TestRecordingBackend.hpp:16. |
| Lifecycle/concurrency/GIL | Metal cycles use self-nearest IDs then RSS high-water growth<64MiB over150 cycles; 200 repeated dispatches compare to first output. Native concurrency tests mostly counts/errors rather than full histories. GIL test cpu/wall>0.40 and ticks>0 do not logically require >1 core or within-call progress (E3 limitation). test_gpu_memory_cycles.py:45,56,68,78; concurrency/m2_thread_safety_test.cpp:79,106,187; test_gil_release.py:77,84,105,117. |
| Fuzz/sanitizer | Deterministic WAL mutation/truncation/garbage/corrupt-segment tests use seeds20260730/7/99 and bounded/no-crash/count assertions, not complete golden recovery expectations. libFuzzer stages every input to one shared temporary pathname; multi-process fuzzers could collide (E3). Core instrumentation needs ELIPS_SANITIZE=address separately. parser_robustness_test.cpp:74,78,109,121,164,176; fuzz_wal_replay.cpp:20,23,32; CMakeLists.txt:33,360. |
| Seeds/tolerances/seam/package checks | Index RNG1234, GIL seeds7/11/13, quantizer seeds7/11 fixed; quantize_all uses hash(name)%1000 without logging a stable seed. Random-device uses in cited concurrency fixtures create temporary paths, not numerical input. AST seam tests ensure exports match compiled extension, not public stub completeness; packaging AST checks compiled core sources, not all configure inputs. test_index_api.py:15; test_gil_release.py:36,71,94; test_exposed_surface.py:1102; test_packaging.py:96; test_native_seam.py:28. |

E0 existing baselines, not reexecuted here: CPU C++256/0/0 and Python241/6/17; Metal C++306/0/1 and Python263/0/1 on each of three captured runs. Both doctest44/1, mypy five errors. Full suite is not green. Absolute authoritative logs: `STATE/logs/p0-build/{cpu,python}-test-results.json`, `STATE/logs/p0-metal-resume/{metal,python}-test-results.json`, and `STATE/logs/p0-verifier/python-skip-audit.json`; reports [phase0-build.md](phase0-build.md:124), [phase0-metal-build.md](phase0-metal-build.md:78), [phase0-verification.md](phase0-verification.md:22).

| Actual skip set / source-only conditional | Gap / owner and evidence |
|---|---|
| CPU Python15 unavailable-GPU cases; one device-string-parser case; one seam exemption | GAP-P0-010 / orchestrator, GAP-P0-011 / orchestrator, GAP-P0-012 / orchestrator respectively; E0 every named case is listed in phase0-build.md:137 and independently audited in python-skip-audit.json. CPU C++ has zero skips. |
| Metal one C++ acquire_and_release; one Python seam exemption | GAP-P0-001 / orchestrator and GAP-P0-012 / orchestrator; E0 phase0-metal-build.md:106; E2 GpuMemoryManagerTest.cpp:114 and test_native_seam.py:93. Hang itself was not executed. |
| Other absent-device backend sites; single-core GIL conditional; docs no-exec | E2 conditional source only, not actual skips in this task; unavailable GPU sites retain GAP-P0-010 / orchestrator baseline accounting. CUDA/HIP NOT EXECUTED, not skipped/passed. GIL single-core branch test_gil_release.py:79; snippets script:95. No invented executed status. |

| Preserved finding / candidate, owner orchestrator pending area audit | Evidence and unresolved scope |
|---|---|
| Existing GAP-P0-006/007 | E0 missing CPU bf_knn and Database.gpu_info; E2 cpp:3154/2949 vs README.md:86, docs/gpu/index.md:17, _core.pyi:1022/1793. Current bf stub itself says GPU build only; competing contracts require adjudication, not a skip or scope reduction. |
| Existing GAP-P0-008/009 | E0 scalar text+column metadata add drops scalar text and fails RecordInput validation; five strict typing errors in three files. E2 __init__.py:18 -> collection.py:445,457 -> coercion.py:64; exact diagnostics in prior verifier logs. |
| GAP-A10-001 packaging | E0 declared-vendor reconstruction configure exits1 missing cmake/elipsConfig.cmake.in; E2 setup.py:34 vs CMakeLists.txt:481. Full sdist/wheel build remains unexecuted; AST test misses configure-time dependencies. |
| GAP-A10-002 exception identity | E0 untrained IndexIVFFlat search yields ConfigError, public NotTrainedError catch fails. E2 native subclass Errors.hpp:43 / cpp registration:599 vs exceptions.py:46 and docs/python_sdk.md:235. Exact fail retained; no exception hierarchy/API change authorized here. |
| GAP-A10-003 test strength / reproducibility | E2 weak GIL thresholds, self-oracles/partial assertions, hash(name) seed, non-mathematical tolerance comments; E3 these leave specific false-negative risks. Existing GAP-P0-005/M-901 retained rather than duplicated as runtime bugs. |
| GAP-A10-004 fuzzer instrumentation | E2 target-only fuzzer/address/undefined flags versus separately compiled core (CMakeLists.txt:33,359,360); default fuzzer CI omits ELIPS_SANITIZE (test.yml:77). No sanitizer detection-rate or fuzz-success claim. |

Exact E0 probe entrypoints (deterministic inputs, no random seed; receipts preserve argv/env/cwd/output/exit):
```sh
PYTHONDONTWRITEBYTECODE=1 python3 /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a10-bindings/vendor_config_probe.py
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/Users/kuroyami/TuboxLabProject/ellips/.agentic/build/p0-build/python-runtime-tree/bindings/python /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/p0-build/python-venv/bin/python /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/a10-bindings/untrained_exception_probe.py
```
The vendor probe uses a fresh artifact directory and refuses an existing directory; replay requires a new owned destination or a literal saved configure argv from vendor-configure-receipt.json. Its CMake diagnostic exits1, wrapper exits0 after capturing that expected rejection. The untrained probe exits1. Logs are `STATE/logs/a10-bindings/{vendor-configure,untrained-exception}.txt`; neither diagnostic fixes or independently verifies a fix.

Exact later check entrypoints (E2 command map; NOT EXECUTED by this task): required existing-suite CPU/Metal regressions use the separately reviewed unchanged runner below, which snapshots tracked source, directs extension output away from source, serializes GPU commands with gpu-lock, preserves failing baselines and records all12 exact commands. Root owns its output; do not invoke concurrently with GPU work.
```sh
PYTHONDONTWRITEBYTECODE=1 python3 /Users/kuroyami/TuboxLabProject/ellips/.agentic/tools/full_post_merge_baseline.py a10-independent-review --state /Users/kuroyami/TuboxLabProject/ellips/.agentic --source /Users/kuroyami/TuboxLabProject/ellips
```
E2 distinct opt-in consumer/C/fuzzer/sanitizer check commands, preserving their documented intentions rather than declaring optional APIs missing:
```sh
A10_SOURCE=/Users/kuroyami/TuboxLabProject/ellips/.agentic/worktrees/a10-bindings
A10_CHECK=/Users/kuroyami/TuboxLabProject/ellips/.agentic/build/a10-bindings/review
cmake -S "$A10_SOURCE" -B "$A10_CHECK/cpu-c" -G Ninja -DCMAKE_BUILD_TYPE=Debug -DELIPS_ENABLE_METAL=OFF -DELIPS_ENABLE_CUDA=OFF -DELIPS_ENABLE_ROCM=OFF -DELIPS_ENABLE_C_API=ON -DELIPS_ENABLE_PYTHON=OFF -DBUILD_TESTING=ON
cmake --build "$A10_CHECK/cpu-c" --parallel 3
ctest --test-dir "$A10_CHECK/cpu-c" --output-on-failure --timeout 120 -j 1
"$A10_CHECK/cpu-c/src/c_api/elips_c_demo"
cmake --install "$A10_CHECK/cpu-c" --prefix "$A10_CHECK/prefix"
cmake -S "$A10_SOURCE/cmake/consumer_smoke" -B "$A10_CHECK/consumer" -DCMAKE_PREFIX_PATH="$A10_CHECK/prefix" -DCMAKE_BUILD_TYPE=Debug
cmake --build "$A10_CHECK/consumer" --parallel 3
"$A10_CHECK/consumer/elips_consumer_smoke"
cmake -S "$A10_SOURCE" -B "$A10_CHECK/asan" -G Ninja -DCMAKE_BUILD_TYPE=Debug -DELIPS_ENABLE_METAL=OFF -DELIPS_SANITIZE=address
cmake --build "$A10_CHECK/asan" --parallel 3
ctest --test-dir "$A10_CHECK/asan" --output-on-failure --timeout 120 -j 1
cmake -S "$A10_SOURCE" -B "$A10_CHECK/tsan" -G Ninja -DCMAKE_BUILD_TYPE=Debug -DELIPS_ENABLE_METAL=OFF -DELIPS_SANITIZE=thread
cmake --build "$A10_CHECK/tsan" --parallel 3
ctest --test-dir "$A10_CHECK/tsan" --output-on-failure --timeout 120 -j 1
cmake -S "$A10_SOURCE" -B "$A10_CHECK/fuzz" -G Ninja -DCMAKE_BUILD_TYPE=Debug -DCMAKE_CXX_COMPILER=clang++ -DELIPS_ENABLE_METAL=OFF -DELIPS_BUILD_FUZZERS=ON -DBUILD_TESTING=OFF -DELIPS_BUILD_CLI=OFF -DELIPS_BUILD_BENCH=OFF
cmake --build "$A10_CHECK/fuzz" --target elips_fuzz_wal --parallel 3
"$A10_CHECK/fuzz/elips_fuzz_wal" -max_total_time=120 -print_final_stats=1
```
The final three commands mirror the repository fuzzer target wiring, including its instrumentation limit; macOS compiler/runtime suitability remains unexecuted (fuzz_wal_replay.cpp:10). CI lint/snippet/vendor commands are exactly `ruff check .`, `ruff format --check .`, `python scripts/run_doc_snippets.py --selftest`, `PYTHONPATH=bindings/python python scripts/run_doc_snippets.py docs/_redesign/_snippets_seed.md`, `PYTHONPATH=bindings/python python scripts/run_doc_snippets.py --allow-fail docs`, `scripts/ci/compile_cuda.sh`, `scripts/ci/compile_hip.sh` (E2 workflow citations above). Linux clang-tidy CI configures Debug with `-DCMAKE_EXPORT_COMPILE_COMMANDS=ON -DBUILD_TESTING=OFF`, then executes `clang-tidy -p build $(git ls-files 'src/*.cpp')` (test.yml:62,67). Declared CI/release intent is not evidence that any remote workflow or wheel passes. No GPU lock was acquired because this task executed no GPU work; FAISS was neither needed nor written.
