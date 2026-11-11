# Swarm gap register — Phase 1 in progress

Provisional gaps, not the completed Phase3 catalogue. E2 candidates are not executed bugs.
Every source gap remains open; no production fix or T3 exception is approved.

| ID | Severity | Area / gap type | Tier | Evidence | Repro or citation | Owner | Status |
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
| GAP-P0-M-901 | P1 | Independent truth in Metal parity tests / UNTESTED | T1 | E2 | tests/integration/gpu/MetalRealKernelParityTest.cpp:94/:113 elips distance/GPU-output oracle; full tolerance derivation pending | orchestrator | OPEN; differential comparison alone not semantic truth |
| ELIPS-CORE-001 | P1 | WAL raw pointer lifecycle / UNSAFE candidate | T0 | E2 | include/elips/elips.hpp:180; src/Database.cpp:896/:912/:1785/:1664 | orchestrator | OPEN; race/lifetime cited, NOT EXECUTED; needs separate reproducible audit |
| ELIPS-INDEX-001 | P1 | native Flat/HNSW reset / STUB-BROKEN | T0/T1 | E0 Flat/E2 HNSW | logs/a2-indexes/native-reset-run.txt exact new-only truth expectedIDnew/distance5, staleoldID/distance0 survives | orchestrator | OPEN; no productionfix, HNSW execution unavailable fixedseed |
| ELIPS-CORE-002 | P1 | finite Vector normalization / INCORRECT | T0 | E0 | logs/a1-core/domain-boundary-probe.txt: 1e20F->0 and1e-30F notunit; exact1Dtruth1 | orchestrator | OPEN; sourcefixes gated |
| ELIPS-CORE-003 | P1 | Vector uint16 dimension wrap / UNSAFE | T0 | E0 | sameprobe:65536elements reportsdimension0; Vector.hpp:20 | orchestrator | OPEN; format/APIlimit classification pending |
| ELIPS-CORE-004 | P1 candidate | unequal metric spans / UNSAFE | T0 candidate | E0 ASan/E2 contract | logs/a1-core/short-span-asan.txt; src/Metrics.cpp:65 | orchestrator | OPEN; caller-contract classification pending |
| ELIPS-GPU-001 | P1 | GpuGraph search / STUB-MISSING candidate | T0/T1 candidate | E2 | GpuGraphIndex.cpp:115-118 returnscpu_graph search;146-148 ignoresef_search | orchestrator | OPEN; NOT GPU EXECUTED |
| ELIPS-GPU-002 | P1 | hybrid fallback/error paths / UNSAFE candidate | T0 | E2 | GpuHybridIndex.cpp:62-68 CPU onemptyGPUresult; GpuBruteForceIndex.cpp:101-117 errors->empty | orchestrator | OPEN; NOT EXECUTED, no silentfallback approval |
| ELIPS-SEARCH-001 | P1 | QueryBatcher mixedk / INCORRECT candidate | T0 | E2 | QueryBatcher.cpp:56 ks.front and92 batch0.k | orchestrator | OPEN; independentCPU repro pending |

Allrawfailurelogs/independentclaimsare retained. Fullbackendcase catalog awaits Phase3.

| ELIPS-IO-001 | P0 | rejected-open persistence / DATA LOSS | T0 | E0 | logs/orchestrator/phase1-wave1-audit/a5-io.txt: exact unsupported-version StorageError followed by rejected-file and original-record loss, both modes | orchestrator | OPEN; source fix gated |
| ELIPS-BIND-001 | P1 | untrained IVF exception class / BROKEN | T1 | E0 | logs/orchestrator/phase1-wave1-audit/a10-exception.txt: public NotTrainedError mismatch | orchestrator | OPEN |
| ELIPS-BUILD-001 | P1 | vendored build template / MISSING | T1 | E0 | logs/a10-bindings/vendor-configure.txt: cmake/elipsConfig.cmake.in absent | orchestrator | OPEN |
