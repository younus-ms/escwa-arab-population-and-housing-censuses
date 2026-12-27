#!/usr/bin/env python3
"""Independent verification.

Recomputes figures from the raw captured source files with its own parsing and arithmetic
(no import of the build modules, no reuse of the app's JavaScript), then reads the figures the
rendered page prints in a real browser and compares the two.

Usage: python3 build/verify.py
Writes: project/data/verify.json
"""
import json, os, re, sys, asyncio

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "project", "source")
PROJ = os.path.join(BASE, "project")
OUT = os.path.join(PROJ, "data", "verify.json")
URL = "file://" + os.path.join(PROJ, "app.html")


# ---------- independent recomputation from the raw extracts ----------
def load_raw():
    rows = json.load(open(os.path.join(SRC, "census_table.json"), encoding="utf-8"))["rows"][1:]
    docs = json.load(open(os.path.join(SRC, "census_docs.json"), encoding="utf-8"))["q"]
    data = []
    for row, doc in zip(rows, docs):
        years = sorted(int(y) for y in re.findall(r"(?:19|20)\d{2}", row[1]["t"]))
        d = []
        for x in doc["docs"]:
            lab = x["label"]
            m = re.search(r"\(([^)]*)\)\s*$", lab)
            langs = []
            if m:
                for part in re.split(r"\s*/\s*", m.group(1)):
                    p = part.strip().upper()
                    if p in ("AR", "EN", "FR") and p not in langs:
                        langs.append(p)
            yr = re.search(r"(?:19|20)\d{2}", lab)
            d.append({"year": int(yr.group(0)) if yr else None, "langs": langs,
                      "url": x["href"], "host": "unescwa.org" if "unescwa.org" in x["href"] else "external"})
        data.append({"name": row[0]["t"].strip(), "years": years, "docs": d,
                     "links": sum(1 for l in row[1]["l"] if re.search(r"(?:19|20)\d{2}", l["txt"])),
                     "producer": row[2]["t"].strip()})
    return data


