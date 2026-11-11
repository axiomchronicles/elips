---
agent: f9-tests
phase: 2
status: needs-verify
claims:
  - claim: FAISS Python fixtures use fixed seeds and independent NumPy dot-product nearest-neighbor truth.
    evidence_level: E2
    evidence: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/tests/common_faiss_tests.py:23
  - claim: FAISS binary comparison checks distances but masks every neighbor at the boundary distance during ID normalization.
    evidence_level: E2
    evidence: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/tests/common_faiss_tests.py:109
  - claim: The empty-index BLAS regression initializes outputs with poison and asserts every padding label and distance across k handlers.
    evidence_level: E2
    evidence: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/tests/test_index.py:129
  - claim: GPU Flat tests vary dimensions, queries, precision and k, disable temporary memory, and compare against CPU; their fp16 mismatch budgets are not derived precision bounds.
    evidence_level: E2
    evidence: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu/test/TestGpuIndexFlat.cpp:51
  - claim: GPU comparison helpers expose distance errors and ID-position/missing-ID statistics with configurable mismatch allowances.
    evidence_level: E2
    evidence: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu/test/TestUtils.cpp:234
  - claim: FAISS tests cover truncated-file errors and deserialized quantizer ownership with a counted destructor.
    evidence_level: E2
    evidence: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/tests/test_io.py:24; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/tests/test_read_index_deserialize.cpp:82
  - claim: ThreadedIndex tests distinguish a single original exception from an aggregated multiple-worker FaissException.
    evidence_level: E2
    evidence: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/tests/test_threaded_index.cpp:89
  - claim: Metal Flat tests compare every label and score to CPU with a fixed tolerance, while Metal fault tests require fresh processes for empty caches and validation before device creation.
    evidence_level: E2
    evidence: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu_metal/test/TestMetalIndexFlat.mm:27; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/gpu_metal/test/TestMetalBinaryFlatFailures.mm:179
  - claim: The owned CPU diagnostic executed 162 cases successfully using independent integer-coordinate truth, including 280 concurrent truth-checked queries.
    evidence_level: E0
    evidence: /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f9-tests/cpu-smoke-receipt.json; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f9-tests/cpu-smoke.txt:20
  - claim: CPU IVF recall measured against NumPy truth was 0.6445714286, 0.9851428571 and 1.0 for nprobe 1, 3 and 4 on the logged fixture.
    evidence_level: E0
    evidence: /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f9-tests/cpu-smoke.txt:15
  - claim: The bounds, elips adapters and GPU mutation hooks below are proposed test designs; elips parity and GPU execution are not established.
    evidence_level: E3
    evidence: This report, derivation and adapter contracts below.
---

Summary:
- E2 CPU/Python/gtest and CUDA/HIP/Metal source patterns are mapped with their limitations.
- E0 162 CPU diagnostic cases completed; seed 2026111109 and exact argv/environment are captured.
- E0 measured IVF CPU recall supplies a baseline; a predeclared paired Hoeffding margin supplies its floor.
- Exact fixtures check every distance, valid unique row IDs, strictly better neighbors, ties and padding.
- Duplicate external labels use exact-score multisets rather than uniqueness assumptions.
- General float bounds require an established arithmetic route; they are not universal GPU tolerances.
- Copyable templates cover parameters, edges, IO/errors/ownership, concurrency and future mutation hooks.
- Templates are original code inspired by cited patterns; no literal FAISS implementation was copied.
- No elips/FAISS source or existing tests changed. Report awaits another agent's audit.
- CUDA/HIP/Metal reference NOT EXECUTED. E0 CPU examples do not certify elips or GPU correctness.

Source paths below are relative to /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss;
elips citations are explicitly prefixed "elips:". Generated artifacts resolve under root STATE.
Use these templates only in the authorized Phase5/6 test wave.

