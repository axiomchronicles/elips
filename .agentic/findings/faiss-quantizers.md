---
agent: f3-quantizers
phase: 2
status: needs-verify
source_root: /Users/kuroyami/TuboxLabProject/ellips/tmp/faiss
source_revision: f777f7d82d30a444febaa29654296738d85b3f7a
oracle: installed faiss-cpu 1.16.0, CPU calls only; not a build of source_revision
gpu_status: CUDA/HIP NOT EXECUTED; no FAISS GPU execution or compilation
claims:
  - claim: "Q01 Quantizer exposes fp32 n*d input, n*code_size byte output and decode; PQ/SQ readiness belongs to index wrappers, while AdditiveQuantizer carries its own is_trained flag."
    evidence_level: E2
    evidence: "faiss/impl/Quantizer.h:15; faiss/impl/AdditiveQuantizer.h:41; faiss/IndexPQ.cpp:40; faiss/IndexScalarQuantizer.cpp:35"
  - claim: "Q02 PQ requires M>0, d divisible by M and nbits<=24; ksub=2^nbits, dsub=d/M, code_size=ceil(M*nbits/8), centroids have layout (M,ksub,dsub)."
    evidence_level: E2
    evidence: "faiss/impl/ProductQuantizer.cpp:65; faiss/impl/ProductQuantizer.h:54"
  - claim: "Q03 PQ trains L2 k-means per slice or one shared dictionary; hot-start/hypercube/PCA-hypercube initialize centroids. Clustering defaults include niter25,nredo1,seed1234,min39/max256 points per centroid, optional spherical centroids and finite-input validation."
    evidence_level: E2
    evidence: "faiss/impl/ProductQuantizer.h:24; faiss/impl/ProductQuantizer.cpp:134; faiss/Clustering.h:24; faiss/Clustering.cpp:109; faiss/Clustering.cpp:147"
  - claim: "Q04 Generic PQ codes concatenate subquantizer indices from low bits upward; 8-bit uses one byte per index and 16-bit uses native uint16 words. Decode concatenates chosen centroids."
    evidence_level: E2
    evidence: "faiss/impl/ProductQuantizer-inl.h:23; faiss/impl/ProductQuantizer-inl.h:53; faiss/impl/ProductQuantizer-inl.h:63; faiss/impl/ProductQuantizer.cpp:325"
  - claim: "Q05 PQ ADC builds M*ksub squared-L2 or inner-product tables; IndexPQ scans all stored codes in its ordinary PQ mode, while SDC quantizes queries too and requires 8-bit codes plus an initialized centroid-pair table."
    evidence_level: E2
    evidence: "faiss/impl/ProductQuantizer.h:113; faiss/impl/ProductQuantizer.cpp:508; faiss/IndexPQ.cpp:114; faiss/IndexPQ.cpp:145; faiss/impl/ProductQuantizer.cpp:901"
  - claim: "Q06 Transposed PQ caches have layout (dsub,M,ksub) plus centroid norms; direct edits require sync or clearing. Cached assignment uses a different distance formula, with the ARM_NEON nearest-transposed path delegating to scalar norm expansion."
    evidence_level: E2
    evidence: "faiss/impl/ProductQuantizer.h:58; faiss/impl/ProductQuantizer.h:180; faiss/impl/ProductQuantizer.cpp:280; faiss/utils/distances_simd.cpp:74; faiss/utils/simd_impl/distances_aarch64.cpp:97"
  - claim: "Q07 OPQ is a LinearTransform intended to align dimensions to PQ by minimizing reconstruction error; training alternates projection, PQ train/encode/decode and an SVD rotation update, with seed1234 QR initialization and a default 8-bit PQ."
    evidence_level: E2
    evidence: "faiss/VectorTransform.h:250; faiss/VectorTransform.cpp:1314; faiss/VectorTransform.cpp:1327; faiss/VectorTransform.cpp:1353; faiss/VectorTransform.cpp:1409; faiss/VectorTransform.cpp:1446"
  - claim: "Q08 OPQ exposes outer/PQ iterations and max_train_points; it can borrow a training PQ and change output dimension. Reverse linear transforms require is_orthonormal and apply the transpose; the transform API documents that reversal may be approximate."
    evidence_level: E2
    evidence: "faiss/VectorTransform.h:58; faiss/VectorTransform.h:92; faiss/VectorTransform.h:259; faiss/VectorTransform.cpp:324; faiss/VectorTransform.cpp:1252"
  - claim: "Q09 Conventional SQ4/SQ6/SQ8 stores a shared or per-dimension min/range, clips normalized components to [0,1], encodes floor((2^b-1)*t), and reconstructs min+range*(code+0.5)/(2^b-1). Range statistics include expanded minmax, mean/std, quantiles and reconstruction-error optimization."
    evidence_level: E2
    evidence: "faiss/impl/ScalarQuantizer.h:66; faiss/impl/scalar_quantizer/training.cpp:331; faiss/impl/scalar_quantizer/training.cpp:342; faiss/impl/scalar_quantizer/quantizers.h:118; faiss/impl/scalar_quantizer/codecs.h:28; faiss/impl/scalar_quantizer/codecs.h:47; faiss/impl/scalar_quantizer/codecs.h:66"
  - claim: "Q10 SQ also includes fp16/bf16, unsigned/signed direct bytes, centroid-only zero-bit, EDEN and TurboQuant modes. Direct/fp16/bf16 need no training; EDEN/TQMSE populate Lloyd-Max tables; full TurboQuant adds QJL bits and per-code factors."
    evidence_level: E2
    evidence: "faiss/impl/ScalarQuantizer.h:27; faiss/impl/ScalarQuantizer.cpp:554; faiss/impl/ScalarQuantizer.cpp:619; faiss/impl/ScalarQuantizer.cpp:633; faiss/impl/scalar_quantizer/quantizers.h:312; faiss/impl/scalar_quantizer/quantizers.h:349"
  - claim: "Q11 Additive quantizers sum M full-dimensional codewords rather than concatenate PQ slices; variable nbits, cumulative codebook offsets and optional norm bits determine compact code_size. Packing appends the encoded squared reconstruction norm after codeword indices."
    evidence_level: E2
    evidence: "faiss/impl/AdditiveQuantizer.h:22; faiss/impl/AdditiveQuantizer.cpp:64; faiss/impl/AdditiveQuantizer.cpp:275; faiss/impl/AdditiveQuantizer.cpp:317"
  - claim: "Q12 Additive search can decompress, omit norms, compute norms with centroid cross products, or store float/uniform/nonuniform/AQ-compressed norms; LUT scoring adds query norm for L2 and code norm minus twice the accumulated dot products."
    evidence_level: E2
    evidence: "faiss/impl/AdditiveQuantizer.h:70; faiss/impl/AdditiveQuantizer.cpp:548; faiss/impl/AdditiveQuantizer.cpp:593; faiss/IndexAdditiveQuantizer.cpp:87"
  - claim: "Q13 RQ trains successive residual codebooks with regular/progressive-dimensional clustering, extends and caps beams, optionally refines codebooks, then trains norms and derived tables. Defaults are progressive dimensions, beam size 5 and EXACT_TOPK; encoding can use residual vectors or LUTs with bounded memory pools."
    evidence_level: E2
    evidence: "faiss/impl/ResidualQuantizer.h:34; faiss/impl/ResidualQuantizer.h:57; faiss/impl/ResidualQuantizer.cpp:131; faiss/impl/ResidualQuantizer.cpp:202; faiss/impl/ResidualQuantizer.cpp:265; faiss/impl/ResidualQuantizer.cpp:432"
  - claim: "Q14 LSQ alternates regularized least-squares codebook updates, temperature-controlled perturbations and iterative conditional mode; encoding starts seeded random codes and performs local search in chunks. Defaults include seed 0x12345, lambda 0.01 and double codebook updates."
    evidence_level: E2
    evidence: "faiss/impl/LocalSearchQuantizer.h:48; faiss/impl/LocalSearchQuantizer.cpp:188; faiss/impl/LocalSearchQuantizer.cpp:217; faiss/impl/LocalSearchQuantizer.cpp:291; faiss/impl/LocalSearchQuantizer.cpp:334; faiss/impl/LocalSearchQuantizer.cpp:480"
  - claim: "Q15 ProductAdditiveQuantizer splits the vector into subspaces and trains independent additive codecs; constructor inputs are cloned and the owned subquantizers are deleted in its destructor. IndexRQ/LSQ/PRQ/PLSQ embed the appropriate codec and share IndexAdditiveQuantizer scan/standalone-codec methods."
    evidence_level: E2
    evidence: "faiss/impl/ProductAdditiveQuantizer.h:23; faiss/impl/ProductAdditiveQuantizer.cpp:71; faiss/impl/ProductAdditiveQuantizer.cpp:78; faiss/impl/ProductAdditiveQuantizer.cpp:88; faiss/IndexAdditiveQuantizer.h:24; faiss/IndexAdditiveQuantizer.cpp:306"
  - claim: "Q16 IVFPQ and IVFAQ train/encode residuals by default and restore coarse centroids when decoding; residual L2 tables may precompute centroid-only terms, whereas IP scoring uses query-codeword tables plus the coarse-centroid dot product."
    evidence_level: E2
    evidence: "faiss/IndexIVF.cpp:1563; faiss/IndexIVFPQ.cpp:64; faiss/IndexIVFPQ.cpp:178; faiss/IndexIVFPQ.cpp:223; faiss/IndexIVFPQ.cpp:377; faiss/impl/pq_code_distance/IVFPQ_QueryTables.cpp:110; faiss/IndexIVFAdditiveQuantizer.cpp:34"
  - claim: "Q17 PQ/AQ fastscan uses 4-bit codes, bbs multiples of32, even-rounded M2 and padded block storage; code packing rearranges low/high nibbles across 32-vector groups for register LUT lookup and uint16 SIMD accumulation. IVF fastscan stores these blocks in inverted lists."
    evidence_level: E2
    evidence: "faiss/IndexFastScan.cpp:32; faiss/IndexFastScan.cpp:78; faiss/impl/fast_scan/fast_scan.cpp:89; faiss/impl/fast_scan/kernels_neon.h:51; faiss/IndexIVFPQFastScan.cpp:99"
  - claim: "Q18 Fastscan rounds float LUTs to uint8, stores probe biases as uint16, chooses scale for entry and sum budgets with half-unit rounding headroom, and converts selected scores back with b+sum/a. These rounded scores can differ from float ADC."
    evidence_level: E2
    evidence: "faiss/utils/quantize_lut.h:17; faiss/utils/quantize_lut.cpp:55; faiss/utils/quantize_lut.cpp:63; faiss/IndexFastScan.cpp:229; faiss/impl/fast_scan/simd_result_handlers.h:558"
  - claim: "Q19 AQ fastscan requires ST_LUT_nonorm for IP or a 2x4-bit norm codec for L2; L2 adds two norm-table columns and can rescale them. The IVF base prefers non-residual encoding for performance, but IVF AQ fastscan enables residuals."
    evidence_level: E2
    evidence: "faiss/IndexAdditiveQuantizerFastScan.cpp:34; faiss/IndexAdditiveQuantizerFastScan.cpp:154; faiss/IndexIVFFastScan.cpp:50; faiss/IndexIVFAdditiveQuantizerFastScan.cpp:45"
  - claim: "Q20 SQ fastscan uses native 4-bit codes or scanning of the high 4 bits plus retained low bits and shortlist reranking for 6/8-bit/direct types. IVF SQ fastscan keeps low bits in owned parallel lists and explicitly falls back to SQ scanners for other types."
    evidence_level: E2
    evidence: "faiss/IndexSQFastScan.h:19; faiss/IndexSQFastScan.cpp:70; faiss/IndexSQFastScan.cpp:153; faiss/IndexIVFSQFastScan.h:22"
  - claim: "Q21 Standalone code bytes require their trained codec; IVF standalone codes prefix a little-endian coarse-list number, whereas inverted-list entries carry the fine code with the list implicit. IndexFlatCodes owns copied codes and reconstructs through sa_decode."
    evidence_level: E2
    evidence: "faiss/IndexIVF.cpp:251; faiss/IndexIVF.cpp:1244; faiss/IndexIVFPQ.cpp:192; faiss/IndexFlatCodes.cpp:28; faiss/IndexFlatCodes.cpp:38; faiss/IndexFlatCodes.cpp:83"
  - claim: "Q22 Model IO writes PQ dimensions/bitwidth/centroids, SQ type/range/trained state, AQ codebooks/norm state, RQ train-type/beam and many LSQ controls. OPQ is serialized as a generic LinearTransform; PQ training parameters and transposed/SDC caches are not in its codec serialization."
    evidence_level: E2
    evidence: "faiss/impl/index_write.cpp:144; faiss/impl/index_write.cpp:186; faiss/impl/index_write.cpp:193; faiss/impl/index_write.cpp:215; faiss/impl/index_write.cpp:221; faiss/impl/index_write.cpp:265; faiss/impl/index_read.cpp:338"
  - claim: "Q23 Readers validate PQ dimensions/bitwidth/centroid lengths and allocation limits, AQ codebook dimensions/code-size and RQ beam limits, and SQ qtype/trained lengths. RQ lookup tables can be rebuilt or skipped by IO flag; fastscan IO includes packed codes, bbs/M2 and implementation controls."
    evidence_level: E2
    evidence: "faiss/impl/index_read.cpp:736; faiss/impl/index_read.cpp:799; faiss/impl/index_read.cpp:855; faiss/impl/index_read.cpp:925; faiss/impl/index_read.cpp:937; faiss/impl/index_read.cpp:1052; faiss/impl/index_read.cpp:1151; faiss/impl/index_write.cpp:1030"
  - claim: "Q24 API errors are layer-specific: PQ checks positive k/readiness and PQ parameter type but rejects selectors; SQ validates L2/IP and supports a selector; additive search rejects per-call parameters. Fastscan debug modes2/3/4 need borrowed orig_codes and reject selectors."
    evidence_level: E2
    evidence: "faiss/IndexPQ.cpp:101; faiss/IndexScalarQuantizer.cpp:58; faiss/IndexAdditiveQuantizer.cpp:238; faiss/IndexFastScan.cpp:318"
  - claim: "Q25 DistanceComputer/query state is per-thread; SQ makes a scanner per OpenMP worker. PQ assignment-index encoding mutates its borrowed index, OPQ can mutate its borrowed training PQ, LSQ owns its encoder factory but touches a global timer map even during const encoding; these are not generic concurrent-call guarantees."
    evidence_level: E2
    evidence: "faiss/impl/DistanceComputer.h:18; faiss/IndexScalarQuantizer.cpp:65; faiss/impl/ProductQuantizer.h:97; faiss/VectorTransform.cpp:1353; faiss/impl/LocalSearchQuantizer.cpp:150; faiss/impl/LocalSearchQuantizer.cpp:166; faiss/impl/LocalSearchQuantizer.cpp:298; faiss/impl/LocalSearchQuantizer.cpp:813"
  - claim: "Q26 Installed CPU oracle executes 81 independent assertion groups: 80 pass and 1 retained 16-bit transposed-PQ assignment mismatch; the complete run exits 1. Fixed-codebook PQ/SQ/RQ, orthogonal transform application, all-label PQ/fastscan L2/IP scores with derived bounds, IO and five error paths are covered."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f3-quantizers/known-codebooks-command.json; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f3-quantizers/known-codebooks.txt"
  - claim: "Q27 The numerical probe changes 82/186 PQ code bytes after transposed-cache sync for 31 prescribed nearest vectors at 16 bits; direct assignment and reconstruction pass against authored integer centroids."
    evidence_level: E0
    evidence: "/Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f3-quantizers/known-codebooks-attempt1.txt; /Users/kuroyami/TuboxLabProject/ellips/.agentic/logs/f3-quantizers/known-codebooks.txt"
