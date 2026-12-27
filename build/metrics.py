#!/usr/bin/env python3
"""Shared metrics for the ESCWA census catalogue analyses.

Everything here is a count or a derived statistic over data/catalogue.json.
Nothing is estimated, interpolated or carried in from outside the source.
"""
import json, os, statistics

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = json.load(open(os.path.join(BASE, "project", "data", "catalogue.json"), encoding="utf-8"))
META = CAT["meta"]
COUNTRIES = CAT["countries"]
BY = {c["name"]: c for c in COUNTRIES}
REF_YEAR = 2026  # the year the snapshot was taken; every "years since last census" uses it


def fmt(x, d=1):
    if x is None:
        return ""
    if isinstance(x, float):
        s = f"{x:.{d}f}"
        return s.rstrip("0").rstrip(".") if "." in s else s
    return str(x)


def yrs(c):
    return ", ".join(str(y) for y in c["years"])


def mean(v):
    return sum(v) / len(v) if v else None


def median(v):
    return statistics.median(v) if v else None


def pstdev(v):
    return statistics.pstdev(v) if len(v) > 1 else None


def rank(name, key, high_first=True):
    """1-based rank among the 22 countries on a numeric key."""
    vals = [(c[key], c["name"]) for c in COUNTRIES if c.get(key) is not None]
    vals.sort(reverse=high_first)
    for i, (_, n) in enumerate(vals, 1):
        if n == name:
            return i
    return None


def ties(name, key, high_first=True):
    vals = [c[key] for c in COUNTRIES if c.get(key) is not None]
    return vals.count(BY[name][key])


def top(key, k=5, high_first=True):
    vals = [c for c in COUNTRIES if c.get(key) is not None]
    vals.sort(key=lambda c: c[key], reverse=high_first)
    return vals[:k]


def gini(vals):
    v = sorted(vals)
    n = len(v)
    s = sum(v)
    if s == 0:
        return 0.0
    cum = 0.0
    for i, x in enumerate(v, 1):
        cum += i * x
    return (2 * cum) / (n * s) - (n + 1) / n


# ---- global aggregates -------------------------------------------------------
ALL_INTERVALS = [i for c in COUNTRIES for i in c["intervals"]]
ROUNDS = [y for c in COUNTRIES for y in c["years"]]
DOCS = [d for c in COUNTRIES for d in c["docs"]]
DECADES = {}
for y in ROUNDS:
    DECADES.setdefault((y // 10) * 10, 0)
    DECADES[(y // 10) * 10] += 1
UNIQUE_YEARS = sorted(set(ROUNDS))
YEAR_FREQ = {y: ROUNDS.count(y) for y in UNIQUE_YEARS}
DOC_LANGS = {k: 0 for k in ("AR", "EN", "FR")}
UNTAGGED = 0
for d in DOCS:
    if not d["langs"]:
        UNTAGGED += 1
    for l in d["langs"]:
        DOC_LANGS[l] = DOC_LANGS.get(l, 0) + 1

G = {
    "n_countries": len(COUNTRIES),
    "n_rounds": len(ROUNDS),
    "n_docs": len(DOCS),
    "n_intervals": len(ALL_INTERVALS),
    "mean_interval": round(mean(ALL_INTERVALS), 2),
    "median_interval": median(ALL_INTERVALS),
    "min_interval": min(ALL_INTERVALS),
    "max_interval": max(ALL_INTERVALS),
    "sd_interval": round(pstdev(ALL_INTERVALS), 2),
    "distinct_years": len(UNIQUE_YEARS),
    "first_year": UNIQUE_YEARS[0],
    "last_year": UNIQUE_YEARS[-1],
    "decades": DECADES,
    "year_freq": YEAR_FREQ,
    "doc_langs": DOC_LANGS,
    "untagged_docs": UNTAGGED,
    "escwa_docs": sum(1 for d in DOCS if d["escwa_hosted"]),
    "rounds_with_link": sum(1 for c in COUNTRIES for r in c["rounds"] if r["has_link"]),
    "rounds_without_doc": sum(len(c["rounds_without_doc"]) for c in COUNTRIES),
    "stale_median": median([c["stale_years"] for c in COUNTRIES]),
    "stale_mean": round(mean([c["stale_years"] for c in COUNTRIES]), 2),
    "rounds_2015_2024": sum(1 for y in ROUNDS if 2015 <= y <= 2024),
    "countries_2015_2024": sum(1 for c in COUNTRIES if any(2015 <= y <= 2024 for y in c["years"])),
    "countries_no_round_since_2010": [c["name"] for c in COUNTRIES if c["last"] <= 2010],
    "countries_single_round": [c["name"] for c in COUNTRIES if c["n_rounds"] == 1],
    "intervals_9_11": sum(1 for i in ALL_INTERVALS if 9 <= i <= 11),
    "intervals_lt5": sum(1 for i in ALL_INTERVALS if i < 5),
    "intervals_gt15": sum(1 for i in ALL_INTERVALS if i > 15),
}
G["rounds_per_country"] = round(G["n_rounds"] / G["n_countries"], 2)
G["docs_per_round"] = round(G["n_docs"] / G["n_rounds"], 2)
G["top5_rounds"] = sum(c["n_rounds"] for c in top("n_rounds", 5))
G["top5_share"] = round(100 * G["top5_rounds"] / G["n_rounds"], 1)
G["hhi_rounds"] = round(sum((100 * c["n_rounds"] / G["n_rounds"]) ** 2 for c in COUNTRIES), 0)
G["gini_rounds"] = round(gini([c["n_rounds"] for c in COUNTRIES]), 3)
G["link_share"] = round(100 * G["rounds_with_link"] / G["n_rounds"], 1)
G["doc_coverage"] = round(100 * (G["n_rounds"] - G["rounds_without_doc"]) / G["n_rounds"], 1)
G["tagged_docs"] = G["n_docs"] - G["untagged_docs"]

GROUPS = {
    "maghreb": {"en": "Maghreb", "ar": "المغرب العربي"},
    "mashreq": {"en": "Mashreq", "ar": "المشرق العربي"},
    "gcc": {"en": "Gulf (GCC)", "ar": "دول الخليج"},
    "other": {"en": "Other Arab LDCs and neighbours", "ar": "دول أخرى وأقل نمواً"},
}


def group_members(g):
    return [c for c in COUNTRIES if c["group"] == g]


def group_stat(g, key):
    vals = [c[key] for c in group_members(g) if c.get(key) is not None]
    return round(mean(vals), 2) if vals else None


def group_rounds(g):
    return sum(c["n_rounds"] for c in group_members(g))


def group_docs(g):
    return sum(c["docs_total"] for c in group_members(g))


def group_stale_median(g):
    return median([c["stale_years"] for c in group_members(g)])
