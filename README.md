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
requirements.md   # Product behavior and acceptance criteria
specs/            # Human-readable test plans
.github/
  workflows/      # CI and setup workflows
  agents/         # Planner, Generator, and Healer instructions
```

## Architecture: From Requirements to Implementation

This repository implements browser tests, not the application being tested. Requirements describe expected user-visible behavior. The plan and tests turn those requirements into repeatable checks.

```text
requirements.md
      |
      v
Gap analysis
Compare requirements with existing plans and automated tests
      |
      v
Planner agent
.github/agents/playwright-test-planner.agent.md
      |
      v
Test plan Markdown in specs/<feature-name>.md
      |
      v
Generator agent reads plan scenarios
      |
      +----------------------+----------------------+
      v                      v                      v
Page Objects             Test data              pytest tests
src/pages/               tests/data/            tests/
      +----------------------+----------------------+
                             |
                             v
                 Playwright tests run locally
                             |
                             v
             HTML report and GitHub Actions CI
                  Chromium, Firefox, WebKit
```

### End-to-end workflow

1. **Record requirements.** Add or update user-visible behaviors and acceptance criteria in [requirements.md](./requirements.md). Keep requirements focused on what a user should observe, not how the UI is implemented.
2. **Find the gaps.** Compare each acceptance criterion with existing scenarios in `specs/` and automated coverage in `tests/`. Record which requirements have no plan or test yet. This comparison is a review step; it is not automatically run by the Planner agent.
3. **Generate a test plan.** For uncovered requirements, invoke the Planner agent using its instructions in [.github/agents/playwright-test-planner.agent.md](./.github/agents/playwright-test-planner.agent.md). It explores an approved non-production app environment and writes a numbered Markdown plan to `specs/<feature-name>.md`. It does not write test code. Review the generated scenarios against the requirements before implementation.
4. **Implement the plan.** Use the Generator agent instructions in [.github/agents/playwright-test-generator.agent.md](./.github/agents/playwright-test-generator.agent.md) to implement scenarios as pytest tests under `tests/`. Reuse page objects in `src/pages/`, shared setup in `conftest.py` or `src/fixtures/`, and inputs from `tests/data/`. The tests assert user-visible outcomes with Playwright's `expect`.
5. **Run and review.** Run the tests locally in the target browser. pytest writes the HTML report to `pytest-report.html`. Fix implementation or locator issues without weakening the requirement's assertions.
6. **Run in CI.** GitHub Actions runs the suite on Chromium, Firefox, and WebKit for pushes and pull requests.

For example, `requirements.md` defines five login acceptance criteria. [specs/saucedemo-login.md](./specs/saucedemo-login.md) turns them into five scenarios, while [tests/auth/test_standard_login.py](./tests/auth/test_standard_login.py) currently automates the successful-login scenario. The other four plan scenarios are gaps in automated coverage and can be implemented from the plan.

Keep the responsibilities separate: `requirements.md` explains **what users need**, the gap review identifies **what is not yet planned or tested**, the Planner agent creates a Markdown plan explaining **what to verify**, page objects and fixtures define **how to interact and set up**, and pytest tests perform the checks.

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