---

FAISS separates trained compression models, byte-code storage, query scoring and vector transforms.
PQ concatenates independent slices; RQ/LSQ sum codewords; SQ quantizes individual components.
OPQ changes the coordinate system to reduce subsequent PQ reconstruction error.
Float ADC evaluates decoded vectors; IVF pruning, symmetric coding, compressed norms and fastscan add distinct approximation choices.
Source evidence is E2 at the revision above; it does not establish general runtime correctness or performance.
CPU evidence is narrowly scoped: 80/81 assertion groups pass, with a retained high-scale cached-PQ assignment failure.
Training quality, LSQ optimization, recall, concurrency and GPU execution were not tested.
CUDA/HIP NOT EXECUTED; no FAISS GPU API, GPU build or Metal oracle was used.
The report awaits independent audit and assigns no parity gate or capability disposition.

All `faiss/...:line` citations resolve beneath `source_root`. E0 is captured execution; E1 is compile/link only (none here); E2 is static source; E3 is inference. The installed oracle reports ARM_NEON/MAC_METAL compile options, but every invoked API here is CPU-only. The report makes no claim that that wheel matches the checked-out revision.

The data flow is `training fp32 -> codebook/range/transform -> encode bytes -> code storage -> query tables/scanner -> scores`, with decode/reconstruct returning the represented vector. The shared Quantizer interface leaves memory allocation and readiness to concrete layers (Q01). Standalone bytes carry indices and optional norm metadata; they do not include centroid tables or metric/transform configuration (Q21). Model serialization is a separate layer (Q22).

