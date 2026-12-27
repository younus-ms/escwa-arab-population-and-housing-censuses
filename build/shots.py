import asyncio
from playwright.async_api import async_playwright
URL="file://."
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1440,"height":1000},device_scale_factor=1)
        await pg.goto(URL); await pg.wait_for_timeout(600)
        for lang in ["en","ar"]:
            await pg.click(f'.langtoggle button[data-lang="{lang}"]'); await pg.wait_for_timeout(400)
            for s in ["overview","series","comparison","simulation","analyses","sources"]:
                await pg.click(f'nav.tabs button[data-screen="{s}"]'); await pg.wait_for_timeout(350)
                # expand explanations for at least one screenshot pass
                await pg.screenshot(path=f".{s}-{lang}.png", full_page=(s in ("overview","simulation","sources")))
        await b.close()
asyncio.run(main())
