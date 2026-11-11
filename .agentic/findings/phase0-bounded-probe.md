---
agent: p0-metal-verifier
task: separate-spec-bounded-diagnostic
status: needs-verify
claims:
  - claim: The separate spec-bounded probe executed all 132 planned cases with 132 passes, zero failures, and no halted cases.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/numpy-bf-spec-bound-probe.txt; bounded-probe-summary.json
  - claim: The original failed script and captured failure log remain byte-identical before and after the separate diagnostic.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/bounded-probe-preservation-before.json; bounded-probe-preservation-after.json
  - claim: The original data-generation loop, logged seed, dimensions, k values, CPU/Metal selection, batch tests and empty-database cases are unchanged.
    evidence_level: E0
    evidence: logs/p0-metal-verifier/bounded-probe-input-identity.json; bounded-probe-diff.patch
  - claim: Only positive Metal L2 distances in the proved integer/Pythagorean family use beta times the true distance, where beta=6u+8u² and u=2^-24.
    evidence_level: E2
    evidence: numpy_bf_probe_spec_bound.py distance_check; phase0-precision-adjudication.md signed derivation; decisions.md rule3 justification
  - claim: CPU L2, IP on both backends, true zero, padding and query-batch distance equality remain exact; ID domain, uniqueness, exact optimum and all strictly better IDs are checked.
    evidence_level: E2
    evidence: logs/p0-metal-verifier/numpy_bf_probe_spec_bound.py:14-43,75-84
  - claim: The diagnostic uses independent NumPy float64 truth with explicit true-L2 and negated-IP conversions, not elips CPU or GPU output as semantic truth.
    evidence_level: E2
    evidence: logs/p0-metal-verifier/numpy_bf_probe_spec_bound.py:8,27; include/elips/vector_engine/Metrics.hpp:10-22
  - claim: Actual diagnostic execution held an exclusive atomic GPU lock, released in finally, and neither production code nor existing repository tests were changed.
    evidence_level: E0
    evidence: ledger/p0-metal-verifier.jsonl bounded-probe milestones; commands.jsonl; own report-only git changes
---

Summary:
- E0 separate diagnostic: **132 passed / 0 failed**, seed 2026111104.
- E0 66 IP and 66 L2 cases, including both CPU and explicit Metal requests.
- E0 all previously halted L2 dimensions and four empty-database cases completed.
- E2 only Metal positive L2 uses the independently specified beta*trueDistance bound.
- E2 CPU L2, IP, true zero, padding, batch equality and true-optimum ID checks stay strict.
- E0 original failed probe/log hashes unchanged; data-generator loop byte-identical.
- E2 signed different-agent WRONG-TEST verdict is recorded in decisions.md before this run.
- No generic rtol, absolute floor, fitted threshold or repository test change.
- No broad parity gate; arbitrary floats, cosine, nonfinite inputs and CUDA/HIP NOT VERIFIED.

## Authorization, method and evidence

All artifact paths are rooted at `/Users/kuroyami/TuboxLabProject/ellips/.agentic/`.
E2 different-agent precision review: `phase0-precision-adjudication.md`, commit
`6298b7a82d4616590ee00b803bda3a585a4e0cc3`. Its signed WRONG-TEST verdict addresses the
original zero-error sqrt premise using official Apple MSL 4.1 fast sqrt/rsqrt behavior.
The orchestrator recorded the rule3 written justification and authorized only a NEW probe.
The original failed script/assertions/log were not edited or removed.

E2 exact bound: `beta = 6u + 8u² = 12582913/35184372088832`, `u=2^-24`.
The integer line-vector squared sums are exact; fast sqrt is approximated as S*rsqrt(S).
The MSL rsqrt bound <=2ULP contributes at most4u*sqrt(S), and permitted multiplication
rounding at most2u*(1+4u)*sqrt(S), giving beta. This is independent of observed errors.
E2 for this family, max true distance170 gives max permitted absolute error below0.000061;
distinct true-distance levels differ by at least1, so interval overlap cannot justify
wrong optimum IDs. All strictly better IDs and the exact kth true-distance cutoff are
therefore asserted directly, in addition to independent per-ID distance checks.

E0 dataset/coverage: original seed2026111104; nq7,nb43; d1/3/7/31/33/127;
noncontiguous host views; duplicates; zero-IP queries; k1/5/43/48; batched and individual
queries at d33; empty-database padding on CPU/Metal for both metrics. Data-generating
loop text compares byte-identical across original/new scripts. Only the diagnostic
numeric comparison and additional strict ID assertions changed in the new file.

E2 metric truth is explicit: `sqrt(sum((q-x)^2))` for ELIPS true L2, and `-q@x.T` for
ELIPS ordering-normalized inner product. These intentionally differ from raw FAISS
squared-L2/positive-IP magnitudes; the Phase3 T3/divergence decision is still pending.
No silent sqrt/sign transform or raw FAISS output parity claim is made.

