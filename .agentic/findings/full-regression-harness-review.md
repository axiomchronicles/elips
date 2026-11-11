---
agent: p0-metal-verifier
task: cold-full-regression-harness-review
status: needs-verify
verdict: ACCEPTED-FOR-ORCHESTRATOR-EXECUTION
claims:
  - claim: The final harness configures and builds the current SOURCE for CPU and Metal, with SOURCE defaulting to STATE.parent rather than old snapshot worktrees.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:109-133,254
  - claim: Fresh tracked-source runtime copies, lexical venv paths, explicit PYTHONPATH/bytecode environment and final source-drift checks are present.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:90-107,116-119,136-145
  - claim: GPU CTest/Python/doctest subprocesses use an exclusive atomic lock with owner checks and finally cleanup; build/CPU/type stages do not take that lock.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:69-87,133,182-197
  - claim: The unchanged negative duplicate-identity fixture is rejected by the corrected parser with a specific DuplicateTestIdentity diagnostic.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/harness-duplicate-identity-fixed.txt
  - claim: Duplicate identities in both original and current XML are captured as typed result-parse errors, regressions and no-green outcomes.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/harness-diagnostics/results.json; duplicate-original.txt; duplicate-actual.txt
  - claim: Nine expected status-transition checks, two duplicate parse paths, stdout/stderr and exit7 capture, timeout124 termination, and all fourteen baseline identity files passed CPU-only diagnostics.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/harness-review-diagnostics.txt; harness-diagnostics/results.json
  - claim: Random sample claims3and6of10 in the final author report were corroborated, with zero false sampled claims.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/full-harness-claim-sample-final.json; source and diagnostic evidence below
  - claim: Full-suite green, regression-free comparison and unchanged baseline flags are separate; skips/failures/incomplete commands prevent green.
    evidence_level: E2
    evidence: tools/full_post_merge_baseline.py:199-213,219-237,259-281
  - claim: A full twelve-stage current-source CPU/Metal execution was not performed by this verifier; CUDA/HIP were not executed.
    evidence_level: E3
    evidence: task scope and commands.jsonl contains CPU-only harness diagnostic commands, no full harness launch
---

Summary:
- E2 accepted for the orchestrator's actual current-source full regression run.
- E2 current SOURCE builds both backends; old snapshot binaries are not used.
- E2 per-run source copies/env/venv paths and drift check align with recorded baselines.
- E0 original duplicate negative fixture now rejected, with a specific typed diagnostic.
- E0 all14CPU-only diagnostics passed; no GPU execution in these harness checks.
- E0 all14original baseline JUnit files have unique test identities.
- E0 final author report sample2/10, seed2026111108, zero false.
- E2 expected failures/skips stay visible; zero wrapper exit is not full-suite green.
- E3 full12-stage execution and backend correctness remain for the orchestrator/later gates.

## Immutable input and claim audit

Root artifact is byte-identical to author branch commit
`29ac1bba3958b28b1575f829c5cdf699f1bcf948`.
E0 runner SHA256: `e4c80943e7e8e613aca8b57420f21028b8648d340140c6a296f5366bfdd2c2c0`.
All evidence paths are rooted at `/Users/kuroyami/TuboxLabProject/ellips/.agentic/`.

| Author report | Seed / sample | Result | Evidence |
|---|---|---|---|
| full-regression-harness.md | 2026111108, claims3/6of10 (20%) | TRUE E2/E0: lexical venv/env inspected; capture paths inspected and exercised with actual CPU children | full-harness-claim-sample-final.json; tools/full_post_merge_baseline.py:116-119,173-237; harness-diagnostics/results.json |

Selection uses `random.Random(f"2026111108:{filename}")` and ceil20% without replacement.
The original report sample and final corrected-report sample are separately retained;
the selected claims remained3and6. Zero sampled claims were false. A separate unsampled
parser defect was found and fixed before acceptance; the review did not ignore it.

## Source, environment and lifecycle review

E2 `SOURCE=STATE.parent` by default; `--source` must be absolute. CMake-S points at that
current source, and independent CPU/Metal incremental builds use separate directories.
Each new label creates a fresh runtime tree; tracked current files are copied/hash-checked,
.agentic state excluded, and current extension output explicitly points into its package.
A final tracked-set/content check rejects source changes during the full regression run.
Existing venv executable paths are kept lexical, preserving their environment semantics.
PYTHONPATH points into the current backend runtime copy, bytecode writes are disabled,
and no dependency install is performed by the harness. Source/cache/baseline paths were
reviewed explicitly against the prior stale-binary/venv-symlink invocation mistakes.

