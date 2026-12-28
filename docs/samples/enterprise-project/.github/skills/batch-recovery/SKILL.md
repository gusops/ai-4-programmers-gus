---
name: batch-recovery
description: Use for restart, replay, partial failure or duplicate processing in a batch workflow.
---

# Batch recovery

Use for restart, replay, partial failure or duplicate processing in a batch workflow.

## Steps

1. Determine whether the action resumes the same job instance or starts a different one. Identify each durable checkpoint and business idempotency key.
2. Trace failure before write, after external acknowledgment and before checkpoint. Require a deduplication or reconciliation strategy where effects can survive rollback.
3. Use isolated fixtures to restart from a failed chunk. Verify no duplicate effects, no skipped eligible work and reconciled totals. Never replay a live job.

## Return

A failure-window table with observed state, permitted recovery and a restart assertion.
