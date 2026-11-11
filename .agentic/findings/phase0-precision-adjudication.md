---
agent: p0-precision-adjudicator
phase: 0
status: needs-verify
verdict: WRONG-TEST
claims:
  - claim: The elips L2 matrix shader uses an unqualified float square root, and offline compilation supplies no precise math override.
    evidence_level: E2
    evidence: src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal:63; src/gpu_engine/backends/metal/CMakeLists.txt:36; MetalBackend.mm:122,208
  - claim: Actual default compilation selects fast math and emits air.fast_sqrt.f32 for the elips L2 matrix path.
    evidence_level: E1
    evidence: logs/p0-precision-adjudicator/default-shader-ir.txt; default-shader-macros.txt; build/p0-precision-adjudicator/elips_distance_kernels.ll:186,200,214,227
  - claim: Apple MSL 4.1 specifies fast square root as x times rsqrt(x), with rsqrt error at most two ULP and correctly handled special cases.
    evidence_level: E2
    evidence: official Apple MSL 4.1 section8.4 Table8.2 pages370-372; logs/p0-precision-adjudicator/msl-spec.txt:17548,17631,17640
  - claim: The current integer/Pythagorean probe has exact squared-distance accumulation, but its zero-tolerance Metal L2 assertion assumes a stronger sqrt guarantee than default fast math provides.
    evidence_level: E2
    evidence: logs/p0-metal-verifier/numpy_bf_probe.py:6,13,16,21,38-51; MSL section8.4 Table8.2
  - claim: For this probe's finite exact squared sums, a conservative normal FP32 true-L2 relative bound is beta=6u+8u² with u=2^-24; true zero retains an exact zero assertion.
    evidence_level: E2
    evidence: mathematical derivation below; Apple MSL section8.2 and section8.4 Table8.2; logs/p0-precision-adjudicator/derived-bound.json
  - claim: This bound cannot justify different true-distance optimum IDs in the current dataset, whose distinct true distances are separated by at least one.
    evidence_level: E2
    evidence: derivation below; derived-bound.json; original probe integer line-vector construction
---

Summary:
- E2 verdict **WRONG-TEST**, scoped to the zero-tolerance Metal true-L2 assertion.
- E1 actual shader IR calls `air.fast_sqrt.f32`; default macros select fast math.
- E2 official Apple specification does not promise correctly rounded fast sqrt.
- E2 exact squared sums and exact representable roots do not remove rsqrt error.
- E2 derived bound: `abs(D - truth) <= (6u + 8u²) * truth`, `u=2^-24`.
- E2 scope: the probe's finite integer line vectors, positive normal reciprocal and exact sums.
- E2 true-zero, IP, padding, ID optimality and existing metamorphic checks must remain exact.
- E2 this verdict does **not** approve a generic arbitrary-float L2 tolerance.
- E0 original failing probe is preserved; this reviewer did not rerun or alter it.
- No production source or test was edited; CUDA/HIP NOT EXECUTED.

## Traced execution and authoritative contract

E2 `bf_knn` calls the backend distance matrix at `src/gpu_engine/BruteForceKnn.cpp:64`.
E2 `MetalBackend.mm:208` selects `elips_l2_matrix`; `:122` loads the precompiled library.
The matrix source computes squared differences at shader `:54-57` and writes unqualified
`sqrt(acc)` at `:63-66`. The separate IVF row-distance function also calls `sqrt` at `:207`,
but this probe's traced path is the matrix kernel.

E2 offline shader command at `src/gpu_engine/backends/metal/CMakeLists.txt:36` is
`xcrun -sdk macosx metal -c ... -o ...`, without a precise math option.
The host Objective-C++ fast-math flag at that CMake file `:18` is separate from the shader
command; the shader compiler's own default is decisive here.

E0 installed compiler help is captured in `logs/p0-precision-adjudicator/compiler-help.txt`.
It explicitly documents defaults `-fmetal-math-fp32-functions=fast` and
`-fmetal-math-mode=fast`.
E1 compiling the actual unchanged shader to AIR LLVM text captures `__FAST_MATH__=1`,
`__METAL_MATH_FP32_FUNCTIONS_FAST__=1` and actual calls to `air.fast_sqrt.f32`.
The emitted matrix IR retains float subtract/multiply/add on differences at `:165-176`.

E2 authoritative reference: Apple **Metal Shading Language Specification 4.1**, dated
2026-06-04, downloaded from:
https://developer.apple.com/metal/Metal-Shading-Language-Specification.pdf

The retained PDF is 14,564,497 bytes, SHA256
`41538b30d2f1140a5b2a0c84ce0a9f7b67bf0c707e224cfea0bfe5a44aa26cf5`.
Download and text-conversion commands are retained in `spec-provenance.json`.
Relevant locations in the retained `msl-spec.txt`:

- E2 `:595-656`, section1.6.3, pages15-16: defaults fast; no-fast-math selects precise/safe.
- E2 `:17455-17457`, section8.2, page368: round ties to even **or** round toward zero may be supported.
- E2 `:17548-17562`, section8.4/Table8.2, page370: fast math is default; multiplication correctly rounded.
- E2 `:17631` and `:17640`, Table8.2, page372: `rsqrt <= 2 ulp`; sqrt is `x * rsqrt(x)` with specials correct.
- E2 `:17754-17765`, page375: fast reassociation caveat and formal ULP definition.

