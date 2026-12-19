---
archived: true
boss: b012-migrate-workspace-to-uv
created_by: John Hoff
created_on: '2026-12-19T20:34:03Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-19: promoted to b012, a prerequisite of worktree support
    (b014).'
  'on': '2026-12-19T22:36:44Z'
name: r010-migrate-workspace-pdm-to-uv
origin: Developer (GM), bug-report branch session 2026-12-19, while discussing worktree
  support
resolution: 'Planning 2026-12-19: promoted to b012, a prerequisite of worktree support
  (b014).'
status: promoted
summary: Migrate this repository's workspace tooling from PDM to uv, expected to make
  per-worktree environment setup smoother (a prerequisite idea for worktree support,
  r012).
updated_by: John Hoff
updated_on: '2026-12-19T22:36:52Z'
---

## Idea

Move the repository's own package/dependency management from PDM to uv.

## Context

- The repo is a PDM workspace today (`[tool.pdm.workspace]` in the root `pyproject.toml`, `pdm install`, `pdm run pytest -q`, `pdm run ruff ...`, `pdm run cac ...`, `pdm lock -d -G:all` for new dev groups).
- `noxfile.py` already uses the `uv` venv backend for the multi-interpreter pre-release check, so uv is already partly in the toolchain.
- The developer believes uv will make creating and initializing an environment per git worktree faster and simpler (see r012).

## Things planning should consider

- Workspace layout equivalent (`[tool.uv.workspace]` members for `packages/*`), dev-dependency groups, lockfile migration.
- Every documented command: CLAUDE.md, AGENTS.md, README/docs, packaged docs that mention `pdm run` as this repo's dev wrinkle, CI if any.
- Whether `demo-api` (`distribution = false`) maps cleanly.
- This is about this repo's own dev tooling; how *bootstrapped projects* launch the MCP server is a separate idea (r011).
