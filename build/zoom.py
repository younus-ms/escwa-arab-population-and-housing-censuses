import asyncio
from playwright.async_api import async_playwright
URL="file://."
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1440,"height":1000},device_scale_factor=2)
        await pg.goto(URL); await pg.wait_for_timeout(500)
        await pg.click('.langtoggle button[data-lang="ar"]'); await pg.wait_for_timeout(400)
        cards = pg.locator("#screen-overview .card")
        await cards.nth(1).screenshot(path=".")
        await cards.nth(2).screenshot(path=".")
        await pg.click('.langtoggle button[data-lang="en"]'); await pg.wait_for_timeout(300)
        await pg.click('nav.tabs button[data-screen="comparison"]'); await pg.wait_for_timeout(400)
        await pg.locator("#screen-comparison .card").nth(0).screenshot(path=".")
        await pg.click('.langtoggle button[data-lang="ar"]'); await pg.wait_for_timeout(400)
        await pg.locator("#screen-comparison .card").nth(0).screenshot(path=".")
        await b.close()
asyncio.run(main())
