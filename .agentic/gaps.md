# Baseline gap register — Phase 0 blocked

This is not the complete Phase 3 capability audit. No production fix or T3 exception
has been approved. The orchestrator owns open gaps until implementation waves assign them.
Every failure remains preserved. Evidence logs are relative to .agentic/.

| ID | Severity | Area / gap type | Tier | Evidence | Repro or citation | Owner | Final wave status |
|---|---|---|---|---|---|---|---|
| GAP-P0-001 | P1 | GPU lifecycle / UNTESTED, hidden reported hang | T0 candidate / T1 tests | E2 | tests/unit/gpu/GpuMemoryManagerTest.cpp:114 unconditional GTEST_SKIP; actual hang NOT EXECUTED | orchestrator | OPEN; skip cannot satisfy final gate |
| GAP-P0-002 | P2 | Reference provenance / contradicted environment assumption | T1 audit input | E0 | findings/phase0-environment.md; tracked Metal history and package MAC_METAL | orchestrator | RESOLVED for local recorded facts; online authentication NOT VERIFIED |
| GAP-P0-003 | P1 | Offline Metal toolchain / MISSING | T1 verification prerequisite | E0 | logs/p0-build/metal-build.txt:6 build exits 1; metallib absent | orchestrator | RESOLVED environment: user-approved installE0; MetalbuildE1 andbaselineE0 recorded |
| GAP-P0-004 | P2 | Aggregate test coverage / UNTESTED | T1 | E2/E0 | CMakeLists.txt:371 optional Python; expanded CPU baseline captured separately | orchestrator | OPEN; default CTest is not the complete repository suite |
| GAP-P0-005 | P1 | Metal search tests / UNTESTED | T1 | E2 | tests/integration/gpu/MetalBackendTest.cpp:160 count-only assertions; tests/unit/gpu/TestRecordingBackend.hpp:16 mocks | orchestrator | OPEN; no real semantic parity credit |
| GAP-P0-006 | P1 | CPU Python bf_knn / MISSING public contract | T1 | E0/E2 | logs/p0-verifier/python-api-failures.txt; bindings/python/elips_python.cpp:3154; README.md:86; _core.pyi:1783 | orchestrator | OPEN; AttributeError, no test edit justified |
| GAP-P0-007 | P1 | CPU gpu_info / PARTIAL conflicting contract | T1 | E0/E2 | same API-failure log; elips_python.cpp:2949; _core.pyi:1022 versus docs/_redesign/_naming_python.md:241 | orchestrator | OPEN; current contract vs older GPU-only intent unresolved |
| GAP-P0-008 | P1 | Documented add scalar text / BROKEN | T0 | E0/E2 | logs/p0-verifier/python-doctest-failure.txt; bindings/python/elips/__init__.py:18; collection/collection.py:457 | orchestrator | OPEN; ValueError, independent repro |
| GAP-P0-009 | P2 | Python typing / BROKEN | T2 | E0 | logs/p0-verifier/python-typecheck.txt: five errors in three files | orchestrator | OPEN; no type workaround applied |
| GAP-P0-010 | P1 | Real GPU execution coverage / UNTESTED | T1 | E0/E2 | findings/phase0-build.md: explicit 17-skip table; logs/p0-build/source-gtest-skip-inventory.json | orchestrator | OPEN; backend tests absent/skipped, no parity credit |
| GAP-P0-011 | P2 | CPU device-string rejection / UNTESTED | T1 | E0 | test_device_selection::test_unknown_device_string_is_rejected skips without GPU bindings | orchestrator | OPEN; runtime error semantics not checked |
| GAP-P0-012 | P3 | Native seam import exemption / UNTESTED | T3 candidate | E0/E2 | tests/python/test_native_seam.py:93 permits sole seam module to import extension | orchestrator | OPEN; explicit intent exists, final disposition pending |

Six Python test failures, one doctest failure, five mypy errors and all skips are retained.
Named actual skips and owners are in the build report, independently checked against all
three JUnit files. Conditional C++ no-device skips use GAP-P0-010/orchestrator, except the
unconditional hidden-hang skip GAP-P0-001. No missing CUDA/HIP execution is called a pass;
compiler inventory achieved no E1. Complete static semantic audits remain pending.

| GAP-P0-M-901 | P1 | Independent truth in Metal parity tests / UNTESTED | T1 | E2 | tests/integration/gpu/MetalRealKernelParityTest.cpp:94/:113 elips distance/GPU-output oracle; full tolerance derivation pending | orchestrator | OPEN; differential comparison alone not semantic truth |

| ELIPS-CORE-001 | P1 | WAL raw pointer lifecycle / UNSAFE candidate | T0 | E2 | include/elips/elips.hpp:180; src/Database.cpp:896/:912/:1785/:1664 | orchestrator | OPEN; race/lifetime cited, NOT EXECUTED; needs separate reproducible audit |
