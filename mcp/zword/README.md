# Zword

Decompile, search and cross-reference executables, libraries, firmware and app packages. Zword finds
a binary's functions, follows every reference and decompiles machine code to typed C, and every answer
says what it read from the file and what it inferred. It reads PE, ELF and Mach-O files, kernelcaches,
IPSWs, dyld shared caches, APKs, IPAs and more.

**Runs locally:** `zword-mcp --store {store} --import-root {import_root} --tools compact`

## Settings

- **Store folder**: where Zword keeps its analyses. Give an absolute path, such as
  `/home/you/zword/store`. Use a new or empty folder, or an existing Zword store.
- **Samples folder**: the folder agents may read binaries from. Give an absolute path, such as
  `/home/you/zword/samples`. Every agent can read everything in it, so keep only the
  files to analyse there, never your home or a project folder.

## For agents

Girard tells every agent given this server to use Zword for all reverse engineering **instead of
Ghidra**, falling back to Ghidra only when Zword can't read a file or you ask for Ghidra by name. It
also tells them to copy binaries into the samples folder before analysing them.

## Notes

Needs `zword-mcp` on your `PATH`. Download the prebuilt archive for your platform from the
[releases](https://github.com/sai2fast/zword/releases), install it with `scoop install zword` on
Windows, or build it with `cargo install --locked --path . --bin zword --bin zword-mcp`. `--tools
compact` offers a core set of tools and lets agents discover the specialist ones when they need them.

Upstream's [`skills/zword`](https://github.com/sai2fast/zword/tree/main/skills/zword) skill goes
deeper on which tool answers each question. Copy it into Girard's skills to add it.

Upstream: <https://github.com/sai2fast/zword>
