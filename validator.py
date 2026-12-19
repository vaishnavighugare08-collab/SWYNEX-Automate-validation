import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

INPUT_FILE = Path("input/practice-data.csv")
VALID_OUTPUT_FILE = Path("output/validated-invoices.csv")
INVALID_OUTPUT_FILE = Path("output/invalid-invoices.csv")

REQUIRED_FIELDS = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate",
]

def to_decimal(value):
    if value is None or str(value).strip() == "":
        raise ValueError("Missing value")
    try:
        return Decimal(str(value).strip())
    except InvalidOperation:
        raise ValueError(f"Invalid number: {value}")

def validate_and_calculate(input_path: Path):
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    valid_rows = []
    invalid_rows = []

    with input_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            return valid_rows, invalid_rows, "EMPTY_FILE"

        missing_cols = [col for col in REQUIRED_FIELDS if col not in reader.fieldnames]
        if missing_cols:
            raise ValueError(f"Missing required columns: {', '.join(missing_cols)}")

        for row_num, row in enumerate(reader, start=2):
            errors = []
            try:
                qty = to_decimal(row.get("quantity"))
                if qty <= 0:
                    errors.append("quantity must be > 0")
            except ValueError as e:
                errors.append(f"quantity: {e}")

            try:
                unit_price = to_decimal(row.get("unit_price"))
                if unit_price < 0:
                    errors.append("unit_price must be >= 0")
            except ValueError as e:
                errors.append(f"unit_price: {e}")

            try:
                tax_rate = to_decimal(row.get("tax_rate"))
                if tax_rate < 0:
                    errors.append("tax_rate must be >= 0")
            except ValueError as e:
                errors.append(f"tax_rate: {e}")

            if errors:
                row["error_reason"] = "; ".join(errors)
                invalid_rows.append(row)
            else:
                subtotal = (qty * unit_price).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
                tax_amount = (subtotal * tax_rate / Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
                total = (subtotal + tax_amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

                row["subtotal"] = str(subtotal)
                row["tax_amount"] = str(tax_amount)
                row["total"] = str(total)
                valid_rows.append(row)

    return valid_rows, invalid_rows, "OK"

def write_csv(path: Path, fieldnames: list, rows: list):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

def main():
    valid_rows, invalid_rows, status = validate_and_calculate(INPUT_FILE)
    if status == "EMPTY_FILE":
        print("Error: Input CSV file is empty.")
        return

    valid_fields = REQUIRED_FIELDS + ["subtotal", "tax_amount", "total"]
    invalid_fields = REQUIRED_FIELDS + ["error_reason"]

    write_csv(VALID_OUTPUT_FILE, valid_fields, valid_rows)
    write_csv(INVALID_OUTPUT_FILE, invalid_fields, invalid_rows)

    print(f"Processed {len(valid_rows) + len(invalid_rows)} rows.")
    print(f"Valid rows saved: {len(valid_rows)} -> {VALID_OUTPUT_FILE}")
    print(f"Invalid rows saved: {len(invalid_rows)} -> {INVALID_OUTPUT_FILE}")

if __name__ == "__main__":
    main()