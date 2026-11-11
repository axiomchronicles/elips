---
agent: f5-training
phase: 2
status: needs-verify
source_root: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss
source_commit: f777f7d82d30a444febaa29654296738d85b3f7a
claims:
  - claim: "Clustering owns fp32 centroid/statistic vectors, uses size_t d/k and int64 row labels, and borrows training rows, optional weights/codec and a mutable assignment Index."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.h:108-167; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.cpp:223-224"
  - claim: "Clustering defaults are 25 iterations, one redo, seed 1234, 39/256 minimum/maximum points per centroid, random initialization and zero relative early-stop threshold."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.h:22-85"
  - claim: "train_impl rejects n<k, null rows, mismatched codec/index dimensions and zero encoded decode blocks; enabled raw fp32/fp16 checking rejects NaN and Inf but does not scan codec-decoded rows."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.cpp:99-150"
  - claim: "Training caps sampled rows at k*max_points_per_centroid; ordinary permutation sampling is without replacement and limited to INT_MAX rows, while the faster SplitMix64 path can repeat rows and copies matching weights."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.cpp:170-187; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ClusteringHelpers.cpp:107-177"
  - claim: "Random seeding retains permutation compatibility; k-means++ samples by nearest squared L2 and AFK-MC2 uses a regularized D2 proposal plus a Metropolis chain, including existing centroids in distances."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.cpp:252-315; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ClusteringInitialization.cpp:95-202,206-277,280-373,426-438"
  - claim: "Each Lloyd iteration searches one centroid per row, sums returned scores without weights, computes weighted or ordinary fp32 means, splits empty clusters, postprocesses centroids and resets/adds the assignment index."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.cpp:333-447; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ClusteringHelpers.cpp:46-103,180-216,264-327"
  - claim: "Spherical normalization precedes integer rounding and processes all centroids; frozen input centroids are excluded from mean updates and splits rather than from postprocessing."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.cpp:36-45,387-414,437; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ClusteringHelpers.cpp:56-59,273-274"
  - claim: "Stopping compares relative score change only after iteration zero, treating previous objective zero as maximal change; redos select the lowest distance or highest similarity objective and restore selected centroids/index contents."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.cpp:226-229,449-491"
  - claim: "Encoded assignment decodes bounded blocks; fp16 assignment calls search_ex and centroid updates read fp16 directly; nonrandom codec initialization widens all sampled rows."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.cpp:155-168,255-258,287-312,337-410"
  - claim: "Clustering1D calls sorted contiguous-partition dynamic programming accelerated by SMAWK; progressive clustering optionally applies PCA, expands dimensions exponentially and pads warm starts with zero columns."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/Clustering.cpp:500-523,553-560,585-643; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/kmeans1d.cpp:191-239,278-290"
  - claim: "IVF coarse training either reuses a trained nlist-sized quantizer, lets it train alone, clusters with it, or fits centroids using a separate assigner before adding them; default coarse iterations are reduced to ten for large clusterings."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:45-50,108-212; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/index_factory.cpp:125-152"
  - claim: "IVF training fits coarse centroids before its raw/residual encoder and sets readiness last; IVFPQ trains PQ then optional polysemous relabeling/precomputed tables; PQ trains subspaces separately or with one shared dictionary."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:1543-1575; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVFPQ.cpp:76-98; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ProductQuantizer.cpp:134-229"
  - claim: "OPQ alternates rotating rows, training/encoding/decoding PQ and updating the rotation using an SVD of input/reconstruction cross-products; later PQ rounds use hot-start centroids."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/VectorTransform.h:250-270; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/VectorTransform.cpp:1332-1460"
  - claim: "SuperKMeans is a separate rotated-space full-GEMM/ADSampling variant; IVF opt-in rejects an external clustering index, encoded codec rows and unsupported metrics, requiring spherical IP or L2."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/SuperKMeans.h:8-23,35-101; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:147-169"
  - claim: "Vector factory parsing recursively composes IDMap/refinement wrappers, dimension-changing transforms and parenthesized coarse indexes, then basic/graph/IVF storage; it uses whole-string regex matches and returns a raw allocated Index pointer."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/index_factory.cpp:88-90,1019-1168,1259-1315; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/index_factory.h:15-23"
  - claim: "Factory-created wrapper/IVF ownership flags adopt children; transform dimension is updated before parsing the child and runtime training applies upstream transforms before training downstream components."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/index_factory.cpp:147-152,1037-1050,1066-1114; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexPreTransform.cpp:46-59,62-119"
  - claim: "Factory numeric parameters use stoi and binary multipliers for nlist k/M; PQ constructors enforce M>0, d%M==0 and at most 24 bits; selected compositions reject IP while malformed descriptions throw detailed messages."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/index_factory.cpp:155-159,272-282,303-309,433-438,1296-1304; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ProductQuantizer.cpp:65-75"
  - claim: "Binary factory handles IDMap wrappers, BIVF/BHNSW/BHash/BFlat, using sscanf for numeric families rather than requiring complete-string consumption."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/index_factory.cpp:1318-1379"
  - claim: "Centroid accumulation partitions centroids across OpenMP threads, scans row assignments per thread and checks invalid labels after joining; PQ can parallelize independent slices and captures/rethrows worker exceptions."
    evidence_level: E2
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ClusteringHelpers.cpp:61-103; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ProductQuantizer.cpp:195-215"
  - claim: "Two exact CPU arithmetic fixtures passed: known means -10/+10 with SSE 16, and weighted mean 1.5 with unweighted statistic 2.5 versus weighted SSE 3."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f5-training/commands.jsonl:1; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f5-training/cpu-probe.txt:2-3"
  - claim: "Installed CPU execution copied unnormalized spherical n=k rows and ran all five zero-objective iterations."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f5-training/cpu-probe.txt:4-5; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f5-training/commands.jsonl:1"
  - claim: "Installed CPU execution recorded seven expected RuntimeErrors, constructed IDMap2/PCA2/IVF2/Flat with inner product, and accepted binary description BHNSW2junk."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f5-training/cpu-probe.txt:6-14; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f5-training/commands.jsonl:1"
  - claim: "The executed CPU oracle is the installed faiss-cpu 1.16.0 module in the owned venv; this does not establish binary identity with the checked-out source commit."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f5-training/cpu-probe.txt:1; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f5-training/source-state.json:1"
  - claim: "For fixed assignments and positive total weights, the weighted mean minimizes squared-L2 error; unit centroid norms make L2 and maximum IP assignment equivalent, but generic assignment indexes need not implement this exact objective."
    evidence_level: E3
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/impl/ClusteringHelpers.cpp:82-100; /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss/faiss/IndexIVF.cpp:188-192; derivation in report prose"
---

