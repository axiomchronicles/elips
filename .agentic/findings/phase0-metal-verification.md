---
agent: p0-metal-verifier
phase: 0
status: needs-verify
claims:
  - claim: Random samples corroborated one of four toolchain claims and three of twelve resumed Metal baseline claims, with zero false sampled claims.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/claim-samples.json; commands.jsonl; audit table below
  - claim: Installed Metal Toolchain build 27B47 and compiler 32023.922 are independently corroborated.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/toolchain-status.txt; metal-version.txt
  - claim: A tiny shader compiled and linked in the verifier build directory.
    evidence_level: E1
    evidence: logs/p0-metal-verifier/tiny-shader-compile.txt; tiny-shader-link.txt
  - claim: An independent fresh Metal C++ configuration compiled and linked 106 build steps, including shaders, tests and lifecycle probe.
    evidence_level: E1
    evidence: logs/p0-metal-verifier/independent-metal-configure.txt; independent-metal-build.txt
  - claim: The independently rebuilt full Metal CTest execution recorded 306 passed, zero failed and one reported-hang skip out of 307 cases.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/independent-metal-regression.txt/.xml; independent-metal-junit-summary.json
  - claim: All three author CTest and Python status maps are identical, recording 306/0/1 of307 and 263/0/1 of264 respectively.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/baseline-junit-audit.json; baseline-status-map-audit.json
  - claim: All 523 copied runtime inputs are byte-identical and source preservation diff is empty.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/runtime-copy-audit.json; source-preservation.txt
  - claim: Strict mypy independently reproduced exactly five errors in three files across 28 checked source files.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/sampled-mypy-replay.txt
  - claim: The strict independent NumPy probe executed 80 cases with 75 passes and 5 L2 failures, then stopped after three consecutive identical errors; all 64 negated-IP cases passed exactly.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/numpy-bf-probe.txt; numpy-probe-summary.json; numpy_bf_probe.py
  - claim: ELIPS true-L2 and negated-IP output magnitudes intentionally differ from FAISS squared-L2 and positive-IP conventions; no T3 disposition is approved here.
    evidence_level: E2
    evidence: include/elips/vector_engine/Metrics.hpp:10-22; tmp/faiss/faiss/MetricType.h:30-31; tmp/faiss/faiss/IndexFlat.cpp:40-45
  - claim: Existing C++ Metal differential tests use elips CPU or GPU output as reference and lack an explicit mathematical tolerance derivation in those files.
    evidence_level: E2
    evidence: tests/integration/gpu/MetalRealKernelParityTest.cpp:94,113; MetalBruteForceKnnParityTest.cpp:28,74; MetalIvfParityTest.cpp:34
---

Summary:
- E0: sampled toolchain claim 2/4 and baseline claims 7/11/12 of 12, seed 2026111104; zero false.
- E0/E1: installed component and actual shader compile/link independently corroborated.
- E1: fresh independent C++ Metal build completed 106 steps; no Python core recompile required.
- E0: own full Metal CTest:306 passed / 0 failed / 1 reported-hang skip of 307.
- E0: all three author C++/Python JUnit status maps independently match,306/0/1 and263/0/1.
- E0: independent source-copy audit 523 files / 0 mismatches; mypy exact 5 errors reproduced.
- E0: strict NumPy probe 80 cases: 75 passed / 5 failed; all 64 negated-IP cases exact.
- E3: zero-tolerance sqrt assumption needs a different agent's adjudication; failures preserved.
- E2: coverage gap GAP-P0-M-901 and deliberate metric divergence are not approved T3 exceptions.
- E0/E3: no elips final parity/phase gate is granted; CUDA/HIP NOT EXECUTED.

## Claims audited

All evidence roots at `/Users/kuroyami/TuboxLabProject/ellips/.agentic/`.
Sampling uses `random.Random(f"2026111104:{filename}")` and ceil(20%*claim_count).
`claim-samples.json` records report hashes, claim counts, random seed derivation and indices.
Author report commit: `1dc6edce905c28fbce34c893962171a3b54ffaf4` (12claims).

