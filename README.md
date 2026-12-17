# Claude Code Toolkit for Data Engineering

A small, working Claude Code setup for data engineering work on Databricks and Snowflake style pipelines. I built it to learn how Claude Code's building blocks fit together: **Skills, subagents, hooks, settings, and an MCP server**.

> Status: a learning project. The data quality logic is tested locally on sample CSVs. It has not been run against production data.

## What's in here and why

| Piece | Path | What it does | Why I built it |
|---|---|---|---|
| Project memory | `CLAUDE.md` | Team conventions for pipelines (medallion layers, naming, testing) | Keeps Claude's suggestions consistent with how the team builds |
| Skill: pipeline review | `.claude/skills/pipeline-review/SKILL.md` | Step-by-step checklist for reviewing a PySpark or SQL pipeline change | Repeatable code review for reliability, cost, and data correctness |
| Skill: data quality checks | `.claude/skills/data-quality-checks/SKILL.md` | Workflow for adding profiling, validation, and reconciliation checks | Turns "add DQ checks" into a consistent process |
| Subagent: PySpark reviewer | `.claude/agents/pyspark-reviewer.md` | Read-only reviewer focused on Spark performance and correctness | Separates review from editing so it can't change code by accident |
| Hook: secret guard | `.claude/hooks/check_secrets.py` | Blocks file writes that contain likely credentials | A safety net for pipeline configs |
| MCP server | `mcp_server/dq_server.py` | Tools: `profile_csv`, `reconcile_counts`, `detect_schema_drift` | Lets Claude run data quality checks directly, instead of guessing |
| Core logic + tests | `mcp_server/dq_core.py`, `tests/` | Plain Python functions with unit tests | Keeps the logic testable without the MCP layer |

## Setup

```bash
git clone https://github.com/sruthibandi24/claude-code-data-engineering-toolkit.git
cd claude-code-data-engineering-toolkit
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python3 tests/test_dq_core.py        # runs the unit tests
```

Open the folder in Claude Code. The `.mcp.json` file registers the MCP server and `.claude/settings.json` registers the hook. Then try:

- `/pipeline-review` on a changed PySpark file
- Ask: "Profile examples/orders_source.csv and reconcile it with examples/orders_target.csv" (uses the MCP tools)
- Ask the `pyspark-reviewer` subagent to review a notebook

## MCP tools

- `profile_csv(path)`: row count, per-column null counts and distinct counts, and duplicate rows.
- `reconcile_counts(source_path, target_path, key_column)`: compares row counts and key sets between a source and a target, and lists missing and unexpected keys.
- `detect_schema_drift(old_path, new_path)`: reports added, removed, and reordered columns between two files.

## Design notes

- Core logic lives in `dq_core.py` with no dependencies, so it is unit-tested without MCP.
- The hook is deliberately simple (regex patterns). It is a guardrail, not a security product.
- The subagent has read-only tools on purpose.

## Next steps

- Add a Databricks SQL / Unity Catalog lineage tool.
- Add evaluation cases for the skills.
- Run the checks against Delta tables.
