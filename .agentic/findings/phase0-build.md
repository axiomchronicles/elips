---
agent: p0-build
phase: 0
status: needs-verify
claims:
  - claim: CPU targets compiled and linked in an isolated RelWithDebInfo build.
    evidence_level: E1
    evidence: .agentic/logs/p0-build/cpu-configure.txt; cpu-build.txt (exit 0, 68/68)
  - claim: All 256 CPU CTest tests passed on each of three complete runs with zero failures or skips.
    evidence_level: E0
    evidence: .agentic/logs/p0-build/cpu-run-{1,2,3}.txt; cpu-run-{1,2,3}.xml; cpu-test-results.json
  - claim: CPU per-test pass/fail/skip outcomes were identical across the three runs.
    evidence_level: E0
    evidence: .agentic/logs/p0-build/cpu-test-results.json (three status maps compared)
  - claim: Metal configuration completed, but the build failed because the offline Metal Toolchain is missing.
    evidence_level: E0
    evidence: .agentic/logs/p0-build/metal-configure.txt; metal-build.txt:6 (exit 1)
  - claim: Metal test executable and lifecycle probe were not produced; this agent executed no Metal suite.
    evidence_level: E0
    evidence: .agentic/logs/p0-build/baseline-executable-inventory.txt
  - claim: An existing Metal memory-pool test unconditionally skips for a reported backend hang.
    evidence_level: E2
    evidence: tests/unit/gpu/GpuMemoryManagerTest.cpp:114
  - claim: Existing Metal brute-force integration test asserts counts without semantic result distances or IDs.
    evidence_level: E2
    evidence: tests/integration/gpu/MetalBackendTest.cpp:160-186
  - claim: The Python CPU extension compiled and linked; all three Python runs had 241 passed, 6 failed and 17 skipped.
    evidence_level: E0
    evidence: .agentic/logs/p0-build/python-cpu-build.txt; python-run-{1,2,3}.txt/.xml; python-test-results.json
  - claim: Python doctests had 44 passed and 1 failure in the documented mixed scalar/column add call.
    evidence_level: E0
    evidence: .agentic/logs/p0-build/python-doctests.txt/.xml; bindings/python/elips/__init__.py:18
  - claim: Strict mypy reported 5 errors in 3 files across 28 checked source files.
    evidence_level: E0
    evidence: .agentic/logs/p0-build/python-typecheck.txt
  - claim: Older GPU-only intent for Database.gpu_info conflicts with the current unconditional public stub and CPU device-selection tests.
    evidence_level: E2
    evidence: docs/_redesign/_naming_python.md:241; bindings/python/elips/_core.pyi:1022; bindings/python/elips_python.cpp:2949; tests/python/test_device_selection.py:21
  - claim: Runtime copies remain byte-identical to all original tracked files, and source/tests have no git diff.
    evidence_level: E0
    evidence: .agentic/logs/p0-build/runtime-source-identity.txt; source-preservation-check.txt
---

## Summary

- E0 CPU CTest: 256 passed, 0 failed, 0 skipped on all three runs.
- E0 suite elapsed: 45.23s, 45.14s, 45.24s; not benchmark measurements.
- E1 CPU default core, CLI, benchmark and test targets compiled and linked.
- E0 Metal configure exit 0; build exit 1: missing Apple Metal Toolchain.
- E0 Metal suite runs 1/2/3: NOT EXECUTED; no test binary exists.
- E2 GAP-P0-001: an unconditional skip hides a claimed Metal hang.
- E2 GAP-P0-005: Metal brute-force integration test has only count assertions.
- E2 Existing mocked-GPU tests receive no real-GPU parity credit.
- E0 Python 3x: each 241 passed / 6 failed / 17 skipped; doctests 44 passed / 1 failed; mypy 5 errors.
- Phase 0 gate remains blocked on Metal build/execution. No source/test edits.

## Configuration and evidence locations

