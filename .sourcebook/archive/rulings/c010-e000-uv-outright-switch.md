---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T22:44:14Z'
encounter: null
history:
- action: note
  by: John Hoff
  message: 'Planning session 2026-12-19: already reflected. The world and crypts-and-commits
    region describe a uv workspace and no PDM text remains in lore (e002); nothing
    further to record.'
  'on': '2026-12-20T02:36:38Z'
name: c010-e000-uv-outright-switch
origin: Developer (GM), c010 opening, answering b012 open question
resolution: 'Planning session 2026-12-19: already reflected. The world and crypts-and-commits
  region describe a uv workspace and no PDM text remains in lore (e002); nothing further
  to record.'
status: noted
summary: 'b012: switch this repository from PDM to uv outright; no PDM compatibility
  path is kept. PDM config and pdm.lock are removed and uv is the only supported dev
  workflow.'
updated_by: John Hoff
updated_on: '2026-12-20T02:36:53Z'
---

## Decision

Migrate this repository's workspace tooling from PDM to uv outright. Do not keep a PDM compatibility path for contributors.

## Context

b012 asked whether to keep a `pdm` compatibility path or switch outright. Keeping both would mean two lockfiles and two documented workflows to keep in sync.

## Consequences

- Remove `[tool.pdm.*]` configuration and `pdm.lock`; `uv.lock` becomes the only lockfile.
- Every documented `pdm ...` command (CLAUDE.md, AGENTS.md, README/QUICKSTART, packaged docs mentioning this repo's dev wrinkle, `noxfile.py`, any CI) moves to its `uv ...` equivalent with no PDM alternative documented.
- This applies to this repository's own tooling only; b013 still supports `pdm run` as a launch option for bootstrapped projects.
