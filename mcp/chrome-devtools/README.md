# Chrome DevTools

Debug pages in Chrome: performance traces, network requests, console messages and automation.

**Runs locally:** `npx -y chrome-devtools-mcp@latest --isolated --no-usage-statistics --no-performance-crux`

## Notes

Needs Node.js 20.19+, 22.12+ or 23+ (`npx`), and a current stable Google Chrome. The first start
downloads the package; Chrome opens in its own window once an agent uses a browser tool.

Girard's built-in browser tools already give agents Chrome DevTools in the canvas. Add this server
when they should work in real Chrome instead.

The entry sets three options. To undo one, edit the server under **Settings → MCP servers** and
remove it from the command:

- `--isolated` gives each session a temporary Chrome profile, so sessions can run side by side.
  Sign-ins are lost when Chrome closes. Without it, sessions share one lasting profile, which only
  one Chrome can use at a time.
- `--no-usage-statistics` stops the server sending usage statistics to Google.
- `--no-performance-crux` stops performance traces sending page URLs to Google's CrUX API. Traces
  then have no real-user data.

Upstream: <https://github.com/ChromeDevTools/chrome-devtools-mcp>
