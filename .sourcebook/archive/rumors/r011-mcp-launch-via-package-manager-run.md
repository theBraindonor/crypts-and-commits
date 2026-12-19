---
archived: true
boss: b013-mcp-launch-via-package-manager
created_by: John Hoff
created_on: '2026-12-19T20:34:09Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-19: promoted to b013; developer keeps the installed-binary
    fallback for plain pip users and wants docs to prefer uv.'
  'on': '2026-12-19T22:36:45Z'
name: r011-mcp-launch-via-package-manager-run
origin: Developer (GM), bug-report branch session 2026-12-19, while discussing worktree
  support
resolution: 'Planning 2026-12-19: promoted to b013; developer keeps the installed-binary
  fallback for plain pip users and wants docs to prefer uv.'
status: promoted
summary: Register the MCP server as a package-manager run command (e.g. `uv run cac-mcp`
  / `pdm run cac-mcp`) instead of the absolute path of an installed cac-mcp binary,
  with bootstrap able to choose which Python package manager to target.
updated_by: John Hoff
updated_on: '2026-12-19T22:36:53Z'
---

## Idea

Decouple the MCP server registration from a specific installed binary. Instead of pointing `.mcp.json` / `.codex/config.toml` at an absolute console-script path, register a command such as `uv run cac-mcp` or `pdm run cac-mcp` that resolves the environment relative to the checkout it runs in. Add a bootstrap option to specify which Python package manager the project uses.

## Context

- `core/bootstrap.py::resolve_cac_mcp_executable()` derives the `cac-mcp` path from the running interpreter's scripts directory, and `initialize_mcp_config` / `initialize_codex_config` write that absolute path (with `args: []`).
- That absolute path pins every session to the venv of the checkout that ran `cac bootstrap init`. A git worktree would therefore drive the main checkout's installed `cac` (and its source, for an editable install) rather than its own, which undermines worktree support (r012).

## Things planning should consider

- Bootstrap flag/setting for the package manager (uv, pdm, and perhaps keep the current installed-binary mode as a fallback), and where the choice is persisted (world settings vs. only the generated config).
- Working-directory semantics of `uv run` / `pdm run` from the MCP client, and Windows behavior.
- Merge semantics into existing `.mcp.json` / Codex config, and the "changed" reporting.
- Docs: tool-reference, migration-guide (upgrading existing bootstrapped projects), and the `cli-mcp-parity` lore if affected.
- Related: r010 (this repo moving to uv).