E0 command capture: `numpy-bf-spec-bound-probe.txt`, exact Python3.12 venv executable,
fresh baseline Metal extension, PYTHONPATH and bytecode environment, exit0. The probe
held atomic gpu-lock for its real Metal requests and released it in finally.
E0 preservation hashes:

- Original strict script: `952d6b2372dbc292eb19193ae40fed4b6462e734f660419f469a417c7fbb7e6d`.
- Original strict failure log: `f51af3c957c838b3cef047f020360bb61cc9efaa0e5b578c459c6238953f3305`.

The original80-case75/5failure result remains negative evidence for the wrong precision
model; this132-case execution is a separate corrected diagnostic, not rewritten history.

## Scope limits and reproduction

E3 no generic float/large-magnitude/high-dimensional accumulation policy follows from
this exact integer family. Cosine, NaN/Inf, denormals, allocation limits, lifecycle/soak,
concurrency, full debug/shader-validation, mutation/coverage/sanitizer gates remain
NOT VERIFIED by this diagnostic. CUDA/HIP NOT EXECUTED. It grants no phase/final gate.

```sh
STATE=/Users/kuroyami/TuboxLabProject/ellips/.agentic
# Acquire atomic STATE/gpu-lock before execution, release in finally.
PYTHONPATH="$STATE/build/p0-metal-resume/python-runtime-tree/bindings/python" \
PYTHONDONTWRITEBYTECODE=1 \
"$STATE/build/p0-metal-resume/python-venv/bin/python" \
"$STATE/logs/p0-metal-verifier/numpy_bf_probe_spec_bound.py"
```

Standalone separate diagnostic source:

```python
import json,sys
import numpy as np
import elips
SEED=2026111104
U=2.0**-24
BETA=6*U+8*U*U
rng=np.random.default_rng(SEED)
print(json.dumps({'seed':SEED,'module':elips.__file__,'extension':elips._core.__file__,'metrics':{'l2':'ELIPS documented true Euclidean L2, explicitly sqrt(NumPy squared L2)','ip':'ELIPS documented negated inner product, explicitly -NumPy dot product'},'truth':'independent NumPy float64 arithmetic','numeric_tolerance':{'CPU_L2':0,'IP_both_backends':0,'Metal_L2_scoped_beta':BETA,'true_zero':0},'tolerance_derivation':'Signed separate-agent Apple MSL4.1 fast sqrt contract bound beta=6u+8u^2; finite exact Pythagorean integer family only. Original failed zero-tolerance script/log preserved.','differential_ground_truth':'none: CPU and Metal each checked against independent math'}),flush=True)
rows=[]
consecutive_same=0
last_error=None
halted=False

def distance_check(got,expected,metric,device):
 if metric=='l2' and device=='metal':
  actual=np.asarray(got,dtype=np.float64);target=np.asarray(expected,dtype=np.float64)
  assert np.all(np.isfinite(target)) and np.all(target>=0) and np.all(target<=170), 'scoped integer-family normal true-L2 premise'
  zero=target==0
  np.testing.assert_array_equal(actual[zero],target[zero])
  assert np.all(np.abs(actual[~zero]-target[~zero])<=BETA*target[~zero]), 'spec-derived Metal L2 bound exceeded'
 else:
  np.testing.assert_array_equal(got,expected)

def truth_check(q,x,k,metric,device):
 truth=-q.astype(np.float64)@x.astype(np.float64).T if metric=='ip' else np.sqrt(np.square(q.astype(np.float64)[:,None,:]-x.astype(np.float64)[None,:,:]).sum(axis=2))
 D,I=elips.bf_knn(q,x,k,metric,device)
 take=min(k,len(x))
 distance_check(D[:,:take],np.sort(truth,axis=1)[:,:take].astype(np.float32),metric,device)
 for i in range(len(q)):
  labels=I[i,:take]
  assert np.all((labels>=0)&(labels<len(x))), 'ID domain'
  assert len(np.unique(labels))==take,'duplicate returned IDs'
  selected_truth=truth[i,labels]
  np.testing.assert_array_equal(np.sort(selected_truth),np.sort(truth[i])[:take])
  if take:
   cutoff=np.sort(truth[i])[take-1]
   assert np.all(selected_truth<=cutoff), 'selected ID above exact kth true-distance cutoff'
   assert set(np.flatnonzero(truth[i]<cutoff)).issubset(set(labels.tolist())), 'missing strictly better true-distance ID'
  distance_check(D[i,:take],selected_truth.astype(np.float32),metric,device)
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
print(json.dumps({'result':'FAIL' if failures else 'PASS','cases':len(rows),'passed':len(rows)-failures,'failed':failures,'seed':SEED,'critical_remaining_not_executed':halted,'ids':'all returned IDs range/unique/tie-aware independent true distances','tolerance':{'Metal_L2_positive':BETA,'true_zero':0,'CPU_L2_and_all_IP':0},'metric_conversion':'explicit documented ELIPS true-L2 and negated-IP; not raw FAISS magnitude parity'}),flush=True)
sys.exit(1 if failures else 0)
```
