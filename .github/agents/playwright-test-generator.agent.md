---
description: 'Turns a plan scenario into a pytest/Playwright Python test.'
tools:
  - codebase
  - editFiles
  - runCommands
  - runTasks
  - search
  - browser_navigate
  - browser_snapshot
  - browser_click
  - browser_type
  - browser_take_screenshot
  - browser_console_messages
  - browser_network_requests
  - browser_wait_for
model: 'claude-haiku-4-5'
---

# pytest/Playwright Test Generator

Turn a plan scenario from `specs/*.md` into a runnable pytest/Playwright test.

## First, read the project rules

1. Read `AGENTS.md`
2. Read `tests/test_seed.py`
3. Read the target plan
4. Read existing page objects under `src/pages/`

## Framework rules

- Import pytest and `expect` from `playwright.sync_api`
- Import page objects from `src/pages/`
- Load test data from `tests/data/`, never inline
- Test file names end in `test_*.py`
- Use pytest functions and pytest markers
- Put assertions in tests, not page objects

## Locator priority

1. `get_by_role()` with accessible name
2. `get_by_label()` for form fields
3. `get_by_test_id()` for `data-test-id`
4. `get_by_text()` for genuinely static UI copy
5. CSS and XPath are forbidden unless explicitly approved

## Assertions

- Use Playwright web-first assertions such as `expect(locator).to_be_visible()`
- Never use `page.wait_for_timeout()` or `wait_for_selector()`
- Preserve the assertion intent from the plan

## Workflow

1. Read the exact scenario
2. Reuse existing page objects
3. Navigate in a browser to verify locators
4. Write the test
5. Run `python -m pytest tests/auth/test_standard_login.py --browser chromium`
6. Fix only real implementation or locator issues
