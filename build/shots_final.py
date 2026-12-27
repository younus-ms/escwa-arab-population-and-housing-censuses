import asyncio
from playwright.async_api import async_playwright
URL="file://."
OUT="."
PLAN=[("01-overview-en","overview","en",True),("02-overview-ar","overview","ar",True),
      ("03-series-en","series","en",False),("04-series-ar","series","ar",False),
      ("05-comparison-en","comparison","en",False),("06-comparison-ar","comparison","ar",False),
      ("07-simulation-en","simulation","en",True),("08-simulation-ar","simulation","ar",True),
      ("09-analyses-en","analyses","en",False),("10-analyses-ar","analyses","ar",False),
      ("11-sources-en","sources","en",True),("12-sources-ar","sources","ar",True)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1440,"height":1000},device_scale_factor=1)
        await pg.goto(URL); await pg.wait_for_timeout(600)
        for name,screen,lang,full in PLAN:
            await pg.click(f'.langtoggle button[data-lang="{lang}"]'); await pg.wait_for_timeout(350)
            await pg.click(f'nav.tabs button[data-screen="{screen}"]'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"{OUT}/{name}.png", full_page=full)
        await b.close()
asyncio.run(main())
