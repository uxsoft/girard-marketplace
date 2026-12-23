# Girard Marketplace

Ready-made [MCP](https://modelcontextprotocol.io) server setups, agent CLI plugins and Agent Skills
for [Girard](https://github.com/uxsoft/girard). Girard's **Settings → Marketplace** tab lists every entry
here. Click **Add** on a server, fill in any keys it asks for, and the server is given to Claude Code,
Codex and Copilot CLI in your next session. Click **Add** on a plugin, pick the CLIs, and Girard
installs it with each one's own plugin manager. Click **Add** on a skill and Girard copies it into
its global skills at the latest release, then offers **Update** when a newer one is published.

Girard keeps a shallow clone of this repository in `~/.girard/marketplace` and updates it when you
open the tab, so an entry merged here shows up without a Girard release.

## Servers

| | Server | Kind | Needs |
|---|---|---|---|
| <img src="mcp/github/icon.svg" width="20"> | [GitHub](mcp/github) | Remote | Personal access token |
| <img src="mcp/context7/icon.svg" width="20"> | [Context7](mcp/context7) | Remote | Optional API key |
| <img src="mcp/playwright/icon.svg" width="20"> | [Playwright](mcp/playwright) | Local | Node.js |
| <img src="mcp/chrome-devtools/icon.svg" width="20"> | [Chrome DevTools](mcp/chrome-devtools) | Local | Node.js, Chrome |
| <img src="mcp/sequential-thinking/icon.svg" width="20"> | [Sequential Thinking](mcp/sequential-thinking) | Local | Node.js |
| <img src="mcp/atlassian/icon.svg" width="20"> | [Atlassian](mcp/atlassian) | Remote | OAuth sign-in |
| <img src="mcp/linear/icon.svg" width="20"> | [Linear](mcp/linear) | Remote | OAuth sign-in |
| <img src="mcp/notion/icon.svg" width="20"> | [Notion](mcp/notion) | Remote | OAuth sign-in |
| <img src="mcp/sentry/icon.svg" width="20"> | [Sentry](mcp/sentry) | Remote | OAuth sign-in |
| <img src="mcp/figma/icon.svg" width="20"> | [Figma](mcp/figma) | Remote | OAuth sign-in |
| <img src="mcp/fetch/icon.svg" width="20"> | [Fetch](mcp/fetch) | Local | uv |
| <img src="mcp/brave-search/icon.svg" width="20"> | [Brave Search](mcp/brave-search) | Local | Node.js, API key |
| <img src="mcp/exa/icon.svg" width="20"> | [Exa](mcp/exa) | Remote | Optional API key |
| <img src="mcp/postgres/icon.svg" width="20"> | [Postgres](mcp/postgres) | Local | uv, connection URI |
| <img src="mcp/sqlite/icon.svg" width="20"> | [SQLite](mcp/sqlite) | Local | uv, database path |
| <img src="mcp/supabase/icon.svg" width="20"> | [Supabase](mcp/supabase) | Remote | OAuth sign-in |
| <img src="mcp/stripe/icon.svg" width="20"> | [Stripe](mcp/stripe) | Remote | OAuth sign-in |
| <img src="mcp/dokploy/icon.svg" width="20"> | [Dokploy](mcp/dokploy) | Local | Node.js, server URL, API key |
| <img src="mcp/interactive-brokers/icon.svg" width="20"> | [Interactive Brokers](mcp/interactive-brokers) | Remote | OAuth sign-in |
| <img src="mcp/zword/icon.svg" width="20"> | [Zword](mcp/zword) | Local | zword-mcp, store and samples folders |

## Plugins

| | Plugin | CLIs | Needs |
|---|---|---|---|
| <img src="plugins/unreal-engine/icon.svg" width="20"> | [Unreal Engine](plugins/unreal-engine) | Claude Code | Unreal Editor with its MCP server |

## Skills

| | Skills | Follows | Needs |
|---|---|---|---|
| <img src="skills/archify/icon.svg" width="20"> | [Archify](skills/archify) | Releases | Node.js |

## Adding a server

Each server is a folder under `mcp/`. The folder name is the server's id in Girard, made of lowercase
letters, digits and `-`.

```
mcp/<id>/
  mcp.json    how Girard starts or reaches the server
  icon.svg    a square icon, under 256 KiB, without scripts or embedded images
  README.md   what it does, what it needs, where to get keys
```

`mcp.json` follows [`schema/mcp.schema.json`](schema/mcp.schema.json):

```json
{
  "$schema": "../../schema/mcp.schema.json",
  "name": "Brave Search",
  "description": "Web, news, image and local search with the Brave Search API.",
  "homepage": "https://github.com/brave/brave-search-mcp-server",
  "kind": "stdio",
  "command": "npx",
  "args": ["-y", "@brave/brave-search-mcp-server"],
  "secrets": [
    {
      "name": "BRAVE_API_KEY",
      "label": "API key",
      "description": "A Brave Search API key.",
      "link": "https://api-dashboard.search.brave.com/app/keys"
    }
  ]
}
```

| Field | |
|---|---|
| `name`, `description` | Shown on the card. Keep the description to one sentence. |
| `homepage` | The card's **Docs** link. |
| `kind` | `stdio` runs `command` with `args` on the user's computer; `http` talks to `url` (streamable HTTP). |
| `oauth` | `http` only: the user signs in in the browser after adding it. |
| `oauth_client_name` | `http` only: the client name Girard registers under, for servers that only accept known clients. |
| `inputs` | Plain values asked for when adding, each `{id, label, description?, placeholder?}`. `{id}` in `args` or `url` is replaced with the value. |
| `instructions` | Girard tells it to every agent given the server, so say when to reach for this server and what to prefer it over. The card shows it before the server is added, and offers an update to users who added the server before it changed. `{id}` is replaced with that input's value, as in `args`. |
| `secrets` | Env vars (`stdio`) or headers (`http`), each `{name, label, description?, link?, prefix?, optional?}`. Girard stores them in the system keychain. `prefix` goes before what the user types, e.g. `"Bearer "`. An `optional` secret left empty is left out. |

## Adding a plugin

Each plugin is a folder under `plugins/`, with the same id rules, `icon.svg` and `README.md` as a
server. Girard doesn't host the plugin: it points each CLI at a plugin marketplace that has it,
running `<cli> plugin marketplace add <source>` and then `<cli> plugin install <plugin>@<marketplace>`.

```
plugins/<id>/
  plugin.json   where the plugin comes from and which CLIs take it
  icon.svg
  README.md     what it adds, how to set it up after installing
```

`plugin.json` follows [`schema/plugin.schema.json`](schema/plugin.schema.json):

```json
{
  "$schema": "../../schema/plugin.schema.json",
  "name": "Unreal Engine",
  "description": "Drive Unreal Editor from Claude Code through the editor's MCP server.",
  "homepage": "https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin",
  "source": "anthropics/claude-plugins-official",
  "marketplace": "claude-plugins-official",
  "plugin": "unreal-engine-skills-for-claude-code",
  "harnesses": ["claude-code"],
  "requires": ["bash"],
  "notes": { "claude-code": "Start the editor's MCP server, then …" }
}
```

| Field | |
|---|---|
| `name`, `description`, `homepage` | As for servers. |
| `source` | The plugin marketplace to add: `owner/repo` on GitHub, or a Git URL. |
| `marketplace` | The marketplace's name in `source`. Defaults to the folder name. |
| `plugin` | The plugin's name in that marketplace. Defaults to the folder name. |
| `harnesses` | The CLIs it supports: `claude-code`, `codex`, `copilot-cli`. Girard's own harness takes Claude Code plugins. |
| `requires` | Commands it needs on `PATH`. |
| `notes` | Per CLI, what to do after installing it. |

## Adding a skill

Each skill entry is a folder under `skills/`, with the same id rules, `icon.svg` and `README.md` as a
server. It names Agent Skills in a Git repository: folders that each hold a
`SKILL.md`. Girard copies them into its global skills, where every agent in Girard finds them, and
records the version. They stay on the computer that installed them and don't sync with the user's
skills remote.

```
skills/<id>/
  skill.json   where the skills come from and which version to follow
  icon.svg
  README.md    what the skills do and what they need
```

`skill.json` follows [`schema/skill.schema.json`](schema/skill.schema.json):

```json
{
  "$schema": "../../schema/skill.schema.json",
  "name": "Archify",
  "description": "Turn ideas, docs or codebases into validated interactive HTML diagrams and one-page explainers.",
  "homepage": "https://github.com/tt-a1i/archify",
  "source": "https://github.com/tt-a1i/archify.git",
  "track": "releases",
  "skills": [{ "path": "archify" }, { "path": "archify-pr" }],
  "requires": ["node"]
}
```

| Field | |
|---|---|
| `name`, `description`, `homepage` | As for servers. |
| `source` | The repository: `owner/repo` on GitHub, or a Git URL. |
| `track` | `releases` (the default) installs the highest semver tag, such as `v3.4.0`, skipping pre-releases like `v4.0.0-rc.1`; a higher tag is offered as an update. `branch` follows the latest commit of `ref`. Prefer releases: users then see an update only when the authors publish one. |
| `ref` | With `"track": "branch"`, the branch. Defaults to the repository's default branch. |
| `skills` | The skill folders, each `{path, name?}`. `path` is relative to the repository's root; `name` is the global skill's name and defaults to the folder's. |
| `requires` | Commands the skills need on `PATH`. |
| `notes_url` | Release notes, with `{version}` for the tag. GitHub sources link their release page without it. |

## Checking

Check your entry with `python3 scripts/validate.py` before opening a pull request; CI runs it too.

Icons in the colored tiles use glyphs from [Simple Icons](https://simpleicons.org) (CC0). The brand
names and logos belong to their owners.
