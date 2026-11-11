# FAISS parity mission: NOT COMPLETE

The swarm stopped at the Phase 0 gate. Elips Metal cannot build because the offline
Metal compiler component is missing. No Phase 1–8 gate was granted, and no production
implementation or existing test was changed.

## Executed baseline

| Scope | Actual result | Evidence |
|---|---|---|
| Existing C++ CPU CTest | E0: 256 passed, zero failures/skips on each of three runs; independent replay also 256/256 | [Build report](findings/phase0-build.md), [verification](findings/phase0-verification.md), logs/p0-build/cpu-run-{1,2,3}.xml |
| Existing Python CPU tests | E0: each run had 241 passed, 6 failed, 17 skipped; 264 cases, identical statuses across three runs | Build report; logs/p0-build/python-run-{1,2,3}.xml |
| Python doctests | E0: 44 passed, 1 failed; failure independently reproduced | logs/p0-build/python-doctests.txt; logs/p0-verifier/python-doctest-failure.txt |
| Strict mypy | E0: 5 errors in 3 files, 28 files checked; independently reproduced | logs/p0-build/python-typecheck.txt; logs/p0-verifier/python-typecheck.txt |
| FAISS CPU oracle smoke | E0: 12 exact NumPy cases, independently rerun; seed 20261111 | [Oracle report](findings/phase0-oracle.md); logs/p0-verifier/oracle-smoke-repeat.txt |
| Independent oracle adversary | E0: 420 exact NumPy checks; seed 2026111101 | Verification report; logs/p0-verifier/oracle-adversary.txt |
| Elips Metal build | E0: configure exited 0, build exited 1; test executable absent | logs/p0-build/metal-build.txt |
| Standalone native Metal probe | E0: independently rebuilt scalar/matrix kernels with exact arithmetic assertions; normal and debug/shader validation execution | [Environment report](findings/phase0-environment.md); logs/orchestrator/verifier-metal-{normal,debug}.txt |
| CUDA/HIP | NOT EXECUTED; compiler launches unavailable, no E1 compilation/link evidence | Environment and verification reports |

The oracle checks establish an independent testing oracle on these selected cases.
They do not establish elips parity. Native Metal primitive evidence does not establish
elips GPU index correctness. Existing test quality has unresolved gaps.

## Blocking decision

E0: `xcrun metal` resolves a launcher that cannot execute the missing Metal Toolchain.
`metallib` is unavailable. Elips CMake requires both for offline shader compilation.
The device runtime compiler works on the standalone probe, which does not supply them.

The user's integrity rule 8 forbids installs outside venv/build directories. Xcode import
may write outside those directories. The required-tool exception question is pending;
no response or elapsed time was treated as authorization. No component was downloaded
or imported. The proposed commands are **NOT EXECUTED**:

```sh
xcodebuild -downloadComponent MetalToolchain -exportPath .agentic/build/metal-toolchain
# Xcode import, if needed, requires the pending rule 8 exception:
xcodebuild -importComponent MetalToolchain -importPath <exported-component-bundle>
```

Phase 0 requires elips CPU/Metal builds and recorded baselines. The user's phase sequence
also requires the Phase 4 pre-fix Metal baseline before Phase 5 implementation. Therefore
source fixes remain queued instead of bypassing either gate.

## Environment and reference facts

E0: macOS 27.2.1, arm64, Apple M4, 16 GiB unified memory, 10 physical CPUs.
Measured pipeline SIMD width 32, maximum total threads 1024, threadgroup memory
32,768 bytes, maxBufferLength 9,534,832,640 bytes. Thermal state was nominal at observation;
sustained-load thermal stability was not measured.

Paths:

- ELIPS_DIR: `/Users/kuroyami/TuboxLabProject/ellips` (repository root override).
- FAISS_DIR: `/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss` (read-only override).
- STATE_DIR: `/Users/kuroyami/TuboxLabProject/ellips/.agentic`.

E0: supplied reference HEAD `f777f7d82d30a444febaa29654296738d85b3f7a` includes tracked
Metal files/history. Installed faiss-cpu 1.16.0 advertises MAC_METAL. These facts contradict
the preliminary no-Metal assumption. Tested oracle classes remain CPU IndexFlatL2/IP.
E3: local Git/package metadata does not authenticate online upstream publication or
source-to-wheel equivalence; calling the tracked files custom is unsupported.
E0: tracked reference digest before/after matched across 1,211 files; Git status was clean.

## Open work and scope

E2: [Initial repository map](findings/phase0-recon.md) records build/layout facts.
Full elips, FAISS and FAISS GPU architectures and capability audit are pending Phases 1–3.
[Parity contract](parity-contract.md) is provisional; T0/T1 scope was not reduced.
Every-capability classification has not been completed.

[Gap list](gaps.md), [provisional test matrix](test-matrix.md) and [blocked Metal baseline](metal-baseline.md)
record the current limits. Phase 4 has NOT STARTED. Open findings include:

