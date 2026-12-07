import asyncio

from playwright.async_api import async_playwright

from humanpace import AsyncHuman


async def main() -> None:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto("https://duckduckgo.com")
        human = AsyncHuman(page, speed=1.2)
        await human.type("input[name=q]", "human typing for playwright\n")
        await asyncio.sleep(2)
        await browser.close()


asyncio.run(main())