E2 source revision: f0d28ee68ac70f0a77fb966775f3b62a61c6da79; worker branch agent/p0-build based on state commit 6e8c9c7. SOURCE=/Users/kuroyami/TuboxLabProject/ellips/.agentic/worktrees/p0-build. STATE=/Users/kuroyami/TuboxLabProject/ellips/.agentic. All outputs are under STATE/build/p0-build or STATE/logs/p0-build; FAISS is untouched.

E0 toolchain: CMake 4.4.2, AppleClang 21.0.0.21000401, Ninja. Both configurations use RelWithDebInfo, BUILD_TESTING=ON, ELIPS_ENABLE_CUDA=OFF, ELIPS_ENABLE_ROCM=OFF. CPU uses Metal OFF; Metal uses ON. Default CLI and benchmark options retained. Default Python option is OFF (E2 CMakeLists.txt:371), so Python tests require a separate binding build. Exact cache entries: baseline-build-configs.txt. Parallel compiler cap: four total jobs, two per build.

E0 CMake FetchContent downloaded googletest v1.15.2 into isolated build trees; no global dependency install occurred. The append-only command receipts include arguments, working directories, timestamps, exit codes and output paths: [commands.jsonl](../logs/p0-build/commands.jsonl). Each log begins with COMMAND/CWD and ends with EXIT_CODE.

## Executed CPU baseline

| Run | Passed | Failed | Skipped | Elapsed | Exit | Evidence |
|---|---:|---:|---:|---:|---:|---|
| 1 | 256 | 0 | 0 | 45.23s | 0 | E0 cpu-run-1.txt + .xml |
| 2 | 256 | 0 | 0 | 45.14s | 0 | E0 cpu-run-2.txt + .xml |
| 3 | 256 | 0 | 0 | 45.24s | 0 | E0 cpu-run-3.txt + .xml |

E0 every test name and status is recorded in [cpu-test-results.json](../logs/p0-build/cpu-test-results.json). Discovery: cpu-discover.txt, cpu-discover-json.txt, cpu-gtest-list.txt. Status maps were compared and found identical across all three runs. No CPU baseline flakiness was observed in this sample; this does not establish absence of all intermittent failures.

## Metal blocker

E0 failed shader command, from metal-build.txt:

```sh
/usr/bin/xcrun -sdk macosx metal -c "/Users/kuroyami/TuboxLabProject/ellips/.agentic/worktrees/p0-build/src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal" -o "/Users/kuroyami/TuboxLabProject/ellips/.agentic/build/p0-build/metal/src/gpu_engine/backends/metal/elips_distance_kernels.air"
```

E0 captured output at metal-build.txt:6:

```text
error: error: cannot execute tool 'metal' due to missing Metal Toolchain; use: xcodebuild -downloadComponent MetalToolchain
```

E0 Metal configure succeeded; build exited 1. No complete test binary, GPU lifecycle probe or core archive exists in that build, as captured in baseline-executable-inventory.txt. Metal runs 1, 2 and 3 are NOT EXECUTED, not skipped or passed. No CPU fallback substituted for Metal execution. No GPU lock was acquired because this agent performed no GPU execution. The environment helper independently reported a source-compiled Metal device probe; that does not complete this elips build.

E3 Apple's suggested system component download conflicts with the user's install-directory constraint. Orchestrator owns the missing-tool exception request. This agent did not install the toolchain or repeatedly retry the missing component.

## Preserved integrity gaps and skipped-test accounting

| Gap | Evidence | Location | Finding |
|---|---|---|---|
| GAP-P0-001 | E2 | tests/unit/gpu/GpuMemoryManagerTest.cpp:114 | GpuMemoryPoolTest.acquire_and_release unconditionally GTEST_SKIP for a claimed Metal hang. P1/T0. Owner assigned by orchestrator. |
| GAP-P0-005 | E2 | tests/integration/gpu/MetalBackendTest.cpp:160 | brute_force_index_search checks build success, ntotal and results.size only; semantic output untested. P1/T1. Owner assigned by orchestrator. |
| provisional test-coverage gap | E2 | tests/unit/gpu/TestRecordingBackend.hpp:16, :92 | RecordingBackend simulates GPU calls and computes distances through elips::distance; neither real GPU execution nor independent metric truth. |
| provisional batching coverage gap | E2 | tests/unit/gpu/QueryBatcherTest.cpp:11 | Synthetic search output establishes batching plumbing, not real backend search correctness. |