FAISS separates assignment, centroid updates and index construction into reusable components.
The source map covers float/encoded/fp16 clustering, initialization, coarse/codec training and recursive factory composition.
Two exact independent CPU arithmetic fixtures passed; seven expected error cases were captured with complete text.
Weighted means and unweighted statistics differ; the n=k shortcut and zero-objective stop guard have distinct edge behavior.
The source and installed oracle both advertise 1.16.0, but the binary's source identity is not established.
No FAISS/elips sources or tests changed; no reference build, cache generation or dependency installation was performed.
E1 compilation was not attempted. FAISS GPU, CUDA and HIP were NOT EXECUTED.
This report requires an independent claim audit and makes no parity, T3 or general correctness conclusion.

All source paths below are relative to `source_root`; exact absolute citations are in the YAML claims. Source version macros are `faiss/Index.h:18-20`. Source Git state and exact read-only commands are captured in `logs/f5-training/source-state.json` under root state.

**API, parameters and lifecycle.** `Clustering::train(n,x,index,weights)` is row-major fp32 training; `train_encoded` accepts byte rows through an existing codec; `train_ex` admits Float32 or Float16, with fp32 centroids. The object owns its vectors and temporary buffers, while its index reference is deliberately mutated and retains final centroids. Python `Kmeans` converts rows to contiguous fp32, chooses FlatL2 or FlatIP for spherical mode, accepts initial centroids, and copies C++ statistics into Python arrays (`extra_wrappers.py:532-646`). The clustering wrapper validates dimensions and weight shape, while encoded Python rows must match `sa_code_size()` (`class_wrappers.py:264-323`). These assertions are distinct from C++ exceptions.

