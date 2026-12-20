---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T22:45:16Z'
encounter: null
history:
- action: canonize
  by: John Hoff
  message: 'Planning session 2026-12-19: the crypts-and-commits region body''s Python
    bullet now states the package is built with the `uv_build` backend in the uv workspace.'
  'on': '2026-12-20T02:36:35Z'
name: c010-e000-uv-build-backend
origin: Developer (GM), c010 opening, b012 scoping
resolution: 'Planning session 2026-12-19: the crypts-and-commits region body''s Python
  bullet now states the package is built with the `uv_build` backend in the uv workspace.'
status: canonized
summary: 'b012: both workspace packages switch their build backend from pdm-backend
  to uv_build, removing PDM from the toolchain entirely; the PDM-vs-uv wheel file-list
  diff guards packaged templates/docs.'
updated_by: John Hoff
updated_on: '2026-12-20T02:36:51Z'
---

## Decision

`crypts-and-commits` and `demo-api` replace `[build-system]` `pdm-backend` with uv's native `uv_build` backend.

## Context

Under the outright PDM-to-uv switch (c010-e000-uv-outright-switch), the remaining PDM dependency was the build backend. Options were uv_build, keeping pdm-backend (identical wheels, PDM stays as a build dependency) or hatchling.

## Consequences

- `crypts-and-commits` needs uv_build module configuration because its distribution name differs from its import package (`cac`, src layout), and packaged non-Python template/doc files must still ship in the wheel.
- The wheel file-list diff from c010-e000-uv-wheel-content-diff compares the pdm-backend baseline against the uv_build wheel; differences are explained or fixed before the migration encounter completes.
- No PDM configuration, lockfile or build dependency remains in this repository.