| Family | Represented vector and storage | Training/control boundary | Query work and design reason |
|---|---|---|---|
| PQ | Concatenate `c[m,code[m]]`; `ceil(M*b/8)` bytes; `d*2^b` fp32 centroid entries | Separate slice k-means or shared dictionary; borrowed assignment index changes assignment cost | Build `M*2^b` LUT and sum selected entries; independence removes cross terms (Q02–Q05) |
| OPQ + PQ | Apply `A*x`; store PQ bytes and retain `A` separately | Alternate PQ fitting with SVD rotation; default `50/40/4` outer/first/subsequent iteration controls | Coordinate alignment minimizes PQ distortion without enlarging the code itself (Q07–Q08) |
| SQ4/6/8 | Component code; `ceil(d*b/8)` bytes; shared 2 or per-component 2d range values | Statistical range fit, independent of k-means; constant ranges encode 0 | Decode/scalar distance with SIMD dispatch; clipping trades representable range for granularity (Q09) |
| RQ | Sum selected full-dimensional codewords; mixed-width bits plus optional norm | Residual-stage clustering and capped beam; progressive dimensions are default | Decode or dot-product LUT; memory/beam controls bound additive search cost (Q11–Q13) |
| LSQ | Sum `M` codewords from uniform-size `K` books | Regularized least squares plus perturbation/ICM; seeded local-search encoding | Unary/binary LUTs reuse the expanded reconstruction objective (Q14) |
| Product RQ/LSQ | Concatenate independent additive subspace reconstructions | Clone and train owned subcodecs; aggregate compact code and norm | Reintroduces subspace independence around additive models (Q15) |
| PQ/AQ fastscan | Nibbles rearranged into `bbs` blocks; `M2` even; `ntotal2` padded | Fine-codec training plus packing; AQ L2 trains an extra norm codec | Sixteen-entry register LUTs serve 32 codes at a time, replacing gathered float tables (Q17–Q19) |
| SQ fastscan | Native 4-bit or split high/low component codes | Shortlist from high 4 bits then retained-precision rerank; ratio defaults to 2 | Reuses nibble kernels; shortlist size is another recall control (Q20) |