Pattern choices and WHY (E2)
- tests/common_faiss_tests.py:23,75,89 separates train/base/query data and exercises an anisotropic manifold; retain separation, log seeds, and compute truth outside the SUT.
- tests/test_index_accuracy.py:340 computes top-k intersection recall against CPU Flat. Keep measured recall; replace empirical fixed thresholds with the documented rule below.
- tests/common_faiss_tests.py:109 recognizes boundary ties. Our checker validates all chosen IDs and all definitely better rows instead of discarding boundary IDs.
- tests/test_index.py:129 forces BLAS and poisons buffers: empty paths must initialize values, not merely return arrays.
- faiss/gpu/test/TestUtils.cpp:109 logs seeds; :234 reports distance/ID errors. Keep diagnostics, replace mismatch percentages and zero-unsafe relative division with per-distance bounds.
- faiss/gpu/test/TestGpuIndexFlat.cpp:79,994 and TestGpuMemoryException.cpp:17 exercise temporary-allocation bypass, chunk/stream lifetime, failed allocation and recovery. Check independent contents after failures.
- tests/test_read_index_deserialize.cpp:82,153 checks ownership and saved configuration. Test semantics, metadata and exactly-once release, not only search roundtrips.
- tests/test_omp_exception_safety.cpp:34,132 injects errors inside parallel scans. Preserve precise propagated error and useful results after cleanup; do not adopt mocked GPU or sleep-based scheduling.
- tests/test_pqfs_unaligned.cpp:38 motivates stride/alignment cases; its random_device seed (:54) must be replaced with a logged replayable seed.
- faiss/gpu_metal/test/TestMetalIndexFlat.mm:27 and :172 illustrate comparison and empty search. The latter checks only labels; our template also checks distances and padding.

Score and identity contracts (E2/E3)
FAISS MetricType.h:30 defines maximum IP and squared L2. Elips Metrics.hpp:10 returns
ascending true L2, negative IP, and 1-IP for normalized cosine. Compare elips L2 with
sqrt(FAISS squared L2), IP with -FAISS IP, cosine with 1-FAISS IP on the SAME normalized
inputs; convert only valid slots. Never sqrt or negate padding blindly: CPU Flat uses
+/-float32 maximum (tests/test_index.py:135), elips Python/bf_knn uses -1/+infinity
(elips:bindings/python/elips_python.cpp:485; include/elips/gpu_engine/BruteForceKnn.hpp:15),
and native Index returns up to k hits (elips:include/elips/index_engine/Index.hpp:20).
FAISS range membership is strict (faiss/impl/ResultHandler.h:686); elips native range
is inclusive (elips:include/elips/index_engine/Index.hpp:45). Compare independently
computed boundary sets with the appropriate inequality, including equality fixtures.
Row-index fixtures are unique by construction. Duplicate vectors are fine. External
IDs may repeat where the API permits it; our multiset helper uses exact-score fixtures.
The C ABI separately requires unique IDs (elips:include/elips/c_api/elips.h:14).
For floating duplicate-label results, expose stable row tokens or use bipartite matching
between label-compatible distance intervals; greedy matching or set collapse is unsound.

Independent truth, bounds, tie-aware exact/recall helpers (original Python)
Copy this complete block into a future helper module. Only the zero-bound integer
fixture/check_knn, multiset and recall helpers were exercised by the E0 diagnostic.
~~~python
"""Original Phase2 examples; CPU execution is a diagnostic, not a parity audit."""
import json, math
from collections import Counter
import numpy as np

SEED = 2026111109

def truth(x, q, metric):
    x, q = np.asarray(x, dtype=np.float64), np.asarray(q, dtype=np.float64)
    assert np.isfinite(x).all() and np.isfinite(q).all()
    if metric in ('l2sq', 'l2'):
        s = ((q[:, None] - x[None]) ** 2).sum(axis=2)
        return np.sqrt(s) if metric == 'l2' else s
    p = q @ x.T
    assert metric in ('ip', 'cosine')
    return 1 - p if metric == 'cosine' else -p

def gamma(n, u):
    assert n * u < 1
    return n * u / (1 - n * u)