- E2 GAP-P0-001: an unconditional skip hides a reported Metal hang; the hang itself was not executed.
- E0 GAP-P0-003: missing offline Metal compiler blocks the build.
- E2 GAP-P0-004/005/010: default CTest excludes Python; weak/mocked GPU checks and missing real GPU coverage.
- E0/E2 GAP-P0-006: CPU `bf_knn` is absent despite public contract references.
- E0/E2 GAP-P0-007: current `gpu_info` contract conflicts with older GPU-only intent; no test change is justified yet.
- E0/E2 GAP-P0-008: documented scalar-text/column-metadata add raises ValueError.
- E0 GAP-P0-009: five strict typing errors.
- E0 GAP-P0-011/012: skipped device-string rejection and explicit native-seam exemption need disposition.

Reference provenance GAP-P0-002 is resolved for recorded local facts, with authentication
limits. No source gap is represented as fixed or approved T3.

## Swarm integrity and merge evidence

Two baseline engineers and a distinct verifier used isolated worktrees and branches
`agent/p0-build`, `agent/p0-oracle`, `agent/p0-verifier`. Runtime concurrency is capped
at four including the orchestrator. GPU probes use an exclusive atomic `gpu-lock`.
Per-agent heartbeats are append-only; reports include evidence headers.

E0: verifier sampled 7 of 30 claims, at least 20% per report, with zero false samples.
The orchestrator additionally sampled 2/9 environment, 1/5 oracle, 3/12 build and 2/9
verifier claims, with logged seeds and captured audits. See [claims.md](claims.md).
E0/E2 limits remain explicit. An early 432-check message was corrected to the captured
420 count before report publication.

E0: 523 copied runtime/source files were byte-identical; source/test diffs were empty.
The swarm changed no production code or existing tests, introduced no failure-hiding
skip or tolerance change, installed dependencies only in isolated build/venv paths,
and adapted no FAISS production code. Existing weak patterns remain open. All 17 actual
Python skips have named gap/owner rows; conditional C++ GPU skips are separately accounted.
Accounting does not authorize retaining a failure-hiding skip at the final gate.
Concurrent user `.gitignore` changes were preserved outside swarm commits.

The orchestrator merged each report cluster separately and ran the available C++/Python,
doctest and strict typing baseline after each merge. Known failing statuses must stay
identical; that comparison does not mean the full suite is green.

One post-merge Python invocation omitted baseline PYTHONPATH and failed during collection.
The error was retained, the exact original environment restored, the correction reviewed
by a different agent at E2, and the original 241/6/17 statuses reproduced at E0.
Another audit followed a venv Python symlink to the global interpreter; its error was
retained and the lexical venv path rerun correctly. Neither was attributed to a product bug.

Merge receipts:

- logs/orchestrator/merge-p0-oracle/adjudicated-summary.json
- logs/orchestrator/merge-p0-build/results.json
- logs/orchestrator/merge-p0-verifier/results.json

Final merge receipt status is recorded in [gate-state.json](gate-state.json).

## NOT VERIFIED

No valid performance benchmark: warmup, ten-run median/p95 comparisons and sustained
thermal observations are pending. Suite elapsed times are not benchmark measurements.
No faster claim is made.

Line/branch coverage, mutation kill score, full ASan/UBSan/TSan, leak/lifecycle tests,
soak/watchdog checks, fuzzing, and a fully green regression suite repeated three times
are NOT VERIFIED. Debug/shader validation covered the standalone device probe only.
Elips Metal index semantics, clone/IO fidelity and concurrency remain NOT VERIFIED.
CUDA/HIP are NOT EXECUTED, with no E1 evidence; full static semantic review is also pending.

## Reproduction and resume

Exact command receipts include argv, cwd, timestamps, exit code and captured output:
logs/p0-build/commands.jsonl, logs/p0-oracle/commands.jsonl,
logs/p0-verifier/commands.jsonl and logs/orchestrator/. Reports retain full build/install
commands and standalone probe/oracle sources. Python bindings use existing Python 3.12
because pinned pybind11 does not support the default Python 3.15; FAISS uses a separate
Python 3.15 venv. No shared/global package installation occurred.

```sh
ctest --test-dir .agentic/build/p0-build/cpu --output-on-failure -j 1
.agentic/venv/faiss-oracle/bin/python .agentic/logs/p0-verifier/oracle_adversary.py
python3 .agentic/tools/post_merge_baseline.py fresh-available-baseline
cmake --build .agentic/build/p0-build/metal --parallel 2
```

The last command remains blocked without the compiler. Ignored logs/build artifacts
are retained locally; a clone-only reproduction must rebuild dependencies and recover
standalone sources embedded in the committed reports.

Resume from [gate state](gate-state.json), [ledger](ledger.md), [mission](mission.md)
and [decisions](decisions.md). Finish Phase 0 Metal build and existing baselines three
times, including the Python Metal configuration, then audit and clear the gate.
Complete Phases 1–4 before fixes; independently verify all T0/T1, classify T2/T3,
complete real CPU/GPU adversarial tests, reach at least 90% critical mutation kills,
measure coverage, run sanitizers and red-team checks, stabilize the full suite green
across three runs, and replace this status report with the complete parity deliverable.

The mission exit criteria remain unmet.
