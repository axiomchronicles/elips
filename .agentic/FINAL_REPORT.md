# FAISS parity mission: IN PROGRESS, NOT COMPLETE

Phase0 build/oracle/baseline gate and Phase1 audited architecture gate passed.
Ten elips area reports are committed and independently claim-audited (38/164 samples).
The corrected architecture synthesis has a separate cold review. FAISS core, GPU
architecture and test-pattern source reviews are now running; reference source stays read-only.

E0 CPU baseline: C++256passed/0failed/0skipped; Python241/6/17.
E0 Metal baseline: C++306/0/1; Python263/0/1, each suite recorded three times.
Known doctest/typing failures remain. E0 bounded independent NumPy probe132/132 passed
only for the documented exact integer family with signed MSL precision justification;
original failing probe retained. CUDA/HIP NOT COMPILED / NOT EXECUTED.

All source correctness gaps remain open. Captured E0 failures include normalization,
dimension wrapping, reset, count overflow, PQ/SQ safety, metadata/batching/EQL behavior,
rejected-open data loss, package configuration and exception mapping. E2 GPU ownership,
synchronization, fallback and completion-error paths require adversarial audit/execution.

No source fix, all-capability contract, pre-fix full Metal E2E matrix, mutation/coverage,
sanitizer sweep, performance proof or final stable green suite has been completed.
Exact logs/commands and current gate state are in .agentic. The mission exit criteria
remain unmet; this file is a progress record, not parity certification.
