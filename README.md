# AI QA LLM

A Playwright for Python browser automation project using pytest. The suite currently covers the SauceDemo login and inventory flow and uses reusable page objects, JSON test data, and pytest HTML reports.

## Technology

- Python 3.10+
- Playwright for Python
- pytest
- pytest-playwright
- pytest-html
- pytest-xdist
- GitHub Actions

## Project Structure

```text
src/
  fixtures/       # Shared pytest fixtures
  pages/          # Page Object classes
  utils/          # Pure helper functions
tests/
  auth/           # Authentication tests
  data/           # JSON and CSV test data
  test_seed.py    # Basic login page smoke test
specs/            # Human-readable test plans
.github/
  workflows/      # CI and setup workflows
```

## Architecture: From Requirements to Test Code

This repository implements browser tests, not the application being tested. A requirement is translated into observable browser behavior, then into a test plan and executable pytest test.

```text
Requirement or feature request
            |
            v
Test plan in specs/
  - scenarios, preconditions, expected results
            |
            v
Test data in tests/data/       Page Objects in src/pages/
  - reusable input values        - locators and browser actions
            \                         /
             \                       /
              v                     v
                 pytest test in tests/
                 - arrange, act, assert
                         |
                         v
               Playwright browser run
                         |
             +-----------+-----------+
             |                       |
             v                       v
       HTML test report      GitHub Actions
                              Chromium, Firefox,
                              and WebKit
```

### How a change moves through the project

1. **Capture the requirement.** Describe what a user should be able to do and what visible result proves it worked. Keep scenarios focused on observable behavior rather than internal implementation.
2. **Write the test plan.** Document the target, preconditions, steps, expected results, and edge cases in `specs/`. For example, [specs/saucedemo-login.md](./specs/saucedemo-login.md) describes the login scenarios.
3. **Prepare reusable inputs and browser actions.** Store shared test values in `tests/data/` and put page-specific locators and actions in `src/pages/`. Pytest fixtures in `conftest.py` provide shared data; `src/fixtures/` is for reusable page fixtures.
4. **Implement the test.** Add a pytest test under `tests/` that follows the plan: navigate and act through page objects, then assert user-visible outcomes with Playwright's `expect`. For example, [tests/auth/test_standard_login.py](./tests/auth/test_standard_login.py) checks that a standard user reaches inventory.
5. **Run and review.** Run the test locally in the target browser. pytest writes the HTML report to `pytest-report.html`.
6. **Run in CI.** GitHub Actions runs the suite on Chromium, Firefox, and WebKit for pushes and pull requests. A failure identifies which browser and test did not meet the expected behavior.

Keep the layers separate: plans explain **what** to verify, page objects explain **how** to interact with a page, fixtures and data provide **reusable setup**, and tests connect those pieces and verify outcomes.

## Prerequisites

- Python 3.10 or newer
- A supported shell or terminal
- Internet access for the application under test and Playwright browser downloads

## Setup

Create and activate a virtual environment:

### Windows PowerShell

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

### macOS or Linux

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the Python dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Install the Playwright browsers:

```bash
python -m playwright install --with-deps
```

The `--with-deps` option installs operating-system dependencies and may require administrator or root privileges.

## Running Tests

Run the complete suite in Chromium:

```bash
python -m pytest --browser chromium
```

Run against Firefox or WebKit:

```bash
python -m pytest --browser firefox
python -m pytest --browser webkit
```

Run a specific test file:

```bash
python -m pytest tests/auth/test_standard_login.py --browser chromium
```

Run tests in parallel:

```bash
python -m pytest --browser chromium -n 2
```

Run tests by marker:

```bash
python -m pytest -m smoke --browser chromium
python -m pytest -m "smoke or critical" --browser chromium
```

## Test Reports

pytest-html generates a self-contained report by default:

```text
pytest-report.html
```

Open it in a browser after a test run.

## Pytest Markers

- `smoke` — quick smoke coverage
- `regression` — broader regression coverage
- `critical` — critical business coverage

## Test Data

Test data is stored under `tests/data/`. The session fixture in `conftest.py` loads `users.json` and exposes it as the `users` fixture.

Do not commit real credentials, `.env` files, authentication state, storage state, or API tokens.

## Writing Tests

- Place test files under `tests/`, mirroring the application URL structure.
- Use kebab-case file names, such as `test_add_to_cart.py`.
- Put reusable page interactions in `src/pages/`.
- Add locators in page object constructors and never reassign them.
- Use the locator priority:
  1. `page.get_by_role()` with an accessible name
  2. `page.get_by_label()` for form fields
  3. `page.get_by_test_id()` for `data-test-id`
  4. `page.get_by_text()` for static text
- Do not use CSS or XPath unless approved in a pull request.
- Use Playwright web-first assertions from `playwright.sync_api.expect`.
- Keep assertions in tests, not page objects.
- Load reusable values from `tests/data/` instead of inline test data.
- Tag tests with `@pytest.mark.smoke`, `@pytest.mark.regression`, or `@pytest.mark.critical`.
- Do not use `page.wait_for_timeout()` or `page.wait_for_selector()`.

## CI

GitHub Actions runs the suite against Chromium, Firefox, and WebKit on pushes and pull requests. The workflow installs dependencies and browsers, then runs pytest with two parallel workers.
