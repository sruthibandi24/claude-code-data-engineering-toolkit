# Project conventions

- Pipelines follow the medallion pattern: bronze (raw, append-only), silver (cleaned, deduplicated), gold (business-ready).
- Table names: `<layer>_<domain>_<entity>` (for example `silver_claims_member`).
- Every pipeline change needs: a data quality check, a reconciliation against its source, and a note on rerun safety (idempotency).
- Prefer Delta MERGE for upserts. Never overwrite a gold table without a backfill plan.
- Never commit credentials. Use secret scopes or environment variables.
- Python: type hints, small pure functions, tests for transformation logic.
