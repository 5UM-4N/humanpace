"""Real browser tests against a local HTML page."""

import pytest

pytest.importorskip("playwright")
from playwright.async_api import async_playwright  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

from humanpace import AsyncHuman, Human  # noqa: E402

HTML = """<!doctype html><body style="margin:0">
<input id="name" style="position:absolute;left:300px;top:200px;width:200px;height:30px">
<button id="go" style="position:absolute;left:100px;top:300px;width:120px;height:40px">Go</button>
<div id="log"></div>
<script>
window.moves = 0; window.clicks = 0; window.points = [];
document.addEventListener('mousemove', e => { moves++; points.push([e.clientX, e.clientY]); });
document.getElementById('go').addEventListener('click', e => {
  clicks++; window.lastClick = [e.clientX, e.clientY];
});
</script></body>"""


def test_sync_click_and_type():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 800, "height": 500})
        page.set_content(HTML)
        h = Human(page, seed=1, speed=20, typo_rate=0.3, start=(5, 5))
        h.click("#go")
        assert page.evaluate("clicks") == 1
        x, y = page.evaluate("lastClick")
        assert 100 <= x <= 220 and 300 <= y <= 340
        assert page.evaluate("moves") >= 8  # a path, not a teleport
        h.type("#name", "Hello, World! typos fixed")
        assert page.input_value("#name") == "Hello, World! typos fixed"
        browser.close()


async def test_async_click_and_type():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 800, "height": 500})
        await page.set_content(HTML)
        h = AsyncHuman(page, seed=2, speed=20, typo_rate=0.3, start=(5, 5))
        await h.click("#go")
        assert await page.evaluate("clicks") == 1
        await h.type("#name", "async works too")
        assert await page.input_value("#name") == "async works too"
        await browser.close()
