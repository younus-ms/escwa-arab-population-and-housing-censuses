#!/usr/bin/env python3
"""Assemble, validate and write the numbered analyses."""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import an_core
from an_core import ANALYSES, SECTIONS
import an_coverage, an_timing, an_recency, an_documents, an_regions, an_focus, an_anomalies, an_sims

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "project", "data", "analyses.json")

BAD = re.compile(r"(\bNone\b|\bnan\b|\{|\}|\[|\]|%s|%d)")


def main():
    for m in (an_coverage, an_timing, an_recency, an_documents, an_regions, an_focus, an_anomalies, an_sims):
        m.build()
    items = an_core.finalize()

    problems = []
    for a in items:
        for field in ("title", "formula", "assumption", "conclusion"):
            for lang in ("en", "ar"):
                t = a[field][lang]
                if not t or not t.strip():
                    problems.append(f"{a['id']} {field}.{lang} empty")
                if BAD.search(t):
                    problems.append(f"{a['id']} {field}.{lang} suspicious: {BAD.search(t).group(0)}")
        if not a["figures"]:
            problems.append(f"{a['id']} has no figures")
        keys = [f["k"] for f in a["figures"]]
        if len(keys) != len(set(keys)):
            problems.append(f"{a['id']} duplicate figure keys {keys}")
        for f in a["figures"]:
            if f["v"] in ("", "None", "nan") or f["v"] is None:
                problems.append(f"{a['id']} figure {f['k']} has empty value")
    if len(items) < 100:
        problems.append(f"only {len(items)} analyses")

    counts = {}
    for a in items:
        counts[a["section"]] = counts.get(a["section"], 0) + 1
    meta = {
        "count": len(items),
        "sections": [{"id": sid, "en": en, "ar": ar, "count": counts.get(sid, 0)} for sid, en, ar in SECTIONS],
        "figure_count": sum(len(a["figures"]) for a in items),
    }
    json.dump({"meta": meta, "analyses": items}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(meta, ensure_ascii=False, indent=1))
    print("problems:", len(problems))
    for p in problems[:40]:
        print(" -", p)
    if problems:
        sys.exit(1)


if __name__ == "__main__":
    main()
