---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T23:14:33Z'
encounter: e001-uv-workspace-migration
history:
- action: note
  by: John Hoff
  message: 'Planning session 2026-12-19: a one-time choice recorded in uv.lock; no
    standing convention for lore, region or world.'
  'on': '2026-12-20T02:36:41Z'
name: c010-e001-accept-uv-dependency-upgrades
origin: Developer (GM), c010/e001 verification
resolution: 'Planning session 2026-12-19: a one-time choice recorded in uv.lock; no
  standing convention for lore, region or world.'
status: noted
summary: Accept the dependency upgrades from the fresh uv lock (e.g. mcp 2.4, openai
  3.x, fastapi 0.168) rather than re-pinning pdm.lock versions; tests and ruff pass,
  the developer is the only known user and other projects are moving to uv too.
updated_by: John Hoff
updated_on: '2026-12-20T02:36:55Z'
---

## Decision

Accept the dependency upgrades produced by the fresh `uv lock` in the PDM-to-uv migration rather than re-pinning `pdm.lock`'s versions.

## Context

`uv lock` resolved current versions instead of carrying over `pdm.lock`'s pins, moving many dependencies (e.g. mcp 2.0.0 -> 2.4.0, openai 2.53 -> 3.74, fastapi 0.141 -> 0.168, langchain-openai 1.4 -> 1.8, langgraph 1.2 -> 1.3, typer 0.27 -> 0.29, ruff 0.16 -> 0.17). The full suite (1795 tests) and ruff pass on the upgraded set.

## Consequences

- `uv.lock` is committed as resolved; no effort is spent reproducing the old pins.
- Rationale (developer): the developer is the only known user, the upgrade breaks nothing significant, and the developer's other formerly PDM-based projects are also moving to uv.
