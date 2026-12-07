"""Record plain Playwright vs humanpace on the same page, then build docs/demo.gif.

python docs/make_demo.py      (needs ffmpeg)
"""

import pathlib
import subprocess
import tempfile

from playwright.sync_api import sync_playwright

from humanpace import Human

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = (ROOT / "examples" / "demo.html").as_uri()
SIZE = {"width": 480, "height": 300}


def record(tmp: pathlib.Path, name: str, label: str, script) -> pathlib.Path:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(
            viewport=SIZE, record_video_dir=str(tmp / name), record_video_size=SIZE
        )
        page = ctx.new_page()
        page.goto(PAGE + "#" + label)
        page.wait_for_timeout(500)
        script(page)
        page.wait_for_timeout(900)
        ctx.close()
        browser.close()
    return next((tmp / name).glob("*.webm"))


def plain(page):
    page.click("#name")
    page.type("#name", "Ada Lovelace", delay=50)
    page.click("#email")
    page.type("#email", "ada@example.com", delay=50)
    page.click("#go")


def human(page):
    h = Human(page, seed=7, speed=1.6, typo_rate=0.06, start=(420, 40))
    h.type("#name", "Ada Lovelace")
    h.type("#email", "ada@example.com")
    h.click("#go")


def main() -> None:
    with tempfile.TemporaryDirectory() as t:
        tmp = pathlib.Path(t)
        a, b = (
            record(tmp, "plain", "plain Playwright", plain),
            record(tmp, "human", "humanpace", human),
        )
        out = ROOT / "docs" / "demo.gif"
        flt = (
            "[0:v]fps=12[l];"
            "[1:v]fps=12[r];"
            "[l][r]hstack=inputs=2:shortest=0,split[s0][s1];"
            "[s0]palettegen=max_colors=96[p];[s1][p]paletteuse=dither=bayer:bayer_scale=4"
        )
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-loglevel",
                "error",
                "-i",
                str(a),
                "-i",
                str(b),
                "-filter_complex",
                flt,
                "-loop",
                "0",
                str(out),
            ],
            check=True,
        )
        print(out, out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
