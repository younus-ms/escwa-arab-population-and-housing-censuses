# LOG — build record

All times are local (Africa/Cairo), 26 December 2026.

## 20:44 — Source capture

- Target: <https://www.unescwa.org/tools/census> (ESCWA Arab Population and Housing Censuses).
- Plain HTTP fetch returned **403 with a Cloudflare "Just a moment" challenge**; the raw HTML saved by `curl` was the
  challenge page (4,972 bytes), not the catalogue.
- Read the page through the browser instead. Saved the rendered HTML (307,322 bytes) as `source/census_page.html`,
  the readable text as `source/census_page.md`, and two structured extracts: `census_table.json` (all 23 table rows,
  every link) and `census_docs.json` (per-country questionnaire documents with labels and URLs).
- The page states "Last updated: Apr 2023" and offers no API. No other publisher was used.

## 20:45 — Dataset

- 22 countries, **58 census rounds** (1932–2024), **61 questionnaire documents**.
- Integrity check: every document's year (parsed from its label) matches a listed census year for that country —
  **0 problems**. Years are parsed only from the source; nothing is interpolated.
- Derived fields per country: rounds, first/last year, span, intervals, mean/median/min/max interval, standard
  deviation, age of last round (2026 − last), document count, rounds with/without a document, documents per round,
  rounds with a results link, languages present.
- Wrote `data/countries.csv`, `data/rounds.csv`, `data/documents.csv`, `data/catalogue.json`.

## 20:46–20:49 — Analyses

- 134 numbered analyses in 8 sections (coverage 12, timing 29, recency 27, documents 28, regional 8, country focus 11,
  anomalies 11, simulations 8); 538 figures in total.
- Each analysis carries: figures with indicator and year, the formula with real numbers substituted, the assumption,
  and a conclusion drawn from the numbers.
- Validator rejects empty text, leftover placeholders, duplicate figure keys and empty values: 0 problems.
- Arabic grammar pass: fixed "0 years younger than the median" (now "exactly the regional median"), a duplicated
  "the entry is … so the entry is" clause, and two plural agreements (دول/دولة, وثيقتان).

## 20:50–20:52 — App

- Single-file app assembled from `app/*.css|js` plus the JSON payload: 351 KB, no external resources.
- Guard in the build script fails if any `<script src>`, `<link href>`, `<img src>` or `fetch(`/`XMLHttpRequest` appears.
- First visual review found two real defects: (1) Arabic chart labels were clipped because SVG text inherited
  `direction: rtl` from the document and `text-anchor` then anchored on the wrong side — fixed by setting
  `direction: ltr` on charts and mirroring the axes explicitly for RTL; (2) the 22-country vertical bar chart had
  unreadable truncated x labels — replaced with horizontal bars. Also replaced ugly axis ticks (11.25, 7.5) with a
  clean 0–12 step scale, and moved the reference-line label out of the plot into a legend.

## 20:53 — Verification

- `build/verify.py` re-parses the raw extracts with its own code (no import of the build modules) and recomputes
  42 figures: totals, per-country means, ages, interval statistics, HHI, Gini, document language and hosting counts,
  and three simulation outputs. It then reads the `data-fig` attributes the page prints in Chrome.
  **42 checked, 42 matches, 0 mismatches.**
- `build/selftest.py` drives the page in Chrome: 6 screens × 2 languages, all 22 series selections, all 22 comparison
  chips, all 5 ranking measures, all 6 simulation controls, all 9 analysis filters, search, every collapsed
  explanation. First run: 55/61 — the six failures were in the Arabic pass only, caused by the test re-using the same
  simulation input values as the English pass, so the output legitimately did not change. Fixed the test to use
  different values per language; second run **61/61, 0 JavaScript errors, 0 network requests**.
  The app itself was not changed for this.

## Data error found

- **Egypt 2017 results link.** The catalogue attaches `capmas.gov.eg/party/party.html` to Egypt's 2017 round. Opened
  on 2026-12-26: the page shows only the agency's address, phone and e-mail — no census results. Recorded as analysis
  A127 and in the app's limits; the source is not modified and no alternative link is substituted.

## Delivery

- Drive folder «تعدادات إسكوا — ESCWA Arab population and housing censuses» created inside the Open Data folder,
  files uploaded private. Nothing outside the new folder was touched.

## Open items

- 23 rounds still have no questionnaire and 20 documents have no language tag; both are limits of the source, not of
  this build.
- If ESCWA updates the page, re-run the pipeline; the snapshot date and page "last updated" are printed in the app.
