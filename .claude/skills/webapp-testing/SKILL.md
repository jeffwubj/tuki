---
name: webapp-testing
description: Test local web applications with Playwright or existing browser tests. Verify user actions, rendered state, console errors and responsive behavior, with owned server lifecycle management.
license: Complete terms in LICENSE.txt
---

# Web Application Testing

Adapted from Anthropic's Playwright workflow; provenance: [UPSTREAM.md](UPSTREAM.md).
Prefer the project's existing test runner and fixtures. Check available tooling before
choosing Python Playwright or another browser runner. Preserve existing user sessions.

## Workflow

1. Recover the target page, behavior and acceptance condition from the task/project.
   Continue authorized local work without repeating design approval.
2. If a server already exists, verify its identity and use it directly. Otherwise use
   `scripts/with_server.py --help`, resolving the path relative to this skill directory.
3. Navigate with a timeout, inspect the rendered DOM and discover selectors. Prefer
   role/label selectors. Use locator assertions or the relevant response/UI state for
   readiness. Mandatory `networkidle` can stall on polling or streaming connections.
4. Perform the requested action and assert its result and relevant error/empty states.
   Screenshots alone do not prove interaction success. Inspect console errors and the
   relevant responsive/keyboard states.
5. Report actual results. Missing browser tools allow local build/unit checks to
   continue, but those checks cannot substitute for claimed browser results.

## Server lifecycle

Run from the application directory; replace `<skill-dir>` with this skill's location:

```bash
python <skill-dir>/scripts/with_server.py \
  --server "npm run dev -- --host 127.0.0.1" --port 5173 \
  --command-timeout 180 -- python your_browser_test.py
```

Repeat `--server` and `--port` for multiple servers. The helper refuses occupied ports,
preserves the test exit code, keeps server logs outside the repo and stops its owned
process trees. TCP readiness is only startup evidence: still assert UI readiness.
Inspect helper source when auditing/customizing; ordinary use can start with `--help`.
Do not include credentials from logs in reports.

## Playwright pattern

```python
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    try:
        page = browser.new_page()
        page.goto('http://127.0.0.1:5173', wait_until='domcontentloaded', timeout=30000)
        # Replace with a locator discovered in the actual page.
        expect(page.get_by_role('heading', name='Projects')).to_be_visible()
        # Perform the action, then assert its result.
    finally:
        browser.close()
```

The `examples/` directory illustrates element discovery, static HTML and console logs.
Use targeted assertions instead of fixed sleeps or mandatory network idleness.
[Playwright readiness guidance](https://playwright.dev/python/docs/api/class-page#page-wait-for-load-state).
