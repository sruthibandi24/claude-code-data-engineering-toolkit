---
name: pipeline-review
description: Review a PySpark or SQL pipeline change for correctness, rerun safety, performance, and cost. Use when the user asks to review, check, or approve a data pipeline change.
---

# Pipeline review

Review the changed files in this order. Report findings grouped by severity (blocker, should fix, nit).

1. **Correctness**: joins (fan-out, missing keys), null handling, timezone and type casts, deduplication logic.
2. **Rerun safety**: is the job idempotent? Uses MERGE or partition overwrite rather than blind append?
3. **Performance**: shuffles, skewed keys, broadcast candidates, small files, unnecessary `collect()` or `toPandas()`.
4. **Cost**: cluster or warehouse sizing, schedule frequency, full reloads that could be incremental.
5. **Data quality**: checks present for nulls, duplicates, row counts, and schema drift? If not, suggest the `data-quality-checks` skill.
6. **Operations**: logging, retries, alerts, and an owner for the job.

End with a one-line verdict: approve, approve with changes, or request changes.
