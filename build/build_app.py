#!/usr/bin/env python3
"""Assemble the single offline HTML app from app/ sources and project/data JSON."""
import json, os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(BASE, "app")
DATA = os.path.join(BASE, "project", "data")
OUT = os.path.join(BASE, "project", "app.html")

TEMPLATE = """<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ESCWA Arab Population and Housing Censuses</title>
<meta name="description" content="Offline bilingual analysis of the ESCWA Arab population and housing censuses catalogue: 22 countries, 58 census rounds, 61 questionnaire documents.">
<style>
__CSS__
</style>
</head>
<body>
<header class="top"><div class="wrap">
  <div class="brand"><h1 id="brandTitle">ESCWA Arab Population and Housing Censuses</h1><div class="sub" id="brandSub"></div></div>
  <div class="spacer"></div>
  <div class="langbox">
    <span id="langLabel"></span>
    <div class="langtoggle" role="group">
      <button type="button" data-lang="en" aria-pressed="true">EN</button>
      <button type="button" data-lang="ar" aria-pressed="false">&#1593;</button>
    </div>
    <span id="defaultLangLabel"></span>
    <select id="defaultLang" aria-label="default language">
      <option value="en">English</option>
      <option value="ar">&#1575;&#1604;&#1593;&#1585;&#1576;&#1610;&#1577;</option>
    </select>
  </div>
</div></header>
<nav class="tabs" role="tablist"><div class="wrap">
  <button type="button" role="tab" data-screen="overview" aria-selected="true">Overview</button>
  <button type="button" role="tab" data-screen="series" aria-selected="false">Series</button>
  <button type="button" role="tab" data-screen="comparison" aria-selected="false">Comparison</button>
  <button type="button" role="tab" data-screen="simulation" aria-selected="false">Simulation</button>
  <button type="button" role="tab" data-screen="analyses" aria-selected="false">Numbered analyses</button>
  <button type="button" role="tab" data-screen="sources" aria-selected="false">Sources &amp; method</button>
</div></nav>
<main><div class="wrap">
  <section class="screen active" id="screen-overview" role="tabpanel"></section>
  <section class="screen" id="screen-series" role="tabpanel"></section>
  <section class="screen" id="screen-comparison" role="tabpanel"></section>
  <section class="screen" id="screen-simulation" role="tabpanel"></section>
  <section class="screen" id="screen-analyses" role="tabpanel"></section>
  <section class="screen" id="screen-sources" role="tabpanel"></section>
</div></main>
<footer class="foot"><div class="wrap"><span id="footText"></span></div></footer>
<script>
const DATA = __DATA__;
</script>
<script>
__VERIFY__
</script>
<script>
__I18N__
</script>
<script>
__CHARTS__
</script>
<script>
__UI__
</script>
<script>
__SCREENS2__
</script>
<script>
__SCREENS3__
</script>
</body>
</html>
"""


def read(p):
    return open(os.path.join(APP, p), encoding="utf-8").read()


def main():
    cat = json.load(open(os.path.join(DATA, "catalogue.json"), encoding="utf-8"))
    ana = json.load(open(os.path.join(DATA, "analyses.json"), encoding="utf-8"))
    payload = {
        "meta": cat["meta"],
        "countries": cat["countries"],
        "analyses": ana["analyses"],
        "analysesMeta": ana["meta"],
    }
    data_js = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    vpath = os.path.join(DATA, "verify.json")
    verify_js = "window.VERIFY = " + (open(vpath, encoding="utf-8").read() if os.path.exists(vpath) else "null") + ";"
    html = (TEMPLATE
            .replace("__CSS__", read("style.css"))
            .replace("__DATA__", data_js)
            .replace("__VERIFY__", verify_js)
            .replace("__I18N__", read("i18n.js"))
            .replace("__CHARTS__", read("charts.js"))
            .replace("__UI__", read("ui.js"))
            .replace("__SCREENS2__", read("screens2.js"))
            .replace("__SCREENS3__", read("screens3.js")))
    # offline guard: no external resource loading of any kind
    bad = re.findall(r"<(?:script|link|img|iframe)[^>]*(?:src|href)=\"https?://", html)
    net = re.findall(r"\b(fetch|XMLHttpRequest|importScripts)\s*\(", html)
    assert not bad, f"external resource tags found: {bad[:3]}"
    assert not net, f"network calls found: {net[:3]}"
    open(OUT, "w", encoding="utf-8").write(html)
    print("wrote", OUT, len(html), "bytes; analyses:", len(ana["analyses"]), "figures:", ana["meta"]["figure_count"])


if __name__ == "__main__":
    main()
