#!/usr/bin/env python3
"""Delta-read the 12 Perfect-A local PDFs using PyMuPDF (fitz) for exact GB/T 7714 citations and engineering parameters."""
import json
import re
from pathlib import Path
import fitz  # PyMuPDF

DATA_PATH = Path("/Volumes/ExpansionDisks/Orca/Workplace/rice_uav_spraying_proposal/logs/merged_lit.json")
OUT_PATH = Path("/Volumes/ExpansionDisks/Orca/Workplace/rice_uav_spraying_proposal/logs/perfect_a_extracts.json")

PERFECT_A_CODES = ["H04", "H08", "H09", "P13", "P11", "P12", "P10", "C02", "C03", "C07", "C34", "C09"]


def extract_pdf_info(pdf_path: str):
    doc = fitz.open(pdf_path)
    num_pages = len(doc)
    first_pages = ""
    for i in range(min(2, num_pages)):
        first_pages += f"\n--- PAGE {i+1} ---\n" + doc[i].get_text("text")

    # Extract full text excluding references section for keyword search
    body_pages = []
    for i in range(num_pages):
        txt = doc[i].get_text("text")
        body_pages.append(txt)
    full_text = "\n".join(body_pages)

    # Search DOI
    dois = re.findall(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", full_text[:8000])
    doi = dois[0].rstrip(".,;)") if dois else ""

    # Search GitHub / code / data availability snippets
    avail_hits = []
    for pat in [
        r"(?i)(code availability|data availability|github\.com/\S+|open[- ]source|available at\s+https?://\S+)",
    ]:
        for m in re.finditer(pat, full_text):
            start = max(0, m.start() - 60)
            end = min(len(full_text), m.end() + 220)
            snippet = re.sub(r"\s+", " ", full_text[start:end])
            avail_hits.append(snippet)
            if len(avail_hits) >= 4:
                break

    # Extract conclusion / abstract / last non-ref page snippet
    abstract_m = re.search(r"(?is)(abstract|摘\s*要)[:\s]*(.{100,1500})", first_pages)
    abstract = re.sub(r"\s+", " ", abstract_m.group(2))[:800] if abstract_m else ""

    meta = doc.metadata or {}
    doc.close()
    return {
        "num_pages": num_pages,
        "pdf_metadata": {k: v for k, v in meta.items() if v},
        "doi": doi,
        "page1_head": re.sub(r"\n{3,}", "\n\n", first_pages[:2800]),
        "abstract_snippet": abstract,
        "availability_snippets": avail_hits,
    }


def main():
    data = {r["编号"]: r for r in json.load(DATA_PATH.open("r", encoding="utf-8"))}
    results = {}
    for code in PERFECT_A_CODES:
        r = data[code]
        pdf = r["_resolved_pdf"]
        info = extract_pdf_info(pdf) if pdf else {"error": "PDF not found"}
        results[code] = {
            "code": code,
            "module": r["_module"],
            "year": r["_year"],
            "csv_short_title": r["作者与中文短题"],
            "pdf_path": pdf,
            "extracted": info,
        }
        print(f"[{code}] pages={info.get('num_pages')} | DOI={info.get('doi') or 'NONE'} | avail={len(info.get('availability_snippets', []))}")
        # Print first 550 chars of page 1 for quick citation verification
        head_clean = info.get("page1_head", "")[:550].replace("\n", " | ")
        print(f"    HEAD: {head_clean}")
        for s in info.get("availability_snippets", [])[:2]:
            print(f"    AVAIL: {s[:200]}")
        print()

    with OUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