E0 actual skipped-test inventory: zero skipped CPU tests; Metal tests did not execute. E2 complete source GTEST_SKIP sites, test names and lines: [source-gtest-skip-inventory.json](../logs/p0-build/source-gtest-skip-inventory.json). Conditional no-device skips are preserved and need gap/owner accounting before final exit criteria. CUDA/HIP tests were not compiled in these configurations, NOT EXECUTED.

E2 `--gtest_also_run_disabled_tests` does not remove an unconditional GTEST_SKIP. E2 record_id_test.cpp:37 sleeps 2ms for a timestamp-prefix test; that is not evidence of sleeping to conceal a race. No skip/xfail/#if0/test deletion or tolerance change was introduced by this agent.

E0 source declarations inventory: 312 C++ TEST declarations and 180 Python test functions before parametrization. These are not execution/coverage counts. CPU CTest covers 256 cases. E2 other declared C++ cases are conditional backend tests; fuzz targets and consumer packaging smoke checks are separate workflows.

## Full Python CPU baseline

E0 Python 3.12.15 was selected from /opt/homebrew/bin/python3.12 because default python3 is 3.15 and the repository pins pybind11 2.13.6 (E2 CMakeLists.txt:389). Selection of an already installed supported interpreter avoids a new toolchain install. Venv: STATE/build/p0-build/python-venv. Exact install: venv/bin/python -m pip install --disable-pip-version-check 'numpy<3' pytest mypy. E0 installed versions: NumPy 2.5.4, pytest 9.2.0, mypy 2.4.1; complete pins in python-pip-freeze.txt. All installs stayed inside the owned venv/build tree.

E0 tests insert bindings/python ahead of PYTHONPATH. To preserve source ownership, tracked repository files were copied unchanged into STATE/build/p0-build/python-runtime-tree, and CMake ELIPS_PYTHON_OUTPUT_DIR emits the extension into that copy. python-runtime-copy-manifest.json lists every copied file. runtime-source-identity.txt compares SHA256 digests of every copied tracked file; source-preservation-check.txt records no source/test diff. Tests were not adapted, weakened or patched.

E1 binding build: isolated python-cpu directory, Metal/CUDA/ROCM OFF, Python ON, tests/CLI/bench OFF, PYTHON_EXECUTABLE set to venv Python. It compiled and linked 24 targets. E0 runtime inventory confirms the emitted extension path and has_gpu=False; this is a CPU-only build, not a Metal fallback.

| Run | Passed | Failed | Skipped | Collected | Duration | Exit | Evidence |
|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 241 | 6 | 17 | 264 | 9.99s | 1 | E0 python-run-1.txt/.xml |
| 2 | 241 | 6 | 17 | 264 | 9.75s | 1 | E0 python-run-2.txt/.xml |
| 3 | 241 | 6 | 17 | 264 | 10.31s | 1 | E0 python-run-3.txt/.xml |

E0 identical per-test outcomes across all three runs: [python-test-results.json](../logs/p0-build/python-test-results.json). No observed status flakiness; full Python baseline is failing. E0 doctests: 44 passed, 1 failed; strict mypy: 5 errors in 3 files, 28 checked source files. Binding demo and getting-started each exit 0; these are demonstration commands, not independent semantic proof.