PQ encodes with nearest L2 centroids even when IndexPQ performs maximum inner-product search; its header explicitly documents the L2 bias (Q03). Ordinary L2 ADC computes `sum_m ||q_m-c[m,z_m]||²`; IP computes `sum_m q_m·c[m,z_m]`. These identities are exact mathematical distances to the represented vector, subject to floating arithmetic, and do not imply distance preservation to the original input (Q05). SDC additionally replaces the query by its PQ reconstruction. Polysemous modes train centroid permutations for Hamming filtering before ADC; Hamming-only modes use a different score altogether (`faiss/IndexPQ.cpp:59,128,175`). These mode contracts matter independently of code size.

Training controls change cost, model quality and reproducibility. PQ's clustering parameter object governs iterations/restarts, centroid normalization, input checks and sampling; fewer points than centroids throws while fewer than 39 per centroid warns (Q03). Hypercube initialization falls back to default when `dsub<nbits` (`faiss/impl/ProductQuantizer.cpp:138`). Without a shared assignment index, sufficiently many PQ slices can train in an OpenMP region with worker exceptions collected/rethrown; with a shared index the slices run serially (`faiss/impl/ProductQuantizer.cpp:195`). A fixed seed does not establish cross-BLAS bit reproducibility: OPQ's source explicitly notes QR/SVD threading concerns (`faiss/VectorTransform.cpp:1257`). No optimization-quality or reproducibility E0 is claimed.

