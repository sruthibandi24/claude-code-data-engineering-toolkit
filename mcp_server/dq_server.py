"""MCP server exposing the data quality helpers as tools for Claude Code."""
from mcp.server.fastmcp import FastMCP

import dq_core

mcp = FastMCP("data-quality")


@mcp.tool()
def profile_csv(path: str) -> dict:
    """Profile a CSV: row count, per-column null and distinct counts, duplicate rows."""
    return dq_core.profile_csv(path)


@mcp.tool()
def reconcile_counts(source_path: str, target_path: str, key_column: str) -> dict:
    """Compare row counts and key sets between a source and a target CSV."""
    return dq_core.reconcile_counts(source_path, target_path, key_column)


@mcp.tool()
def detect_schema_drift(old_path: str, new_path: str) -> dict:
    """Report added, removed, and reordered columns between two CSV files."""
    return dq_core.detect_schema_drift(old_path, new_path)


if __name__ == "__main__":
    mcp.run()
