# Provisional Phase 0 test matrix

Not the Phase3 complete feature/backend matrix. Source presence is never runtime proof.

| Feature / test scope | CPU | Metal | CUDA | HIP |
|---|---|---|---|---|
| Existing C++ CTest | E0 256/256, zero failures/skips, three identical runs; independent replay256/256 | NOT EXECUTED; offline compiler missing | NOT EXECUTED; no nvcc, no E1 | NOT EXECUTED; no hipcc, no E1 |
| Existing Python tests, CPU-only native build | E0 241 passed/6failed/17skipped on each of3 runs,264 collected | NOT EXECUTED; build blocked | NOT EXECUTED | NOT EXECUTED |
| Python doctests | E0 44passed/1failed | NOT EXECUTED | NOT EXECUTED | NOT EXECUTED |
| Python mypy strict | E0 exits1,5errors in3files | NOT EXECUTED | NOT EXECUTED | NOT EXECUTED |
| FAISS IndexFlat CPU oracle L2/IP | E0 12 smoke checks + independent420 checks, seeds20261111/2026111101 | Not used as oracle here | NOT EXECUTED | NOT EXECUTED |
| Standalone device scalar/matrix primitives | Not elips feature | E0 math assertions normal+debug+shader validation, independently rebuilt; NOT elips index evidence | NOT EXECUTED | NOT EXECUTED |
| Flat/HNSW/IVFFlat/IVFPQ/IVFSQ FAISS differential parity | NOT VERIFIED (Phase5/6 not started) | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED |
| Search metrics/ties/NaN/limits, remove/reconstruct/clone, IO robustness | NOT VERIFIED across full elips API | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED |
| Concurrency, lifecycle1000, soak/leak, perf protocol | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED |
| Mutation/line+branch coverage/sanitizers | NOT RUN | NOT RUN | NOT RUN | NOT RUN |

Evidence: findings/phase0-build.md, phase0-environment.md, phase0-oracle.md,
phase0-verification.md (pending final commit). Raw commands/output/JUnit in logs/p0-build,
logs/p0-oracle and logs/p0-verifier. Existing GPU skips/mocks/count-only checks earn no
real backend semantics credit. Six Python failures remain preserved, including conflicting
CPU-only API contracts; no test changes justified yet. All skipped cases must have IDs/owners
in baseline skip inventory before a final gate.