def direct32_bound(x, q, metric):
    # Preconditions: direct fp32 operations, RN, normal intermediates or zero,
    # no overflow/FTZ/approximate sqrt/fast-math. Include fp64 reference error.
    x, q = np.asarray(x, dtype=np.float64), np.asarray(q, dtype=np.float64)
    d, u, v = x.shape[1], 2.0**-24, 2.0**-53
    if metric in ('ip', 'cosine'):
        a = (np.abs(q[:, None] * x[None])).sum(axis=2)
        e = (gamma(2*d, u) + gamma(2*d, v)) * a / (1-gamma(2*d, v))
        if metric == 'cosine':
            e += (u+v) * (np.abs(1-q @ x.T) + e) / (1-v)
        return e
    s = truth(x, q, 'l2sq')
    g64 = gamma(d+3, v)
    beta = (1+u)**3 * (1+gamma(d, u)) - 1
    e = (beta + g64) * s / (1-g64)
    if metric == 'l2sq':
        return e
    root = np.sqrt(s)
    den = np.sqrt(np.maximum(0, s-e)) + root
    propagated = np.divide(e, den, out=np.zeros_like(e), where=den != 0)
    return propagated + (u+v) * np.sqrt(s+e) / (1-v)

def check_knn(D, I, T, B, k, pad=np.inf, stable=False):
    # I contains UNIQUE database ROW IDs. Duplicate external labels use multiset below.
    nq, nb = T.shape
    m = min(k, nb)
    assert k > 0 and D.shape == I.shape == (nq, k) and B.shape == T.shape
    for r in range(nq):
        ids, scores = I[r, :m], D[r, :m]
        assert np.issubdtype(ids.dtype, np.integer)
        assert np.all((ids >= 0) & (ids < nb)) and len(set(ids.tolist())) == m
        assert np.isfinite(scores).all() and np.all(np.diff(scores) >= 0)
        assert np.all(np.abs(scores-T[r, ids]) <= B[r, ids])
        if m:
            missing = np.setdiff1d(np.arange(nb), ids)
            assert np.all(T[r, missing]+B[r, missing] >= np.max(T[r, ids]-B[r, ids]))
            if stable:
                assert not B[r].any()  # exact fixture; declared row-ID tie policy
                np.testing.assert_array_equal(ids, np.lexsort((np.arange(nb), T[r]))[:m])
        np.testing.assert_array_equal(I[r, m:], np.full(k-m, -1))
        np.testing.assert_array_equal(D[r, m:], np.full(k-m, pad))

def check_multiset(scores, labels, row_labels, row_truth, k):
    # Exact-coordinate fixture: label repetitions are legal and counted, not collapsed.
    m = min(k, len(row_truth))
    available = Counter(zip(row_labels, row_truth))
    used = Counter(zip(labels[:m], scores[:m]))
    assert not (used-available)
    np.testing.assert_array_equal(scores[:m], np.sort(row_truth)[:m])
    if m:
        cut = np.sort(row_truth)[m-1]
        strict = Counter((label, score) for label, score in zip(row_labels, row_truth) if score < cut)
        assert not (strict-used)

def recall_at_k(I, T, k):
    # Tie-aware recall; conditional on fixed training/base data, queries must be iid.
    assert 0 < k <= T.shape[1] and I.shape[0] == len(T) and I.shape[1] >= k
    per_query = []
    for ids, scores in zip(I[:, :k], T):
        assert np.issubdtype(ids.dtype, np.integer)
        assert np.all((ids >= 0) & (ids < len(scores))) and len(set(ids.tolist())) == k
        cut = np.sort(scores)[k-1]
        strict, tied = set(np.flatnonzero(scores < cut)), set(np.flatnonzero(scores == cut))
        got = set(ids.tolist())
        per_query.append((len(got & strict)+min(len(got & tied), k-len(strict)))/k)
    return np.asarray(per_query)

