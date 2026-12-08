# humanpace: human-like mouse movement and typing for Playwright (Python)

humanpace moves the mouse along curved paths and types with a natural rhythm in Playwright for Python. It works with the sync and async APIs and has one dependency. If you came looking for a ghost-cursor style library for Python Playwright, this is it, and it also types.

![plain Playwright vs humanpace](docs/demo.gif)

Left: plain Playwright teleports the cursor and types at a fixed beat. Right: humanpace curves the path, eases in and out, varies the keystroke rhythm and fixes its own typos.

## Quickstart

```bash
pip install humanpace
playwright install chromium
```

```python
from humanpace import Human

human = Human(page, seed=1, typo_rate=0.03)  # page = any Playwright sync Page
human.type("#email", "ada@example.com")  # moves, clicks inside the field, types
human.click("text=Join")
```

Async: `from humanpace import AsyncHuman` and `await` the same calls.

## What you get

- Curved mouse paths (cubic Bezier), smooth ease in/out, light hand tremor, occasional overshoot and correction on long moves
- Move time follows Fitts's law: far or small targets take longer
- Click lands on a random point inside the element, biased to the middle, never on the edge
- Typing rhythm varies per key: alternating hands are faster, repeated keys slower, shift and symbols cost extra
- Pauses at spaces, commas, sentence ends and newlines, plus the odd moment of thought
- Optional typos on neighbouring keys that get noticed and backspaced; the final text is always exactly what you asked for
- `seed` makes a run reproducible; `speed` scales everything

## Options

`Human(page, **options)` / `AsyncHuman(page, **options)`

| Option | Default | Meaning |
|---|---|---|
| `seed` | `None` | Fixed seed for identical paths and timings every run |
| `speed` | `1.0` | 0.5 slow, 2.0 twice as fast, 20 for quick tests |
| `wpm` | `55` | Typing speed at `speed=1` |
| `typo_rate` | `0.0` | Chance per letter of a corrected typo (try `0.02` to `0.05`) |
| `overshoot` | `True` | Long moves may overshoot slightly and come back |
| `start` | random | Where the cursor is assumed to start, `(x, y)` |

Methods: `click(target)`, `type(target, text, click=True)`, `move_to(x, y)`. `target` is a selector or a Playwright `Locator`.

The planning code is plain functions with no browser (`mouse_path`, `typing_plan`, `click_point`), so you can reuse it with other tools. See `src/humanpace/plan.py`.

## Why

Playwright's `page.mouse.move()` jumps in a straight line and `page.type()` hits every key on the same beat. That looks wrong in product demos and screen recordings, and it hides bugs that only show up with real pacing, like hover menus and debounced inputs. humanpace fixes the pacing without making you write your own Bezier or Fitts's law code.

[ghost-cursor](https://github.com/Xetera/ghost-cursor) and its ports do great mouse paths for Puppeteer. humanpace is Python and Playwright first, has no extra math dependencies, and adds human typing (a typing simulator with corrected typos), which the cursor libraries leave out.

## Use it responsibly

Use it for demos, tests, screen recordings and accessibility of your own sites. Respect each site's terms of service and robots rules.

## Develop

```bash
pip install -e ".[dev]" && playwright install chromium
pytest && ruff check .
python docs/make_demo.py   # rebuild the GIF (needs ffmpeg)
```

See [CONTRIBUTING.md](CONTRIBUTING.md). MIT licensed.
