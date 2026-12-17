---
name: data-quality-checks
description: Add profiling, validation, and reconciliation checks to a data pipeline. Use when the user asks for data quality, validation, or reconciliation on a table or pipeline.
---

# Data quality checks

1. **Profile** the source and target (use the `profile_csv` MCP tool for files). Note null rates, distinct counts, and duplicates.
2. **Define rules** with the owner: required columns, allowed ranges and values, uniqueness keys.
3. **Reconcile** source versus target (use `reconcile_counts`): row counts and missing or unexpected keys.
4. **Watch schema drift** (use `detect_schema_drift`) before loading new files.
5. **Implement** the rules as pipeline tasks that fail loudly and alert, rather than silently passing bad data.
6. **Document** each rule, its threshold, and who to contact when it fails.
