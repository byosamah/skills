---
name: webapp-testing
description: Toolkit for interacting with and testing local web applications using agent-browser CLI. Supports verifying frontend functionality, debugging UI behavior, capturing browser screenshots, and viewing browser logs.
license: Complete terms in LICENSE.txt
context: fork
---

# Web Application Testing with agent-browser

Use `agent-browser` CLI for all browser automation. No Python scripts needed.

## Core Workflow

```bash
# 1. Open a page
agent-browser open http://localhost:3000

# 2. Get interactive elements with refs
agent-browser snapshot -i

# 3. Interact using refs
agent-browser click @e2
agent-browser fill @e3 "test@example.com"

# 4. Take screenshots
agent-browser screenshot ~/Desktop/test.png
```

## Key Commands

| Command | Description |
|---------|-------------|
| `open <url>` | Navigate to URL |
| `snapshot -i` | List interactive elements with refs (`@e1`, `@e2`...) |
| `snapshot -ic` | Compact view (removes empty elements) |
| `click @ref` | Click element by ref |
| `fill @ref "text"` | Clear and fill input |
| `type @ref "text"` | Type into element (appends) |
| `screenshot [path]` | Capture screenshot |
| `screenshot -f [path]` | Full page screenshot |
| `console` | View console logs (check for JS errors) |
| `errors` | View page errors |
| `wait <ms>` | Wait milliseconds |
| `wait <selector>` | Wait for element |

## Testing Pattern

```bash
# 1. Navigate
agent-browser open http://localhost:3000

# 2. Screenshot initial state
agent-browser screenshot ~/Desktop/01_initial.png

# 3. Check for JS errors
agent-browser console
agent-browser errors

# 4. Get interactive elements
agent-browser snapshot -i

# 5. Interact (using refs from snapshot)
agent-browser fill @e1 "user@test.com"
agent-browser fill @e2 "password123"
agent-browser click @e3

# 6. Screenshot result
agent-browser screenshot ~/Desktop/02_after_action.png

# 7. Verify persistence (reload and check)
agent-browser reload
agent-browser screenshot ~/Desktop/03_after_reload.png
```

## Session Management

Use `--session` to maintain state across commands:

```bash
# All commands in same session share browser state
agent-browser --session test1 open http://localhost:3000
agent-browser --session test1 fill @e1 "email"
agent-browser --session test1 click @e2

# Close session when done
agent-browser --session test1 close
```

## Debugging

```bash
# See browser window (not headless)
agent-browser --headed open http://localhost:3000

# Check console for JS errors
agent-browser console

# Check network failures
agent-browser errors

# View all requests
agent-browser network requests
```

## Starting Servers

If server isn't running, use the helper script:

```bash
python scripts/with_server.py --server "npm run dev" --port 3000 \
  -- agent-browser open http://localhost:3000
```

## Legacy Playwright Scripts

Python Playwright scripts still work if needed. See `examples/` folder:
- `element_discovery.py` - DOM inspection patterns
- `static_html_automation.py` - Local HTML testing
- `console_logging.py` - Console monitoring

---

## Learned Rules (Added: 2026-01-05)

### From User Corrections - ULTRATHINK Testing

The following patterns were learned from bugs found manually that automated testing missed:

**Console & Network Monitoring (CRITICAL):**
- ALWAYS set up console error monitoring before testing: `page.on('console', ...)`
- ALWAYS set up network failure monitoring: `page.on('response', ...)` for 4xx/5xx
- Check console after EVERY action - JavaScript errors are bugs

**Data Persistence Verification (CRITICAL):**
- After saving data, ALWAYS refresh the page and verify data persisted
- Never assume save worked just because the UI updated
- Screenshot before, after action, and after refresh to compare

**Drag-and-Drop Testing:**
- Test that drag-and-drop actually reorders items
- ALWAYS click save after reordering
- ALWAYS refresh and verify new order persisted
- If order reverts after refresh, this is a MAJOR BUG

**Form Testing Deep Dive:**
- Test empty submission (validation should fire)
- Test invalid data (should be rejected)
- Test special characters (`<script>`, quotes, emojis)
- Test very long text
- After save, refresh and verify data persisted

**Click EVERY Interactive Element:**
- Don't just check if elements exist - click them
- Verify each button does something
- Verify each link navigates correctly
- Verify each form submits successfully

**Edge Case Testing:**
- Test with 0 items (empty state)
- Test with 1 item
- Test rapid clicking (multiple fast clicks)
- Test back button behavior