# Unreal Engine

Drive Unreal Editor from Claude Code: actors, Blueprints, materials, Niagara, Sequencer, widgets and
more, through the editor's MCP server.

**Installs:** `unreal-engine-skills-for-claude-code@claude-plugins-official` from
[`anthropics/claude-plugins-official`](https://github.com/anthropics/claude-plugins-official), for
Claude Code and Girard's own harness.

It adds the `unreal-mcp` skill, which teaches the agent to work through Unreal's toolsets, and a
`SessionStart` hook that tells it the project is an Unreal Engine project.

## Setup

1. In Unreal Editor, enable the **ModelContextProtocol** and **AllToolsets** plugins. `AllToolsets`
   provides the tools; without it the server has none.
2. Run `ModelContextProtocol.StartServer` in the editor console, or turn on `bAutoStartServer`. It
   listens on port 8000 at `/mcp`; pass another port to `StartServer` if that one is taken.
3. Run `ModelContextProtocol.GenerateClientConfig ClaudeCode` in the console. It writes the
   project's `.mcp.json` for the current port; run it again after changing the port.

The editor must be running for the tools to work.

## Notes

The hook is a bash script, so it needs `bash` on `PATH`: on Windows, Git Bash or WSL. Without it the
skill and tools still work.

Upstream: <https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin>
