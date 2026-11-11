# Decisions and commands

2026-11-11: New mission; no prior .agentic state. ELIPS_DIR=/Users/kuroyami/TuboxLabProject/ellips (repository root). FAISS_DIR=/Users/kuroyami/TuboxLabProject/ellips/tmp/faiss because /tmp/faiss is absent. FAISS is read-only, including builds: all build/install outputs must go in .agentic/build or .agentic/venv. Preserve existing untracked Testing/ and tmp/. Starting commit f0d28ee68ac70f0a77fb966775f3b62a61c6da79.

Read orchestration SKILL.md and `orca skills get orchestration`, then `orca skills get orca-cli`. CLI exists; `orca repo list --json` reports runtime_unavailable. User requested a supervised multi-agent swarm, without requiring Orca runtime. Apply the guide rule "Use plain shell tools when Orca state does not matter": use native collaboration workers with isolated git worktrees. No Orca runtime changes required. Available tool concurrency is four total; Phase 0 uses two helpers plus orchestrator. GPU execution serialized via atomic gpu-lock directory.

Phase gates are strict; nonzero baseline exits are evidence, never hidden. No implementation before Phase 4 Metal baseline. Full FAISS T1 feasibility will be assessed after recon; missing required tools escalated while independent tasks continue.
