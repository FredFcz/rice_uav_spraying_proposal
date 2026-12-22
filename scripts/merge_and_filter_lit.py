#!/usr/bin/env python3
"""Merge CSV1 and CSV2, deduplicate, extract years/modules, and output summary stats."""
import csv
import json
import os
import re
from collections import Counter
from pathlib import Path

REF_DIR = Path("/Volumes/ExpansionDisks/参考文献")
CSV1 = REF_DIR / "核心及高相关文献对比矩阵.csv"
CSV2 = REF_DIR / "42篇核心文献对比矩阵.csv"
OUT_JSON = Path("/Volumes/ExpansionDisks/Orca/Workplace/rice_uav_spraying_proposal/logs/merged_lit.json")


def read_csv(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def extract_year(row):
    text = row.get("作者与中文短题", "") + " " + row.get("原始文件名（p.按PDF首页起算）", "")
    years = re.findall(r"\b(199\d|20[0-2]\d)\b", text)
    if years:
        # Prefer first year in 作者与中文短题
        m = re.search(r"\b(199\d|20[0-2]\d)\b", row.get("作者与中文短题", ""))
        return int(m.group(1)) if m else int(years[0])
    return None


def infer_module(row):
    code = row.get("编号", "").strip().upper()
    path = row.get("原文绝对路径", "")
    if "01_水稻健康" in path or code.startswith("H"):
        return "M1-健康分类"
    if "02_施药处方" in path or code.startswith("P"):
        return "M2-处方与指令"
    if "03_闭环作业" in path or code.startswith("C") or code.startswith("S"):
        return "M3-闭环系统"
    return f"OTHER({code[:2]})"


def main():
    r1 = read_csv(CSV1)
    r2 = read_csv(CSV2)

    merged = {}
    # Load CSV1 first (has 文献相关等级 & 原文核读状态)
    for row in r1:
        code = row.get("编号", "").strip()
        fn = row.get("原始文件名（p.按PDF首页起算）", "").strip()
        key = code or fn
        row["_source"] = ["CSV1"]
        merged[key] = row

    # Merge CSV2
    added_from_2 = 0
    matched_in_2 = 0
    for row in r2:
        code = row.get("编号", "").strip()
        fn = row.get("原始文件名（p.按PDF首页起算）", "").strip()
        key = code or fn
        if key in merged:
            matched_in_2 += 1
            merged[key]["_source"].append("CSV2")
            # Fill any empty fields
            for k, v in row.items():
                if v and not merged[key].get(k):
                    merged[key][k] = v
            if not merged[key].get("文献相关等级"):
                merged[key]["文献相关等级"] = "核心"
        else:
            # Check by filename match
            found_key = None
            for mk, mv in merged.items():
                if fn and mv.get("原始文件名（p.按PDF首页起算）", "").strip() == fn:
                    found_key = mk
                    break
            if found_key:
                matched_in_2 += 1
                merged[found_key]["_source"].append("CSV2")
            else:
                added_from_2 += 1
                row["_source"] = ["CSV2"]
                row.setdefault("文献相关等级", "核心")
                row.setdefault("原文核读状态", "已核读(CSV2)")
                merged[key] = row

    # Build index of actual PDFs on disk by basename
    pdf_by_name = {}
    for root, _, files in os.walk(REF_DIR):
        for fn in files:
            if fn.lower().endswith(".pdf"):
                pdf_by_name.setdefault(fn, []).append(os.path.join(root, fn))

    records = []
    for key, row in sorted(merged.items()):
        year = extract_year(row)
        mod = infer_module(row)
        orig_path = row.get("原文绝对路径", "").strip()
        fn = row.get("原始文件名（p.按PDF首页起算）", "").strip()
        exists_exact = bool(orig_path and os.path.exists(orig_path))
        resolved_path = orig_path if exists_exact else (pdf_by_name.get(fn, [None])[0])
        rec = dict(row)
        rec["_year"] = year
        rec["_module"] = mod
        rec["_pdf_exists"] = bool(resolved_path)
        rec["_resolved_pdf"] = resolved_path or ""
        records.append(rec)

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    with OUT_JSON.open("w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"CSV1 rows: {len(r1)}, CSV2 rows: {len(r2)}, matched: {matched_in_2}, added_from_CSV2: {added_from_2}")
    print(f"Total unique merged records: {len(records)}")
    print("By module:", Counter(r["_module"] for r in records))
    print("By level:", Counter(r.get("文献相关等级", "") for r in records))
    print("By module & level:", Counter((r["_module"], r.get("文献相关等级", "")) for r in records))
    print("By year:", sorted(Counter(r["_year"] for r in records).items(), key=lambda x: (x[0] is None, x[0] or 0)))
    recent = [r for r in records if r["_year"] and 2022 <= r["_year"] <= 2026]
    print(f"Recent 2022-2026 total: {len(recent)}")
    print("Recent 2022-2026 by module & level:", Counter((r["_module"], r.get("文献相关等级", "")) for r in recent))
    print(f"PDF resolved on disk: {sum(1 for r in records if r['_pdf_exists'])} / {len(records)}")
    print("\n--- All 核心 (Core) records ---")
    for r in records:
        if r.get("文献相关等级") == "核心":
            print(f"{r['编号']:5s} | {r['_module']:9s} | {str(r['_year']):4s} | PDF={'Y' if r['_pdf_exists'] else 'N'} | {r['作者与中文短题']}")


if __name__ == "__main__":
    main()
