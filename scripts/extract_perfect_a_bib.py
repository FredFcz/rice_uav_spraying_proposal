#!/usr/bin/env python3
"""Pull exact GB/T 7714 citation block and targeted engineering parameter excerpts for the 12 Perfect-A PDFs."""
import json
import re
from pathlib import Path
import fitz

DATA_PATH = Path("/Volumes/ExpansionDisks/Orca/Workplace/rice_uav_spraying_proposal/logs/merged_lit.json")
OUT_TXT = Path("/Volumes/ExpansionDisks/Orca/Workplace/rice_uav_spraying_proposal/logs/perfect_a_bib_and_params.txt")
PERFECT_A_CODES = ["H04", "H08", "H09", "P13", "P11", "P12", "P10", "C02", "C03", "C07", "C34", "C09"]


def main():
    data = {r["编号"]: r for r in json.load(DATA_PATH.open("r", encoding="utf-8"))}
    lines_out = []
    for code in PERFECT_A_CODES:
        pdf = data[code]["_resolved_pdf"]
        doc = fitz.open(pdf)
        p1 = doc[0].get_text("text")
        p2 = doc[1].get_text("text") if len(doc) > 1 else ""
        lines_out.append(f"==================== [{code}] {Path(pdf).name} (pages={len(doc)}) ====================")
        lines_out.append("--- PAGE 1 FULL (first 2000 chars) ---")
        lines_out.append(p1[:2000])
        if code in ("P13", "C07", "P10"):
            lines_out.append("--- PAGE 2 (first 1200 chars) ---")
            lines_out.append(p2[:1200])
        # Extract key technical lines from specific pages where parameters live
        # Search for prescription, grid, PWM, Hz, m/s, L/ha, GeoTIFF, SHP, Shapefile, DJI, T50, T60, T20, lag, delay, CV, accuracy
        param_hits = []
        for idx, page in enumerate(doc):
            txt = page.get_text("text")
            if re.search(r"(?m)^(References|参考文献)\s*$", txt) and idx > len(doc) // 2:
                txt = txt.split("References")[0].split("参考文献")[0]
            for sent in re.split(r"(?<=[。！？.!?\n])\s+", txt):
                s = re.sub(r"\s+", " ", sent).strip()
                if len(s) < 20 or len(s) > 360:
                    continue
                if re.search(r"(?i)(github\.com|open[- ]source|geotiff|shapefile|\.shp|global mapper|dji\s*t\d+|pwm|lag compensation|delay|m/s|l/ha|l/hm|grid|分辨率|处方|滞后|占空比|节药|准确率|miou|rmse|r2|r²|cv\s*<|16\s*[×x]\s*32)", s):
                    param_hits.append(f"[p.{idx+1}] {s}")
        lines_out.append(f"--- KEY PARAM HITS ({len(param_hits)} total, showing top 12) ---")
        for h in param_hits[:12]:
            lines_out.append("  " + h)
        lines_out.append("")
        doc.close()

    OUT_TXT.write_text("\n".join(lines_out), encoding="utf-8")
    print(f"Wrote {OUT_TXT} ({OUT_TXT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
