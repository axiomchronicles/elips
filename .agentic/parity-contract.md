# Provisional parity contract — Phase 3 NOT STARTED

The user's T0/T1 scope is unchanged. This file is not a completed every-capability contract.
The complete FAISS capability catalogue and paired adversarial audit await Phase 0–2 gates.

| Tier | Required treatment |
|---|---|
| T0 | Every proven elips correctness/safety bug fixed, independently verified; no exceptions |
| T1 | Core indexes, metrics/search semantics, add/remove/reconstruct, IO/training, GPU clone/search paths implemented fully; E0 CPU/Metal proof required |
| T2 | Extended indexes/quantizers/search parameters/selectors, ordered by value; any deferral explicit with reason |
| T3 | Explicit out-of-scope reason; deliberate divergence needs intent evidence; unknown intent remains a gap |

Every capability must ultimately be fixed, T3-justified or open. No T1 narrowing, accepted
failure, intentional divergence or complete parity classification has been approved.

E0 oracle: FAISS CPU IndexFlatL2/IP, independently checked with NumPy/math. Supplied FAISS
reference contains tracked Metal history and installed package advertises MAC_METAL;
initial no-Metal assumption is contradicted by recorded local evidence. E3 online publication
and source-wheel equivalence are not authenticated. Use actual source semantics in later
GPU audits; CPU truth remains primary executable oracle.

Elips Metal execution still requires offline compiler restoration. CUDA/HIP NOT EXECUTED;
no compiler means no E1 currently, only later explicitly labeled E2 static review is possible.
No unavailable backend is treated as passing. Proposed phase work and gate criteria are
persisted in mission.md and gate-state.json. All six baseline Python failures remain open.
