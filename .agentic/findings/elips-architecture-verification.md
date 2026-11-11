---
agent: phase1-architecture-verifier
phase: 1
status: needs-verify
verdict: ACCEPT-source-fact-map
architecture_sha256: b5423eab18c9cb6a8a318db5bff099b6a9bd638870edfae2b010f36666ce114e
claims:
  - claim: "Executed host-file checks reproduce all ten report claim counts, sampled claim text and random indices: 38/164 claims, each area meeting ceil(20%)."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/phase1-architecture-verifier/audit-command.txt; audit-receipt.json; exact command below"
  - claim: "The independently sampled synthesis claim 3 is supported statically: true L2, negated IP and normalized-input cosine use lower-is-better scores."
    evidence_level: E2
    evidence: "include/elips/vector_engine/Metrics.hpp:10-24; src/Metrics.cpp:104-118; src/Database.cpp:842-853"
  - claim: "The corrected diagram distinguishes database, Index construction/factories and raw GPU API entry paths, with query dispatch to index/record search and explicit native distribution construction."
    evidence_level: E2
    evidence: "bindings/python/elips_python.cpp:150,2971,3034,3074,3138; src/c_api/elips_c_api.cpp:57-71; src/Database.cpp:829,1217-1251; src/IndexFactory.cpp:59,100; src/gpu_engine/GpuDistributedIndex.cpp:41-43"
  - claim: "Ownership, Python label/padding and reset distinctions in the synthesis match the cited members and adapter code; these facts do not prove safe lifetime or synchronization."
    evidence_level: E2
    evidence: "include/elips/elips.hpp:326-338,425-442; bindings/python/elips_python.cpp:432-502,563-580,2441,2467,2902; include/elips/index_engine/Index.hpp:39"
  - claim: "GPU graph delegation, hybrid CPU fallback and CPU quantization stages remain visible source paths; Metal completion/cache and CUDA/HIP bounds paths are unproved safety areas."
    evidence_level: E2
    evidence: "src/gpu_engine/GpuGraphIndex.cpp:115-118; GpuHybridIndex.cpp:62-68; GpuQuantizationPipeline.cpp:17-52; backends/metal/MetalBackend.mm:24-44,239-243; backends/cuda/CudaBackend.cu:144-166; backends/hip/HipBackend.hip:178-196"
  - claim: "Host reads of the orchestrator CPU audit captures find literal commands, retained failing exits and independent fixture truth; this task did not reexecute those product probes."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/orchestrator/phase1-wave1-audit/a2-reset.txt:1; a3-sq-range.txt:1; a3-invalid-metric.txt:1; a4-search.txt:1; a5-io.txt:1; a10-exception.txt:1"
  - claim: "Executed source-preservation commands exit zero for production and test trees in root and the owned worktree; 542 captured root source lines byte-match current source."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/phase1-architecture-verifier/audit-receipt.json; source-preservation-root.txt; source-preservation-worktree.txt"
---

Summary:
- ACCEPT the corrected architecture as an E2 source fact map, restricted to the reviewed hash.
- Seed 2026111115 selects synthesis claim 3: 1/5 (20%); zero false sampled claims found.
- Directed checks also cover API construction, dispatch, ownership, reset/padding and GPU CPU stages.
- All ten area headers/summaries were read; root sampling arithmetic and claim text independently reproduce.
- Root corrected two diagram ambiguities found by this cold review before this verdict.
- E0 here means executed host-file/arithmetic/command checks, not new index or GPU behavior proof.
- Recorded failing probes, baseline failures/skips and unproved GPU safety paths remain open.
- CUDA/HIP remain NOT COMPILED / NOT EXECUTED; no GPU/runtime/FAISS command ran here.
- No source/test/FAISS edits, parity certification, fix verification or Phase1 gate grant.

Reviewed current ROOTSTATE `elips-architecture.md`, `claims.md`, `decisions.md`, mission,
integrity and gate state. Source citations resolve in the owned worktree at HEAD
`7f09a191e763610a897448258f633ba0d9ed8af3`; inspected production trees equal the mission base
`f0d28ee68ac70f0a77fb966775f3b62a61c6da79`. ROOTSTATE is
`/Users/kuroyami/TuboxLabProject/ellips/.agentic`. Signed: phase1-architecture-verifier,
2026-11-11; different agent from the synthesis author.

The original diagram hash `84375753824b28e96df302a2ee5a4cad7c771ab57d999313597d403ee1d6c315`
used one factory node for all Python Index construction and included distribution downstream
of it. Named Python constructors directly instantiate indexes (`elips_python.cpp:3078,3092,
3104,3116,3129`); only its string factory uses `index_factory` (`:3143`). Distribution accepts
explicit owned native children (`GpuDistributedIndex.hpp:22`; cpp:41-43), whereas Database's
`make_index` constructs brute force/hybrid and hybrid selects its GPU child
(`IndexFactory.cpp:107-119`; `GpuHybridIndex.cpp:14-38`). Root changed the node to
“Index constructors and factories” and added an explicit native distribution node.
The reviewed hash above contains these corrections. Query planning calls `index_->search`
or record scans (`Database.cpp:1217-1251`); it does not call a construction factory.

