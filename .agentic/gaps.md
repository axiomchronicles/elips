# Gaps

| ID | Severity | Area | Tier | Evidence | Repro/citation | Owner | Status |
|---|---|---|---|---|---|---|---|
| GAP-P0-001 | P1 | GPU resource safety | T0 | E2 | tests/unit/gpu/GpuMemoryManagerTest.cpp:114, GTEST_SKIP explicitly hides Metal hang | unassigned | open; existing test preserved |
| GAP-P0-002 | P2 | reference provenance | T1 audit input | E2 | supplied tmp/faiss/CMakeLists.txt:103 and faiss/gpu_metal/; provenance check pending | p0-oracle | investigating |
| GAP-P0-003 | P1 | required Metal toolchain | T0 verification blocker | E0 | logs/p0-build/metal-build.txt shader command exits 1; logs/p0-oracle/host-inventory.txt | orchestrator | open; installation authorization pending |
| GAP-P0-004 | P2 | default-suite coverage | T1 | E2 | CMakeLists.txt Python is optional; tests/python outside default CTest | p0-build | open; Python baseline required |
| GAP-P0-005 | P1 | Metal semantic-test coverage | T1 | E2 | tests/integration/gpu/MetalBackendTest.cpp:160-186 only build/ntotal/results.size asserts | p0-build | open; no GPU parity evidence |
| GAP-P0-006 | P1 | CPU Python bf_knn API | T1 | E0/E2 | logs/p0-build/python-run-1.txt; bindings/python/elips_python.cpp:3154; docs/gpu/index.md:17 | pending implementation | open; API absence reproduced |
| GAP-P0-007 | P2 | CPU-only gpu_info/test contract | T1 candidate | E0/E2 | logs/p0-build/python-run-1.txt; elips_python.cpp:2949; docs/_redesign/_naming_python.md:241 GPU-build-only intent | p0-verifier | adjudicating; tests unchanged |
| GAP-P0-008 | P1 | documented Python add scalar text | T0 | E0/E2 | logs/p0-build/python-doctests.txt; __init__.py:18; collection.py:457 | pending implementation | open; ValueError in doctest |
| GAP-P0-009 | P2 | Python strict typing | T2 | E0 | logs/p0-build/python-typecheck.txt five errors in three files | pending implementation | open |
| GAP-P0-010 | P1 | unavailable backend execution / mocked semantics coverage | T1 | E0/E2 | phase0-build.md full17-skip inventory and source-gtest-skip-inventory.json | orchestrator | open; actualGPU coverage pending |
| GAP-P0-011 | P2 | CPU-only device string rejection test | T1 | E0 | test_device_selection unknown_device_string skip: parsing requiresGPUbindings | orchestrator | open; CPU rejection untested |
| GAP-P0-012 | P3 | native seam import exemption skip | T3 candidate | E0/E2 | tests/python/test_native_seam.py:93 explicitly exempts one permitted import module | orchestrator | open; justification/audit pending, not exit-approved |
