#!/usr/bin/env python3
"""Verify exact citation metadata for Perfect-A PDFs and list curated Perfect-B & Partial perfect records."""
import json
import re
from pathlib import Path
import fitz

DATA_PATH = Path("/Volumes/ExpansionDisks/Orca/Workplace/rice_uav_spraying_proposal/logs/merged_lit.json")
PERFECT_A = ["H04", "H08", "H09", "P13", "P11", "P12", "P10", "C02", "C03", "C07", "C34", "C09"]


def main():
    rows = json.load(DATA_PATH.open("r", encoding="utf-8"))
    by_code = {r["编号"]: r for r in rows}

    print("=== PERFECT-A EXACT CITATION METADATA CHECK ===")
    for code in PERFECT_A:
        pdf = by_code[code]["_resolved_pdf"]
        doc = fitz.open(pdf)
        p1 = doc[0].get_text("text")
        p2 = doc[1].get_text("text") if len(doc) > 1 else ""
        # Check bottom of page 1 and top/bottom of page 2 for journal/vol/pages/doi
        p1_lines = [l.strip() for l in p1.splitlines() if l.strip()]
        p2_lines = [l.strip() for l in p2.splitlines() if l.strip()]
        print(f"[{code}] meta={doc.metadata}")
        print(f"  P1_tail: {' | '.join(p1_lines[-8:])}")
        print(f"  P2_head: {' | '.join(p2_lines[:4])}")
        print(f"  P2_tail: {' | '.join(p2_lines[-4:])}")
        doc.close()

    print("\n=== CANDIDATE PERFECT-B & PARTIAL PERFECT ===")
    pa_set = set(PERFECT_A)
    keep_m1 = {"H02", "H03", "H10", "H15", "H18", "H20", "H25", "H27", "H29", "H43", "H44", "H47", "H50", "H51"}
    count_b = 0
    for r in rows:
        c = r["编号"]
        if c in pa_set:
            continue
        m = r["_module"]
        y = r["_year"] or 0
        lv = r.get("文献相关等级", "")
        if m in ("M2-处方与指令", "M3-闭环系统") or c in keep_m1:
            count_b += 1
            title = r["作者与中文短题"][:48]
            meth = r["技术方法"][:45].replace("\n", " ")
            res = r["验证方法及原文结果"][:55].replace("\n", " ")
            pdf_flag = "Y" if r["_pdf_exists"] else "N"
            print(f"{c:4s}|{m[:2]}|{lv:3s}|{y}|PDF={pdf_flag}| {title} || {meth} || {res}")
    print(f"Total B+Partial candidates shown: {count_b}")


if __name__ == "__main__":
    main()