OPQ trains on mean-centered scratch data, but its transform is constructed without bias and stores the learned rotation rather than that training mean (`faiss/VectorTransform.cpp:1241,1284`). It may zero-pad inputs or reduce output dimension. A square orthogonal transform preserves L2/IP by algebra; a dimension-reducing transpose recovers only the represented projection (E3, Q08). Conventional PQ and min/range SQ process supplied coordinates without an implicit cosine-normalization step. Explicit NormalizationTransform is separate (`faiss/VectorTransform.cpp:1485`). TurboQuant's component-scale/table assumptions are distinct SQ modes, not a general promise that codecs normalize arbitrary input (Q10).

The conventional SQ reconstruction convention uses `(code+0.5)/(2^b-1)`, so maximum input reconstructs half a step above the maximum fitted value; it is not an endpoint-preserving `code/(2^b-1)` quantizer (Q09). Packed SQ4 places the first component in the low nibble; SQ6 packs four components into three bytes; SQ8 uses one byte per component. Encoding clears destination bytes before OR-based packing (`faiss/impl/ScalarQuantizer.cpp:692`). Direct signed SQ stores the offset value `x+128`, with the integer-domain input expectation stated in the enum; direct codecs cast values instead of fitting/clipping a statistical range (Q10). Zero-bit SQ encodes nothing and decodes zeros; in IVF this leaves the coarse centroid as the reconstruction (`faiss/impl/ScalarQuantizer.cpp:687,700`). EDEN/TurboQuant's populated centroid/boundary/factor state and special dispatch remain static-only observations.