| Parameter group | Defaults and effect (E2, Clustering.h:22-85) |
|---|---|
| Budget/statistics | `niter=25`, `nredo=1`, `verbose=false`; ordinary coarse IVF overrides niter to 10. |
| Centroid constraints | `spherical=false`, `int_centroids=false`, `frozen_centroids=false`; constraints run after initialization and each update. |
| Assignment maintenance | `update_index=false`; an initially untrained index is trained on centroids, then optional retraining happens each iteration. |
| Sampling | `min_points_per_centroid=39` warns; `max_points_per_centroid=256` caps rows; `use_faster_subsampling=false`. |
| Reproducibility | `seed=1234`; negative seed reads a high-resolution clock, independently in sampling and initialization. |
| Encoded input | `decode_block_size=32768`, `check_input_data_for_NaNs=true`; the latter checks raw fp32/fp16, not decoded codec rows. |
| Initialization/stop | RANDOM, AFK chain length 50, `early_stop_threshold=0`; header calls its nominal range [0,1]. |
| Alternate algorithm | `use_super_kmeans=false`; honored only by explicit supporting callers, not vanilla Clustering dispatch. |

The normal path checks `n>=k` before subsampling and warns below `39*k`; the warning is not a minimum-training exception. In `n==k`, it copies original rows through `decode_rows`, appends one zero objective statistic, resets/adds the index and returns before initializer validation, centroid postprocessing or index training (`Clustering.cpp:189-206`). If subsampling itself reduces n to k, the copy still uses `x_in` rather than the sampled pointer. This last branch is E2 only; it was not probed.

**Algorithms and WHY.** Assignment is `Index::search(...,1)` or `search_ex`, allowing different assignment implementations without replacing the centroid loop (`Clustering.h:96-105`). Squared-L2 Lloyd updates derive from differentiating `sum_i w_i ||x_i-c||^2`: `c=sum(w_i*x_i)/sum(w_i)` for positive total weight. This is a local assignment/update property (E3), not a global optimum guarantee or a guarantee for arbitrary metrics/approximate assigners. For unit c, `||x-c||^2=||x||^2+1-2*x.c`, explaining the source's spherical L2/IP equivalence; ordinary spherical mode normalizes centroids rather than input rows.

The returned-score objective uses a float sum before that iteration's centroid update. It is unweighted even when means use weights, and its last value need not be a fresh score of the final table. Centroid sums/counts are fp32. Empty nonfrozen clusters split a donor, bounded probabilistic selection falls back to the largest cluster, and coordinates receive alternating symmetric `1±1/1024` perturbations; donor mass is assumed to divide evenly (`ClusteringHelpers.cpp:264-327`). Frozen rows still undergo whole-table normalization/rounding.

RANDOM uses a seeded permutation and fills the missing centroid suffix. The redo seed is `actual_seed+1+redo*15486557`. k-means++ selects an initial uniform point unless centroids already exist, then samples proportional to minimum **squared L2**, even if subsequent assignment uses IP. Its zero-mass distribution falls back to uniform sampling. AFK-MC2 uses `q_i=0.5*D_i^2/sum(D^2)+0.5/n` from initial distances, samples distinct selected row indices, and accepts proposals by `min(1,D_proposed^2*q_current/(D_current^2*q_proposed))` when current distance is positive. Header complexities are O(nkd) and O(nd)+O(mk²d), and comments motivate better initialization/cheaper approximation; no quality/speed result was executed (`ClusteringInitialization.h:16-44`). Neither initializer receives the training weights.

