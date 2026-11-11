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