Additive L2 scoring needs cross terms because `||sum_m c_m||²` is not `sum_m ||c_m||²`. Norm-from-LUT stores individual centroid norms and previous-book dot products and computes the pair terms in `O(M²)`; stored float/compressed norms avoid that scan-time work (Q12). Packing computes squared norms from reconstructed codewords, adding supplied coarse centroids if needed (Q11). For IP no norm is needed. The header describes norm omission as suitable for IP or normalized vectors; the mathematical condition for identical L2 ranking is a constant represented-vector norm. Normalizing original inputs alone does not prove that lossy reconstructions have equal norms (E3). Quantized norm storage adds an independent score error to reconstruction error.

RQ's `EXACT_TOPK` default describes candidate selection within each beam expansion. The beam is still capped at 5 by default, so it does not establish globally optimal selection over all codeword combinations (E3, Q13). `Train_top_beam` explicitly trades accuracy for speed by training from the first beam residual; optional refinement resolves codebook coefficients against existing codes, with a minimum training-size precondition (`faiss/impl/ResidualQuantizer.h:48; faiss/impl/ResidualQuantizer.cpp:297`). `max_mem_distances` defaults to 5 GiB; encoding estimates memory per point, batches accordingly and uses local residual/LUT memory pools (Q13). LUT encoding depends on precomputed centroid/cross-product tables; direct codebook mutation therefore requires rebuilding dependent tables (`faiss/impl/AdditiveQuantizer.cpp:157`).

