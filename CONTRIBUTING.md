# Contributing

Thanks for stopping by. Small pull requests are the best kind.

1. Fork, then `pip install -e ".[dev]" && playwright install chromium`
2. Make your change. Keep it small and readable; this library is meant to fit in your head.
3. `pytest` and `ruff check .` and `ruff format .` should pass
4. Open a PR and say what it does in a sentence or two

Good places to start: issues labelled `good first issue`. Not sure about something? Open an issue or a draft PR and ask.

Rules of thumb:
- Planning code goes in `plan.py` (pure, no browser, easy to test). Playwright calls go in `driver.py`.
- New behaviour needs a test. Randomness takes a `random.Random`, so tests can be seeded.
- Python 3.10+ must keep working.

AI-assisted PRs are welcome. Please read and run what you submit, and keep the diff focused.

Be kind in issues and reviews.