| Report | Selected 1-based claims | Result | Independent evidence |
|---|---|---|---|
| phase0-toolchain-resume.md | 2of4 (25%) | TRUE E0 | Fresh `xcodebuild -showComponent MetalToolchain -json` reports installed 27B47; original recorded download/install exit0 checked; toolchain-status.txt |
| phase0-metal-build.md | 7,11,12of12 (25%) | TRUE E0/E2 | Exact mypy5 errors reexecuted; metal/compiler/link reexecuted; CMakeCache CUDA/ROCM OFF entries inspected; sampled-mypy-replay.txt, metal-version.txt, metallib-path.txt, disabled-cuda-hip-cache.txt |

No sampled claim was false; none was rejected. E2 no-backend-compilation statements remain
static/configuration evidence rather than GPU execution. Supplemental checks rebuilt the
full C++ Metal code and parsed all six author JUnit files. Source copies are read from the
author's unchanged runtime tree; verifier caches and compiler/test artifacts are separately owned.

## Executed results and ground truth

E0 independently rebuilt CTest: 307 cases, 306 passed, 0 failed, 1 skipped. The skipped case is
`GpuMemoryPoolTest.acquire_and_release`, with unconditional GTEST_SKIP at
`tests/unit/gpu/GpuMemoryManagerTest.cpp:114`. This is not memory-pool correctness evidence.
E0 all author Python runs:263 passed / 0 failed / 1 skipped; sole skip is the explicit
`test_modules_import_the_seam_not_the_extension[_native.py]` exemption. Complete status
maps across all three runs of each suite were independently compared, not merely totals.
E0 strict mypy: five errors at `_hydration.py:54`, `collection.py:337/:353/:623`, `engine.py:198`.

E0 independent NumPy probe seed 2026111104: queries 7, database 43; dimensions 1/3/7/31/33/127;
noncontiguous host views; duplicate vectors and zero-IP queries; k1/5/43/48; every returned
ID checked for domain/uniqueness and every returned distance checked against independent
NumPy float64 arithmetic. Each CPU and explicit Metal call has its own independent truth.
Query-batch/single-query comparisons also follow independent distance/ID checks.

E2 oracle conversions are explicit, not silent: ELIPS `l2` uses sqrt(NumPy squared L2),
ELIPS `ip` uses -NumPy dot product. Intent is documented at Metrics.hpp:10-22; FAISS
MetricType.h:30-31 and IndexFlat.cpp:40-45 describe raw squared L2 and positive inner
product. This is a candidate DIVERGES-ON-PURPOSE requiring Phase3 adjudication, not an
already-approved T3 exception and not raw FAISS distance equality.

E0 all 64 IP cases passed zero tolerance across both CPU/Metal, odd dimensions, k>ntotal,
noncontiguous views, ties and batched/single queries. E2 bound follows integer coordinates
[-17,17], d <= 127: each absolute product<=289 and each dot accumulation<=36703, below 2^24;
FP32 products/partial sums remain exact. No tolerance was fitted to observed outputs.

## Preserved precision failure requiring adjudication

E0 the whole new probe exited1 after 80 executed cases: 75 passed / 5 failed. Three consecutive
same assertions stopped the remaining cases; later L2 dimensions and empty-database
cases were NOT EXECUTED. No failed assertion, test input, or tolerance was changed.

E0 failing L2 observations include 15.000000953674316 versus exact15.0 and
30.000001907348633 versus30.0; maximum shown absolute difference 7.6293945e-06.
The strict L2 generator uses integer Pythagorean directions [4,...,3] (or[1] for d1),
so mathematical true distances are representable integers. E3 this does not by itself
prove the Metal sqrt implementation must be correctly rounded with zero ULP error.
The original zero-tolerance assumption is unresolved; a DIFFERENT agent must determine
whether the test model is wrong or this exceeds the backend precision contract before
any change or backend-bug classification. The parent was notified immediately.

