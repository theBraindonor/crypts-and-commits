---
archived: false
boss: b027-small-maintenance-fixes
created_by: John Hoff
created_on: '2026-12-22T15:55:25Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to new boss b027, which bundles three small,
    independent fixes.'
  'on': '2026-12-22T18:42:34Z'
name: r027-claude-md-demo-ui-not-yet-added
origin: Noticed by the assistant during the 2026-12-22 planning session; developer
  (John Hoff) asked to capture it
resolution: 'Planning 2026-12-22: promoted to new boss b027, which bundles three small,
  independent fixes.'
status: promoted
summary: 'CLAUDE.md''s repository layout still marks `packages/demo-ui` as "Not yet
  added", but the package exists. Correct the entry to describe it as it is: a Vite,
  React and TypeScript chat client for demo-api, managed with npm outside the uv workspace.'
updated_by: John Hoff
updated_on: '2026-12-22T18:42:34Z'
---

## Observation

`CLAUDE.md`, section "Repository layout", says:

> - `packages/demo-ui` — a demonstration Node.js UI exercising the demo API. *(Not yet added.)*

This is out of date. The package was added in commit 7dd5121 and has its own README and tests. The root `README.md`, `packages/demo-api/README.md` and the `demo-ui` region record already describe it.

The same section introduces the list as the independent packages of the uv workspace, "each built with the `uv_build` backend". `demo-ui` is an npm package outside that workspace, so removing only the "Not yet added" note would leave the entry misleading.

A text search on 2026-12-22 found no other "not yet added" note in tracked files outside the sourcebook. The open rumor r016 also calls `demo-ui` not yet added.

## Suggested handling

A one-line documentation fix that could join any campaign that already edits `CLAUDE.md`.