LSQ's comments derive `L=||X-BC||²`; its regularized implementation uses `(BᵀB+lambda I)⁻¹BᵀX`, with double updates enabled by default. ICM fixes other subcodes and searches one codeword at a time, reusing `-2q·c` unary and centroid-dot-product binary terms (Q14). Random initialization, code perturbations and finite ILS/ICM iterations make local optimization explicit. The configurable encoder factory is owned and can provide a different encoder; the default creates one CPU ICM encoder per invocation (`faiss/impl/LocalSearchQuantizer.cpp:506`). No LSQ execution is claimed.

IVF first trains the coarse quantizer, samples encoder training data, assigns lists and trains the fine codec on residuals or raw vectors (Q16). Residual PQ decode returns `coarse+PQ(code)`. L2 precomputation separates `||q-coarse||²`, `||fine||²+2 coarse·fine`, and `-2 q·fine`; the source explains the `nlist*M*ksub` memory cost and benefits for long lists (Q16). Residual IP adds `q·coarse` to the fine-code LUT. Standalone IVF bytes prefix `ceil(log256(nlist))` coarse-ID bytes, with zero prefix bytes for one list, then the fine payload (Q21). Probe count/list selection remains a separate approximation layer from fine-code scoring.

Fastscan has two layouts: ordinary compact per-vector codes at codec boundaries and packed SIMD blocks at scan/storage boundaries. Packing permutes code lanes by endianness and shares a byte between corresponding lanes in the two 16-vector halves; `CodePackerPQ4` performs single-vector pack/unpack for reconstruction and compaction (`faiss/impl/fast_scan/fast_scan.cpp:81,244`). Padding is excluded by logical `ntotal`, not by assuming its codes are meaningful. PQ conversion copies the quantizer and packed codes but borrows `orig_codes` for debug modes (`faiss/IndexPQFastScan.cpp:32`). AQ conversion additionally borrows the originating codec pointer (`faiss/IndexAdditiveQuantizerFastScan.cpp:73`). The origin must remain alive and stable whenever those borrowed paths are used.

For one non-residual PQ query, define column minima `b_m`, spans `s_m`, and a scale `a`. Fastscan rounds `a*(LUT[m,j]-b_m)` and returns `sum(round(...))/a+sum(b_m)` (Q18). Entry budget bounds the maximum span by 255; accumulator budget bounds the sum by 65535 with half-unit headroom per rounded term. The mathematical rounding error is at most `M/(2a)` before floating evaluation, with additional rounded bias/norm terms where applicable (E3 derived bound). This is a score bound, not an arbitrary recall threshold or permission to compare original vectors with rounded ADC as exact truth. Implementation defaults select blocked query loops or heap/reservoir handlers, while IVF adds per-probe LUTs/biases (`faiss/IndexFastScan.cpp:307; faiss/IndexIVFFastScan.cpp:290`). No speed measurement is claimed.

