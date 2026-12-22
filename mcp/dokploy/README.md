# Dokploy

Projects, applications, databases, domains and deployments on a self-hosted Dokploy server.

**Runs locally:** `npx -y @dokploy/mcp`

## Secrets

Girard keeps these in the system keychain.

- **Server URL** (`DOKPLOY_URL`) — Your Dokploy server's address, such as `https://dokploy.example.com`.
- **API key** (`DOKPLOY_API_KEY`) — An API key from your Dokploy profile (**Settings → Profile → API/CLI**).
  The agents get the access its user has. [How to generate one](https://docs.dokploy.com/docs/api).

## Notes

Needs Node.js 18+ (`npx`) and a running Dokploy server.

The server exposes the whole Dokploy API, about 600 tools, which can slow agents down. To load
fewer, edit the server under **Settings → MCP servers** and set the env var `DOKPLOY_TOOL_PRESET`
to `minimal`, `core`, `deploy`, `databases` or `git`, or list the tags to load in
`DOKPLOY_ENABLED_TAGS`.

`DOKPLOY_REDACT_ENV` is on by default, so env vars, compose files, passwords and tokens are hidden
from API responses before they reach the agents. Set it to `false` only if they need the raw values.

Upstream: <https://github.com/Dokploy/mcp>