Ordinary sampling limits training cost and memory; faster sampling trades permutation work for possible duplicate rows (`Clustering.h:45-60`). Codec assignments widen at most a decode block, but centroid updates decode assigned rows one at a time using per-thread scratch. Nonrandom codec initialization allocates `n*d` floats; fp16 initialization reads rows through specialized row helpers (`Clustering.cpp:287-312`, `ClusteringInitialization.cpp:473-513`). This memory distinction matters before assuming encoded training always bounds all temporary allocations.

Early stopping uses `abs(prev-obj)/abs(prev)`; when prev is zero it substitutes maximum double, so zero-to-zero does not stop with default threshold. Redos compare objective orientation using `is_similarity_metric`. `iteration_stats` is appended without a per-redo clear, and saving a best redo copies the accumulated vector; do not infer one isolated trace per selected redo. Provided prefixes are not restored to their original input values before later redos (`Clustering.cpp:232-268,423,474-489`). No negative/zero iteration, excess-input-centroid or invalid-weight execution was attempted; there is no comprehensive range/finite validation for those fields in this path.

Clustering1D sorts and minimizes contiguous interval costs with DP/SMAWK, then returns interval means; its public statistic contains zero obj and a computed imbalance, not an SSE certificate. Progressive mode defaults to ten stages/ten iterations, optionally fits PCA, uses `di=int(d^((1+i)/steps))`, preserves existing columns with zeros in newly introduced dimensions, and reverses PCA on output. The header cites residual-vector-quantization work as rationale; source presence does not establish improved recall (`Clustering.h:216-227`, `Clustering.cpp:553-643`).

**Training composition.** A trained coarse quantizer already containing nlist vectors is reused. `quantizer_trains_alone=0` clusters using the quantizer or supplied assigner; 1 calls its own train and requires nlist-sized output; 2 fits with separate FlatL2 by default, then trains/adds centroids into a complex quantizer. Factory selection treats Flat as 0, multi-index/residual coarse as 1, and HNSW/other complex indexes as 2 because they cannot generally serve as the k-means assignment index (`index_factory.cpp:125-145`). IVF coarse niter=10 explicitly limits work for large clusterings.

IVF then optionally samples encoder rows and fits raw vectors or `x-reconstruct(coarse_assignment)` residuals. Encoded/fp16 IVF widens only selected encoder rows, with seed 1234 for that sampling (`IndexIVF.cpp:1427-1483`). IVFPQ's encoder budget is `pq.cp.max_points_per_centroid*pq.ksub`; readiness is set after both coarse and encoder training. PQ uses `ksub=2^nbits`, `dsub=d/M` and separate subspace dictionaries; training modes include default, hot-start, shared, hypercube and hypercube/PCA. Hypercube falls back to default when dsub<nbits, and shared mode treats all n*M slices as one training set (`ProductQuantizer.cpp:134-229`). Encoding selects codes against learned codebooks; it is not the same operation as fitting those codebooks.

OPQ's documented purpose is rotating dimensions to reduce PQ reconstruction error. It trains PQ, encodes/decodes, computes cross-products and performs a Procrustes-style SVD rotation update, then uses PQ hot starts; defaults are 50 outer, 40 first PQ and 4 later PQ iterations, maximum 65536 training rows (`VectorTransform.h:250-270`). In a factory pretransform chain, downstream training receives transformed rows; OPQ's training PQ may be supplied separately from the eventual child index.

SuperKMeans has separate defaults: front-dimension fraction 0.125, PDX blocks 64, significance factor 1, pruning target 0.95–0.97, adjustment 0.20, minimum front dimension 16, batches 4096/1024 and OpenMP chunk 8. Its header recommends large k/d and documents distribution limitations. Iteration zero uses full GEMM; later iterations use partial GEMM and ADSampling in randomly rotated space; output is unrotated. It reports imbalance NaN and search time equal to iteration time (`SuperKMeans.h:16-101`). Those recommendations and statistical assumptions are E2 documentation, not measured guarantees; this variant was not executed.

