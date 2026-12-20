---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T23:14:35Z'
encounter: e001-uv-workspace-migration
history:
- action: canonize
  by: John Hoff
  message: 'Planning session 2026-12-19: the crypts-and-commits region body''s Python
    bullet now states development runs on 3.14 (pinned by `.python-version`) with
    requires-python >=3.11 and `uv run nox` covering 3.11-3.14.'
  'on': '2026-12-20T02:36:34Z'
name: c010-e001-python-3-14-dev-interpreter
origin: Developer (GM), c010/e001 verification
resolution: 'Planning session 2026-12-19: the crypts-and-commits region body''s Python
  bullet now states development runs on 3.14 (pinned by `.python-version`) with requires-python
  >=3.11 and `uv run nox` covering 3.11-3.14.'
status: canonized
summary: Develop on Python 3.14 (uv's default, currently the recommended stable version)
  instead of pinning back to 3.11; requires-python stays >=3.11 and nox still covers
  3.11-3.14.
updated_by: John Hoff
updated_on: '2026-12-20T02:36:51Z'
---

## Decision

Use Python 3.14 as this repository's development interpreter under uv, rather than pinning back to the 3.11 the PDM-created environment used.

## Context

Recreating `.venv` with `uv sync` picked CPython 3.14.6 (uv's default) where the PDM environment had used a PDM-managed CPython 3.11. The developer confirmed 3.14 is currently the recommended stable version for projects. Supported versions are unchanged: `requires-python = ">=3.11"`, and `uv run nox` still tests 3.11 through 3.14.

## Consequences

- No `.python-version` pin back to 3.11; local development runs on 3.14.
- Compatibility with 3.11-3.13 continues to rest on the pre-release nox sessions.
- Same rationale as the dependency-upgrade decision: sole known user, nothing significant breaks, and the developer's other projects are moving to uv.