def recall_floor(cpu_I, T, k, alpha=0.01):
    # alpha, query count, seed and algorithm parameters are frozen BEFORE SUT measurement.
    rcpu = recall_at_k(cpu_I, T, k).mean()
    margin = math.sqrt(2*math.log(1/alpha)/len(T))  # paired differences in [-1,1]
    print(json.dumps({'cpu_recall': rcpu, 'alpha': alpha, 'nq': len(T),
                      'derived_margin': margin, 'recall_floor': rcpu-margin}))
    return rcpu-margin
~~~

Bound derivation and limits (E3)
With u=2^-24 and gamma(n)=nu/(1-nu), direct normal fp32 dot products have absolute
error <=gamma(2d)*sum(abs(q_i*x_i)); relative error alone fails near cancellation.
For direct squared L2, rounded subtraction followed by squaring contributes
(1+u)^3; summation adds 1+gamma(d). Thus beta=(1+u)^3*(1+gamma(d))-1.
The helper also includes the fp64 truth computation's conservative gamma term.
For true L2, propagate squared-score error e using
e/(sqrt(max(0,s-e))+sqrt(s)), then add the correctly rounded sqrt error.
Cosine includes the final subtraction but assumes inputs already normalized; ingestion
normalization needs a separately derived error term against original-vector truth.
All returned distances are checked, with per-row intervals defining which ID swaps are
numerically ambiguous. Exact declared row-ID tie breaking uses stable=True and B=0.
Use exact integer coordinates [-3,3], d<=127: every dot/square/intermediate, including
norm+dot evaluation, is an integer <=36d<2^24; squared-L2/IP bound is zero.
True-L2 sqrt still needs a bound unless its API/compiler guarantees correct rounding.
ULP reports use local spacing around truth for diagnosis; never use a global 1e-5.
The direct formula excludes subnormal intermediates, overflow, FTZ and fast math.
Norm+dot L2 needs an absolute bound involving ||q||²+||x||²+2*sum(abs(q*x)),
not beta*s after cancellation. fp16 storage/accumulation needs input-quantization and
accumulator terms. Metal fast sqrt needs its actual MSL/compiler contract; do not reuse
the Phase0 special integer-family bound for arbitrary floats. Unproved routes remain UNTESTED.

Parameters and adversarial families (E3)
~~~python
# A pytest fixture must supply a REAL index factory and documented score/padding adapters.
import pytest
@pytest.mark.parametrize("seed", [2026111109, 2026111110])
@pytest.mark.parametrize("metric", ["l2sq", "ip"])
@pytest.mark.parametrize("d", [1, 3, 7, 31, 33, 127])
@pytest.mark.parametrize("nb,nq,k", [(0,3,7), (1,1,3), (53,23,60), (53,1,7)])
def test_exact(make_search, seed, metric, d, nb, nq, k):
    rng = np.random.default_rng(seed)
    x = rng.integers(-3, 4, (nb, 2*d)).astype("float32")[:, ::2]
    q = rng.integers(-3, 4, (nq, 2*d)).astype("float32")[:, ::2]
    if nb > 1: x[1] = x[0]  # equal vectors, unique ROW identity
    T = truth(x, q, metric)
    print(json.dumps(dict(seed=seed, metric=metric, d=d, nb=nb, nq=nq, k=k)))
    search, pad = make_search(x, metric)  # returns ascending canonical scores
    D, I = search(q, k)
    check_knn(D, I, T, np.zeros_like(T), k, pad=pad)
~~~
For elips euclidean use metric="l2" and an independently established sqrt bound; never
square elips L2 scores to claim integer exactness. Also cover empty query/add, k=0 according to EACH layer's exact error contract; k=nb,
nb+1, and backend limit-1/limit/limit+1; odd dimensions around SIMD/tile boundaries;
C/F order, sliced/negative-stride arrays and unsupported strides; batches 1,23,tile±1,
and bounded large streaming batches through 1e6 with full output truth in chunks.
Check NaN/±Inf/denormal/zero vectors at ingest AND query: explicit typed rejection or
documented semantics, never NaN comparisons that accidentally pass. For maximum counts
exercise checked-product/length rejection without allocating impossible host buffers.
Metamorphisms: query batch versus singles; base permutation with inverse ID mapping;
L2 common translation; orthogonal coordinate permutation/sign flips; positive scaling
(L2 score scales a, squared L2/IP scale a²). Recompute math truth after transforms.
Run remove/reconstruct/reset and training transitions against an independent live-row
model. Quantized ANN score tolerances require independent decoded/codebook arithmetic,
separate from recall against original vectors; do not apply fp32 exact bounds to PQ error.

