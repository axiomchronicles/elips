---
claims:
  - claim: elips is a C++ repository with CMake, GoogleTest, Python pybind11 bindings and C API
    evidence_level: E2
    evidence: CMakeLists.txt:194,240,243,371; bindings/python/elips_python.cpp
  - claim: default Metal build selection is Apple-specific, with separately selectable CUDA and ROCm
    evidence_level: E2
    evidence: CMakeLists.txt:124-126
  - claim: GPU correctness baseline has an explicit hidden-hang skip
    evidence_level: E2
    evidence: tests/unit/gpu/GpuMemoryManagerTest.cpp:114
  - claim: supplied FAISS checkout declares a Metal extension
    evidence_level: E2
    evidence: tmp/faiss/CMakeLists.txt:103; tmp/faiss/faiss/gpu_metal/CMakeLists.txt:33
---

Phase 0 recon summary; build/runtime claims delegated to baseline helpers.
ELIPS_DIR overridden to repository root; supplied FAISS_DIR is tmp/faiss, read-only.
C++/CMake core with C and Python bindings, database/WAL/query/filter layers,
Flat/HNSW/IVFFlat/IVFPQ/IVFSQ indexes, PQ/SQ/KMeans quantization and
common GPU layer plus Metal/CUDA/HIP backends. Existing tests include unit,
integration, fuzz, Python and GPU groups. Docs are a separate web project.
FAISS checkout is C++/CMake plus Python bindings and CPU/CUDA GPU tests.
Its local Metal extension must not be mistaken for upstream FAISS semantics.

Phase gates and complete capability classification remain pending; no correctness
or parity conclusions follow from file presence.
