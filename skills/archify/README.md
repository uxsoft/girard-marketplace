# Archify

Turn ideas, docs or codebases into validated interactive HTML diagrams and one-page explainers.

**Installs:** the `archify` and `archify-pr` skills from
[`tt-a1i/archify`](https://github.com/tt-a1i/archify), at its latest release, into Girard's global
skills, where every agent finds them.

- **`archify`** draws architecture, workflow, sequence, data-flow, state, ERD, class, tree, timeline
  and waterfall diagrams as standalone HTML files. It can also answer as a one-page explainer, and
  map a repository with its Code Analysis.
- **`archify-pr`** offers a diagram when a pull request changes enough to need one.

## Updates

Girard follows Archify's release tags. When a new release is published, Settings → Marketplace →
Skills shows **Update to v…**, and Girard sends one notification per release.

## Notes

Needs Node.js (`node`) for rendering and validating diagrams. The skills come to about 27 MB,
including a vendored TypeScript for Code Analysis. They are installed on each computer and don't
sync with your skills remote.

Archify can check for its own new releases while it delivers a diagram. Set
`ARCHIFY_UPDATE_CHECK_DISABLED=1` to turn that off, since Girard already tells you about updates.

Licensed Apache-2.0 by its authors. Upstream: <https://github.com/tt-a1i/archify>
