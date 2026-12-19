import csv
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from validator import validate_and_calculate, REQUIRED_FIELDS

TEST_DIR = Path(__file__).resolve().parent
EVIDENCE_FILE = TEST_DIR / "run-evidence.txt"

def write_sample_csv(path: Path, header: list, rows: list):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if header:
            writer.writerow(header)
        writer.writerows(rows)

def main():
    logs = []
    passed = 0

    # Test 1: Normal case (practice-data.csv)
    practice_path = Path("input/practice-data.csv")
    valid, invalid, status = validate_and_calculate(practice_path)
    ok1 = (status == "OK" and len(valid) == 160 and len(invalid) == 0)
    passed += int(ok1)
    logs.append(
        f"Test 1 - Normal case (practice-data.csv)\n"
        f"  Expected: status=OK, valid=160, invalid=0\n"
        f"  Observed: status={status}, valid={len(valid)}, invalid={len(invalid)}\n"
        f"  Result: {'PASS' if ok1 else 'FAIL'}\n"
    )

    # Test 2: Empty file case
    empty_path = TEST_DIR / "empty-sample.csv"
    write_sample_csv(empty_path, [], [])
    valid, invalid, status = validate_and_calculate(empty_path)
    ok2 = (status == "EMPTY_FILE" and len(valid) == 0 and len(invalid) == 0)
    passed += int(ok2)
    logs.append(
        f"Test 2 - Empty / missing-input case (empty-sample.csv)\n"
        f"  Expected: status=EMPTY_FILE, valid=0, invalid=0\n"
        f"  Observed: status={status}, valid={len(valid)}, invalid={len(invalid)}\n"
        f"  Result: {'PASS' if ok2 else 'FAIL'}\n"
    )

    # Test 3: Constraint violation (non-positive quantity)
    bad_path = TEST_DIR / "invalid-qty-sample.csv"
    write_sample_csv(
        bad_path,
        REQUIRED_FIELDS,
        [
            ["SYN-001", "2026-01-01", "Customer Code 1", "0", "100", "10"],
            ["SYN-002", "2026-01-02", "Customer Code 2", "-5", "200", "5"],
            ["SYN-003", "2026-01-03", "Customer Code 3", "2", "50", "10"],
        ],
    )
    valid, invalid, status = validate_and_calculate(bad_path)
    ok3 = (status == "OK" and len(valid) == 1 and len(invalid) == 2 and valid[0]["total"] == "110.00")
    passed += int(ok3)
    logs.append(
        f"Test 3 - Constraint violation case (non-positive quantity, synthetic)\n"
        f"  Expected: status=OK, valid=1 (total=110.00), invalid=2\n"
        f"  Observed: status={status}, valid={len(valid)} (total={valid[0]['total'] if valid else 'N/A'}), invalid={len(invalid)}\n"
        f"  Errors captured: {[r['error_reason'] for r in invalid]}\n"
        f"  Result: {'PASS' if ok3 else 'FAIL'}\n"
    )

    summary = f"Summary: {passed}/3 validation tests passed.\n"
    output = "\n".join(logs) + "\n" + summary
    EVIDENCE_FILE.write_text(output, encoding="utf-8")
    print(output)

if __name__ == "__main__":
    main()