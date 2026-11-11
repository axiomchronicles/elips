# Metal baseline status: BLOCKED, Phase 4 NOT STARTED

E0 device-only probe executed independently on AppleM4; source-compiled scalar kernel and
8x8 matrix primitive exact math assertions run normal and with MTL_DEBUG_LAYER=1,
MTL_SHADER_VALIDATION=1. Evidence findings/phase0-environment.md and verifier logs.
This is a Phase0 environment fact and does not establish elips search/lifecycle correctness.

E0 elips Metal configure exits0; build exits1 on offline shader compilation due missing
Metal Toolchain; metallib unavailable. Evidence logs/p0-build/metal-build.txt. Phase0
must pass before Phase1..4; no source fixes are permitted before pre-fix Phase4 baseline.

| Phase4 requirement | Current status / evidence |
|---|---|
| M1 lifecycle/create-destroy1000/leaks | NOT EXECUTED |
| M2 every metric NumPy+FAISSCPU | NOT EXECUTED |
| M3 every Metal index train/add/search/remove/reconstruct | NOT EXECUTED |
| M4 edges/dims/k/NaNInf/layout/huge allocations | NOT EXECUTED |
| M5 CPU-Metal parity with derived precision bounds | NOT EXECUTED |
| M6 concurrency/TSan | NOT EXECUTED |
| M7 stress/soak/watchdog/clone cycles | NOT EXECUTED |
| M8 warmed10run performance+thermal | NOT EXECUTED; no faster claim |
| M9 clone/IO/corruption/golden | NOT EXECUTED |
| M10 CUDA/HIP compilation/static semantics | Compile attempts ENOENT; no E1; NOT EXECUTED; semantic review pending |
| Full elips command-buffer/error/storage/threadgroup/pipeline audit | PENDING |
| Full elips debug/shader validation/sanitizers | NOT EXECUTED; standalone probe insufficient |

Required-tool exception question is pending. No Xcode component downloaded/imported.
No skip, replacement CPU build, or runtime mock is accepted as Metal baseline completion.
