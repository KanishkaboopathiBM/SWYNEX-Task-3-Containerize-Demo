
import csv
import os
import sys

INPUT_FILE = os.getenv("INPUT_FILE", "input/practice-data.csv")
OUTPUT_FILE = os.getenv("OUTPUT_FILE", "output/validated-data.csv")

REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]


def validate_data():
    if not os.path.exists(INPUT_FILE):
        print(f"ERROR: Input file not found: {INPUT_FILE}")
        return 1

    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            print("ERROR: Input CSV is empty.")
            return 1

        if not all(field in reader.fieldnames for field in REQUIRED_FIELDS):
            print("ERROR: Required columns are missing.")
            return 1

        rows = list(reader)

    if not rows:
        print("ERROR: No records found.")
        return 1

    seen_ids = set()
    valid_rows = []
    errors = []

    for line, row in enumerate(rows, start=2):
        run_id = row["run_id"].strip()
        duration = row["duration_seconds"].strip()

        if not run_id:
            errors.append(f"Row {line}: Missing run_id")
            continue

        if run_id in seen_ids:
            errors.append(f"Row {line}: Duplicate run_id")
            continue

        seen_ids.add(run_id)

        try:
            duration_value = int(duration)
            if duration_value < 0:
                errors.append(f"Row {line}: Negative duration")
                continue
        except ValueError:
            errors.append(f"Row {line}: Invalid duration")
            continue

        valid_rows.append(row)

    os.makedirs(os.path.dirname(OUTPUT_FILE) or ".", exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=REQUIRED_FIELDS)
        writer.writeheader()
        writer.writerows(valid_rows)

    print(f"Total records: {len(rows)}")
    print(f"Valid records: {len(valid_rows)}")
    print(f"Invalid records: {len(errors)}")

    for error in errors:
        print(error)

    print(f"Output saved to: {OUTPUT_FILE}")

    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(validate_data())
