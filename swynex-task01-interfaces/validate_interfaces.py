"""
Swynex Technologies - Curriculum V2 / Task 01: Define Interfaces
Reproducible local validation script for virtual sensor monitor records.
Uses synthetic practice data only.
"""

import json
import re
from datetime import datetime

ALLOWED_SENSORS = {"voltage", "current", "temperature"}
ALLOWED_STATUSES = {"open", "pending", "closed"}
SENSOR_UNITS = {"voltage": "V", "current": "mA", "temperature": "C"}
REQUIRED_FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
SAMPLE_ID_RE = re.compile(r"^SAMPLE-[0-9]{4}$")


def validate_record(rec):
    """Validate a single sensor record without mutating missing values."""
    errors = []

    for field in REQUIRED_FIELDS:
        if field not in rec or rec[field] is None or rec[field] == "":
            errors.append(f"MISSING_{field.upper()}")

    sample_id = rec.get("sample_id")
    if isinstance(sample_id, str) and sample_id and not SAMPLE_ID_RE.match(sample_id):
        errors.append("INVALID_SAMPLE_ID")

    ts = rec.get("timestamp")
    if isinstance(ts, str) and ts:
        if not ts.endswith("Z"):
            errors.append("INVALID_TIMESTAMP")
        else:
            try:
                datetime.fromisoformat(ts.replace("Z", "+00:00"))
            except ValueError:
                errors.append("INVALID_TIMESTAMP")

    sensor = rec.get("sensor")
    if sensor is not None and sensor != "" and sensor not in ALLOWED_SENSORS:
        errors.append("UNKNOWN_SENSOR")

    status = rec.get("status")
    if status is not None and status != "" and status not in ALLOWED_STATUSES:
        errors.append("INVALID_STATUS")

    val = rec.get("value")
    if val is not None and val != "":
        if not isinstance(val, (int, float)) or isinstance(val, bool):
            errors.append("NON_NUMERIC_VALUE")
        elif val < 0 or val > 100:
            errors.append("OUT_OF_BOUNDS_VALUE")

    thr = rec.get("threshold")
    if thr is not None and thr != "":
        if not isinstance(thr, (int, float)) or isinstance(thr, bool):
            errors.append("NON_NUMERIC_THRESHOLD")
        elif thr <= 0:
            errors.append("INVALID_THRESHOLD")

    return errors


def main():
    with open("original/mock-input.json", "r", encoding="utf-8") as f:
        records = json.load(f)

    print("=== BATCH CHECK: original/mock-input.json ===")
    batch_errors = 0
    for rec in records:
        errs = validate_record(rec)
        if errs:
            batch_errors += 1
            print(f"  FAIL {rec.get('sample_id')}: {errs}")
    print(f"Total records checked: {len(records)} | Valid: {len(records) - batch_errors} | Invalid: {batch_errors}")
    print()

    print("=== REQUIRED VALIDATION CASES ===")
    test_cases = [
        ("TC-01", "Normal Case", records[0]),
        ("TC-02", "Missing Input Case (Synthetic)", {
            "sample_id": "SAMPLE-0099",
            "timestamp": "2026-01-02T08:00:00Z",
            "sensor": "voltage",
            "value": None,
            "threshold": 60,
            "status": "open"
        }),
        ("TC-03", "Constraint Violation Case (Synthetic)", {
            "sample_id": "SAMPLE-0100",
            "timestamp": "2026-01-02T09:00:00Z",
            "sensor": "pressure",
            "value": -5,
            "threshold": 50,
            "status": "unknown"
        }),
    ]

    for tc_id, label, rec in test_cases:
        errs = validate_record(rec)
        unit = SENSOR_UNITS.get(rec.get("sensor"), "N/A")
        if not errs:
            state = "ALERT_EXCEEDED" if rec["value"] > rec["threshold"] else "NORMAL"
            print(f"[{tc_id}] {label} | sample_id={rec['sample_id']} | unit={unit} | errors=[] | state={state}")
        else:
            print(f"[{tc_id}] {label} | sample_id={rec['sample_id']} | value_preserved={rec.get('value')} | errors={errs}")


if __name__ == "__main__":
    main()
