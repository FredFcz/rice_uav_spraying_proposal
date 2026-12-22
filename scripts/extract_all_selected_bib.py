#!/usr/bin/env python3
"""Extract exact bibliographic metadata from local PDFs for all 48 selected papers (12 Perfect-A + 26 Perfect-B + 10 Partial)."""
import json
import re
from pathlib import Path
import fitz

DATA_PATH = Path("/Volumes/ExpansionDisks/Orca/Workplace/rice_uav_spraying_proposal/logs/merged_lit.json")
OUT_JSON = Path("/Volumes/ExpansionDisks/Orca/Workplace/rice_uav_spraying_proposal/logs/selected_48_bib.json")

SELECTED = [
    # Perfect-A (12)
    ("L01", "Perfect-A", "M1", "H04"),
    ("L02", "Perfect-A", "M1", "H08"),
    ("L03", "Perfect-A", "M2", "H09"),
    ("L04", "Perfect-A", "M2", "P13"),
    ("L05", "Perfect-A", "M2", "P11"),
    ("L06", "Perfect-A", "M2", "P12"),
    ("L07", "Perfect-A", "M2", "P10"),
    ("L08", "Perfect-A", "M3", "C02"),
    ("L09", "Perfect-A", "M3", "C03"),
    ("L10", "Perfect-A", "M3", "C07"),
    ("L11", "Perfect-A", "M3", "C34"),
    ("L12", "Perfect-A", "M3", "C09"),
    # Perfect-B (26)
    ("L13", "Perfect-B", "M1", "H51"),
    ("L14", "Perfect-B", "M1", "H27"),
    ("L15", "Perfect-B", "M1", "H44"),
    ("L16", "Perfect-B", "M1", "H47"),
    ("L17", "Perfect-B", "M1", "H20"),
    ("L18", "Perfect-B", "M2", "P05"),
    ("L19", "Perfect-B", "M2", "P04"),
    ("L20", "Perfect-B", "M2", "P09"),
    ("L21", "Perfect-B", "M2", "P14"),
    ("L22", "Perfect-B", "M2", "P24"),
    ("L23", "Perfect-B", "M2", "P27"),
    ("L24", "Perfect-B", "M2", "P29"),
    ("L25", "Perfect-B", "M2", "P30"),
    ("L26", "Perfect-B", "M2", "P31"),
    ("L27", "Perfect-B", "M2", "P32"),
    ("L28", "Perfect-B", "M3", "C01"),
    ("L29", "Perfect-B", "M3", "C06"),
    ("L30", "Perfect-B", "M3", "C08"),
    ("L31", "Perfect-B", "M3", "C10"),
    ("L32", "Perfect-B", "M3", "C16"),
    ("L33", "Perfect-B", "M3", "C24"),
    ("L34", "Perfect-B", "M3", "C28"),
    ("L35", "Perfect-B", "M3", "C35"),
    ("L36", "Perfect-B", "M3", "C38"),
    ("L37", "Perfect-B", "M3", "C39"),
    ("L38", "Perfect-B", "M3", "C41"),
    # Partial perfect (10)
    ("L39", "Partial", "M1", "H03"),
    ("L40", "Partial", "M1", "H50"),
    ("L41", "Partial", "M2", "P02"),
    ("L42", "Partial", "M2", "P01"),
    ("L43", "Partial", "M2", "P06"),
    ("L44", "Partial", "M2", "P07"),
    ("L45", "Partial", "M2", "P22"),
    ("L46", "Partial", "M3", "C04"),
    ("L47", "Partial", "M3", "C37"),
    ("L48", "Partial", "M3", "C20"),
]


def main():
    by_code = {r["编号"]: r for r in json.load(DATA_PATH.open("r", encoding="utf-8"))}
    out = []
    for lid, tier, mod, code in SELECTED:
        r = by_code[code]
        pdf = r["_resolved_pdf"]
        doi = ""
        meta = {}
        p1_snippet = ""
        last_page_num = ""
        if pdf and Path(pdf).exists():
            doc = fitz.open(pdf)
            meta = {k: v for k, v in (doc.metadata or {}).items() if v}
            p1 = doc[0].get_text("text")
            p1_snippet = re.sub(r"\s+", " ", p1)[:600]
            # Extract DOI from page 1-2
            p12 = p1 + "\n" + (doc[1].get_text("text") if len(doc) > 1 else "")
            m_doi = re.search(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", p12)
            if m_doi:
                doi = m_doi.group(0).rstrip(".,;)")
            if code in ("C07", "P13", "P10"):
                # Dump full page 1 raw lines for C07/P13/P10
                p1_snippet = p1[:2400]
                last_lines = [l.strip() for l in doc[-1].get_text("text").splitlines() if l.strip()]
                last_page_num = " | ".join(last_lines[-5:])
            doc.close()
        item = {
            "lid": lid,
            "tier": tier,
            "mod": mod,
            "code": code,
            "year": r["_year"],
            "short_title": r["作者与中文短题"],
            "filename": r["原始文件名（p.按PDF首页起算）"],
            "pdf_exists": bool(pdf),
            "doi": doi,
            "meta_title": meta.get("title", ""),
            "meta_author": meta.get("author", ""),
            "meta_subject": meta.get("subject", ""),
            "p1_snippet": p1_snippet,
            "last_page_tail": last_page_num,
            "csv_row": r,
        }
        out.append(item)

    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    # Print C07, P13, P10 details + summary stats
    recent = sum(1 for x in out if x["year"] and 2022 <= x["year"] <= 2026)
    print(f"Selected: {len(out)} | 2022-2026: {recent} | PDFs: {sum(1 for x in out if x['pdf_exists'])}")
    for x in out:
        if x["code"] in ("C07", "P13", "P10"):
            print(f"\n=== {x['lid']} ({x['code']}) ===")
            print("DOI:", x["doi"])
            print("LAST_TAIL:", x["last_page_tail"])
            print("P1:", x["p1_snippet"][:1400])


if __name__ == "__main__":
    main()