E2 twelve sequential stages are four configure/build and eight C++/Python/doctest/mypy.
CUDA/ROCM OFF; CPU Metal OFF versus Metal ON; Python and BUILD_TESTING ON.
GPU CTest/Python/doctests use atomic mkdir, ownership record and finally release.
An occupied or changed lock is refused; no polling/sleep race dodge or silent fallback.
Timeout children run in fresh process groups, TERM/KILL are bounded, and synthetic
control code124 is kept separate from actual termination_returncode. Raw stdout/stderr,
command/env/cwd/time/exit are captured before baseline interpretation.

E2 test identity/count/status guards reject old pass->fail/skip, removed cases, new
failed/skipped cases and count decreases; existing failures/skips becoming passes or
new passing cases are improvements. Typing compares diagnostic file/message/code
multiplicities while recording raw line changes; new diagnostic signatures or malformed
terminal output fail. This is administration/stability policy, not semantic ground truth.
Arbitrary assertion/tolerance weakening still requires independent source/test diff review;
status/count comparisons alone cannot detect it, as the corrected author report states.

## Parser bug found and independently confirmed fixed

E0 before correction, the negative fixture with duplicate same_suite/same_case records
was accepted and sorted into a status multiset. Occurrence-level pass/fail transitions
could not be uniquely matched. Captured failure:
`harness-duplicate-identity-negative.txt`, exit1; original fixture/script/log retained.

The owner fixed the BUG in the harness. E2 `junit`:42-57 now rejects duplicate classname/name
identities with `DuplicateTestIdentity(RuntimeError)`; both original and current inputs
flow through it. `execute`:231-237 captures type/context in row and RESULT_PARSE_ERROR,
marks regression, and forces no-green/no-baseline-match. Existing product tests were not
changed. E0 the SAME negative script rerun with -B/PYTHONDONTWRITEBYTECODE=1 exits0 and
checks the specific duplicate class/name diagnostic. Additional original/current duplicate
parse paths assert `result_parse_error_type=DuplicateTestIdentity`, nonempty regression,
false green/baseline flags and attached RESULT_PARSE_ERROR log. Fixture bytes remained unchanged.

## CPU-only adversarial capture/transition checks

E0 fourteen diagnostic checks passed:

- Nine transitions: old-pass->fail, old-pass->skip, removal, new failure, new skip,
  old-failure->pass, new pass, old-skip->failure, unchanged pass.
- Duplicate original XML and duplicate current XML rejected with specific errors.
- Real CPU child stdout/stderr markers and raw exit7 captured; green rejected.
- Deliberate bounded CPU child timeout captured as124 plus negative termination code;
  no sleeping workaround or GPU mock was used.
- All14original CPU/Metal/Python/doctest JUnit fixture files parsed with unique identities.

These checks exercise administration with independent literal expected transitions.
They do not execute or mock GPU functions and make no backend correctness claim.
Full wrapper build/suite execution remains pending the orchestrator's actual command.
E3 no line/branch/mutation/full-debug/sanitizer or parity gate follows from this review.

A read-only Python import generated an ignored root tools bytecode cache; the root
explicitly recorded/owned that artifact and directed it remain in place. No source/test
file was modified. All subsequent affected diagnostic imports used -B and
PYTHONDONTWRITEBYTECODE=1; their clean-environment evidence is retained.

## Reproduction

```sh
STATE=/Users/kuroyami/TuboxLabProject/ellips/.agentic
PYTHONDONTWRITEBYTECODE=1 python3 -B "$STATE/logs/p0-metal-verifier/harness_duplicate_identity_probe.py"
PYTHONDONTWRITEBYTECODE=1 python3 -B "$STATE/logs/p0-metal-verifier/harness_review_diagnostics.py"
# Actual full regression command belongs to the orchestrator and requires GPU serialization:
python3 "$STATE/tools/full_post_merge_baseline.py" <fresh-label> --state "$STATE" --source "$STATE/.."
```

CUDA/HIP NOT EXECUTED. No full phase or final parity gate was granted by this verifier.