E2 narrowing: MSL kernel sqrt calls at `elips_distance_kernels.metal:63-66`; explicit
ELIPS true-L2 contract at Metrics.hpp:13; host ObjC++ flags include -ffast-math at
Metal CMakeLists.txt:18. E3 host flags alone do not establish MSL shader precision limits.
Candidate precision/test-model finding stays OPEN, with log/source repro, and is not
claimed as a confirmed implementation bug. Original failing probe is retained below.

E2 GAP-P0-M-901, P1/T1, owner orchestrator: existing C++ parity uses `elips::distance`
(MetalRealKernelParityTest.cpp:94), same GPU output for selection(:113), and elips CPU
index/code paths in BF/IVF tests. Their constants 6e-3 lack a mathematical derivation in
those files. This is differential coverage, not independent semantic ground truth.
It is not a claim the tolerance value is intrinsically invalid. Existing tests were preserved.
E2 Python large BF test also ignores returned distances at test_bf_knn_large.py:50/:61;
NumPy label optimality alone does not establish the public returned-distance contract.

## Limits and reproduction

E0 exclusive atomic gpu-lock covered the independent full CTest and NumPy probe,
released in finally. No Metal/performance test overlapped another GPU wave. Benchmark
binaries compiled at E1 but were never executed; suite elapsed 52.11 seconds is not a
performance measurement. No source/test/FAISS file was edited.

E3 broad Metal parity, cosine, remaining L2 dimensions/empty battery, lifecycle1000,
leaks/watchdogs/concurrency/performance, debug/shader validation of the elips full suite,
coverage, mutations, sanitizers and final regression are NOT VERIFIED by this task.
CUDA/HIP NOT EXECUTED; only their disabled build flags were statically inspected here.

Exact argv,cwd,environment,timestamps,exit and output paths are in commands.jsonl.

```sh
STATE=/Users/kuroyami/TuboxLabProject/ellips/.agentic
cmake -S "$STATE/worktrees/p0-metal-verifier" -B "$STATE/build/p0-metal-verifier/metal" -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DBUILD_TESTING=ON -DELIPS_ENABLE_METAL=ON -DELIPS_ENABLE_CUDA=OFF -DELIPS_ENABLE_ROCM=OFF -DELIPS_ENABLE_PYTHON=OFF
cmake --build "$STATE/build/p0-metal-verifier/metal" --parallel 2
# Acquire atomic gpu-lock for both executions, release in finally.
ctest --test-dir "$STATE/build/p0-metal-verifier/metal" --output-on-failure --output-junit "$STATE/logs/p0-metal-verifier/fresh-regression.xml" -j 1 --timeout 120
PYTHONPATH="$STATE/build/p0-metal-resume/python-runtime-tree/bindings/python" PYTHONDONTWRITEBYTECODE=1 "$STATE/build/p0-metal-resume/python-venv/bin/python" "$STATE/logs/p0-metal-verifier/numpy_bf_probe.py"
```

Standalone strict probe (unchanged failing assertions) for clone-only reproduction:

