#!/usr/bin/env python3
"""Convert a prospects JSON file into a CSV you can open in Excel or Sheets.

Usage:
    python3 scripts/export_csv.py prospects.json [prospects.csv]
"""

import csv
import json
import sys
from pathlib import Path

FIELDS = [
    "company",
    "website",
    "what_they_do",
    "stage_size",
    "fit",
    "customers",
    "customer_source",
    "contact_name",
    "contact_role",
    "contact_source",
    "outreach_angle",
    "confidence",
]


def clean(value):
    if value is None:
        return ""
    if isinstance(value, list):
        return "; ".join(str(v) for v in value)
    return str(value).strip()


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_suffix(".csv")

    if not src.exists():
        print(f"File not found: {src}")
        sys.exit(1)

    try:
        data = json.loads(src.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"Invalid JSON in {src}: {e}")
        sys.exit(1)

    if isinstance(data, dict):
        data = data.get("companies", [])

    if not data:
        print("No companies found in the file.")
        sys.exit(1)

    with dst.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        for row in data:
            writer.writerow({k: clean(row.get(k)) for k in FIELDS})

    print(f"Saved {len(data)} companies to {dst}")


if __name__ == "__main__":
    main()
