# CODE GUIDE

The project has three layers: **raw capture → dataset → analyses → single-file app**, with two independent checks
(a verifier and a self-test) that never share code with the app.

```
source/            raw capture from unescwa.org (HTML, text, two JSON extracts)
  ↓ build_data.py
data/*.csv, data/catalogue.json      the dataset and its derived fields
  ↓ metrics.py + an_*.py + build_analyses.py
data/analyses.json                  134 numbered analyses, bilingual
  ↓ build_app.py (app/*.css|js + JSON payload)
app.html                            one offline file
  ↓ verify.py / selftest.py (own parsing, own arithmetic, real Chrome)
data/verify.json, data/selftest.json
```

## Files

| File | Role |
|---|---|
| `source/census_page.html` | the rendered catalogue page as captured (evidence, 307 KB) |
| `source/census_page.md` | readable text of the same page |
| `source/census_table.json` | all table rows: country, year cell with its links, producer, questionnaire cell |
| `source/census_docs.json` | per-country questionnaire documents with labels and URLs |
| `build/build_data.py` | parses the two extracts into the dataset, derives every per-country metric, writes CSVs and `catalogue.json`; asserts document years match listed census years |
| `build/metrics.py` | shared aggregates (totals, medians, HHI, Gini, group statistics) and small helpers |
| `build/an_core.py` | `add()` / `fig()` helpers, the eight section names, numbering |
| `build/an_coverage.py` … `an_sims.py` | one module per section; each builds its analyses from the dataset |
| `build/build_analyses.py` | runs the sections in order, validates, writes `data/analyses.json` |
| `build/build_app.py` | assembles `app.html` from `app/` + JSON; refuses to build if any external resource or network call is present |
| `build/verify.py` | independent recomputation of 42 figures from the raw extracts + comparison with the rendered DOM |
| `build/selftest.py` | drives Chrome through every screen, control and analysis in both languages; records JS errors and network requests |
| `app/style.css` | layout, cards, RTL-aware spacing (`margin-inline`, `text-align:start`) |
| `app/i18n.js` | every UI string and every plain-language explanation in both languages |
| `app/charts.js` | hand-written SVG: `barChart`, `hBarChart`, `timeline`, `refBarChart`, each with an `rtl` option |
| `app/ui.js` | state, router, language switching, overview and series screens, `explain()` |
| `app/screens2.js` | comparison and simulation screens (live arithmetic) |
| `app/screens3.js` | analyses and sources screens, event wiring, boot |

## Data model (one country in `catalogue.json`)

```
name, name_ar, group            // group is the analyst's geographic grouping, not a source field
producer, producer_url
years[]                         // listed census years, ascending
rounds[{year, link, has_link, escwa_hosted}]
docs[{label, year, langs[], url, escwa_hosted}]
n_rounds, first, last, span, intervals[]
mean_interval, median_interval, min_interval, max_interval, sd_interval
stale_years                     // 2026 − last
docs_total, rounds_with_doc, rounds_without_doc[], docs_per_round, rounds_with_link, langs[], docs_untagged
```

Rules the dataset obeys: nothing is estimated; a single-round country has `mean_interval = null` and is never given
an interval; a document is attributed to a round only by the year printed in its own label.

## How an analysis is written

```python
add("timing",                                        # section id
    ("Mean census interval: Egypt", "متوسط الفاصل: مصر"),   # bilingual title
    [fig("mean_interval", ("Mean interval (years)", "متوسط الفاصل"),
         "10.5", ("Span ÷ intervals", "المدى ÷ الفواصل"), "1996–2017")],
    ("mean interval = (2017 − 1996) ÷ (3 − 1) = 10.5", "…"),
    ("Listed years are the only census dates …", "…"),
    ("Egypt averages 10.5 years …", "…"),
    country="Egypt")
```

`fig()` takes the metric key, the bilingual label, the printed value, the indicator and its year. The value is what
the verifier compares, so it must be the number the formula produces, not a rounded narrative figure.

## Verification contract

Every printed figure is a DOM node with `data-fig="A012|mean_interval|10.5"` (analysis id, metric key, value).
`verify.py` computes its own value for a chosen metric and compares numerically with a 0.051 tolerance; it locates
the analysis by its English title, so renumbering analyses does not break the check. KPI cards and simulation
outputs use the same attribute shape (`KPI|…`, `SIM1|…`).

## App architecture

- `DATA` (embedded JSON) → `state` (language, screen, filters, simulation inputs) → `render()` writes the active
  screen's container and calls `wireScreen()` / `wireMore()` for events.
- Language switching rewrites `documentElement.lang/dir`, the nav labels and re-renders; the default language is
  stored in `localStorage` under `escwa_default_lang`.
- Charts are pure functions returning SVG strings; `rtl: true` mirrors the x geometry and moves axis labels to the
  right while keeping numeric text left-to-right.
- `window.__escwa.errors` collects runtime errors for the self-test.

## RTL notes

- Charts set `direction: ltr` on the SVG so `text-anchor` keeps its standard meaning; Arabic labels are right-aligned
  inside an explicitly reserved label column.
- Layout uses logical properties (`margin-inline-start`, `padding-inline-start`), so mirroring needs no duplicated CSS.
- Numbers stay Western digits in both languages, which is the convention in Egyptian statistical publishing.

## Adding a country field

1. Derive it in `build_data.py` (single place), add it to `catalogue.json` and the CSV header.
2. Use it in an analysis module through `metrics.py` helpers.
3. Re-run `build_analyses.py`, `verify.py`, `build_app.py`; add a check to `verify.py` if the field is load-bearing.
