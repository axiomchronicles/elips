---
agent: p0-oracle
phase: 0
status: needs-verify
claims:
  - claim: FAISS CPU 1.16.0 and NumPy 2.5.4 installed into the dedicated state venv.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/venv-create.txt; faiss-install.txt; oracle-freeze.txt
  - claim: Twelve L2/IP CPU smoke cases pass exact NumPy ground truth and tie-aware ID checks with logged seed 20261111.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/oracle-smoke.txt; oracle_smoke.py
  - claim: Empty and k-greater-than-ntotal cases return checked -1 IDs and metric-specific float32-extreme padding.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/oracle-smoke.txt; oracle_smoke.py
  - claim: CPU flat-index serialization round-trips preserve checked search distances and IDs.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/oracle-smoke.txt; oracle_smoke.py
  - claim: Installed faiss-cpu exposes MAC_METAL compile options and one GPU, but this smoke invokes only CPU IndexFlat classes and CPU IO.
    evidence_level: E0
    evidence: .agentic/logs/p0-oracle/oracle-smoke.txt; oracle_smoke.py
---

- [E0] Dedicated venv: `/Users/kuroyami/TuboxLabProject/ellips/.agentic/venv/faiss-oracle`.
- [E0] Python 3.15.0; faiss-cpu 1.16.0; numpy 2.5.4; packaging 26.3.
- [E0] CPU L2/IP oracle smoke: 12 cases pass against independent exact integer arithmetic; seed 20261111.
- [E0] Dataset 64x7, queries 9x7; duplicates and all-zero query; k=1,7,64,69; empty index and save/load.
- [E0] CPU classes `IndexFlatL2` and `IndexFlatIP` were used; no FAISS GPU search/clone/index was invoked.
- [E0] Available package reports `OPTIMIZE DD ARM_NEON MAC_METAL` and one GPU, contradicting the preliminary no-Metal assumption.
- [E3] This establishes a usable CPU oracle, not FAISS GPU correctness or broad elips parity.

All captures/source: `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/p0-oracle/`.
The report is awaiting independent verification; author evidence alone does not grant a phase gate.

| Case | Independent assertion | Evidence |
|---|---|---|
| L2, k=1/7/64/69 | Exact ordered optimum distances and every returned ID's math distance; ID domain and uniqueness | E0 oracle-smoke.txt + oracle_smoke.py |
| IP, k=1/7/64/69 | Descending exact optimum dot products and every returned ID's math dot product; ID domain and uniqueness | E0 oracle-smoke.txt + oracle_smoke.py |
| Ties | Duplicates plus a zero query; all valid tied IDs accepted rather than fixed first-ID assertion | E0 oracle_smoke.py + logged results |
| k>64 padding | Every missing ID equals -1; every padded distance is +FLT_MAX (L2) / -FLT_MAX (IP) | E0 oracle_smoke.py |
| Empty L2/IP index | Every ID and padding value checked for nine queries, k=3 | E0 oracle_smoke.py |
| CPU IO, L2/IP | Reopened flat indexes reproduce full distance/ID arrays after independent truth search | E0 oracle_smoke.py |

[E0] NumPy truth casts integer FP32 coordinates to float64 before arithmetic. Coordinates are in [-8,8], dimension seven: squared L2 ≤7×16²=1792, absolute IP ≤7×8²=448. Every difference/product/partial sum is an exactly representable FP32 integer, so the justified tolerance is **zero**, not a fitted tolerance. Every selected ID is checked against its independently calculated distance, and sorted optimum distances establish tie-aware optimality.
[E0] Raw smoke output captures the complete first-query distance and ID list for every k. Assertions also inspect all other queries; the logs report the assertion-bearing program's exit 0 and final 12-case PASS.
[E3] The IO consistency checks supplement the independent metric checks; they are not a separate independent proof of the serializer's general correctness.

Exact install commands executed, outputs retained in venv-create.txt and faiss-install.txt:

```sh
python3 -m venv /Users/kuroyami/TuboxLabProject/ellips/.agentic/venv/faiss-oracle
/Users/kuroyami/TuboxLabProject/ellips/.agentic/venv/faiss-oracle/bin/python \
  -m pip install faiss-cpu numpy
/Users/kuroyami/TuboxLabProject/ellips/.agentic/venv/faiss-oracle/bin/python \
  /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/p0-oracle/oracle_smoke.py
/Users/kuroyami/TuboxLabProject/ellips/.agentic/venv/faiss-oracle/bin/python -m pip freeze
```

