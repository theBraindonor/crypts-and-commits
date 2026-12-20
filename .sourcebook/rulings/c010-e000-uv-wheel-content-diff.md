---
archived: false
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T22:44:18Z'
encounter: null
history: []
name: c010-e000-uv-wheel-content-diff
origin: Developer (GM), c010 opening, answering b012 open question
resolution: null
status: recorded
summary: 'b012: before removing PDM, build the cac wheel with both PDM and uv and
  diff the file lists, so packaged templates/docs loaded via importlib.resources cannot
  silently go missing from the uv-built wheel.'
updated_by: John Hoff
updated_on: '2026-12-19T22:44:18Z'
---

## Decision

The b012 migration verifies wheel contents explicitly: build the `crypts-and-commits` wheel with the current PDM backend and with uv, and compare their file lists, rather than relying only on the existing tests.

## Context

b012 asked whether `uv build` produces the same wheel contents, notably the packaged templates and docs loaded via `importlib.resources`. Tests run against the editable install and would not catch files missing from a built wheel.

## Consequences

- The first b012 encounter captures a PDM-built baseline wheel before PDM configuration is removed.
- Verification includes a file-list diff of the two wheels; any difference is explained or fixed before the migration encounter completes.