```python
import json,sys
import numpy as np
import elips
SEED=2026111104
rng=np.random.default_rng(SEED)
print(json.dumps({'seed':SEED,'module':elips.__file__,'extension':elips._core.__file__,'metrics':{'l2':'ELIPS documented true Euclidean L2, explicitly sqrt(NumPy squared L2)','ip':'ELIPS documented negated inner product, explicitly -NumPy dot product'},'truth':'independent NumPy float64 arithmetic','numeric_tolerance':0,'tolerance_derivation':'IP integer products and sums bounded below 2^24; L2 line vectors use integer Pythagorean directions giving exactly representable integer true distances','differential_ground_truth':'none: CPU and Metal each checked against independent math'}),flush=True)
rows=[]
consecutive_same=0
last_error=None
halted=False

def truth_check(q,x,k,metric,device):
 truth=-q.astype(np.float64)@x.astype(np.float64).T if metric=='ip' else np.sqrt(np.square(q.astype(np.float64)[:,None,:]-x.astype(np.float64)[None,:,:]).sum(axis=2))
 D,I=elips.bf_knn(q,x,k,metric,device)
 take=min(k,len(x))
 np.testing.assert_array_equal(D[:,:take],np.sort(truth,axis=1)[:,:take].astype(np.float32))
 for i in range(len(q)):
  labels=I[i,:take]
  assert np.all((labels>=0)&(labels<len(x))), 'ID domain'
  assert len(np.unique(labels))==take,'duplicate returned IDs'
  np.testing.assert_array_equal(D[i,:take],truth[i,labels].astype(np.float32))
 if take<k:
  np.testing.assert_array_equal(I[:,take:],np.full((len(q),k-take),-1,dtype=np.int64))
  assert np.all(np.isposinf(D[:,take:])), 'public bf_knn +inf padding'
 return D,I

def case(q,x,k,metric,device,label):
 global consecutive_same,last_error,halted
 row={'case':label,'device':device,'metric':metric,'d':x.shape[1],'nb':len(x),'nq':len(q),'k':k}
 try:
  result=truth_check(q,x,k,metric,device);row['result']='PASS';last_error=None;consecutive_same=0
 except Exception as e:
  result=None;row.update(result='FAIL',error_type=type(e).__name__,error=str(e));fingerprint=(type(e).__name__,str(e).splitlines()[0]);consecutive_same=consecutive_same+1 if fingerprint==last_error else 1;last_error=fingerprint
  if consecutive_same>=3:halted=True;row['stop_reason']='same error3consecutive; remaining cases NOT EXECUTED'
 rows.append(row);print(json.dumps(row),flush=True)
 return result

for metric in ['ip','l2']:
 for d in [1,3,7,31,33,127]:
  if halted:break
  if metric=='ip':
   values=rng.integers(-17,18,size=(43,d)).astype(np.float32);queries=rng.integers(-17,18,size=(7,d)).astype(np.float32)
  else:
   direction=np.zeros(d,dtype=np.float32)
   if d==1:direction[0]=1
   else:direction[0]=4;direction[-1]=3
   values=rng.integers(-17,18,size=(43,1)).astype(np.float32)*direction;queries=rng.integers(-17,18,size=(7,1)).astype(np.float32)*direction
  values[1]=values[0];values[2]=0;queries[0]=0;queries[1]=values[0]
  # Noncontiguous host views exercise boundary conversion; independent math reads the same views.
  host_x=np.full((43,2*d),-999,dtype=np.float32);host_x[:,::2]=values;x=host_x[:,::2]
  host_q=np.full((7,2*d),999,dtype=np.float32);host_q[:,::2]=queries;q=host_q[:,::2]
  assert not x.flags.c_contiguous or d==1
  for device in ['cpu','metal']:
   for k in [1,5,43,48]:
    if halted:break
    case(q,x,k,metric,device,'exact-odd-dimension-noncontiguous-tie-aware')
   if d==33 and not halted:
    batched=case(q,x,5,metric,device,'query-batch-reference')
    if batched is not None:
     for i in range(len(q)):
      single=case(q[i:i+1],x,5,metric,device,'query-batch-single-'+str(i))
      if single is not None:np.testing.assert_array_equal(batched[0][i],single[0][0])
      if halted:break
 if halted:break
if not halted:
 for metric in ['l2','ip']:
  for device in ['cpu','metal']:
   case(np.zeros((2,7),dtype=np.float32),np.empty((0,7),dtype=np.float32),3,metric,device,'empty-database-all-padding')
failures=sum(r['result']=='FAIL' for r in rows)
print(json.dumps({'result':'FAIL' if failures else 'PASS','cases':len(rows),'passed':len(rows)-failures,'failed':failures,'seed':SEED,'critical_remaining_not_executed':halted,'ids':'all returned IDs range/unique/tie-aware independent true distances','tolerance':0,'metric_conversion':'explicit documented ELIPS true-L2 and negated-IP; not raw FAISS magnitude parity'}),flush=True)
sys.exit(1 if failures else 0)
```
