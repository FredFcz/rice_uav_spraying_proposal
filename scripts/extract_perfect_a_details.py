#!/usr/bin/env python3
"""Extract exact citation strings and targeted method/parameter sections from the 12 Perfect-A PDFs."""
import json
import re
from pathlib import Path
import fitz

DATA_PATH = Path("/Volumes/ExpansionDisks/Orca/Workplace/rice_uav_spraying_proposal/logs/merged_lit.json")
PERFECT_A_CODES = ["H04", "H08", "H09", "P13", "P11", "P12", "P10", "C02", "C03", "C07", "C34", "C09"]


def main():
    data = {r["编号"]: r for r in json.load(DATA_PATH.open("r", encoding="utf-8"))}
    for code in PERFECT_A_CODES:
        pdf = data[code]["_resolved_pdf"]
        doc = fitz.open(pdf)
        p1 = doc[0].get_text("text")
        p2 = doc[1].get_text("text") if len(doc) > 1 else ""
        # Also search for "Citation:", journal headers, volume/issue/page, GitHub URLs
        full_no_ref = ""
        for i, page in enumerate(doc):
            t = page.get_text("text")
            if re.search(r"(?m)^(References|参考文献)\s*$", t) and i > len(doc) // 2:
                t = t.split("References")[0].split("参考文献")[0]
                full_no_ref += f"\n[p.{i+1}] " + t
                break
            full_no_ref += f"\n[p.{i+1}] " + t

        # Grab citation line / header / footer from page 1 & 2
        lines_p1 = [ln.strip() for ln in p1.splitlines() if ln.strip()]
        cit_lines = [ln for ln in lines_p1 if any(k in ln.lower() for k in ["citation", "doi", "202", "vol", "journal", "agronomy", "agriculture", "plants", "drones", "computers", "e3s", "农机", "iss", "pp.", "article", "preprint", "elsevier", "mdpi", "http"])]
        urls = sorted(set(re.findall(r"https?://(?:github\.com|gitlab\.com|zenodo\.org|huggingface\.co|doi\.org)\S+", full_no_ref)))
        print(f"=== [{code}] {Path(pdf).name} (pages={len(doc)}) ===")
        print("  P1 top lines:", " | ".join(lines_p1[:10]))
        print("  Citation hints:", " | ".join(cit_lines[:8]))
        if code in ("P13", "C07", "P10", "P12", "H04", "P11"):
            lines_p2 = [ln.strip() for ln in p2.splitlines() if ln.strip()]
            print("  P2 top lines:", " | ".join(lines_p2[:10]))
        if urls:
            print("  Repo/DOI URLs:", urls[:6])
        doc.close()
        print()


if __name__ == "__main__":
    main()
