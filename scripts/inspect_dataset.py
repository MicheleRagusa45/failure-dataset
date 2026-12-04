"""Print a small summary of failure_gold.csv using only Python's standard library."""

import csv
from collections import Counter
from pathlib import Path

DATASET = Path(__file__).resolve().parents[1] / "failure_gold.csv"

with DATASET.open(newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

required_columns = {"id", "code", "sentence", "failure"}
if not rows:
    raise SystemExit("The dataset is empty or has no data rows.")
if not required_columns.issubset(rows[0]):
    raise SystemExit(f"Missing columns. Expected: {sorted(required_columns)}")

print(f"Dataset: {DATASET.name}")
print(f"Records: {len(rows)}")
print("Label counts:")
for label, count in sorted(Counter(row["failure"] for row in rows).items()):
    print(f"  {label}: {count}")

print("\nFirst positive example:")
example = next((row for row in rows if row["failure"] == "1"), None)
if example is None:
    print("  No positive examples found.")
else:
    print(f"  Patent: {example['code']}")
    print(f"  Sentence: {example['sentence']}")
