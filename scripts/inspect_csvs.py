#!/usr/bin/env python3
"""Inspect schemas, row counts, year distributions, and local PDFs for Stage 1."""
import csv
import os
from collections import Counter
from pathlib import Path

REF_DIR = Path("/Volumes/ExpansionDisks/参考文献")
CSV1 = REF_DIR / "核心及高相关文献对比矩阵.csv"
CSV2 = REF_DIR / "42篇核心文献对比矩阵.csv"


def read_csv_auto(path: Path):
    for enc in ("utf-8-sig", "utf-8", "gb18030", "gbk"):
        try:
            with path.open("r", encoding=enc, newline="") as f:
                rows = list(csv.DictReader(f))
                return enc, list(rows[0].keys()) if rows else [], rows
        except UnicodeDecodeError:
            continue
    raise RuntimeError(f"Cannot decode {path}")


def main():
    for label, p in [("CSV1(核心及高相关)", CSV1), ("CSV2(42篇核心)", CSV2)]:
        enc, headers, rows = read_csv_auto(p)
        print(f"=== {label}: {p.name} ===")
        print(f"encoding={enc}, rows={len(rows)}, cols={len(headers)}")
        print("headers:", headers)
        if rows:
            sample = {k: (v[:80] + "..." if len(v) > 80 else v) for k, v in rows[0].items()}
            print("sample[0]:", sample)
        print()

    pdfs = []
    for root, dirs, files in os.walk(REF_DIR):
        for fn in files:
            if fn.lower().endswith(".pdf"):
                rel = os.path.relpath(os.path.join(root, fn), REF_DIR)
                pdfs.append(rel)
    pdfs.sort()
    print(f"=== Local PDFs under {REF_DIR}: {len(pdfs)} files ===")
    by_folder = Counter(p.split(os.sep)[0] if os.sep in p else "." for p in pdfs)
    print("PDFs by top folder:", dict(by_folder))
    for p in pdfs[:25]:
        print("  ", p)
    if len(pdfs) > 25:
        print(f"  ... ({len(pdfs) - 25} more)")


if __name__ == "__main__":
    main()
