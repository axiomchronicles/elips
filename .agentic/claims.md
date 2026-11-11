# Claim audits

Audit at least 20% of claims in each report, randomly selected with a logged seed. No author verifies their own implementation.

## Phase 0 orchestrator random sample, seed 2026111102

Selection retained at logs/orchestrator/claim-sample.json. Full independent replay is delegated to p0-verifier; orchestrator also checks these source/log/runtime claims.

| Report | Claim index / sample fraction | Result | Evidence |
|---|---|---|---|
| phase0-environment.md | 1 / 2 of 9 (22.2%) | E0 audited true: arm64 macOS27.2.1 AppleM4 physical memory17179869184 | logs/orchestrator/claim-audit-runtime.txt |
| phase0-environment.md | 8 / same sample | E0 audited recorded before/after digests agree, clean status re-executed; digest covers tracked regular files only | logs/orchestrator/claim-audit-source.txt |
| phase0-oracle.md | 5 / 1 of5 (20%) | E0 runtime package MAC_METAL and GPUcount1 confirmed; E2 oracle_smoke.py:10 invokes CPU IndexFlatL2/IP and no GPU clone/search | logs/orchestrator/claim-audit-runtime.txt; logs/p0-oracle/oracle_smoke.py:10 |

0 false sampled claims; accept scope-limited reports for independent verification, not a Phase0 gate. No online provenance authentication or source-to-wheel reproducibility inferred.

| phase0-build.md | 2 / 3of12 (25%), seed2026111102 | E0 independently parsed all3JUnit:256cases each,0failures/errors/skips | logs/orchestrator/build-claim-audit.json; verifier fullCPU replay |
| phase0-build.md | 5 / same sample | E0 checked Metal executable/lifecycle paths absent; no suite claimed | logs/orchestrator/build-claim-audit.json |
| phase0-build.md | 10 / same sample | E0 strict mypy reexecuted: exit1,5errors in3files/28checked | logs/orchestrator/build-mypy-audit.txt |

Build report sample0false; factual baseline accepted, phase gate blocked. An initial orchestrator audit resolved the venv interpreter symlink, accidentally invoking global Python without mypy. This invocation error is preserved in build-mypy-audit-invocation-error.txt and corrected by keeping the lexical venv path; it was never counted as a product or report failure.

## Final verifier report audit, seed2026111103

Sample2of9 (22.2%): claims1and5. E0 claim1 corroborated by independent recomputation of all4report hashes/counts, seeded indices and totals30claims/7samples (recon1/4, env2/9, oracle1/5, build3/12), exact report audit evidence read. E0 claim5 independently rebuilt the retained native probe then executed normal and MTL_DEBUG_LAYER=1/MTL_SHADER_VALIDATION=1 under exclusive gpu-lock: exit0 exact math assertions, completion status4/errornull. This does not verify elips Metal.

Evidence logs/orchestrator/verifier-claim-sample-recomputed.json, verifier-metal-rebuild.txt, verifier-metal-normal.txt, verifier-metal-debug.txt. Sample0false. Accept factual Phase0-verification report commit0579d89902ec488c9159ca293aea73c65cd31c36. All baseline author reports independently reviewed; no phase gate granted.

Verifier final report commit49f14a827cd8949e6648d2a473a5c568c46d61b4 adds independently signed E2 runner-environment review; original9claimed facts unchanged. Orchestrator inspected added paragraph, originalenv lines22-23 and correctedenv lines26-28. Review accepted; corresponding corrected Python execution captured by orchestrator, not falsely attributed to verifier.

Resumed Metal baseline report1dc6edce: seed2026111105 selected3/12claims (25%), indices3/8/12. E0 independently parsed all3PythonJUnit files263passed/0failed/1skipped, compared all523runtime files to source byte-for-byte and empty source diff; E2 cache CUDA/ROCM OFF confirmed scoped no compilation/execution claims. Evidence logs/orchestrator/toolchain-resume/metal-claim-sample.json and metal-claim-audit.json. Sample0false; accepted factual baseline, independent behavioral verifier still running.

