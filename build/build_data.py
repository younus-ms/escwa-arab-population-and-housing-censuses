#!/usr/bin/env python3
"""Build the ESCWA census catalogue dataset from the captured page extracts.

Inputs (raw, as captured from https://www.unescwa.org/tools/census on 2026-12-26):
  source/census_table.json  - table rows (country / year cell + links / producer / questionnaire docs)
  source/census_docs.json   - same table parsed per country, with questionnaire documents
Outputs:
  data/countries.csv, data/rounds.csv, data/documents.csv, data/catalogue.json
No number is invented: every value below is counted or derived from the two extracts.
"""
import json, re, os, statistics

BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "project")
SRC = os.path.join(BASE, "source")
OUT = os.path.join(BASE, "data")

AR = {
    "Algeria": "الجزائر", "Bahrain": "البحرين", "Comoros": "جزر القمر", "Djibouti": "جيبوتي",
    "Egypt": "مصر", "Iraq": "العراق", "Jordan": "الأردن", "Kuwait": "الكويت", "Lebanon": "لبنان",
    "Libya": "ليبيا", "Mauritania": "موريتانيا", "Morocco": "المغرب", "Oman": "عُمان",
    "Palestine": "فلسطين", "Qatar": "قطر", "Saudi Arabia": "المملكة العربية السعودية",
    "Somalia": "الصومال", "The Sudan": "السودان", "Syrian Arab Republic": "الجمهورية العربية السورية",
    "Tunisia": "تونس", "United Arab Emirates": "الإمارات العربية المتحدة", "Yemen": "اليمن",
}
# Analyst grouping (NOT a field of the source): declared in the app's method screen.
GROUP = {
    "Algeria": "maghreb", "Libya": "maghreb", "Mauritania": "maghreb", "Morocco": "maghreb", "Tunisia": "maghreb",
    "Egypt": "mashreq", "Iraq": "mashreq", "Jordan": "mashreq", "Lebanon": "mashreq",
    "Palestine": "mashreq", "Syrian Arab Republic": "mashreq",
    "Bahrain": "gcc", "Kuwait": "gcc", "Oman": "gcc", "Qatar": "gcc", "Saudi Arabia": "gcc",
    "United Arab Emirates": "gcc",
    "Comoros": "other", "Djibouti": "other", "Somalia": "other", "The Sudan": "other", "Yemen": "other",
}
LANGNAME = {"AR": "Arabic", "EN": "English", "FR": "French"}


def parse_langs(label):
    m = re.search(r"\(([^)]*)\)\s*$", label)
    if not m:
        return []
    out = []
    for part in re.split(r"\s*/\s*", m.group(1)):
        p = part.strip().upper()
        if p in ("AR", "EN", "FR") and p not in out:
            out.append(p)
    return out


def parse_year(label):
    m = re.findall(r"(19|20)\d{2}", label)
    yrs = re.findall(r"(?:19|20)\d{2}", label)
    return int(yrs[0]) if yrs else None


