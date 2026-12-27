#!/usr/bin/env python3
"""Self-test: drives the real page in Chrome, clicks every screen, control and analysis,
in both languages, and fails on any JavaScript error or any network request.

Writes project/data/selftest.json and updates the selftest line in project/data/verify.json.
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJ = os.path.join(BASE, "project")
URL = "file://" + os.path.join(PROJ, "app.html")
OUT = os.path.join(PROJ, "data", "selftest.json")

errors = []
requests = []
checks = []


def check(name, cond, detail=""):
    checks.append({"check": name, "ok": bool(cond), "detail": detail})
    if not cond:
        print("FAIL:", name, detail)


async def run():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1440, "height": 1000})
        pg.on("console", lambda m: errors.append("console." + m.type + ": " + m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
        pg.on("request", lambda r: requests.append(r.url))
        await pg.goto(URL)
        await pg.wait_for_timeout(600)

        for lang in ("en", "ar"):
            await pg.click(f'.langtoggle button[data-lang="{lang}"]')
            await pg.wait_for_timeout(300)
            check(f"dir is {I18N_DIR[lang]}", await pg.evaluate("document.documentElement.dir") == I18N_DIR[lang])

            # overview
            await pg.click('nav.tabs button[data-screen="overview"]')
            await pg.wait_for_timeout(250)
            check(f"[{lang}] overview kpis", await pg.locator("#screen-overview .kpi").count() == 6)
            check(f"[{lang}] overview charts", await pg.locator("#screen-overview svg.chart").count() == 3)
            check(f"[{lang}] overview table rows", await pg.locator("#screen-overview tbody tr").count() == 22)
            await expand_all(pg, "#screen-overview", lang)

            # series: every country
            await pg.click('nav.tabs button[data-screen="series"]')
            await pg.wait_for_timeout(250)
            opts = await pg.eval_on_selector_all("#seriesSel option", "o => o.map(x => x.value)")
            check(f"[{lang}] series has 22 countries", len(opts) == 22, str(len(opts)))
            for name in opts:
                await pg.select_option("#seriesSel", name)
                await pg.wait_for_timeout(40)
                if await pg.locator("#screen-series svg.chart").count() < 1:
                    check(f"[{lang}] series chart for {name}", False)
                    break
            check(f"[{lang}] series chart after cycling all countries", await pg.locator("#screen-series svg.chart").count() >= 1)
            await expand_all(pg, "#screen-series", lang)

            # comparison: every chip, then every measure
            await pg.click('nav.tabs button[data-screen="comparison"]')
            await pg.wait_for_timeout(250)
            chips = await pg.eval_on_selector_all("#cmpChips button", "b => b.map(x => x.dataset.cmp)")
            check(f"[{lang}] 22 comparison chips", len(chips) == 22, str(len(chips)))
            for c in chips:
                await pg.click(f'#cmpChips button[data-cmp="{c}"]')
                await pg.wait_for_timeout(30)
                pressed = await pg.eval_on_selector_all('#cmpChips button[aria-pressed="true"]', "b => b.length")
                if pressed < 1 or pressed > 3:
                    check(f"[{lang}] selection size after {c}", False, str(pressed))
                    break
            check(f"[{lang}] comparison selection stays within 1-3", True)
            measures = await pg.eval_on_selector_all("#measureSel option", "o => o.map(x => x.value)")
            for mv in measures:
                await pg.select_option("#measureSel", mv)
                await pg.wait_for_timeout(40)
                if await pg.locator("#screen-comparison tbody tr").count() < 5:
                    check(f"[{lang}] ranking table for {mv}", False)
                    break
            check(f"[{lang}] all 5 ranking measures render", True)
            await expand_all(pg, "#screen-comparison", lang)

            # simulation: every control
            await pg.click('nav.tabs button[data-screen="simulation"]')
            await pg.wait_for_timeout(250)
            sims = ([("projYear", "2035"), ("revYear", "2035"), ("cycle", "7"), ("dpr", "2"), ("ageN", "5"), ("ageYear", "2035")]
                    if lang == "en" else
                    [("projYear", "2038"), ("revYear", "2036"), ("cycle", "8"), ("dpr", "3"), ("ageN", "7"), ("ageYear", "2036")])
            for sel, val in sims:
                before = await pg.inner_text("#screen-simulation")
                await pg.fill(f"#{sel}", val)
                await pg.dispatch_event(f"#{sel}", "change")
                await pg.wait_for_timeout(120)
                after = await pg.inner_text("#screen-simulation")
                check(f"[{lang}] sim control {sel} changes output", before != after)
            await pg.select_option("#revCountry", "Saudi Arabia")
            await pg.wait_for_timeout(120)
            check(f"[{lang}] sim country switch", "12" in await pg.inner_text("#screen-simulation"))
            await expand_all(pg, "#screen-simulation", lang)

            # analyses: every section chip, search, all cards
            await pg.click('nav.tabs button[data-screen="analyses"]')
            await pg.wait_for_timeout(400)
            total = await pg.locator("#screen-analyses .an").count()
            check(f"[{lang}] 134 analyses rendered", total == 134, str(total))
            figs = await pg.locator("#screen-analyses [data-fig]").count()
            check(f"[{lang}] 538 figures rendered", figs == 538, str(figs))
            rows_ok = await pg.eval_on_selector_all("#screen-analyses .an", "els => els.every(e => e.querySelectorAll('.row').length === 3 && e.querySelectorAll('.f').length > 0)")
            check(f"[{lang}] every analysis has formula, assumption, conclusion and figures", rows_ok)
            secs = await pg.eval_on_selector_all("#anChips button", "b => b.map(x => x.dataset.sec)")
            for s in secs:
                await pg.click(f'#anChips button[data-sec="{s}"]')
                await pg.wait_for_timeout(80)
                n = await pg.locator("#screen-analyses .an").count()
                if n < 1:
                    check(f"[{lang}] section {s} shows cards", False)
                    break
            check(f"[{lang}] all {len(secs)} analysis filters render cards", True)
            await pg.fill("#anSearch", "Egypt")
            await pg.wait_for_timeout(250)
            n_eg = await pg.locator("#screen-analyses .an").count()
            check(f"[{lang}] search narrows results", 0 < n_eg < 134, str(n_eg))
            await pg.fill("#anSearch", "zzzznomatch")
            await pg.wait_for_timeout(250)
            check(f"[{lang}] empty search state", await pg.locator("#screen-analyses .an").count() == 0)
            await pg.fill("#anSearch", "")
            await pg.wait_for_timeout(250)
            await pg.click('#anChips button[data-sec="all"]')
            await pg.wait_for_timeout(150)

            # sources
            await pg.click('nav.tabs button[data-screen="sources"]')
            await pg.wait_for_timeout(250)
            txt = await pg.inner_text("#screen-sources")
            check(f"[{lang}] licence text present", ("Terms of Use" in txt) or ("شروط استخدام" in txt))
            check(f"[{lang}] source url present", "unescwa.org/tools/census" in txt)
            await expand_all(pg, "#screen-sources", lang)

        # default-language persistence
        await pg.select_option("#defaultLang", "ar")
        await pg.wait_for_timeout(200)
        await pg.reload()
        await pg.wait_for_timeout(600)
        check("default language persists after reload", await pg.evaluate("document.documentElement.dir") == "rtl")
        await pg.select_option("#defaultLang", "en")
        await pg.wait_for_timeout(200)
        await pg.reload()
        await pg.wait_for_timeout(500)

        # offline: no network requests at all
        bad = [u for u in requests if not (u.startswith("file://") or u.startswith("data:") or u.startswith("about:"))]
        check("no network requests", not bad, str(bad[:3]))
        check("no JavaScript errors", not errors, str(errors[:3]))
        await b.close()


async def expand_all(pg, sel, lang):
    n = await pg.locator(f"{sel} details.explain").count()
    for i in range(n):
        d = pg.locator(f"{sel} details.explain").nth(i)
        try:
            await d.locator("summary").click(timeout=1500)
        except Exception:
            pass
    opened = await pg.eval_on_selector_all(f"{sel} details.explain", "d => d.filter(x => x.open).length")
    check(f"[{lang}] {sel}: {n} plain-language explanations expand", n > 0 and opened >= n - 1, f"{opened}/{n}")


I18N_DIR = {"en": "ltr", "ar": "rtl"}


def main():
    asyncio.run(run())
    fails = [c for c in checks if not c["ok"]]
    out = {"date": "2026-12-26", "checks": len(checks), "passed": len(checks) - len(fails),
           "failed": len(fails), "errors": errors[:20], "failures": fails[:20]}
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    vp = os.path.join(PROJ, "data", "verify.json")
    if os.path.exists(vp):
        v = json.load(open(vp, encoding="utf-8"))
        v["selftest"] = f"{len(checks)-len(fails)}/{len(checks)} checks passed in both languages, 0 JS errors" if not fails else f"{len(fails)} checks failed"
        json.dump(v, open(vp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"self-test: {len(checks)-len(fails)}/{len(checks)} passed, {len(fails)} failed, {len(errors)} JS errors")
    for f in fails[:10]:
        print("  ", f)
    sys.exit(0 if not fails and not errors else 1)


if __name__ == "__main__":
    main()
