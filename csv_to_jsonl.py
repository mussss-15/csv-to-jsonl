#!/usr/bin/env python3
"""Stream-convert CSV files into newline-delimited JSONL records."""

import argparse
import csv
import json
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert CSV input into newline-delimited JSON (JSONL)."
    )
    parser.add_argument("file", nargs="?", default="-", help="CSV file path (default: stdin).")
    parser.add_argument("-d", "--delimiter", default=",", help="CSV delimiter (default: ',').")
    parser.add_argument("--no-header", action="store_true", help="Emit JSON arrays instead of objects.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    stream = sys.stdin if args.file == "-" else Path(args.file).open(newline="", encoding="utf-8")
    try:
        if args.no_header:
            for row in csv.reader(stream, delimiter=args.delimiter):
                print(json.dumps(row, ensure_ascii=False))
        else:
            for row in csv.DictReader(stream, delimiter=args.delimiter):
                print(json.dumps(row, ensure_ascii=False))
    finally:
        if stream is not sys.stdin:
            stream.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
