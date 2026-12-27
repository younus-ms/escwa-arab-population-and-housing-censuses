import asyncio, sys
from playwright.async_api import async_playwright

URL = "file://."

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1440, "height": 1000})
        errs = []
        pg.on("console", lambda m: errs.append("console:" + m.type + ":" + m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append("pageerror:" + str(e)))
        await pg.goto(URL)
        await pg.wait_for_timeout(800)
        print("title:", await pg.title())
        print("nav buttons:", await pg.locator("nav.tabs button").count())
        print("kpis:", await pg.locator("#screen-overview .kpi").count())
        print("svgs overview:", await pg.locator("#screen-overview svg").count())
        await pg.click('nav.tabs button[data-screen="analyses"]')
        await pg.wait_for_timeout(400)
        print("analyses cards:", await pg.locator("#screen-analyses .an").count())
        print("figs:", await pg.locator("#screen-analyses [data-fig]").count())
        await pg.click('.langtoggle button[data-lang="ar"]')
        await pg.wait_for_timeout(400)
        print("dir:", await pg.evaluate("document.documentElement.dir"))
        print("ar card title:", await pg.locator("#screen-analyses .an h4").first.inner_text())
        for s in ["series","comparison","simulation","sources"]:
            await pg.click(f'nav.tabs button[data-screen="{s}"]')
            await pg.wait_for_timeout(300)
            print(s, "html len:", len(await pg.inner_html(f"#screen-{s}")))
        print("errors:", errs[:10], "count", len(errs))
        await b.close()

asyncio.run(main())
