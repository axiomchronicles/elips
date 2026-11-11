---
agent: p0-metal-resume
task: full-post-merge-baseline-administration
status: needs-verify
claims:
  - claim: The runner configures and builds current merged source independently for CPU and Metal, rather than invoking old snapshot binaries.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:109
  - claim: Each backend uses a new per-run byte-identical tracked source tree, with source manifests and a final source-drift check.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:90,136
  - claim: Existing Python venv paths remain lexical and each command receives the original PYTHONPATH and bytecode environment.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:109,119
  - claim: Four configure/build commands and eight suite/type commands run sequentially, with compiler parallelism capped at three.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:109,241
  - claim: GPU CTest, Python and doctest commands use an atomic exclusive lock released in finally; CPU/type commands do not acquire it.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:69,109
  - claim: The capture records stdout, stderr, arguments, environment, raw exits, timeout termination and execution errors separately from baseline comparison.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:173,233
  - claim: Duplicate JUnit identities are rejected in both inputs; old passes becoming failures/skips, removed cases, new non-passing cases and increased failure counts are rejected, with fixes/new passes recorded separately.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:42,148,173
  - claim: Type diagnostics accept removals and line relocation, reject new diagnostics and require a recognized complete mypy result.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:220,224
  - claim: Baseline equality, regression-free comparison and a green full suite are separate flags; exit zero means regression-free comparison only.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:259,277
  - claim: Syntax/help and read-only duplicate-input checks executed without builds or GPU tests; fourteen existing baseline JUnit files had unique identities.
    evidence_level: E0
    evidence: logs/p0-metal-resume/full-harness-syntax.txt; full-harness-help.txt; duplicate-identity-correction/results.json
---

Summary:
- E2 new administration runner builds current source for CPU and Metal before testing.
- E2 two fresh per-run runtime trees preserve current tracked test/package bytes.
- E2 four build stages plus eight C++/Python/doctest/mypy stages execute sequentially.
- E2 full stdout/stderr/exit/env/JUnit evidence is separate from baseline outcome comparison.
- E2 GPU commands serialize through the shared atomic gpu-lock; other stages do not hold it.
- E2 duplicate identities rejected; test status/count regressions detected, assertion weakening not audited.
- E2 recorded failures becoming passes and new passing tests are explicit improvements.
- E2 regression_free does not mean baseline_unchanged or full_suite_green.
- E0 syntax/help, fourteen baseline parses and duplicate parse-error paths exercised; no full wrapper/GPU command.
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
with duplicate (classname,name) pairs rejected explicitly in original and actual JUnit. Old tests disappearing or becoming non-passing,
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

## Independent duplicate-identity failure and correction

E0 the different verifier's original negative fixture/log is retained unchanged at
logs/p0-metal-verifier/harness-duplicate-identity-negative.txt (exit 1). The bug accepted
ambiguous repeated same_suite/same_case identities and could hide which occurrence failed.
E2 junit now raises DuplicateTestIdentity (a specific RuntimeError) on a repeated identity.
Both actual and original results use this parser. execute captures the typed diagnostic
as a regression, appends RESULT_PARSE_ERROR to the command log and sets both comparison
and command-green flags false. No assertion or fixture was changed to obtain acceptance.

E0 author direct read-only checks rejected the original duplicate XML, confirmed unique
identities in all fourteen existing CPU/Metal baseline files, and exercised actual-input
and baseline-input parse failures via two real non-GPU Python --version commands.
Evidence logs/p0-metal-resume/duplicate-identity-correction/results.json and its command
logs. The original fixture SHA256 before/after was identical; original reviewer code/log
was not edited or executed by this author because its script writes its own fixture.
The different verifier must still rerun that unchanged negative script against this fix.

E2 this wrapper detects test identity/status/count and type-result regressions. It cannot
detect arbitrary assertion weakening that leaves the same identities and statuses.
Independent code/test-diff review remains mandatory; no wrapper flag certifies that
assertions are strong or that semantic ground truth is independent.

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
E0 author checks included ast.parse, `--help`, fourteen real baseline JUnit parses, and
read-only duplicate-input parser/result-capture checks. No full
current-source build/test wrapper was executed by this author. Separate verifier review
and orchestrator execution are required before accepting its E2 implementation claims.
CUDA/HIP NOT EXECUTED; this wrapper selects only CPU and Metal and does not claim E1
backend compilation, mutation score, sanitizer coverage, independent parity or a phase gate.
