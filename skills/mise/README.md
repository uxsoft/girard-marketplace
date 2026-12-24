# mise

Make agents install a project's tools and dependencies with [mise-en-place](https://mise.jdx.dev).

**Installs:** the `mise` skill from this repository, following `main`, into Girard's global skills,
where every agent finds them.

The skill tells agents to run `mise install` when a project has a mise config. They pin a missing
tool with `mise use <tool>@<version>` instead of reaching for apt, brew, `curl | sh` or global
`npm`/`pip` installs. They run commands and setup tasks through mise, and stop to ask you if mise
itself is missing.

## Updates

The skill follows this repository's `main` branch. When it changes, Settings → Marketplace →
Skills shows **Update**.

## Notes

Needs [mise](https://mise.jdx.dev/getting-started.html) (`mise`) on `PATH`. Girard's sandbox
template already installs it.
