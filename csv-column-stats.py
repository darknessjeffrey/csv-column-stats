#!/usr/bin/env python3
# Made by Lucifer
# Telegram: @LuciferXFighter
"""csv-column-stats: min, max, average and more for a CSV column.

Problem: you have numbers in a spreadsheet (CSV) and you want quick
statistics for one column without opening a spreadsheet app.
"""

import argparse
import csv
import statistics
import sys


def main():
    parser = argparse.ArgumentParser(
        description="Statistics for one numeric column of a CSV file.")
    parser.add_argument("file", help="CSV file")
    parser.add_argument("column", help="column name (or number, starting at 0)")
    args = parser.parse_args()

    try:
        with open(args.file, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 1
    if not rows:
        print("Error: CSV file is empty.", file=sys.stderr)
        return 1

    fields = list(rows[0].keys())
    if args.column.isdigit():
        index = int(args.column)
        if index >= len(fields):
            print(f"Error: column {index} does not exist "
                  f"(file has {len(fields)} columns).", file=sys.stderr)
            return 1
        name = fields[index]
    else:
        name = args.column
        if name not in fields:
            print(f"Error: no column named '{name}'. "
                  f"Columns: {', '.join(fields)}", file=sys.stderr)
            return 1

    values = []
    skipped = 0
    for row in rows:
        raw = (row.get(name) or "").strip()
        try:
            values.append(float(raw))
        except ValueError:
            skipped += 1
    if not values:
        print(f"Error: no numeric values found in column '{name}'.",
              file=sys.stderr)
        return 1

    print(f"Column: {name}  ({len(values)} numeric values"
          + (f", {skipped} skipped" if skipped else "") + ")")
    print(f"  count:    {len(values)}")
    print(f"  min:      {min(values)}")
    print(f"  max:      {max(values)}")
    print(f"  mean:     {statistics.mean(values):.4f}")
    print(f"  median:   {statistics.median(values)}")
    if len(values) > 1:
        print(f"  stdev:    {statistics.stdev(values):.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