def main():
    table = json.load(open(os.path.join(SRC, "census_table.json")))["rows"]
    docs_raw = json.load(open(os.path.join(SRC, "census_docs.json")))["q"]

    rows = table[1:]
    assert len(rows) == 22, len(rows)
    assert len(docs_raw) == 22

    countries = []
    for row, doc in zip(rows, docs_raw):
        name = row[0]["t"].strip()
        assert name == doc["country"], (name, doc["country"])
        years_txt = row[1]["t"].strip()
        years = sorted(int(y) for y in re.findall(r"(?:19|20)\d{2}", years_txt))
        year_links = {}
        for l in row[1]["l"]:
            y = parse_year(l["txt"])
            if y:
                year_links[y] = l["href"]
        producer = row[2]["t"].strip()
        producer_link = row[2]["l"][0]["href"] if row[2]["l"] else ""
        docs = []
        for d in doc["docs"]:
            docs.append({
                "label": d["label"],
                "year": parse_year(d["label"]),
                "langs": parse_langs(d["label"]),
                "url": d["href"],
                "escwa_hosted": "unescwa.org" in d["href"],
            })
        rounds = []
        for y in years:
            rounds.append({
                "year": y,
                "link": year_links.get(y, ""),
                "has_link": bool(year_links.get(y)),
                "escwa_hosted": bool(year_links.get(y)) and "unescwa.org" in year_links.get(y, ""),
            })
        countries.append({
            "name": name, "name_ar": AR[name], "group": GROUP[name],
            "producer": producer, "producer_url": producer_link,
            "years": years, "rounds": rounds, "docs": docs,
        })

    # integrity checks
    problems = []
    for c in countries:
        for d in c["docs"]:
            if d["year"] is None:
                problems.append(f"{c['name']}: document without a year in its label: {d['label']}")
            elif d["year"] not in c["years"]:
                problems.append(f"{c['name']}: document year {d['year']} not in listed census years {c['years']}")

    # derived metrics
    for c in countries:
        ys = c["years"]
        n = len(ys)
        intervals = [ys[i + 1] - ys[i] for i in range(n - 1)]
        c["n_rounds"] = n
        c["first"] = ys[0]
        c["last"] = ys[-1]
        c["span"] = ys[-1] - ys[0]
        c["intervals"] = intervals
        c["mean_interval"] = round(sum(intervals) / len(intervals), 2) if intervals else None
        c["median_interval"] = statistics.median(intervals) if intervals else None
        c["min_interval"] = min(intervals) if intervals else None
        c["max_interval"] = max(intervals) if intervals else None
        c["sd_interval"] = round(statistics.pstdev(intervals), 2) if len(intervals) > 1 else None
        c["stale_years"] = 2026 - ys[-1]
        c["docs_total"] = len(c["docs"])
        c["rounds_with_doc"] = len({d["year"] for d in c["docs"] if d["year"]})
        c["rounds_without_doc"] = [y for y in ys if y not in {d["year"] for d in c["docs"]}]
        c["docs_per_round"] = round(len(c["docs"]) / n, 2)
        c["rounds_with_link"] = sum(1 for r in c["rounds"] if r["has_link"])
        c["langs"] = sorted({l for d in c["docs"] for l in d["langs"]})
        c["docs_untagged"] = sum(1 for d in c["docs"] if not d["langs"])
        c["max_docs_one_round"] = max([sum(1 for d in c["docs"] if d["year"] == y) for y in ys] or [0])

    # CSVs
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "countries.csv"), "w", newline="", encoding="utf-8") as f:
        cols = ["country_en", "country_ar", "group", "producer", "producer_url", "n_rounds",
                "first_year", "last_year", "span", "mean_interval", "median_interval",
                "min_interval", "max_interval", "sd_interval", "stale_years_2026",
                "docs_total", "rounds_with_doc", "rounds_without_doc", "docs_per_round",
                "rounds_with_link", "langs", "docs_untagged"]
        f.write(",".join(cols) + "\n")
        for c in countries:
            row = [c["name"], c["name_ar"], c["group"], c["producer"].replace(",", ";"), c["producer_url"],
                   c["n_rounds"], c["first"], c["last"], c["span"], c["mean_interval"], c["median_interval"],
                   c["min_interval"], c["max_interval"], c["sd_interval"], c["stale_years"],
                   c["docs_total"], c["rounds_with_doc"], "|".join(str(y) for y in c["rounds_without_doc"]),
                   c["docs_per_round"], c["rounds_with_link"], "|".join(c["langs"]), c["docs_untagged"]]
            f.write(",".join("" if v is None else str(v) for v in row) + "\n")

    with open(os.path.join(OUT, "rounds.csv"), "w", newline="", encoding="utf-8") as f:
        f.write("country_en,country_ar,year,has_results_link,link_url,link_escwa_hosted\n")
        for c in countries:
            for r in c["rounds"]:
                f.write(f"{c['name']},{c['name_ar']},{r['year']},{int(r['has_link'])},{r['link']},{int(r['escwa_hosted'])}\n")

    with open(os.path.join(OUT, "documents.csv"), "w", newline="", encoding="utf-8") as f:
        f.write("country_en,country_ar,year,label,languages,untagged,escwa_hosted,url\n")
        for c in countries:
            for d in c["docs"]:
                f.write(f"{c['name']},{c['name_ar']},{d['year']},\"{d['label'].replace(chr(34), '')}\","
                        f"{'|'.join(d['langs'])},{int(not d['langs'])},{int(d['escwa_hosted'])},{d['url']}\n")

    all_years = sorted({y for c in countries for y in c["years"]})
    meta = {
        "source_url": "https://www.unescwa.org/tools/census",
        "source_title": "Arab Population and Housing Censuses (APHC) - ESCWA",
        "source_last_updated_on_page": "Apr 2023",
        "captured_at": "2026-12-26",
        "captured_via": "public HTML page (no API offered by the source); table extracted from the rendered DOM",
        "licence": "United Nations Terms of Use (linked from the ESCWA site footer): permission to download and copy Materials for personal, non-commercial use, without any right to resell or redistribute them or to compile or create derivative works therefrom.",
        "licence_url": "https://www.un.org/en/about-us/terms-of-use",
        "n_countries": len(countries),
        "n_rounds": sum(c["n_rounds"] for c in countries),
        "n_docs": sum(c["docs_total"] for c in countries),
        "distinct_years": len(all_years),
        "first_year": all_years[0], "last_year": all_years[-1],
        "integrity_problems": problems,
    }
    json.dump({"meta": meta, "countries": countries}, open(os.path.join(OUT, "catalogue.json"), "w"),
              ensure_ascii=False, indent=1)

    print(json.dumps(meta, ensure_ascii=False, indent=1))
    print("problems:", problems)


if __name__ == "__main__":
    main()