def metrics(data):
    m = {}
    rounds = [y for c in data for y in c["years"]]
    m["n_countries"] = len(data)
    m["n_rounds"] = len(rounds)
    m["rounds_per_country"] = len(rounds) / len(data)
    counts = {}
    for c in data:
        counts[len(c["years"])] = counts.get(len(c["years"]), 0) + 1
    m["one_round"] = counts.get(1, 0)
    m["two_rounds"] = counts.get(2, 0)
    m["three_rounds"] = counts.get(3, 0)
    m["four_plus"] = sum(v for k, v in counts.items() if k >= 4)
    m["single_round_countries"] = counts.get(1, 0)
    top4 = sorted((len(c["years"]) for c in data), reverse=True)[:4]
    m["top4_share"] = 100 * sum(top4) / len(rounds)
    m["hhi"] = sum((100 * len(c["years"]) / len(rounds)) ** 2 for c in data)
    vals = sorted(len(c["years"]) for c in data)
    n, s = len(vals), sum(vals)
    m["gini"] = (2 * sum((i + 1) * v for i, v in enumerate(vals)) / (n * s)) - (n + 1) / n
    m["distinct_years"] = len(set(rounds))
    dec = {}
    for y in rounds:
        dec[(y // 10) * 10] = dec.get((y // 10) * 10, 0) + 1
    m["d_2000s"] = dec.get(2000, 0)
    m["d_2020s"] = dec.get(2020, 0)
    m["countries_2015_2024"] = sum(1 for c in data if any(2015 <= y <= 2024 for y in c["years"]))
    m["frozen"] = sum(1 for c in data if max(c["years"]) <= 2010)
    m["first_year"] = min(rounds)
    m["last_year"] = max(rounds)
    m["n_producers"] = len(set(c["producer"] for c in data))
    docs = [d for c in data for d in c["docs"]]
    m["n_docs"] = len(docs)
    m["zero_doc_countries"] = sum(1 for c in data if not c["docs"])
    m["untagged_docs"] = sum(1 for d in docs if not d["langs"])
    m["escwa_docs"] = sum(1 for d in docs if d["host"] == "unescwa.org")
    # intervals
    allint = []
    per = {}
    for c in data:
        ints = [c["years"][i + 1] - c["years"][i] for i in range(len(c["years"]) - 1)]
        per[c["name"]] = ints
        allint.extend(ints)
    m["n_intervals_all"] = len(allint)
    m["mean_interval_all"] = sum(allint) / len(allint)
    m["intervals_9_11"] = sum(1 for i in allint if 9 <= i <= 11)
    m["intervals_lt5"] = sum(1 for i in allint if i < 5)
    m["min_interval"] = min(allint)
    m["max_interval"] = max(allint)
    for name in ("Egypt", "Saudi Arabia", "Qatar", "Somalia", "Morocco"):
        ints = per[name]
        m["mean_" + name] = (sum(ints) / len(ints)) if ints else None
    # ages
    m["stale_median_all"] = sorted(2026 - max(c["years"]) for c in data)[len(data) // 2] if len(data) % 2 else \
        (sorted(2026 - max(c["years"]) for c in data)[len(data) // 2 - 1] + sorted(2026 - max(c["years"]) for c in data)[len(data) // 2]) / 2
    for name in ("Egypt", "Lebanon", "Jordan"):
        c = [x for x in data if x["name"] == name][0]
        m["stale_" + name] = 2026 - max(c["years"])
    # multi-document rounds
    multi = 0
    for c in data:
        for y in c["years"]:
            if sum(1 for d in c["docs"] if d["year"] == y) >= 2:
                multi += 1
    m["multi_rounds"] = multi
    # simulations
    due = 0
    for c in data:
        ints = per[c["name"]]
        if ints:
            mean = sum(ints) / len(ints)
            if round(max(c["years"]) + mean) <= 2030:
                due += 1
    m["sim_next_by2030"] = due
    model = actual = 0
    for c in data:
        first = min(c["years"])
        model += len([first + 10 * k for k in range(40) if 1990 <= first + 10 * k <= 2024])
        actual += len([y for y in c["years"] if 1990 <= y <= 2024])
    m["sim_model_rounds"] = model
    m["sim_actual_rounds"] = actual
    return m


CHECKS = [
    ("Census rounds listed", "n_rounds", "n_rounds"),
    ("Census rounds listed", "n_countries", "n_countries"),
    ("Census rounds listed", "rounds_per_country", "rounds_per_country"),
    ("How many rounds each country has", "one_round", "one_round"),
    ("How many rounds each country has", "two_rounds", "two_rounds"),
    ("How many rounds each country has", "three_rounds", "three_rounds"),
    ("How many rounds each country has", "four_plus", "four_plus"),
    ("Countries that appear once", "single_round_countries", "single_round_countries"),
    ("Concentration of rounds", "top4_share", "top4_share"),
    ("Concentration of rounds", "hhi", "hhi"),
    ("Concentration of rounds", "gini", "gini"),
    ("Years shared between countries", "distinct_years", "distinct_years"),
    ("When the rounds happened", "d_2000s", "d_2000s"),
    ("When the rounds happened", "d_2020s", "d_2020s"),
    ("Participation in the 2020 round", "countries_2015_2024", "countries_2015_2024"),
    ("The six frozen entries", "frozen", "frozen"),
    ("The ends of the register", "first_year", "first_year"),
    ("The ends of the register", "last_year", "last_year"),
    ("Producers named", "n_producers", "n_producers"),
    ("Documents against rounds", "n_docs", "n_docs"),
    ("Countries with no questionnaire at all", "zero_doc_countries", "zero_doc_countries"),
    ("Mean census interval: Egypt", "mean_interval", "mean_Egypt"),
    ("Mean census interval: Saudi Arabia", "mean_interval", "mean_Saudi Arabia"),
    ("Mean census interval: Qatar", "mean_interval", "mean_Qatar"),
    ("Mean census interval: Somalia", "mean_interval", "mean_Somalia"),
    ("Mean census interval: Morocco", "mean_interval", "mean_Morocco"),
    ("All intervals pooled", "n_intervals_all", "n_intervals_all"),
    ("All intervals pooled", "mean_interval_all", "mean_interval_all"),
    ("Compliance with the 10-year norm", "intervals_9_11", "intervals_9_11"),
    ("The sub-five-year gaps", "intervals_lt5", "intervals_lt5"),
    ("The sub-five-year gaps", "shortest_interval", "min_interval"),
    ("The intervals beyond fifteen years", "longest_interval", "max_interval"),
    ("Age of the last census: Egypt", "stale", "stale_Egypt"),
    ("Age of the last census: Lebanon", "stale", "stale_Lebanon"),
    ("Age of the last census: Jordan", "stale", "stale_Jordan"),
    ("The regional age profile", "stale_median_all", "stale_median_all"),
    ("Language tagging of the documents", "untagged_docs", "untagged_docs"),
    ("Where the documents are hosted", "escwa_docs", "escwa_docs"),
    ("Rounds that carry more than one instrument", "multi_rounds", "multi_rounds"),
    ("Simulation: next round per country", "sim_next_by2030", "sim_next_by2030"),
    ("Simulation: a strict decennial model, 1990–2024", "sim_model_rounds", "sim_model_rounds"),
    ("Simulation: a strict decennial model, 1990–2024", "sim_actual_rounds", "sim_actual_rounds"),
]


def num(s):
    s = str(s).replace("%", "").replace(",", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


async def read_dom():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1440, "height": 1000})
        await pg.goto(URL)
        await pg.wait_for_timeout(500)
        await pg.click('nav.tabs button[data-screen="analyses"]')
        await pg.wait_for_timeout(500)
        figs = await pg.eval_on_selector_all("[data-fig]", "els => els.map(e => e.getAttribute('data-fig'))")
        await b.close()
        return figs


def main():
    data = load_raw()
    m = metrics(data)
    ana = json.load(open(os.path.join(PROJ, "data", "analyses.json"), encoding="utf-8"))["analyses"]
    title_to_id = {}
    for a in ana:
        title_to_id.setdefault(a["title"]["en"], a["id"])

    figs = asyncio.run(read_dom())
    printed = {}
    for f in figs:
        parts = f.split("|")
        if len(parts) == 3:
            printed[(parts[0], parts[1])] = parts[2]

    results = []
    for title, key, mkey in CHECKS:
        aid = title_to_id.get(title)
        dom = printed.get((aid, key)) if aid else None
        exp = m[mkey]
        ok = False
        if dom is not None and exp is not None:
            dv, ev = num(dom), float(exp)
            if dv is None:
                ok = str(dom) == str(exp)
            else:
                ok = abs(dv - ev) <= max(0.051, abs(ev) * 0.001)
        results.append({"analysis": aid, "key": key, "expected": exp, "printed": dom, "ok": ok})

    matches = sum(1 for r in results if r["ok"])
    bad = [r for r in results if not r["ok"]]
    print(f"checked {len(results)} figures; matches {matches}; mismatches {len(bad)}")
    for r in bad:
        print("  MISMATCH", r)
    out = {"checked": len(results), "matches": matches, "mismatches": len(bad),
           "date": "2026-12-26", "details": results}
    if os.path.exists(OUT):
        old = json.load(open(OUT, encoding="utf-8"))
        out["selftest"] = old.get("selftest", "")
    else:
        out["selftest"] = ""
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.exit(0 if not bad else 1)


if __name__ == "__main__":
    main()
