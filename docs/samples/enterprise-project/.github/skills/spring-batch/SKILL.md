---
name: spring-batch
description: Use when designing or changing a Spring Batch job, step or chunk.
---

# Spring batch

Use when designing or changing a Spring Batch job, step or chunk.

## Steps

1. Map job name, identifying parameters, step flow, reader position, writer effects and transaction manager.
2. Define which inputs may be skipped, which transient failures may be retried and when the step must fail. Preserve reject reasons without exposing data.
3. Verify boundaries with empty input, exactly one full chunk and one extra record. Account for filters, rejects and unfinished work.

## Return

Step contract, input accounting, failure policy and execution evidence.
