# Playwright

Drive a real browser: open pages, click, fill in forms and read page snapshots.

**Runs locally:** `npx -y @playwright/mcp@latest`

## Notes

Needs Node.js 20 or newer (`npx`). The first start downloads the package; Playwright may ask to
install a browser.

It opens a visible Chrome window. To change that, edit the server under **Settings → MCP servers**
and add to its command:

- `--browser firefox` uses another browser: `chrome`, `firefox`, `webkit` or `msedge`.
- `--headless` hides the window.
- `--isolated` keeps the browser profile in memory. By default sign-ins are kept in a profile for
  each project folder, which only one browser can use at a time, so add this to run several
  sessions in the same folder.

Upstream: <https://github.com/microsoft/playwright-mcp>
