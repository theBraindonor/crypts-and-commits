---
archived: false
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T22:36:05Z'
depends_on: []
name: b012-migrate-workspace-to-uv
status: vanquished
summary: Migrate this repository's own workspace tooling from PDM to uv (workspace
  members, dev groups, lockfile, every documented command), to make per-worktree environment
  setup fast and simple. Prerequisite for worktree support. About this repo's dev
  tooling only; how bootstrapped projects launch the MCP server is b013.
updated_by: John Hoff
updated_on: '2026-12-20T02:03:14Z'
---

## Goal

Replace PDM with uv as this repository's package and dependency manager. Source: r010.

## Rationale

The developer expects uv to make creating and initializing an environment per git worktree faster and simpler (b014). `noxfile.py` already uses uv as its venv backend, so uv is partly in the toolchain already. Per planning 2026-12-19, adopting uv early lets later development produce the evidence for recommending it.

## Success conditions

- Root `pyproject.toml` uses a uv workspace (`[tool.uv.workspace]` members for `packages/*`) with equivalent dev-dependency groups; `uv.lock` replaces `pdm.lock`. `demo-api` (`distribution = false`) still installs and runs.
- Every documented command moves from `pdm ...` to `uv ...`: `CLAUDE.md`, `AGENTS.md`, README/QUICKSTART/docs, packaged docs that mention this repo's dev wrinkle, `noxfile.py`, and any CI.
- This repo's `.mcp.json` / Codex config still launch the MCP server correctly after the switch (coordinate with b013 if it lands first).
- `uv run pytest -q` passes and ruff is clean.

## Open questions

- Keep a `pdm` compatibility path for contributors, or switch outright?
- Does `uv build` produce the same wheel contents (notably packaged templates via `importlib.resources`)?