Metal verifier finalreporta63e57ae: seed2026111106 selects3/11claims (27.3%), indices3/6/7. E1tinyshader compile/link commands and capturedexit0 inspected; corresponding installedcompiler/link compile independently reexecuted in toolchain-resume logs. E0 all6baselineJUnit per-test maps independently parsed/compared306/0/1 and263/0/1; root523file byte-comparison/diff corroborates same copiedsources. Evidence metal-verifier-sample.json, metal-verifier-claim-audit.json, metal-claim-audit.json.0false; accepted scope-limitedreport, zero-tolerance L2failure remainsUNRESOLVED until separateprecision adjudication.

Precision reviewer6298b7a8 audit: seed2026111107 sample2/6claims (33.3%), indices4/5. E2 originalprobe integer direction construction/source sqrt assumption inspected; Apple MSL spec source lines17455-57,17548-62,17631/40 support permitted rounding and fastsqrt contract. Independent exact rational recomputation beta=6u+8u²=12582913/35184372088832, beta*170<0.5 confirms scoped bound and nonoverlap; zero special case retained. No backend accuracy or genericfloatbound verified.0false; signed WRONG-TEST justification accepted, originalfailures preserved.

Full regression harness316ba179: seed2026111109 sampled2/10claims (20%),7/8. E0 standalone explicit transition inputs corroborate pass→fail/skip/removal andnewfailure rejection, newpass/fail→pass improvements; E0 exactdiagnostic parsing corroborated, E2 normalize/complete-result guard source207-219 inspected. These are administration policy checks, not indexgroundtruth/parity or fullrunner execution. Evidence full-harness-sample.json and full-harness-claim-audit.json.0false; await distinct reviewer and actualfullrun.

Boundedprobe836cb04b: seed2026111110sample2/7claims (28.6%),5/6. E2 source14-43 checked exactzero/IP/CPU-L2, exacttrue-IDcutoff/domain/unique/strictbetter checks and independentNumPyfloat64 at27; no elipsoutputusedastruth. SupplementalE0 originalscript/failureloghashes rechecked matchretainedrecords. Evidence bounded-probe-sample.json,bounded-claim-audit.json.0false; scoped132-case proof accepted, no broadparity or arbitraryfloat verification.

Harnessreview1caa9a2f: seed2026111111sample2/9claims (22.2%),7/9. E0sample-seed/indices recomputed3and6of10, finalrunnerhash e4c80943 matchesreview; capturedCPUdiagnostics source/logtable checked. E3no-full-launch/CUDAHIP-execution remains scoped reported limitation basedtask/commandledger, not upgradedtoE0.0false; actualfull12stageexecution stillpendingroot. Duplicatefixturefix/typedparseerror independentlyconfirmedbyreviewer and preservednegativeevidence, no arbitraryweakeningdetectorclaim.

A1 core09cf2492: seed2026111112sample3/12claims (25%),4/7/9. E2 Collectionprepare842-853 finite-before-normalize/no-outputvalidation read; E0 literal validcoreprobe rerun with independent5L2/-4IP/1cos truth and exactConfigError; E2 Collectionuniqueindex/recordmap+rawWAL/backend and DatabaseuniqueWAL/backend/collections inspected326-338/419-442.0false. Evidence a1-core-sample.json and a1-core-valid-audit.txt. Source safetycandidates and E0domain/ASANfailures remainopen, no own-implementation verification claimed.

Phase1 completed first four reports: A1 previously audited3/12. Seed2026111113 sampled A2indices2/6/10(3/12), A3indices4/5/13/15(4/16), A4indices4/6/8(3/13). E0 literalCPU reset/SQrange/invalidmetric/searchdiagnostics reexecuted, retaining exits1 and independent known math/IDs. E2 Flat storage/exhaustivescan/inclusive range and GPUgraphCPU/ignoredEF source reopened; attachedcodec/residual ADC and directtrain missingfactorychecks source reopened; bfknn rowmajor/padding/tie policy and uncheckedproducts inspected. NoCUDA/HIP/GPUexecution claimed. Sample0false. Evidence phase1-wave1-samples.json and logs/orchestrator/phase1-wave1-audit/. Remaining six reports sampled separately, pendingaudit.

