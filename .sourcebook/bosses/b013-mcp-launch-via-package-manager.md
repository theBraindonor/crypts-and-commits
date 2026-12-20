---
archived: false
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T22:36:11Z'
depends_on: []
name: b013-mcp-launch-via-package-manager
status: vanquished
summary: Let `cac bootstrap init` register the MCP server as a package-manager run
  command (e.g. `uv run cac-mcp`, `pdm run cac-mcp`) that resolves the environment
  of the checkout it runs in, with an option to choose the package manager. Keep the
  current absolute installed-binary path as a fallback for plain pip installs; docs
  recommend uv because it suits worktrees.
updated_by: John Hoff
updated_on: '2026-12-20T02:03:14Z'
---

## Goal

Decouple MCP server registration from one installed binary, so each checkout (including a git worktree) runs its own `cac`. Source: r011.

## Rationale

`core/bootstrap.py::resolve_cac_mcp_executable()` derives an absolute `cac-mcp` path from the running interpreter, and `initialize_mcp_config` / `initialize_codex_config` write it. That pins every session to the venv of the checkout that ran bootstrap, so a worktree would drive the main checkout's `cac` (and, for an editable install, its source). Prerequisite for b014.

## Decisions (planning 2026-12-19, developer)

- Keep the current absolute installed-binary mode as a supported fallback, so projects using plain pip keep working.
- Documentation should prefer uv, because of how well it works with worktrees. Evidence for that recommendation will come from using it early (b012) rather than from a separate evaluation.

## Success conditions

- Bootstrap accepts a package-manager choice (at least uv, pdm, and the installed-binary fallback) and writes the matching command into `.mcp.json` and the Codex config, with correct merge semantics into existing configs and "changed" reporting.
- Works from the checkout's working directory on Windows and POSIX.
- `tool-reference.md`, `migration-guide.md` (upgrading already-bootstrapped projects), README/QUICKSTART are updated and recommend uv; `cli-mcp-parity` lore checked.
- Tests and ruff clean.

## Open questions

- Where the choice is persisted: only in the generated config, or also as a world setting so re-running bootstrap keeps it?
- Default when no choice is given: keep the installed-binary path (backward compatible) or detect a `uv.lock`/`pdm.lock`?
