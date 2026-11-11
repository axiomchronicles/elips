# FAISS parity mission: IN PROGRESS, NOT COMPLETE

Phase0 baseline gate passed after user-approved Xcode Metal Toolchain installation.
E0 installed build27B47; E1 current CPU/Metal C++/Python builds; E0 baseline3x:
CPU C++256/0/0 and Python241/6/17; Metal C++306/0/1 and Python263/0/1.
Doctests44/1 and stricttyping5errors remain. Source gaps have not been fixed.

Separate E0 NumPy probe132/132 passes for exact integer L2/IP on CPU/Metal with
signed independent MSL fastsqrt error-bound adjudication; original failedzero-tolerance
probe/log preserved. This is scoped evidence, not arbitraryfloat/cosine/all-index parity.
FAISSCPU oracle12smoke+420independentchecks remains usable; CUDA/HIP NOT EXECUTED.

Completed audited reportcluster merged. E0 full12stage current-source rebuild/test run
baselineunchanged,regression_free=true,full_suite_green=false. Evidence:
logs/orchestrator/full-regression/merge-metal-baseline-wave/results.json.

Phase1 core report delivered; index/quantization/search reports running. Known E0
normalization overflow/underflow, dimensionwrap, nativeFlatreset content failure,
and unequal-spanASANfailure (caller-contract classification pending) recorded.
E2 WALpointer/transaction safety candidates require paired audit and reproduction.
Architecture/gapcontract, fixes, fullMetalE2E,mutation/coverage/sanitizers/performance,
final3xfullygreen suite and comprehensive parity report remain pending.

Authoritative state: gate-state.json,ledger.md,gaps.md,claims.md,decisions.md,waves.json.
Prior blocked snapshot preserved at findings/phase0-blocked-report.md.
