# GitHub

Repositories, issues, pull requests, Actions and code search on GitHub.

**Remote server:** `https://api.githubcopilot.com/mcp/`

## Secrets

Girard keeps these in the system keychain.

- **Personal access token** (`Authorization`) — A fine-grained or classic GitHub token, sent as a Bearer token. Give it only the repositories and scopes the agents need. [Get one](https://github.com/settings/personal-access-tokens/new).

## Notes

GitHub's hosted server, so there is nothing to install. It takes a personal access token; Girard adds
the `Bearer ` prefix for you. Agents can only do what the token's permissions allow.

To let agents read but not change anything, edit the server under **Settings → MCP servers** and
make its URL `https://api.githubcopilot.com/mcp/readonly`.

Upstream: <https://github.com/github/github-mcp-server>