| Gap | Tier/severity proposal | Evidence | Failure and cause |
|---|---|---|---|
| GAP-P0-006 | T1/P1 | E0 python-run-1.xml; E2 bindings/python/elips_python.cpp:3154-3158; docs/gpu/index.md:17 | bf_knn CPU oracle test fails AttributeError: bf_knn absent. The entire binding is gated by ELIPS_GPU_ENABLED although CPU exact bf_knn is advertised. CPU binding parity gap, not incorrect numeric-result evidence because it never reached search. |
| GAP-P0-007 | T1/P1 OPEN | E0 python-run-{1,2,3}.xml; E2 bindings/python/elips_python.cpp:2949-2951; _core.pyi:1022; docs/_redesign/_naming_python.md:241 | Five CPU device-selection tests fail AttributeError on Database.gpu_info. Older design notes say 'Keep (GPU build only)', but the current public stub exposes gpu_info unconditionally, and tests require CPU metadata. This remains an OPEN public API/build contract gap; the older note does not justify a new skip or test edit. The missing method prevents verification of CPU selection, warning and precedence results. |
| GAP-P0-008 | T1/P1 | E0 python-doctests.txt; E2 bindings/python/elips/__init__.py:18, collection/collection.py:457, _internal/coercion.py:64 | Documented docs.add(text='alpha design note', metadatas=[...]) raises ValueError 'record input requires a vector, text, or document with text'. Presence of metadatas selects the column branch, which drops the scalar text. API/doc mixed-form disagreement remains open; no test/doc alteration made. |
| GAP-P0-009 | T2/P2 | E0 python-typecheck.txt | Strict typing errors: _hydration.py:54 and engine.py:198 missing dict type args; collection.py:337/:353 StoredRecord mismatch; collection.py:623 str-or-None passed to str parameter. |

All failure groups remain open. E2 older GPU-only gpu_info intent conflicts with the current unconditional public stub; it does not justify changing or skipping these tests. Current README.md:86/:104 and _core.pyi:1783 also expose standalone bf_knn, corroborating GAP-P0-006. A separate verifier reviewed the public contract disagreement; orchestrator directed GAP-P0-007 to remain OPEN. No source or tests were changed in this baseline wave. Any future test change still requires written justification reviewed by a different agent.

## Explicit Python skip/gap/owner inventory

E0 17 actual skips per run. Owner is orchestrator until a later wave assigns implementation or verification ownership. GAP-P0-010 covers unavailable execution/API coverage in this CPU-only build; GAP-P0-011 covers untested CPU-only device-string rejection; GAP-P0-012 covers the deliberate seam-file exemption. These are accounting rows, not approval to retain skips at the exit gate.

| Test (tests/python/) | Gap ID | Owner | E0 skip reason |
|---|---|---|---|
| test_bf_knn_large::test_bf_knn_metal_matches_numpy_oracle_and_cpu | GAP-P0-010 | orchestrator | no runtime Metal device |
| test_device_selection::test_device_metal_uses_gpu | GAP-P0-010 | orchestrator | no runtime Metal device |
| test_device_selection::test_unknown_device_string_is_rejected | GAP-P0-011 | orchestrator | device-string parsing requires GPU bindings |
| test_exposed_surface::test_can_fit_index_scales_with_request_size | GAP-P0-010 | orchestrator | no GPU device available |
| test_exposed_surface::test_gpu_select_returns_a_usable_handle | GAP-P0-010 | orchestrator | no GPU device available |
| test_exposed_surface::test_gpu_distance_kernel_matches_the_cpu | GAP-P0-010 | orchestrator | no GPU device available |
| test_exposed_surface::test_gpu_top_k_selects_the_nearest | GAP-P0-010 | orchestrator | no GPU device available |
| test_exposed_surface::test_gpu_kernels_validate_their_inputs | GAP-P0-010 | orchestrator | no GPU device available |
| test_exposed_surface::test_closed_gpu_handle_refuses_work | GAP-P0-010 | orchestrator | no GPU device available |
| test_exposed_surface::test_gpu_memory_accounting_is_consistent | GAP-P0-010 | orchestrator | no GPU device available |
| test_exposed_surface::test_gpu_profiler_records_and_clears | GAP-P0-010 | orchestrator | no GPU device available |
| test_exposed_surface::test_accelerator_returns_none_or_a_handle | GAP-P0-010 | orchestrator | no GPU device available |
| test_exposed_surface::test_accelerator_search_finds_the_nearest_neighbour | GAP-P0-010 | orchestrator | no GPU device available |
| test_exposed_surface::test_accelerator_raw_handle_is_reachable | GAP-P0-010 | orchestrator | no GPU device available |
| test_gpu_memory_cycles::test_metal_create_destroy_cycles_are_bounded | GAP-P0-010 | orchestrator | no runtime Metal device |
| test_gpu_memory_cycles::test_bf_knn_metal_repeated_dispatch_stays_correct | GAP-P0-010 | orchestrator | no runtime Metal device |
| test_native_seam::test_modules_import_the_seam_not_the_extension[_native.py] | GAP-P0-012 | orchestrator | the seam is the one module allowed to import the extension |