Recall baseline and margin (E0 measured; E3 acceptance rule)
For fixed base/training data and iid held-out queries, paired per-query recall differences
are in [-1,1]. Under expected-recall parity, one-sided Hoeffding gives
P(mean(SUT-CPU)<-sqrt(2*ln(1/alpha)/nq))<=alpha. Freeze seeds, nquery, alpha and matched
nlist/nprobe/efSearch/codecs/training settings BEFORE measuring the SUT. Call recall_floor
on measured FAISS CPU IDs, then assert recall_at_k(SUT_I,T,k).mean()>=floor.
Use alpha/M for M predeclared comparisons; report per-query deltas and all failures.
The E0 CPU fixture used nlist=4, seed=2026111109, niter=10, k=7, nq=500, alpha=.01:
nprobe=1/3/4 recall=.6445714286/.9851428571/1; derived margin=.1357228085.
These illustrative floors are not elips acceptance values. Stronger deterministic
same-algorithm contracts use zero margin; full-probe exact IVF must satisfy check_knn
and recall=1 rather than accepting the statistical floor. If a floor is vacuous,
predeclare more queries; never tune margin/dataset after seeing SUT failures.

IO, metadata ownership and exact errors (original adapters; E3)
~~~python
import copy
from pathlib import Path
def exact_error(call, error_type):
    try: call()
    except Exception as e: assert type(e) is error_type, (type(e), error_type)
    else: raise AssertionError("required error absent")

def bad_open_preserves_files(directory, open_bad, storage_error):
    def bytes_state():
        return {str(p.relative_to(directory)): p.read_bytes()
                for p in Path(directory).rglob("*") if p.is_file()}
    before = bytes_state()
    exact_error(open_bad, storage_error)
    assert bytes_state() == before  # includes rejected bytes and all sibling files

def owned_payload(place, get):
    # Bind native vault place/fetch via small adapters exposing row.vector and row.data.
    x, payload = np.array([3., 4.], dtype="float32"), {"n": 7}
    expected_x, expected_p = x.copy(), copy.deepcopy(payload)
    rid = place(x, payload)
    x[:] = 99; payload["n"] = 99
    row = get(rid)
    np.testing.assert_array_equal(row.vector, expected_x)
    assert row.data == expected_p
    row.data["n"] = -1
    assert get(rid).data == expected_p
~~~
Roundtrip saved dimension/metric/training/codec configuration, every live row/vector,
external label multiset and payload, every independent search score/ID and tombstone.
Deserialize after releasing original index/quantizer/byte buffer; perturb caller buffers
and metadata after add and after fetch. Count exactly-once owned-resource destruction
under ASan/leak tooling; native ownership hooks must use real resources.
For bad IO cover truncated header/body, wrong magic/version, forged length/checksum,
bad graph IDs, traversal filenames and exhausted allocation. Assert exact StorageError
at elips database boundary, exact status/enum at the lower boundary, and byte preservation.
Do not infer successful recovery from only a reopen/count assertion. FAISS's Python
RuntimeError has no stable numeric IO code; do not invent one.
~~~cpp
// Original gtest fragments; E2 elips:src/gpu_engine/BruteForceKnn.cpp:43;
// src/c_api/elips_c_api.cpp:74. Headers and real test fixture must be included.
float q[] = {1.f}, x[] = {1.f, 2.f};
auto r = elips::gpu::bf_knn(q, 1, x, 1, 2, 1,
                          elips::Metric::euclidean, nullptr);
