import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "mcp_server"))

import dq_core  # noqa: E402

EX = os.path.join(ROOT, "examples")
SRC = os.path.join(EX, "orders_source.csv")
TGT = os.path.join(EX, "orders_target.csv")
NEW = os.path.join(EX, "orders_new_schema.csv")


def test_profile():
    p = dq_core.profile_csv(SRC)
    assert p["rows"] == 5
    assert p["columns"]["amount"]["nulls"] == 1
    assert p["duplicate_rows"] == 1


def test_reconcile():
    r = dq_core.reconcile_counts(SRC, TGT, "order_id")
    assert r["missing_in_target"] == ["1003"]
    assert r["unexpected_in_target"] == ["1099"]
    assert r["row_count_match"] is False


def test_schema_drift():
    d = dq_core.detect_schema_drift(SRC, NEW)
    assert d["added"] == ["channel"]
    assert d["reordered"] is True
    assert d["drift_detected"] is True


if __name__ == "__main__":
    test_profile()
    test_reconcile()
    test_schema_drift()
    print("All tests passed")