E2 other source-level GTEST_SKIP sites from source-gtest-skip-inventory.json also use GAP-P0-010/orchestrator for unavailable-device accounting, except the hidden hang skip GAP-P0-001/orchestrator. Those C++ sites did not execute in this wave.

## Reproduction

```sh
SOURCE=/Users/kuroyami/TuboxLabProject/ellips/.agentic/worktrees/p0-build
STATE=/Users/kuroyami/TuboxLabProject/ellips/.agentic
cmake -S "$SOURCE" -B "$STATE/build/p0-build/cpu" -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DBUILD_TESTING=ON -DELIPS_ENABLE_METAL=OFF -DELIPS_ENABLE_CUDA=OFF -DELIPS_ENABLE_ROCM=OFF
cmake --build "$STATE/build/p0-build/cpu" --parallel 2
ctest --test-dir "$STATE/build/p0-build/cpu" --output-on-failure --output-junit "$STATE/logs/p0-build/audit-cpu-run-1.xml" -j 1
ctest --test-dir "$STATE/build/p0-build/cpu" --output-on-failure --output-junit "$STATE/logs/p0-build/audit-cpu-run-2.xml" -j 1
ctest --test-dir "$STATE/build/p0-build/cpu" --output-on-failure --output-junit "$STATE/logs/p0-build/audit-cpu-run-3.xml" -j 1
cmake -S "$SOURCE" -B "$STATE/build/p0-build/metal" -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DBUILD_TESTING=ON -DELIPS_ENABLE_METAL=ON -DELIPS_ENABLE_CUDA=OFF -DELIPS_ENABLE_ROCM=OFF
cmake --build "$STATE/build/p0-build/metal" --parallel 2
```

E3 reproduction expectation: CPU baseline can be rerun; Metal remains blocked while component state is unchanged. Use distinct audit log filenames to preserve original evidence.

E0 exact Python command pattern (run from the unchanged runtime copy; audit output paths below preserve originals):

```sh
STATE=/Users/kuroyami/TuboxLabProject/ellips/.agentic
cd "$STATE/build/p0-build/python-runtime-tree"
PYTHONPATH="$PWD/bindings/python" "$STATE/build/p0-build/python-venv/bin/python" -m pytest tests/python -q -ra --junitxml="$STATE/logs/p0-build/audit-python-run.xml" -o cache_dir="$STATE/build/p0-build/pytest-cache"
PYTHONPATH="$PWD/bindings/python" "$STATE/build/p0-build/python-venv/bin/python" -m pytest --doctest-modules bindings/python/elips -q -ra -o cache_dir="$STATE/build/p0-build/pytest-cache"
cd bindings/python
"$STATE/build/p0-build/python-venv/bin/python" -m mypy --strict --cache-dir "$STATE/build/p0-build/mypy-cache" elips
```

Complete configure/install/copy/build commands are captured in commands.jsonl and python_baseline_runner.py, both under STATE/logs/p0-build. Test seed literals are captured in test-seed-inventory.txt; no new random seed was introduced.

## Not verified

Metal elips runtime and CTest stability, debug layer, shader validation, GPU safety/leaks, Metal Python execution, sanitizer builds, line/branch coverage, mutation gate, CUDA/HIP compilation and execution. CUDA/HIP NOT EXECUTED. This is baseline evidence awaiting independent audit, not final correctness certification.
