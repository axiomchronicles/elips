# Swarm integrity and shared paths
ROOT=/Users/kuroyami/TuboxLabProject/ellips
STATE=/Users/kuroyami/TuboxLabProject/ellips/.agentic
FAISS=/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss (READ ONLY, never modify).
E0: executed here, exact command + captured output. Only E0 supports works/passes/verified.
E1: compiled/linked only. E2: static review with file:line. E3: inference. CUDA/HIP NOT EXECUTED.
Independent truth only (NumPy/math/FAISS CPU). No no-crash/shape-only/tautology assertions, mocked GPU, widened tolerances, skips hiding failures, sleeps to dodge races, first-ID-only assertions for ties, or unlogged seeds.
Failing test requires a BUG fix. Test edits require written justification reviewed by another agent. Never weaken/delete tests; test count and covered line count only increase. Every skip/xfail needs gap + owner.
No author verifies own work. No stubs/TODO/unimplemented/silent GPU fallback.
Own worktree and branch agent/<task-id> only. No edits beyond ownership. Only orchestrator merges, one cluster at a time with full suite after each merge. Commit reports/source changes.
No rm -rf outside worktrees, force push, FAISS edits, or installs outside venv/build dir. Preserve MIT attribution for adapted FAISS code.
One append-only heartbeat file per agent at every milestone: {ts,agent,task,status,milestone,next,blockers,evidence}. Status queued/running/blocked/needs-verify/verified/failed.
GPU/Metal tests and benchmarks require atomic STATE/gpu-lock directory (mkdir; record owner; release in finally); never concurrent. Builds may run concurrently. Do not hold the lock for unrelated CPU work.
Report YAML header with claims: [{claim,evidence_level,evidence: command or file:line}], <=15-line summary, prose <=400 lines. Cite absolute logs/commands. Reports are deliverables, failed baseline tests are captured evidence rather than an excuse to hide them.
Stop when done, blocked >2 milestones, or same error 3 times; report without thrashing. If STATE/STOP appears, finish current wave and report.

Authorization update 2026-11-11: user explicitly approved Xcode installation and all commands required by the project. This overrides the original install-location restriction for the approved required Xcode component and necessary project commands. Do not ask again for the same authorization. Continue isolating other dependencies in build/venv where practical. FAISS read-only, test preservation, ownership, independent verification and strict phase gates remain mandatory. Toolchain27B47 is installed; evidence logs/orchestrator/toolchain-resume/.