[E0] Frozen versions are faiss-cpu==1.16.0, numpy==2.5.4, packaging==26.3. A fresh reproduction should pin these versions; no global/Homebrew install was performed.
[E0] Installed module path: `.agentic/venv/faiss-oracle/lib/python3.15/site-packages/faiss/__init__.py`.
[E0] Package metadata reports Meta AI Research, facebookresearch/faiss home page, and MIT license; oracle-package-metadata.txt captures it.
[E3] No source-to-wheel bitwise reproducibility or online provenance authentication was attempted.
[E0] Source builds were unnecessary because the arm64 wheel installed successfully. Read-only reference tracked hashes remained equal (phase0-environment.md).

Standalone smoke source, retained under logs and reproduced below:

```python
from pathlib import Path
import faiss,numpy as np,json,sys
SEED=20261111
rng=np.random.default_rng(SEED)
faiss.omp_set_num_threads(1)
print(json.dumps(dict(seed=SEED,python=sys.version,faiss=faiss.__version__,faiss_module=faiss.__file__,numpy=np.__version__,compile_options=faiss.get_compile_options(),gpu_count=faiss.get_num_gpus() if hasattr(faiss,'get_num_gpus') else 'API absent',gpu_index_classes=[n for n in dir(faiss) if n.startswith('GpuIndex')]),indent=2))
x=rng.integers(-8,9,size=(64,7)).astype(np.float32);x[1]=x[0];x[2]=0
q=rng.integers(-8,9,size=(9,7)).astype(np.float32);q[0]=x[0];q[1]=0
checks=0
for metric,cls,ascending in [('L2',faiss.IndexFlatL2,True),('IP',faiss.IndexFlatIP,False)]:
    # Integer coordinates bound magnitudes below 2^24; all arithmetic is exactly representable in FP32.
    truth=((q.astype(np.float64)[:,None,:]-x.astype(np.float64)[None,:,:])**2).sum(axis=2) if ascending else q.astype(np.float64)@x.astype(np.float64).T
    index=cls(7);index.add(x)
    for k in [1,7,64,69]:
        D,I=index.search(q,k);m=min(k,len(x))
        order=np.sort(truth,axis=1);order=order if ascending else order[:,::-1]
        np.testing.assert_array_equal(D[:,:m],order[:,:m].astype(np.float32))
        for row in range(len(q)):
            assert np.all((I[row,:m]>=0)&(I[row,:m]<len(x))), (metric,k,row,'ID domain')
            assert len(np.unique(I[row,:m]))==m,(metric,k,row,'repeated ID')
            np.testing.assert_array_equal(D[row,:m],truth[row,I[row,:m]].astype(np.float32))
            # Tie-aware: ordered optimal distances plus per-ID truth; no arbitrary fixed-ID tie order.
            if k>len(x):
                np.testing.assert_array_equal(I[row,m:],np.full(k-m,-1,dtype=np.int64))
                sentinel=np.finfo(np.float32).max*(1 if ascending else -1)
                np.testing.assert_array_equal(D[row,m:],np.full(k-m,sentinel,dtype=np.float32))
        print(json.dumps(dict(metric=metric,k=k,query0_distances=D[0].tolist(),query0_ids=I[0].tolist(),exact_equal=True)));checks+=1
    empty=cls(7);D,I=empty.search(q,3)
    np.testing.assert_array_equal(I,np.full((len(q),3),-1,dtype=np.int64))
    sentinel=np.finfo(np.float32).max*(1 if ascending else -1)
    np.testing.assert_array_equal(D,np.full((len(q),3),sentinel,dtype=np.float32));checks+=1
    file=Path('/Users/kuroyami/TuboxLabProject/ellips/.agentic/build/p0-oracle')/f'faiss-smoke-{metric}.index'
    faiss.write_index(index,str(file));loaded=faiss.read_index(str(file));D,I=index.search(q,7);DL,IL=loaded.search(q,7)
    np.testing.assert_array_equal(D,DL);np.testing.assert_array_equal(I,IL);checks+=1
print(json.dumps(dict(result='PASS',independent_ground_truth='NumPy float64 integer arithmetic (exact FP32 representability)',test_cases=checks,seed=SEED)))
```