## Bound derivation, independent of observed discrepancies

E2 premises specific to the unchanged probe:

Coordinates are integer multiples of direction `(1)` for d=1 or a direction with only
entries4 and3 otherwise. Vector/query scalar coefficients lie in[-17,17]. Their difference
`t` is an integer in[-34,34]. Exact squared sums are `S=t²` or `S=25t²`, hence
`0 <= S <= 28900`, and true distances `y=sqrt(S)` are exactly representable integers
`abs(t)` or `5abs(t)`, at most170. All float differences, squares and partial sums are
integers below2^24; emitted subtract/multiply/add operations and their contractions or
sum reassociations remain exact on this family. Zero tile padding is exact as well.

For `S>0`, define `a=1/sqrt(S)`. Both a and all products here are ordinary finite normal
FP32-range values, with `1/170 <= a <= 1`. No subnormal, overflow or underflow premise is
being assumed for arbitrary inputs. Let `u=2^-24`.

Using the specification's nearest-distinct-float ULP definition, for positive normal a:
`ulp(a) <= 2u*a`. The specified reciprocal-square-root error therefore gives

`abs(r-a) <= 2*ulp(a) <= 4u*a`, where `r=fast::rsqrt(S)`.

Multiplication is correctly rounded. To cover **both** MSL-permitted rounding modes,
use the conservative normal-product bound
`abs(fl(z)-z) <= 2u*abs(z)`; ties-to-even alone would permit the smaller u bound.
Since `z=S*r` and `S*a=y`,

`abs(z-y) <= 4u*y` and `abs(z) <= (1+4u)*y`.

Combining only these independently specified errors yields

`abs(fl(S*r)-y) <= 4u*y + 2u*(1+4u)*y = (6u+8u²)*y`.

Thus **beta = 6u+8u² = 12582913/35184372088832**, approximately
**3.576278970740532e-7**, derived from the contract rather than measured GPU errors.
For `S=0`, the specified correct special-case behavior requires true zero directly;
do not apply a positive absolute floor or epsilon to a zero-distance assertion.

E2 The bound is not a generic dimensional accumulation bound: this family has exact
accumulation by construction, so its accumulation error is zero. For arbitrary floating
coordinates, high magnitudes/dimensions, nonfinite values or denormals, new accumulation,
reassociation, exceptional-input and selection analysis is required. Section8.4 expressly
warns that fast reassociation can change generic results substantially. No generic bound
or NaN/Inf contract is approved here.

## Selection and test-change justification

E2 the original failing Metal L2 assertions at probe `:16` and `:21` demand exact array
identity to the mathematical integer roots. That is a **wrong precision model** for
`air.fast_sqrt.f32` under the explicit Apple fast-math contract. Exact input and exact
mathematical-root representability are insufficient to make approximate sqrt exact.
The reported approximately one-ULP deviations therefore do not establish a backend bug.
This review does not certify the reported arrays or all labels: in each failing case the
first distance assertion stops execution before the subsequent per-ID assertions.

**Written correction justification, signed p0-precision-adjudicator, 2026-11-11 (E2):**
For only Metal true-L2 values produced by this exact finite integer family, replace the
wrong zero-error premise with the derived bound above. Keep independent float64 NumPy
truth, full ordered optimum distances, per-ID independent distances, all ID domain and
uniqueness assertions, exact true-distance optimum/tie membership, exact zero and padding,
IP exactness and existing metamorphic checks. Do not reuse beta as an arbitrary-float
policy, fit a tolerance to measured errors, or change any original file before the
orchestrator records and approves this separate-agent justification in decisions.md.

The current dataset has distinct true-distance levels separated by at least1; the
maximum per-value permitted error is `beta*170 < 0.000061` and twice that is below1.
Therefore error intervals for genuinely different distance levels cannot overlap.
Distance tolerance must **not** allow wrong true-optimum IDs or convert distinct distance
levels into ties. An explicit exact check that every strictly better true-distance ID is
included and every selected ID has true distance <= the kth true-distance cutoff is
appropriate alongside the numeric bound. True ties permit any valid distinct tied IDs.

E2 judgment: **WRONG-TEST**, only for the original Metal L2 exact-equality assumption.
Backend accuracy beyond this proven contract remains UNRESOLVED. ELIPS true-L2/negated-IP
versus FAISS squared-L2/raw-IP magnitude divergence is explicitly documented at
`include/elips/vector_engine/Metrics.hpp:16-24`; no raw FAISS magnitude parity is claimed.

## Reproduction and preservation

E1 exact compile commands and outputs: `default-shader-ir.txt`, `default-shader-macros.txt`.
The retained shader IR is an output artifact, not a production modification.

```sh
xcrun -sdk macosx metal -S -emit-llvm \
  src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal \
  -o .agentic/build/p0-precision-adjudicator/elips_distance_kernels.ll
xcrun -sdk macosx metal -dM -E \
  src/gpu_engine/backends/metal/shaders/elips_distance_kernels.metal
```

E0 no GPU execution or original-probe/assertion alteration was performed by this reviewer;
no gpu-lock was needed. Source/test preservation is captured separately. Universal error
bounds, arbitrary-float/NaN/Inf behavior and a corrected full probe execution are NOT
VERIFIED here. CUDA/HIP NOT EXECUTED; no CUDA/HIP compilation or semantics claim is made.
