# Persistent mission

User mission: orchestrate a multi-agent engineering swarm bringing elips vector DB to FAISS correctness/feature/GPU semantic parity with adversarial proof. Orchestrator does planning, fanout, monitoring, independent claim audit, merges and gates; deep engineering belongs to agents.

Root path is repository root; FAISS path override tmp/faiss is READ ONLY. All state .agentic; resume it on later turns. STOP file halts after current wave. Native runtime concurrency four total (one orchestrator plus three agents); independent owned branches agent/<task-id> and worktrees. Only orchestrator merges clusters, full suite after each; regressions reverted. GPU tests/perf/device probes serialized via atomic gpu-lock.

Evidence: E0 executed exact command/output; E1 compiled/linked only; E2 static file:line; E3 inference. Only E0 works/passes/verified. CUDA/HIP NOT EXECUTED absent actual E0 hardware evidence. Every claim labeled. Integrity details in specs/integrity.md. One append-only heartbeat file per worker. Ownership declared before launch. >=20% random claim sample per report; >10% false sample rejects report. Never self-verify fixes. Reports YAML claims, <=15-line summary, <=400 lines.

Phases and gates:
0. Recon, exact Mac commands, CPU/Metal builds, existing suite 3x, tool/device facts/limits, FAISS CPU oracle smoke, CUDA/HIP compilation attempts. Gate: elips builds incl Metal, baseline recorded, oracle works, environment written.
1. Ten elips reports: core, indexes, quant/train, search, IO, GPU common, Metal, CUDA, HIP, bindings/build/tests. Gate all reports, audited architecture synthesis.
2. FAISS read-only reports: core, indexes, quantizers, search, train/factory, IO, GPU architecture, GPU principles, test patterns incl copyable truth/recall/tolerance/edge/concurrency/IO templates. Gate architectures incl GPU synthesized.
3. Area auditor/devil advocate pairs plus independent adjudicator: core/index/quant/search/IO/train/CPU perf/GPU common/Metal/CUDA/HIP/tests/build+bindings. Row capability/FAISS/elips/gap/tier/severity/evidence/repro. Gap types MISSING/BROKEN/PARTIAL/STUB/INCORRECT/UNSAFE/UNTESTED/SLOWER-BY-DESIGN/DIVERGES-ON-PURPOSE. Gate each P0/P1 has E0 repro or E2 exact citation; contract+matrix+prioritized triage. No automatic T1 reduction.
4. BEFORE fixes, real serialized Metal E2E baseline: lifecycle1000, metrics vs math+FAISSCPU, every GPU index train/add/search/remove/reconstruct, edges empty/k limits/odd+huge dims/dup/zero/NaNInf/denormal/layout/batch1..1e6/over max buffer, CPU-Metal derived fp32 bounds, concurrency+TSan, stress/soak+leaks, perf warmup+10 runs med/p95+thermal, IO+clone+corrupt+golden, CUDA/HIP compile/review NOT EXECUTED. Command-buffer status/errors, storage sync, threadgroup bounds, pipeline races, SIMD assumptions, precision, debug+shader validation. Gate complete real statuses.
5. T0 then T1 then value-ordered T2 clusters: failing independent-truth test E0 first, complete fixes, full suite, consistent GPU ports, separate verifier new adversarial probes, orchestrator merge+full suite. Test changes need written wrong-test rationale and another-agent review; no deleted/weakened tests.
6. FAISS-style oracle/differential/property/edge/error/IO/concurrency/leak/recall tests all executable features/backends, logged seeds, derived thresholds. Mutation verifier injects off-by-one/sign/sync/tie/stride/tile/fp16 mutants; >=90% critical kill, each survivor triaged. Coverage lines+branches all changes, report critical uncovered.
7. Cold red-team full diff, fuzz, ASan/UBSan/TSan, Metal debug+shader full suite, leaks, full regression3x, CUDA/HIP drift review. Loop5/6 until clean or accepted.
8. FINAL_REPORT.md architectures+comparison, contract/gaps+linked evidence, REAL backend matrix, performance methods/raw, mutation/coverage/sanitizer, explicit NOT VERIFIED, exact reproduction, merge history cites gaps.

Scope: T0 bugs ALWAYS fixed. T1 serious FAISS user core indexes, metrics, semantics, add/remove/reconstruct, IO/training/GPU clone+search each backend. T2 extended secondary types/quantizers/searchparams/selectors, value ordered budget. T3 explicit justification including intent evidence for deliberate divergence; unknown intent remains gap. Every FAISS capability fixed/T3/open.

Exit: ALL T0/T1 independently verified E0 CPU+Metal; T2 fixed/deferred reason; Metal E2E green under debug/shader/sanitizers; >=90% critical mutation gate, no forbidden patterns; full suite stable3x; honest FINAL_REPORT. Otherwise stop and state exact stage/blocker/remaining.

Escalate only irreversible/API/format changes, T1 clearly exceeds available budget, or missing required tools/permissions; recommended concise default, continue unblocked work. No response/elapsed time is approval.
