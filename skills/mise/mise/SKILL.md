---
name: mise
description: Use whenever you install, set up or update a project's tools, runtimes, CLIs or dependencies (Node, Python, Rust, Go, Java, linters, build tools...), or a command fails because a tool is missing. Install them with mise-en-place (mise), never with system package managers or ad-hoc installers.
---

# Install project dependencies with mise

Always use [mise](https://mise.jdx.dev) to install what a project needs.

- **Existing config.** If the project has a `mise.toml`, `.mise.toml`, `.tool-versions` or another
  file mise reads (`.nvmrc`, `.python-version`, ...), run `mise install`.
- **Missing tool.** Pin it in the project with `mise use <tool>@<version>`. That writes to
  `mise.toml`, so the next person gets the same version. Never install it with apt, dnf, brew,
  `curl ... | sh` installers, `npm -g`, `pip install --user` or `cargo install`.
- **Language packages.** Install them with the package manager mise provides (`npm install`,
  `uv sync`, `cargo build`, ...). Run commands through mise (`mise exec -- <cmd>`, `mise run <task>`,
  or a shell with mise activated) so the pinned versions are used.
- **Repeatable steps.** Put setup steps in `[tasks]` in `mise.toml`, such as `setup` for installing
  dependencies, and run them with `mise run`.
- **Trust.** If mise refuses an untrusted config, run `mise trust` in the project folder.
- **No mise.** If `mise` itself isn't installed, stop and tell the user. Don't fall back to
  another installer.