ASSERT_FALSE(r.has_value());
EXPECT_EQ(r.error(), elips::gpu::GpuError::IndexBuildFailed);
EXPECT_EQ(elips_index_add(nullptr, 7, x, 2), ELIPS_ERR_INVALID_ARG);
// Database invalid-vector/dimension paths: exact native type/translated Python type.
// Header future version: elips::StorageError plus unchanged directory bytes.
~~~

Concurrency and future real-GPU mutation hooks (E3)
~~~python
import threading
from concurrent.futures import ThreadPoolExecutor
def concurrent_truth(search, Q, T, k, pad):
    # search returns canonical scores from a REAL supported concurrently-readable index.
    barrier = threading.Barrier(2)
    def worker(start):
        for _ in range(20):
            barrier.wait(timeout=10)
            D, I = search(Q[start:start+7], k)
            t = T[start:start+7]
            check_knn(D, I, t, np.zeros_like(t), k, pad=pad)
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(worker, j) for j in (0,7)]
        for future in futures: future.result(timeout=60)
~~~
Require Q>=14 and exact fixture for this zero-bound example. E0 cpu_smoke.py uses the
same barrier scheme against real FAISS CPU Flat. Native elips indexes that require
external synchronization must be tested through their documented lock-owning layer.
Add mixed-k QueryBatcher submissions with independent truth for each request, concurrent
factory/pipeline creation, and read/write/checkpoint races with logged operation histories
checked against permitted atomic model states. Run TSan; no sleeps or shared SUT oracle.

Proposed hook names below are NOT existing elips APIs. Implement in future owned tests;
baseline and every mutant must execute actual kernels on the required hardware.
Acquire STATE/gpu-lock atomically, enable Metal API/shader validation before device
creation, use fresh processes for cache faults, and release lock in finally.
~~~python
import subprocess
def gpu_mutant(binary, variant, log_dir):
    # Future executable contract: --mutant, --seed, --receipt; receipt records device,
    # actual backend/kernel, injected hook reached, full-truth assertions and exact errors.
    receipt = Path(log_dir) / (variant + ".json")
    run = subprocess.run([str(binary), "--mutant", variant, "--seed", str(SEED),
                          "--receipt", str(receipt)], capture_output=True, timeout=60)
    (Path(log_dir)/(variant+".stdout")).write_bytes(run.stdout + run.stderr)
    data = json.loads(receipt.read_text())
    assert data["actual_gpu"] and data["hook_reached"], data
    return run.returncode != 0 and data["failure_kind"] in (
        "independent_truth", "exact_error", "ownership")
~~~
First require unmutated E0 baseline with complete truth, then inject one real defect at
a time: ID off-by-one, IP sign, deterministic tie reversal, row-stride/tile-tail loss,
fp16 accumulation change, omitted buffer synchronization, premature temporary reuse,
missing command-buffer error propagation. Use exact boundary/tile/odd-dim fixtures,
distinct input/output canaries, alternating allocation sizes and independent results
after recovery. Synchronization/temporary mutants MUST reach actual GPU storage/queues;
host simulation and fake backend receipts cannot count. Crash/timeout/missing receipt
requires triage; do not count it as a semantic kill. Log all critical mutant outcomes,
compute killed/total-critical >=90%; unexercised critical mutants count as un-killed
and block coverage. Name every survivor and uncovered branch. No GPU reference
was run for this report; CUDA/HIP/Metal execution remains NOT VERIFIED.

E0 reproduction (CPU only; files and dependencies read-only outside owned outputs)
~~~sh
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
/Users/kuroyami/TuboxLabProject/ellips/.agentic/venv/faiss-oracle/bin/python \
/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f9-tests/cpu_smoke.py
~~~
Exact argv/cwd/environment/exit and helper hashes: logs/f9-tests/cpu-smoke-receipt.json.
Captured output: logs/f9-tests/cpu-smoke.txt. No FAISS GPU constructor or reference test
was invoked; the installed package's MAC_METAL compile option is not execution evidence.
