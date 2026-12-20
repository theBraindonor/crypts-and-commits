---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T22:44:18Z'
encounter: null
history:
- action: note
  by: John Hoff
  message: 'Planning session 2026-12-19: a one-time migration check completed in c010/e001.
    The lasting rule (packaged templates/docs load via importlib.resources so they
    ship in the wheel) is already in the crypts-and-commits region body.'
  'on': '2026-12-20T02:36:39Z'
name: c010-e000-uv-wheel-content-diff
origin: Developer (GM), c010 opening, answering b012 open question
resolution: 'Planning session 2026-12-19: a one-time migration check completed in
  c010/e001. The lasting rule (packaged templates/docs load via importlib.resources
  so they ship in the wheel) is already in the crypts-and-commits region body.'
status: noted
summary: 'b012: before removing PDM, build the cac wheel with both PDM and uv and
  diff the file lists, so packaged templates/docs loaded via importlib.resources cannot
  silently go missing from the uv-built wheel.'
updated_by: John Hoff
updated_on: '2026-12-20T02:36:54Z'
---

## Decision

The b012 migration verifies wheel contents explicitly: build the `crypts-and-commits` wheel with the current PDM backend and with uv, and compare their file lists, rather than relying only on the existing tests.

## Context

b012 asked whether `uv build` produces the same wheel contents, notably the packaged templates and docs loaded via `importlib.resources`. Tests run against the editable install and would not catch files missing from a built wheel.

## Consequences

- The first b012 encounter captures a PDM-built baseline wheel before PDM configuration is removed.
- Verification includes a file-list diff of the two wheels; any difference is explained or fixed before the migration encounter completes.
