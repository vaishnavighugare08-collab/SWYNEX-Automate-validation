# SWYNEX Task 2: Automate Validation

Python Developer Internship (Curriculum V2 / Task 02) — Simulated Invoice Processing Project.

## Project Structure
- `input/practice-data.csv` — Supplied practice input (160 synthetic invoice records).
- `input/data-dictionary.csv` — Column definitions and dataset guide.
- `validator.py` — Main validation and calculation script using `decimal.Decimal`.
- `output/validated-invoices.csv` — Valid rows with calculated subtotal, tax_amount, and total.
- `output/invalid-invoices.csv` — Invalid rows with error_reason.
- `test/run_tests.py` — Automated test script covering 3 validation cases.
- `test/run-evidence.txt` — Recorded test results (expected vs. observed).
- `ASSUMPTIONS.txt` — Key assumptions, decisions, and limitations.

## How to Run
1. Run the validator: `python validator.py`
2. Run the 3 validation tests: `python test/run_tests.py`

## Validation Cases Covered
1. **Normal case:** `input/practice-data.csv` (160 valid rows processed).
2. **Empty file case:** `test/empty-sample.csv` (returns `EMPTY_FILE` safely).
3. **Constraint violation case:** `test/invalid-qty-sample.csv` (flags `0` and `-5` quantities as invalid; calculates valid row total accurately using Decimal arithmetic).