**Factory grammar, validation and ownership.** `index_factory(d,description,metric=L2,own_invlists=true)` constructs components and returns an allocated raw pointer; the caller owns the returned index. It does not fit components that require training. IDMap/IDMap2 accept prefix or suffix for compatibility; RFlat and Refine(...) recursively wrap candidates. Transform parsing must occur before parenthesis normalization because transforms change d; it builds child indexes at the transformed dimension and prepends transforms in original order. Parenthesized nested indexes are replaced with local IndexN placeholders (`index_factory.cpp:1035-1132`).

Transform tokens cover PCA whitening/rotation, L2norm, random/Hadamard rotations, ITQ, OPQ and padding (`index_factory.cpp:234-265`). Storage families include Flat/LSH/lattice/SQ/PQ, additive quantizers, RaBitQ/EDEN and FastScan; graph families include HNSW/NSG/PiPNN and compile-conditional SVS; IVF combines Flat/graph/custom coarse quantization with raw/PQ/SQ/additive/other encoders (`index_factory.cpp:380-565,572-690,829-1016`). HNSW defaults to M=32 and accepts comma/underscore separators. PQ defaults to eight bits; `np` disables factory-enabled polysemous training. IVF `k` and `M` nlist suffixes multiply by 1024 and 1048576; these are not decimal units. `IVF...,SQ...` selects residual coding; PQ4 FastScan's `r` suffix controls residual coding (`index_factory.cpp:311-314,416-445,1150-1167`).

Recursive `unique_ptr` temporaries manage intermediate objects, with `.release()` and ownership flags transferring children to finished wrappers/IVF indexes; pretransform destruction deletes owned transforms and child. This is a construction ownership pattern, not an audited universal exception-safety proof. Direct IVF receives own_invlists, but many float wrapper recursion calls omit it and therefore use the default true; binary IDMap recursion forwards it explicitly (`index_factory.cpp:1039-1048,1099-1100,1293-1294,1330-1340`).

Vector regex matching consumes whole strings, but numeric conversion is `std::stoi` and includes conversion exceptions; constructors enforce type-specific invariants. There is no single exhaustive parameter validator. IMI/Residual and IVFPQR compositions explicitly restrict metrics, dimension/PQ mismatch rejects in ProductQuantizer, and syntax errors name the failing string/component. FaissException stores a text message; throw macros include function/file/line, without a numeric error-code field (`FaissException.h:20-35`, `FaissAssert.h:71-99`). Binary numeric tokens use sscanf and permit trailing text; only BFlat uses exact equality.

**Threading and evidence limits.** Centroid workers own disjoint centroid ranges and per-thread scratch, preserving row visitation order within each centroid; invalid assignment labels are collected with an atomic flag and rejected after joining. PQ can parallelize independent dictionaries only when there is no shared assignment index and input does not alias its codebook, with exception aggregation. This internal parallelism does not establish safe simultaneous training on a shared Clustering/index; those objects are mutated throughout (E3). Factory parse temporaries are local, while `index_factory_verbose` is a mutable global (`index_factory.cpp:80,1026`). No race/TSan test was executed.

Reproduction: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /Users/kuroyami/TuboxLabProject/ellips/.agentic/venv/faiss-oracle/bin/python -B /Users/kuroyami/TuboxLabProject/ellips/.agentic/build/f5-training/cpu_probe.py`. Exact argv/cwd/environment/seed 120517/exit 0 are in `/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f5-training/commands.jsonl:1`; full output is `cpu-probe.txt`. Expected means/SSE and nearest assignments derive from separately authored integer points and NumPy float64 math, with zero tolerance. Two arithmetic cases passed; two edge behaviors, seven error matches and two constructions were recorded without claiming general success. The installed module path and version are captured at output line 1; no GPU path was requested or executed. E0 scope is this installed binary and these cases only; E2 is the checked-out source. No source rebuild identity, GPU parity, broad training optimality, performance or adversarial completeness was established.
