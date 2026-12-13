# Playwright Test Automation Framework

Python, Playwright and pytest UI automation for [SauceDemo](https://www.saucedemo.com/).

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
python -m pytest
```

On Windows activate with `.venv\Scripts\activate`.

## Architecture

- `pages/login.py`: Page Object Model encapsulating locators and login actions.
- `tests/conftest.py`: reusable fixture with isolated browser contexts provided by pytest-playwright.
- `tests/test_login.py`: successful login, invalid password and locked-out account.
- `pytest.ini`: base URL and failure diagnostics.
- `.github/workflows/tests.yml`: CI on pushes and pull requests.

Only public demo credentials are used. Assertions automatically retry via Playwright.

## Debugging

Run `python -m pytest --headed` to watch the browser. Screenshots and traces are retained on failure in `test-results/`. Inspect a trace using `python -m playwright show-trace path/to/trace.zip`. CI uploads diagnostics and JUnit results.

## Scope

This is a starter portfolio project focused on login behavior. Live execution status should be checked in the Actions tab.