Model IO preserves representation data selectively (Q22–Q23). PQ derives sizes after reading and restores centroids, leaving training controls and temporary distance caches at defaults. SQ restores qtype/range/trained values and derives bit sizes. AQ restores norm lookup state; RQ tables are rebuilt unless skipped, while LSQ retains its serialized training/encoding controls. OPQ reloads as LinearTransform, so its fitting-specific fields/type are not retained even though the stored transform can still be applied. Fastscan IO records packed storage and scan configuration. Deserialization checks are concrete guards; they are not proof that arbitrary corrupt raw code buffers or every corrupted model are rejected. No corrupt-input IO probe was run.

Readiness and error checks differ across layers (Q24). Low-level codecs accept pointer/count contracts without span-length checks; Python wrappers reshape/convert fp32 inputs and allocate code arrays (`faiss/python/class_wrappers.py:385`). PQ/SQ index search and FlatCodes add protect their trained-state boundary, but direct low-level field edits can violate derived-size/cache invariants. SQ constructs one scanner per OpenMP thread. ProductQuantizer's borrowed assignment-index path resets/populates that index; OPQ mutates supplied PQ fitting controls and changes it to hot-start (`faiss/impl/ProductQuantizer.cpp:385; faiss/VectorTransform.cpp:1460`). Const LSQ encoding resets/writes a global timer map, and ordinary PQ search updates global statistics (Q25; `faiss/IndexPQ.cpp:125`). Independent query buffers do not establish thread safety for these shared mutable paths.

The CPU evidence uses seed 20261112, one OpenMP thread, `PYTHONDONTWRITEBYTECODE=1` and the exact command/environment captured in `known-codebooks-command.json` (Q26). Authored codebooks provide known nearest labels for PQ widths 1/3/4/8/10/16; independent integer packing and codeword gathering provide expected bytes/reconstructions. SQ extrema, clipped bins and midpoint reconstruction are independently computed, including odd dimension 5 and a constant component. An axis-separated three-book RQ checks all 64 combinations, float-norm packing and exhaustive 64-beam encoding in residual/LUT modes. The OPQ fixture supplies a signed permutation and checks application/inversion against matrix algebra; it does not train OPQ.

Known 4-bit PQ and PQFastScan fixtures check every label and score in full 37-result L2/IP searches, accepting tie permutations by complete-ID membership and per-label scores. Fastscan bounds combine `M/(2a)` with float rounding bounds `gamma_n=nu/(1-nu)`, `u=2^-24`; ordinary PQ scores are integer-exact in this fixture. IO reloads are checked against independent decoded vectors before replaying every output ID/score. Five expected errors cover PQ divisibility/M/bitwidth and fastscan bitwidth/block-size. These are bounded codec fixtures, not recall, optimization-quality, concurrency or whole-index certificates.

The retained failure is `pq16:transposed-assignment`:82/186 code bytes differ after cache sync for 31 vectors with centers `2*j-65536` and a 0.25 first-coordinate offset. The independently known nearest label remains `j`, since centroid spacing is 2. Direct packing/reconstruction and LUT error checks pass. The first aborting attempt is preserved in `known-codebooks-attempt1.txt` with its original script; a second run retains every assertion, aggregates the failure and executes the remaining fixtures. It reports 81 groups, 80 passing, 1 failing and exit 1. No third rerun, tolerance increase, source fix or repository-test modification occurred. Norm expansion subtracts large nearby fp32 quantities in the reviewed source; cancellation is the E3 numerical explanation, not a claim to have traced this wheel's instructions (Q06–Q27).

Only the assigned report and owned build/log/append-only heartbeat artifacts were written. FAISS/elips production source and tests are unchanged. The independent fixtures are authored math/NumPy probes, with no literal FAISS implementation adaptation. FAISS source remains attributed through its cited files and MIT license; subsequent implementation reuse must retain that attribution. This Phase2 source map and its retained CPU failure are ready for independent report audit, not self-verification or a Phase3/4 gate.
