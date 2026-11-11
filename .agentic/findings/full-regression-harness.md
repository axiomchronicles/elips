---
agent: p0-metal-resume
task: full-post-merge-baseline-administration
status: needs-verify
claims:
  - claim: The runner configures and builds current merged source independently for CPU and Metal, rather than invoking old snapshot binaries.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:100-125
  - claim: Each backend uses a new per-run byte-identical tracked source tree, with source manifests and a final source-drift check.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:81-98,127-136
  - claim: Existing Python venv paths remain lexical and each command receives the original PYTHONPATH and bytecode environment.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:106-110
  - claim: Four configure/build commands and eight suite/type commands run sequentially, with compiler parallelism capped at three.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:111-125,249-265
  - claim: GPU CTest, Python and doctest commands use an atomic exclusive lock released in finally; CPU/type commands do not acquire it.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:60-78,125,173
  - claim: The capture records stdout, stderr, arguments, environment, raw exits, timeout termination and execution errors separately from baseline comparison.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:164-225
  - claim: Old passes becoming failures/skips, removed cases, new non-passing cases and increased failure counts are rejected; fixes and new passing cases are recorded as improvements.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:139-161,201-205
  - claim: Type diagnostics accept removals and line relocation, reject new diagnostics and require a recognized complete mypy result.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:207-219
  - claim: Baseline equality, regression-free comparison and a green full suite are separate flags; exit zero means regression-free comparison only.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:247,264-269
  - claim: The assigned Python source parsed and its help command executed without running builds or GPU tests.
    evidence_level: E0
    evidence: logs/p0-metal-resume/full-harness-syntax.txt; full-harness-help.txt
---

Summary:
- E2 new administration runner builds current source for CPU and Metal before testing.
- E2 two fresh per-run runtime trees preserve current tracked test/package bytes.
- E2 four build stages plus eight C++/Python/doctest/mypy stages execute sequentially.
- E2 full stdout/stderr/exit/env/JUnit evidence is separate from baseline outcome comparison.
- E2 GPU commands serialize through the shared atomic gpu-lock; other stages do not hold it.
- E2 exact test identities remain checked; removed/weakened/new failing cases are regressions.
- E2 recorded failures becoming passes and new passing tests are explicit improvements.
- E2 regression_free does not mean baseline_unchanged or full_suite_green.
- E0 syntax and CLI help executed only; the author ran no full wrapper or GPU command.
- E3 functional correctness of this runner remains pending separate verification and execution.

## Owned deliverables and evidence

Files: `.agentic/tools/full_post_merge_baseline.py` and this report, on branch
`agent/p0-metal-resume`. Earlier `phase0-metal-build.md` is immutable in this task.
All relative evidence paths are rooted at `/Users/kuroyami/TuboxLabProject/ellips/.agentic/`.
No existing tests, original runner, production files, baseline logs or FAISS files were edited.

E2 default STATE resolves from the checkout/script to the existing root .agentic fixture
state; `--state` permits an explicit absolute path. SOURCE defaults to STATE.parent and
`--source` accepts another explicit absolute current checkout. The venv interpreter path
is never resolved through its symlink. Dependencies are reused from the existing CPU and
Metal Python 3.12 venvs without installing packages into them.

E2 CMake source is current SOURCE. Incremental build directories are
`STATE/build/p0-metal-resume/regression/{cpu,metal}`. Fresh snapshot trees are
`STATE/build/p0-metal-resume/regression/<label>/{cpu,metal}-runtime-tree`.
Only tracked regular files are copied; .agentic state is excluded. Extension output points
into its backend's fresh package directory. CMake flags match original baseline build
configuration, with Python and BUILD_TESTING on, Metal backend toggled, CUDA/HIP off,
RelWithDebInfo and at most three compiler jobs. Source inputs are checked again at the end;
concurrent edits or additions prevent a regression-free certification.

## Outcome and failure policy

E2 original immutable references are CPU logs/p0-build and Metal logs/p0-metal-resume.
The expected recorded baselines are CPU C++ 256/0/0 and Python 241/6/17;
Metal C++ 306/0/1 and Python 263/0/1; both doctests 44/1 and strict typing five errors.
These are pass/fail/skip outcome references for stability only, not independent truth for
metric/index correctness. No assertion, tolerance, seed, skip or selection is changed.

E2 every current test's classname/name/status is matched to the original identities,
including duplicate identity counts. Old tests disappearing or becoming non-passing,
new failed/skipped tests and increased failure counts are recorded as regressions.
Old failures/skips becoming passes and new passing tests are recorded as improvements.
Raw JUnit maps and mypy diagnostics remain attached. Diagnostic line relocation is recorded
as changed raw output without inventing a new type error; new diagnostic identities fail.

E2 output directory `STATE/logs/orchestrator/full-regression/<label>` must be new; previous
capture directories and original references are never overwritten. commands.jsonl retains
argv/cwd/env/time/exit/output and result metadata; results.json is atomically replaced after
every completed stage and at finalization. Command output includes both stdout and stderr.

E2 occupied/changed GPU lock, missing tool/path, failed configure/build, or outer timeout
stops the run and records remaining commands NOT EXECUTED. GPU lock release occurs in
finally and does not delete a changed owner. CTest has a real 120-second per-test limit;
outer limits are bounded. Timeout has explicit control exit 124 plus the raw termination
return code. It is not represented as a pass or a skip. Full-suite green requires all 12
stages complete, every execution succeed, no test failure/skip, and a recognized clean
mypy result. Existing baseline failures/skips therefore keep that flag false.

E2 runner exits: 0 for a complete regression-free run, 1 for outcome regressions, 2 for
an interrupted/infrastructure run. `baseline_unchanged`, `regression_free` and
`full_suite_green` are reported separately; legitimate fixes can change the baseline and
still be regression-free. No parity certification follows from any wrapper flag.

## Reproduction and verification boundary

```sh
python3 .agentic/tools/full_post_merge_baseline.py post-merge-wave-001
# Explicit state/current merged source if launched elsewhere:
python3 .agentic/tools/full_post_merge_baseline.py post-merge-wave-002 \
  --state /Users/kuroyami/TuboxLabProject/ellips/.agentic \
  --source /Users/kuroyami/TuboxLabProject/ellips
```

E3 the orchestrator must serialize complete runs because incremental build directories
are shared; gpu-lock serializes GPU execution, not concurrent compiler invocations.
E0 author checks were limited to ast.parse and `--help`, captured in own logs. No full
current-source build/test wrapper was executed by this author. Separate verifier review
and orchestrator execution are required before accepting its E2 implementation claims.
CUDA/HIP NOT EXECUTED; this wrapper selects only CPU and Metal and does not claim E1
backend compilation, mutation score, sanitizer coverage, independent parity or a phase gate.
