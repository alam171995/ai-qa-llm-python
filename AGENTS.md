# Project rules for AI agents

You are working in a Playwright Python automation project using pytest.

## Stack

- Python 3.10+
- Playwright for Python
- Test runner: pytest
- Reporter: pytest-html (`pytest-report.html`)
- CI: GitHub Actions, sharded

## Folder structure

- `src/pages/` — Page Object classes
- `src/fixtures/` — pytest fixtures and shared setup
- `src/utils/` — Pure helpers, no test logic
- `tests/` — pytest test files, mirroring app URL structure
- `tests/data/` — JSON/CSV test data
- `specs/` — Planner output (Markdown plans)

## Coding conventions

- Import pytest and Playwright fixtures such as `page`
- Load JSON test data from `tests/data/` or session fixtures
- Use pytest test functions and markers
- One logical assertion group per test
- File names: kebab-case (`test_add_to_cart.py`)

## Locator priority (STRICT — do not deviate)

1. `get_by_role()` with accessible name
2. `get_by_label()` for form fields
3. `get_by_test_id()` (attribute is `data-test-id`)
4. `get_by_text()` only for genuinely static UI text
5. CSS/XPath are forbidden unless approved in a PR

## Page Object contract

- One class per page, extending `BasePage`
- Constructor takes `page` only
- All locators are declared in the constructor and are not reassigned
- Action methods return `None` or the next page object
- No `expect()` calls inside page objects — assertions belong in tests
- No business logic in tests — put it in page objects or helpers

## Assertion rules

- Web-first assertions only (`expect(locator).to_be_visible()`)
- No `page.wait_for_timeout()` — ever
- No `wait_for_selector()` — use locator auto-waiting
- Custom timeouts only when justified in a comment

## When adding a test

- Mirror the app URL structure inside `tests/`
- Reuse existing page objects
- Load test data from `tests/data/`, not inline
- Mark tests with `@pytest.mark.smoke`, `@pytest.mark.regression`, or `@pytest.mark.critical`
- Run tests against Chromium, Firefox, and WebKit

## Forbidden

- Do not skip or comment out failing tests to make CI green
- Do not use `page.evaluate()` unless there is no MCP tool alternative
- Do not commit `.env`, credentials, `storage-state.json`, or auth tokens
- Do not modify `pyproject.toml` dependencies without asking
- Do not add new Python dependencies without asking
- Do not use `page.pause()` in committed code