Completed remaining Phase1 claim audits, seed2026111114: persistence4/18(3,6,7,15), GPUcommon4/17(5,9,15,17), Metal5/21(2,9,12,16,18), CUDA4/20(2,12,13,18), HIP4/19(4,10,13,14), bindings4/16(4,5,6,11). Targeted cited-source snapshots are in logs/orchestrator/phase1-wave1-audit/source-samples/. E0 fresh owned IO fixture rerun reproduces exact StorageError and loss in both modes; E0 exact Python untrained exception diagnostic rerun reproduces ConfigError mismatch; E0 source preservation reexecuted. E2 sampled ownership, call ordering, kernel/cap/cache, fallback, build flags, HIP bounds and binding/C-ABI/GIL facts inspected at cited snippets. CUDA/HIP remain NOT COMPILED / NOT EXECUTED. Zero false sampled claims; consequences beyond source/repro scope remain open, not verified fixes. Source output snippets captured with limits; follow-up targeted reads covered omitted compound call/ownership and documentation sections.

Architectureverifier6563d860 report sampled2/7 (28.6%), indices1/4,seed2026111116. E0 independentcount/hash recomputation confirms10reports/164claims and38samples, exactreviewedarchitecturehashb5423eab; E2 ownership/reset/padding source previouslyreopened pluscoldpeerreferences corroborated.0false. Acceptance scopedE2factmap, no runtimecorrectness/parity.

Phase2 firstwave seed2026111201: FAISScore5/21(1,5,15,16,19), GPU5/24(11,16,19,20,23), testpatterns3/11(3,4,9). E2 cited Index/IndexBinary/layout, rangecomparison/orientation, assertions/exceptions, threadownership andPythonvalidation/translation reopened. E2 GPU residual/PQ, cuVSopt-in/bitset, Metalclone/CPUtraining/fullmatrix/select/status/tie-window source reopened. E2 poisonedemptyBLAS andGPUflatparameter/precision testpatterns inspected. E0 literalCPUtemplate diagnostic rerun exit0(162cases) with original environment and independentlyspecifiedtruth.0false. NoGPUreferencecodeexecuted; factsretainE2/E3limits. Evidence samples.json and f9-cpu-replay.txt.

Phase2 wave2 seed2026111202: indexfamilies6/26(1,10,13,17,22,26), quantizers6/27(2,3,10,17,18,24), search5/23(1,8,17,18,20). E2 cited layouts/NNDescent bounds/BinaryHNSW/refine range/workerownership, PQbitlayout/trainparams/SQtypes/fastscan-rounding/searchparamrestrictions, direct/BLAS/IVFbudget/threading source reopened. E3 caller-isolation remains inference. E0 literalF4CPUoracle rerun exits0 with180exactintegercases, separatecancellationobservations preserved.0false; rawcompleteoutputin phase2-wave2-audit/f4-replay.txt.
Phase2 wave3 seed2026111203: training5/24(1,10,11,12,22), IO4/16(2,4,9,16); seed2026111204 GPUprinciples5/21(7,8,13,14,20). E2 training/IVFordering/sourceIO/fourcc/hookownership/mappedarithmetic, GPUhalfprecision/LUTsmem/error/explicitcuVS resources source inspected. E0 F5literalCPUprobe rerun exits0, exacterrors/factoryobservations preserved. E3 crossABI-publication and approximate scratch-byte arithmetic retainedas inference; independent8RCalgebra matchesB/2Bscopedclaim, noGPU execution.0false; evidence phase2-wave3-audit/. AllnineFAISSreports audited>=20%, not runtimecertifiedallfeatures.

Phase2synthesisreview29cb9e70: seed2026111206sample2/7(28.6%),3/4. E2 Metalhierarchy/CPUtrain/sharedbuffer/status source previouslyreopened; exactrootclaim4 patch/sourceworker-confinement andperthreadDistanceComputer reread. Bothfinalsynthesishashes matchreviewreceipt.0false. Scope sourceunderstanding only; GPUreferenceNOTEXECUTED, all sourcefixes/finalparity stillpending.

REJECTED CPUperformanceauditor8c010ece: differentDevilsample5/21 containsCP-C16 false unqualifiedHNSWqueryLUTclaim. RootsourceIndexHNSW.cpp43-46 confirmsrawbranchkeepsspanwithoutLUT;1/5false=20% exceeds10%reportrejectionthreshold. Entire report rejected; preserved findings/rejected/audit-cpu-perf-auditor-original.md, originalbranch unchanged. Newdifferentagent rerunrequired, notsimpleauthorcorrection. No source/testchanges.
