# Issues to open (good first issue drafts)

Not opened yet. Label each `good first issue`.

## 1. Selenium adapter

Add a driver that walks the same plans with Selenium ActionChains / send_keys. Plans live in plan.py, so this is only a thin driver.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 2. pyppeteer / nodriver adapter

Same idea for pyppeteer or nodriver: a third driver class reusing mouse_path and typing_plan.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 3. Keyboard layouts (QWERTZ, AZERTY, Dvorak)

The typo neighbour map and hand split are QWERTY-only. Make the layout a parameter.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 4. Scroll with easing

Add human.scroll(dy) that scrolls in eased wheel steps instead of one jump. Include a plan function and tests.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 5. Drag and drop

Add human.drag(source, target): press, curved move, release, using mouse_path.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 6. Hover helper

human.hover(target) that moves to a random point inside the element without clicking.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 7. Double click and right click

Add double_click and a context-menu click with realistic gap between clicks.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 8. More examples

Add examples for form filling, search boxes and recording a video with Playwright's record_video_dir.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 9. Fatigue option

Slowly lower typing speed and raise error rate over a long text. Pure function in plan.py with tests.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 10. Type into contenteditable and iframes

Check typing works in contenteditable elements and iframes; add tests and docs.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 11. Per-call overrides

Let click/type take speed= and typo_rate= for one call without changing the instance.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 12. Mouse path debug plot

A small script that plots a planned path and key delay histogram with matplotlib (optional extra).

Hints: see CONTRIBUTING.md; add a test in tests/.

## 13. Test on Firefox and WebKit

Run the browser tests on all three engines in CI and fix anything that differs.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 14. Use the real cursor position

Track the position across page.mouse calls made outside humanpace so paths start where the cursor really is.

Hints: see CONTRIBUTING.md; add a test in tests/.

## 15. Type hints strictness

Turn on mypy in CI and fix the findings; keep Python 3.9 support.

Hints: see CONTRIBUTING.md; add a test in tests/.

