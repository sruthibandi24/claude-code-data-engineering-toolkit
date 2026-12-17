"""Dependency-free data quality helpers used by the MCP server and the tests."""
import csv
from collections import Counter


def _read(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader.fieldnames or []), list(reader)


def profile_csv(path):
    columns, rows = _read(path)
    profile = {"rows": len(rows), "columns": {}}
    for col in columns:
        values = [r.get(col, "") for r in rows]
        nulls = sum(1 for v in values if v is None or v.strip() == "")
        profile["columns"][col] = {
            "nulls": nulls,
            "null_rate": round(nulls / len(rows), 4) if rows else 0.0,
            "distinct": len(set(values)),
        }
    row_tuples = [tuple(r.get(c, "") for c in columns) for r in rows]
    profile["duplicate_rows"] = sum(n - 1 for n in Counter(row_tuples).values() if n > 1)
    return profile


def reconcile_counts(source_path, target_path, key_column):
    _, src = _read(source_path)
    _, tgt = _read(target_path)
    src_keys = {r[key_column] for r in src}
    tgt_keys = {r[key_column] for r in tgt}
    return {
        "source_rows": len(src),
        "target_rows": len(tgt),
        "row_count_match": len(src) == len(tgt),
        "missing_in_target": sorted(src_keys - tgt_keys),
        "unexpected_in_target": sorted(tgt_keys - src_keys),
    }


def detect_schema_drift(old_path, new_path):
    old_cols, _ = _read(old_path)
    new_cols, _ = _read(new_path)
    added = [c for c in new_cols if c not in old_cols]
    removed = [c for c in old_cols if c not in new_cols]
    common_old = [c for c in old_cols if c in new_cols]
    common_new = [c for c in new_cols if c in old_cols]
    return {
        "added": added,
        "removed": removed,
        "reordered": common_old != common_new,
        "drift_detected": bool(added or removed or common_old != common_new),
    }
