#!/usr/bin/env python3
"""Search the open index of US/EU/UK/CA tax, USCIS, HR, and lease PDF forms."""

import argparse
import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "01_official_pdf_forms.csv"


def main() -> int:
    parser = argparse.ArgumentParser(description="Find official PDF forms by number, agency, or category.")
    parser.add_argument("--query", "-q", default="", help="e.g. W-9, I-9, lease, Tax")
    args = parser.parse_args()

    q = args.query.lower().strip()
    matches = []
    with DATA_FILE.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            hay = f"{row['form_name']} {row['category']} {row['description']}".lower()
            if not q or q in hay:
                matches.append(row)

    print(f"Found {len(matches)} form(s):")
    for r in matches[:20]:
        print(f"- {r['form_name']} [{r['category']}]: {r['description']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
