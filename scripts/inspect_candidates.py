#!/usr/bin/env python3
"""Inspect 16 Perfect-A candidates and extract exact title/citation/DOI/text snippets from local PDFs."""
import json
from pathlib import Path

DATA_PATH = Path("/Volumes/ExpansionDisks/Orca/Workplace/rice_uav_spraying_proposal/logs/merged_lit.json")
CANDS = ["H04", "H08", "H09", "P05", "P10", "P11", "P12", "P13", "P14", "C02", "C03", "C07", "C08", "C09", "C10", "C34"]
FIELDS = [
    "作者与中文短题",
    "研究对象",
    "输入数据",
    "技术方法",
    "处方生成规则或输出边界",
    "作业方式与验证层级",
    "验证方法及原文结果",
    "已有贡献（限本文所示）",
    "研究局限与适用边界（含本次判读）",
    "对本课题的借鉴（本次推导）",
    "原始文件名（p.按PDF首页起算）",
]


def main():
    data = {r["编号"]: r for r in json.load(DATA_PATH.open("r", encoding="utf-8"))}
    for c in CANDS:
        r = data[c]
        mod = r["_module"]
        yr = r["_year"]
        pdf = r["_resolved_pdf"]
        print(f"=== {c} | {mod} | {yr} | PDF={bool(pdf)} ===")
        for k in FIELDS:
            print(f"  {k}: {r.get(k, '')}")
        print()


if __name__ == "__main__":
    main()