The metric sample establishes a static convention with a normalized-input precondition,
not a numerical guarantee or approved FAISS divergence. Python fills `-1/+inf`, maps fresh
RecordIDs to int64 labels, and rebuilds Flat/HNSW on reset (`elips_python.cpp:432-502`);
the base native reset is empty and these classes omit overrides (`Index.hpp:39`,
`IndexFlat.hpp:26-51`, `IndexHNSW.hpp:39-65`). Collection's map/index and borrowed WAL/backend
members differ from Database's owning members; destruction clears collections first
(`elips.hpp:328-335,430-439`; `Database.cpp:1614-1616`). Keep-alive/GIL source establishes
relationships, not race freedom (`elips_python.cpp:2441,2467,2902-2912`).

Shared const codecs, byte widths and residual training match `QuantParams.hpp:17`,
`ProductQuantizer.hpp:45`, `ScalarQuantizer.hpp:41`, `IndexIVFPQ.cpp:56-70`.
Persistent construction precedes loading and destruction can checkpoint during unwinding
(`Database.cpp:1603-1616,1850-1860`); root's fresh owned IO fixture capture retains both
StorageErrors and lost original records, with exit 1 (`a5-io.txt:1-12`). Backend descriptors
need explicit cleanup (`GpuBuffer.hpp:16`; `MetalBackend.mm:155-158`). Graph search is CPU
HNSW; empty GPU errors can trigger silent hybrid CPU search (`GpuGraphIndex.cpp:118`;
`GpuBruteForceIndex.cpp:112,117`; `GpuHybridIndex.cpp:64-68`). Backend APIs and kernels remain
separate evidence: Metal waits/copies without checking completion status and lazily mutates
its pipeline cache; CUDA/HIP count products/narrowing remain unchecked at the cited paths.

| Area | Claims | Root sample / fraction | Seed | 1-based indices |
|---|---:|---:|---:|---|
| Core | 12 | 3 / 25% | 2026111112 | 4,7,9 |
| Indexes | 12 | 3 / 25% | 2026111113 | 2,6,10 |
| Quantization/training | 16 | 4 / 25% | 2026111113 | 4,5,13,15 |
| Search | 13 | 3 / 23.08% | 2026111113 | 4,6,8 |
| Persistence | 18 | 4 / 22.22% | 2026111114 | 3,6,7,15 |
| GPU common | 17 | 4 / 23.53% | 2026111114 | 5,9,15,17 |
| Metal | 21 | 5 / 23.81% | 2026111114 | 2,9,12,16,18 |
| CUDA | 20 | 4 / 20% | 2026111114 | 2,12,13,18 |
| HIP | 19 | 4 / 21.05% | 2026111114 | 4,10,13,14 |
| Bindings/build/tests | 16 | 4 / 25% | 2026111114 | 4,5,6,11 |

Arithmetic is 38/164 = 23.17% overall, with each per-report ceiling met. One seeded RNG is
consumed sequentially in each wave's logged report order; resetting it per report would
produce different indices. All captured sampled claim text equals current headers. Root's
source-sample files are bounded excerpts rather than complete proof of compound claims;
this review reopened relevant call/ownership/dispatch paths. Byte matching their 542 lines
confirms provenance only. Root's reported zero false samples is not an independent exhaustive
verdict on all 164 claims; this verifier found no contradiction in its sample/directed checks.

Recorded CPU captures include reset, SQ range/metric loading, search, fresh IO and Python
exception diagnostics with exact argv/environment and failing exits. They remain negative
evidence, not fixes. CPU/Metal baseline counts agree with retained summaries; no current
suite was run here. Metal's prior 132-case bound remains restricted to its declared input
family. Source maps, test presence, capability metadata and CI settings supply no CUDA/HIP
compile/execution or all-feature correctness proof. Packaging's missing vendor template is
supported by `setup.py:34` and `CMakeLists.txt:481`; no package build was performed here.

Exact administrative reproduction command (host file reads, no product/GPU execution):

```sh
python3 /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/phase1-architecture-verifier/audit.py > /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/phase1-architecture-verifier/audit-command.txt 2>&1
```

Receipt and reviewed architecture snapshot are under `logs/phase1-architecture-verifier/`;
direct source excerpts are `source-spotchecks.txt`. Report remains needs-verify for root's
separate deliverable audit and report-only merge. Root owns the full current CPU/Metal
regression and Phase1 gate. All source bugs stay open until the required later phases.
