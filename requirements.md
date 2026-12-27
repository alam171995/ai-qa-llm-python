# Requirements

## Purpose

Define the expected user-visible behavior for automated testing of the SauceDemo login flow. These requirements describe what the browser tests should verify, not how the application is implemented.

## Login requirements

1. **Successful login:** A user with valid standard-user credentials can log in and reaches the inventory page, where the Products title is visible.
2. **Locked account:** A locked-out user cannot log in and sees the account lockout message.
3. **Missing username:** Submitting the login form without a username shows the required-username message and does not open inventory.
4. **Missing password:** Submitting the login form without a password shows the required-password message and does not open inventory.
5. **Invalid credentials:** Submitting an unknown username is rejected with the invalid-credentials message and does not open inventory.

## Acceptance

- Each requirement is represented by an independent scenario in a test plan under `specs/`.
- Each planned scenario has an automated pytest test under `tests/`.
- Tests verify observable outcomes using Playwright web-first assertions.
